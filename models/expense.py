from abc import ABC, abstractmethod
from datetime import date


class Expense(ABC):
    """Abstract base class for all expenses."""

    def __init__(self, name, amount, due_date, category):
        self.name = name
        self.amount = amount
        self.due_date = due_date  # "YYYY-MM-DD" string
        self.category = category

    @abstractmethod
    def get_priority(self):
        """Return priority number (higher = more important)."""
        pass

    def days_left(self):
        due = date.fromisoformat(self.due_date)
        return (due - date.today()).days

    def to_dict(self):
        return {
            "type": self.__class__.__name__,
            "name": self.name,
            "amount": self.amount,
            "due_date": self.due_date,
            "category": self.category,
        }


class Bill(Expense):
    def get_priority(self):
        return 10  # essential


class Subscription(Expense):
    def get_priority(self):
        return 3  # can be cut