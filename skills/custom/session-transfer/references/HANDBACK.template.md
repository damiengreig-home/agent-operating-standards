# Session handback

> Template version: 1.0
> Intended use: Populate only following an explicit owner request. A handback summarises verified work for reconciliation; it is not the root checkpoint, routine completion report or proof of integration.

## Identity and scope

- **Work package / title:** {{actual allocated ID, or Not verified}}
- **Prepared / evidence observed:** {{date and timezone of checks, not a guessed acceptance date}}
- **Owner / receiving session and product:** {{Web coordinating master if applicable; otherwise actual recipient}}
- **Authorised scope and exclusions:** {{sole writable repository, permitted actions, restrictions and separately retained approval}}

## Delivered outcomes and evidence

- **Actual completed deliverables:** {{what was implemented or assessed, with paths and exact boundary}}
- **Evidence and authoritative references:** {{verifiable commits, design/decision references, test or inspection receipts}}
- **Tests observed and results:** {{command, environment, revision, PASS/FAIL/SKIP and limitations; do not re-label historical checks as current}}
- **Assurance level / limitations:** {{source/static, representative prompt, native discovery and lifecycle observations distinguished; Not verified as needed}}
- **Proposal versus implementation:** {{separate proposed, approved, implemented, validated, merged and deployed states}}

## Git, review and integration

- **Repository / branch / revision:** {{verified identifiers with observation date; distinguish current from historical}}
- **PR / CI / review state:** {{actual PR URL, exact final head and both job results where required, or Not verified}}
- **Owner acceptance / merge / deployment:** {{evidence of each separate event, or Not verified / None; no inferred approval}}

## Remaining work and decisions

- **Remaining / blockers:** {{in-scope unfinished work and deferred/provider-native assurance, or None}}
- **Questions for the owner:** {{only genuinely unresolved choices, impact and recommendation; otherwise None}}
- **Review and authorisation gate:** {{next owner decision, exact evidence needed and what remains prohibited}}
- **Recommended next task and session disposition:** {{Web return-to-master without child chaining, or Codex/Work direct continuation; no automatic handover or dispatch}}
- **Recommended LLM / thinking effort:** {{capability, effort, rationale and escalation trigger}}

Use [custom/session-transfer](../SKILL.md) to ensure an explicit request and apply [normal completion reporting](../../../../core/reporting.md#required-completion-report-every-prompt) independently. Refer to root [HANDOFF.md](../../../../HANDOFF.md) for project context only; do not copy it verbatim or edit it as a transfer side effect.
