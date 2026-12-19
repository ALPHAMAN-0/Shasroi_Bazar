# 3. Context and Scope

Who and what Shasroi Bazar exchanges information with, and where its boundary lies. Updated on
2026-12-19 for the final-term extension (online shop data, the analysis scripts and the notebook).

Diagram: [C4 Level 1: System Context](../03-c4-model/01-system-context.md)

## Business context

| Actor / partner | What it sends to the system | What it gets back |
|-----------------|-----------------------------|-------------------|
| Shopper | Prices paid (product, market, date, price); edits and deletions of own prices; search text and product filter; reference prices; basket items with quantities; a weekly budget; "Save report" clicks; (final term) online search text, a store or category choice, and an online price to check | Alert level with the z-score and percent over reference; tables of prices; statistics per product; cheapest market; Spike and Watch list; basket cost per market, split plan and saving; budget status; a saved report file; clear error messages; (final term) matching online products, the ten staples next to the WFP market price, the fair price and the Normal / Watch / Spike level of a checked online price |
| Maintainer | A raw WFP CSV file; the four raw online shop CSV files; test runs; notebook runs | A new `data/dataset_prices.csv`; a new `data/online/products_clean.csv` with a log of every cleaning step; the price check and staple files; ten charts in `figures/`; test results |
| WFP Food Prices Dataset | Retail prices with date, market, commodity, price type, currency and price | Nothing |
| Online Shop Product Data (BD_Products_CSV) | Product names, prices and picture file names from Chaldal, Shwapno, Prince Bazar and Arogga, copied by the Maintainer. The app never connects to it | Nothing |
| TCB Price List | Nothing directly. The Shopper reads it and types the price in (inferred) | Nothing |
| Windows OS | Sharp rendering on scaled screens | A DPI-awareness request at start-up |

## Technical context

| Interface | Protocol / format | Channel |
|-----------|-------------------|---------|
| Window | Tkinter widgets: keyboard and mouse in, tables, labels and message boxes out | Local display |
| Data files | JSON (`products.json`, `basket.json`) and CSV (`dataset_prices.csv`, `my_prices.csv`), UTF-8 | Local file system, `Shasroi_Bazar/data/` |
| Reports | Plain text, UTF-8, `report_YYYY-MM-DD.txt` | Local file system, `reports/` next to the code |
| Raw WFP file | CSV with the columns `date`, `market`, `commodity`, `pricetype`, `currency`, `price` (others ignored) | Local file `data/raw/wfp_food_prices_bgd.csv` or a path given on the command line |
| Raw online shop files | CSV, UTF-8 with a byte-order mark, with the columns `name`, `price`, `image_path` (one file per shop) | Local folder `data/online/raw/` (read only) |
| Clean online table | CSV, UTF-8, one row per product, with the columns listed in `online_data.CLEAN_COLUMNS` | `data/online/products_clean.csv` (written by `online_data.py`, read by the app and the analysis) |
| Online price check and staples | CSV, UTF-8: `price_check.csv` (fair price and level per product) and `staples_online_vs_market.csv` (the ten staples) | `data/online/`, written by `online_analysis.py` |
| Charts | PNG, 150 dpi, `fig01_…` to `fig10_…` | `Shasroi_Bazar/figures/`, written by Matplotlib (no window) |
| Notebook | Jupyter notebook, `final_term_analysis.ipynb` | Opened by the Maintainer in Jupyter |
| DPI awareness | `SetProcessDpiAwareness(1)` in `shcore.dll` | `ctypes`, Windows only |
| Command line | `python main.py`, `python prepare_dataset.py [raw-file]`, `python online_data.py`, `python online_analysis.py`, `python -m unittest -v` | Terminal in the `Shasroi_Bazar` folder |

## Scope

Inside the system:

* Recording, editing and deleting the Shopper's prices; keeping WFP prices read-only.
* Alert levels, statistics, cheapest market, basket plan and budget status.
* Saving and loading all data; saving reports.
* Turning the raw WFP file into the small dataset (`prepare_dataset.py`).
* (Final term) Cleaning the four raw online shop files into one table (`online_data.py`).
* (Final term) The online search, the staples comparison and the online price check in the Online Shops tab (`online_manager.py`, `gui.py`).
* (Final term) Tables, ten charts and eight models, and their results (`online_analysis.py`, `final_term_analysis.ipynb`).

Outside the system:

* Downloading WFP data and the online shop files: the Maintainer does it by hand.
* Live online prices: the app works on one snapshot from November 2026. It does not scrape or call the shops, and it does not update the online data by itself.
* Official TCB prices: the Shopper types them in; there is no feed.
* Sharing data between people or computers; user accounts; buying from any shop.
* Installers or packaging: the app runs from source.
* Charts inside the app window: the charts are made by the analysis script and saved as PNG files. Future work: `Shasroi_Bazar/docs/REPORT.md` §10.

**Evidence:** `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/file_handler.py`, `Shasroi_Bazar/prepare_dataset.py`, `Shasroi_Bazar/main.py`, `Shasroi_Bazar/online_data.py`, `Shasroi_Bazar/online_analysis.py`, `Shasroi_Bazar/online_manager.py`, `Shasroi_Bazar/docs/REPORT.md`, `Shasroi_Bazar/README.md`
