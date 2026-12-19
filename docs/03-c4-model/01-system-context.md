# C4 Level 1: System Context, Shasroi Bazar

Shasroi Bazar as one box: who uses it and which outside systems it depends on. For everyone,
including readers who will never open the code. Updated on 2026-12-19 for the final-term
extension: the online shop product data is a new external system.

```mermaid
flowchart TB
    shopper(["<b>Shopper</b><br/>[Person]<br/>Records bazar prices, checks alerts,<br/>plans a weekly basket and checks online prices"])
    maintainer(["<b>Maintainer</b><br/>[Person]<br/>Rebuilds the price datasets, runs the analysis<br/>and the notebook, and runs the tests"])
    system["<b>Shasroi Bazar</b><br/>[Software System]<br/>Desktop app that tracks food prices around Dhaka,<br/>flags price spikes, plans a basket and checks<br/>fair prices for 40,000+ online products"]
    wfp["<b>WFP Food Prices Dataset</b><br/>[External System: CSV on HDX]<br/>Monthly retail food prices for Bangladesh"]
    online["<b>Online Shop Product Data</b><br/>[External System: BD_Products_CSV repository]<br/>Product names, sizes and prices from four online shops,<br/>collected 10-12 Nov 2026"]
    tcb["<b>TCB Price List</b><br/>[External System]<br/>Official reference prices"]
    windows["<b>Windows OS</b><br/>[External System]<br/>Display scaling for sharp text"]

    shopper -->|"Adds prices, reviews alerts,<br/>plans a basket, checks online prices using<br/>[Tkinter window]"| system
    shopper -->|"Reads official prices from<br/>[by hand, inferred]"| tcb
    maintainer -->|"Rebuilds the datasets, runs the analysis<br/>and the tests using<br/>[python command line, Jupyter]"| system
    maintainer -->|"Downloads the raw CSV from<br/>[HTTPS, by hand]"| wfp
    maintainer -->|"Downloads the four raw shop CSV files from<br/>[HTTPS, by hand]"| online
    system -->|"Imports retail prices from<br/>[CSV file in data/raw/]"| wfp
    system -->|"Cleans and analyses the raw shop files from<br/>[CSV files in data/online/raw/]"| online
    system -->|"Asks for sharp text using<br/>[ctypes, Windows only]"| windows

    classDef c4person fill:#08427b,stroke:#052e56,color:#ffffff
    classDef c4system fill:#1168bd,stroke:#0b4884,color:#ffffff
    classDef c4external fill:#999999,stroke:#6b6b6b,color:#ffffff
    class shopper,maintainer c4person
    class system c4system
    class wfp,online,tcb,windows c4external
```

## Elements

| Element | Type | Technology | Responsibility |
|---------|------|------------|----------------|
| Shopper | Person | | A family member or student who shops in Dhaka, Gazipur, Narsingdi or Manikganj. Records prices paid, sets reference prices, plans a basket, and checks an online price against a fair price |
| Maintainer | Person | | Downloads the raw WFP and online shop files, runs `prepare_dataset.py`, `online_data.py` and `online_analysis.py`, opens the notebook, runs the unit tests |
| Shasroi Bazar | Software System | Python 3.10+, Tkinter, NumPy, pandas; scikit-learn, Matplotlib and Seaborn for the analysis | Stores prices, flags Normal / Watch / Spike, shows statistics, finds the cheapest market, plans a basket against a budget, saves reports, searches online products, compares online staples with WFP markets, and checks online prices |
| WFP Food Prices Dataset | External System | CSV (`wfp_food_prices_bgd.csv`) on the Humanitarian Data Exchange, licence CC BY-IGO | Source of the 759 real prices shipped in `data/dataset_prices.csv` |
| Online Shop Product Data | External System | CSV files from the BD_Products_CSV repository (one per shop) | Source of the 42,191 raw online rows from Chaldal, Shwapno, Prince Bazar and Arogga, collected 10-12 Nov 2026. The app does not call the shops; it reads copies of the files |
| TCB Price List | External System | None in code | Official prices from the Trading Corporation of Bangladesh. The app only names it in the reference-price dialog; there is no integration |
| Windows OS | External System | `ctypes.windll.shcore` | Makes the window DPI-aware so text is sharp at 125 % or 150 % scaling. Skipped on other systems |

## Relationships

| From | To | Description | Protocol / technology |
|------|----|-------------|-----------------------|
| Shopper | Shasroi Bazar | Adds, edits and deletes own prices, reviews alerts and statistics, edits the basket and budget, searches online products, checks an online price, saves a report | Tkinter window |
| Shopper | TCB Price List | Looks up an official price to type in as a reference price (inferred) | By hand |
| Maintainer | Shasroi Bazar | Runs `python prepare_dataset.py`, `python online_data.py`, `python online_analysis.py`, the notebook and `python -m unittest -v` | Command line, Jupyter |
| Maintainer | WFP Food Prices Dataset | Downloads the raw CSV into `data/raw/` | HTTPS, by hand |
| Maintainer | Online Shop Product Data | Downloads the four raw shop CSV files into `data/online/raw/` (inferred from the README source note) | HTTPS, by hand |
| Shasroi Bazar | WFP Food Prices Dataset | Reads the downloaded raw file and keeps the rows it needs | Local CSV file |
| Shasroi Bazar | Online Shop Product Data | Reads the four raw files, cleans them, and writes one clean table. The raw files are never changed | Local CSV files |
| Shasroi Bazar | Windows OS | Calls `SetProcessDpiAwareness(1)` | `ctypes`, Windows only |

**Evidence:** `Shasroi_Bazar/main.py`, `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/prepare_dataset.py`, `Shasroi_Bazar/online_data.py`, `Shasroi_Bazar/online_analysis.py`, `Shasroi_Bazar/online_manager.py`, `Shasroi_Bazar/final_term_analysis.ipynb`, `Shasroi_Bazar/README.md` (source note for BD_Products_CSV), `Shasroi_Bazar/data/online/raw/`
