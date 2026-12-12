"""Build SESI 15 (VO-ID) HyperFrames compositions.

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
ORDER = ["b0_hook", "b1_loop", "b2_probe", "b3_hpa", "b4_limit", "b5_storm", "b6_cliff"]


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
<template data-composition-id="sup-sesi-15-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-15-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-15-@ID@']=tl;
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



def dc(id_, left, top, label, val, sub_id, sub_a, sub_b, color, cb=ROSE, h=210):
    """Narrow data-center card (280px) with a swappable sub-label."""
    return card(id_, top, left, 280, h, label, val, swap_lbl(sub_id, sub_a, sub_b, cb), color)


# ── B0 · hook: pod dies at 3 AM ───────────────────────────────────────
b = "b0_hook"
BEATS[b] = dict(file="b0-hook.html", body=title("3:00 AM", "A POD CRASHES", "var(--rose)")
    + pills(250, [("p0", "OUT OF MEMORY &middot; NOBODY AWAKE", SLATE)])
    + card("c0", 340, 90, 435, 230, "POD-4", "CRASH", "out of memory", ROSE)
    + card("c1", 340, 555, 435, 230, "POD-11", "READY", "replacement pod", MINT)
    + row2("r1", 620, 130, SLATE, "OLD WAY &middot; PAGER", "engineer woken up, half asleep", "MINUTES", "r1v", ROSE, 30)
    + row2("r2", 780, 130, MINT, "NOW &middot; AUTO-HEALING", "nobody wakes up", "SECONDS", "r2v", MINT, 30)
    + metric("met", 960, "WHO DOES IT?", "THE ROBOT THAT KEEPS PODS ALIVE", AMBER, 110, cls="metric"),
    tl="  tl.set('#pl1,#pl2,#met',{opacity:1},0);\n"
    + POP("#p0", at(b, "satu"), 14)
    + POP("#c0", at(b, "crash"), 20)
    + SHAKE("#c0", at(b, "memori"))
    + POP("#r1", at(b, "dulu"), 20) + FADE("#r1v", at(b, "dibangunin"), 0.3)
    + TO("#c0", "opacity:0.4,duration:0.5", at(b, "sekarang"))
    + POP("#c1", at(b, "penggantinya"), 20)
    + POP("#r2", at(b, "ngelayanin"), 20) + FADE("#r2v", at(b, "detik"), 0.3)
    + PULSE("#c1", at(b, "kebangun"))
    + PULSE("#met", at(b, "siapa")))

# ── B1 · control loop: desired vs current ─────────────────────────────
b = "b1_loop"
BEATS[b] = dict(file="b1-loop.html", body=title("CONTROL", "LOOP", "var(--mint)")
    + codebox("cd", 260, "replicas: 10", AMBER)
    + lcard("c0", 400, 90, "DESIRED STATE", "v0", "10", "f0", MINT, "what you declared")
    + lcard("c1", 400, 555, "CURRENT STATE", "v1", "9", "f1", AMBER, "pods alive right now")
    + row2("r1", 690, 130, MINT, "REPLICASET &rarr; SCHEDULER", "create one new pod", "+1 POD", "r1v", MINT, 30)
    + metric("met", 870, "10 / 10", "REPLICAS RECONCILED", MINT, 130, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "control"))
    + POP("#cd", at(b, "angka"), 16)
    + POP("#c0", at(b, "desired"), 20) + FILL("#f0", 100, at(b, "state"))
    + POP("#c1", at(b, "ngecek"), 20) + FILL("#f1", 90, at(b, "berapa"))
    + PULSE("#c1", at(b, "sembilan"))
    + POP("#r1", at(b, "replikaset"), 20) + FADE("#r1v", at(b, "scheduler"), 0.3)
    + COUNT("#v1", 9, 10, at(b, "baru"), 0.6) + FILL("#f1", 100, at(b, "baru"))
    + TO("#v1", f"color:'{MINT}',duration:0.4", at(b, "baru"))
    + FADE("#met", at(b, "balik"), 0.45)
    + PULSE("#met", at(b, "sepuluh", 2)))

# ── B2 · liveness vs readiness ────────────────────────────────────────
b = "b2_probe"
BEATS[b] = dict(file="b2-probe.html", body=title("LIVENESS", "VS READINESS", "var(--amber)")
    + pills(260, [("p0", "2 PROBES &middot; 2 QUESTIONS", SLATE)])
    + lines_card("c0", 340, 90, 435, 260, "LIVENESS PROBE", "ALIVE?", MINT, [("l1", "FAIL &rarr; RESTART POD", ROSE)])
    + lines_card("c1", 340, 555, 435, 260, "READINESS PROBE", "READY?", AMBER, [("l2", "FAIL &rarr; NO TRAFFIC", AMBER)])
    + row2("r1", 640, 130, AMBER, "STILL LOADING", "kept alive, removed from the LB", "OUT OF LB", "r1v", AMBER, 30)
    + row2("r2", 800, 130, MINT, "USERS", "never routed to a cold pod", "NO 502", "r2v", MINT, 30)
    + metric("met", 980, "2 PROBES", "HEALTH &amp; READINESS CHECK", MINT, 110, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "penjaga"))
    + POP("#p0", at(b, "dua"), 14)
    + POP("#c0", at(b, "liveness"), 20) + PULSE("#c0", at(b, "hidup"))
    + FADE("#l1", at(b, "restart"), 0.3)
    + POP("#c1", at(b, "readiness"), 20) + FADE("#l2", at(b, "trafik"), 0.3)
    + POP("#r1", at(b, "loading"), 20) + FADE("#r1v", at(b, "dikeluarin"), 0.3)
    + POP("#r2", at(b, "user"), 20) + FADE("#r2v", at(b, "502"), 0.3)
    + FADE("#met", at(b, "502", 1, 0.4), 0.45))

# ── B3 · HPA autoscaling ──────────────────────────────────────────────
b = "b3_hpa"
BEATS[b] = dict(file="b3-hpa.html", body=title("AUTOSCALING", "HPA", "var(--mint)")
    + row2("r1", 260, 130, SLATE, "HORIZONTAL POD AUTOSCALER", "watches average CPU of all pods", "CPU", "r1v", SLATE, 30)
    + lcard("c0", 430, 90, "AVG CPU", "v0", "40%", "f0", AMBER, "scale-out threshold 70%")
    + lcard("c1", 430, 555, "PODS", "v1", "4", "f1", MINT, "running replicas")
    + pills(720, [("p1", "CPU &gt; 70% &rarr; SCALE OUT", AMBER)])
    + metric("met", 820, "4 &rarr; 20", "PODS ADDED &middot; NO BUTTON PRESSED", MINT, 130, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "hpa"))
    + POP("#r1", at(b, "horizontal"), 20) + FADE("#r1v", at(b, "autoscaler"), 0.3)
    + POP("#c0", at(b, "baca"), 20) + FILL("#f0", 40, at(b, "cpu"))
    + POP("#c1", at(b, "semua"), 20) + FILL("#f1", 20, at(b, "pod", 2))
    + COUNT("#v0", 40, 85, at(b, "lewat"), 0.9, "%") + FILL("#f0", 85, at(b, "lewat"), 0.9)
    + TO("#v0", f"color:'{ROSE}',duration:0.4", at(b, "70%")) + POP("#p1", at(b, "70%"), 14)
    + COUNT("#v1", 4, 20, at(b, "dari"), 1.2) + FILL("#f1", 100, at(b, "dari"), 1.2)
    + FADE("#met", at(b, "jadi"), 0.45)
    + PULSE("#met", at(b, "tombol")))

# ── B4 · requests vs limits / OOMKilled ───────────────────────────────
b = "b4_limit"
BEATS[b] = dict(file="b4-limit.html", body=title("REQUESTS", "VS LIMITS", "var(--rose)")
    + card("c0", 260, 90, 435, 220, "REQUESTS", "MIN", "guaranteed by the node", MINT)
    + card("c1", 260, 555, 435, 220, "LIMITS", "MAX", "hard ceiling", ROSE)
    + f'    <div id="mem" class="node" style="position:absolute;top:520px;left:90px;width:900px;height:210px;opacity:0;">\n'
      f'      <div class="lbl">POD MEMORY &middot; LIMIT 512 MiB</div>\n'
      f'      <div id="mv" style="font-size:56px;font-weight:800;color:{AMBER};">300 MiB</div>\n'
      f'      {bar("f0", AMBER, 24, "90%")}</div>\n'
    + pills(780, [("p1", "OOMKILLED &middot; EXIT CODE 137", ROSE)])
    + metric("met", 880, "OOM 137", "MEMORY LIMIT BREACH", ROSE, 130, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#c0", at(b, "request"), 20) + PULSE("#c0", at(b, "dijamin"))
    + POP("#pl2", at(b, "limits")) + POP("#c1", at(b, "limits"), 20) + PULSE("#c1", at(b, "mati"))
    + POP("#mem", at(b, "memory"), 20) + FILL("#f0", 58, at(b, "memory"))
    + COUNT("#mv", 300, 512, at(b, "nembus"), 0.8, " MiB") + FILL("#f0", 100, at(b, "nembus"), 0.8)
    + TO("#f0", f"backgroundColor:'{ROSE}',duration:0.3", at(b, "limit")) + TO("#mv", f"color:'{ROSE}',duration:0.3", at(b, "limit"))
    + SHAKE("#mem", at(b, "paksa"))
    + POP("#p1", at(b, "killed"), 14)
    + FADE("#met", at(b, "exit"), 0.45)
    + PULSE("#met", at(b, "137")))

# ── B5 · connection storm ─────────────────────────────────────────────
b = "b5_storm"
BEATS[b] = dict(file="b5-storm.html", body=title("CONNECTION", "STORM", "var(--rose)")
    + pills(260, [("p0", "FLASH SALE &middot; HPA MAX 200 PODS", AMBER)])
    + card("c0", 340, 90, 435, 230, "PODS", "200", "after autoscale", MINT)
    + card("c1", 340, 555, 435, 230, "CONN PER POD", "20", "DB pool size", AMBER)
    + row2("r1", 620, 130, ROSE, "ONE PRIMARY DATABASE", "all connections hit at once", "LOCKED", "r1v", ROSE, 30)
    + metric("met", 800, "4,000", "DB CONNECTIONS &middot; SATURATION", ROSE, 140, vid="mv", cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "kejebak"))
    + POP("#p0", at(b, "sale"), 14)
    + POP("#c0", at(b, "200"), 20) + PULSE("#c0", at(b, "aman"))
    + POP("#c1", at(b, "20"), 20)
    + FADE("#met", at(b, "itu"), 0.4) + COUNT("#mv", 0, 4000, at(b, "itu"), 1.2)
    + POP("#r1", at(b, "database", 2), 20) + FADE("#r1v", at(b, "kunci"), 0.3)
    + PULSE("#met", at(b, "sistem"))
    + SHAKE("#r1", at(b, "tumbang")))

# ── B6 · bottleneck moves + Level 1 done + teaser Session 16 ──────────
b = "b6_cliff"
BEATS[b] = dict(file="b6-cliff.html", body=title("MORE PODS", "SAME BOTTLENECK", "var(--amber)")
    + row2("r1", 260, 120, MINT, "APP LAYER", "pods scaled out", "OK", "r1v", MINT, 30)
    + row2("r2", 400, 120, ROSE, "DATABASE", "the bottleneck moved here", "SLOW", "r2v", ROSE, 30)
    + pills(560, [("p1", "LEVEL 1 &middot; COMPLETE", MINT)])
    + metric("q", 660, "MORE PODS, SLOWER?", "ONE NUMBER UP, WHOLE SYSTEM DOWN", ROSE)
    + metric("cta", 880, "NEXT &middot; SESSION 16", "PODS UP, DATABASE DOWN", MINT),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "bottleneck"))
    + POP("#r1", at(b, "aplikasi"), 20) + FADE("#r1v", at(b, "aplikasi", 1, 0.3), 0.3)
    + POP("#r2", at(b, "database"), 20) + FADE("#r2v", at(b, "database", 1, 0.3), 0.3)
    + POP("#p1", at(b, "level"), 14) + PULSE("#p1", at(b, "selesai"))
    + FADE("#q", at(b, "kenapa"), 0.45)
    + PULSE("#q", at(b, "lambat"))
    + FADE("#cta", at(b, "sesi"), 0.5)
    + PULSE("#cta", at(b, "tumbang")))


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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 15 — THE ROBOT THAT KEEPS PODS ALIVE")
    p = p.replace(">SESSION 01<", ">SESSION 15<").replace("SESSION 01", "SESSION 15")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-15-id"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-15-id']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 15 · VO-ID · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-15-{t["id"]}"\n'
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
