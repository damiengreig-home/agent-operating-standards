# Project handoff

> Template version: 1.1
> Purpose: Current source-controlled execution checkpoint. Not a substitute for project governance records, owner-facing reporting or live repository checks.
> Replace the placeholders and delete this guidance line before use.

## Execution context

- **Repository:** `owner/repository or local project identifier`
- **Updated:** `ISO 8601 date/time with timezone; date only if clock unavailable`
- **Current workstream / task ID:** `roadmap/task reference or None`
- **Observed branch:** `branch or Not applicable`
- **Observed implementation HEAD:** `SHA and verification context, or Not verified`
- **Last contributing session/provider:** `provider or Unknown`
- **Execution state:** `active, blocked, awaiting-owner-review, complete, or no active work`
- **Checkpoint origin:** `initialised from verified repository history / refreshed from prior handoff`

## Objective and scope

- **Outcome:** `the active authorised outcome, in a sentence or two`
- **Scope and exclusions:** `material limitations; link the authoritative scope where available`

## Completed and verified

- `task ID: actual stage reached, evidence/commit/PR reference, validation date or limitation; for first creation draw on relevant CHANGELOG/PR history without treating history alone as verification`
- `use None when there has been no completed work`

## Remaining, blocked and deferred

- **Remaining in authorised scope:** `specific unfinished tasks and their dependencies, or None`
- **Blocked:** `what prevents progress and by whom it can be resolved, or None`
- **Deferred / future:** `separate follow-on work, or None`

## Decisions, owner questions and authority

- **Decisions to preserve:** `references to DECISIONS.md/ADRs or None`
- **Owner questions / approvals:** `open decision, recommendation, what it blocks, or None`
- **Current authority / prohibitions:** `relevant task permission and boundaries; never assert that this file grants authority`

## Git, PR and integration state

- **Working tree / outstanding edits:** `observed state, provenance and preservation requirement, or Not checked`
- **Feature branch / PR:** `branch, PR URL, base, and check/review status, or Not applicable`
- **Integration / deployment:** `actual merged/released/deployed stage, or Not performed`
- **Evidence limitations:** `checks not run, stale observations, or None known`

## Resumption plan

1. `first safe verification or execution action`
2. `next action with dependency and required review boundary`

- **Evidence to reuse:** `stable links or None`
- **Next session / provider:** `reuse/new session recommendation or Not applicable`
- **Recommended model / thinking effort:** `capability, effort and escalation trigger or Not assessed`

## Authoritative references

- **AGENTS:** `path or link`
- **ROADMAP:** `path or link`
- **DECISIONS:** `path or link`
- **CHANGELOG:** `path or link`
- **Additional task / PR / evidence:** `relevant references or None`

## Recent execution checkpoints (newest first, maximum five)

### `YYYY-MM-DD — meaningful milestone or session transfer`

- **Work package / agent:** `identifier and provider or Unknown`
- **Completed at checkpoint:** `observed outcome and actual integration stage`
- **Still remaining at checkpoint:** `next action, dependency or None`
- **Evidence:** `PR, commit, test receipt or Not verified`

> Keep only substantive checkpoints here, not one entry per file edit or commit. Git and CHANGELOG retain historical detail.

## Historical delivery milestones (reconstructed, optional)

These are verified references to earlier delivered work, **not retroactively invented handoff sessions**. Include only when first-time initialisation would aid resumption. Keep entries brief and linked.

| Date | Delivered milestone | Verified status | Evidence |
| --- | --- | --- | --- |
| `YYYY-MM-DD` | `meaningful change` | `observed integration stage` | `PR/commit link` |
