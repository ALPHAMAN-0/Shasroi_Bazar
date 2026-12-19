# arc42 architecture documentation

Shasroi Bazar (shown as "BazarWatch BD" in its window) is a small desktop app in Python. A
Tkinter window talks to one manager class; the manager uses separate modules for input checks,
NumPy calculations and file access, and keeps all data in JSON and CSV files next to the code.
A separate script turns the raw World Food Programme price file into the read-only dataset the
app ships with. There is no server and no database.

The final-term extension (updated 2026-12-19) adds 40,848 clean online shop prices from four shops,
an Online Shops tab in the window, two analysis scripts and a notebook. The scripts use pandas and
scikit-learn, and the app reads their output files. The sections below describe both parts.

| § | Section | Summary |
|---|---------|---------|
| 1 | [Introduction and Goals](01-introduction-and-goals.md) | Price tracker for Dhaka-area shoppers; mid-term goals, final-term goals (online prices, fair price, trap warning, workflow); quality goals: reliability, correctness, maintainability, reproducibility, usability, privacy |
| 2 | [Architecture Constraints](02-architecture-constraints.md) | Course brief rules (approved libraries, file formats), Python 3.10+, NumPy for the mid-term code and the brief's libraries for the final term, the offline and snapshot data limits |
| 3 | [Context and Scope](03-context-and-scope.md) | Shopper, Maintainer, WFP file, the four online shops (copied by hand), TCB prices typed by hand, Windows DPI call; no network |
| 4 | [Solution Strategy](04-solution-strategy.md) | Tkinter, layered modules behind `BazarManager`, JSON/CSV files, seeded WFP data, two-rule alert; final term: pandas and scikit-learn, one clean CSV, flagged outliers, grouped evaluation, one seed |
| 5 | [Building Block View](05-building-block-view.md) | Desktop App, Data Files, Reports Folder, Dataset Prep Script; final term: Online Data and Analysis scripts, notebook, online files, figures; `OnlinePrices` interface |
| 6 | [Runtime View](06-runtime-view.md) | Start-up loading, saving a price with its alert, edit / delete, basket planning; final term: cleaning the online data, checking an online price |
| 7 | [Deployment View](07-deployment-view.md) | Runs from source on one computer with `requirements.txt`; commands for the online scripts and the notebook; all settings are constants in `config.py` |
| 8 | [Crosscutting Concepts](08-crosscutting-concepts.md) | Domain model, persistence, validation, `BazarError` handling, recent window, UI refresh, reproducibility and leak-free evaluation, online cleaning, tests, privacy |
| 9 | [Architecture Decisions](09-architecture-decisions.md) | Thirteen ADRs: seven mid-term, six final-term |
| 10 | [Quality Requirements](10-quality-requirements.md) | Fifteen scenarios: ten for the mid-term app, five for the final-term extension |
| 11 | [Risks and Technical Debt](11-risks-and-technical-debt.md) | 25 risks: mid-term data, dates and naming; final-term snapshot, model error, trap classifier, data terms, manager bypass |
| 12 | [Glossary](12-glossary.md) | Bazar, Spike / Watch / Normal, split plan, TCB, WFP, z-score; final term: fair price, R², ROC-AUC, GroupKFold and more |

## Quick tour

For a 10-minute overview read [§1](01-introduction-and-goals.md),
[§3](03-context-and-scope.md), [§4](04-solution-strategy.md) and
[§5](05-building-block-view.md). For the final-term extension, add [§6](06-runtime-view.md#clean-the-online-shop-data-final-term)
and [§8](08-crosscutting-concepts.md#reproducibility-and-leak-free-evaluation-final-term).
