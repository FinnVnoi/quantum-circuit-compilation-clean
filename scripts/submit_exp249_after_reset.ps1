param(
  [string]$Candidate = "experiments/exp-249/submission.zip",
  [string]$Message = "exp249 champion DQI f49a1192 + J5 chemistry 8d34195e + LP2 invsqrt 5eb49253",
  [datetime]$RetryAfterUtc = [datetime]::Parse("2026-12-25T00:05:00Z")
)
$ErrorActionPreference = "Stop"
while ([datetime]::UtcNow -lt $RetryAfterUtc) {
  Start-Sleep -Seconds ([math]::Min(300, [int]($RetryAfterUtc - [datetime]::UtcNow).TotalSeconds))
}
& "$PSScriptRoot/submit_candidate.ps1" -Candidate $Candidate -Message $Message
