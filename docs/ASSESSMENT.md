# agent-operating-standards — Assessment

**Status:** Inventory complete; semantic classification and provider demonstration open.  
**Date:** 2026-10-17

## Repository inventory

| Repository | Markdown files |
| --- | ---: |
| signal-distilled-content | 48 |
| signal-distilled-website | 69 |
| self-service-agentic-framework | 54 |
| data-platform-framework | 445 |
| dbt-agentic-framework | 68 |
| universal-enterprise-observability | 29 |
| **Total** | **713** |

All recursive default-branch trees were returned without a truncated-tree flag. This counts paths; **it is not a claim that every document body has been read**.

## Representative source findings

- `signal-distilled-website/docs/governance/STANDING-GIT-AUTHORITY.md`: useful evidence for generic standing Git principles, but expressly scoped to its repository and constrained by implementation/release boundaries; do not copy wholesale.
- `signal-distilled-website/AGENTS.md`, `.github/copilot-instructions.md` and `.github/skills/quality-gate/SKILL.md`: task routing and project-specific quality gates; keep local.
- `signal-distilled-content/AGENTS.md` and `docs/editorial-lifecycle.md`: author/publishing workflow and private-disclosure boundaries; generic core only needs authorship/provenance/disclosure principles.
- `self-service-agentic-framework/.github/copilot-instructions.md`, `IMPLEMENTATION_CONTROL.md` and `.github/skills/governed-change/SKILL.md`: domain architecture, controls and specialised change classification; retain local.
- `data-platform-framework/core/AUTONOMY.md`, `core/GOVERNANCE.md`, `core/STAGE_GATES.md` and `configuration/templates/agent-provider-entrypoint.md`: client/engagement decisions and hub bootstrap, not personal user defaults.
- `dbt-agentic-framework/.agents/framework/KERNEL.md`, `EXTENSION_CONTRACT.md` and `skills/using-dbt-agentic-framework/SKILL.md`: deterministic dbt-specific skill composition; remain authoritative within dbt framework.
- `universal-enterprise-observability/.agents/PROJECT.md`, `.claude/CLAUDE.md`: project-specific dbt-framework consumer context and a legacy Claude pointer; avoid treating legacy entrypoints as verified native loading.

## Classification heuristic

**Include in generic core** only when a rule reflects an owner-wide preference applicable to unrelated repositories, independent of domain, deployment stack or application architecture.

**Leave in source project** when the rule refers to products, data domains, client governance, particular release controls, framework contracts, project tooling, tests, editorial lifecycle specifics or historical approvals.

**Optional shared guidance** only after a specific cross-project use case demonstrates reuse and does not duplicate a more appropriate canonical project/framework source.

## Remaining work

1. Review the remaining Markdown bodies *for active instruction-bearing passages*, sampling examples/history as needed without converting content into instructions.
2. Identify actual contradictions against the eight themes, with source paths and concrete recommended outcomes.
3. Verify native paths and loading behaviour for the owner's chosen Codex, Copilot and Claude Code surfaces.
4. Pilot one representative repository with practical provider tests. No source-repo migration is authorised.

## Evidence limitation

This is a bounded evidence-led assessment, not a code review. Discovery of matching wording, repeated skills or instructions is **not** evidence for sharing it.
