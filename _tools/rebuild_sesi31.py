import re, os, sys

SRC = r"D:/SYSTEM-UNDER-PRESSURE/Claude outputs/SESI 31/SESI 31 - SHORT 9-16 (Membaca Design Doc Seperti Orang Dalam).html"
OUT = SRC

src = open(SRC, encoding='utf-8').read()
beats_raw = re.findall(r'(function drawBeat[0-7]\(\)[\s\S]*?)(?=function drawBeat[1-8]|\nfunction draw\(\))', src)
assert len(beats_raw) == 8, f"Expected 8 beats, got {len(beats_raw)}"
beats_js_raw = '\n\n'.join(beats_raw)
# allow t parameter
beats_js = re.sub(r'function drawBeat(\d)\(\)', r'function drawBeat\1(t)', beats_js_raw)

SHELL_START = r'''<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SESI 31 — SHORT 9:16 (Membaca Design Doc Seperti Orang Dalam)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700;800&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
  :root {
    --bg: #090D12; --panel: #0F1720; --panel-border: rgba(121,147,168,0.2);
    --mint: #6EB8A6; --amber: #D4B78A; --slate: #7993A8; --rose: #C97373;
    --text-main: #E6EDF3; --text-dim: #8B949E;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; user-select: none; }
  body { background: #000; color: var(--text-main); font-family: 'Plus Jakarta Sans', sans-serif;
    display: flex; align-items: center; justify-content: center; min-height: 100vh; overflow: hidden; }
  #wrapper { position: relative; width: 100vw; height: 100vh;
    max-width: calc(100vh * 9 / 16); max-height: calc(100vw * 16 / 9);
    aspect-ratio: 9 / 16; background: var(--bg); overflow: hidden;
    box-shadow: 0 0 50px rgba(0,0,0,0.8); }
  canvas { width: 100%; height: 100%; display: block; }
  #nav { position: absolute; bottom: 24px; left: 24px; right: 24px;
    display: flex; justify-content: space-between; align-items: center;
    z-index: 10; pointer-events: auto; }
  .btn { background: rgba(15,23,32,0.8); border: 1px solid var(--panel-border);
    color: var(--text-main); padding: 10px 18px; border-radius: 8px;
    font-family: 'JetBrains Mono', monospace; font-size: 14px; cursor: pointer;
    backdrop-filter: blur(8px); transition: all 0.2s; }
  .btn:hover { border-color: var(--amber); color: var(--amber); }
  #beat-pill { font-family: 'JetBrains Mono', monospace; font-size: 13px;
    color: var(--slate); background: rgba(15,23,32,0.6); padding: 6px 12px;
    border-radius: 20px; border: 1px solid rgba(121,147,168,0.15); }
</style>
</head>
<body>
<div id="wrapper">
  <canvas id="c" width="1080" height="1920"></canvas>
  <div id="nav">
    <button class="btn" id="prev-btn">&#9664; PREV</button>
    <div id="beat-pill">BEAT 0 / 7</div>
    <button class="btn" id="next-btn">NEXT &#9654;</button>
  </div>
</div>
<script>
const canvas = document.getElementById('c');
const ctx = canvas.getContext('2d');
const VW = 1080, VH = 1920;
let currentBeat = 0, beatTime = 0, isPlaying = true;

const BEATS = [
  { id:0, title:'15 MENIT TEMUKAN YANG PATAH', sub:'SATU DIAGRAM SATU KESEMPATAN', duration:18 },
  { id:1, title:'BACA SLO DULU', sub:'AVAILABILITY LATENCY TPS', duration:20 },
  { id:2, title:'TITIK KONVERGENSI', sub:'GATEWAY LB DB PRIMER = CHOKE POINT', duration:20 },
  { id:3, title:'CAPACITY DARI ANGKA BISNIS', sub:'PEAK TPS x RT x SAFETY', duration:22 },
  { id:4, title:'DEPENDENSI TERSEMBUNYI', sub:'TIDAK ADA DI DIAGRAM', duration:20 },
  { id:5, title:'5 CLUSTER PERTANYAAN', sub:'KAPASITAS FAILOVER OBS TEST', duration:22 },
  { id:6, title:'BLAST RADIUS', sub:'ISOLASI KEGAGALAN CELL-BASED ARCH', duration:20 },
  { id:7, title:'LEVEL 4 DIMULAI', sub:'SESI 32 PIPA LOG FLUENT BIT', duration:10 }
];

window.__BEATS = BEATS.length;
window.__setBeat = function(n){ if(n>=0&&n<BEATS.length){currentBeat=n;beatTime=0;updateNav();} };
window.__setPlaying = function(p){isPlaying=p;};
window.__setBt = function(t){beatTime=t;};
window.__step = function(dt){step(dt);};

const ICONS = {
  server:(ctx,x,y,size,color)=>{size=size||48;color=color||'#6EB8A6';
    ctx.save();ctx.translate(x-size/2,y-size/2);ctx.strokeStyle=color;ctx.fillStyle=color;
    ctx.lineWidth=3;ctx.lineCap='round';ctx.lineJoin='round';
    const s=size/48;ctx.scale(s,s);
    ctx.strokeRect(6,6,36,14);ctx.beginPath();ctx.arc(12,13,2,0,Math.PI*2);ctx.fill();ctx.strokeRect(26,11,12,4);
    ctx.strokeRect(6,26,36,14);ctx.beginPath();ctx.arc(12,33,2,0,Math.PI*2);ctx.fill();ctx.strokeRect(26,31,12,4);
    ctx.restore();},
  globe:(ctx,x,y,size,color)=>{size=size||48;color=color||'#7993A8';
    ctx.save();ctx.translate(x-size/2,y-size/2);ctx.strokeStyle=color;ctx.lineWidth=3;
    const s=size/48;ctx.scale(s,s);
    ctx.beginPath();ctx.arc(24,24,18,0,Math.PI*2);ctx.stroke();
    ctx.beginPath();ctx.ellipse(24,24,8,18,0,0,Math.PI*2);ctx.stroke();
    ctx.beginPath();ctx.moveTo(6,24);ctx.lineTo(42,24);ctx.stroke();ctx.restore();},
  gauge:(ctx,x,y,size,color)=>{size=size||48;color=color||'#D4B78A';
    ctx.save();ctx.translate(x-size/2,y-size/2);ctx.strokeStyle=color;ctx.lineWidth=3;
    const s=size/48;ctx.scale(s,s);
    ctx.beginPath();ctx.arc(24,26,16,Math.PI*0.8,Math.PI*2.2);ctx.stroke();
    ctx.beginPath();ctx.moveTo(24,26);ctx.lineTo(34,16);ctx.stroke();ctx.restore();},
  warning:(ctx,x,y,size,color)=>{size=size||48;color=color||'#C97373';
    ctx.save();ctx.translate(x-size/2,y-size/2);ctx.strokeStyle=color;ctx.fillStyle=color;ctx.lineWidth=3;
    const s=size/48;ctx.scale(s,s);
    ctx.beginPath();ctx.moveTo(24,6);ctx.lineTo(42,38);ctx.lineTo(6,38);ctx.closePath();ctx.stroke();
    ctx.fillRect(22,18,4,10);ctx.fillRect(22,31,4,4);ctx.restore();},
  shield:(ctx,x,y,size,color)=>{size=size||48;color=color||'#6EB8A6';
    ctx.save();ctx.translate(x-size/2,y-size/2);ctx.strokeStyle=color;ctx.lineWidth=3;
    const s=size/48;ctx.scale(s,s);
    ctx.beginPath();ctx.moveTo(24,4);ctx.lineTo(44,12);ctx.lineTo(44,26);
    ctx.quadraticCurveTo(44,42,24,48);ctx.quadraticCurveTo(4,42,4,26);
    ctx.lineTo(4,12);ctx.closePath();ctx.stroke();ctx.restore();},
  doc:(ctx,x,y,size,color)=>{size=size||48;color=color||'#7993A8';
    ctx.save();ctx.translate(x-size/2,y-size/2);ctx.strokeStyle=color;ctx.lineWidth=3;
    const s=size/48;ctx.scale(s,s);
    ctx.beginPath();ctx.moveTo(8,4);ctx.lineTo(32,4);ctx.lineTo(44,14);ctx.lineTo(44,44);ctx.lineTo(8,44);ctx.closePath();ctx.stroke();
    ctx.beginPath();ctx.moveTo(32,4);ctx.lineTo(32,14);ctx.lineTo(44,14);ctx.stroke();
    ctx.beginPath();ctx.moveTo(14,22);ctx.lineTo(38,22);ctx.stroke();
    ctx.beginPath();ctx.moveTo(14,30);ctx.lineTo(38,30);ctx.stroke();
    ctx.beginPath();ctx.moveTo(14,38);ctx.lineTo(28,38);ctx.stroke();ctx.restore();},
  check:(ctx,x,y,size,color)=>{size=size||48;color=color||'#6EB8A6';
    ctx.save();ctx.translate(x-size/2,y-size/2);ctx.strokeStyle=color;ctx.lineWidth=4;ctx.lineCap='round';
    const s=size/48;ctx.scale(s,s);
    ctx.beginPath();ctx.moveTo(8,24);ctx.lineTo(20,36);ctx.lineTo(40,12);ctx.stroke();ctx.restore();}
};

function rr(x,y,w,h,r){r=r||12;ctx.beginPath();ctx.roundRect(x,y,w,h,r);}
function arrow(x1,y1,x2,y2,color,lw){color=color||'#6EB8A6';lw=lw||3;
  ctx.save();ctx.strokeStyle=color;ctx.fillStyle=color;ctx.lineWidth=lw;ctx.lineCap='round';
  ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke();
  const ang=Math.atan2(y2-y1,x2-x1);
  ctx.beginPath();ctx.moveTo(x2,y2);
  ctx.lineTo(x2-18*Math.cos(ang-0.4),y2-18*Math.sin(ang-0.4));
  ctx.lineTo(x2-18*Math.cos(ang+0.4),y2-18*Math.sin(ang+0.4));
  ctx.closePath();ctx.fill();ctx.restore();}

function drawHeader(){
  ctx.save();
  ctx.fillStyle='#1A2330';ctx.font='700 24px "JetBrains Mono"';ctx.textAlign='left';
  ctx.fillText('SYS // UNDER PRESSURE',80,120);
  ctx.fillStyle='#D4B78A';ctx.textAlign='right';ctx.fillText('SESI 31',VW-80,120);
  ctx.strokeStyle='rgba(121,147,168,0.15)';ctx.lineWidth=2;
  ctx.beginPath();ctx.moveTo(80,150);ctx.lineTo(VW-80,150);ctx.stroke();
  ctx.restore();}

function drawHeadline(title,sub){
  ctx.save();ctx.textAlign='center';
  ctx.fillStyle='#E6EDF3';ctx.font='800 50px "Plus Jakarta Sans"';ctx.fillText(title,VW/2,260);
  ctx.fillStyle='#7993A8';ctx.font='600 20px "JetBrains Mono"';ctx.fillText(sub,VW/2,308);
  ctx.restore();}

function drawGiantMetric(val,unit,label,y,color){y=y||1420;color=color||'#6EB8A6';
  ctx.save();ctx.textAlign='center';
  ctx.fillStyle=color;ctx.font='800 90px "JetBrains Mono"';ctx.fillText(val,VW/2,y);
  if(unit){ctx.font='700 30px "JetBrains Mono"';ctx.fillStyle='#7993A8';ctx.fillText(unit,VW/2,y+44);}
  if(label){ctx.font='600 20px "JetBrains Mono"';ctx.fillStyle='#8B949E';ctx.fillText(label,VW/2,y+82);}
  ctx.restore();}

'''

SHELL_END = r'''
function step(dt){
  beatTime+=dt;
  ctx.fillStyle='#090D12';ctx.fillRect(0,0,VW,VH);
  ctx.strokeStyle='rgba(121,147,168,0.04)';ctx.lineWidth=1;
  for(let x=0;x<VW;x+=80){ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x,VH);ctx.stroke();}
  for(let y=0;y<VH;y+=80){ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(VW,y);ctx.stroke();}
  const g=ctx.createLinearGradient(0,0,0,320);
  g.addColorStop(0,'rgba(212,183,138,0.05)');g.addColorStop(1,'transparent');
  ctx.fillStyle=g;ctx.fillRect(0,0,VW,320);
  drawHeader();
  switch(currentBeat){
    case 0:drawBeat0(beatTime);break;case 1:drawBeat1(beatTime);break;
    case 2:drawBeat2(beatTime);break;case 3:drawBeat3(beatTime);break;
    case 4:drawBeat4(beatTime);break;case 5:drawBeat5(beatTime);break;
    case 6:drawBeat6(beatTime);break;case 7:drawBeat7(beatTime);break;}
  const dotY=1840,dotR=9,dotSpacing=28,total=BEATS.length,startX=VW/2-(total-1)*dotSpacing/2;
  for(let i=0;i<total;i++){
    ctx.beginPath();ctx.arc(startX+i*dotSpacing,dotY,dotR,0,Math.PI*2);
    ctx.fillStyle=i===currentBeat?'#D4B78A':'rgba(255,255,255,0.15)';ctx.fill();}}

let lastTime=0;
function animate(ts){
  if(!lastTime)lastTime=ts;
  const dt=(ts-lastTime)/1000;lastTime=ts;
  if(isPlaying)step(dt);requestAnimationFrame(animate);}
requestAnimationFrame(animate);

function updateNav(){document.getElementById('beat-pill').innerText='BEAT '+currentBeat+' / '+(BEATS.length-1);}
document.getElementById('prev-btn').onclick=function(){if(currentBeat>0){currentBeat--;beatTime=0;updateNav();}};
document.getElementById('next-btn').onclick=function(){if(currentBeat<BEATS.length-1){currentBeat++;beatTime=0;updateNav();}};
window.addEventListener('keydown',function(e){
  if(e.code==='ArrowLeft'||e.code==='KeyA'){if(currentBeat>0){currentBeat--;beatTime=0;updateNav();}}
  else if(e.code==='ArrowRight'||e.code==='KeyD'||e.code==='Space'){if(currentBeat<BEATS.length-1){currentBeat++;beatTime=0;updateNav();}}});
</script>
</body>
</html>'''

final = SHELL_START + beats_js + SHELL_END

with open(OUT, 'w', encoding='utf-8') as f:
    f.write(final)
print(f'OK — {len(final):,} bytes written to {os.path.basename(OUT)}')
