"""Cross-file consistency check of the course_redesign package (read-only).

Checks that interaction ids, topic ids, scene ids and counts agree across 02, 03, 05, 06, 07, 08, 09 and 12,
and that the interaction_design source agrees with them. Run from the quantum-course root:
    python course_redesign/tools/check_package.py
Writes course_redesign/qa/package-consistency.json and exits 1 if any check fails.
"""
import csv
import json
import os
import re
import sys

OUT = "course_redesign"


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as f:
        return json.load(f)


def main():
    res = []

    def check(name, ok, detail=""):
        res.append({"check": name, "ok": bool(ok), "detail": detail})

    man, top, scn, inter, qb, sb = (load(n) for n in ("02-course-manifest.json", "03-topic-inventory.json", "05-scene-redesign-plan.json",
                                                       "06-instructor-interactions.json", "07-question-bank.json", "09-animation-storyboards.json"))
    stats = load("_stats.json")
    narr = open(os.path.join(OUT, "08-narration-scripts.md"), encoding="utf-8").read()
    rows = list(csv.DictReader(open(os.path.join(OUT, "12-coverage-report.csv"), encoding="utf-8")))
    items = [r for r in rows if r["row_type"] == "item"]
    crows = [r for r in rows if r["row_type"] == "class"]
    tot = [r for r in rows if r["row_type"] == "total"]

    man_cls = [c["classId"] for m in man["modules"] for c in m["classes"]]
    check("02: 12 modules, 38 classes, unique", len(man["modules"]) == 12 and len(man_cls) == 38 == len(set(man_cls)), f"{len(man['modules'])} / {len(man_cls)}")
    check("02: every class has a media probe", all(isinstance(c.get("media"), dict) for m in man["modules"] for c in m["classes"]))
    check("12: one class row per manifest class", [r["class"] for r in crows] == man_cls, f"{len(crows)} class rows")
    check("12: exactly one total row", len(tot) == 1)

    scenes = scn["scenes"]
    sc_keys = [(s["classId"], s["sceneId"]) for s in scenes]
    check("05: scene ids unique", len(sc_keys) == len(set(sc_keys)), f"{len(sc_keys)} scenes")
    check("09: same scenes as 05", [(s["classId"], s["sceneId"]) for s in sb["scenes"]] == sc_keys)
    if tot:
        t = tot[0]
        check("12 total: scene_count = 05 scenes", int(float(t["scene_count"])) == len(scenes), f"{t['scene_count']} vs {len(scenes)}")
        for k, st in (("scenes_needing_design", "needs_design_work"), ("scenes_render_check_only", "render_check_only")):
            n = sum(s["redesignStatus"] == st for s in scenes)
            check(f"12 total: {k} = 05", int(float(t[k])) == n, f"{t[k]} vs {n}")
        csum = {k: round(sum(float(r[k]) for r in crows), 1) for k in ("existing_checks_found", "additions", "review_items", "added_seconds", "current_seconds")}
        check("12: total row = sum of class rows", all(abs(float(t[k]) - v) < 0.2 for k, v in csum.items()), str(csum))
        check("12: additions = new item rows (no double count)", int(float(t["additions"])) == sum(r["interaction_status"] == "new_proposed" for r in items))
        check("12: existing checks = topic + end item rows", int(float(t["existing_checks_found"])) == sum(r["role"] in ("topic_interaction", "end_of_class_challenge") for r in items))

    ids6 = [x["interactionId"] for x in inter["items"]]
    check("06: interaction ids unique and present", len(ids6) == len(set(ids6)) and all(ids6), f"{len(ids6)} items")
    ids12 = [r["item_id"] for r in items]
    check("12 items = 06 items (same ids)", sorted(ids12) == sorted(ids6), f"{len(ids12)} vs {len(ids6)}")
    qb_items = qb.get("questions") or qb.get("items") or []
    ids7 = [q.get("id") or q.get("questionId") for q in qb_items]
    check("07 ids ⊆ 06 ids", set(ids7) <= set(ids6), f"{len(ids7)} questions; missing {sorted(set(ids7) - set(ids6))[:5]}")
    topic_ids = [x["interactionId"] for x in inter["items"] if "timing" in x and x.get("role") in ("topic_interaction", "end_of_class_challenge")]
    in08 = set(re.findall(r"id `([^`]+)`", narr))
    check("08 lists every topic/end interaction", set(topic_ids) <= in08, f"missing {sorted(set(topic_ids) - in08)[:5]}")
    cues = [c["interactionId"] for c in sb.get("interactionCueSheets", [])]
    check("09 cue sheets = 06 topic/end interactions", sorted(cues) == sorted(topic_ids), f"{len(cues)} vs {len(topic_ids)}")
    t3 = top["topics"]
    t3ids = {t.get("topicId") for t in t3}
    t6 = {x["topicId"] for x in inter["items"] if x.get("role") == "topic_interaction"}
    check("06 topic ids = 03 topic ids", t6 == t3ids, f"{len(t6)} vs {len(t3ids)}")
    ends = [x for x in inter["items"] if x.get("role") == "end_of_class_challenge"]
    check("one end-of-class challenge per class", sorted(x["classId"] for x in ends) == sorted(man_cls), f"{len(ends)}")
    check("06 scene refs exist in 05", all((x["classId"], x["sourceReference"]["sceneId"]) in set(sc_keys) for x in inter["items"] if "sourceReference" in x))
    check("no item claims rendering", all("not rendered" in str(x.get("renderStatus", "")) for x in inter["items"]))
    check("_stats csv rows agree", stats.get("csv_item_rows") == len(items) and stats.get("csv_class_rows") == len(crows))
    bad = re.findall(r"(?i)quantum nova|qnova", " ".join(str(x.get(k)) for x in inter["items"] for k in ("spokenInvitation", "spokenQuestion", "instructorNarration", "transitionNarration", "summaryNarration")))
    check("no brand name in narration fields", not bad, f"{len(bad)} hits")

    os.makedirs(os.path.join(OUT, "qa"), exist_ok=True)
    with open(os.path.join(OUT, "qa", "package-consistency.json"), "w", encoding="utf-8") as f:
        json.dump({"passed": sum(r["ok"] for r in res), "failed": sum(not r["ok"] for r in res), "checks": res}, f, indent=1, ensure_ascii=False)
    for r in res:
        print(("PASS " if r["ok"] else "FAIL ") + r["check"] + (f"  [{r['detail']}]" if r["detail"] else ""))
    sys.exit(0 if all(r["ok"] for r in res) else 1)


if __name__ == "__main__":
    main()
