# 01 — Course audit: Beginner course B1–B12

Prepared 2026-12-23, with a status update for the interaction rollout that started the same day.

**What each finding is based on:**

- **[verified]** means read in a file or measured, with a path or count given.
- **[proposal]** means a recommendation.
- **[unverified]** means not checked.

**What has not been done:** no video, voice, scene file or render was changed, produced or validated by this package. A separate rollout that started on 2026-12-23 at 16:45 has changed scene files and, by 17:40, re-voiced 8 classes. Section 7 covers it. Eight v24 stills of B1_04 were rendered for this audit (section 6.1); they are previews, not course output.

The data behind every table is in the JSON and CSV files of this folder. `build_package.py` rebuilds them; section 9 has the command.

## 1. Inventory reconciliation

| | Expected | Located | Missing |
|---|---|---|---|
| Modules | 12 (B1–B12) | 12 | 0 |
| Classes | 38 | 38 | 0 |
| Rendered videos | 38 | 38 (`output/Quantum_Beginner_38_Videos_18-12-2026/<class>_masterclass.mp4`) | 0 |
| Rendered scene files | 38 | 38 (`_render_v22/…/notepad/`, 26 classes; `_render_v23/…/notepad/`, 12 classes) | 0 |
| Voice timings as rendered | 38 | 38 (`tools/voice/woman_orig/` backup, or `tools/voice/woman/`; B4_04 uses `_render_v23/overrides/`) | 0 |
| Lesson plans | 38 | 38 (`course_content/<module>/<class>/plan.json` + `seg_NN.json`) | 0 |

Your class list matches `lectures_workspace/course/curriculum.json` exactly [verified]. The actual class titles are in `02-course-manifest.json`, so none was guessed from a lesson number.

**Out of scope:**

- `course_content/I1/I1_01` (Intermediate).
- Stray voice files in `assets/`: `B2_03`, `A2_01`, `P1_*`, `P2_02` and `B1_0x_ceo`. There is no B2_03 lesson.

**Reference files and materials not available** [verified by search of the repository, Downloads, Desktop and Documents]:

- `Course-redesign.md`: not found.
- `Lesson-checklist.csv`: not found. Every count here therefore comes from the course's own files (`curriculum.json`, `course_content/`, the rendered scene files), not from a checklist.
- An IBM Quantum account: 2 code cards that use `qiskit_ibm_runtime` were not run (no credentials are entered by this audit).

**Versions** (details in `02-course-manifest.json` → `versionIssues`):

| Kind | Finding |
|---|---|
| Missing | none: every expected class has a plan, a rendered scene file, voice timings and a video |
| Duplicate | the 38 MP4s exist twice (`output/Quantum_Beginner_38_Videos_18-12-2026/` and the archived pendrive copy, which also holds the only SRT/VTT captions); 8 superseded pre-v23 renders in `before_v23/`; render trees `_render_v16/v20/v21/v22/v23/v24`; course data in three layers (`course_content/`, `lectures_workspace/notepad/`, `_render_v2x/…/notepad/`) |
| Extra | `course_content/I1/I1_01` (Intermediate); voice files for B2_03 (no such lesson), A2_01, P1_*, P2_02 |
| Conflicting | 8 classes whose rollout base (`notepad_orig/`) differs from the rendered scene file: B3_02 (2 scenes), B4_01 (3), B4_03 (1), B4_04 (1), B5_03 (3), B6_01 (1), B8_02 (1), B12_01 (1). The rendered file is the correct one in all 8 (it holds the v23 corrections; the base still has the forbidden headings "From Prerequisites…" in B4_01 and "Python Basics" in B5_03) |

**Media check** [verified, ffprobe, `qa/media-probe.txt`]: all 38 published videos are H.264 1920×1080 at 30 fps with AAC 48 kHz audio; total 418.2 min. Durations per class are in `02` (`media`).

**One lesson traced from source to output (B1_02):**

1. Plan and script: `course_content/B1/B1_02/plan.json` + `seg_01.json`…`seg_11.json` (hand-written, `provenance: authored`).
2. Assembled scenes: `beginner_notepad.ts build` → `lectures_workspace/notepad/B1_02_scenes.json` and `tools/voice/ceo/B1_02_sentences.json` (4.6 s pause after each check question).
3. Rendered version: the copy in `_render_v22/lectures_workspace/notepad/B1_02_scenes.json` (named in `02` → `versions.renderedFrom`).
4. Voice: `edge_voice.ts` → `tools/voice/woman/B1_02_woman.wav` + `.cues.json` (as rendered: backup in `tools/voice/woman_orig/`).
5. Video: `render_masterclass.ts` + E1 lip-sync → `output/Quantum_Beginner_38_Videos_18-12-2026/B1_02_masterclass.mp4` (770 s), captions in the pendrive archive.
6. This package: 9 topics + 1 end challenge in `03`/`06` (ids `B1_02.seg_02.Q1`…`B1_02.END.Q1`), its scenes in `05`, narration in `08`, cue sheets in `09`, rows in `12`.
7. Rollout state: re-voiced at 17:11 (770 → 1,040 s); 3 unapproved rewordings applied (section 7). Not rendered.

Historical logs were used only to locate files. Coverage, counts and statuses here come from the current files.

**Representative videos.** You mention uploaded "first video of each module" examples. No uploaded files are in this workspace. This audit therefore covers all 38 rendered classes from their own files, so nothing had to be generalised from a sample.

## 2. Technology stack [verified: `package.json`, source tree, `CLAUDE.md`]

| Layer | What the project uses |
|---|---|
| Language | TypeScript on Node (tsx). Python 3.11 tools for voice, lip-sync and image generation. |
| Video composition | Remotion: `MasterClass` composition (`src/remotion/masterclass/MasterClass.tsx`, `stages.tsx`, `kit.tsx`). Older `NotepadLesson` composition (`src/remotion/compositions/Notepad.tsx`). |
| Render driver | `scripts/render_masterclass.ts` (full render, `STILLS=`, `CLIP=`, `PLAN_ONLY=1` dry run). Scene plans: hand-written `scripts/masterclass/B*.ts` for 10 classes, `autoMasterSpecs` for the rest. |
| Scripts | Hand-written `course_content/` → `scripts/beginner_notepad.ts build` → `lectures_workspace/notepad/<class>_scenes.json` + sentence list `tools/voice/ceo/<class>_sentences.json`. |
| Voice | Edge TTS `en-US-JennyNeural` (`scripts/edge_voice.ts`) → `tools/voice/woman/<class>_woman.wav` + `.cues.json` (one cue per sentence, measured 133.2 words per minute of speech). |
| Presenter | MuseTalk 1.5 lip-sync on face E1 (`tools/lipsync/`), overlaid by ffmpeg in `render_masterclass.ts`. |
| Encoding | ffmpeg via `@ffmpeg-installer/ffmpeg`, libx264 CRF 18, AAC 192k, loudnorm −16 LUFS. |
| Captions | `.srt` written from the voice cues by `render_masterclass.ts`. |
| Caching | Voice clips per sentence (`tools/voice/woman/<class>_clips/`) and the `renderHash` in `VideoExportWorker.ts`. Resumable runs (`CLAUDE.md`). |
| LLM pipeline | LangChain/LangGraph on OpenRouter (`src/langchain/`). **Not used** by the Beginner masterclass videos, which are hand-written and use no LLM (`CLAUDE.md` §5). |

## 3. Content structure [verified]

- **406 segments:** 38 class openers, **330 teaching topics** and 38 recap-and-close segments.
- **What counts as a topic:** a teaching segment of `plan.json`, cross-checked against the rendered scene file (same ids, same order). Bullets, scenes and titles are not counted as topics.
- **1,220 rendered scenes:** 479 `cards`, 287 cards checks, 91 `mathFormula`, 38 `codeCard`, 35 `circuit`, 33 `notebook`, 33 `bars`, 20 `measurement`, 15 `matrixDisplay`, 11 `bloch`, 1 `protocol`, and others. Per-scene data is in `05-scene-redesign-plan.json`.
- **Existing interactions:**
  - Every topic ends with exactly one check scene: 330 checks.
  - Every recap has a "Quick check": 38.
  - **0 topics lack an interaction.**

## 4. Existing interactions: delivery problems [verified from voice cues and code]

| Finding | Count | Evidence |
|---|---|---|
| Fixed 4.6 s thinking hold | 327 of 368 checks (326 topic checks + B1_01 recap) | `_render_v2x/scripts/beginner_notepad.ts:79` |
| No hold (no sentence ends with "?") | 5 (B1_02 seg_07, seg_10, recap; B2_02 seg_02; B11_03 recap) | cue files |
| Hold of only 0.65 s (renderer does not treat the scene as a check) | 36: 35 recap Quick checks + B12_04 seg_06 (a `comparison` scene) | cue gaps; check rule in `beginner_notepad.ts` |
| Question merged with its answer in one voiced sentence | 2 (B2_02 seg_02, B11_03 recap) | `src/tools/ttsTool.ts` `splitSentences` merges fragments under 3 words |
| "Pause:" opener, forbidden by `prompts.ts` rule 7 | 254 | first cue of each check |
| Countdown covers only the last 4 s of the hold | all holds | `stages.tsx` CheckStage (before the 2026-12-23 work-in-progress fix) |
| Question card shows the answer during the hold | 1 (B9_03 seg_02) | card text vs. final step |
| Question refers to a figure the card hides | 32 | `refersToVisual` in `07-question-bank.json` |

## 5. Scientific accuracy [verified]

- **All 368 answers were checked; none is wrong.** The methods were:
  - 49 on-screen equations recomputed by script;
  - every other numeric answer re-derived by hand;
  - conceptual answers read against the lesson and standard conventions (Qiskit bit order, tensor order, CHSH bounds, U(π,0,π) = X, and others).
- **Second-pass corrections to the question bank (2026-12-23).** These fix my own labels, not the lessons:
  - Two "Can you find / normalise…" tasks were labelled true/false. They are now "Mathematical calculation". One of them (B1_04 seg_03) had been introduced as "Here is a yes-or-no question".
  - Eight either-or questions are now multiple choice. Their options are the alternatives the question itself names.
  - 23 yes/no answers now start with the verdict the lesson reaches, and two answers were restated where the last step answered a different sub-question. Each change is recorded in `validationEvidence.resolvedIssues`.
- **Errors in the source to fix:**
  - S9: B4_04 scene 2 carries `shots: 100` while the narration and caption say 1024.
  - S1: B2_01 s22 is headed "Running Average" but shows only static bars.
  - Content problems logged in `frame_review.txt`:
    - B10_03 s11/12/31 (the OpenQASM 2 simplification);
    - B10_01 s13 (`git push` needs a configured remote);
    - B10_03 s13 (`qasm3.loads` needs `qiskit-qasm3-import`).
- **Code cards** (`qa/code-cards.json`; run 2026-12-23 with Qiskit 2.6.3, Qiskit Aer 0.18.4, NumPy 2.4.6, matplotlib 3.11.2 in an isolated folder, decision D7):

  | Result | Cards |
  |---|---|
  | Ran; output matches the card (2 of them by simulating the `counts -> {…}` claim, 1,024 shots) | 11 |
  | Ran without error; prints nothing, or its comments state no output | 9 |
  | **Ran; output differs:** B10_01 seg_09 prints `{np.str_('00'): np.float64(0.4999999999999999), …}` under NumPy 2, not `{'00': 0.5, '11': 0.5}` | 1 |
  | Fragment using `qc`/`backend` defined outside its class | 6 |
  | Needs an IBM Quantum account (`qiskit_ibm_runtime`): not run | 2 |
  | Bash, OpenQASM or pseudocode | 9 |

## 6. Visual problems [verified in frames of the 18-12-2026 renders; evidence in `visual-plan.md` §5–6]

Issue codes:
- **G1–G6:** shared issues across many scenes.
- **R1:** too much text for the time on screen.
- **S1–S10:** problems in single scenes.

The v24 status column comes from reading the committed v24 code. **v24 has not been rendered**, so every "addressed" entry still needs a render check.

| Tag | Issue | Scenes | v24 status |
|---|---|---|---|
| G1 | Hardware backdrop shows through the board | 871 | addressed in code: background only on chapter openings, opaque board |
| G2 | Heading printed twice | course-wide | addressed in code: info card removed |
| G3 | Code card half empty | 38 | partly: taller card, not fitted to content |
| G4 | Labels below 26 px on circuits, Bloch spheres, matrices | 63 | partly: `TYPE_MC.small` = 26, but 75 literal sizes of 18–25 px remain in `stages.tsx` |
| G5 | Notepad pages blank, pen covers ink, small strip text | 69 | **regression risk:** v24 shrinks the notepad (0.90 → 0.82) and strip (0.62 → 0.56) |
| G6 | Measurement scenes describe shots but show fixed bars | 20 | open |
| R1 | More than 15 characters per second | 21 | open |
| S1–S10 | Scene-specific | 11 | open; S8 partly |

**Totals:**
- 197 scenes need design work.
- 868 scenes need only a render check of v24.
- 155 scenes have no recorded issue.

### 6.1 v24 frames [verified on stills rendered 2026-12-23: `output/masterclass_review/B1_04_scene*.png`; renderer + rollout in progress]

| Still | Finding | Severity |
|---|---|---|
| scene 27 at 36% | the recap Quick check shows the answer `[0.6, 0, 0.8, 0]` RESULT during the 15 s hold: an early reveal | high |
| scene 1 at 51% | the bookend presenter is the `PRESENTER_CARD_FRAMES` woman, not the approved face E1 (D3) | high |
| scene 2 at 52% | the warm-up gets the hardware background: it is treated as a chapter opening | medium |
| scene 8 at 89% | cards stage about 60% empty: captions only, no glyphs | medium |
| scene 10 at 91% | the answer notebook page is about 60% blank (G5) | medium |
| scene 10 at 33% | the check card's hint "Topic: <section>" repeats the header title | low |
| scenes 28, 29 | the module revision card and the thinking bar "(Ns)" render as designed | ok |

These are one class only. Every other v24 statement in this package is about code or data, not frames.

## 7. Status of the interaction rollout started on 2026-12-23 [verified, read-only]

Since 16:45 the working tree has changed:
- `scripts/apply_interactions.ts` (new) rewrote all 38 `lectures_workspace/notepad/<class>_scenes.json` files, with backups in `notepad_orig/`, and regenerated `tools/voice/ceo/<class>_sentences.json`, with backups in `ceo_orig/`.
- The renderer files were edited: `MasterClass.tsx`, `stages.tsx`, `kit.tsx`, `render_masterclass.ts` and `beginner_notepad.ts`.
- Classes are being re-voiced one by one, with backups in `tools/voice/woman_orig/`. Snapshot 17:40: 8 classes re-voiced (B1_01–B1_04, B2_01, B2_02, B3_01, B3_02); their audio grew by 2,150.5 s in total, 90% of this package's estimate for them. B1_01 went from 567 s to 838 s, from 89 to 130 sentences. The rollout is still running, so re-run the checker for current counts.

This package edits none of those files. `tools/check_applied_interactions.py` compared them with the corrected plan, together with a `PLAN_ONLY=1` dry run of all 38 classes:

| Finding | Count | Severity | Cause |
|---|---|---|---|
| Base files older than the rendered ones: v23 corrections lost | 8 classes | **high** | the rollout starts from root `lectures_workspace/notepad/`, not from the rendered `_render_v22`/`_render_v23` files. Examples: B4_04 "unknown state" (no-cloning) becomes "brings \|+⟩ back"; B3_02 loses "ħ = 1"; B4_01 heading reverts to "From Prerequisites…", which `CLAUDE.md` forbids |
| Wording not yet approved went into the narration | 3 (B1_02 seg_07, seg_10, recap) | **high** | `apply_interactions.ts` tests `item.verification.status`; the field is `item.reviewStatus` |
| Check with no question card in the renderer | 10 | **high** | recap Quick checks of the 9 hand-planned classes keep their `mathFormula`/`cards` spec; B12_04 seg_06 is a `comparison` scene |
| Check with no thinking hold | 1 (B12_04 seg_06) | high | type `comparison` is not recognised as a check |
| Module-revision answers voiced with notation ("\|3 + 4i\| = √25 = 5") | 12 | **high** | narration built from on-screen answers |
| Scene and sentence files changed but voice not regenerated | 31 classes at 17:36 | high (render blocker) | rendering now would pair new scenes with old timings; the classes already re-voiced used the defective scene files above, so they need re-voicing after the fixes |
| Thinking time differs from the corrected plan | 9 | medium | plan corrected after the rollout: 2 tasks re-typed, 7 multiple-choice items now 10 s |
| Multiple-choice options not yet in the scene | 8 | medium | the plan gained `options` after the rollout |
| Figure hidden during the hold | 32 | medium | the plan had no `refersToVisual` field (added 2026-12-23) |
| Narration calls a calculation a yes-or-no question | 1 (B1_04 seg_03) | high | old plan label (fixed) |
| Answer steps reveal one sentence early | all checks | medium | `stageCues` shifted by the question-sentence change only, not by the added "Let's check." sentence |

## 8. Missing dependencies

- **Qiskit and NumPy:** installed 2026-12-23 in `tools/codecheck/site` (D7); see section 5.
- **v24 renders:** no v24 video exists. Only 8 v24 stills of B1_04 have been seen (section 6.1).
- **Writer and approval inputs:**
  - 6 rewordings to approve;
  - 101 misconception lines;
  - 87 spoken summaries;
  - 5 transitions;
  - worked answers for the 38 take-home practice tasks, or a decision to keep them as homework.
- **Render inputs:** the `_render_*` trees lack their `tools/` and lip-sync inputs. The root tree is the only complete one (`visual-plan.md` §2.5).

## 9. How to rebuild this package

```
cd quantum-course
python interaction_design/build_interaction_plan.py && python interaction_design/render_docs.py
python course_redesign/tools/verify_code_cards.py
# optional: PLAN_ONLY=1 npx tsx scripts/render_masterclass.ts <class> > <dir>/<class>.tsv   (all 38 classes)
python course_redesign/tools/check_applied_interactions.py [<dir>]
python course_redesign/build_package.py
python course_redesign/tools/check_package.py   # cross-file ids and counts: 23 checks, all pass on 2026-12-23
```
