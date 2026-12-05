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
const c=document.getElementById('c'),x=c.getContext('2d');c.width=document.body.clientWidth||600;c.height=window.innerHeight||480;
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


LABELS = r"""
<style>
html,body{margin:0;height:100%;background:linear-gradient(#fbe0ea,#eab5cc);overflow:hidden;font-family:system-ui,sans-serif}
#str{position:absolute;left:2%;right:2%;top:70px;height:5px;background:#8a5a44;border-radius:3px;box-shadow:0 3px 6px rgba(0,0,0,.25)}
.t{position:absolute;top:73px;width:62px;height:98px;margin-left:-31px;transform-origin:50% 0;cursor:pointer;animation:sw 2.6s ease-in-out infinite;user-select:none;filter:drop-shadow(0 6px 5px rgba(0,0,0,.3))}
.t b{position:absolute;left:0;right:0;top:14px;bottom:0;display:grid;place-items:end center;padding-bottom:14px;font-size:34px;font-weight:400;clip-path:polygon(22% 0,78% 0,100% 16%,100% 100%,0 100%,0 16%)}
.t b:before{content:"";position:absolute;top:10px;left:50%;width:10px;height:10px;margin-left:-5px;border-radius:50%;background:#eab5cc}
.t:after{content:"";position:absolute;left:50%;top:0;width:2px;height:26px;background:#8a5a44}
.bear b{background:#a0673f}.rab b{background:#f8f8fb}
@keyframes sw{50%{transform:rotate(7deg)}}
.fall{animation:dr .9s ease-in forwards !important}
@keyframes dr{to{transform:translateY(520px) rotate(90deg);opacity:0}}
#h{position:absolute;bottom:14px;width:100%;text-align:center;color:#7a3050;font-size:15px}
</style>
<div id="str"></div><div id="h">Tik op de labels om ze los te maken (<span id="n">0</span>/8)</div>
__CARD__
<script>
const N=8;let gone=0;
for(let i=0;i<N;i++){const t=document.createElement('div');t.className='t '+(i%2?'rab':'bear');t.style.left=(9+i*11.7)+'%';t.style.animationDelay=(-Math.random()*2.5)+'s';
 t.innerHTML='<b>'+(i%2?'🐰':'🐻')+'</b>';
 t.addEventListener('pointerdown',()=>{if(t.classList.contains('fall'))return;t.classList.add('fall');document.getElementById('n').textContent=++gone;if(gone==N)setTimeout(reveal,900)});
 document.body.appendChild(t)}
</script>
"""

STICKERS = r"""
<style>
html,body{margin:0;height:100%;background:#fff3e0;overflow:hidden;font-family:system-ui,sans-serif}
#pl{position:absolute;left:50%;top:62%;width:min(94%,620px);height:60px;transform:translateX(-50%);background:#fff;border-radius:50%;box-shadow:0 14px 26px rgba(0,0,0,.25),inset 0 -6px 0 #e8e0d2}
#tp{position:absolute;left:50%;top:50%;width:min(76%,480px);height:210px;transform:translate(-50%,-62%);cursor:pointer;touch-action:manipulation}
.l{position:absolute;left:0;right:0}
.g{top:0;height:96px;background:linear-gradient(#ffc7e0,#f48fb8);border-radius:24px 24px 8px 8px;box-shadow:inset 0 9px 0 rgba(255,255,255,.4)}
.p1{top:88px;height:34px;background:linear-gradient(#e6b062,#cf8f40);border-radius:5px}
.c{top:118px;height:40px;background:#ffe9a0;border-radius:0 0 22px 22px/0 0 12px 12px}
.p2{top:152px;height:44px;background:linear-gradient(#dba44f,#b9772c);border-radius:5px 5px 20px 20px}
#tag{position:absolute;left:14px;top:12px;background:#e4002b;color:#fff;font:800 14px system-ui;padding:5px 10px;border-radius:4px;transform:rotate(-4deg);box-shadow:0 3px 6px rgba(0,0,0,.3)}
.st{position:absolute;transform:translate(-50%,-50%) rotate(var(--r)) scale(1);animation:pop .35s cubic-bezier(.3,1.8,.5,1);pointer-events:none;
 filter:drop-shadow(2px 0 0 #fff) drop-shadow(-2px 0 0 #fff) drop-shadow(0 2px 0 #fff) drop-shadow(0 -2px 0 #fff) drop-shadow(0 3px 4px rgba(0,0,0,.3))}
@keyframes pop{from{transform:translate(-50%,-50%) rotate(var(--r)) scale(0)}}
#h{position:absolute;bottom:16px;width:100%;text-align:center;color:#8a3a50;font-size:15px;pointer-events:none}
</style>
<div id="tag">tompouce</div><div id="pl"></div>
<div id="tp"><div class="l p2"></div><div class="l c"></div><div class="l p1"></div><div class="l g"></div></div>
<div id="h">Tik op de tompouce om stickers te plakken (<span id="n">0</span>/12)</div>
__CARD__
<script>
const tp=document.getElementById('tp'),N=12;let n=0;
tp.addEventListener('pointerdown',e=>{if(n>=N)return;const r=tp.getBoundingClientRect();const d=document.createElement('div');d.className='st';
 d.textContent='🐈‍⬛';d.style.left=(e.clientX-r.left)+'px';d.style.top=(e.clientY-r.top)+'px';d.style.fontSize=(34+Math.random()*26)+'px';d.style.setProperty('--r',(Math.random()*60-30)+'deg');
 tp.appendChild(d);document.getElementById('n').textContent=++n;if(n==N)setTimeout(reveal,800)});
</script>
"""

PUZZLE = r"""
<style>
html,body{margin:0;height:100%;background:radial-gradient(circle at 50% 20%,#1f5a3a,#0b2216);overflow:hidden;font-family:Georgia,serif;color:#fff;text-align:center}
#in{padding-top:34px}
#sl{display:flex;gap:8px;justify-content:center;margin:22px 8px}
.s{width:clamp(30px,9vw,52px);height:clamp(40px,11vw,62px);border-bottom:4px solid #ffd66b;font-size:clamp(24px,7vw,40px);color:#ffd66b;display:grid;place-items:center}
#tl{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin:26px 12px}
.k{width:clamp(38px,10vw,56px);height:clamp(38px,10vw,56px);border-radius:12px;background:#fff8ec;color:#3b0a14;font:800 clamp(20px,6vw,30px) Georgia,serif;display:grid;place-items:center;cursor:pointer;box-shadow:0 5px 0 #b8801a;user-select:none}
.k.bad{animation:sk .4s;background:#ff8a8a}.k.used{visibility:hidden}
@keyframes sk{25%{transform:translateX(-7px)}75%{transform:translateX(7px)}}
#msg{height:24px;color:#ffd66b}
</style>
<div id="in"><div>🧩 Welk woord is dit?</div><div id="sl"></div><div id="msg"></div><div id="tl"></div></div>
__CARD__
<script>
const W='EFTELING';let pos=0;const sl=document.getElementById('sl'),tl=document.getElementById('tl'),msg=document.getElementById('msg');
for(const c of W){const d=document.createElement('div');d.className='s';sl.appendChild(d)}
let L=[...W];do{L.sort(()=>Math.random()-.5)}while(L.join('')==W);
L.forEach(c=>{const k=document.createElement('div');k.className='k';k.textContent=c;
 k.addEventListener('pointerdown',()=>{if(k.classList.contains('used'))return;
  if(c==W[pos]){sl.children[pos].textContent=c;k.classList.add('used');pos++;msg.textContent='';if(pos==W.length){msg.textContent='✨ Gevonden!';setTimeout(reveal,1000)}}
  else{k.classList.remove('bad');void k.offsetWidth;k.classList.add('bad');msg.textContent='Nog niet helemaal…'}});
 tl.appendChild(k)});
</script>
"""
