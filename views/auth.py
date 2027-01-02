import time
from html import escape

import streamlit as st

from models.user import AuthError
from ui import components as ui
from views.welcome import _LOGO

_BACK = ui.icon("back", 22)
_LOCK = ui.icon("lock", 15)


def _dir_class(direction):
    # r = nayi screen right se aati hai, l = left se, warna neeche se uthti hai
    return {"r": "from-r", "l": "from-l"}.get(direction, "from-up")


def _brand(direction):
    return ui.clean(f"""
    <div class="au {_dir_class(direction)}">
      <div class="au-brand">{_LOGO}<span>Smart Bill Manager</span></div>
    </div>""")


def _toggle(mode, direction):
    on_login, on_signup = ("on", "") if mode == "login" else ("", "on")
    return ui.clean(f"""
    <div class="au-seg {mode} {_dir_class(direction)}">
      <i></i>
      <a class="{on_login}" href="?page=login&amp;d=l" target="_self">Log in</a>
      <a class="{on_signup}" href="?page=signup&amp;d=r" target="_self">Sign up</a>
    </div>""")


def _progress(step):
    bars = "".join(f'<i class="{"on" if i <= step else ""}"></i>' for i in (1, 2))
    return f'<div class="au-steps"><span>Step {step} of 2</span><div class="au-bars">{bars}</div></div>'


def _headline(title, text, direction):
    return (f'<div class="au-hd {_dir_class(direction)}"><div class="au-h1">{title}</div>'
            f'<div class="au-p">{text}</div></div>')


def _footer(direction, show_demo=True):
    demo = ('<div class="au-or"><span>or</span></div>'
            f'<a class="au-demo {_dir_class(direction)}" href="?page=demo" target="_self">Try the demo, no sign up needed</a>'
            if show_demo else "")
    return (f'<div class="au-trust {_dir_class(direction)}">{_LOCK} Your password is stored encrypted.</div>'
            + demo)


def _success(title, text):
    return ui.clean(f"""
    <div class="au-ok">
      <svg class="au-tick" width="92" height="92" viewBox="0 0 52 52">
        <circle class="c" cx="26" cy="26" r="23" fill="none"/>
        <path class="t" fill="none" d="M15 27l8 8 14-16"/>
      </svg>
      <div class="au-ok-h">{escape(title)}</div>
      <div class="au-ok-p">{escape(text)}</div>
    </div>""")


def _error(message):
    return f'<div class="au-err">{escape(message)}</div>'


def _go_home(auth, token, title, text):
    st.markdown(_success(title, text), unsafe_allow_html=True)
    time.sleep(1.4)                                  # tick animation poora dikhne do
    st.query_params.from_dict({"page": "home", "t": token})
    st.rerun()


def start_demo(auth):
    token = auth.start_demo()
    _go_home(auth, token, "Welcome to the demo", "Sample bills and wallet are ready.")


def _login(auth, direction):
    st.markdown(_toggle("login", direction), unsafe_allow_html=True)
    st.markdown(_headline("Welcome back", "Log in to see your bills and savings.", direction), unsafe_allow_html=True)
    with st.form("login_form"):
        email = st.text_input("Email", placeholder="you@example.com", autocomplete="email")
        password = st.text_input("Password", type="password", placeholder="Your password",
                                 autocomplete="current-password")
        submitted = st.form_submit_button("Log in")
    error_box = st.empty()
    if submitted:
        try:
            token = auth.login(email, password)
        except AuthError as err:
            error_box.markdown(_error(str(err)), unsafe_allow_html=True)
        else:
            error_box.empty()
            first = auth.user_from_token(token).first_name
            _go_home(auth, token, f"Welcome back, {first}", "You are logged in.")
    st.markdown(_footer(direction), unsafe_allow_html=True)


def _signup(auth, direction):
    step = st.session_state.get("su_step", 1)
    direction = st.session_state.pop("su_dir", None) or direction
    if step == 1:
        st.markdown(_toggle("signup", direction), unsafe_allow_html=True)
        st.markdown(_headline("Let's get you started", "First, what should we call you?", direction),
                    unsafe_allow_html=True)
        with st.form("signup_name"):
            name = st.text_input("Your name", placeholder="e.g. Danish Ali", autocomplete="name")
            st.markdown('<div class="au-note">We use it to greet you inside the app.</div>', unsafe_allow_html=True)
            submitted = st.form_submit_button("Continue")
        error_box = st.empty()
        if submitted:
            if len(name.strip()) < 2:
                error_box.markdown(_error("Please enter your name (at least 2 letters)."), unsafe_allow_html=True)
            else:
                st.session_state.update(su_step=2, su_name=name.strip(), su_dir="r")
                st.rerun()
        st.markdown(_footer(direction), unsafe_allow_html=True)
        return

    first = st.session_state.get("su_name", "there").split()[0]
    st.markdown(_progress(2), unsafe_allow_html=True)
    if st.button("← Back", key="su_back", type="tertiary"):
        st.session_state.update(su_step=1, su_dir="l")
        st.rerun()
    st.markdown(_headline("Create your login", f"Nice to meet you, {escape(first)}. Almost done.", direction),
                unsafe_allow_html=True)
    with st.form("signup_login"):
        email = st.text_input("Email", placeholder="you@example.com", autocomplete="email")
        password = st.text_input("Password", type="password", placeholder="At least 6 characters",
                                 autocomplete="new-password")
        submitted = st.form_submit_button("Create account")
    error_box = st.empty()
    if submitted:
        try:
            token = auth.signup(st.session_state.get("su_name", ""), email, password, password)
        except AuthError as err:
            error_box.markdown(_error(str(err)), unsafe_allow_html=True)
        else:
            error_box.empty()
            st.session_state.pop("su_step", None)
            _go_home(auth, token, f"Welcome, {first}", "Your account is ready.")
    st.markdown(_footer(direction, show_demo=False), unsafe_allow_html=True)


def render(mode, direction, auth):
    st.markdown(_brand(direction), unsafe_allow_html=True)
    if mode == "signup":
        _signup(auth, direction)
    else:
        _login(auth, direction)
