# arc42 architecture documentation

Shasroi Bazar (shown as "BazarWatch BD" in its window) is a small desktop app in Python. A
Tkinter window talks to one manager class; the manager uses separate modules for input checks,
NumPy calculations and file access, and keeps all data in four JSON and CSV files next to the
code. A separate script turns the raw World Food Programme price file into the read-only
dataset the app ships with. There is no server and no database.

| § | Section | Summary |
|---|---------|---------|
| 1 | [Introduction and Goals](01-introduction-and-goals.md) | Price tracker for Dhaka-area shoppers; goals: reliability, correctness, maintainability, usability, privacy |
| 2 | [Architecture Constraints](02-architecture-constraints.md) | Course brief rules (approved libraries, file formats), Python 3.10+, NumPy only dependency |
| 3 | [Context and Scope](03-context-and-scope.md) | Shopper, Maintainer, WFP file, TCB prices typed by hand, Windows DPI call; no network |
| 4 | [Solution Strategy](04-solution-strategy.md) | Tkinter + NumPy, layered modules behind `BazarManager`, JSON/CSV files, seeded WFP data, two-rule alert |
| 5 | [Building Block View](05-building-block-view.md) | Desktop App, Data Files, Reports Folder, Dataset Prep Script; nine modules inside the app |
| 6 | [Runtime View](06-runtime-view.md) | Start-up loading, saving a price with its alert, edit / delete, basket planning |
| 7 | [Deployment View](07-deployment-view.md) | Runs from source on one computer; all settings are constants in `config.py` |
| 8 | [Crosscutting Concepts](08-crosscutting-concepts.md) | Domain model, persistence, validation, `BazarError` handling, recent window, UI refresh, tests, privacy |
| 9 | [Architecture Decisions](09-architecture-decisions.md) | Seven ADRs |
| 10 | [Quality Requirements](10-quality-requirements.md) | Ten scenarios, most checked by named unit tests |
| 11 | [Risks and Technical Debt](11-risks-and-technical-debt.md) | Test data shipped as real data, a recent window that can lose all WFP data, non-atomic saves, no CI |
| 12 | [Glossary](12-glossary.md) | Bazar, Spike / Watch / Normal, split plan, TCB, WFP, z-score and more |

## Quick tour

For a 10-minute overview read [§1](01-introduction-and-goals.md),
[§3](03-context-and-scope.md), [§4](04-solution-strategy.md) and
[§5](05-building-block-view.md).
