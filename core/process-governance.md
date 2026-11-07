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

## Work-package naming and allocation

For **newly defined, repository-owned work packages**, use `REPO-STREAM-NNN` as a stable identifier and pair it with a concise outcome-oriented title: `SDW-SC-014 | Integrate governed site-content modules` (illustrative, not an allocation). A work package is a bounded outcome, not every task, GitHub issue, branch or PR. Repository-specific contracts and existing identifiers remain valid.

- **`REPO`:** Uppercase initials from each hyphen-separated word of the canonical repository name, for example `agent-operating-standards` → `AOS`, `signal-distilled-website` → `SDW`, and `dbt-agentic-framework` → `DAF`. If initials collide or are materially ambiguous, choose and document one distinct override in that repository's existing authoritative planning source; do not change previously assigned IDs.
- **`STREAM`:** A short uppercase workstream abbreviation, normally two to four letters, for example `GOV`, `SC` or `PIL`. Define its meaning in the repository's existing roadmap or work tracker. Do not impose a central taxonomy across unrelated projects.
- **`NNN`:** One repository-wide increasing sequence across **all** workstreams, starting at `001` and zero-padded to at least three digits. Never reset it per stream or reuse gaps, cancelled packages or retired IDs. Continue to `1000` and beyond if required rather than wrap or recycle.

**Allocate once at definition:** Consult the repository's **single existing authoritative** roadmap or work tracker, plus relevant pending allocations and concurrent work, before reserving the next unused sequence number. Record the ID, workstream meaning and intended outcome there, or in its established linked work-item record. If allocation conflicts are discovered, reconcile them **before** the identifiers are used in PRs or handovers. Do not treat GitHub issue/PR numbers as the package sequence, create another mandatory register or infer an ID solely from a branch name. If there is no established allocation source, agree which existing planning surface will own allocations before issuing multiple IDs.

**Preserve references:** Once allocated, an identifier is immutable, including after a repository rename, workstream reclassification or completion. Record any updated classification separately and keep a reference to the original owning repository when necessary. Substantially new or split deliverables receive new identifiers linked to their predecessors. Grandfather historical codes such as `SC-05` or `PIL-02`: do not backfill, renumber or retrospectively rename documents and branches solely to apply this convention.

Use `ID | Outcome` in new work-package briefs and, where useful, in the roadmap, PR title, `HANDOFF.md`, completion reporting and evidence links. Respect each repository's established branch and file naming requirements; no mandatory rename or new file per package is implied. For a multi-repository initiative, retain its programme identifier separately and allocate **one repository-specific ID per genuine repository-owned package** from each repository's own sequence; link those packages explicitly without implying cross-repository write authority.

## Document lifecycle and responsibilities

**Expected contributor documentation layout:** Keep `AGENTS.md` (repository instructions), `HANDOFF.md` (cross-session operational context) and `README.md` (human-facing entry point) at the **repository root**. Prefer the authoritative `ROADMAP.md` (delivery), `DECISIONS.md` (accepted substantive decisions) and `CHANGELOG.md` (material history) under **`docs/`**. A project with established, appropriately located names such as `decision-register.md` or `CHANGE_HISTORY.md` may retain them; `dbt-agentic-framework` retains its Changie-generated `.agents/meta/CHANGELOG.md`. At initial adoption, identify existing records and references, move only when justified, and repair links, imports, scripts and tests. Do not create empty or duplicate registers, rewrite established history, impose this contributor layout on client-engagement governance, or add approval gates. Preserve actual provider, project and client authority.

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

Beyond the canonical root entry and docs-owned governance records, repositories choose their own project-specific path names and nesting; do not mandate a universal file per task or duplicate a record in several locations. Prefer relative links, durable receipts where needed and minimum sufficient documentation. When migrating records, preserve approvals, provenance and historical context, and audit affected links.
