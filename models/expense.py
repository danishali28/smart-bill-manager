from abc import ABC, abstractmethod
from datetime import date
import uuid

CATEGORIES = [
    "Electricity", "Gas", "Water", "Internet", "Mobile",
    "Tuition Fee", "Rent", "Entertainment", "Other",
]


class Expense(ABC):
    """Abstract base class. Direct object nahi ban sakta."""

    def __init__(self, name, amount, due_date, category,
                 expense_id=None, paid=False, paid_date=None):
        self._validate(name, amount, due_date)
        self.expense_id = expense_id or uuid.uuid4().hex[:8]
        self.name = name
        self.amount = float(amount)
        self.due_date = due_date          # "YYYY-MM-DD" string
        self.category = category
        self.paid = bool(paid)
        self.paid_date = paid_date        # "YYYY-MM-DD" ya None

    @staticmethod
    def _validate(name, amount, due_date):
        if not str(name).strip():
            raise ValueError("Name khali nahi ho sakta.")
        if float(amount) <= 0:
            raise ValueError("Amount 0 se zyada hona chahiye.")
        date.fromisoformat(due_date)      # galat date par ValueError

    @abstractmethod
    def get_priority(self):
        """Higher number = zyada zaroori."""
        pass

    def update(self, name, amount, due_date, category):
        self._validate(name, amount, due_date)
        self.name = name
        self.amount = float(amount)
        self.due_date = due_date
        self.category = category

    def mark_paid(self):
        self.paid = True
        self.paid_date = date.today().isoformat()

    def days_left(self):
        return (date.fromisoformat(self.due_date) - date.today()).days

    def status(self):
        if self.paid:
            return "Paid"
        left = self.days_left()
        if left < 0:
            return "Overdue"
        if left <= 3:
            return "Due soon"
        return "Upcoming"

    def to_dict(self):
        return {
            "expense_id": self.expense_id,
            "type": self.__class__.__name__,
            "name": self.name,
            "amount": self.amount,
            "due_date": self.due_date,
            "category": self.category,
            "paid": self.paid,
            "paid_date": self.paid_date,
        }


class Bill(Expense):
    def get_priority(self):
        return 10  # zaroori


class Subscription(Expense):
    def get_priority(self):
        return 3   # cut ho sakti hai


def expense_from_dict(data):
    """Dictionary se sahi class ka object banata hai (factory function).
    Purani file me 'paid' key na ho to bhi chalta hai."""
    classes = {"Bill": Bill, "Subscription": Subscription}
    cls = classes.get(data.get("type"))
    if cls is None:
        raise ValueError(f"Unknown expense type: {data.get('type')}")
    return cls(
        data["name"], data["amount"], data["due_date"], data["category"],
        data.get("expense_id"), data.get("paid", False), data.get("paid_date"),
    )