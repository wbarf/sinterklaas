import os
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Sinterklaas 🎁", page_icon="🎅", layout="centered")

# ============ HIER AANPASSEN ============
VIDEO = "sint.mp4"  # filmpje in dezelfde map als app.py

POEM_BART = """Hier komt het gedicht voor Bart.
(Dat schrijven we straks samen.)"""

SIGN_OFF = "Fijne Sinterklaas, Bart! 🎅"
# ========================================

st.markdown(
    """
<style>
header, footer, #MainMenu {visibility:hidden;}
.stApp {background: radial-gradient(circle at 50% 0%, #8a1226 0%, #2b0610 75%); color:#fff;}
.block-container {padding-top:2rem; max-width:760px;}
.title {font-size:clamp(2rem,7vw,3.2rem); font-weight:800; color:#ffd66b; text-align:center;
        text-shadow:0 4px 18px rgba(0,0,0,.5); margin:0 0 .6rem;}
.sub {text-align:center; font-size:1.15rem; margin-bottom:1rem; color:#fff;}
.poem {background:#fff8ec; color:#3b0a14; border:4px solid #ffd66b; border-radius:22px;
       padding:28px 24px; font-family:Georgia,serif; font-size:1.35rem; line-height:1.7;
       text-align:center; box-shadow:0 12px 40px rgba(0,0,0,.5);}
div.stButton > button {background:linear-gradient(#ffe38f,#f0b429); border:0; border-radius:999px;
       padding:.7rem 1.6rem; box-shadow:0 5px 0 #b8801a, 0 10px 22px rgba(0,0,0,.4);}
div.stButton > button p {color:#3b0a14 !important; font-weight:700; font-size:1.2rem;}
div.stButton > button:hover {transform:scale(1.03);}
[class*="st-key-gift_"] button {height:120px; border-radius:22px; box-shadow:0 6px 0 #b8801a, 0 12px 26px rgba(0,0,0,.45);}
[class*="st-key-gift_"] button p {font-size:1.6rem;}
</style>
""",
    unsafe_allow_html=True,
)

# ---------------- cadeau-animaties (HTML in een iframe) ----------------

FLASH = r"""
<style>
html,body{margin:0;height:100%;background:#05060a;font-family:system-ui,sans-serif;overflow:hidden}
#s{position:relative;width:100%;height:100%;touch-action:none;cursor:none}
.t{position:absolute;left:0;right:0;top:36%;text-align:center;color:#ffd66b;padding:0 16px}
.t b{font-size:32px;display:block;margin-bottom:6px}
.t span{font-size:19px;color:#fff}
.e{position:absolute;font-size:34px}
#o{position:absolute;inset:0;background:radial-gradient(circle 100px at var(--x,-300px) var(--y,-300px),transparent 0,transparent 50%,rgba(5,6,10,.985) 100%)}
#h{position:absolute;bottom:12px;width:100%;text-align:center;color:#6b7390;font-size:14px;transition:opacity .6s}
</style>
<div id="s">
  <div class="e" style="left:12%;top:14%">🦘</div>
  <div class="e" style="right:10%;top:22%">🐨</div>
  <div class="e" style="left:18%;bottom:18%">⭐</div>
  <div class="e" style="right:16%;bottom:14%">🎁</div>
  <div class="t"><b>🔦 Zaklampen</b><span>Twee stuks. Je weet maar nooit.</span></div>
  <div id="o"></div>
  <div id="h">Beweeg met je muis of vinger: het is donker…</div>
</div>
<script>
const s=document.getElementById('s'),o=document.getElementById('o'),h=document.getElementById('h');
function mv(e){const r=s.getBoundingClientRect();o.style.setProperty('--x',(e.clientX-r.left)+'px');o.style.setProperty('--y',(e.clientY-r.top)+'px');h.style.opacity=0}
s.addEventListener('pointermove',mv);s.addEventListener('pointerdown',mv);
</script>
"""

GRASS = r"""
<style>
html,body{margin:0;background:#4a301c;font-family:system-ui,sans-serif;overflow:hidden}
canvas{display:block;touch-action:none;cursor:crosshair}
#r{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);opacity:0;transition:opacity 1s;text-align:center;
 color:#fff;background:rgba(0,0,0,.55);padding:18px 24px;border-radius:16px;pointer-events:none;width:80%}
#r b{font-size:28px;display:block;margin-bottom:6px}
#h{position:absolute;top:10px;width:100%;text-align:center;color:#d8c3a5;font-size:14px;pointer-events:none;transition:opacity .6s}
</style>
<canvas id="c"></canvas>
<div id="h">Strijk over de grond om je gazon terug te laten groeien</div>
<div id="r"><b>🌱 Een stukje tuin</b>Voor als je je gazon mist. Zes stukjes gras om je eigen mini-tuin mee te bouwen.</div>
<script>
const c=document.getElementById('c'),x=c.getContext('2d');
c.width=document.body.clientWidth||600;c.height=380;
const g=x.createLinearGradient(0,0,0,c.height);g.addColorStop(0,'#6b4a2f');g.addColorStop(1,'#4a301c');
x.fillStyle=g;x.fillRect(0,0,c.width,c.height);
const cols=Math.ceil(c.width/30),rows=Math.ceil(c.height/30),seen=new Set();let shown=false;
const G=['#2e8b2e','#3fa34d','#58b947','#2a7a35','#6cc24a'];
function blade(px,py){x.strokeStyle=G[Math.random()*5|0];x.lineWidth=1.6+Math.random()*1.4;x.beginPath();x.moveTo(px,py);
 x.quadraticCurveTo(px+(Math.random()-.5)*10,py-10,px+(Math.random()-.5)*14,py-14-Math.random()*16);x.stroke()}
function paint(e){const r=c.getBoundingClientRect(),px=e.clientX-r.left,py=e.clientY-r.top;
 document.getElementById('h').style.opacity=0;
 for(let i=0;i<40;i++){const a=Math.random()*6.28,d=Math.random()*38;blade(px+Math.cos(a)*d,py+Math.sin(a)*d+10)}
 for(let dx=-1;dx<=1;dx++)for(let dy=-1;dy<=1;dy++){const cx=Math.floor(px/30)+dx,cy=Math.floor(py/30)+dy;
  if(cx>=0&&cy>=0&&cx<cols&&cy<rows)seen.add(cx+','+cy)}
 if(!shown&&seen.size>cols*rows*.6){shown=true;document.getElementById('r').style.opacity=1}}
c.addEventListener('pointermove',paint);c.addEventListener('pointerdown',paint);
</script>
"""

TERMINAL = r"""
<style>
body{margin:0;background:#0d1117;color:#7ee787;font:15px/1.7 ui-monospace,Menlo,Consolas,monospace;padding:18px;box-sizing:border-box}
#t{white-space:pre-wrap}.c{color:#c9d1d9}
#bar{height:8px;background:#222;border-radius:4px;margin:8px 0;overflow:hidden;display:none}
#bar i{display:block;height:100%;width:0;background:#7ee787;transition:width 2.2s linear}
#r{display:none;margin-top:14px;padding:14px;border:2px solid #ffd66b;border-radius:12px;color:#fff;font:600 21px system-ui;text-align:center}
#r small{display:block;font-weight:400;font-size:15px;margin-top:4px;color:#ffd66b}
</style>
<div id="t"></div><div id="bar"><i></i></div>
<div id="r">📘 Vibe Code Income Machine<small>Veel leesplezier, Bart!</small></div>
<script>
const t=document.getElementById('t'),sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function type(s,cls,d){const sp=document.createElement('span');sp.className=cls||'';t.appendChild(sp);
 for(const ch of s){sp.textContent+=ch;await sleep(d||30)}t.appendChild(document.createTextNode("\n"))}
(async()=>{
 await sleep(500);
 await type('> maak een cadeau-app voor Bart','c',55);await sleep(600);
 for(const l of ['✔ Cadeaus verzameld','✔ Kenteken ontworpen','✔ Gazon uitgerold','✔ Zaklampen opgeladen']){await type(l,'',18);await sleep(350)}
 await type('Deploying to Accenture AI Implementation…','c',25);
 const b=document.getElementById('bar');b.style.display='block';await sleep(50);b.firstChild.style.width='100%';await sleep(2400);
 await type('✅ Live!','',40);await sleep(400);document.getElementById('r').style.display='block';
})();
</script>
"""

PLATE = r"""
<style>
html,body{margin:0;height:100%;background:#1b1b24;font-family:Georgia,'Times New Roman',serif}
body{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px}
.p{position:relative;width:min(92vw,500px);aspect-ratio:2/1;border-radius:16px;border:6px solid #cfc79a;
 background:linear-gradient(#f6bf78,#e8833a 55%,#6b3f33);box-shadow:0 20px 50px rgba(0,0,0,.6);overflow:hidden;
 text-align:center;color:#2f3b32;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:3% 0 2%;box-sizing:border-box}
.top{font-size:clamp(26px,8vw,46px);font-weight:900;letter-spacing:2px;line-height:1}
.nsw{font-size:clamp(9px,2.4vw,13px);letter-spacing:2px;font-family:system-ui;font-weight:700}
.row{display:flex;gap:2%}
.L{font-family:Impact,'Arial Black',sans-serif;font-size:clamp(60px,22vw,118px);line-height:1;color:#2f3b32;
 text-shadow:2px 2px 0 rgba(255,255,255,.35),-1px -1px 0 rgba(0,0,0,.4);opacity:0;transform:translateY(-160px);animation:drop .7s cubic-bezier(.3,1.5,.5,1) forwards}
.L:nth-child(1){animation-delay:.5s}.L:nth-child(2){animation-delay:1.1s}.L:nth-child(3){animation-delay:1.7s}
@keyframes drop{to{opacity:1;transform:none}}
.bot{font-size:clamp(11px,3vw,17px);font-weight:800;letter-spacing:2px;font-family:system-ui}
.tag{position:absolute;top:8%;background:#e7dfae;color:#2f3b32;font:800 clamp(11px,3vw,16px)/1 system-ui;padding:4px 7px;border-radius:3px}
.tag.l{left:4%}.tag.r{right:4%}
.shine{position:absolute;inset:0;background:linear-gradient(105deg,transparent 40%,rgba(255,255,255,.45) 50%,transparent 60%);
 transform:translateX(-120%);animation:sh 1.4s 2.5s forwards}
@keyframes sh{to{transform:translateX(120%)}}
.cap{color:#fff;text-align:center;font-family:system-ui;opacity:0;animation:fi 1s 2.6s forwards;padding:0 12px}
.cap b{font-size:22px;display:block;color:#ffd66b}
@keyframes fi{to{opacity:1}}
</style>
<div class="p">
 <div class="tag l">DEC</div><div class="tag r">26</div>
 <div><div class="top">SYDNEY</div><div class="nsw">NEW SOUTH WALES</div></div>
 <div class="row"><span class="L">B</span><span class="L">D</span><span class="L">G</span></div>
 <div class="bot">THE HARBOUR CITY</div>
 <div class="shine"></div>
</div>
<div class="cap"><b>Je eigen kenteken: BDG 🚙</b>Voor wie de Amerikaanse nummerborden mist.</div>
"""

GIFTS = {
    "flash": {"html": FLASH, "h": 380},
    "grass": {"html": GRASS, "h": 380},
    "book": {"html": TERMINAL, "h": 430},
    "plate": {"html": PLATE, "h": 400},
}

# ---------------- state ----------------
ss = st.session_state
ss.setdefault("stage", "video")
ss.setdefault("opened", set())


def go(stage):
    ss.stage = stage


@st.dialog("🎁 Je cadeau", width="large")
def show_gift(key):
    components.html(GIFTS[key]["html"], height=GIFTS[key]["h"])


# ---------------- schermen ----------------
if ss.stage == "video":
    st.markdown('<div class="title">🎅 Een boodschap van Sinterklaas</div>', unsafe_allow_html=True)
    if os.path.exists(VIDEO):
        st.video(VIDEO)
    else:
        st.warning(f"Zet je filmpje als '{VIDEO}' in dezelfde map als app.py.")
    st.button("Verder", on_click=go, args=("pick",), key="to_pick")

elif ss.stage == "pick":
    st.snow()
    st.markdown('<div class="title">Voor wie is het?</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub">Kies je naam.</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    c1.button("Bart", on_click=go, args=("bart_poem",), use_container_width=True, key="pick_bart")
    c2.button("Fennemijn", on_click=go, args=("fennemijn",), use_container_width=True, key="pick_fen")

elif ss.stage == "bart_poem":
    st.markdown('<div class="title">Hoi Bart! 🎄</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="poem">{POEM_BART.replace(chr(10), "<br>")}</div>', unsafe_allow_html=True)
    st.write("")
    st.button("Naar de cadeaus", on_click=go, args=("bart_gifts",), key="to_gifts")

elif ss.stage == "bart_gifts":
    st.markdown('<div class="title">Open je cadeaus</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub">Klik op een cadeau.</div>', unsafe_allow_html=True)
    cols = st.columns(2)
    for i, key in enumerate(GIFTS):
        done = key in ss.opened
        label = ("✅ " if done else "🎁 ") + f"Cadeau {i + 1}"
        if cols[i % 2].button(label, key=f"gift_{key}", use_container_width=True):
            ss.opened.add(key)
            show_gift(key)
    if len(ss.opened) == len(GIFTS):
        st.write("")
        st.button("Alles open!", on_click=go, args=("bart_end",), key="to_end")

elif ss.stage == "bart_end":
    st.balloons()
    st.markdown(f'<div class="title">{SIGN_OFF}</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub">Liefs van ons.</div>', unsafe_allow_html=True)
    st.button("Opnieuw bekijken", on_click=go, args=("bart_gifts",), key="again")

elif ss.stage == "fennemijn":
    st.markdown('<div class="title">Hoi Fennemijn! 🎄</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub">Jouw cadeaus komen eraan…</div>', unsafe_allow_html=True)
    st.button("Terug", on_click=go, args=("pick",), key="back_pick")
