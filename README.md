# Shasroi Bazar

**A desktop app that helps a family in the Dhaka area track food prices, spot price spikes and plan a weekly shopping basket. In the final term it was extended with a Data Science workflow on 42,191 prices from four online shops.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-1f6f5c)
![NumPy](https://img.shields.io/badge/NumPy-1.24%2B-013243?logo=numpy&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-2.1%2B-150458?logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3%2B-F7931E?logo=scikitlearn&logoColor=white)
![Tests](https://img.shields.io/badge/tests-84-brightgreen)
![Data](https://img.shields.io/badge/data-WFP%20%2F%20HDX%20%2B%204%20online%20shops-0a7cba)

You write down what you paid at the bazar. The app tells you whether the price is **Normal**, worth a **Watch**, or a **Spike**, which market is cheapest, and whether your weekly shopping fits your budget. The **Online Shops** tab (final term) lets you search 40,848 online products and check any online price against a fair price learned from the data.

Made for the **CSC 4162 Programming in Python** mid-term project and extended for the final-term project (see [Final-term extension (Data Science)](#final-term-extension-data-science)).

| Final-term submission | File |
|---|---|
| Report (6 A4 pages, limit 7) | [`Submission/Shasroi_Bazar_Final_Term_Report.pdf`](Submission/Shasroi_Bazar_Final_Term_Report.pdf) |
| Presentation (15 slides with speaker notes) | [`Submission/Shasroi_Bazar_Final_Term_Presentation.pptx`](Submission/Shasroi_Bazar_Final_Term_Presentation.pptx) |
| Notebook (the whole workflow, already run) | [`Shasroi_Bazar/final_term_analysis.ipynb`](Shasroi_Bazar/final_term_analysis.ipynb) |
| Source code | [`Shasroi_Bazar/`](Shasroi_Bazar/) (`online_data.py`, `online_analysis.py`, `online_manager.py` and the mid-term app) |
| Datasets, raw and processed, with sources | [`Shasroi_Bazar/data/`](Shasroi_Bazar/data/README.md) |
| Plain-language summary of all the work | [`finalSummirise.md`](finalSummirise.md) |
| Course brief, explained and checked off | [`Final.md`](Final.md) |

---

## Contents

- [Screenshots](#screenshots)
- [Features](#features)
- [Final-term extension (Data Science)](#final-term-extension-data-science)
  - [The eight workflow steps](#the-eight-workflow-steps)
  - [The models](#the-models)
  - [Main findings](#main-findings)
  - [How to reproduce](#how-to-reproduce)
- [How it works](#how-it-works)
  - [Architecture](#architecture)
  - [Class design](#class-design)
  - [Saving a price, step by step](#saving-a-price-step-by-step)
  - [Price alert rules](#price-alert-rules)
  - [Basket plan](#basket-plan)
  - [Dataset pipeline](#dataset-pipeline)
- [Data files](#data-files)
- [Project structure](#project-structure)
- [Getting started](#getting-started)
- [Quick demo](#quick-demo)
- [Tests](#tests)
- [Error handling](#error-handling)
- [Libraries and tools](#libraries-and-tools)
- [Data source](#data-source)

---

## Screenshots

| Add Price | Records |
|:---:|:---:|
| ![Add Price tab showing a Spike](Shasroi_Bazar/docs/screenshots/1_add_price_spike.png) | ![Records tab](Shasroi_Bazar/docs/screenshots/2_records.png) |
| **Statistics** | **My Basket** |
| ![Statistics tab](Shasroi_Bazar/docs/screenshots/3_statistics.png) | ![My Basket tab](Shasroi_Bazar/docs/screenshots/4_basket.png) |

---

## Features

The app has five tabs (the first four from the mid-term, the fifth from the final term):

| Tab | What you can do |
|-----|-----------------|
| **Add Price** | Add a price you paid. The app checks it right away and shows **Normal**, **Watch** or **Spike**. |
| **Records** | See all prices, search by product, market, date or ID, filter by product, and edit or delete your own prices. |
| **Statistics** | See count, mean, median, min, max and standard deviation for each product, the cheapest market and every Watch or Spike price. Set a reference price and save a `.txt` report. |
| **My Basket** | Make a shopping list and see what it costs at each market, the cheapest "split" plan and your budget status. |
| **Online Shops** *(final term)* | Search 40,848 online products (cheapest per kg / litre / piece first), see the ten staples next to the WFP market prices, and check any online price against the model's fair price (**Normal**, **Watch** or **Spike**). |

Four **summary cards** at the top always show how many prices you have, how many are Spike, what your basket costs and how much of your budget it uses.

The app mixes two kinds of prices:

- **Real prices** from the World Food Programme (WFP) for 4 markets near Dhaka, January 2024 to August 2026 (759 records). These are read only.
- **Your own prices**, which you can add, edit and delete.

Everything is saved to files, so nothing is lost when you close the app.

**Products tracked:** rice, atta, masoor dal, soybean oil, sugar, onion, potato, garlic, green chilli and eggs.
**Markets:** Dhaka Sadar, Gazipur Sadar, Narsingdi Sadar and Manikganj Sadar.

---

## Final-term extension (Data Science)

The final-term project builds on this app. It adds a Data Science workflow on a much bigger
dataset, **42,191 product prices from four online shops in Bangladesh** (Chaldal, Shwapno,
Prince Bazar and Arogga, collected 10-12 November 2026), and links the results back into the app
through the new **Online Shops** tab. It reuses the app's ten products, its WFP prices, its alert
words (Normal / Watch / Spike) and its price limit.

**The problem.** Each online shop lists thousands of products, sizes and offers, so it is hard to
tell whether a price is fair, which shop is cheaper for the same product, or whether a bigger pack
really saves money. The mid-term app answered "is this price normal?" only for ten staples in four
WFP markets.

**Analytical questions:** Q1 what the shops sell and how prices are spread · Q2 are the staples
dearer online than in the WFP markets · Q3 which shop is cheaper for the same product · Q4 does a
bigger pack cost less per unit · Q5 can a fair price be predicted and used to flag overpriced
products · Q6 do product names form natural groups · Q7 can we predict when the bigger pack is a
"trap" (dearer per unit than the small one).

### The eight workflow steps

Each step of the course brief, and where it is done:

| Step | Where | What was done |
|------|-------|---------------|
| 1. Problem definition | notebook §1 | problem, 5 objectives, 7 questions (Q1-Q7), link to the mid-term |
| 2. Data collection | notebook §2, [`data/README.md`](Shasroi_Bazar/data/README.md) | 4 raw CSV files from [BD_Products_CSV](https://github.com/ALPHAMAN-0/BD_Products_CSV) (commit `0c1cbcd`) plus the mid-term WFP data from HDX |
| 3. Data understanding | notebook §3 | columns, data types, blanks, distinct values, price statistics per shop |
| 4. Exploratory analysis | notebook §4 and §6 | skew, outliers, duplicates, unit spellings, shops, categories, staples vs markets, same product in two shops, pack sizes, correlations |
| 5. Cleaning and preparation | `online_data.py`, notebook §5 | missing and non-numeric checks, 1,342 duplicates and one Tk 800,000 typo dropped, units made the same, price per kg / litre / piece, 16 categories, staples matched, outliers flagged; result `data/online/products_clean.csv` (40,848 rows) |
| 6. Visualization | `online_analysis.py`, [`figures/`](Shasroi_Bazar/figures/) | 10 charts with Matplotlib and Seaborn |
| 7. Modeling | `online_analysis.py`, notebook §7 | 8 models (below), each compared with a simple baseline |
| 8. Interpretation | notebook §8, report §7-§8 | answers to Q1-Q7, what they mean for shoppers, limitations |

### The models

| # | Model | Kind | Task | Result (tested on products the model never saw) |
|---|-------|------|------|--------|
| 1 | Ridge regression | supervised, regression | fair price (Q5) | R² 0.64 |
| 2 | k-nearest neighbours (k = 5) | supervised, regression | fair price (Q5) | R² 0.59 |
| 3 | Random forest regressor | supervised, regression | fair price (Q5) | R² 0.49 (worse, not used) |
| 4 | **Average of Ridge + k-NN** | supervised, ensemble | fair price (Q5) | **R² 0.66**, 5-fold `GroupKFold` 0.661 ± 0.006; used by the app's price check |
| 5 | Logistic regression | supervised, classification | bigger-pack trap (Q7) | ROC-AUC 0.66 |
| 6 | Decision tree (depth 4) | supervised, classification | bigger-pack trap (Q7) | ROC-AUC 0.63, readable rules |
| 7 | **Random forest classifier** | supervised, classification | bigger-pack trap (Q7) | **ROC-AUC 0.72** (5-fold `StratifiedGroupKFold`) |
| 8 | k-means (k = 16) | unsupervised, clustering | product groups (Q6) | silhouette 0.10, ARI 0.01: a check on the category rules |

The baselines score R² 0.11 (store + category median) and ROC-AUC 0.50 ("always no trap").

### Main findings

- 48% of the products sold by two or more shops cost the same everywhere (fixed MRP). Where the
  prices differ, Chaldal is the cheapest 57% of the time, and it has the lowest median price for
  7 of the 10 staples.
- Online rice, dal and eggs cost much more than the WFP market price (mostly branded or premium
  packs); onion and garlic cost less.
- A bigger pack is a median 10% cheaper per unit, but in 14% of cases it costs more per unit. A
  classifier spots these traps better than guessing (ROC-AUC 0.72), but not reliably, so the
  price per unit should always be checked.
- A fair price can be predicted from the name, size, shop and category well enough (R² 0.66) to
  flag clearly overpriced products with the app's own Normal / Watch / Spike words.

Limitations (one snapshot of the online prices, branded online staples vs loose market items,
only part of Arogga's catalogue) are in notebook §8 and report §8.

### How to reproduce

```bash
cd Shasroi_Bazar
pip install -r requirements.txt
python online_data.py        # raw files -> data/online/products_clean.csv (a few seconds)
python online_analysis.py    # tables, figures/, all 8 models and the price check (about one minute)
python main.py               # the app, with the new Online Shops tab
```

Or open `final_term_analysis.ipynb` and run all cells (about one minute). Every random step uses
the fixed seed `config.RANDOM_SEED = 42`, so the results are the same each time. To rebuild the
report: `cd Submission && python build_final_report.py` (needs pandoc and LibreOffice).

---

## How it works

### Architecture

The app is split into layers. The window never reads files or does calculations itself. It only talks to `BazarManager`, and the manager uses the other modules to do the work.

```mermaid
flowchart TD
    User(["👤 User"]) --> Main["main.py<br/>starts the app"]
    Main --> GUI["gui.py<br/>BazarApp window: 5 tabs, cards, edit dialog"]
    Theme["theme.py<br/>colours, fonts, styles"] -.-> GUI
    GUI --> Manager["manager.py<br/>BazarManager"]
    GUI --> Online["online_manager.py<br/>OnlinePrices (Online Shops tab)"]
    Online --> OnlineData["online_data.py<br/>load and clean the shop files"]
    Online --> OnlineAnalysis["online_analysis.py<br/>fair-price model"]
    OnlineData --> OnlineFiles[("data/online/<br/>raw/*.csv<br/>products_clean.csv")]

    Manager --> Validators["validators.py<br/>input checks and error classes"]
    Manager --> Analytics["analytics.py<br/>NumPy calculations"]
    Manager --> Files["file_handler.py<br/>read and write files"]
    Manager --> Models["models.py<br/>Product, PerishableProduct, PriceRecord"]

    Files --> Data[("data/<br/>products.json<br/>dataset_prices.csv<br/>my_prices.csv<br/>basket.json")]
    Files --> Reports[("reports/<br/>.txt reports")]

    Config["config.py<br/>markets, limits, file names"] -.-> Manager
    Config -.-> Analytics
    Config -.-> Validators
```

| Module | Job |
|--------|-----|
| `main.py` | Starts the app and makes text sharp on Windows screens with display scaling |
| `gui.py` | The Tkinter window: header, summary cards, 5 tabs and the edit dialog |
| `theme.py` | Colours, fonts, button and table styles |
| `manager.py` | `BazarManager`: connects the window, the files and the calculations |
| `models.py` | The classes `Product`, `PerishableProduct` and `PriceRecord` |
| `analytics.py` | Alerts, statistics, cheapest market and basket plan, using NumPy |
| `validators.py` | Input checks and the app's own error classes |
| `file_handler.py` | Reads and writes JSON, CSV and TXT files |
| `config.py` | Fixed values: file names, markets, alert limits, input limits |
| `prepare_dataset.py` | Builds `data/dataset_prices.csv` from the raw WFP file |
| `online_data.py` | *(final term)* Loads the four online shop files, cleans them and writes `data/online/products_clean.csv` |
| `online_analysis.py` | *(final term)* Tables, the 10 charts, the 8 models and the price check |
| `online_manager.py` | *(final term)* `OnlinePrices`: search, staples vs markets and the price check for the Online Shops tab |
| `final_term_analysis.ipynb` | *(final term)* The whole Data Science workflow in eight steps, already run |

### Class design

`PerishableProduct` inherits from `Product` and overrides `spike_limits()`, so perishable food gets looser alert limits. All the app's errors inherit from `BazarError`, so the window can catch them in one place.

```mermaid
classDiagram
    direction LR

    class Product {
        +product_id: str
        +name: str
        +unit: str
        +category: str
        +reference_price: float
        +is_perishable() bool
        +spike_limits() tuple
        +percent_over_reference(price) float
        +label() str
        +to_dict() dict
    }

    class PerishableProduct {
        +is_perishable() bool
        +spike_limits() tuple
    }

    class PriceRecord {
        +record_id: str
        +product_id: str
        +market: str
        +date: str
        +price: float
        +source: str
        +key() tuple
        +can_change() bool
        +to_row() list
    }

    class BazarManager {
        +products: dict
        +dataset_records: list
        +my_records: list
        +basket: dict
        +problems: list
        +load_all()
        +add_price()
        +update_price()
        +delete_price()
        +search()
        +alert_for()
        +statistics()
        +basket_plan()
        +save_report()
    }

    class BazarApp {
        +manager: BazarManager
        +refresh_all()
        +save_price()
    }

    class EditDialog {
        +save()
    }

    class BazarError
    class ValidationError
    class DuplicateRecordError
    class RecordNotFoundError

    Product <|-- PerishableProduct
    BazarManager "1" o-- "*" Product
    BazarManager "1" o-- "*" PriceRecord
    PriceRecord --> Product : product_id
    BazarApp --> BazarManager
    BazarApp ..> EditDialog : opens
    BazarError <|-- ValidationError
    BazarError <|-- DuplicateRecordError
    BazarError <|-- RecordNotFoundError
    BazarManager ..> BazarError : raises
```

### Saving a price, step by step

What happens when you click **Save price** in the Add Price tab:

```mermaid
sequenceDiagram
    actor U as User
    participant G as BazarApp (gui.py)
    participant M as BazarManager
    participant V as validators.py
    participant F as file_handler.py
    participant A as analytics.py

    U->>G: Fill in the form, click "Save price"
    G->>M: add_price(product, market, date, price)
    M->>V: validate_choice, validate_date, validate_price
    alt input is wrong
        V-->>M: raise ValidationError
        M-->>G: error
        G-->>U: Error message, nothing is saved
    else input is correct
        M->>M: check_duplicate(product, market, date)
        M->>M: create PriceRecord (ID M0001, M0002, ...)
        M->>F: save_prices(my_prices.csv)
        M-->>G: new record
        G->>M: alert_for(record)
        M->>A: alert_level(record, product, same-product prices)
        A-->>G: level, z-score, percent
        G-->>U: Normal / Watch / Spike badge
        G->>G: refresh_all() updates every tab
    end
```

### Price alert rules

Every price is checked with two simple rules:

1. **z-score rule:** is the price far above the older prices of the same product?
   `z = (price - mean of older prices) / standard deviation`
   It is only used when there are at least **5** older prices.
2. **Reference rule:** is the price far above the official (TCB) reference price?
   `percent = (price - reference) / reference × 100`

```mermaid
flowchart TD
    Start(["New price"]) --> H{"At least 5 older prices<br/>for this product?"}
    H -- Yes --> Z["z = (price − mean) / std"]
    H -- No --> ZN["z rule is not used"]
    Start --> R{"Reference price set?"}
    R -- Yes --> P["percent above reference"]
    R -- No --> PN["Reference rule is not used"]

    Z --> C1{"z ≥ z limit?"}
    P --> C2{"percent ≥ % limit?"}
    ZN --> Count
    PN --> Count
    C1 --> Count
    C2 --> Count

    Count{"How many rules are true?"}
    Count -- "Both" --> Spike["🔴 Spike"]
    Count -- "One" --> Watch["🟠 Watch"]
    Count -- "None" --> Normal["🟢 Normal"]
```

Perishable products change price a lot, so they get looser limits:

| Product type | Products | z limit | % limit |
|--------------|----------|:-------:|:-------:|
| Normal | rice, atta, dal, oil, sugar, garlic, egg | z ≥ 2.0 | +15% |
| Perishable | onion, potato, green chilli | z ≥ 2.5 | +25% |

All limits live in `config.py`.

### Basket plan

The **My Basket** tab uses the average price of each product at each market from the last 365 days.

```mermaid
flowchart LR
    Items["Basket items<br/>product × quantity"] --> Avg["Average price of each product<br/>at each market"]
    Avg --> One["One-market plan<br/>total = quantity · price (np.dot)<br/>for markets that sell every item"]
    Avg --> Split["Split plan<br/>buy each item at its<br/>cheapest market"]
    One --> Best["Cheapest single market"]
    Split --> Save["Saving = best single market − split total"]
    Best --> Save
    Split --> Budget{"Split total vs weekly budget"}
    Budget -- "≤ 90%" --> B1["Within budget"]
    Budget -- "90–100%" --> B2["Close to budget"]
    Budget -- "> 100%" --> B3["Over budget"]
```

"Recent" means the last 365 days counted back from the **newest price in the data**, not from today, because the WFP data stops in August 2026.

### Dataset pipeline

The raw WFP file has about 34,000 rows for the whole country. `prepare_dataset.py` keeps only the rows the app needs.

```mermaid
flowchart LR
    Raw[("wfp_food_prices_bgd.csv<br/>~34,000 rows")] --> F1{"Retail price<br/>in BDT?"}
    F1 -- yes --> F2{"One of the 4<br/>Dhaka-area markets?"}
    F2 -- yes --> F3{"One of the 10<br/>products?"}
    F3 -- yes --> F4{"Date 2024-01-01<br/>or later?"}
    F4 -- yes --> F5["Map name to product ID<br/>drop duplicates<br/>sort by date"]
    F5 --> Out[("data/dataset_prices.csv<br/>759 records")]
    F1 -- no --> X["skip"]
    F2 -- no --> X
    F3 -- no --> X
    F4 -- no --> X
```

The prepared file is already in the repo, so you **don't** need to run this. To rebuild it:

1. Download `wfp_food_prices_bgd.csv` from the [HDX page](https://data.humdata.org/dataset/wfp-food-prices-for-bangladesh).
2. Put it in `Shasroi_Bazar/data/raw/`.
3. Run `python prepare_dataset.py` from the `Shasroi_Bazar` folder.

---

## Data files

```mermaid
erDiagram
    PRODUCT ||--o{ PRICE_RECORD : "has prices"
    PRODUCT ||--o{ BASKET_ITEM : "can be in"

    PRODUCT {
        string product_id PK
        string name
        string unit
        string category
        float reference_price
        bool perishable
    }
    PRICE_RECORD {
        string record_id PK
        string product_id FK
        string market
        string date
        float price
    }
    BASKET_ITEM {
        string product_id FK
        float quantity
    }
```

| File | Format | What it holds |
|------|--------|---------------|
| `data/products.json` | JSON | 10 products with unit, category, reference price and perishable flag |
| `data/dataset_prices.csv` | CSV | 759 real WFP prices (read only, IDs `D0001`…) |
| `data/my_prices.csv` | CSV | Prices you add in the app (IDs `M0001`…) |
| `data/basket.json` | JSON | Your basket items and weekly budget |
| `reports/*.txt` | TXT | Price reports saved from the Statistics tab |
| `data/online/raw/*.csv` | CSV | *(final term)* 42,191 raw online prices from 4 shops (read only) |
| `data/online/products_clean.csv` | CSV | *(final term)* 40,848 cleaned online prices with pack size, price per unit and category |
| `data/online/staples_online_vs_market.csv` | CSV | *(final term)* The ten staples: online prices vs the WFP market price |
| `data/online/price_check.csv` | CSV | *(final term)* Fair price and Normal / Watch / Spike level for every online product |

Every dataset, its source, licence and columns are described in [`Shasroi_Bazar/data/README.md`](Shasroi_Bazar/data/README.md).

---

## Project structure

```text
Shasroi_Bazar/                       (repository root)
├── README.md
├── Final.md                         final-term brief, explained, with a checklist
├── finalSummirise.md                plain-language summary of the final-term work
├── Python_Midterm_Project_Requirements_Fall_26_27.pdf
├── docs/                            architecture docs (arc42, C4, ADRs, requirements matrix)
├── Submission/
│   ├── Shasroi_Bazar_Project_Report.pdf          mid-term
│   ├── Shasroi_Bazar_Project_Report.docx         mid-term
│   ├── Shasroi_Bazar_Presentation.pptx           mid-term
│   ├── Shasroi_Bazar_Final_Term_Report.pdf       final term (6 pages)
│   ├── Shasroi_Bazar_Final_Term_Report.docx      final term
│   ├── Shasroi_Bazar_Final_Term_Report.md        final term, source of the report
│   ├── Shasroi_Bazar_Final_Term_Presentation.pptx final term (15 slides)
│   ├── Shasroi_Bazar_Final_md_Coverage_Map.pptx  where each Final.md topic is covered (21 slides)
│   ├── Shasroi_Bazar_Contribution_Guide.pdf      who did what, code structure, the 8 models (.md, .docx too)
│   ├── build_final_report.py                     .md -> .docx and .pdf (report, or any .md given)
│   └── report_template.docx                      report styles
└── Shasroi_Bazar/                   (the app)
    ├── main.py
    ├── gui.py
    ├── theme.py
    ├── manager.py
    ├── models.py
    ├── analytics.py
    ├── validators.py
    ├── file_handler.py
    ├── config.py
    ├── prepare_dataset.py
    ├── online_data.py               final term: load and clean the online prices
    ├── online_analysis.py           final term: tables, charts, 8 models
    ├── online_manager.py            final term: the Online Shops tab's data
    ├── final_term_analysis.ipynb    final term: the whole workflow, already run
    ├── requirements.txt
    ├── data/
    │   ├── README.md                sources, licences and columns of every dataset
    │   ├── products.json
    │   ├── dataset_prices.csv
    │   ├── my_prices.csv
    │   ├── basket.json
    │   └── online/
    │       ├── raw/                 chaldal.csv, shwapno.csv, prince_bazar.csv, arogga.csv
    │       ├── products_clean.csv
    │       ├── staples_online_vs_market.csv
    │       └── price_check.csv
    ├── figures/                     fig01 ... fig10 (PNG charts)
    ├── docs/
    │   ├── REPORT.md
    │   └── screenshots/
    └── tests/
        ├── helpers.py
        ├── test_models.py
        ├── test_validators.py
        ├── test_analytics.py
        ├── test_manager.py
        ├── test_gui.py
        ├── test_online_data.py
        └── test_online_analysis.py
```

---

## Getting started

**Requirements:** Python 3.10 or newer. Tkinter comes with Python on Windows and macOS. On Ubuntu you may need `sudo apt install python3-tk`.

```bash
git clone https://github.com/sumaiya-akter-roshni/Shasroi_Bazar.git
cd Shasroi_Bazar/Shasroi_Bazar
pip install -r requirements.txt
python main.py
```

---

## Quick demo

1. Open **Statistics**, click **Onion (imported)**, then **Set reference price** and type `60`.
2. Go to **Add Price**, choose Onion, Dhaka Sadar, today's date and price `160`, then click **Save price**. The app shows a red **Spike**.
3. Try a wrong price like `abc` or `-5`. You get a clear message and the app keeps running.
4. Close the app and open it again. Your price is still in **Records** (saved in `data/my_prices.csv`).
5. In **My Basket**, change a quantity or the budget and watch the totals change.
6. Click **Save report (.txt)** in Statistics. The report goes to the `reports/` folder.

---

## Tests

84 unit tests cover the models, validators, calculations, manager, window, and the final-term online data and analysis.

```bash
cd Shasroi_Bazar
python -m unittest -v
```

| Test file | Tests | What it checks |
|-----------|:-----:|----------------|
| `test_models.py` | 6 | Product classes, perishable limits, JSON round trip, price records |
| `test_validators.py` | 9 | Price, date, quantity, budget and market checks, error classes |
| `test_analytics.py` | 15 | Alert levels, statistics, recent prices, cheapest market, basket plan, budget |
| `test_manager.py` | 19 | Loading files, add, edit, delete, duplicates, search, alerts, basket, report |
| `test_gui.py` | 5 | Records table, saving a price, error messages, summary cards, budget status |
| `test_online_data.py` | 17 | *(final term)* Cleaning: pack sizes and units, Chaldal picture names, categories, staples, the matching key, the cleaning log, price typos |
| `test_online_analysis.py` | 13 | *(final term)* Staples vs markets, shop comparison, pack savings, alert levels, the price models, the trap classifier, the Online Shops search and price check |

The tests use a temporary copy of the data, so your real files are never changed. The window tests are skipped on a computer without a screen.

---

## Error handling

| Problem | What the app does |
|---------|-------------------|
| Empty box, text instead of a number, negative price, future date | Shows a clear message and saves nothing |
| The same product, market and date entered twice | `DuplicateRecordError`, nothing is saved |
| Missing `my_prices.csv` | Created empty on the first run |
| Bad row in a CSV file | Row is skipped and the app says which line was wrong |
| Broken `products.json` or `basket.json` | The app still opens and shows a warning |
| A file cannot be saved | The `OSError` becomes a `BazarError` with a clear message |
| Any other unexpected error | Shown in a message box, and the app keeps running |

---

## Libraries and tools

| Library | Type | Used for |
|---------|------|----------|
| `numpy` | External | Mean, median, min, max, standard deviation, z-score and basket totals |
| `pandas` | External | *(final term)* Loading, cleaning and analysing the online prices |
| `matplotlib` | External | *(final term)* The 10 charts in `figures/` |
| `seaborn` | External | *(final term)* Statistical charts (distributions, box plots, correlation heatmap) |
| `scikit-learn` | External | *(final term)* TF-IDF, Ridge, k-NN, random forests, logistic regression, decision tree, k-means and model evaluation |
| `jupyter` | External | *(final term)* Running `final_term_analysis.ipynb` |
| `re`, `unicodedata` | Standard | *(final term)* Reading pack sizes and tidying product names |
| `tkinter` | Standard | The desktop window, tabs, tables and dialogs |
| `json` | Standard | `products.json` and `basket.json` |
| `csv` | Standard | Price files |
| `pathlib` | Standard | File and folder paths |
| `datetime` | Standard | Date checks and the 365-day "recent" window |
| `ctypes` | Standard | Sharp text on Windows screens with display scaling |
| `sys` | Standard | Command-line argument in `prepare_dataset.py` |
| `unittest` | Standard | Unit tests |
| `tempfile` | Standard | Temporary data folders in the tests |

**Tools:** Python 3.10+, pip, Git and GitHub.

---

## Data source

Price data: **World Food Programme (WFP) - Bangladesh Food Prices**, from the Humanitarian Data Exchange (HDX), licence **CC BY-IGO**.
<https://data.humdata.org/dataset/wfp-food-prices-for-bangladesh>

Final-term online prices: [BD_Products_CSV](https://github.com/ALPHAMAN-0/BD_Products_CSV), commit `0c1cbcd` (21 Nov 2026), collected from Chaldal, Shwapno, Prince Bazar and Arogga on 10-12 November 2026. The shops' terms limit copying, so the data is used only for this course project. See [`Shasroi_Bazar/data/README.md`](Shasroi_Bazar/data/README.md).
