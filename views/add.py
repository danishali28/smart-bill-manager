from datetime import date

import streamlit as st

from models.expense import Bill, Subscription, CATEGORIES


def render(expenses, fm, flash):
    st.markdown('<div class="page-title">Add New Expense</div>', unsafe_allow_html=True)
    with st.form("add_form", clear_on_submit=True):
        kind = st.selectbox("Type", ["Bill", "Subscription"])
        name = st.text_input("Name (e.g. K-Electric, Netflix)")
        amount = st.number_input("Amount (Rs)", min_value=0.0, step=100.0)
        due = st.date_input("Due date", value=date.today())
        category = st.selectbox("Category", CATEGORIES)
        submitted = st.form_submit_button("Add Expense")

    if submitted:
        try:
            cls = Bill if kind == "Bill" else Subscription
            expenses.append(cls(name.strip(), amount, due.isoformat(), category))
            fm.save(expenses)
            flash(f"'{name.strip()}' add ho gaya.")
            st.rerun()
        except ValueError as err:
            st.error(str(err))