"""Build SESI 10 (VO-EN, Mimo Chloe) HyperFrames compositions.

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
W = json.load(open(os.path.join(HERE, "vo", "words-en.json"), encoding="utf-8"))
ORDER = ["b0_hook", "b1_l4", "b2_l7", "b3_path", "b4_sticky", "b5_trap", "b6_cliff"]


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
<template data-composition-id="sup-sesi-10-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-10-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-10-@ID@']=tl;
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


# ── B0 · hook: two guards ─────────────────────────────────────────────
b = "b0_hook"
BEATS[b] = dict(file="b0-hook.html", body=title("TWO GUARDS", "LAYER 4 VS LAYER 7", "var(--amber)")
    + card("c0", 290, 90, 435, 250, "GUARD 1", "L4", "checks the ticket", SLATE)
    + card("c1", 290, 555, 435, 250, "GUARD 2", "L7", "opens the bag", AMBER)
    + pills(590, [("p1", "IP:PORT ONLY", SLATE), ("p2", "READS THE CONTENT", AMBER)])
    + metric("met", 760, "L4 VS L7", "FAST CONNECTION VS SMART INSPECTION", MINT, 120, cls="metric"),
    tl="  tl.set('#pl1,#pl2,#met',{opacity:1},0);\n"
    + POP("#c0", at(b, "first"), 20)
    + POP("#p1", at(b, "ticket"), 14)
    + POP("#c1", at(b, "second"), 20)
    + POP("#p2", at(b, "reads"), 14)
    + PULSE("#c1", at(b, "room"))
    + PULSE("#met", at(b, "difference"))
    + PULSE("#pl2", at(b, "7")))

# ── B1 · layer 4: TCP passthrough ─────────────────────────────────────
b = "b1_l4"
BEATS[b] = dict(file="b1-l4.html", body=title("LAYER 4", "TCP PASSTHROUGH", "var(--slate)")
    + flow3(["CLIENT", "L4 LB", "BACKEND"], ["203.0.113.5", "sees IP:PORT", "10.0.0.11:443"], [SLATE, SLATE, MINT])
    + pills(510, [("p1", "IP + PORT ONLY", SLATE)])
    + pills(590, [("p2", "TLS: NOT DECRYPTED", AMBER), ("p3", "PAYLOAD: NOT READ", AMBER)])
    + metric("met", 700, "0", "PACKETS / SEC &middot; TINY CPU", MINT, 130, vid="pps", cls="metric")
    + pills(1000, [("d1", "DATABASE", MINT), ("d2", "REDIS", MINT), ("d3", "GAME SERVER", MINT)]),
    tl=POP("#pl1", 0.1)
    + f"  tl.fromTo('#n0,#n1,#n2',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.45,stagger:0.12}},{at(b, 'load')});\n"
    + POP("#pl2", at(b, "cares"))
    + POP("#p1", at(b, "address"), 14)
    + DRAW("#ar1", at(b, "port"), 0.4) + DRAW("#ar2", at(b, "port", 1, 0.3), 0.4)
    + POP("#p2", at(b, "connection"), 14)
    + POP("#p3", at(b, "message"), 14)
    + FADE("#met", at(b, "fast"), 0.45)
    + COUNT("#pps", 0, 1000000, at(b, "million"), 1.0)
    + PULSE("#met", at(b, "processor"))
    + POP("#d1", at(b, "databases"), 14)
    + POP("#d2", at(b, "redis"), 14)
    + POP("#d3", at(b, "game"), 14)
    + PULSE("#d3", at(b, "all", 2)))

# ── B2 · layer 7: TLS termination + HTTP parsing ──────────────────────
b = "b2_l7"
BEATS[b] = dict(file="b2-l7.html", body=title("LAYER 7", "TLS TERMINATION", "var(--amber)")
    + flow3(["CLIENT", "L7 LB", "BACKEND"], ["HTTPS", "holds the cert", "plain HTTP"], [MINT, AMBER, SLATE])
    + pills(510, [("e1", "ENCRYPTED IN", MINT), ("e2", "DECRYPTED HERE", AMBER), ("e3", "PLAIN OUT", SLATE)])
    + f'    <div id="pay" class="node" style="position:absolute;top:610px;left:90px;width:900px;height:300px;opacity:0;'
      f'align-items:flex-start;padding-left:60px;box-sizing:border-box;">\n'
      f'      <div class="lbl">LB READS THE REQUEST</div>\n'
      f'      <div id="h1" class="rt" style="margin-top:20px;opacity:0;">GET <span id="ph">/api/v1/checkout</span> HTTP/2</div>\n'
      f'      <div id="h2" class="rt" style="margin-top:14px;opacity:0;color:{SLATE};">Host: api.tokomu.com</div>\n'
      f'      <div id="h3" class="rt" style="margin-top:14px;opacity:0;color:{SLATE};">Cookie: sid=7f3a</div></div>\n'
    + metric("met", 980, "TLS OFFLOAD", "BACKEND SKIPS ENCRYPTION WORK", AMBER),
    tl=POP("#pl1", 0.1)
    + f"  tl.fromTo('#n0,#n1,#n2',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.45,stagger:0.12}},{at(b, 'load')});\n"
    + PULSE("#n1", at(b, "certificate"))
    + POP("#e1", at(b, "encryption"), 14) + DRAW("#ar1", at(b, "encryption"), 0.5)
    + POP("#e2", at(b, "unlocked"), 14)
    + POP("#pl2", at(b, "called"))
    + POP("#e3", at(b, "termination"), 14) + DRAW("#ar2", at(b, "termination"), 0.5)
    + POP("#pay", at(b, "read"), 20)
    + FADE("#h1", at(b, "method"), 0.35)
    + FADE("#h2", at(b, "headers"), 0.35)
    + FADE("#h3", at(b, "cookies"), 0.35)
    + TO("#ph", f"color:'{AMBER}',duration:0.3", at(b, "path"))
    + FADE("#met", at(b, "bonus"), 0.45)
    + PULSE("#met", at(b, "anymore")))

# ── B3 · path-based routing ───────────────────────────────────────────
b = "b3_path"
link = lambda top: f'    <div style="position:absolute;top:{top}px;left:538px;width:4px;height:40px;background:{AX};"></div>\n'
BEATS[b] = dict(file="b3-path.html", body=title("PATH-BASED", "ROUTING", "var(--mint)")
    + f'    <div id="lb" class="node" style="position:absolute;top:260px;left:290px;width:500px;height:130px;opacity:0;'
      f'display:flex;align-items:center;justify-content:center;box-sizing:border-box;border-color:{AMBER};">'
      f'<div style="font-size:44px;font-weight:800;color:{AMBER};">L7 LOAD BALANCER</div></div>\n'
    + link(390)
    + row2("r1", 430, 140, MINT, "/api/checkout", "&rarr; payment cluster", "PAY", "r1v", MINT, 32)
    + link(570)
    + row2("r2", 610, 140, SLATE, "/static/*", "&rarr; storage cluster", "IMG", "r2v", SLATE, 32)
    + link(750)
    + row2("r3", 790, 140, AMBER, "/ws", "&rarr; websocket cluster", "WS", "r3v", AMBER, 32)
    + metric("met", 1010, "ONE DOMAIN", "MANY MICROSERVICES BEHIND IT", MINT),
    tl=POP("#pl1", 0.1)
    + POP("#lb", at(b, "route"), 20)
    + POP("#pl2", at(b, "smartly"))
    + POP("#r1", at(b, "checkout"), 20) + FADE("#r1v", at(b, "payment"), 0.3)
    + POP("#r2", at(b, "image"), 20) + FADE("#r2v", at(b, "storage"), 0.3)
    + POP("#r3", at(b, "websocket"), 20) + FADE("#r3v", at(b, "websocket", 2), 0.3)
    + FADE("#met", at(b, "domain"), 0.45)
    + PULSE("#met", at(b, "behind", 1, 0.25)))

# ── B4 · sticky session ───────────────────────────────────────────────
b = "b4_sticky"
BEATS[b] = dict(file="b4-sticky.html", body=title("STICKY", "SESSION", "var(--slate)")
    + card("c0", 280, 90, 435, 230, "SERVER A", "SESSION", "user #123 in RAM", MINT)
    + card("c1", 280, 555, 435, 230, "SERVER B", "EMPTY", "no session for #123", ROSE)
    + pills(560, [("p1", "NO STICKY: REQ 2 &rarr; B", ROSE), ("p2", "NOT LOGGED IN", ROSE)])
    + f'    <div id="ck" class="node" style="position:absolute;top:670px;left:90px;width:900px;height:250px;opacity:0;">\n'
      f'      <div class="lbl">LB PINS THE USER</div>\n'
      f'      <div id="k1" class="rt" style="margin-top:22px;opacity:0;color:{MINT};">Set-Cookie: SRV=A</div>\n'
      f'      <div id="k2" class="rt" style="margin-top:16px;opacity:0;">USER #123 &rarr; ALWAYS SERVER A</div></div>\n'
    + metric("met", 1000, "STICKY", "SESSION AFFINITY VIA COOKIE", SLATE, 110, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#c0", at(b, "app"), 20)
    + PULSE("#c0", at(b, "memory"))
    + POP("#c1", at(b, "next"), 20)
    + POP("#p1", at(b, "lands"), 14)
    + POP("#p2", at(b, "looks"), 14) + SHAKE("#c1", at(b, "out"))
    + POP("#pl2", at(b, "sticky"))
    + FADE("#met", at(b, "session"), 0.45)
    + POP("#ck", at(b, "load"), 20)
    + FADE("#k1", at(b, "cookie"), 0.35)
    + FADE("#k2", at(b, "always"), 0.35)
    + PULSE("#ck", at(b, "server", 3)))

# ── B5 · the sticky trap ──────────────────────────────────────────────
b = "b5_trap"
def scard(i, left, name, a, b_, cb):
    return (f'    <div id="c{i}" class="node" style="position:absolute;top:270px;left:{left}px;width:435px;height:220px;opacity:0;">\n'
            f'      <div class="lbl">SERVER {name} &middot; LOAD</div>\n'
            f'      {bar(f"f{i}", MINT, 26, "90%")}\n'
            f'      {swap_lbl(f"w{i}", a, b_, cb)}</div>\n')
BEATS[b] = dict(file="b5-trap.html", body=title("THE TRAP", "STICKY HURTS LATER", "var(--rose)")
    + scard(0, 90, "A", "UP", "100% LOAD", ROSE) + scard(1, 555, "B", "OK", "IDLE", MINT)
    + pills(540, [("p1", "IF A DIES:", ROSE), ("p2", "ALL ITS USERS LOGGED OUT", ROSE)])
    + card("u0", 630, 90, 435, 220, "CPU &middot; SERVER A", "0%", "heavy users pinned", ROSE, vid="ca")
    + card("u1", 630, 555, 435, 220, "CPU &middot; SERVER B", "0%", "barely used", MINT, vid="cb")
    + pills(900, [("p3", "CAN'T SCALE IN SAFELY", AMBER)])
    + metric("met", 1010, "STATELESS", "THE REAL FIX &middot; SESSION 12", MINT),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "trap"))
    + f"  tl.fromTo('#c0,#c1',{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.5,stagger:0.1}},{at(b, 'if')});\n"
    + FILL("#f0", 55, at(b, "server"), 0.45) + FILL("#f1", 5, at(b, "server"), 0.45)
    + FILL("#f0", 100, at(b, "crashes"), 0.4, f",background:'{ROSE}'") + SWAP("w0", at(b, "crashes")) + SHAKE("#c0", at(b, "restarts"))
    + POP("#p1", at(b, "every"), 14)
    + POP("#p2", at(b, "kicked"), 14)
    + POP("#u0", at(b, "few"), 20) + COUNT("#ca", 0, 100, at(b, "100"), 0.7, "%")
    + POP("#u1", at(b, "while"), 20) + COUNT("#cb", 0, 5, at(b, "5%"), 0.5, "%") + SWAP("w1", at(b, "5%"))
    + POP("#p3", at(b, "shut"), 14)
    + PULSE("#p3", at(b, "stuck", 2))
    + FADE("#met", at(b, "stateless"), 0.45)
    + PULSE("#met", at(b, "session")))

# ── B6 · L4 + L7 recap + cliffhanger to Session 11 ────────────────────
b = "b6_cliff"
BEATS[b] = dict(file="b6-cliff.html", body=title("L4 + L7", "USE BOTH", "var(--mint)")
    + lines_card("c0", 260, 90, 435, 420, "LAYER 4", "TCP/UDP", SLATE,
                 [("l0a", "RAW SPEED", SLATE), ("l0b", "DATABASE &middot; GAME", SLATE), ("l0c", "MILLIONS OF CONNS", SLATE)])
    + lines_card("c1", 260, 555, 435, 420, "LAYER 7", "HTTP", AMBER,
                 [("l1a", "WEB &middot; MICROSERVICES", AMBER), ("l1b", "PATH ROUTING", AMBER), ("l1c", "TLS OFFLOAD", AMBER)])
    + pills(720, [("p1", "REAL WORLD: BOTH, TOGETHER", MINT)])
    + metric("q", 830, "SLOW CLIENTS?", "HOGGING YOUR BACKEND WORKERS", ROSE)
    + metric("cta", 1050, "NEXT &middot; SESSION 11", "ONE DOOR FOR EVERYTHING", MINT),
    tl=POP("#pl1", 0.1)
    + POP("#c0", at(b, "layer"), 20)
    + FADE("#l0a", at(b, "speed"), 0.3)
    + FADE("#l0b", at(b, "databases"), 0.3)
    + FADE("#l0c", at(b, "millions"), 0.3)
    + POP("#c1", at(b, "layer", 2), 20)
    + FADE("#l1a", at(b, "web"), 0.3)
    + FADE("#l1b", at(b, "path"), 0.3)
    + FADE("#l1c", at(b, "encryption"), 0.3)
    + POP("#pl2", at(b, "real"))
    + POP("#p1", at(b, "together"), 14)
    + FADE("#q", at(b, "what"), 0.45)
    + PULSE("#q", at(b, "workers"))
    + FADE("#cta", at(b, "session"), 0.5)
    + PULSE("#cta", at(b, "door")))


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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 10 — LAYER 4 VS LAYER 7")
    p = p.replace(">SESSION 01<", ">SESSION 10<").replace("SESSION 01", "SESSION 10")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-10-id"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-10-id']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 10 · VO-EN · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-10-{t["id"]}"\n'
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
