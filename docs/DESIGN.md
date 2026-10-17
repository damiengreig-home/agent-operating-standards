# agent-operating-standards — Design

**Version:** 0.5.0  
**Status:** Modular user-generic design adopted; revised loading behaviour pending pilot verification  
**Date:** 2026-10-17

## Objective

Provide consistent personal operating standards across desktop agents, with minimal maintenance. Deduplication of project-specific instructions is not a goal.

## Eleven canonical themes

The approved structure is **eleven separately maintained Markdown files** in `core/`, each defining one concern: personal development, agent behaviour, standing Git permissions, security, reporting, prompting, content governance, process governance, architecture, cost efficiency and knowledge/evidence.

`core/operating-principles.md` is a **stable compatibility entry point**, not a second normative copy of the rules. It names the eleven source files and explicitly directs agents to read them. It preserves the existing Codex and Copilot user-level adapter path during this transition. The simple links **do not themselves prove provider imports**.

## Authority and inclusion

A common rule is in scope only when it expresses the owner's general preference independently of any one organisation, client, project, tech stack or data domain. Repeated text or skills in different projects are **not** a reason to migrate them.

Project repositories retain specialised framework dispatch, product architecture, domain semantics, release/deployment controls, project technical conventions and local constraints. Provider security restrictions and more restrictive task instructions remain in effect.

## Integration

- Local checkout: `C:\Repo\Home\agent-operating-standards`.
- Codex Desktop: user-level `%USERPROFILE%\.codex\AGENTS.md` points to `core/operating-principles.md`.
- GitHub Copilot Desktop: user-level `%USERPROFILE%\.copilot\copilot-instructions.md` points to the same stable entry.
- Earlier desktop tests established pointer receipt and an explicit read of the **former monolithic file**. They do **not** verify the new eleven-file traversal.
- Claude Desktop Code: deferred pending suitable product access.

## Pilot for modular loading

After pulling the updated branch, run **one new read-only session per active provider**. Ask which eleven files it actually opened, distinguishing initial context from explicit reads and applying the repository's narrower rules. This is an instruction-loading regression test, not a request for Git operations or source-project edits.

If the provider omits files, revise the thin entry-point instructions before introducing scripts, symlinks or replication. Do not silently fall back to multiple normative copies.

## Maintenance and non-goals

Change each rule in its one owning theme, keep the index stable and amend the decision register/change history only for material changes. Avoid extra loaders, manifests, registries, content sync, broad code review, and automatic production/publication permission.

See [ASSESSMENT.md](ASSESSMENT.md), [DECISIONS.md](DECISIONS.md) and [CHANGELOG.md](CHANGELOG.md).
