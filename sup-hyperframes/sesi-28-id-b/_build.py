"""Sesi 28 Versi B — pixel-screen floor.
The floor is a 36x28 signal grid. Each beat DRAWS its concept in the grid,
synced to the voiceover. Text carries the label; the grid carries the idea.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_REF = "D:/SYSTEM-UNDER-PRESSURE/sup-hyperframes/sesi-28-id"

WORDS = json.load(open(os.path.join(HERE, "vo", "words-id.json"), encoding="utf-8"))

def norm(s): return re.sub(r"[^\w]", "", s.lower())

def at(beat, token, n=1, off=0.0):
    k = 0; tgt = norm(token)
    for item in WORDS.get(beat, []):
        if norm(item["word"]) == tgt:
            k += 1
            if k == n:
                return round(item["start"] + off, 2)
    raise KeyError("anchor missing: %s/%s#%d" % (beat, token, n))

# ---------- pixel grid ----------
CELL = 30
COLS, ROWS = 36, 28
FL_TOP, FL_LEFT = 452, 0
FL_W, FL_H = COLS * CELL, ROWS * CELL        # 1080 x 840  -> bottom 1292

OFF  = "#101821"
DIMC = "#1C2936"
INK  = "#D4B78A"
WHT  = "#E8E8E8"
ACC  = "#C97373"
MINT = "#6EB8A6"
SLATE= "#7993A8"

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
    "2 ": ["01110","10001","00001","00010","00100","01000","11111"],
}

def digits(text, r0=7, c0=1, sc=2):
    """Return selector for cells forming the given digits."""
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
            '<div class="flabel" id="fl1"></div><div class="flabel" id="fl2"></div>\n'
            '<div class="fbar" id="fb"><i id="fbi"></i></div>' % (FL_W, FL_H, FL_W, FL_H, "".join(rects)))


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


# ---------- helpers for timeline strings ----------
def PAINT(selstr, color, t, d=0.4, each=0.004, frm="start"):
    return ("  tl.to('%s',{fill:'%s',duration:%s,ease:'power1.out',stagger:{each:%s,from:'%s'}},%s);\n"
            % (selstr, color, d, each, frm, t))

def WAVE(selstr, color, t, d=0.5, each=0.010, frm="start"):
    return PAINT(selstr, color, t, d, each, frm)

def LABEL(txt, t, y=640, x=64, color=INK, size=26):
    return "  LAB('#fl2','%s','%s',%d,%d,%d,%s);\n" % (txt, color, size, x, y, t)

def BAR(t, d, color=MINT):
    return ("  tl.fromTo('#fb',{opacity:0},{opacity:1,duration:0.3},%s);\n"
            "  tl.fromTo('#fbi',{scaleX:1},{scaleX:0,duration:%s,ease:'none',transformOrigin:'left center'},%s);\n"
            % (t, d, t))


# ---------- beats ----------
def beat_b0():
    allsel = sel()
    # flood from left edge: ordered by column so it sweeps right
    left3 = sel(lambda r, c: c < 4)
    mid   = sel(lambda r, c: 4 <= c < 14)
    right = sel(lambda r, c: c >= 24)
    wall  = sel(lambda r, c: c == 34 or c == 35)
    return dict(
        file="b0-unarmed.html",
        body=plate("THE EDGE HAS NO DOOR", "UNGUARDED",
                   "10,000 REQ / MIN &middot; ONE SOURCE", "NOBODY IS REFUSED") + floor_html(),
        tl=(
            "  R('#eb',0.2,0.5);\n"
            "  R('#gw',0.35,0.7,26);\n"
            "  tl.fromTo('#rl',{scaleX:0},{scaleX:1,duration:0.9,ease:'power3.inOut'},0.7);\n"
            "  R('#fc',%s,0.6);\n" % at('b0_hook','10') +
            WAVE(left3, DIMC, at('b0_hook','satu') - 0.3, 0.4, 0.006, "start") +
            WAVE(mid,   SLATE, at('b0_hook','ribu') - 0.1, 0.7, 0.006, "start") +
            WAVE(right, DIMC, at('b0_hook','request'), 0.8, 0.006, "start") +
            LABEL("10 000 / MIN", at('b0_hook','capasitas') if False else at('b0_hook','kapasitas'), 645, 64, ACC, 28) +
            "  tl.to('#gw',{color:'%s',duration:0.6},%s);\n" % (ACC, at('b0_hook','habis')) +
            "  tl.to('#fc',{color:'%s',duration:0.6},%s);\n" % (ACC, at('b0_hook','habis')) +
            PAINT(allsel, ACC, at('b0_hook','habis') + 0.2, 0.9, 0.003, "start") +
            "  tl.to('#gw',{color:'%s',duration:0.5},%s);\n" % (INK, at('b0_hook','satpam')) +
            "  tl.to('#fc',{color:'#E8E8E8',duration:0.5},%s);\n" % at('b0_hook','satpam') +
            LABEL("ONE GUARD AT THE OUTER DOOR", at('b0_hook','satpam') + 0.4, 645, 64, INK, 26) +
            # the guard wall goes up
            PAINT(wall, WHT, at('b0_hook','menolak') - 0.2, 0.35, 0.02, "end") +
            LABEL("REFUSE THE FEW TO KEEP THE MANY", at('b0_hook','menolak'), 645, 64, INK, 26) +
            # majority survives: everything except the wall goes quiet
            PAINT(sel(lambda r, c: c < 34), DIMC, at('b0_hook','mayoritas') + 0.9, 1.0, 0.004, "random") +
            "  tl.to('#gw',{color:'%s',duration:0.7},%s);\n" % (MINT, at('b0_hook','mayoritas') + 1.4) +
            LABEL("MOST STAY UP. THE STORM DOES NOT LAND.", at('b0_hook','tetap'), 645, 64, MINT, 24)
        ),
    )


def beat_b1():
    left  = sel(lambda r, c: c < 17)
    right = sel(lambda r, c: c >= 19)
    seam  = sel(lambda r, c: c in (17, 18))
    return dict(
        file="b1-seam.html",
        body=plate("THE COUNTER RESETS AT :00", "BOUNDARY", "100 @ :59 + 100 @ :01", "200 REQUESTS IN 2 SECONDS") + floor_html(),
        tl=(
            "  R('#eb',0.2,0.5);\n"
            "  R('#gw',0.35,0.7,26);\n"
            "  tl.fromTo('#rl',{scaleX:0},{scaleX:1,duration:0.9,ease:'power3.inOut'},0.7);\n"
            "  R('#fc',%s,0.6);\n" % at('b1_burst','fixed') +
            PAINT(seam, DIMC, at('b1_burst','counter'), 0.3, 0.01, "end") +
            # limit line: 100 per minute = only the left column of cells may light
            PAINT(left, SLATE, at('b1_burst','100'), 0.7, 0.010, "start") +
            LABEL(":59  —  100 SPENT", at('b1_burst','100') + 0.5, 645, 64, SLATE, 26) +
            # window flips at :00, counter resets -> right half lights too
            "  tl.to('#fl1',{opacity:0,duration:0.25},%s);\n" % at('b1_burst','59') +
            PAINT(right, SLATE, at('b1_burst','01'), 0.7, 0.010, "start") +
            LABEL(":01  —  ANOTHER 100", at('b1_burst','01') + 0.3, 645, 64, SLATE, 26) +
            # both lit at once: 200 in 2 seconds
            PAINT(left + "," + right, ACC, at('b1_burst','200'), 0.45, 0.004, "edges") +
            "  tl.to('#fc',{color:'%s',scale:1.04,duration:0.35,yoyo:true,repeat:1},%s);\n" % (ACC, at('b1_burst','200')) +
            LABEL("200 REQUESTS  /  2 SECONDS", at('b1_burst','200') + 0.4, 645, 64, ACC, 28) +
            "  tl.to('#gw',{color:'%s',duration:0.4},%s);\n" % (ACC, at('b1_burst','menghantam')) +
            # the seam itself is the hole
            "  tl.to('%s',{fill:'%s',duration:0.3},%s);\n" % (seam, WHT, at('b1_burst','boundary')) +
            "  tl.to('#gw',{color:'%s',duration:0.6},%s);\n" % (INK, at('b1_burst','burst')) +
            LABEL("THE HOLE IS THE RESET ITSELF", at('b1_burst','boundary') + 0.2, 645, 64, WHT, 24)
        ),
    )


def beat_b2():
    # bucket outline: rows 5..21, cols 12..24
    bucket = sel(lambda r, c: ((r in (5, 21)) and 12 <= c <= 24) or ((c in (12, 24)) and 5 <= r <= 21))
    inner  = sel(lambda r, c: 13 <= c <= 23 and 6 <= r <= 20)
    tok    = sel(lambda r, c: 17 <= c <= 19 and 14 <= r <= 20)      # a 3x7 column of tokens inside
    tok_hi = sel(lambda r, c: 17 <= c <= 19 and r == 14)
    req    = sel(lambda r, c: r in (12, 13) and 1 <= c <= 9)
    empty  = sel()
    return dict(
        file="b2-bucket.html",
        body=plate("A BURST NEEDS PERMISSION", "TOKEN BUCKET", "REFILL &rarr; SPEND &rarr; DECIDE", "EMPTY BUCKET ANSWERS 429") + floor_html(),
        tl=(
            "  R('#eb',0.2,0.5);\n"
            "  R('#gw',0.35,0.7,26);\n"
            "  tl.fromTo('#rl',{scaleX:0},{scaleX:1,duration:0.9,ease:'power3.inOut'},0.7);\n"
            "  R('#fc',%s,0.6);\n" % at('b2_token','token') +
            PAINT(bucket, DIMC, at('b2_token','ember'), 0.35, 0.006, "start") +
            # refill: tokens appear bottom-up
            PAINT(tok, INK, at('b2_token','diisi'), 0.6, 0.08, "end") +
            LABEL("REFILL 8 / MIN", at('b2_token','diisi') + 0.3, 645, 64, INK, 26) +
            # requests arrive from the left
            PAINT(req, WHT, at('b2_token','request'), 0.35, 0.05, "start") +
            # each request eats one token, top down
            "  tl.to('%s',{fill:'%s',duration:0.2},%s);\n" % (sel(lambda r, c: 17 <= c <= 19 and r == 14), OFF, at('b2_token','mengambil')) +
            "  tl.to('%s',{fill:'%s',duration:0.2},%s);\n" % (sel(lambda r, c: 17 <= c <= 19 and r == 15), OFF, at('b2_token','satu')) +
            "  tl.to('%s',{fill:'%s',duration:0.2},%s);\n" % (sel(lambda r, c: 17 <= c <= 19 and r in (16,17,18)), OFF, at('b2_token','tersedia')) +
            LABEL("1 REQUEST = 1 TOKEN", at('b2_token','satu'), 645, 64, WHT, 26) +
            # burst is allowed while tokens last
            PAINT(sel(lambda r, c: 20 <= c <= 23 and 6 <= r <= 10), INK, at('b2_token','burst'), 0.4, 0.01, "start") +
            LABEL("BURST ALLOWED WHILE TOKENS LAST", at('b2_token','burst') + 0.2, 645, 64, INK, 24) +
            # empty
            "  tl.to('#gw',{color:'%s',duration:0.4},%s);\n" % (ACC, at('b2_token','habis')) +
            PAINT(inner, OFF, at('b2_token','habis'), 0.5, 0.006, "random") +
            PAINT(bucket, ACC, at('b2_token','habis') + 0.2, 0.5, 0.01, "end") +
            LABEL("TOKENS GONE", at('b2_token','habis') + 0.3, 645, 64, ACC, 26) +
            # 429 drawn across the grid
            PAINT(empty, OFF, at('b2_token','menjawab'), 0.3, 0.002, "random") +
            "  tl.to('%s',{fill:'%s',duration:0.45,ease:'power2.out',stagger:{each:0.006,from:'start'}},%s);\n"
            % (digits("429", 7, 1, 2), ACC, at('b2_token','4') + 0.2) +
            "  tl.to('#fc',{color:'%s',duration:0.4},%s);\n" % (ACC, at('b2_token','4')) +
            LABEL("429 TOO MANY REQUESTS", at('b2_token','229'), 645, 64, ACC, 28)
        ),
    )


def beat_b3():
    funnel = sel(lambda r, c: (r in (3,) and 4 <= c <= 31) or (r >= 4 and r <= 18 and abs(c - 17.5) <= (18 - (r - 4) * 0.9)))
    top    = sel(lambda r, c: 4 <= r <= 8 and 6 <= c <= 30)
    spout  = sel(lambda r, c: 16 <= c <= 19 and 19 <= r <= 24)
    stream = sel(lambda r, c: 16 <= c <= 19 and 22 <= r <= 27)
    rest   = sel(lambda r, c: not ((r in (3,) and 4 <= c <= 31) or (4 <= r <= 18 and abs(c - 17.5) <= (18 - (r - 4) * 0.9))))
    return dict(
        file="b3-leak.html",
        body=plate("A SURGE BECOMES A STREAM", "LEAKY BUCKET", "BURST IN &rarr; CONSTANT OUT", "OUTFLOW RATE NEVER SPIKES") + floor_html(),
        tl=(
            "  R('#eb',0.2,0.5);\n"
            "  R('#gw',0.35,0.7,26);\n"
            "  tl.fromTo('#rl',{scaleX:0},{scaleX:1,duration:0.9,ease:'power3.inOut'},0.7);\n"
            "  R('#fc',%s,0.6);\n" % at('b3_leaky','liki') +
            PAINT(funnel, DIMC, at('b3_leaky','bucket'), 0.5, 0.006, "start") +
            # burst arrives irregular
            PAINT(top, WHT, at('b3_leaky','masuk'), 0.9, 0.012, "random") +
            LABEL("IN: IRREGULAR", at('b3_leaky','tidak'), 645, 64, WHT, 26) +
            # constant outflow: one segment drops, repeats
            PAINT(spout, INK, at('b3_leaky','keluar'), 0.4, 0.02, "start") +
            "  tl.fromTo('%s',{fill:'%s'},{fill:'%s',duration:0.55,ease:'none',repeat:9},%s);\n"
            % (stream, OFF, INK, at('b3_leaky','konstan')) +
            PAINT(stream, INK, at('b3_leaky','konstan') + 0.1, 0.4, 0.02, "start") +
            LABEL("OUT: CONSTANT", at('b3_leaky','konstan'), 645, 64, INK, 26) +
            "  tl.to('#gw',{color:'%s',duration:0.6},%s);\n" % (INK, at('b3_leaky','keran')) +
            "  tl.to('#fc',{color:'%s',duration:0.6},%s);\n" % (WHT, at('b3_leaky','keran')) +
            # smooth result: everything settles, only the stream pulses
            PAINT(sel(lambda r, c: r <= 8), OFF, at('b3_leaky','sangat'), 1.0, 0.006, "random") +
            "  tl.to('%s',{fill:'%s',duration:1.1,ease:'power2.inOut'},%s);\n" % (rest, OFF, at('b3_leaky','sangat')) +
            "  tl.to('#gw',{color:'%s',duration:0.8},%s);\n" % (MINT, at('b3_leaky','mulus')) +
            LABEL("SMOOTH. NO SPIKES.", at('b3_leaky','mulus'), 645, 64, MINT, 26)
        ),
    )


def beat_b4():
    edge = sel(lambda r, c: r in (1, 2, ROWS - 2, ROWS - 1) or c in (1, 2, COLS - 2, COLS - 1))
    hub  = sel(lambda r, c: 16 <= r <= 19 and 16 <= c <= 19)
    diag = sel(lambda r, c: abs((r - 17.5) - (c - 17.5)) < 1.05 or abs((r - 17.5) + (c - 17.5)) < 1.05)
    return dict(
        file="b4-onewriter.html",
        body=plate("EVERY GATEWAY READS THE SAME STATE", "ONE WRITER", "MULTI-GATEWAY &rarr; LUA &rarr; ATOMIC", "0.5ms &middot; NO RACE WINDOW") + floor_html(),
        tl=(
            "  R('#eb',0.2,0.5);\n"
            "  R('#gw',0.35,0.7,26);\n"
            "  tl.fromTo('#rl',{scaleX:0},{scaleX:1,duration:0.9,ease:'power3.inOut'},0.7);\n"
            "  R('#fc',%s,0.6);\n" % at('b4_redis','sistem') +
            # gateways ring the edge
            PAINT(edge, SLATE, at('b4_redis','redis'), 0.7, 0.004, "start") +
            LABEL("N GATEWAYS, ONE STATE", at('b4_redis','terpusat'), 645, 64, SLATE, 26) +
            # all paths converge on the single writer
            PAINT(diag, INK, at('b4_redis','luas'), 0.8, 0.008, "center") +
            PAINT(hub, WHT, at('b4_redis','atomik'), 0.25, 0.01, "center") +
            LABEL("ONE ATOMIC WRITE", at('b4_redis','atomik'), 645, 64, WHT, 28) +
            "  tl.to('%s',{fill:'%s',duration:0.9,ease:'power2.inOut'},%s);\n" % (diag, DIMC, at('b4_redis','atomik') + 0.6) +
            # 0.5ms
            LABEL("0.5 ms  —  LUA, INSIDE REDIS", at('b4_redis','5'), 645, 64, MINT, 28) +
            "  tl.to('%s',{fill:'%s',duration:0.35},%s);\n" % (hub, MINT, at('b4_redis','detik')) +
            # no race window: everything holds
            PAINT(sel(lambda r, c: r in (1, 2, ROWS - 2, ROWS - 1) or c in (1, 2, COLS - 2, COLS - 1)), SLATE, at('b4_redis','race'), 0.6, 0.004, "start") +
            "  tl.to('#gw',{scale:1.03,duration:0.5,transformOrigin:'left center'},%s);\n" % at('b4_redis','race') +
            LABEL("NO TWO WRITERS, NO WINDOW TO RACE", at('b4_redis','race') + 0.3, 645, 64, INK, 24) +
            "  tl.to('#gw',{scale:1.0,duration:0.6},%s);\n" % at('b4_redis','gateway') +
            "  tl.to('#fc',{color:'%s',duration:0.5},%s);\n" % (MINT, at('b4_redis','gateway'))
        ),
    )


def beat_b5():
    dg   = digits("429", 7, 1, 2)
    bar  = sel(lambda r, c: r == 24 and 4 <= c <= 31)
    okr  = sel(lambda r, c: 26 <= r <= 27 and 4 <= c <= 31)
    rest = sel(lambda r, c: True)
    return dict(
        file="b5-sayno.html",
        body=plate("A REFUSAL IS A CONTRACT", "SAY NO CLEARLY", "429 &middot; RETRY-AFTER: 30 &middot; X-RATELIMIT-REMAINING: 0", "THE CLIENT KNOWS WHEN TO RETURN") + floor_html(),
        tl=(
            "  R('#eb',0.2,0.5);\n"
            "  R('#gw',0.35,0.7,26);\n"
            "  tl.fromTo('#rl',{scaleX:0},{scaleX:1,duration:0.9,ease:'power3.inOut'},0.7);\n"
            "  R('#fc',%s,0.6);\n" % at('b5_header','tolak') +
            # draw 429
            "  tl.to('%s',{fill:'%s',duration:0.5,ease:'power2.out',stagger:{each:0.004,from:'start'}},%s);\n"
            % (dg, ACC, at('b5_header','429') - 0.15) +
            LABEL("429  TOO MANY REQUESTS", at('b5_header','429'), 645, 64, ACC, 28) +
            # retry-after: bar drains over 30s worth
            PAINT(bar, MINT, at('b5_header','retry'), 0.35, 0.008, "start") +
            LABEL("RETRY-AFTER: 30", at('b5_header','30'), 645, 64, MINT, 28) +
            "  tl.fromTo('#fb',{opacity:0},{opacity:1,duration:0.3},%s);\n" % at('b5_header','30') +
            "  tl.fromTo('#fbi',{scaleX:1},{scaleX:0.15,duration:%s,ease:'none',transformOrigin:'left center'},%s);\n"
            % (round(at('b5_header','200') - at('b5_header','30'), 2), at('b5_header','30')) +
            LABEL("CLIENT WAITS. NO RETRY STORM.", at('b5_header','menunggu'), 675, 64, WHT, 24) +
            # 200 after the wait
            "  tl.to('%s',{fill:'%s',duration:0.5,ease:'power2.inOut'},%s);\n" % (dg, OFF, at('b5_header','200')) +
            PAINT(okr, MINT, at('b5_header','200'), 0.4, 0.006, "start") +
            LABEL("200 OK", at('b5_header','200') + 0.2, 645, 64, MINT, 30) +
            "  tl.to('#fc',{color:'%s',duration:0.5},%s);\n" % (MINT, at('b5_header','200')) +
            # remaining quota hits zero
            PAINT(sel(lambda r, c: r == 24 and 4 <= c <= 31), OFF, at('b5_header','remaining'), 0.6, 0.006, "end") +
            PAINT(okr, DIMC, at('b5_header','remaining'), 0.6, 0.006, "end") +
            "  tl.fromTo('#fbi',{scaleX:0.15},{scaleX:0,duration:0.8,ease:'power2.in'},%s);\n" % at('b5_header','remaining') +
            LABEL("REMAINING: 0", at('b5_header','remaining'), 645, 64, ACC, 28)
        ),
    )


def beat_b6():
    quiet  = sel()
    noise  = sel(lambda r, c: ((r * 7 + c * 13) % 11) < 4)
    ramp = ""
    t_ramp = at('b6_teaser', 'batas')
    for i in range(11):
        rr = ROWS - 1 - i * 2
        tt = round(t_ramp + i * 0.24, 2)
        ss = sel(lambda r, c, R=rr: R - 1 <= r <= R and 13 <= c <= 22)
        col = ACC if i >= 9 else INK
        ramp += "  tl.to('%s',{fill:'%s',duration:0.22,ease:'power1.out'},%s);\n" % (ss, col, tt)

    crack = ""
    crack += "  tl.to('#gw',{color:'%s',duration:0.4},%s);\n" % (ACC, at('b6_teaser', 'bencananya'))
    crack += PAINT(sel(lambda r, c: c in (6, 7, 28, 29) and r > 2), OFF, at('b6_teaser', 'bencananya'), 0.5, 0.02, "start")
    crack += LABEL("FIND THE LIMIT BEFORE A CUSTOMER DOES", at('b6_teaser', 'bencananya') + 0.3, 645, 64, ACC, 24)

    shaft = sel(lambda r, c: abs(c - 17.5) <= 2 or (r <= 8 and abs(c - 17.5) <= 2 + (8 - r) * 1.6))
    head  = sel(lambda r, c: r <= 8 and abs(c - 17.5) <= 2 + (8 - r) * 1.6)
    arrow = ""
    arrow += PAINT(sel(lambda r, c: not (abs(c - 17.5) <= 2 or (r <= 8 and abs(c - 17.5) <= 2 + (8 - r) * 1.6))), OFF,
                   at('b6_teaser', '29'), 0.7, 0.006, "random")
    arrow += PAINT(shaft, MINT, at('b6_teaser', '29'), 0.6, 0.010, "end")
    arrow += PAINT(head, MINT, at('b6_teaser', '29') + 0.35, 0.5, 0.010, "end")
    arrow += "  tl.to('#gw',{color:'%s',duration:0.6},%s);\n" % (MINT, at('b6_teaser', '29'))
    arrow += "  tl.to('#fc',{color:'%s',duration:0.6},%s);\n" % (MINT, at('b6_teaser', 'load'))
    arrow += LABEL("NEXT: LOAD TESTING \u00b7 CHAOS ENGINEERING", at('b6_teaser', 'load'), 645, 64, MINT, 24)

    return dict(
        file="b6-next.html",
        body=plate("THE EDGE IS GUARDED. NOW THE INTERIOR.", "SESSION 29",
                   "LOAD TESTING &amp; CHAOS ENGINEERING", "FIND THE LIMIT BEFORE A CUSTOMER DOES") + floor_html(),
        tl=(
            "  R('#eb',0.2,0.5);\n"
            "  R('#gw',0.35,0.7,26);\n"
            "  tl.fromTo('#rl',{scaleX:0},{scaleX:1,duration:0.9,ease:'power3.inOut'},0.7);\n"
            "  R('#fc',%s,0.6);\n" % at('b6_teaser', 'menguji') +
            PAINT(quiet, DIMC, 0.6, 0.6, 0.006, "start") +
            LABEL("THE EDGE IS GUARDED", at('b6_teaser', 'melindungi'), 645, 64, SLATE, 26) +
            PAINT(noise, WHT, at('b6_teaser', 'bot'), 0.8, 0.006, "random") +
            LABEL("BOT STORM ON THE OUTER DOOR", at('b6_teaser', 'bot'), 645, 64, WHT, 24) +
            ramp + crack + arrow
        ),
    )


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
        nums = [float(m) for m in re.findall(r"\(\s*'[^']*'\s*,\s*([\d.]+)", spec["tl"])]
        nums += [float(m) for m in re.findall(r",\s*([\d.]+)\);\s*$", spec["tl"], re.M)]
        last_cue = max(nums) if nums else 0.0
        vo = timing[i]["vo"]
        print("  %s %s  window=%s vo=%s last_cue=%s (%s%%)" % (
            bid, spec["file"], timing[i]["dur"], vo, last_cue, round(last_cue / vo * 100, 1)))
    total = round(timing[-1]["start"] + timing[-1]["dur"], 2)
    return timing, total


def build_parent(timing, total):
    p = open(os.path.join(SRC_REF, "index.html"), encoding="utf-8").read()
    files = ["b0-unarmed.html", "b1-seam.html", "b2-bucket.html", "b3-leak.html",
             "b4-onewriter.html", "b5-sayno.html", "b6-next.html"]
    p = p.replace("sup-sesi-28-id", "sup-b28-id")
    p = p.replace("sup-sesi-28-b", "sup-b28-b")
    p = re.sub(r"SESSION 28 — [^<]*", "SESSION 28 B — RATE LIMITING, TOKEN BUCKET & LEAKY BUCKET", p)
    p = p.replace("<!-- SYSTEM UNDER PRESSURE", "<!-- SUP-B28 ", 1)
    p = re.sub(r'data-duration="[\d.]+"', 'data-duration="%s"' % total, p)
    p = re.sub(r"duration:\s*[\d.]+", "duration: %s" % total, p)
    p = re.sub(r"=>\s*[\d.]+", "=> %s" % total, p)

    i = p.find('<div id="scene-b0"')
    close = p.rfind("</div><!-- #root -->")
    scenes = "".join(
        '<div id="scene-%s" class="clip"\n'
        '       data-composition-id="sup-b28-%s"\n'
        '       data-start="%s" data-duration="%s" data-track-index="2"\n'
        '       data-composition-src="compositions/%s"\n'
        '       style="position:absolute;top:180px;left:0;width:1080px;height:1660px;">\n'
        '  </div>\n\n  ' % (t["id"], t["id"], t["start"], t["dur"], files[k])
        for k, t in enumerate(timing))
    p = p[:i] + scenes + "\n" + p[close:]

    for k, t in enumerate(timing):
        p = re.sub(r"(getElementById\('d%d'\),\s*start:)[\d.]+" % k,
                   lambda m, v=t["start"]: "%s%s" % (m.group(1), v), p)
    p = re.sub(r"\{\s*el:\s*document\.getElementById\('d(\d)'\),\s*start:[\d.]+\s*\}",
               lambda m: "{ el: document.getElementById('d%s'), start:%s }" % (m.group(1), timing[int(m.group(1))]["start"]), p)
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(p)
    print("  index.html (%ss)" % total)


if __name__ == "__main__":
    tm, total = build()
    build_parent(tm, total)
