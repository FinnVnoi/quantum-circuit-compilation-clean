param(
  [int]$Ref = 60415659,
  [int]$MaxMinutes = 1440
)
$ErrorActionPreference = 'Stop'
$repo = Split-Path -Parent $PSScriptRoot
Set-Location $repo
$kaggle = 'C:\Users\Administrator\AppData\Roaming\Python\Python312\Scripts\kaggle.exe'
$log = 'log/exp249-score-monitor.log'
$deadline = [DateTimeOffset]::UtcNow.AddMinutes($MaxMinutes)
"[$([DateTime]::UtcNow.ToString('o'))] monitoring ref=$Ref" | Add-Content $log
while([DateTimeOffset]::UtcNow -lt $deadline) {
  try {
    $raw = & $kaggle competitions submissions -c google-verifiable-quantum-circuit-compilation --format json 2>$null
    $payload = ($raw -join [Environment]::NewLine)
    $jsonStart = $payload.IndexOf('[')
    if($jsonStart -lt 0) { throw "Kaggle returned no JSON array" }
    $rows = ($payload.Substring($jsonStart) | ConvertFrom-Json)
    $hit = @($rows) | Where-Object { [int]$_.ref -eq $Ref } | Select-Object -First 1
    if($hit) {
      $hit | ConvertTo-Json -Depth 5 | Set-Content experiments/exp-249/submission.json -Encoding utf8
      "[$([DateTime]::UtcNow.ToString('o'))] status=$($hit.status) public=$($hit.publicScore) private=$($hit.privateScore)" | Add-Content $log
      if($hit.status -match 'COMPLETE|FAILED|ERROR') { exit 0 }
    }
  } catch { "[$([DateTime]::UtcNow.ToString('o'))] poll-error=$($_.Exception.Message)" | Add-Content $log }
  Start-Sleep -Seconds 60
}
"[$([DateTime]::UtcNow.ToString('o'))] monitor deadline reached" | Add-Content $log
