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
