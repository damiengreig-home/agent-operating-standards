# agent-operating-standards — Design

**Version:** 0.6.0  
**Status:** Foundation merged; enriched personal standards proposed for review  
**Date:** 2026-10-17

## Purpose and boundary

This repository owns **user-generic operating expectations** across otherwise unrelated software, data, analytics, publishing and AI projects. Consistent agent behaviour and low maintenance are the objective; deduplication is not.

The eleven theme documents under `core/` specify actual operating behaviour. A rule qualifies only if it represents the owner's cross-project preference independently of any project, client, cloud platform, application domain or specialist framework. Matching wording in several source files is not enough.

## Canonical content model

- `core/operating-principles.md` is the stable index/adapter target; it must not repeat normative rules.
- Each of the eleven canonical theme files owns one concern. Keep instructions focused on what to do, when they apply, and when to stop or escalate.
- Existing project architectures, domain governance, editorial approval schemas, client policies, security contracts, deployment limits and specialist skills **stay local**.
- Provider constraints, organisational controls, explicit narrower task instructions and justified local project requirements remain effective.

## Desktop integrations

Codex Desktop and GitHub Copilot Desktop on Windows have demonstrated user-level pointer receipt, explicit reading of the canonical entry and all eleven themes. A Codex session in a second repository demonstrated cross-repository applicability. Copilot demonstrated selective local skill discovery. These tests do **not** establish automatic full-content injection or real-world autonomous work. Claude Desktop Code remains deferred.

The canonical working checkout is `C:\Repo\Home\agent-operating-standards`. Maintain the current adapter target rather than changing installations during content consolidation.

## Consolidation and verification

Consolidate user-generic preferences into substantive rules without copying and imposing project-specific controls. Compare concerns across files to avoid contradictory or needlessly duplicate directives. Run a targeted read-only behavioural recognition check in the two active desktop clients, exercising one routine Git case, one restricted action and one project-local exception. Do not trigger any of those actions during validation.

Do not introduce a provider-neutral loader, custom sync tooling, mandatory per-repo adapters, bespoke policy engine or new skill registry without demonstrated need.

See [ASSESSMENT.md](ASSESSMENT.md), [DECISIONS.md](DECISIONS.md), [CHANGELOG.md](CHANGELOG.md) and [ROADMAP.md](ROADMAP.md).
