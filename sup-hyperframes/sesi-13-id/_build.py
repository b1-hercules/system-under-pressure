"""Build SESI 13 (VO-ID) HyperFrames compositions.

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
ORDER = ["b0_hook", "b1_ha", "b2_mode", "b3_split", "b4_quorum", "b5_rto", "b6_cliff"]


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
<template data-composition-id="sup-sesi-13-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-13-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-13-@ID@']=tl;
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



def lcard(id_, top, left, label, vid, val, fid, color, sub):
    """Load card: label, big value, bar, sub-label."""
    return (f'    <div id="{id_}" class="node" style="position:absolute;top:{top}px;left:{left}px;width:435px;height:250px;opacity:0;">\n'
            f'      <div class="lbl">{label}</div>\n'
            f'      <div id="{vid}" style="font-size:56px;font-weight:800;color:{color};">{val}</div>\n'
            f'      {bar(fid, color, 24, "90%")}\n'
            f'      <div class="rs" style="margin-top:12px;">{sub}</div></div>\n')


def svg(*paths):
    return ('    <svg width="1080" height="1660" viewBox="0 0 1080 1660" style="position:absolute;top:0;left:0;">'
            + "".join(paths) + '</svg>\n')


# ── B0 · hook: all servers green, site dead ───────────────────────────
b = "b0_hook"
BEATS[b] = dict(file="b0-hook.html", body=title("ALL GREEN", "SITE STILL DOWN", "var(--rose)")
    + f'    <div id="lb" class="node" style="position:absolute;top:270px;left:240px;width:600px;height:140px;opacity:0;'
      f'display:flex;flex-direction:column;align-items:center;justify-content:center;box-sizing:border-box;border-color:{AMBER};">'
      f'<div class="lbl">THE ONLY FRONT DOOR</div><div id="lbv" style="font-size:50px;font-weight:800;color:{AMBER};">1 LOAD BALANCER</div></div>\n'
    + svg(path("ar1", "M540 410 L230 470", SLATE, 4), path("ar2", "M540 410 L540 470", SLATE, 4), path("ar3", "M540 410 L850 470", SLATE, 4))
    + node3(0, 90, 470, "UP", "cpu 5%", MINT, 170)
    + node3(1, 400, 470, "UP", "cpu 5%", MINT, 170)
    + node3(2, 710, 470, "+8", "more &middot; cpu 5%", MINT, 170)
    + pills(690, [("p1", "10 SERVERS &middot; ALL GREEN", MINT), ("p2", "USERS: SITE DOWN", ROSE)])
    + metric("met", 790, "1 SPOF", "EVERY NODE UP &middot; THE DOOR IS DEAD", ROSE, 120, cls="metric"),
    tl="  tl.set('#pl1,#pl2,#met',{opacity:1},0);\n"
    + f"  tl.fromTo('#c0,#c1,#c2',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.45,stagger:0.12}},{at(b, 'server')});\n"
    + PULSE("#c1", at(b, "hijau"))
    + POP("#p1", at(b, "cpu"), 14)
    + POP("#p2", at(b, "ngeluh"), 14)
    + POP("#lb", at(b, "depan"), 20)
    + DRAW("#ar1", at(b, "depan", 1, 0.3), 0.4) + DRAW("#ar2", at(b, "depan", 1, 0.4), 0.4) + DRAW("#ar3", at(b, "depan", 1, 0.5), 0.4)
    + PULSE("#lb", at(b, "kembaran"))
    + TO("#lbv", f"color:'{ROSE}',duration:0.3", at(b, "mati", 2)) + SHAKE("#lb", at(b, "mati", 2))
    + TO("#ar1,#ar2,#ar3", "opacity:0.15,duration:0.4", at(b, "putus"))
    + PULSE("#met", at(b, "single"))
    + PULSE("#p2", at(b, "failure")))

# ── B1 · high availability: everything in pairs ───────────────────────
b = "b1_ha"
BEATS[b] = dict(file="b1-ha.html", body=title("HIGH AVAILABILITY", "ZERO SPOF", "var(--mint)")
    + pills(260, [("k1", "CABLE", SLATE), ("k2", "SWITCH", SLATE), ("k3", "LOAD BALANCER", SLATE), ("k4", "DATABASE", SLATE)])
    + card("la", 360, 90, 435, 200, "PATH 1", "LB-A", swap_lbl("sa", "active", "DOWN", ROSE), MINT)
    + card("lb", 360, 555, 435, 200, "PATH 2", "LB-B", "its pair", MINT)
    + svg(*[path(f"x{i}", f"M{x0} 560 L{x1} 680", SLATE, 3) for i, (x0, x1) in
            enumerate([(307, 230), (307, 540), (307, 850), (773, 230), (773, 540), (773, 850)])])
    + node3(0, 90, 680, "APP", "server", SLATE, 200)
    + node3(1, 400, 680, "APP", "server", SLATE, 200)
    + node3(2, 710, 680, "APP", "server", SLATE, 200)
    + pills(910, [("p1", "EVERY PIECE HAS A PAIR", MINT)])
    + metric("met", 1000, "DUAL PATH", "ONE FAILS &middot; THE OTHER TAKES OVER", MINT),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "availability"))
    + POP("#k1", at(b, "kabel"), 14) + POP("#k2", at(b, "switch"), 14)
    + POP("#k3", at(b, "load"), 14) + POP("#k4", at(b, "database"), 14)
    + POP("#p1", at(b, "pasangan"), 14)
    + f"  tl.fromTo('#c0,#c1,#c2',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.45,stagger:0.12}},{at(b, 'dua')});\n"
    + POP("#la", at(b, "jalur"), 20)
    + POP("#lb", at(b, "load", 2), 20)
    + "".join(DRAW(f"#x{i}", at(b, "nyambung", 1, i * 0.08), 0.4) for i in range(6))
    + SHAKE("#la", at(b, "putus")) + SWAP("sa", at(b, "putus")) + TO("#x0,#x1,#x2", "opacity:0.15,duration:0.4", at(b, "putus")) + TO("#la", f"borderColor:'{ROSE}',duration:0.4", at(b, "putus"))
    + FADE("#met", at(b, "satunya"), 0.45)
    + PULSE("#lb", at(b, "langsung"))
    + PULSE("#met", at(b, "ambil")))

# ── B2 · active-passive vs active-active ──────────────────────────────
b = "b2_mode"
BEATS[b] = dict(file="b2-mode.html", body=title("ACTIVE-PASSIVE", "VS ACTIVE-ACTIVE", "var(--amber)")
    + pills(260, [("h1", "ACTIVE-PASSIVE", SLATE)])
    + lcard("a0", 330, 90, "NODE A &middot; ACTIVE", "va0", "0%", "fa0", MINT, "does all the work")
    + lcard("a1", 330, 555, "NODE B &middot; STANDBY", "va1", "0%", "fa1", SLATE, "waits, checks heartbeat")
    + pills(610, [("hb", "HEARTBEAT", SLATE), ("w50", "50% CAPACITY IDLE", AMBER)])
    + pills(690, [("h2", "ACTIVE-ACTIVE", MINT)])
    + lcard("b0", 770, 90, "NODE 1", "vb0", "0%", "fb0", MINT, "shares the load")
    + lcard("b1", 770, 555, "NODE 2", "vb1", "0%", "fb1", MINT, "shares the load")
    + pills(1050, [("p1", "ONE FAILS &rarr; SURVIVOR AT 100%", ROSE)])
    + metric("met", 1130, "A/P VS A/A", "SIMPLE &amp; WASTEFUL VS EFFICIENT &amp; NEEDS HEADROOM", AMBER),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "masangnya"))
    + POP("#h1", at(b, "pertama"), 14)
    + POP("#a0", at(b, "server"), 20) + FILL("#fa0", 100, at(b, "kerja"), 0.6) + COUNT("#va0", 0, 100, at(b, "kerja"), 0.6, "%")
    + POP("#a1", at(b, "siaga"), 20)
    + POP("#hb", at(b, "detak"), 14) + PULSE("#a1", at(b, "jantung"))
    + POP("#w50", at(b, "setengah"), 14)
    + POP("#h2", at(b, "kedua"), 14)
    + f"  tl.fromTo('#b0,#b1',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.45,stagger:0.12}},{at(b, 'aktif', 2)});\n"
    + FILL("#fb0", 50, at(b, "50"), 0.5) + FILL("#fb1", 50, at(b, "50"), 0.5)
    + COUNT("#vb0", 0, 50, at(b, "50"), 0.5, "%") + COUNT("#vb1", 0, 50, at(b, "50"), 0.5, "%")
    + FADE("#met", at(b, "efisien"), 0.45)
    + POP("#p1", at(b, "tumbang"), 14) + TO("#b1", "opacity:0.3,duration:0.4", at(b, "tumbang")) + FILL("#fb1", 0, at(b, "tumbang"), 0.4) + COUNT("#vb1", 50, 0, at(b, "tumbang"), 0.4, "%")
    + FILL("#fb0", 100, at(b, "100"), 0.5, f",background:'{ROSE}'") + COUNT("#vb0", 50, 100, at(b, "100"), 0.5, "%"))

# ── B3 · split brain ──────────────────────────────────────────────────
b = "b3_split"
BEATS[b] = dict(file="b3-split.html", body=title("SPLIT", "BRAIN", "var(--rose)")
    + card("c0", 280, 90, 435, 220, "NODE A", "MASTER?", "thinks B is dead", SLATE, vid="ma")
    + card("c1", 280, 555, 435, 220, "NODE B", "MASTER?", "thinks A is dead", SLATE, vid="mb")
    + pills(540, [("cut", "LINK CUT &middot; HEARTBEAT LOST", ROSE)])
    + pills(620, [("m1", "A: I AM MASTER", ROSE), ("m2", "B: I AM MASTER", ROSE)])
    + row2("r1", 700, 120, ROSE, "DATABASE", "two masters write different data", "CORRUPT", "r1v", ROSE, 30)
    + metric("met", 880, "SPLIT BRAIN", "DATA DIVERGES &middot; HARD TO REPAIR", ROSE, 110, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "split"))
    + f"  tl.fromTo('#c0,#c1',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.45,stagger:0.12}},{at(b, 'kabel')});\n"
    + POP("#cut", at(b, "putus"), 14)
    + PULSE("#c0", at(b, "masing")) + PULSE("#c1", at(b, "mati"))
    + POP("#m1", at(b, "ngaku"), 14) + TO("#ma", f"color:'{ROSE}',duration:0.3", at(b, "ngaku"))
    + POP("#m2", at(b, "master"), 14) + TO("#mb", f"color:'{ROSE}',duration:0.3", at(b, "master"))
    + POP("#r1", at(b, "nulis"), 20)
    + FADE("#r1v", at(b, "database"), 0.3)
    + FADE("#met", at(b, "hasilnya"), 0.45)
    + SHAKE("#r1", at(b, "rusak"))
    + PULSE("#met", at(b, "benerin")))

# ── B4 · quorum with odd node counts ──────────────────────────────────
b = "b4_quorum"
BEATS[b] = dict(file="b4-quorum.html", body=title("QUORUM", "ODD NUMBERS ONLY", "var(--amber)")
    + pills(260, [("x2", "2 NODES = NO", ROSE), ("o3", "3", MINT), ("o5", "5", MINT), ("o7", "7", MINT)])
    + node3(0, 90, 350, "A", "votes", MINT, 210)
    + node3(1, 400, 350, "B", "votes", MINT, 210)
    + node3(2, 710, 350, "C", "votes", MINT, 210, "w2", "ISOLATED", SLATE)
    + pills(600, [("sp", "NETWORK SPLIT", ROSE)])
    + row2("r1", 680, 120, MINT, "A + B", "majority keeps writing", "2/3", "r1v", MINT, 32)
    + row2("r2", 820, 120, SLATE, "C ALONE", "steps down &middot; stops writing", "1/3", "r2v", SLATE, 32)
    + codebox("cd", 970, "quorum = floor(N / 2) + 1", AMBER)
    + metric("met", 1100, "QUORUM 2/3", "THE MAJORITY DECIDES", AMBER, 110, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#x2", at(b, "cluster"), 14)
    + POP("#pl2", at(b, "ganjil"))
    + POP("#o3", at(b, "3"), 14) + POP("#o5", at(b, "5"), 14) + POP("#o7", at(b, "7"), 14)
    + f"  tl.fromTo('#c0,#c1,#c2',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.45,stagger:0.12}},{at(b, 'keputusan')});\n"
    + POP("#cd", at(b, "mayoritas"), 16)
    + FADE("#met", at(b, "quorum"), 0.45)
    + POP("#sp", at(b, "kebelah"), 14) + TO("#c2", "opacity:0.4,duration:0.4", at(b, "kebelah"))
    + POP("#r1", at(b, "menang"), 20) + FADE("#r1v", at(b, "menang"), 0.3)
    + PULSE("#c0", at(b, "jalan")) + PULSE("#c1", at(b, "jalan"))
    + POP("#r2", at(b, "kubu", 2), 20)
    + SWAP("w2", at(b, "mundur"))
    + FADE("#r2v", at(b, "berhenti"), 0.3)
    + PULSE("#r2", at(b, "data")))

# ── B5 · RTO and RPO ──────────────────────────────────────────────────
b = "b5_rto"
BEATS[b] = dict(file="b5-rto.html", body=title("RTO", "&amp; RPO", "var(--mint)")
    + card("c0", 280, 90, 435, 230, "RPO &middot; DATA LOSS", "0", "transactions lost", MINT)
    + card("c1", 280, 555, 435, 230, "RTO &middot; DOWNTIME", "&lt; 3s", "time to recover", AMBER)
    + pills(560, [("q1", "HOW LONG CAN IT BE DOWN?", AMBER)])
    + pills(640, [("q2", "HOW MUCH DATA CAN WE LOSE?", MINT)])
    + pills(740, [("fx", "DISASTER", ROSE)])
    + svg(path("ar1", "M540 850 L90 850", MINT, 5), path("ar2", "M540 850 L990 850", AMBER, 5))
    + pills(880, [("l1", "&larr; RPO WINDOW", MINT), ("l2", "RTO WINDOW &rarr;", AMBER)])
    + metric("met", 990, "RTO / RPO", "TARGET: SECONDS &middot; ZERO DATA LOST", MINT, 110, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "angka"))
    + POP("#q1", at(b, "lama"), 14)
    + POP("#c1", at(b, "rto"), 20)
    + POP("#q2", at(b, "banyak"), 14)
    + POP("#c0", at(b, "rpo"), 20)
    + POP("#fx", at(b, "sistem", 2), 14)
    + DRAW("#ar1", at(b, "beneran"), 0.5) + DRAW("#ar2", at(b, "tahan"), 0.5)
    + POP("#l1", at(b, "nargetin"), 14) + POP("#l2", at(b, "nargetin", 1, 0.2), 14)
    + PULSE("#c1", at(b, "rto", 2))
    + FADE("#met", at(b, "detik"), 0.45)
    + PULSE("#c0", at(b, "rpo0"))
    + PULSE("#met", at(b, "hilang", 2)))

# ── B6 · test the failover + cliffhanger to Session 14 ────────────────
b = "b6_cliff"
BEATS[b] = dict(file="b6-cliff.html", body=title("TEST IT", "OR IT'S A GUESS", "var(--amber)")
    + row2("r1", 260, 120, ROSE, "PAPER HA", "failover never tested", "GUESS", "r1v", ROSE, 30)
    + row2("r2", 400, 120, MINT, "KILL THE PRIMARY", "on purpose &middot; chaos game day", "TEST", "r2v", MINT, 30)
    + card("c0", 560, 90, 900, 200, "FAILOVER TIME &middot; STANDBY TAKES THE VIRTUAL IP", "0.8s", "measured, not assumed", MINT)
    + pills(800, [("p1", "ONE BUILDING: SAFE", MINT)])
    + metric("q", 880, "WHOLE DC DOWN?", "FIRE &middot; POWER CUT &middot; THE WHOLE BUILDING", ROSE)
    + metric("cta", 1100, "NEXT &middot; SESSION 14", "WHEN ONE BUILDING ISN'T ENOUGH", MINT),
    tl=POP("#pl1", 0.1)
    + POP("#r1", at(b, "arsitektur"), 20)
    + POP("#pl2", at(b, "kertas"))
    + FADE("#r1v", at(b, "janji"), 0.3)
    + PULSE("#r1", at(b, "gagal"))
    + POP("#r2", at(b, "matiin"), 20) + FADE("#r2v", at(b, "sengaja"), 0.3)
    + POP("#c0", at(b, "ukur"), 20)
    + PULSE("#c0", at(b, "cadangannya"))
    + POP("#p1", at(b, "aman"), 14)
    + FADE("#q", at(b, "gimana"), 0.45)
    + PULSE("#q", at(b, "total"))
    + FADE("#cta", at(b, "sesi"), 0.5)
    + PULSE("#cta", at(b, "tidak")))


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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 13 — ALL SERVERS UP, SYSTEM STILL DOWN")
    p = p.replace(">SESSION 01<", ">SESSION 13<").replace("SESSION 01", "SESSION 13")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-13-id"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-13-id']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 13 · VO-ID · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-13-{t["id"]}"\n'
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
