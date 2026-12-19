# C4 Level 1: System Context, Shasroi Bazar

Shasroi Bazar as one box: who uses it and which outside systems it depends on. For everyone,
including readers who will never open the code.

```mermaid
flowchart TB
    shopper(["<b>Shopper</b><br/>[Person]<br/>Records bazar prices, checks alerts<br/>and plans a weekly basket"])
    maintainer(["<b>Maintainer</b><br/>[Person]<br/>Rebuilds the price dataset<br/>and runs the tests"])
    system["<b>Shasroi Bazar</b><br/>[Software System]<br/>Desktop app that tracks food prices around Dhaka,<br/>flags price spikes and plans a basket within a budget"]
    wfp["<b>WFP Food Prices Dataset</b><br/>[External System: CSV on HDX]<br/>Monthly retail food prices for Bangladesh"]
    tcb["<b>TCB Price List</b><br/>[External System]<br/>Official reference prices"]
    windows["<b>Windows OS</b><br/>[External System]<br/>Display scaling for sharp text"]

    shopper -->|"Adds prices, reviews alerts,<br/>plans a basket using<br/>[Tkinter window]"| system
    shopper -->|"Reads official prices from<br/>[by hand, inferred]"| tcb
    maintainer -->|"Rebuilds the dataset<br/>and runs tests using<br/>[python command line]"| system
    maintainer -->|"Downloads the raw CSV from<br/>[HTTPS, by hand]"| wfp
    system -->|"Imports retail prices from<br/>[CSV file in data/raw/]"| wfp
    system -->|"Asks for sharp text using<br/>[ctypes, Windows only]"| windows

    classDef c4person fill:#08427b,stroke:#052e56,color:#ffffff
    classDef c4system fill:#1168bd,stroke:#0b4884,color:#ffffff
    classDef c4external fill:#999999,stroke:#6b6b6b,color:#ffffff
    class shopper,maintainer c4person
    class system c4system
    class wfp,tcb,windows c4external
```

## Elements

| Element | Type | Technology | Responsibility |
|---------|------|------------|----------------|
| Shopper | Person | | A family member or student who shops in Dhaka, Gazipur, Narsingdi or Manikganj. Records prices paid, sets reference prices, plans a basket |
| Maintainer | Person | | Downloads the raw WFP file, runs `prepare_dataset.py`, runs the unit tests |
| Shasroi Bazar | Software System | Python 3.10+, Tkinter, NumPy | Stores prices, flags Normal / Watch / Spike, shows statistics, finds the cheapest market, plans a basket against a budget, saves reports |
| WFP Food Prices Dataset | External System | CSV (`wfp_food_prices_bgd.csv`) on the Humanitarian Data Exchange, licence CC BY-IGO | Source of the 759 real prices shipped in `data/dataset_prices.csv` |
| TCB Price List | External System | None in code | Official prices from the Trading Corporation of Bangladesh. The app only names it in the reference-price dialog; there is no integration |
| Windows OS | External System | `ctypes.windll.shcore` | Makes the window DPI-aware so text is sharp at 125 % or 150 % scaling. Skipped on other systems |

## Relationships

| From | To | Description | Protocol / technology |
|------|----|-------------|-----------------------|
| Shopper | Shasroi Bazar | Adds, edits and deletes own prices, reviews alerts and statistics, edits the basket and budget, saves a report | Tkinter window |
| Shopper | TCB Price List | Looks up an official price to type in as a reference price (inferred) | By hand |
| Maintainer | Shasroi Bazar | Runs `python prepare_dataset.py` and `python -m unittest -v` | Command line |
| Maintainer | WFP Food Prices Dataset | Downloads the raw CSV into `data/raw/` | HTTPS, by hand |
| Shasroi Bazar | WFP Food Prices Dataset | Reads the downloaded raw file and keeps the rows it needs | Local CSV file |
| Shasroi Bazar | Windows OS | Calls `SetProcessDpiAwareness(1)` | `ctypes`, Windows only |

**Evidence:** `Shasroi_Bazar/main.py`, `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/prepare_dataset.py`, `Shasroi_Bazar/README.md`, `Shasroi_Bazar/docs/REPORT.md`
