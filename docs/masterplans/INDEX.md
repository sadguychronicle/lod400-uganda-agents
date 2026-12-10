# MASTERPLANS index — `D:\drone\MASTERPLANS` (84 PDFs audited 2026-12-10)

> ⚠️ Reliability rule: brochures are marketing documents (LOD 100 at best).
> Areas/dims inside may be approximate, aspirational, or for a different
> variant. Intake extracts *typology intent* and flags gaps — it never
> promotes brochure numbers into fabrication geometry. A dimension becomes
> design input only after G0 human acceptance + later survey/spec confirmation.

## Pipeline (skill `lod400-masterplan-intake`)
1. **Classify** (this index) → 2. **Extract** text/tables/floor-plan pages →
3. Fill `../templates/masterplan-intake.csv` (typology, unit mix, stated areas,
   structural hints, finishes, **gaps/not-shown**) → 4. G0 brief review →
5. Parametric massing in Rhino/GH (G1–G2) → only then detailing (G3–G5).
Extractors: PDF text layer first; scanned/image pages → render + vision read,
numbers marked `UNVERIFIED-OCR` until human-checked.

## A. Villa / bungalow typologies (primary intake pool)
La Rosa I–VI (`Brochure_La Rosa-II.pdf`, `La_Rosa-II_MASTER_PLAN.pdf`,
`La Rosa III…`, `La-Rosa-2-at-Villanova…`, `Final-La-Violeta…`, `La Tilia Floor Plan…`,
`dp_amaranta4_floor_plan.pdf`), Villanova La Quinta, AR3 Spring Villa Layouts,
Contemporary Villa, Hillside Standalone Villas, Meyer Mansion, Villas del Bosque,
Shrimay/Kiyan Bungalows, One Alam Jaya, Broadleaf, `original.pdf`–`original (8).pdf`
(unidentified — identify at intake; `original (5).pdf` = **Adani North Park
Shantigram 89pp, already read** — 4BHK Classic/Modern styles, memory #45;
reuse that reading, don't re-extract blindly).

## B. Estate / apartment programmes
Dar Global AIDA Oceana/LookBook (`AIDA-fp*.pdf`), Emaar Golf Lane floor plans,
Emami City, TILAL Al Furjan, Orchards Pavilion Villas, Pristina, **LDA Apartment
Typology Booklet** (structured typology data — highest-value intake after Adani),
O-Class Riviera deck plan L14, La Vie, LINC, McMongle, Astellia, LuxTierraViva,
CG-Hanford, Jay Flight Bungalow 2024, Hann Mai, Kayan/kaybe, unnamed `Brochure*.pdf` set.

## C. Fabrication/product literature (feed G4–G5 material/joint choices)
**Cemintel Facades & Cladding Design Guide 2023** (cladding systems),
**Halfen FS-24** (fixing/channel systems), stone-fixings catalogue (Haz/SF),
Everwood/exterior-wall-cladding/Linarte brochures, **National Masonry VIC
BMDG Book 1** (structural/fire/acoustic masonry), EN Fassaden Katalog 2021.
Treat as *candidate* systems — properties need datasheet-level confirmation at G4.

## D. Noise — exclude from intake (keep on disk, don't migrate)
`2025_wayne_county_delinquent_tax_liens.pdf`, `RUBIS-GAS-PRICE-POSTER-2024-1.pdf`,
`Spotify…apk`, `pdfcoffee…woodworking…`, re-aching-modox youth PDF, solar-evaporation
paper, `GOVPUB-D-PURL…`, `ICU+OPD+Staff house images.pdf` (images only — only if a
health-project brief ever needs it, then G0-classify properly).
`share/2-IXM-CR_v5.pdf` — unclassified, identify before any use.

## What a brochure does NOT contain (flag, never invent)
Plate/section sizes · connection types · fasteners/welds · tolerances/gaps ·
foundation/anchorage · structural sizes or loads · services routes · tolerances
of any kind. If the intake sheet needs one, the value is `GAP — requires spec/survey/engineer`.
