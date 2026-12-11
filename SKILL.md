---
name: excalidraw-diagram
description: Choose, create, or extend editable Excalidraw diagrams as .excalidraw or Obsidian-native .excalidraw.md. Use for focused flows, interactions, architecture, wireframes, and multi-frame knowledge maps that preserve source detail.
---

# Excalidraw diagrams

Create the editable drawing requested by the user. Briefly state the chosen visual structure, then produce the file or update the authorized canvas; a text proposal alone does not complete a drawing request.

## Start with a small artifact, then extend it

After identifying the target format, central question, and first section, write a small valid scene containing the reading route or first Frame. Do not plan every room's exact coordinates or compose the whole JSON mentally before the first write. Extend that saved scene in bounded sections; render and audit to settle layout questions.

For a large map, a short local generator or JSON transformation is appropriate: keep source content separate from coordinates, use stable IDs, and preserve an inspectable `.excalidraw` after each section. A script is a construction aid, not a substitute for content checks and visual review.

## Select the visual grammar

Respect the user's requested diagram type, example, existing style, and level of detail.

- Steps and decisions → flowchart; responsibilities → swimlanes.
- Call order and callbacks → sequence diagram.
- Data movement → data-flow diagram; components and boundaries → architecture.
- Interface layout → wireframe; comparisons → matrix; concepts → tree or semantic map.
- Several linked questions or a large reference → overview and detail Frames, with a suitable diagram inside each room.

Read `references/diagram-choice.md` only when choosing among types or checking a notation. Read `references/design-patterns.md` only when an internal visual pattern needs clarification. Uniform rows, controls, lifelines, grids, and repeated symbols are appropriate when the selected notation needs them; do not force a knowledge graph on other diagram types.

For teaching maps, label meaningful relations, distinguish evidence from inference, and let the learner traverse a mechanism or decision. For technical facts, inspect the user's sources or primary documentation rather than inventing API names, measurements, incidents, or results.

## Choose the output target

- **Plain `.excalidraw`:** editable Excalidraw JSON, suitable for a requested file or isolated preview.
- **Obsidian `.excalidraw.md`:** use when requested for an Obsidian vault or when the user explicitly requests that format. Convert with `references/to_obsidian.py`; do not hand-write the wrapper.

Read `references/obsidian-delivery.md` for native-format conversion or live vault delivery. Resolve a live vault through the running Obsidian CLI, not a guessed filesystem path. If only a file is requested, do not modify the live vault. Create a companion note only if requested or part of the agreed deliverable.

The scene root is:

```json
{"type":"excalidraw","version":2,"source":"https://excalidraw.com","elements":[],"appState":{"viewBackgroundColor":"#ffffff"},"files":{}}
```

Use `references/element-templates.md` or `references/json-schema.md` only for fields you need; do not load every reference before creating the first section. Keep element IDs unique, references valid, and embedded image files intact. Obsidian element IDs must be eight alphanumeric characters; the converter remaps element IDs and frame/text/arrow relationships together.

## Existing content and multi-frame maps

When extending a drawing, inspect its scene and actual appearance. Text extraction alone does not establish what it looks like. Capture the original content and a backup before replacing an existing target, and check for edits made since the snapshot.

For broad knowledge maps, mixed diagrams, expandable Frames, production cases, or lossless migration, read `references/multi-frame-maps.md`. Preserve metric names, formulas, denominators, units, slices, questions, implications, caveats, and evidence. Move detail into linked rooms instead of deleting it to meet a global text budget. An overview may be concise while the whole reference map is large.

Use true top-level `frame` elements with member `frameId` references. Navigation levels are expressed through named links between Frames, not nested native Frames. Keep the main reading corridor spacious; route long detail leaders through outside gutters. Distinguish control/data arrows, navigation leaders, execution loops, development iteration, and data feedback.

## Layout and style

Read `references/color-palette.md` for colors and `references/text-metrics.md` before laying out labels. Use color semantically, keep opacity 100, and use roughness 0 unless the requested style is hand-drawn. Frame fill/border styling varies between renderers: a thin colored stripe inside a real Frame is a reliable editable accent, with a visible legend and text labels.

For font family 3, conservative measurements are:

- ASCII and arrows/dashes: 0.586 em per character.
- CJK and full-width punctuation: 1.02 em; circled numbers: 1 em.
- Width: widest measured line × font size; height: lines × font size × 1.25.

Give labels padding and at least 6 px clearance from paths. Keep bound labels positioned centrally inside their containers with matching `containerId` / `boundElements`. Headless fallback font measurements can be smaller than native fonts; do not use them to squeeze labels into boxes.

Use free text for definitions and annotations; use shapes for actual entities, processes, decisions, or boundaries. A metric room can use structured rows. A mechanism should use connections, hierarchy, or spatial notation to explain its behavior.

## Verify and deliver

Run helpers relative to this skill directory; use `python3` or `uv run python` as available:

```bash
python3 references/audit_scene.py result.excalidraw --source source.excalidraw
python3 references/verify_geometry.py result.excalidraw
uv run --project references python references/render_excalidraw.py result.excalidraw --scale 1
uv run --with lzstring python references/to_obsidian.py result.excalidraw result.excalidraw.md
```

Omit `--source` for a new drawing without an input scene. `audit_scene.py` checks structural references and source-text coverage, including duplicate occurrences; it ignores wrapping whitespace. If the user requested rewriting rather than verbatim migration, record the intended transformations and check that the underlying facts remain represented.

Inspect the rendered overview and representative dense rooms with the available image-viewing tool, fix visible problems, and rerun checks. Geometry checks catch overlaps but do not judge composition or truth. For very large scenes, export rooms separately rather than treating an unreadably reduced overview as proof that details fit.

If the model or tools cannot accept images, still render a preview for the user and run the geometry/content checks. Report the lack of visual composition review; do not read PNG bytes as text or claim to have inspected an image you could not see.

For live Obsidian delivery, also read back the persisted scene using the plugin and check membership, IDs, text, and native geometry. A visible unsaved canvas or a correct file count is insufficient. Keep `text`, `originalText`, and `rawText` synchronized when editing parsed text; see the delivery reference for queued saves and large CLI transfers. Preserve active sessions and user drafts.

Report the actual file/canvas, structure, preservation checks, and remaining limits. Distinguish a headless preview from verified native display, a proposed test from one that ran, and public failure examples from the user's own incidents. Do not claim verification you did not perform.
