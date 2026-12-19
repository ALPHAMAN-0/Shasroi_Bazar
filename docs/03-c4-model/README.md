# C4 model

The [C4 model](https://c4model.com) by Simon Brown shows a software architecture as maps at
different zoom levels. Each level zooms into one box of the level above it.

| Level | Diagram | Shows | Audience |
|-------|---------|-------|----------|
| 1 | [System Context](01-system-context.md) | Shasroi Bazar as one box, its users and the outside systems | Everyone |
| 2 | [Container](02-container.md) | The Desktop App, its data files, the reports folder and the dataset script | Technical people |
| 3 | [Component](03-component.md) | The Python modules inside the Desktop App | Developers |
| 4 | [Code](04-code.md) | The domain classes and the error classes | Developers |
| + | [Deployment](05-deployment.md) | How the app gets onto a computer and runs there | Developers, maintainers |

A "container" in C4 is anything that runs or stores data on its own: here the running Python
program, the folder of data files, the reports folder and the separate dataset script. It is
not a Docker container.

These diagrams are the single source. The [arc42](../02-arc42/README.md) pages link here
instead of copying them.

## Legend

```mermaid
flowchart LR
    p(["<b>Person</b>"])
    s["<b>Software system</b><br/>this one"]
    c["<b>Container</b>"]
    k["<b>Component</b>"]
    x["<b>External system</b>"]
    d[("<b>Data store</b>")]
    classDef c4person fill:#08427b,stroke:#052e56,color:#ffffff
    classDef c4system fill:#1168bd,stroke:#0b4884,color:#ffffff
    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4component fill:#85bbf0,stroke:#5d82a8,color:#000000
    classDef c4external fill:#999999,stroke:#6b6b6b,color:#ffffff
    class p c4person
    class s c4system
    class c,d c4container
    class k c4component
    class x c4external
```

A dashed box is a boundary (a system or a container seen from inside). In the deployment
diagram, a box with a dotted blue border is an artifact (a file that is copied, not run).

## Notation rules

1. Every element shows its name, its type in brackets, its technology and one line on what it does.
2. Every arrow points one way and has a label: what it does, plus the technology.
3. Every diagram has a heading with its level and scope.
4. At most about 15–20 elements per diagram.
5. The same names are used in every level, in arc42, in the ADRs and in the RTM.
6. Only what exists: every element and arrow is backed by code, config or the README.
   Labels marked `(inferred)` describe behaviour the code relies on but does not show.

## Names used everywhere

| Name | Kind | Where it lives |
|------|------|----------------|
| Shopper | Person | Uses the window to record prices and plan a basket |
| Maintainer | Person | Rebuilds the dataset and runs the tests |
| Shasroi Bazar | Software system | This repository. The window and report title say "BazarWatch BD" |
| Desktop App | Container | `Shasroi_Bazar/main.py` and the modules it imports |
| Data Files | Container (data store) | `Shasroi_Bazar/data/` |
| Reports Folder | Container (data store) | `Shasroi_Bazar/reports/`, created on the first report |
| Dataset Prep Script | Container | `Shasroi_Bazar/prepare_dataset.py` |
| WFP Food Prices Dataset | External system | CSV file on HDX, downloaded by hand |
| TCB Price List | External system | Official prices the Shopper types in by hand |
| Windows OS | External system | Display scaling API called from `main.py` |
