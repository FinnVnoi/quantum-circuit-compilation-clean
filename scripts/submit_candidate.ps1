param(
    [Parameter(Mandatory = $true)]
    [string]$Candidate,
    [Parameter(Mandatory = $true)]
    [string]$Message,
    [string]$Competition = "google-verifiable-quantum-circuit-compilation"
)

$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
$candidatePath = [System.IO.Path]::GetFullPath((Join-Path $repo $Candidate))
if (-not (Test-Path -LiteralPath $candidatePath -PathType Leaf)) {
    throw "Candidate archive not found: $candidatePath"
}

$kaggle = "C:\Users\Administrator\AppData\Roaming\Python\Python312\Scripts\kaggle.exe"
if (-not (Test-Path -LiteralPath $kaggle)) {
    $kaggle = (Get-Command kaggle -ErrorAction Stop).Source
}

$oldErrorActionPreference = $ErrorActionPreference
$ErrorActionPreference = "Continue"
$submissionJson = & $kaggle competitions submissions -c $Competition --format json 2>$null
$ErrorActionPreference = $oldErrorActionPreference
$submissions = $submissionJson | ConvertFrom-Json
$sha256 = ([System.BitConverter]::ToString(
    [System.Security.Cryptography.SHA256]::Create().ComputeHash([System.IO.File]::ReadAllBytes($candidatePath))
  ) -replace '-', '').ToLowerInvariant()
$duplicate = $submissions | Where-Object { $_.description -like "*$sha256*" }
if ($duplicate) {
    throw "Candidate archive hash already appears in a submission description: $sha256"
}
$pending = $submissions | Where-Object { $_.status -match "PENDING" }
if ($pending) {
    throw "A submission is still pending. Ref(s): $($pending.ref -join ', ')"
}

$fullMessage = "$Message; archive_sha256=$sha256"
& $kaggle competitions submit -c $Competition -f $candidatePath -m $fullMessage
if ($LASTEXITCODE -ne 0) {
    throw "Kaggle submission command failed with exit code $LASTEXITCODE"
}




