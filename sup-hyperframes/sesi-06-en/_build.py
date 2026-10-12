"""Build SESI 06 (VO-EN, Mimo Chloe) HyperFrames compositions.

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
ORDER = ["b0_paradox", "b1_amdahl", "b2_coherency", "b3_usl", "b4_peak", "b5_tester", "b6_level"]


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
<template data-composition-id="sup-sesi-06-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-06-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-06-@ID@']=tl;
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


# ── B0 · more servers, slower system ──────────────────────────────────
b = "b0_paradox"
COLS = [("0", "1 SERVER", "1&times;", MINT), ("1", "10 SERVERS", "8&times;", MINT),
        ("2", "20 SERVERS", "11.2&times;", AMBER), ("3", "40 SERVERS", "7.8&times;", ROSE)]
cols = "".join(
    f'<div style="flex:1;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;">'
    f'<div id="v{i}" style="font-size:36px;font-weight:800;color:{c};opacity:0;margin-bottom:10px;">{v}</div>'
    f'<div id="bar{i}" style="width:130px;height:0px;background:{c};border-radius:8px 8px 0 0;"></div>'
    f'<div class="rs" style="margin-top:14px;">{l}</div></div>'
    for i, l, v, c in COLS)
BEATS[b] = dict(file="b0-paradox.html", body=title("MORE SERVERS", "SLOWER SYSTEM?", "var(--rose)")
    + '    <div id="ch" class="node" style="position:absolute;top:300px;left:90px;width:900px;height:600px;opacity:0;">\n'
      '      <div class="lbl" style="position:absolute;top:26px;left:0;right:0;text-align:center;">CAPACITY vs ONE SERVER</div>\n'
      f'      <div style="position:absolute;top:80px;bottom:30px;left:30px;right:30px;display:flex;gap:20px;">{cols}</div></div>\n'
    + pills(950, [("p1", "1&rarr;10 &middot; 8&times;", MINT), ("p2", "10&rarr;20 &middot; +40%", AMBER)])
    + pills(1040, [("p3", "20&rarr;40 &middot; &minus;30%", ROSE)])
    + '    <div id="sub" class="sub" style="position:absolute;top:1150px;left:0;width:1080px;opacity:0;">'
      'Why do more machines make it slower?</div>\n',
    tl=POP("#pl1", 0.1)
    + FADE("#ch", at(b, 'adds'))
    + HGT("#bar0", 32, at(b, '1'), 0.5) + FADE("#v0", at(b, '1'), 0.3)
    + HGT("#bar1", 257, at(b, '10'), 0.8)
    + FADE("#v1", at(b, '8'), 0.3) + PULSE("#v1", at(b, '8'))
    + POP("#p1", at(b, 'nice'), 14)
    + HGT("#bar2", 360, at(b, '20'), 0.8)
    + FADE("#v2", at(b, '40'), 0.3) + POP("#p2", at(b, '40'), 14)
    + HGT("#bar3", 251, at(b, '40', 2), 0.8)
    + FADE("#v3", at(b, '30'), 0.3) + POP("#p3", at(b, '30'), 14)
    + POP("#pl2", at(b, 'slower'))
    + SHAKE("#bar3", at(b, 'slower'))
    + POP("#sub", at(b, 'slower', 2), 10))

# ── B1 · Amdahl's law ─────────────────────────────────────────────────
b = "b1_amdahl"
BEATS[b] = dict(file="b1-amdahl.html", body=title("AMDAHL&rsquo;S LAW", "THE SERIAL FRACTION", "var(--amber)")
    + '    <div id="c1" class="node" style="position:absolute;top:300px;left:90px;width:900px;height:250px;opacity:0;">\n'
      '      <div class="lbl" style="position:absolute;top:26px;left:0;right:0;text-align:center;">EVERY APP&rsquo;S WORK</div>\n'
      '      <div style="position:absolute;top:84px;left:63px;width:774px;height:56px;background:#16212C;border-radius:10px;overflow:hidden;display:flex;">'
      f'<div id="par" style="width:0%;height:100%;background:{MINT};"></div>'
      f'<div id="ser" style="width:0%;height:100%;background:{AMBER};"></div></div>\n'
      + legend([("PARALLEL 95%", MINT), ("SERIAL 5%", AMBER)], 30) +
      '    </div>\n'
    + pills(600, [("p1", "5% WAITS ON ONE DB ROW", AMBER)])
    + card("c2", 700, 90, 435, 220, "SERVERS RENTED", "0", "top-tier machines", SLATE, vid="sv")
    + card("c3", 700, 555, 435, 220, "MAX SPEED-UP", "20&times;", "never more", ROSE)
    + '    <div id="fm" style="position:absolute;top:980px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="metric" style="font-size:84px;letter-spacing:0;">1 / 0.05 = 20&times;</div>\n'
      '      <div class="munit" style="margin-top:14px;">THE SERIAL PART IS A PERMANENT BRAKE</div></div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, 'amdahls'))
    + POP("#c1", at(b, 'app'), 20)
    + FILL("#par", 95, at(b, 'part'), 0.8)
    + FILL("#ser", 5, at(b, 'order'), 0.4)
    + POP("#p1", at(b, 'wait'), 14)
    + POP("#c2", at(b, 'rent'), 20)
    + COUNT("#sv", 0, 1000, at(b, 'thousand'), 0.9)
    + POP("#c3", at(b, 'faster'), 20)
    + PULSE("#c3", at(b, '20'))
    + FADE("#fm", at(b, 'divided'), 0.45)
    + PULSE("#fm", at(b, '05')))

# ── B2 · coherency penalty ────────────────────────────────────────────
b = "b2_coherency"


def mcard(id_, left, label, n, r, color, w, op, dot, cid):
    svg = mesh(n, r, 190, 145, color, w, op, dot).replace('id="LID"', f'id="l{id_}"')
    return (f'    <div id="{id_}" class="node" style="position:absolute;top:480px;left:{left}px;width:435px;height:440px;opacity:0;">\n'
            f'      <div class="lbl" style="position:absolute;top:24px;left:0;right:0;text-align:center;">{label}</div>\n'
            f'      <svg width="380" height="290" viewBox="0 0 380 290" style="position:absolute;top:66px;left:27px;">{svg}</svg>\n'
            f'      <div style="position:absolute;bottom:22px;left:0;right:0;text-align:center;font-size:44px;font-weight:800;color:{color};">'
            f'<span id="{cid}">0</span> LINKS</div></div>\n')


BEATS[b] = dict(file="b2-coherency.html", body=title("COHERENCY", "PENALTY", "var(--rose)")
    + pills(300, [("p0", "COST OF KEEPING EVERY SERVER IN SYNC", AMBER)])
    + pills(390, [("g1", "GOSSIP", SLATE), ("g2", "CACHE SYNC", SLATE), ("g3", "LOCKS", SLATE)])
    + mcard("m4", 90, "4 SERVERS", 4, 110, MINT, 3, 0.9, 12, "n4")
    + mcard("m40", 555, "40 SERVERS", 40, 130, ROSE, 0.8, 0.35, 4, "n40")
    + '    <div id="fm" style="position:absolute;top:960px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="metric" style="font-size:84px;letter-spacing:0;">N(N&minus;1) / 2</div>\n'
      '      <div class="munit" style="margin-top:14px;">LINKS GROW WITH THE SQUARE</div></div>\n'
    + '    <div id="sub" class="sub" style="position:absolute;top:1150px;left:0;width:1080px;opacity:0;">'
      'Communication explodes</div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, 'coherency'))
    + POP("#p0", at(b, 'agreement'), 14)
    + POP("#g1", at(b, 'telling'), 14)
    + POP("#g2", at(b, 'caches'), 14)
    + POP("#g3", at(b, 'locks'), 14)
    + POP("#m4", at(b, 'four'), 20)
    + FADE("#lm4", at(b, 'six'), 0.6)
    + COUNT("#n4", 0, 6, at(b, 'six'), 0.6)
    + POP("#m40", at(b, '40'), 20)
    + FADE("#lm40", at(b, '780'), 1.0)
    + COUNT("#n40", 0, 780, at(b, '780'), 1.0)
    + FADE("#fm", at(b, 'links', 2), 0.45)
    + SHAKE("#m40", at(b, 'explodes'))
    + POP("#sub", at(b, 'explodes'), 10))

# ── B3 · Universal Scalability Law ────────────────────────────────────
b = "b3_usl"
UL = ('      <div class="rs" style="position:absolute;top:24px;left:112px;margin:0;">THROUGHPUT &uarr;</div>\n'
      '      <div class="rs" style="position:absolute;top:420px;right:40px;margin:0;">SERVERS &rarr;</div>\n'
      + ileg([("lg0", "IDEAL", SLATE), ("lg1", "CONTENTION ONLY", AMBER), ("lg2", "+ COHERENCY", ROSE)]))
BEATS[b] = dict(file="b3-usl.html", body=title("UNIVERSAL", "SCALABILITY LAW")
    + '    <div id="au" class="munit" style="position:absolute;top:250px;left:0;width:1080px;text-align:center;opacity:0;">'
      'DR. NEIL GUNTHER</div>\n'
    + row2("r1", 310, 100, AMBER, "CONTENTION &middot; &sigma;", "queue at a shared resource")
    + row2("r2", 425, 100, ROSE, "COHERENCY &middot; &kappa;", "delay from syncing servers")
    + chart("ch", 560, 520,
            path("ideal", "M60,370 L820,40", SLATE, 4, 0.55)
            + path("amd", "M60,370 C250,170 450,110 820,95", AMBER, 6)
            + path("usl", "M60,370 C250,150 380,105 470,110 C580,118 700,220 820,330", ROSE, 7), UL)
    + pills(1110, [("f1", "FLATTENS", AMBER), ("f2", "DIVES DOWN", ROSE)])
    + '    <div id="fx" class="rs" style="position:absolute;top:1200px;left:0;width:1080px;text-align:center;font-size:30px;opacity:0;">'
      'X(N) = N / (1 + &sigma;(N&minus;1) + &kappa;N(N&minus;1))</div>\n',
    tl=POP("#pl1", 0.1)
    + FADE("#au", at(b, 'neil'), 0.4)
    + FADE("#fx", at(b, 'formula'), 0.5)
    + POP("#pl2", at(b, 'universal'))
    + POP("#r1", at(b, 'contention'), 16)
    + POP("#r2", at(b, 'coherency'), 16)
    + FADE("#ch", at(b, 'with'))
    + DRAW("#ideal", at(b, 'with'), 0.8) + FADE("#lg0", at(b, 'with'), 0.3)
    + DRAW("#amd", at(b, 'contention', 2), 1.0) + FADE("#lg1", at(b, 'contention', 2), 0.3)
    + POP("#f1", at(b, 'flattens'), 14)
    + DRAW("#usl", at(b, 'coherency', 2), 1.2) + FADE("#lg2", at(b, 'coherency', 2), 0.3)
    + POP("#f2", at(b, 'dives'), 14)
    + PULSE("#f2", at(b, 'down')))

# ── B4 · retrograde scalability ───────────────────────────────────────
b = "b4_peak"
PK = (f'<g id="zone" opacity="0"><rect x="470" y="20" width="350" height="360" fill="{ROSE}" opacity="0.1"/></g>'
      f'<g id="pk" opacity="0"><line x1="470" y1="124" x2="470" y2="380" stroke="{AMBER}" stroke-width="2" stroke-dasharray="8 8"/>'
      f'<circle cx="470" cy="108" r="12" fill="{AMBER}"/></g>')
PL = ('      <div id="pkl" class="lbl" style="position:absolute;top:58px;left:400px;opacity:0;color:var(--amber);">PEAK</div>\n'
      '      <div id="zl" class="lbl" style="position:absolute;top:58px;left:550px;opacity:0;color:var(--rose);">TOO MANY SERVERS</div>\n'
      '      <div class="rs" style="position:absolute;top:24px;left:112px;margin:0;">THROUGHPUT &uarr;</div>\n'
      '      <div class="rs" style="position:absolute;top:420px;right:40px;margin:0;">SERVERS &rarr;</div>\n')
BEATS[b] = dict(file="b4-peak.html", body=title("RETROGRADE", "SCALABILITY", "var(--rose)")
    + '    <div id="mu" class="munit" style="position:absolute;top:250px;left:0;width:1080px;text-align:center;opacity:0;">'
      'SCALING BACKWARDS</div>\n'
    + chart("ch", 320, 520,
            PK + path("usl", "M60,370 C250,150 380,105 470,110 C580,118 700,220 820,330", ROSE, 7), PL)
    + pills(890, [("w1", "$ WASTED", AMBER), ("w2", "RESPONSE TIME &uarr;", ROSE)])
    + pills(980, [("w3", "SYSTEM JAMS", ROSE)]),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, 'retrograde'))
    + FADE("#mu", at(b, 'backwards'), 0.4)
    + FADE("#ch", at(b, 'backwards'))
    + DRAW("#usl", at(b, 'every'), 1.4)
    + FADE("#pk", at(b, 'maximum'), 0.3)
    + POP("#pkl", at(b, 'peak'), 10)
    + FADE("#zone", at(b, 'past'), 0.5)
    + FADE("#zl", at(b, 'past'), 0.4)
    + POP("#w1", at(b, 'money'), 14)
    + POP("#w2", at(b, 'response'), 14)
    + POP("#w3", at(b, 'jams'), 14))

# ── B5 · tester's job: measure the curve ──────────────────────────────
b = "b5_tester"
STEPS = [("s1", "2", 30, "two"), ("s2", "4", 52, "four"), ("s3", "8", 66, "eight")]
steps = "".join(
    f'    <div id="{i}" class="node" style="position:absolute;top:380px;left:{90 + k * 310}px;width:280px;height:240px;opacity:0;">\n'
    f'      <div class="lbl">STEP {k + 1}</div>\n'
    f'      <div style="font-size:64px;font-weight:800;color:{MINT};">{v}</div>\n'
    f'      <div class="rs" style="margin-top:0;">SERVERS</div>\n'
    f'      {bar(i + "f", MINT, 16, "80%")}</div>\n'
    for k, (i, v, _, _) in enumerate(STEPS))
BEATS[b] = dict(file="b5-tester.html", body=title("MEASURE", "THE CURVE FIRST")
    + pills(290, [("p0", "BEFORE RENTING DOZENS OF SERVERS", AMBER)])
    + steps
    + row2("r1", 660, 90, AMBER, "CONTENTION &sigma; = ?", "fit it from the test")
    + row2("r2", 770, 90, ROSE, "COHERENCY &kappa; = ?", "fit it from the test")
    + card("k1", 900, 90, 435, 230, "CUT 1% SERIAL WORK", "CHEAP", "fix the code", MINT)
    + card("k2", 900, 555, 435, 230, "RENT 20 NEW SERVERS", "COSTLY", "and still slower", ROSE),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, 'performance'))
    + POP("#p0", at(b, 'before'), 14)
    + "".join(POP(f"#{i}", at(b, w), 20) + FILL(f"#{i}f", pct, at(b, w, 1, 0.2)) for i, _, pct, w in STEPS)
    + POP("#r1", at(b, 'contention'), 16)
    + POP("#r2", at(b, 'coherency'), 16)
    + POP("#k1", at(b, 'removing'), 20)
    + PULSE("#k1", at(b, 'cheaper'))
    + POP("#k2", at(b, '20'), 20))

# ── B6 · Level 0 complete, teaser Session 07 ──────────────────────────
b = "b6_level"
BEATS[b] = dict(file="b6-level.html", body=title("LEVEL 0", "COMPLETE")
    + row2("L0", 300, 130, MINT, "LEVEL 0 &middot; READING PRESSURE", "Sessions 01&ndash;06", "&#10003; DONE", "ck", MINT)
    + row2("L1", 460, 130, SLATE, "LEVEL 1 &middot; DOUBLING MACHINES", "starts next session", "NEXT", "nx", AMBER)
    + '    <div id="q" style="position:absolute;top:680px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="punch" style="color:var(--amber);">ONE SERVER = ?</div>\n'
      '      <div class="munit" style="margin-top:14px;">WHAT IS IT, REALLY?</div></div>\n'
    + '    <div id="cta" style="position:absolute;top:900px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="punch" style="color:var(--mint);">NEXT &middot; SESSION 07</div>\n'
      '      <div class="munit" style="margin-top:14px;">THE SERVER YOU ORDERED</div>\n'
      '      <div class="munit" style="margin-top:6px;">NOT THE ONE YOU GOT</div></div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, 'finished'))
    + POP("#L0", at(b, 'level'), 16)
    + FADE("#ck", at(b, 'pressure'), 0.3)
    + POP("#L1", at(b, 'level', 2), 16)
    + FADE("#nx", at(b, 'machines'), 0.3)
    + FADE("#q", at(b, 'double'), 0.45)
    + PULSE("#q", at(b, 'what'))
    + FADE("#cta", at(b, 'session'), 0.5)
    + PULSE("#cta", at(b, 'got')))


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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 06 — THE LAW THAT LIMITS EVERYTHING")
    p = p.replace(">SESSION 01<", ">SESSION 06<").replace("SESSION 01", "SESSION 06")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-06-en"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-06-en']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 06 · VO-EN · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-06-{t["id"]}"\n'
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
