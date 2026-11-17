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
- Use Australian English for user-facing explanations, narrative documentation, and the names and content of artefacts you create (identifiers, field names, enum values, file names, comments and prose), for example `organisation` and `optimisation`. Keep the original spelling of proper nouns, external product, API, protocol and standard names, quoted material, and any project or audience convention that requires another spelling. Check existing identifiers before renaming, because renaming a public name is a compatibility change.

## Windows shell and native CLI execution

These are portable engineering defaults, not a replacement for stricter repository, client or platform requirements.

### PowerShell 5.1 baseline

- Unless the actual Windows shell is explicitly established otherwise, write Windows commands for **Windows PowerShell 5.1**. Check available executables and CLI versions rather than assuming PowerShell 7, Bash, WSL or a particular tool option.
- Provide **complete, labelled, directly executable** command blocks with a clear working directory, inputs and expected side effects. Do not rely on prior variables or a fragment of a previous block. Never present JavaScript, Python, Bash syntax or JSON as executable PowerShell; save the source to a file or invoke its actual runtime.
- Use PowerShell block syntax: `if (condition) { ... } elseif (condition) { ... } else { ... }`; define functions with `function Name { ... }` and keep variables in their intended scope. Do not use PowerShell 7-only operators such as `&&`, `||`, `??`, `?.` or the ternary operator without verified support.
- Set the working directory explicitly with `Set-Location -LiteralPath`. Quote paths containing spaces, prefer `-LiteralPath` for filesystem cmdlets, and use the call operator `&` for executable paths. Pass native arguments as separate array elements rather than constructing a command string to evaluate. Check quoting and interpolation at the **PowerShell-to-native-process boundary**, not as if Bash rules applied.
- For PowerShell cmdlets, use `-ErrorAction Stop` or appropriately scoped `$ErrorActionPreference = 'Stop'` when errors must terminate. For **native executables**, capture and check `$LASTEXITCODE` immediately after the invocation; PowerShell 5.1 does not reliably convert non-zero native exit codes into terminating exceptions. Do not treat `$ErrorActionPreference` or a later `$?` as a substitute.

- For dependent operator commands, enclose the entire dependency chain in one `& { ... }` block or a verified script. An earlier exception in separately pasted statements does not reliably prevent later statements from executing. No terminal PASS unless all required steps succeed.

A minimal, read-only Windows PowerShell 5.1 example (requires Git on `PATH`):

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
4. Execute dependent PowerShell 5.1 statements inside **one `& { ... }` block** (or a verified script), with `$ErrorActionPreference = 'Stop'` and immediate `$LASTEXITCODE` handling for each native command. A `throw` from a separately pasted interactive statement does not prevent later pasted statements from running. Stop after a failed prerequisite; never print PASS for failed or partial work, incomplete pagination or an unverified response. Preserve an uncertain mutation failure rather than retrying it automatically.

**PowerShell 5.1, existing console-login profile, read-only example.** Replace all four uppercase placeholders with verified existing values, and use only if a permitted read-only bucket metadata check is intended. If the operation is role-constrained, set `$expectedRole` to its exact expected assumed-role name; otherwise leave it empty only when a role constraint is genuinely unnecessary. This example does **not** configure credentials, inventory objects, authorise mutations or apply to an SSO profile.

```powershell
& {
    $ErrorActionPreference = 'Stop'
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

    # Windows PowerShell 5.1 can treat redirected native stderr as an error.
    $ErrorActionPreference = 'Continue'
    try {
        $identityOutput = @(& aws sts get-caller-identity --profile $profile --region $expectedRegion --output json 2>&1)
        $identityExit = $LASTEXITCODE
    }
    finally { $ErrorActionPreference = 'Stop' }

    if ($identityExit -ne 0) {
        $diagnostic = $identityOutput | Out-String
        if ($diagnostic -notmatch '(?is)(session has expired.*aws login|reauthenticate using .*aws login|ExpiredToken)') {
            throw 'Identity preflight failed without recognised console-login expiry; diagnose locally. No resource access ran.'
        }
        # An expired environment/shared credential can also report ExpiredToken.
        # Confirm the effective source before attempting a console-login renewal.
        $ErrorActionPreference = 'Continue'
        try {
            $priorSource = @(& aws configure list --profile $profile 2>&1)
            $priorSourceExit = $LASTEXITCODE
        }
        finally { $ErrorActionPreference = 'Stop' }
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

**Validation boundary:** Source review and synthetic checks are not Windows PowerShell 5.1 runtime acceptance or AWS access evidence. Test the valid/expired console-login and SSO paths, effective credential precedence, wrong account/role, login/STS/discovery failure, blocked signing policies and misleading sequential interactive continuation on synthetic fixtures where safe. Do not authenticate against or mutate production AWS just to test this generic guidance.

### Multiline Python from Windows PowerShell 5.1

- For **substantial multiline Python**, especially source containing quotes, nested strings, replacement templates or generated code, **prefer a temporary BOM-free UTF-8 `.py` file executed by path**. Do not forward such text via `python -c $variable` unless that exact form has been verified in the supported environment. Simple one-line `-c` commands remain acceptable when reliably quoted. In MKE-QA-007, multiline `-c` lost embedded quotation marks and produced a Python `SyntaxError`; the temporary-file correction succeeded. This is an observed case, not proof that every `-c` invocation fails.
- Use a **single-quoted PowerShell here-string** for literal source; avoid additional escaping or interpolation. Preserve backslashes, single/double quotes, nested Python triple quotes, indentation and Unicode. Choose the Python interpreter explicitly, and never depend on an earlier command block's variables.
- Use a uniquely named temporary file with **exclusive creation** so another file cannot be silently overwritten. Write UTF-8 **without BOM**, invoke the interpreter using `&`, capture `$LASTEXITCODE` immediately, propagate failure, and delete the temporary file in `finally` for success and failure. Do not report success after a Python syntax, patch or test failure. Use a repository script instead of a temporary file when the script is a maintained project artefact.

Copy this complete Windows PowerShell 5.1 pattern, replacing `C:\Path\To\Repository` and `python` with the verified directory and interpreter (for example an explicit virtual-environment executable). The example creates only a temporary file, prints one value and deletes the file.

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

    $temporaryPath = Join-Path -Path ([System.IO.Path]::GetTempPath()) -ChildPath ([System.IO.Path]::GetRandomFileName() + '.py')
    $stream = $null
    try {
        $stream = [System.IO.File]::Open(
            $temporaryPath,
            [System.IO.FileMode]::CreateNew,
            [System.IO.FileAccess]::Write,
            [System.IO.FileShare]::None
        )
        $writer = [System.IO.StreamWriter]::new(
            $stream,
            [System.Text.UTF8Encoding]::new($false)
        )
        try {
            $writer.Write($source)
        }
        finally {
            $writer.Dispose()
            $stream = $null
        }

        & $python $temporaryPath
        $pythonExitCode = $LASTEXITCODE
        if ($pythonExitCode -ne 0) {
            throw "Python execution failed (exit $pythonExitCode)."
        }
        Write-Output 'Python execution succeeded.'
    }
    finally {
        if ($null -ne $stream) { $stream.Dispose() }
        if (Test-Path -LiteralPath $temporaryPath) {
            Remove-Item -LiteralPath $temporaryPath -Force
        }
    }
}
```

A collision from exclusive creation **must fail rather than overwrite**. Do not retry a potentially mutating script automatically. When editing repository Python source, first check the expected source pattern (including uniqueness) before replacement; compile the generated text before writing where practical. `compile()` checks syntax only, **not behaviour**. Keep patch-application results distinct from test results, and check each native command's exit code before another native invocation overwrites `$LASTEXITCODE`.

**Owner-executable PowerShell 5.1 regression check:** Run the block below in Windows PowerShell 5.1 with `python` available on `PATH` (or substitute the verified interpreter path). It creates temporary files only, verifies the input byte encoding and collision protection, executes a successful source-fidelity assertion, checks a deliberate Python failure's actual exit status and asserts cleanup after both executions. The helper is deliberately local to this block.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $python = 'python'
    $null = Get-Command -Name $python -ErrorAction Stop

    function Invoke-PythonFixture([string] $source, [int] $expectedExit) {
        $path = Join-Path ([System.IO.Path]::GetTempPath()) ([System.IO.Path]::GetRandomFileName() + '.py')
        $stream = $null
        $exitCode = $null
        try {
            $stream = [System.IO.File]::Open($path, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write, [System.IO.FileShare]::None)
            $writer = [System.IO.StreamWriter]::new($stream, [System.Text.UTF8Encoding]::new($false))
            try { $writer.Write($source) }
            finally { $writer.Dispose(); $stream = $null }

            $bytes = [System.IO.File]::ReadAllBytes($path)
            if ($bytes.Length -ge 3 -and $bytes[0] -eq 239 -and $bytes[1] -eq 187 -and $bytes[2] -eq 191) {
                throw 'Unexpected UTF-8 BOM'
            }
            $collisionRejected = $false
            try {
                $duplicate = [System.IO.File]::Open($path, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write, [System.IO.FileShare]::None)
                $duplicate.Dispose()
            }
            catch [System.IO.IOException] { $collisionRejected = $true }
            if (-not $collisionRejected) { throw 'Exclusive-create collision not rejected' }

            & $python $path
            $exitCode = $LASTEXITCODE
            if ($exitCode -ne $expectedExit) {
                throw "Expected Python exit $expectedExit, received $exitCode"
            }
        }
        finally {
            if ($null -ne $stream) { $stream.Dispose() }
            if (Test-Path -LiteralPath $path) { Remove-Item -LiteralPath $path -Force }
            if (Test-Path -LiteralPath $path) { throw 'Temporary file cleanup failed' }
        }
    }

    $success = @'
text = "Double quotes, 'single quotes', backslash \\, Unicode café"
nested = """Triple-quoted:
    indentation survives
"""
assert "'single quotes'" in text
assert "café" in text
assert "\\" in text
assert nested.splitlines()[1] == "    indentation survives"
'@
    Invoke-PythonFixture $success 0
    Invoke-PythonFixture 'raise SystemExit(7)' 7
    Write-Output 'PASS: source fidelity, BOM-free encoding, collision protection, exit handling and both cleanups'
}
```

**Acceptance evidence:** The MKE-QA-007 owner-reported recovery applied the intended patch and passed 22/22 tests, with `git diff --check` passing. That observation does not establish execution of the generic example above. On a Windows PowerShell 5.1 host, validate source fidelity (single/double/triple quotes, backslashes, indentation and Unicode), deliberate non-zero Python failure, cleanup on both paths and exclusive-create collision behaviour. Record host/runtime versions and actual results; without that host test, label the example **static-reviewed, runtime acceptance outstanding**.

### Structured data and subprocess boundaries

- For structured GitHub CLI or other native CLI payloads, build data objects and serialise JSON with `ConvertTo-Json -Depth` set for the actual nesting. Prefer a documented JSON file or stdin interface where it avoids fragile nested escaping; use individual CLI flags when their installed-version behaviour is verified. Do not assume all commands accept the same `--input`, stdin or JSON flags.
- On Windows PowerShell 5.1, `Set-Content -Encoding utf8` writes a UTF-8 BOM. When a tool requires BOM-free UTF-8, use `[System.IO.File]::WriteAllText($path, $json, (New-Object -TypeName System.Text.UTF8Encoding -ArgumentList $false))` with an explicitly chosen path. Secure and clean up temporary payload files; avoid putting secrets in command lines, persisted files or diagnostic logs.
- If Node.js or Python is required, show the runtime invocation (for example, `& node 'script.mjs'` or `& python 'script.py'`), not source statements at a PowerShell prompt. In child processes, prefer argument-array execution without a shell (for example, Node.js `execFile` or Python `subprocess.run` with `shell=False`), explicit exit handling, bounded timeouts and restrained diagnostics.

### Encodings, integrity and safe operation

- Preserve each repository's `.gitattributes`, line-ending and byte-integrity contracts. Windows Git may translate LF/CRLF between committed blobs and working-tree files; do not silently rewrite entire files or normalise evidence files when making a focused edit.
- Distinguish **working-tree bytes** from **committed Git blob bytes**. For byte-exact SHA-256, hash the raw bytes of the specified source (for example, using `Get-FileHash -Algorithm SHA256` on a working-tree file or a raw binary extraction of the committed blob). A Git object ID or a text-decoded pipeline is not a substitute for an explicitly scoped byte SHA-256 check. Record which representation was verified.
- Honour Windows execution policy, script signing and enforced organisational controls. For downloaded `.ps1` files, apply the explicit, trust-checked, process-scoped invocation procedure below. Do not silently bypass a control or weaken permanent execution-policy settings.
- Separate **read-only diagnostics** from mutations; use noninteractive modes where supported, fail promptly on errors, constrain process duration and output volume, and redact credentials, tokens and sensitive responses. Do not presume a successful diagnostic grants authority for a subsequent write.

### Downloaded PowerShell scripts and execution policy

**Mandatory pre-delivery review gate (AOS-OPS-008):** Apply this checklist **before producing an owner-executable command block** for every downloaded or ZIP-extracted `.ps1`, including scripts created by the agent. Do not rely on a link, a later apology, the script's embedded checks or the downstream repository remembering this rule.

1. **Verify trust:** Identify source and delivery mechanism, ask the owner to inspect the actual downloaded script, supply/check an independent raw-file SHA-256 where available, and identify the concrete action authorised. A matching checksum proves byte identity, not safety or permission.
2. **Resolve host and policy:** Use `powershell.exe` for the Windows PowerShell 5.1 baseline or `pwsh.exe` when PowerShell 7 is explicitly confirmed and required. Inspect `Get-ExecutionPolicy -List` if signature enforcement is relevant. An enforced `MachinePolicy` or `UserPolicy` that prohibits the chosen method is a **stop condition**, never a reason to defeat Group Policy.
3. **Use a deliberate new-process invocation:** For the verified, inspected and authorised script, provide `powershell.exe -NoProfile -ExecutionPolicy Bypass -File ...` or the corresponding confirmed `pwsh.exe -NoProfile -ExecutionPolicy Bypass -File ...` in **every executable audit/preview and apply example**. Do **not** leave `& $script`, `./script.ps1`, dot-sourcing, a bare `-File` or a permanent `Set-ExecutionPolicy` change as the sole execution route. The switch is **process-scoped only**, not proof of safety, bypass of enforced organisational policy or a privilege increase.
4. **Preserve the operation boundary:** If the script implements an audit-by-default mode, use its actual audit invocation. Only show `-WhatIf` if it supports that switch. Separate read-only inspection from mutation, require the applicable owner authority for apply, and do not automatically chain them after one download.
5. **Propagate errors:** Invoke external `powershell.exe`/`pwsh.exe` through a self-contained guarded PowerShell block, capture `$LASTEXITCODE` immediately after each native invocation, and stop on non-zero exit. A command blocked before execution has performed **no audit or apply**; do not print a manual PASS or run subsequent steps as though it succeeded.
6. **Final output check:** Re-read each proposed runnable command block before sending. Confirm host, source, hash, policy/least-privilege boundary, `-NoProfile`, process-scoped `-ExecutionPolicy`, exact script path and arguments, immediate `$LASTEXITCODE`, clear stage separation and no unconditional success text. If the host/policy or script origin is unresolved, supply a read-only diagnostic instead of an executable mutation command.

**PowerShell 7 example (only where PowerShell 7 is confirmed):** A downloaded script that audits with no arguments and mutates only with its documented `-Apply` switch needs **two separate guarded invocations**. The example below shows the *audit only*; do not append `-Apply` automatically.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $scriptPath = Join-Path $HOME 'Downloads\Verified-Operator-Script.ps1'
    $trustedSha256 = 'REPLACE_WITH_INDEPENDENTLY_TRUSTED_64_CHARACTER_SHA256'
    if ($trustedSha256 -notmatch '^[0-9a-fA-F]{64}- When providing **execution commands for a downloaded Windows PowerShell `.ps1`** (including scripts extracted from a ZIP), do **not** present a bare `.\Script.ps1` invocation as the only runnable instruction. For a **trusted, inspected, owner-authorised** script, provide the explicit, **process-scoped** Windows PowerShell 5.1 form `powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\Script.ps1'`. Include this form consistently in both preview and actual execution statements. Keep the full working directory, script path and required arguments visible.
- Before recommending that invocation, identify the script's origin and trust boundary. Advise inspection of the script and comparison of a supplied trusted SHA-256 checksum where available. The policy override does **not** validate the script, make it safe, or authorise any action. Do not silently execute it, use this path for untrusted code, or propose permanent `Set-ExecutionPolicy` changes merely to make an example work.
- Explain that `-ExecutionPolicy Bypass` affects the **new PowerShell process only** and does not grant administrator privileges. Do not recommend `Run as administrator`, `Start-Process -Verb RunAs` or elevation unless the script's required filesystem or system operations actually need it and the user has authorised the escalation.
- Provide `-WhatIf` as a preview **only if the particular script supports it** (for example, `[CmdletBinding(SupportsShouldProcess = $true)]`). Show preview and write commands separately, with explicit confirmation required by the actual task's authority boundary. Check `$LASTEXITCODE` immediately after invoking `powershell.exe` in Windows PowerShell 5.1.
- If an organisational `MachinePolicy` or `UserPolicy` enforces signing or otherwise prevents the process-scoped option, **do not attempt to defeat it**. Use a properly signed script or the administrator-approved compliant execution route. Prefer explicit, narrow scope over persistent policy changes.

Example for an already verified, downloaded import script. Replace the example directory and script name with the actual local values; use the first block only when the script implements `-WhatIf`:

```powershell
# Preview only, for a script with SupportsShouldProcess.
& {
    $ErrorActionPreference = 'Stop'
    Set-Location -LiteralPath 'C:\Path\To\Verified\Download'
    & powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\Trusted-Import.ps1' -WhatIf
    $exitCode = $LASTEXITCODE
    if ($exitCode -ne 0) { throw "PowerShell preview failed (exit $exitCode)." }
}
```

```powershell
# Execute only after reviewing the script and preview and confirming authorisation.
& {
    $ErrorActionPreference = 'Stop'
    Set-Location -LiteralPath 'C:\Path\To\Verified\Download'
    & powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\Trusted-Import.ps1'
    $exitCode = $LASTEXITCODE
    if ($exitCode -ne 0) { throw "PowerShell script failed (exit $exitCode)." }
}
```

**Why this is generic:** Many Windows environments block unsigned downloaded `.ps1` scripts by default. The example must make the execution-policy requirement visible while retaining least privilege and respecting higher-priority enterprise policy. This is an **invocation guideline**, not a requirement to sign every personal script, a security-policy waiver, or permission to run scripts without inspection.

## Validation and completion

- Prefer tests of required observable behaviour and interfaces over incidental source layout; assess contract and test impacts before changing an interface. Reuse evidence only when inputs, dependencies and conditions remain applicable; refresh time-sensitive observations. Validation does not itself authorise an operational action.
- Validate what changed at the lowest sufficient level: review the diff, targeted tests or lint, plus broader checks only when risk, affected dependencies or repository requirements warrant them.
- Before declaring completion, state what was actually changed and verified. Never turn an unexecuted check, simulated command or old receipt into a new PASS.
- Where a task exposes a substantive design choice, recommend an approach with a reason and the principal trade-off; do not request permission for routine implementation details.
) { throw 'Trusted checksum not provided.' }
    $actual = (Get-FileHash -LiteralPath $scriptPath -Algorithm SHA256).Hash
    if ($actual -ine $trustedSha256) { throw 'Downloaded script checksum mismatch.' }
    $enforced = @(Get-ExecutionPolicy -List | Where-Object {
        $_.Scope -in @('MachinePolicy', 'UserPolicy') -and
        $_.ExecutionPolicy -ne 'Undefined'
    })
    if ($enforced.Count -gt 0) {
        throw 'Organisation-enforced execution policy: use a signed or approved route.'
    }
    & pwsh.exe -NoProfile -ExecutionPolicy Bypass -File $scriptPath
    $exitCode = $LASTEXITCODE
    if ($exitCode -ne 0) { throw "Read-only audit failed (exit $exitCode)." }
    Write-Output 'PASS: Downloaded script audit completed successfully.'
}
```

For a separately authorised apply, use a **new self-contained block** repeating the same checksum, policy and host checks, with `& pwsh.exe -NoProfile -ExecutionPolicy Bypass -File $scriptPath -Apply` (only when the actual script supports `-Apply`). Capture `$LASTEXITCODE` immediately and do not report completion if it is non-zero. Never treat the audit PASS alone as proof the apply ran.
- When providing **execution commands for a downloaded Windows PowerShell `.ps1`** (including scripts extracted from a ZIP), do **not** present a bare `.\Script.ps1` invocation as the only runnable instruction. For a **trusted, inspected, owner-authorised** script, provide the explicit, **process-scoped** Windows PowerShell 5.1 form `powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\Script.ps1'`. Include this form consistently in both preview and actual execution statements. Keep the full working directory, script path and required arguments visible.
- Before recommending that invocation, identify the script's origin and trust boundary. Advise inspection of the script and comparison of a supplied trusted SHA-256 checksum where available. The policy override does **not** validate the script, make it safe, or authorise any action. Do not silently execute it, use this path for untrusted code, or propose permanent `Set-ExecutionPolicy` changes merely to make an example work.
- Explain that `-ExecutionPolicy Bypass` affects the **new PowerShell process only** and does not grant administrator privileges. Do not recommend `Run as administrator`, `Start-Process -Verb RunAs` or elevation unless the script's required filesystem or system operations actually need it and the user has authorised the escalation.
- Provide `-WhatIf` as a preview **only if the particular script supports it** (for example, `[CmdletBinding(SupportsShouldProcess = $true)]`). Show preview and write commands separately, with explicit confirmation required by the actual task's authority boundary. Check `$LASTEXITCODE` immediately after invoking `powershell.exe` in Windows PowerShell 5.1.
- If an organisational `MachinePolicy` or `UserPolicy` enforces signing or otherwise prevents the process-scoped option, **do not attempt to defeat it**. Use a properly signed script or the administrator-approved compliant execution route. Prefer explicit, narrow scope over persistent policy changes.

Example for an already verified, downloaded import script. Replace the example directory and script name with the actual local values; use the first block only when the script implements `-WhatIf`:

```powershell
# Preview only, for a script with SupportsShouldProcess.
& {
    $ErrorActionPreference = 'Stop'
    Set-Location -LiteralPath 'C:\Path\To\Verified\Download'
    & powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\Trusted-Import.ps1' -WhatIf
    $exitCode = $LASTEXITCODE
    if ($exitCode -ne 0) { throw "PowerShell preview failed (exit $exitCode)." }
}
```

```powershell
# Execute only after reviewing the script and preview and confirming authorisation.
& {
    $ErrorActionPreference = 'Stop'
    Set-Location -LiteralPath 'C:\Path\To\Verified\Download'
    & powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\Trusted-Import.ps1'
    $exitCode = $LASTEXITCODE
    if ($exitCode -ne 0) { throw "PowerShell script failed (exit $exitCode)." }
}
```

**Why this is generic:** Many Windows environments block unsigned downloaded `.ps1` scripts by default. The example must make the execution-policy requirement visible while retaining least privilege and respecting higher-priority enterprise policy. This is an **invocation guideline**, not a requirement to sign every personal script, a security-policy waiver, or permission to run scripts without inspection.

## Validation and completion

- Prefer tests of required observable behaviour and interfaces over incidental source layout; assess contract and test impacts before changing an interface. Reuse evidence only when inputs, dependencies and conditions remain applicable; refresh time-sensitive observations. Validation does not itself authorise an operational action.
- Validate what changed at the lowest sufficient level: review the diff, targeted tests or lint, plus broader checks only when risk, affected dependencies or repository requirements warrant them.
- Before declaring completion, state what was actually changed and verified. Never turn an unexecuted check, simulated command or old receipt into a new PASS.
- Where a task exposes a substantive design choice, recommend an approach with a reason and the principal trade-off; do not request permission for routine implementation details.
