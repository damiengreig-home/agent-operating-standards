# Selective softaworks Agent Skills synchronisation

**Current design:** AOS-GOV-024, GitHub Actions native daily schedule and on-demand manual execution. This supersedes the external Cloudflare change detector from AOS-GOV-023. Historical decisions and earlier implementation evidence remain recorded in [the decision register](DECISIONS.md).

**Current source state (observed 23 November 2026):** Owner-merged [PR #48](https://github.com/damiengreig-home/agent-operating-standards/pull/48) removed imported `session-handoff` from the managed snapshot. The [manifest](../skills/softaworks/agent-toolkit/manifest.json) now selects **21 skills**. The original 22-skill [PR #36](https://github.com/damiengreig-home/agent-operating-standards/pull/36) is also merged. The live Environment variable, post-removal no-change sync and independent provider-native behaviour remain **NOT VERIFIED**.

## Purpose and trust boundary

AOS imports only the owner-selected skills from [softaworks/agent-toolkit](https://github.com/softaworks/agent-toolkit) as inert, reviewable source under `skills/softaworks/agent-toolkit/<skill-name>/`, with `LICENSE`, a provenance README and a per-file SHA-256 manifest in the managed root. AOS-owned skills remain under `skills/custom/`.

The [synchronisation workflow](../.github/workflows/sync-softaworks-skills.yml) checks upstream `main` on a schedule or when manually requested, stages the selected source against the current AOS `main`, and **opens/refreshes one PR only if managed content differs**. It does not execute imported helpers, install skill dependencies, approve PRs, merge, deploy or configure downstream clients. A changed upstream HEAD with identical selected skill contents/licence must not produce a new PR. The import manifest intentionally does not churn merely because unrelated upstream files changed.

AOS governance and owner authority take precedence over all upstream instructions. A SHA-256 manifest establishes source provenance, not trust or safe execution. Every update must pass AOS CI and owner review; provider-native discovery is a separate unverified capability. AOS-GOV-025 clarifies the validation boundary following the first imported-skill PR's CI failure.

## Daily operation and manual execution

| Item | Behaviour |
| --- | --- |
| Workflow | `Propose selective softaworks skill updates` |
| Automatic schedule | `17 0 * * *` (00:17 UTC, 08:17 Australia/Perth daily) |
| Manual trigger | GitHub **Actions → Propose selective softaworks skill updates → Run workflow → main** |
| Selection | GitHub Environment `external-skills-sync`, variable `SOFTAWORKS_SKILLS` |
| GitHub credential | Environment secret `AOS_SKILLS_SYNC_TOKEN`, AOS-scoped Contents and Pull requests read/write |
| Source | `softaworks/agent-toolkit` public `main`, resolved on every run |
| Managed branch | `automation/softaworks-skills-sync` (automation-only, force-with-lease guarded) |
| PR policy | Exactly one active proposal as needed, **no automated approval or merge** |
| Unchanged selection | Successful no-op with no PR |
| Managed snapshot | Present on `main` at observed PR #48 merge; current selection has 21 skills. No first import is pending. |

GitHub schedules run from the default branch and may be delayed or dropped during high load. Use the manual trigger for acceptance or recovery. Editing the Environment selection does **not** itself trigger a run; use **Run workflow** to apply a new selection.

### GitHub Environment setup

Use GitHub Environment `external-skills-sync` under **AOS → Settings → Environments** with `SOFTAWORKS_SKILLS` matching the **current managed 21-skill selection** below. Store `AOS_SKILLS_SYNC_TOKEN` as an **Environment secret**, never a variable or source file. The owner's initial 22-skill selection and Environment/secret presence were evidenced on 22 November 2026; no current live variable readback or secret validity/expiry check is established by this document.

Keep main protected and merging owner-controlled. Use a scoped, renewable fine-grained token for the existing workflow: **Contents: read/write**, **Pull requests: read/write**. The token must be able to create a branch and PR; it is not an auto-approval credential. **If the PAT belongs to the owner, GitHub will not allow that same identity to approve its own PR review.** An independent app identity would be needed for formal owner approval of bot-authored PRs, or use a separately reviewed manual acceptance/merge path consistent with branch rules. This identity consequence is not resolved by changing the schedule.

### Current managed skill selection (21 skills, observed 2026-11-23)

The following is the checked-in manifest selection and **recommended current Environment value**, not a verified readback of `SOFTAWORKS_SKILLS`:

```text
agent-md-refactor,c4-architecture,commit-work,crafting-effective-readmes,daily-meeting-update,database-schema-designer,difficult-workplace-conversations,draw-io,excalidraw,feedback-mastery,game-changing-features,humanizer,lesson-learned,mermaid-diagrams,naming-analyzer,professional-communication,qa-test-planner,reducing-entropy,requirements-clarity,skill-judge,writing-clearly-and-concisely
```

The 21 slugs match the managed manifest at observed `main@9e339b1735622959dda486068c329c35d520f744`. The Environment variable remains the **runtime source of truth** for synchronisation and must be verified independently before claiming current operational acceptance.

**Historical provenance, 22 November 2026:** The original owner-approved selection contained **22 skills**, including `session-handoff`, and produced the initial merged PR #36. It remains recorded in Git history and decisions, **not** as a current executable provisioning value. Owner-merged PR #48 subsequently removed the imported skill from the managed snapshot.

<a id="one-paste-owner-provisioning-powershell-77-and-github-cli"></a>

### One-paste owner provisioning (PowerShell 7.6 or newer 7.x and GitHub CLI)

This **owner-executed** single-block command sets the current **21-skill** Environment selection. It requires a clean, safely fast-forwarded local `main`, checks the array against the checked-in manifest and verifies the upstream inventory. It preserves existing Environment protection rules and does not create a secret, dispatch a sync, merge a PR or execute imported skills. **Running this block mutates the Environment variable; this documentation change does not.** Authenticate `gh` with sufficient repository rights first.

```powershell
& {
    Set-Location -LiteralPath 'C:\Repo\Home\agent-operating-standards'
    $ErrorActionPreference = 'Stop'
    $repo = 'damiengreig-home/agent-operating-standards'
    $environment = 'external-skills-sync'
    if (-not (Get-Command gh -ErrorAction SilentlyContinue)) { throw 'GitHub CLI (gh) is required.' }
    if (-not (Get-Command git -ErrorAction SilentlyContinue)) { throw 'Git is required.' }
    $branch = & git branch --show-current
    if ($LASTEXITCODE -ne 0 -or $branch -cne 'main') { throw 'Use the local main branch.' }
    $dirty = @(& git status --porcelain --untracked-files=normal)
    if ($LASTEXITCODE -ne 0 -or $dirty.Count -gt 0) { throw 'The worktree must be clean; local work will not be discarded.' }
    & git fetch --no-tags origin main
    if ($LASTEXITCODE -ne 0) { throw 'Git fetch failed.' }
    & git merge --ff-only origin/main
    if ($LASTEXITCODE -ne 0) { throw 'Safe fast-forward failed.' }
    & gh auth status --hostname github.com
    if ($LASTEXITCODE -ne 0) { throw 'GitHub CLI authentication is required.' }

    # Current managed selection, verified against refreshed main before provisioning.
    $skills = @(
        'agent-md-refactor',
        'c4-architecture',
        'commit-work',
        'crafting-effective-readmes',
        'daily-meeting-update',
        'database-schema-designer',
        'difficult-workplace-conversations',
        'draw-io',
        'excalidraw',
        'feedback-mastery',
        'game-changing-features',
        'humanizer',
        'lesson-learned',
        'mermaid-diagrams',
        'naming-analyzer',
        'professional-communication',
        'qa-test-planner',
        'reducing-entropy',
        'requirements-clarity',
        'skill-judge',
        'writing-clearly-and-concisely'
    )
    if ($skills.Count -eq 0 -or @($skills | Where-Object {
        $_ -cnotmatch '^[a-z0-9]+(?:-[a-z0-9]+)*$'
    }).Count -gt 0) { throw 'Invalid or empty skill selection.' }
    if (@($skills | Select-Object -Unique).Count -ne $skills.Count) {
        throw 'Duplicate skill names are not allowed.'
    }

    $manifest = Get-Content -Raw -LiteralPath 'skills/softaworks/agent-toolkit/manifest.json' | ConvertFrom-Json
    $managed = @($manifest.selected_skills)
    if ($managed.Count -ne 21 -or $managed -ccontains 'session-handoff' -or
        @(Compare-Object -ReferenceObject $managed -DifferenceObject $skills).Count -gt 0) {
        throw 'The provisioned skill list differs from the managed manifest.'
    }

    $available = @(& gh api 'repos/softaworks/agent-toolkit/contents/skills' --jq '.[] | select(.type == "dir") | .name')
    if ($LASTEXITCODE -ne 0) { throw 'Unable to verify upstream skill names.' }
    foreach ($skill in $skills) {
        if ($available -cnotcontains $skill) { throw "Unknown upstream skill: $skill" }
    }

    $existing = @(& gh api "repos/$repo/environments" --paginate --jq '.environments[].name')
    if ($LASTEXITCODE -ne 0) { throw 'Cannot inspect GitHub Environments.' }
    if ($existing -notcontains $environment) {
        & gh api "repos/$repo/environments/$environment" --method PUT | Out-Null
        if ($LASTEXITCODE -ne 0) { throw 'GitHub Environment creation failed.' }
    }

    $value = $skills -join ','
    & gh variable set SOFTAWORKS_SKILLS --repo $repo --env $environment --body $value
    if ($LASTEXITCODE -ne 0) { throw 'GitHub Environment variable update failed.' }
    $verified = & gh variable get SOFTAWORKS_SKILLS --repo $repo --env $environment
    if ($LASTEXITCODE -ne 0 -or $verified.Trim() -cne $value) {
        throw 'GitHub Environment variable verification failed.'
    }
    Write-Output "Verified Environment: $environment"
    Write-Output "Verified SOFTAWORKS_SKILLS: $value"
    Write-Output 'AOS_SKILLS_SYNC_TOKEN still requires secure Environment secret provisioning.'
}
```

Do not paste credentials into chat or commit them to the repository. Provision `AOS_SKILLS_SYNC_TOKEN` separately through **Settings → Environments → external-skills-sync → Environment secrets**, or through an authenticated `gh secret set` operation. The command is provided for owner execution and **has not run in this ChatGPT session**.


## Cross-platform exact-byte checkout (AOS-GOV-027)

The second GitHub-native manual sync after AOS-GOV-026 completed successfully and updated [import PR #36](https://github.com/damiengreig-home/agent-operating-standards/pull/36). Its Linux selected-skills job passed, but the Windows validator failed raw SHA-256 comparisons for nearly all imported files, including upstream `LICENSE`. The repository's LF-formatted licence bytes were independently checked against the manifest digest and matched. A synthetic Git checkout using `core.autocrlf=true` reproduced the platform risk: Git may rewrite LF to CRLF in the working tree even when committed blobs retain the original source bytes.

The source-preserving remedy is the **root-owned** `.gitattributes` rule:

```gitattributes
skills/softaworks/agent-toolkit/** -text
```

Git interprets `-text` as **do not perform end-of-line conversion on checkin or checkout** for the scoped paths. This applies to managed root files such as `LICENSE`, all selected skill trees (22 at the initial import; 21 now), manifests and the dependency report; it does not alter `skills/custom/` or other AOS-owned files. The raw-byte SHA-256 validator remains strict. The accompanying Windows validation fixture proves preserved checkout bytes with a Windows-style Git configuration and confirms the AOS-owned file remains subject to normal text handling.

**Historical 2026-11-22 acceptance procedure (superseded):** The original remedy required owner review of Windows fidelity and imported content, refreshing PR #36 and merging only on passing checks. PR #36 is now merged. A later **post-PR-#48 no-change synchronisation** remains NOT VERIFIED and is not established by these earlier instructions.

## Upstream-only dependency audit (AOS-GOV-026)

AOS-GOV-026 adds a repository-scoped dependency audit to the existing **downloaded** `softaworks/agent-toolkit` checkout before staging or proposing selected skills. Only explicit repository-relative Markdown/image/reference links and path-shaped inline code outside fenced examples are inspected. The importer never follows URLs, contacts a dependency's origin or executes helpers. All files within each owner-selected skill directory, plus the upstream `LICENSE`, are copied in full as before.

The generated `skills/softaworks/agent-toolkit/dependency-audit.json` records the source file, reference, resolved path, status and counts. `included` means an identified file/dir is within the approved snapshot; `outside-selection` is an existing artifact in the upstream repository that is not in an approved selected skill tree, and **fails the import** rather than silently expanding it; `absent-upstream` means that the referenced file does not exist in the supplied upstream repository and is a **non-blocking review observation**; out-of-repository references and malformed paths are recorded without fetching. An upstream symlink reference fails closed.

For example, the seven translation links in the imported `crafting-effective-readmes/references/art-of-readme.md` are **absent from the original upstream skill tree**, so the sync records them as informational. A valid in-repository reference to `skills/<unselected>/SKILL.md` instead blocks the proposal and identifies the dependency for the owner to consider adding to `SOFTAWORKS_SKILLS`. References elsewhere in the same remote repository but outside selected directories also block until explicitly resolved; they are never automatically copied into an unapproved location.

**Limitations:** This is deterministic reference-closure assurance, not a complete runtime dependency analysis. Dependencies declared implicitly in prose, dynamically constructed paths, package manifests or code may require further human or tool-specific review. Files absent upstream cannot be integrated by a remote-repository-only check. None of the results alone establishes native agent compatibility, permission safety or trustworthiness.

**Historical 2026-11-22 acceptance procedure (superseded):** The original 22-skill import plan required refreshing PR #36, reviewing its dependency audit and checking both jobs before approval. PR #36 is now merged; no post-removal 21-skill no-change sync is established by that historical evidence.

## Imported snapshot validation and review gates

The first GitHub-native manual synchronisation succeeded in creating [PR #36](https://github.com/damiengreig-home/agent-operating-standards/pull/36) with 22 selected upstream skills at `softaworks/agent-toolkit main@3027f20f3181758385a1bb8c022d4041dfb4de84`. Its initial Windows validator failed on missing targets in upstream example links, foreign pipe-table syntax and the `humanizer` provider-specific `allowed-tools` YAML list. The authenticated fetch and generated PR succeeded.

**AOS-GOV-025** divides validation by ownership. AOS-authored files, including `skills/custom/`, retain the **full** Markdown fence, local link, pipe-table, PowerShell and skill metadata checks. For generated `skills/softaworks/agent-toolkit/` snapshots, an independent fail-closed gate checks:

- A manifest declaring the expected upstream repository, `main` ref and 40-character commit SHA, a unique sorted selection, and canonical relative content paths.
- Exact matches between tracked imported paths and manifest entries, SHA-256 agreement for every source file (including `LICENSE`), and absence of symlinks, unmanifested or missing content.
- One `SKILL.md` per selected slug and safe YAML parsing with duplicate-key rejection; a matching `name` and non-empty bounded `description` are mandatory.
- Source is preserved **verbatim**. External example links, different table conventions and optional provider-specific YAML shapes are not rewritten or treated as AOS-owned editorial failures.

**This is an integrity/structural compatibility check, not approval of external instructions.** Examine the actual imported code, shell helpers, transitive instructions, missing references, licensing and permissions during PR review. An untrusted skill never grants execution authority.

**Historical 2026-11-22 recovery plan (superseded):** The first-import plan called for refreshing PR #36, reviewing its 22 imported skills and running again for a no-change result. PR #36 is merged. A **post-PR-#48** no-change run and Cloudflare resource status are separately unverified.

## Historical first-import operator acceptance sequence (2026-11-22)

The steps below document the original 22-skill first-import plan, **not** a current instruction to create or merge the already-merged PR #36. Current managed source removal is observed at PR #48; any subsequent no-change sync requires fresh evidence.

1. **Review and merge AOS-GOV-024 PR as owner**, only after all required source/CI checks pass. The new `workflow_dispatch` appears on GitHub's default branch after merge. Do not test the old Cloudflare dispatcher as if it were the new workflow.
2. Go to **AOS → Actions → Propose selective softaworks skill updates → Run workflow**, select `main`, and run once. Record the workflow run URL and exact main/source SHAs.
3. Confirm the run resolves the upstream `main` SHA and imports selected directories without executing them. The initial expected outcome is one new PR on `automation/softaworks-skills-sync`, provided upstream selection is valid.
4. Confirm the generated PR contains only `skills/softaworks/agent-toolkit/` changes, has `LICENSE` and `manifest.json`, and passes both the importer/workflow fixtures and AOS Windows validator. Inspect all material upstream instructions, helper files, transitive references, permission escalation and licence implications. No approval or merge is performed by automation.
5. Without merging the generated PR, run **Run workflow** again and confirm it refreshes the *same* PR rather than creating a second one. Then after accepting and merging the initial import as owner, run again and require **no selected changes, no PR** (on clean AOS main).
6. Validate one bounded changed-content fixture offline with `python3 -m unittest discover -s tests -p test_sync_softaworks_skills.py -v`. CI also runs `tests/test_sync_workflow.py` and the existing AOS source validator. A live future upstream update is not pre-claimed by the first-import check.
7. Once steps 1–6 pass, perform the Cloudflare retirement steps below. Keep verification receipts (PR/run URLs, AOS commit and confirmation that only one cron remains during the transition).

**Failure handling:** If the selected import fails validation, resolve the failing input or workflow under a separately authorised AOS PR; do not bypass the review/merge boundary. If a daily schedule is missed, invoke the same workflow manually. Monitor token expiry, failed runs and empty scheduled-run history.

## Historical Cloudflare watcher retirement checklist (2026-11-22)

The following records a former owner-controlled transition checklist, **not** a current deletion directive or evidence that Cloudflare resources still exist. GitHub repository changes cannot delete Cloudflare resources. Verify any live resources and obtain separate authority before action.

1. **Immediately remove the temporary every-minute Cron Trigger** (`* * * * *`) if still present. Navigate to Cloudflare **Compute → Workers & Pages → aos-softaworks-skill-watcher → Settings → Trigger events** and delete the every-minute entry; do not confuse it with the daily trigger.
2. **After the AOS-GOV-024 merge, disable/remove the remaining Cloudflare daily Cron Trigger** (`0 0 * * *`) on the same page. With the dispatch listener removed from AOS, extra Cloudflare dispatches would no longer lead to import proposals. Allow for Cloudflare's schedule-change propagation.
3. **After GitHub-native end-to-end acceptance succeeds**, review Worker logs and KV state for any required evidence and save only non-secret operational receipts. Confirm no other Cloudflare Worker or application uses the KV namespace.
4. Delete the old Cloudflare Worker `aos-softaworks-skill-watcher` via **Workers & Pages → Worker → Settings → Danger zone → Delete Worker**. This removes its runtime and stored Worker-specific secret `GITHUB_DISPATCH_TOKEN`; do not delete any other Workers or Sites.
5. Delete only the dedicated KV namespace `aos-softaworks-sync-state` under **Storage & databases → Workers KV**, after confirming there are no other consumers. This removes the upstream SHA checkpoint; it is not needed by GitHub-native scheduling.
6. In **GitHub user settings → Developer settings → Personal access tokens**, **revoke only the PAT created specifically for Cloudflare's `GITHUB_DISPATCH_TOKEN`**. Do **not** revoke `AOS_SKILLS_SYNC_TOKEN`, which the GitHub Action still requires. Record token revocation without recording its value.
7. Verify only the scheduled GitHub Action remains and that the Cloudflare watcher, Cron triggers, KV namespace and dispatch token are retired. Keep the AOS Environment, verify its variable against the then-current managed manifest (21 skills at the PR #48 snapshot), and retain the AOS Actions secret and managed import source.

**Retirement authority:** These are human-controlled infrastructure and credential changes, not actions granted to this repository implementation. If any Cloudflare resource is shared, stop and assess its consumers before deletion.

## Scope and validation limitations

GitHub-native scheduling is eventual, not a guarantee that every upstream commit is observed. This design compares the latest selected content once per run, which is sufficient for keeping the merged AOS snapshot current, but does not produce an individual proposal for every intermediate upstream commit.

Offline tests and PR CI verify syntax/fixture-level behaviour; only attributable default-branch execution can establish end-to-end access to the configured Environment, upstream fetch, managed-branch push and PR creation. The current Environment selection, **post-removal no-change** sync and independent native skill discovery are NOT VERIFIED. No automatic skill execution, lifecycle enforcement or downstream installation is implied.
