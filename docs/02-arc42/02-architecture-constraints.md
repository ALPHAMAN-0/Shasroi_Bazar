# 2. Architecture Constraints

The fixed conditions the design had to respect: the course brief, the platform and the
conventions seen in the code.

## Technical constraints

| Constraint | Background / evidence |
|------------|-----------------------|
| Python 3.10 or newer | README "Getting started". Function signatures use `X \| None` type hints, which Python 3.9 rejects (`Shasroi_Bazar/models.py`, `Shasroi_Bazar/validators.py`) |
| Only approved libraries: NumPy, Tkinter or Pygame; anything else needs the instructor's approval | Brief §6. The app uses NumPy and Tkinter only ([ADR-0002](../04-adr/0002-build-a-tkinter-desktop-gui.md), [ADR-0003](../04-adr/0003-use-numpy-for-calculations-and-plain-python-for-rules.md)) |
| Libraries must not hide the required programming logic | Brief §10. Rules such as the alert level and budget status are plain Python |
| Data saved as `.txt`, `.csv` or `.json` and kept after the program closes | Brief §8 and FR-3 ([ADR-0004](../04-adr/0004-store-data-in-local-json-and-csv-files.md)) |
| Mid-term code: NumPy is the only package it needs. Final term: `requirements.txt` lists `numpy>=1.24`, `pandas>=2.1`, `matplotlib>=3.8`, `seaborn>=0.13`, `scikit-learn>=1.3` and `jupyter` (the last only to open the notebook) | `Shasroi_Bazar/requirements.txt`; [ADR-0003](../04-adr/0003-use-numpy-for-calculations-and-plain-python-for-rules.md) for the mid-term code, [ADR-0008](../04-adr/0008-use-pandas-scikit-learn-and-matplotlib-for-the-final-term-analysis.md) for the final term |
| Final term: the libraries recommended in the brief (NumPy, pandas, Matplotlib, Seaborn, scikit-learn). Machine learning is optional, but the approach must be evaluated | `Final.md` §2 and §4 |
| Tkinter must be present in the Python install (on Ubuntu: `python3-tk`) | README "Getting started" |
| Desktop, single user, offline | No network code in any `.py` file; all paths are under `config.BASE_FOLDER` (`Shasroi_Bazar/config.py`) |
| The online shop data is a fixed snapshot (collected 10-12 Nov 2026). The app reads copies of the files and never fetches the shops | `Shasroi_Bazar/data/online/raw/`, `Shasroi_Bazar/README.md` (final-term section) |
| The WFP data ends on 2026-08-15 and is refreshed only by hand | `Shasroi_Bazar/data/dataset_prices.csv`, `Shasroi_Bazar/prepare_dataset.py` ([ADR-0006](../04-adr/0006-seed-with-read-only-wfp-prices-prepared-offline.md)) |

## Organisational constraints

| Constraint | Background / evidence |
|------------|-----------------------|
| Group mid-term project for CSC 4162 Programming in Python, Fall 2026–27, 40 marks | Brief, page 1 |
| Must show variables, operators, conditionals, loops, functions, list, tuple, set, dict, file and exception handling, OOP and an approved library | Brief §1 and §4 |
| Deliverables: all `.py` files with a clear main file, data files, a report in a set format, screenshots, a live demo and viva | Brief §12 to §14; report files in `Submission/` and `Shasroi_Bazar/docs/REPORT.md` |
| Group members must be able to explain and change any part of the code | Brief §15 (academic integrity) |
| Final term: a report of at most 7 pages, the source code and the dataset, submitted by 19 December 2026; presentations on 20 and 21 December 2026 | `Final.md` §5 and §6 |
| The online shop data comes from the BD_Products_CSV repository. The shops' terms limit copying, and the data is used only for this course project | `Shasroi_Bazar/README.md` (final-term data table) |
| WFP data is licensed CC BY-IGO and must be credited | Last line of every saved report (`Shasroi_Bazar/manager.py`), README "Data source" |
| No licence file for the code itself | Not applicable: no `LICENSE` file in the repository |

## Conventions

| Constraint | Background / evidence |
|------------|-----------------------|
| `snake_case` functions and variables, `CamelCase` classes, `UPPER_CASE` constants in `config.py` | Seen in all modules |
| Type hints on function signatures | All modules |
| Mid-term modules have almost no comments or docstrings. They were removed in commit `4c1f296` ("removing unnecessary docstrings and comments") | `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/analytics.py` |
| Final-term modules have a module docstring and a short docstring for most functions, and say which command runs them (`python online_data.py`, `python online_analysis.py`) | `Shasroi_Bazar/online_data.py`, `Shasroi_Bazar/online_analysis.py`, `Shasroi_Bazar/online_manager.py` |
| Short, plain-English user messages ("Price must be a number.") | `Shasroi_Bazar/validators.py`, `Shasroi_Bazar/file_handler.py` |
| Dates stored as ISO text `YYYY-MM-DD`; record IDs `D0001` (dataset) and `M0001` (mine) | `Shasroi_Bazar/models.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/prepare_dataset.py` |
| Tests use `unittest`, live in `tests/test_*.py` and are run from the `Shasroi_Bazar` folder | `Shasroi_Bazar/tests/`, README "Tests" |
| No linter, formatter or CI configuration | Not applicable: none found in the repository |

**Evidence:** `Python_Midterm_Project_Requirements_Fall_26_27.pdf`, `README.md`, `Shasroi_Bazar/requirements.txt`, `Shasroi_Bazar/config.py`, `Shasroi_Bazar/models.py`, `Shasroi_Bazar/tests/`
