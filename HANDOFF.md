# Project handoff

> Template version: 2.5
> One source-controlled operational checkpoint, not a live PR dashboard, transfer prompt or authority grant.

## Project context

- **Purpose / current capabilities:** AOS supplies provider-neutral instructions, mandatory and task-triggered themes, specialist guides, PowerShell 7.6 or newer 7.x operator controls, six-part reporting, agent-maintained checkpoints and owner-requested transfer templates.
- **Architecture / operating model:** [Canonical entry](core/operating-principles.md), [specialists](guidance/README.md), [checkpoint skill](skills/custom/handoff/SKILL.md), [transfer skill](skills/custom/session-transfer/SKILL.md) and [roadmap](docs/ROADMAP.md).
- **Current maturity / consequential constraints:** AOS-QA-034 covers allocation and exact-PR Git whitespace; AOS-QA-035 covers CI test-module discoverability, bounded Markdown fragments and canonical links. Owner-merged PR #48 establishes a 21-skill snapshot without imported `session-handoff`. [AOS-QA-037 qualified assessment](docs/ASSESSMENT.md#2026-11-23-addendum-aos-qa-037-post-retirement-operational-and-provider-acceptance) distinguishes confirmed source/CI from historical sync execution, current Environment state and native-provider behaviour.
- **Source of context:** [Design](docs/DESIGN.md), [decisions](docs/DECISIONS.md), [assessment](docs/ASSESSMENT.md), [roadmap](docs/ROADMAP.md) and [change history](docs/CHANGELOG.md).

## Current execution state

- **Repository:** `damiengreig-home/agent-operating-standards`
- **Observed at:** 2026-11-25 (Australia/Perth); verified GitHub main baseline for the PowerShell compatibility correction, not a permanent HEAD claim.
- **Branch / observed implementation revision:** Verified remote `main@59ba1993722d96df46734c0cb80bdbc2d2c6086d` on 2026-11-25 before the PowerShell correction; dated baseline only, **not** a permanent HEAD claim.
- **Current or last completed work package:** `AOS-OPS-019` supporting PowerShell compatibility correction; follows `AOS-QA-037` qualified post-retirement assessment.
- **Status:** `no-active-work` for the bounded compatibility source change; exact-head runtime evidence must be checked independently. Prior operational and native-provider acceptance limitations remain recorded in the assessment.
- **Last contributing agent/session:** ChatGPT Web with connected GitHub source access; AOS checkpoint skill consulted manually, not proven natively discovered.
- **Scope and exclusions:** AOS-owned PowerShell guidance, version checks, existing regression and Windows validation pin, decision/roadmap/change history and checkpoint. Excludes vendor snapshots, sync workflow, live Environment edits, native client configuration, consuming repositories and protected integration.

## Completed and verified

- **Compatibility correction:** Decision 63 sets the 7.6.0 minimum within 7.x; source guards and CI pin align to the 7.6 family, retaining safety and historical 7.7 anchor aliases. Official 7.6.9 archive SHA-256 was checked against upstream release metadata. Runtime results must be read from exact-head CI; native Codex/local execution is not established by source review.

- **Delivered outcome:** Confirmed the owner-merged 21-skill source retirement and the active runbook/manifest agreement; inspected the final-head source CI receipt and historical 21-skill workflow input. Identified that the successful sync produced PR #48 **before** its merge and therefore cannot demonstrate post-retirement no-change. Recorded a qualified seven-gate assessment and preserved the pre-fix Codex P1 omission as historical evidence, with after-fix native fidelity unverified.
- **Validation and acceptance:** Owner-merged PRs #47–#49 and [run 45170096840](https://github.com/damiengreig-home/agent-operating-standards/actions/runs/45170096840) establish historic source integration and both final-head source CI jobs PASS for PR #49. [Run 45165516740](https://github.com/damiengreig-home/agent-operating-standards/actions/runs/45165516740) observed 21 selections historically, staged changes and proposed PR #48. Live Environment readback, post-merge no-change sync, repaired checkpoint fidelity, native discovery and lifecycle enforcement remain unverified. This assessment added no new test fixtures.

## Remaining work and dependencies

- **Remaining in authorised scope:** No further planned source change; verify actual exact-head CI and report any failures separately.
- **Blockers / waiting conditions:** No source-level defect was demonstrated. A current read-only Environment value, a genuinely post-PR-#48 sync result, a post-PR-#47 independent Codex fidelity comparison and native transfer/discovery evidence remain **NOT VERIFIED**, not FAIL or implied PASS.
- **Other roadmap work:** [AOS-GOV-033](docs/ROADMAP.md#work-package-allocations) records the conditional retirement, now source-integrated by owner-merged PR #48. [AOS-QA-037](docs/ROADMAP.md#aos-qa-037--post-retirement-operational-and-provider-acceptance) qualifies that outcome; unverified native/operational gates require distinct owner-authorised evidence.
- **Deferred work:** Native skill discovery, lifecycle-hook guarantees, live Environment selection review and downstream adoption remain unverified or separately gated.

## Consequential decisions and authority

- **Constraints and rationale affecting resumption:** Preserve durable AOS capabilities and the historical conditional design. Distinguish persistence from owner-requested transfer, historical Environment workflow input from a **current** readback, and source removal from post-merge synchronisation or native client retirement. Retain PowerShell 7.6 or newer 7.x, owner-only authority and targeted evidence without new generic tests.
- **Owner questions / approvals:** Owner retains PR acceptance/merge. A read-only current Environment receipt and existing scheduled sync may be supplied separately. A manual sync dispatch, any Environment mutation or any write-capable native-client test requires explicit action-specific owner authority.
- **Current permission boundaries:** This checkpoint grants no extra Git mutation, merge, approval, disclosure, provider configuration, external delegation or production authority.

## Git, PR and acceptance state

- **Working tree and branch visibility:** Remote GitHub main and affected source were inspected on 2026-11-25; the owner local checkout and live Environment were not inspected. No assertion is made about future live refs.
- **PR / CI / review:** Inspect any future PR and CI at its exact current head, not this historical baseline; no mutable PR state or passing CI is asserted by this checkpoint.
- **Merge / deployment:** Not authorised in this child scope; no deployment.
- **Evidence limitations:** The historic 11:28 UTC workflow input matches 21 skills but preceded PR #48's 11:31 UTC merge; it cannot prove current Environment alignment or post-merge idempotence. Source and synthetic CI cannot prove retained checkpoint context, native transfer authority, discovery or guaranteed lifecycle hooks. The pre-fix Codex P1 omission still warrants targeted native rerun.

## Resumption instructions

- **Next authorised action:** None beyond checking revision-specific validation for the compatibility correction. Owner-controlled PR review, current read-only Environment observation, subsequent sync acceptance and fresh-client write-capable verification are separate owner actions or authority gates.
- **Minimum verification:** Recheck `main`, changed-file inventory, exact-head CI and package authority before subsequent work; compare any new Environment/sync/native-client receipt with the dated [QA-037 matrix](docs/ASSESSMENT.md#2026-11-23-addendum-aos-qa-037-post-retirement-operational-and-provider-acceptance).
- **When to consult deeper sources:** [Assessment](docs/ASSESSMENT.md), [roadmap](docs/ROADMAP.md), [handoff skill](skills/custom/handoff/SKILL.md), [session-transfer skill](skills/custom/session-transfer/SKILL.md) and [roadmap governance](guidance/roadmap-and-artefacts.md#documentation-discipline).
- **Session and model:** Return normal six-part result to the AOS master; no automatic transfer. GPT-6 Medium for bounded source changes and High for consequential provider/authority decisions.
- **Closure condition if no active work:** Reopen only for separately authorised provider/operational acceptance or a new substantive source defect; do not treat this checkpoint's own eventual merge as new runtime acceptance evidence.

## Execution checkpoints (optional, newest first)

None.

## Authoritative references

- **AGENTS:** [AGENTS.md](AGENTS.md)
- **ROADMAP:** [ROADMAP.md](docs/ROADMAP.md)
- **DECISIONS:** [DECISIONS.md](docs/DECISIONS.md)
- **CHANGELOG:** [CHANGELOG.md](docs/CHANGELOG.md)
- **Design / specifications / evidence:** [DESIGN.md](docs/DESIGN.md), [ASSESSMENT.md](docs/ASSESSMENT.md), [handoff skill](skills/custom/handoff/SKILL.md) and [session-transfer skill](skills/custom/session-transfer/SKILL.md).
