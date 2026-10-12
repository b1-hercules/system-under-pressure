"""Build SESI 04 (VO-EN, Mimo Chloe) HyperFrames compositions.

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
ORDER = ["b0_mystery", "b1_triangle", "b2_phases", "b3_myth", "b4_claim", "b5_buckle", "b6_cliff"]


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
<template data-composition-id="sup-sesi-04-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-04-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-04-@ID@']=tl;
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


# ── B0 · more users, same TPS ─────────────────────────────────────────
b = "b0_mystery"
BEATS[b] = dict(file="b0-mystery.html", body=title("MORE USERS", "SAME TPS?", "var(--rose)")
    + card("c1", 300, 90, 435, 200, "VIRTUAL USERS", "500", "in the load test", SLATE, vid="vu")
    + card("c2", 300, 555, 435, 200, "TPS", "250", "transactions done / s", MINT)
    + chart("ch", 540, 470,
            path("exp", "M60,300 L820,150", AMBER, 5, 0.8) + path("vul", "M60,330 L820,60", SLATE, 6)
            + path("tpl", "M60,300 L820,300", MINT, 7),
            '      <div class="rs" style="position:absolute;top:24px;right:30px;margin:0;">500 &rarr; 1,000 VU</div>\n'
            + legend([("VIRTUAL USERS", SLATE), ("EXPECTED TPS", AMBER), ("ACTUAL TPS", MINT)]))
    + pills(1050, [("e1", "EXPECTED 2&times; TPS", AMBER), ("e2", "ACTUAL: FLAT", ROSE)])
    + '    <div id="sub" class="sub" style="position:absolute;top:1170px;left:0;width:1080px;opacity:0;">'
      'More users &ne; more finished transactions</div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#c1", at(b, 'virtual'), 20)
    + FADE("#ch", at(b, 'raise'))
    + COUNT("#vu", 500, 1000, at(b, '000'), 0.9)
    + DRAW("#vul", at(b, '000'), 1.0)
    + POP("#c2", at(b, 'transactions'), 20)
    + DRAW("#exp", at(b, 'double'), 0.9)
    + POP("#e1", at(b, 'double'), 14)
    + DRAW("#tpl", at(b, 'tps'), 1.0)
    + PULSE("#c2", at(b, 'move'))
    + POP("#e2", at(b, 'move'), 14)
    + POP("#pl2", at(b, 'move', 1, 0.3))
    + POP("#sub", at(b, 'more'), 10)
    + PULSE("#c2", at(b, 'flat')))

# ── B1 · the triangle ─────────────────────────────────────────────────
b = "b1_triangle"
TRI = (f'    <svg width="1080" height="1000" viewBox="0 0 1080 1000" style="position:absolute;top:0;left:0;">'
       + path("t1", "M540,420 L285,720", SLATE, 4) + path("t2", "M540,420 L795,720", SLATE, 4)
       + path("t3", "M480,785 L600,785", SLATE, 4) + '</svg>\n')


def tnode(id_, top, left, w, name, sym, sub, color):
    return (f'    <div id="{id_}" class="node" style="position:absolute;top:{top}px;left:{left}px;width:{w}px;'
            f'height:130px;opacity:0;border-color:{color};">\n'
            f'      <div style="font-size:32px;font-weight:800;color:{color};">{name} &middot; {sym}</div>\n'
            f'      <div class="rs">{sub}</div></div>\n')


BEATS[b] = dict(file="b1-triangle.html", body=title("THREE NUMBERS", "ONE TRIANGLE")
    + TRI
    + tnode("n1", 290, 330, 420, "CONCURRENCY", "N", "users inside the system", LAV)
    + tnode("n2", 720, 90, 390, "THROUGHPUT", "X", "done / second", MINT)
    + tnode("n3", 720, 600, 390, "RESP. TIME", "R", "time per transaction", AMBER)
    + '    <div id="fm" style="position:absolute;top:930px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="metric" style="font-size:84px;letter-spacing:0;">N = X &times; (R + '
      f'<span id="fz" style="color:{AMBER};">Z</span>)</div>\n'
      '      <div id="fzl" class="munit" style="margin-top:14px;opacity:0;">Z = THINK TIME</div></div>\n'
    + pills(1170, [("g1", "CHANGE ONE &rarr; THE OTHER TWO MOVE", ROSE)]),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, 'three'))
    + POP("#n2", at(b, 'throughput'), 20)
    + POP("#n1", at(b, 'concurrency'), 20)
    + DRAW("#t1", at(b, 'concurrency', 1, 0.4), 0.6)
    + POP("#n3", at(b, 'response'), 20)
    + DRAW("#t2", at(b, 'response', 1, 0.4), 0.6)
    + DRAW("#t3", at(b, 'takes'), 0.6)
    + FADE("#fm", at(b, 'formula'))
    + PULSE("#n2", at(b, 'throughput', 2))
    + PULSE("#n3", at(b, 'response', 2))
    + FADE("#fzl", at(b, 'think'), 0.4)
    + PULSE("#fz", at(b, 'think'))
    + POP("#g1", at(b, 'change'), 14)
    + SHAKE("#n1,#n2,#n3", at(b, 'shift')))

# ── B2 · three phases ─────────────────────────────────────────────────
b = "b2_phases"
ZL = ('      <div id="z1" class="lbl" style="position:absolute;top:70px;left:180px;opacity:0;color:var(--mint);">1 &middot; LINEAR</div>\n'
      '      <div id="z2" class="lbl" style="position:absolute;top:70px;left:370px;opacity:0;color:var(--amber);">2 &middot; KNEE</div>\n'
      '      <div id="z3" class="lbl" style="position:absolute;top:70px;left:640px;opacity:0;color:var(--rose);">3 &middot; BUCKLE</div>\n'
      '      <div class="rs" style="position:absolute;top:24px;left:96px;margin:0;">TPS &uarr;</div>\n'
      '      <div class="rs" style="position:absolute;top:430px;right:40px;margin:0;">VIRTUAL USERS &rarr;</div>\n')
BEATS[b] = dict(file="b2-phases.html", body=title("THREE PHASES", "OF EVERY LOAD TEST")
    + chart("ch", 300, 540,
            path("p1", "M60,340 L330,140", MINT, 7) + path("p2", "M330,140 L570,140", AMBER, 7)
            + path("p3", "M570,140 Q660,150 800,340", ROSE, 7)
            + path("rt", "M60,370 C420,365 620,340 800,210", LAV, 4, 0.85),
            ZL + legend([("TPS", MINT), ("RESPONSE TIME", LAV)]))
    + pills(900, [("q1", "EXTRA USERS &rarr; LONGER QUEUE", SLATE)])
    + pills(1000, [("q2", "TPS &darr; &middot; RESPONSE TIME &uarr;&uarr;", ROSE)]),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, 'phases'))
    + FADE("#ch", at(b, 'first'))
    + POP("#z1", at(b, 'linear'), 10)
    + DRAW("#p1", at(b, 'add'), 1.2)
    + POP("#z2", at(b, 'knee'), 10)
    + DRAW("#p2", at(b, 'ceiling'), 1.0)
    + PULSE("#z2", at(b, 'flat'))
    + POP("#q1", at(b, 'extra'), 14)
    + POP("#z3", at(b, 'buckle'), 10)
    + DRAW("#p3", at(b, 'overwhelmed'), 1.0)
    + DRAW("#rt", at(b, 'response'), 1.0)
    + POP("#q2", at(b, 'skyrockets'), 14))

# ── B3 · myth 1 VU = 1 TPS ────────────────────────────────────────────
b = "b3_myth"
XS = (f'    <svg width="520" height="130" viewBox="0 0 520 130" style="position:absolute;top:150px;left:280px;">'
      + path("x1", "M20,10 L500,120", ROSE, 5, 0.75) + path("x2", "M500,10 L20,120", ROSE, 5, 0.75) + '</svg>\n')
BEATS[b] = dict(file="b3-myth.html", body=title("MYTH", "1 VU = 1 TPS", "var(--rose)")
    + XS
    + card("c1", 320, 90, 435, 200, "RESPONSE TIME", "2 s", "per transaction", AMBER)
    + card("c2", 320, 555, 435, 200, "VIRTUAL USERS", "500", "zero think time", SLATE)
    + '    <div id="met" style="position:absolute;top:580px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="metric" style="color:var(--mint);"><span id="mv">0</span>'
      '<span style="font-size:52px;letter-spacing:0;"> TPS</span></div>\n'
      '      <div class="munit" style="margin-top:14px;">NOT 500</div></div>\n'
    + '    <div id="fm" class="node" style="position:absolute;top:880px;left:90px;width:900px;height:200px;opacity:0;">\n'
      '      <div style="font-size:44px;font-weight:800;">X = N / (R + Z)</div>\n'
      f'      <div id="f2" style="font-size:40px;font-weight:700;color:{MINT};margin-top:10px;opacity:0;">'
      '= 500 / (2 + 0) = 250</div></div>\n'
    + pills(1140, [("lie", "NO R, NO Z &rarr; THE TEST LIES", ROSE)]),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, 'thinking'))
    + DRAW("#x1", at(b, 'tps'), 0.3)
    + DRAW("#x2", at(b, 'tps', 1, 0.25), 0.3)
    + POP("#c1", at(b, 'response'), 20)
    + PULSE("#c1", at(b, 'two'))
    + POP("#c2", at(b, '500'), 20)
    + PULSE("#c2", at(b, 'pause'))
    + FADE("#met", at(b, 'produce'), 0.4)
    + COUNT("#mv", 0, 250, at(b, '250'), 0.9)
    + FADE("#fm", at(b, '500', 2))
    + POP("#f2", at(b, 'divided'), 10)
    + PULSE("#fm", at(b, 'think'))
    + POP("#lie", at(b, 'lying'), 14))

# ── B4 · the 10,000-user claim (payoff) ───────────────────────────────
b = "b4_claim"


def ccard(id_, left, label, l2, vid, val, color):
    return (f'    <div id="{id_}" class="node" style="position:absolute;top:400px;left:{left}px;width:435px;'
            f'height:400px;opacity:0;border-color:{color};">\n'
            f'      <div class="lbl" style="color:{color};">{label}</div>\n'
            f'      <div class="rs" style="margin-top:14px;">10,000 users</div>\n'
            f'      <div class="rs" id="{id_}z">{l2}</div>\n'
            f'      <div style="font-size:76px;font-weight:800;color:{color};margin-top:26px;">'
            f'<span id="{vid}">0</span></div>\n'
            f'      <div class="munit" style="margin-top:6px;">TPS</div></div>\n')


BEATS[b] = dict(file="b4-claim.html", body=title("&ldquo;10,000 USERS&rdquo;", "MEANS WHAT?", "var(--amber)")
    + pills(290, [("amb", "AMBIGUOUS", ROSE)])
    + ccard("r1", 90, "READING", "think time 30 s", "r1v", 0, MINT)
    + ccard("r2", 555, "CHECKOUT", "same second", "r2v", 0, ROSE)
    + '    <div id="met" style="position:absolute;top:860px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="metric" style="color:var(--amber);">30&times;</div>\n'
      '      <div class="munit" style="margin-top:14px;">SAME CLAIM &middot; 30&times; THE LOAD</div></div>\n'
    + pills(1130, [("ask", "ALWAYS ASK: N &middot; X &middot; R", MINT)]),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, 'line'))
    + POP("#amb", at(b, 'ambiguous'), 14)
    + POP("#r1", at(b, 'casually'), 20)
    + PULSE("#r1z", at(b, '30'))
    + COUNT("#r1v", 0, 333, at(b, '330'), 0.9)
    + POP("#r2", at(b, 'hit'), 20)
    + COUNT("#r2v", 0, 10000, at(b, 'they'), 1.0)
    + FADE("#met", at(b, '30', 2), 0.45)
    + POP("#ask", at(b, 'ask'), 14)
    + PULSE("#ask", at(b, 'numbers')))

# ── B5 · find the buckle point ────────────────────────────────────────
b = "b5_buckle"
RET = (f'<g id="kn" opacity="0"><circle cx="420" cy="112" r="10" fill="{AMBER}"/></g>'
       f'<g id="ret" opacity="0"><circle cx="575" cy="128" r="34" fill="none" stroke="{ROSE}" stroke-width="4"/>'
       f'<line x1="575" y1="80" x2="575" y2="176" stroke="{ROSE}" stroke-width="3"/>'
       f'<line x1="527" y1="128" x2="623" y2="128" stroke="{ROSE}" stroke-width="3"/></g>')
BL = ('      <div id="knl" class="lbl" style="position:absolute;top:205px;left:415px;opacity:0;color:var(--amber);">KNEE</div>\n'
      '      <div id="bkl" class="lbl" style="position:absolute;top:70px;left:640px;opacity:0;color:var(--rose);">BUCKLE POINT</div>\n'
      '      <div class="rs" style="position:absolute;top:24px;left:96px;margin:0;">TPS &uarr;</div>\n'
      '      <div class="rs" style="position:absolute;top:430px;right:40px;margin:0;">STRESS TEST LOAD &rarr;</div>\n')
BEATS[b] = dict(file="b5-buckle.html", body=title("FIND THE", "BUCKLE POINT", "var(--rose)")
    + chart("ch", 300, 500,
            path("up", "M60,350 C250,140 360,112 500,112", MINT, 7)
            + path("dn", "M500,112 C600,112 680,190 800,350", ROSE, 7) + RET, BL)
    + f'    <div id="rl" class="node" style="position:absolute;top:860px;left:90px;width:900px;height:160px;opacity:0;">\n'
      '      <div class="lbl">RATE LIMITER</div>\n'
      '      <div style="position:relative;height:64px;width:100%;margin-top:8px;text-align:center;">\n'
      f'        <div id="off" style="position:absolute;inset:0;font-size:52px;font-weight:800;color:{SLATE};">OFF</div>\n'
      f'        <div id="on" style="position:absolute;inset:0;font-size:52px;font-weight:800;color:{MINT};opacity:0;">ON</div>'
      '</div></div>\n'
    + pills(1090, [("m1", "REJECT NEW USERS FAST", MINT), ("m2", "&gt; ALL FALL TOGETHER", ROSE)]),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, 'stress'))
    + FADE("#ch", at(b, 'stress'))
    + DRAW("#up", at(b, 'pushes'), 1.2)
    + FADE("#kn", at(b, 'knee'), 0.3)
    + FADE("#knl", at(b, 'knee'), 0.3)
    + DRAW("#dn", at(b, 'finds'), 0.9)
    + FADE("#ret", at(b, 'breaking'), 0.35)
    + POP("#bkl", at(b, 'buckle'), 10)
    + POP("#rl", at(b, 'ops'), 20)
    + TO("#off", "opacity:0,duration:0.25", at(b, 'switch'))
    + FADE("#on", at(b, 'switch'), 0.25)
    + POP("#m1", at(b, 'reject'), 14)
    + POP("#m2", at(b, 'crash'), 14))

# ── B6 · cliffhanger: what runs out? ──────────────────────────────────
b = "b6_cliff"
DR = [("d1", "CPU"), ("d2", "MEMORY"), ("d3", "?"), ("d4", "?"), ("d5", "OS &middot; ?"), ("d6", "?")]
drawers = "".join(
    f'    <div id="{i}" class="node" style="position:absolute;top:{320 + (k // 3) * 220}px;'
    f'left:{90 + (k % 3) * 310}px;width:280px;height:190px;opacity:0;">\n'
    f'      <div style="font-size:40px;font-weight:800;" id="{i}t">{t}</div>\n'
    f'      <div style="position:relative;height:34px;width:100%;"><div class="rs" id="{i}s" style="position:absolute;left:0;right:0;margin:0;text-align:center;">LOCKED</div>'
    + (f'<div class="rs" id="{i}e" style="position:absolute;left:0;right:0;margin:0;text-align:center;opacity:0;color:{ROSE};">EMPTY</div>' if i == "d5" else "")
    + '</div></div>\n'
    for k, (i, t) in enumerate(DR))
BEATS[b] = dict(file="b6-cliff.html", body=title("WHAT ACTUALLY", "RUNS OUT?", "var(--amber)")
    + drawers
    + '    <div id="cta" style="position:absolute;top:880px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="punch" style="color:var(--mint);">NEXT &middot; SESSION 05</div>\n'
      '      <div class="munit" style="margin-top:14px;">WHAT ACTUALLY RUNS OUT</div></div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, 'runs'))
    + f"  tl.fromTo('#d1,#d2,#d3,#d4,#d5,#d6',{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.4,stagger:0.08}},{at(b, 'server')});\n"
    + TO("#d1", f"borderColor:'{SLATE}',duration:0.3", at(b, 'cpu'))
    + PULSE("#d1", at(b, 'cpu'))
    + TO("#d2", f"borderColor:'{SLATE}',duration:0.3", at(b, 'memory'))
    + PULSE("#d2", at(b, 'memory'))
    + f"  tl.to('#d3,#d4,#d6',{{scale:1.05,duration:0.3,yoyo:true,repeat:1,stagger:0.1}},{at(b, 'drawer')});\n"
    + TO("#d5", f"borderColor:'{AMBER}',duration:0.3", at(b, 'os'))
    + PULSE("#d5", at(b, 'os'))
    + TO("#d5", f"borderColor:'{ROSE}',duration:0.3", at(b, 'empty'))
    + TO("#d5s", f"color:'{ROSE}',duration:0.3", at(b, 'empty'))
    + TO("#d5s", "opacity:0,duration:0.2", at(b, 'empty'))
    + FADE("#d5e", at(b, 'empty'), 0.3)
    + FADE("#cta", at(b, 'session'), 0.5)
    + PULSE("#cta", at(b, 'runs', 2)))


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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 04 — THREE NUMBERS THAT GET MIXED UP")
    p = p.replace(">SESSION 01<", ">SESSION 04<").replace("SESSION 01", "SESSION 04")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-04-en"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-04-en']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 04 · VO-EN · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-04-{t["id"]}"\n'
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
