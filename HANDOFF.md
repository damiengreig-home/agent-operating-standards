# Project handoff

> Template version: 2.5
> One source-controlled operational checkpoint, not a live PR dashboard, transfer prompt or authority grant.

## Project context

- **Purpose / current capabilities:** AOS supplies provider-neutral instructions, mandatory and task-triggered themes, specialist guides, PowerShell 7.7 operator controls, six-part reporting, agent-maintained checkpoints and owner-requested transfer templates.
- **Architecture / operating model:** [Canonical entry](core/operating-principles.md), [specialists](guidance/README.md), [checkpoint skill](skills/custom/handoff/SKILL.md), [transfer skill](skills/custom/session-transfer/SKILL.md) and [roadmap](docs/ROADMAP.md).
- **Current maturity / consequential constraints:** AOS-QA-034 covers allocation structure and exact-PR Git whitespace. AOS-QA-035 adds CI test-module discoverability, bounded owned-Markdown fragments and canonical entry links. Source checks do not prove agent/provider runtime compliance.
- **Source of context:** [Design](docs/DESIGN.md), [decisions](docs/DECISIONS.md), [assessment](docs/ASSESSMENT.md), [roadmap](docs/ROADMAP.md) and [change history](docs/CHANGELOG.md).

## Current execution state

- **Repository:** `damiengreig-home/agent-operating-standards`
- **Observed at:** 2026-11-23 (Australia/Perth); historical repository baseline, not a claim about future mutable refs.
- **Branch / observed implementation revision:** AOS-QA-035 authored on `feature/aos-qa-035-ci-coverage-structural-controls` from verified remote `main@e53e45ce70b9442e1f47ba8fdc12b996c0e9057f`. Verify the final commit/PR revision and its own CI.
- **Current or last completed work package:** `AOS-QA-035 | CI Coverage Completeness and Remaining Structural Controls`.
- **Status:** `no-active-work` for the bounded source implementation after this checkpoint; source CI and owner acceptance are separate evidence.
- **Last contributing agent/session:** Owner-coordinated ChatGPT Web child with connected GitHub access. AOS skill source manually consulted, not proven natively discovered.
- **Scope and exclusions:** Existing Python validator, focused executed tests, README entry link, canonical roadmap/changelog and this checkpoint. No changes to workflow authority, vendor selection/snapshot, AWS, provider settings, downstream repositories or protected integration.

## Completed and verified

- **Delivered outcome:** Added a deterministic inventory of top-level eligible AOS test modules, explicit reviewed-exclusion handling and CI selection validation across distinct Windows and Linux jobs. A previously selected Linux test guards the Windows validator wiring. Added AOS-owned canonical root/docs entry-link and bounded local fragment checks, including duplicate slug and explicit anchor support. Focused positive/negative fixtures were added to the existing selected suites.
- **Validation and acceptance:** Existing baseline `main@e53e45ce70b9442e1f47ba8fdc12b996c0e9057f` integrated AOS-QA-034 after source CI success on its historical feature head; those checks do not attest this QA-035 branch. Validate the **exact final QA-035 PR head** using Windows `validate` (including exact-event PR diff check) and Linux `test-selective-skills` before owner review. No owner-local PowerShell or independent provider-native test is claimed.

## Remaining work and dependencies

- **Remaining in authorised scope:** None in the bounded source implementation after the commit; external CI and owner review remain independently verified acceptance steps.
- **Blockers / waiting conditions:** No identified design blocker; exact-final-head CI must be read from its own run, not inferred from prior SHA.
- **Other roadmap work:** [AOS-GOV-033](docs/ROADMAP.md#work-package-allocations) remains allocated, unimplemented and unauthorised for conditional imported session-handoff retirement, dependent on independent acceptance and separate owner authorisation.
- **Deferred work:** Provider-native discovery and lifecycle controls; non-AOS Markdown/renderers; P3 roadmap/changelog automation and speculative duplicate workflow authority tests.

## Consequential decisions and authority

- **Constraints and rationale affecting resumption:** Keep required CI selection from silently omitting a test module without double-running everything. Anchor validation is a bounded source grammar, not an assertion of arbitrary GitHub Flavoured Markdown rendering. Canonical docs stay within AOS, not copied to consuming repositories.
- **Owner questions / approvals:** No new technical approval needed within QA-035. The owner retains final review and merge authority. AOS-GOV-033 requires separate authority.
- **Current permission boundaries:** This checkpoint grants no extra Git mutation, merge, approval, disclosure, provider configuration, external delegation or production authority.

## Git, PR and acceptance state

- **Working tree and branch visibility:** Remote GitHub source/branch was inspected through the connected interface on 2026-11-23. The owner's local Windows worktree was not inspected.
- **PR / CI / review:** Review the exact current branch head, full base-to-head diff and corresponding GitHub Actions results in the live PR. This checkpoint deliberately does not assert a mutable PR or CI status.
- **Merge / deployment:** Not authorised in this child scope; no deployment.
- **Evidence limitations:** Static and synthetic controls cannot prove that selected tests contain adequate assertions or that agents load or obey source instructions. CI results belong to the exact commit executed.

## Resumption instructions

- **Next authorised action:** None for the terminal bounded QA-035 implementation. Owner PR acceptance and any further package require their own authority.
- **Minimum verification:** Recheck `main`, package allocation, branch head, executed test selections, exact-head CI and any concurrent work before further changes.
- **When to consult deeper sources:** [Assessment](docs/ASSESSMENT.md), [roadmap governance](guidance/roadmap-and-artefacts.md#documentation-discipline), [engineering review](guidance/engineering-review.md#scope-first-implementation-review), [handoff skill](skills/custom/handoff/SKILL.md).
- **Session and model:** Return normal six-part result to AOS master; no automatic transfer artefact. GPT-6 Medium for bounded source follow-ups, High for consequential provider/authority choices.
- **Closure condition if no active work:** Reopen only for an owner-authorised correction or new package, not to maintain a live PR status.

## Execution checkpoints (optional, newest first)

None.

## Authoritative references

- **AGENTS:** [AGENTS.md](AGENTS.md)
- **ROADMAP:** [ROADMAP.md](docs/ROADMAP.md)
- **DECISIONS:** [DECISIONS.md](docs/DECISIONS.md)
- **CHANGELOG:** [CHANGELOG.md](docs/CHANGELOG.md)
- **Design / specifications / evidence:** [DESIGN.md](docs/DESIGN.md), [ASSESSMENT.md](docs/ASSESSMENT.md), [handoff skill](skills/custom/handoff/SKILL.md) and [session-transfer skill](skills/custom/session-transfer/SKILL.md).
