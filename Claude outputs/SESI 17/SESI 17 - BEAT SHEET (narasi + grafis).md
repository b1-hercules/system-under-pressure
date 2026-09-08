# SESI 17 — BEAT SHEET (narasi + grafis)
**Judul:** Penjaga Pintu Database: PgBouncer, ProxySQL, & Transaction Pooling
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)

---

### BEAT 0 — HOOK: DAPUR RESTORAN & SATPAM
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Kalau lima ratus orang dibiarkan masuk dapur restoran sekaligus, dapurnya hancur. Tapi kalau satpam menahan mereka di ruang tunggu dan hanya mengizinkan sepuluh orang masuk bergantian, semuanya selesai sepuluh kali lebih cepat."
- **Visual Screen (9:16):**
  - Headline: `PENJAGA PINTU DB`
  - Visual: Gerbang PgBouncer di tengah: Ribuan request masuk di kiri -> disaring jadi 64 koneksi bersih ke DB di kanan.
  - Metrik Utama: `10,000 : 64`
  - Sub-label: `CONNECTION MULTIPLEXING`

---

### BEAT 1 — MULTIPLEXING: DEPAN VS BELAKANG
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Inilah tugas SQL Proxy seperti PgBouncer. Di sisi depan, dia sanggup menahan sepuluh ribu koneksi pod yang idle. Di sisi belakang, dia cuma buka enam puluh empat koneksi fisik ke database."
- **Visual Screen (9:16):**
  - Headline: `FRONTEND VS BACKEND`
  - Visual: Client pool (10,000 idle sockets, RAM hemat) dipetakan ke Server pool (64 busy connections).
  - Metrik Utama: `2 KB / SOCK`
  - Sub-label: `EPOLL CLIENT POOL`

---

### BEAT 2 — TIGA MODE POOLING
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Ada tiga mode. Session pooling menahan koneksi selama user connect. Transaction pooling melepas koneksi begitu query commit selesai. Statement pooling bahkan melepas koneksi per satu query."
- **Visual Screen (9:16):**
  - Headline: `3 MODE POOLING`
  - Visual: 3 kotak mode: Session (Safe), Transaction (95% hemat), Statement (Agresif).
  - Metrik Utama: `TRANSACTION`
  - Sub-label: `RELEASE ON COMMIT`

---

### BEAT 3 — HUKUM ANTREAN: SEDIKIT LEBIH CEPAT
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Kenapa membatasi koneksi justru membuat sistem lebih cepat? Karena enam belas core CPU database bisa fokus menyelesaikan tiap query dalam dua milidetik tanpa context switching dan tanpa berebut kunci data."
- **Visual Screen (9:16):**
  - Headline: `THROUGHPUT NAIK`
  - Visual: Grafik throughput: Tanpa pooler (drop hockey-stick), Dengan pooler (stabil tinggi di batas optimal).
  - Metrik Utama: `2 ms / QUERY`
  - Sub-label: `ZERO CPU THRASHING`

---

### BEAT 4 — JEBAKAN TRANSACTION POOLING
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Tapi hati-hati. Di transaction pooling, query template seperti prepared statement atau set timezone bisa rusak karena koneksi fisik berpindah-pindah antar transaksi yang berbeda."
- **Visual Screen (9:16):**
  - Headline: `JEBAKAN PREPARED`
  - Visual: Error badge `STMT NOT FOUND` akibat koneksi berpindah tanpa reset state.
  - Metrik Utama: `SESSION LEAK`
  - Sub-label: `ORMS MUST BE TUNED`

---

### BEAT 5 — ADMISSION CONTROL
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Kuncinya adalah admission control. Lebih baik menahan antrean beberapa milidetik di gerbang depan, daripada membiarkan database tenggelam dan mati total."
- **Visual Screen (9:16):**
  - Headline: `ADMISSION CONTROL`
  - Visual: Gerbang PgBouncer menahan lonjakan trafik, menjaga utilisasi CPU DB tetap stabil di 65%.
  - Metrik Utama: `65% CPU DB`
  - Sub-label: `PROTECTED ENGINE`

---

### BEAT 6 — RINGKASAN POOLER
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "PgBouncer dan ProxySQL adalah perisai wajib bagi database relasional di arsitektur microservices."
- **Visual Screen (9:16):**
  - Headline: `PGBOUNCER SHIELD`
  - Visual: Ringkasan 3 pilar: Multiplexing 10k:64, Transaction Pooling, CPU Protection.
  - Metrik Utama: `100% STABIL`
  - Sub-label: `HIGH CONCURRENCY READY`

---

### BEAT 7 — TEASER: SESI 18
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Koneksi sudah beres. Tapi bagaimana kalau sembilan puluh lima persen beban query kita ternyata cuma membaca data lama? Lanjut ke Sesi 18: Read Replica."
- **Visual Screen (9:16):**
  - Headline: `SESI 18 READ REPLICA`
  - Visual: Gateway panel menuju Sesi 18 (Read Replica & Replication Lag).
  - Metrik Utama: `NEXT: REPLICA`
  - Sub-label: `SPLIT READ AND WRITE`
