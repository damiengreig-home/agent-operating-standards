# agent-operating-standards — Design

**Version:** 0.6.1  
**Status:** Enriched standards owner-approved; initial two-provider scenarios passed; targeted clarification recheck pending  
**Date:** 2026-10-17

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

See [ASSESSMENT.md](ASSESSMENT.md), [DECISIONS.md](DECISIONS.md), [CHANGELOG.md](CHANGELOG.md) and [ROADMAP.md](ROADMAP.md).
