$ErrorActionPreference = "Continue"
$repo = Split-Path -Parent $PSScriptRoot
Set-Location $repo
$k = "C:\Users\Administrator\AppData\Roaming\Python\Python312\Scripts\kaggle.exe"
$log = "log/exp249-score-monitor.log"
"[$([datetime]::UtcNow.ToString('o'))] monitor started" | Set-Content $log -Encoding utf8
for($i=0; $i -lt 180; $i++) {
  try {
    $raw = & $k competitions submissions -c google-verifiable-quantum-circuit-compilation --format json 2>$null
    $rows = ($raw -join [Environment]::NewLine) | ConvertFrom-Json
    $hit = @($rows) | Where-Object { $_.description -like "*archive_sha256=8d2059c4fb52e6016c5b3ab5bc7e2643801f213e4e3a37641efa99d15c5e5427*" } | Select-Object -First 1
    if($hit) {
      $hit | ConvertTo-Json -Depth 5 | Set-Content experiments/exp-249/submission.json -Encoding utf8
      "[$([datetime]::UtcNow.ToString('o'))] ref=$($hit.ref) status=$($hit.status) public=$($hit.publicScore)" | Add-Content $log
      if($hit.status -match 'COMPLETE|FAILED|ERROR') { break }
    }
  } catch { "[$([datetime]::UtcNow.ToString('o'))] poll error=$($_.Exception.Message)" | Add-Content $log }
  Start-Sleep -Seconds 60
}
"[$([datetime]::UtcNow.ToString('o'))] monitor ended" | Add-Content $log
