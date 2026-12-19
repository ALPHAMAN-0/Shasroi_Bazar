---
status: accepted
date: 2026-11-12
decision-makers: project maintainers
---

# Store data in local JSON and CSV files

## Context and Problem Statement

The app keeps 10 products, about 760 price records, a shopping basket with a budget, and
saved reports. The data must still be there after the app is closed (brief FR-3), and the
brief names `.txt`, `.csv` and `.json` as the expected formats (§8). Where and how should the
data be stored?

## Decision Drivers

* Formats named in the brief.
* The WFP source data is already a CSV table.
* Files should be readable and fixable by hand.
* A missing or broken file must not stop the app (brief §9).

## Considered Options

* JSON for products and the basket, CSV for prices, TXT for reports
* SQLite database (`sqlite3`)
* One JSON file for everything

## Decision Outcome

Chosen option: "JSON for products and the basket, CSV for prices, TXT for reports", because
each file has the shape of its data (a list of objects, a table, a nested dict, free text),
all three formats are named in the brief, and the WFP prices drop straight into a CSV.

### Consequences

* Good, because every file can be opened in a text editor or a spreadsheet.
* Good, because bad CSV rows can be skipped and reported by line number.
* Good, because the ready-made `data/dataset_prices.csv` ships with the repository.
* Bad, because the whole file is rewritten on every change. The write is not atomic, so a
  crash during a save could leave a broken file (inferred).
* Bad, because `data/my_prices.csv` and `data/basket.json` are tracked in git, so using the
  app changes tracked files.
* Bad, because there is no locking; two copies of the app on the same folder would overwrite
  each other (inferred).

### Confirmation

`Shasroi_Bazar/file_handler.py` is the only module that opens data files, and
`Shasroi_Bazar/config.py` holds every file name. `Shasroi_Bazar/tests/test_manager.py` checks
that saved data survives a restart and that broken files are reported.

## Pros and Cons of the Options

### SQLite database (`sqlite3`)

* Good, because it has transactions and unique constraints.
* Bad, because the brief asks for `.txt`, `.csv` or `.json`, and the files would no longer be
  readable by hand (inferred).

### One JSON file for everything

* Good, because there is only one file to load.
* Bad, because one broken character would lose all data at once, and the WFP table would need
  converting (inferred).

## More Information

Backfilled on 2026-12-19 from the code. Evidence: `Shasroi_Bazar/file_handler.py`,
`Shasroi_Bazar/config.py`, `Shasroi_Bazar/data/`. Points marked (inferred) are reconstructed.
The file formats are listed in [arc42 §8](../02-arc42/08-crosscutting-concepts.md#persistence).
