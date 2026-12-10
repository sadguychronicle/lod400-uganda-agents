---
name: Plugin inventory
description: Use before using LunchBox, Pufferfish, or other Grasshopper plugins, and before quoting any Grasshopper component name or version. Inventories installed components and records verified names.
---

# Plugin inventory

## Scope

Inventory Grasshopper 1 component categories and the installed plugin assemblies. Do this before G2, G3, or any use of LunchBox/Pufferfish.

## Discovery procedure

1. Read the document and plugin information exposed by Rhino MCP.
2. List Grasshopper component categories, then components, using the exact tools exposed by the current MCP server.
3. Search the component library for `LunchBox`, `Pufferfish`, `Tweener`, `Morph`, `Panel`, `Grid`, `Unroll`, `Unfold`, `Nest`, and `Mesh`.
4. For each match, record: plugin, exact component name, category, inputs, outputs, version if available, and installed assembly version if exposed.
5. Search Rhino installed packages/Yak information for plugin versions when available.
6. Save results to `docs/elgon-monument/plugin-inventory.md`.

## Decision rules

- A component may be used only after it appears in this session's inventory.
- If a plugin is absent, do not emulate it with a guessed component. Record the absence and propose a RhinoCommon or native Grasshopper fallback for user approval.
- If plugin names differ from documentation, record the live names and use those.
- Re-inventory after plugin installation/update.

## Output format

```markdown
| Plugin | Exact GH name | Category | Inputs | Outputs | Version | Used at |
|---|---|---|---|---|---|---|
```

End with an explicit `Not installed / not found` section. A missing capability is a gate issue, not a silent substitution.
