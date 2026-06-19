# MIRA - Health Prediction Application

A simple health-tracking web application built with **Python (Streamlit)** for the
Junior AI/ML Developer technical assessment (Task 1).

## What it does

- Stores patient records (Full Name, Date of Birth, Email, Glucose, Haemoglobin, Cholesterol)
- Full **CRUD** support: Create, Read, Update, Delete patient records
- **Input validation**: valid email format, DOB cannot be in the future, blood values must be valid positive numbers
- **Persistent storage** using SQLite (`patients.db`, created automatically on first run)
- **AI/ML-based health prediction**: when a record is saved or updated, the app analyzes
  the glucose, haemoglobin, and cholesterol values against standard clinical reference
  ranges and generates a risk assessment, stored in the **Remarks** field.

## Tech stack

- **Backend / Frontend**: Python + Streamlit (chosen because it lets a single Python
  codebase handle both UI and logic, which keeps the project simple to build, run, and
  demo within the assessment timeframe, while still cleanly separating concerns)
- **Database**: SQLite (no setup required, file-based, perfect for a small assessment project)
- **Prediction logic**: rule-based scoring model using standard clinical reference ranges
  (see `predictor.py` for details and reasoning)

## Project structure

```
health-prediction-app/
├── app.py          # Streamlit UI, validation, and CRUD wiring
├── database.py      # SQLite database layer (Create/Read/Update/Delete functions)
├── predictor.py      # AI/ML health risk prediction logic
├── requirements.txt
└── .gitignore
```

## How to run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

## Notes

- No API keys or secrets are required to run this project.
- The database file (`patients.db`) is excluded from version control via `.gitignore`
  and will be created automatically the first time you run the app.
