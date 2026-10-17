# agent-operating-standards — Assessment

**Status:** Six-repository Markdown path inventory complete; representative instruction review complete; full semantic classification pending. Codex and Copilot reference-based pilot successful; Claude deferred.  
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

Recursive default-branch trees were not truncated. This inventory counts files; **not all 713 document bodies have been read or classified**. Documentation, historical records, examples and editorial articles must not be assumed to be active agent instructions.

## Representative classification

| Source | Assessment | Disposition |
| --- | --- | --- |
| signal-distilled-website/docs/governance/STANDING-GIT-AUTHORITY.md | Routine Git delegation informed the user's generic preference, but explicit website release boundaries remain | Abstract generic behaviour; keep policy local |
| signal-distilled-website/AGENTS.md, .github/copilot-instructions.md, .github/skills/quality-gate/SKILL.md | Website routing and validation | Keep local |
| signal-distilled-content/AGENTS.md, docs/editorial-lifecycle.md | Editorial workflow and disclosure procedure | Keep local; only preserve general authorship/disclosure principles in user core |
| self-service-agentic-framework/IMPLEMENTATION_CONTROL.md, .github/skills/governed-change/SKILL.md | Architecture/semantic governance | Keep local |
| data-platform-framework/core/AUTONOMY.md, core/GOVERNANCE.md, core/STAGE_GATES.md | Client and engagement autonomy and evidence | Keep local |
| dbt-agentic-framework/.agents/framework/KERNEL.md, EXTENSION_CONTRACT.md, skills/using-dbt-agentic-framework/SKILL.md | Domain-specific deterministic routing | Keep local |
| universal-enterprise-observability/.agents/PROJECT.md | dbt consumer extension | Keep local |

**Include only user-generic preferences.** Repeated text, duplicated instructions and duplicated skills do not justify promotion. The eight user-generic themes are personal development standards, preferred agent behaviour, standing Git permissions, security defaults, reporting, prompt provision, content governance and process governance.

## Desktop integration evidence — owner-supplied session outputs

| Client | Evidence | Result |
| --- | --- | --- |
| Codex Desktop for Windows | User-level `%USERPROFILE%\.codex\AGENTS.md` pointer supplied to new session; agent explicitly opened canonical core; recognised project Git and read-only restrictions | Reference-based reading demonstrated |
| GitHub Copilot Desktop for Windows | User-level `%USERPROFILE%\.copilot\copilot-instructions.md` with `@C:\Repo\Home\agent-operating-standards\core\operating-principles.md` supplied as pointer; agent explicitly opened canonical core and project controls | Reference-based reading demonstrated |
| Claude Desktop Code | Owner lacks suitable current subscription; no local test | **Deferred, not failed; non-blocking** |

A subsequent owner-run Copilot Desktop read-only specialist-discovery test on `signal-distilled-website` reported that the runtime automatically listed available skills, then the agent explicitly inspected `.github/skills` and read only `quality-gate/SKILL.md` for a hypothetical documentation-only change. It excluded `content-integration` and `design-system` and respected the personal read-only restriction. This demonstrates **skill discoverability, task-based selection and selective inspection**, not automatic skill-content loading or actual skill invocation. No files were changed.

Neither successful test demonstrated that the complete canonical file was automatically injected. Both demonstrated that the initial context exposed the user-level adapter/pointer and the agent could read and follow it. These are **read-only recognition tests**, not demonstration of autonomous Git execution or specialist-skill selection. Future-session persistence was not independently tested.

## Remaining bounded assessment

1. Examine unreviewed Markdown for **active agent-directed rules** and distinguish them from content, reference examples and historical artefacts; produce a short finding only for actual cross-context issues.
2. Specialist-skill discovery on Copilot has been demonstrated for a documentation-only scenario; no broader runtime activation or Codex-specific skill test is claimed.
3. Determine whether any shared-core wording needs changes from evidence. Do not copy other frameworks' skills.
4. Incorporate verified findings into provider notes; defer Claude integration until owner opts in.

No source-repository editing, migration, publication or production operations are part of this assessment.
