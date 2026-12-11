# Delivering a Diagram into an Obsidian Vault

Use this when the target is an Obsidian vault (the `obsidian-excalidraw-plugin`), not
excalidraw.com. The drawing format is different, **and one property is load-bearing** —
get it wrong and the diagram opens covered in giant text blocks.

## Output shape

Deliver the drawing. Add a companion note only when the user requests one or it is part of the agreed deliverable:

```
<folder>/<date> <Title>.excalidraw.md   ← the drawing (Excalidraw owns this file)
<folder>/<date> <Title>.md              ← a normal note: ![[<date> <Title>.excalidraw]] + reading guide
```

### File anatomy

```markdown
---
excalidraw-plugin: parsed
tags: [excalidraw]
---
==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== ...


# Excalidraw Data

## Text Elements
<each text element: its full text, then " ^<id>">


%%
## Drawing
```compressed-json
<lzstring base64 of the whole drawing JSON>
```
%%
```

- `compressed-json` = `lzstring.LZString().compressToBase64(json.dumps(doc))` — the same
  document you would have written as a plain `.excalidraw`.
- `## Text Elements` is derived data: it makes the drawing's text searchable and
  back-linkable. One block per text element, ending in ` ^<id>`.
- Don't hand-edit the compressed block. Compress the whole doc fresh every time.

**Never write this by hand — run `to_obsidian.py`** (see below). It remaps ids, writes the
section, round-trip-verifies the compression, and emits an id map for debugging.

## THE HARD RULE: element ids must be 8-char alphanumeric

```
OK : 1JtEEpRj, WzerCb0S, qEawC0JE
BAD: s1_idle_note, trigger_rect, arrow-fan-left
```

`## Text Elements` markers are Obsidian block references. Obsidian's block-id charset is
alphanumeric-only, and the plugin matches each marker back to a drawing element by that id.
With underscores/dashes/long custom ids the match fails, and the plugin's fallback **merges
several markdown text blocks into a single element** — you get a handful of 800–1500px-tall
text elements whose content is a concatenation of *many* original labels, drawn over the whole
canvas, plus a set of duplicated text elements with new random ids.

That is the "the diagram is covered in overlapping text" bug. It is silent: the JSON is valid,
the compressed block is valid, the file opens — it just renders wrong.

Symptoms of a broken delivery (check for these first):

| Symptom | Meaning |
|---|---|
| A few text elements with `height` > 200 (often 1000+) | merged markdown blocks |
| Any text containing ` ^` + an id | the marker got absorbed into the text |
| Text count unchanged but ~30 elements have unknown random ids | duplicated elements from re-parse |
| Text elements present in the file but missing from the rendered scene | id mismatch |

Descriptive ids (`hero_rect`, `arrow_left`) are great while designing — `to_obsidian.py`
remaps them at delivery time and writes a sidecar `<out>.idmap.json` so you can still talk
about elements by name when debugging.

## Workflow

```bash
# 1. design freely in a plain .excalidraw (descriptive ids are fine here)
# 2. convert (remaps ids → 8-char alnum, builds the Text Elements section, verifies round trip)
uv run --with lzstring python references/to_obsidian.py diagram.excalidraw \
  "/abs/path/to/Vault/Shorts/2026-12-10 Real-Time Communication.excalidraw.md"
# 3. verify against the plugin (the only ground truth) — see below
# 4. report the path(s) to the user; they reopen the tab to see it
```

## Verification: let the plugin read your file back

The Excalidraw plugin exposes `ExcalidrawAutomate` to Obsidian's JS context, so the app
itself can tell you what it parsed. This is the ground truth — do not substitute a headless
render (see `text-metrics.md` for why that lies about text size).

```bash
obsidian eval code='(async()=>{const ea=app.plugins.plugins["obsidian-excalidraw-plugin"].ea;
 const f=app.vault.getAbstractFileByPath("<path/in/vault>.excalidraw.md");
 const r=await ea.getSceneFromFile(f); const els=r.elements||[]; const t=els.filter(e=>e.type==="text");
 return JSON.stringify({n:els.length, ntext:t.length,
   giant:t.filter(e=>e.height>200).length,          // must be 0
   carets:t.filter(e=>e.text&&e.text.includes("^ ")).length, // must be 0
   box:[Math.round(Math.min(...els.map(e=>e.x))), Math.round(Math.min(...els.map(e=>e.y))),
        Math.round(Math.max(...els.map(e=>e.x+e.width))), Math.round(Math.max(...els.map(e=>e.y+e.height)))]}); })()'
```

Then dump the plugin-normalized geometry and run the geometric audit on **that**:

```bash
# dump (writes inside the vault: Obsidian ignores dot-files, so use a normal name)
obsidian eval code='(async()=>{const ea=app.plugins.plugins["obsidian-excalidraw-plugin"].ea;
 const f=app.vault.getAbstractFileByPath("<path>.excalidraw.md"); const r=await ea.getSceneFromFile(f);
 await app.vault.adapter.write("tmpnorm.json",
   JSON.stringify(r.elements.map(e=>({id:e.id,type:e.type,x:e.x,y:e.y,w:e.width,h:e.height,
     pts:e.points||null,ta:e.textAlign||null,fz:e.fontSize||null,t:e.type==="text"?e.text:null}))));
 return "ok";})()'

cp "<vault>/tmpnorm.json" /tmp/norm.json && rm "<vault>/tmpnorm.json"
python references/verify_geometry.py /tmp/norm.json     # exit 0 = clean
```

Tip: `ea.measureText(str, {fontFamily: 3})` with `ea.style.fontSize = N` gives the app's exact
text width/height — use it to answer "does this label fit?" with certainty.

## Other gotchas

- **Parsed-scene text edits**: keep `text`, `originalText`, and `rawText` consistent. The plugin's searchable Markdown text can otherwise retain old content even when the live canvas looks correct. For editing existing elements, use the Automate copy-for-editing / `addElementsToView` path where appropriate, then save and verify the persisted scene again. A queued save may leave the view dirty briefly; live canvas equality alone is insufficient.
- **Large CLI payloads**: use a local process with an argument array, and ASCII-escape non-ASCII JSON characters for bulk `obsidian eval` transfers if the bridge splits UTF-8 chunks. Compare every saved text against the intended scene, not just element counts; one replacement character can corrupt a caption while the rest of the scene parses correctly.

- **External writes**: Obsidian ignores files and folders whose name starts with `.` — never
  write temp verification files as `.tmp.json`. Existing files are picked up; the user may
  need to close/reopen the drawing tab for the plugin to re-read it.
- **lzstring decode**: strip all whitespace from the base64 before `decompressFromBase64`
  (a wrapped line otherwise raises `KeyError: '\n'`).
- **Bound text** (`containerId` + the container's `boundElements`): the app does *not* centre it
  for you. Measured rule — the declared **`y` is kept verbatim**, the **width is re-derived to the
  coloured ink width** (`ea.measureText`), and the **declared box's centre is preserved** while
  that happens. So a label declared 20px below the container's top edge stays 20px below the top
  edge, and ends up 1.2px from the bottom edge of a 40px-tall header box, where any line starting
  at the container's edge cuts through it.

  Declare bound text as if it were a centred label already positioned inside the container:

  ```python
  ink_w, ink_h = text_size(text, fs)          # references/text-metrics.md
  x = c.x + (c.width  - (ink_w + 8)) / 2      # +8 = declared cushion; the centre is what survives
  y = c.y + (c.height -  ink_h) / 2
  ```

  `verify_geometry.py` models bound text as container-centred, so it will now agree with the
  plugin's read-back — **provided you declare it that way**. If you declare an off-centre label,
  the auditor reports the collision the app will render (that is how this rule was found).
- The plugin may rewrite the `## Text Elements` section in its own layout on save. Both your
  layout and its layout parse cleanly as long as ids are alphanumeric — verified by
  round-tripping: write the file, parse it with `getSceneFromFile`, expect no `giant`/`carets`.
- Keep the companion note's embed as `![[<name>.excalidraw]]` (no extension in the link).
