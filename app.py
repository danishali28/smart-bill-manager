import streamlit as st

from storage.file_manager import FileManager
from ui import components as ui
from ui.styles import CSS
from views import add, analytics, home, manage

USER_NAME = "Danish Ali"   # apna naam yahan badal sakte ho

st.set_page_config(page_title="Smart Bill Manager", page_icon="💰", layout="wide",
                   initial_sidebar_state="collapsed")
st.markdown("<style>" + CSS + "</style>", unsafe_allow_html=True)

fm = FileManager()
if "expenses" not in st.session_state:
    st.session_state.expenses = fm.load()
expenses = st.session_state.expenses


def flash(message):
    st.session_state["flash"] = message


def info_page(title, lines):
    body = "".join(f"<div class='empty'>{line}</div>" for line in lines)
    st.markdown(f'<div class="page-title">{title}</div>{body}', unsafe_allow_html=True)


page = st.query_params.get("page", "home")
if page not in ("home", "analytics", "manage", "add", "profile", "optimizer"):
    page = "home"

if "flash" in st.session_state:
    st.success(st.session_state.pop("flash"))

if page == "analytics":
    analytics.render(expenses, st.query_params.get("f", "all"))
elif page == "manage":
    manage.render(expenses, fm, flash)
elif page == "add":
    add.render(expenses, fm, flash)
elif page == "profile":
    info_page("Profile", ["Danish Ali (SU92-BSAIM-F25-225)", "Moiz Safdar (SU92-BSAIM-F25-209)",
                          "Wallet aur login baad ke sprints me aayenge."])
elif page == "optimizer":
    info_page("Savings Optimizer", ["Ye page Sprint 5 me banega.",
                                    "Budget daalo, aur system batayega kaunsa kharcha cut karna hai."])
else:
    home.render(expenses, USER_NAME)

st.markdown(ui.clean(ui.nav(page)), unsafe_allow_html=True)