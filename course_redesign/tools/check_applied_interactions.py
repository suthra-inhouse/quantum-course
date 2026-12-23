"""Read-only QA of the interaction rollout: compares what is in the working files with interaction_design/interaction-plan.json.

Run from quantum-course/:
    python course_redesign/tools/check_applied_interactions.py [PLAN_ONLY_DIR]
PLAN_ONLY_DIR (optional) holds <class>.tsv files from
    PLAN_ONLY=1 npx tsx scripts/render_masterclass.ts <class> > <dir>/<class>.tsv
and lets the check confirm which scenes get the question card (layout 'check->...').

Reads:  lectures_workspace/notepad/<class>_scenes.json         (scenes after scripts/apply_interactions.ts)
        lectures_workspace/notepad_orig/<class>_scenes.json    (backup made by apply_interactions.ts)
        tools/voice/ceo/<class>_sentences.json                 (sentence list with thinking pauses)
        tools/voice/woman[_orig]/<class>_woman.cues.json        (re-voiced / original voice timings)
Writes: course_redesign/qa/applied-interactions-check.json  (nothing else is changed)
"""
from __future__ import annotations

import json
import os
import re
import sys
from collections import Counter

PLAN = json.load(open("interaction_design/interaction-plan.json", encoding="utf-8"))
PLAN_ONLY = sys.argv[1] if len(sys.argv) > 1 else None
NOTATION = re.compile(r"[|⟩⟨√²³⁴⊗⊕≠≈→×·±π√θφ∑∫=+/^_\[\]{}<>]|\b[a-z]\d\b")
BANNED = re.compile(r"quantum nova|qnova|i can see|i received|most of you|you selected", re.I)
SPLIT_MERGE = re.compile(r"\?\s+\S")  # a question mark inside one voiced sentence: hold lands after the following words


def norm(t):
    """Compare wording without the 'Pause:' opener the plan removes, and without case."""
    return re.sub(r"\bpause[:,]\s*", "", t or "", flags=re.I).lower()


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def scenes_of(p):
    d = load(p)
    return d["scenes"] if isinstance(d, dict) else d


def main():
    out = {"classes": {}, "totals": Counter(), "findings": []}

    def finding(cid, sid, kind, detail, severity):
        out["findings"].append({"classId": cid, "sceneId": sid, "kind": kind, "severity": severity, "detail": detail})
        out["totals"][kind] += 1

    for cls in PLAN["classes"]:
        cid = cls["classId"]
        cur_p = f"lectures_workspace/notepad/{cid}_scenes.json"
        orig_p = f"lectures_workspace/notepad_orig/{cid}_scenes.json"
        sent_p = f"tools/voice/ceo/{cid}_sentences.json"
        if not os.path.exists(orig_p):
            out["classes"][cid] = {"applied": False}
            continue
        cur, orig = scenes_of(cur_p), scenes_of(orig_p)
        sents = load(sent_p) if os.path.exists(sent_p) else []
        byid = {s.get("id"): (i, s) for i, s in enumerate(cur)}
        layouts = {}
        if PLAN_ONLY and os.path.exists(os.path.join(PLAN_ONLY, f"{cid}.tsv")):
            for line in open(os.path.join(PLAN_ONLY, f"{cid}.tsv"), encoding="utf-8"):
                p = line.rstrip("\n").split("\t")
                if len(p) >= 4 and p[1].isdigit():
                    layouts[int(p[1]) - 1] = p[3]
        info = {"applied": True, "scenesOriginal": len(orig), "scenesNow": len(cur),
                "warmupInserted": "warmup_recall" in byid, "revisionInserted": "module_revision" in byid}
        # re-voiced?
        wo, wn = f"tools/voice/woman_orig/{cid}_woman.cues.json", f"tools/voice/woman/{cid}_woman.cues.json"
        if os.path.exists(wo) and os.path.exists(wn):
            co, cn = load(wo), load(wn)
            info["revoiced"] = len(cn) != len(co) or abs(cn[-1]["end"] - co[-1]["end"]) > 0.5
            info["voiceSecondsOriginal"], info["voiceSecondsNow"] = round(co[-1]["end"], 2), round(cn[-1]["end"], 2)
            if info["revoiced"] and len(cn) != len(sents):
                finding(cid, None, "voice_out_of_date", f"woman cues have {len(cn)} sentences, sentence list has {len(sents)}", "high")
        elif os.path.exists(wn):
            info["revoiced"] = False
        if not info["revoiced"] and len(sents) and os.path.exists(wn) and len(load(wn)) != len(sents):
            finding(cid, None, "voice_not_regenerated", "sentence list changed but the voice/cues are still the original ones: "
                    "render_masterclass.ts would pair new scenes with old timings", "high")

        items = list(cls["topics"]) + ([cls["endOfClass"]["cumulativeChallenge"]] if cls.get("endOfClass", {}).get("cumulativeChallenge") else [])
        checked = 0
        for it in items:
            sid = it["source"]["sceneId"]
            if sid not in byid:
                finding(cid, sid, "scene_missing", "planned check scene not found in the working scene file", "high")
                continue
            i, s = byid[sid]
            checked += 1
            if s.get("thinkSeconds") != it["thinkingSeconds"]:
                finding(cid, sid, "think_time_differs", f"scene thinkSeconds={s.get('thinkSeconds')} plan={it['thinkingSeconds']} ({it['interactionType']})", "medium")
            if it.get("options") and s.get("options") != it["options"]:
                finding(cid, sid, "options_missing", f"plan has options {it['options']}", "medium")
            orig_s = next((o for o in orig if o.get("id") == sid), {})
            if it["reviewStatus"] == "answer_verified__new_wording_needs_approval" and it.get("instructorQuestionNarration"):
                q = it["instructorQuestionNarration"].split(". ")[-1]
                # only wording that is new (not a sentence the original narration already had) needs approval
                if q and q in s.get("narration", "") and norm(q) not in norm(orig_s.get("narration", "")):
                    finding(cid, sid, "unapproved_wording_applied", f"new wording is in the narration before approval: '{q}'", "high")
            lead = (it.get("instructorQuestionNarration") or "").lower()
            narr = s.get("narration", "")
            if re.search(r"yes-or-no|yes or no", narr, re.I) and it["interactionType"] != "True or false":
                finding(cid, sid, "wrong_lead", f"narration calls a '{it['interactionType']}' item a yes-or-no question", "high")
            if it.get("refersToVisual") and not s.get("refersToVisual"):
                finding(cid, sid, "figure_hidden", "question refers to a figure; scene lacks refersToVisual so the card hides it", "medium")
            # sentence list: one long pause, after a sentence ending in '?'
            mine = [x for x in sents if x["scene"] == i]
            longp = [x for x in mine if x["pause"] > 2]
            if not longp:
                finding(cid, sid, "no_hold", "no sentence of this scene has a thinking pause", "high")
            else:
                # the hold follows the question, or a spoken thinking prompt ("Pause the video…") right after it
                k = mine.index(longp[0])
                after_prompt = bool(it.get("thinkingPrompt")) and norm(longp[0]["text"]) == norm(it["thinkingPrompt"]) and k > 0 and mine[k - 1]["text"].rstrip().endswith("?")
                pending = it.get("reviewStatus") == "answer_verified__new_wording_needs_approval"  # D2: original statement kept until approved
                if pending and not longp[0]["text"].rstrip().endswith("?"):
                    finding(cid, sid, "hold_after_statement_pending_d2", f"original wording kept (D2): hold follows '{longp[0]['text'][-70:]}'", "low")
                elif not longp[0]["text"].rstrip().endswith("?") and not after_prompt:
                    finding(cid, sid, "hold_misplaced", f"thinking pause follows '{longp[0]['text'][-70:]}'", "high")
                if SPLIT_MERGE.search(longp[0]["text"]):
                    finding(cid, sid, "question_merged", f"question and following words voiced as one sentence: '{longp[0]['text'][-90:]}'", "high")
            if layouts and not layouts.get(i, "").startswith("check->"):
                finding(cid, sid, "no_question_card", f"renderer layout is '{layouts.get(i)}', so no question card or countdown is drawn", "high")
            if BANNED.search(narr):
                finding(cid, sid, "banned_phrase", BANNED.search(narr).group(0), "high")
        # inserted scenes
        for sid in ("warmup_recall", "module_revision"):
            if sid in byid:
                i, s = byid[sid]
                mine = [x for x in sents if x["scene"] == i]
                for x in mine:
                    if NOTATION.search(x["text"]):
                        finding(cid, sid, "notation_in_voice", f"TTS would read notation aloud: '{x['text'][:90]}'", "high")
                        break
                if layouts and not layouts.get(i, "").startswith("check->"):
                    finding(cid, sid, "no_question_card", f"renderer layout is '{layouts.get(i)}'", "high")
        info["checksFound"] = checked
        out["classes"][cid] = info

    out["totals"] = dict(out["totals"])
    os.makedirs("course_redesign/qa", exist_ok=True)
    with open("course_redesign/qa/applied-interactions-check.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    applied = sum(1 for v in out["classes"].values() if v.get("applied"))
    print(f"classes applied {applied}/38; findings by kind: {out['totals']}")


if __name__ == "__main__":
    main()
