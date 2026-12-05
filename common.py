import base64
import glob
import os
import random

import streamlit as st
import streamlit.components.v1 as components

BASE = os.path.dirname(os.path.abspath(__file__))

STYLE = """
<style>
header, footer, #MainMenu {visibility:hidden;}
.stApp {background: radial-gradient(circle at 50% 0%, #8a1226 0%, #2b0610 75%);}
.block-container {padding-top:2rem; max-width:760px;}
.title {font-size:clamp(2rem,7vw,3.2rem); font-weight:800; color:#ffd66b; text-align:center;
        text-shadow:0 4px 18px rgba(0,0,0,.5); margin:0 0 .6rem;}
.sub {text-align:center; font-size:1.15rem; margin-bottom:1rem; color:#fff;}
.hint {text-align:center; font-size:.9rem; color:#f3d9b1; margin:6px 0 14px;}
.poem {background:#fff8ec; color:#3b0a14; border:4px solid #ffd66b; border-radius:22px; padding:28px 24px;
       font-family:Georgia,serif; font-size:clamp(1.05rem,3.4vw,1.25rem); line-height:1.7; text-align:center; box-shadow:0 12px 40px rgba(0,0,0,.5);}
.poem p {margin:0 0 1.1em; color:#3b0a14;}
.poem p:last-child {margin-bottom:0; font-style:italic;}
div.stButton > button {background:linear-gradient(#ffe38f,#f0b429); border:0; border-radius:999px;
       padding:.7rem 1.6rem; box-shadow:0 5px 0 #b8801a, 0 10px 22px rgba(0,0,0,.4);}
div.stButton > button p {color:#3b0a14 !important; font-weight:700; font-size:1.2rem;}
/* pakjes */
div[class*="st-key-wrap_"] .stButton, div[class*="st-key-lock_"] .stButton, div[class*="st-key-open_"] .stButton {display:flex; justify-content:center;}
div[class*="st-key-wrap_"] .stButton > button, div[class*="st-key-lock_"] .stButton > button {
  width:190px !important; height:150px !important; border:0 !important; padding:0 !important; border-radius:12px !important;
  background:linear-gradient(90deg,transparent 42%,var(--r,#ffd66b) 42% 58%,transparent 58%),
             linear-gradient(0deg,transparent 42%,var(--r,#ffd66b) 42% 58%,transparent 58%),
             linear-gradient(135deg,var(--c1,#e63946),var(--c2,#a4161a)) !important;
  box-shadow:0 12px 24px rgba(0,0,0,.55), inset 0 -10px 0 rgba(0,0,0,.22) !important;}
div[class*="st-key-wrap_"] .stButton > button:hover {transform:translateY(-4px) rotate(-1.5deg);}
div[class*="st-key-wrap_"] .stButton > button p, div[class*="st-key-lock_"] .stButton > button p {font-size:2.6rem !important; margin:0 !important;}
div[class*="st-key-wrap_flash"] .stButton > button {--c1:#e63946;--c2:#a4161a;}
div[class*="st-key-wrap_grass"] .stButton > button {--c1:#2ec4b6;--c2:#16756c;}
div[class*="st-key-wrap_book"] .stButton > button {--c1:#5b8def;--c2:#2a4ba0;}
div[class*="st-key-wrap_plate"] .stButton > button, div[class*="st-key-wrap_made"] .stButton > button {--c1:#ff9f1c;--c2:#c46a00;}
div[class*="st-key-wrap_labels"] .stButton > button {--c1:#f06292;--c2:#ad1457;}
div[class*="st-key-wrap_stickers"] .stButton > button {--c1:#ab47bc;--c2:#6a1b9a;}
div[class*="st-key-wrap_puzzle"] .stButton > button {--c1:#26a69a;--c2:#00695c;}
div[class*="st-key-lock_"] .stButton > button {--c1:#8a8a8a;--c2:#4d4d4d;--r:#b9b9b9; opacity:.75;}
div[class*="_c1"] .stButton > button {animation:shk .5s;}
div[class*="_c2"] .stButton > button {animation:shk2 .7s;}
@keyframes shk {20%{transform:rotate(-6deg)}40%{transform:rotate(6deg)}60%{transform:rotate(-4deg)}80%{transform:rotate(4deg)}}
@keyframes shk2 {10%{transform:rotate(-12deg) scale(1.04)}30%{transform:rotate(12deg) scale(1.04)}50%{transform:rotate(-9deg)}70%{transform:rotate(9deg)}90%{transform:rotate(-4deg)}}
/* geopende dozen */
div[class*="st-key-open_"] .stButton > button {isolation:isolate; width:190px !important; height:130px !important; margin-top:52px; border:0 !important; position:relative; overflow:visible !important;
  border-radius:4px 4px 12px 12px !important; background:linear-gradient(#3a050c 0 22%,#b3202c 22%) !important; box-shadow:0 12px 24px rgba(0,0,0,.55) !important;}
div[class*="st-key-open_"] .stButton > button::before {content:""; position:absolute; z-index:-1; left:-4px; top:-26px; width:calc(100% + 8px); height:30px; border-radius:6px;
  background:linear-gradient(90deg,#e8404e 44%,#ffd66b 44% 56%,#e8404e 56%); transform-origin:left bottom; transform:rotate(-10deg); box-shadow:0 4px 10px rgba(0,0,0,.45);}
div[class*="st-key-open_"] .stButton > button p {font-size:3.4rem !important; margin:-46px 0 0 !important;}
/* grote eindknop */
div[class*="st-key-to_end"] .stButton > button {width:100% !important; height:96px !important; border-radius:20px !important; animation:puls 1.4s ease-in-out infinite;}
div[class*="st-key-to_end"] .stButton > button p {font-size:1.9rem !important;}
@keyframes puls {50%{transform:scale(1.04)}}
/* cadeaubon + NEE */
.bon{display:flex;align-items:stretch;background:#fff8ec;color:#3b0a14;border:4px dashed #e0a526;border-radius:18px;box-shadow:0 12px 34px rgba(0,0,0,.5);overflow:hidden;margin:6px 0}
.bon .l{background:#e0a526;font-size:3.2rem;display:grid;place-items:center;padding:0 18px}
.bon .m{flex:1;padding:16px 18px;text-align:center}
.bon .m b{display:block;font-size:2rem;letter-spacing:3px;font-family:Georgia,serif}
.bon .m span{display:block;font-size:1.05rem}
.bon .m small{display:block;margin-top:6px;color:#7a4a50}
.bon.shake{animation:shk2 .7s}
.nee{font-size:clamp(2.4rem,10vw,5rem);font-weight:900;color:#ff5252;text-align:center;line-height:1.05;margin:26px 0 6px;
 text-shadow:0 5px 0 #7a0f1f,0 12px 28px rgba(0,0,0,.6);animation:slam .55s cubic-bezier(.2,2,.4,1) .25s both}
@keyframes slam{from{transform:scale(4) rotate(-12deg);opacity:0}}
div[class*="st-key-claim"] .stButton > button {height:80px !important; animation:puls 1.4s ease-in-out infinite;}
div[class*="st-key-claim"] .stButton > button p {font-size:1.9rem !important;}
/* dossier + bewijsstukken */
.dos{position:relative;background:#f1e3c3;color:#3b2a14;font-family:"Courier New",monospace;border-radius:6px;padding:20px 22px 14px;margin:8px 0 22px;
 box-shadow:0 14px 34px rgba(0,0,0,.55);border-top:14px solid #d9bf86}
.dos .dh{font-weight:800;font-size:1.15rem;margin-bottom:10px;padding-right:110px}
.dos .dl{font-size:.98rem;margin:3px 0}
.dos .dl small{color:#8a6a3a}
.stamp{position:absolute;right:16px;top:18px;border:4px solid #c1121f;color:#c1121f;font:900 1.9rem "Courier New",monospace;padding:2px 14px;border-radius:6px;
 transform:rotate(-12deg);letter-spacing:3px;animation:stamp .5s cubic-bezier(.2,2,.4,1) .4s both;opacity:.92}
@keyframes stamp{from{transform:rotate(-12deg) scale(3);opacity:0}}
.ev{margin:6px 0 4px}
.ev .tag{display:inline-block;background:#ffd93d;color:#222;font:800 .85rem "Courier New",monospace;padding:3px 10px;border-radius:3px;transform:rotate(-2deg);box-shadow:0 3px 6px rgba(0,0,0,.35)}
.evcap{color:#fff;font-size:.92rem;margin:6px 0 18px;line-height:1.35}
[data-testid="stImage"] img{border:6px solid #fff;border-radius:3px;box-shadow:0 10px 24px rgba(0,0,0,.5)}
/* popup donker */
div[role="dialog"] {background:linear-gradient(#3a0a14,#2b0610) !important;}
div[role="dialog"] h2, div[role="dialog"] p {color:#fff;}
/* strooigoed */
.fall {position:fixed; top:-40px; z-index:0; pointer-events:none; opacity:.85; animation:fall linear infinite;}
@keyframes fall {to {transform:translateY(112vh) rotate(360deg);}}
</style>
"""

CARD_CSS = """<meta charset="utf-8">
<style>
#card{position:absolute;left:50%;top:50%;transform:translate(-50%,-46%) scale(.8);opacity:0;pointer-events:none;
 transition:all .6s cubic-bezier(.3,1.5,.5,1);width:min(90%,480px);background:#fff8ec;color:#3b0a14;border:4px solid #ffd66b;
 border-radius:20px;padding:14px;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,.7);font-family:system-ui,sans-serif;z-index:9}
#card.on{opacity:1;transform:translate(-50%,-50%) scale(1);pointer-events:auto}
#card .pic{position:relative;background:#fff;border-radius:12px;height:300px;display:flex;align-items:center;justify-content:center;overflow:hidden}
#card img{width:100%;height:100%;object-fit:contain}
#card .bk{height:92%;position:relative;transform:perspective(900px) rotateY(-14deg);border-radius:2px 5px 5px 2px;
 box-shadow:5px 0 0 #f4f0e4,7px 0 0 #cfc9b6,16px 14px 26px rgba(0,0,0,.45)}
#card .bk img{height:100%;width:auto;display:block;border-radius:2px 5px 5px 2px}
#card .bk:after{content:"";position:absolute;inset:0;border-radius:inherit;background:linear-gradient(90deg,rgba(0,0,0,.4),rgba(255,255,255,.28) 3%,rgba(0,0,0,.08) 6%,transparent 12%)}
#card .big{font-size:5rem}
#card .badge{position:absolute;right:8px;top:8px;background:#e63946;color:#fff;font-weight:800;border-radius:999px;padding:4px 12px}
#card h2{margin:10px 0 4px;font-size:22px}
#card p{margin:0;font-size:15px;line-height:1.45}
</style>
<script>function reveal(){document.getElementById('card').classList.add('on')}</script>
"""


def style():
    st.markdown(STYLE, unsafe_allow_html=True)


def strooi(n=28):
    r = random.Random(7)
    items = ["🍪", "🍬", "🎊", "⭐", "🟤"]
    html = "".join(
        f'<div class="fall" style="left:{r.randint(0, 98)}%;animation-duration:{r.randint(6, 13)}s;'
        f'animation-delay:-{r.randint(0, 12)}s;font-size:{r.randint(16, 28)}px">{r.choice(items)}</div>'
        for _ in range(n)
    )
    st.markdown(html, unsafe_allow_html=True)


def go(page, **state):
    st.session_state.page = page
    st.session_state.update(state)


def _data_uri(rel):
    if not rel:
        return None
    name = os.path.basename(rel)
    cands = [os.path.join(BASE, rel), os.path.join(BASE, name)] + glob.glob(os.path.join(BASE, "**", name), recursive=True)
    for path in cands:
        if os.path.exists(path):
            with open(path, "rb") as f:
                return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()
    try:
        from photos_data import PHOTOS
        if name in PHOTOS:
            return "data:image/jpeg;base64," + PHOTOS[name]
    except ImportError:
        pass
    return None


def _card(g):
    uri = _data_uri(g.get("image"))
    tag = f'<img src="{uri}">' if uri else ""
    img = (f'<div class="bk">{tag}</div>' if g.get("book") else tag) if uri else f'<div class="big">{g["emoji"]}</div>'
    badge = f'<div class="badge">{g["badge"]}</div>' if g.get("badge") else ""
    w, ph = g.get("w", 480), g.get("pic", 300)
    return f'<div id="card" style="width:min(92%,{w}px)"><div class="pic" style="height:{ph}px">{img}{badge}</div><h2>{g["title"]}</h2><p>{g["text"]}</p></div>'


@st.dialog("🎁 Je cadeau", width="large")
def show_gift(g):
    st.markdown(f"**{g['instruction']}**")
    components.html(CARD_CSS + g["widget"].replace("__CARD__", _card(g)), height=g.get("h", 520))
    if st.button("← Terug naar de cadeaus", key="dlg_back"):
        st.rerun()


def hub(gifts, name):
    """Overzicht met ingepakte pakjes. 3x klikken om te openen; 'last' blijft grijs tot de rest open is."""
    ss = st.session_state
    opened = ss.setdefault(f"{name}_open", set())
    clicks = ss.setdefault(f"{name}_n", {})
    cols = st.columns(2)
    for i, g in enumerate(gifts):
        k = g["key"]
        with cols[i % 2]:
            if k in opened:
                if st.button(g["emoji"], key=f"open_{k}", use_container_width=True):
                    show_gift(g)
                st.markdown('<div class="hint">Open. Klik om het nog eens te bekijken.</div>', unsafe_allow_html=True)
            elif g.get("last") and len(opened) < len(gifts) - 1:
                st.button("🔒", key=f"lock_{k}", disabled=True, use_container_width=True)
                st.markdown('<div class="hint">Dit pakje komt als laatste…</div>', unsafe_allow_html=True)
            else:
                n = clicks.get(k, 0)
                if st.button("🎀", key=f"wrap_{k}_c{n}", use_container_width=True):
                    clicks[k] = n + 1
                    if clicks[k] >= 3:
                        opened.add(k)
                        show_gift(g)
                    else:
                        st.rerun()
                left = 3 - n
                st.markdown(f'<div class="hint">Klik nog {left}× om te openen</div>', unsafe_allow_html=True)
    return len(opened) == len(gifts)


def person_page(who, title, poem, gifts):
    """Eén persoonspagina: gedicht, dan de cadeaus. Elke persoon heeft een eigen status, dus de volgorde maakt niet uit."""
    ss = st.session_state
    who = who.lower()
    sk = f"{who}_stage"
    ss.setdefault(sk, "poem")
    if ss[sk] == "poem":
        st.markdown(f'<div class="title">{title}</div>', unsafe_allow_html=True)
        body = "".join(f"<p>{b.replace(chr(10), '<br>')}</p>" for b in poem.strip().split("\n\n"))
        st.markdown(f'<div class="poem">{body}</div>', unsafe_allow_html=True)
        st.write("")
        st.button("Naar de cadeaus", key=f"{who}_to_gifts", on_click=lambda: ss.update({sk: "gifts"}))
        st.button("← Terug", key=f"{who}_poem_back", on_click=go, args=("intro",), kwargs={"intro_step": "pick"})
    else:
        st.markdown('<div class="title">Open je cadeaus</div>', unsafe_allow_html=True)
        st.markdown('<div class="sub">Klik een paar keer op een pakje om het open te maken.</div>', unsafe_allow_html=True)
        all_open = hub(gifts, who)
        st.write("")
        if all_open:
            st.button("🎉 Alles open! Klik hier om verder te gaan", key="to_end", use_container_width=True,
                      on_click=go, args=("intro",), kwargs={"intro_step": "pick"})
        st.button("← Terug", key=f"{who}_gifts_back", on_click=lambda: ss.update({sk: "poem"}))
