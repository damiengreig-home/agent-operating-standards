# Project handoff

> Template version: 1.0
> Current source-controlled execution checkpoint, not an authority source. Reconcile with the live repository before resuming.

## Execution context

- **Repository:** `damiengreig-home/agent-operating-standards`
- **Updated:** 2026-11-02 (Australia/Perth; exact update time not recorded)
- **Current workstream / task ID:** Universal handoff and reporting templates ([ROADMAP.md](ROADMAP.md))
- **Observed branch:** `feature/universal-handoff-and-reporting-templates`
- **Observed implementation HEAD:** `15bf86ee54c3e780aa78331a6850bc21aee353cf` before this checkpoint/rename commit; inspect newer commits before resuming
- **Last contributing session/provider:** ChatGPT with connected GitHub
- **Execution state:** Active, pending final validation and owner PR review
- **Checkpoint origin:** Initialised from repository state, roadmap, decisions and changelog

## Objective and scope

- **Outcome:** Introduce a reusable provider-neutral handoff skill with templated, source-controlled project state while preserving distinct owner-facing reporting.
- **Scope and exclusions:** Shared standards repository only. No consuming-repository edits, automated hooks, protected merge, publication or production actions.

## Completed and verified

- Earlier standards foundation and Windows guidance merged through [PR #2](https://github.com/damiengreig-home/agent-operating-standards/pull/2) and [PR #7](https://github.com/damiengreig-home/agent-operating-standards/pull/7); these are historical GitHub outcomes, not newly run regression tests.
- The feature branch includes the universal [handoff skill](skills/handoff/SKILL.md), [versioned template](skills/handoff/references/HANDOFF.template.md), core session guidance, and the separate reporting template. Feature-branch commits were acknowledged by GitHub.
- This initial handoff and co-location of the existing ROADMAP, DECISIONS and CHANGELOG at root are being committed; link and full diff validation remain pending.

## Remaining, blocked and deferred

- **Remaining in authorised scope:** Reconcile all internal links and references after co-location, verify the full feature diff, open PR for review, update this checkpoint with actual PR and CI state.
- **Blocked:** None identified.
- **Deferred / future:** Verify Codex/Copilot discovery and cross-session resumption in one separately scoped consuming repository; defer provider lifecycle hooks until justified.

## Decisions, owner questions and authority

- **Decisions to preserve:** [DECISIONS.md](DECISIONS.md), decisions 30–32 (distinct reporting and handoff, five co-located records, source-backed first checkpoint).
- **Owner questions / approvals:** Review and merge the eventual PR; no other open decision established.
- **Current authority / prohibitions:** Owner authorised feature-branch changes; no authority to merge, deploy or alter consuming repositories. This file cannot grant permission.

## Git, PR and integration state

- **Working tree / outstanding edits:** Remote branch edited via GitHub connector. Local working tree not inspected.
- **Feature branch / PR:** `feature/universal-handoff-and-reporting-templates` against `main`; PR not yet opened at this observation.
- **Integration / deployment:** Not merged or deployed.
- **Evidence limitations:** No Windows runtime, desktop skill discovery or cross-provider resumption test performed.

## Resumption plan

1. Verify current branch/HEAD and PR state, check Markdown links and the focused moved-file diff, reconcile any stale handoff observations.
2. Submit the PR for owner review, do not merge. After owner merge, arrange a separate small cross-provider adoption pilot.

- **Evidence to reuse:** Committed source files, the current diff, prior PRs #2 and #7.
- **Next session / provider:** A new session is appropriate for the consuming-repository pilot after approval.
- **Recommended model / thinking effort:** GPT-6 Medium for deterministic pilot; escalate to High for instruction precedence or governance conflicts.

## Authoritative references

- **AGENTS:** [AGENTS.md](AGENTS.md)
- **ROADMAP:** [ROADMAP.md](ROADMAP.md)
- **DECISIONS:** [DECISIONS.md](DECISIONS.md)
- **CHANGELOG:** [CHANGELOG.md](CHANGELOG.md)
- **Additional task / PR / evidence:** [docs/DESIGN.md](docs/DESIGN.md), [core/reporting.md](core/reporting.md), [skills/handoff/SKILL.md](skills/handoff/SKILL.md)
