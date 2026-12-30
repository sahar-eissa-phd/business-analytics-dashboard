"""Dashboard calculations and interaction smoke tests. Run in an isolated venv."""
from pathlib import Path
import unittest

import pandas as pd
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / 'app.py'
DATA = ROOT / 'demo_employees.csv'


class DashboardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = pd.read_csv(DATA)

    def new_app(self):
        at = AppTest.from_file(str(APP)).run(timeout=30)
        self.assertEqual(len(at.exception), 0)
        return at

    def assert_metrics(self, at, expected):
        salaries = expected.AnnualSalary
        self.assertEqual([m.label for m in at.metric], ['Employees', 'Total payroll', 'Mean salary', 'Median salary'])
        self.assertEqual([m.value for m in at.metric], [
            f'{len(expected):,}', f'{salaries.sum():,.0f}',
            f'{salaries.mean():,.2f}', f'{salaries.median():,.0f}'
        ])

    def test_overview_totals_match_source(self):
        at = self.new_app()
        self.assert_metrics(at, self.data)

    def test_filter_and_table(self):
        at = self.new_app()
        department = sorted(self.data.Department.unique())[0]
        expected = self.data[self.data.Department.eq(department)]
        at.multiselect[0].set_value([department]).run(timeout=30)
        self.assertEqual(len(at.exception), 0)
        self.assert_metrics(at, expected)
        at.radio[0].set_value('Employee records').run(timeout=30)
        self.assertEqual(len(at.exception), 0)
        self.assert_metrics(at, expected)
        displayed = at.dataframe[0].value
        self.assertEqual(len(displayed), len(expected))
        self.assertTrue(displayed.Department.eq(department).all())
        summary = at.dataframe[1].value
        self.assertEqual(summary.loc[summary.Statistic.eq('Median (50th percentile)'), 'Value'].iloc[0],
                         f'{expected.AnnualSalary.median():,.0f}')

    def test_empty_selection_is_handled(self):
        at = self.new_app()
        at.multiselect[0].set_value([]).run(timeout=30)
        self.assertEqual(len(at.exception), 0)
        self.assertGreaterEqual(len(at.info), 1)
        self.assertEqual(len(at.metric), 0)
        at.button[0].click().run(timeout=30)
        self.assertEqual(len(at.exception), 0)
        self.assert_metrics(at, self.data)


if __name__ == '__main__':
    unittest.main()
