"""Build SESI 21 (VO-EN) HyperFrames compositions.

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
ORDER = ["b0_hook", "b1_cqrs", "b2_proj", "b3_matview", "b4_lag", "b5_when", "b6_cliff"]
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
<template data-composition-id="sup-sesi-21-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-21-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-21-@ID@']=tl;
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


def shard4(prefix, top, vals, colors, subs, hidden=()):
    """Four narrow shard boxes (ids <prefix>0..3, values <prefix>v0..3)."""
    out = ""
    for k in range(4):
        vo = "opacity:0;" if k in hidden else ""
        out += (f'    <div id="{prefix}{k}" class="node" style="position:absolute;top:{top}px;left:{90 + k * 228}px;width:205px;'
                f'height:180px;opacity:0;padding:16px;display:flex;flex-direction:column;align-items:center;justify-content:center;'
                f'box-sizing:border-box;border-color:{colors[k]};"><div class="lbl">SHARD {k}</div>'
                f'<div id="{prefix}v{k}" style="font-size:38px;font-weight:800;color:{colors[k]};{vo}">{vals[k]}</div>'
                f'<div class="rs" style="text-align:center;">{subs[k]}</div></div>\n')
    return out


# ── Sesi 21 anchors: the spoken word each cue lands on (Whisper tokens) ──
AN = {
    "id": {
        "b0_hook": dict(r1="john", r1v="8", met="450", p0="cepat", p1="lambat"),
        "b1_cqrs": dict(pl2="cqrs", cd=("command", 1), r1=("command", 2), r1v="transfer",
                        r2=("query", 2), r2v=("baca", 1), c0=("write", 1), c1=("read", 1), p0="tampil"),
        "b2_proj": dict(pl2="projection", n0=("write", 1), ar1="ngirim", n1=("event", 1), ar2="projektor",
                        n2="ngambil", cd=("dokumen", 1), r1="kerit", r1v="elastik", p0="450", met="jadi"),
        "b3_matview": dict(pl2="materialized", r1=("database", 1), r1v="postgres", r2="hasil", r2v="tabel",
                           cd=("refresh", 2), p1="block", p2="tiap", met="telat"),
        "b4_lag": dict(pl2="consistency", r1=("read", 1), r1v="lag", cd="500", c0=("bayar", 1), c1="belum",
                       r2="gagal", r2v=("bayar", 2), cd2="sesaat", p0=("read", 2)),
        "b5_when": dict(pl2="simpan", r1="ngurus", r1v=("2", 1), r2=("projector", 1), cd="matiin",
                        c0=("3", 1), c1="900", r3="4000", r3v="15"),
        "b6_cliff": dict(pl2=("selesai", 1), p0="connection", p1="rate", p2="catch", p3="sharding", p4="jalur",
                         r1="satu", r1v="11", cta="sesi", ctap="layanan"),
    },
    "en": {
        "b0_hook": dict(r1="john", r1v="eight", met="450", p0="fastest", p1="slowest"),
        "b1_cqrs": dict(pl2="cqrs", cd=("command", 1), r1=("command", 2), r1v="transfer",
                        r2=("query", 2), r2v="reads", c0=("write", 1), c1=("read", 2), p0="show"),
        "b2_proj": dict(pl2="projection", n0="right", ar1="sends", n1=("event", 1), ar2="projector",
                        n2="picks", cd="json", r1=("read", 1), r1v="alasistart", p0="450", met="becomes"),
        "b3_matview": dict(pl2="materialized", r1="database", r1v="postgres", r2="result", r2v="table",
                           cd="refresh", p1="blocked", p2="every", met="up"),
        "b4_lag": dict(pl2="consistency", r1=("read", 1), r1v="behind", cd="500", c0="pays", c1="isnt",
                       r2="failed", r2v=("pay", 2), cd2="right", p0=("read", 2)),
        "b5_when": dict(pl2="simple", r1="run", r1v="two", r2=("projector", 1), cd="kill",
                        c0=("3", 1), c1="900", r3=("4", 1), r3v="15"),
        "b6_cliff": dict(pl2="done", p0="connection", p1=("read", 1), p2="cache", p3="sharding", p4="separate",
                         r1=("one", 1), r1v="11", cta="session", ctap="services"),
    },
}


def X(key):
    """Cue time for anchor `key` of the current beat `b` in the current VO language."""
    v = AN[LANG][b][key]
    return at(b, *((v,) if isinstance(v, str) else v))


# ── B0 · hook: 1 ms to write, 450 ms to read (8 joins) ────────────────
b = "b0_hook"
BEATS[b] = dict(file="b0-hook.html", body=title("FAST WRITE", "SLOW READ", "var(--rose)")
    + row2("r0", 260, 130, MINT, "SAVE ONE TRANSACTION", "a single write", "1 ms", "r0v", MINT, 30)
    + row2("r1", 410, 130, AMBER, "JOHN OPENS HISTORY", "the database joins 8 tables", "8 JOINS", "r1v", ROSE, 30)
    + metric("met", 610, "450 ms", "TO SHOW THE HISTORY PAGE", ROSE, 110, cls="metric")
    + pills(880, [("p0", "BEST SHAPE TO WRITE", MINT), ("p1", "WORST SHAPE TO READ", ROSE)]),
    tl="  tl.set('#pl1,#pl2,#r0,#r0v',{opacity:1},0);\n"
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + FADE("#met", X("met"), 0.45) + SHAKE("#r1", X("met"))
    + POP("#p0", X("p0"), 14) + POP("#p1", X("p1"), 14))

# ── B1 · CQRS: command vs query, write model vs read model ────────────
b = "b1_cqrs"
BEATS[b] = dict(file="b1-cqrs.html", body=title("CQRS", "SPLIT THE PATHS", "var(--mint)")
    + codebox("cd", 260, "COMMAND QUERY RESPONSIBILITY SEGREGATION", SLATE)
    + row2("r1", 400, 130, AMBER, "COMMAND", "changes data, e.g. a money transfer", "WRITE", "r1v", AMBER, 30)
    + row2("r2", 550, 130, SLATE, "QUERY", "only reads, changes nothing", "READ", "r2v", SLATE, 30)
    + card("c0", 720, 90, 435, 250, "WRITE MODEL", "TABLES", "normalized, no duplicates", MINT)
    + card("c1", 720, 555, 435, 250, "READ MODEL", "DOCUMENT", "ready to show, no joins", MINT)
    + pills(1020, [("p0", "0 JOINS PER READ", MINT)]),
    tl=POP("#pl1", 0.1) + POP("#pl2", X("pl2"))
    + POP("#cd", X("cd"), 16)
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + POP("#c0", X("c0"), 20) + POP("#c1", X("c1"), 20)
    + POP("#p0", X("p0"), 14))

# ── B2 · projection: write -> bus -> projector -> read model; 450 -> 3 ms ──
b = "b2_proj"
BEATS[b] = dict(file="b2-proj.html", body=title("WRITE &rarr; READ", "PROJECTION", "var(--mint)")
    + flow3(["WRITE", "BUS", "PROJECTOR"], ["saves the transaction", "carries the event", "builds the read doc"],
            [SLATE, AMBER, MINT])
    + codebox("cd", 520, "1 JSON DOCUMENT PER HISTORY PAGE", MINT)
    + row2("r1", 650, 130, MINT, "READ MODEL", "e.g. Elasticsearch", "1 DOC", "r1v", MINT, 30)
    + pills(830, [("p0", "WAS 450 ms", ROSE)])
    + metric("met", 920, "3 ms", "HISTORY PAGE READS ONE DOCUMENT", MINT, 110, cls="metric"),
    tl=POP("#pl1", 0.1) + POP("#pl2", X("pl2"))
    + POP("#n0", X("n0"), 16) + DRAW("#ar1", X("ar1"), 0.5)
    + POP("#n1", X("n1"), 16) + DRAW("#ar2", X("ar2"), 0.5)
    + POP("#n2", X("n2"), 16)
    + POP("#cd", X("cd"), 16)
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#p0", X("p0"), 14)
    + FADE("#met", X("met"), 0.45))

# ── B3 · materialized view: no second DB, refresh concurrently, 5 min stale ──
b = "b3_matview"
BEATS[b] = dict(file="b3-matview.html", body=title("MATERIALIZED", "VIEW", "var(--amber)")
    + row2("r1", 260, 130, SLATE, "NO SECOND DATABASE", "the simplest form of the split", "POSTGRES", "r1v", MINT, 30)
    + row2("r2", 410, 130, MINT, "HEAVY QUERY, SAVED", "stored as a real table", "TABLE", "r2v", MINT, 30)
    + codebox("cd", 580, "REFRESH MATERIALIZED VIEW CONCURRENTLY", MINT)
    + pills(710, [("p1", "READS NOT BLOCKED", MINT), ("p2", "REFRESH EVERY 5 MIN", AMBER)])
    + metric("met", 820, "5 MIN LATE", "WORST CASE: DATA SHOWN IS UP TO 5 MIN OLD", ROSE, 100, cls="metric"),
    tl=POP("#pl1", 0.1) + POP("#pl2", X("pl2"))
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + POP("#cd", X("cd"), 16)
    + POP("#p1", X("p1"), 14) + POP("#p2", X("p2"), 14)
    + FADE("#met", X("met"), 0.45) + SHAKE("#cd", X("met")))

# ── B4 · eventual consistency: 500 ms lag, John pays twice, read-your-own-writes ──
b = "b4_lag"
BEATS[b] = dict(file="b4-lag.html", body=title("EVENTUAL", "CONSISTENCY", "var(--rose)")
    + row2("r1", 260, 130, SLATE, "READ MODEL", "always a little behind the write model", "LAGS", "r1v", AMBER, 30)
    + codebox("cd", 410, "PROJECTION LAG = 500 ms", AMBER)
    + card("c0", 540, 90, 435, 220, "WRITE MODEL", "PAID", "John just paid", MINT)
    + card("c1", 540, 555, 435, 220, "READ MODEL", "MISSING", "history not updated yet", ROSE)
    + row2("r2", 800, 130, ROSE, "JOHN PAYS AGAIN", "he thinks the first payment failed", "&times;2", "r2v", ROSE, 30)
    + codebox("cd2", 960, "RIGHT AFTER A WRITE &rarr; READ THE WRITE MODEL", MINT)
    + pills(1090, [("p0", "READ YOUR OWN WRITES", MINT)]),
    tl=POP("#pl1", 0.1) + POP("#pl2", X("pl2"))
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#cd", X("cd"), 16)
    + POP("#c0", X("c0"), 20) + POP("#c1", X("c1"), 20)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3) + SHAKE("#r2", X("r2v"))
    + POP("#cd2", X("cd2"), 16)
    + POP("#p0", X("p0"), 14))

# ── B5 · cost: 2 DBs + crash-safe projector; perf test 900K backlog -> 15 min ──
b = "b5_when"
BEATS[b] = dict(file="b5-when.html", body=title("NOT FOR", "SIMPLE CRUD", "var(--rose)")
    + row2("r1", 260, 130, SLATE, "2 DATABASES", "the team runs both", "&times;2", "r1v", AMBER, 30)
    + row2("r2", 410, 130, AMBER, "PROJECTOR", "must survive crashes and duplicate events", "", "", AMBER, 30)
    + codebox("cd", 580, "PERF TEST: KILL THE PROJECTOR FOR 5 MIN", AMBER)
    + card("c0", 710, 90, 435, 220, "NEW WRITES", "3,000/s", "keep coming in", SLATE)
    + card("c1", 710, 555, 435, 220, "BACKLOG", "0K", "events piled up", ROSE, vid="v1")
    + row2("r3", 970, 130, MINT, "CATCH-UP TIME", "4,000/s &minus; 3,000/s new = 1,000/s net", "15 MIN", "r3v", ROSE, 30),
    tl=POP("#pl1", 0.1) + POP("#pl2", X("pl2"))
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#r2", X("r2"), 20)
    + POP("#cd", X("cd"), 16)
    + POP("#c0", X("c0"), 20)
    + POP("#c1", X("c1"), 20) + COUNT("#v1", 0, 900, X("c1"), 0.9, "K")
    + POP("#r3", X("r3"), 20) + FADE("#r3v", X("r3v"), 0.3))

# ── B6 · Level 2 recap; teaser Session 22 (when services get split) ───
b = "b6_cliff"
BEATS[b] = dict(file="b6-cliff.html", body=title("LEVEL 2", "COMPLETE", "var(--mint)")
    + pills(270, [("p0", "CONNECTION POOL", SLATE), ("p1", "READ REPLICA", SLATE), ("p2", "CACHE", SLATE)])
    + pills(360, [("p3", "SHARDING", SLATE), ("p4", "SPLIT READ PATH", MINT)])
    + row2("r1", 470, 130, ROSE, "1 TEAM CAN'T SHIP", "waiting on 11 other teams", "BLOCKED", "r1v", ROSE, 30)
    + metric("cta", 680, "NEXT &middot; SESSION 22", "WHEN SERVICES<br>GET SPLIT", MINT),
    tl=POP("#pl1", 0.1) + POP("#pl2", X("pl2"))
    + "".join(POP(f"#p{k}", X(f"p{k}"), 14) for k in range(5))
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3) + SHAKE("#r1", X("r1v"))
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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 21 — SPLITTING THE READ AND WRITE PATHS")
    p = p.replace(">SESSION 01<", ">SESSION 21<").replace("SESSION 01", "SESSION 21")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-21-id"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-21-id']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 21 · VO-EN · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-21-{t["id"]}"\n'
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
