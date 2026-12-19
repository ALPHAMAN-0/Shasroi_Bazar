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
| `numpy>=1.24` is the only package to install | `Shasroi_Bazar/requirements.txt` |
| Tkinter must be present in the Python install (on Ubuntu: `python3-tk`) | README "Getting started" |
| Desktop, single user, offline | No network code; all paths are under `config.BASE_FOLDER` (`Shasroi_Bazar/config.py`) |
| The WFP data ends on 2026-08-15 and is refreshed only by hand | `Shasroi_Bazar/data/dataset_prices.csv`, `Shasroi_Bazar/prepare_dataset.py` ([ADR-0006](../04-adr/0006-seed-with-read-only-wfp-prices-prepared-offline.md)) |

## Organisational constraints

| Constraint | Background / evidence |
|------------|-----------------------|
| Group mid-term project for CSC 4162 Programming in Python, Fall 2026–27, 40 marks | Brief, page 1 |
| Must show variables, operators, conditionals, loops, functions, list, tuple, set, dict, file and exception handling, OOP and an approved library | Brief §1 and §4 |
| Deliverables: all `.py` files with a clear main file, data files, a report in a set format, screenshots, a live demo and viva | Brief §12 to §14; report files in `Submission/` and `Shasroi_Bazar/docs/REPORT.md` |
| Group members must be able to explain and change any part of the code | Brief §15 (academic integrity) |
| WFP data is licensed CC BY-IGO and must be credited | Last line of every saved report (`Shasroi_Bazar/manager.py`), README "Data source" |
| No licence file for the code itself | Not applicable: no `LICENSE` file in the repository |

## Conventions

| Constraint | Background / evidence |
|------------|-----------------------|
| `snake_case` functions and variables, `CamelCase` classes, `UPPER_CASE` constants in `config.py` | Seen in all modules |
| Type hints on function signatures | All modules |
| Almost no comments or docstrings | They were removed in commit `4c1f296` ("removing unnecessary docstrings and comments") |
| Short, plain-English user messages ("Price must be a number.") | `Shasroi_Bazar/validators.py`, `Shasroi_Bazar/file_handler.py` |
| Dates stored as ISO text `YYYY-MM-DD`; record IDs `D0001` (dataset) and `M0001` (mine) | `Shasroi_Bazar/models.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/prepare_dataset.py` |
| Tests use `unittest`, live in `tests/test_*.py` and are run from the `Shasroi_Bazar` folder | `Shasroi_Bazar/tests/`, README "Tests" |
| No linter, formatter or CI configuration | Not applicable: none found in the repository |

**Evidence:** `Python_Midterm_Project_Requirements_Fall_26_27.pdf`, `README.md`, `Shasroi_Bazar/requirements.txt`, `Shasroi_Bazar/config.py`, `Shasroi_Bazar/models.py`, `Shasroi_Bazar/tests/`
