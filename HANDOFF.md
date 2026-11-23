# Project handoff

> Template version: 2.5
> One source-controlled operational checkpoint. This is not a live PR dashboard, transfer prompt or authority grant.

## Project context

- **Purpose / current capabilities:** Provider-neutral AOS instructions with six mandatory and five task-triggered themes, proportionate engineering/security, PowerShell 7.7 operator guidance, six-part owner reporting, one persistent checkpoint skill and a distinct explicit-request transfer skill.
- **Architecture / operating model:** [Canonical entry](core/operating-principles.md), [persistence](skills/custom/handoff/SKILL.md), [owner-requested transfers](skills/custom/session-transfer/SKILL.md), [continuity contract](docs/DESIGN.md#continuity-contracts-aos-gov-028), [roadmap](docs/ROADMAP.md) and [local ticket rules](docs/agents/issue-tracker.md).
- **Current maturity / consequential constraints:** Source-defined skills and focused fixtures support distinct repository persistence and owner-facing prompt transfer. Source checks and manually consulted Markdown cannot prove native provider discovery, automatic trigger compliance or lifecycle hooks. Softaworks remains a separately governed imported reference.
- **Source of context:** [Design](docs/DESIGN.md), [decisions](docs/DECISIONS.md), [roadmap](docs/ROADMAP.md), [changelog](docs/CHANGELOG.md).

## Current execution state

- **Repository:** `damiengreig-home/agent-operating-standards`
- **Observed at:** 2026-11-23 (Australia/Perth), dated source baseline rather than permanent current HEAD.
- **Branch / observed implementation revision:** Historical starting remote `main@f83fe0f7537c591d4ffc6687b0e4437c9a251ce6`, observed on 2026-11-23 after AOS-OPS-029 integration. Verify subsequent revisions and live PR/CI externally before acting.
- **Current or last completed work package:** `AOS-GOV-030` | Implement Owner-Requested Session Transfers.
- **Status:** `no-active-work` for the bounded source implementation outcome; this status does not certify separate provider behaviour or integration.
- **Last contributing agent/session:** ChatGPT Web agent using manually consulted AOS Markdown and the connected GitHub interface; no native discovery was observed.
- **Scope and exclusions:** AOS-owned transfer skill/templates, entry pointers, allocation/change record, root checkpoint and focused source/fixture validation. No vendored softaworks mutation, other repositories, provider setup, chat dispatch, subagents, publication or protected merge.

## Completed and verified

- **Delivered outcome:** Added separately versioned source templates and request-gated handover/handback procedure. The handover describes bounded proposed authority and next work; the handback describes actual verified results. Normal completion and checkpoint refresh remain separate. This describes the source-level capability, not an observed automatic runtime trigger.
- **Validation and acceptance:** The AOS-GOV-030 source and focused fixtures passed GitHub Actions [45105159890](https://github.com/damiengreig-home/agent-operating-standards/actions/runs/45105159890) with both `validate` (Windows, pinned PowerShell 7.7) and `test-selective-skills` (Linux) PASS on observed revision `ac970eb49ae83526bcef0abb4c0256cc46b6699c`, 2026-11-23. Subsequent changes require their own revision-specific checks. Representative native skill discovery, autonomous request gating and lifecycle hooks remain `Not verified`.

## Remaining work and dependencies

- **Remaining in authorised scope:** None in the bounded source implementation; independently verify the final revision's required CI before the owner integration decision.
- **Blockers / waiting conditions:** No asserted provider-native acceptance; future provider assurance remains [proposed AOS-QA-032](docs/ROADMAP.md#agent-continuity-and-instruction-simplification-2026-11-23).
- **Other roadmap work:** Proposed 031–033 packages require separate owner authorisation and allocation.
- **Deferred work:** Provider-native discovery, negative behavioural confirmation and conditional imported softaworks retirement.

## Consequential decisions and authority

- **Constraints and rationale affecting resumption:** [Decisions 60–62](docs/DECISIONS.md) retain one agent-maintained checkpoint, owner-requested transfers and conditional later vendor retirement.
- **Owner questions / approvals:** None within already settled transfer contract; any future integration/replacement decision requires actual owner authority.
- **Current permission boundaries:** A transferred prompt, source skill or root checkpoint grants no additional Git, confidentiality, delegation, protected merge or operational permissions.

## Git, PR and acceptance state

- **Working tree and branch visibility:** The owner's separate Windows worktree was not accessible; remote evidence requires fresh verification before new work.
- **PR / CI / review:** Baseline AOS-OPS-029 [PR #41](https://github.com/damiengreig-home/agent-operating-standards/pull/41) merged at `f83fe0f7537c591d4ffc6687b0e4437c9a251ce6` on 2026-11-23. AOS-GOV-030 source revision `ac970eb49ae83526bcef0abb4c0256cc46b6699c` had both required jobs PASS in workflow [45105159890](https://github.com/damiengreig-home/agent-operating-standards/actions/runs/45105159890). Reverify any later revision and mutable PR/review state externally.
- **Merge / deployment:** No deployment is part of these skills. Integration or owner acceptance must be supported by the actual reviewed Git evidence, not this checkpoint.
- **Evidence limitations:** Source reading and deterministic fixture checks do not establish agent invocation, independent reviewer participation, provider-native skill discovery or automatic lifecycle event enforcement.

## Resumption instructions

- **Next authorised implementation action:** None. Further packages require an owner-issued bounded scope.
- **Minimum verification:** Read [AGENTS.md](AGENTS.md), this checkpoint and mandatory themes; then verify actual remote revision, PR/checks, permitted diff and owner decisions.
- **When to consult deeper sources:** [Contract B](docs/DESIGN.md#continuity-contracts-aos-gov-028), [session-transfer skill](skills/custom/session-transfer/SKILL.md), [handoff skill](skills/custom/handoff/SKILL.md), and relevant [roadmap](docs/ROADMAP.md) material.
- **Session and model:** Close the bounded ChatGPT Web implementation session after required validation/review handoff to the owner, returning normal completion to the master. Use capable engineering Medium for bounded follow-up; High for unresolved governance/assurance decisions. Generate owner-facing transfer content only when explicitly requested.
- **Closure condition if no active work:** The defined source slice is complete; no status-only post-merge checkpoint is required. Independently verify revision and CI before owner review.

## Execution checkpoints (optional, newest first)

None.

## Authoritative references

- **AGENTS:** [AGENTS.md](AGENTS.md)
- **ROADMAP:** [ROADMAP.md](docs/ROADMAP.md)
- **DECISIONS:** [DECISIONS.md](docs/DECISIONS.md)
- **CHANGELOG:** [CHANGELOG.md](docs/CHANGELOG.md)
- **Design / specifications / evidence:** [DESIGN.md](docs/DESIGN.md), [handoff skill](skills/custom/handoff/SKILL.md), [handover](skills/custom/session-transfer/references/HANDOVER.template.md) and [handback](skills/custom/session-transfer/references/HANDBACK.template.md).
