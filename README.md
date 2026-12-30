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

Activate the virtual environment before installing or running the above commands; for Windows PowerShell, use `.\.venv\Scripts\Activate.ps1`. The private Streamlit Community Cloud deployment uses Python 3.12. Dependencies are constrained to known compatible major-version ranges; exact deployed versions have not yet been recorded.

## Validation

```bash
python -m unittest discover -s tests -v
```

The included automated tests exercise the overview metrics, filter behavior, table, and empty-result handling; the automated suite has not yet been executed in the local isolated environment.

### Private cloud validation (30 December 2026)

[Open the dashboard (authorized viewers only)](https://sahar-business-analytics.streamlit.app/).

Manual browser tests passed:

- Initial load: 1,000 records, total simulated annual salary 91,494,900, maximum 182,400; both charts rendered.
- Country filtering: excluding Brazil reduced headcount to 664 and recalculated the KPIs and charts.
- Table view: the filtered employee rows and descriptive statistics displayed correctly, including count 664.
- Empty selection: displayed an explanatory message rather than an exception.
- Privacy: the app's public-sharing switch was confirmed off.

The original dashboard's historical startup error was not independently reproduced. This repaired demonstration is working on Streamlit Community Cloud; public release remains subject to owner approval.

## Data dictionary

| Field | Meaning |
|---|---|
| `id` | Fictional record identifier |
| `JobTitle` | Synthetic role |
| `Department` | Department category |
| `BusinessUnit` | Organizational unit |
| `AnnualSalary` | Simulated annual salary in illustrative units |
| `Country` | Fictional work location category |
