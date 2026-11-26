# Prompt provision conventions

**Purpose:** Make prompts for separate AI coding sessions actionable without repeating the entire shared operating contract.

## Include when material

- Intended outcome, target repository and branch/base revision where ambiguity or reproducibility matters.
- Relevant constraints, scope exclusions, accepted decisions, expected deliverables and what requires owner authorisation.
- Recommended model or reasoning effort with a brief rationale grounded in task complexity, cost and tool requirements.
- **New versus reused session** recommendation, with the reason if prior context is valuable or context contamination is a risk.
- Execution mode and practical tool/environment assumptions, including a read-only mode when review only is authorised.
- Proportional acceptance checks and an expected concise completion report, rather than a blanket full test suite.

## Product-aware session coordination

- **Every prompt completion must recommend a session disposition:** reuse the current session, recommend a new bounded session, or no further session required. Give a short context, independence or cost reason. A recommendation does not create a chat or dispatch an agent.
- **Codex and ChatGPT Work:** complete authorised scope and recommend the next bounded activity directly. No ceremonial return to a master or child-only next-session restriction applies. A request for a handover prompt to begin the next task or ticket requests the prompt only, not chat creation or agent dispatch.
- **ChatGPT Web:** preserve the owner’s explicitly used `master → child → master` construct. The master coordinates bounded children, sequences dependencies and reconciles results. Only the master initiates an owner-requested child handover; a child recommends further work to the master and never chains another child.
- In every product, generate an owner-facing **handover or handback only on explicit owner request**. Include the bounded objective or result, exclusions, repository/write boundary, inputs/evidence, acceptance, authority and next action. Use master/child and return-path language only where the Web construct applies.
- Source-controlled `HANDOFF.md` is a separate repository checkpoint; refreshing it within authorised scope never requests or creates a transfer prompt.
- **Tool delegation is separate:** these session rules grant no automatic subagents, reviewer fan-out, worktrees, additional writable repositories, protected merges or production action. Apply [feature-branch-only execution](git-permissions.md#feature-branch-only-execution); do not propose additional worktrees in session plans or transfers. Explicit authority and actual provider/project restrictions remain binding; a skill or handover request cannot expand them.

<!-- Preserve existing links while scoping the former universal construct. -->
<a id="master-managed-session-transfers"></a>

The former universal master-managed transfer rule is superseded by the product-aware rule above; its topology remains applicable to owner-coordinated ChatGPT Web sessions.

## Prompt discipline

- Keep instructions short enough to execute reliably. Reuse user-level and repository-level standards instead of reproducing them in every prompt.
- Specify dependencies or stage gates only when a material risk or decision requires them; avoid serial permission requests for tasks already authorised.
- Distinguish prompts for analysis, implementation and release. A design discussion does not imply permission to modify repositories; an implementation prompt does not imply permission to deploy.
- Do not imply that a named model, provider or capability is available unless confirmed. Offer a practical supported alternative where necessary.

<a id="versioned-session-transfer-contract-approved-interface-implementation-deferred"></a>

## Versioned session-transfer contract (owner-requested skill)

The AOS-owned [custom/session-transfer](../skills/custom/session-transfer/SKILL.md) skill supplies separately versioned [handover](../skills/custom/session-transfer/references/HANDOVER.template.md) and [handback](../skills/custom/session-transfer/references/HANDBACK.template.md) content **only upon an explicit owner request**. Prompts identify scope, source revision, writable repository/paths, applicable skills and compatibility, exclusions and authority, evidence/prerequisites, acceptance and validation, reporting and the correct product-specific exit path. Complexity determines detail, not a hard length rule: approximately 400–700 words for a small isolated task, 700–1,200 for normal engineering, 1,200–1,800 for consequential governance/architecture and longer when safety/completeness warrants it. These are non-binding guides.

The [approved interface and negative cases](../docs/DESIGN.md#continuity-contracts-aos-gov-028) govern this source-level skill. Neither templates nor frontmatter demonstrate native provider discovery, create a chat, dispatch an agent, modify `HANDOFF.md` or grant consequential authority.
