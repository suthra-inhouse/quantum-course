"""Inventory of the 38 Beginner lessons: what was rendered, from which source, with real timings.
Run from quantum-course/. Writes inventory.json next to this script. Reads only."""
import json, os, re, subprocess, sys, glob, hashlib

ROOT = os.getcwd()
HERE = os.path.dirname(os.path.abspath(__file__))
OUT_VIDEOS = "output/Quantum_Beginner_38_Videos_18-12-2026"
LOGS = "output/Quantum_Beginner_38_Videos_18-12-2026_output_logs"
FFPROBE = os.path.abspath("node_modules/@ffprobe-installer/win32-x64/ffprobe.exe")
REDO = set()
for line in open(f"{LOGS}/progress.txt", encoding="utf-8", errors="replace"):
    m = re.search(r"redo finished (\S+)", line)
    if m:
        REDO.add(m.group(1))

cur = json.load(open("lectures_workspace/course/curriculum.json", encoding="utf-8"))
titles = {}
for mod_id, mod in cur["modules"].items():
    for c in mod.get("classes", []):
        titles[c["classId"]] = {"title": c.get("title"), "module": mod_id, "moduleTitle": mod.get("moduleTitle"),
                                "targetSeconds": c.get("targetDurationSeconds")}

plan_rows = {}
for line in open(f"{LOGS}/plan.tsv", encoding="utf-8"):
    p = line.rstrip("\n").split("\t")
    if len(p) >= 4:
        plan_rows.setdefault(p[0], {})[int(p[1])] = {"type": p[2], "layout": p[3]}

notepad_src = open("_render_v23/scripts/masterclass/notepadScenes.ts", encoding="utf-8").read()
hand_specs = {os.path.basename(f)[:-3] for f in glob.glob("_render_v23/scripts/masterclass/B*.ts")}
visuals_src = open("_render_v23/scripts/masterclass/sceneVisuals.ts", encoding="utf-8").read()

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:12] if os.path.exists(p) else None

def duration(p):
    r = subprocess.run([FFPROBE, "-v", "error", "-show_entries", "format=duration:stream=width,height,codec_type",
                        "-of", "json", p], capture_output=True, text=True)
    j = json.loads(r.stdout or "{}")
    v = [s for s in j.get("streams", []) if s.get("codec_type") == "video"]
    return float(j.get("format", {}).get("duration", 0)), (v[0]["width"], v[0]["height"]) if v else None

def strings(x, skip=("narration", "cues", "sources", "beat", "type", "id", "glyphs")):
    """All on-screen strings in a scene (everything except narration and metadata)."""
    out = []
    if isinstance(x, str):
        out.append(x)
    elif isinstance(x, list):
        for v in x:
            out += strings(v, skip)
    elif isinstance(x, dict):
        for k, v in x.items():
            if k in skip:
                continue
            out += strings(v, skip)
    return out

ids = sorted({os.path.basename(f).split("_masterclass")[0] for f in glob.glob(f"{OUT_VIDEOS}/*_masterclass.mp4")},
             key=lambda s: (int(re.match(r"B(\d+)", s).group(1)), s))
lessons = []
for cid in ids:
    ver = "_render_v23" if cid in REDO else "_render_v22"
    scenes_path = f"{ver}/lectures_workspace/notepad/{cid}_scenes.json"
    ep = json.load(open(scenes_path, encoding="utf-8"))
    cue_path = f"_render_v23/overrides/{cid}_woman.cues.json" if ver == "_render_v23" and os.path.exists(f"_render_v23/overrides/{cid}_woman.cues.json") else f"tools/voice/woman/{cid}_woman.cues.json"
    cues = json.load(open(cue_path, encoding="utf-8"))
    vid = f"{OUT_VIDEOS}/{cid}_masterclass.mp4"
    dur, wh = duration(vid)
    expected = cues[-1]["end"] + 2
    np_ids = set()
    m = re.search(rf"\b{cid}: \{{([^}}]*)\}}", notepad_src)
    if m:
        np_ids = {int(n) for n in re.findall(r"(\d+):", m.group(1))}
    sv = re.search(rf"\b{cid}: \{{", visuals_src) is not None
    sc_out = []
    n = len(ep["scenes"])
    for i, s in enumerate(ep["scenes"]):
        mine = [c for c in cues if c["scene"] == i]
        nxt = next((c for c in cues if c["scene"] > i), None)
        start = 0.0 if i == 0 else (mine[0]["start"] if mine else None)
        end = nxt["start"] if nxt else dur
        txt = strings(s)
        items = max([len(v) for v in s.values() if isinstance(v, list) and v and isinstance(v[0], (str, dict))] + [0])
        sc_out.append({
            "n": i + 1, "type": s.get("type"), "heading": s.get("heading", ""), "subheading": s.get("subheading", ""),
            "start": round(start, 2) if start is not None else None, "end": round(end, 2),
            "onscreen_chars": sum(len(t) for t in txt), "longest_string": max(txt, key=len) if txt else "",
            "list_items": items, "narration_words": len(str(s.get("narration", "")).split()),
            "sentences": len(mine), "layout": plan_rows.get(cid, {}).get(i + 1, {}).get("layout"),
            "notepad": (i + 1) in np_ids, "keys": sorted(k for k in s.keys() if k not in ("narration",)),
        })
    cc = glob.glob(f"course_content/*/{cid}/plan.json")
    lessons.append({
        "id": cid, **titles.get(cid, {}), "render_version": ver, "scenes_file": scenes_path,
        "scenes_sha": sha(scenes_path), "workspace_sha": sha(f"lectures_workspace/notepad/{cid}_scenes.json"),
        "cue_file": cue_path, "video": vid, "video_seconds": round(dur, 2), "video_size": wh,
        "expected_seconds": round(expected, 2), "duration_gap": round(dur - expected, 2),
        "hand_specs": cid in hand_specs, "scene_visuals": sv, "scenes": sc_out, "scene_count": n,
        "plan_tsv_rows": len(plan_rows.get(cid, {})),
        "course_content_plan": cc[0] if cc else None,
        "course_content_segments": len(glob.glob(f"course_content/*/{cid}/seg_*.json")),
        "srt_in_archive": glob.glob(f"archive/**/PENDRIVE_38_QUANTUM/{cid}_masterclass.srt", recursive=True)[:1],
    })
json.dump({"lessons": lessons, "redo": sorted(REDO)}, open(os.path.join(HERE, "inventory.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
sys.stdout.reconfigure(encoding="utf-8")
for L in lessons:
    print(f"{L['id']:7} {L['render_version'][-3:]} scenes={L['scene_count']:3} plan={L['plan_tsv_rows']:3} vid={L['video_seconds']:7.1f}s exp={L['expected_seconds']:7.1f} gap={L['duration_gap']:+.2f} {L['video_size']} hand={int(L['hand_specs'])} vis={int(L['scene_visuals'])} np={sum(s['notepad'] for s in L['scenes'])} cc={L['course_content_segments']} ws={'=' if L['scenes_sha']==L['workspace_sha'] else 'DIFF'} srt={len(L['srt_in_archive'])} | {L.get('title')}")
