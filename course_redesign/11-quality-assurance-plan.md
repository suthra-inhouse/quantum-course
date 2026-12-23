# 11 — Quality assurance plan

Each gate has an automated check where one exists, plus a manual sample. A class can be published only when every gate passes. **Status** shows what exists today:

- **automated:** a tool in this package runs it.
- **manual:** needs a person or a frame review.
- **to build:** the check is specified but not written yet.

## Gates before voicing (no render needed)

| Gate | Check | Tool | Status | Pass condition |
|---|---|---|---|---|
| QA-1 Source integrity | The rollout base equals the rendered scene files (`_render_v22`/`_render_v23`) | `tools/check_applied_interactions.py` (extend with the A1 comparison) | to build (the comparison was run once by hand: 8 classes differ) | 0 differences |
| QA-2 Interaction data | Every planned check scene has `thinkSeconds` as in the plan, options where planned, `refersToVisual`, exactly one long pause after a sentence ending in "?", no question merged with its answer, no unapproved wording, no voiced notation, no "yes-or-no" lead on other types, no banned phrase ("I can see", "most of you", "I received", brand names) | `tools/check_applied_interactions.py` | automated | all finding counts 0 (2026-12-23 snapshot: 9 kinds non-zero; see `qa/applied-interactions-check.json`) |
| QA-3 Renderer plan | Every planned check, warm-up and revision gets a `check->` layout | `PLAN_ONLY=1 npx tsx scripts/render_masterclass.ts <id>` + checker | automated | `no_question_card` = 0 (today 10) |
| QA-4 Scientific answers | Equations recomputed; numeric answers re-derived; conventions (Qiskit bit order, tensor order, CHSH bounds) | `interaction_design/build_interaction_plan.py` (`check_equations`), reviewer | automated + manual (done 2026-12-23: 368/368 correct) | 0 equation failures; any new or changed item re-reviewed |
| QA-5 Reveal sync | For each check, answer step *k* appears at or after the sentence that states it | to build: compare `stageCues` with sentence text | to build | 0 early steps |
| QA-6 Code | Displayed output equals real output | `tools/verify_code_cards.py` | automated: 2 run and match; 21 blocked (no Qiskit/NumPy, D7); 6 fragments need their setup cards; 9 not Python | every Python card executed or explicitly marked illustrative on screen |
| QA-7 Grounding | No new topic, number or claim: new text only in leads, feedback, transitions and summaries from `plan.json` key points | `build_interaction_plan.py` (answer text comes from scene data) + reviewer | automated + manual | reviewer sign-off on ✱ and ✎ lines |
| QA-8 Brand and rules | No brand name in narration or scene text; no "Foundations/Basics/Prerequisites" heading | `grep -RniE "quantum nova\|qnova\|prerequisite\|foundations\|basics" lectures_workspace/notepad` | automated (command) | 0 hits |

## Gates after voicing

| Gate | Check | Tool | Pass condition |
|---|---|---|---|
| QA-9 Voice/scene alignment | Number of cues = number of sentences; sentence *i* text identical; every check's hold ≥ `thinkSeconds` − 0.2 s | checker (`voice_out_of_date`) + `render_masterclass.ts` alignment warning | no warning |
| QA-10 Hold placement | The hold starts after the last word of the question (cue end) and the answer starts after `holdEnd` | cue file | 368 + 37 + 12 holds correct |
| QA-11 Runtime | Class length within ±10% of `_runtime.json` | ffprobe | in range. Snapshot: B1_01 estimate +290.7 s, re-voiced +271.2 s (the rollout left out misconception lines) |

## Gates after rendering (frames: `STILLS=all`, plus 3 extra frames per check scene: question start, mid-hold, first answer step)

| Gate | Check | Pass condition |
|---|---|---|
| QA-12 No early reveal | Mid-hold frame: no answer text in the card, captions, stage, highlights or code output | 0 hits (manual on all checks; automated text diff of card vs answer in the plan) |
| QA-13 Legibility | Frames downscaled to 844 × 475 (phone in landscape): every label readable; no text under 26 px at 1080p | all G4 scenes and stress tests T1–T4 pass |
| QA-14 Layout | Nothing clipped or overlapping; board fill; no hardware image inside the board on teaching scenes (G1); no string longer than 12 characters twice in a frame (G2); code card ≤ 20% empty (G3); notepad ≤ 60% blank, pen off the ink (G5) | per `05-scene-redesign-plan.json` render checks |
| QA-15 Presenter | Face E1 on every frame where a presenter shows (D3); lips in sync: mouth vs. loudness correlation peaks at lag 0 ± 3 frames (method in `CLAUDE.md`) | 5 sample points per class |
| QA-16 Contrast | Text vs. background ≥ 4.5:1 (≥ 3:1 for ≥ 24 px bold) | `qa/contrast.json` (all palette tokens pass on #081524 and #11283D); re-check on any new colour |
| QA-17 Audio | loudnorm −16 LUFS ±1; no clipping; silence during holds is silence | ffmpeg `ebur128` |
| QA-18 Captions | `.srt` cue count = voice cues; no notation the voice did not say | script |
| QA-19 Playback | One full manual watch per pilot class; 3 random scenes per other class | sign-off |

## Reporting

- Each run writes `qa/applied-interactions-check.json` and `qa/code-cards.json`, plus the render QA outputs.
- `12-coverage-report.csv` is regenerated by `build_package.py`. Its `rollout` and `rollout_issues` columns show each item's state.
- Never report a class as validated unless gates QA-1 to QA-19 passed on its rendered file.
