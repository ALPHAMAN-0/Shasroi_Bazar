---
title: "Shasroi Bazar: Who Did What, and How the Code Works"
subtitle: "CSC 4162 Programming in Python · Final-Term Project · Work split and code guide · Fall 2026-27"
author: "Siam Hossain, Sumaiya Akter Roshni, Maria Linda Gomes"
date: "19 December 2026"
---

| Group member | Student ID | Main work | Models |
|---------|-------|---------------|----------|
| Siam Hossain | 24-56637-1 | Fair-price model, price check, the Online Shops tab, photos, tests, Docker, report build | 1 Ridge, 2 k-NN, 4 Ridge + k-NN average |
| Sumaiya Akter Roshni | 23-53027-3 | Loading and cleaning the data, data understanding, EDA, the 10 charts | 5 logistic regression, 6 decision tree, 7 random forest classifier |
| Maria Linda Gomes | 23-52979-3 | Problem and questions, data sources, findings and limitations | 3 random forest regressor, 8 k-means |

The split of work was agreed by the group. File paths below start in the
`Shasroi_Bazar/` folder; line numbers are the lines of the code on 19 December 2026.

## 1. The project in short (from Final.md)

`Final.md` explains the course brief. The final-term project must **extend the mid-term app** with a
**Data Science workflow** of eight steps: problem definition, data collection, data understanding,
exploratory data analysis (EDA), cleaning, visualization, modeling (where it fits) and
interpretation. It is marked out of 40, and the group submits a report (at most 7 pages), the source
code and the datasets.

Our mid-term app, Shasroi Bazar, is a Tkinter desktop app that labels food prices around Dhaka as
**Normal**, **Watch** or **Spike** using 759 market prices from the World Food Programme (WFP). For the
final term we collected **42,191 prices from four online shops** (Chaldal, Shwapno, Prince Bazar and
Arogga), cleaned them to 40,848 rows, made 10 charts, trained **8 models**, and added a fifth tab,
**Online Shops**, that checks any online price against a fair price with the same three words.

## 2. Who did which part of Final.md

| Final.md part | Siam | Roshni | Maria |
|------------|-------|-------|-------|
| 1.1 Problem definition | | | Problem, 5 objectives, questions Q1-Q7 |
| 1.2 Data collection | | Loading code (`online_data.py`) | Sources, licences, dates (`data/README.md`) |
| 1.3 Data understanding | | Types, blanks, statistics | |
| 1.4 EDA | | Shops, staples vs markets, pack sizes, correlations | |
| 1.5 Cleaning | | `clean()` and its helpers | |
| 1.6 Visualization | | All 10 charts (`figures/`) | |
| 1.7 Modeling | Models 1, 2, 4 and the price check | Models 5, 6, 7 (trap classifier) | Models 3 and 8 |
| 1.8 Interpretation | | | Findings, limitations, link to the mid-term |
| App extension | Online Shops tab, product photos | | |
| Code quality, reproducibility | App and model tests, Docker, report build | Data tests | |
| Report (max 7 pages) | §6.1, §9, §10 and building it | §3-§5, §6.2 | §1, §2, §6.3, §7, §8 |
| Presentation (Final.md §3) | Points 5 (his models) and 7 (demo) | Points 1, 3, 4 and 5 (her models) | Points 2, 6 and 5 (her models) |

### 2.1 Siam Hossain: the fair price, the app tab and the tooling

| Work | File | Where |
|------------|------------|------------|
| Inputs for the price models | `online_analysis.py` | `model_table()` 246-256 |
| Models 1, 2 and 4 (Ridge, k-NN, average) | `online_analysis.py` | `make_price_model()` 264-274, `make_neighbours_model()` 292-300, `PriceModel` 303-320 |
| Testing them on unseen products | `online_analysis.py` | `evaluate_models()` 346-376, `cross_validate()` 390-406 |
| Price check: fair price, z-score, Normal / Watch / Spike | `online_analysis.py` | `robust_spread()` 409-412, `price_level()` 415-421, `price_check()` 424-433 |
| Logic of the Online Shops tab | `online_manager.py` | `OnlinePrices` 22-142: `search()`, `train_model()`, `check_price()` |
| The Online Shops tab itself | `gui.py` | `OnlineTab` 652-910 |
| Product photos (download and cache) | `online_photos.py` | `fetch_photo()` 90-110, `download_all()` 134-167 |
| Tests | `tests/` | `test_gui.py`, `test_online_photos.py`, model tests in `test_online_analysis.py` |
| Run in a browser, build the report | `Dockerfile`, `docker/`, `Submission/build_final_report.py` | whole files |
| Notebook | `final_term_analysis.ipynb` | §7.1 (fair price), §7.4 (all models) |

### 2.2 Sumaiya Akter Roshni: the data, the EDA and the trap classifier

| Work | File | Where |
|------------|------------|------------|
| Load the four shop files | `online_data.py` | `STORE_FILES` 12-17, `load_raw()` 328-339 |
| Cleaning: duplicates, typo, units, sizes, categories, outliers | `online_data.py` | `clean()` 363-435, `parse_size()` 257-284, `pack_size()` 287-295, `find_category()` 298-303, `product_key()` 315-325, `robust_outliers()` 342-349, `unlikely_unit_price()` 352-360 |
| Data understanding | `online_analysis.py` | `dataset_overview()` 56-70, `store_summary()` 73-85, `category_summary()` 88-98 |
| EDA: staples vs markets, same product in two shops, pack sizes, correlations | `online_analysis.py` | `load_wfp()` 103-106 to `numeric_correlations()` 231-241 |
| The 10 charts | `online_analysis.py` | `plot_category_heatmap()` 612-620 to `plot_trap_models()` 789-815, saved by `save()` 605-609 |
| Models 5, 6, 7 (bigger-pack trap) | `online_analysis.py` | `pack_trap_table()` 438-459, `make_trap_models()` 462-481, `evaluate_trap_models()` 499-544 |
| Tests | `tests/` | `test_online_data.py`, EDA and trap tests in `test_online_analysis.py` |
| Notebook | `final_term_analysis.ipynb` | §2 (code) to §6, §7.3 |

### 2.3 Maria Linda Gomes: the questions, the sources and the meaning

| Work | File | Where |
|------------|------------|------------|
| Problem, 5 objectives, analytical questions Q1-Q7 | notebook, report | notebook §1, report §1 |
| Data sources: names, links, dates, licences, columns | `data/README.md` | whole file; notebook §2 text; report §2 |
| Model 3 (random forest regressor) | `online_analysis.py` | `make_forest_model()` 277-289 |
| Model 8 (k-means on product names) | `online_analysis.py` | `cluster_names()` 549-595 |
| Findings, limitations, link to the mid-term | notebook, report | notebook §7.2 and §8, report §7 and §8 |

## 3. How the code is organised

The app is still one Tkinter program, started by `python main.py`. The final term added four modules
beside the ten mid-term files, plus a notebook. **All the logic is in the modules**; the notebook, the
app and the tests only call them, so there is one copy of every rule.

```text
Shasroi_Bazar/
  main.py                 starts the app
  gui.py                  the window: 4 mid-term tabs + the Online Shops tab (OnlineTab)
  manager.py              BazarManager: every mid-term button goes through it
  analytics.py            NumPy statistics, Normal / Watch / Spike for market prices
  models.py, validators.py, file_handler.py, config.py, theme.py, prepare_dataset.py
  online_data.py          load and clean the shop files          (Roshni)
  online_analysis.py      EDA, 10 charts, all 8 models            (Roshni, Siam, Maria)
  online_manager.py       logic of the Online Shops tab           (Siam)
  online_photos.py        product photos                          (Siam)
  final_term_analysis.ipynb   the 8 workflow steps, top to bottom
  tests/                  101 unit tests
  data/online/raw/        4 raw shop files (42,191 rows)
  data/online/products_clean.csv   processed data (40,848 rows)
  figures/                the 10 charts
```

**How the data flows.**

```text
data/online/raw/*.csv -> online_data.clean() -> data/online/products_clean.csv

products_clean.csv -> online_analysis.run_all() -> figures/ (10 charts)
                                                -> models 1-7 and their scores
                                                -> price_check.csv
                                                -> staples_online_vs_market.csv

products_clean.csv -> online_manager.OnlinePrices -> gui.OnlineTab
                      (search, staples vs markets, price check, photos)
```

`run_all()` (820-853) is the one function that runs the whole analysis. The notebook calls it in
§6 and `python online_analysis.py` calls it from the terminal, so both give the same charts and scores.

## 4. How a model is trained here

Every model follows the same three ideas.

1. **The question.** The price models predict the *log* of the price, because prices are very
   right-skewed (skewness above 100), and the log price is close to bell-shaped. The trap models
   answer yes or no. k-means has no answer to learn.
2. **The inputs.** `model_table()` (246-256) turns each product into the same seven inputs:
   the name, the shop, the category, the unit, the log of the pack size, whether a size was found, and
   whether it is an offer. A scikit-learn `Pipeline` first turns the text and groups into numbers
   (TF-IDF for the name, one-hot for shop, category and unit), then trains the model.
3. **A fair test.** A model is always tested on products it never saw. The split is by product
   **name** (`GroupShuffleSplit`, `GroupKFold`), so the same product in another size or shop cannot be
   in both the training and the test rows. A fixed random seed (42, `config.py` line 45)
   makes every score repeat. No model file is saved: each run trains again in a few seconds.

## 5. Siam's models (1, 2 and 4): the fair price

The code in sections 5 to 7 is shortened to the key lines; `...` marks arguments left out.

**Model 1, Ridge regression.** It learns one weight for every word and every 3-5 letter piece of a
product name, plus the shop, category and pack size, and adds them up to a log price. Ridge keeps the
weights small, so rare words cannot take over. Score on unseen products: **R² 0.64**.

```python
# online_analysis.py 264-274
def make_price_model(use_characters=True, alpha=1.0):
    # words (and word pairs) of the name
    text = [("words", TfidfVectorizer(ngram_range=(1, 2), min_df=2, ...), "name")]
    if use_characters:   # 3-5 letter pieces catch "Soyabean" / "Soybean"
        text.append(("letters",
                     TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), ...), "name"))
    features = ColumnTransformer(text + [
        ("groups", OneHotEncoder(handle_unknown="ignore"), ["store", "category", "unit"]),
        ("numbers", "passthrough", ["log_quantity", "has_size", "is_promo"])])
    return make_pipeline(features, Ridge(alpha=alpha))
```

**Model 2, k-nearest neighbours (k = 5).** It finds the 5 products whose names look most alike
(cosine similarity of letter pieces, plus the same unit) and takes their price **per unit**, weighted by how close they
are. It learns `log price - log size`, so a 5 kg pack gets about five times the price of a 1 kg pack.
Score: **R² 0.59**, with the smallest typical error of the single models (32%). Code: `make_neighbours_model()`
(292-300).

**Model 4, the average of Ridge and k-NN (used in the app).** The two models make different mistakes,
so their average is better than either: **R² 0.66**, and 0.661 ± 0.006 over 5 folds.

```python
# online_analysis.py 303-320
class PriceModel:
    def fit(self, table, log_price):
        self.ridge.fit(table, log_price)                   # model 1: log price
        per_unit = log_price - table["log_quantity"].to_numpy()
        self.neighbours.fit(table, per_unit)               # model 2: log price per unit
        return self

    def predict(self, table):
        ridge = self.ridge.predict(table)
        neighbours = self.predict_neighbours(table)        # per unit, times the size
        return (ridge + neighbours) / 2                    # model 4: the average
```

**Where these models are trained.**

* `evaluate_models()` (346-376) keeps 20% of the product names apart, trains models 1, 2, 3
  and 4 on the other 80% with `model.fit(train_table, target[train_rows])`, and scores them
  on the 20%.
* `cross_validate()` (390-406) trains model 4 five times (`GroupKFold`). Each product gets
  a guess from a model that never saw it; those guesses become its **fair price**.
* In the app, `OnlinePrices.train_model()` (`online_manager.py` 99-111) trains
  model 4 on all 40,665 products that are not outliers, the first time the user presses *Check price*.

**The price check.** `price_check()` (424-433) compares each price with its fair price:
`z = (log price - log fair price) / spread`, where the spread is `1.4826 x MAD` (`robust_spread()`),
which long tails cannot inflate. `price_level()` then gives the mid-term words: **Watch** from z = 1
(about 60% above fair) and **Spike** from z = 2 (about 2.5 times the fair price).

## 6. Roshni's models (5, 6 and 7): the bigger-pack trap

**The label.** `pack_trap_table()` (438-459) takes the 2,163 products sold in two or more
sizes and sets `is_trap = 1` when the **biggest pack costs more per unit** than the smallest (305
products, 14%). The inputs are things a shopper can see: shop, category, unit, how much bigger the big
pack is, the small pack's size, how dear the small pack is for its category, the number of sizes, and
offers. Because only 14% are traps, every model uses `class_weight="balanced"`.

```python
# online_analysis.py 462-481
def make_trap_models():
    return {
        TRAP_BASELINE: make_pipeline(
            inputs(False), DummyClassifier(strategy="most_frequent")),
        "Logistic regression": make_pipeline(                          # model 5
            inputs(True), LogisticRegression(class_weight="balanced", max_iter=2000)),
        "Decision tree (depth 4)": make_pipeline(                      # model 6
            inputs(False), DecisionTreeClassifier(
                max_depth=4, min_samples_leaf=20, class_weight="balanced", ...)),
        "Random forest (300 trees)": make_pipeline(                    # model 7
            inputs(False), RandomForestClassifier(
                n_estimators=300, min_samples_leaf=5, class_weight="balanced", ...)),
    }
```

* **Model 5, logistic regression**, turns a weighted sum of the inputs into a probability of a trap.
  ROC-AUC **0.66**.
* **Model 6, decision tree (depth 4)**, asks at most four yes/no questions, so its rules can be read
  in the notebook. ROC-AUC **0.63**.
* **Model 7, random forest (300 trees)**, lets 300 different trees vote. It is the best: ROC-AUC
  **0.72**, and its warnings are right 30% of the time, twice the 14% of a random guess.

**Where they are trained.** `evaluate_trap_models()` (499-544) splits the products
into 5 folds with `StratifiedGroupKFold` (the same share of traps in every fold, one product name in
one fold only). For each model and each fold it runs `model.fit(...)` on four folds and
`predict_proba(...)` on the fifth, then scores the guesses with ROC-AUC, recall and precision. At the
end it trains the tree and the forest once more on all products, to print the tree's rules and the
forest's most useful inputs (chart `fig10`).

## 7. Maria's models (3 and 8): a check on the others

**Model 3, random forest regressor.** It predicts the log price like model 1, but 150 decision trees
need dense numbers, so the name's words are first squeezed into 100 numbers with SVD. Score:
**R² 0.49**, worse than Ridge, because squeezing 100,000+ name words into 100 numbers loses brand and
size detail. So it is **not used** in the app; it shows that the simpler model fits this data better.

```python
# online_analysis.py 277-289
def make_forest_model(components=100, trees=150):
    features = ColumnTransformer([
        # name words squeezed into 100 numbers
        ("words", make_pipeline(TfidfVectorizer(...),
                                TruncatedSVD(components, ...)), "name"),
        ("groups", OneHotEncoder(handle_unknown="ignore", sparse_output=False),
         ["store", "category", "unit"]),
        ("numbers", "passthrough", ["log_quantity", "has_size", "is_promo"]),
    ], sparse_threshold=0)
    return make_pipeline(features, RandomForestRegressor(
        n_estimators=trees, min_samples_leaf=2, ...))
```

It is trained in `evaluate_models()` with
`forest = make_forest_model(...).fit(train_table, target[train_rows])` and tested on the same 20% of
names as models 1, 2 and 4.

**Model 8, k-means (k = 16).** It gets **no answers**: it groups the 19,177 grocery names by their
words. `cluster_names()` (549-595) turns the names into TF-IDF vectors, reduces them to 100
numbers with SVD, tries k = 8 to 56 groups, scores each with the silhouette, and keeps k = 16 (one
group per category). The groups match our categories only weakly (silhouette 0.10, adjusted Rand index
0.01, purity 41%), so product names have no small set of natural groups. It was still useful as a
**check**: it showed ice creams being put under personal care because of the word "cream", and that
rule was fixed. It runs in notebook §7.2, not in `run_all()`.

## 8. Where every model is trained (summary)

| Model | Owner | Built by | Trained in | Data and test | Score |
|--------|----|----------|-----------|-------|-----|
| 1 Ridge | Siam | `make_price_model()` | `evaluate_models()` | 80% / 20% of names | R² 0.64 |
| 2 k-NN | Siam | `make_neighbours_model()` | `PriceModel.fit()` in `evaluate_models()` | same | R² 0.59 |
| 4 Ridge + k-NN | Siam | `PriceModel` | `evaluate_models()`, `cross_validate()`, app `train_model()` | 80/20, then 5 folds | R² 0.66 |
| 5 Logistic regression | Roshni | `make_trap_models()` | `evaluate_trap_models()` | 5 folds | AUC 0.66 |
| 6 Decision tree | Roshni | `make_trap_models()` | `evaluate_trap_models()` | 5 folds | AUC 0.63 |
| 7 Random forest | Roshni | `make_trap_models()` | `evaluate_trap_models()` | 5 folds | AUC 0.72 |
| 3 Random forest regressor | Maria | `make_forest_model()` | `evaluate_models()` | 80% / 20% of names | R² 0.49 |
| 8 k-means | Maria | `cluster_names()` | `cluster_names()` (notebook §7.2) | 19,177 grocery names | silhouette 0.10 |

Baselines for comparison: the median price of the same shop and category gives R² 0.11, and
"always no trap" gives ROC-AUC 0.50.

## 9. How to run it

```text
cd Shasroi_Bazar
pip install -r requirements.txt
python online_data.py                        # raw files -> products_clean.csv
python online_analysis.py                    # 10 charts + models 1-7 (run_all)
jupyter notebook final_term_analysis.ipynb   # all 8 steps, models 1-8 (about 1 minute)
python -m unittest discover -s tests -t .    # 101 tests
python main.py                               # the app; the Online Shops tab is the 5th tab
```
