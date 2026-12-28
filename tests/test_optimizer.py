"""Optimizer ke test cases. Project folder se chalao:
    python -m unittest tests.test_optimizer -v
"""
import unittest

from models.expense import Bill, Subscription, expense_from_dict
from models.optimizer import Optimizer

DUE = "2026-12-30"


def bill(name, amount):
    return Bill(name, amount, DUE, "Other")


def sub(name, amount, priority=3):
    return Subscription(name, amount, DUE, "Entertainment", priority=priority)


class OptimizerTests(unittest.TestCase):
    def setUp(self):
        self.opt = Optimizer()

    def test_enough_budget_no_cuts(self):
        items = [bill("Rent", 5000), sub("Netflix", 1000)]
        r = self.opt.suggest_cuts(items, 10000)
        self.assertEqual(r.cuts, [])
        self.assertTrue(r.feasible)
        self.assertEqual(r.saved, 0)
        self.assertEqual(r.new_total, 6000)

    def test_low_budget_cuts_least_important_first_and_never_bills(self):
        netflix = sub("Netflix", 1500, priority=1)
        spotify = sub("Spotify", 700, priority=4)
        rent = bill("Rent", 5000)
        r = self.opt.suggest_cuts([rent, spotify, netflix], 6000)   # total 7200, 1200 kam karne hain
        self.assertEqual([e.name for e in r.cuts], ["Netflix"])
        self.assertNotIn(rent, r.cuts)
        self.assertTrue(r.feasible)
        self.assertEqual(r.new_total, 5700)

    def test_only_bills_over_budget_is_not_feasible(self):
        items = [bill("Rent", 8000), sub("Netflix", 1000), sub("Gym", 2000)]
        r = self.opt.suggest_cuts(items, 5000)
        self.assertEqual(len(r.cuts), 2)            # saari subscriptions cut
        self.assertFalse(r.feasible)
        self.assertEqual(r.shortfall, 3000)         # sirf bill 8000 vs budget 5000

    def test_cleanup_restores_unneeded_cut(self):
        a = sub("A small", 300, priority=1)
        b = sub("B big", 1000, priority=2)
        r = self.opt.suggest_cuts([a, b], 800)      # total 1300, 500 bachane hain
        self.assertEqual([e.name for e in r.cuts], ["B big"])   # A ki zaroorat nahi rahi
        self.assertEqual(r.new_total, 300)

    def test_same_importance_cuts_bigger_amount_first(self):
        small = sub("Small", 200, priority=2)
        large = sub("Large", 900, priority=2)
        r = self.opt.suggest_cuts([small, large], 300)   # total 1100
        self.assertEqual([e.name for e in r.cuts], ["Large"])

    def test_paid_expenses_are_ignored(self):
        paid = sub("Old", 5000, priority=1)
        paid.mark_paid()
        r = self.opt.suggest_cuts([paid, bill("Rent", 1000)], 1000)
        self.assertEqual(r.total, 1000)
        self.assertEqual(r.cuts, [])

    def test_bad_budget_raises(self):
        with self.assertRaises(ValueError):
            self.opt.suggest_cuts([], -1)
        with self.assertRaises(ValueError):
            self.opt.suggest_cuts([], "abc")

    def test_zero_budget_cuts_every_subscription(self):
        r = self.opt.suggest_cuts([sub("A", 100), sub("B", 200)], 0)
        self.assertEqual(len(r.cuts), 2)
        self.assertTrue(r.feasible)

    def test_empty_list(self):
        r = self.opt.suggest_cuts([], 1000)
        self.assertEqual((r.total, r.cuts, r.feasible), (0, [], True))


class SubscriptionPriorityTests(unittest.TestCase):
    def test_priority_range_is_checked(self):
        for bad in (0, 6, 2.5, "3", True):
            with self.assertRaises(ValueError):
                sub("X", 100, priority=bad)

    def test_round_trip_and_old_records(self):
        s = sub("Netflix", 1000, priority=5)
        again = expense_from_dict(s.to_dict())
        self.assertEqual(again.get_priority(), 5)
        old = s.to_dict()
        del old["priority"]                           # purani file jisme priority nahi thi
        self.assertEqual(expense_from_dict(old).get_priority(), 3)

    def test_bill_priority_is_always_higher(self):
        self.assertGreater(bill("Rent", 1).get_priority(), sub("X", 1, priority=5).get_priority())


if __name__ == "__main__":
    unittest.main()