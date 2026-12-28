import streamlit as st

from models.analytics import ExpenseAnalytics
from ui import components as ui


def render(expenses, wallet, user_name):
    a = ExpenseAnalytics(expenses)
    bills, subs = a.filtered("bill"), a.filtered("sub")
    pending = a.filtered("all")
    rows = "".join(ui.payment_row(e) for e in a.upcoming(6)) or ui.empty_state()
    overdue = len(a.filtered("overdue"))
    soon = len([e for e in pending if 0 <= e.days_left() <= 3])

    html = f"""
    {ui.top_bar(user_name, a.alert_count())}
    <div class="lbl">Total payable</div>
    <div class="big">{ui.big_money(a.total(pending))}</div>
    <div class="actions">
      <a class="pill" href="?page=add" target="_self"><span class="pi">{ui.icon("arrow_up_right", 18)}</span>Add Bill</a>
      <a class="pill" href="?page=pay" target="_self"><span class="pi">{ui.icon("card", 18)}</span>Pay</a>
      <a class="pill opt" href="?page=optimizer" target="_self" aria-label="Optimize"><span class="pi">{ui.icon("sparkle", 18)}</span><span class="pl">Optimize</span></a>
    </div>
    <div class="home-grid">
      <div>
        <div class="sh"><div class="sh-t">Overview</div><a href="?page=wallet" target="_self">⊕ Add money</a></div>
        <div class="cards">
          {ui.wallet_card(wallet, a.total(pending))}
          {ui.overview_card("lav", "BILLS", bills, a)}
          {ui.overview_card("dark", "SUBSCRIPTIONS", subs, a)}
        </div>
        <div class="metrics">
          {ui.metric_tile(overdue, "Overdue")}
          {ui.metric_tile(soon, "Due in 3 days")}
          {ui.metric_tile(len(pending), "Pending expenses")}
        </div>
      </div>
      <div class="sheet">
        <div class="grab"></div>
        <div class="sh"><div class="sh-t">Upcoming Payments</div><a href="?page=manage" target="_self">See all</a></div>
        {rows}
      </div>
    </div>
    """
    st.markdown(ui.clean(html), unsafe_allow_html=True)