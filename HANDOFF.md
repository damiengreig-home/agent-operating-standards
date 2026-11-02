# Project handoff

> Template version: 1.1
> Current source-controlled execution checkpoint, not an authority source. Reconcile with the live repository before resuming.

## Execution context

- **Repository:** `damiengreig-home/agent-operating-standards`
- **Updated:** 2026-11-02 (Australia/Perth; exact update time not recorded)
- **Current workstream / task ID:** Universal handoff and reporting templates ([ROADMAP.md](ROADMAP.md))
- **Observed branch:** `feature/universal-handoff-and-reporting-templates`
- **Observed implementation HEAD:** `0157b2f38182cb90634890f92a66ce2036b767f8` verified on PR #8 before this checkpoint-history update; later handoff/documentation commits advance HEAD without changing the underlying PR scope
- **Last contributing session/provider:** ChatGPT with connected GitHub
- **Execution state:** Implementation complete on feature branch; awaiting owner review of PR #8
- **Checkpoint origin:** Initialised from repository state, roadmap, decisions and changelog

## Objective and scope

- **Outcome:** Introduce a reusable provider-neutral handoff skill with templated, source-controlled project state while preserving distinct owner-facing reporting.
- **Scope and exclusions:** Shared standards repository only. No consuming-repository edits, automated hooks, protected merge, publication or production actions.

## Completed and verified

- Earlier standards foundation and Windows guidance merged through [PR #2](https://github.com/damiengreig-home/agent-operating-standards/pull/2) and [PR #7](https://github.com/damiengreig-home/agent-operating-standards/pull/7); these are historical GitHub outcomes, not newly run regression tests.
- The feature branch includes the universal [handoff skill](skills/handoff/SKILL.md), [versioned template](skills/handoff/references/HANDOFF.template.md), core session guidance, and the separate reporting template. Feature-branch commits were acknowledged by GitHub.
- Initial handoff committed and existing ROADMAP, DECISIONS and CHANGELOG migrated to root without duplicate files. Targeted relative-link validation across nine relevant files passed; required handoff/template headings and skill frontmatter were checked. Decision and changelog Markdown tables were regularised.

## Remaining, blocked and deferred

- **Remaining in authorised scope:** Complete focused validation of the updated handoff/skill/template and confirm PR #8 displays the roadmap as a rename; then owner review and decision on [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8).
- **Blocked:** None identified.
- **Deferred / future:** Verify Codex/Copilot discovery and cross-session resumption in one separately scoped consuming repository; defer provider lifecycle hooks until justified.

## Decisions, owner questions and authority

- **Decisions to preserve:** [DECISIONS.md](DECISIONS.md), decisions 30–32 (distinct reporting and handoff, five co-located records, source-backed first checkpoint).
- **Owner questions / approvals:** Review [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8) now; merge remains an owner action if accepted. No other current clarification is required.
- **Current authority / prohibitions:** Owner authorised feature-branch changes; no authority to merge, deploy or alter consuming repositories. This file cannot grant permission.

## Git, PR and integration state

- **Working tree / outstanding edits:** Remote branch edited via GitHub connector. Local working tree not inspected.
- **Feature branch / PR:** [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8), open, base `main`, branch `feature/universal-handoff-and-reporting-templates`; GitHub reported mergeable on its preceding head. No status checks or workflow runs were reported at that observation; recheck latest PR head after this checkpoint commit.
- **Integration / deployment:** Not merged or deployed.
- **Evidence limitations:** No local Windows runtime, complete desktop skill-discovery or cross-provider resumption test performed. Targeted Markdown link/heading checks are not evidence of runtime integration.

## Resumption plan

1. Review [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8) and latest checks; owner controls merge.
2. After owner approval and merge, scope a small consuming-repository migration and verify first-time handoff generation and cross-provider resumption.

- **Evidence to reuse:** Current feature branch and PR #8, plus confirmed merged history from PRs #1–#7; do not rerun earlier tests merely to rebuild context.
- **Next session / provider:** A new session is appropriate for the consuming-repository pilot after approval.
- **Recommended model / thinking effort:** GPT-6 Medium for deterministic pilot; escalate to High for instruction precedence or governance conflicts.

## Authoritative references

- **AGENTS:** [AGENTS.md](AGENTS.md)
- **ROADMAP:** [ROADMAP.md](ROADMAP.md)
- **DECISIONS:** [DECISIONS.md](DECISIONS.md)
- **CHANGELOG:** [CHANGELOG.md](CHANGELOG.md)
- **Additional task / PR / evidence:** [docs/DESIGN.md](docs/DESIGN.md), [core/reporting.md](core/reporting.md), [skills/handoff/SKILL.md](skills/handoff/SKILL.md)

## Recent execution checkpoints (newest first, maximum five)

### 2026-11-02 — PR #8 owner-review refinement

- **Work package / agent:** Universal handoff refinement; ChatGPT with GitHub connector.
- **Completed at checkpoint:** Adjusted root `ROADMAP.md` to preserve enough original content for GitHub's comparison to recognise a **rename** from `docs/ROADMAP.md`. Added a bounded checkpoint-history format and a retrospective milestone index rather than an entry per edit.
- **Still remaining at checkpoint:** Verify the refreshed PR comparison and links; owner review/merge remains separate.
- **Evidence:** [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8); [roadmap rename change](https://github.com/damiengreig-home/agent-operating-standards/commit/0157b2f38182cb90634890f92a66ce2036b767f8). Historical status as at this update.

### 2026-11-02 — PR #8 initial handoff and canonical co-location

- **Work package / agent:** Universal project handoff; ChatGPT with GitHub connector.
- **Completed at checkpoint:** Created the source-backed initial handoff, moved the existing roadmap, decisions and changelog to root, and reconciled links/navigation. Added structured owner reporting without replacing `core/reporting.md`.
- **Still remaining at checkpoint:** Initial owner review of PR #8 and a separately authorised Codex/Copilot pilot.
- **Evidence:** [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8); [initial migration commit](https://github.com/damiengreig-home/agent-operating-standards/commit/530dc321a2d1a1505754c0e80bd7237810ac3ccb).

### 2026-11-02 — PR #8 universal skill foundation

- **Work package / agent:** Universal handoff skill; ChatGPT with GitHub connector.
- **Completed at checkpoint:** Added provider-neutral `skills/handoff/SKILL.md` and versioned template with current-state reconciliation, checkpoint write-back and permission boundaries.
- **Still remaining at checkpoint:** Adopt the five-file root convention, create an initial checkpoint and obtain owner PR review.
- **Evidence:** [skill foundation commit](https://github.com/damiengreig-home/agent-operating-standards/commit/87f329f8ea59d23db3907439d96b6b24cbba2454).

## Historical delivery milestones (reconstructed at initialisation)

The following seven items are **historical merged changes**, verified against GitHub PR records on 2026-11-02. They are not original session handoffs; past unfinished tasks or agent state cannot be reliably reconstructed from the merge record alone. See [CHANGELOG.md](CHANGELOG.md) for version history.

| Merged date (UTC) | Delivered milestone | Verified status | Evidence |
| --- | --- | --- | --- |
| 2026-10-17 | Shared standards foundation and desktop integration baseline | Merged | [PR #1](https://github.com/damiengreig-home/agent-operating-standards/pull/1) |
| 2026-10-18 | Consolidated personal operating standards across eleven themes | Merged | [PR #2](https://github.com/damiengreig-home/agent-operating-standards/pull/2) |
| 2026-10-21 | Standardised delivery artefact purpose and traceability | Merged | [PR #3](https://github.com/damiengreig-home/agent-operating-standards/pull/3) |
| 2026-10-24 | Clarified completion reporting and next-task guidance | Merged | [PR #4](https://github.com/damiengreig-home/agent-operating-standards/pull/4) |
| 2026-10-30 | Owner-question references and Australian English identifiers | Merged | [PR #5](https://github.com/damiengreig-home/agent-operating-standards/pull/5) |
| 2026-10-30 | Model and effort selection guidance | Merged | [PR #6](https://github.com/damiengreig-home/agent-operating-standards/pull/6) |
| 2026-11-01 | Windows PowerShell 5.1 command reliability guidance | Merged | [PR #7](https://github.com/damiengreig-home/agent-operating-standards/pull/7) |
