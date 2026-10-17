# agent-operating-standards — Design

**Version:** 0.3.1  
**Status:** Proposed; Codex and Copilot reference-based integration tested, Claude deferred  
**Date:** 2026-10-17

## Objective

Apply the owner's generic operating expectations consistently across desktop AI coding agents, with minimal infrastructure or administration. Consistent behaviour is more important than deduplication.

## Scope and boundaries

The **user-owned** core contains eight general themes: personal development standards, agent behaviour, standing Git permissions, security defaults, reporting, prompting, content governance, process governance.

Projects retain their own product rules, release controls, architectural conventions, client/tenant policies and specialist skills. Duplicate skills or text do **not** imply inclusion. Provider/system safety restrictions, explicit narrower task instructions and justified local controls remain effective.

## Distribution

- Canonical Git checkout: `C:\Repo\Home\agent-operating-standards`.
- Canonical source: `core/operating-principles.md`.
- Codex Desktop: user-level `%USERPROFILE%\.codex\AGENTS.md` pointer; **agent explicitly read** canonical file during owner test.
- GitHub Copilot Desktop: user-level `%USERPROFILE%\.copilot\copilot-instructions.md` pointer/import; **agent explicitly read** canonical file during owner test.
- Claude Desktop Code: reserved provider guidance; **deferred** due to subscription availability.

Observed Codex and Copilot behaviour demonstrates pointer delivery and subsequent reading, **not** automatic full-content injection. Do not overstate persistence, skill loading or autonomous execution based on read-only tests.

## Operating model

1. Maintain a concise shared core, with optional general skills only after a justified need.
2. Load relevant repository-specific context and existing specialist skills selectively.
3. Act independently within authorised outcomes; apply least privilege and respect release, disclosure and destructive-action limits.
4. Choose minimum sufficient validation and concise, evidence-aware reporting.
5. Use native provider capabilities; avoid custom loaders, synchronisers, registries or duplicated framework authority unless empirically necessary.

## Acceptance for initial phase

Codex and Copilot reference-based reading and correct local override interpretation are demonstrated. Copilot's read-only specialist-skill discovery check demonstrated contextual selection and selective reading, **not** automatic skill activation. Remaining instruction classification is open. Claude is explicitly non-blocking and may be tested later. Future rollout must use actual provider evidence, not merely Markdown links.

## Non-goals

Application code review; wholesale domain framework migration; custom policy engine; automatic publication, protected merges or deployment permissions.

See [DECISIONS.md](DECISIONS.md) for owner choices and [CHANGELOG.md](CHANGELOG.md) for history.
