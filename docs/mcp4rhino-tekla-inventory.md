# MCP4Rhino component inventory — Grasshopper-Tekla Link (Rhino 8)

Live-dumped 2026-12-11 via MCP4Rhino 0.7.5 direct HTTP (127.0.0.1:4010) from the running Rhino 8 session.
Search `Tekla`: **196 components** · non-obsolete/authorized: **144** · obsolete/restricted: **52** · library: Grasshopper-Tekla Link 2026.1.22.1 · category: Tekla 2026.
`supported=false` on all records = MCP4Rhino 'available' level (installed+authorized, not compatibility-verified) — solve+read-back still required per component before LOD 400 reliance.

Counts by subcategory: Attributes=52, Extract=36, Edit=33, Concrete=21, Params=20, Steel=14, Modify=12, 99 Deprecated=6, Feedback=1, (none)=1

## Params (20)

### Beam
- Type: `GTLink.Types.TeklaBeamParam` · ID: `4e026456-b6d2-449d-b059-646039abc3a0` · authorized: **True** · obsolete: False · support: available
- Reference a beam, column, footing or panel from Tekla Structures into Grasshopper (right-click this component for the options to pick one or several objects in 
- Inputs: Beam(Beam,item)
- Outputs: Beam(Beam,item)

### Component
- Type: `GTLink.Types.TeklaComponentParam` · ID: `ecc1a8eb-b217-432a-974f-df1833990ba4` · authorized: **True** · obsolete: False · support: available
- Reference a component from Tekla Structures into Grasshopper (right-click this component for the options to pick one or several objects in Tekla Structures)
- Inputs: Component(Tekla Component,item)
- Outputs: Component(Tekla Component,item)

### Constr. Arc
- Type: `GTLink.Types.TeklaControlArcParam` · ID: `c042c8d3-1b59-4049-97af-c6a864f68639` · authorized: **True** · obsolete: False · support: available
- Reference a construction arc from Tekla Structures into Grasshopper (right-click this component for the options to pick one or several objects in Tekla Structur
- Inputs: Constr. Arc(Tekla Arc,item)
- Outputs: Constr. Arc(Tekla Arc,item)

### Constr. Circle
- Type: `GTLink.Types.TeklaControlCircleParam` · ID: `e47d8874-a6ec-47f1-a9f9-d942efbff042` · authorized: **True** · obsolete: False · support: available
- Reference a construction circle from Tekla Structures into Grasshopper (right-click this component for the options to pick one or several objects in Tekla Struc
- Inputs: Constr. Circle(Tekla Circle,item)
- Outputs: Constr. Circle(Tekla Circle,item)

### Constr. Line
- Type: `GTLink.Types.TeklaControlLineParam` · ID: `6456a82b-791f-43dd-be65-cd666c7baf2f` · authorized: **True** · obsolete: False · support: available
- Reference a construction line from Tekla Structures into Grasshopper (right-click this component for the options to pick one or several objects in Tekla Structu
- Inputs: Constr. Line(Tekla Line,item)
- Outputs: Constr. Line(Tekla Line,item)

### Constr. Plane
- Type: `GTLink.Types.TeklaControlPlaneParam` · ID: `e853c66d-20d8-4f11-b76d-1dfbf0994c3f` · authorized: **True** · obsolete: False · support: available
- Reference a construction plane from Tekla Structures into Grasshopper (right-click this component for the options to pick one or several objects in Tekla Struct
- Inputs: Constr. Plane(Tekla Plane,item)
- Outputs: Constr. Plane(Tekla Plane,item)

### Constr. Point
- Type: `GTLink.Types.TeklaControlPointParam` · ID: `32c0ed3d-ab54-4eb6-bc60-eb0ebd873996` · authorized: **True** · obsolete: False · support: available
- Reference a construction point from Tekla Structures into Grasshopper (right-click this component for the options to pick one or several objects in Tekla Struct
- Inputs: Constr. Point(Tekla Point,item)
- Outputs: Constr. Point(Tekla Point,item)

### Constr. Polycurve
- Type: `GTLink.Types.TeklaControlPolycurveParam` · ID: `82d1b4aa-de8d-4f6c-b6db-8b91ecdd25f9` · authorized: **True** · obsolete: False · support: available
- Reference a construction polycurve from Tekla Structures into Grasshopper (right-click this component for the options to pick one or several objects in Tekla St
- Inputs: Constr. Polycurve(Tekla Polycurve,item)
- Outputs: Constr. Polycurve(Tekla Polycurve,item)

### Get Object By Guid
- Type: `GTLink.Components.GetObjectByGuid` · ID: `80546827-7a7d-4466-a55f-5452b1453d07` · authorized: **True** · obsolete: False · support: available
- Get objects from the Tekla model based on their GUIDs.
- Inputs: Guid(Guid,list)
- Outputs: Tekla Object(Model Object,tree)

### Item
- Type: `GTLink.Types.TeklaItemParam` · ID: `488252f8-dda3-42ae-933c-53df3a03032d` · authorized: **True** · obsolete: False · support: available
- Reference an item from Tekla Structures into Grasshopper (right-click this component for the options to pick one or several objects in Tekla Structures)
- Inputs: Item(Item,item)
- Outputs: Item(Item,item)

### Model Object
- Type: `GTLink.Types.TeklaModelObjectParam` · ID: `d6ccabc3-d5d5-45ed-bd4d-f37da1d0388f` · authorized: **True** · obsolete: False · support: available
- Reference any model object from Tekla Structures into Grasshopper (right-click this component for the options to pick one or several objects in Tekla Structures
- Inputs: Model Object(Model Object,item)
- Outputs: Model Object(Model Object,item)

### Plate
- Type: `GTLink.Types.TeklaPlateParam` · ID: `09cd5b6b-86cd-41b5-80d5-741307d81f4c` · authorized: **True** · obsolete: False · support: available
- Reference a plate or a slab from Tekla Structures into Grasshopper (right-click this component for the options to pick one or several objects in Tekla Structure
- Inputs: Plate(Contour Plate,item)
- Outputs: Plate(Contour Plate,item)

### Rebar
- Type: `GTLink.Types.TeklaRebarParam` · ID: `9e36149e-d716-42ca-873b-a62995e35d49` · authorized: **True** · obsolete: False · support: available
- Reference reinforcement from Tekla Structures into Grasshopper (right-click this component for the options to pick one or several objects in Tekla Structures)
- Inputs: Rebar(Reinforcement,item)
- Outputs: Rebar(Reinforcement,item)

### Tekla Face
- Type: `GTLink.Types.TeklaFaceParam` · ID: `1158b378-686f-4d5a-84a7-3678aea13bed` · authorized: **True** · obsolete: False · support: available
- Set a face in Tekla Structures to be used in Grasshopper (right-click this component for the options to pick one or several faces in Tekla Structures).
- Inputs: Tekla Face(Tekla Face,item)
- Outputs: Tekla Face(Tekla Face,item)

### Tekla Line
- Type: `GTLink.Types.TeklaLineParam` · ID: `040167cd-a7ea-4604-83c7-f679a714ba3b` · authorized: **True** · obsolete: False · support: available
- Set a line in Tekla Structures to be used in Grasshopper (right-click this component for the options to pick one or several lines in Tekla Structures)
- Inputs: Tekla Line(Tekla Line,item)
- Outputs: Tekla Line(Tekla Line,item)

### Tekla Object Pipeline
- Type: `GTLink.Components.ObjectPipeline` · ID: `0a804aee-82e7-4c9e-90d6-edf6aa58abe4` · authorized: **True** · obsolete: False · support: available
- Get objects from the Tekla model based on their type and/or a filter name.
- Inputs: Filter(Text,item?); Type(Integer,item?); Box(Box,item?); Run(Boolean,item?)
- Outputs: Tekla Object(Model Object,tree)

### Tekla Object Pipeline
- Type: `GTLink.Components.ObjectPipelineOBSOLETE` · ID: `8ef06495-4bbc-4085-9d5c-35e8192d17cf` · authorized: **False** · obsolete: True · support: restricted
- Get objects from the Tekla model based on their type and/or a filter name.
- Ports: not described (obsolete/restricted — describe skipped)

### Tekla Object Pipeline
- Type: `GTLink.Components.ObjectPipelineOBSOLETE2` · ID: `f117f9ce-6167-4515-8035-f1ffdcbbeac6` · authorized: **False** · obsolete: True · support: restricted
- Get objects from the Tekla model based on their type and/or a filter name.
- Ports: not described (obsolete/restricted — describe skipped)

### Tekla Point
- Type: `GTLink.Types.TeklaPointParam` · ID: `e46dc012-fb70-40c6-bb75-c24cc72d32f0` · authorized: **True** · obsolete: False · support: available
- Set a point in Tekla Structures to be used in Grasshopper (right-click this component for the options to pick one or several locations in Tekla Structures)
- Inputs: Tekla Point(Tekla Point,item)
- Outputs: Tekla Point(Tekla Point,item)

### Tekla Polyline
- Type: `GTLink.Types.TeklaPolylineParam` · ID: `010be7b1-462e-499d-b012-6deae1bc4070` · authorized: **True** · obsolete: False · support: available
- Set a polyline in Tekla Structures to be used in Grasshopper (right-click this component for the options to pick one or several polylines in Tekla Structures)
- Inputs: Tekla Polyline(Tekla Polyline,item)
- Outputs: Tekla Polyline(Tekla Polyline,item)

## Steel (14)

### Assembly
- Type: `GTLink.Components.CreateAssemblyComponent` · ID: `ad5e3e29-610f-45d2-98f3-a5180b610ff5` · authorized: **True** · obsolete: False · support: available
- Creates an assembly in Tekla Structures. Per default parts will be added as sub-assemblies, except for the main part if it's explicitly provided.
- Inputs: Objects(IAssemblable,tree?); Main Part(IAssemblable,list?); Name(Text,list?); Prefix(Text,list?); Start Nr(Integer,list?); UDA(Text,list?)
- Outputs: Assembly(Model Object,tree)

### Beam
- Type: `GTLink.Components.CreateSteelBeamComponent` · ID: `315cc04f-f19b-419f-81a2-a0c7e1268e00` · authorized: **True** · obsolete: False · support: available
- Creates a steel beam in Tekla Structures
- Inputs: Curve(Geometry,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?); Deforming(Deforming Attributes,tree?)
- Outputs: Beam(Model Object,tree)

### Beam 2Pt
- Type: `GTLink.Components.CreateSteelBeam2PtComponent` · ID: `d567c328-d92e-4c7e-9d68-16eb7d1183c3` · authorized: **True** · obsolete: False · support: available
- Creates a steel beam in Tekla Structures from two points
- Inputs: Start Point(Point,tree?); End Point(Point,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?); Deforming(Deforming Attributes,tree?)
- Outputs: Beam(Model Object,tree)

### Bent Plate
- Type: `GTLink.Components.CreateBentPlateComponent` · ID: `b0519135-7449-4987-8244-e3cd8ef93953` · authorized: **True** · obsolete: False · support: available
- Creates a bent steel plate in Tekla Structures
- Inputs: Boundaries(Geometry,tree?); Radius(Number,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?)
- Outputs: Plate(Model Object,tree)

### Bolt
- Type: `GTLink.Components.CreateBoltComponent` · ID: `64e6d43c-ad05-4f0b-873b-6db92b79c0e0` · authorized: **True** · obsolete: False · support: available
- Creates a bolt group in Tekla Structures
- Inputs: Main Part(Part,tree?); Secondary Part(s)(Part,tree?); Curve(Geometry,tree?); Bolt Attributes(GTLink.Types.BoltAttributes,list?); Group Attributes(GTLink.Types.BoltGroupAttributes,list?); Hole Attributes(GTLink.Types.BoltAttributes,list?); Bolt Position(GTLink.Types.BoltPosition,list?)
- Outputs: Bolt(Model Object,tree)

### Bolt
- Type: `GTLink.Components.CreateBoltComponentOBSOLETE` · ID: `b87bceac-7f0a-420e-b7eb-591ceb50ffc1` · authorized: **False** · obsolete: True · support: restricted
- Creates a bolt group in Tekla Structures
- Ports: not described (obsolete/restricted — describe skipped)

### Column
- Type: `GTLink.Components.CreateSteelColumnComponent` · ID: `ce43e38b-7e8b-41c0-befe-8ebe8310f1fc` · authorized: **True** · obsolete: False · support: available
- Creates a steel column in Tekla Structures
- Inputs: Curve(Geometry,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?); Deforming(Deforming Attributes,tree?)
- Outputs: Column(Model Object,tree)

### Item
- Type: `GTLink.Components.CreateSteelItemComponentOBSOLETE` · ID: `2d93db77-5f6c-4407-8ea4-b8df0a9435ad` · authorized: **False** · obsolete: True · support: restricted
- Creates a steel item in Tekla Structures.
- Ports: not described (obsolete/restricted — describe skipped)

### Item
- Type: `GTLink.Components.CreateSteelItemComponentOBSOLETE2` · ID: `786b4ad8-dd42-40aa-9813-00bd49671b18` · authorized: **False** · obsolete: True · support: restricted
- Creates a steel item in Tekla Structures.
- Ports: not described (obsolete/restricted — describe skipped)

### Item
- Type: `GTLink.Components.CreateSteelItemComponent` · ID: `e86f7db5-3d05-4df5-8f98-7eef38f4c8da` · authorized: **True** · obsolete: False · support: available
- Creates a steel item in Tekla Structures.
- Inputs: Geometry(Geometry,tree?); Location(Geometry,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?); Deforming(Deforming Attributes,tree?)
- Outputs: Item(Model Object,tree)

### Lofted Plate
- Type: `GTLink.Components.CreateLoftedPlateComponent` · ID: `2d7e1b1c-083f-4c13-a1b7-f5709e338fd8` · authorized: **True** · obsolete: False · support: available
- Creates a lofted steel plate in Tekla Structures. Note that the position can't be set for lofted plates in Tekla Structures, so the Position input has no effect
- Inputs: Curves(Geometry,tree?); Face Type(Integer,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?)
- Outputs: Plate(Model Object,tree)

### Plate
- Type: `GTLink.Components.CreatePlateComponentOBSOLETE` · ID: `b85e16e9-e985-4ce1-9bb1-08d2c72d8a90` · authorized: **False** · obsolete: True · support: restricted
- Creates a steel plate in Tekla Structures
- Ports: not described (obsolete/restricted — describe skipped)

### Plate
- Type: `GTLink.Components.CreatePlateComponent` · ID: `f0f6df22-1e75-4f51-ae72-e665f82d8e1a` · authorized: **True** · obsolete: False · support: available
- Creates a steel plate in Tekla Structures
- Inputs: Boundary(Geometry,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?); Orient(Boolean,item?)
- Outputs: Plate(Model Object,tree)

### Weld
- Type: `GTLink.Components.CreateWeldComponent` · ID: `2474c0c8-9e9e-49a5-b384-c6a21f4a1099` · authorized: **True** · obsolete: False · support: available
- Creates a weld in Tekla Structures
- Inputs: Main Part(Part,list?); Secondary Part(Part,list?); Curve(Geometry,list?); Common Attributes(Weld Common Attributes,list?); Weld above(Weld Attributes,list?); Weld below(Weld Attributes,list?); Tail Information(Weld Tail Information Attributes,list?)
- Outputs: Weld(Model Object,tree)

## Concrete (21)

### Beam
- Type: `GTLink.Components.CreateConcreteBeamComponent` · ID: `4ce72f9a-dfb8-4a45-a7d0-d7aefe0a3edf` · authorized: **True** · obsolete: False · support: available
- Creates a concrete beam in Tekla Structures
- Inputs: Curve(Geometry,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?); Deforming(Deforming Attributes,tree?)
- Outputs: Beam(Model Object,tree)

### Beam 2Pt
- Type: `GTLink.Components.CreateConcreteBeam2PtComponent` · ID: `d8198eb5-fd51-436b-81b0-ee4a02dbe95c` · authorized: **True** · obsolete: False · support: available
- Creates a concrete beam in Tekla Structures from two points
- Inputs: Start Point(Point,tree?); End Point(Point,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?); Deforming(Deforming Attributes,tree?)
- Outputs: Beam(Model Object,tree)

### Cast Unit
- Type: `GTLink.Components.CreateCastUnitComponent` · ID: `f04d6413-b5fe-4254-862c-095208e4859f` · authorized: **True** · obsolete: False · support: available
- Creates a cast unit in Tekla Structures. If steel parts are provided, the will be made into a single-level steel assembly.
- Inputs: Objects(IAssemblable,tree?); Main Part(IAssemblable,list?); Name(Text,list?); Prefix(Text,list?); Start Nr(Integer,list?); UDA(Text,list?)
- Outputs: Cast Unit(Model Object,tree)

### Column
- Type: `GTLink.Components.CreateConcreteColumnComponent` · ID: `93ef73a2-0a25-494d-b082-a217336bf0ce` · authorized: **True** · obsolete: False · support: available
- Creates a concrete column in Tekla Structures
- Inputs: Curve(Geometry,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?); Deforming(Deforming Attributes,tree?)
- Outputs: Column(Model Object,tree)

### End Detail
- Type: `GTLink.Components.CreateRebarSetEndDetailComponent` · ID: `253e3d87-453f-4cd8-b414-98c9cf7c7e1b` · authorized: **True** · obsolete: False · support: available
- Creates a hook or a crank for a rebar set in Tekla Structures
- Inputs: Rebar Set(Rebar Set,list?); Curve(Geometry,tree?); Default Side(Integer,item?); Hook/Cranking(Generic Data,item?); End Detail Attributes(End Detail Attributes,item?)
- Outputs: End Detail(Model Object,tree)

### Extrude Beams
- Type: `GTLink.Components.ExtrudeBeamsComponent` · ID: `570987fc-fec4-4d3c-b63b-1f08c9428ab0` · authorized: **True** · obsolete: False · support: available
- Inserts consecutive beams between each input point in Tekla Structures, with fittings between the beams.
- Inputs: Points(Point,list?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?); Fitting Type(Integer,item?)
- Outputs: Beams(Model Object,tree)

### Item
- Type: `GTLink.Components.CreateConcreteItemComponentOBSOLETE` · ID: `019838a6-e941-4c23-bb90-6feea690e27d` · authorized: **False** · obsolete: True · support: restricted
- Creates a concrete item in Tekla Structures.
- Ports: not described (obsolete/restricted — describe skipped)

### Item
- Type: `GTLink.Components.CreateConcreteItemComponent` · ID: `2a85409a-3ee3-483f-b63d-e83fdb7228ba` · authorized: **True** · obsolete: False · support: available
- Creates a concrete item in Tekla Structures.
- Inputs: Geometry(Geometry,tree?); Location(Geometry,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?); Deforming(Deforming Attributes,tree?)
- Outputs: Item(Model Object,tree)

### Item
- Type: `GTLink.Components.CreateConcreteItemComponentOBSOLETE2` · ID: `7ee379e2-7c5a-4fed-952c-45a46dedb0b5` · authorized: **False** · obsolete: True · support: restricted
- Creates a concrete item in Tekla Structures.
- Ports: not described (obsolete/restricted — describe skipped)

### Lofted Slab
- Type: `GTLink.Components.CreateLoftedSlabComponent` · ID: `d29191af-6ffa-45c4-bf04-f8be8f43ab3c` · authorized: **True** · obsolete: False · support: available
- Creates a lofted concrete slab in Tekla Structures. Note that the position can't be set for lofted slabs in Tekla Structures, so the Position input has no effec
- Inputs: Curves(Geometry,tree?); Face Type(Integer,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?)
- Outputs: Slab(Model Object,tree)

### Pad Footing
- Type: `GTLink.Components.CreatePadFootingComponent` · ID: `590bdf65-2ca5-4383-8f82-a98851e00d13` · authorized: **True** · obsolete: False · support: available
- Creates a pad footing in Tekla Structures
- Inputs: Curve(Geometry,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?); Deforming(Deforming Attributes,tree?)
- Outputs: Pad Footing(Model Object,tree)

### Panel
- Type: `GTLink.Components.CreatePanelComponent` · ID: `b3cb46c9-f7b4-4329-876a-92dff356ddf9` · authorized: **True** · obsolete: False · support: available
- Creates a concrete panel in Tekla Structures
- Inputs: Curve(Geometry,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?); Deforming(Deforming Attributes,tree?)
- Outputs: Panel(Model Object,tree)

### Property Modifier
- Type: `GTLink.Components.CreateRebarSetPropertyModifierComponent` · ID: `e16da71f-2f7f-45ab-bbb0-8ef1db0bf3cd` · authorized: **True** · obsolete: False · support: available
- Creates a property modifier on rebar set in Tekla Structures
- Inputs: Rebar Set(Rebar Set,list?); Curve(Geometry,tree?); Rebar Attributes(Rebar Attributes,list?); Guideline Attributes(Guideline Attributes,tree?); Modifier Attributes(Property Modifier Attributes,list?)
- Outputs: Modifier(Model Object,tree)

### Rebar Group
- Type: `GTLink.Components.CreateRebarGroupComponent` · ID: `27bbfe44-7210-4fac-bc8f-cb287669a9c7` · authorized: **True** · obsolete: False · support: available
- Creates a reinforcing bar group in Tekla Structures
- Inputs: Part(Part,list?); Shape(Geometry,tree?); Range(Geometry,list?); Attributes(Rebar Attributes,list?); Hook(Hook Attributes,list?); Cover(Cover Attributes,list?); Group(Rebar Group Attributes,list?)
- Outputs: Bar Group(Model Object,tree)

### Slab
- Type: `GTLink.Components.CreateSlabComponentOBSOLETE` · ID: `c9da7493-e0b1-40e8-8291-4b49ed9e2d98` · authorized: **False** · obsolete: True · support: restricted
- Creates a concrete slab in Tekla Structures
- Ports: not described (obsolete/restricted — describe skipped)

### Slab
- Type: `GTLink.Components.CreateSlabComponent` · ID: `fbecd667-763d-4a46-b8e9-2246cb133b6f` · authorized: **True** · obsolete: False · support: available
- Creates a concrete slab in Tekla Structures
- Inputs: Boundary(Geometry,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?); Orient(Boolean,item?)
- Outputs: Slab(Model Object,tree)

### Splitter
- Type: `GTLink.Components.CreateRebarSetSplitterComponent` · ID: `b1dee5a9-321c-497d-8258-e5c2c743705b` · authorized: **True** · obsolete: False · support: available
- Creates a splitter on rebar set in Tekla Structures
- Inputs: Rebar Set(Rebar Set,list?); Curve(Geometry,tree?); Lapping/Cranking(Generic Data,item?); Splitter Attributes(Splitter Attributes,list?)
- Outputs: Splitter(Model Object,tree)

### Strip Footing
- Type: `GTLink.Components.CreateStripFootingComponent` · ID: `afac7ef0-cb54-49b3-8fcc-314691e40ca6` · authorized: **True** · obsolete: False · support: available
- Creates a strip footing in Tekla Structures
- Inputs: Curve(Geometry,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?); Deforming(Deforming Attributes,tree?)
- Outputs: Strip Footing(Model Object,tree)

### ​Rebar Set
- Type: `GTLink.Components.CreateRebarSetComponentOBSOLETE` · ID: `27bbfe44-7210-4fac-bc8f-cb287669a9c6` · authorized: **False** · obsolete: True · support: restricted
- Creates a rebar set in Tekla Structures
- Ports: not described (obsolete/restricted — describe skipped)

### ​Rebar Set
- Type: `GTLink.Components.CreateRebarSetComponent` · ID: `4f9fd3ea-4fb2-43c3-93c7-4a673dba0ad8` · authorized: **True** · obsolete: False · support: available
- Creates a rebar set in Tekla Structures
- Inputs: Part(Model Object,list?); Surface(Geometry,tree?); Guideline(Geometry,tree?); Attributes(Rebar Attributes,list?); Surface Attributes(Leg Surface Attributes,tree?); Guideline Attributes(Guideline Attributes,tree?); Close Shape(Boolean,list?)
- Outputs: Rebar Set(Model Object,tree)

### ​Single Bar
- Type: `GTLink.Components.CreateSingleRebarComponent` · ID: `fbfbd0a2-443d-4ce6-a670-22827a68afe3` · authorized: **True** · obsolete: False · support: available
- Creates a reinforcing bar in Tekla Structures
- Inputs: Part(Part,list?); Shape(Geometry,list?); Attributes(Rebar Attributes,list?); Hook(Hook Attributes,list?); Cover(Cover Attributes,list?)
- Outputs: Bar(Model Object,tree)

## Edit (33)

### Add to Assembly
- Type: `GTLink.Components.AddToAssemblyComponent` · ID: `f809553b-1e49-44d8-b3cc-2baca65ac1ab` · authorized: **True** · obsolete: False · support: available
- Adds a part or assembly to an existing assembly or an object to a cast unit.
- Inputs: Assembly(Assembly,tree?); Object(IAssemblable,tree)
- Outputs: Assembly(Model Object,tree)

### Attach to Part
- Type: `GTLink.Components.CreateBooleanAddComponent` · ID: `84a341b7-0128-430b-a8cf-6e84594fc20c` · authorized: **True** · obsolete: False · support: available
- Attaches a part to another part
- Inputs: Part(Model Object,list?); Part to Attach(Part,list?)
- Outputs: Part(Model Object,list); Added Material(Model Object,tree)

### Attach to Part
- Type: `GTLink.Components.CreateBooleanAddComponentOBSOLETE` · ID: `af47c53d-3c1f-418f-95c6-347602807433` · authorized: **False** · obsolete: True · support: restricted
- Attaches a part to another part
- Ports: not described (obsolete/restricted — describe skipped)

### Chamfer Corner
- Type: `GTLink.Components.CreateCornerChamferComponent` · ID: `dd56dd93-3ae5-4f83-8c83-cb2e6dd5fb34` · authorized: **True** · obsolete: False · support: available
- Modifies the corner chamfers for a plate, slab or polybeam. Any existing chamfers will be removed.
- Inputs: Part(Contour Plate,tree?); Corner Indicies(Integer,tree?); Chamfers(Generic Data,tree?)
- Outputs: Part(Model Object,tree)

### Chamfer Edge
- Type: `GTLink.Components.CreateEdgeChamferComponent` · ID: `010409c7-4d34-4c2c-a200-a03f650ec565` · authorized: **True** · obsolete: False · support: available
- Creates an edge chamfer for a part
- Inputs: Part(Model Object,list?); Line(Geometry,list?); Distance X(Number,list?); Distance Y(Number,list?); First End Type(Integer,list?); First Distance(Number,list?); Second End Type(Integer,list?); Second Distance(Number,list?); Name(Text,list?); UDA(Text,list?)
- Outputs: Part(Model Object,list); Chamfer(Model Object,tree)

### Color Display
- Type: `GTLink.Components.ColorDisplayComponent` · ID: `f016affa-45aa-437f-8ca7-4c3095d8bfb4` · authorized: **True** · obsolete: False · support: available
- Colors an object temporarily in Tekla Structures. To erase the colorization, redraw or update the Tekla view.
- Inputs: Tekla Object(Model Object,item); Color(Colour,item?)
- Outputs: —

### Component
- Type: `GTLink.Components.CreateComponentComponent` · ID: `4a819255-ced4-433c-92fc-5a5b874192e0` · authorized: **True** · obsolete: False · support: available
- Creates a component, connection or detail in Tekla Structures. Connect a component from the 'Component Catalog' to the 'Name' input to show the required compone
- Inputs: Name(Text,list); Attribute File(Text,list?); Attributes(Text,list?)
- Outputs: Component(Model Object,tree)

### Component
- Type: `GTLink.Components.CreateComponentComponentOBSOLETE2` · ID: `6845f77f-14ab-4f65-8675-4684790c89a1` · authorized: **False** · obsolete: True · support: restricted
- Creates a component, connection or detail in Tekla Structures. Connect a component from the 'Component Catalog' to the 'Name' input to show the required compone
- Ports: not described (obsolete/restricted — describe skipped)

### Component
- Type: `GTLink.Components.CreateComponentComponentOBSOLETE3` · ID: `da0fc5ca-21f4-4b6a-87bf-67a5ea5afd47` · authorized: **False** · obsolete: True · support: restricted
- Creates a component, connection or detail in Tekla Structures. Connect a component from the 'Component Catalog' to the 'Name' input to show the required compone
- Ports: not described (obsolete/restricted — describe skipped)

### Component (Deprecated)
- Type: `GTLink.Components.CreateComponentComponentOBSOLETE` · ID: `69b50536-39da-4b1e-9a3e-3a9ae96a843a` · authorized: **False** · obsolete: True · support: restricted
- Deprecated. Creates a component, connection or detail in Tekla Structures
- Ports: not described (obsolete/restricted — describe skipped)

### Component (Expanded)
- Type: `GTLink.Components.CreateComponentComponentExpandedOBSOLETE` · ID: `ac888c0a-07c2-4132-8ac5-36ccc1b25d54` · authorized: **False** · obsolete: True · support: restricted
- Creates a component, connection or detail in Tekla Structures.
- Ports: not described (obsolete/restricted — describe skipped)

### Construction Object
- Type: `GTLink.Components.CreateConstructionObjectComponent` · ID: `c3d86602-2945-4bda-b0b0-66b6505acf74` · authorized: **True** · obsolete: False · support: available
- Creates a construction object in Tekla Structures, like a point, line, circle, arc, polycurve or plane (arcs and polycurves require Tekla Structures 2019 or new
- Inputs: Geometry(Geometry,list?); Color(Integer,list?); Line Type(Integer,list?)
- Outputs: Constr. Object(Model Object,tree)

### Create Base Point
- Type: `GTLink.Components.CreateBasePointComponent` · ID: `88b73116-8f02-49d1-9271-72620a282b65` · authorized: **True** · obsolete: False · support: available
- Creates a Base Point in Tekla Structures
- Inputs: Name(Text,item?); Location point(Point,item?); Angle to North(Number,item?); Description(Text,item?); Coordinate System(Text,item?); East Coordinate(Number,item?); North Coordinate(Number,item?); Elevation(Number,item?); Latitude(Number,item?); Longitude(Number,item?); Project Base Point(Boolean,item?)
- Outputs: Base Point(Base Point,item)

### Distance Display
- Type: `GTLink.Components.DistanceDisplayComponent` · ID: `5fcd58dc-be69-429b-b936-370e0a90fc04` · authorized: **True** · obsolete: False · support: available
- Measures and draws a temporary distance in Tekla Structures. To erase it, redraw or update the Tekla view.
- Inputs: Line(Line,item); Offset(Number,item?); Direction(Vector,item?)
- Outputs: —

### Fitting
- Type: `GTLink.Components.CreateFittingComponentOBSOLETE` · ID: `2a509a05-732b-4c0d-bae8-821e9fc7c7f9` · authorized: **False** · obsolete: True · support: restricted
- Fits the end of the part to a plane
- Ports: not described (obsolete/restricted — describe skipped)

### Fitting
- Type: `GTLink.Components.CreateFittingComponentOBSOLETE2` · ID: `6996ce9e-2858-4435-b705-bd0b6ffeb2df` · authorized: **False** · obsolete: True · support: restricted
- Fits the end of the part to a plane
- Ports: not described (obsolete/restricted — describe skipped)

### Fitting
- Type: `GTLink.Components.CreateFittingComponent` · ID: `f9864c50-61fe-481b-9a80-a0a61d608a13` · authorized: **True** · obsolete: False · support: available
- Fits the end of the part to a plane
- Inputs: Part(Model Object,list?); Plane(Plane,list?); X Size(Domain,list?); Y Size(Domain,list?)
- Outputs: Part(Model Object,list); Fitting(Model Object,tree)

### Grid
- Type: `GTLink.Components.CreateGridComponentOBSOLETE2` · ID: `2663726f-768e-4a66-b432-3bd5745930b9` · authorized: **False** · obsolete: True · support: restricted
- Creates a grid in Tekla Structures
- Ports: not described (obsolete/restricted — describe skipped)

### Grid
- Type: `GTLink.Components.CreateGridComponent` · ID: `6048854f-ccd0-4488-8e03-78d5d8f2e288` · authorized: **True** · obsolete: False · support: available
- Creates a grid in Tekla Structures
- Inputs: Points(Point,tree?); Plane(Plane,item?); Labels X(Text,list?); Labels Y(Text,list?); Labels Z(Text,list?)
- Outputs: Grid(Model Object,tree)

### Grid
- Type: `GTLink.Components.CreateGridComponentOBSOLETE` · ID: `b2d74102-372b-4603-bb3d-494e2bc1199a` · authorized: **False** · obsolete: True · support: restricted
- Creates a grid in Tekla Structures
- Ports: not described (obsolete/restricted — describe skipped)

### Grid Plane
- Type: `GTLink.Components.CreateGridPlaneComponent` · ID: `1fd09e8e-758f-4869-ae36-c700538435e5` · authorized: **True** · obsolete: False · support: available
- Creates a grid with a single grid line (grid plane) centered at the origin of the input plane. If using a line as the input, the inserted grid will be vertical 
- Inputs: Plane(Geometry,list?); Label(Text,list?); Width(Number,list?); Length(Number,list?); Align Vertically(Boolean,item?); Swap Axes(Boolean,item?)
- Outputs: Grid(Model Object,tree)

### Mesh Display
- Type: `GTLink.Components.MeshDisplayComponent` · ID: `c9916c36-0c6c-4264-aab9-11c0b588c585` · authorized: **True** · obsolete: False · support: available
- Draws a temporary mesh in Tekla Structures. To erase it, redraw or update the Tekla view.
- Inputs: Mesh(Mesh,item); Color(Colour,item?)
- Outputs: —

### Part Cut
- Type: `GTLink.Components.CreateBooleanCutComponentOBSOLETE` · ID: `6bd0c6ec-5737-4db4-9f26-25e93b16063c` · authorized: **False** · obsolete: True · support: restricted
- Cuts a part, rebar set or surface object with another part
- Ports: not described (obsolete/restricted — describe skipped)

### Part Cut
- Type: `GTLink.Components.CreateBooleanCutComponent` · ID: `f4af5ca9-ea3a-489a-a242-d6f3be837e63` · authorized: **True** · obsolete: False · support: available
- Cuts a part, rebar set or surface object with another part
- Inputs: Part(Model Object,list?); Cutting Part(Part,list?); Delete(Boolean,item?)
- Outputs: Part(Model Object,list); Cut(Model Object,tree)

### Plane Cut
- Type: `GTLink.Components.CreateCutPlaneComponent` · ID: `82086d95-a282-455c-b15e-1652d6474234` · authorized: **True** · obsolete: False · support: available
- Cuts a part, rebar set or surface object with a plane
- Inputs: Part(Model Object,list?); Plane(Plane,list?); Flip(Boolean,item?)
- Outputs: Part(Model Object,list); Cut Plane(Model Object,tree)

### Plane Cut
- Type: `GTLink.Components.CreateCutPlaneComponentOBSOLETE` · ID: `8df60b93-b624-4f0c-8ca7-9ccaf6002863` · authorized: **False** · obsolete: True · support: restricted
- Cuts a part, rebar set or surface object with a plane
- Ports: not described (obsolete/restricted — describe skipped)

### Point Display
- Type: `GTLink.Components.PointDisplayComponent` · ID: `08fd47fb-5045-4455-8552-6ea62fec674d` · authorized: **True** · obsolete: False · support: available
- Creates a temporary point for visualization in Tekla Structures. When this component is removed, the points are removed as well.
- Inputs: Point(Point,tree?); Type(Integer,item?)
- Outputs: Point(Point,tree)

### Polyline Display
- Type: `GTLink.Components.PolylineDisplayComponent` · ID: `e284152b-41f8-4299-a6c0-86b2ec7ffc62` · authorized: **True** · obsolete: False · support: available
- Draws a temporary polyline in Tekla Structures. To erase it, redraw or update the Tekla view.
- Inputs: Curve(Curve,item); Thickness(Integer,item?); Color(Colour,item?)
- Outputs: —

### Set Base Point
- Type: `GTLink.Components.SetBasePointComponent` · ID: `cde1b14a-abe2-4e53-904b-6674db073715` · authorized: **True** · obsolete: False · support: available
- Set a Base Point in Tekla Structures
- Inputs: Name(Text,item?); Set(Boolean,item?)
- Outputs: Base Point(Base Point,item)

### Split Beam
- Type: `GTLink.Components.SplitBeamComponent` · ID: `5c5c1d3c-f351-4a35-a94e-80ca2f5bcca5` · authorized: **True** · obsolete: False · support: available
- Splits a Tekla beam at a point. Polybeams can't be split. Note that if the beam has moved since the last split, any components attached to the secondary beams w
- Inputs: Beam(Beam,list?); Point(Point,tree?)
- Outputs: First Beam(Model Object,list); New Beam(Model Object,tree)

### Surface
- Type: `GTLink.Components.CreateSurfaceObjectComponent` · ID: `83dcc252-c7a5-4bef-966a-3b275c9be108` · authorized: **True** · obsolete: False · support: available
- Creates a surface object in Tekla Structures
- Inputs: Part(Model Object,tree?); Surface(Geometry,tree?); Name(Text,list?); Type(Integer,item?); Class(Text,list?); Create Holes(Boolean,list?); Concrete Cover(Number,list?); UDA(Text,list?)
- Outputs: Surface(Model Object,tree)

### Surface Treatment
- Type: `GTLink.Components.CreateSurfaceTreatmentComponent` · ID: `51000bc5-0a86-4ff9-971d-06c72c36ccf0` · authorized: **True** · obsolete: False · support: available
- Creates a surface treatment in Tekla Structures
- Inputs: Part(Part,tree?); Boundary(Geometry,tree?); Direction(Geometry,tree?); Name(Text,list?); Type(Integer,list?); Thickness(Number,list?); Color(Integer,list?); UDA(Text,list?)
- Outputs: Treatment(Model Object,tree)

### Text Display
- Type: `GTLink.Components.TextDisplayComponent` · ID: `a00dc2fb-4fed-4246-8efd-340c5fd90259` · authorized: **True** · obsolete: False · support: available
- Draws a temporary text in Tekla Structures. To erase it, redraw or update the Tekla view.
- Inputs: Location(Point,item); Text(Text,item?); Color(Colour,item?)
- Outputs: —

## Modify (12)

### Modify Beam
- Type: `GTLink.Components.ModifyBeamComponent` · ID: `e0876c9c-bf8a-4233-b498-56c171d730f4` · authorized: **True** · obsolete: False · support: available
- Modifies a beam type object (beam, column, panel, footing) in Tekla Structures.
- Inputs: Beam(Beam,tree); Curve(Geometry,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?); Deforming(Deforming Attributes,tree?)
- Outputs: Beam(Model Object,tree)

### Modify Bent Plate
- Type: `GTLink.Components.ModifyBentPlateComponent` · ID: `732b6252-e890-48d6-bb2d-afffb363235a` · authorized: **True** · obsolete: False · support: available
- Modifies a bent plate in Tekla Structures.
- Inputs: Plate(Bent Plate,tree); Boundaries(Geometry,tree?); Radius(Number,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?)
- Outputs: Plate(Model Object,tree)

### Modify Bolt
- Type: `GTLink.Components.ModifyBoltComponent` · ID: `eac294be-7300-4556-b805-9d016a43bea0` · authorized: **True** · obsolete: False · support: available
- Modifies a bolt in Tekla Structures.
- Inputs: Bolt(Bolt Group,list); Main Part(Part,tree?); Secondary Part(s)(Part,tree?); Curve(Geometry,tree?); Bolt Attributes(GTLink.Types.BoltAttributes,list?); Group Attributes(GTLink.Types.BoltGroupAttributes,list?); Hole Attributes(GTLink.Types.BoltAttributes,list?); Bolt Position(GTLink.Types.BoltPosition,list?)
- Outputs: Bolt(Model Object,tree)

### Modify Item
- Type: `GTLink.Components.ModifyItemComponent` · ID: `7cbcdca8-221a-4eba-be39-62d3044bc87e` · authorized: **True** · obsolete: False · support: available
- Modifies an item in Tekla Structures.
- Inputs: Item(Item,tree); Geometry(Geometry,tree?); Location(Geometry,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?); Deforming(Deforming Attributes,tree?)
- Outputs: Item(Model Object,tree)

### Modify Lofted Plate
- Type: `GTLink.Components.ModifyLoftedPlateComponent` · ID: `7099044b-e90d-40a5-93c7-06c74e6cd4d7` · authorized: **True** · obsolete: False · support: available
- Modifies a lofted plate or slab in Tekla Structures.
- Inputs: Plate(Lofted Plate,tree); Curves(Geometry,tree?); Face Type(Integer,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?)
- Outputs: Plate(Model Object,tree)

### Modify Plate
- Type: `GTLink.Components.ModifyPlateComponent` · ID: `1f165497-1577-4a85-ada3-ec8b2b908264` · authorized: **True** · obsolete: False · support: available
- Modifies a plate type object (contourplate, slab) in Tekla Structures.
- Inputs: Plate(Contour Plate,tree); Boundary(Geometry,tree?); Profile(Text,tree?); Attributes(Part Attributes,tree?); Position(Position,tree?); Numbering(Numbering Attributes,tree?)
- Outputs: Plate(Model Object,tree)

### Modify Rebar Group
- Type: `GTLink.Components.ModifyRebarGroupComponent` · ID: `49afd2db-26f6-48b0-aaad-afeefb2e2924` · authorized: **True** · obsolete: False · support: available
- Modifies a rebar group in Tekla Structures.
- Inputs: Bar Group(Rebar Group,list); Part(Part,list?); Shape(Geometry,tree?); Range(Geometry,list?); Attributes(Rebar Attributes,list?); Hook(Hook Attributes,list?); Cover(Cover Attributes,list?); Group(Rebar Group Attributes,list?)
- Outputs: Bar Group(Model Object,tree)

### Modify Single Bar
- Type: `GTLink.Components.ModifySingleRebarComponent` · ID: `69042674-aedc-4430-b4c5-7ea36e587163` · authorized: **True** · obsolete: False · support: available
- Modifies a single rebar in Tekla Structures.
- Inputs: Bar(Single Rebar,list); Part(Part,list?); Shape(Geometry,list?); Attributes(Rebar Attributes,list?); Hook(Hook Attributes,list?); Cover(Cover Attributes,list?)
- Outputs: Bar(Model Object,tree)

### Set Attributes
- Type: `GTLink.Components.SetComponentAttributeComponent` · ID: `21051007-b228-4995-a1f4-69a1acc88b5c` · authorized: **True** · obsolete: False · support: available
- Set attributes for an existing component in Tekla (connection, detail, seam, custom part, plugin)
- Inputs: Component(Tekla Component,list?); Attribute File(Text,list?); Attributes(Text,list?)
- Outputs: Component(Model Object,list)

### Set Attributes
- Type: `GTLink.Components.SetComponentAttributeComponentOBSOLETE` · ID: `56e776a9-227d-48c7-a22b-e1cd91da923a` · authorized: **False** · obsolete: True · support: restricted
- Set attributes for an existing component in Tekla (connection, detail, seam, custom part, plugin)
- Ports: not described (obsolete/restricted — describe skipped)

### Set Phase
- Type: `GTLink.Components.SetPhaseComponent` · ID: `1a87dac6-3148-46da-a324-d69e4e28c83d` · authorized: **True** · obsolete: False · support: available
- Set the phase for any Tekla Structures model object
- Inputs: Tekla Object(Model Object,list?); Number(Integer,list); Name(Text,list?)
- Outputs: Tekla Object(Model Object,list)

### Set UDAs
- Type: `GTLink.Components.SetUDAComponent` · ID: `7bc738f5-cb51-455e-893e-c5aa5b3383da` · authorized: **True** · obsolete: False · support: available
- Set User-defined attributes for any Tekla Structures model object
- Inputs: Tekla Object(Model Object,list?); UDA(Text,list?)
- Outputs: Tekla Object(Model Object,list)

## Extract (36)

### Convert to Brep
- Type: `GTLink.Components.ConvertToBrepComponentOBSOLETE` · ID: `34e58dc0-4fbf-490e-9b8c-7af33fe655c5` · authorized: **False** · obsolete: True · support: restricted
- Converts the Tekla Structures model object to one or several Breps in Grasshopper
- Ports: not described (obsolete/restricted — describe skipped)

### Convert to Brep
- Type: `GTLink.Components.ConvertToBrepComponent` · ID: `f53feeb1-bb42-4dd4-b61a-ff8c2d1f6533` · authorized: **True** · obsolete: False · support: available
- Converts the Tekla Structures model object to one or several Breps in Grasshopper
- Inputs: Tekla Object(Model Object,list?); Solid Type(Integer,item?)
- Outputs: Brep(Brep,tree)

### Convert to Mesh
- Type: `GTLink.Components.ConvertToMeshComponentOBSOLETE` · ID: `44b0ee28-ca2a-4247-8052-16a7bca72be0` · authorized: **False** · obsolete: True · support: restricted
- Converts the Tekla Structures model object to one or several Meshes in Grasshopper
- Ports: not described (obsolete/restricted — describe skipped)

### Convert to Mesh
- Type: `GTLink.Components.ConvertToMeshComponent` · ID: `5c1dea82-e9eb-42fa-a317-bf4961b13fb1` · authorized: **True** · obsolete: False · support: available
- Converts the Tekla Structures model object to one or several Meshes in Grasshopper
- Inputs: Tekla Object(Model Object,list?); Solid Type(Integer,item?)
- Outputs: Mesh(Mesh,tree)

### Deconstruct Assembly
- Type: `GTLink.Components.DeconstructAssemblyComponent` · ID: `fc10b6ed-b76a-4f82-9c28-f6d8a582245d` · authorized: **True** · obsolete: False · support: available
- Deconstruct a Tekla assembly or cast unit into the objects it contains.
- Inputs: Assembly(Assembly,list?)
- Outputs: Name(Text,list); Type(Text,list); Main Part(Model Object,list); Secondaries(Model Object,tree); All Objects(Model Object,tree)

### Deconstruct Beam
- Type: `GTLink.Components.DeconstructBeamComponent` · ID: `c99514f3-fc04-42ef-adcf-1ea5583ccc24` · authorized: **True** · obsolete: False · support: available
- Deconstruct a beam, column, footing or panel into its input geometry and attributes. To obtain the solid geometry, use the 'Convert to Mesh' or 'Convert to Brep
- Inputs: Beam(Beam,list?)
- Outputs: Curve(Curve,list); Profile(Text,list); Attributes(Part Attributes,list); Position(Position,list); Numbering(Numbering Attributes,list); Deforming(Deforming Attributes,list); Type(Text,list)

### Deconstruct Component
- Type: `GTLink.Components.DeconstructComponentComponent` · ID: `0f322ede-20cb-447e-b802-91fe7b399a8a` · authorized: **True** · obsolete: False · support: available
- Deconstruct a Tekla component into its attributes, input objects and created objects.
- Inputs: Component(Tekla Component,list?)
- Outputs: Name(Text,list); Description(Text,list); Attributes(Text,tree); Created Objects(Model Object,tree); Input Types(Text,tree); Inputs(Generic Data,tree)

### Deconstruct Component
- Type: `GTLink.Components.DeconstructComponentComponentOBSOLETE` · ID: `1fe9b43e-b8f6-44dc-b6f8-4907334d7624` · authorized: **False** · obsolete: True · support: restricted
- Deconstruct a Tekla component into its attributes, input objects and created objects.
- Ports: not described (obsolete/restricted — describe skipped)

### Deconstruct Item
- Type: `GTLink.Components.DeconstructItemComponent` · ID: `071f4250-09f8-441c-b7b5-7d4101008367` · authorized: **True** · obsolete: False · support: available
- Deconstruct an item into its input geometry and attributes. To obtain the solid geometry, use the 'Convert to Mesh' or 'Convert to Brep' components.
- Inputs: Item(Item,list?)
- Outputs: Line(Line,list); Profile(Text,list); Attributes(Part Attributes,list); Position(Position,list); Numbering(Numbering Attributes,list); Deforming(Deforming Attributes,list)

### Deconstruct Item
- Type: `GTLink.Components.DeconstructItemComponentOBSOLETE` · ID: `5f809952-7bb4-4ed7-a7df-ce0bc7302d47` · authorized: **False** · obsolete: True · support: restricted
- Deconstruct an item into its input geometry and attributes. To obtain the solid geometry, use the 'Convert to Mesh' or 'Convert to Brep' components.
- Ports: not described (obsolete/restricted — describe skipped)

### Deconstruct Item
- Type: `GTLink.Components.DeconstructItemComponentOBSOLETE2` · ID: `939e8174-b91c-4de9-bffd-2ae2cb4a2ad7` · authorized: **False** · obsolete: True · support: restricted
- Deconstruct an item into its input geometry and attributes. To obtain the solid geometry, use the 'Convert to Mesh' or 'Convert to Brep' components.
- Ports: not described (obsolete/restricted — describe skipped)

### Deconstruct Plate
- Type: `GTLink.Components.DeconstructPlateComponent` · ID: `ddaea4de-2786-4eb9-a537-713c590489cc` · authorized: **True** · obsolete: False · support: available
- Deconstruct a plate or a slab into its input geometry and attributes. To obtain the solid geometry, use the 'Convert to Mesh' or 'Convert to Brep' components.
- Inputs: Plate(Contour Plate,list?)
- Outputs: Boundary(Curve,list); Profile(Text,list); Attributes(Part Attributes,list); Position(Position,list); Numbering(Numbering Attributes,list); Type(Text,list)

### Expand Deforming Attributes
- Type: `GTLink.Components.ExpandDeformingAttributesComponent` · ID: `c277dbec-a813-48e8-a166-115157afe838` · authorized: **True** · obsolete: False · support: available
- Expand Deforming attributes
- Inputs: Deforming(Deforming Attributes,item)
- Outputs: Angle Start(Number,item); Angle End(Number,item); Cambering(Number,item); Shortening(Number,item); Dx Start(Number,item); Dy Start(Number,item); Dz Start(Number,item); Dx End(Number,item); Dy End(Number,item); Dz End(Number,item)

### Expand Numbering Attributes
- Type: `GTLink.Components.ExpandNumberingAttributesComponent` · ID: `90606710-c8ff-4ffe-8f45-9b400fae852f` · authorized: **True** · obsolete: False · support: available
- Expand Numbering attributes
- Inputs: Numbering(Numbering Attributes,item)
- Outputs: Part Prefix(Text,item); Part Start Number(Integer,item); Assembly Prefix(Text,item); Assembly Start Number(Integer,item); Cast Unit Type(Text,item); Pour Phase(Text,item)

### Expand Object
- Type: `GTLink.Components.ExpandObjectPropertiesComponentOBSOLETE` · ID: `40f002bd-f44b-4213-b6fa-09f9c4756668` · authorized: **False** · obsolete: True · support: restricted
- Expand all the public properties and fields of any object (not just Tekla objects)
- Ports: not described (obsolete/restricted — describe skipped)

### Expand Object
- Type: `GTLink.Components.ExpandObjectPropertiesComponent` · ID: `db72f603-a17c-4d3f-9a6d-59b5f7d642e3` · authorized: **True** · obsolete: False · support: available
- Expand all the public properties and fields of any object (not just Tekla objects)
- Inputs: Object(Generic Data,tree)
- Outputs: —

### Expand Part Attributes
- Type: `GTLink.Components.ExpandPartAttributesComponent` · ID: `1bdb9321-bd02-4fb7-b723-90179f38d861` · authorized: **True** · obsolete: False · support: available
- Expand Part attributes
- Inputs: Attributes(Part Attributes,item)
- Outputs: Name(Text,item); Profile(Text,item); Material(Text,item); Finish(Text,item); Class(Text,item); Phase(Integer,item); UDA(Text,item)

### Expand Position
- Type: `GTLink.Components.ExpandPositionComponent` · ID: `2fada49f-02ff-4598-b757-f47bdeefbcb3` · authorized: **True** · obsolete: False · support: available
- Expand Position
- Inputs: Position(Position,item)
- Outputs: Plane(Integer,item); Plane Offset(Number,item); Rotation(Integer,item); Rotation Offset(Number,item); Depth(Integer,item); Depth Offset(Number,item)

### Expand UDAs
- Type: `GTLink.Components.ExpandUDAsComponent` · ID: `46122eef-34e9-4942-ba00-c57da6a13f71` · authorized: **True** · obsolete: False · support: available
- Parse a string that consists of User-defined attributes into the attribute names, values and types
- Inputs: UDA(Text,item)
- Outputs: Name(Text,list); Value(Generic Data,list); Type(Text,list)

### Get All UDAs
- Type: `GTLink.Components.GetAllUDAsComponent` · ID: `bc410fd7-ec2c-4057-a435-0e9851541b7d` · authorized: **True** · obsolete: False · support: available
- Get all User-defined attributes from any Tekla Structures model object. This will also fetch all attributes from a component (connection, detail, seam, custom p
- Inputs: Tekla Object(Model Object,list?)
- Outputs: UDA(Text,list)

### Get Assembly
- Type: `GTLink.Components.GetAssemblyComponent` · ID: `c448dddd-502b-4cd3-b4f2-96be31e4fa12` · authorized: **True** · obsolete: False · support: available
- Get the assembly or cast unit that a Tekla Structures model object belongs to
- Inputs: Tekla Object(Model Object,list?); Level(Integer,list)
- Outputs: Assembly(Model Object,list)

### Get Children
- Type: `GTLink.Components.GetChildrenComponent` · ID: `e575df27-0596-4d4b-b8d9-660c45654433` · authorized: **True** · obsolete: False · support: available
- Get the child objects of the Tekla Structures model object, e.g. rebars, cuts, bolts etc.
- Inputs: Tekla Object(Model Object,list?)
- Outputs: Children(Model Object,tree)

### Get Coordinate System
- Type: `GTLink.Components.GetCoordinateSystemComponent` · ID: `9fca9dcf-d82a-42fe-89eb-2ccd6dd72cea` · authorized: **True** · obsolete: False · support: available
- Get the coordinate system of a Tekla Structures model object as a Grasshopper Plane.
- Inputs: Tekla Object(Model Object,list?); Align With Z(Boolean,item?)
- Outputs: Global(Plane,list); Local(Plane,list)

### Get Father
- Type: `GTLink.Components.GetFatherComponent` · ID: `b206b3c6-cb1e-4594-a05a-55b11b8d43f2` · authorized: **True** · obsolete: False · support: available
- Get the father object of the Tekla Structures model object, in case a father exists. For bolts, welds and connections the father is the main part.
- Inputs: Tekla Object(Model Object,list?)
- Outputs: Father(Model Object,list)

### Get Filter Expression
- Type: `GTLink.Components.GetFilterExpressionComponent` · ID: `19fdd2a3-26e4-4ac0-ae66-e478a7fed3b1` · authorized: **True** · obsolete: False · support: available
- Get the filter expression from a filter name.
- Inputs: Filter(Text,item)
- Outputs: Filter Name(Text,item); Expression(Text,item); SObjGrp String(Text,item)

### Get Phase
- Type: `GTLink.Components.GetPhaseComponent` · ID: `10a3a373-93ba-464e-9693-493815eee457` · authorized: **True** · obsolete: False · support: available
- Get the phase of any Tekla Structures model object
- Inputs: Tekla Object(Model Object,list?)
- Outputs: Number(Integer,list); Name(Text,list); Comment(Text,list)

### Get Property
- Type: `GTLink.Components.GetReportPropertyComponentOBSOLETE` · ID: `859c484b-e87e-44d8-83c2-e2ce1f7ccd6a` · authorized: **False** · obsolete: True · support: restricted
- Get the value of a report property or UDA from any Tekla Structures model object
- Ports: not described (obsolete/restricted — describe skipped)

### Get Property
- Type: `GTLink.Components.GetReportPropertyComponent` · ID: `cc0f6b98-82ef-44d1-898b-3eb842482259` · authorized: **True** · obsolete: False · support: available
- Get the value of a report property or UDA from any Tekla Structures model object
- Inputs: Tekla Object(Model Object,list?); Name(Text,item); Property Type(Integer,item?); Value Type(Integer,item?)
- Outputs: Value(Generic Data,list)

### Get UDA Value
- Type: `GTLink.Components.GetUDAValueComponent` · ID: `2b9386bf-9480-4301-a3ba-90fc2b11e236` · authorized: **True** · obsolete: False · support: available
- Get the value of a User-defined attribute from any Tekla Structures model object, or any attribute from a component (connection, detail, seam, custom part, plug
- Inputs: Tekla Object(Model Object,list?); Name(Text,item); Type(Integer,item?)
- Outputs: Value(Generic Data,list)

### Profile Contour
- Type: `GTLink.Components.ProfileContourOBSOLETE3` · ID: `393ce631-f0a7-4b22-b49f-198255d565a6` · authorized: **False** · obsolete: True · support: restricted
- Extracts the outline and holes of a Tekla profile and projects it onto a plane or the start of a curve
- Ports: not described (obsolete/restricted — describe skipped)

### Profile Contour
- Type: `GTLink.Components.ProfileContour` · ID: `5c72aea8-7532-49dd-92d7-2b97013bd2a0` · authorized: **True** · obsolete: False · support: available
- Extracts the outline and holes of a Tekla profile and projects it onto a plane or the start of a curve
- Inputs: Profile(Text,item); Plane(Geometry,item?); Position(Position,item?)
- Outputs: Outline(Curve,item); Holes(Curve,list)

### Profile Contour
- Type: `GTLink.Components.ProfileContourOBSOLETE2` · ID: `926ba09d-0f33-414d-b81b-2ec1b43eeb20` · authorized: **False** · obsolete: True · support: restricted
- Extracts the outline and holes of a Tekla profile and projects it onto a plane or the start of a curve
- Ports: not described (obsolete/restricted — describe skipped)

### Profile Contour
- Type: `GTLink.Components.ProfileContourOBSOLETE` · ID: `f92b63b7-5d8a-4376-b0a7-42609fd91224` · authorized: **False** · obsolete: True · support: restricted
- Extracts the outline and holes of a Tekla profile and projects it onto a plane or the start of a curve
- Ports: not described (obsolete/restricted — describe skipped)

### Profile Contour
- Type: `GTLink.Components.ProfileContourOBSOLETE4` · ID: `fbe8eb90-1b57-43fe-a13b-991da7e8adb7` · authorized: **False** · obsolete: True · support: restricted
- Extracts the outline and holes of a Tekla profile and projects it onto a plane or the start of a curve
- Ports: not described (obsolete/restricted — describe skipped)

### Tekla Bounding Box
- Type: `GTLink.Components.BoundingBoxComponent` · ID: `1025c614-6759-4776-aa29-44e61881911d` · authorized: **True** · obsolete: False · support: available
- Gets the bounding box of the Tekla Structures model object. The bounding box is oriented according to any plane provided at the Plane input, or, if that's missi
- Inputs: Tekla Object(Model Object,list?); Plane(Plane,item?); Solid Type(Integer,item?)
- Outputs: Box(Box,list)

### Tekla Bounding Box
- Type: `GTLink.Components.BoundingBoxComponentOBSOLETE` · ID: `fc89a996-4d9f-4877-a346-df8e9192cfbd` · authorized: **False** · obsolete: True · support: restricted
- Gets the bounding box of the Tekla Structures model object. The bounding box is oriented according to any plane provided at the Plane input, or, if that's missi
- Ports: not described (obsolete/restricted — describe skipped)

## Attributes (52)

### Auto Value List
- Type: `GTLink.Components.AutoValueListComponent` · ID: `054617f8-e23a-4d70-8965-ee6a22453c10` · authorized: **True** · obsolete: False · support: available
- Connect this component to any input that has named values (e.g. an enum) or is a boolean input, and it will extract the named values into a list.
- Inputs: Auto Value List(Goo,item)
- Outputs: Auto Value List(Goo,item)

### Bolt Attributes
- Type: `GTLink.Components.BoltAttributesComponentOBSOLETE` · ID: `2abe8ded-f9be-4d09-bfe3-845475aca9d2` · authorized: **False** · obsolete: True · support: restricted
- Tekla Bolt Attributes
- Ports: not described (obsolete/restricted — describe skipped)

### Bolt Attributes
- Type: `GTLink.Components.BoltAttributesComponent` · ID: `8852dafc-d067-4e38-9dee-1302fd258db8` · authorized: **True** · obsolete: False · support: available
- Tekla Bolt Attributes
- Inputs: Bolt Standard(Text,item?); Bolt Size(Number,item?); Bolt Type(Integer,item?); Connect as(Integer,item?); Thread in Material(Integer,item?); Cut Length(Number,item?); Extra Length(Number,item?); Stud Length(Number,item?)
- Outputs: Bolt Attributes(GTLink.Types.BoltAttributes,item)

### Bolt Catalog
- Type: `GTLink.Components.BoltCatalogComponent` · ID: `51ddc7c9-ca3b-41bc-bb33-7ca22ad82c41` · authorized: **True** · obsolete: False · support: available
- Tekla Bolt Catalog
- Inputs: —
- Outputs: Bolt Standard(Text,item)

### Bolt Group Attributes
- Type: `GTLink.Components.BoltGroupAttributesComponent` · ID: `1c6172f9-c7ee-4883-8131-e18236a7911f` · authorized: **True** · obsolete: False · support: available
- Tekla Bolt group attributes
- Inputs: Shape(Integer,item); X / Number(Number,list); Y / Diameter(Number,list)
- Outputs: Group Attributes(GTLink.Types.BoltGroupAttributes,item)

### Bolt Hole Attributes
- Type: `GTLink.Components.BoltHoleAttributesComponent` · ID: `c2b32a3e-d161-47f7-a276-9e7207feb376` · authorized: **True** · obsolete: False · support: available
- Tekla Bolt hole attributes
- Inputs: Tolerance(Number,item); Hole Type(Integer,item); Depth(Number,item?); Special Holes(Text,list); Same Settings(Boolean,item)
- Outputs: Hole Attributes(GTLink.Types.BoltAttributes,item)

### Bolt Position
- Type: `GTLink.Components.BoltPositionComponent` · ID: `984217d5-cb05-46a0-9534-67fdd29ada0e` · authorized: **True** · obsolete: False · support: available
- Tekla Bolt position
- Inputs: Plane(Number,item?); Rotation(Number,item?); Depth(Number,item?); Dx Start(Number,item?); Dy Start(Number,item?); Dz Start(Number,item?); Dx End(Number,item?); Dy End(Number,item?); Dz End(Number,item?)
- Outputs: Bolt Position(GTLink.Types.BoltPosition,item)

### Calculate Rotation
- Type: `GTLink.Components.CalculateRotationComponentOBSOLETE` · ID: `2cc35ff4-4dd1-41dc-a596-b0bc61f54fc4` · authorized: **False** · obsolete: True · support: restricted
- Calculates the required Tekla Structures Beam/Column, Item or Bolt Group rotation angle based on the beam, item or bolt group axis and the desired up-vector.
- Ports: not described (obsolete/restricted — describe skipped)

### Calculate Rotation
- Type: `GTLink.Components.CalculateRotationComponent` · ID: `de181fd1-3605-4fe7-a528-f2fb73f139d6` · authorized: **True** · obsolete: False · support: available
- Calculates the required Tekla Structures Beam/Column, Item or Bolt Group rotation angle based on the beam, item or bolt group axis and the desired up-vector.
- Inputs: Axis(Vector,item); Up(Vector,item?)
- Outputs: Rotation(Number,item)

### Chamfer
- Type: `GTLink.Components.ChamferAttributesComponent` · ID: `60f05eda-7b02-4c43-a44a-12018eb0516d` · authorized: **True** · obsolete: False · support: available
- Defines chamfer attributes. The output can be used with e.g. the Chamfer Corner component.
- Inputs: Type(Integer,item?); X(Number,item?); Y(Number,item?); Dz1(Number,item?); Dz2(Number,item?)
- Outputs: Chamfer(Generic Data,item)

### Component Catalog
- Type: `GTLink.Components.ComponentCatalogComponent` · ID: `7da2fccf-1d8f-4d6a-9b93-4b375eaa0c82` · authorized: **True** · obsolete: False · support: available
- Tekla Component Catalog
- Inputs: —
- Outputs: Name(Text,item)

### Construct UDA
- Type: `GTLink.Components.ConstructUDAComponent` · ID: `02db6b93-d17f-40e3-8a15-64ebfa4a4b62` · authorized: **True** · obsolete: False · support: available
- Construct a string that represents one or several User-defined attributes, or component (connection, detail, seam, custom part, plugin) attributes.
- Inputs: Name(Text,list); Value(Generic Data,list); Type(Integer,list?)
- Outputs: UDA(Text,list)

### Cover Attributes
- Type: `GTLink.Components.CoverAttributesComponent` · ID: `8e1999d9-983b-4b04-a0ca-1ac0c00402a4` · authorized: **True** · obsolete: False · support: available
- Rebar cover thickness attributes
- Inputs: On Plane(Number,list?); From Plane(Number,list?); Start(Number,item?); End(Number,item?); Start Type(Integer,item?); End Type(Integer,item?)
- Outputs: Cover(Cover Attributes,item)

### Cranking Attributes
- Type: `GTLink.Components.CrankingAttributesComponent` · ID: `34fd5c11-a390-4aa9-b113-8c7e6adcf9ff` · authorized: **True** · obsolete: False · support: available
- Attributes for adding a crank as an end detail or splitter to a rebar set.
- Inputs: Type(Integer,item?); Length(Number,item?); Length Type(Integer,item?); Distance(Number,item?); Ratio(Number,item?); Offset(Number,item?); Side(Integer,item?); Rotation(Number,item?)
- Outputs: Cranking(Cranking Attributes,item)

### Create Filter
- Type: `GTLink.Components.CreateFilterComponent` · ID: `012782fd-3357-44ef-a884-a03599e66de6` · authorized: **True** · obsolete: False · support: available
- Creates a selection filter from an expression and saves it to the Tekla model folder, replacing any existing filter with the same name.
- Inputs: Expression(Text,item?); Name(Text,item?)
- Outputs: Filter(Text,item)

### Create Profile
- Type: `GTLink.Components.CreateProfileComponentOBSOLETE` · ID: `4ce806e1-08f0-414c-ae70-1fe06a129462` · authorized: **False** · obsolete: True · support: restricted
- Creates a Tekla profile with a single cross section and adds it to the Profile Catalog, replacing any existing profile with the same name
- Ports: not described (obsolete/restricted — describe skipped)

### Create Profile
- Type: `GTLink.Components.CreateProfileComponent` · ID: `6ed3a0c4-4b88-4013-8134-d0f88a2b052e` · authorized: **True** · obsolete: False · support: available
- Creates a Tekla profile with a single cross section and adds it to the Profile Catalog, replacing any existing profile with the same name
- Inputs: Outline(Curve,item); Holes(Curve,list?); Origin(Geometry,item?); Name(Text,item?)
- Outputs: Profile(Text,item)

### Create Shape
- Type: `GTLink.Components.CreateShapeComponent` · ID: `0b5ec3f8-1762-4afd-884f-99da6015a91d` · authorized: **True** · obsolete: False · support: available
- Creates a Tekla shape profile and adds it to the Shape Catalog, replacing any existing shape with the same name
- Inputs: Geometry(Geometry,item); Location(Geometry,item?); Name(Text,item?)
- Outputs: Shape(Text,item)

### Create Shape
- Type: `GTLink.Components.CreateShapeComponentOBSOLETE` · ID: `661e2749-ff94-4be5-b2b3-2720b9ebfc16` · authorized: **False** · obsolete: True · support: restricted
- Creates a Tekla shape profile and adds it to the Shape Catalog, replacing any existing shape with the same name
- Ports: not described (obsolete/restricted — describe skipped)

### Deforming Attributes
- Type: `GTLink.Components.DeformingAttributesComponent` · ID: `deec9ed5-494b-4592-9115-a238cab743b5` · authorized: **True** · obsolete: False · support: available
- Deforming attributes
- Inputs: Angle Start(Number,item?); Angle End(Number,item?); Cambering(Number,item?); Shortening(Number,item?); Dx Start(Number,item?); Dy Start(Number,item?); Dz Start(Number,item?); Dx End(Number,item?); Dy End(Number,item?); Dz End(Number,item?)
- Outputs: Deforming(Deforming Attributes,item)

### End Detail Attributes
- Type: `GTLink.Components.EndDetailAttributesComponent` · ID: `d40972c5-9769-4059-b85d-9d6f86f52cb2` · authorized: **True** · obsolete: False · support: available
- Attributes for an end detail to a rebar set.
- Inputs: Follow Edges(Boolean,item?); Bars Affected(Integer,item?); First Affected Bar(Integer,item?); Adjustment Type(Integer,item?); Adjustment Length(Number,item?); Align Bar Ends(Integer,item?)
- Outputs: End Detail Attributes(End Detail Attributes,item)

### Group Attributes
- Type: `GTLink.Components.RebarGroupAttributesComponentOBSOLETE` · ID: `28437c65-7e73-482d-a749-cb731851ebae` · authorized: **False** · obsolete: True · support: restricted
- Rebar group attributes
- Ports: not described (obsolete/restricted — describe skipped)

### Group Attributes
- Type: `GTLink.Components.RebarGroupAttributesComponent` · ID: `c437a6e1-b6f9-4483-add4-184fbb91deb6` · authorized: **True** · obsolete: False · support: available
- Rebar group attributes
- Inputs: Number of Bars(Integer,item?); Spacing(Number,list?); Spacing Type(Integer,item?); Exclude Type(Integer,item?); Spiral(Boolean,item?)
- Outputs: Group(Rebar Group Attributes,item)

### Guideline Attributes
- Type: `GTLink.Components.GuidelineAttributesComponent` · ID: `23b3cfb4-b5a1-45be-b294-cac5264d3958` · authorized: **True** · obsolete: False · support: available
- Rebar set guideline attributes
- Inputs: Number of Bars(Integer,item?); Spacing(Number,list?); Spacing Type(Integer,item?); Exclude Type(Integer,item?); Start(Number,item?); End(Number,item?); Follow Edges(Boolean,item?); Chamfer(Integer,item?); Inherit Offsets(Boolean,item?); Inherit Spacings(Boolean,item?)
- Outputs: Guideline Attributes(Guideline Attributes,item)

### Guideline Attributes
- Type: `GTLink.Components.GuidelineAttributesComponentOBSOLETE` · ID: `c437a6e1-b6f9-4483-add4-184fbb91deb7` · authorized: **False** · obsolete: True · support: restricted
- Rebar set guideline attributes
- Ports: not described (obsolete/restricted — describe skipped)

### Hook Attributes
- Type: `GTLink.Components.HookAttributesComponent` · ID: `91672d2e-86f5-4a8e-9b04-4276b127dfdc` · authorized: **True** · obsolete: False · support: available
- Rebar hook attributes for single bars, rebar groups or rebar sets.
- Inputs: Shape(Integer,item?); Angle(Number,item?); Radius(Number,item?); Length(Number,item?); Rotation(Number,item?)
- Outputs: Hook(Hook Attributes,item)

### Hook Attributes
- Type: `GTLink.Components.HookAttributesComponentOBSOLETE` · ID: `d2d9357e-7942-413f-950c-0c853e5b6814` · authorized: **False** · obsolete: True · support: restricted
- Rebar hook attributes for single bars, rebar groups or rebar sets.
- Ports: not described (obsolete/restricted — describe skipped)

### Hooks Attributes
- Type: `GTLink.Components.HooksAttributesComponentOBSOLETE` · ID: `05d025dc-0923-4e0b-8935-4dc00d33c28d` · authorized: **False** · obsolete: True · support: restricted
- Separate start and end hook attributes for single bars or rebar groups.
- Ports: not described (obsolete/restricted — describe skipped)

### Hooks Attributes
- Type: `GTLink.Components.HooksAttributesComponent` · ID: `c8151196-6f3b-495f-b4bd-bad73f83f64f` · authorized: **True** · obsolete: False · support: available
- Separate start and end hook attributes for single bars or rebar groups.
- Inputs: Shape Start(Integer,item?); Angle Start(Number,item?); Radius Start(Number,item?); Length Start(Number,item?); Rotation Start(Number,item?); Shape End(Integer,item?); Angle End(Number,item?); Radius End(Number,item?); Length End(Number,item?); Rotation End(Number,item?)
- Outputs: Hook(Hook Attributes,item)

### Lapping Attributes
- Type: `GTLink.Components.LappingAttributesComponent` · ID: `f6941683-1231-47a5-b68a-2bdffb158820` · authorized: **True** · obsolete: False · support: available
- Rebar set lapping attributes
- Inputs: Type(Integer,item?); Length(Number,item?); Side(Integer,item?); Placement(Integer,item?)
- Outputs: Lapping(Lapping Attributes,item)

### Material Catalog
- Type: `GTLink.Components.MaterialCatalogComponent` · ID: `ff3e5629-595e-4898-92ea-a3968e061004` · authorized: **True** · obsolete: False · support: available
- Tekla Material Catalog
- Inputs: —
- Outputs: Material(Text,item)

### Modifier Attributes
- Type: `GTLink.Components.PropertyModifierAttributesComponent` · ID: `0093ea6f-08da-4532-97e6-0d30daba093e` · authorized: **True** · obsolete: False · support: available
- Rebar property modifier attributes for a rebar set.
- Inputs: Bars Affected(Integer,item?); First Affected Bar(Integer,item?); Modify Distribution(Boolean,item?); Affect Whole Bar Plane(Boolean,item?); Grouping Type(Integer,item?)
- Outputs: Modifier Attributes(Property Modifier Attributes,item)

### Multi-Section Profile
- Type: `GTLink.Components.CreateProfileMultiSectionComponent` · ID: `57d24b37-9275-4dce-a5de-678abe852992` · authorized: **True** · obsolete: False · support: available
- Creates a Tekla profile with multiple cross sections and adds it to the Profile Catalog, replacing any existing profile with the same name
- Inputs: Outlines(Curve,list); Holes(Curve,tree?); Locations(Number,list?); Origins(Geometry,list?); Name(Text,item?)
- Outputs: Profile(Text,item)

### Numbering Attributes
- Type: `GTLink.Components.NumberingAttributesComponent` · ID: `93462f36-5abd-48ee-bffd-48fe586dc56a` · authorized: **True** · obsolete: False · support: available
- Numbering attributes
- Inputs: Part Prefix(Text,item?); Part Start Number(Integer,item?); Assembly Prefix(Text,item?); Assembly Start Number(Integer,item?); Cast Unit Type(Integer,item?); Pour Phase(Integer,item?)
- Outputs: Numbering(Numbering Attributes,item)

### Part Attributes
- Type: `GTLink.Components.PartAttributesComponent` · ID: `d410b7dd-1cde-47ea-86a0-38bff11105e6` · authorized: **True** · obsolete: False · support: available
- Part attributes
- Inputs: Name(Text,item?); Profile(Text,item?); Material(Text,item?); Finish(Text,item?); Class(Text,item?); Phase(Integer,item?); UDA(Text,item?)
- Outputs: Attributes(Part Attributes,item)

### Phase Catalog
- Type: `GTLink.Components.PhaseCatalogComponent` · ID: `f48e8ed3-43ad-483a-84a0-6a8727fc490f` · authorized: **True** · obsolete: False · support: available
- Tekla Phase Catalog
- Inputs: —
- Outputs: Phase(Integer,item)

### Plugin Input
- Type: `GTLink.Components.ComponentInputComponent` · ID: `a4c0381c-d1c2-46d1-a555-e9483937575d` · authorized: **True** · obsolete: False · support: available
- Creates input for Tekla plugins from Tekla objects, points and polygons. This should be connected to the 'Component' component. Variable input parameters, zoom 
- Inputs: Input(Generic Data,tree)
- Outputs: Plugin Input(Generic Data,list)

### Plugin Input
- Type: `GTLink.Components.ComponentInputComponentOBSOLETE` · ID: `d586928c-cfe9-412e-8904-3ed54f358660` · authorized: **False** · obsolete: True · support: restricted
- Creates input for Tekla plugins from Tekla objects, points and polygons. This should be connected to the 'Component' component. Variable input parameters, zoom 
- Ports: not described (obsolete/restricted — describe skipped)

### Position
- Type: `GTLink.Components.PositionComponent` · ID: `0801cc85-70cd-41e6-b061-9808f09410a8` · authorized: **True** · obsolete: False · support: available
- Position
- Inputs: Plane(Integer,item?); Plane Offset(Number,item?); Rotation(Integer,item?); Rotation Offset(Number,item?); Depth(Integer,item?); Depth Offset(Number,item?)
- Outputs: Position(Position,item)

### Position
- Type: `GTLink.Components.PositionComponentOBSOLETE` · ID: `5171b2f2-a02a-4ff1-b228-f4b77efef271` · authorized: **False** · obsolete: True · support: restricted
- Position
- Ports: not described (obsolete/restricted — describe skipped)

### Profile Catalog
- Type: `GTLink.Components.ProfileCatalogComponent` · ID: `1ff72490-551c-4d32-a49d-308042f5971d` · authorized: **True** · obsolete: False · support: available
- Tekla Profile Catalog
- Inputs: —
- Outputs: Profile(Text,item)

### Property Catalog
- Type: `GTLink.Components.PropertyCatalogComponent` · ID: `0c4a3695-ab18-40e2-aae1-0e4282561e7d` · authorized: **True** · obsolete: False · support: available
- Browse and pick available report properties and pre-defined UDAs. Then query the properties with the 'Get Property' component.
- Inputs: —
- Outputs: Name(Text,list)

### Rebar Attributes
- Type: `GTLink.Components.RebarAttributesComponent` · ID: `0320fb37-4f78-4c24-bcad-27e44162b59c` · authorized: **True** · obsolete: False · support: available
- Rebar attributes
- Inputs: Name(Text,item?); Size(Text,item?); Grade(Text,item?); Radius(Number,list?); Class(Integer,item?); Prefix(Text,item?); Start Number(Integer,item?); Phase(Integer,item?); UDA(Text,item?)
- Outputs: Attributes(Rebar Attributes,item)

### Reinforcement Catalog
- Type: `GTLink.Components.ReinforcementCatalogComponent` · ID: `2c7ac5d2-3cc0-4014-b20f-642ab0106941` · authorized: **True** · obsolete: False · support: available
- Tekla Reinforcement Catalog - Pick rebar size, grade and bending radius
- Inputs: —
- Outputs: Size(Text,item)

### Shape Catalog
- Type: `GTLink.Components.ShapeCatalogComponent` · ID: `a6a453bd-f9f7-4c95-9d1e-3cbd25d8dbb2` · authorized: **True** · obsolete: False · support: available
- Tekla Shape Catalog - Item shapes
- Inputs: —
- Outputs: Shape(Text,item)

### Splitter Attributes
- Type: `GTLink.Components.SplitterAttributesComponent` · ID: `d83429eb-9879-408d-9d1c-041c9fd6510e` · authorized: **True** · obsolete: False · support: available
- Attributes for a splitter to a rebar set.
- Inputs: Follow Edges(Boolean,item?); Bars Affected(Integer,item?); First Affected Bar(Integer,item?); Split Offset(Number,item?); Stagger Type(Integer,item?); Stagger Offset(Number,item?)
- Outputs: Splitter Attributes(Splitter Attributes,item)

### Surface Attributes
- Type: `GTLink.Components.SurfaceAttributesComponent` · ID: `6a0f39ee-1202-4b75-8499-e22b783579cf` · authorized: **True** · obsolete: False · support: available
- Rebar set leg face or leg surface attributes
- Inputs: Additional Offset(Number,list?); Layer Order(Integer,item?); Flip Bar Side(Boolean,item?); Create Holes(Boolean,item?)
- Outputs: Surface Attributes(Leg Surface Attributes,item)

### Surface Attributes
- Type: `GTLink.Components.SurfaceAttributesComponentOBSOLETE` · ID: `9341a460-a522-4862-913c-aef09eb5b3bb` · authorized: **False** · obsolete: True · support: restricted
- Rebar set leg face or leg surface attributes
- Ports: not described (obsolete/restricted — describe skipped)

### Tail Information Attributes
- Type: `GTLink.Components.WeldTailInformationAttributesComponent` · ID: `42703735-3a14-461e-9a57-9eda4c7b5690` · authorized: **True** · obsolete: False · support: available
- Tail Information Attributes for welds.
- Inputs: NDT Inspection(Integer,item?); Classification(Integer,item?); Strength(Number,item?); Coefficient(Number,item?); Process Type(Integer,item?); Reference Text(Text,item?)
- Outputs: Tail Information(Weld Tail Information Attributes,item)

### Weld Attributes
- Type: `GTLink.Components.WeldAttributesComponentOBSOLETE` · ID: `2195d03f-09c9-4f2a-b5ef-fed1313c7488` · authorized: **False** · obsolete: True · support: restricted
- Attributes for welds.
- Ports: not described (obsolete/restricted — describe skipped)

### Weld Attributes
- Type: `GTLink.Components.WeldAttributesComponent` · ID: `46c9c16a-772e-4528-b1de-e60e2574b29a` · authorized: **True** · obsolete: False · support: available
- Attributes for welds.
- Inputs: Prefix(Text,item?); Type(Integer,item?); Size(Number,item?); Additional Size(Number,item?); Angle(Number,item?); Contour(Integer,item?); Finish(Integer,item?); Root Face(Number,item?); Effective Throat(Number,item?); Root Opening(Number,item?); Increment Amount(Integer,item?); Length(Number,item?); Pitch(Number,item?)
- Outputs: Attributes(Weld Attributes,item)

### Weld Common Attributes
- Type: `GTLink.Components.WeldCommonAttributesComponent` · ID: `17340c66-5616-4772-9c63-10f0b4d46ff4` · authorized: **True** · obsolete: False · support: available
- Common Attributes for welds.
- Inputs: Around(Boolean,item?); Workshop(Boolean,item?); Position(Integer,item?); Shape(Integer,item?); Connect as(Integer,item?); Placement(Integer,item?); Preparation(Integer,item?); Phase(Integer,item?); UDA(Text,item?)
- Outputs: Common Attributes(Weld Common Attributes,item)

## Feedback (1)

### Give Feedback
- Type: `GTLink.Components.FeedbackComponent` · ID: `6d1dce1c-d160-4e8e-a1cc-4352cd754aa1` · authorized: **True** · obsolete: False · support: available
- Opens a form where you can rate and submit feedback for the Grasshopper-Tekla Live Link. This only takes a few minutes and really helps us assess the usefulness
- Inputs: Thanks in advance!(Boolean,item?)
- Outputs: Link Version(Text,item)

## 99 Deprecated (6)

### Get Beam (Deprecated)
- Type: `GTLink.Components.GetBeamComponentOBSOLETE` · ID: `ab8579aa-7304-4730-b497-2f06a01822cb` · authorized: **False** · obsolete: True · support: restricted
- Deprecated - use the Beam param or Deconstruct Beam component
- Ports: not described (obsolete/restricted — describe skipped)

### Get Component (Deprecated)
- Type: `GTLink.Components.GetComponentComponentOBSOLETE` · ID: `64c96a8a-d73e-428f-9fba-bd80ee297a20` · authorized: **False** · obsolete: True · support: restricted
- Deprecated - use the Component param or Deconstruct Component component
- Ports: not described (obsolete/restricted — describe skipped)

### Get Item (Deprecated)
- Type: `GTLink.Components.GetItemComponentOBSOLETE` · ID: `5e476d0c-5f02-4637-a9a2-eb2c15d23a9b` · authorized: **False** · obsolete: True · support: restricted
- Deprecated - use the Item param or Deconstruct Item component
- Ports: not described (obsolete/restricted — describe skipped)

### Get Model Object (Deprecated)
- Type: `GTLink.Components.GetModelObjectComponentOBSOLETE` · ID: `7bdbb9b8-9adb-4bbc-b779-281a8555e2e6` · authorized: **False** · obsolete: True · support: restricted
- Deprecated - use the Model Object param component
- Ports: not described (obsolete/restricted — describe skipped)

### Get Plate or Slab (Deprecated)
- Type: `GTLink.Components.GetPlateComponentOBSOLETE` · ID: `4e1b9415-f9f6-4102-80c1-02b83d7ef270` · authorized: **False** · obsolete: True · support: restricted
- Deprecated - use the Plate param or Deconstruct Plate component
- Ports: not described (obsolete/restricted — describe skipped)

### Get Tekla Point
- Type: `GTLink.Components.GetPointComponentOBSOLETE` · ID: `510fdda8-01a8-45e5-9d1d-b49d99934943` · authorized: **False** · obsolete: True · support: restricted
- Reference a point from Tekla Structures into Grasshopper
- Ports: not described (obsolete/restricted — describe skipped)

## (none) (1)

### Plugin Input
- Type: `GTLink.Types.ComponentInputParam` · ID: `b4725120-b62a-4188-b6e7-ecd0ed361cd5` · authorized: **True** · obsolete: False · support: available
- Tekla component input for e.g. plugins that have non-standard input. Use the 'Plugin Input' component to create input from Tekla objects and points.
- Inputs: Plugin Input(Plugin Input,item)
- Outputs: Plugin Input(Plugin Input,item)
