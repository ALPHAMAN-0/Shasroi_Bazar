# 4. Solution Strategy

The main ideas behind the design and the decision that records each one.

| Goal or problem | Approach | Decision |
|-----------------|----------|----------|
| Users who do not use a terminal | A Tkinter window with four tabs, read-only dropdowns for product and market, coloured alert badges and message boxes | [ADR-0002](../04-adr/0002-build-a-tkinter-desktop-gui.md) |
| Statistics and basket totals without hiding the logic | NumPy computes mean, median, min, max, sample std and dot products; plain Python decides levels, cheapest market and budget status | [ADR-0003](../04-adr/0003-use-numpy-for-calculations-and-plain-python-for-rules.md) |
| Data must persist, in formats the brief names | JSON for products and the basket, CSV for prices, TXT for reports; load everything at start, rewrite the changed file after each change | [ADR-0004](../04-adr/0004-store-data-in-local-json-and-csv-files.md) |
| Top-level decomposition: one desktop process, split into layers | Main Window → Bazar Manager → Validators / Analytics / File Handler / Domain Models, with Config for constants | [ADR-0005](../04-adr/0005-separate-modules-behind-a-single-bazar-manager.md) |
| A new user has no price history | Ship 759 real WFP prices, filtered once by a script and kept read-only and separate from the Shopper's prices | [ADR-0006](../04-adr/0006-seed-with-read-only-wfp-prices-prepared-offline.md) |
| "Is this price too high?" | Two rules, z-score against older prices and percent over a reference price; Spike when both hit, Watch when one hits; looser limits for perishable products through a subclass | [ADR-0007](../04-adr/0007-flag-prices-with-two-rules-and-looser-perishable-limits.md) |
| Reliability (quality goal 1) | Every user error is a `BazarError` that the window shows without closing; file loaders return a list of problems instead of raising; unexpected callback errors go to a message box | [ADR-0005](../04-adr/0005-separate-modules-behind-a-single-bazar-manager.md), [§8 Error handling](08-crosscutting-concepts.md#error-handling) |
| Correctness (quality goal 2) | Validate before changing anything; block duplicate (product, market, date) keys with a set; unit tests for each module | [§8 Input validation](08-crosscutting-concepts.md#input-validation), [§8 Testing](08-crosscutting-concepts.md#testing-approach) |
| Maintainability (quality goal 3) | One job per module, all constants in `config.py`, logic testable with a temporary data folder | [ADR-0005](../04-adr/0005-separate-modules-behind-a-single-bazar-manager.md) |
| Usability (quality goal 4) | Summary cards always visible, colours per alert level, `screen_factor()` scaling and Windows DPI awareness | [ADR-0002](../04-adr/0002-build-a-tkinter-desktop-gui.md) |
| Privacy (quality goal 5) | Store only products, markets, dates, prices, quantities and a budget | [§8 Privacy](08-crosscutting-concepts.md#privacy) |
| Deployment | Run from source: clone, `pip install -r requirements.txt`, `python main.py`; no server | [§7](07-deployment-view.md) |

**Evidence:** `Shasroi_Bazar/gui.py`, `Shasroi_Bazar/manager.py`, `Shasroi_Bazar/analytics.py`, `Shasroi_Bazar/file_handler.py`, `Shasroi_Bazar/prepare_dataset.py`, `README.md`
