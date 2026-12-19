# C4 Level 2: Container, Shasroi Bazar

The parts of Shasroi Bazar that run or store data on their own. There is no server and no
database: one Python desktop program, folders of data files, a folder of charts, and separate
scripts and a notebook that prepare and analyse the data. Updated on 2026-12-19 for the
final-term extension (the online shop data pipeline, the analysis and the notebook).

```mermaid
flowchart TB
    shopper(["<b>Shopper</b><br/>[Person]"])
    maintainer(["<b>Maintainer</b><br/>[Person]"])
    subgraph boundary ["Shasroi Bazar [Software System]"]
        app["<b>Desktop App</b><br/>[Container: Python 3.10+, Tkinter, NumPy, pandas]<br/>Shows five tabs, checks input, computes alerts,<br/>statistics, the basket plan and online price checks"]
        data[("<b>Data Files</b><br/>[Container: JSON and CSV in data/]<br/>Products, WFP prices, own prices,<br/>basket and budget")]
        reports[("<b>Reports Folder</b><br/>[Container: TXT files in reports/]<br/>Saved price reports")]
        prep["<b>Dataset Prep Script</b><br/>[Container: Python script]<br/>Filters the raw WFP file<br/>into dataset_prices.csv"]
        onlineData["<b>Online Data Script</b><br/>[Container: online_data.py, pandas]<br/>Cleans the four raw shop files<br/>into one table"]
        analysis["<b>Online Analysis Script</b><br/>[Container: online_analysis.py, scikit-learn]<br/>Makes tables, 10 charts, the models<br/>and the price check file"]
        notebook["<b>Analysis Notebook</b><br/>[Container: final_term_analysis.ipynb, Jupyter]<br/>The 8-step Data Science workflow<br/>that calls the two scripts"]
        online[("<b>Online Data Files</b><br/>[Container: CSV in data/online/]<br/>Raw shop files, clean table,<br/>price check and staple comparison")]
        figures[("<b>Figures Folder</b><br/>[Container: PNG in figures/]<br/>Ten charts, fig01 to fig10")]
    end
    wfp["<b>WFP Food Prices Dataset</b><br/>[External System: CSV on HDX]"]
    onlineSource["<b>Online Shop Product Data</b><br/>[External System: BD_Products_CSV]"]
    tcb["<b>TCB Price List</b><br/>[External System]"]
    windows["<b>Windows OS</b><br/>[External System]"]

    shopper -->|"Uses<br/>[Tkinter window]"| app
    shopper -->|"Reads official prices from<br/>[by hand, inferred]"| tcb
    app -->|"Loads at start, saves<br/>after every change<br/>[json and csv modules]"| data
    app -->|"Writes report_YYYY-MM-DD.txt<br/>[text file]"| reports
    app -->|"Reads the clean table and price check at start,<br/>trains the model on the first check<br/>[pandas, CSV]"| online
    app -->|"Sets DPI awareness<br/>[ctypes, Windows only]"| windows
    maintainer -->|"Runs<br/>[python prepare_dataset.py]"| prep
    maintainer -->|"Runs<br/>[python online_data.py]"| onlineData
    maintainer -->|"Runs<br/>[python online_analysis.py]"| analysis
    maintainer -->|"Opens and runs<br/>[Jupyter]"| notebook
    prep -->|"Reads raw rows from<br/>[CSV in data/raw/]"| wfp
    prep -->|"Writes dataset_prices.csv<br/>[csv module]"| data
    onlineData -->|"Reads the four raw files<br/>[pandas read_csv]"| online
    onlineData -->|"Writes products_clean.csv<br/>[pandas to_csv]"| online
    analysis -->|"Reads the clean table and WFP prices<br/>[pandas read_csv]"| online
    analysis -->|"Writes price_check.csv and staples CSV<br/>[pandas to_csv]"| online
    analysis -->|"Saves fig01 to fig10<br/>[Matplotlib savefig]"| figures
    analysis -->|"Reads the WFP prices<br/>[pandas read_csv]"| data
    notebook -->|"Imports and calls<br/>[Python import]"| analysis
    notebook -->|"Imports and calls<br/>[Python import]"| onlineData
    onlineSource -.->|"Raw CSV files, copied by hand<br/>(inferred)"| online

    classDef c4person fill:#08427b,stroke:#052e56,color:#ffffff
    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4external fill:#999999,stroke:#6b6b6b,color:#ffffff
    class shopper,maintainer c4person
    class app,data,reports,prep,onlineData,analysis,notebook,online,figures c4container
    class wfp,onlineSource,tcb,windows c4external
    style boundary fill:none,stroke:#444444,stroke-dasharray:5 5
```

## Elements

| Element | Type | Technology | Responsibility |
|---------|------|------------|----------------|
| Desktop App | Container | Python 3.10+, Tkinter (`ttk`), NumPy ≥ 1.24, pandas ≥ 2.1 | The program started by `python main.py`. Holds the mid-term data in memory and shows five tabs: Add Price, Records, Statistics, My Basket and Online Shops. Shows four summary cards |
| Data Files | Container (data store) | `products.json`, `dataset_prices.csv`, `my_prices.csv`, `basket.json` | 10 products with reference price and perishable flag; 759 read-only WFP prices (`D0001`…); the Shopper's prices (`M0001`…); basket items and weekly budget |
| Reports Folder | Container (data store) | Plain text, one file per day | `report_YYYY-MM-DD.txt` with the product summary, Spike and Watch prices and the basket. Gitignored; created on the first save |
| Dataset Prep Script | Container | Python standard library (`csv`, `sys`) | Keeps retail BDT prices for 4 markets, 10 commodities and dates from 2024-01-01, drops duplicates, numbers rows `D0001`… |
| Online Data Script | Container | `online_data.py`, pandas, NumPy, `re`, `unicodedata` | Runs as `python online_data.py`. Reads the four raw files, tidies text, drops missing, non-numeric and typing-error rows, makes units the same, adds unit price, category, staple and outlier flags, and writes `products_clean.csv`. Prints the log of every step |
| Online Analysis Script | Container | `online_analysis.py`, pandas, NumPy, scikit-learn, Matplotlib, Seaborn | Runs as `python online_analysis.py`. Writes the staple table and `price_check.csv`, the ten charts, and the model results. Holds the eight model types |
| Analysis Notebook | Container | `final_term_analysis.ipynb`, Jupyter | Runs the 8-step Data Science workflow (problem, collection, understanding, EDA, cleaning, visualisation, modelling, interpretation) on the same two scripts. Also shows the reasoning in words |
| Online Data Files | Container (data store) | CSV, UTF-8, in `data/online/` | `raw/` (four shop files, not changed), `products_clean.csv` (40,848 rows), `price_check.csv` (fair price and level for each product), `staples_online_vs_market.csv` (the ten staples) |
| Figures Folder | Container (data store) | PNG, in `figures/` | `fig01_…` to `fig10_…`: product counts, price spread, prices by category, staples vs WFP, WFP trends, store comparison, pack sizes, correlations, the price model, the trap classifier |

## Relationships

| From | To | Description | Protocol / technology |
|------|----|-------------|-----------------------|
| Shopper | Desktop App | Fills forms, clicks buttons, reads tables and message boxes | Tkinter window |
| Shopper | TCB Price List | Looks up official prices to type in (inferred) | By hand |
| Desktop App | Data Files | Reads all four mid-term files when it starts; rewrites `my_prices.csv`, `products.json` or `basket.json` after each change; creates `my_prices.csv` if it is missing | `json`, `csv`, `open(..., encoding="utf-8")` |
| Desktop App | Reports Folder | Writes the report text when the Shopper clicks "Save report (.txt)" | Text file |
| Desktop App | Online Data Files | Reads `products_clean.csv`, `price_check.csv` and `staples_online_vs_market.csv` when it starts (`OnlinePrices.load`); imports the model code the first time a price is checked | `pandas.read_csv` |
| Desktop App | Windows OS | Asks Windows not to stretch the window on scaled screens | `ctypes.windll.shcore.SetProcessDpiAwareness(1)` |
| Maintainer | Dataset Prep Script | Runs it once after downloading a new raw file | `python prepare_dataset.py [raw-file]` |
| Dataset Prep Script | WFP Food Prices Dataset | Reads `data/raw/wfp_food_prices_bgd.csv` (or a path given as the first argument) | `csv.DictReader` |
| Dataset Prep Script | Data Files | Overwrites `data/dataset_prices.csv` | `csv.writer` |
| Maintainer | Online Data Script | Runs it after the raw files change | `python online_data.py` |
| Online Data Script | Online Data Files | Reads the four raw files; writes `products_clean.csv` | `pandas` (`read_csv`, `to_csv`) |
| Maintainer | Online Analysis Script | Runs it after the clean file is made; makes every table, chart and model | `python online_analysis.py` |
| Online Analysis Script | Online Data Files | Reads `products_clean.csv`; writes `price_check.csv` and the staples file | `pandas` |
| Online Analysis Script | Figures Folder | Saves ten charts, with the Agg backend (no window) | Matplotlib `savefig` |
| Online Analysis Script | Data Files | Reads `dataset_prices.csv` (the WFP prices) for the staple comparison | `pandas.read_csv` |
| Maintainer | Analysis Notebook | Opens and runs the cells in order | Jupyter |
| Analysis Notebook | Online Analysis Script | Imports the functions and calls them for each step | Python import (`import online_analysis as oa`) |
| Analysis Notebook | Online Data Script | Imports the cleaning functions (`import online_data as od`) | Python import |
| Online Shop Product Data | Online Data Files | Source of the four raw CSV files, copied into `data/online/raw/` by hand (inferred) | Files |
| Dataset Prep Script | WFP Food Prices Dataset | Reads the raw WFP file | `csv.DictReader` |

**Evidence:** `Shasroi_Bazar/main.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/file_handler.py`, `Shasroi_Bazar/config.py`, `Shasroi_Bazar/prepare_dataset.py`, `Shasroi_Bazar/online_data.py`, `Shasroi_Bazar/online_analysis.py`, `Shasroi_Bazar/online_manager.py`, `Shasroi_Bazar/final_term_analysis.ipynb`, `Shasroi_Bazar/.gitignore`, `Shasroi_Bazar/data/`, `Shasroi_Bazar/data/online/`, `Shasroi_Bazar/figures/`
