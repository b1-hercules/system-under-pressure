"""Build SESI 12 (VO-ID) HyperFrames compositions.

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
ORDER = ["b0_hook", "b1_stateless", "b2_redis", "b3_deploy", "b4_race", "b5_lock", "b6_cliff"]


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
<template data-composition-id="sup-sesi-12-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-12-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-12-@ID@']=tl;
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



def node3(i, left, top, name, sub, color, h=170, sub_id=None, sub_b=None, cb=None):
    """Narrow server card (280px). Optional swap label (sub -> sub_b)."""
    lbl = (swap_lbl(sub_id, sub, sub_b, cb) if sub_id else f'<div class="rs">{sub}</div>')
    return (f'    <div id="c{i}" class="node" style="position:absolute;top:{top}px;left:{left}px;width:280px;height:{h}px;opacity:0;'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center;box-sizing:border-box;border-color:{color};">'
            f'<div class="lbl">SERVER</div><div id="v{i}" style="font-size:60px;font-weight:800;color:{color};">{name}</div>{lbl}</div>\n')


# ── B0 · hook: logged in on A, rejected by B ──────────────────────────
b = "b0_hook"
BEATS[b] = dict(file="b0-hook.html", body=title("LOGIN ON A", "WHO ARE YOU?", "var(--rose)")
    + card("c0", 280, 90, 435, 230, "SERVER A &middot; RAM", "#123", "session lives here", MINT)
    + card("c1", 280, 555, 435, 230, "SERVER B &middot; RAM", "EMPTY", "never saw you", ROSE)
    + pills(560, [("p1", "PAY &rarr; SERVER B", SLATE), ("p2", "401 UNAUTHORIZED", ROSE)])
    + pills(640, [("p3", "STATEFUL APP", AMBER)])
    + metric("met", 760, "401 ERROR", "SESSION LOCKED IN SERVER A'S RAM", ROSE, 120, cls="metric"),
    tl="  tl.set('#pl1,#pl2,#met',{opacity:1},0);\n"
    + POP("#c0", at(b, "login"), 20)
    + POP("#p1", at(b, "bayar"), 14)
    + POP("#c1", at(b, "server", 2), 20)
    + PULSE("#c1", at(b, "bingung"))
    + POP("#p2", at(b, "401"), 14)
    + SHAKE("#c1", at(b, "ditendang"))
    + PULSE("#met", at(b, "kenapa"))
    + POP("#p3", at(b, "pool"), 14)
    + PULSE("#c0", at(b, "ram")))

# ── B1 · stateless: identical, disposable nodes ───────────────────────
b = "b1_stateless"
BEATS[b] = dict(file="b1-stateless.html", body=title("STATELESS", "ANY NODE WORKS", "var(--mint)")
    + node3(0, 90, 280, "A", "0 local state", MINT, 200)
    + node3(1, 400, 280, "B", "0 local state", MINT, 200)
    + node3(2, 710, 280, "C", "0 local state", MINT, 200)
    + pills(540, [("p1", "NO USER DATA IN RAM", SLATE), ("p2", "NONE ON DISK", SLATE)])
    + pills(620, [("p3", "ANY REQUEST &rarr; ANY NODE", MINT)])
    + metric("met", 740, "STATELESS", "PURE COMPUTE &middot; NODES ARE DISPOSABLE", MINT, 110, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "stateless"))
    + f"  tl.fromTo('#c0,#c1,#c2',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.45,stagger:0.12}},{at(b, 'server')});\n"
    + POP("#p1", at(b, "ram"), 14)
    + POP("#p2", at(b, "disk"), 14)
    + PULSE("#c0", at(b, "a")) + PULSE("#c1", at(b, "b")) + PULSE("#c2", at(b, "c"))
    + POP("#p3", at(b, "request"), 14)
    + FADE("#met", at(b, "mati"), 0.45)
    + PULSE("#met", at(b, "detik")))

# ── B2 · redis as the shared state store ──────────────────────────────
b = "b2_redis"
BEATS[b] = dict(file="b2-redis.html", body=title("REDIS", "SHARED STATE STORE", "var(--amber)")
    + node3(0, 90, 260, "A", "stateless", SLATE, 190)
    + node3(1, 400, 260, "B", "stateless", SLATE, 190)
    + node3(2, 710, 260, "C", "stateless", SLATE, 190)
    + '    <svg width="1080" height="1660" viewBox="0 0 1080 1660" style="position:absolute;top:0;left:0;">'
    + path("ar1", "M230 462 L440 548", AMBER, 4) + path("ar2", "M540 462 L540 548", AMBER, 4)
    + path("ar3", "M850 462 L640 548", AMBER, 4) + '</svg>\n'
    + f'    <div id="rd" class="node" style="position:absolute;top:550px;left:240px;width:600px;height:150px;opacity:0;'
      f'display:flex;flex-direction:column;align-items:center;justify-content:center;box-sizing:border-box;border-color:{AMBER};">'
      f'<div class="lbl">ONE STORE FOR EVERY SERVER</div><div style="font-size:56px;font-weight:800;color:{AMBER};">REDIS</div></div>\n'
    + pills(740, [("p1", "NOT JUST A CACHE", SLATE), ("p2", "SESSION STORE", AMBER)])
    + metric("met", 850, "&lt; 1 MS", "READ &amp; WRITE SESSIONS &middot; AUTO TTL", AMBER, 120, cls="metric")
    + codebox("cd", 1110, "EXPIRE session:123 3600"),
    tl=POP("#pl1", 0.1)
    + f"  tl.fromTo('#c0,#c1,#c2',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.45,stagger:0.12}},{at(b, 'disimpen')});\n"
    + POP("#rd", at(b, "redis"), 20) + POP("#pl2", at(b, "redis"))
    + POP("#p1", at(b, "cache"), 14)
    + POP("#p2", at(b, "state"), 14)
    + DRAW("#ar1", at(b, "semua"), 0.4) + DRAW("#ar2", at(b, "semua", 1, 0.15), 0.4) + DRAW("#ar3", at(b, "semua", 1, 0.3), 0.4)
    + PULSE("#rd", at(b, "nulis"))
    + FADE("#met", at(b, "waktunya"), 0.45)
    + POP("#cd", at(b, "daluarsah"), 16)
    + PULSE("#cd", at(b, "otomatis")))

# ── B3 · rolling deploy, zero downtime ────────────────────────────────
b = "b3_deploy"
BEATS[b] = dict(file="b3-deploy.html", body=title("ROLLING DEPLOY", "ZERO DOWNTIME", "var(--mint)")
    + node3(0, 90, 270, "A", "SERVING", MINT, 200, "w0", "UPDATING", AMBER)
    + node3(1, 400, 270, "B", "SERVING", MINT, 200, "w1", "COVERS A", MINT)
    + node3(2, 710, 270, "C", "SERVING", MINT, 200)
    + pills(510, [("p1", "NEW CODE &rarr; RESTART", AMBER)])
    + row2("r1", 590, 120, MINT, "USER MID-CHECKOUT", "no interruption", "OK", "r1v", MINT, 30)
    + row2("r2", 730, 120, AMBER, "REDIS", "sessions survive the restart", "LIVE", "r2v", AMBER, 30)
    + pills(880, [("p2", "0 USERS LOGGED OUT", MINT)])
    + metric("met", 970, "0 DOWNTIME", "SCALE OUT &amp; ROLLING UPDATES FREELY", MINT),
    tl=POP("#pl1", 0.1)
    + f"  tl.fromTo('#c0,#c1,#c2',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.45,stagger:0.12}},{at(b, 'stateless')});\n"
    + SWAP("w0", at(b, "matikan")) + TO("#v0", f"color:'{AMBER}',duration:0.3", at(b, "matikan"))
    + POP("#p1", at(b, "kode"), 14)
    + PULSE("#c0", at(b, "nyalain"))
    + POP("#r1", at(b, "transaksi"), 20) + FADE("#r1v", at(b, "ngerasain"), 0.3)
    + SWAP("w1", at(b, "dilayani")) + PULSE("#c1", at(b, "dilayani"))
    + POP("#r2", at(b, "redis"), 20) + FADE("#r2v", at(b, "redis"), 0.3)
    + POP("#pl2", at(b, "keluar"))
    + POP("#p2", at(b, "keluar"), 14)
    + FADE("#met", at(b, "nol"), 0.45)
    + PULSE("#met", at(b, "downtime")))

# ── B4 · race condition: double payment ───────────────────────────────
b = "b4_race"
BEATS[b] = dict(file="b4-race.html", body=title("DOUBLE CLICK", "RACE CONDITION", "var(--rose)")
    + pills(260, [("p1", "2 CLICKS &middot; SAME MOMENT", AMBER)])
    + card("c0", 340, 90, 435, 210, "REQ 1 &rarr; SERVER A", "PAY $50", "charges the balance", SLATE)
    + card("c1", 340, 555, 435, 210, "REQ 2 &rarr; SERVER B", "PAY $50", "charges it again", SLATE)
    + card("bal", 600, 90, 900, 230, "USER BALANCE", '$<span id="bv">200</span>', "both charges land in the same second", MINT)
    + metric("met", 900, "&minus;$100", "TWO SERVERS RUN THE SAME ACTION", ROSE, 120, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#p1", at(b, "kali"), 14)
    + POP("#c0", at(b, "pertama"), 20)
    + POP("#c1", at(b, "kedua"), 20)
    + POP("#bal", at(b, "motong"), 20)
    + PULSE("#c0", at(b, "50")) + PULSE("#c1", at(b, "50"))
    + COUNT("#bv", 200, 100, at(b, "kepotong"), 0.8) + TO("#bal div", f"color:'{ROSE}',duration:0.3", at(b, "kepotong"))
    + FADE("#met", at(b, "100"), 0.45) + SHAKE("#bal", at(b, "100"))
    + POP("#pl2", at(b, "race"))
    + PULSE("#met", at(b, "condition")))

# ── B5 · redis distributed lock ───────────────────────────────────────
b = "b5_lock"
BEATS[b] = dict(file="b5-lock.html", body=title("DISTRIBUTED", "LOCK", "var(--amber)")
    + row2("r1", 260, 120, MINT, "SERVER A", "SET NX &rarr; key created", "LOCKED", "r1v", MINT, 30)
    + row2("r2", 400, 120, ROSE, "SERVER B", "SET NX &rarr; key exists", "WAIT", "r2v", ROSE, 30)
    + codebox("cd", 550, "SET lock:order:123 a NX EX 10", AMBER)
    + pills(680, [("p1", "EX 10 &middot; AUTO-RELEASE IF A CRASHES", AMBER)])
    + row2("r3", 770, 120, MINT, "PAYMENT DONE", "DEL lock:order:123", "1 CHARGE", "r3v", MINT, 30)
    + metric("met", 940, "MUTEX LOCK", "THE BALANCE IS CHARGED ONCE", AMBER),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "lock"))
    + POP("#r1", at(b, "minta"), 20)
    + POP("#cd", at(b, "perintahnya"), 16)
    + PULSE("#cd", at(b, "berhasil"))
    + FADE("#r1v", at(b, "dapat"), 0.3)
    + POP("#r2", at(b, "b"), 20)
    + FADE("#r2v", at(b, "ditolak"), 0.3) + SHAKE("#r2", at(b, "nunggu"))
    + POP("#p1", at(b, "batas"), 14)
    + PULSE("#p1", at(b, "crash"))
    + POP("#r3", at(b, "selesai"), 20) + FADE("#r3v", at(b, "dihapus"), 0.3)
    + FADE("#met", at(b, "saldo"), 0.45)
    + PULSE("#met", at(b, "sekali")))

# ── B6 · stateful vs stateless + cliffhanger to Session 13 ────────────
b = "b6_cliff"
BEATS[b] = dict(file="b6-cliff.html", body=title("STATEFUL VS", "STATELESS", "var(--mint)")
    + lines_card("c0", 260, 90, 435, 420, "STATEFUL &middot; FRAGILE", "LOCAL RAM", ROSE,
                 [("l0a", "CRASH = LOGOUT", ROSE), ("l0b", "NO SAFE SCALE-DOWN", ROSE), ("l0c", "LOCAL LOCKS ONLY", ROSE)])
    + lines_card("c1", 260, 555, 435, 420, "STATELESS &middot; SCALES", "REDIS", MINT,
                 [("l1a", "AUTOSCALE FREELY", MINT), ("l1b", "ZERO DOWNTIME", MINT), ("l1c", "DISTRIBUTED LOCK", MINT)])
    + pills(720, [("p1", "CLONE SERVERS AT WILL", MINT)])
    + metric("q", 830, "ALL GREEN, STILL DOWN?", "10 SERVERS UP &middot; THE SITE IS DEAD", ROSE)
    + metric("cta", 1050, "NEXT &middot; SESSION 13", "ALL SERVERS UP, SYSTEM STILL DOWN", MINT),
    tl=POP("#pl1", 0.1)
    + POP("#c0", at(b, "stateful"), 20)
    + FADE("#l0a", at(b, "ngikut"), 0.3) + FADE("#l0b", at(b, "satu"), 0.3) + FADE("#l0c", at(b, "mesin"), 0.3)
    + POP("#c1", at(b, "stateless"), 20) + POP("#pl2", at(b, "stateless"))
    + FADE("#l1a", at(b, "bebas"), 0.3) + FADE("#l1b", at(b, "nambah"), 0.3) + FADE("#l1c", at(b, "kapan"), 0.3)
    + POP("#p1", at(b, "digandain"), 14)
    + FADE("#q", at(b, "gimana"), 0.45)
    + PULSE("#q", at(b, "total"))
    + FADE("#cta", at(b, "sesi"), 0.5)
    + PULSE("#cta", at(b, "mati", 2)))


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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 12 — STATELESS IS A MUST")
    p = p.replace(">SESSION 01<", ">SESSION 12<").replace("SESSION 01", "SESSION 12")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-12-id"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-12-id']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 12 · VO-ID · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-12-{t["id"]}"\n'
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
