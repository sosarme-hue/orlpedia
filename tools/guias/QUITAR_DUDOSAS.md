# Remove doubtful guidelines from the treatment guides

Alex (site owner, family doctor) said: «ante la duda eliminar estas guías» — when in doubt, remove them. Apply it to the treatment guides listed in your task (Spanish file in `/home/user/work/gastro/src/es/guias-de-actuacion/`, English in `/home/user/work/gastro/src/en/treatment-guides/`).

## What to remove
For each guide, go through every guideline, consensus, position statement and trial cited (reference table "Guía de referencia", body text, diagrams, "Qué ha cambiado", "Fuentes").
- **Keep** a document only if you are confident it exists with that society, title area and year (e.g. Maastricht VI 2022, ECCO 2024 Crohn, EASL-EASD-EASO 2024 MASLD, Baveno VII 2022, ESGE 2020 polypectomy surveillance, ESGE 2021 NVUGIH, ACG 2024 H. pylori, ACG 2024 acute pancreatitis, NICE CG184, Rome IV, ESPGHAN 2020 coeliac, WATERFALL trial).
- **Remove** any document you are not confident about: unsure it exists, unsure of its year or edition, or cited without verifiable details AND you cannot vouch for it. Typical suspects flagged by the previous reviewer: ASGE 2025 GERD guideline; MAPS III 2025 surveillance intervals (if you keep MAPS III, keep only what you are sure of); ACG 2025 Crohn's / ulcerative colitis claims; BDA 2025 constipation guideline; Rome V; COLONPREV 10-year Lancet 2025 results; EASL 2024 transplantation and EASL 2025 liver cancer details; AASLD/IDSA 2025 hepatitis B guideline; AEEH documents whose year/authors are uncertain; GETECCU documents whose year is uncertain; any "2025"/"2026" document you cannot vouch for.
- Also remove specific recommendations, figures or intervals that were attributed only to a removed document. If the recommendation is still supported by a kept guideline, re-attribute it to that guideline; otherwise delete it or state it generally ("current guidelines recommend…") only if you are sure it is true.
- Remove the removed document's row from tables, its citation from "Fuentes" (renumber), mentions in diagrams and "Qué ha cambiado".
- Do the same in the English file so ES and EN stay identical in content.

Don't change frontmatter fields other than `desc` (update `desc` if it names a removed guideline). Keep the diagram block syntax described in `/home/user/work/gastro/tools/guias/SPEC.md`. Don't touch other files, don't build the site, don't launch subagents.

Run `python3 /home/user/work/gastro/tools/guias/check_guia.py <ES> <EN>` for each guide and fix any ERROR (ignore the word-count warning).

## Report
Per guide, one line listing the documents removed (and any re-attributed claims). Be concise.
