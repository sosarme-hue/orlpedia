# Rewriting a Gastroenteropedia treatment guide (ES + EN)

You rewrite ONE treatment guide in two languages. Alex is a family doctor and wants the guides to be "las más importantes, actualizadas, con amplias explicaciones y contenidos, y esquemas para explicarlas". The current version is fine but short and has no diagrams. Make it the best summary of current guidelines on the web, aimed at family doctors, students and informed patients.

## Files
- Spanish: `/home/user/work/gastro/src/es/guias-de-actuacion/<ES file>`
- English: `/home/user/work/gastro/src/en/treatment-guides/<EN file>`
Read both current files first. Rewrite both completely, in place. Backups exist; don't make your own.

## Keep
- The frontmatter between `---` lines. Keep `img`, `img_alt`, `img_pie`, `health`, `grupo`, `rel` exactly. You may improve `title` and `desc` (desc ≤ 300 characters; name the guidelines and their years).
- Internal links: use only the link patterns already in the current file, or slugs that exist as .md files under `src/es/<section>/` (strip the `NN-` prefix and `.md`). The EN file uses the same Spanish path pattern as the current EN file does; copy that style. Never invent a slug. If unsure, don't link.
- The opening block `**En resumen**` / `**In short**` with 4 bullets, followed by the italic disclaimer line, as in the current file.

## Structure (H2 headings, in this order; same in EN, translated)
1. `## Guía de referencia`: which guidelines are current (2022-2026 editions, Spanish society first when one exists: AEG, AEEH, GETECCU, SEPD, semFYC, then European ESGE/ECCO/EASL/UEG/ESPGHAN, then ACG/AGA/AASLD/BSG/NICE/WHO). Use a table: Document | Scope and year | Main contribution.
2. `## Qué es y por qué importa`: short clinical background with key figures (prevalence, burden).
3. `## Valoración inicial`: who to suspect, history, examination, tests, scores. Use tables.
4. `## Diagnóstico`: diagnostic algorithm (WITH A DIAGRAM), criteria, differential diagnosis.
5. `## Tratamiento`: step by step with doses (adult doses, the usual Spanish brand-free names), duration, alternatives, special situations (pregnancy, elderly, kidney failure, children if relevant). WITH A DIAGRAM.
6. `## Criterios de gravedad, de ingreso y de derivación`
7. `## Seguimiento`
8. `## Qué ha cambiado en la última edición`
9. `## Errores frecuentes`
10. `## Preguntas frecuentes`: 4-6 questions in `### ¿…?` form, answered for patients.
11. `## Fuentes`: numbered list, full Vancouver-style citations (authors, title, journal, year;vol:pages). No URLs unless you are certain they work; a citation without a link is fine.

## Length
3,500-5,500 words in Spanish; the English text is a faithful, natural British-English version of the same content (not a summary).

## Diagrams (required: at least 3 per language, 4-5 is better)
The site generator renders two diagram blocks. Each block starts on its own line and ends with a line that is just `:::`. Leave a blank line before and after.

Flowchart:
```
:::esquema Title of the diagram
> Normal step box
? Decision question (yellow dashed)
| Branch label :: branch text || Other label :: other text || Third :: text
! Alarm / urgent action (red)
= Goal or final result (green)
:::
```
- One node per line; arrows are drawn automatically between lines.
- A `|` line puts 2-3 branches side by side; each branch is `label :: text`, separated by `||`. Inside any text, ` // ` makes a line break. Inline **bold** and *italics* work. No links inside diagrams.
- Keep each node short (max ~20 words). 5-9 lines per diagram.

Step ladder (treatment steps, severity levels, surveillance intervals, scores):
```
:::escalones Title
Step 1 label :: what to do
Step 2 label :: what to do
Step 3 label :: what to do
:::
```

Required diagrams: (a) diagnostic algorithm, (b) treatment algorithm, (c) a step ladder (treatment escalation, severity classification or follow-up schedule). Add more where they help (e.g. referral, emergency management).

## Content rules
- Accuracy over length. State only what current guidelines say; when guidelines disagree, say so. Use exact figures, doses and thresholds you are sure of; if unsure, describe qualitatively.
- Use Markdown tables generously (doses, scores, criteria).
- Spanish: Spain Spanish, clear sentences, Spanish drug names (omeprazol, not omeprazole). Emergency number 112.
- No emojis. No HTML except what the diagram blocks produce.
- Don't create new files, don't touch other files, don't run the site build, don't launch subagents.

## Check before finishing
Run: `cd /home/user/work/gastro && python3 -c "import build" ` is NOT needed. Instead run
`python3 /home/user/work/gastro/tools/guias/check_guia.py <ES path> <EN path>`
and fix anything it reports. Then reply with one line: file names, word counts, number of diagrams per language.
