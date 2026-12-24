$ErrorActionPreference = "Stop"
Set-Location (Split-Path $PSScriptRoot -Parent)

$targets = @(
  "B1_01","B1_02","B1_03","B1_04",
  "B2_01","B2_02",
  "B3_01","B3_02","B3_03",
  "B4_01","B4_02","B4_03","B4_04",
  "B5_01","B5_02","B5_03",
  "B6_01","B6_02","B6_03",
  "B7_01","B7_02","B7_03",
  "B8_01","B8_02","B8_03",
  "B9_01","B9_02","B9_03",
  "B10_01","B10_02","B10_03",
  "B11_01","B11_02","B11_03",
  "B12_01","B12_02","B12_03","B12_04"
)

if ($args.Count -gt 0) { $targets = $args }

$env:FORCE_VOICE = "1"
foreach ($id in $targets) {
  $cues = "tools\voice\woman\${id}_woman.cues.json"
  $orig = "tools\voice\woman_orig\${id}_woman.cues.json"
  if ((Test-Path $cues) -and (Test-Path $orig) -and ((Get-Item $cues).LastWriteTime -gt (Get-Item $orig).LastWriteTime)) {
    Write-Host "Skipping $id voice (already regenerated after backup)"
    continue
  }
  Write-Host "=== Voicing $id ==="
  npx tsx scripts/edge_voice.ts $id
}
