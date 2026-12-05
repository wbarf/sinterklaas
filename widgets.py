"""HTML-animaties voor de cadeaus. __CARD__ wordt vervangen door de popup met foto en tekst; reveal() toont hem."""

FLASH = r"""
<style>
html,body{margin:0;height:100%;background:#05060a;font-family:system-ui,sans-serif;overflow:hidden}
#s{position:relative;width:100%;height:100%;touch-action:none;cursor:none}
.e{position:absolute;font-size:34px}
#o{position:absolute;inset:0;background:radial-gradient(circle 100px at var(--x,-300px) var(--y,-300px),transparent 0,transparent 50%,rgba(5,6,10,.985) 100%);transition:opacity .8s}
#h{position:absolute;bottom:12px;width:100%;text-align:center;color:#6b7390;font-size:14px;transition:opacity .6s}
</style>
<div id="s">
  <div class="e" style="left:50%;top:12%">🦘</div><div class="e" style="left:6%;bottom:16%">🐨</div><div class="e" style="right:6%;top:50%">⭐</div>
  <div class="e" id="it">🔦</div>
  <div id="o"></div><div id="h">Beweeg door het donker…</div>
</div>
__CARD__
<script>
const s=document.getElementById('s'),o=document.getElementById('o'),h=document.getElementById('h'),it=document.getElementById('it');
const tx=Math.random()<.5?.1+Math.random()*.15:.75+Math.random()*.15, ty=.15+Math.random()*.6;
it.style.left=(tx*100)+'%';it.style.top=(ty*100)+'%';let found=false;
function mv(e){const r=s.getBoundingClientRect(),px=e.clientX-r.left,py=e.clientY-r.top;
 o.style.setProperty('--x',px+'px');o.style.setProperty('--y',py+'px');h.style.opacity=0;
 if(!found&&Math.hypot(px-tx*r.width,py-ty*r.height)<45){found=true;o.style.opacity=0;setTimeout(reveal,500)}}
s.addEventListener('pointermove',mv);s.addEventListener('pointerdown',mv);
</script>
"""

GRASS = r"""
<style>
html,body{margin:0;background:#4a301c;overflow:hidden;font-family:system-ui,sans-serif}
canvas{display:block;touch-action:none;cursor:crosshair}
#h{position:absolute;top:10px;width:100%;text-align:center;color:#d8c3a5;font-size:14px;pointer-events:none;transition:opacity .6s}
</style>
<canvas id="c"></canvas><div id="h">Strijk over de grond om het gras te laten groeien</div>
__CARD__
<script>
const c=document.getElementById('c'),x=c.getContext('2d');c.width=document.body.clientWidth||600;c.height=480;
const g=x.createLinearGradient(0,0,0,c.height);g.addColorStop(0,'#6b4a2f');g.addColorStop(1,'#4a301c');x.fillStyle=g;x.fillRect(0,0,c.width,c.height);
const cols=Math.ceil(c.width/30),rows=Math.ceil(c.height/30),seen=new Set(),G=['#2e8b2e','#3fa34d','#58b947','#2a7a35','#6cc24a'];let shown=false;
function blade(px,py){x.strokeStyle=G[Math.random()*5|0];x.lineWidth=1.6+Math.random()*1.4;x.beginPath();x.moveTo(px,py);
 x.quadraticCurveTo(px+(Math.random()-.5)*10,py-10,px+(Math.random()-.5)*14,py-14-Math.random()*16);x.stroke()}
function paint(e){const r=c.getBoundingClientRect(),px=e.clientX-r.left,py=e.clientY-r.top;document.getElementById('h').style.opacity=0;
 for(let i=0;i<40;i++){const a=Math.random()*6.28,d=Math.random()*38;blade(px+Math.cos(a)*d,py+Math.sin(a)*d+10)}
 for(let dx=-1;dx<=1;dx++)for(let dy=-1;dy<=1;dy++){const cx=Math.floor(px/30)+dx,cy=Math.floor(py/30)+dy;if(cx>=0&&cy>=0&&cx<cols&&cy<rows)seen.add(cx+','+cy)}
 if(!shown&&seen.size>cols*rows*.6){shown=true;setTimeout(reveal,500)}}
c.addEventListener('pointermove',paint);c.addEventListener('pointerdown',paint);
</script>
"""

AGENTS = r"""
<style>
html,body{margin:0;height:100%;background:#0d1117;overflow:hidden}
#t{box-sizing:border-box;height:100%;padding:14px 16px;color:#7ee787;font:13px/1.55 ui-monospace,Menlo,Consolas,monospace;white-space:pre-wrap;overflow:hidden}
.c{color:#c9d1d9}.y{color:#ffd66b}.p{color:#d2a8ff}.b{color:#79c0ff}.r{color:#ff7b72}.g{color:#7ee787}
#tok{position:absolute;right:12px;top:8px;color:#8b949e;font:12px ui-monospace,monospace}
</style>
<div id="tok">tokens: 0</div><div id="t"></div>
__CARD__
<script>
const t=document.getElementById('t'),tk=document.getElementById('tok'),sleep=ms=>new Promise(r=>setTimeout(r,ms));let tokens=0;
function add(s,cls){const sp=document.createElement('span');sp.className=cls||'';sp.textContent=s+"\n";t.appendChild(sp);t.scrollTop=t.scrollHeight;tokens+=Math.floor(Math.random()*900+100);tk.textContent='tokens: '+tokens.toLocaleString('nl-NL')}
async function type(s,cls,d){const sp=document.createElement('span');sp.className=cls||'';t.appendChild(sp);for(const ch of s){sp.textContent+=ch;await sleep(d)}sp.textContent+="\n"}
async function bar(label,ms){const sp=document.createElement('span');sp.className='y';t.appendChild(sp);
 for(let i=0;i<=20;i++){sp.textContent='   '+label+' ['+'█'.repeat(i)+'░'.repeat(20-i)+'] '+(i*5)+'%';await sleep(ms/20)}sp.textContent+="\n"}
async function agent(name,cls,lines){add('['+name+'] gestart',cls);await sleep(300);for(const l of lines){add('  '+l,'c');await sleep(450)}}
(async()=>{
 await sleep(400);await type('> zoek een cadeautje voor Bart','c',55);await sleep(500);
 add('orchestrator: 5 agents gestart (model: sint-ultra-4.5, temp 0.7)','y');await sleep(600);
 await agent('planner-agent','p',['profiel laden: Bart de Graaff, Accenture, AI-implementatie, ex-Jeep-rijder','zoekstrategie opgesteld: 3 stappen, 14 subtaken']);
 await agent('research-agent','b',['14.203 verlanglijstjes gescand','trefwoord gevonden: "vibe coding" (match 99,2%)','tuin in Amerika gemist? (ja, waarschijnlijk)']);
 await agent('shop-agent','g',['87 boeken vergeleken','prijs/kwaliteit: ✔  levertijd: ✔  verzending naar Australië: 🤔']);
 await bar('npm install cadeau-engine',1400);
 add('  + def vind_cadeau(persoon): return boek','g');add('  - cadeau = None  # TODO','r');await sleep(700);
 await agent('review-agent','p',['reviewing PR #482: 3 comments, 0 blockers','unit tests: 128 passed, 0 failed','"LGTM 🚀"']);
 add('[deploy-agent] deploying to Accenture AI Implementation…','y');await bar('deploy',1800);await sleep(300);
 add('✅ 1 cadeau gevonden (zekerheid 100%)','g');await sleep(800);reveal();
})();
</script>
"""

PLATE = r"""
<style>
html,body{margin:0;height:100%;background:#1b1b24;font-family:Georgia,serif;overflow:hidden}
body{display:flex;align-items:center;justify-content:center}
.p{position:relative;width:min(88vw,460px);aspect-ratio:2/1;border-radius:16px;border:6px solid #cfc79a;background:linear-gradient(#f6bf78,#e8833a 55%,#6b3f33);
 box-shadow:0 20px 50px rgba(0,0,0,.6);overflow:hidden;text-align:center;color:#2f3b32;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:3% 0 2%;box-sizing:border-box}
.top{font-size:clamp(26px,8vw,44px);font-weight:900;letter-spacing:2px;line-height:1}
.nsw{font-size:clamp(9px,2.4vw,12px);letter-spacing:2px;font-family:system-ui;font-weight:700}
.row{display:flex;gap:2%}
.L{font-family:Impact,'Arial Black',sans-serif;font-size:clamp(60px,22vw,110px);line-height:1;opacity:0;transform:translateY(-200px);animation:drop .7s cubic-bezier(.3,1.5,.5,1) forwards}
.L:nth-child(1){animation-delay:.5s}.L:nth-child(2){animation-delay:1.1s}.L:nth-child(3){animation-delay:1.7s}
@keyframes drop{to{opacity:1;transform:none}}
.bot{font-size:clamp(10px,3vw,16px);font-weight:800;letter-spacing:2px;font-family:system-ui}
.tag{position:absolute;top:8%;background:#e7dfae;font:800 clamp(11px,3vw,15px)/1 system-ui;padding:4px 7px;border-radius:3px}.l{left:4%}.r{right:4%}
.shine{position:absolute;inset:0;background:linear-gradient(105deg,transparent 40%,rgba(255,255,255,.45) 50%,transparent 60%);transform:translateX(-120%);animation:sh 1.2s 2.4s forwards}
@keyframes sh{to{transform:translateX(120%)}}
</style>
<div class="p"><div class="tag l">DEC</div><div class="tag r">26</div>
 <div><div class="top">SYDNEY</div><div class="nsw">NEW SOUTH WALES</div></div>
 <div class="row"><span class="L">B</span><span class="L">D</span><span class="L">G</span></div>
 <div class="bot">THE HARBOUR CITY</div><div class="shine"></div></div>
__CARD__
<script>setTimeout(reveal,3700)</script>
"""
