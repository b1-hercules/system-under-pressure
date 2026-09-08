# SESI 11 — BEAT SHEET (narasi + grafis)
**Judul:** Satu Pintu untuk Semua: Reverse Proxy, Buffering, & Rate Limiting
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)
**Mode Visual:** Dark Mode Monitor (`#090D12`), Ikon Native (SVG/Path2D), Metrik Raksasa, Safe Zone (Bawah 400px, Kanan 160px, Atas 200px)

---

## BEAT 0 — HOOK: SATU PINTU, BANYAK TANGGUNG JAWAB (0:00–0:18)
**Narasi:**
> "Load Balancer cuma bagi beban. Tapi **Reverse Proxy** — dia yang jadi **satu-satunya pintu masuk** semua traffic. Terminasi TLS, baca HTTP, buffer request lambat, sajikan file statis, rate limit, dan simpan log. Semua di satu tempat."

**Visual:**
- Satu gerbang besar `ICONS.server` (badge `REVERSE PROXY`) di tengah.
- 6 panah fungsi keluar ke samping (ikon kecil):
  - `ICONS.lock` — TLS Termination
  - `ICONS.gauge` — Buffering
  - `ICONS.database` — Static Offload
  - `ICONS.queue` — Rate Limit
  - `ICONS.warning` — Circuit Breaker
  - `ICONS.globe` — Access Log
- Metrik raksasa: **"1 PINTU"** (100px, mint `#6EB8A6`).
- *Sub-label*: "Semua Fungsi Infrastruktur Di Sini".

---

## BEAT 1 — MASALAH: KLIEN LAMBAT (SLOW CLIENT) (0:18–0:38)
**Narasi:**
> "Bayangkan user mobile sinyal buruk kirim request 1 byte per detik. Tanpa proxy, **thread backend terjebak menunggu**. Cukup ratusan user seperti ini — server mati total (*Slowloris*)."

**Visual:**
- **Kiri (Tanpa Proxy):** `ICONS.globe` (label `SLOW CLIENT`) ──panah lambat bergelombang──► `ICONS.server` (badge `WORKER THREAD` merah `#C97373`, ikon `ICONS.warning`).
- Badge merah besar: **"THREAD BLOCKED"**.
- **Kanan (Dengan Proxy):** `ICONS.globe` ──► `ICONS.server` (Proxy, `ICONS.gauge` hijau) ──buffer penuh──► `ICONS.server` (Backend, burst cepat).
- Badge hijau: **"THREAD BEBAS"**.
- Metrik raksasa: **"BLOCKED"** vs **"BEBAS"**.

---

## BEAT 2 — REQUEST BUFFERING (0:38–0:58)
**Narasi:**
> "Reverse Proxy **menangkap seluruh request lambat** di buffer memory/disk. Baru setelah request utuh, dikirim ke backend dalam satu burst cepat. Backend tidak pernah tahu klien itu lambat."

**Visual:**
- Timeline horizontal (animasi progress):
  1. `START` — Klien mulai kirim (1 byte/detik)
  2. `BUFFERING` — Proxy `ICONS.gauge` mengisi (progress bar 0→100%)
  3. `COMPLETE` — Proxy kirim burst ke Backend `ICONS.server`
  4. `WORKER FREE` — Backend selesai 5ms, thread langsung bebas
- Metrik raksasa: **"BUFFER FULL"** → **"BURST SEND"**.

---

## BEAT 3 — RESPONSE BUFFERING & STATIC OFFLOAD (0:58–1:18)
**Narasi:**
> "Bukan cuma request. **Response buffering** — backend kirim response cepat, proxy simpan, baru kirim pelan ke klien lambat. Thread backend bebaskan seketika. Dan file statis? **Jangan biarkan app handle.** Proxy sajikan langsung dari disk/NVMe + kompresi Gzip/Brotli."

**Visual:**
- Split screen:
  - **Atas:** Response Buffering — Backend `ICONS.server` → `BUFFER` → Klien lambat.
  - **Bawah:** Static Offload — Request `/static/app.js` → Proxy `ICONS.database` → `SERVE FROM DISK` (tidak lewat App).
- Badge: `GZIP ON` `BROTLI ON` `CACHE 1Y`.
- Metrik raksasa: **">90%"** `STATIC OFFLOAD`.

---

## BEAT 4 — RATE LIMITING: TOKEN BUCKET (1:18–1:38)
**Narasi:**
> "Sebelum request sampai logika bisnis (mahal: query DB, hit Redis), **batasi di pintu**. Token Bucket: tiap IP dpt 10 token/detik. Habis token → **HTTP 429** di proxy. Backend tidak tersentuh."

**Visual:**
- Visualisasi Token Bucket:
  - Ember `ICONS.queue` (label `TOKEN BUCKET`) di atas, token `ICONS.gauge` (kuning) tetes 10/detik.
  - Request masuk: `ICONS.globe` → ambil token → `PASS` (hijau) / `DENY 429` (merah `#C97373`).
- Kode NGINX `limit_req` mini di kotak kode gelap.
- Metrik raksasa: **"429 TOO MANY"** (amber `#D4B78A`).

---

## BEAT 5 — CIRCUIT BREAKER & PASSIVE HEALTH CHECK (1:38–2:00)
**Narasi:**
> "Proxy juga jaga backend. Jika `5xx` atau timeout berulang → **Circuit Breaker** buka, hentikan kirim traffic. Lanjut health check aktif; pulih → buka lagi. Zero downtime deploy."

**Visual:**
- State machine 3 state:
  - `HEALTHY` (hijau `ICONS.lock`) ──3x 5xx──► `OPEN / DRAINED` (merah `ICONS.warning`)
  - `OPEN` ──Health Check Pass──► `HALF-OPEN` (amber `#D4B78A`)
  - `HALF-OPEN` ──Test Request OK──► `HEALTHY`
- Anotasi: `max_fails=3 fail_timeout=30s`.
- Metrik raksasa: **"CIRCUIT OPEN"**.

---

## BEAT 6 — TABEL FUNGSI: PROXY vs APP (2:00–2:20)
**Narasi:**
> "Segala hal jaringan/protokol/proteksi di Proxy (murah, skalabel). App cuma bisnis logic. Itu separasi tanggung jawab yang sehat."

**Visual:**
- Matrix 2 kolom bersih (ikon + label singkat):
  - **PROXY (MURAH):** `ICONS.lock` TLS | `ICONS.gauge` Buffer | `ICONS.database` Static | `ICONS.queue` Rate Limit | `ICONS.warning` Circuit Breaker
  - **APP (MAHAL):** `ICONS.server` Business Logic | `ICONS.database` DB Query | `ICONS.queue` Redis/Queue
- Metrik raksasa: **"SEPARASI"** (mint `#6EB8A6`).

---

## BEAT 7 — LEVEL GATEWAY (2:20–2:30)
**Narasi:**
> "Traffic sudah terproteksi & tertata. Tapi kalau user login di Server A lalu request ke Server B — mereka tidak kenal dia. Butuh **State Terpusat**. Lanjut: **Sesi 12 — Stateless adalah Syarat (Redis & Session Store)**."

**Visual:**
- Kotak bergaris tebal (Level 1 Roadmap):
  - `07  Server yang Kamu Pesan` ✅
  - `08  Membesarkan / Memperbanyak` ✅
  - `09  Load Balancer & HAProxy` ✅
  - `10  Layer 4 dan Layer 7` ✅
  - `11  Satu Pintu untuk Semua` ✅ (highlight selesai)
  - `12  Stateless adalah Syarat` → (next)
  - `13  Kontainer Orkestrasi` ...
- Metrik raksasa: **"SESI 12"** (amber `#D4B78A`).
- *Sub-label*: "REDIS • SESSION STORE • DISTRIBUTED LOCK".

---

## CATATAN PRODUKSI (untuk AI Visual)
1. **Ikon Wajib Digunakan:** `ICONS.server`, `ICONS.gauge`, `ICONS.lock`, `ICONS.globe`, `ICONS.database`, `ICONS.queue`, `ICONS.warning`.
2. **Pedoman Visual Layar:** Zero paragraf, metrik 80–120px, Safe Zones (Bottom 400px, Right 160px, Top 200px).
3. **Navigasi:** ← / → / Space. Ekspor `window.__setBeat(n)`, `window.__step(dt)`, `window.__BEATS = 8`.