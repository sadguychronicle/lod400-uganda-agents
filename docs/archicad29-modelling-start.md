# Archicad 29 — modelling started via Tapir (2026-12-15)

## Live state (verified)
- Archicad **29 build 3000 INT** running (`D:\drone\SOFTWARE INSTALLS\ARCHICAD\Archicad.exe`, Untitled empty file at start)
- Tapir JSON API live on 127.0.0.1:19723 (`API.GetProductInfo` → version 29/3000; `API.GetAllElements` schema-validates)
- VS Code workspace = `D:\DETAILS LAB`; no Archicad/Tapir commands in VS Code itself (0 matches) — VS Code is the script editor/terminal, Tapir HTTP is the bridge (same pattern as mythos_villa_mk1.py)

## Created in the empty AC29 file (script: research/archicad29_stabex_start.py)
11 elements, GUIDs returned + GetAllElements count verified:
- Slab LOUNGE 52×14 m (x40–92, y74–88) — 220B7039-253A-4375-9654-6BBA3C491AE9
- Slab SERVICE 16×16 m (x6–22, y68–84) — 523996D2-5D22-404B-960D-095424F51A92
- Columns ×5 at island line y=38 m, x=18/30/42/54/66 (Tapir CreateColumns; defaults for profile/height until set via SetDetailsOfElements) — A0A72131…, 24645EAA…, 3283D3AA…, 06A02E02…, BF4FCAA4…
- Zones ×4: WC Prayer GF-04 (x40–48), CB Mart GF-01 (48–68), Sta Cafe GF-02 (68–82), Sta Xpress GF-03 (82–92)

## Schemas learned (AC29 Tapir, from local source ElementCreationCommands.cpp)
- CreateSlabs: `{"slabsData":[{"level":0.0,"polygonCoordinates":[{"x":..,"y":..}]}]}` — additionalProperties:false (no floorInd/thickness/coords fields; mythos script schema is outdated for AC29)
- CreateColumns: `{"columnsData":[{"coordinates":{"x":..,"y":..,"z":..}}]}`
- CreateZones: `{"zonesData":[{"name","numberStr","floorIndex"?,"geometry":{"polygonCoordinates":[...]}}]}`
- Registered Tapir creation commands (AC29): Columns, Slabs, Zones, Polylines, Objects, Meshes, Labels — **no Walls/Beams**. Official `API.CreateElements`/`API.CreateElement` → Command not found (2002) on this wrapper.
- Read/QA commands available: GetAllElements, GetElementsByType, GetDetails/SetDetails, Get3DBoundingBoxes, GetCollisions, Highlight, Move/Delete, Get/Set Classifications, Get/Set PropertyValues, issues/BCF (CreateIssue, ExportIssuesToBCF…), PublishPublisherSet, FitInWindow, GetElementPreviewImage.

## Wall gap + routes forward
Walls cannot yet be created programmatically on AC29 via Tapir (no CreateWalls). Options in priority order:
1. **GH–Archicad Live Connection** (official; AC27 here/version-matrix differs — AC29 needs AC29 GH-AC build, web current build 4000 for AC30) — parametric walls/beams from GH.
2. **AC29 official JSON API direct** — find correct AC29 command names (Tapir wrapper may only expose subset; Graphisoft AC29 API docs to verify).
3. Meshes/Polylines interim (massing only — never LOD400 substitutes).
Until walls exist: slabs+columns+zones are the LOD200↔300 architectural skeleton; IFC exchange to Tekla lane (bim-element-mapping) applies once walls land.

## MCP note (new-MCP sprawl, controlled)
Existing bridges already cover this stack — no new MCP created here: Tapir HTTP JSON (direct), local tapir_mcp_server.py (12 read/QA tools, port 19723, for MCP clients), MCP4Rhino (Rhino 8). Reuse before creating.
VS Code use: script opened in editor via vscode-pipe; re-runs from VS Code terminal (`python <script>`) — WARNING: script is create-only, re-running duplicates slabs/columns/zones. Guard by GetAllElements count check before re-run.
