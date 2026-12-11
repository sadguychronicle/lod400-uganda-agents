# Pilot: Stabex Energy Hub 100×100 — the futuristic mixed-use proving ground

> Canonical pilot for this workfloor (replaces generic house concepts).
> Live model: `docs/stabex-energy-hub-100x100/Stabex_Hub_LOD100_100x100.3dm` (Rhino 8, mm, 106 objects, 20 layers) + `Stabex_Hub_Parametric.gh` (17 nodes, 0 errors) + IFC2x3 + brief/state docs in that folder. Verified 2026-12-11 via MCP4Rhino.

## What it is
100×100 m T-junction site, Uganda. Zaha-language wave canopy (40×20 m @ 5.4–7.4 m) flowing into a sculpted building roof (52×14 m), Stabex brand (Red #CF1520 / Navy #1E246F), one-way loop circulation with separate entry/exit, 6 pump islands, CB Mart, Sta Cafe & Lounge, Sta Xpress kitchen, kids play, service bays ×2 (oil/tyres/inspection — the drive-through workshop), car wash/vacuum/air-water, LPG centre, parking (cars/trucks/staff/boda shade), underground tanks, prayer/WC/baby-change. Layers: 01_SITE 02_ROADS 03_FORECOURT 04_CANOPY 05_BUILDING(::CB_MART/CAFE/XPRESS/WC/SERVICE) 06_PARKING 07_GREEN 08_LPG 09_TANKS_UG 10_SIGNAGE 11_KIDS 12_STRUCTURE_TEKLAPREP 90_TEXT.

## GH parametric (walked node-by-node 2026-12-11, 17 nodes, 0 errors)
Sliders: islandCount, islandSpacing_mm, islandRowY_mm, bayCount, baySpacing_mm → two chains (islandSeries/islandVec/islandRect/upA/islandExtrude/islandsMove; baySeries/bayVec/bayRect/upB/bayExtrude/baysMove). Verified drive-test in project state: islands 3→4→3, bays 12.

## Gates ahead (from project state/brief — not yet done)
- LOD200: swept paths (car/boda/truck/tanker), dimensioned setbacks, UST engineering (US EAS 977), drainage/oil separator, fire points, accessible bays.
- Gate risks before permit design: SI 31/2022 Reg 8(1) 200 m junction→access survey, UNRA no-objection, NEMA/MEMD chain, geotech/groundwater.
- LOD300: Tekla-prep solids (STX-STR sequence on 12_STRUCTURE_TEKLAPREP exists), canopy node/panel logic from live GH–Tekla inventory (144 components), IFC4.
- LOD400: fabrication parts/connections/BOM/DSTV, clash + QTO. Identity contract already: `PartID | IfcClass | Material | LOD | Zone`.

## Tekla example learned alongside (377 nodes)
`GrasshopperTeklaLinkExample_2026.1.22.1.gh` walked node-by-node via MCP4Rhino: 377 nodes, 67 groups (Beams/Plates/Slabs/Columns/Grids/Cooling Tower…), every create family exercised (steel+concrete beams/columns/slabs, plates, bent/lofted, items, rebar sets/groups, bolts, welds, assemblies/cast units, components/plugins, filters/pipeline, deconstruct/expand read-backs, modify family). Full walk: `research/tekla-example-walkthrough.md`. This is the pattern book for Stabex LOD300→400.
