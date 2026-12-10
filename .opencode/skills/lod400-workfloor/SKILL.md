---
name: LOD 400 workfloor
description: Use for any fabrication-level (LOD 400) work in DETAILS LAB — orchestrates gates G0-G7, cross-model agents (Claude/ChatGPT/Gemini via OpenCLI), Rhino/Grasshopper/Tekla/IDEA, and evidence verification before export.
---

# LOD 400 workfloor

Entry: `docs/lod400-workfloor/README.md` (read first, every session) +
`harness/agents-and-gates.md` + `harness/self-prompting-protocol.md`.

## Protocol
1. Recall second-brain; read workfloor + project `state.json`/design-log.
2. Live-discover tools — never remembered ports/names: `opencode mcp list`,
   Rhino doc units/tolerance, GH plugin inventory, `opencli list -f json` + `opencli doctor`.
3. Self-prompt (8 questions). Announce gate + frozen exit criteria before building.
4. Fresh-context, file-disjoint workers; cross-model review (author never reviews own work);
   deterministic gate (`scripts/validate_lod400.py`) outranks all agents.
5. Evidence on disk per gate: read-back numbers, screenshot, gate checklist, log entry.
6. HUMAN approvals: brief, concept, fabrication route, engineer+fabricator sign-off, issue, release.

## Hard rules
- LOD 400 = fabrication/assembly/installation detail (BIMForum/AIA) AND full LOIN
  (geometric+alphanumeric+documentation, ISO 19650/EN 17412-1) — geometry alone fails.
- No placeholder/tolerance invention: values stay `PLACEHOLDER` until engineer/fabricator signs.
- Brochures = LOD 100 intake only (`lod400-masterplan-intake`).
- Tekla/DSTV handoff per `lod400-tekla-handoff`; unroll/nest only after tool proven on a test part.
- A gate that cannot run is a FAILED gate. Max 3 dispatches/unit; triage spec/env before escalating models.
- Append-only design-log; never rewrite history; memory summary at session end.
