/**
 * Applies the verified interaction plan (interaction_design/interaction-plan.json) across all 38 classes:
 *   - Base = the RENDERED scene file of each class (item.source.sceneFile: _render_v22 or _render_v23), never the older
 *     root lectures_workspace/notepad copy (fix A1). The previous root file is backed up once in notepad_orig/.
 *   - Updates all 330 topic checks + 38 end-of-class challenges; recap Quick checks are found by heading.
 *   - Inserts 37 opening recall scenes (after scene 0) and 12 module revision scenes (before the outro).
 *   - Regenerates tools/voice/ceo/<class>_sentences.json: one thinking hold per check, after the last question sentence.
 *
 * Decisions of 2026-12-23 (course_redesign/10-implementation-plan.md §0), all as recommended:
 *   D2  the 6 reworded questions keep the ORIGINAL question sentence until each is approved (fix A2: reads item.reviewStatus)
 *   misconception lines, unscripted summaries and notation transitions stay out of the voice until a writer supplies them
 *
 * Fixes: A1 rendered base · A2 reviewStatus · A4 beat 'check' counts as a check · A5 stageCues re-based on the first
 * original answer sentence · A6 module revision voices items[i].spokenAnswer · A7 options/correctOption/refersToVisual.
 *
 * Usage: npx tsx scripts/apply_interactions.ts [B1_02 ...]
 */
import fs from 'fs';
import path from 'path';
import { splitSentences } from '../src/tools/ttsTool';

const ROOT = process.cwd();
const PLAN_PATH = path.join(ROOT, 'interaction_design', 'interaction-plan.json');
const NOTEPAD_DIR = path.join(ROOT, 'lectures_workspace', 'notepad');
const NOTEPAD_ORIG = path.join(ROOT, 'lectures_workspace', 'notepad_orig');
const SENT_DIR = path.join(ROOT, 'tools', 'voice', 'ceo');
const SENT_ORIG = path.join(ROOT, 'tools', 'voice', 'ceo_orig');

fs.mkdirSync(NOTEPAD_ORIG, { recursive: true });
fs.mkdirSync(SENT_ORIG, { recursive: true });

const plan = JSON.parse(fs.readFileSync(PLAN_PATH, 'utf8'));
const filter = new Set(process.argv.slice(2).map((s) => s.toUpperCase()));

const revByClass = new Map<string, any>();
for (const mr of plan.moduleRevisions ?? []) {
  const cid = String(mr.placement ?? '').split(':')[0].trim();
  if (cid) revByClass.set(cid, mr);
}

const sentences = (t: unknown) => splitSentences(String(t ?? '').trim()).filter(Boolean);
const norm = (t: string) => t.replace(/\s+/g, ' ').trim().toLowerCase();
const stripPause = (t: string) => t.replace(/^\s*pause\s*[:.\-–—]\s*/i, '');

/** A4: every way a scene can be a check (type, beat or heading). */
export function isCheckScene(s: any): boolean {
  const t = String(s.type ?? '').toLowerCase();
  return (
    t.includes('pause') || t.includes('check') || t.includes('question') || t === 'module_revision' ||
    String(s.beat ?? '').toLowerCase() === 'check' || /^quick check/i.test(String(s.heading ?? ''))
  );
}

function buildInteractionNarration(item: any, origNarration: string) {
  const skipped: string[] = [];
  const stillNeeds: string[] = item.verification?.stillNeeds ?? [];
  const needsWordingApproval = item.reviewStatus === 'answer_verified__new_wording_needs_approval'; // A2

  const origParts = sentences(origNarration);
  const origQIdx = origParts.findIndex((p) => p.trim().endsWith('?'));
  const origQCount = origQIdx >= 0 ? origQIdx + 1 : 1;
  const origQuestion = stripPause(origParts.slice(0, origQCount).join(' '));

  // D2: until approved, the spoken question is the original sentence (only a "Pause:" opener removed)
  const question = needsWordingApproval ? origQuestion : String(item.spokenQuestion ?? origQuestion).trim();
  if (needsWordingApproval) skipped.push('new_wording_needs_approval');
  const head = [item.spokenInvitation, question, item.thinkingPrompt].map((x) => String(x ?? '').trim()).filter(Boolean);
  const headCount = sentences(head.join(' ')).length;

  const parts: string[] = [...head];
  const explanation = String(item.explanationNarration ?? '').trim();
  if (explanation) parts.push(explanation);
  if (item.conditionalFeedback) parts.push(String(item.conditionalFeedback).trim());
  if (item.misconceptionFeedback) skipped.push('misconception_needs_review');
  const needsSummaryWriter = stillNeeds.some((s: string) => /summary/i.test(s));
  if (item.summaryNarration && !needsSummaryWriter) parts.push(String(item.summaryNarration).trim());
  else if (item.summaryNarration || item.summaryOnScreen) skipped.push('summary_needs_spoken_form');
  const needsTransWriter = stillNeeds.some((s: string) => /transition/i.test(s));
  if (item.transitionNarration && !needsTransWriter) parts.push(String(item.transitionNarration).trim());
  else if (item.transitionNarration) skipped.push('transition_needs_spoken_form');

  // A5: where does the original answer start in the new narration? (after the head and the reveal phrase)
  const expParts = sentences(explanation);
  const firstAnswer = origParts[origQCount];
  let revealCount = firstAnswer ? expParts.findIndex((p) => norm(p) === norm(firstAnswer)) : -1;
  if (revealCount < 0) revealCount = /^(let's check|here is the reasoning|let's see|let's work through it together)/i.test(explanation) ? 1 : 0;

  return {
    narration: parts.join(' '),
    holdAfter: headCount - 1, // sentence index (within the scene) the thinking hold follows
    holdText: head.join(' '), // voiced separately, so a short reveal ("Let's check.") is never merged into the question
    answerShift: headCount + revealCount - origQCount, // added to original stage cues that point into the answer
    origQCount,
    skippedParts: skipped,
  };
}

let updatedClasses = 0, updatedChecks = 0, addedRecalls = 0, addedRevisions = 0;
const report: any[] = [];

for (const cls of plan.classes ?? []) {
  const classId: string = cls.classId;
  if (filter.size > 0 && !filter.has(classId)) continue;

  const sceneFile = path.join(NOTEPAD_DIR, `${classId}_scenes.json`);
  const origSceneFile = path.join(NOTEPAD_ORIG, `${classId}_scenes.json`);
  const sentFile = path.join(SENT_DIR, `${classId}_sentences.json`);
  const origSentFile = path.join(SENT_ORIG, `${classId}_sentences.json`);

  // A1: base = the rendered scene file named in the plan
  const renderedRel = cls.topics?.[0]?.source?.sceneFile;
  const renderedFile = renderedRel ? path.join(ROOT, renderedRel) : '';
  if (!renderedFile || !fs.existsSync(renderedFile)) {
    console.warn(`SKIP ${classId}: rendered scene file not found (${renderedRel})`);
    continue;
  }
  if (fs.existsSync(sceneFile) && !fs.existsSync(origSceneFile)) fs.copyFileSync(sceneFile, origSceneFile);
  if (fs.existsSync(sentFile) && !fs.existsSync(origSentFile)) fs.copyFileSync(sentFile, origSentFile);

  const doc = JSON.parse(fs.readFileSync(renderedFile, 'utf8'));
  const scenes: any[] = Array.isArray(doc) ? doc : doc.scenes ?? [];

  const bySceneId = new Map<string, any>();
  for (const t of cls.topics ?? []) if (t.source?.sceneId) bySceneId.set(t.source.sceneId, t);
  const eoc = cls.endOfClass?.cumulativeChallenge;
  if (eoc?.source?.sceneId) bySceneId.set(eoc.source.sceneId, eoc);

  const skippedAll: string[] = [];
  for (const s of scenes) {
    const item = bySceneId.get(s.id);
    if (!item) continue;
    const r = buildInteractionNarration(item, s.narration);
    s.narration = r.narration;
    s.holdAfter = r.holdAfter;
    s.holdText = r.holdText;
    s.thinkSeconds = Number(item.thinkingSeconds) || 8;
    s.invitePause = Boolean(item.invitePause);
    s.refersToVisual = Boolean(item.refersToVisual); // A7
    if (Array.isArray(item.options) && item.options.length) {
      s.options = item.options;
      s.correctOption = item.correctOption;
    }
    if (item.onScreenQuestion && (item.role === 'end_of_class_challenge' || /^quick check/i.test(String(s.heading ?? '')) || !s.subheading)) {
      s.subheading = item.onScreenQuestion;
    }
    if (Array.isArray(s.stageCues)) {
      s.stageCues = s.stageCues.map((c: number) => (c >= r.origQCount ? Math.max(r.holdAfter + 1, c + r.answerShift) : c)); // A5
    }
    if (!isCheckScene(s)) s.beat = 'check'; // A4: make the scene recognisable as a check everywhere
    skippedAll.push(...r.skippedParts.map((k) => `${s.id}:${k}`));
    updatedChecks++;
  }

  const recall = cls.openingRecall;
  if (recall && recall.id && scenes.length > 1) {
    scenes.splice(1, 0, {
      id: 'warmup_recall',
      type: 'pause_question',
      beat: 'check',
      section: 'Warm-up',
      heading: 'From last class',
      subheading: recall.onScreenQuestion,
      steps: recall.answerSteps ?? [],
      thinkSeconds: Number(recall.thinkingSeconds) || 8,
      invitePause: Boolean(recall.invitePause),
      holdAfter: sentences(recall.instructorNarration).length - 1,
      holdText: String(recall.instructorNarration ?? '').trim(),
      narration: [recall.instructorNarration, recall.explanationNarration, recall.transitionNarration].filter(Boolean).join(' '),
    });
    addedRecalls++;
  }

  const mr = revByClass.get(classId);
  if (mr && Array.isArray(mr.items) && mr.items.length > 0 && scenes.length > 2) {
    // A6: spoken answers are each source item's own explanation (notation-free), not the on-screen answer
    const answers = mr.items.map((it: any, idx: number) => `Question ${idx + 1}. ${String(it.spokenAnswer ?? '').trim()}`).join(' ');
    scenes.splice(scenes.length - 1, 0, {
      id: 'module_revision',
      type: 'module_revision',
      beat: 'check',
      section: 'Module Revision',
      heading: `${mr.moduleId} Module Revision`,
      subheading: mr.moduleTitle ?? 'Module Revision',
      revisionItems: mr.items.map((it: any) => ({ question: it.onScreenQuestion, answer: it.correctAnswer, steps: it.answerSteps ?? [] })),
      thinkSeconds: Number(mr.thinkingSeconds) || 30,
      invitePause: true,
      holdAfter: sentences(mr.instructorNarration).length - 1,
      holdText: String(mr.instructorNarration ?? '').trim(),
      narration: [mr.instructorNarration, mr.revealNarration, answers].filter(Boolean).join(' '),
    });
    addedRevisions++;
  }

  if (Array.isArray(doc)) fs.writeFileSync(sceneFile, JSON.stringify(scenes, null, 1));
  else fs.writeFileSync(sceneFile, JSON.stringify({ ...doc, scenes }, null, 1));

  // sentence list: one hold per check scene, after sentence `holdAfter` (falls back to the first "?")
  const out: Array<{ text: string; pause: number; scene: number }> = [];
  scenes.forEach((s: any, i: number) => {
    const narr = String(s.narration ?? '').trim();
    const ht = String(s.holdText ?? '');
    const parts = ht && narr.startsWith(ht) ? [...sentences(ht), ...sentences(narr.slice(ht.length))] : sentences(narr);
    const pauseIdx = !isCheckScene(s) ? -1 : Number.isInteger(s.holdAfter) && s.holdAfter >= 0 ? s.holdAfter : parts.findIndex((p) => p.trim().endsWith('?'));
    parts.forEach((p, k) => {
      let pause = 0.65;
      if (k === pauseIdx) pause = Number(s.thinkSeconds) || 8;
      if (k === parts.length - 1) pause = Math.max(pause, 0.9);
      out.push({ text: p.trim(), pause, scene: i });
    });
  });
  fs.writeFileSync(sentFile, JSON.stringify(out, null, 1));
  report.push({ classId, base: renderedRel, checks: bySceneId.size, skipped: skippedAll });
  updatedClasses++;
}

fs.writeFileSync(path.join(NOTEPAD_DIR, '_apply_interactions_report.json'), JSON.stringify(report, null, 1));
console.log(`Applied interactions: ${updatedClasses} classes, ${updatedChecks} checks updated, ${addedRecalls} opening recalls, ${addedRevisions} module revisions.`);
