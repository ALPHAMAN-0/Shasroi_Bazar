---
status: accepted
date: 2026-11-12
decision-makers: project maintainers
---

# Flag prices with two rules and looser limits for perishable products

## Context and Problem Statement

The main question a Shopper asks is "is this price normal or too high?". The answer must be
easy to explain in the viva, work when only part of the information exists (little history,
or no official reference price), and not cry wolf for vegetables whose prices jump every week.
How should a price be judged?

## Decision Drivers

* Explainable with one formula per rule.
* Useful when only one source of comparison exists.
* Onion, potato and green chilli are naturally volatile.

## Considered Options

* Two rules (z-score and percent over a reference price) giving Spike / Watch / Normal, with a
  `PerishableProduct` subclass that has looser limits
* z-score only
* Percent over the reference price only

## Decision Outcome

Chosen option: "Two rules giving Spike / Watch / Normal, with a `PerishableProduct` subclass".

* Rule 1: `z = (price - mean of older prices) / sample std`, used only with at least 5 older
  prices of the same product (`MIN_HISTORY`).
* Rule 2: `percent = (price - reference) / reference * 100`, used only when a reference price
  is set.
* Both rules hit: **Spike**. One hits: **Watch**. None: **Normal**.
* Limits: normal products z ≥ 2.0 and +15 %; perishable products z ≥ 2.5 and +25 %
  (`Shasroi_Bazar/config.py`).

### Consequences

* Good, because the result still means something when only one rule can run (at most Watch).
* Good, because `alert_level()` calls `product.spike_limits()` and needs no type check:
  `PerishableProduct` overrides the method.
* Good, because every limit lives in `config.py`.
* Bad, because the shipped `data/products.json` has no reference prices, so out of the box no
  price can reach Spike until the Shopper sets one.
* Bad, because the history mixes all four markets and all years, and includes same-day prices
  of other records. Slow inflation can push recent prices into Watch (inferred from the
  sample report, where many 2026 soybean oil prices are Watch).
* Bad, because a reference price is typed in by hand; the app does not fetch official prices.

### Confirmation

`Shasroi_Bazar/tests/test_analytics.py` (`TestAlertLevel`) checks Spike, Watch, Normal, the
5-price minimum and the perishable limits. `Shasroi_Bazar/tests/test_models.py` checks
`spike_limits()` for both classes.

## Pros and Cons of the Options

### z-score only

* Good, because it needs no outside information.
* Bad, because it says nothing for a product with fewer than 5 past prices, and cannot use the
  official price (inferred).

### Percent over the reference price only

* Good, because it is the easiest rule to explain.
* Bad, because no shipped product has a reference price, so it would never fire on a fresh
  install (inferred).

## More Information

Backfilled on 2026-12-19 from the code. Evidence: `Shasroi_Bazar/analytics.py`,
`Shasroi_Bazar/models.py`, `Shasroi_Bazar/config.py`, `Shasroi_Bazar/data/products.json`,
`Shasroi_Bazar/docs/screenshots/sample_report.txt`. Points marked (inferred) are
reconstructed. The flow is drawn in
[arc42 §6](../02-arc42/06-runtime-view.md#save-a-price-and-show-its-alert).
