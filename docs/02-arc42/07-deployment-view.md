# 7. Deployment View

Where Shasroi Bazar runs and how it gets there. Diagram:
[C4 deployment diagram](../03-c4-model/05-deployment.md).

## Infrastructure

There is no server, container image, installer or CI pipeline in the repository. The app runs
from source on the Shopper's own computer (Windows, macOS or Linux) with Python 3.10 or newer
and Tkinter. The GitHub repository is the only distribution channel; the ready-made
`data/dataset_prices.csv` comes with it, so no download is needed to start.

`config.BASE_FOLDER` is the folder that holds `config.py`, so `data/` and `reports/` are always
next to the code, whatever folder the app is started from.

## Environments

| Environment | How it is reached |
|-------------|-------------------|
| Local (the only one) | A clone of the repository on one computer |

Not applicable: no test, staging or production environment exists.

## Build and run

Taken from `README.md`; nothing is compiled.

| Task | Command (from the `Shasroi_Bazar` folder) |
|------|-------------------------------------------|
| Install the dependency | `pip install -r requirements.txt` |
| Start the app | `python main.py` |
| Run the unit tests | `python -m unittest -v` |
| Rebuild the dataset | Download `wfp_food_prices_bgd.csv` from HDX into `data/raw/`, then `python prepare_dataset.py` (or pass the file path as the first argument) |

## Configuration

Not applicable for environment variables: the code reads none. All settings are constants in
`Shasroi_Bazar/config.py`:

| Constant | Value | Purpose |
|----------|-------|---------|
| `DATA_FOLDER`, `REPORTS_FOLDER` | `data/`, `reports/` next to `config.py` | Where files are read and written |
| `PRODUCTS_FILE`, `DATASET_FILE`, `MY_PRICES_FILE`, `BASKET_FILE` | `products.json`, `dataset_prices.csv`, `my_prices.csv`, `basket.json` | Data file names |
| `CSV_HEADER` | `record_id, product_id, market, date, price` | Header of both price files |
| `MARKETS` | Dhaka Sadar, Gazipur Sadar, Narsingdi Sadar, Manikganj Sadar | Allowed markets |
| `UNITS`, `CATEGORIES`, `ALERT_LEVELS` | kg / litre / piece; 7 categories; Normal / Watch / Spike | Fixed lists (`UNITS` and `CATEGORIES` are defined but not used by the code) |
| `Z_LIMIT`, `PCT_LIMIT` | 2.0, 15.0 | Alert limits for normal products |
| `PERISHABLE_Z_LIMIT`, `PERISHABLE_PCT_LIMIT` | 2.5, 25.0 | Alert limits for perishable products |
| `MIN_HISTORY` | 5 | Older prices needed before a z-score is used |
| `RECENT_DAYS` | 365 | Length of the recent window |
| `MAX_PRICE`, `MAX_QUANTITY`, `MAX_BUDGET` | 100000, 1000, 1000000 | Upper input limits |
| `BUDGET_CLOSE_PERCENT`, `BUDGET_FULL_PERCENT` | 90, 100 | Budget status thresholds |

**Evidence:** `README.md`, `Shasroi_Bazar/README.md`, `Shasroi_Bazar/config.py`, `Shasroi_Bazar/requirements.txt`, `Shasroi_Bazar/.gitignore`
