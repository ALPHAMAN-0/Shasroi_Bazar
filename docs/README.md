# Shasroi Bazar: documentation

Shasroi Bazar (window title "BazarWatch BD") is a Python desktop app that helps families and
students in the Dhaka area record food prices, spot price spikes, find the cheapest market
and plan a weekly basket within a budget. It uses Tkinter for the window, NumPy for the
calculations and JSON / CSV files for storage, seeded with real World Food Programme prices.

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
| Running it | [arc42 §7 Deployment view](02-arc42/07-deployment-view.md) |
| Preparing the viva | [arc42 §6 Runtime view](02-arc42/06-runtime-view.md) and [§11 Risks](02-arc42/11-risks-and-technical-debt.md) |

## Other documentation

- [README.md](../README.md): project overview with screenshots, diagrams, setup and test instructions.
- [Shasroi_Bazar/README.md](../Shasroi_Bazar/README.md): the app folder's own README (written when the folder was called `BazarWatch_Easy`).
- [Shasroi_Bazar/docs/REPORT.md](../Shasroi_Bazar/docs/REPORT.md): mid-term report draft with "[fill in]" gaps.
- [Shasroi_Bazar/docs/screenshots/](../Shasroi_Bazar/docs/screenshots/): four app screenshots and a sample saved report.
- [Submission/](../Submission/): the submitted mid-term report (PDF, DOCX) and presentation (PPTX).
- `Python_Midterm_Project_Requirements_Fall_26_27.pdf` (repository root): the mid-term course brief.
- [Final.md](../Final.md): the final-term course brief explained, with a checklist and how it applies to this app.

## Status

| Generated | Commit | Scope |
|-----------|--------|-------|
| 2026-12-19 | `7e7b6ad` | Whole repository: first version of all five pillars |
