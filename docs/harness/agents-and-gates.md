# Agents & gates — the harness contract

## Roles (fresh context per unit, file-disjoint, evidence-only reports)

| Role | Who (default) | Owns | Never |
|---|---|---|---|
| **Orchestrator** (this session) | OpenCode main agent | Gates, routing, integration, design-log/state/memory, final report | Trusting a worker's "done" |
| **Researcher** | Claude or Gemini via OpenCLI (`prompts/`) | Primary-source research w/ citations (LOD/LOIN, codes, vendor APIs) | Inventing values; uncited claims |
| **Reviewer (cross-model)** | The model that did *not* produce the work (ChatGPT reviews Claude's spec, Claude reviews ChatGPT's plan, …) | Adversarial pass: missing LOIN columns, wrong units, unproven plugins | Editing the work under review |
| **Modeler** | OpenCode + Rhino/GH MCP (MCP4Rhino on Rhino 8 preferred for Tekla lane; RhinoAI/Rhino 9 alternative — live-verify) | `.3dm` + `.gh`, sliders, bake w/ user text | Baking to wrong doc/layer; placeholder LOD 400 |
| **Architectural modeler (ArchiCAD lane)** | ArchiCAD 27 + Tapir (JSON/MCP inspection) / GH–Archicad Live Connection where version-matched | Architectural BIM, zones/stories QA, IFC export sets | Promising Live Connection on Start Edition; fabricating from zones |
| **Detailer** | OpenCode + Tekla live link / Open API | Fabrication model, connections, drawings, numbering, DSTV | Modify-components without Tekla undo awareness |
| **Checker** | IDEA StatiCa (IOM/Checkbot) + Karamba where apt | Connection/member/RCS adequacy — engineer still signs | Presenting checks as certification |
| **Verifier** | `scripts/validate_lod400.py` + Rhino read-back + screenshot | Mechanical gates (below) | AI-judged passes |

Routing defaults (swap per availability/cost; record every swap in the log):
- Spec/plan → Claude (long-form, careful) → ChatGPT adversarial review.
- Bulk research → ChatGPT Deep Research / Gemini Deep Research via OpenCLI.
- Code/scripts → Codex or OpenCode worker, Claude/Code review after.
- Geometry → local agent only (MCP is local; cloud models give instructions, they don't hold Rhino).
- Escalation: effort first, then model; ≤3 dispatches/unit; spec/env failures retry same tier (see research §5).

## Gates G0–G7 (a gate = criteria + evidence on disk + log entry)

| Gate | Name | Exit evidence (all required) | HUMAN approval |
|---|---|---|---|
| G0 | Intake | Source file logged (path, SHA/page count), reliability class (survey/brochure/marketing), brief sheet in `templates/masterplan-intake.csv` | Brief accepted |
| G1 | LOD 100–200 massing | Rhino solids, envelope read-back, screenshot | Concept/direction chosen |
| G2 | LOD 300 specific | Sliders drive all dims (drive-test recorded), units mm verified in live doc | — |
| G3 | LOD 350 coordination | Interfaces w/ adjacent systems modelled, clashes checked (findings logged, not stamped) | Coordination sign-off |
| G4 | Rationalisation | Panels/parts rationalised to fabricable set, repetition grouped, `part-register.csv` drafted | Fabrication route chosen |
| G5 | **LOD 400 fabrication** | Every part: PartID, material/grade, section, developed dims, tolerance+gap, joint spec, assembly pos, finish, weight+basis, source ID, drawing ref; `validate_lod400.py` PASS; unroll area checks; DSTV/DXF per part | **Engineer + fabricator sign-off on tolerances/materials** |
| G6 | Documentation | Drawings register complete, BOM CSV, assembly/erection sequence, assumptions+risk register exported | Drawing issue approved |
| G7 | Handover | Export package read-back (units mm, IDs survive, no scaling), state.json + log closed, memory summary stored | Release |

Gate discipline (from deep research §5): criteria frozen *before* the unit
starts; verifier ≠ author; a gate that cannot run = failed gate, never a pass;
failed gate → fix env/spec first, retry ≤3, then park with explicit state.

## Self-prompting (before every unit — distilled from your AEC skill)

1. Domain chain? Arch → Struct → Fab → Site — which link am I in, what's upstream/downstream?
2. Interoperability? Rhino↔GH↔Tekla↔IDEA↔IFC — which hop, which format, do IDs/GUIDs survive?
3. Geometric truth? Units/tolerance/origin read *live*, not remembered?
4. Fabrication reality? Tolerance, material, machine, joint, lifting/transport, erection sequence?
5. LOIN completeness? Geometric + alphanumeric + documentation — which column is empty?
6. Code/standard? Region + material + element — and who signs it off (not me)?
7. Human factor? Access, ergonomics, wayfinding/circadian where spatial?
8. Verification? What read-back/screenshot/validator output proves this unit — planned before doing it?

Full checklist version: `self-prompting-protocol.md`.
