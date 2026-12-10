# All ISO + agent-creation requirements — catalogue & acquisition register

> ⚠️ Honesty rule: ISO standards are copyrighted and paywalled. This register
> catalogues them from ISO/OBP metadata and official summaries; full text is
> obtained per-project via purchase/subscription/UNBS adoption or free OBP
> preview — never by inventing content. `Access` column states what we hold.
> Verify edition status at G0 (standards revise; e.g. ISO 19650-1 2nd ed. in DIS 2026).

## A. Information management & BIM (the core stack)

| Standard | What it governs | Used at | Access |
|---|---|---|---|
| ISO 19650-1:2018 (rev. in progress) | Concepts & principles | Workfloor design | metadata/OBP preview |
| ISO 19650-2:2018 | Delivery phase: EIR/BEP/MIDP/TIDP, CDE | G0–G7 mapping | metadata |
| ISO 19650-3:2020 | Operational phase / AIM | G7 handover → FM | metadata |
| ISO 19650-4:2022 | Information exchange quality checks | G5/G6 gates | metadata |
| ISO 19650-5:2020 | Security-minded information management | Agent/browser accounts | metadata |
| ISO 19650-6 (H&S information, in development per ISO listings) | Health & safety information | D07/D13 | track status |
| ISO 19650-7 / -8 | MiMo Claw catalogue search (2026-12-10): no trace in ISO/CEN/BSI catalogues → likely nonexistent (UNVERIFIED, one marketing blog claims otherwise — do not cite) | — | UNVERIFIED-nonexistent |
| ISO 19650-2:2018/Amd 1:2024 | Amendment existence flagged UNVERIFIED by MiMo — verify on iso.org standard page at G0 | G0–G7 mapping | UNVERIFIED |
| ISO 7817-1:2024 | Level of information need (LOIN) framework | LOIN tables | summary |
| EN 17412-1:2020 | LOIN concepts/principles (method) | LOIN tables | summary |
| ISO 16739-1 (IFC4) / -2 (IFC4.3) | Data schema for BIM exchange | G5/G6 IFC | schema public via buildingSMART |
| ISO 29481-1/-2 (IDM), ISO 29481-3? | Information Delivery Manual / MVDs | Exchange purpose definition | metadata |
| ISO 12006-2/-3 | Classification framework & object-oriented info | PartID/Uniclass mapping | metadata |
| ISO 23386:2020 | Methodology to describe properties in interconnected dictionaries | Property sets | metadata |
| ISO 23387:2020 | Data templates for construction objects | Part register/BOM fields | metadata |
| ISO 21597-1 series | Information container specification (linked data) | CDE containers | metadata |
| ISO 55001 (asset mgmt) | Asset lifecycle mgmt alignment | D16 FM | metadata |
| ISO 6707 series | Building/construction vocabulary | Terminology registers | metadata |

## B. Management-system & project standards (the operating system around the models)

| Standard | Governs | Workfloor use |
|---|---|---|
| ISO 9001 (quality) | QMS: documented processes, nonconformity, audit | Gate evidence, validator failures as nonconformities |
| ISO 14001 (environment) | EMS aspects/impacts — **2026 edition published Apr 2026** (iso.org news 2026-04-15; replaces 2015, per MiMo programme-2 fetch) — record edition per project | D14, site/fabrication waste |
| ISO 45001 (OH&S) | Occupational health & safety mgmt | D13, fabrication erection safety |
| ISO 50001 (energy) | Energy management | **"Power/energy at particular projects"** — per-project energy model & targets (see §E) |
| ISO/IEC 27001:2022 (infosec) | ISMS controls | Logged-in browser/agent accounts, secrets handling |
| ISO 31000 (risk) | Risk management guidance | Assumptions/risk register method |
| ISO 21502 (project mgmt) | Project delivery guidance | Gate governance |
| ISO 37001 (anti-bribery) | Compliance culture | Permits/procurement touchpoints (D15) |

## C. AI / agent creation requirements (how agents themselves must be built & governed)

| Requirement source | Rule imported into this workfloor |
|---|---|
| **ISO/IEC 42001** (AI management systems) | AI policy, roles/accountability, documented procedures, impact assessment per agent role; human oversight named — mirrors our "author never passes own work" + HUMAN gate approvals |
| **ISO/IEC 23894:2023** | AI risk method behind 42001 cl. 6.1.2/8.2: risk register per agent (hallucinated dims, CAPTCHA/ToS, account takeover via logged-in tabs) |
| **ISO/IEC 42005 / 5338 / 23053** (AI system lifecycle & framework, per ISO AI sector listings) | Lifecycle stages for agent skills: design→verify→deploy→monitor→retire; track editions at adoption |
| **MCP specification 2026-07-28** (modelcontextprotocol.io) | Tools = arbitrary code execution → treat with caution; human-in-the-loop denial capability; tool definitions must support model recovery from errors; transports authenticated. Our Rhino/Tekla MCP servers must follow + version-pin the spec revision (Elgon precedent: protocol probe failure fixed by pinning `2026-07-28`) |
| **Agent Skills specification** (agentskills.io / MCP ext-skills) | A skill = directory with `SKILL.md` (name+description frontmatter) + optional supporting files; progressive disclosure. All `.opencode/skills/` here conform |
| Browser-agent safety (OpenCLI/adapter practice) | Dedicated Chrome profile, only-needed sites logged in, per-site sessions, no banking/email in that profile, rate-limit respect, `--trace retain-on-failure` before patching adapters, max 3 repair rounds |
| **Provenance rule** (RhinoAI AGENTS.md, migrated) | AI-authored C# = `.ai.cs`; machine-drafted artefacts marked, human-edited keeps suffix until deliberately rewritten |

### Agent creation checklist (apply to every new skill/server/prompt in this workfloor)
1. Purpose + gate it serves + named human owner (42001 accountability).
2. Inputs/outputs contract (MCP tool schemas / skill frontmatter) — versioned.
3. Failure modes + recovery (23894 risk register entry; validator-first design).
4. Permissions envelope (what it may NOT do: self-grant plugin rights, invent tolerances, publish to CDE Published state).
5. Verification (frozen check exists before first real use — example `.gh`, test part, golden prompt).
6. Evidence (every run leaves disk artefacts; chat is not the record).
7. Retirement/update path (re-inventory on version change; models drift → golden re-test).

## D. Domain technical standards (referenced per project, editions recorded at G0)
Structural Eurocodes (EN 1990–1999 series) / BS suites as adopted in Uganda, EN/ISO product standards for steel/concrete/timber/fasteners, ISO 834 fire resistance, ISO 717 acoustics, ISO/CIE lighting, IEC electrical installation rules — **none asserted here**: each project EIR picks editions; `code-compliance-register.csv` records them. Fabrication: DSTV standard (Deutscher Stahlbau-Verband) for NC files.

## E. Per-project "power" enablers (user directive: power energy at particular projects)
For each live project, create a **project workspace in every model app** (ChatGPT Project, Claude Project, GLM/z.ai project, MiMo Claw workspace) containing: (1) project brief + state.json, (2) foundation docs (this file's relevant parts), (3) LOIN table + discipline/code registers, (4) gate checklist current state. Models then answer *for that project* with its context loaded. Local source of truth remains `D:\DETAILS LAB\docs\<project>\` — web projects are powered mirrors, never the record. Energy note (ISO 50001): each project workspace records its energy-compute budget (model runs, Rhino batch hours) so agent energy use is visible per project, not ambient.
Setup status (2026-12-10): **ChatGPT project CREATED + powered** — "DETAILS LAB - LOD 400 Workfloor" (`g-p-6b1afde9e4188191af576aa0af791574`), brief saved as Source (`DETAILS-LAB-LOD400-Workfloor-Project-Brief.txt`); file-upload via CDP blocked ("Not allowed") so brief was pasted as text source — technique works for all web apps. GLM: conversation "Comprehensive LOD 400 Uganda BIM Research" produced a full DOCX report in its Files panel (download from chat.z.ai UI; CDP download interrupted in automation — user-downloadable; text summary saved research/glm-foundation-2026-12-10.txt). MiMo Claw: workspace is the Claw instance itself (created/reset 2026-12-10; free compute quota exhausted same day after programmes 1+2 — data retained 24 h per MiMo banner). Claude Project: pending free-limit reset (02:40). Per-project energy: record model/browser/Rhino compute per gate in project state (ISO 50001-lite, §E) — template in mimo-programme2 research file Part D.
