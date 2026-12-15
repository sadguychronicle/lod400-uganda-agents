# Our Archicad MCP — built & registered (2026-12-15)

Server: `D:\DETAILS LAB\mcp\archicad-uganda-mcp\server.py` (stdlib-only stdio MCP, name `archicad-uganda` v1.0.0).
Re-engineered from: local Tapir AC source schemas (ElementCreationCommands.cpp: CreateSlabs/CreateColumns/CreateZones/CreatePolylines input schemas; AddOnMain registrations) + MYTHOS tapir_mcp_server.py protocol pattern (echo protocolVersion) + live probes (API.GetProductInfo/GetAllElements/Get3DBoundingBoxes work; API.CreateElements/CreateElement not found on AC29 wrapper).

13 tools: read — ping_archicad, get_project_info, get_stories, list_elements, get_details, get_bounding_boxes, count_by_type, fit_window, get_preview_image; write (confirm=true) — create_slabs, create_columns, create_zones, create_polylines.

Verified: (1) standalone stdio test harness (initialize/tools/list/ping/list/count/details/confirm-refusal/fit — all pass, zero writes during test); (2) registered in `~/.config/opencode/opencode.jsonc` (backup .bak-2026-12-15) — hot-loaded, native catalog calls ping (AC29 b3000) + count_by_type {Slab:2, Column:5, Zone:4, Wall:0} ✓. No restart was needed in this session; other clients should restart after config edit.

Why ours vs existing tapir_mcp_server.py: that server is read/QA-only (12 tools, no creates, no bboxes/previews/fit, wall-angle finder). Ours adds the AC29-correct creation schemas + dimensions/previews + confirm guards, in this repo's conventions. It does NOT replace Tapir (still the transport) or Archicad native MCP (AC30+/subscription, future lane).

Gap unchanged: no wall/beam creation path on AC29 Tapir — GH–Archicad Live Connection (version-matched) is the wall route; see archicad29-modelling-start.md.
