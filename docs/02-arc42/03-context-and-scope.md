# 3. Context and Scope

Who and what Shasroi Bazar exchanges information with, and where its boundary lies.

Diagram: [C4 Level 1: System Context](../03-c4-model/01-system-context.md)

## Business context

| Actor / partner | What it sends to the system | What it gets back |
|-----------------|-----------------------------|-------------------|
| Shopper | Prices paid (product, market, date, price); edits and deletions of own prices; search text and product filter; reference prices; basket items with quantities; a weekly budget; "Save report" clicks | Alert level with the z-score and percent over reference; tables of prices; statistics per product; cheapest market; Spike and Watch list; basket cost per market, split plan and saving; budget status; a saved report file; clear error messages |
| Maintainer | A raw WFP CSV file; test runs | A new `data/dataset_prices.csv` and a count of rows read, kept and skipped; test results |
| WFP Food Prices Dataset | Retail prices with date, market, commodity, price type, currency and price | Nothing |
| TCB Price List | Nothing directly. The Shopper reads it and types the price in (inferred) | Nothing |
| Windows OS | Sharp rendering on scaled screens | A DPI-awareness request at start-up |

## Technical context

| Interface | Protocol / format | Channel |
|-----------|-------------------|---------|
| Window | Tkinter widgets: keyboard and mouse in, tables, labels and message boxes out | Local display |
| Data files | JSON (`products.json`, `basket.json`) and CSV (`dataset_prices.csv`, `my_prices.csv`), UTF-8 | Local file system, `Shasroi_Bazar/data/` |
| Reports | Plain text, UTF-8, `report_YYYY-MM-DD.txt` | Local file system, `reports/` next to the code |
| Raw WFP file | CSV with the columns `date`, `market`, `commodity`, `pricetype`, `currency`, `price` (others ignored) | Local file `data/raw/wfp_food_prices_bgd.csv` or a path given on the command line |
| DPI awareness | `SetProcessDpiAwareness(1)` in `shcore.dll` | `ctypes`, Windows only |
| Command line | `python main.py`, `python prepare_dataset.py [raw-file]`, `python -m unittest -v` | Terminal in the `Shasroi_Bazar` folder |

## Scope

Inside the system:

* Recording, editing and deleting the Shopper's prices; keeping WFP prices read-only.
* Alert levels, statistics, cheapest market, basket plan and budget status.
* Saving and loading all data; saving reports.
* Turning the raw WFP file into the small dataset (`prepare_dataset.py`).

Outside the system:

* Downloading WFP data: the Maintainer does it by hand from HDX.
* Official TCB prices: the Shopper types them in; there is no feed.
* Sharing data between people or computers; user accounts.
* Charts, a Bangla interface and automatic WFP updates: listed as future work in
  `Shasroi_Bazar/docs/REPORT.md` §10.
* Installers or packaging: the app runs from source.

**Evidence:** `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/file_handler.py`, `Shasroi_Bazar/prepare_dataset.py`, `Shasroi_Bazar/main.py`, `Shasroi_Bazar/docs/REPORT.md`
