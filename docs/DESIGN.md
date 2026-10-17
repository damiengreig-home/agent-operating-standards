# agent-operating-standards — Design

**Version:** 0.4.0  
**Status:** Proposed shared core; tested reference-based Codex and Copilot behaviour; Claude deferred  
**Date:** 2026-10-17

## Objective

Consistently apply the owner's generic working preferences through desktop AI coding agents with minimal administration. Deduplication is not a goal.

## User-generic authority

The shared core at [../core/operating-principles.md](../core/operating-principles.md) covers eight themes: personal development standards, preferred agent behaviour, standing Git permissions, security defaults, reporting conventions, prompt provision conventions, content governance and process governance.

**Inclusion test:** The principle must describe the owner's broad expectations and be valid in unrelated projects without assuming a particular architecture, company, framework or publishing workflow. Similarity or repetition across projects is irrelevant.

Local repositories retain domain contracts, project rules, publishing and production controls, client governance, framework skills and role/outcome composition. A generic preference cannot override provider constraints or authorise excluded high-risk operations. Explicitly narrower task restrictions and justified local requirements apply.

## Mechanism

- Canonical Git checkout: `C:\Repo\Home\agent-operating-standards`.
- User-level Codex adapter: `%USERPROFILE%\.codex\AGENTS.md`.
- User-level GitHub Copilot Desktop adapter: `%USERPROFILE%\.copilot\copilot-instructions.md`.
- Both tested clients received pointers and then explicitly read the canonical core. Neither demonstrated automatic full-text injection.
- Claude Desktop Code remains an optional deferred integration.
- Agents selectively read existing local guidance and use the owning framework's skill routing. No skill is copied into the common repo merely for convenience.

## Pilot and adoption

Codex and Copilot read-only pilot sessions correctly identified the shared Git/security/validation defaults, respected website-specific restrictions and did not perform unauthorised operations. Copilot also discovered and selected an applicable `quality-gate` skill without opening unrelated skills. Skill execution and persistent behaviour have not been proven.

User-level integration might already cover other local projects. Confirm this through a short read-only test when materially necessary; do not require six boilerplate adapters or repeated migration.

## Explicit non-goals

Application code review, transplanting dbt or data-platform frameworks, project-specific standards in the generic core, automated synchronisation, provider-independent loader, policy registry, blanket Git/production permission.

See [ASSESSMENT.md](ASSESSMENT.md) for evidence; [DECISIONS.md](DECISIONS.md) for owner decisions; [CHANGELOG.md](CHANGELOG.md) for history.
