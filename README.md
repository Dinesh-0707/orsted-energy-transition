![Ørsted: Energy Transition and Corporate Strategy: Where, how and at what return to invest from 2027](docs/assets/banner.svg)

# Ørsted: Energy Transition and Corporate Strategy

**Where, how and at what return to invest from 2027**

![Strategy](https://img.shields.io/badge/Strategy-0D1B2E?style=flat-square) ![Financial Modelling](https://img.shields.io/badge/Financial%20Modelling-0D1B2E?style=flat-square) ![Python](https://img.shields.io/badge/Python-0D1B2E?style=flat-square&logo=python&logoColor=22D3EE) ![Excel](https://img.shields.io/badge/Excel-0D1B2E?style=flat-square)

**[Read the web report](https://dinesh-0707.github.io/portfolio/orsted-energy-transition/)** · [Report PDF](03_deliverables/Orsted_Strategy_Report.pdf) · [Executive deck](03_deliverables/Orsted_Strategy_Executive_Deck.pdf) · [Evidence workbook](01_evidence/Orsted_Strategy_Evidence.xlsx)

> Independent, outside-in analysis from public information (21 sources, to 10 December 2026). **Not commissioned by or affiliated with Ørsted.** Not investment advice. The investment model is illustrative.

| At a glance |  |
|---|---|
| **What it is** | A strategy report, executive deck and investment scenario model. |
| **Why it matters** | Repairing the balance sheet does not by itself create returns after the current build programme. |
| **Skills shown** | Energy market analysis, financial scenario modelling, options evaluation, risk and roadmap design. |
| **What was achieved** | A recommendation to operate first and build selectively, with five tests for any new project. |

## Strategic context

Adjusted net debt fell from DKK 83.2bn to DKK 37.7bn in a year. The open problem is growth and returns once the current offshore wind building programme ends.

## Key financial findings

- In the illustrative model, a generic new UK offshore wind farm at the latest auction price returns about 6.5% a year, below the 7.3–10.6% hurdle range.
- A site won in 2027 earns little before about 2032.
- Operating the existing fleet and returning spare cash ranked first of five options; selective building with partners ranked second.

![Project returns](02_report/charts/02_irr.svg)

## Recommendation

**Operate first, build selectively.** At most one offshore commitment a year, and only if it passes five gates: indexed revenue, a stress-tested return, a signed partner, exposure limits, and a second supplier or fixed price. If nothing passes by 2029, return cash.

## Implementation considerations

![Roadmap](02_report/charts/06_roadmap.svg)

The report sets out the roadmap, KPIs and risk register (Section 7).

## Method

```mermaid
flowchart TD
  A[Facts and assumptions in one data file] --> B[Workbook scenario model]
  A --> C[Charts]
  B --> D[Options and sensitivity]
  C --> E[Report and deck]
  D --> E
  E --> F[Automated checks]
```

- **Single source:** `01_evidence/data.py` holds every fact (with source, period, label and status), assumption, score and scenario. The workbook, charts, report and deck are all built from it.
- **Labels:** every claim is marked [F] company fact, [X] independent evidence, [A] analysis, [R] recommendation or [S] illustrative scenario. Scenarios are not forecasts. The model wind farm uses UK government cost data and represents no Ørsted project.
- **Automated checks:** 222 workbook checks recalculate every formula with an independent engine and compare it with Python. Another 33 check the figures typed into the report and confirm it is Arial only and 15–20 pages.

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

## Business value

**Delivered:** a transparent model linking assumptions to a recommendation. **Potential use:** a way to screen capital commitments. It has not been used by any company.

## Repository structure

```
00_scope/        scoping proposal and research plan
01_evidence/     data.py (facts, sources, model), workbook builder and checks, workbook
02_report/       report text (report.md), charts, report and deck builders, number checks
03_deliverables/ final report and deck
```

## Rebuild the deliverables

Python 3 with `openpyxl formulas numpy markdown matplotlib pymupdf python-pptx`; Node with `pptxgenjs` and `jszip`; Google Chrome (report PDF); PowerPoint (deck PDF export).
```
python 01_evidence/check_workbook.py
python 02_report/make_charts.py && python 02_report/build_report.py && python 02_report/check_report_numbers.py
node 02_report/build_deck.js
sh 02_report/export_deck_pdf.sh
```
`build_deck.js` expects `PPTX_SKILL` to point to a folder providing `scripts/apply_theme.js` (applies the deck's theme colours).

## Limitations and assumptions

Outside-in view with no confidential data. Project returns, hurdle rates and partner terms are private, so the investment model is illustrative. The IEA report and Iberdrola's own documents could not be opened, so press summaries are used and flagged. Scores and weights are judgements; sensitivity tests show which conclusions depend on them. The Taiwan auction result, German offshore law, UK AR8 and Ørsted's 2026 annual report were pending at the cut-off.

Fonts: Arial throughout (report, charts, workbook and deck).

## Skills demonstrated

- Industry and competitor analysis.
- Project return and funding scenarios.
- Sensitivity testing and stating which conclusions depend on judgement.
- Executive communication.

## Author

**Dinesh Navaneethan**<br>
MSc Artificial Intelligence with Business Strategy — Aston University

[Portfolio](https://dinesh-0707.github.io/portfolio/) · [LinkedIn](https://www.linkedin.com/in/dineshnavaneethan/)
