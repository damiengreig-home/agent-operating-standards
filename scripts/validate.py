"""Deterministic AOS source checks; never execute Markdown code."""
import argparse
import base64
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import shutil
import subprocess
import sys
import textwrap
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
PIPE = re.compile(r"^\s*\|")
DELIMITER = re.compile(r"^\s*\|(?:\s*:?-{3,}:?\s*\|)+\s*$")
LINK = re.compile(r"\[[^\]\n]+\]\(([^)\s]+)(?:\s+[^)]*)?\)")
REFERENCE = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(\S+)")
HOST_MARKER = "<!-- aos-powershell-host: 7 -->"
POWERSHELL = {"powershell", "ps1", "pwsh"}
MANDATORY = {
    "agent-behaviour.md", "git-permissions.md", "security.md",
    "reporting.md", "process-governance.md", "cost-efficiency.md",
}
TRIGGERED = {
    "development.md", "prompting.md", "content-governance.md",
    "architecture.md", "knowledge-evidence.md",
}


def check_link(path, number, target, inventory):
    target = target.strip("<>")
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc or not parsed.path:
        return []
    resolved = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(parsed.path)))
    if resolved not in inventory:
        return [f"{path}:{number}: missing repository-local link: {target}"]
    return []


def scan_markdown(path, source, inventory):
    """Check this repository's fenced blocks, pipe tables and Markdown paths."""
    errors, scripts, table = [], [], []
    opening = None
    body = []
    previous = ""

    def finish_table():
        if not table:
            return
        rows = [line for _, line in table]
        widths = [len(re.findall(r"(?<!\\)\|", line)) for line in rows]
        if len(rows) < 2 or not DELIMITER.fullmatch(rows[1]):
            errors.append(f"{path}:{table[0][0]}: interrupted/orphan pipe table (header and delimiter required)")
        elif any(width != widths[0] for width in widths):
            errors.append(f"{path}:{table[0][0]}: inconsistent pipe-table column count")
        elif any(DELIMITER.fullmatch(line) for line in rows[2:]):
            errors.append(f"{path}:{table[0][0]}: unexpected second table delimiter")
        table.clear()

    for number, line in enumerate(source.splitlines(), 1):
        fence = FENCE.match(line)
        if opening:
            marker, start, info, host = opening
            if fence and fence[1][0] == marker[0] and len(fence[1]) >= len(marker):
                if not fence[2].strip():
                    if info.split(maxsplit=1)[0:1] and info.split()[0] in POWERSHELL:
                        scripts.append((host, f"{path}:{start}", "\n".join(body)))
                    opening, body = None, []
                    previous = line
                    continue
                if len(fence[1]) == len(marker) and info.split()[0:1] and info.split()[0] in POWERSHELL:
                    errors.append(f"{path}:{number}: nested/malformed executable fence")
            body.append(line)
            continue
        if fence:
            finish_table()
            info = fence[2].strip().lower()
            if info.startswith("powershell-fragment") and len(info.split(maxsplit=1)) != 2:
                errors.append(f"{path}:{number}: illustrative PowerShell fragment requires a reason")
            host = "7" if previous.strip() == HOST_MARKER else "5.1"
            opening = (fence[1], number, info, host)
            body = []
        elif PIPE.match(line):
            table.append((number, line))
        else:
            finish_table()
        if not opening:
            for match in LINK.finditer(line):
                errors.extend(check_link(path, number, match[1], inventory))
            reference = REFERENCE.match(line)
            if reference:
                errors.extend(check_link(path, number, reference[1], inventory))
        previous = line
    finish_table()
    if opening:
        errors.append(f"{path}:{opening[1]}: unclosed Markdown fence")
    # Links in table rows were checked above; fragments/inline code are not executed.
    return errors, scripts


def check_skill(path, source):
    lines = source.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return [f"{path}: missing or unclosed skill front matter"]
    end = lines.index("---", 1)
    fields = {}
    errors = []
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.fullmatch(r"([a-zA-Z][\w-]*):\s*(.+)", line)
        if not match or match[1] in fields:
            errors.append(f"{path}: malformed or duplicate scalar skill metadata")
        else:
            fields[match[1]] = match[2].strip()
    if fields.get("name") != PurePosixPath(path).parent.name or not fields.get("description"):
        errors.append(f"{path}: skill name must match directory and description must be present")
    if not any(line.strip() for line in lines[end + 1:]):
        errors.append(f"{path}: missing skill body")
    return errors


def check_themes(source, inventory):
    entries = re.findall(
        r"^- \[[^\]]+\]\(([^)]+)\) [^\n]*?\*\*(mandatory|task-triggered)\*\*",
        source, re.M,
    )
    mandatory = [name for name, kind in entries if kind == "mandatory"]
    triggered = [name for name, kind in entries if kind == "task-triggered"]
    errors = []
    if len(mandatory) != 6 or set(mandatory) != MANDATORY:
        errors.append("core/operating-principles.md: expected six specifically named mandatory themes")
    if len(triggered) != 5 or set(triggered) != TRIGGERED:
        errors.append("core/operating-principles.md: expected five specifically named task-triggered themes")
    for name in MANDATORY | TRIGGERED:
        if "core/" + name not in inventory:
            errors.append(f"core/operating-principles.md: missing canonical theme {name}")
    return errors


def shared_helper(source):
    pattern = r"(?ms)^([ \t]*# AOS-SYNTHETIC-SHARED-BEGIN\n.*?^[ \t]*# AOS-SYNTHETIC-SHARED-END)[ \t]*$"
    parts = re.findall(pattern, source)
    return textwrap.dedent(parts[0]) if len(parts) == 1 else None


def check_helper(guidance, fixture):
    a, b = shared_helper(guidance), shared_helper(fixture)
    if not a or a != b:
        return ["core/development.md: temporary-file example/helper differs from synthetic fixture or is missing"]
    return []


def static_self_test():
    """Small positive and negative fixtures exercise the actual validators."""
    inv = {"README.md", "core", "core/ok.md"}
    good = "[link](core/ok.md#section)\n\n| A | B |\n| --- | --- |\n| a | b |\n"
    errors, _ = scan_markdown("README.md", good, inv)
    if errors:
        raise RuntimeError("valid Markdown fixture rejected: " + "; ".join(errors))
    malformed = (
        ("\x60\x60\x60powershell\nif (\n", "unclosed Markdown fence"),
        ("\x60\x60\x60powershell\n\x60\x60\x60powershell\n\x60\x60\x60\n", "nested/malformed"),
        ("[missing](core/absent.md)", "missing repository-local link"),
        ("| A | B |\n| --- | --- |\n\n| a | b |\n", "interrupted/orphan"),
        ("| A | B |\n| --- | --- |\n| a |\n", "column count"),
        ("\x60\x60\x60powershell-fragment\nif (\n\x60\x60\x60\n", "requires a reason"),
    )
    for source, wanted in malformed:
        found, _ = scan_markdown("README.md", source, inv)
        if not any(wanted in item for item in found):
            raise RuntimeError("negative Markdown fixture missed: " + wanted)
    _, examples = scan_markdown("README.md", "\x60\x60\x60powershell-fragment intentionally incomplete\nif (\n\x60\x60\x60\n", inv)
    if examples:
        raise RuntimeError("illustrative fragment selected for execution/syntax checking")
    if check_skill("skills/test/SKILL.md", "---\nname: test\ndescription: Example\n---\nBody"):
        raise RuntimeError("valid skill fixture rejected")
    if not check_skill("skills/test/SKILL.md", "---\nname: wrong\n---\nBody"):
        raise RuntimeError("invalid skill fixture accepted")
    if not check_themes("", inv):
        raise RuntimeError("missing theme inventory accepted")
    if not check_helper("unmarked", "unmarked"):
        raise RuntimeError("missing shared fixture helper accepted")
    print("PASS: static positive and negative fixtures")


PARSER = r"""
$ErrorActionPreference = 'Stop'
$expectedHost = 'HOST_VERSION'
if ($expectedHost -eq '5.1') {
    if ($PSVersionTable.PSVersion.Major -ne 5 -or $PSVersionTable.PSVersion.Minor -ne 1 -or $PSVersionTable.PSEdition -ne 'Desktop') {
        throw 'Windows PowerShell 5.1 parser is required.'
    }
}
elseif ($PSVersionTable.PSVersion.Major -ne 7 -or $PSVersionTable.PSEdition -ne 'Core') {
    throw 'PowerShell 7 parser is required.'
}
$payload = [Console]::In.ReadToEnd() | ConvertFrom-Json -ErrorAction Stop
if ($null -eq $payload.items) { throw 'Missing parser input items.' }
$items = @($payload.items)
$failed = $false
foreach ($item in $items) {
    $source = [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($item.source))
    $tokens = $null
    $errors = $null
    $null = [System.Management.Automation.Language.Parser]::ParseInput($source, [ref]$tokens, [ref]$errors)
    foreach ($problem in $errors) {
        $failed = $true
        Write-Output ($item.label + ':' + $problem.Extent.StartLineNumber + ': ' + $problem.Message)
    }
}
if ($failed) { exit 1 }
Write-Output ('PASS: syntax parse only, host ' + $PSVersionTable.PSVersion + ', examples ' + $items.Count)
exit 0
"""


def parse_powershell(executable, host, items):
    payload = [{"label": label, "source": base64.b64encode(source.encode("utf-8")).decode("ascii")}
               for label, source in items]
    command = base64.b64encode(PARSER.replace("HOST_VERSION", host).encode("utf-16-le")).decode("ascii")
    return subprocess.run(
        [executable, "-NoProfile", "-NonInteractive", "-EncodedCommand", command],
        input=json.dumps({"items": payload}), text=True, encoding="utf-8", errors="replace",
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60, check=False,
    )


def tracked_inventory(root):
    result = subprocess.run(["git", "-C", str(root), "ls-files", "--cached", "-z"],
                            capture_output=True, check=True, timeout=30)
    files = set(result.stdout.decode("utf-8").strip("\0").split("\0")) - {""}
    inventory = set(files)
    for path in files:
        inventory.update(str(parent) for parent in PurePosixPath(path).parents)
    return files, inventory


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--static-only", action="store_true",
                        help="explicitly run partial source checks only; not full validation")
    args = parser.parse_args()
    static_self_test()
    files, inventory = tracked_inventory(ROOT)
    errors, scripts = [], []
    sources = {}
    for path in sorted(p for p in files if p.endswith(".md")):
        source = (ROOT / path).read_text(encoding="utf-8")
        sources[path] = source
        found, examples = scan_markdown(path, source, inventory)
        errors.extend(found)
        scripts.extend(examples)
        if path.startswith("skills/") and PurePosixPath(path).name == "SKILL.md":
            errors.extend(check_skill(path, source))
    if "skills/handoff/SKILL.md" not in sources:
        errors.append("missing canonical handoff skill")
    entry = sources.get("core/operating-principles.md", "")
    errors.extend(check_themes(entry, inventory))
    fixture_path = ROOT / "tests/temporary-file-ownership.ps1"
    fixture = fixture_path.read_text(encoding="utf-8")
    development = sources.get("core/development.md", "")
    errors.extend(check_helper(development, fixture))
    scripts.append(("5.1", "tests/temporary-file-ownership.ps1", fixture))
    # Parse the target-host probe too: the outer example contains it as data.
    probes = re.findall(r"(?ms)^\s*\$policyProbe = @'\n(.*?)\n'@", development)
    if len(probes) != 1:
        errors.append("core/development.md: expected one target-host policy probe")
    else:
        for host in ("5.1", "7"):
            scripts.append((host, "core/development.md:policyProbe", probes[0]))
    if errors:
        for error in errors:
            print("FAIL:", error, file=sys.stderr)
        return 1
    print(f"PASS: Markdown fences, pipe tables, local paths, skill metadata, canonical themes and fixture parity ({len(sources)} Markdown files)")
    if args.static_only:
        print("PARTIAL ONLY: PowerShell syntax and ownership runtime checks NOT RUN")
        return 0

    hosts = {"5.1": shutil.which("powershell.exe"), "7": shutil.which("pwsh.exe")}
    if not all(hosts.values()):
        print("FAIL: full validation requires Windows PowerShell 5.1 and PowerShell 7 executables", file=sys.stderr)
        return 1
    for host, executable in hosts.items():
        examples = [(label, source) for target, label, source in scripts if target == host]
        if not examples:
            print(f"FAIL: no PowerShell examples for host {host}", file=sys.stderr)
            return 1
        negative = parse_powershell(executable, host, [("synthetic-valid", "$value = 1"),
                                                    ("synthetic-invalid", "if (")])
        if (negative.returncode != 1 or "synthetic-invalid:" not in negative.stdout
                or "synthetic-valid:" in negative.stdout):
            print(f"FAIL: malformed PowerShell negative fixture not detected by {host}: {negative.stdout}", file=sys.stderr)
            return 1
        positive = parse_powershell(executable, host, examples)
        print(positive.stdout.strip())
        if positive.returncode != 0 or f", examples {len(examples)}" not in positive.stdout:
            print(f"FAIL: incomplete or unsuccessful parser results for {host}", file=sys.stderr)
            return 1
        print(f"PASS: malformed PowerShell rejected by {host}")
    # Only the dedicated maintained synthetic test is executed. No Markdown
    # commands, AWS calls, downloaded scripts or policy modifications occur.
    runtime = subprocess.run(
        [hosts["5.1"], "-NoProfile", "-NonInteractive", "-File", str(fixture_path), "-Python", sys.executable],
        timeout=60, check=False,
    )
    if runtime.returncode != 0:
        print(f"FAIL: synthetic ownership fixture exited {runtime.returncode}", file=sys.stderr)
        return 1
    print("PASS: full AOS regression validation")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
