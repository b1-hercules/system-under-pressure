"""Sesi 24 ID visual builder: GSAP compositions (b0..b6) + index.html
Run: python _build.py
Outputs: compositions/b0-hook.html .. b6-cliff.html, index.html, timing.json
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
VO_WORDS = os.path.join(HERE, "vo", "words-id.json")
W = json.load(open(VO_WORDS, encoding="utf-8"))

ORDER = ["b0_hook", "b1_envoy", "b2_features", "b3_mesh", "b4_breaker", "b5_test", "b6_cliff"]

# Whisper anchor helper
def norm(s):
    return re.sub(r"[^\w]", "", s.lower())


def at(beat, token, n=1, off=0.0):
    k = 0
    t_tgt = norm(token)
    for item in W[beat]:
        if norm(item["word"]) == t_tgt:
            k += 1
            if k == n:
                res = round(item["start"] + off, 2)
                return res
    raise ValueError(f"Token {token!r} #{n} not in {beat} words")


# Reference shell pulled from sesi-23-id
SRC_REF = os.path.join(HERE, "..", "sesi-23-id")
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
if EXTRA_CSS not in HEAD:
    HEAD = HEAD.replace("</style>", EXTRA_CSS, 1)

SHELL = """<body>
<template data-composition-id="sup-sesi-24-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-sesi-24-@ID@" data-width="1080" data-height="1660"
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
  window.__timelines['sup-sesi-24-@ID@']=tl;
  function fmt(v){return Math.round(v).toLocaleString('en-US');}
  function count(sel,a,b,t,d,suf){var o={v:a},el=document.querySelector(sel);
    tl.fromTo(o,{v:a},{v:b,duration:d||1,ease:'power2.out',onUpdate:function(){el.textContent=fmt(o.v)+(suf||'');}},t);}
  function pop(sel,t,y){tl.fromTo(sel,{opacity:0,y:(y===undefined?24:y)},{opacity:1,y:0,duration:0.6,ease:'power4.out'},t);}\n  function pulse(sel,t){tl.to(sel,{scale:1.06,duration:0.35,yoyo:true,repeat:1,ease:'sine.inOut'},t);}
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
        p0=("30", 1),
        inventory=("inventory", 1),
        timeout=("time", 1),
        thread=("thread", 1),
        mati=("mati", 1),
        cascade=("cascade", 1),
    ),
    "b1_envoy": dict(
        envoy=("envoy", 1),
        l7=("l7", 1),
        east=("east", 1),
        k8s=("kubernetes", 1),
        sidecar=("sidecar", 1),
        grpc=("grpc", 1),
        kode=("kode", 1),
    ),
    "b2_features": dict(
        pertama=("pertama", 1),
        kedua=("kedua", 1),
        ketiga=("ketiga", 1),
        keempat=("keempat", 1),
        mtls=("mtls", 1),
    ),
    "b3_mesh": dict(
        mesh=("mesh", 1),
        dataplane=("plane", 1),
        controlplane=("control", 1),
        istiod=("istiod", 1),
        yamel=("yamel", 1),
        routing=("routing", 1),
    ),
    "b4_breaker": dict(
        breaker=("breaker", 1),
        gagal=("gagal", 1),
        buka=("membuka", 1),
        status503=("5", 1),
        alert=("alert", 1),
        recover=("recover", 1),
    ),
    "b5_test": dict(
        tester=("tester", 1),
        satu=("1", 1),
        slo=("slo", 1),
        dua=("2", 1),
        tiga=("3", 1),
        empat=("4", 2),
        cpu=("cpu", 1),
    ),
    "b6_cliff": dict(
        selamat=("menyelamatkan", 1),
        ratusan=("ratusan", 1),
        retry=("retry", 1),
        menutup=("menutup", 1),
        storm=("storm", 1),
        sesi25=("25", 1),
    )
}

def X(beat, key):
    v = AN[beat][key]
    return at(beat, *((v,) if isinstance(v, str) else v))

# ── B0 · hook: 1 slow service, entire system crashes ────────────────
b = "b0_hook"
BEATS[b] = dict(
    file="b0-hook.html",
    body=title("SATU LAYANAN LAMBAT", "SEMUA IKUT MATI", "var(--rose)")
    + codebox("cd0", 240, "30 MICROSERVICES &middot; TANPA PENJAGA JALUR", AMBER, 28)
    + row2("r1", 350, 120, ROSE, "SERVICE TIMEOUT: inventory-svc", "gagal merespons, semua pemanggil ikut menunggu", "TIMEOUT 504", "r1v", ROSE, 28)
    + f'''    <div id="chainbox" class="node" style="position:absolute;top:490px;left:90px;width:900px;padding:24px 28px;opacity:0;">
        <div style="font-size:22px;color:var(--dim);margin-bottom:12px;letter-spacing:1px;">CALL CHAIN DEPENDENCY:</div>
        <div class="gridbox">
          <div class="fieldpill" style="color:var(--dim);">api-gateway &rarr; OK</div>
          <div class="fieldpill" style="color:var(--amber);">order-service &rarr; WAITING</div>
          <div class="fieldpill" style="color:var(--amber);">payment-service &rarr; WAITING</div>
          <div id="f_inv" class="fieldpill" style="color:var(--rose);border-color:var(--rose);font-weight:800;background:rgba(201,115,115,0.15);">inventory-svc &rarr; TIMEOUT</div>
        </div>
      </div>\n'''
    + metric("met", 730, "CASCADE FAILURE", "THREAD POOL HABIS &middot; SISTEM MATI BERSAMAAN", ROSE, 84, cls="metric")
    + pills(880, [("p0", "30 LAYANAN", AMBER), ("p1", "THREAD EXHAUSTION", ROSE), ("p2", "SISTEM KOLAPS", ROSE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "p0"), 20)
    + POP("#r1", X(b, "inventory"), 20) + FADE("#r1v", X(b, "timeout"), 0.3)
    + POP("#chainbox", X(b, "timeout") + 0.5, 20)
    + SHAKE("#chainbox", X(b, "thread"))
    + FADE("#met", X(b, "mati"), 0.45)
    + POP("#p0", X(b, "p0"), 14) + POP("#p1", X(b, "thread"), 14) + POP("#p2", X(b, "cascade"), 14)
)

# ── B1 · envoy: L7 sidecar proxy per pod ────────────────────────────
b = "b1_envoy"
BEATS[b] = dict(
    file="b1-envoy.html",
    body=title("ENVOY &amp; SIDECAR", "L7 PROXY DI SETIAP POD", "var(--mint)")
    + codebox("cd0", 240, "POD ARCHITECTURE: 1 APP + 1 ENVOY SIDECAR", SLATE, 28)
    + card("c0", 350, 90, 435, 230, "APP CONTAINER", "LOCALHOST", "bicara HTTP biasa ke 127.0.0.1", MINT, vid="c0v")
    + card("c1", 350, 555, 435, 230, "ENVOY SIDECAR", "L7 PROXY", "urus HTTP/2, gRPC &amp; telemetri", MINT, vid="c1v")
    + row2("r1", 605, 120, MINT, "EAST-WEST TRAFFIC", "mengawal komunikasi antar layanan tanpa ubah kode", "ZERO CODE", "r1v", MINT, 28)
    + metric("met", 745, "1 PROXY / POD", "APLIKASI TIDAK TAHU ADA PROXY", MINT, 92, cls="metric")
    + pills(880, [("p0", "L7 PROXY", MINT), ("p1", "EAST-WEST", AMBER), ("p2", "ZERO CODE CHANGE", SLATE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "envoy"), 20)
    + POP("#c0", X(b, "l7"), 20) + POP("#c1", X(b, "east"), 20)
    + POP("#r1", X(b, "sidecar"), 20) + FADE("#r1v", X(b, "kode"), 0.3)
    + FADE("#met", X(b, "grpc"), 0.45)
    + POP("#p0", X(b, "l7"), 14) + POP("#p1", X(b, "east"), 14) + POP("#p2", X(b, "kode"), 14)
)

# ── B2 · features: 4 capabilities of envoy ──────────────────────────
b = "b2_features"
BEATS[b] = dict(
    file="b2-features.html",
    body=title("4 KEMAMPUAN ENVOY", "LOGIKA INFRA TANPA KODE APLIKASI", "var(--mint)")
    + row2("r0", 230, 105, AMBER, "1. RETRY DENGAN KUOTA", "hanya coba ulang error 503, cegah retry storm", "RETRY", "r0v", AMBER, 26)
    + row2("r1", 350, 105, MINT, "2. TIMEOUT HIERARKIS", "putus koneksi sebelum thread aplikasi terkuras", "TIMEOUT", "r1v", MINT, 26)
    + row2("r2", 470, 105, ROSE, "3. CIRCUIT BREAKER", "putus aliran saat upstream mulai sakit", "BREAKER", "r2v", ROSE, 26)
    + row2("r3", 590, 105, SLATE, "4. mTLS ZERO-TRUST", "enkripsi mutual TLS antar pod otomatis", "mTLS", "r3v", SLATE, 26)
    + metric("met", 725, "ZERO APPLICATION CODE", "SEMUA DIATUR LEWAT KONFIGURASI YAML", MINT, 84, cls="metric")
    + pills(880, [("p0", "RETRY", AMBER), ("p1", "TIMEOUT", MINT), ("p2", "BREAKER", ROSE), ("p3", "mTLS", SLATE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#r0", X(b, "pertama"), 20) + FADE("#r0v", X(b, "pertama") + 0.3, 0.3)
    + POP("#r1", X(b, "kedua"), 20) + FADE("#r1v", X(b, "kedua") + 0.3, 0.3)
    + POP("#r2", X(b, "ketiga"), 20) + FADE("#r2v", X(b, "ketiga") + 0.3, 0.3)
    + POP("#r3", X(b, "keempat"), 20) + FADE("#r3v", X(b, "mtls"), 0.3)
    + FADE("#met", X(b, "mtls") + 0.6, 0.45)
    + POP("#p0", X(b, "pertama"), 14) + POP("#p1", X(b, "kedua"), 14) + POP("#p2", X(b, "ketiga"), 14) + POP("#p3", X(b, "mtls"), 14)
)

# ── B3 · mesh: control plane vs data plane ──────────────────────────
b = "b3_mesh"
BEATS[b] = dict(
    file="b3-mesh.html",
    body=title("CONTROL vs DATA PLANE", "OTAK DAN OTOT SERVICE MESH", "var(--mint)")
    + codebox("cd0", 225, "ISTIOD (CONTROL PLANE) &rarr; CONFIG &rarr; ENVOY (DATA PLANE)", SLATE, 26)
    + card("c0", 335, 90, 900, 155, "CONTROL PLANE (ISTIOD)", "OTAK SISTEM", "mendistribusikan routing rules, timeout &amp; cert", AMBER, vid="c0v")
    + card("c1", 505, 90, 900, 155, "DATA PLANE (ENVOY)", "OTOT LAPANGAN", "memindahkan paket data &amp; eksekusi policy di pod", MINT, vid="c1v")
    + metric("met", 685, "1 CONFIG &middot; N SIDECAR", "UBAH SATU POLICY, RIBUAN ENVOY UPDATE OTOMATIS", MINT, 84, cls="metric")
    + pills(880, [("p0", "ISTIOD: OTAK", AMBER), ("p1", "ENVOY: OTOT", MINT), ("p2", "AUTO-SYNC", SLATE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "mesh"), 20)
    + POP("#c1", X(b, "dataplane"), 20)
    + POP("#c0", X(b, "controlplane"), 20)
    + FADE("#met", X(b, "yamel"), 0.45)
    + POP("#p0", X(b, "controlplane"), 14) + POP("#p1", X(b, "dataplane"), 14) + POP("#p2", X(b, "routing"), 14)
)

# ── B4 · breaker: circuit breaker in action ─────────────────────────
b = "b4_breaker"
BEATS[b] = dict(
    file="b4-breaker.html",
    body=title("CIRCUIT BREAKER", "ISOLASI ERROR DALAM 10 DETIK", "var(--rose)")
    + codebox("cd0", 240, "INVENTORY TIMEOUT 3x &rarr; CIRCUIT OPEN &rarr; 503 INSTAN", ROSE, 28)
    + f'''    <div id="stbox" class="node" style="position:absolute;top:350px;left:90px;width:900px;padding:26px 30px;opacity:0;">
        <div style="font-size:22px;color:var(--dim);margin-bottom:16px;letter-spacing:1px;">STATE MACHINE TRANSITION:</div>
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <div class="fieldpill" style="color:var(--mint);border-color:var(--mint);font-size:22px;padding:10px 18px;">CLOSED &middot; NORMAL</div>
          <div style="color:var(--dim);font-size:26px;">&rarr;</div>
          <div id="sp_open" class="fieldpill" style="color:var(--rose);border-color:var(--rose);font-weight:800;font-size:22px;padding:10px 18px;background:rgba(201,115,115,0.2);">OPEN &middot; 503</div>
          <div style="color:var(--dim);font-size:26px;">&rarr;</div>
          <div class="fieldpill" style="color:var(--amber);border-color:var(--amber);font-size:22px;padding:10px 18px;">HALF-OPEN &middot; TEST</div>
        </div>
      </div>\n'''
    + row2("r1", 510, 120, MINT, "ISOLASI KEGAGALAN", "layanan lain tetap hidup, inventory recover 2 menit", "ISOLATED", "r1v", MINT, 28)
    + metric("met", 660, "10s ALERT", "BUKAN 30 MENIT DOWNTIME SISTEM", MINT, 96, cls="metric")
    + pills(880, [("p0", "FAIL FAST 503", ROSE), ("p1", "ALERT 10 DETIK", AMBER), ("p2", "RECOVER 2 MENIT", MINT)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "breaker"), 20)
    + POP("#stbox", X(b, "gagal"), 20) + SHAKE("#stbox", X(b, "buka"))
    + POP("#r1", X(b, "status503"), 20) + FADE("#r1v", X(b, "status503") + 0.3, 0.3)
    + FADE("#met", X(b, "alert"), 0.45)
    + POP("#p0", X(b, "buka"), 14) + POP("#p1", X(b, "alert"), 14) + POP("#p2", X(b, "recover"), 14)
)

# ── B5 · test: 4 numbers before load test ───────────────────────────
b = "b5_test"
BEATS[b] = dict(
    file="b5-test.html",
    body=title("LENSA TESTER", "EMPAT ANGKA WAJIB DI ENVOY", "var(--rose)")
    + row2("r0", 230, 110, AMBER, "1. TIMEOUT PER PANGGILAN", "wajib di bawah SLO downstream (jangan 30s)", "<= SLO", "r0v", AMBER, 26)
    + row2("r1", 355, 110, MINT, "2. RETRY BUDGET", "maksimal 20% concurrent request, cegah domino", "MAX 20%", "r1v", MINT, 26)
    + row2("r2", 480, 110, ROSE, "3. CB THRESHOLD", "consecutiveGatewayErrors sebelum sirkuit buka", "THRESHOLD", "r2v", ROSE, 26)
    + row2("r3", 605, 110, SLATE, "4. SIDECAR RESOURCE LIMIT", "kunci alokasi CPU &amp; RAM per sidecar container", "CPU &amp; RAM", "r3v", SLATE, 26)
    + metric("met", 735, "AUDIT SEBELUM LOAD TEST", "JANGAN SAMPAI INFRASTRUKTUR MEMBUNUH SISTEM", ROSE, 80, cls="metric")
    + pills(880, [("p0", "TIMEOUT SLO", AMBER), ("p1", "RETRY BUDGET", MINT), ("p2", "THRESHOLD CB", ROSE), ("p3", "RESOURCE LIMIT", SLATE)]),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#r0", X(b, "satu"), 20) + FADE("#r0v", X(b, "slo"), 0.3)
    + POP("#r1", X(b, "dua"), 20) + FADE("#r1v", X(b, "dua") + 0.3, 0.3)
    + POP("#r2", X(b, "tiga"), 20) + FADE("#r2v", X(b, "tiga") + 0.3, 0.3)
    + POP("#r3", X(b, "empat"), 20) + FADE("#r3v", X(b, "cpu"), 0.3)
    + FADE("#met", X(b, "cpu") + 0.8, 0.45)
    + POP("#p0", X(b, "slo"), 14) + POP("#p1", X(b, "dua"), 14) + POP("#p2", X(b, "tiga"), 14) + POP("#p3", X(b, "cpu"), 14)
)

# ── B6 · cliff: retry storm teaser Sesi 25 ──────────────────────────
b = "b6_cliff"
BEATS[b] = dict(
    file="b6-cliff.html",
    body=title("PROTEKSI JALUR", "TETAP BISA KEBOBOLAN?", "var(--mint)", 66, 60)
    + codebox("cd0", 220, "CIRCUIT MENUTUP &rarr; RATUSAN KLIEN RETRY BERSAMAAN?", SLATE, 26)
    + pills(340, [("p0", "CIRCUIT BREAKER: AKTIF", MINT), ("p1", "mTLS: TERENKRIPSI", SLATE)])
    + pills(415, [("p2", "TAPI BAGAIMANA JIKA RIBUAN KLIEN RETRY SERENTAK?", AMBER)])
    + row2("r1", 505, 125, ROSE, "PERINGATAN BADAI RETRY", "klien serentak memukul downstream yang baru pulih", "COLLAPSE", "r1v", ROSE, 26)
    + metric("cta", 670, "NEXT &middot; SESI 25", "RETRY STORM &amp; CASCADING FAILURE", MINT, 86),
    tl="  tl.set('#pl1,#pl2',{opacity:1},0);\n"
    + POP("#cd0", X(b, "selamat"), 20)
    + POP("#p0", X(b, "selamat") + 0.3, 14) + POP("#p1", X(b, "selamat") + 0.3, 14)
    + POP("#p2", X(b, "ratusan"), 14)
    + POP("#r1", X(b, "retry"), 20) + FADE("#r1v", X(b, "menutup"), 0.3)
    + FADE("#cta", X(b, "storm"), 0.5)
    + PULSE("#cta", X(b, "sesi25"))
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
    
    total = round(timing[-1]["start"] + timing[-1]["dur"], 2)
    return timing, round(total, 2)


def build_parent(timing, total):
    ref_idx = open(os.path.join(SRC_REF, "index.html"), encoding="utf-8").read()
    p = ref_idx
    p = p.replace("SESSION 23 — REST, gRPC & GRAPHQL", "SESSION 24 — ENVOY & SERVICE MESH")
    p = p.replace(">SESSION 23<", ">SESSION 24<").replace("SESSION 23", "SESSION 24")
    p = p.replace('data-composition-id="sup-sesi-23-id"', 'data-composition-id="sup-sesi-24-id"')
    p = p.replace("window.__timelines['sup-sesi-23-id']", "window.__timelines['sup-sesi-24-id']")
    p = re.sub(r'data-duration="[\d.]+"', f'data-duration="{total}"', p)
    p = re.sub(r'duration:\s*[\d.]+', f'duration: {total}', p)
    p = re.sub(r'=>\s*[\d.]+', f'=> {total}', p)
    p = re.sub(r"<!-- SYSTEM UNDER PRESSURE.*?-->", "<!-- SYSTEM UNDER PRESSURE · SESSION 24 · VO-ID · cues from Whisper word timestamps -->", p, flags=re.S)
    
    # Replace scenes
    i = p.find('<div id="scene-b0"')
    root_close = p.rfind('</div><!-- #root -->')
    
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n'
        f'       data-composition-id="sup-sesi-24-{t["id"]}"\n'
        f'       data-start="{t["start"]}" data-duration="{t["dur"]}" data-track-index="2"\n'
        f'       data-composition-src="compositions/{ORDER[int(t["id"][1:])].replace("_", "-")}.html"\n'
        f'       style="position:absolute;top:180px;left:0;width:1080px;height:1660px;">\n'
        f'  </div>\n\n  '
        for t in timing)
    
    # Map filenames properly
    file_map = {
        "b0": "b0-hook.html",
        "b1": "b1-envoy.html",
        "b2": "b2-features.html",
        "b3": "b3-mesh.html",
        "b4": "b4-breaker.html",
        "b5": "b5-test.html",
        "b6": "b6-cliff.html"
    }
    scenes = "".join(
        f'<div id="scene-{t["id"]}" class="clip"\n'
        f'       data-composition-id="sup-sesi-24-{t["id"]}"\n'
        f'       data-start="{t["start"]}" data-duration="{t["dur"]}" data-track-index="2"\n'
        f'       data-composition-src="compositions/{file_map[t["id"]]}"\n'
        f'       style="position:absolute;top:180px;left:0;width:1080px;height:1660px;">\n'
        f'  </div>\n\n  '
        for t in timing)
        
    p = p[:i] + scenes + "\n" + p[root_close:]
    
    for k, t in enumerate(timing):
        p = re.sub(r"(getElementById\('d%d'\),\s*start:)[\\d.]+" % k, lambda m: f"{m.group(1)}{t['start']}", p)
        
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(p)
    print("Generated index.html")


if __name__ == "__main__":
    tm, total = build()
    build_parent(tm, total)
    print("TOTAL:", total, "s")
