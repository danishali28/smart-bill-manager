CSS = """
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
:root{--bg:#0b0b0c;--s1:#161617;--s2:#1f1f21;--line:#2a2a2d;--lime:#b6f24a;--lav:#b7b3f5;
--mut:#8e8e93;--red:#ff6b6b;--amber:#ffb84d;--ink:#0d0d0d;}
html,body,.stApp,.stApp *{font-family:'Plus Jakarta Sans',system-ui,-apple-system,'Segoe UI',sans-serif;}
#MainMenu,footer,header[data-testid="stHeader"],[data-testid="stToolbar"],[data-testid="stDecoration"]{display:none!important;}
.stApp{background:radial-gradient(120% 55% at 50% 0%,#1b1d17 0%,#0b0b0c 58%);color:#fff;}
.block-container{padding:1.2rem 1rem 8rem!important;max-width:760px!important;margin:0 auto;}
.stApp a{text-decoration:none!important;}
.ic{display:block}

/* ---------- top bar ---------- */
.top{display:flex;justify-content:space-between;align-items:center;margin-bottom:18px}
.hello{color:var(--mut);font-size:15px}
.uname{margin-top:2px;font-size:22px;font-weight:700;letter-spacing:-.2px;color:#fff}
.bell{position:relative;width:46px;height:46px;border-radius:50%;background:var(--s2);display:grid;place-items:center;color:#fff!important}
.bell .badge{position:absolute;top:-3px;right:-3px;min-width:20px;height:20px;border-radius:10px;background:var(--red);color:#fff;font-size:11px;font-weight:700;display:grid;place-items:center;padding:0 5px}

/* ---------- balance + actions ---------- */
.lbl{color:var(--mut);font-size:15px;margin:6px 0 2px}
.big{font-size:46px;font-weight:700;letter-spacing:-1.2px;line-height:1.1;color:#fff}
.cents{color:var(--mut);font-size:.6em;font-weight:600;letter-spacing:0}
.actions{display:flex;gap:10px;margin:18px 0 24px}
.pill{display:flex;align-items:center;gap:10px;background:var(--s2);color:#fff!important;border-radius:999px;padding:8px 20px 8px 8px;font-weight:600;font-size:15px}
.pill .pi{width:36px;height:36px;border-radius:50%;background:#2c2c2f;display:grid;place-items:center}
.pill.sq{padding:8px}
.pill{white-space:nowrap}
@media (max-width:480px){.pill.opt{padding:8px}.pill.opt .pl{display:none}}

/* ---------- section heading ---------- */
.sh{display:flex;justify-content:space-between;align-items:center;margin:4px 0 14px}
.sh-t{font-size:18px;font-weight:700;color:#fff}
.sh a{color:var(--mut)!important;font-size:14px;font-weight:500}

/* ---------- cards ---------- */
.cards{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding-left:16px;margin:0 -16px;padding:0 16px 4px;scrollbar-width:none}
.cards::-webkit-scrollbar{display:none}
.card{position:relative;flex:0 0 80%;scroll-snap-align:start;border-radius:26px;padding:20px;min-height:176px;color:var(--ink);overflow:hidden;display:flex;flex-direction:column;justify-content:space-between}
.card.lime{background:linear-gradient(135deg,#bff55c,#a6e43f)}
.card.lav{background:linear-gradient(135deg,#c4c0f8,#a9a4ee)}
.card.dark{background:linear-gradient(135deg,#2a2a2e,#17171a);color:#fff}
.card.dark .tag{background:var(--lime);color:var(--ink)}
.card::after{content:"";position:absolute;right:-70px;bottom:-95px;width:230px;height:230px;border-radius:50%;box-shadow:0 0 0 30px rgba(0,0,0,.045),0 0 0 62px rgba(0,0,0,.035)}
.card.dark::after{box-shadow:0 0 0 30px rgba(255,255,255,.03),0 0 0 62px rgba(255,255,255,.025)}
.card>*{position:relative;z-index:1}
.tag{align-self:flex-start;background:var(--ink);color:#fff;font-size:11px;font-weight:700;letter-spacing:1.4px;padding:6px 14px;border-radius:8px}
.mid{font-size:18px;font-weight:700;margin:14px 0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.cb{display:flex;justify-content:space-between;align-items:flex-end}
.cb small{display:block;font-size:13px;opacity:.7;font-weight:500}
.cb b{font-size:27px;font-weight:800;letter-spacing:-.6px}
.cb .r{text-align:right}
.cb .dsm{font-size:17px;font-weight:700;letter-spacing:0}

/* ---------- white bottom sheet + rows ---------- */
.sheet{background:#fff;color:#111;border-radius:28px 28px 0 0;margin:22px -16px 0;padding:10px 20px 28px}
.sheet .grab{width:44px;height:4px;border-radius:2px;background:#d9d9dc;margin:0 auto 16px}
.sheet .sh-t{color:#111}
.row{display:flex;align-items:center;gap:14px;padding:14px 0;border-bottom:1px solid #ececef}
.row:last-child{border-bottom:0}
.ico{width:48px;height:48px;border-radius:50%;background:#ececef;display:grid;place-items:center;font-size:21px;flex:none}
.rinfo{flex:1;min-width:0}
.rinfo b{display:block;font-size:16px;font-weight:700;color:#111;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.rinfo small{color:#8e8e93;font-size:13px}
.ramt{text-align:right;flex:none}
.ramt b{display:block;font-size:16px;font-weight:700;color:#111}
.ramt small{font-size:12px;font-weight:600}
.ok{color:#8e8e93}.warn{color:#d98a00}.bad{color:#e5484d}.good{color:#2e9e4f}
.row.dark{border-color:var(--line)}
.row.dark .ico{background:var(--s2)}
.row.dark .rinfo b,.row.dark .ramt b{color:#fff}
.row.dark .warn{color:var(--amber)}.row.dark .bad{color:var(--red)}.row.dark .good{color:var(--lime)}
.row.dark .ramt b.in{color:var(--lime)}
.empty{padding:26px 0;text-align:center;color:#8e8e93;font-size:14px}

/* ---------- analytics ---------- */
.ana-top{display:grid;grid-template-columns:44px 1fr 44px;align-items:center;text-align:center;margin-bottom:4px}
.ana-top .t{font-size:19px;font-weight:700}
.rb{width:44px;height:44px;border-radius:50%;background:var(--s2);display:grid;place-items:center;color:#fff!important}
.chips{display:flex;gap:10px;overflow-x:auto;scrollbar-width:none;margin:16px 0 20px}
.chips::-webkit-scrollbar{display:none}
.chip{flex:none;padding:10px 20px;border-radius:999px;background:var(--s2);color:#fff!important;font-weight:600;font-size:15px;border:1px solid var(--line)}
.chip.on{background:var(--lime);color:var(--ink)!important;border-color:var(--lime)}
.trend{width:100%;height:auto;display:block;margin-top:10px}
.months{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;text-align:center;color:var(--mut);font-size:14px;margin-top:6px}
.months .now{color:var(--lime);font-weight:700}
.legend{display:flex;gap:18px;color:var(--mut);font-size:13px;margin-top:12px}
.legend i{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px}
.stats{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:20px 0 12px}
.stat{background:var(--s1);border:1px solid #232326;border-radius:22px;padding:16px}
.stat .sico{width:40px;height:40px;border-radius:50%;display:grid;place-items:center;color:var(--ink);margin-bottom:14px}
.sico.lime{background:var(--lime)}.sico.lav{background:var(--lav)}
.stat b{display:block;font-size:19px;font-weight:700}
.stat small{color:var(--mut);font-size:13px}
.banner{display:flex;justify-content:space-between;align-items:center;background:linear-gradient(120deg,#b7b3f5,#9f99ee);color:var(--ink)!important;border-radius:20px;padding:16px 18px;margin-bottom:22px}
.banner b{display:block;font-size:22px;font-weight:800}
.banner small{font-size:13px;font-weight:500;opacity:.75}
.metrics{display:none;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:20px}
.metrics .stat b{font-size:26px}

/* ---------- optimizer ---------- */
.verdict{border-radius:22px;padding:18px 20px;margin:4px 0 16px}
.verdict b{display:block;font-size:20px;font-weight:800;margin-bottom:4px}
.verdict small{display:block;font-size:14px;font-weight:500;line-height:1.45;opacity:.85}
.verdict.ok{background:linear-gradient(120deg,#bff55c,#a6e43f);color:var(--ink)}
.verdict.cut{background:linear-gradient(120deg,#c4c0f8,#a9a4ee);color:var(--ink)}
.verdict.bad{background:#2a1618;border:1px solid #5a2a2e;color:#fff}
.hint{color:var(--mut);font-size:13px;line-height:1.5;margin:4px 0 14px}
.hint a{color:var(--lime)!important}
.stats.four{margin-top:6px}

/* ---------- navigation ---------- */
.nav{--nb:#fff;--nf:#8e8e93;--na:#0f3d24;position:fixed;left:0;right:0;bottom:0;z-index:999;display:flex;justify-content:space-around;align-items:flex-end;background:var(--nb);padding:12px 8px calc(12px + env(safe-area-inset-bottom));border-radius:22px 22px 0 0;box-shadow:0 -8px 30px rgba(0,0,0,.35)}
.nav.dark{--nb:#151517;--na:#b6f24a}
.nav-i{display:flex;flex-direction:column;align-items:center;gap:4px;color:var(--nf)!important;font-size:12px;font-weight:600;min-width:62px;position:relative}
.nav-i.active{color:var(--na)!important}
.nav-i.active::before{content:"";position:absolute;top:-12px;left:22%;right:22%;height:3px;border-radius:2px;background:var(--na)}
.fab{width:62px;height:62px;border-radius:50%;background:var(--lime);color:var(--ink)!important;display:grid;place-items:center;margin-top:-38px;box-shadow:0 10px 26px rgba(182,242,74,.4);flex:none}

/* ---------- native widgets (forms, tabs, buttons) ---------- */
.page-title{font-size:26px;font-weight:800;letter-spacing:-.4px;margin:4px 0 16px;color:#fff}
.stTextInput input,.stNumberInput input,.stDateInput input{background:transparent!important;color:#fff!important}
[data-baseweb="select"]>div,[data-baseweb="input"],[data-baseweb="base-input"]{background:var(--s2)!important;border-radius:14px!important;border-color:var(--line)!important}
.stTabs [role="tablist"]{gap:8px;border:0!important;box-shadow:none!important}
.stTabs [role="tab"]{background:var(--s2)!important;border-radius:999px!important;padding:8px 18px!important;height:auto!important;border:0!important}
.stTabs [role="tab"] p{color:#fff!important;margin:0}
.stTabs [role="tab"][aria-selected="true"]{background:var(--lime)!important}
.stTabs [role="tab"][aria-selected="true"] p{color:var(--ink)!important;font-weight:700}
.stTabs [data-baseweb="tab-highlight"],.stTabs [data-baseweb="tab-border"],.stTabs .react-aria-SelectionIndicator{display:none!important}
.stButton>button,.stFormSubmitButton>button,.stDownloadButton>button{background:var(--lime)!important;color:var(--ink)!important;border:0!important;border-radius:999px!important;font-weight:700!important;padding:.55rem 1.5rem!important}
.stButton>button p,.stFormSubmitButton>button p,.stDownloadButton>button p{color:var(--ink)!important}
.stButton>button:disabled{opacity:.35}
[data-testid="stForm"]{background:var(--s1);border:1px solid #232326!important;border-radius:22px;padding:18px}
[data-testid="stMetric"]{background:var(--s1);border:1px solid #232326;border-radius:20px;padding:14px 16px}
[data-testid="stAlert"]{border-radius:16px}

/* ---------- laptop / desktop ---------- */
@media (min-width:960px){
.block-container{max-width:1380px!important;padding:2rem 3rem 3rem 8.5rem!important}
.nav,.nav.dark{--nb:#121214;--nf:#8e8e93;--na:#b6f24a;top:0;bottom:0;right:auto;width:88px;flex-direction:column;justify-content:flex-start;align-items:center;gap:8px;padding:28px 0;border-radius:0 28px 28px 0;box-shadow:none;border-right:1px solid #1f1f22}
.nav-i{min-width:0;width:70px;font-size:11px;padding:10px 0;border-radius:16px}
.nav-i.active{background:rgba(182,242,74,.1)}
.nav-i.active::before{display:none}
.fab{order:-1;margin:0 0 20px;width:54px;height:54px}
.big{font-size:64px}
.home-grid{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:36px;align-items:start}
.cards{margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;overflow:visible}
.card{flex:none}
.sheet{border-radius:28px;margin:0;padding:22px 26px 14px}
.sheet .grab{display:none}
.metrics{display:grid}
.ana-grid{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:40px;align-items:start}
.stats{margin-top:6px}
.trend{max-height:380px}
}
"""