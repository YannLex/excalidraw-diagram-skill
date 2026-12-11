# Detailed maps with a clear reading route

Use this mode when the user wants a large reference map, mixed diagram types, expandable detail, or an existing drawing extended without losing knowledge. It is optional for ordinary flowcharts, wireframes, sequences, and other focused diagrams.

## Preserve meaning before arranging space

Read the source scene, including text, existing connections, frames, and attached files. A text extraction reveals content, not visual appearance: render or inspect the drawing before claiming to have seen its layout.

Inventory the content with source IDs and its destination frame. Preserve metric name, formula/denominator, units, slices, questions, design implications, caveats, and evidence. Reflowing text is fine; dropping detail to meet a global character count is not. Keep the original file unless replacement was requested. On an existing target, capture a backup and check that the user has not edited it since your snapshot before applying changes.

Use `python3 references/audit_scene.py result.excalidraw --source source.excalidraw` to check content coverage and references. Matching ignores whitespace but preserves duplicate occurrences. Report explicit omissions or requested transformations instead of claiming complete migration after a lossy summary.

## Three useful zoom levels

- **Reading route:** a small sequence of questions, stages, or decisions that explains how to traverse the map. Leave a generous empty corridor around it.
- **Domain index:** connect route nodes to outside Frames with long leaders. Group related details under a domain hub when direct links would crowd the route. Give rooms stable visible names such as `04.Tool` and `04.Tool.Execution`.
- **Detail and cases:** use a flowchart for behavior, architecture for components, a tree for decomposition, a matrix for comparable metrics, and a cycle for feedback. A metric reference room may contain structured text; do not force every definition into a box.

These are navigation levels, not native frame nesting. Excalidraw frames stay top-level (`frameId: null` on the frame); each member, including bound text and accents, references its own frame through `frameId`. Connect related frames with leaders and labels. A drawn rectangle alone is not a native Frame.

Position siblings in separate rooms with room for later additions. Use outside gutters for links to distant children. Avoid crossing the main reading route or routing through another room. Distinguish navigation leaders from data/control arrows; label feedback with the artifact it carries. If a crossing is unavoidable, separate lanes or use an explicit bridge rather than implying a junction.

End a room leader at the nearest appropriate boundary or an explicit internal anchor, not the far edge after traversing the destination room. A return arrow should visibly reach the node or room it feeds; a self-folded path ending in empty space is not a clear feedback loop even if it clears all text.

Keep overview nodes short while preserving full detail in the zoomed rooms. There is no fixed global text limit or mandatory room count. Grow/split a room before shrinking its type until unreadable. Measure text with `text-metrics.md` or the native plugin, including CJK text; headless fallback fonts are not a source of layout measurements.

## Frame color and status

Use `color-palette.md` for a small semantic palette and a visible legend. Color purpose rather than cycling arbitrary colors by frame number. Native renderers may ignore frame background colors or override frame borders/names; a thin colored header stripe inside each real frame is a portable editable accent. Keep it clear of the heading and above other content in stacking order as appropriate for a background. Verify in the target renderer.

Keep labels such as “lifecycle”, “metrics”, “public failure mechanism”, “proposed test scenario”, and “feedback”. Green feedback styling is not evidence that a test passed. Do not reduce whole-frame opacity, because some renderers also fade its children.

## Production failure rooms

When requested, attach failure rooms to the relevant knowledge/metric rooms, with a case index if many links would be confusing. Use this structure:

`trigger → failure mechanism → user impact`

`observable evidence → mitigation → regression verification`

Include the related metrics, source/trace link, and the test case that should join the regression dataset. Connect the lesson to diagnosis, release decisions, and the data feedback loop. A template is not proof of a completed fix.

Separate:

- **User incident:** use the provided logs, affected versions, impact, and verification. Mark unknown fields explicitly.
- **Public failure mechanism or example:** cite its primary source and distinguish an illustrative example from a documented incident.
- **Proposed scenario:** clearly mark it as requiring validation. Do not invent occurrence dates, measured impact, root causes, or successful fixes.

## Delivery checks

1. Check unique element IDs, frame membership, arrow bindings, and source coverage with `audit_scene.py`.
2. Run `verify_geometry.py`; render the overview and representative dense rooms, and fix overlaps, clipping, ambiguous paths, and tiny text.
3. For Obsidian, convert with `to_obsidian.py` and follow `obsidian-delivery.md`. The converter must remap frame and arrow-binding references along with element IDs.
4. Resolve the active vault through the running Obsidian CLI. Use argument arrays from a local process rather than shell interpolation for large JSON or note text. Do not hard-code a user's vault location. Retry readback after metadata indexing if a just-created file initially returns no scene.
5. Read the saved file back through `ExcalidrawAutomate.getSceneFromFile`. Check coverage, IDs, frame membership, and text again. Dump native geometry using `w/h/t` keys for the geometry checker, so native font widths are not reinterpreted as estimated raw widths.
6. Show the actual overview and at least one detail. For a large map, leave the view focused on the reading route using its recorded element IDs, not a broad ID-prefix match that might include imported content. Preserve active sessions and user drafts while opening or updating a drawing.

This skill works through the agent's available file, shell, and app tools. Pi can discover it as a normal local skill; no plugin-specific model, prompt override, or forced skill loader is required. Verify a meaningful example using local Pi rather than relying only on frontmatter validation, and keep test artifacts outside the user's vault and skill repository.
