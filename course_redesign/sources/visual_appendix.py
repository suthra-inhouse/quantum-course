"""Builds the per-lesson, per-scene appendix of visual-plan.md from inventory.json + plan_actual.tsv + frame_review.txt.
Every number comes from those files. Run from quantum-course/."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
inv = json.load(open(os.path.join(HERE, "inventory.json"), encoding="utf-8"))
review = open("output/Quantum_Beginner_38_Videos_18-12-2026_output_logs/frame_review.txt", encoding="utf-8").read().splitlines()
VIEWED = {  # 95 % QA frames looked at (sheets A-E, then sheets2 s1-s10 on 2026-12-23)
    "B1_01": [1, 3, 4, 6, 10, 11, 14, 30], "B1_02": [15, 29, 32], "B1_03": [4, 5], "B1_04": [14], "B2_01": [22],
    "B2_02": [9], "B3_02": [19], "B4_03": [10], "B5_03": [13], "B6_01": [10, 20], "B6_02": [28], "B8_01": [4],
    "B9_01": [16], "B10_02": [7], "B10_03": [20], "B11_01": [14], "B11_03": [7], "B12_02": [7], "B12_03": [7],
    "B3_01": [2, 4, 9, 23, 25, 26],
    "B3_03": [4, 8, 12, 17, 25, 27],
    "B4_01": [2, 3, 4, 5, 9, 14],
    "B4_02": [2, 4, 8, 9, 11, 17],
    "B4_04": [2, 7, 9, 18, 19, 20],
    "B5_01": [7, 11, 12, 16, 19, 28],
    "B5_02": [2, 8, 11, 13, 16, 17],
    "B6_03": [4, 6, 7, 11, 19, 22],
    "B7_01": [4, 10, 11, 14, 17, 23],
    "B7_02": [7, 10, 11, 16, 23, 25],
    "B7_03": [7, 11, 17, 20, 22, 28],
    "B8_02": [8, 13, 14, 20, 22, 25],
    "B8_03": [10, 13, 22, 23, 25, 26],
    "B9_02": [7, 11, 19, 22, 25, 28],
    "B9_03": [2, 5, 10, 12, 22, 28],
    "B10_01": [2, 3, 20, 24, 25, 26],
    "B11_02": [8, 10, 11, 13, 14, 22],
    "B12_01": [11, 14, 19, 24, 25, 29],
    "B12_04": [2, 3, 4, 5, 29, 30],
}
SPECIFIC = {  # scene-specific findings, each seen in a frame (see section 6)
    ("B1_01", 10): "S3", ("B1_01", 11): "S4", ("B1_03", 5): "S5", ("B2_01", 22): "S1", ("B2_02", 9): "S6",
    ("B3_02", 19): "S2", ("B6_01", 20): "S7", ("B11_01", 14): "S8",
    ("B4_04", 2): "S9", ("B5_01", 7): "S10", ("B5_01", 19): "S10",
}
STRESS = {("B9_01", 16): "T1", ("B11_03", 7): "T2", ("B1_02", 15): "T3", ("B12_03", 7): "T4", ("B12_02", 7): "T4"}

def flags(L, s):
    lay = s["layout"] or ""
    f = []
    if re.search(r"stage:(cards|mathFormula|protocol)$", lay) or lay.startswith("check->stage"):
        f.append("G1")
    if "codeCard" in lay:
        f.append("G3")
    if re.search(r"circuit|bloch|matrixDisplay", lay):
        f.append("G4")
    if re.search(r"notebook|strip", lay):
        f.append("G5")
    if "stage:measurement" in lay:
        f.append("G6")
    d = max(s["end"] - s["start"], 0.01)
    if s["onscreen_chars"] / d > 15:
        f.append("R1")
    if (L["id"], s["n"]) in SPECIFIC:
        f.append(SPECIFIC[(L["id"], s["n"])])
    if (L["id"], s["n"]) in STRESS:
        f.append(STRESS[(L["id"], s["n"])])
    return f

def ts(x):
    return f"{int(x // 60)}:{x % 60:05.2f}"

def esc(t):
    return str(t).replace("|", "\\|").replace("\n", " ")

out = []
for L in inv["lessons"]:
    cid = L["id"]
    out.append(f"\n### {cid} — {L.get('title')}\n")
    out.append(f"- Module {L.get('module')}: {L.get('moduleTitle')}. Video `{L['video']}` ({L['video_seconds']} s, {L['video_size'][0]}×{L['video_size'][1]}); voice timing `{L['cue_file']}` (last cue + 2 s = {L['expected_seconds']} s; difference {L['duration_gap']:+.2f} s).")
    ws = "same as `lectures_workspace/notepad`" if L["scenes_sha"] == L["workspace_sha"] else "**differs from `lectures_workspace/notepad`** (see section 2.4)"
    out.append(f"- Rendered from `{L['render_version']}`; scene source `{L['scenes_file']}` ({L['scene_count']} scenes), {ws}. Layout specs: {'hand-written `scripts/masterclass/' + cid + '.ts`' if L['hand_specs'] else 'automatic (`autoMasterSpecs`)'}{'; hand pictures from `sceneVisuals.ts`' if L['scene_visuals'] else ''}. Notepad scenes: {', '.join(str(s['n']) for s in L['scenes'] if s['notepad']) or 'none'}.")
    notes = [r for r in review if re.search(rf"\b{cid}\b", r)]
    if notes:
        out.append("- Earlier review notes that name this lesson (`frame_review.txt`, a past run; not re-checked unless stated):")
        for r in notes:
            out.append(f"  - {esc(r)}")
    v = VIEWED.get(cid)
    out.append(f"- Frames viewed in this review: {', '.join('s' + str(n) for n in v) if v else 'none: scene rows below are from data only (unverified visually)'}.")
    out.append("")
    out.append("| # | Window | Type → layout | Heading | On-screen chars | chars/s | Actions |")
    out.append("|---|---|---|---|---:|---:|---|")
    for s in L["scenes"]:
        d = max(s["end"] - s["start"], 0.01)
        out.append(f"| {s['n']} | {ts(s['start'])}–{ts(s['end'])} | {s['type']} → {esc(s['layout'])} | {esc(s['heading'])[:60]} | {s['onscreen_chars']} | {s['onscreen_chars'] / d:.1f} | {' '.join(flags(L, s)) or '—'} |")
sys.stdout.reconfigure(encoding="utf-8")
open(os.path.join(HERE, "appendix.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
# counts for the summary
from collections import Counter
c = Counter(f for L in inv["lessons"] for s in L["scenes"] for f in flags(L, s))
print(c)
