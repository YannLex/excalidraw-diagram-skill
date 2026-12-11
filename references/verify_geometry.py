#!/usr/bin/env python3
"""Geometric audit for an Excalidraw diagram — the substitute for eyeballing a render.

Works on either:
  * a plain `.excalidraw` document (sizes are then re-derived from the text with the
    measured metrics in references/text-metrics.md, so it catches "declared width is
    smaller than the text actually is"), or
  * a scene dump from Obsidian's Excalidraw plugin (`ea.getSceneFromFile`, keys w/h/t) —
    the plugin-normalized ground truth.

Usage:
    python verify_geometry.py diagram.excalidraw [--idmap map.json] [--json]

Exit code 0 = clean, 1 = problems found. Every report names the offending element ids so the
fix is mechanical.
"""
import argparse
import json
import sys

CLEARANCE = 6.0        # min px between a line/arrow path and a text box
TEXT_GAP = 1.0         # min px between two text boxes
SIDE_PAD = 4.0         # text is considered "inside" a rect with this slack


# ---------------------------------------------------------------- text metrics
def text_size(s, fs):
    """(width, height) of a text element, from the measured metrics (see text-metrics.md).

    Width is the widest line, height is 1.25 * fs per line.
    """
    lines = s.split("\n")
    widest = 0.0
    for line in lines:
        w = 0.0
        for ch in line:
            o = ord(ch)
            if o < 0x2E80:
                w += 0.586          # ASCII, arrows, dashes, mid-dots, stars
            elif 0x2460 <= o <= 0x24FF:
                w += 1.00           # circled numbers
            else:
                w += 1.02           # CJK ideographs and CJK punctuation
        widest = max(widest, w)
    return widest * fs, 1.25 * fs * len(lines)


# ---------------------------------------------------------------- loading
def load(path, idmap=None):
    data = json.load(open(path, encoding="utf-8"))
    raw = data["elements"] if isinstance(data, dict) and "elements" in data else data
    els = []
    for e in raw:
        if e.get("isDeleted"):
            continue
        if "w" in e:                                    # plugin scene dump
            box = {"id": e["id"], "type": e["type"], "x": e["x"], "y": e["y"],
                   "w": e["w"], "h": e["h"], "pts": e.get("pts"),
                   "t": e.get("t"), "ta": e.get("ta"), "fz": e.get("fz"),
                   "cid": e.get("cid")}
        else:                                           # raw drawing
            tw, th = (text_size(e.get("text", ""), e.get("fontSize", 16))
                      if e["type"] == "text" else (e.get("width"), e.get("height")))
            box = {"id": e["id"], "type": e["type"], "x": e["x"], "y": e["y"],
                   "w": e.get("width", 0), "h": e.get("height", 0), "pts": e.get("points"),
                   "t": e.get("text"), "ta": e.get("textAlign"), "fz": e.get("fontSize"),
                   "tw": tw, "th": th, "cid": e.get("containerId"),
                   "decl": (e.get("width"), e.get("height"))}
        els.append(box)

    # Bound text is centred by its CONTAINER, not by its own declared box — model that
    # here, otherwise the audit reports phantom collisions with the container's edges.
    by_id = {e["id"]: e for e in els}
    for e in els:
        cid = e.get("cid")
        if e["type"] == "text" and cid in by_id and "tw" in e:
            c = by_id[cid]
            x0 = c["x"] + (c["w"] - e["tw"]) / 2
            y0 = c["y"] + (c["h"] - e["th"]) / 2
            e["ink"] = (x0, y0, x0 + e["tw"], y0 + e["th"])
    if idmap:
        m = json.load(open(idmap, encoding="utf-8"))
        inv = {v: k for k, v in m.items()}
        for e in els:
            e["name"] = inv.get(e["id"], e["id"])
    else:
        for e in els:
            e["name"] = e["id"]
    return els


def bbox(e):
    """Ink box: for text this is where the glyphs actually land, not the declared box.

    The declared width of a text element is often a deliberate cushion, and the app
    (autoResize) re-derives the box from the text while keeping the anchor:
    left-aligned keeps the left edge, centered keeps the centre, right keeps the right
    edge. Auditing declared boxes instead of ink reports phantom collisions.
    """
    if e["type"] in ("line", "arrow") and e["pts"]:
        pts = [(e["x"] + p[0], e["y"] + p[1]) for p in e["pts"]]
        return (min(p[0] for p in pts), min(p[1] for p in pts),
                max(p[0] for p in pts), max(p[1] for p in pts))
    if e["type"] == "text" and e.get("ink"):
        return e["ink"]            # container-bound text: centred by the container
    if e["type"] == "text" and e.get("tw") is not None:
        w, h = e["tw"], e["th"]
        align = e.get("ta") or "left"
        if align == "center":
            x0 = e["x"] + e["w"] / 2 - w / 2
        elif align == "right":
            x0 = e["x"] + e["w"] - w
        else:
            x0 = e["x"]
        return (x0, e["y"], x0 + w, e["y"] + h)
    return (e["x"], e["y"], e["x"] + e["w"], e["y"] + e["h"])


def sampled(e, n=300):
    pts = [(e["x"] + p[0], e["y"] + p[1]) for p in (e["pts"] or [])] or [(e["x"], e["y"])]
    out = []
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        out += [(x0 + (x1 - x0) * t / n, y0 + (y1 - y0) * t / n) for t in range(n + 1)]
    return out


def gap(path_pts, b):
    return min(max(b[0] - x, 0, x - b[2]) ** 2 + max(b[1] - y, 0, y - b[3]) ** 2
               for x, y in path_pts) ** 0.5


def hits(a, b, pad):
    return (min(a[2], b[2]) - max(a[0], b[0]) > pad) and (min(a[3], b[3]) - max(a[1], b[1]) > pad)


# ---------------------------------------------------------------- checks
def audit(els, verbose=False):
    texts = [e for e in els if e["type"] == "text"]
    rects = [e for e in els if e["type"] == "rectangle"]
    ovals = [e for e in els if e["type"] == "ellipse"]
    paths = [e for e in els if e["type"] in ("line", "arrow")]
    path_geometry = [(p, bbox(p), sampled(p)) for p in paths]
    out = []

    for t in texts:                                     # declared size vs real size
        if "tw" in t and (t["tw"] > t["decl"][0] + 2 or t["th"] > t["decl"][1] + 2):
            out.append(f"SIZE   {t['name']}: declared {t['decl'][0]:.0f}x{t['decl'][1]:.0f} "
                       f"< text needs {t['tw']:.0f}x{t['th']:.0f} — widen/shorten  {t['t'][:28]!r}")

    for i in range(len(texts)):                         # text vs text
        for j in range(i + 1, len(texts)):
            a, b = texts[i], texts[j]
            ab, bb_ = bbox(a), bbox(b)
            if hits(ab, bb_, TEXT_GAP):
                ix = min(ab[2], bb_[2]) - max(ab[0], bb_[0])
                iy = min(ab[3], bb_[3]) - max(ab[1], bb_[1])
                out.append(f"TEXT   {a['name']} X {b['name']}  {ix:.0f}x{iy:.0f}px  {a['t'][:24]!r}")

    for t in texts:                                     # text escaping its container
        tb = bbox(t)
        for r in rects:
            rb = bbox(r)
            if not hits(tb, rb, SIDE_PAD):
                continue
            inside = (tb[0] >= rb[0] - 1 and tb[1] >= rb[1] - 1
                      and tb[2] <= rb[2] + 1 and tb[3] <= rb[3] + 1)
            centred = rb[0] <= (tb[0] + tb[2]) / 2 <= rb[2] and rb[1] <= (tb[1] + tb[3]) / 2 <= rb[3]
            if not inside and centred:
                out.append(f"BOX    {t['name']} overflows {r['name']}  {t['t'][:28]!r}")

    for t in texts:                                     # line/arrow struck through text
        tb = bbox(t)
        for p, pb, points in path_geometry:
            # A disjoint bounding box is a conservative early exit. Cache samples
            # once per path so large multi-frame maps do not resample per label.
            if max(pb[0] - tb[2], tb[0] - pb[2], pb[1] - tb[3], tb[1] - pb[3]) >= CLEARANCE:
                continue
            d = gap(points, tb)
            if d < CLEARANCE:
                out.append(f"PATH   {p['name']} crosses {t['name']}  gap {d:.1f}px  {t['t'][:26]!r}")

    for t in texts:                                     # text on a marker dot
        for o in ovals:
            if hits(bbox(t), bbox(o), 0):
                out.append(f"DOT    {t['name']} X {o['name']}  {t['t'][:26]!r}")

    for i in range(len(rects)):                         # shapes overlapping shapes
        for j in range(i + 1, len(rects)):
            if hits(bbox(rects[i]), bbox(rects[j]), 2):
                out.append(f"SHAPE  rect {rects[i]['name']} X {rects[j]['name']}")
    for i in range(len(ovals)):
        for j in range(i + 1, len(ovals)):
            if hits(bbox(ovals[i]), bbox(ovals[j]), 0):
                out.append(f"SHAPE  dot {ovals[i]['name']} X {ovals[j]['name']}")

    if els:                                             # canvas sanity
        xs = [v for e in els for v in (bbox(e)[0], bbox(e)[2])]
        ys = [v for e in els for v in (bbox(e)[1], bbox(e)[3])]
        if min(xs) < 0 or min(ys) < 0:
            out.append(f"CANVAS negative coordinates: x {min(xs):.0f}, y {min(ys):.0f}")
        if verbose:
            print(f"canvas bounds: ({min(xs):.0f}, {min(ys):.0f}) -> ({max(xs):.0f}, {max(ys):.0f})")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--idmap")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    els = load(a.path, a.idmap)
    problems = audit(els, verbose=not a.json)
    if a.json:
        print(json.dumps({"elements": len(els), "problems": problems}, ensure_ascii=False))
    else:
        print(f"{len(els)} elements audited")
        if not problems:
            print("clean: no overlaps, no container overflow, no struck-through text")
        else:
            for p in problems:
                print("  " + p)
            print(f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
