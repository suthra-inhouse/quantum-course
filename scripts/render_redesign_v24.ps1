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
#   4. render_masterclass.ts -> output/redesign_24-12-26/<id>_redesign_v24.mp4 + .srt (captions from the new cues),
#      then course_redesign/tools/qa_render.py <id> (measured checks) and STATUS.md refreshed
# Logs: output/redesign_24-12-26/logs/<time>_<stage>/run.txt (one line per step), errors.txt, <class>.txt (tool output)
# A failed step is retried once for that class; a second failure stops the batch.
# -Stage prep   : steps 1-3 only, then writes $PresDir/<id>.ready (one lip-sync on the GPU at a time)
# -Stage render : step 4 only, for each class as soon as its .ready marker exists (waits for it)
# Run one prep and one render runner side by side: the GPU does lip-sync while the CPU renders.
param([string]$Module = "", [switch]$SkipApply, [ValidateSet("all", "prep", "render")][string]$Stage = "all", [Parameter(ValueFromRemainingArguments = $true)][string[]]$Classes = @())
$ErrorActionPreference = "Stop"
Set-Location (Split-Path $PSScriptRoot -Parent)
Remove-Item Env:STILLS -ErrorAction SilentlyContinue
Remove-Item Env:CLIP -ErrorAction SilentlyContinue
Remove-Item Env:SKIP_PRESENTER_OVERLAY -ErrorAction SilentlyContinue

$OutDir = "output/redesign_24-12-26"   # today's work (user, 24-12-26)
$PresDir = "output/lipsync_work/E1_v24"
$env:OUT_DIR = $OutDir
$env:OUT_TAG = "redesign_v24"
$env:PRESENTER_DIR = $PresDir
if (-not $env:RENDER_CONCURRENCY) { $env:RENDER_CONCURRENCY = "2" }
New-Item -ItemType Directory -Force $OutDir, $PresDir | Out-Null
$stamp = Get-Date -Format "yyyy-MM-dd_HH-mm-ss"
$Log = "$OutDir/logs/${stamp}_$Stage"
$env:REDESIGN_OUT = $OutDir
New-Item -ItemType Directory -Force $Log | Out-Null

$all = @("B1_01","B1_02","B1_03","B1_04","B2_01","B2_02","B3_01","B3_02","B3_03","B4_01","B4_02","B4_03","B4_04",
  "B5_01","B5_02","B5_03","B6_01","B6_02","B6_03","B7_01","B7_02","B7_03","B8_01","B8_02","B8_03","B9_01","B9_02","B9_03",
  "B10_01","B10_02","B10_03","B11_01","B11_02","B11_03","B12_01","B12_02","B12_03","B12_04")
# a class id given first lands in -Module by position: treat it as a class
if ($Module -match '^B\d+_\d+$') { $Classes = @($Module) + $Classes; $Module = "" }
$targets = if ($Classes.Count -gt 0) { $Classes } elseif ($Module) { $all | Where-Object { $_ -like "${Module}_*" } } else { $all }
function Write-Log([string]$file, [string]$text) { Write-Host $text; Add-Content -Encoding utf8 -Path $file -Value $text }

$Py = Join-Path $env:APPDATA "uv/python/cpython-3.11-windows-x86_64-none/python.exe"

function Invoke-Step([string]$id, [string]$name, [scriptblock]$body) {
  for ($try = 1; $try -le 2; $try++) {
    Write-Log "$Log/run.txt" "$((Get-Date).ToString('HH:mm:ss')) $id $name (try $try)"
    # stderr warnings from node/python must not abort the step (PowerShell 5.1 turns them into errors under "Stop")
    $ErrorActionPreference = "Continue"
    & $body 2>&1 | ForEach-Object { "$_" } | Add-Content -Encoding utf8 -Path "$Log/${id}.txt"
    $ErrorActionPreference = "Stop"
    if ($LASTEXITCODE -eq 0) { return }
    Write-Log "$Log/errors.txt" "$id $name FAILED (exit $LASTEXITCODE), see $Log/${id}.txt"
  }
  throw "$id $name failed twice: batch stopped"
}

function Wait-Gpu {
  # one MuseTalk job at a time on the RTX 4060
  while (Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'lipsync\.py' }) { Start-Sleep -Seconds 30 }
}

foreach ($id in $targets) {
  $outFile = "$OutDir/${id}_redesign_v24.mp4"
  $ready = "$PresDir/${id}.ready"
  if (Test-Path $outFile) { Write-Log "$Log/run.txt" "Skipping $id (already rendered)"; continue }

  if ($Stage -ne "render" -and -not (Test-Path $ready)) {
    if (-not $SkipApply) {
      Invoke-Step $id "apply" { npx tsx scripts/apply_interactions.ts $id }
      $clips = "tools/voice/woman/${id}_clips"
      if (Test-Path $clips) { Remove-Item -Recurse -Force $clips }
    }
    if (-not (Test-Path "tools/voice/woman/${id}_woman.cues.json") -or -not $SkipApply) {
      Invoke-Step $id "voice" { npx tsx scripts/edge_voice.ts $id }
    }
    $pres = "$PresDir/${id}_presenter.mp4"
    if (-not $SkipApply -and (Test-Path $pres)) { Remove-Item -Force $pres }  # new voice -> new lip-sync
    if (-not (Test-Path $pres)) {
      Wait-Gpu
      $env:PYTHONPATH = "tools/lipsync/purepy;tools/imagegen/site;tools/voice/site"
      Invoke-Step $id "lipsync" { & $Py tools/lipsync/lipsync.py tools/lipsync/faces/E1.png tools/lipsync/faces/E1.json "tools/voice/woman/${id}_woman.wav" "$PresDir/${id}_presenter.tmp.mp4" }
      Move-Item -Force "$PresDir/${id}_presenter.tmp.mp4" $pres
    }
    Set-Content -Encoding utf8 -Path $ready -Value (Get-Date -Format s)
    Write-Log "$Log/run.txt" "$((Get-Date).ToString('HH:mm:ss')) $id READY (voice + E1 lip-sync)"
    & python course_redesign/tools/status.py | Out-Null
  }
  if ($Stage -eq "prep") { continue }
  while (-not (Test-Path $ready)) { & python course_redesign/tools/status.py | Out-Null; Start-Sleep -Seconds 120 }  # STATUS.md stays current while waiting
  Invoke-Step $id "render" { npx tsx scripts/render_masterclass.ts $id }
  Write-Log "$Log/run.txt" "$((Get-Date).ToString('HH:mm:ss')) $id RENDERED -> $outFile"
  $ErrorActionPreference = "Continue"
  $qa = (& python course_redesign/tools/qa_render.py $id --stills 2>&1 | Select-Object -Last 1) -join ""
  $ErrorActionPreference = "Stop"
  Write-Log "$Log/run.txt" "$((Get-Date).ToString('HH:mm:ss')) $id QA: $qa"
  & python course_redesign/tools/status.py | Out-Null
}
Write-Log "$Log/run.txt" "ALL DONE $((Get-Date).ToString('HH:mm:ss'))"
