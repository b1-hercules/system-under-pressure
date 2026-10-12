"""Build SESI 02 (VO-ID) HyperFrames compositions.

Cues are taken straight from Whisper word timestamps in vo/words-id.json
(cue = word start - LEAD), so visuals land on the spoken word.
Re-run after regenerating VO:  python _build.py
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC1 = os.path.join(HERE, "..", "sesi-01-id")          # style + ambient source
LEAD = 0.15
W = json.load(open(os.path.join(HERE, "vo", "words-id.json"), encoding="utf-8"))
ORDER = ["b0_hook", "b1_three", "b2_apm", "b3_optimize", "b4_queue", "b5_average", "b6_cpu"]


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
<template data-composition-id="sup-sesi-02-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-02-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-02-@ID@']=tl;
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

# ── B0 · hook ─────────────────────────────────────────────────────────
b = "b0_hook"
BEATS[b] = dict(file="b0-hook.html", body=f"""
    <div id="log" class="node" style="position:absolute;top:70px;left:90px;width:900px;height:200px;align-items:flex-start;padding:0 44px;">
      <div class="lbl">DB.LOG</div>
      <div style="font-size:40px;font-weight:800;">query_time = <span id="logv" style="color:var(--mint);">30 ms</span> &#10003;</div>
    </div>
    <div id="app" style="position:absolute;top:300px;left:0;width:1080px;text-align:center;opacity:0;">
      <span class="pill" style="color:var(--mint);border-color:var(--mint);">APP CODE &middot; FAST</span></div>
    <div id="user" style="position:absolute;top:410px;left:0;width:1080px;display:flex;flex-direction:column;align-items:center;gap:10px;opacity:0;">
      <div class="iconwrap">{PHONE}</div><div class="nlabel" style="color:var(--rose);">USER TAPS THE BUTTON</div></div>
    <div id="met" style="position:absolute;top:600px;left:0;width:1080px;text-align:center;opacity:0;">
      <div class="metric" style="color:var(--rose);"><span id="mv">0</span><span style="font-size:52px;letter-spacing:0;"> ms</span></div>
      <div class="munit" style="margin-top:14px;">USER WAITS</div></div>
    <div id="pills" style="position:absolute;top:840px;left:0;width:1080px;display:flex;justify-content:center;gap:26px;">
      <span id="p1" class="pill" style="opacity:0;color:var(--mint);border-color:var(--mint);">NO ERRORS</span>
      <span id="p2" class="pill" style="opacity:0;color:var(--mint);border-color:var(--mint);">NO CRASH</span></div>
    <div id="bar" style="position:absolute;top:960px;left:90px;width:900px;height:78px;border-radius:12px;overflow:hidden;background:var(--panel);border:2px solid var(--border);opacity:0;">
      <div id="bw" style="position:absolute;left:0;top:0;width:12px;height:78px;background:var(--amber);"></div>
      <div id="bq" style="position:absolute;left:12px;top:0;width:888px;height:78px;transform-origin:left center;
           background:repeating-linear-gradient(45deg,rgba(201,115,115,0.45) 0 14px,transparent 14px 28px);"></div></div>
    <div id="barkey" style="position:absolute;top:1056px;left:90px;width:900px;display:flex;justify-content:space-between;opacity:0;">
      <div style="font-size:24px;font-weight:700;color:var(--amber);">WORK &middot; 30 ms</div>
      <div style="font-size:24px;font-weight:700;color:var(--rose);">2,970 ms &middot; ???</div></div>
    <div id="q" class="punch" style="position:absolute;top:1150px;left:0;width:1080px;opacity:0;">WHERE DID IT GO?</div>
""", tl=f"""
  tl.fromTo('#log',{{y:-16}},{{y:0,duration:1.0,ease:'power3.out'}},0);
  pulse('#logv',{at(b,'query')});
  pop('#app',{at(b,'kenceng')});
  pop('#user',{at(b,'user')});
  tl.fromTo('#met',{{opacity:0}},{{opacity:1,duration:0.4}},{at(b,'nunggu')});
  count('#mv',0,3000,{at(b,'nunggu',1,0.1)},1.1);
  pop('#p1',{at(b,'error')},16);
  pop('#p2',{at(b,'crash')},16);
  tl.fromTo('#bar',{{opacity:0}},{{opacity:1,duration:0.45}},{at(b,'kerjanya')});
  tl.fromTo('#bw',{{boxShadow:'0 0 0px #D4B78A'}},{{boxShadow:'0 0 22px #D4B78A',duration:0.6}},{at(b,'cuma',2)});
  tl.fromTo('#bq',{{scaleX:0}},{{scaleX:1,duration:0.9,ease:'power2.out'}},{at(b,'hampir')});
  tl.fromTo('#barkey',{{opacity:0}},{{opacity:1,duration:0.45}},{at(b,'hilang')});
  pop('#q',{at(b,'waktunya')});
  pulse('#q',{at(b,'kemana')});
""")

# ── B1 · three components ─────────────────────────────────────────────
b = "b1_three"
BEATS[b] = dict(file="b1-three.html", body="""
    <div id="pl" style="position:absolute;top:70px;left:0;width:1080px;">
      <div class="punch" id="pl1" style="opacity:0;">USER WAIT</div>
      <div class="punch" id="pl2" style="opacity:0;margin-top:4px;color:var(--amber);">= 3 PLACES</div></div>
    <div id="r1" class="node row" style="top:330px;">
      <div class="chip" style="background:var(--slate);"></div>
      <div><div class="rt" style="color:var(--slate);">1 &middot; NETWORK</div><div class="rs">travel time</div></div></div>
    <div id="r2" class="node row" style="top:520px;">
      <div class="chip" style="background:var(--amber);"></div>
      <div><div class="rt" style="color:var(--amber);">2 &middot; SERVICE TIME</div><div class="rs">CPU + database doing the work</div></div></div>
    <div id="r3" class="node row" style="top:710px;">
      <div class="chip" style="background:var(--rose);"></div>
      <div><div class="rt" style="color:var(--rose);">3 &middot; QUEUE TIME</div><div class="rs">waiting at the server's door</div></div>
      <span id="r3tag" class="pill" style="margin-left:auto;opacity:0;font-size:20px;padding:10px 20px;color:var(--rose);border-color:var(--rose);">MOST IGNORED</span></div>
    <div id="eq" style="position:absolute;top:960px;left:0;width:1080px;text-align:center;opacity:0;">
      <div class="lbl" style="margin-bottom:18px;">TOTAL WAIT</div>
      <div style="font-size:40px;font-weight:800;"><span style="color:var(--slate);">NETWORK</span> + <span style="color:var(--rose);">QUEUE</span> + <span style="color:var(--amber);">SERVICE</span></div></div>
""", tl=f"""
  pop('#pl1',0.1);
  pop('#pl2',{at(b,'tempat')});
  pop('#r1',{at(b,'pertama')},30);
  pop('#r2',{at(b,'kedua')},30);
  tl.to('#r2',{{borderColor:'#D4B78A',duration:0.5}},{at(b,'service')});
  pop('#r3',{at(b,'ketiga')},30);
  tl.to('#r3',{{borderColor:'#C97373',duration:0.5}},{at(b,'ketiga',1,0.3)});
  pop('#r3tag',{at(b,'dilupain')},0);
  pulse('#r3',{at(b,'pintu')});
  pop('#eq',{at(b,'sebelum')});
""")

# ── B2 · APM trap ─────────────────────────────────────────────────────
b = "b2_apm"
BEATS[b] = dict(file="b2-apm.html", body="""
    <div id="pl" style="position:absolute;top:70px;left:0;width:1080px;">
      <div class="punch" id="pl1" style="opacity:0;">THE APM <span id="trap" style="color:var(--rose);">TRAP</span></div></div>
    <div id="apm" class="node" style="position:absolute;top:240px;left:90px;width:900px;height:400px;justify-content:flex-start;padding-top:30px;opacity:0;">
      <div class="lbl">APM &middot; WHAT GETS TIMED</div>
      <div style="display:flex;gap:40px;margin-top:34px;align-items:center;">
        <div id="qbox" style="width:330px;height:140px;border-radius:14px;border:2px dashed var(--rose);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;">
          <div style="display:flex;gap:10px;"><div id="qd0" class="person" style="width:24px;height:24px;opacity:1;"></div><div id="qd1" class="person" style="width:24px;height:24px;opacity:1;"></div><div id="qd2" class="person" style="width:24px;height:24px;opacity:1;"></div><div id="qd3" class="person" style="width:24px;height:24px;opacity:1;"></div><div id="qd4" class="person" style="width:24px;height:24px;opacity:1;"></div></div>
          <div style="font-size:24px;font-weight:700;color:var(--rose);">QUEUE &middot; NOT TIMED</div></div>
        <div id="cbox" style="position:relative;width:330px;height:140px;border-radius:14px;background:var(--panel2);display:flex;align-items:center;justify-content:center;">
          <div style="font-size:30px;font-weight:800;">CODE</div>
          <div id="timer" style="position:absolute;inset:-14px;border:3px solid var(--amber);border-radius:18px;opacity:0;"></div>
          <div id="timerl" style="position:absolute;top:170px;left:0;width:330px;text-align:center;font-size:21px;font-weight:700;color:var(--amber);opacity:0;">TIMER</div></div></div>
      <div id="apmv" style="margin-top:70px;font-size:34px;font-weight:800;color:var(--mint);opacity:0;">measured: 30 ms</div></div>
    <div id="dash" style="position:absolute;top:680px;left:0;width:1080px;text-align:center;opacity:0;">
      <span class="pill" style="color:var(--mint);border-color:var(--mint);font-size:28px;">DASHBOARD &middot; ALL GREEN &#10003;</span></div>
    <div id="userc" style="position:absolute;top:790px;left:0;width:1080px;text-align:center;opacity:0;">
      <div class="metric" style="color:var(--rose);"><span id="uv">0</span><span style="font-size:52px;letter-spacing:0;"> ms</span></div>
      <div class="munit" style="margin-top:14px;">WHAT THE USER FEELS</div></div>
    <div id="vs" style="position:absolute;top:1070px;left:0;width:1080px;text-align:center;opacity:0;">
      <div style="font-size:44px;font-weight:800;"><span style="color:var(--mint);">30 ms</span> <span style="color:var(--dim);font-size:30px;">vs</span> <span style="color:var(--rose);">3,000 ms</span></div>
      <div class="sub" style="margin-top:16px;">The wait is in the queue</div></div>
""", tl=f"""
  pop('#pl1',0.1);
  pulse('#trap',{at(b,'jebakan')});
  pop('#apm',{at(b,'tools')},30);
  tl.fromTo('#timer',{{opacity:0,scale:1.15}},{{opacity:1,scale:1,duration:0.5,ease:'back.out(1.6)'}},{at(b,'timer')});
  tl.fromTo('#timerl',{{opacity:0}},{{opacity:1,duration:0.4}},{at(b,'timer',1,0.2)});
  pop('#apmv',{at(b,'30')},12);
  pop('#dash',{at(b,'dashboard')});
  tl.fromTo('#userc',{{opacity:0}},{{opacity:1,duration:0.4}},{at(b,'user')});
  count('#uv',0,3000,{at(b,'user',1,0.1)},1.1);
  tl.fromTo('#qbox',{{boxShadow:'0 0 0px #C97373'}},{{boxShadow:'0 0 26px #C97373',duration:0.6}},{at(b,'request')});
  tl.to(['#qd0','#qd1','#qd2','#qd3','#qd4'],{{y:-8,duration:0.3,yoyo:true,repeat:1,stagger:0.08}},{at(b,'request')});
  pop('#vs',{at(b,'ketahan')});
""")

# ── B3 · optimizing code is wasted ────────────────────────────────────
b = "b3_optimize"
BEATS[b] = dict(file="b3-optimize.html", body="""
    <div id="pl" style="position:absolute;top:70px;left:0;width:1080px;">
      <div class="punch" id="pl1" style="opacity:0;">OPTIMIZE</div>
      <div class="punch" id="pl2" style="opacity:0;margin-top:4px;color:var(--amber);">THE QUERY</div></div>
    <div id="svc" class="node" style="position:absolute;top:310px;left:90px;width:900px;height:160px;align-items:flex-start;padding:0 40px;opacity:0;">
      <div style="display:flex;width:100%;justify-content:space-between;"><div class="lbl">QUERY</div>
        <div style="font-size:34px;font-weight:800;color:var(--amber);"><span id="sv">30</span> ms</div></div>
      <div style="width:820px;height:34px;border-radius:8px;background:var(--panel2);">
        <div id="sbar" style="width:600px;height:34px;border-radius:8px;background:var(--amber);"></div></div></div>
    <div id="x3" style="position:absolute;top:500px;left:0;width:1080px;text-align:center;opacity:0;">
      <span class="pill" style="color:var(--mint);border-color:var(--mint);">CODE 3&times; FASTER</span></div>
    <div id="tot" style="position:absolute;top:620px;left:90px;width:900px;opacity:0;">
      <div class="lbl" style="margin-bottom:14px;">TOTAL USER WAIT</div>
      <div style="position:relative;width:900px;height:78px;border-radius:12px;overflow:hidden;background:var(--panel);border:2px solid var(--border);">
        <div id="tn" style="position:absolute;left:0;top:0;width:81px;height:78px;background:var(--slate);border-right:2px solid var(--bg);"></div>
        <div id="tq" style="position:absolute;left:81px;top:0;width:779px;height:78px;background:var(--rose);border-right:2px solid var(--bg);"></div>
        <div id="ts" style="position:absolute;left:860px;top:0;width:40px;height:78px;background:var(--amber);"></div></div>
      <div style="display:flex;justify-content:space-between;margin-top:12px;font-size:22px;font-weight:700;">
        <span style="color:var(--slate);">NETWORK</span><span style="color:var(--rose);">QUEUE &middot; 2,700 ms</span><span style="color:var(--amber);">QUERY</span></div></div>
    <div id="met" style="position:absolute;top:860px;left:0;width:1080px;text-align:center;opacity:0;">
      <div class="metric" style="color:var(--rose);"><span id="mv">3,000</span><span style="font-size:52px;letter-spacing:0;"> ms</span></div>
      <div class="munit" style="margin-top:14px;">USER STILL WAITS</div></div>
    <div id="one" class="punch" style="position:absolute;top:1120px;left:0;width:1080px;font-size:58px;opacity:0;">QUERY = <span style="color:var(--amber);">1%</span> OF THE WAIT</div>
""", tl=f"""
  pop('#pl1',0.1);
  pop('#pl2',0.5);
  pop('#svc',{at(b,'motong')},30);
  count('#sv',30,10,{at(b,'jadi')},0.8);
  tl.fromTo('#sbar',{{width:600}},{{width:200,duration:0.8,ease:'power2.out'}},{at(b,'jadi')});
  pop('#x3',{at(b,'3')},16);
  pulse('#x3',{at(b,'keren')});
  pop('#tot',{at(b,'antrian')},20);
  tl.fromTo('#tq',{{boxShadow:'0 0 0px #C97373'}},{{boxShadow:'0 0 28px #C97373',duration:0.6}},{at(b,'numpuk')});
  tl.fromTo('#ts',{{scaleX:1}},{{scaleX:0.6,duration:0.6,transformOrigin:'right center'}},{at(b,'numpuk')});
  tl.fromTo('#met',{{opacity:0}},{{opacity:1,duration:0.4}},{at(b,'jadi',3)});
  count('#mv',3000,2980,{at(b,'2')},0.9);
  pop('#one',{at(b,'1')});
""")

# ── B4 · queue eats 99% (payoff) ──────────────────────────────────────
b = "b4_queue"
people = "".join(f'<div id="pp{i}" class="person"></div>' for i in range(12))
BEATS[b] = dict(file="b4-queue.html", body=f"""
    <div id="tag" style="position:absolute;top:70px;left:0;width:1080px;text-align:center;opacity:0;">
      <span class="pill" style="color:var(--amber);border-color:var(--amber);">&#9733; THE KEY POINT</span></div>
    <div id="fill" class="sub" style="position:absolute;top:170px;left:0;width:1080px;opacity:0;font-size:30px;">WHEN THE SYSTEM FILLS UP</div>
    <div id="pl1" style="position:absolute;top:230px;left:0;width:1080px;text-align:center;opacity:0;">
      <span id="notslow" class="punch" style="position:relative;display:inline-block;">NOT SLOW CODE
        <span id="strike" style="position:absolute;left:0;top:50%;width:100%;height:8px;margin-top:-4px;background:var(--rose);"></span></span></div>
    <div id="itsq" class="punch" style="position:absolute;top:330px;left:0;width:1080px;font-size:60px;color:var(--rose);opacity:0;">IT'S THE LINE</div>
    <div id="line" style="position:absolute;top:440px;left:90px;width:900px;height:110px;display:flex;align-items:center;gap:12px;">
      {people}
      <div id="door" class="node" style="margin-left:auto;width:150px;height:110px;opacity:0;"><div class="nlabel" style="color:var(--slate);">SERVER</div></div></div>
    <div id="ql" class="lbl" style="position:absolute;top:570px;left:90px;opacity:0;color:var(--rose);">THE LINE &rarr;</div>
    <div id="big" style="position:absolute;top:620px;left:0;width:1080px;text-align:center;opacity:0;">
      <div style="font-size:230px;font-weight:800;line-height:1;color:var(--rose);letter-spacing:-6px;"><span id="bv">0</span>%</div></div>
    <div id="bigl" class="munit" style="position:absolute;top:880px;left:0;width:1080px;opacity:0;font-size:26px;">OF THE WAIT = STANDING IN LINE</div>
    <div id="cash" style="position:absolute;top:1010px;left:0;width:1080px;text-align:center;opacity:0;">
      <span class="pill" style="color:var(--mint);border-color:var(--mint);">CASHIER 2&times; FASTER</span></div>
    <div id="jam" style="position:absolute;top:1120px;left:0;width:1080px;text-align:center;opacity:0;">
      <span class="pill" style="color:var(--rose);border-color:var(--rose);">DOOR STILL JAMMED &rarr; STILL WAITING</span></div>
""", tl=f"""
  pop('#tag',0.1);
  pop('#fill',{at(b,'sistem')},12);
  tl.fromTo('#door',{{opacity:0}},{{opacity:1,duration:0.5}},{at(b,'sistem')});
  tl.fromTo(['#pp0','#pp1','#pp2','#pp3'],{{opacity:0,x:-30}},{{opacity:1,x:0,duration:0.4,stagger:0.12}},{at(b,'penuh')});
  pop('#pl1',{at(b,'kode')});
  tl.fromTo('#strike',{{scaleX:0,transformOrigin:'left center'}},{{scaleX:1,duration:0.45,ease:'power2.out',transformOrigin:'left center'}},{at(b,'lambat')});
  tl.fromTo(['#pp4','#pp5','#pp6','#pp7','#pp8','#pp9','#pp10','#pp11'],{{opacity:0,x:-30}},{{opacity:1,x:0,duration:0.35,stagger:0.1}},{at(b,'entreanya')});
  pop('#itsq',{at(b,'entreanya')},16);
  tl.fromTo('#ql',{{opacity:0}},{{opacity:1,duration:0.4}},{at(b,'panjang')});
  tl.fromTo('#big',{{opacity:0,scale:0.86}},{{opacity:1,scale:1,duration:0.6,ease:'back.out(1.7)'}},{at(b,'99')});
  count('#bv',0,99,{at(b,'99')},0.8);
  pop('#bigl',{at(b,'berdiri')},12);
  pop('#cash',{at(b,'kasirnya')},16);
  pop('#jam',{at(b,'macet')},16);
""")

# ── B5 · averages lie ─────────────────────────────────────────────────
b = "b5_average"
BEATS[b] = dict(file="b5-average.html", pre="""
  var gw=document.getElementById('gwrap');
  for(var i=0;i<100;i++){var d=document.createElement('div');d.className='gd';d.id='g'+i;
    d.style.left=((i%10)*60)+'px';d.style.top=(Math.floor(i/10)*58)+'px';gw.appendChild(d);}
  var G95=[],G5=[];for(var j=0;j<100;j++){(j<95?G95:G5).push('#g'+j);}
""", body="""
    <div id="pl" style="position:absolute;top:70px;left:0;width:1080px;">
      <div class="punch" id="pl1" style="opacity:0;">DON'T TRUST</div>
      <div class="punch" id="pl2" style="opacity:0;margin-top:4px;color:var(--amber);">THE AVERAGE</div></div>
    <div id="avg" style="position:absolute;top:285px;left:0;width:1080px;text-align:center;opacity:0;">
      <span id="avgt" style="position:relative;display:inline-block;font-size:56px;font-weight:800;color:var(--mint);">AVERAGE = 200 ms
        <span id="avgx" style="position:absolute;left:0;top:50%;width:100%;height:7px;margin-top:-3px;background:var(--rose);"></span></span></div>
    <div id="gwrap" style="position:absolute;top:400px;left:250px;width:580px;height:570px;"></div>
    <div id="labs" style="position:absolute;top:985px;left:0;width:1080px;display:flex;flex-direction:column;align-items:center;gap:10px;">
      <div id="l95" style="opacity:0;font-size:26px;font-weight:700;color:var(--mint);">95 PEOPLE &middot; ~50 ms</div>
      <div id="l5" style="opacity:0;font-size:26px;font-weight:700;color:var(--rose);">5 PEOPLE &middot; 3,000 ms</div></div>
    <div id="tail" style="position:absolute;top:1105px;left:0;width:1080px;text-align:center;opacity:0;">
      <span class="pill" style="color:var(--rose);border-color:var(--rose);">TAIL LATENCY</span></div>
    <div id="pp" style="position:absolute;top:1210px;left:0;width:1080px;display:flex;justify-content:center;align-items:baseline;gap:60px;">
      <div id="p50" style="opacity:0;font-size:46px;font-weight:800;color:var(--dim);">p50 &middot; 50 ms</div>
      <div id="p99" style="opacity:0;font-size:46px;font-weight:800;color:var(--rose);">p99 &middot; 3,000 ms</div></div>
""", tl=f"""
  pop('#pl1',0.1);
  pop('#pl2',0.5);
  pop('#avg',{at(b,'200')},12);
  tl.fromTo('.gd',{{opacity:0}},{{opacity:1,duration:0.5,stagger:0.004}},{at(b,'artinya')});
  tl.to(G95,{{background:'#6EB8A6',duration:0.25,stagger:0.006}},{at(b,'95')});
  pop('#l95',{at(b,'95',1,0.4)},10);
  tl.to(G5,{{background:'#C97373',duration:0.35,stagger:0.08}},{at(b,'5')});
  pop('#l5',{at(b,'3')},10);
  pop('#tail',{at(b,'tail')},12);
  pop('#p50',{at(b,'performance')},12);
  tl.fromTo('#avgx',{{scaleX:0,transformOrigin:'left center'}},{{scaleX:1,duration:0.45,ease:'power2.out',transformOrigin:'left center'}},{at(b,'rata',5)});
  tl.to('#avgt',{{opacity:0.75,duration:0.4}},{at(b,'rata',5,0.3)});
  tl.fromTo('#p99',{{opacity:0,scale:0.85}},{{opacity:1,scale:1,duration:0.5,ease:'back.out(1.7)'}},{at(b,'p99')});
""")

# ── B6 · the 70% CPU puzzle ───────────────────────────────────────────
b = "b6_cpu"
pts = []
for i in range(0, 96):
    rho = i / 100
    q = rho / (1 - rho)
    pts.append(f"{rho*900:.1f},{max(60.0, 520 - q*27):.1f}")
CURVE = "M" + " L".join(pts)
BEATS[b] = dict(file="b6-cpu.html", pre="""
  var crv=document.getElementById('crv');var CL=crv.getTotalLength();
  crv.style.strokeDasharray=CL;crv.style.strokeDashoffset=CL;
""", body=f"""
    <div id="pl" style="position:absolute;top:70px;left:0;width:1080px;">
      <div class="punch" id="pl1" style="opacity:0;">SOMETHING'S ODD</div></div>
    <div id="cpu" style="position:absolute;top:220px;left:90px;width:900px;opacity:0;">
      <div style="display:flex;justify-content:space-between;"><div class="lbl">CPU</div>
        <div style="font-size:34px;font-weight:800;color:var(--mint);"><span id="cv">0</span>%</div></div>
      <div style="position:relative;width:900px;height:46px;border-radius:10px;background:var(--panel);border:2px solid var(--border);margin-top:12px;overflow:hidden;">
        <div id="cf" style="width:0px;height:46px;background:var(--mint);"></div>
        <div id="free" style="position:absolute;left:630px;top:0;width:270px;height:46px;display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:700;color:var(--dim);opacity:0;">30% FREE</div></div></div>
    <div id="chart" style="position:absolute;top:430px;left:90px;width:900px;height:560px;opacity:0;">
      <svg width="900" height="560" viewBox="0 0 900 560" xmlns="http://www.w3.org/2000/svg" style="overflow:visible;">
        <line x1="0" y1="520" x2="900" y2="520" stroke="#2B3D4F" stroke-width="2"/>
        <line x1="0" y1="0" x2="0" y2="520" stroke="#2B3D4F" stroke-width="2"/>
        <line id="m70" x1="630" y1="0" x2="630" y2="520" stroke="#6EB8A6" stroke-width="2" stroke-dasharray="6 8" opacity="0.6"/>
        <line id="lin" x1="0" y1="520" x2="900" y2="330" stroke="#7993A8" stroke-width="4" stroke-dasharray="14 12" opacity="0"/>
        <path id="crv" d="{CURVE}" fill="none" stroke="#C97373" stroke-width="6" stroke-linecap="round"/>
        <circle id="dot70" cx="630" cy="{520-0.7/0.3*27:.1f}" r="12" fill="#C97373" opacity="0"/>
      </svg>
      <div style="position:absolute;top:536px;left:0;width:900px;display:flex;justify-content:space-between;font-size:22px;font-weight:700;color:var(--dim);">
        <span>0%</span><span>CPU &rarr;</span></div>
      <div style="position:absolute;top:536px;left:630px;transform:translateX(-50%);font-size:22px;font-weight:700;color:var(--mint);">70%</div>
      <div style="position:absolute;top:-58px;left:0;font-size:24px;font-weight:700;color:var(--rose);">QUEUE &uarr;</div>
      <div id="linl" style="position:absolute;top:-58px;right:0;display:flex;gap:26px;font-size:22px;font-weight:700;opacity:0;"><span style="color:var(--slate);">- - EXPECTED</span><span style="color:var(--rose);">&mdash; ACTUAL</span></div></div>
    <div id="q" class="punch" style="position:absolute;top:1070px;left:0;width:1080px;font-size:58px;opacity:0;">WHY NOT A<br>STRAIGHT LINE?</div>
    <div id="cta" style="position:absolute;top:1250px;left:0;width:1080px;text-align:center;opacity:0;">
      <span class="pill" style="color:var(--amber);border-color:var(--amber);">NEXT &middot; THE MATH OF QUEUES</span></div>
""", tl=f"""
  pop('#pl1',0.1);
  pop('#cpu',{at(b,'cpu')},12);
  tl.fromTo('#cf',{{width:0}},{{width:630,duration:0.8,ease:'power2.out'}},{at(b,'70')});
  count('#cv',0,70,{at(b,'70')},0.8);
  tl.fromTo('#chart',{{opacity:0}},{{opacity:1,duration:0.4}},{at(b,'antreanya')});
  tl.fromTo('#crv',{{strokeDashoffset:CL}},{{strokeDashoffset:0,duration:1.1,ease:'power2.in'}},{at(b,'antreanya',1,0.1)});
  tl.fromTo('#dot70',{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.4,transformOrigin:'center center'}},{at(b,'meledak')});
  tl.fromTo('#free',{{opacity:0}},{{opacity:1,duration:0.45}},{at(b,'sisa')});
  tl.fromTo('#lin',{{opacity:0}},{{opacity:0.9,duration:0.6}},{at(b,'pelan')});
  tl.fromTo('#linl',{{opacity:0}},{{opacity:1,duration:0.4}},{at(b,'pelan',1,0.2)});
  pulse('#crv',{at(b,'melonjak')});
  pop('#q',{at(b,'jawabannya')});
  pop('#cta',{at(b,'sesi')},16);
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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 02 — WHERE DOES THE TIME GO?")
    p = p.replace(">SESSION 01<", ">SESSION 02<").replace("SESSION 01", "SESSION 02")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-02-id"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-02-id']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 02 · VO-ID · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-02-{t["id"]}"\n'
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
