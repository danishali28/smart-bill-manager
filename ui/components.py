import re
from datetime import date, datetime
from html import escape

import streamlit as st

ICONS = {
    "home": '<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
    "list": '<path d="M4 7h16M4 12h16M4 17h10"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "chart": '<path d="M5 20V10M12 20V4M19 20v-7"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
    "bell": '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 8 3 8H3s3-1 3-8"/><path d="M10 20a2 2 0 0 0 4 0"/>',
    "arrow_up_right": '<path d="M7 17 17 7M8 7h9v9"/>',
    "sparkle": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/>',
    "grid": '<rect x="4" y="4" width="6.5" height="6.5" rx="1.6"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.6"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.6"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.6"/>',
    "back": '<path d="M15 6l-6 6 6 6"/>',
    "more": '<circle cx="5" cy="12" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="19" cy="12" r="1.3"/>',
    "wallet": '<path d="M3 7a2 2 0 0 1 2-2h13v4"/><path d="M3 7v11a2 2 0 0 0 2 2h14a1 1 0 0 0 1-1v-9a1 1 0 0 0-1-1H5a2 2 0 0 1-2-2z"/><circle cx="16.5" cy="14" r="1.2"/>',
    "chevron": '<path d="M9 6l6 6-6 6"/>',
    "card": '<rect x="3" y="6" width="18" height="13" rx="3"/><path d="M3 10.5h18"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5"/><path d="M12 7.5h.01"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="m9 12 2 2 4-4"/>',
    "lock": '<rect x="4" y="10" width="16" height="11" rx="3"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
    "logout": '<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><path d="M16 17l5-5-5-5"/><path d="M21 12H9"/>',
    "repeat": '<path d="M17 2l4 4-4 4"/><path d="M3 11V9a3 3 0 0 1 3-3h15"/><path d="M7 22l-4-4 4-4"/><path d="M21 13v2a3 3 0 0 1-3 3H3"/>',
}

CATEGORY_EMOJI = {
    "Electricity": "⚡", "Gas": "🔥", "Water": "💧", "Internet": "🌐", "Mobile": "📱",
    "Tuition Fee": "🎓", "Rent": "🏠", "Entertainment": "🎬", "Other": "📦",
}


_PAGE_LINK = re.compile(r'href="(\?page=[^"]*)"')


def clean(html):
    """Streamlit markdown me khali lines / indent HTML tod dete hain, isliye saaf karo.
    Login ke baad har andar ke link me session token (t=...) bhi jor deta hai, taake page
    badalne par user logout na ho."""
    text = "\n".join(line.strip() for line in html.splitlines() if line.strip())
    token = st.session_state.get("tok", "")
    if token:
        text = _PAGE_LINK.sub(lambda m: f'href="{m.group(1)}&amp;t={token}"', text)
    return text


def icon(name, size=22):
    return (f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round">{ICONS[name]}</svg>')


def money(value):
    return f"Rs {value:,.0f}"


def big_money(value):
    whole, cents = f"{value:,.2f}".split(".")
    return f'Rs {whole}<span class="cents">.{cents}</span>'


def fmt_date(iso):
    d = date.fromisoformat(iso)
    return f"{d:%b} {d.day}"


def greeting():
    hour = datetime.now().hour
    if hour < 12:
        return "Good Morning,"
    return "Good Afternoon," if hour < 17 else "Good Evening,"


def top_bar(user_name, alerts):
    badge = f'<span class="badge">{alerts}</span>' if alerts else ""
    return (f'<div class="top"><div><div class="hello">{greeting()}</div>'
            f'<div class="uname">{escape(user_name)}</div></div>'
            f'<div class="top-r"><a class="bell" href="?page=analytics&amp;f=overdue" target="_self">{icon("bell", 22)}{badge}</a></div></div>')


def drawer(user, active, overdue=0, demo=False):
    """Side menu (right side se khulta hai). Bina JavaScript ke, checkbox + label (CSS) se chalta hai."""
    initial = escape(user.name.strip()[:1].upper() or "?")

    def link(key, label, ic, extra=""):
        cls = "drw-i on" if key == active else "drw-i"
        return f'<a class="{cls}" href="?page={key}" target="_self"><b>{icon(ic, 21)}</b><span>{label}</span>{extra}</a>'

    alert_badge = f'<em>{overdue}</em>' if overdue else ""
    demo_box = ('<div class="drw-demo"><b>Demo account</b>Ye sample data hai. Apna account banane ke liye '
                'Logout karke Sign up karo.</div>') if demo else ""
    return f"""
    <div class="drw">
      <input type="checkbox" id="drwchk" class="drw-chk" aria-label="Menu">
      <label for="drwchk" class="drw-btn" title="Menu">{initial}</label>
      <label for="drwchk" class="drw-scrim" aria-hidden="true"></label>
      <nav class="drw-panel">
        <div class="drw-user"><div class="drw-av">{initial}</div>
          <div><div class="drw-name">{escape(user.name)}</div><div class="drw-mail">{"Demo mode" if demo else escape(user.email)}</div></div></div>
        {demo_box}
        <div class="drw-sec">Main</div>
        {link("home", "Home", "home")}
        {link("manage", "Bills &amp; Subscriptions", "list")}
        {link("analytics", "Analytics", "chart")}
        {link("wallet", "Wallet", "wallet")}
        <div class="drw-sec">Tools</div>
        {link("optimizer", "Savings Optimizer", "sparkle")}
        {link("add", "Add expense", "plus")}
        {link("pay", "Pay a bill", "card")}
        <a class="drw-i" href="?page=analytics&amp;f=overdue" target="_self"><b>{icon("bell", 21)}</b><span>Overdue alerts</span>{alert_badge}</a>
        <div class="drw-sec">Account</div>
        {link("profile", "Profile &amp; security", "shield")}
        {link("about", "Help &amp; About", "info")}
        <a class="drw-i out" href="?page=logout" target="_self"><b>{icon("logout", 21)}</b><span>Log out</span></a>
      </nav>
    </div>"""


def nav(active):
    items = [("home", "Home", "home"), ("manage", "Bills", "list"), None,
             ("analytics", "Analytics", "chart"), ("wallet", "Wallet", "wallet")]
    parts = []
    for item in items:
        if item is None:
            parts.append(f'<a class="fab" href="?page=add" target="_self" aria-label="Add expense">{icon("plus", 28)}</a>')
            continue
        key, label, ic = item
        cls = "nav-i active" if key == active else "nav-i"
        parts.append(f'<a class="{cls}" href="?page={key}" target="_self">{icon(ic, 24)}<span>{label}</span></a>')
    style = "light" if active == "home" else "dark"
    return f'<nav class="nav {style}">{"".join(parts)}</nav>'


def status_text(expense):
    if expense.paid:
        return "Paid", "good"
    left = expense.days_left()
    if left < 0:
        return f"Overdue {-left}d", "bad"
    if left == 0:
        return "Due today", "warn"
    if left <= 3:
        return f"Due in {left}d", "warn"
    return f"In {left} days", "ok"


def payment_row(expense, dark=False):
    text, cls = status_text(expense)
    emoji = CATEGORY_EMOJI.get(expense.category, "📦")
    return (f'<div class="row{" dark" if dark else ""}"><div class="ico">{emoji}</div>'
            f'<div class="rinfo"><b>{escape(expense.name)}</b>'
            f'<small>{escape(expense.category)} • {fmt_date(expense.due_date)}</small></div>'
            f'<div class="ramt"><b>- {money(expense.amount)}</b><small class="{cls}">{text}</small></div></div>')


def empty_state(text="Abhi koi expense nahi hai.<br>Neeche + button se pehla bill add karo."):
    return f'<div class="empty">{text}</div>'


def wallet_card(wallet, pending_total):
    balance = wallet.get_balance()
    after = balance - pending_total
    after_text = money(after) if after >= 0 else f"- {money(-after)}"
    return (f'<div class="card lime"><span class="tag">WALLET</span>'
            f'<div class="mid">Available balance</div>'
            f'<div class="cb"><div><small>Balance</small><b>{money(balance)}</b></div>'
            f'<div class="r"><small>After bills</small><b class="dsm">{after_text}</b></div></div></div>')


def overview_card(kind, label, items, analytics):
    nxt = analytics.next_due(items)
    name = escape(nxt.name) if nxt else "Nothing due"
    due = fmt_date(nxt.due_date) if nxt else "--"
    return (f'<div class="card {kind}"><span class="tag">{label}</span>'
            f'<div class="mid">{len(items)} pending • {name}</div>'
            f'<div class="cb"><div><small>Pending</small><b>{money(analytics.total(items))}</b></div>'
            f'<div class="r"><small>Next due</small><b class="dsm">{due}</b></div></div></div>')


def history_row(item):
    incoming = item["kind"] == "in"
    sign = "+" if incoming else "-"
    return (f'<div class="row dark"><div class="ico">{"💰" if incoming else "🧾"}</div>'
            f'<div class="rinfo"><b>{escape(str(item["note"]))}</b><small>{escape(str(item["date"]))}</small></div>'
            f'<div class="ramt"><b class="{"in" if incoming else ""}">{sign} {money(item["amount"])}</b></div></div>')


def stat_tile(tone, ic, amount, label):
    return (f'<div class="stat"><span class="sico {tone}">{icon(ic, 20)}</span>'
            f'<b>{big_money(amount)}</b><small>{label}</small></div>')


def metric_tile(value, label):
    return f'<div class="stat"><b>{value}</b><small>{label}</small></div>'


def banner(change):
    if change is None:
        big, text = "--", "Pichle mahine ka data nahi hai"
    else:
        arrow = "↑" if change >= 0 else "↓"
        word = "zyada" if change >= 0 else "kam"
        big, text = f"{change:+.1f}% {arrow}", f"Kharcha pichle mahine se {word} hai"
    return (f'<a class="banner" href="?page=optimizer" target="_self"><div><b>{big}</b>'
            f'<small>{text}</small></div>{icon("chevron", 24)}</a>')


def optimizer_verdict(result):
    if not result.needs_cuts:
        cls, title = "ok", "Budget theek hai"
        text = f"Total {money(result.total)} aapke budget {money(result.budget)} ke andar hai. Koi cut nahi chahiye."
    elif result.feasible:
        n = len(result.cuts)
        cls, title = "cut", f"{n} subscription{'s' if n > 1 else ''} cut karo"
        text = f"{money(result.saved)} bachenge. Naya total {money(result.new_total)} budget ke andar aa jayega."
    else:
        cls, title = "bad", "Sirf cut se kaam nahi chalega"
        text = (f"Saari subscriptions hatane ke baad bhi {money(result.shortfall)} zyada hain, "
                "kyunke Bills zaroori hain aur cut nahi hote. Budget badhao ya Wallet me paise add karo.")
    return f'<div class="verdict {cls}"><b>{title}</b><small>{text}</small></div>'


def optimizer_row(expense, action):
    """action: 'cut' ya 'keep'."""
    emoji = CATEGORY_EMOJI.get(expense.category, "📦")
    p = expense.get_priority()
    level = f"Importance {p}/5" if p < 10 else "Bill • Zaroori"
    label, cls = ("Cut", "bad") if action == "cut" else ("Keep", "good")
    return (f'<div class="row dark"><div class="ico">{emoji}</div>'
            f'<div class="rinfo"><b>{escape(expense.name)}</b>'
            f'<small>{level} • {fmt_date(expense.due_date)}</small></div>'
            f'<div class="ramt"><b>{money(expense.amount)}</b><small class="{cls}">{label}</small></div></div>')


def _smooth_path(points):
    path = f"M{points[0][0]:.1f},{points[0][1]:.1f}"
    for i in range(len(points) - 1):
        p0 = points[i - 1] if i > 0 else points[i]
        p1, p2 = points[i], points[i + 1]
        p3 = points[i + 2] if i + 2 < len(points) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        path += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return path


def trend_chart(bills, subs):
    """bills / subs: [(month_label, total, is_current_month), ...]"""
    W, H, TOP, BASE = 360, 170, 46, 140
    n = len(bills)
    maxv = max([v for _, v, _ in bills + subs] or [0])

    def points(series):
        pts = []
        for i, (_, value, _) in enumerate(series):
            y = BASE - (value / maxv) * (BASE - TOP) if maxv > 0 else BASE - 35
            pts.append(((i + 0.5) * W / n, y))
        return pts

    bp, sp = points(bills), points(subs)
    now = next((i for i, (_, _, flag) in enumerate(bills) if flag), n - 1)
    nx, ny = bp[now][0], min(bp[now][1], sp[now][1])
    label = money(bills[now][1] + subs[now][1])
    bw = 16 + 7.4 * len(label)
    bx = min(max(nx - bw / 2, 4), W - bw - 4)
    by = max(ny - 44, 4)
    bill_line = _smooth_path(bp)
    area = f"{bill_line} L{bp[-1][0]:.1f},{H} L{bp[0][0]:.1f},{H} Z"
    svg = (
        f'<svg class="trend" viewBox="0 0 {W} {H}" role="img" aria-label="Monthly bills and subscriptions">'
        '<defs><linearGradient id="band" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#b6f24a" stop-opacity="0"/><stop offset="1" stop-color="#b6f24a" stop-opacity=".26"/></linearGradient>'
        '<linearGradient id="area" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#b6f24a" stop-opacity=".2"/><stop offset="1" stop-color="#b6f24a" stop-opacity="0"/></linearGradient></defs>'
        f'<rect x="{nx - W / n / 2:.1f}" y="0" width="{W / n:.1f}" height="{H}" fill="url(#band)"/>'
        f'<path d="{area}" fill="url(#area)"/>'
        f'<path d="{_smooth_path(sp)}" fill="none" stroke="#b7b3f5" stroke-width="2" stroke-linecap="round"/>'
        f'<path d="{bill_line}" fill="none" stroke="#b6f24a" stroke-width="2.4" stroke-linecap="round"/>'
        f'<circle cx="{nx:.1f}" cy="{bp[now][1]:.1f}" r="9" fill="#b6f24a" fill-opacity=".25"/>'
        f'<circle cx="{nx:.1f}" cy="{bp[now][1]:.1f}" r="4.5" fill="#f4ffd9"/>'
        f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="26" rx="13" fill="#b6f24a"/>'
        f'<text x="{bx + bw / 2:.1f}" y="{by + 17.5:.1f}" text-anchor="middle" font-size="12.5" font-weight="700" fill="#0d0d0d">{label}</text>'
        '</svg>'
    )
    months = "".join(f'<span class="{"now" if flag else ""}">{name}</span>' for name, _, flag in bills)
    legend = ('<div class="legend"><span><i style="background:#b6f24a"></i>Bills</span>'
              '<span><i style="background:#b7b3f5"></i>Subscriptions</span></div>')
    return f'<div class="chart">{svg}<div class="months">{months}</div>{legend}</div>'
