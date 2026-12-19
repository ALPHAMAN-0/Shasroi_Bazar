---
status: accepted
date: 2026-12-19
decision-makers: project maintainers
---

# Reuse the Normal, Watch and Spike words with a robust z-score for online prices

## Context and Problem Statement

The mid-term app labels a price Normal, Watch or Spike using price history and a reference price
([ADR-0007](0007-flag-prices-with-two-rules-and-looser-perishable-limits.md)). Online prices have no
history: there is one snapshot from 10 to 12 November 2026. How should an online price get the same
three labels?

## Decision Drivers

* The Shopper should see the same three words in both tabs.
* There is no history per product online, so the mid-term history rule cannot run.
* A single wrong price should not make the spread of the scale too wide.

## Considered Options

* Use the mid-term two rules (z-score on history and percent over a reference price)
* Use the percent over a reference price only
* Use a robust z-score of the log of price divided by the fair price, with the same three words (chosen)

## Decision Outcome

Chosen option: "A robust z-score of log(price / fair price), with the same three words", because the
fair price from the model ([ADR-0011](0011-fair-price-is-the-average-of-ridge-and-nearest-neighbours.md))
gives the reference, and the spread is taken from the middle of the residuals.

* `robust_spread()` is 1.4826 times the median absolute deviation of the residuals.
* `z = (log price - log fair price) / spread`.
* `z ≥ 2.0` (`ONLINE_SPIKE_Z`) is **Spike**; `z ≥ 1.0` (`ONLINE_WATCH_Z`) is **Watch**; otherwise **Normal**.

### Consequences

* Good, because the words and their meaning are the same as in the mid-term tab.
* Good, because one extreme residual does not change the spread much (test
  `test_robust_spread_ignores_one_wild_value`).
* Bad, because the online rule is not the mid-term rule. A mid-term Spike needs both rules (z ≥ 2.0
  and +15% over the reference), but an online Spike needs only z ≥ 2.0 against the model's fair price.
  A user who compares the two tabs must know this.
* Bad, because the limits were set in `config.py` and were not tuned on user decisions.

### Confirmation

`Shasroi_Bazar/online_analysis.py` (`robust_spread`, `price_level`, `price_check`) and
`Shasroi_Bazar/tests/test_online_analysis.py` (`test_price_levels`, `test_robust_spread_ignores_one_wild_value`).

## Pros and Cons of the Options

### The mid-term two rules

* Good, because the rules are already known to the Shopper.
* Bad, because each online product has one price, so the history rule (at least 5 older prices) can never run.

### Percent over a reference price only

* Good, because it is the easiest rule to explain.
* Bad, because online products have no reference price in the data (inferred from the data files).

## More Information

Evidence: `Shasroi_Bazar/config.py` (`ONLINE_WATCH_Z`, `ONLINE_SPIKE_Z`), `Shasroi_Bazar/online_manager.py`
(`robust_spread`, `check_price`). The mid-term rule is in `Shasroi_Bazar/analytics.py`.
