---
name: LOD 400 masterplan intake
description: Use when turning estate/villa brochure PDFs (D:\drone\MASTERPLANS) or similar floor-plan sources into a design brief — classifies reliability, extracts typologies, flags gaps, never promotes marketing dimensions to fabrication geometry.
---

# Masterplan intake (G0)

Index: `docs/lod400-workfloor/masterplans/INDEX.md` (84 PDFs classified A–D).
Template: `docs/lod400-workfloor/templates/masterplan-intake.csv`.

## Steps
1. Confirm file path + page count; classify reliability: survey > issued drawing > sales brochure > marketing image.
2. Extract text layer first; image-only pages → render + vision, mark every number `UNVERIFIED-OCR`.
3. Fill intake row: typology, unit mix, stated areas (labelled STATED), structural/finish hints *only if printed*.
4. `Gaps_NotShown` is mandatory: sections, structure, connections, tolerances, foundations, services — write `GAP` explicitly, never infer sizes.
5. Reuse prior readings (memory #45 Adani North Park) instead of re-extracting; record source memory/file.
6. HUMAN accepts brief at G0 before any massing. Behaviour on ambiguity: stop and ask, don't guess (Elgon Concept D precedent).

## Output
Intake CSV row + 1-page brief note in the project folder. Nothing from intake may enter a BOM, part register, or GH slider default without G1/G2 verification.
