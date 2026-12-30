"""Private local dashboard smoke tests. Run inside the isolated venv."""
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

    def test_overview_totals_match_source(self):
        at = self.new_app()
        self.assertEqual(at.metric[0].value, f'{len(self.data):,}')
        self.assertEqual(at.metric[1].value, f'{self.data.AnnualSalary.sum():,.0f}')
        self.assertEqual(at.metric[2].value, f'{self.data.AnnualSalary.max():,.0f}')

    def test_filter_and_table(self):
        at = self.new_app()
        department = sorted(self.data.Department.unique())[0]
        expected = self.data[self.data.Department.eq(department)]
        at.multiselect[0].set_value([department]).run(timeout=30)
        self.assertEqual(len(at.exception), 0)
        self.assertEqual(at.metric[0].value, f'{len(expected):,}')
        self.assertEqual(at.metric[1].value, f'{expected.AnnualSalary.sum():,.0f}')
        at.radio[0].set_value('Table').run(timeout=30)
        self.assertEqual(len(at.exception), 0)
        displayed = at.dataframe[0].value
        self.assertEqual(len(displayed), len(expected))
        self.assertTrue(displayed.Department.eq(department).all())

    def test_empty_selection_is_handled(self):
        at = self.new_app()
        at.multiselect[0].set_value([]).run(timeout=30)
        self.assertEqual(len(at.exception), 0)
        self.assertGreaterEqual(len(at.info), 1)
        self.assertEqual(len(at.metric), 0)

if __name__ == '__main__':
    unittest.main()
