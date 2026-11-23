# Working on agent-operating-standards

This repository defines the owner's generic operating expectations for AI development agents. Read [core/operating-principles.md](core/operating-principles.md), its explicitly identified mandatory core themes, and further task-triggered themes as needed; do not treat linked files as automatically loaded. Consult relevant provider guidance only for related tasks.

Preserve the division between **user-generic rules** and **project-specific authority**. Do not copy project-specific standards or frameworks into the universal core simply because they are duplicated. Do not delete or weaken source-repository controls during discovery.

At session start, read the project's current [HANDOFF.md](HANDOFF.md) when present and reconcile its execution claims against actual repository state before resuming. At substantive authorised execution checkpoints, use the shared `skills/custom/handoff/` procedure to refresh root `HANDOFF.md` **without a separate owner refresh request**, where the permitted file inventory allows it. Read-only work, frozen inventories excluding the checkpoint, trivial edits and unsafe or unknown consequential facts require report-and-skip, never an extra file or compensating PR. An absent handoff is not permission to create unrelated documentation work.

Use the owner's agreed outcome-based autonomy for authorised changes, minimal sufficient validation, and concise exception-focused reporting.

**Windows shell baseline:** Write current operator commands and PowerShell scripts for confirmed PowerShell 7.7 or newer 7.x using `pwsh.exe`. See [development](core/development.md#powershell-77-baseline). Preserve downloaded-script policy and owner authority checks. **Owner PowerShell delivery:** Supply one self-contained, pasteable `& { ... }` statement with an explicit `Set-Location -LiteralPath` to the verified required directory. When current local source is needed for validation, check the branch, upstream and clean working tree, safely fast-forward only, then validate within that same block; stop rather than discard local work. Follow [the detailed command delivery rule](core/development.md#owner-executable-powershell-command-delivery).

**Downloaded PowerShell delivery gate:** Whenever providing an owner-executable `.ps1` download or ZIP-extracted script, explicitly consult [the mandatory script-delivery checklist](core/development.md#downloaded-powershell-scripts-and-execution-policy) **before** writing the execution instructions. Check origin, inspection, trusted hash, confirmed PowerShell host and enforced policy; include the correct approved **process-scoped** invocation (or explicitly established organisation-approved policy-compliant route) and immediate native exit-code check for both read-only audit and authorised apply. Inspect policy in the selected executable, not merely the calling shell. A bare `& $script` is not an acceptable sole execution route. Keep audit and mutation separate, never recommend permanent policy relaxation or unapproved elevation, and do not claim a blocked execution succeeded. Routine feature-branch commits/pushes are within an explicitly authorised task; protected merges, production, publication, secrets and destructive actions require their own authority. Do not claim native provider loading until verified.

Maintain three root entry artefacts: [AGENTS.md](AGENTS.md), [HANDOFF.md](HANDOFF.md), [README.md](README.md); keep planning, decisions and change history under `docs/` (currently [roadmap](docs/ROADMAP.md), [decisions](docs/DECISIONS.md), [changelog](docs/CHANGELOG.md)). Preserve project-owned established names and documented generated-file exceptions; never create duplicate canonical registers. Record substantive decisions in the decision register and material evolution in the changelog; keep the handoff focused on current execution state and consequential project context, not a duplicate history. Do not embed these histories in docs/DESIGN.md.

**Specialist retrieval:** For material review, Windows/AWS command, operator evidence or roadmap/artefact governance, follow the corresponding canonical trigger and load the [specialist guidance index](guidance/README.md). Links do not automatically import instructions or expand authority.

## Agent skills

### Issue tracker

Use local Markdown tickets, not GitHub Issues, following [tracker rules](docs/agents/issue-tracker.md). [ROADMAP.md](docs/ROADMAP.md) remains the only work-package allocator and programme-state authority.

### Triage labels

Use the five default local statuses in [triage configuration](docs/agents/triage-labels.md). Labels do not authorise implementation.

### Owner-requested session transfers

Use [custom/session-transfer](skills/custom/session-transfer/SKILL.md) only for an explicit owner request to generate a [handover](skills/custom/session-transfer/references/HANDOVER.template.md) or [handback](skills/custom/session-transfer/references/HANDBACK.template.md). Root [HANDOFF.md](HANDOFF.md) is separately owned by `custom/handoff`; session recommendations and checkpoint writes do not generate transfer prompts or confer authority.

### Domain docs

Use a single-context [project index](CONTEXT.md) and [domain reading guidance](docs/agents/domain.md). Preserve the existing design, decisions and roadmap as their authoritative sources.
