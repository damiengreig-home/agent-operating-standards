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

import yaml  # Pinned in requirements-validation.txt; safe YAML frontmatter parsing.

ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
PIPE = re.compile(r"^\s*\|")
DELIMITER = re.compile(r"^\s*\|(?:\s*:?-{1,}:?\s*\|)+\s*$")
LINK = re.compile(r"\[[^\]\n]+\]\(([^)\s]+)(?:\s+[^)]*)?\)")
REFERENCE = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(\S+)")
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
            host = "7.6"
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



# Source-only, fixed AOS CI contract. Exclusions require a reviewed rationale.
CI_EXCLUDED_TEST_MODULES = {}
CI_EXPECTED_JOBS = {
    "validate": "windows-latest",
    "test-selective-skills": "ubuntu-latest",
}


def check_ci_test_discoverability(workflow_source, tracked_files, exclusions=None):
    """Require every tracked tests/test_*.py module in an existing CI job.

    This detects unselected source tests; it does not establish that a test
    meaningfully asserts a contract or that provider behaviour was exercised.
    """
    from fnmatch import fnmatchcase
    import shlex

    errors = []
    eligible = {
        path for path in tracked_files
        if PurePosixPath(path).parent == PurePosixPath("tests")
        and PurePosixPath(path).name.startswith("test_")
        and path.endswith(".py")
    }
    excluded = CI_EXCLUDED_TEST_MODULES if exclusions is None else exclusions
    for path, reason in sorted(excluded.items()):
        if path not in eligible:
            errors.append(f"CI test exclusion refers to absent/ineligible module: {path}")
        if not isinstance(reason, str) or len(reason.strip()) < 12:
            errors.append(f"CI test exclusion needs a specific reviewable rationale: {path}")

    try:
        document = yaml.safe_load(workflow_source)
    except yaml.YAMLError as exc:
        return [f".github/workflows/validate.yml: invalid YAML: {exc}"]
    if not isinstance(document, dict) or not isinstance(document.get("jobs"), dict):
        return [".github/workflows/validate.yml: missing CI jobs mapping"]
    jobs = document["jobs"]
    selected = {}
    for job_name, runner in CI_EXPECTED_JOBS.items():
        job = jobs.get(job_name)
        if not isinstance(job, dict):
            errors.append(f"CI: missing required job {job_name}")
            continue
        if job.get("runs-on") != runner:
            errors.append(f"CI: {job_name} must retain its {runner} runner boundary")
        steps = job.get("steps")
        if not isinstance(steps, list):
            errors.append(f"CI: {job_name} has no steps")
            continue
        if job_name == "validate" and not any(
            isinstance(step, dict)
            and str(step.get("run", "")).strip() == "python scripts/validate.py"
            for step in steps
        ):
            errors.append("CI: Windows validate job must execute python scripts/validate.py")
        for step in steps:
            if not isinstance(step, dict):
                continue
            for command in str(step.get("run", "")).splitlines():
                if not re.search(r"(?:^|\s)-m\s+unittest\s+discover\b", command):
                    continue
                try:
                    tokens = shlex.split(command.strip())
                except ValueError:
                    tokens = []
                if (len(tokens) != 9
                        or tokens[:6] not in (
                            ["python", "-m", "unittest", "discover", "-s", "tests"],
                            ["python3", "-m", "unittest", "discover", "-s", "tests"],
                        )
                        or tokens[6] != "-p" or tokens[8] != "-v"
                        or not tokens[7].startswith("test_")
                        or not tokens[7].endswith(".py")):
                    errors.append(f"CI: unsupported test discovery command in {job_name}")
                    continue
                pattern = tokens[7]
                matching = sorted(
                    path for path in eligible
                    if fnmatchcase(PurePosixPath(path).name, pattern)
                )
                if not matching:
                    errors.append(f"CI: {job_name} selects no eligible modules with {pattern}")
                for path in matching:
                    selected.setdefault(path, []).append(job_name)
    for path in sorted(eligible):
        assignments = selected.get(path, [])
        if path in excluded and assignments:
            errors.append(f"CI: excluded test module is still selected: {path}")
        elif path not in excluded and not assignments:
            errors.append(f"CI: eligible test module not executed by either job: {path}")
        elif len(assignments) > 1:
            errors.append(f"CI: duplicate test module selection: {path} ({', '.join(assignments)})")
    return errors


CANONICAL_ENTRY_LINKS = {
    "AGENTS.md": {"README.md", "HANDOFF.md", "docs/ROADMAP.md",
                  "docs/DECISIONS.md", "docs/CHANGELOG.md"},
    "README.md": {"AGENTS.md", "HANDOFF.md", "docs/ROADMAP.md",
                  "docs/DECISIONS.md", "docs/CHANGELOG.md"},
    "HANDOFF.md": {"AGENTS.md", "docs/ROADMAP.md",
                   "docs/DECISIONS.md", "docs/CHANGELOG.md"},
}


def _visible_markdown_lines(source):
    """Ignore fenced examples, including links and headings inside them."""
    opening = None
    for line in source.splitlines():
        fence = FENCE.match(line)
        if fence:
            if opening is None:
                opening = fence[1]
            elif (fence[1][0] == opening[0]
                  and len(fence[1]) >= len(opening) and not fence[2].strip()):
                opening = None
            yield ""
        else:
            yield line if opening is None else ""


def _local_targets(path, source):
    """Yield bounded inline and reference links in authored Markdown."""
    for number, line in enumerate(_visible_markdown_lines(source), 1):
        targets = [match[1] for match in LINK.finditer(line)]
        reference = REFERENCE.match(line)
        if reference:
            targets.append(reference[1])
        for target in targets:
            parsed = urlsplit(target.strip("<>"))
            if parsed.scheme or parsed.netloc:
                continue
            resolved = (posixpath.normpath(
                posixpath.join(posixpath.dirname(path), unquote(parsed.path)))
                if parsed.path else path)
            yield number, resolved, unquote(parsed.fragment), target


def check_canonical_entry_links(sources):
    """Check this AOS repo's canonical entry points, not downstream schemas."""
    errors = []
    required = set(CANONICAL_ENTRY_LINKS)
    required.update({"docs/ROADMAP.md", "docs/DECISIONS.md", "docs/CHANGELOG.md"})
    for path in sorted(required - sources.keys()):
        errors.append(f"AOS: missing canonical root/docs entry point: {path}")
    for source_path, expected in CANONICAL_ENTRY_LINKS.items():
        if source_path not in sources:
            continue
        linked = {
            target for _, target, _, _ in
            _local_targets(source_path, sources[source_path])
        }
        for target in sorted(expected - linked):
            errors.append(f"{source_path}: missing canonical entry link to {target}")
    return errors


def _fragment_ids(source):
    """Support GitHub-style ASCII ATX headings, duplicates and <a id=...>."""
    seen, ids = {}, set()
    for line in _visible_markdown_lines(source):
        for match in re.finditer(r'<a\s+id=["\x27]([A-Za-z0-9_-]+)["\x27]\s*>\s*</a>', line):
            ids.add(match[1])
        heading = re.match(r"^ {0,3}#{1,6}\s+(.+?)\s*$", line)
        if not heading:
            continue
        content = re.sub(r"\s+#+\s*$", "", heading[1])
        content = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", content)
        content = re.sub(r"<[^>]+>", "", content)
        content = re.sub(r"[\x60*_~]", "", content)
        slug = re.sub(r"[^a-z0-9 _-]", "", content.casefold()).replace(" ", "-")
        if not slug:
            continue
        index = seen.get(slug, 0)
        seen[slug] = index + 1
        ids.add(slug if index == 0 else f"{slug}-{index}")
    return ids


def check_markdown_fragments(sources):
    """Check links to local authored .md fragments in bounded GFM syntax.

    External URLs, directories and imported vendor Markdown are not covered.
    Local fragments must be ASCII slug/explicit-anchor IDs. Code fences are
    excluded; no external renderer, network or example execution is involved.
    """
    errors = []
    identifiers = {path: _fragment_ids(source) for path, source in sources.items()}
    for path, source in sources.items():
        for number, target, fragment, raw in _local_targets(path, source):
            if "#" not in raw or not target.endswith(".md") or target not in sources:
                continue
            if not re.fullmatch(r"[A-Za-z0-9_-]+", fragment):
                errors.append(f"{path}:{number}: unsupported local Markdown fragment: {raw}")
            elif fragment not in identifiers[target]:
                errors.append(f"{path}:{number}: missing local Markdown fragment: {raw}")
    return errors

class UniqueKeyLoader(yaml.SafeLoader):
    """Safe YAML loader that refuses duplicate mapping keys at every depth."""


def _unique_mapping(loader, node):
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=True)
        if not isinstance(key, str) or key in mapping:
            raise yaml.constructor.ConstructorError(
                "while reading frontmatter", node.start_mark,
                "duplicate or non-text metadata key", key_node.start_mark,
            )
        mapping[key] = loader.construct_object(value_node, deep=True)
    return mapping


UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _unique_mapping)


def read_frontmatter(path, source):
    """Return parsed YAML metadata and errors; never execute YAML object tags."""
    lines = source.splitlines()
    if not lines or lines[0] != "---":
        return None, [f"{path}: missing opening YAML frontmatter delimiter"]
    try:
        end = lines.index("---", 1)
    except ValueError:
        return None, [f"{path}: missing closing YAML frontmatter delimiter"]
    if not any(line.strip() for line in lines[end + 1:]):
        return None, [f"{path}: missing instruction body"]
    try:
        metadata = yaml.load("\n".join(lines[1:end]), Loader=UniqueKeyLoader)
    except yaml.YAMLError as exc:
        return None, [f"{path}: invalid YAML frontmatter ({type(exc).__name__})"]
    if not isinstance(metadata, dict):
        return None, [f"{path}: YAML frontmatter must be a mapping"]
    return metadata, []


def _text(value, maximum):
    return isinstance(value, str) and 0 < len(value.strip()) <= maximum


def check_skill(path, source):
    """Validate Agent Skills metadata without inventing provider permissions."""
    metadata, errors = read_frontmatter(path, source)
    if metadata is None:
        return errors
    name = metadata.get("name")
    if (not _text(name, 64) or
            re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) is None or
            name != PurePosixPath(path).parent.name):
        errors.append(f"{path}: skill name must be a 1-64 character lowercase slug matching its directory")
    if not _text(metadata.get("description"), 1024):
        errors.append(f"{path}: skill description must contain 1-1024 characters")
    if "compatibility" in metadata and not _text(metadata["compatibility"], 500):
        errors.append(f"{path}: compatibility must be a non-empty string of at most 500 characters")
    if "license" in metadata and not _text(metadata["license"], 4096):
        errors.append(f"{path}: license must be a non-empty string")
    if "allowed-tools" in metadata:
        value = metadata["allowed-tools"]
        # Metadata structure only: this grants no provider tool permission.
        valid = (
            _text(value, 4096) if isinstance(value, str)
            else (
                isinstance(value, list) and 0 < len(value) <= 64
                and all(_text(item, 128) for item in value)
                and sum(len(item) for item in value if isinstance(item, str)) <= 4096
            )
        )
        if not valid:
            errors.append(f"{path}: allowed-tools must be non-empty text or a bounded list of non-empty text entries")
    if "metadata" in metadata and (
            not isinstance(metadata["metadata"], dict)
            or any(not isinstance(k, str) or not isinstance(v, str)
                   for k, v in metadata["metadata"].items())):
        errors.append(f"{path}: optional metadata must map text keys to text values")
    return errors


def check_copilot_instructions(path, source):
    """Validate auto-matched GitHub Copilot repository instruction metadata."""
    if not path.endswith(".instructions.md"):
        return [f"{path}: Copilot path-scoped file must end in .instructions.md"]
    metadata, errors = read_frontmatter(path, source)
    if metadata is None:
        return errors
    for field in ("name", "description"):
        if field in metadata and not _text(metadata[field], 4096):
            errors.append(f"{path}: optional {field} must be non-empty text")
    patterns = metadata.get("applyTo")
    if not _text(patterns, 4096):
        errors.append(f"{path}: auto-matched Copilot instructions require a non-empty applyTo glob string")
    else:
        for pattern in patterns.split(","):
            glob = pattern.strip()
            if (not glob or glob.startswith("/") or "\\" in glob or
                    any(piece in (".", "..") for piece in glob.split("/")) or
                    any(char in glob for char in ("\x00", "\r", "\n"))):
                errors.append(f"{path}: applyTo contains an empty, absolute or unsafe glob")
                break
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




# AOS-owned source check only; this function never writes a checkpoint.
HANDOFF_SECTIONS = (
    "Project context", "Current execution state", "Completed and verified",
    "Remaining work and dependencies", "Consequential decisions and authority",
    "Git, PR and acceptance state", "Resumption instructions", "Authoritative references",
)
HANDOFF_FIELDS = (
    "Repository", "Observed at", "Current or last completed work package",
    "Status", "Validation and acceptance", "Remaining in authorised scope",
    "Current permission boundaries",
)


def check_handoff_checkpoint(source):
    """Check required snapshot structure, terminal invariants and obvious leaks."""
    errors = []
    for section in HANDOFF_SECTIONS:
        if len(re.findall(r"(?m)^## " + re.escape(section) + r"\s*$", source)) != 1:
            errors.append("HANDOFF.md: missing/repeated section: " + section)
    for label in HANDOFF_FIELDS:
        matched = re.findall(
            r"(?m)^-\s+\*\*" + re.escape(label) + r":\*\*[ \t]*(.*)$", source
        )
        if len(matched) != 1 or not matched[0].strip():
            errors.append("HANDOFF.md: missing/repeated/empty field: " + label)
    observed = re.search(r"(?m)^-\s+\*\*Observed at:\*\*[ \t]*(.*)$", source)
    if observed and not re.search(r"\b20\d{2}-\d{2}-\d{2}\b", observed.group(1)):
        errors.append("HANDOFF.md: dated evidence observation required")
    next_action = re.findall(
        r"(?m)^-\s+\*\*Next authorised (?:implementation )?action:\*\*[ \t]*(.*)$",
        source,
    )
    if len(next_action) != 1 or not next_action[0].strip():
        errors.append("HANDOFF.md: missing/repeated/empty next authorised action")
    status = re.search(r"(?m)^-\s+\*\*Status:\*\*[ \t]*`?([a-z-]+)", source)
    valid = {"active", "blocked", "paused", "awaiting-owner-review", "no-active-work"}
    if not status or status.group(1) not in valid:
        errors.append("HANDOFF.md: unknown checkpoint status")
    elif status.group(1) == "no-active-work":
        remaining = re.search(r"(?m)^-\s+\*\*Remaining in authorised scope:\*\*[ \t]*(.*)$", source)
        if not remaining or not re.match(r"(?i)^None\b", remaining.group(1)):
            errors.append("HANDOFF.md: terminal remaining work must be None")
        if len(next_action) == 1 and not re.match(r"(?i)^None\b", next_action[0]):
            errors.append("HANDOFF.md: terminal next authorised action must be None")
        if re.search(
            r"(?i)\b(?:pending owner merge|awaiting owner (?:review|merge)|"
            r"feature-branch implementation pending|this PR (?:is )?"
            r"(?:open|not merged|awaiting)|"
            r"no merge has been performed under this work package)\b", source
        ):
            errors.append("HANDOFF.md: terminal carrying-PR status is transient")
    if re.search(r"(?i)\[(?:TODO|replace with|insert here)\b", source):
        errors.append("HANDOFF.md: incomplete placeholder")
    for match in re.finditer(
        r"(?im)\b(?:api[_-]?key|access[_-]?token|client[_-]?secret|"
        r"password|private[_-]?key)\s*[:=]\s*(\S+)", source
    ):
        value = match.group(1).strip(chr(39) + chr(34) + chr(96)).lower()
        if value not in {"none", "unknown", "redacted", "[redacted]", "<redacted>", "not"}:
            errors.append("HANDOFF.md: possible credential assignment (value suppressed)")
            break
    if re.search(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|AKIA[A-Z0-9]{16})\b", source):
        errors.append("HANDOFF.md: possible credential marker (value suppressed)")
    return errors



# AOS-owned session-transfer source contract; no transfer is generated here.
SESSION_TRANSFER_SKILL = "skills/custom/session-transfer/SKILL.md"
SESSION_TRANSFER_TEMPLATES = {
    "skills/custom/session-transfer/references/HANDOVER.template.md": (
        "Identity and owner", "Goal and bounded outcome",
        "Verified inputs and prerequisites", "Constraints and exclusions",
        "Executable plan and acceptance",
    ),
    "skills/custom/session-transfer/references/HANDBACK.template.md": (
        "Identity and scope", "Delivered outcomes and evidence",
        "Git, review and integration", "Remaining work and decisions",
    ),
}
SESSION_TRANSFER_REQUIRED_FIELDS = {
    "HANDOVER.template.md": (
        "Work package / title", "Owner / target session and product", "Objective",
        "Sole writable repository and paths", "Permitted actions and owner authority",
        "Baseline and observation date", "Applicable skills and compatibility",
        "Dependencies and readiness", "Out of scope", "Acceptance criteria",
        "Validation and evidence", "Return path / next authorised action",
    ),
    "HANDBACK.template.md": (
        "Work package / title", "Authorised scope and exclusions",
        "Actual completed deliverables", "Evidence and authoritative references",
        "Tests observed and results", "Assurance level / limitations",
        "Repository / branch / revision", "PR / CI / review state",
        "Owner acceptance / merge / deployment", "Remaining / blockers",
        "Questions for the owner", "Review and authorisation gate",
        "Recommended next task and session disposition",
    ),
}


def check_session_transfer_contract(sources):
    """Bounded structural check; cannot verify owner intent or client behaviour."""
    errors = []
    skill = sources.get(SESSION_TRANSFER_SKILL)
    if skill is None:
        errors.append(SESSION_TRANSFER_SKILL + ": missing AOS-owned session transfer skill")
    else:
        for phrase in (
            "explicit owner request", "No request, no transfer",
            "ordinary task completion", "never edits it",
            "owner-coordinated ChatGPT Web", "Codex or ChatGPT Work",
        ):
            if phrase.casefold() not in skill.casefold():
                errors.append(SESSION_TRANSFER_SKILL + ": missing source gate: " + phrase)
    for path, headings in SESSION_TRANSFER_TEMPLATES.items():
        content = sources.get(path)
        if content is None:
            errors.append(path + ": missing independently versioned template")
            continue
        versions = re.findall(
            r"(?m)^> Template version: (\d+\.\d+)\s*$", content
        )
        if len(versions) != 1:
            errors.append(path + ": expected exactly one numeric template version")
        for heading in headings:
            if len(re.findall(r"(?m)^## " + re.escape(heading) + r"\s*$", content)) != 1:
                errors.append(path + ": missing/repeated section: " + heading)
        for field in SESSION_TRANSFER_REQUIRED_FIELDS[PurePosixPath(path).name]:
            matches = re.findall(
                r"(?m)^- \*\*" + re.escape(field) + r":\*\*\s*(.*)$",
                content,
            )
            if len(matches) != 1 or not matches[0].strip():
                errors.append(path + ": missing/repeated/empty field: " + field)
    return errors



# AOS-specific allocator contract. Markdown prose is not an allocation.
PACKAGE_ID = re.compile(r"^AOS-([A-Z]{2,4})-(\d{3,})$")
ACTIVE_PACKAGE = re.compile(r"^#{2,6}\s+(AOS-[A-Z]{2,4}-\d{3,})\s+\|")
ALLOCATIONS_HEADING = "## Work-package allocations"
ALLOCATIONS_HEADER = ("Identifier", "Workstream", "Intended outcome")


def _roadmap_cells(line):
    """Read ordinary unescaped pipe cells; do not parse arbitrary Markdown."""
    line = line.strip()
    if not line.startswith("|") or not line.endswith("|"):
        return None
    return tuple(cell.strip() for cell in line[1:-1].split("|"))


def _is_allocator_header(cells):
    """Recognise competing allocation registers, not mapping/detail tables."""
    if not cells:
        return False
    labels = tuple(re.sub(r"[*\x60]", "", cell).strip().casefold() for cell in cells)
    if labels[0] == "identifier" and (
        "workstream" in labels or any("outcome" in label for label in labels)
    ):
        return True
    return ("work package" in labels and
            any("outcome" in label or "execution authority" in label
                for label in labels))


def check_roadmap_allocations(source):
    """Validate AOS's established allocator and explicitly active headings.

    Detailed workstream headings are declarations. Narrative/historical package
    mentions and reference/mapping tables do not allocate IDs. An expressly
    proposed row reserves no active package or implementation authority.
    """
    path = "docs/ROADMAP.md"
    lines = source.splitlines()
    # Markdown code examples are not active allocations or competing tables.
    # Preserve line numbers for diagnostics while excluding fenced contents.
    visible = list(lines)
    opened = None
    for index, line in enumerate(lines):
        fence = FENCE.match(line)
        if opened is None and fence:
            opened = fence[1]
            visible[index] = ""
        elif opened is not None:
            visible[index] = ""
            if (fence and fence[1][0] == opened[0]
                    and len(fence[1]) >= len(opened) and not fence[2].strip()):
                opened = None
    lines = visible
    errors = []
    headings = [i for i, line in enumerate(lines)
                if line.strip() == ALLOCATIONS_HEADING]
    if len(headings) != 1:
        return [f"{path}: expected exactly one {ALLOCATIONS_HEADING} heading"]
    start = headings[0]
    end = next((i for i in range(start + 1, len(lines))
                if lines[i].startswith("## ")), len(lines))
    headers = [i for i in range(start + 1, end)
               if _roadmap_cells(lines[i]) == ALLOCATIONS_HEADER]
    if len(headers) != 1:
        errors.append(f"{path}:{start + 1}: expected exactly one canonical allocation table")
        return errors
    header = headers[0]
    if header + 1 >= end or not DELIMITER.fullmatch(lines[header + 1]):
        errors.append(f"{path}:{header + 1}: missing allocation table delimiter")
        return errors
    allocated = {}
    proposed = {}
    last_allocated = 0
    seen_proposed = False
    table_end = header + 2
    while table_end < end and _roadmap_cells(lines[table_end]) is not None:
        cells = _roadmap_cells(lines[table_end])
        line_number = table_end + 1
        if len(cells) != 3:
            errors.append(f"{path}:{line_number}: allocation row must have three cells")
            table_end += 1
            continue
        label, workstream, outcome = cells
        is_proposed = label.startswith("**Proposed:**")
        if is_proposed:
            label = label[len("**Proposed:**"):].strip()
        marked_unallocated = label.endswith("(unallocated)")
        if marked_unallocated:
            label = label[:-len("(unallocated)")].strip()
        if not label.startswith(chr(96)) or not label.endswith(chr(96)):
            errors.append(f"{path}:{line_number}: malformed allocation identifier cell")
            table_end += 1
            continue
        identifier = label[1:-1]
        match = PACKAGE_ID.fullmatch(identifier)
        if not match:
            errors.append(f"{path}:{line_number}: invalid package identifier {identifier}")
            table_end += 1
            continue
        stream, sequence = match.group(1), int(match.group(2))
        stream_label = re.match(r"^([A-Z]{2,4})(?:\s*,|\s*$)", workstream)
        if not stream_label or stream_label.group(1) != stream:
            errors.append(f"{path}:{line_number}: {identifier} workstream mismatch")
        if not outcome:
            errors.append(f"{path}:{line_number}: {identifier} missing intended outcome")
        if is_proposed != marked_unallocated:
            errors.append(f"{path}:{line_number}: {identifier} proposal requires both Proposed and (unallocated)")
        if identifier in allocated or identifier in proposed:
            errors.append(f"{path}:{line_number}: duplicate allocation identifier {identifier}")
        elif is_proposed:
            seen_proposed = True
            proposed[identifier] = line_number
            if sequence <= last_allocated:
                errors.append(f"{path}:{line_number}: proposed {identifier} reuses allocated sequence")
        else:
            allocated[identifier] = line_number
            if seen_proposed:
                errors.append(f"{path}:{line_number}: allocated {identifier} follows proposed candidate")
            if sequence != last_allocated + 1:
                errors.append(f"{path}:{line_number}: allocation sequence expected {last_allocated + 1:03d}, got {identifier}")
            last_allocated = sequence
        table_end += 1
    if not allocated:
        errors.append(f"{path}:{header + 1}: canonical allocation table has no allocated packages")

    # Reject other allocator headers and rows structurally resembling misplaced
    # allocation entries. Specialist mapping tables and prose are not allocators.
    for index, line in enumerate(lines):
        if header <= index < table_end:
            continue
        cells = _roadmap_cells(line)
        if cells is None:
            continue
        if _is_allocator_header(cells):
            errors.append(f"{path}:{index + 1}: competing allocation table")
        if (len(cells) >= 3 and
                PACKAGE_ID.fullmatch(cells[0].strip(chr(96))) and
                re.match(r"^[A-Z]{2,4}(?:\s*,|\s*$)", cells[1])):
            errors.append(f"{path}:{index + 1}: misplaced allocation row outside canonical table")

    declared = {}
    for index, line in enumerate(lines):
        match = ACTIVE_PACKAGE.match(line)
        if not match:
            continue
        identifier = match.group(1)
        if identifier in declared:
            errors.append(f"{path}:{index + 1}: repeated active package heading {identifier}")
        declared[identifier] = index + 1
        if identifier in proposed:
            errors.append(f"{path}:{index + 1}: proposed/unallocated {identifier} has active heading")
        elif identifier not in allocated:
            errors.append(f"{path}:{index + 1}: active package {identifier} missing canonical allocation")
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
    _, runnable = scan_markdown("README.md", "\x60\x60\x60powershell\n$value = 1\n\x60\x60\x60\n", inv)
    if len(runnable) != 1 or runnable[0][0] != "7.6":
        raise RuntimeError("PowerShell fences must target 7.6")
    if check_skill("skills/test/SKILL.md", "---\nname: test\ndescription: Example\n---\nBody"):
        raise RuntimeError("valid skill fixture rejected")
    folded = "---\nname: test\ndescription: >-\n  Use when handling\n  source evidence.\nmetadata:\n  owner: example\n---\nBody"
    if check_skill("skills/test/SKILL.md", folded):
        raise RuntimeError("valid YAML folded description and metadata mapping rejected")
    invalid_skills = (
        ("skills/bad--name/SKILL.md", "---\nname: bad--name\ndescription: Example\n---\nBody"),
        ("skills/test/SKILL.md", "---\nname: test\ndescription: " + "x" * 1025 + "\n---\nBody"),
        ("skills/test/SKILL.md", "---\nname: test\ndescription: 'unclosed\n---\nBody"),
        ("skills/test/SKILL.md", "---\nname: test\nname: test\ndescription: Example\n---\nBody"),
        ("skills/test/SKILL.md", "---\nname: test\ndescription: !!python/object/apply:os.system ['echo unsafe']\n---\nBody"),
        ("skills/test/SKILL.md", "---\nname: test\ndescription: 3\n---\nBody"),
        ("skills/test/SKILL.md", "---\nname: test\ndescription: Example\ncompatibility: " + "x" * 501 + "\n---\nBody"),
        ("skills/test/SKILL.md", "---\nname: test\ndescription: Example\nmetadata:\n  owner: [wrong-type]\n---\nBody"),
        ("skills/test/SKILL.md", "---\nname: test\ndescription: Example\n---\n"),
    )
    for path, bad in invalid_skills:
        if not check_skill(path, bad):
            raise RuntimeError("negative skill frontmatter fixture missed: " + path)
    instruction_path = ".github/instructions/python-tests.instructions.md"
    if check_copilot_instructions(
            instruction_path, "---\napplyTo: 'tests/**/*.py, src/**/*.py'\n---\nUse tests."):
        raise RuntimeError("valid Copilot applyTo frontmatter rejected")
    invalid_instructions = (
        "Use tests.",
        "---\ndescription: Test guidance\n---\nUse tests.",
        "---\napplyTo: 'tests/**/*.py,'\n---\nUse tests.",
        "---\napplyTo: ../outside/*.py\n---\nUse tests.",
        "---\napplyTo: [tests/**/*.py]\n---\nUse tests.",
    )
    for bad in invalid_instructions:
        if not check_copilot_instructions(instruction_path, bad):
            raise RuntimeError("negative Copilot frontmatter fixture missed")
    if not check_themes("", inv):
        raise RuntimeError("missing theme inventory accepted")
    if not check_helper("unmarked", "unmarked"):
        raise RuntimeError("missing shared fixture helper accepted")
    print("PASS: static positive and negative fixtures")


PARSER = r"""
$ErrorActionPreference = 'Stop'
if ($PSVersionTable.PSVersion.Major -ne 7 -or
    $PSVersionTable.PSVersion.Minor -lt 6 -or
    $PSVersionTable.PSEdition -ne 'Core') {
    throw 'PowerShell 7.6 or newer PowerShell 7 is required.'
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
    command = base64.b64encode(PARSER.encode("utf-16-le")).decode("ascii")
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


VENDOR_PREFIX = "skills/softaworks/agent-toolkit/"
VENDOR_SOURCE = "softaworks/agent-toolkit"


def validate_vendor_snapshot(root, tracked_files):
    """Validate immutable imported source without imposing AOS editorial rules.

    Upstream references, examples, tables, provider-specific optional metadata,
    and executable snippets are preserved verbatim, never executed or rewritten.
    This is a provenance/structural check, not a safety approval of instructions.
    """
    import hashlib

    imported = {p for p in tracked_files if p.startswith(VENDOR_PREFIX)}
    if not imported:
        return []  # Before first import the managed directory need not exist.
    errors = []
    required = {
        VENDOR_PREFIX + "LICENSE",
        VENDOR_PREFIX + "README.md",
        VENDOR_PREFIX + "manifest.json",
        VENDOR_PREFIX + "dependency-audit.json",
    }
    for missing in sorted(required - imported):
        errors.append(f"imported softaworks snapshot is missing {missing}")
    manifest_path = VENDOR_PREFIX + "manifest.json"
    if manifest_path not in imported:
        return errors

    try:
        manifest = json.loads((root / manifest_path).read_text(encoding="utf-8"))
    except (ValueError, OSError) as exc:
        return errors + [f"{manifest_path}: invalid or inaccessible JSON ({type(exc).__name__})"]
    if not isinstance(manifest, dict):
        return errors + [f"{manifest_path}: must contain a JSON object"]
    if manifest.get("source_repository") != VENDOR_SOURCE:
        errors.append(f"{manifest_path}: unexpected upstream repository")
    if manifest.get("source_ref") != "refs/heads/main":
        errors.append(f"{manifest_path}: expected upstream refs/heads/main")
    sha = manifest.get("source_commit")
    if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}", sha):
        errors.append(f"{manifest_path}: source_commit must be a 40-character SHA")

    selected = manifest.get("selected_skills")
    valid_selection = (
        isinstance(selected, list) and 0 < len(selected) <= 100
        and all(isinstance(name, str)
                and len(name) <= 64
                and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)
                for name in selected)
        and selected == sorted(set(selected))
    )
    if not valid_selection:
        errors.append(f"{manifest_path}: invalid, empty, duplicate or unsorted selected_skills")
        selected = []
    selected_set = set(selected)

    declared = manifest.get("file_sha256")
    if not isinstance(declared, dict) or not all(
        isinstance(path, str) and isinstance(digest, str)
        and re.fullmatch(r"[0-9a-f]{64}", digest)
        and path and not path.startswith("/")
        and "\\" not in path and "//" not in path
        and all(segment not in ("", ".", "..") for segment in path.split("/"))
        for path, digest in declared.items()
    ):
        errors.append(f"{manifest_path}: file_sha256 must map canonical relative paths to SHA-256 digests")
        return errors

    actual_files = imported - {VENDOR_PREFIX + "manifest.json", VENDOR_PREFIX + "README.md", VENDOR_PREFIX + "dependency-audit.json"}
    expected_files = {VENDOR_PREFIX + path for path in declared}
    for missing in sorted(expected_files - actual_files):
        errors.append(f"{manifest_path}: declared file missing: {missing}")
    for extra in sorted(actual_files - expected_files):
        errors.append(f"{manifest_path}: unmanifested file: {extra}")
    if "LICENSE" not in declared:
        errors.append(f"{manifest_path}: missing upstream LICENSE digest")

    for tracked in sorted(actual_files):
        rel = tracked[len(VENDOR_PREFIX):]
        first = rel.split("/", 1)[0]
        if first != "LICENSE" and first not in selected_set:
            errors.append(f"{tracked}: source not included in selected_skills")
        target = root / tracked
        node = target
        while node != root:
            if node.is_symlink():
                errors.append(f"{tracked}: symlinked imported source is prohibited")
                break
            node = node.parent
        else:
            if tracked in expected_files:
                try:
                    digest = hashlib.sha256(target.read_bytes()).hexdigest()
                    if declared[rel] != digest:
                        errors.append(f"{tracked}: content does not match manifest SHA-256")
                except OSError as exc:
                    errors.append(f"{tracked}: cannot hash imported source ({type(exc).__name__})")

    report_path = VENDOR_PREFIX + "dependency-audit.json"
    if report_path in imported:
        try:
            report = json.loads((root / report_path).read_text(encoding="utf-8"))
        except (ValueError, OSError) as exc:
            errors.append(f"{report_path}: unreadable dependency audit ({type(exc).__name__})")
        else:
            if not isinstance(report, dict) or report.get("format") != "repo-dependencies-1.0":
                errors.append(f"{report_path}: unexpected report format")
            elif not isinstance(report.get("references"), list):
                errors.append(f"{report_path}: missing dependency reference inventory")
            else:
                for record in report["references"]:
                    keys = ("source", "reference", "target", "kind", "status")
                    if not isinstance(record, dict) or any(
                        not isinstance(record.get(key), str) for key in keys
                    ):
                        errors.append(f"{report_path}: malformed dependency record")
                        continue
                    source, target, status = (
                        record["source"], record["target"], record["status"]
                    )
                    if not any(source.startswith(f"skills/{name}/") for name in selected_set):
                        errors.append(f"{report_path}: source outside approved selection: {source}")
                    if status == "included":
                        if target != "LICENSE" and not any(
                            target == f"skills/{name}" or target.startswith(f"skills/{name}/")
                            for name in selected_set
                        ):
                            errors.append(f"{report_path}: target outside selection: {target}")
                        elif target != "LICENSE":
                            relative = target[len("skills/"):]
                            if relative not in declared and not any(
                                key.startswith(relative.rstrip("/") + "/") for key in declared
                            ):
                                errors.append(f"{report_path}: included target missing from snapshot: {target}")
                    elif status in ("outside-selection", "unsafe-upstream-symlink"):
                        errors.append(f"{report_path}: unapproved dependency: {source} -> {target}")
                    elif status not in (
                        "absent-upstream", "outside-repo", "invalid-repo-path"
                    ):
                        errors.append(f"{report_path}: unknown dependency status: {status}")

    for name in selected:
        skill_path = VENDOR_PREFIX + name + "/SKILL.md"
        if skill_path not in actual_files:
            errors.append(f"{skill_path}: selected skill missing SKILL.md")
            continue
        if (root / skill_path).is_symlink():
            continue
        try:
            source = (root / skill_path).read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{skill_path}: cannot read frontmatter ({type(exc).__name__})")
            continue
        metadata, issues = read_frontmatter(skill_path, source)
        errors.extend(issues)
        if metadata is None:
            continue
        if metadata.get("name") != name:
            errors.append(f"{skill_path}: frontmatter name must match the selected slug")
        if not _text(metadata.get("description"), 1024):
            errors.append(f"{skill_path}: frontmatter description must be non-empty text of at most 1024 characters")
        # The source may use a provider-specific list for experimental
        # allowed-tools. Do not turn it into an AOS execution permission.

    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--static-only", action="store_true",
                        help="explicitly run partial source checks only; not full validation")
    args = parser.parse_args()
    static_self_test()
    files, inventory = tracked_inventory(ROOT)
    errors, scripts = [], []
    errors.extend(validate_vendor_snapshot(ROOT, files))
    sources = {}
    for path in sorted(p for p in files if p.endswith(".md")
                       and not p.startswith(VENDOR_PREFIX)):
        source = (ROOT / path).read_text(encoding="utf-8")
        sources[path] = source
        found, examples = scan_markdown(path, source, inventory)
        errors.extend(found)
        scripts.extend(examples)
        if PurePosixPath(path).name == "SKILL.md":
            errors.extend(check_skill(path, source))
        if path.startswith(".github/instructions/") and path.endswith(".md"):
            errors.extend(check_copilot_instructions(path, source))
    if "skills/custom/handoff/SKILL.md" not in sources:
        errors.append("missing canonical handoff skill")
    errors.extend(check_ci_test_discoverability(
        (ROOT / ".github/workflows/validate.yml").read_text(encoding="utf-8"), files))
    errors.extend(check_canonical_entry_links(sources))
    errors.extend(check_markdown_fragments(sources))
    errors.extend(check_session_transfer_contract(sources))
    errors.extend(check_roadmap_allocations(sources.get("docs/ROADMAP.md", "")))
    if "HANDOFF.md" not in sources:
        errors.append("missing root HANDOFF.md checkpoint")
    else:
        errors.extend(check_handoff_checkpoint(sources["HANDOFF.md"]))
    entry = sources.get("core/operating-principles.md", "")
    errors.extend(check_themes(entry, inventory))
    fixture_path = ROOT / "tests/temporary-file-ownership.ps1"
    fixture = fixture_path.read_text(encoding="utf-8")
    development = sources.get("core/development.md", "")
    errors.extend(check_helper(development, fixture))
    scripts.append(("7.6", "tests/temporary-file-ownership.ps1", fixture))
    # Parse the target-host probe too: the outer example contains it as data.
    probes = re.findall(r"(?ms)^\s*\$policyProbe = @'\n(.*?)\n'@", development)
    if len(probes) != 1:
        errors.append("core/development.md: expected one target-host policy probe")
    else:
        scripts.append(("7.6", "core/development.md:policyProbe", probes[0]))
    if errors:
        for error in errors:
            print("FAIL:", error, file=sys.stderr)
        return 1
    print(f"PASS: AOS-owned Markdown, metadata, canonical themes and fixture parity ({len(sources)} Markdown files); imported snapshot provenance and selected-skill metadata checked separately")
    if args.static_only:
        print("PARTIAL ONLY: PowerShell syntax and ownership runtime checks NOT RUN")
        return 0

    hosts = {"7.6": shutil.which("pwsh.exe") or shutil.which("pwsh")}
    if not hosts["7.6"]:
        print("FAIL: full validation requires PowerShell 7.6 or newer 7.x (pwsh)", file=sys.stderr)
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
        [hosts["7.6"], "-NoProfile", "-NonInteractive", "-File", str(fixture_path), "-Python", sys.executable],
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
