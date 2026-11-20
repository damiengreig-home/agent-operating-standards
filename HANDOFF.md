# Project handoff

> Template version: 2.3
> Context-rich, source-controlled operational checkpoint. Not an authority grant, current-HEAD assertion, session-transfer artefact or substitute for live verification.

## Project context

- **Purpose / current capabilities:** Provider-neutral shared agent standards: six mandatory and five task-triggered themes, scope-first material review, optional governed external skills, AOS-GOV-018 plain-English completion reporting, a PowerShell 7.7 operator baseline under AOS-OPS-019, AOS-OPS-020 review-readiness and evidence-coverage guidance, and AOS-OPS-021 tiered frontmatter guidance. Linked instructions require actual retrieval.
- **Architecture / operating model:** Native Codex/Copilot pointers reference the canonical entry; [optional handoff skill](skills/handoff/SKILL.md) maintains the source-controlled checkpoint. [Plain-English completion summary plus six evidence-focused items](core/reporting.md#required-completion-report-every-prompt) is separate from owner-requested handover/handback; master → child → master. External skills are assessed, selectively invoked or manually applied from pinned read-only local/remote source, not new authority or mandatory runtime dependencies. Offline local resolution is described in the external skill guidance; actual owner-host access is unverified. The focused validator uses pinned safe YAML parsing for skills and automatically matched Copilot instructions, alongside Markdown and synthetic safety checks; it does not enforce native provider permissions or discovery.
- **Current maturity / consequential constraints:** Historical eleven-theme reading, 2026-11-03 dbt handoff pilot PASS and 17 November AOS-GOV-013 assessment are preserved. Owner-supplied 18 November evidence shows both providers' initial six-theme retrieval and observable reuse PASS, native mechanism PASS WITH LIMITATIONS; technical enforcement NOT VERIFIED, accepted as procedural governance under decision 47. Historical Copilot S4-1 FAIL, specialist retrieval limitations, native handoff skill discovery and automatic write-back remain documented. New external skill native invocation and bootstrap compatibility NOT VERIFIED; see [provider assurance reconciliation](docs/DESIGN.md#aos-ops-014-provider-assurance-reconciliation) and [external skill guidance](guidance/external-skills.md).
- **Source of context:** [Design](docs/DESIGN.md), [Roadmap](docs/ROADMAP.md), [Decisions](docs/DECISIONS.md), [Change history](docs/CHANGELOG.md).

## Current execution state

- **Repository:** `damiengreig-home/agent-operating-standards`
- **Observed at:** 2026-11-20 (Australia/Perth), remote GitHub evidence; mutable PR and CI status requires live reconciliation.
- **Branch / observed implementation baseline:** AOS-OPS-021 reconciles against verified `main@c6bdd4fa22e9f7e56453bfec2ce714a85a40e3c9`, including merged AOS-OPS-020 PR #31; this dated baseline is not a current-HEAD assertion.
- **Current or last completed work package:** AOS-OPS-021 | Validate Skill and Scoped Instruction Metadata.
- **Status:** `no-active-work` within the bounded source implementation; exact-head CI evidence, owner review and protected integration are verified independently from live GitHub records.
- **Last contributing agent/session:** GPT-6, owner-approved tiered metadata guidance and validator changes.
- **Scope and exclusions:** AOS frontmatter guidance and entry-point pointer, validator, pinned validation dependency, CI installation step and durable records only; no change to PowerShell fixture, downstream repository, provider configuration, AWS action, protected merge or release authority.

## Completed and verified

- **Delivered outcome:** [AOS-OPS-021](docs/ROADMAP.md#aos-ops-021--validate-skill-and-scoped-instruction-metadata) establishes [tiered frontmatter authoring](guidance/frontmatter.md), required Agent Skills YAML and automatically matched Copilot `applyTo` metadata with explicit repository-wide Markdown exclusions. The [validator](scripts/validate.py) safely parses YAML, rejects duplicate keys and validates negative fixtures; [Windows CI](.github/workflows/validate.yml) installs the pinned [parser dependency](requirements-validation.txt). Development guidance links the policy for new/edited applicable files. Existing [AOS-OPS-020 review-readiness guidance](docs/ROADMAP.md#aos-ops-020--clarify-review-readiness-and-evidence-coverage), six mandatory/five task-triggered themes, reporting, handoff topology and PowerShell 7.7 safety remain intact.
- **Validation and acceptance:** Source history confirms AOS PR #29 integrated at `642d44915895e67d836d2dd7d77f0e5ed6471cca`, PR #30 at `4c5340a22183d97ee98e0c59eecdb710f7391e11`, and PR #31 at `c6bdd4fa22e9f7e56453bfec2ce714a85a40e3c9`. Any AOS-OPS-021 source/CI test success belongs to the exact tested revision in its GitHub PR record, not this durable snapshot. Source validation does not demonstrate Codex/Copilot discovery, inclusion, compliance or owner acceptance.

## Remaining work and dependencies

- **Remaining in source implementation scope:** None once the scoped source and validation changes meet their actual PR checks. Correct an evidenced CI/review failure on the same feature branch; owner integration and any downstream pilot remain separately controlled.
- **Blockers / waiting conditions:** Native client skill acceptance remains an evidence limitation, not a new mandatory runtime dependency or a grant to configure a client.
- **Other roadmap work:** AOS-GOV-013 and AOS-OPS-014 historical outcomes preserved. REC-03–REC-06 conditional/deferred, REC-07 rejected.
- **Deferred work:** Actual provider-native conformance and any downstream pilot require applicable authority and capability; no downstream package allocated.

## Consequential decisions and authority

- **Constraints and rationale affecting resumption:** Decision 52 approves tiered metadata rather than universal frontmatter; source YAML correctness does not override instruction precedence or authority. Earlier decisions 40/42/44–51 and the PowerShell 7.7 one-paste operator safeguards remain applicable. The previously omitted decision 50/51 register entries are now reconciled from owner-approved PR #30 evidence; they retain historical 5.1 evidence and current 7.7 safeguards.
- **Owner questions / approvals:** No unresolved design decision within the source scope. This checkpoint asserts no owner acceptance or integration decision.
- **Current permission boundaries:** No new Git, provider configuration, delegation, downstream, release or production authority from this checkpoint or any external skill.

## Git, PR and acceptance state

- **Working tree and branch visibility:** Verified remote integration baseline `main@c6bdd4fa` (20 November 2026); owner's local checkout not inspected. Live branch/PR revisions must be checked on resumption.
- **PR / CI / review:** AOS-GOV-018 [PR #29](https://github.com/damiengreig-home/agent-operating-standards/pull/29), AOS-OPS-019 [PR #30](https://github.com/damiengreig-home/agent-operating-standards/pull/30) and AOS-OPS-020 [PR #31](https://github.com/damiengreig-home/agent-operating-standards/pull/31) are historical merged prerequisites. For subsequent changes, reconcile any parallel branch allocations and current PR checks from live GitHub before merging.
- **Merge / deployment:** No deployment in scope.
- **Evidence limitations:** Safe YAML parsing and static fixtures establish source-contract properties, not actual provider selection or enforcement; runtime and CI success are attributable only to their own revisions. PowerShell synthetic fixtures do not establish real AWS, downloaded-script policy or native client security; historical provider limitations remain.

## Resumption instructions

- **Next authorised implementation action:** None in completed source scope; verify live state and applicable authority before any further action.
- **Minimum verification:** Read [AGENTS.md](AGENTS.md), this checkpoint and [canonical entry](core/operating-principles.md); inspect live branch/PR evidence, the YAML validator result and full Windows PowerShell 7.7 regression.
- **When to consult deeper sources:** Roadmap for scope, decisions for authority, external skill guidance when relevant, design for evidence, change history for material evolution.
- **Session and model:** Reuse the currently authorised session for AOS-OPS-021 CI/review corrections; GPT-6 Medium, High for material provider/authority conflicts. No child chaining or automatic handback.
- **Closure condition if no active work:** Tiered metadata policy, validator and durable records delivered in scope; any separate provider acceptance, downstream rollout or broad documentation uplift requires applicable authority. No merge-acknowledgement-only PR.

## Execution checkpoints (optional, newest first)

- None.

## Authoritative references

- **AGENTS:** [AGENTS.md](AGENTS.md)
- **ROADMAP:** [ROADMAP.md](docs/ROADMAP.md)
- **DECISIONS:** [DECISIONS.md](docs/DECISIONS.md)
- **CHANGELOG:** [CHANGELOG.md](docs/CHANGELOG.md)
- **Design / specifications / evidence:** [DESIGN.md](docs/DESIGN.md), [external skill guidance](guidance/external-skills.md), [validator](scripts/validate.py), [handoff skill](skills/handoff/SKILL.md), [template v2.3](skills/handoff/references/HANDOFF.template.md).
