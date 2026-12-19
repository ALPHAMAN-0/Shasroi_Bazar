---
status: accepted
date: 2026-12-19
decision-makers: project maintainers
---

# The fair price is the average of Ridge and k-nearest neighbours, tested on grouped names

## Context and Problem Statement

The Online Shops tab must say whether an online price is fair. Nobody types a reference price for
40,000 online products, so the app needs a model that estimates a fair price from the product's name,
size, shop and category. Which model should give that estimate, and how should it be tested?

## Decision Drivers

* The estimate must work for names the model has not seen before, not only for copies of a product.
* The result must be explainable in one sentence.
* A model must beat a simple baseline (the median price of the same shop and category).

## Considered Options

* Ridge regression alone (on log price, name words and letters)
* k-nearest neighbours alone
* Random forest regressor
* The average of Ridge and k-nearest neighbours (chosen)

## Decision Outcome

Chosen option: "The average of Ridge and k-nearest neighbours", because in the held-out test of the
notebook (`final_term_analysis.ipynb`, §7.4) it had the best R² (0.66), above Ridge (0.64),
k-nearest neighbours (0.59) and the random forest (0.49). The test holds out 20% of the product names,
and cross-validation uses `GroupKFold` with 5 folds (mean R² 0.661, standard deviation 0.006).

The split is grouped by the product's name words (`product_groups()` in `online_analysis.py`), so the
same product in another size or another shop is never in both the training and the test rows.

### Consequences

* Good, because the average is the most accurate model in the notebook's test.
* Good, because the grouped split stops the score from being inflated by copies of one product.
* Bad, because the typical error is about 31% (notebook §8). The model is good for finding large
  overcharges, not small ones.
* Bad, because the first price check trains the model (a few seconds), so the first check is slow.

### Confirmation

`Shasroi_Bazar/online_analysis.py`: `PriceModel`, `evaluate_models` (`GroupShuffleSplit`) and
`cross_validate` (`GroupKFold`). `Shasroi_Bazar/tests/test_online_analysis.py`
(`test_price_model_learns_that_bigger_packs_cost_more`, `test_random_forest_model_fits_and_predicts`)
checks the models on small data.

## Pros and Cons of the Options

### Ridge regression alone

* Good, because it is fast and simple.
* Bad, because it scored lower than the average (0.64 against 0.66 in the notebook).

### k-nearest neighbours alone

* Good, because it is close to similar products.
* Bad, because it scored 0.59 and is weaker for products with few similar names (inferred from the scores).

### Random forest regressor

* Good, because it handles non-linear rules.
* Bad, because it scored 0.49 in the notebook, the lowest of the models compared. It is kept only for comparison.

## More Information

Evidence: `Shasroi_Bazar/online_analysis.py` (`make_price_model`, `make_neighbours_model`,
`make_forest_model`, `PriceModel`), `Shasroi_Bazar/online_manager.py` (`train_model`, `check_price`).
The scores are those written in the notebook; they were not re-run for this document.
See also [ADR-0012](0012-reuse-normal-watch-spike-with-a-robust-z-score-for-online-prices.md).
