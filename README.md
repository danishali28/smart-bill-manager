# Smart Bill & Subscription Manager with Savings Optimizer

A Streamlit app that tracks bills and subscriptions, keeps a small wallet, and tells you
**which subscriptions to cut** when your budget is not enough.
Built for the OOP course project (Python OOP + File Handling + Streamlit).

**Team:** Danish Ali (SU92-BSAIM-F25-225) and Moiz Safdar (SU92-BSAIM-F25-209)

## The problem and the solution
Students and families forget due dates, pay late fees, and keep subscriptions they no longer use.
This app keeps every bill and subscription in one place, warns about due and overdue payments,
lets you pay from a wallet, and, when money is short, suggests the least important subscriptions to cancel.

## Screenshots
| Home (mobile) | Analytics (mobile) | Wallet (mobile) | Optimizer (mobile) |
|---|---|---|---|
| ![Home](docs/screenshots/mobile_home.png) | ![Analytics](docs/screenshots/mobile_analytics.png) | ![Wallet](docs/screenshots/mobile_wallet.png) | ![Optimizer](docs/screenshots/mobile_optimizer.png) |

| Home (laptop) | Optimizer (laptop) |
|---|---|
| ![Laptop home](docs/screenshots/laptop_home.png) | ![Laptop optimizer](docs/screenshots/laptop_optimizer.png) |

## Features (hard to easy)
1. **Savings Optimizer** - enter a budget, get a list of subscriptions to cut and how much you save.
2. **Dashboard and due-date alerts** - total payable, overdue and due-soon counts, monthly trend chart, upcoming payments.
3. **File handling and Wallet** - data saved in JSON, wallet balance and history, mark as paid, CSV report download,
   safe handling of corrupt or missing files.
4. **Expense management** - add, edit, delete, sort and filter bills and subscriptions.

Works on mobile (bottom navigation) and on laptop (left navigation rail).

## How the optimizer works (greedy algorithm)
1. Take all unpaid expenses and add up the total.
2. If the total is within the budget, nothing to cut.
3. Otherwise sort the cuttable items (subscriptions) by importance, lowest first. If importance is equal, the bigger amount goes first.
4. Cut items one by one until the total fits the budget. **Bills are never cut** (priority 10).
5. Cleanup pass: if an earlier cut is no longer needed, put it back.
6. If even cutting every subscription is not enough, the app says how much is still missing.

Each subscription has an importance from 1 (not needed) to 5 (very important), chosen by the user in the Add and Edit forms.

## OOP concepts used
| Concept | Where |
|---|---|
| Abstraction (abstract class) | `Expense` in `models/expense.py` (`get_priority()` is abstract) |
| Inheritance | `Bill` and `Subscription` extend `Expense` |
| Polymorphism | `Optimizer` calls `get_priority()` on every item, no `isinstance` checks |
| Encapsulation | `Wallet.__balance` is private, changed only through `add_money()` and `pay()` |
| Custom exceptions | `InsufficientBalanceError`, `StorageError` |
| Factory function | `expense_from_dict()` builds the right class from saved JSON |
| Separation of concerns | `models/` (logic), `storage/` (files), `views/` and `ui/` (screens) |

UML class diagram: [docs/uml_class_diagram.png](docs/uml_class_diagram.png)

## Project structure
```
smart-bill-manager/
├── app.py                  # entry point and page router
├── models/
│   ├── expense.py          # Expense (abstract), Bill, Subscription
│   ├── wallet.py           # Wallet, InsufficientBalanceError
│   ├── analytics.py        # ExpenseAnalytics (totals, chart data)
│   └── optimizer.py        # Optimizer, OptimizationResult
├── storage/
│   └── file_manager.py     # FileManager (JSON load and save), StorageError
├── views/                  # one file per page (home, analytics, manage, add, pay, wallet, optimizer)
├── ui/                     # styles.py (CSS) and components.py (HTML pieces)
├── tests/test_optimizer.py # unit tests
├── data/                   # expenses.json and wallet.json are created here
└── docs/                   # UML diagram and screenshots
```

## How to run
1. Install Python 3.10 or newer.
2. Open a terminal in the project folder and install the packages:
   ```
   pip install -r requirements.txt
   ```
3. Start the app:
   ```
   streamlit run app.py
   ```
4. Open the link shown in the terminal (usually http://localhost:8501).

**Open on your phone:** run `streamlit run app.py --server.address 0.0.0.0`, then open the Network URL
on a phone connected to the same Wi-Fi.

## Run the tests
```
python -m unittest tests.test_optimizer -v
```

## Data files
The app creates `data/expenses.json` and `data/wallet.json` on first save. If a file gets corrupted,
the app renames it to `*.corrupt`, shows a warning, and starts fresh instead of crashing.

## Git workflow
`main` (final) <- `development` (integration) <- `danish` and `moiz` (personal branches).
Every feature goes through a Pull Request into `development`.

## Sprint plan
| Sprint | Focus |
|---|---|
| 1 | Setup, GitHub, starter code |
| 2 | Expense classes, JSON storage, dark dashboard UI |
| 3 | Wallet, mark as paid, CSV report, error handling |
| 4 | Savings Optimizer, subscription importance, tests |
| 5 | Testing, documentation, UML, merge to main, viva |
