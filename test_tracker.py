import unittest
from unittest.mock import patch

import tracker


class ExpenseTests(unittest.TestCase):
    def test_invalid_amount_does_not_change_expenses(self):
        with patch.object(tracker, "expenses", []):
            for amount in (0, -1, -0.01):
                with self.subTest(amount=amount):
                    with self.assertRaisesRegex(ValueError, "greater than zero"):
                        tracker.add_expense(amount, "food")
            self.assertEqual(tracker.expenses, [])

    def test_positive_amount_is_added(self):
        with patch.object(tracker, "expenses", []):
            tracker.add_expense(0.01, "food")
            self.assertEqual(tracker.total_spent(), 0.01)
