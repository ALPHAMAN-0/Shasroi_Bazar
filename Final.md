# Final-Term Project Requirements: CSC 4162 Programming in Python

**Fall 2026–27 Semester · Group project · Total: 40 marks**

This file explains everything in the course brief `Python_FinalTerm_ProjectRequirements.pdf`
(3 pages), section by section, and ends with a checklist that covers every requirement in it.
Sections 1 to 6 follow the PDF. The last two sections, "Applying this to Shasroi Bazar" and
"Complete checklist", are our own notes to help plan the work; they are not part of the PDF.

> **Deadline:** the report, source code and dataset must be submitted by
> **19 December 2026**. Presentations are on **20 December 2026 (Section B)** and
> **21 December 2026 (Section C)**.

---

## Contents

- [At a glance](#at-a-glance)
- [Project objective](#project-objective)
- [1. Project requirements: the Data Science workflow](#1-project-requirements-the-data-science-workflow)
- [2. Recommended Python libraries](#2-recommended-python-libraries)
- [3. Project presentation](#3-project-presentation)
- [4. Mark distribution](#4-mark-distribution)
- [5. Submission requirements](#5-submission-requirements)
- [6. Submission and presentation schedule](#6-submission-and-presentation-schedule)
- [How the final term connects to the mid-term](#how-the-final-term-connects-to-the-mid-term)
- [Applying this to Shasroi Bazar](#applying-this-to-shasroi-bazar)
- [Complete checklist](#complete-checklist)

---

## At a glance

| Item | Requirement |
|------|-------------|
| Course | CSC 4162 Programming in Python, Fall 2026–27 semester |
| Assessment type | Group project |
| Total marks | 40 |
| Project scope | A **continuation and extension of the group's mid-term project** |
| Main focus | Data collection, data processing, analysis, visualization, and machine learning **where appropriate** |
| Expected outcome | A **data-driven extension** of the existing Python application that generates **meaningful insights** from relevant data |
| Submit | Project report (maximum 7 pages), source code, dataset(s) |
| Submission date | 19 December 2026 |
| Presentation | 20 December 2026 (Section B), 21 December 2026 (Section C) |

---

## Project objective

Extend your **mid-term Python application** by adding a **Data Science workflow** that
processes, analyzes, visualizes and extracts meaningful insights from relevant data.

The final-term project must **build on the existing application**. It must not be a new,
unrelated project.

---

## 1. Project requirements: the Data Science workflow

The project must show an appropriate Data Science workflow in Python. The PDF lists eight
components, in this order:

```mermaid
flowchart LR
    A["1. Problem<br/>Definition"] --> B["2. Data<br/>Collection"]
    B --> C["3. Data<br/>Understanding"]
    C --> D["4. Exploratory Data<br/>Analysis (EDA)"]
    D --> E["5. Data Cleaning<br/>and Preparation"]
    E --> F["6. Data<br/>Visualization"]
    F --> G["7. Analytical Modeling<br/>(where appropriate)"]
    G --> H["8. Interpretation"]
```

### 1.1 Problem Definition

**The PDF says:** clearly identify the **problem**, the **objectives**, and the **analytical
questions** the project intends to address.

**In practice:**

- State the real-world problem in a few sentences.
- List the objectives of the extension.
- Write the analytical questions as concrete questions the data can answer.
- Explain how this extends the mid-term application (this is also marked, see
  [§4](#4-mark-distribution)).

### 1.2 Data Collection

**The PDF says:** obtain relevant data from **your application**, **public datasets**,
**APIs**, **surveys**, or **other appropriate sources**.

**In practice:**

- Use one or more of these sources: data your app already produces, a public dataset, an
  API, a survey, or another suitable source.
- Record where each dataset came from (name, link, date, licence). The marking asks for
  "source documentation" and the submission asks you to "clearly identify their sources".

### 1.3 Data Understanding

**The PDF says:** explore the dataset and examine its **structure**, **variables**,
**data types**, and **basic statistics**.

**In practice:**

- Show the shape (rows and columns) and what each column means.
- Show the data type of each variable (number, text, date, category).
- Show basic statistics (count, mean, median, min, max, standard deviation, and so on).

### 1.4 Exploratory Data Analysis (EDA)

**The PDF says:** investigate **patterns**, **trends**, **distributions**, and
**relationships** within the dataset.

**In practice:**

- Patterns: repeated behaviour or groups in the data.
- Trends: how values change over time.
- Distributions: how values are spread (for example, histograms or box plots).
- Relationships: how variables move together (for example, correlation or scatter plots).

### 1.5 Data Cleaning and Preparation

**The PDF says:** handle **missing values**, **duplicates**, **inconsistent data**, and
**other relevant data quality issues**.

**In practice:**

- Find and handle missing values (drop, fill, or explain why they are kept).
- Find and remove or merge duplicate rows.
- Fix inconsistent data (spelling, units, formats, categories).
- Handle any other quality problems you find, such as outliers or wrong values.
- Keep the processed dataset: it must be submitted "where applicable" ([§5](#5-submission-requirements)).

### 1.6 Data Visualization

**The PDF says:** create **appropriate visualizations** using **Matplotlib**, **Seaborn**,
or other relevant tools.

**In practice:**

- Choose a chart type that fits each question (line for trends, histogram or box plot for
  distributions, bar for comparisons, heatmap or scatter for relationships).
- Give every chart a title, axis labels and units.

### 1.7 Analytical Modeling (where appropriate)

**The PDF says:** apply suitable techniques such as **supervised** or **unsupervised**
learning methods to address the project's objectives.

**In practice:**

- Supervised learning: predict a known target (for example regression or classification).
- Unsupervised learning: find structure without a target (for example clustering).
- Evaluate the model (the marking asks for "model implementation and evaluation where
  applicable").
- This step is optional: see the note in [§2](#2-recommended-python-libraries).

### 1.8 Interpretation

**The PDF says:** explain the **findings**, **insights**, **limitations**, and **how the
analysis relates to the original project's problem**.

**In practice:**

- Answer each analytical question from step 1.1.
- Say what the results mean for the users of the application.
- Be honest about the limits of the data and the methods.
- Link the conclusions back to the mid-term problem.

---

## 2. Recommended Python libraries

| Library | Purpose |
|---------|---------|
| NumPy | Numerical operations and computations |
| Pandas | Data loading, cleaning, processing, and analysis |
| Matplotlib | Data visualization and plotting |
| Seaborn | Statistical visualization and exploratory analysis |
| Scikit-learn | Data preprocessing, machine learning, and model evaluation, where applicable |

> **Important:** machine learning is **not mandatory** for every project. Choose an
> analytical approach that fits your problem and dataset. A project built on **meaningful
> analysis and visualization, without machine learning, is acceptable**.

---

## 3. Project presentation

Each group must **present and demonstrate** its final-term project. The presentation should
cover:

1. The original application and its final-term extension.
2. The problem and the project objectives.
3. The dataset and the data processing workflow.
4. The exploratory analysis and the visualizations.
5. The analytical techniques or machine learning model, where applicable.
6. The key findings and conclusions.
7. A demonstration of the implemented project.

**All group members** should understand the whole project and be ready to answer questions
about their implementation and analysis.

---

## 4. Mark distribution

| Assessment criterion | Expected evidence | Marks |
|----------------------|-------------------|:-----:|
| Problem Definition and Project Extension | Clear problem, objectives, and a meaningful extension of the mid-term project | 4 |
| Data Collection and Understanding | Relevant dataset, source documentation, and dataset exploration | 5 |
| Data Cleaning and Preparation | Appropriate preprocessing and handling of data quality issues | 5 |
| EDA and Visualization | Meaningful analysis, appropriate visualizations, and exploration of patterns | 8 |
| Analysis/Modeling and Evaluation | Appropriate analytical approach, model implementation and evaluation where applicable | 8 |
| Findings and Interpretation | Meaningful insights, conclusions, and connection to the problem | 4 |
| Report and Code Quality | Report quality, code organization, and reproducibility | 3 |
| Presentation and Demonstration | Project demonstration, explanation, and understanding | 3 |
| **Total** | | **40** |

What this table shows:

- **EDA and Visualization** and **Analysis/Modeling and Evaluation** carry the most marks:
  8 each, 16 of 40 together.
- Data work (collection, understanding, cleaning) is worth 10 marks.
- "Reproducibility" is part of the code-quality mark: someone else should be able to run the
  code on the submitted data and get the same results.
- Analysis/Modeling is marked even without machine learning: the approach must still be
  appropriate and evaluated where applicable.

---

## 5. Submission requirements

Each group must submit:

| Submission | Requirement |
|------------|-------------|
| Project Report | **Maximum 7 pages**, explaining the project, data source, processing, analysis, visualizations, findings, and methodology |
| Source Code | All Python source files **or notebooks** needed to run the project |
| Dataset | The dataset(s) used, with their **sources clearly identified**; include the **processed dataset** where applicable |

---

## 6. Submission and presentation schedule

| Activity | Date |
|----------|------|
| Final Project Submission | **19 December 2026** |
| Project Presentation, Section B | **20 December 2026** |
| Project Presentation, Section C | **21 December 2026** |

> **Submission reminder:** submit the project report (maximum 7 pages), the source code and
> the dataset by **19 December 2026**. Groups must be ready to demonstrate their project on
> their assigned presentation date.

---

## How the final term connects to the mid-term

- The final-term PDF defines the scope as a "continuation and extension of the group's
  mid-term project" and says it "should build upon your existing application rather than
  introduce an entirely unrelated project".
- The mid-term brief (`Python_Midterm_Project_Requirements_Fall_26_27.pdf`) already said to
  choose an idea that "may be extended later with additional data-driven functionality for
  the final term".
- The mid-term focused on Python fundamentals, OOP, files, exceptions and one approved library.
  The final term adds a Data Science workflow on top of that application.

---

## Applying this to Shasroi Bazar

*Our note, not from the PDF.* Shasroi Bazar is the group's mid-term application: a Tkinter
desktop app that tracks food prices around Dhaka, flags Normal / Watch / Spike prices and plans
a weekly basket (see [README.md](README.md) and [docs/](docs/README.md)). This is where it
stands against the final-term workflow, based on the code in this repository on 2026-12-19.

| Workflow step | What already exists | What is still missing |
|---------------|---------------------|-----------------------|
| 1. Problem Definition | Mid-term problem: families do not know whether a price is normal or too high, or which market is cheaper (`Shasroi_Bazar/docs/REPORT.md`) | Analytical questions for the extension |
| 2. Data Collection | 759 WFP retail prices (10 products, 4 markets, 2024-01-15 to 2026-08-15) in `Shasroi_Bazar/data/dataset_prices.csv`, from HDX, licence CC BY-IGO; the user's own prices in `my_prices.csv`; the raw WFP file (about 34,000 rows) can be downloaded again | A written source description for the report |
| 3. Data Understanding | NumPy statistics per product (count, mean, median, min, max, standard deviation) in `analytics.py` | A dataset overview: columns, data types, value ranges |
| 4. EDA | None | Trends, distributions, relationships |
| 5. Data Cleaning | `prepare_dataset.py` keeps retail BDT prices, 4 markets, 10 products, dates from 2024, drops duplicate (product, market, date) rows and skips non-numeric prices; `file_handler.py` skips bad CSV rows | Missing-value and outlier handling. Example: `my_prices.csv` holds an egg price of Tk 6000 per piece (record `M0003`), a clear data-quality issue |
| 6. Visualization | None (no Matplotlib or Seaborn yet) | Charts |
| 7. Modeling | Rule-based z-score alert (not machine learning) | Optional: a supervised or unsupervised method, with evaluation |
| 8. Interpretation | None | Findings, limitations, link back to the price-alert problem |
| Libraries | NumPy only (`Shasroi_Bazar/requirements.txt`) | Pandas, Matplotlib, Seaborn, Scikit-learn as needed |

Possible analytical questions that this data could answer (ideas only, not done yet):

- How did the price of each product change from January 2024 to August 2026, and are there
  seasonal patterns (for example onion, potato and green chilli)?
- Is one market consistently cheaper than the others for each product?
- Are perishable products really more volatile than the others? This would test the looser
  alert limits used in the mid-term app.
- Which products' prices move together (correlation)?
- Can next month's price be predicted from past prices (supervised regression), and how
  accurate is it?
- Do products or markets fall into groups with similar price behaviour (clustering)?

Known limits to mention in the interpretation: WFP collects prices about once a month; onion
has only 21 rows and potato 26; the data ends in August 2026.

---

## Complete checklist

Every requirement in the PDF, as a checklist.

**Scope**

- [ ] The project extends the group's mid-term application (not an unrelated project)
- [ ] The extension is data-driven and produces meaningful insights

**Data Science workflow (§1)**

- [ ] Problem definition: problem, objectives and analytical questions
- [ ] Data collection from the application, public datasets, APIs, surveys or other sources
- [ ] Source of every dataset documented
- [ ] Data understanding: structure, variables, data types, basic statistics
- [ ] EDA: patterns, trends, distributions, relationships
- [ ] Cleaning: missing values handled
- [ ] Cleaning: duplicates handled
- [ ] Cleaning: inconsistent data handled
- [ ] Cleaning: other data-quality issues handled
- [ ] Visualizations with Matplotlib, Seaborn or another suitable tool
- [ ] Analytical modeling (supervised or unsupervised) where appropriate, with evaluation; or a
      clear reason why analysis and visualization alone fit the problem
- [ ] Interpretation: findings, insights, limitations, link to the original problem

**Libraries (§2)**

- [ ] Suitable libraries chosen from NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn (or other
      relevant tools)

**Presentation (§3)**

- [ ] Original application and its extension
- [ ] Problem and objectives
- [ ] Dataset and data processing workflow
- [ ] Exploratory analysis and visualizations
- [ ] Analytical techniques or ML model, where applicable
- [ ] Key findings and conclusions
- [ ] Live demonstration of the project
- [ ] Every group member can explain the implementation and analysis

**Code quality (§4)**

- [ ] Code is organized
- [ ] Results are reproducible from the submitted code and data

**Submission (§5, §6)**

- [ ] Project report, maximum 7 pages: project, data source, processing, analysis,
      visualizations, findings, methodology
- [ ] All Python source files or notebooks needed to run the project
- [ ] Dataset(s) with sources clearly identified
- [ ] Processed dataset included where applicable
- [ ] Submitted by 19 December 2026
- [ ] Ready to present on the assigned date (Section B: 20 December 2026, Section C:
      21 December 2026)
