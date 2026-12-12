"""Build SESI 20 (VO-EN) HyperFrames compositions.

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
ORDER = ["b0_hook", "b1_key", "b2_hot", "b3_scatter", "b4_saga", "b5_dsql", "b6_cliff"]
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
<template data-composition-id="sup-sesi-20-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-20-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-20-@ID@']=tl;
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


# ── Sesi 20 anchors: the spoken word each cue lands on (Whisper tokens) ──
AN = {
    "id": {
        "b0_hook": dict(r1="read", r1v="nolong", r2="gede", r2v="mentok", met="dibagi", p0="sharding"),
        "b1_key": dict(r1="tabel", r1v="partitioning", r2="potongannya", r2v="sharding", pl2="key",
                       cd="misalnya", p="nomor", cd2="ditambah", met="80"),
        "b2_hot": dict(r1="negara", r1v=("85", 1), c0=("amerika", 2), c0n=("85", 2), c1="lain", c1n="5%",
                       met=("ini", 1), pl2="hot", r2="tanggal", r2v="numpuk"),
        "b3_scatter": dict(r1=("query", 1), r1v=("satu", 1), r2="tanpa", r2v="dikirim", pl2="scatter",
                           s=("3", 1), s3="keempat", s3v=("120", 1), met="totalnya"),
        "b4_saga": dict(pl2="ribet", c0=("jon", 1), c1=("mic", 1), r1="pace", r1v="gemboknya",
                        r2="koordinatornya", r2v="kunci", p0="saga", cd="kurangi", r3="gagal", r3v="balikin"),
        "b5_dsql": dict(pl2="sarding", p0="cockroachdb", p1="tdb", r1="dipotong", r2="disalin", r2v="rap",
                        r3="dipecah", r3v="otomatis", cd="ngetest", c0=("rata", 1), c1=("sard", 2), c1n="sibuk"),
        "b6_cliff": dict(r1="datanya", r1v="server", pl2="tapi", r2="nyimpen", r2v="transaksi",
                         r3="nampilin", r3v="riwayatnya", cta="sesi", ctap="memisahkan"),
    },
    "en": {
        "b0_hook": dict(r1="read", r1v="dont", r2="biggest", r2v="maxes", met="split", p0="sharding"),
        "b1_key": dict(r1="table", r1v="partitioning", r2=("pieces", 2), r2v="sharding", pl2="key",
                       cd="example", p="number", cd2="add", met="80"),
        "b2_hot": dict(r1="country", r1v=("85", 1), c0=("us", 2), c0n=("85", 2), c1="other", c1n=("5", 1),
                       met=("thats", 1), pl2="hot", r2="date", r2v="piles"),
        "b3_scatter": dict(r1=("query", 1), r1v=("one", 1), r2="without", r2v=("goes", 2), pl2="scatter",
                           s=("three", 1), s3="fort", s3v=("120", 1), met="whole"),
        "b4_saga": dict(pl2="harder", c0="johns", c1="mikes", r1="phase", r1v="locks",
                        r2="coordinator", r2v="locked", p0="saga", cd="subtract", r3="fails", r3v="gives"),
        "b5_dsql": dict(pl2="sharding", p0="cockroachdb", p1="tidb", r1="cut", r2="copy", r2v="raft",
                        r3="split", r3v="automatically", cd="performance", c0="average", c1=("shard", 2), c1n="busier"),
        "b6_cliff": dict(r1="data", r1v="servers", pl2="but", r2="storing", r2v="transactions",
                         r3="showing", r3v="history", cta="session", ctap="separating"),
    },
}


def X(key):
    """Cue time for anchor `key` of the current beat `b` in the current VO language."""
    v = AN[LANG][b][key]
    return at(b, *((v,) if isinstance(v, str) else v))


# ── B0 · hook: one primary takes every write, replicas don't help ─────
b = "b0_hook"
BEATS[b] = dict(file="b0-hook.html", body=title("ONE SERVER", "MAXED OUT", "var(--rose)")
    + row2("r0", 260, 130, ROSE, "50 TB OF TRANSACTIONS", "every write queues on one server", "1 PRIMARY", "r0v", ROSE, 30)
    + row2("r1", 410, 130, SLATE, "READ REPLICAS", "writes still all go to primary", "NO HELP", "r1v", ROSE, 30)
    + row2("r2", 560, 130, AMBER, "BIGGEST SERVER", "already at its limit", "MAXED", "r2v", ROSE, 30)
    + metric("met", 760, "SPLIT THE DATA", "ACROSS SEVERAL SERVERS", MINT, 100, cls="metric")
    + pills(1000, [("p0", "SHARDING", MINT)]),
    tl="  tl.set('#pl1,#pl2,#r0,#r0v',{opacity:1},0);\n"
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3) + SHAKE("#r2", X("r2v"))
    + FADE("#met", X("met"), 0.45)
    + POP("#p0", X("p0"), 14))

# ── B1 · partitioning vs sharding, shard key hash % 4, resharding moves 80% ──
b = "b1_key"
_p = X("p")
BEATS[b] = dict(file="b1-key.html", body=title("SHARD", "KEY", "var(--mint)")
    + row2("r1", 260, 130, SLATE, "PARTITIONING", "table split, still one server", "1 SERVER", "r1v", SLATE, 30)
    + row2("r2", 410, 130, MINT, "SHARDING", "pieces spread over many servers", "N SERVERS", "r2v", MINT, 30)
    + codebox("cd", 580, "shard = hash(user_id) % 4", MINT)
    + pills(710, [("p0", "SHARD 0", SLATE), ("p1", "SHARD 1", SLATE), ("p2", "SHARD 2", SLATE), ("p3", "SHARD 3", SLATE)])
    + codebox("cd2", 800, "+1 server &rarr; hash(user_id) % 5", AMBER)
    + metric("met", 940, "80%", "OF THE DATA CHANGES SHARD", ROSE, 110, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + POP("#pl2", X("pl2"))
    + POP("#cd", X("cd"), 16)
    + "".join(POP(f"#p{k}", round(_p + k * 0.12, 2), 14) for k in range(4))
    + POP("#cd2", X("cd2"), 16)
    + FADE("#met", X("met"), 0.45) + SHAKE("#cd2", X("met")))

# ── B2 · wrong shard key: country -> 85% on one shard; date -> today on one shard ──
b = "b2_hot"
BEATS[b] = dict(file="b2-hot.html", body=title("HOT", "SHARD", "var(--rose)")
    + row2("r1", 260, 130, AMBER, "SHARD KEY = COUNTRY", "85% of users are in the US", "85%", "r1v", AMBER, 30)
    + lcard("c0", 410, 90, "SHARD US", "v0", "0%", "f0", ROSE, "carries the load")
    + lcard("c1", 410, 555, "EACH OTHER SHARD", "v1", "0%", "f1", MINT, "almost idle")
    + metric("met", 700, "17&times; THE LOAD", "HOT SHARD vs EACH OTHER SHARD", ROSE, 100, cls="metric")
    + row2("r2", 960, 130, ROSE, "SHARD KEY = DATE", "today's writes pile on one shard", "1 SHARD", "r2v", ROSE, 30),
    tl=POP("#pl1", 0.1)
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#c0", X("c0"), 20)
    + COUNT("#v0", 0, 85, X("c0n"), 0.9, "%") + FILL("#f0", 85, X("c0n"), 0.9)
    + POP("#c1", X("c1"), 20)
    + COUNT("#v1", 0, 5, X("c1n"), 0.6, "%") + FILL("#f1", 5, X("c1n"), 0.6)
    + FADE("#met", X("met"), 0.45) + SHAKE("#c0", X("met"))
    + POP("#pl2", X("pl2"))
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3))

# ── B3 · scatter-gather waits for the slowest shard: 5,5,5,120 -> 120 ms ──
b = "b3_scatter"
_s = X("s")
BEATS[b] = dict(file="b3-scatter.html", body=title("SCATTER", "GATHER", "var(--amber)")
    + row2("r1", 260, 130, MINT, "WITH SHARD KEY", "query goes straight to one shard", "1 SHARD", "r1v", MINT, 30)
    + row2("r2", 410, 130, ROSE, "WITHOUT SHARD KEY", "all pending orders &rarr; every shard", "ALL 4", "r2v", ROSE, 30)
    + shard4("s", 580, ["5 ms", "5 ms", "5 ms", "120 ms"], [MINT, MINT, MINT, ROSE], ["done", "done", "done", "busy"], (3,))
    + metric("met", 820, "120 ms", "THE QUERY WAITS FOR THE SLOWEST SHARD", ROSE, 110, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + POP("#pl2", X("pl2"))
    + "".join(POP(f"#s{k}", round(_s + k * 0.12, 2), 16) for k in range(3))
    + POP("#s3", X("s3"), 16)
    + FADE("#sv3", X("s3v"), 0.3) + SHAKE("#s3", X("s3v"))
    + FADE("#met", X("met"), 0.45))

# ── B4 · cross-shard transfer: 2PC locks vs saga with compensation ────
b = "b4_saga"
BEATS[b] = dict(file="b4-saga.html", body=title("CROSS-SHARD", "TRANSFER", "var(--amber)")
    + card("c0", 260, 90, 435, 220, "SHARD 1", "JOHN", "sends the money", SLATE)
    + card("c1", 260, 555, 435, 220, "SHARD 3", "MIKE", "receives it", SLATE)
    + row2("r1", 500, 130, ROSE, "TWO-PHASE COMMIT", "both commit together, locks held", "LOCKED", "r1v", ROSE, 30)
    + row2("r2", 650, 130, ROSE, "COORDINATOR DIES", "data locked until it recovers", "STUCK", "r2v", ROSE, 30)
    + pills(810, [("p0", "SAGA PATTERN", MINT)])
    + codebox("cd", 890, "1 &middot; DEBIT JOHN &rarr; 2 &middot; CREDIT MIKE", MINT)
    + row2("r3", 1010, 130, AMBER, "STEP 2 FAILS?", "compensating transaction", "REFUND JOHN", "r3v", AMBER, 30),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + POP("#c0", X("c0"), 20) + POP("#c1", X("c1"), 20)
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3) + SHAKE("#r2", X("r2v"))
    + POP("#p0", X("p0"), 14)
    + POP("#cd", X("cd"), 16)
    + POP("#r3", X("r3"), 20) + FADE("#r3v", X("r3v"), 0.3))

# ── B5 · distributed SQL shards itself; tester: watch per-shard load ──
b = "b5_dsql"
BEATS[b] = dict(file="b5-dsql.html", body=title("AUTO", "SHARDING", "var(--mint)")
    + pills(260, [("p0", "COCKROACHDB", SLATE), ("p1", "TIDB", SLATE)])
    + row2("r1", 340, 130, SLATE, "CUT INTO RANGES", "small pieces of data", "", "", MINT, 30)
    + row2("r2", 490, 130, MINT, "3 COPIES &middot; RAFT", "each range copied to 3 nodes", "&times;3", "r2v", MINT, 30)
    + row2("r3", 640, 130, MINT, "AUTO SPLIT &amp; MOVE", "no shard routing in the app", "AUTO", "r3v", MINT, 30)
    + codebox("cd", 800, "PERF TEST: WATCH LOAD PER SHARD", AMBER)
    + lcard("c0", 920, 90, "CLUSTER AVERAGE", "v0", "0%", "f0", MINT, "looks fine")
    + lcard("c1", 920, 555, "ONE SHARD", "v1", "0%", "f1", ROSE, "hot shard"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + POP("#p0", X("p0"), 14) + POP("#p1", X("p1"), 14)
    + POP("#r1", X("r1"), 20)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + POP("#r3", X("r3"), 20) + FADE("#r3v", X("r3v"), 0.3)
    + POP("#cd", X("cd"), 16)
    + POP("#c0", X("c0"), 20) + COUNT("#v0", 0, 30, X("c0"), 0.8, "%") + FILL("#f0", 30, X("c0"), 0.8)
    + POP("#c1", X("c1"), 20)
    + COUNT("#v1", 0, 95, X("c1n"), 0.9, "%") + FILL("#f1", 95, X("c1n"), 0.9) + SHAKE("#c1", X("c1n")))

# ── B6 · best shape to store is worst to show; teaser Session 21 (CQRS) ──
b = "b6_cliff"
BEATS[b] = dict(file="b6-cliff.html", body=title("STORE IT", "SHOW IT?", "var(--amber)")
    + row2("r1", 260, 130, MINT, "SHARDED", "data spread over many servers", "DONE", "r1v", MINT, 30)
    + row2("r2", 410, 130, MINT, "BEST FOR WRITES", "the shape that stores transactions", "FAST", "r2v", MINT, 30)
    + row2("r3", 560, 130, ROSE, "WORST FOR READS", "showing the transaction history", "SLOW", "r3v", ROSE, 30)
    + metric("cta", 760, "NEXT &middot; SESSION 21", "SPLITTING THE READ<br>AND WRITE PATHS", MINT),
    tl=POP("#pl1", 0.1)
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#pl2", X("pl2"))
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + POP("#r3", X("r3"), 20) + FADE("#r3v", X("r3v"), 0.3) + SHAKE("#r3", X("r3v"))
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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 20 — WHEN ONE DATABASE ISN'T ENOUGH")
    p = p.replace(">SESSION 01<", ">SESSION 20<").replace("SESSION 01", "SESSION 20")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-20-en"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-20-en']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 20 · VO-EN · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-20-{t["id"]}"\n'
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
