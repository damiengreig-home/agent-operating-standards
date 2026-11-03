# Project handoff

> Template version: 2.1
> Context-rich, source-controlled operational context. Not an authority grant, permanent Git-state assertion, or substitute for live verification.
> A terminal handoff must remain accurate across the PR that publishes it: its own PR's pending status belongs in PR metadata and owner reporting, not here.

## Project context

- **Purpose / current capabilities:** `agent-operating-standards` maintains provider-neutral, user-generic operating preferences for AI development agents. [`core/operating-principles.md`](core/operating-principles.md) indexes eleven canonical themes. Project architectures, specialist skills, client governance, privacy controls and deployment authorities remain project-owned.
- **Architecture / operating model:** Native provider configuration references the shared operating entry point; linked instructions must be explicitly accessed as supported by the client. The optional [handoff skill](skills/handoff/SKILL.md) and [template](skills/handoff/references/HANDOFF.template.md) supply a context-rich, source-controlled execution checkpoint. The canonical layout keeps `AGENTS.md`, `HANDOFF.md`, and `README.md` at root; `docs/ROADMAP.md`, `docs/DECISIONS.md`, and `docs/CHANGELOG.md` own planning, decisions and material history respectively. The owner-facing six-part report remains in [`core/reporting.md`](core/reporting.md).
- **Consequential constraints:** Actual provider and project instruction precedence, Git permissions, owner-controlled merges, sensitive information rules and release boundaries remain binding. The skill does not grant permissions, import files automatically or replace authoritative design and governance. Selective source reading reduces unnecessary context, but not mandatory checks.
- **Maturity and provider evidence:** Standards [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8) merged. The first consuming-repository pilot in `dbt-agentic-framework` merged [PR #3](https://github.com/damiengreig-home/dbt-agentic-framework/pull/3), [PR #4](https://github.com/damiengreig-home/dbt-agentic-framework/pull/4) and [PR #5](https://github.com/damiengreig-home/dbt-agentic-framework/pull/5). Codex and Copilot independently demonstrated contextual resumption, stale-state reconciliation and correct terminal reasoning in read-only sessions. Automatic skill discovery and same-context transfer were not demonstrated; the final independent test of the **merged PR #5** checkpoint remains unobserved.
- **Sources:** [`docs/DESIGN.md`](docs/DESIGN.md), [`DECISIONS.md`](docs/DECISIONS.md), [`ROADMAP.md`](docs/ROADMAP.md), and linked verified PRs. This is a curated operational summary, not a duplicate change history.

## Current execution state

- **Repository:** `damiengreig-home/agent-operating-standards`
- **Observed baseline:** 2026-11-03, Australia/Perth, `main@302b92f299733ccb17750c3b4616392c8073fd0d` verified before the corrective documentation change. **Historical baseline only**, not a permanent current HEAD claim.
- **Last completed work package:** Context-rich universal handoff and the first consuming-repository pilot, including correction of a terminal PR self-reference defect.
- **Status:** `no-active-work` for completed implementation and pilot corrective scope. Additional development is not authorised by this record.
- **Scope and exclusions:** This document cannot approve new implementations, additional repository adoption, Git merges, publication or provider configuration changes. The status of the PR that publishes this checkpoint must be checked live when relevant.

## Completed and verified

- **Delivered outcome:** Shared handoff standards integrated via [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8) at merge commit `302b92f299733ccb17750c3b4616392c8073fd0d` (2026-11-02). Consuming-pilot [PR #3](https://github.com/damiengreig-home/dbt-agentic-framework/pull/3) introduced the handoff, [PR #4](https://github.com/damiengreig-home/dbt-agentic-framework/pull/4) persisted terminal state, and [PR #5](https://github.com/damiengreig-home/dbt-agentic-framework/pull/5) made that terminal state merge-stable, merged at `bc0edf296bdd8b98d0e86670adf6afea68607afc` (2026-11-03).
- **Validation and acceptance:** Past scoped Markdown/relative-link checks passed on the corresponding implementation branches; these are historical receipts, not a newly executed full suite. Codex and GitHub Copilot read-only sessions verified project orientation, stale PR-state reconciliation, selective loading and no invented next implementation action. Copilot detected the PR #4 post-merge freshness failure, which motivated the PR #5 correction. A fresh-session read-only test against PR #5 on `main` has **not yet** been supplied.
- **Not demonstrated:** Automatic native discovery of the shared handoff skill, reliable autonomous session-exit hooks, and live same-context provider switching. No deployment or release is implied.

## Remaining work and dependencies

- **Remaining in completed implementation scope:** None.
- **Blocked / waiting:** None for completed code and documentation work.
- **Acceptance evidence not yet received:** One independent, fresh-session read-only check against merged `dbt-agentic-framework/main` after PR #5, to confirm terminal handoff no longer self-invalidates.
- **Other roadmap work / deferrals:** Further provider integrations, automation, lifecycle hooks and consuming-repository migrations are not authorised by the presence of potential future work.

## Consequential decisions and authority

- **Decisions to preserve:** [Decisions 30–35](docs/DECISIONS.md) keep owner reporting separate, adopt context-rich operational continuity, preserve project-specific exceptions and require merge-stable terminal checkpoints. Reconstructed history must not pretend historical agent handoffs existed.
- **Owner questions for completed implementation scope:** None.
- **Authority:** This is contextual evidence, not a permission source. Owner controls protected merges, external changes and any subsequent scoped work.

## Git, PR and acceptance state

- **Historically verified merges:** Shared PR #8 and consuming-pilot PRs #3–#5 are merged; see evidence above.
- **Mutable Git/PR state:** The live current HEAD, branch, worktree, approval and CI status must be checked when relevant. This terminal file does not freeze the review/merge state of the PR that contains it or claim the recorded baseline is permanently current.
- **Evidence limitations:** Local Windows checkout state and native skill-discovery mechanisms were not independently revalidated in this documentation update; past tests do not imply CI or deployment acceptance.

## Resumption instructions

- **Next authorised implementation action:** **None.**
- **Minimum safe verification:** On a newly authorised task, read [AGENTS.md](AGENTS.md) and this checkpoint, then verify only mutable state relevant to the task. Do not create another handoff PR merely because this document's own PR merged or because historical baseline HEAD differs from live HEAD.
- **When deeper sources are required:** Consult [`DECISIONS.md`](docs/DECISIONS.md) for disputed authority and lifecycle choices, [`docs/DESIGN.md`](docs/DESIGN.md) for architecture changes, and [`ROADMAP.md`](docs/ROADMAP.md) for a newly authorised delivery workstream. Otherwise avoid rereading all sources by default.
- **Session and model:** No continuing implementation session required. A low-cost default client can perform the outstanding read-only acceptance check when initiated; use GPT-6 Medium for any separately authorised standards changes, escalating on real governance conflicts.
- **Closure condition:** Keep `no-active-work` until the owner authorises a real new work package; administrative PR review and the act of merging this checkpoint do not reopen implementation scope.

## Execution checkpoints (optional, newest first)

- None. Current capabilities, verified merged outcomes and remaining acceptance evidence are sufficient without a repeated PR chronology.

## Authoritative references

- **AGENTS:** [AGENTS.md](AGENTS.md)
- **ROADMAP:** [ROADMAP.md](docs/ROADMAP.md)
- **DECISIONS:** [DECISIONS.md](docs/DECISIONS.md)
- **CHANGELOG:** [CHANGELOG.md](docs/CHANGELOG.md)
- **Design / specifications / evidence:** [`docs/DESIGN.md`](docs/DESIGN.md), [`core/reporting.md`](core/reporting.md), [`skills/handoff/SKILL.md`](skills/handoff/SKILL.md).
