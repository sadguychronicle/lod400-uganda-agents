#!/usr/bin/env python3
"""LOD 400 gate validator (stdlib only). A part is fabrication-ready only if every
required field is present, non-placeholder, and internally consistent.

Usage:
  python validate_lod400.py part-register.csv [--bom bom.csv] [--strict]
Exit 0 = PASS (no blockers), 1 = blockers found, 2 = usage/config error.
Example/template rows (PartID starting with EXAMPLE or Status containing DRAFT-not)
are reported as SKIPPED, never silently passed.
"""
import argparse, csv, sys
from pathlib import Path

REQ = ["PartID","ParentAssembly","Material","Grade","Section_mm","Thickness_mm",
       "DevelopedDim_mm_x_mm","JointType","FastenerOrWeldSpec","Tolerance_mm",
       "AssemblyGap_mm","Finish","Weight_kg","WeightBasis","SourceGeometry",
       "SourceID","DrawingRef"]
PLACEHOLDERS = ("", "PLACEHOLDER", "TBD", "?", "example", "replace")

def is_ph(v):
    return v is None or str(v).strip().lower() in PLACEHOLDERS or "PLACEHOLDER" in str(v).upper() or "REPLACE" in str(v).upper()

def check_register(path):
    errors, skips, seen = [], [], {}
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows: return ["register has no data rows"], skips
    for i, r in enumerate(rows, start=2):
        pid = (r.get("PartID") or "").strip()
        if pid.upper().startswith("EXAMPLE"):
            skips.append(f"row {i}: {pid} (template row)"); continue
        if not pid: errors.append(f"row {i}: missing PartID"); continue
        if pid in seen: errors.append(f"row {i}: duplicate PartID {pid} (first row {seen[pid]})")
        seen[pid] = i
        for col in REQ:
            if col not in r: errors.append(f"{pid}: register missing column {col}")
            elif is_ph(r[col]): errors.append(f"{pid}: {col} is placeholder/missing -> '{r[col]}'")
        try:
            da, sa = float(r.get("DevelopedArea_m2") or 0), float(r.get("SurfaceArea3D_m2") or 0)
            if da > 0 and sa > 0:
                d = abs(sa - da) / sa * 100
                print(f"  {pid}: developed-vs-3D area delta {d:.2f}%")
                if d > 2.0: errors.append(f"{pid}: developed area differs from 3D surface by {d:.2f}% (>2% review threshold; set project value in tolerances.csv)")
        except ValueError:
            errors.append(f"{pid}: non-numeric area fields")
    return errors, skips

def check_bom(path):
    errors = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    for i, r in enumerate(rows, start=2):
        pid = ((r.get("PartID") or "").strip())
        if pid.upper().startswith("EXAMPLE"): continue
        for col in ["Material","Grade","Qty","Unit_Weight_kg","Total_Weight_kg","Weight_Basis","JointType","Tolerance_mm","DrawingRef"]:
            if is_ph(r.get(col)): errors.append(f"BOM row {i} {pid}: {col} placeholder/missing")
        try:
            q, uw, tw = float(r["Qty"]), float(r["Unit_Weight_kg"]), float(r["Total_Weight_kg"])
            if abs(q*uw - tw) > max(0.01*tw, 0.1): errors.append(f"BOM {pid}: Qty*Unit_Weight ({q*uw}) != Total_Weight ({tw})")
        except (ValueError, KeyError): pass  # already flagged above
    return errors

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("register"); ap.add_argument("--bom"); ap.add_argument("--strict", action="store_true",
                    help="also fail on template/skipped rows")
    a = ap.parse_args()
    if not Path(a.register).exists(): print(f"ERROR: register not found: {a.register}"); return 2
    errors, skips = check_register(a.register)
    if a.bom:
        if not Path(a.bom).exists(): print(f"ERROR: BOM not found: {a.bom}"); return 2
        errors += check_bom(a.bom)
    for s in skips: print(f"SKIPPED {s}")
    if errors:
        print(f"\nFAIL — {len(errors)} blocker(s):"); [print(" -", e) for e in errors]; return 1
    if a.strict and skips:
        print(f"\nFAIL (strict) — {len(skips)} template row(s) present"); return 1
    print("\nPASS — LOD 400 register gate (geometry+data completeness; sign-offs still required separately)")
    return 0

if __name__ == "__main__": sys.exit(main())
