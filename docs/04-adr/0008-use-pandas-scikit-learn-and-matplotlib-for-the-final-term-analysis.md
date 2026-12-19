---
status: accepted
date: 2026-12-19
decision-makers: project maintainers
---

# Use pandas, scikit-learn, Matplotlib and Seaborn for the final-term analysis

## Context and Problem Statement

The final term asks for a Data Science workflow: cleaning, exploratory analysis, charts and,
where it fits, a trained model with an evaluation. The mid-term app used only NumPy for its
calculations ([ADR-0003](0003-use-numpy-for-calculations-and-plain-python-for-rules.md)). Which
libraries should the new online-price work use?

## Decision Drivers

* The course brief recommends NumPy, pandas, Matplotlib, Seaborn and scikit-learn.
* Tables of about 40,000 rows need grouping, joins and text handling that plain Python makes long.
* The models must be standard and easy to explain (Ridge, k-nearest neighbours, trees).
* The app must still start quickly on a normal laptop.

## Considered Options

* pandas, scikit-learn, Matplotlib and Seaborn (the brief's list)
* NumPy only, with hand-written grouping, statistics and models
* Another analysis stack (for example statsmodels or plotly)

## Decision Outcome

Chosen option: "pandas, scikit-learn, Matplotlib and Seaborn", because they are the libraries the
brief names, they have the models and tests the project needs, and they are widely known.

### Consequences

* Good, because the notebook, the scripts and the app use the same functions (`online_analysis.py`).
* Good, because the requirements list is short and explicit (`Shasroi_Bazar/requirements.txt`).
* Bad, because the app now needs pandas at start-up, because `online_manager.py` imports it
  (the mid-term code path still needs only NumPy and Tkinter).
* Bad, because scikit-learn and Matplotlib are heavy. `online_analysis.py` and the model import in
  `online_manager.py` are only loaded when the analysis runs or the first price check trains the model.
* Neutral, because this extends ADR-0003 for the online code. The mid-term calculations in
  `analytics.py` are unchanged.

### Confirmation

`Shasroi_Bazar/requirements.txt` lists the five packages (and Jupyter, for the notebook).
`Shasroi_Bazar/tests/test_online_analysis.py` runs the scikit-learn models on small data.

## Pros and Cons of the Options

### NumPy only

* Good, because there is nothing new to install.
* Bad, because grouped splits, cross-validation and the models would all be written by hand (inferred).

### Another analysis stack

* Good, because some tools are more specialised.
* Bad, because the brief's recommended tools already cover every need, so a new one adds risk (inferred).

## More Information

Evidence: `Shasroi_Bazar/requirements.txt`, `Shasroi_Bazar/online_analysis.py` (imports),
`Shasroi_Bazar/online_manager.py` (lazy import of `online_analysis`). The brief is `Final.md`.
