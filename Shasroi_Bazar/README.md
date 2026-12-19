# BazarWatch BD

A small desktop app that helps a family in the Dhaka area keep an eye on
food prices. You write down what you paid at the bazar, and the app tells
you if the price looks normal or too high, which market is cheapest, and
whether your weekly shopping fits your budget.

It mixes two kinds of prices:

- **Real prices** from the World Food Programme (WFP) for 4 markets near Dhaka,
  January 2024 to August 2026 (759 records). These are read only.
- **Your own prices**, which you can add, edit and delete in the app.

Made for the CSC 4162 Programming in Python mid-term project, and extended for the
final term with **42,191 prices from four online shops** (Chaldal, Shwapno, Prince Bazar,
Arogga), a full Data Science workflow and a price model (see
[Final-term extension](#final-term-extension-online-shop-prices)).
The interface uses Tkinter; the maths uses NumPy, pandas and scikit-learn.

![Add price tab](docs/screenshots/1_add_price_spike.png)

## Features

| Tab | What you can do |
|-----|-----------------|
| Add Price | Add a price you paid. The app checks it right away and shows **Normal**, **Watch** or **Spike**. |
| Records | See all prices, search by product, market, date or ID, filter by product, edit or delete your own prices. |
| Statistics | Count, mean, median, min, max and standard deviation per product, the cheapest market, all Watch/Spike prices, set a reference price, save a `.txt` report. |
| My Basket | Make a shopping list, see the cost at each market, the cheapest "split" plan and your budget status. |
| Online Shops | Search 40,848 online products (cheapest per kg / litre / piece first), see the ten staples next to the WFP market prices, check any online price against the model's fair price (**Normal**, **Watch** or **Spike**), and click a product to see its photo. |

Four summary cards at the top always show how many prices you have, how many
are Spike, what your basket costs and how much of your budget it uses.

Everything is saved to files, so nothing is lost when you close the app.

## How to run

You need Python 3.10 or newer. Tkinter comes with Python on Windows and macOS
(on Ubuntu you may need `sudo apt install python3-tk`).

```bash
pip install -r requirements.txt
```

```bash
python main.py
```

## A quick demo (good for the viva)

1. Open the **Statistics** tab, click **Onion (imported)**, then
   **Set reference price** and type `60`.
   *(60 is only an example. Use the real TCB price if you have it.)*
2. Go to **Add Price**, choose Onion, Dhaka Sadar, today's date, price `160`,
   and click **Save price**. The app shows a red **Spike**.
3. Try a wrong price like `abc` or `-5`: you get a clear message and the app keeps running.
4. Close the app and open it again. Your price is still in the **Records** tab
   (it is saved in `data/my_prices.csv`).
5. In **My Basket**, change a quantity or the budget and watch the totals change.
6. Click **Save report (.txt)** in Statistics. The report goes to the `reports/` folder.

## How the price alert works

For every price the app checks two simple rules:

1. **z-score rule** - is the price far above the older prices of the same product?
   `z = (price - mean of older prices) / standard deviation`.
   We only use it when there are at least 5 older prices.
2. **Reference rule** - is the price far above the official (TCB) reference price?
   `percent = (price - reference) / reference * 100`.

| Rules true | Level |
|------------|-------|
| both | Spike |
| one | Watch |
| none | Normal |

Normal products use the limits z >= 2.0 and +15%.
Perishable products (onion, potato, green chilli) change price a lot,
so they get looser limits: z >= 2.5 and +25%.
All limits are in `config.py`.

## Project files

```text
BazarWatch_Easy/
├── main.py              starts the app
├── gui.py               the Tkinter window (header, summary cards, 4 tabs, edit dialog)
├── theme.py             colours, fonts and button styles of the window
├── manager.py           BazarManager - connects the window, the files and the maths
├── models.py            classes: Product, PerishableProduct, PriceRecord
├── analytics.py         calculations with NumPy (alerts, statistics, basket)
├── validators.py        input checks and our own error classes
├── file_handler.py      read and write JSON, CSV and TXT files
├── config.py            fixed values: file names, markets, limits
├── prepare_dataset.py   makes data/dataset_prices.csv from the raw WFP file
├── online_data.py       final term: loads and cleans the four online shop files
├── online_analysis.py   final term: tables, charts, 8 models (price, pack trap, clustering)
├── online_manager.py    final term: the online prices inside the app
├── final_term_analysis.ipynb   the whole Data Science workflow, with outputs
├── figures/             the charts made by online_analysis.py
├── requirements.txt
├── data/
│   ├── products.json        10 products (name, unit, reference price)
│   ├── dataset_prices.csv   759 real prices from WFP (read only)
│   ├── my_prices.csv        prices you add in the app
│   ├── basket.json          your shopping list and weekly budget
│   └── online/
│       ├── raw/                 the four shop files, unchanged (42,191 rows)
│       ├── products_clean.csv   the processed dataset (40,848 rows, 16 columns)
│       ├── price_check.csv      fair price and alert level of every product
│       └── staples_online_vs_market.csv
├── docs/
│   ├── REPORT.md            project report draft
│   └── screenshots/         pictures of the app and a sample report
└── tests/                   unit tests (unittest)
```

The app works like this:

```text
gui.py  ->  manager.py  ->  validators.py   (is the input correct?)
                        ->  analytics.py    (calculations)
                        ->  file_handler.py (save / load)  ->  data/
```

The window never reads files or does maths itself. It only calls the manager.

## The dataset

Price data: **World Food Programme (WFP) - Bangladesh Food Prices**, from the
Humanitarian Data Exchange (HDX), licence CC BY-IGO.
<https://data.humdata.org/dataset/wfp-food-prices-for-bangladesh>

The raw file has about 34,000 rows for the whole country. `prepare_dataset.py`
keeps only retail prices in Taka, for 4 markets (Dhaka Sadar, Gazipur Sadar,
Narsingdi Sadar, Manikganj Sadar), our 10 products, from 2024 onwards.

The small file `data/dataset_prices.csv` is already included, so you do **not**
need to run this. To build it again:

1. Download `wfp_food_prices_bgd.csv` from the HDX page above.
2. Put it in `data/raw/`.
3. Run `python prepare_dataset.py`.

WFP collects prices about once a month, so the newest price is from August 2026.
That is why "recent" in the app means the last 365 days counted back from the
newest price we have, not from today.

## Tests

```bash
python -m unittest -v
```

Run it from the project folder. The tests use a temporary copy of the data,
so your real files are never changed. The window tests are skipped on a
computer without a screen.

On macOS with Python 3.14 and Tk 9, `tests/test_gui.py` can make Python crash when it exits
("Python quit unexpectedly"), because it opens several Tk windows in one process. The app itself
is not affected. To run every other test:

```bash
python -m unittest tests.test_analytics tests.test_manager tests.test_models \
    tests.test_validators tests.test_online_data tests.test_online_analysis
```

## Files and errors

- A missing `my_prices.csv` is created empty on the first run.
- Bad rows in a CSV file are skipped, and the app tells you which line was wrong.
- A broken `basket.json` or `products.json` does not close the app; you get a warning.
- Wrong input (empty box, text instead of a number, negative price, future date,
  the same price twice) shows a message and nothing is saved.

## Final-term extension: online shop prices

The final-term project adds a Data Science workflow to the app. The full workflow, with every
table and chart, is in **`final_term_analysis.ipynb`**.

### The new dataset

| | |
|---|---|
| Source | [BD_Products_CSV](https://github.com/ALPHAMAN-0/BD_Products_CSV), commit `0c1cbcd` (21 Nov 2026) |
| Shops | Chaldal (3,374 rows, 10 Nov 2026), Shwapno (9,366, 11 Nov), Prince Bazar (7,791, 11 Nov), Arogga (21,660, 11-12 Nov) |
| Columns | `name`, `price` (Tk), `image_path` |
| Raw copy | `data/online/raw/` (the CSV files only) |
| Photos | Not copied (about 2.2 GB). The app downloads a product's photo the first time it is clicked and keeps it in `data/online/images/` (not in git). `python online_photos.py Chaldal` downloads a whole shop in advance, so the demo needs no internet. |
| Processed | `data/online/products_clean.csv` |
| Terms | The shops' terms limit copying; the data is used only for this course project. |
| Details | Every dataset, its source, licence and columns: [`data/README.md`](data/README.md) |

### How to reproduce

```bash
pip install -r requirements.txt
python online_data.py        # raw files -> data/online/products_clean.csv (a few seconds)
python online_analysis.py    # tables, figures/, all 8 models and the price check (about one minute)
python main.py               # the app, with the new Online Shops tab
python online_photos.py Chaldal   # optional: the shop's 3,374 product photos (130 MB) for offline use
```

Or open `final_term_analysis.ipynb` and run all cells (about one minute).

### What the analysis does

1. **Cleaning:** tidy text; check missing and non-numeric values; drop 1,342 exact duplicates and
   one Tk 800,000 typo; read the pack size from 20+ ways of writing units; price per kg / litre /
   piece; 16 categories; match the app's ten staples; flag outliers (robust z-score).
2. **EDA and charts:** prices per shop and category, the staples vs the WFP markets, the same
   product in two shops, pack-size savings, correlations (10 charts in `figures/`, two of them
   for the models).
3. **Fair-price model (regression):** a fair price from the product name, size, shop and
   category: the average of a Ridge regression (TF-IDF of words and letters) and k-nearest
   neighbours (similar names, per unit). Tested on products it never saw (`GroupKFold`): R² 0.66
   on log price, typical error 31%. A random forest was also tried and was worse (R² 0.49), so
   it is not used. The app uses the fair price to flag prices like the mid-term alert:
   **Watch** from z = 1, **Spike** from z = 2.
4. **Bigger-pack trap (classification):** logistic regression, a decision tree and a random
   forest predict whether the biggest pack costs more per unit than the smallest one. Tested
   with 5-fold `StratifiedGroupKFold`: the random forest is best (ROC-AUC 0.72, guessing is 0.50).
5. **Clustering:** k-means on the product names, used as a check on the category rules.

In total 8 models are trained: Ridge, k-NN, random forest regressor, the Ridge + k-NN average,
logistic regression, decision tree, random forest classifier and k-means. The notebook's
section 7.4 has a table of all of them.

### Main findings

- 48% of the products sold by two or more shops cost the same everywhere (fixed MRP). Where the
  prices differ, Chaldal is the cheapest 57% of the time.
- Chaldal has the lowest median price for 7 of the 10 staples.
- Online rice, dal and eggs cost much more than the WFP market price (mostly branded or premium
  packs); onion and garlic cost less.
- A bigger pack is a median 10% cheaper per unit, but in 14% of cases it costs more per unit.
  A classifier spots these traps better than guessing (ROC-AUC 0.72), but not reliably, so the
  price per unit must always be checked.
