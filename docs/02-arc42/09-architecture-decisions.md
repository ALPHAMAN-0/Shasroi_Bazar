# 9. Architecture Decisions

The significant decisions are recorded as MADR files in [`docs/04-adr/`](../04-adr/README.md);
this table lists them all. ADR-0008 to ADR-0013 were added on 2026-12-19 for the final-term extension.

| ADR | Title | Status | Date |
|-----|-------|--------|------|
| [0001](../04-adr/0001-use-markdown-architectural-decision-records.md) | Use Markdown Architectural Decision Records | accepted | 2026-12-19 |
| [0002](../04-adr/0002-build-a-tkinter-desktop-gui.md) | Build a Tkinter desktop GUI | accepted | 2026-11-12 |
| [0003](../04-adr/0003-use-numpy-for-calculations-and-plain-python-for-rules.md) | Use NumPy for calculations and plain Python for the rules | accepted | 2026-11-12 |
| [0004](../04-adr/0004-store-data-in-local-json-and-csv-files.md) | Store data in local JSON and CSV files | accepted | 2026-11-12 |
| [0005](../04-adr/0005-separate-modules-behind-a-single-bazar-manager.md) | Separate modules behind a single Bazar Manager | accepted | 2026-11-12 |
| [0006](../04-adr/0006-seed-with-read-only-wfp-prices-prepared-offline.md) | Seed the app with read-only WFP prices prepared offline | accepted | 2026-11-12 |
| [0007](../04-adr/0007-flag-prices-with-two-rules-and-looser-perishable-limits.md) | Flag prices with two rules and looser limits for perishable products | accepted | 2026-11-12 |
| [0008](../04-adr/0008-use-pandas-scikit-learn-and-matplotlib-for-the-final-term-analysis.md) | Use pandas, scikit-learn, Matplotlib and Seaborn for the final-term analysis | accepted | 2026-12-19 |
| [0009](../04-adr/0009-keep-raw-online-files-unchanged-and-write-one-clean-csv.md) | Keep the raw online files unchanged and write one clean CSV | accepted | 2026-12-19 |
| [0010](../04-adr/0010-flag-price-outliers-instead-of-dropping-them.md) | Flag price outliers instead of dropping them | accepted | 2026-12-19 |
| [0011](../04-adr/0011-fair-price-is-the-average-of-ridge-and-nearest-neighbours.md) | The fair price is the average of Ridge and k-nearest neighbours, tested on grouped names | accepted | 2026-12-19 |
| [0012](../04-adr/0012-reuse-normal-watch-spike-with-a-robust-z-score-for-online-prices.md) | Reuse the Normal, Watch and Spike words with a robust z-score for online prices | accepted | 2026-12-19 |
| [0013](../04-adr/0013-judge-the-bigger-pack-trap-classifier-with-roc-auc-and-grouped-folds.md) | Judge the bigger-pack trap classifier with ROC-AUC and grouped folds, not accuracy | accepted | 2026-12-19 |

**Evidence:** `docs/04-adr/`
