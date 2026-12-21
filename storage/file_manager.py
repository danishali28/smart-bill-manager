import json
import os

from models.expense import expense_from_dict
from models.wallet import Wallet


class StorageError(Exception):
    """File save karne me masla aaye to ye error uthta hai."""


class FileManager:
    def __init__(self, filepath="data/expenses.json", wallet_path="data/wallet.json"):
        self.filepath = filepath
        self.wallet_path = wallet_path
        self.warnings = []          # load ke waqt ke masle yahan jama hote hain

    # ---------- low level ----------
    def _write(self, path, data):
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w") as f:
                json.dump(data, f, indent=4)
        except OSError as err:
            raise StorageError(f"File save nahi ho saki: {err}") from err

    def _read(self, path):
        """File ka data ya None. Kharab file ki copy .corrupt naam se bacha leta hai."""
        name = os.path.basename(path)
        if not os.path.exists(path):
            return None
        try:
            with open(path, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            try:
                os.replace(path, path + ".corrupt")
                self.warnings.append(f"{name} kharab thi. Uski copy {name}.corrupt me rakh di aur nayi file shuru ki.")
            except OSError:
                self.warnings.append(f"{name} kharab hai aur padhi nahi ja saki.")
            return None
        except OSError as err:
            self.warnings.append(f"{name} khul nahi saki: {err}")
            return None

    # ---------- expenses ----------
    def save(self, expenses):
        self._write(self.filepath, [e.to_dict() for e in expenses])

    def load(self):
        raw = self._read(self.filepath)
        if not isinstance(raw, list):
            return []
        expenses, skipped = [], 0
        for item in raw:
            try:
                expenses.append(expense_from_dict(item))
            except (KeyError, ValueError, TypeError, AttributeError):
                skipped += 1
        if skipped:
            self.warnings.append(f"{skipped} kharab record skip kar diye gaye.")
        return expenses

    # ---------- wallet ----------
    def save_wallet(self, wallet):
        self._write(self.wallet_path, wallet.to_dict())

    def load_wallet(self):
        raw = self._read(self.wallet_path)
        if not isinstance(raw, dict):
            return Wallet()
        try:
            return Wallet.from_dict(raw)
        except (ValueError, TypeError):
            self.warnings.append("wallet.json ka data theek nahi tha, naya wallet shuru kiya.")
            return Wallet()