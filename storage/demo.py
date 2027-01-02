from datetime import date, timedelta

from models.expense import Bill, Subscription


def _due(days):
    return (date.today() + timedelta(days=days)).isoformat()


def seed_demo(fm):
    """Demo account me sample bills, subscriptions aur wallet daalta hai (taake app bhara hua dikhe)."""
    items = [
        Bill("Hostel Rent", 15000, _due(3), "Rent"),
        Bill("K-Electric", 4200, _due(5), "Electricity"),
        Bill("Internet", 2500, _due(9), "Internet"),
        Subscription("Netflix", 1500, _due(6), "Entertainment", priority=2),
        Subscription("Spotify", 700, _due(11), "Entertainment", priority=3),
        Subscription("ChatGPT", 5000, _due(14), "Other", priority=4),
        Subscription("Gym", 3000, _due(8), "Other", priority=4),
    ]
    fm.save(items)
    wallet = fm.load_wallet()
    wallet.add_money(25000, "Demo balance")
    fm.save_wallet(wallet)
