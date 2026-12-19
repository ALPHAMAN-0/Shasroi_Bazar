# 6. Runtime View

The four flows that matter most, step by step, using the component names from
[C4 Level 3](../03-c4-model/03-component.md).

## Start the app and load the data

When the app starts, it reads every data file. Problems are collected, not raised, and shown
in one warning after the window is built.

```mermaid
sequenceDiagram
    actor S as Shopper
    participant E as Entry Point
    participant W as Main Window
    participant M as Bazar Manager
    participant F as File Handler
    participant D as Data Files

    S->>E: python main.py
    E->>E: make_text_sharp() (Windows only)
    E->>W: BazarApp()
    W->>M: BazarManager()
    M->>F: load_products(products.json)
    F->>D: read JSON
    F-->>M: products, problems
    M->>F: load_prices(dataset_prices.csv, dataset)
    F->>D: read CSV, check each row
    F-->>M: records, problems (bad rows skipped)
    M->>F: load_prices(my_prices.csv, mine)
    alt my_prices.csv is missing
        F->>D: create it with only the header
    end
    F-->>M: records, problems
    M->>F: load_basket(basket.json)
    F-->>M: basket, problems
    W->>W: build header, cards and tabs, refresh_all()
    opt manager.problems is not empty
        W-->>S: Data problems warning listing each one
    end
```

Notable points:

* A missing `dataset_prices.csv` or `products.json`, broken JSON, or a bad CSV row adds a
  message to `problems`; the app still opens (`Shasroi_Bazar/file_handler.py`).
* A CSV row is skipped if it has the wrong number of values, an empty or repeated record ID,
  an unknown product, an empty market, a date not in `YYYY-MM-DD`, or a price that is not a
  number above 0 (`check_row`). The message names the file and line.
* Unknown products are filtered out at load time, so later code can assume every record's
  product exists.

## Save a price and show its alert

The main flow: the Shopper saves a price on the Add Price tab and sees Normal, Watch or Spike.

```mermaid
sequenceDiagram
    actor S as Shopper
    participant W as Main Window
    participant M as Bazar Manager
    participant V as Validators
    participant A as Analytics
    participant F as File Handler
    participant D as Data Files

    S->>W: choose product and market, type date and price, click Save price
    W->>M: add_price(product_id, market, date, price_text)
    M->>M: get_product(product_id)
    M->>V: validate_choice, validate_date, validate_price
    alt input is wrong
        V-->>M: raise ValidationError
        M-->>W: error
        W-->>S: message box, nothing saved
    else input is valid
        M->>M: check_duplicate((product, market, date))
        alt same key already in own prices
            M-->>W: raise DuplicateRecordError
            W-->>S: message box, nothing saved
        else new key
            M->>M: PriceRecord(next_record_id() ...)
            M->>F: save_prices(my_prices.csv, my_records)
            F->>D: rewrite the CSV
            M-->>W: the new record
            W->>M: alert_for(record)
            M->>A: alert_level(record, product, same-product records)
            A-->>W: (level, z, pct)
            W-->>S: coloured badge with z-score and percent over reference
            W->>W: refresh_all()
        end
    end
```

Notable points:

* Every check runs before anything changes, so a refused price leaves no trace
  (`Shasroi_Bazar/manager.py`, `add_price`).
* `alert_level` uses the prices of the same product dated on or before this one, from all
  markets and both sources, without the record itself. The z-score needs at least
  `MIN_HISTORY` = 5 of them; the percent rule needs a reference price
  (`Shasroi_Bazar/analytics.py`, [ADR-0007](../04-adr/0007-flag-prices-with-two-rules-and-looser-perishable-limits.md)).
* The new ID is `M` plus the highest existing own number + 1, four digits (`M0004`).

## Edit or delete one of the Shopper's prices

On the Records tab the Shopper selects a row and edits it in a dialog, or deletes it after a
yes/no question. WFP prices are refused.

```mermaid
sequenceDiagram
    actor S as Shopper
    participant W as Main Window
    participant M as Bazar Manager
    participant V as Validators
    participant F as File Handler

    S->>W: select a row, click Edit selected
    W->>M: find_record(record_id)
    alt source is dataset
        W-->>S: Dataset prices cannot be edited
    else source is mine
        W->>W: open EditDialog (market, date, price)
        S->>W: change values, click Save
        W->>M: update_price(record_id, market, date, price_text)
        M->>V: validate_choice, validate_date, validate_price
        M->>M: check_duplicate(key, skip_id=record_id)
        M->>M: change market, date, price
        M->>F: save_prices(my_prices.csv)
        W->>W: close dialog, refresh_all()
    end
    S->>W: select a row, click Delete selected
    W-->>S: Delete record M0003? (yes or no)
    S->>W: yes
    W->>M: delete_price(record_id)
    alt source is dataset
        M-->>W: raise BazarError
        W-->>S: Prices from the dataset cannot be deleted
    else source is mine
        M->>F: save_prices(my_prices.csv)
        W->>W: refresh_all()
    end
```

Notable points:

* If a value in the dialog is wrong, the error is shown and the dialog stays open, so the
  Shopper can fix it (`EditDialog.save` in `Shasroi_Bazar/gui.py`).
* The read-only rule is checked twice: in the window (before opening the dialog) and in the
  manager (`PriceRecord.can_change()`).

## Plan a basket within a budget

On the My Basket tab the Shopper adds items and a weekly budget. Every change recomputes the
plan.

```mermaid
sequenceDiagram
    actor S as Shopper
    participant W as Main Window
    participant M as Bazar Manager
    participant V as Validators
    participant A as Analytics
    participant F as File Handler

    S->>W: choose product, type quantity, click Add / update item
    W->>M: set_basket_item(product_id, quantity_text)
    M->>V: validate_quantity
    M->>F: save_basket(basket.json)
    W->>W: refresh_all()
    W->>M: basket_plan()
    M->>A: recent_records(all records, 365 days)
    M->>A: basket_plan(items, recent records)
    A->>A: market_averages per item
    A->>A: common markets = set intersection
    A->>A: totals per common market = np.dot(quantities, prices)
    A->>A: split plan = each item at its cheapest market
    A-->>M: totals, best_market, split_total, saving, unpriced
    M->>A: budget_status(split_total, budget), budget_percent
    M-->>W: plan with status
    W-->>S: item table, market totals, saving, coloured budget bar
```

Notable points:

* "Recent" means the 365 days before the newest price in the data, not before today,
  because the WFP data stops in August 2026 ([ADR-0006](../04-adr/0006-seed-with-read-only-wfp-prices-prepared-offline.md)).
* Only markets with a recent price for every priced item get a single-market total. Items
  with no recent price are listed as `unpriced` and left out of the totals.
* Budget status: up to 90 % is Within budget, up to 100 % is Close to budget, above is Over
  budget; a budget of 0 means No budget (`Shasroi_Bazar/config.py`).

**Evidence:** `Shasroi_Bazar/main.py`, `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/validators.py`, `Shasroi_Bazar/analytics.py`, `Shasroi_Bazar/file_handler.py`
