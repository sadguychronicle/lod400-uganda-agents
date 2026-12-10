---
name: Design log and state
description: Use at the start and end of every design session, after each approved gate, and after every geometry change. Maintains an append-only design log and resumable state file.
---

# Design log and state

## Files

- `docs/elgon-monument/design-log.md`: append-only decision, assumption, change, verification, and risk record.
- `docs/elgon-monument/state.json`: current machine-readable session state.
- `docs/elgon-monument/assumptions-register.csv`: assumptions and open engineering items.
- `docs/elgon-monument/plugin-inventory.md`: verified plugin/component inventory.

Never rewrite history in `design-log.md`. Corrections are new entries that reference the earlier entry ID.

## Session start

1. Read `state.json`, the latest log entries, and the assumptions register.
2. Verify the current gate and next action.
3. Recall project memory, but treat local files as the source of truth.
4. If files are missing or inconsistent, stop and report rather than reconstructing silently.

## Log entry format

```markdown
### DD-YYYYMMDD-HHMMSS | <Gate/Stage> | <Event type>
- **What:** ...
- **Why:** ...
- **Verification:** measurements, screenshot path, envelope results
- **Assumptions/Risks:** ...
- **Decision needed:** ...
- **Next:** ...
```

Event types: `DECISION`, `CHANGE`, `VERIFICATION`, `ASSUMPTION`, `RISK`, `GATE`.

## State schema

```json
{
  "project": "Elgon Athletics Monument",
  "session_id": "elgon-monument-YYYY-MM-DD",
  "current_phase": "P0",
  "current_gate": "P0",
  "approved_gates": [],
  "next_action": "...",
  "rhino": {
    "document": null,
    "units": "mm",
    "tolerance_mm": null
  },
  "files": {},
  "verification": {},
  "open_decisions": [],
  "open_assumptions": [],
  "last_updated_utc": "..."
}
```

## Update rules

- Append a log entry and update `state.json` after every gate, material change, failed verification, and session pause.
- Do not mark a gate approved without the user's explicit approval.
- Preserve open decisions and assumptions when moving between sessions.
- At session end, write a 3–6 line memory summary without secrets.
