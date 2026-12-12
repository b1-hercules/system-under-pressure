"""Build SESI 16 (VO-EN) HyperFrames compositions.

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
ORDER = ["b0_hook", "b1_math", "b2_memory", "b3_contention", "b4_trap", "b5_shift", "b6_cliff"]
LANG = "en"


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
<template data-composition-id="sup-sesi-16-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-16-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-16-@ID@']=tl;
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


# ── Sesi 16 anchors: the spoken word each cue lands on, per VO language ──
AN = {
    "id": {
        "b0_hook": dict(p0="sale", c0="kubernetes", c0n="100", c1="harusnya", c1n="malah", red="lambat", shake="kok"),
        "b1_math": dict(pl2="hitung", r1="tiap", r1v="200", pulse="aman", r2="100", r2v="2000", met="nyerbu",
                        metp="sanggup"),
        "b2_memory": dict(pl2="gratis", p0="proses", ram="makan", grow="2000", r1v="ramnya", rampulse="habis",
                          r2="cache", hit="kegusur", met="sekarang", metp="disk"),
        "b3_contention": dict(pl2="ribuan", c0="database", c1="ngelayanin", cnt="2000", cpu="waktunya", red="habis",
                              cpup="query", r1=("kunci", 1), r1v="sale", r2="satu", r2v="nunggu", met="ratusan",
                              metp="belakang"),
        "b4_trap": dict(pl2="naikin", cd="max", r1="core", r2="ram", r3="disk", p1="tadinya", p2="sekarang",
                        met="jebol", metp="matiin", shake="paksa"),
        "b5_shift": dict(pl2="shifting", app=("pipa", 1), la="dilebarin", db=("pipa", 2), lb="sempit",
                         p0=("sempit", 1, 0.4), lc="parah", l1="nambah", l2="20", l3="lambat", l4="banyak",
                         shake="tumbang"),
        "b6_cliff": dict(pl2=("database", 1), r1="bayangin", r1v="petugas", r2="resepsionis", r2v="100", q="sisanya",
                         qp="cepat", cta="sesi", ctap="penjaga"),
    },
    "en": {
        "b0_hook": dict(p0="sale", c0="kubernetes", c0n="100", c1="should", c1n="gets", red="slower", shake="how"),
        "b1_math": dict(pl2="math", r1="each", r1v="200", pulse="fine", r2="100", r2v="2000", met="hitting",
                        metp="handle"),
        "b2_memory": dict(pl2="free", p0="process", ram="eats", grow="2", r1v=("ram", 1), rampulse="managing",
                          r2="cache", hit=("data", 2), met="now", metp="slower"),
        "b3_contention": dict(pl2="thousands", c0="database", c1="serving", cnt="2", cpu=("time", 1), red="switching",
                              cpup="queries", r1=("lock", 1), r1v="sale", r2="one", r2v="wait", met="hundreds",
                              metp="behind"),
        "b4_trap": dict(pl2="raise", cd="max", r1="cores", r2="ram", r3="disk", p1="before", p2="now", met="memory",
                        shake="kills", metp="user"),
        "b5_shift": dict(pl2="shifting", app=("pipe", 1), la="layer", db="narrower", lb=("pipe", 2),
                         p0=("pipe", 2, 0.4), lc="worse", l1="adds", l2="20", l3="slows", l4=("more", 2),
                         shake="falls"),
        "b6_cliff": dict(pl2=("database", 1), r1="imagine", r1v="clerk", r2="receptionist", r2v="100", q="rest",
                         qp="faster", cta="session", ctap="gatekeeper"),
    },
}


def X(key):
    """Cue time for anchor `key` of the current beat `b` in the current VO language."""
    v = AN[LANG][b][key]
    return at(b, *((v,) if isinstance(v, str) else v))


# ── B0 · hook: 10 -> 100 pods, response time 10x worse ────────────────
b = "b0_hook"
BEATS[b] = dict(file="b0-hook.html", body=title("PODS UP", "DATABASE DOWN", "var(--rose)")
    + pills(250, [("p0", "FLASH SALE &middot; TRAFFIC 5&times;", AMBER)])
    + lcard("c0", 340, 90, "PODS", "v0", "10", "f0", MINT, "autoscaled by Kubernetes")
    + lcard("c1", 340, 555, "RESPONSE TIME", "v1", "120 ms", "f1", AMBER, "p95 latency")
    + metric("met", 680, "10&times; SLOWER", "MORE PODS &middot; WORSE LATENCY", ROSE, 120, cls="metric"),
    tl="  tl.set('#pl1,#pl2,#met',{opacity:1},0);\n"
    + POP("#p0", X("p0"), 14)
    + POP("#c0", X("c0"), 20) + FILL("#f0", 10, X("c0"))
    + COUNT("#v0", 10, 100, X("c0n"), 0.8) + FILL("#f0", 100, X("c0n"), 0.8)
    + POP("#c1", X("c1"), 20) + FILL("#f1", 10, X("c1"))
    + COUNT("#v1", 120, 1200, X("c1n"), 1.2, " ms") + FILL("#f1", 100, X("c1n"), 1.2)
    + TO("#v1", f"color:'{ROSE}',duration:0.4", X("red"))
    + TO("#f1", f"backgroundColor:'{ROSE}',duration:0.4", X("red"))
    + PULSE("#met", X("red"))
    + SHAKE("#c1", X("shake")))

# ── B1 · connection math: 100 x 20 = 2,000 vs max 300 ─────────────────
b = "b1_math"
BEATS[b] = dict(file="b1-math.html", body=title("CONNECTION", "MATH", "var(--amber)")
    + row2("r1", 260, 130, MINT, "10 PODS &times; 20 CONN", "pool size per pod", "200", "r1v", MINT, 30)
    + row2("r2", 410, 130, ROSE, "100 PODS &times; 20 CONN", "after autoscale", "2,000", "r2v", ROSE, 30)
    + f'    <div id="slot" class="node" style="position:absolute;top:570px;left:90px;width:900px;height:200px;opacity:0;">\n'
      f'      <div class="lbl">DB CONNECTIONS &middot; max_connections = 300</div>\n'
      f'      <div id="sv" style="font-size:56px;font-weight:800;color:{AMBER};">200</div>\n'
      f'      {bar("f0", AMBER, 24, "90%")}</div>\n'
    + metric("met", 830, "6.7&times; OVER", "2,000 CONNECTIONS &middot; 300 ALLOWED", ROSE, 130, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#slot", X("r1v"), 20) + FILL("#f0", 67, X("r1v"))
    + PULSE("#slot", X("pulse"))
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + COUNT("#sv", 200, 2000, X("r2v"), 1.0) + FILL("#f0", 100, X("r2v"), 1.0)
    + TO("#sv", f"color:'{ROSE}',duration:0.3", X("r2v"))
    + TO("#f0", f"backgroundColor:'{ROSE}',duration:0.3", X("r2v"))
    + FADE("#met", X("met"), 0.45) + SHAKE("#slot", X("met"))
    + PULSE("#met", X("metp")))

# ── B2 · memory per connection squeezes the buffer pool ───────────────
b = "b2_memory"
BEATS[b] = dict(file="b2-memory.html", body=title("BUFFER POOL", "SQUEEZED", "var(--rose)")
    + pills(250, [("p0", "POSTGRES &middot; 1 CONNECTION = 1 PROCESS", SLATE)])
    + f'    <div id="ram" class="node" style="position:absolute;top:330px;left:90px;width:900px;height:260px;opacity:0;">\n'
      f'      <div class="lbl">DATABASE RAM &middot; 32 GB</div>\n'
      f'      <div style="display:flex;width:90%;height:56px;margin-top:24px;border-radius:12px;overflow:hidden;background:#16212C;">'
      f'<div id="fa" style="width:6%;height:100%;background:{ROSE};"></div>'
      f'<div id="fb" style="width:94%;height:100%;background:{MINT};"></div></div>\n'
    + legend([("CONNECTION OVERHEAD", ROSE), ("BUFFER POOL &middot; DATA CACHE", MINT)])
    + '    </div>\n'
    + row2("r1", 630, 130, ROSE, "2,000 &times; ~10 MB", "memory per connection process", "~20 GB", "r1v", ROSE, 30)
    + row2("r2", 790, 130, MINT, "CACHE HIT RATIO", "reads served from RAM", "99%", "r2v", MINT, 30)
    + metric("met", 970, "RAM &rarr; DISK", "CACHE MISSES GO TO DISK", ROSE, 110, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + POP("#p0", X("p0"), 14)
    + POP("#ram", X("ram"), 20)
    + POP("#r1", X("grow"), 20)
    + FILL("#fa", 62, X("grow"), 1.2) + FILL("#fb", 38, X("grow"), 1.2)
    + FADE("#r1v", X("r1v"), 0.3)
    + PULSE("#ram", X("rampulse"))
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2"), 0.3)
    + COUNT("#r2v", 99, 80, X("hit"), 1.0, "%") + TO("#r2v", f"color:'{ROSE}',duration:0.4", X("hit"))
    + FADE("#met", X("met"), 0.45)
    + PULSE("#met", X("metp")))

# ── B3 · CPU time-slicing + row lock contention ───────────────────────
b = "b3_contention"
BEATS[b] = dict(file="b3-contention.html", body=title("CPU + LOCKS", "CONTENTION", "var(--rose)")
    + lcard("c0", 260, 90, "DB CPU &middot; 16 CORES", "v0", "35%", "f0", AMBER, "shared by every process")
    + lcard("c1", 260, 555, "PROCESSES", "v1", "200", "f1", SLATE, "waiting for 16 cores")
    + row2("r1", 560, 130, AMBER, "ROW LOCK &middot; stock_count", "one flash sale item, one row", "LOCKED", "r1v", ROSE, 30)
    + row2("r2", 720, 130, SLATE, "1 HOLDS THE LOCK", "hundreds wait behind it", "WAITING", "r2v", AMBER, 30)
    + metric("met", 900, "LOCK WAIT", "TRANSACTIONS QUEUED ON ONE ROW", ROSE, 120, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#c0", X("c0"), 20) + FILL("#f0", 35, X("c0"))
    + POP("#c1", X("c1"), 20)
    + COUNT("#v1", 200, 2000, X("cnt"), 0.9) + FILL("#f1", 100, X("cnt"), 0.9)
    + COUNT("#v0", 35, 100, X("cpu"), 0.9, "%") + FILL("#f0", 100, X("cpu"), 0.9)
    + TO("#v0", f"color:'{ROSE}',duration:0.4", X("red"))
    + TO("#f0", f"backgroundColor:'{ROSE}',duration:0.4", X("red"))
    + PULSE("#c0", X("cpup"))
    + POP("#pl2", X("pl2"))
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + FADE("#met", X("met"), 0.45)
    + PULSE("#met", X("metp")))

# ── B4 · naive fix: max_connections 5000 -> OOM ───────────────────────
b = "b4_trap"
BEATS[b] = dict(file="b4-trap.html", body=title("NAIVE FIX", "RAISE THE LIMIT", "var(--amber)")
    + codebox("cd", 260, "max_connections = 300 &rarr; 5000", AMBER)
    + row2("r1", 390, 120, SLATE, "CPU CORES", "still 16", "+0", "r1v", ROSE, 30)
    + row2("r2", 530, 120, SLATE, "RAM", "same memory", "+0", "r2v", ROSE, 30)
    + row2("r3", 670, 120, SLATE, "DISK SPEED", "same IOPS", "+0", "r3v", ROSE, 30)
    + pills(830, [("p1", "300 &middot; REJECTS EXTRA", SLATE), ("p2", "5000 &middot; ACCEPTS ALL", ROSE)])
    + metric("met", 930, "OOM KILLED", "OS KILLS THE DATABASE &middot; EVERY USER HIT", ROSE, 120, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + POP("#cd", X("cd"), 16)
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1"), 0.3)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2"), 0.3)
    + POP("#r3", X("r3"), 20) + FADE("#r3v", X("r3"), 0.3)
    + POP("#p1", X("p1"), 14)
    + POP("#p2", X("p2"), 14)
    + FADE("#met", X("met"), 0.45)
    + PULSE("#met", X("metp"))
    + SHAKE("#met", X("shake")))

# ── B5 · bottleneck shifting + autoscaling death spiral ───────────────
b = "b5_shift"
BEATS[b] = dict(file="b5-shift.html", body=title("BOTTLENECK", "SHIFTING", "var(--amber)")
    + svg(path("pa", "M90 320 L560 320 L560 480 L90 480 Z", MINT, 5),
          path("pb", "M560 375 L990 375 L990 425 L560 425 Z", ROSE, 5))
    + f'    <span id="p0" class="pill" style="position:absolute;top:300px;left:640px;opacity:0;color:{ROSE};border-color:{ROSE};">JAMS HERE</span>\n'
    + f'    <div id="la" class="rs" style="position:absolute;top:500px;left:90px;width:470px;margin:0;text-align:center;opacity:0;color:{MINT};">APP LAYER &middot; WIDENED</div>\n'
    + f'    <div id="lb" class="rs" style="position:absolute;top:440px;left:560px;width:430px;margin:0;text-align:center;opacity:0;color:{ROSE};">DATABASE &middot; NARROW</div>\n'
    + lines_card("lc", 600, 90, 900, 420, "AUTOSCALING FEEDBACK LOOP", "DEATH SPIRAL", ROSE,
                 [("l1", "1 &middot; LATENCY UP &rarr; MORE PODS", AMBER),
                  ("l2", "2 &middot; EACH POD: +20 DB CONNECTIONS", AMBER),
                  ("l3", "3 &middot; DATABASE SLOWS DOWN", ROSE),
                  ("l4", "4 &middot; REPEAT UNTIL IT FALLS OVER", ROSE)]),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + DRAW("#pa", X("app"), 0.8) + FADE("#la", X("la"), 0.3)
    + DRAW("#pb", X("db"), 0.8) + FADE("#lb", X("lb"), 0.3)
    + POP("#p0", X("p0"), 14)
    + POP("#lc", X("lc"), 20)
    + FADE("#l1", X("l1"), 0.3) + FADE("#l2", X("l2"), 0.3)
    + FADE("#l3", X("l3"), 0.3) + FADE("#l4", X("l4"), 0.3)
    + SHAKE("#lc", X("shake")))

# ── B6 · protect the database + teaser Session 17 ─────────────────────
b = "b6_cliff"
BEATS[b] = dict(file="b6-cliff.html", body=title("PROTECT", "THE DATABASE", "var(--mint)")
    + row2("r1", 260, 130, ROSE, "2,000 CONNECTIONS", "all want the database at once", "STORM", "r1v", ROSE, 30)
    + row2("r2", 420, 130, MINT, "GATEKEEPER", "lets 100 in at a time", "100", "r2v", MINT, 30)
    + metric("q", 620, "SLOWER OR FASTER?", "1,900 WAIT AT THE DOOR", AMBER)
    + metric("cta", 860, "NEXT &middot; SESSION 17", "THE DATABASE GATEKEEPER", MINT),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + FADE("#q", X("q"), 0.45)
    + PULSE("#q", X("qp"))
    + FADE("#cta", X("cta"), 0.5)
    + PULSE("#cta", X("ctap")))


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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 16 — PODS UP, DATABASE DOWN")
    p = p.replace(">SESSION 01<", ">SESSION 16<").replace("SESSION 01", "SESSION 16")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-16-en"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-16-en']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 16 · VO-EN · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-16-{t["id"]}"\n'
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
