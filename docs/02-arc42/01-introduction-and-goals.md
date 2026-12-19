# 1. Introduction and Goals

What Shasroi Bazar does, the qualities that matter most, and who cares about it. Updated on
2026-12-19 for the final-term extension.

## Requirements overview

Shasroi Bazar is a desktop app for a family or student in the Dhaka area. The Shopper writes
down what they paid for a food item at a bazar, and the app says at once whether that price is
**Normal**, worth a **Watch**, or a **Spike**. It also shows which market is cheapest and
whether a weekly shopping basket fits a budget. It was built for the CSC 4162 Programming in
Python mid-term project; the brief is `Python_Midterm_Project_Requirements_Fall_26_27.pdf` in
the repository root.

The app mixes two kinds of prices: 759 real retail prices from the World Food Programme (WFP)
for 4 markets and 10 products, January 2024 to August 2026, which are read-only; and the
Shopper's own prices, which can be added, edited and deleted. The window title and reports
call the app "BazarWatch BD".

Key features (full list in the [RTM](../05-rtm/README.md)):

| Feature | Requirement |
|---------|-------------|
| Add a price and see its alert level (Normal / Watch / Spike) right away | FR-01, FR-02 |
| Looser alert limits for perishable products (onion, potato, green chilli) | FR-03 |
| View, search, filter, edit and delete prices; WFP prices stay read-only | FR-04 to FR-08 |
| Per-product statistics with NumPy and the cheapest market over the last 365 days of data | FR-09, FR-10 |
| Set an official (TCB) reference price; list every Watch and Spike price | FR-11, FR-12 |
| Shopping basket: cost at each market, cheapest "split" plan, saving, budget status | FR-14 to FR-16 |
| Save a text report; summary cards at the top of the window | FR-13, FR-17 |
| All data saved to JSON and CSV files and loaded again at start | FR-18 |
| A script that rebuilds the WFP dataset from the raw download | FR-19 |
| (Final term) Online Shops tab: search 40,000+ online products from four shops | FR-21 |
| (Final term) Compare the ten staples online with the WFP market prices | FR-22 |
| (Final term) Check an online price against a fair price, with Normal / Watch / Spike | FR-23, FR-29 |
| (Final term) Clean the raw shop files into one documented table | FR-24 to FR-26 |
| (Final term) Charts, a bigger-pack trap classifier and product-name groups | FR-27, FR-28, FR-30, FR-31 |
| (Final term) The eight-step Data Science workflow in one notebook | FR-32 |

## Final-term goals

The final-term brief (`Final.md`, in the repository root) asks the group to extend the mid-term
app with a Data Science workflow built on data the app uses or collects. The goals of the
extension, from the analysis notebook (§1):

| Goal | Where it is met |
|------|-----------------|
| Bring every online product price (42,191 raw rows, 40,848 clean rows) into the app as a clean, documented dataset | `online_data.py`, [ADR-0009](../04-adr/0009-keep-raw-online-files-unchanged-and-write-one-clean-csv.md) |
| Compare the online prices of the ten staples with the WFP market prices | `online_analysis.py` (`staple_comparison`), the Online Shops tab |
| Find which shop is cheaper for the same product, and how much bigger packs save | `online_analysis.py` (`matched_products`, `pack_size_savings`) |
| Estimate a fair price for any product and flag prices far above it with Normal / Watch / Spike | [ADR-0011](../04-adr/0011-fair-price-is-the-average-of-ridge-and-nearest-neighbours.md), [ADR-0012](../04-adr/0012-reuse-normal-watch-spike-with-a-robust-z-score-for-online-prices.md) |
| Warn when a bigger pack is not cheaper per unit (a "bigger-pack trap"), and test whether a classifier can spot it | [ADR-0013](../04-adr/0013-judge-the-bigger-pack-trap-classifier-with-roc-auc-and-grouped-folds.md) |

The analytical questions Q1 to Q7 are in the notebook (`Shasroi_Bazar/final_term_analysis.ipynb`,
§1). They ask what the shops sell, whether the staples are dearer online, which shop is cheaper,
whether bigger packs save money, and what the models can predict.

## Quality goals

| Priority | Quality goal | Motivation |
|----------|--------------|------------|
| 1 | **Reliability** (fault tolerance, recoverability): ordinary mistakes and missing or broken files never close the app | The brief requires error recovery (FR-7) and graceful file errors (§9). NFR-03, NFR-04, NFR-13 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| 2 | **Functional suitability** (correctness): only valid, non-duplicate prices are stored, and the numbers are right | The brief requires validation and duplicate checks (FR-4, §9). 84 unit tests check the logic: 54 for the mid-term code and 30 for the final term. NFR-01, NFR-02, NFR-12 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| 3 | **Maintainability** (modularity, testability): each module has one job and the logic can be tested without a window | The brief asks for a manager class and separate functions (FR-6, §7), and group members must be able to explain any function in the viva (§15). NFR-05, NFR-06 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| 4 | **Reproducibility** (final term): the same data and the same code give the same results | Final.md marks "reproducibility" under code quality (3 marks). Fixed seed, grouped splits. NFR-09, NFR-10, NFR-11 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| 5 | **Usability**: a simple window anyone can use without typing commands | Stated in `Shasroi_Bazar/docs/REPORT.md` §8; users are families and students. NFR-08 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| 6 | **Security** (confidentiality): no personal information is stored | The brief's "Responsible use" box; `REPORT.md` §2 says only products, markets, dates and prices are kept. NFR-07 ([RTM](../05-rtm/README.md#non-functional-requirements)) |

## Stakeholders

| Role | Expectation |
|------|-------------|
| Shopper (end user) | Quick answer to "is this price too high?", where to buy, and whether the week's shopping fits the budget; for the online part, which shop is cheaper and whether an online price is fair |
| Maintainer (the project group) | Code that is easy to explain, test and extend; a dataset that can be rebuilt; a notebook that shows the workflow |
| Course instructor | The mid-term brief's minimum requirements (FR-1 to FR-7); the final-term brief in `Final.md` (workflow, 40 marks, report of at most 7 pages, live demo) |

**Evidence:** `Python_Midterm_Project_Requirements_Fall_26_27.pdf`, `Final.md`, `README.md`, `Shasroi_Bazar/README.md`, `Shasroi_Bazar/docs/REPORT.md`, `Shasroi_Bazar/data/dataset_prices.csv`, `Shasroi_Bazar/final_term_analysis.ipynb`
