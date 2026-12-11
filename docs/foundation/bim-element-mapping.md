# BIM element mapping — ArchiCAD ↔ IFC ↔ Grasshopper–Tekla ↔ LOD 400 data

> Learned from live inventories (MCP4Rhino on Rhino 8, 2026-12-11: 196 Tekla
> components found, 144 live) + local ArchiCAD 27/Tapir assets + Graphisoft/Trimble
> exchange docs. Component names below are **live-verified in this Rhino**, not from memory.
> `supported=false` caveat applies to all: verify each used component by solve + read-back.

## 1. Element mapping table (use per project; extend rows at G0, never invent components)

| ArchiCAD element | IFC class | GH–Tekla create component (live-verified) | Tekla object | LOD 400 alphanumeric that must travel with it |
|---|---|---|---|---|
| Wall (concrete/load-bearing) | IfcWall / IfcWallStandardCase | **Panel** (Concrete) | Concrete panel (wall) | PartID, thickness, concrete grade, reinforcement ref (Rebar Set ID), tolerance, finish |
| Wall (steel framing) | IfcWall + IfcMember parts | **Plate**, **Beam/Column** (Steel) | Contour plates/beams | PartID, profile, grade S355…, plate thickness, bolt/weld spec |
| Slab | IfcSlab | **Slab**, **Lofted Slab** (Concrete); **Plate** (steel) | Slab / contour plate | PartID, thickness, level, rebar set refs, pour/phase |
| Column | IfcColumn | **Column** (Steel + Concrete variants exist) | Beam-type column | PartID, profile/section, base plate + anchors (→Bolt/Component), numbering |
| Beam | IfcBeam / IfcMember | **Beam**, **Beam 2Pt**, **Extrude Beams** | Steel/concrete beam | PartID, profile, length (developed), connection refs both ends |
| Curtain wall / facade system | IfcCurtainWall + panels | **Plate**, **Bent Plate**, **Lofted Plate** + **Bolt** groups; system joints via **Component** | Plates as panels + bolt groups | Panel PartIDs (grouped by Assembly), gasket/joint refs, fixing spec, tolerance/gap per joint |
| Roof (steel) | IfcRoof | **Lofted Plate**, **Bent Plate** | Bent/lofted plates | PartID, developed dims (unroll-critical), fold lines, splice positions |
| Stair (fabricated steel) | IfcStair / IfcStairFlight | ⚠️ **No native stair component in live inventory** — compose from **Plate** (treads/landings) + **Beam** (stringers) + **Bolt/Weld**; flag as composed assembly, never pretend native | Assembly of plates/beams | Assembly PartID + child PartIDs, riser/going (design refs), connection spec, anti-slip finish |
| Footing / foundation | IfcFooting | **Pad Footing**, **Strip Footing** (Concrete) | Pad/strip footing | PartID, dimensions, rebar refs, anchor bolt pattern (→Bolt) |
| Reinforcement (in Archicad usually invisible/indicative) | IfcReinforcingBar / IfcReinforcingMesh / (set) | **Rebar Set** + **End Detail**/**Splitter**/**Property Modifier**, **Rebar Group**, **Single Bar**; attributes: Surface/Guideline/End Detail/Splitter/Cranking/Lapping | Rebar sets/groups | Set ID, bar Ø/grade, cover (Surface objects), lap/splice refs |
| Connections (no Archicad element) | IfcFastener / weld entities (limited) | **Bolt** + Bolt/BoltGroup/BoltHole Attributes + Bolt Position; **Weld** + Weld/Common/Tail Attributes; catalogue connections/details via **Component** (+Plugin Input for complex plugins) | Bolt groups, welds, connection components | JointType, fastener/weld spec+size, edge distances, access, tolerance stack — the LOD 400 core |
| Assemblies / cast units | IfcElementAssembly (partial) | **Assembly** (Steel), **Cast Unit** (Concrete), **Add to Assembly**; Numbering Attributes | Tekla assembly/cast unit | AssemblyPos, numbering prefix/start, main-part ref, UDA set |
| Zones / spaces | IfcSpace | — (no Tekla object) | — | Area/occupancy data stays architectural; QA via Tapir `get_zones`; never fabricate from a zone |
| Grids / levels / stories | IfcGrid / IfcBuildingStorey | **Grid** (+ Plane input), **Create Base Point/Set Base Point**, **Phase Catalog/Set Phase** | Grids, base points, phases | Shared origin/grid/levels agreement recorded at G3 (both models) |

Params to reference back (Tekla→GH): Beam, Plate, Component, Model Object, Rebar, Tekla Point/Line/Polyline/Face, Constr. Point/Line/Arc/Circle/Plane/Polycurve, Get Object By Guid, Tekla Object Pipeline (filter/box/query).
Extract to verify: Deconstruct Beam/Plate/Component/Assembly/Item, Expand Object/Part Attributes/Position/Numbering/UDAs, Get Property (report vs UDA), Get All UDAs, Get Father/Children, Profile Contour, Convert to Brep/Mesh, Tekla Bounding Box.
Modify ⚠️ (permanent, no GH memory): Modify Beam/Bent Plate/Lofted Plate/Plate/Item/Rebar Group/Single Bar/Bolt, Set Attributes/Set UDAs/Set Phase.
Edit booleans: Attach to Part (GUID lost!), Fitting, Part Cut, Plane Cut, Chamfer Corner/Edge, Split Beam, Surface, Surface Treatment.
Catalogues/attributes (52): Profile/Material/Bolt/Component/Property/Reinforcement/Shape/Phase Catalogs; Part/Position/Numbering/Deforming Attributes; Bolt* / Weld* / Rebar* attribute bundles; Create Profile/Shape, Multi-Section Profile, Construct UDA, Calculate Rotation, Auto Value List.

## 2. Exchange routes (choose per hop at G0; record the mapping table in PartID register)

1. **ArchiCAD → Tekla (file):** IFC2x3/IFC4 export with "Tekla Structures Export" translator (filter visibility/selection/story/Structural Function; Publisher sets) → Tekla **protected reference model** → Convert IFC→native **or** rebuild parametrically via GH curves/profiles (preferred for LOD 400 authorship). Import filters: *All elements* (Tekla export lacks Load-Bearing property).
2. **Grasshopper → Tekla (live):** GH–Tekla Link components above; background running by default; Bake to Tekla cuts link (keeps shape name variant exists); open Tekla model before GH; Rhino units drive geometry (mm here).
3. **Tekla → ArchiCAD (file):** IFC export → Archicad default Tekla translator → locked "Tekla"-suffixed layers (reference concept); material mapping by name, unrecognized → default material (flag it). Change detection both ways (Tekla Change Manager; Archicad Detect IFC Model Changes + Mark-Up, merge differences only).
4. **Issues:** BCF native in both ArchiCAD and Tekla — the coordination channel for clashes/changes (never email/annotations-in-screenshots as system of record).
5. **QA automation:** Tapir MCP (12 tools: project/stories/elements/zones/layers/non-orthogonal-wall finder) on the Archicad side; MCP4Rhino inventory/describe on the GH side; TeklaMCPServer (UDAs/properties/weight) on the Tekla side. GH–Archicad Live Connection (official, bi-directional, Deconstruct in V2/V30) is the parametric-editing route when work starts in GH — verify version matrix (AC27 here + Tapir AC27 ready; GH-AC 30 build 4000 current on web).

## 3. Scheme rules added by this learning
- Every LOD 400 PartID must name its **source lane**: `ARCH-IFC` (converted), `GH-LIVE` (authored in GH→Tekla), or `TEKLA-NATIVE` — different verification per lane.
- Stairs and system joints are **composed assemblies** until/unless a native component is live-verified — composed ≠ second-class, but must be modelled as Assembly with child PartIDs.
- Zones/spaces never generate fabrication parts; they QA areas against the model (Tapir) at G3.
- Obsolete components (52 live-inventory restricted) are banned by name pattern `*OBSOLETE*` — use live twins.
