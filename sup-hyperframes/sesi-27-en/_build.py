"""Sesi 27 EN visual builder.
Generates:
  compositions/b0-hook.html .. b6-cliff.html
  index.html (master timeline, total from timing.json)

Topic: Message Queue, Backpressure & DLQ (VO-EN)
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_REF = "D:/SYSTEM-UNDER-PRESSURE/sup-hyperframes/sesi-26-id"

WORDS_FILE = os.path.join(HERE, "vo", "words-en.json")
WORDS = json.load(open(WORDS_FILE, encoding="utf-8")) if os.path.exists(WORDS_FILE) else {}


def norm(s):
    return re.sub(r"[^\w]", "", s.lower())


def at(beat, token, n=1, off=0.0):
    """Resolve EN Mimo [timestamp, word] tokens from words-en.json."""
    k = 0
    t_tgt = norm(token)
    data = WORDS.get(beat, {})
    tokens = data.get("words", []) if isinstance(data, dict) else data
    for item in tokens:
        start, word = item[0], item[1]
        if norm(word) == t_tgt:
            k += 1
            if k == n:
                return round(float(start) + off, 2)
    raise KeyError(f"Missing anchor: {beat}.{token} occurrence {n}")


# Layout templates
HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700;800&display=swap" rel="stylesheet">
<style>
  :root{--bg:#090D12;--panel:#0F1720;--panel2:#141E28;--border:#1C2936;--border2:#2B3D4F;
        --txt:#E8E8E8;--dim:#8A9BB0;--ink3:#5A6E7C;
        --mint:#6EB8A6;--amber:#D4B78A;--slate:#7993A8;--lav:#B8A1D9;--rose:#C97373;}
  *,*::before,*::after{box-sizing:border-box;margin:0;padding:0;}
  html,body{width:1080px;height:1660px;overflow:hidden;background:var(--bg);
            font-family:'JetBrains Mono',monospace;color:var(--txt);}
  .world{position:absolute;inset:0;width:1080px;height:1660px;transform-origin:center center;}
  canvas.bgl{position:absolute;inset:0;width:1080px;height:1660px;}
  .glow{position:absolute;bottom:0;left:0;width:100%;height:420px;pointer-events:none;
        background:radial-gradient(ellipse 80% 60% at 50% 100%,rgba(110,184,166,0.11) 0%,transparent 70%);}
  .punch{font-size:76px;font-weight:800;line-height:1.08;letter-spacing:-1px;text-align:center;}
  .sub{font-size:26px;color:var(--dim);letter-spacing:2px;text-align:center;}
  .metric{font-size:132px;font-weight:800;line-height:1;letter-spacing:-2px;}
  .munit{font-size:23px;font-weight:700;color:var(--slate);letter-spacing:3px;text-align:center;}
  .node{background:var(--panel);border:2px solid var(--border);border-radius:18px;
        display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;}
  .nlabel{font-size:23px;font-weight:700;letter-spacing:1px;}
  .nval{font-size:30px;font-weight:800;}
  .iconwrap{background:rgba(255,255,255,0.04);border-radius:10px;padding:10px;display:flex;}
  .pill{display:inline-block;padding:13px 30px;border-radius:40px;font-size:23px;font-weight:700;
        border:2px solid;letter-spacing:1px;}
  .lbl{font-size:24px;font-weight:700;letter-spacing:2px;color:var(--dim);}
  .row{position:absolute;left:90px;width:900px;height:160px;display:flex;flex-direction:row;
       align-items:center;justify-content:flex-start;gap:30px;padding:0 36px;opacity:0;}
  .chip{width:14px;height:96px;border-radius:7px;}
  .rt{font-size:38px;font-weight:800;}
  .rs{font-size:24px;color:var(--dim);margin-top:6px;letter-spacing:1px;}
  .gridbox{display:grid;grid-template-columns:1fr 1fr;gap:12px;width:100%;}
  .fieldpill{background:rgba(255,255,255,0.03);border:1px solid var(--border);border-radius:8px;padding:8px 16px;font-size:20px;font-family:'JetBrains Mono',monospace;}
</style>
</head>
<body>
"""

SHELL = """<template data-composition-id="sup-sesi-27-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-27-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-27-@ID@']=tl;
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

AMB = """  var gc=document.getElementById('grid'),gx=gc.getContext('2d');
  gx.strokeStyle='rgba(121,147,168,0.05)';gx.lineWidth=1;
  for(var x=0;x<=1080;x+=60){gx.beginPath();gx.moveTo(x,0);gx.lineTo(x,1660);gx.stroke();}
  for(var y=0;y<=1660;y+=60){gx.beginPath();gx.moveTo(0,y);gx.lineTo(1080,y);gx.stroke();}
  var dc=document.getElementById('dust'),dx=dc.getContext('2d');
  var pts=[];var sd=233;
  function rnd(){sd=(sd*9301+49297)%233280;return sd/233280;}
  for(var i=0;i<45;i++){pts.push({x:rnd()*1080,y:rnd()*1660,r:rnd()*1.8+0.6,a:rnd()*0.28+0.08,vy:rnd()*0.2+0.08});}
  function drawD(){dx.clearRect(0,0,1080,1660);
    for(var i=0;i<pts.length;i++){var p=pts[i];dx.fillStyle='rgba(110,184,166,'+p.a+')';
      dx.beginPath();dx.arc(p.x,p.y,p.r,0,Math.PI*2);dx.fill();p.y-=p.vy;if(p.y<0)p.y=1660;}
    requestAnimationFrame(drawD);}
  drawD();"""

TICK = """  var tick=0;function cam(){tick+=0.015;
    var bx=Math.sin(tick*0.8)*2.0;var by=Math.cos(tick*0.6)*2.0;
    world.style.transform='translate3d('+bx+'px,'+by+'px,0)';
    requestAnimationFrame(cam);}
  cam();
"""

MINT = "var(--mint)"
AMBER = "var(--amber)"
ROSE = "var(--rose)"
SLATE = "var(--slate)"
LAV = "var(--lav)"


def POP(sel, t, y=24):
    return f"  pop('{sel}',{t},{y});\n"


def PULSE(sel, t):
    return f"  pulse('{sel}',{t});\n"


def FADE(sel, t, d=0.5):
    return f"  tl.fromTo('{sel}',{{opacity:0}},{{opacity:1,duration:{d}}},{t});\n"


def COUNT(sel, a, b_, t, d=0.9, suf=""):
    return f"  count('{sel}',{a},{b_},{t},{d},'{suf}');\n"


def SHAKE(sel, t):
    return f"  tl.to('{sel}',{{x:10,duration:0.07,yoyo:true,repeat:5,ease:'sine.inOut'}},{t});\n"


def FILL(sel, t, d=0.8):
    return f"  tl.fromTo('{sel}',{{scaleX:0}},{{scaleX:1,duration:{d},ease:'power2.out',transformOrigin:'left center'}},{t});\n"


def title(l1, l2, c2="var(--mint)", fs1=62, fs2=54):
    return (
        f'    <div style="position:absolute;top:60px;left:0;width:1080px;text-align:center;">\n'
        f'      <div class="punch" id="pl1" style="opacity:0;font-size:{fs1}px;">{l1}</div>\n'
        f'      <div class="punch" id="pl2" style="opacity:0;margin-top:6px;color:{c2};font-size:{fs2}px;">{l2}</div></div>\n'
    )


def pills(top, items):
    spans = "".join(
        f'<span id="{i}" class="pill" style="opacity:0;color:{c};border-color:{c};">{t}</span>'
        for i, t, c in items
    )
    return (
        f'    <div style="position:absolute;top:{top}px;left:0;width:1080px;display:flex;'
        f'justify-content:center;gap:20px;">{spans}</div>\n'
    )


def card(id_, top, left, w, h, label, value, sub, color, vid=None):
    vid_attr = f' id="{vid}"' if vid else ""
    return (
        f'    <div id="{id_}" class="node" style="position:absolute;top:{top}px;left:{left}px;'
        f'width:{w}px;height:{h}px;opacity:0;">\n'
        f'      <div class="lbl">{label}</div>\n'
        f'      <div{vid_attr} style="font-size:52px;font-weight:800;color:{color};">{value}</div>\n'
        f'      <div class="rs">{sub}</div></div>\n'
    )


def row2(id_, top, h, color, head, sub, right="", rid="", rcolor=MINT, fs=32):
    r = (
        f'<div id="{rid}" style="margin-left:auto;font-size:30px;font-weight:800;color:{rcolor};opacity:0;">{right}</div>'
        if right
        else ""
    )
    return (
        f'    <div id="{id_}" class="node row" style="top:{top}px;height:{h}px;">\n'
        f'<div class="chip" style="background:{color};height:{h - 40}px;"></div>\n'
        f'<div><div class="rt" style="font-size:{fs}px;">{head}</div><div class="rs">{sub}</div></div>{r}</div>\n'
    )


def metric(id_, top, text, unit, color, size=None, vid=None, cls="punch"):
    fs = f"font-size:{size}px;" if size else ""
    v = f' id="{vid}"' if vid else ""
    return (
        f'    <div id="{id_}" style="position:absolute;top:{top}px;left:0;width:1080px;text-align:center;opacity:0;">\n'
        f'      <div class="{cls}"{v} style="color:{color};{fs}">{text}</div>\n'
        f'      <div class="munit" style="margin-top:14px;">{unit}</div></div>\n'
    )


def codebox(id_, top, text, color=SLATE, fs=30):
    return (
        f'    <div id="{id_}" class="node" style="position:absolute;top:{top}px;left:90px;width:900px;height:90px;opacity:0;'
        f'display:flex;align-items:center;justify-content:center;box-sizing:border-box;">\n'
        f'<div class="rt" style="font-size:{fs}px;color:{color};">{text}</div></div>\n'
    )


def bar_track(id_, top, label, fill_pct, color, w=900, h=38):
    return (
        f'    <div id="{id_}" style="position:absolute;top:{top}px;left:90px;width:{w}px;opacity:0;">\n'
        f'      <div class="rs" style="margin-bottom:6px;">{label}</div>\n'
        f'      <div style="width:100%;height:{h}px;background:var(--panel);border:1px solid var(--border);border-radius:6px;overflow:hidden;">\n'
        f'        <div id="{id_}f" style="width:{fill_pct}%;height:100%;background:{color};border-radius:5px;transform-origin:left center;transform:scaleX(0);"></div>\n'
        f'      </div></div>\n'
    )


# ─────────────── Anchors ───────────────
LANG = "en"

# Tokens are the measured Mimo transcript, including its known phonetic splits.
AN = {
    "b0_hook": dict(user=("user",1), button=("button",1), fifteen=("15",1), seconds=("seconds",1), pdf=("pdf",1), warehouses=("warehouses",1), emails=("three",1), synchronous=("synchronous",1), asynchronous=("asynchronous",1), twenty=("20",1), milliseconds=("milliseconds",1)),
    "b1_broker": dict(two=("two",1), broker=("broker",1), rabbitmq=("ravimam",1), queue=("queue",1), worker=("worker",1), deleted=("deleted",1), kafka=("kafka",1), log=("log",1), offset=("offset",1)),
    "b2_lag": dict(metric=("metric",1), five=("5",1), thousand=("1",1), forty=("40",1), buried=("buried",1)),
    "b3_backpressure": dict(apply=("apply",1), gasping=("gasping",1), brake=("brake",1), upstream=("upstream",1), producer=("producer",1), flood=("flawed",1)),
    "b4_dlq": dict(beware=("beware",1), poison=("poison",1), crash=("crash",1), three=("three",1), failed=("failed",1), dead=("dead",1), queue=("queue",1), manually=("manually",1)),
    "b5_rules": dict(three=("three",1), idempotent=("first",1), one=("one",1), monitor=("monitor",1), lag=("lag",1), dlq=("dlq",1), alert=("alert",1)),
    "b6_teaser": dict(message=("message",1), queue=("queue",1), absorber=("absorber",1), spikes=("spikes",1), bot=("bot",1), session=("session",1), twenty=("28",1), rate=("rate",1), bucket=("bucket",1)),
}


def X(beat, key, off=0.0):
    val = AN[beat][key]
    token, n = (val, 1) if isinstance(val, str) else val
    return at(beat, token, n, off)


ORDER = [
    "b0_hook", "b1_broker", "b2_lag", "b3_backpressure",
    "b4_dlq", "b5_rules", "b6_teaser",
]

BEATS = {}

# b0 — synchronous hot path vs background work
b = "b0_hook"
BEATS[b] = dict(
    file="b0-hook.html",
    body=title("DON'T HOLD THE USER", "20ms HOT PATH → 202 ACCEPTED", "var(--mint)", 62, 48)
    + codebox("cd0", 210, "PAYMENT CONFIRMED NOW · HEAVY WORK GOES ASYNC", MINT, 26)
    + row2("r0", 340, 115, MINT, "HOT PATH: PAYMENT", "Verify balance · write transaction", "20ms", "r0v", MINT, 28)
    + row2("r1", 485, 115, AMBER, "MESSAGE QUEUE", "OrderCreated enters the broker", "BUFFERED", "r1v", AMBER, 28)
    + row2("r2", 630, 115, SLATE, "BACKGROUND WORKERS", "PDF · stock · 3 emails", "NO WAIT", "r2v", SLATE, 28)
    + metric("met", 795, "202 ACCEPTED", "USER CONTINUES · WORK COMPLETES IN THE BACKGROUND", MINT, 82, cls="metric")
    + pills(950, [("p0", "PAY NOW", MINT), ("p1", "QUEUE EVENT", AMBER), ("p2", "WORK LATER", SLATE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b,"button"),20)
    + POP("#r0", X(b,"user"),20) + FADE("#r0v", X(b,"twenty"),.3)
    + POP("#r1", X(b,"synchronous"),20) + FADE("#r1v", X(b,"asynchronous"),.3)
    + POP("#r2", X(b,"pdf"),20) + FADE("#r2v", X(b,"emails"),.3)
    + FADE("#met", X(b,"twenty"),.45)
    + POP("#p0",X(b,"button"),14)+POP("#p1",X(b,"synchronous"),14)+POP("#p2",X(b,"asynchronous"),14),
)

# b1 — broker contrast
b = "b1_broker"
BEATS[b] = dict(
    file="b1-broker.html",
    body=title("KAFKA VS RABBITMQ", "LOG REPLAY OR TASK QUEUE?", "var(--amber)", 60, 48)
    + codebox("cd0",210,"TWO BROKER MODELS · DIFFERENT DELIVERY CONTRACTS",AMBER,25)
    + card("c0",335,90,420,210,"RABBITMQ","ACK → DELETE","TASK DISTRIBUTION",AMBER,vid="c0v")
    + card("c1",335,570,420,210,"KAFKA","OFFSET → REPLAY","APPEND-ONLY LOG",MINT,vid="c1v")
    + row2("r0",830,115,AMBER,"QUEUE-BASED BROKER","Worker receives one message · ACK removes it","MAILBOX", "r0v", AMBER,25)
    + row2("r1",970,115,MINT,"LOG-BASED BROKER","Consumer groups replay from any offset","TIME MACHINE", "r1v", MINT,25)
    + pills(1120,[("p0","TASK ROUTING",AMBER),("p1","EVENT REPLAY",MINT)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0",X(b,"two"),20)
    + POP("#c0",X(b,"rabbitmq"),20)+FADE("#c0v",X(b,"deleted"),.3)
    + POP("#r0",X(b,"queue"),20)+FADE("#r0v",X(b,"worker"),.3)
    + POP("#c1",X(b,"kafka"),20)+FADE("#c1v",X(b,"log"),.3)
    + POP("#r1",X(b,"offset"),20)+FADE("#r1v",X(b,"offset"),.3)
    + POP("#p0",X(b,"deleted"),14)+POP("#p1",X(b,"offset"),14),
)

# b2 — consumer lag
b = "b2_lag"
BEATS[b] = dict(
    file="b2-lag.html",
    body=title("CONSUMER LAG ALERT", "PRODUCED − PROCESSED = BACKLOG", "var(--rose)", 58, 46)
    + codebox("cd0",210,"LAG = LATEST PRODUCED OFFSET − CONSUMER OFFSET",ROSE,25)
    + card("c0",340,90,420,175,"PRODUCER","5,000/s","EVENT INGRESS",ROSE,vid="c0v")
    + card("c1",340,570,420,175,"CONSUMER","1,000/s","PROCESSING RATE",MINT,vid="c1v")
    + bar_track("bar0",570,"PRODUCER INGRESS: 5,000 EVENTS / SECOND",100,ROSE)
    + bar_track("bar1",655,"CONSUMER DRAIN: 1,000 EVENTS / SECOND",20,MINT)
    + metric("met",790,"40,000 LAG","UNPROCESSED BACKLOG · SYSTEM IS BEING BURIED",ROSE,88,cls="metric")
    + pills(950,[("p0","5K IN",ROSE),("p1","1K OUT",MINT),("p2","LAG RISING",ROSE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0",X(b,"metric"),20)
    + POP("#c0",X(b,"five"),20)+FADE("#c0v",X(b,"five"),.3)
    + POP("#c1",X(b,"thousand"),20)+FADE("#c1v",X(b,"thousand"),.3)
    + FADE("#bar0",X(b,"five"),.3)+FILL("#bar0f",X(b,"five")+.2,.7)
    + FADE("#bar1",X(b,"thousand"),.3)+FILL("#bar1f",X(b,"thousand")+.2,.7)
    + FADE("#met",X(b,"forty"),.45)
    + POP("#p0",X(b,"five"),14)+POP("#p1",X(b,"thousand"),14)+POP("#p2",X(b,"buried"),14),
)

# b3 — backpressure
b = "b3_backpressure"
BEATS[b] = dict(
    file="b3-bp.html",
    body=title("SIGNAL BACKPRESSURE", "DOWNSTREAM SENDS THE BRAKE", "var(--amber)", 60, 48)
    + codebox("cd0",210,"OVERWHELMED CONSUMER → SLOW THE PRODUCER",AMBER,28)
    + row2("r0",365,120,ROSE,"CONSUMER OVERLOAD","Downstream starts gasping","QUEUE FULL", "r0v", ROSE,28)
    + row2("r1",515,120,AMBER,"BRAKE SIGNAL UPSTREAM","Backpressure returns to producer","SLOW DOWN", "r1v", AMBER,28)
    + row2("r2",665,120,MINT,"FLOW RATE ADAPTS","Producer stops flooding consumer","CONTROLLED", "r2v", MINT,28)
    + metric("met",840,"FLOW CONTROL","NO UNBOUNDED FLOOD INTO A STALLED CONSUMER",AMBER,78,cls="metric")
    + pills(990,[("p0","OVERLOAD",ROSE),("p1","BRAKE",AMBER),("p2","ADAPT",MINT)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0",X(b,"apply"),20)
    + POP("#r0",X(b,"gasping"),20)+FADE("#r0v",X(b,"gasping")+.3,.3)
    + POP("#r1",X(b,"brake"),20)+FADE("#r1v",X(b,"producer")+.3,.3)
    + POP("#r2",X(b,"upstream"),20)+FADE("#r2v",X(b,"flood")+.3,.3)
    + FADE("#met",X(b,"flood"),.45)
    + POP("#p0",X(b,"gasping"),14)+POP("#p1",X(b,"brake"),14)+POP("#p2",X(b,"flood"),14),
)

# b4 — poison pill to DLQ
b = "b4_dlq"
BEATS[b] = dict(
    file="b4-dlq.html",
    body=title("DEAD LETTER QUEUE", "QUARANTINE THE POISON PILL", "var(--rose)", 60, 48)
    + codebox("cd0",210,"MALFORMED PAYLOAD → 3 FAILED RETRIES → DLQ",ROSE,27)
    + row2("r0",370,115,ROSE,"POISON PILL","Malformed payload crashes worker in a loop","CRASH LOOP", "r0v", ROSE,27)
    + row2("r1",510,115,AMBER,"RETRY 3 TIMES","Failure threshold reached","3× FAILED", "r1v", AMBER,27)
    + row2("r2",650,115,MINT,"MOVE TO DLQ","Main queue keeps flowing","ISOLATED", "r2v", MINT,27)
    + metric("met",825,"DLQ", "ENGINEERS INSPECT THE BAD MESSAGE MANUALLY", MINT, 98, cls="metric")
    + pills(970,[("p0","POISON PILL",ROSE),("p1","3× RETRY",AMBER),("p2","QUARANTINE",MINT)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0",X(b,"poison"),20)
    + POP("#r0",X(b,"crash"),20)+FADE("#r0v",X(b,"crash")+.3,.3)
    + POP("#r1",X(b,"three"),20)+FADE("#r1v",X(b,"failed")+.3,.3)
    + POP("#r2",X(b,"dead"),20)+FADE("#r2v",X(b,"queue")+.3,.3)
    + FADE("#met",X(b,"manually"),.45)
    + POP("#p0",X(b,"poison"),14)+POP("#p1",X(b,"three"),14)+POP("#p2",X(b,"dead"),14),
)

# b5 — safe async checklist
b = "b5_rules"
BEATS[b] = dict(
    file="b5-rules.html",
    body=title("SAFE ASYNC RULES", "3 CHECKS BEFORE YOU SHIP", "var(--mint)", 62, 48)
    + codebox("cd0",210,"IDEMPOTENCY · LAG MONITORING · DLQ ALERTING",MINT,27)
    + row2("r0",380,115,MINT,"1. IDEMPOTENT CONSUMER","Same message twice → one result","1 RESULT", "r0v", MINT,27)
    + row2("r1",520,115,AMBER,"2. MONITOR CONSUMER LAG","Detect backlog in real time","WATCH LAG", "r1v", AMBER,27)
    + row2("r2",660,115,ROSE,"3. SEPARATE DLQ ALERT","Inspect failures before they spread","ALERT", "r2v", ROSE,27)
    + metric("met",835,"3 RULES","SAFE EVENT CONSUMPTION",MINT,90,cls="metric")
    + pills(985,[("p0","IDEMPOTENT",MINT),("p1","LAG",AMBER),("p2","DLQ ALERT",ROSE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0",X(b,"three"),20)
    + POP("#r0",X(b,"idempotent"),20)+FADE("#r0v",X(b,"one")+.3,.3)
    + POP("#r1",X(b,"monitor"),20)+FADE("#r1v",X(b,"lag")+.3,.3)
    + POP("#r2",X(b,"dlq"),20)+FADE("#r2v",X(b,"alert")+.3,.3)
    + FADE("#met",X(b,"alert")+.25,.45)
    + POP("#p0",X(b,"idempotent"),14)+POP("#p1",X(b,"monitor"),14)+POP("#p2",X(b,"alert"),14),
)

# b6 — recap and teaser session 28
b = "b6_teaser"
BEATS[b] = dict(
    file="b6-teaser.html",
    body=title("SHOCK ABSORBER READY", "MESSAGE QUEUE KEEPS USERS MOVING", "var(--mint)", 58, 44)
    + codebox("cd0",210,"SPIKES BUFFERED · USER SCREEN STAYS FAST",MINT,28)
    + pills(350,[("p0","ASYNC DECOUPLING",MINT),("p1","LAG HEALTH",AMBER)])
    + row2("r0",455,125,ROSE,"NEXT THREAT: BOT FLOOD","Millions of hostile requests at the front gate","RATE LIMIT?", "r0v", ROSE,27)
    + metric("cta",655,"NEXT · SESSION 28","RATE LIMITING & TOKEN BUCKET",AMBER,82)
    + pills(865,[("p2","BLOCK THE FLOOD",ROSE),("p3","TOKEN BUCKET",AMBER)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0",X(b,"queue"),20)
    + POP("#p0",X(b,"absorber"),14)+POP("#p1",X(b,"spikes"),14)
    + POP("#r0",X(b,"bot"),20)+FADE("#r0v",X(b,"bot")+.3,.3)
    + FADE("#cta",X(b,"session"),.5)+PULSE("#cta",X(b,"twenty"))
    + POP("#p2",X(b,"rate"),14)+POP("#p3",X(b,"bucket"),14),
)

def build():
    os.makedirs(os.path.join(HERE, "compositions"), exist_ok=True)
    timing_file = os.path.join(HERE, "timing.json")
    timing = json.load(open(timing_file, encoding="utf-8"))

    for i, name in enumerate(ORDER):
        bid = f"b{i}"
        spec = BEATS[name]
        html = (
            HEAD
            + SHELL.replace("@ID@", bid)
            .replace("@N@", str(i + 1))
            .replace("@BODY@", spec["body"])
            .replace("@AMB@", AMB.replace("var sd=233", f"var sd={233 + i*97}"))
            .replace("@PRE@", spec.get("pre", ""))
            .replace("@TL@", spec["tl"])
            .replace("@TICK@", TICK)
        )
        open(os.path.join(HERE, "compositions", spec["file"]), "w", encoding="utf-8").write(html)
        print(f"  compositions/{spec['file']}")

    total = round(timing[-1]["start"] + timing[-1]["dur"], 2)

    # Print cue summary
    for i, name in enumerate(ORDER):
        t = timing[i]
        # find last cue time in the tl string
        import re as _re
        nums = [float(m) for m in _re.findall(r"(?:pop|fromTo|pulse|count)\('[^']+',\s*([\d.]+)", BEATS[name]["tl"])]
        last_cue = max(nums) if nums else 0
        pct = round(last_cue / t["vo"] * 100, 1) if t["vo"] > 0 else 0
        print(f"  {name}: start={t['start']} window={t['dur']} vo={t['vo']} last_cue={last_cue} ({pct}%)")

    return timing, round(total, 2)


def build_parent(timing, total):
    ref_idx = open(os.path.join(SRC_REF, "index.html"), encoding="utf-8").read()
    p = ref_idx
    p = p.replace("SESSION 26 — RETRY STORM, BACKOFF & JITTER", "SESSION 27 — MESSAGE QUEUE, BACKPRESSURE & DLQ")
    p = p.replace(">SESSION 26<", ">SESSION 27<").replace("SESSION 26", "SESSION 27")
    p = p.replace('data-composition-id="sup-sesi-26-id"', 'data-composition-id="sup-sesi-27-en"')
    p = p.replace("window.__timelines['sup-sesi-26-id']", "window.__timelines['sup-sesi-27-en']")
    p = p.replace("sup-sesi-26-b", "sup-sesi-27-b")
    p = re.sub(r'data-duration="[\d.]+"', f'data-duration="{total}"', p)
    p = re.sub(r'duration:\s*[\d.]+', f'duration: {total}', p)
    p = re.sub(
        r"<!-- SYSTEM UNDER PRESSURE.*?-->",
        "<!-- SYSTEM UNDER PRESSURE · SESSION 27 · VO-EN · cues from Whisper word timestamps -->",
        p,
        flags=re.S,
    )

    # Replace scenes
    i = p.find('<div id="scene-b0"')
    root_close = p.rfind('</div><!-- #root -->')

    file_map = {
        "b0": "b0-hook.html", "b1": "b1-broker.html", "b2": "b2-lag.html",
        "b3": "b3-bp.html", "b4": "b4-dlq.html", "b5": "b5-rules.html", "b6": "b6-teaser.html",
    }
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n'
        f'       data-composition-id="sup-sesi-27-{t["id"]}"\n'
        f'       data-start="{t["start"]}" data-duration="{t["dur"]}" data-track-index="2"\n'
        f'       data-composition-src="compositions/{file_map[t["id"]]}"\n'
        f'       style="position:absolute;top:180px;left:0;width:1080px;height:1660px;">\n'
        f'  </div>\n\n  '
        for t in timing
    )

    p = p[:i] + scenes + "\n" + p[root_close:]

    # Update dot starts
    for k, t in enumerate(timing):
        p = re.sub(r"(getElementById\('d%d'\),\s*start:)[\d.]+" % k, lambda m, t_=t: f"{m.group(1)}{t_['start']}", p)

    # Fix arrow function for duration
    p = re.sub(r"=>\s*[\d.]+", f"=> {total}", p)

    # Replace stale composition file references
    p = p.replace("b0-hook.html", "b0-hook.html")  # same name
    p = p.replace("b1-broker.html", "b1-broker.html")
    p = p.replace("b2-lag.html", "b2-lag.html")
    p = p.replace("b3-bp.html", "b3-bp.html")
    p = p.replace("b4-dlq.html", "b4-dlq.html")
    p = p.replace("b5-rules.html", "b5-rules.html")
    p = p.replace("b6-teaser.html", "b6-teaser.html")  # same name

    # Verify no sesi-26 references remain
    remaining = [m.start() for m in re.finditer(r"sesi-26", p)]
    if remaining:
        print(f"WARNING: {len(remaining)} 'sesi-26' references remain in index.html")

    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(p)
    print(f"  index.html ({total}s)")


if __name__ == "__main__":
    tm, total = build()
    build_parent(tm, total)
    print("TOTAL:", total, "s")