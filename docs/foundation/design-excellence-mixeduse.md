# Design excellence — futuristic form, real disciplines, mixed-use life

> Correction of approach (2026-12-11, user critique accepted): previous house
> models were ground-floor-only, extruded-box, generic. That is not the standard.
> This layer sets the design ambition the LOD 400 machinery must serve:
> Zaha-Hadid-level parametric fluidity, resolved through structure, fabrication
> and Ugandan codes — art and engineering in the same breath, not afterthoughts.
> "Futuristic" never overrides life-safety, structure, or buildability gates.

## 1. Form ambition (parametric, not decorative)
- **Fluid continuous form:** master surface/loft driven by site flows (pedestrian desire lines, sun/wind, views) — Kangaroo relaxation + LunchBox/Pufferfish panelisation in GH; sliders for curvature, panel size/density, twist, floor-plate deformation.
- **Rationalisation before fabrication:** surface → structural grid (structure follows form, D02 co-authors from G1, not after) → panel types grouped by repetition rules → planar/faired panels with fabrication tolerance budget. Every "wow" curve must survive rationalisation or be redesigned — geometry that cannot be built is a failed gate, however beautiful the render.
- **Multi-storey by default:** stacked programmes, transfer/podium logic, cores, sky gardens; ground-floor-only is a deliberate choice requiring justification, never the default.
- **Identity & art:** integrated art programme (facade media, wayfinding graphics, sculpture courts, mural walls, water/light features) as D01/D10 deliverables with own PartIDs where fabricated — art is modelled, lit, maintained and costed, not pasted on.
- Proof standard: drive-tests (slider sweeps recorded), panel-type count + repetition %, curvature histograms vs fabricator limits, structural plausibility check with engineer at G3 — renders alone pass nothing.

## 2. Mixed-use programme module (amenities are programme, not decoration)
Template: `templates/amenity-mix.csv` + `templates/programme-stack.csv`. Default stack to adapt per site (all areas/adjacencies verified at G0/G3, servicing/fire rules per NBC 2019):

| Level | Uses (examples) | Discipline notes |
|---|---|---|
| Basement | Parking (cars + boda/motorcycle), EV charging, plant, water tanks, waste/recycling, tyre alignment workshop stores | Ventilation/CO, fire separation, flood levels (D03/D04/D07) |
| Ground (street) | **Tyre alignment & auto workshop**, **barber**, salon/beauty, café/bakery, pharmacy/clinic, convenience retail, phone/ICT services, laundromat, bank/agent banking | Shopfront structure, servicing yard access, noise/fume separation from residences above (D04/D07), signage band + art |
| L1 podium | Gym/fitness, co-working, childcare/nursery, food court, library/study, prayer/multipurpose hall, salon (upper) | Daylight, acoustic separation, child-safety, assembly egress |
| L2–L5+ | Residences: studios, 1–4 bed units, family flats, rooftop duplexes | NBC residential requirements, balconies (fluid facade logic), refuse chutes, dual-aspect where possible |
| Roof | Sky garden, outdoor gym/yoga, solar PV array, rainwater harvesting, event terrace, art installations | Wind uplift, waterproofing, maintenance access, fire access points |

Rules:
- **Servicing is design:** loading bay, waste route, workshop fume extraction, barber plumbing falls, clinic sterilisation/waste — D04/D06/D13 co-design from G1; aesthetics that block servicing fail G3.
- **Fire/compartmentation:** commercial↔residential separation, escape stairs/cores per NBC 2019 + fire report evidence (D07 owns), workshop fuel/oil storage rules — no open-plan romanticism across fire lines.
- **Acoustic/privacy:** tyre workshop and gym never directly under bedrooms without transfer zone + acoustic design (D04); barber/salon plumbing stacks aligned vertically in riser zones.
- **Programme sliders (GH):** `SLD_Floors`, `SLD_PodiumH`, unit mix %, amenity areas, parking ratio, panel density — every change re-runs envelope + structural grid + cost (QS D12) feedback before acceptance.
- **Inclusion:** step-free routes everywhere public goes (D08), shaded arcades for Kampala sun/rain, seating, drinking water points, breastfeeding/feeding room, prayer room — amenities are dignity infrastructure.

## 3. Discipline rules that shape the form (not checklists after)
- Structure (D02): fluid facade grid = primary structure logic or secondary skin on a legible frame — state which, engineer signs the load path at G3 (Elgon lesson: structure never after form).
- MEP (D04–D06): riser/core zones fixed in concept massing; fluid ceilings still need duct paths, sprinkler coverage logic, maintenance access panels (modelled, D16).
- Fabrication (D11): panelisation limits (max sheet, transport module, lifting) are sliders in the same GH definition — the form learns its limits during design, not at tender.
- QS (D12): every programme slider change reprices elemental cost by PartID groups; futuristic ≠ unaffordable-by-surprise (report cost/m² by system at each gate).

## 4. Drive, access & circulation — first-class, designed first (added after critique: the redo had no drive at all)
A futuristic hub that cars, bodas, trucks and tankers cannot enter, circulate and leave is a sculpture, not a building. Access is a G1 driver equal to form:
- **Entries/exits:** separate entry and exit (min 2 access points on the far frontage for fuel/energy hubs — Physical Planning (Fuel Stations) Regs 2022 SI 31/2022: accesses ≥200 m from junction centre where right turn required, corner kept access-free; UNRA no-objection). Every vehicle programme (tyre alignment drive-through bays, service bays, car wash, tanker offload, fire appliance) gets a drawn, swept-path-tested route — not an arrow on a diagram.
- **One-way loop:** entry → canopy/islands or workshop bays → exit, with pedestrian routes separated by kerbs/islands (raised kerbs ≥400 mm except at driveway crossings), shade for boda/bicycle parking, accessible bays at the door.
- **Tankers & trucks:** delivery route clear of customers (separate rear/service access where possible), turning templates checked at LOD200, canopy clearance ≥5.5 m, island spacing ≥7.5 m rows / islands 1.0–1.5 m wide, pumps ≥5.5 m from building openings (best-practice + US EAS 977 engineering at LOD200+).
- **Ground plane is architecture:** forecourt surfacing, drainage falls to oil–water separator, bollards, signage/pylon sightlines from the road — modelled layers (roads/forecourt/parking) with the same PartID discipline as the building. The canonical pilot is Stabex Hub 100×100 (`docs/stabex-energy-hub-100x100/`): 02_ROADS / 03_FORECOURT / 06_PARKING layers, wave canopy 40×20 m, LOD100 verified, LOD200 swept-paths next.
- **Servicing drive ≠ customer drive:** waste, LPG cage, genset, water tanks and workshop stores served without crossing pedestrian desire lines.

## 5. Presentation standard (fixes "terrible PR")
- Every concept issue ships: hero visual + section-perspective showing stack/services, panelisation diagram, programme stack diagram, drive-test log — not just renders.
- Repo/PR presentation: concept image at top of README, design-ambition section before process, testing gaps stated proudly (quality signal, not weakness).
- Renders are communication, never verification: numeric read-backs rule (Elgon precedent).
