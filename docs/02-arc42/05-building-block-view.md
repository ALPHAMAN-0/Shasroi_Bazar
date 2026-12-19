# 5. Building Block View

How Shasroi Bazar is split into parts, from the whole system down to its Python modules. Updated
on 2026-12-19 for the final-term extension.

## Level 1: whitebox of Shasroi Bazar

Shasroi Bazar is one desktop program plus the files it reads and writes. Around it are three
scripts (dataset prep, online data, online analysis), a notebook that runs the same analysis, and
the tests. Diagram: [C4 Level 2](../03-c4-model/02-container.md).

| Building block | Responsibility | Source path |
|----------------|----------------|-------------|
| Desktop App | The running program: window, validation, analysis, file access, the Online Shops tab | `Shasroi_Bazar/main.py` and the modules listed in Level 2 |
| Data Files | Products, WFP prices, the Shopper's prices, basket and budget | `Shasroi_Bazar/data/` |
| Reports Folder | Saved `.txt` reports; created on the first save and gitignored | `config.REPORTS_FOLDER` in `Shasroi_Bazar/config.py` |
| Dataset Prep Script | Builds `data/dataset_prices.csv` from the raw WFP file | `Shasroi_Bazar/prepare_dataset.py` |
| (Final term) Online Data Script | Cleans the four raw shop files into `data/online/products_clean.csv` | `Shasroi_Bazar/online_data.py` |
| (Final term) Online Analysis Script | Tables, ten charts, eight models and the price check file | `Shasroi_Bazar/online_analysis.py` |
| (Final term) Analysis Notebook | The eight-step workflow, with the questions and the reasoning | `Shasroi_Bazar/final_term_analysis.ipynb` |
| (Final term) Online Data Files | Raw shop files (unchanged), the clean table, the price check, the staples | `Shasroi_Bazar/data/online/` |
| (Final term) Figures Folder | Ten PNG charts, `fig01` to `fig10` | `Shasroi_Bazar/figures/` |
| Unit tests (run by the Maintainer, not part of the running app) | 84 tests: 54 for the mid-term code (models, validators, analytics, manager, window) and 30 for the final term (online data and online analysis) | `Shasroi_Bazar/tests/` |

## Level 2: inside the Desktop App

Diagram: [C4 Level 3, Desktop App](../03-c4-model/03-component.md#desktop-app), and
[C4 Level 3, Online Shops](../03-c4-model/03-component.md#online-shops-and-the-online-data-scripts-final-term).

| Building block | Responsibility | Source path |
|----------------|----------------|-------------|
| Entry Point | Makes the window DPI-aware on Windows and starts it | `Shasroi_Bazar/main.py` |
| Main Window | `BazarApp` with header, summary cards and the tabs Add Price, Records, Statistics, My Basket and Online Shops; `EditDialog`; `SummaryCard` | `Shasroi_Bazar/gui.py` |
| Theme | Colours, fonts and `ttk` styles; `screen_factor()` | `Shasroi_Bazar/theme.py` |
| Bazar Manager | In-memory state and every operation the mid-term tabs offer | `Shasroi_Bazar/manager.py` |
| Validators | Input checks and the `BazarError` family | `Shasroi_Bazar/validators.py` |
| Analytics | Alert level, statistics, recent window, cheapest market, basket plan, budget status (NumPy) | `Shasroi_Bazar/analytics.py` |
| Domain Models | `Product`, `PerishableProduct`, `PriceRecord` | `Shasroi_Bazar/models.py` |
| File Handler | Load and save JSON, CSV and TXT; collect problems | `Shasroi_Bazar/file_handler.py` |
| Config | Constants: file names, markets, limits, the `ONLINE_*` settings and `RANDOM_SEED` | `Shasroi_Bazar/config.py` |
| (Final term) Online Shops Tab | `OnlineTab` in the window: search, the staples table and the price check form | `Shasroi_Bazar/gui.py` |
| (Final term) Online Prices | `OnlinePrices`: loads the online files, searches, trains and uses the fair-price model | `Shasroi_Bazar/online_manager.py` |
| (Final term) Online Data Module | Reading, cleaning and the rules for sizes, categories and staples | `Shasroi_Bazar/online_data.py` |
| (Final term) Online Analysis Module | Tables, models, evaluation, price levels, charts | `Shasroi_Bazar/online_analysis.py` |

## Important interfaces

The mid-term tabs use only the public methods of `BazarManager`. Their results have fixed
shapes:

| Method | Returns |
|--------|---------|
| `add_price(product_id, market, day, price_text)` / `update_price(record_id, market, day, price_text)` | The saved `PriceRecord`; raises a `BazarError` subclass on bad input |
| `delete_price(record_id)`, `set_reference_price(product_id, text)`, `set_basket_item(product_id, quantity_text)`, `remove_basket_item(product_id)`, `set_budget(text)` | Nothing; saves the changed file; raises `BazarError` on failure |
| `search(text, product_id)` | List of `PriceRecord`, newest first |
| `alert_for(record)` | `(level, z, pct)`; `z` or `pct` is `None` when that rule cannot run |
| `all_alerts()` | `{record_id: (level, z, pct)}` for every record |
| `alert_counts()` | `{"Normal": n, "Watch": n, "Spike": n}` over the recent window |
| `statistics()` | One dict per product: `count`, `mean`, `median`, `min`, `max`, `std`, `latest`, `latest_date`, `product`, `cheapest` |
| `basket_plan()` | Dict with `totals`, `best_market`, `best_total`, `split_plan`, `split_total`, `saving`, `unpriced`, `status`, `budget_percent` |
| `save_report()` | Path of the written report |
| `problems` (attribute) | List of messages about missing or broken files found by `load_all()` |

The Online Shops tab uses `OnlinePrices` (`Shasroi_Bazar/online_manager.py`), not `BazarManager`:

| Method | Returns |
|--------|---------|
| `OnlinePrices(folder, market_file)` | An object that has already loaded the files; `problems` lists missing files (for example "Run 'python online_data.py' first") |
| `has_data()`, `summary()` | Whether any product is loaded; `{"products", "stores", "staples"}` counts |
| `stores()`, `categories()` | The drop-down values, with "All stores" and "All categories" first |
| `search(text, store, category)` | A `DataFrame` of matching products, sorted by base unit, unit price and price |
| `train_model()` | Nothing; fits `PriceModel` on the rows that are not outliers (a few seconds) |
| `check_price(name, store, price_text)` | A dict with `name`, `store`, `price`, `fair_price`, `category`, `size`, `percent`, `z`, `level`; raises `BazarError` on bad input |

The analysis functions return plain tables, so the scripts, the app and the notebook share them:
`online_data.clean(raw)` returns the clean table and a list of `(step, rows, note)`; `online_analysis.run_all(data)`
returns a dict of tables, the model results and the trained-model details.

**Evidence:** `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/analytics.py`, `Shasroi_Bazar/config.py`, `Shasroi_Bazar/online_manager.py`, `Shasroi_Bazar/online_data.py`, `Shasroi_Bazar/online_analysis.py`, `Shasroi_Bazar/tests/`
