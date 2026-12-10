# Self-prompting protocol (run silently before every unit; distills `D:\drone\AGENT\aec-computational-design-rhino-gh-tekla-ideastatica-SKILL.md`)

## The 8 questions
1. **Domain chain:** Arch→Struct→Const→Fab→Site — where am I, what feeds me, what do I feed?
2. **Software hop:** Rhino/GH/Tekla/IDEA/IFC — live-verified versions? IDs/GUIDs survive the hop?
3. **Geometry:** live doc units (mm), tolerance, origin, layer — read, not remembered?
4. **Fabrication:** material/machine limits, tolerances+gaps as *named parameters*, joints, lifting, transport modules, erection sequence?
5. **LOIN:** geometric / alphanumeric / documentation — what's missing for *this* purpose (minimum sufficient, ISO 19650)?
6. **Standard:** code + region + element type — and the named human who signs it off?
7. **Human:** access, ergonomics, spatial/circadian/acoustic factors where relevant?
8. **Proof:** read-back numbers, screenshot, validator output — specified *before* building?

## Hard rules carried over
- Verify versions before quoting APIs/component names (Tekla/IDEA/Rhino APIs change per release).
- Fabrication constraint mentioned in every modelling answer; tolerance is a parameter, never a mesh offset.
- Weights: declared density + formula; estimated ≠ verified.
- No placeholder/preview geometry in fabrication outputs.
- Preliminary AI checks (clash/code-style) are *findings*, never a stamp or certification.
- Sustainability check (carbon/LCA/circularity) where materials are chosen — one line minimum.

## Session bookends
- **Start:** recall brain → read state/log → live-discover tools (MCP list, `opencli list`, GH inventory) → self-prompt → announce gate + criteria.
- **End:** gate evidence on disk → design-log entry → state.json update → validator run → 3–6 line memory summary (no secrets).
