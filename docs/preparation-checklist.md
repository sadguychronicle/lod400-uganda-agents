# Preparation checklist — readiness before first pilot G0

Status key: ✅ done (evidence on disk) · 🔶 ready-to-run (assets in hand, needs a session) · ⏳ blocked (named, with unblock time) · ❌ not started

## A. Agent fleet & powered project workspaces
| Item | Status | Evidence / next action |
|---|---|---|
| OpenCLI bridge (daemon+extension) | ✅ | doctor green 2026-12-10, Profile w3tktj2d |
| ChatGPT project powered | ✅ | "DETAILS LAB - LOD 400 Workfloor" g-p-6b1afde9e4188191af576aa0af791574 + brief Source |
| GLM project powered | ✅ | chat.z.ai project "DETAILS LAB - LOD 400 Workfloor" created (Instructions = PROJECT-BRIEF), selected in composer |
| GLM report secured | ✅ | research/glm-LOD400_Fabrication_Workfloor_Uganda.docx (70 KB) + glm-docx-extracted.txt (107k chars) |
| Gemini | ✅ | ask+detail runs saved (research/gemini-*) |
| Claude formal review + project | ⏳ | Free limit resets **tomorrow 02:40** (banner verified). At reset: send prompt2, extract via browser slices, create Claude Project with brief |
| MiMo Claw | ⏳ | Programmes 1+2 complete+exported; free compute quota exhausted 2026-12-10 (timer ≠ quota). Recreate fresh Claw next session if needed; data retained 24h per banner |
| Adapter quirks documented | ✅ | research §8/§9 (claude ask broken→send; gemini deep-research→ask; chatgpt status false→browser; CDP upload "Not allowed"→paste-text sources) |

## B. Software proof-ready (assets verified on disk 2026-12-10)
| Item | Status | Evidence / next action |
|---|---|---|
| Rhino 8/9 + MCP4Rhino 0.7.5 | 🔶 | Was live for Elgon (port 4010); **Rhino not currently running** (only rhino-mcp-router). Next session: launch Rhino, `MCP4RhinoStatus`, read live doc units before any geometry |
| RhinoAI (McNeel, Rhino 9) | 🔶 | Clone at D:\drone\AGENT\RhinoAI-rhino-9.x; connector v0.1.6 route documented in research §4 |
| GH–Tekla Live Link **1.22.1 for Tekla 2026** | 🔶 | Full package in `D:\drone\TEKLA\TEKLA-GRASSHOPPER\` (Setup.exe, Loader.gha, `GrasshopperTeklaLinkExample_2026.1.22.1.gh`, release notes: needs Rhino ≥8.5 + GH component ≥1.4, SetDotNetRuntime→NETFramework). **Prep gate:** confirm Tekla Structures 2026 actually installed (not found under Program Files\Tekla Structures / Trimble in quick check — verify path/version first), close Rhino+GH, run Setup (admin), open Tekla model, run example .gh, read-back objects. Record version proof in project log |
| TeklaMCPServer (Python, Tekla 2023 config) | 🔶 | `D:\drone\TEKLA\TeklaMCPServer-main\` (mcp_server.py, 14 tools incl. UDAs/properties/weight). Prep: pip/uv deps (clr package conflict noted), retarget config/settings.json paths to installed Tekla version, smoke-test with test_client.py. Candidate agent-native route alongside live link |
| IDEA StatiCa | 🔶 assets on disk (D:\drone installers, v24) | Verify installed version + Checkbot/IOM path at pilot G4; never self-certify |
| Nesting/unroll tool | ❌ unproven | **Test-part protocol (defined, not yet run):** one curved-ish plate 2400×1200×6mm with 4×Ø18 holes + 1 slot; LunchBox UTIL_UnrollBrep / Pufferfish UnrollPolysurface (both authorized in Elgon session); pass = developed area within ±0.5% of analytic flat area (report delta), hole centres within stated tolerance (project TOL to set, default review ±0.5mm), edge lengths read back; then nest 6 copies on 3000×1500 sheet, report utilisation/kerf. No LOD 400 reliance until PASS logged |

## C. Standards & legality foundation
| Item | Status | Evidence / next action |
|---|---|---|
| ISO catalogue + agent requirements | ✅ | foundation/all-iso-and-agent-requirements.md (incl. ISO 14001:2026, 19650-7/-8 likely nonexistent UNVERIFIED) |
| Uganda law corrected | ✅ | foundation/disciplines-and-codes.md §2 (NBC 2019 SI 51/2019; BCR SI 3/2020 Reg.22(2); Cap.136; Amendment 2026; Cap.297/299/275) |
| Gazetted-text clause extraction | 🔶 | MiMo programme-2 clause table in research/mimo-programme2-*.txt. Remaining UNVERIFIED (MiMo list): ISO 19650-2 Amd1:2024 existence, S.I. 51/2019 paragraph numbers/commencement detail, blank-S.I. structural code identity, BCR s.28-vs-s.27 + Reg.18 s.32-vs-Cap.136 s.31 discrepancies, GH-Tekla Link version (now resolved locally: 1.22.1 package on disk). At pilot G0: obtain official NBC/BCR PDFs, tick clauses in code-compliance-register.csv |
| LOIN/discipline/code templates | ✅ | templates/{loin-table,discipline-register,code-compliance-register}.csv + gate-checklist updated |

## D. Project-readiness (either pilot)
- Elgon: state.json next action already frozen (stairs chain + CHK_Envelope in Concept_D_Parametric, bake only into elgon-monument.3dm). prep = reopen that file in Rhino 8, re-verify GH session, then G2→G3.
- Masterplans: INDEX classified (A–D); Adani reading (#45) reusable. prep = pick 1 PDF at G0 only (brochure reliability class first).
- Energy/power per project: adopt MiMo Part-D CSV schema (research/mimo-programme2) into project state at G0: columns `Gate,ModelRuns,BrowserAgentMin,RhinoComputeMin,ExportJobs,EnergyProxy,Notes`.

## E. Next prep session order (when you say go)
1. Claude (after 02:40): formal review send+extract → apply BLOCKER/FIX as log entries → Claude Project powered.
2. Tekla version verify → install GH-Tekla 1.22.1 → example .gh proof → TeklaMCPServer smoke test (choose primary route, record decision).
3. Nesting test-part run (protocol above) → log PASS/FAIL.
4. Rhino live check → Elgon GH re-verify (stairs + CHK_Envelope) **or** masterplan G0 intake — pilot choice needed here.
5. Gazette PDFs obtained → code register clauses ticked.
Nothing in A–C blocks starting prep session; pilot G0 blocks correctly wait for it.
