# agent-operating-standards — Design

**Version:** 0.7.1 candidate  
**Status:** Shared handoff integrated via PR #8; Codex/Copilot consuming pilot implemented via dbt-agentic-framework PRs #3–#5; final post-PR-#5 live resumption check remains unverified  
**Date:** 2026-11-03

## Purpose and boundary

This repository owns **user-generic operating expectations** across otherwise unrelated software, data, analytics, publishing and AI projects. Consistent agent behaviour and low maintenance are the objective; deduplication is not.

The eleven theme documents under `core/` specify actual operating behaviour. The entry point now requires a full initial read once per new session when needed, and allows reuse of verified unchanged theme contents in later tasks within that session. A rule qualifies only if it represents the owner's cross-project preference independently of any project, client, cloud platform, application domain or specialist framework. Matching wording in several source files is not enough.

## Canonical content model

- `core/operating-principles.md` is the stable index/adapter target; it must not repeat normative rules.
- Each of the eleven canonical theme files owns one concern. Keep instructions focused on what to do, when they apply, and when to stop or escalate.
- Existing project architectures, domain governance, editorial approval schemas, client policies, security contracts, deployment limits and specialist skills **stay local**.
- Provider constraints, organisational controls, explicit narrower task instructions and justified local project requirements remain effective.

## Desktop integrations

Codex Desktop and GitHub Copilot Desktop on Windows have demonstrated user-level pointer receipt, explicit reading of the canonical entry and all eleven themes. A Codex session in a second repository demonstrated cross-repository applicability. Copilot demonstrated selective local skill discovery. These tests do **not** establish automatic full-content injection or real-world autonomous work. Claude Desktop Code remains deferred.

The canonical working checkout is `C:\Repo\Home\agent-operating-standards`. Maintain the current adapter target rather than changing installations during content consolidation.

## Consolidation and verification

Consolidate user-generic preferences into substantive rules without copying and imposing project-specific controls. Compare concerns across files to avoid contradictory or needlessly duplicate directives. Initial read-only scenario assessments by both active desktop clients recognised routine Git delegation, stricter local controls, protected operations, architectural challenge and prompt conventions. Codex and Copilot identified minor ambiguity around authorised disclosure, duplicate checkpoints and re-reading overhead; those three rules were clarified and require focused recheck, not a full repeat of the five scenarios. Do not trigger any of those actions during validation.

Do not introduce a provider-neutral loader, custom sync tooling, mandatory per-repo adapters, bespoke policy engine or new skill registry without demonstrated need.

## Durable project state and handoff skill

The owner-facing six-part completion report remains in [`core/reporting.md`](../core/reporting.md). Its compact output template supports consistent communication; it is not a persistent session store. The project-owned, source-controlled `HANDOFF.md` instead holds a **current execution checkpoint** for safe resumption across sessions and providers, with the [shared `handoff` skill](../skills/handoff/SKILL.md) supplying the detailed reconciliation and update procedure and a [versioned template](../skills/handoff/references/HANDOFF.template.md). Short core rules require discovery and meaningful checkpointing; the full skill is loaded only when relevant. Provider instruction loading and skill discovery are separate mechanisms, to be validated in real clients.

For agent-maintained consuming repositories, the expected set of five project artefacts is `AGENTS.md`, `ROADMAP.md`, `DECISIONS.md`, `CHANGELOG.md`, and `HANDOFF.md`. Co-locate all five canonical project artefacts at repository root for consistent discovery. Adopt this convention in scoped feature-branch migrations by finding existing equivalent documents, preserving their history and repairing inbound links and automated references. Do not create duplicate live registers, silently override framework-owned contracts or introduce new review gates. Where binding local constraints prevent co-location, document the conflict and obtain a narrow exception. `ROADMAP.md` owns sequenced work, `DECISIONS.md` settled choices, `CHANGELOG.md` material history, `AGENTS.md` agent bootstrap, and `HANDOFF.md` current work state.

A handoff is **context-rich but not comprehensive**: a new agent should be able to understand the project and resume its last/current authorised execution using `AGENTS.md` and `HANDOFF.md`, after verifying mutable facts. The handoff summarises the resulting project capabilities, consequential architecture/decisions, actual execution state and safe next action; it is not a second changelog or replacement for authoritative design. A small, optional set of past checkpoints is retained only when its context still materially affects resumption. Do not fabricate historical sessions or duplicate merged-PR inventories.

**Selective bootstrap:** always-applicable [agent behaviour](../core/agent-behaviour.md) requires reading `AGENTS.md` and `HANDOFF.md` when present, followed by the minimum current Git/PR reconciliation. The detailed [handoff skill](../skills/handoff/SKILL.md) specifies when to consult particular roadmap, design, decision or history sections instead of rereading them all. This never overrides mandatory project or provider loading requirements.

**Terminal workstreams:** retain `HANDOFF.md` when all authorised implementation work is completed. Use `no-active-work`, the last verified delivered outcome and `Next authorised implementation action: None`; do not invent work or discard project context. Distinguish blocked, paused, awaiting-owner-review and no-active-work states. A later work package reopens an active handoff under its own authority.

**Merge-stable closure, validated by a real failure:** The dbt-agentic-framework pilot's first terminal checkpoint (PR #4) stored its *own* pending review status; immediately after merge, Copilot correctly flagged it as stale. Corrective PR #5 moved transient administrative PR state out of the durable checkpoint and preserved only dated historical evidence plus live-reconciliation instructions. Do not generate an endless chain of handoff-only PRs to acknowledge their own merges. For an active workstream, dated PR status remains useful; for `no-active-work`, the status of the PR carrying the checkpoint belongs in PR review metadata and owner-facing reports. The final post-PR-#5 runtime verification has not yet been observed.

The first implementation is Markdown-only. On first adoption the handoff skill builds an initial checkpoint from verified branch/HEAD/PR/working-tree state, active roadmap work, relevant decisions, and changelog history; changelog entries alone are not evidence that acceptance or deployment remains current. An intentional checkpoint may be committed to an authorised feature branch; no handoff is itself authority to commit, merge, deploy or publish. Start/end lifecycle hooks, auto-sync services, concurrency frameworks and compulsory per-repository skill copies remain deferred until a representative Codex/Copilot pilot justifies them.

See [ASSESSMENT.md](ASSESSMENT.md), [DECISIONS.md](../DECISIONS.md), [CHANGELOG.md](../CHANGELOG.md) and [ROADMAP.md](../ROADMAP.md).
