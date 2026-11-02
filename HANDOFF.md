# Project handoff

> Template version: 2.0
> Durable project execution context, **not** an instruction, authority grant or substitute for live repository checks.

## Project context

- **Purpose / current capabilities:** `agent-operating-standards` maintains provider-neutral **personal** development-agent operating expectations. The canonical [`core/operating-principles.md`](core/operating-principles.md) indexes eleven modular themes for behaviour, development, Git, security, reporting, prompting, governance, architecture, cost and evidence. Shared rules are user-generic; project architectures, specialist skills, client restrictions and release controls remain project-owned.
- **Architecture / operating model:** Native user-level provider configuration points to the canonical entry; agents explicitly read the themes when required rather than assuming Markdown links auto-import contents. [`AGENTS.md`](AGENTS.md) is this repository's bootstrap. The optional [`handoff` skill](skills/handoff/SKILL.md) holds the detailed resumption and checkpoint procedure. The five canonical root artefacts have separate roles: `AGENTS.md` (instructions), `ROADMAP.md` (delivery sequence), `DECISIONS.md` (accepted choices), `CHANGELOG.md` (material history), and `HANDOFF.md` (curated operational state). The owner-facing six-part output contract remains in [`core/reporting.md`](core/reporting.md).
- **Current maturity / consequential constraints:** Foundation and eleven-theme standards were merged and tested through selected read-only Codex/Copilot scenarios. Windows PowerShell 5.1 reliability guidance is integrated. **Native discovery and cross-session behaviour of the new handoff skill are not yet demonstrated.** Provider and project instruction precedence, actual Git permissions, privacy boundaries, owner-controlled merges and the prohibition on unapproved production or cross-repository promotion remain in force.
- **Source of context:** [`docs/DESIGN.md`](docs/DESIGN.md), [`DECISIONS.md`](DECISIONS.md), [`CHANGELOG.md`](CHANGELOG.md), and verified merged work represented by [PRs #1–#7](https://github.com/damiengreig-home/agent-operating-standards/pulls?q=is%3Apr+is%3Amerged). This summary describes **resulting capabilities**, not a transcript of previous PRs.

## Current execution state

- **Repository:** `damiengreig-home/agent-operating-standards`
- **Observed at:** 2026-11-02, Australia/Perth (exact update time not recorded)
- **Branch / observed implementation revision:** `feature/universal-handoff-and-reporting-templates` at `bfa2764a1a230b2fbdbb8b0208d5327163d7d481` **before this handoff/documentation commit**. Reconcile with the live PR head before taking action.
- **Current or last completed work package:** Universal handoff, reporting templates and five-root-artefact adoption (PR #8).
- **Status:** `awaiting-owner-review` after this feature-branch documentation revision is validated. **Not** merged or owner accepted.
- **Last contributing agent/session:** ChatGPT using connected GitHub.
- **Scope and exclusions:** Changes to this repository's feature branch, skill, documentation and templates only. No consuming-repository migration, production operation or protected-branch merge authorised.

## Completed and verified

- **Delivered outcome:** [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8) introduces a provider-neutral handoff skill, a versioned project template, separate six-part owner reporting, mandatory bootstrap guidance and root co-location of the five project documents. The roadmap move is recognised by GitHub as a rename. The revised handoff model synthesises *consequential project context* instead of duplicating historical PR/CHANGELOG entries.
- **Validation and acceptance:** Earlier targeted checks confirmed root co-location, roadmap rename similarity, relevant Markdown links, template headings and Markdown integrity. These results apply to the preceding branch state; **revalidate the new contract, links and changed files** before claiming final readiness. Prior standards PRs were merged; PR #8 remains in review, with no Codex/Copilot handoff runtime pilot.

## Remaining work and dependencies

- **Remaining in authorised scope:** Review this latest feature-branch diff and run proportional Markdown/contract checks; update the existing PR description and present PR #8 for owner review. Do not merge.
- **Blockers / waiting conditions:** Owner review and merge required before adoption beyond this PR. No other known implementation blocker.
- **Other roadmap work:** One representative cross-provider pilot, **not** authorised as part of the present repository changes.
- **Deferred work:** Lifecycle hooks, automated sync/orchestration and wider consuming-repository migrations unless justified by subsequent pilot evidence and separately scoped.

## Consequential decisions and authority

- **Constraints and rationale affecting resumption:** [Decisions 30–34](DECISIONS.md) separate owner-facing reporting from handoff state; require five co-located project records; support first-use initialisation; and prefer a self-contained *operational context* with selective authoritative-document reading and no-active-work closure. Handoffs summarise relevant decisions but do not replace the actual decision register.
- **Owner questions / approvals:** Owner to review [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8); owner controls merge. No further requirement questions currently open.
- **Current permission boundaries:** Scoped feature-branch edits and PR preparation are authorised. No merge, deployment, publication or consuming-project work is authorised by this file.

## Git, PR and acceptance state

- **Working tree and branch visibility:** GitHub connector updated the feature branch. Owner's Windows working tree was not inspected. This checkpoint is feature-branch-local until accepted and merged; it is not yet on `main`.
- **PR / CI / review:** [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8), base `main`, open; check latest mergeability and required CI after the final commit. Prior observation showed no statuses/workflow runs, not a passed CI suite.
- **Merge / deployment:** Not performed for PR #8.
- **Evidence limitations:** No Codex/Copilot skill-discovery, autonomous session-exit, cross-provider resumption or local Windows execution test was performed in this task.

## Resumption instructions

- **Next authorised action:** Inspect the latest branch/PR state and validate the specific handoff/contract diff; then request owner review of PR #8. Do not merge.
- **Minimum verification:** Confirm PR #8 head/base/check state, root artefacts, roadmap rename classification, Markdown links, meaningful project-summary accuracy and that `no-active-work` cannot trigger unauthorised new tasks. Reuse previous checks when unchanged.
- **When to consult deeper sources:** Read [`DECISIONS.md`](DECISIONS.md) decisions 30–34 for disputed governance; [`docs/DESIGN.md`](docs/DESIGN.md) if the skill/authority boundary is changed; [`ROADMAP.md`](ROADMAP.md) to select a separately authorised new workstream. Do not open every record merely to bootstrap.
- **Session and model:** Continue this session for bounded PR refinement; a fresh GPT-6 Medium session is appropriate for the later cross-provider pilot, escalating to High only for authority, portability or governance conflicts.
- **Closure condition if no active work:** After verified completion and any required owner acceptance/integration, keep this file as `no-active-work` with the last delivered outcome and `Next authorised action: None`. Never infer a new work package from an unstarted roadmap item.

## Execution checkpoints (optional, newest first)

### 2026-11-02 — Handoff architecture refined for safe resumption

- **Observed outcome:** Owner approved context-rich operational handoffs. The design shifted away from a historical PR inventory toward a concise project summary, selective document reading and a terminal no-active-work state; reporting remains separately owner-facing.
- **Impact on future execution:** Avoid assuming that a longer history is more complete context, and never invent future work after closure.
- **Evidence / limitation:** [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8), [DECISIONS.md](DECISIONS.md). Cross-provider runtime acceptance remains pending.

## Authoritative references

- **AGENTS:** [`AGENTS.md`](AGENTS.md)
- **ROADMAP:** [`ROADMAP.md`](ROADMAP.md)
- **DECISIONS:** [`DECISIONS.md`](DECISIONS.md)
- **CHANGELOG:** [`CHANGELOG.md`](CHANGELOG.md)
- **Design / specifications / evidence:** [`docs/DESIGN.md`](docs/DESIGN.md), [`core/reporting.md`](core/reporting.md), [`skills/handoff/SKILL.md`](skills/handoff/SKILL.md), [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8).
