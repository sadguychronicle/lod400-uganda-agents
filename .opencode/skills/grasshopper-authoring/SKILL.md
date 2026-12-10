---
name: Grasshopper authoring
description: Use when creating, editing, naming, wiring, grouping, solving, or baking Grasshopper components through Rhino MCP. Covers sliders, parameterization, bake layers, and definition verification.
---

# Grasshopper authoring

## Inventory before authoring

1. Use the connected Rhino MCP catalog to discover the exact Grasshopper tool names.
2. For a new component, search the component library first; inspect its category, description, inputs, and outputs before placing it.
3. Record exact component names in `plugin-inventory` results or the design log. Never rely on remembered names.
4. Confirm whether the target is Grasshopper 1 or Grasshopper 2 before building.

## Definition structure

- Create a new document for each gate unless the user approves reuse.
- Group inputs, guides, form generation, rationalisation, detailing, verification, and outputs.
- Name groups `G1_Parametric_Driver`, `G2_Form_Generation`, `G3_Rationalisation`, `G4_Fabrication_Decision`, `G5_LOD400`, `G6_Outputs`.
- Name components by function, not by component type: `IN_Height_mm`, `OUT_BBox_mm`, `CHK_Envelope`.
- Add short text notes with gate, units, and assumptions; no decorative filler.
- Keep wires visible and avoid crossing groups where practical.

## Parameters and sliders

- Use sliders or named number inputs for all design drivers.
- Slider naming: `SLD_<Purpose>_<Unit>` or `IN_<Purpose>_<Unit>` when unitless.
- Set explicit ranges:
  - Height: 18000–22000 mm, initial 20000 mm.
  - Width: 23000–27000 mm, initial 25000 mm.
  - Depth minimum: 14000–16000 mm, initial 15000 mm.
  - Depth maximum: 15000–21000 mm, initial 19000 mm.
  - Panel density: integer 1–100, initial value only after concept approval.
- Never hard-code design dimensions inside components. Feed all values from `G1_Parametric_Driver`.
- Convert mm to m only in display panels, with units in the label.

## Wiring and solving

- Wire only after checking input/output compatibility.
- Insert Panels to capture output structure where useful.
- Run the solution after each logical group.
- Read warnings/errors back and fix before continuing.
- Use batch graph construction only after the graph pattern is approved; otherwise build incrementally.

## Bake rules

1. Bake from an explicit `OUT_*` component, never from preview geometry.
2. Set target layer, object name, and user text before bake.
3. Object name format: `<Gate>_<Assembly>_<Part>_<ID>`, for example `G3_PNL_PNL-001`.
4. Set user text: `PartID`, `Material`, `Thickness_mm`, `Tolerance_mm`, `JointType`, `AssemblyPos`, `SourceComponent`.
5. Bake only the layer and object type required by the gate.
6. Read back baked IDs, layers, object types, and bounding boxes; then screenshot.
