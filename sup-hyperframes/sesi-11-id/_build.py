"""Build SESI 11 (VO-ID) HyperFrames compositions.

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
ORDER = ["b0_hook", "b1_slow", "b2_reqbuf", "b3_static", "b4_rate", "b5_circuit", "b6_cliff"]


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
<template data-composition-id="sup-sesi-11-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-11-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-11-@ID@']=tl;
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
AX = "#2A3644"


# ── JS timeline helpers (Python side, keeps GSAP braces out of f-strings) ──
def POP(sel, t, y=24):
    return f"  pop('{sel}',{t},{y});\n"


def PULSE(sel, t):
    return f"  pulse('{sel}',{t});\n"


def FADE(sel, t, d=0.5):
    return f"  tl.fromTo('{sel}',{{opacity:0}},{{opacity:1,duration:{d}}},{t});\n"


def DRAW(sel, t, d=0.8):
    return (f"  tl.fromTo('{sel}',{{strokeDashoffset:1}},"
            f"{{strokeDashoffset:0,duration:{d},ease:'power1.inOut'}},{t});\n")


def TO(sel, props, t):
    return f"  tl.to('{sel}',{{{props}}},{t});\n"


def COUNT(sel, a, b_, t, d=0.9, suf=""):
    return f"  count('{sel}',{a},{b_},{t},{d},'{suf}');\n"


def SHAKE(sel, t):
    return f"  tl.to('{sel}',{{x:10,duration:0.07,yoyo:true,repeat:5,ease:'sine.inOut'}},{t});\n"


# ── HTML helpers ──
def title(l1, l2, c2="var(--mint)"):
    return (f'    <div style="position:absolute;top:70px;left:0;width:1080px;">\n'
            f'      <div class="punch" id="pl1" style="opacity:0;">{l1}</div>\n'
            f'      <div class="punch" id="pl2" style="opacity:0;margin-top:4px;color:{c2};">{l2}</div></div>\n')


def pills(top, items):
    spans = "".join(f'<span id="{i}" class="pill" style="opacity:0;color:{c};border-color:{c};">{t}</span>'
                    for i, t, c in items)
    return (f'    <div style="position:absolute;top:{top}px;left:0;width:1080px;display:flex;'
            f'justify-content:center;gap:24px;">{spans}</div>\n')


def path(id_, d, color, w=6, op=1.0):
    return (f'<path id="{id_}" d="{d}" pathLength="1" fill="none" stroke="{color}" stroke-width="{w}" '
            f'stroke-linecap="butt" stroke-linejoin="round" opacity="{op}" '
            f'style="stroke-dasharray:1 1;stroke-dashoffset:1;"/>')


def card(id_, top, left, w, h, label, value, sub, color, vid=None):
    vid_attr = f' id="{vid}"' if vid else ""
    return (f'    <div id="{id_}" class="node" style="position:absolute;top:{top}px;left:{left}px;'
            f'width:{w}px;height:{h}px;opacity:0;">\n'
            f'      <div class="lbl">{label}</div>\n'
            f'      <div{vid_attr} style="font-size:60px;font-weight:800;color:{color};">{value}</div>\n'
            f'      <div class="rs">{sub}</div></div>\n')


def legend(items, bottom=22):
    keys = "".join(f'<span style="display:inline-flex;align-items:center;gap:10px;">'
                   f'<span style="display:inline-block;width:34px;height:6px;background:{c};"></span>{t}</span>'
                   for t, c in items)
    return (f'      <div class="rs" style="position:absolute;bottom:{bottom}px;left:0;width:100%;display:flex;'
            f'justify-content:center;gap:34px;margin:0;">{keys}</div>\n')


AXES = (f'<line x1="60" y1="380" x2="820" y2="380" stroke="{AX}" stroke-width="2"/>'
        f'<line x1="60" y1="20" x2="60" y2="380" stroke="{AX}" stroke-width="2"/>')


def chart(id_, top, h, svg, extra=""):
    return (f'    <div id="{id_}" class="node" style="position:absolute;top:{top}px;left:90px;width:900px;'
            f'height:{h}px;opacity:0;">\n'
            f'      <svg width="840" height="400" viewBox="0 0 840 400" style="position:absolute;top:30px;left:30px;">'
            f'{AXES}{svg}</svg>\n{extra}    </div>\n')


# ── shared bits for Sesi 05 ───────────────────────────────────────────
def bar(id_, color, h=18, w="100%"):
    """Track + fill; fill starts at width 0 and is animated with TO()."""
    return (f'<div style="width:{w};height:{h}px;background:#16212C;border-radius:{h // 2}px;overflow:hidden;margin-top:14px;">'
            f'<div id="{id_}" style="width:0%;height:100%;background:{color};border-radius:{h // 2}px;"></div></div>')


def swap_lbl(i, a, b_, cb=ROSE):
    """Two stacked labels: `a` visible, `b_` hidden until swapped."""
    return (f'<div style="position:relative;height:34px;width:100%;margin-top:10px;">'
            f'<div class="rs" id="{i}s" style="position:absolute;left:0;right:0;margin:0;text-align:center;">{a}</div>'
            f'<div class="rs" id="{i}e" style="position:absolute;left:0;right:0;margin:0;text-align:center;opacity:0;color:{cb};">{b_}</div></div>')


def SWAP(i, t):
    return TO(f"#{i}s", "opacity:0,duration:0.2", t) + FADE(f"#{i}e", t, 0.3)


def FILL(sel, pct, t, d=0.6, extra=""):
    return TO(sel, f"width:'{pct}%',duration:{d},ease:'power2.out'{extra}", t)


import math


def ileg(items, bottom=22):
    """Legend whose items start hidden (ids animate in with FADE)."""
    keys = "".join(f'<span id="{i}" style="display:inline-flex;align-items:center;gap:10px;opacity:0;">'
                   f'<span style="display:inline-block;width:34px;height:6px;background:{c};"></span>{t}</span>'
                   for i, t, c in items)
    return (f'      <div class="rs" style="position:absolute;bottom:{bottom}px;left:0;width:100%;display:flex;'
            f'justify-content:center;gap:34px;margin:0;">{keys}</div>\n')


def HGT(sel, px, t, d=0.7):
    return TO(sel, f"height:'{px}px',duration:{d},ease:'power2.out'", t)


def row2(id_, top, h, color, head, sub, right="", rid="", rcolor=MINT, fs=32):
    r = (f'<div id="{rid}" style="margin-left:auto;font-size:30px;font-weight:800;color:{rcolor};opacity:0;">{right}</div>'
         if right else "")
    return (f'    <div id="{id_}" class="node row" style="top:{top}px;height:{h}px;">'
            f'<div class="chip" style="background:{color};height:{h - 40}px;"></div>'
            f'<div><div class="rt" style="font-size:{fs}px;">{head}</div><div class="rs">{sub}</div></div>{r}</div>\n')


def mesh(n, r, cx, cy, color, w, op, dot):
    pts = [(cx + r * math.cos(2 * math.pi * k / n - math.pi / 2), cy + r * math.sin(2 * math.pi * k / n - math.pi / 2))
           for k in range(n)]
    # 40 nodes = 780 chords, which renders as a solid disc. Draw only the chords of every 5th node
    # so the web stays readable; the on-screen count still says the true total.
    hub = range(n) if n <= 8 else range(0, n, 5)
    pairs = {tuple(sorted((i, j))) for i in hub for j in range(n) if j != i}
    lines = "".join(f'<line x1="{pts[i][0]:.1f}" y1="{pts[i][1]:.1f}" x2="{pts[j][0]:.1f}" y2="{pts[j][1]:.1f}"/>'
                    for i, j in sorted(pairs))
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{dot}"/>' for x, y in pts)
    return (f'<g id="LID" opacity="0" stroke="{color}" stroke-width="{w}" stroke-opacity="{op}">{lines}</g>'
            f'<g fill="{SLATE}">{dots}</g>')



def lines_card(id_, top, left, w, h, label, value, color, rows):
    """Card with a label, big value, and hidden rows (each row fades in by id)."""
    rs = "".join(f'<div id="{i}" class="rt" style="font-size:28px;margin-top:14px;opacity:0;color:{c};">{t}</div>'
                 for i, t, c in rows)
    return (f'    <div id="{id_}" class="node" style="position:absolute;top:{top}px;left:{left}px;width:{w}px;'
            f'height:{h}px;opacity:0;">\n'
            f'      <div class="lbl">{label}</div>\n'
            f'      <div style="font-size:64px;font-weight:800;color:{color};">{value}</div>\n'
            f'      {rs}</div>\n')


def flow3(names, subs, colors):
    """CLIENT -> LB -> BACKEND, three boxes plus two drawn arrows (ids n0..n2, ar1, ar2)."""
    out = ""
    for k, (n, s, c) in enumerate(zip(names, subs, colors)):
        out += (f'    <div id="n{k}" class="node" style="position:absolute;top:280px;left:{90 + k * 320}px;width:260px;'
                f'height:180px;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;'
                f'box-sizing:border-box;border-color:{c};"><div style="font-size:36px;font-weight:800;color:{c};">{n}</div>'
                f'<div class="rs" style="text-align:center;">{s}</div></div>\n')
    out += ('    <svg width="1080" height="1660" viewBox="0 0 1080 1660" style="position:absolute;top:0;left:0;">'
            + path("ar1", "M352 370 L408 370", SLATE, 5) + path("ar2", "M672 370 L728 370", SLATE, 5) + '</svg>\n')
    return out


def metric(id_, top, text, unit, color, size=None, vid=None, cls="punch"):
    fs = f"font-size:{size}px;" if size else ""
    v = f' id="{vid}"' if vid else ""
    return (f'    <div id="{id_}" style="position:absolute;top:{top}px;left:0;width:1080px;text-align:center;opacity:0;">\n'
            f'      <div class="{cls}"{v} style="color:{color};{fs}">{text}</div>\n'
            f'      <div class="munit" style="margin-top:14px;">{unit}</div></div>\n')



def codebox(id_, top, text, color=SLATE):
    return (f'    <div id="{id_}" class="node" style="position:absolute;top:{top}px;left:90px;width:900px;height:96px;opacity:0;'
            f'display:flex;align-items:center;justify-content:center;box-sizing:border-box;">'
            f'<div class="rt" style="font-size:30px;color:{color};">{text}</div></div>\n')


FULLTXT = "FULL &rarr; SENT TO BACKEND"


def barcard(id_, top, label, fid, color, sub_id, sub):
    return (f'    <div id="{id_}" class="node" style="position:absolute;top:{top}px;left:90px;width:900px;height:200px;opacity:0;">\n'
            f'      <div class="lbl">{label}</div>\n'
            f'      {bar(fid, color, 30, "90%")}\n'
            f'      {swap_lbl(sub_id, sub, FULLTXT, MINT)}</div>\n')


# ── B0 · hook: one door, many jobs ────────────────────────────────────
b = "b0_hook"
BEATS[b] = dict(file="b0-hook.html", body=title("ONE DOOR", "REVERSE PROXY", "var(--mint)")
    + f'    <div id="gw" class="node" style="position:absolute;top:270px;left:240px;width:600px;height:150px;opacity:0;'
      f'display:flex;flex-direction:column;align-items:center;justify-content:center;box-sizing:border-box;border-color:{MINT};">'
      f'<div class="lbl">ALL TRAFFIC ENTERS HERE</div><div style="font-size:52px;font-weight:800;color:{MINT};">NGINX / ENVOY</div></div>\n'
    + pills(470, [("j1", "TLS", AMBER), ("j2", "READ HTTP", SLATE), ("j3", "BUFFER SLOW CLIENTS", MINT)])
    + pills(550, [("j4", "STATIC FILES", SLATE), ("j5", "RATE LIMIT", AMBER), ("j6", "ACCESS LOG", SLATE)])
    + metric("met", 680, "1 DOOR", "EVERY INFRA JOB IN ONE PLACE", MINT, 120, cls="metric"),
    tl="  tl.set('#pl1,#pl2,#met',{opacity:1},0);\n"
    + POP("#gw", at(b, "proxy"), 20)
    + PULSE("#gw", at(b, "pintu"))
    + POP("#j1", at(b, "enkripsi"), 14)
    + POP("#j2", at(b, "baca"), 14)
    + POP("#j3", at(b, "nampung"), 14)
    + POP("#j4", at(b, "nyajiin"), 14)
    + POP("#j5", at(b, "ngebatasin"), 14)
    + POP("#j6", at(b, "nyatet"), 14)
    + PULSE("#met", at(b, "semuanya"))
    + PULSE("#gw", at(b, "pintu", 2)))

# ── B1 · the slow client problem ──────────────────────────────────────
b = "b1_slow"
BEATS[b] = dict(file="b1-slow.html", body=title("SLOW CLIENT", "WORKER BLOCKED", "var(--rose)")
    + card("c0", 270, 90, 435, 230, "MOBILE CLIENT", "1 B/s", "bad signal", ROSE)
    + card("c1", 270, 555, 435, 230, "BACKEND WORKER", "WAITING", "no proxy in front", ROSE)
    + pills(560, [("p1", "1 SLOW USER = 1 STUCK WORKER", ROSE)])
    + card("wk", 660, 90, 900, 230, "FREE WORKERS &middot; BACKEND POOL", "200", "a few hundred slow users is enough", MINT, vid="wn")
    + metric("met", 960, "SLOWLORIS", "THE SERVER DIES WITHOUT HIGH TRAFFIC", ROSE),
    tl=POP("#pl1", 0.1)
    + POP("#c0", at(b, "hp"), 20)
    + PULSE("#c0", at(b, "byte"))
    + POP("#c1", at(b, "proksi"), 20)
    + POP("#pl2", at(b, "worker"))
    + POP("#p1", at(b, "nungguin"), 14)
    + POP("#wk", at(b, "ratus"), 20)
    + COUNT("#wn", 200, 0, at(b, "habis"), 1.0) + TO("#wn", f"color:'{ROSE}',duration:0.4", at(b, "habis"))
    + SHAKE("#wk", at(b, "mati"))
    + FADE("#met", at(b, "serangan"), 0.45)
    + PULSE("#met", at(b, "slowlorys")))

# ── B2 · request buffering ────────────────────────────────────────────
b = "b2_reqbuf"
BEATS[b] = dict(file="b2-reqbuf.html", body=title("REQUEST", "BUFFERING", "var(--mint)")
    + flow3(["CLIENT", "PROXY", "BACKEND"], ["1 byte/s", "waits for it", "one fast burst"], [ROSE, MINT, SLATE])
    + barcard("bc", 510, "PROXY BUFFER &middot; MEMORY OR DISK", "bf", MINT, "bs", "filling slowly&hellip;")
    + card("t0", 760, 90, 435, 210, "BACKEND TIME", "5 ms", "full request at once", MINT)
    + card("t1", 760, 555, 435, 210, "WORKER", "FREE", "ready for the next one", MINT)
    + pills(1010, [("p1", "BACKEND NEVER SEES THE SLOW CLIENT", SLATE)]),
    tl=POP("#pl1", 0.1)
    + f"  tl.fromTo('#n0,#n1,#n2',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.45,stagger:0.12}},{at(b, 'reverse')});\n"
    + POP("#pl2", at(b, "nampung"))
    + DRAW("#ar1", at(b, "lambat"), 0.6)
    + POP("#bc", at(b, "buffer"), 20) + FILL("#bf", 100, at(b, "buffer"), 4.0)
    + PULSE("#bc", at(b, "requestnya")) + SWAP("bs", at(b, "requestnya"))
    + DRAW("#ar2", at(b, "dikirim"), 0.3) + PULSE("#n2", at(b, "sekaligus"))
    + POP("#t0", at(b, "5"), 20)
    + POP("#t1", at(b, "bebas"), 20)
    + POP("#p1", at(b, "pernah"), 14)
    + PULSE("#p1", at(b, "kliennya")))

# ── B3 · response buffering + static offload ──────────────────────────
b = "b3_static"
BEATS[b] = dict(file="b3-static.html", body=title("RESPONSE BUFFER", "&amp; STATIC OFFLOAD", "var(--amber)")
    + row2("r1", 260, 130, MINT, "BACKEND &rarr; PROXY", "sent fast, worker freed", "FAST", "r1v", MINT, 30)
    + row2("r2", 410, 130, ROSE, "PROXY &rarr; SLOW CLIENT", "trickled out slowly", "SLOW", "r2v", ROSE, 30)
    + row2("r3", 600, 130, SLATE, "GET /static/app.js", "served from disk, app untouched", "DISK", "r3v", SLATE, 30)
    + pills(760, [("g1", "GZIP ON", MINT), ("g2", "BROTLI ON", MINT), ("g3", "CACHE 1Y", AMBER)])
    + metric("met", 880, "&gt;90%", "OF REQUESTS ON A TYPICAL SITE SKIP THE APP", AMBER, 130, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#r1", at(b, "response"), 20) + FADE("#r1v", at(b, "bebas"), 0.3)
    + POP("#r2", at(b, "nyuapkan"), 20) + FADE("#r2v", at(b, "lambat"), 0.3)
    + POP("#pl2", at(b, "file"))
    + POP("#r3", at(b, "javascript"), 20)
    + FADE("#r3v", at(b, "disk"), 0.3)
    + POP("#g1", at(b, "compress"), 14) + POP("#g2", at(b, "compress", 1, 0.2), 14)
    + POP("#g3", at(b, "dikasih"), 14)
    + FADE("#met", at(b, "90"), 0.45)
    + PULSE("#met", at(b, "aplikasi", 2)))

# ── B4 · rate limiting: token bucket ──────────────────────────────────
b = "b4_rate"
BEATS[b] = dict(file="b4-rate.html", body=title("RATE LIMIT", "TOKEN BUCKET", "var(--amber)")
    + card("bk", 260, 90, 900, 210, "TOKEN BUCKET &middot; PER IP", "10", "tokens left &middot; refills 10/s", AMBER, vid="tk")
    + pills(510, [("p1", "1 REQUEST = 1 TOKEN", SLATE)])
    + row2("r1", 590, 120, MINT, "TOKENS LEFT", "request passes to backend", "PASS", "r1v", MINT, 30)
    + row2("r2", 730, 120, ROSE, "BUCKET EMPTY", "rejected at the proxy", "429", "r2v", ROSE, 30)
    + codebox("cd", 880, "rate=10r/s; limit_req_status 429;")
    + metric("met", 1010, "429 TOO MANY", "REJECTED REQUESTS NEVER REACH THE BACKEND", AMBER),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "token"))
    + POP("#bk", at(b, "token"), 20)
    + PULSE("#bk", at(b, "10"))
    + POP("#p1", at(b, "satu"), 14)
    + POP("#r1", at(b, "token", 3), 20) + FADE("#r1v", at(b, "token", 3), 0.3)
    + COUNT("#tk", 10, 0, at(b, "tokennya"), 0.8) + TO("#tk", f"color:'{ROSE}',duration:0.3", at(b, "habis"))
    + POP("#r2", at(b, "proxy"), 20) + FADE("#r2v", at(b, "error"), 0.3)
    + POP("#cd", at(b, "terlalu"), 16)
    + FADE("#met", at(b, "back"), 0.45)
    + PULSE("#met", at(b, "kesentuh")))

# ── B5 · circuit breaker ──────────────────────────────────────────────
b = "b5_circuit"
BEATS[b] = dict(file="b5-circuit.html", body=title("CIRCUIT", "BREAKER", "var(--rose)")
    + row2("r1", 260, 130, MINT, "CLOSED", "traffic flows normally", "OK", "r1v", MINT, 32)
    + row2("r2", 420, 130, ROSE, "OPEN", "3 failures &rarr; stop traffic", "STOP", "r2v", ROSE, 32)
    + row2("r3", 580, 130, AMBER, "HALF-OPEN", "1 test request", "TEST", "r3v", AMBER, 32)
    + pills(750, [("p1", "SUCCESS &rarr; CLOSED", MINT), ("p2", "FAIL &rarr; OPEN", ROSE)])
    + codebox("cd", 840, "max_fails=3 fail_timeout=30s;")
    + metric("met", 980, "30s", "COOL-DOWN BEFORE THE TEST", AMBER, 120, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#r1", at(b, "ngejagain"), 20) + FADE("#r1v", at(b, "ngejagain"), 0.3)
    + POP("#r2", at(b, "error"), 20)
    + POP("#pl2", at(b, "breaker"))
    + FADE("#r2v", at(b, "kebuka"), 0.3) + SHAKE("#r2", at(b, "stop"))
    + FADE("#met", at(b, "30"), 0.45) + POP("#cd", at(b, "detik"), 16)
    + POP("#r3", at(b, "percobaan"), 20) + FADE("#r3v", at(b, "setengah"), 0.3)
    + POP("#p1", at(b, "sukses"), 14) + PULSE("#r1", at(b, "ditutup"))
    + POP("#p2", at(b, "gagal"), 14)
    + PULSE("#r2", at(b, "kebuka", 2)))

# ── B6 · proxy vs app + cliffhanger to Session 12 ─────────────────────
b = "b6_cliff"
BEATS[b] = dict(file="b6-cliff.html", body=title("PROXY VS APP", "SPLIT THE JOBS", "var(--mint)")
    + lines_card("c0", 260, 90, 435, 420, "PROXY &middot; CHEAP", "EDGE", MINT,
                 [("l0a", "TLS &middot; BUFFER", MINT), ("l0b", "STATIC FILES", MINT), ("l0c", "RATE LIMIT", MINT), ("l0d", "CIRCUIT BREAKER", MINT)])
    + lines_card("c1", 260, 555, 435, 420, "APP &middot; EXPENSIVE", "LOGIC", AMBER,
                 [("l1a", "BUSINESS RULES", AMBER), ("l1b", "DB QUERIES", AMBER), ("l1c", "REDIS &middot; QUEUE", AMBER)])
    + pills(720, [("p1", "PROXY: CHEAP, EASY TO SCALE", MINT)])
    + metric("q", 830, "WHO ARE YOU?", "LOGGED IN ON A &middot; SERVER B HAS NO IDEA", ROSE)
    + metric("cta", 1050, "NEXT &middot; SESSION 12", "STATELESS IS A MUST", MINT),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "aturannya"))
    + POP("#c0", at(b, "jaringan"), 20) + FADE("#l0a", at(b, "jaringan", 1, 0.3), 0.3)
    + FADE("#l0b", at(b, "protokol"), 0.3)
    + FADE("#l0c", at(b, "proteksi"), 0.3)
    + FADE("#l0d", at(b, "proksi"), 0.3)
    + POP("#p1", at(b, "murah"), 14)
    + POP("#c1", at(b, "aplikasi"), 20)
    + FADE("#l1a", at(b, "logika"), 0.3) + FADE("#l1b", at(b, "logika", 1, 0.3), 0.3) + FADE("#l1c", at(b, "logika", 1, 0.6), 0.3)
    + FADE("#q", at(b, "login"), 0.45)
    + PULSE("#q", at(b, "kenal"))
    + FADE("#cta", at(b, "sesi"), 0.5)
    + PULSE("#cta", at(b, "stateless")))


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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 11 — ONE DOOR FOR EVERYTHING")
    p = p.replace(">SESSION 01<", ">SESSION 11<").replace("SESSION 01", "SESSION 11")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-11-id"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-11-id']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 11 · VO-ID · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-11-{t["id"]}"\n'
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
