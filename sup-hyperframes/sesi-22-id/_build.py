"""SYSTEM UNDER PRESSURE · Sesi 22 — Microservices, Fan-Out & Tail Latency.

Builds:
  compositions/b0-hook.html      (1 click -> 30 calls)
  compositions/b1-net.html       (memory vs network RPC)
  compositions/b2-tail.html      (tail latency amplification: 0.99^30 = 74%)
  compositions/b3-bff.html       (API gateway & BFF, parallel aggregate)
  compositions/b4-degrade.html   (graceful degradation, fallback to popular)
  compositions/b5-test.html      (fan-out testing, 1k in -> 30k internal, p50 vs p99)
  compositions/b6-cliff.html     (summary rules + teaser Sesi 23: REST, gRPC, GraphQL)
  index.html                     (parent timeline)
"""

import os, json, math, re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC1 = os.path.join(HERE, "..", "sesi-01-id")          # style + ambient source
LEAD = 0.15
W = json.load(open(os.path.join(HERE, "vo", "words-id.json"), encoding="utf-8"))
ORDER = ["b0_hook", "b1_net", "b2_tail", "b3_bff", "b4_degrade", "b5_test", "b6_cliff"]
LANG = "id"


def norm(s):
    return re.sub(r"[^\w]", "", s.lower())


CUES = {}


def at(beat, token, n=1, off=0.0):
    k = 0
    t_tgt = norm(token)
    for t, w in W[beat]["words"]:
        if norm(w) == t_tgt:
            k += 1
            if k == n:
                res = max(0.05, round(t - LEAD + off, 2))
                CUES[beat] = max(CUES.get(beat, 0.0), res)
                return res
    raise ValueError(f"Token {token!r} #{n} not in {beat} words: {[w for _, w in W[beat]['words']]}")


# ── shared shell pulled from the approved Sesi 01 build ───────────────
ref = open(os.path.join(SRC1, "compositions", "b0-hook.html"), encoding="utf-8").read()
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

SHELL = """<body>
<template data-composition-id="sup-sesi-22-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-22-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-22-@ID@']=tl;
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

MINT = "var(--mint)"
AMBER = "var(--amber)"
ROSE = "var(--rose)"
SLATE = "var(--slate)"
AX = "#2A3644"

# ── JS timeline helpers ──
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
    return (f'    <div style=\"position:absolute;top:70px;left:0;width:1080px;\">\n'
            f'      <div class=\"punch\" id=\"pl1\" style=\"opacity:0;\">{l1}</div>\n'
            f'      <div class=\"punch\" id=\"pl2\" style=\"opacity:0;margin-top:4px;color:{c2};\">{l2}</div></div>\n')


def pills(top, items):
    spans = "".join(f'<span id="{i}" class="pill" style="opacity:0;color:{c};border-color:{c};">{t}</span>'
                    for i, t, c in items)
    return (f'    <div style=\"position:absolute;top:{top}px;left:0;width:1080px;display:flex;'
            f'justify-content:center;gap:24px;\">{spans}</div>\n')


def card(id_, top, left, w, h, label, value, sub, color, vid=None):
    vid_attr = f' id="{vid}"' if vid else ""
    return (f'    <div id=\"{id_}\" class=\"node\" style=\"position:absolute;top:{top}px;left:{left}px;'
            f'width:{w}px;height:{h}px;opacity:0;\">\n'
            f'      <div class=\"lbl\">{label}</div>\n'
            f'      <div{vid_attr} style=\"font-size:60px;font-weight:800;color:{color};\">{value}</div>\n'
            f'      <div class=\"rs\">{sub}</div></div>\n')


def row2(id_, top, h, color, head, sub, right="", rid="", rcolor=MINT, fs=32):
    r = (f'<div id="{rid}" style="margin-left:auto;font-size:30px;font-weight:800;color:{rcolor};opacity:0;">{right}</div>'
         if right else "")
    return (f'    <div id=\"{id_}\" class=\"node row\" style=\"top:{top}px;height:{h}px;\">\n'
            f'<div class=\"chip\" style=\"background:{color};height:{h - 40}px;\"></div>\n'
            f'<div><div class=\"rt\" style=\"font-size:{fs}px;\">{head}</div><div class=\"rs\">{sub}</div></div>{r}</div>\n')


def metric(id_, top, text, unit, color, size=None, vid=None, cls="punch"):
    fs = f"font-size:{size}px;" if size else ""
    v = f' id="{vid}"' if vid else ""
    return (f'    <div id=\"{id_}\" style=\"position:absolute;top:{top}px;left:0;width:1080px;text-align:center;opacity:0;\">\n'
            f'      <div class=\"{cls}\"{v} style=\"color:{color};{fs}\">{text}</div>\n'
            f'      <div class=\"munit\" style=\"margin-top:14px;\">{unit}</div></div>\n')


def codebox(id_, top, text, color=SLATE):
    return (f'    <div id=\"{id_}\" class=\"node\" style=\"position:absolute;top:{top}px;left:90px;width:900px;height:96px;opacity:0;'
            f'display:flex;align-items:center;justify-content:center;box-sizing:border-box;\">\n'
            f'<div class=\"rt\" style=\"font-size:30px;color:{color};\">{text}</div></div>\n')


# ── Sesi 22 anchors: the spoken word each cue lands on (Whisper tokens) ──
AN = {
    "id": {
        "b0_hook": dict(
            pl2=("microservisies", 1),
            r0=("sesi", 1),
            r0v=("11", 1),
            r1=("dipecah", 1),
            r1v=("30", 1),
            r2=("john", 1),
            r2v=("klik", 1),
            met=("30", 2),
            p0=("panggilan", 1),
            p1=("belakang", 1),
        ),
        "b1_net": dict(
            pl2=("microservisis", 1),
            c0=("monolith", 1),
            c0v=("100", 1),
            c1=("jaringan", 1),
            c1v=("1", 1),
            met=("10", 1),
            p0=("nano", 1),
            p1=("mili", 1),
            p2=("hilang", 2),
        ),
        "b2_tail": dict(
            pl2=("amplification", 1),
            r1=("service", 1),
            r1v=("100", 1),
            cd=("peluangnya", 1),
            c0=("74", 1),
            c1=("26", 1),
            met=("pengunjung", 1),
            p0=("lambat", 2),
        ),
        "b3_bff": dict(
            pl2=("gateway", 1),
            cd=("bff", 1),
            r1=("john", 1),
            r1v=("30", 1),
            c0=("berurutan", 1),
            c0v=("300", 1),
            c1=("parallel", 2),
            c1v=("lambat", 1),
            p0=("paket", 1),
        ),
        "b4_degrade": dict(
            pl2=("degradation", 1),
            r0=("servis", 1),
            r0v=("jangan", 1),
            cd=("timeout", 1),
            r1=("bff", 1),
            r1v=("halamannya", 1),
            c0=("rekomendasi", 2),
            c1=("populer", 1),
            met=("belanja", 1),
        ),
        "b5_test": dict(
            pl2=("tester", 1),
            cd=("faktornya", 1),
            r1=("1000", 1),
            r1v=("luar", 1),
            r2=("30", 1),
            r2v=("dalam", 1),
            p0=("p50", 1),
            p1=("matiin", 1),
            met=("bug", 1),
        ),
        "b6_cliff": dict(
            pl2=("microservices", 1),
            p0=("fan", 1),
            p1=("parallel", 1),
            p2=("time", 1),
            p3=("fallback", 1),
            r1=("ngobrol", 1),
            r1v=("40", 1),
            cta=("sesi", 1),
            ctap=("rest", 1),
        ),
    },
}


def X(key):
    """Cue time for anchor `key` of the current beat `b` in the current VO language."""
    v = AN[LANG][b][key]
    return at(b, *((v,) if isinstance(v, str) else v))


# ── B0 · hook: 1 click -> 30 network calls ───────────────────────────
b = "b0_hook"
BEATS[b] = dict(
    file="b0-hook.html",
    body=title("ONE USER CLICK", "30 NETWORK CALLS", "var(--rose)")
    + row2("r0", 250, 130, ROSE, "MONOLITH BOTTLENECK", "1 team blocked by 11 others", "BLOCKED", "r0v", ROSE, 28)
    + row2("r1", 395, 130, MINT, "SPLIT TO MICROSERVICES", "each team owns one service", "30 SERVICES", "r1v", MINT, 28)
    + row2("r2", 540, 130, AMBER, "JOHN OPENS DASHBOARD", "one click triggers a hidden chain", "1 CLICK", "r2v", AMBER, 28)
    + metric("met", 730, "30 CALLS", "FIRED BEHIND A SINGLE USER CLICK", ROSE, 100, cls="metric")
    + pills(980, [("p0", "FAN-OUT EXPLOSION", ROSE), ("p1", "HIDDEN NETWORK LATENCY", AMBER)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#r0", X("r0"), 20) + FADE("#r0v", X("r0v"), 0.3)
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + FADE("#met", X("met"), 0.45) + SHAKE("#r2", X("met"))
    + POP("#p0", X("p0"), 14) + POP("#p1", X("p1"), 14)
)

# ── B1 · memory vs network: 100 ns vs 1 ms (10,000x slower) ───────────
b = "b1_net"
BEATS[b] = dict(
    file="b1-net.html",
    body=title("MEMORY VS NETWORK", "10,000x SLOWER", "var(--amber)")
    + card("c0", 260, 90, 435, 260, "MONOLITH IN-MEMORY", "100 ns", "local function call, 0 drops", MINT, vid="c0v")
    + card("c1", 260, 555, 435, 260, "MICROSERVICE RPC", "1 ms", "network hop over the wire", ROSE, vid="c1v")
    + metric("met", 590, "10,000&times;", "SLOWER OVER DATA CENTER NETWORK", ROSE, 105, cls="metric")
    + pills(840, [("p0", "LOCAL MEMORY: SAFE", MINT), ("p1", "NETWORK HOP: 1 ms", AMBER), ("p2", "PACKETS CAN DROP", ROSE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#c0", X("c0"), 20)
    + POP("#c1", X("c1"), 20)
    + FADE("#met", X("met"), 0.45) + SHAKE("#c1", X("met"))
    + POP("#p0", X("p0"), 14) + POP("#p1", X("p1"), 14) + POP("#p2", X("p2"), 14)
)

# ── B2 · tail latency: 0.99^30 = 74% (26% users hit slow) ─────────────
b = "b2_tail"
BEATS[b] = dict(
    file="b2-tail.html",
    body=title("TAIL LATENCY", "AMPLIFICATION", "var(--rose)")
    + row2("r1", 250, 130, SLATE, "EACH SERVICE SLA", "1 slow request in 100 calls", "p99 = 1%", "r1v", AMBER, 28)
    + codebox("cd", 395, "P(PAGE FAST) = 0.99 ^ 30 = 74%", AMBER)
    + card("c0", 520, 90, 435, 230, "ALL 30 FAST", "74%", "smooth page load", MINT)
    + card("c1", 520, 555, 435, 230, "AT LEAST 1 SLOW", "26%", "user waits for tail", ROSE)
    + metric("met", 800, "26% SLOW", "1 IN 4 USERS GETS A SLOW PAGE", ROSE, 100, cls="metric")
    + pills(1040, [("p0", "TAIL LATENCY AMPLIFICATION", ROSE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#cd", X("cd"), 16)
    + POP("#c0", X("c0"), 20) + POP("#c1", X("c1"), 20)
    + FADE("#met", X("met"), 0.45) + SHAKE("#c1", X("met"))
    + POP("#p0", X("p0"), 14)
)

# ── B3 · API gateway & BFF: parallel vs sequential (300 ms vs 10 ms) ───
b = "b3_bff"
BEATS[b] = dict(
    file="b3-bff.html",
    body=title("API GATEWAY & BFF", "PARALLEL AGGREGATE", "var(--mint)")
    + codebox("cd", 250, "BACKEND FOR FRONTEND (BFF) INGRESS", MINT)
    + row2("r1", 365, 130, MINT, "JOHN SENDS 1 REQUEST", "BFF fans out to 30 services downstream", "1 REQ", "r1v", MINT, 28)
    + card("c0", 520, 90, 435, 250, "SEQUENTIAL CALLS", "300 ms", "10 ms &times; 30 one by one", ROSE, vid="c0v")
    + card("c1", 520, 555, 435, 250, "PARALLEL CALLS", "10 ms", "only as slow as the slowest", MINT, vid="c1v")
    + pills(830, [("p0", "AGGREGATE 1 PACKET", MINT)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd", X("cd"), 16)
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#c0", X("c0"), 20)
    + POP("#c1", X("c1"), 20)
    + POP("#p0", X("p0"), 14)
)

# ── B4 · graceful degradation: timeout 100 ms -> fallback popular ─────
b = "b4_degrade"
BEATS[b] = dict(
    file="b4-degrade.html",
    body=title("GRACEFUL", "DEGRADATION", "var(--mint)")
    + codebox("cd", 250, "TIMEOUT = 100 ms ON DOWNSTREAM CALLS", AMBER)
    + row2("r0", 365, 130, ROSE, "SLOW RECOMMENDATION", "never let one slow service break the page", "TIMEOUT", "r0v", ROSE, 28)
    + row2("r1", 510, 130, MINT, "BFF RESPONDS ON TIME", "header, cart, products load normally", "200 OK", "r1v", MINT, 28)
    + card("c0", 665, 90, 435, 220, "AI RECOMMENDER", "TIMED OUT", "skipped after 100 ms", ROSE)
    + card("c1", 665, 555, 435, 220, "FALLBACK CONTENT", "POPULAR", "cached top products shown", MINT)
    + metric("met", 930, "PAGE LOADS", "JOHN SHOPS WITHOUT NOTICING DEGRADATION", MINT, 90, cls="metric"),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd", X("cd"), 16)
    + POP("#r0", X("r0"), 20) + FADE("#r0v", X("r0v"), 0.3)
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#c0", X("c0"), 20) + POP("#c1", X("c1"), 20)
    + FADE("#met", X("met"), 0.45)
)

# ── B5 · testing fan-out: 1,000 in -> 30,000 internal, p50 vs p99 ─────
b = "b5_test"
BEATS[b] = dict(
    file="b5-test.html",
    body=title("TESTING THE", "FAN-OUT FACTOR", "var(--rose)")
    + codebox("cd", 250, "FAN-OUT FACTOR: 1 : 30 INTERNAL MULTIPLIER", AMBER)
    + row2("r1", 365, 130, SLATE, "EXTERNAL TRAFFIC", "1,000 requests per second from users", "1,000/s", "r1v", SLATE, 28)
    + row2("r2", 510, 130, ROSE, "INTERNAL NETWORK LOAD", "30 calls triggered per request inside DC", "30,000/s", "r2v", ROSE, 28)
    + pills(670, [("p0", "COMPARE p50 vs p99", AMBER), ("p1", "KILL 3 SERVICES TEST", ROSE)])
    + metric("met", 790, "ARCHITECTURE BUG", "IF WHOLE PAGE DIES WHEN NON-CRITICAL FAILS", ROSE, 76, cls="metric"),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd", X("cd"), 16)
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + POP("#r2", X("r2"), 20) + FADE("#r2v", X("r2v"), 0.3)
    + POP("#p0", X("p0"), 14) + POP("#p1", X("p1"), 14)
    + FADE("#met", X("met"), 0.45) + SHAKE("#cd", X("met"))
)

# ── B6 · summary rules + teaser Sesi 23 (REST, gRPC, GraphQL) ────────
b = "b6_cliff"
BEATS[b] = dict(
    file="b6-cliff.html",
    body=title("FAN-OUT RULES", "FOR RESILIENCE", "var(--mint)")
    + pills(250, [("p0", "LIMIT DEPTH", SLATE), ("p1", "PARALLEL ASYNC", MINT)])
    + pills(335, [("p2", "STRICT TIMEOUT", AMBER), ("p3", "GRACEFUL FALLBACK", MINT)])
    + row2("r1", 430, 140, AMBER, "HOW DO SERVICES TALK?", "sending 40 columns when only 1 is needed", "40 &rarr; 1", "r1v", AMBER, 26)
    + metric("cta", 630, "NEXT &middot; SESSION 23", "REST &middot; gRPC &middot; GRAPHQL", MINT),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#p0", X("p0"), 14) + POP("#p1", X("p1"), 14)
    + POP("#p2", X("p2"), 14) + POP("#p3", X("p3"), 14)
    + POP("#r1", X("r1"), 20) + FADE("#r1v", X("r1v"), 0.3)
    + FADE("#cta", X("cta"), 0.5)
    + PULSE("#cta", X("ctap"))
)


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
    p = p.replace("SESSION 01 — WHERE DO 1,400 MILLISECONDS GO?", "SESSION 22 — MICROSERVICES, FAN-OUT & TAIL LATENCY")
    p = p.replace(">SESSION 01<", ">SESSION 22<").replace("SESSION 01", "SESSION 22")
    p = p.replace("</style>", EXTRA_CSS, 1)
    p = p.replace('data-composition-id="sup-sesi-01-id"', 'data-composition-id="sup-sesi-22-id"')
    p = p.replace("window.__timelines['sup-sesi-01-id']", "window.__timelines['sup-sesi-22-id']")
    p = re.sub(r'data-duration="143\.18"', f'data-duration="{total}"', p)
    p = p.replace("duration: 143.18", f"duration: {total}").replace("=> 143.18", f"=> {total}")
    p = re.sub(r"<!-- ╔.*?╝ -->", "<!-- SYSTEM UNDER PRESSURE · SESSION 22 · VO-ID · cues from Whisper word timestamps -->", p, flags=re.S)
    i, j = p.find('<div id="scene-b0"'), p.find("</div><!-- #root -->")
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n'
        f'       data-composition-id="sup-sesi-22-{t["id"]}"\n'
        f'       data-start="{t["start"]}" data-duration="{t["dur"]}" data-track-index="2"\n'
        f'       data-composition-src="compositions/{t["src"]}"\n'
        f'       style="position:absolute;top:180px;left:0;width:1080px;height:1660px;">\n'
        f'  </div>\n\n  '
        for t in timing)
    p = p[:i] + scenes + p[j:]
    for k, t in enumerate(timing):
        p = re.sub(r"(getElementById\('d%d'\), start:)[\d.]+" % k, lambda m: f"{m.group(1)}{t['start']}", p)
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(p)


if __name__ == "__main__":
    tm, total = build()
    build_parent(tm, total)
    for t in tm:
        pct = t["last_cue"] / t["vo"] * 100
        print(f'{t["id"]} start={t["start"]:6.2f}s win={t["dur"]:5.2f}s vo={t["vo"]:5.2f}s last_cue={t["last_cue"]:5.2f}s ({pct:.0f}%)')
    print("TOTAL:", total, "s")
