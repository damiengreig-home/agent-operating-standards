# Matt Pocock skills: local Markdown tickets

**Tracker choice:** Local Markdown, **not GitHub Issues**. GitHub PRs remain the integration/review surface. This file configures the engineering skills and does not create a second work-package or programme tracker.

## Ticket storage

- Use `.scratch/<feature-slug>/issues/<NN>-<slug>.md`. Ordinals are feature-local execution tickets, never repository-wide `AOS-STREAM-NNN` allocations. A ticket includes purpose, owning package/spec, local status, one actionable slice, acceptance, dependencies and evidence.
- The observed `.gitignore` does not exclude `.scratch/`; nevertheless **untracked local files are not persistent across sessions**. Explicitly stage and commit any ticket needed for later resumption, only within the authorised changed-file inventory, and link it from the [roadmap](../ROADMAP.md) or relevant specification. Verify tracked state before a session transfer.
- Prefer no ticket for a single bounded owner-issued package whose [roadmap](../ROADMAP.md) and handover already describe executable work. Do not duplicate full package descriptions, retrospectively create tickets for historical milestones or run parallel plan workflows.

## Authority and triage

- [ROADMAP.md](../ROADMAP.md) is the only `REPO-STREAM-NNN` allocator and programme-state authority; [DECISIONS.md](../DECISIONS.md) records owner decisions, [CHANGELOG.md](../CHANGELOG.md) history and [DESIGN.md](../DESIGN.md) approved design. Tickets are actionable slices, not alternate authority.
- Use local [triage statuses](triage-labels.md). Default new tickets to `needs-triage` unless current evidence justifies another label. `ready-for-agent` means clearly defined, **not approved to execute**. Do not create GitHub labels.
- Within explicit scope, Matt `to-spec`, `to-tickets` and `triage` may use these records; a plugin skill never grants its own tool or Git permissions.
