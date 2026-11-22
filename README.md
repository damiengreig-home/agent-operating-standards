# agent-operating-standards

Provider-neutral **personal operating instructions** for AI development agents. Consistency across Codex and GitHub Copilot is the active priority; Claude Desktop Code is deferred.

## Start here

- [Canonical entry point](core/operating-principles.md) — stable user-level adapter target: six mandatory core themes and five task-triggered specialist themes.
- [Design](docs/DESIGN.md) — scope, architecture and loading approach.
- [Current execution handoff](HANDOFF.md) — context-rich project state and safe resumption instructions, including when no work is active.
- [Decision register](docs/DECISIONS.md) — owner decisions.
- [Change history](docs/CHANGELOG.md) — project evolution.
- [Assessment](docs/ASSESSMENT.md) — source findings and evidence limits.
- [Roadmap](docs/ROADMAP.md) — rollout and verification.
- [Provider notes](providers/) — `codex.md`, `copilot.md`, `claude.md`.
- [Guidance](guidance/README.md), [skills](skills/README.md), [selective softaworks sync](docs/SOFTAWORKS-SKILLS-SYNC.md) — optional reusable procedures; [external engineering skill integration](guidance/external-skills.md) defines proportionate, assessed capability selection (Superpowers initially); [handoff skill](skills/custom/handoff/SKILL.md) maintains source-controlled project execution checkpoints.

**Session and completion contract:** Every owner-facing completion begins with a [short plain-English explanation of what was done, why, the key choice, actual testing, practical impact and next action](core/reporting.md#in-plain-english-what-changed-and-why), then covers [six required evidence-focused items](core/reporting.md#required-completion-report-every-prompt); item six recommends reuse, a new bounded session or no further session, with a brief reason. [Product-aware coordination](core/prompting.md#product-aware-session-coordination) preserves master → child → master for the owner’s explicitly used ChatGPT Web construct; Codex and ChatGPT Work can recommend subsequent work directly. Transfer prompts require an explicit owner request in every product and imply neither chat creation nor tool delegation. The [handoff skill](skills/custom/handoff/SKILL.md) separately governs repository checkpoints.

**Authority:** These rules express user-generic preferences. Projects retain their architecture, product rules, specialist skills, release controls and justified local restrictions. Duplication alone never justifies inclusion.

**Status:** Earlier desktop tests demonstrated explicit traversal of the former eleven-theme baseline; the post-PR-#5 dbt-agentic-framework handoff pilot was owner-reported PASS on 2026-11-03. The 17 November AOS-GOV-013 assessment remains historical evidence. On 18 November, owner-supplied fresh-session screenshots show both Codex and Copilot retrieving the canonical entry and all six mandatory themes, applying Git guidance without a visible additional read, and providing six-part completion on both prompts. Initial retrieval and observable reuse PASS; configured native pointers and operational loading PASS with limitations (global injection not isolated from local discovery). Historical Copilot S4-1 FAIL remains; the exact fixture was not retested. Full specialist-trigger coverage, native handoff-skill discovery, automatic write-back and technical enforcement are unverified. See [provider assurance reconciliation](docs/DESIGN.md#aos-ops-014-provider-assurance-reconciliation). AOS is procedural governance, not a technical security boundary. No downstream rollout or production change is authorised.

**External engineering skills (AOS-GOV-015):** AOS defines portable engineering practices and governs optional provider-native Superpowers invocation and offline manual application from assessed local Git source (with permitted remote source as another fallback), using compatibility conditions and focused scenarios. No new mandatory theme, bundled library, runtime dependency, provider installation or downstream rollout. Native skill invocation and bootstrap compatibility remain unverified by this source change; see [compatibility guidance](guidance/external-skills.md).

## Focused regression validation

From a verified repository checkout, with Git, Python 3, the pinned `PyYAML` version from [validation requirements](requirements-validation.txt), and **PowerShell 7.7 or newer 7.x** available, run `python scripts/validate.py` and check its exit status. The [validator](scripts/validate.py) checks tracked Markdown fences, local links, contiguous pipe tables, skill metadata, the six-plus-five theme inventory, syntax of PowerShell 7.7 examples and the [maintained synthetic ownership fixture](tests/temporary-file-ownership.ps1). It never executes extracted operational commands, accesses AWS or changes policy. `--static-only` is partial and does not establish PowerShell syntax or runtime acceptance. Missing full-validation capability or a failed fixture fails the full run. The non-deploying [Windows CI](.github/workflows/validate.yml) stages a SHA-256-verified, official PowerShell 7.7.0 archive before running the same validator.

Executable `powershell` fences target PowerShell 7.7 or newer 7.x by default. Use `powershell-fragment` followed by a reason only for deliberately incomplete illustrative examples, not to exempt runnable code. The validator parses PowerShell examples but runs only its synthetic fixture.

**Selective upstream skills (AOS-GOV-023):** AOS-owned reusable skills are under [`skills/custom/`](skills/custom/handoff/SKILL.md), while reviewed, generated snapshots selected from softaworks/agent-toolkit are maintained only under `skills/softaworks/agent-toolkit/`. The [daily/manual GitHub-native synchronisation workflow](.github/workflows/sync-softaworks-skills.yml) and [operations/retirement runbook](docs/SOFTAWORKS-SKILLS-SYNC.md) reuse the GitHub Environment and generate owner-review PRs only when selected source content changes. No Cloudflare watcher is required; approval/merge, native provider discovery and downstream use are never automatic.
