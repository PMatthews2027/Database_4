import unittest
from unittest.mock import Mock
from . import test_support
from SkiResortBusinessLogic import SkiResortBusinessLogic


class TestDailySnowReport(unittest.TestCase):
    def setUp(self):
        self.dal = Mock()
        self.dal.call_procedure.return_value = [[{"trail_name": "Blue Ridge", "status": "Open"}]]
        self.logic = SkiResortBusinessLogic(self.dal)

    def test_positive_generate_daily_snow_report(self):
        result = self.logic.generate_daily_snow_report("2026-12-06")
        self.assertEqual(result, [[{"trail_name": "Blue Ridge", "status": "Open"}]])
        self.dal.call_procedure.assert_called_once_with(("2026-12-06",))

    def test_negative_missing_report_date(self):
        for report_date in ["", None]:
            with self.subTest(report_date=report_date):
                with self.assertRaises(ValueError):
                    self.logic.generate_daily_snow_report(report_date)

    def test_fuzz_report_date_values(self):
        dates = ["2026-01-01", "2000-02-29", "not-a-date", "2026-13-45", " "]
        for report_date in dates:
            with self.subTest(report_date=report_date):
                result = self.logic.generate_daily_snow_report(report_date)
                self.assertIsNotNone(result)


if __name__ == "__main__":
    unittest.main()
