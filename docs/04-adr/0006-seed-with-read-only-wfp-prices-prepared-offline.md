---
status: accepted
date: 2026-11-12
decision-makers: project maintainers
---

# Seed the app with read-only WFP prices prepared offline

## Context and Problem Statement

The alert rule and the cheapest-market search need past prices, but a new user has none. The
brief recommends at least 10 meaningful sample records and non-sensitive data (§3, §8). The
World Food Programme (WFP) publishes Bangladesh food prices on the Humanitarian Data Exchange
(HDX) under CC BY-IGO: about 34,000 rows for the whole country. How should the app get its
history?

## Decision Drivers

* Real, open, non-personal data.
* The app must work offline and start fast.
* The user's own prices must never overwrite the real data.

## Considered Options

* Filter the raw WFP file once with a script, commit the small result, and treat it as read-only
* Read the raw WFP file every time the app starts
* Download the newest file from HDX when the app starts
* Only hand-made sample records

## Decision Outcome

Chosen option: "Filter the raw WFP file once with a script, commit the small result, and treat
it as read-only". `prepare_dataset.py` keeps retail prices in Taka for 4 markets around Dhaka,
10 commodities and dates from 2024-01-01, which gives 759 records in
`data/dataset_prices.csv`. The Shopper's prices go to a separate file, `data/my_prices.csv`.

### Consequences

* Good, because the app has real history on the first run and needs no network.
* Good, because each `PriceRecord` has a `source` (`dataset` or `mine`) and IDs show it
  (`D0001`, `M0001`); only `mine` records can be edited or deleted.
* Bad, because the data stops at 2026-08-15. "Recent" therefore means the 365 days before the
  newest price in the data, not before today (stated in the original `config.py` comment).
* Bad, because onion and potato have only 21 and 26 rows, so their z-score is less reliable.
* Bad, because new WFP data needs a manual download into `data/raw/` and a rerun of the script.
* Bad, because the market list is written twice: `KEEP_MARKETS` in `prepare_dataset.py` and
  `MARKETS` in `config.py`.

### Confirmation

`Shasroi_Bazar/manager.py` raises `BazarError` when `update_price` or `delete_price` is called
on a dataset record, and `Shasroi_Bazar/tests/test_manager.py`
(`test_dataset_prices_cannot_be_changed`) checks it.

## Pros and Cons of the Options

### Read the raw WFP file every time the app starts

* Good, because no prepared file has to be kept in step.
* Bad, because the raw file is large and is gitignored (`data/raw/`), so a fresh clone would
  have no data.

### Download the newest file from HDX when the app starts

* Good, because the data would always be current.
* Bad, because the app would need the network and an HTTP library, and would fail offline
  (inferred).

### Only hand-made sample records

* Good, because it is simple.
* Bad, because made-up history would make the alerts meaningless (inferred).

## More Information

Backfilled on 2026-12-19 from the code. Evidence: `Shasroi_Bazar/prepare_dataset.py`,
`Shasroi_Bazar/data/dataset_prices.csv`, `Shasroi_Bazar/models.py`,
`Shasroi_Bazar/.gitignore`, `Shasroi_Bazar/README.md`. Points marked (inferred) are
reconstructed. Source data: https://data.humdata.org/dataset/wfp-food-prices-for-bangladesh
