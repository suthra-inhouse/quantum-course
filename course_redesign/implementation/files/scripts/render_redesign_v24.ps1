# Redesign v24 batch: apply interactions -> voice -> E1 lip-sync -> render, one class at a time, into a fresh folder.
# Decisions 2026-12-23 (course_redesign/10-implementation-plan.md section 0): D3 face E1 on every frame (no
# SKIP_PRESENTER_OVERLAY), D5 prominent presenter on Recap stage scenes. The 18-12-2026 videos are never touched.
#
#   powershell -ExecutionPolicy Bypass -File scripts/render_redesign_v24.ps1 B1_02            # one class
#   powershell -ExecutionPolicy Bypass -File scripts/render_redesign_v24.ps1 -Module B4      # one module
#
# Per class (resumable; a step whose output exists is skipped):
#   1. apply_interactions.ts <id>                 (scene + sentence files from the rendered base)
#   2. edge_voice.ts <id> after deleting tools/voice/woman/<id>_clips/  (voice cache keyed by position)
#   3. lipsync.py face E1 -> output/lipsync_work/E1_v24/<id>_presenter.mp4  (~3.5x real time on the RTX 4060)
#   4. render_masterclass.ts -> output/redesign_v24_2026-12-23/<id>_redesign_v24.mp4 + .srt (captions from the new cues)
# A failed step is retried once for that class; a second failure stops the batch.
param([string]$Module = "", [switch]$SkipApply)
$ErrorActionPreference = "Stop"
Set-Location (Split-Path $PSScriptRoot -Parent)
Remove-Item Env:STILLS -ErrorAction SilentlyContinue
Remove-Item Env:CLIP -ErrorAction SilentlyContinue
Remove-Item Env:SKIP_PRESENTER_OVERLAY -ErrorAction SilentlyContinue

$OutDir = "output/redesign_v24_2026-12-23"
$PresDir = "output/lipsync_work/E1_v24"
$env:OUT_DIR = $OutDir
$env:OUT_TAG = "redesign_v24"
$env:PRESENTER_DIR = $PresDir
if (-not $env:RENDER_CONCURRENCY) { $env:RENDER_CONCURRENCY = "2" }
New-Item -ItemType Directory -Force $OutDir, $PresDir | Out-Null
$stamp = Get-Date -Format "yyyy-MM-dd_HH-mm-ss"
$Log = "logs/${stamp}_redesign_v24"
New-Item -ItemType Directory -Force $Log | Out-Null

$all = @("B1_01","B1_02","B1_03","B1_04","B2_01","B2_02","B3_01","B3_02","B3_03","B4_01","B4_02","B4_03","B4_04",
  "B5_01","B5_02","B5_03","B6_01","B6_02","B6_03","B7_01","B7_02","B7_03","B8_01","B8_02","B8_03","B9_01","B9_02","B9_03",
  "B10_01","B10_02","B10_03","B11_01","B11_02","B11_03","B12_01","B12_02","B12_03","B12_04")
$targets = if ($args.Count -gt 0) { $args } elseif ($Module) { $all | Where-Object { $_ -like "${Module}_*" } } else { $all }

$Py = Join-Path $env:APPDATA "uv/python/cpython-3.11-windows-x86_64-none/python.exe"

function Invoke-Step([string]$id, [string]$name, [scriptblock]$body) {
  for ($try = 1; $try -le 2; $try++) {
    "$((Get-Date).ToString('HH:mm:ss')) $id $name (try $try)" | Tee-Object -Append "$Log/run.txt"
    & $body *>> "$Log/${id}.txt"
    if ($LASTEXITCODE -eq 0) { return }
    "$id $name FAILED (exit $LASTEXITCODE), see $Log/${id}.txt" | Tee-Object -Append "$Log/errors.txt"
  }
  throw "$id $name failed twice: batch stopped"
}

foreach ($id in $targets) {
  $outFile = "$OutDir/${id}_redesign_v24.mp4"
  if (Test-Path $outFile) { "Skipping $id (already rendered)" | Tee-Object -Append "$Log/run.txt"; continue }

  if (-not $SkipApply) {
    Invoke-Step $id "apply" { npx tsx scripts/apply_interactions.ts $id }
    $clips = "tools/voice/woman/${id}_clips"
    if (Test-Path $clips) { Remove-Item -Recurse -Force $clips }
  }
  if (-not (Test-Path "tools/voice/woman/${id}_woman.cues.json") -or -not $SkipApply) {
    Invoke-Step $id "voice" { npx tsx scripts/edge_voice.ts $id }
  }
  $pres = "$PresDir/${id}_presenter.mp4"
  if (-not (Test-Path $pres)) {
    $env:PYTHONPATH = "tools/lipsync/purepy;tools/imagegen/site;tools/voice/site"
    Invoke-Step $id "lipsync" { & $Py tools/lipsync/lipsync.py tools/lipsync/faces/E1.png tools/lipsync/faces/E1.json "tools/voice/woman/${id}_woman.wav" "$PresDir/${id}_presenter.tmp.mp4" }
    Move-Item -Force "$PresDir/${id}_presenter.tmp.mp4" $pres
  }
  Invoke-Step $id "render" { npx tsx scripts/render_masterclass.ts $id }
  "$((Get-Date).ToString('HH:mm:ss')) $id DONE -> $outFile" | Tee-Object -Append "$Log/run.txt"
}
"ALL DONE $((Get-Date).ToString('HH:mm:ss'))" | Tee-Object -Append "$Log/run.txt"
