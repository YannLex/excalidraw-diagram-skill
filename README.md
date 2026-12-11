# Excalidraw Diagram Skill

A coding agent skill that generates beautiful and practical Excalidraw diagrams from natural language descriptions. Not just boxes-and-arrows - diagrams that **argue visually**.

This fork builds on [coleam00/excalidraw-diagram-skill](https://github.com/coleam00/excalidraw-diagram-skill), with intent-based diagram selection, detailed multi-frame maps, lossless content checks, and a companion narration skill.

Compatible with any coding agent that supports skills. For agents that read from `.claude/skills/` (like [Claude Code](https://docs.anthropic.com/en/docs/claude-code) and [OpenCode](https://github.com/nicepkg/OpenCode)), just drop it in and go.

## What Makes This Different

- **Choose the diagram from the question.** Flows, interactions, architecture, wireframes, and knowledge maps keep their own visual grammar. Fan-outs, timelines, and other patterns explain relationships where useful.
- **Detailed multi-frame maps.** A clear reading route connects to domain indexes, metric rooms, and production cases with semantic colors. Required source details stay on the canvas and can be checked with `audit_scene.py`.
- **Evidence artifacts.** As an example, technical diagrams include real code snippets and actual JSON payloads.
- **Built-in visual validation.** A Playwright-based render pipeline lets the agent see its own output, catch layout issues (overlapping text, misaligned arrows, unbalanced spacing), and fix them in a loop before delivering.
- **Numeric validation for agents without eyes.** `verify_geometry.py` audits text overlap, container overflow, struck-through labels, and declared-vs-actual text size from measured font metrics — the same fixes, found without a screenshot.
- **Obsidian delivery.** Native `.excalidraw.md` output (compressed-json + searchable Text Elements) with the id rules that keep the plugin from re-parsing the drawing into giant overlapping text blocks.
- **Brand-customizable.** All colors and brand styles live in a single file (`references/color-palette.md`). Swap it out and every diagram follows your palette.

## Installation

Clone or download this repo, then copy it into your project's `.claude/skills/` directory:

```bash
git clone https://github.com/YannLex/excalidraw-diagram-skill.git
cp -r excalidraw-diagram-skill .claude/skills/excalidraw-diagram
```

For Pi, install the drawing skill under `~/.agents/skills/excalidraw-diagram`. To also enable narration, install `companion-skills/diagram-transcript` as the sibling `~/.agents/skills/diagram-transcript`. The companion is a separate skill and is not loaded merely by installing the drawing skill.

## Setup

The skill includes a render pipeline that lets the agent visually validate its diagrams. There are two ways to set it up:

**Option A: Ask your coding agent (easiest)**

Just tell your agent: *"Set up the Excalidraw diagram skill renderer by following the instructions in SKILL.md."* It will run the commands for you.

**Option B: Manual**

```bash
cd .claude/skills/excalidraw-diagram/references
uv sync
uv run playwright install chromium
```

## Usage

Ask your coding agent to create a diagram:

> "Create an Excalidraw diagram showing how the AG-UI protocol streams events from an AI agent to a frontend UI"

The skill handles the rest — concept mapping, layout, JSON generation, rendering, and visual validation.

## Companion: Diagram Narration

[`companion-skills/diagram-transcript`](companion-skills/diagram-transcript/SKILL.md) turns an existing diagram into a spoken explanation. It supports audio-only scripts for people who cannot see the diagram, and screen-guided scripts with optional Frame/camera cues. Install that directory as a separate `diagram-transcript` skill alongside `excalidraw-diagram`; it keeps narration separate from drawing creation. It supports existing transcript files, source-grounded explanations, and explicit distinctions between public examples, proposed scenarios, and verified incidents.

For example: “Write a Chinese narration script for this knowledge map, with Frame zoom cues, and save it to my existing transcript note.”

## Customize Colors

Edit `references/color-palette.md` to match your brand. Everything else in the skill is universal design methodology.

## File Structure

```
excalidraw-diagram/
  SKILL.md                          # Design methodology + workflow
  references/
    color-palette.md                # Brand colors (edit this to customize)
    element-templates.md            # JSON templates for each element type
    json-schema.md                  # Excalidraw JSON format reference
    text-metrics.md                 # Measured font metrics + sizing rules
    obsidian-delivery.md            # Obsidian .excalidraw.md format, id rules, verification
    render_excalidraw.py            # Render .excalidraw to PNG
    render_template.html            # Browser template for rendering
    to_obsidian.py                  # .excalidraw -> Obsidian .excalidraw.md (id remap + verify)
    verify_geometry.py              # Geometric audit (overlap / overflow / struck text)
    pyproject.toml                  # Python dependencies (playwright)
```
