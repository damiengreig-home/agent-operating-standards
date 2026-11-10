# Project handoff

> Template version: 2.1
> Context-rich, source-controlled operational context. Not an authority grant, permanent Git-state assertion, or substitute for live verification.
> A terminal handoff must remain accurate across the PR that publishes it: its own PR's pending status belongs in PR metadata and owner reporting, not here.

## Project context

- **Purpose / current capabilities:** `agent-operating-standards` maintains provider-neutral, user-generic operating preferences for AI development agents. [`core/operating-principles.md`](core/operating-principles.md) indexes eleven canonical themes. Project architectures, specialist skills, client governance, privacy controls and deployment authorities remain project-owned.
- **Architecture / operating model:** Native provider configuration references the shared operating entry point; linked instructions must be explicitly accessed as supported by the client. The optional [handoff skill](skills/handoff/SKILL.md) and [template](skills/handoff/references/HANDOFF.template.md) supply a context-rich, source-controlled execution checkpoint. The canonical layout keeps `AGENTS.md`, `HANDOFF.md`, and `README.md` at root; `docs/ROADMAP.md`, `docs/DECISIONS.md`, and `docs/CHANGELOG.md` own planning, decisions and material history respectively. The owner-facing six-part report remains in [`core/reporting.md`](core/reporting.md).
- **Consequential constraints:** Actual provider and project instruction precedence, Git permissions, owner-controlled merges, sensitive information rules and release boundaries remain binding. The skill does not grant permissions, import files automatically or replace authoritative design and governance. Selective source reading reduces unnecessary context, but not mandatory checks.
- **Maturity and provider evidence:** Standards [PR #8](https://github.com/damiengreig-home/agent-operating-standards/pull/8) merged. The first consuming-repository pilot in `dbt-agentic-framework` merged [PR #3](https://github.com/damiengreig-home/dbt-agentic-framework/pull/3), [PR #4](https://github.com/damiengreig-home/dbt-agentic-framework/pull/4) and [PR #5](https://github.com/damiengreig-home/dbt-agentic-framework/pull/5). Codex and Copilot independently demonstrated contextual resumption, stale-state reconciliation and correct terminal reasoning in read-only sessions. Automatic skill discovery and same-context transfer were not demonstrated. The owner-supplied independent post-PR-#5 read-only acceptance check was reported PASS on 2026-11-03.
- **Sources:** [`docs/DESIGN.md`](docs/DESIGN.md), [`DECISIONS.md`](docs/DECISIONS.md), [`ROADMAP.md`](docs/ROADMAP.md), and linked verified PRs. This is a curated operational summary, not a duplicate change history.

## Current execution state

- **Repository:** `damiengreig-home/agent-operating-standards`
- **Historical baseline:** GitHub `main@8a5c5c92e0f9340e0cc2bcdd424f7dff4a80d05f`, verified 2026-11-10 (Australia/Perth) before AOS-OPS-005. This is not a permanent HEAD assertion or verification of the owner's Windows working tree.
- **Last completed technical scope:** `AOS-OPS-005 | Persistent AWS Authentication Method and Fail-Closed PowerShell Operator Execution`.
- **Status:** `no-active-work` for completed AOS-OPS-005 implementation. The actual review, CI, merge and owner acceptance state must be verified from live Git/PR evidence, not this terminal checkpoint.
- **Boundaries:** Documentation-only AOS change. No credentials, user-specific account/profile mapping, consuming repository, provider settings, runtime executable, AWS resource, production operation, new evidence schema or merge authority was changed.

## Completed and verified

- **Delivered outcome:** [Development guidance](core/development.md#aws-cli-authentication-and-identity-preflight) now distinguishes console-login, IAM Identity Center and other providers; requires verified non-secret operator-method retention, credential-precedence/STS checks, correct renewal and an all-or-nothing PowerShell 5.1 example. It repairs the interrupted and duplicated example introduced by merged AOS-OPS-004. The canonical [reporting](core/reporting.md) and owner authority boundaries remain separate.
- **Documentation:** [Roadmap allocation](docs/ROADMAP.md) and [change history](docs/CHANGELOG.md) record AOS-OPS-005 without a new mandatory registry or redundant owner decision.
- **Validation and limits:** Source/synthetic checks verified the corrected section structure, conditional renewal, pre-resource account/role/source gates, error propagation and placement of terminal PASS. Windows PowerShell 5.1 execution, real AWS login/resource responses and consuming-client behaviour were **not** run or observed here.

## Remaining work and dependencies

- **Remaining in completed implementation scope:** None.
- **Blockers:** None for AOS documentation implementation.
- **Separately gated work:** Any project-owned verified profile/account note, actual operator acceptance test, consuming-repository modification, AWS operation, recovery or release requires its own permissions and scope. Do not infer such authority here.

## Consequential decisions and authority

- **Preserve:** [Decisions 29, 37 and 39](docs/DECISIONS.md) for PowerShell 5.1, trusted downloaded-script execution and work-package allocation, plus existing least-privilege, owner merge and evidence rules. No new substantive owner decision is created by this clarification.
- **Questions for owner in completed implementation scope:** None.
- **Permission:** This handoff records context, not a new grant of Git, AWS, merge, publication or production authority.

## Git, PR and acceptance state

- **Historically verified merge:** AOS-OPS-004 PR #16 merged on 2026-11-09. Earlier verified provider pilot and AOS adoption outcomes remain linked in project context.
- **Mutable state:** Check live HEAD, PR, checks, local worktree when accessible and owner acceptance at resumption. Never treat this snapshot as proof of the administrative status of the PR carrying it.
- **Evidence limitations:** GitHub remote state was read; the owner's local Windows checkout, actual PowerShell 5.1 runtime and live AWS authentication were not available for this documentation session.

## Resumption instructions

- **Next authorised AOS-OPS-005 implementation action:** None.
- **Verification:** Read [AGENTS.md](AGENTS.md) and this handoff; reconcile with live Git/PR state and refer to the relevant canonical core theme before a new task. Do not open another handoff-only PR following integration.
- **Other work:** Begin a new work package only under its separately established scope. Do not treat retained authentication metadata as active credentials or authorisation for a resource mutation.
- **Recommended model:** GPT-6 Medium for routine integration; High for a material identity, credential-precedence or trust-boundary conflict.
- **Closure:** Preserve `no-active-work` without transient PR review language.

## Execution checkpoints (optional, newest first)

- None. Current scope, authoritative records and historical project context provide adequate resumption without another PR chronology.

## Authoritative references

- **AGENTS:** [AGENTS.md](AGENTS.md)
- **ROADMAP:** [ROADMAP.md](docs/ROADMAP.md)
- **DECISIONS:** [DECISIONS.md](docs/DECISIONS.md)
- **CHANGELOG:** [CHANGELOG.md](docs/CHANGELOG.md)
- **Design / specifications / evidence:** [`docs/DESIGN.md`](docs/DESIGN.md), [`core/reporting.md`](core/reporting.md), [`skills/handoff/SKILL.md`](skills/handoff/SKILL.md).
