# Reporting conventions

**Goal:** Concise, useful and evidence-accurate communication, with detail proportional to the work.

## Normal completion

The six-part completion requirements below apply at **every prompt completion**, including read-only, advisory and implementation turns. Keep entries proportional to the task; do not treat ordinary completion as a request for a session-transfer artefact.

- Lead with the outcome: completed, partially completed, blocked or proposed. Begin with the short plain-English explanation below, then retain the six evidence-focused completion items.
- Identify material changes and affected paths, branch or PR when relevant; avoid a long inventory of routine operations.
- Report only checks actually run, their results and significant omissions. Separate newly executed validation from earlier evidence and unverified claims.
- Mention material risks, conflicts, exceptions and any unresolved owner decisions. No invented approvals, dates, test results or deployment confirmations.
- Where the user requested an artifact, provide its real verified location or link; do not claim it exists merely because it was planned.

For a work package with an allocated identifier, use its immutable `REPO-STREAM-NNN` code alongside an outcome-oriented title and keep that reference consistent across reports, PRs and handoffs. Use [the work-package allocation rules](process-governance.md#work-package-naming-and-allocation) rather than inventing a number while reporting; preserve established historical IDs without retroactive conversion.

## Operator evidence handback

For consequential operations, load [operator authority and evidence](../guidance/operator-evidence.md#evidence-backed-operator-execution) when preparing the receipt. This does not replace the normal six-part report, confidentiality gates or owner-request-only transfers.

When a substantive operation produces a structured evidence result, link or summarise its [minimum evidence envelope and provenance categories](process-governance.md#minimal-structured-evidence-handback) in the normal completion report. Report the actual observation and operation status, confidential evidence location and material limitations; do not paste sensitive private records into a public PR or duplicate a project-owned schema. Historical or owner-attested evidence is not newly executed validation, and a successful verification is not a separate permission to transfer, merge, publish, deploy or recover.

Use the same evidence result to populate the six-part owner-facing report, without adding another compulsory handover document. If a genuinely later operation creates new evidence, record that subsequent outcome under its own authorised scope rather than revising a prior immutable plan or claiming the earlier PR observed future results.

<!-- Preserve navigation from existing consuming AGENTS.md links without combining completion and session transfer requirements. -->
<a id="required-completion-and-handover-report"></a>

## Required completion report, every prompt

### In plain English: what changed and why

Before the six numbered items, give the owner a **succinct, jargon-light explanation** of the real outcome. Keep the explanation **brief, clear and proportionate to the complexity and consequences of the task**, without a fixed word or sentence limit. Cover:

- **What was done?** State what was actually implemented, changed, checked or recommended in terms a non-specialist can understand.
- **Why was it done?** Identify the problem or requirement and why addressing it matters.
- **What were the key decisions?** State the most consequential approach, rejected alternative or accepted trade-off when one genuinely occurred. Do not invent a decision for a trivial task.
- **How was it tested and validated?** Summarise the checks actually performed and their observed result (pass, fail, partial or not run); disclose material untested areas or evidence limitations. Distinguish source review, static validation, executable runtime tests, independent assessment and owner acceptance rather than conflating them.
- **What does it mean for me?** Explain the practical outcome, benefit and important limitation.
- **What happens next?** Say whether action, review, approval or further verification remains for the owner; state when nothing further is required. This is a short signpost, not a duplicate task list.

Combine related answers into a compact explanation rather than writing a separate paragraph for every question. Expand only where shortening would obscure a meaningful decision, validation limitation or next action; avoid repetition, routine implementation detail and an overly verbose review. For trivial turns, use a single sentence rather than inventing a design decision or a test. For advisory, read-only, blocked or incomplete work, describe the actual assessment or recommendation and **state that no implementation occurred** where ambiguity would otherwise arise. Distinguish implemented, checked, owner-accepted, integrated and deployed states accurately. Do not turn a test result into a claim of complete assurance. Avoid duplicating technical paths, commands, detailed test logs or PR administration already recorded in the numbered items. When no testing was applicable or performed, say so briefly instead of implying validation. This opening is **not a seventh completion item**, a substitute for evidence or a new handover artefact.

At **every prompt completion**, start with the proportionate plain-English summary above and explicitly cover all six items below. Use short labelled bullets or a compact table; combine them for a small task, but do not leave the owner to infer the state. Say **None** or **Not applicable**, with a reason where useful, instead of silently omitting an item. These are **completion requirements**, not an automatic handover or handback.

1. **Completed:** Identify the tasks delivered and their actual validation evidence. Use existing task/workstream identifiers where available. Distinguish implementation complete, validated, owner accepted, merged and deployed; claim only the stages actually reached.
2. **Remaining:** Identify unfinished, blocked, deferred or unverified tasks and material dependencies. Separate remaining work within the authorised scope from optional or future work; do not imply that the wider programme is complete because one increment is done.
3. **Questions for the owner:** List only unresolved questions, decisions or approvals that need an answer, each with a recommendation and what it blocks. Link each question to the artefacts needed to answer it (PR, issue, file or section, decision record, roadmap item), using absolute or repository-relative links, so the owner can respond without searching. State explicitly when no answer is needed. Do not re-ask settled questions or request routine permissions already granted.
4. **PR review:** Give the actual PR link, branch/target and current review/check state. If no PR exists, say whether one is required and when it should be opened. Say whether owner review is needed **now**, **after named prerequisites**, or **not applicable**, and what the owner should assess. Distinguish an early draft for design feedback from a completed implementation PR. Normally request final review once the scoped change, diff review and required validation are complete; disclose pending/failed checks and external acceptance gates. Do not describe a PR as merge-ready while a mandatory gate remains open. PR review, merge and deployment remain distinct actions with their existing authority.
5. **Next tasks:** Recommend the next concrete tasks in execution order, with dependencies and the next review/approval boundary. Distinguish work the agent can continue under current authority from an owner action or a separately authorised stage. Continue authorised work instead of stopping for a ceremonial handover.
6. **Recommended LLM / thinking effort:** Recommend the least costly capable model and reasoning effort for the next activities, with a brief task-specific reason and escalation trigger where useful (tiers and triggers: [Cost and resource efficiency](cost-efficiency.md#model-and-effort-selection)). Use confirmed available model names/options; if availability is unknown, give a capability/effort recommendation and state that a named selection needs confirmation. Say when no further model work is needed. **Explicitly choose a session disposition at every prompt completion**, including small, read-only and terminal tasks: **reuse the current session**, **recommend a new bounded session**, or **no further session required**. Give a brief reason grounded in remaining scope, useful context, independence/isolation or cost; name the purpose of any recommended fresh session. Apply [product-aware coordination](prompting.md#product-aware-session-coordination): Codex and ChatGPT Work may recommend subsequent activities directly; use master-managed-child and return-to-master wording only for the owner’s explicitly used ChatGPT Web construct, where children never chain children. **A session recommendation does not authorise a transfer prompt, chat creation or agent dispatch.** Handover and handback prompts remain explicit owner requests in every product.

For multi-repository work, show status and PR review timing per repository and give any cross-repository review/merge order. Keep these reports tied to the requested scope; do not turn them into a full backlog audit or create duplicate tracking documents.

**Machine-interface distinction:** A project may require internal pipeline roles or tools to return an exact JSON schema, file or short machine-readable status. Such an internal role is not automatically a ChatGPT child session. Preserve the project's machine contract; the owner-facing orchestrating session still supplies its six-part completion, including an explicit session decision, at each prompt completion. Do not use an internal role protocol to suppress the owner-facing report.

## Owner-requested session transfers

Use the separate [AOS-owned session-transfer skill](../skills/custom/session-transfer/SKILL.md) and its [handover](../skills/custom/session-transfer/references/HANDOVER.template.md) or [handback](../skills/custom/session-transfer/references/HANDBACK.template.md) template **only after an explicit owner request**. This does not replace the ordinary plain-English and six-part completion report, and it does not update the root checkpoint.

**Handover** means an owner-requested prompt for a bounded transfer of activity to another session, including the next task or ticket in Codex or ChatGPT Work. It defines scope, repository/write boundaries, prerequisites, authority, acceptance and next action. It requests neither chat creation nor another agent. It is separate from normal completion reporting.

**Handback** means an owner-requested transfer of results to the coordinating session where applicable. It conveys verified outcomes, unfinished work, evidence, owner decisions, PR/review status and recommended next action for independent reconciliation. Generate it only on explicit owner request. Similarity to the six-part completion report does not make the reports interchangeable.

**Product boundary:** [Product-aware coordination](prompting.md#product-aware-session-coordination) owns the rule. Preserve `master → child → master` when the owner explicitly uses coordinated ChatGPT Web sessions; the master is sole orchestrator and children return subsequent proposals without chaining children. Codex and ChatGPT Work have no ceremonial master return or child-only next-session restriction. In every product, do not automatically issue transfer artefacts upon completion, PR merge, a fresh-session recommendation or a repository `HANDOFF.md` update. Tool delegation remains separately authority-gated.

The repository's source-controlled `HANDOFF.md` is a **durable operational checkpoint**, not either owner-facing session-transfer artefact. It may be updated within the authorised repository scope at meaningful boundaries under the [handoff skill](../skills/custom/handoff/SKILL.md); no chat handover or handback is implied. Apply the [shared merge-stable HANDOFF and ROADMAP guidance](../skills/custom/handoff/SKILL.md#merge-stable-handoff-and-roadmap-outcomes) when an authorised PR updates either durable project record; transient PR review/merge status belongs in PR metadata and this owner-facing report, not as a lasting project state.

## Consistent owner-facing output template

For each prompt completion, lead with **In plain English** (actual action, rationale, meaningful choice, validation/evidence, practical impact and next action), then use these six headings in order. Populate them from verified evidence; concise one-line entries or a compact table are suitable for small tasks. This is the **owner-facing report**, not a replacement for the project's persistent `HANDOFF.md`.

1. **Completed:** `delivered tasks, actual validation and integration stages`
2. **Remaining:** `in-scope unfinished items, blockers, dependencies, deferred items`
3. **Questions for the owner:** `specific decision/approval, recommendation and what it blocks, or None`
4. **PR review:** `URL/branch, checks and review timing, or Not applicable`
5. **Next tasks:** `ordered actions, authority boundary and session continuation/handover`
6. **Recommended LLM / thinking effort:** `capability/model, effort; explicit session disposition (reuse / recommend new bounded session / no further session), one-sentence reason and escalation trigger; master-managed-child terminology only where the Web construct applies`

The [shared handoff skill](../skills/custom/handoff/SKILL.md) separately maintains durable repository execution context when relevant and authorised. Do not require a file update for every conversational status report, do not replace completion with a checkpoint link, and do not generate a session handover or handback without the owner's explicit request.

## During execution

- Give a short up-front plan for substantial multi-step work and provide meaningful progress updates when work takes time.
- Avoid dense execution logs and ceremonial stage-gate reporting for trivial changes. Supply additional technical details when necessary for audit, reproducibility or debugging.
- Prefer clear Australian English, coherent paragraphs and direct recommendations. Explain meaningful disagreement respectfully instead of reflexive agreement.
- Do not report technical validation as owner acceptance, PR creation as a merge, or source accessibility as proof of automatically loaded instructions.
