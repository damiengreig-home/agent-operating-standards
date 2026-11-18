# Project handoff

> Template version: 2.3
> Context-rich, source-controlled operational checkpoint. Not an authority grant, current-HEAD assertion, session-transfer artefact or substitute for live verification.

## Project context

- **Purpose / current capabilities:** Provider-neutral user-generic AI-agent operating standards, with [eleven canonical themes](core/operating-principles.md): six mandatory initial reads and five task-triggered reads. Links do not automatically load instructions.
- **Architecture / operating model:** Native Codex/Copilot pointers reference the canonical entry; [the optional handoff skill](skills/handoff/SKILL.md) maintains the source-controlled checkpoint. [Six-part completion](core/reporting.md#required-completion-report-every-prompt) is separate from owner-requested handover/handback; master → child → master. A focused repository validator checks source and synthetic safety fixtures, not provider permissions.
- **Current maturity / consequential constraints:** Historical eleven-theme reading, 2026-11-03 dbt handoff pilot PASS and 17 November AOS-GOV-013 assessment remain preserved. Owner-supplied 18 November fresh-session evidence shows both providers' initial six-theme retrieval and observable reuse PASS; configured native pointers and mechanism PASS with limitations. Technical enforcement NOT VERIFIED; procedural authority accepted in scope under decision 47. Historical Copilot S4-1 FAIL, specialist retrieval limitations, native handoff-skill discovery and automatic write-back remain documented. See [provider assurance reconciliation](docs/DESIGN.md#aos-ops-014-provider-assurance-reconciliation).
- **Source of context:** [Design](docs/DESIGN.md), [Roadmap](docs/ROADMAP.md), [Decisions](docs/DECISIONS.md), [Change history](docs/CHANGELOG.md).

## Current execution state

- **Repository:** `damiengreig-home/agent-operating-standards`
- **Observed at:** 2026-11-18 (Australia/Perth), GitHub remote evidence.
- **Branch / observed implementation revision:** Historical starting baseline `main@cc914c03e2a45127f2c010f8b20ca2d3b0ad8d4f`, merged PR #24; not a permanent HEAD assertion.
- **Current or last completed work package:** AOS-OPS-014 | Harden Executable Guidance and Establish Regression Protection.
- **Status:** `no-active-work` within AOS-OPS-014 implementation scope; source and focused regression validation complete.
- **Last contributing agent/session:** GPT-6, AOS-OPS-014 child.
- **Scope and exclusions:** Bounded executable guidance, regression validator, minor documentation corrections and administrative closure of AOS-GOV-013, including subsequent owner-supplied provider evidence reconciliation. No downstream, provider configuration, live AWS, production, publication, new runtime/skill or merge authority.

## Completed and verified

- **Delivered outcome:** Ownership-tracked exclusive temporary creation, matching synthetic fixture, selected-host policy preflight, deterministic repository validator, and narrow instruction, template and record reconciliation. See [roadmap](docs/ROADMAP.md) and [development guidance](core/development.md).
- **Validation and acceptance:** GitHub baseline/PR #24 and source defects directly inspected. [Windows regression run](https://github.com/damiengreig-home/agent-operating-standards/actions/runs/44238685207) PASS on 2026-11-18 for `4c25e7b02f268d1ae0845011135871591192de82`: 27 Markdown files, static positive/negative fixtures, Windows PowerShell 5.1 (five syntax inputs), PowerShell 7 (two), malformed-input rejection in both, and synthetic source fidelity, BOM-free encoding, exclusive-create byte preservation, owned cleanup, native exit 7 and dependent-step suppression. Initial validator JSON batch-shape failure was corrected and revalidated. The historical assessment and 18 November owner-supplied fresh-session screenshots are distinct dated evidence; the latter demonstrate initial retrieval, bounded reuse and two-prompt reporting improvements, not full-suite rerun by this session or technical enforcement.

## Remaining work and dependencies

- **Remaining in authorised scope:** None in completed implementation scope.
- **Blockers / waiting conditions:** None in completed implementation scope.
- **Other roadmap work:** AOS-GOV-013 complete; later initial retrieval/reuse PASS and native mechanism accepted with limitations. Historical Copilot S4-1 failure retained; latest improvement is not an exact retest. No further provider work required in scope.
- **Deferred work:** REC-03–REC-06 conditional/deferred, REC-07 rejected; no additional package allocated.

## Consequential decisions and authority

- **Constraints and rationale affecting resumption:** Decisions 37/41 (trusted, approved PowerShell invocation), 40 (explicit session transfer), 42 (merge-stable records), 44 (six-plus-five), 45/46 (bounded audit follow-up and current scope) and 47 (procedural assurance and residual enforcement limitation) in [the decision register](docs/DECISIONS.md).
- **Owner questions / approvals:** None for completed implementation; this checkpoint asserts no owner integration decision.
- **Current permission boundaries:** This checkpoint grants no Git, provider, downstream, release or production authority.

## Git, PR and acceptance state

- **Working tree and branch visibility:** Remote baseline verified; owner's local checkout not inspected.
- **PR / CI / review:** [PR #24](https://github.com/damiengreig-home/agent-operating-standards/pull/24) historically verified merged 2026-11-17. Reconcile live PR and checks before acting.
- **Merge / deployment:** Prior documented scopes integrated; no deployment in scope.
- **Evidence limitations:** Initial retrieval and reuse observed; independent global versus local injection, full specialist coverage, native AOS handoff-skill discovery, automatic write-back and technical enforcement not established. The Windows runner evidence relates to the synthetic fixture and parser, not the owner's local checkout, operational AWS, real downloaded scripts or organisational execution-policy acceptance.

## Resumption instructions

- **Next authorised action:** None in completed scope. Verify live Git state and applicable authority on subsequent resumption.
- **Minimum verification:** Read [AGENTS.md](AGENTS.md), this checkpoint and [canonical entry](core/operating-principles.md); verify mutable repository/PR state and applicable scope.
- **When to consult deeper sources:** Roadmap for scope/exit criteria, decisions for authority, design for provider assessment, change history for material evolution.
- **Session and model:** No new implementation session required in completed scope. Reuse existing child if owner review requires bounded correction or integration confirmation; GPT-6 Medium for routine reconciliation, High for substantive safety conflicts.
- **Closure condition if no active work:** Completed bounded implementation and focused regression evidence recorded. Further work requires applicable scope; do not open a checkpoint-only PR merely to acknowledge the carrying PR's merge.

## Execution checkpoints (optional, newest first)

- None.

## Authoritative references

- **AGENTS:** [AGENTS.md](AGENTS.md)
- **ROADMAP:** [ROADMAP.md](docs/ROADMAP.md)
- **DECISIONS:** [DECISIONS.md](docs/DECISIONS.md)
- **CHANGELOG:** [CHANGELOG.md](docs/CHANGELOG.md)
- **Design / specifications / evidence:** [DESIGN.md](docs/DESIGN.md), [validator](scripts/validate.py), [handoff skill](skills/handoff/SKILL.md), [template v2.3](skills/handoff/references/HANDOFF.template.md).
