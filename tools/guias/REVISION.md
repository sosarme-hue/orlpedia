# Independent review of Gastroenteropedia treatment guides

Alex (a family doctor, the site owner) asked for the 12 main treatment guides to be reviewed again carefully before they go live. Another writer just rewrote them. You are the independent clinical reviewer and copy editor. Be critical: find and FIX errors in place.

Files (Spanish and English versions of each guide):
- `/home/user/work/gastro/src/es/guias-de-actuacion/<ES file>`
- `/home/user/work/gastro/src/en/treatment-guides/<EN file>`
Format rules are in `/home/user/work/gastro/tools/guias/SPEC.md` (read it: diagram block syntax, required sections, frontmatter you must not change). The EN opening label is `**In brief**` (not "In short"); keep it.

## Check, in this order
1. **Clinical accuracy.** Every dose, duration, threshold, score cut-off, interval, drug name and recommendation must match the current guideline cited. Fix anything wrong. If you are not sure a specific figure is right, soften it to what you are sure of rather than leave a possibly wrong number. Check that recommendations attributed to a guideline really come from it, and that newer editions are described correctly (no invented 2025/2026 guidelines; if you cannot confirm a guideline exists, remove or hedge it).
2. **Safety.** Emergency advice (112), red flags, contraindications, pregnancy, drug interactions. Nothing that could harm a patient who reads it literally.
3. **Citations.** Vancouver style; authors, journal, year must be real. Remove volume/pages you are not confident of rather than guess. Do not add URLs except ones already present.
4. **Diagrams.** Each `:::esquema` / `:::escalones` block: logically correct flow, no contradictions with the text, short nodes, correct syntax (blank line before/after, closing `:::` line, `label :: text` branches separated by `||`).
5. **ES/EN consistency.** Same facts, doses and diagrams in both. Spanish: Spain Spanish, Spanish drug names, natural style, correct accents. English: British spelling.
6. **Spain context.** Drug availability in Spain (say "check CIMA" if unsure), Spanish programmes and societies described correctly.
7. **Readability.** Remove repetition and padding; fix awkward or machine-like sentences; keep tables tidy.

Don't change `img`, `img_alt`, `img_pie`, `health`, `grupo`, `rel`, `breve`. Don't touch other files, don't build the site, don't launch subagents.

When done run `python3 /home/user/work/gastro/tools/guias/check_guia.py <ES> <EN>` for each of your guides (ignore the word-count warning) and fix any ERROR.

## Report
Reply with, per guide: the corrections you made that matter clinically (one line each, e.g. "ES+EN: vedolizumab maintenance 300 mg every 8 weeks, was every 4"), then any remaining doubts Alex should check by hand. Be concise.
