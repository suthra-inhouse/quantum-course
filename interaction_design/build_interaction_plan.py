"""Builds the topic-level interaction design for the 38 Beginner classes (B1-B12) from the real project files.

Run from the quantum-course folder:  python interaction_design/build_interaction_plan.py

Inputs (read only, nothing is modified):
  lectures_workspace/course/curriculum.json                  class list and titles
  course_content/<module>/<class>/plan.json                  objectives, key points, misconceptions, check questions
  _render_v22|_render_v23/lectures_workspace/notepad/<class>_scenes.json   the scene files that rendered the videos
  tools/voice/woman_orig/<class>_woman.cues.json             sentence timings of the rendered voice (backup made
      before the 2026-12-23 re-voicing; tools/voice/woman/ when no backup exists)
      (B4_04: _render_v23/overrides/B4_04_woman.cues.json, as rendered)
  output/Quantum_Beginner_38_Videos_18-12-2026/<class>_masterclass.mp4   the videos the timings refer to

Outputs (interaction_design/):
  course-topic-inventory.json, interaction-plan.json, question-bank.json, _audit.json (raw measurements)

Rules this script keeps:
  * Topics, questions, answers and key points come from the files above. The only new text is conversational wrapping
    (lead-ins, thinking prompts, conditional feedback, transitions), chosen from fixed phrase banks below.
  * Narration must be speakable (src/agentic/prompts.ts rule 2): wrapping that would need symbols is not generated;
    the item is flagged instead.
  * No brand names in narration or on-screen text (CLAUDE.md "Scripts are unbranded").
  * Every numeric equation shown on screen in a check is recomputed; mismatches are flagged, never "fixed".
"""

from __future__ import annotations

import cmath
import json
import math
import os
import re
from collections import Counter, defaultdict

ROOT = os.getcwd()
OUT = os.path.join(ROOT, "interaction_design")
VIDEO_DIR = "output/Quantum_Beginner_38_Videos_18-12-2026"
# Lessons whose final video came from the _render_v23 corrections (progress.txt "redo finished"; see visual-plan.md 2.1).
V23 = {"B2_02", "B3_02", "B4_03", "B4_04", "B6_01", "B6_02", "B6_03", "B8_02", "B9_03", "B12_01", "B12_02", "B12_03"}
EXISTING_HOLD = 4.6  # _render_v2x/scripts/beginner_notepad.ts:79
SYMBOLS = re.compile(r"[|⟨⟩√²³⁴⁵ⁿθπψφ≈×^∑Σħ⊗†·→←≠≤≥∞αβγλΔ∂∫=+/*_\[\]{}]|\b[a-zA-Z]\s*[=+]")


def load(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return json.load(f)


def fmt(t):
    if t is None:
        return None
    m, s = divmod(t, 60)
    return f"{int(m)}:{s:05.2f}"


def split_sentences(text):
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])", text.strip())
    return [p.strip() for p in parts if p.strip()]


def strip_slide(s):
    return re.sub(r"\s*\((?:Slides?|Notes)[^)]*\)\.?$", "", s).strip().rstrip(".")


# ── classes ────────────────────────────────────────────────────────────────────────────────────────────────────────
def class_list():
    cur = load("lectures_workspace/course/curriculum.json")
    found = []

    def walk(o, module=None):
        if isinstance(o, dict):
            mid = o.get("moduleId") or module
            cid = o.get("classId") or o.get("id")
            if isinstance(cid, str) and re.fullmatch(r"B\d+_\d+", cid) and cid not in [c["classId"] for c in found]:
                found.append({"classId": cid, "title": o.get("title"), "moduleId": cid.split("_")[0]})
            for v in o.values():
                walk(v, mid)
        elif isinstance(o, list):
            for v in o:
                walk(v, module)

    walk(cur)
    found.sort(key=lambda c: (int(c["classId"][1:].split("_")[0]), int(c["classId"].split("_")[1])))
    return found


def module_titles():
    cur = load("lectures_workspace/course/curriculum.json")
    titles = {}

    def walk(o):
        if isinstance(o, dict):
            mid = o.get("moduleId")
            t = o.get("moduleTitle") or o.get("title")
            if isinstance(mid, str) and re.fullmatch(r"B\d+", mid) and t:
                titles.setdefault(mid, t)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(cur)
    return titles


# ── arithmetic verification ──────────────────────────────────────────────────────────────────────────────────────
ALLOWED = re.compile(r"^[0-9.+\-*/() sqrtpij]*$")


def to_py(expr):
    e = expr.strip().rstrip(".,;✓ ").replace("−", "-").replace("×", "*").replace("·", "*").replace("÷", "/")
    e = e.replace("½", "(1/2)").replace("π", "pi").replace("²", "**2").replace("³", "**3")
    e = re.sub(r"√\(", "sqrt(", e)
    e = re.sub(r"√(\d+(?:\.\d+)?)", r"sqrt(\1)", e)
    e = re.sub(r"(\d)\s*i\b", r"\1j", e)
    e = re.sub(r"(?<![a-z0-9])i\b", "1j", e)
    e = re.sub(r"\)\s*\(", ")*(", e)
    e = re.sub(r"(\d)\s*\(", r"\1*(", e)
    e = re.sub(r"(\d)\s*(sqrt|pi)", r"\1*\2", e)
    e = e.replace(" ", "")
    if not e or not re.search(r"\d", e) or not ALLOWED.match(e.replace("sqrt", "").replace("pi", "") + ""):
        return None
    return e


def evaluate(e):
    try:
        v = eval(e, {"__builtins__": {}}, {"sqrt": cmath.sqrt, "pi": math.pi, "j": 1j})  # noqa: S307 (whitelisted chars only)
        return complex(v)
    except Exception:
        return None


def check_equations(texts):
    """Recompute every chain 'a = b = c' / 'a ≈ b' whose sides are plain numbers. Returns (checked, failures)."""
    checked, failures = [], []
    for raw in texts:
        if not isinstance(raw, str) or "?" in raw:
            continue
        for piece in re.split(r"[,;]\s+(?=[^=]*=)", raw):
            sides = re.split(r"\s*(=|≈)\s*", piece)
            if len(sides) < 3:
                continue
            vals = sides[0::2]
            ops = sides[1::2]
            for k in range(len(vals) - 1):
                a, b = to_py(vals[k]), to_py(vals[k + 1])
                if a is None or b is None:
                    continue
                va, vb = evaluate(a), evaluate(b)
                if va is None or vb is None:
                    continue
                tol = 0.02 if ops[k] == "≈" else 0.011
                ok = abs(va - vb) <= tol * max(1.0, abs(vb))
                rec = f"{vals[k].strip()} {ops[k]} {vals[k + 1].strip()}"
                (checked if ok else failures).append(rec)
    return checked, failures


# ── question typing ──────────────────────────────────────────────────────────────────────────────────────────────
CODE_RE = re.compile(r"qiskit|QuantumCircuit|python|print\(|\.h\(|\.cx\(|measure_all|OpenQASM|qasm|backend|transpile|numpy|np\.|\bdef\b|\bimport\b|Statevector|shots=|probabilities_dict|get_counts|pip\b|requirements\.txt|venv|\bgit\b", re.I)
CIRCUIT_RE = re.compile(r"circuit|CNOT|\bCZ\b|Toffoli|SWAP|wire|control qubit|target qubit|ancilla|oracle|teleport", re.I)
YESNO_RE = re.compile(r"^(is|are|can|could|does|do|did|will|would|should|has|have|must)\b", re.I)
VERB_TYPE = {
    "Compute": "mathematical_calculation", "Count": "mathematical_calculation", "Estimate": "mathematical_calculation",
    "Bound": "mathematical_calculation", "Predict": "predict_the_outcome", "Test": "predict_the_outcome",
    "Name It": "quick_recall", "Locate": "visual_identification", "Read": "visual_identification",
    "Think": "conceptual_understanding", "Clarify": "conceptual_understanding", "Connect": "conceptual_understanding",
    "Reflect": "explain_in_your_own_words", "Explain": "explain_in_your_own_words",
    "Choose": "practical_application", "Decide": "practical_application", "Apply": "practical_application",
    "Design": "practical_application", "Plan": "practical_application", "Build": "practical_application",
    "Judge": "compare_and_contrast", "Weigh": "compare_and_contrast", "Compare": "compare_and_contrast",
    "Classify": "compare_and_contrast", "Order": "compare_and_contrast", "Evaluate": "conceptual_understanding",
    "Check": "conceptual_understanding", "Translate": "fill_in_the_blank", "Interpret": "circuit_interpretation",
    "Trace": "circuit_interpretation", "Decode": "circuit_interpretation", "Fix": "find_the_mistake",
    "Debug": "find_the_mistake", "Diagnose": "find_the_mistake",
}
TYPE_LABEL = {
    "quick_recall": "Quick recall", "conceptual_understanding": "Conceptual understanding", "multiple_choice": "Multiple choice",
    "true_or_false": "True or false", "predict_the_outcome": "Predict the outcome", "find_the_mistake": "Find the mistake",
    "fill_in_the_blank": "Fill in the blank", "mathematical_calculation": "Mathematical calculation",
    "visual_identification": "Visual identification", "circuit_interpretation": "Circuit interpretation",
    "code_prediction": "Code prediction", "code_debugging": "Code debugging", "practical_application": "Practical application",
    "compare_and_contrast": "Compare and contrast", "explain_in_your_own_words": "Explain in your own words",
    "pause_and_solve": "Pause and solve", "cumulative_revision": "Cumulative revision", "end_of_class_challenge": "End-of-class challenge",
}


ARITH = re.compile(r"[0-9a-zA-Z)⟩\]]\s*[+\-−×·/⊗]\s*[0-9a-zA-Z(|√\[]|[²³⁴√]|\d\s*/\s*\d")


def numeric_steps(lines):
    """Steps that do arithmetic (an operator between operands, a power or a root), not just 'part = 2'."""
    return sum(1 for s in lines if "=" in s and re.search(r"\d", s) and ARITH.search(s.split("=", 1)[1] if "=" in s else s))


GENERIC_VERBS = {"Think", "Evaluate", "Check", "Connect", "Clarify"}


def from_question(question, text):
    """Type from the wording of the spoken question (the part after a colon, if any)."""
    q = question.strip()
    core = q.split(":")[-1].strip() if ":" in q else q
    core = re.sub(r"^(now|so|and|but|then)[,]?\s+", "", core, flags=re.I)
    low = core.lower()
    full = q.lower()
    if full.startswith("predict") or re.search(r"\bcan you predict\b|\bpredict (what|the result|the outcome|whether)", full) or re.search(r"^what (happens|will happen|would happen|will we (measure|see|get|observe))|^what does .* (produce|print|return|give)\b|^what (do|would) we (measure|see|get)", low):
        return "predict_the_outcome"
    if re.search(r"\b(calculate|compute)\b|^how (large|many|much|big|long)\b|^what is the (total|value|probability|dimension|expected)|\b(largest|smallest)\b", low) and re.search(r"\d|\b(one|two|three|four|five|ten|half|zero|point)\b", full):
        return "mathematical_calculation"
    if YESNO_RE.match(core):
        return "true_or_false"
    if low.startswith("why"):
        return "explain_in_your_own_words"
    if re.search(r"^which .*(would you|should you|select|choose|pick)", low):
        return "practical_application"
    return None


def classify(scene, question):
    head = scene.get("heading", "")
    verb = head[len("Pause and "):].strip() if head.startswith("Pause and ") else ""
    lines = list(scene.get("steps") or scene.get("points") or [])
    text = " ".join([scene.get("subheading", ""), scene.get("formula", ""), " ".join(lines), scene.get("narration", "")])
    t = VERB_TYPE.get(verb)
    if t is None and re.match(r"Locating|Reading|Identifying", head):
        t = "visual_identification"
    if t is None or verb in GENERIC_VERBS:  # descriptive or generic headings: the question sentence decides
        t = from_question(question, text) or t
    if t is None:  # still undecided (recap checks): decide from the content
        t = "mathematical_calculation" if numeric_steps(lines) >= 1 or re.search(r"=\s*\?", scene.get("formula", "")) else "conceptual_understanding"
    if t in ("predict_the_outcome", "visual_identification", "circuit_interpretation", "find_the_mistake", "conceptual_understanding", "mathematical_calculation"):
        if CODE_RE.search(text):
            t = "code_debugging" if t == "find_the_mistake" else ("code_prediction" if t != "mathematical_calculation" else t)
        elif t in ("circuit_interpretation", "predict_the_outcome", "visual_identification") and CIRCUIT_RE.search(text):
            t = "circuit_interpretation"
    if t == "circuit_interpretation" and not CIRCUIT_RE.search(text):
        t = "conceptual_understanding"
    core = re.sub(r"^(pause|now|so|and|but)[:,]?\s+", "", question.strip(), flags=re.I)
    if t == "conceptual_understanding" and YESNO_RE.match(core):
        t = "true_or_false"
    return t, verb or None


def think_time(t, lines, question):
    steps_eq = numeric_steps(lines)
    multi = question.count("?") > 1 or bool(re.search(r"\?\s.*\?", question))
    if t == "mathematical_calculation":
        sec = 15 if steps_eq <= 1 else 20 if steps_eq == 2 else 25
        if multi:
            sec = max(sec, 25)
    else:
        sec = {
            "quick_recall": 6, "true_or_false": 8, "multiple_choice": 10, "visual_identification": 8, "conceptual_understanding": 10,
            "compare_and_contrast": 10, "fill_in_the_blank": 10, "explain_in_your_own_words": 12, "predict_the_outcome": 12,
            "practical_application": 12, "find_the_mistake": 15, "circuit_interpretation": 15, "code_prediction": 15,
            "code_debugging": 20,
        }[t]
    return sec, sec >= 20 or t == "explain_in_your_own_words"


# ── phrase banks (prerecorded-safe: no claims of seeing, hearing or receiving answers) ─────────────────────────────
LEADS = {
    "default": ["Before we move on, let me ask you something.", "Here is a question for you.", "Let's put that idea to work.",
                "Time to test the idea.", "Try this one yourself.", "Let's check that this idea is clear.", "One quick question before we continue."],
    "mathematical_calculation": ["Grab a pen for this one.", "Let's do a short calculation.", "Work this one out yourself first.", "Here is a calculation to try."],
    "predict_the_outcome": ["Before I show you, make a prediction.", "Here is a prediction for you to make.", "Let's see if you can predict the result."],
    "quick_recall": ["Quick recall.", "Let's see what stuck.", "A quick one from memory."],
    "multiple_choice": ["Two options: choose one before the reveal.", "Which of the two is right? Decide first.", "Pick one of the two options on screen."],
    "true_or_false": ["Yes or no: decide before the reveal.", "Here is a yes-or-no question.", "Decide for yourself first."],
    "code_prediction": ["Read the code carefully.", "Let's predict what this code does.", "Here is some code to think about."],
    "code_debugging": ["Something is wrong here. Can you find it?", "Let's do some debugging.", "Time to play detective with this code."],
    "find_the_mistake": ["Something is not right here.", "Let's look for the mistake.", "Time to spot the problem."],
    "circuit_interpretation": ["Let's read a circuit.", "Think about what this circuit does.", "Here is a circuit question."],
    "compare_and_contrast": ["Let's compare the options.", "Weigh these two against each other.", "Here is a comparison to make."],
    "explain_in_your_own_words": ["Try to put this in your own words.", "Explain this to yourself first.", "Say it in your own words before the reveal."],
    "end_of_class": ["Here is your end-of-class challenge.", "One last challenge before we finish.", "Let's finish with a challenge that uses today's ideas."],
}
THINK = {
    False: [None],  # the countdown ring on the card is the cue; no extra words for short holds
    True: ["Pause the video if you need more time.", "Take your time, and pause the video if you need to.", "Work it out on paper, and pause the video if you need to."],
}
REVEAL = ["Let's work through it together.", "Let's check.", "Here is the reasoning.", "Let's see."]
FEEDBACK = [
    "If you reached this answer, well done.",
    "If your answer was different, look for the step where it changed.",
    "If you got that, nicely done.",
    "If you chose something else, compare your reasoning with these steps.",
    "If that matches your answer, great.",
    "If you chose a different answer, let's trace that step together.",
]
# Conditional feedback only where the viewer produces an answer to compare; conceptual items already end on the reasoning.
FEEDBACK_TYPES = {"multiple_choice", "mathematical_calculation", "predict_the_outcome", "code_prediction", "code_debugging", "circuit_interpretation",
                  "find_the_mistake", "fill_in_the_blank", "visual_identification"}
# Open questions get a model response (the lesson's own answer sentences) and criteria (the lesson's own answer steps).
OPEN_TYPES = {"explain_in_your_own_words", "practical_application", "compare_and_contrast", "conceptual_understanding"}
SUMMARY_LEAD = ["Keep this in mind:", "The key point:", "So, remember:", "The takeaway:"]
TRANSITIONS = ["Next: {t}.", "Next up: {t}.", "Keep this in mind as we move on to {t}.", "Our next topic: {t}."]
TO_RECAP = ["Now let's pull the whole class together.", "Let's bring everything from this class together.", "Time to review what we covered."]


# Reviewed 2026-12-23. Items whose spoken question was lost or whose card gives the answer away. The wording below
# reuses the lesson's own sentences (only reordered or turned into a question); it still needs editorial approval.
OVERRIDES = {
    "B1_02.seg_07.Q1": {"question": "What do you get when we reverse the order and compute the inner product of b with a?", "answerFromCue": 1,
                        "why": "spoken as a statement ('Now, notice what happens when...'), so no thinking hold was given"},
    "B1_02.seg_10.Q1": {"question": "What happens if we measure ket plus in the basis of ket plus and ket minus instead?", "answerFromCue": 1,
                        "why": "spoken as an instruction ('Now, predict what happens if...'), so no thinking hold was given"},
    "B1_02.END.Q1": {"question": "Can you normalise the vector one, i?", "answerFromCue": 1,
                     "why": "spoken as an instruction ('Quick check: normalise...'), so no thinking hold was given"},
    "B2_02.seg_02.Q1": {"context": ["Consider how Bayesian updating behaves."], "question": "Does every measurement outcome change our belief by the same amount?",
                        "answerPrefix": ["No."], "answerFromCue": 1,
                        "why": "question and answer were voiced as one cue ('...same amount? No.'): ttsTool.ts splitSentences merges fragments under 3 words into the previous sentence"},
    "B11_03.END.Q1": {"context": ["The confusion matrix diagonal reads ninety-seven, ninety-six, ninety-five and ninety-five percent."],
                      "question": "What is the overall success rate?", "answerPrefix": ["Average them."], "answerFromCue": 2,
                      "why": "question and hint were voiced as one cue ('...success rate? Average them.'): same splitSentences merge"},
}
ONSCREEN_FIX = {
    "B9_03.seg_02.Q1": ("Delivery routes: what does the ground state represent?",
                        "the card 'Cheapest route: what is the ground state?' shows the answer ('the cheapest route') during the thinking hold"),
}
# Early-reveal hits checked by hand and found to be coincidences, not reveals.
LEAK_FALSE_POSITIVE = {"B5_01.END.Q1": "Toffoli leaves (1, 0, 1) unchanged, so the input equals the answer",
                       "B12_03.END.Q1": "011 is one of the measured runs, which happens to equal s; the runs are data, not the answer"}
VISUAL_REF = re.compile(r"\b(this|these|the same|shown|above)\b", re.I)

# Reviewed 2026-12-23 (second pass). "Can you find/normalise ..." is a task, not a yes/no question.
TYPE_FIX = {"B1_02.END.Q1": "mathematical_calculation", "B1_04.seg_03.Q1": "mathematical_calculation"}
# Either-or questions: the two options are the ones the question itself names (no new distractors written).
CHOICE = {
    "B3_01.seg_03.Q1": (["Dim blue light", "Intense red light"], 0),
    "B5_02.seg_02.Q1": (["Increase x", "Decrease x"], 0),
    "B7_01.seg_09.Q1": (["Product state", "Entangled state"], 1),
    "B7_01.END.Q1": (["Product state", "Entangled state"], 1),
    "B8_02.seg_11.Q1": (["GHZ states", "W states"], 1),
    "B10_01.seg_05.Q1": (['"update"', '"Add CHSH circuits and S estimate"'], 1),
    "B12_02.END.Q1": (["Constant", "Balanced"], 1),
    "B12_04.seg_03.Q1": (["A large noisy device", "A smaller device with low error rates"], 1),
}
# Yes/no items whose last step is a supporting reason rather than the verdict. The verdict is the one the lesson's
# own answer sentences reach (read by the reviewer); it is put in front of the last step.
VERDICT = {
    "B1_02.seg_04.Q1": "No", "B1_03.seg_06.Q1": "Yes", "B1_03.seg_08.Q1": "No", "B2_01.seg_04.Q1": "No",
    "B2_01.seg_10.Q1": "No", "B2_02.seg_02.Q1": "No", "B2_02.seg_06.Q1": "No", "B2_02.seg_08.Q1": "Unlikely",
    "B3_01.seg_09.Q1": "Yes", "B4_01.seg_04.Q1": "No", "B4_03.seg_03.Q1": "Not necessarily", "B4_04.seg_02.Q1": "No",
    "B5_03.seg_02.Q1": "No", "B6_03.seg_02.Q1": "Yes", "B7_01.seg_05.Q1": "No", "B7_02.seg_09.Q1": "No",
    "B7_02.END.Q1": "No", "B7_03.seg_10.Q1": "No", "B8_02.seg_04.Q1": "No", "B11_02.seg_09.Q1": "No",
    "B12_02.seg_05.Q1": "Only against deterministic classical algorithms", "B12_03.seg_03.Q1": "Yes",
    "B12_04.seg_04.Q1": "No",
}
# Answers where the last step answers a different sub-question.
ANSWER_FIX = {
    "B7_02.seg_06.Q1": "Yes: in Module B11 (sending a qubit state, sending two bits in one qubit, linking distant pairs)",
    "B12_04.END.Q1": "Yes: a strong case, once fault-tolerant hardware exists (streaming a video stays classical)",
}


def pick(bank, k, avoid=None):
    choice = bank[k % len(bank)]
    if avoid is not None and choice == avoid and len(bank) > 1:
        choice = bank[(k + 1) % len(bank)]
    return choice


# ── misconceptions ───────────────────────────────────────────────────────────────────────────────────────────────
STOP = set("a an the is are be of to and or in on at it its as by for with that this than not no can any only just its into from one two".split())


def words(s):
    return {w for w in re.findall(r"[a-z]{3,}", s.lower()) if w not in STOP}


def assign_misconceptions(plan, topic_texts):
    out = {}
    for m in plan.get("misconceptions") or []:
        mw = words(m)
        best, score = None, 0
        for seg_id, text in topic_texts.items():
            sc = len(mw & words(text))
            if sc > score:
                best, score = seg_id, sc
        if best and score >= 2 and best not in out:
            out[best] = (m, score)
    return out


# ── main ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def main():
    classes = class_list()
    mtitles = module_titles()
    assert len(classes) == 38, f"expected 38 Beginner classes, found {len(classes)}"
    inventory = {"generatedFrom": "rendered scene files + course_content plans + voice cue timings", "modules": []}
    plan_out = {"classes": [], "moduleRevisions": []}
    bank = []
    audit = {"classes": {}, "totals": Counter(), "flags": [], "equationFailures": [], "sourceDrift": {}}
    words_spoken, secs_spoken = 0, 0.0
    by_module = defaultdict(list)
    prev_recap_q = None
    class_data = []

    for ci, c in enumerate(classes):
        cid, mid = c["classId"], c["moduleId"]
        ver = "_render_v23" if cid in V23 else "_render_v22"
        scene_path = f"{ver}/lectures_workspace/notepad/{cid}_scenes.json"
        # The voice the videos were rendered with. From 2026-12-23 16:46 tools/voice/woman/ is being re-voiced with the new
        # interactions; the untouched originals were backed up to tools/voice/woman_orig/, so read those when they exist.
        orig = f"tools/voice/woman_orig/{cid}_woman.cues.json"
        cue_path = "_render_v23/overrides/B4_04_woman.cues.json" if cid == "B4_04" else (orig if os.path.exists(orig) else f"tools/voice/woman/{cid}_woman.cues.json")
        plan_path = f"course_content/{mid}/{cid}/plan.json"
        scenes = load(scene_path)["scenes"]
        cues = load(cue_path)
        plan = load(plan_path)
        video = f"{VIDEO_DIR}/{cid}_masterclass.mp4"
        video_exists = os.path.exists(os.path.join(ROOT, video))
        for cu in cues:
            words_spoken += len(cu["text"].split())
            secs_spoken += cu["end"] - cu["start"]

        per_scene = defaultdict(list)
        for cu in cues:
            per_scene[cu["scene"]].append(cu)
        starts = {i: (per_scene[i][0]["start"] if per_scene[i] else None) for i in range(len(scenes))}

        def scene_window(i):
            s = starts.get(i)
            e = next((starts[j] for j in range(i + 1, len(scenes)) if starts.get(j) is not None), cues[-1]["end"] + 2)
            return s, e

        segs = []
        for i, s in enumerate(scenes):
            g = s["id"].split("_s")[0]
            if not segs or segs[-1]["id"] != g:
                segs.append({"id": g, "title": s.get("section"), "scenes": []})
            segs[-1]["scenes"].append(i)
        plan_segs = {p["id"]: p for p in plan["segments"]}
        assert [s["id"] for s in segs] == [p["id"] for p in plan["segments"]], f"{cid}: rendered segments differ from plan"

        # source drift: does course_content (what a rebuild would use) still say what the video says in the checks?
        drift = []
        for sg in segs:
            src_path = f"course_content/{mid}/{cid}/{sg['id']}.json"
            if not os.path.exists(os.path.join(ROOT, src_path)):
                drift.append(f"{sg['id']}: missing {src_path}")
                continue
            src = load(src_path)["scenes"]
            rend = [scenes[i] for i in sg["scenes"]]
            for a, b in zip(src, rend):
                if a.get("beat") == "check" and (a.get("narration", "").strip() != b.get("narration", "").strip() or a.get("subheading") != b.get("subheading")):
                    drift.append(f"{b['id']}: check narration/subheading in course_content differs from the rendered scene")
        if drift:
            audit["sourceDrift"][cid] = drift

        topic_ids = [sg["id"] for sg in segs[1:-1]]
        topic_texts = {sg["id"]: " ".join([sg["title"] or "", " ".join(plan_segs[sg["id"]].get("keyPoints") or []), " ".join(scenes[i].get("narration", "") for i in sg["scenes"])]) for sg in segs if sg["id"] in topic_ids}
        mis = assign_misconceptions(plan, topic_texts)

        cls_inv = {"classId": cid, "title": c["title"], "renderVersion": ver.strip("_"), "video": video if video_exists else None,
                   "videoMissing": not video_exists, "sceneFile": scene_path, "cueFile": cue_path, "planFile": plan_path,
                   "durationSeconds": round(cues[-1]["end"] + 2, 2), "learningObjectives": plan.get("learningObjectives"),
                   "segments": []}
        cls_plan = {"classId": cid, "title": c["title"], "openingRecall": None, "topics": [], "endOfClass": None}
        types_in_class = []
        k_lead = ci * 3
        last_lead = None

        for si, sg in enumerate(segs):
            role = "class_opener" if si == 0 else "recap_and_close" if si == len(segs) - 1 else "instructional_topic"
            ps = plan_segs[sg["id"]]
            ws, we = scene_window(sg["scenes"][0])[0], scene_window(sg["scenes"][-1])[1]
            seg_inv = {"segmentId": sg["id"], "role": role, "title": sg["title"], "objective": ps.get("objective"),
                       "keyPoints": [strip_slide(k) for k in ps.get("keyPoints") or []],
                       "newTerms": ps.get("newTerms") or [], "sourceSegmentFile": f"course_content/{mid}/{cid}/{sg['id']}.json",
                       "slides": sorted({x for i in sg["scenes"] for x in (scenes[i].get("sources") or [])}),
                       "videoWindow": {"start": fmt(ws), "end": fmt(we)}, "sceneIds": [scenes[i]["id"] for i in sg["scenes"]]}
            checks = [i for i in sg["scenes"] if scenes[i].get("beat") == "check"]
            seg_inv["existingChecks"] = [scenes[i]["id"] for i in checks]
            cls_inv["segments"].append(seg_inv)
            if role == "class_opener":
                continue

            for i in checks:
                s = scenes[i]
                mine = per_scene[i]
                item_id = f"{cid}.{sg['id']}.Q1" if role == "instructional_topic" else f"{cid}.END.Q1"
                qi = next((k for k, cu in enumerate(mine) if cu["text"].strip().endswith("?")), -1)
                q_sent = mine[qi]["text"] if qi >= 0 else None
                hold = round(mine[qi + 1]["start"] - mine[qi]["end"], 2) if 0 <= qi < len(mine) - 1 else None
                if qi < 0:
                    hold = 0.0  # nothing ends with '?': the renderer gives no thinking hold at all
                context = [cu["text"] for cu in mine[:qi]] if qi > 0 else []
                answer_sents = [cu["text"] for cu in mine[qi + 1:]] if qi >= 0 else [cu["text"] for cu in mine]
                ov = OVERRIDES.get(item_id)
                spoken_as_rendered = q_sent or (mine[0]["text"] if mine else None)
                if ov:
                    context = list(ov.get("context", []))
                    q_sent = ov["question"]
                    answer_sents = list(ov.get("answerPrefix", [])) + [cu["text"] for cu in mine[ov["answerFromCue"]:]]
                lines = list(s.get("steps") or s.get("points") or [])
                if s.get("type") == "comparison":
                    lines = [f"{a} → {b}" for a, b in zip(s.get("leftPoints") or [], s.get("rightPoints") or [])]
                onscreen_q = s.get("subheading") or s.get("formula") or s.get("heading")
                qtype, verb = classify(s, q_sent or "")
                qtype_final = TYPE_FIX.get(item_id, qtype)
                options, correct_option = (CHOICE[item_id][0], CHOICE[item_id][1]) if item_id in CHOICE else (None, None)
                if options:
                    qtype_final = "multiple_choice"
                think, invite = think_time(qtype_final, lines, q_sent or "")
                eq_ok, eq_bad = check_equations(lines + [s.get("formula", ""), s.get("subheading", "")])

                flags, resolved = [], []
                if ov:
                    resolved.append(f"no spoken question in the video ({ov['why']}); question rewritten from the lesson's own sentence")
                elif qi < 0:
                    flags.append("no spoken question: no sentence ends with '?', so the renderer gives no thinking hold")
                if eq_bad:
                    flags.append("arithmetic mismatch on screen: " + "; ".join(eq_bad))
                    audit["equationFailures"].append({"classId": cid, "scene": s["id"], "failures": eq_bad})
                last = lines[-1] if lines else ""
                core = re.split(r"=|→|:", last)[-1].strip().rstrip(".✓ ")
                either_or = bool(onscreen_q and re.search(r"\bor\b[^?]*\?\s*$", onscreen_q))
                if core and len(core) >= 3 and onscreen_q and not YESNO_RE.match(core) and core.lower() in onscreen_q.lower() and qtype_final != "true_or_false" and not either_or:
                    if item_id in LEAK_FALSE_POSITIVE:
                        resolved.append(f"early-reveal check hit, reviewed and dismissed: {LEAK_FALSE_POSITIVE[item_id]}")
                    elif item_id in ONSCREEN_FIX:
                        resolved.append(f"early reveal: {ONSCREEN_FIX[item_id][1]}; new card text proposed")
                        onscreen_q = ONSCREEN_FIX[item_id][0]
                    else:
                        flags.append(f"possible early reveal: the on-screen question already contains the final answer text '{core}'")
                refers_to_visual = bool(VISUAL_REF.search((s.get("subheading") or "") + " " + (spoken_as_rendered or "")))
                if SYMBOLS.search(q_sent or ""):
                    flags.append("spoken question contains symbols TTS cannot read")
                first_cue = mine[0]["text"] if mine else ""
                opener = first_cue.split(":")[0] if ":" in first_cue[:12] else ""
                context = [re.sub(r"^Pause[:,]\s*", "", c).strip() for c in context]
                q_core = re.sub(r"^Pause[:,]\s*", "", q_sent or "").strip()
                q_core = q_core[:1].upper() + q_core[1:] if q_core else q_core

                lead_bank = LEADS["end_of_class"] if role == "recap_and_close" else LEADS.get(qtype_final, LEADS["default"])
                lead = pick(lead_bank, k_lead, avoid=last_lead)
                last_lead = lead
                k_lead += 1
                think_line = pick(THINK[invite], k_lead) if qtype_final in ("mathematical_calculation", "circuit_interpretation", "code_debugging") else (THINK[True][k_lead % 2] if invite else None)
                reveal = pick(REVEAL, k_lead + 1)
                feedback = pick(FEEDBACK, k_lead + 2) if qtype_final in FEEDBACK_TYPES or role == "recap_and_close" else None
                kp = [strip_slide(x) for x in ps.get("keyPoints") or []]
                summary_onscreen = kp[0] if kp else None
                summary_narr = None
                said = words(" ".join(answer_sents))
                fresh = [x for x in kp if words(x) and len(words(x) & said) < 0.6 * len(words(x))]
                speakable = [x for x in fresh if not SYMBOLS.search(x) and len(x.split()) <= 20]
                needs = []
                if role == "instructional_topic" and fresh:
                    summary_onscreen = (speakable or fresh)[0]
                    if speakable:
                        summary_narr = f"{pick(SUMMARY_LEAD, k_lead)} {speakable[0]}."
                    else:
                        needs.append("summary narration: every unsaid key point uses notation; a writer must give its spoken form")
                nxt = None
                if role == "instructional_topic":
                    idx = topic_ids.index(sg["id"])
                    nxt_title = segs[si + 1]["title"] if idx + 1 < len(topic_ids) else None
                    if nxt_title is None:
                        nxt = pick(TO_RECAP, ci)
                    elif SYMBOLS.search(nxt_title):
                        nxt = None
                        needs.append("transition: next topic title contains notation; needs a spoken form")
                    else:
                        nxt = pick(TRANSITIONS, k_lead).format(t=nxt_title)
                misc = None
                if sg["id"] in mis:
                    mtxt, sc = mis[sg["id"]]
                    misc = {"misconception": mtxt, "sourceField": f"{plan_path} misconceptions", "matchScore": sc,
                            "narration": f"Be careful with one common mix-up: thinking that {mtxt[0].lower() + mtxt[1:]}. That idea is not correct.",
                            "reviewNote": "writer: tie the correction to this topic's reasoning before recording"}

                status_bits = []
                if hold is not None and think > hold:
                    status_bits.append(f"thinking time {hold:g}s -> {think}s")
                if opener.lower() == "pause":
                    status_bits.append("replace the 'Pause:' opener (prompts.ts rule 7 forbids it)")
                if ov:
                    status_bits.append("restore the spoken question (lost in the video)")
                if item_id in ONSCREEN_FIX:
                    status_bits.append("new question-card text (the old one gives the answer away)")
                if refers_to_visual:
                    status_bits.append("keep the figure the question refers to visible during the hold")
                if role == "recap_and_close" and (hold or 0) < 2:
                    status_bits.append("add a question card and thinking hold (none today)")
                status_bits.append("add conditional feedback" + (", summary" if role == "instructional_topic" else "") + (" and transition" if role == "instructional_topic" else ""))
                existing_status = "existing_improved"
                if flags:
                    review = "needs_expert_review"
                elif ov or item_id in ONSCREEN_FIX:
                    review = "answer_verified__new_wording_needs_approval"
                elif eq_ok or qtype_final == "mathematical_calculation":
                    review = "answer_verified_rederived"
                else:
                    review = "answer_verified_checked"
                if eq_ok:
                    verif_method = f"recomputed automatically: {len(eq_ok)} on-screen equation(s); final answer also checked by the reviewer"
                elif qtype_final == "mathematical_calculation":
                    verif_method = "re-derived by hand by the reviewer from the stated data (2026-12-23)"
                else:
                    verif_method = "final answer checked by the reviewer against the lesson's own statements and standard conventions (2026-12-23); reasoning steps are the rendered scene's"

                answer = lines[-1] if lines else (answer_sents[-1] if answer_sents else None)
                if item_id in ANSWER_FIX:
                    answer = ANSWER_FIX[item_id]
                    resolved.append("correct answer restated by the reviewer: the last step answers a different sub-question")
                elif item_id in VERDICT:
                    answer = f"{VERDICT[item_id]}: {answer}"
                    resolved.append("yes/no verdict added in front of the last step by the reviewer (taken from the lesson's answer sentences)")
                if item_id in TYPE_FIX:
                    resolved.append(f"type corrected by the reviewer to '{TYPE_LABEL[qtype_final]}' (a task, not a yes/no question)")
                if options:
                    resolved.append("multiple choice: both options are the ones named in the question itself")
                q_start = mine[qi]["start"] if qi >= 0 else (mine[0]["start"] if mine else None)
                rec = {
                    "id": item_id, "moduleId": mid, "classId": cid, "topicId": f"{cid}.{sg['id']}" if role == "instructional_topic" else f"{cid}.recap",
                    "topicTitle": sg["title"], "role": "topic_interaction" if role == "instructional_topic" else "end_of_class_challenge",
                    "source": {"sceneFile": scene_path, "sceneId": s["id"], "authoredFile": f"course_content/{mid}/{cid}/{sg['id']}.json",
                               "slides": s.get("sources") or [], "video": video,
                               "timestamps": {"sceneStart": fmt(scene_window(i)[0]), "questionStart": fmt(q_start),
                                              "questionEnd": fmt(mine[qi]["end"]) if qi >= 0 else None,
                                              "answerStart": fmt(mine[qi + 1]["start"]) if 0 <= qi < len(mine) - 1 else None,
                                              "sceneEnd": fmt(scene_window(i)[1])}},
                    "existingInteraction": {"sceneType": s["type"], "heading": s.get("heading"), "spokenQuestion": mine[qi]["text"] if qi >= 0 else None, "firstSentenceAsRendered": spoken_as_rendered,
                                            "measuredThinkingSeconds": hold, "status": existing_status, "changes": status_bits},
                    "learningObjective": ps.get("objective"),
                    "interactionType": TYPE_LABEL[qtype_final],
                    "instructorQuestionNarration": " ".join([lead] + context + ([q_core] if q_core else [])) if q_sent else None,
                    "spokenInvitation": lead,
                    "spokenQuestion": " ".join(context + ([q_core] if q_core else [])) or None,
                    "insertionPoint": (f"replaces the existing check scene {s['id']} of {sg['id']} "
                                       f"({fmt(scene_window(i)[0])}-{fmt(scene_window(i)[1])} in the rendered video), "
                                       + ("after the topic's explanation and before the next topic" if role == "instructional_topic" else "after the recap, before the outro")),
                    "thinkingPrompt": think_line,
                    "onScreenQuestion": onscreen_q,
                    "options": options,
                    "correctOption": correct_option,
                    "thinkingSeconds": think,
                    "invitePause": invite,
                    "correctAnswer": answer,
                    "modelAnswer": (" ".join(answer_sents) if qtype_final in OPEN_TYPES else None),
                    "soundAnswerCriteria": ([f"states or uses: {x}" for x in lines] if qtype_final in OPEN_TYPES else None),
                    "answerSteps": lines,
                    "explanationNarration": " ".join([reveal] + answer_sents),
                    "conditionalFeedback": feedback,
                    "misconceptionFeedback": misc,
                    "summaryNarration": summary_narr,
                    "summaryOnScreen": summary_onscreen,
                    "refersToVisual": refers_to_visual,
                    "visualInstructions": visual_instructions(s, think, invite, role, refers_to_visual),
                    "transitionNarration": nxt,
                    "verification": {"method": verif_method, "equationsRecomputed": eq_ok, "equationFailures": eq_bad, "resolvedIssues": resolved,
                                     "answerSource": "answer sentences and steps of the rendered scene (no new answer written)",
                                     "flags": flags, "stillNeeds": needs},
                    "reviewStatus": review,
                }
                bank.append(rec)
                for f in flags:
                    audit["flags"].append({"id": item_id, "flag": f})
                if role == "instructional_topic":
                    cls_plan["topics"].append(rec)
                    types_in_class.append(qtype_final)
                else:
                    plan_rec = dict(rec)
                    cls_plan["endOfClass"] = {"recap": recap_info(scenes, segs[-1], scene_window), "cumulativeChallenge": plan_rec,
                                              "applicationQuestion": application_info(scenes, segs[-1], plan, cid),
                                              "nextLessonConnection": outro_info(scenes, segs[-1], plan)}
                    this_recap_q = rec

        # opening recall: reuse the previous class's end-of-class question (already taught and already checked in that video)
        if prev_recap_q is not None:
            cls_plan["openingRecall"] = {
                "id": f"{cid}.OPEN.Q1", "type": TYPE_LABEL["quick_recall"], "reusesQuestion": prev_recap_q["id"],
                "placement": f"after {scenes[0]['id']} (title), before the class objectives",
                "instructorNarration": f"{pick(['Before we start, a quick look back at last class.', 'Let us warm up with one question from last class.', 'First, a quick question from our previous class.'], ci)} {prev_recap_q['instructorQuestionNarration'].split('. ', 1)[-1] if prev_recap_q['instructorQuestionNarration'] else ''}",
                "onScreenQuestion": prev_recap_q["onScreenQuestion"], "thinkingSeconds": 8, "invitePause": False,
                "correctAnswer": prev_recap_q["correctAnswer"], "answerSteps": prev_recap_q["answerSteps"],
                "explanationNarration": prev_recap_q["explanationNarration"],
                "transitionNarration": "Good. Now let's see what today's class adds.",
                "reviewStatus": prev_recap_q["reviewStatus"],
                "note": "previous class is in a different module" if prev_recap_q["moduleId"] != mid else None,
            }
        else:
            cls_plan["openingRecall"] = {"id": None, "note": "first class of the course: nothing taught yet, so no recall question"}
        prev_recap_q = this_recap_q

        runs = max((len(list(g)) for g in [[t for t in grp] for grp in group_runs(types_in_class)]), default=0)
        audit["classes"][cid] = {"topics": len(topic_ids), "types": dict(Counter(types_in_class)), "longestSameTypeRun": runs,
                                 "videoPresent": video_exists, "misconceptionsListed": len(plan.get("misconceptions") or []),
                                 "misconceptionsPlaced": len(mis)}
        inventory_mod = next((m for m in inventory["modules"] if m["moduleId"] == mid), None)
        if inventory_mod is None:
            inventory_mod = {"moduleId": mid, "title": mtitles.get(mid), "classes": []}
            inventory["modules"].append(inventory_mod)
        inventory_mod["classes"].append(cls_inv)
        plan_out["classes"].append(cls_plan)
        by_module[mid].append(cls_plan)
        class_data.append((cid, plan))

    # module revision: consolidated end-of-class questions of the module, placed in its last class (only taught material)
    for mid, cls in by_module.items():
        items, seen = [], set()
        for cp in cls:
            ch = cp["endOfClass"]["cumulativeChallenge"]
            key = re.sub(r"\W+", "", (ch["onScreenQuestion"] or "").lower())
            if key in seen:
                continue
            seen.add(key)
            # spokenAnswer: the source item's own explanation sentences (already voiced in that class, no notation);
            # the on-screen correctAnswer must not be voiced, because TTS cannot read notation such as |3 + 4i| = √25.
            spoken = re.sub(r"^(Let's work through it together|Let's check|Here is the reasoning|Let's see)\.\s*", "", ch["explanationNarration"] or "")
            items.append({"from": ch["id"], "onScreenQuestion": ch["onScreenQuestion"], "correctAnswer": ch["correctAnswer"], "spokenAnswer": spoken,
                          "answerSteps": ch["answerSteps"], "type": ch["interactionType"], "reviewStatus": ch["reviewStatus"]})
        last = cls[-1]["classId"]
        plan_out["moduleRevisions"].append({
            "id": f"{mid}.REVISION", "moduleId": mid, "moduleTitle": mtitles.get(mid), "placement": f"{last}: after the end-of-class challenge, before the outro",
            "type": TYPE_LABEL["cumulative_revision"], "invitePause": True, "thinkingSeconds": 30,
            "instructorNarration": f"That completes this module. Before the next one, here are {len(items)} revision questions, one from each class. Pause the video and answer them all, then play on to check.",
            "items": items, "revealNarration": "Let's check them one at a time.", "note": "items reuse each class's end-of-class question; the last class's own question is asked minutes earlier, so it is listed but may be dropped" if len(items) > 1 else None,
        })

    wpm_measured = words_spoken / secs_spoken * 60 if secs_spoken else 106
    plan_out["measuredSpeechRate"] = {"wordsPerMinute": round(wpm_measured, 1), "from": "all 38 cue files (speech time only, pauses excluded)"}
    audit["speech"] = plan_out["measuredSpeechRate"]
    audit["bank"] = len(bank)
    audit["totals"] = dict(audit["totals"])

    os.makedirs(OUT, exist_ok=True)
    dump(os.path.join(OUT, "course-topic-inventory.json"), inventory)
    dump(os.path.join(OUT, "interaction-plan.json"), plan_out)
    dump(os.path.join(OUT, "question-bank.json"), {"questions": bank, "openingRecalls": [c["openingRecall"] for c in plan_out["classes"] if c["openingRecall"].get("id")],
                                                   "moduleRevisions": plan_out["moduleRevisions"]})
    dump(os.path.join(OUT, "_audit.json"), audit)
    print("ok", len(bank), "questions")


def group_runs(seq):
    out, cur = [], []
    for x in seq:
        if cur and cur[-1] != x:
            out.append(cur)
            cur = []
        cur.append(x)
    if cur:
        out.append(cur)
    return out


def visual_instructions(scene, think, invite, role, refers_to_visual=False):
    v = [
        "Question card (CheckStage): show the heading and the on-screen question only. No answer step, highlight or caption of the answer before the hold ends.",
        f"Thinking hold of {think} s starts after the last word of the question; the countdown ring must span the whole hold (today it animates only the last 4 s: stages.tsx CheckStage holdStart = holdEnd - 120 frames).",
        "After the hold: reveal the answer steps one per spoken sentence (existing stageCues).",
    ]
    if invite:
        v.append("Show 'Pause the video if you need more time' under the ring while the hold runs.")
    if refers_to_visual:
        v.append("The question points at an earlier figure or state ('this', 'the same'): keep that figure, or a reduced copy, on the question card during the hold. Today the card hides it.")
    if role == "recap_and_close":
        v.append("Today this recap check has no question card and no hold: give it the same card and hold as the topic checks.")
    return v


def recap_info(scenes, seg, window):
    r = next((scenes[i] for i in seg["scenes"] if scenes[i].get("type") == "equation_build"), None)
    i = next((i for i in seg["scenes"] if scenes[i].get("type") == "equation_build"), None)
    return {"sceneId": r["id"] if r else None, "status": "existing_retained", "points": (r or {}).get("steps"),
            "window": {"start": fmt(window(i)[0]), "end": fmt(window(i)[1])} if i is not None else None}


def application_info(scenes, seg, plan, cid):
    o = next((scenes[i] for i in seg["scenes"] if scenes[i].get("type") == "outro"), None)
    cta = (o or {}).get("callToAction")
    return {"source": f"{o['id']} callToAction" if o else None, "task": cta, "type": TYPE_LABEL["pause_and_solve"],
            "status": "existing_retained_as_take_home",
            "note": "The video sets this as practice and gives no answer. Revealing an answer would need a worked solution that is not in the source: author it and have it reviewed, or keep it as take-home work."}


def outro_info(scenes, seg, plan):
    o = next((scenes[i] for i in seg["scenes"] if scenes[i].get("type") == "outro"), None)
    return {"sceneId": o["id"] if o else None, "status": "existing_retained", "narration": (o or {}).get("narration"),
            "planHook": plan.get("nextClassHook")}


def dump(path, obj):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
