"""Build SESI 03 (VO-EN, Mimo Chloe) HyperFrames compositions.

Cues are taken straight from Whisper word timestamps in vo/words-en.json
(cue = word start - LEAD), so visuals land on the spoken word.
Re-run after regenerating VO:  python _build.py
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC1 = os.path.join(HERE, "..", "sesi-01-id")          # style + ambient source
LEAD = 0.15
W = json.load(open(os.path.join(HERE, "vo", "words-en.json"), encoding="utf-8"))
ORDER = ["b0_clinic", "b1_formula", "b2_curve", "b3_terms", "b4_mapping", "b5_tester", "b6_cliff"]


def norm(s):
    return re.sub(r"[^a-z0-9%]", "", s.lower())


CUES = {}


def at(beat, token, n=1, off=0.0):
    """Start time (s) of the n-th spoken word equal to `token` (exact, normalized), minus LEAD."""
    hits = [t for t, w in W[beat]["words"] if norm(w) == norm(token)]
    if len(hits) < n:
        raise KeyError(f"{beat}: '{token}' #{n} not found")
    v = round(max(0.1, hits[n - 1] - LEAD + off), 2)
    CUES[beat] = max(CUES.get(beat, 0), v)
    return v


# ── shared shell pulled from the approved Sesi 01 build ───────────────
ref = open(os.path.join(SRC1, "compositions", "b4-twopercent.html"), encoding="utf-8").read()
HEAD = ref[: ref.find("<body")]
AMB = ref[ref.find("(function(){") + len("(function(){"): ref.find("var world=")]
TICK = ref[ref.find("var t0=null;"): ref.find("tl.play();")]
EXTRA_CSS = """
  .lbl{font-size:24px;font-weight:700;letter-spacing:2px;color:var(--dim);}
  .row{position:absolute;left:90px;width:900px;height:160px;display:flex;flex-direction:row;
       align-items:center;justify-content:flex-start;gap:30px;padding:0 36px;opacity:0;}
  .chip{width:14px;height:96px;border-radius:7px;}
  .rt{font-size:38px;font-weight:800;}
  .rs{font-size:24px;color:var(--dim);margin-top:6px;letter-spacing:1px;}
  .person{width:40px;height:40px;border-radius:50%;background:var(--rose);opacity:0;}
  .gd{position:absolute;width:40px;height:40px;border-radius:50%;background:var(--border2);opacity:0;}
</style>"""
HEAD = HEAD.replace("</style>", EXTRA_CSS, 1)

PHONE = ('<svg width="84" height="84" viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg">'
         '<rect x="17" y="4" width="30" height="56" rx="6" fill="#141E28" stroke="#C97373" stroke-width="2.5"/>'
         '<rect x="22" y="12" width="20" height="34" rx="2" fill="#0B1118"/>'
         '<circle cx="32" cy="53" r="3" fill="#C97373"/></svg>')

SHELL = """<body>
<template data-composition-id="sup-sesi-03-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-03-@ID@" data-width="1080" data-height="1660"
     style="position:relative;overflow:hidden;width:1080px;height:1660px;background:var(--bg);">
  <div class="world" id="world">
    <canvas class="bgl" id="grid" width="1080" height="1660"></canvas>
    <canvas class="bgl" id="dust" width="1080" height="1660"></canvas>
    <div class="glow"></div>
    <div id="beatlbl" style="position:absolute;top:34px;right:80px;font-size:19px;color:var(--dim);letter-spacing:2px;">BEAT @N@ / 7</div>
@BODY@
  </div>
</div>
<script>
(function(){
@AMB@
  var world=document.getElementById('world');
@PRE@
  var tl=gsap.timeline({paused:true});
  window.__timelines=window.__timelines||{};
  window.__timelines['sup-sesi-03-@ID@']=tl;
  function fmt(v){return Math.round(v).toLocaleString('en-US');}
  function count(sel,a,b,t,d,suf){var o={v:a},el=document.querySelector(sel);
    tl.fromTo(o,{v:a},{v:b,duration:d||1,ease:'power2.out',onUpdate:function(){el.textContent=fmt(o.v)+(suf||'');}},t);}
  function pop(sel,t,y){tl.fromTo(sel,{opacity:0,y:(y===undefined?24:y)},{opacity:1,y:0,duration:0.6,ease:'power4.out'},t);}
  function pulse(sel,t){tl.to(sel,{scale:1.06,duration:0.35,yoyo:true,repeat:1,ease:'sine.inOut'},t);}
@TL@
  @TICK@
  tl.play();
})();
</script>
</template>
</body>
</html>
"""

BEATS = {}

MINT, ROSE, SLATE, LAV, AMBER = "#6EB8A6", "#C97373", "#7993A8", "#B8A1D9", "#D4B78A"

# ── B0 · one-doctor clinic ────────────────────────────────────────────
b = "b0_clinic"
WP = str([f"#wp{i}" for i in range(5)])
wait_people = "".join(f'<div id="wp{i}" class="person"></div>' for i in range(5))
BEATS[b] = dict(file="b0-clinic.html", body=f"""
    <div id="pl" style="position:absolute;top:70px;left:0;width:1080px;">
      <div class="punch" id="pl1" style="opacity:0;">ONE CLINIC</div>
      <div class="punch" id="pl2" style="opacity:0;margin-top:4px;color:var(--mint);">ONE DOCTOR</div></div>
    <div id="cards" style="position:absolute;top:300px;left:90px;width:900px;display:flex;gap:30px;">
      <div id="c1" class="node" style="flex:1;height:180px;opacity:0;">
        <div class="lbl">ARRIVALS</div>
        <div style="font-size:42px;font-weight:800;color:var(--slate);">1 / 10 min</div>
        <div class="rs">&lambda; = 6 per hour</div></div>
      <div id="c2" class="node" style="flex:1;height:180px;opacity:0;">
        <div class="lbl">EXAM</div>
        <div style="font-size:42px;font-weight:800;color:var(--mint);">8 min</div>
        <div class="rs">per patient</div></div></div>
    <div id="room" style="position:absolute;top:530px;left:90px;width:900px;height:120px;display:flex;align-items:center;gap:14px;">
      {wait_people}
      <div id="doc" class="node" style="margin-left:auto;width:200px;height:120px;border-color:var(--mint);opacity:0;">
        <div class="nlabel" style="color:var(--mint);">DOCTOR</div></div></div>
    <div id="rooml" class="lbl" style="position:absolute;top:670px;left:90px;opacity:0;color:var(--rose);">WAITING ROOM &rarr;</div>
    <div style="position:absolute;top:750px;left:0;width:1080px;display:flex;justify-content:center;gap:24px;">
      <span id="r1" class="pill" style="opacity:0;color:var(--mint);border-color:var(--mint);">LOOKS RELAXED</span>
      <span id="r2" class="pill" style="opacity:0;color:var(--mint);border-color:var(--mint);">DOCTOR 20% FREE</span></div>
    <div id="met" style="position:absolute;top:870px;left:0;width:1080px;text-align:center;opacity:0;">
      <div class="metric" style="color:var(--rose);"><span id="mv">?</span><span style="font-size:52px;letter-spacing:0;"> min</span></div>
      <div class="munit" style="margin-top:14px;">TIME IN THE WAITING ROOM</div></div>
    <div id="sub" class="sub" style="position:absolute;top:1120px;left:0;width:1080px;opacity:0;">Exam 8 min &middot; waiting 4&times; longer</div>
""", tl=f"""
  pop('#pl1',0.1);
  pop('#pl2',{at(b, 'doctor')});
  pop('#c1',{at(b, 'patient')},20);
  pulse('#c1',{at(b, '10')});
  pop('#c2',{at(b, 'doctor', 2)},20);
  pulse('#c2',{at(b, '8')});
  tl.fromTo('#doc',{{opacity:0}},{{opacity:1,duration:0.5}},{at(b, 'doctor', 2,0.4)});
  pop('#r1',{at(b, 'relaxed')},14);
  pop('#r2',{at(b, 'free')},14);
  tl.fromTo('#met',{{opacity:0}},{{opacity:1,duration:0.45}},{at(b, 'guess')});
  tl.fromTo({WP},{{opacity:0,x:-30}},{{opacity:1,x:0,duration:0.35,stagger:0.12}},{at(b, 'wait')});
  tl.fromTo('#rooml',{{opacity:0}},{{opacity:1,duration:0.4}},{at(b, 'waiting')});
  count('#mv',0,32,{at(b, '32')},0.9);
  pop('#sub',{at(b, '32', 1,0.9)},10);
""")

# ── B1 · the queue formula ────────────────────────────────────────────
b = "b1_formula"
BEATS[b] = dict(file="b1-formula.html", body="""
    <div id="pl" style="position:absolute;top:70px;left:0;width:1080px;">
      <div class="punch" id="pl1" style="opacity:0;">THE QUEUE FORMULA</div></div>
    <div id="fu" class="node" style="position:absolute;top:210px;left:90px;width:900px;height:230px;opacity:0;">
      <div class="lbl">UTILIZATION</div>
      <div style="font-size:54px;font-weight:800;">U = &lambda; / &mu;</div>
      <div style="font-size:40px;font-weight:800;"><span id="u1" style="opacity:0;color:var(--dim);">= 6 / 7.5</span> <span id="u2" style="display:inline-block;opacity:0;color:var(--amber);">= 80%</span></div></div>
    <div id="ft" class="node" style="position:absolute;top:470px;left:90px;width:900px;height:300px;opacity:0;">
      <div class="lbl">RESPONSE TIME</div>
      <div style="font-size:54px;font-weight:800;">T<sub>r</sub> = <span id="ts" style="color:var(--mint);">T<sub>s</sub></span> / <span id="omu" style="color:var(--amber);">(1 &minus; U)</span></div>
      <div id="t1" style="font-size:38px;font-weight:800;color:var(--dim);opacity:0;">= 8 / (1 &minus; 0.8) = 8 / 0.2</div>
      <div id="t2" style="font-size:58px;font-weight:800;color:var(--rose);opacity:0;">= 40 min</div></div>
    <div id="bar" style="position:absolute;top:810px;left:90px;width:900px;height:78px;border-radius:12px;overflow:hidden;background:var(--panel);border:2px solid var(--border);opacity:0;">
      <div id="be" style="position:absolute;left:0;top:0;width:180px;height:78px;background:var(--mint);border-right:2px solid var(--bg);"></div>
      <div id="bw" style="position:absolute;left:180px;top:0;width:720px;height:78px;background:var(--rose);"></div></div>
    <div style="position:absolute;top:906px;left:90px;width:900px;display:flex;justify-content:space-between;">
      <div id="k1" style="opacity:0;font-size:26px;font-weight:700;color:var(--mint);">EXAM &middot; 8 min</div>
      <div id="k2" style="opacity:0;font-size:26px;font-weight:700;color:var(--rose);">WAITING &middot; 32 min</div></div>
    <div id="sub" class="sub" style="position:absolute;top:1000px;left:0;width:1080px;opacity:0;font-size:30px;">80% busy &rarr; 80% of the time is waiting</div>
""", tl=f"""
  pop('#pl1',0.1);
  pop('#fu',{at(b, 'utilization')},20);
  pop('#u1',{at(b, '6')},10);
  pop('#u2',{at(b, '80%')},10);
  pulse('#u2',{at(b, '80%', 1,0.6)});
  pop('#ft',{at(b, 'then')},20);
  tl.fromTo('#ts',{{opacity:0.3}},{{opacity:1,duration:0.4}},{at(b, 'exam')});
  tl.fromTo('#omu',{{opacity:0.3}},{{opacity:1,duration:0.4}},{at(b, 'minus')});
  pop('#t1',{at(b, '8')},10);
  pop('#t2',{at(b, '40')},10);
  tl.fromTo('#bar',{{opacity:0}},{{opacity:1,duration:0.4}},{at(b, 'only')});
  pop('#k1',{at(b, '8', 2)},8);
  tl.fromTo('#bw',{{scaleX:0,transformOrigin:'left center'}},{{scaleX:1,duration:0.8,ease:'power2.out',transformOrigin:'left center'}},{at(b, '32')});
  pop('#k2',{at(b, '32', 1,0.3)},8);
  pop('#sub',{at(b, 'waiting')},10);
""")

# ── B2 · +9 points, 2x the wait ───────────────────────────────────────
b = "b2_curve"
def _y(u):
    return max(30.0, 500 - 8 / (1 - u) * 2.0)
CURVE2 = "M" + " L".join(f"{u/100*900:.1f},{_y(u/100):.1f}" for u in range(0, 97))
BEATS[b] = dict(file="b2-curve.html", pre="""
  var crv=document.getElementById('crv');var CL=crv.getTotalLength();
  crv.style.strokeDasharray=CL;crv.style.strokeDashoffset=CL;
""", body=f"""
    <div id="pl" style="position:absolute;top:70px;left:0;width:1080px;">
      <div class="punch" id="pl1" style="opacity:0;">+9 POINTS</div>
      <div class="punch" id="pl2" style="opacity:0;margin-top:4px;color:var(--rose);">&asymp; 2&times; THE WAIT</div></div>
    <div style="position:absolute;top:270px;left:90px;width:900px;display:flex;gap:30px;">
      <div id="c80" class="node" style="flex:1;height:150px;opacity:0;">
        <div class="lbl">U = 80%</div>
        <div style="font-size:48px;font-weight:800;color:var(--dim);">40 min</div></div>
      <div id="c89" class="node" style="flex:1;height:150px;opacity:0;border-color:var(--rose);">
        <div class="lbl" style="color:var(--rose);">U = 89%</div>
        <div style="font-size:48px;font-weight:800;color:var(--rose);"><span id="tv">40</span> min</div></div></div>
    <div style="position:absolute;top:446px;left:0;width:1080px;display:flex;justify-content:center;gap:24px;">
      <span id="p1" class="pill" style="opacity:0;color:var(--slate);border-color:var(--slate);">+9 PTS BUSY</span>
      <span id="p2" class="pill" style="opacity:0;color:var(--rose);border-color:var(--rose);">&asymp; 2&times; RESPONSE TIME</span></div>
    <div id="chart" style="position:absolute;top:600px;left:90px;width:900px;height:500px;opacity:0;">
      <svg width="900" height="500" viewBox="0 0 900 500" xmlns="http://www.w3.org/2000/svg" style="overflow:visible;">
        <rect id="zone" x="810" y="0" width="90" height="500" fill="#C97373" opacity="0"/>
        <line x1="0" y1="500" x2="900" y2="500" stroke="#2B3D4F" stroke-width="2"/>
        <line x1="0" y1="0" x2="0" y2="500" stroke="#2B3D4F" stroke-width="2"/>
        <line id="knee" x1="675" y1="0" x2="675" y2="500" stroke="#6EB8A6" stroke-width="2" stroke-dasharray="6 8" opacity="0"/>
        <line id="lin" x1="0" y1="484" x2="900" y2="404" stroke="#7993A8" stroke-width="4" stroke-dasharray="14 12" opacity="0"/>
        <path id="crv" d="{CURVE2}" fill="none" stroke="#C97373" stroke-width="6" stroke-linecap="round"/>
        <circle id="d80" cx="720" cy="{_y(0.8):.1f}" r="12" fill="#8A9BB0" opacity="0"/>
        <circle id="d89" cx="801" cy="{_y(0.889):.1f}" r="12" fill="#C97373" opacity="0"/>
      </svg>
      <div style="position:absolute;top:-52px;left:0;font-size:24px;font-weight:700;color:var(--rose);">RESPONSE TIME &uarr;</div>
      <div id="linl" style="position:absolute;top:-52px;right:0;font-size:22px;font-weight:700;color:var(--slate);opacity:0;">- - LINEAR (WRONG)</div>
      <div style="position:absolute;top:516px;left:0;width:900px;display:flex;justify-content:space-between;font-size:22px;font-weight:700;color:var(--dim);">
        <span>0%</span><span>100% BUSY</span></div>
      <div id="kneel" style="position:absolute;top:516px;left:595px;width:160px;text-align:center;font-size:22px;font-weight:700;color:var(--mint);opacity:0;">KNEE ~75%</div></div>
    <div id="fin" class="punch" style="position:absolute;top:1170px;left:0;width:1080px;font-size:46px;opacity:0;">EXPONENTIAL &middot; NOT LINEAR</div>
""", tl=f"""
  pop('#pl1',0.1);
  pop('#pl2',0.5);
  pop('#c80',{at(b, 'more')},16);
  pop('#c89',{at(b, '89%')},16);
  pop('#p1',{at(b, 'points')},12);
  count('#tv',40,73,{at(b, '73')},0.9);
  pop('#p2',{at(b, 'almost')},12);
  tl.fromTo('#chart',{{opacity:0}},{{opacity:1,duration:0.4}},{at(b, 'because')});
  tl.fromTo('#crv',{{strokeDashoffset:CL}},{{strokeDashoffset:0,duration:1.3,ease:'power2.in'}},{at(b, 'curve')});
  tl.fromTo('#d80',{{opacity:0}},{{opacity:1,duration:0.3}},{at(b, 'curve', 1,1.0)});
  tl.fromTo('#d89',{{opacity:0}},{{opacity:1,duration:0.3}},{at(b, 'curve', 1,1.2)});
  tl.fromTo('#lin',{{opacity:0}},{{opacity:0.9,duration:0.5}},{at(b, 'straight')});
  tl.fromTo('#linl',{{opacity:0}},{{opacity:1,duration:0.4}},{at(b, 'straight', 1,0.2)});
  tl.fromTo('#knee',{{opacity:0}},{{opacity:0.7,duration:0.4}},{at(b, 'closer')});
  tl.fromTo('#kneel',{{opacity:0}},{{opacity:1,duration:0.4}},{at(b, 'closer')});
  tl.fromTo('#zone',{{opacity:0}},{{opacity:0.16,duration:0.6}},{at(b, '100%')});
  pop('#fin',{at(b, 'steeper')},14);
""")

# ── B3 · five terms ───────────────────────────────────────────────────
b = "b3_terms"
TERMS = [("t1", MINT, "UTILIZATION", "How busy the server is", "utilization", "busy"),
         ("t2", ROSE, "SATURATION", "U &asymp; 100% &middot; the queue never ends", "saturation", "ends"),
         ("t3", SLATE, "KNEE POINT", "Latency starts to spike &middot; 70&ndash;80%", "knee", "spike"),
         ("t4", LAV, "BUCKLE POINT", "Throughput maxes out, then collapses", "buckle", "collapses"),
         ("t5", AMBER, "LITTLE'S LAW", "The formula that ties it all together", "little's", "together")]
rows3 = "".join(
    f'<div id="{i}" class="node row" style="top:{215 + k*158}px;height:140px;">'
    f'<div class="chip" style="background:{c};height:84px;"></div>'
    f'<div><div class="rt" style="color:{c};">{t}</div><div class="rs">{d}</div></div></div>\n'
    for k, (i, c, t, d, _, _) in enumerate(TERMS))
tl3 = "".join(f"  pop('#{i}',{at(b,w1)},30);\n  tl.to('#{i}',{{borderColor:'{c}',duration:0.5}},{at(b,w2)});\n"
              for (i, c, _, _, w1, w2) in TERMS)
BEATS[b] = dict(file="b3-terms.html", body=f"""
    <div id="pl" style="position:absolute;top:70px;left:0;width:1080px;">
      <div class="punch" id="pl1" style="opacity:0;">5 TERMS TO KNOW</div></div>
    {rows3}
""", tl="  pop('#pl1',0.1);\n" + tl3)

# ── B4 · clinic = server, pool math ───────────────────────────────────
b = "b4_mapping"
MAP = [("m1", "DOCTOR", "CPU / DB CONNECTION", 190), ("m2", "PATIENT", "REQUEST", 290),
       ("m3", "WAITING ROOM", "CONNECTION POOL QUEUE", 390)]
rows4 = "".join(
    f'<div id="{i}" class="node" style="position:absolute;top:{y}px;left:90px;width:900px;height:84px;'
    f'flex-direction:row;justify-content:space-between;padding:0 36px;opacity:0;">'
    f'<span style="font-size:28px;font-weight:700;color:var(--dim);">{l}</span>'
    f'<span style="font-size:28px;font-weight:800;color:var(--txt);">&rarr; {r}</span></div>\n'
    for (i, l, r, y) in MAP)
BEATS[b] = dict(file="b4-mapping.html", pre="""
  var pg=document.getElementById('pg');
  for(var i=0;i<100;i++){var d=document.createElement('div');d.className='cell';d.id='c'+i;
    d.style.cssText='position:absolute;width:32px;height:32px;border-radius:6px;background:#2B3D4F;opacity:0;left:'+((i%20)*40)+'px;top:'+(Math.floor(i/20)*40)+'px;';
    pg.appendChild(d);}
  var C75=[],C25=[];for(var j=0;j<100;j++){(j<75?C75:C25).push('#c'+j);}
""", body=f"""
    <div id="pl" style="position:absolute;top:70px;left:0;width:1080px;">
      <div class="punch" id="pl1" style="opacity:0;">CLINIC = SERVER</div></div>
    {rows4}
    <div id="pool" class="node" style="position:absolute;top:510px;left:90px;width:900px;height:320px;justify-content:flex-start;padding-top:26px;opacity:0;">
      <div class="lbl">DB CONNECTION POOL &middot; 100</div>
      <div id="pg" style="position:relative;width:792px;height:192px;margin-top:22px;"></div></div>
    <div id="l0" style="position:absolute;top:860px;left:0;width:1080px;text-align:center;opacity:0;font-size:30px;font-weight:700;color:var(--dim);">SERVICE TIME = 5 ms &middot; L = &lambda; &times; R</div>
    <div id="l1" style="position:absolute;top:920px;left:0;width:1080px;text-align:center;opacity:0;font-size:38px;font-weight:800;color:var(--amber);">15,000/s &times; 0.005 s = 75</div>
    <div id="l2" style="position:absolute;top:985px;left:0;width:1080px;text-align:center;opacity:0;font-size:38px;font-weight:800;color:var(--rose);">20,000/s &times; 0.005 s = 100 &rarr; FULL</div>
    <div style="position:absolute;top:1090px;left:0;width:1080px;display:flex;justify-content:center;gap:24px;">
      <span id="px" class="pill" style="opacity:0;color:var(--rose);border-color:var(--rose);">QUEUE EXPLODES</span>
      <span id="pt" class="pill" style="opacity:0;color:var(--rose);border-color:var(--rose);">&rarr; TIMEOUT</span></div>
""", tl=f"""
  pop('#pl1',0.1);
  pop('#m1',{at(b, 'doctor')},20);
  pop('#m2',{at(b, 'patient')},20);
  pop('#m3',{at(b, 'waiting')},20);
  tl.to('#m3',{{borderColor:'#C97373',duration:0.5}},{at(b, 'pool')});
  pop('#pool',{at(b, 'say')},20);
  tl.fromTo('.cell',{{opacity:0}},{{opacity:1,duration:0.3,stagger:0.006}},{at(b, '100')});
  pop('#l0',{at(b, 'query')},10);
  pop('#l1',{at(b, '15')},10);
  tl.to(C75,{{background:'#D4B78A',duration:0.2,stagger:0.008}},{at(b, '75')});
  pop('#l2',{at(b, '20')},10);
  tl.to(C25,{{background:'#C97373',duration:0.2,stagger:0.01}},{at(b, '100', 2)});
  tl.to(C75,{{background:'#C97373',duration:0.4}},{at(b, 'use')});
  pop('#px',{at(b, 'explodes')},12);
  pop('#pt',{at(b, 'timing')},12);
""")

# ── B5 · tester lens ──────────────────────────────────────────────────
b = "b5_tester"
STEPS = "M0,180 H135 V155 H270 V130 H405 V105 H540 V80 H675 V55 H810"
P99 = "M0,206 L135,205 L270,203 L405,199 L540,188 L675,110 L810,36"
BEATS[b] = dict(file="b5-tester.html", pre="""
  var sp=document.getElementById('steps'),SL=sp.getTotalLength();sp.style.strokeDasharray=SL;sp.style.strokeDashoffset=SL;
  var pp=document.getElementById('p99l'),PL=pp.getTotalLength();pp.style.strokeDasharray=PL;pp.style.strokeDashoffset=PL;
""", body=f"""
    <div id="pl" style="position:absolute;top:70px;left:0;width:1080px;">
      <div class="punch" id="pl1" style="opacity:0;">HOW TO TEST IT</div></div>
    <div id="i1" class="node" style="position:absolute;top:200px;left:90px;width:900px;height:390px;justify-content:flex-start;padding-top:26px;opacity:0;">
      <div class="rt" style="color:var(--mint);">1 &middot; STEP-LOAD TEST</div>
      <div class="rs">Don't trust the average &middot; raise load step by step</div>
      <div style="position:relative;width:810px;height:210px;margin-top:26px;">
        <svg width="810" height="210" viewBox="0 0 810 210" xmlns="http://www.w3.org/2000/svg" style="overflow:visible;">
          <path id="steps" d="{STEPS}" fill="none" stroke="#7993A8" stroke-width="4"/>
          <path id="p99l" d="{P99}" fill="none" stroke="#C97373" stroke-width="6" stroke-linecap="round"/>
          <circle id="kn" cx="540" cy="188" r="13" fill="#6EB8A6" opacity="0"/>
        </svg>
        <div id="lg1" style="position:absolute;top:0;left:0;font-size:22px;font-weight:700;color:var(--slate);opacity:0;">&mdash; LOAD</div>
        <div id="lg2" style="position:absolute;top:30px;left:0;font-size:22px;font-weight:700;color:var(--rose);opacity:0;">&mdash; p99 LATENCY</div>
        <div id="knl" style="position:absolute;top:118px;left:470px;width:140px;text-align:center;font-size:22px;font-weight:700;color:var(--mint);opacity:0;">KNEE</div></div></div>
    <div id="i2" class="node" style="position:absolute;top:620px;left:90px;width:900px;height:190px;opacity:0;">
      <div class="rt" style="color:var(--amber);">2 &middot; API / WEB</div>
      <div class="rs">Keep utilization at 60&ndash;70%</div>
      <div style="position:relative;width:760px;height:26px;border-radius:8px;background:var(--panel2);border:2px solid var(--border2);margin-top:14px;">
        <div id="band" style="position:absolute;left:456px;top:0;width:76px;height:26px;border-radius:6px;background:var(--amber);"></div></div></div>
    <div id="i3" class="node" style="position:absolute;top:840px;left:90px;width:900px;height:230px;border-color:var(--rose);opacity:0;">
      <div class="rt" style="color:var(--rose);">3 &middot; SATURATION &ne; ERROR</div>
      <div style="display:flex;gap:70px;margin-top:20px;align-items:baseline;">
        <div id="e0" style="opacity:0;font-size:40px;font-weight:800;color:var(--mint);">ERRORS: 0</div>
        <div id="lat" style="opacity:0;font-size:40px;font-weight:800;color:var(--rose);">p99: <span id="lv">50</span> ms</div></div></div>
    <div id="fin" class="sub" style="position:absolute;top:1110px;left:0;width:1080px;opacity:0;font-size:30px;">No alarms. Just very, very slow.</div>
""", tl=f"""
  pop('#pl1',0.1);
  pop('#i1',{at(b, 'first')},20);
  tl.fromTo('#steps',{{strokeDashoffset:SL}},{{strokeDashoffset:0,duration:1.4,ease:'none'}},{at(b, 'raise')});
  tl.fromTo('#lg1',{{opacity:0}},{{opacity:1,duration:0.4}},{at(b, 'raise')});
  tl.fromTo('#p99l',{{strokeDashoffset:PL}},{{strokeDashoffset:0,duration:1.2,ease:'power1.in'}},{at(b, 'p99')});
  tl.fromTo('#lg2',{{opacity:0}},{{opacity:1,duration:0.4}},{at(b, 'p99')});
  tl.fromTo('#kn',{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.4,transformOrigin:'center center'}},{at(b, 'knee')});
  tl.fromTo('#knl',{{opacity:0}},{{opacity:1,duration:0.4}},{at(b, 'knee', 1,0.2)});
  pop('#i2',{at(b, 'second')},20);
  tl.fromTo('#band',{{scaleX:0,transformOrigin:'left center'}},{{scaleX:1,duration:0.6,ease:'power2.out',transformOrigin:'left center'}},{at(b, '60')});
  pop('#i3',{at(b, 'saturation')},20);
  pop('#e0',{at(b, 'errors')},10);
  tl.fromTo('#lat',{{opacity:0}},{{opacity:1,duration:0.3}},{at(b, 'really')});
  count('#lv',50,4800,{at(b, 'really')},1.0);
  pop('#fin',{at(b, 'slow')},10);
""")

# ── B6 · cliffhanger: three different things ──────────────────────────
b = "b6_cliff"
BEATS[b] = dict(file="b6-cliff.html", pre="""
  function prep(id){var e=document.getElementById(id),L=e.getTotalLength();e.style.strokeDasharray=L;e.style.strokeDashoffset=L;return L;}
  var L1=prep('e1'),L2=prep('e2'),L3=prep('e3');
""", body="""
    <div id="pl" style="position:absolute;top:70px;left:0;width:1080px;">
      <div class="punch" id="pl1" style="opacity:0;">3 DIFFERENT THINGS</div></div>
    <div id="tri" style="position:absolute;top:250px;left:90px;width:900px;height:600px;">
      <svg width="900" height="600" viewBox="0 0 900 600" xmlns="http://www.w3.org/2000/svg" style="overflow:visible;">
        <line id="e1" x1="450" y1="40" x2="70" y2="560" stroke="#7993A8" stroke-width="4"/>
        <line id="e2" x1="70" y1="560" x2="830" y2="560" stroke="#7993A8" stroke-width="4"/>
        <line id="e3" x1="830" y1="560" x2="450" y2="40" stroke="#7993A8" stroke-width="4"/>
      </svg>
      <div id="law" style="position:absolute;top:300px;left:0;width:900px;text-align:center;opacity:0;">
        <div style="font-size:66px;font-weight:800;color:var(--txt);">N = X &times; R</div>
        <div class="lbl" style="margin-top:12px;color:var(--amber);">LITTLE'S LAW</div></div></div>
    <div id="v1" style="position:absolute;top:196px;left:0;width:1080px;text-align:center;opacity:0;font-size:32px;font-weight:800;color:var(--mint);">CONCURRENCY &middot; N</div>
    <div id="v2" style="position:absolute;top:836px;left:90px;width:420px;text-align:left;opacity:0;font-size:32px;font-weight:800;color:var(--amber);">THROUGHPUT &middot; X</div>
    <div id="v3" style="position:absolute;top:836px;left:570px;width:420px;text-align:right;opacity:0;font-size:32px;font-weight:800;color:var(--rose);">LATENCY &middot; R</div>
    <div id="neq" class="sub" style="position:absolute;top:940px;left:0;width:1080px;opacity:0;font-size:28px;">CONCURRENCY &ne; THROUGHPUT &ne; LATENCY</div>
    <div id="cta" style="position:absolute;top:1060px;left:0;width:1080px;text-align:center;opacity:0;">
      <span class="pill" style="color:var(--amber);border-color:var(--amber);">NEXT &middot; LITTLE'S LAW</span></div>
""", tl=f"""
  pop('#pl1',0.1);
  pop('#v1',{at(b, 'concurrency')},16);
  pop('#v2',{at(b, 'throughput')},16);
  pop('#v3',{at(b, 'latency')},16);
  pop('#neq',{at(b, 'different')},10);
  tl.to(['#v1','#v2','#v3'],{{x:12,duration:0.08,yoyo:true,repeat:5,ease:'sine.inOut'}},{at(b, 'mix')});
  tl.fromTo('#e1',{{strokeDashoffset:L1}},{{strokeDashoffset:0,duration:0.5}},{at(b, 'ties')});
  tl.fromTo('#e2',{{strokeDashoffset:L2}},{{strokeDashoffset:0,duration:0.5}},{at(b, 'ties', 1,0.35)});
  tl.fromTo('#e3',{{strokeDashoffset:L3}},{{strokeDashoffset:0,duration:0.5}},{at(b, 'ties', 1,0.7)});
  pop('#law',{at(b, 'called')},12);
  pulse('#law',{at(b, "little's")});
  pop('#cta',{at(b, 'next')},16);
""")


def build():
    os.makedirs(os.path.join(HERE, "compositions"), exist_ok=True)
    timing, start = [], 0.0
    for i, name in enumerate(ORDER):
        bid = f"b{i}"
        spec = BEATS[name]
        html = (HEAD + SHELL.replace("@ID@", bid).replace("@N@", str(i + 1))
                .replace("@BODY@", spec["body"]).replace("@AMB@", AMB.replace("var sd=233", f"var sd={233 + i*97}"))
                .replace("@PRE@", spec.get("pre", "")).replace("@TL@", spec["tl"]).replace("@TICK@", TICK))
        open(os.path.join(HERE, "compositions", spec["file"]), "w", encoding="utf-8").write(html)
        vo = W[name]["dur"]
        last = CUES[name]
        timing.append({"id": bid, "src": spec["file"], "wav": name, "start": round(start, 2),
                       "dur": round(vo + 1.0, 2), "vo": vo, "last_cue": last})
        start += vo + 1.0
    json.dump(timing, open(os.path.join(HERE, "timing.json"), "w"), indent=1)
    return timing, round(start, 2)


def build_parent(timing, total):
    p = open(os.path.join(SRC1, "index.html"), encoding="utf-8").read()
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 03 — QUEUES NEVER LIE")
    p = p.replace(">SESSION 01<", ">SESSION 03<").replace("SESSION 01", "SESSION 03")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-03-en"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-03-en']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 03 · VO-EN · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-03-{t["id"]}"\n'
        f'       data-start="{t["start"]}" data-duration="{t["dur"]}" data-track-index="2"\n'
        f'       data-composition-src="compositions/{t["src"]}"\n'
        f'       style="position:absolute;top:180px;left:0;width:1080px;height:1660px;">\n  </div>\n\n  '
        for t in timing)
    p = p[:i] + scenes + p[j:]
    for k, t in enumerate(timing):
        p = re.sub(r"(getElementById\('d%d'\), start:)[\d.]+" % k, lambda m: f"{m.group(1)}{t['start']}", p)
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(p)


if __name__ == "__main__":
    tm, total = build()
    build_parent(tm, total)
    for t in tm:
        print(t["id"], "start", t["start"], "win", t["dur"], "vo", t["vo"], "last cue", t["last_cue"],
              f'{t["last_cue"] / t["vo"] * 100:.0f}%')
    print("TOTAL", total)
