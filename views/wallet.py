import streamlit as st

from storage.file_manager import StorageError
from ui import components as ui


def render(wallet, fm, flash):
    header = f"""
    <div class="page-title">Wallet</div>
    <div class="lbl">Available balance</div>
    <div class="big">{ui.big_money(wallet.get_balance())}</div>
    """
    st.markdown(ui.clean(header), unsafe_allow_html=True)

    with st.form("add_money_form", clear_on_submit=True):
        amount = st.number_input("Kitne paise add karne hain? (Rs)", min_value=0.0, step=500.0)
        note = st.text_input("Note (optional)", placeholder="e.g. Pocket money")
        submitted = st.form_submit_button("Add Money")

    if submitted:
        try:
            wallet.add_money(amount, note.strip() or "Money added")
            fm.save_wallet(wallet)
            flash(f"Rs {amount:,.0f} wallet me add ho gaye.")
            st.rerun()
        except (ValueError, StorageError) as err:
            st.error(str(err))

    rows = "".join(ui.history_row(h) for h in wallet.history[:10]) or ui.empty_state("Abhi koi transaction nahi hai.")
    st.markdown(ui.clean(f'<div class="sh" style="margin-top:22px"><div class="sh-t">History</div></div>{rows}'),
                unsafe_allow_html=True)