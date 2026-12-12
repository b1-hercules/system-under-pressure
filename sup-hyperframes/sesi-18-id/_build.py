"""Build SESI 18 (VO-ID) HyperFrames compositions.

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
ORDER = ["b0_hook", "b1_replica", "b2_lag", "b3_ryow", "b4_sticky", "b5_sync", "b6_cliff"]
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
<template data-composition-id="sup-sesi-18-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-18-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-18-@ID@']=tl;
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


# ── Sesi 18 anchors: the spoken word each cue lands on, per VO language ──
AN = {
    "id": {
        "b0_hook": dict(fill95="95", met=("95", 1, 0.5), p0="saldo", p1="katalog", p2="status", w5="5%",
                        r1="server", q="kenapa", qp="nulis"),
        "b1_replica": dict(pl2="pisahin", c0="primary", ar="dikirim", r0="replica", r1=("replica", 1, 0.25),
                           r2=("replica", 1, 0.5), met="dibagi", pin=("primary", 2)),
        "b2_lag": dict(pl2="harganya", r1="pengirimannya", r1v="cepat", r2=("replica", 2), r2v="ketinggalan",
                       r3="biasanya", r3v="puluhan", r4="dihajar", r4v="belasan", met="replication"),
        "b3_ryow": dict(pl2="jebakannya", r1="ganti", r1v="sukses", r2="refresh", r2v="ketinggalan", r3="muncul",
                        r3v="lama", r4="upload", r4v="5", pill="read", met="hilang"),
        "b4_sticky": dict(pl2="primary", r1=("user", 1), r1v=("primary", 2), cd="rails", r2="presisi",
                          cd2=("posisi", 1), r2v="nyampe", r3="lagnya", r3v="keluarin"),
        "b5_sync": dict(pl2="aja", c0="kenapa", c1="mode", c1p="terima", r1="begitu", r1v="ikut", cd="pantau",
                        r2="replay", r2v="naik", met="replikanya"),
        "b6_cliff": dict(r1="beban", r1v="dibagi", pl2="tapi", r2=("10", 1), r2v="detik", q=("10", 2), cta="sesi",
                         ctap="pertanyaan"),
    },
    "en": {
        "b0_hook": dict(fill95="95", met=("95", 1, 0.5), p0="balance", p1="catalog", p2="status", w5="5",
                        r1="server", q="why", qp="writers"),
        "b1_replica": dict(pl2="split", c0="primary", ar="streams", r0="replicas", r1=("replicas", 1, 0.25),
                           r2=("replicas", 1, 0.5), met="spread", pin=("primary", 2)),
        "b2_lag": dict(pl2="price", r1="replication", r1v="fast", r2=("replicas", 2), r2v="behind",
                       r3="usually", r3v="tens", r4="hammered", r4v="grow", met=("replication", 2)),
        "b3_ryow": dict(pl2="trap", r1="changes", r1v="success", r2="refreshes", r2v="behind", r3="shows",
                        r3v="up", r4="uploads", r4v="five", pill=("read", 2), met="lost"),
        "b4_sticky": dict(pl2="primary", r1=("user", 1), r1v=("primary", 2), cd="rails", r2="precise",
                          cd2=("position", 1), r2v="caught", r3="falls", r3v="pulled"),
        "b5_sync": dict(pl2="synchronous", c0="why", c1="mode", c1p="change", r1="moment", r1v=("slows", 2),
                        cd="watch", r2="replay", r2v="climbing", met="replicas"),
        "b6_cliff": dict(r1="read", r1v="spread", pl2="but", r2=("10", 1), r2v="second", q=("10", 2),
                         cta="session", ctap="questions"),
    },
}


def X(key):
    """Cue time for anchor `key` of the current beat `b` in the current VO language."""
    v = AN[LANG][b][key]
    return at(b, *((v,) if isinstance(v, str) else v))


def mixbar(id_, top, label, ca, cb, keys):
    """Two-segment stacked bar (#fa, #fb start at 0%) with a legend."""
    return (f'    <div id="{id_}" class="node" style="position:absolute;top:{top}px;left:90px;width:900px;height:230px;opacity:0;">\n'
            f'      <div class="lbl">{label}</div>\n'
            f'      <div style="display:flex;width:90%;height:56px;margin-top:24px;border-radius:12px;overflow:hidden;background:#16212C;">'
            f'<div id="fa" style="width:0%;height:100%;background:{ca};"></div>'
            f'<div id="fb" style="width:0%;height:100%;background:{cb};"></div></div>\n'
            + legend(keys) + '    </div>\n')


# ── B0 · hook: 95% of queries only read, all on one server ────────────
b = "b0_hook"
BEATS[b] = dict(file="b0-hook.html", body=title("ONE SERVER,", "TWO JOBS", "var(--amber)")
    + mixbar("mix", 260, "DATABASE LOAD &middot; BY QUERY TYPE", MINT, AMBER,
             [("READS &middot; CHECK STATUS", MINT), ("WRITES &middot; CHANGE DATA", AMBER)])
    + metric("met", 530, "95% READ", "READ-HEAVY WORKLOAD", MINT, 110, cls="metric")
    + pills(730, [("p0", "BALANCE", SLATE), ("p1", "CATALOG", SLATE), ("p2", "ORDER STATUS", SLATE)])
    + row2("r1", 840, 130, ROSE, "ONE SERVER", "every query waits in the same queue", "1 QUEUE", "r1v", ROSE, 30)
    + pills(1030, [("p3", "WHY DO READERS WAIT?", AMBER)]),
    tl="  tl.set('#pl1,#pl2,#mix,#met',{opacity:1},0);\n"
    + "  tl.set('#fa',{width:'95%'},0);\n  tl.set('#fb',{width:'5%'},0);\n"
    + PULSE("#met", X("met"))
    + POP("#p0", X("p0"), 14) + POP("#p1", X("p1"), 14) + POP("#p2", X("p2"), 14)
    + PULSE("#mix", X("w5"))
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1"), 0.3)
    + POP("#p3", X("q"), 14)
    + PULSE("#p3", X("qp")))

# ── B1 · one primary takes writes, log streams to 3 read replicas ─────
b = "b1_replica"
BEATS[b] = dict(file="b1-replica.html", body=title("SPLIT READS", "FROM WRITES", "var(--mint)")
    + card("c0", 260, 290, 500, 200, "PRIMARY", "WRITES", "INSERT &middot; UPDATE &middot; DELETE", AMBER)
    + svg(path("a0", "M540 462 L230 558", SLATE, 5), path("a1", "M540 462 L540 558", SLATE, 5),
          path("a2", "M540 462 L850 558", SLATE, 5))
    + card("n0", 560, 90, 280, 190, "REPLICA 1", "READ", "SELECT only", MINT)
    + card("n1", 560, 400, 280, 190, "REPLICA 2", "READ", "SELECT only", MINT)
    + card("n2", 560, 710, 280, 190, "REPLICA 3", "READ", "SELECT only", MINT)
    + metric("met", 800, "1 WRITE : 3 READ", "LOG STREAMS TO EVERY REPLICA", MINT, 100, cls="metric")
    + pills(1020, [("p0", "PRIMARY ONLY WRITES", AMBER)]),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + POP("#c0", X("c0"), 20)
    + DRAW("#a0", X("ar")) + DRAW("#a1", X("ar")) + DRAW("#a2", X("ar"))
    + POP("#n0", X("r0"), 20) + POP("#n1", X("r1"), 20) + POP("#n2", X("r2"), 20)
    + FADE("#met", X("met"), 0.45)
    + POP("#p0", X("pin"), 14) + PULSE("#c0", X("pin")))

# ── B2 · async replication -> replication lag ─────────────────────────
b = "b2_lag"
BEATS[b] = dict(file="b2-lag.html", body=title("REPLICATION", "LAG", "var(--amber)")
    + row2("r1", 260, 130, MINT, "ASYNC REPLICATION", "primary doesn't wait for replicas", "FAST WRITES", "r1v", MINT, 30)
    + row2("r2", 410, 130, SLATE, "REPLICA", "always a little behind the primary", "BEHIND", "r2v", AMBER, 30)
    + row2("r3", 560, 130, SLATE, "NORMAL LOAD", "usual replication delay", "~50 ms", "r3v", MINT, 30)
    + row2("r4", 710, 130, ROSE, "HEAVY WRITES", "big import &middot; table migration", "10+ s", "r4v", ROSE, 30)
    + metric("met", 900, "REPLICATION LAG", "ASYNC GAP GROWS UNDER WRITE LOAD", AMBER, 100, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + POP("#r3", X("r3"), 20) + FADE("#r3v", X("r3v"), 0.3)
    + POP("#r4", X("r4"), 20) + FADE("#r4v", X("r4v"), 0.3) + SHAKE("#r4", X("r4v"))
    + FADE("#met", X("met"), 0.45))

# ── B3 · read your own write: old photo after a successful update ─────
b = "b3_ryow"
BEATS[b] = dict(file="b3-ryow.html", body=title("READ YOUR", "OWN WRITE", "var(--rose)")
    + row2("r1", 260, 130, MINT, "1 &middot; UPDATE PHOTO", "the write lands on the primary", "OK", "r1v", MINT, 30)
    + row2("r2", 410, 130, SLATE, "2 &middot; REFRESH PAGE", "read sent to a replica 2 s behind", "REPLICA", "r2v", AMBER, 30)
    + row2("r3", 560, 130, ROSE, "3 &middot; OLD PHOTO", "the replica hasn't replayed it yet", "STALE", "r3v", ROSE, 30)
    + row2("r4", 710, 130, ROSE, "4 &middot; UPLOAD AGAIN", "the user thinks it failed", "&times;5", "r4v", ROSE, 30)
    + pills(880, [("p0", "EVENTUAL CONSISTENCY", SLATE)])
    + metric("met", 980, "STALE READ", "NOT LOST &middot; JUST NOT THERE YET", ROSE, 100, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + POP("#r3", X("r3"), 20) + FADE("#r3v", X("r3v"), 0.3)
    + POP("#r4", X("r4"), 20) + FADE("#r4v", X("r4v"), 0.3) + SHAKE("#r4", X("r4v"))
    + POP("#p0", X("pill"), 14)
    + FADE("#met", X("met"), 0.45))

# ── B4 · fixes: sticky primary, LSN tracking, eject lagging replicas ──
b = "b4_sticky"
BEATS[b] = dict(file="b4-sticky.html", body=title("STICKY", "PRIMARY", "var(--mint)")
    + row2("r1", 260, 130, AMBER, "USER JUST WROTE", "their reads pinned to the primary", "PRIMARY", "r1v", MINT, 30)
    + codebox("cd", 410, "database_selector = { delay: 2.seconds }", SLATE)
    + row2("r2", 540, 130, MINT, "LSN TRACKING", "read a replica once it has caught up", "PRECISE", "r2v", MINT, 30)
    + codebox("cd2", 690, "replica replay_lsn &ge; your last write LSN", MINT)
    + row2("r3", 820, 130, ROSE, "LAGGING REPLICA", "too far behind the primary", "OUT OF POOL", "r3v", ROSE, 30),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#cd", X("cd"), 16)
    + POP("#r2", X("r2"), 20)
    + POP("#cd2", X("cd2"), 16)
    + FADE("#r2v", X("r2v"), 0.3)
    + POP("#r3", X("r3"), 20) + FADE("#r3v", X("r3v"), 0.3))

# ── B5 · synchronous replication trap + what testers watch ────────────
b = "b5_sync"
BEATS[b] = dict(file="b5-sync.html", body=title("SYNC REPLICA", "TRAP", "var(--rose)")
    + card("c0", 260, 90, 435, 220, "ASYNC COMMIT", "FAST", "no wait for replicas", MINT)
    + card("c1", 260, 555, 435, 220, "SYNC COMMIT", "WAITS", "until a replica confirms", AMBER)
    + row2("r1", 520, 130, ROSE, "ONE REPLICA SLOWS", "every commit waits on it", "ALL WRITES SLOW", "r1v", ROSE, 30)
    + codebox("cd", 680, "SELECT replay_lag FROM pg_stat_replication;", SLATE)
    + row2("r2", 810, 130, AMBER, "replay_lag", "at peak write load", "CLIMBING", "r2v", ROSE, 30)
    + metric("met", 990, "CAN'T KEEP UP", "REPLICAS FALL FURTHER BEHIND", ROSE, 100, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", X("pl2"))
    + POP("#c0", X("c0"), 20)
    + POP("#c1", X("c1"), 20) + PULSE("#c1", X("c1p"))
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3) + SHAKE("#c1", X("r1v"))
    + POP("#cd", X("cd"), 16)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + FADE("#met", X("met"), 0.45))

# ── B6 · reads are split; teaser Session 19 (cache) ───────────────────
b = "b6_cliff"
BEATS[b] = dict(file="b6-cliff.html", body=title("READS SPLIT", "NEXT: CACHE", "var(--amber)")
    + row2("r1", 260, 130, MINT, "READ LOAD", "spread across the replicas", "SPLIT", "r1v", MINT, 30)
    + row2("r2", 410, 130, ROSE, "10,000 PEOPLE", "the exact same question", "IN 1 s", "r2v", ROSE, 30)
    + metric("q", 600, "10,000 QUERIES?", "SAME ANSWER EVERY TIME", AMBER, 100, cls="metric")
    + metric("cta", 860, "NEXT &middot; SESSION 19", "HOLDING QUESTIONS BACK<br>FROM THE DATABASE", MINT),
    tl=POP("#pl1", 0.1)
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#pl2", X("pl2"))
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + FADE("#q", X("q"), 0.45)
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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 18 — READING FAR MORE THAN WRITING")
    p = p.replace(">SESSION 01<", ">SESSION 18<").replace("SESSION 01", "SESSION 18")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-18-id"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-18-id']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 18 · VO-ID · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-18-{t["id"]}"\n'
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
