"""Build SESI 05 (VO-ID) HyperFrames compositions.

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
ORDER = ["b0_mystery", "b1_drawers", "b2_fd", "b3_pool", "b4_iowait", "b5_watch", "b6_cliff"]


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
<template data-composition-id="sup-sesi-05-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-05-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-05-@ID@']=tl;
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


# ── B0 · CPU 15%, system down ─────────────────────────────────────────
b = "b0_mystery"
BEATS[b] = dict(file="b0-mystery.html", body=title("CPU 15%", "SYSTEM DOWN?", "var(--rose)")
    + f'    <div id="c1" class="node" style="position:absolute;top:300px;left:90px;width:435px;height:300px;opacity:0;border-color:{MINT};">\n'
      '      <div class="lbl">CPU USAGE</div>\n'
      f'      <div style="font-size:84px;font-weight:800;color:{MINT};"><span id="cpu">0</span>%</div>\n'
      f'      {bar("cpuf", MINT, 18, "80%")}\n'
      '      <div class="rs">processor almost idle</div></div>\n'
    + f'    <div id="c2" class="node" style="position:absolute;top:300px;left:555px;width:435px;height:300px;opacity:0;border-color:{ROSE};">\n'
      '      <div class="lbl">FAILED REQUESTS</div>\n'
      f'      <div style="font-size:84px;font-weight:800;color:{ROSE};"><span id="err">0</span></div>\n'
      f'      <div style="font-size:30px;font-weight:800;color:{ROSE};margin-top:6px;">HTTP 504 &middot; TIMEOUT</div>\n'
      '      <div class="rs">users time out</div></div>\n'
    + pills(660, [("p1", "LOOKS SAFE", MINT), ("p2", "MASS TIMEOUT", ROSE)])
    + '    <div id="met" style="position:absolute;top:800px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="metric" style="color:var(--amber);font-size:120px;">WHY?</div>\n'
      '      <div class="munit" style="margin-top:14px;">SERVER DOWN &middot; CPU STILL COLD</div></div>\n'
    + '    <div id="sub" class="sub" style="position:absolute;top:1120px;left:0;width:1080px;opacity:0;">'
      'Something else ran out first</div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#c1", at(b, "cpu"), 20)
    + COUNT("#cpu", 0, 15, at(b, "15"), 0.8)
    + FILL("#cpuf", 15, at(b, "15"), 0.8)
    + POP("#p1", at(b, "aman"), 14)
    + POP("#c2", at(b, "ribuan"), 20)
    + COUNT("#err", 0, 4200, at(b, "ribuan", 1, 0.3), 1.6)
    + POP("#p2", at(b, "time"), 14)
    + SHAKE("#c2", at(b, "gagal"))
    + POP("#pl2", at(b, "tumbang"))
    + FADE("#met", at(b, "tumbang", 1, 0.3), 0.45)
    + POP("#sub", at(b, "santai"), 10))

# ── B1 · six drawers ──────────────────────────────────────────────────
b = "b1_drawers"
DRW = [("d1", "CPU", MINT, "cpu"), ("d2", "MEMORY", SLATE, "memory"), ("d3", "DISK I/O", LAV, "disk"),
       ("d4", "NETWORK", AMBER, "network"), ("d5", "FILE DESC.", MINT, "file"), ("d6", "THREAD POOL", SLATE, "thread")]
drw = "".join(
    f'    <div id="{i}" class="node" style="position:absolute;top:{300 + (k // 3) * 230}px;left:{90 + (k % 3) * 310}px;'
    f'width:280px;height:200px;opacity:0;">\n'
    f'      <div style="font-size:32px;font-weight:800;color:{c};">{t}</div>\n'
    f'      {bar(i + "f", c, 16, "80%")}\n'
    f'      {swap_lbl(i, "FULL", "EMPTY")}</div>\n'
    for k, (i, t, c, _) in enumerate(DRW))
tl1 = "".join(POP(f"#{i}", at(b, w), 20) + FILL(f"#{i}f", 90, at(b, w, 1, 0.2)) for i, _, _, w in DRW)
BEATS[b] = dict(file="b1-drawers.html", body=title("ONE SERVER", "SIX DRAWERS")
    + drw
    + pills(800, [("r1", "ONE DRAWER EMPTY &rarr; SYSTEM STOPS", ROSE)])
    + pills(890, [("r2", "EVEN IF THE OTHER 5 ARE FULL", SLATE)]),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "6"))
    + tl1
    + PULSE("#r1", at(b, "kejam"))
    + FILL("#d5f", 0, at(b, "kosong"), 0.5, f",background:'{ROSE}'")
    + TO("#d5", f"borderColor:'{ROSE}',duration:0.3", at(b, "kosong"))
    + SWAP("d5", at(b, "kosong"))
    + POP("#r1", at(b, "berhenti"), 14)
    + SHAKE("#d5", at(b, "berhenti"))
    + POP("#r2", at(b, "5"), 14)
    + f"  tl.to('#d1,#d2,#d3,#d4,#d6',{{scale:1.04,duration:0.3,yoyo:true,repeat:1,stagger:0.08}},{at(b, 'penuh')});\n")

# ── B2 · file descriptor exhaustion ───────────────────────────────────
b = "b2_fd"
BEATS[b] = dict(file="b2-fd.html", body=title("FILE DESCRIPTOR", "EXHAUSTION", "var(--rose)")
    + card("c1", 300, 90, 900, 190, "EVERY CONNECTION / SOCKET", "= 1 FD SLOT", "HTTP &middot; database &middot; log files", SLATE)
    + f'    <div id="c2" class="node" style="position:absolute;top:520px;left:90px;width:900px;height:250px;opacity:0;">\n'
      '      <div class="lbl">OPEN FILE DESCRIPTORS &middot; DEFAULT LIMIT</div>\n'
      f'      <div style="font-size:64px;font-weight:800;"><span id="fdv" style="color:{AMBER};">0</span>'
      f'<span style="color:var(--dim);"> / 1,024</span></div>\n'
      f'      {bar("fdf", AMBER, 22, "86%")}</div>\n'
    + card("c3", 810, 90, 900, 200, "INCOMING TRAFFIC", "0", "requests / s", MINT, vid="rq")
    + f'    <div id="err" class="node" style="position:absolute;top:1040px;left:90px;width:900px;height:110px;opacity:0;border-color:{ROSE};">\n'
      f'      <div style="font-size:40px;font-weight:800;color:{ROSE};">ERROR: Too many open files</div></div>\n'
    + pills(1180, [("p1", "REJECTED AT THE DOOR", ROSE), ("p2", "CPU NEVER SAW IT", SLATE)]),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "file"))
    + POP("#c1", at(b, "koneksi"), 20)
    + PULSE("#c1", at(b, "slot"))
    + POP("#c2", at(b, "default"), 20)
    + COUNT("#fdv", 0, 1024, at(b, "1024"), 0.9)
    + FILL("#fdf", 100, at(b, "1024"), 0.9)
    + POP("#c3", at(b, "3000"), 20)
    + COUNT("#rq", 0, 3000, at(b, "3000"), 0.9)
    + TO("#fdf", f"background:'{ROSE}',duration:0.3", at(b, "ditolak"))
    + TO("#fdv", f"color:'{ROSE}',duration:0.3", at(b, "ditolak"))
    + POP("#p1", at(b, "ditolak"), 14)
    + POP("#err", at(b, "too"), 16)
    + SHAKE("#err", at(b, "files"))
    + POP("#p2", at(b, "kerja"), 14))

# ── B3 · connection & thread pool ─────────────────────────────────────
b = "b3_pool"
cells = "".join(f'<div id="pc{k}" style="width:64px;height:38px;border-radius:6px;background:#1C2834;"></div>'
                for k in range(50))
threads = "".join(f'<div id="th{k}" class="node" style="flex:1;height:96px;opacity:0;">'
                  f'<div style="font-size:26px;font-weight:800;color:{SLATE};">T{k + 1}</div>'
                  f'{swap_lbl(f"th{k}", "RUN", "WAIT")}</div>' for k in range(5))
queue = "".join(f'<div id="q{k}" class="person"></div>' for k in range(10))
BEATS[b] = dict(file="b3-pool.html", body=title("POOL", "EXHAUSTION", "var(--amber)")
    + f'    <div id="pool" class="node" style="position:absolute;top:290px;left:90px;width:900px;height:360px;opacity:0;">\n'
      '      <div class="lbl">DB CONNECTION POOL &middot; <span id="pn">0</span> / 50 IN USE</div>\n'
      f'      <div style="display:grid;grid-template-columns:repeat(10,64px);gap:14px;margin-top:22px;">{cells}</div></div>\n'
    + '    <div class="lbl" id="tl" style="position:absolute;top:690px;left:90px;opacity:0;">APP THREADS</div>\n'
    + f'    <div style="position:absolute;top:730px;left:90px;width:900px;display:flex;gap:18px;">{threads}</div>\n'
    + '    <div class="lbl" id="ql" style="position:absolute;top:860px;left:90px;opacity:0;color:var(--rose);">NEW REQUESTS &rarr; QUEUE</div>\n'
    + f'    <div style="position:absolute;top:900px;left:90px;width:900px;display:flex;justify-content:center;gap:14px;">{queue}</div>\n'
    + '    <div id="met" style="position:absolute;top:990px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="punch" style="color:var(--rose);">OUT OF WORKERS</div>\n'
      '      <div id="mm" class="munit" style="margin-top:14px;opacity:0;">NOT OUT OF MEMORY</div></div>\n',
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "connection"))
    + FADE("#tl", at(b, "trade"), 0.4)
    + f"  tl.fromTo('#th0,#th1,#th2,#th3,#th4',{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.4,stagger:0.08}},{at(b, 'trade')});\n"
    + POP("#pool", at(b, "database"), 20)
    + PULSE("#pool", at(b, "50"))
    + f"  tl.to({str([f'#pc{k}' for k in range(50)])},{{background:'{AMBER}',duration:0.15,stagger:0.02}},{at(b, 'semua')});\n"
    + COUNT("#pn", 0, 50, at(b, "semua"), 1.1)
    + f"  tl.to('#th0,#th1,#th2,#th3,#th4',{{borderColor:'{ROSE}',duration:0.3,stagger:0.06}},{at(b, 'nyangkut')});\n"
    + "".join(SWAP(f"th{k}", at(b, "nyangkut", 1, 0.06 * k)) for k in range(5))
    + f"  tl.fromTo({str([f'#q{k}' for k in range(10)])},{{opacity:0,x:-24}},{{opacity:1,x:0,duration:0.3,stagger:0.1}},{at(b, 'request')});\n"
    + FADE("#ql", at(b, "numpuk"), 0.4)
    + FADE("#met", at(b, "kehabisan"), 0.4)
    + FADE("#mm", at(b, "memori"), 0.4)
    + PULSE("#met", at(b, "petugas")))

# ── B4 · I/O wait & GC pause ──────────────────────────────────────────
b = "b4_iowait"
BEATS[b] = dict(file="b4-iowait.html", body=title("I/O WAIT", "&amp; GC PAUSE", "var(--amber)")
    + f'    <div id="c1" class="node" style="position:absolute;top:300px;left:90px;width:900px;height:290px;opacity:0;">\n'
      '      <div class="lbl">CPU <span id="cv">0</span>% &middot; BUT DOING WHAT?</div>\n'
      '      <div style="width:86%;height:56px;background:#16212C;border-radius:10px;overflow:hidden;display:flex;margin-top:22px;">'
      f'<div id="su" style="width:0%;height:100%;background:{MINT};"></div>'
      f'<div id="si" style="width:0%;height:100%;background:{ROSE};"></div></div>\n'
      + legend([("USER WORK 10%", MINT), ("I/O WAIT 90%", ROSE)], 30) +
      '    </div>\n'
    + pills(630, [("p1", "WAITING ON DISK &middot; NOT WORKING", ROSE)])
    + f'    <div id="c2" class="node" style="position:absolute;top:740px;left:90px;width:900px;height:290px;opacity:0;">\n'
      '      <div class="lbl">JAVA &middot; GARBAGE COLLECTION</div>\n'
      '      <div style="width:86%;height:56px;display:flex;gap:8px;margin-top:22px;">'
      f'<div id="g1" style="flex:3;background:{MINT};border-radius:8px;opacity:0;"></div>'
      f'<div id="g2" style="flex:4;background:{ROSE};border-radius:8px;opacity:0;display:flex;align-items:center;justify-content:center;'
      'font-size:24px;font-weight:800;color:#090D12;">STOP-THE-WORLD</div>'
      f'<div id="g3" style="flex:2;background:{MINT};border-radius:8px;opacity:0;"></div></div>\n'
      + legend([("APP RUNNING", MINT), ("APP FROZEN &middot; SECONDS", ROSE)], 30) +
      '    </div>\n'
    + pills(1080, [("p2", "MEMORY FULL &rarr; EVERYTHING FREEZES", AMBER)]),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "gcpose"))
    + POP("#c1", at(b, "disk"), 20)
    + COUNT("#cv", 0, 100, at(b, "100%"), 0.8)
    + FILL("#su", 10, at(b, "100%"), 0.4)
    + FILL("#si", 90, at(b, "100%", 1, 0.3), 0.7)
    + POP("#p1", at(b, "nungguin"), 14)
    + PULSE("#si", at(b, "disk", 2))
    + POP("#c2", at(b, "garbage"), 20)
    + FADE("#g1", at(b, "garbage", 1, 0.3), 0.3)
    + POP("#p2", at(b, "penuh"), 14)
    + FADE("#g2", at(b, "dibekukan"), 0.3)
    + PULSE("#g2", at(b, "detik"))
    + FADE("#g3", at(b, "stop"), 0.3)
    + SHAKE("#c2", at(b, "world")))

# ── B5 · watch all six drawers ────────────────────────────────────────
b = "b5_watch"
CHK = [("k1", "FILE DESCRIPTOR COUNT", "file"), ("k2", "THREADS BUSY", "thread"), ("k3", "DB CONNECTIONS ACTIVE", "koneksi"),
       ("k4", "NETWORK", "network"), ("k5", "DISK I/O WAIT", "disk"), ("k6", "GC PAUSE TIME", "gc")]
rows5 = "".join(
    f'    <div id="{i}" class="node row" style="top:{390 + k * 104}px;height:88px;">'
    f'<div class="chip" style="background:{MINT};height:52px;"></div>'
    f'<div class="rt" style="font-size:32px;">{t}</div>'
    f'<div style="margin-left:auto;font-size:34px;font-weight:800;color:{MINT};">&#10003;</div></div>\n'
    for k, (i, t, _) in enumerate(CHK))
BEATS[b] = dict(file="b5-watch.html", body=title("DON'T WATCH", "ONLY CPU &amp; RAM", "var(--amber)")
    + '    <div id="old" style="position:absolute;top:290px;left:0;width:1080px;display:flex;justify-content:center;gap:24px;opacity:0;">'
      f'<span class="pill" style="color:{SLATE};border-color:{SLATE};text-decoration:line-through;">CPU</span>'
      f'<span class="pill" style="color:{SLATE};border-color:{SLATE};text-decoration:line-through;">RAM</span>'
      f'<span class="pill" id="six" style="color:{MINT};border-color:{MINT};opacity:0;">WATCH ALL 6</span></div>\n'
    + rows5
    + pills(1030, [("p1", "FIND THE FIRST EMPTY DRAWER", AMBER)])
    + pills(1120, [("p2", "= HALF THE INCIDENT SOLVED", MINT)]),
    tl=POP("#pl1", 0.1)
    + POP("#pl2", at(b, "cpu"))
    + FADE("#old", at(b, "memori"), 0.4)
    + POP("#six", at(b, "pantau"), 10)
    + "".join(POP(f"#{i}", at(b, w), 16) for i, _, w in CHK)
    + POP("#p1", at(b, "habis"), 14)
    + POP("#p2", at(b, "setengah"), 14)
    + PULSE("#p2", at(b, "incident")))

# ── B6 · cliffhanger: more servers, less capacity ─────────────────────
b = "b6_cliff"
CL = ('      <div class="rs" style="position:absolute;bottom:22px;left:0;width:100%;display:flex;justify-content:center;gap:34px;margin:0;">'
      f'<span id="il" style="display:inline-flex;align-items:center;gap:10px;opacity:0;"><span style="display:inline-block;width:34px;height:6px;background:{AMBER};"></span>IDEAL 2&times;</span>'
      f'<span id="rl" style="display:inline-flex;align-items:center;gap:10px;opacity:0;"><span style="display:inline-block;width:34px;height:6px;background:{ROSE};"></span>REAL</span></div>\n'
      '      <div class="rs" style="position:absolute;top:24px;left:112px;margin:0;">CAPACITY &uarr;</div>\n'
      '      <div class="rs" style="position:absolute;top:420px;right:40px;margin:0;">SERVERS &rarr;</div>\n')
BEATS[b] = dict(file="b6-cliff.html", body=title("MORE SERVERS", "LESS CAPACITY?", "var(--rose)")
    + chart("ch", 300, 520,
            path("ideal", "M60,360 L820,40", AMBER, 5, 0.75)
            + path("usl", "M60,360 C300,150 420,118 520,126 C640,138 720,220 820,320", ROSE, 7), CL)
    + pills(850, [("p1", "1 &rarr; 20 SERVERS &ne; 20&times;", AMBER), ("p2", "TOO MANY &rarr; DROPS", ROSE)])
    + '    <div id="cta" style="position:absolute;top:960px;left:0;width:1080px;text-align:center;opacity:0;">\n'
      '      <div class="punch" style="color:var(--mint);">NEXT &middot; SESSION 06</div>\n'
      '      <div class="munit" style="margin-top:14px;">THE LAW THAT LIMITS EVERYTHING</div></div>\n',
    tl=POP("#pl1", 0.1)
    + FADE("#ch", at(b, "gimana"))
    + DRAW("#ideal", at(b, "20"), 1.0)
    + FADE("#il", at(b, "20", 1, 0.6), 0.3)
    + POP("#p1", at(b, "naik"), 14)
    + DRAW("#usl", at(b, "2x"), 1.4)
    + POP("#pl2", at(b, "anjlog"))
    + FADE("#rl", at(b, "anjlog"), 0.3)
    + POP("#p2", at(b, "kebanyakan"), 14)
    + FADE("#cta", at(b, "sesi"), 0.5)
    + PULSE("#cta", at(b, "hukum")))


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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 05 — WHAT ACTUALLY RUNS OUT")
    p = p.replace(">SESSION 01<", ">SESSION 05<").replace("SESSION 01", "SESSION 05")
    # sub-comp <head> styles are dropped on template mount, so beat-specific classes live in the parent
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-05-id"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-05-id']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 05 · VO-ID · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n       data-composition-id="sup-sesi-05-{t["id"]}"\n'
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
