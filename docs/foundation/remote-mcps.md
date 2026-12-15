# Remote / direct MCPs — no localhost plumbing (2026-12-15)

> Excludes local stdio/loopback servers (MCP4Rhino :4010, Tapir :19723, TeklaMCPServer,
> Revit Public MCP add-ons). Included: Streamable-HTTP cloud endpoints with OAuth/token auth,
> where the vendor (or a hosted provider) maintains the tool contracts. A local plugin may still
> exist inside the app (Ant, Archicad) — but *you* don't run/host the MCP server.

## A. Desktop-app bridges, cloud-hosted (direct to the live app)
| MCP | Endpoint / access | What it reaches | Auth | Status/limits |
|---|---|---|---|---|
| **Rhino Ant MCP** (Adunic Labs) | `https://be.rhino-ant.ai/mcp` | Open Rhino+Grasshopper via Ant plugin: read canvas/model/views, add/wire/change/remove components (one undo step "AI edit"), bake, layers/attributes, run Python/C#/Rhino commands, search components/docs. Plugin auto-switches to MCP mode. | OAuth (discovery at be.rhino-ant.ai, scope `ant:tools`, PKCE S256, dynamic registration) | Live but frontend `rhino-ant.ai` intermittent (see ant-oauth-pending.json). Free tier daily allowance; Pro unlimited |
| **Archicad Public MCP** (Graphisoft, AC30) | via Archicad Max/Collaborate subscription, desktop AI clients (Claude/Cursor/Ollama local models) | Live BIM model: query, extraction/analytics, element inspection, batch edits + parameter ops (preview-and-confirm, single undoable op), teamwork reserve/release, favorites/attributes, property/classification mgmt, keynote mgmt, model-health QA, command execution | Subscription-gated (Collaborate/Max); all model changes need explicit user approval | **Beta**, AC30+. Not on AC29 (Tapir remains the AC29 route) |
| **Autodesk Revit Public MCP** (Read/Write/Experimental) | Revit 2027.2+ add-on + MCP client | Query/analyze/modify Revit models; Write+Experimental can modify (backup first) | Autodesk sign-in via client | Technical Preview. (Local add-on transport — listed for completeness; closest Autodesk equivalent is cloud Forma below) |

## B. Cloud collaboration platforms (the model lives in the cloud; MCP queries it)
| MCP | Endpoint | What it reaches | Auth | Notes |
|---|---|---|---|---|
| **Nemetschek OCP (Open Collaboration Platform) MCP** | `ocp-mcp-server` (PyPI, Claude Desktop beta) ~620 API ops | Object-based cloud DB (not files): federated Archicad/Allplan/Solibri data via IFC+BCF, element query/inspection, property updates, issue creation; continuous background publishing (~5 s views), Solibri checking as background service | Nemetschek account / early access (Aug 2026 cohort) | Early access, no GA date; non-Nemetschek models are references (not editable); cross-tool editing = research, liability unresolved. "Common source of truth" metadata ghost-copy over existing CDEs |
| **Trimble Connect Files MCP** | `https://cloud.mcp.trimble.com/tc-files/v1/mcp` | Projects/folders/files: list, info, download URLs, create folders, upload (MCP App) | Trimble Identity OAuth (Auth Code+PKCE, per-region calls us/eu/uk/ap/ap2) | Official hosted; token exchanged server-side, never forwarded |
| **Trimble Connect Topics MCP** | `https://cloud.mcp.trimble.com/tc-topics/v1/mcp` | Issue/topic list/read/create (IMS) | Trimble Identity OAuth (scopes per server) | Official hosted; pair with Files |
| **Speckle cloud (BYOK remote)** | `https://byok-speckle.connectorbay.com/mcp` (unofficial connector) | Read-only Speckle Cloud: user, workspaces, projects, models, versions (7 tools) | Your Speckle personal access token in header per call, never stored | Unofficial; official Speckle path = connectors + GraphQL API (speckle-mcp self-hosts excluded here) |
| **Autodesk Forma/ACC via APS (cloud MCPs)** | Hosted examples: Barvinca `https://mcp.barvinca.com/mcp` (30 fixed tools, approval-gated writes, PKCE+refresh+revocation); ForgeMCP (Revit via APS OAuth); unofficial 413-tool ACC server (self-hosted = excluded, listed to show shape) | ACC/Forma projects, issues/RFIs/submittals/sheets, model coordination, takeoff | Per-user Autodesk OAuth; permissions = your ACC rights | Barvinca = production hosted, no generic API passthrough, human-approved preflight for writes. Autodesk's own Forma path = APS/AEC Data Model APIs + client-built MCP (AU 2026 sessions) |

## C. Pattern (all of the above)
Streamable HTTP (`POST /mcp`) + OAuth 2.1 (discovery via `/.well-known/oauth-protected-resource`, PKCE S256, refresh tokens) + vendor-maintained tool contracts + approval/undo semantics. Contrast Tapir/local: you host the bridge, you own schemas/scripts/safety — heavier, but works today on AC29, offline-capable, no subscription gate.

## Recommended order for this workfloor
1. **Rhino Ant** — retry when frontend returns (already registered client pending; direct GH+Rhino control, undoable "AI edit" batches). Lowest new-tooling cost for GH work.
2. **Trimble Connect Files+Topics** — official, stable endpoints; needs Trimble Identity app credentials (request form, redirect URIs per host incl. VS Code/Claude). Best for Tekla-side file/issue federation + BCF-style topics.
3. **Speckle BYOK (read-only)** — quick win for cross-tool model/version queries with a personal token; no writes.
4. **Archicad native MCP** — only with AC30 + Collaborate/Max; until then Tapir (AC29) stays the Archicad lane despite its weight.
5. **OCP** — watch/early-access; transformative if general availability lands (object-level cloud DB + Solibri background checks), not yet a dependency to build on.
