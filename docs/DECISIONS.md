# agent-operating-standards — Decision Register

**Status:** Owner decisions agreed; implementation adaptation continues.

| ID | Decision | Rationale / qualification |
| --- | --- | --- |
| 01 | Prioritise consistent agent behaviour | Reuse where useful; deduplication is not a goal |
| 02 | Automatically apply small core, discover specialists when needed | Efficient context |
| 03 | Shared operating authority, with task/repository restrictions | One scope authorisation; safe exceptions |
| 04 | Private Git repository plus native provider configuration | No new service |
| 05 | Latest locally available default; selective dependency pinning | Low maintenance |
| 06 | Outcome-based autonomy | Routine Git/implementation without repeated prompts |
| 07 | Risk-based minimum sufficient validation | Reuse established evidence |
| 08 | Principal Engineer with Architect advisory judgement | Challenge constructively |
| 09 | Concise context-aware task configuration | Avoid boilerplate |
| 10 | Shared defaults with justified local exceptions | Real precedence matters |
| 11 | Contextual specialist discovery and selective loading | Preserve domain frameworks |
| 12 | Personal core plus optional reusable technical guidance | Strict inclusion threshold |
| 13 | Verify in one representative repository before rollout | Reduce integration burden |
| 14 | One practical cross-provider demonstration as original target | Scope adjusted by later access decision |
| 15 | Keep change history and decision register separate from design | Explicit owner instruction, 2026-10-17 |
| 16 | Generic-user instructions distinct from project instructions; duplicates do not imply inclusion | Explicit owner clarification, 2026-10-17 |
| 17 | Use eight candidate themes for common core | Personal development, agent behaviour, Git, security, reporting, prompts, content, process |
| 18 | Use `C:\Repo\Home\agent-operating-standards` as the local checkout | Owner choice |
| 19 | Current active clients are Codex Desktop for Windows and GitHub Copilot Desktop for Windows | Owner confirmed |
| 20 | Defer Claude Desktop Code integration until product access becomes suitable | Explicit owner decision; non-blocking |
| 21 | Proceed with Codex and Copilot pilot; maintain truthful evidence distinctions | Reference-based loading observed; direct content injection unproven |
| 22 | Maintain eleven canonical theme files under `core/`, with a stable reference-only entry point | Owner selected revised Option B (eleven themes); improve focused maintenance without complicating provider adapters |
| 23 | Accept and merge the structural foundation as PR #1 | Owner approval; merged to main as b0da32d |
| 24 | Consolidate substantive personal operating guidance before broader adoption | Owner identified insufficient depth in eight original core themes; no need to wait for consuming repositories |
| 25 | Approve the substantive eleven-theme consolidation content for review and continuation | Owner confirmation on 2026-10-17; desktop behavioural validation and merge remain separate |
| 26 | Clarify session-level loading and action-specific approval checks | Codex and Copilot scenario findings: reuse reliably read unchanged themes within a session; do not seek duplicate approval; prohibit unauthorised disclosure without blocking explicitly authorised sharing |
| 27 | Define shared documentation purpose and traceability without enforcing repository-specific file paths | Owner approved roadmap-aligned Workstream/Task Code evidence separation and portable document definitions, 2026-10-21 |
| 28 | Require explicit six-part completion and handover reporting: completed, remaining, owner questions, PR review timing, next tasks and recommended model/effort | Explicit owner request, 2026-10-24; maintain the canonical requirement in core/reporting.md with repository entry-point references; PR acceptance and merge remain separate |
| 29 | Use Windows PowerShell 5.1 as the default Windows command baseline unless another environment is confirmed; add practical shell, CLI, byte-integrity and secure-execution guidance to the existing development standard | Owner-approved I1 on 2026-11-01; portable operational reliability without a new skill, framework or extra approval process |
| 30 | Retain owner-facing reporting in `core/reporting.md` with its six-part output template; introduce a separate reusable `handoff` skill and versioned template for project-owned, source-controlled execution checkpoints | Owner-approved 2026-11-02; avoids confusing communication with persistent agent continuity, and keeps detailed procedure selectively loaded |
| 31 | Expect five distinct artefacts in agent-maintained projects (`AGENTS.md`, `ROADMAP.md`, `DECISIONS.md`, `CHANGELOG.md`, `HANDOFF.md`); instruction-driven handoffs precede optional provider lifecycle hooks | Owner-approved 2026-11-02; preserve local governance and avoid mandatory bulk migration or added infrastructure |
| 32 | Co-locate five canonical project artefacts at repository root and initialise HANDOFF from verified Git/PR state, roadmap, decisions and change history; safely migrate equivalent files with reference repair | Owner clarification 2026-11-02; durable state is readily discoverable, historical changelog claims require fresh verification, and project-specific exceptions remain possible |
| 33 | Initial hybrid proposal: current-state snapshot, up to five substantive checkpoints and an optional historical milestone index | Superseded by decision 34. Owner feedback on PR #8, 2026-11-02; avoid per-commit or per-change duplication of CHANGELOG.md |
| 34 | Adopt a context-rich operational handoff with selective deeper-document reading and relevance-based checkpoints; do not reproduce historical PR inventories. Preserve HANDOFF.md in `no-active-work` state on genuine closure, with no invented next task | Owner-approved 2026-11-02; a new agent must understand current or last completed work and resume safely, while roadmap/design/decisions/history remain authoritative for their own contracts. Refines and supersedes decision 33 |
| 35 | Make terminal HANDOFF checkpoints stable across the PR that carries them: preserve dated historical evidence, but do not freeze that PR's pending status or a baseline SHA as permanent current state | Codex/Copilot consuming pilot, 2026-11-03: PR #4's post-merge terminal handoff failed freshness because it referred to its own pending review; corrective PR #5 merged. Keep mutable administrative status in PR/review reporting and verify live on resume; avoid recursively opening handoff-only PRs |
| 36 | Prefer root `AGENTS.md`, `HANDOFF.md`, `README.md` and docs-owned `ROADMAP.md`, `DECISIONS.md`/existing decision register, `CHANGELOG.md`/existing change history; move canonical records without duplicating or rewriting history | Owner revised previous root-co-location decision on 2026-11-03. This supersedes the location requirement in decisions 31–32 but retains their distinct-purpose and safety requirements. Existing project-specific names and Changie-generated `.agents/meta/CHANGELOG.md` are justified exceptions; avoid empty/fabricated records and repair incoming references when moving authoritative files |

| 37 | For trusted, owner-authorised PowerShell scripts downloaded on Windows, include an explicit **process-scoped** `powershell.exe -NoProfile -ExecutionPolicy Bypass -File` invocation in preview and execution instructions rather than a bare `.ps1` call; preserve source/integrity checks, least privilege, and enforced enterprise policy | Owner-directed correction after an unsigned downloaded ZIP-import script was blocked on 2026-11-06. Avoid permanent `Set-ExecutionPolicy` changes and unnecessary administrator elevation; this updates decision 29's Windows execution guidance, not user/project security authority. |

| 39 | Adopt `REPO-STREAM-NNN` as the preferred identifier for new repository-owned work packages, with outcome-oriented titles and a single repository-wide increasing sequence across workstreams | Owner-approved 2026-11-06. Repository prefix derives from hyphenated name initials (with documented collision overrides); short workstream codes remain project-defined; IDs are immutable, not recycled and padded to at least three digits. Existing codes are grandfathered, multi-repository programme IDs remain separate, and the existing roadmap/work tracker owns allocations without a new central register. Decision 38 is allocated to the separately scoped handoff refinement in PR #12; preserve that independent decision. |

Pilot acceptance: owner-supplied independent post-PR-#5 terminal-state check PASS on 2026-11-03. Automatic skill discovery and full provider transfer remain unverified and are optional; no provider-wide rollout is implied.
