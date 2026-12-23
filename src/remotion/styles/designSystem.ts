/**
 * Shared design tokens for every lecture video (1920×1080, 30 fps). Scenes take sizes, timings and
 * colours from here so all lessons look and move the same way.
 *
 * Colour meaning (never decorative):
 *   white  – main content, neutral notation
 *   cyan   – first component: real axis, the vector / number z, |0⟩
 *   pink   – second component: imaginary axis, conjugate z*, |1⟩
 *   amber  – what is being pointed at now: the question, an angle, the term being changed
 *   violet – a second basis / transformed description
 *   green  – a verified result or final answer
 */
export const COLOR = {
  // backgrounds (Shared Brief Decision 1)
  bg: '#081524', // Solid navy behind teaching material
  bg2: '#0B1E33',
  card: '#11283D', // Panel surface
  // content
  text: '#F4F8FF', // Primary text
  muted: '#B6C7DE',
  cyan: '#57E5DB', // Current operation / primary accent
  pink: '#F472B6',
  violet: '#9475E8', // Second basis / transformed description
  amber: '#FFD06E', // Result / highlight
  green: '#34D399',
  axis: '#E2E8F0',
  grid: 'rgba(255,255,255,0.06)',
  gridMajor: 'rgba(87, 229, 219, 0.14)',
  /** card surfaces */
  surface: 'rgba(17, 40, 61, 0.92)',
  surfaceBorder: 'rgba(87, 229, 219, 0.28)',
  surfaceShadow: '0 20px 45px rgba(0, 0, 0, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.08)',
  glowCyan: 'rgba(87, 229, 219, 0.35)',
  glowPink: 'rgba(244, 114, 182, 0.35)',
  glowAmber: 'rgba(255, 208, 110, 0.40)',
  glowGreen: 'rgba(52, 211, 153, 0.40)',
} as const;

/** "#RRGGBB" + alpha 0..1 → rgba(), for tinted fills and glows. */
export const alpha = (hex: string, a: number) => {
  const n = parseInt(hex.slice(1), 16);
  return `rgba(${(n >> 16) & 255}, ${(n >> 8) & 255}, ${n & 255}, ${a})`;
};

/** Type scale in px at 1920×1080 (before the caption-band scale of ≈0.9). */
export const TYPE = {
  title: 56, // scene heading
  sectionLabel: 22, // top-left chapter label
  math: 56, // main equation line
  mathLong: 46, // main equation line when it is long
  support: 30, // supporting explanation, subheading
  note: 28, // the note under an equation line
  label: 28, // diagram labels
  meta: 20, // small metadata
  caption: 28,
} as const;

/** Animation lengths in frames at 30 fps. */
export const MOTION = {
  small: 10, // ≈330 ms: small element appears
  reveal: 15, // ≈500 ms: one equation line
  major: 20, // ≈670 ms: diagram construction step
} as const;

/** Space kept clear at the bottom of the scene layer. The caption band below the scene is reserved
 *  separately (CAPTION_BAND_PX in DynamicVideo), so scenes only need breathing room here. */
export const SCENE_PADDING = { top: 54, side: 86, bottom: 56 } as const;

/** Mathematical serif with lining figures. */
export const MATH_FONT = "'Cambria Math', Cambria, 'Times New Roman', serif";
export const UI_FONT = "'Helvetica Neue', Helvetica, 'Jost', Arial, sans-serif";
export const HEADING_FONT = "'Futura', 'Jost', 'Helvetica Neue', Arial, sans-serif";
