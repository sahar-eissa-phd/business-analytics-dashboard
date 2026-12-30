from pathlib import Path
import csv
import random

# Independent, fictional data for the demonstration. No source employee records are read.
ROOT = Path(__file__).resolve().parent
rng = random.Random(20261230)
roles = {
    'Accounting': [('Accountant', 65000), ('Senior Accountant', 90000), ('Accounting Manager', 115000)],
    'Engineering': [('Software Engineer', 85000), ('Senior Engineer', 120000), ('Engineering Manager', 145000)],
    'Finance': [('Financial Analyst', 75000), ('Finance Specialist', 95000), ('Finance Manager', 130000)],
    'Human Resources': [('HR Associate', 55000), ('HR Specialist', 75000), ('HR Manager', 100000)],
    'IT': [('IT Specialist', 65000), ('Systems Analyst', 90000), ('IT Manager', 120000)],
    'Marketing': [('Marketing Associate', 55000), ('Marketing Analyst', 75000), ('Marketing Manager', 110000)],
    'Sales': [('Sales Representative', 60000), ('Account Manager', 85000), ('Sales Manager', 115000)],
}
countries = ['Brazil', 'Canada', 'United States']
units = ['Corporate', 'Operations', 'Research & Development', 'Specialty Products']
fields = ['id', 'JobTitle', 'Department', 'BusinessUnit', 'AnnualSalary', 'Country']
with (ROOT / 'demo_employees.csv').open('w',encoding='utf-8',newline='') as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for i in range(1, 1001):
        dept = rng.choice(list(roles))
        title, base = rng.choice(roles[dept])
        salary = int(round(max(30000, rng.gauss(base, base * 0.12)) / 100) * 100)
        w.writerow({'id': i, 'JobTitle': title, 'Department': dept, 'BusinessUnit': rng.choice(units), 'AnnualSalary': salary, 'Country': rng.choice(countries)})
print('Generated 1,000 fictional records with six fields.')
