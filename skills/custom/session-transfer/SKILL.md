---
name: session-transfer
description: Use only when the owner explicitly requests a handover prompt for a bounded next task or a handback prompt of verified outcomes to another session. Never trigger on ordinary completion, a checkpoint refresh or a session recommendation.
---

# Owner-requested session transfer

**Purpose:** Produce one owner-facing transfer **document**, not a repository checkpoint, permission grant or automated action. Follow the [approved Contract B](../../../docs/DESIGN.md#continuity-contracts-aos-gov-028), [product-aware coordination](../../../core/prompting.md#product-aware-session-coordination) and the ordinary [six-part completion rule](../../../core/reporting.md#required-completion-report-every-prompt).

## Trigger and direction

- **Handover:** The owner directly asks to generate, write or revise a handover for a specific next task/session. Use [HANDOVER template](references/HANDOVER.template.md) version 1.0. This is a proposed future bounded assignment, not evidence it has started or authority to execute it.
- **Handback:** The owner directly asks to generate, write or revise a session/master handback. Use [HANDBACK template](references/HANDBACK.template.md) version 1.0. This reports verified completed outcomes and outstanding gates, not an instruction to commence another package.
- **No request, no transfer:** Ordinary task completion, a next-session recommendation, an owner-approved PR merge, an updated root `HANDOFF.md` checkpoint or a reference to future roadmap work does **not** count as an explicit owner request. If the wording does not actually request a transfer artefact, give only the normal completion/reporting response.
- A requested revision of an existing transfer is an explicit request for that artefact, but does not renew or expand implementation authority. Do not generate both transfer types unless the owner explicitly requests both.

## Evidence-first procedure

1. Identify the request, product and intended recipient, repository, work-package identity and **actual authority**. Read relevant AOS/project instructions and the current checkpoint only as context; verify material mutable evidence from the appropriate authoritative source where accessible. Do not infer a new allocation from a proposed roadmap row or a filename.
2. Select **one** independently versioned template. Populate every required authority, skill, evidence, acceptance and next-step field, using `None` or `Not verified` where accurate. Separate owner-attested facts, observed Git/CI evidence, proposals and unresolved questions. Do not invent dates, model availability, PR status, approval or test results.
3. For applicable skills, name the exact skill/source and whether it was natively discovered, manually read/applied, unavailable or not assessed. A source link or frontmatter does not demonstrate native invocation or tool enforcement. Confirm actual provider compatibility or mark it unverified.
4. Scale narrative depth to risk and complexity: approximately **400–700 words** for an isolated task, **700–1,200** for ordinary engineering, **1,200–1,800** for consequential architecture/governance; longer if safety or completeness needs it. These are editorial guides, **not** a hard validation gate. Never drop repository/write boundaries, skills, acceptance or evidence to meet a target.
5. Refer to the live design, roadmap, decisions, specifications, tests and PRs instead of reprinting AOS operating standards or the full project history. Check the proposed prompt for executable prerequisites, correct references, contradictory authority and explicit exclusions; separate actual validated outcomes from expected future tests.
6. Deliver **content only** to the owner. Never create a chat, dispatch another agent/reviewer, run the next task, update a repository or alter provider configuration as a transfer side effect. A handover may describe a future authorised action only when the owner's existing scope genuinely authorises it; otherwise mark the decision gate.

## Product and ownership boundaries

For **owner-coordinated ChatGPT Web**, only the coordinating master issues a requested child handover; a child may return a requested handback to the master and otherwise recommends future work in normal reporting. Do not chain children. For **Codex or ChatGPT Work**, a requested transfer can enable direct continuation to a next bounded activity; do not impose a ceremonial master/child lifecycle. These differences do not grant subagents, extra writable repositories, merges or production actions.

The root `HANDOFF.md` is exclusively maintained through [custom/handoff](../handoff/SKILL.md) at **authorised substantive repository milestones**; this skill never edits it. Continue the independent plain-English and six-part completion report even when a transfer is requested. Imported softaworks `session-handoff` is **absent** from the owner-merged 21-skill managed snapshot ([PR #48](https://github.com/damiengreig-home/agent-operating-standards/pull/48), 23 November 2026). Repository-source retirement does **not** verify the live Environment variable, a later no-change sync, independent native-client discovery, targeted checkpoint-fidelity retest or lifecycle enforcement; retain those as separate acceptance boundaries.

## Representative request and non-request cases

| Input scenario | Skill response and limit |
| --- | --- |
| Owner: “Generate the next child handover for AOS-GOV-031.” | Produce only a bounded handover after reconciling actual allocation and authority; do not create a child or start 031. |
| Owner: “Generate master-session handback.” | Produce only a sourced handback reflecting actual checks, limitations and owner decisions. |
| “Task completed; recommend the next session.” | Normal six-part completion/report; no transfer prompt. |
| Root checkpoint is refreshed, or a PR merges. | No transfer prompt unless the owner separately asks for one. |
| Read-only assessment, or restricted changed-file inventory. | A requested transfer may describe the boundary; it never widens write authority or modifies `HANDOFF.md`. |

**Evidence categories:** source inspection, synthetic/static fixtures, representative observed prompting, independent native skill discovery, and guaranteed lifecycle hooks are distinct. The source and tests here cannot claim automatic client invocation, runtime compliance or independent review.
