# HR & Workforce Analytics Dashboard

An interactive employee and compensation analytics project built with Python, pandas, Streamlit, and Plotly. The dashboard distinguishes total payroll expenditure from the typical individual salary, while allowing visitors to explore headcount and salary patterns across departments, countries, and business units.

## Explore the dashboard

[Open the live Streamlit dashboard](https://sahar-business-analytics.streamlit.app/).

- **Overview:** four filter-aware KPI cards (employee count, total annual payroll, mean annual salary, median annual salary), followed by four interactive charts.
- **Workforce and payroll:** sorted horizontal bars compare total payroll by department and employee count by business unit.
- **Salary distribution:** a fixed 10,000-unit-bin histogram shows individual salary frequency; an amber dashed line marks the selected workforce median. Department-level box plots show quartiles, within-department medians, spread, and potential outliers with the same overall median reference.
- **Employee records:** the filtered detail table and an adjacent descriptive statistics table share the same KPI cards and filters.
- **Filters:** department, country, and business unit, plus reset and clear empty-state handling.

The chart choices deliberately distinguish comparisons between nominal categories from continuous distributions. Lines indicate actual statistical references rather than implying a temporal trend across unordered departments.

## Data and privacy

This demonstration uses a reproducible synthetic dataset of 1,000 fictional employee records. No real employee information, source personal data, database backups, or credentials are included. Results are illustrative and should not be interpreted as findings about an actual organization. Annual salary is expressed in simulated units (not an actual currency or currency-adjusted compensation). Country and business-unit assignments are fictional and do not establish economic or geographic differences.

Recreate the records with `python generate_demo_data.py`.

## Run locally

```bash
python -m venv .venv
# Activate the environment before installation.
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

For Windows PowerShell, use `.\.venv\Scripts\Activate.ps1` to activate the environment. The private Streamlit Community Cloud deployment uses Python 3.12. Dependency ranges are constrained; exact deployed versions have not yet been recorded.

## Validation

```bash
python -m unittest discover -s tests -v
```

The included automated tests exercise the KPI calculations, filters, table, median, and empty-state/reset behavior. The local isolated environment could not install the dependencies, so the automated Streamlit suite has not yet been run there.

### Statistical audit (30 December 2026)

Independent calculations using the 1,000-row synthetic CSV:

| Metric | Expected value |
|---|---:|
| Employee count | 1,000 |
| Total annual payroll | 91,494,900 |
| Mean annual salary | 91,494.90 |
| Median annual salary | 89,750 |
| Sample standard deviation | 26,745.64 |
| Minimum | 41,100 |
| Q1 | 69,175 |
| Q3 | 110,650 |
| Maximum | 182,400 |

Department and business-unit payroll totals reconcile with the grand total. Excluding Brazil leaves 664 employees, total payroll 60,321,900, and maximum salary 175,800. The revised private cloud version passed manual runtime checks:

- All four KPI cards matched the independently calculated values; both sorted bars, histogram, and department box plots rendered correctly.
- Excluding Brazil returned 664 employees, total payroll 60,321,900, mean salary 90,846.23, and median salary 88,950; both median-reference captions updated.
- Employee records retained the filtered KPIs, and the adjacent summary showed the same mean and median.
- Clearing all countries displayed the empty-selection message; Reset filters restored all 1,000 records and original statistics.
- The public-sharing switch was confirmed off. The desktop layout was visually inspected, including both median reference lines and the table/summary layout.

The original historical startup error was not independently reproduced. The demonstration was approved for public release on 30 December 2026. It uses synthetic data only.

## Data dictionary

| Field | Meaning |
|---|---|
| `id` | Fictional record identifier |
| `JobTitle` | Synthetic role |
| `Department` | Department category |
| `BusinessUnit` | Organizational unit |
| `AnnualSalary` | Simulated annual salary in illustrative units |
| `Country` | Fictional work location category |
