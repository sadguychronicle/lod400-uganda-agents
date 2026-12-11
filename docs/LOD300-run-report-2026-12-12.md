# LOD 300 run report — Stabex Hub (2026-12-11/12, ~30 min, MCP4Rhino/Rhino 8)

## Deliverable
`docs/stabex-energy-hub-100x100/Stabex_Hub_LOD300_100x100.3dm` (143,716 bytes, saved by build script) + `view_LOD300_top.png` capture. Built by Rhino Python script (`build_lod300_v2.py`, per-step log `lod300-build-log.json`) executed in Rhino 8 via MCP4Rhino — because the live UI doc kept switching (Stabex ↔ Untitled) during the run, the build targeted a fresh LOD300 file instead of disturbing the user's active document. Original LOD100 file untouched.

## What was built (26 LOD300 objects, all PartID-tagged)
- **Site/roads:** SITE-100x100 plane, ROAD-SOUTH + ROAD-EAST planes (STX-SITE/RD)
- **Forecourt:** slab 58×40 m ×150 mm (STX-FC-001)
- **Pump islands ×8:** 8.0×1.2 m ×450 mm, rows y=34/42 m, centres x=24/36/48/60 m (STX-PMP-R1/R2-C1..C4)
- **Canopy columns ×5 IN LINE WITH ISLANDS:** 600×600 box columns at **y=38 m midline, x=18/30/42/54/66 m** — i.e. on island centreline gaps between island pairs, never in drive lanes (STX-STR-001..005, steel-box600)
- **Canopy beam** along column line z=5.8 m (STX-STR-006)
- **Wave canopy:** triangulated mesh surface 58×40 m, z≈5.5–7.9 m wave (STX-CN-001, IfcRoof) — mesh stand-in for loft; panelisation next gate
- **Building:** lounge block 52×14×4 m (STX-BLD-001); **Service bays** 16×16×4.5 m (STX-SVC-001)
- **Drive system:** loop spline (entry x15 → lane y12 → x76 → y60 → exit x57), tanker route (east→rear yard), service link to bays (UPG-DRV-001..003) — carried from earlier upgrade layer

## Honest limitations (not LOD 400, not yet permit-ready)
- Columns are square boxes (CHS cylinders failed API; boxes are Tekla-prep placeholders, sockets/plates next)
- Canopy is a mesh, not a ruled loft/panelised surface (CreateFromLoft overload failed in IronPython; mesh proves form+clearance only)
- No swept-path analysis, drainage/separator, UST engineering, dimensioning or clash run yet — LOD300 *proper* per project roadmap still needs: dimensioned setbacks, tank/pump engineering (US EAS 977), canopy node/panel logic from GH, IFC4 export, GH canopy Shell recovery (Ant UI F5/QA panel)
- Build ran in the then-active empty doc and SaveAs'd to the LOD300 filename — user's Untitled/Stabex working docs were not overwritten (verified timestamps)

## Next gate steps (LOD300→350)
1. GH: recover canopy Shell (UI recompute + QA panel), then Diamond Panels branch in UI (MCP cannot add nodes there)
2. Replace box columns with CHS+base plates via GH-Tekla components (live inventory), beams via Beam component
3. Swept paths (tanker 16.5 m template) + dimensioned setbacks in Rhino
4. IFC4 export with full PartID/IfcClass user text; clash check vs drive loop
