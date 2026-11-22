#!/usr/bin/env python3
"""Offline, repository-scoped dependency inventory for selected upstream skills.

Only reads the supplied upstream checkout. Never downloads or executes links.
Explicit relative Markdown links and inline file-path references are evidence;
implicit runtime/prose dependencies remain a mandatory human review concern.
"""
from __future__ import annotations

import posixpath
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

MARKDOWN_LINK = re.compile(r"!?\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|([^\s)\n]+))")
REFERENCE_LINK = re.compile(r"(?m)^\s{0,3}\[[^\]\n]+\]:\s*(?:<([^>\n]+)>|(\S+))")
INLINE_CODE = re.compile(r"(?<!\x60)\x60([^\x60\n]+)\x60(?!\x60)")
FILE_REF = re.compile(
    r"^(?:\./|\.\./|references/|templates/|scripts/|assets/|examples/)"
    r"[A-Za-z0-9_./-]+\.(?:md|txt|py|sh|js|mjs|ts|tsx|jsx|json|toml|"
    r"ya?ml|csv|svg|png|jpe?g|webp|pdf|ps1|drawio)$",
    re.IGNORECASE,
)
MAX_REFERENCES = 4000


def _references(source: str):
    """Yield (target, type), excluding fenced examples and remote URLs."""
    text = []
    fence = None
    for line in source.splitlines():
        stripped = line.lstrip(" ")
        match = re.match(r"^(\x60{3,}|~{3,})", stripped) if len(line) - len(stripped) <= 3 else None
        if match:
            if fence is None:
                fence = match.group(1)
            elif match.group(1)[0] == fence[0] and len(match.group(1)) >= len(fence):
                fence = None
            continue
        if fence is None:
            text.append(line)
    body = "\n".join(text)
    for pattern in (MARKDOWN_LINK, REFERENCE_LINK):
        for match in pattern.finditer(body):
            yield (match.group(1) or match.group(2)), "markdown-link"
    for match in INLINE_CODE.finditer(body):
        target = match.group(1).strip()
        if FILE_REF.fullmatch(target):
            yield target, "inline-file-reference"


def _resolve(source_file: str, slug: str, raw: str, kind: str, upstream: Path):
    value = raw.strip("<>")
    parsed = urlsplit(value)
    if parsed.scheme or parsed.netloc or value.startswith("//") or not parsed.path:
        return None
    target = unquote(parsed.path)
    if "\x00" in target or "\\" in target:
        return ("invalid-repo-path", target)
    if kind == "inline-file-reference":
        # Inline paths in skill documentation usually address the skill root.
        preferred = posixpath.normpath(f"skills/{slug}/{target}")
        adjacent = posixpath.normpath(posixpath.join(posixpath.dirname(source_file), target))
        target_path = preferred if (upstream / preferred).exists() else adjacent
    elif target.startswith("/"):
        target_path = posixpath.normpath(target.lstrip("/"))
    else:
        target_path = posixpath.normpath(posixpath.join(posixpath.dirname(source_file), target))
    if target_path == ".." or target_path.startswith("../"):
        return ("outside-repo", target_path)
    return target_path, target


def audit_dependencies(upstream: Path, selected: list[str]) -> dict:
    """Record in-repository references and reject a dependency outside selection.

    References absent from *upstream itself* are informational, since the
    importer cannot reproduce files not supplied by the source repository.
    """
    upstream = upstream.resolve()
    selected_set = set(selected)
    findings = []
    scanned = 0
    for slug in sorted(selected_set):
        skill_dir = upstream / "skills" / slug
        if not skill_dir.is_dir() or skill_dir.is_symlink():
            raise ValueError(f"Missing upstream skill directory: {slug}")
        for source_path in sorted(skill_dir.rglob("*.md")):
            if source_path.is_symlink() or not source_path.is_file():
                raise ValueError(f"Unsafe Markdown source within {slug}: {source_path}")
            scanned += 1
            relative = source_path.relative_to(upstream).as_posix()
            try:
                source = source_path.read_text(encoding="utf-8")
            except (OSError, UnicodeError) as exc:
                raise ValueError(f"Cannot read upstream {relative}: {type(exc).__name__}") from exc
            for raw, kind in _references(source):
                resolved = _resolve(relative, slug, raw, kind, upstream)
                if resolved is None:
                    continue  # URLs and same-page anchors are not repository dependencies.
                target, _ = resolved
                status = None
                if target in ("outside-repo", "invalid-repo-path"):
                    status = target
                else:
                    target_file = upstream / target
                    if not target_file.exists():
                        status = "absent-upstream"
                    elif target_file.is_symlink():
                        status = "unsafe-upstream-symlink"
                    elif target == "LICENSE" or any(
                        target == f"skills/{n}" or target.startswith(f"skills/{n}/")
                        for n in selected_set
                    ):
                        status = "included"
                    else:
                        status = "outside-selection"
                findings.append({
                    "source": relative, "reference": raw,
                    "target": target if isinstance(target, str) else "",
                    "kind": kind, "status": status,
                })
                if len(findings) > MAX_REFERENCES:
                    raise ValueError("Upstream reference inventory exceeds safety limit")

    findings = sorted(
        {(
            item["source"], item["reference"], item["target"],
            item["kind"], item["status"]
        ) for item in findings}
    )
    records = [
        dict(zip(("source", "reference", "target", "kind", "status"), fields))
        for fields in findings
    ]
    return {
        "format": "repo-dependencies-1.0",
        "scope": "softaworks/agent-toolkit at selected upstream revision only",
        "scanned_markdown_files": scanned,
        "references": records,
        "counts": {
            kind: sum(item["status"] == kind for item in records)
            for kind in (
                "included", "outside-selection", "absent-upstream",
                "outside-repo", "invalid-repo-path",
                "unsafe-upstream-symlink",
            )
        },
    }


def enforce_selection(report: dict) -> None:
    blockers = [
        x for x in report["references"]
        if x["status"] in ("outside-selection", "unsafe-upstream-symlink")
    ]
    if blockers:
        excerpt = "; ".join(
            f'{x["source"]} -> {x["target"]} ({x["status"]})'
            for x in blockers[:8]
        )
        raise ValueError(
            f"{len(blockers)} existing in-repository dependencies are not "
            f"contained in the approved selection or are unsafe: {excerpt}"
        )
