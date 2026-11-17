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
- [Guidance](guidance/README.md), [skills](skills/README.md) — optional reusable procedures; [handoff skill](skills/handoff/SKILL.md) maintains source-controlled project execution checkpoints.

**Session and completion contract:** Every owner-facing completion covers [six required items](core/reporting.md#required-completion-report-every-prompt); item six explicitly recommends reusing the session, starting a new **master-managed** child, or no further session, with a brief reason. [Session-transfer rules](core/prompting.md#master-managed-session-transfers) prohibit child-to-child delegation and require an explicit owner request for a handover or handback. The [handoff skill](skills/handoff/SKILL.md) separately governs source-controlled repository checkpoints; it does not emit chat transfers.

**Authority:** These rules express user-generic preferences. Projects retain their architecture, product rules, specialist skills, release controls and justified local restrictions. Duplication alone never justifies inclusion.

**Status:** Earlier owner-supplied Codex and Copilot desktop checks verified explicit traversal of the former eleven-theme baseline; selective-loading behaviour in a fresh client is not yet verified. The handoff skill is a proposed new cross-provider capability: native skill discovery, start-of-session resumption and write-back remain to be verified in one consuming repository. No consuming-repository rollout or production change is part of this feature.
