import unittest
from unittest.mock import Mock
from . import test_support
from SkiResortBusinessLogic import SkiResortBusinessLogic


class TestSalesReport(unittest.TestCase):
    def setUp(self):
        self.dal = Mock()
        self.dal.call_procedure.return_value = [[{"total_sales": 250.00}]]
        self.logic = SkiResortBusinessLogic(self.dal)

    def test_positive_generate_sales_report(self):
        filters = {"start_date": "2026-12-01", "end_date": "2026-12-06"}
        result = self.logic.generate_sales_report(filters)
        self.assertEqual(result, [[{"total_sales": 250.00}]])
        self.dal.call_procedure.assert_called_once_with(("2026-12-01", "2026-12-06"))

    def test_negative_missing_date_filters(self):
        invalid_filters = [
            {"start_date": "2026-12-01"},
            {"end_date": "2026-12-06"},
            {"start_date": "", "end_date": "2026-12-06"},
            {},
        ]
        for filters in invalid_filters:
            with self.subTest(filters=filters):
                with self.assertRaises(ValueError):
                    self.logic.generate_sales_report(filters)

    def test_fuzz_date_string_inputs(self):
        date_ranges = [
            ("2026-01-01", "2026-12-31"),
            ("2000-02-29", "2000-03-01"),
            ("not-a-date", "also-not-a-date"),
            ("2026-12-31", "2026-01-01"),
        ]
        for start, end in date_ranges:
            with self.subTest(start=start, end=end):
                result = self.logic.generate_sales_report(
                    {"start_date": start, "end_date": end}
                )
                self.assertIsNotNone(result)


if __name__ == "__main__":
    unittest.main()
