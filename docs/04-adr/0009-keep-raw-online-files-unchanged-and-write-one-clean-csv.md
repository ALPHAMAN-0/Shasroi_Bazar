---
status: accepted
date: 2026-12-19
decision-makers: project maintainers
---

# Keep the raw online files unchanged and write one clean CSV

## Context and Problem Statement

The online prices come from four CSV files, one per shop, with about 42,000 rows in total. The
names, units and prices are messy: spaces, spellings such as "gm", "Ltr" and "liter", blank rows,
duplicates and typing errors. Where should the cleaning happen, and what does the app read?

## Decision Drivers

* The raw data must stay the source of truth, so the work can be repeated.
* The app should start fast and read one table, not clean 42,000 rows each time.
* Every cleaning step must be counted, so the report can show what was removed.

## Considered Options

* Edit the raw files in place
* Keep the raw files unchanged, and write one processed CSV from a script (chosen)
* Clean the raw files in memory every time the app starts

## Decision Outcome

Chosen option: "Keep the raw files unchanged and write one processed CSV", because the raw files
stay as collected, `online_data.py` makes `data/online/products_clean.csv`, and the app reads only
that file.

### Consequences

* Good, because `python online_data.py` can rebuild the clean file from the same raw files.
* Good, because `clean()` returns a log of every step (rows removed, rows flagged), which the
  script prints.
* Good, because the app's `OnlinePrices.load()` only reads the clean file, so start-up stays quick.
* Bad, because the clean file is a second copy of the data. It must be rebuilt when the raw files
  change, or the app and the notebook will disagree.
* Bad, because a missing clean file means the Online Shops tab shows a message and no products.

### Confirmation

`online_data.main()` writes `ONLINE_CLEAN_FILE` from `load_raw()` and `clean()`. The tests
`TestClean` in `Shasroi_Bazar/tests/test_online_data.py` check the cleaning steps. The test
`test_missing_data_is_reported_not_crashed` in `Shasroi_Bazar/tests/test_online_analysis.py` checks
the missing-file message.

## Pros and Cons of the Options

### Edit the raw files in place

* Good, because there is only one file.
* Bad, because the original data is lost, and the cleaning cannot be checked or repeated.

### Clean in memory at start-up

* Good, because there is no second file to keep in step.
* Bad, because every start repeats the cleaning, and the app would need the regex and category
  rules at run time (inferred).

## More Information

Evidence: `Shasroi_Bazar/data/online/raw/` (four CSV files), `Shasroi_Bazar/online_data.py`
(`load_raw`, `clean`, `main`), `Shasroi_Bazar/config.py` (`ONLINE_RAW_FOLDER`, `ONLINE_CLEAN_FILE`),
`Shasroi_Bazar/online_manager.py` (`load`). See also [ADR-0010](0010-flag-price-outliers-instead-of-dropping-them.md).
