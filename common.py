import base64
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
       font-family:Georgia,serif; font-size:1.35rem; line-height:1.7; text-align:center; box-shadow:0 12px 40px rgba(0,0,0,.5);}
div.stButton > button {background:linear-gradient(#ffe38f,#f0b429); border:0; border-radius:999px;
       padding:.7rem 1.6rem; box-shadow:0 5px 0 #b8801a, 0 10px 22px rgba(0,0,0,.4);}
div.stButton > button p {color:#3b0a14 !important; font-weight:700; font-size:1.2rem;}
/* ingepakte pakjes */
[class*="st-key-wrap_"] button, [class*="st-key-lock_"] button {height:150px; border-radius:14px; box-shadow:0 10px 24px rgba(0,0,0,.5);
  background:linear-gradient(90deg,transparent 43%,var(--r,#ffd66b) 43% 57%,transparent 57%),
             linear-gradient(0deg,transparent 43%,var(--r,#ffd66b) 43% 57%,transparent 57%),
             linear-gradient(135deg,var(--c1,#e63946),var(--c2,#a4161a));}
[class*="st-key-wrap_"] button p, [class*="st-key-lock_"] button p {font-size:2.4rem !important;}
[class*="st-key-wrap_flash"] button {--c1:#e63946;--c2:#a4161a;}
[class*="st-key-wrap_grass"] button {--c1:#2ec4b6;--c2:#16756c;}
[class*="st-key-wrap_book"] button {--c1:#5b8def;--c2:#2a4ba0;}
[class*="st-key-wrap_plate"] button {--c1:#ff9f1c;--c2:#c46a00;}
[class*="st-key-lock_"] button {--c1:#8a8a8a;--c2:#4d4d4d;--r:#b9b9b9; opacity:.7;}
[class*="_c1"] button {animation:shk .5s;}
[class*="_c2"] button {animation:shk2 .7s;}
@keyframes shk {20%{transform:rotate(-6deg)}40%{transform:rotate(6deg)}60%{transform:rotate(-4deg)}80%{transform:rotate(4deg)}}
@keyframes shk2 {10%{transform:rotate(-12deg) scale(1.04)}30%{transform:rotate(12deg) scale(1.04)}50%{transform:rotate(-9deg)}70%{transform:rotate(9deg)}90%{transform:rotate(-4deg)}}
/* geopende dozen */
[class*="st-key-open_"] button {height:150px; margin-top:26px; border-radius:6px 6px 14px 14px; position:relative; overflow:visible;
  background:linear-gradient(#2a0408 0 24%,#a4161a 24%); box-shadow:0 10px 24px rgba(0,0,0,.5);}
[class*="st-key-open_"] button::before {content:""; position:absolute; left:-3%; top:-30px; width:56%; height:26px; border-radius:6px;
  background:#ff5a66; transform:rotate(-16deg); transform-origin:left bottom;}
[class*="st-key-open_"] button p {font-size:3rem !important; margin-top:-40px;}
/* strooigoed */
.fall {position:fixed; top:-40px; z-index:0; pointer-events:none; opacity:.85; animation:fall linear infinite;}
@keyframes fall {to {transform:translateY(112vh) rotate(360deg);}}
</style>
"""

CARD_CSS = """
<style>
#card{position:absolute;left:50%;top:50%;transform:translate(-50%,-46%) scale(.8);opacity:0;pointer-events:none;
 transition:all .6s cubic-bezier(.3,1.5,.5,1);width:min(88%,430px);background:#fff8ec;color:#3b0a14;border:4px solid #ffd66b;
 border-radius:20px;padding:14px;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,.7);font-family:system-ui,sans-serif;z-index:9}
#card.on{opacity:1;transform:translate(-50%,-50%) scale(1);pointer-events:auto}
#card .pic{position:relative;background:#fff;border-radius:12px;height:200px;display:grid;place-items:center;overflow:hidden}
#card img{max-width:100%;max-height:200px;object-fit:contain}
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
    path = os.path.join(BASE, rel or "")
    if not rel or not os.path.exists(path):
        return None
    mime = "image/png" if path.lower().endswith(".png") else "image/jpeg"
    with open(path, "rb") as f:
        return f"data:{mime};base64," + base64.b64encode(f.read()).decode()


def _card(g):
    uri = _data_uri(g.get("image"))
    img = f'<img src="{uri}">' if uri else f'<div class="big">{g["emoji"]}</div>'
    badge = f'<div class="badge">{g["badge"]}</div>' if g.get("badge") else ""
    return f'<div id="card"><div class="pic">{img}{badge}</div><h2>{g["title"]}</h2><p>{g["text"]}</p></div>'


@st.dialog("🎁 Je cadeau", width="large")
def show_gift(g):
    st.markdown(f"**{g['instruction']}**")
    components.html(CARD_CSS + g["widget"].replace("__CARD__", _card(g)), height=g.get("h", 480))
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
