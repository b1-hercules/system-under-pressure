"""Sesi 23 ID visual builder: GSAP compositions (b0..b6) + index.html
Run: python _build.py
Outputs: compositions/b0-hook.html .. b6-cliff.html, index.html, timing.json
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
VO_WORDS = os.path.join(HERE, "vo", "words-id.json")
W = json.load(open(VO_WORDS, encoding="utf-8"))

ORDER = ["b0_hook", "b1_rest", "b2_grpc", "b3_graphql", "b4_combo", "b5_test", "b6_cliff"]

# Whisper anchor helper
def norm(s):
    return re.sub(r"[^\w]", "", s.lower())


def at(beat, token, n=1, off=0.0):
    k = 0
    t_tgt = norm(token)
    for t, w in W[beat]["words"]:
        if norm(w) == t_tgt:
            k += 1
            if k == n:
                res = round(t + off, 2)
                assert res <= W[beat]["dur"] + 0.5, f"Anchor {token!r} #{n} at {res}s exceeds {beat} dur {W[beat]['dur']}s"
                return res
    raise ValueError(f"Token {token!r} #{n} not in {beat} words")


# Reference shell pulled from sesi-22-id
SRC_REF = os.path.join(HERE, "..", "sesi-22-id")
ref = open(os.path.join(SRC_REF, "compositions", "b0-hook.html"), encoding="utf-8").read()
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
  .gridbox{display:grid;grid-template-columns:1fr 1fr;gap:12px;width:100%;}
  .fieldpill{background:rgba(255,255,255,0.03);border:1px solid var(--border);border-radius:8px;padding:8px 16px;font-size:20px;font-family:'JetBrains Mono',monospace;}
</style>"""
HEAD = HEAD.replace("</style>", EXTRA_CSS, 1)

SHELL = """<body>
<template data-composition-id="sup-sesi-23-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-23-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-23-@ID@']=tl;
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

# ── JS timeline helpers ──
def POP(sel, t, y=24):
    return f"  pop('{sel}',{t},{y});\n"

def PULSE(sel, t):
    return f"  pulse('{sel}',{t});\n"

def FADE(sel, t, d=0.5):
    return f"  tl.fromTo('{sel}',{{opacity:0}},{{opacity:1,duration:{d}}},{t});\n"

def COUNT(sel, a, b_, t, d=0.9, suf=""):
    return f"  count('{sel}',{a},{b_},{t},{d},'{suf}');\n"

def SHAKE(sel, t):
    return f"  tl.to('{sel}',{{x:10,duration:0.07,yoyo:true,repeat:5,ease:'sine.inOut'}},{t});\n"

# ── HTML helpers ──
def title(l1, l2, c2="var(--mint)", fs1=62, fs2=54):
    return (f'    <div style="position:absolute;top:60px;left:0;width:1080px;text-align:center;">\n'
            f'      <div class="punch" id="pl1" style="opacity:0;font-size:{fs1}px;">{l1}</div>\n'
            f'      <div class="punch" id="pl2" style="opacity:0;margin-top:6px;color:{c2};font-size:{fs2}px;">{l2}</div></div>\n')

def pills(top, items):
    spans = "".join(f'<span id="{i}" class="pill" style="opacity:0;color:{c};border-color:{c};">{t}</span>'
                    for i, t, c in items)
    return (f'    <div style="position:absolute;top:{top}px;left:0;width:1080px;display:flex;'
            f'justify-content:center;gap:20px;">{spans}</div>\n')

def card(id_, top, left, w, h, label, value, sub, color, vid=None):
    vid_attr = f' id="{vid}"' if vid else ""
    return (f'    <div id="{id_}" class="node" style="position:absolute;top:{top}px;left:{left}px;'
            f'width:{w}px;height:{h}px;opacity:0;">\n'
            f'      <div class="lbl">{label}</div>\n'
            f'      <div{vid_attr} style="font-size:52px;font-weight:800;color:{color};">{value}</div>\n'
            f'      <div class="rs">{sub}</div></div>\n')

def row2(id_, top, h, color, head, sub, right="", rid="", rcolor=MINT, fs=32):
    r = (f'<div id="{rid}" style="margin-left:auto;font-size:30px;font-weight:800;color:{rcolor};opacity:0;">{right}</div>'
         if right else "")
    return (f'    <div id="{id_}" class="node row" style="top:{top}px;height:{h}px;">\n'
            f'<div class="chip" style="background:{color};height:{h - 40}px;"></div>\n'
            f'<div><div class="rt" style="font-size:{fs}px;">{head}</div><div class="rs">{sub}</div></div>{r}</div>\n')

def metric(id_, top, text, unit, color, size=None, vid=None, cls="punch"):
    fs = f"font-size:{size}px;" if size else ""
    v = f' id="{vid}"' if vid else ""
    return (f'    <div id="{id_}" style="position:absolute;top:{top}px;left:0;width:1080px;text-align:center;opacity:0;">\n'
            f'      <div class="{cls}"{v} style="color:{color};{fs}">{text}</div>\n'
            f'      <div class="munit" style="margin-top:14px;">{unit}</div></div>\n')

def codebox(id_, top, text, color=SLATE, fs=30):
    return (f'    <div id="{id_}" class="node" style="position:absolute;top:{top}px;left:90px;width:900px;height:90px;opacity:0;'
            f'display:flex;align-items:center;justify-content:center;box-sizing:border-box;">\n'
            f'<div class="rt" style="font-size:{fs}px;color:{color};">{text}</div></div>\n')

# Anchors definition (verified Whisper tokens)
AN = {
    "b0_hook": dict(
        format=("format", 1),
        tier=("tier", 1),
        user=("user", 1),
        profil=("profil", 1),
        f40=("40", 1),
        bw=("bandwidth", 1),
        f39=("39", 1),
        trash=("sampah", 1),
    ),
    "b1_rest": dict(
        http=("http", 1),
        browser=("browser", 1),
        utuh=("utuh", 1),
        tier=("tier", 1),
        kelurahan=("kelurahan", 1),
        over=("overfetching", 1),
        endpoint=("endpointnya", 1),
        under=("underfetching", 1),
        nplus=("nplus", 1),
        satu=("1", 1),
    ),
    "b2_grpc": dict(
        grpc=("grpc", 1),
        kontrak=("kontrak", 1),
        proto=("proto", 1),
        biner=("biner", 1),
        jison=("jison", 1),
        http2=("http2", 1),
        three=("3", 1),
        kecil=("kecil", 1),
        kencang=("kencang", 1),
        biner2=("biner", 2),
        browser=("browser", 1),
        proksi=("proksi", 1),
        web=("web", 1),
    ),
    "b3_graphql": dict(
        klien=("klien", 1),
        query=("query", 1),
        over=("over", 1),
        jebak=("jebakannya", 1),
        res1=("resolver", 1),
        res2=("resolver", 2),
        sarang=("bersarang", 1),
        ribuan=("ribuan", 1),
        db=("database", 1),
    ),
    "b4_combo": dict(
        arsitektur=("arsitektur", 1),
        res=("res", 1),
        api=("api", 1),
        publik=("publik", 1),
        grpc=("grpc", 1),
        internal=("internal", 1),
        tipis=("tipis", 1),
        graphql=("graphql", 1),
        bff=("bff", 1),
        fleksibel=("fleksibel", 1),
    ),
    "b5_test": dict(
        tester=("tester", 1),
        audit=("audit", 1),
        pertama=("pertama", 1),
        payload=("payload", 1),
        ratio=("ratio", 1),
        kedua=("kedua", 1),
        pool=("pool", 1),
        storm=("storm", 1),
        ketiga=("ketiga", 1),
        depth=("kedalaman", 1),
        sarang=("bersarang", 1),
    ),
    "b6_cliff": dict(
        byte=("byte", 1),
        macet=("macet", 1),
        ngobrol=("ngobrol", 1),
        lintas=("lintas", 1),
        lambat=("lambat", 1),
        terseret=("terseret", 1),
        s24=("24", 1),
        envoy=("envoy", 1),
        mesh=("mesh", 1),
    )
}

def X(beat, key):
    v = AN[beat][key]
    return at(beat, *((v,) if isinstance(v, str) else v))

# ── B0 · hook: 1 field needed, 40 fields sent ───────────────────────
b = "b0_hook"
BEATS[b] = dict(
    file="b0-hook.html",
    body=title("SATU ANGKA DIBUTUHKAN", "40 FIELD DIKIRIM BALIK", "var(--rose)")
    + codebox("cd0", 240, "JOHN'S SERVICE ONLY NEEDS: loyalty_tier", AMBER, 28)
    + row2("r1", 350, 120, ROSE, "USER SERVICE SENDS ENTIRE ROW", "40 fields: id, name, email, address, avatar...", "40 FIELDS", "r1v", ROSE, 28)
    + f'''    <div id="gridbox" class="node" style="position:absolute;top:490px;left:90px;width:900px;padding:20px 28px;opacity:0;">
        <div class="gridbox">
          <div class="fieldpill" style="color:var(--dim);">id: 99182</div>
          <div class="fieldpill" style="color:var(--dim);">name: &quot;John Doe&quot;</div>
          <div class="fieldpill" style="color:var(--dim);">email: &quot;john@mail...&quot;</div>
          <div class="fieldpill" style="color:var(--dim);">address: &quot;Jl. Sudirman 45...&quot;</div>
          <div id="f_tier" class="fieldpill" style="color:var(--amber);border-color:var(--amber);font-weight:800;background:rgba(212,183,138,0.1);">loyalty_tier: &quot;GOLD&quot; &larr; BUTUH INI</div>
          <div class="fieldpill" style="color:var(--dim);">avatar_url: &quot;https:...&quot;</div>
          <div class="fieldpill" style="color:var(--dim);">login_at: &quot;2026-11-15&quot;</div>
          <div class="fieldpill" style="color:var(--rose);">...+33 FIELD LAINNYA</div>
        </div>
      </div>\n'''
    + metric("met", 730, "39 DIBUANG", "FIELD LANGSUNG MASUK TEMPAT SAMPAH", ROSE, 100, cls="metric")
    + pills(980, [("p0", "OVER-FETCHING", ROSE), ("p1", "BANDWIDTH TERBUANG", AMBER)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "format"), 20)
    + POP("#r1", X(b, "user"), 20) + FADE("#r1v", X(b, "profil"), 0.3)
    + POP("#gridbox", X(b, "f40"), 20)
    + PULSE("#f_tier", X(b, "tier"))
    + FADE("#met", X(b, "f39"), 0.45) + SHAKE("#gridbox", X(b, "trash"))
    + POP("#p0", X(b, "bw"), 14) + POP("#p1", X(b, "trash"), 14)
)

# ── B1 · REST: HTTP & JSON, Over-fetching & N+1 ─────────────────────
b = "b1_rest"
BEATS[b] = dict(
    file="b1-rest.html",
    body=title("REST: BAHASA SEMUA ORANG", "HTTP/1.1 &middot; JSON &middot; RESOURCE", "var(--mint)")
    + codebox("cd0", 240, "GET /users/991 &rarr; 200 OK (APPLICATION/JSON)", MINT, 26)
    + card("c0", 350, 90, 435, 230, "OVER-FETCHING", "1 KELURAHAN", "cuma butuh tier, dapat 40 field", ROSE, vid="c0v")
    + card("c1", 350, 555, 435, 230, "UNDER-FETCHING", "MASALAH N+1", "data kurang, panggil berulang kali", AMBER, vid="c1v")
    + metric("met", 610, "OVER &middot; UNDER", "DILEMA ENDPOINT FIXED DATA STRUCTURE", ROSE, 92, cls="metric")
    + pills(860, [("p0", "MUDAH DIBACA", MINT), ("p1", "OVER-FETCHING", ROSE), ("p2", "N+1 NETWORK HOPS", AMBER)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "http"), 20)
    + POP("#c0", X(b, "utuh"), 20)
    + POP("#c1", X(b, "endpoint"), 20)
    + FADE("#met", X(b, "under"), 0.45) + SHAKE("#c1", X(b, "nplus"))
    + POP("#p0", X(b, "browser"), 14) + POP("#p1", X(b, "over"), 14) + POP("#p2", X(b, "satu"), 14)
)

# ── B2 · gRPC: Strict contract & Binary HTTP/2 ──────────────────────
b = "b2_grpc"
BEATS[b] = dict(
    file="b2-grpc.html",
    body=title("gRPC: KONTRAK KETAT", "PROTOBUF &middot; BINER &middot; HTTP/2", "var(--mint)")
    + codebox("cd0", 240, "SCHEMA CONTRACT: user.proto &rarr; BINARY PAYLOAD", MINT, 26)
    + card("c0", 350, 90, 435, 230, "JSON REST", "1,200 B", "teks verbose, parsing lambat", ROSE, vid="c0v")
    + card("c1", 350, 555, 435, 230, "PROTOBUF gRPC", "340 B", "biner padat, serialisasi kilat", MINT, vid="c1v")
    + metric("met", 610, "3.5&times; LEBIH KECIL", "JAUH LEBIH KENCANG LEWAT HTTP/2", MINT, 98, cls="metric")
    + pills(860, [("p0", "KONTRAK KETAT", MINT), ("p1", "FORMAT BINER", AMBER), ("p2", "BUTUH WEB PROXY", ROSE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "proto"), 20)
    + POP("#c0", X(b, "jison"), 20)
    + POP("#c1", X(b, "biner"), 20)
    + FADE("#met", X(b, "three"), 0.45) + PULSE("#c1", X(b, "kencang"))
    + POP("#p0", X(b, "kontrak"), 14) + POP("#p1", X(b, "biner2"), 14) + POP("#p2", X(b, "proksi"), 14)
)

# ── B3 · GraphQL: Client-driven query vs Resolver N+1 ───────────────
b = "b3_graphql"
BEATS[b] = dict(
    file="b3-graphql.html",
    body=title("GRAPHQL: KLIEN MEMILIH", "QUERY TEPAT &middot; AWAS RESOLVER N+1", "var(--mint)")
    + codebox("cd0", 240, "QUERY: { user { loyalty_tier } } &rarr; PAS TANPA SISA", MINT, 26)
    + row2("r1", 350, 120, MINT, "ZERO OVER-FETCHING", "klien cuma minta apa yang dipakai di layar", "0 WASTE", "r1v", MINT, 28)
    + row2("r2", 490, 130, ROSE, "JEBAKAN: RESOLVER N+1", "query bersarang memicu ribuan hit database", "DB STORM", "r2v", ROSE, 28)
    + metric("met", 650, "RIBUAN QUERY", "DATABASE CRASH AKIBAT QUERY BERSARANG", ROSE, 92, cls="metric")
    + pills(890, [("p0", "KLIEN NENTUIN", MINT), ("p1", "PAS TANPA SISA", AMBER), ("p2", "OPTIMASI DATALOADER", ROSE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "klien"), 20)
    + POP("#r1", X(b, "query"), 20) + FADE("#r1v", X(b, "over"), 0.3)
    + POP("#r2", X(b, "jebak"), 20) + FADE("#r2v", X(b, "res1"), 0.3)
    + FADE("#met", X(b, "ribuan"), 0.45) + SHAKE("#r2", X(b, "db"))
    + POP("#p0", X(b, "klien"), 14) + POP("#p1", X(b, "over"), 14) + POP("#p2", X(b, "res2"), 14)
)

# ── B4 · Combo: Real-world 3-tier architecture ─────────────────────
b = "b4_combo"
BEATS[b] = dict(
    file="b4-combo.html",
    body=title("ARSITEKTUR NYATA", "TIGA PROTOKOL KERJA BARENG", "var(--mint)")
    + row2("r0", 240, 120, AMBER, "NORTH-SOUTH (PUBLIK)", "REST dipakai di Public API: semua sistem paham", "REST API", "r0v", AMBER, 28)
    + row2("r1", 380, 120, MINT, "EAST-WEST (INTERNAL)", "gRPC di jaringan internal: latensi super tipis", "gRPC MESH", "r1v", MINT, 28)
    + row2("r2", 520, 120, SLATE, "CLIENT LAYER (BFF)", "GraphQL di BFF melayani aplikasi mobile fleksibel", "GRAPHQL BFF", "r2v", SLATE, 28)
    + metric("met", 670, "3 PROTOKOL &middot; 1 SISTEM", "MASING-MASING DI TEMPAT TERBAIKNYA", MINT, 86, cls="metric")
    + pills(890, [("p0", "REST: PUBLIK", AMBER), ("p1", "gRPC: INTERNAL", MINT), ("p2", "GRAPHQL: MOBILE", SLATE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#r0", X(b, "res"), 20) + FADE("#r0v", X(b, "publik"), 0.3)
    + POP("#r1", X(b, "grpc"), 20) + FADE("#r1v", X(b, "internal"), 0.3)
    + POP("#r2", X(b, "graphql"), 20) + FADE("#r2v", X(b, "bff"), 0.3)
    + FADE("#met", X(b, "tipis"), 0.45) + PULSE("#r1", X(b, "tipis"))
    + POP("#p0", X(b, "publik"), 14) + POP("#p1", X(b, "internal"), 14) + POP("#p2", X(b, "fleksibel"), 14)
)

# ── B5 · Tester: 3 mandatory protocol audits ───────────────────────
b = "b5_test"
BEATS[b] = dict(
    file="b5-test.html",
    body=title("LENSA TESTER", "TIGA AUDIT PROTOKOL WAJIB", "var(--rose)")
    + row2("r0", 240, 115, AMBER, "1. UKUR PAYLOAD RATIO", "byte terpakai vs dibuang (waspada rasio 10:1)", "AUDIT #1", "r0v", AMBER, 26)
    + row2("r1", 375, 115, MINT, "2. gRPC CONNECTION POOL", "cek connection reuse, hindari connection storm", "AUDIT #2", "r1v", MINT, 26)
    + row2("r2", 510, 115, ROSE, "3. GRAPHQL QUERY DEPTH", "pasang batas kedalaman query agar server aman", "AUDIT #3", "r2v", ROSE, 26)
    + metric("met", 650, "AUDIT SEBELUM CRASH", "JANGAN BIARKAN NETWORK MEMBUNUH BACKEND", ROSE, 82, cls="metric")
    + pills(880, [("p0", "PAYLOAD RATIO", AMBER), ("p1", "CONNECTION POOL", MINT), ("p2", "QUERY DEPTH", ROSE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#r0", X(b, "pertama"), 20) + FADE("#r0v", X(b, "payload"), 0.3)
    + POP("#r1", X(b, "kedua"), 20) + FADE("#r1v", X(b, "pool"), 0.3)
    + POP("#r2", X(b, "ketiga"), 20) + FADE("#r2v", X(b, "depth"), 0.3)
    + FADE("#met", X(b, "storm"), 0.45) + SHAKE("#r2", X(b, "sarang"))
    + POP("#p0", X(b, "ratio"), 14) + POP("#p1", X(b, "pool"), 14) + POP("#p2", X(b, "depth"), 14)
)

# ── B6 · Cliff: format = cost & teaser Sesi 24 ──────────────────────
b = "b6_cliff"
BEATS[b] = dict(
    file="b6-cliff.html",
    body=title("FORMAT PROTOKOL", "MENENTUKAN BIAYA", "var(--mint)", 66, 60)
    + codebox("cd0", 220, "BYTES &middot; ROUND TRIPS &middot; BOTTLENECK", SLATE, 28)
    + pills(340, [("p0", "REST: PUBLIK & OVER-FETCH", AMBER), ("p1", "gRPC: CEPAT & BINER", MINT)])
    + pills(415, [("p2", "GRAPHQL: FLEKSIBEL & N+1", SLATE)])
    + row2("r1", 505, 125, AMBER, "SIAPA PENGATUR LALU LINTAS?", "kalau satu layanan lambat, yang lain terseret?", "SERVICE MESH", "r1v", AMBER, 26)
    + metric("cta", 670, "NEXT &middot; SESI 24", "ENVOY &amp; SERVICE MESH", MINT, 92),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "byte"), 20)
    + POP("#p0", X(b, "macet"), 14) + POP("#p1", X(b, "macet"), 14)
    + POP("#p2", X(b, "ngobrol"), 14)
    + POP("#r1", X(b, "lintas"), 20) + FADE("#r1v", X(b, "lambat"), 0.3)
    + FADE("#cta", X(b, "s24"), 0.5)
    + PULSE("#cta", X(b, "mesh"))
)

def build():
    os.makedirs(os.path.join(HERE, "compositions"), exist_ok=True)
    timing_file = os.path.join(HERE, "timing.json")
    timing = json.load(open(timing_file, encoding="utf-8"))
    
    for i, name in enumerate(ORDER):
        bid = f"b{i}"
        spec = BEATS[name]
        html = (HEAD + SHELL.replace("@ID@", bid).replace("@N@", str(i + 1))
                .replace("@BODY@", spec["body"]).replace("@AMB@", AMB.replace("var sd=233", f"var sd={233 + i*97}"))
                .replace("@PRE@", spec.get("pre", "")).replace("@TL@", spec["tl"]).replace("@TICK@", TICK))
        open(os.path.join(HERE, "compositions", spec["file"]), "w", encoding="utf-8").write(html)
        print(f"Generated compositions/{spec['file']}")
    
    total = timing[-1]["start"] + timing[-1]["dur"]
    return timing, round(total, 2)


def build_parent(timing, total):
    ref_idx = open(os.path.join(SRC_REF, "index.html"), encoding="utf-8").read()
    p = ref_idx
    p = p.replace("SESSION 22 — MICROSERVICES, FAN-OUT & TAIL LATENCY", "SESSION 23 — REST, gRPC & GRAPHQL")
    p = p.replace(">SESSION 22<", ">SESSION 23<").replace("SESSION 22", "SESSION 23")
    p = p.replace('data-composition-id="sup-sesi-22-id"', 'data-composition-id="sup-sesi-23-id"')
    p = p.replace("window.__timelines['sup-sesi-22-id']", "window.__timelines['sup-sesi-23-id']")
    p = re.sub(r'data-duration="[\d.]+"', f'data-duration="{total}"', p)
    p = re.sub(r'duration:\s*[\d.]+', f'duration: {total}', p)
    p = re.sub(r'=>\s*[\d.]+', f'=> {total}', p)
    p = re.sub(r"<!-- SYSTEM UNDER PRESSURE.*?-->", "<!-- SYSTEM UNDER PRESSURE · SESSION 23 · VO-ID · cues from Whisper word timestamps -->", p, flags=re.S)
    
    # Replace scenes
    i = p.find('<div id="scene-b0"')
    j = p.find('</div>\n\n</div><!-- #root -->')
    if j == -1:
        j = p.find('</div><!-- #root -->')
        
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n'
        f'       data-composition-id="sup-sesi-23-{t["id"]}"\n'
        f'       data-start="{t["start"]}" data-duration="{t["dur"]}" data-track-index="2"\n'
        f'       data-composition-src="compositions/{t["src"]}"\n'
        f'       style="position:absolute;top:180px;left:0;width:1080px;height:1660px;">\n'
        f'  </div>\n\n  '
        for t in timing)
    
    # Replace the scenes block
    # Find start of scene-b0 and end before closing of root
    root_close = p.rfind('</div><!-- #root -->')
    if root_close != -1:
        p = p[:i] + scenes + "\n" + p[root_close:]
    
    for k, t in enumerate(timing):
        p = re.sub(r"(getElementById\('d%d'\),\s*start:)[\\d.]+" % k, lambda m: f"{m.group(1)}{t['start']}", p)
        
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(p)
    print("Generated index.html")


if __name__ == "__main__":
    tm, total = build()
    build_parent(tm, total)
    for t in tm:
        pct = t["last_cue"] / t["vo"] * 100
        print(f'{t["id"]} start={t["start"]:6.2f}s win={t["dur"]:5.2f}s vo={t["vo"]:5.2f}s last_cue={t["last_cue"]:5.2f}s ({pct:.0f}%)')
    print("TOTAL:", total, "s")
