param(
  [string]$Candidate = "experiments/exp-249/submission.zip",
  [string]$Message = "exp249 champion DQI f49a1192 + J5 chemistry 8d34195e + LP2 invsqrt 5eb49253",
  [DateTimeOffset]$RetryAfterUtc = [DateTimeOffset]::Parse("2026-12-25T00:05:00Z").ToUniversalTime()
)
$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
Set-Location $repo
while ([DateTimeOffset]::UtcNow -lt $RetryAfterUtc) {
  $seconds = [int]([math]::Ceiling(($RetryAfterUtc - [DateTimeOffset]::UtcNow).TotalSeconds))
  Start-Sleep -Seconds ([math]::Min(300, [math]::Max(1, $seconds)))
}
$logPath = "log/exp249-post-reset-submit.log"
"[$([datetime]::UtcNow.ToString('o'))] retry started" | Set-Content $logPath
try {
  & "$PSScriptRoot/submit_candidate.ps1" -Candidate $Candidate -Message $Message *>> $logPath
  $sha = ([System.BitConverter]::ToString(
      [System.Security.Cryptography.SHA256]::Create().ComputeHash([System.IO.File]::ReadAllBytes((Join-Path $repo $Candidate)))
    ) -replace '-', '').ToLowerInvariant()
  $kaggle = "C:\Users\Administrator\AppData\Roaming\Python\Python312\Scripts\kaggle.exe"
  for ($attempt = 0; $attempt -lt 180; $attempt++) {
    $raw = & $kaggle competitions submissions -c google-verifiable-quantum-circuit-compilation --format json 2>$null
    $rows = ($raw -join [Environment]::NewLine) | ConvertFrom-Json
    $hit = @($rows) | Where-Object { $_.description -like "*archive_sha256=$sha*" } | Select-Object -First 1
    if ($hit) {
      $hit | ConvertTo-Json -Depth 5 | Set-Content experiments/exp-249/submission.json -Encoding utf8
      "[$([datetime]::UtcNow.ToString('o'))] ref=$($hit.ref) status=$($hit.status) public=$($hit.publicScore)" | Add-Content $logPath
      if ($hit.status -match 'COMPLETE|FAILED|ERROR') { break }
    }
    Start-Sleep -Seconds 60
  }
  "[$([datetime]::UtcNow.ToString('o'))] completed" | Add-Content $logPath
} catch {
  "[$([datetime]::UtcNow.ToString('o'))] failed: $($_.Exception.Message)" | Add-Content $logPath
  exit 1
}

