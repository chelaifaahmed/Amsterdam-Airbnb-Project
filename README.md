# <Project title>

Python for Data Science, M1, Université Paris Dauphine-PSL, campus de Tunis.

## Team
- <First name LAST NAME>
- <First name LAST NAME>

## Dataset
- **Name and source:** <dataset name, link to the page you downloaded it from>
- **Version or period:** <collection date, period or file names>
- **License:** <license of the data, as stated by the source>

## Setup (Windows PowerShell, Python 3.13)
```
py -3.13 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Getting the data
<Exact files to download, from where, and where to put them: data/...>. The raw files are never modified.

## Running the notebook
Open this folder in VS Code (File > Open Folder), select the .venv kernel, open project.ipynb, then Restart and Run All.
The notebook sits at the root of the project, next to src/, so that `from src.cleaning import ...` works.

## Before submitting
```
python selfcheck_project.py --run
```
It lists objective checks (files, imports, relative paths, assertions, AI Usage Statement). It does not grade.
