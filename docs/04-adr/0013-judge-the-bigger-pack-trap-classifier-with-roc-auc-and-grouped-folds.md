---
status: accepted
date: 2026-12-19
decision-makers: project maintainers
---

# Judge the bigger-pack trap classifier with ROC-AUC and grouped folds, not accuracy

## Context and Problem Statement

A shopper would like a warning before buying: "the big pack is not cheaper here". The project trains
a classifier for this (the "bigger-pack trap"). About 14% of the products sold in two or more sizes
are traps, so the classes are unbalanced. How should the classifier be scored, so that the score is
honest?

## Decision Drivers

* Plain accuracy looks good when the answer is almost always "no trap".
* The same product sold in two shops must not be in both the training and the test folds.
* The threshold must not be tuned on the same answers that are used for the score.

## Considered Options

* Plain accuracy
* Balanced accuracy, recall (traps found), precision (alerts correct) and ROC-AUC, with grouped stratified folds (chosen)
* Tune the decision threshold to get the best score

## Decision Outcome

Chosen option: "Balanced accuracy, recall, precision and ROC-AUC, with grouped stratified folds", because
these scores show how many traps are found and how many alerts are right, and ROC-AUC does not depend on
one threshold.

* Folds: `StratifiedGroupKFold` with 5 folds, shuffled, seed 42. Each fold keeps about the same share of
  traps, and all rows with the same product name stay in one fold.
* Models: `class_weight="balanced"` for every model, so a missed trap counts as much as the normal packs.
* Threshold: 0.5, fixed in advance and not tuned. The code says so in `evaluate_trap_models()`.
* Accuracy is still printed, to show why it misleads here.

### Consequences

* Good, because a model that always says "no trap" gets a high accuracy but an ROC-AUC of 0.5 and no
  traps found. The baseline row in the table shows this.
* Good, because the scores are not inflated by the threshold or by copies of one product.
* Bad, because the best model (random forest, ROC-AUC 0.72 in the notebook, folds 0.67 to 0.77) only finds
  about half of the traps, so the price per unit must still be checked by the shopper.
* Bad, because there are about 2,163 rows, so scores move by a few points between folds.

### Confirmation

`Shasroi_Bazar/online_analysis.py` (`evaluate_trap_models`, `make_trap_models`, `pack_trap_table`) and
`Shasroi_Bazar/tests/test_online_analysis.py` (`TestPackTrapClassifier`: the label meaning, the input
columns, and that the models beat the baseline on a clear pattern).

## Pros and Cons of the Options

### Plain accuracy

* Good, because it is easy to explain.
* Bad, because with about 14% traps, always saying "no trap" gets about 86% accuracy and finds nothing (inferred from the trap share).

### Tuned threshold

* Good, because the alerts could be set to a target.
* Bad, because tuning on the same answers that are scored makes the score look better than it is.

## More Information

Evidence: `Shasroi_Bazar/online_analysis.py` (`TRAP_NUMBERS`, `TRAP_GROUPS`, `make_trap_models`,
`evaluate_trap_models`, `plot_trap_models`). Figures: `Shasroi_Bazar/figures/fig10_pack_trap_classifier.png`.
The scores are those written in the notebook (§7.4 and §8); they were not re-run for this document.
