# Shasroi Bazar: documentation

Shasroi Bazar (window title "BazarWatch BD") is a Python desktop app that helps families and
students in the Dhaka area record food prices, spot price spikes, find the cheapest market
and plan a weekly basket within a budget. It uses Tkinter for the window, NumPy for the
calculations and JSON / CSV files for storage, seeded with real World Food Programme prices.
The final-term extension adds 40,848 clean prices from four online shops, an Online Shops tab,
a fair-price check and a Data Science workflow in pandas and scikit-learn.

## The five pillars

| # | Pillar | What it answers | Start here |
|---|--------|-----------------|------------|
| 1 | Docs as Code | How these docs are written, reviewed and kept current | [01-docs-as-code](01-docs-as-code/README.md) |
| 2 | arc42 | The whole architecture, in 12 standard sections | [02-arc42](02-arc42/README.md) |
| 3 | C4 model | Architecture diagrams: context → containers → components → code | [03-c4-model](03-c4-model/README.md) |
| 4 | ADR (MADR) | Why each significant technical decision was made | [04-adr](04-adr/README.md) |
| 5 | RTM | Requirement → design → code → test, and the gaps | [05-rtm](05-rtm/README.md) |

## Where to start

| You are… | Read |
|----------|------|
| New to the project | [arc42 §1 Introduction](02-arc42/01-introduction-and-goals.md), then [C4 Level 1](03-c4-model/01-system-context.md) and [Level 2](03-c4-model/02-container.md) |
| About to change the code | [Docs as Code guide](01-docs-as-code/README.md) and [ADR index](04-adr/README.md) |
| Reviewing or testing | [Traceability matrix](05-rtm/README.md) |
| Running or deploying it | [arc42 §7 Deployment view](02-arc42/07-deployment-view.md) |
| Working on the online prices or the analysis | [C4 Level 3, Online Shops](03-c4-model/03-component.md#online-shops-and-the-online-data-scripts-final-term), [arc42 §6 Clean and check online prices](02-arc42/06-runtime-view.md#clean-the-online-shop-data-final-term) and [ADR-0008 to ADR-0013](04-adr/README.md) |
| Preparing the viva | [arc42 §6 Runtime view](02-arc42/06-runtime-view.md) and [§11 Risks](02-arc42/11-risks-and-technical-debt.md) |

## Other documentation

- [README.md](../README.md): project overview with screenshots, diagrams, setup and test instructions.
- [Shasroi_Bazar/README.md](../Shasroi_Bazar/README.md): the app folder's own README (written when the folder was called `BazarWatch_Easy`). It also covers the final-term online data and the commands for it.
- [Shasroi_Bazar/final_term_analysis.ipynb](../Shasroi_Bazar/final_term_analysis.ipynb): the final-term notebook, the eight-step Data Science workflow with the analytical questions Q1 to Q7.
- [Shasroi_Bazar/docs/REPORT.md](../Shasroi_Bazar/docs/REPORT.md): mid-term report draft with "[fill in]" gaps.
- [Shasroi_Bazar/docs/screenshots/](../Shasroi_Bazar/docs/screenshots/): four app screenshots and a sample saved report.
- [Submission/](../Submission/): the report and presentation folder. It holds the mid-term report and presentation, and the final-term report (Markdown, DOCX and PDF). The final-term presentation is being prepared.
- `Python_Midterm_Project_Requirements_Fall_26_27.pdf` (repository root): the mid-term course brief.
- [Final.md](../Final.md): the final-term course brief explained, with a checklist and how it applies to this app.

## Status

| Generated | Commit | Scope |
|-----------|--------|-------|
| 2026-12-19 | `8c8e652` | Final-term extension (uncommitted changes included): online data pipeline, analysis and models, notebook, Online Shops tab, ADR-0008 to ADR-0013, final-term RTM rows |
| 2026-12-19 | `7e7b6ad` | Whole repository: first version of all five pillars |
