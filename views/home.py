import streamlit as st

from models.analytics import ExpenseAnalytics
from ui import components as ui


def render(expenses, user_name):
    a = ExpenseAnalytics(expenses)
    bills, subs = a.filtered("bill"), a.filtered("sub")
    rows = "".join(ui.payment_row(e) for e in a.upcoming(6)) or ui.empty_state()
    overdue = len(a.filtered("overdue"))
    soon = len([e for e in expenses if 0 <= e.days_left() <= 3])

    html = f"""
    {ui.top_bar(user_name, a.alert_count())}
    <div class="lbl">Total payable</div>
    <div class="big">{ui.big_money(a.total(expenses))}</div>
    <div class="actions">
      <a class="pill" href="?page=add" target="_self"><span class="pi">{ui.icon("arrow_up_right", 18)}</span>Add Bill</a>
      <a class="pill" href="?page=optimizer" target="_self"><span class="pi">{ui.icon("sparkle", 18)}</span>Optimize</a>
      <a class="pill sq" href="?page=manage" target="_self"><span class="pi">{ui.icon("grid", 18)}</span></a>
    </div>
    <div class="home-grid">
      <div>
        <div class="sh"><div class="sh-t">Overview</div><a href="?page=add" target="_self">⊕ Add</a></div>
        <div class="cards">
          {ui.overview_card("lime", "BILLS", bills, a)}
          {ui.overview_card("lav", "SUBSCRIPTIONS", subs, a)}
        </div>
        <div class="metrics">
          {ui.metric_tile(overdue, "Overdue")}
          {ui.metric_tile(soon, "Due in 3 days")}
          {ui.metric_tile(len(expenses), "Total expenses")}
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