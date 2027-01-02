import streamlit as st

from storage.auth import AuthManager
from ui import components as ui
from ui.styles import CSS
from models.analytics import ExpenseAnalytics
from views import about, add, analytics, home, manage, optimizer, pay, profile, welcome
from views import auth as auth_view
from views import wallet as wallet_view

st.set_page_config(page_title="Smart Bill Manager", page_icon="💰", layout="wide",
                   initial_sidebar_state="collapsed")
st.markdown("<style>" + CSS + "</style>", unsafe_allow_html=True)

auth = AuthManager()

PUBLIC = ("welcome", "login", "signup")          # bina login ke khulne wale pages
PAGES = ("home", "analytics", "manage", "add", "pay", "wallet", "optimizer", "logout", "demo", "profile", "about") + PUBLIC

page = st.query_params.get("page")
if page is None:                                  # seedha app kholi: hamesha welcome se start
    page = "welcome"
if page not in PAGES:
    page = "home"

token = st.query_params.get("t")
user = auth.user_from_token(token)
st.session_state["tok"] = token if user else ""   # ui.clean isse har link me token jorta hai

if page == "demo":                                # sample data ke saath bina signup ke try karo
    auth_view.start_demo(auth)
if page == "logout":
    auth.logout(token)
    st.session_state.clear()
    st.query_params.from_dict({"page": "login"})
    st.rerun()
if user is None and page not in PUBLIC:           # login ke bina andar nahi ja sakte
    st.query_params.from_dict({"page": "login"})
    st.rerun()
if user is not None and page in ("login", "signup"):
    st.query_params.from_dict({"page": "home", "t": token})
    st.rerun()

if page in PUBLIC:
    if page == "welcome":
        welcome.render(st.query_params.get("s", "1"))
    else:
        auth_view.render(page, st.query_params.get("d"), auth)
    st.stop()

# ---------- yahan se sirf login wale user ----------
if st.session_state.get("uid") != user.uid:       # har user ka apna data load hota hai
    fm = auth.file_manager_for(user)
    st.session_state.fm = fm
    st.session_state.uid = user.uid
    st.session_state.expenses = fm.load()
    st.session_state.wallet = fm.load_wallet()
    st.session_state.load_warnings = list(fm.warnings)
fm = st.session_state.fm
expenses = st.session_state.expenses
wallet = st.session_state.wallet


def flash(message):
    st.session_state["flash"] = message


overdue = len(ExpenseAnalytics(expenses).filtered("overdue"))
st.markdown(ui.clean(ui.drawer(user, page, overdue, auth.is_demo(user))), unsafe_allow_html=True)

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
    optimizer.render(expenses, wallet)
elif page == "profile":
    profile.render(user, expenses, auth, flash, token)
elif page == "about":
    about.render()
else:
    home.render(expenses, wallet, user.name)

nav_key = "manage" if page == "pay" else page          # profile/about par koi tab active nahi
st.markdown(ui.clean(ui.nav(nav_key)), unsafe_allow_html=True)
