import json
import os

from models.expense import expense_from_dict


class FileManager:
    def __init__(self, filepath="data/expenses.json"):
        self.filepath = filepath

    def save(self, expenses):
        folder = os.path.dirname(self.filepath)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(self.filepath, "w") as f:
            json.dump([e.to_dict() for e in expenses], f, indent=4)

    def load(self):
        """File se Expense objects ki list wapas deta hai."""
        try:
            if not os.path.exists(self.filepath):
                return []
            with open(self.filepath, "r") as f:
                raw = json.load(f)
        except (json.JSONDecodeError, OSError):
            return []

        expenses = []
        for item in raw:
            try:
                expenses.append(expense_from_dict(item))
            except (KeyError, ValueError, TypeError):
                continue  # kharab record skip kar do
        return expenses