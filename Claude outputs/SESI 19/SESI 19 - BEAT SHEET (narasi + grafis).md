# SESI 19 — BEAT SHEET (narasi + grafis)
**Judul:** Menunda Pertanyaan ke Database: Redis Cache & Thundering Herd
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)

---

### BEAT 0 — HOOK: 10.000 PERTANYAAN SAMA
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Kalau sepuluh ribu orang menanyakan hal yang sama persis dalam satu detik, bertanya ke database sepuluh ribu kali adalah pemborosan fatal. Tunda pertanyaan itu di memori."
- **Visual Screen (9:16):**
  - Headline: `TUNDA KE DATABASE`
  - Visual: 10.000 user requests -> Diserap oleh Redis RAM Cache -> Database tetap tenang.
  - Metrik Utama: `10,000 REQ`
  - Sub-label: `ABSORBED IN RAM`

---

### BEAT 1 — POLA CACHE-ASIDE
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Dengan pola Cache-Aside, aplikasi mengecek Redis lebih dulu. Kalau ada—Cache Hit—data kembali dalam setengah milidetik. Kalau tidak ada—Cache Miss—baru tanya database dan simpan hasilnya di Redis."
- **Visual Screen (9:16):**
  - Headline: `POLA CACHE-ASIDE`
  - Visual: Alur: App -> 1. Redis (Hit 0.5ms) / 2. DB (Miss 25ms) -> Set TTL.
  - Metrik Utama: `0.5 ms HIT`
  - Sub-label: `SUB-MILLISECOND RAM`

---

### BEAT 2 — ARITMATIKA HIT RATIO
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Lihat aritmatika Hit Ratio. Di angka sembilan puluh sembilan persen, rata-rata respon sistem cuma satu setengah milidetik. Tapi begitu hit ratio turun ke delapan puluh persen, database langsung menanggung beban dua puluh kali lipat lebih berat."
- **Visual Screen (9:16):**
  - Headline: `ARITMATIKA HIT RATIO`
  - Visual: Perbandingan: Hit 99% (1.5ms, 1% ke DB) vs Hit 80% (10.8ms, 20% ke DB).
  - Metrik Utama: `99% HIT`
  - Sub-label: `1.49ms EFFECTIVE TIME`

---

### BEAT 3 — CARA #1: CACHE STAMPEDE
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Tapi cache bisa membunuhmu. Pertama: Cache Stampede. Saat satu data flash sale expired tepat di detik ke-60, ribuan request serentak mengalami Cache Miss dan menyerbu database bersamaan."
- **Visual Screen (9:16):**
  - Headline: `THUNDERING HERD`
  - Visual: Key TTL = 0s -> 5.000 request tembus serentak ke Database -> DB Spike Merah.
  - Metrik Utama: `TTL EXPIRED`
  - Sub-label: `STAMPEDE TO DATABASE`

---

### BEAT 4 — CARA #2: HOT KEY & BIG KEY
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Kedua: Hot Key. Satu produk viral diakses jutaan kali, membuat satu core Redis mentok seratus persen. Ketiga: Big Key, payload JSON puluhan megabyte yang memblokir antrean Redis."
- **Visual Screen (9:16):**
  - Headline: `HOT KEY & BIG KEY`
  - Visual: Satu node Redis CPU 100% merah karena 1 key viral, memblokir thread.
  - Metrik Utama: `100% REDIS CPU`
  - Sub-label: `SINGLE CORE SATURATED`

---

### BEAT 5 — CARA #3: COLD CACHE RESTART
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Ketiga: Cold Start. Begitu Redis baru di-restart, seluruh cache kosong. Jutaan trafik publik langsung menghantam database mentah-mentah. Solusinya: lakukan Cache Warming sebelum buka gerbang."
- **Visual Screen (9:16):**
  - Headline: `COLD RESTART TRAP`
  - Visual: Cache kosong (0% Hit) -> Seluruh panah merah menembus ke DB.
  - Metrik Utama: `0% HIT RATIO`
  - Sub-label: `WARMING REQUIRED`

---

### BEAT 6 — RINGKASAN CACHE STRATEGY
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Cache in-memory adalah penyelamat database terbaik, selama kamu memasang mutex lock dan strategi warming yang benar."
- **Visual Screen (9:16):**
  - Headline: `CACHE DEFENSE`
  - Visual: Ringkasan 3 pilar: Cache-Aside Flow, Mutex Stampede Lock, Cache Warming.
  - Metrik Utama: `99.9% SHIELD`
  - Sub-label: `DATABASE FULLY OFFLOADED`

---

### BEAT 7 — TEASER: SESI 20
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Beban baca sudah selesai. Tapi bagaimana kalau data transaksi kita sudah puluhan terabyte dan satu server database fisik tidak lagi muat? Lanjut ke Sesi 20: Database Sharding."
- **Visual Screen (9:16):**
  - Headline: `SESI 20 DB SHARDING`
  - Visual: Gateway panel menuju Sesi 20 (Partitioning, Sharding, & Saga).
  - Metrik Utama: `NEXT: SHARDING`
  - Sub-label: `SPLIT THE ENTIRE DATABASE`
