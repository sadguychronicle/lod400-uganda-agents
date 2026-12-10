# ISO information structure — the proper skeleton under LOD 400

> LOD numbers alone are not an information structure. This doc wires the
> workfloor gates (G0–G7) to ISO 19650 + EN 17412-1 so every deliverable has
> an ID, a status, a purpose, and a checkable LOIN. Sources in research doc §6 + §8 addendum.

## 1. The standards stack (what each one actually does)

| Standard | Role in this workfloor |
|---|---|
| **ISO 19650-1** | Concepts/principles: information need, CDE, minimum-sufficient principle. Why we specify LOIN per purpose instead of "LOD 400 everywhere". |
| **ISO 19650-2** | Delivery phase: EIR → response/BEP → appointment → MIDP/TIDP → production in CDE → exchange at milestones → close-out. Our G0–G7 map onto this (below). |
| **ISO 19650-3** | Operational phase: asset information (AIM), triggers for updates — post-handover LOD 500/as-built feeding FM. |
| **ISO 19650-4** | Information exchange quality: completeness/correctness/coherence checks at each exchange — the formal home of our gate checks. |
| **ISO 19650-5** | Security-minded approach: who may see/change what — relevant because agents drive logged-in browsers/accounts. |
| **EN 17412-1** (LOIN) | The method: split need into **geometric** (detail, dimensionality, location, appearance, parametric behaviour), **alphanumeric**, **documentation** — specify each per element/purpose/milestone. Never abbreviate to a single number. |
| **ISO 7817-1** | LOIN vocabulary/required aspects per milestone (used by BIMForum 2025 for LOD 350/400: complex detail, accurate 3D, absolute location, accurate geometry). |
| **ISO 16739 (IFC)** | Machine-readable exchange of geometry+properties; IFC4/4.3, MVDs (Reference/Coordination/Design Transfer). BCF for issues. |
| **Classification** | Uniclass 2015 (elements/systems/products) or OmniClass — pick ONE in the EIR/BEP per project; PartID scheme must embed or map to it. |

## 2. Gate ↔ ISO 19650-2 mapping (frozen criteria live here)

| Workfloor | ISO 19650-2 activity | Key artifacts produced |
|---|---|---|
| G0 Intake | Assessment of need; EIR response planning | Brief, reliability class, **pre-appointment BEP**, risk register |
| G1–G2 | Mobilisation; production (WIP state) | Task plans, models in WIP, LOIN tables per element |
| G3 | Coordination (Shared state) | Clash/interface reports, BCF issues, updated TIDP |
| G4–G5 | Fabrication production + checks | Part register, drawings, IFC/DSTV, exchange-ready packages |
| G6 | Information exchange milestone | Exchange package via CDE **Published** state, status-coded |
| G7 | Close-out / handover | AIM-ready archive, lessons, as-built trigger list (→ ISO 19650-3) |

## 3. CDE states & container discipline (adopt verbatim on every project)

States: **Work in progress → Shared → Published → Archive.** Nothing jumps
WIP→Published. Every container (model, drawing, CSV, DSTV set) gets:
- **Naming:** `<Project>-<Originator>-<Level/Zone>-<Type>-<Role>-<Number>` (field convention agreed in BEP; keep our `PartID`/`DrawingRef` inside it).
- **Status code:** single project-wide convention, e.g. S0 WIP, S1/S2 shared-for-review, A1/A2 approved, AB as-built — *define the table in the project BEP and never reuse a code with a second meaning*.
- **Revision:** P01, P02 (preliminary) → C01, C02 (contract/published) — increments only at exchanges.
- **Approval gate:** named role (not "the agent") moves Shared→Published. Agents prepare; humans publish.

## 4. LOIN tables (the anti-overmodelling tool)

One row per element class × milestone × purpose. Columns:
`Element | Milestone (G#) | Purpose/use | Geometric: detail/dimensionality/location/appearance/parametric | Alphanumeric properties (named list) | Documentation (named list) | Checking method`
Template: `../templates/loin-table.csv`. Example logic: a CFM stud is LOD 350 for coordination (geometry+interfaces, no screws) but LOD 400 for a 4D install-sequence mockup (screws appear) — *purpose decides*, per BIMForum. LOD 400 rows must list fasteners/welds, tolerances and fabrication data explicitly; if a column is empty, the element is not LOD 400, whatever its geometry looks like.

## 5. Exchange checks (ISO 19650-4, our G5/G6 mechanical core)

Completeness (all LOIN rows present?) · Correctness (validator + read-backs: units, IDs, areas, weights) · Coherence (model ↔ drawings ↔ BOM ↔ DSTV agree; PartIDs match everywhere). Failure of any one = failed exchange, returned to WIP with BCF issues — never patched silently in Published state.
