---
name: excalidraw-diagram
description: Choose, create, or extend editable Excalidraw diagrams as .excalidraw or Obsidian-native .excalidraw.md. Use for focused flows, interactions, architecture, wireframes, and multi-frame knowledge maps that preserve source detail.
---

# Excalidraw Diagram Creator

Generate `.excalidraw` JSON files that **argue visually**, not just display information.

## Choose the diagram from the user's intent

Before layout, identify the question the drawing must answer. When the type is unspecified, several views are plausible, or a requested layout conflicts with the teaching rules below, read `references/diagram-choice.md` and choose the smallest useful diagram. Respect an explicit requested type, example, and current canvas style.

Use sequence diagrams for interaction order, data-flow diagrams for data movement, architecture for structure/boundaries, flowcharts or swimlanes for procedures, wireframes for interfaces, and the appropriate map/matrix/timeline for other goals. Briefly explain the choice, then draw; do not stop at text when a drawing was requested.

The selected diagram's notation takes precedence over generic visual-variety and knowledge-graph rules below. Uniform grids, repeated controls, lifelines, and spatial layout are valid when the chosen diagram needs them. Do not force every drawing into a teaching graph or introduce a new visual style unless the task calls for it.

## Detailed maps and extensions to existing drawings

When the user requests a broad knowledge map, several linked diagram types, a clear reading route with expandable Frames, or preservation of an existing diagram's details, read `references/multi-frame-maps.md`. Use an overview → domain index → detail/case hierarchy when needed. Preserve source knowledge, metric definitions, slices, and caveats; move detail into linked Frames instead of deleting it to meet a text budget. Simple diagrams still use their own notation.

## Teaching mode: Build a Teachable Knowledge Graph

Use this section when the goal is teaching, explaining a mechanism, or building a concept/knowledge map. For other diagram types, keep their own grammar and skip teaching-only checks. In teaching mode, build a **spatial knowledge graph**: concepts are nodes, meaningful relations are edges, evidence anchors claims, and the learner can reconstruct the subject by traversing the graph.

A successful diagram answers four questions without requiring the companion note:

1. **What is the central invariant?** — the one mechanism or claim everything else explains.
2. **How are the concepts related?** — edges must carry semantics such as `causes`, `requires`,
   `fails as`, `mitigated by`, `historical under`, or `choose when`; proximity alone is not a relation.
3. **What evidence makes each claim trustworthy?** — specifications, measured numbers, real
   payloads, version/time labels, and explicit assumptions attach to the claim they support.
4. **What should the learner be able to decide or predict afterward?** — every graph ends in a
   transfer task: a choice rule, failure prediction, comparison, or design consequence.

### Knowledge-Graph Construction Rules

- Begin with a **concept inventory**, then classify each item as `mechanism`, `state`, `constraint`,
  `failure`, `mitigation`, `evidence`, `historical context`, or `decision`.
- Draw the **central invariant first**. Everything else must connect to it through a named relation;
  isolated facts and decorative examples are removed or moved to the companion note.
- Use **typed edges**. An unlabeled arrow merely says “look next”; it does not teach a relation.
- Separate **timeless mechanism**, **historical constraint**, and **current practice** visually.
  A dated source never silently becomes a timeless fact. Label the applicable protocol version,
  era, implementation, and assumptions directly on the node.
- Do not draw a single “technology maturity” axis unless every item is comparable on that one
  dimension. Prefer a decision graph or independent axes when technologies differ by layer,
  directionality, reliability, or use case.
- Every number has a **scope box**: assumptions + unit + source. If the assumptions do not fit,
  move the number to the note or make it qualitative.
- Every example must teach a reusable concept. Product-name lists are not knowledge graphs.
- The companion note stores citations and nuance; the graph stores the **retrieval structure**.
  The note and graph must use the same concept names so Obsidian search and future wikilinks remain
  stable.

### Teaching Checks

- **Traversal Test**: Can a learner start at the central node and explain every branch by reading
  node → edge label → node?
- **Prediction Test**: After reading, can the learner predict a failure mode from a changed
  assumption (for example HTTP/1.1 → HTTP/2, normal timeout → proxy timeout)?
- **Contrast Test**: Are historical claims and current claims impossible to confuse visually?
- **Retrieval Test**: Could the learner redraw the core graph from memory using 5–9 named concepts?

**Setup:** If the user asks you to set up this skill (renderer, dependencies, etc.), see `README.md` for instructions.

## Customization

**All colors and brand-specific styles live in one file:** `references/color-palette.md`. Read it before generating any diagram and use it as the single source of truth for all color choices — shape fills, strokes, text colors, evidence artifact backgrounds, everything.

To make this skill produce diagrams in your own brand style, edit `color-palette.md`. Everything else in this file is universal design methodology and Excalidraw best practices.

---

## Output Target (Decide This First)

Two targets, two sets of constraints. Getting this wrong is the one mistake that produces a
file that opens but renders as garbage — so decide before drawing.

| Target | Deliverable | Hard constraints |
|---|---|---|
| **Plain `.excalidraw`** (default) | A JSON file the user drags into excalidraw.com / the desktop app | None beyond the design rules here |
| **Obsidian vault** (`.excalidraw.md`) | `<Name>.excalidraw.md` (+ optional note that embeds it) | **Every element id must be 8-char alphanumeric**; the `## Text Elements` section must match the drawing; ids inside the compressed block must be remapped too |

Use the Obsidian target when the user gives you a vault path, mentions Obsidian / a vault /
`.excalidraw.md`, or the task is "put this diagram in my notes". Then:

1. Read `references/obsidian-delivery.md` before you start — the format has a trap that renders
   as *the diagram covered in giant overlapping text*, with no error message anywhere.
2. Design a plain `.excalidraw` as usual (descriptive ids are fine while designing).
3. Deliver with `references/to_obsidian.py` — it remaps ids, builds the Text Elements section,
   and round-trip-verifies the compression. Never hand-write the `.excalidraw.md`.
4. Verify by having the plugin read your file back (see `obsidian-delivery.md`) — the app is the
   only ground truth for what renders.

---

## Text Metrics (Do the Math, Don't Eyeball)

Every layout decision needs a text width. Measured inside the app (`fontFamily: 3`):

| Class | Examples | em |
|---|---|---|
| ASCII + arrows/dashes/mid-dots/stars | `A 9 { } / = → — · … ★` | **0.586** |
| CJK ideographs + CJK punctuation | `长轮询服务端 「」，。：；、？！` | **1.02** |
| Circled numbers | `① ② ③` | **1.00** |

`width = widest line × the above`; `height = 1.25 × fontSize × lines`. Validated against the app
on 83 text elements: median width error 0.0 %, max 2.9 %, height exact. Full table, formula and
sizing rules in `references/text-metrics.md` — read it before laying out anything dense.

**Never take text measurements from a headless render.** Without Excalidraw's own bundled fonts,
Chromium falls back to a proportional font and under-reports ASCII width by ~25 % (0.46em instead
of 0.586em). A diagram can pass a render-based "looks fine" check and still arrive 30 % too wide.
Measure with the plugin (`ea.measureText`) or with the formula above.

---

## Core Philosophy

**Diagrams should ARGUE, not DISPLAY.**

A diagram isn't formatted text. It's a visual argument that shows relationships, causality, and flow that words alone can't express. The shape should BE the meaning.

**The Isomorphism Test**: If you removed all text, would the structure alone communicate the concept? If not, redesign.

**For teaching mode — The Education Test**: Could someone learn something concrete from this diagram, or does it just label boxes? A good diagram teaches—it shows actual formats, real event names, concrete examples.

**For teaching mode — The Knowledge-Graph Test**: Can every important fact be read as a typed triple —
`concept ──relation──▶ concept/evidence` — and can the learner traverse those triples to explain,
compare, and make a decision? If not, the page is still an infographic, not a teaching graph.

---

## Text Budget (Words Are the Failure Mode)

For a focused diagram or overview, **~2,000 characters and rarely more than 3,000** is a useful readability guide. It is not a canvas-wide limit for a detailed reference map. When completeness is requested, preserve required content across separately zoomable Frames; do not shorten away definitions, formulas, slices, examples, or caveats.

**What earns its place** (Education Test): numbers, real endpoints, header names, config values,
field names, error codes, citations, and the names of things. **What does not**: explanations,
adjectives, background, "why it matters", and any line that restates the label next to it.

- Keep overview nodes short. Detail Frames may use multiline definitions, formulas, slices, examples, and evidence when these are required.
- Prefer the citation form `（§5.5）` over the sentence explaining the rule.
- Section titles state the **claim** ("④ 为什么它注定是过渡方案"), not the topic ("④ 缺陷").
- Use detail Frames for requested on-canvas content. Create a companion note only when requested or useful within the agreed deliverable; do not silently move required details out of the drawing.
- Whitespace carries the emphasis you were about to spend words on (see Whitespace = Importance).

**Self-check, before rendering**: dump the text elements in y-order and read them as a list.
If an overview reads like an essay, split it into linked detail Frames while retaining required content. For example, a focused five-section diagram might use **60–70 text elements averaging ~25 characters**. Count text to assess density, not to decide which required facts to remove.

Evidence that this is cheap to fix and worth it: one real page went from 135 elements / ~4,600
characters to 109 elements / ~1,980 characters by cutting explanations alone — every number,
code line and citation survived, and the argument got clearer.

---

## Depth Assessment (Do This First)

Before designing, determine what level of detail this diagram needs:

### Simple/Conceptual Diagrams
Use abstract shapes when:
- Explaining a mental model or philosophy
- The audience doesn't need technical specifics
- The concept IS the abstraction (e.g., "separation of concerns")

### Comprehensive/Technical Diagrams
Use concrete examples when:
- Diagramming a real system, protocol, or architecture
- The diagram will be used to teach or explain (e.g., YouTube video)
- The audience needs to understand what things actually look like
- You're showing how multiple technologies integrate

For comprehensive technical teaching diagrams, include evidence artifacts (see below). For a focused sequence, architecture, state, or other view, verify the underlying facts without forcing code samples or unrelated evidence panels into the drawing.

---

## Research Mandate (For Technical Diagrams)

**Before drawing anything technical, research the actual specifications.**

If you're diagramming a protocol, API, or framework:
1. Look up the actual JSON/data formats
2. Find the real event names, method names, or API endpoints
3. Understand how the pieces actually connect
4. Use real terminology, not generic placeholders

Bad: "Protocol" → "Frontend"
Good: "AG-UI streams events (RUN_STARTED, STATE_DELTA, A2UI_UPDATE)" → "CopilotKit renders via createA2UIMessageRenderer()"

**Research makes diagrams accurate AND educational.**

---

## Evidence Artifacts

Evidence artifacts are concrete examples that prove your diagram is accurate and help viewers learn. Include them in technical diagrams.

**Types of evidence artifacts** (choose what's relevant to your diagram):

| Artifact Type | When to Use | How to Render |
|---------------|-------------|---------------|
| **Code snippets** | APIs, integrations, implementation details | Dark rectangle + syntax-colored text (see color palette for evidence artifact colors) |
| **Data/JSON examples** | Data formats, schemas, payloads | Dark rectangle + colored text (see color palette) |
| **Event/step sequences** | Protocols, workflows, lifecycles | Timeline pattern (line + dots + labels) |
| **UI mockups** | Showing actual output/results | Nested rectangles mimicking real UI |
| **Real input content** | Showing what goes IN to a system | Rectangle with sample content visible |
| **API/method names** | Real function calls, endpoints | Use actual names from docs, not placeholders |

**Example**: For a diagram about a streaming protocol, you might show:
- The actual event names from the spec (not just "Event 1", "Event 2")
- A code snippet showing how to connect
- What the streamed data actually looks like

**Example**: For a diagram about a data transformation pipeline:
- Show sample input data (actual format, not "Input")
- Show sample output data (actual format, not "Output")
- Show intermediate states if relevant

The key principle: **show what things actually look like**, not just what they're called.

---

## Multi-Zoom Architecture

Comprehensive diagrams operate at multiple zoom levels simultaneously. Think of it like a map that shows both the country borders AND the street names.

### Level 1: Summary Flow
A simplified overview showing the full pipeline or process at a glance. Often placed at the top or bottom of the diagram.

*Example*: `Input → Processing → Output` or `Client → Server → Database`

### Level 2: Section Boundaries
Labeled regions that group related components. These create visual "rooms" that help viewers understand what belongs together.

*Example*: Grouping by responsibility (Backend / Frontend), by phase (Setup / Execution / Cleanup), or by team (User / System / External)

### Level 3: Detail Inside Sections
Evidence artifacts, code snippets, and concrete examples within each section. This is where the educational value lives.

*Example*: Inside a "Backend" section, you might show the actual API response format, not just a box labeled "API Response"

**For comprehensive diagrams, aim to include all three levels.** The summary gives context, the sections organize, and the details teach.

### Bad vs Good

| Bad (Displaying) | Good (Arguing) |
|------------------|----------------|
| 5 equal boxes with labels | Each concept has a shape that mirrors its behavior |
| Card grid layout | Visual structure matches conceptual structure |
| Icons decorating text | Shapes that ARE the meaning |
| Same container for everything | Distinct visual vocabulary per concept |
| Everything in a box | Free-floating text with selective containers |

### Simple vs Comprehensive (Know Which You Need)

| Simple Diagram | Comprehensive Diagram |
|----------------|----------------------|
| Generic labels: "Input" → "Process" → "Output" | Specific: shows what the input/output actually looks like |
| Named boxes: "API", "Database", "Client" | Named boxes + examples of actual requests/responses |
| "Events" or "Messages" label | Timeline with real event/message names from the spec |
| "UI" or "Dashboard" rectangle | Mockup showing actual UI elements and content |
| ~30 seconds to explain | ~2-3 minutes of teaching content |
| Viewer learns the structure | Viewer learns the structure AND the details |

**Simple diagrams** are fine for abstract concepts, quick overviews, or when the audience already knows the details. **Comprehensive diagrams** are needed for technical architectures, tutorials, educational content, or when you want the diagram itself to teach.

---

## Container vs. Free-Floating Text

**Not every piece of text needs a shape around it.** Default to free-floating text. Add containers only when they serve a purpose.

| Use a Container When... | Use Free-Floating Text When... |
|------------------------|-------------------------------|
| It's the focal point of a section | It's a label or description |
| It needs visual grouping with other elements | It's supporting detail or metadata |
| Arrows need to connect to it | It describes something nearby |
| The shape itself carries meaning (decision diamond, etc.) | Typography alone creates sufficient hierarchy |
| It represents a distinct "thing" in the system | It's a section title, subtitle, or annotation |

**Typography as hierarchy**: Use font size, weight, and color to create visual hierarchy without boxes. A 28px title doesn't need a rectangle around it.

**The container test**: For each boxed element, ask "Would this work as free-floating text?" If yes, remove the container.

---

## Design Process (Do This BEFORE Generating JSON)

### Step 0: Choose the diagram and assess depth
Choose the diagram using the intent rules above first. Then determine if this needs to be:
- **Simple/Conceptual**: Abstract shapes, labels, relationships (mental models, philosophies)
- **Comprehensive/Technical**: Concrete examples, code snippets, real data (systems, architectures, tutorials)

**If comprehensive**: Do research first. Look up actual specs, formats, event names, APIs.

### Step 1: Understand Deeply
Read the content and identify the entities, actors, states, tasks, or regions required by the selected diagram. In teaching mode, classify concepts as mechanism, state, constraint, failure, mitigation, evidence, historical context, or decision, identify the central invariant, and write typed triples. For each concept, ask:
- What does this concept **DO**? (not what IS it)
- What relationships exist between concepts?
- What's the core transformation or flow?
- **What would someone need to SEE to understand this?** (not just read about)

### Step 2: Map Concepts to Patterns
For each concept, find the visual pattern that mirrors its behavior:

| If the concept... | Use this pattern |
|-------------------|------------------|
| Spawns multiple outputs | **Fan-out** (radial arrows from center) |
| Combines inputs into one | **Convergence** (funnel, arrows merging) |
| Has hierarchy/nesting | **Tree** (lines + free-floating text) |
| Is a sequence of steps | **Timeline** (line + dots + free-floating labels) |
| Loops or improves continuously | **Spiral/Cycle** (arrow returning to start) |
| Is an abstract state or context | **Cloud** (overlapping ellipses) |
| Transforms input to output | **Assembly line** (before → process → after) |
| Compares two things | **Side-by-side** (parallel with contrast) |
| Separates into phases | **Gap/Break** (visual separation between sections) |

### Step 3: Ensure Variety
Use variety when it clarifies the meaning. Keep repeated symbols, lanes, cards, or grids consistent when required by the selected diagram type; do not vary them decoratively.

### Step 4: Sketch the Flow
Before JSON, mentally trace how the eye moves through the diagram. There should be a clear visual story.
In teaching mode, also trace the graph semantically: central node → named edge → child node. Elsewhere, validate the selected diagram's own grammar: time order, states/transitions, data flows, spatial structure, or shared comparison criteria.

### Step 5: Generate JSON
Only now create the Excalidraw elements. **See below for how to handle large diagrams.**

### Step 6: Render & Validate (MANDATORY)
After generating the JSON, you MUST run the render-view-fix loop until the diagram looks right. This is not optional — see the **Render & Validate** section below for the full process.

---

## Large / Comprehensive Diagram Strategy

Build comprehensive diagrams section by section, auditing each room before assembling the whole. Keep source content and layout data separate enough to check preservation and change coordinates without rewriting knowledge.

### The Section-by-Section Workflow

**Phase 1: Build each section**

1. **Create the base file** with the JSON wrapper (`type`, `version`, `appState`, `files`) and the first section of elements.
2. **Add one section per edit.** Each section gets its own dedicated pass — take your time with it. Think carefully about the layout, spacing, and how this section connects to what's already there.
3. **Use descriptive string IDs** (e.g., `"trigger_rect"`, `"arrow_fan_left"`) so cross-section references are readable. (Obsidian delivery remaps these to 8-char alphanumeric ids at the end — see **Output Target**.)
4. **Namespace seeds by section** (e.g., section 1 uses 100xxx, section 2 uses 200xxx) to avoid collisions.
5. **Update cross-section bindings** as you go. When a new section's element needs to bind to an element from a previous section (e.g., an arrow connecting sections), edit the earlier element's `boundElements` array at the same time.

**Phase 2: Review the whole**

After all sections are in place, read through the complete JSON and check:
- Are cross-section arrows bound correctly on both ends?
- Is the overall spacing balanced, or are some sections cramped while others have too much whitespace?
- Do IDs and bindings all reference elements that actually exist?

Fix any alignment or binding issues before rendering.

**Phase 3: Render & validate**

Now run the render-view-fix loop from the Render & Validate section. This is where you'll catch visual issues that aren't obvious from JSON — overlaps, clipping, imbalanced composition.

### Section Boundaries

Plan your sections around natural visual groupings from the diagram plan. A typical large diagram might split into:

- **Section 1**: Entry point / trigger
- **Section 2**: First decision or routing
- **Section 3**: Main content (hero section — may be the largest single section)
- **Section 4-N**: Remaining phases, outputs, etc.

Each section should be independently understandable: its elements, internal arrows, and any cross-references to adjacent sections.

### What NOT to Do

- **Don't generate the entire diagram in one response.** You will hit the output token limit and produce truncated, broken JSON. Even if the diagram is small enough to fit, splitting into sections produces better results.
- **Don't use a coding agent** to generate the JSON. The agent won't have sufficient context about the skill's rules, and the coordination overhead negates any benefit.
- For large scenes, a small local generator or JSON transformation is appropriate when it preserves source IDs/text, measures labels, and checks references. Inspect the resulting scene and rendered Frames; a generator is not a substitute for visual review.

---

## Visual Pattern Library

### Fan-Out (One-to-Many)
Central element with arrows radiating to multiple targets. Use for: sources, PRDs, root causes, central hubs.
```
        ○
       ↗
  □ → ○
       ↘
        ○
```

### Convergence (Many-to-One)
Multiple inputs merging through arrows to single output. Use for: aggregation, funnels, synthesis.
```
  ○ ↘
  ○ → □
  ○ ↗
```

### Tree (Hierarchy)
Parent-child branching with connecting lines and free-floating text (no boxes needed). Use for: file systems, org charts, taxonomies.
```
  label
  ├── label
  │   ├── label
  │   └── label
  └── label
```
Use `line` elements for the trunk and branches, free-floating text for labels.

### Spiral/Cycle (Continuous Loop)
Elements in sequence with arrow returning to start. Use for: feedback loops, iterative processes, evolution.
```
  □ → □
  ↑     ↓
  □ ← □
```

### Cloud (Abstract State)
Overlapping ellipses with varied sizes. Use for: context, memory, conversations, mental states.

### Assembly Line (Transformation)
Input → Process Box → Output with clear before/after. Use for: transformations, processing, conversion.
```
  ○○○ → [PROCESS] → □□□
  chaos              order
```

### Side-by-Side (Comparison)
Two parallel structures with visual contrast. Use for: before/after, options, trade-offs.

### Gap/Break (Separation)
Visual whitespace or barrier between sections. Use for: phase changes, context resets, boundaries.

### Lines as Structure
Use lines (type: `line`, not arrows) as primary structural elements instead of boxes:
- **Timelines**: Vertical or horizontal line with small dots (10-20px ellipses) at intervals, free-floating labels beside each dot
- **Tree structures**: Vertical trunk line + horizontal branch lines, with free-floating text labels (no boxes needed)
- **Dividers**: Thin dashed lines to separate sections
- **Flow spines**: A central line that elements relate to, rather than connecting boxes

```
Timeline:           Tree:
  ●─── Label 1        │
  │                   ├── item
  ●─── Label 2        │   ├── sub
  │                   │   └── sub
  ●─── Label 3        └── item
```

Lines + free-floating text often creates a cleaner result than boxes + contained text.

---

## Shape Meaning

Choose shape based on what it represents—or use no shape at all:

| Concept Type | Shape | Why |
|--------------|-------|-----|
| Labels, descriptions, details | **none** (free-floating text) | Typography creates hierarchy |
| Section titles, annotations | **none** (free-floating text) | Font size/weight is enough |
| Markers on a timeline | small `ellipse` (10-20px) | Visual anchor, not container |
| Start, trigger, input | `ellipse` | Soft, origin-like |
| End, output, result | `ellipse` | Completion, destination |
| Decision, condition | `diamond` | Classic decision symbol |
| Process, action, step | `rectangle` | Contained action |
| Abstract state, context | overlapping `ellipse` | Fuzzy, cloud-like |
| Hierarchy node | lines + text (no boxes) | Structure through lines |

**Rule**: Default to no container. Add shapes only when they carry meaning. Aim for <30% of text elements to be inside containers.

---

## Color as Meaning

Colors encode information, not decoration. Every color choice should come from `references/color-palette.md` — the semantic shape colors, text hierarchy colors, and evidence artifact colors are all defined there.

**Key principles:**
- Each semantic purpose (start, end, decision, AI, error, etc.) has a specific fill/stroke pair
- Free-floating text uses color for hierarchy (titles, subtitles, details — each at a different level)
- Evidence artifacts (code snippets, JSON examples) use their own dark background + colored text scheme
- Always pair a darker stroke with a lighter fill for contrast

**Do not invent new colors.** If a concept doesn't fit an existing semantic category, use Primary/Neutral or Secondary.

---

## Modern Aesthetics

For clean, professional diagrams:

### Roughness
- `roughness: 0` — Clean, crisp edges. Use for modern/technical diagrams.
- `roughness: 1` — Hand-drawn, organic feel. Use for brainstorming/informal diagrams.

**Default to 0** for most professional use cases.

### Stroke Width
- `strokeWidth: 1` — Thin, elegant. Good for lines, dividers, subtle connections.
- `strokeWidth: 2` — Standard. Good for shapes and primary arrows.
- `strokeWidth: 3` — Bold. Use sparingly for emphasis (main flow line, key connections).

### Opacity
**Always use `opacity: 100` for all elements.** Use color, size, and stroke width to create hierarchy instead of transparency.

### Small Markers Instead of Shapes
Instead of full shapes, use small dots (10-20px ellipses) as:
- Timeline markers
- Bullet points
- Connection nodes
- Visual anchors for free-floating text

---

## Layout Principles

### Hierarchy Through Scale
- **Hero**: 300×150 - visual anchor, most important
- **Primary**: 180×90
- **Secondary**: 120×60
- **Small**: 60×40

### Whitespace = Importance
The most important element has the most empty space around it (200px+).

### Flow Direction
Guide the eye: typically left→right or top→bottom for sequences, radial for hub-and-spoke.

### Connections Required
Use arrows or lines for actual flows, transitions, and semantic links. Containment, lanes, axes, alignment, and spatial proximity can carry meaning in wireframes, Gantt charts, matrices, and maps; do not add arrows where they would imply a nonexistent flow.

---

## Text Rules

**CRITICAL**: The JSON `text` property contains ONLY readable words.

```json
{
  "id": "myElement1",
  "text": "Start",
  "originalText": "Start"
}
```

Settings: `fontSize: 16`, `fontFamily: 3`, `textAlign: "center"`, `verticalAlign: "middle"`

**Size text with the metrics formula, not by eye** (`references/text-metrics.md`): ASCII 0.586em,
CJK 1.02em, and `height = 1.25 × fontSize × lines`. Declare `width` ≥ the computed width. For
centered text set `x = center − width/2` from the intended center — that way resizing the label
later cannot silently drag it off-center and onto a line.

---

## JSON Structure

```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "https://excalidraw.com",
  "elements": [...],
  "appState": {
    "viewBackgroundColor": "#ffffff",
    "gridSize": 20
  },
  "files": {}
}
```

## Element Templates

See `references/element-templates.md` for copy-paste JSON templates for each element type (text, line, dot, rectangle, arrow). Pull colors from `references/color-palette.md` based on each element's semantic purpose.

---

## Render & Validate (MANDATORY)

You cannot judge a diagram from JSON alone. After generating or editing the Excalidraw JSON, you MUST render it to PNG, view the image, and fix what you see — in a loop until it's right. This is a core part of the workflow, not a final check.

**If you have no image input (or the renderer is unavailable), the loop changes shape but does not
get skipped:** you "see" the diagram by measuring it. See **Verification without eyes** below —
same audit, same fix loop, done numerically.

### How to Render

```bash
cd .claude/skills/excalidraw-diagram/references && uv run python render_excalidraw.py <path-to-file.excalidraw>
```

This outputs a PNG next to the `.excalidraw` file. Then use the **Read tool** on the PNG to actually view it.

### Verification without eyes (text-only agent, or no renderer)

Render to PNG for composition, but when you cannot look at the image, audit geometry instead —
it catches the defects that actually ship: overlaps, overflow, struck-through labels.

```bash
python references/verify_geometry.py diagram.excalidraw            # during design
python references/verify_geometry.py norm.json --idmap diagram.idmap.json   # Obsidian: app-normalized
```

It reports, by element id: text-vs-text overlaps, text escaping the box that contains it, text
whose declared box is smaller than its text actually is, any line/arrow passing within 6px of a
text box, text sitting on a marker dot, shape-vs-shape overlaps, and negative coordinates. Exit
code 1 means problems — fix them and re-run. A clean run is the equivalent of "the render looks
right"; it is not a substitute for the composition judgement in Step 2.

When the target is Obsidian, additionally have the app itself read your file back
(`getSceneFromFile`) before delivering: a clean geometric audit of a *mis-parsed* file is
meaningless, and the plugin parse is what proves the file actually renders as designed. **Run the
auditor on the app-normalized scene too** — and treat any disagreement with your own audit as a
bug in your model of the app, not noise. That is exactly how the bound-text rule (declared `y` is
kept verbatim, the declared centre is preserved) and the id-format trap were found: the second
opinion is the only defence against "my measurements are self-consistently wrong". Recipe in
`references/obsidian-delivery.md`.

**Defects the audit cannot see** (still worth a look if you can view the image): lopsided
composition, ambiguous anchoring of a label to the thing it describes, sections that are cramped
next to sections that are airy, visual hierarchy that is technically non-overlapping but reads
flat.

### The Loop

After generating the initial JSON, run this cycle:

**1. Render & View** — Run the render script, then Read the PNG.

**2. Audit against your original vision** — Before looking for bugs, compare the rendered result to what you designed in Steps 1-4. Ask:
- Does the visual structure match the conceptual structure you planned?
- Does each section use the pattern you intended (fan-out, convergence, timeline, etc.)?
- Does the eye flow through the diagram in the order you designed?
- Is the visual hierarchy correct — hero elements dominant, supporting elements smaller?
- For technical diagrams: are the evidence artifacts (code snippets, data examples) readable and properly placed?

**3. Check for visual defects:**
- Text clipped by or overflowing its container
- Text or shapes overlapping other elements
- Arrows crossing through elements instead of routing around them
- Arrows landing on the wrong element or pointing into empty space
- Labels floating ambiguously (not clearly anchored to what they describe)
- Uneven spacing between elements that should be evenly spaced
- Sections with too much whitespace next to sections that are too cramped
- Text too small to read at the rendered size
- Overall composition feels lopsided or unbalanced

**4. Fix** — Edit the JSON to address everything you found. Common fixes:
- Widen containers when text is clipped
- Adjust `x`/`y` coordinates to fix spacing and alignment
- Add intermediate waypoints to arrow `points` arrays to route around elements
- Reposition labels closer to the element they describe
- Resize elements to rebalance visual weight across sections

**5. Re-render & re-view** — Run the render script again and Read the new PNG.

**6. Repeat** — Keep cycling until the diagram passes both the vision check (Step 2) and the defect check (Step 3). Typically takes 2-4 iterations. Don't stop after one pass just because there are no critical bugs — if the composition could be better, improve it.

### When to Stop

The loop is done when:
- The rendered diagram matches the conceptual design from your planning steps
- No text is clipped, overlapping, or unreadable
- Arrows route cleanly and connect to the right elements
- Spacing is consistent and the composition is balanced
- You'd be comfortable showing it to someone without caveats

### First-Time Setup
If the render script hasn't been set up yet:
```bash
cd .claude/skills/excalidraw-diagram/references
uv sync
uv run playwright install chromium
```

The template pins `@excalidraw/excalidraw@0.18.0` on purpose: the unpinned `?bundle` currently
fails at import because a transitive dependency 404s on esm.sh, which makes the renderer exit with
a module error that is easy to mistake for a diagram problem. If you bump the version, render a
throwaway 2-element file first and confirm it produces a PNG.

---

## Quality Checklist

### Depth & Evidence (For Comprehensive Technical Teaching Diagrams)
1. **Research done**: Did you look up actual specs, formats, event names?
2. **Evidence artifacts**: Are there code snippets, JSON examples, or real data?
3. **Multi-zoom**: Does it have summary flow + section boundaries + detail?
4. **Concrete over abstract**: Real content shown, not just labeled boxes?
5. **Educational value**: Could someone learn something concrete from this?

### Conceptual
6. **Isomorphism**: Does each visual structure mirror its concept's behavior?
7. **Argument**: Does the diagram SHOW something text alone couldn't?
8. **Notation**: Does the structure follow the selected diagram's grammar?
9. **Consistency**: Are repeated symbols/containers consistent where the chosen type needs them?

### Container Discipline
10. **Minimal containers**: Could any boxed element work as free-floating text instead?
11. **Lines as structure**: Are tree/timeline patterns using lines + text rather than boxes?
12. **Typography hierarchy**: Are font size and color creating visual hierarchy (reducing need for boxes)?

### Structural
13. **Connections**: Flows/transitions have meaningful connections; spatial diagrams use intentional containment/alignment
14. **Flow**: Clear visual path for the eye to follow
15. **Hierarchy**: Important elements are larger/more isolated

### Technical
16. **Text clean**: `text` contains only readable words
17. **Font**: `fontFamily: 3`
18. **Roughness**: `roughness: 0` for clean/modern (unless hand-drawn style requested)
19. **Opacity**: `opacity: 100` for all elements (no transparency)
20. **Container ratio**: <30% of text elements should be inside containers

### Visual Validation
21. **Rendered to PNG**: Diagram has been rendered and visually inspected
22. **No text overflow**: All text fits within its container
23. **No overlapping elements**: Shapes and text don't overlap unintentionally
24. **Even spacing**: Similar elements have consistent spacing
25. **Arrows land correctly**: Arrows connect to intended elements without crossing others
26. **Readable at export size**: Text is legible in the rendered PNG
27. **Balanced composition**: No large empty voids or overcrowded regions

### Geometry (Check With `verify_geometry.py`)
28. **No text-text overlap**: Every text pair clears by ≥1px of ink, not of declared box
29. **Text inside its container**: Nothing escapes the rectangle it visually belongs to
30. **Labels fit their gap**: A label centered between two lines/columns is narrower than the gap
31. **No line through text**: Lines and arrows keep ≥6px clearance from every text box
32. **Centers are anchored**: For centered text, `x = center − width/2` from the *intended* center,
    so a later width edit cannot slide the label sideways
33. **Sizes are computed, not guessed**: Widths from the metrics formula, containers padded 8px/side
34. **Readable at each zoom**: The overview stays concise; required detail is retained in linked Frames and checked against the source (see `references/multi-frame-maps.md`).
35. **Bound text is declared centred**: `containerId` labels sit at the container's centre on both
    axes — the app keeps the declared `y` verbatim and would otherwise push the label into an edge

### Delivery
36. **Obsidian ids**: Every element id is 8-char alphanumeric when the target is a vault
37. **Plugin parse is clean**: `getSceneFromFile` reports the expected element count, **zero** text
    elements taller than 200px, and **no** text containing a ` ^` marker
38. **Converter used**: The `.excalidraw.md` was produced by `to_obsidian.py`, not hand-written
