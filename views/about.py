import streamlit as st

from ui import components as ui

_CARDS = [
    ("What is Smart Bill Manager?",
     "<p>One place to track your bills and subscriptions, see what is due soon, and get advice on which "
     "subscriptions to cut when money is tight.</p>"),
    ("How to use it",
     "<ol><li>Add your bills and subscriptions with the green + button.</li>"
     "<li>Add money to your Wallet.</li>"
     "<li>Pay bills from the Pay page when they are due.</li>"
     "<li>Open the Savings Optimizer when your budget is low.</li></ol>"),
    ("How the Savings Optimizer decides",
     "<p>Bills are never cut. Subscriptions are sorted by importance (1 to 5). The least important and most "
     "expensive ones are cut first, until the total fits your budget. Then it double-checks and keeps any "
     "subscription that is no longer needed.</p>"),
    ("Built with",
     "<p>Python with Object Oriented Programming (abstract class, inheritance, polymorphism, encapsulation, "
     "custom exceptions), JSON file handling and Streamlit.</p>"),
    ("Your data",
     "<p>Your password is stored encrypted, and every account has its own separate data. "
     "On the free hosted version, data can reset when the server restarts.</p>"),
    ("Team",
     "<p>Danish Ali and Moiz Safdar<br>OOP course project, Superior University</p>"),
]


def render():
    cards = "".join(f'<div class="abt"><h3>{title}</h3>{body}</div>' for title, body in _CARDS)
    st.markdown(ui.clean(f'<div class="page-title">Help &amp; About</div>{cards}'), unsafe_allow_html=True)
