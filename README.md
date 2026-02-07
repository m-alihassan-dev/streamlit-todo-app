# Streamlit To-Do List App

A minimal Streamlit-powered To-Do list web app for adding and removing tasks.

**Files**
- [app.py](app.py) — main Streamlit application.
- [requirements.txt](requirements.txt) — Python package dependencies.

**Prerequisites**
- Python 3.8 or newer
- pip

**Install**

Create a virtual environment (recommended):

```bash
python -m venv .venv
# Activate the venv (PowerShell)
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

**Run**

```bash
streamlit run app.py
```

Then open the displayed local URL in your browser.

**Usage**
- Type a task into the input box and click "New Task" to add it.
- Click the ❌ button next to a task to remove it.

**Notes**
- Tasks are stored in the Streamlit session state and will reset when the app restarts.

**License**
MIT — adapt as needed.
