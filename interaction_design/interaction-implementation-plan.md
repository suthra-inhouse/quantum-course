# Implementation plan: topic-level interactions for the 38 Beginner classes

Prepared 2026-12-23 for the implementer (Antigravity). **This is a specification. No scene file, voice file, render code or video has been changed.**

The design itself is in the other files in this folder:

| File | What it holds |
|---|---|
| `course-topic-inventory.json` | 12 modules, 38 classes, every segment with its role, objective, key points, source files, slides and video window |
| `interaction-plan.json` | per class: opening recall → one interaction per topic → end-of-class block; plus 12 module revisions |
| `question-bank.json` | all 368 questions (330 topic + 38 end-of-class), the 37 opening recalls and the 12 module revisions |
| `instructor-interactions.md` | the same plan as a readable script, class by class |
| `interaction-validation-report.md` | coverage, verification results, open review items |
| `build_interaction_plan.py`, `render_docs.py` | regenerate all of the above from the project files (`python interaction_design/build_interaction_plan.py && python interaction_design/render_docs.py`, run from `quantum-course/`) |

---

## 1. What exists today, and what changes

Every one of the 330 teaching segments already ends with one knowledge check (`pause_question`, or `pause_check` in B1_01), and every class ends with a "Quick check" in its recap. So no topic is missing an interaction. What changes is how each check is delivered:

| Today (measured) | Planned |
|---|---|
| Thinking hold is a fixed 4.6 s for every question (`_render_v2x/scripts/beginner_notepad.ts:79`) | 6–25 s by question type (Phase 5 ranges); 15 long holds also say "pause the video" |
| 254 of 368 checks open with "Pause: …". The project's own rule forbids that (`src/agentic/prompts.ts` rule 7) | varied, prerecorded-safe lead-ins (`LEADS` in `build_interaction_plan.py`) |
| 38 recap Quick checks have no question card and no hold (answer starts 0.65 s after the question, or with no question sentence at all) | same question card and hold as the topic checks |
| 5 checks lose their hold entirely: the question is phrased as a statement (B1_02 ×3), or `splitSentences` glues the answer onto the question (B2_02 seg_02 "…same amount? No.", B11_03 recap "…success rate? Average them.") | spoken question restored (✱ wording to approve) |
| 1 card shows its own answer during the hold (B9_03 seg_02 "Cheapest route: what is the ground state?") | new card text (✱) |
| 32 questions say "this circuit", "the same state", … while the card hides that figure | keep the figure, or a reduced copy, on the card during the hold |
| No conditional feedback, misconception note, summary or transition around the check | added where they help (see section 3) |
| No warm-up from the previous class, no module revision | 37 opening recalls, 12 module revisions, all reusing questions already asked |

The answers themselves do not change. Every answer comes from the rendered scene and was checked (see the validation report).

---

## 2. Step 0: make one lesson render identically before changing anything

These are known from `visual-plan.md` section 2.5 and still apply:

- `_render_v22/tools/`, `_render_v23/tools/` and `output/lipsync_work/` are empty inside the render trees. The renderer needs `tools/voice/woman/<id>_woman.wav` and `.cues.json`, `tools/voice/ceo/<id>_sentences.json` and `output/lipsync_work/E1/<id>_presenter.mp4`. These exist only at the `quantum-course/` top level.
- `worker.sh`, `redo_v23.sh`, `start_renders.ps1` and `START_RENDERS.cmd` hard-code `d:/charan_technologies/...`, which no longer exists.
- Six lessons (B3_02, B4_03, B4_04, B6_01, B8_02, B12_01) have corrections only inside `_render_v23/lectures_workspace/notepad/`. Rebuilding from `course_content/` brings their errors back. For this plan the check scenes themselves are identical in `course_content/` and in the rendered files (checked for all 368, 0 differences), but the other scenes of those six lessons are not.

**Do this first:**

1. Use `_render_v23` as the only render tree. Copy the 26 v22-rendered lessons' scene files into it, unchanged.
2. Restore the voice, sentence and presenter inputs into that tree, and make the paths relative.
3. Port the v23-only fixes of those six lessons back into `course_content/`, or stop rebuilding from `course_content/` for them.
4. Re-render one unchanged lesson and compare it with the delivered MP4: same duration ±0.05 s, and same frames at 10 points.

---

## 3. The interaction sequence (per topic)

Field names refer to `question-bank.json`. The sequence after the topic's teaching scenes:

| # | Step | Source | Field |
|---|---|---|---|
| 1–2 | explanation and example | existing teaching scenes, unchanged | none |
| 3–4 | lead-in, then the spoken question | lead from phrase bank, plus the lesson's own question (any context sentence kept, "Pause:" removed) | `instructorQuestionNarration` |
| 5 | question card | existing `subheading` (or `formula` for recap checks) | `onScreenQuestion` |
| 6 | thinking hold | Phase 5 table, below | `thinkingSeconds`, `invitePause`, `thinkingPrompt` |
| 7–8 | reveal and reasoning | short reveal lead + the lesson's own answer sentences and steps | `explanationNarration`, `answerSteps` |
| 9 | misconception | `plan.json → misconceptions`, matched to the topic by shared words; 101 of 114 placed | `misconceptionFeedback` |
| — | conditional feedback | phrase bank, only for questions where the viewer produces an answer (181 items) | `conditionalFeedback` |
| 10 | summary | the first key point from `plan.json` that the answer did not already say; spoken only when it has no notation | `summaryNarration`, `summaryOnScreen` |
| 11 | transition | "Next: \<next segment title\>" in varied forms; the last topic leads into the recap | `transitionNarration` |

**Thinking time by type** (seconds; starts after the last word of the question, when the card is fully visible):

| Type | Hold | Type | Hold |
|---|---|---|---|
| Quick recall | 6 | Predict the outcome, Practical application, Explain in your own words | 12 |
| True or false, Visual identification | 8 | Find the mistake, Circuit interpretation, Code prediction | 15 |
| Conceptual, Compare and contrast, Fill in the blank | 10 | Code debugging | 20 + "pause the video" |
| Mathematical calculation | 15 / 20 / 25 by the number of arithmetic steps; 20 and over adds "pause the video" | Module revision | 30, plus "pause the video" |

**Phrase banks** are in `build_interaction_plan.py` (`LEADS`, `THINK`, `REVEAL`, `FEEDBACK`, `SUMMARY_LEAD`, `TRANSITIONS`, `TO_RECAP`). They rotate so that no class repeats a lead back to back. None of them claims to see, hear or receive the viewer's answer, and none names a brand. Change wording there and regenerate; don't hand-edit the JSON.

**Per class:**

- **Opening recall:** after the title scene (`seg_01_s1`), reuse the previous class's end-of-class question, with an 8 s hold. 37 classes have one; B1_01 has none because nothing has been taught yet. For 11 classes the question comes from the previous module.
- **End of class:** the recap (kept), then the Quick check as a cumulative challenge (now with a card and hold), then the outro's "Practise:" task as take-home work (no answer is revealed: the source has none), then the outro's next-class line (kept).
- **Module revision:** in the module's last class, after the challenge and before the outro. It lists each class's end-of-class question (2–4 items), invites the viewer to pause, then reveals the answers one by one. Only material already taught is used, by construction.

---

## 4. Code changes (all in `_render_v23`)

| # | File | Change | Why |
|---|---|---|---|
| C1 | `src/tools/ttsTool.ts` `splitSentences` (lines 41-43) | never merge a short fragment into a previous sentence that ends with `?` | this merge removed the hold in B2_02 seg_02 and B11_03 recap |
| C2 | `scripts/beginner_notepad.ts:75-80` | hold = `scene.thinkSeconds ?? 4.6`; treat a scene with `heading` starting "Quick check" as a check too | type-based holds; recap checks get a hold |
| C3 | scene schema (`SchemaValidator.ts`, `authored.ts`) | allow `thinkSeconds`, `invitePause`, `refersToVisual` on check scenes, and a new `warmup` role for the recall scene | carry the plan into the renderer |
| C4 | `src/remotion/masterclass/stages.tsx` `CheckStage` (lines 787-820) | the ring runs from the end of the question to `holdEnd` (today it animates only the last 120 frames, 4 s); its number counts real seconds; show "Pause the video if you need more time" when `invitePause`; when `refersToVisual`, draw the scene's previous figure reduced above the card | thinking time must be visible and honest; 32 questions need their figure |
| C5 | `scripts/render_masterclass.ts:369-375` and `MasterClass.tsx:121-124` | recap Quick checks get the check segment (question card until `holdEnd`, then the answer layout) | today they show the answer layout from the start |
| C6 | `stageCues` of every changed check scene | shift by the number of sentences added before the answer, so step k still appears with its own sentence | the lead and the restored questions add sentences in front |
| C7 | SRT generation (`render_masterclass.ts:482`) | check that no caption block containing answer text starts before `holdEnd` | captions must not reveal the answer early |
| C8 | `prompts.ts` rule 7 / `SchemaValidator` | add a hard check: a `pause_question` narration may not start with "Pause" | stops the old opener coming back |

Bump the `layout` part of the render hash after C4/C5, as `CLAUDE.md` requires, or unchanged storyboards are skipped.

---

## 5. Data changes

Write a small script (`apply_interactions.ts`) that reads `question-bank.json` and `interaction-plan.json` and, for each class:

1. **Topic checks:** replace the check scene's `narration` with these parts, joined in order:
   - `instructorQuestionNarration`
   - `thinkingPrompt`, if any
   - `explanationNarration`
   - `conditionalFeedback`, if any
   - `misconceptionFeedback.narration`, if any
   - `summaryNarration`, if any
   - `transitionNarration`, if any

   Also set `thinkSeconds`, `invitePause` and `refersToVisual`, and replace `subheading` where `onScreenQuestion` differs (B9_03 seg_02).
2. **Recap Quick checks:** do the same, and give the scene a `subheading` equal to `onScreenQuestion`, so the card has text.
3. **Opening recall:** insert a `pause_question` scene after `seg_01_s1` with section "Warm-up", using `heading` "From last class", `subheading` and `steps` from the recall item.
4. **Module revision:** insert a scene in the last class of each module before the outro. Its card lists the items; after the hold, each answer is revealed one per sentence.
5. Write `course_content/` and the `_render_v23` scene file the same way, so a rebuild keeps the change (see step 0.3).

**Do not record yet** any line still marked as needing a writer:

- 87 summaries whose key point needs a spoken form (`verification.stillNeeds`)
- 5 transitions into titles with notation (B7_01 seg_08, B8_01 seg_08, B8_03 seg_07, B9_01 seg_07, B9_03 seg_03)
- all 101 misconception lines (`reviewNote`)
- the 6 ✱ rewordings

Leave those parts out of the narration until they are written. Everything else can go ahead.

---

## 6. Voice, presenter and render

1. **Voice:** for every changed class, run `scripts/edge_voice.ts <class>`. It uses the free Edge voice en-US-JennyNeural at the course pace, and writes `tools/voice/woman/<class>_woman.wav` and `.cues.json`. Check that the cue after each question has `pause` equal to `thinkSeconds`.
2. **Presenter:** rerun the E1 lip-sync (`tools/lipsync/`, MuseTalk) for every changed class.
   - It runs at about 3.5× real time on the RTX 4060 (`CLAUDE.md`). For roughly 612 minutes of new video, that is about 36 hours.
   - On 16 Dec, Windows app control blocked Python for this step **[log]**. Confirm the uv Python 3.11 still runs before starting.
3. **Render:** `npx tsx scripts/render_masterclass.ts <class>` in `_render_v23`. It took about 12 min per class (`progress.txt`), and longer classes will take more.
4. **QA:** run `qa_new.mjs` and the checks in section 7. Install the videos only after every check passes. Keep the 18-12-2026 videos as the fallback.

**Pilot first:** B1_02. It has three restored questions, one restored recap check, two figure references and an opening recall, so it exercises every change. Review it with the user before running the other 37.

---

## 7. Acceptance checks (per class)

| Check | How |
|---|---|
| No early reveal | grab frames at `holdEnd − 0.5 s` for every check. The board shows only heading, question, hint and ring (plus the reduced figure where `refersToVisual`). No answer step, no highlight. |
| Captions | no SRT block with answer text starts before `holdEnd` |
| Hold length | silence after each question = `thinkSeconds` ± 0.15 s (from the cue file) |
| Ring | spans the whole hold, and reaches 0 at `holdEnd` |
| Narration | no "Pause:" opener; no symbols (prompts.ts rule 2); no brand; no line claiming to see or hear the viewer |
| Answers | each revealed step matches `answerSteps` in `question-bank.json` |
| Duration | within ±10% of `newSeconds` in `_runtime.json` |
| Existing QA | `qa/<id>/report.txt` clean: loudness about −16 LUFS, no black frames, no empty boards |
| Lip-sync | mouth-vs-loudness peak at lag 0 ± 3 frames (as measured for B1_01) |

---

## 8. Decisions for the course owner before production

1. **Length.** The full design adds about **198 min (+47%)**: 418.2 → 616.0 min (updated 2026-12-23 after module revisions switched to spoken answers and every *Explain in your own words* item invites a pause; opening recalls 23.9 min, module revisions 15.8 min). Earlier breakdown of the parts:

   | Part | Minutes |
   |---|---|
   | Longer holds | 47 |
   | Opening recalls | 23 |
   | Lead-ins | 21 |
   | Transitions | 21 |
   | Misconception lines | 18 |
   | Summaries | ~19 |
   | Reveal leads | 13 |
   | Feedback | ~12 |
   | Module revisions | rest |

   Options that keep every requirement:
   - holds at the bottom of each Phase 5 range: saves about 14 min
   - spoken transitions only where the next segment opens cold: the header already names the section
2. **Approve the six ✱ rewordings:** B1_02 seg_07, seg_10, recap; B2_02 seg_02; B9_03 seg_02; B11_03 recap.
3. **Take-home tasks:** keep the 38 outro "Practise" tasks without answers, or have worked answers written and reviewed.
4. **Misconception lines and summaries:** these need a writer pass (section 5).
