---
name: Rhino MCP operations
description: Use before connecting to Rhino, reading document units or tolerance, editing layers or geometry, running scripts, or exporting. Includes undo-safe edits, screenshot verification, and error handling.
---

# Rhino MCP operations

## Preconditions

1. Confirm Rhino 8 is running and the MCP bridge reports `127.0.0.1:1999` (or the port shown by `mcpstatus`).
2. Confirm the Rhino MCP tools are in the current tool catalog. Do not assume tool names.
3. Read document units, absolute/relative tolerances, and active document path before measuring or creating geometry.
4. Use a copy or clearly named work file. Never overwrite the user's source document without explicit approval.

## Safe edit sequence

1. State the intended change and required object IDs/layers.
2. Snapshot the current document state, including selected objects and undo index if exposed.
3. Make the smallest change.
4. Read back object IDs, object types, bounding boxes, areas, and layer names.
5. Take a viewport screenshot or capture named views. Check that geometry is visible, correctly oriented, and within the intended envelope.
6. If verification fails, undo once, read back the state, and report the failure before retrying.

## Layers and attributes

- Create or verify the layer path before baking.
- Use stable project layers: `00_Guide`, `01_Concept`, `02_Surface`, `03_Ribs`, `04_Panels`, `05_Connections`, `06_Fab`, `90_Verify`.
- Set color per purpose, but keep IDs in object names/user text.
- Do not move unrelated geometry between layers.

## Script safety

- Prefer read-only commands first.
- Never execute code that closes Rhino, deletes the document, purges the document, or writes outside the approved project directories.
- Validate input types and nulls before conversion.
- Wrap modifications in a try/catch or equivalent; on error, undo and return the exact exception.
- Keep units explicit: create and measure in mm; convert to m only for reporting.
- Prefer RhinoCommon APIs over screen macros when exact geometry is required.

## Verification after every geometry change

Record: document units, tolerance, object count before/after, bounding-box min/max in mm, and a screenshot reference. Compare against the latest gate criteria in `state.json`. Do not advance the gate if any check fails.

## Error handling

- Connection refused: ask the user to run `mcpstart`/`mcpstatus`; do not repeatedly poll.
- Tool not found: rediscover the catalog; do not guess another tool.
- Grasshopper solution warning/error: capture component names and messages, stop, and report.
- Ambiguous selection: request explicit object IDs rather than guessing.
