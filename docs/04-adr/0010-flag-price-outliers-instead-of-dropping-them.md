---
status: accepted
date: 2026-12-19
decision-makers: project maintainers
---

# Flag price outliers instead of dropping them

## Context and Problem Statement

Some online prices look extreme: a 20 kg rice sack, a costly cancer medicine, or a 5 kg bag whose
label says "kg" so that the price per kg is five times too high. Some are real; some are errors.
Should extreme prices be removed from the data, or kept and marked?

## Decision Drivers

* Most extreme prices are real products, so they should not vanish.
* Typing errors that are clearly wrong must not train the model.
* The reader must be able to see what was flagged and why.

## Considered Options

* Drop every extreme price
* Keep every price and mark none (no flag)
* Keep and flag the extreme prices, and drop only clear typing errors (chosen)

## Decision Outcome

Chosen option: "Keep and flag the extreme prices, and drop only clear typing errors", because the
flagged rows stay in the clean file for the tables and charts, while the model and the cross-validation
leave them out.

The rules, from `online_data.py` and `config.py`:

* Dropped: a missing name or price, a price that is not a number or is zero or below, and a grocery
  price above Tk 100,000 (`MAX_PRICE`). Arogga (the pharmacy) is kept at any price.
* Flagged (`is_outlier`): a log price more than 3.5 robust z-scores from its category median
  (`ONLINE_OUTLIER_Z`), and a staple pack whose price per kg is more than 2.5 times, or less than
  1 / 2.5 of, the median of that staple (`ONLINE_UNIT_RATIO`), when the staple has at least 5 packs (`MIN_HISTORY`).

### Consequences

* Good, because real large packs and expensive medicines stay in the data.
* Good, because the model and the cross-validation use only the rows that are not flagged.
* Bad, because every model use must filter `is_outlier`. The app's `train_model()` does this.
* Bad, because a flagged row is still shown in search results, so a wrong price can be seen by a user.

### Confirmation

`Shasroi_Bazar/tests/test_online_data.py` (`test_grocery_typo_is_dropped_but_expensive_medicine_is_kept`)
checks the typo rule. `Shasroi_Bazar/online_analysis.py` (`cross_validate`, `evaluate_models`) uses
`~data["is_outlier"]`.

## Pros and Cons of the Options

### Drop every extreme price

* Good, because the data looks clean.
* Bad, because a 20 kg sack and a real medicine price are lost (the code comments give these examples).

### Keep and mark none

* Good, because nothing is lost.
* Bad, because a wrong price per kg would distort the model and the staple medians.

## More Information

Evidence: `Shasroi_Bazar/online_data.py` (`robust_outliers`, `unlikely_unit_price`, `clean`),
`Shasroi_Bazar/config.py` (`MAX_PRICE`, `ONLINE_OUTLIER_Z`, `ONLINE_UNIT_RATIO`, `MIN_HISTORY`).
The numbers of flagged rows are printed by `python online_data.py`; this document does not repeat them.
