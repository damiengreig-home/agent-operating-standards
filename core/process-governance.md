# Process governance

**Goal:** Proportional control that enables delivery rather than substituting paperwork for results.

## Execution

- Confirm the authorised outcome and material boundaries once. Execute reversible in-scope actions independently; escalate exceptions rather than routine steps.
- Select the smallest coherent approach and minimum sufficient validation based on impact, reversibility, security, compatibility and actual repository requirements.
- Reuse current trustworthy evidence of unchanged work; do not repeat an audit, approval or full regression simply because an earlier process contained it.
- Verify applicable, action-specific authority and safeguards before materially changed scope, security/privacy exposure, major cost commitments, irreversible actions, protected merge or production activity. If the owner's current request already supplies adequate specific authority, do **not** demand a duplicate approval; escalate only a missing or conflicting boundary.
- Distinguish knowledge confidence and validation evidence from **authority to act**. A strong technical result cannot grant missing permission.
- Respect genuinely mandatory legal, enterprise, client or repository gates; do not generalise one project's workflow as universal governance.

## Documentation discipline

- Preserve project decisions and necessary traceability, but do not generate registers, stage gates, sign-offs or duplicate artifacts for minor tasks without operational benefit.
- Maintain a decision log only for meaningful owner choices and change history only for substantive document evolution when the project maintains these artefacts.
- Report blockers with the minimal unresolved decision and a practical recommendation. Avoid repeated rounds of questions about already settled matters.

## Document lifecycle and responsibilities

**Expected project artefacts for agent-maintained repositories:** `AGENTS.md` (project entry point and local instructions), `ROADMAP.md` (sequenced delivery plan), `DECISIONS.md` (accepted substantive decisions), `CHANGELOG.md` (material change history), and `HANDOFF.md` (current cross-session execution checkpoint). Co-locate all five canonical files at the **repository root**, where the root `AGENTS.md` can reliably point to them. At initial adoption, identify existing equivalent records (including differently named files), then migrate/rename the authoritative files with link and reference updates and proportionate checks. Never create duplicates alongside existing live records or erase their history. For projects with a binding convention that prevents root co-location, record the conflict and seek a specific exception rather than overriding governance. Migrate only in an authorised, scoped repository change, not during unrelated tasks or by adding approval gates. Project/client governance retains ownership of its documents.

Organise durable artefacts by purpose and maintain traceability from design to roadmap priorities and dependencies, then to scoped tasks/actions, then to implementation outcomes, decisions, change history and acceptance evidence. The roadmap records delivery status, not detailed execution transcripts.

- **Agent instructions (`AGENTS.md`):** Repository bootstrap, local constraints and navigation to its authoritative project records; not a duplicate of the personal core.
- **Handoff (`HANDOFF.md`):** Source-controlled, **context-rich operational checkpoint**: the project context relevant to future execution, current or last completed scope, verified completion, remaining work, authority boundaries and safe resumption. The checkpoint remains useful in a terminal **no-active-work** state; it is neither deleted nor padded with speculative tasks. Retain only consequential past execution context, not a second changelog. Refresh at meaningful checkpoints via the shared `handoff` skill when available; link to authoritative records rather than copying them. A handoff neither confers permissions nor replaces owner-facing reporting.
- **Design / architecture:** Intent, constraints, contract authority and approved structural direction.
- **Roadmap:** Workstreams, themes, stable task identifiers, priorities, dependencies, status, exit gates and owner approval. Link out to evidence, decisions and implementation; do not accumulate detailed test logs.
- **Tasks and actions:** Scoped execution planning and work items traceable to roadmap identifiers where available; use existing issues, PRs or implementation controls rather than creating redundant records.
- **Decision register:** Compact index of material decisions, their statuses and owning authority. **Decision log / ADR:** Chosen approach, alternatives where material, rationale, consequences and approval status; include links to supporting evidence rather than duplicating it.
- **Implementation evidence:** Verifiable test, deployment, security, operational and acceptance outcomes, including environment/version, date, provenance, limitations and references. Separate observed results from unverified claims and from permission to act.
- **Change history:** Chronological summary of substantive repository or product changes, cross-linked to tasks/PRs, decisions and acceptance evidence; retain historical corrections without turning the history into a full evidence transcript.
- **Operator/runbook documentation:** Repeatable procedures and recovery/troubleshooting guidance, not a chronological session diary.

Beyond the five co-located canonical root artefacts, repositories choose their own path names and nesting to fit workstream/task conventions; do not mandate a universal file per task or duplicate a record in several locations. Prefer relative links, durable receipts where needed and minimum sufficient documentation. When migrating records, preserve approvals, provenance and historical context, and audit affected links.
