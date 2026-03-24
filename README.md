# Python Bootcamp

Welcome! This repo contains all starter files and data for today's four-hour Python bootcamp.

## Session Flow

| # | Topic | Folder |
|---|-------|--------|
| 0 | Virtual Environment Setup | `00_venv_setup/` |
| 1 | Variables & Data Types | `01_variables/` |
| 2 | Functions | `02_functions/` |
| 3 | Control Flow | `03_control_flow/` |
| 4 | Collections | `04_collections/` |
| 5 | Classes | `05_classes/` |
| 6 | File I/O | `06_file_io/` |

## Setup (Do This First!)

```bash
# 1. Clone this repo
git clone <repo-url>
cd python_bootcamp

# 2. Create and activate a virtual environment
python -m venv venv

# On Mac/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate

# 3. Install packages
pip install -r requirements.txt

# 4. Confirm it worked
python --version
pip list
```

## Theme

All exercises are built around a **public library management system**. By the end, you will have
a working script that loads books from a CSV file, lets librarians manage a collection, and
saves changes back to disk — using every concept covered today.

## Sample Data

The `data/` folder contains:
- `books.csv` — starter book catalog
- `members.csv` — library member list
