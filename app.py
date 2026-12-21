import streamlit as st

from storage.file_manager import FileManager
from ui import components as ui
from ui.styles import CSS
from views import add, analytics, home, manage, pay
from views import wallet as wallet_view

USER_NAME = "Danish Ali"   # apna naam yahan badal sakte ho

st.set_page_config(page_title="Smart Bill Manager", page_icon="💰", layout="wide",
                   initial_sidebar_state="collapsed")
st.markdown("<style>" + CSS + "</style>", unsafe_allow_html=True)

fm = FileManager()
if "expenses" not in st.session_state:
    st.session_state.expenses = fm.load()
    st.session_state.wallet = fm.load_wallet()
    st.session_state.load_warnings = list(fm.warnings)
expenses = st.session_state.expenses
wallet = st.session_state.wallet


def flash(message):
    st.session_state["flash"] = message


def info_page(title, lines):
    body = "".join(f"<div class='empty'>{line}</div>" for line in lines)
    st.markdown(f'<div class="page-title">{title}</div>{body}', unsafe_allow_html=True)


PAGES = ("home", "analytics", "manage", "add", "pay", "wallet", "optimizer")
page = st.query_params.get("page", "home")
if page not in PAGES:
    page = "home"

for warning in st.session_state.pop("load_warnings", []):
    st.warning(warning)
if "flash" in st.session_state:
    st.success(st.session_state.pop("flash"))

if page == "analytics":
    analytics.render(expenses, st.query_params.get("f", "all"))
elif page == "manage":
    manage.render(expenses, fm, flash)
elif page == "add":
    add.render(expenses, fm, flash)
elif page == "pay":
    pay.render(expenses, wallet, fm, flash)
elif page == "wallet":
    wallet_view.render(wallet, fm, flash)
elif page == "optimizer":
    info_page("Savings Optimizer", ["Ye page Sprint 4 me banega.",
                                    "Budget daalo, aur system batayega kaunsa kharcha cut karna hai."])
else:
    home.render(expenses, wallet, USER_NAME)

nav_key = "manage" if page == "pay" else page
st.markdown(ui.clean(ui.nav(nav_key)), unsafe_allow_html=True)