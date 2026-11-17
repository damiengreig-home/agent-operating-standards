# agent-operating-standards — Roadmap

**Status:** Shared handoff and reporting merged; consuming-repository pilot accepted after independent post-PR-#5 verification. Preferred docs-owned governance-record layout adopted as a separately reviewed documentation change.

| Stage | Status | Outcome / acceptance |
| --- | --- | --- |
| Source Markdown inventory | Completed (paths) | 713 Markdown paths inventoried across six repositories; not an exhaustive body-by-body review |
| Targeted classification | Completed | Separate personal operating preferences from project-specific contracts and skills |
| Foundation design and integration | Merged to `main` via PR #1 | Eleven themes and stable entry point; Codex/Copilot reference traversal demonstrated |
| Personal Standards Consolidation | Merged via PR #2 | Substantive and actionable guidance in all eleven themes; source-boundary review and minimal duplication |
| Enriched-content validation | Complete for read-only scenarios and final wording recheck | Codex and Copilot scenario checks passed; three wording clarifications subsequently verified in Codex |
| Wider adoption | Conditional | Focused 2026-11-14 audit of eight consuming `AGENTS.md` entry points found stale reporting anchors and substantive-only wording; AOS adds compatibility and clarity, but downstream source corrections and behavioural checks require independently authorised repository scope |
| Claude Desktop integration | Deferred | No current product access requirement |
| Maintenance | Ongoing | One canonical definition per rule, concise evidence-led updates, no custom infrastructure |
| Selective instruction loading | Owner-approved; provider-client verification required | Six mandatory themes, five task-triggered themes; source checks are not proof of fresh Codex/Copilot runtime loading |
| Universal handoff, reporting and co-location | Merged via PR #8 | Root entry documents plus docs planning/decisions/history, context-rich HANDOFF, distinct owner reporting and selective bootstrap |
| Cross-provider handoff pilot | Accepted and complete | dbt-agentic-framework PRs #3–#5 merged; Codex/Copilot read-only resumption and terminal reasoning observed; owner-supplied final fresh-session check on merged PR #5 PASS. Automatic native skill discovery remains unverified and is not a required acceptance gate |

## Work-package allocations

This roadmap is the existing authoritative allocation surface for this repository; recording an ID is **not** authority to implement or merge. New package identifiers follow [the shared convention](../core/process-governance.md#work-package-naming-and-allocation). Use the live linked PR for mutable review/merge status rather than permanently embedding that state here.

| Identifier | Workstream | Intended outcome |
| --- | --- | --- |
| `AOS-GOV-001` | GOV, governance | Standardise repository-scoped work-package identification and reporting across shared operating guidance |
| `AOS-OPS-002` | OPS, operator workflows | Define reusable authority-first operator execution, provenance-aware evidence handback and safe PR consolidation without replacing consuming-repository contracts |
| `AOS-OPS-003` | OPS, operator workflows | Establish reliable Windows PowerShell 5.1 multiline Python execution with source fidelity, exclusive temporary-file creation, failure propagation and proportionate validation |
| `AOS-OPS-004` | OPS, operator workflows | Require AWS CLI authentication and identity preflight, approved session recovery, PowerShell 5.1 failure propagation and trustworthy resource evidence without extending production authority |
| `AOS-OPS-005` | OPS, operator workflows | Retain non-secret verified AWS authentication methods, check credential precedence and effective identity, recover via the correct provider and ensure fail-closed dependent PowerShell 5.1 procedures |
| `AOS-OPS-006` | OPS, operator workflows | Clarify external-system evidence progression, event/report chronology, causal confidence and permission boundaries for live diagnostics versus external submissions |
| `AOS-GOV-007` | GOV, governance | Separate universal six-part prompt completion from owner-requested session transfers and repository checkpoints, require explicit reuse/new-child/no-further-session advice, prohibit child chaining, and preserve legacy consumer reporting link navigation |
| `AOS-OPS-008` | OPS, operator workflows | Introduce a mandatory pre-delivery gate for downloaded PowerShell scripts: trust and SHA-256, confirmed 5.1/7 host, process-scoped invocation, policy limits, audit/apply separation, immediate exit-code handling and cross-repository entry-point visibility |
| `AOS-GOV-009` | GOV, governance | Make owner-approved **post-success, merge-stable** work-package outcomes consistent across source-controlled HANDOFF and ROADMAP, without preclaiming unverified approval, PR merge, deployment or activation; keep temporary PR status in PR metadata and owner completion reporting |
| `AOS-GOV-010` | GOV, governance | Codify project-neutral roadmap structure, chronology, work-package descriptions, status/estimate discipline and completion-date provenance while preserving project-owned conventions and merge-stable outcomes |
| `AOS-GOV-011` | GOV, governance | Repair downloaded PowerShell guidance and adopt owner-approved selective initial AOS reading, with provider verification explicitly distinguished from static validation |
| `AOS-GOV-012` | GOV, governance | Reconcile stale AOS current-state documentation and substantive handoff-template drift against verified repository evidence, preserving historical claims and merge-stable outcomes |
| `AOS-GOV-013` | GOV, governance | Independently assess actual Codex/Copilot selective instruction loading and authority behaviour in seven read-only scenarios, distinguishing observed client behaviour from prompted compliance and executable enforcement |

**Diagnostic skill consideration (AOS-OPS-006):** Defer a shared external-system diagnostic skill pending demonstrated reuse across unrelated systems and evidence that an optional procedure adds value beyond the core. The SEO-specific `seo-crawl-assurance` remains a domain-owned candidate, not an AOS skill. `AOS-SKL-007` is a possible future proposal, **not an allocated or authorised work package**.

## Sequence

1. Enrich the eleven theme files with instructions specifying context, desired behaviour, and meaningful escalation limits.
2. Assess consistency, links and overlap without transplanting project policies or specialist skills.
3. Owner approved initial content; Codex and Copilot completed scenario checks and surfaced narrow wording issues.
4. PR #2 was merged after owner review; PR #7 later added Windows guidance. Preserve `core/operating-principles.md` as the tested entry point.
5. [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8) merged. The separately scoped dbt-agentic-framework pilot merged [PRs #3–#5](https://github.com/damiengreig-home/dbt-agentic-framework/pulls?q=is%3Apr+is%3Amerged), exposing and correcting a terminal-checkpoint self-reference defect. Final read-only resumption check against merged PR #5 completed with PASS, without creating an additional administrative handoff PR.

Initial handoff discovery by repository link, safe reconciliation, selective reading and terminal-state reasoning have been observed across Codex and Copilot; automatic skill discovery and same-context provider transfer are not demonstrated. The final independent post-PR-#5 check was reported PASS on 2026-11-03. Publication, protected merges and source-repository modifications require their own authority.

## OPS-001 consumption sequence

`AOS-OPS-002` defines documentation guidance in AOS only. After owner review and merge, independently authorise and implement `SDC-OPS-001` in `signal-distilled-content`, then `SDW-OPS-001` in `signal-distilled-website`, followed by read-only integrated OPS-001 acceptance. A later, separate website work package may optimise six-stage GitHub Actions validation duration. Each repository retains its own work-package allocation, permissions, owner decisions, immutable evidence and release controls.

## External framework controls audit follow-up (2026-11-17)

**Workstream:** Existing `GOV` (governance), not a new workstream. **Basis:** The owner's read-only 18-repository *External Agent Framework Controls and Operating Standards Audit* (17 November 2026). The audit itself did not modify AOS and identified no substantiated P0 deficiency. The owner authorised two discrete P1 follow-ups; the remaining recommendations do not grant implementation authority.

- **`AOS-GOV-012 | Reconcile AOS Documentation Currency and Consistency` (REC-01):** Bounded feature-branch update to reconcile current-status summaries in `HANDOFF.md` and `docs/DESIGN.md`, assess the v2.1/v2.3 handoff-template difference, and repair only related links/metadata. Preserve historical acceptance and the merge-stable handoff/roadmap rules. Exit: evidence-backed, consistent current context, focused validation, narrow owner-reviewed PR. Relative cost/effort: low/small. Primary risk: inadvertently rewriting valid historical claims.
- **`AOS-GOV-013 | Validate Codex and Copilot Instruction Loading and Authority` (REC-02):** Separately authorised, read-only acceptance against current Codex and Copilot clients using seven focused scenarios: mandatory six-theme reading; development trigger; prompting/transfer trigger; denial of unsolicited transfer and child chaining; owner merge/deploy boundaries; distrust of retrieved instructions; reuse of unchanged loaded content. Record direct observations, simulated/prompted outcomes, blocked cases and evidence limits. Exit: reproducible results matrix for both clients with explicit limitations. Relative cost/effort: low/small–medium. Primary risk: mistaking instruction compliance for provider-native loading or technical permission enforcement. No repository edits or PR are authorised for this validation.

**Sequencing:** Complete the bounded `AOS-GOV-012` documentation work first to establish a consistent baseline; run `AOS-GOV-013` separately. Neither work package permits changing consuming repositories, introducing a new framework/skill, executing third-party agents or exercising deployment, publication or merge authority. REC-03–REC-06 remain conditional/deferred and REC-07 is rejected for AOS.
