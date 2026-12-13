# Build log

## How to rebuild
1. `python3 _scripts/render_equations.py` (only when an equation changes; needs pdflatex + newtx)
2. `python3 _scripts/build_deck.py` -> `MSc Defense - Nuradin Abdukadir Ahmed.pptx` (saved to temp, then copied)
3. `python3 _scripts/export_pdf.py` -> PDF with clean metadata
4. `python3 _scripts/check_deck.py` -> word counts, banned-word scan, PNG render in `_work/render`

Inputs: `_work/docx/word/media` (unzipped from `thesis/chapters/thesis_draft_v6.docx`), `_work/thesis_text.txt` (text of the final thesis PDF, 156 pages), `_work/extra/ptsc_schematic.png` (thesis Fig. 1-3 rendered from the PDF at 300 dpi; the docx holds it as EMF).

## Built (13 Dec 2026)
- 49 slides: 34 main, 5 dividers, 10 backup. All slides render without overflow or broken symbols (checked at 80 dpi).
- Words per slide: all main slides at or under ~60 except Objectives (verbatim, 100) and two table slides (Research Gap 66, Boundary Conditions 66).
- Banned-word scan: 0 hits on slides and in the speaking script.
- Deliverables: PLAN.md, Number trace.md, Speaking script.md, Q&A preparation.md, Decisions for Nuradin.md, sources.csv.

## Open
- KFUPM logo, plant photo, Fluent video: not supplied.
- [TO CONFIRM] items in Decisions for Nuradin.md.
