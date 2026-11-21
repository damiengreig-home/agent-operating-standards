# Personal development standards

**Authority:** User-generic defaults. Project engineering conventions, contracts and required checks remain authoritative for their scope.

## Working standards

- Establish the requested outcome, actual repository state, constraints and existing patterns before making material changes. Do not repeat discovery already supported by reliable current evidence.
- Prefer the smallest coherent, maintainable change. Favour clarity, simple interfaces, consistent naming and local conventions over abstractions, frameworks or dependencies introduced for hypothetical reuse.
- Preserve existing behaviour and contracts unless an authorised outcome requires changing them. Identify compatibility and migration consequences before changing public interfaces, data contracts or persisted structures.
- Do not silently weaken production checks, tests, security controls or an accepted design to obtain a passing result.
- Keep changes focused: avoid opportunistic refactors, cosmetic rewrites and unrelated documentation churn. Leave incidental problems as succinct recommendations unless they block the task.
- Update documentation and tests when behaviour or its operating contract materially changes, not as an automatic paperwork requirement on every edit.
- For **every Markdown file**, keep pipe-table headers, delimiter rows and data rows contiguous, with **no blank lines within a table**. Use blank lines only before or after the whole table, not to separate or group table rows.
- When authoring or materially editing a project-owned `SKILL.md` or provider-scoped instruction file, apply the [tiered frontmatter standard](../guidance/frontmatter.md) for the appropriate file type and its actual discovery mechanism. Ordinary `AGENTS.md`, `CLAUDE.md` and repository-wide Markdown instructions do not acquire a universal frontmatter requirement.
- Use Australian English for user-facing explanations, narrative documentation, and the names and content of artefacts you create (identifiers, field names, enum values, file names, comments and prose), for example `organisation` and `optimisation`. Keep the original spelling of proper nouns, external product, API, protocol and standard names, quoted material, and any project or audience convention that requires another spelling. Check existing identifiers before renaming, because renaming a public name is a compatibility change.

## Engineering practices

Apply the smallest sufficient practice for the actual change, independent of any external skill installation. Use [external skill compatibility guidance](../guidance/external-skills.md) if an assessed skill would assist; a project-required engineering check remains binding.

- **Verification:** Before a material completion or success claim, check the relevant actual outputs, diff and acceptance criteria. Reuse trustworthy still-applicable evidence for unchanged work; run fresh checks for changed behaviour, unsafe assumptions or stale evidence. Report failed, partial and unrun checks accurately. Do not claim an entire suite passed from a focused test.
- **Debugging:** For non-trivial defects and unexpected behaviour, investigate root cause before proposing a fix; reproduce or collect the smallest discriminating evidence, test competing explanations and verify the correction. Apply the [evidence and external-system rules](knowledge-evidence.md#interpreting-external-system-evidence) when relevant. A speculative diagnosis is not mutation or retry authority.
- **Tests:** Prefer a meaningful failing regression or contract test before implementation for reproducible defects and testable new functional behaviour. Demonstrate the targeted failure and corrected result when practical, and run required project checks; use risk-proportionate broader validation. For documentation, exploratory spikes, minor configuration or changes unsuited to test-first work, use suitable focused checks instead. Never delete pre-existing implementation or weaken tests to simulate test-first compliance.
- **Design and plans:** Resolve material uncertainty and use a concise plan for complex changes; reuse accepted designs, roadmap/work-package definitions and existing implementation plans. Prefer one planning workflow and supported project-selected locations; follow [document responsibilities](process-governance.md#document-lifecycle-and-responsibilities) rather than overlapping plugin lifecycles or duplicate ledgers. Do not invent a second mandatory approval or planning artefact. Escalate only new consequential decisions under existing authority.
- **Review:** For material implementation changes, apply the [scope-first implementation review](#scope-first-implementation-review) below. Preserve existing requirements, contract, debugging, testing and Git authority rules. Independent review is preferred for consequential changes only when separately authorised and genuinely available; self-review is not independent evidence.

## Scope-first implementation review

Use this proportionate method for consequential implementation changes, particularly contracts, security or multiple interacting interfaces. It strengthens the **first comprehensive review**, not every minor edit. Apply only relevant boundaries; a small documentation correction normally needs a focused diff, Markdown/source checks and a concise completion report, not a threat model, new tests, reviewer dispatch or a separate ledger.

1. **Reconstruct the affected surface.** Identify the changed contract or invariant, expected behaviour and authoritative requirement, then inspect the **entire material base-to-head implementation change**. Search beyond changed files for producers, direct and indirect consumers, compatibility callers, executable examples and demonstrations, scripts, mock adapters, fixtures, regression modules and downstream dependencies where relevant. Record materially excluded paths and why they do not exercise the changed contract. For corrective work, also review the **latest correction delta against the previously reviewed revision**; a delta review and whole-boundary reconciliation are complementary, not substitutes.
2. **Trace applicable boundaries.** Follow relevant untrusted inputs through validation, identity and authority decisions, transformation, provider/adapter calls and both successful and unsuccessful outcomes. Where material, inspect ordinary values **and** metadata, identifiers, references, diagnostics, logs and audit fields reaching client responses, persisted records, events or other trust or ownership-boundary outputs. Check provenance, admission and disclosure authorisation separately; shape, schema or length checks alone do not authorise disclosure. Do not impose domain-specific boundaries on unrelated repositories.
3. **Challenge interacting failure cases.** Where relevant, vary identity versus authority or binding, unsupported states, malformed or missing payloads, partial and failed outcomes, error/status handling, mutation or aliasing, numeric and resource limits, **successful and failed output disclosure**, and existing/legacy behaviour. Assess **combinations across adjacent boundaries**, not only each component's happy path; prioritise plausible, consequential violations over an exhaustive permutation matrix.
4. **Select relevant regression evidence.** Derive the selection from affected contracts and their discovered callers, **not changed filenames or recently corrected tests alone**. Map each material invariant to existing, negative, legacy and downstream regressions; check whether omitted test modules, fixtures or executable examples exercise the changed contract. Prefer discriminating fail-before/pass-after results for reproducible defects when practical. Run required repository checks and the smallest sufficient affected set; expand for a credible uncovered dependency, not automatically to the full repository. A selected-suite PASS does not establish coverage of tests omitted from that selection.
5. **Document findings and evidence accurately.** For material findings, give an attributable source location or contract, observed or reasoned failure, severity, likely impact and bounded remedy; distinguish verified defects from hypotheses. Record the **exact tested source revision**, check or command, selection, environment, result and provenance: directly observed execution, owner-attested execution, CI, static inspection or unverified. A subsequent implementation change makes earlier test evidence historical for the changed head; revalidate affected behaviour before claiming that head was tested. A count of static assertions is not executed test evidence, a green selected suite is not whole-boundary assurance, and repeated agent self-review is not independent review. Static review and synthetic scenarios are not executable or provider-native acceptance.
6. **Reconcile and stop deliberately.** Reassess the **whole affected surface** and the latest correction after fixes, rather than checking only the newest patch. If a material defect appears after purported closure, first identify the missed caller, test, egress path or scope assumption and rescope as warranted before another narrow patch. Stop when material findings, relevant invariants and risk-proportionate validation are reconciled, recording exclusions and remaining unverified exposure without promising the absence of every defect. Avoid speculative endless review or new ceremony for harmless edits.
7. **Represent independence and authority.** Label agent self-review, external comments, owner-run checks and a genuinely separate reviewer distinctly. Reading or manually applying an external review skill, repeating self-review or invoking a provider role without actual separately authorised reviewer participation does **not** establish independent review. When reviewer tooling, native skills or delegation are unavailable, complete the authorised AOS self-review and report the limitation; never bypass owner-controlled PR approval or merge authority.

### Optional worked review coverage example

This **illustrative** contract-to-caller map deepens the [scope-first review](#scope-first-implementation-review) only when the change warrants it. It is not a new mandatory review ledger or test matrix. Suppose the invariant is: *only validated, owner-authorised evidence references reach a returned result or diagnostic*. The conceptual producer `validateReference` establishes admissibility, the direct caller `buildResult` constructs the result, and the outer caller `handleRequest` projects the response. The names are examples, not shared interfaces to install.

| Outcome | Producer: validation or ownership | Direct caller: result assembly | Outer caller: output and error projection |
| --- | --- | --- | --- |
| Success | Accept only a valid reference for the authorised owner | Use that accepted reference, without substituting untrusted data | Return permitted fields; redact internal paths and metadata |
| Denial | Reject missing, malformed or wrong-owner references | Stop downstream use and avoid an accidental successful result | Return a safe denial without unvalidated identifiers or internal diagnostics |
| Post-action failure | Preserve provenance and do not imply a successful completed action | Keep partial/failed results separate from completed evidence | Project a bounded error without leaking raw paths, references or sensitive exception text |

For a change to `buildResult`'s response mapping, reopen its **success, denial and post-action failure** cells and the corresponding `handleRequest` projections, even if `validateReference` is unchanged. A change limited to the outer caller's failure envelope may reopen denial and post-action failure output cells while leaving verified producer validation evidence usable. A changed producer's admissibility or owner-binding rule reopens **every dependent cell** and relevant legacy callers. Derive the actual exercised cases from the repository; do not assume this example covers all paths.

One further independent review is warranted only when **project policy requires it**, a materially new trust boundary remains unresolved, or a consequential finding shows that the original independent review missed affected callers or outputs. It is not mandatory merely because a correction changed the PR head. Always reconcile the new head with affected tests and the reviewed whole boundary; a repeated self-review is not independent evidence.

### Compact validation receipt and overlapping selections

Record the exact revision, test environment/interpreter, **distinct selected case IDs**, per-profile selection overlap, pass/fail/skip results, known inherited failures and owner-only decisions. Identify evidence provenance: executed locally, CI-executed, owner-attested, source-inspected or unverified. A source-inspected test definition is **not** an executed case. Keep the receipt in the project's existing evidence/reporting surface; do not introduce a mandatory shared schema.

**Illustrative receipt, not an execution claim:**

| Field | Example |
| --- | --- |
| Revision and environment | `EXAMPLE_HEAD_SHA`; Windows, `pwsh` 7.7, Python 3.12 (illustrative values, verify actual executables) |
| Selection, contracts profile | `C-01` PASS; `C-02` PASS; `C-03` FAIL (also failed on verified base) |
| Selection, security profile | `C-02` PASS; `S-01` SKIP (external provider not available) |
| Unique case IDs | `C-01`, `C-02`, `C-03`, `S-01`: **4 distinct**; 5 profile occurrences, `C-02` selected in both |
| Unique outcomes | **2 PASS**, **1 FAIL**, **1 SKIP**; overall **FAIL**, not PASS |
| Inherited failure | `C-03` failed on base **and** head; attribute as inherited only with matched base evidence, still a current-head failure |
| Evidence provenance | Illustrative only; real receipts require actual commands, revision, outputs, runtime and operator/CI attribution |
| Owner-only gates | Review approval, protected merge and deployment: **not performed**; a green check would not grant these actions |

If a profile runs overlapping case IDs more than once, report actual **execution attempts** separately from distinct covered cases; never sum profile counts as unique coverage. Attribute an inherited failure without disguising it as a pass or ignoring the current-head failure; an unverified base failure is not established provenance. Explicitly mark skips and investigate whether a required project gate is blocked. The project runner controls its own flags, test inventory, dependency setup and required profiles.

For an **owner-run PowerShell 7.7 validation**, use the verified, one-paste [working-directory and safe branch/revision procedure](#owner-executable-powershell-command-delivery), substituting the repository's actual test entry point and omitting refresh when checking a pinned revision or uncommitted work. Retain its immediate native exit-code propagation. Do not duplicate a project runner or present this receipt as a runnable test command.

## Windows shell and native CLI execution

These are portable engineering defaults, not a replacement for stricter repository, client or platform requirements.

### PowerShell 7.7 baseline

- Use the owner's verified **PowerShell 7.7 or newer 7.x** through `pwsh.exe` as the Windows baseline. Check the exact executable and `$PSVersionTable` before providing operator commands; do not silently fall back to an unverified legacy shell or assume Bash/WSL behaviour.
- Provide **complete, labelled, directly executable** command blocks with a clear working directory, inputs and expected side effects. Do not rely on prior variables or a fragment of a previous block. Never present JavaScript, Python, Bash syntax or JSON as executable PowerShell; save the source to a file or invoke its actual runtime.
- Use PowerShell block syntax: `if (condition) { ... } elseif (condition) { ... } else { ... }`; define functions with `function Name { ... }` and keep variables scoped. PowerShell 7.7 supports modern operators such as `&&`, `||` and `??`; use them only when their error and null-handling semantics fit the task.
- Set the working directory explicitly with `Set-Location -LiteralPath`. Quote paths containing spaces, prefer `-LiteralPath` for filesystem cmdlets, and use the call operator `&` for executable paths. Pass native arguments as separate array elements rather than constructing a command string to evaluate. Check quoting and interpolation at the **PowerShell-to-native-process boundary**, not as if Bash rules applied.
- For cmdlets, use `-ErrorAction Stop` or scoped `$ErrorActionPreference = 'Stop'` when errors must terminate. For native executables, capture and check `$LASTEXITCODE` immediately, even in PowerShell 7.7; do not infer success from `$?` or preference variables alone.

- For dependent operator commands, enclose the entire dependency chain in one `& { ... }` block or a verified script. An earlier exception in separately pasted statements does not reliably prevent later statements from executing. No terminal PASS unless all required steps succeed.

A minimal, read-only PowerShell 7.7 example (requires Git on `PATH`):

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $exe = 'git'
    $cliArgs = @('--version')
    & $exe @cliArgs
    $exitCode = $LASTEXITCODE
    if ($exitCode -ne 0) { throw "Git version check failed (exit $exitCode)." }
    Write-Output 'PASS: Git CLI available.'
}
```

### Owner-executable PowerShell command delivery

For **every owner-facing PowerShell command or validation procedure**, provide **one self-contained, copy-and-pasteable PowerShell 7.7-or-newer `& { ... }` statement**. Start the executable sequence by selecting the task's **verified required working directory** with `Set-Location -LiteralPath`. Do not rely on a previous pasted block, the shell's inherited directory, undefined session variables or an unverified local path. When the exact required directory is unknown, request/label that missing input or supply a deliberately non-operational template that fails before any consequential step; never invent a path.

When validation depends on the **current checked-out remote branch**, include branch freshness within **the same block, before the test**. First verify the repository, expected checked-out branch and tracking upstream. Check the complete local working-tree state, including untracked files. If the checkout is clean and the intended update is authorised, use `git pull --ff-only` (which fetches and only fast-forwards the established upstream), checking its immediate native exit status before running the validation. A clean status alone is not permission to switch branches or merge a divergent history. If the branch, remote, checkout, status or authority is uncertain, **stop** and give a bounded reconciliation instruction instead of silently choosing another revision. Never use `reset --hard`, `clean`, forced pulls, unattended rebases, overwrites or stashing as a freshness shortcut. If validating deliberately uncommitted work, a pinned revision or a specific review diff, **do not update the checkout**; instead identify and verify the exact revision under test. For non-repository operations, omit Git steps rather than adding irrelevant branch updates.

**Illustrative repository-validation template:** Replace the path and branch with independently verified task-specific values **before** offering the command for execution. This illustrates the *single-block delivery shape*, not a standing authorisation to change a checkout. The test command shown is AOS-specific; other repositories use their own verified validation entry point. Any failure stops the dependent test and prevents a false PASS.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $repository = 'C:\Path\To\Repository'
    $expectedBranch = 'EXPECTED_BRANCH'

    if ($expectedBranch -eq 'EXPECTED_BRANCH' -or -not (Test-Path -LiteralPath $repository -PathType Container)) {
        throw 'Supply the verified repository directory and validation branch.'
    }
    Set-Location -LiteralPath $repository

    $currentBranch = & git branch --show-current
    $branchExit = $LASTEXITCODE
    if ($branchExit -ne 0 -or $currentBranch -cne $expectedBranch) {
        throw 'Checked-out branch differs from the verified validation branch.'
    }

    $workingChanges = @(& git status --porcelain=v1 --untracked-files=normal)
    $statusExit = $LASTEXITCODE
    if ($statusExit -ne 0 -or $workingChanges.Count -gt 0) {
        throw 'Local changes or an unreadable working tree require owner reconciliation; no refresh performed.'
    }

    $upstream = & git rev-parse --abbrev-ref --symbolic-full-name '@{upstream}'
    $upstreamExit = $LASTEXITCODE
    if ($upstreamExit -ne 0 -or $upstream -cne "origin/$expectedBranch") {
        throw 'Tracked remote branch does not match the verified upstream.'
    }
    & git pull --ff-only
    $refreshExit = $LASTEXITCODE
    if ($refreshExit -ne 0) { throw "Safe branch refresh failed (exit $refreshExit)." }

    & python scripts/validate.py
    $validationExit = $LASTEXITCODE
    if ($validationExit -ne 0) { throw "AOS validation failed (exit $validationExit)." }
    Write-Output 'PASS: verified branch refreshed safely and AOS validation completed.'
}
```

The template is intentionally cautious: a non-clean checkout is a **stop**, not permission to erase work. Every actual owner-facing block must replace the placeholders with verified values and omit the refresh entirely when it is unnecessary or unsafe. Preserve the separately mandatory [downloaded-script execution-policy gate](#downloaded-powershell-scripts-and-execution-policy) whenever the block invokes a downloaded or ZIP-extracted `.ps1`.

### AWS CLI authentication and identity preflight

For owner-executable AWS procedures, including read-only resource inspection, identify the **actual execution environment**, approved authentication source, expected account, relevant principal/role constraints and target region. An authenticated CloudShell, WSL or CI process does not authenticate Windows PowerShell. Authentication establishes identity, not permission to mutate resources.

**Discover and retain the existing, non-secret authentication method.**

- Read any existing project-owned or owner-specific operator note first. Check `aws --version`, `aws configure list-profiles`, `aws configure list --profile PROFILE` and applicable **non-secret** settings, such as `aws configure get login_session --profile PROFILE`, `aws configure get sso_session --profile PROFILE`, `aws configure get sso_start_url --profile PROFILE` and the configured region/role. A missing `aws configure get` key can return a non-zero exit; distinguish this from a general discovery failure. Avoid displaying sensitive configuration, cache contents or unnecessary provider URLs.
- Distinguish **console credentials** with a `login_session` and `aws login --profile PROFILE` from **IAM Identity Center** using a `sso_session` or applicable legacy SSO fields and `aws sso login --profile PROFILE`. Assumed-role profiles, `credential_process`, environment credentials, instance/container credentials and CI federation follow their own previously established provider. The two interactive commands are not interchangeable.
- Verify **credential precedence**, including environment variables, shared credentials, profile chains and alternative config files. The presence of a profile name or `login_session` does not prove its effective credential source. Use `aws configure list --profile PROFILE` to inspect the resolved type/source and `aws sts get-caller-identity` to check the principal. If retained and current sources conflict or are ambiguous, **stop and diagnose**; never rewrite an existing profile or try other login mechanisms speculatively.
- Retain the verified profile/context name, provider, renewal command, expected account/region and applicable role/principal constraint, verification evidence/date and relevant CLI/precedence caveats. Put this in an **existing** project operator guide, handoff reference or owner-specific non-secret note, whichever already fits. Keep project-specific mappings outside this generic standards repository; do not create a mandatory registry. The note is guidance to verify afresh, **not** proof credentials are still valid. Never commit passwords, access keys, tokens, cookies, caches, browser authorisation URLs or private authentication payloads.

**Reuse, renew and verify.**

1. Verify the selected profile, actual source and intended region, then first attempt a non-mutating `aws sts get-caller-identity` using that context. Immediately check the native exit status, parse a complete response and compare the returned account plus the **effective ARN** to established account and relevant role/principal constraints. Reuse an already valid, correctly scoped session.
2. If a recognised expiry/absent-session diagnostic and the **verified provider** support renewal, use only its established command. Console-login requires AWS CLI **2.32.0 or later** and `aws login --profile PROFILE`; `--remote` is available for a cross-device browser flow and the overall session is finite (up to 12 hours). IAM Identity Center instead uses `aws sso login --profile PROFILE`. Another provider requires its own approved route. Do not silently switch credentials, use long-lived keys as a workaround or blindly retry after access denial.
3. After renewal, repeat the STS and credential-source checks. Stop before resource access on login failure, malformed/failed STS, unexpected account/role or ambiguous source/region. Recheck identity immediately before separately authorised consequential mutations, and on any role, environment or profile switch. Read-only diagnosis must **never** flow automatically into a write operation.
4. Execute dependent PowerShell 7.7 statements inside **one `& { ... }` block** (or a verified script), with `$ErrorActionPreference = 'Stop'` and immediate `$LASTEXITCODE` handling for each native command. A `throw` from a separately pasted interactive statement does not prevent later pasted statements from running. Stop after a failed prerequisite; never print PASS for failed or partial work, incomplete pagination or an unverified response. Preserve an uncertain mutation failure rather than retrying it automatically.

**PowerShell 7.7, existing console-login profile, read-only example.** Replace all four uppercase placeholders with verified existing values, and use only if a permitted read-only bucket metadata check is intended. If the operation is role-constrained, set `$expectedRole` to its exact expected assumed-role name; otherwise leave it empty only when a role constraint is genuinely unnecessary. This example does **not** configure credentials, inventory objects, authorise mutations or apply to an SSO profile.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $PSNativeCommandUseErrorActionPreference = $false # Expected native failures are checked through $LASTEXITCODE.
    $profile = 'EXISTING_LOGIN_PROFILE'
    $expectedAccount = 'EXPECTED_12_DIGIT_ACCOUNT'
    $expectedRegion = 'EXPECTED_REGION'
    $expectedRole = ''  # Set to the verified assumed-role name if constrained.
    $bucket = 'EXISTING_BUCKET_NAME'
    if ($profile -eq 'EXISTING_LOGIN_PROFILE' -or
        $expectedAccount -notmatch '^\d{12}$' -or
        $expectedRegion -eq 'EXPECTED_REGION' -or
        $bucket -eq 'EXISTING_BUCKET_NAME') {
        throw 'Supply the verified profile, account, region and bucket before execution.'
    }

    $null = Get-Command -Name 'aws' -ErrorAction Stop
    & aws --version
    $versionExit = $LASTEXITCODE
    if ($versionExit -ne 0) { throw "AWS CLI version check failed (exit $versionExit)." }
    $profiles = @(& aws configure list-profiles)
    $profilesExit = $LASTEXITCODE
    if ($profilesExit -ne 0 -or $profiles -cnotcontains $profile) {
        throw 'AWS profile discovery failed or the selected profile is missing.'
    }
    $loginSession = @(& aws configure get login_session --profile $profile)
    $configurationExit = $LASTEXITCODE
    if ($configurationExit -ne 0 -or -not (($loginSession | Out-String).Trim())) {
        throw 'The selected profile has no established console login_session.'
    }

    $identityOutput = @(& aws sts get-caller-identity --profile $profile --region $expectedRegion --output json 2>&1)
    $identityExit = $LASTEXITCODE

    if ($identityExit -ne 0) {
        $diagnostic = $identityOutput | Out-String
        if ($diagnostic -notmatch '(?is)(session has expired.*aws login|reauthenticate using .*aws login|ExpiredToken)') {
            throw 'Identity preflight failed without recognised console-login expiry; diagnose locally. No resource access ran.'
        }
        # An expired environment/shared credential can also report ExpiredToken.
        # Confirm the effective source before attempting a console-login renewal.
        $priorSource = @(& aws configure list --profile $profile 2>&1)
        $priorSourceExit = $LASTEXITCODE
        if ($priorSourceExit -eq 0) {
            $priorKeys = @($priorSource | Where-Object { $_ -match '^\s*access_key\s+' })
            if ($priorKeys.Count -ne 1 -or $priorKeys[0] -notmatch '\slogin\s*(:|$)') {
                throw 'Expired credentials are not from the established console-login provider.'
            }
        }
        elseif (($priorSource | Out-String) -notmatch '(?is)(session has expired.*aws login|reauthenticate using .*aws login)') {
            throw 'Credential-source discovery failed without confirmed console-login expiry.'
        }
        & aws login --profile $profile --region $expectedRegion
        $loginExit = $LASTEXITCODE
        if ($loginExit -ne 0) { throw "AWS console login failed (exit $loginExit)." }
        $identityOutput = @(& aws sts get-caller-identity --profile $profile --region $expectedRegion --output json)
        $identityExit = $LASTEXITCODE
    }
    if ($identityExit -ne 0) { throw "AWS STS verification failed (exit $identityExit)." }
    $identity = (($identityOutput | Out-String) | ConvertFrom-Json -ErrorAction Stop)
    if (-not $identity.Account -or -not $identity.Arn) { throw 'AWS identity response incomplete.' }
    if ([string]$identity.Account -cne $expectedAccount) {
        throw 'STOP: AWS account does not match the established account.'
    }
    if ($expectedRole) {
        $rolePattern = '^arn:aws[a-z-]*:sts::' + [regex]::Escape($expectedAccount) +
            ':assumed-role/' + [regex]::Escape($expectedRole) + '/[^/]+$'
        if ([string]$identity.Arn -cnotmatch $rolePattern) {
            throw 'STOP: AWS role does not match the established role.'
        }
    }

    # Verify resolved credential type after any renewal; do not log the rows.
    $credentialRows = @(& aws configure list --profile $profile)
    $sourceExit = $LASTEXITCODE
    if ($sourceExit -ne 0) { throw "Credential-source check failed (exit $sourceExit)." }
    $accessRows = @($credentialRows | Where-Object { $_ -match '^\s*access_key\s+' })
    if ($accessRows.Count -ne 1 -or $accessRows[0] -notmatch '\slogin\s*(:|$)') {
        throw 'Effective credentials are not from the expected console-login provider.'
    }

    & aws s3api head-bucket --profile $profile --region $expectedRegion --bucket $bucket --expected-bucket-owner $expectedAccount
    $resourceExit = $LASTEXITCODE
    if ($resourceExit -ne 0) { throw "Read-only bucket metadata check failed (exit $resourceExit)." }
    Write-Output 'PASS: AUTHENTICATED_IDENTITY_VERIFIED; READ_ONLY_DISCOVERY_COMPLETED (bucket metadata only).'
}
```

`head-bucket` returns no object inventory. A successful login is not STS verification, an STS check is not successful resource discovery, and read-only discovery is not restoration assurance. States such as `AUTHENTICATION_REQUIRED`, `AUTHENTICATION_FAILED`, `AUTHENTICATED_IDENTITY_VERIFIED`, `READ_ONLY_DISCOVERY_COMPLETED`, `OPERATION_BLOCKED` and `MUTATION_NOT_AUTHORISED` are useful descriptions, **not** a mandatory new evidence schema. Preserve observed versus owner-attested evidence and report only outcomes actually achieved.

**Validation boundary:** Source review and synthetic checks are not PowerShell 7.7 runtime acceptance or AWS access evidence. Test the valid/expired console-login and SSO paths, effective credential precedence, wrong account/role, login/STS/discovery failure, blocked signing policies and misleading sequential interactive continuation on synthetic fixtures where safe. Do not authenticate against or mutate production AWS just to test this generic guidance.

### Multiline Python from PowerShell 7.7

- For **substantial multiline Python**, especially source containing quotes, nested strings, replacement templates or generated code, **prefer a temporary BOM-free UTF-8 `.py` file executed by path**. Do not forward such text via `python -c $variable` unless that exact form has been verified in the supported environment. Simple one-line `-c` commands remain acceptable when reliably quoted. In MKE-QA-007, multiline `-c` lost embedded quotation marks and produced a Python `SyntaxError`; the temporary-file correction succeeded. This is an observed case, not proof that every `-c` invocation fails.
- Use a **single-quoted PowerShell here-string** for literal source; avoid additional escaping or interpolation. Preserve backslashes, single/double quotes, nested Python triple quotes, indentation and Unicode. Choose the Python interpreter explicitly, and never depend on an earlier command block's variables.
- Use a uniquely named temporary file with **exclusive creation** so another file cannot be silently overwritten. Write UTF-8 **without BOM**, invoke the interpreter using `&`, capture `$LASTEXITCODE` immediately, propagate failure, and delete the temporary file in `finally` for success and failure **only after this invocation successfully created it**. A failed exclusive open must never authorise deletion of an existing file. Do not report success after a Python syntax, patch or test failure. Use a repository script instead of a temporary file when the script is a maintained project artefact.

Copy this complete PowerShell 7.7 pattern, replacing `C:\Path\To\Repository` and `python` with the verified directory and interpreter (for example an explicit virtual-environment executable). The example creates only a temporary file, prints one value and deletes the file.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    Set-Location -LiteralPath 'C:\Path\To\Repository'
    $python = 'python'
    $null = Get-Command -Name $python -ErrorAction Stop

    $source = @'
text = "Double quotes; 'single quotes'; backslash \\; Unicode: café"
nested = """Triple-quoted text:
    indentation survives
"""
print(text)
print(nested)
'@

    # AOS-SYNTHETIC-SHARED-BEGIN
    function Invoke-AosTemporaryPython([string] $python, [string] $path, [string] $source) {
        $stream = $null
        $created = $false
        try {
            $stream = [System.IO.File]::Open(
                $path,
                [System.IO.FileMode]::CreateNew,
                [System.IO.FileAccess]::Write,
                [System.IO.FileShare]::None
            )
            $created = $true
            $writer = [System.IO.StreamWriter]::new(
                $stream,
                [System.Text.UTF8Encoding]::new($false)
            )
            try { $writer.Write($source) }
            finally { $writer.Dispose(); $stream = $null }

            & $python $path
            $exitCode = $LASTEXITCODE
            if ($exitCode -ne 0) {
                throw "Python execution failed (exit $exitCode)."
            }
        }
        finally {
            if ($null -ne $stream) { $stream.Dispose() }
            if ($created -and (Test-Path -LiteralPath $path)) {
                Remove-Item -LiteralPath $path -Force -ErrorAction Stop
            }
        }
    }
    # AOS-SYNTHETIC-SHARED-END

    $temporaryPath = Join-Path -Path ([System.IO.Path]::GetTempPath()) -ChildPath ([System.IO.Path]::GetRandomFileName() + '.py')
    Invoke-AosTemporaryPython $python $temporaryPath $source
    Write-Output 'Python execution succeeded.'
}
```

A collision from exclusive creation **must fail rather than overwrite**. Do not retry a potentially mutating script automatically. When editing repository Python source, first check the expected source pattern (including uniqueness) before replacement; compile the generated text before writing where practical. `compile()` checks syntax only, **not behaviour**. Keep patch-application results distinct from test results, and check each native command's exit code before another native invocation overwrites `$LASTEXITCODE`.

**Owner-executable PowerShell 7.7 regression check:** The [maintained synthetic fixture](../tests/temporary-file-ownership.ps1), invoked by the [repository validator](../scripts/validate.py), checks source fidelity, BOM-free encoding, successful cleanup, a deliberately pre-existing file's exact byte preservation, non-zero Python exit propagation, cleanup on failure and suppression of dependent work. The helper in the fixture must match the example above; the validator compares the marked source without executing extracted Markdown commands. The fixture creates only exclusively owned temporary files and runs synthetic Python, not owner workloads.

**Acceptance evidence:** The MKE-QA-007 owner-reported recovery applied the intended patch and passed 22/22 tests, with `git diff --check` passing. That observation does not establish execution of the generic example above. On a confirmed PowerShell 7.7 host, use the maintained synthetic fixture to validate source fidelity, deliberate non-zero Python failure, owned cleanup on both paths, preservation of pre-existing files and dependent-step suppression. Record host/runtime versions and actual results; without that host test, label the example **static-reviewed, runtime acceptance outstanding**.

### Structured data and subprocess boundaries

- For structured GitHub CLI or other native CLI payloads, build data objects and serialise JSON with `ConvertTo-Json -Depth` set for the actual nesting. Prefer a documented JSON file or stdin interface where it avoids fragile nested escaping; use individual CLI flags when their installed-version behaviour is verified. Do not assume all commands accept the same `--input`, stdin or JSON flags.
- PowerShell 7.7 supports `Set-Content -Encoding utf8NoBOM` for BOM-free UTF-8 output; for byte-exact output, `[System.IO.File]::WriteAllText($path, $json, [System.Text.UTF8Encoding]::new($false))` is also suitable. Check the downstream encoding contract and protect temporary payload files.
- If Node.js or Python is required, show the runtime invocation (for example, `& node 'script.mjs'` or `& python 'script.py'`), not source statements at a PowerShell prompt. In child processes, prefer argument-array execution without a shell (for example, Node.js `execFile` or Python `subprocess.run` with `shell=False`), explicit exit handling, bounded timeouts and restrained diagnostics.

### Encodings, integrity and safe operation

- Preserve each repository's `.gitattributes`, line-ending and byte-integrity contracts. Windows Git may translate LF/CRLF between committed blobs and working-tree files; do not silently rewrite entire files or normalise evidence files when making a focused edit.
- Distinguish **working-tree bytes** from **committed Git blob bytes**. For byte-exact SHA-256, hash the raw bytes of the specified source (for example, using `Get-FileHash -Algorithm SHA256` on a working-tree file or a raw binary extraction of the committed blob). A Git object ID or a text-decoded pipeline is not a substitute for an explicitly scoped byte SHA-256 check. Record which representation was verified.
- Honour Windows execution policy, script signing and enforced organisational controls. For downloaded `.ps1` files, apply the explicit, trust-checked, process-scoped invocation procedure below. Do not silently bypass a control or weaken permanent execution-policy settings.
- Separate **read-only diagnostics** from mutations; use noninteractive modes where supported, fail promptly on errors, constrain process duration and output volume, and redact credentials, tokens and sensitive responses. Do not presume a successful diagnostic grants authority for a subsequent write.

### Downloaded PowerShell scripts and execution policy

**Mandatory pre-delivery review gate (AOS-OPS-008):** Apply this checklist **before producing an owner-executable command block** for every downloaded or ZIP-extracted `.ps1`, including scripts created by the agent. Do not rely on a link, a later apology, the script's embedded checks or the downstream repository remembering this rule.

1. **Verify trust:** Identify source and delivery mechanism, ask the owner to inspect the actual downloaded script, supply/check an independent raw-file SHA-256 where available, and identify the concrete action authorised. A matching checksum proves byte identity, not safety or permission.
2. **Resolve host and policy:** Resolve the selected `pwsh.exe` application for **PowerShell 7.7 or newer 7.x**, then inspect that exact executable using `-NoProfile -NonInteractive -Command`. Check its native exit code, `Major = 7`, `Minor >= 7`, `PSEdition = Core` and policy scopes including `MachinePolicy` and `UserPolicy` for the intended execution environment. An ambiguous, missing or failed preflight is a stop condition. Never circumvent Group Policy or enterprise restrictions.
3. **Use the applicable approved invocation route:** Decisions 37/41 retain the deliberate new-process, source-checked, process-scoped rule, now using resolved `pwsh.exe -NoProfile -ExecutionPolicy Bypass -File ...` for inspected, authorised scripts **only where permitted**. When Group Policy scopes are defined or restrictions forbid that route, stop or use a separately verified organisation-approved signed/compliant route without circumventing policy. Never use a bare script call, dot-sourcing, permanent policy relaxation or unapproved elevation.
4. **Preserve the operation boundary:** If the script implements an audit-by-default mode, use its actual audit invocation. Only show `-WhatIf` if it supports that switch. Separate read-only inspection from mutation, require the applicable owner authority for apply, and do not automatically chain them after one download.
5. **Propagate errors:** Invoke the resolved `pwsh.exe` through a self-contained guarded block, capture `$LASTEXITCODE` immediately after each native invocation and stop on non-zero status. A command blocked before execution has performed no audit or apply; do not print a false PASS or run dependent work.
6. **Final output check:** Re-read each proposed runnable command block before sending. Confirm host, source, hash, policy/least-privilege boundary, `-NoProfile`, the approved process-scoped route or independently established compliant route, exact script path and arguments, immediate `$LASTEXITCODE`, clear stage separation and no unconditional success text. If the host/policy or script origin is unresolved, supply a read-only diagnostic instead of an executable mutation command.

**PowerShell 7.7 read-only example (after confirming the selected 7.7-or-newer 7.x host is installed and appropriate):** This deliberately stops until the operator replaces the placeholder with a trusted, independently supplied SHA-256 and inspects the downloaded script. Confirm that the process-scoped trusted-script route is permitted under all applicable enterprise restrictions before running this example. It assumes the script's documented default behaviour is read-only. The example does **not** authorise any apply operation.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $scriptPath = Join-Path $HOME 'Downloads\Verified-Operator-Script.ps1'
    $trustedSha256 = 'REPLACE_WITH_INDEPENDENTLY_TRUSTED_64_CHARACTER_SHA256'
    if ($trustedSha256 -notmatch '^[0-9a-fA-F]{64}$') {
        throw 'Supply an independently trusted 64-character SHA-256 checksum.'
    }
    if (-not (Test-Path -LiteralPath $scriptPath -PathType Leaf)) {
        throw 'Downloaded script is missing; inspect and verify its origin first.'
    }
    $hostExe = (Get-Command -Name 'pwsh.exe' -CommandType Application -ErrorAction Stop).Source
    $actual = (Get-FileHash -LiteralPath $scriptPath -Algorithm SHA256).Hash
    if ($actual -ine $trustedSha256) { throw 'Downloaded script checksum mismatch.' }
    $policyProbe = @'
$ErrorActionPreference = 'Stop'
[pscustomobject]@{
    Major = $PSVersionTable.PSVersion.Major
    Minor = $PSVersionTable.PSVersion.Minor
    Edition = $PSVersionTable.PSEdition
    MachinePolicy = [string](Get-ExecutionPolicy -Scope MachinePolicy)
    UserPolicy = [string](Get-ExecutionPolicy -Scope UserPolicy)
    EffectivePolicy = [string](Get-ExecutionPolicy)
} | ConvertTo-Json -Compress
'@
    $policyOutput = @(& $hostExe -NoProfile -NonInteractive -Command $policyProbe)
    $policyExit = $LASTEXITCODE
    if ($policyExit -ne 0) { throw "Target-host policy preflight failed (exit $policyExit)." }
    $policy = ($policyOutput -join [Environment]::NewLine) | ConvertFrom-Json -ErrorAction Stop
    $validPolicies = @('Undefined', 'Restricted', 'AllSigned', 'RemoteSigned', 'Unrestricted', 'Bypass', 'Default')
    if ($policy.Major -ne 7 -or $policy.Minor -lt 7 -or $policy.Edition -ne 'Core' -or
        $policy.MachinePolicy -notin $validPolicies -or $policy.UserPolicy -notin $validPolicies -or
        $policy.EffectivePolicy -notin $validPolicies) {
        throw 'Target-host version or policy evidence is missing or unexpected.'
    }
    if ($policy.MachinePolicy -ne 'Undefined' -or $policy.UserPolicy -ne 'Undefined') {
        throw 'An organisation-enforced policy applies; confirm the approved signed/compliant route.'
    }
    # Proceed only when the process-scoped trusted-script route is organisation-approved.
    & $hostExe -NoProfile -ExecutionPolicy Bypass -File $scriptPath
    $exitCode = $LASTEXITCODE
    if ($exitCode -ne 0) { throw "Read-only script audit failed (exit $exitCode)." }
    Write-Output 'PASS: Approved read-only script invocation completed.'
}
```

For PowerShell 7.7-or-newer `pwsh.exe`, require `Major = 7`, `Minor >= 7` and `Edition = Core` in the target-host probe. Reconfirm permitted policy and organisational requirements; a successful probe alone does not authorise executing a script.

**Separately authorised apply:** Only when the inspected script documents `-Apply` and the owner expressly authorises that mutation, construct a **new self-contained** PowerShell 7.7 invocation repeating source, checksum, host, policy and exit-code checks, with `-Apply`. Never append mutation to the read-only audit or treat that result as proof that apply ran.

**Why this is generic:** A downloaded PowerShell script may be blocked by local execution policy. A process-scoped override is an invocation choice for an already trusted and authorised script, not a signature, a security guarantee, an elevation mechanism or permission to defeat enforced organisational policy.

## Validation and completion

- Prefer tests of required observable behaviour and interfaces over incidental source layout; assess contract and test impacts before changing an interface. Reuse evidence only when inputs, dependencies and conditions remain applicable; refresh time-sensitive observations. Validation does not itself authorise an operational action.
- Validate what changed at the lowest sufficient level: review the diff, targeted tests or lint, plus broader checks only when risk, affected dependencies or repository requirements warrant them.
- Before declaring completion, state what was actually changed and verified. Never turn an unexecuted check, simulated command or old receipt into a new PASS.
- Where a task exposes a substantive design choice, recommend an approach with a reason and the principal trade-off; do not request permission for routine implementation details.
