"""Build SESI 08 (VO-ID) HyperFrames compositions.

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
ORDER = ["b0_scaleup", "b1_wall", "b2_cost", "b3_spof", "b4_scaleout", "b5_survive", "b6_cliff"]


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
<template data-composition-id="sup-sesi-08-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-08-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-08-@ID@']=tl;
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


# ── B0 · scale up: buy a bigger machine ───────────────────────────────
b = "b0_scaleup"
BEATS[b] = dict(file="b0-scaleup.html", body=title("SCALE UP", "BUY A BIGGER MACHINE", "var(--amber)")
    + pills(270, [("p0", "APP SLOW &middot; FLOODED WITH USERS", ROSE)])
    + '    <div style="position:absolute;top:370px;left:0;width:1080px;height:400px;display:flex;align-items:center;justify-content:center;">\n'
      f'      <div id="srv" style="width:180px;height:180px;border:3px solid {SLATE};border-radius:16px;display:flex;align-items:center;'
      f'justify-content:center;font-size:30px;font-weight:800;color:{SLATE};letter-spacing:2px;opacity:0;box-sizing:border-box;">SERVER</div></div>\n'
    + card("c1", 790, 90, 435, 220, "CPU", "16", "cores &middot; doubled", AMBER, vid="cc")
    + card("c2", 790, 555, 435, 220, "MEMORY", "32 GB", "doubled", AMBER, vid="mm")
    + pills(1060, [("p1", "VERTICAL SCALING", AMBER), ("p2", "NO CODE CHANGES", MINT)]),
    tl=POP("#pl1", 0.1)
    + POP("#p0", at(b, "kebanjiran"), 14)
    + POP("#pl2", at(b, "beli"))
    + FADE("#srv", at(b, "server"), 0.4)
    + TO("#srv", f"width:'400px',height:'400px',borderColor:'{AMBER}',color:'{AMBER}',duration:1.0,ease:'power2.out'", at(b, "gandain"))
    + POP("#c1", at(b, "prosesornya"), 20)
    + COUNT("#cc", 16, 32, at(b, "32"), 0.6)
    + POP("#c2", at(b, "memorinya"), 20)
    + COUNT("#mm", 32, 64, at(b, "64gb"), 0.6, " GB")
    + POP("#p1", at(b, "vertical"), 14)
    + PULSE("#srv", at(b, "up"))
    + POP("#p2", at(b, "gampang"), 14))

# ── B1 · the silicon wall ─────────────────────────────────────────────
b = "b1_wall"
BEATS[b] = dict(file="b1-wall.html", body=title("THE SILICON", "WALL", "var(--rose)")
    + f'    <div id="c1" class="node" style="position:absolute;top:300px;left:90px;width:900px;height:230px;opacity:0;">\n'
      '      <div class="lbl">GROW ONE MACHINE</div>\n'
      f'      {bar("wf", AMBER, 26, "86%")}\n'
      f'      {swap_lbl("wl", "STILL GROWING", "HARD LIMIT &middot; ~128 CORES")}</div>\n'
    + pills(570, [("h1", "HEAT", ROSE), ("h2", "SILICON PHYSICS", ROSE)])
    + card("c2", 670, 90, 900, 220, "ONE 50 GHz PROCESSOR", "50 GHz", "you can&rsquo;t buy it &middot; it doesn&rsquo;t exist", ROSE)
    + '    <div id="met" style="position:absolute;top:960px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="punch" style="color:var(--rose);">NOT ENOUGH</div>\n'
      '      <div class="munit" style="margin-top:14px;">EVEN THE BIGGEST SERVER ON EARTH</div></div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#c1", at(b, "trik"), 20)
    + FILL("#wf", 100, at(b, "ngegedein"), 1.2)
    + TO("#wf", f"background:'{ROSE}',duration:0.3", at(b, "fisik"))
    + SWAP("wl", at(b, "fisik"))
    + POP("#pl2", at(b, "atas"))
    + POP("#h1", at(b, "panas"), 14)
    + POP("#h2", at(b, "silikon"), 14)
    + POP("#c2", at(b, "prosesor"), 20)
    + SHAKE("#c2", at(b, "ghz"))
    + FADE("#met", at(b, "titik"), 0.45)
    + PULSE("#met", at(b, "nampung")))

# ── B2 · cost goes exponential ────────────────────────────────────────
b = "b2_cost"
CL = ('      <div class="rs" style="position:absolute;top:24px;left:112px;margin:0;">PRICE &uarr;</div>\n'
      '      <div class="rs" style="position:absolute;top:420px;right:40px;margin:0;">SPEC &rarr;</div>\n'
      + ileg([("lg0", "IF PRICE GREW 2&times;", SLATE), ("lg1", "REAL PRICE", ROSE)]))
BEATS[b] = dict(file="b2-cost.html", body=title("COST", "GOES EXPONENTIAL", "var(--rose)")
    + chart("ch", 290, 520,
            path("lin", "M60,370 L820,250", SLATE, 4, 0.7)
            + path("exp", "M60,370 C360,360 560,320 680,220 C740,160 790,90 820,40", ROSE, 7), CL)
    + pills(850, [("p1", "2&times; SPEC &ne; 2&times; PRICE", AMBER), ("p2", "10&ndash;20&times; PRICE", ROSE)])
    + pills(940, [("p3", "MULTI-SOCKET MOTHERBOARD", SLATE)])
    + '    <div id="met" style="position:absolute;top:1050px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="punch" style="color:var(--rose);">BURNING BUDGET</div>\n'
      '      <div class="munit" style="margin-top:14px;">THE MOST EXPENSIVE WAY TO SCALE</div></div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "harganya"))
    + FADE("#ch", at(b, "mesin"))
    + DRAW("#lin", at(b, "spek"), 0.8) + FADE("#lg0", at(b, "spek"), 0.3)
    + POP("#p1", at(b, "bukan"), 14)
    + DRAW("#exp", at(b, "monster"), 1.3) + FADE("#lg1", at(b, "monster"), 0.3)
    + POP("#p2", at(b, "loncat"), 14)
    + POP("#p3", at(b, "motherboard"), 14)
    + FADE("#met", at(b, "boros"), 0.45)
    + PULSE("#met", at(b, "infrastruktur")))

# ── B3 · single point of failure ──────────────────────────────────────
b = "b3_spof"
CH = [("k0", "APP"), ("k1", "DATABASE"), ("k2", "CACHE"), ("k3", "PAYMENTS")]
chips = "".join(
    f'<div id="{i}" style="width:290px;height:120px;box-sizing:border-box;border:2px solid {MINT};border-radius:12px;display:flex;align-items:center;'
    f'justify-content:center;font-size:24px;font-weight:800;color:{MINT};opacity:0;white-space:nowrap;">{t}</div>'
    for i, t in CH)
BEATS[b] = dict(file="b3-spof.html", body=title("ONE DIES,", "ALL DIE", "var(--rose)")
    + f'    <div id="box" class="node" style="position:absolute;top:300px;left:190px;width:700px;height:400px;opacity:0;">\n'
      '      <div class="lbl" style="text-align:center;">1 GIANT SERVER &middot; EVERYTHING INSIDE</div>\n'
      f'      <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:22px;width:640px;margin:28px auto 0;">{chips}</div></div>\n'
    + '    <div id="met" style="position:absolute;top:760px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="metric" style="color:var(--rose);">100%</div>\n'
      '      <div class="munit" style="margin-top:14px;">BUSINESS DOWN</div></div>\n'
    + pills(1040, [("p1", "NO BACKUP", ROSE)])
    + pills(1130, [("p2", "SINGLE POINT OF FAILURE", AMBER)]),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "matinya"))
    + POP("#box", at(b, "seluruh"), 20)
    + f"  tl.fromTo('#k0,#k1,#k2,#k3',{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.35,stagger:0.1}},{at(b, 'sistem')});\n"
    + PULSE("#box", at(b, "raksasa"))
    + TO("#box", f"borderColor:'{ROSE}',duration:0.3", at(b, "rusak"))
    + f"  tl.to('#k0,#k1,#k2,#k3',{{borderColor:'{ROSE}',color:'{ROSE}',opacity:0.75,duration:0.4,stagger:0.06}},{at(b, 'rusak')});\n"
    + SHAKE("#box", at(b, "rusak"))
    + FADE("#met", at(b, "100%"), 0.4)
    + POP("#p1", at(b, "cadangan"), 14)
    + POP("#p2", at(b, "single"), 14)
    + PULSE("#p2", at(b, "failure")))

# ── B4 · scale out: many ordinary machines ────────────────────────────
b = "b4_scaleout"
nodes = "".join(
    f'    <div id="n{k}" class="node" style="position:absolute;top:{470 + (k // 5) * 150}px;left:{90 + (k % 5) * 185}px;'
    f'width:160px;height:120px;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;'
    f'border-color:{MINT};box-sizing:border-box;">'
    f'<div style="font-size:26px;font-weight:800;color:{MINT};">S{k + 1}</div>'
    f'<div class="rs" style="margin:0;white-space:nowrap;">16 core</div></div>\n'
    for k in range(10))
BEATS[b] = dict(file="b4-scaleout.html", body=title("SCALE OUT", "MANY SMALL SERVERS", "var(--mint)")
    + pills(270, [("p0", "HORIZONTAL SCALING", MINT)])
    + pills(365, [("p1", "NOT ONE MONSTER SUPERCOMPUTER", SLATE)])
    + nodes
    + pills(810, [("p2", "MASS-PRODUCED", MINT), ("p3", "MUCH CHEAPER", MINT)])
    + '    <div id="met" style="position:absolute;top:930px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="punch" style="color:var(--mint);">NO CEILING</div>\n'
      '      <div class="munit" style="margin-top:14px;">ADD MORE SERVERS ANY TIME</div></div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "horizontal"))
    + POP("#p0", at(b, "out"), 14)
    + POP("#p1", at(b, "monster"), 14)
    + TO("#p1", "textDecoration:'line-through',duration:0.1", at(b, "kita"))
    + f"  tl.fromTo('#n0,#n1,#n2,#n3',{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.3,stagger:0.08}},{at(b, '4')});\n"
    + f"  tl.fromTo('#n4,#n5,#n6,#n7,#n8,#n9',{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.3,stagger:0.06}},{at(b, '10')});\n"
    + POP("#p2", at(b, "produksi"), 14)
    + POP("#p3", at(b, "murah"), 14)
    + FADE("#met", at(b, "ditambah"), 0.45)
    + PULSE("#met", at(b, "atas")))

# ── B5 · one burns, three keep serving ────────────────────────────────
b = "b5_survive"
srv = "".join(
    f'    <div id="v{k}" class="node" style="position:absolute;top:370px;left:{90 + k * 235}px;width:195px;height:190px;'
    f'opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;'
    f'border-color:{MINT};box-sizing:border-box;">'
    f'<div style="font-size:34px;font-weight:800;color:{MINT};">S{k + 1}</div>'
    + (f'<div style="display:grid;justify-items:center;">'
       f'<div id="v1s" class="rs" style="grid-area:1/1;margin:0;color:{MINT};font-weight:800;">OK</div>'
       f'<div id="v1e" class="rs" style="grid-area:1/1;margin:0;opacity:0;color:{ROSE};font-weight:800;">DOWN</div></div>'
       if k == 1 else f'<div class="rs" style="margin:0;color:{MINT};font-weight:800;">OK</div>')
    + '</div>\n'
    for k in range(4))
BEATS[b] = dict(file="b5-survive.html", body=title("ONE BURNS,", "THREE KEEP SERVING", "var(--mint)")
    + pills(270, [("p0", "DISASTER-PROOF", MINT)])
    + srv
    + f'    <div id="cap" class="node" style="position:absolute;top:610px;left:90px;width:900px;height:220px;opacity:0;">\n'
      '      <div class="lbl">CAPACITY</div>\n'
      f'      {bar("cf", MINT, 26, "86%")}\n'
      f'      {swap_lbl("cl", "100%", "75% &middot; TEMPORARILY", AMBER)}</div>\n'
    + pills(880, [("p1", "NOT A TOTAL OUTAGE", MINT)])
    + pills(970, [("p2", "UNTIL A NEW SERVER BOOTS", SLATE)]),
    tl=POP("#pl1", 0.1)
    + POP("#p0", at(b, "tahan"), 14)
    + f"  tl.fromTo('#v0,#v1,#v2,#v3',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.35,stagger:0.08}},{at(b, 'empat')});\n"
    + TO("#v1", f"borderColor:'{ROSE}',duration:0.3", at(b, "kebakar"))
    + SWAP("v1", at(b, "kebakar"))
    + SHAKE("#v1", at(b, "kebakar"))
    + POP("#pl2", at(b, "tiga"))
    + f"  tl.to('#v0,#v2,#v3',{{scale:1.05,duration:0.3,yoyo:true,repeat:1,stagger:0.08}},{at(b, 'berdiri')});\n"
    + POP("#cap", at(b, "ngelayanin"), 20)
    + FILL("#cf", 100, at(b, "ngelayanin", 1, 0.2), 0.6)
    + POP("#p1", at(b, "total"), 14)
    + FILL("#cf", 75, at(b, "turun"), 0.6, f",background:'{AMBER}'")
    + SWAP("cl", at(b, "turun"))
    + POP("#p2", at(b, "dinyalain"), 14))

# ── B6 · cliffhanger: who splits the traffic? ─────────────────────────
b = "b6_cliff"
users = "".join(f'<div id="u{k}" class="person"></div>' for k in range(12))
doors = "".join(
    f'    <div id="d{k}" class="node" style="position:absolute;top:760px;left:{90 + k * 235}px;width:195px;height:150px;'
    f'opacity:0;display:flex;align-items:center;justify-content:center;border-color:{MINT};box-sizing:border-box;">'
    f'<div style="font-size:34px;font-weight:800;color:{MINT};">S{k + 1}</div></div>\n'
    for k in range(4))
BEATS[b] = dict(file="b6-cliff.html", body=title("WHO SPLITS", "THE TRAFFIC?", "var(--amber)")
    + pills(270, [("p0", "SCALE OUT &rarr; A NEW PROBLEM", ROSE)])
    + f'    <div style="position:absolute;top:380px;left:90px;width:900px;display:flex;justify-content:center;gap:14px;">{users}</div>\n'
    + '    <div class="lbl" id="ul" style="position:absolute;top:440px;left:0;width:1080px;text-align:center;opacity:0;">VISITORS</div>\n'
    + '    <div id="q" style="position:absolute;top:520px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="metric" style="color:var(--amber);font-size:150px;">?</div></div>\n'
    + doors
    + '    <div id="cta" style="position:absolute;top:980px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="punch" style="color:var(--mint);">NEXT &middot; SESSION 09</div>\n'
      '      <div class="munit" style="margin-top:14px;">WHO STANDS AT THE DOOR?</div></div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#p0", at(b, "masalah"), 14)
    + f"  tl.fromTo('#d0,#d1,#d2,#d3',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.35,stagger:0.08}},{at(b, '4')});\n"
    + PULSE("#d0", at(b, "kembar"))
    + POP("#pl2", at(b, "siapa"))
    + FADE("#q", at(b, "siapa"), 0.4)
    + PULSE("#q", at(b, "depan"))
    + f"  tl.fromTo({str([f'#u{k}' for k in range(12)])},{{opacity:0,y:-12}},{{opacity:1,y:0,duration:0.25,stagger:0.04}},{at(b, 'pengunjung')});\n"
    + FADE("#ul", at(b, "pengunjung"), 0.3)
    + PULSE("#q", at(b, "masuk"))
    + FADE("#cta", at(b, "sesi"), 0.5))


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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 08 — SCALE UP OR SCALE OUT")
    p = p.replace(">SESSION 01<", ">SESSION 08<").replace("SESSION 01", "SESSION 08")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-08-id"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-08-id']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 08 · VO-ID · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-08-{t["id"]}"\n'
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
