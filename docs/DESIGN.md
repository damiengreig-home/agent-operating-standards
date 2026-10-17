# agent-operating-standards — Design

**Version:** 0.5.2  
**Status:** Eleven-theme modular reference traversal demonstrated in Codex and Copilot Desktop; Claude deferred  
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
- New read-only desktop tests demonstrated pointer receipt, then **explicit opening of the index and all eleven theme files**, with none missing, in both Codex and Copilot. Neither demonstrated automatic full-content injection.
- Claude Desktop Code: deferred pending suitable product access.

## Pilot and rollout

Both active clients passed the modular reference-traversal regression (owner-supplied session outputs); they explicitly opened the index and eleven themes. The user-level references, not the themes' full contents, were initially present. Existing project/task restrictions were recognised.

An owner-run read-only Codex session in `self-service-agentic-framework` demonstrated that the user-level reference also works in another repository without adding a local adapter. The agent explicitly read the index and all eleven themes and respected local architecture/security controls. This does not independently establish cross-repository behaviour for Copilot or automatic content injection. Do not infer automatic full-text injection, skill activation, or production authority. If any client omits a file, first correct the thin entry-point guidance rather than creating synchronisation tooling.

## Maintenance and non-goals

Change each rule in its one owning theme, keep the index stable and amend the decision register/change history only for material changes. Avoid extra loaders, manifests, registries, content sync, broad code review, and automatic production/publication permission.

See [ASSESSMENT.md](ASSESSMENT.md), [DECISIONS.md](DECISIONS.md) and [CHANGELOG.md](CHANGELOG.md).
