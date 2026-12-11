#!/usr/bin/env python3
"""Convert a plain .excalidraw into an Obsidian `.excalidraw.md` (obsidian-excalidraw-plugin).

Does three things that are easy to get wrong by hand:
  1. remaps every element id to an 8-char alphanumeric id (Obsidian block-id charset —
     long/underscored ids make the plugin's reader merge Text Elements markdown blocks into
     giant text elements that cover the drawing);
  2. writes the derived `## Text Elements` section, whose ` ^<id>` markers therefore match;
  3. round-trip-verifies the lzstring `compressed-json` block.

Usage:
    uv run --with lzstring python to_obsidian.py in.excalidraw out.excalidraw.md [--seed N] [--keep-ids]

Writes a sidecar `<source>.idmap.json` (original descriptive id -> new id) so elements
stay referable by name. After converting, verify against the app itself —
see references/obsidian-delivery.md.
"""
import argparse
import json
import pathlib
import random
import re
import string
import sys

ALPHABET = string.ascii_letters + string.digits
PLUGIN_SOURCE = "https://github.com/zsviczian/obsidian-excalidraw-plugin"

HEADER = """---
excalidraw-plugin: parsed
tags: [excalidraw]
---
==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== You can decompress Drawing data with the command palette: 'Decompress current Excalidraw file'. For more info check in plugin settings under 'Saving'


# Excalidraw Data

## Text Elements
{text_elements}

%%
## Drawing
```compressed-json
{compressed}
```
%%
"""


def remap_ids(doc, seed, keep_ids=False):
    """Rename element ids (+ containerId / boundElements refs) to 8-char alnum ids."""
    if keep_ids:
        return {e["id"]: e["id"] for e in doc["elements"]}

    rng = random.Random(seed)
    used, mapping = set(), {}
    while len(used) < len(doc["elements"]):
        used.add("".join(rng.choice(ALPHABET) for _ in range(8)))
    fresh = iter(sorted(used))
    for e in doc["elements"]:
        mapping[e["id"]] = next(fresh)

    for e in doc["elements"]:
        e["id"] = mapping[e["id"]]
        if e.get("containerId"):
            e["containerId"] = mapping.get(e["containerId"], e["containerId"])
        if e.get("frameId"):
            e["frameId"] = mapping.get(e["frameId"], e["frameId"])
        for key in ("startBinding", "endBinding"):
            binding = e.get(key)
            if binding and binding.get("elementId"):
                binding["elementId"] = mapping.get(binding["elementId"], binding["elementId"])
        for b in e.get("boundElements") or []:
            b["id"] = mapping.get(b["id"], b["id"])
    return mapping


def build(doc):
    import lzstring

    texts = [e for e in doc["elements"] if e["type"] == "text" and not e.get("isDeleted")]
    section = "\n\n".join(f"{t['text'].rstrip(chr(10))} ^{t['id']}" for t in texts)
    compressed = lzstring.LZString().compressToBase64(json.dumps(doc, ensure_ascii=False))
    body = HEADER.format(text_elements=section, compressed=compressed).lstrip("\n")

    # round trip
    back = lzstring.LZString().decompressFromBase64(re.sub(r"\s+", "", compressed))
    if json.loads(back) != doc:
        sys.exit("ERROR: lzstring round trip mismatch — file not written")
    return body, len(texts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--seed", type=int, default=20261210)
    ap.add_argument("--keep-ids", action="store_true",
                    help="only safe if every id is already 8-char alphanumeric")
    a = ap.parse_args()

    doc = json.load(open(a.src, encoding="utf-8"))
    doc["source"] = PLUGIN_SOURCE
    doc.pop("gridSize", None)
    doc["appState"] = {**(doc.get("appState") or {}),
                       "gridSize": 20, "viewBackgroundColor": "#ffffff"}

    bad = [e["id"] for e in doc["elements"]
           if not re.fullmatch(r"[A-Za-z0-9]{8}", str(e["id"]))]
    mapping = remap_ids(doc, a.seed, a.keep_ids)
    if a.keep_ids and bad:
        sys.exit(f"ERROR: --keep-ids but these ids are not 8-char alnum: {bad[:8]}")

    body, ntext = build(doc)
    pathlib.Path(a.dst).write_text(body, encoding="utf-8")
    # id map lives next to the SOURCE (working dir), not in the vault — keeps the vault clean
    map_path = a.src + ".idmap.json"
    pathlib.Path(map_path).write_text(
        json.dumps(mapping, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"wrote {a.dst}  ({len(body)} bytes, {len(doc['elements'])} elements, {ntext} text elements)")
    if not a.keep_ids:
        print(f"remapped {len(mapping)} ids to 8-char alnum; map -> {map_path}")
    print("verify with the plugin (references/obsidian-delivery.md): "
          "getSceneFromFile -> n elements, 0 giant texts, 0 '^ ' in any text")


if __name__ == "__main__":
    main()
