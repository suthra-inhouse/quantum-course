# Interaction validation report: Beginner course B1–B12

Prepared 2026-12-23. Every figure below is measured from the project files by `build_interaction_plan.py` / `render_docs.py`, or comes from the hand review described in section 4. **No video, scene file or voice file has been modified, recorded or rendered.**

## 1. Coverage

| Measure | Value |
|---|---|
| Expected classes | 38 (B1–B12) |
| Classes located | 38 of 38, each with its video, rendered scene file, voice cue file, `plan.json` and segment files |
| Segments | 406: 38 class openers (title, motivation, "By the end, you will…"), **330 teaching topics**, 38 recap-and-close segments |
| Total verified topics | **330**: each is one `plan.json` segment, cross-checked against the rendered scene file (same segment ids, same order, in all 38 classes) |
| Existing interactions | 368 (one per topic, plus one recap Quick check per class) |
| Existing interactions retained unchanged | 0 |
| Existing interactions improved | 368: every one gets a type-based hold and the new delivery sequence; 254 also lose the "Pause:" opener |
| Corrections in the second pass (2026-12-23) | 2 tasks re-typed as calculations; 8 either-or questions made multiple choice (options from the question itself); 25 answers restated with their verdict; `refersToVisual` and module-revision `spokenAnswer` fields added |
| Existing end-of-class parts retained | 38 recaps, 38 outro next-class lines, 38 outro "Practise" tasks (kept as take-home work) |
| New interactions proposed | 49: 37 opening recalls (B1_01 has none) and 12 module revisions. Both reuse questions already asked and checked. |
| Topics missing interactions | 0 |
| Items needing expert or editorial review | 6 rewordings ✱; 101 misconception lines; 87 summaries needing a spoken form; 5 transitions into titles with notation (details in section 5) |
| Missing source files | none for the 38 classes (section 6) |
| Estimated additional runtime | **+197.8 min (+47.3%)**: 418.2 → 616.0 min (section 7) |

## 2. Inventory by module

| Module | Title (`curriculum.json`) | Classes | Topics |
|---|---|---|---|
| B1 | The Mathematics of Quantum States | B1_01–B1_04 | 36 |
| B2 | Probability & Statistics for Quantum Computing | B2_01–B2_02 | 18 |
| B3 | Quantum Physics for Computing | B3_01–B3_03 | 25 |
| B4 | Qubits & Superposition | B4_01–B4_04 | 31 |
| B5 | Computing Toolkit: Logic, Optimization & Python | B5_01–B5_03 | 25 |
| B6 | Single-Qubit Gates & Measurements | B6_01–B6_03 | 28 |
| B7 | Two-Qubit States & Entanglement | B7_01–B7_03 | 27 |
| B8 | Two-Qubit Gates, Observables & Multi-Qubit States | B8_01–B8_03 | 28 |
| B9 | Universal Gates & the Quantum Circuit Model | B9_01–B9_03 | 27 |
| B10 | Quantum Programming with Qiskit & Cloud Platforms | B10_01–B10_03 | 27 |
| B11 | Quantum Protocols | B11_01–B11_03 | 26 |
| B12 | First Quantum Algorithms & the Quantum Landscape | B12_01–B12_04 | 32 |

Topic titles, objectives, key points, slides and video windows for all 330 topics are in `course-topic-inventory.json`.

**Sources used.** These are the files the delivered videos were rendered from, not the working copies:

- **Scenes:** `_render_v22` for 26 lessons, `_render_v23` for 12 (`visual-plan.md` 2.1).
- **Timings:** `tools/voice/woman/<id>_woman.cues.json`. For B4_04 the render used `_render_v23/overrides/`.
- **Plans:** `course_content/<module>/<id>/plan.json`.

Topic titles were never guessed from lesson numbers.

## 3. Existing interactions: what was measured

| Finding | Count | Evidence |
|---|---|---|
| Thinking hold of exactly 4.6 s after the question | 327 of 368 checks: 326 topic checks and the B1_01 recap | cue gaps; rule at `beginner_notepad.ts:79` |
| No hold at all (no sentence ends with "?") | 3 topic checks: B1_02 seg_07, B1_02 seg_10, B2_02 seg_02. Also 2 recap checks: B1_02, B11_03. | cue files |
| Hold of only 0.65 s: scene not treated as a check | 36: 35 recap Quick checks and B12_04 seg_06 (a `comparison` scene) | cue gaps; the hold rule covers only `pause_question`/`pause_check` |
| Hold silently lost because `splitSentences` glued a short answer onto the question | 2 (B2_02 seg_02 "…same amount? No."; B11_03 recap "…success rate? Average them.") | cue text; `ttsTool.ts:41-43` |
| Openers "Pause: …" (forbidden by `prompts.ts` rule 7) | 254 of 368 | first cue of each check |
| Question card gives the answer during the hold | 1 (B9_03 seg_02) | card text vs. final step |
| Question refers to a figure the card hides ("this", "the same") | 32 | card and question text; `CheckStage` draws only the card |
| Countdown ring covers only the last 4 s of the hold | all holds | `stages.tsx` CheckStage, `holdStart = holdEnd − 120` frames |
| Question card truncated (more than 3 lines) | 0 (longest card 110 characters) | `CheckStage` wraps to 3 lines |
| Check text in `course_content/` differs from the rendered scene | 0 of 368 | narration and subheading compared |

The early-reveal check also flagged four items that turned out to be false positives:
- B4_03 seg_02 and B7_01 recap: these are "X or Y?" questions, so the answer word is one of the options.
- B5_01 recap: the Toffoli output equals its input.
- B12_03 recap: 011 is one of the measured runs, and it equals s by coincidence.

## 4. Scientific and educational accuracy

**Every one of the 368 answers was checked. None was found wrong.**

- **Recomputed by script:** 49 on-screen equations in 32 items, all within rounding. There were 0 mismatches.
- **Re-derived by hand (2026-12-23):** every numeric answer the script could not parse. Examples:
  - (1+i)² = 2i and 1/(1+i) = 0.5 − 0.5i
  - the Bayes posterior 0.0095/0.059 ≈ 0.16
  - ⟨X⟩ ≤ 0.6 from ⟨X⟩² + ⟨Y⟩² + ⟨Z⟩² ≤ 1
  - cos²60° = 0.25
  - YX = −iZ
  - 270°/45° = 6 T gates
  - 0.99²⁰ ≈ 0.82 and 0.99¹⁰⁰ ≈ 0.37
  - 2⁵ × 16 GB = 512 GB
  - the H = Z₁Z₂ − Z₁ ground state |01⟩ at −2
  - (97+96+95+95)/4 = 95.75%
  - Simon's s = 011 from y = 011, 100
  - 011 ⊕ 110 = 101
- **Context-dependent answers:** read against the scenes they refer to. B7_03 seg_07 uses the state (|00⟩+|01⟩+|11⟩)/√3. B9_01 seg_02's circuit has H and X in one column, then CNOT, so its depth is 2. B4_04 seg_03 uses the spread 300 ± 15 that the lesson derives itself.
- **Conventions checked:**
  - Qiskit bit order: '01' ↔ |10⟩, '011' ↔ |110⟩, '110' ↔ |011⟩, s = 0110 with q0 rightmost
  - tensor order in ⊗ products
  - operator order (X then S is undone by S† then X; X then H is H·X; U = (I⊗Z)·CNOT·(H⊗I))
  - U(π, 0, π) = X
  - teleportation corrections (m1 → X, m0 → Z)
  - superdense coding '10' → Z → |Φ⁻⟩, printed '10'
  - CHSH: S = 2.4 rules out classical; S = 1.9 ± 0.05 does not
- **Conceptual answers:** the final answer was checked against the lesson's own statements and standard results. The reasoning steps are the rendered scene's own.

**Statuses in `question-bank.json`:**

| Status | Items | Meaning |
|---|---|---|
| `answer_verified_rederived` | 73 | numeric answers recomputed by script or re-derived by hand |
| `answer_verified_checked` | 289 | other answers checked as described above |
| `answer_verified__new_wording_needs_approval` | 6 | answer verified; the wording is new and needs approval |

**Grounding.**

- **Questions and answers:** every question, answer and reasoning step comes from the rendered lesson, which cites its slides (`source.slides`). Nothing new was introduced, so no question uses a concept before its class teaches it.
- **Opening recalls and module revisions:** these reuse questions from earlier classes, so they use only material already taught.
- **New text:** limited to lead-ins, thinking prompts, conditional feedback, transitions, summaries (taken from `plan.json` key points) and misconception lines (taken from `plan.json` misconceptions).
- **Speakability:** narration was kept free of notation. Where a key point or a title needs notation, the spoken line was left for a writer instead of guessed.

**Prerecorded-safe language.** No generated line claims to see, hear or receive the viewer's answer: a search for such phrases finds 0 hits. All feedback is conditional ("If you reached this answer, well done.").

**Branding.** The project rule (`CLAUDE.md`: "Scripts are unbranded") forbids company or lab names in narration and on-screen text. The request names "Quantum Nova Labs", but that name appears in none of the generated narration. A search for brand names finds 0 hits.

## 5. Items that need review before recording

1. **✱ New wording (6).** The answers are verified; the wording needs approval:

   | Item | Change |
   |---|---|
   | B1_02 seg_07 | "What do you get when we reverse the order and compute the inner product of b with a?" |
   | B1_02 seg_10 | "What happens if we measure ket plus in the basis of ket plus and ket minus instead?" |
   | B1_02 recap | "Can you normalise the vector one, i?" |
   | B2_02 seg_02 | Question split from its answer: "…by the same amount?" then the hold, then "No." |
   | B11_03 recap | Question split from its hint: "What is the overall success rate?" then the hold, then "Average them." |
   | B9_03 seg_02 | New card: "Delivery routes: what does the ground state represent?" |
2. **Misconception lines (101).** Each comes from the class's `plan.json` and is matched to the topic it shares the most words with. A writer should tie each one to the topic's reasoning (`reviewNote`). 13 of the 114 listed misconceptions did not match any topic well enough and were left out.
3. **Summaries (87).** Every key point the answer did not already state uses notation, so the spoken form must be written. The on-screen text is ready.
4. **Transitions (5).** The next topic's title contains notation: B7_01 seg_08, B8_01 seg_08, B8_03 seg_07, B9_01 seg_07, B9_03 seg_03.
5. **Take-home tasks (38).** The outro "Practise" tasks have no answers in the source. Either keep them as take-home work or have worked answers written and reviewed.
6. **Related source issues** from `visual-plan.md`. They are not part of any question, but should be fixed in the same pass:
   - S9: B4_04 scene 2 shows `shots: 100` while the narration says 1024.
   - G6: 20 measurement scenes talk about shots but show fixed probabilities.

## 6. Source files

- **Present for all 38 classes:** the video, the rendered scene file, the voice cue file, `plan.json` and `seg_NN.json`.
- **Outside the 38:** `course_content/I1/I1_01/` (Intermediate) and stray voice files in `assets/` (`B2_03`, `A2_01`, `P1_*`, `P2_02`, `B1_0x_ceo`). There is no B2_03 lesson in `curriculum.json`.
- **Missing for re-rendering** (not for this plan): the render trees lack their `tools/` and lip-sync inputs, and the scripts point at an old folder (`interaction-implementation-plan.md` section 2).

## 7. Runtime estimate

**Method:**

- Added words ÷ the measured speech rate (133.2 words per minute of speech, from the cue files of the rendered voice).
- Plus 0.65 s for each added sentence (the course pace).
- Plus (new hold − measured hold).

These are estimates until the voice is generated. Measured check (snapshot 2026-12-23 17:40): the rollout has re-voiced 8 classes. Their audio grew by 2,150.5 s in total, against an estimate of 2,381.7 s for the same classes (90%). The rollout leaves out the misconception lines, so the measured figure is expected to be lower.

| Class | Measured growth (s) | Estimate (s) |
|---|---|---|
| B1_01 | 271.2 | 294.0 |
| B1_02 | 269.5 | 303.7 |
| B1_03 | 223.2 | 247.0 |
| B1_04 | 284.7 | 333.3 |
| B2_01 | 297.4 | 306.0 |
| B2_02 | 301.4 | 344.5 |
| B3_01 | 225.3 | 258.7 |
| B3_02 | 277.8 | 294.5 |

| Module | Classes | Now (min) | Added (min) | New (min) | Change |
|---|---|---|---|---|---|
| B1 | 4 | 44.0 | +19.6 | 63.6 | +45% |
| B2 | 2 | 25.5 | +10.8 | 36.3 | +43% |
| B3 | 3 | 34.1 | +15.1 | 49.2 | +44% |
| B4 | 4 | 39.8 | +19.0 | 58.8 | +48% |
| B5 | 3 | 33.3 | +16.2 | 49.4 | +49% |
| B6 | 3 | 34.1 | +15.4 | 49.6 | +45% |
| B7 | 3 | 32.7 | +16.1 | 48.8 | +49% |
| B8 | 3 | 34.4 | +16.1 | 50.5 | +47% |
| B9 | 3 | 33.2 | +15.7 | 48.9 | +47% |
| B10 | 3 | 31.2 | +18.1 | 49.3 | +58% |
| B11 | 3 | 31.1 | +15.6 | 46.7 | +50% |
| B12 | 4 | 44.7 | +20.0 | 64.8 | +45% |
| **All** | **38** | **418.2** | **+197.8** | **616.0** | **+47.3%** |

**Breakdown:**

- Opening recalls: 23.9 min.
- Module revisions: 15.8 min.
- Using the shortest thinking time in every range would save 12.3 min (330 items with a fixed range; the other 87 items keep their length: 55 invited pauses, 20 practical-application items and 12 module revisions).

Per-class figures are in `_runtime.json`. B11_03 (+64%), B4_04 (+64%) and B10_03 (+62%) grow the most: they end a module, so they carry its revision.

**Question variety** (368 items):

| Type | Items |
|---|---|
| Conceptual understanding | 80 |
| Mathematical calculation | 69 |
| Predict the outcome | 55 |
| Explain in your own words | 40 |
| True or false | 35 |
| Practical application | 20 |
| Compare and contrast | 16 |
| Circuit interpretation | 13 |
| Code prediction | 12 |
| Multiple choice | 8 |
| Visual identification | 6 |
| Find the mistake | 5 |
| Fill in the blank | 4 |
| Code debugging | 3 |
| Quick recall | 2 |

- Every class uses 4–8 types, and no class has more than 3 questions of the same type in a row.
- The 8 multiple-choice items use only the alternatives each question names. No new distractors were written.
- Holds:

  | Hold (s) | 6 | 8 | 10 | 12 | 15 | 20 | 25 |
  |---|---|---|---|---|---|---|---|
  | Items | 2 | 41 | 108 | 115 | 87 | 14 | 1 |

  55 items also invite the learner to pause the video: every *Explain in your own words* item (40) and every hold of 20 s or more (15).
- Statuses: 289 `answer_verified_checked`, 73 `answer_verified_rederived`, 6 `answer_verified__new_wording_needs_approval`.

The status of the rollout that started on 2026-12-23 is reported in `../course_redesign/01-course-audit.md` §7.

## 8. Not done

- No scene file, voice, presenter video, caption or render was changed or produced.
- The 87 summaries, 5 transitions and 101 misconception lines still need writer attention.
- The runtime figures are estimates until the voice is generated.
