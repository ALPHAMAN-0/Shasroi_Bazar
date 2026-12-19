# Requirements Traceability Matrix

The requirements below come from three places: the mid-term course brief
(`Python_Midterm_Project_Requirements_Fall_26_27.pdf`, whose own IDs are written "brief FR-1"
and so on), the feature lists in `README.md` and `Shasroi_Bazar/README.md`, and behaviour the
code clearly implements. They were traced against commit `7e7b6ad` on 2026-12-19. Tests were
read, not run.

**Status legend:** `Implemented` (code exists and does what the requirement says) ·
`Partial` (some of it exists) · `Not implemented` (stated but missing in code) ·
`Unverified` (code exists, but reading it cannot tell whether it works) · `Removed`
(dropped, kept for history).

## Functional requirements

| ID | Requirement | Source | Design | Implementation | Verification | Status |
|----|-------------|--------|--------|----------------|--------------|--------|
| FR-01 | The Shopper can add a price with product, market, date and price; it gets the next ID `M0001`, `M0002`… | `README.md` | [§6 Save a price](../02-arc42/06-runtime-view.md#save-a-price-and-show-its-alert), [ADR-0005](../04-adr/0005-separate-modules-behind-a-single-bazar-manager.md) | `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/gui.py` | `Shasroi_Bazar/tests/test_manager.py`, `Shasroi_Bazar/tests/test_gui.py` | Implemented |
| FR-02 | Right after saving, the app shows the price's level (Normal, Watch or Spike) with its z-score and percent over reference | `README.md` | [ADR-0007](../04-adr/0007-flag-prices-with-two-rules-and-looser-perishable-limits.md), [§6 Save a price](../02-arc42/06-runtime-view.md#save-a-price-and-show-its-alert) | `Shasroi_Bazar/analytics.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/gui.py` | `Shasroi_Bazar/tests/test_analytics.py`, `Shasroi_Bazar/tests/test_manager.py`, `Shasroi_Bazar/tests/test_gui.py` | Implemented |
| FR-03 | Perishable products (onion, potato, green chilli) use looser alert limits: z ≥ 2.5 and +25 % instead of z ≥ 2.0 and +15 % | `README.md` | [ADR-0007](../04-adr/0007-flag-prices-with-two-rules-and-looser-perishable-limits.md), [C4 Level 4](../03-c4-model/04-code.md) | `Shasroi_Bazar/models.py`, `Shasroi_Bazar/config.py`, `Shasroi_Bazar/data/products.json` | `Shasroi_Bazar/tests/test_models.py`, `Shasroi_Bazar/tests/test_analytics.py` | Implemented |
| FR-04 | The Records tab lists all WFP and own prices, newest first, with source, level, z-score and percent over reference | `README.md` | [§5 Level 2](../02-arc42/05-building-block-view.md#level-2-inside-the-desktop-app) | `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/manager.py` | `Shasroi_Bazar/tests/test_gui.py` | Implemented |
| FR-05 | The Shopper can search records by ID, product ID or name, market or date, and filter by product | `README.md` | [§5 Important interfaces](../02-arc42/05-building-block-view.md#important-interfaces) | `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/gui.py` | `Shasroi_Bazar/tests/test_manager.py` | Implemented |
| FR-06 | The Shopper can edit the market, date and price of an own price | `README.md` | [§6 Edit or delete](../02-arc42/06-runtime-view.md#edit-or-delete-one-of-the-shoppers-prices) | `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/gui.py` | `Shasroi_Bazar/tests/test_manager.py` | Implemented |
| FR-07 | The Shopper can delete an own price after a yes/no confirmation | `README.md` | [§6 Edit or delete](../02-arc42/06-runtime-view.md#edit-or-delete-one-of-the-shoppers-prices) | `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/gui.py` | `Shasroi_Bazar/tests/test_manager.py` | Implemented |
| FR-08 | WFP dataset prices cannot be edited or deleted | `README.md` | [ADR-0006](../04-adr/0006-seed-with-read-only-wfp-prices-prepared-offline.md) | `Shasroi_Bazar/models.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/gui.py` | `Shasroi_Bazar/tests/test_manager.py`, `Shasroi_Bazar/tests/test_models.py` | Implemented |
| FR-09 | The Statistics tab shows count, mean, median, min, max and sample standard deviation per product | `README.md` | [ADR-0003](../04-adr/0003-use-numpy-for-calculations-and-plain-python-for-rules.md), [§8 Price analysis](../02-arc42/08-crosscutting-concepts.md#price-analysis-and-the-recent-window) | `Shasroi_Bazar/analytics.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/gui.py` | `Shasroi_Bazar/tests/test_analytics.py` | Implemented |
| FR-10 | For each product the app shows the cheapest market and its average price over the recent window (365 days before the newest price) | `README.md` | [§8 Price analysis](../02-arc42/08-crosscutting-concepts.md#price-analysis-and-the-recent-window), [ADR-0006](../04-adr/0006-seed-with-read-only-wfp-prices-prepared-offline.md) | `Shasroi_Bazar/analytics.py`, `Shasroi_Bazar/manager.py` | `Shasroi_Bazar/tests/test_analytics.py` | Implemented |
| FR-11 | The Statistics tab lists every Watch and Spike price, newest first | `README.md` | [§8 Price analysis](../02-arc42/08-crosscutting-concepts.md#price-analysis-and-the-recent-window) | `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/manager.py` | None (no automated test) | Implemented |
| FR-12 | The Shopper can set or remove a product's reference price; it is saved to `products.json` | `README.md` | [ADR-0007](../04-adr/0007-flag-prices-with-two-rules-and-looser-perishable-limits.md), [§8 Persistence](../02-arc42/08-crosscutting-concepts.md#persistence) | `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/file_handler.py` | `Shasroi_Bazar/tests/test_manager.py` | Implemented |
| FR-13 | The Shopper can save a text report (product summary, recent Spike and Watch prices, basket, data credit) to `reports/report_YYYY-MM-DD.txt` | `README.md` | [§8 Persistence](../02-arc42/08-crosscutting-concepts.md#persistence) | `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/file_handler.py`, `Shasroi_Bazar/gui.py` | `Shasroi_Bazar/tests/test_manager.py` | Implemented |
| FR-14 | The Shopper can add, update and remove basket items with a quantity | `README.md` | [§6 Plan a basket](../02-arc42/06-runtime-view.md#plan-a-basket-within-a-budget) | `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/gui.py` | `Shasroi_Bazar/tests/test_manager.py`, `Shasroi_Bazar/tests/test_gui.py` | Implemented |
| FR-15 | The basket plan shows the total at each market that sells every item, the best single market, the split plan (each item at its cheapest market), the saving, and items with no recent price | `README.md` | [§6 Plan a basket](../02-arc42/06-runtime-view.md#plan-a-basket-within-a-budget), [ADR-0003](../04-adr/0003-use-numpy-for-calculations-and-plain-python-for-rules.md) | `Shasroi_Bazar/analytics.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/gui.py` | `Shasroi_Bazar/tests/test_analytics.py`, `Shasroi_Bazar/tests/test_manager.py` | Implemented |
| FR-16 | The Shopper can set a weekly budget and sees Within / Close to / Over budget (or No budget) with a coloured progress bar | `README.md` | [§6 Plan a basket](../02-arc42/06-runtime-view.md#plan-a-basket-within-a-budget) | `Shasroi_Bazar/analytics.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/theme.py` | `Shasroi_Bazar/tests/test_analytics.py`, `Shasroi_Bazar/tests/test_manager.py`, `Shasroi_Bazar/tests/test_gui.py` | Implemented |
| FR-17 | Four summary cards always show the number of prices, Spike and Watch counts in the recent window, the basket split total and the budget used | `README.md` | [§8 User interface](../02-arc42/08-crosscutting-concepts.md#user-interface-and-state) | `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/manager.py` | `Shasroi_Bazar/tests/test_gui.py`, `Shasroi_Bazar/tests/test_manager.py` | Implemented |
| FR-18 | All data is loaded when the app starts and saved after every change, so nothing is lost when it closes (brief FR-3) | `Python_Midterm_Project_Requirements_Fall_26_27.pdf` | [ADR-0004](../04-adr/0004-store-data-in-local-json-and-csv-files.md), [§8 Persistence](../02-arc42/08-crosscutting-concepts.md#persistence) | `Shasroi_Bazar/file_handler.py`, `Shasroi_Bazar/manager.py` | `Shasroi_Bazar/tests/test_manager.py` | Implemented |
| FR-19 | The Maintainer can rebuild `data/dataset_prices.csv` from the raw WFP file: retail BDT prices, 4 markets, 10 products, from 2024-01-01, no duplicates | `README.md` | [ADR-0006](../04-adr/0006-seed-with-read-only-wfp-prices-prepared-offline.md), [C4 Level 2](../03-c4-model/02-container.md) | `Shasroi_Bazar/prepare_dataset.py` | None (no automated test) | Implemented |
| FR-20 | Problems found while loading (missing or broken files, skipped rows) are listed in one warning when the window opens | `Shasroi_Bazar/README.md` | [§6 Start the app](../02-arc42/06-runtime-view.md#start-the-app-and-load-the-data) | `Shasroi_Bazar/file_handler.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/gui.py` | `Shasroi_Bazar/tests/test_manager.py` | Implemented |

## Non-functional requirements

| ID | Requirement | Source | Design | Implementation | Verification | Status |
|----|-------------|--------|--------|----------------|--------------|--------|
| NFR-01 | Invalid input is refused with a clear message and nothing is saved: empty or non-numeric values, price outside 0–100000, quantity outside 0–1000, budget outside 0–1000000, date not `YYYY-MM-DD` or in the future, unknown market (brief FR-4, §9) | `Python_Midterm_Project_Requirements_Fall_26_27.pdf` | [§8 Input validation](../02-arc42/08-crosscutting-concepts.md#input-validation) | `Shasroi_Bazar/validators.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/config.py` | `Shasroi_Bazar/tests/test_validators.py`, `Shasroi_Bazar/tests/test_manager.py` | Implemented |
| NFR-02 | No duplicates: one own price per product, market and date; record IDs unique within a price file (brief FR-4, §9) | `Python_Midterm_Project_Requirements_Fall_26_27.pdf` | [§8 Input validation](../02-arc42/08-crosscutting-concepts.md#input-validation) | `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/file_handler.py` | `Shasroi_Bazar/tests/test_manager.py` | Implemented |
| NFR-03 | Ordinary user mistakes and unexpected button errors show a message and the app keeps running (brief FR-7) | `Python_Midterm_Project_Requirements_Fall_26_27.pdf` | [§8 Error handling](../02-arc42/08-crosscutting-concepts.md#error-handling) | `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/validators.py`, `Shasroi_Bazar/manager.py` | `Shasroi_Bazar/tests/test_gui.py`, `Shasroi_Bazar/tests/test_manager.py` | Implemented |
| NFR-04 | A missing, empty or broken data file never stops the app: a missing `my_prices.csv` is created, broken JSON starts empty with a warning, bad CSV rows are skipped with their line number, save errors become a clear message (brief §8, §9) | `Python_Midterm_Project_Requirements_Fall_26_27.pdf` | [§8 Error handling](../02-arc42/08-crosscutting-concepts.md#error-handling), [ADR-0004](../04-adr/0004-store-data-in-local-json-and-csv-files.md) | `Shasroi_Bazar/file_handler.py`, `Shasroi_Bazar/manager.py` | `Shasroi_Bazar/tests/test_manager.py` | Implemented |
| NFR-05 | The code is split into functions and classes with one job each; the window calls only `BazarManager` and never reads files or does calculations (brief FR-6, §7) | `Python_Midterm_Project_Requirements_Fall_26_27.pdf` | [ADR-0005](../04-adr/0005-separate-modules-behind-a-single-bazar-manager.md), [C4 Level 3](../03-c4-model/03-component.md) | `Shasroi_Bazar/*.py` | None (no automated test) | Implemented |
| NFR-06 | Only approved libraries are used (NumPy and Tkinter) plus the standard library; NumPy is the only package to install (brief §6, §10) | `Python_Midterm_Project_Requirements_Fall_26_27.pdf` | [ADR-0002](../04-adr/0002-build-a-tkinter-desktop-gui.md), [ADR-0003](../04-adr/0003-use-numpy-for-calculations-and-plain-python-for-rules.md) | `Shasroi_Bazar/requirements.txt`, `Shasroi_Bazar/analytics.py`, `Shasroi_Bazar/gui.py` | None (no automated test) | Implemented |
| NFR-07 | The app stores no personal information: only products, markets, dates, prices, basket quantities and a budget | `Shasroi_Bazar/docs/REPORT.md` | [§8 Privacy](../02-arc42/08-crosscutting-concepts.md#privacy) | `Shasroi_Bazar/models.py`, `Shasroi_Bazar/data/` | None (no automated test) | Implemented |
| NFR-08 | The window is sharp and fits the screen on scaled displays (DPI awareness on Windows, sizes scaled by `screen_factor()`) | Inferred from code | [§8 User interface](../02-arc42/08-crosscutting-concepts.md#user-interface-and-state) | `Shasroi_Bazar/main.py`, `Shasroi_Bazar/theme.py`, `Shasroi_Bazar/gui.py` | None (no automated test) | Unverified |

## Coverage summary

| Measure | Count |
|---------|-------|
| Requirements | 28 (20 FR, 8 NFR) |
| With an automated test | 22 (18 FR, 4 NFR) |
| Implemented / Partial / Not implemented / Unverified / Removed | 27 / 0 / 0 / 1 / 0 |

## Gaps

- **No automated test:** FR-11 (Spike and Watch list), FR-19 (dataset script), NFR-05,
  NFR-06, NFR-07, NFR-08.
- **Tested only in part:**
  - FR-17: only the "Prices saved" card is checked in a window test; the alert counts are
    checked through `alert_counts()` in the manager tests.
  - FR-20: the problems list is tested; the warning dialog is not.
  - NFR-02: duplicate own prices are tested; a repeated record ID inside a CSV file is not.
  - NFR-03: `report_callback_exception` (unexpected errors) is not tested.
  - NFR-04: a broken `products.json` and a failed save (`OSError`) are not tested.
- **Unverified:** NFR-08 depends on the Windows display-scaling API and the screen, which
  reading the code cannot confirm.
- **Data quality, not code:** the shipped `data/my_prices.csv` holds an egg price of Tk 6000
  (`M0003`), which skews FR-09 results on a fresh clone; and no product ships with a reference
  price, so FR-02 cannot give Spike until one is set. See
  [arc42 §11](../02-arc42/11-risks-and-technical-debt.md) R-01 and R-04.
