"""Sesi 26 ID visual builder.
Generates:
  compositions/b0-hook.html .. b6-cliff.html
  index.html (master timeline, total from timing.json)

Topic: Retry Storm, Backoff & Jitter (VO-ID)
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_REF = "D:/SYSTEM-UNDER-PRESSURE/sup-hyperframes/sesi-25-id"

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

SHELL = """<template data-composition-id="sup-sesi-26-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-26-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-26-@ID@']=tl;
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
LANG = "id"

AN = {
    "b0_hook": dict(
        circuit1=("circuit", 1),
        menutup=("menutup", 1),
        sepuluhribu=("10", 1),
        serentak=("serentak", 1),
        server=("server", 1),
        tumbang=("tumbang", 1),
        retrystorm=("retrystorm", 1),
    ),
    "b1_blind": dict(
        retri1=("retri", 1),
        lima000a=("5", 1),
        gagal=("gagal", 1),
        lima000b=("5", 2),
        dualipat=("2x", 1),
        sepuluh000=("10", 1),
        qps=("qps", 1),
        megap=("megap", 1),
        bangkit=("bangkit", 1),
    ),
    "b2_backoff": dict(
        exponential=("exponential", 1),
        gandakan=("gandakan", 1),
        seratus=("100", 1),
        duaratus=("200", 1),
        empatratus=("400", 1),
        delapanratus=("800", 1),
        basi=("basi", 1),
        duapangkat=("2", 1),
        tekanan=("tekanan", 1),
        bertahap=("bertahap", 1),
    ),
    "b3_jitter": dict(
        backoff=("back", 1),
        jebakan=("jebakan", 1),
        ribuan=("ribuan", 1),
        waktu=("waktu", 1),
        gelombang=("gelombang", 1),
        kejut=("kejut", 1),
        periodik=("periodik", 1),
        full=("full", 1),
        jitter=("jitter", 1),
        acak=("acak", 1),
        menyebar=("menyebar", 1),
        rata=("rata", 1),
    ),
    "b4_idem": dict(
        duplikasi=("duplikasi", 1),
        klien=("klien", 1),
        tigakali=("3", 1),
        saldo=("saldo", 1),
        tigakali2=("3", 2),
        idem=("idem", 1),
        kode=("kode", 1),
        uuid=("uuid", 1),
        server=("server", 1),
        memproses=("memproses", 1),
        sekali=("sekali", 1),
        identik=("identik", 1),
    ),
    "b5_budget": dict(
        retry=("retry", 1),
        budget=("budget", 1),
        sepuluhpersen=("10", 1),
        quota=("quota", 1),
        ditolak=("ditolak", 1),
        tigachk=("3", 1),
        satu=("satu", 1),
        bandingkan=("bandingkan", 1),
        qps=("qps", 1),
        dua=("dua", 1),
        sepuluhreq=("10", 2),
        potensi=("potensi", 1),
        satumutasi=("1", 1),
        tiga=("tiga", 1),
        sepuluhbatas=("10", 3),
        total=("total", 1),
    ),
    "b6_cliff": dict(
        retry=("retry", 1),
        dijinakan=("dijinakan", 1),
        jutaan=("jutaan", 1),
        tanpa=("tanpa", 1),
        arsitektur=("arsitektur", 1),
        antrean=("antrean", 1),
        peredam=("peredam", 1),
        sesi=("sesi", 1),
        duatujuh=("27", 1),
    ),
}


def X(beat, key, off=0.0):
    val = AN[beat][key]
    token, n = (val, 1) if isinstance(val, str) else val
    return at(beat, token, n, off)


ORDER = [
    "b0_hook",
    "b1_blind",
    "b2_backoff",
    "b3_jitter",
    "b4_idem",
    "b5_budget",
    "b6_cliff",
]

BEATS = {}

# ── B0 · hook: retry storm intro ──────────────────────────────────
b = "b0_hook"
BEATS[b] = dict(
    file="b0-hook.html",
    body=title("RETRY STORM", "10,000 APPS SLAM RETRY AT ONCE", "var(--rose)", 64, 50)
    + codebox("cd0", 210, "CIRCUIT CLOSES &rarr; 10K CLIENTS RETRY SIMULTANEOUSLY", ROSE, 26)
    + row2("r1", 330, 115, MINT, "CIRCUIT BREAKER CLOSES", "Service recovered &middot; traffic allowed", "RESTORED", "r1v", MINT, 28)
    + row2("r2", 465, 115, ROSE, "10,000 APPS RETRY", "All clients slam retry at the exact same second", "STAMPEDE", "r2v", ROSE, 28)
    + row2("r3", 600, 115, ROSE, "INSTANT CRASH", "Server that just came back online collapses again", "DOWN AGAIN", "r3v", ROSE, 28)
    + metric("met", 745, "RETRY STORM", "THUNDERING HERD &middot; IMMEDIATE RE-COLLAPSE", ROSE, 86, cls="metric")
    + pills(890, [("p0", "CIRCUIT CLOSES", MINT), ("p1", "10K RETRY", ROSE), ("p2", "RE-COLLAPSE", ROSE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "circuit1"), 20)
    + POP("#r1", X(b, "menutup"), 20) + FADE("#r1v", X(b, "menutup") + 0.3, 0.3)
    + POP("#r2", X(b, "sepuluhribu"), 20) + FADE("#r2v", X(b, "serentak"), 0.3)
    + POP("#r3", X(b, "server"), 20) + FADE("#r3v", X(b, "tumbang"), 0.3)
    + FADE("#met", X(b, "retrystorm"), 0.45)
    + POP("#p0", X(b, "menutup"), 14) + POP("#p1", X(b, "sepuluhribu"), 14) + POP("#p2", X(b, "tumbang"), 14),
)

# ── B1 · blind: blind retry doubles load ──────────────────────────
b = "b1_blind"
BEATS[b] = dict(
    file="b1-blind.html",
    body=title("BLIND RETRY", "5,000 &rarr; 10,000 QPS DOUBLED", "var(--rose)", 64, 50)
    + codebox("cd0", 210, "5K CLIENTS FAIL &rarr; 5K RETRIES &rarr; 10K QPS", ROSE, 28)
    + card("c0", 330, 90, 280, 170, "FAILED CLIENTS", "5,000", "AT SECOND ZERO", ROSE, vid="c0v")
    + card("c1", 330, 400, 280, 170, "BLIND RETRIES", "5,000", "INSTANT REPLAY", AMBER, vid="c1v")
    + card("c2", 330, 710, 280, 170, "TOTAL LOAD", "10,000", "QPS DOUBLED", ROSE, vid="c2v")
    + bar_track("bar1", 545, "ORIGINAL LOAD: 5,000 QPS", 50, AMBER)
    + bar_track("bar2", 630, "AFTER BLIND RETRY: 10,000 QPS", 100, ROSE)
    + metric("met", 735, "2&times; LOAD", "SERVER GASPING BACK TO LIFE &middot; CRUSHED AGAIN", ROSE, 92, cls="metric")
    + pills(890, [("p0", "5K FAIL", AMBER), ("p1", "5K RETRY", ROSE), ("p2", "10K QPS", ROSE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "retri1"), 20)
    + POP("#c0", X(b, "lima000a"), 20)
    + POP("#c1", X(b, "lima000b"), 20)
    + POP("#c2", X(b, "dualipat"), 20)
    + FADE("#bar1", X(b, "sepuluh000") - 0.5, 0.3) + FILL("#bar1f", X(b, "sepuluh000") - 0.3, 0.6)
    + FADE("#bar2", X(b, "sepuluh000"), 0.3) + FILL("#bar2f", X(b, "sepuluh000") + 0.2, 0.6)
    + FADE("#met", X(b, "megap"), 0.45)
    + POP("#p0", X(b, "lima000a"), 14) + POP("#p1", X(b, "lima000b"), 14) + POP("#p2", X(b, "dualipat"), 14),
)

# ── B2 · backoff: exponential backoff ─────────────────────────────
b = "b2_backoff"
BEATS[b] = dict(
    file="b2-backoff.html",
    body=title("EXPONENTIAL BACKOFF", "DOUBLE THE WAIT EVERY FAILURE", "var(--mint)", 58, 48)
    + codebox("cd0", 210, "FORMULA: base &times; 2 ^ attempt", MINT, 30)
    + row2("r0", 325, 100, MINT, "ATTEMPT 1", "Wait 100 milliseconds", "100ms", "r0v", MINT, 28)
    + row2("r1", 440, 100, MINT, "ATTEMPT 2", "Wait 200 milliseconds", "200ms", "r1v", MINT, 28)
    + row2("r2", 555, 100, AMBER, "ATTEMPT 3", "Wait 400 milliseconds", "400ms", "r2v", AMBER, 28)
    + row2("r3", 670, 100, AMBER, "ATTEMPT 4", "Wait 800 milliseconds", "800ms", "r3v", AMBER, 28)
    + metric("met", 800, "GAPS WIDEN", "PRESSURE DROPS GRADUALLY", MINT, 84, cls="metric")
    + pills(940, [("p0", "100ms", MINT), ("p1", "200ms", MINT), ("p2", "400ms", AMBER), ("p3", "800ms", AMBER)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "exponential"), 20)
    + POP("#r0", X(b, "seratus"), 20) + FADE("#r0v", X(b, "seratus") + 0.3, 0.3)
    + POP("#r1", X(b, "duaratus"), 20) + FADE("#r1v", X(b, "duaratus") + 0.3, 0.3)
    + POP("#r2", X(b, "empatratus"), 20) + FADE("#r2v", X(b, "empatratus") + 0.3, 0.3)
    + POP("#r3", X(b, "delapanratus"), 20) + FADE("#r3v", X(b, "delapanratus") + 0.3, 0.3)
    + FADE("#met", X(b, "tekanan"), 0.45)
    + POP("#p0", X(b, "seratus"), 14) + POP("#p1", X(b, "duaratus"), 14) + POP("#p2", X(b, "empatratus"), 14) + POP("#p3", X(b, "delapanratus"), 14),
)

# ── B3 · jitter: full jitter randomization ────────────────────────
b = "b3_jitter"
BEATS[b] = dict(
    file="b3-jitter.html",
    body=title("FULL JITTER", "RANDOMIZE THE BACKOFF", "var(--mint)", 64, 52)
    + codebox("cd0", 210, "BACKOFF ALONE: SYNCHRONIZED SHOCKWAVES", AMBER, 26)
    + row2("r1", 330, 115, ROSE, "THE TRAP", "Thousands retry at identical intervals", "PERIODIC WAVES", "r1v", ROSE, 28)
    + row2("r2", 465, 115, MINT, "FULL JITTER", "Random wait between 0 and max backoff", "RANDOM SPREAD", "r2v", MINT, 28)
    + bar_track("bar1", 615, "BACKOFF ONLY: PERIODIC SPIKES", 90, ROSE)
    + bar_track("bar2", 700, "BACKOFF + JITTER: FLAT DISTRIBUTION", 40, MINT)
    + metric("met", 790, "FLAT SPREAD", "DENSE TRAFFIC DISSOLVES INTO EVEN DISTRIBUTION", MINT, 80, cls="metric")
    + pills(930, [("p0", "SYNCHRONIZED", ROSE), ("p1", "FULL JITTER", MINT), ("p2", "FLAT DIST.", MINT)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "backoff"), 20)
    + POP("#r1", X(b, "ribuan"), 20) + FADE("#r1v", X(b, "periodik"), 0.3)
    + POP("#r2", X(b, "full"), 20) + FADE("#r2v", X(b, "acak"), 0.3)
    + FADE("#bar1", X(b, "gelombang"), 0.3) + FILL("#bar1f", X(b, "gelombang") + 0.2, 0.7)
    + FADE("#bar2", X(b, "menyebar"), 0.3) + FILL("#bar2f", X(b, "menyebar") + 0.2, 0.7)
    + FADE("#met", X(b, "rata"), 0.45)
    + POP("#p0", X(b, "periodik"), 14) + POP("#p1", X(b, "full"), 14) + POP("#p2", X(b, "menyebar"), 14),
)

# ── B4 · idem: idempotency key ────────────────────────────────────
b = "b4_idem"
BEATS[b] = dict(
    file="b4-idem.html",
    body=title("IDEMPOTENCY KEY", "PROCESS ONCE, REPLAY RESPONSE", "var(--mint)", 58, 48)
    + codebox("cd0", 210, "CLIENT SENDS 3 PAYMENTS &rarr; CHARGED 3&times; WITHOUT KEY", ROSE, 24)
    + row2("r1", 330, 115, ROSE, "DUPLICATE TRANSACTIONS", "3 payment requests from network timeout", "3&times; CHARGED", "r1v", ROSE, 28)
    + row2("r2", 465, 115, MINT, "IDEMPOTENCY KEY (UUID)", "Every request carries a unique identifier", "UUID ATTACHED", "r2v", MINT, 28)
    + row2("r3", 600, 115, MINT, "SERVER RECOGNIZES", "Same UUID &rarr; process once, replay result", "PROCESS 1&times;", "r3v", MINT, 28)
    + metric("met", 745, "1&times; PROCESS", "IDENTICAL RESPONSE FOR EVERY RETRY", MINT, 92, cls="metric")
    + pills(890, [("p0", "UUID KEY", MINT), ("p1", "PROCESS ONCE", MINT), ("p2", "REPLAY RESULT", MINT)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "duplikasi"), 20)
    + POP("#r1", X(b, "klien"), 20) + FADE("#r1v", X(b, "tigakali2"), 0.3)
    + POP("#r2", X(b, "idem"), 20) + FADE("#r2v", X(b, "uuid"), 0.3)
    + POP("#r3", X(b, "server"), 20) + FADE("#r3v", X(b, "memproses"), 0.3)
    + FADE("#met", X(b, "identik"), 0.45)
    + POP("#p0", X(b, "uuid"), 14) + POP("#p1", X(b, "memproses"), 14) + POP("#p2", X(b, "identik"), 14),
)

# ── B5 · budget: retry budget + 3 tester checklist ───────────────
b = "b5_budget"
BEATS[b] = dict(
    file="b5-budget.html",
    body=title("RETRY BUDGET", "MAX 10% RETRY TRAFFIC", "var(--amber)", 62, 50)
    + codebox("cd0", 210, "GATEWAY: MAX 10% OF TOTAL TRAFFIC MAY BE RETRIES", AMBER, 24)
    + bar_track("bar0", 310, "RETRY BUDGET: 10% OF TOTAL TRAFFIC", 10, AMBER, 900, 30)
    + row2("r0", 415, 110, MINT, "1. COMPARE PEAK QPS", "Fixed delay vs full jitter &middot; measure spike reduction", "QPS DELTA", "r0v", MINT, 25)
    + row2("r1", 545, 110, MINT, "2. SEND 10 PARALLEL PAYMENTS", "Same idempotency key &middot; confirm only 1 charge", "1 MUTATION", "r1v", MINT, 25)
    + row2("r2", 675, 110, MINT, "3. VERIFY 10% CEILING", "Retries must halt at budget limit when downstream dies", "HALT AT 10%", "r2v", MINT, 25)
    + metric("met", 820, "3 AUDITS", "PERFORMANCE TESTER RESILIENCE CHECKLIST", AMBER, 84, cls="metric")
    + pills(970, [("p0", "QPS COMPARE", MINT), ("p1", "IDEMPOTENT", MINT), ("p2", "10% BUDGET", AMBER)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "retry"), 20)
    + FADE("#bar0", X(b, "sepuluhpersen"), 0.3) + FILL("#bar0f", X(b, "sepuluhpersen") + 0.2, 0.6)
    + POP("#r0", X(b, "satu"), 20) + FADE("#r0v", X(b, "bandingkan"), 0.3)
    + POP("#r1", X(b, "dua"), 20) + FADE("#r1v", X(b, "potensi"), 0.3)
    + POP("#r2", X(b, "tiga"), 20) + FADE("#r2v", X(b, "sepuluhbatas"), 0.3)
    + FADE("#met", X(b, "total"), 0.45)
    + POP("#p0", X(b, "bandingkan"), 14) + POP("#p1", X(b, "potensi"), 14) + POP("#p2", X(b, "sepuluhbatas"), 14),
)

# ── B6 · cliff: teaser session 27 message queue ──────────────────
b = "b6_cliff"
BEATS[b] = dict(
    file="b6-cliff.html",
    body=title("STORM TAMED", "BUT MILLIONS KEEP FLOWING", "var(--mint)", 64, 50)
    + codebox("cd0", 210, "RETRY STORM SOLVED &middot; WHAT ABSORBS THE TRAFFIC?", SLATE, 26)
    + pills(330, [("p0", "RETRY: TAMED", MINT), ("p1", "JITTER: SPREAD", MINT)])
    + pills(405, [("p2", "MILLIONS OF TRANSACTIONS STILL FLOWING", AMBER)])
    + row2("r1", 495, 125, AMBER, "SERVICES MUST DECOUPLE", "Communication without blocking each other", "ASYNC?", "r1v", AMBER, 26)
    + metric("cta", 665, "NEXT &middot; SESSION 27", "MESSAGE QUEUE AS SHOCK ABSORBER", MINT, 86)
    + pills(880, [("p3", "MESSAGE QUEUE", AMBER), ("p4", "SHOCK ABSORBER", MINT)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "dijinakan"), 20)
    + POP("#p0", X(b, "dijinakan") + 0.3, 14) + POP("#p1", X(b, "dijinakan") + 0.6, 14)
    + POP("#p2", X(b, "jutaan"), 14)
    + POP("#r1", X(b, "tanpa"), 20) + FADE("#r1v", X(b, "arsitektur"), 0.3)
    + FADE("#cta", X(b, "antrean"), 0.5)
    + PULSE("#cta", X(b, "sesi"))
    + POP("#p3", X(b, "peredam"), 14) + POP("#p4", X(b, "sesi"), 14),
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
    p = p.replace("SESSION 25 — CASCADING FAILURE & CIRCUIT BREAKER", "SESSION 26 — RETRY STORM, BACKOFF & JITTER")
    p = p.replace(">SESSION 25<", ">SESSION 26<").replace("SESSION 25", "SESSION 26")
    p = p.replace('data-composition-id="sup-sesi-25-id"', 'data-composition-id="sup-sesi-26-id"')
    p = p.replace("window.__timelines['sup-sesi-25-id']", "window.__timelines['sup-sesi-26-id']")
    p = p.replace("sup-sesi-25-b", "sup-sesi-26-b")
    p = re.sub(r'data-duration="[\d.]+"', f'data-duration="{total}"', p)
    p = re.sub(r'duration:\s*[\d.]+', f'duration: {total}', p)
    p = re.sub(
        r"<!-- SYSTEM UNDER PRESSURE.*?-->",
        "<!-- SYSTEM UNDER PRESSURE · SESSION 26 · VO-ID · cues from Whisper word timestamps -->",
        p,
        flags=re.S,
    )

    # Replace scenes
    i = p.find('<div id="scene-b0"')
    root_close = p.rfind('</div><!-- #root -->')

    file_map = {
        "b0": "b0-hook.html",
        "b1": "b1-blind.html",
        "b2": "b2-backoff.html",
        "b3": "b3-jitter.html",
        "b4": "b4-idem.html",
        "b5": "b5-budget.html",
        "b6": "b6-cliff.html",
    }
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n'
        f'       data-composition-id="sup-sesi-26-{t["id"]}"\n'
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
    p = p.replace("b1-starve.html", "b1-blind.html")
    p = p.replace("b2-timeout.html", "b2-backoff.html")
    p = p.replace("b3-breaker.html", "b3-jitter.html")
    p = p.replace("b4-bulkhead.html", "b4-idem.html")
    p = p.replace("b5-test.html", "b5-budget.html")
    p = p.replace("b6-cliff.html", "b6-cliff.html")  # same name

    # Verify no sesi-25 references remain
    remaining = [m.start() for m in re.finditer(r"sesi-25", p)]
    if remaining:
        print(f"WARNING: {len(remaining)} 'sesi-25' references remain in index.html")

    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(p)
    print(f"  index.html ({total}s)")


if __name__ == "__main__":
    tm, total = build()
    build_parent(tm, total)
    print("TOTAL:", total, "s")
