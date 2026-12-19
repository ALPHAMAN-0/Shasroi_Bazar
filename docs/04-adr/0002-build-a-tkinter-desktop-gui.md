---
status: accepted
date: 2026-11-12
decision-makers: project maintainers
---

# Build a Tkinter desktop GUI

## Context and Problem Statement

The course brief (`Python_Midterm_Project_Requirements_Fall_26_27.pdf`, FR-1 and §6) asks for
user interaction through a GUI, a visual interface or a menu, built with an approved library
(NumPy, Pygame or Tkinter; anything else needs the instructor's approval). The intended users
are families and students who shop at the bazar, not developers. What kind of interface should
the app have?

## Decision Drivers

* Only approved libraries may be used without asking.
* Users should not have to type commands (`Shasroi_Bazar/docs/REPORT.md` §8).
* The app needs forms, dropdowns, tables, tabs and clear error messages.
* It must run offline on one computer.

## Considered Options

* Tkinter (`ttk`) desktop window
* Text menu in the terminal
* Pygame window
* Local web app (for example Flask)

## Decision Outcome

Chosen option: "Tkinter (`ttk`) desktop window", because it is an approved library that ships
with Python on Windows and macOS, and its widgets (`Notebook`, `Treeview`, `Combobox`,
`messagebox`, `Progressbar`) cover every screen the app needs.

### Consequences

* Good, because the GUI adds no package to `requirements.txt`.
* Good, because read-only dropdowns for product and market remove a whole class of input errors.
* Good, because all colours and fonts live in one place (`Shasroi_Bazar/theme.py`).
* Bad, because the window tests need a display and are skipped on a headless machine
  (`Shasroi_Bazar/tests/test_gui.py`).
* Bad, because the look is tuned for Windows: the font is "Segoe UI" and `main.py` calls a
  Windows-only DPI function. Other systems fall back to a default font (inferred).
* Bad, because it is a single-user app; data cannot be shared between computers.

### Confirmation

`Shasroi_Bazar/main.py` starts `BazarApp` from `Shasroi_Bazar/gui.py`, which subclasses
`tk.Tk`. `Shasroi_Bazar/requirements.txt` lists no GUI package.

## Pros and Cons of the Options

### Text menu in the terminal

* Good, because it is the simplest to build and test.
* Bad, because users must type choices and IDs, which the report wanted to avoid (inferred).
* Bad, because tables of 760 prices are hard to read in a terminal (inferred).

### Pygame window

* Good, because it is an approved library.
* Bad, because it is built for games and has no form, table or dropdown widgets (inferred).

### Local web app (for example Flask)

* Good, because a browser UI is familiar.
* Bad, because Flask is not on the approved list and would need the instructor's approval
  (brief §6).

## More Information

Backfilled on 2026-12-19 from the code. Evidence: `Shasroi_Bazar/gui.py`,
`Shasroi_Bazar/theme.py`, `Shasroi_Bazar/main.py`, `Shasroi_Bazar/docs/REPORT.md` §8. The
original reasoning was not recorded; points marked (inferred) are reconstructed. The window is
described in [C4 Level 3](../03-c4-model/03-component.md).
