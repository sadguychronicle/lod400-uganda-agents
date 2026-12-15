# Native Archicad add-on — CreateWalls (Uganda fork of Tapir)

Goal: a **native** (in-app, like Graphisoft's own AC30 MCP) Archicad add-on exposing
Tapir-style JSON commands — here extended with the missing **CreateWalls** (and the
pattern for Beams) so agents can model walls/beams natively, click-drag parity via API.

## What was reverse-engineered (evidence-first, REA-style)
- Black-box probes of live AC29+Tapir: `API.CreateElements`/`API.CreateElement` → not found;
  Tapir creation set = Columns/Slabs/Zones/Polylines/Objects/Meshes/Labels only.
- Tapir source (local copy) read: `CreateElementsCommandBase` execution flow, `CreateSlabs/Columns`
  schemas, wall field names in `ElementCommands.cpp` SetDetails (begC/endC/height/offset/thickness/thickness1).
- Official DevKit AC29.3000 `Element_Basics.cpp::CreateBasicStraightWall`: GetDefaults → set
  begC/endC/angle/referenceLineLocation/flipped/modelElemStructureType/thickness/relativeTopStory/height → ACAPI_Element_Create.

## Change (this patch)
`archicad29-createwalls.patch` — 3 files vs upstream Tapir `archicad-addon`:
1. `ElementCreationCommands.hpp` — `CreateWallsCommand` declaration
2. `ElementCreationCommands.cpp` — schema `{wallsData:[{begCoordinate,endCoordinate,thickness?,height?,floorInd?}]}` + SetTypeSpecificParameters (DevKit wall fields)
3. `AddOnMain.cpp` — `RegisterCommand<CreateWallsCommand>(elementCommands, "1.3.2", …)`
CMake globs `Sources/**` (CONFIGURE_DEPENDS) so no CMake edit needed. Beams: same base class with
`API_BeamID`/`"beamsData"` once beam field names are verified from DevKit headers (next step).

## Build (blocked here 2026-12-15: no MSVC toolset — BuildTools shell only, no vcvars/cl)
1. Install VS2022 C++ workload (multi-GB, admin):
   `winget install Microsoft.VisualStudio.2022.BuildTools --override "--add Microsoft.VisualStudio.Workload.VCTools --includeRecommended --quiet --wait"`
   or VS Installer GUI → Desktop development with C++.
2. CMake: `python -m pip install cmake` (done here: 4.5.1) or VS-bundled CMake.
3. DevKit AC29.3000 WIN (15 MB): https://github.com/GRAPHISOFT/archicad-api-devkit/releases/download/29.3000/API.Development.Kit.WIN.29.3000.zip → extract; use its `Support` folder as devkit dir.
4. Copy Tapir `archicad-automation` tree, apply patch (`git apply archicad29-createwalls.patch` in `archicad-addon/`), then:
   `cmake -S . -B build-ac29 -G "Visual Studio 17 2022" -A x64 -DAC_API_DEVKIT_DIR=<devkit>/Support -DAC_VERSION=29`
   `cmake --build build-ac29 --config Release`
5. Install built `TapirAddOn_AC29_Win.apx` via Archicad Add-On Manager (replace stock Tapir AC29), restart Archicad.
6. Verify: Tapir `CreateWalls` via our MCP `create_walls` tool (confirm=true) → GUID returned → `GetAllElements` count increments → preview image.

## MCP side (already live)
`mcp/archicad-uganda-mcp` tool `create_walls(walls=[{beg:[x,y],end:[x,y],thickness?,height?}], confirm=true)`
calls TapirCommand.CreateWalls — fails cleanly ("command not found") until the rebuilt add-on is installed.
