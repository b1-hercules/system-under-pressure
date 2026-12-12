"""Build SESI 19 (VO-ID) HyperFrames compositions.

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
ORDER = ["b0_hook", "b1_aside", "b2_ratio", "b3_stampede", "b4_hotkey", "b5_cold", "b6_cliff"]
LANG = "id"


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
<template data-composition-id="sup-sesi-19-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-19-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-19-@ID@']=tl;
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


# ── Sesi 19 anchors: the spoken word each cue lands on, per VO language ──
AN = {
    "id": {
        "b0_hook": dict(r1="ngerjain", r1v=("10", 2), r2="padahal", r2v="memory", met="cache", p0=("kali", 2)),
        "b1_aside": dict(pl2="aside", r1="ngecek", r1v="dulu", r2="hit", r2v="bawah", r3="miss", r3v="50",
                         cd="disimpan", met="ttl"),
        "b2_ratio": dict(pl2="hitung", cd="anggap", c0="hit", f0="response", c1="turun", f1="hampir", met="20"),
        "b3_stampede": dict(pl2="stampede", r1="harga", r1v="60", r2="begitu", r2v="5000", c0="nanya",
                            met=("database", 1), c1="lock", c1p="sisanya"),
        "b4_hotkey": dict(pl2="hotkey", r1="viral", r1v="ratusan", r2="cluster", r2v="node", p0="perintah",
                          c0="sendirian", c0n="mentok", c1="lain", r3="solusinya", r3v="tiap"),
        "b5_cold": dict(pl2="dingin", r1="redis", r1v="baru", c0="heat", zero="nol", c1="nembus",
                        r2="warming", r2v="dibuka", met="pantau", metp="kebanjiran"),
        "b6_cliff": dict(r1="dilindungi", r1v="cache", pl2="tapi", q="kebanyakan", r2="tabelnya", r2v="sanggup",
                         cta="sesi", ctap="cukup"),
    },
    "en": {
        "b0_hook": dict(r1="runs", r1v=("10", 2), r2=("one", 2), r2v="memory", met="cache", p0="redis"),
        "b1_aside": dict(pl2="aside", r1="checks", r1v="first", r2="hit", r2v="under", r3="miss", r3v="50",
                         cd="stores", met="ttl"),
        "b2_ratio": dict(pl2="math", cd="say", c0="hit", f0="average", c1="drop", f1="almost", met="20"),
        "b3_stampede": dict(pl2="stampede", r1="flash", r1v="60", r2="moment", r2v="requests", c0="send",
                            met=("database", 1), c1="lock", c1p="rest"),
        "b4_hotkey": dict(pl2="hotkey", r1="product", r1v="hundreds", r2="cluster", r2v="exactly", p0="commands",
                          c0="alone", c0n="maxes", c1="other", r3="fix", r3v="each"),
        "b5_cold": dict(pl2="cold", r1="restores", r1v="new", c0="hit", zero="zero", c1="straight",
                        r2="warming", r2v="traffic", met="watch", metp="flooded"),
        "b6_cliff": dict(r1="protects", r1v=("database", 1), pl2="but", q="big", r2="billions", r2v="keep",
                         cta="session", ctap="enough"),
    },
}


def X(key):
    """Cue time for anchor `key` of the current beat `b` in the current VO language."""
    v = AN[LANG][b][key]
    return at(b, *((v,) if isinstance(v, str) else v))


# ── B0 · hook: 10,000 identical questions in one second ───────────────
b = "b0_hook"
BEATS[b] = dict(file="b0-hook.html", body=title("10,000 SAME", "QUESTIONS", "var(--amber)")
    + row2("r0", 260, 130, ROSE, "10,000 REQUESTS", "same product page, same second", "1 s", "r0v", ROSE, 30)
    + row2("r1", 410, 130, SLATE, "NO CACHE", "the database runs the same query", "10,000&times;", "r1v", ROSE, 30)
    + row2("r2", 560, 130, MINT, "WITH A CACHE", "ask once, keep the answer in memory", "1&times;", "r2v", MINT, 30)
    + metric("met", 760, "ASK ONCE", "ANSWER FROM RAM", MINT, 110, cls="metric")
    + pills(1000, [("p0", "REDIS &middot; BACK AS A CACHE", AMBER)]),
    tl="  tl.set('#pl1,#pl2,#r0,#r0v',{opacity:1},0);\n"
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3) + SHAKE("#r1", X("r1v"))
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + FADE("#met", X("met"), 0.45)
    + POP("#p0", X("p0"), 14))

# ── B1 · cache-aside: check Redis, hit < 1 ms, miss ~50 ms, store with TTL ──
b = "b1_aside"
BEATS[b] = dict(file="b1-aside.html", body=title("CACHE", "ASIDE", "var(--mint)")
    + row2("r1", 260, 130, SLATE, "1 &middot; CHECK REDIS", "GET product:42", "FIRST", "r1v", SLATE, 30)
    + row2("r2", 410, 130, MINT, "CACHE HIT", "answer straight from RAM", "&lt; 1 ms", "r2v", MINT, 30)
    + row2("r3", 560, 130, AMBER, "CACHE MISS", "only then ask the database", "~50 ms", "r3v", AMBER, 30)
    + codebox("cd", 720, "SET product:42 &lt;row&gt; EX 60", MINT)
    + metric("met", 860, "TTL", "HOW LONG THE ANSWER LIVES", AMBER, 110, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + POP("#r3", X("r3"), 20) + FADE("#r3v", X("r3v"), 0.3)
    + POP("#cd", X("cd"), 16)
    + FADE("#met", X("met"), 0.45))

# ── B2 · hit-ratio math: 99% -> 1.49 ms, 80% -> 10.8 ms, 20x DB load ──
b = "b2_ratio"
BEATS[b] = dict(file="b2-ratio.html", body=title("HIT RATIO", "MATH", "var(--amber)")
    + codebox("cd", 260, "avg = H &times; 1 ms + (1 &minus; H) &times; 50 ms", SLATE)
    + lcard("c0", 400, 90, "HIT RATIO 99%", "v0", "1.49 ms", "f0", MINT, "1% reach the DB")
    + lcard("c1", 400, 555, "HIT RATIO 80%", "v1", "10.8 ms", "f1", ROSE, "20% reach the DB")
    + metric("met", 720, "20&times; DB LOAD", "FROM 1% TO 20% OF REQUESTS", ROSE, 110, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + POP("#cd", X("cd"), 16)
    + POP("#c0", X("c0"), 20) + FILL("#f0", 99, X("f0"), 0.8)
    + POP("#c1", X("c1"), 20) + FILL("#f1", 80, X("f1"), 0.8)
    + FADE("#met", X("met"), 0.45) + SHAKE("#c1", X("met")))

# ── B3 · way 1: cache stampede when a hot key expires ─────────────────
b = "b3_stampede"
BEATS[b] = dict(file="b3-stampede.html", body=title("CACHE", "STAMPEDE", "var(--rose)")
    + row2("r1", 260, 130, AMBER, "FLASH SALE PRICE", "cached with a 60 s TTL", "TTL 60 s", "r1v", AMBER, 30)
    + row2("r2", 410, 130, ROSE, "TTL EXPIRES", "requests arrive together, all miss", "5,000 MISS", "r2v", ROSE, 30)
    + card("c0", 570, 90, 435, 220, "WITHOUT A LOCK", "5,000", "same query hits the DB", ROSE)
    + card("c1", 570, 555, 435, 220, "WITH A LOCK", "1", "query, the rest wait", MINT)
    + metric("met", 840, "THUNDERING HERD", "EVERY MISS HITS THE DATABASE", ROSE, 100, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + POP("#c0", X("c0"), 20)
    + FADE("#met", X("met"), 0.45) + SHAKE("#c0", X("met"))
    + POP("#c1", X("c1"), 20)
    + PULSE("#c1", X("c1p")))

# ── B4 · way 2: hot key pins one cluster node ─────────────────────────
b = "b4_hotkey"
BEATS[b] = dict(file="b4-hotkey.html", body=title("HOT", "KEY", "var(--rose)")
    + row2("r1", 260, 130, ROSE, "1 VIRAL PRODUCT", "read nonstop by everyone", "100k+/s", "r1v", ROSE, 30)
    + row2("r2", 410, 130, SLATE, "REDIS CLUSTER", "a key lives on exactly one node", "1 NODE", "r2v", AMBER, 30)
    + pills(570, [("p0", "ONE COMMAND AT A TIME", SLATE)])
    + lcard("c0", 650, 90, "NODE WITH THE KEY", "v0", "0%", "f0", ROSE, "CPU maxed out")
    + lcard("c1", 650, 555, "OTHER NODES", "v1", "0%", "f1", MINT, "sitting idle")
    + row2("r3", 930, 130, MINT, "FIX &middot; LOCAL CACHE", "a few seconds, in each pod", "LOCAL", "r3v", MINT, 30),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + POP("#p0", X("p0"), 14)
    + POP("#c0", X("c0"), 20)
    + COUNT("#v0", 0, 100, X("c0n"), 0.9, "%") + FILL("#f0", 100, X("c0n"), 0.9) + SHAKE("#c0", X("c0n"))
    + POP("#c1", X("c1"), 20)
    + COUNT("#v1", 0, 20, X("c1"), 0.6, "%") + FILL("#f1", 20, X("c1"), 0.6)
    + POP("#r3", X("r3"), 20) + FADE("#r3v", X("r3v"), 0.3))

# ── B5 · way 3: cold cache after restart, cache warming, watch hit ratio ──
b = "b5_cold"
BEATS[b] = dict(file="b5-cold.html", body=title("COLD", "CACHE", "var(--amber)")
    + row2("r1", 260, 130, SLATE, "REDIS RESTART", "nothing saved to disk, or a new cluster", "EMPTY", "r1v", ROSE, 30)
    + lcard("c0", 410, 90, "HIT RATIO", "v0", "99%", "f0", ROSE, "drops to zero")
    + lcard("c1", 410, 555, "DATABASE LOAD", "v1", "0%", "f1", ROSE, "every request hits it")
    + row2("r2", 700, 130, MINT, "FIX &middot; CACHE WARMING", "load the most requested data", "FIRST", "r2v", MINT, 30)
    + metric("met", 880, "WATCH HIT RATIO", "SUDDEN DROP = DATABASE FLOODED", AMBER, 88, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#c0", X("c0"), 20) + FILL("#f0", 99, X("c0"), 0.3)
    + COUNT("#v0", 99, 0, X("zero"), 0.9, "%") + FILL("#f0", 0, X("zero"), 0.9)
    + POP("#c1", X("c1"), 20)
    + COUNT("#v1", 0, 100, X("c1"), 0.9, "%") + FILL("#f1", 100, X("c1"), 0.9) + SHAKE("#c1", X("c1"))
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + FADE("#met", X("met"), 0.45)
    + PULSE("#met", X("metp")))

# ── B6 · cache protects the DB; teaser Session 20 (sharding) ──────────
b = "b6_cliff"
BEATS[b] = dict(file="b6-cliff.html", body=title("TOO MUCH", "DATA", "var(--amber)")
    + row2("r1", 260, 130, MINT, "CACHE", "the database is protected", "SHIELDED", "r1v", MINT, 30)
    + metric("q", 430, "1 DATABASE?", "DATA TOO BIG FOR ONE SERVER", AMBER, 100, cls="metric")
    + row2("r2", 650, 130, ROSE, "ONE SERVER", "billions of rows", "TOO BIG", "r2v", ROSE, 30)
    + metric("cta", 860, "NEXT &middot; SESSION 20", "WHEN ONE DATABASE<br>ISN'T ENOUGH", MINT),
    tl=POP("#pl1", 0.1)
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#pl2", X("pl2"))
    + FADE("#q", X("q"), 0.45)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 19 — HOLDING QUESTIONS BACK")
    p = p.replace(">SESSION 01<", ">SESSION 19<").replace("SESSION 01", "SESSION 19")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-19-id"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-19-id']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 19 · VO-ID · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-19-{t["id"]}"\n'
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
