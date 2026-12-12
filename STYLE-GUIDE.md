# SUP VISUAL STYLE GUIDE

**Flat technical diagram illustration + semantic color on a dark canvas**

| | |
|---|---|
| Status | Active standard |
| Applies to | All SYSTEM UNDER PRESSURE HyperFrames compositions |
| Canvas | 1080 x 1920 vertical, 60 fps, headless MP4 |
| Derived from | Shipped code: `sup-hyperframes/sesi-28-en/compositions/` (8 beats) |
| External basis | IBM Design Language — Flat style, Technical diagrams |

---

## 1. NAME

The style is **flat technical diagram illustration**. In motion it is a **motion schematic**.

It is **object-based**, not character-based. Scale, pressure and failure are expressed through
object count, spacing and rate of change — never through human figures.

Brief it to a designer as: *flat vector technical diagram, dark canvas, semantic accent color,
animated as a schematic.*

Do **not** call it Corporate Memphis or Alegria. Those are character-based systems
(Facebook/Meta, Slack) built on human figures with exaggerated proportions and saturated
pastels. SUP shares the flatness, nothing else.

---

## 2. WHAT IT IS / IS NOT

**Is:**
- Built from geometric primitives: `rect`, `path`, `circle`, `line`
- Zero gradients, zero drop shadows, zero textures, zero 3D, zero isometric projection
- Dark canvas; accent color used sparingly and always for meaning
- One idea per beat, one dominant element per frame

**Is not:**
- Corporate Memphis / Alegria — no human figures, no stretched limbs, no flat faces
- 3D render or isometric — no perspective, no vanishing point
- Gradient mesh or glow-heavy "sci-fi HUD" territory
- Icon-set illustration — icons are labels, not scenes
- Grunge, noise, paper texture, halftone

---

## 3. CANVAS & GRID

| Layer | Size | Grid |
|---|---|---|
| Root frame | 1080 x 1920 | 80 px |
| Scene band (inside beat) | 1080 x 1660 | 40 px |

- Root grid renders as two crossed `linear-gradient` lines at `80px 80px`, slate at 3.5% opacity.
- Scene grid renders as `rect` tiles at 40 px pitch, 39 px wide — the 1 px gap *is* the line.
- All grids are multiples of 8. Do not introduce a 6 px, 10 px or 12 px grid; it breaks the family.

**Safe area:** 64 px left/right inside a beat, 26 px top for the plate, 60 px bottom for the dot rail.

---

## 4. COLOR TOKENS

Verified against every composition. Contrast ratios computed against `#090D12` (canvas) and
`#0F1720` (panel).

| Token | Role | vs canvas | vs panel |
|---|---|---|---|
| `#090D12` | Canvas / void | — | — |
| `#0F1720` | Panel, door fill, shield rim interior | 1.08 | 1.00 |
| `#101821` | Recess (door slot, inset area) | 1.09 | 1.01 |
| `#0D141C` | Grid tile | 1.05 | 1.03 |
| `#1C2936` | Border, progress track, queue box | 1.32 | 1.22 |
| `#233240` | Border strong (door stroke), rule | 1.49 | 1.38 |
| `#2C3D4E` | Dim label ("BEAT 1 / 7") | 1.75 | 1.62 |
| `#6C7F92` | Dim body text | 4.72 | 4.37 |
| `#7993A8` | **Slate** — neutral flow, idle arrows | 6.08 | 5.63 |
| `#6EB8A6` | **Mint** — positive, protected, resolved | 8.41 | 7.79 |
| `#D4B78A` | **Amber** — headline ink, load, tension | 10.15 | 9.40 |
| `#C97373` | **Rose** — failure, collapse, reject | 5.74 | 5.31 |
| `#E8E8E8` | Text primary | 15.90 | 14.73 |

**Contrast rule.** Anything carrying words must clear 4.5:1 against its own background.
That means: `#E8E8E8`, `#D4B78A`, `#6EB8A6`, `#7993A8`, `#C97373`, `#6C7F92` are all legal for text.
`#2C3D4E` and below are **structure only** — borders, rules, tracks, grid. Never type a sentence in them.

---

## 5. SEMANTIC COLOR — THE RULE THAT MAKES THIS SUP

In IBM's flat style, color is a choice. In SUP, color **carries information**. This is stricter and
it is the rule most likely to be broken by accident.

| Color | Means | Never means |
|---|---|---|
| Slate `#7993A8` | Neutral traffic, a request in flight, an untouched default | Success, danger, emphasis |
| Amber `#D4B78A` | Load, tension, the headline claim, a measurement | Failure, resolution |
| Rose `#C97373` | Overload, collapse, rejection, a broken invariant | Brand accent, decoration |
| Mint `#6EB8A6` | Protection active, capacity preserved, resolved state | Generic highlight |
| White `#E8E8E8` | Statement of fact, neutral emphasis | Alarm |

**Corollary:** a single object may change color as its meaning changes, and that transition is the
story. In the b0 hook, one set of 34 arrows runs slate → rose → slate → dimmed. Nothing was added
or removed. The color did the narration.

**Forbidden:** gradient between two semantic colors (reads as "two meanings at once"), and using
rose for anything that is not a real failure.

---

## 6. STROKE & SHAPE

| Element | Stroke | Notes |
|---|---|---|
| Grid line | 1 px | Tile gap, not a drawn line |
| Recess / divider | 2 px | `gapstroke`, progress track edge |
| Object outline | 3 px | Door, shield core |
| Primary mass | 5 px | Arrow shaft, shield rim |

- **Corner radius:** `0` on all chrome (plates, labels, bars). `6–8 px` only on mass objects
  (door `rx=6`, queue box `rx=8`). Never fully round a rectangle except a dot.
- Shape minimum: IBM's flat style needs shapes at 8 px or larger or they read as strokes and the
  character changes. Hold that line — a 4 px block is a line, not a shape.
- Anchor everything to the 40/80 grid. Off-grid shapes are only for arrowheads (±13 px) and
  shield curve control points.

---

## 7. TYPOGRAPHY

One family: **JetBrains Mono**, weights `400`, `700`, `800`. No second font. No italic.

| Slot | Size | Weight | Tracking | Color |
|---|---|---|---|---|
| Eyebrow | 19 px | 700 | 7 px | `#6C7F92` |
| Giant headline | 131 px | 800 | −6 px | `#D4B78A` |
| Fact line | 44 px | 800 | −1 px | `#E8E8E8` |
| Fact sub-unit | 20 px | 700 | 4 px | `#6C7F92` |
| Floor label | 25–28 px | 700 | 3 px | amber / white / mint |
| Beat marker | 18 px | 700 | 3 px | `#2C3D4E` |
| Root header | 24 px | 700 | 0.05 em | `#1E2D3D` / amber |

Rules:
- Giant headline is `white-space: nowrap` and one word. If it wraps, it is the wrong word.
- Every size is set on the timeline with `tl.set(sel,{fontSize:...})` — the CSS value is a
  placeholder. This keeps size changes animatable and reversible.
- All text is uppercase for eyebrow, giant, and labels; sentence case only for body facts.
- Visual text is **English only**. No local-language names, cities or currency in the frame.

---

## 8. MOTION

**Ease vocabulary — five curves, no more:**

| Ease | Used for |
|---|---|
| `power2.out` | Timeline default; entrances |
| `power3.out` | Objects settling into place (door arrival, text lift) |
| `power3.inOut` | Rules scaling, bar fills |
| `power1.in` | Something accelerating toward impact (arrow flood) |
| `back.out(1.8)` | An object arriving with authority (shield) |
| `sine.inOut` | Continuous shake / oscillation |

**Durations:** entrance `0.5 s`, emphasis `0.6–0.8 s`, color shift `0.4–0.5 s`, shake `0.05–0.08 s`
per cycle. Nothing shorter than 0.05 s, nothing longer than 1.2 s except a rule draw.

**Shake discipline:** shake is two-stage. First the *object* shakes (`#door`, 8 cycles, 12 px) while
the pressure is local. Then the *world* shakes (`#world`, 12 cycles, 6 px) when the failure is total.
Never shake both at once, never exceed 12 px, and always return to `x:0`.

**Element state, not element creation.** Prefer animating one object through color, scale and
opacity over spawning new objects. A new object is a new fact; a changed object is a developing one.

---

## 9. TIMING — THE ONE RULE THAT ORDERS EVERYTHING

> **Generate and measure the voiceover BEFORE building graphics. Beat windows are derived from
> measured VO duration; they are never guessed, and the VO is never stretched to fit a window.**

Anchors for b0, taken from measured word timestamps and used verbatim in the code:

| Time | Beat |
|---|---|
| 0.20–0.35 s | Eyebrow + giant headline + fact line enter |
| 0.30 s | Door arrives (`x:36 → 0`) |
| 0.70 s | Rule draws `scaleX 0 → 1` |
| 2.04 s | Flood begins; queue fades in |
| 2.60 s | Progress bar fills to 0.72 |
| 3.40 s | Door shake (local pressure) |
| 6.94 s | Collapse: arrows + door stroke → rose |
| 7.00 s | World shake (total failure) |
| 7.34 s | Headline + fact → rose |
| 8.90 s | World returns to `x:0` |
| 8.98 s | Arrows + door reset to slate |
| 9.28 s | Headline returns to amber |
| 9.94 s | Shield arrives (`back.out`) |
| 11.90 s | Shield rim resolves to mint |
| 13.40 s | Arrows dim to 0.25; headline → mint |
| 13.48 s | Label: "KEEP THE MANY ALIVE" |

Trust phrase starts the color story; resolve phrase closes it. Those two anchors are immovable.

---

## 10. ENGINEERING RULES (non-negotiable)

These four bugs will silently produce a dead or wrong render. All four have already happened once.

1. **Register the timeline.** HyperFrames seeks by composition id. Without this line the renderer
   only ever sees frame zero and every frame after 3 s is identical:
   ```js
   window.__timelines = window.__timelines || {};
   window.__timelines['sup-b28-b0'] = tl;   // must equal the template's data-composition-id
   ```
   Do **not** call `tl.play()`. The renderer owns the playhead.

2. **Never put `transform="translate(x y)"` on an SVG group you animate with GSAP `x`/`y`.**
   GSAP writes its own `transform` attribute and clobbers the original. Draw every element at its
   absolute coordinates and let GSAP move it from `x:0`.

3. **Escape arrow entities in HTML.** Write `\u2192` in JS strings, `&rarr;` in markup. A raw `→`
   inside an HTML attribute can render as an entity and break the string.

4. **Layout without flexbox inside the animated world.** Absolute positioning only. A flex parent
   that reflows mid-timeline produces a layout jump the renderer cannot seek through.

**Verification loop:** snapshot at the anchor times, then diff pixel histograms per palette token.
A frozen timeline shows as identical percentages across frames — that is the fingerprint.

---

## 11. CHECKLIST BEFORE RENDER

- [ ] VO generated and measured first; anchors derived from word timestamps
- [ ] `window.__timelines[data-composition-id]` registered, no `tl.play()`
- [ ] No `transform` attribute on GSAP-animated SVG groups
- [ ] Every color used is one of the 13 tokens; no ad-hoc hex
- [ ] Rose appears only at a real failure; mint only at a real resolution
- [ ] All shapes on the 8 px multiple grid
- [ ] All text ≥ 4.5:1 against its own background
- [ ] One dominant element per frame; giant headline never wraps
- [ ] Snapshot diff proves the timeline is live at 1 s / 5 s / 7 s / 14 s
- [ ] No API keys, tokens or credentials anywhere in the composition source

---

## 12. RELATIONSHIP TO EXTERNAL GUIDELINES

| Source | What SUP takes | What SUP rejects |
|---|---|---|
| IBM Flat style | Primitive-only construction, 8 px shape floor, grid snapping, layering safe area | Light canvas, color as decoration |
| IBM Technical diagrams | Node/connector separation, size tiers, connector rules independent of node rules | Their typography and neutral palette |
| Material 3 Illustration | Object metaphor over figurative scene | Rounded-everything, tonal surfaces |
| Shopify Polaris | Move away from character illustration toward objects | Product-specific brand palette |
| Drawlib style guide | Stroke/fill/arrowhead primitives for technical diagrams | Print-first assumptions |

**What has no external precedent** — and should be defended as SUP's own: the obsidian canvas, and
color as carried meaning rather than palette preference. Neither appears in IBM, Material, Polaris
or Atlassian guidance, because those systems illustrate *products*; SUP illustrates *pressure*.

---

*Baseline established 2026-12-12 from Sesi 28 EN build. Supersedes ad-hoc decisions in Sesi 01–27.*
