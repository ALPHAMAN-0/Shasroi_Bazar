# 8. Crosscutting Concepts

Ideas that apply across several modules: data, persistence, validation, errors, analysis,
the user interface, testing and privacy.

## Domain model

Three classes describe the data: `Product`, its subclass `PerishableProduct` and
`PriceRecord`. A price record points to a product by `product_id` and has a `source`:
`dataset` (WFP, read-only) or `mine` (the Shopper's). The basket is a plain dictionary
`{"budget": float, "items": {product_id: quantity}}`. Class diagram:
[C4 Level 4](../03-c4-model/04-code.md).

Source: `Shasroi_Bazar/models.py`, `Shasroi_Bazar/file_handler.py`.

## Persistence

All data lives in four files in `data/` ([ADR-0004](../04-adr/0004-store-data-in-local-json-and-csv-files.md)):

| File | Format | Holds | Written by |
|------|--------|-------|------------|
| `products.json` | JSON list | 10 products with unit, category, reference price, perishable flag | `set_reference_price` |
| `dataset_prices.csv` | CSV | 759 WFP prices, IDs `D0001`… | `prepare_dataset.py` only |
| `my_prices.csv` | CSV | The Shopper's prices, IDs `M0001`… | `add_price`, `update_price`, `delete_price` |
| `basket.json` | JSON object | Basket items and weekly budget | `set_basket_item`, `remove_basket_item`, `set_budget` |
| report_YYYY-MM-DD.txt in the Reports Folder (created at runtime) | Text | One report per day; a second save the same day overwrites it | `save_report` |

Everything is loaded once by `BazarManager.load_all()` and kept in memory. After every change
the manager rewrites the whole changed file. Files are opened with `with open(...)` and UTF-8.
There are no transactions: each change touches one file.

Source: `Shasroi_Bazar/file_handler.py`, `Shasroi_Bazar/manager.py`.

## Input validation

All input from the window passes through `validators.py` before anything changes:

| Input | Rule | Message on failure |
|-------|------|--------------------|
| Price | A number, more than 0, at most 100000; rounded to 2 decimals | "Price must be a number." / "Price must be more than 0." |
| Date | `YYYY-MM-DD`, not in the future | "Date must be in YYYY-MM-DD format." / "Date cannot be in the future." |
| Market | One of the 4 markets in `config.MARKETS` | "Please choose a valid market." |
| Quantity | A number, more than 0, at most 1000 | "Quantity must be more than 0." |
| Budget | A number, 0 to 1000000 | "Budget cannot be negative." |
| Reference price | Empty (removes it) or a valid price | as for price |
| Duplicate | No second own price with the same product, market and date (checked with a set of `key()` tuples) | "You already added a price for this product at this market on this date." |

Product and market are picked from read-only dropdowns, so free text cannot reach them from
the window. NFR-01, NFR-02 ([RTM](../05-rtm/README.md#non-functional-requirements)).

Source: `Shasroi_Bazar/validators.py`, `Shasroi_Bazar/manager.py`.

## Error handling

* **User errors:** every expected error is a subclass of `BazarError`
  (`ValidationError`, `DuplicateRecordError`, `RecordNotFoundError`). The window wraps each
  manager call in `try` / `except BazarError` and shows the message in a message box.
* **Save errors:** an `OSError` while saving becomes a `BazarError` with a clear message
  ("Could not save your prices: …").
* **Load errors:** loaders never raise for a missing or broken file. They return a list of
  problems, which the window shows once at start-up.
* **Unexpected errors:** `BazarApp.report_callback_exception` shows any other exception from
  a button in a message box, and the app keeps running.

NFR-03, NFR-04 ([RTM](../05-rtm/README.md#non-functional-requirements)).

Source: `Shasroi_Bazar/validators.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/file_handler.py`, `Shasroi_Bazar/gui.py`.

## Price analysis and the recent window

* **Alert level** ([ADR-0007](../04-adr/0007-flag-prices-with-two-rules-and-looser-perishable-limits.md)):
  z-score against older same-product prices (at least 5) and percent over the reference price;
  both hit is Spike, one is Watch, none is Normal. Perishable products use looser limits.
* **Statistics** (count, mean, median, min, max, sample std, latest) use **all** prices of a
  product.
* **Cheapest market, basket plan and the alert counts** on the summary card and in the report
  use only the **recent window**: the 365 days before the newest price in the data. The
  Statistics tab's Spike and Watch list shows all history.
* NumPy does the arithmetic; the decisions are plain Python
  ([ADR-0003](../04-adr/0003-use-numpy-for-calculations-and-plain-python-for-rules.md)).

Source: `Shasroi_Bazar/analytics.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/gui.py`.

## Configuration

Every fixed value (file names, markets, limits, thresholds) is a constant in `config.py`.
There are no environment variables or settings files. See the table in
[§7 Configuration](07-deployment-view.md#configuration).

Source: `Shasroi_Bazar/config.py`.

## User interface and state

* **State:** the window holds no data of its own. After every change it calls `refresh_all()`,
  which redraws the summary cards and all four tabs from the manager.
* **Product names:** dropdowns show labels like `Onion (imported) [ONION]`; the window maps a
  label back to its ID with `manager.product_labels()`.
* **Colours:** table rows are coloured by level (red Spike, orange Watch) and zebra-striped;
  the budget bar is green, orange or red. All colours and fonts are in `theme.py`.
* **Scaled screens:** `theme.screen_factor()` grows pixel sizes with Tk's scaling, the window
  is never larger than the screen, and `main.py` makes the process DPI-aware on Windows.
  NFR-08 ([RTM](../05-rtm/README.md#non-functional-requirements)).

Source: `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/theme.py`, `Shasroi_Bazar/main.py`.

## Testing approach

54 `unittest` tests in `tests/`: models (6), validators (9), analytics (15), manager (19) and
window (5). `tests/helpers.py` writes 3 products and 7 prices into a temporary folder, so the
real `data/` files are never touched. The window tests replace `messagebox` with a mock and
are skipped when no display is available. There is no CI and no coverage measurement; the
"54 passing" badge in the README is static.

Source: `Shasroi_Bazar/tests/`.

## Privacy

The app stores only product data, market names, dates, prices, basket quantities and one
budget figure. It has no user accounts and asks for no name, phone number or location.
NFR-07 ([RTM](../05-rtm/README.md#non-functional-requirements)).

Source: `Shasroi_Bazar/data/`, `Shasroi_Bazar/models.py`.

## Data provenance

WFP prices are credited in every report ("Price data: World Food Programme (WFP), via HDX,
licence CC BY-IGO.") and in the README. Reference prices are typed in by the Shopper and are
not checked against any official source.

Source: `Shasroi_Bazar/manager.py`, `README.md`.

**Evidence:** `Shasroi_Bazar/models.py`, `Shasroi_Bazar/file_handler.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/validators.py`, `Shasroi_Bazar/analytics.py`, `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/theme.py`, `Shasroi_Bazar/config.py`, `Shasroi_Bazar/tests/`
