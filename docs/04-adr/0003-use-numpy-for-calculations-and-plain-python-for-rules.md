---
status: accepted
date: 2026-11-12
decision-makers: project maintainers
---

# Use NumPy for calculations and plain Python for the rules

## Context and Problem Statement

The app needs per-product statistics (count, mean, median, min, max, standard deviation), a
z-score for each price and the total cost of a basket at each market. The course brief asks
for "analysis or calculation" (FR-5) and also says libraries "must not hide the required
programming logic" (§10). How should the numbers be computed?

## Decision Drivers

* NumPy is on the approved library list; other libraries need approval.
* The decision logic (Spike / Watch / Normal, cheapest market, budget status) must be
  visible and explainable in the viva.
* Keep the number of installed packages small.

## Considered Options

* NumPy for the maths, plain Python for the rules
* Plain Python only (the `statistics` module)
* pandas for loading and analysing the data

## Decision Outcome

Chosen option: "NumPy for the maths, plain Python for the rules". The original module
docstring of `analytics.py` stated it directly: NumPy does the maths, and the rules are
written in plain Python.

### Consequences

* Good, because `np.std(prices, ddof=1)` gives the sample standard deviation in one call.
* Good, because the basket total at one market is one `np.dot(quantities, prices)`.
* Good, because `numpy>=1.24` is the only external dependency.
* Bad, because NumPy must be installed with pip before the app starts.
* Neutral, because with about 760 records NumPy gives no real speed gain (inferred).

### Confirmation

Only `Shasroi_Bazar/analytics.py` imports `numpy`. `Shasroi_Bazar/requirements.txt` lists
`numpy>=1.24`. `Shasroi_Bazar/tests/test_analytics.py` checks the statistics and basket totals.

## Pros and Cons of the Options

### Plain Python only (the `statistics` module)

* Good, because nothing has to be installed.
* Bad, because the brief rewards "purposeful library use" (§11), which NumPy shows (inferred).

### pandas for loading and analysing the data

* Good, because grouping by product and market is short in pandas.
* Bad, because it is not on the approved list and would hide the loops and conditions the
  brief wants to see (inferred).

## More Information

Backfilled on 2026-12-19 from the code. Evidence: `Shasroi_Bazar/analytics.py`,
`Shasroi_Bazar/requirements.txt`, the module docstring removed in commit `4c1f296`. Points
marked (inferred) are reconstructed. See [ADR-0007](0007-flag-prices-with-two-rules-and-looser-perishable-limits.md)
for the alert rule that uses these numbers.
