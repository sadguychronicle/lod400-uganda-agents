# Serious detail checking — beyond "model looked right"

> Principle (Bicameral/architect-loop pattern): checks are frozen *before*
> building, run mechanically where possible, and a checker who authored the
> work cannot pass it. "Looks correct" is a FAIL.

## Check layers (run in this order; evidence path recorded per check)

1. **Mechanical/validator** — `validate_lod400.py`: PartID uniqueness/presence, required alphanumeric fields, placeholder hunt, BOM arithmetic, developed-vs-3D area delta. Extend per project (units scale test: re-measure one part after every export hop).
2. **Geometric integrity** — solids valid/closed where required, no open shells in fab parts, panel curvature/planarity vs fabricator limits, developed dims vs 3D (area, perimeter, hole positions), nesting grain/kerf rules, identical-part grouping.
3. **Cross-discipline coordination (LOD 350→400)** — common origin/grid/levels confirmed *in writing* before clashes; clash sets run discipline-pair by discipline-pair (ARCH×STR, STR×MEP, MEP×MEP, FAB×STR connections, ceilings voids, risers, penetrations/sleeves tagged before pours); every clash → BCF issue with owner+disposition (fixed / formally accepted), zero silent merges. Placeholder elements removed before submission.
4. **Connection & tolerance audit** — every joint: type, fasteners/weld spec+size, edge distances, access for tightening/welding, tolerance stack-up (fab + erection + foundation), movement/thermal joints sized, lifting points + transport module breaks, erection sequence clearance (crane, temporary bracing).
5. **Code & legality audit** — clause-by-clause vs `code-compliance-register.csv`: egress/fire, accessibility, sanitation, structural references with editions, permit-stage evidence present. Safety clauses `Open` block G5.
6. **Numbers audit** — weights recomputed independently (density × developed volume/area) on a sample + all unique parts; BOM↔register↔drawings↔DSTV counts reconciled by PartID; QS elemental totals trace to PartIDs.
7. **Document audit** — drawing register complete (every PartID appears on ≥1 drawing), revisions/status codes correct, CDE state legal (nothing Published without named approver), assumptions register lists every PLACEHOLDER still open with owner.

## Sampling rule for "serious" checking
100% mechanical checks (validator, counts, clash) + **unique-part deep check**:
every *unique* part type gets one full manual detail audit (geometry+joint+tolerance+weight+drawing) even if repeated 500×. Repetition multiplies errors — it doesn't excuse them.

## Failure handling
Fail → BCF/issue with evidence → fix → re-run **whole affected layer** (not just the fixed item) → checker ≠ author re-verifies. Three failed rounds on one unit = park the gate, escalate per harness triage (spec/env/capability), record in design-log. A gate that cannot run = failed gate.
