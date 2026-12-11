#!/usr/bin/env python3
"""Check scene references and lossless text migration; no third-party dependencies.

Usage: python3 audit_scene.py result.excalidraw [--source source.excalidraw]
       [--obsidian-ids]
"""
import argparse
from collections import Counter
import json
import re


def elements(doc):
    raw = doc.get("elements", []) if isinstance(doc, dict) else doc
    return [e for e in raw if not e.get("isDeleted")]


def audit(doc, source=None, obsidian_ids=False):
    scene = elements(doc)
    counts = Counter(e["id"] for e in scene)
    by_id = {e["id"]: e for e in scene}
    errors = [f"duplicate id: {key}" for key, n in counts.items() if n > 1]
    for e in scene:
        if obsidian_ids and not re.fullmatch(r"[A-Za-z0-9]{8}", e["id"]):
            errors.append(f"invalid Obsidian id: {e['id']}")
        fid = e.get("frameId")
        if fid:
            if fid not in by_id or by_id[fid]["type"] != "frame":
                errors.append(f"invalid frame reference: {e['id']} -> {fid}")
            elif e["type"] == "frame":
                errors.append(f"nested native frame: {e['id']}")
        refs = [e.get("containerId")]
        refs += [b["id"] for b in e.get("boundElements") or []]
        refs += [(e.get(k) or {}).get("elementId") for k in ("startBinding", "endBinding")]
        errors += [f"dangling reference: {e['id']} -> {r}" for r in refs if r and r not in by_id]
    missing = Counter()
    total = 0
    if source is not None:
        def texts(value):
            return Counter(re.sub(r"\s+", "", e.get("text", ""))
                           for e in elements(value) if e["type"] == "text")
        expected = texts(source)
        total = sum(expected.values())
        missing = expected - texts(doc)
        errors += [f"missing source text ({n} occurrence(s)): {s}" for s, n in missing.items()]
    return {"elements": len(scene), "frames": sum(e["type"] == "frame" for e in scene),
            "sourceTexts": total, "retainedTexts": total - sum(missing.values()),
            "errors": errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene")
    parser.add_argument("--source")
    parser.add_argument("--obsidian-ids", action="store_true")
    args = parser.parse_args()
    with open(args.scene, encoding="utf-8") as f:
        doc = json.load(f)
    source = None
    if args.source:
        with open(args.source, encoding="utf-8") as f:
            source = json.load(f)
    report = audit(doc, source, args.obsidian_ids)
    print(json.dumps(report, ensure_ascii=False))
    return bool(report["errors"])


if __name__ == "__main__":
    raise SystemExit(main())
