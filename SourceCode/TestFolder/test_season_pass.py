import unittest
from unittest.mock import Mock
from . import test_support
from SkiResortBusinessLogic import SkiResortBusinessLogic


class TestSeasonPass(unittest.TestCase):
    def setUp(self):
        self.dal = Mock()
        self.dal.call_procedure.return_value = [["Sale recorded"]]
        self.logic = SkiResortBusinessLogic(self.dal)

    def test_positive_sell_pass_to_group(self):
        data = {"customer_ids": [101, 102, 103], "sale_date": "2026-12-06"}
        result = self.logic.sell_season_pass(data)
        self.assertEqual(result, [["Sale recorded"]])
        self.dal.call_procedure.assert_called_once_with(([101, 102, 103], "2026-12-06"))

    def test_negative_empty_or_missing_customer_data(self):
        invalid_data = [
            {"customer_ids": [], "sale_date": "2026-12-06"},
            {"sale_date": "2026-12-06"},
            {"customer_ids": [101]},
            {"customer_ids": [101], "sale_date": ""},
        ]
        for data in invalid_data:
            with self.subTest(data=data):
                with self.assertRaises(ValueError):
                    self.logic.sell_season_pass(data)

    def test_fuzz_different_group_sizes(self):
        for count in [1, 2, 10, 50, 100]:
            with self.subTest(customer_count=count):
                ids = list(range(1, count + 1))
                result = self.logic.sell_season_pass(
                    {"customer_ids": ids, "sale_date": "2026-12-06"}
                )
                self.assertEqual(result, [["Sale recorded"]])


if __name__ == "__main__":
    unittest.main()
