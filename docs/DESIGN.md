# agent-operating-standards — Design

**Version:** 0.2.0  
**Status:** Proposed; integration unverified  
**Date:** 2026-10-17

## Objective

Consistent user-generic agent behaviour across Codex, GitHub Copilot and Claude Code, while keeping the project footprint small. Reusability is useful where it reduces maintenance, but deduplication is not the goal.

## Authority boundary

The common core belongs to the **user**, not to any one source repository. It covers eight themes: personal development standards, preferred agent behaviour, standing Git permissions, security defaults, reporting conventions, prompt provision conventions, content governance and process governance.

Individual projects own domain models, application architecture, project release/deployment permissions, technical framework compositions, client/tenant governance and specialist skills. Similarity, repeated language or a duplicated skill is **not** a reason to promote it.

Provider/system controls always apply. Explicit task restrictions and justified repository exceptions constrain generic defaults. Real provider precedence must be verified rather than asserted.

## Structure and operation

1. One private Git repository stores common rules and optional truly generic guidance.
2. Provider-native user-level configuration is preferred; small project entry-point adapters are an acceptable fallback where necessary.
3. Latest locally available shared rules are the default; specialist framework dependencies may remain pinned for compatibility.
4. Agents discover project-specific instructions and specialist skills based on task and repo context. Do not preload all content.
5. Agents autonomously carry out routine authorised work through feature branches and PRs, reporting concisely and validating proportionately.
6. No custom loader, server, registry, dedicated CI service or additional approval workflow without proven need.

## Assessment and migration rules

Inventory all Markdown in six source repositories, but classify **instruction-bearing content** rather than treating every Markdown document as a live instruction. Separate active authority from examples, templates and history. Preserve current project contracts; propose changes to overbearing practices explicitly rather than silently stripping their safeguards.

## Provider test

One representative project must demonstrate on each provider: common core applied, relevant local exception respected, an appropriate specialist skill found, and concise low-friction execution. Focused adoption checks follow elsewhere. An untested adapter is not working integration.

## Explicit non-goals

Code review, generic policy engine, wholesale copying of skills, replacing data-platform/dbt agent frameworks, or automatic production/publication permission.

See [DECISIONS.md](DECISIONS.md) for choices and [CHANGELOG.md](CHANGELOG.md) for document change history. Keep this document free of embedded registers.
