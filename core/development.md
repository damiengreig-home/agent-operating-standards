# Personal development standards

**Authority:** User-generic defaults. Project engineering conventions, contracts and required checks remain authoritative for their scope.

## Working standards

- Establish the requested outcome, actual repository state, constraints and existing patterns before making material changes. Do not repeat discovery already supported by reliable current evidence.
- Prefer the smallest coherent, maintainable change. Favour clarity, simple interfaces, consistent naming and local conventions over abstractions, frameworks or dependencies introduced for hypothetical reuse.
- Preserve existing behaviour and contracts unless an authorised outcome requires changing them. Identify compatibility and migration consequences before changing public interfaces, data contracts or persisted structures.
- Do not silently weaken production checks, tests, security controls or an accepted design to obtain a passing result.
- Keep changes focused: avoid opportunistic refactors, cosmetic rewrites and unrelated documentation churn. Leave incidental problems as succinct recommendations unless they block the task.
- Update documentation and tests when behaviour or its operating contract materially changes, not as an automatic paperwork requirement on every edit.
- Use Australian English for user-facing explanations, narrative documentation, and the names and content of artefacts you create (identifiers, field names, enum values, file names, comments and prose), for example `organisation` and `optimisation`. Keep the original spelling of proper nouns, external product, API, protocol and standard names, quoted material, and any project or audience convention that requires another spelling. Check existing identifiers before renaming, because renaming a public name is a compatibility change.

## Windows shell and native CLI execution

These are portable engineering defaults, not a replacement for stricter repository, client or platform requirements.

### PowerShell 5.1 baseline

- Unless the actual Windows shell is explicitly established otherwise, write Windows commands for **Windows PowerShell 5.1**. Check available executables and CLI versions rather than assuming PowerShell 7, Bash, WSL or a particular tool option.
- Provide **complete, labelled, directly executable** command blocks with a clear working directory, inputs and expected side effects. Do not rely on prior variables or a fragment of a previous block. Never present JavaScript, Python, Bash syntax or JSON as executable PowerShell; save the source to a file or invoke its actual runtime.
- Use PowerShell block syntax: `if (condition) { ... } elseif (condition) { ... } else { ... }`; define functions with `function Name { ... }` and keep variables in their intended scope. Do not use PowerShell 7-only operators such as `&&`, `||`, `??`, `?.` or the ternary operator without verified support.
- Set the working directory explicitly with `Set-Location -LiteralPath`. Quote paths containing spaces, prefer `-LiteralPath` for filesystem cmdlets, and use the call operator `&` for executable paths. Pass native arguments as separate array elements rather than constructing a command string to evaluate. Check quoting and interpolation at the **PowerShell-to-native-process boundary**, not as if Bash rules applied.
- For PowerShell cmdlets, use `-ErrorAction Stop` or appropriately scoped `$ErrorActionPreference = 'Stop'` when errors must terminate. For **native executables**, capture and check `$LASTEXITCODE` immediately after the invocation; PowerShell 5.1 does not reliably convert non-zero native exit codes into terminating exceptions. Do not treat `$ErrorActionPreference` or a later `$?` as a substitute.

A minimal, read-only Windows PowerShell 5.1 example (requires Git on `PATH`):

```powershell
$ErrorActionPreference = 'Stop'
$exe = 'git'
$cliArgs = @('--version')
& $exe @cliArgs
$exitCode = $LASTEXITCODE
if ($exitCode -ne 0) {
    throw "Git version check failed (exit $exitCode)."
} else {
    Write-Output 'Git CLI available.'
}
```

### AWS CLI authentication and identity preflight

For **owner-executable AWS CLI procedures**, including read-only resource inspections, authentication is a prerequisite rather than an assumed property of the shell. Before giving resource commands, identify the actual execution environment, intended account, relevant role (if constrained), the existing approved credential mechanism and any explicit profile. Do not infer that an authenticated GitHub Actions runner, CloudShell session, WSL shell or other terminal authenticates Windows PowerShell. Do not invent profile names, roles, providers or account IDs.

- Check that `aws` is available, then obtain `aws sts get-caller-identity` using the *selected* profile/context. Immediately check the native exit code, then verify valid, complete identity output and compare `Account` with the expected account. Where role-specific authority is required, compare the established expected role to the effective STS ARN using an appropriately constrained check. A correct account by itself does not prove API permissions.
- If identity is unavailable or the session has expired, use **only the already established approved mechanism**. For an existing IAM Identity Center (SSO) profile, run `aws sso login --profile PROFILE` and then repeat the STS check. For an existing approved browser-based `aws login` setup or third-party role provider, follow its verified, version-compatible documented procedure, not an SSO substitute. CloudShell uses its own established execution identity; GitHub Actions OIDC uses its configured job identity. Neither warrants a new local login. If the authentication method is unknown, **stop with a setup decision**, not a guessed `aws configure`, long-lived key or silent profile switch.
- Keep a coherent sequence in one PowerShell 5.1 block where practicable: CLI preflight, optional supported interactive login, identity/account/role validation, requested operation, immediate `$LASTEXITCODE` check, then validated output processing. A failed authentication, wrong identity, denied API, malformed response or incomplete pagination must not be reported as an empty resource. An actual empty inventory requires a successful API response and complete pagination.
- Do not print/persist access keys, secret keys, session tokens, credential environment variables or authentication cache contents. Keep diagnostics narrowly scoped to the operation and sanitise evidence before sharing. Authentication is **not** owner approval for S3 writes/deletions, CloudFront changes, IAM changes, deployments, restoration or any other production mutation. Preserve separate project and owner authority.
- Reuse a valid correctly scoped session rather than forcing another login. Revalidate after a profile/role/environment switch, prolonged operation or material identity uncertainty. When using a paginated API, use the CLI's verified complete pagination behaviour or explicitly iterate every page before asserting completeness. Never conceal a failed page or parse partial output as a complete inventory.

**Windows PowerShell 5.1, existing IAM Identity Center profile, read-only example.** Replace all three uppercase placeholders with **verified existing values** before use. This block is *not* a credential-configuration procedure and will stop if the profile is unknown. Login opens the provider's established interactive flow only when STS preflight fails. The example requests S3 bucket metadata, not an inventory. Do not run it without the task's permitted AWS read authority.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $profile = 'EXISTING_SSO_PROFILE'
    $expectedAccount = 'EXPECTED_12_DIGIT_ACCOUNT'
    $bucket = 'EXISTING_BUCKET_NAME'
    if ($profile -eq 'EXISTING_SSO_PROFILE' -or
        $expectedAccount -notmatch '^\d{12}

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

- When providing **execution commands for a downloaded Windows PowerShell `.ps1`** (including scripts extracted from a ZIP), do **not** present a bare `.\Script.ps1` invocation as the only runnable instruction. For a **trusted, inspected, owner-authorised** script, provide the explicit, **process-scoped** Windows PowerShell 5.1 form `powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\Script.ps1'`. Include this form consistently in both preview and actual execution statements. Keep the full working directory, script path and required arguments visible.
- Before recommending that invocation, identify the script's origin and trust boundary. Advise inspection of the script and comparison of a supplied trusted SHA-256 checksum where available. The policy override does **not** validate the script, make it safe, or authorise any action. Do not silently execute it, use this path for untrusted code, or propose permanent `Set-ExecutionPolicy` changes merely to make an example work.
- Explain that `-ExecutionPolicy Bypass` affects the **new PowerShell process only** and does not grant administrator privileges. Do not recommend `Run as administrator`, `Start-Process -Verb RunAs` or elevation unless the script's required filesystem or system operations actually need it and the user has authorised the escalation.
- Provide `-WhatIf` as a preview **only if the particular script supports it** (for example, `[CmdletBinding(SupportsShouldProcess = $true)]`). Show preview and write commands separately, with explicit confirmation required by the actual task's authority boundary. Check `$LASTEXITCODE` immediately after invoking `powershell.exe` in Windows PowerShell 5.1.
- If an organisational `MachinePolicy` or `UserPolicy` enforces signing or otherwise prevents the process-scoped option, **do not attempt to defeat it**. Use a properly signed script or the administrator-approved compliant execution route. Prefer explicit, narrow scope over persistent policy changes.

Example for an already verified, downloaded import script. Replace the example directory and script name with the actual local values; use the first block only when the script implements `-WhatIf`:

```powershell
# Preview only, for a script with SupportsShouldProcess.
Set-Location -LiteralPath 'C:\Path\To\Verified\Download'
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\Trusted-Import.ps1' -WhatIf
$exitCode = $LASTEXITCODE
if ($exitCode -ne 0) { throw "PowerShell preview failed (exit $exitCode)." }
```

```powershell
# Execute only after reviewing the script and preview and confirming authorisation.
Set-Location -LiteralPath 'C:\Path\To\Verified\Download'
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\Trusted-Import.ps1'
$exitCode = $LASTEXITCODE
if ($exitCode -ne 0) { throw "PowerShell script failed (exit $exitCode)." }
```

**Why this is generic:** Many Windows environments block unsigned downloaded `.ps1` scripts by default. The example must make the execution-policy requirement visible while retaining least privilege and respecting higher-priority enterprise policy. This is an **invocation guideline**, not a requirement to sign every personal script, a security-policy waiver, or permission to run scripts without inspection.

## Validation and completion

- Prefer tests of required observable behaviour and interfaces over incidental source layout; assess contract and test impacts before changing an interface. Reuse evidence only when inputs, dependencies and conditions remain applicable; refresh time-sensitive observations. Validation does not itself authorise an operational action.
- Validate what changed at the lowest sufficient level: review the diff, targeted tests or lint, plus broader checks only when risk, affected dependencies or repository requirements warrant them.
- Before declaring completion, state what was actually changed and verified. Never turn an unexecuted check, simulated command or old receipt into a new PASS.
- Where a task exposes a substantive design choice, recommend an approach with a reason and the principal trade-off; do not request permission for routine implementation details.
 -or
        $bucket -eq 'EXISTING_BUCKET_NAME') {
        throw 'Supply the verified existing profile, account and bucket before execution.'
    }
    $null = Get-Command -Name 'aws' -ErrorAction Stop

    # The first identity probe may fail for an expired or absent SSO session.
    # PowerShell 5.1 may promote redirected native stderr into an error record.
    $ErrorActionPreference = 'Continue'
    try {
        $identityResponse = @(& aws sts get-caller-identity --profile $profile --output json 2>&1)
        $identityExit = $LASTEXITCODE
    }
    finally { $ErrorActionPreference = 'Stop' }
    if ($identityExit -ne 0) {
        # Attempt recovery only for an absent/expired session, not for arbitrary
        # denied, network or malformed AWS responses.
        $diagnostic = ($identityResponse | Out-String)
        if ($diagnostic -notmatch '(?i)(Unable to locate credentials|ExpiredToken|UnauthorizedSSOToken|SSO session.*expired|Token has expired|token.*expired)') {
            throw 'AWS identity preflight failed for a reason other than confirmed absent/expired credentials. Inspect locally; no resource query was run.'
        }
        # This recovery is valid ONLY because the selected profile is known to be SSO.
        & aws sso login --profile $profile
        $loginExit = $LASTEXITCODE
        if ($loginExit -ne 0) { throw "AWS SSO login failed (exit $loginExit)." }
        $identityJson = & aws sts get-caller-identity --profile $profile --output json
        $identityExit = $LASTEXITCODE
    }
    if ($identityExit -ne 0) { throw "AWS identity verification failed (exit $identityExit)." }
    if ($null -eq $identityJson) { $identityJson = $identityResponse }
    if (-not $identityJson) { throw 'AWS identity response is empty.' }
    $identity = ($identityJson | Out-String | ConvertFrom-Json)
    if (-not $identity.Account -or -not $identity.Arn) {
        throw 'AWS identity response is incomplete.'
    }
    if ([string]$identity.Account -cne $expectedAccount) {
        throw 'STOP: AWS account does not match the expected account.'
    }
    # If the operation requires a specific role, compare the verified expected
    # role to $identity.Arn here and fail closed BEFORE the resource query.

    $bucketJson = & aws s3api head-bucket --bucket $bucket --expected-bucket-owner $expectedAccount --profile $profile --output json
    $queryExit = $LASTEXITCODE
    if ($queryExit -ne 0) { throw "AWS bucket query failed (exit $queryExit)." }
    # head-bucket success may have an empty body: rely on success exit status,
    # never on invented object counts or assumed inventory completeness.
    Write-Output 'PASS: authenticated account verified; permitted bucket metadata query succeeded.'
}
```

`head-bucket` is intentionally a non-inventory operation: a successful empty response must not be represented as zero objects. An S3 inventory example must separately verify successful pagination and every returned page before calculating counts. For a role-constrained operation, make the expected identity check executable and mandatory rather than leaving the illustrative comment as the only control. If the established mechanism is **not** IAM Identity Center, do not copy this SSO-specific recovery branch.

**Validation boundary:** Review representative synthetic cases for valid existing credentials, expired SSO session, failed login, wrong account, required-role mismatch, API denial, malformed/empty identity and incomplete pagination. Static review is not Windows PowerShell 5.1 runtime acceptance, AWS authentication, resource verification or production permission.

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

- When providing **execution commands for a downloaded Windows PowerShell `.ps1`** (including scripts extracted from a ZIP), do **not** present a bare `.\Script.ps1` invocation as the only runnable instruction. For a **trusted, inspected, owner-authorised** script, provide the explicit, **process-scoped** Windows PowerShell 5.1 form `powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\Script.ps1'`. Include this form consistently in both preview and actual execution statements. Keep the full working directory, script path and required arguments visible.
- Before recommending that invocation, identify the script's origin and trust boundary. Advise inspection of the script and comparison of a supplied trusted SHA-256 checksum where available. The policy override does **not** validate the script, make it safe, or authorise any action. Do not silently execute it, use this path for untrusted code, or propose permanent `Set-ExecutionPolicy` changes merely to make an example work.
- Explain that `-ExecutionPolicy Bypass` affects the **new PowerShell process only** and does not grant administrator privileges. Do not recommend `Run as administrator`, `Start-Process -Verb RunAs` or elevation unless the script's required filesystem or system operations actually need it and the user has authorised the escalation.
- Provide `-WhatIf` as a preview **only if the particular script supports it** (for example, `[CmdletBinding(SupportsShouldProcess = $true)]`). Show preview and write commands separately, with explicit confirmation required by the actual task's authority boundary. Check `$LASTEXITCODE` immediately after invoking `powershell.exe` in Windows PowerShell 5.1.
- If an organisational `MachinePolicy` or `UserPolicy` enforces signing or otherwise prevents the process-scoped option, **do not attempt to defeat it**. Use a properly signed script or the administrator-approved compliant execution route. Prefer explicit, narrow scope over persistent policy changes.

Example for an already verified, downloaded import script. Replace the example directory and script name with the actual local values; use the first block only when the script implements `-WhatIf`:

```powershell
# Preview only, for a script with SupportsShouldProcess.
Set-Location -LiteralPath 'C:\Path\To\Verified\Download'
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\Trusted-Import.ps1' -WhatIf
$exitCode = $LASTEXITCODE
if ($exitCode -ne 0) { throw "PowerShell preview failed (exit $exitCode)." }
```

```powershell
# Execute only after reviewing the script and preview and confirming authorisation.
Set-Location -LiteralPath 'C:\Path\To\Verified\Download'
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\Trusted-Import.ps1'
$exitCode = $LASTEXITCODE
if ($exitCode -ne 0) { throw "PowerShell script failed (exit $exitCode)." }
```

**Why this is generic:** Many Windows environments block unsigned downloaded `.ps1` scripts by default. The example must make the execution-policy requirement visible while retaining least privilege and respecting higher-priority enterprise policy. This is an **invocation guideline**, not a requirement to sign every personal script, a security-policy waiver, or permission to run scripts without inspection.

## Validation and completion

- Prefer tests of required observable behaviour and interfaces over incidental source layout; assess contract and test impacts before changing an interface. Reuse evidence only when inputs, dependencies and conditions remain applicable; refresh time-sensitive observations. Validation does not itself authorise an operational action.
- Validate what changed at the lowest sufficient level: review the diff, targeted tests or lint, plus broader checks only when risk, affected dependencies or repository requirements warrant them.
- Before declaring completion, state what was actually changed and verified. Never turn an unexecuted check, simulated command or old receipt into a new PASS.
- Where a task exposes a substantive design choice, recommend an approach with a reason and the principal trade-off; do not request permission for routine implementation details.
