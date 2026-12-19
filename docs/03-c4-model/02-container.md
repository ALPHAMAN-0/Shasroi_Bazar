# C4 Level 2: Container, Shasroi Bazar

The parts of Shasroi Bazar that run or store data on their own. There is no server and no
database: one Python program, a folder of data files, a folder of reports and a separate
script that prepares the dataset.

```mermaid
flowchart TB
    shopper(["<b>Shopper</b><br/>[Person]"])
    maintainer(["<b>Maintainer</b><br/>[Person]"])
    subgraph boundary ["Shasroi Bazar [Software System]"]
        app["<b>Desktop App</b><br/>[Container: Python 3.10+, Tkinter, NumPy]<br/>Shows four tabs, checks input,<br/>computes alerts, statistics and the basket plan"]
        data[("<b>Data Files</b><br/>[Container: JSON and CSV in data/]<br/>Products, WFP prices, own prices,<br/>basket and budget")]
        reports[("<b>Reports Folder</b><br/>[Container: TXT files in reports/]<br/>Saved price reports")]
        prep["<b>Dataset Prep Script</b><br/>[Container: Python script]<br/>Filters the raw WFP file<br/>into dataset_prices.csv"]
    end
    wfp["<b>WFP Food Prices Dataset</b><br/>[External System: CSV on HDX]"]
    tcb["<b>TCB Price List</b><br/>[External System]"]
    windows["<b>Windows OS</b><br/>[External System]"]

    shopper -->|"Uses<br/>[Tkinter window]"| app
    shopper -->|"Reads official prices from<br/>[by hand, inferred]"| tcb
    app -->|"Loads at start, saves<br/>after every change<br/>[json and csv modules]"| data
    app -->|"Writes report_YYYY-MM-DD.txt<br/>[text file]"| reports
    app -->|"Sets DPI awareness<br/>[ctypes, Windows only]"| windows
    maintainer -->|"Runs<br/>[python prepare_dataset.py]"| prep
    prep -->|"Reads raw rows from<br/>[CSV in data/raw/]"| wfp
    prep -->|"Writes dataset_prices.csv<br/>[csv module]"| data

    classDef c4person fill:#08427b,stroke:#052e56,color:#ffffff
    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4external fill:#999999,stroke:#6b6b6b,color:#ffffff
    class shopper,maintainer c4person
    class app,data,reports,prep c4container
    class wfp,tcb,windows c4external
    style boundary fill:none,stroke:#444444,stroke-dasharray:5 5
```

## Elements

| Element | Type | Technology | Responsibility |
|---------|------|------------|----------------|
| Desktop App | Container | Python 3.10+, Tkinter (`ttk`), NumPy ≥ 1.24 | The program started by `python main.py`. Holds all data in memory, shows the Add Price, Records, Statistics and My Basket tabs and four summary cards |
| Data Files | Container (data store) | `products.json`, `dataset_prices.csv`, `my_prices.csv`, `basket.json` | 10 products with reference price and perishable flag; 759 read-only WFP prices (`D0001`…); the Shopper's prices (`M0001`…); basket items and weekly budget |
| Reports Folder | Container (data store) | Plain text, one file per day | `report_YYYY-MM-DD.txt` with the product summary, Spike and Watch prices and the basket. Gitignored; created on the first save |
| Dataset Prep Script | Container | Python standard library (`csv`, `sys`) | Keeps retail BDT prices for 4 markets, 10 commodities and dates from 2024-01-01, drops duplicates, numbers rows `D0001`… |

## Relationships

| From | To | Description | Protocol / technology |
|------|----|-------------|-----------------------|
| Shopper | Desktop App | Fills forms, clicks buttons, reads tables and message boxes | Tkinter window |
| Shopper | TCB Price List | Looks up official prices to type in (inferred) | By hand |
| Desktop App | Data Files | Reads all four files when it starts; rewrites `my_prices.csv`, `products.json` or `basket.json` after each change; creates `my_prices.csv` if it is missing | `json`, `csv`, `open(..., encoding="utf-8")` |
| Desktop App | Reports Folder | Writes the report text when the Shopper clicks "Save report (.txt)" | Text file |
| Desktop App | Windows OS | Asks Windows not to stretch the window on scaled screens | `ctypes.windll.shcore.SetProcessDpiAwareness(1)` |
| Maintainer | Dataset Prep Script | Runs it once after downloading a new raw file | `python prepare_dataset.py [raw-file]` |
| Dataset Prep Script | WFP Food Prices Dataset | Reads `data/raw/wfp_food_prices_bgd.csv` (or a path given as the first argument) | `csv.DictReader` |
| Dataset Prep Script | Data Files | Overwrites `data/dataset_prices.csv` | `csv.writer` |

**Evidence:** `Shasroi_Bazar/main.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/file_handler.py`, `Shasroi_Bazar/config.py`, `Shasroi_Bazar/prepare_dataset.py`, `Shasroi_Bazar/.gitignore`, `Shasroi_Bazar/data/`
