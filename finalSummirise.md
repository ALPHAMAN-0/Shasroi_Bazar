# Final summary: what was done for the final-term project

**Date:** 19 December 2026 · **Project:** Shasroi Bazar (CSC 4162 Programming in Python)

This file explains, in simple words, **everything that was changed or created** to finish the
final-term project described in [Final.md](Final.md), **how every part works (each flow)**, and
**all 8 machine-learning models** that are trained. Read it from top to bottom once, and you will
be able to explain the whole project in the presentation.

---

## Contents

1. [The short version](#1-the-short-version)
2. [What was changed or created (file by file)](#2-what-was-changed-or-created-file-by-file)
3. [The big picture: one flow from raw data to the app](#3-the-big-picture-one-flow-from-raw-data-to-the-app)
4. [Each flow, step by step](#4-each-flow-step-by-step)
5. [The 8 models, explained simply](#5-the-8-models-explained-simply)
6. [How to read the scores](#6-how-to-read-the-scores)
7. [How to run everything](#7-how-to-run-everything)
8. [Final.md checklist: what is done and what is left](#8-finalmd-checklist-what-is-done-and-what-is-left)
9. [Questions the teacher may ask (with short answers)](#9-questions-the-teacher-may-ask-with-short-answers)
10. [Last check: every point of the course PDF](#10-last-check-every-point-of-the-course-pdf)

---

## 1. The short version

**Before today:** the data work, the cleaning, the charts, 2 model families (a fair-price model and
k-means clustering) and the new Online Shops tab were already done. The **final report** and the
**final presentation** were missing.

**Today:**

| # | What | Where |
|---|------|-------|
| 1 | Added a **random forest regressor** to the fair-price comparison (it was worse, so it is not used, which is a useful finding) | `Shasroi_Bazar/online_analysis.py` |
| 2 | Added a **new question Q7 and a new classifier task**: "is the bigger pack a trap?", with 3 new models: **logistic regression, decision tree, random forest classifier** | `Shasroi_Bazar/online_analysis.py` |
| 3 | Added a new chart for the classifier | `Shasroi_Bazar/figures/fig10_pack_trap_classifier.png` |
| 4 | Added 4 new unit tests for the new models | `Shasroi_Bazar/tests/test_online_analysis.py` |
| 5 | Updated the notebook (new Q7, new section 7.3, a table of all models in 7.4, new answers in §8) and ran it again from top to bottom | `Shasroi_Bazar/final_term_analysis.ipynb` |
| 6 | Wrote the **final report** (6 pages, the limit is 7) as Word and PDF | `Submission/Shasroi_Bazar_Final_Term_Report.pdf` / `.docx` / `.md` |
| 7 | Added a one-command report builder | `Submission/build_final_report.py`, `Submission/report_template.docx` |
| 8 | Made the **final presentation** with speaker notes | `Submission/Shasroi_Bazar_Final_Term_Presentation.pptx` |
| 9 | Updated the project documentation (arc42, C4, ADRs, RTM) with the `/documentation` skill | `docs/` |
| 10 | Updated the app README and Final.md status | `Shasroi_Bazar/README.md`, `Final.md` |
| 11 | Last check against the course PDF: the GitHub front page now shows the final term, a new file lists every dataset with its source, and the report gives the WFP link and the right raw column count (see [§10](#10-last-check-every-point-of-the-course-pdf)) | `README.md`, `Shasroi_Bazar/data/README.md`, report, notebook §2 |

**Now the project trains 8 models** (the request was at least 4):

| # | Model | Task |
|---|-------|------|
| 1 | Ridge regression | fair price |
| 2 | k-nearest neighbours | fair price |
| 3 | Random forest regressor (new) | fair price (comparison) |
| 4 | Ridge + k-NN average (the final model, used in the app) | fair price |
| 5 | Logistic regression (new) | bigger-pack trap |
| 6 | Decision tree (new) | bigger-pack trap |
| 7 | Random forest classifier (new) | bigger-pack trap |
| 8 | k-means clustering | product groups |

**Checked:** all 84 tests pass (4 of them are new, for the new models); the 5 window tests pass when each one runs on its own (see §8). The data files came out exactly the same after
re-running everything, so the old results still hold. Two reviewer agents (an ML reviewer and a
Python reviewer) checked the new code; they found nothing that had to be fixed, and their
suggestions were applied.

---

## 2. What was changed or created (file by file)

### `Shasroi_Bazar/online_analysis.py` (the analysis and all models)

| Change | Why |
|--------|-----|
| New function `make_forest_model()` | Builds the random forest regressor. Trees can't use 100,000+ word columns well, so the words are first squeezed into 100 numbers (truncated SVD). |
| `evaluate_models()` now compares **6** approaches instead of 5 | The random forest is tested on the same held-out products as the other models, so the comparison is fair. |
| `pack_size_savings()` returns 4 extra columns (`base_name`, `sizes`, `small_promo`, `large_promo`) | The new classifier needs them. The old columns did not change. |
| New function `pack_trap_table()` | Makes one row per product sold in 2+ sizes, with the inputs and the answer (`is_trap`). |
| New function `make_trap_models()` | Builds the baseline and the 3 classifiers. |
| New function `evaluate_trap_models()` | Tests each classifier with 5-fold cross-validation and computes the scores, the decision-tree rules and the random forest's most useful inputs. |
| New helpers `input_names()`, `grouped_importance()` | Turn the model's internal column names into readable ones for the chart and the rules. |
| New chart function `plot_trap_models()` | Makes `fig10_pack_trap_classifier.png`. |
| `plot_model_results()` colours | Now works for any number of models (it had a fixed list of 5 colours). |
| `run_all()` and `main()` | Now also run the trap classifier and print its scores. |

### `Shasroi_Bazar/tests/test_online_analysis.py` (tests)

Four new tests:

1. The random forest regressor trains and gives a sensible prediction for every row.
2. The trap label is correct (1 exactly when the big pack costs more per unit).
3. The trap table has every input the models need, with no missing values.
4. On made-up data with a clear pattern, the classifiers beat the baseline, the baseline's
   ROC-AUC is exactly 0.5, and the most important input is the size ratio (the real pattern).

### `Shasroi_Bazar/final_term_analysis.ipynb` (the notebook)

- §1: objective 5 and question **Q7** added.
- §7.1: the random forest is in the list of models and in the results text.
- **§7.3 (new):** the bigger-pack trap classifier: method, results, checks and meaning.
- **§7.4 (new):** a table of all 8 models (what, how tested, result, used for what).
- §8: answer to Q7 and a new limitation.
- Re-run from top to bottom: every output and chart is fresh.

### `Submission/` (what you hand in)

| File | What it is |
|------|------------|
| `Shasroi_Bazar_Final_Term_Report.pdf` | **The final report to submit** (6 A4 pages) |
| `Shasroi_Bazar_Contribution_Guide.pdf` | 6 pages: the work split, the files each member owns, the code structure, and each member's models with their training code (`.md` source and `.docx` too) |
| `Shasroi_Bazar_Final_md_Coverage_Map.pptx` | 21 slides: where each Final.md topic is covered (file, code lines, dataset), the group members, and where each model is trained |
| `Shasroi_Bazar_Final_Term_Report.docx` | The same report in Word, if you want to edit it |
| `Shasroi_Bazar_Final_Term_Report.md` | The source text of the report (edit this, then rebuild) |
| `build_final_report.py` | Rebuilds the Word and PDF files and checks the 7-page limit |
| `report_template.docx` | Fonts, sizes and spacing used by the builder |
| `Shasroi_Bazar_Final_Term_Presentation.pptx` | **The final presentation**: 15 slides in the mid-term deck's style, with speaker notes on every slide (open the notes view in PowerPoint) |

The mid-term files in `Submission/` were not touched.

**The 15 slides, in order:** title · from the mid-term app to online products · problem and Q1-Q7 ·
the two datasets · the 8 workflow steps and the cleaning numbers · staples online vs market (fig04) ·
the same product in two shops (fig06) · bigger packs (fig07) · the fair-price model (fig09) ·
Normal / Watch / Spike in the app · the new trap classifier (fig10) · k-means · the table of
all 8 models · findings and limitations · live demo plan and "Thank you".

**Demo on the day (last slide):** run `python main.py`, open the Online Shops tab, search for a
product, show the staples next to the market prices, then check a price, for example
"Teer Sugar 1kg", Chaldal, Tk 300, which shows **Spike**.

### Other files

- `Shasroi_Bazar/README.md`: describes the 8 models and the new finding.
- `Final.md`: status table and checklist updated.
- `docs/` (updated with the `/documentation` skill, by the ECC doc-updater agent):
  - **arc42** (all 12 sections) and the **C4 diagrams** now show the online data pipeline, the
    analysis and models, the notebook and the Online Shops tab.
  - **6 new decision records (ADRs 0008-0013):** use pandas + scikit-learn + Matplotlib/Seaborn,
    keep the raw files unchanged and write one clean CSV, flag outliers instead of dropping them,
    fair price = average of Ridge and k-NN, reuse Normal / Watch / Spike with a robust z-score, and
    judge the trap classifier with ROC-AUC and grouped folds (not accuracy).
  - **Requirements matrix:** 18 new final-term rows (FR-21 to FR-32, NFR-09 to NFR-14). 46
    requirements in total, 33 of them with an automated test.
  - The documentation checker says **PASS, 0 warnings** (15 diagrams, no secrets found).
  - Gaps it lists: the charts and the notebook have no automated test, the Online Shops tab
    talks to `OnlinePrices` directly instead of through `BazarManager`, and the raw shop files
    have no licence (they are used for this course only).

---

## 3. The big picture: one flow from raw data to the app

```mermaid
flowchart TD
    A["4 raw CSV files<br/>42,191 online prices<br/>(Chaldal, Shwapno, Prince Bazar, Arogga)"] --> B["online_data.py<br/>clean the data"]
    W["WFP market prices<br/>759 rows (mid-term data)"] --> C
    B --> P["products_clean.csv<br/>40,848 rows"]
    P --> C["online_analysis.py<br/>tables + 10 charts"]
    C --> M1["Fair-price models<br/>Ridge, k-NN, random forest,<br/>Ridge + k-NN average"]
    C --> M2["Bigger-pack trap models<br/>logistic regression, decision tree,<br/>random forest classifier"]
    C --> M3["k-means clustering"]
    M1 --> PC["price_check.csv<br/>fair price + Normal / Watch / Spike"]
    P --> APP["The app: Online Shops tab<br/>(online_manager.py + gui.py)"]
    M1 --> APP
    C --> NB["final_term_analysis.ipynb<br/>the 8-step workflow with all outputs"]
    NB --> R["Final report (PDF) and slides"]
```

In one sentence: **raw shop prices are cleaned, explored and charted, 8 models learn from them,
and the results go into the app (the Online Shops tab), the notebook, the report and the slides.**

The notebook, the app and the tests all use the **same three Python files** (`online_data.py`,
`online_analysis.py`, `online_manager.py`). So there is only one copy of every calculation.

---

## 4. Each flow, step by step

### Flow 1: cleaning the data (`online_data.py`)

```mermaid
flowchart LR
    A[Read 4 CSV files as text] --> B[Tidy the text]
    B --> C[Check missing and non-numeric prices]
    C --> D[Read pack size from the name]
    D --> E[Drop exact duplicates]
    E --> F[Drop the price typo]
    F --> G[Add new columns]
    G --> H[Flag outliers]
    H --> I[Save products_clean.csv]
```

1. **Read** every file as text first, so nothing is lost before it is checked.
2. **Tidy text:** same spaces, same quote marks, same letter forms.
3. **Missing values:** checked. There are none in name or price. 17,601 rows (mostly medicines)
   have no pack size. They are kept, and the model is told `has_size = 0`.
4. **Pack size:** one pattern reads every way of writing a unit (`gm`, `g`, `GM`, `gr`, `Ltr`,
   `liter`...) and turns it into kg, litre or piece. Chaldal's size comes from the picture's file name.
5. **Duplicates:** 1,342 rows that repeat exactly (same shop, name, size **and** price) are dropped.
   Rows with the same name but a **different** price are **kept on purpose** (for example Prince
   Bazar's two branches). They are counted in a `name_repeats` column.
6. **Price typo:** an exercise book at Tk 800,000 is dropped (above the app's own limit of Tk 100,000).
7. **New columns:** price per kg / litre / piece, 16 categories (keyword rules), which of the app's
   10 staples it is, an offer flag, and a product key to match the same product across shops.
8. **Outliers:** 183 prices far from their category (more than 3.5 robust z-scores) are
   **flagged, not dropped**. They stay in the file but are left out of comparisons and models.
9. **Save** the result: `data/online/products_clean.csv` (40,848 rows).

### Flow 2: exploring and charting (`online_analysis.py`)

For each question, a function makes a table and a chart (saved in `figures/`):

| Question | What is computed | Chart |
|----------|------------------|-------|
| Q1 What do shops sell? | products and prices per shop and category | fig01, fig02, fig03 |
| Q2 Staples online vs market? | median online price per staple next to the WFP price | fig04, fig05 |
| Q3 Same product, two shops? | products matched by name + size, who is cheaper | fig06 |
| Q4 Do bigger packs save? | smallest vs biggest pack of the same product | fig07 |
| Relationships | Spearman correlations between numbers | fig08 |
| Q5 Fair-price model | model errors, actual vs predicted | fig09 |
| Q7 Bigger-pack trap | ROC curves, confusion matrix, useful inputs | fig10 |

### Flow 3: training the fair-price model (Q5)

```mermaid
flowchart LR
    A[Clean products, no outliers] --> B[Target: log of price]
    B --> C[Split by product NAME: 80% train, 20% test]
    C --> D[Train 5 approaches on the 80%]
    D --> E[Score them on the 20% they never saw]
    E --> F[Pick the best: Ridge + k-NN average]
    F --> G[Check again: 5-fold GroupKFold]
```

- **Why the log of the price?** Prices go from Tk 0.19 to Tk 221,000. The log makes this spread
  even, so big prices don't take over the model.
- **Why split by product name?** The same product in another size or shop is almost a copy. If one
  copy is in training and the other in testing, the test is too easy. Splitting by name stops this.
- **Inputs:** the name (as word and letter pieces, using TF-IDF), shop, category, unit, pack size,
  and whether there is an offer.

### Flow 4: checking a price in the app (what a user does)

```mermaid
sequenceDiagram
    actor U as User
    participant T as Online Shops tab (gui.py)
    participant O as OnlinePrices (online_manager.py)
    participant M as Fair-price model
    U->>T: types product name, shop and price
    T->>O: check_price(name, shop, price)
    O->>O: check the input (empty, unknown shop, not a number)
    O->>M: what is a fair price for this product?
    M-->>O: fair price
    O->>O: z = how far above fair (robust spread)
    O-->>T: fair price, z and the word Normal / Watch / Spike
    T-->>U: shows the result
```

The words are the same as in the mid-term app: **Watch** from z = 1 (about 60% above the fair
price) and **Spike** from z = 2 (about 2.5 times the fair price).

### Flow 4b: seeing a product's photo (added 19 Dec 2026)

Every online product has a photo in the source repository (BD_Products_CSV, about 2.2 GB for
the four shops). The photos are **not** copied into the project: the app gets a photo only
when it is needed.

```mermaid
flowchart LR
    A[User clicks a product<br/>in the Online Shops tab] --> B{Photo already in<br/>data/online/images/?}
    B -- yes --> D[Show the photo]
    B -- no --> C[Download it once from<br/>BD_Products_CSV, in the background]
    C -- worked --> E[Check it is a real picture,<br/>save it] --> D
    C -- no internet --> F[Show: check the internet connection]
```

- The code is in `online_photos.py` (find, download, check and shrink a photo) and in the
  photo box of the Online Shops tab (`gui.py`). Pillow opens the `.webp` files.
- The download runs in a helper thread, so the window never freezes. Only the main thread
  touches the window (Tkinter is not thread-safe).
- `python online_photos.py Chaldal` downloads a whole shop in advance (3,374 photos, 130 MB),
  so the demo needs no internet. All Chaldal photos are already downloaded on this laptop.
- The photo folder is in `.gitignore`: the photos belong to the shops.
- One Chaldal photo is 193 megapixels; Pillow refuses it on purpose (protection against giant
  images), so the app says "The photo is too large to show" for that product.

### Flow 5: training the bigger-pack trap classifier (Q7, new)

```mermaid
flowchart LR
    A[Products sold in 2+ sizes: 2,163] --> B[Answer: is the big pack dearer per unit? 14% yes]
    B --> C[Inputs a shopper can see]
    C --> D[5 folds, same share of traps in each, same name kept in one fold]
    D --> E[Train on 4 folds, test on the 5th, 5 times]
    E --> F[Score: ROC-AUC, traps found, warnings correct]
```

Inputs: shop, category, unit, how much bigger the big pack is, the small pack's size, how dear the
small pack is compared with its category, how many sizes are on sale, and offers in the names.

### Flow 6: grouping product names (k-means, Q6)

Names → numbers (TF-IDF of words) → squeezed to 100 numbers (SVD) → k-means makes groups → the
groups are compared with our categories. The groups were weak, but this found a wrong category
rule ("cream" in *ice cream* was matched as skin cream), which was then fixed.

### Flow 7: building the report

```mermaid
flowchart LR
    A[Shasroi_Bazar_Final_Term_Report.md] --> B[pandoc + report_template.docx]
    B --> C[.docx, page set to A4 with page numbers]
    C --> D[LibreOffice]
    D --> E[.pdf, checked: 7 pages or fewer]
```

To change the report: edit the `.md` file, then run `python build_final_report.py` in `Submission/`.

---

## 5. The 8 models, explained simply

Every model is compared with a **baseline** (a simple "no-brain" guess). A model is only useful
if it clearly beats the baseline.

### Fair-price models (regression: the answer is a number, the price)

Baseline: "the price is the median price of the same shop and category". R² 0.11, typical error 68%.

**Model 1: Ridge regression.**
*Idea:* it gives every word and letter piece of the name a weight (+ makes the price higher,
− lower), adds them up, and that is the guess. "Ridge" keeps the weights small, so it does not
over-learn rare words.
*Result:* R² 0.64, typical error 38%. Good overall, rarely far off.

**Model 2: k-nearest neighbours (k-NN, k = 5).**
*Idea:* "tell me your 5 most similar products and I'll tell you your price". It finds the 5
products whose names look most alike (same unit), and averages their price per kg / litre /
piece, then multiplies by the pack size.
*Result:* R² 0.59, typical error 32%. Very good for products sold in many sizes.

**Model 3: random forest regressor (new).**
*Idea:* 150 decision trees, each asks yes/no questions ("is it from Arogga? is the pack bigger
than 1 kg?") and gives a price. The forest averages all the trees.
*Result:* R² 0.49, typical error 47%. **Worse** than Ridge. Trees need a few clear columns, and
squeezing 100,000+ name words into 100 numbers loses the brand and size details. So it is **not
used**. This is still useful: it shows we tested a different kind of model and chose by evidence.

**Model 4: Ridge + k-NN average (the final model).**
*Idea:* take both guesses and average them. Ridge is steady, k-NN is sharp on similar products,
and together they cancel some of each other's mistakes.
*Result:* **R² 0.66, typical error 32%**. Cross-validation (5 different splits): **R² 0.661 ± 0.006**,
so the result is stable. **This model is used in the app's price check.**

### Bigger-pack trap models (classification: the answer is yes/no)

Baseline: "always say no trap". It is 86% "accurate", but it finds **zero** traps. That is why
accuracy is the wrong score here.

**Model 5: logistic regression (new).**
*Idea:* like Ridge, it weighs every input, but turns the sum into a probability between 0 and 1
("62% chance this is a trap").
*Result:* ROC-AUC 0.66. Finds 61% of traps, but many false alarms (only 20% of its warnings are right).

**Model 6: decision tree, depth 4 (new).**
*Idea:* a flow chart of at most 4 yes/no questions. Easy to read and explain.
*Result:* ROC-AUC 0.63. Weakest, but its rules are readable, for example: *if the big pack is
more than about 5 times the small one, it is less often a trap* (9% instead of about 15%).

**Model 7: random forest classifier, 300 trees (new).**
*Idea:* 300 different trees vote. The share of "trap" votes is the probability.
*Result:* **ROC-AUC 0.72 (best)**, 0.67 to 0.77 across the 5 folds. Finds half the traps, and 30%
of its warnings are right, which is about twice the 14% a random guess gives.
Its most useful inputs: how cheap the small pack already is for its category, the category, how
much bigger the big pack is, and the small pack's size.

**What we learned:** traps can be predicted better than guessing, but not reliably. So the advice
to shoppers stays simple: **always look at the price per unit** (the Online Shops tab shows it).

### Grouping model (unsupervised: no answer is given)

**Model 8: k-means clustering (k = 16).**
*Idea:* put products with similar name words in the same group, without telling it the categories.
*Result:* silhouette 0.10 (weak groups) and ARI 0.01 (groups don't match our categories). Product
names don't form clean natural groups. **Used as a check**: it found one wrong category rule.

### All models in one table

| # | Model | Kind | Tested with | Result | Used for |
|---|-------|------|-------------|--------|----------|
| 1 | Ridge regression | regression | 20% of names held out | R² 0.64 | half of final model |
| 2 | k-NN (k = 5) | regression | same | R² 0.59 | half of final model |
| 3 | Random forest regressor | regression | same | R² 0.49 | comparison only |
| 4 | Ridge + k-NN average | regression (ensemble) | same + 5-fold GroupKFold | **R² 0.66** (CV 0.661 ± 0.006) | **app price check** |
| 5 | Logistic regression | classification | 5-fold StratifiedGroupKFold | ROC-AUC 0.66 | comparison |
| 6 | Decision tree | classification | same | ROC-AUC 0.63 | readable rules |
| 7 | Random forest classifier | classification | same | **ROC-AUC 0.72** | best trap model |
| 8 | k-means | clustering | silhouette, ARI, purity | silhouette 0.10 | quality check |

---

## 6. How to read the scores

| Score | Plain meaning | Good is |
|-------|---------------|---------|
| **R²** | How much of the price differences the model explains. 0 = nothing, 1 = everything. | closer to 1 |
| **Typical error** | The middle (median) percentage the guess is off. 32% means half the guesses are within 32%. | lower |
| **Cross-validation (CV)** | Train and test 5 times on different splits, then average. Shows if a result is stable or just lucky. | small ± |
| **ROC-AUC** | Pick one trap and one normal pack at random: how often does the model rank the trap as more likely? 0.5 = coin toss, 1 = always right. | closer to 1 |
| **Traps found (recall)** | Of all real traps, how many the model caught. | higher |
| **Warnings correct (precision)** | Of all the model's "trap!" warnings, how many were real traps. | higher |
| **Silhouette** | How well separated the k-means groups are. Near 0 = groups overlap. | closer to 1 |
| **ARI** | How much the k-means groups agree with our categories. 0 = no agreement. | closer to 1 |

---

## 7. How to run everything

From the `Shasroi_Bazar/` folder:

```bash
pip install -r requirements.txt
python online_data.py        # raw files -> data/online/products_clean.csv
python online_analysis.py    # tables, 10 charts, all 8 models (about one minute)
python main.py               # the app, with the Online Shops tab
python online_photos.py Chaldal   # optional: a shop's product photos, for use without internet
```

Or open `final_term_analysis.ipynb` and choose **Run All** (about one minute).

Tests (all but the window tests):

```bash
python -m unittest tests.test_analytics tests.test_manager tests.test_models \
    tests.test_validators tests.test_online_data tests.test_online_analysis \
    tests.test_online_photos
```

All tests, with the window tests: `python -m unittest discover -s tests -t .` (118 tests).

Rebuild the report (from `Submission/`, needs pandoc and LibreOffice):

```bash
python build_final_report.py
```

All results repeat exactly, because every random step uses the same seed (42).

---

## 8. Final.md checklist: what is done and what is left

| Requirement (Final.md) | Status |
|------------------------|--------|
| Extends the mid-term app | ✅ Done (Online Shops tab, same alert words) |
| 1. Problem definition | ✅ Done (5 objectives, Q1-Q7) |
| 2. Data collection + sources | ✅ Done |
| 3. Data understanding | ✅ Done |
| 4. EDA | ✅ Done |
| 5. Cleaning | ✅ Done (processed file included) |
| 6. Visualization | ✅ Done (10 charts) |
| 7. Modelling + evaluation | ✅ Done (8 models, all tested against a baseline) |
| 8. Interpretation | ✅ Done |
| Libraries (NumPy, pandas, Matplotlib, Seaborn, scikit-learn) | ✅ Done |
| Code organised and reproducible | ✅ Done (tests pass, fixed seed) |
| Report, maximum 7 pages | ✅ Done (6 pages) |
| Presentation slides | ✅ Done (with speaker notes) |
| **Submit report + code + dataset by 19 Dec 2026** | ⏳ **You must do this** (upload the PDF, the `Shasroi_Bazar/` code and `data/`) |
| **Present on 20 Dec (Section B) / 21 Dec (Section C)** | ⏳ **You must do this**. Every member should read sections 4-6 and 9 of this file. |

**Two things to know:**

- **The window tests** (`tests/test_gui.py`) all pass, but on this Mac (Python 3.14 with Tk 9)
  run them one at a time: several Tk windows in one Python process make Python crash when it
  exits (a known Tk problem, also noted in the app README; the app itself is fine). Example:
  `python -m unittest tests.test_gui.TestWindow.test_the_records_table_shows_the_dataset`.
  The window code was not changed.
- **Everything is committed and pushed** to the `main` branch on GitHub (19 December 2026).

---

## 9. Questions the teacher may ask (with short answers)

**Q: How is this an extension of the mid-term, not a new project?**
It uses the same app, the same ten staples, the same WFP data and the same Normal / Watch / Spike
words. It adds a new data source (online shops), a Data Science workflow, and a new tab in the app.

**Q: Why did you keep rows with the same name but a different price?**
They are real, different listings (for example two branches of Prince Bazar, or medicine
strengths). Only exact repeats (same shop, name, size **and** price) were removed.

**Q: Why use log price?**
Prices are very skewed (Tk 0.19 to Tk 221,000). The log makes the spread even, so the model
learns from all products, not only the very expensive ones.

**Q: Why split by product name and not randomly?**
A random split puts the 1 kg and 2 kg packs of the same product in training and testing. The model
would just remember them and look better than it is. Splitting by name gives an honest score.

**Q: Your random forest was worse. Why show it?**
To prove we chose the final model by testing, not by guessing. Trying a different kind of model
and reporting it honestly is part of good evaluation.

**Q: The baseline classifier is 86% accurate. Why is it bad?**
Because only 14% of packs are traps. Saying "no trap" every time is 86% accurate but finds none.
That is why we use ROC-AUC and "traps found".

**Q: Is ROC-AUC 0.72 good?**
It is clearly better than guessing (0.50) and stable across folds (0.67 to 0.77), but not strong.
So we don't let the model decide alone; the app shows the price per unit so users can check.

**Q: What are the limitations?**
The online data is one snapshot (no trend over time). Online staples are often branded, unlike
WFP's coarse rice. Categories come from keyword rules. The price model's typical error (31%) is too
big to catch small overcharges. Some "traps" are really different products with similar names.

**Q: How can someone else get the same results?**
Install `requirements.txt` and run the notebook, or `online_data.py` then `online_analysis.py`.
Every random step uses seed 42, so the numbers are the same every time.

---

## 10. Last check: every point of the course PDF

Before committing, every line of `Python_FinalTerm_ProjectRequirements.pdf` (3 pages) was checked
against the project once more. This table shows where each point is covered.

| PDF section | What the PDF asks for | Where it is in our project |
|---|---|---|
| Scope | Continue and extend the mid-term project, not a new one | The same app gets a fifth tab, **Online Shops**, and reuses the ten products, the WFP prices, the alert words and the price limit (notebook §1, report §1) |
| Objective | A Data Science workflow that processes, analyses, visualises and finds insights | Notebook sections 1 to 8, one per step |
| 1.1 Problem definition | Problem, objectives, analytical questions | Notebook §1 and report §1: the problem, 5 objectives, 7 questions (Q1-Q7) |
| 1.2 Data collection | Data from the app, public datasets, APIs or other sources | 4 online shop files (collected by crawlers) and the public WFP dataset; notebook §2, report §2, **`data/README.md`** |
| 1.3 Data understanding | Structure, variables, data types, basic statistics | Notebook §3 (types, blanks, distinct values, price statistics per shop), the column overview after cleaning (§5), report §3, the column table in `data/README.md` |
| 1.4 EDA | Patterns, trends, distributions, relationships | Distributions: fig02, fig03. Trends: fig05 (WFP prices over time). Relationships: fig07 (pack size vs price per unit), fig08 (correlations). Patterns: fig01, fig04, fig06. Notebook §4 and §6 |
| 1.5 Cleaning | Missing values, duplicates, inconsistent data, other issues | `online_data.py`; the table in notebook §5 and report §4: blanks checked, 1,342 duplicates dropped, units and text made the same, one typo dropped, outliers flagged |
| 1.6 Visualization | Charts with Matplotlib, Seaborn or similar | 10 charts in `Shasroi_Bazar/figures/`, made with Matplotlib and Seaborn |
| 1.7 Modeling | Supervised or unsupervised learning, where it fits | 7 supervised models and 1 unsupervised model, each compared with a simple baseline (notebook §7, report §6) |
| 1.8 Interpretation | Findings, insights, limitations, link to the original problem | Notebook §8, report §7 (findings) and §8 (limitations) |
| 2. Libraries | NumPy, Pandas, Matplotlib, Seaborn, scikit-learn | All five are used and listed in `requirements.txt` |
| 3. Presentation | Original app and extension · problem and objectives · dataset and workflow · EDA and charts · models · findings · demo | Slides 1-2 · 3 · 4-5 · 6-8 · 9-13 · 14 · 15 (demo plan), with speaker notes |
| 3. Every member understands | Ready to answer questions | Sections 4-6 and 9 of this file |
| 4. Report and code quality | Report quality, code organisation, reproducibility | Code split into modules, 84 unit tests, fixed seed 42, "How to reproduce" in both READMEs, notebook saved with its results |
| 5. Project report | At most 7 pages: project, data source, processing, analysis, charts, findings, methodology | 6 A4 pages: §1 project, §2 sources, §3-§4 processing, §5 charts, §6 analysis, §7 findings, §8 limitations, §9 methodology, §10 where each requirement is covered |
| 5. Source code | All Python files or notebooks needed to run it | `Shasroi_Bazar/*.py`, `final_term_analysis.ipynb`, `requirements.txt` |
| 5. Dataset | The datasets, their sources clearly named, the processed dataset | Raw: `data/online/raw/` (4 files) and `data/dataset_prices.csv`. Processed: `data/online/products_clean.csv` (plus 2 result files). Sources: **`data/README.md`** |
| 6. Schedule | Submit by 19 Dec 2026, present on 20 or 21 Dec | Left for the group to do (see §8) |

**What this last check changed:**

1. **`README.md` (the GitHub front page)** still described only the mid-term (four tabs, 54
   tests, NumPy only, WFP data only). It now has a table of the final-term files, the Online
   Shops tab, a "Final-term extension" section (the 8 steps, the 8 models, the findings, how to
   reproduce), the new files in the project tree, 84 tests and the new libraries and data source.
2. **New `Shasroi_Bazar/data/README.md`**: one page next to the data that names every dataset,
   its source, licence and collection date, and explains every column of the processed file.
   The PDF asks to "clearly identify their sources", and the dataset folder is what is handed in.
3. **Report §2 and §3**: the WFP source now has its web address, and §3 now says the raw files
   have **three** columns (`name`, `price`, `image_path`). It said four before, but `store` is
   added by the code, not stored in the files. The report was rebuilt: still 5 pages.
4. **Notebook §2**: the WFP source now has a link (text only, nothing was re-run).
5. **New root `.gitignore`**: keeps secrets (`.env`, keys, credential files) and Office lock
   files out of git.
