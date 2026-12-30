# Business Analytics Dashboard

An interactive employee and salary analytics project built using Python, pandas, Streamlit, and Plotly. The dashboard supports exploring headcount and salary patterns across departments, countries, and business units.

## Features

- Interactive filters for department, country, and business unit
- Employee count, total annual salary, and maximum annual salary
- Salary distribution by department and aggregated salary by business unit
- Filtered table and descriptive statistics
- Clear feedback when filters match no records

## Data and privacy

This demonstration uses a reproducible synthetic dataset of 1,000 fictional employee records. Identifiers, roles, organizational categories, and salaries are independently generated. No real employee information, source personal data, database backups, or credentials are included. Results are illustrative and should not be interpreted as findings about an actual organization.

You can recreate the fictional records with `python generate_demo_data.py`.

## Run locally

```bash
python -m venv .venv
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Activate the virtual environment before installing or running the above commands; for Windows PowerShell, use `.\.venv\Scripts\Activate.ps1`. Python 3.12 is the recommended initial cloud validation environment. Dependency ranges will be pinned after a successful compatibility test.

## Validation

```bash
python -m unittest discover -s tests -v
```

The tests exercise the overview metrics, filter behavior, table, and empty-result handling. The initial cloud deployment is a private validation step; runtime results will be recorded after testing.

## Data dictionary

| Field | Meaning |
|---|---|
| `id` | Fictional record identifier |
| `JobTitle` | Synthetic role |
| `Department` | Department category |
| `BusinessUnit` | Organizational unit |
| `AnnualSalary` | Simulated annual salary in illustrative units |
| `Country` | Fictional work location category |
