# Standing Git permissions

**Purpose:** Minimise repetitive approvals during an owner-authorised development task. This document is a standing preference, not a grant of account privileges or an override of platform or project controls.

## Routine delegated actions

Within the task's explicit scope, available GitHub/tool permissions and repository rules, the agent may:
- Inspect repository state, branches, history, diffs, remotes and existing working-tree changes.
- Fetch updates, create or switch to appropriate **feature branches** where doing so preserves existing work.
- Make scoped edits, stage explicit relevant paths, inspect the staged diff, commit and non-force push to a permitted feature branch.
- Prepare or open a pull request, describe changes and relevant checks, and respond to normal review feedback.
- Use safe, reversible working-tree commands without requesting a new owner approval for each one.

## Draft-to-ready review transition

A draft pull request may be marked **ready for review** by the agent only when the task, [standing Git delegation](#routine-delegated-actions), actual provider permissions and narrower repository policy permit that transition. This changes the review *request*, not owner approval, protected merge, release or deployment authority.

Before transitioning, reconcile the **exact current PR head revision** against the reviewed material base-to-head diff. Complete scoped implementation, self-review and any merge-stable HANDOFF/ROADMAP changes required by the authorised inventory; obtain the results of required automated checks and any genuinely independent review required by project policy or the change's risk. Record significant limits, known failures and skipped checks with reasons. **Every mandatory gate must pass or be expressly inapplicable under authoritative project policy**; an absent, unknown, pending, stale or failed required check is not success. Do not substitute the agent's self-review for an independent gate.

| Readiness scenario | Correct action |
| --- | --- |
| Clean scoped diff and exact-head review, all applicable mandatory gates satisfied | Transition only if permitted; otherwise report readiness for owner action |
| PR head changes after review or tests | Reconcile the new head and repeat affected checks/review before transition |
| Required check pending, missing or failed | Keep draft; report the specific gate and next safe action |
| Risk-triggered independent review required but unavailable or incomplete | Keep draft; request the authorised reviewer or report the blocked gate |
| Repository has no configured CI | Apply its actual validation policy; do not invent a CI requirement or waive another required check |

If GitHub cannot perform the transition or applicable authority is unclear, **leave the PR state untouched** and report the verified evidence and outstanding decision to the owner. Final owner review and merge remain separate.

## Safeguards

- Never silently overwrite another contributor's changes or assume an unclean working tree is disposable. Reconcile or isolate existing edits.
- Do not force push, rewrite shared history, reset or clean away uncommitted work, delete branches or repositories, merge protected branches or bypass branch rules without appropriate explicit authorisation.
- Creating a PR is **not** permission to merge. Publication, releases, deployments, infrastructure mutations and recovery also require their relevant authority.
- No private-to-public content promotion is inferred from branch access, a commit, an approved draft or a PR.
- A read-only instruction, a more restrictive project policy, or a provider/organisation-enforced control limits this delegation. Surface a real conflict instead of silently selecting the broadest authority.
- Report the actual branch, commits, PR and checks; never claim a push or merge until the tool confirms it.
