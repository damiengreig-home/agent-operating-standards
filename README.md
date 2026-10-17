# agent-operating-standards

Personal, provider-neutral operating instructions for AI development agents. The priority is consistent behaviour across Codex, GitHub Copilot and Claude Code, **not** eliminating duplication or imposing one project framework.

## Responsibilities

- [Common operating principles](core/operating-principles.md): user-generic expectations for development, agent behaviour, Git, security, reporting, prompting, content and process.
- [Design](docs/DESIGN.md): architecture and boundaries.
- [Decision register](docs/DECISIONS.md): owner decisions.
- [Change history](docs/CHANGELOG.md): version history.
- [Assessment](docs/ASSESSMENT.md): Markdown inventory, source observations and remaining verification.
- [Roadmap](docs/ROADMAP.md): assessment, pilot and rollout.
- [Provider notes](providers/): `codex.md`, `copilot.md`, `claude.md`; **not** universal auto-loaded files.
- [Guidance](guidance/README.md) and [skills](skills/README.md): optional only where genuinely reusable.

## Scope

The user owns the common working expectations; each project owns its architecture, domain semantics, release controls, technical standards and specialist skills. Similar-looking rules do **not** justify importing a skill. Projects can state justified local exceptions; higher-priority platform restrictions always apply.

## Status

Foundation and investigation in progress. No cross-provider automatic loading, private-to-public promotion, or changes to the six source repositories have been demonstrated or authorised. Use the provider notes as integration guidance pending tests.

## Contribution

See [AGENTS.md](AGENTS.md). Keep changes small, use Australian English and avoid creating additional registries, approval paperwork, or infrastructure.
