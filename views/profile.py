from html import escape

import streamlit as st

from models.user import AuthError
from ui import components as ui


def render(user, expenses, auth, flash, token):
    demo = auth.is_demo(user)
    bills = [e for e in expenses if e.get_priority() == 10]
    subs = [e for e in expenses if e.get_priority() != 10]
    since = user.created[:10]
    initial = escape(user.name.strip()[:1].upper() or "?")
    st.markdown(ui.clean(f"""
    <div class="page-title">Profile</div>
    <div class="pf-card">
      <div class="pf-av">{initial}</div>
      <div class="pf-name">{escape(user.name)}</div>
      <div class="pf-mail">{"Demo account" if demo else escape(user.email)}</div>
      <div class="pf-since">Member since {ui.fmt_date(since)}</div>
    </div>
    <div class="metrics on">{ui.metric_tile(len(bills), "Bills")}{ui.metric_tile(len(subs), "Subscriptions")}{ui.metric_tile(sum(1 for e in expenses if e.paid), "Paid")}</div>
    """), unsafe_allow_html=True)

    st.markdown('<div class="pf-h">Display name</div>', unsafe_allow_html=True)
    with st.form("rename_form"):
        new_name = st.text_input("Your name", value=user.name)
        renamed = st.form_submit_button("Save name")
    if renamed:
        try:
            auth.rename(user, new_name)
        except AuthError as err:
            st.error(str(err))
        else:
            flash("Name updated.")
            st.rerun()

    st.markdown('<div class="pf-h">Change password</div>', unsafe_allow_html=True)
    if demo:
        st.markdown('<div class="hint">Demo account me password nahi hota. Apna account banao to yahan password badal sakte ho.</div>',
                    unsafe_allow_html=True)
    else:
        st.markdown('<div class="hint">Password badalne par baqi devices automatically logout ho jate hain.</div>',
                    unsafe_allow_html=True)
        with st.form("password_form", clear_on_submit=True):
            current = st.text_input("Current password", type="password", autocomplete="current-password")
            new = st.text_input("New password (min 6 characters)", type="password", autocomplete="new-password")
            changed = st.form_submit_button("Update password")
        if changed:
            try:
                auth.change_password(user, current, new, keep_token=token)
            except AuthError as err:
                st.error(str(err))
            else:
                flash("Password updated.")
                st.rerun()

    st.markdown(ui.clean('<a class="pf-out" href="?page=logout" target="_self">Log out</a>'), unsafe_allow_html=True)
