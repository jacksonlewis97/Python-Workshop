# Module 0 — Virtual Environments & Package Management

"""
WHY VIRTUAL ENVIRONMENTS?

Imagine you are working on two Python projects at the same time:
  - Project A needs version 1.0 of a library
  - Project B needs version 3.0 of the same library

Without virtual environments, installing one version breaks the other project.
A virtual environment is an isolated Python installation just for one project.

Think of it like separate toolboxes — each project gets its own, so tools never clash.
"""

# ─────────────────────────────────────────────
# FOLLOW ALONG: Run these commands in your terminal (not in Python)
# ─────────────────────────────────────────────

"""
STEP 1: Create a virtual environment
--------------------------------------
Windows / Mac / Linux:
    python -m venv venv

This creates a folder called 'venv' with a private copy of Python.


STEP 2: Activate it
--------------------------------------
Mac/Linux:
    source venv/bin/activate

Windows (Command Prompt):
    venv\Scripts\activate

Windows (PowerShell):
    venv\Scripts\Activate.ps1

You will see (venv) appear at the start of your terminal prompt.
That means the environment is active — any packages you install go HERE only.


STEP 3: Install packages
--------------------------------------
    pip install rich

'rich' is a library that makes terminal output pretty.
We will use it later in the bootcamp.

You can also install everything at once from a list:
    pip install -r requirements.txt


STEP 4: Verify what is installed
--------------------------------------
    pip list
    pip show rich


STEP 5: Freeze your dependencies (for sharing projects)
--------------------------------------
    pip freeze > requirements.txt

This saves every package + version to a file so others can recreate your environment exactly.


STEP 6: Deactivate when you are done
--------------------------------------
    deactivate
"""

# ─────────────────────────────────────────────
# CHECKPOINT: Open a terminal and complete steps 1–4.
# Ask for help if you see any errors.
# ─────────────────────────────────────────────
