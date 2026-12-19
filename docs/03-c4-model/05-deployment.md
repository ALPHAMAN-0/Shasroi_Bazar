# C4 Deployment: how Shasroi Bazar gets onto a computer and runs

There is no server, installer or CI pipeline. The README tells the Shopper to clone the
GitHub repository, install NumPy with pip and run `python main.py`. Everything then runs on
that one computer. This diagram is based only on those README steps and `.gitignore`.

```mermaid
flowchart TB
    subgraph github ["GitHub [Deployment node: git hosting]"]
        repo["<b>Repository</b><br/>[Artifact: source, data files, docs]"]
    end
    subgraph pypi ["PyPI [Deployment node: package index]"]
        numpy["<b>numpy 1.24 or newer</b><br/>[Artifact: Python package]"]
    end
    subgraph pc ["Shopper's computer [Deployment node: Windows, macOS or Linux]"]
        subgraph py ["Python 3.10+ with Tkinter [Deployment node: runtime]"]
            appI["<b>Desktop App</b><br/>[Container: python main.py]"]
        end
        subgraph folder ["Shasroi_Bazar folder [Deployment node: local disk]"]
            dataI[("<b>Data Files</b><br/>[Container: data/]")]
            reportsI[("<b>Reports Folder</b><br/>[Container: reports/]")]
        end
    end
    subgraph dev ["Maintainer's computer [Deployment node: any OS with Python 3.10+]"]
        prepI["<b>Dataset Prep Script</b><br/>[Container: python prepare_dataset.py]"]
        raw["<b>wfp_food_prices_bgd.csv</b><br/>[Artifact: in data/raw/, gitignored]"]
    end

    repo -->|"Copied with<br/>[git clone]"| folder
    numpy -->|"Installed with<br/>[pip install -r requirements.txt]"| py
    appI -->|"Reads and writes<br/>[JSON, CSV]"| dataI
    appI -->|"Writes<br/>[TXT]"| reportsI
    prepI -->|"Reads<br/>[CSV]"| raw
    prepI -->|"Writes dataset_prices.csv,<br/>committed to<br/>[git push]"| repo

    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4artifact fill:#ffffff,stroke:#438dd5,color:#000000,stroke-dasharray:3 3
    class appI,dataI,reportsI,prepI c4container
    class repo,numpy,raw c4artifact
    style github fill:none,stroke:#444444
    style pypi fill:none,stroke:#444444
    style pc fill:none,stroke:#444444
    style py fill:none,stroke:#444444
    style folder fill:none,stroke:#444444
    style dev fill:none,stroke:#444444
```

Legend: dark blue boxes are containers; white boxes with a dotted blue border are artifacts
(files that are copied, not run).

## Elements

| Element | Type | Technology | Responsibility |
|---------|------|------------|----------------|
| GitHub | Deployment node | git hosting | Holds the source code, the ready-made `dataset_prices.csv` and these docs |
| PyPI | Deployment node | Python package index | Provides `numpy>=1.24` (`Shasroi_Bazar/requirements.txt`) |
| Shopper's computer | Deployment node | Windows, macOS or Linux | Runs the app. On Ubuntu, Tkinter may need `sudo apt install python3-tk` (README) |
| Python 3.10+ with Tkinter | Deployment node | CPython 3.10 or newer | Needed because function signatures use `X \| None` type hints, which Python 3.9 and older reject |
| Shasroi_Bazar folder | Deployment node | Local disk | `config.BASE_FOLDER` is the folder of `config.py`, so `data/` and `reports/` always sit next to the code |
| Desktop App | Container | `python main.py` | See [Level 2](02-container.md) |
| Data Files, Reports Folder | Container | Files | See [Level 2](02-container.md) |
| Maintainer's computer | Deployment node | Any OS with Python 3.10+ | Runs `prepare_dataset.py` after a manual download from HDX |
| Dataset Prep Script | Container | `python prepare_dataset.py` | See [Level 2](02-container.md) |

## Relationships

| From | To | Description | Protocol / technology |
|------|----|-------------|-----------------------|
| GitHub | Shasroi_Bazar folder | The repository is cloned; the app folder is `Shasroi_Bazar/` inside it | `git clone` over HTTPS |
| PyPI | Python runtime | NumPy is installed | `pip install -r requirements.txt` |
| Desktop App | Data Files | Load at start, save after each change | `json`, `csv` |
| Desktop App | Reports Folder | Save a report | Text file |
| Dataset Prep Script | Raw WFP file | Reads the raw rows | `csv.DictReader` |
| Dataset Prep Script | GitHub | The new `dataset_prices.csv` is committed so Shoppers get it with the code (inferred from the file being tracked) | `git push` |

Production hosting: not applicable, it is a local desktop app with no server.

**Evidence:** `README.md`, `Shasroi_Bazar/README.md`, `Shasroi_Bazar/requirements.txt`, `Shasroi_Bazar/.gitignore`, `Shasroi_Bazar/config.py`, `Shasroi_Bazar/prepare_dataset.py`
