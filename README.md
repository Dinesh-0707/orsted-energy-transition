# Ørsted: Energy Transition and Corporate Strategy

An independent, outside-in strategy analysis of where, how and at what return Ørsted should invest from 2027, once its current offshore wind building programme ends. It is built only from public information (21 sources, to 10 December 2026). **Not commissioned by or affiliated with Ørsted**, and nothing here implies Ørsted has adopted any recommendation. It is not investment advice.

**Read it:** [web report](https://dinesh-0707.github.io/portfolio/orsted-energy-transition/) · [report PDF](03_deliverables/Orsted_Strategy_Report.pdf) · [executive deck PDF](03_deliverables/Orsted_Strategy_Executive_Deck.pdf) · [evidence workbook](01_evidence/Orsted_Strategy_Evidence.xlsx)

## The answer in brief
Ørsted has repaired its balance sheet: adjusted net debt fell from DKK 83.2bn to DKK 37.7bn in a year. The open problem is growth and returns after 2027. In an illustrative model, a generic new UK offshore wind farm at the latest auction price returns about 6.5% a year, below the UK government's 7.3–10.6% hurdle range, and a site won in 2027 earns little before about 2032. Of five strategic options, operating the existing fleet well and returning spare cash ranked first, and selective building with early partners came second. Each fails in a different period, so the recommendation joins them: **operate first, build selectively**, with five tests every new project must pass.

## Deliverables
| Deliverable | Where |
|---|---|
| Strategy report (17 pages) | `03_deliverables/Orsted_Strategy_Report.pdf` (and `.html`) |
| Executive deck (12 slides) | `03_deliverables/Orsted_Strategy_Executive_Deck.pptx` / `.pdf` |
| Industry and competitor analysis (PESTLE, Five Forces, value chain, SWOT, RWE / SSE / Iberdrola) | Workbook sheets; report Sections 2–3 |
| Corporate strategy assessment (portfolio, markets, partnerships) | Workbook `Market_Grid`; report Section 4 |
| Investment scenario model | Workbook `Model_Project`, `Model_Cashflows`, `Model_Funding`, `Model_Growth`; report Section 5 |
| Strategic options matrix and sensitivity | Workbook `Options_*`; report Section 6 |
| Roadmap, KPIs, risk register | Workbook `Roadmap`, `KPI_Framework`, `Risk_Register`; report Section 7 |

## How the evidence works
- **Single source:** `01_evidence/data.py` holds every fact (with source, period, label and status), assumption, score and scenario. The workbook, charts, report and deck are all built from it.
- **Labels:** every claim is marked [F] company fact, [X] independent evidence, [A] analysis, [R] recommendation or [S] illustrative scenario. Scenarios are not forecasts. The model wind farm uses UK government cost data and represents no Ørsted project.
- **Automated checks:** 222 workbook checks recalculate every formula with an independent engine and compare it with Python. Another 33 check the figures typed into the report and confirm it is Arial only and 15–20 pages.

## Repository layout
```
00_scope/        scoping proposal and research plan
01_evidence/     data.py (facts, sources, model), workbook builder and checks, workbook
02_report/       report text (report.md), charts, report and deck builders, number checks
03_deliverables/ final report and deck
```

## Rebuild
Python 3 with `openpyxl formulas numpy markdown matplotlib pymupdf python-pptx`; Node with `pptxgenjs` and `jszip`; Google Chrome (report PDF); PowerPoint (deck PDF export).
```
python 01_evidence/check_workbook.py
python 02_report/make_charts.py && python 02_report/build_report.py && python 02_report/check_report_numbers.py
node 02_report/build_deck.js
sh 02_report/export_deck_pdf.sh
```
`build_deck.js` expects `PPTX_SKILL` to point to a folder providing `scripts/apply_theme.js` (applies the deck's theme colours).

## Limitations
Outside-in view with no confidential data. Project returns, hurdle rates and partner terms are private, so the investment model is illustrative. The IEA report and Iberdrola's own documents could not be opened, so press summaries are used and flagged. Scores and weights are judgements; sensitivity tests show which conclusions depend on them. The Taiwan auction result, German offshore law, UK AR8 and Ørsted's 2026 annual report were pending at the cut-off.

Fonts: Arial throughout (report, charts, workbook and deck).
