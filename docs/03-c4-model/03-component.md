# C4 Level 3: Component, inside the Desktop App

The Python modules inside the Desktop App and how they call each other. For developers who
want to change or extend the code.

## Desktop App

Each component is one module in `Shasroi_Bazar/`. The Main Window never reads files or does
maths itself; it only calls the Bazar Manager ([ADR-0005](../04-adr/0005-separate-modules-behind-a-single-bazar-manager.md)).

Config is read by almost every component (Main Window, Bazar Manager, Validators, Analytics,
Domain Models, File Handler). Those six "reads constants from" arrows are left out of the
diagram so it stays readable; they are listed in the Relationships table.

```mermaid
flowchart TB
    shopper(["<b>Shopper</b><br/>[Person]"])
    subgraph appBoundary ["Desktop App [Container]"]
        entry["<b>Entry Point</b><br/>[Component: main.py]<br/>Sets DPI awareness, starts the window"]
        window["<b>Main Window</b><br/>[Component: gui.py, Tkinter]<br/>Header, summary cards, five tabs,<br/>edit dialog, message boxes"]
        theme["<b>Theme</b><br/>[Component: theme.py, ttk.Style]<br/>Colours, fonts and widget styles"]
        manager["<b>Bazar Manager</b><br/>[Component: manager.py]<br/>Holds the data in memory,<br/>runs every operation"]
        validators["<b>Validators</b><br/>[Component: validators.py]<br/>Checks input, defines BazarError types"]
        analytics["<b>Analytics</b><br/>[Component: analytics.py, NumPy]<br/>Alerts, statistics, cheapest market,<br/>basket plan, budget status"]
        models["<b>Domain Models</b><br/>[Component: models.py]<br/>Product, PerishableProduct, PriceRecord"]
        files["<b>File Handler</b><br/>[Component: file_handler.py, json and csv]<br/>Reads and writes data files and reports"]
        config["<b>Config</b><br/>[Component: config.py]<br/>Markets, alert and input limits, file names"]
    end
    data[("<b>Data Files</b><br/>[Container: JSON and CSV in data/]")]
    reports[("<b>Reports Folder</b><br/>[Container: TXT files in reports/]")]
    windows["<b>Windows OS</b><br/>[External System]"]

    shopper -->|"Clicks and types in<br/>[Tkinter events]"| window
    entry -->|"Creates BazarApp,<br/>runs mainloop"| window
    entry -->|"Sets DPI awareness<br/>[ctypes, Windows only]"| windows
    window -->|"Applies styles from"| theme
    window -->|"Calls add_price, search,<br/>statistics, basket_plan, ..."| manager
    window -->|"Catches BazarError from"| validators
    manager -->|"Validates input with"| validators
    manager -->|"Computes alerts and<br/>plans with"| analytics
    manager -->|"Loads and saves through"| files
    manager -->|"Creates PriceRecord"| models
    analytics -->|"Calls spike_limits and<br/>percent_over_reference on"| models
    files -->|"Builds Product and<br/>PriceRecord from rows"| models
    files -->|"Reads and writes<br/>[JSON, CSV]"| data
    files -->|"Writes<br/>[TXT]"| reports

    classDef c4person fill:#08427b,stroke:#052e56,color:#ffffff
    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4component fill:#85bbf0,stroke:#5d82a8,color:#000000
    classDef c4external fill:#999999,stroke:#6b6b6b,color:#ffffff
    class shopper c4person
    class data,reports c4container
    class entry,window,theme,manager,validators,analytics,models,files,config c4component
    class windows c4external
    style appBoundary fill:none,stroke:#444444,stroke-dasharray:5 5
```

### Elements

| Element | Type | Source path | Responsibility |
|---------|------|-------------|----------------|
| Entry Point | Component | `Shasroi_Bazar/main.py` | `make_text_sharp()` then `BazarApp().mainloop()` |
| Main Window | Component | `Shasroi_Bazar/gui.py` | `BazarApp(tk.Tk)` with the header, four `SummaryCard`s and the tabs Add Price, Records, Statistics, My Basket and Online Shops (`OnlineTab`, see the online section below); `EditDialog(tk.Toplevel)` for editing one price. Calls `refresh_all()` after every change. Shows `manager.problems` in a warning at start-up. Creates one `OnlinePrices` object at start-up |
| Theme | Component | `Shasroi_Bazar/theme.py` | Colour constants, fonts, `ttk` "clam" styles, coloured progress bars, `screen_factor()` for scaled screens |
| Bazar Manager | Component | `Shasroi_Bazar/manager.py` | `BazarManager`: loads all files, add / update / delete own prices, search, alerts, statistics, basket and budget, report text. Wraps `OSError` from saves in `BazarError` |
| Validators | Component | `Shasroi_Bazar/validators.py` | `validate_price`, `validate_quantity`, `validate_budget`, `validate_reference_price`, `validate_date`, `validate_choice`; error classes `BazarError`, `ValidationError`, `DuplicateRecordError`, `RecordNotFoundError` |
| Analytics | Component | `Shasroi_Bazar/analytics.py` | `alert_level`, `product_statistics`, `recent_records`, `market_averages`, `cheapest_market`, `basket_plan`, `budget_percent`, `budget_status`. The only module that imports NumPy |
| Domain Models | Component | `Shasroi_Bazar/models.py` | `Product`, `PerishableProduct`, `PriceRecord`, `product_from_dict()` (see [Level 4](04-code.md)) |
| File Handler | Component | `Shasroi_Bazar/file_handler.py` | `load_products`, `save_products`, `load_prices` (with `check_row`), `save_prices`, `load_basket`, `save_basket`, `save_report`. Returns a list of problems instead of raising on a missing or broken file |
| Config | Component | `Shasroi_Bazar/config.py` | Folder and file names, CSV header, the 4 markets, units, categories, alert levels, alert limits, `MIN_HISTORY`, `RECENT_DAYS`, input limits, budget thresholds |

### Relationships

| From | To | Description | Protocol / technology |
|------|----|-------------|-----------------------|
| Shopper | Main Window | Fills forms, picks from dropdowns, clicks buttons | Tkinter events |
| Entry Point | Main Window | Creates `BazarApp` and runs the event loop | Python call |
| Entry Point | Windows OS | `ctypes.windll.shcore.SetProcessDpiAwareness(1)`. On other systems the `AttributeError` or `OSError` is caught and ignored | `ctypes` |
| Main Window | Theme | `apply_theme()`, colour maps, `screen_factor()` | Python call |
| Main Window | Bazar Manager | Every user action: `add_price`, `update_price`, `delete_price`, `search`, `all_alerts`, `statistics`, `set_reference_price`, `save_report`, `set_basket_item`, `remove_basket_item`, `set_budget`, `basket_plan` | Python call |
| Main Window | Validators | Catches `BazarError` and shows its message | `try` / `except` |
| Main Window | Online Prices | Creates `OnlinePrices()` at start-up and gives it to the Online Shops tab (`OnlineTab`) | Python call |
| Bazar Manager | Validators | Validates market, date, price, quantity, budget and reference price | Python call |
| Bazar Manager | Analytics | Alerts, statistics, recent window, cheapest market, basket plan, budget status | Python call |
| Bazar Manager | File Handler | Loads all files; saves own prices, products, basket and reports | Python call |
| Bazar Manager | Domain Models | Creates `PriceRecord` objects for new prices | Python call |
| Analytics | Domain Models | Reads record and product attributes; calls `spike_limits()` and `percent_over_reference()` | Python call |
| File Handler | Domain Models | `product_from_dict()`, `PriceRecord(...)`, `to_dict()`, `to_row()` | Python call |
| File Handler | Data Files | Reads and writes the four data files | `json`, `csv` |
| File Handler | Reports Folder | Creates the folder if needed and writes the report | Text file |
| Main Window, Bazar Manager, Validators, Analytics, Domain Models, File Handler | Config | Read constants (not drawn) | `import config` |

No component diagram for the Dataset Prep Script: it is one 79-line file with two functions,
`is_wanted()` and `main()`. No component diagram for Data Files or Reports Folder: they are
plain files.

## Online Shops and the online data scripts (final term)

The final-term extension adds an Online Shops tab to the Desktop App and two scripts that prepare
and analyse the online data. The tab does not use `BazarManager`: it has its own object,
`OnlinePrices`, so the mid-term code is not changed. Both scripts and the notebook use the same
modules, so the results match. The Analysis Notebook is a container of its own and has no
component diagram: it is a sequence of cells that call the two modules (its eight steps are in the
notebook itself).

```mermaid
flowchart TB
    shopper(["<b>Shopper</b><br/>[Person]"])
    maintainer(["<b>Maintainer</b><br/>[Person]"])
    window["<b>Main Window</b><br/>[Component: gui.py]<br/>Hosts the Online Shops tab"]
    subgraph onlineBoundary ["Online Shops [Feature in the Desktop App, and two scripts]"]
        tab["<b>Online Shops Tab</b><br/>[Component: OnlineTab in gui.py, Tkinter]<br/>Search, staples vs WFP markets,<br/>price check with Normal / Watch / Spike"]
        prices["<b>Online Prices</b><br/>[Component: online_manager.py]<br/>OnlinePrices: loads the files, searches,<br/>summarises, trains and checks prices"]
        onlineData["<b>Online Data Module</b><br/>[Component: online_data.py, pandas]<br/>Tidies text, reads pack sizes, categories,<br/>staples and outlier flags; cleans the raw files"]
        analysis["<b>Online Analysis Module</b><br/>[Component: online_analysis.py, scikit-learn]<br/>Tables, PriceModel, price_level,<br/>trap classifier, k-means, charts"]
    end
    validators["<b>Validators</b><br/>[Component: validators.py]<br/>validate_price, BazarError"]
    config["<b>Config</b><br/>[Component: config.py]<br/>ONLINE_* limits, file names, RANDOM_SEED"]
    onlineFiles[("<b>Online Data Files</b><br/>[Container: CSV in data/online/]")]
    figures[("<b>Figures Folder</b><br/>[Container: PNG in figures/]")]
    notebook["<b>Analysis Notebook</b><br/>[Container: final_term_analysis.ipynb]<br/>Runs the 8-step workflow"]

    shopper -->|"Types a search or a price<br/>[Tkinter events]"| tab
    window -->|"Places the tab and gives it<br/>the OnlinePrices object"| tab
    tab -->|"Calls search, summary, staples<br/>and check_price"| prices
    tab -->|"Shows BazarError messages from"| validators
    prices -->|"Checks the price with"| validators
    prices -->|"Reads the clean table, filters<br/>by store and category"| onlineData
    prices -->|"Imports PriceModel and price_level<br/>on the first check only"| analysis
    prices -->|"Reads products_clean.csv, price_check.csv<br/>and the staples CSV [pandas]"| onlineFiles
    maintainer -->|"Runs python online_data.py"| onlineData
    maintainer -->|"Runs python online_analysis.py"| analysis
    onlineData -->|"Reads the raw shop files and<br/>writes products_clean.csv"| onlineFiles
    analysis -->|"Writes price_check.csv and the staples CSV"| onlineFiles
    analysis -->|"Saves fig01 to fig10<br/>[Matplotlib]"| figures
    notebook -->|"Imports and calls"| onlineData
    notebook -->|"Imports and calls"| analysis

    classDef c4person fill:#08427b,stroke:#052e56,color:#ffffff
    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4component fill:#85bbf0,stroke:#5d82a8,color:#000000
    class shopper,maintainer c4person
    class onlineFiles,figures,notebook c4container
    class window,tab,prices,onlineData,analysis,validators,config c4component
    style onlineBoundary fill:none,stroke:#444444,stroke-dasharray:5 5
```

### Elements

| Element | Type | Source path | Responsibility |
|---------|------|-------------|----------------|
| Online Shops Tab | Component | `Shasroi_Bazar/gui.py` (`OnlineTab`) | Search box, store and category lists, results table, the staples table (ten rows), and the price check form. Shows "Working..." while the first check trains the model |
| Online Prices | Component | `Shasroi_Bazar/online_manager.py` (`OnlinePrices`) | `load()` reads the clean, price-check and staples files and records problems (missing files) instead of crashing. `search()`, `summary()`, `train_model()` and `check_price()`. Computes the robust spread and the alert level. Has a `market_file` attribute that is stored but never read |
| Online Data Module | Component | `Shasroi_Bazar/online_data.py` | `load_raw`, `clean` (drops and flags rows, returns a log), `load_clean`, `tidy_text`, `parse_size`, `pack_size`, `find_category` (15 keyword rules plus "Other"), `find_staple` (the 10 app products), `product_key`, `robust_outliers`, `unlikely_unit_price` |
| Online Analysis Module | Component | `Shasroi_Bazar/online_analysis.py` | Tables (`dataset_overview`, `store_summary`, `staple_comparison`, `pack_size_savings`); models (`PriceModel` = Ridge + k-NN average, `make_forest_model`, `make_trap_models`, `cluster_names`); `evaluate_models`, `cross_validate` (`GroupKFold`), `evaluate_trap_models` (`StratifiedGroupKFold`); `price_check`, `price_level`; the ten `plot_*` functions; `run_all()` |
| Validators | Component | `Shasroi_Bazar/validators.py` | `validate_price` (used by `check_price`) and `BazarError`, which the tab shows as a message |
| Config | Component | `Shasroi_Bazar/config.py` | `ONLINE_*` folders and limits (`ONLINE_OUTLIER_Z`, `ONLINE_WATCH_Z`, `ONLINE_SPIKE_Z`, `ONLINE_UNIT_RATIO`, `ONLINE_MAX_KG`, `ONLINE_MAX_LITRES`), `RANDOM_SEED = 42` |
| Online Data Files | Container (data store) | `Shasroi_Bazar/data/online/` | `raw/` (four files, never changed), `products_clean.csv`, `price_check.csv`, `staples_online_vs_market.csv` |
| Figures Folder | Container (data store) | `Shasroi_Bazar/figures/` | Ten PNG charts, `fig01` to `fig10` |
| Analysis Notebook | Container | `Shasroi_Bazar/final_term_analysis.ipynb` | The 8-step workflow, §1 to §8, with the analytical questions Q1 to Q7 |

### Relationships

| From | To | Description | Protocol / technology |
|------|----|-------------|-----------------------|
| Shopper | Online Shops Tab | Types a search, picks a store or category, enters a price to check | Tkinter events |
| Main Window | Online Shops Tab | Places the tab in the notebook and passes it the `OnlinePrices` object | Python call |
| Online Shops Tab | Online Prices | `search`, `summary`, `staples`, `stores()`, `categories()`, `check_price` | Python call |
| Online Shops Tab | Validators | Shows the message of a `BazarError` raised by `check_price` | `try` / `except` |
| Online Prices | Validators | `validate_price` on the typed price; raises `BazarError` for a name shorter than 3 letters or an unknown store | Python call |
| Online Prices | Online Data Module | `load_clean`, `tidy_text`, `parse_size`, `find_category`, `BASE_UNIT`, `TO_BASE`, `PROMO_PATTERN` | Python call |
| Online Prices | Online Analysis Module | `PriceModel`, `model_table`, `price_level`, and a fresh `PriceModel` fit on the non-outlier rows (`train_model`) | Python call, imported on first use |
| Online Prices | Online Data Files | Reads `products_clean.csv`, `price_check.csv`, `staples_online_vs_market.csv` | `pandas.read_csv` |
| Online Data Module | Online Data Files | `main()` reads the four raw files and writes `products_clean.csv` | `pandas` |
| Online Analysis Module | Online Data Files | `run_all()` writes `price_check.csv` and the staples file | `pandas.to_csv` |
| Online Analysis Module | Figures Folder | `save()` writes each chart | Matplotlib `savefig` (Agg backend) |
| Analysis Notebook | Online Data Module, Online Analysis Module | Imports them and runs the steps | Python import |
| Online Prices, Online Analysis Module, Online Data Module, Validators | Config | Read constants (not drawn) | `import config` |

**Evidence:** `Shasroi_Bazar/main.py`, `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/theme.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/validators.py`, `Shasroi_Bazar/analytics.py`, `Shasroi_Bazar/models.py`, `Shasroi_Bazar/file_handler.py`, `Shasroi_Bazar/config.py`, `Shasroi_Bazar/online_manager.py`, `Shasroi_Bazar/online_data.py`, `Shasroi_Bazar/online_analysis.py`, `Shasroi_Bazar/final_term_analysis.ipynb`
