CSS = """
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
:root{--bg:#07110d;--s1:#0f1a15;--s2:#16241e;--line:#213129;--lime:#b6f24a;--lav:#b7b3f5;
--mut:#8fa399;--red:#ff6b6b;--amber:#ffb84d;--ink:#0d0d0d;}
html,body,.stApp,.stApp *{font-family:'Plus Jakarta Sans',system-ui,-apple-system,'Segoe UI',sans-serif;}
#MainMenu,footer,header[data-testid="stHeader"],[data-testid="stToolbar"],[data-testid="stDecoration"]{display:none!important;}
.stApp{background:radial-gradient(120% 55% at 50% 0%,#11291f 0%,#07110d 60%);color:#fff;}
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
.pill .pi{width:36px;height:36px;border-radius:50%;background:#1d2e26;display:grid;place-items:center}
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
.card.dark{background:linear-gradient(135deg,#1f3a2e,#0d1a14);color:#fff}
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
.stat{background:var(--s1);border:1px solid #1b2a23;border-radius:22px;padding:16px}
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
.nav.dark{--nb:#0e1914;--na:#b6f24a}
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
[data-testid="stForm"]{background:var(--s1);border:1px solid #1b2a23!important;border-radius:22px;padding:18px}
[data-testid="stMetric"]{background:var(--s1);border:1px solid #1b2a23;border-radius:20px;padding:14px 16px}
[data-testid="stAlert"]{border-radius:16px}

/* ---------- laptop / desktop ---------- */
/* ---------- welcome / onboarding ---------- */
.stApp:has(.wl){background:radial-gradient(120% 70% at 50% 0%,#17604a 0%,#0c3326 48%,#06170f 100%)!important}
.stApp:has(.wl) .block-container{max-width:520px!important;padding:1.3rem 1.4rem 1.6rem!important}
.wl{min-height:calc(100dvh - 3rem);display:flex;flex-direction:column;color:#fff}
.wl-top{display:flex;align-items:center;gap:14px;font-size:13px;font-weight:600;color:#cfe3d8}
.wl-bars{flex:1;display:flex;gap:6px}
.wl-bars i{flex:1;height:3px;border-radius:2px;background:rgba(255,255,255,.22)}
.wl-bars i.on{background:var(--lime)}
.wl-skip{color:#cfe3d8!important;font-size:14px;font-weight:600}
.wl-h{font-size:46px;line-height:1.04;font-weight:800;letter-spacing:-1.5px;margin:40px 0 14px;color:#fff}
.wl-h span{color:#c5f58a}
.wl-p{color:#bcd3c6;font-size:17px;line-height:1.5;max-width:340px}
.wl-art{flex:1;display:grid;place-items:center;margin:8px 0 14px;min-height:250px}
.wl-btn{display:flex;align-items:center;justify-content:center;gap:10px;background:#f4f1ea;color:#0c3326!important;border-radius:999px;padding:18px;font-weight:700;font-size:18px;box-shadow:0 10px 30px rgba(0,0,0,.3)}

/* ---------- premium polish: depth + motion ---------- */
.card{box-shadow:0 22px 44px -22px rgba(0,0,0,.75),inset 0 1px 0 rgba(255,255,255,.18)}
.card.dark{box-shadow:0 22px 44px -22px rgba(0,0,0,.75),inset 0 1px 0 rgba(255,255,255,.07)}
.stat{background:linear-gradient(180deg,#112019,#0c1712);box-shadow:inset 0 1px 0 rgba(255,255,255,.05)}
.pill,.chip,.rb,.bell{box-shadow:inset 0 1px 0 rgba(255,255,255,.06)}
.nav.dark{background:rgba(14,25,20,.82);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border-top:1px solid rgba(255,255,255,.05)}
.verdict,.banner{box-shadow:0 18px 36px -20px rgba(0,0,0,.7)}
@keyframes rise{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-7px)}}
.top,.lbl,.big,.actions,.page-title,.ana-top,.verdict,.stats,.hint,.home-grid>div,.ana-grid>div,.metrics{animation:rise .6s cubic-bezier(.2,.7,.2,1) both}
.big{animation-delay:.05s}.actions{animation-delay:.1s}
.home-grid>div:nth-child(1),.ana-grid>div:nth-child(1){animation-delay:.14s}
.home-grid>div:nth-child(2),.ana-grid>div:nth-child(2){animation-delay:.22s}
.pill,.chip,.rb,.wl-btn,.card,.gs-r{transition:transform .18s ease,background .18s ease,box-shadow .18s ease}
.pill:active,.chip:active,.rb:active,.wl-btn:active,.gs-r:active{transform:scale(.96)}
@media (hover:hover){.pill:hover,.chip:hover,.rb:hover{background:#1f372c}.card:hover{transform:translateY(-3px)}.wl-btn:hover{transform:translateY(-2px)}}

/* ---------- getting started (home) ---------- */
.gs{background:linear-gradient(180deg,#112019,#0c1712);border:1px solid var(--line);border-radius:22px;padding:16px 18px;margin-top:16px}
.gs-h{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}
.gs-h b{font-size:16px}.gs-h span{color:var(--lime);font-weight:700;font-size:14px}
.gs-bar{height:5px;border-radius:3px;background:#1d2e26;overflow:hidden;margin-bottom:8px}
.gs-bar i{display:block;height:100%;border-radius:3px;background:linear-gradient(90deg,#8fe03d,var(--lime))}
.gs-r{display:flex;align-items:center;gap:12px;padding:10px 0;color:#fff!important;font-size:15px;font-weight:600}
.gs-c{width:24px;height:24px;border-radius:50%;border:2px solid #355043;display:grid;place-items:center;font-size:13px;flex:none;color:transparent}
.gs-r.done{color:var(--mut)!important;text-decoration:line-through}
.gs-r.done .gs-c{background:var(--lime);border-color:var(--lime);color:var(--ink);font-weight:800}
.gs-r .go{margin-left:auto;color:var(--mut)}

/* ---------- welcome: product previews + splash ---------- */
.wl-splash{position:fixed;inset:0;z-index:2000;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;background:radial-gradient(120% 70% at 50% 0%,#17604a 0%,#0c3326 48%,#06170f 100%);animation:splashOut .5s ease 1.4s forwards}
@keyframes splashOut{to{opacity:0;visibility:hidden}}
@keyframes pop{from{opacity:0;transform:scale(.7)}to{opacity:1;transform:none}}
.wl-logo{animation:pop .7s cubic-bezier(.2,.9,.3,1.2) both;filter:drop-shadow(0 16px 30px rgba(182,242,74,.35))}
.wl-name{font-size:22px;font-weight:800;letter-spacing:-.4px;animation:pop .7s .15s both}
.wl>.wl-top,.wl>.wl-text,.wl>.wl-art,.wl>.wl-cta{animation:rise .65s cubic-bezier(.2,.7,.2,1) both}
.wl>.wl-art{animation-delay:.12s}.wl>.wl-cta{animation-delay:.2s}
.wl.first>.wl-top,.wl.first>.wl-text{animation-delay:1.35s}.wl.first>.wl-art{animation-delay:1.5s}.wl.first>.wl-cta{animation-delay:1.6s}
.wl-trust{display:flex;align-items:center;justify-content:center;gap:7px;color:#9fb9aa;font-size:13px;margin-top:14px}
.pv{position:relative;isolation:isolate;width:100%;max-width:340px;display:flex;flex-direction:column;gap:12px;padding:6px 0}
.pv::before{content:"";position:absolute;inset:-36px -24px;z-index:-1;background:radial-gradient(closest-side,rgba(182,242,74,.2),transparent 70%)}
.pv>*{animation:bob 6.5s ease-in-out infinite}
.pv>*:nth-child(2){animation-delay:-2.2s}.pv>*:nth-child(3){animation-delay:-4.3s}.pv>*:nth-child(4){animation-delay:-1s}
.pv>.off{margin-left:22px}
.pv-card{border-radius:24px;padding:18px 20px;color:var(--ink);box-shadow:0 26px 50px -22px rgba(0,0,0,.75),inset 0 1px 0 rgba(255,255,255,.3)}
.pv-card.lime{background:linear-gradient(135deg,#bff55c,#a6e43f)}
.pv-card.lav{background:linear-gradient(135deg,#c4c0f8,#a9a4ee)}
.pv-cap{font-size:11.5px;font-weight:800;letter-spacing:1.5px;opacity:.65}
.pv-big{font-size:34px;font-weight:800;letter-spacing:-1px;margin:4px 0 2px}
.pv-card small{font-size:13px;font-weight:600;opacity:.7}
.pv-chip{display:inline-block;margin-top:10px;background:var(--ink);color:#fff;border-radius:999px;padding:8px 16px;font-weight:700;font-size:13px}
.pv-glass{display:flex;align-items:center;gap:12px;padding:13px 16px;border-radius:20px;background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.15);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);color:#fff;box-shadow:0 18px 36px -20px rgba(0,0,0,.8)}
.pv-glass b{display:block;font-size:15px;font-weight:700}
.pv-glass small{display:block;color:#b9d0c2;font-size:12.5px;margin-top:1px}
.pv-glass .amt{margin-left:auto;font-weight:800;font-size:15px;white-space:nowrap}
.pv-glass .amt.cut{color:#ff8f8f}.pv-glass .amt.keep{color:var(--lime)}
.pv-ico{width:40px;height:40px;border-radius:50%;background:rgba(255,255,255,.12);display:grid;place-items:center;font-size:19px;flex:none}
.pv-glass.dim{opacity:.7}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.wl-splash{display:none}}

@media (min-width:960px){
.block-container{max-width:1380px!important;padding:2rem 3rem 3rem 8.5rem!important}
.nav,.nav.dark{--nb:#0b1511;--nf:#8e8e93;--na:#b6f24a;top:0;bottom:0;right:auto;width:88px;flex-direction:column;justify-content:flex-start;align-items:center;gap:8px;padding:28px 0;border-radius:0 28px 28px 0;box-shadow:none;border-right:1px solid #18261f}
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
.stApp:has(.wl) .block-container{max-width:1040px!important;padding:2.4rem 3rem 2.4rem!important}
.wl{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:auto 1fr auto;column-gap:56px;min-height:calc(100dvh - 4.8rem)}
.wl-top{grid-column:1/-1}
.wl-text{grid-column:1;grid-row:2;align-self:center}
.wl-art{grid-column:2;grid-row:2/4;margin:0}
.pv{max-width:400px}
.wl-cta{grid-column:1;grid-row:3;max-width:360px}
.wl-h{font-size:64px;margin-top:0}
}

/* ---------- login / signup ---------- */
.top-r{display:flex;gap:10px;align-items:center}
.bell.out{background:var(--s2)}
.stApp:has(.au){background:radial-gradient(120% 70% at 50% 0%,#17604a 0%,#0c3326 48%,#06170f 100%)!important}
.stApp:has(.au) .block-container{max-width:460px!important;padding:1.4rem 1.4rem 2rem!important}
.au-brand{display:flex;align-items:center;gap:10px;font-weight:800;font-size:17px;letter-spacing:-.2px;color:#fff;margin-bottom:22px}
.au-brand svg{width:36px;height:36px;filter:drop-shadow(0 6px 14px rgba(182,242,74,.3))}
.au.from-up .au-brand,.au-seg.from-up,.au-hd.from-up,.au-trust.from-up,.au-demo.from-up{animation:rise .6s cubic-bezier(.2,.7,.2,1) both}
.au-seg{position:relative;display:grid;grid-template-columns:1fr 1fr;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.08);border-radius:16px;padding:4px;margin-bottom:26px}
.au-seg i{position:absolute;top:4px;bottom:4px;left:4px;width:calc(50% - 4px);border-radius:12px;background:var(--lime);box-shadow:0 6px 18px rgba(182,242,74,.3)}
.au-seg.signup i{left:50%}
.au-seg.signup.from-r i{animation:auPillR .5s cubic-bezier(.3,.9,.3,1)}
.au-seg.login.from-l i{animation:auPillL .5s cubic-bezier(.3,.9,.3,1)}
.au-seg a{position:relative;z-index:1;text-align:center;padding:12px 0;font-weight:700;font-size:15px;color:#a9c0b4!important;transition:color .25s ease}
.au-seg a.on{color:#0c2a1e!important}
.au-steps{display:flex;align-items:center;gap:14px;color:#cfe3d8;font-size:13px;font-weight:600;margin-bottom:10px}
.au-bars{flex:1;display:flex;gap:6px}
.au-bars i{flex:1;height:4px;border-radius:2px;background:rgba(255,255,255,.2)}
.au-bars i.on{background:var(--lime)}
.au-hd{margin:2px 0 22px}
.au-h1{font-size:30px;line-height:1.1;font-weight:800;letter-spacing:-.8px;color:#fff}
.au-p{margin-top:8px;color:#a9c0b4;font-size:16px;line-height:1.45}
.au-note{color:#8fa399;font-size:13px;margin:-4px 0 4px}

/* form */
.stApp:has(.au) [data-testid="stForm"]{background:transparent!important;border:0!important;padding:0!important}
.stApp:has(.au) [data-testid="stForm"] [data-testid="stVerticalBlock"]{gap:16px}
.stApp:has(.au) .stTextInput label p{font-size:13px!important;font-weight:700!important;color:#cfe3d8!important;letter-spacing:.2px}
.stApp:has(.au) [data-baseweb="input"],.stApp:has(.au) [data-baseweb="base-input"]{background:rgba(6,23,15,.55)!important;border:1.5px solid rgba(255,255,255,.14)!important;border-radius:14px!important;min-height:56px;transition:border-color .2s ease,box-shadow .25s ease}
.stApp:has(.au) [data-baseweb="input"]:focus-within{border-color:var(--lime)!important;box-shadow:0 0 0 4px rgba(182,242,74,.16)}
.stApp:has(.au) .stTextInput input{color:#fff!important;font-size:16px!important;height:56px;padding-left:48px!important;background-repeat:no-repeat!important;background-position:16px center!important;background-size:20px!important}
.stApp:has(.au) .stTextInput input[aria-label="Email"]{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='20' height='20' viewBox='0 0 24 24' fill='none' stroke='%238fa399' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='3' y='5' width='18' height='14' rx='3'/%3E%3Cpath d='m4 8 8 6 8-6'/%3E%3C/svg%3E")!important}
.stApp:has(.au) .stTextInput input[aria-label="Password"]{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='20' height='20' viewBox='0 0 24 24' fill='none' stroke='%238fa399' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='4' y='10' width='16' height='11' rx='3'/%3E%3Cpath d='M8 10V7a4 4 0 0 1 8 0v3'/%3E%3C/svg%3E")!important}
.stApp:has(.au) .stTextInput input[aria-label="Your name"]{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='20' height='20' viewBox='0 0 24 24' fill='none' stroke='%238fa399' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='8' r='4'/%3E%3Cpath d='M4 21c0-4 4-6 8-6s8 2 8 6'/%3E%3C/svg%3E")!important}
.stApp:has(.au) .stTextInput input::placeholder{color:#6f8a7c!important;opacity:1}
.stApp:has(.au) .stTextInput button{color:#8fa399!important;overflow:hidden;width:38px;max-width:38px}
[data-testid="InputInstructions"]{display:none!important}
.stApp:has(.au) .stFormSubmitButton>button{width:100%;height:56px;margin-top:4px;border-radius:14px!important;font-size:17px!important;background:var(--lime)!important;box-shadow:0 10px 28px rgba(182,242,74,.22);transition:transform .18s ease,box-shadow .25s ease,filter .2s ease}
.stApp:has(.au) .stFormSubmitButton>button:active{transform:scale(.98)}
@media (hover:hover){.stApp:has(.au) .stFormSubmitButton>button:hover{transform:translateY(-2px);box-shadow:0 14px 34px rgba(182,242,74,.34);filter:brightness(1.04)}}
.stApp:has(.au) [data-testid="stElementContainer"]:has([data-testid="stFormSubmitButton"]),.stApp:has(.au) [data-testid="stElementContainer"]:has([data-testid="stFormSubmitButton"]) div,.stApp:has(.au) [data-testid="stFormSubmitButton"],.stApp:has(.au) [data-testid="stFormSubmitButton"]>button{width:100%!important}
.stApp:has(.au) [data-testid="stBaseButton-tertiary"]{background:transparent!important;border:0!important;color:#cfe3d8!important;padding:4px 0!important;min-height:0;margin-bottom:8px}
.stApp:has(.au) [data-testid="stBaseButton-tertiary"] p{color:#cfe3d8!important;font-weight:600}
.au-err{margin:14px 0 0;padding:13px 16px;border-radius:14px;background:rgba(255,92,92,.14);border:1px solid rgba(255,92,92,.4);color:#ffc2c2;font-size:14px;font-weight:600;animation:auShake .5s cubic-bezier(.36,.07,.19,.97) both}
.au-trust{display:flex;align-items:center;justify-content:center;gap:8px;color:#8fa399;font-size:13px;margin-top:18px;text-align:center}
.au-or{display:flex;align-items:center;gap:12px;color:#7d9287;font-size:13px;margin:22px 0 16px}
.au-or::before,.au-or::after{content:"";flex:1;height:1px;background:rgba(255,255,255,.12)}
.au-demo{display:block;text-align:center;padding:16px;border-radius:14px;border:1.5px solid rgba(255,255,255,.2);color:#fff!important;font-weight:700;font-size:16px;transition:background .2s ease,border-color .2s ease,transform .18s ease}
@media (hover:hover){.au-demo:hover{background:rgba(255,255,255,.07);border-color:var(--lime);transform:translateY(-2px)}}
.au-demo:active{transform:scale(.98)}

/* login <-> signup: slide */
.au.from-r .au-brand,.au-hd.from-r,.au-trust.from-r,.au-demo.from-r,.stApp:has(.au.from-r) [data-testid="stForm"],.stApp:has(.au.from-r) .au-steps{animation:auInR .55s cubic-bezier(.2,.8,.2,1) both}
.au.from-l .au-brand,.au-hd.from-l,.au-trust.from-l,.au-demo.from-l,.stApp:has(.au.from-l) [data-testid="stForm"],.stApp:has(.au.from-l) .au-steps{animation:auInL .55s cubic-bezier(.2,.8,.2,1) both}
.au.from-r .au-brand,.au.from-l .au-brand{animation:none}
.stApp:has(.au.from-up) [data-testid="stForm"]{animation:rise .65s cubic-bezier(.2,.7,.2,1) .08s both}
.stApp:has(.au) [data-testid="stForm"]{animation-delay:.06s}

/* success screen */
.au-ok{position:fixed;inset:0;z-index:3000;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;background:radial-gradient(100% 60% at 50% 35%,#17604a 0%,#0c3326 50%,#06170f 100%);animation:auFade .35s ease both}
.au-tick{animation:pop .6s cubic-bezier(.2,.9,.3,1.2) both;filter:drop-shadow(0 14px 30px rgba(182,242,74,.4))}
.au-tick .c{stroke:var(--lime);stroke-width:2.6;stroke-dasharray:145;stroke-dashoffset:145;animation:auDraw .7s ease .15s forwards}
.au-tick .t{stroke:#fff;stroke-width:3.4;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:40;stroke-dashoffset:40;animation:auDraw .45s ease .7s forwards}
.au-ok-h{font-size:30px;font-weight:800;letter-spacing:-.6px;color:#fff;margin-top:14px;animation:rise .6s ease .6s both;text-align:center;padding:0 20px}
.au-ok-p{color:#bcd3c6;font-size:16px;animation:rise .6s ease .75s both}

@keyframes auInR{from{opacity:0;transform:translateX(56px)}to{opacity:1;transform:none}}
@keyframes auInL{from{opacity:0;transform:translateX(-56px)}to{opacity:1;transform:none}}
@keyframes auPillR{from{left:4px}to{left:50%}}
@keyframes auPillL{from{left:50%}to{left:4px}}
@keyframes auShake{10%,90%{transform:translateX(-2px)}20%,80%{transform:translateX(4px)}30%,50%,70%{transform:translateX(-7px)}40%,60%{transform:translateX(7px)}}
@keyframes auDraw{to{stroke-dashoffset:0}}
@keyframes auFade{from{opacity:0}to{opacity:1}}
@media (min-width:960px){.stApp:has(.au) .block-container{margin-top:5vh;padding:2.2rem 2.4rem 2.4rem!important;background:rgba(6,23,15,.45);border:1px solid rgba(255,255,255,.08);border-radius:28px;backdrop-filter:blur(8px);box-shadow:0 30px 80px rgba(0,0,0,.35)}}

/* ---------- side menu (drawer) ---------- */
.drw{position:relative;height:0;margin-bottom:-1rem;z-index:1100}
.drw-chk{position:absolute;opacity:0;pointer-events:none;width:1px;height:1px}
.drw-btn{position:absolute;right:0;top:4px;width:46px;height:46px;border-radius:50%;display:grid;place-items:center;cursor:pointer;background:linear-gradient(135deg,#dcff95,#b6f24a);color:#0c2a1e;font-weight:800;font-size:19px;box-shadow:0 8px 20px rgba(182,242,74,.25);transition:transform .18s ease}
.drw-btn:active{transform:scale(.94)}
.drw-scrim{display:none;position:fixed;inset:0;z-index:2000;background:rgba(0,0,0,.62);backdrop-filter:blur(3px);cursor:pointer}
.drw-chk:checked~.drw-scrim{display:block;animation:auFade .25s ease both}
.drw-chk:focus-visible~.drw-btn{outline:2px solid #fff;outline-offset:3px}
.drw-panel{display:none;position:fixed;top:0;right:0;bottom:0;z-index:2001;width:min(86vw,340px);overflow-y:auto;flex-direction:column;gap:2px;padding:26px 14px 22px;background:linear-gradient(180deg,#10201a 0%,#0a1510 100%);border-left:1px solid var(--line);box-shadow:-20px 0 60px rgba(0,0,0,.5);animation:drwIn .34s cubic-bezier(.2,.8,.2,1) both}
.drw-chk:checked~.drw-panel{display:flex}
.drw-user{display:flex;align-items:center;gap:14px;padding:4px 6px 18px;border-bottom:1px solid var(--line);margin-bottom:6px}
.drw-av{width:54px;height:54px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(135deg,#dcff95,#b6f24a);color:#0c2a1e;font-weight:800;font-size:22px;flex:none}
.drw-name{font-weight:800;font-size:18px;color:#fff;line-height:1.2}
.drw-mail{font-size:13px;color:var(--mut);margin-top:3px;word-break:break-all}
.drw-demo{margin:8px 4px 4px;padding:12px 14px;border-radius:14px;background:rgba(183,179,245,.12);border:1px solid rgba(183,179,245,.3);color:#d7d4ff;font-size:13px;line-height:1.45}
.drw-demo b{display:block;color:#fff;margin-bottom:2px}
.drw-sec{font-size:11px;font-weight:800;letter-spacing:1.4px;text-transform:uppercase;color:#6f8a7c;padding:12px 8px 4px}
.drw-i{display:flex;align-items:center;gap:14px;padding:6px 8px;border-radius:14px;color:#dfece5!important;font-weight:600;font-size:16px;transition:background .18s ease}
.drw-i b{display:grid;place-items:center;width:40px;height:40px;border-radius:12px;background:rgba(255,255,255,.06);flex:none;color:#cfe3d8}
.drw-i span{flex:1}
.drw-i em{font-style:normal;font-size:12px;font-weight:800;min-width:22px;height:22px;display:grid;place-items:center;border-radius:11px;background:#ff5c5c;color:#fff;padding:0 6px}
.drw-i.on{background:rgba(182,242,74,.12)}
.drw-i.on b{background:var(--lime);color:#0c2a1e}
@media (hover:hover){.drw-i:hover{background:rgba(255,255,255,.07)}}
.drw-i:active{background:rgba(255,255,255,.1)}
.drw-i.out{margin-top:auto;color:#ff9c9c!important}
.drw-i.out b{background:rgba(255,92,92,.14);color:#ff9c9c}
.drw-panel .drw-sec+.drw-i{margin-top:0}
.top,.ana-top,.page-title{padding-right:58px}
.drw-panel .drw-i:nth-of-type(n){animation:drwRow .4s ease both}
@keyframes drwIn{from{transform:translateX(100%)}to{transform:none}}
@keyframes drwRow{from{opacity:0;transform:translateX(18px)}to{opacity:1;transform:none}}

/* profile + about */
.pf-card{display:flex;flex-direction:column;align-items:center;text-align:center;padding:24px 16px;border-radius:24px;background:var(--s1);border:1px solid var(--line);margin-bottom:14px}
.pf-av{width:84px;height:84px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(135deg,#dcff95,#b6f24a);color:#0c2a1e;font-weight:800;font-size:36px;box-shadow:0 12px 30px rgba(182,242,74,.25)}
.pf-name{font-size:22px;font-weight:800;margin-top:12px;color:#fff}
.pf-mail{color:var(--mut);font-size:14px;margin-top:3px;word-break:break-all}
.pf-since{color:#6f8a7c;font-size:12px;margin-top:8px}
.metrics.on{display:grid;margin-top:0;margin-bottom:8px}
.pf-h{font-weight:800;font-size:18px;color:#fff;margin:22px 0 10px}
.pf-out{display:block;text-align:center;margin-top:26px;padding:15px;border-radius:14px;border:1.5px solid rgba(255,92,92,.4);color:#ff9c9c!important;font-weight:700}
.abt{background:var(--s1);border:1px solid var(--line);border-radius:22px;padding:18px 18px 8px;margin-bottom:12px}
.abt h3{font-size:17px;font-weight:800;color:#fff;margin:0 0 8px}
.abt p,.abt li{color:#a9c0b4;font-size:15px;line-height:1.55}
.abt ol{padding-left:20px;margin:0 0 10px}
.nav{z-index:1000}
"""
