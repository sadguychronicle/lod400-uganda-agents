---
name: LOD 400 Tekla handoff
description: Use when handing Rhino/Grasshopper work to Tekla Structures for fabrication modelling, drawings, DSTV NC export, or IDEA StatiCa checks — covers live-link setup, PartID survival, and read-back gates.
---

# Tekla handoff (G4–G6)

Sources: Trimble Grasshopper-Tekla Live Link help; DSTV/NC docs (2025, upd. 2026); Tekla Open API 2025/2026. Distilled AEC templates (Tekla C#, IDEA IOM XML, Karamba) in `D:\drone\AGENT\aec-computational-design-rhino-gh-tekla-ideastatica-SKILL.md` — verify every API name against the live installed version before use.

## Live-verified inventory (MCP4Rhino on Rhino 8, 2026-12-11)
- Grasshopper–Tekla Link **2026.1.22.1** installed+authorized in Rhino 8's GH library: **196** components found by search, **144 live** (Params 20, Steel 14, Concrete 21, Edit 33, Modify 12, Extract 36, Attributes 52…), **52 obsolete/restricted — banned** (use live twins). Full one-by-one ports: `docs/lod400-workfloor/research/mcp4rhino-tekla-inventory.md`.
- All records `supported=false` (available, not verified): describe ports live, solve small, read back — before LOD 400 reliance.
- Element→component mapping + ArchiCAD lanes: `docs/lod400-workfloor/foundation/bim-element-mapping.md`. Core ports verified: Beam(Curve/Profile/Attributes/Position/Numbering/Deforming→Beam), Plate(Boundary/…/Orient→Plate), Bolt(Main/Secondary/Curve+Bolt/Group/Hole+Position→Bolt), Assembly(Objects/Main/Name/Prefix/StartNr/UDA→Assembly).
- Access note: if `opencode mcp list` shows mcp4rhino failed (startup probe raced Rhino launch), call it directly over HTTP `127.0.0.1:4010/mcp` (stateless JSON-RPC works; tools/list = 163).

## Setup proof (once per machine/version, record in project log)
1. Version-matched Grasshopper-Tekla link from Tekla Warehouse (Rhino+Tekla closed during install).
2. Rhino 8/9: `_SetDotNetRuntime` → NETFramework, restart (Tekla API calls fail on .NET 8 clients).
3. Open Tekla model *before* GH; run shipped example `.gh`; confirm objects appear in Tekla. Only then project work.
4. Note: GH *Modify* components are permanent (no memory) — undo lives in Tekla only. Prefer create/readback cycles.

## Per-part survival checks (every hop: GH → Tekla → drawing/DSTV → IDEA)
- PartID/GUID, profile/section, material grade, length, hole positions read back in receiving system.
- Curved beams → polybeams (DSTV cannot export curves). No shortening on saw/angle-cut members.
- Fix pop-mark/contour-mark settings **before** numbering & drawings (they affect numbering).
- Pre-export: zero-weight parts report, solid-error check, duplicate-bolt tolerance (`XS_BOLT_DUPLICATE_TOLERANCE`).
- IDEA StatiCa via IOM/Checkbot: results are design checks for engineer sign-off, never certification.
- Export read-back: units mm, IDs survive, no scaling — prove by re-import/measure one part.
