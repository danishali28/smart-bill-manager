import streamlit as st

from models.optimizer import Optimizer
from ui import components as ui


def render(expenses, wallet):
    header = f"""
    <div class="ana-top">
      <a class="rb" href="?page=home" target="_self">{ui.icon("back", 22)}</a>
      <div class="t">Savings Optimizer</div>
      <a class="rb" href="?page=analytics" target="_self">{ui.icon("chart", 22)}</a>
    </div>
    """
    st.markdown(ui.clean(header), unsafe_allow_html=True)

    pending = [e for e in expenses if not e.paid]
    if not pending:
        st.markdown(ui.empty_state("Koi pending expense nahi hai.<br>Optimize karne ke liye pehle bills add karo."),
                    unsafe_allow_html=True)
        return

    total = sum(e.amount for e in pending)
    default_budget = wallet.get_balance() if wallet.get_balance() > 0 else total

    left, right = st.columns(2, gap="large")
    with left:
        st.markdown(ui.clean('<div class="hint">Budget daalo. System sabse kam zaroori subscriptions pehle cut karne ka '
                    'mashwara dega. Bills zaroori hain, wo kabhi cut nahi hote. Subscription ki importance '
                    '<a href="?page=manage" target="_self">Bills &rarr; Edit</a> me badal sakte ho.</div>'),
                    unsafe_allow_html=True)
        budget = st.number_input("Is mahine ka budget (Rs)", min_value=0.0, step=500.0,
                                 value=float(default_budget),
                                 help="Shuru me Wallet ka balance dikhta hai. Jo chaho likh do.")
        result = Optimizer().suggest_cuts(expenses, budget)
        after = ui.money(result.new_total)
        tiles = f"""
        <div class="stats four">
          {ui.metric_tile(ui.money(result.total), "Total payable")}
          {ui.metric_tile(ui.money(result.budget), "Your budget")}
          {ui.metric_tile(ui.money(result.saved), "You save")}
          {ui.metric_tile(after, "After cuts")}
        </div>
        """
        st.markdown(ui.clean(ui.optimizer_verdict(result) + tiles), unsafe_allow_html=True)

    with right:
        if result.cuts:
            rows = "".join(ui.optimizer_row(e, "cut") for e in result.cuts)
            st.markdown(ui.clean(f'<div class="sh"><div class="sh-t">Cut karo ({len(result.cuts)})</div></div>{rows}'),
                        unsafe_allow_html=True)
        kept_rows = "".join(ui.optimizer_row(e, "keep") for e in result.kept)
        st.markdown(ui.clean(f'<div class="sh" style="margin-top:18px"><div class="sh-t">Rakho ({len(result.kept)})</div></div>'
                             f'{kept_rows or ui.empty_state("Kuch nahi bacha.")}'), unsafe_allow_html=True)
