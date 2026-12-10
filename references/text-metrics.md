# Text Metrics (measure, don't guess)

Layout math has to be done by hand before the JSON exists, and afterwards it is the only way
an agent without image input can audit a diagram. These numbers were measured **inside
Obsidian's Excalidraw plugin** (`ea.measureText`, `fontFamily: 3`) — they are what the app
actually uses.

## Advance widths (per character, in `em`)

| Character class | Examples | em |
|---|---|---|
| ASCII letters, digits, symbols, spaces | `A 9 { } [ ] = / " # % -` | **0.586** |
| Arrows, dashes, mid-dots, ellipsis, star | `→ ← ↑ ↓ — – · … ★ ≈` | **0.586** |
| CJK ideographs | `长轮询服务端事件` | **1.02** |
| CJK punctuation & full-width brackets | `，。：；、？！「」（）【】` | **1.02** |
| Circled numbers | `① ② ③ ④ ⑤ ⑥ ⑦` | **1.00** |
| Anything else (emoji, rare glyphs) | assume | **1.00** if non-ASCII |

## Line height

`height = 1.20 × fontSize × lines` exactly (measured: 15.6 @ fs13, 16.8 @ fs14, 18 @ fs15,
19.2 @ fs16, 31.2 @ fs26, 40.8 @ fs34). Use **1.25** when sizing containers.

## The formula

```python
def text_size(s, fs):
    w = 0.0
    for ch in s:
        if ord(ch) < 0x2E80:      # ASCII + Latin-1 + arrows/dashes/symbols
            w += 0.586
        elif 0x2460 <= ord(ch) <= 0x24FF:   # ①-⑳
            w += 1.00
        else:
            w += 1.02            # CJK + CJK punctuation + everything else wide
    lines = s.count("\n") + 1
    return w * fs, 1.25 * fs * lines
```

## Two traps

**1. A headless-Chrome render under-reports text width by ~25 %.** Without Excalidraw's own
bundled fonts loaded, the browser falls back to a proportional font that measures ASCII at
~0.46em instead of 0.586em. A render pipeline (like `render_excalidraw.py`) is fine for
*seeing* composition, but **never take text measurements from it** — measure from the plugin
(`ea.measureText`) or from the formula above. This is how a diagram can pass a render-based
check and still arrive with text 30 % too wide.

**2. `fontFamily` does not change the arithmetic.** In the plugin context, families 1, 2 and 3
all measured 87.9px per 10 `M`s at fs15. So "use family 2, it's narrower" is not a fix for
overflow — shorten the text, raise the container, or split the line.

## Sizing rules that keep you out of trouble

- Declared `width` ≥ computed width, `height` ≥ `1.25 × fs × lines`. (The plugin sets
  `autoResize: true` and re-derives both from the text, so a *narrower* declared width mostly
  just gets grown — but a narrower **`width` on a centered element moves its center**, and
  hand-tuned geometry should not depend on the app silently fixing it.)
- Containers: text width + **8px padding per side** (code blocks: 16px, monospace content is
  dense).
- **A centered label must fit the gap it is centered in.** Sequence-diagram labels centered
  between two lifelines must be *narrower* than the gap, or they will be struck through by the
  lifelines. Check `label_width <= gap - 2×clearance` with clearance ≥ 12px.
- Keep ≥ 12px vertical gap between stacked text blocks, ≥ 24px between sections.
- Keep ≥ 6px clearance between a line/arrow path and any text box; route with waypoints
  instead of crossing.
