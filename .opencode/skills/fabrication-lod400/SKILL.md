---
name: Fabrication LOD 400
description: Use when rationalising, detailing, unrolling, nesting, or exporting the monument for fabrication. Provides the LOD 400 gate checklist, part IDs, tolerances, BOM, and export requirements.
---

# Fabrication LOD 400

## Gate criteria

Every fabricated part must have:

- Unique stable `PartID`
- Material grade and specification reference
- Thickness or section dimensions
- Plan dimensions / unfolded dimensions
- Fabrication tolerance and assembly gap
- Joint/connection type and fastener or weld specification
- Parent assembly and assembly position
- Finish/coating
- Weight estimate with calculation basis
- Source geometry and source component ID
- Drawing/export reference

No placeholder, preview, or conceptual geometry may appear in fabrication outputs.

## Detailing checks

- Primary ribs/panels, secondary frame, base plates, anchors, and connection hardware are all modelled.
- Connection zones show plate thickness, bolt/weld/slot geometry, clearances, and access where required.
- Tolerances and gaps are explicit parameters, not implicit mesh offsets.
- Lifting points, temporary bracing, transport module boundaries, and site assembly sequence are identified.
- Support frame, foundation interface, and anchor zones are modelled but marked `requires engineer sign-off`.

## Unrolling and nesting

1. Inventory an available unroll/unfold tool before use.
2. Confirm each developed part retains area, perimeter, hole positions, and edge lengths within the stated tolerance.
3. Report developed area versus 3D surface area.
4. Nest only after part IDs and grain/direction rules are approved.
5. Report sheet size, sheet count, utilisation percentage, scrap, and kerf allowance.
6. Keep identical parts grouped where repetition is intended.

## Tolerances register

Store every tolerance as a named value with unit, source, confidence, and confirming party. Initial candidates to be confirmed, not assumed:

| ID | Parameter | Initial value | Status |
|---|---|---|---|
| TOL-FAB-01 | General plate cutting | TBD | requires fabricator sign-off |
| TOL-FAB-02 | Hole position | TBD | requires fabricator sign-off |
| TOL-ASM-01 | Panel-to-panel assembly gap | TBD | requires engineer sign-off |
| TOL-SIT-01 | Foundation interface | TBD | requires engineer sign-off |

## BOM schema

`PartID, Description, Material, Grade, Section_mm, Qty, Unit_Area_m2, Unit_Weight_kg, Total_Weight_kg, JointType, AssemblyPos, Tolerance_mm, Finish, DrawingRef, AssumptionID`

Weights use declared density and document the formula. Estimated weights are not verified weights.

## Export package

Provide, when the chosen fabrication route is approved:

- Native Rhino `.3dm`
- Native `.gh`/`.ghx` definition with referenced inputs
- Unrolled/nested `.3dm`
- DXF per fabrication layer/unit with a clear naming convention
- CSV BOM
- PDF-labelled drawings or Rhino layouts
- Assembly sequence document
- Assumptions register and unresolved risks

Before export, confirm Rhino document units are mm, layers are separated, IDs survive export, and a read-back test proves geometry was not scaled.
