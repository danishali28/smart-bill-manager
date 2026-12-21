import json
import uuid
from datetime import date, timedelta

t = date.today()
d = lambda days: (t + timedelta(days=days)).isoformat()
rows = [
    ("Bill", "K-Electric", 5400, d(2), "Electricity"),
    ("Bill", "SNGPL Gas", 1800, d(-2), "Gas"),
    ("Bill", "Nayatel Internet", 3200, d(9), "Internet"),
    ("Bill", "Tuition Fee", 42000, d(18), "Tuition Fee"),
    ("Bill", "Hostel Rent", 15000, d(-30), "Rent"),
    ("Bill", "Mobile Package", 1200, d(-60), "Mobile"),
    ("Subscription", "Netflix", 1500, d(5), "Entertainment"),
    ("Subscription", "Spotify", 600, d(12), "Entertainment"),
    ("Subscription", "YouTube Premium", 800, d(-28), "Entertainment"),
]
data = [{"expense_id": uuid.uuid4().hex[:8], "type": a, "name": b, "amount": c,
         "due_date": e, "category": f} for a, b, c, e, f in rows]
with open("data/expenses.json", "w") as f:
    json.dump(data, f, indent=4)
print("Demo data ready")