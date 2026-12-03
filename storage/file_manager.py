import json
import os


class FileManager:
    def __init__(self, filepath="data/expenses.json"):
        self.filepath = filepath

    def save(self, expenses):
        with open(self.filepath, "w") as f:
            json.dump([e.to_dict() for e in expenses], f, indent=4)

    def load_raw(self):
        try:
            if not os.path.exists(self.filepath):
                return []
            with open(self.filepath, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return []