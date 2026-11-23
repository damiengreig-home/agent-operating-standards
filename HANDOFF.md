# Project handoff

> Template version: 2.5
> One source-controlled operational checkpoint, not a live PR dashboard, transfer prompt or authority grant.

## Project context

- **Purpose / current capabilities:** AOS supplies provider-neutral instructions with six mandatory and five task-triggered themes, five specialist guides, PowerShell 7.7 operator controls, six-part reporting, agent-maintained root checkpoint guidance and explicit-owner-request session-transfer templates.
- **Architecture / operating model:** [Canonical entry](core/operating-principles.md), [specialists](guidance/README.md), [checkpoint skill](skills/custom/handoff/SKILL.md), [transfer skill](skills/custom/session-transfer/SKILL.md), [continuity design](docs/DESIGN.md#continuity-contracts-aos-gov-028) and [roadmap](docs/ROADMAP.md).
- **Current maturity / consequential constraints:** AOS-QA-032 integrated continuity/source conformance and AOS-QA-034 deterministic structural CI assurance are distinct from independent native provider acceptance. Source checks cannot enforce human authority or agent behaviour.
- **Source of context:** [Design](docs/DESIGN.md), [decisions](docs/DECISIONS.md), [assessment](docs/ASSESSMENT.md), [roadmap](docs/ROADMAP.md) and [change history](docs/CHANGELOG.md).

## Current execution state

- **Repository:** `damiengreig-home/agent-operating-standards`
- **Observed at:** 2026-11-23 (Australia/Perth); this is a dated historical observation, not a live revision assertion.
- **Branch / observed implementation revision:** AOS-QA-034 developed from verified `main@8159efc515f5cf3cc9abd69886ab0bec611d7e51`; the initial implementation revision `e769026bca213817976bc28c4dac37c36b5368cf` was checked on 2026-11-23. Later narrowly scoped fenced-example regression refinements require their own revision-bound checks; reverify mutable refs when resuming.
- **Current or last completed work package:** `AOS-QA-034 | Strengthen Canonical Documentation and Git CI Validation`.
- **Status:** `no-active-work` within the bounded implementation scope; independent provider-native acceptance is not implied.
- **Last contributing agent/session:** Owner-coordinated ChatGPT Web child using connected GitHub tools; AOS skills were consulted from source rather than natively discovered.
- **Scope and exclusions:** AOS validator, test fixtures, existing validation workflow, authoritative roadmap, changelog and this checkpoint only. No vendor snapshot/selection, provider configuration, downstream repository, external system, production or protected-branch integration changes.

## Completed and verified

- **Delivered outcome:** Extended the existing source validator to check the sole AOS allocation table, contiguous repository-wide sequences, correct workstream classification, active detailed package headings, explicit proposed/unallocated candidates, duplicates, competing registers and misplaced rows. Added targeted positive and negative fixtures, including historical and specialist table exemptions and a fenced-example boundary. Added fail-closed native Git whitespace comparison between exact PR event base/head revisions, with an explicit non-PR manual-run path. Allocated AOS-GOV-033 to its existing conditional retirement outcome without implementation authority, then AOS-QA-034 for this bounded assurance.
- **Validation and acceptance:** On 2026-11-23, source revision `e769026bca213817976bc28c4dac37c36b5368cf` passed both Windows `validate` and Linux `test-selective-skills` in [workflow 45124272177](https://github.com/damiengreig-home/agent-operating-standards/actions/runs/45124272177). Windows logs included the successful exact PR event base/head `git diff --check` gate. This is dated revision-specific evidence; later refinements and this checkpoint are not claimed to have been tested by that historical run. Native provider behaviour is `NOT VERIFIED`.

## Remaining work and dependencies

- **Remaining in authorised scope:** None in the bounded technical source implementation scope.
- **Blockers / waiting conditions:** No known source-design blocker. Any future revision and final Git acceptance require fresh evidence; independent native-client skill discovery, no-request suppression and lifecycle-hook guarantees remain `NOT VERIFIED`.
- **Other roadmap work:** [AOS-GOV-033](docs/ROADMAP.md#work-package-allocations) is now allocated but remains unimplemented and unauthorised for conditional imported session-handoff retirement; it requires independent replacement acceptance and a separate owner decision.
- **Deferred work:** Independent provider acceptance using the [assessment procedure](docs/ASSESSMENT.md#independent-owner-executable-acceptance-not-yet-performed). General test-module discoverability, fragment-wide integrity and other P2/P3 items are separate proposed work, not this package.

## Consequential decisions and authority

- **Constraints and rationale affecting resumption:** Preserve the single authoritative allocator, native Git exit semantics, minimal workflow permissions and the existing validator/vendor boundary. [Decisions 60–62](docs/DECISIONS.md) continue to govern source persistence, explicit transfers and conditional vendor retirement.
- **Owner questions / approvals:** None for the bounded technical source changes. Any AOS-GOV-033 retirement, consequential semantics change, independent provider test write or protected integration requires separate owner authority.
- **Current permission boundaries:** This checkpoint grants no Git mutation, merge, approval, disclosure, provider configuration, extra chat/delegation or production permission. Owner alone approves and merges protected changes.

## Git, PR and acceptance state

- **Working tree and branch visibility:** GitHub remote branch, commits, PR metadata and dated workflow results were observed through the connected GitHub interface on 2026-11-23; the owner's Windows local worktree was not accessible.
- **PR / CI / review:** Historical baseline [PR #44](https://github.com/damiengreig-home/agent-operating-standards/pull/44) was merged at `8159efc515f5cf3cc9abd69886ab0bec611d7e51`. AOS-QA-034 initial implementation `e769026bca213817976bc28c4dac37c36b5368cf` passed [run 45124272177](https://github.com/damiengreig-home/agent-operating-standards/actions/runs/45124272177); assess each later head from its own CI instead of carrying prior results forward.
- **Merge / deployment:** No deployment or automatic merge is part of the scope. This source checkpoint does not assert owner approval, integration or native behavioural acceptance.
- **Evidence limitations:** Static/synthetic PASS is bounded to inspected source and actual runner tests. The independent provider runtime, the owner's local PowerShell 7.7 environment and downstream consumers were not tested here; no false behavioural guarantee follows from CI.

## Resumption instructions

- **Next authorised action:** None for the completed bounded implementation scope.
- **Minimum verification:** Read [AGENTS.md](AGENTS.md), this checkpoint and applicable core themes; reverify live `main`, any concurrent allocation, active PR head, exact-head GitHub checks and local worktree before any new authorised changes.
- **When to consult deeper sources:** [QA assessment](docs/ASSESSMENT.md#2026-11-23-addendum-aos-qa-032-integrated-continuity-conformance), [roadmap governance](guidance/roadmap-and-artefacts.md#documentation-discipline), [review guidance](guidance/engineering-review.md#scope-first-implementation-review), [checkpoint skill](skills/custom/handoff/SKILL.md) and [session-transfer skill](skills/custom/session-transfer/SKILL.md).
- **Session and model:** In owner-coordinated ChatGPT Web, return the ordinary six-part completion to the AOS master; no automatic child chaining or transfer document. Recommend GPT-6 High for a separate consequential governance/assurance decision; Medium for a bounded source follow-up if authorised.
- **Closure condition if no active work:** The AOS-QA-034 source implementation and focused tests are present; reopen only on a separately authorised correction or work package, not to record a routine integration acknowledgement.

## Execution checkpoints (optional, newest first)

None.

## Authoritative references

- **AGENTS:** [AGENTS.md](AGENTS.md)
- **ROADMAP:** [ROADMAP.md](docs/ROADMAP.md)
- **DECISIONS:** [DECISIONS.md](docs/DECISIONS.md)
- **CHANGELOG:** [CHANGELOG.md](docs/CHANGELOG.md)
- **Design / specifications / evidence:** [DESIGN.md](docs/DESIGN.md), [ASSESSMENT.md](docs/ASSESSMENT.md), [handoff skill](skills/custom/handoff/SKILL.md) and [session-transfer skill](skills/custom/session-transfer/SKILL.md).
