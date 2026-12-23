# 10 — Implementation plan (for Antigravity or another implementer)

**Read these first, in this order:**

1. `01-course-audit.md` §7: the rollout already in progress and its defects.
2. `11-quality-assurance-plan.md`: the gates every step must pass.
3. `CLAUDE.md`: project rules.

The rules that matter most here:

- Scripts are unbranded.
- Face E1 is the presenter.
- The Talking Avatar frames must never be recorded.
- No heading may say "Foundations", "Basics" or "Prerequisites".

**Data the steps use:**

- **Interactions:** `../interaction_design/interaction-plan.json`. Regenerate it with `build_interaction_plan.py`; never edit it by hand.
- **Per-topic package:** `06-instructor-interactions.json`.
- **Per-scene visual work:** `05-scene-redesign-plan.json`.
- **Animation beats:** `09-animation-storyboards.json`.
- **Narration:** `08-narration-scripts.md`.

**Status 2026-12-23 18:05:** the decisions below are taken (all as recommended). Fixes A1–A7, D3, D4, D5 and two frame findings are **staged, not installed**: the other session's rollout is still voicing and rendering with the old scripts, so the installer refuses to run (§1a). No class has been re-voiced or rendered with these fixes.

## 0. Decisions (taken 2026-12-23: "accept all recommended decisions")

| # | Decision | Options | Recommended → **decided** |
|---|---|---|---|
| D1 | Length | +197.8 min (+47.3%: 418.2 → 616.0 min, estimate in `interaction_design/_runtime.json`; the 8 classes already re-voiced grew by 90% of their estimate). Shortest thinking time in every range: −12.3 min. Drop opening recalls: −23.9 min. Drop module revisions: −15.8 min. | Accept, or use the shortest thinking times → **Accepted: +47.3%, full design.** |
| D2 | Six reworded questions (✱ in `08`) | approve, edit or reject | Review the six lines → **Original sentence kept for each of the 6 until you approve its new wording** (approval itself is yours: lines marked ✱ in `08`). |
| D3 | Presenter identity | Today `PRESENTER_CARD_FRAMES` (`src/remotion/brand/presenter.ts`) is **not face E1**. A v24 render shows that face on the first and last scenes, and the rollout's `SKIP_PRESENTER_OVERLAY=1` shows it for the whole class. | Keep E1 everywhere: build the bookend frames from E1 (`tools/lipsync/faces/E1.png`, `E1.closed.png`) and keep the MuseTalk overlay (§3) → **E1 everywhere** (staged: E1 frames + lip-synced E1 on the bookends). |
| D4 | Simulated shot tallies (G6, 20 scenes) | add seeded "simulated shots", or keep the bars and drop "· 100 shots" | Your call: these are new numbers on screen → No recommendation was given. **Chosen: drop the shot label**, no new numbers on screen (staged). |
| D5 | Recap with the prominent presenter (75 scenes) | extend the v24 first/last-scene rule to the Recap section, or keep the inset | Extend → **Extended** to Recap scenes with stage layouts (staged). |
| D6 | Take-home practice tasks (38) | keep as homework, or write worked answers (needs review) | Keep as homework → **Homework.** |
| D7 | Qiskit/NumPy check of 21 code cards | allow installing `qiskit`, `qiskit-aer` and `numpy` in a separate virtual environment to run them | Allow, with versions pinned in `requirements.txt` → **Done:** isolated install, versions pinned in `tools/codecheck-requirements.txt`; results in §1b. |

## 1. Fix the in-progress rollout first (blocks all voicing)

| ID | File | Change | Verify with |
|---|---|---|---|
| A1 | `scripts/apply_interactions.ts` | Build from the **rendered** scene files. Copy `_render_v23/lectures_workspace/notepad/<id>_scenes.json` (B2_02, B3_02, B4_03, B4_04, B6_01, B6_02, B6_03, B8_02, B9_03, B12_01, B12_02, B12_03) and `_render_v22/…` (the other 26) into `notepad_orig/` before applying. Today 8 classes lose corrections that are in the v23 files, e.g. B4_04 no-cloning wording, B3_02 "ħ = 1", B12_01 normalisation caption, B4_01 "Prerequisites" heading and B5_03 "Python Basics" heading (both forbidden). The 8 classes are B3_02, B4_01, B4_03, B4_04, B5_03, B6_01, B8_02, B12_01; `02-course-manifest.json` → `versionIssues.conflicting` lists the scenes. | QA-1: base equals rendered for all 38 (`versionIssues.conflicting` empty) |
| A2 | `apply_interactions.ts` | `needsWordingApproval` must read `item.reviewStatus`, not `item.verification.status`. Until D2 is decided, keep the original sentence. | QA-2 `unapproved_wording_applied` = 0 |
| A3 | `scripts/render_masterclass.ts` | For hand-planned classes (`handPlan`), a scene whose heading matches `/^quick check/i` gets `{ mode: 'F', check: { after: <its hand spec> } }`. Today the 9 hand-planned recaps keep `mathFormula`/`cards` and draw no card. | `PLAN_ONLY=1`: every planned check shows `check->` |
| A4 | `beginner_notepad.ts`, `apply_interactions.ts`, `autoMasterSpecs` | Treat `beat === 'check'` as a check, as well as types containing pause, check or question. This fixes B12_04 seg_06 (`comparison`, no hold and no card today). | QA-2 `no_hold` = 0 |
| A5 | `apply_interactions.ts` | Recompute `stageCues` from sentence positions: step *k* reveals at the sentence that states it. Use the index of the first answer sentence after "Let's check." and similar reveal openers, not `+qSentencesDelta`. Today every step reveals one sentence early. | QA-5 sync check |
| A6 | `apply_interactions.ts` | Module-revision narration: use `items[i].spokenAnswer` (new in the plan; notation-free; reuses each source item's own explanation), not `correctAnswer`. | QA-2 `notation_in_voice` = 0 |
| A7 | `apply_interactions.ts` | Copy `options`, `correctOption` and `refersToVisual` from the regenerated plan (now present). Re-run it for all 38 classes after A1–A6. | QA-2 `options_missing` = 0 |
| A8 | `src/remotion/masterclass/stages.tsx` `CheckStage` | When `scene.refersToVisual` is set, draw the card over the top 40% of the board and keep the stage figure below it, instead of hiding it. 32 items. | stills of the 32 scenes mid-hold |

## 1a. Staged fixes (`course_redesign/implementation/`)

| Fix | File (staged copy in `implementation/files/`) | What changed | Tested |
|---|---|---|---|
| A1 | `scripts/apply_interactions.ts` | base = the rendered scene file named in the plan (`source.sceneFile`) | mirror run, 38/38 classes |
| A2 / D2 | same | reads `reviewStatus`; the 6 ✱ items keep the original sentence | 0 unapproved wording |
| A4 | same + `scripts/render_masterclass.ts` | `beat: 'check'` counts as a check | 0 `no_hold`, 0 `no_question_card` |
| A5 | `apply_interactions.ts` | answer cues re-based on the first original answer sentence; the question part is voiced separately (`holdText`), so a short "Let's check." is never merged into it and the hold always comes before the reveal | 321/321 check scenes consistent |
| A6 | same | module revisions voice `spokenAnswer` | 0 notation in voice |
| A7 | same | `options`, `correctOption`, `refersToVisual` copied | 0 `options_missing`, 0 `figure_hidden` |
| A3 | `scripts/render_masterclass.ts` | every check scene without a `check` spec (hand-planned recap Quick checks) gets the question card; its hand layout becomes the answer layout | B1_04 scene 27 still: card, no answer |
| D3 | `render_masterclass.ts`, `MasterClass.tsx`, new `src/remotion/brand/presenterE1.ts` | E1 frames replace `PRESENTER_CARD_FRAMES`; the lip-synced E1 track is overlaid at 320 px on prominent scenes and 136 px elsewhere; the render stops if the E1 track is missing or its length differs from the audio by > 4 s | B1_04 scene 1 still |
| D5 | same | `prominentScenes` (first, last, Recap stage scenes) computed once and used by both the composition and the overlay | B1_04 scene 27 still |
| D4 | `stages.tsx` `MeasurementStage` | label "Ideal Born-rule distribution", no "N shots" | typecheck |
| frame | `MasterClass.tsx` | warm-up no longer treated as a chapter opening (no hardware background) | B1_04 scene 2 still |
| frame | `stages.tsx` `CheckStage` | no "Topic:" hint; no "Given:" hint that repeats the question | B1_04 scenes 2 and 27 |
| batch | `scripts/render_redesign_v24.ps1` | apply → delete voice clips → voice → E1 lip-sync (`output/lipsync_work/E1_v24/`) → render into `output/redesign_v24_2026-12-23/`; one retry per step; log in `logs/<time>_redesign_v24/`; no `SKIP_PRESENTER_OVERLAY` | not run |

**Test method:** an isolated copy of the project (scratchpad, `node_modules` linked) with the staged files: `npx tsc --noEmit` passes; `apply_interactions.ts` on all 38 classes; `PLAN_ONLY=1` for all 38; `tools/check_applied_interactions.py` → only voice findings (nothing was voiced there) and 3 low findings for the D2-pending B1_02 items; 4 stills of B1_04 (`output/masterclass_review/staged_fixes/`).

**To install** (after the other session's batch has stopped):

```
python course_redesign/implementation/apply_staged.py           # check: hashes + running jobs
python course_redesign/implementation/apply_staged.py --apply   # install (old versions kept in implementation/replaced/)
powershell -ExecutionPolicy Bypass -File scripts/render_redesign_v24.ps1 B1_02   # pilot
```

The installer refuses a file that changed after staging, and refuses while a render, voice, apply or lip-sync job runs.

**Consequences to plan for:**

- Every class must be re-voiced again after install: the 2026-12-23 rollout voices were made from the defective scene files.
- The existing E1 lip-sync tracks match the 18-12-2026 audio (B1_02: 771 s, re-voiced audio 1,040 s), so every class needs a new E1 track: about 616 min × 3.5 ≈ 36 h of GPU time for the course.
- The videos rendered by the other session before install (`B1_01_redesign_v24.mp4` and any later ones) carry the defects in `01` §6.1 and §7 and the non-E1 face; the batch script skips a class whose output exists, so delete or move those files before re-rendering.

## 1b. Code cards (D7, run 2026-12-23)

`CODECHECK_SITE=tools/codecheck/site <uv Python 3.11> course_redesign/tools/verify_code_cards.py` → `qa/code-cards.json`:

| Result | Cards |
|---|---|
| ran, output matches the card | 11 (incl. B11_02 seg_05 and B12_02 seg_09: their `counts -> {…}` comments confirmed by simulation, 1,024 shots) |
| ran, prints nothing (builds a circuit) | 5 |
| ran, comments state no output to compare | 4 |
| ran, output differs | **1: B10_01 seg_09** — with Qiskit 2.6 / NumPy 2.4 `print(sv.probabilities_dict())` shows `{np.str_('00'): np.float64(0.4999999999999999), …}`, not the `{'00': 0.5, '11': 0.5}` on the card. Verified fix: `print({k: round(float(v), 3) for k, v in sv.probabilities_dict().items()})` prints `{'00': 0.5, '11': 0.5}` (needs your OK: it changes code on screen) |
| fragments (use `qc`/`backend` from outside the class) | 6 |
| need an IBM Quantum account (`qiskit_ibm_runtime`), not run | 2 |
| not Python (bash, OpenQASM) | 9 |

## 2. Visual changes still open after v24 (each in its own commit; bump `layout` in `renderHash`)

| ID | Tag | Scenes | Change | Where |
|---|---|---|---|---|
| V1 | G3 | 38 | code card sized to its lines and centred; active-line highlight per sentence; output panel only for verified output (`qa/code-cards.json`) | `stages.tsx CodeCardStage` |
| V2 | G4 | 63 | no literal font size under 26 px (75 today, sizes 18–25); gate labels 36; matrix name left of the matrix at equation size; Bloch labels outside the sphere | `stages.tsx`, `kit.tsx` matrix |
| V3 | G5 | 69 | undo the v24 notepad shrink, or fit the page to its content; park the pen after each line; no repeated strip header | `MasterClass.tsx geoOf`, `compositions/Notepad.tsx Pen` |
| V4 | G6 / S9 / S1 | 20 / 1 / 1 | per D4. S9: `shots: 1024` in B4_04 scene 2. S1: expected-value line at 0.6. | scene data + `MeasurementStage` |
| V5 | R1 | 21 | reveal lines one per sentence | the stages concerned |
| V6 | S2–S8, S10 | 9 | per `05-scene-redesign-plan.json` | — |
| V7 | header | all | section title 32 px, mode/counter 22 px (`04` §3) | `MasterClass.tsx` header |
| V8 | D5 | 75 | prominent presenter for the Recap section | `MasterClass.tsx` presenter block |
| V9 | D3 | all | bookend presenter frames from face E1 | `src/remotion/brand/presenter.ts` (regenerate from `tools/lipsync/faces/E1*.png`) |
| V10 | tokens | — | add `MC.error #FF8888` (`04` §1) | `kit.tsx` |

## 3. Voice, lip-sync and render, one class at a time

**Templates and overrides.** The look lives in `src/remotion/masterclass/` (`MasterClass.tsx`, `stages.tsx`, `kit.tsx`) and in the per-class hand plans `scripts/masterclass/B1_0N.ts`; every other class uses `autoMasterSpecs`. A per-class change goes in its hand plan or its scene file, never in the shared stage. Voice overrides for B4_04 stay in `_render_v23/overrides`.

**Fresh output.** Render into a new folder, never over the 18-12-2026 videos: `OUT_DIR=output/redesign_v24_2026-12-23` (`render_masterclass.ts` writes `output/<id>_masterclass.mp4` when `OUT_DIR` is unset, which would overwrite the published files).

**Cache invalidation.**

- Voice: `edge_voice.ts` reuses `tools/voice/woman/<id>_clips/sNNN.mp3` by position. After a sentence list changes, delete that class's `_clips/` folder or run with `force`, or the old clip plays under the new sentence. `tools/voice/woman_orig/` is the backup of the voice as rendered: never write to it.
- Render: after any look change (V1–V10, A3, A8), bump `layout` in the `renderHash` of `src/workers/VideoExportWorker.ts`, or unchanged storyboards are skipped.
- Lip-sync: the E1 MuseTalk track depends on the audio; regenerate it for every re-voiced class (remove the class from `output/lipsync_work/E1/installed.txt`).

**Steps per class:**

1. `npx tsx scripts/apply_interactions.ts <id>`, after A1–A8. Then `PLAN_ONLY=1 npx tsx scripts/render_masterclass.ts <id>`: every planned check shows `check->`, and the layout list matches `05`.
2. Delete `tools/voice/woman/<id>_clips/`, then `npx tsx scripts/edge_voice.ts <id>` → `tools/voice/woman/<id>_woman.wav` + `.cues.json`.
3. Sync check (QA-5): for every interaction, the hold in the new cues equals `plannedHoldSeconds` in `06` ±0.3 s, and the card appears at the question sentence. Write measured holds next to the planned ones; do not overwrite the plan.
4. Lip-sync with face E1 (`tools/lipsync/lipsync.py` via `output/lipsync_work/run_e1.sh`; about 3.5× real time on the RTX 4060). Do **not** use `SKIP_PRESENTER_OVERLAY=1` for course output (D3).
5. Previews before the full render:
   - `STILLS=all` → one still per scene at 97% (`output/masterclass_review/<id>_sceneNN_97.png`). For every interaction scene add `STILLS=<n>:<fraction>` stills mid-hold (nothing of the answer visible) and after the reveal. Check against QA-3/QA-4.
   - `CLIP=<n>,<n+1>` → a sample MP4 of those scenes with the real voice: check the hold and the reveal timing by ear.
6. Full render with `OUT_DIR=output/redesign_v24_2026-12-23` → `<id>_masterclass.mp4` + `.srt`. The `.srt` is written from the new cues by the same run (`render_masterclass.ts` line 492); never reuse the old captions in `archive/…/PENDRIVE_38_QUANTUM/`. Regenerate the `.vtt` from the new `.srt`.
7. ffprobe the result (QA-17): h264 1920×1080 30 fps, AAC 48 kHz, duration within ±10% of `estimatedSecondsAfterInteractions` in `02`.
8. **Pilot:** B1_02. It has a warm-up, 3 of the ✱ items, a recap Quick check in a hand-planned class, and 9 topics. Then B4_04 (G6, S9, v23 override voice), B10_01 (code cards) and B11_01 (protocol). Roll out the rest only after the pilots pass.

**Controlled batch rendering.**

- One module per batch, one render worker (`--workers=1`); never two master processes at once.
- Each batch writes a log folder (`logs/<time>_…/`) and a list of classes done; a class counts as done only after QA-1 to QA-19 pass on its file.
- Retries: a failed voice or render step is retried once for that class only (voice clips and renders resume). A second failure stops the batch and the class is reported with its error; the other classes are not re-rendered.
- Promote a batch to the course folders only after the user approves its stills and one full video.

**Order of the remaining classes:** module by module, because the module revision in the last class of each module needs all its classes' end-of-class questions to be final.

## 4. Data changes this package already made

These are in `interaction_design/`; regenerate with `python interaction_design/build_interaction_plan.py`.

- Plan corrections:
  - 2 tasks re-typed to "Mathematical calculation", with 15 s holds.
  - 8 either-or questions are now multiple choice, with options and `correctOption`.
  - 25 correct answers restated with their verdict (23 Yes/No verdicts added, 2 answers restated).
- New fields:
  - `refersToVisual` on every item.
  - `spokenAnswer` on every module-revision item.
  - `options`, `correctOption`, `spokenInvitation`, `spokenQuestion`, `insertionPoint` on every item; `modelAnswer` and `soundAnswerCriteria` on the 156 open items (explain, practical, compare, conceptual).
  - `invitePause` on all 40 *Explain in your own words* items (55 in all).
- The cue source is now `tools/voice/woman_orig/` (the voice as rendered). Since the 2026-12-23 rollout, `tools/voice/woman/` holds new voices.

## 5. Acceptance for the whole package

- All QA gates in `11` pass for every class.
- `12-coverage-report.csv` shows 368 checks + 37 recalls + 12 revisions, each with `rollout` = applied_and_revoiced, and the class rendered.
- The final runtime is within ±10% of `interaction_design/_runtime.json` per class.
- Runtime estimate after this package's changes: 418.2 → 616.0 min (+47.3%). It supersedes the earlier +45.2% and +46.3% figures (module revisions now voice `spokenAnswer`; every *Explain in your own words* item now invites a pause).
- `python course_redesign/tools/check_package.py` passes (cross-file ids and counts).
- Nothing is reported as implemented or rendered from this plan: only from the QA results on the rendered files.
