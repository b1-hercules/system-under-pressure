# SESI 16 — BEAT SHEET (narasi + grafis)
**Judul:** Pods Naik, Database Tumbang: Aritmatika Connection Storm
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)

---

### BEAT 0 — HOOK: PODS NAIK, RESPON MAKIN LAMBAT
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Trafik melonjak, Kubernetes sigap menambah lima puluh pod baru. Tapi anehnya, bukannya makin cepat, sistem justru sepuluh kali lebih lambat dari sebelumnya. Apa yang terjadi?"
- **Visual Screen (9:16):**
  - Headline: `PODS NAIK, DB TUMBANG`
  - Visual: Grid Pods naik pesat, tapi Database di bawah mengeluarkan status `CRITICAL`.
  - Metrik Utama: `10x LAMBAT`
  - Sub-label: `LATENCY EXPLOSION`

---

### BEAT 1 — ARITMATIKA MEMATIKAN
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Lihat hitungan dasarnya. Sepuluh pod masing-masing buka dua puluh koneksi di pool = dua ratus koneksi. Begitu pod naik jadi seratus, ada dua ribu koneksi yang menyerbu satu database."
- **Visual Screen (9:16):**
  - Headline: `ARITMATIKA BADAI`
  - Visual: Rumus: `100 Pods × 20 Pool = 2,000 DB Connections`.
  - Metrik Utama: `2,000 CONN`
  - Sub-label: `EXCEEDS MAX 300`

---

### BEAT 2 — ONGKOS MEMORI PER KONEKSI
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Di PostgreSQL, satu koneksi bukan gratis. Tiap koneksi memakan proses dan memori terpisah. Dua ribu koneksi menghabiskan RAM hanya untuk antrean, merampas jatah Buffer Pool tempat cache data disimpan."
- **Visual Screen (9:16):**
  - Headline: `BUFFER POOL TERKIKIS`
  - Visual: RAM terbagi: Shared Buffers terdesak oleh Connection Overhead.
  - Metrik Utama: `80% HIT`
  - Sub-label: `CACHE FLUSH TO DISK`

---

### BEAT 3 — CPU DAN CONTEXT SWITCHING
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "CPU enam belas core dipaksa membagi waktu untuk dua ribu proses yang berebut giliran. Waktu habis hanya untuk context switching di kernel, bukan untuk mengeksekusi query database."
- **Visual Screen (9:16):**
  - Headline: `CONTEXT SWITCHING`
  - Visual: Core CPU merah, garis-garis koneksi berebut core secara kacau.
  - Metrik Utama: `100% CPU`
  - Sub-label: `KERNEL OVERHEAD`

---

### BEAT 4 — LOCK CONTENTION & IOPS
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Ribuan transaksi juga berebut mengunci baris data yang sama. Antrean lock meledak, disk I/O mentok seratus persen, dan database terkunci rapat."
- **Visual Screen (9:16):**
  - Headline: `LOCK CONTENTION`
  - Visual: Gembok merah bertumpuk di atas tabel DB, antrean transaksi tertahan.
  - Metrik Utama: `100% IOPS`
  - Sub-label: `ROW LOCK DEADLOCK`

---

### BEAT 5 — JEBAKAN MENAIKKAN MAX_CONNECTIONS
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Solusi naif adalah menaikkan max_connections jadi lima ribu. Hasilnya? Database kehabisan memori total dan langsung dimatikan paksa oleh sistem operasi."
- **Visual Screen (9:16):**
  - Headline: `JEBAKAN MAX CONNS`
  - Visual: Limit dinaikkan -> DB Crash dengan status `OOMKILLED`.
  - Metrik Utama: `OOM CRASH`
  - Sub-label: `DATABASE DOWN`

---

### BEAT 6 — RINGKASAN: MEMINDAHKAN BOTTLENECK
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Menambah mesin komputasi tanpa melindungi database hanya memindahkan leher botol ke titik yang paling sulit diperbaiki."
- **Visual Screen (9:16):**
  - Headline: `BOTTLENECK SHIFT`
  - Visual: Pipa lebar di App Layer menyempit drastis di Data Layer.
  - Metrik Utama: `DB IS BOTTLENECK`
  - Sub-label: `PROTECT THE STATE`

---

### BEAT 7 — TEASER: SESI 17
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Bagaimana cara menaruh penjaga pintu di depan database agar dua ribu koneksi pod bisa dilayani hanya dengan seratus koneksi nyata? Lanjut ke Sesi 17."
- **Visual Screen (9:16):**
  - Headline: `SESI 17 CONNECTION POOL`
  - Visual: Gateway panel menuju Sesi 17 (SQL Proxy & Connection Pooler).
  - Metrik Utama: `NEXT: PGBOUNCER`
  - Sub-label: `DATABASE GATEKEEPER`
