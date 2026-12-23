# Visual improvement plan: Quantum Beginner course, 38 lectures

Prepared 2026-12-23 from the repository, the rendered videos and the render logs in `quantum-course/`. Re-checked the same day in a second pass (frames for the 19 lessons not yet viewed, measurement stage code, brief search repeated); the additions are G6, S9, S10, the extra evidence under G1/G3/G4/G5 and section 11.
**This is a plan only. No video, scene file or render code was changed while making it.**

Labels used throughout:

- **[verified]**: checked during this review against files, frames or measurements named next to it.
- **[log]**: taken from a historical log of a past run (`frame_review.txt`, `progress.txt`). It shows what happened then, not the state now.
- **[unverified]**: not checked. Treat it as a question to answer before acting.

> About the brief: the request mentions a shared brief (`Course-redesign.md`, `Lesson-checklist.csv`). Neither file exists anywhere under `quantum-course/`, nor in nine earlier searches of C: and D:, nor in the repeated search on 2026-12-23 (whole disk to depth 6, plus Downloads, Desktop and Documents). This plan therefore follows the request text itself. If those files appear, recheck sections 4–8 against them.
>
> Related files that are **not** the brief, cited only as history **[verified: read]**: `docs/visual_redesign/README.md` (2026-11-02; a B1_01 `ConceptMotionScene` prototype that itself says its build/render was not verified), `docs/visual_redesign/INVENTORY.md` and `inventory.json` (2026-11-04; a Stage 1 audit of an older pipeline, superseded by the masterclass renderer), and `Downloads/qnova_visual_redesign_project.zip` (an October–November source snapshot whose `REDESIGN_README.md` is a slightly different copy of that README). None of them describe the 18-12-2026 videos.

---

## 1. What was inspected

| Source | Path | Used for |
|---|---|---|
| Final videos (38 MP4) | `output/Quantum_Beginner_38_Videos_18-12-2026/*_masterclass.mp4` | durations, sizes (ffprobe) |
| Render logs of those videos | `output/Quantum_Beginner_38_Videos_18-12-2026_output_logs/` (`progress.txt`, `plan.tsv`, `frame_review.txt`, `qa/<id>/`, `worker.sh`, `redo_v23.sh`, `fill_pendrive.mjs`) | which code rendered what, past review notes, QA frames |
| Render code, batch | `_render_v22/` (scripts, src, lectures_workspace) | 26 lessons |
| Render code, corrections | `_render_v23/` (same layout plus `overrides/`) | 12 lessons |
| Course order and titles | `lectures_workspace/course/curriculum.json` | lesson titles; lesson IDs never used to guess topics |
| Working scene files | `lectures_workspace/notepad/<id>_scenes.json` | compared with the rendered copies |
| Earlier lesson plans | `course_content/<module>/<id>/plan.json`, `seg_*.json` | learning objectives (source layer before the scene files) |
| Voice timing | `tools/voice/woman/<id>_woman.cues.json` (B4_04: `_render_v23/overrides/B4_04_woman.cues.json`) | scene time windows |
| Captions | `archive/**/PENDRIVE_38_QUANTUM/<id>_masterclass.srt` | present for all 38 |
| Earlier redesign notes (history only) | `docs/visual_redesign/README.md`, `INVENTORY.md` | background; superseded |

The scene time windows used in this plan are real. For every one of the 38 videos, the length measured with ffprobe equals the last voice cue plus 2 s (`render_masterclass.ts:407`), to within 0.02 s **[verified]**. The cue files listed above are therefore the timing that was actually rendered. Each scene window runs from its first sentence to the first sentence of the next scene, as the renderer's `sceneSpan` (`render_masterclass.ts:413-417`) defines it. The renderer starts each frame range 8–9 frames before that boundary.

Frames were reviewed with the QA pictures in `qa/<id>/sNN_95.png`. `qa_new.mjs:26` grabbed these from the rendered video at 95% of each scene. In this review I looked at 144 of them, covering all 38 lessons: 30 in the first pass (19 lessons) and 6 per lesson for the other 19 lessons in the second pass. The appendix lists them per lesson. The other 1,076 scenes were assessed from data only, and the appendix marks them that way.

---

## 2. Reconciliation of the 38 expected lessons

### 2.1 Coverage

`curriculum.json` lists **38 Beginner classes (B1–B12)**. Each one has exactly one final video, one scene file in the version that rendered it, one voice cue file, one QA report, and one SRT in the archive **[verified]**:

| Module | Lessons (title from `curriculum.json`) | Rendered by |
|---|---|---|
| B1 The Mathematics of Quantum States | B1_01 Complex Numbers · B1_02 Vectors, Inner Products & Orthogonality · B1_03 Matrices, Unitary & Hermitian Operators · B1_04 Eigenvalues, Eigenvectors & Tensor Products | v22 ×4 |
| B2 | B2_01 Probability, Expectation & Variance · B2_02 Bayes' Theorem, Sampling & Shots | v22, **v23** |
| B3 | B3_01 From Classical Physics to Wave–Particle Duality · B3_02 The Postulates & the Schrödinger Equation · B3_03 Measurement, Uncertainty & Two-Level Systems | v22, **v23**, v22 |
| B4 | B4_01 Classical Bits vs Qubits · B4_02 Dirac Notation, Superposition & Measurement Bases · B4_03 Global vs Relative Phase & the Bloch Sphere · B4_04 Measurement & the Born Rule | v22, v22, **v23**, **v23** |
| B5 | B5_01 Boolean Logic & Reversible Computing · B5_02 Calculus, Gradients & Optimization · B5_03 Algorithms, Complexity & Python Tools | v22 ×3 |
| B6 | B6_01 Pauli Gates & the Hadamard Gate · B6_02 Phase Gates & Rotation Gates · B6_03 The General Single-Qubit Gate & Measuring in Other Bases | **v23** ×3 |
| B7 | B7_01 Multi-Qubit States: Product vs Entangled · B7_02 Bell States & the CHSH Test · B7_03 No-Cloning & Partial Measurement | v22 ×3 |
| B8 | B8_01 CNOT, CZ, SWAP & Controlled Gates · B8_02 Observables, Expectation Values & GHZ/W States · B8_03 Toffoli Gates & Phase Kickback | v22, **v23**, v22 |
| B9 | B9_01 The Circuit Model & Universal Gate Sets · B9_02 Circuit Cost & Dynamic Circuits · B9_03 Adiabatic Computing, Parallelism & Interference | v22, v22, **v23** |
| B10 | B10_01 Setting Up and Building Circuits in Qiskit · B10_02 Simulators & Real Cloud Hardware · B10_03 OpenQASM & Interpreting Results | v22 ×3 |
| B11 | B11_01 Quantum Teleportation, Step by Step · B11_02 Superdense Coding & Entanglement Swapping · B11_03 Protocol Simulation Lab | v22 ×3 |
| B12 | B12_01 Oracles, Query Complexity & Deutsch's Algorithm · B12_02 Deutsch–Jozsa & Bernstein–Vazirani · B12_03 Simon's Algorithm & What These Algorithms Teach · B12_04 The Quantum Landscape | **v23** ×3, v22 |

Totals:

- 1,220 scenes and 418.2 minutes of video. Every file is 1920×1080.
- Every QA report reads clean: duration, loudness about −16 LUFS, no black frames, no empty boards, notepad where planned **[verified: all 38 `qa/<id>/report.txt`]**. QA does **not** judge layout quality, legibility or overlap.

Which version rendered each lesson **[verified]**: `progress.txt` records "redo finished" for 12 lessons, and each final MP4's modification time matches its redo time (for example, B6_02 at 16:47 and B9_03 at 19:01). The remaining 26 lessons come from the `_render_v22` batch (`worker.sh`).

### 2.2 Missing and extra items

- **Missing:** none of the 38.
- **Extra, outside the 38:** `course_content/I1/I1_01/` is an Intermediate lesson, with a matching `assets/I1_01_voiceover.mp3`. It is out of scope here.
- **Stray voice assets** in `assets/` from an older pipeline: `B2_03_voiceover.mp3`, `A2_01_…`, `P1_01–04_…`, `P2_02_…`, `B1_0x_ceo_voiceover.mp3`.
  - **`B2_03` does not exist in `curriculum.json`**: module B2 has only B2_01 and B2_02 **[verified]**.
  - The final renders don't use these files. The renderer reads `tools/voice/woman/` (`render_masterclass.ts:386`).
  - Recommendation: move them to the archive. Don't treat B2_03 as a missing lesson.
- **No lesson IDs are absent from the renders.** The `ALL` list in `worker.sh` has 39 entries only because `B4_02` appears twice (first and in position 13). That is a duplicate in the job list, not a 39th lesson **[verified]**.

### 2.3 Duplicates

| What | Where | Status |
|---|---|---|
| 38 final MP4s | `output/Quantum_Beginner_38_Videos_18-12-2026/` | the delivery set |
| Same 38 MP4s plus SRT/VTT | `archive/…/PENDRIVE_38_QUANTUM/` | [log] byte-identical to the final renders at 19:04 on 16 Dec. This is the **only** copy of the captions. |
| 8 pre-correction renders | `…_output_logs/before_v23/` (B2_02, B3_02, B4_03, B4_04, B6_01, B6_03, B8_02, B9_03) | superseded; keep only as before/after evidence |
| Two render trees | `_render_v22/`, `_render_v23/` | v23 = v22 plus fixes. v16/v20/v21 are older still. |
| Course data, three layers | `course_content/` (+ `course_content.zip`), `lectures_workspace/notepad/`, `_render_v2x/lectures_workspace/notepad/` | see 2.4 |

`before_v23/` holds 8 files, but 12 lessons were redone:

- B12_01, B12_02 and B12_03 were deliberately never batch-rendered: they were "claimed", per `frame_review.txt` **[log]**.
- Why there is no pre-redo copy of **B6_02** is **[unverified]**.

### 2.4 Version differences: what the videos show vs. what the workspace holds

The scene files were compared byte for byte **[verified]**:

- **Six lessons have corrections only inside `_render_v23`.** For B3_02, B4_03, B4_04, B6_01, B8_02 and B12_01, the workspace copy equals v22, and v23 has the fixes that are in the videos. These fixes are described in `frame_review.txt`: hbar = 1 on screen in B3_02 s19/s21; the B4_04 s17 wording; "common factor 1/√2 left out" in B12_01 s22. **Anyone who renders from `lectures_workspace/` will silently bring the errors back.**
- **Two lessons have workspace edits that no video contains.** For B4_01 and B5_03, the workspace differs from v22 and v23, which are identical to each other. For example, B4_01 scene 1: the video subtitle is "Where Modules B1 to B3 come together", while the workspace has "Where the foundations come together". For B4_01, the project rule in `CLAUDE.md` ("No video heading may say Foundations / Basics / Prerequisites") settles it: the workspace wording, with section "From Prerequisites to Qubits" and subtitle "…the foundations…", breaks the rule, and the rendered wording follows it **[verified: rule text and both files]**. Don't copy the workspace version of B4_01 into a render. For B5_03 the intended version is still **[unverified]**: file times can't settle it, because the workspace copy shows 2026-11-20 and may only be a copy date.
- **Code:** 26 videos come from v22 code. They therefore don't include the v23 drawing fixes (Bloch paths, separate lanes for parallel gates, p-hat placement, raised exponents, `U_f` notation). The past review found these 26 lessons without those faults **[log]**, but nobody has re-checked them against v23 rules **[unverified]**.
- **Layouts:** `plan.tsv` (1,220 rows) equals a fresh `PLAN_ONLY=1` dry run of each lesson's own render version **[verified, 0 differing rows]**. It can therefore be used as the scene-by-scene layout record.

### 2.5 Can the videos be rendered again? Not as the folders stand

- `_render_v22/tools/` and `_render_v23/tools/` are **empty**, and so is `output/lipsync_work/`. The renderer needs:
  - `tools/voice/woman/<id>_woman.wav` and `.cues.json`
  - `tools/voice/ceo/<id>_sentences.json`
  - `output/lipsync_work/E1/<id>_presenter.mp4` (`render_masterclass.ts:386-388, 453`)

  These exist only at the `quantum-course/` top level (38 of each) **[verified]**. They were probably folder links that didn't survive the move from `d:/charan_technologies` **[unverified]**.
- `worker.sh`, `redo_v23.sh` and `start_renders.ps1` hard-code `d:/charan_technologies/quantum-course` and `output/quantum_design_2026-12-15`. `START_RENDERS.cmd` still points at that folder name, which no longer exists.
- Lip-sync could not be regenerated on 16 Dec, because Windows app control blocked Python **[log]**.

**Step 0 of any implementation:** restore those inputs into one render tree (v23), and make the paths relative. Then show that one unchanged lesson renders identically before changing anything.

---

## 3. From one lesson to a video: B1_01 traced

Entry point: `scripts/render_masterclass.ts <classId>`, run from inside a render tree (`worker.sh:10`, `redo_v23.sh:16`).

| Step | What happens | Code (in `_render_v23/`) | B1_01 values |
|---|---|---|---|
| 1. Scenes | reads `lectures_workspace/notepad/<id>_scenes.json`; falls back to `episodes/<id>_episode.json` | `render_masterclass.ts:345-348` | 30 scenes |
| 2. Layout specs | hand-written spec for 10 lessons (B1_01–04, B2_01, B3_03, B7_02, B8_03, B9_01, B9_03); `autoMasterSpecs` for the other 28 | `:350-361`, `:110` | `scripts/masterclass/B1_01.ts` |
| 3. Policies | `enforcePracticalVisualPolicy` → `applyDataGuard` (drops a drawing when the scene lacks its data) → `notepadForComplex` (white notepad only for scenes listed in `masterclass/notepadScenes.ts`) → `SCENE_VISUALS` hand pictures | `:362-367`, `:176`, `:242`, `:309` | notepad in s11, 12, 14, 15, 21, 24 |
| 4. Labels | heading text sets the mode letter: "What we learned" → G, "Quick check" → F, "Worked example" → E | `:369-375` | s11 → E · Worked Example |
| 5. Timed text | sentence cues (`woman.cues.json`) plus pauses (`ceo/<id>_sentences.json`); `sceneNotes` turns scenes and cues into notepad lines | `:386-389`, `:400-401` | 30 scenes, 0:00–9:29.1 |
| 6. Composition | Remotion `MasterClass`. Header: chapter + section + progress bar. Left: presenter card `CAM` 512×640 and info card `INFO` 512×260. Right: board `BOARD` 1280×920 at (592, 112). Backdrop: `QuantumBackdrop` | `src/remotion/masterclass/MasterClass.tsx:64-68, 183-305` | |
| 7. Stage drawings | 40+ stage kinds (cards, mathFormula, circuit, bloch, codeCard …) | `stages.tsx` (2,193 lines), `quantumStages.tsx`, `kit.tsx` | |
| 8. Video | `renderMedia` h264 crf 19 → `ffmpeg`: lip-synced presenter in a 420 px circle at (94, 148), loudness normalised to −16 LUFS, AAC 192k | `render_masterclass.ts:458-475` | |
| 9. Captions | SRT from the cues (a separate track, never burned in) | `:482` | |

---

## 4. Shared design decisions vs. scene-specific work

**Shared:** one change fixes every lesson. All of these live in `MasterClass.tsx`, `QuantumBackdrop.tsx`, `kit.tsx`, `stages.tsx`.

- Frame grid: header, presenter card, info card and board positions (`MasterClass.tsx:64-68`). This was the user's decision: the presenter circle stays on screen for the whole video (`:48-49`, `:230-236`).
- Backdrop artwork and how much it shows through the board (`QuantumBackdrop.tsx`, `boardVeil` `MasterClass.tsx:89-95`).
- Type scale `TYPE_MC = { title 54, subtitle 32, eq 50, eqLarge 66, label 30, note 27, small 22 }` (`kit.tsx:30`).
- Stage templates: cards grid, code card, matrix grid label, circuit labels, Bloch sphere, notepad and pen.
- Policies: notepad only for multi-step working (`notepadScenes.ts`); mode letters (step 4 above).

**Scene-specific:** the data or the hand-written spec for one scene has to change. Data lives in `<id>_scenes.json`; specs in `scripts/masterclass/<id>.ts` or `sceneVisuals.ts`. Section 6 covers these, and the appendix carries the tags.

Every shared change shifts the picture in all 38 lessons. Every lesson then needs a re-render (about 12 minutes each, per `progress.txt`) and a new QA pass.

---

## 5. Shared issues (G-tags in the appendix)

### G1. The backdrop machine shows through the board. 871 scenes.

- **Evidence [verified in frames]:** B1_01 s3, s6, s10; B1_02 s29, s32; B11_01 s14; B12_03 s7; B8_01 s4. The gold quantum-computer artwork sits behind cards and formulas on the right side of the board. In B11_01 s14 the "Bob" box, the dotted Bell-pair line and the yellow classical-bit arrow run straight into it. In B12_03 s7 the three measurement boxes overlap it.
- **Second pass [verified in frames]:** the GHZ circuit's targets in B8_02 s25 and the measurement boxes in B8_03 s22 sit on the machine; the bracket of the U matrix in B6_03 s4 runs up against it. Most other second-pass frames show the same faint machine behind cards.
- **Cause [verified in code]:**
  - The machine is drawn at `CX = 1655` (`QuantumBackdrop.tsx:6`), which is inside the board (x 592–1872).
  - `boardVeil` gives the board only 0.50 opacity for `cards`, `mathFormula`, `protocol`, every pause/check scene and the notebook (`MasterClass.tsx:94`), and 0.84 for everything else (`:95`).
  - Even at 0.84 the machine stays faintly visible (B6_01 s10, B8_01 s4).
- **Affected:** every scene whose layout is `stage:cards`, `stage:mathFormula`, `stage:protocol` or `check->stage:*` (871 of 1,220; tagged G1).
- **Proposed change:**
  - Keep the full machine for `title` and `outro`.
  - For every other stage, use a board fill of at least 0.90, or fade the backdrop image to ≤ 15% opacity while a teaching stage is up. Animate between the two over the existing scene transition (`k`, `MasterClass.tsx:201-206`).
  - Don't move or re-crop the artwork; it was the user's choice on 2026-12-15 (`QuantumBackdrop.tsx:1`).
- **Acceptance checks:**
  1. In the 95% QA frames for B1_01 s3, s10; B11_01 s14; B12_03 s7; B1_02 s32, no gold or machine detail is visible inside the board rectangle.
  2. Text contrast against the board is at least 4.5:1 at the brightest backdrop point behind the board.
  3. Rerun `qa_new.mjs`. Its "empty board" test uses brightness < 0.15 over x 600–1400 (`qa_new.mjs:28`). A darker board must not set it off falsely; retune that threshold if it does.

### G2. Each heading appears twice.

- **Evidence [verified in frames]:** 14 of the 30 frames I viewed, including B5_03 s13, B6_01 s10/s20, B2_01 s22, B3_02 s19, B4_03 s10, B11_03 s7, B12_02 s7, B12_03 s7, B8_01 s4, B6_02 s28, B10_02 s7 and B10_03 s20.
  - The info card prints `scene.heading` and `subheading` (`MasterClass.tsx:288-296`).
  - Most stages draw the same heading and subheading at the top of the board, for example matrix (`stages.tsx:1613-1614`) and code (`stages.tsx:1747+`).
  - In B1_03 s5, the line "X = [[0, 1], [1, 0]], |0⟩ = [1, 0]ᵀ" appears three times: the info card, the strip header, and the first strip line.
- **Proposed change (a design decision the user must make):**
  - **Option A:** the info card keeps mode + heading; stages drop their own heading and gain about 70 px of board height.
  - **Option B:** the info card shows what the viewer should look at, taken from `scene.caption`, instead of repeating the subheading.
- **Acceptance check:** no string longer than 12 characters appears twice in the same frame, apart from the chapter header. Check on the frames listed above.

### G3. Code cards are half empty. 38 scenes.

- **Evidence [verified in frames]:** B5_03 s13, B9_01 s16, B11_03 s7 and B10_02 s7. The code fills only the top 35–55% of the card. Second pass: B7_02 s10, B8_02 s20, B9_02 s22 and s25, B10_01 s25, B11_02 s13 show the same.
- **Cause [verified in code]:** the card height is fixed at `h − 280` (`stages.tsx:1759`). Font size is limited only by the longest line (`:1757`), and line spacing is capped at 58 px (`:1760`).
- **Proposed change:** set the card height to its content (`lines × lineStep + 70`) and centre it vertically. Alternatively, allow a larger code size, up to 30 px, when width allows. Neither option changes the code text.
- **Acceptance check:** empty space inside the code card is no more than 20% of its height on all 38 code scenes, using the frames from `STILLS=all`.

### G4. Small labels on diagrams. 63 scenes: circuit, Bloch, matrixDisplay.

- **Evidence [verified in frames]:**
  - Matrix names such as `Y = iXZ` (B6_01 s10), `CNOT` (B8_01 s4) and `H = (ω/2)·Z =` (B3_02 s19) use `TYPE_MC.small` (22 px) **below** the matrix (`kit.tsx:191-195`).
  - The `Z-measure` gate labels are 19 px (`stages.tsx:1388`).
  - The Bloch axis labels `|+i⟩ (+Y)` and `|−i⟩ (−Y)` sit on the dashed equator and touch it (B4_03 s10, B6_02 s28, B10_03 s20).
  - Where the Bloch labels are sized in code was not found **[unverified]**.
  - Second pass: the labels "Truth table" and "CNOT table" (B5_01 s7, s19) and "U(θ, φ, λ)" (B6_03 s4) are small type under the matrix; the "local limit |S| ≤ 2" label sits on the dashed line in B7_02 s25; the 4-qubit doubling boxes in B4_01 s14 are tiny.
- **Mobile:** the videos play on the LMS, which also serves phones. On a 375 px-wide phone, a 1080p frame is shown at about 0.2×, so a 22 px label is about 4 px tall.
- **Proposed change:**
  - No label below 26 px at 1080p.
  - Matrix names go to the left of the matrix at equation size (`NAME =  [ … ]`) instead of in small type underneath.
  - Bloch labels move outside the sphere, with a leader line, where they would touch the equator.
- **Acceptance check:** downscale the 95% frames of the scenes listed to 640×360. Every label is readable, and no label overlaps a line or arrow (inspect visually).

### G5. Notepad pages and strips. 69 scenes: notebook and strip layouts.

- **Evidence [verified in frames]:**
  - **B1_01 s11 (3:04.85–3:24.02):** the pen graphic covers the end of the margin note "← collect real and imaginary p…" at 95% of the scene.
  - **B2_02 s9:** three lines of working leave about 70% of the white page empty, a large bright area in a dark video.
  - **B1_03 s5:** in strip mode the handwriting is small, and the first two lines repeat (see G2).
  - **Second pass:** mostly blank pages at 95% in B3_03 s8, s12; B4_01 s9; B4_02 s8, s9, s11; B5_02 s8, s11, s17; B6_03 s6; B7_02 s23; B7_03 s22; B8_02 s14; B8_03 s23; B11_02 s11; B12_01 s14, s24.
  - The pen is drawn by `Pen` in `src/remotion/compositions/Notepad.tsx:289-290`. How far the margin notes reach is not yet measured **[unverified]**.
- **Proposed change:**
  - Park the pen outside the text block once a note finishes.
  - When a page holds four lines or fewer, use the narrow strip layout, or scale the page to its content.
  - Drop the repeated first strip line when it equals the strip header.
- **Acceptance check:** at 50% and 95% of all 69 scenes, the pen never covers ink, and no notebook page is more than 60% blank at 95%.

### G6. Measurement scenes talk about shots but show fixed probabilities. 20 scenes (layout `stage:measurement`).

- **Evidence [verified in frames]:** B2_01 s22 (S1), B3_01 s25, B3_03 s4, B4_04 s2 and s7, B8_02 s22. Each shows two to four bars that grow once to their Born-rule value and stop. Nothing is sampled or counted, although headings and narration describe repeated runs ("Counts Fluctuate", "Shots Fill In the Picture", "Simulated Shots"). In B4_04 s7 the narration says the tallies "drift towards thirty and seventy percent"; the bars sit at exactly 30% and 70%.
- **Cause [verified in code]:** `MeasurementStage` (`_render_v23/src/remotion/masterclass/stages.tsx:1790-1834`) draws `outcomes[].probability` as bars and prints `` `${scene.shots} shots` `` in the subtitle (`:1795`, `:1800`). It has no sampling or tally. `CLAUDE.md` describes the older `MeasurementScene` as "100 runs filling a grid with live tallies"; the masterclass stage does not do this.
- **Data [verified]:** all 20 scenes carry `shots: 100`, including B4_04 s2, whose own narration and caption say 1024 shots (S9). The value looks like a default, not a lesson decision **[unverified]**.
- **Proposed change:** keep the probability bars as the "ideal" layer, and add a tally that fills shot by shot across the scene's sentences, ending at counts that come from a fixed, seeded sequence so every render is identical. Label it "simulated shots". Where a scene is about the ideal distribution only (for example B12_01 s26 "Deterministic: one query"), keep the bars and drop "· 100 shots" from the subtitle. **Simulated counts are new on-screen numbers: get the user's approval for the approach before rendering.**
- **Acceptance checks:** (1) at 50% of each of the 20 scenes the tally is part-way and at 95% it is complete; (2) the final counts add up to the `shots` value shown; (3) no subtitle states a shot count that the narration contradicts; (4) two renders of the same scene give identical counts.

### R1. Too much text for the time on screen. 21 scenes.

- **Data [verified]:** on-screen characters divided by scene duration is above 15 per second for 21 scenes. The highest:
  - B11_03 s7: 23.0/s
  - B10_02 s7: 22.0/s
  - B10_02 s19: 21.5/s
  - B1_01 s10: 20.6/s

  Most are code scenes. The 15/s threshold is this plan's proposal, not a project rule.
- **Proposed change:** reveal the lines in step with the narration sentences, as the cards stage already does for its cards. Don't add hold time, because it would shift the whole voice track and the lip-sync.
- **Acceptance check:** in each R1 scene, every line or card is fully visible at least 3 s before the scene ends. Check frames at 50% and 95%.

---

## 6. Scene-specific issues (S-tags)

| Tag | Lesson · scene · window | Seen [verified in frame] | Source | Proposed change | Acceptance check |
|---|---|---|---|---|---|
| S1 | B2_01 s22 · 8:33.42–8:51.56 · "Repeated Runs: The Running Average" | Shows two static bars (80% / 20%). No running average is drawn, although the heading and narration describe one. | `_render_v22/…/B2_01_scenes.json` scene 22: only `outcomes`, `shots: 100`, `caption` "the running mean settles near 0.6" | Add a horizontal line at the expected value 0.6 = 0.8·(+1) + 0.2·(−1), which follows from the scene's own numbers. **A sampled running-mean curve would need invented data; don't add one without the user's approval.** | Frame shows the bars plus a labelled 0.6 line; numbers match the caption |
| S2 | B3_02 s19 · 6:34.34–6:56.84 · "A Single Qubit's Hamiltonian" | The label "H = (ω/2)·Z =" sits under the matrix in small type, so the equation reads backwards | scene `name` "H = (ω/2)·Z ="; `kit.tsx:191-195` | Covered by G4: name to the left at equation size | Frame reads "H = (ω/2)·Z = [matrix]" on one line |
| S3 | B1_01 s10 · 2:50.55–3:04.85 · "The Two Basic Rules" | The card 02 formula "(a + bi)(c + di) = (ac − bd) + (ad + bc)i" touches the card edges; the caption wraps to "then i² / = −1"; R1 at 20.6/s | `scripts/masterclass/B1_01.ts` (hand spec) | Stack the two cards vertically, full board width; reveal card 02 at its sentence | Formula has ≥ 24 px padding; caption on one line |
| S4 | B1_01 s11 · 3:04.85–3:24.02 · "Worked Example" | Pen covers the end of the last margin note | notepad (G5) | G5 pen parking | Full note visible at 95% |
| S5 | B1_03 s5 · 1:19.89–1:45.23 · "Worked Example: X\|0⟩" | Same line three times; strip text small | scene `subheading` and first `steps` line | G2 and G5 | Each string appears once |
| S6 | B2_02 s9 · 2:46.60–3:13.51 · "Calculating the Posterior Probability" | Three lines on a full white page | notebook layout | G5 (strip or fit-to-content page) | ≤ 60% blank |
| S7 | B6_01 s20 · 6:16.99–6:34.00 · "Sandwiching Z between Hadamards" | Three gates on one wire across 1,280 px; about 70% of the board empty | circuit stage | Scale the circuit up (gate boxes about 1.6×) and centre it; G1 for the right-most H | Circuit spans 50–70% of board width, clear of the backdrop |
| S8 | B11_01 s14 · 3:58.41–4:17.65 · "Four Steps" | Left half sparse; Bob box and arrow hit the backdrop | `protocol_flow` (the only one in the course) | G1, then lay the steps out on a left-to-right timeline using the scene's four existing labels | Nothing crosses the board edge or the backdrop; all four steps readable |
| S9 | B4_04 s2 · 0:13.24–0:32.86 · "A First Measurement" | Subtitle ends "· 100 shots"; caption says "1024 shots give about 512 of each" | `_render_v23/lectures_workspace/notepad/B4_04_scenes.json` scene 2: `shots: 100`, but narration says "over ten twenty-four shots, about five hundred twelve of each" | Set `shots` to 1024 so data, subtitle, caption and narration agree (no narration change) | Frame subtitle reads "1024 shots"; no other text changes |
| S10 | B5_01 s7 "Truth Tables" and s19 "The CNOT Truth Table" | Bare 0/1 grid with no column headers; the column names appear only in small type ("Columns: A, B, AND, OR, XOR") | `_render_v22/…/B5_01_scenes.json` scenes 7 and 19: `rows` plus `explanation` naming the columns | Draw a header row from the column names already in `explanation` (A, B, AND, OR, XOR; control/target in → out), with a divider between inputs and outputs | Each column has a readable header ≥ 26 px; values unchanged |

Same pattern as S7, seen in the second pass: one-wire circuits spread thinly across the board in B6_03 s19 and s22 and B7_01 s14. Apply the S7 change to every circuit with a single wire.

Problems recorded earlier in `frame_review.txt` **[log]** that are content, not layout. They are not part of this visual plan:

- B10_03 s11/12/31: the OpenQASM 2 simplification.
- B10_01 s13: `git push` needs a connected remote first.
- B10_03 s13: `qasm3.loads` needs `qiskit-qasm3-import`.
- B4_04 s17: lip track not exact for the re-voiced sentence.

Each of these needs new voice and lip-sync, and the user's approval.

---

## 7. Stress tests: use these to judge every shared change

| Tag | What | Lesson · scene · window | Why it is the extreme |
|---|---|---|---|
| T1 | **Longest single text** | B9_01 s16 · 4:43.1–5:06.7 · "The Same Circuit as a Matrix, in NumPy" | 301-character code block, 6 lines up to 59 characters (max of all 1,220 scenes) |
| T2 | **Densest layout** | B11_03 s7 · 1:55.0–2:14.1 · "A Self-Checking Teleportation Test" | 438 on-screen characters (most of any scene), and the highest reading load: 23.0 characters/s |
| T3 | **Most complex sequence** | B1_02 s15 · 5:17.6–5:55.6 · "Same State, Two Bases: \|+⟩" | longest scene in the course (38.0 s, 6 sentences); panel with 5 cards revealed one by one, while the axes rotate 45° under a fixed arrow |
| T4 | **Densest diagram** | B12_02 s7 and B12_03 s7 · "Deutsch–Jozsa with n = 3" / "Simon's Circuit for n = 3" | 12 gate entries each, on 4 and 6 wires; three measurements plus `Z-measure` labels next to the backdrop |

Every shared change (G1–G6) passes only when T1–T4 still fit the board, with nothing clipped, overlapping or below 26 px. Check with `CLIP=` samples, using `render_masterclass.ts:422-449`.

---

## 8. Before/after layout sketches by scene type

The 21 scene `type`s in the data map to 12 layout families (`plan.tsv`). Each sketch uses content from a real frame. ▓ = presenter card, ░ = backdrop machine visible.

**Type → family:**

- `equation_build` (333), `comparison` (195), `pause_question` (321), `pause_check` (9) → cards, check, notebook or strip
- `math_formula` (105) → mathFormula or panel
- `title` (38) → title
- `outro` (38) → outro
- `code_snippet` (38) → codeCard
- `circuit` (35) → circuit
- `bar_chart` (33), `measurement` (21) → bars or measurement
- `matrix` (19), `matrix_plane` (6) → matrixDisplay, rows or strip
- `bloch` (11) → bloch
- `vector_plane` (9), `line_to_plane`, `complex_plane`, `complex_number_motion`, `conjugate_motion`, `unit_circle_motion` → geometry panel
- `protocol_flow` (1) → protocol

**8.1 Cards: B1_01 s10 "The Two Basic Rules" (G1, R1, S3)**
```
BEFORE                                             AFTER
▓▓▓▓ │ Add part by part, multiply by expanding     ▓▓▓▓ │ Add part by part, multiply by expanding
▓▓▓▓ │ ┌01──────────────┐┌02─────────────░░┐      ▓▓▓▓ │ ┌01──────────────────────────────────┐
▓▓▓▓ │ │(a+bi)+(c+di)=… ││(a+bi)(c+di)=(ac│░░     ▓▓▓▓ │ │ (a+bi)+(c+di) = (a+c)+(b+d)i       │
info │ │adding: real…   ││−bd)+(ad+bc)i ░░│░      info │ └────────────────────────────────────┘
card │ └────────────────┘└multiplying…i²/=−1┘      card │ ┌02 (appears with its sentence)──────┐
     │                         ░░ machine ░░           │ │ (a+bi)(c+di) = (ac−bd)+(ad+bc)i    │
                                                       │ └────────────────────────────────────┘
```
**8.2 Pause / check cards: B1_01 s6 "What is i⁷?"**: before, three cards with card 03 hanging over the backdrop. After: a 3-column row clear of the backdrop (G1), and the reveal timing kept from `check.after`.

**8.3 mathFormula: B1_02 s29 "Probabilities from Overlaps"**
```
BEFORE: b_k label ░ overlaps machine top-right; formula box + 3 bullet rows      AFTER: same rows, board fill ≥0.90 (G1); b_k label inside the formula box header
```
**8.4 Notebook: B2_02 s9 "Calculating the Posterior Probability" (G5, S6)**
```
BEFORE                                   AFTER
│┌──────────── white page ───────────┐│ │┌─ strip ─────┐  Likelihood × prior
││ Calculating the Posterior …       ││ ││ 0.95×0.5    │   = 0.475
││ 3 lines of working                ││ ││ ÷ 0.5       │  Posterior = 0.95
││ (≈70 % blank)                     ││ │└─────────────┘  (board shows result)
│└───────────────────────────────────┘│
```
**8.5 Strip + drawing: B1_03 s5 "Worked Example: X|0⟩"**: before: strip header and line 1 repeat "X = [[0,1],[1,0]], |0⟩ = [1,0]ᵀ", and the info card repeats it a third time. After: the header shows the line once, the strip starts at "top row: 0·1 + 1·0 = 0", and the drawing on the right is unchanged.

**8.6 Geometry panel: B1_02 s15 "Same State, Two Bases" (T3)**: keep as is. It is the reference for a well-balanced panel: cards on the left, axes on the right. Only G1 applies, to the `|−⟩ axis` label.

**8.7 Code card: B11_03 s7 (T2, G3)**
```
BEFORE                                   AFTER
│ A Self-Checking Teleportation Test  │  │ A Self-Checking Teleportation Test   │
│┌───────────────────────────────────┐│  │┌───────────────────────────────────┐ │
││ 7 lines of code                   ││  ││ 7 lines of code (same text,        │ │
││                                   ││  ││ larger, revealed line by line R1)  │ │
││ (≈40 % empty)                     ││  │└───────────────────────────────────┘ │
│└───────────────────────────────────┘│  │ caption                              │
│ caption                             │  │                                      │
```
**8.8 Circuit: B6_01 s20 (S7) and B12_03 s7 (T4)**: before: B6_01 has three small gates on one long wire; B12_03 has measurement boxes over the backdrop, with 19 px `Z-measure` labels. After: the circuit is scaled to fill 50–70% of the board width, labels are ≥ 26 px, and nothing sits beside the backdrop (G1, G4).

**8.9 Bars / measurement: B1_04 s14 (good) and B2_01 s22 (S1)**: B1_04 s14 is the reference: clear bars and an equation underneath. B2_01 s22 gains a labelled 0.6 expected-value line.
```
BEFORE: B4_04 s7 "Counts Fluctuate"          AFTER
  0 ████████░░░░░░░░░░░░ 30%                    0 ████████:░░░░░░░░░░░ 30%  tally 27
  1 ███████████████████░ 70%                    1 ███████████████████: 70%  tally 73
  (bars fixed; nothing fluctuates)              ': ' = ideal mark; tally fills per sentence (G6)
```

**8.10 Matrix: B3_02 s19, B6_01 s10, B8_01 s4 (G4, S2)**
```
BEFORE                    AFTER
      [ ω/2    0  ]
      [  0  −ω/2  ]       H = (ω/2)·Z =  [ ω/2    0  ]
     H = (ω/2)·Z =   ←22px               [  0  −ω/2  ]
```
**8.11 Bloch: B4_03 s10, B6_02 s28, B10_03 s20 (G4)**: before: `|+i⟩ (+Y)` and `|−i⟩ (−Y)` sit on the dashed equator in small type. After: labels outside the sphere with short leader lines, at ≥ 26 px.

**8.12 Title / outro: B1_01 s1, s30**: no change. These are the only scenes where the full backdrop is intended, and the shade behind the text is already there (`MasterClass.tsx:203`).

**8.13 Protocol: B11_01 s14 (S8)**: before: steps stacked down the middle-left, with Bob and the arrow on the backdrop. After: Alice ⟶ Bell pair ⟶ CNOT + H ⟶ measure ⟶ classical bits ⟶ Bob, as one left-to-right timeline using the same five labels.

---

## 9. Suggested order of work and checks

1. **Step 0, reproducibility (2.5):** restore the inputs and relative paths in `_render_v23`; copy the v23 scene fixes back into `lectures_workspace/notepad/` (2.4); keep the rendered B4_01 wording; decide B5_03 with the user. Check: B1_01 re-renders with the same duration (569.1 s) and the same QA line.
2. **G1 backdrop veil** (one constant plus a fade). Check: T1–T4 and the G1 frames.
3. **G3 code card and G4 labels** (template changes). Check: all 38 code scenes and the 63 diagram scenes via `STILLS`.
4. **G5 notepad** (pen parking, fit-to-content). Check: the 69 notebook and strip scenes at 50% and 95%.
5. **G6 measurement tally**: only after the user approves simulated counts. Check: the 20 measurement scenes.
6. **G2 duplicate heading**: only after the user picks option A or B.
7. **S1–S10 scene fixes.** S9 is a one-value data fix and can go first.
8. **Re-render all 38, rerun `qa_new.mjs`, and repeat the frame review**, recording it in a new `frame_review.txt` with the date.
9. **Mobile check:** view 3 lessons (B1_01, B11_03, B12_03) in the LMS player on a phone-sized screen (375 px) and on a tablet (768 px).

Each step changes how the videos look, so do steps 2–7 in one render tree, compare `CLIP=` samples before and after, and only then re-render everything. **None of these changes has been made.**

## 10. Open questions and unverified items

- The brief files `Course-redesign.md` and `Lesson-checklist.csv` were not found (see top note).
- The intended version of B5_03 (2.4). B4_01 is settled by the `CLAUDE.md` heading rule.
- Why B6_02 has no `before_v23` copy (2.3).
- Whether the 26 v22 lessons would look different under v23 code (2.4).
- Where Bloch label sizes are set (G4); how far the notepad margin notes reach (G5).
- B5_02 s13: the caption "θ ← θ − 0.1 × 2θ" could not be read reliably at contact-sheet size.
- Whether `shots: 100` in all 20 measurement scenes was chosen per lesson or filled in as a default (G6).
- The 1,076 scenes not viewed in this review are assessed from data only. Their tags come from layout and text counts, not from looking at the frames.
- Audio and lip-sync were not listened to or judged.

## 11. Handing this plan to an implementer (e.g. Antigravity)

1. Work only in `_render_v23/` after Step 0 (2.5). Do not edit `output/Quantum_Beginner_38_Videos_18-12-2026/` or `archive/`; they are the delivered set and the only caption copy.
2. Change look in code (`QuantumBackdrop.tsx`, `MasterClass.tsx`, `masterclass/stages.tsx`, `masterclass/kit.tsx`, `compositions/Notepad.tsx`). Change scene data only for S9 and S10, and only the fields named.
3. Never change narration, cues or voice files: every scene window in this plan depends on them, and so does lip-sync.
4. Decisions that belong to the user, not the implementer: G2 option A/B, G6 simulated counts, S1 running-mean curve, B5_03 version.
5. Before and after each step, render `CLIP=` samples of T1–T4 and the frames named in each G/S item, and compare them side by side.
6. A step is done only when its acceptance checks pass and `qa_new.mjs` is still clean.

---

## Appendix: every lesson, every scene

Tags:

- G1–G6, R1: shared issues (section 5).
- S1–S10: scene-specific issues (section 6).
- T1–T4: stress tests (section 7).
- "—": no issue found from data. If the scene's frame was not viewed, that says nothing about how it looks.

Windows are mm:ss within the video. "On-screen chars" counts every scene string except narration and metadata, and includes the chapter name shown in the header.

### B1_01 — Complex Numbers

- Module B1: The Mathematics of Quantum States. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B1_01_masterclass.mp4` (569.1 s, 1920×1080); voice timing `tools/voice/woman/B1_01_woman.cues.json` (last cue + 2 s = 569.09 s; difference +0.01 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B1_01_scenes.json` (30 scenes), same as `lectures_workspace/notepad`. Layout specs: hand-written `scripts/masterclass/B1_01.ts`. Notepad scenes: 11, 12, 14, 15, 21, 24.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - 2026-12-16 11:05 B4_02 B1_01 B1_02 B1_03: every scene viewed (one frame each near the end): no mistakes found. Speech not listened to, lip-sync not judged.
- Frames viewed in this review: s1, s3, s4, s6, s10, s11, s14, s30.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:15.64 | title → stage:title |  | 93 | 5.9 | — |
| 2 | 0:15.64–0:34.59 | line_to_plane → stage:geometry | Two Kinds of Number | 119 | 6.3 | — |
| 3 | 0:34.59–0:56.04 | equation_build → stage:cards | By the End of This Class | 228 | 10.6 | G1 |
| 4 | 0:56.04–1:12.11 | math_formula → panel:geometry | The Imaginary Unit | 207 | 12.9 | — |
| 5 | 1:12.11–1:34.00 | equation_build → panel:geometry | Powers of i Repeat | 197 | 9.0 | — |
| 6 | 1:34.00–1:56.80 | pause_check → check->stage:cards | Simplifying Higher Powers of i | 149 | 6.5 | G1 |
| 7 | 1:56.80–2:15.40 | complex_plane → stage:geometry | Complex Numbers on a Plane | 130 | 7.0 | — |
| 8 | 2:15.40–2:30.82 | complex_number_motion → stage:geometry | Reading z = a + bi | 109 | 7.1 | — |
| 9 | 2:30.82–2:50.55 | pause_check → check->panel:geometry | Locating Purely Imaginary Numbers | 209 | 10.6 | — |
| 10 | 2:50.55–3:04.85 | equation_build → stage:cards | The Two Basic Rules | 295 | 20.6 | G1 R1 S3 |
| 11 | 3:04.85–3:24.02 | equation_build → notebook: | Worked Example | 212 | 11.1 | G5 S4 |
| 12 | 3:24.02–3:46.49 | pause_check → check->notebook: | Squaring a Complex Number | 189 | 8.4 | G5 |
| 13 | 3:46.49–4:01.43 | conjugate_motion → stage:geometry | A Number and Its Conjugate | 161 | 10.8 | — |
| 14 | 4:01.43–4:25.90 | equation_build → strip:geometry | Size from the Conjugate | 279 | 11.4 | G5 |
| 15 | 4:25.90–4:50.29 | pause_check → check->notebook: | Dividing with the Complex Conjugate | 231 | 9.5 | G5 |
| 16 | 4:50.29–5:05.12 | unit_circle_motion → stage:geometry | Measuring Angles in Radians | 157 | 10.6 | — |
| 17 | 5:05.12–5:20.47 | unit_circle_motion → stage:geometry | Cosine and Sine | 85 | 5.5 | — |
| 18 | 5:20.47–5:46.39 | pause_check → check->panel:geometry | Evaluating Angles on the Unit Circle | 216 | 8.3 | — |
| 19 | 5:46.39–6:02.03 | unit_circle_motion → stage:geometry | Euler’s Formula | 74 | 4.7 | — |
| 20 | 6:02.03–6:17.07 | equation_build → panel:geometry | Polar Form | 227 | 15.1 | R1 |
| 21 | 6:17.07–6:39.30 | pause_check → check->strip:geometry | Determining the Polar Phase Angle | 200 | 9.0 | G5 |
| 22 | 6:39.30–6:53.26 | equation_build → panel:geometry | Multiplying Adds Angles | 236 | 16.9 | R1 |
| 23 | 6:53.26–7:11.85 | unit_circle_motion → stage:geometry | Turning 1 by Quarter Turns | 164 | 8.8 | — |
| 24 | 7:11.85–7:35.21 | pause_check → check->strip:geometry | Geometric Multiplication by Adding Angles | 219 | 9.4 | G5 |
| 25 | 7:35.21–7:50.44 | comparison → stage:cards | What Each Part Will Do in Quantum Computing | 215 | 14.1 | G1 |
| 26 | 7:50.44–8:07.95 | vector_plane → panel:geometry | Cancelling Amplitudes | 193 | 11.0 | — |
| 27 | 8:07.95–8:34.74 | pause_check → check->stage:cards | Amplitudes versus Classical Probabilities | 307 | 11.5 | G1 |
| 28 | 8:34.74–8:55.35 | equation_build → stage:cards | What We Learned | 162 | 7.9 | G1 |
| 29 | 8:55.35–9:13.53 | pause_check → check->stage:cards | Quick Check | 103 | 5.7 | G1 |
| 30 | 9:13.53–9:29.10 | outro → stage:outro |  | 109 | 7.0 | — |

### B1_02 — Vectors, Inner Products & Orthogonality

- Module B1: The Mathematics of Quantum States. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B1_02_masterclass.mp4` (772.27 s, 1920×1080); voice timing `tools/voice/woman/B1_02_woman.cues.json` (last cue + 2 s = 772.25 s; difference +0.02 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B1_02_scenes.json` (34 scenes), same as `lectures_workspace/notepad`. Layout specs: hand-written `scripts/masterclass/B1_02.ts`. Notepad scenes: 2, 21, 24, 25, 27, 33.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - 2026-12-16 11:05 B4_02 B1_01 B1_02 B1_03: every scene viewed (one frame each near the end): no mistakes found. Speech not listened to, lip-sync not judged.
- Frames viewed in this review: s15, s29, s32.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:16.89 | title → stage:title |  | 137 | 8.1 | — |
| 2 | 0:16.89–0:44.32 | equation_build → notebook: | Warm-up: last class’s homework | 224 | 8.2 | G5 |
| 3 | 0:44.32–0:59.48 | comparison → stage:scalarToVector | One Number or a List? | 179 | 11.8 | — |
| 4 | 0:59.48–1:18.41 | equation_build → stage:cards | By the End of This Class | 170 | 9.0 | G1 |
| 5 | 1:18.41–1:40.46 | equation_build → panel:columnOps | Vector Arithmetic | 200 | 9.1 | — |
| 6 | 1:40.46–2:01.04 | vector_plane → panel:geometry | Worked Example | 190 | 9.2 | — |
| 7 | 2:01.04–2:29.08 | pause_question → check->stage:cards | Scaling with the Imaginary Unit | 123 | 4.4 | G1 |
| 8 | 2:29.08–2:49.29 | vector_plane → panel:ketNames | Two Named Columns | 165 | 8.2 | — |
| 9 | 2:49.29–3:11.96 | equation_build → panel:ketCombine | A Qubit State as a Column | 134 | 5.9 | — |
| 10 | 3:11.96–3:39.06 | pause_question → check->stage:cards | Expressing Vectors in Ket Notation | 174 | 6.4 | G1 |
| 11 | 3:39.06–4:08.34 | vector_plane → panel:geometry | Superposition = Linear Combination | 279 | 9.5 | — |
| 12 | 4:08.34–4:27.68 | bar_chart → stage:probability | Not Only 50/50 | 194 | 10.0 | — |
| 13 | 4:27.68–4:55.52 | pause_question → check->stage:cards | The Nature of Quantum Superposition | 252 | 9.1 | G1 |
| 14 | 4:55.52–5:17.62 | equation_build → stage:basis | What Makes a Basis | 241 | 10.9 | — |
| 15 | 5:17.62–5:55.64 | vector_plane → panel:geometry | Same State, Two Bases: \|+⟩ | 281 | 7.4 | T3 |
| 16 | 5:55.64–6:19.86 | pause_question → check->stage:dependent | Testing Linear Independence | 160 | 6.6 | G1 |
| 17 | 6:19.86–6:38.69 | bar_chart → stage:doubling | Entries Needed for n Qubits | 168 | 8.9 | — |
| 18 | 6:38.69–6:58.87 | equation_build → stage:cards | Why the Doubling Matters | 204 | 10.1 | G1 |
| 19 | 6:58.87–7:21.99 | pause_question → check->stage:doubling | Counting Multi-Qubit Basis States | 175 | 7.6 | G1 |
| 20 | 7:21.99–7:47.11 | math_formula → panel:innerProduct | The Inner Product | 207 | 8.2 | — |
| 21 | 7:47.11–8:15.96 | equation_build → strip:innerProduct | Worked Example | 186 | 6.4 | G5 |
| 22 | 8:15.96–8:37.50 | pause_question → check->stage:cards | Conjugate Symmetry of the Inner Product | 168 | 7.8 | G1 |
| 23 | 8:37.50–8:54.75 | equation_build → stage:cards | Length and Normalisation | 172 | 10.0 | G1 |
| 24 | 8:54.75–9:13.99 | vector_plane → strip:geometry | Normalising [1, 1] | 219 | 11.4 | G5 |
| 25 | 9:13.99–9:40.45 | pause_question → check->strip:geometry | Normalising to Unit Length | 130 | 4.9 | G5 |
| 26 | 9:40.45–10:06.02 | vector_plane → panel:geometry | Overlap or No Overlap? | 255 | 10.0 | — |
| 27 | 10:06.02–10:25.87 | vector_plane → strip:geometry | Checking \|+⟩ and \|−⟩ | 191 | 9.6 | G5 |
| 28 | 10:25.87–10:50.55 | pause_question → check->stage:cards | Non-Orthogonal States in Cryptography | 215 | 8.7 | G1 |
| 29 | 10:50.55–11:12.76 | math_formula → stage:mathFormula | Probabilities from Overlaps | 242 | 10.9 | G1 |
| 30 | 11:12.76–11:27.97 | vector_plane → panel:geometry | Reading \|+⟩ in the Basis {\|0⟩, \|1⟩} | 232 | 15.3 | R1 |
| 31 | 11:27.97–11:49.42 | pause_question → check->panel:geometry | Measuring in an Alternative Basis | 182 | 8.5 | — |
| 32 | 11:49.42–12:14.21 | equation_build → stage:cards | What We Learned | 195 | 7.9 | G1 |
| 33 | 12:14.21–12:33.33 | math_formula → notebook: | Quick Check | 115 | 6.0 | G5 |
| 34 | 12:33.33–12:52.27 | outro → stage:outro |  | 97 | 5.1 | — |

### B1_03 — Matrices, Unitary & Hermitian Operators

- Module B1: The Mathematics of Quantum States. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B1_03_masterclass.mp4` (676.93 s, 1920×1080); voice timing `tools/voice/woman/B1_03_woman.cues.json` (last cue + 2 s = 676.92 s; difference +0.01 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B1_03_scenes.json` (30 scenes), same as `lectures_workspace/notepad`. Layout specs: hand-written `scripts/masterclass/B1_03.ts`. Notepad scenes: 5, 17, 18, 19.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - 2026-12-16 11:05 B4_02 B1_01 B1_02 B1_03: every scene viewed (one frame each near the end): no mistakes found. Speech not listened to, lip-sync not judged.
- Frames viewed in this review: s4, s5.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:16.77 | title → stage:title |  | 117 | 7.0 | — |
| 2 | 0:16.77–0:33.39 | comparison → stage:cards | Two Roles for a Matrix | 187 | 11.3 | G1 |
| 3 | 0:33.39–0:53.66 | equation_build → stage:cards | By the End of This Class | 171 | 8.4 | G1 |
| 4 | 0:53.66–1:19.89 | matrix → stage:rows | Matrix Times Vector | 229 | 8.7 | — |
| 5 | 1:19.89–1:45.23 | matrix_plane → strip:rows | Worked Example: X\|0⟩ | 210 | 8.3 | G5 S5 |
| 6 | 1:45.23–2:15.07 | pause_question → check->stage:rows | Matrix Dimensions and Pauli X Action | 247 | 8.3 | G1 |
| 7 | 2:15.07–2:34.48 | matrix_plane → stage:rows | Columns Show What a Matrix Does | 205 | 10.6 | — |
| 8 | 2:34.48–2:54.44 | equation_build → stage:rows | Matrices Act Linearly | 141 | 7.1 | — |
| 9 | 2:54.44–3:17.34 | pause_question → check->stage:rows | Action of the Hadamard Gate | 110 | 4.8 | G1 |
| 10 | 3:17.34–3:38.62 | comparison → stage:rows | Does the Order Matter? XZ versus ZX | 106 | 5.0 | — |
| 11 | 3:38.62–4:04.03 | matrix_plane → stage:rows | Operations in Time Order | 273 | 10.7 | — |
| 12 | 4:04.03–4:30.08 | pause_question → check->stage:rows | Commutation of Diagonal Gates | 198 | 7.6 | G1 |
| 13 | 4:30.08–4:54.15 | matrix → stage:rows | The Conjugate Transpose: S† | 198 | 8.2 | — |
| 14 | 4:54.15–5:12.33 | equation_build → stage:rows | Undoing a Sequence | 172 | 9.5 | — |
| 15 | 5:12.33–5:35.88 | pause_question → check->stage:rows | Reversing a Sequence of Gates | 151 | 6.4 | G1 |
| 16 | 5:35.88–5:57.86 | math_formula → stage:rows | The Unitary Test | 168 | 7.6 | — |
| 17 | 5:57.86–6:17.82 | comparison → strip:rows | Pass or Fail? | 121 | 6.1 | G5 |
| 18 | 6:17.82–6:47.83 | pause_question → check->strip:rows | Verifying Unitary Columns | 172 | 5.7 | G5 |
| 19 | 6:47.83–7:10.07 | matrix_plane → strip:geometry | H Applied to [0.6, 0.8] | 211 | 9.5 | G5 |
| 20 | 7:10.07–7:31.49 | equation_build → stage:cards | Why Unitaries Are Safe | 254 | 11.9 | G1 |
| 21 | 7:31.49–7:58.24 | pause_question → check->stage:cards | Information Preservation in Unitary Evolution | 211 | 7.9 | G1 |
| 22 | 7:58.24–8:24.44 | matrix → stage:rows | A Hermitian Matrix: Z | 204 | 7.8 | — |
| 23 | 8:24.44–8:42.94 | equation_build → stage:cards | What Hermitian Matrices Guarantee | 184 | 9.9 | G1 |
| 24 | 8:42.94–9:05.94 | pause_question → check->stage:rows | Testing for Hermitian Symmetry | 139 | 6.0 | G1 |
| 25 | 9:05.94–9:24.36 | matrix → stage:rows | The Pauli Matrix Y | 130 | 7.1 | — |
| 26 | 9:24.36–9:40.94 | comparison → stage:cards | Two Jobs for the Pauli Matrices | 197 | 11.9 | G1 |
| 27 | 9:40.94–10:10.90 | pause_question → check->stage:rows | The Pauli Basis for One-Qubit Observables | 218 | 7.3 | G1 |
| 28 | 10:10.90–10:39.00 | equation_build → stage:cards | What We Learned | 175 | 6.2 | G1 |
| 29 | 10:39.00–10:58.31 | math_formula → stage:mathFormula | Quick Check | 118 | 6.1 | G1 |
| 30 | 10:58.31–11:16.93 | outro → stage:outro |  | 125 | 6.7 | — |

### B1_04 — Eigenvalues, Eigenvectors & Tensor Products

- Module B1: The Mathematics of Quantum States. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B1_04_masterclass.mp4` (622.57 s, 1920×1080); voice timing `tools/voice/woman/B1_04_woman.cues.json` (last cue + 2 s = 622.57 s; difference -0.00 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B1_04_scenes.json` (27 scenes), same as `lectures_workspace/notepad`. Layout specs: hand-written `scripts/masterclass/B1_04.ts`. Notepad scenes: 6, 8, 9, 10, 16, 20, 21, 26.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B1_04 B2_01 B2_02 viewed (all sheets): no content/maths mistakes; B2_02 cosmetic: p-hat accent sits right of the p (scenes 17,22,23,31)
- Frames viewed in this review: s14.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:18.76 | title → stage:title |  | 118 | 6.3 | — |
| 2 | 0:18.76–0:37.76 | comparison → stage:cards | Two Tools for Today | 204 | 10.7 | G1 |
| 3 | 0:37.76–0:57.29 | equation_build → stage:cards | By the End of This Class | 168 | 8.6 | G1 |
| 4 | 0:57.29–1:14.97 | matrix_plane → panel:geometry | The Eigenvalue Equation | 308 | 17.4 | R1 |
| 5 | 1:14.97–1:39.11 | equation_build → stage:rows | Eigenvectors of Z | 187 | 7.7 | — |
| 6 | 1:39.11–2:07.24 | pause_question → check->strip:geometry | Eigenstate Verification for Pauli Z | 160 | 5.7 | G5 |
| 7 | 2:07.24–2:27.25 | math_formula → stage:rows | The Characteristic Equation | 201 | 10.0 | — |
| 8 | 2:27.25–2:48.00 | equation_build → strip:rows | Worked Example: X | 143 | 6.9 | G5 |
| 9 | 2:48.00–3:16.72 | pause_question → check->strip:rows | Solving the Characteristic Equation | 155 | 5.4 | G5 |
| 10 | 3:16.72–3:39.08 | equation_build → strip:rows | Eigenvector of X for λ = +1 | 184 | 8.2 | G5 |
| 11 | 3:39.08–3:53.42 | matrix_plane → panel:geometry | The Two Eigenvectors of X | 210 | 14.6 | — |
| 12 | 3:53.42–4:19.20 | pause_question → check->panel:geometry | The Physical Need for Normalisation | 187 | 7.3 | — |
| 13 | 4:19.20–4:43.05 | equation_build → stage:cards | What Measuring an Observable Gives | 281 | 11.8 | G1 |
| 14 | 4:43.05–5:03.04 | measurement → stage:bars | Measuring X on \|0⟩ | 119 | 6.0 | — |
| 15 | 5:03.04–5:28.20 | pause_question → check->stage:bars | Measuring Pauli X on Ket Plus | 151 | 6.0 | G1 |
| 16 | 5:28.20–5:58.72 | equation_build → strip:rows | The Tensor Product of Two Vectors | 256 | 8.4 | G5 |
| 17 | 5:58.72–6:20.48 | bar_chart → stage:bars | Worked Example: \|+⟩ ⊗ \|0⟩ | 151 | 6.9 | — |
| 18 | 6:20.48–6:51.62 | pause_question → check->stage:rows | Indexing Multi-Qubit Tensor Products | 242 | 7.8 | G1 |
| 19 | 6:51.62–7:10.23 | comparison → stage:cards | Product or Not? | 153 | 8.2 | G1 |
| 20 | 7:10.23–7:33.80 | equation_build → strip:rows | Can [0.707, 0, 0, 0.707] Be Split? | 204 | 8.7 | G5 |
| 21 | 7:33.80–7:59.80 | pause_question → check->strip:rows | Factoring a Tensor Product State | 179 | 6.9 | G5 |
| 22 | 7:59.80–8:23.50 | math_formula → stage:rows | Matrices on Joined Systems | 218 | 9.2 | — |
| 23 | 8:23.50–8:43.99 | equation_build → stage:cards | Why Big Systems Get Expensive | 248 | 12.1 | G1 |
| 24 | 8:43.99–9:10.21 | pause_question → check->stage:rows | Exponential Scaling of Joint State Spaces | 200 | 7.6 | G1 |
| 25 | 9:10.21–9:37.97 | equation_build → stage:cards | What We Learned | 164 | 5.9 | G1 |
| 26 | 9:37.97–10:03.33 | math_formula → notebook: | Quick Check | 134 | 5.3 | G5 |
| 27 | 10:03.33–10:22.57 | outro → stage:outro |  | 101 | 5.2 | — |

### B2_01 — Probability, Expectation & Variance

- Module B2: Probability & Statistics for Quantum Computing. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B2_01_masterclass.mp4` (798.3 s, 1920×1080); voice timing `tools/voice/woman/B2_01_woman.cues.json` (last cue + 2 s = 798.3 s; difference -0.00 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B2_01_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: hand-written `scripts/masterclass/B2_01.ts`. Notepad scenes: 17, 18, 24, 25, 26, 32.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B1_04 B2_01 B2_02 viewed (all sheets): no content/maths mistakes; B2_02 cosmetic: p-hat accent sits right of the p (scenes 17,22,23,31)
- Frames viewed in this review: s22.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:14.53 | title → stage:title |  | 114 | 7.8 | — |
| 2 | 0:14.53–0:39.97 | comparison → stage:cards | Warm-Up: The Mystery from Module B1 | 265 | 10.4 | G1 |
| 3 | 0:39.97–1:01.15 | equation_build → stage:cards | By the End of This Class | 226 | 10.7 | G1 |
| 4 | 1:01.15–1:25.65 | equation_build → stage:cards | The Map of All Possibilities | 256 | 10.4 | G1 |
| 5 | 1:25.65–1:50.44 | comparison → stage:cards | Two Familiar Sample Spaces | 239 | 9.6 | G1 |
| 6 | 1:50.44–2:18.26 | pause_question → check->stage:cards | Calculating Event Probabilities | 162 | 5.8 | G1 |
| 7 | 2:18.26–2:43.77 | bar_chart → stage:bars | A Linked Pair of Qubits | 105 | 4.1 | — |
| 8 | 2:43.77–3:11.58 | equation_build → stage:cards | Two Rules for Events | 248 | 8.9 | G1 |
| 9 | 3:11.58–3:44.76 | pause_question → check->stage:cards | Complementary Outcomes in Superposition | 169 | 5.1 | G1 |
| 10 | 3:44.76–4:04.52 | math_formula → stage:mathFormula | All Probabilities Add to 1 | 222 | 11.2 | G1 |
| 11 | 4:04.52–4:23.28 | equation_build → stage:cards | Worked Example | 201 | 10.7 | G1 |
| 12 | 4:23.28–5:00.90 | pause_question → check->stage:cards | Detecting Normalisation Violations | 197 | 5.2 | G1 |
| 13 | 5:00.90–5:23.17 | comparison → stage:cards | Testing Independence: P(A and B) = P(A)·P(B) | 259 | 11.6 | G1 |
| 14 | 5:23.17–5:40.46 | equation_build → stage:cards | What Independence Means | 217 | 12.6 | G1 |
| 15 | 5:40.46–6:09.15 | pause_question → check->stage:cards | Distinguishing Classical Correlation from Quantum Links | 252 | 8.8 | G1 |
| 16 | 6:09.15–6:30.67 | math_formula → stage:mathFormula | Conditional Probability: Updating Odds | 276 | 12.8 | G1 |
| 17 | 6:30.67–6:50.34 | equation_build → notebook: | The Linked Pair | 199 | 10.1 | G5 |
| 18 | 6:50.34–7:23.85 | pause_question → check->notebook: | Conditional Independence in Product States | 216 | 6.4 | G5 |
| 19 | 7:23.85–7:46.84 | comparison → stage:cards | Assigning Numbers: The Random Variable | 228 | 9.9 | G1 |
| 20 | 7:46.84–8:07.35 | equation_build → stage:cards | Multi-Qubit Strings: Parity Measurement | 230 | 11.2 | G1 |
| 21 | 8:07.35–8:33.42 | pause_question → check->stage:cards | Parity of the Bitstring 11 | 148 | 5.7 | G1 |
| 22 | 8:33.42–8:51.56 | measurement → stage:measurement | Repeated Runs: The Running Average | 160 | 8.8 | G6 S1 |
| 23 | 8:51.56–9:14.04 | math_formula → stage:mathFormula | The Expectation Value: Center of Mass | 216 | 9.6 | G1 |
| 24 | 9:14.04–9:40.93 | pause_question → check->notebook: | Calculating Expectation Values | 226 | 8.4 | G5 |
| 25 | 9:40.93–10:04.61 | math_formula → notebook: | Quantifying Uncertainty: The Variance | 245 | 10.3 | G5 |
| 26 | 10:04.61–10:26.90 | equation_build → notebook: | Worked Example: Spread and Deviation | 200 | 9.0 | G5 |
| 27 | 10:26.90–10:54.99 | pause_question → check->stage:cards | Statistical Scaling with Sample Size | 168 | 6.0 | G1 |
| 28 | 10:54.99–11:13.31 | equation_build → stage:cards | The Power of Linearity: Averages of Sums | 281 | 15.3 | G1 R1 |
| 29 | 11:13.31–11:36.20 | comparison → stage:cards | Worked Example: 0.5·Z + 0.2·X | 203 | 8.9 | G1 |
| 30 | 11:36.20–12:01.41 | pause_question → check->stage:cards | Incompatibility of Non-Commuting Observables | 259 | 10.3 | G1 |
| 31 | 12:01.41–12:37.45 | equation_build → stage:cards | Synthesis: The Probability Toolkit | 314 | 8.7 | G1 |
| 32 | 12:37.45–13:02.31 | math_formula → notebook: | Quick Check: Expectation and Variance | 202 | 8.1 | G5 |
| 33 | 13:02.31–13:18.30 | outro → stage:outro |  | 128 | 8.0 | — |

### B2_02 — Bayes' Theorem, Sampling & Shots

- Module B2: Probability & Statistics for Quantum Computing. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B2_02_masterclass.mp4` (730.87 s, 1920×1080); voice timing `tools/voice/woman/B2_02_woman.cues.json` (last cue + 2 s = 730.86 s; difference +0.01 s).
- Rendered from `_render_v23`; scene source `_render_v23/lectures_workspace/notepad/B2_02_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 9, 11, 12, 15, 23, 29.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B1_04 B2_01 B2_02 viewed (all sheets): no content/maths mistakes; B2_02 cosmetic: p-hat accent sits right of the p (scenes 17,22,23,31)
  - v23: p-hat placed over the letter (B2_02), raised powers in the small caption (B4_03 B6_03), equal bars 1/3 (B8_02 s29); test pictures viewed ok. User 2026-12-16: resolve any issues inside the videos.
  - REDO viewed 18:41: B8_02 s25 s29, B2_02 s17 s22 s23 s31: corrections present and right. QA OK for both.
- Frames viewed in this review: s9.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:18.67 | title → stage:title |  | 112 | 6.0 | — |
| 2 | 0:18.67–0:35.41 | comparison → stage:cards | Two Questions for Today | 206 | 12.3 | G1 |
| 3 | 0:35.41–0:53.50 | equation_build → stage:cards | By the End of This Class | 165 | 9.1 | G1 |
| 4 | 0:53.50–1:14.95 | math_formula → stage:mathFormula | Bayes' Theorem | 216 | 10.1 | G1 |
| 5 | 1:14.95–1:39.11 | equation_build → stage:cards | In Quantum Terms | 230 | 9.5 | G1 |
| 6 | 1:39.11–2:01.57 | pause_question → check->stage:cards | Weight of Prior versus New Evidence | 212 | 9.4 | G1 |
| 7 | 2:01.57–2:20.38 | equation_build → stage:cards | The Evidence P(B) | 205 | 10.9 | G1 |
| 8 | 2:20.38–2:46.60 | comparison → stage:cards | Worked Example: Prior 0.5, Device 95% Accurate | 234 | 8.9 | G1 |
| 9 | 2:46.60–3:13.51 | pause_question → check->notebook: | Calculating the Posterior Probability | 167 | 6.2 | G5 S6 |
| 10 | 3:13.51–3:32.49 | bar_chart → stage:bars | Same Reading, Rarer State | 147 | 7.7 | — |
| 11 | 3:32.49–3:58.31 | equation_build → notebook: | Where 0.68 Comes From | 185 | 7.2 | G5 |
| 12 | 3:58.31–4:29.71 | pause_question → check->notebook: | Avoiding the Base-Rate Fallacy | 173 | 5.5 | G5 |
| 13 | 4:29.71–4:46.72 | equation_build → stage:cards | Updating Step by Step | 213 | 12.5 | G1 |
| 14 | 4:46.72–5:07.28 | comparison → stage:cards | Where Bayesian Updating Is Used | 193 | 9.4 | G1 |
| 15 | 5:07.28–5:37.02 | pause_question → check->notebook: | Sequential Bayesian Belief Updating | 181 | 6.1 | G5 |
| 16 | 5:37.02–5:52.81 | measurement → stage:measurement | Shots Fill In the Picture | 158 | 10.0 | G6 |
| 17 | 5:52.81–6:15.10 | equation_build → stage:cards | Estimates from Counts | 151 | 6.8 | G1 |
| 18 | 6:15.10–6:41.24 | pause_question → check->stage:cards | Evaluating Small-Sample Shot Noise | 175 | 6.7 | G1 |
| 19 | 6:41.24–6:57.79 | comparison → stage:cards | Two Kinds of Error | 181 | 10.9 | G1 |
| 20 | 6:57.79–7:15.31 | equation_build → stage:cards | Precise but Wrong | 176 | 10.0 | G1 |
| 21 | 7:15.31–7:41.36 | pause_question → check->stage:cards | Correcting Systematic Readout Bias | 206 | 7.9 | G1 |
| 22 | 7:41.36–8:02.37 | math_formula → stage:mathFormula | The Standard Error | 177 | 8.4 | G1 |
| 23 | 8:02.37–8:28.31 | equation_build → notebook: | Worked Example | 150 | 5.8 | G5 |
| 24 | 8:28.31–8:57.57 | pause_question → check->stage:cards | Interpreting Statistical Confidence Intervals | 171 | 5.8 | G1 |
| 25 | 8:57.57–9:13.48 | comparison → stage:cards | Shots versus Error (p = 0.5) | 102 | 6.4 | G1 |
| 26 | 9:13.48–9:30.32 | equation_build → stage:cards | The 1/√N Law | 173 | 10.3 | G1 |
| 27 | 9:30.32–9:53.89 | pause_question → check->stage:cards | Shot Budgeting for Error Reduction | 151 | 6.4 | G1 |
| 28 | 9:53.89–10:14.19 | equation_build → stage:cards | Planning Shots in Advance | 201 | 9.9 | G1 |
| 29 | 10:14.19–10:41.23 | math_formula → notebook: | Worked Example | 181 | 6.7 | G5 |
| 30 | 10:41.23–11:05.63 | pause_question → check->stage:cards | Optimizing Hardware Shot Allocation | 172 | 7.0 | G1 |
| 31 | 11:05.63–11:32.60 | equation_build → stage:cards | What We Learned | 152 | 5.6 | G1 |
| 32 | 11:32.60–11:51.86 | math_formula → stage:mathFormula | Quick Check | 95 | 4.9 | G1 |
| 33 | 11:51.86–12:10.87 | outro → stage:outro |  | 123 | 6.5 | — |

### B3_01 — From Classical Physics to Wave–Particle Duality

- Module B3: Quantum Physics for Computing. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B3_01_masterclass.mp4` (653.43 s, 1920×1080); voice timing `tools/voice/woman/B3_01_woman.cues.json` (last cue + 2 s = 653.42 s; difference +0.01 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B3_01_scenes.json` (30 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: none.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B3_01 B3_03 viewed (all sheets): no mistakes. B3_02 sheets 1-3: ok except scenes 19,21 energies +-w/2 and gap w shown without hbar (hbar=1 units not stated, while scene 16 shows hbar)
- Frames viewed in this review: s2, s4, s9, s23, s25, s26.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:17.37 | title → stage:title |  | 133 | 7.7 | — |
| 2 | 0:17.37–0:37.98 | comparison → stage:cards | Expected versus Observed | 243 | 11.8 | G1 |
| 3 | 0:37.98–0:58.99 | equation_build → stage:cards | By the End of This Class | 184 | 8.8 | G1 |
| 4 | 0:58.99–1:27.91 | math_formula → stage:mathFormula | Planck's Quantum | 227 | 7.8 | G1 |
| 5 | 1:27.91–1:44.10 | equation_build → stage:cards | What Quantisation Means | 195 | 12.0 | G1 |
| 6 | 1:44.10–2:10.41 | pause_question → check->stage:cards | Energy Scaling in Planck's Relation | 165 | 6.3 | G1 |
| 7 | 2:10.41–2:29.36 | comparison → stage:cards | The Photoelectric Effect | 230 | 12.1 | G1 |
| 8 | 2:29.36–2:51.20 | equation_build → stage:cards | Einstein's Explanation | 211 | 9.7 | G1 |
| 9 | 2:51.20–3:16.86 | pause_question → check->stage:cards | Threshold Frequency in Photoelectric Emission | 251 | 9.8 | G1 |
| 10 | 3:16.86–3:41.48 | equation_build → stage:cards | Atoms Have Allowed Energies | 241 | 9.8 | G1 |
| 11 | 3:41.48–4:01.08 | comparison → stage:cards | From Atoms to Qubits | 149 | 7.6 | G1 |
| 12 | 4:01.08–4:26.84 | pause_question → check->stage:cards | Resonant Driving of Quantum Transitions | 207 | 8.0 | G1 |
| 13 | 4:26.84–4:48.82 | comparison → stage:cards | Double Slit, One Particle at a Time | 191 | 8.7 | G1 |
| 14 | 4:48.82–5:06.06 | equation_build → stage:cards | What the Stripes Mean | 188 | 10.9 | G1 |
| 15 | 5:06.06–5:30.26 | pause_question → check->stage:cards | Which-Way Measurement and Decoherence | 196 | 8.1 | G1 |
| 16 | 5:30.26–5:54.69 | comparison → stage:cards | Superposition versus a Coin under a Cup | 209 | 8.6 | G1 |
| 17 | 5:54.69–6:15.13 | equation_build → stage:cards | Telling Them Apart | 191 | 9.3 | G1 |
| 18 | 6:15.13–6:43.32 | pause_question → check->stage:cards | Superposition versus Classical Ignorance | 224 | 7.9 | G1 |
| 19 | 6:43.32–6:58.52 | math_formula → stage:mathFormula | Add Amplitudes, Then Square | 204 | 13.4 | G1 |
| 20 | 6:58.52–7:17.28 | comparison → stage:cards | Two Paths, Each Amplitude ½ in Size | 164 | 8.7 | G1 |
| 21 | 7:17.28–7:44.53 | pause_question → check->stage:cards | Quantum Amplitudes versus Classical Probabilities | 209 | 7.7 | G1 |
| 22 | 7:44.53–8:12.72 | equation_build → stage:cards | A Miniature Double Slit with Matrices | 189 | 6.7 | G1 |
| 23 | 8:12.72–8:32.28 | bar_chart → stage:bars | Result of H, Z, H on \|0⟩ | 144 | 7.4 | — |
| 24 | 8:32.28–8:59.16 | pause_question → check->stage:cards | The Hadamard Gate as an Interferometer | 240 | 8.9 | G1 |
| 25 | 8:59.16–9:14.85 | measurement → stage:measurement | Measuring (\|0⟩ + \|1⟩)/√2 | 152 | 9.7 | G6 |
| 26 | 9:14.85–9:31.14 | equation_build → stage:cards | What This Means for Computing | 224 | 13.8 | G1 |
| 27 | 9:31.14–9:54.91 | pause_question → check->stage:cards | Amplifying Success Through Repetition | 201 | 8.5 | G1 |
| 28 | 9:54.91–10:18.59 | equation_build → stage:cards | What We Learned | 162 | 6.8 | G1 |
| 29 | 10:18.59–10:36.99 | math_formula → stage:mathFormula | Quick Check | 102 | 5.5 | G1 |
| 30 | 10:36.99–10:53.43 | outro → stage:outro |  | 127 | 7.7 | — |

### B3_02 — The Postulates & the Schrödinger Equation

- Module B3: Quantum Physics for Computing. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B3_02_masterclass.mp4` (728.37 s, 1920×1080); voice timing `tools/voice/woman/B3_02_woman.cues.json` (last cue + 2 s = 728.37 s; difference -0.00 s).
- Rendered from `_render_v23`; scene source `_render_v23/lectures_workspace/notepad/B3_02_scenes.json` (33 scenes), **differs from `lectures_workspace/notepad`** (see section 2.4). Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: none.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B3_01 B3_03 viewed (all sheets): no mistakes. B3_02 sheets 1-3: ok except scenes 19,21 energies +-w/2 and gap w shown without hbar (hbar=1 units not stated, while scene 16 shows hbar)
  - User approved wording fixes 2026-12-16: B4_04 s17 now "No operation can bring back an unknown original state" (screen + re-voiced sentence in its own slot, all other audio unchanged; lip track is the OLD one, because Windows app control blocks the lip-sync Python, so lips are not exact for the last words of that sentence). B3_02 s19/s21: added "hbar = 1" on screen, narration unchanged. Both render from _render_v23 after the batch.
  - REDO viewed 18:20: B4_03 s10 s11 s22 s29, B6_01 s8 s17, B4_04 s17, B3_02 s19 s21: corrections present and right. QA OK for all four.
- Frames viewed in this review: s19.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:15.06 | title → stage:title |  | 125 | 8.3 | — |
| 2 | 0:15.06–0:36.75 | comparison → stage:cards | Every Step Uses a Postulate | 214 | 9.9 | G1 |
| 3 | 0:36.75–0:55.20 | equation_build → stage:cards | By the End of This Class | 152 | 8.2 | G1 |
| 4 | 0:55.20–1:17.92 | math_formula → stage:mathFormula | Postulate 1: The State | 222 | 9.8 | G1 |
| 5 | 1:17.92–1:34.38 | equation_build → stage:cards | One State, Many Vectors | 195 | 11.8 | G1 |
| 6 | 1:34.38–2:01.87 | pause_question → check->stage:cards | Verifying State Normalisation with Complex Amplitudes | 151 | 5.5 | G1 |
| 7 | 2:01.87–2:26.32 | equation_build → stage:cards | Postulate 2: Evolution | 212 | 8.7 | G1 |
| 8 | 2:26.32–2:44.36 | comparison → stage:cards | Clearing a Variable | 207 | 11.5 | G1 |
| 9 | 2:44.36–3:10.98 | pause_question → check->stage:cards | Reversibility of Unitary Transformations | 225 | 8.5 | G1 |
| 10 | 3:10.98–3:31.20 | measurement → stage:measurement | Postulate 3: Measuring 0.6\|0⟩ + 0.8\|1⟩ | 145 | 7.2 | G6 |
| 11 | 3:31.20–3:53.59 | equation_build → stage:cards | What Measurement Does | 246 | 11.0 | G1 |
| 12 | 3:53.59–4:20.77 | pause_question → check->stage:cards | Post-Measurement State Collapse | 193 | 7.1 | G1 |
| 13 | 4:20.77–4:46.73 | comparison → stage:cards | Postulate 4: Joining Systems | 171 | 6.6 | G1 |
| 14 | 4:46.73–5:07.36 | equation_build → stage:cards | Why This Rule Matters | 222 | 10.8 | G1 |
| 15 | 5:07.36–5:31.85 | pause_question → check->stage:cards | Dimension of Composite Hilbert Spaces | 167 | 6.8 | G1 |
| 16 | 5:31.85–5:53.83 | math_formula → stage:mathFormula | The Schrödinger Equation | 203 | 9.2 | G1 |
| 17 | 5:53.83–6:13.26 | equation_build → stage:cards | Reading the Equation | 214 | 11.0 | G1 |
| 18 | 6:13.26–6:34.34 | pause_question → check->stage:cards | Deterministic Evolution in Closed Systems | 184 | 8.7 | G1 |
| 19 | 6:34.34–6:56.84 | matrix → stage:matrixDisplay | A Single Qubit's Hamiltonian | 186 | 8.3 | G4 S2 |
| 20 | 6:56.84–7:19.26 | equation_build → stage:cards | What a Device Hamiltonian Contains | 219 | 9.8 | G1 |
| 21 | 7:19.26–7:44.58 | pause_question → check->stage:cards | Eigenvalues as Measurable Energy Levels | 181 | 7.1 | G1 |
| 22 | 7:44.58–8:06.39 | comparison → stage:cards | Ideal versus Real Evolution | 187 | 8.6 | G1 |
| 23 | 8:06.39–8:25.42 | equation_build → stage:cards | Why Gates Are Unitary | 178 | 9.4 | G1 |
| 24 | 8:25.42–8:51.06 | pause_question → check->stage:cards | The Core Challenge of Quantum Engineering | 231 | 9.0 | G1 |
| 25 | 8:51.06–9:15.80 | equation_build → stage:cards | Making a Physical X Gate | 225 | 9.1 | G1 |
| 26 | 9:15.80–9:33.04 | comparison → stage:cards | Calibrated versus Miscalibrated | 186 | 10.8 | G1 |
| 27 | 9:33.04–9:59.02 | pause_question → check->stage:cards | Pulse Timing and Over-Rotation Errors | 185 | 7.1 | G1 |
| 28 | 9:59.02–10:20.37 | comparison → stage:cards | Energy Eigenstates versus Superpositions | 235 | 11.0 | G1 |
| 29 | 10:20.37–10:35.86 | equation_build → stage:cards | Why Qubits Use Stationary States | 176 | 11.4 | G1 |
| 30 | 10:35.86–11:02.71 | pause_question → check->stage:cards | Stationary States Under Free Evolution | 186 | 6.9 | G1 |
| 31 | 11:02.71–11:29.41 | equation_build → stage:cards | What We Learned | 165 | 6.2 | G1 |
| 32 | 11:29.41–11:49.47 | math_formula → stage:mathFormula | Quick Check | 129 | 6.4 | G1 |
| 33 | 11:49.47–12:08.37 | outro → stage:outro |  | 167 | 8.8 | — |

### B3_03 — Measurement, Uncertainty & Two-Level Systems

- Module B3: Quantum Physics for Computing. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B3_03_masterclass.mp4` (666.63 s, 1920×1080); voice timing `tools/voice/woman/B3_03_woman.cues.json` (last cue + 2 s = 666.65 s; difference -0.01 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B3_03_scenes.json` (30 scenes), same as `lectures_workspace/notepad`. Layout specs: hand-written `scripts/masterclass/B3_03.ts`. Notepad scenes: 8, 12.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B3_01 B3_03 viewed (all sheets): no mistakes. B3_02 sheets 1-3: ok except scenes 19,21 energies +-w/2 and gap w shown without hbar (hbar=1 units not stated, while scene 16 shows hbar)
- Frames viewed in this review: s4, s8, s12, s17, s25, s27.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:15.71 | title → stage:title |  | 143 | 9.1 | — |
| 2 | 0:15.71–0:33.58 | comparison → stage:cards | Two Kinds of Measurement | 210 | 11.8 | G1 |
| 3 | 0:33.58–0:53.30 | equation_build → stage:cards | By the End of This Class | 181 | 9.2 | G1 |
| 4 | 0:53.30–1:11.20 | measurement → stage:measurement | Measuring \|+⟩ in the Basis {\|0⟩, \|1⟩} | 161 | 9.0 | G6 |
| 5 | 1:11.20–1:34.09 | equation_build → stage:cards | Collapse Is Usually Saved for the End | 240 | 10.5 | G1 |
| 6 | 1:34.09–1:59.47 | pause_question → check->stage:cards | Consecutive Measurements in the Same Basis | 170 | 6.7 | G1 |
| 7 | 1:59.47–2:16.74 | comparison → stage:cards | Compatible versus Incompatible | 193 | 11.2 | G1 |
| 8 | 2:16.74–2:38.24 | equation_build → notebook: | X and Z Are Incompatible | 204 | 9.5 | G5 |
| 9 | 2:38.24–3:03.01 | pause_question → check->stage:cards | The Uncertainty Principle and Incompatible Observables | 221 | 8.9 | G1 |
| 10 | 3:03.01–3:27.77 | math_formula → stage:mathFormula | The Uncertainty Relation for a Qubit | 236 | 9.5 | G1 |
| 11 | 3:27.77–3:48.33 | equation_build → stage:cards | A Measurement Sequence on \|0⟩ | 197 | 9.6 | G1 |
| 12 | 3:48.33–4:14.33 | pause_question → check->notebook: | State Vector Length and Observable Bounds | 154 | 5.9 | G5 |
| 13 | 4:14.33–4:41.66 | equation_build → stage:cards | Catching an Eavesdropper | 263 | 9.6 | G1 |
| 14 | 4:41.66–5:10.67 | comparison → stage:cards | With and Without an Eavesdropper | 223 | 7.7 | G1 |
| 15 | 5:10.67–5:35.62 | pause_question → check->stage:cards | Error Detection Rates in Quantum Key Distribution | 213 | 8.5 | G1 |
| 16 | 5:35.62–5:57.11 | comparison → stage:cards | Two Natural Two-Level Systems | 127 | 5.9 | G1 |
| 17 | 5:57.11–6:15.80 | equation_build → stage:cards | Superpositions in Real Objects | 221 | 11.8 | G1 |
| 18 | 6:15.80–6:38.85 | pause_question → check->stage:cards | The DiVincenzo Criteria for Physical Qubits | 169 | 7.3 | G1 |
| 19 | 6:38.85–6:54.58 | comparison → stage:cards | Spin Along Two Axes | 96 | 6.1 | G1 |
| 20 | 6:54.58–7:15.29 | equation_build → stage:cards | The Stern–Gerlach Experiment (1922) | 207 | 10.0 | G1 |
| 21 | 7:15.29–7:43.26 | pause_question → check->stage:sgChain | Sequential Stern-Gerlach State Preparation | 187 | 6.7 | G1 |
| 22 | 7:43.26–7:58.65 | comparison → stage:cards | Two Polarisation Bases | 125 | 8.1 | G1 |
| 23 | 7:58.65–8:19.65 | equation_build → stage:cards | Strengths and Weaknesses of Photons | 230 | 11.0 | G1 |
| 24 | 8:19.65–8:42.22 | pause_question → check->stage:cards | Qubit Selection for Quantum Networking | 167 | 7.4 | G1 |
| 25 | 8:42.22–9:06.96 | equation_build → stage:cards | Engineered Two-Level Systems | 274 | 11.1 | G1 |
| 26 | 9:06.96–9:30.52 | comparison → stage:cards | Design Goals versus a Hidden Risk | 217 | 9.2 | G1 |
| 27 | 9:30.52–9:58.68 | pause_question → check->stage:levels | Leakage Errors Beyond the Computational Subspace | 237 | 8.4 | G1 |
| 28 | 9:58.68–10:26.49 | equation_build → stage:cards | What We Learned | 163 | 5.9 | G1 |
| 29 | 10:26.49–10:47.48 | math_formula → stage:mathFormula | Quick Check | 102 | 4.9 | G1 |
| 30 | 10:47.48–11:06.63 | outro → stage:outro |  | 136 | 7.1 | — |

### B4_01 — Classical Bits vs Qubits

- Module B4: Qubits & Superposition. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B4_01_masterclass.mp4` (516.4 s, 1920×1080); voice timing `tools/voice/woman/B4_01_woman.cues.json` (last cue + 2 s = 516.39 s; difference +0.01 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B4_01_scenes.json` (24 scenes), **differs from `lectures_workspace/notepad`** (see section 2.4). Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 9.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B4_01 viewed: no mistakes.
- Frames viewed in this review: s2, s3, s4, s5, s9, s14.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:14.97 | title → stage:title |  | 108 | 7.2 | — |
| 2 | 0:14.97–0:38.50 | comparison → stage:cards | What You Already Know, and What Comes Next | 251 | 10.7 | G1 |
| 3 | 0:38.50–0:58.46 | equation_build → stage:cards | By the End of This Class | 187 | 9.4 | G1 |
| 4 | 0:58.46–1:21.54 | comparison → stage:cards | Two Kinds of Bit | 211 | 9.1 | G1 |
| 5 | 1:21.54–1:46.28 | measurement → stage:measurement | Reading 0.6\|0⟩ + 0.8\|1⟩ Many Times | 165 | 6.7 | G6 |
| 6 | 1:46.28–2:11.25 | pause_question → check->stage:cards | Pause and Classify | 170 | 6.8 | G1 |
| 7 | 2:11.25–2:28.21 | math_formula → stage:mathFormula | The Normalisation Rule | 184 | 10.8 | G1 |
| 8 | 2:28.21–2:54.36 | comparison → stage:cards | Valid or Not? | 156 | 6.0 | G1 |
| 9 | 2:54.36–3:22.64 | pause_question → check->notebook: | Pause and Fix | 144 | 5.1 | G5 |
| 10 | 3:22.64–3:41.16 | equation_build → stage:cards | A Continuum of States | 202 | 10.9 | G1 |
| 11 | 3:41.16–4:01.29 | comparison → stage:cards | Description versus Output | 170 | 8.4 | G1 |
| 12 | 4:01.29–4:26.19 | pause_question → check->stage:cards | Pause and Think | 217 | 8.7 | G1 |
| 13 | 4:26.19–4:46.03 | comparison → stage:cards | Three Bits versus Three Qubits | 184 | 9.3 | G1 |
| 14 | 4:46.03–5:05.27 | equation_build → stage:doubling | Why the Doubling Matters | 220 | 11.4 | — |
| 15 | 5:05.27–5:28.89 | pause_question → check->stage:cards | Pause and Compute | 157 | 6.6 | G1 |
| 16 | 5:28.89–5:48.30 | equation_build → stage:cards | Reading Changes the Qubit | 176 | 9.1 | G1 |
| 17 | 5:48.30–6:08.69 | comparison → stage:cards | Inspecting a Quantum State | 185 | 9.1 | G1 |
| 18 | 6:08.69–6:31.28 | pause_question → check->stage:cards | Pause and Think | 190 | 8.4 | G1 |
| 19 | 6:31.28–6:46.97 | comparison → stage:cards | Where Quantum Power Comes From | 158 | 10.1 | G1 |
| 20 | 6:46.97–7:09.74 | equation_build → stage:cards | The Pattern of Every Algorithm | 223 | 9.8 | G1 |
| 21 | 7:09.74–7:35.82 | pause_question → check->stage:cards | Pause and Evaluate | 211 | 8.1 | G1 |
| 22 | 7:35.82–7:59.93 | equation_build → stage:cards | What We Learned | 152 | 6.3 | G1 |
| 23 | 7:59.93–8:17.47 | math_formula → stage:mathFormula | Quick Check | 79 | 4.5 | G1 |
| 24 | 8:17.47–8:36.40 | outro → stage:outro |  | 132 | 7.0 | — |

### B4_02 — Dirac Notation, Superposition & Measurement Bases

- Module B4: Qubits & Superposition. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B4_02_masterclass.mp4` (679.4 s, 1920×1080); voice timing `tools/voice/woman/B4_02_woman.cues.json` (last cue + 2 s = 679.41 s; difference -0.01 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B4_02_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`); hand pictures from `sceneVisuals.ts`. Notepad scenes: 8, 9, 11, 14.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - 2026-12-16 11:05 B4_02 B1_01 B1_02 B1_03: every scene viewed (one frame each near the end): no mistakes found. Speech not listened to, lip-sync not judged.
- Frames viewed in this review: s2, s4, s8, s9, s11, s17.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:13.17 | title → stage:title |  | 129 | 9.8 | — |
| 2 | 0:13.17–0:28.04 | comparison → stage:cards | Same Idea, Two Notations | 175 | 11.8 | G1 |
| 3 | 0:28.04–0:47.76 | equation_build → stage:cards | By the End of This Class | 188 | 9.5 | G1 |
| 4 | 0:47.76–1:09.40 | math_formula → panel:geometry | Kets Are Column Vectors | 173 | 8.0 | — |
| 5 | 1:09.40–1:27.92 | equation_build → stage:cards | What Can Go Inside a Ket? | 147 | 7.9 | G1 |
| 6 | 1:27.92–1:55.53 | pause_question → check->stage:cards | Pause and Translate | 165 | 6.0 | G1 |
| 7 | 1:55.53–2:12.11 | math_formula → stage:mathFormula | Bras Are Conjugate Rows | 159 | 9.6 | G1 |
| 8 | 2:12.11–2:35.28 | comparison → notebook: | Why Conjugation Matters: \|ψ⟩ = [1, i]ᵀ/√2 | 197 | 8.5 | G5 |
| 9 | 2:35.28–3:08.77 | pause_question → check->notebook: | Pause and Think | 171 | 5.1 | G5 |
| 10 | 3:08.77–3:28.85 | math_formula → stage:mathFormula | The Inner Product | 177 | 8.8 | G1 |
| 11 | 3:28.85–3:46.41 | equation_build → notebook: | Worked Example | 111 | 6.3 | G5 |
| 12 | 3:46.41–4:12.29 | pause_question → check->stage:cards | Pause and Compute | 126 | 4.9 | G1 |
| 13 | 4:12.29–4:31.73 | matrix → stage:matrixDisplay | Outer Products Make Matrices | 171 | 8.8 | G4 |
| 14 | 4:31.73–4:52.12 | equation_build → notebook: | Building X from Outer Products | 150 | 7.4 | G5 |
| 15 | 4:52.12–5:16.03 | pause_question → check->stage:cards | Pause and Read | 134 | 5.6 | G1 |
| 16 | 5:16.03–5:34.77 | comparison → stage:cards | The Computational Basis | 135 | 7.2 | G1 |
| 17 | 5:34.77–5:55.93 | equation_build → stage:cards | What a Hardware Measurement Reports | 211 | 10.0 | G1 |
| 18 | 5:55.93–6:15.90 | pause_question → check->stage:cards | Pause and Predict | 149 | 7.5 | G1 |
| 19 | 6:15.90–6:34.79 | math_formula → panel:geometry | The X Basis | 159 | 8.4 | — |
| 20 | 6:34.79–6:53.24 | measurement → stage:measurement | Measuring \|+⟩ in the Z Basis | 130 | 7.0 | G6 |
| 21 | 6:53.24–7:15.80 | pause_question → check->panel:circuit | Pause and Predict | 114 | 5.1 | G4 |
| 22 | 7:15.80–7:37.13 | math_formula → stage:mathFormula | The Y Basis | 142 | 6.7 | G1 |
| 23 | 7:37.13–7:56.62 | equation_build → panel:circuit | Reaching and Reading the Y Basis | 151 | 7.7 | G4 |
| 24 | 7:56.62–8:20.43 | pause_question → check->stage:cards | Pause and Think | 144 | 6.0 | G1 |
| 25 | 8:20.43–8:40.44 | comparison → stage:bars | One State, Two Bases: \|+⟩ | 176 | 8.8 | — |
| 26 | 8:40.44–8:57.45 | bar_chart → stage:bars | Now Flip It: \|0⟩ Measured in X | 127 | 7.5 | — |
| 27 | 8:57.45–9:22.44 | pause_question → check->stage:cards | Pause and Decide | 181 | 7.2 | G1 |
| 28 | 9:22.44–9:40.89 | comparison → stage:cards | Complementary Bases | 140 | 7.6 | G1 |
| 29 | 9:40.89–10:00.58 | equation_build → stage:cards | Where Basis Choice Is Used | 132 | 6.7 | G1 |
| 30 | 10:00.58–10:25.07 | pause_question → check->stage:cards | Pause and Predict | 169 | 6.9 | G1 |
| 31 | 10:25.07–10:47.94 | equation_build → stage:cards | What We Learned | 156 | 6.8 | G1 |
| 32 | 10:47.94–11:03.56 | math_formula → stage:mathFormula | Quick Check | 88 | 5.6 | G1 |
| 33 | 11:03.56–11:19.40 | outro → stage:outro |  | 108 | 6.8 | — |

### B4_03 — Global vs Relative Phase & the Bloch Sphere

- Module B4: Qubits & Superposition. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B4_03_masterclass.mp4` (720.33 s, 1920×1080); voice timing `tools/voice/woman/B4_03_woman.cues.json` (last cue + 2 s = 720.32 s; difference +0.01 s).
- Rendered from `_render_v23`; scene source `_render_v23/lectures_workspace/notepad/B4_03_scenes.json` (36 scenes), **differs from `lectures_workspace/notepad`** (see section 2.4). Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 15.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B4_03 viewed: scene 29 text says two turns (y then z) but the drawn path goes directly \|0> -> \|+i>; \|+i> label doubled. Scenes 10,22 sphere labels partly covered by the arrow; scene 11 side caption shows raw e^(i phi).
  - FIX in _render_v23 (stills checked at several moments): sphere arrow follows the described turns; B4_03 s29, B6_01 s17 paths corrected, B6_02 s28 spiral removed, doubled labels gone. Redo after the batch: B4_03 B6_01 B6_02. B10_03 s20 (\|0> -> \|+>, phi 0) was drawn correctly: no redo.
  - v23: p-hat placed over the letter (B2_02), raised powers in the small caption (B4_03 B6_03), equal bars 1/3 (B8_02 s29); test pictures viewed ok. User 2026-12-16: resolve any issues inside the videos.
  - REDO viewed 18:20: B4_03 s10 s11 s22 s29, B6_01 s8 s17, B4_04 s17, B3_02 s19 s21: corrections present and right. QA OK for all four.
- Frames viewed in this review: s10.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:12.93 | title → stage:title |  | 121 | 9.4 | — |
| 2 | 0:12.93–0:30.10 | comparison → stage:cards | Same Odds, Different States | 156 | 9.1 | G1 |
| 3 | 0:30.10–0:48.17 | equation_build → stage:cards | By the End of This Class | 190 | 10.5 | G1 |
| 4 | 0:48.17–1:06.45 | math_formula → stage:mathFormula | What Is a Phase? | 173 | 9.5 | G1 |
| 5 | 1:06.45–1:29.53 | comparison → stage:cards | Global versus Relative Phase | 232 | 10.1 | G1 |
| 6 | 1:29.53–1:55.24 | pause_question → check->stage:cards | Pause and Classify | 147 | 5.7 | G1 |
| 7 | 1:55.24–2:11.82 | equation_build → stage:cards | Why Global Phase Is Invisible | 185 | 11.2 | G1 |
| 8 | 2:11.82–2:28.18 | bar_chart → stage:bars | Worked Example: Multiply by i | 153 | 9.4 | — |
| 9 | 2:28.18–2:56.08 | pause_question → check->stage:cards | Pause and Think | 240 | 8.6 | G1 |
| 10 | 2:56.08–3:15.08 | bloch → stage:bloch | Relative Phase Moves the State | 174 | 9.2 | G4 |
| 11 | 3:15.08–3:33.45 | equation_build → stage:cards | Three Values of φ | 151 | 8.2 | G1 |
| 12 | 3:33.45–3:56.45 | pause_question → check->stage:cards | Pause and Decide | 175 | 7.6 | G1 |
| 13 | 3:56.45–4:18.41 | equation_build → stage:cards | Phase Gates Act on \|1⟩ Only | 171 | 7.8 | G1 |
| 14 | 4:18.41–4:38.71 | measurement → stage:measurement | S\|+⟩ = \|+i⟩, Measured in Z | 135 | 6.7 | G6 |
| 15 | 4:38.71–4:59.83 | pause_question → check->notebook: | Pause and Predict | 121 | 5.7 | G5 |
| 16 | 4:59.83–5:25.29 | equation_build → stage:cards | H, Z, H on \|0⟩, Revisited | 149 | 5.9 | G1 |
| 17 | 5:25.29–5:40.64 | comparison → stage:cards | Interference | 163 | 10.6 | G1 |
| 18 | 5:40.64–6:04.44 | pause_question → check->stage:cards | Pause and Predict | 132 | 5.5 | G1 |
| 19 | 6:04.44–6:25.67 | math_formula → stage:mathFormula | Every State from Two Angles | 240 | 11.3 | G1 |
| 20 | 6:25.67–6:41.96 | bloch → stage:bloch | The Bloch Sphere | 119 | 7.3 | G4 |
| 21 | 6:41.96–7:03.09 | pause_question → check->stage:cards | Pause and Locate | 106 | 5.0 | G1 |
| 22 | 7:03.09–7:20.46 | bloch → stage:bloch | Angle Sets the Odds | 139 | 8.0 | G4 |
| 23 | 7:20.46–7:36.36 | bar_chart → stage:bars | Worked Example: θ = 60° | 136 | 8.6 | — |
| 24 | 7:36.36–8:02.75 | pause_question → check->stage:cards | Pause and Compute | 171 | 6.5 | G1 |
| 25 | 8:02.75–8:18.24 | comparison → stage:cards | Six Cardinal States | 103 | 6.6 | G1 |
| 26 | 8:18.24–8:36.76 | equation_build → stage:cards | Reading the Sphere | 152 | 8.2 | G1 |
| 27 | 8:36.76–9:01.35 | pause_question → check->stage:cards | Pause and Predict | 142 | 5.8 | G1 |
| 28 | 9:01.35–9:23.23 | equation_build → stage:cards | Gates Are Rotations | 201 | 9.2 | G1 |
| 29 | 9:23.23–9:44.56 | bloch → stage:bloch | Reaching \|+i⟩ from \|0⟩ | 173 | 8.1 | G4 |
| 30 | 9:44.56–10:08.71 | pause_question → check->stage:cards | Pause and Predict | 150 | 6.2 | G1 |
| 31 | 10:08.71–10:21.76 | comparison → stage:cards | Pure versus Mixed | 122 | 9.3 | G1 |
| 32 | 10:21.76–10:42.25 | equation_build → stage:cards | Worked Example: \|+⟩ and Noise | 177 | 8.6 | G1 |
| 33 | 10:42.25–11:06.01 | pause_question → check->stage:cards | Pause and Think | 164 | 6.9 | G1 |
| 34 | 11:06.01–11:28.35 | equation_build → stage:cards | What We Learned | 159 | 7.1 | G1 |
| 35 | 11:28.35–11:44.50 | math_formula → stage:mathFormula | Quick Check | 76 | 4.7 | G1 |
| 36 | 11:44.50–12:00.33 | outro → stage:outro |  | 120 | 7.6 | — |

### B4_04 — Measurement & the Born Rule

- Module B4: Qubits & Superposition. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B4_04_masterclass.mp4` (469.53 s, 1920×1080); voice timing `_render_v23/overrides/B4_04_woman.cues.json` (last cue + 2 s = 469.52 s; difference +0.01 s).
- Rendered from `_render_v23`; scene source `_render_v23/lectures_workspace/notepad/B4_04_scenes.json` (24 scenes), **differs from `lectures_workspace/notepad`** (see section 2.4). Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: none.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B4_04 viewed: maths ok. WORDING scene 17 "No operation brings \|+> back" is too strong (after result 0, H\|0> = \|+>); true meaning: the lost amplitudes of an unknown state cannot be recovered. Content change: needs the user's OK.
  - User approved wording fixes 2026-12-16: B4_04 s17 now "No operation can bring back an unknown original state" (screen + re-voiced sentence in its own slot, all other audio unchanged; lip track is the OLD one, because Windows app control blocks the lip-sync Python, so lips are not exact for the last words of that sentence). B3_02 s19/s21: added "hbar = 1" on screen, narration unchanged. Both render from _render_v23 after the batch.
  - REDO viewed 18:20: B4_03 s10 s11 s22 s29, B6_01 s8 s17, B4_04 s17, B3_02 s19 s21: corrections present and right. QA OK for all four.
- Frames viewed in this review: s2, s7, s9, s18, s19, s20.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:13.24 | title → stage:title |  | 101 | 7.6 | — |
| 2 | 0:13.24–0:32.86 | measurement → stage:measurement | A First Measurement | 132 | 6.7 | G6 S9 |
| 3 | 0:32.86–0:50.50 | equation_build → stage:cards | By the End of This Class | 153 | 8.7 | G1 |
| 4 | 0:50.50–1:11.49 | math_formula → stage:mathFormula | The Born Rule | 176 | 8.4 | G1 |
| 5 | 1:11.49–1:30.03 | equation_build → stage:cards | Worked Example | 112 | 6.0 | G1 |
| 6 | 1:30.03–1:53.49 | pause_question → check->stage:cards | Pause and Think | 142 | 6.1 | G1 |
| 7 | 1:53.49–2:10.71 | measurement → stage:measurement | Counts Fluctuate | 134 | 7.8 | G6 |
| 8 | 2:10.71–2:26.47 | equation_build → stage:cards | How Big Is the Wobble? | 155 | 9.8 | G1 |
| 9 | 2:26.47–2:51.18 | pause_question → check->stage:cards | Pause and Judge | 166 | 6.7 | G1 |
| 10 | 2:51.18–3:06.63 | equation_build → stage:cards | Collapse | 112 | 7.2 | G1 |
| 11 | 3:06.63–3:26.16 | comparison → stage:cards | Before and After a Measurement | 156 | 8.0 | G1 |
| 12 | 3:26.16–3:48.89 | pause_question → check->stage:cards | Pause and Predict | 185 | 8.1 | G1 |
| 13 | 3:48.89–4:09.36 | comparison → stage:cards | Measuring X and Y | 120 | 5.9 | G1 |
| 14 | 4:09.36–4:28.36 | equation_build → stage:cards | The General Recipe | 143 | 7.5 | G1 |
| 15 | 4:28.36–4:51.45 | pause_question → check->stage:cards | Pause and Predict | 142 | 6.1 | G1 |
| 16 | 4:51.45–5:08.29 | comparison → stage:cards | Gate versus Measurement | 149 | 8.8 | G1 |
| 17 | 5:08.29–5:24.61 | equation_build → stage:cards | Undo or Not? | 153 | 9.4 | G1 |
| 18 | 5:24.61–5:48.09 | pause_question → check->stage:cards | Pause and Explain | 222 | 9.5 | G1 |
| 19 | 5:48.09–6:05.79 | bar_chart → stage:bars | Designing for the Readout | 160 | 9.0 | — |
| 20 | 6:05.79–6:24.55 | equation_build → stage:cards | Measuring Part-Way Through | 189 | 10.1 | G1 |
| 21 | 6:24.55–6:47.48 | pause_question → check->stage:cards | Pause and Think | 172 | 7.5 | G1 |
| 22 | 6:47.48–7:10.13 | equation_build → stage:cards | What We Learned | 152 | 6.7 | G1 |
| 23 | 7:10.13–7:28.44 | math_formula → stage:mathFormula | Quick Check | 143 | 7.8 | G1 |
| 24 | 7:28.44–7:49.53 | outro → stage:outro |  | 142 | 6.7 | — |

### B5_01 — Boolean Logic & Reversible Computing

- Module B5: Computing Toolkit: Logic, Optimization & Python. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B5_01_masterclass.mp4` (637.4 s, 1920×1080); voice timing `tools/voice/woman/B5_01_woman.cues.json` (last cue + 2 s = 637.41 s; difference -0.01 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B5_01_scenes.json` (30 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 12.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B5_01 B5_02 viewed: no mistakes.
- Frames viewed in this review: s7, s11, s12, s16, s19, s28.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:18.62 | title → stage:title |  | 125 | 6.7 | — |
| 2 | 0:18.62–0:36.22 | comparison → stage:cards | Classical Gates versus Quantum Gates | 174 | 9.9 | G1 |
| 3 | 0:36.22–0:56.33 | equation_build → stage:cards | By the End of This Class | 153 | 7.6 | G1 |
| 4 | 0:56.33–1:21.64 | equation_build → stage:cards | Binary: Base 2 | 170 | 6.7 | G1 |
| 5 | 1:21.64–1:41.70 | comparison → stage:cards | Bit-Strings and Numbers | 105 | 5.2 | G1 |
| 6 | 1:41.70–2:03.88 | pause_question → check->stage:cards | Pause and Convert | 100 | 4.5 | G1 |
| 7 | 2:03.88–2:27.78 | matrix → stage:matrixDisplay | Truth Tables | 198 | 8.3 | G4 S10 |
| 8 | 2:27.78–2:45.73 | equation_build → stage:cards | Why XOR Matters Most | 158 | 8.8 | G1 |
| 9 | 2:45.73–3:07.31 | pause_question → check->stage:cards | Pause and Read | 140 | 6.5 | G1 |
| 10 | 3:07.31–3:29.36 | equation_build → stage:cards | NAND Can Build Any Logic | 188 | 8.5 | G1 |
| 11 | 3:29.36–3:54.36 | comparison → stage:cards | A Small Set Builds Everything | 222 | 8.9 | G1 |
| 12 | 3:54.36–4:17.58 | pause_question → check->notebook: | Pause and Build | 139 | 6.0 | G5 |
| 13 | 4:17.58–4:32.43 | comparison → stage:cards | The Half Adder | 71 | 4.8 | G1 |
| 14 | 4:32.43–4:52.10 | equation_build → stage:cards | Adding Longer Numbers | 178 | 9.0 | G1 |
| 15 | 4:52.10–5:15.84 | pause_question → check->stage:cards | Pause and Add | 121 | 5.1 | G1 |
| 16 | 5:15.84–5:32.54 | comparison → stage:cards | Irreversible versus Reversible | 214 | 12.8 | G1 |
| 17 | 5:32.54–5:54.01 | equation_build → stage:cards | Erasing Has a Physical Cost | 215 | 10.0 | G1 |
| 18 | 5:54.01–6:15.16 | pause_question → check->stage:cards | Pause and Classify | 163 | 7.7 | G1 |
| 19 | 6:15.16–6:40.02 | matrix → stage:matrixDisplay | The CNOT Truth Table | 209 | 8.4 | G4 S10 |
| 20 | 6:40.02–7:00.36 | equation_build → stage:cards | The General Recipe | 201 | 9.9 | G1 |
| 21 | 7:00.36–7:23.89 | pause_question → check->stage:cards | Pause and Undo | 146 | 6.2 | G1 |
| 22 | 7:23.89–7:46.78 | comparison → stage:cards | The Toffoli Gate: (a, b, c) → (a, b, c ⊕ ab) | 163 | 7.1 | G1 |
| 23 | 7:46.78–8:07.53 | equation_build → stage:cards | Why Toffoli Matters | 194 | 9.3 | G1 |
| 24 | 8:07.53–8:28.28 | pause_question → check->stage:cards | Pause and Predict | 116 | 5.6 | G1 |
| 25 | 8:28.28–8:52.34 | equation_build → stage:cards | Using an Ancilla | 183 | 7.6 | G1 |
| 26 | 8:52.34–9:12.35 | comparison → stage:cards | With and Without Uncomputation | 213 | 10.6 | G1 |
| 27 | 9:12.35–9:37.80 | pause_question → check->stage:cards | Pause and Order | 184 | 7.2 | G1 |
| 28 | 9:37.80–10:05.01 | equation_build → stage:cards | What We Learned | 177 | 6.5 | G1 |
| 29 | 10:05.01–10:22.57 | math_formula → stage:mathFormula | Quick Check | 107 | 6.1 | G1 |
| 30 | 10:22.57–10:37.40 | outro → stage:outro |  | 126 | 8.5 | — |

### B5_02 — Calculus, Gradients & Optimization

- Module B5: Computing Toolkit: Logic, Optimization & Python. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B5_02_masterclass.mp4` (644.57 s, 1920×1080); voice timing `tools/voice/woman/B5_02_woman.cues.json` (last cue + 2 s = 644.57 s; difference -0.01 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B5_02_scenes.json` (30 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 8, 11, 17.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B5_01 B5_02 viewed: no mistakes.
- Frames viewed in this review: s2, s8, s11, s13, s16, s17.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:15.86 | title → stage:title |  | 115 | 7.3 | — |
| 2 | 0:15.86–0:30.44 | comparison → stage:cards | Two Ways to Tune a Setting | 170 | 11.7 | G1 |
| 3 | 0:30.44–0:49.78 | equation_build → stage:cards | By the End of This Class | 170 | 8.8 | G1 |
| 4 | 0:49.78–1:11.90 | equation_build → stage:cards | What a Derivative Is | 252 | 11.4 | G1 |
| 5 | 1:11.90–1:33.90 | math_formula → stage:mathFormula | Worked Example | 169 | 7.7 | G1 |
| 6 | 1:33.90–1:57.50 | pause_question → check->stage:cards | Pause and Decide | 156 | 6.6 | G1 |
| 7 | 1:57.50–2:12.85 | comparison → stage:cards | Slopes of Sine and Cosine | 89 | 5.8 | G1 |
| 8 | 2:12.85–2:31.59 | equation_build → notebook: | Worked Example | 131 | 7.0 | G5 |
| 9 | 2:31.59–2:52.57 | pause_question → check->stage:cards | Pause and Compute | 110 | 5.2 | G1 |
| 10 | 2:52.57–3:14.46 | math_formula → stage:mathFormula | The Gradient | 230 | 10.5 | G1 |
| 11 | 3:14.46–3:35.76 | equation_build → notebook: | Worked Example | 117 | 5.5 | G5 |
| 12 | 3:35.76–4:04.43 | pause_question → check->stage:cards | Pause and Think | 213 | 7.4 | G1 |
| 13 | 4:04.43–4:26.81 | bar_chart → stage:bars | Gradient Descent on f = θ² | 160 | 7.1 | — |
| 14 | 4:26.81–4:47.97 | comparison → stage:cards | Choosing the Learning Rate η | 143 | 6.8 | G1 |
| 15 | 4:47.97–5:15.20 | pause_question → check->stage:cards | Pause and Predict | 146 | 5.4 | G1 |
| 16 | 5:15.20–5:37.56 | math_formula → stage:mathFormula | The Parameter-Shift Rule | 258 | 11.5 | G1 |
| 17 | 5:37.56–6:04.15 | equation_build → notebook: | Worked Example | 179 | 6.7 | G5 |
| 18 | 6:04.15–6:30.05 | pause_question → check->stage:cards | Pause and Think | 209 | 8.1 | G1 |
| 19 | 6:30.05–6:51.43 | comparison → stage:cards | What a Cost Function Does | 162 | 7.6 | G1 |
| 20 | 6:51.43–7:04.93 | equation_build → stage:cards | A Good Cost Function | 131 | 9.7 | G1 |
| 21 | 7:04.93–7:28.70 | pause_question → check->stage:cards | Pause and Think | 176 | 7.4 | G1 |
| 22 | 7:28.70–7:48.63 | comparison → stage:cards | A Cost with Two Valleys | 153 | 7.7 | G1 |
| 23 | 7:48.63–8:09.05 | equation_build → stage:cards | Local versus Global | 216 | 10.6 | G1 |
| 24 | 8:09.05–8:37.17 | pause_question → check->stage:cards | Pause and Predict | 192 | 6.8 | G1 |
| 25 | 8:37.17–8:56.55 | comparison → stage:cards | Gradient-Based versus SPSA, for 50 Settings | 186 | 9.6 | G1 |
| 26 | 8:56.55–9:15.36 | equation_build → stage:cards | Common Optimisers | 210 | 11.2 | G1 |
| 27 | 9:15.36–9:41.84 | pause_question → check->stage:cards | Pause and Choose | 195 | 7.4 | G1 |
| 28 | 9:41.84–10:08.54 | equation_build → stage:cards | What We Learned | 185 | 6.9 | G1 |
| 29 | 10:08.54–10:27.62 | math_formula → stage:mathFormula | Quick Check | 101 | 5.3 | G1 |
| 30 | 10:27.62–10:44.57 | outro → stage:outro |  | 152 | 9.0 | — |

### B5_03 — Algorithms, Complexity & Python Tools

- Module B5: Computing Toolkit: Logic, Optimization & Python. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B5_03_masterclass.mp4` (713.2 s, 1920×1080); voice timing `tools/voice/woman/B5_03_woman.cues.json` (last cue + 2 s = 713.21 s; difference -0.01 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B5_03_scenes.json` (33 scenes), **differs from `lectures_workspace/notepad`** (see section 2.4). Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: none.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B5_03 viewed: no mistakes. B6_01 viewed: ok except scenes 8,17 sphere drawing (fixed in v23 redo).
- Frames viewed in this review: s13.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:13.96 | title → stage:title |  | 139 | 10.0 | — |
| 2 | 0:13.96–0:30.61 | comparison → stage:cards | Myth and Reality | 188 | 11.3 | G1 |
| 3 | 0:30.61–0:50.83 | equation_build → stage:cards | By the End of This Class | 159 | 7.9 | G1 |
| 4 | 0:50.83–1:11.78 | math_formula → stage:mathFormula | Big-O Notation | 149 | 7.1 | G1 |
| 5 | 1:11.78–1:30.73 | equation_build → stage:cards | Worked Example | 134 | 7.1 | G1 |
| 6 | 1:30.73–1:57.21 | pause_question → check->stage:cards | Pause and Think | 196 | 7.4 | G1 |
| 7 | 1:57.21–2:14.41 | comparison → stage:cards | Solving versus Checking | 120 | 7.0 | G1 |
| 8 | 2:14.41–2:36.43 | equation_build → stage:cards | Sudoku and the Hardest Problems | 226 | 10.3 | G1 |
| 9 | 2:36.43–3:02.48 | pause_question → check->stage:cards | Pause and Predict | 163 | 6.3 | G1 |
| 10 | 3:02.48–3:25.47 | comparison → stage:cards | Where Quantum Computers Fit | 190 | 8.3 | G1 |
| 11 | 3:25.47–3:46.36 | equation_build → stage:cards | Three Kinds of Speedup | 200 | 9.6 | G1 |
| 12 | 3:46.36–4:14.26 | pause_question → check->stage:cards | Pause and Evaluate | 195 | 7.0 | G1 |
| 13 | 4:14.26–4:36.67 | code_snippet → stage:codeCard | First Steps in Python | 253 | 11.3 | G3 |
| 14 | 4:36.67–4:57.98 | equation_build → stage:cards | What We Need from Python | 168 | 7.9 | G1 |
| 15 | 4:57.98–5:20.67 | pause_question → check->stage:cards | Pause and Predict | 152 | 6.7 | G1 |
| 16 | 5:20.67–5:45.55 | code_snippet → stage:codeCard | Counts to Probabilities | 343 | 13.8 | G3 |
| 17 | 5:45.55–6:00.04 | equation_build → stage:cards | Why Write Functions? | 166 | 11.5 | G1 |
| 18 | 6:00.04–6:23.01 | pause_question → check->stage:cards | Pause and Compute | 139 | 6.1 | G1 |
| 19 | 6:23.01–6:47.78 | code_snippet → stage:codeCard | A Qubit in Four Lines of NumPy | 219 | 8.8 | G3 |
| 20 | 6:47.78–7:01.45 | bar_chart → stage:bars | What the Code Prints | 123 | 9.0 | — |
| 21 | 7:01.45–7:24.57 | pause_question → check->stage:cards | Pause and Change It | 135 | 5.8 | G1 |
| 22 | 7:24.57–7:52.76 | code_snippet → stage:codeCard | Four NumPy Tools | 304 | 10.8 | G3 |
| 23 | 7:52.76–8:11.00 | equation_build → stage:cards | Why Simulate by Hand First? | 213 | 11.7 | G1 |
| 24 | 8:11.00–8:34.50 | pause_question → check->stage:cards | Pause and Predict | 150 | 6.4 | G1 |
| 25 | 8:34.50–8:57.75 | code_snippet → stage:codeCard | Plotting a Histogram | 284 | 12.2 | G3 |
| 26 | 8:57.75–9:17.21 | comparison → stage:cards | A Weak Plot versus a Good Plot | 173 | 8.9 | G1 |
| 27 | 9:17.21–9:40.69 | pause_question → check->stage:cards | Pause and Think | 191 | 8.1 | G1 |
| 28 | 9:40.69–10:03.07 | equation_build → stage:cards | Jupyter Notebooks and Colab | 277 | 12.4 | G1 |
| 29 | 10:03.07–10:20.30 | comparison → stage:cards | Reproducible versus Fragile Notebooks | 207 | 12.0 | G1 |
| 30 | 10:20.30–10:45.82 | pause_question → check->stage:cards | Pause and Diagnose | 214 | 8.4 | G1 |
| 31 | 10:45.82–11:15.36 | equation_build → stage:cards | What We Learned | 221 | 7.5 | G1 |
| 32 | 11:15.36–11:34.53 | math_formula → stage:mathFormula | Quick Check | 134 | 7.0 | G1 |
| 33 | 11:34.53–11:53.20 | outro → stage:outro |  | 140 | 7.5 | — |

### B6_01 — Pauli Gates & the Hadamard Gate

- Module B6: Single-Qubit Gates & Measurements. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B6_01_masterclass.mp4` (660.77 s, 1920×1080); voice timing `tools/voice/woman/B6_01_woman.cues.json` (last cue + 2 s = 660.77 s; difference +0.00 s).
- Rendered from `_render_v23`; scene source `_render_v23/lectures_workspace/notepad/B6_01_scenes.json` (34 scenes), **differs from `lectures_workspace/notepad`** (see section 2.4). Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 11.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - FIX in _render_v23 (stills checked at several moments): sphere arrow follows the described turns; B4_03 s29, B6_01 s17 paths corrected, B6_02 s28 spiral removed, doubled labels gone. Redo after the batch: B4_03 B6_01 B6_02. B10_03 s20 (\|0> -> \|+>, phi 0) was drawn correctly: no redo.
  - B5_03 viewed: no mistakes. B6_01 viewed: ok except scenes 8,17 sphere drawing (fixed in v23 redo).
  - REDO viewed 18:20: B4_03 s10 s11 s22 s29, B6_01 s8 s17, B4_04 s17, B3_02 s19 s21: corrections present and right. QA OK for all four.
- Frames viewed in this review: s10, s20.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:13.55 | title → stage:title |  | 102 | 7.5 | — |
| 2 | 0:13.55–0:31.49 | comparison → stage:cards | Two Families of Gates | 189 | 10.5 | G1 |
| 3 | 0:31.49–0:50.37 | equation_build → stage:cards | By the End of This Class | 136 | 7.2 | G1 |
| 4 | 0:50.37–1:06.69 | matrix → stage:matrixDisplay | X: The Quantum NOT | 119 | 7.3 | G4 |
| 5 | 1:06.69–1:26.27 | bar_chart → stage:bars | Worked Example: X on a Superposition | 154 | 7.9 | — |
| 6 | 1:26.27–1:50.11 | pause_question → check->stage:cards | Pause and Name It | 155 | 6.5 | G1 |
| 7 | 1:50.11–2:07.14 | matrix → stage:matrixDisplay | Z: The Phase Flip | 129 | 7.6 | G4 |
| 8 | 2:07.14–2:21.94 | bloch → stage:bloch | Z Turns \|+⟩ into \|−⟩ | 120 | 8.1 | G4 |
| 9 | 2:21.94–2:46.74 | pause_question → check->stage:cards | Pause and Predict | 168 | 6.8 | G1 |
| 10 | 2:46.74–3:04.25 | matrix → stage:matrixDisplay | Y: Bit Flip and Phase Flip | 147 | 8.4 | G4 |
| 11 | 3:04.25–3:24.12 | equation_build → notebook: | Worked Example: Y\|0⟩ | 160 | 8.1 | G5 |
| 12 | 3:24.12–3:47.24 | pause_question → check->stage:cards | Pause and Think | 170 | 7.4 | G1 |
| 13 | 3:47.24–4:07.49 | math_formula → stage:mathFormula | Pauli Algebra | 179 | 8.8 | G1 |
| 14 | 4:07.49–4:22.96 | equation_build → stage:cards | The Product Rules | 110 | 7.1 | G1 |
| 15 | 4:22.96–4:44.43 | pause_question → check->stage:cards | Pause and Compute | 87 | 4.1 | G1 |
| 16 | 4:44.43–5:06.89 | matrix → stage:matrixDisplay | The Hadamard Matrix | 171 | 7.6 | G4 |
| 17 | 5:06.89–5:25.53 | bloch → stage:bloch | H as a Rotation | 121 | 6.5 | G4 |
| 18 | 5:25.53–5:49.41 | pause_question → check->stage:cards | Pause and Check | 135 | 5.7 | G1 |
| 19 | 5:49.41–6:16.99 | equation_build → stage:cards | How to Read a Circuit Diagram | 249 | 9.0 | G1 |
| 20 | 6:16.99–6:34.00 | circuit → stage:circuit | Sandwiching Z between Hadamards | 110 | 6.5 | G4 S7 |
| 21 | 6:34.00–6:53.62 | equation_build → stage:cards | Hadamard Identities | 112 | 5.7 | G1 |
| 22 | 6:53.62–7:16.98 | pause_question → check->stage:cards | Pause and Trace | 98 | 4.2 | G1 |
| 23 | 7:16.98–7:30.56 | comparison → stage:cards | H Swaps the Z and X Bases | 76 | 5.6 | G1 |
| 24 | 7:30.56–7:47.83 | measurement → stage:measurement | Reading a Sign: H\|−⟩ Measured | 127 | 7.4 | G6 |
| 25 | 7:47.83–8:09.71 | pause_question → check->stage:cards | Pause and Predict | 120 | 5.5 | G1 |
| 26 | 8:09.71–8:24.87 | circuit → stage:circuit | Hadamards on Two Qubits | 98 | 6.5 | G4 |
| 27 | 8:24.87–8:38.49 | bar_chart → stage:bars | Four Equal Outcomes | 136 | 10.0 | — |
| 28 | 8:38.49–9:01.23 | pause_question → check->stage:cards | Pause and Scale Up | 149 | 6.6 | G1 |
| 29 | 9:01.23–9:18.43 | comparison → stage:cards | Superposition Alone Is Not an Answer | 208 | 12.1 | G1 |
| 30 | 9:18.43–9:43.53 | equation_build → stage:cards | The Common Recipe | 219 | 8.7 | G1 |
| 31 | 9:43.53–10:09.10 | pause_question → check->stage:cards | Pause and Evaluate | 189 | 7.4 | G1 |
| 32 | 10:09.10–10:33.04 | equation_build → stage:cards | What We Learned | 172 | 7.2 | G1 |
| 33 | 10:33.04–10:46.60 | math_formula → stage:mathFormula | Quick Check | 69 | 5.1 | G1 |
| 34 | 10:46.60–11:00.77 | outro → stage:outro |  | 105 | 7.4 | — |

### B6_02 — Phase Gates & Rotation Gates

- Module B6: Single-Qubit Gates & Measurements. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B6_02_masterclass.mp4` (713.33 s, 1920×1080); voice timing `tools/voice/woman/B6_02_woman.cues.json` (last cue + 2 s = 713.34 s; difference -0.00 s).
- Rendered from `_render_v23`; scene source `_render_v23/lectures_workspace/notepad/B6_02_scenes.json` (36 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 30, 35.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - FIX in _render_v23 (stills checked at several moments): sphere arrow follows the described turns; B4_03 s29, B6_01 s17 paths corrected, B6_02 s28 spiral removed, doubled labels gone. Redo after the batch: B4_03 B6_01 B6_02. B10_03 s20 (\|0> -> \|+>, phi 0) was drawn correctly: no redo.
  - REDO viewed 17:25: B6_02 all scenes no mistakes (spheres right: S to +Y, Rx to -Y). B12_01 s7 s22, B12_02 s8 s22, B12_03 s7 s10 s19: fixes are in the final videos. QA OK for all four.
- Frames viewed in this review: s28.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:13.89 | title → stage:title |  | 112 | 8.1 | — |
| 2 | 0:13.89–0:30.51 | comparison → stage:cards | Two Kinds of Gate | 161 | 9.7 | G1 |
| 3 | 0:30.51–0:49.99 | equation_build → stage:cards | By the End of This Class | 195 | 10.0 | G1 |
| 4 | 0:49.99–1:08.82 | math_formula → stage:mathFormula | The Phase Gate Family | 182 | 9.7 | G1 |
| 5 | 1:08.82–1:24.20 | equation_build → stage:cards | Why Z Counts Do Not Change | 140 | 9.1 | G1 |
| 6 | 1:24.20–1:49.38 | pause_question → check->stage:cards | Pause and Think | 170 | 6.8 | G1 |
| 7 | 1:49.38–2:06.94 | matrix → stage:matrixDisplay | The S Gate | 80 | 4.6 | G4 |
| 8 | 2:06.94–2:24.84 | bloch → stage:bloch | S Turns \|+⟩ into \|+i⟩ | 122 | 6.8 | G4 |
| 9 | 2:24.84–2:48.49 | pause_question → check->stage:cards | Pause and Classify | 172 | 7.3 | G1 |
| 10 | 2:48.49–3:06.56 | matrix → stage:matrixDisplay | The T Gate | 121 | 6.7 | G4 |
| 11 | 3:06.56–3:21.79 | equation_build → stage:cards | Powers of T | 71 | 4.7 | G1 |
| 12 | 3:21.79–3:44.31 | pause_question → check->stage:cards | Pause and Compute | 106 | 4.7 | G1 |
| 13 | 3:44.31–4:03.02 | comparison → stage:cards | Gates and Their Inverses | 128 | 6.8 | G1 |
| 14 | 4:03.02–4:28.50 | code_snippet → stage:codeCard | Checking the Inverses in NumPy | 312 | 12.2 | G3 |
| 15 | 4:28.50–4:48.36 | pause_question → check->stage:cards | Pause and Recall | 121 | 6.1 | G1 |
| 16 | 4:48.36–5:08.37 | comparison → stage:cards | Why T Is Special | 185 | 9.2 | G1 |
| 17 | 5:08.37–5:27.08 | equation_build → stage:cards | The Price of T | 160 | 8.6 | G1 |
| 18 | 5:27.08–5:52.55 | pause_question → check->stage:cards | Pause and Compare | 158 | 6.2 | G1 |
| 19 | 5:52.55–6:09.83 | math_formula → stage:mathFormula | Rotation Gates | 161 | 9.3 | G1 |
| 20 | 6:09.83–6:27.03 | equation_build → stage:cards | Knobs, Not Switches | 148 | 8.6 | G1 |
| 21 | 6:27.03–6:50.53 | pause_question → check->stage:cards | Pause and Think | 166 | 7.1 | G1 |
| 22 | 6:50.53–7:09.75 | bloch → stage:bloch | Ry Tilts towards the South Pole | 139 | 7.2 | G4 |
| 23 | 7:09.75–7:32.30 | code_snippet → stage:codeCard | Checking P(1) = 0.25 in NumPy | 259 | 11.5 | G3 |
| 24 | 7:32.30–7:53.81 | pause_question → check->stage:cards | Pause and Predict | 110 | 5.1 | G1 |
| 25 | 7:53.81–8:07.29 | comparison → stage:cards | Rz Reproduces the Phase Gates | 99 | 7.3 | G1 |
| 26 | 8:07.29–8:25.84 | equation_build → stage:cards | Why Rz Is Often Free | 168 | 9.1 | G1 |
| 27 | 8:25.84–8:47.76 | pause_question → check->stage:cards | Pause and Predict | 137 | 6.2 | G1 |
| 28 | 8:47.76–9:06.04 | bloch → stage:bloch | Rx(π/2) on \|0⟩ | 149 | 8.2 | G4 |
| 29 | 9:06.04–9:26.96 | equation_build → stage:cards | Rx Facts | 152 | 7.3 | G1 |
| 30 | 9:26.96–9:50.34 | pause_question → check->notebook: | Pause and Compute | 113 | 4.8 | G5 |
| 31 | 9:50.34–10:12.51 | code_snippet → stage:codeCard | An Angle as an Input | 370 | 16.7 | G3 R1 |
| 32 | 10:12.51–10:33.48 | equation_build → stage:cards | The Training Loop | 200 | 9.5 | G1 |
| 33 | 10:33.48–10:56.72 | pause_question → check->stage:cards | Pause and Think | 175 | 7.5 | G1 |
| 34 | 10:56.72–11:21.15 | equation_build → stage:cards | What We Learned | 135 | 5.5 | G1 |
| 35 | 11:21.15–11:37.63 | math_formula → notebook: | Quick Check | 98 | 5.9 | G5 |
| 36 | 11:37.63–11:53.33 | outro → stage:outro |  | 111 | 7.1 | — |

### B6_03 — The General Single-Qubit Gate & Measuring in Other Bases

- Module B6: Single-Qubit Gates & Measurements. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B6_03_masterclass.mp4` (674.8 s, 1920×1080); voice timing `tools/voice/woman/B6_03_woman.cues.json` (last cue + 2 s = 674.78 s; difference +0.02 s).
- Rendered from `_render_v23`; scene source `_render_v23/lectures_workspace/notepad/B6_03_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 6.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B6_03 B7_01 viewed: no mistakes.
  - v23: p-hat placed over the letter (B2_02), raised powers in the small caption (B4_03 B6_03), equal bars 1/3 (B8_02 s29); test pictures viewed ok. User 2026-12-16: resolve any issues inside the videos.
  - REDO viewed 18:51: B6_03 s8 correction present; maths rechecked (e^(i pi/2) Ry(pi/2) Rz(pi) = H). QA OK.
- Frames viewed in this review: s4, s6, s7, s11, s19, s22.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:14.25 | title → stage:title |  | 137 | 9.6 | — |
| 2 | 0:14.25–0:32.52 | comparison → stage:cards | What You Write versus What Runs | 159 | 8.7 | G1 |
| 3 | 0:32.52–0:50.18 | equation_build → stage:cards | By the End of This Class | 167 | 9.5 | G1 |
| 4 | 0:50.18–1:08.37 | matrix → stage:matrixDisplay | The U(θ, φ, λ) Gate | 196 | 10.8 | G4 |
| 5 | 1:08.37–1:24.73 | equation_build → stage:cards | Familiar Gates as U Gates | 102 | 6.2 | G1 |
| 6 | 1:24.73–1:52.00 | pause_question → check->notebook: | Pause and Check | 160 | 5.9 | G5 |
| 7 | 1:52.00–2:11.26 | math_formula → stage:mathFormula | ZYZ Euler Decomposition | 219 | 11.4 | G1 |
| 8 | 2:11.26–2:32.19 | equation_build → stage:cards | Worked Example: H as Rotations | 183 | 8.7 | G1 |
| 9 | 2:32.19–2:59.75 | pause_question → check->stage:cards | Pause and Think | 183 | 6.6 | G1 |
| 10 | 2:59.75–3:20.12 | comparison → stage:cards | Native Gates by Platform | 164 | 8.1 | G1 |
| 11 | 3:20.12–3:43.63 | equation_build → stage:cards | What Transpiling Does | 233 | 9.9 | G1 |
| 12 | 3:43.63–4:08.36 | pause_question → check->stage:cards | Pause and Predict | 148 | 6.0 | G1 |
| 13 | 4:08.36–4:25.27 | equation_build → stage:cards | Virtual Rz | 139 | 8.2 | G1 |
| 14 | 4:25.27–4:41.11 | comparison → stage:cards | A Hadamard on IBM-Style Hardware | 131 | 8.3 | G1 |
| 15 | 4:41.11–5:06.17 | pause_question → check->stage:cards | Pause and Judge | 170 | 6.8 | G1 |
| 16 | 5:06.17–5:20.59 | comparison → stage:cards | What Hardware Can and Cannot Do | 146 | 10.1 | G1 |
| 17 | 5:20.59–5:39.76 | equation_build → stage:cards | Where Basis Changes Are Used | 163 | 8.5 | G1 |
| 18 | 5:39.76–6:03.93 | pause_question → check->stage:cards | Pause and Predict | 156 | 6.5 | G1 |
| 19 | 6:03.93–6:19.40 | circuit → stage:circuit | X-Basis Measurement | 126 | 8.1 | G4 |
| 20 | 6:19.40–6:39.80 | equation_build → stage:cards | Computing ⟨X⟩ | 139 | 6.8 | G1 |
| 21 | 6:39.80–7:02.56 | pause_question → check->stage:cards | Pause and Extend | 162 | 7.1 | G1 |
| 22 | 7:02.56–7:18.85 | circuit → stage:circuit | Y-Basis Measurement | 100 | 6.1 | G4 |
| 23 | 7:18.85–7:37.27 | equation_build → stage:cards | Why the Order Matters | 155 | 8.4 | G1 |
| 24 | 7:37.27–8:00.20 | pause_question → check->stage:cards | Pause and Predict | 111 | 4.8 | G1 |
| 25 | 8:00.20–8:23.38 | equation_build → stage:cards | Three Settings, Three Coordinates | 186 | 8.0 | G1 |
| 26 | 8:23.38–8:40.96 | bloch → stage:bloch | Plotting the Reconstructed State | 153 | 8.7 | G4 |
| 27 | 8:40.96–9:07.32 | pause_question → check->stage:cards | Pause and Diagnose | 150 | 5.7 | G1 |
| 28 | 9:07.32–9:28.08 | math_formula → stage:mathFormula | From Coordinates to a State | 213 | 10.3 | G1 |
| 29 | 9:28.08–9:44.39 | comparison → stage:cards | Tomography Gets Expensive Fast | 111 | 6.8 | G1 |
| 30 | 9:44.39–10:07.32 | pause_question → check->stage:cards | Pause and Think | 157 | 6.8 | G1 |
| 31 | 10:07.32–10:35.61 | equation_build → stage:cards | What We Learned | 154 | 5.4 | G1 |
| 32 | 10:35.61–10:56.27 | math_formula → stage:mathFormula | Quick Check | 102 | 4.9 | G1 |
| 33 | 10:56.27–11:14.80 | outro → stage:outro |  | 131 | 7.1 | — |

### B7_01 — Multi-Qubit States: Product vs Entangled

- Module B7: Two-Qubit States & Entanglement. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B7_01_masterclass.mp4` (667.6 s, 1920×1080); voice timing `tools/voice/woman/B7_01_woman.cues.json` (last cue + 2 s = 667.6 s; difference -0.00 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B7_01_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 27.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B6_03 B7_01 viewed: no mistakes.
- Frames viewed in this review: s4, s10, s11, s14, s17, s23.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:13.50 | title → stage:title |  | 125 | 9.3 | — |
| 2 | 0:13.50–0:29.21 | comparison → stage:cards | How Much Information Does a State Hold? | 140 | 8.9 | G1 |
| 3 | 0:29.21–0:47.37 | equation_build → stage:cards | By the End of This Class | 164 | 9.0 | G1 |
| 4 | 0:47.37–1:06.04 | matrix → stage:matrixDisplay | Two-Qubit Basis States as Vectors | 216 | 11.6 | G4 |
| 5 | 1:06.04–1:24.92 | equation_build → stage:cards | Labels Are Binary Numbers | 153 | 8.1 | G1 |
| 6 | 1:24.92–1:45.54 | pause_question → check->stage:cards | Pause and Translate | 107 | 5.2 | G1 |
| 7 | 1:45.54–2:03.46 | comparison → stage:cards | Memory to Store Every Amplitude | 173 | 9.7 | G1 |
| 8 | 2:03.46–2:23.04 | equation_build → stage:cards | Why This Matters | 210 | 10.7 | G1 |
| 9 | 2:23.04–2:47.99 | pause_question → check->stage:cards | Pause and Compute | 151 | 6.1 | G1 |
| 10 | 2:47.99–3:07.11 | math_formula → stage:mathFormula | Normalisation over All Bit-Strings | 222 | 11.6 | G1 |
| 11 | 3:07.11–3:24.41 | bar_chart → stage:bars | Worked Example: Uniform Superposition | 164 | 9.5 | — |
| 12 | 3:24.41–3:48.46 | pause_question → check->stage:cards | Pause and Generalise | 146 | 6.1 | G1 |
| 13 | 3:48.46–4:09.86 | math_formula → stage:mathFormula | A Gate on One Qubit of Two | 194 | 9.1 | G1 |
| 14 | 4:09.86–4:24.54 | circuit → stage:circuit | Flipping the Second Qubit | 146 | 9.9 | G4 |
| 15 | 4:24.54–4:50.02 | pause_question → check->stage:cards | Pause and Think | 183 | 7.2 | G1 |
| 16 | 4:50.02–5:08.27 | comparison → stage:cards | Two Ways to Write the Same State | 169 | 9.3 | G1 |
| 17 | 5:08.27–5:34.26 | equation_build → stage:cards | One Experiment, Two Printouts | 230 | 8.8 | G1 |
| 18 | 5:34.26–5:58.91 | pause_question → check->stage:cards | Pause and Debug | 143 | 5.8 | G1 |
| 19 | 5:58.91–6:17.92 | math_formula → stage:mathFormula | Product States | 174 | 9.2 | G1 |
| 20 | 6:17.92–6:35.62 | equation_build → stage:cards | Product States Are Cheap | 150 | 8.5 | G1 |
| 21 | 6:35.62–6:59.89 | pause_question → check->stage:cards | Pause and Predict | 153 | 6.3 | G1 |
| 22 | 6:59.89–7:20.38 | comparison → stage:cards | Product versus Entangled | 189 | 9.2 | G1 |
| 23 | 7:20.38–7:37.20 | measurement → stage:measurement | Measuring (\|00⟩ + \|11⟩)/√2 | 140 | 8.3 | G6 |
| 24 | 7:37.20–8:01.71 | pause_question → check->stage:cards | Pause and Think | 179 | 7.3 | G1 |
| 25 | 8:01.71–8:23.28 | math_formula → stage:mathFormula | A Test for Two Qubits | 167 | 7.7 | G1 |
| 26 | 8:23.28–8:42.28 | comparison → stage:cards | Applying the Test | 188 | 9.9 | G1 |
| 27 | 8:42.28–9:05.43 | pause_question → check->notebook: | Pause and Test | 124 | 5.4 | G5 |
| 28 | 9:05.43–9:26.04 | circuit → stage:circuit | The Bell-State Recipe | 103 | 5.0 | G4 |
| 29 | 9:26.04–9:45.28 | equation_build → stage:cards | Where Entanglement Comes From | 186 | 9.7 | G1 |
| 30 | 9:45.28–10:09.93 | pause_question → check->stage:cards | Pause and Think | 181 | 7.3 | G1 |
| 31 | 10:09.93–10:34.62 | equation_build → stage:cards | What We Learned | 157 | 6.4 | G1 |
| 32 | 10:34.62–10:51.87 | math_formula → stage:mathFormula | Quick Check | 124 | 7.2 | G1 |
| 33 | 10:51.87–11:07.60 | outro → stage:outro |  | 154 | 9.8 | — |

### B7_02 — Bell States & the CHSH Test

- Module B7: Two-Qubit States & Entanglement. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B7_02_masterclass.mp4` (660.63 s, 1920×1080); voice timing `tools/voice/woman/B7_02_woman.cues.json` (last cue + 2 s = 660.64 s; difference -0.01 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B7_02_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: hand-written `scripts/masterclass/B7_02.ts`. Notepad scenes: 23, 26.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B7_02 B8_03 B9_01 viewed: no mistakes (B7_02 s29 lists settings without naming a/a'; S=2.83 holds with a=X, a'=Z). B8_02 viewed: maths ok; s25 two parallel CNOTs (q0-q2, q1-q3) overlap in one column, looks like one gate: drawing fix.
- Frames viewed in this review: s7, s10, s11, s16, s23, s25.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:16.74 | title → stage:title |  | 103 | 6.2 | — |
| 2 | 0:16.74–0:30.68 | comparison → stage:cards | Two Kinds of Correlation | 162 | 11.6 | G1 |
| 3 | 0:30.68–0:50.09 | equation_build → stage:cards | By the End of This Class | 160 | 8.2 | G1 |
| 4 | 0:50.09–1:04.69 | comparison → stage:cards | The Four Bell States | 161 | 11.0 | G1 |
| 5 | 1:04.69–1:25.40 | equation_build → stage:cards | Reading the Names | 204 | 9.9 | G1 |
| 6 | 1:25.40–1:46.86 | pause_question → check->stage:cards | Pause and Predict | 143 | 6.7 | G1 |
| 7 | 1:46.86–2:04.45 | circuit → stage:circuit | Making \|Φ⁻⟩ from \|10⟩ | 126 | 7.2 | G4 |
| 8 | 2:04.45–2:19.85 | comparison → stage:cards | Same Circuit, Four Inputs | 102 | 6.6 | G1 |
| 9 | 2:19.85–2:43.21 | pause_question → check->stage:cards | Pause and Explain | 158 | 6.8 | G1 |
| 10 | 2:43.21–3:07.73 | code_snippet → stage:codeCard | The Bell State in NumPy | 333 | 13.6 | G3 |
| 11 | 3:07.73–3:23.59 | bar_chart → stage:bars | Ideal Bell-State Counts | 114 | 7.2 | — |
| 12 | 3:23.59–3:49.30 | pause_question → check->stage:cards | Pause and Judge | 157 | 6.1 | G1 |
| 13 | 3:49.30–4:09.51 | math_formula → stage:mathFormula | Correlations of \|Φ⁺⟩ | 194 | 9.6 | G1 |
| 14 | 4:09.51–4:25.22 | comparison → stage:cards | Where Classical Coins Fail | 176 | 11.2 | G1 |
| 15 | 4:25.22–4:52.32 | pause_question → check->stage:cards | Pause and Predict | 189 | 7.0 | G1 |
| 16 | 4:52.32–5:07.84 | circuit → stage:circuit | The Bell Measurement | 125 | 8.1 | G4 |
| 17 | 5:07.84–5:22.67 | equation_build → stage:cards | Decoding Table | 96 | 6.5 | G1 |
| 18 | 5:22.67–5:48.16 | pause_question → check->stage:cards | Pause and Connect | 184 | 7.2 | G1 |
| 19 | 5:48.16–6:04.57 | comparison → stage:cards | The Classical Picture | 186 | 11.3 | G1 |
| 20 | 6:04.57–6:24.03 | equation_build → stage:cards | Bell's Theorem (1964) | 234 | 12.0 | G1 |
| 21 | 6:24.03–6:48.83 | pause_question → check->stage:cards | Pause and Clarify | 199 | 8.0 | G1 |
| 22 | 6:48.83–7:09.65 | math_formula → stage:mathFormula | The CHSH Quantity | 211 | 10.1 | G1 |
| 23 | 7:09.65–7:28.49 | equation_build → notebook: | Computing One Correlation | 120 | 6.4 | G5 |
| 24 | 7:28.49–7:51.22 | pause_question → check->stage:cards | Pause and Bound | 134 | 5.9 | G1 |
| 25 | 7:51.22–8:04.65 | bar_chart → stage:bars | How Large Can S Be? | 200 | 14.9 | — |
| 26 | 8:04.65–8:28.74 | equation_build → notebook: | Reaching 2√2 | 165 | 6.8 | G5 |
| 27 | 8:28.74–8:55.49 | pause_question → check->stage:cards | Pause and Interpret | 182 | 6.8 | G1 |
| 28 | 8:55.49–9:15.59 | circuit → stage:circuit | One of the Four CHSH Circuits | 151 | 7.5 | G4 |
| 29 | 9:15.59–9:35.29 | equation_build → stage:cards | The Lab Procedure | 168 | 8.5 | G1 |
| 30 | 9:35.29–10:00.52 | pause_question → check->stage:cards | Pause and Think | 166 | 6.6 | G1 |
| 31 | 10:00.52–10:26.29 | equation_build → stage:cards | What We Learned | 158 | 6.1 | G1 |
| 32 | 10:26.29–10:44.89 | math_formula → stage:mathFormula | Quick Check | 141 | 7.6 | G1 |
| 33 | 10:44.89–11:00.63 | outro → stage:outro |  | 144 | 9.1 | — |

### B7_03 — No-Cloning & Partial Measurement

- Module B7: Two-Qubit States & Entanglement. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B7_03_masterclass.mp4` (631.47 s, 1920×1080); voice timing `tools/voice/woman/B7_03_woman.cues.json` (last cue + 2 s = 631.47 s; difference -0.01 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B7_03_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 22.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B7_03 B8_01 viewed: no mistakes.
- Frames viewed in this review: s7, s11, s17, s20, s22, s28.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:15.16 | title → stage:title |  | 141 | 9.3 | — |
| 2 | 0:15.16–0:28.95 | comparison → stage:cards | Copying Information | 175 | 12.7 | G1 |
| 3 | 0:28.95–0:50.18 | equation_build → stage:cards | By the End of This Class | 179 | 8.4 | G1 |
| 4 | 0:50.18–1:06.74 | math_formula → stage:mathFormula | The No-Cloning Theorem | 174 | 10.5 | G1 |
| 5 | 1:06.74–1:23.34 | equation_build → stage:cards | What Can Be Copied | 159 | 9.6 | G1 |
| 6 | 1:23.34–1:45.04 | pause_question → check->stage:cards | Pause and Predict | 142 | 6.5 | G1 |
| 7 | 1:45.04–2:02.67 | circuit → stage:circuit | CNOT as a Copier | 112 | 6.4 | G4 |
| 8 | 2:02.67–2:19.18 | comparison → stage:cards | Does CNOT Copy? | 127 | 7.7 | G1 |
| 9 | 2:19.18–2:43.86 | pause_question → check->stage:cards | Pause and Explain | 173 | 7.0 | G1 |
| 10 | 2:43.86–3:03.51 | comparison → stage:cards | Linearity versus a True Copy of \|+⟩ | 167 | 8.5 | G1 |
| 11 | 3:03.51–3:22.17 | bar_chart → stage:bars | What a True Copy \|+⟩\|+⟩ Would Give | 165 | 8.8 | — |
| 12 | 3:22.17–3:45.65 | pause_question → check->stage:cards | Pause and Connect | 193 | 8.2 | G1 |
| 13 | 3:45.65–4:02.99 | comparison → stage:cards | Re-Preparing versus Copying | 204 | 11.8 | G1 |
| 14 | 4:02.99–4:18.75 | equation_build → stage:cards | Shots Are Not Copies | 161 | 10.2 | G1 |
| 15 | 4:18.75–4:43.24 | pause_question → check->stage:cards | Pause and Decide | 171 | 7.0 | G1 |
| 16 | 4:43.24–5:03.20 | equation_build → stage:cards | Three Consequences | 202 | 10.1 | G1 |
| 17 | 5:03.20–5:20.09 | comparison → stage:cards | Boosting a Signal over Distance | 226 | 13.4 | G1 |
| 18 | 5:20.09–5:43.62 | pause_question → check->stage:cards | Pause and Think | 209 | 8.9 | G1 |
| 19 | 5:43.62–6:03.53 | math_formula → stage:mathFormula | Measuring Only the First Qubit | 210 | 10.5 | G1 |
| 20 | 6:03.53–6:18.96 | bar_chart → stage:bars | Outcome Probabilities | 150 | 9.7 | — |
| 21 | 6:18.96–6:41.48 | pause_question → check->stage:cards | Pause and Compute | 150 | 6.7 | G1 |
| 22 | 6:41.48–7:01.82 | equation_build → notebook: | Finding the State Left Behind | 182 | 8.9 | G5 |
| 23 | 7:01.82–7:17.34 | comparison → stage:cards | Both Outcomes | 152 | 9.8 | G1 |
| 24 | 7:17.34–7:40.92 | pause_question → check->stage:cards | Pause and Check | 126 | 5.3 | G1 |
| 25 | 7:40.92–7:55.74 | comparison → stage:cards | Measuring Half of \|Φ⁺⟩ | 93 | 6.3 | G1 |
| 26 | 7:55.74–8:15.56 | equation_build → stage:cards | A Resource, Not a Curiosity | 147 | 7.4 | G1 |
| 27 | 8:15.56–8:39.57 | pause_question → check->stage:cards | Pause and Predict | 156 | 6.5 | G1 |
| 28 | 8:39.57–8:51.32 | bar_chart → stage:bars | What Bob Sees on His Own | 158 | 13.4 | — |
| 29 | 8:51.32–9:08.28 | equation_build → stage:cards | No-Signalling | 198 | 11.7 | G1 |
| 30 | 9:08.28–9:28.76 | pause_question → check->stage:cards | Pause and Evaluate | 169 | 8.3 | G1 |
| 31 | 9:28.76–9:55.40 | equation_build → stage:cards | What We Learned | 175 | 6.6 | G1 |
| 32 | 9:55.40–10:11.56 | math_formula → stage:mathFormula | Quick Check | 137 | 8.5 | G1 |
| 33 | 10:11.56–10:31.47 | outro → stage:outro |  | 121 | 6.1 | — |

### B8_01 — CNOT, CZ, SWAP & Controlled Gates

- Module B8: Two-Qubit Gates, Observables & Multi-Qubit States. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B8_01_masterclass.mp4` (664.2 s, 1920×1080); voice timing `tools/voice/woman/B8_01_woman.cues.json` (last cue + 2 s = 664.2 s; difference +0.00 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B8_01_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 20.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B7_03 B8_01 viewed: no mistakes.
- Frames viewed in this review: s4.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:15.33 | title → stage:title |  | 112 | 7.3 | — |
| 2 | 0:15.33–0:32.53 | comparison → stage:cards | One-Qubit versus Two-Qubit Gates | 225 | 13.1 | G1 |
| 3 | 0:32.53–0:50.67 | equation_build → stage:cards | By the End of This Class | 144 | 7.9 | G1 |
| 4 | 0:50.67–1:15.33 | matrix → stage:matrixDisplay | The CNOT Matrix | 182 | 7.4 | G4 |
| 5 | 1:15.33–1:30.23 | equation_build → stage:cards | The Truth Table | 96 | 6.4 | G1 |
| 6 | 1:30.23–1:55.87 | pause_question → check->stage:cards | Pause and Apply | 146 | 5.7 | G1 |
| 7 | 1:55.87–2:15.71 | math_formula → stage:mathFormula | CNOT as a Reversible XOR | 181 | 9.1 | G1 |
| 8 | 2:15.71–2:34.21 | equation_build → stage:cards | Applying CNOT Twice | 129 | 7.0 | G1 |
| 9 | 2:34.21–3:00.09 | pause_question → check->stage:cards | Pause and Design | 163 | 6.3 | G1 |
| 10 | 3:00.09–3:21.56 | circuit → stage:circuit | A Three-Qubit GHZ State | 125 | 5.8 | G4 |
| 11 | 3:21.56–3:42.39 | equation_build → stage:cards | Why the Branches Become Correlated | 190 | 9.1 | G1 |
| 12 | 3:42.39–4:04.74 | pause_question → check->stage:cards | Pause and Predict | 142 | 6.4 | G1 |
| 13 | 4:04.74–4:20.23 | comparison → stage:cards | Where the Error Comes From | 134 | 8.7 | G1 |
| 14 | 4:20.23–4:41.78 | equation_build → stage:cards | CNOT on Real Devices | 187 | 8.7 | G1 |
| 15 | 4:41.78–5:09.92 | pause_question → check->stage:cards | Pause and Estimate | 167 | 5.9 | G1 |
| 16 | 5:09.92–5:30.22 | matrix → stage:matrixDisplay | Controlled-Z | 159 | 7.8 | G4 |
| 17 | 5:30.22–5:46.48 | circuit → stage:circuit | CZ from a CNOT | 84 | 5.2 | G4 |
| 18 | 5:46.48–6:10.87 | pause_question → check->stage:cards | Pause and Predict | 133 | 5.5 | G1 |
| 19 | 6:10.87–6:26.01 | circuit → stage:circuit | SWAP from Three CNOTs | 93 | 6.1 | G4 |
| 20 | 6:26.01–6:45.37 | equation_build → notebook: | Tracing \|01⟩ through the Three CNOTs | 174 | 9.0 | G5 |
| 21 | 6:45.37–7:09.14 | pause_question → check->stage:cards | Pause and Think | 171 | 7.2 | G1 |
| 22 | 7:09.14–7:32.27 | equation_build → stage:cards | Controlled Versions of Familiar Gates | 252 | 10.9 | G1 |
| 23 | 7:32.27–7:51.15 | comparison → stage:cards | Controlled-U in General | 161 | 8.5 | G1 |
| 24 | 7:51.15–8:16.45 | pause_question → check->stage:cards | Pause and Connect | 173 | 6.8 | G1 |
| 25 | 8:16.45–8:33.68 | math_formula → stage:mathFormula | Controlled-Phase | 166 | 9.6 | G1 |
| 26 | 8:33.68–8:51.31 | comparison → stage:cards | Special Angles | 93 | 5.3 | G1 |
| 27 | 8:51.31–9:15.00 | pause_question → check->stage:cards | Pause and Think | 184 | 7.8 | G1 |
| 28 | 9:15.00–9:32.69 | bar_chart → stage:bars | Two-Qubit Cost in CNOTs | 129 | 7.3 | — |
| 29 | 9:32.69–9:49.46 | equation_build → stage:cards | Worked Example | 131 | 7.8 | G1 |
| 30 | 9:49.46–10:09.72 | pause_question → check->stage:cards | Pause and Improve | 150 | 7.4 | G1 |
| 31 | 10:09.72–10:31.10 | equation_build → stage:cards | What We Learned | 145 | 6.8 | G1 |
| 32 | 10:31.10–10:48.35 | math_formula → stage:mathFormula | Quick Check | 122 | 7.1 | G1 |
| 33 | 10:48.35–11:04.20 | outro → stage:outro |  | 127 | 8.0 | — |

### B8_02 — Observables, Expectation Values & GHZ/W States

- Module B8: Two-Qubit Gates, Observables & Multi-Qubit States. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B8_02_masterclass.mp4` (733.2 s, 1920×1080); voice timing `tools/voice/woman/B8_02_woman.cues.json` (last cue + 2 s = 733.21 s; difference -0.01 s).
- Rendered from `_render_v23`; scene source `_render_v23/lectures_workspace/notepad/B8_02_scenes.json` (36 scenes), **differs from `lectures_workspace/notepad`** (see section 2.4). Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 14.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B7_02 B8_03 B9_01 viewed: no mistakes (B7_02 s29 lists settings without naming a/a'; S=2.83 holds with a=X, a'=Z). B8_02 viewed: maths ok; s25 two parallel CNOTs (q0-q2, q1-q3) overlap in one column, looks like one gate: drawing fix.
  - B8_02 s25 and B12_03 s7: parallel gates given separate lanes in v23 (both redone from v23; B12_03 claimed so the batch skips it).
  - v23: p-hat placed over the letter (B2_02), raised powers in the small caption (B4_03 B6_03), equal bars 1/3 (B8_02 s29); test pictures viewed ok. User 2026-12-16: resolve any issues inside the videos.
  - REDO viewed 18:41: B8_02 s25 s29, B2_02 s17 s22 s23 s31: corrections present and right. QA OK for both.
- Frames viewed in this review: s8, s13, s14, s20, s22, s25.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:16.24 | title → stage:title |  | 127 | 7.8 | — |
| 2 | 0:16.24–0:30.65 | comparison → stage:cards | One Shot versus Many | 137 | 9.5 | G1 |
| 3 | 0:30.65–0:50.28 | equation_build → stage:cards | By the End of This Class | 177 | 9.0 | G1 |
| 4 | 0:50.28–1:10.19 | comparison → stage:cards | Observables and Their Outcomes | 160 | 8.0 | G1 |
| 5 | 1:10.19–1:29.31 | equation_build → stage:cards | The Rules | 224 | 11.7 | G1 |
| 6 | 1:29.31–1:53.59 | pause_question → check->stage:cards | Pause and Think | 166 | 6.8 | G1 |
| 7 | 1:53.59–2:07.14 | math_formula → stage:mathFormula | The Z Expectation Value | 163 | 12.0 | G1 |
| 8 | 2:07.14–2:24.46 | bar_chart → stage:bars | Worked Example | 114 | 6.6 | — |
| 9 | 2:24.46–2:49.88 | pause_question → check->stage:cards | Pause and Estimate | 160 | 6.3 | G1 |
| 10 | 2:49.88–3:09.94 | math_formula → stage:mathFormula | Expectation from the State | 195 | 9.7 | G1 |
| 11 | 3:09.94–3:28.89 | equation_build → stage:cards | Worked Example | 113 | 6.0 | G1 |
| 12 | 3:28.89–3:53.31 | pause_question → check->stage:cards | Pause and Interpret | 169 | 6.9 | G1 |
| 13 | 3:53.31–4:13.01 | bar_chart → stage:bars | Counts for a Two-Qubit State | 139 | 7.1 | — |
| 14 | 4:13.01–4:32.42 | equation_build → notebook: | Computing ⟨Z⊗Z⟩ | 162 | 8.3 | G5 |
| 15 | 4:32.42–4:56.09 | pause_question → check->stage:cards | Pause and Interpret | 165 | 7.0 | G1 |
| 16 | 4:56.09–5:13.26 | comparison → stage:cards | Correlations of \|Φ⁺⟩ = (\|00⟩ + \|11⟩)/√2 | 184 | 10.7 | G1 |
| 17 | 5:13.26–5:28.78 | equation_build → stage:cards | Why Correlations Matter | 174 | 11.2 | G1 |
| 18 | 5:28.78–5:50.49 | pause_question → check->stage:cards | Pause and Predict | 139 | 6.4 | G1 |
| 19 | 5:50.49–6:12.20 | math_formula → stage:mathFormula | A Hamiltonian as a Pauli Sum | 184 | 8.5 | G1 |
| 20 | 6:12.20–6:40.18 | code_snippet → stage:codeCard | Computing ⟨H⟩ in NumPy | 353 | 12.6 | G3 |
| 21 | 6:40.18–7:10.84 | pause_question → check->stage:cards | Pause and Compute | 112 | 3.7 | G1 |
| 22 | 7:10.84–7:27.66 | measurement → stage:measurement | Measuring a Three-Qubit GHZ State | 116 | 6.9 | G6 |
| 23 | 7:27.66–7:46.35 | equation_build → stage:cards | GHZ States | 154 | 8.2 | G1 |
| 24 | 7:46.35–8:10.09 | pause_question → check->stage:cards | Pause and Think | 167 | 7.0 | G1 |
| 25 | 8:10.09–8:30.75 | circuit → stage:circuit | A Tree-Shaped GHZ Circuit | 138 | 6.7 | G4 |
| 26 | 8:30.75–8:46.94 | comparison → stage:cards | Chain versus Tree | 144 | 8.9 | G1 |
| 27 | 8:46.94–9:10.73 | pause_question → check->stage:cards | Pause and Compute | 153 | 6.4 | G1 |
| 28 | 9:10.73–9:32.06 | math_formula → stage:mathFormula | The W State | 180 | 8.4 | G1 |
| 29 | 9:32.06–9:45.25 | bar_chart → stage:bars | Measuring W₃ | 112 | 8.5 | — |
| 30 | 9:45.25–10:07.13 | pause_question → check->stage:cards | Pause and Predict | 142 | 6.5 | G1 |
| 31 | 10:07.13–10:24.56 | comparison → stage:cards | Measure Qubit 0 and Get 0 | 146 | 8.4 | G1 |
| 32 | 10:24.56–10:44.24 | equation_build → stage:cards | Two Different Kinds of Entanglement | 220 | 11.2 | G1 |
| 33 | 10:44.24–11:11.20 | pause_question → check->stage:cards | Pause and Choose | 166 | 6.2 | G1 |
| 34 | 11:11.20–11:37.67 | equation_build → stage:cards | What We Learned | 146 | 5.5 | G1 |
| 35 | 11:37.67–11:57.94 | math_formula → stage:mathFormula | Quick Check | 133 | 6.6 | G1 |
| 36 | 11:57.94–12:13.20 | outro → stage:outro |  | 116 | 7.6 | — |

### B8_03 — Toffoli Gates & Phase Kickback

- Module B8: Two-Qubit Gates, Observables & Multi-Qubit States. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B8_03_masterclass.mp4` (667.5 s, 1920×1080); voice timing `tools/voice/woman/B8_03_woman.cues.json` (last cue + 2 s = 667.49 s; difference +0.01 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B8_03_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: hand-written `scripts/masterclass/B8_03.ts`. Notepad scenes: 23.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B7_02 B8_03 B9_01 viewed: no mistakes (B7_02 s29 lists settings without naming a/a'; S=2.83 holds with a=X, a'=Z). B8_02 viewed: maths ok; s25 two parallel CNOTs (q0-q2, q1-q3) overlap in one column, looks like one gate: drawing fix.
- Frames viewed in this review: s10, s13, s22, s23, s25, s26.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:15.45 | title → stage:title |  | 134 | 8.7 | — |
| 2 | 0:15.45–0:40.54 | comparison → stage:cards | Two Ideas for Today | 194 | 7.7 | G1 |
| 3 | 0:40.54–0:57.58 | equation_build → stage:cards | By the End of This Class | 143 | 8.4 | G1 |
| 4 | 0:57.58–1:17.42 | comparison → stage:cards | Toffoli Truth Table | 150 | 7.6 | G1 |
| 5 | 1:17.42–1:35.80 | equation_build → stage:cards | Toffoli Properties | 200 | 10.9 | G1 |
| 6 | 1:35.80–2:04.99 | pause_question → check->stage:cards | Pause and Apply | 157 | 5.4 | G1 |
| 7 | 2:04.99–2:22.98 | math_formula → stage:mathFormula | A Reversible AND | 180 | 10.0 | G1 |
| 8 | 2:22.98–2:37.11 | equation_build → stage:cards | Worked Examples | 151 | 10.7 | G1 |
| 9 | 2:37.11–3:05.61 | pause_question → check->stage:cards | Pause and Build | 155 | 5.4 | G1 |
| 10 | 3:05.61–3:22.55 | bar_chart → stage:bars | Inside One Toffoli | 164 | 9.7 | — |
| 11 | 3:22.55–3:39.27 | equation_build → stage:cards | Why That Is Expensive | 183 | 10.9 | G1 |
| 12 | 3:39.27–4:04.98 | pause_question → check->stage:cards | Pause and Compute | 143 | 5.6 | G1 |
| 13 | 4:04.98–4:30.44 | equation_build → stage:cards | Toffoli and Multi-Controlled X | 246 | 9.7 | G1 |
| 14 | 4:30.44–4:43.89 | comparison → stage:cards | Decomposing Multi-Controlled Gates | 145 | 10.8 | G1 |
| 15 | 4:43.89–5:09.18 | pause_question → check->stage:cards | Pause and Advise | 161 | 6.4 | G1 |
| 16 | 5:09.18–5:29.95 | math_formula → stage:mathFormula | Eigenstates: Only a Phase Changes | 204 | 9.8 | G1 |
| 17 | 5:29.95–5:45.43 | equation_build → stage:cards | Familiar Eigenstates | 125 | 8.1 | G1 |
| 18 | 5:45.43–6:08.67 | pause_question → check->stage:cards | Pause and Test | 138 | 5.9 | G1 |
| 19 | 6:08.67–6:29.20 | math_formula → stage:mathFormula | Where the Phase Goes | 232 | 11.3 | G1 |
| 20 | 6:29.20–6:46.09 | equation_build → stage:cards | Why the Phase Can Move | 206 | 12.2 | G1 |
| 21 | 6:46.09–7:10.29 | pause_question → check->stage:cards | Pause and Predict | 160 | 6.6 | G1 |
| 22 | 7:10.29–7:29.87 | circuit → stage:circuit | CNOT with Target \|−⟩ | 123 | 6.3 | G4 |
| 23 | 7:29.87–7:51.30 | equation_build → notebook: | Why the Control Flips | 164 | 7.7 | G5 |
| 24 | 7:51.30–8:14.25 | pause_question → check->stage:cards | Pause and Reflect | 170 | 7.4 | G1 |
| 25 | 8:14.25–8:27.03 | comparison → stage:cards | Reading a Phase with H | 164 | 12.8 | G1 |
| 26 | 8:27.03–8:43.46 | measurement → stage:measurement | Measuring the Control | 119 | 7.2 | G6 |
| 27 | 8:43.46–9:06.30 | pause_question → check->stage:cards | Pause and Think | 161 | 7.0 | G1 |
| 28 | 9:06.30–9:23.81 | equation_build → stage:cards | Algorithms Built on Kickback | 135 | 7.7 | G1 |
| 29 | 9:23.81–9:39.18 | comparison → stage:cards | Two Ways to Read the Answer | 161 | 10.5 | G1 |
| 30 | 9:39.18–10:04.01 | pause_question → check->stage:cards | Pause and Predict | 187 | 7.5 | G1 |
| 31 | 10:04.01–10:28.00 | equation_build → stage:cards | What We Learned | 177 | 7.4 | G1 |
| 32 | 10:28.00–10:47.77 | math_formula → stage:mathFormula | Quick Check | 124 | 6.3 | G1 |
| 33 | 10:47.77–11:07.50 | outro → stage:outro |  | 138 | 7.0 | — |

### B9_01 — The Circuit Model & Universal Gate Sets

- Module B9: Universal Gates & the Quantum Circuit Model. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B9_01_masterclass.mp4` (670.97 s, 1920×1080); voice timing `tools/voice/woman/B9_01_woman.cues.json` (last cue + 2 s = 670.98 s; difference -0.02 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B9_01_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: hand-written `scripts/masterclass/B9_01.ts`. Notepad scenes: 14.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B7_02 B8_03 B9_01 viewed: no mistakes (B7_02 s29 lists settings without naming a/a'; S=2.83 holds with a=X, a'=Z). B8_02 viewed: maths ok; s25 two parallel CNOTs (q0-q2, q1-q3) overlap in one column, looks like one gate: drawing fix.
- Frames viewed in this review: s16.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:13.45 | title → stage:title |  | 139 | 10.3 | — |
| 2 | 0:13.45–0:31.11 | comparison → stage:cards | Two Questions for Today | 181 | 10.2 | G1 |
| 3 | 0:31.11–0:50.28 | equation_build → stage:cards | By the End of This Class | 158 | 8.2 | G1 |
| 4 | 0:50.28–1:10.43 | circuit → stage:circuit | Reading a Circuit | 114 | 5.7 | G4 |
| 5 | 1:10.43–1:24.13 | equation_build → stage:cards | Three Reading Rules | 153 | 11.2 | G1 |
| 6 | 1:24.13–1:49.07 | pause_question → check->stage:cards | Pause and Count | 132 | 5.3 | G1 |
| 7 | 1:49.07–2:03.13 | circuit → stage:circuit | Controlled Gates on a Diagram | 119 | 8.5 | G4 |
| 8 | 2:03.13–2:18.24 | comparison → stage:cards | Symbol Dictionary | 138 | 9.1 | G1 |
| 9 | 2:18.24–2:44.38 | pause_question → check->stage:cards | Pause and Read | 137 | 5.2 | G1 |
| 10 | 2:44.38–2:59.40 | circuit → stage:circuit | Measurement on a Diagram | 145 | 9.7 | G4 |
| 11 | 2:59.40–3:13.91 | equation_build → stage:cards | Measurement Conventions | 178 | 12.3 | G1 |
| 12 | 3:13.91–3:39.53 | pause_question → check->stage:cards | Pause and Check | 188 | 7.3 | G1 |
| 13 | 3:39.53–4:00.19 | math_formula → stage:mathFormula | The Bell Circuit as One Matrix | 228 | 11.0 | G1 |
| 14 | 4:00.19–4:17.32 | equation_build → notebook: | Worked Example: U\|00⟩ | 155 | 9.0 | G5 |
| 15 | 4:17.32–4:43.15 | pause_question → check->stage:cards | Pause and Order | 135 | 5.2 | G1 |
| 16 | 4:43.15–5:06.69 | code_snippet → stage:codeCard | The Same Circuit as a Matrix, in NumPy | 436 | 18.5 | G3 R1 T1 |
| 17 | 5:06.69–5:28.06 | equation_build → stage:cards | How Simulators Really Work | 198 | 9.3 | G1 |
| 18 | 5:28.06–5:51.90 | pause_question → check->stage:cards | Pause and Predict | 147 | 6.2 | G1 |
| 19 | 5:51.90–6:10.47 | math_formula → stage:mathFormula | Universality | 198 | 10.7 | G1 |
| 20 | 6:10.47–6:28.44 | equation_build → stage:cards | Why Approximation Is Enough | 211 | 11.7 | G1 |
| 21 | 6:28.44–6:52.19 | pause_question → check->stage:cards | Pause and Think | 203 | 8.5 | G1 |
| 22 | 6:52.19–7:11.86 | comparison → stage:cards | Clifford versus Clifford + T | 173 | 8.8 | G1 |
| 23 | 7:11.86–7:34.58 | equation_build → stage:cards | Common Universal Sets | 151 | 6.6 | G1 |
| 24 | 7:34.58–7:58.68 | pause_question → check->stage:cards | Pause and Classify | 169 | 7.0 | G1 |
| 25 | 7:58.68–8:13.34 | comparison → stage:cards | Looks Quantum, Simulates Classically | 177 | 12.1 | G1 |
| 26 | 8:13.34–8:33.30 | equation_build → stage:cards | The Gottesman–Knill Theorem | 185 | 9.3 | G1 |
| 27 | 8:33.30–9:00.16 | pause_question → check->stage:cards | Pause and Evaluate | 163 | 6.1 | G1 |
| 28 | 9:00.16–9:23.20 | math_formula → stage:mathFormula | Cost of Approximating a Rotation | 245 | 10.6 | G1 |
| 29 | 9:23.20–9:38.14 | bar_chart → stage:bars | T Gates for One Rz(θ) | 178 | 11.9 | — |
| 30 | 9:38.14–10:02.94 | pause_question → check->stage:cards | Pause and Compute | 184 | 7.4 | G1 |
| 31 | 10:02.94–10:30.32 | equation_build → stage:cards | What We Learned | 168 | 6.1 | G1 |
| 32 | 10:30.32–10:54.34 | math_formula → stage:mathFormula | Quick Check | 134 | 5.6 | G1 |
| 33 | 10:54.34–11:10.97 | outro → stage:outro |  | 154 | 9.3 | — |

### B9_02 — Circuit Cost & Dynamic Circuits

- Module B9: Universal Gates & the Quantum Circuit Model. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B9_02_masterclass.mp4` (645.53 s, 1920×1080); voice timing `tools/voice/woman/B9_02_woman.cues.json` (last cue + 2 s = 645.52 s; difference +0.02 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B9_02_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: none.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B9_02 B9_03 viewed: no mistakes.
- Frames viewed in this review: s7, s11, s19, s22, s25, s28.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:15.33 | title → stage:title |  | 117 | 7.6 | — |
| 2 | 0:15.33–0:32.57 | comparison → stage:cards | Two Topics for Today | 185 | 10.7 | G1 |
| 3 | 0:32.57–0:50.76 | equation_build → stage:cards | By the End of This Class | 168 | 9.2 | G1 |
| 4 | 0:50.76–1:03.80 | comparison → stage:cards | What Counts toward Width | 141 | 10.8 | G1 |
| 5 | 1:03.80–1:16.97 | equation_build → stage:cards | Worked Example | 122 | 9.3 | G1 |
| 6 | 1:16.97–1:43.12 | pause_question → check->stage:cards | Pause and Trade Off | 127 | 4.9 | G1 |
| 7 | 1:43.12–1:56.43 | circuit → stage:circuit | Counting Layers | 69 | 5.2 | G4 |
| 8 | 1:56.43–2:17.42 | equation_build → stage:cards | Depth | 163 | 7.8 | G1 |
| 9 | 2:17.42–2:40.47 | pause_question → check->stage:cards | Pause and Think | 166 | 7.2 | G1 |
| 10 | 2:40.47–3:06.39 | equation_build → stage:cards | Reading Off the Metrics | 229 | 8.8 | G1 |
| 11 | 3:06.39–3:23.81 | bar_chart → stage:bars | Where the Cost Lies | 112 | 6.4 | — |
| 12 | 3:23.81–3:46.81 | pause_question → check->stage:cards | Pause and Choose | 170 | 7.4 | G1 |
| 13 | 3:46.81–4:06.02 | math_formula → stage:mathFormula | A Rough Success Estimate | 203 | 10.6 | G1 |
| 14 | 4:06.02–4:25.60 | comparison → stage:cards | 50 Two-Qubit Gates | 113 | 5.8 | G1 |
| 15 | 4:25.60–4:53.86 | pause_question → check->stage:cards | Pause and Interpret | 153 | 5.4 | G1 |
| 16 | 4:53.86–5:09.88 | comparison → stage:cards | Static versus Dynamic Circuits | 186 | 11.6 | G1 |
| 17 | 5:09.88–5:32.82 | equation_build → stage:cards | Where Dynamic Circuits Are Needed | 220 | 9.6 | G1 |
| 18 | 5:32.82–5:54.98 | pause_question → check->stage:cards | Pause and Predict | 168 | 7.6 | G1 |
| 19 | 5:54.98–6:11.51 | circuit → stage:circuit | Measuring One Qubit Early | 112 | 6.8 | G4 |
| 20 | 6:11.51–6:27.34 | equation_build → stage:cards | Mid-Circuit Measurement | 167 | 10.5 | G1 |
| 21 | 6:27.34–6:52.02 | pause_question → check->stage:cards | Pause and Predict | 141 | 5.7 | G1 |
| 22 | 6:52.02–7:12.70 | code_snippet → stage:codeCard | Feed-Forward, Step by Step | 255 | 12.3 | G3 |
| 23 | 7:12.70–7:29.50 | equation_build → stage:cards | Classical Feed-Forward | 167 | 9.9 | G1 |
| 24 | 7:29.50–7:51.80 | pause_question → check->stage:cards | Pause and Think | 185 | 8.3 | G1 |
| 25 | 7:51.80–8:08.93 | code_snippet → stage:codeCard | Measure, Reset, Reuse | 222 | 13.0 | G3 |
| 26 | 8:08.93–8:24.62 | comparison → stage:cards | Without and With Reuse | 153 | 9.8 | G1 |
| 27 | 8:24.62–8:46.82 | pause_question → check->stage:cards | Pause and Connect | 163 | 7.3 | G1 |
| 28 | 8:46.82–9:04.34 | circuit → stage:circuit | Deferring the Measurement | 155 | 8.8 | G4 |
| 29 | 9:04.34–9:21.39 | comparison → stage:cards | Dynamic versus Deferred | 208 | 12.2 | G1 |
| 30 | 9:21.39–9:45.09 | pause_question → check->stage:cards | Pause and Weigh | 169 | 7.1 | G1 |
| 31 | 9:45.09–10:10.19 | equation_build → stage:cards | What We Learned | 150 | 6.0 | G1 |
| 32 | 10:10.19–10:28.06 | math_formula → stage:mathFormula | Quick Check | 76 | 4.3 | G1 |
| 33 | 10:28.06–10:45.53 | outro → stage:outro |  | 156 | 8.9 | — |

### B9_03 — Adiabatic Computing, Parallelism & Interference

- Module B9: Universal Gates & the Quantum Circuit Model. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B9_03_masterclass.mp4` (676.93 s, 1920×1080); voice timing `tools/voice/woman/B9_03_woman.cues.json` (last cue + 2 s = 676.94 s; difference -0.01 s).
- Rendered from `_render_v23`; scene source `_render_v23/lectures_workspace/notepad/B9_03_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: hand-written `scripts/masterclass/B9_03.ts`. Notepad scenes: none.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B9_02 B9_03 viewed: no mistakes.
  - PRE-CHECK 12-16 (end-of-scene pictures from _render_v23, before rendering): B11_02, B11_03, B12_04 no mistakes. B12_01, B12_02, B12_03, B9_03: maths right, notation fixed in v23 (U with lowered f; ⊗n fully raised). B12_01 s22 said "normalised" over an expression without 1/√2: now "(common factor 1/√2 left out)". 11 test pictures viewed ok (precheck/notation_fix.png). B12_01, B12_02 claimed: rendered only by the redo; B9_03 added to the redo.
  - REDO viewed 19:04: B9_03 s14 s19 corrections present and right. QA OK. ALL 38 FINAL; PENDRIVE_38_QUANTUM = byte-identical to the final renders (checked 19:04).
- Frames viewed in this review: s2, s5, s10, s12, s22, s28.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:15.52 | title → stage:title |  | 127 | 8.2 | — |
| 2 | 0:15.52–0:32.45 | comparison → stage:cards | Two Models of Quantum Computing | 185 | 10.9 | G1 |
| 3 | 0:32.45–0:52.66 | equation_build → stage:cards | By the End of This Class | 180 | 8.9 | G1 |
| 4 | 0:52.66–1:13.34 | equation_build → stage:cards | From Costs to Energies | 202 | 9.8 | G1 |
| 5 | 1:13.34–1:29.77 | comparison → stage:cards | Two Ways to Think | 219 | 13.3 | G1 |
| 6 | 1:29.77–1:53.22 | pause_question → check->stage:cards | Pause and Translate | 163 | 7.0 | G1 |
| 7 | 1:53.22–2:13.62 | math_formula → stage:mathFormula | The Ising Hamiltonian | 185 | 9.1 | G1 |
| 8 | 2:13.62–2:27.96 | comparison → stage:cards | Reading the Sign of J | 129 | 9.0 | G1 |
| 9 | 2:27.96–2:52.54 | pause_question → check->stage:cards | Pause and Connect | 150 | 6.1 | G1 |
| 10 | 2:52.54–3:12.22 | comparison → stage:levels | Energies of H = Z₁Z₂ | 164 | 8.3 | — |
| 11 | 3:12.22–3:27.31 | equation_build → stage:cards | What the Ground States Mean | 166 | 11.0 | G1 |
| 12 | 3:27.31–3:54.12 | pause_question → check->stage:cards | Pause and Predict | 132 | 4.9 | G1 |
| 13 | 3:54.12–4:17.71 | math_formula → stage:mathFormula | Interpolating Slowly | 193 | 8.2 | G1 |
| 14 | 4:17.71–4:35.89 | equation_build → stage:cards | The Adiabatic Run | 141 | 7.8 | G1 |
| 15 | 4:35.89–4:58.37 | pause_question → check->stage:cards | Pause and Predict | 181 | 8.1 | G1 |
| 16 | 4:58.37–5:17.99 | math_formula → stage:mathFormula | How Slow Is Slow Enough? | 210 | 10.7 | G1 |
| 17 | 5:17.99–5:33.89 | comparison → stage:gapPair | Gap and Run Time | 156 | 9.8 | — |
| 18 | 5:33.89–5:59.01 | pause_question → check->stage:cards | Pause and Compute | 143 | 5.7 | G1 |
| 19 | 5:59.01–6:21.18 | math_formula → stage:mathFormula | Quantum Parallelism | 210 | 9.5 | G1 |
| 20 | 6:21.18–6:39.91 | equation_build → stage:cards | Worked Example | 127 | 6.8 | G1 |
| 21 | 6:39.91–7:02.19 | pause_question → check->stage:cards | Pause and Think | 169 | 7.6 | G1 |
| 22 | 7:02.19–7:19.39 | measurement → stage:measurement | Measuring Directly | 161 | 9.4 | G6 |
| 23 | 7:19.39–7:39.81 | equation_build → stage:cards | Why Parallelism Alone Fails | 202 | 9.9 | G1 |
| 24 | 7:39.81–8:06.15 | pause_question → check->stage:cards | Pause and Evaluate | 201 | 7.6 | G1 |
| 25 | 8:06.15–8:22.20 | comparison → stage:cards | Asking the Right Question | 197 | 12.3 | G1 |
| 26 | 8:22.20–8:42.13 | equation_build → stage:cards | Global Properties in Famous Algorithms | 202 | 10.1 | G1 |
| 27 | 8:42.13–9:06.96 | pause_question → check->stage:cards | Pause and Design | 186 | 7.5 | G1 |
| 28 | 9:06.96–9:27.93 | equation_build → stage:cards | An Algorithm Is an Interference Experiment | 222 | 10.6 | G1 |
| 29 | 9:27.93–9:44.69 | comparison → stage:cards | The Myth and the Model | 174 | 10.4 | G1 |
| 30 | 9:44.69–10:08.75 | pause_question → check->stage:cards | Pause and Evaluate | 168 | 7.0 | G1 |
| 31 | 10:08.75–10:32.89 | equation_build → stage:cards | What We Learned | 162 | 6.7 | G1 |
| 32 | 10:32.89–10:58.62 | math_formula → stage:mathFormula | Quick Check | 139 | 5.4 | G1 |
| 33 | 10:58.62–11:16.93 | outro → stage:outro |  | 105 | 5.7 | — |

### B10_01 — Setting Up and Building Circuits in Qiskit

- Module B10: Quantum Programming with Qiskit & Cloud Platforms. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B10_01_masterclass.mp4` (607.97 s, 1920×1080); voice timing `tools/voice/woman/B10_01_woman.cues.json` (last cue + 2 s = 607.97 s; difference -0.01 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B10_01_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: none.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B10_01: no mistakes (QA OK). Note: s13 'git push' needs an online repository connected first (not said on screen); left as is.
- Frames viewed in this review: s2, s3, s20, s24, s25, s26.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:15.09 | title → stage:title |  | 118 | 7.8 | — |
| 2 | 0:15.09–0:31.18 | comparison → stage:cards | Two Ways to Get Started | 181 | 11.2 | G1 |
| 3 | 0:31.18–0:49.01 | equation_build → stage:cards | By the End of This Class | 151 | 8.5 | G1 |
| 4 | 0:49.01–1:04.10 | code_snippet → stage:codeCard | Creating a Virtual Environment | 213 | 14.1 | G3 |
| 5 | 1:04.10–1:18.78 | equation_build → stage:cards | Why Isolate Each Project? | 169 | 11.5 | G1 |
| 6 | 1:18.78–1:44.39 | pause_question → check->stage:cards | Pause and Diagnose | 186 | 7.3 | G1 |
| 7 | 1:44.39–1:56.60 | code_snippet → stage:codeCard | Installing the Quantum Stack | 232 | 19.0 | G3 R1 |
| 8 | 1:56.60–2:13.32 | comparison → stage:cards | Local versus Colab Installs | 165 | 9.9 | G1 |
| 9 | 2:13.32–2:38.55 | pause_question → check->stage:cards | Pause and Think | 186 | 7.4 | G1 |
| 10 | 2:38.55–2:52.94 | code_snippet → stage:codeCard | Pinning Exact Versions | 185 | 12.9 | G3 |
| 11 | 2:52.94–3:08.89 | equation_build → stage:cards | Reproducibility | 159 | 10.0 | G1 |
| 12 | 3:08.89–3:35.16 | pause_question → check->stage:cards | Pause and Predict | 203 | 7.7 | G1 |
| 13 | 3:35.16–3:52.07 | code_snippet → stage:codeCard | Saving and Sharing with Git | 149 | 8.8 | G3 |
| 14 | 3:52.07–4:06.22 | equation_build → stage:cards | Good Repository Habits | 184 | 13.0 | G1 |
| 15 | 4:06.22–4:27.40 | pause_question → check->stage:cards | Pause and Choose | 150 | 7.1 | G1 |
| 16 | 4:27.40–4:41.45 | code_snippet → stage:codeCard | Creating a Circuit | 220 | 15.7 | G3 R1 |
| 17 | 4:41.45–5:00.21 | equation_build → stage:cards | QuantumCircuit(n, m) | 167 | 8.9 | G1 |
| 18 | 5:00.21–5:24.13 | pause_question → check->stage:cards | Pause and Spot the Bug | 149 | 6.2 | G1 |
| 19 | 5:24.13–5:47.28 | code_snippet → stage:codeCard | Adding Gates and Measurements | 181 | 7.8 | G3 |
| 20 | 5:47.28–6:04.65 | circuit → stage:circuit | The Circuit We Just Built | 117 | 6.7 | G4 |
| 21 | 6:04.65–6:27.60 | pause_question → check->stage:cards | Pause and Predict | 180 | 7.8 | G1 |
| 22 | 6:27.60–6:39.71 | code_snippet → stage:codeCard | Drawing a Circuit | 150 | 12.4 | G3 |
| 23 | 6:39.71–6:55.35 | comparison → stage:cards | Mistakes a Drawing Catches | 189 | 12.1 | G1 |
| 24 | 6:55.35–7:22.10 | pause_question → check->stage:cards | Pause and Fix | 155 | 5.8 | G1 |
| 25 | 7:22.10–7:39.18 | code_snippet → stage:codeCard | Exact Amplitudes with Statevector | 345 | 20.2 | G3 R1 |
| 26 | 7:39.18–7:55.73 | bar_chart → stage:bars | Exact, Not Sampled | 140 | 8.5 | — |
| 27 | 7:55.73–8:19.02 | pause_question → check->stage:cards | Pause and Think | 194 | 8.3 | G1 |
| 28 | 8:19.02–8:37.30 | equation_build → stage:cards | A Reliable Lab Workflow | 207 | 11.3 | G1 |
| 29 | 8:37.30–8:51.31 | comparison → stage:cards | Statevector versus Counts | 149 | 10.6 | G1 |
| 30 | 8:51.31–9:14.07 | pause_question → check->stage:cards | Pause and Debug | 149 | 6.5 | G1 |
| 31 | 9:14.07–9:35.35 | equation_build → stage:cards | What We Learned | 177 | 8.3 | G1 |
| 32 | 9:35.35–9:53.23 | math_formula → stage:mathFormula | Quick Check | 123 | 6.9 | G1 |
| 33 | 9:53.23–10:07.97 | outro → stage:outro |  | 127 | 8.6 | — |

### B10_02 — Simulators & Real Cloud Hardware

- Module B10: Quantum Programming with Qiskit & Cloud Platforms. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B10_02_masterclass.mp4` (626.8 s, 1920×1080); voice timing `tools/voice/woman/B10_02_woman.cues.json` (last cue + 2 s = 626.8 s; difference -0.00 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B10_02_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: none.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B10_02, B11_01: no mistakes (QA OK).
- Frames viewed in this review: s7.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:13.50 | title → stage:title |  | 124 | 9.2 | — |
| 2 | 0:13.50–0:30.17 | comparison → stage:cards | Simulator versus Hardware | 198 | 11.9 | G1 |
| 3 | 0:30.17–0:48.38 | equation_build → stage:cards | By the End of This Class | 164 | 9.0 | G1 |
| 4 | 0:48.38–1:02.89 | comparison → stage:cards | The Statevector Memory Wall | 146 | 10.1 | G1 |
| 5 | 1:02.89–1:21.27 | equation_build → stage:cards | Statevector Simulators | 194 | 10.6 | G1 |
| 6 | 1:21.27–1:44.82 | pause_question → check->stage:cards | Pause and Compute | 125 | 5.3 | G1 |
| 7 | 1:44.82–1:59.86 | code_snippet → stage:codeCard | Sampling with AerSimulator | 331 | 22.0 | G3 R1 |
| 8 | 1:59.86–2:17.06 | measurement → stage:measurement | Simulated Shots | 124 | 7.2 | G6 |
| 9 | 2:17.06–2:40.95 | pause_question → check->stage:cards | Pause and Think | 193 | 8.1 | G1 |
| 10 | 2:40.95–2:56.81 | code_snippet → stage:codeCard | A Noise Model from a Real Device | 328 | 20.7 | G3 R1 |
| 11 | 2:56.81–3:11.13 | equation_build → stage:cards | What a Noise Model Adds | 117 | 8.2 | G1 |
| 12 | 3:11.13–3:34.58 | pause_question → check->stage:cards | Pause and Decide | 152 | 6.5 | G1 |
| 13 | 3:34.58–3:54.23 | comparison → stage:cards | Simulation Methods | 201 | 10.2 | G1 |
| 14 | 3:54.23–4:12.59 | equation_build → stage:cards | Selecting a Method in Aer | 192 | 10.5 | G1 |
| 15 | 4:12.59–4:37.15 | pause_question → check->stage:cards | Pause and Choose | 169 | 6.9 | G1 |
| 16 | 4:37.15–5:01.24 | equation_build → stage:cards | Running on Real Hardware | 178 | 7.4 | G1 |
| 17 | 5:01.24–5:14.79 | comparison → stage:cards | What Changes on Hardware | 144 | 10.6 | G1 |
| 18 | 5:14.79–5:37.41 | pause_question → check->stage:cards | Pause and Order | 174 | 7.7 | G1 |
| 19 | 5:37.41–5:52.47 | code_snippet → stage:codeCard | Connecting to a Provider | 324 | 21.5 | G3 R1 |
| 20 | 5:52.47–6:07.80 | equation_build → stage:cards | Credentials Safely | 157 | 10.2 | G1 |
| 21 | 6:07.80–6:30.75 | pause_question → check->stage:cards | Pause and React | 168 | 7.3 | G1 |
| 22 | 6:30.75–6:47.31 | code_snippet → stage:codeCard | Transpile, Submit, Retrieve | 315 | 19.0 | G3 R1 |
| 23 | 6:47.31–7:02.39 | equation_build → stage:cards | Jobs and IDs | 184 | 12.2 | G1 |
| 24 | 7:02.39–7:27.48 | pause_question → check->stage:cards | Pause and Predict | 198 | 7.9 | G1 |
| 25 | 7:27.48–7:44.66 | equation_build → stage:cards | Plan before You Run | 168 | 9.8 | G1 |
| 26 | 7:44.66–7:58.88 | comparison → stage:cards | Free versus Paid Access | 162 | 11.4 | G1 |
| 27 | 7:58.88–8:24.26 | pause_question → check->stage:cards | Pause and Estimate | 147 | 5.8 | G1 |
| 28 | 8:24.26–8:43.65 | bar_chart → stage:bars | A Bell State on Real Hardware | 160 | 8.3 | — |
| 29 | 8:43.65–9:02.34 | equation_build → stage:cards | Reading the Difference | 192 | 10.3 | G1 |
| 30 | 9:02.34–9:24.67 | pause_question → check->stage:cards | Pause and Explain | 205 | 9.2 | G1 |
| 31 | 9:24.67–9:51.06 | equation_build → stage:cards | What We Learned | 181 | 6.9 | G1 |
| 32 | 9:51.06–10:10.71 | math_formula → stage:mathFormula | Quick Check | 150 | 7.6 | G1 |
| 33 | 10:10.71–10:26.80 | outro → stage:outro |  | 158 | 9.8 | — |

### B10_03 — OpenQASM & Interpreting Results

- Module B10: Quantum Programming with Qiskit & Cloud Platforms. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B10_03_masterclass.mp4` (640.17 s, 1920×1080); voice timing `tools/voice/woman/B10_03_woman.cues.json` (last cue + 2 s = 640.17 s; difference +0.00 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B10_03_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: none.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - FIX in _render_v23 (stills checked at several moments): sphere arrow follows the described turns; B4_03 s29, B6_01 s17 paths corrected, B6_02 s28 spiral removed, doubled labels gone. Redo after the batch: B4_03 B6_01 B6_02. B10_03 s20 (\|0> -> \|+>, phi 0) was drawn correctly: no redo.
  - B10_03: no drawing/number mistakes (QA OK). Simplification, spoken and on screen (s11, s12, s31; from source slides): "OpenQASM 2 = static circuits only, 3 adds if". Strictly, version 2 has one limited if (whole register == number). Not changed: needs new voice + lips. Tell the user. s13: qasm3.loads also needs the extra package qiskit-qasm3-import (not said).
- Frames viewed in this review: s20.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:14.78 | title → stage:title |  | 120 | 8.1 | — |
| 2 | 0:14.78–0:32.55 | comparison → stage:cards | Two Skills for Today | 168 | 9.5 | G1 |
| 3 | 0:32.55–0:50.81 | equation_build → stage:cards | By the End of This Class | 165 | 9.0 | G1 |
| 4 | 0:50.81–1:10.70 | code_snippet → stage:codeCard | The Top of Every Program | 151 | 7.6 | G3 |
| 5 | 1:10.70–1:29.44 | equation_build → stage:cards | Program Structure | 137 | 7.3 | G1 |
| 6 | 1:29.44–1:53.21 | pause_question → check->stage:cards | Pause and Read | 161 | 6.8 | G1 |
| 7 | 1:53.21–2:16.58 | code_snippet → stage:codeCard | Gates and Measurement | 137 | 5.9 | G3 |
| 8 | 2:16.58–2:33.23 | circuit → stage:circuit | The Same Program as a Diagram | 180 | 10.8 | G4 |
| 9 | 2:33.23–2:57.00 | pause_question → check->stage:cards | Pause and Translate | 151 | 6.4 | G1 |
| 10 | 2:57.00–3:13.45 | code_snippet → stage:codeCard | Feed-Forward in OpenQASM 3 | 142 | 8.6 | G3 |
| 11 | 3:13.45–3:30.22 | comparison → stage:cards | OpenQASM 2 versus 3 | 173 | 10.3 | G1 |
| 12 | 3:30.22–3:54.40 | pause_question → check->stage:cards | Pause and Connect | 183 | 7.6 | G1 |
| 13 | 3:54.40–4:16.13 | code_snippet → stage:codeCard | Exporting and Importing | 273 | 12.6 | G3 |
| 14 | 4:16.13–4:31.51 | equation_build → stage:cards | Why Portability Matters | 169 | 11.0 | G1 |
| 15 | 4:31.51–4:52.49 | pause_question → check->stage:cards | Pause and Inspect | 158 | 7.5 | G1 |
| 16 | 4:52.49–5:06.19 | code_snippet → stage:codeCard | Plotting Ideal and Measured Together | 230 | 16.8 | G3 R1 |
| 17 | 5:06.19–5:21.42 | comparison → stage:cards | A Good Histogram | 146 | 9.6 | G1 |
| 18 | 5:21.42–5:47.28 | pause_question → check->stage:cards | Pause and Read | 189 | 7.3 | G1 |
| 19 | 5:47.28–6:03.80 | code_snippet → stage:codeCard | Visualising a Simulated State | 353 | 21.4 | G3 R1 |
| 20 | 6:03.80–6:18.70 | bloch → stage:bloch | One Qubit after H | 153 | 10.3 | G4 |
| 21 | 6:18.70–6:40.91 | pause_question → check->stage:cards | Pause and Think | 186 | 8.4 | G1 |
| 22 | 6:40.91–6:55.92 | code_snippet → stage:codeCard | Little-Endian Bit-Strings | 201 | 13.4 | G3 |
| 23 | 6:55.92–7:09.62 | comparison → stage:cards | Reading the Same Result Two Ways | 107 | 7.8 | G1 |
| 24 | 7:09.62–7:34.61 | pause_question → check->stage:cards | Pause and Decode | 161 | 6.4 | G1 |
| 25 | 7:34.61–7:53.37 | comparison → stage:cards | Two Ways to Report | 119 | 6.3 | G1 |
| 26 | 7:53.37–8:11.63 | equation_build → stage:cards | Honest Reporting Checklist | 189 | 10.4 | G1 |
| 27 | 8:11.63–8:36.48 | pause_question → check->stage:cards | Pause and Critique | 148 | 6.0 | G1 |
| 28 | 8:36.48–8:56.94 | equation_build → stage:cards | A Results Section That Earns Trust | 225 | 11.0 | G1 |
| 29 | 8:56.94–9:12.34 | comparison → stage:cards | Credible versus Misleading Work | 170 | 11.0 | G1 |
| 30 | 9:12.34–9:35.51 | pause_question → check->stage:cards | Pause and Plan | 189 | 8.2 | G1 |
| 31 | 9:35.51–10:02.34 | equation_build → stage:cards | What We Learned | 172 | 6.4 | G1 |
| 32 | 10:02.34–10:22.03 | math_formula → stage:mathFormula | Quick Check | 129 | 6.6 | G1 |
| 33 | 10:22.03–10:40.17 | outro → stage:outro |  | 131 | 7.2 | — |

### B11_01 — Quantum Teleportation, Step by Step

- Module B11: Quantum Protocols. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B11_01_masterclass.mp4` (703.97 s, 1920×1080); voice timing `tools/voice/woman/B11_01_woman.cues.json` (last cue + 2 s = 703.96 s; difference +0.01 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B11_01_scenes.json` (36 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 28.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B10_02, B11_01: no mistakes (QA OK).
- Frames viewed in this review: s14.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:15.23 | title → stage:title |  | 140 | 9.2 | — |
| 2 | 0:15.23–0:31.28 | comparison → stage:cards | What Teleportation Is, and Is Not | 209 | 13.0 | G1 |
| 3 | 0:31.28–0:49.78 | equation_build → stage:cards | By the End of This Class | 154 | 8.3 | G1 |
| 4 | 0:49.78–1:04.50 | equation_build → stage:cards | What Alice and Bob Need | 138 | 9.4 | G1 |
| 5 | 1:04.50–1:19.71 | comparison → stage:cards | Before and During | 152 | 10.0 | G1 |
| 6 | 1:19.71–1:43.98 | pause_question → check->stage:cards | Pause and Think | 199 | 8.2 | G1 |
| 7 | 1:43.98–1:59.31 | comparison → stage:cards | Where the State Lives | 137 | 8.9 | G1 |
| 8 | 1:59.31–2:15.04 | equation_build → stage:cards | Moving, Not Copying | 160 | 10.2 | G1 |
| 9 | 2:15.04–2:36.65 | pause_question → check->stage:cards | Pause and Predict | 198 | 9.2 | G1 |
| 10 | 2:36.65–2:51.93 | bar_chart → stage:bars | Bob's Qubit before the Bits Arrive | 145 | 9.5 | — |
| 11 | 2:51.93–3:08.08 | equation_build → stage:cards | Why No Signal Is Faster than Light | 203 | 12.6 | G1 |
| 12 | 3:08.08–3:34.22 | pause_question → check->stage:cards | Pause and Evaluate | 161 | 6.2 | G1 |
| 13 | 3:34.22–3:58.41 | circuit → stage:circuit | The Teleportation Circuit | 150 | 6.2 | G4 |
| 14 | 3:58.41–4:17.65 | protocol_flow → stage:protocol | Four Steps | 200 | 10.4 | G1 S8 |
| 15 | 4:17.65–4:39.38 | pause_question → check->stage:cards | Pause and Name the Skills | 181 | 8.3 | G1 |
| 16 | 4:39.38–4:56.53 | code_snippet → stage:codeCard | Step 1 in Qiskit | 259 | 15.1 | G3 R1 |
| 17 | 4:56.53–5:11.11 | equation_build → stage:cards | The Shared Resource | 155 | 10.6 | G1 |
| 18 | 5:11.11–5:33.03 | pause_question → check->stage:cards | Pause and Predict | 181 | 8.3 | G1 |
| 19 | 5:33.03–5:47.14 | code_snippet → stage:codeCard | Step 2 in Qiskit | 176 | 12.5 | G3 |
| 20 | 5:47.14–6:09.28 | equation_build → stage:cards | Why This Is a Bell Measurement | 230 | 10.4 | G1 |
| 21 | 6:09.28–6:31.49 | pause_question → check->stage:cards | Pause and Locate | 185 | 8.3 | G1 |
| 22 | 6:31.49–6:48.31 | measurement → stage:measurement | Alice's Two Bits | 157 | 9.3 | G6 |
| 23 | 6:48.31–7:09.69 | equation_build → stage:cards | What the Bits Tell Bob | 204 | 9.5 | G1 |
| 24 | 7:09.69–7:34.42 | pause_question → check->stage:cards | Pause and Think | 177 | 7.2 | G1 |
| 25 | 7:34.42–7:52.29 | comparison → stage:cards | Bob's Correction Table | 104 | 5.8 | G1 |
| 26 | 7:52.29–8:12.13 | code_snippet → stage:codeCard | Steps 3 and 4 in Qiskit | 252 | 12.7 | G3 |
| 27 | 8:12.13–8:37.61 | pause_question → check->stage:cards | Pause and Apply | 119 | 4.7 | G1 |
| 28 | 8:37.61–8:59.82 | equation_build → notebook: | Following One Case | 186 | 8.4 | G5 |
| 29 | 8:59.82–9:18.99 | comparison → stage:cards | What Bob Holds before Correcting | 119 | 6.2 | G1 |
| 30 | 9:18.99–9:42.35 | pause_question → check->stage:cards | Pause and Test | 188 | 8.0 | G1 |
| 31 | 9:42.35–10:02.03 | comparison → stage:cards | Real-World Teleportation | 196 | 10.0 | G1 |
| 32 | 10:02.03–10:19.03 | equation_build → stage:cards | Why It Matters | 189 | 11.1 | G1 |
| 33 | 10:19.03–10:46.04 | pause_question → check->stage:cards | Pause and Plan | 189 | 7.0 | G1 |
| 34 | 10:46.04–11:11.79 | equation_build → stage:cards | What We Learned | 144 | 5.6 | G1 |
| 35 | 11:11.79–11:28.30 | math_formula → stage:mathFormula | Quick Check | 95 | 5.8 | G1 |
| 36 | 11:28.30–11:43.97 | outro → stage:outro |  | 146 | 9.3 | — |

### B11_02 — Superdense Coding & Entanglement Swapping

- Module B11: Quantum Protocols. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B11_02_masterclass.mp4` (675.03 s, 1920×1080); voice timing `tools/voice/woman/B11_02_woman.cues.json` (last cue + 2 s = 675.04 s; difference -0.00 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B11_02_scenes.json` (36 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 11.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - PRE-CHECK 12-16 (end-of-scene pictures from _render_v23, before rendering): B11_02, B11_03, B12_04 no mistakes. B12_01, B12_02, B12_03, B9_03: maths right, notation fixed in v23 (U with lowered f; ⊗n fully raised). B12_01 s22 said "normalised" over an expression without 1/√2: now "(common factor 1/√2 left out)". 11 test pictures viewed ok (precheck/notation_fix.png). B12_01, B12_02 claimed: rendered only by the redo; B9_03 added to the redo.
- Frames viewed in this review: s8, s10, s11, s13, s14, s22.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:16.70 | title → stage:title |  | 143 | 8.6 | — |
| 2 | 0:16.70–0:33.82 | comparison → stage:cards | Two Opposite Trade-Offs | 190 | 11.1 | G1 |
| 3 | 0:33.82–0:52.23 | equation_build → stage:cards | By the End of This Class | 170 | 9.2 | G1 |
| 4 | 0:52.23–1:08.06 | equation_build → stage:cards | Before Any Message Exists | 166 | 10.5 | G1 |
| 5 | 1:08.06–1:21.68 | comparison → stage:cards | Same Trick as Teleportation | 171 | 12.6 | G1 |
| 6 | 1:21.68–1:44.99 | pause_question → check->stage:cards | Pause and Think | 208 | 8.9 | G1 |
| 7 | 1:44.99–2:08.08 | comparison → stage:cards | Alice's Encoding Table | 165 | 7.1 | G1 |
| 8 | 2:08.08–2:25.59 | circuit → stage:circuit | Encoding the Message 11 | 157 | 9.0 | G4 |
| 9 | 2:25.59–2:48.97 | pause_question → check->stage:cards | Pause and Think | 199 | 8.5 | G1 |
| 10 | 2:48.97–3:04.57 | circuit → stage:circuit | Bob's Decoding Circuit | 112 | 7.2 | G4 |
| 11 | 3:04.57–3:26.95 | equation_build → notebook: | Decoding the Message 10 | 176 | 7.9 | G5 |
| 12 | 3:26.95–3:47.72 | pause_question → check->stage:cards | Pause and Recognise | 167 | 8.0 | G1 |
| 13 | 3:47.72–4:05.67 | code_snippet → stage:codeCard | Superdense Coding in Qiskit | 326 | 18.2 | G3 R1 |
| 14 | 4:05.67–4:20.97 | bar_chart → stage:bars | Ideal Decoding of Message 11 | 142 | 9.3 | — |
| 15 | 4:20.97–4:47.96 | pause_question → check->stage:cards | Pause and Decode | 170 | 6.3 | G1 |
| 16 | 4:47.96–5:03.91 | comparison → stage:cards | What One Qubit Can Carry | 143 | 9.0 | G1 |
| 17 | 5:03.91–5:19.74 | equation_build → stage:cards | No Free Lunch | 181 | 11.4 | G1 |
| 18 | 5:19.74–5:45.22 | pause_question → check->stage:cards | Pause and Evaluate | 206 | 8.1 | G1 |
| 19 | 5:45.22–6:01.72 | comparison → stage:cards | Entanglement Swapping | 145 | 8.8 | G1 |
| 20 | 6:01.72–6:20.53 | equation_build → stage:cards | Teleporting Entanglement | 180 | 9.6 | G1 |
| 21 | 6:20.53–6:44.35 | pause_question → check->stage:cards | Pause and Think | 183 | 7.7 | G1 |
| 22 | 6:44.35–6:59.34 | circuit → stage:circuit | Two Independent Bell Pairs | 132 | 8.8 | G4 |
| 23 | 6:59.34–7:11.40 | equation_build → stage:cards | Who Holds What | 129 | 10.7 | G1 |
| 24 | 7:11.40–7:32.53 | pause_question → check->stage:cards | Pause and Predict | 199 | 9.4 | G1 |
| 25 | 7:32.53–7:46.32 | circuit → stage:circuit | The Bell Measurement in the Middle | 103 | 7.5 | G4 |
| 26 | 7:46.32–8:01.31 | equation_build → stage:cards | The Same Circuit Again | 181 | 12.1 | G1 |
| 27 | 8:01.31–8:20.62 | pause_question → check->stage:cards | Pause and Ask | 129 | 6.7 | G1 |
| 28 | 8:20.62–8:36.95 | comparison → stage:cards | After the Swap | 182 | 11.1 | G1 |
| 29 | 8:36.95–8:56.46 | equation_build → stage:cards | The Outcome Bits Are Instructions | 195 | 10.0 | G1 |
| 30 | 8:56.46–9:17.47 | pause_question → check->stage:cards | Pause and Predict | 160 | 7.6 | G1 |
| 31 | 9:17.47–9:36.54 | equation_build → stage:cards | How a Quantum Repeater Works | 223 | 11.7 | G1 |
| 32 | 9:36.54–9:51.10 | comparison → stage:cards | What Repeaters Need | 154 | 10.6 | G1 |
| 33 | 9:51.10–10:15.18 | pause_question → check->stage:cards | Pause and Count | 164 | 6.8 | G1 |
| 34 | 10:15.18–10:40.81 | equation_build → stage:cards | What We Learned | 172 | 6.7 | G1 |
| 35 | 10:40.81–10:59.59 | math_formula → stage:mathFormula | Quick Check | 110 | 5.9 | G1 |
| 36 | 10:59.59–11:15.03 | outro → stage:outro |  | 151 | 9.8 | — |

### B11_03 — Protocol Simulation Lab

- Module B11: Quantum Protocols. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B11_03_masterclass.mp4` (488.0 s, 1920×1080); voice timing `tools/voice/woman/B11_03_woman.cues.json` (last cue + 2 s = 488.0 s; difference -0.00 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B11_03_scenes.json` (24 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: none.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - PRE-CHECK 12-16 (end-of-scene pictures from _render_v23, before rendering): B11_02, B11_03, B12_04 no mistakes. B12_01, B12_02, B12_03, B9_03: maths right, notation fixed in v23 (U with lowered f; ⊗n fully raised). B12_01 s22 said "normalised" over an expression without 1/√2: now "(common factor 1/√2 left out)". 11 test pictures viewed ok (precheck/notation_fix.png). B12_01, B12_02 claimed: rendered only by the redo; B9_03 added to the redo.
- Frames viewed in this review: s7.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:15.35 | title → stage:title |  | 126 | 8.2 | — |
| 2 | 0:15.35–0:38.26 | comparison → stage:cards | Simulator versus Hardware (Indicative) | 194 | 8.5 | G1 |
| 3 | 0:38.26–0:57.63 | equation_build → stage:cards | By the End of This Lab | 186 | 9.6 | G1 |
| 4 | 0:57.63–1:15.79 | equation_build → stage:cards | The Lab Workflow | 182 | 10.0 | G1 |
| 5 | 1:15.79–1:32.39 | comparison → stage:cards | What We Measure | 144 | 8.7 | G1 |
| 6 | 1:32.39–1:55.05 | pause_question → check->stage:cards | Pause and Order | 184 | 8.1 | G1 |
| 7 | 1:55.05–2:14.08 | code_snippet → stage:codeCard | A Self-Checking Teleportation Test | 438 | 23.0 | G3 R1 T2 |
| 8 | 2:14.08–2:33.77 | equation_build → stage:cards | Why This Works | 200 | 10.2 | G1 |
| 9 | 2:33.77–2:57.73 | pause_question → check->stage:cards | Pause and Think | 175 | 7.3 | G1 |
| 10 | 2:57.73–3:13.11 | measurement → stage:measurement | Measuring q2 after U† on Hardware | 146 | 9.5 | G6 |
| 11 | 3:13.11–3:33.17 | equation_build → stage:cards | Reading the Result | 189 | 9.4 | G1 |
| 12 | 3:33.17–3:56.07 | pause_question → check->stage:cards | Pause and Compute | 135 | 5.9 | G1 |
| 13 | 3:56.07–4:20.06 | circuit → stage:circuit | Teleportation without Feed-Forward | 193 | 8.0 | G4 |
| 14 | 4:20.06–4:37.31 | comparison → stage:cards | Dynamic versus Deferred | 187 | 10.8 | G1 |
| 15 | 4:37.31–4:59.57 | pause_question → check->stage:cards | Pause and Predict | 175 | 7.9 | G1 |
| 16 | 4:59.57–5:20.49 | matrix → stage:matrixDisplay | Superdense Coding Confusion Matrix | 241 | 11.5 | G4 |
| 17 | 5:20.49–5:37.83 | equation_build → stage:cards | Running the Test | 176 | 10.1 | G1 |
| 18 | 5:37.83–6:05.42 | pause_question → check->stage:cards | Pause and Diagnose | 180 | 6.5 | G1 |
| 19 | 6:05.42–6:20.31 | comparison → stage:cards | Explaining the Gap | 154 | 10.3 | G1 |
| 20 | 6:20.31–6:39.36 | equation_build → stage:cards | Writing the Mini-Report | 225 | 11.8 | G1 |
| 21 | 6:39.36–7:03.66 | pause_question → check->stage:cards | Pause and Predict | 190 | 7.8 | G1 |
| 22 | 7:03.66–7:29.19 | equation_build → stage:cards | What We Learned | 189 | 7.4 | G1 |
| 23 | 7:29.19–7:48.94 | math_formula → stage:mathFormula | Quick Check | 111 | 5.6 | G1 |
| 24 | 7:48.94–8:08.00 | outro → stage:outro |  | 139 | 7.3 | — |

### B12_01 — Oracles, Query Complexity & Deutsch's Algorithm

- Module B12: First Quantum Algorithms & the Quantum Landscape. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B12_01_masterclass.mp4` (635.57 s, 1920×1080); voice timing `tools/voice/woman/B12_01_woman.cues.json` (last cue + 2 s = 635.55 s; difference +0.02 s).
- Rendered from `_render_v23`; scene source `_render_v23/lectures_workspace/notepad/B12_01_scenes.json` (33 scenes), **differs from `lectures_workspace/notepad`** (see section 2.4). Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 14, 24.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - PRE-CHECK 12-16 (end-of-scene pictures from _render_v23, before rendering): B11_02, B11_03, B12_04 no mistakes. B12_01, B12_02, B12_03, B9_03: maths right, notation fixed in v23 (U with lowered f; ⊗n fully raised). B12_01 s22 said "normalised" over an expression without 1/√2: now "(common factor 1/√2 left out)". 11 test pictures viewed ok (precheck/notation_fix.png). B12_01, B12_02 claimed: rendered only by the redo; B9_03 added to the redo.
  - REDO viewed 17:25: B6_02 all scenes no mistakes (spheres right: S to +Y, Rx to -Y). B12_01 s7 s22, B12_02 s8 s22, B12_03 s7 s10 s19: fixes are in the final videos. QA OK for all four.
- Frames viewed in this review: s11, s14, s19, s24, s25, s29.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:15.04 | title → stage:title |  | 143 | 9.5 | — |
| 2 | 0:15.04–0:30.73 | comparison → stage:cards | Constant or Balanced? | 150 | 9.6 | G1 |
| 3 | 0:30.73–0:48.65 | equation_build → stage:cards | By the End of This Class | 160 | 8.9 | G1 |
| 4 | 0:48.65–1:05.23 | equation_build → stage:cards | The Black-Box Model | 198 | 11.9 | G1 |
| 5 | 1:05.23–1:22.57 | comparison → stage:cards | Why Count Queries? | 178 | 10.3 | G1 |
| 6 | 1:22.57–1:43.86 | pause_question → check->stage:cards | Pause and Think | 181 | 8.5 | G1 |
| 7 | 1:43.86–2:00.99 | math_formula → stage:mathFormula | Bit Oracles | 167 | 9.7 | G1 |
| 8 | 2:00.99–2:18.36 | equation_build → stage:cards | Building Bit Oracles | 158 | 9.1 | G1 |
| 9 | 2:18.36–2:42.42 | pause_question → check->stage:cards | Pause and Build | 118 | 4.9 | G1 |
| 10 | 2:42.42–3:02.59 | math_formula → stage:mathFormula | Phase Oracles | 162 | 8.0 | G1 |
| 11 | 3:02.59–3:17.95 | circuit → stage:circuit | Marking the Input 11 | 105 | 6.8 | G4 |
| 12 | 3:17.95–3:41.79 | pause_question → check->stage:cards | Pause and Predict | 171 | 7.2 | G1 |
| 13 | 3:41.79–4:02.56 | math_formula → stage:mathFormula | Bit Oracle + \|−⟩ = Phase Oracle | 215 | 10.4 | G1 |
| 14 | 4:02.56–4:22.48 | equation_build → notebook: | Checking Both Cases | 164 | 8.2 | G5 |
| 15 | 4:22.48–4:48.16 | pause_question → check->stage:cards | Pause and Think | 184 | 7.2 | G1 |
| 16 | 4:48.16–5:02.70 | comparison → stage:cards | All Four One-Bit Functions | 99 | 6.8 | G1 |
| 17 | 5:02.70–5:20.84 | equation_build → stage:cards | Their Oracles | 126 | 6.9 | G1 |
| 18 | 5:20.84–5:44.94 | pause_question → check->stage:cards | Pause and Count | 163 | 6.8 | G1 |
| 19 | 5:44.94–5:59.45 | circuit → stage:circuit | Preparing the Input | 87 | 6.0 | G4 |
| 20 | 5:59.45–6:17.42 | equation_build → stage:cards | What Each Qubit Does | 212 | 11.8 | G1 |
| 21 | 6:17.42–6:41.88 | pause_question → check->stage:cards | Pause and Predict | 147 | 6.0 | G1 |
| 22 | 6:41.88–7:01.17 | equation_build → stage:cards | After One Oracle Call | 162 | 8.4 | G1 |
| 23 | 7:01.17–7:18.16 | comparison → stage:cards | Where the Answer Lives | 114 | 6.7 | G1 |
| 24 | 7:18.16–7:42.04 | pause_question → check->notebook: | Pause and Trace | 168 | 7.0 | G5 |
| 25 | 7:42.04–8:00.81 | circuit → stage:circuit | Deutsch's Algorithm with f(x) = x | 125 | 6.7 | G4 |
| 26 | 8:00.81–8:16.06 | measurement → stage:measurement | The Result | 125 | 8.2 | G6 |
| 27 | 8:16.06–8:40.21 | pause_question → check->stage:cards | Pause and Predict | 144 | 6.0 | G1 |
| 28 | 8:40.21–8:56.38 | comparison → stage:cards | Small Saving, Big Idea | 165 | 10.2 | G1 |
| 29 | 8:56.38–9:15.74 | equation_build → stage:cards | The Recipe | 237 | 12.2 | G1 |
| 30 | 9:15.74–9:38.72 | pause_question → check->stage:cards | Pause and Clarify | 158 | 6.9 | G1 |
| 31 | 9:38.72–10:04.01 | equation_build → stage:cards | What We Learned | 160 | 6.3 | G1 |
| 32 | 10:04.01–10:21.04 | math_formula → stage:mathFormula | Quick Check | 112 | 6.6 | G1 |
| 33 | 10:21.04–10:35.57 | outro → stage:outro |  | 131 | 9.0 | — |

### B12_02 — Deutsch–Jozsa & Bernstein–Vazirani

- Module B12: First Quantum Algorithms & the Quantum Landscape. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B12_02_masterclass.mp4` (658.37 s, 1920×1080); voice timing `tools/voice/woman/B12_02_woman.cues.json` (last cue + 2 s = 658.38 s; difference -0.01 s).
- Rendered from `_render_v23`; scene source `_render_v23/lectures_workspace/notepad/B12_02_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 10.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - PRE-CHECK 12-16 (end-of-scene pictures from _render_v23, before rendering): B11_02, B11_03, B12_04 no mistakes. B12_01, B12_02, B12_03, B9_03: maths right, notation fixed in v23 (U with lowered f; ⊗n fully raised). B12_01 s22 said "normalised" over an expression without 1/√2: now "(common factor 1/√2 left out)". 11 test pictures viewed ok (precheck/notation_fix.png). B12_01, B12_02 claimed: rendered only by the redo; B9_03 added to the redo.
  - REDO viewed 17:25: B6_02 all scenes no mistakes (spheres right: S to +Y, Rx to -Y). B12_01 s7 s22, B12_02 s8 s22, B12_03 s7 s10 s19: fixes are in the final videos. QA OK for all four.
- Frames viewed in this review: s7.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:14.78 | title → stage:title |  | 94 | 6.4 | — |
| 2 | 0:14.78–0:30.75 | comparison → stage:cards | Two Algorithms, One Circuit Shape | 186 | 11.6 | G1 |
| 3 | 0:30.75–0:51.55 | equation_build → stage:cards | By the End of This Class | 167 | 8.0 | G1 |
| 4 | 0:51.55–1:09.18 | comparison → stage:cards | The Promise, for n = 2 | 151 | 8.6 | G1 |
| 5 | 1:09.18–1:27.41 | equation_build → stage:cards | Why a Promise? | 188 | 10.3 | G1 |
| 6 | 1:27.41–1:50.08 | pause_question → check->stage:cards | Pause and Test | 160 | 7.1 | G1 |
| 7 | 1:50.08–2:11.07 | circuit → stage:circuit | Deutsch–Jozsa with n = 3 | 161 | 7.7 | G4 T4 |
| 8 | 2:11.07–2:30.58 | equation_build → stage:cards | The Template | 190 | 9.7 | G1 |
| 9 | 2:30.58–2:53.02 | pause_question → check->stage:cards | Pause and Predict | 151 | 6.7 | G1 |
| 10 | 2:53.02–3:13.82 | math_formula → notebook: | The All-Zeros Amplitude | 205 | 9.9 | G5 |
| 11 | 3:13.82–3:33.64 | comparison → stage:cards | Worked Example, n = 2 | 184 | 9.3 | G1 |
| 12 | 3:33.64–3:56.81 | pause_question → check->stage:cards | Pause and Name It | 173 | 7.5 | G1 |
| 13 | 3:56.81–4:16.12 | bar_chart → stage:bars | Queries Needed for n = 10 | 170 | 8.8 | — |
| 14 | 4:16.12–4:36.80 | equation_build → stage:mathFormula | Where 513 Comes From | 177 | 8.6 | G1 |
| 15 | 4:36.80–5:02.34 | pause_question → check->stage:cards | Pause and Evaluate | 223 | 8.7 | G1 |
| 16 | 5:02.34–5:18.06 | math_formula → stage:mathFormula | The Hidden-String Function | 207 | 13.2 | G1 |
| 17 | 5:18.06–5:40.20 | equation_build → stage:cards | The Classical Way | 189 | 8.5 | G1 |
| 18 | 5:40.20–6:01.81 | pause_question → check->stage:cards | Pause and Bound | 161 | 7.5 | G1 |
| 19 | 6:01.81–6:19.52 | circuit → stage:circuit | The Oracle for s = 1011 | 126 | 7.1 | G4 |
| 20 | 6:19.52–6:34.41 | equation_build → stage:cards | Why This Computes s·x | 180 | 12.1 | G1 |
| 21 | 6:34.41–6:58.25 | pause_question → check->stage:cards | Pause and Build | 176 | 7.4 | G1 |
| 22 | 6:58.25–7:19.12 | math_formula → stage:mathFormula | The Phase Pattern after the Oracle | 237 | 11.4 | G1 |
| 23 | 7:19.12–7:40.76 | equation_build → stage:cards | A One-Bit Sanity Check | 136 | 6.3 | G1 |
| 24 | 7:40.76–8:02.40 | pause_question → check->stage:cards | Pause and Predict | 139 | 6.4 | G1 |
| 25 | 8:02.40–8:21.95 | code_snippet → stage:codeCard | Bernstein–Vazirani in Qiskit | 371 | 19.0 | G3 R1 |
| 26 | 8:21.95–8:36.94 | bar_chart → stage:bars | Ideal Result | 132 | 8.8 | — |
| 27 | 8:36.94–8:57.97 | pause_question → check->stage:cards | Pause and Compare | 121 | 5.8 | G1 |
| 28 | 8:57.97–9:13.08 | comparison → stage:cards | Same Template, Different Readout | 182 | 12.0 | G1 |
| 29 | 9:13.08–9:34.58 | equation_build → stage:cards | The Shared Mechanism | 180 | 8.4 | G1 |
| 30 | 9:34.58–9:59.43 | pause_question → check->stage:cards | Pause and Connect | 147 | 5.9 | G1 |
| 31 | 9:59.43–10:25.44 | equation_build → stage:cards | What We Learned | 157 | 6.0 | G1 |
| 32 | 10:25.44–10:43.58 | math_formula → stage:mathFormula | Quick Check | 134 | 7.4 | G1 |
| 33 | 10:43.58–10:58.37 | outro → stage:outro |  | 112 | 7.6 | — |

### B12_03 — Simon's Algorithm & What These Algorithms Teach

- Module B12: First Quantum Algorithms & the Quantum Landscape. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B12_03_masterclass.mp4` (710.97 s, 1920×1080); voice timing `tools/voice/woman/B12_03_woman.cues.json` (last cue + 2 s = 710.96 s; difference +0.01 s).
- Rendered from `_render_v23`; scene source `_render_v23/lectures_workspace/notepad/B12_03_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: 9, 12, 13, 32.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - B8_02 s25 and B12_03 s7: parallel gates given separate lanes in v23 (both redone from v23; B12_03 claimed so the batch skips it).
  - PRE-CHECK 12-16 (end-of-scene pictures from _render_v23, before rendering): B11_02, B11_03, B12_04 no mistakes. B12_01, B12_02, B12_03, B9_03: maths right, notation fixed in v23 (U with lowered f; ⊗n fully raised). B12_01 s22 said "normalised" over an expression without 1/√2: now "(common factor 1/√2 left out)". 11 test pictures viewed ok (precheck/notation_fix.png). B12_01, B12_02 claimed: rendered only by the redo; B9_03 added to the redo.
  - REDO viewed 17:25: B6_02 all scenes no mistakes (spheres right: S to +Y, Rx to -Y). B12_01 s7 s22, B12_02 s8 s22, B12_03 s7 s10 s19: fixes are in the final videos. QA OK for all four.
- Frames viewed in this review: s7.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:16.17 | title → stage:title |  | 160 | 9.9 | — |
| 2 | 0:16.17–0:36.51 | comparison → stage:cards | How Strong Is the Advantage? | 204 | 10.0 | G1 |
| 3 | 0:36.51–0:56.54 | equation_build → stage:cards | By the End of This Class | 166 | 8.3 | G1 |
| 4 | 0:56.54–1:13.41 | comparison → stage:cards | Pairs Linked by s = 110 | 90 | 5.3 | G1 |
| 5 | 1:13.41–1:33.56 | equation_build → stage:cards | Simon's Problem | 180 | 8.9 | G1 |
| 6 | 1:33.56–1:58.63 | pause_question → check->stage:cards | Pause and Pair | 120 | 4.8 | G1 |
| 7 | 1:58.63–2:22.04 | circuit → stage:circuit | Simon's Circuit for n = 3 | 160 | 6.8 | G4 T4 |
| 8 | 2:22.04–2:45.10 | equation_build → stage:cards | What Each Part Does | 214 | 9.3 | G1 |
| 9 | 2:45.10–3:11.01 | pause_question → check->notebook: | Pause and Check | 191 | 7.4 | G5 |
| 10 | 3:11.01–3:28.52 | measurement → stage:measurement | What One Run Gives | 155 | 8.9 | G6 |
| 11 | 3:28.52–3:48.22 | equation_build → stage:cards | One Run, One Equation | 205 | 10.4 | G1 |
| 12 | 3:48.22–4:14.72 | pause_question → check->notebook: | Pause and Test | 120 | 4.5 | G5 |
| 13 | 4:14.72–4:39.82 | equation_build → notebook: | Solving for s | 159 | 6.3 | G5 |
| 14 | 4:39.82–4:57.19 | comparison → stage:cards | A Hybrid Algorithm | 172 | 9.9 | G1 |
| 15 | 4:57.19–5:19.85 | pause_question → check->stage:cards | Pause and Think | 126 | 5.6 | G1 |
| 16 | 5:19.85–5:34.36 | comparison → stage:cards | Queries to Find s | 123 | 8.5 | G1 |
| 17 | 5:34.36–5:54.20 | equation_build → stage:cards | Why Simon Matters Historically | 228 | 11.5 | G1 |
| 18 | 5:54.20–6:16.72 | pause_question → check->stage:cards | Pause and Compute | 126 | 5.6 | G1 |
| 19 | 6:16.72–6:39.73 | equation_build → stage:cards | The Universal Recipe | 208 | 9.0 | G1 |
| 20 | 6:39.73–6:57.58 | comparison → stage:cards | What Each Algorithm Contributes | 196 | 11.0 | G1 |
| 21 | 6:57.58–7:20.87 | pause_question → check->stage:cards | Pause and Identify | 179 | 7.7 | G1 |
| 22 | 7:20.87–7:40.06 | comparison → stage:cards | Quantum versus Classical Queries | 168 | 8.8 | G1 |
| 23 | 7:40.06–8:00.48 | equation_build → stage:cards | Reading These Results Carefully | 240 | 11.8 | G1 |
| 24 | 8:00.48–8:26.72 | pause_question → check->stage:cards | Pause and Weigh | 195 | 7.4 | G1 |
| 25 | 8:26.72–8:45.07 | comparison → stage:cards | From Here to the Intermediate Level | 204 | 11.1 | G1 |
| 26 | 8:45.07–9:01.46 | equation_build → stage:cards | Why Learn Toy Problems? | 207 | 12.6 | G1 |
| 27 | 9:01.46–9:30.05 | pause_question → check->stage:cards | Pause and Connect | 211 | 7.4 | G1 |
| 28 | 9:30.05–9:52.58 | equation_build → stage:cards | Checklist for Any Advantage Claim | 221 | 9.8 | G1 |
| 29 | 9:52.58–10:14.99 | comparison → stage:cards | Applying It to Deutsch–Jozsa | 187 | 8.3 | G1 |
| 30 | 10:14.99–10:40.32 | pause_question → check->stage:cards | Pause and Apply | 191 | 7.5 | G1 |
| 31 | 10:40.32–11:10.87 | equation_build → stage:cards | What We Learned | 178 | 5.8 | G1 |
| 32 | 11:10.87–11:33.67 | math_formula → notebook: | Quick Check | 138 | 6.1 | G5 |
| 33 | 11:33.67–11:50.97 | outro → stage:outro |  | 136 | 7.9 | — |

### B12_04 — The Quantum Landscape: What Quantum Can and Cannot Do

- Module B12: First Quantum Algorithms & the Quantum Landscape. Video `output/Quantum_Beginner_38_Videos_18-12-2026/B12_04_masterclass.mp4` (679.7 s, 1920×1080); voice timing `tools/voice/woman/B12_04_woman.cues.json` (last cue + 2 s = 679.69 s; difference +0.01 s).
- Rendered from `_render_v22`; scene source `_render_v22/lectures_workspace/notepad/B12_04_scenes.json` (33 scenes), same as `lectures_workspace/notepad`. Layout specs: automatic (`autoMasterSpecs`). Notepad scenes: none.
- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):
  - PRE-CHECK 12-16 (end-of-scene pictures from _render_v23, before rendering): B11_02, B11_03, B12_04 no mistakes. B12_01, B12_02, B12_03, B9_03: maths right, notation fixed in v23 (U with lowered f; ⊗n fully raised). B12_01 s22 said "normalised" over an expression without 1/√2: now "(common factor 1/√2 left out)". 11 test pictures viewed ok (precheck/notation_fix.png). B12_01, B12_02 claimed: rendered only by the redo; B9_03 added to the redo.
- Frames viewed in this review: s2, s3, s4, s5, s29, s30.

| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |
|---|---|---|---|---:|---:|---|
| 1 | 0:00.00–0:12.86 | title → stage:title |  | 108 | 8.4 | — |
| 2 | 0:12.86–0:30.51 | comparison → stage:cards | Two Views of Quantum Computers | 193 | 10.9 | G1 |
| 3 | 0:30.51–0:48.98 | equation_build → stage:cards | By the End of This Class | 172 | 9.3 | G1 |
| 4 | 0:48.98–1:09.28 | equation_build → stage:cards | Three Pillars of Quantum Technology | 246 | 12.1 | G1 |
| 5 | 1:09.28–1:27.56 | comparison → stage:cards | Pillars and Examples | 168 | 9.2 | G1 |
| 6 | 1:27.56–1:50.18 | pause_question → check->stage:cards | Pause and Sort | 171 | 7.6 | G1 |
| 7 | 1:50.18–2:12.95 | equation_build → stage:cards | Competing Hardware Platforms | 154 | 6.8 | G1 |
| 8 | 2:12.95–2:29.76 | comparison → stage:cards | How to Judge a Quantum Computer | 174 | 10.4 | G1 |
| 9 | 2:29.76–2:54.68 | pause_question → check->stage:cards | Pause and Choose | 199 | 8.0 | G1 |
| 10 | 2:54.68–3:13.90 | comparison → stage:cards | Where Key Security Comes From | 188 | 9.8 | G1 |
| 11 | 3:13.90–3:32.97 | equation_build → stage:cards | How Far Can Quantum Keys Travel? | 210 | 11.0 | G1 |
| 12 | 3:32.97–3:56.95 | pause_question → check->stage:cards | Pause and Think | 198 | 8.3 | G1 |
| 13 | 3:56.95–4:13.00 | comparison → stage:cards | One Property, Two Effects | 172 | 10.7 | G1 |
| 14 | 4:13.00–4:30.53 | equation_build → stage:cards | Sensors Already in Use | 166 | 9.5 | G1 |
| 15 | 4:30.53–4:55.53 | pause_question → check->stage:cards | Pause and Predict | 204 | 8.2 | G1 |
| 16 | 4:55.53–5:18.03 | math_formula → stage:mathFormula | The NISQ Era | 233 | 10.4 | G1 |
| 17 | 5:18.03–5:37.80 | equation_build → stage:cards | A Typical NISQ Workflow | 144 | 7.3 | G1 |
| 18 | 5:37.80–5:56.54 | comparison → stage:cards | Where Is the Field Heading? | 175 | 9.3 | G1 |
| 19 | 5:56.54–6:18.08 | equation_build → stage:cards | Good Fit for a Quantum Computer? | 182 | 8.4 | G1 |
| 20 | 6:18.08–6:35.33 | comparison → stage:cards | Three Groups of Applications | 195 | 11.3 | G1 |
| 21 | 6:35.33–7:00.30 | pause_question → check->stage:cards | Pause and Reflect | 194 | 7.8 | G1 |
| 22 | 7:00.30–7:18.17 | comparison → stage:cards | The Two Strongest Cases | 167 | 9.3 | G1 |
| 23 | 7:18.17–7:35.47 | equation_build → stage:cards | What Both Require | 170 | 9.8 | G1 |
| 24 | 7:35.47–7:59.86 | pause_question → check->stage:cards | Pause and Explain | 181 | 7.4 | G1 |
| 25 | 7:59.86–8:18.83 | comparison → stage:cards | Active Research, Open Questions | 173 | 9.1 | G1 |
| 26 | 8:18.83–8:37.91 | equation_build → stage:cards | Why the Bar Keeps Rising | 192 | 10.1 | G1 |
| 27 | 8:37.91–9:03.96 | pause_question → check->stage:cards | Pause and Evaluate | 205 | 7.9 | G1 |
| 28 | 9:03.96–9:25.43 | comparison → stage:cards | Why Everyday Tasks Stay Classical | 197 | 9.2 | G1 |
| 29 | 9:25.43–9:43.04 | math_formula → stage:mathFormula | A Speedup Meets Its Overheads | 246 | 14.0 | G1 |
| 30 | 9:43.04–10:10.00 | pause_question → check->stage:cards | Pause and Count the Full Cost | 198 | 7.3 | G1 |
| 31 | 10:10.00–10:35.94 | equation_build → stage:cards | What We Learned | 183 | 7.1 | G1 |
| 32 | 10:35.94–10:55.39 | comparison → stage:cards | Quick Check: Good Fit? | 134 | 6.9 | G1 |
| 33 | 10:55.39–11:19.70 | outro → stage:outro |  | 133 | 5.5 | — |
