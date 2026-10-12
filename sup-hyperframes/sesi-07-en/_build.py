"""Build SESI 07 (VO-EN, Mimo Chloe) HyperFrames compositions.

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
ORDER = ["b0_mystery", "b1_forms", "b2_overcommit", "b3_neighbor", "b4_steal", "b5_tester", "b6_cliff"]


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
<template data-composition-id="sup-sesi-07-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-07-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-07-@ID@']=tl;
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


# ── B0 · same server, different result ────────────────────────────────
b = "b0_mystery"
BEATS[b] = dict(file="b0-mystery.html", body=title("SAME SERVER", "DIFFERENT RESULT?", "var(--rose)")
    + pills(270, [("p0", "SAME 8-CORE CLOUD VM &middot; SAME SCRIPT", SLATE)])
    + card("c1", 360, 90, 435, 230, "MONDAY", "0 ms", "response time &middot; fast", MINT, vid="mon")
    + card("c2", 360, 555, 435, 230, "THURSDAY", "0 ms", "response time &middot; wrecked", ROSE, vid="thu")
    + f'    <div id="c3" class="node" style="position:absolute;top:630px;left:90px;width:900px;height:200px;opacity:0;">\n'
      '      <div class="lbl">CPU INSIDE YOUR VM</div>\n'
      f'      <div style="font-size:60px;font-weight:800;color:{MINT};"><span id="cpu">0</span>%</div>\n'
      f'      {bar("cpuf", MINT, 16, "86%")}</div>\n'
    + pills(870, [("p1", "CPU LOOKS CALM", MINT), ("p2", "17&times; SLOWER", ROSE)])
    + '    <div id="met" style="position:absolute;top:990px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="metric" style="color:var(--amber);font-size:120px;">WHY?</div>\n'
      '      <div class="munit" style="margin-top:14px;">SAME SERVER &middot; DIFFERENT DAY</div></div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#p0", at(b, '8'), 14)
    + POP("#c1", at(b, 'monday'), 20)
    + COUNT("#mon", 0, 180, at(b, '180'), 0.8, " ms")
    + POP("#c2", at(b, 'thursday'), 20)
    + PULSE("#p0", at(b, 'script'))
    + COUNT("#thu", 0, 3000, at(b, 'wrecked'), 1.0, " ms")
    + SHAKE("#c2", at(b, 'three'))
    + POP("#p2", at(b, 'three', 1, 0.3), 14)
    + POP("#c3", at(b, 'cpu'), 20)
    + COUNT("#cpu", 0, 35, at(b, '35%'), 0.7)
    + FILL("#cpuf", 35, at(b, '35%'), 0.7)
    + POP("#p1", at(b, '35%', 1, 0.4), 14)
    + POP("#pl2", at(b, 'how'))
    + FADE("#met", at(b, 'different'), 0.45))

# ── B1 · three forms of a server ──────────────────────────────────────
b = "b1_forms"
STACK = [("st0", "HARDWARE", SLATE, 1150), ("st1", "HYPERVISOR", AMBER, 1082),
         ("st2", "GUEST OS", LAV, 1014), ("st3", "CONTAINERS &middot; SHARED KERNEL", MINT, 946)]
stack = "".join(
    f'    <div id="{i}" style="position:absolute;top:{top}px;left:90px;width:900px;height:56px;border:2px solid {c};'
    f'border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:800;'
    f'color:{c};letter-spacing:2px;opacity:0;">{t}</div>\n'
    for i, t, c, top in STACK)
BEATS[b] = dict(file="b1-forms.html", body=title("THREE FORMS", "OF A SERVER")
    + pills(270, [("p0", "YOUR CLOUD SERVER &ne; YOUR OWN MACHINE", AMBER)])
    + row2("r1", 380, 150, SLATE, "1 &middot; BARE METAL", "one whole physical machine &middot; shared with no one")
    + row2("r2", 560, 150, AMBER, "2 &middot; VIRTUAL MACHINE", "hypervisor slices one machine &middot; own OS each")
    + row2("r3", 740, 150, MINT, "3 &middot; CONTAINER", "light process &middot; shares one OS kernel")
    + stack,
    tl=POP("#pl1", 0.1)
    + POP("#p0", at(b, 'dashboard'), 14)
    + POP("#pl2", at(b, 'three'))
    + POP("#r1", at(b, 'bare'), 16)
    + FADE("#st0", at(b, 'bare'), 0.4)
    + POP("#r2", at(b, 'virtual'), 16)
    + FADE("#st1", at(b, 'hypervisor'), 0.4)
    + FADE("#st2", at(b, 'operating'), 0.4)
    + POP("#r3", at(b, 'container'), 16)
    + FADE("#st3", at(b, 'kernel'), 0.4)
    + PULSE("#r3", at(b, 'else')))

# ── B2 · overcommit ───────────────────────────────────────────────────
b = "b2_overcommit"
crowd = "".join(f'<div id="cu{k}" class="person"></div>' for k in range(24))
BEATS[b] = dict(file="b2-overcommit.html", body=title("OVERCOMMIT", "THE CLOUD&rsquo;S SECRET", "var(--amber)")
    + pills(270, [("p0", "WHY IS CLOUD SO CHEAP?", SLATE)])
    + card("c1", 370, 90, 435, 230, "REAL PHYSICAL CORES", "0", "one host machine", MINT, vid="pc")
    + card("c2", 370, 555, 435, 230, "vCPU SOLD", "0", "to dozens of customers", ROSE, vid="vc")
    + '    <div id="met" style="position:absolute;top:640px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="metric" style="color:var(--amber);">4&times;</div>\n'
      '      <div class="munit" style="margin-top:14px;">OVERSOLD</div></div>\n'
    + f'    <div style="position:absolute;top:880px;left:140px;width:800px;display:flex;flex-wrap:wrap;justify-content:center;gap:14px;">{crowd}</div>\n'
    + pills(1060, [("bet", "THE BET: NOT EVERYONE PEAKS AT ONCE", AMBER)]),
    tl=POP("#pl1", 0.1)
    + POP("#p0", at(b, 'cheap'), 14)
    + POP("#pl2", at(b, 'overcommit'))
    + POP("#c1", at(b, '64'), 20)
    + COUNT("#pc", 0, 64, at(b, '64'), 0.7)
    + POP("#c2", at(b, '256'), 20)
    + COUNT("#vc", 0, 256, at(b, '256'), 0.9)
    + FADE("#met", at(b, 'virtual'), 0.45)
    + f"  tl.fromTo({str([f'#cu{k}' for k in range(24)])},{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.25,stagger:0.04}},{at(b, 'customers')});\n"
    + POP("#bet", at(b, 'betting'), 14)
    + PULSE("#bet", at(b, 'second')))

# ── B3 · noisy neighbor ───────────────────────────────────────────────
b = "b3_neighbor"
TEN = [("t0", "YOU", MINT), ("t1", "B", SLATE), ("t2", "C", SLATE), ("t3", "D", SLATE)]
tiles = "".join(
    f'<div id="{i}" style="flex:none;width:186px;height:150px;border:2px solid {c};border-radius:12px;display:grid;'
    f'grid-template-rows:auto auto;align-content:center;justify-items:center;row-gap:8px;box-sizing:border-box;">'
    f'<div style="font-size:40px;font-weight:800;color:{c};white-space:nowrap;">{t}</div>'
    + ('<div style="display:grid;justify-items:center;">'
       '<div id="hvs" class="rs" style="grid-area:1/1;margin:0;white-space:nowrap;">vm</div>'
       f'<div id="hve" class="rs" style="grid-area:1/1;margin:0;white-space:nowrap;opacity:0;color:{ROSE};font-weight:800;">HEAVY</div></div>'
       if i == "t3" else
       '<div class="rs" style="margin:0;white-space:nowrap;">vm</div>')
    + '</div>'
    for i, t, c in TEN)
BEATS[b] = dict(file="b3-neighbor.html", body=title("NOISY", "NEIGHBOR", "var(--rose)")
    + f'    <div id="host" class="node" style="position:absolute;top:290px;left:90px;width:900px;height:270px;opacity:0;">\n'
      '      <div class="lbl">ONE PHYSICAL MACHINE &middot; SHARED</div>\n'
      f'      <div style="display:flex;justify-content:center;gap:18px;margin-top:20px;">{tiles}</div></div>\n'
    + row2("r1", 600, 120, AMBER, "YOUR THREADS", "queue for a physical core", "WAITING", "r1v", ROSE)
    + row2("r2", 740, 120, AMBER, "NETWORK &amp; DISK", "shared lanes", "CLOGGED", "r2v", ROSE)
    + pills(900, [("p1", "YOUR CODE IS FINE", MINT), ("p2", "APP IS HEALTHY", MINT)])
    + '    <div id="met" style="position:absolute;top:1010px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="punch" style="color:var(--rose);">CPU TAKEN</div>\n'
      '      <div class="munit" style="margin-top:14px;">BY SOMEONE ELSE ON YOUR HOST</div></div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#host", at(b, 'tenant'), 20)
    + TO("#t3", f"borderColor:'{ROSE}',duration:0.3", at(b, 'heavy'))
    + SWAP("hv", at(b, 'heavy'))
    + SHAKE("#t3", at(b, 'heavy', 1, 0.2))
    + POP("#pl2", at(b, 'noisy'))
    + POP("#r1", at(b, 'threads'), 16)
    + FADE("#r1v", at(b, 'held'), 0.3)
    + POP("#r2", at(b, 'network'), 16)
    + FADE("#r2v", at(b, 'clogged'), 0.3)
    + POP("#p1", at(b, 'wrong'), 14)
    + POP("#p2", at(b, 'healthy'), 14)
    + FADE("#met", at(b, 'taken'), 0.45)
    + SHAKE("#t3", at(b, 'taken')))

# ── B4 · %steal ───────────────────────────────────────────────────────
b = "b4_steal"
STL = ('      <div id="thl" class="rs" style="position:absolute;top:322px;left:120px;margin:0;opacity:0;color:var(--amber);">5% DANGER LINE</div>\n'
       f'      <div id="stv" style="position:absolute;top:80px;left:130px;font-size:52px;font-weight:800;color:{ROSE};opacity:0;">'
       '<span id="sv">0</span>% STEAL</div>\n'
       '      <div class="rs" style="position:absolute;top:24px;left:112px;margin:0;">%STEAL &uarr;</div>\n'
       '      <div class="rs" style="position:absolute;top:420px;right:40px;margin:0;">TIME &rarr;</div>\n')
BEATS[b] = dict(file="b4-steal.html", body=title("CPU STEAL", "THE DETECTIVE METRIC")
    + f'    <div id="term" class="node" style="position:absolute;top:290px;left:90px;width:900px;height:170px;opacity:0;">\n'
      f'      <div style="font-size:30px;color:{SLATE};">$ top</div>\n'
      '      <div id="tl2" style="font-size:30px;margin-top:14px;opacity:0;">%Cpu(s): 35.0 us, 0.0 wa, '
      f'<span style="color:{ROSE};font-weight:800;">41.0 st</span></div></div>\n'
    + pills(500, [("p1", "IDLE &middot; WAITING FOR THE HYPERVISOR", AMBER)])
    + chart("ch", 600, 520,
            path("th", "M60,344 L820,344", AMBER, 3, 0.8)
            + path("sl", "M60,372 C200,368 300,356 400,336 C500,300 560,200 620,140 C680,96 760,86 820,76", ROSE, 7), STL)
    + pills(1170, [("q1", "LATENCY SPIKES", ROSE), ("q2", "QUEUE PILES UP", ROSE)]),
    tl=POP("#pl1", 0.1)
    + POP("#term", at(b, 'terminal'), 20)
    + POP("#pl2", at(b, 'steel'))
    + FADE("#tl2", at(b, 'steel'), 0.4)
    + POP("#p1", at(b, 'idle'), 14)
    + PULSE("#p1", at(b, 'hypervisor'))
    + FADE("#ch", at(b, 'once'))
    + DRAW("#th", at(b, 'once'), 0.6)
    + FADE("#thl", at(b, '5%'), 0.3)
    + DRAW("#sl", at(b, 'steel', 3), 1.4)
    + FADE("#stv", at(b, 'steel', 3), 0.3)
    + COUNT("#sv", 0, 41, at(b, 'steel', 3), 1.4)
    + POP("#q1", at(b, 'latency'), 14)
    + POP("#q2", at(b, 'pile'), 14))

# ── B5 · tester's lens ────────────────────────────────────────────────
b = "b5_tester"
BEATS[b] = dict(file="b5-tester.html", body=title("TESTER&rsquo;S LENS", "MEASURE FIRST")
    + pills(270, [("p0", "NEVER TRUST A CLOUD LOAD TEST BLINDLY", ROSE)])
    + row2("r1", 380, 150, MINT, "WATCH %STEAL", "during every test run", "&#10003;", "c1")
    + row2("r2", 560, 150, MINT, "BENCHMARK DISK &amp; NETWORK", "fio &middot; iperf3 &middot; before the load test", "&#10003;", "c2")
    + row2("r3", 740, 150, MINT, "DEDICATED TEST SERVERS", "isolated from noisy neighbors", "&#10003;", "c3")
    + pills(940, [("p1", "NO NEIGHBORS = HONEST NUMBERS", MINT)]),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, 'lens'))
    + POP("#p0", at(b, 'never'), 14)
    + POP("#r1", at(b, 'steal'), 16) + FADE("#c1", at(b, 'steal', 1, 0.3), 0.3)
    + POP("#r2", at(b, 'benchmark'), 16) + FADE("#c2", at(b, 'starts'), 0.3)
    + POP("#r3", at(b, 'dedicated'), 16) + FADE("#c3", at(b, 'dedicated', 1, 0.3), 0.3)
    + POP("#p1", at(b, 'neighbors'), 14))

# ── B6 · cliffhanger: scale up or scale out ───────────────────────────
b = "b6_cliff"
smalls = "".join(f'<div id="sm{k}" style="width:56px;height:56px;border:2px solid {MINT};border-radius:8px;opacity:0;"></div>'
                 for k in range(10))
BEATS[b] = dict(file="b6-cliff.html", body=title("ONE MACHINE", "GETTING CROWDED", "var(--amber)")
    + pills(270, [("p0", "NOW YOU KNOW WHAT ONE SERVER IS", MINT)])
    + f'    <div id="c1" class="node" style="position:absolute;top:380px;left:90px;width:400px;height:380px;opacity:0;">\n'
      '      <div class="lbl" style="position:absolute;top:26px;left:0;right:0;text-align:center;">1 GIANT SERVER</div>\n'
      f'      <div style="position:absolute;top:95px;left:105px;width:190px;height:190px;border:3px solid {AMBER};border-radius:14px;"></div>\n'
      '      <div class="rs" style="position:absolute;bottom:26px;left:0;right:0;margin:0;text-align:center;">scale up</div></div>\n'
    + '    <div id="vs" style="position:absolute;top:530px;left:490px;width:100px;text-align:center;font-size:44px;'
      'font-weight:800;color:var(--dim);opacity:0;">VS</div>\n'
    + f'    <div id="c2" class="node" style="position:absolute;top:380px;left:590px;width:400px;height:380px;opacity:0;">\n'
      '      <div class="lbl" style="position:absolute;top:26px;left:0;right:0;text-align:center;">10 SMALL SERVERS</div>\n'
      f'      <div style="position:absolute;top:120px;left:35px;width:330px;display:flex;flex-wrap:wrap;justify-content:center;gap:12px;">{smalls}</div>\n'
      '      <div class="rs" style="position:absolute;bottom:26px;left:0;right:0;margin:0;text-align:center;">scale out</div></div>\n'
    + '    <div id="cta" style="position:absolute;top:860px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="punch" style="color:var(--mint);">NEXT &middot; SESSION 08</div>\n'
      '      <div class="munit" style="margin-top:14px;">SCALE UP OR SCALE OUT?</div></div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#p0", at(b, 'server'), 14)
    + POP("#pl2", at(b, 'crowded'))
    + POP("#c1", at(b, 'giant'), 20)
    + FADE("#vs", at(b, 'or'), 0.3)
    + POP("#c2", at(b, '10'), 20)
    + f"  tl.fromTo({str([f'#sm{k}' for k in range(10)])},{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.25,stagger:0.05}},{at(b, 'small')});\n"
    + FADE("#cta", at(b, 'session'), 0.5)
    + PULSE("#cta", at(b, 'session', 1, 1.2)))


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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 07 — THE SERVER YOU ORDERED, NOT THE ONE YOU GOT")
    p = p.replace(">SESSION 01<", ">SESSION 07<").replace("SESSION 01", "SESSION 07")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-07-en"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-07-en']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 07 · VO-EN · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-07-{t["id"]}"\n'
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
