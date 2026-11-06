# Project handoff

> Template version: 2.1
> Context-rich, source-controlled operational context. Not an authority grant, permanent Git-state assertion, or substitute for live verification.
> A terminal handoff must remain accurate across the PR that publishes it: its own PR's pending status belongs in PR metadata and owner reporting, not here.

## Project context

- **Purpose / current capabilities:** `agent-operating-standards` maintains provider-neutral, user-generic operating preferences for AI development agents. [`core/operating-principles.md`](core/operating-principles.md) indexes eleven canonical themes. Project architectures, specialist skills, client governance, privacy controls and deployment authorities remain project-owned.
- **Architecture / operating model:** Native provider configuration references the shared operating entry point; linked instructions must be explicitly accessed as supported by the client. The optional [handoff skill](skills/handoff/SKILL.md) and [template](skills/handoff/references/HANDOFF.template.md) supply a context-rich, source-controlled execution checkpoint. The canonical layout keeps `AGENTS.md`, `HANDOFF.md`, and `README.md` at root; `docs/ROADMAP.md`, `docs/DECISIONS.md`, and `docs/CHANGELOG.md` own planning, decisions and material history respectively. The owner-facing six-part report remains in [`core/reporting.md`](core/reporting.md).
- **Consequential constraints:** Actual provider and project instruction precedence, Git permissions, owner-controlled merges, sensitive information rules and release boundaries remain binding. The skill does not grant permissions, import files automatically or replace authoritative design and governance. Selective source reading reduces unnecessary context, but not mandatory checks.
- **Maturity and provider evidence:** Standards [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8) merged. The first consuming-repository pilot in `dbt-agentic-framework` merged [PR #3](https://github.com/damiengreig-home/dbt-agentic-framework/pull/3), [PR #4](https://github.com/damiengreig-home/dbt-agentic-framework/pull/4) and [PR #5](https://github.com/damiengreig-home/dbt-agentic-framework/pull/5). Codex and Copilot independently demonstrated contextual resumption, stale-state reconciliation and correct terminal reasoning in read-only sessions. Automatic skill discovery and same-context transfer were not demonstrated. The owner-supplied independent post-PR-#5 read-only acceptance check was reported PASS on 2026-11-03.
- **Sources:** [`docs/DESIGN.md`](docs/DESIGN.md), [`DECISIONS.md`](docs/DECISIONS.md), [`ROADMAP.md`](docs/ROADMAP.md), and linked verified PRs. This is a curated operational summary, not a duplicate change history.

## Current execution state

- **Repository:** `damiengreig-home/agent-operating-standards`
- **Observed baseline:** 2026-11-06, Australia/Perth, `main@9a91c13a8fa399d43dd07e78cf1997be2ad0f63e` observed as the base of AOS-GOV-001. **Historical baseline only**, not a permanent current HEAD claim.
- **Last completed work package:** `AOS-GOV-001 | Standardise repository-scoped work-package identifiers`, the documentation implementation of the owner-approved naming convention. Earlier completed work includes the context-rich handoff and consuming-repository pilot.
- **Status:** `no-active-work` for the completed AOS-GOV-001 documentation implementation scope. Other independently authorised or pending work must be assessed from live evidence.
- **Scope and exclusions:** AOS-GOV-001 covers only shared naming, allocation, reporting and handoff guidance in this repository. No consuming-repository edits, historical ID renaming, new allocation infrastructure, protected merge, publication or provider configuration change are included. This checkpoint grants no further authority.

## Completed and verified

- **Delivered outcome:** On 2026-11-06, the owner approved `REPO-STREAM-NNN` with one repository-wide increasing sequence, immutable identifiers and grandfathered legacy codes. AOS-GOV-001 documented the rule in [process governance](core/process-governance.md#work-package-naming-and-allocation), carried it into [reporting](core/reporting.md) and [handoff guidance](skills/handoff/SKILL.md), and recorded the allocation in the [roadmap](docs/ROADMAP.md), [decision 39](docs/DECISIONS.md) and [change history](docs/CHANGELOG.md). Historical shared handoff PR #8 and consuming pilot PRs #3–#5 were verified merged on earlier dates; their acceptance remains distinct from this work package.
- **Validation and acceptance:** AOS-GOV-001 received a scoped GitHub main-versus-feature diff inventory and static content/reference checks on 2026-11-06; the initial case-sensitive text assertion was adjusted to the actual wording for final rerun. No runtime/agent-loading test or consuming-repository adoption was performed. The earlier consuming pilot's independent post-PR-#5 read-only acceptance check was owner-reported PASS on 2026-11-03. Owner review/merge for later work is not asserted by this checkpoint.
- **Not demonstrated:** Automatic native discovery of the shared handoff skill, reliable autonomous session-exit hooks, and live same-context provider switching. No deployment or release is implied.

## Remaining work and dependencies

- **Remaining in completed implementation scope:** None.
- **Blocked / waiting:** None for completed code and documentation work.
- **Acceptance evidence:** Independent post-PR-#5 pilot check was owner-reported PASS on 2026-11-03. Future acceptance and integration decisions must be verified from the relevant live PR and tests, not inferred from this handoff.
- **Other roadmap work / deferrals:** Further provider integrations, automation, lifecycle hooks and consuming-repository migrations are not authorised by the presence of potential future work.

## Consequential decisions and authority

- **Decisions to preserve:** [Decisions 30–37 and 39](docs/DECISIONS.md) cover distinct owner reporting, context-rich continuity, the docs layout, merge-stable terminal checkpoints, Windows safety and the AOS-GOV-001 convention. Decision 38 is allocated to separately scoped PR #12, whose live state requires verification. Historical handoffs must not be fabricated; legacy package IDs remain valid.
- **Owner questions for completed implementation scope:** None.
- **Authority:** This is contextual evidence, not a permission source. Owner controls protected merges, external changes and any subsequent scoped work.

## Git, PR and acceptance state

- **Historically verified merges:** Shared PR #8 and consuming-pilot PRs #3–#5 are merged; see evidence above.
- **Mutable Git/PR state:** The live current HEAD, branch, worktree, approval and CI status must be checked when relevant. This terminal file does not freeze the review/merge state of the PR that contains it or claim the recorded baseline is permanently current.
- **Evidence limitations:** No local Windows checkout, automated CI suite, native skill discovery, consuming-repository migration or deployment was independently exercised for AOS-GOV-001. Source inspection and static checks are not provider-runtime or production acceptance evidence.

## Resumption instructions

- **Next authorised implementation action:** **None.**
- **Minimum safe verification:** On a newly authorised task, read [AGENTS.md](AGENTS.md) and this checkpoint, then verify only mutable state relevant to the task. Do not create another handoff PR merely because this document's own PR merged or because historical baseline HEAD differs from live HEAD.
- **When deeper sources are required:** Consult [`DECISIONS.md`](docs/DECISIONS.md) for disputed authority and lifecycle choices, [`docs/DESIGN.md`](docs/DESIGN.md) for architecture changes, and [`ROADMAP.md`](docs/ROADMAP.md) for a newly authorised delivery workstream. Otherwise avoid rereading all sources by default.
- **Session and model:** No continuing implementation action for the completed AOS-GOV-001 scope. Use GPT-6 Medium for future independently authorised standards changes and cross-branch integration review; escalate to High only for material governance conflicts.
- **Closure condition:** Keep `no-active-work` until the owner authorises a real new work package; administrative PR review and the act of merging this checkpoint do not reopen implementation scope.

## Execution checkpoints (optional, newest first)

- None. Current capabilities, historical verified outcomes and live-state reconciliation instructions are sufficient without a repeated PR chronology.

## Authoritative references

- **AGENTS:** [AGENTS.md](AGENTS.md)
- **ROADMAP:** [ROADMAP.md](docs/ROADMAP.md)
- **DECISIONS:** [DECISIONS.md](docs/DECISIONS.md)
- **CHANGELOG:** [CHANGELOG.md](docs/CHANGELOG.md)
- **Design / specifications / evidence:** [`docs/DESIGN.md`](docs/DESIGN.md), [`core/reporting.md`](core/reporting.md), [`skills/handoff/SKILL.md`](skills/handoff/SKILL.md).
