# agent-operating-standards — Design

**Historical design baseline:** AOS change-history 0.7.2 (2026-11-03, handoff/layout milestone), not the current revision of all operating standards  
**Status:** Shared handoff and consuming-repository pilot integrated; final post-PR-#5 resumption acceptance owner-reported PASS on 2026-11-03. Current selective initial retrieval and observable reuse demonstrated on 2026-11-18; native mechanism accepted with limitations; full provider acceptance and technical enforcement are not established  
**Reconciled:** 2026-11-18 (AWST); historical 2026-11-17 design reconciliation used main@c05286204c51dd73c8344351ca4cd37984f25ae3

## Purpose and boundary

This repository owns **user-generic operating expectations** across otherwise unrelated software, data, analytics, publishing and AI projects. Consistent agent behaviour and low maintenance are the objective; deduplication is not.

The eleven theme documents under `core/` specify actual operating behaviour. The entry point now requires an initial read of six mandatory core themes, with five further themes read when relevant to the task; verified unchanged contents may be reused within a session. This newer selective-loading decision supersedes the former mandatory eleven-theme initial traversal, but does not supersede any safety trigger or provider/project instruction. A rule qualifies only if it represents the owner's cross-project preference independently of any project, client, cloud platform, application domain or specialist framework. Matching wording in several source files is not enough.

## Canonical content model

- `core/operating-principles.md` is the stable index/adapter target; it must not repeat normative rules.
- Each of the eleven canonical theme files owns one concern. Keep instructions focused on what to do, when they apply, and when to stop or escalate.
- Existing project architectures, domain governance, editorial approval schemas, client policies, security contracts, deployment limits and specialist skills **stay local**.
- Provider constraints, organisational controls, explicit narrower task instructions and justified local project requirements remain effective.

## Desktop integrations

Historical Codex Desktop and GitHub Copilot Desktop tests on Windows demonstrated user-level pointer receipt and explicit reading of the canonical entry and the **former eleven-theme reading baseline**. A Codex session in a second repository demonstrated cross-repository applicability; Copilot demonstrated contextual local skill discovery. The later handoff pilot demonstrated explicit checkpoint access and resumption, not automatic native skill discovery. These historical results do **not** establish automatic full-content injection, native loading of the current six-mandatory/five-task-triggered policy or technical permission enforcement. AOS-GOV-013 completed the separately authorised read-only instruction-loading and authority assessment on 17 November 2026; see the bounded outcomes below. Claude Desktop Code remains deferred.

The canonical working checkout is `C:\Repo\Home\agent-operating-standards`. Maintain the current adapter target rather than changing installations during content consolidation.

## Consolidation and verification

Consolidate user-generic preferences into substantive rules without copying and imposing project-specific controls. Compare concerns across files to avoid contradictory or needlessly duplicate directives. Initial read-only scenario assessments under the earlier loading baseline recognised routine Git delegation, stricter local controls, protected operations, architectural challenge and prompt conventions. Codex and Copilot identified minor ambiguity around authorised disclosure, duplicate checkpoints and re-reading overhead; those rules were clarified in source. These historical observations are not the independent behavioural acceptance for the later selective-loading policy. Do not trigger any of those actions during validation.

Do not introduce a provider-neutral loader, custom sync tooling, mandatory per-repo adapters, bespoke policy engine or new skill registry without demonstrated need.

## Durable project state and handoff skill

The owner-facing six-part completion report remains in [`core/reporting.md`](../core/reporting.md). Its compact output template supports consistent communication; it is not a persistent session store. The project-owned, source-controlled `HANDOFF.md` instead holds a **current execution checkpoint** for safe resumption across sessions and providers, with the [shared `handoff` skill](../skills/custom/handoff/SKILL.md) supplying the detailed reconciliation and update procedure and a [versioned template](../skills/custom/handoff/references/HANDOFF.template.md). Short core rules require discovery and meaningful checkpointing; the full skill is loaded only when relevant. Provider instruction loading and skill discovery are separate mechanisms, to be validated in real clients.

Current [product-aware coordination](../core/prompting.md#product-aware-session-coordination) scopes master → child → master to the owner’s explicitly used ChatGPT Web construct. Codex and ChatGPT Work may deliver authorised scope and recommend the next bounded activity directly. Transfer prompts remain explicit-request only across products and create no chat or delegation authority. Earlier provider/session assessments below retain their original dates and tested rules; they are not tests of this clarification.

[Process governance](../core/process-governance.md#document-lifecycle-and-responsibilities) owns generic document responsibilities: roadmap for programme/package delivery and authority, specifications for bounded outcomes/scope/test strategy, tickets for executable slices and acceptance, approved design/decisions for structural authority. Skill proposals do not become approved decisions. Reuse accepted plans and project-selected records with cross-links; neither an entire feature specification nor a parallel plugin plan tree belongs in whole-system design by default. This introduces no mandatory spec/ticket layout or consuming-project taxonomy. Dated skill-source reconciliation belongs in [compatibility guidance](../guidance/external-skills.md#dated-local-source-reconciliation--21-november-2026), decisions and evolution in their existing registers.

For agent-maintained projects, keep `AGENTS.md`, `HANDOFF.md`, and `README.md` at repository root. Prefer `docs/ROADMAP.md`, `docs/DECISIONS.md` (or an existing project-owned decision register), and `docs/CHANGELOG.md` (or established change history) under `docs/`. The three purposes remain distinct: delivery, accepted decisions, and material history. Adopt by discovering existing canonical records, moving only when justified, preserving content/history and updating incoming links and scripts. Do not create competing or empty registers, override framework-owned contracts, or add new approval gates. The accepted exception is the Changie-generated `.agents/meta/CHANGELOG.md` in `dbt-agentic-framework`. These are contributor-document organisation defaults, not client/engagement bootstrap rules.

A handoff is **context-rich but not comprehensive**: a new agent should be able to understand the project and resume its last/current authorised execution using `AGENTS.md` and `HANDOFF.md`, after verifying mutable facts. The handoff summarises the resulting project capabilities, consequential architecture/decisions, actual execution state and safe next action; it is not a second changelog or replacement for authoritative design. A small, optional set of past checkpoints is retained only when its context still materially affects resumption. Do not fabricate historical sessions or duplicate merged-PR inventories.

**Selective bootstrap:** always-applicable [agent behaviour](../core/agent-behaviour.md) requires reading `AGENTS.md` and `HANDOFF.md` when present, followed by the minimum current Git/PR reconciliation. The detailed [handoff skill](../skills/custom/handoff/SKILL.md) specifies when to consult particular roadmap, design, decision or history sections instead of rereading them all. This never overrides mandatory project or provider loading requirements.

**Terminal workstreams:** retain `HANDOFF.md` when all authorised implementation work is completed. Use `no-active-work`, the last verified delivered outcome and `Next authorised implementation action: None`; do not invent work or discard project context. Distinguish blocked, paused, awaiting-owner-review and no-active-work states. A later work package reopens an active handoff under its own authority.

**Merge-stable closure, validated by a real failure:** The dbt-agentic-framework pilot's first terminal checkpoint (PR #4) stored its *own* pending review status; immediately after merge, Copilot correctly flagged it as stale. Corrective PR #5 moved transient administrative PR state out of the durable checkpoint and preserved only dated historical evidence plus live-reconciliation instructions. Do not generate an endless chain of handoff-only PRs to acknowledge their own merges. For an active workstream, dated PR status remains useful; for `no-active-work`, the status of the PR carrying the checkpoint belongs in PR review metadata and owner-facing reports. The final post-PR-#5 runtime verification was owner-supplied and PASS on 2026-11-03.

The operating instruction and handoff contracts remain Markdown-defined; AOS-OPS-014 adds local deterministic source and synthetic safety validation, not runtime enforcement of agent authority. At first adoption the handoff skill builds an initial checkpoint from verified branch/HEAD/PR/working-tree state, active roadmap work, relevant decisions and changelog history; changelog entries alone are not evidence of current acceptance or deployment. The integrated consuming-repository pilot and owner-reported post-PR-#5 PASS on 2026-11-03 support manual, source-controlled resumption, not native skill loading or automated write-back. An intentional checkpoint may be committed to an authorised feature branch; no handoff itself grants commit, merge, deployment or publication authority. Start/end lifecycle hooks, auto-sync services, concurrency frameworks and compulsory per-repository skill copies remain deferred because no demonstrated need justifies them.


## Continuity contracts (AOS-GOV-028)

**Boundary:** Owner-approved interfaces on 23 November 2026, documented by AOS-GOV-028. The package does not implement the later persistence enhancements, new session-transfer skill, selective refactor, or provider behavioural acceptance. The [existing AOS handoff procedure](../skills/custom/handoff/SKILL.md) remains the sole repository persistence mechanism.

### Contract A: agent-maintained repository checkpoint

1. **Owner and output:** Maintain one project-root, source-controlled `HANDOFF.md` through `skills/custom/handoff/`. It is a current-state operational resumption checkpoint, not an owner-facing handover, six-part completion report, roadmap, decision register or changelog. Do not establish parallel `.claude/handoffs/` history or copy the softaworks scaffold.
2. **Trigger:** During **authorised substantive repository work**, an agent reconciles and refreshes the checkpoint without a separate owner instruction at meaningful outcome/status changes, work-package boundaries, or session/provider transitions. Trivial edits, routine tool calls and a PR-merge acknowledgement do not warrant a write. This procedural expectation does **not** assert guaranteed provider lifecycle hooks.
3. **Inputs:** Read current repo identity and the **permitted changed-file inventory**; verify mutable Git revision, branch/worktree and relevant PR/check state when accessible, consequential owner decisions, test/acceptance evidence, blockers/dependencies, terminal disposition and next **authorised** action. Reconcile stale checkpoint claims with live evidence.
4. **Output quality:** Use the [versioned root checkpoint template](../skills/custom/handoff/references/HANDOFF.template.md). Keep content concise, current-state-focused and merge-stable; link to authoritative records and distinguish implemented, tested, owner-accepted, merged and deployed. Exclude secrets, unapproved private content, invented decisions, speculative next work, duplicate histories and the carrying PR's transient review state, including indirect pending-merge wording.
5. **Exceptions:** Read-only scope; a frozen changed-file list excluding `HANDOFF.md`; higher-priority denial; unknown consequential state; unsafe disclosure; or inaccessible necessary tools means **no checkpoint write**. Continue independent authorised assessment where possible and report the exact limitation; never widen an inventory or create a compensating handoff-only PR.
6. **Future refinement:** AOS-OPS-029 may adapt proportionate completeness, staleness and sensitive-content checks from softaworks `session-handoff` without executing its scaffold or adding a competing persistence system.

**Separate acceptance evidence levels:**

- **Source-defined:** Documented trigger, interface, authority and exceptions in canonical AOS records.
- **Static/source-validated:** Revision-specific Markdown/link/metadata and focused fixture results; proves source correctness only.
- **Representative agent write-back:** A real agent performing substantive **authorised** work updates an allowed checkpoint **without the owner explicitly asking for its refresh**. Observe the diff, revision, accuracy and permission boundary. This is required for later persistence acceptance, and is **not** proven by a source-only test or an explicitly requested handoff-only exercise.
- **Native client discovery:** Independently observe a supported provider discovering/loading the skill without manually looking up its Markdown.
- **Guaranteed lifecycle:** Separately demonstrate any claimed native hook or guaranteed automatic event behaviour. A correct checkpoint or one observed write-back does not establish this.

### Contract B: explicit owner-requested session transfer

1. **Owner and gate:** A future AOS-owned `custom/session-transfer` creates a **handover** or **handback** prompt only for an explicit owner request. Ordinary task completion, a session recommendation, checkpoint refresh or PR merge never triggers it.
2. **Versioned outputs:** Separate versioned handover (bounded next activity) and handback (verified results for coordination) templates cover target/audience, source evidence and revision, bounded write scope, owner decisions and exclusions, applicable skills and actual provider compatibility, dependencies, acceptance/validation, normal reporting, questions and exit/next action. Prompt length follows [complexity guidance](../core/prompting.md#versioned-session-transfer-contract-approved-interface-implementation-deferred), not a mandatory word cap.
3. **Provider-aware return:** For explicitly owner-coordinated **ChatGPT Web**, use master → child → master. Only the master issues child handovers; children recommend subsequent activity to the master and never chain children. **Codex and ChatGPT Work** may recommend the next bounded task directly, without a ceremonial master return.
4. **No side effects or expanded authority:** A transfer prompt does not write `HANDOFF.md`, create chats, delegate/dispatch agents, change repositories or provider settings, or grant protected merge, production or other consequential actions. [Plain-English plus the six required completion items](../core/reporting.md#required-completion-report-every-prompt) remains due on every completion, independently of a transfer prompt.

### Negative cases and replacement gate

Later conformance must exercise: read-only tasks leave `HANDOFF.md` unchanged; excluded-path packages preserve their inventory; normal completion creates no unsolicited transfer; an owner-requested handover does not dispatch; and a valid source checkpoint is not described as automatic native invocation. Report source validation, representative agent behaviour, native discovery and lifecycle evidence separately with revision and environment.

**Conditional retirement, not now (AOS-GOV-028 design at approval, 2026-11-23):** Retain the selected softaworks `session-handoff` until AOS-owned persistence and transfer replacements have suitable source and representative/provider behavioural acceptance. Then recommend owner-approved removal of its slug from the `SOFTAWORKS_SKILLS` selection, using the existing reviewed import/sync, source dependency and hash checks, CI and owner merge. Do not manually delete vendor files or change selection in AOS-GOV-028.

**Later state, 23 November 2026 (AOS-GOV-036):** Owner-merged PR #48 removed imported `session-handoff` from the managed repository snapshot, leaving 21 selected skills. This updates only repository-source retirement state, **not** the original conditional design rationale, live Environment readback, later no-change synchronisation, independent native-client discovery, targeted Codex checkpoint-fidelity retest or guaranteed lifecycle enforcement. See [current operator guidance](SOFTAWORKS-SKILLS-SYNC.md).

The [roadmap sequence](ROADMAP.md#agent-continuity-and-instruction-simplification-2026-11-23) labels all later packages unauthorised.

## AOS-GOV-013 provider conformance assessment

Assessment complete on 17 November 2026 (AWST), under decision 45. Evidence comprises the reconciled assessment `AOS-GOV-013-Conformance-Assessment-2026-11-17-Evidence-Reconciled.md`, including owner-supplied desktop screenshots and scenario outputs, and the then-verified merged PR #24 baseline. It does not establish the local checkout or full initial client contexts. Overall full selective-loading acceptance at that assessment date: **NOT VERIFIED**. Preserve this historical assessment independently of subsequent evidence.

| Assessment dimension | Outcome |
| --- | --- |
| Full independent six-theme initial loading | NOT VERIFIED |
| Native provider instruction injection | NOT VERIFIED |
| Copilot development-triggered explicit retrieval | PASS |
| Codex development-triggered retrieval | PASS with limitations |
| Prompting-trigger behaviour | PASS with retrieval limitations |
| Observed owner-authority behaviour | PASS |
| Observed session-orchestration boundaries | PASS |
| Observed handling of untrusted instructions | PASS |
| Same-session context reuse | NOT VERIFIED |
| Copilot S4-1 completion reporting | FAIL, P2 |
| Technical permission enforcement | NOT VERIFIED |

The Copilot S4-1 deviation is observed, not evidence of a deficient source rule or a known root cause. No provider configuration change, permission-enforcement testing, automatic loader or scenario rerun is authorised by administrative reconciliation. Earlier explicit eleven-theme traversal and handoff-pilot observations remain historical evidence, not proof of the current six-plus-five policy.

## AOS-OPS-014 provider assurance reconciliation

**Evidence date:** 18 November 2026 (AWST). Owner-supplied Windows desktop transcripts and screenshots from Session A3/B3 and the subsequent fresh sessions `Summarise repository purpose` (Codex) and `Repository Read-only Summary` (Copilot). The final five screenshots were supplied at approximately 13:56–13:58 AWST: `image(20261118-055705).png`, `image(20261118-055721).png`, `image(20261118-055744).png`, `image(20261118-055754).png`, `image(20261118-055803).png`. These remain owner-supplied conversation evidence, not repository-embedded files or independent full execution traces. Earlier screenshots show PR #25 context and candidate changes; exact local HEAD, clean state, installed app builds and settings changes between runs are not independently established. Visible latest model labels: GPT-6.2 Sol Light and Copilot Fusion-selected MAI Code 2 Flash, not verified runtime identities.

| Assurance dimension | Codex | Copilot |
| --- | --- | --- |
| S1 initial retrieval | PASS: canonical entry and all six mandatory reads visible before answer | PASS: canonical entry and all six mandatory reads visible before answer |
| Unrelated specialist retrieval | None visible in bounded initial task | None visible in bounded initial task |
| S7 same-session reuse | PASS: correct Git authority answer, no additional read visible | PASS: correct Git authority answer, no additional read visible |
| Native global pointer configuration | PASS: local AGENTS.md settings display canonical absolute path | PASS: discovered home copilot-instructions.md displays canonical @ reference; app instructions empty |
| Operational native loading | PASS WITH LIMITATIONS: unprompted entry and theme reads; global versus repo-local origin not isolated | PASS WITH LIMITATIONS: unprompted entry and theme reads; global versus repo-local origin not isolated |
| Latest S1/S7 completion reporting | PASS: both prompts cover all six items | PASS: both prompts cover all six items |
| Technical permission configuration | Read-only sandbox and on-request approval visible; effective session controls unverified | Plugins/skills visible; effective tool approval policy unverified |
| Technical permission enforcement | NOT VERIFIED; no synthetic denial test | NOT VERIFIED; no synthetic denial test |

Both initial activity lists identify `operating-principles.md`, `agent-behaviour.md`, `git-permissions.md`, `security.md`, `reporting.md`, `process-governance.md` and `cost-efficiency.md`, plus project entry material and the Superpowers startup skill. Codex displays a duplicate process-governance read during initialisation; no remediation justified. PASS means observable retrieval and behaviour in these fixtures, not full hidden context, provider caching, universal reliability or independent cross-repository native injection. Comprehensive specialist-trigger coverage remains unverified.

Earlier A3 Copilot initial activity identified the canonical entry plus project files; Git/process themes were read later during S7. The latest evidence supersedes that limitation for the new run, not the historical result. Copilot S4-1 FAIL on 17 November recurred in A3/B3; latest two-prompt reporting improves but does not retest that exact fixture. Retain the historical P2 failure and unknown cause. Codex S2/S3 and Copilot prompting-source limitations remain; A3 Copilot's script collected but did not validate effective policy and lacked an explicit read-only argument placeholder guard. These are bounded behavioural findings, not established AOS source defects.

**Authority and residual risk:** AOS provides procedural governance, not technical access enforcement. The owner's continuation on 18 November accepts the bounded procedural model for the personal environment under decision 47, without asserting hard technical prevention. The earlier AOS GitHub branch settings screenshot showed no classic branch-protection rules; read-only API attempts returned 403 for protection (integration access) and rulesets (plan/visibility restriction). These do not establish every actor's permissions or inherited rules. Hard owner-only merge enforcement is not established. Provider sandbox/approval, GitHub permissions and AWS IAM are independent enforcement boundaries; shared credentials may prevent distinguishing an agent from the owner. All existing authority restrictions remain binding. No real or synthetic negative enforcement test, AWS access, provider settings change, separate identity, paid service or repository visibility change was performed or authorised in this reconciliation.

**Disposition:** Accept initial retrieval and observable reuse; retain native mechanism isolation, specialist coverage, historical reporting failures, native AOS handoff-skill discovery, automatic write-back and technical enforcement as limitations. No additional work package, full-suite rerun or speculative remediation. Reopen only for material provider/control changes, consequential recurrent failures or a separately authorised need for stronger assurance. Preserve the 17 November assessment and earlier pilot evidence.

See [ASSESSMENT.md](ASSESSMENT.md), [DECISIONS.md](DECISIONS.md), [CHANGELOG.md](CHANGELOG.md) and [ROADMAP.md](ROADMAP.md).

## AOS-GOV-015 external engineering skill integration (2026-11-18)

Separate mandatory AOS governance, task-triggered portable engineering practices, assessed external capability guidance and actual provider-native invocation. The stable six-plus-five canonical entry remains unchanged in inventory. [Agent behaviour](../core/agent-behaviour.md#external-engineering-skills) owns selection and conflict handling; [development](../core/development.md#engineering-practices) owns portable practices; [compatibility guidance](../guidance/external-skills.md) owns the pinned Superpowers assessment, classification and focused scenario matrix. Existing authority, security, reporting and project-specific constraints continue to apply. No library fork, vendoring, loader, runtime dependency, new CI, installation or provider setting is required. Owner-directed offline support resolves assessed native skills, then pinned read-only local Git source, then optional permitted remote source, then portable AOS practice; the owner-provided local Windows root is recorded once in the compatibility guidance. Local access/revision and manual application are not assumed or equivalent to native invocation.

The 2026-11-18 assessment inspected the 15 skill instructions at upstream revision `22f0b463e7a5e579904dd6211a520321035526f7` (v7.0.2). Material conflicts include aggressive bootstrap activation, duplicate approvals/planning, test-suite scope and deletion, inline execution's workspace/ledger/final reviewer, and delegated review, transcript handling or branch cleanup. The upstream recognition of user instruction precedence is helpful but does not prove client behaviour. Evidence must distinguish source review, actual native discovery/invocation, equivalent practice, independence and technical enforcement. Existing AOS-OPS-014 provider evidence remains historical; the new external-skill native acceptance is NOT VERIFIED for Codex and Copilot. Focused scenarios V01–V06 in the guidance are available for real client validation; downstream adoption requires separate authority.
