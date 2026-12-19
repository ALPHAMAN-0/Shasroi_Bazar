# C4 Deployment: how Shasroi Bazar gets onto a computer and runs

There is no server, installer or CI pipeline. The README tells the Shopper to clone the
GitHub repository, install the packages in `requirements.txt` with pip and run `python main.py`.
Everything then runs on that one computer. The final-term extension adds three commands for
the online data (`online_data.py`, `online_analysis.py`) and the notebook. This diagram is based
only on those README steps, `requirements.txt` and `.gitignore`. Updated on 2026-12-19.

```mermaid
flowchart TB
    subgraph github ["GitHub [Deployment node: git hosting]"]
        repo["<b>Repository</b><br/>[Artifact: source, data files, docs]"]
    end
    subgraph pypi ["PyPI [Deployment node: package index]"]
        packages["<b>numpy, pandas, matplotlib, seaborn,<br/>scikit-learn, jupyter</b><br/>[Artifact: Python packages, minimum versions]"]
    end
    subgraph pc ["Shopper's computer [Deployment node: Windows, macOS or Linux]"]
        subgraph py ["Python 3.10+ with Tkinter [Deployment node: runtime]"]
            appI["<b>Desktop App</b><br/>[Container: python main.py]"]
        end
        subgraph folder ["Shasroi_Bazar folder [Deployment node: local disk]"]
            dataI[("<b>Data Files</b><br/>[Container: data/]")]
            onlineI[("<b>Online Data Files</b><br/>[Container: data/online/]")]
            reportsI[("<b>Reports Folder</b><br/>[Container: reports/]")]
            figuresI[("<b>Figures Folder</b><br/>[Container: figures/]")]
        end
    end
    subgraph dev ["Maintainer's computer [Deployment node: any OS with Python 3.10+]"]
        prepI["<b>Dataset Prep Script</b><br/>[Container: python prepare_dataset.py]"]
        onlineScripts["<b>Online Data and Analysis Scripts</b><br/>[Container: python online_data.py, python online_analysis.py]"]
        notebookI["<b>Analysis Notebook</b><br/>[Container: Jupyter, final_term_analysis.ipynb]"]
        raw["<b>wfp_food_prices_bgd.csv</b><br/>[Artifact: in data/raw/, gitignored]"]
        rawOnline["<b>Four raw shop CSV files</b><br/>[Artifact: in data/online/raw/]"]
    end

    repo -->|"Copied with<br/>[git clone]"| folder
    packages -->|"Installed with<br/>[pip install -r requirements.txt]"| py
    packages -->|"Installed with<br/>[pip install -r requirements.txt]"| dev
    appI -->|"Reads and writes<br/>[JSON, CSV]"| dataI
    appI -->|"Reads the clean table and price check<br/>[CSV]"| onlineI
    appI -->|"Writes<br/>[TXT]"| reportsI
    prepI -->|"Reads<br/>[CSV]"| raw
    prepI -->|"Writes dataset_prices.csv,<br/>committed to<br/>[git push]"| repo
    rawOnline -->|"Read by<br/>[python online_data.py]"| onlineScripts
    onlineScripts -->|"Writes products_clean.csv, price_check.csv,<br/>staples CSV and figures"| onlineI
    onlineScripts -->|"Saves fig01 to fig10<br/>[PNG]"| figuresI
    notebookI -->|"Imports the same modules and<br/>writes the same files"| onlineI

    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4artifact fill:#ffffff,stroke:#438dd5,color:#000000,stroke-dasharray:3 3
    class appI,dataI,onlineI,reportsI,figuresI,prepI,onlineScripts,notebookI c4container
    class repo,packages,raw,rawOnline c4artifact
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
| GitHub | Deployment node | git hosting | Holds the source code, the ready-made `dataset_prices.csv`, the processed `products_clean.csv`, the raw online CSV files and these docs |
| PyPI | Deployment node | Python package index | Provides the packages in `Shasroi_Bazar/requirements.txt`: `numpy>=1.24`, `pandas>=2.1`, `matplotlib>=3.8`, `seaborn>=0.13`, `scikit-learn>=1.3`, and `jupyter` (only to open the notebook) |
| Shopper's computer | Deployment node | Windows, macOS or Linux | Runs the app. On Ubuntu, Tkinter may need `sudo apt install python3-tk` (README) |
| Python 3.10+ with Tkinter | Deployment node | CPython 3.10 or newer | Needed because function signatures use `X \| None` type hints, which Python 3.9 and older reject |
| Shasroi_Bazar folder | Deployment node | Local disk | `config.BASE_FOLDER` is the folder of `config.py`, so `data/`, `data/online/`, `figures/` and `reports/` always sit next to the code |
| Desktop App | Container | `python main.py` | See [Level 2](02-container.md) |
| Data Files, Online Data Files, Reports Folder, Figures Folder | Container | Files | See [Level 2](02-container.md) |
| Maintainer's computer | Deployment node | Any OS with Python 3.10+ | Runs `prepare_dataset.py` after a manual download from HDX; runs the online scripts and the notebook after copying the raw shop files |
| Dataset Prep Script, Online Data and Analysis Scripts, Analysis Notebook | Container | `python prepare_dataset.py`, `python online_data.py`, `python online_analysis.py`, Jupyter | See [Level 2](02-container.md) |

## Relationships

| From | To | Description | Protocol / technology |
|------|----|-------------|-----------------------|
| GitHub | Shasroi_Bazar folder | The repository is cloned; the app folder is `Shasroi_Bazar/` inside it | `git clone` over HTTPS |
| PyPI | Python runtime and Maintainer's computer | The packages are installed | `pip install -r requirements.txt` |
| Desktop App | Data Files | Load at start, save after each change | `json`, `csv` |
| Desktop App | Online Data Files | Read the clean table, price check and staples at start; no write | `pandas.read_csv` |
| Desktop App | Reports Folder | Save a report | Text file |
| Dataset Prep Script | Raw WFP file | Reads the raw rows | `csv.DictReader` |
| Dataset Prep Script | GitHub | The new `dataset_prices.csv` is committed so Shoppers get it with the code (inferred from the file being tracked) | `git push` |
| Online Data and Analysis Scripts | Online Data Files, Figures Folder | Write the clean table, the price check, the staples file and the ten charts | `pandas`, Matplotlib |

## Commands, in order

The commands below are the ones written in `Shasroi_Bazar/README.md`. Run them from the
`Shasroi_Bazar` folder.

| Step | Command | What it makes | Who needs it |
|------|---------|---------------|--------------|
| Install | `pip install -r requirements.txt` | The packages | Everyone |
| Run the app | `python main.py` | Opens the window with the five tabs | Shopper |
| Clean the online data | `python online_data.py` | `data/online/products_clean.csv` (a few seconds) | Maintainer, after the raw files change |
| Analyse the online data | `python online_analysis.py` | Tables, `figures/fig01` to `fig10`, and the models (about one minute) | Maintainer |
| Run the workflow | Open `final_term_analysis.ipynb` and run all cells | The same results, with the reasoning in words | Maintainer, reviewer |
| Run the tests | `python -m unittest -v` | Runs the unit tests on a temporary copy of the data | Maintainer |

On macOS with Python 3.14 and Tk 9, the README gives a list of test modules that leaves out
`tests/test_gui.py`, because that file can make Python crash when it exits.

Production hosting: not applicable, it is a local desktop app with no server.

**Evidence:** `README.md`, `Shasroi_Bazar/README.md`, `Shasroi_Bazar/requirements.txt`, `Shasroi_Bazar/.gitignore`, `Shasroi_Bazar/config.py`, `Shasroi_Bazar/prepare_dataset.py`, `Shasroi_Bazar/online_data.py`, `Shasroi_Bazar/online_analysis.py`, `Shasroi_Bazar/final_term_analysis.ipynb`
