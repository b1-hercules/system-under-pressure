"""Sesi 28 ID visual builder.
Generates:
  compositions/b0-hook.html .. b6-cliff.html
  index.html (master timeline, total from timing.json)

Topic: Rate Limiting, Token Bucket & Leaky Bucket (VO-ID)
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_REF = "D:/SYSTEM-UNDER-PRESSURE/sup-hyperframes/sesi-27-id"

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

SHELL = """<template data-composition-id="sup-sesi-28-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-28-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-28-@ID@']=tl;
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


def gate_panel(id_, top, accent, eyebrow, headline, detail, stamp):
    return (
        f'<div id="{id_}" style="position:absolute;top:{top}px;left:70px;width:940px;height:178px;opacity:0;clip-path:polygon(0 0,96% 0,100% 22%,100% 100%,4% 100%,0 78%);background:linear-gradient(105deg,rgba(15,23,32,.98),rgba(20,30,40,.95));border-left:12px solid {accent};box-shadow:inset 0 0 0 2px var(--border2);padding:24px 40px;">'
        f'<div style="font-size:18px;letter-spacing:4px;color:{accent};font-weight:800;">{eyebrow}</div>'
        f'<div style="font-size:39px;font-weight:800;line-height:1.05;margin-top:8px;">{headline}</div>'
        f'<div style="font-size:21px;color:var(--dim);margin-top:9px;letter-spacing:1px;">{detail}</div>'
        f'<div id="{id_}v" style="position:absolute;right:36px;top:62px;font-size:27px;font-weight:800;color:{accent};opacity:0;">{stamp}</div></div>\n'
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
LANG="id"
AN={
"b0_hook":dict(server=("server",1), satu=("satu",1), sepuluh=("10",1), ribu=("ribu",1), rate=("rate",1), satpam=("satpam",1), pintu=("pintu",1), menolak=("menolak",1), mayoritas=("mayoritas",1), hidup=("hidup",1)),
"b1_burst":dict(fixed=("fixed",1), seratus=("100",1), menit=("menit",1), limaSembilan=("59",1), nolSatu=("01",1), duaRatus=("200",1), dua=("2",1), boundary=("boundary",1), burst=("burst",1)),
"b2_token":dict(token=("token",1), ember=("ember",1), diisi=("diisi",1), request=("request",1), satu=("satu",1), tersedia=("tersedia",1), burst=("burst",1), habis=("habis",1), empat=("4",1), duaDuaSembilan=("229",1)),
"b3_leaky":dict(leaky=("liki",1), bucket=("bucket",1), masuk=("masuk",1), keluar=("keluar",1), konstan=("konstan",1), keran=("keran",1), bocor=("bocor",1), mulus=("mulus",1), lonjakan=("lonjakan",1)),
"b4_redis":dict(sistem=("sistem",1), redis=("redis",1), lua=("luas",1), script=("script",1), token=("token",1), atomik=("atomik",1), nol=("0",1), lima=("5",1), race=("race",1), gateway=("gateway",1)),
"b5_header":dict(tolak=("tolak",1), empat=("429",1), retry=("retry",1), after=("after",1), tigaPuluh=("30",1), menunggu=("menunggu",1), duaRatus=("200",1), sisa=("sisa",1), x=("x",1), remaining=("remaining",1)),
"b6_teaser":dict(rate=("raid",1), limiter=("limiter",1), pintu=("pintu",1), bot=("bot",1), lonjakan=("lonjakan",1), menguji=("menguji",1), batas=("batas",1), sesi=("sesi",1), duaSembilan=("29",1), load=("load",1), chaos=("chaos",1), engineering=("engineering",1)),}
def X(b,k,o=0):
 v=AN[b][k]; return at(b,v[0],v[1],o)
ORDER=["b0_hook","b1_burst","b2_token","b3_leaky","b4_redis","b5_header","b6_teaser"]
BEATS={}
# b0: loss-first gate that refuses overload
b="b0_hook"; BEATS[b]=dict(file="b0-hook.html",body=title("THE GATE IS MISSING","ONE USER DRAINS EVERYONE", "var(--rose)",58,45)+codebox("cd",205,"10,000 REQUESTS / MINUTE · ONE ACTOR",ROSE,27)+gate_panel("g0",345,ROSE,"UNGUARDED EDGE","CAPACITY STOLEN","A single source consumes the shared room","OVERLOAD")+gate_panel("g1",550,MINT,"RATE LIMITER","REFUSE THE FEW","Protect capacity for the many","429 = SAVED")+metric("met",800,"429","A PROTECTIVE RESPONSE, NOT A FAILURE",MINT,105,cls="metric")+pills(985,[("p0","OUTER GATE",MINT),("p1","BOT FLOOD",ROSE)]),tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"+POP("#cd",X(b,"sepuluh"),18)+POP("#g0",X(b,"ribu"),18)+FADE("#g0v",X(b,"satpam"),.3)+POP("#g1",X(b,"rate"),18)+FADE("#g1v",X(b,"menolak"),.3)+FADE("#met",X(b,"mayoritas"),.45)+POP("#p0",X(b,"pintu"),14)+POP("#p1",X(b,"hidup"),14))
# b1: boundary fracture
b="b1_burst"; BEATS[b]=dict(file="b1-burst.html",body=title("THE WINDOW CRACKS","BOUNDARY BURST TRAP","var(--rose)",58,45)+codebox("cd",205,"100 @ :59  +  100 @ :01",ROSE,30)+gate_panel("g0",350,AMBER,"WINDOW A · SECOND 59","100 REQUESTS","Quota looks safe before the boundary","00:59")+gate_panel("g1",555,ROSE,"WINDOW B · SECOND 01","100 REQUESTS","A new counter opens immediately","01:01")+metric("met",790,"200 / 2s","FIXED WINDOW FLAW",ROSE,108,cls="metric")+pills(980,[("p0","BOUNDARY",AMBER),("p1","BURST",ROSE)]),tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"+POP("#cd",X(b,"fixed"),18)+POP("#g0",X(b,"limaSembilan"),18)+FADE("#g0v",X(b,"limaSembilan"),.3)+POP("#g1",X(b,"nolSatu"),18)+FADE("#g1v",X(b,"nolSatu"),.3)+FADE("#met",X(b,"duaRatus"),.45)+POP("#p0",X(b,"boundary"),14)+POP("#p1",X(b,"burst"),14))
# b2: token gate
b="b2_token"; BEATS[b]=dict(file="b2-token.html",body=title("TOKEN GATE","BURSTS NEED PERMISSION","var(--amber)",60,46)+codebox("cd",205,"REFILL → SPEND → DECIDE",AMBER,29)+gate_panel("g0",350,AMBER,"REFILL RATE","TOKENS ARRIVE CONSTANTLY","The bucket stores a bounded burst allowance","+ TOKENS")+gate_panel("g1",555,MINT,"REQUEST AT THE GATE","TAKE 1 TOKEN","Tokens available? pass. Empty? deny.","1 TOKEN")+metric("met",790,"429","WHEN THE BUCKET IS EMPTY",ROSE,108,cls="metric")+pills(980,[("p0","BURST ALLOWED",MINT),("p1","EMPTY → DENY",ROSE)]),tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"+POP("#cd",X(b,"token"),18)+POP("#g0",X(b,"diisi"),18)+FADE("#g0v",X(b,"ember"),.3)+POP("#g1",X(b,"request"),18)+FADE("#g1v",X(b,"satu"),.3)+FADE("#met",X(b,"habis"),.45)+POP("#p0",X(b,"burst"),14)+POP("#p1",X(b,"empat"),14))
# b3: leaky valve
b="b3_leaky"; BEATS[b]=dict(file="b3-leaky.html",body=title("LEAKY VALVE","TURN A SURGE INTO A STREAM","var(--mint)",58,43)+codebox("cd",205,"BURST IN → CONSTANT OUT",MINT,30)+gate_panel("g0",355,ROSE,"INCOMING PRESSURE","IRREGULAR BURSTS","Requests arrive in uneven waves","SURGE")+gate_panel("g1",560,MINT,"LEAKY OUTLET","CONSTANT FLOW","One steady release rate leaves the gate","SMOOTH")+metric("met",800,"0 SPIKES","SMOOTH OUTFLOW RATE",MINT,105,cls="metric")+pills(980,[("p0","BUFFER",AMBER),("p1","STEADY FLOW",MINT)]),tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"+POP("#cd",X(b,"leaky"),18)+POP("#g0",X(b,"masuk"),18)+FADE("#g0v",X(b,"keluar"),.3)+POP("#g1",X(b,"keran"),18)+FADE("#g1v",X(b,"konstan"),.3)+FADE("#met",X(b,"mulus"),.45)+POP("#p0",X(b,"bocor"),14)+POP("#p1",X(b,"lonjakan"),14))
# b4 atomic redis
b="b4_redis"; BEATS[b]=dict(file="b4-redis.html",body=title("ONE ATOMIC GATE","REDIS DECIDES ONCE","var(--lav)",60,46)+codebox("cd",205,"MULTI-GATEWAY → LUA SCRIPT → ATOMIC RESULT",LAV,25)+gate_panel("g0",350,LAV,"CENTRAL STATE","REDIS TOKEN BUCKET","Every gateway reads the same quota","GLOBAL")+gate_panel("g1",555,MINT,"ONE LUA SCRIPT","ATOMIC CHECK","No GET/SET race across concurrent gateways","0 RACES")+metric("met",790,"0.5ms","ATOMIC LIMIT CHECK",MINT,108,cls="metric")+pills(980,[("p0","REDIS",LAV),("p1","NO RACE",MINT)]),tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"+POP("#cd",X(b,"sistem"),18)+POP("#g0",X(b,"redis"),18)+FADE("#g0v",X(b,"gateway"),.3)+POP("#g1",X(b,"lua"),18)+FADE("#g1v",X(b,"atomik"),.3)+FADE("#met",X(b,"lima"),.45)+POP("#p0",X(b,"token"),14)+POP("#p1",X(b,"race"),14))
# b5 response protocol
b="b5_header"; BEATS[b]=dict(file="b5-header.html",body=title("REJECT POLITELY","429 WITH A WAY BACK","var(--amber)",60,46)+codebox("cd",205,"HTTP/1.1 429 TOO MANY REQUESTS",ROSE,27)+gate_panel("g0",350,AMBER,"RETRY-AFTER","30 SECONDS","A compliant client knows when to return","WAIT")+gate_panel("g1",555,MINT,"X-RATELIMIT-REMAINING","0 TOKENS LEFT","Expose remaining quota for correct clients","CLEAR")+metric("met",790,"200 OK","AFTER THE WAIT",MINT,108,cls="metric")+pills(980,[("p0","429",ROSE),("p1","RETRY-AFTER",AMBER),("p2","200 OK",MINT)]),tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"+POP("#cd",X(b,"empat"),18)+POP("#g0",X(b,"retry"),18)+FADE("#g0v",X(b,"tigaPuluh"),.3)+POP("#g1",X(b,"sisa"),18)+FADE("#g1v",X(b,"remaining"),.3)+FADE("#met",X(b,"duaRatus"),.45)+POP("#p0",X(b,"tolak"),14)+POP("#p1",X(b,"after"),14)+POP("#p2",X(b,"menunggu"),14))
# b6 teaser
b="b6_teaser"; BEATS[b]=dict(file="b6-teaser.html",body=title("THE OUTER GATE HOLDS","BOT SWARMS STAY OUT","var(--mint)",56,43)+codebox("cd",205,"RATE LIMITER: CAPACITY PROTECTED",MINT,28)+gate_panel("g0",360,ROSE,"NEXT QUESTION","WHERE DOES THE SYSTEM BREAK?","Test failure before users discover it","LOAD TEST")+metric("cta",620,"SESSION 29","LOAD TESTING & CHAOS ENGINEERING",AMBER,82)+pills(835,[("p0","FIND THE LIMIT",ROSE),("p1","INJECT CHAOS",AMBER)]),tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"+POP("#cd",X(b,"rate"),18)+POP("#g0",X(b,"menguji"),18)+FADE("#g0v",X(b,"batas"),.3)+FADE("#cta",X(b,"sesi"),.5)+PULSE("#cta",X(b,"duaSembilan"))+POP("#p0",X(b,"load"),14)+POP("#p1",X(b,"chaos"),14))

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
    p = p.replace("SESSION 27 — MESSAGE QUEUE, BACKPRESSURE & DLQ", "SESSION 28 — RATE LIMITING, TOKEN BUCKET & LEAKY BUCKET")
    p = p.replace(">SESSION 27<", ">SESSION 28<").replace("SESSION 27", "SESSION 28")
    p = p.replace('data-composition-id="sup-sesi-27-id"', 'data-composition-id="sup-sesi-28-id"')
    p = p.replace("window.__timelines['sup-sesi-27-id']", "window.__timelines['sup-sesi-28-id']")
    p = p.replace("sup-sesi-27-b", "sup-sesi-28-b")
    p = re.sub(r'data-duration="[\d.]+"', f'data-duration="{total}"', p)
    p = re.sub(r'duration:\s*[\d.]+', f'duration: {total}', p)
    p = re.sub(
        r"<!-- SYSTEM UNDER PRESSURE.*?-->",
        "<!-- SYSTEM UNDER PRESSURE · SESSION 28 · VO-ID · cues from Whisper word timestamps -->",
        p,
        flags=re.S,
    )

    # Replace scenes
    i = p.find('<div id="scene-b0"')
    root_close = p.rfind('</div><!-- #root -->')

    file_map = {
        "b0":"b0-hook.html", "b1":"b1-burst.html", "b2":"b2-token.html", "b3":"b3-leaky.html", "b4":"b4-redis.html", "b5":"b5-header.html", "b6":"b6-teaser.html",
    }
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n'
        f'       data-composition-id="sup-sesi-28-{t["id"]}"\n'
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
    remaining = [m.start() for m in re.finditer(r"sesi-27", p)]
    if remaining:
        print(f"WARNING: {len(remaining)} 'sesi-27' references remain in index.html")

    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(p)
    print(f"  index.html ({total}s)")


if __name__ == "__main__":
    tm, total = build()
    build_parent(tm, total)
    print("TOTAL:", total, "s")