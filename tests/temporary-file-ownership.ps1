# Synthetic test only: no operational workload, cloud calls or policy changes.
param([Parameter(Mandatory = $true)][string] $Python)
$ErrorActionPreference = 'Stop'
if ($PSVersionTable.PSVersion.Major -ne 7 -or $PSVersionTable.PSVersion.Minor -lt 6 -or $PSVersionTable.PSEdition -ne 'Core') {
    throw 'PowerShell 7.6 or newer PowerShell 7 is required.'
}
$null = Get-Command -Name $Python -CommandType Application -ErrorAction Stop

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

function New-FixturePath {
    Join-Path ([System.IO.Path]::GetTempPath()) ([System.IO.Path]::GetRandomFileName() + '.py')
}
function Assert-True([bool] $condition, [string] $message) {
    if (-not $condition) { throw $message }
}

# Successful execution: source fidelity, no UTF-8 BOM, and cleanup.
$successPath = New-FixturePath
$source = @'
from pathlib import Path
text = "Double quotes; 'single quotes'; backslash \\; Unicode: REPLACE_ACCENT"
nested = """Triple-quoted text:
    indentation survives
"""
assert "'single quotes'" in text
assert "\\" in text
assert chr(233) in text
assert nested.splitlines()[1] == "    indentation survives"
assert not Path(__file__).read_bytes().startswith(b"\xef\xbb\xbf")
'@
$source = $source.Replace('REPLACE_ACCENT', [string][char]0x00E9)
Invoke-AosTemporaryPython $Python $successPath $source
Assert-True (-not (Test-Path -LiteralPath $successPath)) 'Successful execution left an owned file.'

# Collision: create and own a sentinel exclusively; verify exact bytes survive.
$collisionPath = New-FixturePath
$sentinelOwned = $false
$sentinel = [byte[]](0, 255, 17, 42, 0)
try {
    $stream = [System.IO.File]::Open($collisionPath, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write, [System.IO.FileShare]::None)
    $sentinelOwned = $true
    try { $stream.Write($sentinel, 0, $sentinel.Length) }
    finally { $stream.Dispose() }
    $collisionRejected = $false
    $dependentRan = $false
    try {
        Invoke-AosTemporaryPython $Python $collisionPath 'raise SystemExit(0)'
        $dependentRan = $true
    }
    catch {
        $errorCause = $_.Exception
        while ($null -ne $errorCause.InnerException) { $errorCause = $errorCause.InnerException }
        if ($errorCause -isnot [System.IO.IOException]) { throw }
        $collisionRejected = $true
    }
    Assert-True $collisionRejected 'Exclusive-create collision did not fail.'
    Assert-True (-not $dependentRan) 'Dependent operation ran after collision.'
    Assert-True (Test-Path -LiteralPath $collisionPath -PathType Leaf) 'Collision deleted pre-existing file.'
    $actual = [System.IO.File]::ReadAllBytes($collisionPath)
    Assert-True (([Convert]::ToBase64String($actual)) -ceq ([Convert]::ToBase64String($sentinel))) 'Collision changed existing bytes.'
}
finally {
    if ($sentinelOwned -and (Test-Path -LiteralPath $collisionPath)) {
        Remove-Item -LiteralPath $collisionPath -Force -ErrorAction Stop
    }
}

# Native failure: deliberate non-zero exit, owned cleanup, dependent step blocked.
$failurePath = New-FixturePath
$failureObserved = $false
$dependentRan = $false
try {
    Invoke-AosTemporaryPython $Python $failurePath 'raise SystemExit(7)'
    $dependentRan = $true
}
catch {
    if ($_.Exception.Message -ne 'Python execution failed (exit 7).') { throw }
    $failureObserved = $true
}
Assert-True $failureObserved 'Native exit 7 was not propagated.'
Assert-True (-not $dependentRan) 'Dependent operation ran after Python failure.'
Assert-True (-not (Test-Path -LiteralPath $failurePath)) 'Failed execution left an owned file.'
Write-Output 'PASS: source fidelity, BOM-free encoding, exclusive-create collision preserves bytes, owned cleanup, native exit 7 and dependent-step suppression.'
