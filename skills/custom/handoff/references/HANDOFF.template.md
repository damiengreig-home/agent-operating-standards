# Project handoff

> Template version: 2.5
> Purpose: Context-rich, source-controlled **operational checkpoint** for initial resumption, not a substitute for authoritative design, roadmap, decisions, changelog or live verification.
> Replace template guidance and example placeholders before committing. At a substantive authorised milestone, assess a refresh without another owner request; skip and report for read-only, excluded-file, unsafe or materially unverified conditions.
> Before writing, check permission, dated live evidence, required sections/fields, local references, privacy, suspected secrets and merge stability. No text check proves native client loading or automatic lifecycle execution.
> Terminal checkpoints must survive their own PR merge: retain historical evidence, not claims about live HEAD or the carrying PR's pending integration, including indirect wording such as 'feature-branch implementation pending owner merge'.
> On refresh, compare the previous checkpoint's project context, named interfaces and authoritative references with the proposed replacement. Preserve still-valid material capabilities and operational safeguards even when the current exercise is narrow; remove a consequential item only with verified supersession and an owner-report explanation. Do not retain obsolete PR or work-package detail merely to preserve text.

## Project context

- **Purpose / current capabilities:** `short self-contained description of what this project does and what already exists`
- **Architecture / operating model:** `only the concepts necessary to interpret the current or last workstream`
- **Current maturity / consequential constraints:** `verified state, trust/production boundaries, relevant caveats`
- **Source of context:** `authoritative links; summarise rather than copy historical records`

## Current execution state

- **Repository:** `owner/repo`
- **Observed at:** `timestamp with timezone or date when time unavailable`
- **Branch / observed implementation revision:** `for active work, dated observation; for terminal work, dated verified baseline clearly labelled as historical, not current HEAD`
- **Current or last completed work package:** `identifier and outcome or None; a completed technical scope can be no-active-work even while the carrying PR awaits integration`
- **Status:** `active | blocked | paused | awaiting-owner-review | no-active-work`
- **Last contributing agent/session:** `provider or Unknown`
- **Scope and exclusions:** `authorised boundary or Not verified`

## Completed and verified

- **Delivered outcome:** `meaningful result(s), technically verified completion stage and sources; do not call the carrying PR owner accepted or merged before verification`
- **Validation and acceptance:** `dated command/check and revision-linked evidence, distinguishing source validation, agent write-back and separate provider-native observations; say Not verified when unavailable`

## Remaining work and dependencies

- **Remaining in authorised scope:** `specific next work, or None in completed scope`
- **Blockers / waiting conditions:** `outstanding issues or None`
- **Other roadmap work:** `optional reference and cross-repository dependency when material; neither is authorisation to start it`
- **Deferred work:** `only material future dependencies, or None`

## Consequential decisions and authority

- **Constraints and rationale affecting resumption:** `brief operational meaning plus links to authoritative decisions`
- **Owner questions / approvals:** `unresolved decision with what it blocks, or None`
- **Current permission boundaries:** `scope and prohibitions; this file grants no authority`

## Git, PR and acceptance state

- **Working tree and branch visibility:** `observed state, or Not verified; note branch-only checkpoints`
- **PR / CI / review:** `historically verified merged outcomes and dated check evidence; live status must be rechecked. For terminal records, neither direct nor implied pending integration of the carrying PR belongs here`
- **Merge / deployment:** `observed integration stage, or Not performed`
- **Evidence limitations:** `not run or stale validations, or None known`

## Resumption instructions

- **Next authorised action:** `first concrete safe action, or None for a closed implementation scope. Administrative review of the PR carrying this checkpoint belongs in its PR description/owner report, not as a permanent implementation action`
- **Minimum verification:** `mutable facts to recheck before action; no unnecessary full audits`
- **When to consult deeper sources:** `specific roadmap/design/decision sections when required by task or mandatory controls`
- **Session and model:** `reuse / recommend a new bounded session / no further session, with reason; least-cost capable confirmed model and effort, or Not applicable when idle. Master-managed-child wording only for the owner’s explicitly used ChatGPT Web construct; no automatic transfer prompt, chat creation or delegation`
- **Closure condition if no active work:** `what was completed and what actual new authorisation would reopen execution; do not reopen solely to acknowledge this checkpoint's merge`

## Execution checkpoints (optional, newest first)

> Include only consequential earlier transitions still needed to explain resumption. Zero entries is valid; normally retain no more than five. Do not use this section as a second changelog.

### `YYYY-MM-DD — consequential session or work-package transition`

- **Observed outcome:** `what materially changed and which acceptance stage was reached`
- **Impact on future execution:** `why this context is still needed`
- **Evidence / limitation:** `PR, commit, decision or Not verified`

## Authoritative references

- **AGENTS:** `./AGENTS.md or approved exception`
- **ROADMAP:** `./docs/ROADMAP.md` or the project's established roadmap; do not invent a fictitious plan
- **DECISIONS:** `./docs/DECISIONS.md` or an established decision register under `docs/`; preserve its original authority
- **CHANGELOG:** `./docs/CHANGELOG.md` or established project-managed change history; generated Changie `.agents/meta/CHANGELOG.md` is an approved exception
- **Design / specifications / evidence:** `relevant links; open selectively as required`

> **Restricted-scope check:** If this package's approved file inventory excludes `HANDOFF.md`, do not change it solely for this template. Report the actual outcome in the separate six-part owner report; refresh the checkpoint only in a later appropriately authorised scope. The handoff requirement never widens an immutable content transfer or a deliberately restricted PR.
>
> **Final checkpoint check:** Read this as if the PR containing it has already merged. Remove statements that would then be stale, including indirectly describing the current implementation as awaiting its own integration. Keep those details in PR metadata and the six-part owner-facing report. A separate programme handback may be produced only on explicit owner request, never by default; it should add only unrecorded cross-repository dependencies or decisions. Do not claim a genuinely independent cold-start test from a manual simulation.
