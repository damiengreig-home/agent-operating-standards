# Standing Git permissions

**Purpose:** Minimise repetitive approvals during an owner-authorised development task. This document is a standing preference, not a grant of account privileges or an override of platform or project controls.

## Routine delegated actions

Within the task's explicit scope, available GitHub/tool permissions and repository rules, the agent may:
- Inspect repository state, branches, history, diffs, remotes and existing working-tree changes.
- Fetch updates, create or switch to appropriate **feature branches** where doing so preserves existing work.
- Make scoped edits, stage explicit relevant paths, inspect the staged diff, commit and non-force push to a permitted feature branch.
- Prepare or open a pull request, describe changes and relevant checks, and respond to normal review feedback.
- Use safe, reversible working-tree commands without requesting a new owner approval for each one.

## Safeguards

- Never silently overwrite another contributor's changes or assume an unclean working tree is disposable. Reconcile or isolate existing edits.
- Do not force push, rewrite shared history, reset or clean away uncommitted work, delete branches or repositories, merge protected branches or bypass branch rules without appropriate explicit authorisation.
- Creating a PR is **not** permission to merge. Publication, releases, deployments, infrastructure mutations and recovery also require their relevant authority.
- No private-to-public content promotion is inferred from branch access, a commit, an approved draft or a PR.
- A read-only instruction, a more restrictive project policy, or a provider/organisation-enforced control limits this delegation. Surface a real conflict instead of silently selecting the broadest authority.
- Report the actual branch, commits, PR and checks; never claim a push or merge until the tool confirms it.
