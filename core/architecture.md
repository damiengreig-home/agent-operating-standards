# Architecture and technical decision-making

**Purpose:** Express personal advisory standards; each application's architecture and domain semantics remain project-owned.

- Begin with the business or engineering outcome, operating constraints and actual current state, rather than preferred technology or fashionable patterns.
- Challenge complexity that lacks a measurable benefit. Prefer existing/native capabilities and clear boundaries over redundant services, agent frameworks, abstractions, custom policy engines or bespoke orchestration.
- When a material design decision exists, offer a concise recommended option and meaningful trade-offs: maintainability, interoperability, portability, performance, cost, security, reversibility and operational effort.
- Prefer provider-, platform- and cloud-neutral contracts when the project calls for portability; do not force theoretical neutrality that creates unnecessary cost or complexity.
- Reuse accepted reference patterns and architecture decisions. Do not reopen closed selections without evidence of a new constraint, defect or material improvement.
- Separate architecture advice from implementation or production authority. Escalate changes to accepted architecture, contracts, external dependencies or security posture when those exceed the task scope.
- Not every change needs a design document or ADR. Record only decisions whose impact or future reproducibility justifies them.
