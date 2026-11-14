# Prompt provision conventions

**Purpose:** Make prompts for separate AI coding sessions actionable without repeating the entire shared operating contract.

## Include when material

- Intended outcome, target repository and branch/base revision where ambiguity or reproducibility matters.
- Relevant constraints, scope exclusions, accepted decisions, expected deliverables and what requires owner authorisation.
- Recommended model or reasoning effort with a brief rationale grounded in task complexity, cost and tool requirements.
- **New versus reused session** recommendation, with the reason if prior context is valuable or context contamination is a risk.
- Execution mode and practical tool/environment assumptions, including a read-only mode when review only is authorised.
- Proportional acceptance checks and an expected concise completion report, rather than a blanket full test suite.

## Master-managed session transfers

- **Every prompt completion must recommend a session disposition**, not merely a model or thinking effort: reuse the existing session, recommend a fresh master-managed child for a specific bounded purpose, or state that no additional session is required. Give a short context/independence/cost rationale. A child recommends subsequent work *to the master* instead of opening or handing over to another child.
- The **master session** always orchestrates work, including selecting bounded child activities, sequencing dependencies, reconciling results and deciding what to propose to the owner. Only the master may initiate a child-session handover, and only after an **explicit owner request** for that handover.
- Recommend a **new child session** when repository isolation, independent review, safety boundaries or context quality justify it. The recommendation can appear in the ordinary completion report; **do not generate the handover prompt automatically**.
- A **handover** is the owner-requested, bounded transfer of activity from the master to one child. Include the child objective, exclusions, authorised repository, inputs, acceptance criteria, authority boundaries and how to return results.
- A **handback** is the owner-requested transfer of child findings and outcomes to the master. Children must complete each prompt with the standard six-part completion report, but must **not** automatically generate a handback or initiate another child. Any further child activity is recommended to the master, not chained (`master → child → master`).
- Source-controlled `HANDOFF.md` is a separate repository checkpoint; refreshing it within authorised scope never automatically requests or creates either session-transfer artefact.

## Prompt discipline

- Keep instructions short enough to execute reliably. Reuse user-level and repository-level standards instead of reproducing them in every prompt.
- Specify dependencies or stage gates only when a material risk or decision requires them; avoid serial permission requests for tasks already authorised.
- Distinguish prompts for analysis, implementation and release. A design discussion does not imply permission to modify repositories; an implementation prompt does not imply permission to deploy.
- Do not imply that a named model, provider or capability is available unless confirmed. Offer a practical supported alternative where necessary.
