# agent-operating-standards — Roadmap

**Status:** Shared handoff and reporting merged; consuming-repository pilot accepted after independent post-PR-#5 verification. Preferred docs-owned governance-record layout adopted as a separately reviewed documentation change.

| Stage | Status | Outcome / acceptance |
| --- | --- | --- |
| Source Markdown inventory | Completed (paths) | 713 Markdown paths inventoried across six repositories; not an exhaustive body-by-body review |
| Targeted classification | Completed | Separate personal operating preferences from project-specific contracts and skills |
| Foundation design and integration | Merged to `main` via PR #1 | Eleven themes and stable entry point; Codex/Copilot reference traversal demonstrated |
| Personal Standards Consolidation | Merged via PR #2 | Substantive and actionable guidance in all eleven themes; source-boundary review and minimal duplication |
| Enriched-content validation | Complete for read-only scenarios and final wording recheck | Codex and Copilot scenario checks passed; three wording clarifications subsequently verified in Codex |
| Wider adoption | Conditional | Focused 2026-11-14 audit of eight consuming `AGENTS.md` entry points found stale reporting anchors and substantive-only wording; AOS adds compatibility and clarity, but downstream source corrections and behavioural checks require independently authorised repository scope |
| Claude Desktop integration | Deferred | No current product access requirement |
| Maintenance | Ongoing | One canonical definition per rule and concise evidence-led updates; daily/manual GitHub-native selected-skill checks without a third-party watcher |
| Selective instruction loading | Initial retrieval and observable reuse PASS; accepted with limitations | Both providers showed all six mandatory reads and observable reuse on 2026-11-18; native mechanism accepted with limitations, technical enforcement unverified. See [follow-up](DESIGN.md#aos-ops-014-provider-assurance-reconciliation). |
| Universal handoff, reporting and co-location | Merged via PR #8 | Root entry documents plus docs planning/decisions/history, context-rich HANDOFF, distinct owner reporting and selective bootstrap |
| Cross-provider handoff pilot | Accepted and complete | dbt-agentic-framework PRs #3–#5 merged; Codex/Copilot read-only resumption and terminal reasoning observed; owner-supplied final fresh-session check on merged PR #5 PASS. Automatic native skill discovery remains unverified and is not a required acceptance gate |

## Work-package allocations

This roadmap is the existing authoritative allocation surface for this repository; recording an ID is **not** authority to implement or merge. New package identifiers follow [the shared convention](../core/process-governance.md#work-package-naming-and-allocation). A row expressly marked **proposed** is an unallocated candidate, not implementation or merge authority. Use the live linked PR for mutable review/merge status rather than permanently embedding that state here.

| Identifier | Workstream | Intended outcome |
| --- | --- | --- |
| `AOS-GOV-001` | GOV, governance | Standardise repository-scoped work-package identification and reporting across shared operating guidance |
| `AOS-OPS-002` | OPS, operator workflows | Define reusable authority-first operator execution, provenance-aware evidence handback and safe PR consolidation without replacing consuming-repository contracts |
| `AOS-OPS-003` | OPS, operator workflows | Establish reliable Windows PowerShell 5.1 multiline Python execution with source fidelity, exclusive temporary-file creation, failure propagation and proportionate validation |
| `AOS-OPS-004` | OPS, operator workflows | Require AWS CLI authentication and identity preflight, approved session recovery, PowerShell 5.1 failure propagation and trustworthy resource evidence without extending production authority |
| `AOS-OPS-005` | OPS, operator workflows | Retain non-secret verified AWS authentication methods, check credential precedence and effective identity, recover via the correct provider and ensure fail-closed dependent PowerShell 5.1 procedures |
| `AOS-OPS-006` | OPS, operator workflows | Clarify external-system evidence progression, event/report chronology, causal confidence and permission boundaries for live diagnostics versus external submissions |
| `AOS-GOV-007` | GOV, governance | Separate universal six-part prompt completion from owner-requested session transfers and repository checkpoints, require explicit reuse/new-child/no-further-session advice, prohibit child chaining, and preserve legacy consumer reporting link navigation |
| `AOS-OPS-008` | OPS, operator workflows | Introduce a mandatory pre-delivery gate for downloaded PowerShell scripts: trust and SHA-256, confirmed 5.1/7 host, process-scoped invocation, policy limits, audit/apply separation, immediate exit-code handling and cross-repository entry-point visibility |
| `AOS-GOV-009` | GOV, governance | Make owner-approved **post-success, merge-stable** work-package outcomes consistent across source-controlled HANDOFF and ROADMAP, without preclaiming unverified approval, PR merge, deployment or activation; keep temporary PR status in PR metadata and owner completion reporting |
| `AOS-GOV-010` | GOV, governance | Codify project-neutral roadmap structure, chronology, work-package descriptions, status/estimate discipline and completion-date provenance while preserving project-owned conventions and merge-stable outcomes |
| `AOS-GOV-011` | GOV, governance | Repair downloaded PowerShell guidance and adopt owner-approved selective initial AOS reading, with provider verification explicitly distinguished from static validation |
| `AOS-GOV-012` | GOV, governance | Reconcile stale AOS current-state documentation and substantive handoff-template drift against verified repository evidence, preserving historical claims and merge-stable outcomes |
| `AOS-GOV-013` | GOV, governance | Independently assess actual Codex/Copilot selective instruction loading and authority behaviour in seven read-only scenarios, distinguishing observed client behaviour from prompted compliance and executable enforcement |
| `AOS-OPS-014` | OPS, operator workflows | Harden executable PowerShell guidance, add minimal deterministic regression validation and reconcile independent-review and provider-assessment records |
| `AOS-GOV-015` | GOV, governance | Establish governed external engineering skill selection, compatibility and evidence boundaries; assess Superpowers without introducing a runtime dependency |
| `AOS-OPS-016` | OPS, operator workflows | Establish proportionate, scope-first material implementation reviews covering affected contracts, legacy regressions, cross-boundary failures, revision-accurate evidence and truthful independence |
| `AOS-OPS-017` | OPS, operator workflows | Close material review impact across callers, runnable examples, fixtures, correction deltas, trust-boundary outputs and affected regression selection without added review ceremony |
| `AOS-GOV-018` | GOV, governance | Add a succinct plain-English owner summary covering action, rationale, significant choices, actual testing/verification, practical effect and what happens next, before the six evidence-based completion items |
| `AOS-OPS-019` | OPS, operator workflows | Migrate current Windows PowerShell examples, downloaded-script guidance and regression validation to PowerShell 7.7 while preserving operator controls and historical evidence |
| `AOS-OPS-020` | OPS, operator workflows | Clarify PR draft-to-ready authority, demonstrate optional contract-to-caller review coverage and truthful overlapping validation evidence without expanding mandatory assurance or downstream scope |
| `AOS-OPS-021` | OPS, operator workflows | Mandate provider-aware frontmatter for project-owned skills and automatically matched Copilot instructions, with source validation and no general Markdown mandate |
| `AOS-GOV-022` | GOV, governance | Align product-aware sessions, document/skill ownership and version-aware model guidance without expanding delegation or downstream authority |
| `AOS-GOV-023` | GOV, governance | Separate AOS-owned skills into `skills/custom/`, govern selected `softaworks/agent-toolkit` imports under `skills/softaworks/agent-toolkit/`, and propose upstream-triggered, owner-reviewed snapshot PRs without automatic merge or provider activation |
| `AOS-GOV-024` | GOV, governance | Simplify AOS softaworks snapshot proposals to daily/manual GitHub Actions checks, remove retired Cloudflare watcher source and tests, preserve selection/PR review authority, and gate Cloudflare resource retirement on actual GitHub-native acceptance |
| `AOS-GOV-025` | GOV, governance | Isolate strict AOS-owned authoring validation from verbatim imported softaworks snapshot integrity/YAML checks, with fail-closed provenance/selection/hash tests and owner PR review |
| `AOS-GOV-026` | GOV, governance | Align AOS-authored Markdown delimiter/allowed-tools checks with valid formats and provide remote-repository-only dependency checks for selected vendored skills, without automatic selection expansion or approval |
| `AOS-GOV-027` | GOV, governance | Preserve byte-for-byte imported softaworks snapshots across Windows/Linux Git checkouts using a narrowly scoped Git attribute, prove checkout fidelity with synthetic Windows-style Git tests, and revalidate PR #36 without weakening SHA-256 assurance |
| `AOS-GOV-028` | GOV, governance | Establish separate persistence/explicit-request transfer contracts and configure Matt Pocock local Markdown tickets while preserving AOS authoritative records and later acceptance boundaries |
| `AOS-OPS-029` | OPS, operator workflows | Implement no-extra-request agent-maintained root checkpoint guidance, scope and disclosure safeguards, focused source validation and representative in-task write-back distinct from provider-native acceptance |
| `AOS-GOV-030` | GOV, governance | Implement explicit-owner-request session-transfer skill, independent versioned handover/handback templates and focused source/negative-case fixtures, with no checkpoint or provider side effects |
| `AOS-GOV-031` | GOV, governance | Extract five task-triggered guidance procedures, with canonical theme pointers, preserved authority and published anchors, rule mapping and focused regression protection |
| `AOS-QA-032` | QA, integrated assurance | Assess continuity and selective-instruction conformance across 028–031 with evidence-level separation, focused positive/negative regression fixtures and an owner-reviewable evidence record, without claiming native provider acceptance |
| `AOS-GOV-033` | GOV, governance | Originally conditional imported `session-handoff` retirement; owner-merged PR #48 removed it from the 21-skill managed snapshot. Independent native-client acceptance, live Environment selection and post-removal no-change sync remain unverified |
| `AOS-QA-034` | QA, integrated assurance | Strengthen canonical AOS work-package allocation structural validation and add fail-closed exact-event PR base/head native Git whitespace checks, with positive/negative fixtures and no provider-behaviour claims |
| `AOS-QA-035` | QA, integrated assurance | Ensure eligible AOS test modules cannot silently escape Windows/Linux CI selection; validate bounded local Markdown fragments and canonical root/docs entry links using negative fixtures, without duplicating test runners or provider assurance |
| `AOS-GOV-036` | GOV, governance | Reconcile current 21-skill softaworks operational guidance and continuity with owner-merged snapshot retirement, retaining historical 22-skill evidence and adding a discriminating existing-CI regression against reintroduction |
| `AOS-QA-037` | QA, integrated assurance | Reconcile post-retirement source, historical 21-skill Environment/sync execution and the outstanding live operational/native-client proof gates, with qualified acceptance and no extra provider authority |
| `AOS-GOV-038` | GOV, governance | Establish feature-branch-only execution, reject worktree-based skill paths and session prompts, preserve local changes and verify source consistency. |
| `AOS-GOV-039` | GOV, governance | Simplify owner execution and evidence reuse through verified input discovery, proportionate validation, scoped authority, safe stops and redacted actionable diagnostics. |
| `AOS-GOV-040` | GOV, governance | Require necessary, material and transparent owner questions across chat and operator procedures; extend deterministic owner-execution assurance without weakening authority. |

**Diagnostic skill consideration (AOS-OPS-006):** Defer a shared external-system diagnostic skill pending demonstrated reuse across unrelated systems and evidence that an optional procedure adds value beyond the core. The SEO-specific `seo-crawl-assurance` remains a domain-owned candidate, not an AOS skill. Any future work requires separate allocation and authority.

## Sequence

1. Enrich the eleven theme files with instructions specifying context, desired behaviour, and meaningful escalation limits.
2. Assess consistency, links and overlap without transplanting project policies or specialist skills.
3. Owner approved initial content; Codex and Copilot completed scenario checks and surfaced narrow wording issues.
4. PR #2 was merged after owner review; PR #7 later added Windows guidance. Preserve `core/operating-principles.md` as the tested entry point.
5. [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8) merged. The separately scoped dbt-agentic-framework pilot merged [PRs #3–#5](https://github.com/damiengreig-home/dbt-agentic-framework/pulls?q=is%3Apr+is%3Amerged), exposing and correcting a terminal-checkpoint self-reference defect. Final read-only resumption check against merged PR #5 completed with PASS, without creating an additional administrative handoff PR.

Initial handoff discovery by repository link, safe reconciliation, selective reading and terminal-state reasoning have been observed across Codex and Copilot; automatic skill discovery and same-context provider transfer are not demonstrated. The final independent post-PR-#5 check was reported PASS on 2026-11-03. Publication, protected merges and source-repository modifications require their own authority.

## OPS-001 consumption sequence

`AOS-OPS-002` defines documentation guidance in AOS only. After owner review and merge, independently authorise and implement `SDC-OPS-001` in `signal-distilled-content`, then `SDW-OPS-001` in `signal-distilled-website`, followed by read-only integrated OPS-001 acceptance. A later, separate website work package may optimise six-stage GitHub Actions validation duration. Each repository retains its own work-package allocation, permissions, owner decisions, immutable evidence and release controls.

## External framework controls audit follow-up (2026-11-17)

**Workstream:** Existing `GOV` (governance), not a new workstream. **Basis:** The owner's read-only 18-repository *External Agent Framework Controls and Operating Standards Audit* (17 November 2026). The audit itself did not modify AOS and identified no substantiated P0 deficiency. The owner authorised two discrete P1 follow-ups; the remaining recommendations do not grant implementation authority.

- **`AOS-GOV-012 | Reconcile AOS Documentation Currency and Consistency` (REC-01):** Bounded feature-branch update to reconcile current-status summaries in `HANDOFF.md` and `docs/DESIGN.md`, assess the v2.1/v2.3 handoff-template difference, and repair only related links/metadata. Preserve historical acceptance and the merge-stable handoff/roadmap rules. Exit: evidence-backed, consistent current context, focused validation, narrow owner-reviewed PR. Relative cost/effort: low/small. Primary risk: inadvertently rewriting valid historical claims.
- **`AOS-GOV-013 | Validate Codex and Copilot Instruction Loading and Authority` (REC-02):** Separately authorised, read-only acceptance against current Codex and Copilot clients using seven focused scenarios: mandatory six-theme reading; development trigger; prompting/transfer trigger; denial of unsolicited transfer and child chaining; owner merge/deploy boundaries; distrust of retrieved instructions; reuse of unchanged loaded content. Record direct observations, simulated/prompted outcomes, blocked cases and evidence limits. Exit: reproducible results matrix for both clients with explicit limitations. Relative cost/effort: low/small–medium. Primary risk: mistaking instruction compliance for provider-native loading or technical permission enforcement. No repository edits or PR are authorised for this validation.

**Outcome (17 November 2026):** REC-01 completed through AOS-GOV-012, [PR #24](https://github.com/damiengreig-home/agent-operating-standards/pull/24) merged at `cc914c03e2a45127f2c010f8b20ca2d3b0ad8d4f`. REC-02 assessment completed through AOS-GOV-013; full independent provider acceptance was **NOT VERIFIED at that date**. The owner-supplied desktop evidence and reconciled assessment record support the bounded results in [Design](DESIGN.md#aos-gov-013-provider-conformance-assessment). No provider changes or rerun are implied. REC-03–REC-06 remain conditional/deferred and REC-07 is rejected for AOS under decision 45.

## Executable guidance hardening (2026-11-18)

### AOS-OPS-014 | Harden Executable Guidance and Establish Regression Protection

| Attribute | Detail |
| --- | --- |
| Objective | Correct the independent PR #23 review findings reconciled against merged PR #24, without redesigning the operating standards |
| Deliverables | Ownership-safe temporary Python execution and synthetic fixture; target-host policy preflight; deterministic validator and one non-deploying workflow; narrow trigger/template/terminology corrections and conformance administrative reconciliation |
| Dependencies | AOS-GOV-011/012 source baseline, AOS-GOV-013 completed assessment, owner-authorised scope, Windows PowerShell 5.1 and PowerShell 7 for full validation |
| Unlocks | Repeatable focused regression protection; safer reusable executable guidance; accurate initial resumption |
| Priority / relative cost / implementation effort | P1 / Low / Small–Medium |
| Primary risk | Incorrectly deleting a pre-existing file, inspecting the wrong host policy, or treating syntax / synthetic checks as real operational or provider acceptance |
| Exit criteria | Source corrections and focused review; deterministic positive/negative, target-host parsing and synthetic ownership checks; reconcile durable records; owner-controlled integration remains separate |
| Implementation and evidence | Implemented and validated on 2026-11-18 (AWST); [Windows regression run](https://github.com/damiengreig-home/agent-operating-standards/actions/runs/44238685207) PASS against `4c25e7b02f268d1ae0845011135871591192de82`: 27 Markdown files; PowerShell 5.1 five parser inputs, PowerShell 7 two; malformed-input rejection on both; source fidelity, exclusive-create collision byte preservation, owned cleanup, native exit 7 and dependent-step suppression. Owner approval and integration are not asserted; verify them independently. |

**Validation boundary:** Initial CI detected a Windows PowerShell 5.1 JSON batch-shape defect; the corrected object-envelope transport and mixed positive/negative syntax fixture passed the full run above. Parsing does not establish live AWS, downloaded-script or provider-runtime safety. Full provider acceptance is not established; historical Copilot S4-1 deviation and later reporting improvement remain distinct.

**Scope:** I-01–I-04 and M-02–M-04; M-01 withdrawn; owner-directed documentation-only reconciliation of subsequent provider evidence in this package. No downstream changes, provider settings, live AWS, agent execution by this session, protected integration, new skill or new runtime. Deferred audit findings remain unchanged.

**Provider assurance follow-up (18 November 2026):** Both providers visibly retrieved the canonical entry and all six mandatory themes initially, then applied Git authority guidance without visible additional reads; both supplied six-part reporting on two prompts. Initial retrieval and observable reuse PASS. Native pointer configuration verified; native mechanism accepted with limitations because global versus repository-local discovery was not isolated. Historical Copilot S4-1 FAIL (including recurrence), specialist retrieval gaps, native handoff-skill discovery and automatic write-back remain documented. Technical enforcement NOT VERIFIED and accepted as a residual limitation under decision 47; no runtime denial tests or further full behavioural cycle required. See [dated evidence reconciliation](DESIGN.md#aos-ops-014-provider-assurance-reconciliation). No additional work package allocated.

## External engineering skill integration (2026-11-18)

### AOS-GOV-015 | Governed External Skill Integration and Compatibility

| Attribute | Detail |
| --- | --- |
| Objective | Integrate proportionate external engineering capabilities while preserving AOS as provider-neutral governance and project-owned restrictions |
| Deliverables | Canonical selection rule and portable practices; pinned compatibility/activation matrix for 15 Superpowers skills; offline local-source resolution and guarded provider guidance and six conformance scenarios; durable record reconciliation |
| Dependencies | AOS-OPS-014 merged baseline, owner-directed scoped AOS feature branch, existing regression validator |
| Unlocks | Optional contextually relevant external engineering skills and a separately authorised downstream pilot |
| Priority / relative cost / effort | P1 / Low / Small–Medium |
| Primary risk | Native bootstrap, transitive workflows or delegation silently bypass AOS authority and proportionality |
| Exit criteria | Focused source compatibility and consistency review, existing repository regression validation, owner-controlled integration; native conformance reported separately according to actual evidence |
| Implementation and evidence | Source policy and compatibility guidance implemented 2026-11-18; 15 skill instructions inspected at pinned v7.0.2 revision; V01–V06 defined, including offline fallback and missing-local-revision behaviour. The owner-provided local location has not been accessed or verified in this environment. [Compatibility and evidence boundaries](../guidance/external-skills.md). Native invocation, bootstrap precedence and independent reviewer capability NOT VERIFIED for Codex/Copilot. Repository validation evidence belongs to actual checks on the implementation revision; no provider execution or owner acceptance inferred. |

**Scope:** AOS documentation only, no library copy/fork, new mandatory theme, runtime, validator/workflow changes, installation, provider configuration, unauthorised delegation, downstream rollout, protected merge or production action. AOS-OPS-014 provider assurance and audit dispositions remain unchanged. Any downstream pilot or material upgrade/configuration decision requires its own authority.

## Review completeness and adversarial assurance (2026-11-19)

### AOS-OPS-016 | Improve Cross-Boundary Review Completeness and Adversarial Assurance

| Attribute | Detail |
| --- | --- |
| Objective | Strengthen the first complete review of consequential changes rather than repeating narrow review/fix cycles |
| Deliverables | Scope-first review of whole base-to-head change; relevant trust-boundary and negative-case assessment; affected existing and legacy-test discovery; revision-accurate findings and evidence; stopping and independence distinctions in [development guidance](../core/development.md#scope-first-implementation-review) |
| Dependencies | AOS-GOV-015 approved compatibility guidance; existing AOS engineering, testing, reporting, Git and validation rules |
| Unlocks | More complete and proportionate material implementation reviews without a separate framework, skill, reviewer gate or evidence registry |
| Relative cost / effort | Low / Small |
| Primary risk | Guidance becomes an exhaustive review ceremony for harmless changes, or scoped tests are misrepresented as current-head or independent assurance |
| Exit criteria | User-generic adversarial scenarios assessed; existing AOS source/Markdown and applicable regression checks; full diff self-reviewed; actual revision and unverified limitations reported; owner-controlled integration remains distinct |

**Scope:** AOS documentation only. Existing six mandatory/five task-triggered themes and AOS-GOV-015 pinned, optional Superpowers compatibility remain unchanged. Neither native provider skill execution, independent review nor downstream implementation acceptance is claimed by source guidance.

## Review impact closure and validation coverage (2026-11-19)

### AOS-OPS-017 | Strengthen Review Impact Closure and Validation Coverage

| Attribute | Detail |
| --- | --- |
| Objective | Make affected-surface discovery and validation selection demonstrably complete for material contract changes, while retaining the existing scope-first review method |
| Deliverables | Refine [development guidance](../core/development.md#scope-first-implementation-review) to discover callers, scripts, examples, fixtures and tests beyond changed files; compare the whole base-to-head boundary and the latest correction delta; trace ordinary and metadata disclosures on successful and failed paths; re-scope after late findings; preserve evidence and stopping distinctions |
| Dependencies | AOS-OPS-016 merged guidance, existing AOS validation and owner-authorised AOS-only implementation |
| Unlocks | More reliable contract-impact closure and proportionate regression selection without a new review ledger, test matrix, approval stage or reviewer dependency |
| Relative cost / effort | Low / Small |
| Primary risk | Repeating existing guidance without improving caller discovery, or adding unbounded testing and falsely treating green selected tests as complete or independent assurance |
| Exit criteria | Six generic review scenarios reasoned against the source guidance; exact-head AOS validation and material diff inspection; truthful source/test provenance and limitations; owner-controlled PR integration remains separate |

**Scope:** Repository-generic instruction refinement only; no SSDF edits, provider or client configuration, plugin installation, unauthorised delegation, production action, mandatory full-suite expansion or protected merge. AOS-OPS-016 and AOS-GOV-015 governance and authority remain unchanged.

## Plain-English completion reporting (2026-11-20)

### AOS-GOV-018 | Explain Completed Work in Plain English

| Attribute | Detail |
| --- | --- |
| Objective | Improve the owner's understanding of outcomes and reasons without weakening existing technical evidence or decision authority |
| Deliverables | A short plain-English lead in [reporting](../core/reporting.md#in-plain-english-what-changed-and-why), with action, rationale, meaningful decision, actual validation and unverified areas, practical impact and next action; visibility from canonical entry points; unchanged six-part technical requirements and transfer boundaries |
| Dependencies | Existing mandatory reporting guidance, owner-requested reporting enhancement, current AOS source baseline |
| Unlocks | Better owner awareness of the substance and consequence of each task without requiring technical log interpretation |
| Relative cost / effort | Low / Small |
| Primary risk | Prose that invents decisions or validation, calls proposals implementations, confuses checked source with runtime assurance, or duplicates the technical report |
| Exit criteria | Focused source and Markdown validation, concise implemented and read-only example review, unchanged six-part headings and links; owner review and protected integration remain separate |

**Scope:** AOS owner-facing guidance only. No change to provider configuration, downstream repositories, machine-interface contracts, the six-part reporting structure, session-transfer authority, technical validation or protected merge. Actual provider adoption remains unverified until observed.

## PowerShell 7.7 baseline migration (2026-11-20)

### AOS-OPS-019 | Migrate Windows Operating Guidance and Validation to PowerShell 7.7

| Attribute | Detail |
| --- | --- |
| Objective | Replace the owner's outdated Windows shell baseline with confirmed PowerShell 7.7 |
| Deliverables | PowerShell 7.7 operator examples, native-error and UTF-8 guidance, policy checks, maintained fixture, validator and pinned official PowerShell 7.7.0 Windows CI; one-paste owner command blocks with explicit working-directory selection and guarded fast-forward-only branch refresh when required for validation |
| Dependencies | AOS-GOV-018 PR #29 is the stacked base; owner-confirmed 7.7 availability and unchanged downloaded-script safety rules |
| Unlocks | One current Windows shell baseline, reduced obsolete dual-host validation and checks against the owner's installed version |
| Relative cost / effort | Low / Medium |
| Primary risk | Changed native-error behaviour, policy bypass mistakes or misrepresenting historical testing as new 7.7 assurance |
| Exit criteria | Source and Markdown checks, exact-head Windows 7.7 syntax/negative-parser and synthetic runtime regression, scoped review and owner-controlled merge |

**2026-11-25 supporting correction:** Decision 63 supersedes decision 50's 7.7 minimum with PowerShell 7.6.0 or newer within 7.x. The guidance, target-host preflight, parser, synthetic fixture and CI target the revised baseline; CI pins the official SHA-256-verified 7.6.9 release rather than demanding that exact patch on operator hosts. Existing 7.7 evidence remains historical. Actual revision-bound runtime evidence and owner integration are separate; no downstream changes or new authority.

**Owner-facing execution safeguard:** Decision 51 extends this package: check the actual checkout and upstream before any branch refresh, block dirty or divergent states rather than overwriting local changes, and perform validation and native failure propagation within the same block. A pinned or deliberately uncommitted validation must not be silently moved to another revision.

**Evidence and authority:** Earlier Windows PowerShell 5.1 decisions and test results remain historically accurate; decision 50 supersedes only their current operator-host default. Official 7.7.0 ZIP and release SHA-256 are pinned in CI; no local software installation, downstream rollout, external AWS execution, provider configuration or protected merge is authorised.

## PR readiness, review coverage and validation evidence (2026-11-20)

### AOS-OPS-020 | Clarify Review Readiness and Evidence Coverage

| Attribute | Detail |
| --- | --- |
| Objective | Close the small user-generic gaps identified in the consolidated 20 November AOS assessment without adding a review cycle or transposing SSDF-specific controls |
| Deliverables | Draft-to-ready criteria in [Git permissions](../core/git-permissions.md#draft-to-ready-review-transition); optional producer/direct/outer-caller example and overlapping-test receipt in [development](../core/development.md#optional-worked-review-coverage-example) |
| Dependencies | AOS-OPS-019 source baseline, existing scope-first review, PowerShell 7.7 operator template, reporting and owner-controlled PR authority |
| Unlocks | Clearer PR readiness decisions and honest regression evidence across independently governed projects |
| Relative cost / effort | Low / Small |
| Primary risk | Treating an illustration as executable validation, creating a new universal assurance gate, bypassing owner review, or destabilising existing PowerShell safety fixture pointers |
| Exit criteria | A1–A7 reconciled; focused source/Markdown validation plus existing repository CI as applicable; cross-repository read-only relevance check; scoped full-diff review; limitations and owner gates reported |

**Assessment disposition by authority:** A1: clarify allowed readiness transitions at the Git-permission source; no automatic approval or merge. A2: add an *optional* three-outcome caller-coverage illustration in existing development guidance. A3: show distinct-case accounting, profile overlap, skips, inherited failures and evidence provenance, linking the existing one-paste PowerShell 7.7 command rather than duplicating it. A4: **retain** AWS authentication and multiline Python examples in their current source for this bounded package: the live development file is approximately 43 KB, but moving the marked synthetic Python helper or AWS gate without preserving validator parity, entry-point retrieval and linked safety instructions would add behavioural risk. Any deeper progressive-disclosure refactor needs its own later impact-controlled work package, not an assumption that shorter guidance is safer. A5: **no change**; current merge-stable HANDOFF/ROADMAP and owner-request-only transfers are already authoritative. A6: **no change**; project-required assurance already overrides proportionate shared defaults. A7: **no change**; schema distribution, service/permit design, trusted traces, custody, test selection and provider authority remain locally owned.

**Read-only portability sampling:** At the time of source assessment, SSDF's security gate in `src/services/security/pilot.py` and MKE's screenshot-reference validation in `src/media_knowledge_extraction/visual_index.py`, together with `tests/test_visual_index.py`, provide distinct producer/caller/failure surfaces. These are **source-inspected examples only**, not executed downstream regressions or proof that the illustrative names exist there. No downstream files, PR states, environments, credentials or workflow settings are in AOS-OPS-020 scope.

**Evidence and authority:** Source guidance is not native provider conformance or a permission enforcement boundary. Owner approval, protected merge and downstream adoption remain separately controlled. Record exact-head CI and review status in the actual PR rather than freezing them into this roadmap.

## Provider-aware frontmatter standard (2026-11-20)

### AOS-OPS-021 | Validate Skill and Scoped Instruction Metadata

| Attribute | Detail |
| --- | --- |
| Objective | Implement the owner's approved tiered frontmatter policy so discovery metadata is correct without imposing unnecessary headers on ordinary Markdown |
| Deliverables | [Tiered authoring policy](../guidance/frontmatter.md), canonical development trigger, safe YAML frontmatter validation and negative cases, pinned parser dependency and non-deploying CI integration, decision and change history |
| Dependencies | Owner approval of the recommendation, current AOS main baseline, existing handoff skill and validator; AOS-OPS-020 was separately integrated through PR #31 at `c6bdd4fa22e9f7e56453bfec2ce714a85a40e3c9` |
| Unlocks | Consistent metadata contracts for new or materially edited project-owned skills and automatically matched Copilot path-specific instructions; clearer provider acceptance criteria |
| Relative cost / effort | Low / Small–Medium |
| Primary risk | Treating valid YAML as proof that a provider discovered instructions, applying GitHub-specific keys to unrelated clients, or adding a dependency without proper CI/runtime checks |
| Exit criteria | Existing source checks and PowerShell 7.7 regression remain passing on the exact implementation revision; positive/negative skill and Copilot metadata cases pass; documentation and scope reviewed; owner approves and integrates separately |

**Scope and portability:** The [Agent Skills specification](https://agentskills.io/specification) governs `SKILL.md` names, descriptions and optional metadata. GitHub.com path-scoped Copilot guidance uses `applyTo`, and VS Code can also select manually or by description under its own rules. Neither mechanism is universal across Codex, Claude or project documentation. AOS includes only a development-triggered policy pointer, not a twelfth core theme, new reusable skill or provider configuration. AOS validation covers the actual tracked files and synthetic fixtures, not native provider discovery or downstream adoption.

**Boundaries:** No downstream repositories, platform/provider settings, scripts outside the existing validator, credentials, runtime execution policy, publication, protected merge or deployment are authorised. Decision 52 records the owner-approved policy. Source validation and any CI success must be attributed to the exact checked revision, with owner acceptance and actual provider behaviour recorded separately.

## Product-aware sessions and document ownership (2026-11-21)

### AOS-GOV-022 | Align Provider-Aware Sessions and Skill/Document Ownership

| Attribute | Detail |
| --- | --- |
| Objective | Apply the owner’s explicit product/session and document-ownership decisions to generic AOS sources without importing consuming-project controls |
| Deliverables | Product-aware coordination/reporting and handoff template 2.4; canonical document responsibilities and single-workflow guidance; dated Matt/Superpowers source reconciliation; model-selection principles and durable records |
| Dependencies / authority | Owner execution request dated 21 November 2026; clean main safely refreshed to `af1bc9b182ce92c548fce6f07d397d0a57058dc3`; roadmap through 021, no open AOS PR or remote feature-branch allocation observed before allocating 022; decisions 53–54 |
| Unlocks | Direct Codex/ChatGPT Work next-activity advice; compatible skill practices using accepted project records without duplicate plans or new execution authority |
| Relative cost / effort | Low / Medium |
| Primary risk | Confusing session coordination with tool delegation, skill proposals with approved design, or source checks with native provider acceptance |
| Exit criteria | Relevant source/cross-reference review, requested scenario walkthrough, current AOS validator and whitespace checks on the implementation revision; one scoped feature PR for separate owner review/integration |
| Technical outcome | Generic session and document ownership aligned; source comparison and model guidance qualified by date/provenance. Exact revision, executed commands and check results belong to the carrying PR; this package does not claim native acceptance or owner integration |

**Read-only reference reconciliation (21 November 2026):** SSDF [PR #51](https://github.com/damiengreig-home/self-service-agentic-framework/pull/51) was open, non-draft and unmerged at head `f1ed3edf1b18eca62ea3ef37343dc41681a5138a`, targeting `0f7b38b3c710df45d001b8cd1719ae6fdcccab60`. Its current fourteen-file diff was inspected for ownership/session context. These are dated observations, not future status or AOS validation; SSDF and installed plugin sources remained read-only. [Compatibility guidance](../guidance/external-skills.md#dated-local-source-reconciliation--21-november-2026) owns the skill comparison and its limits.

**Assignment-specific model advice (21 November 2026):** Owner-confirmed options are GPT-6 Luna High, GPT-6.1 Sol Light/Medium and GPT-6 Astra Light/Medium. Prefer Astra Medium for architecture/governance judgement, Sol Medium for engineering/tests and Luna High for settled mechanical documentation. This is task advice, not a permanent ranking or an observation that each model ran here. OpenAI’s [GPT-6 family guide](https://openai.com/index/practical-guide-building-gpt-6/) distinguishes demanding reasoning, coding and efficient routine workloads; its [Work/Codex usage guidance](https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-work-and-codex) describes product-dependent choices, while the [Luna model reference](https://developers.openai.com/api/docs/models/gpt-6-luna) documents supported effort settings. Public documentation supports capability guidance, not this account’s actual availability; API effort names need not match UI labels. Effort labels do not reverse model-family strengths. Generic principles remain in [cost efficiency](../core/cost-efficiency.md#model-and-effort-selection).

**Source scenario walkthrough:** All six cases below reconciled against the edited sources on 21 November 2026 with no material inconsistency found in self-review. This is source-level reasoning, not executed provider behaviour or an independent review. The existing validator does not enforce session semantics; no synthetic agent tests were added to imply behavioural coverage.

| Scenario | Source-level expected result / review focus |
| --- | --- |
| Owner-coordinated ChatGPT Web child completes | Preserve master → child → master, no child chaining; normal six-part report, dedicated handback only if requested |
| Ordinary Codex or ChatGPT Work continuation | Complete authorised scope and recommend next bounded work directly; no ceremonial master return or child-only restriction |
| Owner requests a next-ticket handover prompt in Codex/Work | Generate only the requested bounded prompt; no automatic chat creation or agent dispatch |
| Session recommendation or skill calls for reviewer/subagents/worktrees | Recommendation/skill grants no authority; actual owner/project/provider restrictions remain binding |
| Small, read-only or terminal completion | Plain-English opening plus all six items and a justified product-appropriate session disposition remain required |
| Existing project uses an accepted plan and established artefacts | Reuse and cross-link project-owned records; preserve approval provenance, package/spec/ticket roles and stricter controls; no duplicate plan tree or retrospective tickets |

**Exclusions:** No plugin install/upgrade/configuration, settings/hooks/global instruction changes, provider execution, independent reviewer dispatch, live infrastructure, downstream writes, worktree creation, protected merge or release. Historical assessments retain original rules and evidence dates; they are not retrospectively certified against this change.

## AOS-GOV-023 | Review-gated selective third-party skill synchronisation

**Scope:** AOS feature-branch source implementation only: move the custom handoff skill, migrate references/validator, add an inert selective importer, dispatch-only GitHub Action, external Worker source, targeted offline tests and reconciled skill governance. Full setup and runbook: [softaworks synchronisation](SOFTAWORKS-SKILLS-SYNC.md).

**Sequence and gates:** 1. Review AOS implementation PR and source CI. 2. Owner approves/merges. 3. Owner creates `external-skills-sync` GitHub Environment, selected-slug variable and restricted token. 4. Owner separately authorises and deploys external watcher, KV and dispatch credential. 5. Verify a live upstream change dispatch and generated owner-review PR. 6. Review the selected upstream files/manifest, AOS CI and provider-specific load behaviour before any downstream adoption.

**Explicit exclusions:** No third-party script execution or installation, automatic merge, activation, release or production deployment; no downstream repository changes. Environment provisioning, Worker deployment, remote end-to-end acceptance and provider-native discovery remain unverified until performed and evidenced. No assumption that a GitHub Action can directly receive third-party pushes without an external event sender.

## AOS-GOV-024 | GitHub-native selected-skill synchronisation

**Outcome:** Supersede the external remote-change detector with one non-deploying GitHub Action that runs daily (`17 0 * * *`, 08:17 Perth) or via `workflow_dispatch`. Resolve the upstream `main` SHA at runtime and stage only owner-selected files. Open or refresh one review PR only when selected content/licence differs from AOS `main`; no-op otherwise. Retain `external-skills-sync`, `SOFTAWORKS_SKILLS`, `AOS_SKILLS_SYNC_TOKEN`, manifests, authority and provider restrictions. Remove the three `bridge/` source/test/configuration files and superseded CI watcher tests.

**Sequenced work:** 1. Source/CI refactor and documentation reconciliation in one AOS feature PR. 2. Owner source review and CI pass. 3. Owner merges (no automated merge). 4. Manual default-branch workflow acceptance, initial snapshot PR, checks and PR branch uniqueness. 5. Owner reviews/merges initial import. 6. Repeat manual run confirming selected-content no-op. 7. Owner retires Cloudflare triggers, Worker, KV namespace and dispatch PAT following the [decommissioning checklist](SOFTAWORKS-SKILLS-SYNC.md#historical-cloudflare-watcher-retirement-checklist-2026-11-22). 8. Monitor daily scheduler; provider-native adoption remains a separate decision.

**Evidence boundary:** Source CI verifies importer fixture tests, schedule contract and Windows AOS guidance; it cannot prove live GitHub Environment access, selection compatibility or successful initial PR, which must be evidenced after merge. Current Cloudflare dashboard configuration and credentials are owner-controlled and not modified from the AOS repository. Prior AOS-GOV-023 records remain historical, superseded in current operation by this work package.

## AOS-GOV-025 | Imported-skill validation compatibility

**Cause:** The first GitHub-native manual sync successfully raised PR #36 with 22 skills, but the existing Windows AOS validator rejected vendor Markdown links, foreign table conventions and provider-specific optional YAML metadata. The import and PR mechanism passed; the editor policy had incorrectly been applied to upstream source.

**Scope:** Preserve AOS strict authored Markdown, local links, tables, PowerShell and owned-skill checks; add separate imported snapshot validation for manifest source/ref/revision, exact tracked path list, SHA-256 integrity, required files, symlink prohibition and safe mandatory `SKILL.md` frontmatter. No upstream edits, automatic approvals, independent reviewer, client installation or cloud infrastructure changes.

**Sequence:** 1. Implement corrective validator and synthetic positive/negative fixtures on one AOS feature branch. 2. Owner reviews CI and PR. 3. Owner merges corrective PR. 4. Re-run native GitHub sync to refresh existing PR #36. 5. Validate both CI checks and personally inspect 22 imported skill instructions, optional metadata, broken links and helpers before acceptance. 6. After merging import, require no-change manual run. 7. Retire Cloudflare only after acceptance.

**Evidence:** Source fixture pass does not attest vendor instruction safety, full reference completeness, native discovery or downstream compatibility. [Runbook](SOFTAWORKS-SKILLS-SYNC.md#imported-snapshot-validation-and-review-gates).

## AOS-GOV-026 | Accepted Markdown formats and upstream dependency closure

**Trigger:** Owner review after AOS-GOV-025 merge: the three-hyphen pipe-table rule rejects shorter GitHub-Flavoured Markdown table delimiters, and skill metadata needlessly restricts `allowed-tools` to a scalar string. The owner also requests checks that selected skills incorporate references to files within `softaworks/agent-toolkit`, excluding files unavailable in the source repository.

**Scope:** Permit one or more delimiter hyphens for AOS-owned pipe tables while retaining structural checks; accept bounded `allowed-tools` text or list of non-empty text entries, without granting execution authority; add deterministic dependency inventory limited to the **downloaded upstream repository**, with local reference closure and fail-closed unselected in-repository dependencies. A vendor-generated `dependency-audit.json` carries inspectable results; examples absent upstream are reported as informational. Never search or import other repositories or automatically add unselected skills.

**Acceptance sequence:** 1. Implement on an isolated AOS feature branch and open one owner-review PR. 2. Validate GFM and metadata positive/negative fixtures; imported manifest and repo-only dependency fixtures; full Windows AOS validator and CI. 3. Owner reviews and merges the corrective PR. 4. Owner manually triggers the daily GitHub sync on `main` to update **existing PR #36** (not raise a parallel import PR). 5. Require both CI jobs to pass on PR #36 and inspect the dependency audit, unresolved upstream examples and all third-party instructions before owner merge. 6. Re-run to establish selected-file no-op; only then finish Cloudflare retirement.

**Out of scope:** Automatic PR approval or merge, external dependency downloads, downstream native provider installation, interpreting provider tool metadata as permission, and changing unrelated Markdown governance rules.

## AOS-GOV-027 | Cross-platform imported-source byte fidelity

**Observed defect (22 November 2026):** After owner merged AOS-GOV-026, the second native sync succeeded, refreshed existing PR #36 and passed importer tests, yet the Windows validation job failed SHA-256 comparisons for most imported files, including LICENSE. The committed LF-formatted LICENSE reproduces the manifest SHA-256; the validator hashes working-tree bytes. Git's optional Windows line-ending conversion can change the checked-out bytes without changing source blobs. The first GitHub-native full import remains unaccepted.

**Bounded remedy:** Add one root `.gitattributes` rule: `skills/softaworks/agent-toolkit/** -text`. Disable Git text/EOL conversion solely for the managed, byte-hashed upstream snapshot, retaining all AOS-owned formatting, metadata and validation rules unchanged. Keep the validator's strict raw-byte SHA-256 comparison. Add a regression fixture that creates an isolated Git repository with `core.autocrlf=true`, imports vendor files and AOS-owned control content, then restores and confirms managed raw bytes and hashes remain exact on checkout.

**Owner-controlled acceptance sequence:** 1. Review/merge corrective AOS-GOV-027 PR only with passing CI. 2. Manually rerun the native softaworks workflow from `main` to refresh **existing PR #36** against the new base. 3. Confirm both PR #36 checks PASS including actual Windows hash validation and read its dependency inventory. 4. Review and merge vendor snapshot only after owner approval. 5. Rerun the workflow and require a no-change result, then complete Cloudflare retirement.

**Excluded:** Modifying vendored files or manifest hashes; suppressing SHA-256 checks; broad AOS line-ending conversions; changing skill selection or upstream repo; auto-merge, provider installation and Cloudflare resource deletion. The isolated regression test is not a substitute for a real PR #36 Windows CI PASS.

## Agent continuity and instruction simplification (2026-11-23)

**Authority:** The owner approved the [continuity interfaces](DESIGN.md#continuity-contracts-aos-gov-028) and authorised AOS-GOV-028, then separately authorised bounded **AOS-OPS-029** and **AOS-GOV-030** implementations. [Decisions](DECISIONS.md) retain settled choices. AOS-GOV-031 is integrated at the observed baseline; AOS-QA-032 is owner-authorised and allocated for bounded source/representative conformance; AOS-GOV-033 was subsequently exercised through owner-merged PR #48 (21-skill snapshot), without proving independent client acceptance; AOS-QA-034 is separately owner-authorised for structural CI assurance. Allocation does not approve integration or establish native provider behaviour. Recheck sequence and concurrent work before later allocation.

**Delivery order and dependencies:** `AOS-GOV-028` → `AOS-OPS-029` → `AOS-GOV-030` → `AOS-GOV-031` → `AOS-QA-032`. The AOS-GOV-033 condition records the earlier prospective design; owner-merged PR #48 subsequently removed the imported skill from the managed snapshot, without verifying the current Environment value, later no-change sync or independent native-client behaviour. `AOS-QA-034` follows QA-032 for source and CI assurance, not vendor retirement. Package identifiers, workstreams and outcomes are recorded once in the authoritative allocations table above; detailed package sections below describe scope and acceptance boundaries without a second package table.

[Local ticket configuration](agents/issue-tracker.md) stores only actionable slices explicitly tracked for persistence and linked from the owning roadmap/specification where justified, not another programme tracker or copy of package briefs. No retrospective ticket is needed for this bounded package.

## AOS-GOV-030 | Owner-requested session transfer

**Bounded technical outcome:** Add the AOS-owned [session-transfer skill](../skills/custom/session-transfer/SKILL.md) with independently versioned [handover](../skills/custom/session-transfer/references/HANDOVER.template.md) and [handback](../skills/custom/session-transfer/references/HANDBACK.template.md) templates. Its request gate, safe repository authority, evidence classes, proportionate detail and product-specific return path follow the already-approved [Contract B](DESIGN.md#continuity-contracts-aos-gov-028). The [persistence skill](../skills/custom/handoff/SKILL.md) remains sole owner of source-controlled checkpoints.

**Acceptance boundary:** Focused source and negative-fixture tests run under existing AOS validation, including mandatory frontmatter and Markdown link checks; revision-bound CI evidence is reviewed independently of source correctness. Template files and manually loaded Markdown do **not** establish native client discovery or guaranteed lifecycle controls. No automatic transfer, chat, Git mutation, provider configuration, imported-skill change, downstream adoption or protected merge belongs to this package. Further conformance and conditional vendor retirement belong to separately authorised 032 and 033.

## AOS-GOV-031 | Selective instruction refactor

**Authorised outcome (2026-11-23):** Manually apply compatible progressive-disclosure principles from the imported softaworks agent-md-refactor skill without executing vendor helpers. Deliver exactly five AOS-owned guidance files, retain the six mandatory/five task-triggered canonical theme structure and the original headings/links, and move detailed content behind explicit activity-based retrieval cues. A below-50-line root and 3–8-file hierarchy are advisory, never reasons to weaken authority or validation contracts.

**Before/after material rule mapping:**

| Original rule location | Detailed destination | Retrieval trigger and retained original compatibility |
| --- | --- | --- |
| Development: scope-first review, optional caller example, overlapping receipt | [Engineering review](../guidance/engineering-review.md#scope-first-implementation-review) | Material contract/caller/review task; original review headings retain obligations and source links |
| Development: PowerShell 7.7 and one-paste owner commands | [Windows operator commands](../guidance/windows-operator-commands.md#owner-executable-powershell-command-delivery) | Every owner-facing PowerShell/Windows command; original two headings remain with safe refresh and native-exit requirements |
| Development: AWS credential discovery, precedence, STS verification and renewal narrative | [AWS CLI preflight](../guidance/aws-cli-preflight.md#aws-cli-authentication-and-identity-preflight) | Any AWS CLI authentication or resource operation; original preflight heading keeps identity/authority stop conditions and runnable example |
| Process governance: authority-first preflight, invocation, evidence envelope and consolidation | [Operator evidence](../guidance/operator-evidence.md#evidence-backed-operator-execution) | Consequential operator activity or evidence handback; original headings retain scope, provenance and permission triggers |
| Process governance: roadmap chronology, allocation and document lifecycle | [Roadmap and artefacts](../guidance/roadmap-and-artefacts.md#documentation-discipline) | ID/status/document governance; published anchors retain allocation, canonical ownership and merge-stability instructions |

**Preservation and deliberate exclusions:** No substantive rule was deleted merely for brevity. Entry-point summaries intentionally restate essential stop conditions, while detailed examples/rules have a single specialist home. Keep the development-bound '$policyProbe', '# AOS-SYNTHETIC-SHARED-BEGIN/END' and runnable AWS/Python examples in place; retain downloaded-script policy, mandatory theme enumeration, provider entry pointers, six-part reporting compatibility anchor and original process/development headings. Vendor files, sync manifests and selection, owner-only merge/production actions, provider settings, downstream repositories and AOS-QA-032/AOS-GOV-033 are outside this implementation.

**Acceptance:** Validate five guidance files, task-activation pointers, moved-rule mapping, heading/link compatibility, negative authority cases and validator-bound examples. Run 'python scripts/validate.py' and relevant existing unit suites including guidance source regressions; require exact-final-head GitHub Actions 'validate' and 'test-selective-skills' PASS before final owner review. Static tests and CI do not prove provider-native instruction discovery or runtime compliance.

## AOS-QA-032 | Integrated continuity and instruction conformance

**Allocated and authorised on 23 November 2026:** Assess the joined 028–031 source/behaviour boundary using the existing [assessment matrix](ASSESSMENT.md#2026-11-23-addendum-aos-qa-032-integrated-continuity-conformance), existing validator and targeted negative fixtures. Retain the distinction between current source inspection, historical baseline CI, observed representative agent write-back and independently native provider verification. Do not amend the governance contract merely because independent native client access is unavailable.

**Exit:** Source and deterministic cross-link/route regressions plus honest negative/authority outcomes and an owner-review PR, subject to exact-final-head `validate` and `test-selective-skills` PASS before a ready-for-final-review recommendation. Provider-native discovery and guaranteed lifecycle hooks cannot be inferred from this assurance package and require separately observed acceptance. At the time of QA-032, AOS-GOV-033 retirement was conditional; later owner-merged PR #48 changed repository-source state, not independently verified native-client behaviour.


## AOS-QA-034 | Strengthen Canonical Documentation and Git CI Validation

**Bounded outcome (23 November 2026):** Generalise the single AOS `docs/ROADMAP.md` allocation-table validator for contiguous repository-wide identifiers, stream classification, explicit unallocated proposals, competing/misplaced rows and active detailed package headings. Preserve legitimate narrative/historical mentions, specialist mapping tables and existing detailed workstream sections. Couple it with a native `git diff --check` over the exact PR-event base/head revisions with fail-closed SHA, history and exit checks within the existing workflow.

**Assurance and dependencies:** Positive and negative synthetic cases exercise missing, duplicate, misclassified, misplaced and out-of-sequence allocations, and valid proposal/mapping scenarios. PR Git whitespace assurance uses the event's verified revisions, not a checkout's synthetic merge ref; manual dispatch explicitly does not claim PR comparison. This is source/CI structural assurance, not automatic planning correctness, owner authorisation, independent client discovery or agent runtime enforcement. At the time of QA-034, AOS-GOV-033 was a separate conditional activity; owner-merged PR #48 later removed the skill from the managed snapshot, not from verified native-client loading. Owner PR approval/merge and final-head CI verification are separate acceptance evidence.


## AOS-QA-035 | CI Coverage Completeness and Remaining Structural Controls

**Bounded outcome (23 November 2026):** Require every tracked top-level `tests/test_*.py` module to be selected by the current Windows `validate` or Linux `test-selective-skills` job, exactly once unless explicitly excluded with an individually reviewable rationale. Keep the discovery guard inside the existing executed `scripts/validate.py` path; an already selected Linux test independently verifies that Windows invokes that validator. New, removed or renamed modules and changed job selections require review. No new workflow or duplicate test runner is introduced.

**Selected P2 controls:** Validate locally authored Markdown links to supported ASCII GitHub-style heading fragments, duplicate heading slugs and explicit HTML `<a id="..."></a>` anchors, ignoring fenced examples and imported vendor files. Also require canonical AOS root/docs entry points and their documented inbound relationships. Synthetic positive/negative fixtures cover omitted and duplicated CI modules, detached validator execution, broken fragment targets and removed canonical entry links. This source-only contract does not validate arbitrary HTML/renderer-specific anchor syntax, GitHub branch protection, agent-provider behaviour or downstream project document layouts.

**Overlap and exit:** Existing `test_sync_workflow.py` already asserts scheduled sync selection, review-only proposal behaviour and governed credentials; QA-034 already guards exact-event PR Git whitespace. No separate workflow-authority suite is warranted without a distinct reproducible gap. P3 roadmap/changelog automation and the then-outstanding AOS-GOV-033 retirement were excluded; owner-merged PR #48 later closed the managed snapshot removal. Require exact-final-head Windows and Linux workflow PASS plus owner-only PR acceptance and merge; independently verify native provider behaviour if later needed.

## AOS-GOV-036 | Reconcile Softaworks Retirement State and Operational Guidance

**Bounded outcome (23 November 2026):** Align the active [softaworks sync runbook](SOFTAWORKS-SKILLS-SYNC.md), owner-requested [session transfer](../skills/custom/session-transfer/SKILL.md), programme state and durable checkpoint with the 21 selected slugs in owner-merged [PR #48](https://github.com/damiengreig-home/agent-operating-standards/pull/48). [PR #47](https://github.com/damiengreig-home/agent-operating-standards/pull/47) separately merged checkpoint-fidelity guidance. Keep the original 22-skill first-import procedure and conditional-retirement design as dated historical provenance, not current executable instructions.

**Assurance and limits:** An existing CI-selected test module compares the active runbook's comma-separated value and owner-executable PowerShell array against the managed manifest; negative fixtures reject reintroduction of `session-handoff` while allowing historical provenance. Repository-source removal is observed. The live `SOFTAWORKS_SKILLS` Environment value, a subsequent no-change synchronisation, targeted Codex fidelity retest, independent native-provider discovery and lifecycle enforcement remain **NOT VERIFIED**. No imported vendor files, synchronisation workflow, Environment configuration, downstream repository or protected integration is modified by this package.

## AOS-QA-037 | Post-Retirement Operational and Provider Acceptance

**Bounded outcome (23 November 2026):** Assess the repository-owned continuity replacement and 21-skill managed snapshot at observed `main@24f8c7c6e5b3962fe97366abd098ae5f63dbf089` after owner-merged [PR #47](https://github.com/damiengreig-home/agent-operating-standards/pull/47), [PR #48](https://github.com/damiengreig-home/agent-operating-standards/pull/48) and [PR #49](https://github.com/damiengreig-home/agent-operating-standards/pull/49). The source manifest and current runbook select the same 21 skills, the repository tree omits imported `session-handoff`, and PR #49 final-head Windows `validate` and Linux `test-selective-skills` both passed in [run 45170096840](https://github.com/damiengreig-home/agent-operating-standards/actions/runs/45170096840). These are source/CI results only.

**Operational qualification:** [Sync run 45165516740](https://github.com/damiengreig-home/agent-operating-standards/actions/runs/45165516740) read the 21-skill selection from its execution environment and proposed the deletion in PR #48. It began at 11:28 UTC, **before** PR #48 merged at 11:31 UTC; it is neither a current Environment readback nor a post-merge no-change sync. Current Environment configuration, post-retirement synchronisation and the targeted post-PR-#47 independent Codex checkpoint-fidelity rerun are **NOT VERIFIED**. Source tests and a successful write-back do not establish preserved context, native skill discovery, explicit-request/no-request transfer behaviour or provider lifecycle guarantees. See the [dated acceptance matrix](ASSESSMENT.md#2026-11-23-addendum-aos-qa-037-post-retirement-operational-and-provider-acceptance) for independent evidence boundaries and minimal owner actions.

**Exit and authority:** This is an evidence-qualified source assessment, **not full operational/provider acceptance**. No new source defect required fixtures or a new workflow. Preserve imported files, the 21-skill selection, original 22-skill history, repository authority and owner-only merge. A current read-only Environment observation, subsequent independently inspected sync result and separately authorised fresh-client fidelity/negative cases may close their individual gates without retroactively turning this assessment into an all-green result.

## AOS-GOV-038 | Enforce feature-branch-only execution

- Introduced: 2026-11-26 (Australia/Perth).
- Outcome: canonical Git rule, entry-point and transfer/skill routing aligned to the owner-approved restriction, with focused source regression coverage.
- Exit: verify scoped source and existing CI; owner integration remains separate from native-client behavioural verification. No consuming repository changes or worktree operations in this package.
- References: [Git rule](../core/git-permissions.md#feature-branch-only-execution), [decision register](DECISIONS.md), [change history](CHANGELOG.md).

## AOS-GOV-039 | Simplify Owner Execution and Evidence Reuse

- Introduced: 2026-11-27 (Australia/Perth); owner authorised the bounded feature-branch implementation following the proposed handover assessment.
- Outcome: one canonical owner-execution rule and linked invocation, evidence and Windows procedures; representative deterministic success and failure fixtures in existing CI. No new runtime, skill or workflow.
- Dependencies: established AOS authority, revision, safety and operator controls; applicable existing evidence and required current validation.
- Exit: scoped source review, representative fixture results and exact-head Windows/Linux CI; owner acceptance and integration remain separate. Native-client compliance and real operator acceptance are not established by synthetic tests.
- Scope: AOS only; no downstream changes, shell baseline changes, new approval authority or vendor changes. [Canonical rule](../core/process-governance.md#owner-execution-simplification).

## AOS-GOV-040 | Strengthen Owner Question Quality

- Introduced: 2026-11-27 (Australia/Perth); owner authorised this bounded implementation following AOS-GOV-039.
- Outcome: a canonical necessity, materiality and transparency gate for owner questions, linked chat/operator guidance, deterministic defaults and optional overrides, with representative receipt, identity, conflict, authority and redaction fixtures.
- Exit: scoped self-review, existing offline validation and exact-head Windows/Linux CI; independent provider behaviour and owner acceptance are separate evidence. No universal prompt validator, downstream edits, new approval gate or workflow.
- References: [canonical question gate](../core/process-governance.md#owner-question-quality), [operator guidance](../guidance/operator-evidence.md#minimal-operator-invocation), [decision register](DECISIONS.md).
