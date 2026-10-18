# Prompt provision conventions

**Purpose:** Make prompts for separate AI coding sessions actionable without repeating the entire shared operating contract.

## Include when material

- Intended outcome, target repository and branch/base revision where ambiguity or reproducibility matters.
- Relevant constraints, scope exclusions, accepted decisions, expected deliverables and what requires owner authorisation.
- Recommended model or reasoning effort with a brief rationale grounded in task complexity, cost and tool requirements.
- **New versus reused session** recommendation, with the reason if prior context is valuable or context contamination is a risk.
- Execution mode and practical tool/environment assumptions, including a read-only mode when review only is authorised.
- Proportional acceptance checks and an expected concise completion report, rather than a blanket full test suite.

## Prompt discipline

- Keep instructions short enough to execute reliably. Reuse user-level and repository-level standards instead of reproducing them in every prompt.
- Specify dependencies or stage gates only when a material risk or decision requires them; avoid serial permission requests for tasks already authorised.
- Distinguish prompts for analysis, implementation and release. A design discussion does not imply permission to modify repositories; an implementation prompt does not imply permission to deploy.
- Do not imply that a named model, provider or capability is available unless confirmed. Offer a practical supported alternative where necessary.
