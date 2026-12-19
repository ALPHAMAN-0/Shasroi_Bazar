# 5. Building Block View

How Shasroi Bazar is split into parts, from the whole system down to its Python modules.

## Level 1: whitebox of Shasroi Bazar

Shasroi Bazar is one desktop program plus the files it reads and writes, and a separate
script that prepares the dataset. Diagram: [C4 Level 2](../03-c4-model/02-container.md).

| Building block | Responsibility | Source path |
|----------------|----------------|-------------|
| Desktop App | The running program: window, validation, analysis, file access | `Shasroi_Bazar/main.py` and the modules listed in Level 2 |
| Data Files | Products, WFP prices, the Shopper's prices, basket and budget | `Shasroi_Bazar/data/` |
| Reports Folder | Saved `.txt` reports; created on the first save and gitignored | `config.REPORTS_FOLDER` in `Shasroi_Bazar/config.py` |
| Dataset Prep Script | Builds `data/dataset_prices.csv` from the raw WFP file | `Shasroi_Bazar/prepare_dataset.py` |
| Unit tests (run by the Maintainer, not part of the running app) | 54 tests for models, validators, analytics, manager and window | `Shasroi_Bazar/tests/` |

## Level 2: inside the Desktop App

Diagram: [C4 Level 3, Desktop App](../03-c4-model/03-component.md#desktop-app).

| Building block | Responsibility | Source path |
|----------------|----------------|-------------|
| Entry Point | Makes the window DPI-aware on Windows and starts it | `Shasroi_Bazar/main.py` |
| Main Window | `BazarApp` with header, summary cards and the tabs Add Price, Records, Statistics, My Basket; `EditDialog`; `SummaryCard` | `Shasroi_Bazar/gui.py` |
| Theme | Colours, fonts and `ttk` styles; `screen_factor()` | `Shasroi_Bazar/theme.py` |
| Bazar Manager | In-memory state and every operation the window offers | `Shasroi_Bazar/manager.py` |
| Validators | Input checks and the `BazarError` family | `Shasroi_Bazar/validators.py` |
| Analytics | Alert level, statistics, recent window, cheapest market, basket plan, budget status (NumPy) | `Shasroi_Bazar/analytics.py` |
| Domain Models | `Product`, `PerishableProduct`, `PriceRecord` | `Shasroi_Bazar/models.py` |
| File Handler | Load and save JSON, CSV and TXT; collect problems | `Shasroi_Bazar/file_handler.py` |
| Config | Constants: file names, markets, limits | `Shasroi_Bazar/config.py` |

## Important interfaces

The Main Window uses only the public methods of `BazarManager`. Their results have fixed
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

**Evidence:** `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/analytics.py`, `Shasroi_Bazar/config.py`, `Shasroi_Bazar/tests/`
