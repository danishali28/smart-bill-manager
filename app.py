from datetime import date

import pandas as pd
import streamlit as st

from models.expense import Bill, Subscription, CATEGORIES
from storage.file_manager import FileManager

st.set_page_config(page_title="Smart Bill Manager", page_icon="💰", layout="wide")

fm = FileManager()

if "expenses" not in st.session_state:
    st.session_state.expenses = fm.load()
expenses = st.session_state.expenses


def flash(message):
    st.session_state["flash"] = message


def to_dataframe(items):
    return pd.DataFrame([
        {
            "ID": e.expense_id,
            "Type": e.__class__.__name__,
            "Name": e.name,
            "Amount": e.amount,
            "Due Date": e.due_date,
            "Days Left": e.days_left(),
            "Status": e.status(),
            "Category": e.category,
            "Priority": e.get_priority(),
        }
        for e in items
    ])


st.title("💰 Smart Bill & Subscription Manager")

if "flash" in st.session_state:
    st.success(st.session_state.pop("flash"))

tab_view, tab_add, tab_edit = st.tabs(["📋 All Expenses", "➕ Add New", "✏️ Edit / Delete"])

# ---------------- TAB 1: VIEW + SORT ----------------
with tab_view:
    if not expenses:
        st.info("Abhi koi expense nahi hai. 'Add New' tab se pehla bill add karo.")
    else:
        df = to_dataframe(expenses)

        c1, c2, c3 = st.columns(3)
        type_filter = c1.selectbox("Type", ["All", "Bill", "Subscription"])
        sort_by = c2.selectbox("Sort by", ["Due Date", "Amount", "Name", "Priority", "Category"])
        order = c3.radio("Order", ["Ascending", "Descending"], horizontal=True)

        if type_filter != "All":
            df = df[df["Type"] == type_filter]
        df = df.sort_values(sort_by, ascending=(order == "Ascending"))

        m1, m2, m3 = st.columns(3)
        m1.metric("Total Expenses", len(df))
        m2.metric("Total Amount", f"Rs {df['Amount'].sum():,.0f}")
        m3.metric("Overdue", int((df["Status"] == "Overdue").sum()))

        st.dataframe(df.drop(columns=["ID"]), hide_index=True)

# ---------------- TAB 2: ADD ----------------
with tab_add:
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

# ---------------- TAB 3: EDIT / DELETE ----------------
with tab_edit:
    if not expenses:
        st.info("Edit ya delete karne ke liye pehle expense add karo.")
    else:
        labels = {
            e.expense_id: f"{e.name} ({e.__class__.__name__}, Rs {e.amount:,.0f}, {e.due_date})"
            for e in expenses
        }
        chosen_id = st.selectbox(
            "Expense chuno", list(labels.keys()), format_func=lambda i: labels[i]
        )
        target = next(e for e in expenses if e.expense_id == chosen_id)

        st.caption(f"Type: {target.__class__.__name__} (type edit me change nahi hoti)")

        cat_index = CATEGORIES.index(target.category) if target.category in CATEGORIES else len(CATEGORIES) - 1

        with st.form(f"edit_form_{chosen_id}"):
            new_name = st.text_input("Name", value=target.name)
            new_amount = st.number_input("Amount (Rs)", min_value=0.0, step=100.0, value=float(target.amount))
            new_due = st.date_input("Due date", value=date.fromisoformat(target.due_date))
            new_cat = st.selectbox("Category", CATEGORIES, index=cat_index)
            save_clicked = st.form_submit_button("Save Changes")

        if save_clicked:
            try:
                target.update(new_name.strip(), new_amount, new_due.isoformat(), new_cat)
                fm.save(expenses)
                flash("Changes save ho gaye.")
                st.rerun()
            except ValueError as err:
                st.error(str(err))

        st.divider()
        confirm = st.checkbox("Haan, is expense ko delete karna hai", key=f"confirm_{chosen_id}")
        if st.button("🗑️ Delete", disabled=not confirm):
            expenses[:] = [e for e in expenses if e.expense_id != chosen_id]
            fm.save(expenses)
            flash("Expense delete ho gaya.")
            st.rerun()