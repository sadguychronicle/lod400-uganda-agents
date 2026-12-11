# Tekla example definition — node-by-node walk (MCP4Rhino, Rhino 8)

File: GrasshopperTeklaLinkExample_2026.1.22.1.gh · **377 nodes** · dumped via gh_inspect_document compact paging.

## Group (313)
Scribble×44, Group×31, Number Slider×27, Beam×6, Column×4, Rebar×4, Beam 2Pt×4, Item×4, Plate×3, Tekla Point×3, Component×3, Panel×2, Numbering Attributes×2, Extrude Beams×2, Part Attributes×2, Pad Footing×2, Strip Footing×2, Deforming Attributes×2, Bent Plate×2, Rebar Group×2, Cover Attributes×2, Rebar Attributes×2, Construct UDA×2, Deconstruct Beam×2, Deconstruct Plate×2, Expand Part Attributes×2, Expand Position×2, Expand Numbering Attributes×2, Expand Deforming Attributes×2, Expand UDAs×2, Get UDA Value×2, Component Catalog×2, Assembly×2, Cast Unit×2, Deconstruct Component×2, Deconstruct Assembly×2, Get Assembly×2, Get All UDAs×2, Group Attributes×2, Convert to Brep×2, Convert to Mesh×2, Get Coordinate System×2, Get Father×2, Get Children×2, Property Catalog×2, Reinforcement Catalog×2, Shape Catalog×2, Material Catalog×2, Profile Catalog×2, Auto Value List×2, Lofted Plate×2, Lofted Slab×2, Modify Beam×2, Modify Rebar Group×2, Set Attributes×2, Modify Plate×2, Modify Item×2, Set UDAs×2, Modify Single Bar×2, Model Object×2, Tekla Line×2, C Arc×2, C Circle×2, C Line×2, C Plane×2, C Point×2, C Polycurve×2, Tekla Face×2, Tekla Polyline×2, Slab×1, Graph Mapper×1, Get Object By Guid×1, Phase Catalog×1, Plugin Input×1, Deconstruct Item×1, Set Phase×1, Property Modifier×1, End Detail×1, Splitter×1, End Detail Attributes×1, Cranking Attributes×1, Lapping Attributes×1, Modifier Attributes×1, Splitter Attributes×1, Create Profile×1, Weld Common Attributes×1, Tail Information Attributes×1, Weld×1, Tekla Object Pipeline×1, Bolt×1, Grid×1, Add to Assembly×1, Attach to Part×1, Chamfer Corner×1, Chamfer Edge×1, Fitting×1, Part Cut×1, Plane Cut×1, Construction Object×1, Surface Treatment×1, Grid Plane×1, Color Display×1, Distance Display×1, Mesh Display×1, Point Display×1, Polyline Display×1, Text Display×1, Create Base Point×1, Set Base Point×1, Weld Attributes×1, Position×1, Hooks Attributes×1, Hook Attributes×1, Guideline Attributes×1, Surface Attributes×1, Bolt Attributes×1, Bolt Position×1, Bolt Group Attributes×1, Bolt Hole Attributes×1, Create Filter×1, Multi-Section Profile×1, Calculate Rotation×1, Chamfer×1, Get Filter Expression×1, Modify Lofted Plate×1, Modify Bent Plate×1, Split Beam×1, ​Rebar Set×1, Expand Object×1, Tekla Bounding Box×1, Get Property×1, Profile Contour×1, Create Shape×1

- `Slab` (CreateSlabComponent) in=6 out=1
- `Group` (GH_Group) in=0 out=0
- `Size` (GH_NumberSlider) in=0 out=1
- `Divisions` (GH_NumberSlider) in=0 out=1
- `X` (GH_NumberSlider) in=0 out=1
- `Y` (GH_NumberSlider) in=0 out=1
- `Z` (GH_NumberSlider) in=0 out=1
- `Graph Mapper` (GH_GraphMapper) in=1 out=1
- `Divisions` (GH_NumberSlider) in=0 out=1
- `Height` (GH_NumberSlider) in=0 out=1
- `Width` (GH_NumberSlider) in=0 out=1
- `Thickness` (GH_NumberSlider) in=0 out=1
- `X` (GH_NumberSlider) in=0 out=1
- `Y` (GH_NumberSlider) in=0 out=1
- `Z` (GH_NumberSlider) in=0 out=1
- `Beam` (CreateSteelBeamComponent) in=6 out=1
- `Beam` (CreateSteelBeamComponent) in=6 out=1
- `Column` (CreateSteelColumnComponent) in=6 out=1
- `Column` (CreateSteelColumnComponent) in=6 out=1
- `Beam` (CreateConcreteBeamComponent) in=6 out=1
- `Beam` (CreateConcreteBeamComponent) in=6 out=1
- `Column` (CreateConcreteColumnComponent) in=6 out=1
- `Column` (CreateConcreteColumnComponent) in=6 out=1
- `Panel` (CreatePanelComponent) in=6 out=1
- `Panel` (CreatePanelComponent) in=6 out=1
- `Numbering Attributes` (NumberingAttributesComponent) in=6 out=1
- `Numbering Attributes` (NumberingAttributesComponent) in=6 out=1
- `Extrude Beams` (ExtrudeBeamsComponent) in=6 out=1
- `Extrude Beams` (ExtrudeBeamsComponent) in=6 out=1
- `Part Attributes` (PartAttributesComponent) in=7 out=1
- `Part Attributes` (PartAttributesComponent) in=7 out=1
- `Pad Footing` (CreatePadFootingComponent) in=6 out=1
- `Pad Footing` (CreatePadFootingComponent) in=6 out=1
- `Strip Footing` (CreateStripFootingComponent) in=6 out=1
- `Strip Footing` (CreateStripFootingComponent) in=6 out=1
- `Deforming Attributes` (DeformingAttributesComponent) in=10 out=1
- `Deforming Attributes` (DeformingAttributesComponent) in=10 out=1
- `Bent Plate` (CreateBentPlateComponent) in=6 out=1
- `Bent Plate` (CreateBentPlateComponent) in=6 out=1
- `Length` (GH_NumberSlider) in=0 out=1
- `X` (GH_NumberSlider) in=0 out=1
- `Y` (GH_NumberSlider) in=0 out=1
- `Floors` (GH_NumberSlider) in=0 out=1
- `Z` (GH_NumberSlider) in=0 out=1
- `Width` (GH_NumberSlider) in=0 out=1
- `Floor height` (GH_NumberSlider) in=0 out=1
- `Divisions` (GH_NumberSlider) in=0 out=1
- `Divisions` (GH_NumberSlider) in=0 out=1
- `Rebar` (CreateSingleRebarComponent) in=5 out=1
- `Rebar` (CreateSingleRebarComponent) in=5 out=1
- `Rebar Group` (CreateRebarGroupComponent) in=7 out=1
- `Rebar Group` (CreateRebarGroupComponent) in=7 out=1
- `Cover Attributes` (CoverAttributesComponent) in=6 out=1
- `Cover Attributes` (CoverAttributesComponent) in=6 out=1
- `Rebar Attributes` (RebarAttributesComponent) in=9 out=1
- `Rebar Attributes` (RebarAttributesComponent) in=9 out=1
- `Construct UDA` (ConstructUDAComponent) in=3 out=1
- `Construct UDA` (ConstructUDAComponent) in=3 out=1
- `Deconstruct Beam` (DeconstructBeamComponent) in=1 out=7
- `Deconstruct Beam` (DeconstructBeamComponent) in=1 out=7
- `Deconstruct Plate` (DeconstructPlateComponent) in=1 out=6
- `Deconstruct Plate` (DeconstructPlateComponent) in=1 out=6
- `Expand Part Attributes` (ExpandPartAttributesComponent) in=1 out=7
- `Expand Part Attributes` (ExpandPartAttributesComponent) in=1 out=7
- `Expand Position` (ExpandPositionComponent) in=1 out=6
- `Expand Position` (ExpandPositionComponent) in=1 out=6
- `Expand Numbering Attributes` (ExpandNumberingAttributesComponent) in=1 out=6
- `Expand Numbering Attributes` (ExpandNumberingAttributesComponent) in=1 out=6
- `Expand Deforming Attributes` (ExpandDeformingAttributesComponent) in=1 out=10
- `Expand Deforming Attributes` (ExpandDeformingAttributesComponent) in=1 out=10
- `Expand UDAs` (ExpandUDAsComponent) in=1 out=3
- `Expand UDAs` (ExpandUDAsComponent) in=1 out=3
- `Get UDA Value` (GetUDAValueComponent) in=3 out=1
- `Get UDA Value` (GetUDAValueComponent) in=3 out=1
- `Component Catalog` (ComponentCatalogComponent) in=0 out=1
- `Component Catalog` (ComponentCatalogComponent) in=0 out=1
- `Assembly` (CreateAssemblyComponent) in=6 out=1
- `Assembly` (CreateAssemblyComponent) in=6 out=1
- `CastUnit` (CreateCastUnitComponent) in=6 out=1
- `CastUnit` (CreateCastUnitComponent) in=6 out=1
- `Deconstruct Component` (DeconstructComponentComponent) in=1 out=6
- `Deconstruct Component` (DeconstructComponentComponent) in=1 out=6
- `Deconstruct Assembly` (DeconstructAssemblyComponent) in=1 out=5
- `Deconstruct Assembly` (DeconstructAssemblyComponent) in=1 out=5
- `Get Assembly` (GetAssemblyComponent) in=2 out=1
- `Get Assembly` (GetAssemblyComponent) in=2 out=1
- `Get All UDAs` (GetAllUDAsComponent) in=1 out=1
- `Get All UDAs` (GetAllUDAsComponent) in=1 out=1
- `Group Attributes` (RebarGroupAttributesComponent) in=5 out=1
- `Group Attributes` (RebarGroupAttributesComponent) in=5 out=1
- `Convert to Brep` (ConvertToBrepComponent) in=2 out=1
- `Convert to Brep` (ConvertToBrepComponent) in=2 out=1
- `Convert to Mesh` (ConvertToMeshComponent) in=2 out=1
- `Convert to Mesh` (ConvertToMeshComponent) in=2 out=1
- `Get Coordinate System` (GetCoordinateSystemComponent) in=2 out=2
- `Get Coordinate System` (GetCoordinateSystemComponent) in=2 out=2
- `Get Father` (GetFatherComponent) in=1 out=1
- `Get Father` (GetFatherComponent) in=1 out=1
- `Get Children` (GetChildrenComponent) in=1 out=1
- `Get Children` (GetChildrenComponent) in=1 out=1
- `Property Catalog` (PropertyCatalogComponent) in=0 out=1
- `Property Catalog` (PropertyCatalogComponent) in=0 out=1
- `Reinforcement Catalog` (ReinforcementCatalogComponent) in=0 out=1
- `Reinforcement Catalog` (ReinforcementCatalogComponent) in=0 out=1
- `Shape Catalog` (ShapeCatalogComponent) in=0 out=1
- `Shape Catalog` (ShapeCatalogComponent) in=0 out=1
- `Material Catalog` (MaterialCatalogComponent) in=0 out=1
- `Material Catalog` (MaterialCatalogComponent) in=0 out=1
- `Profile Catalog` (ProfileCatalogComponent) in=0 out=1
- `Profile Catalog` (ProfileCatalogComponent) in=0 out=1
- `Auto Value List` (AutoValueListComponent) in=1 out=1
- `Auto Value List` (AutoValueListComponent) in=1 out=1
- `Lofted Plate` (CreateLoftedPlateComponent) in=6 out=1
- `Lofted Plate` (CreateLoftedPlateComponent) in=6 out=1
- `Lofted Slab` (CreateLoftedSlabComponent) in=6 out=1
- `Lofted Slab` (CreateLoftedSlabComponent) in=6 out=1
- `Beam 2Pt` (CreateConcreteBeam2PtComponent) in=7 out=1
- `Beam 2Pt` (CreateConcreteBeam2PtComponent) in=7 out=1
- `Beam 2Pt` (CreateSteelBeam2PtComponent) in=7 out=1
- `Beam 2Pt` (CreateSteelBeam2PtComponent) in=7 out=1
- `Modify Beam` (ModifyBeamComponent) in=7 out=1
- `Modify Beam` (ModifyBeamComponent) in=7 out=1
- `Modify Rebar Group` (ModifyRebarGroupComponent) in=8 out=1
- `Modify Rebar Group` (ModifyRebarGroupComponent) in=8 out=1
- `Set Attributes` (SetComponentAttributeComponent) in=3 out=1
- `Set Attributes` (SetComponentAttributeComponent) in=3 out=1
- `Modify Plate` (ModifyPlateComponent) in=6 out=1
- `Modify Plate` (ModifyPlateComponent) in=6 out=1
- `Modify Item` (ModifyItemComponent) in=8 out=1
- `Modify Item` (ModifyItemComponent) in=8 out=1
- `Set UDAs` (SetUDAComponent) in=2 out=1
- `Set UDAs` (SetUDAComponent) in=2 out=1
- `Modify Single Bar` (ModifySingleRebarComponent) in=6 out=1
- `Modify Single Bar` (ModifySingleRebarComponent) in=6 out=1
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Beam` (TeklaBeamParam) in=1 out=1
- `Beam` (TeklaBeamParam) in=1 out=1
- `Item` (TeklaItemParam) in=1 out=1
- `Item` (TeklaItemParam) in=1 out=1
- `Plate` (TeklaPlateParam) in=1 out=1
- `Plate` (TeklaPlateParam) in=1 out=1
- `Tekla Point` (TeklaPointParam) in=1 out=1
- `Tekla Point` (TeklaPointParam) in=1 out=1
- `Component` (TeklaComponentParam) in=1 out=1
- `Component` (TeklaComponentParam) in=1 out=1
- `Model Object` (TeklaModelObjectParam) in=1 out=1
- `Model Object` (TeklaModelObjectParam) in=1 out=1
- `Rebar` (TeklaRebarParam) in=1 out=1
- `Rebar` (TeklaRebarParam) in=1 out=1
- `Tekla Line` (TeklaLineParam) in=1 out=1
- `Tekla Line` (TeklaLineParam) in=1 out=1
- `C Arc` (TeklaControlArcParam) in=1 out=1
- `C Arc` (TeklaControlArcParam) in=1 out=1
- `C Circle` (TeklaControlCircleParam) in=1 out=1
- `C Circle` (TeklaControlCircleParam) in=1 out=1
- `C Line` (TeklaControlLineParam) in=1 out=1
- `C Line` (TeklaControlLineParam) in=1 out=1
- `C Plane` (TeklaControlPlaneParam) in=1 out=1
- `C Plane` (TeklaControlPlaneParam) in=1 out=1
- `C Point` (TeklaControlPointParam) in=1 out=1
- `C Point` (TeklaControlPointParam) in=1 out=1
- `C Polycurve` (TeklaControlPolycurveParam) in=1 out=1
- `C Polycurve` (TeklaControlPolycurveParam) in=1 out=1
- `Tekla Face` (TeklaFaceParam) in=1 out=1
- `Tekla Face` (TeklaFaceParam) in=1 out=1
- `Tekla Polyline` (TeklaPolylineParam) in=1 out=1
- `Tekla Polyline` (TeklaPolylineParam) in=1 out=1
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Tekla Point` (TeklaPointParam) in=1 out=1
- `Length` (GH_NumberSlider) in=0 out=1
- `Floors` (GH_NumberSlider) in=0 out=1
- `Width` (GH_NumberSlider) in=0 out=1
- `Floor height` (GH_NumberSlider) in=0 out=1
- `Divisions` (GH_NumberSlider) in=0 out=1
- `Divisions` (GH_NumberSlider) in=0 out=1
- `Group` (GH_Group) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Get Object By Guid` (GetObjectByGuid) in=1 out=1
- `Phase Catalog` (PhaseCatalogComponent) in=0 out=1
- `Plugin Input` (ComponentInputComponent) in=3 out=1
- `Deconstruct Item` (DeconstructItemComponent) in=1 out=6
- `Set Phase` (SetPhaseComponent) in=3 out=1
- `Plate` (CreatePlateComponent) in=6 out=1
- `Property Modifier` (CreateRebarSetPropertyModifierComponent) in=5 out=1
- `End Detail` (CreateRebarSetEndDetailComponent) in=5 out=1
- `Splitter` (CreateRebarSetSplitterComponent) in=4 out=1
- `End Detail Attributes` (EndDetailAttributesComponent) in=6 out=1
- `Cranking Attributes` (CrankingAttributesComponent) in=8 out=1
- `Lapping Attributes` (LappingAttributesComponent) in=4 out=1
- `Modifier Attributes` (PropertyModifierAttributesComponent) in=5 out=1
- `Splitter Attributes` (SplitterAttributesComponent) in=6 out=1
- `Create Profile` (CreateProfileComponent) in=4 out=1
- `Weld Common Attributes` (WeldCommonAttributesComponent) in=9 out=1
- `Tail Information Attributes` (WeldTailInformationAttributesComponent) in=6 out=1
- `Weld` (CreateWeldComponent) in=7 out=1
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Scribble` (GH_Scribble) in=0 out=0
- `Tekla Object Pipeline` (ObjectPipeline) in=4 out=1
- `Bolt` (CreateBoltComponentOBSOLETE) in=7 out=1
- `Grid` (CreateGridComponent) in=5 out=1
- `Add to Assembly` (AddToAssemblyComponent) in=2 out=1
- `Attach to Part` (CreateBooleanAddComponent) in=2 out=2
- `Chamfer Corner` (CreateCornerChamferComponent) in=3 out=1
- `Chamfer Edge` (CreateEdgeChamferComponent) in=10 out=2
- `Fitting` (CreateFittingComponent) in=4 out=2
- `Part Cut` (CreateBooleanCutComponent) in=3 out=2
- `Plane Cut` (CreateCutPlaneComponent) in=3 out=2
- `Component` (CreateComponentComponentOBSOLETE3) in=3 out=1
- `Construction Object` (CreateConstructionObjectComponent) in=3 out=1
- `Surface Treatment` (CreateSurfaceTreatmentComponent) in=8 out=1
- `Grid Plane` (CreateGridPlaneComponent) in=6 out=1
- `Color Display` (ColorDisplayComponent) in=2 out=0
- `Distance Display` (DistanceDisplayComponent) in=3 out=0
- `Mesh Display` (MeshDisplayComponent) in=2 out=0
- `Point Display` (PointDisplayComponent) in=2 out=1
- `Polyline Display` (PolylineDisplayComponent) in=3 out=0
- `Text Display` (TextDisplayComponent) in=3 out=0
- `Create Base Point` (CreateBasePointComponent) in=11 out=1
- `Set Base Point` (SetBasePointComponent) in=2 out=1
- `Weld Attributes` (WeldAttributesComponent) in=13 out=1
- `Position` (PositionComponent) in=6 out=1
- `Hooks Attributes` (HooksAttributesComponent) in=10 out=1
- `Hook Attributes` (HookAttributesComponent) in=5 out=1
- `Guideline Attributes` (GuidelineAttributesComponent) in=10 out=1
- `Surface Attributes` (SurfaceAttributesComponent) in=4 out=1
- `Bolt Attributes` (BoltAttributesComponentOBSOLETE) in=7 out=1
- `Bolt Position` (BoltPositionComponent) in=9 out=1
- `Bolt Group Attributes` (BoltGroupAttributesComponent) in=3 out=1
- `Bolt Hole Attributes` (BoltHoleAttributesComponent) in=5 out=1
- `Create Filter` (CreateFilterComponent) in=2 out=1
- `Multi-Section Profile` (CreateProfileMultiSectionComponent) in=5 out=1
- `Calculate Rotation` (CalculateRotationComponent) in=2 out=1
- `Chamfer` (ChamferAttributesComponent) in=5 out=1
- `Get Filter Expression` (GetFilterExpressionComponent) in=1 out=3
- `Modify Lofted Plate` (ModifyLoftedPlateComponent) in=7 out=1
- `Modify Bent Plate` (ModifyBentPlateComponent) in=7 out=1
- `Split Beam` (SplitBeamComponent) in=2 out=2
- `Item` (CreateSteelItemComponent) in=7 out=1
- `Item` (CreateConcreteItemComponent) in=7 out=1
- `​Rebar Set` (CreateRebarSetComponent) in=7 out=1
- `Expand Object` (ExpandObjectPropertiesComponent) in=1 out=0
- `Tekla Bounding Box` (BoundingBoxComponent) in=3 out=1
- `Get Property` (GetReportPropertyComponent) in=4 out=1
- `Profile Contour` (ProfileContour) in=3 out=2
- `Create Shape` (CreateShapeComponent) in=3 out=1

## (ungrouped) (131)
Group×44, Relay×7, Point×6, List Item×6, Line×6, Multiplication×5, Construct Point×4, Divide Curve×4, Loft×4, Division×3, Addition×3, Unit Z×3, Move×3, Integer×3, Graph Mapper×2, Rectangular×2, Explode×2, Circle CNR×2, Brep Join×2, Join Curves×2, Simplify Curve×2, Linear Array×2, Curve×2, Panel×2, Deconstruct×1, Range×1, Unit X×1, Unit Y×1, Path Mapper×1, Rectangle×1, Evaluate Curve×1, Brep Edges×1, PolyLine×1, Clean Tree×1

- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Centerline` (GH_Group) in=0 out=0
- `Intervals` (GH_Group) in=0 out=0
- `Inner diameters` (GH_Group) in=0 out=0
- `Outer diameters` (GH_Group) in=0 out=0
- `Brep Item Cooling Tower` (GH_Group) in=0 out=0
- `Grid` (GH_Group) in=0 out=0
- `Beams` (GH_Group) in=0 out=0
- `Plates` (GH_Group) in=0 out=0
- `Click to highlight points in Tekla Structures` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Slabs` (GH_Group) in=0 out=0
- `Columns` (GH_Group) in=0 out=0
- `Graph Mapper` (GH_GraphMapper) in=1 out=1
- `Graph Mapper` (GH_GraphMapper) in=1 out=1
- `Construct Point` (Component_ConstructPoint) in=3 out=1
- `Rectangular` (Component_RectangularGrid) in=5 out=2
- `Division` (Operator_Division) in=2 out=1
- `Explode` (Component_ExplodeCurve) in=2 out=2
- `Deconstruct` (Component_DeconstructPoint) in=1 out=3
- `Point` (Param_Point) in=1 out=1
- `List Item` (Component_ListItemVariable) in=3 out=4
- `Construct Point` (Component_ConstructPoint) in=3 out=1
- `Addition` (Component_VariableAddition) in=2 out=1
- `Range` (Component_Range) in=2 out=1
- `Unit Z` (Component_UnitVectorZ) in=1 out=1
- `Line` (Component_Line) in=2 out=1
- `Addition` (Component_VariableAddition) in=2 out=1
- `Addition` (Component_VariableAddition) in=2 out=1
- `Construct Point` (Component_ConstructPoint) in=3 out=1
- `Construct Point` (Component_ConstructPoint) in=3 out=1
- `Move` (Component_Move) in=2 out=2
- `Unit X` (Component_UnitVectorX) in=1 out=1
- `Divide Curve` (Component_DivideCurve) in=3 out=3
- `Line` (Component_Line) in=2 out=1
- `Unit Y` (Component_UnitVectorY) in=1 out=1
- `Move` (Component_Move) in=2 out=2
- `Line` (Component_Line) in=2 out=1
- `Divide Curve` (Component_DivideCurve) in=3 out=3
- `Point` (Param_Point) in=1 out=1
- `Point` (Param_Point) in=1 out=1
- `Move` (Component_Move) in=2 out=2
- `Line` (Component_Line) in=2 out=1
- `Divide Curve` (Component_DivideCurve) in=3 out=3
- `Point` (Param_Point) in=1 out=1
- `Unit Z` (Component_UnitVectorZ) in=1 out=1
- `List Item` (Component_ListItemVariable) in=3 out=2
- `Line` (Component_Line) in=2 out=1
- `Path Mapper` (GH_PathMapper) in=1 out=1
- `List Item` (Component_ListItemVariable) in=3 out=2
- `Line` (Component_Line) in=2 out=1
- `Point` (Param_Point) in=1 out=1
- `Rectangle` (Component_Rectangle) in=4 out=2
- `List Item` (Component_ListItemVariable) in=3 out=1
- `Divide Curve` (Component_DivideCurve) in=3 out=3
- `Integer` (Param_Integer) in=1 out=1
- `Integer` (Param_Integer) in=1 out=1
- `Grid` (GH_Group) in=0 out=0
- `Columns` (GH_Group) in=0 out=0
- `Slabs` (GH_Group) in=0 out=0
- `Beams` (GH_Group) in=0 out=0
- `Integer` (Param_Integer) in=1 out=1
- `Circle CNR` (Component_CircleCNR) in=3 out=1
- `Circle CNR` (Component_CircleCNR) in=3 out=1
- `Brep Item Cooling Tower` (GH_Group) in=0 out=0
- `Multiplication` (Component_VariableMultiplication) in=2 out=1
- `Multiplication` (Component_VariableMultiplication) in=2 out=1
- `Loft` (Component_LoftSurface) in=2 out=1
- `Loft` (Component_LoftSurface) in=2 out=1
- `Evaluate Curve` (Component_EvaluateCurve) in=2 out=3
- `List Item` (Component_ListItemVariable) in=3 out=2
- `List Item` (Component_ListItemVariable) in=3 out=2
- `Loft` (Component_LoftSurface) in=2 out=1
- `Loft` (Component_LoftSurface) in=2 out=1
- `Brep Join` (Component_BrepJoin) in=1 out=2
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Rectangular` (Component_RectangularGrid) in=5 out=2
- `Division` (Operator_Division) in=2 out=1
- `Relay` (GH_Relay) in=1 out=1
- `Group` (GH_Group) in=0 out=0
- `Relay` (GH_Relay) in=1 out=1
- `Division` (Operator_Division) in=2 out=1
- `Relay` (GH_Relay) in=1 out=1
- `Relay` (GH_Relay) in=1 out=1
- `Relay` (GH_Relay) in=1 out=1
- `Brep Join` (Component_BrepJoin) in=1 out=2
- `Brep Edges` (Component_BRepEdges) in=1 out=3
- `Join Curves` (Component_JoinCurves) in=2 out=1
- `Simplify Curve` (Component_SimplifyCurve) in=3 out=2
- `Explode` (Component_ExplodeCurve) in=2 out=2
- `Linear Array` (Component_ArrayLinear) in=3 out=2
- `Unit Z` (Component_UnitVectorZ) in=1 out=1
- `Relay` (GH_Relay) in=1 out=1
- `Relay` (GH_Relay) in=1 out=1
- `Linear Array` (Component_ArrayLinear) in=3 out=2
- `Grid` (GH_Group) in=0 out=0
- `Columns` (GH_Group) in=0 out=0
- `Slabs` (GH_Group) in=0 out=0
- `Beams` (GH_Group) in=0 out=0
- `Point` (Param_Point) in=1 out=1
- `Curve` (Param_Curve) in=1 out=1
- `PolyLine` (Component_Polyline) in=2 out=1
- `Simplify Curve` (Component_SimplifyCurve) in=3 out=2
- `Join Curves` (Component_JoinCurves) in=2 out=1
- `Curve` (Param_Curve) in=1 out=1
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Group` (GH_Group) in=0 out=0
- `Metric units` (GH_Panel) in=1 out=1
- `Default profiles and grades` (GH_Panel) in=1 out=1
- `Clean Tree` (GH_CleanTreeComponent) in=4 out=1
- `Multiplication` (Component_VariableMultiplication) in=2 out=1
- `Multiplication` (Component_VariableMultiplication) in=2 out=1
- `Multiplication` (Component_VariableMultiplication) in=2 out=1

## Columns (12)
Number Slider×2, Concatenate×2, Control Knob×2, Position×2, Column×2, Integer×2

- `Column Thickness` (GH_NumberSlider) in=0 out=1
- `Concatenate` (Component_Concatenate) in=3 out=1
- `Rotation` (GH_DialKnob) in=1 out=1
- `Position` (PositionComponentOBSOLETE) in=3 out=1
- `Column` (CreateConcreteColumnComponent) in=6 out=1
- `Integer` (Param_Integer) in=1 out=1
- `Column Thickness` (GH_NumberSlider) in=0 out=1
- `Concatenate` (Component_Concatenate) in=3 out=1
- `Rotation` (GH_DialKnob) in=1 out=1
- `Position` (PositionComponentOBSOLETE) in=3 out=1
- `Column` (CreateConcreteColumnComponent) in=6 out=1
- `Integer` (Param_Integer) in=1 out=1

## Slabs (12)
Number Slider×4, Position×2, Offset×2, Integer×2, Slab×2

- `Position` (PositionComponentOBSOLETE) in=3 out=1
- `Offset` (GH_NumberSlider) in=0 out=1
- `Offset` (Component_OffsetCurve) in=4 out=1
- `Slab Thickness` (GH_NumberSlider) in=0 out=1
- `Integer` (Param_Integer) in=1 out=1
- `Position` (PositionComponentOBSOLETE) in=3 out=1
- `Offset` (GH_NumberSlider) in=0 out=1
- `Offset` (Component_OffsetCurve) in=4 out=1
- `Slab Thickness` (GH_NumberSlider) in=0 out=1
- `Integer` (Param_Integer) in=1 out=1
- `Slab` (CreateSlabComponent) in=6 out=1
- `Slab` (CreateSlabComponent) in=6 out=1

## Beams (7)
Profile×2, Beam×2, Beam 2Pt×1, Number Slider×1, Part Attributes×1

- `Beam2Pt` (CreateSteelBeam2PtComponent) in=7 out=1
- `Class` (GH_NumberSlider) in=0 out=1
- `Part Attributes` (PartAttributesComponent) in=7 out=1
- `Profile` (ProfileCatalogComponent) in=0 out=1
- `Beam` (CreateConcreteBeamComponent) in=6 out=1
- `Profile` (ProfileCatalogComponent) in=0 out=1
- `Beam` (CreateConcreteBeamComponent) in=6 out=1

## Plates (3)
4Point Surface×2, Plate×1

- `4Point Surface` (Component_4PointSurface) in=4 out=1
- `4Point Surface` (Component_4PointSurface) in=4 out=1
- `Plate` (CreatePlateComponent) in=6 out=1

## Grid (3)
Grid×3

- `Grid` (CreateGridComponentOBSOLETE2) in=4 out=1
- `Grid` (CreateGridComponentOBSOLETE2) in=4 out=1
- `Grid` (CreateGridComponent) in=5 out=1

## Centerline (1)
Line×1

- `Line` (Param_Line) in=1 out=1

## Click to highlight points in Tekla Structures (1)
Tekla Point×1

- `Point` (PointDisplayComponent) in=2 out=1

## Inner diameters (1)
Number×1

- `Number` (Param_Number) in=1 out=1

## Outer diameters (1)
Number×1

- `Number` (Param_Number) in=1 out=1

## Intervals (1)
Number×1

- `Number` (Param_Number) in=1 out=1

## Brep Item Cooling Tower (1)
Item×1

- `Item` (CreateConcreteItemComponent) in=7 out=1
