from datetime import date

import streamlit as st

from models.expense import Bill, Subscription, CATEGORIES, IMPORTANCE_LEVELS, IMPORTANCE_LABELS
from storage.file_manager import StorageError


def render(expenses, fm, flash):
    st.markdown('<div class="page-title">Add New Expense</div>', unsafe_allow_html=True)
    with st.form("add_form", clear_on_submit=True):
        kind = st.selectbox("Type", ["Bill", "Subscription"])
        name = st.text_input("Name (e.g. K-Electric, Netflix)")
        amount = st.number_input("Amount (Rs)", min_value=0.0, step=100.0)
        due = st.date_input("Due date", value=date.today())
        category = st.selectbox("Category", CATEGORIES)
        importance = st.selectbox("Importance (sirf Subscription ke liye)", IMPORTANCE_LEVELS, index=2,
                                  format_func=lambda v: IMPORTANCE_LABELS[v])
        submitted = st.form_submit_button("Add Expense")

    if submitted:
        try:
            if kind == "Bill":
                item = Bill(name.strip(), amount, due.isoformat(), category)
            else:
                item = Subscription(name.strip(), amount, due.isoformat(), category, priority=importance)
            expenses.append(item)
            try:
                fm.save(expenses)
            except StorageError:
                expenses.remove(item)      # save na ho to list se bhi hata do
                raise
            flash(f"'{name.strip()}' add ho gaya.")
            st.rerun()
        except (ValueError, StorageError) as err:
            st.error(str(err))