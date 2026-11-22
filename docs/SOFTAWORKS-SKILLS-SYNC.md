# AOS-GOV-023: Selective softaworks Agent Skills synchronisation

## Outcome and scope

The AOS owner can select upstream skill directory names through a GitHub Environment variable. An external detector notices changes on [softaworks/agent-toolkit](https://github.com/softaworks/agent-toolkit) `main` and dispatches the **only** trigger of the [AOS update workflow](../.github/workflows/sync-softaworks-skills.yml). The workflow opens or refreshes one owner-review PR when the selected source content changes. It cannot merge, deploy, update providers, execute imported helper scripts, or touch downstream repositories.

The AOS-owned [custom handoff skill](../skills/custom/handoff/SKILL.md) is in `skills/custom/handoff/`. The third-party managed snapshot root is `skills/softaworks/agent-toolkit/`; when selected, each upstream `skills/<name>/` becomes `skills/softaworks/agent-toolkit/<name>/`, accompanied by `LICENSE`, `manifest.json` and `README.md` at the snapshot root. AOS custom and imported namespaces are independent.

This is a controlled **vendored snapshot** maintained by automation, not reference-only loading, live upstream execution, provider installation, or a native multi-provider skill registry. The last merged snapshot remains in force until a later owner-approved PR is merged.

## GitHub setup, owner actions

1. Review and approve this implementation PR, with satisfactory AOS CI; **do not merge automatically**. GitHub requires the `repository_dispatch` workflow definition on the default branch before events can run it.
2. In **AOS → Settings → Environments → New environment**, create **`external-skills-sync`**. Choose environment protection rules appropriate to a workflow that only proposes PRs; adding reviewer protection here requires extra approval before the update PR can be generated.
3. In that Environment's **Variables**, create **`SOFTAWORKS_SKILLS`**. Supply the **owner-confirmed** comma-separated list of upstream folder slugs. `mermaid-diagrams,c4-architecture` is an illustration only, **not an authorised selection**. This is a GitHub Environment variable, not a repository-level variable. The list can be changed without updating workflow code; changing it alone will **not** trigger a run. An empty value intentionally fails validation rather than importing all skills.
4. In the same Environment's **Secrets**, create **`AOS_SKILLS_SYNC_TOKEN`**. Prefer a short-lived, AOS-scoped fine-grained PAT with **Contents: read and write** and **Pull requests: read and write**. Use the minimum scopes permitted by the organisation. A stored GitHub App installation token is inappropriate because its expiry is too short; a separately authorised runtime token-minting implementation would be needed instead.
5. Ensure a PAT-created PR triggers the existing AOS `pull_request` validation; verify CI, required reviews, bot credentials, permitted GitHub Actions, required branch permissions and token expiry/renewal. Protect `main`; preserve owner-only merge authority and do not grant bypass rights to the bot.
6. The imported snapshot will only be created after a genuine upstream change is detected and processed. No selection is pre-imported by this PR, and no empty selection silently imports the whole toolkit.

**Environment administration boundary:** The available connected GitHub operations can write branches and PRs, but **cannot create Environments, variables or secrets**. The owner must provision and confirm them through authenticated GitHub Settings or the GitHub CLI. No Environment, variable or secret is assumed to exist until verified. The workflow is not activated by this PR alone.

### One-paste owner provisioning (PowerShell 7.7 and GitHub CLI)

The following block operates **only** on the authenticated GitHub repository Environment and its `SOFTAWORKS_SKILLS` variable. It does **not** install or deploy the Cloudflare Worker, create tokens/secrets, or merge a PR. It requires the GitHub CLI (`gh`) authenticated with sufficient AOS repository administration rights. It prompts for the **owner-approved** selection before making changes, validates each skill directory against the current public upstream inventory, and preserves existing Environment protection rules.

```powershell
& {
    Set-Location -LiteralPath 'C:\Repo\Home\agent-operating-standards'
    $ErrorActionPreference = 'Stop'
    $repo = 'damiengreig-home/agent-operating-standards'
    $environment = 'external-skills-sync'
    if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
        throw 'GitHub CLI (gh) is required.'
    }
    & gh auth status --hostname github.com
    if ($LASTEXITCODE -ne 0) { throw 'GitHub CLI authentication is required.' }

    $selection = Read-Host 'Enter approved softaworks skill slugs, separated by commas'
    $skills = @($selection.Split(',') | ForEach-Object { $_.Trim() })
    if ($skills.Count -eq 0 -or @($skills | Where-Object {
        $_ -cnotmatch '^[a-z0-9]+(?:-[a-z0-9]+)*

AOS cannot subscribe directly to push events in a third-party repository without upstream webhook installation or a separate bridge. The supplied [Cloudflare Worker](../bridge/worker.mjs) checks the upstream `main` commit once per day at **00:00 UTC (08:00 Australia/Perth)** and uses a Workers KV namespace to remember the last successfully dispatched SHA.

1. Decide whether using Cloudflare Workers/KV is acceptable, including account policy, credential custody, possible quotas/costs and an operational owner. The Worker code is supplied but no service has been created or deployed.
2. Create a Workers KV namespace and put its actual namespace ID into [wrangler.toml](../bridge/wrangler.toml). Do not commit private credentials or tenant-specific IDs unnecessarily.
3. Create a **separate** fine-grained PAT (or supported runtime GitHub App credential) scoped to the AOS repository with **Contents: read and write**, sufficient for repository dispatch. Store it as Cloudflare Worker secret **`GITHUB_DISPATCH_TOKEN`**, not in code.
4. Deploy the Worker using your authorised Cloudflare deployment workflow, configure the daily cron `0 0 * * *` (UTC; 08:00 in Perth), KV binding `SYNC_STATE`, and verify its execution logs. See the current Cloudflare Workers docs before running environment-specific commands.
5. On first successful poll, the detector **baselines** upstream SHA without dispatching. Every subsequent SHA change triggers a single `repository_dispatch` request. An unchanged SHA does not dispatch. On API failure before the dispatch is accepted, KV retains the last SHA and the next poll retries.
6. Run one controlled acceptance using a newer upstream SHA (or a separately approved synthetic dispatch), inspect the GitHub Actions run, manifest, bot branch and resulting PR. Do not claim actual upstream trigger acceptance from unit tests alone.

Cloudflare KV is eventually consistent and cron checks are not an immutable event stream. With daily checks, intermediate upstream commits may not be observed if main advances between checks; the watcher detects **revision state change**, not every push. If GitHub accepts dispatch but subsequent workflow execution fails, the watcher does not automatically retry the same SHA. Monitoring and explicit incident recovery must cover that case. Use a stronger event source if every upstream commit must be processed.

## Review and risk boundaries

- A source SHA and per-file SHA-256 digest identify provenance, but **hashes do not prove trustworthiness**.
- The fetch is limited to a verified exact `main` revision and selected skill slugs. Missing, duplicate, invalid, symlinked or oversized sources fail closed.
- GitHub Actions imports files **as inert data**. It does not run executable helpers, install dependencies, evaluate hooks or process arbitrary upstream command instructions. Inspect helpers, transitive references, external access, licensing and provider compatibility **before approving** the generated PR.
- The existing AOS source validator checks tracked Markdown paths, link targets, YAML skill metadata and other standards. An upstream skill whose sources violate the AOS contract will fail validation and must not be merged without resolving the incompatibility under owner authority.
- `SOFTAWORKS_SKILLS` is the only source selection. Removing a slug removes its managed folder in the next change-driven PR. The workflow never edits `skills/custom/`.
- The bot force-updates only `automation/softaworks-skills-sync` using a revision lease and checks the previous commit authoring convention. **Do not commit human changes to that branch.** Review proposed content using the PR rather than working on the generated branch.
- The source path in `manifest.json` is an immutable SHA; AOS documentation/policy remains owned by AOS. Imported skills never override AOS, project, provider, organisation or owner authority.
- Native discovery **is unverified**: Codex, Copilot, Claude Code/Desktop and ChatGPT Web/Work have different installation/discovery contracts. Test a single selected skill in a representative consuming project for each supported client, distinguishing *readable source*, *native discovery*, *invocation* and *authority enforcement*. Some clients may not consume this repository path without separately approved configuration.
- This integration is limited to `softaworks/agent-toolkit`. Prior governed, reference-only `obra/superpowers` guidance is unchanged; no Superpowers update mechanism is implied.

## Validation and acceptance

Offline tests: `python -m unittest discover -s tests -p test_sync_softaworks_skills.py -v` and `node --test bridge/worker.test.mjs` (requires suitable local Python and Node). Run existing `python scripts/validate.py` with the required pinned dependencies and PowerShell 7.7 host. The AOS Windows PR validation remains authoritative for integrated source checks.

Required owner external acceptance: Environment presence and variable/secret scope; Worker KV and dispatch credential; negative invalid/missing selection; no-op upstream changes; selected change opens exactly one owner PR; deleted selected skill proposal; CI pass; no human branch overwritten; no merge by automation. Allow for up to approximately 24 hours between upstream checks (plus scheduling delay); confirm token renewal and Cloudflare service ownership.

**Status:** Implemented on a feature branch for owner review; cloud Environment, Worker deployment, live dispatch, provider-native acceptance and downstream usage are **not** asserted.

    }).Count -gt 0) { throw 'Invalid or empty skill selection.' }
    if (@($skills | Select-Object -Unique).Count -ne $skills.Count) {
        throw 'Duplicate skill names are not allowed.'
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
    Write-Output 'The AOS_SKILLS_SYNC_TOKEN Environment secret still requires separate secure provisioning.'
}
```

Do **not** paste a token into chat or put it into a repository file. Set `AOS_SKILLS_SYNC_TOKEN` through GitHub Settings → Environments → `external-skills-sync` → Environment secrets, or use the authenticated `gh secret set` flow. The above command is a proposed owner-executed procedure, **not evidence that the Environment or variable already exists**.

## External change detector, owner setup

AOS cannot subscribe directly to push events in a third-party repository without upstream webhook installation or a separate bridge. The supplied [Cloudflare Worker](../bridge/worker.mjs) checks the upstream `main` commit once per day at **00:00 UTC (08:00 Australia/Perth)** and uses a Workers KV namespace to remember the last successfully dispatched SHA.

1. Decide whether using Cloudflare Workers/KV is acceptable, including account policy, credential custody, possible quotas/costs and an operational owner. The Worker code is supplied but no service has been created or deployed.
2. Create a Workers KV namespace and put its actual namespace ID into [wrangler.toml](../bridge/wrangler.toml). Do not commit private credentials or tenant-specific IDs unnecessarily.
3. Create a **separate** fine-grained PAT (or supported runtime GitHub App credential) scoped to the AOS repository with **Contents: read and write**, sufficient for repository dispatch. Store it as Cloudflare Worker secret **`GITHUB_DISPATCH_TOKEN`**, not in code.
4. Deploy the Worker using your authorised Cloudflare deployment workflow, configure the daily cron `0 0 * * *` (UTC; 08:00 in Perth), KV binding `SYNC_STATE`, and verify its execution logs. See the current Cloudflare Workers docs before running environment-specific commands.
5. On first successful poll, the detector **baselines** upstream SHA without dispatching. Every subsequent SHA change triggers a single `repository_dispatch` request. An unchanged SHA does not dispatch. On API failure before the dispatch is accepted, KV retains the last SHA and the next poll retries.
6. Run one controlled acceptance using a newer upstream SHA (or a separately approved synthetic dispatch), inspect the GitHub Actions run, manifest, bot branch and resulting PR. Do not claim actual upstream trigger acceptance from unit tests alone.

Cloudflare KV is eventually consistent and cron checks are not an immutable event stream. With daily checks, intermediate upstream commits may not be observed if main advances between checks; the watcher detects **revision state change**, not every push. If GitHub accepts dispatch but subsequent workflow execution fails, the watcher does not automatically retry the same SHA. Monitoring and explicit incident recovery must cover that case. Use a stronger event source if every upstream commit must be processed.

## Review and risk boundaries

- A source SHA and per-file SHA-256 digest identify provenance, but **hashes do not prove trustworthiness**.
- The fetch is limited to a verified exact `main` revision and selected skill slugs. Missing, duplicate, invalid, symlinked or oversized sources fail closed.
- GitHub Actions imports files **as inert data**. It does not run executable helpers, install dependencies, evaluate hooks or process arbitrary upstream command instructions. Inspect helpers, transitive references, external access, licensing and provider compatibility **before approving** the generated PR.
- The existing AOS source validator checks tracked Markdown paths, link targets, YAML skill metadata and other standards. An upstream skill whose sources violate the AOS contract will fail validation and must not be merged without resolving the incompatibility under owner authority.
- `SOFTAWORKS_SKILLS` is the only source selection. Removing a slug removes its managed folder in the next change-driven PR. The workflow never edits `skills/custom/`.
- The bot force-updates only `automation/softaworks-skills-sync` using a revision lease and checks the previous commit authoring convention. **Do not commit human changes to that branch.** Review proposed content using the PR rather than working on the generated branch.
- The source path in `manifest.json` is an immutable SHA; AOS documentation/policy remains owned by AOS. Imported skills never override AOS, project, provider, organisation or owner authority.
- Native discovery **is unverified**: Codex, Copilot, Claude Code/Desktop and ChatGPT Web/Work have different installation/discovery contracts. Test a single selected skill in a representative consuming project for each supported client, distinguishing *readable source*, *native discovery*, *invocation* and *authority enforcement*. Some clients may not consume this repository path without separately approved configuration.
- This integration is limited to `softaworks/agent-toolkit`. Prior governed, reference-only `obra/superpowers` guidance is unchanged; no Superpowers update mechanism is implied.

## Validation and acceptance

Offline tests: `python -m unittest discover -s tests -p test_sync_softaworks_skills.py -v` and `node --test bridge/worker.test.mjs` (requires suitable local Python and Node). Run existing `python scripts/validate.py` with the required pinned dependencies and PowerShell 7.7 host. The AOS Windows PR validation remains authoritative for integrated source checks.

Required owner external acceptance: Environment presence and variable/secret scope; Worker KV and dispatch credential; negative invalid/missing selection; no-op upstream changes; selected change opens exactly one owner PR; deleted selected skill proposal; CI pass; no human branch overwritten; no merge by automation. Allow for up to approximately 24 hours between upstream checks (plus scheduling delay); confirm token renewal and Cloudflare service ownership.

**Status:** Implemented on a feature branch for owner review; cloud Environment, Worker deployment, live dispatch, provider-native acceptance and downstream usage are **not** asserted.
