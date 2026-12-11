# LOD 400 for Uganda — Agentic Workfloor

![CI](https://github.com/sadguychronicle/lod400-uganda-agents/actions/workflows/validate.yml/badge.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Status: preparation](https://img.shields.io/badge/status-preparation%20%2F%20testing%20needed-orange.svg)

A reusable, evidence-gated agentic harness that takes Ugandan building projects from
brochure/concept (LOD 100–200) through coordinated design (LOD 300/350) to
**fabrication-ready LOD 400** — Rhino/Grasshopper + Tekla + IDEA StatiCa, driven by
multiple AI agents under deterministic gates. Built in Uganda, for Ugandan practice:
National Building Code **2019** (S.I. 51/2019), Building Control Act Cap. 136 +
Regulations S.I. 3/2020, NBRB permit regime, ARB/ERB/SRB registration.

> **One rule:** nothing is LOD 400 until a gate proves it. Agent claims are verified
> mechanically (validator + read-backs) and cross-reviewed by a different model/human.

## Why this exists
- LOD 400 is widely misunderstood as "very detailed". Per BIMForum/AIA E201: detail
  sufficient for **fabrication, assembly, installation** — and per ISO 19650/EN 17412
  LOIN, it must be specified per element/purpose as geometry + alphanumeric data +
  documentation. This repo encodes that honestly.
- Ugandan specifics matter: e.g. Uganda's code is **NBC 2019** — "NBC 2024" is Kenya's.
  Getting jurisdiction wrong is exactly the failure mode agents must be gated against.
- Brochure/masterplan PDFs are LOD 100 intake only — never fabrication input.

## Design ambition — futuristic, mixed-use, multi-storey
Generic ground-floor boxes are not the standard here. The workfloor targets
**Zaha-Hadid-level parametric fluidity resolved through engineering**: master
surfaces driven by site flows, rationalised to fabricable panels, with structure
co-authoring the form from G1 — never decoration after the fact, never a render
that cannot be built.

![Programme stack schematic](assets/programme-stack.svg)

Programmes stack real life: basement parking/EV/plant · ground-floor tyre
alignment & auto workshop, barber, salon, café, clinic, retail · L1 gym,
co-working, childcare, food court · residences above · roof gardens, solar,
rainwater and integrated art. **Drive/access is designed first**: separate
entry/exit, one-way circulation, tanker/service routes kept clear of customers,
swept paths for car/boda/truck/tanker. Servicing, fire compartmentation and
acoustics are designed in from the first massing — see
`docs/foundation/design-excellence-mixeduse.md` and
`templates/amenity-mix.csv` / `programme-stack.csv`.

**Canonical pilot: Stabex Energy Hub 100×100** (Uganda fuel/energy hub with wave
canopy, forecourt loop, service bays, LPG, SI 31/2022 fuel-station compliance) —
`docs/pilot-stabex-hub.md`. The official GH–Tekla example definition was also
walked node-by-node (377 nodes) via MCP4Rhino: `docs/tekla-example-walkthrough.md`.

## Quick start
```bash
git clone https://github.com/sadguychronicle/lod400-uganda-agents.git
cd lod400-uganda-agents
python scripts/validate_lod400.py templates/part-register.csv --bom templates/bom.csv
python -m unittest discover -s tests -v
```
Requirements: Python ≥3.10 (validator/tests, stdlib only). Full toolchain (Rhino 8/9,
Grasshopper, Tekla 2026, IDEA StatiCa) is documented per-gate — see `docs/`.

## How it works — gates G0–G7
| Gate | Exit evidence |
|---|---|
| G0 Intake | Source+reliability logged, discipline register (D01–D16), code register vs gazetted texts, LOIN table, CDE naming/status |
| G1 Massing | Rhino solids, envelope read-back (mm), screenshot |
| G2 LOD 300 | Live units/tolerance, slider drive-test, zero GH errors |
| G3 LOD 350 | Interfaces modelled, clash findings as BCF issues |
| G4 Rationalisation | Part register drafted, unroll tool proven on test part |
| G5 **LOD 400** | Every part: PartID, material/grade, developed dims, tolerance+gap, joint/fastener spec, weight+basis, source ID, drawing ref · validator PASS · DSTV read-back · **engineer + fabricator sign-off** |
| G6 Documentation | Drawing register, BOM, erection sequence, assumptions/risk register |
| G7 Handover | Export read-back (mm, IDs survive), release |

Agents: OpenCode orchestrator (local) + Claude/ChatGPT/Gemini/GLM/MiMoClaw via
OpenCLI/browser as researcher & cross-model reviewer (author never passes own work).
Skills in `.opencode/skills/` (MCP/Agent-Skills spec format).

## Repository map
- `docs/foundation/` — ISO stack (19650-1…6, 7817, EN 17412, IFC, 23386/23387…), agent/AI governance (IEC 42001/23894, MCP 2026-07-28), disciplines & Uganda codes, detail-checking protocol, **BIM element mapping (ArchiCAD ↔ IFC ↔ GH–Tekla components ↔ LOD 400 data)**
- `docs/mcp4rhino-tekla-inventory.md` — live-dumped one-by-one inventory of all 196 Grasshopper–Tekla components (144 live with ports) from MCP4Rhino on Rhino 8
- `docs/harness/` — agent roles, model routing, gates, self-prompting protocol
- `templates/` — BOM, part register, tolerances, LOIN table, discipline/code registers, gate checklist
- `scripts/validate_lod400.py` — deterministic LOD 400 gate validator
- `docs/masterplans/INDEX.md` — classified intake index (brochures → briefs)
- `docs/preparation-checklist.md` — live readiness status

## ⚠️ Areas that need testing (contributions welcome)
This is a preparation/testing-stage project. **Please help test / verify:**
1. **Tekla proof** — install GH–Tekla Link 1.22.1 (Tekla 2026, `SetDotNetRuntime→NETFramework`), run the shipped example `.gh`, read back PartIDs/GUIDs; also smoke-test the Python TeklaMCPServer route.
2. **Unroll/nest proof** — protocol defined in `preparation-checklist.md` (test plate, hole/area tolerances, nesting utilisation). LunchBox/Pufferfish unroll are authorised but **not yet verified** for LOD 400.
3. **Gazetted-text verification** — NBC 2019 (S.I. 51/2019) + BCR 2020 (S.I. 3/2020) clause-by-clause against official PDFs; open discrepancies flagged in the code register.
4. **Rhino MCP live re-verification** — MCP4Rhino 0.7.5 (port 4010) and/or McNeel RhinoAI on Rhino 8/9, plugin inventory per session (never trust remembered tool names/ports).
5. **IDEA StatiCa IOM/Checkbot** — connection/member checks as *findings for engineer sign-off*, never certification.
6. **Validator edge cases** — add failing/passing fixtures (duplicate PartIDs, placeholder leaks, BOM arithmetic, area deltas).
7. **Cross-model review** — adversarial reviews of gate criteria (whoever didn't write it reviews it).
8. **Futuristic form rationalisation** — fluid-surface → panel repetition %, curvature vs fabricator limits, structural plausibility with engineer sign-off at G3; mixed-use fire/servicing separation (workshop/café/gym vs residences) per NBC 2019.

See a gap? Open an issue with the `testing` template, or a PR with evidence (read-back numbers, screenshots, validator output).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). Short version: evidence over opinion, frozen gate criteria before building, no invented dimensions/tolerances/clauses (`UNVERIFIED` is a valid, respected status), licensed professionals sign safety/legal items — agents never certify.

## Licence
MIT — see [LICENSE](LICENSE). Standards referenced (ISO, EN, BIMForum, DSTV) remain © their publishers; this repo contains original harness material and summaries, not standard texts.

## Acknowledgements
Built with multi-model research (Claude, ChatGPT, Gemini, GLM, MiMoClaw via OpenCLI),
primary sources (BIMForum, ISO, Trimble/Tekla, McNeel, NBRB), and a working Ugandan pilot pipeline.
