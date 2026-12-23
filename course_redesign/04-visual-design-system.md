# 04 — Visual design system: masterclass videos, 1920 × 1080

**Where things come from:**

- **Tokens:** `src/remotion/masterclass/kit.tsx` (`MC`, `TYPE_MC`) and `src/remotion/styles/designSystem.ts` (`COLOR`, `TYPE`, `MOTION`), as of v24 (commit a1bd9684).
- **Contrast figures:** computed by `build_package.py`, output in `qa/contrast.json`.
- **Changes to make:** marked **[proposal]**.

## 1. Colour

The v24 code already uses your palette, with three deliberate differences (marked ≠). All contrast ratios are WCAG 2.x.

| Role | Your colour | v24 token | On bg #081524 | On panel #11283D | AA for text |
|---|---|---|---|---|---|
| Primary background | #081524 | `MC.bg` #081524 | — | — | — |
| Secondary background | #0D2033 | `MC.bg2` #0B1E33 ≠ | — | — | — |
| Content panel | #11283D | `MC.panel` #11283D | — | — | — |
| Primary text | #F4F8FF | `MC.text` #F4F8FF | 17.25 | 14.14 | pass |
| Secondary text | #CBD8E6 | `MC.muted` #B6C7DE ≠ | 10.68 | 8.76 | pass (your #CBD8E6: 10.40 on panel) |
| Active concept | #57E5DB | `MC.cyan` #57E5DB | 11.93 | 9.78 | pass |
| Important result | #FFD06E | `MC.amber` #FFD06E | 12.68 | 10.40 | pass |
| Correct answer | #4ADE80 | `MC.green` #34D399 ≠ | 9.56 | 7.83 | pass (your #4ADE80: 8.64) |
| Error / warning | #FF8888 | none (uses `MC.pink` #F472B6) | 6.94 | 5.68 | pass (your #FF8888: 6.55) |
| Second quantity | — | `MC.blue` #4EA1FF | 6.88 | 5.64 | pass |
| Second basis / phase | — | `MC.violet` #9E85F2 | 6.20 | 5.08 | pass |
| Low-emphasis text | — | `MC.dim` #7D97B8 | 6.12 | 5.01 | pass, but use only at ≥ 26 px |

**[proposal]**
- Add `MC.error = '#FF8888'` and use it only for "find the mistake" and wrong-step highlights. Pink is used for other meanings today.
- Keep `MC.green` for verified results. Switching to #4ADE80 would also pass; that is a brand choice, not a fix.

**Rules:**
- Colour carries meaning (`designSystem.ts` header):
  - cyan: current operation
  - amber: result or question
  - green: verified
  - violet: second basis or phase
- Never use colour as the only cue. A result also gets weight 700 and the "RESULT" tag (v24 work-in-progress), and a correct option also gets a ✓.

## 2. Backgrounds

| Scene | Background | Status |
|---|---|---|
| Chapter openings (scene 0, first scene of a new section when it is scene 1) | hardware image `QUANTUM_BG` at 0.42 opacity under a navy gradient | v24 code |
| All teaching scenes | solid #081524 plus opaque board #11283D, no grid, no network glow, no motion | v24 code (fixes G1) |
| Question card | same board; amber card | v24 code |

**[proposal]**
- **Check the opening rule.** `isChapterOpening` is true only for scene 0, or scene 1 when its section differs. Later section starts get the plain board, which matches your "openings and chapter transitions" only partly. Decide whether section changes later in the lesson also get the image, for at most 2 s, behind the title only.

## 3. Layout grid (v24)

| Zone | Rectangle (x, y, w, h) |
|---|---|
| Header: chapter chip, section title, mode and scene counter, watermark | y 18–82 |
| Progress bar, the only one on screen | x 96–1824, y 82, 4 px |
| Teaching board | 96, 100, 1728, 806 (5% side margins) |
| Strip layout | notepad 640 px + gap 28 + stage 1060 px |
| Presenter inset (teaching) | circle 136 px at 28, 916, below the board |
| Presenter prominent (scene 0 and last) | circle 320 px at 128, 260; stage at 480, 112, 1344, 780 |
| Action-safe area | everything inside x 96–1824, y 18–1052 |

**[proposal]**
- The header text is 16–26 px, which is too small for phones (section 4). Raise the section title to 32 px and the mode and counter to 22 px. The header has room: it spans x 96–1564.
- The recap segment should use the prominent presenter, as your section 4 asks. Today v24 uses it only on the first and last scenes. This is 75 recap scenes, listed in `05-scene-redesign-plan.json` with `instructorLayout = summary_prominent`.

## 4. Typography and readability on phones

**Effective size** = the size at 1080p × the playback scale. A phone held upright plays a 1920-wide frame at about 390 px wide (scale 0.20). Full-screen landscape on a phone is about 844 px wide (scale 0.44).

| Use | Your range | v24 now | Upright phone | Landscape phone | [proposal] |
|---|---|---|---|---|---|
| Main heading | 64–76 | `TYPE_MC.title` 66 | 13 px | 29 px | keep |
| Section heading | 50–60 | `TYPE_MC.subtitle` 42 | 8 px | 18 px | raise to 50 where the line fits; else split the scene |
| Body | 42–48 | `label` 40, card captions 28, options 30 | 6–8 px | 12–18 px | card captions 28 → 34; never below 32 for sentences |
| Code | 38–44 | `codeCard` 40/34/28, minimum 20 | 4–8 px | 9–18 px | minimum 30; more than 9 lines → split the card across scenes |
| Main equations | 64–88 | `eq` 58 / `eqLarge` 72 | 12–15 px | 26–32 px | `eq` 64 |
| Diagram labels | 36–44 | 26 nominal, 75 literal sizes of 18–25 px | 4–5 px | 8–11 px | minimum 32; gate labels 36 |

**Conclusion:** the course cannot be legible on an upright phone at any sensible size (a 76 px heading is 15 px tall). The target is therefore **full-screen landscape on a phone**. At that scale, 32 px at 1080p gives about 14 px, the smallest comfortable reading size.

**[proposal] Acceptance:** render stills, downscale them to 844 × 475, and check that every label can be read. This test has not been run on a full class: only 8 v24 stills of B1_04 exist.

**Stress tests** (the hardest scene of each kind; data in `05-scene-redesign-plan.json` → `stressTests`, each scene tagged):

| Tag | Scene | Why |
|---|---|---|
| T1 | B9_01 scene 16 | longest text: a 301-character code block |
| T2 | B11_03 scene 7 | densest layout: 438 characters, 23 per second |
| T3 | B1_02 scene 15 | most complex sequence: 38 s, 5 cards, rotating axes |
| T4 | B12_02 / B12_03 scene 7 | most complex circuit: 12 gates on 4–6 wires |
| T5 | B2_01 scene 16 | densest equation: 276 on-screen characters, the most of any `mathFormula` scene (computed) |

**Observed in v24 frames** (B1_04 stills, 2026-12-23; full list in `01` §6.1): the recap Quick check shows its answer during the hold; the warm-up gets the hardware background; a cards stage and a notebook answer page are about 60% empty; the check card's "Topic:" hint repeats the header; the bookend presenter is not face E1. The question card and module-revision card render as designed.

**Fonts:** UI font `FONT.ui`, maths `FONT.math`, code `FONT.code` (`src/remotion/styles/fonts.ts`). The maths font must keep fractions, exponents (²³⁴), signs (−, not -) and ket notation; `T math` already switches to it.

## 5. Motion

| Token | Value | Use |
|---|---|---|
| `TRANS` | 7 frames (≈ 230 ms) | layout change (v24) |
| `prog(t, at, 8)` | ≈ 270 ms ease `bezier(0.33, 0, 0.2, 1)` | element reveal |
| Thinking bar | linear from the end of the question to the end of the hold | v24 work-in-progress; was the last 4 s only |

**Rules:**
- One visual change per narration sentence, using the scene cues.
- No camera moves, zoom loops or decorative pulses. v24 removed the presenter zoom loop and the equalizer bars.
- Results stay visible for at least 3 s.
- Animate only between values that are in the scene data.

## 6. Components

| Component | Where | Rule |
|---|---|---|
| Question card | `CheckStage` | heading + question (46 px, at most 3 lines) + options in a 2×2 grid, or a hint; thinking bar + "(n s)". Nothing of the answer before `holdEnd`. If `refersToVisual`, keep the figure on the board and put the card over the top 40% [proposal]. |
| Answer layout | stage named by `check.after` | steps revealed one per answer sentence; the final answer in amber |
| Equation row | `MathFormulaStage` | aligned on "="; the last row is the result (v24 work-in-progress) |
| Code card | `CodeCardStage` | fitted to its lines [proposal, G3]; active line highlighted; output panel only with verified output |
| Circuit | circuit stage | control dot cyan, target ⊕ violet [proposal]; gates highlighted in time order; single-wire circuits scaled 1.6× (S7) |
| Matrix | `kit.tsx` matrix | name on the left at equation size (G4, S2); truth tables get a header row (S10) |
| Module revision | `ModuleRevisionStage` (v24 work-in-progress) | 4 questions during the hold, answers revealed one per sentence |

## 7. Module visual direction checked against the lessons

Counts are scenes per module, from `09-animation-storyboards.json` → `moduleSceneMix`.

| Module | Your direction | What the lessons actually contain | Note |
|---|---|---|---|
| B1 | complex plane, vectors, rotations | geometry 20, rows 13, strip 11, cards 20 | fits; geometry and rotation stages exist (hand plans `scripts/masterclass/B1_0N.ts`) |
| B2 | distributions, normalisation | cards 27, notebook 7, mathFormula 6, bars 2, measurement 2 | few bar scenes; G6/S1 apply |
| B3 | energy levels, interference | cards 48, mathFormula 8, measurement 3 | `levels` stage exists (`stages.tsx`) but is rarely used; no new diagrams without scene data |
| B4 | amplitudes, measurement | cards 45, mathFormula 11, measurement 5, bars 5, bloch 4 | G6 most visible here (B4_04) |
| B5 | Boolean logic, gates | cards 43, codeCard 5, matrixDisplay 2 | truth tables (S10) |
| B6 | gates, state changes | matrixDisplay 7, bloch 6, circuit 4 | G4 labels |
| B7 | registers, tensor products | mathFormula 11, bars 6, circuit 6 | — |
| B8 | CNOT, controlled phase, truth tables | mathFormula 12, circuit 5, bars 5 | control/target colours |
| B9 | circuits, execution order | mathFormula 11, circuit 6, codeCard 3 | T1 stress scene (B9_01 s16) |
| B10 | Python, Git, Qiskit | **codeCard 19**, cards 38 | G3; code verified with Qiskit 2.6 (1 output differs: B10_01 seg_09) |
| B11 | teleportation stages | cards 42, circuit 6, codeCard 5, protocol **1** | only one protocol scene exists (S8); a timeline needs the scenes' own step labels |
| B12 | oracles, measurement outcomes | cards 64, mathFormula 10, circuit 6 | T4 stress scenes |

These descriptions guide styling only. No scene gets a diagram its data does not support.
