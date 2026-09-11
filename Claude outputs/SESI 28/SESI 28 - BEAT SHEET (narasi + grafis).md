# SESI 28 — BEAT SHEET (narasi + grafis)
**Judul:** Membatasi Arus: Rate Limiting, Leaky Bucket, & Token Bucket
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)

---

### BEAT 0 — HOOK: BERANI BILANG TIDAK
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Kemampuan terpenting server bukan melayani semua orang, melainkan berani mengatakan TIDAK kepada sepuluh persen permintaan demi menyelamatkan sembilan puluh persen lainnya."
- **Visual Screen (9:16):**
  - Headline: `BERANI BILANG TIDAK`
  - Visual: 1.000 Request -> Rate Limiter -> 100 Lolos (Hijau), 900 Ditolak 429 (Kuning/Merah).
  - Metrik Utama: `HTTP 429`
  - Sub-label: `TOO MANY REQUESTS`

---

### BEAT 1 — ANATOMI BOUNDARY BURST
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Algoritma Fixed Window punya celah berbahaya: seratus request di detik lima puluh sembilan dan seratus di detik nol satu menghantam dua ratus request dalam dua detik."
- **Visual Screen (9:16):**
  - Headline: `BOUNDARY BURST TRAP`
  - Visual: Window 1 (100 req) + Window 2 (100 req) bertabrakan di perbatasan menit.
  - Metrik Utama: `2x SPIKE`
  - Sub-label: `FIXED WINDOW FLAW`

---

### BEAT 2 — TOKEN BUCKET: IZINKAN BURST
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Token Bucket: ember diisi token konstan. Request mengambil token. Sangat fleksibel karena mengizinkan burst trafik mendadak selama token masih ada."
- **Visual Screen (9:16):**
  - Headline: `TOKEN BUCKET ALGO`
  - Visual: Ember Token terisi konstan -> Request ambil token -> Token habis = Tolak.
  - Metrik Utama: `BURST ALLOWED`
  - Sub-label: `TOKEN REFILL RATE`

---

### BEAT 3 — LEAKY BUCKET: ALIRAN KONSTAN
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Leaky Bucket: request ditampung di ember bocor dan dikeluarkan dengan kecepatan konstan. Menghasilkan aliran trafik keluar yang sangat mulus."
- **Visual Screen (9:16):**
  - Headline: `LEAKY BUCKET ALGO`
  - Visual: Beban masuk berombak -> Keluar lewat keran bocor konstan halus.
  - Metrik Utama: `CONSTANT FLOW`
  - Sub-label: `SMOOTH OUTFLOW RATE`

---

### BEAT 4 — REDIS DISTRIBUTED LIMITER
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Di sistem multi-server, simpan status limit di Redis terpusat menggunakan Lua Script agar pengecekan kuota selesai dalam nol koma lima milidetik tanpa race condition."
- **Visual Screen (9:16):**
  - Headline: `REDIS LUA SCRIPT`
  - Visual: Multi-Gateway memanggil Central Redis Lua Script secara atomik.
  - Metrik Utama: `0.5 ms CHECK`
  - Sub-label: `ATOMIC REDIS TOKEN BUCKET`

---

### BEAT 5 — STANDAR HEADER 429
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Beri tahu klien secara sopan dengan header standar: Retry-After tiga puluh detik dan sisa kuota yang masih tersedia."
- **Visual Screen (9:16):**
  - Headline: `RESPONSE HEADERS`
  - Visual: HTTP 429 + Retry-After: 30s + X-RateLimit-Remaining: 0.
  - Metrik Utama: `RETRY-AFTER: 30s`
  - Sub-label: `CLIENT POLITE GUIDANCE`

---

### BEAT 6 — RINGKASAN SESI 28
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Pasang rate limiting di pintu terluar untuk melindungi basis data dan backend dari serbuan scraper liar dan serangan lonjakan trafik."
- **Visual Screen (9:16):**
  - Headline: `SESI 28 SUMMARY`
  - Visual: 3 Pilar: Token/Leaky Bucket, Redis Distributed Lua, 429 Retry-After.
  - Metrik Utama: `INGRESS PROTECTED`
  - Sub-label: `RATE LIMITING ACTIVE`

---

### BEAT 7 — TEASER: SESI 29
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Bagaimana cara membuktikan sistem kita benar-benar tahan banting sebelum hari peluncuran? Kita tembak server sendiri di Sesi 29."
- **Visual Screen (9:16):**
  - Headline: `TEMBAK SERVER SENDIRI`
  - Visual: Teaser: Load test meriam k6 & Chaos Engineering menyuntikkan kegagalan.
  - Metrik Utama: `SESI 29`
  - Sub-label: `LOAD TESTING & CHAOS ENG`
