from datetime import date


class ExpenseAnalytics:
    """Dashboard ke saare hisab-kitab yahan hain (UI se alag)."""

    def __init__(self, expenses):
        self.expenses = list(expenses)

    def filtered(self, kind="all"):
        if kind == "bill":
            return [e for e in self.expenses if e.__class__.__name__ == "Bill"]
        if kind == "sub":
            return [e for e in self.expenses if e.__class__.__name__ == "Subscription"]
        if kind == "overdue":
            return [e for e in self.expenses if e.days_left() < 0]
        return list(self.expenses)

    @staticmethod
    def total(items):
        return sum(e.amount for e in items)

    def upcoming(self, limit=5, kind="all"):
        return sorted(self.filtered(kind), key=lambda e: e.due_date)[:limit]

    @staticmethod
    def next_due(items):
        future = [e for e in items if e.days_left() >= 0]
        return min(future, key=lambda e: e.due_date) if future else None

    def alert_count(self, days=3):
        return len([e for e in self.expenses if e.days_left() <= days])

    @staticmethod
    def _shift(year, month, delta):
        index = year * 12 + (month - 1) + delta
        return index // 12, index % 12 + 1

    def _month_total(self, kind, year, month):
        return sum(
            e.amount for e in self.filtered(kind)
            if (int(e.due_date[:4]), int(e.due_date[5:7])) == (year, month)
        )

    def monthly_totals(self, kind="all", back=4, ahead=2):
        """[(month_label, total, is_current_month), ...] - 7 months by default."""
        today = date.today()
        result = []
        for delta in range(-back, ahead + 1):
            y, m = self._shift(today.year, today.month, delta)
            result.append((date(y, m, 1).strftime("%b"), self._month_total(kind, y, m), delta == 0))
        return result

    def month_change(self):
        """Pichle mahine se kitna % farq. Pichla mahina 0 ho to None."""
        today = date.today()
        py, pm = self._shift(today.year, today.month, -1)
        this = self._month_total("all", today.year, today.month)
        last = self._month_total("all", py, pm)
        if last == 0:
            return None
        return (this - last) / last * 100