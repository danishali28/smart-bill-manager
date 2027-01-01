import json
import os

import streamlit as st

from ui import components as ui

# ---------- "pehli baar" yaad rakhne ke liye chhoti file ----------
def _flag_path(fm):
    return os.path.join(os.path.dirname(fm.filepath) or ".", "settings.json")


def already_seen(fm):
    try:
        with open(_flag_path(fm), "r") as f:
            return bool(json.load(f).get("onboarded"))
    except (OSError, ValueError, AttributeError):
        return False


def mark_seen(fm):
    path = _flag_path(fm)
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w") as f:
            json.dump({"onboarded": True}, f)
    except OSError:
        pass   # zaroori nahi: na ho saka to welcome dobara dikh jayegi


# ---------- app logo (splash) ----------
_LOGO = """
<svg width="92" height="92" viewBox="0 0 92 92" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Smart Bill Manager logo">
  <defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d2ff7a"/><stop offset="1" stop-color="#9be33a"/></linearGradient></defs>
  <rect width="92" height="92" rx="26" fill="url(#lg)"/>
  <path d="M29 22h34a4 4 0 0 1 4 4v44l-6-4.5-5.5 4.5-5.5-4.5-5.5 4.5-5.5-4.5-6 4.5V26a4 4 0 0 1 4-4z" fill="#0c3326"/>
  <path d="M35 43l7 7 15-16" fill="none" stroke="#b6f24a" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
"""

# ---------- product previews (demo numbers, real-looking) ----------
_ART = {
    1: """
<div class="pv">
  <div class="pv-card lime"><div class="pv-cap">TOTAL PAYABLE</div><div class="pv-big">Rs 28,000</div><small>4 bills &bull; 4 subscriptions</small></div>
  <div class="pv-glass off"><span class="pv-ico">🏠</span><div><b>Hostel Rent</b><small>Due in 3 days</small></div><span class="amt">Rs 15,000</span></div>
  <div class="pv-glass"><span class="pv-ico">⚡</span><div><b>K-Electric</b><small>Due in 5 days</small></div><span class="amt">Rs 4,200</span></div>
</div>""",
    2: """
<div class="pv">
  <div class="pv-glass"><span class="pv-ico">🔔</span><div><b>K-Electric is due in 2 days</b><small>Rs 4,200 &bull; Tap to pay</small></div></div>
  <div class="pv-glass off dim"><span class="pv-ico">🎬</span><div><b>Netflix renews tomorrow</b><small>Rs 1,500</small></div></div>
  <div class="pv-card lime"><div class="pv-cap">WALLET</div><div class="pv-big">Rs 24,000</div><span class="pv-chip">Pay now</span></div>
</div>""",
    3: """
<div class="pv">
  <div class="pv-card lav"><div class="pv-cap">SAVINGS OPTIMIZER</div><div class="pv-big">Save Rs 2,200</div><small>Cut 2 subscriptions to fit your budget</small></div>
  <div class="pv-glass off"><span class="pv-ico">🎬</span><div><b>Netflix</b><small>Importance 1/5</small></div><span class="amt cut">Cut</span></div>
  <div class="pv-glass"><span class="pv-ico">🎧</span><div><b>Spotify</b><small>Importance 2/5</small></div><span class="amt cut">Cut</span></div>
  <div class="pv-glass off"><span class="pv-ico">🏋️</span><div><b>Gym</b><small>Importance 4/5</small></div><span class="amt keep">Keep</span></div>
</div>""",
}

_LOCK = ('<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
         'stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="10" width="16" height="11" rx="3"/>'
         '<path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg>')

_SLIDES = {
    1: ("Your Bills,", "Under Control", "Track every bill and subscription in one simple place.", "Get Started"),
    2: ("Never Miss", "A Due Date", "Get alerts before bills are due and pay straight from your wallet.", "Next"),
    3: ("Save On", "Subscriptions", "Set a budget and the optimizer tells you which subscriptions to cut.", "Open Dashboard"),
}


def render(slide_param):
    try:
        n = min(3, max(1, int(slide_param)))
    except (TypeError, ValueError):
        n = 1
    line1, line2, text, button = _SLIDES[n]
    nxt = "?page=home&onboarded=1" if n == 3 else f"?page=welcome&s={n + 1}"
    bars = "".join(f'<i class="{"on" if i <= n else ""}"></i>' for i in (1, 2, 3))
    art = _ART[n]
    splash = f'<div class="wl-splash"><div class="wl-logo">{_LOGO}</div><div class="wl-name">Smart Bill Manager</div></div>' if n == 1 else ""
    trust = f'<div class="wl-trust">{_LOCK} Your data stays on your device</div>' if n == 1 else ""

    html = f"""
    {splash}
    <div class="wl{' first' if n == 1 else ''}">
      <div class="wl-top">
        <span>0{n} / 03</span>
        <div class="wl-bars">{bars}</div>
        <a class="wl-skip" href="?page=home&onboarded=1" target="_self">Skip</a>
      </div>
      <div class="wl-text">
        <div class="wl-h">{line1}<br><span>{line2}</span></div>
        <div class="wl-p">{text}</div>
      </div>
      <div class="wl-art">{art}</div>
      <div class="wl-cta"><a class="wl-btn" href="{nxt}" target="_self">{button} <span>&rarr;</span></a>{trust}</div>
    </div>
    """
    st.markdown(ui.clean(html), unsafe_allow_html=True)