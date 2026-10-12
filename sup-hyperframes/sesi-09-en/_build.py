"""Build SESI 09 (VO-EN, Mimo Chloe) HyperFrames compositions.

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
ORDER = ["b0_hook", "b1_door", "b2_rr", "b3_least", "b4_weight", "b5_health", "b6_cliff"]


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
<template data-composition-id="sup-sesi-09-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-09-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-09-@ID@']=tl;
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


# ── B0 · hook: two servers, who decides? ─────────────────────────────
b = "b0_hook"
BEATS[b] = dict(file="b0-hook.html", body=title("TWO SERVERS", "WHO DECIDES?", "var(--amber)")
    + pills(270, [("p0", "ONE DOMAIN &rarr; TWO MACHINES", SLATE)])
    + '    <svg width="1080" height="1660" viewBox="0 0 1080 1660" style="position:absolute;top:0;left:0;">'
    + path("ar1", "M540 670 L315 820", SLATE, 4) + path("ar2", "M540 670 L765 820", SLATE, 4) + '</svg>\n'
    + f'    <div id="dom" class="node" style="position:absolute;top:360px;left:260px;width:560px;height:120px;opacity:0;'
      f'display:flex;align-items:center;justify-content:center;box-sizing:border-box;">'
      f'<div style="font-size:40px;font-weight:800;color:{SLATE};">api.tokomu.com</div></div>\n'
    + '    <div id="q" style="position:absolute;top:500px;left:0;width:1080px;text-align:center;opacity:0;">'
      '<div class="metric" style="color:var(--amber);font-size:130px;">?</div></div>\n'
    + "".join(f'    <div id="s{k}" class="node" style="position:absolute;top:820px;left:{150 + k * 450}px;width:330px;height:220px;'
              f'opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;border-color:{MINT};box-sizing:border-box;">'
              f'<div class="lbl">SERVER</div><div style="font-size:72px;font-weight:800;color:{MINT};">{n}</div></div>\n'
              for k, n in enumerate("AB"))
    + '    <div id="met" style="position:absolute;top:1120px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="punch" style="color:var(--mint);">2 SERVERS</div>\n'
      '      <div class="munit" style="margin-top:14px;">WHERE DOES EACH REQUEST GO?</div></div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#s0", at(b, 'server'), 20)
    + POP("#s1", at(b, 'buy'), 20)
    + FADE("#met", at(b, 'two'), 0.45)
    + POP("#p0", at(b, 'domain'), 14)
    + POP("#dom", at(b, 'domain'), 16)
    + DRAW("#ar1", at(b, 'request'), 0.6) + DRAW("#ar2", at(b, 'request', 1, 0.2), 0.6)
    + FADE("#q", at(b, 'go'), 0.4)
    + POP("#pl2", at(b, 'who'))
    + PULSE("#q", at(b, 'decides')))

# ── B1 · the doorkeeper: DNS → VIP → load balancer → pool ─────────────
b = "b1_door"
link = lambda top: f'    <div style="position:absolute;top:{top}px;left:538px;width:4px;height:40px;background:{AX};"></div>\n'
BEATS[b] = dict(file="b1-door.html", body=title("THE DOORKEEPER", "LOAD BALANCER", "var(--mint)")
    + row2("r1", 270, 150, SLATE, "USER &rarr; api.tokomu.com", "DNS lookup", "DNS", "r1v", SLATE)
    + link(420)
    + row2("r2", 460, 150, AMBER, "VIRTUAL IP", "one public address", "VIP", "r2v", AMBER)
    + link(610)
    + row2("r3", 650, 150, MINT, "LOAD BALANCER", "picks a server per request", "HAPROXY", "r3v", MINT)
    + link(800)
    + f'    <div style="position:absolute;top:818px;left:300px;width:484px;height:4px;background:{AX};"></div>\n'
    + f'    <div style="position:absolute;top:818px;left:298px;width:4px;height:22px;background:{AX};"></div>\n'
    + f'    <div style="position:absolute;top:818px;left:778px;width:4px;height:22px;background:{AX};"></div>\n'
    + "".join(f'    <div id="s{k}" class="node" style="position:absolute;top:840px;left:{90 + k * 480}px;width:420px;height:170px;'
              f'opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;box-sizing:border-box;">'
              f'<div class="lbl">BACKEND POOL</div><div style="font-size:56px;font-weight:800;color:{SLATE};" id="sn{k}">SERVER {n}</div></div>\n'
              for k, n in enumerate("AB"))
    + pills(1070, [("p1", "REQUEST &rarr; A", MINT), ("p2", "REQUEST &rarr; B", MINT)]),
    tl=POP("#pl1", 0.1)
    + POP("#r1", at(b, 'internet'), 20)
    + FADE("#r1v", at(b, 'domain'), 0.3)
    + POP("#r2", at(b, 'ip'), 20)
    + FADE("#r2v", at(b, 'virtual'), 0.3)
    + POP("#r3", at(b, 'load'), 20)
    + POP("#pl2", at(b, 'load'))
    + FADE("#r3v", at(b, 'haproxy'), 0.3)
    + f"  tl.fromTo('#s0,#s1',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.4,stagger:0.1}},{at(b, 'doorkeeper')});\n"
    + POP("#p1", at(b, 'server'), 14) + TO("#sn0", f"color:'{MINT}',duration:0.3", at(b, 'server'))
    + POP("#p2", at(b, 'server', 2), 14) + TO("#sn1", f"color:'{MINT}',duration:0.3", at(b, 'server', 2)))

# ── B2 · round robin: fair on paper ───────────────────────────────────
b = "b2_rr"
def lcard(i, left, name):
    return (f'    <div id="c{i}" class="node" style="position:absolute;top:290px;left:{left}px;width:435px;height:230px;opacity:0;">\n'
            f'      <div class="lbl">SERVER {name} &middot; LOAD</div>\n'
            f'      {bar(f"f{i}", MINT, 26, "90%")}\n'
            f'      {swap_lbl(f"w{i}", "OK", "OVERLOADED" if i == 0 else "IDLE", ROSE if i == 0 else MINT)}</div>\n')
BEATS[b] = dict(file="b2-rr.html", body=title("ROUND ROBIN", "TAKE TURNS", "var(--mint)")
    + lcard(0, 90, "A") + lcard(1, 555, "B")
    + pills(570, [("q1", "REQ 1 &rarr; A", SLATE), ("q2", "REQ 2 &rarr; B", SLATE), ("q3", "REQ 3 &rarr; A", AMBER)])
    + '    <div id="met" style="position:absolute;top:690px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="metric" style="color:var(--slate);font-size:150px;">RR</div>\n'
      '      <div class="munit" style="margin-top:6px;">A &rarr; B &rarr; A &rarr; B</div></div>\n'
    + pills(1000, [("f1", "FAIR ON PAPER", MINT), ("f2", "DANGEROUS IN REALITY", ROSE)]),
    tl=POP("#pl1", 0.1)
    + f"  tl.fromTo('#c0,#c1',{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.5,stagger:0.1}},{at(b, 'simplest')});\n"
    + FADE("#met", at(b, 'robin'), 0.45)
    + POP("#pl2", at(b, 'request'))
    + POP("#q1", at(b, 'first'), 14) + FILL("#f0", 30, at(b, 'first'))
    + POP("#q2", at(b, 'second'), 14) + FILL("#f1", 30, at(b, 'second'))
    + POP("#q3", at(b, 'third'), 14) + FILL("#f0", 45, at(b, 'third'))
    + FILL("#f0", 100, at(b, 'heavy'), 0.6, f",background:'{ROSE}'") + SWAP("w0", at(b, 'heavy')) + SHAKE("#c0", at(b, 'gasping'))
    + SWAP("w1", at(b, 'relaxed'))
    + POP("#f1", at(b, 'fair', 2), 14)
    + POP("#f2", at(b, 'dangerous'), 14)
    + PULSE("#f2", at(b, 'world')))

# ── B3 · least connections ────────────────────────────────────────────
b = "b3_least"
BEATS[b] = dict(file="b3-least.html", body=title("WHO IS", "LEAST BUSY?", "var(--mint)")
    + card("c0", 290, 90, 435, 230, "SERVER A", "0", "active connections", ROSE, vid="n0")
    + card("c1", 290, 555, 435, 230, "SERVER B", "0", "active connections", MINT, vid="n1")
    + pills(580, [("p1", "NEW REQUEST", SLATE), ("p2", "&rarr; SERVER B", MINT)])
    + '    <div id="met" style="position:absolute;top:720px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="punch" style="color:var(--mint);">LEAST CONN</div>\n'
      '      <div class="munit" style="margin-top:14px;">SEND IT TO THE CALMEST SERVER</div></div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, 'busiest'))
    + POP("#c0", at(b, 'server'), 20) + COUNT("#n0", 0, 47, at(b, '47'), 0.7)
    + POP("#c1", at(b, 'server', 2), 20) + COUNT("#n1", 0, 12, at(b, '12'), 0.6)
    + POP("#p1", at(b, 'request'), 14)
    + POP("#p2", at(b, 'sent'), 14)
    + PULSE("#c1", at(b, 'calmest'))
    + FADE("#met", at(b, 'connections', 2, 0.2), 0.45))

# ── B4 · weighted round robin + IP hash ───────────────────────────────
b = "b4_weight"
BEATS[b] = dict(file="b4-weight.html", body=title("WEIGHTED", "&amp; IP HASH", "var(--amber)")
    + card("c0", 270, 90, 435, 210, "SERVER A", "8", "cores &middot; weight 2", AMBER)
    + card("c1", 270, 555, 435, 210, "SERVER B", "4", "cores &middot; weight 1", SLATE)
    + pills(520, [("p1", "WEIGHTED ROUND ROBIN", AMBER), ("p2", "2 : 1 SHARE", MINT)])
    + f'    <div id="hb" class="node" style="position:absolute;top:630px;left:90px;width:900px;height:230px;opacity:0;">\n'
      '      <div class="lbl">IP HASH &middot; SAME IP, SAME SERVER</div>\n'
      f'      <div id="h1" class="rt" style="margin-top:24px;opacity:0;align-self:stretch;text-align:left;padding-left:200px;">203.0.113.5 &rarr; <span style="color:{MINT};">SERVER A</span></div>\n'
      f'      <div id="h2" class="rt" style="margin-top:18px;opacity:0;align-self:stretch;text-align:left;padding-left:200px;">198.51.100.2 &rarr; <span style="color:{MINT};">SERVER B</span></div></div>\n'
    + card("wn", 900, 90, 900, 220, "NAT HOTSPOT", "1 IP", "a whole office &rarr; one server", ROSE),
    tl=POP("#pl1", 0.1)
    + POP("#c0", at(b, 'eight'), 20)
    + POP("#c1", at(b, 'four'), 20)
    + POP("#p1", at(b, 'weighted'), 14)
    + POP("#p2", at(b, 'twice'), 14)
    + PULSE("#c0", at(b, 'twice', 2))
    + POP("#pl2", at(b, 'hashing'))
    + POP("#hb", at(b, 'hashing'), 20)
    + FADE("#h1", at(b, 'address', 2), 0.4)
    + FADE("#h2", at(b, 'always'), 0.4)
    + POP("#wn", at(b, 'thousands'), 20)
    + SHAKE("#wn", at(b, 'pile')))

# ── B5 · health check + graceful drain ────────────────────────────────
b = "b5_health"
step = lambda i, head, val, c: (f'<div id="d{i}" style="border:2px solid {c};border-radius:12px;padding:18px 20px;opacity:0;box-sizing:border-box;'
                                f'display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center;">'
                                f'<div class="lbl" style="font-size:22px;letter-spacing:2px;white-space:nowrap;">{head}</div>'
                                f'<div style="font-size:40px;font-weight:800;color:{c};white-space:nowrap;"{val[0]}>{val[1]}</div></div>')
BEATS[b] = dict(file="b5-health.html", body=title("HEALTH CHECK", "&amp; GRACEFUL DRAIN", "var(--mint)")
    + row2("r1", 260, 130, MINT, "GET /ping", "web server alive", "200 OK", "r1v", MINT, 30)
    + row2("r2", 410, 130, ROSE, "DATABASE", "connection refused", "DOWN", "r2v", ROSE, 30)
    + pills(565, [("p1", "SHALLOW CHECK = FALSE GREEN", ROSE)])
    + row2("r3", 650, 130, MINT, "GET /healthz", "db &middot; redis &middot; disk", "DEEP", "r3v", MINT, 30)
    + f'    <div id="dr" class="node" style="position:absolute;top:830px;left:90px;width:900px;height:400px;opacity:0;">\n'
      '      <div class="lbl">GRACEFUL DRAIN</div>\n'
      '      <div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:22px;width:800px;margin-left:auto;margin-right:auto;">'
    + step(0, "1 &middot; STOP NEW", ("", "NO NEW"), AMBER) + step(1, "2 &middot; ACTIVE CONN", (' id="cn"', "23"), AMBER)
    + step(2, "3 &middot; DEPLOY", ("", "RESTART"), SLATE) + step(3, "4 &middot; HEALTH PASS", ("", "READY"), MINT)
    + '</div></div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#r1", at(b, 'pinging'), 20)
    + POP("#p1", at(b, 'dangerous'), 14)
    + FADE("#r1v", at(b, 'alive'), 0.3)
    + POP("#r2", at(b, 'database'), 20)
    + FADE("#r2v", at(b, 'dead'), 0.3)
    + POP("#r3", at(b, 'deep'), 20)
    + FADE("#r3v", at(b, 'disk'), 0.3)
    + POP("#pl2", at(b, 'graceful'))
    + POP("#dr", at(b, 'drain'), 20)
    + POP("#d0", at(b, 'stop'), 14)
    + POP("#d1", at(b, 'connections'), 14)
    + COUNT("#cn", 23, 0, at(b, '23'), 1.2)
    + POP("#d2", at(b, 'only'), 14)
    + POP("#d3", at(b, 'restart'), 14))

# ── B6 · recap + cliffhanger to Session 10 ────────────────────────────
b = "b6_cliff"
BEATS[b] = dict(file="b6-cliff.html", body=title("THE FULL", "PICTURE", "var(--mint)")
    + row2("r1", 260, 120, AMBER, "VIRTUAL IP", "one public address", "VIP", "r1v", AMBER, 30)
    + row2("r2", 400, 120, MINT, "LOAD BALANCER", "algorithm &middot; health check", "HAPROXY", "r2v", MINT, 30)
    + row2("r3", 540, 120, SLATE, "BACKEND POOL", "server A &middot; server B", "HEALTHY", "r3v", MINT, 30)
    + pills(700, [("p1", "ALGORITHM PICKS", SLATE), ("p2", "HEALTH CHECK GUARDS", MINT)])
    + pills(780, [("p3", "DRAIN = ZERO DOWNTIME", AMBER)])
    + '    <div id="q" style="position:absolute;top:880px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="punch" style="color:var(--rose);">HTTPS?</div>\n'
      '      <div class="munit" style="margin-top:14px;">ENCRYPTED TRAFFIC AT THE DOOR</div></div>\n'
    + '    <div id="cta" style="position:absolute;top:1080px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="punch" style="color:var(--mint);">NEXT &middot; SESSION 10</div>\n'
      '      <div class="munit" style="margin-top:14px;">LAYER 4 VS LAYER 7</div></div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#r1", at(b, 'virtual'), 20) + FADE("#r1v", at(b, 'virtual'), 0.3)
    + POP("#r2", at(b, 'load'), 20) + FADE("#r2v", at(b, 'load'), 0.3)
    + POP("#r3", at(b, 'pool'), 20)
    + POP("#pl2", at(b, 'algorithm'))
    + POP("#p1", at(b, 'algorithm'), 14)
    + POP("#p2", at(b, 'health'), 14)
    + FADE("#r3v", at(b, 'guards'), 0.3)
    + POP("#p3", at(b, 'drain'), 14)
    + PULSE("#p3", at(b, 'downtime'))
    + FADE("#q", at(b, 'encrypted'), 0.45)
    + PULSE("#q", at(b, 'layer', 2))
    + FADE("#cta", at(b, 'session'), 0.5))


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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 09 — WHO SPLITS THE TRAFFIC?")
    p = p.replace(">SESSION 01<", ">SESSION 09<").replace("SESSION 01", "SESSION 09")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-09-en"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-09-en']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 09 · VO-EN · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-09-{t["id"]}"\n'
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
