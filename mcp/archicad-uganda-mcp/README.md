# archicad-uganda-mcp — our Archicad MCP server

Re-engineered from the local Tapir source schemas (ElementCreationCommands.cpp, AC29)
and the MYTHOS tapir_mcp_server.py protocol pattern. Zero dependencies (stdlib only),
stdio JSON-RPC MCP. Bridge: Archicad JSON API + Tapir add-on commands over
`http://127.0.0.1:19723` (Archicad 29 + Tapir add-on must be running).

## Tools (13)
Read: `ping_archicad`, `get_project_info`, `get_stories`, `list_elements`, `get_details`,
`get_bounding_boxes`, `count_by_type`, `fit_window`, `get_preview_image` (saves PNG to path)
Write (require `confirm=true`): `create_slabs`, `create_columns`, `create_zones`, `create_polylines`
— friendly point/polygon args; AC29 Tapir schemas underneath (`slabsData.level+polygonCoordinates`,
`columnsData.coordinates`, `zonesData.name+numberStr+geometry.polygonCoordinates`, `polylinesData.coordinates`).

## Safety
- Writes refuse without `confirm=true`
- Re-running creates duplicates (create-only API) — check `list_elements`/`count_by_type` first
- No save tool by design (project saving stays a human action in Archicad UI)

## Known gap
Walls/beams cannot be created on AC29 via Tapir (no CreateWalls; official `API.CreateElements`
not found on the AC29 wrapper — verified live). Routes: GH–Archicad Live Connection
(version-matched) or AC29 native API names TBD. Columns here are template defaults
(300×300, height-to-next-story) until set via SetDetailsOfElements/GUI.

## Config
OpenCode (already registered in `~/.config/opencode/opencode.jsonc` as `archicad-uganda`):
```jsonc
"archicad-uganda": {
  "type": "local",
  "command": ["C:\\Python314\\python.exe", "D:\\DETAILS LAB\\mcp\\archicad-uganda-mcp\\server.py"],
  "enabled": true, "environment": {}, "timeout": 60000
}
```
Claude Desktop (`claude_desktop_config.json` mcpServers):
```json
{"archicad-uganda": {"command": "C:\\Python314\\python.exe", "args": ["D:\\DETAILS LAB\\mcp\\archicad-uganda-mcp\\server.py"]}}
```
Tested 2026-12-15: stdio handshake, tools/list (13), ping (AC29 build 3000), list/count/details/fit, confirm-guard refusal. Registered live in OpenCode (hot-loaded, no restart needed here).
