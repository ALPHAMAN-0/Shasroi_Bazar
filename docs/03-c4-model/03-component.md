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
        window["<b>Main Window</b><br/>[Component: gui.py, Tkinter]<br/>Header, summary cards, four tabs,<br/>edit dialog, message boxes"]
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
| Main Window | Component | `Shasroi_Bazar/gui.py` | `BazarApp(tk.Tk)` with the header, four `SummaryCard`s and the tabs Add Price, Records, Statistics, My Basket; `EditDialog(tk.Toplevel)` for editing one price. Calls `refresh_all()` after every change. Shows `manager.problems` in a warning at start-up |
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

**Evidence:** `Shasroi_Bazar/main.py`, `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/theme.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/validators.py`, `Shasroi_Bazar/analytics.py`, `Shasroi_Bazar/models.py`, `Shasroi_Bazar/file_handler.py`, `Shasroi_Bazar/config.py`
