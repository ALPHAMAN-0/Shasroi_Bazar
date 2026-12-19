---
title: "Shasroi Bazar: Online Food Price Analysis"
subtitle: "CSC 4162 Programming in Python · Final-Term Project Report · Fall 2026-27"
author: "Siam Hossain, Sumaiya Akter Roshni, Maria Linda Gomes"
date: "19 December 2026"
---

| Group member | Student ID | GitHub |
|------------|------|-----------|
| Siam Hossain | 24-56637-1 | ALPHAMAN-0 |
| Sumaiya Akter Roshni | 23-53027-3 | sumaiya-akter-roshni |
| Maria Linda Gomes | 23-52979-3 | marialindagomes |

## 1. Project, problem and objectives

**The mid-term app.** Shasroi Bazar is a Tkinter desktop app that tracks the prices of ten staple
foods in four markets around Dhaka, using 759 monthly World Food Programme (WFP) prices and the
user's own prices. It labels every price **Normal**, **Watch** or **Spike**.

**Problem.** Many families now buy groceries online. Each shop lists thousands of products, sizes
and offers, so it is hard to know if a price is fair, which shop is cheaper for the same product,
or whether a bigger pack really saves money. The mid-term app could answer "is this price
normal?" only for ten staples in four markets.

**The final-term extension** adds a Data Science workflow on **42,191 prices from four online
shops** (Chaldal, Shwapno, Prince Bazar and Arogga) and puts the results back into the app as a
new **Online Shops** tab (search, staples next to the market prices, a price check and product photos).

**Objectives.** (1) Turn the raw online prices into a clean, documented dataset. (2) Compare the
ten staples online with the WFP market prices. (3) Find which shop is cheaper for the same product
and how much bigger packs save. (4) Build a model that estimates a fair price for any product and
flags prices far above it with the app's own words. (5) Warn the shopper when a bigger pack is
*not* cheaper per unit.

| # | Analytical question | Method |
|--|----------|------|
| Q1 | What do the four shops sell, and how are their prices spread? | data understanding, EDA |
| Q2 | Are the ten staples dearer online than in the WFP markets? | matching, comparison |
| Q3 | When two shops sell the same product, which is cheaper? | product matching |
| Q4 | Does a bigger pack cost less per kg, litre or piece? | pack sizes, correlation |
| Q5 | Can a fair price be predicted and used to flag overpriced products? | regression (Ridge, k-NN, random forest) |
| Q6 | Do product names fall into natural groups that match our categories? | clustering (k-means) |
| Q7 | Can we predict when the bigger pack is a "trap" (dearer per unit)? | classification (logistic regression, decision tree, random forest) |

## 2. Data collection and sources

| Dataset | Source | Rows | Date | Use |
|----|----------|---|----|----|
| Online shop prices (new) | BD_Products_CSV (github.com/ALPHAMAN-0/BD_Products_CSV), commit `0c1cbcd`: one CSV per shop, collected by crawler scripts | 42,191 | 10-12 Nov 2026 | all the analysis |
| WFP market prices (mid-term) | World Food Programme, Bangladesh food prices, via HDX (data.humdata.org/dataset/wfp-food-prices-for-bangladesh), licence CC BY-IGO | 759 | monthly, Jan 2024 - Aug 2026 | staples comparison |

The crawlers followed each site's `robots.txt`, waited at least one second between requests and
did not log in. The data is used only for this course project. The four raw files are kept
unchanged in `data/online/raw/`, and the processed file is `data/online/products_clean.csv`.
Every dataset, its source, licence and columns are listed in `data/README.md`.

## 3. Data understanding

Each raw file has three columns: `name` (brand, product and usually the pack size in one text),
`price` (Tk per pack) and `image_path`; the loader adds a `store` column from the file name. Every column is first read as text, so nothing is
lost before it is checked. There are **no blank cells and no non-numeric prices**. Prices range
from Tk 0.19 (one tablet) to Tk 800,000, and the mean is far above the median in every shop, so
prices are strongly **right-skewed** (skewness above 100). The log of the price is close to
bell-shaped, so all price analysis uses the log price.

| Shop (clean data) | Products | Median price (Tk) | Mean price (Tk) | With a pack size |
|---|---|---|---|---|
| Chaldal | 3,374 | 220 | 363 | 98% |
| Shwapno | 9,354 | 250 | 449 | 91% |
| Prince Bazar | 6,494 | 180 | 336 | 86% |
| Arogga (pharmacy) | 21,626 | 191 | 852 | 27% |

## 4. Data cleaning and preparation

| Issue found | How it was handled |
|---|----------|
| Missing values | None in name or price. 17,601 rows (mostly medicines) have no pack size: kept, size left empty, and the model is told `has_size = 0`. |
| Duplicates | **1,342 exact repeats** (same shop, name, size and price) dropped. Same product with a different price (two Prince Bazar branches, medicine strengths) is kept on purpose and counted in `name_repeats`. |
| Inconsistent units | The same unit was written up to six ways (`gm`, `g`, `GM`, `gr`, `Ltr`, `liter`...). One pattern reads every spelling and converts to kg, litre or piece. Chaldal sizes come from the picture's file name. |
| Price error | One exercise book at Tk 800,000 dropped as a typing error (above the app's limit of Tk 100,000). Real expensive medicines are kept. |
| Outliers | 183 prices more than 3.5 robust z-scores from their category (median and MAD of log price) are **flagged, not dropped**, and left out of comparisons and models. |
| New columns | price per kg / litre / piece, 16 categories (keyword rules), the app's ten staples, offer flag, and a product key (name words + size) to match products across shops. |

After cleaning, **40,848 rows** remain (`products_clean.csv`).

## 5. Exploratory analysis and visualizations

All charts are made with Matplotlib and Seaborn (`figures/`, ten charts). The three below answer
the main shopping questions.

**Q1, what the shops sell.** Arogga is half the data and mostly medicine. Shwapno has the most
grocery products. Medicine and personal care are the largest categories. Baby care, oil and
personal care have the highest median prices.

![Ten staples: median online price per shop (bars) against the newest WFP market price (dashed line).](../Shasroi_Bazar/figures/fig04_staples_online_vs_market.png){width=6.5in}

**Q2, staples online vs markets.** For seven of the ten staples the median online price is above
the WFP market price (green chilli +109% on only 3 packs, dal +91%, rice +84%, egg +71%, potato
+53%, atta +19%, oil +7%). Sugar is the same, and onion (-23%) and garlic (-17%) are cheaper
online. Much of the gap is the product, not the shop: online rice is branded fine rice while WFP
prices coarse rice. The **cheapest** online pack is close to the market for rice, atta, oil and
eggs. Chaldal has the cheapest median for 7 of the 10 staples.

![Left: how often each shop is cheapest where prices differ. Right: the same product in two shops.](../Shasroi_Bazar/figures/fig06_store_comparison.png){width=6.5in}

**Q3, the same product in two shops.** 1,340 products are sold by two or more shops. **48% cost
exactly the same everywhere** (printed price, MRP). Where prices differ, Chaldal is cheapest 57%
of the time, Shwapno 38% and Prince Bazar 35%.

**Q4, bigger packs.** For 2,163 products sold in several sizes, the bigger pack is a median **10%
cheaper per unit**, but in **14%** it costs *more* per unit. Pack size and price per unit are
strongly negatively correlated (Spearman -0.67).

## 6. Analytical modeling and evaluation

Eight models were trained with scikit-learn. Every model is compared with a simple baseline, and
every test is done on products the model never saw.

### 6.1 Fair-price model (regression, Q5)

**Target:** log price. **Inputs:** the product name as TF-IDF of words and of 3-5 letter pieces
(catches brands and spellings like "Soyabean"/"Soybean"), shop, category, unit, log pack size and
offer flag. **Fair test:** the split is by product name (`GroupShuffleSplit`, 20% of names held out,
8,188 rows), so the same product in another size or shop is never in both training and testing.

| Model (held-out products) | R² (log price) | Typical error |
|----------|---|---|
| Baseline: median of same shop and category | 0.11 | 68% |
| Ridge regression (name words + letters) | 0.64 | 38% |
| Random forest (name squeezed to 100 numbers by SVD) | 0.49 | 47% |
| k-nearest neighbours (5 most similar names, per unit) | 0.59 | 32% |
| **Average of Ridge + k-NN (final model)** | **0.66** | **32%** |

The final model explains 66% of the variation in log price, against 11% for the baseline.
Five-fold `GroupKFold` cross-validation gives the same result (**R² 0.661 ± 0.006**), so it is
stable. It is best for the grocery shops (Shwapno R² 0.84, typical error 21%) and weakest for
medicines (R² 0.62), where a name says little about strength. The random forest was worse,
because squeezing 100,000+ name words into 100 numbers loses brand and size detail, so it is not
used.

![Fair-price model: errors of each model, actual vs predicted, and the errors as z-scores with the Watch and Spike limits.](../Shasroi_Bazar/figures/fig09_price_model.png){width=6.5in}

**Price check in the app.** For every product, the price guessed by a model that never saw it is
its *fair price*. The gap is turned into a robust z-score (1.4826 × MAD, because the errors have
long tails) and given the mid-term words: **Watch** from z = 1 (about 60% above fair) and
**Spike** from z = 2 (about 2.5 times). 80% of products are Normal, 11% Watch and 9% Spike.

### 6.2 Bigger-pack trap (classification, Q7)

**Label:** `is_trap = 1` when the biggest pack costs more per unit than the smallest (305 of 2,163
products, 14%). **Inputs** a shopper can see: shop, category, unit, how much bigger the big pack
is, the small pack's size, how dear the small pack is for its category, number of sizes and
offers. **Test:** 5-fold `StratifiedGroupKFold` (same share of traps in every fold, same product
name kept in one fold). Classes are unbalanced, so models use `class_weight="balanced"`.

| Model (5-fold CV) | ROC-AUC | Traps found | Warnings correct | Accuracy |
|------|---|---|---|---|
| Baseline: always "no trap" | 0.50 | 0% | - | 86% |
| Logistic regression | 0.66 | 61% | 20% | 59% |
| Decision tree (depth 4) | 0.63 | 49% | 22% | 68% |
| **Random forest (300 trees)** | **0.72** | 51% | 30% | 76% |

The baseline is 86% "accurate" but finds no trap, which is why ROC-AUC and recall are used. The
random forest is best (AUC 0.72, 0.67-0.77 across folds): its warnings are right 30% of the time,
about twice the 14% of a random guess. The cut-off of 0.5 was not tuned, to avoid flattering the
scores. Traps are most common when the big pack is only up to 3 times the small one (15-16%),
when the small pack is already cheap for its category (16% vs 10%) and when it is 170 g or less
(17% vs 11%).

![Trap classifier: ROC curves, the random forest's confusion matrix, and the inputs it uses most.](../Shasroi_Bazar/figures/fig10_pack_trap_classifier.png){width=6.5in}

### 6.3 Product groups (clustering, Q6)

The 19,177 grocery names were turned into TF-IDF vectors, reduced to 100 dimensions with SVD and
grouped with **k-means** (k = 8 to 56 tested, k = 16 used). The silhouette is low (0.10) and the
clusters agree only weakly with the keyword categories (adjusted Rand index 0.01, purity 41%), so
the names have no small set of natural groups. Clustering was still useful as a **check**: it
exposed a wrong category rule ("cream" in *ice cream* matched the skin-cream rule), which was fixed.

**All models trained:** (1) Ridge regression, (2) k-nearest neighbours, (3) random forest
regressor, (4) Ridge + k-NN average (used in the app), (5) logistic regression, (6) decision tree,
(7) random forest classifier, (8) k-means.

**Where the models are trained.** No model file is saved: every run trains again from
`products_clean.csv` with random seed 42 (`config.py` line 45), so the scores repeat.

| Models | Trained in (function, lines) | Data and test | Started by |
|-----|-------------|-------------|------------|
| 1-4 | online_analysis.py evaluate_models() 346-376 | 80% of product names train, 20% test (GroupShuffleSplit) | run_all() 820-853: notebook §6 or python online_analysis.py |
| 4 | cross_validate() 390-406 | 5 folds (GroupKFold) | run_all() |
| 5-7 | evaluate_trap_models() 499-544 | 2,163 products, 5 folds (StratifiedGroupKFold) | run_all() |
| 8 | cluster_names() 549-595 | 19,177 grocery names | notebook §7.2 |
| 4 (app) | online_manager.py OnlinePrices.train_model() 99-111 | all 40,665 products that are not outliers | the first price check in the Online Shops tab |

## 7. Findings and interpretation

* **Q1.** 40,848 clean products, about half of them from the pharmacy Arogga. Prices are strongly right-skewed.
* **Q2.** Online staples are mostly dearer than the market, but the cheapest online packs are
  close to the market price. The gap is mostly premium and branded packs.
* **Q3.** Half of shared products cost the same everywhere. Where prices differ, Chaldal is most
  often the cheapest grocery shop.
* **Q4.** Bigger packs save a median 10% per unit, but 14% of the time they cost more.
* **Q5.** A fair price can be estimated with R² 0.66 and a typical error of 31-32%, good enough
  to catch large overcharges (9% of prices flagged Spike), not small ones.
* **Q6.** Product names do not form clean natural groups. Clustering worked as a quality check.
* **Q7.** Bigger-pack traps can be predicted better than guessing (ROC-AUC 0.72), but not reliably,
  so the price per unit must always be checked.

**What it means for users.** The Online Shops tab shows each staple's market price next to the
cheapest and median online price, lets the user compare the same product across shops sorted by
price per unit, and checks any online price against a fair price with the familiar Normal /
Watch / Spike words. A shopper saves most by choosing the shop (Chaldal for most staples) and by
checking the price per unit before buying the bigger pack.

**Link to the mid-term problem.** The mid-term app asked "is this market price normal or too
high?" for ten staples. The extension asks the same question for 40,000+ online prices, with the
same alert words and the same idea (distance from the expected price in robust standard
deviations), using a machine-learning estimate instead of a price history.

## 8. Limitations

* The online data is **one snapshot** (10-12 Nov 2026), so it shows no trend over time. Trends come
  only from the WFP data, whose newest month differs by product.
* Online staples are often different products from WFP's (branded rice vs coarse rice).
* Only 21,660 of Arogga's 58,219 products were collected. Categories come from keyword rules.
* The trap label compares only the smallest and biggest pack, and two packs can share a name but
  differ in brand or quality, so some "traps" are really different products.
* The price model's typical error (31%) is too large to judge small overcharges.

## 9. Methodology, code and reproducibility

The work follows the eight steps of the course brief, in `final_term_analysis.ipynb`. All logic
lives in four modules, so the notebook, the app and the tests share the same code:
`online_data.py` (load and clean), `online_analysis.py` (tables, charts, all eight models),
`online_manager.py` (the Online Shops tab) and `online_photos.py` (product photos). Libraries: NumPy, pandas, Matplotlib, Seaborn and
scikit-learn. A fixed random seed (42) makes every result repeatable. **To reproduce:**
`pip install -r requirements.txt`, then `python online_data.py` and `python online_analysis.py`,
or run the notebook from top to bottom (about one minute). 101 unit tests (54 from the mid-term) cover the
cleaning, the analysis, the models, the app and the photos.

## 10. Where each requirement is covered

Every requirement of the course brief (explained in `Final.md`), with the place where it is done.
NB = the notebook `final_term_analysis.ipynb`; code paths are in `Shasroi_Bazar/`, data paths in
`Shasroi_Bazar/data/`.

| Requirement | Notebook / report | Code (file, function, lines) | Data |
|-------|--------|-----------------|------------|
| Problem definition | NB §1, report §1 | (text) | - |
| Data collection | NB §2, report §2 | online_data.py load_raw() 328-339 | online/raw/ (4 files), dataset_prices.csv, sources in README.md |
| Data understanding | NB §3, report §3 | online_analysis.py dataset_overview() 56-70, store_summary() 73-85 | the raw files |
| EDA | NB §4 and §6, report §5 | online_analysis.py staple_comparison() 117-138 to numeric_correlations() 231-241 | online/products_clean.csv, dataset_prices.csv |
| Cleaning | NB §5, report §4 | online_data.py clean() 363-435, parse_size() 257-284, robust_outliers() 342-349 | raw files in, online/products_clean.csv out |
| Visualization | NB §6, report §5 | online_analysis.py plot_*() 612-815 | figures/ (10 charts) |
| Modeling | NB §7, report §6 | online_analysis.py lines 246-595 (table in §6) | online/price_check.csv |
| Interpretation | NB §8, report §7-§8 | (text) | - |
| App extension | report §1, §7 | gui.py OnlineTab 652-910, online_manager.py OnlinePrices 22-142 | online/products_clean.csv, online/staples_online_vs_market.csv |
| Libraries | report §9 | requirements.txt | - |
| Submission | this report | all of Shasroi_Bazar/, tests/ (101 tests) | raw and processed data, README.md |
