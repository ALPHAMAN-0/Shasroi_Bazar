# 10. Quality Requirements

The quality goals from [§1](01-introduction-and-goals.md#quality-goals) as concrete,
checkable scenarios. QS-01 to QS-10 are the mid-term app; QS-11 to QS-15 are the final-term
extension (added on 2026-12-19).

## Quality tree

```mermaid
flowchart LR
    Q["Quality"] --> R["Reliability"]
    Q --> F["Functional suitability"]
    Q --> M["Maintainability"]
    Q --> U["Usability"]
    Q --> S["Security"]
    Q --> P["Performance efficiency"]
    Q --> RP["Reproducibility"]
    R --> QS01["QS-01 wrong input"]
    R --> QS02["QS-02 broken basket file"]
    R --> QS03["QS-03 bad CSV rows"]
    R --> QS12["QS-12 missing online files"]
    F --> QS04["QS-04 duplicate price"]
    F --> QS05["QS-05 read-only WFP prices"]
    F --> QS11["QS-11 bad online check input"]
    F --> QS13["QS-13 grocery typing error"]
    F --> QS14["QS-14 fair-price accuracy"]
    M --> QS06["QS-06 change an alert limit"]
    M --> QS07["QS-07 tests without a display"]
    U --> QS08["QS-08 scaled screen"]
    S --> QS09["QS-09 no personal data"]
    P --> QS10["QS-10 refresh after a change"]
    RP --> QS15["QS-15 same results twice"]
```

## Quality scenarios

| ID | Quality | Scenario | Measure | Related requirement |
|----|---------|----------|---------|---------------------|
| QS-01 | Reliability | The Shopper types `abc` as a price and clicks Save price → the app shows "Price must be a number.", saves nothing and keeps running | `test_a_wrong_price_shows_an_error` in `tests/test_gui.py`; `test_wrong_input_is_refused_and_nothing_is_saved` in `tests/test_manager.py` | NFR-01, NFR-03 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-02 | Reliability | `basket.json` holds broken JSON when the app starts → the app opens with an empty basket and one warning | `test_broken_basket_file_does_not_stop_the_app` | NFR-04 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-03 | Reliability | `dataset_prices.csv` has a bad price, an unknown product and a wrong date format → those 3 rows are skipped, 3 problems are reported, the 7 good rows load | `test_bad_csv_rows_are_skipped_and_reported` | NFR-04 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-04 | Functional suitability | The Shopper saves a second price for the same product, market and date → `DuplicateRecordError`, nothing saved | `test_same_price_twice_is_refused` | NFR-02 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-05 | Functional suitability | The Shopper tries to edit or delete a WFP price → refused with a message; the file is unchanged | `test_dataset_prices_cannot_be_changed` | FR-08 ([RTM](../05-rtm/README.md#functional-requirements)) |
| QS-06 | Maintainability | A Maintainer wants perishable products to alert at +30 % → one constant changes in `config.py`; no other file | Tests compare against `config` constants, not literals (`tests/test_models.py`) | NFR-05 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-07 | Maintainability | A Maintainer runs `python -m unittest` on a machine without a display → the 5 window tests are skipped, the other 79 run | `skipUnless(HAS_SCREEN)` in `tests/test_gui.py` | NFR-05 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-08 | Usability | The Shopper opens the app on a Windows screen at 150 % scaling → text is sharp and the window fits above the taskbar | Target not defined (no automated test) | NFR-08 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-09 | Security | Someone opens the data folder → it holds only products, markets, dates, prices, quantities and a budget | Target not defined (checked by reading `data/`) | NFR-07 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-10 | Performance efficiency | The Shopper saves a price with about 760 prices loaded → all tabs and cards redraw | Target not defined. Alert work grows with the square of the prices per product; see [§11](11-risks-and-technical-debt.md) R-05 | None |
| QS-11 | Functional suitability | The Shopper checks an online price with a name of fewer than 3 letters, a store that is not one of the four, or a price that is not a number → a `BazarError` message, no level shown | `test_check_price_rejects_bad_input` in `tests/test_online_analysis.py` | FR-23, NFR-12 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-12 | Reliability | The online CSV files are missing when the app starts → the app opens, the Online Shops tab is empty and shows "Run 'python online_data.py' first" | `test_missing_data_is_reported_not_crashed` in `tests/test_online_analysis.py` | NFR-13 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-13 | Functional suitability | A grocery price of Tk 800,000 (a typing error) is in a raw shop file → the row is dropped; the same price for a medicine at Arogga is kept | `test_grocery_typo_is_dropped_but_expensive_medicine_is_kept` in `tests/test_online_data.py` | FR-24 ([RTM](../05-rtm/README.md#functional-requirements)) |
| QS-14 | Functional suitability (accuracy) | A Maintainer runs the analysis → the fair-price model (average of Ridge and k-NN) explains R² 0.66 of the log price on held-out product names; 5-fold grouped CV gives 0.661 ± 0.006 | Figures from the notebook (§7.4), not checked by a test threshold. The baseline (store and category median) scores R² 0.11 (the status table in `Final.md`) | FR-29 ([RTM](../05-rtm/README.md#functional-requirements)) |
| QS-15 | Reproducibility | Two runs of `python online_analysis.py` on the same files → the same tables, the same fair prices and the same charts | Target: identical outputs. The seed is fixed (`RANDOM_SEED = 42`). Target not verified by a test | NFR-09 ([RTM](../05-rtm/README.md#non-functional-requirements)) |

Test names refer to files in `Shasroi_Bazar/tests/`.

**Evidence:** `Shasroi_Bazar/tests/test_gui.py`, `Shasroi_Bazar/tests/test_manager.py`, `Shasroi_Bazar/tests/test_models.py`, `Shasroi_Bazar/tests/test_online_data.py`, `Shasroi_Bazar/tests/test_online_analysis.py`, `Shasroi_Bazar/config.py`, `Shasroi_Bazar/main.py`, `Shasroi_Bazar/final_term_analysis.ipynb`
