# Contributing

Thanks for helping make Ugandan fabrication-grade BIM more rigorous. 

## Principles (non-negotiable)
1. **Evidence over opinion** — claims need read-back numbers, screenshots, validator output, or a citable primary source.
2. **Frozen criteria first** — gate exit criteria are written before the work unit starts; changing them mid-unit needs a recorded reason.
3. **No invention** — dimensions, tolerances, material grades, code clauses and standard editions must be sourced or marked `UNVERIFIED`. `UNVERIFIED` is respected output.
4. **Author ≠ checker** — whoever/whatever produced work does not pass it. Cross-model (Claude/ChatGPT/Gemini/GLM/MiMo) or human review required.
5. **Humans sign safety/legal items** — structural, fire, foundation and tolerance values require licensed engineer/fabricator sign-off. Agents prepare; professionals certify.
6. **Jurisdiction discipline** — Uganda first (NBC 2019 S.I. 51/2019, Building Control Act Cap. 136, BCR S.I. 3/2020, NBRB). If you import a foreign code, label its jurisdiction explicitly (e.g. "NBC 2024" is Kenya's).

## Workflow
- Fork → branch (`feat/…`, `test/…`, `docs/…`) → changes → `python -m unittest discover -s tests -v` + validator on templates → PR with evidence summary.
- Good first contributions: testing items in README ("Areas that need testing"), validator fixtures, gazetted-text clause verification, fixing adapter/MCP quirks with trace evidence.

## Code style
- Python: stdlib-only for `scripts/` and `tests/` unless discussed; run `python -m py_compile`.
- Docs: plain Markdown, tables for registers, cite sources with URLs/dates.
- Commits: imperative, scoped (`validator: …`, `docs(uganda): …`, `skill(lod400): …`).

## Code of Conduct
Be respectful, assume good intent, critique work not people. Harassment or discrimination = removal. Report issues to the maintainer via GitHub.
