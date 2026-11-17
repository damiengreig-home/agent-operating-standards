# agent-operating-standards — Design

**Historical design baseline:** AOS change-history 0.7.2 (2026-11-03, handoff/layout milestone), not the current revision of all operating standards  
**Status:** Shared handoff and consuming-repository pilot integrated; final post-PR-#5 resumption acceptance owner-reported PASS on 2026-11-03. Six-mandatory/five-task-triggered source policy adopted; independent current Codex/Copilot provider acceptance remains outstanding under AOS-GOV-013  
**Reconciled:** 2026-11-17, against historical main@c05286204c51dd73c8344351ca4cd37984f25ae3

## Purpose and boundary

This repository owns **user-generic operating expectations** across otherwise unrelated software, data, analytics, publishing and AI projects. Consistent agent behaviour and low maintenance are the objective; deduplication is not.

The eleven theme documents under `core/` specify actual operating behaviour. The entry point now requires an initial read of six mandatory core themes, with five further themes read when relevant to the task; verified unchanged contents may be reused within a session. This newer selective-loading decision supersedes the former mandatory eleven-theme initial traversal, but does not supersede any safety trigger or provider/project instruction. A rule qualifies only if it represents the owner's cross-project preference independently of any project, client, cloud platform, application domain or specialist framework. Matching wording in several source files is not enough.

## Canonical content model

- `core/operating-principles.md` is the stable index/adapter target; it must not repeat normative rules.
- Each of the eleven canonical theme files owns one concern. Keep instructions focused on what to do, when they apply, and when to stop or escalate.
- Existing project architectures, domain governance, editorial approval schemas, client policies, security contracts, deployment limits and specialist skills **stay local**.
- Provider constraints, organisational controls, explicit narrower task instructions and justified local project requirements remain effective.

## Desktop integrations

Historical Codex Desktop and GitHub Copilot Desktop tests on Windows demonstrated user-level pointer receipt and explicit reading of the canonical entry and the **former eleven-theme reading baseline**. A Codex session in a second repository demonstrated cross-repository applicability; Copilot demonstrated contextual local skill discovery. The later handoff pilot demonstrated explicit checkpoint access and resumption, not automatic native skill discovery. These results do **not** establish automatic full-content injection, native loading of the current six-mandatory/five-task-triggered policy or technical permission enforcement. Independent current Codex/Copilot instruction-loading and authority checks are reserved for AOS-GOV-013. Claude Desktop Code remains deferred.

The canonical working checkout is `C:\Repo\Home\agent-operating-standards`. Maintain the current adapter target rather than changing installations during content consolidation.

## Consolidation and verification

Consolidate user-generic preferences into substantive rules without copying and imposing project-specific controls. Compare concerns across files to avoid contradictory or needlessly duplicate directives. Initial read-only scenario assessments under the earlier loading baseline recognised routine Git delegation, stricter local controls, protected operations, architectural challenge and prompt conventions. Codex and Copilot identified minor ambiguity around authorised disclosure, duplicate checkpoints and re-reading overhead; those rules were clarified in source. These historical observations are not the independent behavioural acceptance for the later selective-loading policy. Do not trigger any of those actions during validation.

Do not introduce a provider-neutral loader, custom sync tooling, mandatory per-repo adapters, bespoke policy engine or new skill registry without demonstrated need.

## Durable project state and handoff skill

The owner-facing six-part completion report remains in [`core/reporting.md`](../core/reporting.md). Its compact output template supports consistent communication; it is not a persistent session store. The project-owned, source-controlled `HANDOFF.md` instead holds a **current execution checkpoint** for safe resumption across sessions and providers, with the [shared `handoff` skill](../skills/handoff/SKILL.md) supplying the detailed reconciliation and update procedure and a [versioned template](../skills/handoff/references/HANDOFF.template.md). Short core rules require discovery and meaningful checkpointing; the full skill is loaded only when relevant. Provider instruction loading and skill discovery are separate mechanisms, to be validated in real clients.

For agent-maintained projects, keep `AGENTS.md`, `HANDOFF.md`, and `README.md` at repository root. Prefer `docs/ROADMAP.md`, `docs/DECISIONS.md` (or an existing project-owned decision register), and `docs/CHANGELOG.md` (or established change history) under `docs/`. The three purposes remain distinct: delivery, accepted decisions, and material history. Adopt by discovering existing canonical records, moving only when justified, preserving content/history and updating incoming links and scripts. Do not create competing or empty registers, override framework-owned contracts, or add new approval gates. The accepted exception is the Changie-generated `.agents/meta/CHANGELOG.md` in `dbt-agentic-framework`. These are contributor-document organisation defaults, not client/engagement bootstrap rules.

A handoff is **context-rich but not comprehensive**: a new agent should be able to understand the project and resume its last/current authorised execution using `AGENTS.md` and `HANDOFF.md`, after verifying mutable facts. The handoff summarises the resulting project capabilities, consequential architecture/decisions, actual execution state and safe next action; it is not a second changelog or replacement for authoritative design. A small, optional set of past checkpoints is retained only when its context still materially affects resumption. Do not fabricate historical sessions or duplicate merged-PR inventories.

**Selective bootstrap:** always-applicable [agent behaviour](../core/agent-behaviour.md) requires reading `AGENTS.md` and `HANDOFF.md` when present, followed by the minimum current Git/PR reconciliation. The detailed [handoff skill](../skills/handoff/SKILL.md) specifies when to consult particular roadmap, design, decision or history sections instead of rereading them all. This never overrides mandatory project or provider loading requirements.

**Terminal workstreams:** retain `HANDOFF.md` when all authorised implementation work is completed. Use `no-active-work`, the last verified delivered outcome and `Next authorised implementation action: None`; do not invent work or discard project context. Distinguish blocked, paused, awaiting-owner-review and no-active-work states. A later work package reopens an active handoff under its own authority.

**Merge-stable closure, validated by a real failure:** The dbt-agentic-framework pilot's first terminal checkpoint (PR #4) stored its *own* pending review status; immediately after merge, Copilot correctly flagged it as stale. Corrective PR #5 moved transient administrative PR state out of the durable checkpoint and preserved only dated historical evidence plus live-reconciliation instructions. Do not generate an endless chain of handoff-only PRs to acknowledge their own merges. For an active workstream, dated PR status remains useful; for `no-active-work`, the status of the PR carrying the checkpoint belongs in PR review metadata and owner-facing reports. The final post-PR-#5 runtime verification was owner-supplied and PASS on 2026-11-03.

The implementation remains Markdown-only. At first adoption the handoff skill builds an initial checkpoint from verified branch/HEAD/PR/working-tree state, active roadmap work, relevant decisions and changelog history; changelog entries alone are not evidence of current acceptance or deployment. The integrated consuming-repository pilot and owner-reported post-PR-#5 PASS on 2026-11-03 support manual, source-controlled resumption, not native skill loading or automated write-back. An intentional checkpoint may be committed to an authorised feature branch; no handoff itself grants commit, merge, deployment or publication authority. Start/end lifecycle hooks, auto-sync services, concurrency frameworks and compulsory per-repository skill copies remain deferred because no demonstrated need justifies them.

See [ASSESSMENT.md](ASSESSMENT.md), [DECISIONS.md](DECISIONS.md), [CHANGELOG.md](CHANGELOG.md) and [ROADMAP.md](ROADMAP.md).
