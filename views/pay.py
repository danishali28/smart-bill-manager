import streamlit as st

from models.wallet import InsufficientBalanceError
from storage.file_manager import StorageError


def render(expenses, wallet, fm, flash):
    st.markdown('<div class="page-title">Pay a Bill</div>', unsafe_allow_html=True)
    pending = sorted([e for e in expenses if not e.paid], key=lambda e: e.due_date)
    if not pending:
        st.info("Koi pending expense nahi hai. Sab paid hain.")
        return

    labels = {e.expense_id: f"{e.name} (Rs {e.amount:,.0f}, due {e.due_date})" for e in pending}
    chosen_id = st.selectbox("Kaunsa expense pay karna hai?", list(labels.keys()),
                             format_func=lambda i: labels[i])
    target = next(e for e in pending if e.expense_id == chosen_id)
    after = wallet.get_balance() - target.amount

    c1, c2, c3 = st.columns(3)
    c1.metric("Wallet balance", f"Rs {wallet.get_balance():,.0f}")
    c2.metric("Amount", f"Rs {target.amount:,.0f}")
    c3.metric("After payment", f"Rs {after:,.0f}")

    if after < 0:
        st.warning(f"Balance kam hai. Rs {-after:,.0f} aur chahiye. "
                   "Pehle Wallet page se paise add karo.")

    if st.button("Pay now", disabled=after < 0):
        try:
            wallet.pay(target.amount, f"Paid {target.name}")
            target.mark_paid()
            fm.save_wallet(wallet)
            fm.save(expenses)
            flash(f"'{target.name}' pay ho gaya.")
            st.rerun()
        except (InsufficientBalanceError, ValueError, StorageError) as err:
            st.error(str(err))