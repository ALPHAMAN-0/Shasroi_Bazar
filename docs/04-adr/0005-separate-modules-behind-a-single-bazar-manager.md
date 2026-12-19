---
status: accepted
date: 2026-11-12
decision-makers: project maintainers
---

# Separate modules behind a single Bazar Manager

## Context and Problem Statement

The brief asks for a structured implementation (FR-6) and lists the expected parts: a data
model class, a manager class, validation functions, calculation functions, file functions and
interface functions (§7). The logic should also be testable without opening a window. How
should the code be split?

## Decision Drivers

* Match the structure in brief §7 so each part is easy to explain.
* Test validation, analysis and file handling without a display.
* One place where all errors for the user come from.

## Considered Options

* Layered modules, with the GUI calling only `BazarManager`
* One file with the logic inside the button callbacks
* One controller class per tab (inferred)

## Decision Outcome

Chosen option: "Layered modules, with the GUI calling only `BazarManager`". The original
docstring of `manager.py` said: the GUI never touches files or does calculations itself; it
asks the manager, and the manager uses `validators.py`, `analytics.py` and `file_handler.py`.

### Consequences

* Good, because `Shasroi_Bazar/tests/test_manager.py` tests every operation with a temporary
  data folder and no window.
* Good, because each module maps to one row of brief §7.
* Good, because the GUI catches one exception type, `BazarError`, for every user error.
* Bad, because `BazarManager` has many jobs: loading and saving, add / edit / delete, search,
  alerts, statistics, the basket and the report text.
* Bad, because every change calls `refresh_all()`, which recomputes all alerts several times.
  This is fine for 760 records but grows quadratically (see
  [arc42 §11](../02-arc42/11-risks-and-technical-debt.md)).

### Confirmation

Of the project's own modules, `Shasroi_Bazar/gui.py` imports only `config`, `theme`,
`manager` and `BazarError` from `validators`, and it contains no `open(` call. A GUI change that reads files or does maths
directly should fail code review.

## Pros and Cons of the Options

### One file with the logic inside the button callbacks

* Good, because there are fewer files.
* Bad, because the brief says not to put all logic in one large block (FR-6), and the logic
  could not be tested without a window.

### One controller class per tab

* Good, because each tab would be small.
* Bad, because the tabs share the same records, alerts and basket, so state would be split
  or duplicated (inferred).

## More Information

Backfilled on 2026-12-19 from the code. Evidence: `Shasroi_Bazar/manager.py`,
`Shasroi_Bazar/gui.py`, the module docstring removed in commit `4c1f296`. Points marked
(inferred) are reconstructed. The modules are drawn in
[C4 Level 3](../03-c4-model/03-component.md).
