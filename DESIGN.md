# DESIGN.md

> A quiet museum on rice paper: ink-black type, one vermilion seal, and motion that moves like water.

## 1. Visual Theme & Atmosphere

**Style**: Chinese Elegant, refined (style seed 6, kept close to the site's existing ink-on-paper look)
**Keywords**: ink, rice paper, seal stamp, museum wall label, unhurried, editorial, restrained
**Tone**: calm, scholarly, respectful of a religious tradition. NOT flashy, NOT techy, NOT "startup landing page"
**Feel**: walking into a quiet gallery where each room has one large character painted on the wall

**Interaction Tier**: L2 Smooth interaction (scroll reveal, light parallax, nav that changes on scroll)
**Fallback tier**: L1. One switch, `MOTION_TIER` at the top of `motion.js`, turns every L2-only effect off.
**Dependencies**: CSS + vanilla JS only (IntersectionObserver, requestAnimationFrame). Leaflet 1.9.4 for the map only. No GSAP, no Lenis, no WebGL.

## 2. Color Palette & Roles

```css
:root {
  /* Backgrounds */
  --bg: #f4efe3;              /* rice paper: page background */
  --surface: #fbf8f1;         /* cards, legend, label cards */
  --surface-alt: #ebe3d1;     /* image wells, alternating bands */
  --surface-hover: #e6ddc8;   /* hovered rows and cards */
  --surface-ink: #1d1b18;     /* dark band (marquee), hero overlay base */

  /* Borders */
  --border: #cfc5b0;          /* hairlines */
  --border-hover: #1d1b18;    /* hovered card edge */

  /* Text */
  --text: #1d1b18;            /* headings, body */
  --text-secondary: #4a4640;  /* captions, deks */
  --text-tertiary: #7a7366;   /* credits, labels */
  --text-on-ink: #f4efe3;     /* text on dark bands and photos */

  /* Accent */
  --accent: #9e3324;          /* vermilion seal: links, kickers, active nav */
  --accent-hover: #7d2619;
  --accent-light: #d9705c;     /* vermilion for text on dark ink (hero keyword, word band) */
  --jade: #3f5e55;            /* map: present-day shading */
  --route-blue: #2f5d8a;      /* map: relocation routes */
  --route-green: #5b7f3a;     /* map: stimulus routes */
  --highlight: #fff3c4;       /* "to do" placeholders for the student */

  /* RGB variants for rgba() */
  --bg-rgb: 244, 239, 227;
  --ink-rgb: 29, 27, 24;
  --accent-rgb: 158, 51, 36;
  --jade-rgb: 63, 94, 85;

  /* Semantic */
  --success: #3f5e55;
  --error: #9e3324;
  --warning: #b07a1f;
}
```

**Color Rules:**
- Every color in CSS and JS comes from these variables. No hex values outside `:root`.
- One accent per view: vermilion. Jade, blue, and green appear only on the map, where they encode data.
- Dark ink bands are rare: the landing hero overlay and the marquee band only.

## 3. Typography Rules

**Font Stack:**
```css
@import url('https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;0,6..72,700;1,6..72,400&family=Noto+Serif+TC:wght@400;600&display=swap');
--serif: "Newsreader", Georgia, "Times New Roman", serif;
--han: "Noto Serif TC", "Songti TC", "PMingLiU", serif;
```

| Role | Font | Size | Weight | Line Height | Letter Spacing |
|------|------|------|--------|-------------|----------------|
| Landing H1 | Newsreader | clamp(3.75rem, 9vw, 7.5rem) | 700 | 0.95 | -0.02em |
| Gallery H1 | Newsreader | clamp(2.2rem, 5vw, 3.6rem) | 500 | 1.05 | -0.01em |
| Section H2 | Newsreader | 1.6rem | 500 | 1.2 | 0 |
| H3 | Newsreader | 1.1rem | 600 | 1.3 | — |
| Body | Newsreader | 1.125rem (18px base) | 400 | 1.65 | — |
| Label / kicker | Newsreader | 0.75rem | 500 | 1.3 | 0.14em, uppercase |
| Chinese display | Noto Serif TC | 5–9rem | 400 | 0.9 | 0.02em |
| Caption | Newsreader | 0.88rem | 400 | 1.5 | — |

**Typography Rules:**
- Body text column max 40rem (about 70 characters).
- Chinese characters always use `--han` and keep a pinyin and English gloss nearby.
- Italic is for titles of works and for the question on the landing page, nothing else.
- **NEVER use**: Inter, Roboto, Arial, system-ui as a visible face; script or brush fonts; all-caps body text.

**Text Decoration** (text-decoration-rules.md, Chinese Elegant is closest to "Minimal Pure" in the table):
- Landing H1: no gradient, no shadow. One keyword in solid `--accent`.
- On the hero photo, the H1 sits on a dark overlay instead of using text-shadow.
- Section H2: no gradient, no shadow.
- Kicker labels: color only, no underline bar.
- Body paragraphs: never decorated.

## 4. Component Stylings

### Buttons
```css
.btn {
  display: inline-flex; align-items: center; gap: 0.6rem;
  min-height: 48px; padding: 0 1.5rem;
  font: 500 0.85rem/1 var(--serif); letter-spacing: 0.12em; text-transform: uppercase;
  color: var(--text-on-ink); background: var(--accent);
  border: 1px solid var(--accent); border-radius: 3px;
  text-decoration: none; cursor: pointer;
  transition: background 0.25s ease, border-color 0.25s ease, transform 0.25s ease;
}
.btn:hover { background: var(--accent-hover); border-color: var(--accent-hover); color: var(--text-on-ink); }
.btn:active { transform: scale(0.97); }
.btn:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
.btn[aria-disabled="true"], .btn:disabled { opacity: 0.45; pointer-events: none; }

.btn-ghost { background: transparent; color: var(--text-on-ink); border-color: rgba(var(--bg-rgb), 0.6); }
.btn-ghost:hover { background: rgba(var(--bg-rgb), 0.12); border-color: var(--text-on-ink); }
```

### Cards (gallery tiles on the landing page)
```css
.tile {
  position: relative; display: flex; flex-direction: column; justify-content: flex-end;
  min-height: 220px; padding: 1.4rem; overflow: hidden;
  background: var(--surface); border: 1px solid var(--border); border-radius: 4px;
  color: var(--text); text-decoration: none;
  transition: border-color 0.3s ease, transform 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}
.tile:hover { border-color: var(--border-hover); transform: translateY(-3px); }
.tile:active { transform: translateY(-1px); }
.tile:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
.tile img { transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1); }
.tile:hover img { transform: scale(1.04); }
```

### Navigation
```css
.masthead { position: sticky; top: 0; background: var(--bg); border-bottom: 1px solid var(--border);
  transition: background 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease; }
.masthead.over-hero { position: fixed; left: 0; right: 0; background: transparent; border-color: transparent; color: var(--text-on-ink); }
.masthead.scrolled { background: rgba(var(--bg-rgb), 0.9); backdrop-filter: blur(10px);
  border-bottom-color: var(--border); box-shadow: 0 1px 0 rgba(var(--ink-rgb), 0.04); }
.nav a:hover { color: var(--text); border-bottom-color: var(--text); }
.nav a:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.nav a[aria-current="page"] { color: var(--accent); border-bottom-color: var(--accent); }
```

### Links
```css
a { color: var(--accent); text-underline-offset: 0.18em; text-decoration-thickness: 1px;
  transition: color 0.2s ease, text-decoration-color 0.2s ease; }
a:hover { color: var(--accent-hover); }
a:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; border-radius: 2px; }
```

### Tags / Badges (kicker labels, map info type)
```css
.kicker { font-size: 0.75rem; letter-spacing: 0.14em; text-transform: uppercase; color: var(--accent); }
```

### Wall label (language visual, museum label)
```css
.label-card { background: var(--surface); border: 1px solid var(--border); padding: 1.5rem 1.75rem; }
```

## 5. Layout Principles

**Container:** max width 72rem (1296px), padding 1.5rem; text column 40rem.

**Spacing Scale:** 0.25 / 0.5 / 1 / 1.5 / 2 / 3 / 4 / 6 rem.
- Section padding: 4–6rem vertical on the landing page, 3rem in gallery pages.
- Component gap: 1.5–2rem.
- Card internal padding: 1.4rem.

**Grid (landing gallery bento, uneven on purpose):**
```css
.bento { display: grid; grid-template-columns: repeat(6, 1fr); grid-auto-rows: 200px; gap: 1rem; }
.bento .t1 { grid-column: span 4; grid-row: span 2; }
.bento .t2 { grid-column: span 2; grid-row: span 2; }
.bento .t3, .bento .t4, .bento .t5 { grid-column: span 2; }
.bento .t6 { grid-column: span 6; }
```

## 6. Depth & Elevation

| Level | Treatment | Use |
|-------|-----------|-----|
| Flat | none, hairline border | default for everything |
| Subtle | `0 1px 0 rgba(var(--ink-rgb), 0.06)` | scrolled nav, museum label |
| Lifted | `translateY(-3px)` + dark border | hovered gallery tile |
| Overlay | `linear-gradient(rgba(var(--ink-rgb), .2), rgba(var(--ink-rgb), .7))` | text on the hero photo |

No drop shadows larger than 8px blur anywhere.

## 7. Animation & Interaction

**Motion Philosophy**: slow and soft, like ink spreading on paper. Only opacity and transform move.
**Tier**: L2 (with an L1 switch)

### Dependencies
None beyond the browser. Leaflet is only for the map.

### Base Setup
```js
const MOTION_TIER = "L2"; // change to "L1" to turn off every L2-only effect
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
```

### Entrance Animation (L1 and L2)
```css
.reveal { opacity: 0; transform: translateY(24px);
  transition: opacity .8s cubic-bezier(.16,1,.3,1), transform .8s cubic-bezier(.16,1,.3,1); }
.reveal.in-view { opacity: 1; transform: none; }
```

### Scroll Behavior (L2)
- Paragraphs and figures fade up as they enter (IntersectionObserver, threshold 0.15, unobserve once shown).
- Nav: transparent over the landing hero, paper with a 10px blur after 60px of scroll.
- Landing hero photo: parallax at 0.25 speed (rAF throttled, passive listener).
- Gallery pages: 2px vermilion reading-progress bar under the nav.

### Signature motion (L2 requires all six classes; picks follow motion-library "Chinese Elegant")
| Class | Where | Effect |
|---|---|---|
| Hero H1 text | landing title | words rise in one after another (SplitText-style, no blur) |
| Section H2 text | every H2 | words float up when the heading scrolls into view (ScrollFloat-style) |
| Body / label text | paragraphs, kickers | line-level fade-up (ScrollReveal, paragraph granularity) |
| Element | "Enter the exhibit" button | gentle magnet pull, max 6px, hover devices only |
| Component | landing gallery bento | uneven tiles with image zoom on hover |
| Background | landing hero | slow drifting ink threads on a canvas, low contrast, paused off-screen |

Landing-page highlights (skill rule: 3 strong moments + 1 small surprise):
1. Hero: full-height Wudang photo, staggered title, ink threads.
2. First scroll: a slow marquee band of Taoist words (道 The Way · 無為 · 氣 · 陰陽 · 德).
3. Gallery list: bento tiles instead of a plain list.
4. Small surprise: at the very bottom, a line from the *Daodejing*, chapter 64: "A journey of a thousand miles begins beneath one's feet."

### Hover & Focus States
Every link, button, tile, nav item, map control, and pager link has a hover style and a `:focus-visible` outline in `--accent`.

### Reduced Motion
```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important;
    transition-duration: .01ms !important; scroll-behavior: auto !important; }
  .reveal, .split-word { opacity: 1 !important; transform: none !important; }
}
```
JS also skips parallax, magnet, threads, and the marquee when reduced motion is on or `MOTION_TIER` is "L1".

## 8. Do's and Don'ts

### Do
- Keep one large Chinese character per page as the gallery's "wall painting."
- Credit every image directly under it.
- Use real photos, the curator's drawings, or the student's own photos. No empty color boxes.
- Keep captions analytical: what the image shows and why it matters geographically.
- Let motion finish fast enough (under 1s) that reading is never blocked.
- Keep the map readable without animation.

### Don't
- ❌ No gradient text, glowing text, or neon.
- ❌ No emoji or icon fonts.
- ❌ No `filter: blur()` on moving elements; backdrop blur only on the nav, max 10px.
- ❌ No scroll-jacking, pinned sections, or custom cursors.
- ❌ No hard-coded hex colors outside `:root`.
- ❌ No rounded "SaaS cards" with big shadows; corners stay at 3–4px.
- ❌ No more than one dark band per page.
- ❌ No animation that loops forever except the marquee and the hero threads, and both stop off-screen and under reduced motion.
- ❌ No costumes, caricatures, or playful treatment of sacred images.

## 9. Responsive Behavior

| Name | Width | Key Changes |
|------|-------|-------------|
| Desktop | > 1240px | full horizontal nav, bento 6 columns, map with side legend |
| Tablet | 800–1240px | nav collapses to "Sections" menu, bento 4 columns |
| Mobile | < 800px | single column, bento stacks, glyph turns horizontal, map 440px tall |
| Small phone | < 560px | brand name truncates, hero title 3.75rem |

**Touch Targets:** minimum 44×44px (nav items, buttons, pager, map controls).
**Collapsing Strategy:** nav becomes a "Sections" toggle; side-by-side layouts stack; parallax and magnet turn off on touch devices.

```css
@media (max-width: 800px) {
  .bento { grid-template-columns: 1fr; grid-auto-rows: 180px; }
  .bento > * { grid-column: auto !important; grid-row: auto !important; }
}
```
