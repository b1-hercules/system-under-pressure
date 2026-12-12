"""Build SESI 14 (VO-ID) HyperFrames compositions.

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
ORDER = ["b0_hook", "b1_gtm", "b2_dns", "b3_ttl", "b4_anycast", "b5_repl", "b6_cliff"]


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
<template data-composition-id="sup-sesi-14-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-14-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-14-@ID@']=tl;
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


# ── B0 · hook: one building, one blast radius ─────────────────────────
b = "b0_hook"
BEATS[b] = dict(file="b0-hook.html", body=title("ONE BUILDING", "ONE BLAST RADIUS", "var(--rose)")
    + pills(250, [("p0", "SESSION 13 &middot; FAILOVER IN ONE BUILDING", MINT)])
    + f'    <div id="bd" class="node" style="position:absolute;top:345px;left:60px;width:960px;height:340px;opacity:0;box-sizing:border-box;border-color:{SLATE};">'
      f'<div class="lbl" style="position:absolute;top:18px;left:28px;margin:0;">DATA CENTER &middot; ONE BUILDING</div></div>\n'
    + dc("c0", 90, 425, "PRIMARY", "APP", "s0", "UP", "DARK", MINT, h=230)
    + dc("c1", 400, 425, "STANDBY", "APP", "s1", "UP", "DARK", MINT, h=230)
    + dc("c2", 710, 425, "LOAD BAL.", "LB", "s2", "UP", "DARK", MINT, h=230)
    + pills(725, [("p1", "CITY POWER CUT", ROSE)])
    + metric("met", 820, "1 BUILDING", "THE BACKUP DIES WITH THE PRIMARY", ROSE, 120, cls="metric"),
    tl="  tl.set('#pl1,#pl2,#met',{opacity:1},0);\n"
    + POP("#p0", at(b, "sesi"), 14)
    + POP("#bd", at(b, "cadangan"), 20)
    + f"  tl.fromTo('#c0,#c1,#c2',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.45,stagger:0.12}},{at(b, 'otomatis')});\n"
    + PULSE("#p0", at(b, "aman"))
    + POP("#p1", at(b, "meledak"), 14)
    + PULSE("#c0", at(b, "utama")) + PULSE("#c1", at(b, "cadangan", 2)) + PULSE("#c2", at(b, "load"))
    + PULSE("#bd", at(b, "sama"))
    + SWAP("s0", at(b, "padam")) + SWAP("s1", at(b, "padam", 1, 0.15)) + SWAP("s2", at(b, "padam", 1, 0.3))
    + TO("#c0,#c1,#c2,#bd", f"opacity:0.35,borderColor:'{ROSE}',duration:0.5", at(b, "padam"))
    + SHAKE("#bd", at(b, "ikut"))
    + PULSE("#met", at(b, "mati")))

# ── B1 · LTM vs GTM ───────────────────────────────────────────────────
b = "b1_gtm"
BEATS[b] = dict(file="b1-gtm.html", body=title("LTM", "&rarr; GTM", "var(--amber)")
    + row2("r1", 260, 130, SLATE, "LTM &middot; LOCAL TRAFFIC MANAGER", "inside one building only", "LOCAL", "r1v", SLATE, 30)
    + pills(430, [("k1", "JAKARTA", MINT), ("k2", "SINGAPORE", MINT), ("k3", "TOKYO", MINT)])
    + row2("r2", 520, 130, AMBER, "GTM &middot; GLOBAL TRAFFIC MANAGER", "across cities &amp; countries", "GLOBAL", "r2v", AMBER, 30)
    + pills(690, [("p1", "ONE LAYER ABOVE EVERY LTM", AMBER)])
    + metric("met", 790, "GTM", "SPREADS TRAFFIC BETWEEN BUILDINGS", AMBER, 130, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#r1", at(b, "ltm"), 20) + FADE("#r1v", at(b, "ltm"), 0.3)
    + PULSE("#r1", at(b, "gedung"))
    + POP("#k1", at(b, "ngebagi"), 14) + POP("#k2", at(b, "ngebagi", 1, 0.2), 14) + POP("#k3", at(b, "negara"), 14)
    + POP("#p1", at(b, "lapisan"), 14)
    + POP("#pl2", at(b, "gtm"))
    + POP("#r2", at(b, "gtm"), 20) + FADE("#r2v", at(b, "global"), 0.3)
    + FADE("#met", at(b, "global"), 0.45)
    + PULSE("#met", at(b, "manager", 2)))

# ── B2 · GTM answers DNS ──────────────────────────────────────────────
b = "b2_dns"
BEATS[b] = dict(file="b2-dns.html", body=title("GTM", "ANSWERS DNS", "var(--mint)")
    + pills(260, [("p0", "NOT A PROXY &middot; A DNS ANSWER", SLATE)])
    + codebox("cd", 340, "app.example.com &rarr; which IP?", AMBER)
    + row2("r1", 470, 120, MINT, "USER IN JAKARTA", "gets the Jakarta IP", "5 ms", "r1v", MINT, 30)
    + row2("r2", 610, 120, MINT, "USER IN TOKYO", "gets the Tokyo IP", "TYO", "r2v", MINT, 30)
    + row2("r3", 750, 120, ROSE, "JAKARTA DOWN", "answer switches to Singapore", "SGP", "r3v", AMBER, 30)
    + metric("met", 920, "DNS ROUTING", "THE NEAREST HEALTHY BUILDING WINS", MINT),
    tl=POP("#pl1", 0.1)
    + POP("#p0", at(b, "ngoper"), 14)
    + POP("#pl2", at(b, "dns"))
    + POP("#cd", at(b, "aplikasi"), 16)
    + PULSE("#cd", at(b, "nanya"))
    + POP("#r1", at(b, "jakarta"), 20)
    + FADE("#r1v", at(b, "latensinya"), 0.3)
    + POP("#r2", at(b, "tokyo"), 20) + FADE("#r2v", at(b, "tokyo", 2), 0.3)
    + POP("#r3", at(b, "mati"), 20)
    + FADE("#met", at(b, "gtm", 2), 0.45)
    + FADE("#r3v", at(b, "singapura"), 0.3)
    + PULSE("#r3", at(b, "singapura", 1, 0.4)))

# ── B3 · DNS cache / TTL trap ─────────────────────────────────────────
b = "b3_ttl"
BEATS[b] = dict(file="b3-ttl.html", body=title("THE TTL", "TRAP", "var(--rose)")
    + pills(260, [("p0", "DNS ANSWERS GET CACHED", SLATE)])
    + card("c0", 340, 90, 435, 230, "TTL YOU SET", "60s", "what you asked for", MINT)
    + card("c1", 340, 555, 435, 230, "ISP CACHE", "HOURS", "what some ISPs keep", ROSE)
    + row2("r1", 620, 130, ROSE, "TRAFFIC &rarr; DEAD BUILDING", "old answer still served", "STALE", "r1v", ROSE, 30)
    + metric("met", 800, "STALE DNS", "FAILOVER WAITS ON SOMEONE ELSE'S CACHE", ROSE),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "kelemahan"))
    + POP("#p0", at(b, "cash"), 14)
    + PULSE("#p0", at(b, "provider"))
    + POP("#c0", at(b, "ttl"), 20)
    + PULSE("#c0", at(b, "60"))
    + POP("#c1", at(b, "banyak"), 20)
    + PULSE("#c1", at(b, "berjam"))
    + POP("#r1", at(b, "akibatnya"), 20) + FADE("#r1v", at(b, "dikirim"), 0.3)
    + FADE("#met", at(b, "gedung"), 0.45)
    + SHAKE("#r1", at(b, "mati")))

# ── B4 · anycast + BGP ────────────────────────────────────────────────
b = "b4_anycast"
BEATS[b] = dict(file="b4-anycast.html", body=title("ANYCAST", "ONE IP, EVERYWHERE", "var(--mint)")
    + codebox("cd", 260, "203.0.113.10 &middot; announced by every DC", AMBER)
    + dc("c0", 90, 390, "JAKARTA", "JKT", "s0", "LIVE", "OFF", MINT)
    + dc("c1", 400, 390, "SINGAPORE", "SGP", "s1", "LIVE", "+JKT", MINT, MINT)
    + dc("c2", 710, 390, "TOKYO", "TYO", "s2", "LIVE", "LIVE", MINT, SLATE)
    + pills(650, [("p1", "BGP: ROUTERS PICK THE NEAREST", SLATE)])
    + pills(730, [("p2", "JAKARTA DOWN &rarr; ROUTE WITHDRAWN", ROSE)])
    + metric("met", 830, "SECONDS", "NO DNS CACHE TO WAIT FOR", MINT, 120, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "anycase"))
    + POP("#cd", at(b, "ngumumin"), 16)
    + f"  tl.fromTo('#c0,#c1,#c2',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.45,stagger:0.12}},{at(b, 'ip')});\n"
    + POP("#p1", at(b, "router"), 14)
    + PULSE("#p1", at(b, "bgp"))
    + TO("#c0", f"borderColor:'{ROSE}',opacity:0.45,duration:0.4", at(b, "mati")) + SHAKE("#c0", at(b, "mati"))
    + SWAP("s0", at(b, "ditarik")) + POP("#p2", at(b, "ditarik"), 14)
    + FADE("#met", at(b, "hitungan"), 0.45)
    + SWAP("s1", at(b, "pindah")) + PULSE("#c1", at(b, "berikutnya"))
    + PULSE("#met", at(b, "dns")))

# ── B5 · replication lag across distance ──────────────────────────────
b = "b5_repl"
BEATS[b] = dict(file="b5-repl.html", body=title("MOVING DATA", "IS THE HARD PART", "var(--amber)")
    + pills(260, [("p0", "TRAFFIC: EASY", MINT), ("p1", "DATA: HARD", ROSE)])
    + card("c0", 340, 90, 435, 220, "JAKARTA &middot; PRIMARY", "WRITES", "newest data", MINT)
    + card("c1", 340, 555, 435, 220, "TOKYO &middot; REPLICA", "BEHIND", "async copy", AMBER)
    + pills(600, [("p2", "~5,800 KM", SLATE), ("p3", "LIGHT-SPEED LIMIT", AMBER)])
    + row2("r1", 690, 130, AMBER, "REPLICATION LAG", "always a gap between buildings", "SECONDS", "r1v", AMBER, 30)
    + metric("met", 870, "RPO &gt; 0", "SUDDEN FAILOVER LOSES THE LAST SECONDS", ROSE, 120, cls="metric"),
    tl=POP("#pl1", 0.1)
    + POP("#p0", at(b, "gampang"), 14)
    + POP("#p1", at(b, "susah"), 14) + POP("#pl2", at(b, "susah"))
    + POP("#c0", at(b, "jakarta"), 20) + POP("#c1", at(b, "tokyo"), 20)
    + POP("#p2", at(b, "kilometer"), 14)
    + POP("#p3", at(b, "cahaya"), 14)
    + POP("#r1", at(b, "jeda"), 20) + FADE("#r1v", at(b, "replikasi"), 0.3)
    + PULSE("#c1", at(b, "failovernya"))
    + FADE("#met", at(b, "hilang"), 0.45)
    + PULSE("#met", at(b, "nol")))

# ── B6 · two DCs aren't enough by themselves + cliffhanger to Session 15
b = "b6_cliff"
BEATS[b] = dict(file="b6-cliff.html", body=title("TWO DCs", "STILL CHECK IT", "var(--amber)")
    + row2("r1", 260, 120, ROSE, "SHARED UPSTREAM", "same internet path for both", "SPOF", "r1v", ROSE, 30)
    + row2("r2", 400, 120, ROSE, "UNTESTED REPLICATION", "never tried in a disaster", "GUESS", "r2v", ROSE, 30)
    + pills(560, [("p1", "GLOBAL TRAFFIC: SORTED", MINT)])
    + metric("q", 660, "DEAD AT 3 AM?", "WHO REPLACES IT BEFORE ANYONE WAKES UP", ROSE)
    + metric("cta", 880, "NEXT &middot; SESSION 15", "THE ROBOT THAT KEEPS PODS ALIVE", MINT),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "aman"))
    + POP("#r1", at(b, "jalur"), 20) + FADE("#r1v", at(b, "sama"), 0.3)
    + POP("#r2", at(b, "replikasinya"), 20) + FADE("#r2v", at(b, "bencana"), 0.3)
    + POP("#p1", at(b, "global"), 14)
    + FADE("#q", at(b, "ngegantiin"), 0.45)
    + PULSE("#q", at(b, "pagi"))
    + FADE("#cta", at(b, "sesi"), 0.5)
    + PULSE("#cta", at(b, "menjaga")))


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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 14 — WHEN ONE BUILDING ISN'T ENOUGH")
    p = p.replace(">SESSION 01<", ">SESSION 14<").replace("SESSION 01", "SESSION 14")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-14-id"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-14-id']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 14 · VO-ID · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-14-{t["id"]}"\n'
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
