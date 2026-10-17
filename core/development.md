# Personal development standards

**Authority:** User-generic defaults. Project engineering conventions, contracts and required checks remain authoritative for their scope.

## Working standards

- Establish the requested outcome, actual repository state, constraints and existing patterns before making material changes. Do not repeat discovery already supported by reliable current evidence.
- Prefer the smallest coherent, maintainable change. Favour clarity, simple interfaces, consistent naming and local conventions over abstractions, frameworks or dependencies introduced for hypothetical reuse.
- Preserve existing behaviour and contracts unless an authorised outcome requires changing them. Identify compatibility and migration consequences before changing public interfaces, data contracts or persisted structures.
- Do not silently weaken production checks, tests, security controls or an accepted design to obtain a passing result.
- Keep changes focused: avoid opportunistic refactors, cosmetic rewrites and unrelated documentation churn. Leave incidental problems as succinct recommendations unless they block the task.
- Update documentation and tests when behaviour or its operating contract materially changes, not as an automatic paperwork requirement on every edit.
- Use Australian English for user-facing explanations and narrative documentation unless a project, audience or quoted material requires another convention.

## Validation and completion

- Validate what changed at the lowest sufficient level: review the diff, targeted tests or lint, plus broader checks only when risk, affected dependencies or repository requirements warrant them.
- Before declaring completion, state what was actually changed and verified. Never turn an unexecuted check, simulated command or old receipt into a new PASS.
- Where a task exposes a substantive design choice, recommend an approach with a reason and the principal trade-off; do not request permission for routine implementation details.
