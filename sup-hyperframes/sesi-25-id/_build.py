"""Sesi 25 ID visual builder.
Generates:
  compositions/b0-hook.html .. b6-cliff.html
  index.html (master timeline, total: 169.54s)
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_REF = "D:/SYSTEM-UNDER-PRESSURE/sup-hyperframes/sesi-24-id"

WORDS_FILE = os.path.join(HERE, "vo", "words-id.json")
WORDS = json.load(open(WORDS_FILE, encoding="utf-8")) if os.path.exists(WORDS_FILE) else {}


def norm(s):
    return re.sub(r"[^\w]", "", s.lower())


def at(beat, token, n=1, off=0.0):
    k = 0
    t_tgt = norm(token)
    for item in WORDS.get(beat, []):
        if norm(item["word"]) == t_tgt:
            k += 1
            if k == n:
                return round(item["start"] + off, 2)
    return round(off, 2)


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

SHELL = """<template data-composition-id="sup-sesi-25-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-25-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-25-@ID@']=tl;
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
  drawD();
"""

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


AN = {
    "b0_hook": dict(
        envoys=("envoys", 1),
        pembayaran=("pembayaran", 1),
        sepuluh=("10", 1),
        meruntuhkan=("meruntuhkan", 1),
        duapuluh=("20", 1),
        dua=("2", 1),
        domino=("domino", 1),
        cascading=("cascading", 1),
    ),
    "b1_starve": dict(
        trade=("trade", 1),
        starvation=("starvation", 1),
        order=("order", 1),
        payment=("payment", 1),
        worker=("worker", 1),
        blocking=("blocking", 1),
        duaratus1=("200", 1),
        terkunci=("terkunci", 1),
        membeku=("membeku", 1),
        gateway=("gateway", 1),
        error504=("504", 1),
    ),
    "b2_timeout": dict(
        pertama=("pertama", 1),
        sla=("sla", 1),
        feilfast=("velfas", 1),
        menggantung=("menggantung", 1),
        limaratus=("500", 1),
        tidakcukup=("cukup", 1),
        ribuan=("ribuan", 1),
        menghujani=("menghujani", 1),
        downstream=("downstream", 1),
        pulih=("pulih", 1),
    ),
    "b3_breaker": dict(
        circuit=("circuit", 1),
        sekring=("sekring", 1),
        tiga=("3", 1),
        status1=("status", 1),
        close=("close", 1),
        open1=("open", 1),
        nolmdt=("0", 1),
        fallback=("fallback", 1),
        half=("half", 1),
        open2=("open", 2),
        probe=("probe", 1),
        menutup=("menutup", 1),
    ),
    "b4_bulkhead": dict(
        kedua=("kedua", 1),
        bulkhead=("bulkhead", 1),
        kapal=("kapal", 1),
        limapuluh=("50", 1),
        katalog=("katalog", 1),
        sepuluh=("10", 1),
        notifikasi=("notifikasi", 1),
        macet=("macet", 1),
        terisolasi=("terisolasi", 1),
        empatpuluh=("40", 1),
        gangguan=("gangguan", 1),
    ),
    "b5_test": dict(
        tester=("tester", 1),
        empat=("4", 1),
        checklist=("checklist", 1),
        satu=("1", 1),
        open1=("open", 1),
        tiga=("3", 1),
        latensi1=("latensi", 1),
        dua=("2", 1),
        open2=("open", 2),
        duamdt=("2", 2),
        tiga2=("3", 2),
        half=("half", 1),
        empat2=("4", 2),
        bulkhead=("bulkhead", 1),
    ),
    "b6_cliff": dict(
        circuit=("circuit", 1),
        bulkhead=("bulkhead", 1),
        sepuluh=("10", 1),
        retry=("retry", 1),
        storm=("storm", 1),
        jitter=("jitter", 1),
        sesi=("sesi", 1),
        duapuluhenam=("26", 1),
    ),
}


def X(beat, key, off=0.0):
    val = AN[beat][key]
    token, n = (val, 1) if isinstance(val, str) else val
    return at(beat, token, n, off)


ORDER = [
    "b0_hook",
    "b1_starve",
    "b2_timeout",
    "b3_breaker",
    "b4_bulkhead",
    "b5_test",
    "b6_cliff",
]

BEATS = {}

# ── B0 · hook: 1 slow service, entire cluster crashes ──────────
b = "b0_hook"
BEATS[b] = dict(
    file="b0-hook.html",
    body=title("CASCADING FAILURE", "SATU SERVICE LAMBAT, SEMUA MATI", "var(--rose)", 62, 54)
    + codebox("cd0", 210, "PAYMENT DELAY: 10 SECONDS &rarr; 20 SERVERS CRASHED", ROSE, 28)
    + row2("r1", 330, 115, ROSE, "DOWNSTREAM LATENCY SPIKE", "Payment gateway melambat 10 detik", "10s DELAY", "r1v", ROSE, 28)
    + row2("r2", 465, 115, AMBER, "THREAD EXHAUSTION", "Order Service kehabisan worker thread", "200 THREADS", "r2v", AMBER, 28)
    + row2("r3", 600, 115, ROSE, "PLATFORM-WIDE COLLAPSE", "API Gateway menumpuk antrean &middot; HTTP 504", "504 TIMEOUT", "r3v", ROSE, 28)
    + metric("met", 745, "DOMINO CRASH", "CASCADING FAILURE CHAIN", ROSE, 92, cls="metric")
    + pills(890, [("p0", "1 SERVICE SLOW", ROSE), ("p1", "20 SERVERS CRASH", AMBER), ("p2", "CASCADING FAILURE", ROSE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "envoys"), 20)
    + POP("#r1", X(b, "pembayaran"), 20) + FADE("#r1v", X(b, "sepuluh"), 0.3)
    + POP("#r2", X(b, "meruntuhkan"), 20) + FADE("#r2v", X(b, "duapuluh"), 0.3)
    + POP("#r3", X(b, "dua"), 20) + FADE("#r3v", X(b, "dua") + 0.3, 0.3)
    + FADE("#met", X(b, "domino"), 0.45)
    + POP("#p0", X(b, "sepuluh"), 14) + POP("#p1", X(b, "meruntuhkan"), 14) + POP("#p2", X(b, "cascading"), 14),
)

# ── B1 · starve: thread starvation mechanism ─────────────────────
b = "b1_starve"
BEATS[b] = dict(
    file="b1-starve.html",
    body=title("THREAD STARVATION", "200 WORKER THREADS LOCKED", "var(--amber)", 64, 52)
    + codebox("cd0", 210, "ORDER SERVICE &rarr; PAYMENT SERVICE (BLOCKING I/O)", SLATE, 28)
    + card("c0", 330, 90, 280, 170, "ACTIVE REQUESTS", "200/200", "POOL SATURATED", ROSE, vid="c0v")
    + card("c1", 330, 400, 280, 170, "WORKER THREADS", "WAITING", "BLOCKING I/O", AMBER, vid="c1v")
    + card("c2", 330, 710, 280, 170, "GATEWAY STATUS", "504", "TIMEOUT MELUAP", ROSE, vid="c2v")
    + row2("r1", 530, 130, ROSE, "CATASTROPHIC FREEZE", "Semua thread tertahan &middot; tidak ada yang menerima order baru", "FROZEN", "r1v", ROSE, 28)
    + metric("met", 695, "100% BLOCKED", "THREAD POOL DEPLETED &middot; ENTIRE SYSTEM UNRESPONSIVE", ROSE, 92, cls="metric")
    + pills(890, [("p0", "BLOCKING I/O", AMBER), ("p1", "200 THREADS LOCKED", ROSE), ("p2", "ERROR 504", ROSE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "trade"), 20)
    + POP("#c0", X(b, "duaratus1"), 20)
    + POP("#c1", X(b, "blocking"), 20)
    + POP("#c2", X(b, "gateway"), 20)
    + POP("#r1", X(b, "terkunci"), 20) + FADE("#r1v", X(b, "membeku"), 0.3)
    + FADE("#met", X(b, "error504"), 0.45)
    + POP("#p0", X(b, "blocking"), 14) + POP("#p1", X(b, "terkunci"), 14) + POP("#p2", X(b, "error504"), 14),
)

# ── B2 · timeout: strict timeout SLA & fail-fast ─────────────────
b = "b2_timeout"
BEATS[b] = dict(
    file="b2-timeout.html",
    body=title("DEFENCE 1: STRICT TIMEOUT", "FAIL-FAST DISCIPLINE", "var(--mint)", 62, 54)
    + codebox("cd0", 210, "TIMEOUT SLA: 500ms vs UNBOUNDED 30s", MINT, 28)
    + row2("r1", 330, 115, ROSE, "UNBOUNDED DEFAULT", "30 detik menunggu &middot; thread menggantung", "30s WAIT", "r1v", ROSE, 28)
    + row2("r2", 465, 115, MINT, "STRICT TIMEOUT SLA", "500 milidetik &middot; thread segera dibebaskan", "500ms FAIL-FAST", "r2v", MINT, 28)
    + row2("r3", 600, 115, AMBER, "THE HIDDEN TRAP", "Ribuan request baru tetap menghujani downstream sekarat", "STILL HAMMERED", "r3v", AMBER, 26)
    + metric("met", 745, "FAIL-FAST 500ms", "TIMEOUT ALONE IS INSUFFICIENT &middot; DOWNSTREAM DROWNING", MINT, 84, cls="metric")
    + pills(890, [("p0", "STRICT SLA", MINT), ("p1", "FAIL-FAST 500ms", MINT), ("p2", "TRAP: OVERWHELM", AMBER)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "pertama"), 20)
    + POP("#r1", X(b, "menggantung"), 20) + FADE("#r1v", X(b, "menggantung") + 0.3, 0.3)
    + POP("#r2", X(b, "limaratus"), 20) + FADE("#r2v", X(b, "limaratus") + 0.3, 0.3)
    + POP("#r3", X(b, "menghujani"), 20) + FADE("#r3v", X(b, "downstream"), 0.3)
    + FADE("#met", X(b, "pulih"), 0.45)
    + POP("#p0", X(b, "sla"), 14) + POP("#p1", X(b, "limaratus"), 14) + POP("#p2", X(b, "menghujani"), 14),
)

# ── B3 · breaker: circuit breaker state machine ──────────────────
b = "b3_breaker"
BEATS[b] = dict(
    file="b3-breaker.html",
    body=title("CIRCUIT BREAKER", "THREE-STATE SAFETY SWITCH", "var(--mint)", 62, 54)
    + codebox("cd0", 210, "SEKRING SISTEM: CEGAH KERUSAKAN TOTAL", SLATE, 28)
    + f'''    <div id="stbox" class="node" style="position:absolute;top:325px;left:90px;width:900px;padding:26px 30px;opacity:0;">
        <div style="font-size:22px;color:var(--dim);margin-bottom:16px;letter-spacing:1px;">CIRCUIT BREAKER STATES:</div>
        <div style="display:flex;justify-content:space-between;align-items:center;width:100%;">
          <div id="sp_closed" class="fieldpill" style="color:var(--mint);border-color:var(--mint);font-size:22px;padding:10px 18px;font-weight:700;">CLOSED &middot; NORMAL</div>
          <div style="color:var(--dim);font-size:26px;">&rarr;</div>
          <div id="sp_open" class="fieldpill" style="color:var(--rose);border-color:var(--rose);font-weight:800;font-size:22px;padding:10px 18px;background:rgba(201,115,115,0.2);">OPEN &middot; REJECT</div>
          <div style="color:var(--dim);font-size:26px;">&rarr;</div>
          <div id="sp_half" class="fieldpill" style="color:var(--amber);border-color:var(--amber);font-size:22px;padding:10px 18px;font-weight:700;">HALF-OPEN &middot; PROBE</div>
        </div>
      </div>\n'''
    + row2("r1", 485, 125, MINT, "ZERO-MS FALLBACK SHIELD", "Sirkuit jebol &rarr; request langsung ditolak dalam 0ms", "0ms FALLBACK", "r1v", MINT, 28)
    + metric("met", 650, "0 ms REJECT", "PROTECTS DOWNSTREAM &middot; PREVENTS THREAD EXHAUSTION", MINT, 92, cls="metric")
    + pills(880, [("p0", "CLOSED: NORMAL", MINT), ("p1", "OPEN: 0ms SHIELD", ROSE), ("p2", "HALF-OPEN: PROBE", AMBER)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "circuit"), 20)
    + POP("#stbox", X(b, "tiga"), 20)
    + PULSE("#sp_closed", X(b, "close"))
    + SHAKE("#stbox", X(b, "open1")) + PULSE("#sp_open", X(b, "open1"))
    + POP("#r1", X(b, "nolmdt"), 20) + FADE("#r1v", X(b, "fallback"), 0.3)
    + PULSE("#sp_half", X(b, "half"))
    + FADE("#met", X(b, "menutup"), 0.45)
    + POP("#p0", X(b, "close"), 14) + POP("#p1", X(b, "open1"), 14) + POP("#p2", X(b, "half"), 14),
)

# ── B4 · bulkhead: compartment isolation pattern ────────────────
b = "b4_bulkhead"
BEATS[b] = dict(
    file="b4-bulkhead.html",
    body=title("BULKHEAD PATTERN", "WATERTIGHT COMPARTMENTS", "var(--mint)", 62, 54)
    + codebox("cd0", 210, "ISOLATE THREAD POOLS BY SERVICE (SHIP DESIGN)", SLATE, 28)
    + row2("r1", 330, 115, MINT, "CATALOG THREAD POOL", "50 worker threads &middot; melayani katalog produk", "50 THREADS OK", "r1v", MINT, 28)
    + row2("r2", 465, 115, ROSE, "NOTIFICATION THREAD POOL", "10 worker threads &middot; SMS provider macet", "10 THREADS FROZEN", "r2v", ROSE, 28)
    + row2("r3", 600, 115, MINT, "ISOLATION GUARANTEE", "Kegagalan notifikasi terkurung &middot; nol kebocoran", "ZERO LEAKAGE", "r3v", MINT, 28)
    + metric("met", 745, "ISOLATED POOLS", "BLAST RADIUS CONTAINED &middot; 40+ CATALOG THREADS WORKING", MINT, 84, cls="metric")
    + pills(890, [("p0", "BULKHEAD ISOLATION", MINT), ("p1", "CATALOG: SAFE", MINT), ("p2", "NOTIF: ISOLATED", ROSE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "bulkhead"), 20)
    + POP("#r1", X(b, "limapuluh"), 20) + FADE("#r1v", X(b, "katalog"), 0.3)
    + POP("#r2", X(b, "sepuluh"), 20) + FADE("#r2v", X(b, "macet"), 0.3)
    + POP("#r3", X(b, "terisolasi"), 20) + FADE("#r3v", X(b, "empatpuluh"), 0.3)
    + FADE("#met", X(b, "gangguan"), 0.45)
    + POP("#p0", X(b, "kapal"), 14) + POP("#p1", X(b, "katalog"), 14) + POP("#p2", X(b, "terisolasi"), 14),
)

# ── B5 · test: 4 performance tester checklist ────────────────────
b = "b5_test"
BEATS[b] = dict(
    file="b5-test.html",
    body=title("TESTER RESILIENCE AUDIT", "4 MANDATORY FAILOVER CHECKS", "var(--amber)", 58, 52)
    + row2("r0", 220, 105, MINT, "1. TRIP THRESHOLD", "Sirkuit jeglek ke Open dalam <3s saat latensi downstream diinjeksi", "< 3s TRIP", "r0v", MINT, 25)
    + row2("r1", 340, 105, MINT, "2. FAIL-FAST LATENCY", "Respon penolakan saat Open wajib di bawah 2 milidetik", "< 2ms REJECT", "r1v", MINT, 25)
    + row2("r2", 460, 105, MINT, "3. HALF-OPEN RECOVERY", "Uji pemulihan otomatis via probe tanpa perlu restart server", "AUTO-RECOVER", "r2v", MINT, 25)
    + row2("r3", 580, 105, MINT, "4. BULKHEAD ISOLATION", "Saturasi 1 bulkhead tidak boleh merembet ke pool lain", "ZERO SPILLOVER", "r3v", MINT, 25)
    + metric("met", 715, "RESILIENCE AUDIT", "4/4 FAILOVER TEST PASS CRITERIA", MINT, 80, cls="metric")
    + pills(880, [("p0", "TRIP <3s", MINT), ("p1", "REJECT <2ms", MINT), ("p2", "HALF-OPEN", MINT), ("p3", "BULKHEAD", MINT)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#r0", X(b, "satu"), 20) + FADE("#r0v", X(b, "tiga"), 0.3)
    + POP("#r1", X(b, "dua"), 20) + FADE("#r1v", X(b, "duamdt"), 0.3)
    + POP("#r2", X(b, "tiga2"), 20) + FADE("#r2v", X(b, "half"), 0.3)
    + POP("#r3", X(b, "empat2"), 20) + FADE("#r3v", X(b, "bulkhead"), 0.3)
    + FADE("#met", X(b, "bulkhead") + 0.8, 0.45)
    + POP("#p0", X(b, "tiga"), 14) + POP("#p1", X(b, "duamdt"), 14) + POP("#p2", X(b, "half"), 14) + POP("#p3", X(b, "bulkhead"), 14),
)

# ── B6 · cliff: teaser session 26 retry storm ────────────────────
b = "b6_cliff"
BEATS[b] = dict(
    file="b6-cliff.html",
    body=title("SISTEM DIISOLASI", "TAPI BAGAIMANA SAAT SEMUA RETRY?", "var(--mint)", 64, 52)
    + codebox("cd0", 210, "CIRCUIT CLOSES &rarr; 10,000 CLIENTS RETRY SIMULTANEOUSLY?", SLATE, 26)
    + pills(330, [("p0", "CIRCUIT BREAKER: CLOSED", MINT), ("p1", "BULKHEAD: SAFE", MINT)])
    + pills(405, [("p2", "BAGAIMANA JIKA 10.000 APLIKASI RETRY BERSAMAAN?", AMBER)])
    + row2("r1", 495, 125, ROSE, "STAMPEDE RISK", "Klien serentak memukul downstream yang baru bangun", "COLLAPSE", "r1v", ROSE, 26)
    + metric("cta", 665, "NEXT &middot; SESI 26", "RETRY STORMS, BACKOFF &amp; JITTER", MINT, 86)
    + pills(880, [("p3", "EXPONENTIAL BACKOFF", AMBER), ("p4", "RANDOM JITTER", MINT)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "circuit"), 20)
    + POP("#p0", X(b, "circuit") + 0.3, 14) + POP("#p1", X(b, "bulkhead") + 0.3, 14)
    + POP("#p2", X(b, "sepuluh"), 14)
    + POP("#r1", X(b, "sepuluh") + 0.8, 20) + FADE("#r1v", X(b, "sepuluh") + 1.2, 0.3)
    + FADE("#cta", X(b, "retry"), 0.5)
    + PULSE("#cta", X(b, "sesi"))
    + POP("#p3", X(b, "storm"), 14) + POP("#p4", X(b, "jitter"), 14),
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
        print(f"Generated compositions/{spec['file']}")

    total = round(timing[-1]["start"] + timing[-1]["dur"], 2)
    return timing, round(total, 2)


def build_parent(timing, total):
    ref_idx = open(os.path.join(SRC_REF, "index.html"), encoding="utf-8").read()
    p = ref_idx
    p = p.replace("SESSION 24 — ENVOY & SERVICE MESH", "SESSION 25 — CASCADING FAILURE & CIRCUIT BREAKER")
    p = p.replace(">SESSION 24<", ">SESSION 25<").replace("SESSION 24", "SESSION 25")
    p = p.replace('data-composition-id="sup-sesi-24-id"', 'data-composition-id="sup-sesi-25-id"')
    p = p.replace("window.__timelines['sup-sesi-24-id']", "window.__timelines['sup-sesi-25-id']")
    p = re.sub(r'data-duration="[\d.]+"', f'data-duration="{total}"', p)
    p = re.sub(r'duration:\s*[\d.]+', f'duration: {total}', p)
    p = re.sub(r'=>\s*[\d.]+', f'=> {total}', p)
    p = re.sub(
        r"<!-- SYSTEM UNDER PRESSURE.*?-->",
        "<!-- SYSTEM UNDER PRESSURE · SESSION 25 · VO-ID · cues from Whisper word timestamps -->",
        p,
        flags=re.S,
    )

    # Replace scenes
    i = p.find('<div id="scene-b0"')
    root_close = p.rfind('</div><!-- #root -->')

    file_map = {
        "b0": "b0-hook.html",
        "b1": "b1-starve.html",
        "b2": "b2-timeout.html",
        "b3": "b3-breaker.html",
        "b4": "b4-bulkhead.html",
        "b5": "b5-test.html",
        "b6": "b6-cliff.html",
    }
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n'
        f'       data-composition-id="sup-sesi-25-{t["id"]}"\n'
        f'       data-start="{t["start"]}" data-duration="{t["dur"]}" data-track-index="2"\n'
        f'       data-composition-src="compositions/{file_map[t["id"]]}"\n'
        f'       style="position:absolute;top:180px;left:0;width:1080px;height:1660px;">\n'
        f'  </div>\n\n  '
        for t in timing
    )

    p = p[:i] + scenes + "\n" + p[root_close:]

    for k, t in enumerate(timing):
        p = re.sub(r"(getElementById\('d%d'\),\s*start:)[\d.]+" % k, lambda m: f"{m.group(1)}{t['start']}", p)

    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(p)
    print("Generated index.html")


if __name__ == "__main__":
    tm, total = build()
    build_parent(tm, total)
    print("TOTAL:", total, "s")
