# 10. Quality Requirements

The quality goals from [§1](01-introduction-and-goals.md#quality-goals) as concrete,
checkable scenarios.

## Quality tree

```mermaid
flowchart LR
    Q["Quality"] --> R["Reliability"]
    Q --> F["Functional suitability"]
    Q --> M["Maintainability"]
    Q --> U["Usability"]
    Q --> S["Security"]
    Q --> P["Performance efficiency"]
    R --> QS01["QS-01 wrong input"]
    R --> QS02["QS-02 broken basket file"]
    R --> QS03["QS-03 bad CSV rows"]
    F --> QS04["QS-04 duplicate price"]
    F --> QS05["QS-05 read-only WFP prices"]
    M --> QS06["QS-06 change an alert limit"]
    M --> QS07["QS-07 tests without a display"]
    U --> QS08["QS-08 scaled screen"]
    S --> QS09["QS-09 no personal data"]
    P --> QS10["QS-10 refresh after a change"]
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
| QS-07 | Maintainability | A Maintainer runs `python -m unittest` on a machine without a display → the 5 window tests are skipped, the other 49 run | `skipUnless(HAS_SCREEN)` in `tests/test_gui.py` | NFR-05 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-08 | Usability | The Shopper opens the app on a Windows screen at 150 % scaling → text is sharp and the window fits above the taskbar | Target not defined (no automated test) | NFR-08 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-09 | Security | Someone opens the data folder → it holds only products, markets, dates, prices, quantities and a budget | Target not defined (checked by reading `data/`) | NFR-07 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-10 | Performance efficiency | The Shopper saves a price with about 760 prices loaded → all tabs and cards redraw | Target not defined. Alert work grows with the square of the prices per product; see [§11](11-risks-and-technical-debt.md) R-05 | None |

Test names refer to files in `Shasroi_Bazar/tests/`.

**Evidence:** `Shasroi_Bazar/tests/test_gui.py`, `Shasroi_Bazar/tests/test_manager.py`, `Shasroi_Bazar/tests/test_models.py`, `Shasroi_Bazar/config.py`, `Shasroi_Bazar/main.py`
