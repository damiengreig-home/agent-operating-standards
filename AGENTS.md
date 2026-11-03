# Working on agent-operating-standards

This repository defines the owner's generic operating expectations for AI development agents. Read [core/operating-principles.md](core/operating-principles.md) and its eleven canonical theme documents; consult relevant provider guidance only for related tasks.

Preserve the division between **user-generic rules** and **project-specific authority**. Do not copy project-specific standards or frameworks into the universal core simply because they are duplicated. Do not delete or weaken source-repository controls during discovery.

At session start, read the project's current [HANDOFF.md](HANDOFF.md) when present and reconcile its execution claims against actual repository state before resuming. At substantive execution checkpoints, use the shared `skills/handoff/` procedure when available to update project state within current authority; an absent handoff is not permission to create unrelated documentation work.

Use the owner's agreed outcome-based autonomy for authorised changes, minimal sufficient validation, and concise exception-focused reporting. Routine feature-branch commits/pushes are within an explicitly authorised task; protected merges, production, publication, secrets and destructive actions require their own authority. Do not claim native provider loading until verified.

Maintain three root entry artefacts: [AGENTS.md](AGENTS.md), [HANDOFF.md](HANDOFF.md), [README.md](README.md); keep planning, decisions and change history under `docs/` (currently [roadmap](docs/ROADMAP.md), [decisions](docs/DECISIONS.md), [changelog](docs/CHANGELOG.md)). Preserve project-owned established names and documented generated-file exceptions; never create duplicate canonical registers. Record substantive decisions in the decision register and material evolution in the changelog; keep the handoff focused on current execution state and consequential project context, not a duplicate history. Do not embed these histories in docs/DESIGN.md.
