"""Sesi 28 EN — pixel-screen floor.
The floor is a 36x28 signal grid. Each beat DRAWS its concept in the grid,
synced to the English voiceover.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_REF = "D:/SYSTEM-UNDER-PRESSURE/sup-hyperframes/sesi-28-en"

RAW = json.load(open(os.path.join(HERE, "vo", "words-en.json"), encoding="utf-8"))

def norm(s): return re.sub(r"[^\w]", "", str(s).lower())

def at(beat, token, n=1, off=0.0):
    k = 0; tgt = norm(token)
    for t, wd in RAW[beat]["words"]:
        if norm(wd) == tgt:
            k += 1
            if k == n:
                return round(t + off, 2)
    raise KeyError("anchor missing: %s/%s#%d" % (beat, token, n))

def dur(beat):
    return RAW[beat]["dur"]

# ---------- pixel grid ----------
CELL = 30
COLS, ROWS = 36, 28
FL_TOP, FL_LEFT = 452, 0
FL_W, FL_H = COLS * CELL, ROWS * CELL        # 1080 x 840

OFF   = "#101821"
DIMC  = "#1C2936"
INK   = "#D4B78A"
WHT   = "#E8E8E8"
ACC   = "#C97373"
MINT  = "#6EB8A6"
SLATE = "#7993A8"

def cid(r, c): return "T%d_%d" % (r, c)
ALL = [(r, c) for r in range(ROWS) for c in range(COLS)]

def sel(pred=None):
    if pred is None:
        return ",".join("#" + cid(r, c) for r, c in ALL)
    got = [(r, c) for r, c in ALL if pred(r, c)]
    return ",".join("#" + cid(r, c) for r, c in got) if got else "#__none__"

FONT = {
    "4": ["00010","00110","01010","10010","11111","00010","00010"],
    "2": ["01110","10001","00001","00010","00100","01000","11111"],
    "9": ["01110","10001","10001","01111","00001","00010","01100"],
    "0": ["01110","10001","10011","10101","11001","10001","01110"],
}

def digits(text, r0=7, c0=1, sc=2):
    got = []
    for k, ch in enumerate(text):
        pat = FONT[ch]
        for ry, row in enumerate(pat):
            for rx, bit in enumerate(row):
                if bit == "1":
                    for dy in range(sc):
                        for dx in range(sc):
                            r = r0 + ry * sc + dy
                            c = c0 + k * (5 * sc + sc) + rx * sc + dx
                            if 0 <= r < ROWS and 0 <= c < COLS:
                                got.append((r, c))
    return ",".join("#" + cid(r, c) for r, c in got)

def floor_html():
    rects = []
    for r, c in ALL:
        rects.append('<rect id="%s" x="%d" y="%d" width="%d" height="%d" fill="%s"/>'
                     % (cid(r, c), c * CELL + 2, r * CELL + 2, CELL - 4, CELL - 4, OFF))
    return ('<svg class="floor" viewBox="0 0 %d %d" width="%d" height="%d" '
            'shape-rendering="crispEdges" xmlns="http://www.w3.org/2000/svg">%s</svg>\n'
            '<div class="flabel" id="fl2"></div>'
            '<div class="fbar" id="fb"><i id="fbi"></i></div>'
            % (FL_W, FL_H, FL_W, FL_H, "".join(rects)))

def fit(word, max_px=131):
    long_ch = sum(1 for c in word if c in "MW")
    rest = len(word) - long_ch - word.count(" ")
    units = long_ch * 0.90 + rest * 0.615 + word.count(" ") * 0.34
    return int(min(max_px, 946.0 / max(units, 1.0) - 6))

def plate(eyebrow, word, fact, unit, fcol="var(--txt)"):
    fs = fit(word)
    return (
        '<div class="plate">\n'
        '  <div class="eyebrow" id="eb">%s</div>\n'
        '  <div class="giant" id="gw" style="font-size:%dpx;opacity:0;">%s</div>\n'
        '  <div class="rule" id="rl" style="transform:scaleX(0);"></div>\n'
        '  <div class="fact" id="fc" style="opacity:0;color:%s;">%s<span class="u">%s</span></div>\n'
        '</div>\n' % (eyebrow, fs, word, fcol, fact, unit)
    )

def OPEN(t_eyebrow=0.2):
    return ("  R('#eb',%s,0.5);\n"   % t_eyebrow +
            "  R('#gw',%s,0.7,26);\n" % round(t_eyebrow + 0.15, 2) +
            "  tl.fromTo('#rl',{scaleX:0},{scaleX:1,duration:0.9,ease:'power3.inOut'},%s);\n" % round(t_eyebrow + 0.5, 2))

def PAINT(selstr, color, t, d=0.4, each=0.004, frm="start"):
    return ("  tl.to('%s',{fill:'%s',duration:%s,ease:'power1.out',stagger:{each:%s,from:'%s'}},%s);\n"
            % (selstr, color, d, each, frm, t))

def LABEL(txt, t, y=640, x=64, color=INK, size=26):
    return "  LAB('#fl2','%s','%s',%d,%d,%d,%s);\n" % (txt, color, size, x, y, t)


# ---------- beats ----------
def beat_b0():
    left3 = sel(lambda r, c: c < 4)
    mid   = sel(lambda r, c: 4 <= c < 14)
    right = sel(lambda r, c: c >= 24)
    wall  = sel(lambda r, c: c >= 34)
    return dict(
        file="b0-hook.html",
        body=plate("THE DOOR HAS NO GUARD", "UNGUARDED",
                   "10,000 REQ / MIN &middot; ONE USER", "CAPACITY MEANT FOR THOUSANDS") + floor_html(),
        tl=(
            OPEN() +
            "  R('#fc',%s,0.6);\n" % at('b0_hook', 'server') +
            PAINT(left3, DIMC, at('b0_hook', 'fires') - 0.2, 0.35, 0.006, "start") +
            PAINT(mid, SLATE, at('b0_hook', '10'), 0.6, 0.006, "start") +
            LABEL("ONE USER &rarr; 10 000 / MIN", at('b0_hook', '10') + 0.3, 645, 64, INK, 26) +
            PAINT(right, DIMC, at('b0_hook', 'requests'), 0.7, 0.006, "start") +
            PAINT(sel(), ACC, at('b0_hook', 'drained') - 0.4, 0.9, 0.003, "start") +
            "  tl.to('#gw',{color:'%s',duration:0.5},%s);\n" % (ACC, at('b0_hook', 'drained')) +
            "  tl.to('#fc',{color:'%s',duration:0.5},%s);\n" % (ACC, at('b0_hook', 'drained')) +
            LABEL("CAPACITY FOR THOUSANDS: GONE", at('b0_hook', 'drained') + 0.3, 645, 64, ACC, 26) +
            PAINT(sel(), DIMC, at('b0_hook', 'limiter') - 0.3, 1.0, 0.003, "random") +
            "  tl.to('#gw',{color:'%s',duration:0.5},%s);\n" % (INK, at('b0_hook', 'limiter')) +
            "  tl.to('#fc',{color:'#E8E8E8',duration:0.5},%s);\n" % at('b0_hook', 'limiter') +
            PAINT(sel(lambda r, c: c in (1, 2)), WHT, at('b0_hook', 'bouncer'), 0.5, 0.03, "start") +
            LABEL("THE BOUNCER AT THE FRONT DOOR", at('b0_hook', 'bouncer'), 645, 64, WHT, 25) +
            PAINT(wall, WHT, at('b0_hook', 'refuse') - 0.2, 0.4, 0.02, "end") +
            LABEL("REFUSE THE FEW", at('b0_hook', 'refuse'), 645, 64, WHT, 28) +
            PAINT(sel(lambda r, c: c < 34), DIMC, at('b0_hook', 'many') - 0.2, 0.9, 0.004, "random") +
            "  tl.to('#gw',{color:'%s',duration:0.6},%s);\n" % (MINT, at('b0_hook', 'many')) +
            LABEL("KEEP THE MANY ALIVE", at('b0_hook', 'alive') - 0.4, 645, 64, MINT, 28)
        ),
    )


def beat_b1():
    left  = sel(lambda r, c: c < 17)
    right = sel(lambda r, c: c >= 19)
    seam  = sel(lambda r, c: c in (17, 18))
    return dict(
        file="b1-burst.html",
        body=plate("THE COUNTER RESETS AT :00", "BOUNDARY",
                   "100 @ :59 + 100 @ :01", "200 REQUESTS IN 2 SECONDS") + floor_html(),
        tl=(
            OPEN() +
            "  R('#fc',%s,0.6);\n" % at('b1_burst', 'Fixed') +
            PAINT(seam, DIMC, at('b1_burst', 'window'), 0.3, 0.01, "end") +
            PAINT(left, SLATE, at('b1_burst', '100'), 0.7, 0.010, "start") +
            LABEL(":59 &mdash; 100 SPENT", at('b1_burst', '100') + 0.4, 645, 64, SLATE, 26) +
            "  tl.to('#gw',{color:'%s',duration:0.4},%s);\n" % (ACC, at('b1_burst', 'flaw')) +
            "  tl.to('#fl2',{opacity:0,duration:0.25},%s);\n" % at('b1_burst', '59') +
            PAINT(right, SLATE, at('b1_burst', '01'), 0.7, 0.010, "start") +
            LABEL(":01 &mdash; ANOTHER 100", at('b1_burst', '01') + 0.2, 645, 64, SLATE, 26) +
            PAINT(left + "," + right, ACC, at('b1_burst', '200'), 0.45, 0.004, "edges") +
            "  tl.to('#fc',{color:'%s',scale:1.04,duration:0.35,yoyo:true,repeat:1},%s);\n" % (ACC, at('b1_burst', '200')) +
            LABEL("200 REQUESTS / 2 SECONDS", at('b1_burst', '200') + 0.3, 645, 64, ACC, 28) +
            PAINT(seam, WHT, at('b1_burst', 'boundary'), 0.3, 0.01, "start") +
            "  tl.to('#gw',{color:'%s',duration:0.5},%s);\n" % (WHT, at('b1_burst', 'boundary')) +
            LABEL("THE HOLE IS THE RESET ITSELF", at('b1_burst', 'burst') - 0.5, 645, 64, WHT, 24)
        ),
    )


def beat_b2():
    bucket = sel(lambda r, c: ((r in (5, 21)) and 12 <= c <= 24) or ((c in (12, 24)) and 5 <= r <= 21))
    inner  = sel(lambda r, c: 13 <= c <= 23 and 6 <= r <= 20)
    tok    = sel(lambda r, c: 17 <= c <= 19 and 8 <= r <= 20)
    req    = sel(lambda r, c: r in (12, 13) and 1 <= c <= 9)
    return dict(
        file="b2-token.html",
        body=plate("A BURST NEEDS PERMISSION", "TOKEN BUCKET", "REFILL &rarr; SPEND &rarr; DECIDE", "EMPTY BUCKET ANSWERS 429") + floor_html(),
        tl=(
            OPEN() +
            "  R('#fc',%s,0.6);\n" % at('b2_token', 'bucket') +
            PAINT(bucket, DIMC, at('b2_token', 'bucket'), 0.4, 0.006, "start") +
            PAINT(tok, INK, at('b2_token', 'fills'), 0.6, 0.06, "end") +
            LABEL("REFILL AT A CONSTANT RATE", at('b2_token', 'constant') - 0.3, 645, 64, INK, 25) +
            PAINT(req, WHT, at('b2_token', 'Each'), 0.3, 0.05, "start") +
            LABEL("EACH REQUEST TAKES ONE", at('b2_token', 'takes') - 0.2, 645, 64, WHT, 26) +
            "  tl.to('%s',{fill:'%s',duration:0.2},%s);\n" % (sel(lambda r, c: 17 <= c <= 19 and r == 8), OFF, at('b2_token', 'takes')) +
            "  tl.to('%s',{fill:'%s',duration:0.2},%s);\n" % (sel(lambda r, c: 17 <= c <= 19 and r == 9), OFF, at('b2_token', 'takes') + 0.4) +
            PAINT(sel(lambda r, c: 20 <= c <= 23 and 6 <= r <= 10), INK, at('b2_token', 'bursts'), 0.4, 0.01, "start") +
            LABEL("BURSTS PASS WHILE TOKENS LAST", at('b2_token', 'bursts') + 0.2, 645, 64, INK, 24) +
            "  tl.to('#gw',{color:'%s',duration:0.4},%s);\n" % (ACC, at('b2_token', 'run')) +
            PAINT(inner, OFF, at('b2_token', 'out') - 0.2, 0.5, 0.006, "random") +
            PAINT(bucket, ACC, at('b2_token', 'out') + 0.2, 0.5, 0.01, "end") +
            "  tl.to('%s',{fill:'%s',duration:0.45,ease:'power2.out',stagger:{each:0.006,from:'start'}},%s);\n"
            % (digits("429", 7, 1, 2), ACC, at('b2_token', '429') - 0.2) +
            "  tl.to('#fc',{color:'%s',duration:0.4},%s);\n" % (ACC, at('b2_token', '429')) +
            LABEL("429 TOO MANY REQUESTS", at('b2_token', '429') + 0.1, 645, 64, ACC, 28)
        ),
    )


def beat_b3():
    funnel = sel(lambda r, c: (r == 3 and 4 <= c <= 31) or (4 <= r <= 18 and abs(c - 17.5) <= (18 - (r - 4) * 0.9)))
    top    = sel(lambda r, c: 4 <= r <= 8 and 6 <= c <= 30)
    spout  = sel(lambda r, c: 16 <= c <= 19 and 19 <= r <= 21)
    stream = sel(lambda r, c: 16 <= c <= 19 and 22 <= r <= 27)
    return dict(
        file="b3-leaky.html",
        body=plate("A SURGE BECOMES A STREAM", "LEAKY BUCKET", "BURST IN &rarr; CONSTANT OUT", "ZERO SPIKES ON THE WAY OUT") + floor_html(),
        tl=(
            OPEN() +
            "  R('#fc',%s,0.6);\n" % at('b3_leaky', 'Leaky') +
            PAINT(funnel, DIMC, at('b3_leaky', 'Leaky'), 0.5, 0.006, "start") +
            PAINT(top, WHT, at('b3_leaky', 'arrive'), 0.8, 0.012, "random") +
            LABEL("IN: IRREGULAR BURSTS", at('b3_leaky', 'bursts') - 0.4, 645, 64, WHT, 26) +
            PAINT(spout, INK, at('b3_leaky', 'exit'), 0.35, 0.02, "start") +
            LABEL("OUT: FIXED RATE, LIKE A FAUCET", at('b3_leaky', 'faucet') - 1.2, 645, 64, INK, 24) +
            "  tl.fromTo('%s',{fill:'%s'},{fill:'%s',duration:0.55,ease:'none',repeat:8},%s);\n"
            % (stream, OFF, INK, at('b3_leaky', 'constant')) +
            PAINT(stream, INK, at('b3_leaky', 'constant'), 0.4, 0.02, "start") +
            PAINT(sel(lambda r, c: r <= 8), OFF, at('b3_leaky', 'result') - 0.4, 0.9, 0.006, "random") +
            "  tl.to('#gw',{color:'%s',duration:0.6},%s);\n" % (MINT, at('b3_leaky', 'smoothed')) +
            "  tl.to('#fc',{color:'%s',duration:0.6},%s);\n" % (MINT, at('b3_leaky', 'smoothed')) +
            LABEL("SMOOTHED. ZERO SPIKES.", at('b3_leaky', 'zero') - 0.3, 645, 64, MINT, 28)
        ),
    )


def beat_b4():
    edge = sel(lambda r, c: r in (1, 2, ROWS - 2, ROWS - 1) or c in (1, 2, COLS - 2, COLS - 1))
    hub  = sel(lambda r, c: 16 <= r <= 19 and 16 <= c <= 19)
    diag = sel(lambda r, c: abs((r - 17.5) - (c - 17.5)) < 1.05 or abs((r - 17.5) + (c - 17.5)) < 1.05)
    return dict(
        file="b4-redis.html",
        body=plate("EVERY GATEWAY READS THE SAME STATE", "ONE WRITER",
                   "MULTI-SERVER &rarr; REDIS &rarr; LUA", "0.5 ms &middot; NO RACE WINDOW") + floor_html(),
        tl=(
            OPEN() +
            "  R('#fc',%s,0.6);\n" % at('b4_redis', 'multi') +
            PAINT(edge, SLATE, at('b4_redis', 'multi'), 0.7, 0.004, "start") +
            PAINT(hub, DIMC, at('b4_redis', 'Redis') - 0.2, 0.4, 0.01, "center") +
            LABEL("STATE IN ONE PLACE: REDIS", at('b4_redis', 'Redis') - 0.3, 645, 64, SLATE, 26) +
            PAINT(diag, INK, at('b4_redis', 'Lua'), 0.7, 0.008, "center") +
            PAINT(hub, WHT, at('b4_redis', 'atomically'), 0.25, 0.01, "center") +
            LABEL("ONE LUA SCRIPT, ATOMIC", at('b4_redis', 'atomically'), 645, 64, WHT, 27) +
            "  tl.to('%s',{fill:'%s',duration:0.8,ease:'power2.inOut'},%s);\n" % (diag, DIMC, at('b4_redis', 'atomically') + 0.5) +
            "  tl.to('%s',{fill:'%s',duration:0.35},%s);\n" % (hub, MINT, at('b4_redis', '0') + 0.3) +
            LABEL("0.5 MILLISECONDS", at('b4_redis', '0'), 645, 64, MINT, 30) +
            "  tl.to('#gw',{scale:1.03,duration:0.5,transformOrigin:'left center'},%s);\n" % at('b4_redis', 'race') +
            PAINT(edge, SLATE, at('b4_redis', 'race'), 0.5, 0.004, "start") +
            LABEL("NO RACE ACROSS GATEWAYS", at('b4_redis', 'gateways') - 0.5, 645, 64, MINT, 26) +
            "  tl.to('#gw',{scale:1.0,duration:0.6},%s);\n" % at('b4_redis', 'gateways') +
            "  tl.to('#fc',{color:'%s',duration:0.5},%s);\n" % (MINT, at('b4_redis', 'gateways'))
        ),
    )


def beat_b5():
    dg   = digits("429", 7, 1, 2)
    bar  = sel(lambda r, c: r == 24 and 2 <= c <= 33)
    okr  = sel(lambda r, c: 26 <= r <= 27 and 4 <= c <= 31)
    return dict(
        file="b5-header.html",
        body=plate("A REFUSAL IS A CONTRACT", "SAY NO CLEARLY",
                   "429 &middot; RETRY-AFTER: 30", "X-RATELIMIT-REMAINING: 0") + floor_html(),
        tl=(
            OPEN() +
            "  R('#fc',%s,0.6);\n" % at('b5_header', 'reject') +
            "  tl.to('%s',{fill:'%s',duration:0.5,ease:'power2.out',stagger:{each:0.004,from:'start'}},%s);\n"
            % (dg, ACC, at('b5_header', '429') - 0.15) +
            LABEL("429 TOO MANY REQUESTS", at('b5_header', '429'), 645, 64, ACC, 28) +
            PAINT(bar, MINT, at('b5_header', 'retry'), 0.35, 0.008, "start") +
            LABEL("RETRY-AFTER: 30 SECONDS", at('b5_header', '30') - 0.4, 645, 64, MINT, 26) +
            "  tl.fromTo('#fb',{opacity:0},{opacity:1,duration:0.3},%s);\n" % at('b5_header', '30') +
            "  tl.fromTo('#fbi',{scaleX:1},{scaleX:0.12,duration:%s,ease:'none',transformOrigin:'left center'},%s);\n"
            % (round(at('b5_header', '200') - at('b5_header', '30'), 2), at('b5_header', '30')) +
            LABEL("CLIENT WAITS. NO RETRY STORM.", at('b5_header', 'waits'), 675, 64, WHT, 24) +
            "  tl.to('%s',{fill:'%s',duration:0.5,ease:'power2.inOut'},%s);\n" % (dg, OFF, at('b5_header', '200') - 0.2) +
            PAINT(okr, MINT, at('b5_header', '200') - 0.2, 0.4, 0.006, "start") +
            LABEL("200 OK", at('b5_header', '200') + 0.1, 645, 64, MINT, 30) +
            "  tl.to('#fc',{color:'%s',duration:0.5},%s);\n" % (MINT, at('b5_header', '200')) +
            PAINT(bar, DIMC, at('b5_header', 'Remaining') - 0.2, 0.6, 0.006, "end") +
            PAINT(okr, DIMC, at('b5_header', 'Remaining') - 0.2, 0.6, 0.006, "end") +
            "  tl.fromTo('#fbi',{scaleX:0.12},{scaleX:0,duration:0.8,ease:'power2.in'},%s);\n" % at('b5_header', 'Remaining') +
            LABEL("X-RATELIMIT-REMAINING: 0", at('b5_header', 'Quota') - 0.2, 645, 64, ACC, 26)
        ),
    )


def beat_b6():
    quiet = sel()
    noise = sel(lambda r, c: ((r * 7 + c * 13) % 11) < 4)
    ramp = ""
    t_ramp = at('b6_teaser', 'breaking')
    for i in range(10):
        rr = ROWS - 1 - i * 2
        tt = round(t_ramp + i * 0.22, 2)
        ss = sel(lambda r, c, R=rr: R - 1 <= r <= R and 13 <= c <= 22)
        ramp += "  tl.to('%s',{fill:'%s',duration:0.2,ease:'power1.out'},%s);\n" % (ss, ACC if i >= 8 else INK, tt)
    shaft = sel(lambda r, c: abs(c - 17.5) <= 2 or (r <= 8 and abs(c - 17.5) <= 2 + (8 - r) * 1.6))
    head  = sel(lambda r, c: r <= 8 and abs(c - 17.5) <= 2 + (8 - r) * 1.6)
    return dict(
        file="b6-teaser.html",
        body=plate("THE EDGE IS GUARDED. NOW THE INTERIOR.", "SESSION 29",
                   "LOAD TESTING &amp; CHAOS ENGINEERING", "FIND THE LIMIT BEFORE IT FINDS YOU") + floor_html(),
        tl=(
            OPEN() +
            "  R('#fc',%s,0.6);\n" % at('b6_teaser', 'shields') +
            PAINT(quiet, DIMC, 0.5, 0.5, 0.006, "start") +
            LABEL("THE OUTER GATE IS SHIELDED", at('b6_teaser', 'shields'), 645, 64, SLATE, 26) +
            PAINT(noise, WHT, at('b6_teaser', 'bot'), 0.7, 0.006, "random") +
            LABEL("BOT SWARMS &middot; TRAFFIC SPIKES", at('b6_teaser', 'swarms'), 645, 64, WHT, 24) +
            ramp +
            LABEL("LOAD RISES UNTIL IT BREAKS", at('b6_teaser', 'breaking'), 645, 64, INK, 24) +
            "  tl.to('#gw',{color:'%s',duration:0.4},%s);\n" % (ACC, at('b6_teaser', 'disaster') - 0.3) +
            PAINT(sel(lambda r, c: c in (6, 7, 28, 29) and r > 2), OFF, at('b6_teaser', 'disaster'), 0.5, 0.02, "start") +
            LABEL("FIND THE LIMIT BEFORE A CUSTOMER DOES", at('b6_teaser', 'disaster'), 645, 64, ACC, 23) +
            PAINT(sel(lambda r, c: not (abs(c - 17.5) <= 2 or (r <= 8 and abs(c - 17.5) <= 2 + (8 - r) * 1.6))), OFF,
                  at('b6_teaser', '29'), 0.6, 0.006, "random") +
            PAINT(shaft, MINT, at('b6_teaser', '29'), 0.55, 0.010, "end") +
            PAINT(head, MINT, at('b6_teaser', '29') + 0.3, 0.45, 0.010, "end") +
            "  tl.to('#gw',{color:'%s',duration:0.5},%s);\n" % (MINT, at('b6_teaser', '29')) +
            "  tl.to('#fc',{color:'%s',duration:0.5},%s);\n" % (MINT, at('b6_teaser', 'Load')) +
            LABEL("NEXT: LOAD TESTING &middot; CHAOS", at('b6_teaser', 'Chaos'), 645, 64, MINT, 26)
        ),
    )


FILES = ["b0-hook.html", "b1-burst.html", "b2-token.html", "b3-leaky.html",
         "b4-redis.html", "b5-header.html", "b6-teaser.html"]
ORDER = ["b0", "b1", "b2", "b3", "b4", "b5", "b6"]
MAKE = dict(b0=beat_b0, b1=beat_b1, b2=beat_b2, b3=beat_b3, b4=beat_b4, b5=beat_b5, b6=beat_b6)

from _shell import HEAD, SHELL


def build():
    os.makedirs(os.path.join(HERE, "compositions"), exist_ok=True)
    timing = json.load(open(os.path.join(HERE, "timing.json"), encoding="utf-8"))
    for i, bid in enumerate(ORDER):
        spec = MAKE[bid]()
        html = (HEAD + SHELL
                .replace("@ID@", bid)
                .replace("@N@", str(i + 1))
                .replace("@BODY@", spec["body"])
                .replace("@TL@", spec["tl"]))
        open(os.path.join(HERE, "compositions", spec["file"]), "w", encoding="utf-8").write(html)
        print("  %s %s  window=%s vo=%s" % (bid, spec["file"], timing[i]["dur"], timing[i]["vo"]))
    total = round(timing[-1]["start"] + timing[-1]["dur"], 2)
    return timing, total


def build_parent(timing, total):
    T = "%.2f" % total
    root_id = "sup-b28-en"
    dots = "\n".join(
        '    <div class="dot" id="d%d" style="width:18px;height:18px;border-radius:50%%;background:%s"></div>'
        % (k, "var(--amber)" if k == 0 else "rgba(255,255,255,0.12)") for k in range(len(timing)))
    scenes = "\n\n".join(
        '  <div id="scene-%s" class="clip"\n'
        '       data-composition-id="%s-%s"\n'
        '       data-start="%s" data-duration="%s" data-track-index="2"\n'
        '       data-composition-src="compositions/%s"\n'
        '       style="position:absolute;top:180px;left:0;width:1080px;height:1660px;">\n'
        '  </div>' % (t["id"], root_id, t["id"], t["start"], t["dur"], FILES[k])
        for k, t in enumerate(timing))
    dot_js = ",\n".join("  { el: document.getElementById('d%d'), start:%s }" % (k, t["start"]) for k, t in enumerate(timing))
    html = PARENT.replace("@ROOT@", root_id).replace("@TOTAL@", T) \
                 .replace("@DOTS@", dots).replace("@SCENES@", scenes).replace("@DOTJS@", dot_js)
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(html)
    assert "@@" not in html
    print("  index.html (%ss)" % T)


PARENT = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>SESSION 28 EN - RATE LIMITING, TOKEN BUCKET &amp; LEAKY BUCKET</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700;800&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<style>
  :root {
    --bg:#090D12; --panel:#0F1720; --panel2:#141E28;
    --border:#1C2936; --border2:#2B3D4F;
    --txt:#E8E8E8; --dim:#8A9BB0; --ink3:#5A6E7C;
    --mint:#6EB8A6; --amber:#D4B78A; --slate:#7993A8; --rose:#C97373;
  }
  *, *::before, *::after { box-sizing:border-box; margin:0; padding:0; }
  html, body { width:1080px; height:1920px; overflow:hidden; background:var(--bg); color:var(--txt);
    font-family:'JetBrains Mono', monospace; }
</style>
</head>
<body>
<!-- SUP-B28-EN - SESSION 28 - VO-EN - cues from word timestamps -->
<div id="root" data-composition-id="@ROOT@" data-start="0" data-duration="@TOTAL@" data-width="1080" data-height="1920">

  <div id="layer-grid" class="clip" data-start="0" data-duration="@TOTAL@" data-track-index="0"
       style="position:absolute;top:0;left:0;width:1080px;height:1920px;
              background-image:linear-gradient(rgba(121,147,168,0.035) 1px,transparent 1px),
                               linear-gradient(90deg,rgba(121,147,168,0.035) 1px,transparent 1px);
              background-size:80px 80px;"></div>

  <div id="layer-header" class="clip" data-start="0" data-duration="@TOTAL@" data-track-index="1"
       style="position:absolute;top:80px;left:80px;right:80px;display:flex;justify-content:space-between;align-items:center;">
    <span style="font-size:24px;font-weight:700;color:#1E2D3D;letter-spacing:0.05em">SYS // UNDER PRESSURE</span>
    <span style="font-size:24px;font-weight:700;color:var(--amber)">SESSION 28</span>
  </div>
  <div id="layer-rule" class="clip" data-start="0" data-duration="@TOTAL@" data-track-index="1"
       style="position:absolute;top:138px;left:80px;width:920px;height:2px;background:rgba(121,147,168,0.18);"></div>

  <div id="layer-dots" class="clip" data-start="0" data-duration="@TOTAL@" data-track-index="1"
       style="position:absolute;bottom:60px;left:0;width:1080px;display:flex;justify-content:center;gap:20px;">
@DOTS@
  </div>

@SCENES@

</div><!-- #root -->

<script>
const tl = gsap.timeline({ paused:true });
window.__timelines = window.__timelines || {};
window.__timelines['@ROOT@'] = tl;

const DOTS = [
@DOTJS@
];
DOTS.forEach((d, i) => {
  tl.call(() => {
    DOTS.forEach((x, j) => { x.el.style.background = (j === i) ? '#D4B78A' : 'rgba(255,255,255,0.12)'; });
  }, [], d.start + 0.01);
});
tl.to({}, { duration: @TOTAL@ }, 0);
window.__hyperframes = { seek: (frame) => tl.seek(frame / 30, false), duration: () => @TOTAL@, fps: 30 };
tl.play();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    tm, total = build()
    build_parent(tm, total)
