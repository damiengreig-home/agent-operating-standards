# agent-operating-standards

Provider-neutral **personal operating instructions** for AI development agents. Consistency across Codex and GitHub Copilot is the active priority; Claude Desktop Code is deferred.

## Start here

- [Canonical entry point](core/operating-principles.md) — stable user-level adapter target and index of eleven canonical themes.
- [Design](docs/DESIGN.md) — scope, architecture and loading approach.
- [Current execution handoff](HANDOFF.md) — context-rich project state and safe resumption instructions, including when no work is active.
- [Decision register](docs/DECISIONS.md) — owner decisions.
- [Change history](docs/CHANGELOG.md) — project evolution.
- [Assessment](docs/ASSESSMENT.md) — source findings and evidence limits.
- [Roadmap](docs/ROADMAP.md) — rollout and verification.
- [Provider notes](providers/) — `codex.md`, `copilot.md`, `claude.md`.
- [Guidance](guidance/README.md), [skills](skills/README.md) — optional reusable procedures; [handoff skill](skills/handoff/SKILL.md) maintains source-controlled project execution checkpoints.

**Authority:** These rules express user-generic preferences. Projects retain their architecture, product rules, specialist skills, release controls and justified local restrictions. Duplication alone never justifies inclusion.

**Status:** Owner-supplied Codex and Copilot desktop checks verified explicit traversal of the eleven canonical themes; this is not evidence of automatic full-content injection. The handoff skill is a proposed new cross-provider capability: native skill discovery, start-of-session resumption and write-back remain to be verified in one consuming repository. No consuming-repository rollout or production change is part of this feature.
