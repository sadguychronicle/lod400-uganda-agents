---
name: LOD 400 ArchiCAD lane
description: Use when ArchiCAD is the architectural authoring tool in a LOD 400 project — Tapir JSON/MCP inspection, GH–Archicad Live Connection, and IFC+BCF exchange with Tekla. Installed here: Archicad 27 + Tapir AC27 add-on.
---

# ArchiCAD lane (G1–G3 architecture, QA support at G5)

Mapping source of truth: `docs/lod400-workfloor/foundation/bim-element-mapping.md` (ArchiCAD element → IFC → GH–Tekla component → LOD 400 data). Read it before modelling.

## Routes (verify live versions/ports every session — never from memory)
1. **Tapir Add-On (AC27 installed here; AC29 .apx also on disk):** registers JSON commands beyond Graphisoft's official set via `API.ExecuteAddOnCommand` (namespace `TapirCommand`). Install: Options > Add-On Manager > Edit List > Add.
2. **Tapir MCP server (local, port 19723):** 12 tools — ping_archicad, get_project_info, get_all_stories, get_elements_by_type, get_element_details, get_selected_elements, highlight/clear_highlights, count_elements_by_type, get_zones, get_layers, find_non_orthogonal_walls. Use for inspection/QA (zones vs areas, orthogonality), not fabrication authoring.
3. **Grasshopper–Archicad Live Connection (official):** bi-directional native elements from GH; V2+ Deconstruct uses BIM model as backbone. Version matrix matters (AC27 here; web current = AC30/build 4000 for Rhino 7/8/9) — pin per project BEP.
4. **IFC exchange to Tekla:** "Tekla Structures Export" translator + filters (visibility/selection/story/Structural Function), Publisher sets; import in Tekla as protected reference, convert to native or rebuild via GH. Return: default Tekla translator → locked layers; **All elements** filter on import (no Load-Bearing property in Tekla export). Change detection both ways; **BCF for issues** (native in both).

## Rules
- Load-bearing classification/layers/materials set in Archicad *before* IFC export — filters depend on it.
- Zones/spaces QA only (Tapir get_zones); never generate fabrication parts from zones.
- Every exchanged element carries PartID mapping (ARCH-IFC lane in register) read back after conversion.
- Start Edition is incompatible with GH-AC Live Connection — check edition before promising that route.
