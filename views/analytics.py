import streamlit as st

from models.analytics import ExpenseAnalytics
from ui import components as ui

FILTERS = [("all", "All"), ("bill", "Bills"), ("sub", "Subscriptions"), ("overdue", "Overdue")]


def render(expenses, kind):
    kind = kind if kind in dict(FILTERS) else "all"
    a = ExpenseAnalytics(expenses)
    items = a.filtered(kind)

    chips = "".join(
        f'<a class="chip{" on" if key == kind else ""}" href="?page=analytics&amp;f={key}" target="_self">{label}</a>'
        for key, label in FILTERS
    )
    chart = ui.trend_chart(a.monthly_totals("bill"), a.monthly_totals("sub"))
    rows = "".join(ui.payment_row(e, dark=True) for e in a.upcoming(8, kind)) or ui.empty_state()
    label = dict(FILTERS)[kind]

    html = f"""
    <div class="ana-top">
      <a class="rb" href="?page=home" target="_self">{ui.icon("back", 22)}</a>
      <div class="t">Analytics</div>
      <a class="rb" href="?page=manage" target="_self">{ui.icon("more", 22)}</a>
    </div>
    <div class="chips">{chips}</div>
    <div class="ana-grid">
      <div>
        <div class="lbl">Total payable</div>
        <div class="big">{ui.big_money(a.total(items))}</div>
        {chart}
      </div>
      <div>
        <div class="stats">
          {ui.stat_tile("lime", "card", a.total(a.filtered("bill")), "Total Bills")}
          {ui.stat_tile("lav", "repeat", a.total(a.filtered("sub")), "Total Subscriptions")}
        </div>
        {ui.banner(a.month_change())}
        <div class="sh"><div class="sh-t">Payments</div><a href="?page=analytics&amp;f=all" target="_self">{label} ▾</a></div>
        {rows}
      </div>
    </div>
    """
    st.markdown(ui.clean(html), unsafe_allow_html=True)