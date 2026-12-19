# Architecture Decision Records

This folder records the significant technical decisions of Shasroi Bazar in the
[MADR](https://adr.github.io/madr/) format: one file per decision, numbered, never deleted.

ADR-0002 to ADR-0007 were backfilled from the code on 2026-12-19. Their date is the day the
code first appeared in git (commit `12f9025`, 2026-11-12).

| ADR | Title | Status | Date |
|-----|-------|--------|------|
| [0001](0001-use-markdown-architectural-decision-records.md) | Use Markdown Architectural Decision Records | accepted | 2026-12-19 |
| [0002](0002-build-a-tkinter-desktop-gui.md) | Build a Tkinter desktop GUI | accepted | 2026-11-12 |
| [0003](0003-use-numpy-for-calculations-and-plain-python-for-rules.md) | Use NumPy for calculations and plain Python for the rules | accepted | 2026-11-12 |
| [0004](0004-store-data-in-local-json-and-csv-files.md) | Store data in local JSON and CSV files | accepted | 2026-11-12 |
| [0005](0005-separate-modules-behind-a-single-bazar-manager.md) | Separate modules behind a single Bazar Manager | accepted | 2026-11-12 |
| [0006](0006-seed-with-read-only-wfp-prices-prepared-offline.md) | Seed the app with read-only WFP prices prepared offline | accepted | 2026-11-12 |
| [0007](0007-flag-prices-with-two-rules-and-looser-perishable-limits.md) | Flag prices with two rules and looser limits for perishable products | accepted | 2026-11-12 |

## Adding a decision

1. Copy [template.md](template.md) to the next free number: `NNNN-short-title.md`.
2. Fill it in with `status: proposed` and open a pull request with the code change.
3. Set `status: accepted` when the pull request is merged, and add a row to this table and to
   [arc42 §9](../02-arc42/09-architecture-decisions.md).
4. To change an accepted decision, write a new ADR and set the old one to
   `superseded by ADR-NNNN`. Do not edit the old ADR's content.
