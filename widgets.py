"""HTML-animaties voor de cadeaus. __CARD__ wordt vervangen door de popup met foto en tekst; reveal() toont hem."""

FLASH = r"""
<style>
html,body{margin:0;height:100%;background:#232842;overflow:hidden;font-family:system-ui,sans-serif}
#s{position:relative;width:100%;height:100%;touch-action:none;cursor:none;
 background:radial-gradient(circle at 20% 30%,#2e3556,transparent 40%),radial-gradient(circle at 80% 70%,#2e3556,transparent 40%),#232842}
.e{position:absolute;font-size:34px}
#o{position:absolute;inset:0;background:radial-gradient(circle 115px at var(--x,-400px) var(--y,-400px),transparent 0,transparent 45%,rgba(3,4,8,1) 100%);transition:opacity .8s}
#cur{position:absolute;width:24px;height:24px;border:3px solid #fff;border-radius:50%;box-shadow:0 0 18px 8px rgba(255,240,170,.85),inset 0 0 8px rgba(255,240,170,.8);
 transform:translate(-50%,-50%);pointer-events:none;display:none;transition:opacity .6s}
#h{position:absolute;bottom:12px;width:100%;text-align:center;color:#9aa3c7;font-size:14px;transition:opacity .6s}
</style>
<div id="s">
  <div class="e" style="left:50%;top:12%">🦘</div><div class="e" style="left:6%;bottom:16%">🐨</div><div class="e" style="right:6%;top:50%">⭐</div>
  <div class="e" id="it">🔦</div>
  <div id="o"></div><div id="cur"></div><div id="h">Beweeg door het donker…</div>
</div>
__CARD__
<script>
const s=document.getElementById('s'),o=document.getElementById('o'),h=document.getElementById('h'),it=document.getElementById('it'),cur=document.getElementById('cur');
const tx=Math.random()<.5?.1+Math.random()*.15:.75+Math.random()*.15, ty=.15+Math.random()*.6;
it.style.left=(tx*100)+'%';it.style.top=(ty*100)+'%';let found=false;
function mv(e){const r=s.getBoundingClientRect(),px=e.clientX-r.left,py=e.clientY-r.top;
 o.style.setProperty('--x',px+'px');o.style.setProperty('--y',py+'px');cur.style.display='block';cur.style.left=px+'px';cur.style.top=py+'px';h.style.opacity=0;
 if(!found&&Math.hypot(px-tx*r.width,py-ty*r.height)<55){found=true;o.style.opacity=0;cur.style.opacity=0;setTimeout(reveal,500)}}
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
<style>html,body{margin:0;height:100%;background:radial-gradient(circle at 50% 40%,#4a3560,#101018);overflow:hidden}</style>
__CARD__
<script>setTimeout(reveal,400)</script>
"""
