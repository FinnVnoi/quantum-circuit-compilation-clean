param(
  [string]$Candidate = "experiments/exp-249/submission.zip",
  [string]$Message = "exp249 champion DQI f49a1192 + J5 chemistry 8d34195e + LP2 invsqrt 5eb49253"
)
$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
Set-Location $repo
$logPath = Join-Path $repo "log/exp249-auto-submit.log"
"[$([DateTime]::UtcNow.ToString('o'))] submit job started" | Add-Content $logPath
try {
  & "$PSScriptRoot/submit_candidate.ps1" -Candidate $Candidate -Message $Message *>> $logPath
  "[$([DateTime]::UtcNow.ToString('o'))] submit command completed" | Add-Content $logPath
} catch {
  "[$([DateTime]::UtcNow.ToString('o'))] submit failed: $($_.Exception.Message)" | Add-Content $logPath
}
