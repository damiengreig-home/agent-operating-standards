# Project handoff

> Template version: 1.0
> Current source-controlled execution checkpoint, not an authority source. Reconcile with the live repository before resuming.

## Execution context

- **Repository:** `damiengreig-home/agent-operating-standards`
- **Updated:** 2026-11-02 (Australia/Perth; exact update time not recorded)
- **Current workstream / task ID:** Universal handoff and reporting templates ([ROADMAP.md](ROADMAP.md))
- **Observed branch:** `feature/universal-handoff-and-reporting-templates`
- **Observed implementation HEAD:** `d32b886ed643ea92816c7a05c850361e7b565624` before this final checkpoint refresh; inspect newer commits before resuming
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

- **Remaining in authorised scope:** Owner review and decision on [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8). No further scoped implementation is currently identified.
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

- **Evidence to reuse:** Committed source files, the current diff, prior PRs #2 and #7.
- **Next session / provider:** A new session is appropriate for the consuming-repository pilot after approval.
- **Recommended model / thinking effort:** GPT-6 Medium for deterministic pilot; escalate to High for instruction precedence or governance conflicts.

## Authoritative references

- **AGENTS:** [AGENTS.md](AGENTS.md)
- **ROADMAP:** [ROADMAP.md](ROADMAP.md)
- **DECISIONS:** [DECISIONS.md](DECISIONS.md)
- **CHANGELOG:** [CHANGELOG.md](CHANGELOG.md)
- **Additional task / PR / evidence:** [docs/DESIGN.md](docs/DESIGN.md), [core/reporting.md](core/reporting.md), [skills/handoff/SKILL.md](skills/handoff/SKILL.md)
