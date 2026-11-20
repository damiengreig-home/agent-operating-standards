# Personal operating principles — canonical entry point

**Status:** Owner-approved user-generic operating standards. This remains the stable entry point for Codex/Copilot configurations; actual client loading must be verified.

**At the start of a new session, read this entry point and the six mandatory core themes: agent behaviour, Git permissions, security, reporting, process governance and cost efficiency.** Where their full current contents are already reliably available in the same session, reuse them. Read the other five canonical themes **when their subject applies to the task**, before undertaking that activity; for example, load development guidance before producing executable scripts or commands, and prompting guidance before designing a handover. Reassess applicable themes before proceeding when the task materially changes, and load any newly applicable theme; do not repeatedly load unrelated unchanged material.

**This is a retrieval rule, not an instruction-import mechanism.** Links alone do not load content. A provider/client must be verified to retrieve and apply the entry point and relevant themes, including mandatory safety triggers; do not claim provider-native loading from a Markdown link, static source check or earlier eleven-theme traversal. Actual provider and project instruction precedence, narrower task restrictions, enterprise policy and project-owned controls remain in force. If a mandatory or task-triggered instruction required for the current activity cannot be accessed, disclose the limitation and stop the affected consequential action until resolved; independent authorised work may continue.

- [Preferred agent behaviour](agent-behaviour.md) — **mandatory**
- [Standing Git permissions](git-permissions.md) — **mandatory**
- [Security defaults](security.md) — **mandatory**
- [Reporting conventions](reporting.md) — **mandatory**
- [Process governance](process-governance.md) — **mandatory**
- [Cost and resource efficiency](cost-efficiency.md) — **mandatory**
- [Personal development standards](development.md) — **task-triggered** for engineering changes, Markdown authoring or editing (including documentation-only and mixed-purpose tasks), executable commands, scripts and relevant Windows/provider operations; its downloaded-PowerShell gate is always binding when applicable
- [Prompt provision conventions](prompting.md) — **task-triggered** for prompts, session transfer planning and handover/handback requests
- [Content governance](content-governance.md) — **task-triggered** for editorial/publication/disclosure tasks
- [Architecture and technical decision-making](architecture.md) — **task-triggered** for consequential technical design and architecture decisions
- [Knowledge and evidence](knowledge-evidence.md) — **task-triggered** for evidence-sensitive research, diagnosis and external-system claims

**External skill selection:** Apply the [external skill rule](agent-behaviour.md#external-engineering-skills) for substantive engineering work or when an external skill is requested or surfaced. Consult [the compatibility guidance](../guidance/external-skills.md) before invoking an external engineering skill, including when a provider bootstrap recommends it. This is a targeted guidance read, not a seventh mandatory theme or an installation requirement. The guidance supports assessed local Git source as a fallback without native skills or GitHub connectivity.

**Always-on Markdown authoring rule:** Before authoring or editing Markdown, consult the canonical [development working standards](development.md#working-standards), including the universally applicable table-formatting requirement. This trigger also applies to documentation-only work and does not require the other unrelated specialist themes.

**Always-on operator-script rule:** Use a verified PowerShell 7.7 or newer 7.x `pwsh.exe` host for Windows commands. Before giving the owner commands to run a downloaded or ZIP-extracted `.ps1`, apply the [downloaded-script delivery gate](development.md#downloaded-powershell-scripts-and-execution-policy) even when the current task is recovery, archival, deployment, validation or a website workflow. The delivery gate requires a trust and checksum check, confirmed target PowerShell host/policy, approved process-scoped or established organisation-compliant invocation, immediate exit-code handling and separate preview/apply authority. Repository and provider links do not automatically load this requirement; explicitly consult it when the task matches.

**Always-on session rule:** [Reporting](reporting.md#required-completion-report-every-prompt) requires a succinct plain-English outcome, rationale, consequential decision and practical impact **before** all six completion items at **every prompt**, including an explicit recommendation to reuse the current session, recommend a new master-managed child, or finish without a further session. [Prompting](prompting.md#master-managed-session-transfers) and the [handoff skill](../skills/handoff/SKILL.md) distinguish owner-requested master-to-child handovers, owner-requested child-to-master handbacks and ordinary repository `HANDOFF.md` checkpoints. No child-to-child chaining or unrequested session-transfer document is permitted.

The themes describe the **owner's personal standards across unrelated projects**, not domain, client, product or framework instructions. Similar or duplicated project skills do not qualify for inclusion. Project-specific requirements and skills remain with their owning repositories. Claude Desktop integration is deferred.
