/**
 * MasterClass composition: the presenter teaches "on camera" (left) while a teaching board (right) shows what she
 * explains. The board's layout follows each scene's teaching mode:
 *   stage    — a purpose-built animated diagram fills the board (concept, application, recap)
 *   strip    — the diagram (practical view) beside a handwritten notebook strip (theory)
 *   notebook — the notebook fills the board (derivations, worked steps)
 * Knowledge checks first show the question with a visible thinking timer, then the answer layout.
 * Between layouts the notebook glides (one easing, 22 frames); nothing else moves the "camera".
 * All timing comes from the narration's sentence cues; captions are a separate .srt (never burned in).
 */
import React, { useMemo } from 'react';
import { Easing, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { NotepadLesson, NoteItem } from '../compositions/Notepad';
import { WATERMARK } from '../brand/watermark';
import { QUANTUM_BG } from '../brand/quantumBg';
import { e1Frame } from '../brand/presenterE1';
import { FONT, useLocalFonts } from '../styles/fonts';
import { MC, SceneTime } from './kit';
import { CheckStage, STAGES } from './stages';

export type Layout = 'stage' | 'strip' | 'notebook' | 'instructor' | 'whiteboard' | 'fullscreen';
export type Mode = 'A' | 'B' | 'C' | 'D' | 'E' | 'F' | 'G';
export interface StageSpec { kind: string; [k: string]: unknown }
export interface MasterSceneSpec {
  mode: Mode;
  layout?: Layout;
  stage?: StageSpec;
  /** knowledge check: question card until the thinking time ends, then this layout */
  check?: { after: { layout: Layout; stage?: StageSpec } };
}

const normalizeLayout = (l?: Layout): 'stage' | 'strip' | 'notebook' => {
  if (!l || l === 'instructor') return 'strip';
  if (l === 'whiteboard') return 'notebook';
  if (l === 'fullscreen') return 'stage';
  return l;
};
export interface MasterCue { text: string; start: number; end: number; scene: number; pause?: number }
export interface MasterClassProps {
  scenes: any[];
  cues: MasterCue[];
  specs: MasterSceneSpec[];
  notes: { items: NoteItem[]; pageHeaders: string[] };
  voiceLevels?: number[];
  photo?: string;
  durationInSeconds?: number;
  /** Full-screen presenter on the title and outro scenes. Off keeps the presenter in the card circle all the
   * time, so the lip-synced presenter track (face E1) covers the whole video and the title/outro boards show
   * their own content. The full-screen frames are the older face A, so they must stay off for E1 classes. */
  fullStagePresenter?: boolean;
  /** D5: scenes that show the prominent presenter (from render_masterclass.ts); default = first and last scene */
  prominentScenes?: boolean[];
  /** User request 2026-12-24: the prominent presenter while she asks each knowledge-check question and during its
   * thinking pause (the check segment); she returns to the inset when the answer is revealed. */
  prominentChecks?: boolean;
}

const MODE: Record<Mode, { name: string; color: string }> = {
  A: { name: 'Concept', color: MC.cyan },
  B: { name: 'Derivation', color: MC.blue },
  C: { name: 'Geometric view', color: MC.cyan },
  D: { name: 'Quantum application', color: MC.violet },
  E: { name: 'Worked example', color: MC.green },
  F: { name: 'Knowledge check', color: MC.amber },
  G: { name: 'Recap', color: MC.green },
};

export const BOARD = { x: 96, y: 100, w: 1728, h: 806 };
const STRIP_W = 640;
const GAP = 28;
const TRANS = 7; // ~233 ms at 30 fps (restrained fade/layout glide)

type Geo = { s: number; tx: number; ty: number; cx: number; cy: number; cw: number; ch: number; o: number };
const PAGE_X = 300, PAGE_Y = 64;
const geoOf = (layout: Layout): Geo => {
  const norm = normalizeLayout(layout);
  if (norm === 'notebook') {
    const s = 0.82;
    return { s, tx: BOARD.x + (BOARD.w - 1340 * s) / 2 - PAGE_X * s, ty: BOARD.y + 12 - PAGE_Y * s, cx: BOARD.x, cy: BOARD.y, cw: BOARD.w, ch: BOARD.h, o: 1 };
  }
  const s = 0.56;
  const cx = BOARD.x + 14;
  const g = { s, tx: cx - PAGE_X * s, ty: BOARD.y + 24 - PAGE_Y * s, cx, cy: BOARD.y, cw: STRIP_W, ch: BOARD.h, o: 1 };
  return norm === 'strip' ? g : { ...g, o: 0 };
};
const stageRect = (layout: Layout, isOpeningOrOutro = false) => {
  if (isOpeningOrOutro) return { x: 480, y: 112, w: 1344, h: 780 };
  return normalizeLayout(layout) === 'strip'
    ? { x: BOARD.x + STRIP_W + GAP, y: BOARD.y, w: BOARD.w - STRIP_W - GAP, h: BOARD.h }
    : { ...BOARD };
};

type Segment = { scene: number; from: number; layout: Layout; stage?: StageSpec; check?: boolean };

export const MasterClass: React.FC<MasterClassProps> = ({ scenes, cues, specs, notes, voiceLevels = [], photo, fullStagePresenter = true, prominentScenes, prominentChecks = false }) => {
  const isProminent = (i: number) => (prominentScenes ? Boolean(prominentScenes[i]) : i === 0 || i === scenes.length - 1);
  const segBig = (sg?: { scene: number; check?: boolean }) => Boolean(sg) && (isProminent(sg!.scene) || (prominentChecks && Boolean(sg!.check)));
  useLocalFonts();
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();

  const plan = useMemo(() => {
    const starts: number[] = [];
    const sceneCues: number[][] = [];
    const qEndFrame: Array<number | undefined> = [];
    const holdEnd: Array<number | undefined> = [];
    const qCue: number[] = [];
    scenes.forEach((_, i) => {
      const mine = cues.filter((c) => c.scene === i);
      starts[i] = i === 0 ? 0 : Math.round((mine[0]?.start ?? 0) * fps) - 8;
      sceneCues[i] = mine.map((c) => Math.round(c.start * fps));
      const qi = mine.findIndex((c) => (c.pause ?? 0) > 2);
      qCue[i] = Math.max(0, qi);
      qEndFrame[i] = qi >= 0 ? Math.round(mine[qi].end * fps) : undefined;
      holdEnd[i] = qi >= 0 ? Math.round((mine[qi].end + (mine[qi].pause ?? 0)) * fps) - 6 : undefined;
    });
    const ends = scenes.map((_, i) => (i + 1 < scenes.length ? starts[i + 1] : durationInFrames));
    const segs: Segment[] = [];
    scenes.forEach((_, i) => {
      const sp = specs[i] ?? { mode: 'B', layout: 'notebook' };
      if (sp.check && holdEnd[i] !== undefined) {
        segs.push({ scene: i, from: starts[i], layout: 'stage', check: true });
        segs.push({ scene: i, from: holdEnd[i] as number, layout: sp.check.after.layout, stage: sp.check.after.stage });
      } else segs.push({ scene: i, from: starts[i], layout: sp.layout ?? sp.check?.after.layout ?? 'notebook', stage: sp.stage ?? sp.check?.after.stage });
    });
    const sections: string[] = [];
    scenes.forEach((s) => {
      if (s.section && sections[sections.length - 1] !== s.section) sections.push(s.section);
    });
    return { starts, ends, sceneCues, qEndFrame, holdEnd, qCue, segs, sections };
  }, [scenes, cues, specs, fps, durationInFrames]);

  let si = 0;
  while (si + 1 < plan.segs.length && plan.segs[si + 1].from <= frame) si++;
  const seg = plan.segs[si];
  const prevSeg = si > 0 ? plan.segs[si - 1] : undefined;
  const k = interpolate(frame, [seg.from, seg.from + TRANS], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic) });
  const g0 = geoOf(prevSeg?.layout ?? seg.layout), g1 = geoOf(seg.layout);
  const L = (a: number, b: number) => a + (b - a) * k;
  const geo: Geo = { s: L(g0.s, g1.s), tx: L(g0.tx, g1.tx), ty: L(g0.ty, g1.ty), cx: L(g0.cx, g1.cx), cy: L(g0.cy, g1.cy), cw: L(g0.cw, g1.cw), ch: L(g0.ch, g1.ch), o: L(g0.o, g1.o) };

  const scene = scenes[seg.scene] ?? {};
  const spec = specs[seg.scene] ?? { mode: 'B' };
  const isRecapCheck = /recap/i.test(String(scene.section ?? '')) && /check|pause|question/i.test(String(scene.heading ?? scene.type ?? ''));
  const mode = MODE[isRecapCheck ? 'F' : spec.mode] ?? MODE.B;
  const timeOf = (i: number): SceneTime => ({ frame, start: plan.starts[i], end: plan.ends[i], cues: plan.sceneCues[i], qEnd: plan.qEndFrame[i], holdEnd: plan.holdEnd[i] });

  const renderStage = (sg: Segment | undefined, opacity: number) => {
    if (!sg || sg.layout === 'notebook' || opacity <= 0.01) return null;
    const r = stageRect(sg.layout, segBig(sg));
    const sc = scenes[sg.scene];
    const t = timeOf(sg.scene);
    let body: React.ReactNode = null;
    if (sg.check) body = <CheckStage t={t} w={r.w} h={r.h} scene={sc} spec={{}} qCue={plan.qCue[sg.scene]} />;
    else if (sg.stage) {
      const C = STAGES[sg.stage.kind];
      body = C ? <C t={t} w={r.w} h={r.h} scene={sc} spec={sg.stage} /> : null;
    }
    if (!body) return null;
    return (
      <svg key={`${sg.scene}-${sg.from}`} width={r.w} height={r.h} style={{ position: 'absolute', left: r.x, top: r.y, opacity, overflow: 'visible' }}>
        {body}
      </svg>
    );
  };
  const stageFade = interpolate(frame, [seg.from, seg.from + 7], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });

  // voice level (smoothed) for the camera frame and the meter
  const lvl = (f: number) => {
    let s = 0, n = 0;
    for (let d = -2; d <= 2; d++) if (voiceLevels[f + d] !== undefined) (s += voiceLevels[f + d]), n++;
    return n ? s / n : 0;
  };
  const level = lvl(frame);
  const chapter = Math.max(1, plan.sections.indexOf(scene.section) + 1);
  // the hardware background only behind the title (the warm-up recall is a check, not a chapter opening)
  const isChapterOpening = seg.scene === 0 || (seg.scene === 1 && scenes[0]?.section !== scene.section && scene.id !== 'warmup_recall' && !/warm-up/i.test(String(scene.section ?? '')));
  const isBookend = segBig(seg);
  const sceneTitle = scene.heading ?? scene.title ?? scene.headline ?? '';

  return (
    <div style={{ position: 'absolute', inset: 0, background: MC.bg, fontFamily: FONT.ui, overflow: 'hidden' }}>
      {/* Gold hardware & glowing network on chapter openings; solid #081524 navy behind teaching material */}
      {isChapterOpening && (
        <>
          <img src={QUANTUM_BG} alt="" style={{ position: 'absolute', inset: 0, width: 1920, height: 1080, objectFit: 'cover', opacity: 0.42 }} />
          <div style={{ position: 'absolute', inset: 0, background: 'linear-gradient(90deg, rgba(8,21,36,0.92) 0%, rgba(8,21,36,0.72) 55%, rgba(8,21,36,0.58) 100%)' }} />
        </>
      )}

      {/* One compact header + one title + one quiet progress cue */}
      <div style={{ position: 'absolute', left: 96, right: 356, top: 26, display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 16 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 14, minWidth: 0 }}>
          <div style={{ padding: '5px 12px', borderRadius: 8, border: `1.5px solid ${MC.cyan}66`, background: MC.panel, color: MC.cyan, fontSize: 18, fontWeight: 700, letterSpacing: 1.2, whiteSpace: 'nowrap' }}>
            {`CH ${String(chapter).padStart(2, '0')}/${String(plan.sections.length).padStart(2, '0')}`}
          </div>
          <div style={{ color: MC.text, fontSize: 26, fontWeight: 600, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis' }}>
            {scene.section || sceneTitle}
          </div>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, whiteSpace: 'nowrap' }}>
          <span style={{ color: mode.color, fontSize: 16, fontWeight: 700, letterSpacing: 1.2 }}>{mode.name.toUpperCase()}</span>
          <span style={{ color: MC.dim, fontSize: 16, fontWeight: 600 }}>{`${String(seg.scene + 1).padStart(2, '0')}/${String(scenes.length).padStart(2, '0')}`}</span>
        </div>
      </div>
      <div style={{ position: 'absolute', left: 96, right: 96, top: 82, height: 4, borderRadius: 2, background: MC.panelEdge }}>
        <div style={{ width: `${(100 * frame) / durationInFrames}%`, height: '100%', borderRadius: 2, background: MC.cyan }} />
      </div>
      <img src={WATERMARK} alt="" style={{ position: 'absolute', top: 18, right: 96, width: 240, opacity: 0.96, zIndex: 60 }} />

      {/* Teaching board: full-width (5% side margins, clear lower zone for captions & presenter inset) */}
      <div style={{ position: 'absolute', left: BOARD.x, top: BOARD.y, width: BOARD.w, height: BOARD.h, borderRadius: 20, background: isChapterOpening ? 'rgba(17, 40, 61, 0.72)' : MC.panel, border: `1.5px solid ${MC.panelEdge}`, boxShadow: '0 20px 50px rgba(0,0,0,0.45)' }} />
      {k < 0.45 && renderStage(prevSeg, Math.max(0, 1 - k / 0.45))}
      {renderStage(seg, prevSeg && prevSeg.stage ? Math.min(stageFade, Math.max(0, (k - 0.45) / 0.55)) : stageFade)}

      {/* notebook: one instance for the whole lecture, moved/clipped per layout */}
      <div style={{ position: 'absolute', inset: 0, opacity: geo.o, clipPath: `inset(${geo.cy}px ${1920 - geo.cx - geo.cw}px ${1080 - geo.cy - geo.ch}px ${geo.cx}px round 18px)` }}>
        <div style={{ position: 'absolute', left: 0, top: 0, width: 1920, height: 1080, transformOrigin: '0 0', transform: `translate(${geo.tx}px, ${geo.ty}px) scale(${geo.s})` }}>
          <NotepadLesson items={notes.items} cues={cues} pageHeaders={notes.pageHeaders} bare burnCaptions={false} headerOpacity={Math.max(0, Math.min(1, (geo.cw - STRIP_W) / (BOARD.w - STRIP_W)))} />
        </div>
      </div>

      {/* Presenter: prominent for intro/outro (left of stage), small inset in reserved bottom-left margin during detailed work (no equalizers, no zoom loop) */}
      {(() => {
        const prevBookend = segBig(prevSeg ?? seg);
        const p0 = prevBookend ? 1 : 0;
        const p1 = isBookend ? 1 : 0;
        const bp = L(p0, p1);
        const M = (a: number, b: number) => a + (b - a) * bp;

        const px = M(28, 128);
        const py = M(916, 260);
        const size = M(136, 320);

        // D3: face E1 (still + blink); the final video overlays the lip-synced E1 track on this circle
        const lipPhoto = e1Frame(frame);
        return (
          <div style={{ position: 'absolute', left: px, top: py, width: size, height: size, borderRadius: size / 2, overflow: 'hidden', zIndex: 50, border: `${M(2.5, 4)}px solid ${MC.cyan}${Math.round(0x77 + 0x55 * level).toString(16).padStart(2, '0')}`, boxShadow: `0 12px 32px rgba(0,0,0,0.55), 0 0 ${8 + 16 * level}px ${MC.cyan}33`, background: MC.bg2 }}>
            <img src={lipPhoto} alt="" style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 50%' }} />
          </div>
        );
      })()}
    </div>
  );
};
