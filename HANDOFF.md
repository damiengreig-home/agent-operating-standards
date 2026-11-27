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
- **Observed at:** 2026-11-27 (Australia/Perth); verified remote baseline for owner question quality.
- **Branch / observed implementation revision:** Remote `main@7393f13f6b9ff2811746be4d946b6af349d515a8` verified before AOS-GOV-040; dated baseline, not a permanent HEAD claim. Inspect the carrying change and exact-head CI independently.
- **Current or last completed work package:** `AOS-GOV-040 | Strengthen Owner Question Quality`.
- **Status:** `no-active-work` for the bounded source implementation; exact-head CI and owner integration are separate gates. Prior operational/native-client evidence limitations remain.
- **Last contributing agent/session:** ChatGPT Web with connected GitHub source access; AOS checkpoint skill consulted manually, not proven natively discovered.
- **Scope and exclusions:** Canonical process governance, linked agent and specialist operator guidance, existing synthetic test module, roadmap/decision/change history and checkpoint. No downstream, vendor, shell baseline, provider configuration, local checkout, live Environment or protected integration changes.

## Completed and verified

- **Owner question quality:** [Canonical gate](core/process-governance.md#owner-question-quality) and linked chat/operator guidance define necessary, material and transparent questions, deterministic acceptance defaults, non-interactive optional overrides, evidence linkage, authority and redacted safe stops. Existing [representative fixtures](tests/test_owner_execution.py) cover these decision paths. The exact fixture blob `4323d0cf79bf85ae4a977461826ee061a78fce8f` from implementation revision `f83ccec926d0984b857adb1f616a27a5a3bf19a9` was hash-verified and executed offline on Python 3.13.5 (Linux): 17 tests PASS. Full local repository validation was unavailable; the local fixture result is not exact-head CI, independent review or native-client acceptance.

- **Owner-execution simplification:** [Canonical rule](core/process-governance.md#owner-execution-simplification), [operator evidence](guidance/operator-evidence.md#applicable-evidence-reuse-and-targeted-retries) and [Windows delivery](guidance/windows-operator-commands.md#owner-executable-powershell-command-delivery) specify verified inputs, low-friction invocation, applicable receipt reuse, safe stops and redacted diagnostics. Representative [synthetic fixtures](tests/test_owner_execution.py) are selected in existing Windows CI. Actual execution, final-head CI and native/client acceptance require separate evidence; no local owner procedure or private input was executed here.

- **Feature-branch-only correction:** Owner direction is reflected in [canonical Git permissions](core/git-permissions.md#feature-branch-only-execution), entry point, external-skill guidance and the handover template. Source review and focused regression definition do not establish runtime enforcement; check exact-head CI independently. No local checkout or worktree was changed.

- **Compatibility correction:** Decision 63 sets the 7.6.0 minimum within 7.x; source guards and CI pin align to the 7.6 family, retaining safety and historical 7.7 anchor aliases. Official 7.6.9 archive SHA-256 was checked against upstream release metadata. Runtime results must be read from exact-head CI; native Codex/local execution is not established by source review.

- **Delivered outcome:** Confirmed the owner-merged 21-skill source retirement and the active runbook/manifest agreement; inspected the final-head source CI receipt and historical 21-skill workflow input. Identified that the successful sync produced PR #48 **before** its merge and therefore cannot demonstrate post-retirement no-change. Recorded a qualified seven-gate assessment and preserved the pre-fix Codex P1 omission as historical evidence, with after-fix native fidelity unverified.
- **Validation and acceptance:** Owner-merged PRs #47–#49 and [run 45170096840](https://github.com/damiengreig-home/agent-operating-standards/actions/runs/45170096840) establish historic source integration and both final-head source CI jobs PASS for PR #49. [Run 45165516740](https://github.com/damiengreig-home/agent-operating-standards/actions/runs/45165516740) observed 21 selections historically, staged changes and proposed PR #48. Live Environment readback, post-merge no-change sync, repaired checkpoint fidelity, native discovery and lifecycle enforcement remain unverified. This assessment added no new test fixtures.

## Remaining work and dependencies

- **Remaining in authorised scope:** None in bounded source implementation; exact-head CI and owner acceptance remain separate validation and integration gates.
- **Blockers / waiting conditions:** Prior operational evidence remains qualified. A current read-only Environment value, a genuinely post-PR-#48 sync result, a post-PR-#47 independent Codex fidelity comparison and native transfer/discovery evidence remain **NOT VERIFIED**, not FAIL or implied PASS.
- **Other roadmap work:** [AOS-GOV-033](docs/ROADMAP.md#work-package-allocations) records the conditional retirement, now source-integrated by owner-merged PR #48. [AOS-QA-037](docs/ROADMAP.md#aos-qa-037--post-retirement-operational-and-provider-acceptance) qualifies that outcome; unverified native/operational gates require distinct owner-authorised evidence.
- **Deferred work:** Native skill discovery, lifecycle-hook guarantees, live Environment selection review and downstream adoption remain unverified or separately gated.

## Consequential decisions and authority

- **Constraints and rationale affecting resumption:** Preserve durable AOS capabilities and the historical conditional design. Distinguish persistence from owner-requested transfer, historical Environment workflow input from a **current** readback, and source removal from post-merge synchronisation or native client retirement. Retain PowerShell 7.6 or newer 7.x, owner-only authority and targeted evidence without new generic tests.
- **Owner questions / approvals:** Owner retains PR acceptance/merge. A read-only current Environment receipt and existing scheduled sync may be supplied separately. A manual sync dispatch, any Environment mutation or any write-capable native-client test requires explicit action-specific owner authority.
- **Current permission boundaries:** This checkpoint grants no extra Git mutation, merge, approval, disclosure, provider configuration, external delegation or production authority.

## Git, PR and acceptance state

- **Working tree and branch visibility:** Remote GitHub main and affected source were inspected on 2026-11-27; the owner local checkout and live Environment were not inspected. No assertion is made about future live refs.
- **PR / CI / review:** Inspect any future PR and CI at its exact current head, not this historical baseline; no mutable PR state or passing CI is asserted by this checkpoint.
- **Merge / deployment:** Not authorised in this child scope; no deployment.
- **Evidence limitations:** The historic 11:28 UTC workflow input matches 21 skills but preceded PR #48's 11:31 UTC merge; it cannot prove current Environment alignment or post-merge idempotence. Source and synthetic CI cannot prove retained checkpoint context, native transfer authority, discovery or guaranteed lifecycle hooks. The pre-fix Codex P1 omission still warrants targeted native rerun.

## Resumption instructions

- **Next authorised action:** None for bounded source implementation. Verify exact-head CI before owner integration; prior operational/native acceptance remains separately scoped.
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
