---
name: diagram-transcript
description: Write spoken narration, explainer transcripts, 讲解稿 or 口播稿 from an existing diagram, canvas, or visual knowledge map, with optional Frame and camera cues. Use for explaining a visual; recorded-audio transcription is a separate task.
---

# Diagram to spoken transcript

Produce a script someone can actually read aloud while showing the supplied drawing. Ground it in the current visual and its sources, with concrete navigation cues. A list of labels or an outline with “explain here” placeholders is not a finished transcript.

## Establish the source and destination

Read the actual diagram and any existing transcript before writing. Prefer editable scene data for exact text, Frame names, relationships, and evidence; inspect a rendered overview and relevant details when image input is available. Text extraction alone does not establish visible layout. If you cannot see a rendering, use scene geometry and names for cautious navigation and say what was not visually verified.

Use the requested destination. Preserve existing user prose and edits; check that the destination has not changed since your snapshot before replacing it. For Obsidian, resolve the current vault through its running CLI or available connector, not a guessed personal path. Reuse the available Excalidraw decoder/delivery helpers when applicable rather than inventing an incompatible Markdown wrapper.

Infer the language from the user and source. Honor a requested audience, tone, duration, and scope. If duration is unspecified, choose a complete, chaptered walkthrough appropriate to the drawing and label it as a draft. A directory named “Shorts” is not evidence of a 60-second limit. Ask only when an unresolved choice would substantially change the deliverable; otherwise state the working assumption and write.

## Build a narration route

Identify the central question, intended takeaway, overview route, detail rooms, and important return/feedback links. Use the diagram's meaning, not just the order of extracted text or left-to-right coordinates.

For a multi-frame map, usually follow:

`overview question → main route → relevant detail detours → return to route → practical decision`

For other visuals, preserve their grammar: interaction order for sequences, dependency/boundary explanations for architecture, spatial walkthroughs for wireframes, and comparisons across common criteria for matrices. Do not impose a lifecycle on a static diagram.

Plan short chapters around questions the listener can follow. Each detour should explain why the viewer is zooming in, what relationship to notice, and how it changes the decision at the parent level. An optional recording index can map chapters to actual Frame names.

## Write speech, not diagram labels

Use complete, natural sentences with clear referents. Explain what a connection means and why the next view follows. Introduce unfamiliar acronyms on first use. A recurring example can tie chapters together, but clearly mark a hypothetical example and do not present it as the user's incident.

When explaining a metric, connect:

`question → calculation or denominator → meaningful slice → diagnostic implication`

Use representative metrics to teach each distinction rather than reading a large catalogue aloud. If the user requests exhaustive metric-by-metric narration, retain it in extended chapters instead of silently compressing it. Preserve substantive definitions, thresholds, caveats, and requested details. Keep optional deep dives clearly marked rather than omitting them without explanation.

Separate different levels of a loop or process: for example, one agent execution, the development evaluation loop, and the production data feedback loop. Do not turn a claimed response into a verified outcome, a correlation into a cause, or a proposed experiment into a measured improvement. Explain any assumption needed for a formula or comparison.

Do not invent timing, scale, customer impact, business results, confidence intervals, or incident history. Preserve source labels distinguishing a documented incident, a public failure mechanism/illustration, and a proposed scenario. Additional technical claims need evidence; do not silently expand beyond the supplied drawing.

## Keep camera instructions separate

When the user wants recording guidance, use a consistent non-spoken block, for example:

> [画面｜放大 Frame 04.Tool.Execution；指向“重复副作用”；讲完回到主阅读路线。]

Only reference Frame names, nodes, and connections that exist in the current source. Do not invent clickable controls, animations, screenshots, or zoom states. Prefer “zoom to Frame …” over fragile screen coordinates or “look over here”. Group nearby cues so the camera does not jump between distant rooms every sentence.

Keep spoken paragraphs outside cue blocks. Chapter headings and source notes are navigation aids, not necessarily words to read aloud. Avoid filling the spoken track with URLs, internal file IDs, or editing instructions.

Without recorded audio, chapter numbers are fine but exact timestamps are invented. If duration is useful, label it as an estimate, state the assumed speaking rate, exclude non-spoken cues, and allow for pauses and navigation.

## Check the completed artifact

Before delivery:

- Match every Frame cue against the actual scene. Check important branches and loop directions against the source.
- Read the spoken text for coherent transitions, unexplained terms, repetition, label-dumping, and missing subjects.
- Check the source's core distinctions, metric denominators, examples, and evidence status. Keep bibliographic URLs in a non-spoken source section when useful.
- Ensure there are no unwritten sections such as “TODO”, “expand here”, or “read all metrics”.
- Write the requested file and read it back. For large CLI payloads, use structured arguments and ASCII-escaped JSON where needed to avoid encoding damage; compare the saved contents to the intended text.

A small local trial with the target agent can verify discovery and whether the resulting script is grounded, speakable, and correctly cued. Keep evaluation artifacts outside the user's vault unless they are the requested deliverable. Report the actual output path and what was checked; do not imply that a script was recorded, timed, or audience-tested when it was only drafted.
