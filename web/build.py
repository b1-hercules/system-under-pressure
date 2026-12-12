"""
SYSTEM UNDER PRESSURE — static site generator.

Reads  content/id/sesi-NN.md  and  content/en/sesi-NN.md
Writes dist/  (upload the CONTENTS of dist/ to the web root of roastdc.my.id)

    python build.py

No server-side code, no database. Plain HTML + one CSS + one JS file.
If an English file is missing, the English page falls back to the
Indonesian text and shows a notice, so the build never breaks.
"""
import html
import json
import os
import re
import shutil
from datetime import date

import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(ROOT, "content")
ASSETS = os.path.join(ROOT, "assets")
DIST = os.path.join(ROOT, "dist")
SITE_URL = "https://roastdc.my.id"
TOTAL = 38
LANGS = ("id", "en")

# ── Curriculum structure ───────────────────────────────────────────────
LEVELS = [
    {"n": 0, "range": (1, 6),
     "id": ("Membaca Tekanan", "Apa sebenarnya yang habis ketika sistem \u201clambat\u201d?"),
     "en": ("Reading the Pressure", "What actually runs out when a system is \u201cslow\u201d?")},
    {"n": 1, "range": (7, 15),
     "id": ("Menggandakan Mesin", "Kalau satu server tidak cukup, apa harga dari \u201cbanyak server\u201d?"),
     "en": ("Multiplying Machines", "If one server isn\u2019t enough, what is the price of \u201cmany servers\u201d?")},
    {"n": 2, "range": (16, 21),
     "id": ("Database adalah Leher Botol", "Kenapa menambah pod justru membunuh sistem?"),
     "en": ("The Database Is the Bottleneck", "Why does adding pods end up killing the system?")},
    {"n": 3, "range": (22, 31),
     "id": ("Sistem yang Saling Bergantung", "Bagaimana ratusan layanan bisa gagal bersamaan \u2014 dan bagaimana mencegahnya?"),
     "en": ("Systems That Depend on Each Other", "How do hundreds of services fail together \u2014 and how do you prevent it?")},
    {"n": 4, "range": (32, 34),
     "id": ("Mata yang Tak Pernah Tidur", "Siapa yang mengangkut, menyimpan, dan menampilkan log saat insiden?"),
     "en": ("Eyes That Never Sleep", "Who carries, stores, and shows the logs when an incident hits?")},
    {"n": 5, "range": (35, 38),
     "id": ("Hidup-Mati Pod di OpenShift", "Di mana pod ditempatkan, kapan dia dianggap hidup, berapa koneksi yang dia bawa, dan bagaimana dia mati tanpa error?"),
     "en": ("Life and Death of a Pod on OpenShift", "Where a pod is placed, when it counts as alive, how many connections it carries, and how it dies without errors?")},
]

UI = {
    "id": {
        "site": "System Under Pressure",
        "tagline": "Seri pembelajaran sistem berskala besar untuk tim performance tester",
        "intro": "Dari satu user di satu server, sampai arsitektur yang menahan jutaan transaksi. "
                 "Setiap komponen muncul sebagai jawaban dari masalah yang sudah kamu rasakan sendiri \u2014 "
                 "bukan sebagai istilah yang dihafal.",
        "start": "Mulai dari Sesi 1",
        "continue": "Lanjutkan",
        "progress": "sesi selesai",
        "level": "Level",
        "session": "Sesi",
        "sessions": "sesi",
        "min": "menit baca",
        "home": "Beranda",
        "nav_services": "Layanan",
        "nav_contact": "Kontak",
        "soon": "Segera",
        "new_tab": "buka di tab baru",
        "video_title": "Versi video sesi ini",
        "video_note": "Ringkasan visual 2\u20133 menit dengan narasi Bahasa Indonesia.",
        "sup_eyebrow": "Segmen berbagi pengetahuan",
        "follow": "Ikuti seri videonya",
        "prev": "Sebelumnya",
        "next": "Berikutnya",
        "toc": "Di halaman ini",
        "mark": "Tandai selesai",
        "marked": "Sudah selesai \u2713",
        "filter": "Cari sesi\u2026",
        "filter_label": "Cari sesi",
        "no_match": "Tidak ada sesi yang cocok.",
        "skip": "Lewati ke konten",
        "switch": "English",
        "switch_label": "Switch to English",
        "fallback": "",
        "how_title": "Cara memakai seri ini",
        "how": [
            "Satu sesi per minggu terasa pas untuk tim yang punya pekerjaan utama.",
            "Level 0 jangan dilompati \u2014 seluruh Level 2 bertumpu pada Sesi 3 dan Sesi 6.",
            "Anggota senior boleh mulai dari Sesi 16, tapi tetap baca Sesi 6.",
        ],
        "footer": "Seri pembelajaran konsep \u2014 tanpa koding.",
        "done_all": "Semua sesi selesai. Kamu sudah bisa membaca design doc seperti orang dalam.",
    },
    "en": {
        "site": "System Under Pressure",
        "tagline": "A learning series on large-scale systems for performance testing teams",
        "intro": "From one user on one server to architectures that carry millions of transactions. "
                 "Every component shows up as the answer to a problem you have already felt \u2014 "
                 "not as a term to memorize.",
        "start": "Start with Session 1",
        "continue": "Continue",
        "progress": "sessions done",
        "level": "Level",
        "session": "Session",
        "sessions": "sessions",
        "min": "min read",
        "home": "Home",
        "nav_services": "Services",
        "nav_contact": "Contact",
        "soon": "Soon",
        "new_tab": "opens in a new tab",
        "video_title": "Watch this session",
        "video_note": "A 2\u20133 minute visual summary narrated in English.",
        "sup_eyebrow": "Knowledge-sharing segment",
        "follow": "Follow the video series",
        "prev": "Previous",
        "next": "Next",
        "toc": "On this page",
        "mark": "Mark as done",
        "marked": "Done \u2713",
        "filter": "Search sessions\u2026",
        "filter_label": "Search sessions",
        "no_match": "No session matches.",
        "skip": "Skip to content",
        "switch": "Bahasa Indonesia",
        "switch_label": "Ganti ke Bahasa Indonesia",
        "fallback": "The English translation of this session isn\u2019t ready yet \u2014 showing the Indonesian original.",
        "how_title": "How to use this series",
        "how": [
            "One session a week works well for a team with a day job.",
            "Don\u2019t skip Level 0 \u2014 all of Level 2 rests on Sessions 3 and 6.",
            "Senior members can start at Session 16, but should still read Session 6.",
        ],
        "footer": "A concept series \u2014 no coding required.",
        "done_all": "Every session done. You can now read a design doc like an insider.",
    },
}


COPY = {
    "id": {
        "title_tag": "Performance Testing & Analisa Infrastruktur",
        "eyebrow": "Performance Testing \u00b7 Analisa Infrastruktur \u00b7 AI-assisted",
        "h1a": "Kami uji sistem kamu", "h1b": "sebelum user yang mengujinya.",
        "intro": "Startup IT yang fokus pada performance test dan analisa infrastruktur. "
                 "Kami mensimulasikan beban nyata, membaca metrik dari aplikasi sampai kernel, "
                 "dan memakai tools berbantuan AI untuk mempercepat analisis. Setiap kesimpulan tetap diverifikasi engineer.",
        "chips": ["Load & stress test", "Bottleneck diagnosis", "Capacity planning", "AI-assisted analysis"],
        "cta": "Konsultasi sistem", "cta2": "Lihat System Under Pressure",
        "svc_tag": "Layanan", "svc_h": "Apa yang kami kerjakan",
        "svc_lead": "Empat pekerjaan inti, dari mengukur batas sistem sampai menyusun rencana kapasitasnya.",
        "services": [
            ("Performance & Load Testing", "Load, stress, spike, dan soak test dengan skenario yang meniru pola user asli. Hasilnya batas kapasitas yang terukur, bukan tebakan."),
            ("Analisa Infrastruktur & Bottleneck", "Dari latensi API sampai thread pool, connection pool, database, dan jaringan. Kami cari komponen yang habis duluan saat beban naik."),
            ("Capacity Planning", "Berapa server, pod, dan koneksi database yang dibutuhkan untuk target trafik tertentu, lengkap dengan margin aman."),
            ("Analisis Berbantuan AI", "Tools AI membantu menyisir jutaan baris log dan metrik, mengelompokkan anomali, dan menyusun draf laporan. Engineer kami yang memvalidasi hasilnya."),
        ],
        "proc_tag": "Cara kerja", "proc_h": "Empat tahap, satu laporan yang bisa dieksekusi",
        "steps": [
            ("Scope", "Tentukan target trafik, SLO, dan skenario bisnis yang paling kritis."),
            ("Simulate", "Naikkan beban bertahap sambil merekam metrik, log, dan trace."),
            ("Analyze", "Korelasikan semua sinyal untuk menemukan akar masalah, dibantu AI."),
            ("Report", "Daftar perbaikan berurut dampak, lalu retest untuk membuktikannya."),
        ],
        "stack_tag": "Tools", "stack_h": "Yang kami pakai",
        "stack": ["k6", "JMeter", "Gatling", "Locust", "Prometheus", "Grafana", "OpenShift / Kubernetes",
                  "ELK / Loki", "Linux perf tools", "AI log & metric analysis"],
        "sup_tag": "Berbagi pengetahuan",
        "sup_text": "Seri pembelajaran sistem berskala besar, dari satu user di satu server sampai pod di OpenShift. "
                    "Tersedia sebagai artikel dan video pendek, dalam Bahasa Indonesia dan English. Gratis.",
        "sup_btn": "Buka seri",
        "stat_sessions": "sesi", "stat_levels": "level", "stat_video": "video ID & EN",
        "contact_tag": "Kontak", "contact_h": "Ceritakan sistem kamu",
        "contact_lead": "Kirim DM lewat TikTok atau Facebook: ceritakan arsitektur dan target trafik kamu. Kami balas dengan usulan skenario pengujian.",
        "footer": "Performance testing & analisa infrastruktur.",
    },
    "en": {
        "title_tag": "Performance Testing & Infrastructure Analysis",
        "eyebrow": "Performance Testing \u00b7 Infrastructure Analysis \u00b7 AI-assisted",
        "h1a": "We stress your system", "h1b": "before your users do.",
        "intro": "An IT startup focused on performance testing and infrastructure analysis. "
                 "We simulate real load, read metrics from the application down to the kernel, "
                 "and use AI-assisted tools to speed up the analysis. Every conclusion is still verified by an engineer.",
        "chips": ["Load & stress test", "Bottleneck diagnosis", "Capacity planning", "AI-assisted analysis"],
        "cta": "Talk about your system", "cta2": "Explore System Under Pressure",
        "svc_tag": "Services", "svc_h": "What we do",
        "svc_lead": "Four core engagements, from measuring a system\u2019s limits to planning its capacity.",
        "services": [
            ("Performance & Load Testing", "Load, stress, spike, and soak tests with scenarios that mirror real user behavior. You get a measured capacity limit, not a guess."),
            ("Infrastructure & Bottleneck Analysis", "From API latency to thread pools, connection pools, databases, and the network. We find the component that runs out first under load."),
            ("Capacity Planning", "How many servers, pods, and database connections a traffic target needs, with a safe margin built in."),
            ("AI-Assisted Analysis", "AI tools help comb through millions of log lines and metrics, cluster anomalies, and draft the report. Our engineers validate the findings."),
        ],
        "proc_tag": "Process", "proc_h": "Four stages, one actionable report",
        "steps": [
            ("Scope", "Set the traffic target, SLOs, and the most critical business scenarios."),
            ("Simulate", "Ramp load in steps while recording metrics, logs, and traces."),
            ("Analyze", "Correlate every signal to find the root cause, with AI assistance."),
            ("Report", "Fixes ranked by impact, then a retest to prove them."),
        ],
        "stack_tag": "Tools", "stack_h": "What we use",
        "stack": ["k6", "JMeter", "Gatling", "Locust", "Prometheus", "Grafana", "OpenShift / Kubernetes",
                  "ELK / Loki", "Linux perf tools", "AI log & metric analysis"],
        "sup_tag": "Knowledge sharing",
        "sup_text": "A learning series on large-scale systems, from one user on one server to pods on OpenShift. "
                    "Available as articles and short videos, in Bahasa Indonesia and English. Free.",
        "sup_btn": "Open the series",
        "stat_sessions": "sessions", "stat_levels": "levels", "stat_video": "videos ID & EN",
        "contact_tag": "Contact", "contact_h": "Tell us about your system",
        "contact_lead": "Send us a DM on TikTok or Facebook with your architecture and traffic target. We reply with a proposed test scenario.",
        "footer": "Performance testing & infrastructure analysis.",
    },
}

import hashlib
def _asset_v(name):
    return hashlib.sha1(open(os.path.join(ASSETS, name), "rb").read()).hexdigest()[:10]
ASSET_V = {"css": _asset_v("style.css"), "js": _asset_v("app.js")}

CFG = json.load(open(os.path.join(ROOT, "site.json"), encoding="utf-8"))
COMPANY = CFG.get("company", {}).get("name", "Data Center Frog")
MARK = CFG.get("company", {}).get("mark", "DCF //")

ICONS = {
    "tiktok": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.6 2h-3.3v13.4a2.9 2.9 0 1 1-2.9-2.9c.3 0 .6 0 .9.1V9.2a6.3 6.3 0 1 0 5.3 6.2V8.6a7.9 7.9 0 0 0 4.4 1.4V6.7a4.6 4.6 0 0 1-4.4-4.7z"/></svg>',
    "youtube": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15.1V8.9l5.8 3.1-5.8 3.1z"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.5" cy="6.5" r="1.2"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8.5V6.8c0-.8.2-1.3 1.4-1.3H17V2.3c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2H7.5V12h2.8v9.8H14V12h2.8l.4-3.5H14z"/></svg>',
}
SOC_ORDER = [("tiktok", "TikTok"), ("youtube", "YouTube"), ("facebook", "Facebook")]


def safe_url(u):
    u = (u or "").strip()
    return u if u.startswith(("https://", "http://")) else ""


def social_links(urls, lang):
    """One pill per platform. Empty URL -> non-clickable 'Soon' placeholder."""
    u = UI[lang]
    out = []
    for key, name in SOC_ORDER:
        url = safe_url((urls or {}).get(key))
        if url:
            out.append(f'<a class="soc" href="{esc(url)}" target="_blank" rel="noopener">{ICONS[key]}'
                       f'<span class="soc-name">{name}</span><span class="sr-only"> ({esc(u["new_tab"])})</span></a>')
        else:
            out.append(f'<span class="soc is-soon">{ICONS[key]}<span class="soc-name">{name}</span>'
                       f'<span class="soc-soon">{esc(u["soon"])}</span></span>')
    return '<div class="soc-row">' + "".join(out) + "</div>"


def contact_rows(lang):
    """Contact = DM on TikTok / Facebook (no email). One card per platform."""
    urls = CFG.get("social", {}).get(lang, {})
    dm = "Kirim DM" if lang == "id" else "Send a DM"
    rows = []
    for key, name in (("tiktok", "TikTok"), ("facebook", "Facebook")):
        url = safe_url(urls.get(key))
        handle = url.rstrip("/").split("/")[-1] if url else ""
        if handle and key == "facebook":
            handle = "fb/" + handle
        inner = (f'<span class="ct-ico">{ICONS[key]}</span>'
                 f'<span class="ct-txt"><span class="ct-label">{name} &middot; {dm}</span>'
                 f'<span class="ct-handle">{esc(handle) if handle else esc(UI[lang]["soon"])}</span></span>')
        if url:
            rows.append(f'<li><a class="ct-card" href="{esc(url)}" target="_blank" rel="noopener">{inner}'
                        f'<span class="ct-go" aria-hidden="true">&rarr;</span></a></li>')
        else:
            rows.append(f'<li><span class="ct-card is-soon">{inner}</span></li>')
    return "".join(rows)


NUM_PREFIX = re.compile(r"^\d+\.\s*")


def level_of(n):
    for lv in LEVELS:
        a, b = lv["range"]
        if a <= n <= b:
            return lv
    raise ValueError(n)


def esc(s):
    return html.escape(s, quote=True)


# ── Markdown parsing ───────────────────────────────────────────────────
def read_session(lang, n):
    """Return (text, is_fallback)."""
    p = os.path.join(CONTENT, lang, f"sesi-{n:02d}.md")
    if os.path.exists(p):
        return open(p, encoding="utf-8").read(), False
    return open(os.path.join(CONTENT, "id", f"sesi-{n:02d}.md"), encoding="utf-8").read(), True


def split_session(text):
    """Split into title, hook (lead quote), and body (from the first '## ')."""
    lines = text.replace("\r\n", "\n").split("\n")
    title = ""
    for ln in lines:
        if ln.startswith("# "):
            h1 = ln[2:].strip()
            title = re.split(r"\s+[\u2014\u2013-]\s+", h1, maxsplit=1)[-1].strip()
            break
    first_h2 = next((i for i, ln in enumerate(lines) if ln.startswith("## ")), len(lines))
    header = lines[:first_h2]
    hook_lines = [ln[1:].strip() for ln in header if ln.startswith(">")]
    hook = " ".join(x for x in hook_lines if x).strip()
    body = "\n".join(lines[first_h2:]).strip()
    return title, hook, body


def link_sessions(md_text, lang, current):
    """Turn 'Sesi 16' / 'Session 16' mentions in prose into links (not in headings or code)."""
    word = "Sesi" if lang == "id" else "Session"
    pat = re.compile(r"(?<![\[\w])(" + word + r")\s+(\d{1,2})\b(?!\])")
    out, in_code = [], False
    for ln in md_text.split("\n"):
        if ln.lstrip().startswith("```"):
            in_code = not in_code
            out.append(ln)
            continue
        if in_code or ln.startswith("#"):
            out.append(ln)
            continue

        def rep(m):
            k = int(m.group(2))
            if 1 <= k <= TOTAL and k != current:
                return f"[{m.group(1)} {k}](sesi-{k:02d}.html)"
            return m.group(0)

        # don't touch text that is already inside a markdown link
        parts = re.split(r"(\[[^\]]*\]\([^)]*\))", ln)
        parts = [p if p.startswith("[") and "](" in p else pat.sub(rep, p) for p in parts]
        out.append("".join(parts))
    return "\n".join(out)


def slugify(value, separator="-"):
    value = re.sub(r"[^\w\s-]", "", value.lower(), flags=re.U).strip()
    return re.sub(r"[\s_-]+", separator, value)


MATH_RE = re.compile(r"\$\$(.+?)\$\$|(?<![\\$\w])\$([^$\n]+?)\$(?![\w$])", re.S)


def protect_math(md_text):
    """Swap LaTeX spans for placeholders so markdown can't mangle _ or \\."""
    store = []
    out, in_code = [], False
    for ln in md_text.split("\n"):
        if ln.lstrip().startswith("```"):
            in_code = not in_code
        out.append(ln)
    text = "\n".join(out)
    # skip fenced blocks entirely
    parts = re.split(r"(```.*?```)", text, flags=re.S)
    for i, part in enumerate(parts):
        if part.startswith("```"):
            continue
        def rep(m):
            display = m.group(1) is not None
            tex = m.group(1) if display else m.group(2)
            store.append((display, tex.strip()))
            return f"MATHTOKEN{len(store) - 1}X"
        parts[i] = MATH_RE.sub(rep, part)
    return "".join(parts), store


def restore_math(html_text, store):
    def rep(m):
        display, tex = store[int(m.group(1))]
        cls = "math math-display" if display else "math math-inline"
        tag = "div" if display else "span"
        return f'<{tag} class="{cls}">{html.escape(tex)}</{tag}>'
    # a display formula alone in a paragraph: drop the <p> wrapper
    html_text = re.sub(r"<p>\s*(MATHTOKEN\d+X)\s*</p>",
                       lambda m: m.group(1), html_text)
    return re.sub(r"MATHTOKEN(\d+)X", rep, html_text)


def render_md(md_text):
    md_text, math_store = protect_math(md_text)
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "sane_lists", "toc"],
        extension_configs={"toc": {"slugify": slugify, "toc_depth": "2"}},
        output_format="html",
    )
    body = md.convert(md_text)
    body = body.replace("<table>", '<div class="table-wrap" tabindex="0"><table>').replace("</table>", "</table></div>")
    body = restore_math(body, math_store)
    return body, md.toc_tokens


def inline_md(text):
    out = markdown.markdown(text)
    return re.sub(r"^<p>|</p>$", "", out.strip())


def reading_minutes(text):
    words = len(re.findall(r"\w+", text))
    return max(3, round(words / 200))


# ── HTML templates ─────────────────────────────────────────────────────
HEAD = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#090D12">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="id" href="{alt_id}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="x-default" href="{alt_en}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{canonical}">
<link rel="icon" href="{rel}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&family=JetBrains+Mono:wght@500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{rel}assets/style.css?v={css_v}">
<script>document.documentElement.classList.add('js')</script>
{math_head}</head>
<body data-lang="{lang}" data-total="{total}"{body_attrs}>
<a class="skip" href="#main">{skip}</a>
<div class="progress-bar" aria-hidden="true"><span></span></div>
<header class="topbar">
  <a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true">{mark}</span> {company}</a>
  <nav class="topnav" aria-label="{nav_label}">
    <a href="index.html#services" class="navlink">{nav_services}</a>
    <a href="system-under-pressure.html" class="navlink navlink-keep"{sup_cur}><span class="nl-long">System Under Pressure</span><span class="nl-short">{nav_series}</span></a>
    <a href="index.html#contact" class="navlink">{nav_contact}</a>
    <a class="lang-switch" href="{switch_href}" hreflang="{other}" lang="{other}"
       aria-label="{switch_label}" data-lang-target="{other}">
      <span class="lang-cur" aria-hidden="true">{LANG_UP}</span><span class="lang-sep" aria-hidden="true">/</span><span class="lang-oth" aria-hidden="true">{OTHER_UP}</span>
      <span class="sr-only">{switch}</span>
    </a>
  </nav>
</header>
"""

FOOT = """<footer class="footer">
  <p class="footer-follow">{follow} <span class="handle">@{handle}</span></p>
  <div class="footer-soc">{social}</div>
  <p>&copy; {year} {company} &middot; {footer}</p>
  <p class="footer-meta">System Under Pressure &middot; {total} {sessions} &middot; {n_levels} {levels}</p>
</footer>
<script src="{rel}assets/app.js?v={js_v}" defer></script>
</body>
</html>
"""


KATEX = ('<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous">\n'
         '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>\n')


def page_head(lang, title, desc, path, og_type="website", body_attrs="", math=False):
    other = "en" if lang == "id" else "id"
    u = UI[lang]
    return HEAD.format(
        lang=lang, title=esc(title), desc=esc(desc),
        canonical=f"{SITE_URL}/{lang}/{path}",
        alt_id=f"{SITE_URL}/id/{path}", alt_en=f"{SITE_URL}/en/{path}",
        og_type=og_type, rel="../", body_attrs=body_attrs, skip=esc(u["skip"]),
        nav_label="Main" if lang == "en" else "Utama",
        mark=esc(MARK), company=esc(COMPANY), total=TOTAL,
        nav_services=esc(u["nav_services"]), nav_series="Seri" if lang == "id" else "Series", nav_contact=esc(u["nav_contact"]),
        sup_cur=' aria-current="page"' if (path.startswith("sesi-") or path.startswith("system-")) else "",
        switch_href=f"../{other}/{path}", other=other,
        switch_label=esc(u["switch_label"]), switch=esc(u["switch"]),
        LANG_UP=lang.upper(), OTHER_UP=other.upper(),
        math_head=KATEX if math else "", css_v=ASSET_V["css"],
    )


def page_foot(lang):
    u = UI[lang]
    return FOOT.format(footer=esc(COPY[lang]["footer"]), sessions=u["sessions"],
                       follow=esc(u["follow"]), handle=esc(CFG["handles"][lang]),
                       social=social_links(CFG["social"][lang], lang),
                       year=date.today().year, company=esc(COMPANY), js_v=ASSET_V["js"],
                       levels="level", rel="../", total=TOTAL, n_levels=len(LEVELS))


# ── Builders ───────────────────────────────────────────────────────────
def build_session(lang, n, meta):
    u = UI[lang]
    m = meta[lang][n]
    lv = level_of(n)
    lv_name = lv[lang][0]
    title = m["title"]
    body_html, toc = render_md(link_sessions(m["body"], lang, n))

    toc_html = "".join(
        '<li><a href="#{}">{}</a></li>'.format(esc(t["id"]), esc(NUM_PREFIX.sub("", t["name"])))
        for t in toc
    )
    prev_n, next_n = (n - 1 if n > 1 else None), (n + 1 if n < TOTAL else None)

    def pn(k, label, cls):
        if not k:
            return '<span class="pn-empty"></span>'
        t = meta[lang][k]["title"]
        return (f'<a class="pn {cls}" href="sesi-{k:02d}.html" rel="{"prev" if cls == "pn-prev" else "next"}">'
                f'<span class="pn-label">{esc(label)} &middot; {u["session"]} {k}</span>'
                f'<span class="pn-title">{esc(t)}</span></a>')

    fallback = (f'<p class="notice" role="note">{esc(u["fallback"])}</p>'
                if m["fallback"] else "")
    hook = f'<p class="hook">{inline_md(m["hook"])}</p>' if m["hook"] else ""

    out = page_head(lang, f'{u["session"]} {n:02d} \u2014 {title} \u00b7 System Under Pressure',
                    m["hook"] or title, f"sesi-{n:02d}.html", "article",
                    body_attrs=f' data-session="{n}"', math='class="math' in body_html)
    out += f"""<main id="main" class="session-layout">
  <article class="session"{' lang="id"' if m["fallback"] else ''}>
    <header class="session-head">
      <p class="eyebrow"><a href="system-under-pressure.html#level-{lv['n']}">{u['level']} {lv['n']} &middot; {esc(lv_name)}</a></p>
      <p class="session-num" aria-hidden="true">{n:02d}</p>
      <h1><span class="sr-only">{u['session']} {n}: </span>{esc(title)}</h1>
      {hook}
      <p class="meta"><span>{u['session']} {n} / {TOTAL}</span><span>{m['minutes']} {u['min']}</span></p>
      {fallback}
    </header>
    <section class="session-video" aria-labelledby="vid-h">
      <h2 id="vid-h" class="sv-title">{esc(u['video_title'])}</h2>
      <p class="sv-note">{esc(u['video_note'])}</p>
      {social_links(CFG["videos"].get(str(n), {}).get(lang, {}), lang)}
    </section>
    <div class="prose">
{body_html}
    </div>
    <div class="session-end">
      <button type="button" class="mark-done" data-session="{n}" aria-pressed="false"
              data-label-off="{esc(u['mark'])}" data-label-on="{esc(u['marked'])}">{esc(u['mark'])}</button>
    </div>
    <nav class="prevnext" aria-label="{u['prev']} / {u['next']}">
      {pn(prev_n, u['prev'], 'pn-prev')}
      {pn(next_n, u['next'], 'pn-next')}
    </nav>
  </article>
  <aside class="toc" aria-label="{esc(u['toc'])}">
    <p class="toc-title">{esc(u['toc'])}</p>
    <ol>{toc_html}</ol>
  </aside>
</main>
"""
    out += page_foot(lang)
    return out


def build_sup(lang, meta):
    u = UI[lang]
    levels_html = ""
    for lv in LEVELS:
        a, b = lv["range"]
        name, q = lv[lang]
        cards = ""
        for n in range(a, b + 1):
            m = meta[lang][n]
            search = f'{n} {m["title"]} {m["hook"]}'.lower()
            cards += f"""
        <li class="card" data-session="{n}" data-search="{esc(search)}">
          <a href="sesi-{n:02d}.html">
            <span class="card-num">{n:02d}</span>
            <span class="card-body">
              <span class="card-title">{esc(m['title'])}</span>
              <span class="card-meta">{m['minutes']} {u['min']}</span>
            </span>
            <span class="card-check" aria-hidden="true"></span>
            <span class="sr-only card-done-sr"></span>
          </a>
        </li>"""
        levels_html += f"""
    <section class="level" id="level-{lv['n']}" aria-labelledby="level-{lv['n']}-h">
      <header class="level-head">
        <p class="level-tag">{u['level']} {lv['n']} &middot; {u['session']} {a}\u2013{b}</p>
        <h2 id="level-{lv['n']}-h">{esc(name)}</h2>
        <p class="level-q">{esc(q)}</p>
      </header>
      <ol class="cards">{cards}
      </ol>
    </section>"""

    how = "".join(f"<li>{esc(x)}</li>" for x in u["how"])
    out = page_head(lang, f'{u["site"]} \u2014 {u["tagline"]}', u["intro"], "system-under-pressure.html")
    out += f"""<main id="main" class="index">
  <section class="hero">
    <p class="eyebrow"><a href="index.html">{esc(COMPANY)}</a> &middot; {esc(u['sup_eyebrow'])} &middot; {TOTAL} {u['sessions']}</p>
    <h1>System Under <span class="accent">Pressure</span></h1>
    <p class="tagline">{esc(u['tagline'])}</p>
    <p class="intro">{esc(u['intro'])}</p>
    <div class="hero-actions">
      <a class="btn btn-primary" id="cta-start" href="sesi-01.html"
         data-label-start="{esc(u['start'])}" data-label-continue="{esc(u['continue'])}">{esc(u['start'])}</a>
      <div class="overall" aria-live="polite">
        <div class="overall-track" aria-hidden="true"><span></span></div>
        <p><strong class="overall-count">0</strong> / {TOTAL} {u['progress']}</p>
      </div>
    </div>
    <p class="done-all" hidden>{esc(u['done_all'])}</p>
    <div class="sup-follow">
      <p class="sv-note">{esc(u['follow'])} <span class="handle">@{esc(CFG['handles'][lang])}</span></p>
      {social_links(CFG['social'][lang], lang)}
    </div>
  </section>

  <div class="filter">
    <label class="sr-only" for="filter">{esc(u['filter_label'])}</label>
    <input id="filter" type="search" placeholder="{esc(u['filter'])}" autocomplete="off">
    <p class="no-match" hidden>{esc(u['no_match'])}</p>
  </div>
{levels_html}

  <section class="how" aria-labelledby="how-h">
    <h2 id="how-h">{esc(u['how_title'])}</h2>
    <ul>{how}</ul>
  </section>
</main>
"""
    out += page_foot(lang)
    return out


def build_home(lang, meta):
    u, c = UI[lang], COPY[lang]
    chips = "".join(f"<li>{esc(x)}</li>" for x in c["chips"])
    svc = "".join(
        f'<li class="svc{" svc-ai" if i == 3 else ""}"><span class="svc-num">{i + 1:02d}</span>'
        f'<h3>{esc(t)}</h3><p>{esc(d)}</p></li>' for i, (t, d) in enumerate(c["services"]))
    steps = "".join(f'<li class="step"><span class="step-k">{esc(k)}</span><p>{esc(d)}</p></li>' for k, d in c["steps"])
    stack = "".join(f"<li>{esc(x)}</li>" for x in c["stack"])
    lvls = "".join(
        f'<li><a href="system-under-pressure.html#level-{lv["n"]}"><span class="lv">L{lv["n"]}</span>'
        f'<span>{esc(lv[lang][0])}</span></a></li>' for lv in LEVELS)
    out = page_head(lang, f'{COMPANY} \u2014 {c["title_tag"]}', c["intro"], "index.html", body_attrs=' data-page="home"')
    out += f"""<main id="main" class="home">
  <section class="home-hero">
    <p class="eyebrow">{esc(c['eyebrow'])}</p>
    <h1>{esc(c['h1a'])} <span class="accent">{esc(c['h1b'])}</span></h1>
    <p class="intro">{esc(c['intro'])}</p>
    <div class="btn-row hero-btns">
      <a class="btn btn-primary" href="#contact">{esc(c['cta'])}</a>
      <a class="btn" href="system-under-pressure.html">{esc(c['cta2'])}</a>
    </div>
    <ul class="hero-chips">{chips}</ul>
  </section>

  <section class="home-sec" id="services" aria-labelledby="svc-h">
    <p class="sec-tag">{esc(c['svc_tag'])}</p>
    <h2 id="svc-h">{esc(c['svc_h'])}</h2>
    <p class="sec-lead">{esc(c['svc_lead'])}</p>
    <ul class="svc-grid">{svc}</ul>
  </section>

  <section class="home-sec" aria-labelledby="proc-h">
    <p class="sec-tag">{esc(c['proc_tag'])}</p>
    <h2 id="proc-h">{esc(c['proc_h'])}</h2>
    <ol class="steps">{steps}</ol>
  </section>

  <section class="home-sec" aria-labelledby="stack-h">
    <p class="sec-tag">{esc(c['stack_tag'])}</p>
    <h2 id="stack-h">{esc(c['stack_h'])}</h2>
    <ul class="stack">{stack}</ul>
  </section>

  <section class="home-sec" id="knowledge" aria-labelledby="sup-h">
    <div class="sup-feature">
      <div>
        <p class="sec-tag">{esc(c['sup_tag'])}</p>
        <h2 id="sup-h">System Under <span class="accent">Pressure</span></h2>
        <p class="sec-lead">{esc(c['sup_text'])}</p>
        <ul class="sup-stats">
          <li><strong>{TOTAL}</strong><span>{esc(c['stat_sessions'])}</span></li>
          <li><strong>{len(LEVELS)}</strong><span>{esc(c['stat_levels'])}</span></li>
          <li><strong>2</strong><span>{esc(c['stat_video'])}</span></li>
        </ul>
        <div class="btn-row"><a class="btn btn-primary" href="system-under-pressure.html">{esc(c['sup_btn'])}</a></div>
        <p class="sv-note sup-follow-note">{esc(u['follow'])} <span class="handle">@{esc(CFG['handles'][lang])}</span></p>
        {social_links(CFG['social'][lang], lang)}
      </div>
      <ol class="sup-levels" aria-label="Level">{lvls}</ol>
    </div>
  </section>

  <section class="home-sec" id="contact" aria-labelledby="ct-h">
    <div class="contact">
      <p class="sec-tag">{esc(c['contact_tag'])}</p>
      <h2 id="ct-h">{esc(c['contact_h'])}</h2>
      <p class="sec-lead">{esc(c['contact_lead'])}</p>
      <ul class="contact-list">{contact_rows(lang)}</ul>
    </div>
  </section>
</main>
"""
    out += page_foot(lang)
    return out


ROOT_INDEX = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{company}</title>
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#090D12">
<link rel="alternate" hreflang="id" href="{site}/id/">
<link rel="alternate" hreflang="en" href="{site}/en/">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<script>
(function () {{
  var saved = null;
  try {{ saved = localStorage.getItem('sup-lang'); }} catch (e) {{}}
  var nav = (navigator.language || 'en').toLowerCase();
  var lang = saved || (nav.indexOf('id') === 0 || nav.indexOf('ms') === 0 ? 'id' : 'en');
  location.replace(lang + '/index.html');
}})();
</script>
<style>
  body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#090D12;color:#E4ECF0;
       font:16px/1.6 system-ui,sans-serif}}
  a{{color:#88D4C0;margin:0 .6em}}
</style>
</head>
<body>
<p>{company} &mdash; <a href="id/index.html" hreflang="id" lang="id">Bahasa Indonesia</a>
   <a href="en/index.html" hreflang="en">English</a></p>
</body>
</html>
"""

NOT_FOUND = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 — System Under Pressure</title><meta name="color-scheme" content="dark">
<link rel="stylesheet" href="/assets/style.css?v=2"></head>
<body><main id="main" class="notfound">
<p class="session-num">404</p>
<h1>Timeout.</h1>
<p>This request never reached a server. / Request ini tidak pernah sampai ke server.</p>
<p><a class="btn btn-primary" href="/en/index.html">Home</a>
   <a class="btn" href="/id/index.html" lang="id">Beranda</a>
   <a class="btn" href="/en/system-under-pressure.html">System Under Pressure</a></p>
</main></body></html>
"""


NGINX_CONF = """# System Under Pressure — nginx server block for roastdc.my.id
# Paste into the site's config (e.g. /etc/nginx/sites-available/roastdc.my.id),
# set `root` to wherever you extracted dist/, then:  nginx -t && systemctl reload nginx
# TLS lines assume certbot; adjust paths if your panel manages certificates.

server {
    listen 80;
    listen [::]:80;
    server_name roastdc.my.id www.roastdc.my.id;
    return 301 https://roastdc.my.id$request_uri;
}

server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name roastdc.my.id www.roastdc.my.id;

    ssl_certificate     /etc/letsencrypt/live/roastdc.my.id/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/roastdc.my.id/privkey.pem;

    if ($host = www.roastdc.my.id) {
        return 301 https://roastdc.my.id$request_uri;
    }

    root  /var/www/roastdc.my.id;
    index index.html;
    charset utf-8;

    # /id and /en without a trailing slash -> their index
    location = /id { return 301 /id/; }
    location = /en { return 301 /en/; }

    location / {
        try_files $uri $uri/ =404;
    }

    error_page 404 /404.html;
    location = /404.html { internal; }

    # certbot HTTP-01 renewal must stay reachable; ^~ beats the regex below
    location ^~ /.well-known/acme-challenge/ {
        allow all;
        default_type text/plain;
    }

    # never serve other dotfiles (.git, .env, stray .htaccess)
    location ~ /\\. { deny all; return 404; }

    # `expires` sets Cache-Control itself. No add_header here: in nginx a
    # location with its own add_header drops every server-level add_header.
    location /assets/ {
        expires 7d;
    }
    location ~* \\.html$ {
        expires 10m;
    }

    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;
    add_header X-Frame-Options "SAMEORIGIN" always;

    gzip on;
    gzip_comp_level 5;
    gzip_min_length 512;
    gzip_types text/css application/javascript image/svg+xml application/xml text/plain;
}
"""


def build():
    # Empty dist/ instead of deleting it: on Windows a process with its cwd
    # inside dist/ (e.g. a local preview server) locks the folder itself.
    os.makedirs(DIST, exist_ok=True)
    for name in os.listdir(DIST):
        full = os.path.join(DIST, name)
        if os.path.isdir(full):
            shutil.rmtree(full)
        else:
            os.remove(full)
    shutil.copytree(ASSETS, os.path.join(DIST, "assets"))

    meta = {lang: {} for lang in LANGS}
    report = {"fallback_en": [], "sessions": TOTAL}
    for lang in LANGS:
        for n in range(1, TOTAL + 1):
            text, fb = read_session(lang, n)
            title, hook, body = split_session(text)
            if fb:
                report["fallback_en"].append(n)
            meta[lang][n] = {"title": title, "hook": hook, "body": body,
                             "fallback": fb, "minutes": reading_minutes(body)}

    for lang in LANGS:
        d = os.path.join(DIST, lang)
        os.makedirs(d)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(build_home(lang, meta))
        open(os.path.join(d, "system-under-pressure.html"), "w", encoding="utf-8").write(build_sup(lang, meta))
        for n in range(1, TOTAL + 1):
            open(os.path.join(d, f"sesi-{n:02d}.html"), "w", encoding="utf-8").write(build_session(lang, n, meta))

    open(os.path.join(DIST, "index.html"), "w", encoding="utf-8").write(ROOT_INDEX.format(site=SITE_URL, company=esc(COMPANY)))
    open(os.path.join(DIST, "404.html"), "w", encoding="utf-8").write(NOT_FOUND)
    open(os.path.join(DIST, "robots.txt"), "w", encoding="utf-8").write(
        f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")

    today = date.today().isoformat()
    urls = []
    for lang in LANGS:
        for path in ["index.html", "system-under-pressure.html"] + [f"sesi-{n:02d}.html" for n in range(1, TOTAL + 1)]:
            urls.append(
                f"  <url><loc>{SITE_URL}/{lang}/{path}</loc><lastmod>{today}</lastmod>"
                f'<xhtml:link rel="alternate" hreflang="id" href="{SITE_URL}/id/{path}"/>'
                f'<xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/en/{path}"/></url>')
    open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")

    open(os.path.join(ROOT, "nginx-roastdc.conf"), "w", encoding="utf-8").write(NGINX_CONF)

    n_files = sum(len(f) for _, _, f in os.walk(DIST))
    report["files"] = n_files
    print(json.dumps(report))


if __name__ == "__main__":
    build()
