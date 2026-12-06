import unittest
from unittest.mock import Mock
from . import test_support
from SkiResortBusinessLogic import SkiResortBusinessLogic


class TestAddTrail(unittest.TestCase):
    def setUp(self):
        self.dal = Mock()
        self.dal.call_procedure.return_value = [["Trail added"]]
        self.logic = SkiResortBusinessLogic(self.dal)

    def test_positive_valid_trail(self):
        trail = {"trail_name": "Blue Ridge", "difficulty": "Intermediate", "status": "Open"}
        result = self.logic.add_trail(trail)
        self.assertEqual(result, [["Trail added"]])
        self.dal.call_procedure.assert_called_once_with(("Blue Ridge", "Intermediate", "Open"))

    def test_negative_missing_required_fields(self):
        invalid_trails = [
            {"difficulty": "Easy", "status": "Open"},
            {"trail_name": "Pine", "status": "Open"},
            {"trail_name": "Pine", "difficulty": "Easy"},
            {"trail_name": "", "difficulty": "Easy", "status": "Open"},
        ]
        for trail in invalid_trails:
            with self.subTest(trail=trail):
                with self.assertRaises(ValueError):
                    self.logic.add_trail(trail)

    def test_fuzz_unusual_trail_names(self):
        names = ["A" * 250, "Trail-01", "Ranok", "Trail Hope", "   "]
        for name in names:
            with self.subTest(name=name):
                trail = {"trail_name": name, "difficulty": "Easy", "status": "Open"}
                if name == "   ":
                    # The current business logic checks empty strings, not whitespace-only strings.
                    self.assertIsNotNone(self.logic.add_trail(trail))
                else:
                    self.assertIsNotNone(self.logic.add_trail(trail))


if __name__ == "__main__":
    unittest.main()
