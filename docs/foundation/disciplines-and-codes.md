# Disciplines & codes — who owns what, and what law applies (Uganda-first)

> A LOD 400 package touching only architecture+structure is incomplete.
> Every project registers ALL applicable disciplines at G0 (template:
> `templates/discipline-register.csv`); "not applicable" needs a reason, not silence.
> ⚠️ Legal layer below is a *research starting point* (2026-12-10, secondary sources).
> At G0 the project must verify against gazetted/official texts (NBRB, ULS, UNBS)
> and record exact citations in `templates/code-compliance-register.csv`.
> Agents never certify compliance — licensed professionals do.

## 1. Discipline matrix (minimum set; add project-specific rows)

| # | Discipline | Owns (LOD 400 deliverables) | Interfaces it must close |
|---|---|---|---|
| D01 | Architecture / spatial design | Plans/sections, envelope, finishes spec, accessibility design | Structure grid, MEP routes, fire compartments |
| D02 | Structural engineering | Load path, frame/slab sizing, connections design intent, foundation design | Geotech, fabrication connections, tolerances with D11 |
| D03 | Geotechnical / civil & foundations | Site investigation, bearing/settlement, foundation+anchorage design | Structure, drainage, roads/external works |
| D04 | Building services MEP — mechanical/HVAC | Ventilation/AC loads, ductwork fab/spools, plant sizing | Ceilings/structure penetrations, electrical loads, controls |
| D05 | Electrical & ICT | Distribution, containment, lighting design (incl. circadian where specified), earthing/lightning | Fire alarm interfaces, plant power |
| D06 | Plumbing / public health | Water/drainage sizing, pipework fab, sanitary ware | Structure penetrations/sleeves, waterproofing |
| D07 | Fire safety engineering | Compartmentation, escape design, detection/suppression specs, fire report inputs | Architecture egress, structure fire resistance, MEP cause-and-effect |
| D08 | Accessibility / universal design | Step-free routes, sanitary/access provisions, signage/wayfinding | Architecture, external works, landscape |
| D09 | Landscape & external works | Levels, drainage, paving, planting (species/soil/water demands) | Civil, irrigation/plumbing, maintenance access |
| D10 | Interiors & FF&E | Fit-out geometry, joinery fab drawings, furniture/M&E coordination | Structure/MEP ceilings, fire/material compliance |
| D11 | Fabrication / DfMA | Shop drawings, nesting, tolerances, lifting/transport/erection sequence | Structure connections, architect finishes, site logistics |
| D12 | Quantity surveying / cost | Elemental cost plan tied to PartIDs/BOM, variation control | All design disciplines (rates need data) |
| D13 | Construction planning & management | 4D sequence, temporary works, craneage, QA/inspection plan | Fabrication delivery order, site tolerances |
| D14 | Environmental & sustainability | Energy/water/carbon assessments, materials EPDs, waste plan | MEP sizing, material choices (D11/D10) |
| D15 | Legal / permits / compliance | Permit strategy, code register, approvals, title/zoning constraints | Every discipline's deliverables (gate evidence) |
| D16 | FM / asset management | AIM data (ISO 19650-3): warranties, maintainable locations, access panels | MEP/fabrication maintainability, handover docs |

## 2. Uganda legal/code layer (corrected 2026-12-10 from GLM primary-source research + MiMo Claw gazette/OCR extraction — still verify at G0)

> ⚠️ **Correction to earlier drafts:** "National Building Code 2024" is **Kenya's** code (Kenya NCA). Uganda's is the **National Building Code 2019, S.I. 51/2019** (code made 2 Oct 2018 per its own text; Parts incl. fire precautions/means of escape/warning, structural inspections, drainage/stormwater, building appliances/electrical power). Do not cite "NBC 2024" for Uganda anywhere.

- **Building Control Act 2013 (Act No. 10 of 2013, now Cap. 136 revised) + Building Control Regulations 2020 (S.I. 3/2020) + Building Control (Amendment) Act 2026 (Act No. 2 of 2026 per gazette OCR)**: building permits via building committees; complex/public structures need geotech + hydrological reports, NEMA certificate of environmental/social assessment, OSH Commissioner acknowledgement, traffic impact assessment, energy-efficiency certificate (Reg. 22(2)); permits time-bound (commence ≤12 months, complete ≤60 months); inspections + occupation certification. Regulator: **National Building Review Board (NBRB)**.
- **Fire safety**: no standalone "fire safety report" instrument in S.I. 3/2020 — fire evidence enters via the Form 2 permit application attachments and S.I. 51/2019 fire Parts; Police Fire Department confirmation appears in NBRB guidance. D07 owns the exact evidence set per project — verify with NBRB at G0, don't assume the old label.
- **Planning**: Physical Planning Act **2010** (not 2015); development permission from Physical Planning Committee is a Form 2 attachment.
- **Professional registration** (signing professional per discipline recorded at G0; bodies/Acts per GLM+MiMo): Architects Registration Board — **ARB Cap. 297**; Engineers Registration Board — **ERB Cap. 299** (Engineers Registration Act 1969 lineage); Surveyors Registration Board — **SRB Cap. 275**; building committees/inspectors under Cap. 136. Agents prepare; registrants sign.
- **Referenced technical standards** (adopt per project EIR, confirm current editions): structural Eurocodes/BS suites as adopted in Ugandan practice, UNBS standards (e.g. FDUG series for flag colours — Elgon precedent: *no official RGB/Pantone exists, never invent*), KEBS/BS electrical & plumbing codes where specified. Record edition+year — "BS 5950" without edition is not a citation.
- **Planning/zoning, environmental (NEMA EIA where triggered), occupational safety, public health** — D15 screens applicability per site; negative scopes recorded with reasons.

## 3. Code-compliance workflow (feeds every gate)

G0: code register opened — each applicable code/standard/clause → discipline owner → design response → evidence → checker.
G2/G3: preliminary code-style checks (findings only) logged as BCF issues.
G5: fabrication package may not pass while a *safety* clause is `Open` without engineer sign-off recorded.
G6/G7: compliance evidence archived in Published state with the drawing/BOM set; occupation-stage inspections are client-side obligations flagged in handover notes.
Template: `templates/code-compliance-register.csv`.
