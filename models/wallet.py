from datetime import datetime


class InsufficientBalanceError(Exception):
    """Balance kam ho to ye error uthta hai (custom exception)."""


class Wallet:
    MAX_HISTORY = 30

    def __init__(self, balance=0.0, history=None):
        self.__balance = float(balance)      # private (encapsulation)
        self.history = list(history or [])   # newest pehle

    def get_balance(self):
        return self.__balance

    def add_money(self, amount, note="Money added"):
        amount = float(amount)
        if amount <= 0:
            raise ValueError("Amount 0 se zyada hona chahiye.")
        self.__balance += amount
        self._log("in", amount, note)

    def pay(self, amount, note="Payment"):
        amount = float(amount)
        if amount <= 0:
            raise ValueError("Amount 0 se zyada hona chahiye.")
        if amount > self.__balance:
            short = amount - self.__balance
            raise InsufficientBalanceError(f"Balance kam hai. Rs {short:,.0f} aur chahiye.")
        self.__balance -= amount
        self._log("out", amount, note)

    def _log(self, kind, amount, note):
        entry = {"kind": kind, "amount": amount, "note": note,
                 "date": datetime.now().strftime("%Y-%m-%d %H:%M")}
        self.history.insert(0, entry)
        del self.history[self.MAX_HISTORY:]

    def to_dict(self):
        return {"balance": self.__balance, "history": self.history}

    @classmethod
    def from_dict(cls, data):
        keys = {"kind", "amount", "note", "date"}
        history = [h for h in data.get("history", []) if isinstance(h, dict) and keys <= h.keys()]
        return cls(data.get("balance", 0), history)