import unittest
from unittest.mock import Mock
from . import test_support
from SkiResortBusinessLogic import SkiResortBusinessLogic


class TestSingleTickets(unittest.TestCase):
    def setUp(self):
        self.dal = Mock()
        self.dal.call_procedure.return_value = [["Tickets recorded"]]
        self.logic = SkiResortBusinessLogic(self.dal)

    def test_positive_sell_tickets_to_group(self):
        data = {"customer_ids": [201, 202], "ticket_date": "2026-12-06"}
        result = self.logic.sell_single_tickets(data)
        self.assertEqual(result, [["Tickets recorded"]])
        self.dal.call_procedure.assert_called_once_with(([201, 202], "2026-12-06"))

    def test_negative_empty_or_missing_customer_data(self):
        invalid_data = [
            {"customer_ids": [], "ticket_date": "2026-12-06"},
            {"ticket_date": "2026-12-06"},
            {"customer_ids": [201]},
            {"customer_ids": [201], "ticket_date": ""},
        ]
        for data in invalid_data:
            with self.subTest(data=data):
                with self.assertRaises(ValueError):
                    self.logic.sell_single_tickets(data)

    def test_fuzz_different_group_sizes_and_ids(self):
        groups = [[1], [0, -1], list(range(1, 26)), ["A12", "B34"]]
        for ids in groups:
            with self.subTest(customer_ids=ids):
                result = self.logic.sell_single_tickets(
                    {"customer_ids": ids, "ticket_date": "2026-12-06"}
                )
                self.assertEqual(result, [["Tickets recorded"]])


if __name__ == "__main__":
    unittest.main()
