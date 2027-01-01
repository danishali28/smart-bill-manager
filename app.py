import streamlit as st

from storage.file_manager import FileManager
from ui import components as ui
from ui.styles import CSS
from views import add, analytics, home, manage, optimizer, pay, welcome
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


PAGES = ("home", "analytics", "manage", "add", "pay", "wallet", "optimizer", "welcome")
if st.query_params.get("onboarded") == "1":
    welcome.mark_seen(fm)                 # Skip / Get Started dabane ke baad yaad rakho
page = st.query_params.get("page")
if page is None:                          # seedha app kholi: pehli baar welcome, warna home
    page = "home" if welcome.already_seen(fm) else "welcome"
if page not in PAGES:
    page = "home"

if page != "welcome":
    for warning in st.session_state.pop("load_warnings", []):
        st.warning(warning)
    if "flash" in st.session_state:
        st.success(st.session_state.pop("flash"))

if page == "welcome":
    welcome.render(st.query_params.get("s", "1"))
elif page == "analytics":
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
    optimizer.render(expenses, wallet)
else:
    home.render(expenses, wallet, USER_NAME)

if page != "welcome":                      # welcome screen full-screen hoti hai, nav nahi
    nav_key = "manage" if page == "pay" else page
    st.markdown(ui.clean(ui.nav(nav_key)), unsafe_allow_html=True)