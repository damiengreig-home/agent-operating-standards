# agent-operating-standards — Instruction Classification Assessment

**Status:** Targeted classification complete for active entry points and representative operative instructions; exhaustive semantic review of 713 Markdown bodies is **not** claimed.  
**Date:** 2026-10-17

## Coverage and method

Six default-branch GitHub trees were inventoried (713 Markdown files, no truncated trees): signal-distilled-content (48), signal-distilled-website (69), self-service-agentic-framework (54), data-platform-framework (445), dbt-agentic-framework (68), and universal-enterprise-observability (29).

The next-level review examined the principal live agent entry points and a cross-section of implementation controls, provider instructions, generic-looking technical skills and framework routing/constraints. Editorial articles, large sets of examples, historical handovers and highly specialised skills have **not** been individually content-reviewed. This is instruction classification, not application code review.

### Classification rule

Promote a rule only if it reflects **the owner's preference independent of any particular project, client, architecture or domain**. Duplicated wording or skills across repositories is not an inclusion criterion. Treat source-repository controls as effective in their stated scopes unless separately changed by the owner.

## Findings organised by user-generic theme

| Theme | User-generic principle to retain | Project-specific content to exclude | Evidence examples |
| --- | --- | --- | --- |
| Personal development standards | Simplicity, maintainability, outcomes first, good engineering judgement, Australian English | Platform-selection, detailed architecture, SQL/dbt technical norms, domain contracts | `data-platform-framework/core/PRINCIPLES.md`; `self-service-agentic-framework/AGENTS.md` |
| Preferred agent behaviour | Principal Engineer with Architect advisory judgement, scoped autonomy, meaningful challenge | Domain-specific role inheritance, agent orchestration and provider adapters | `dbt-agentic-framework/.agents/framework/KERNEL.md`; `universal-enterprise-observability/AGENTS.md` |
| Standing Git permissions | Within authorised task: ordinary branch, commit, non-force push and PR work without repeated approvals | Website-specific protected-branch/release and client-specific approval gates | `signal-distilled-website/docs/governance/STANDING-GIT-AUTHORITY.md`; `docs/IMPLEMENTATION-CONTROL.md` |
| Security defaults | Least privilege, secrets hygiene, respect private/public boundary, escalate consequential actions | Tenant isolation contracts, access-control models, platform security architecture | `self-service-agentic-framework/.github/instructions/testing.instructions.md`; `dbt-agentic-framework/.agents/constraints/access-control.md` |
| Reporting conventions | Concise outcomes, performed checks, exceptions and owner decisions, no fictional evidence | Client evidence artefacts, mandatory schema/version reports, product release receipts | `signal-distilled-website/.github/copilot-instructions.md`; `data-platform-framework/core/EVIDENCE.md` |
| Prompt provision conventions | Context-aware, cost-efficient prompt with task/repo/session/model guidance when material | Framework-specific prompts and deterministic dbt outcome routing | `self-service-agentic-framework/.github/prompts/plan-delivery.prompt.md`; `data-platform-framework/skills/ai/prompt_engineering/SKILL.md` |
| Content governance | Preserve authorial meaning, avoid fabricated claims, distinguish review from release consent | Exact content-identity hashes, publication ledgers, article routes, editorial approval schemas | `signal-distilled-content/AGENTS.md`, `docs/editorial-lifecycle.md`; `signal-distilled-website/.github/skills/content-integration/SKILL.md` |
| Process governance | Risk-proportionate checks, reuse valid evidence, avoid repeated gates and paperwork | Project contract gates, client review requirements, dbt structural-change controls | `data-platform-framework/core/STAGE_GATES.md`; `dbt-agentic-framework/.agents/constraints/change-governance.md` |

## Specific conflicts / migration recommendations

1. **Git permissions and process checks:** Website standing Git authority explicitly grants routine task-authorised Git steps, whereas older lifecycle or framework instructions can require multiple approvals or gates. **Recommendation:** Use the generic authorisation principle in the common core; do *not* overwrite currently active project-specific gates or interpret project controls as superseded globally. Flag an actual task-level contradiction if encountered.
2. **Editorial approval wording:** Private content instructions distinguish editorial approval from disclosure/promotion. **Recommendation:** Generic core should demand authorial fidelity and explicit private-to-public consent, but not reproduce content descriptors, hash procedures or publication approval templates.
3. **Framework-specific 'general' rules:** Data-platform principles about proportional autonomy and simplicity resemble owner preferences, but are explicitly embedded in an engagement architecture. **Recommendation:** Keep the framework policy intact; independently express only the owner's analogous preferences in the shared core.
4. **Skill duplication and discoverability:** dbt and observability use purpose-built dispatch/extension rules; website Copilot's quality-gate skill was correctly selected for a hypothetical docs-only task without loading other skills. **Recommendation:** No source skills promoted or copied; `skills/` remains empty until a demonstrated *user-generic* capability exists.
5. **Instruction mechanisms:** Project adapters differ among providers and some historical pointers are explicitly deprecated. **Recommendation:** Keep user-level adapters thin; do not equate a Markdown reference with automatic full-text injection.

These are **boundary findings and areas requiring vigilance**, not verified claims that current documents directly contradict one another.

## Owner-supplied desktop pilot evidence

- **Codex Desktop (Windows):** User-level `%USERPROFILE%\.codex\AGENTS.md` adapter was present in session context; agent explicitly opened `C:\Repo\Home\agent-operating-standards\core\operating-principles.md`. User-generic and website-local controls were distinguished. Read-only restriction respected.
- **GitHub Copilot Desktop (Windows):** User-level `%USERPROFILE%\.copilot\copilot-instructions.md` reference appeared in initial context; agent explicitly opened canonical core and website controls. Read-only restriction respected.
- **Copilot specialist discovery:** Skills were runtime-listed; Copilot chose website `quality-gate` for a documentation-only hypothetical, opened its `SKILL.md`, and excluded `content-integration` and `design-system`. This demonstrates discoverability and contextual selection, **not automatic skill-content loading or execution**.
- **Claude Desktop Code:** Deferred by owner because product access is unsuitable; not failed; non-blocking.

These are read-only task tests; no autonomous execution, enduring multi-session loading or all-project adoption is inferred.

## Modular eleven-theme regression — owner-supplied evidence

Both active desktop providers passed the **new-session read-only eleven-theme reference traversal** after the modular refactor:

| Application | User-level reference | Explicit file reads | Unavailable | Outcome |
| --- | --- | --- | --- | --- |
| Codex Desktop (Windows) | Personal pointer supplied in context | `core/operating-principles.md` and all eleven referenced themes | None | PASS — explicit traversal |
| GitHub Copilot Desktop (Windows) | `@C:\Repo\Home\agent-operating-standards\core\operating-principles.md` supplied in context | `core/operating-principles.md` and all eleven referenced themes | None | PASS — explicit traversal |

**Evidence boundary:** The initial contexts exposed a reference/direction, *not* the full thematic contents. Agents explicitly opened the index and all eleven files. They reported the distinction accurately, upheld the read-only scope, and recognised that repository restrictions and provider/security controls still applied. This validates reference-based traversal in these two sessions only; it does not prove automatic full-text injection, cross-repository persistence, behavioural compliance during implementation, or Claude compatibility.

## Conclusion and next step

**The owner has adopted eleven separately maintained user-generic themes.** This source review does not justify importing project-specific controls or skills into those themes. Existing specialist skills and project policies should stay where they are.

Recommended next milestone: verify the same user-level reference works in **one other existing repository** without a repository-specific adapter. If successful, prefer no repository migration unless a concrete gap emerges. If an exhaustive content-by-content Markdown semantic audit is desired, scope that separately; the present targeted review must not be represented as that exhaustive audit.

No changes to any of the six source repositories were authorised or made.

## Cross-repository Codex verification

In an owner-run read-only Codex Desktop session within `self-service-agentic-framework`, the user-level reference was present and the agent explicitly read the entry point plus all eleven themes. It also read relevant local project controls and found no operative conflict. No changes or Git operations were performed in the source repository.

This confirms reference-based applicability in a second repository for Codex only; it does not establish automatic injection or Copilot cross-repository behaviour. A separate local documentation discrepancy was reported: `IMPLEMENTATION_CONTROL.md` identifies version `0.2.0` in its header but `0.1.0` in section 25. No source-repository correction is included here.

## Consolidation behavioural validation — owner-supplied desktop results

After the owner approved the substantive eleven-theme draft, Codex Desktop and GitHub Copilot Desktop separately performed **read-only** scenario assessments on the local consolidation checkout. Each explicitly read the canonical index and all eleven themes; neither reported automatic full-text loading. Codex inspected `.git/HEAD` as a file and identified the consolidation branch; Copilot did not run Git commands and appropriately did not claim independent branch verification.

Both clients correctly interpreted: routine in-scope feature-branch activity (subject to actual host controls), action-specific authority for protected merges/deployments/private publication, constructive challenge of unnecessary architecture, concise cost-aware prompt provision, and stricter project/provider precedence. No action was performed. Copilot noted its runtime imposes stricter commit/push restrictions than generic defaults; these prevail in that session.

Three clarity improvements arose: (1) protected-action checks must not repeat approval already explicitly supplied; (2) security's private-content wording must distinguish authorised disclosure from unauthorised disclosure; (3) reading all eleven themes should happen once per session when needed, reusing reliably read unchanged content for subsequent tasks. These edits were applied to `core/process-governance.md`, `core/security.md` and `core/operating-principles.md` on PR #2. **Follow-up recognition of the revised wording remains pending; initial scenario checks apply to the earlier draft.**

## Final clarification recheck — owner-supplied Codex evidence

After synchronising the local checkout, the owner reported that Codex explicitly inspected `core/operating-principles.md`, `core/security.md` and `core/process-governance.md`. All three targeted checks **PASS**: no duplicate approval when sufficient action-specific authorisation exists; permitted, scope-specific sharing distinguished from unauthorised disclosure; and reuse of current unchanged thematic content within a session. No material ambiguity remained. No files or Git state were changed by the test. This is a read-only wording/interpretation result, not proof of autonomous behavioural enforcement.

## 2026-11-14 addendum: eight consuming entry-point reporting audit

**Method and evidence boundary:** Read the default-branch root `AGENTS.md` of each repository named below, against AOS-GOV-007's proposed `core/reporting.md`. This is a focused *textual entry-point* assessment, not an exhaustive skills/prompt inventory or a runtime compliance test. No consuming repository was modified.

| Consuming repository | Observation requiring follow-up |
| --- | --- |
| `signal-distilled-content` | Reporting link points to legacy `#required-completion-and-handover-report` and limits applicability to 'substantive tasks and stage handovers'. |
| `signal-distilled-website` | Same legacy anchor and substantive-only wording. |
| `self-service-agentic-framework` | Same legacy anchor and substantive-only wording; retain framework-specific authority. |
| `media-knowledge-extraction` | Six-part reporting is described after a 'substantive child package'; recommends a fresh child per package without explicitly considering reuse. Master and child roles otherwise exist. |
| `project-ideation` | Same legacy anchor and substantive-only wording; some contributor clauses incorrectly reference website controls. Its internal machine roles write `result.json` and respond with one line; distinguish those interfaces from the owner's six-part session report. |
| `data-platform-framework` | Same legacy anchor and substantive-only wording; preserve hub maintenance versus client bootstrap distinction. |
| `dbt-agentic-framework` | Same legacy anchor and substantive-only wording; preserve its separate consuming-project kernel and Changie workflow. |
| `universal-enterprise-observability` | Same legacy anchor and substantive-only wording; preserve pinned dbt framework and local bootstrap. |

**AOS mitigation:** Add a navigation-only compatibility anchor for the legacy link, expose the every-prompt six-part requirement at the AOS entry point, require an explicit *reuse/new child/no further session* disposition, and clarify the optional handoff skill's scope. **This does not silently import AOS into a consumer**. The eight local `AGENTS.md` wordings remain unchanged and may still mislead an agent, so minimal per-repository corrections and representative behavioural tests are separately needed. Such corrections need their own authorised repository scope, PR review and merge; do not automatically propagate or override local authority.
