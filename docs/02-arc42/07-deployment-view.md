# 7. Deployment View

Where Shasroi Bazar runs and how it gets there. Diagram:
[C4 deployment diagram](../03-c4-model/05-deployment.md). Updated on 2026-12-19 for the final-term
extension.

## Infrastructure

There is no server, container image, installer or CI pipeline in the repository. The app runs
from source on the Shopper's own computer (Windows, macOS or Linux) with Python 3.10 or newer,
Tkinter and the packages in `requirements.txt`. The GitHub repository is the only distribution
channel. The ready-made `data/dataset_prices.csv` comes with it, and so do the final-term files
`data/online/` (the four raw shop files and the clean table) and `figures/`, so no download is
needed to start the app or to open the notebook.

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
| Install the dependencies | `pip install -r requirements.txt` (numpy, pandas, matplotlib, seaborn, scikit-learn and jupyter) |
| Start the app | `python main.py` (five tabs, including Online Shops) |
| Rebuild the dataset | Download `wfp_food_prices_bgd.csv` from HDX into `data/raw/`, then `python prepare_dataset.py` (or pass the file path as the first argument) |
| Clean the online data (final term) | `python online_data.py`: reads the four files in `data/online/raw/` and writes `data/online/products_clean.csv` (a few seconds) |
| Analyse the online data (final term) | `python online_analysis.py`: writes the staples file, `price_check.csv` and `figures/fig01` to `fig10` (about one minute) |
| Run the workflow (final term) | Open `final_term_analysis.ipynb` in Jupyter and run all cells (about one minute). It uses the same two modules |
| Run the unit tests | `python -m unittest -v` (84 tests in total). The README lists a smaller set of modules to run on macOS with Python 3.14 and Tk 9, because `tests/test_gui.py` can make Python crash when it exits |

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
| (Final term) `ONLINE_FOLDER`, `ONLINE_RAW_FOLDER`, `ONLINE_CLEAN_FILE`, `ONLINE_STAPLES_FILE`, `ONLINE_PRICE_CHECK_FILE`, `FIGURES_FOLDER` | `data/online/`, `data/online/raw/`, `products_clean.csv`, `staples_online_vs_market.csv`, `price_check.csv`, `figures/` | Online data and chart file locations |
| (Final term) `ONLINE_DATE` | `2026-11-11` | The date of the online prices, drawn as a marker on the WFP trend chart `fig05` (`online_analysis.py`) |
| (Final term) `ONLINE_OUTLIER_Z` | 3.5 | Robust z-score above which a price is flagged as an outlier |
| (Final term) `ONLINE_UNIT_RATIO` | 2.5 | A staple pack whose price per kg is this many times the staple's median is flagged |
| (Final term) `ONLINE_MAX_KG`, `ONLINE_MAX_LITRES` | 100, 50 | A size at or above this is read as grams or millilitres, because shops write `kg` or `L` by mistake |
| (Final term) `ONLINE_WATCH_Z`, `ONLINE_SPIKE_Z` | 1.0, 2.0 | Watch and Spike limits for online prices |
| (Final term) `RANDOM_SEED` | 42 | Seed for every split, model and k-means run ([§8](08-crosscutting-concepts.md#reproducibility-and-leak-free-evaluation-final-term)) |
| (Final term) `MAX_PRICE`, `MIN_HISTORY` | 100000, 5 | Also used by the online cleaning: grocery prices above `MAX_PRICE` are typing errors; a staple needs at least 5 packs for the unit-price check |

**Evidence:** `README.md`, `Shasroi_Bazar/README.md`, `Shasroi_Bazar/config.py`, `Shasroi_Bazar/requirements.txt`, `Shasroi_Bazar/.gitignore`
