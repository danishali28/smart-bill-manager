class Wallet:
    def __init__(self, balance=0):
        self.__balance = balance  # private (encapsulation)

    def add_money(self, amount):
        if amount > 0:
            self.__balance += amount

    def pay(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            return True
        return False

    def get_balance(self):
        return self.__balance