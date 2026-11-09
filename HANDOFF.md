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
- **Observed baseline:** 2026-11-07, Australia/Perth, `main@ace7df6a4ca50e065b7e61807ac5d12440a4e925` verified before the AOS-OPS-002 documentation branch was created. **Historical baseline only**, not a permanent current HEAD claim.
- **Last completed technical scope:** `AOS-OPS-002 | Shared Operator Execution and Evidence Consolidation`, a bounded documentation-only shared guidance change. Earlier completed work includes AOS-GOV-001 and the context-rich handoff pilot.
- **Status:** `no-active-work` for the completed AOS-OPS-002 documentation implementation scope. Owner acceptance and the live integration state of the carrying change must be checked separately, not inferred from this terminal checkpoint.
- **Scope and exclusions:** AOS-OPS-002 covers only cross-project operator and evidence guidance, allocation, material change history and this handoff in AOS. No consuming-repository modifications, executable, new evidence schema, extra approval ceremony, release, protected merge, production, archive, recovery or provider configuration change is included. This checkpoint grants no further authority.

## Completed and verified

- **Delivered outcome:** AOS-OPS-002 added a bounded authority-first operator and evidence-handback model to [process governance](core/process-governance.md#evidence-backed-operator-execution), connected the existing [six-part owner report](core/reporting.md#operator-evidence-handback), and allocated the workstream in [roadmap](docs/ROADMAP.md). The change applies established owner principles without asserting a newly granted owner decision. Earlier AOS-GOV-001 naming guidance, historical handoff PR #8 and consuming pilot PRs #3–#5 remain in effect.
- **Validation and acceptance:** AOS-OPS-002 underwent source-based static review and synthetic scenario checks against the SC-05/SC-06 contracts; branch diff and links require live verification. This does not establish runtime operator execution, provider auto-discovery, production acceptance or owner approval. The earlier consuming pilot's independent post-PR-#5 read-only acceptance check was owner-reported PASS on 2026-11-03.
- **Not demonstrated:** Automatic native discovery of the shared handoff skill, reliable autonomous session-exit hooks, and live same-context provider switching. No deployment or release is implied.

## Remaining work and dependencies

- **Remaining in completed implementation scope:** None.
- **Blocked / waiting:** None for completed code and documentation work.
- **Acceptance evidence:** Independent post-PR-#5 pilot check was owner-reported PASS on 2026-11-03. Future acceptance and integration decisions must be verified from the relevant live PR and tests, not inferred from this handoff.
- **Other roadmap work / deferrals:** The separately gated OPS-001 consumption sequence is SDC-OPS-001, then SDW-OPS-001, then read-only integrated acceptance. Six-stage validation optimisation remains later and separate. Further provider integrations, automation or consuming-repository migrations are not authorised by this checkpoint.

## Consequential decisions and authority

- **Decisions to preserve:** [Decisions 30–39](docs/DECISIONS.md) cover owner reporting, context-rich continuity, documentation layout, terminal merge stability, Windows safety, handoff refinement and naming. PR #12 was verified merged on 2026-11-07 before AOS-OPS-002 began. No new substantive owner decision is fabricated by this documentation package; consuming repositories retain their own source, privacy and release authority.
- **Owner questions for completed implementation scope:** None.
- **Authority:** This is contextual evidence, not a permission source. Owner controls protected merges, external changes and any subsequent scoped work.

## Git, PR and acceptance state

- **Historically verified merges:** Shared PR #8 and consuming-pilot PRs #3–#5 are merged; see evidence above.
- **Mutable Git/PR state:** The live current HEAD, branch, worktree, approval and CI status must be checked when relevant. This terminal file does not freeze the review/merge state of the PR that contains it or claim the recorded baseline is permanently current.
- **Evidence limitations:** No local Windows checkout, automated CI suite, native skill discovery, consuming-repository migration or deployment was independently exercised for AOS-GOV-001. Source inspection and static checks are not provider-runtime or production acceptance evidence.

## Resumption instructions

- **Next authorised implementation action in AOS-OPS-002:** **None.** After owner-reviewed AOS integration, SDC-OPS-001 may commence only under its own repository-specific instruction and authority.
- **Minimum safe verification:** On a newly authorised task, read [AGENTS.md](AGENTS.md) and this checkpoint, then verify mutable state relevant to that task. In particular, independently check AOS-OPS-002 owner review, merge and checks; do not assume them from this checkpoint or create a follow-up handoff-only PR when its carrying change merges.
- **When deeper sources are required:** Consult [`DECISIONS.md`](docs/DECISIONS.md) for disputed authority and lifecycle choices, [`docs/DESIGN.md`](docs/DESIGN.md) for architecture changes, and [`ROADMAP.md`](docs/ROADMAP.md) for a newly authorised delivery workstream. Otherwise avoid rereading all sources by default.
- **Session and model:** No continuing implementation action for the completed AOS-OPS-002 scope. Use GPT-6 Medium for SDC-OPS-001 bounded implementation after independent authorisation; escalate to High for material evidence-contract or trust-boundary conflicts.
- **Closure condition:** Retain `no-active-work` after technical scope completion; administrative PR review and merge do not reopen AOS implementation. Any new AOS scope requires its own authorisation and work-package allocation.

## Execution checkpoints (optional, newest first)

- **2026-11-09, AOS-OPS-003:** The shared PowerShell 5.1 multiline Python operating guidance is proposed in `core/development.md`, with roadmap allocation and change history. Source review only at preparation time; Windows PowerShell 5.1 execution acceptance requires owner-observed testing or CI on a verified Windows 5.1 runtime. This is bounded AOS-only work, not authority to modify MKE, merge the PR or deploy. Follow the live PR for review status, and do not create a post-merge handoff-only PR. The historical AOS-OPS-002 terminal checkpoint above remains historical rather than describing this new work.

- None. Current capabilities, historical verified outcomes and live-state reconciliation instructions are sufficient without a repeated PR chronology.

## Authoritative references

- **AGENTS:** [AGENTS.md](AGENTS.md)
- **ROADMAP:** [ROADMAP.md](docs/ROADMAP.md)
- **DECISIONS:** [DECISIONS.md](docs/DECISIONS.md)
- **CHANGELOG:** [CHANGELOG.md](docs/CHANGELOG.md)
- **Design / specifications / evidence:** [`docs/DESIGN.md`](docs/DESIGN.md), [`core/reporting.md`](core/reporting.md), [`skills/handoff/SKILL.md`](skills/handoff/SKILL.md).
