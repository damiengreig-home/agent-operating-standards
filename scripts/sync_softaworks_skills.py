#!/usr/bin/env python3
"""Selectively import upstream Agent Skills as reviewable, inert AOS source.

No external instructions, scripts, hooks or dependencies are executed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

from skill_dependencies import audit_dependencies, enforce_selection

UPSTREAM = "softaworks/agent-toolkit"
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SHA = re.compile(r"^[0-9a-f]{40}$")
MAX_FILE_BYTES = 8 * 1024 * 1024
MAX_TOTAL_BYTES = 32 * 1024 * 1024
MAX_FILES = 1500


def selections(raw: str) -> list[str]:
    names = [part.strip() for part in raw.split(",")]
    if not names or any(not name or not SLUG.fullmatch(name) for name in names):
        raise ValueError("SOFTAWORKS_SKILLS must contain comma-separated lowercase skill slugs")
    if len(set(names)) != len(names):
        raise ValueError("Duplicate skill names in SOFTAWORKS_SKILLS")
    return sorted(names)


def files_under(root: Path) -> list[Path]:
    files = []
    for p in root.rglob("*"):
        if p.is_symlink():
            raise ValueError(f"Upstream symbolic link is prohibited: {p}")
        if p.is_file():
            files.append(p)
        elif not p.is_dir():
            raise ValueError(f"Unexpected upstream file type: {p}")
    return sorted(files)


def checks(paths: list[Path]) -> None:
    if len(paths) > MAX_FILES:
        raise ValueError("Selected skill file count exceeds safety limit")
    sizes = [p.stat().st_size for p in paths]
    if any(size > MAX_FILE_BYTES for size in sizes) or sum(sizes) > MAX_TOTAL_BYTES:
        raise ValueError("Selected skills exceed file/total size limits")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def hashes(root: Path) -> dict[str, str]:
    return {p.relative_to(root).as_posix(): digest(p) for p in files_under(root)}


def run(upstream: Path, destination: Path, raw: str, commit: str) -> bool:
    if not SHA.fullmatch(commit):
        raise ValueError("Upstream revision must be a 40-character lowercase commit SHA")
    names = selections(raw)
    if (upstream / "skills").is_symlink() or (upstream / "LICENSE").is_symlink():
        raise ValueError("Upstream skills/ and LICENSE must not be symlinks")
    if not (upstream / "skills").is_dir() or not (upstream / "LICENSE").is_file():
        raise ValueError("Expected upstream skills/ and LICENSE do not exist")
    if destination.is_symlink() or destination.parent.is_symlink():
        raise ValueError("Managed destination and parent must not be symlinks")
    for name in names:
        source = upstream / "skills" / name
        if (not source.is_dir() or source.is_symlink()
                or (source / "SKILL.md").is_symlink()
                or not (source / "SKILL.md").is_file()):
            raise ValueError(f"Missing or invalid upstream skill: {name}")
        if not (source / "SKILL.md").read_bytes().startswith(b"---\n"):
            raise ValueError(f"Missing YAML frontmatter in {name}/SKILL.md")
    source_files = [upstream / "LICENSE"]
    for name in names:
        source_files.extend(files_under(upstream / "skills" / name))
    checks(source_files)
    audit = audit_dependencies(upstream, names)
    enforce_selection(audit)
    print(
        "UPSTREAM_DEPENDENCIES: "
        + ", ".join(f"{status}={count}" for status, count in audit["counts"].items())
    )
    destination.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="softaworks-stage-", dir=destination.parent) as tmp:
        stage = Path(tmp)
        for name in names:
            shutil.copytree(upstream / "skills" / name, stage / name)
        shutil.copy2(upstream / "LICENSE", stage / "LICENSE")
        content_hashes = hashes(stage)
        # Ignore movement of upstream HEAD when selected files are identical.
        if destination.is_dir() and (destination / "manifest.json").is_file():
            try:
                previous = json.loads((destination / "manifest.json").read_text(encoding="utf-8"))
                current_files = {
                    p.relative_to(destination).as_posix(): digest(p)
                    for p in files_under(destination)
                    if p.parent != destination or p.name not in {"manifest.json", "README.md", "dependency-audit.json"}
                }
                if (
                    previous.get("selected_skills") == names
                    and current_files == content_hashes
                    and (destination / "dependency-audit.json").is_file()
                    and json.loads(
                        (destination / "dependency-audit.json").read_text(encoding="utf-8")
                    ) == audit
                ):
                    print("NO_CHANGE: selected skill content, licence and dependency audit match")
                    return False
            except (ValueError, OSError, json.JSONDecodeError):
                pass
        manifest = {
            "source_repository": UPSTREAM,
            "source_ref": "refs/heads/main",
            "source_commit": commit,
            "selected_skills": names,
            "file_sha256": content_hashes,
        }
        (stage / "manifest.json").write_text(
            json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        (stage / "dependency-audit.json").write_text(
            json.dumps(audit, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        (stage / "README.md").write_text(
            "# Managed external Agent Skills: softaworks\n\n"
            "Generated by \`scripts/sync_softaworks_skills.py\`. Do not edit managed files manually.\n\n"
            f"Source: https://github.com/{UPSTREAM}/tree/{commit}/skills\n\n"
            "Read \`manifest.json\` for the source commit, selection and SHA-256 digests.\n\n"
            "The upstream MIT licence is retained in \`LICENSE\`. Imported instructions and "
            "helpers are untrusted until reviewed and separately authorised. Presence does not "
            "establish native agent discovery or authorise execution.\n",
            encoding="utf-8",
        )
        if destination.exists():
            if destination.is_symlink() or not destination.is_dir():
                raise ValueError("Managed destination must be an ordinary directory")
            shutil.rmtree(destination)
        shutil.copytree(stage, destination)
    print(f"CHANGED: staged {len(names)} skills from {commit}")
    return True


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--upstream", type=Path, required=True)
    parser.add_argument("--destination", type=Path, default=Path("skills/softaworks/agent-toolkit"))
    parser.add_argument("--skills", required=True)
    parser.add_argument("--commit", required=True)
    args = parser.parse_args()
    try:
        run(args.upstream, args.destination, args.skills, args.commit)
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
