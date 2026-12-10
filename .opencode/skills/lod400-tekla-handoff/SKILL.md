---
name: LOD 400 Tekla handoff
description: Use when handing Rhino/Grasshopper work to Tekla Structures for fabrication modelling, drawings, DSTV NC export, or IDEA StatiCa checks — covers live-link setup, PartID survival, and read-back gates.
---

# Tekla handoff (G4–G6)

Sources: Trimble Grasshopper-Tekla Live Link help; DSTV/NC docs (2025, upd. 2026); Tekla Open API 2025/2026. Distilled AEC templates (Tekla C#, IDEA IOM XML, Karamba) in `D:\drone\AGENT\aec-computational-design-rhino-gh-tekla-ideastatica-SKILL.md` — verify every API name against the live installed version before use.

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
