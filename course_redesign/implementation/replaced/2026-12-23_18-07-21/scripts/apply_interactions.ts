/**
 * Applies the verified interaction plan (interaction_design/interaction-plan.json) across all 38 classes:
 *   - Backs up original lectures_workspace/notepad/<class>_scenes.json & tools/voice/ceo/<class>_sentences.json
 *   - Updates all 330 topic checks + 38 recap Quick checks (leaving unapproved 6* rewordings, 101 misconceptions,
 *     87 unscripted summaries & 5 notation transitions out of spoken narration per implementation plan Section 5)
 *   - Inserts 37 opening recall scenes (after seg_01_s1) and 12 module revision scenes (before outro)
 *   - Regenerates tools/voice/ceo/<class>_sentences.json with type-based thinking pauses (6–30s)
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

function buildInteractionNarration(item: any, origNarration: string): { narration: string; qSentencesDelta: number; skippedParts: string[] } {
  const skipped: string[] = [];
  const stillNeeds: string[] = item.verification?.stillNeeds ?? [];
  const needsWordingApproval = item.verification?.status === 'answer_verified__new_wording_needs_approval';

  const origParts = splitSentences(String(origNarration ?? '').trim()).filter(Boolean);
  const origQIdx = origParts.findIndex((p) => p.trim().endsWith('?'));
  const origQCount = origQIdx >= 0 ? origQIdx + 1 : 1;

  let qNarration: string;
  if (needsWordingApproval) {
    // Keep original spoken question until the 6* rewordings are approved
    qNarration = origParts.slice(0, origQCount).join(' ');
    skipped.push('new_wording_needs_approval');
  } else {
    qNarration = String(item.instructorQuestionNarration ?? origParts.slice(0, origQCount).join(' ')).trim();
  }

  const parts: string[] = [qNarration];
  if (item.thinkingPrompt) parts.push(String(item.thinkingPrompt).trim());
  if (item.explanationNarration) parts.push(String(item.explanationNarration).trim());
  if (item.conditionalFeedback) parts.push(String(item.conditionalFeedback).trim());

  // Leave unreviewed misconceptions, unscripted summaries, and notation transitions out of narration
  if (item.misconceptionFeedback) skipped.push('misconception_needs_review');
  const needsSummaryWriter = stillNeeds.some((s: string) => /summary/i.test(s));
  if (item.summaryNarration && !needsSummaryWriter) {
    parts.push(String(item.summaryNarration).trim());
  } else if (item.summaryNarration || item.summaryOnScreen) {
    skipped.push('summary_needs_spoken_form');
  }
  const needsTransWriter = stillNeeds.some((s: string) => /transition/i.test(s));
  if (item.transitionNarration && !needsTransWriter) {
    parts.push(String(item.transitionNarration).trim());
  } else if (item.transitionNarration) {
    skipped.push('transition_needs_spoken_form');
  }

  const newQParts = splitSentences([qNarration, item.thinkingPrompt].filter(Boolean).join(' ')).filter(Boolean);
  const newQCount = newQParts.length;
  return {
    narration: parts.filter(Boolean).join(' '),
    qSentencesDelta: newQCount - origQCount,
    skippedParts: skipped,
  };
}

let updatedClasses = 0;
let updatedChecks = 0;
let addedRecalls = 0;
let addedRevisions = 0;

for (const cls of plan.classes ?? []) {
  const classId: string = cls.classId;
  if (filter.size > 0 && !filter.has(classId)) continue;

  const sceneFile = path.join(NOTEPAD_DIR, `${classId}_scenes.json`);
  const origSceneFile = path.join(NOTEPAD_ORIG, `${classId}_scenes.json`);
  const sentFile = path.join(SENT_DIR, `${classId}_sentences.json`);
  const origSentFile = path.join(SENT_ORIG, `${classId}_sentences.json`);

  if (!fs.existsSync(sceneFile)) {
    console.warn(`SKIP ${classId}: missing ${sceneFile}`);
    continue;
  }

  // Backup originals once before any mutation
  if (!fs.existsSync(origSceneFile)) fs.copyFileSync(sceneFile, origSceneFile);
  if (fs.existsSync(sentFile) && !fs.existsSync(origSentFile)) fs.copyFileSync(sentFile, origSentFile);

  // Always read from the clean original backup so re-running is idempotent
  const doc = JSON.parse(fs.readFileSync(origSceneFile, 'utf8'));
  const scenes: any[] = doc.scenes ?? [];

  // Map topic interactions + end-of-class cumulative challenge by source.sceneId
  const bySceneId = new Map<string, any>();
  for (const t of cls.topics ?? []) {
    if (t.source?.sceneId) bySceneId.set(t.source.sceneId, t);
  }
  const eoc = cls.endOfClass?.cumulativeChallenge;
  if (eoc?.source?.sceneId) bySceneId.set(eoc.source.sceneId, eoc);

  for (const s of scenes) {
    const item = bySceneId.get(s.id);
    if (!item) continue;
    const { narration, qSentencesDelta } = buildInteractionNarration(item, s.narration);
    s.narration = narration;
    s.thinkSeconds = Number(item.thinkingSeconds) || 8;
    s.invitePause = Boolean(item.invitePause);
    s.refersToVisual = Boolean(item.refersToVisual);
    if (item.options) s.options = item.options;
    if (item.onScreenQuestion && (item.role === 'end_of_class_challenge' || /^quick check/i.test(String(s.heading ?? '')) || !s.subheading)) {
      s.subheading = item.onScreenQuestion;
    }
    if (Array.isArray(s.stageCues) && qSentencesDelta !== 0) {
      s.stageCues = s.stageCues.map((c: number) => Math.max(0, c + qSentencesDelta));
    }
    updatedChecks++;
  }

  // Insert opening recall after scene 0 (title) if planned
  const recall = cls.openingRecall;
  if (recall && recall.id && scenes.length > 1) {
    const recallScene = {
      id: 'warmup_recall',
      type: 'pause_question',
      section: 'Warm-up',
      heading: 'From last class',
      subheading: recall.onScreenQuestion,
      steps: recall.answerSteps ?? [],
      thinkSeconds: Number(recall.thinkingSeconds) || 8,
      invitePause: Boolean(recall.invitePause),
      narration: [recall.instructorNarration, recall.explanationNarration].filter(Boolean).join(' '),
    };
    scenes.splice(1, 0, recallScene);
    addedRecalls++;
  }

  // Insert module revision before outro if this is the last class of a module
  const mr = revByClass.get(classId);
  if (mr && Array.isArray(mr.items) && mr.items.length > 0 && scenes.length > 2) {
    const revAnswerLines = mr.items.map((it: any, idx: number) => `Question ${idx + 1}: ${it.correctAnswer}.`).join(' ');
    const revScene = {
      id: 'module_revision',
      type: 'module_revision',
      section: 'Module Revision',
      heading: `${mr.moduleId} Module Revision`,
      subheading: mr.moduleTitle ?? 'Module Revision',
      revisionItems: mr.items.map((it: any) => ({
        question: it.onScreenQuestion,
        answer: it.correctAnswer,
        steps: it.answerSteps ?? [],
      })),
      thinkSeconds: Number(mr.thinkingSeconds) || 30,
      invitePause: true,
      narration: [mr.instructorNarration, revAnswerLines].filter(Boolean).join(' '),
    };
    scenes.splice(scenes.length - 1, 0, revScene);
    addedRevisions++;
  }

  doc.scenes = scenes;
  fs.writeFileSync(sceneFile, JSON.stringify(doc, null, 1));

  // Regenerate sentence list for TTS with type-based thinking pauses
  const sentences: Array<{ text: string; pause: number; scene: number }> = [];
  scenes.forEach((s: any, i: number) => {
    const parts = splitSentences(String(s.narration ?? '').trim()).filter(Boolean);
    const isCheck =
      s.type === 'pause_question' ||
      s.type === 'pause_check' ||
      s.type === 'module_revision' ||
      /^quick check/i.test(String(s.heading ?? ''));
    const qIdx = isCheck ? parts.findIndex((p) => p.trim().endsWith('?')) : -1;
    // For module_revision (if no '?'), pause after the "Pause the video..." sentence
    const pauseIdx = qIdx >= 0 ? qIdx : s.type === 'module_revision' ? parts.findIndex((p) => /pause the video/i.test(p)) : -1;
    parts.forEach((p, k) => {
      let pause = 0.65;
      if (k === pauseIdx) pause = Number(s.thinkSeconds) || 8;
      if (k === parts.length - 1) pause = Math.max(pause, 0.9);
      sentences.push({ text: p.trim(), pause, scene: i });
    });
  });
  fs.writeFileSync(sentFile, JSON.stringify(sentences, null, 1));
  updatedClasses++;
}

console.log(`Applied interactions: ${updatedClasses} classes, ${updatedChecks} checks updated, ${addedRecalls} opening recalls, ${addedRevisions} module revisions.`);
