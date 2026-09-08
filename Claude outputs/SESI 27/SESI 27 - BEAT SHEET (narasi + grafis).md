# SESI 27 — BEAT SHEET (narasi + grafis)
**Judul:** Menembak Server Sendiri: Load Testing, Spike Testing, & Chaos Engineering
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)

---

### BEAT 0 — HOOK: BUNUH SERVER SENDIRI
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Jangan tunggu flash sale jam dua belas malam untuk tahu servermu bakal meledak. Tembak dan bunuh servermu sendiri secara sengaja saat jam kerja siang hari."
- **Visual Screen (9:16):**
  - Headline: `TEMBAK SERVER SENDIRI`
  - Visual: Meriam Load Test k6 menembakkan 10.000 QPS ke server target.
  - Metrik Utama: `10,000 QPS`
  - Sub-label: `SIMULATED PRODUCTION LOAD`

---

### BEAT 1 — KEHANCURAN STAGING ENVIRONMENT
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Testing di localhost sering menipu: data kosong, latensi nol milidetik, dan konkurensi satu orang. Di production, lima puluh juta baris data akan memakan habis memorimu."
- **Visual Screen (9:16):**
  - Headline: `ILUSI LOCALHOST`
  - Visual: Staging (100 rows, 0 ms) vs Production (50M rows, 30 ms network hop).
  - Metrik Utama: `50M ROWS`
  - Sub-label: `REAL WORLD PRODUCTION GAP`

---

### BEAT 2 — TAKSONOMI 5 UJI BEBAN
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Ada lima jenis uji beban: Smoke untuk fungsi dasar, Load untuk beban normal, Stress untuk mencari titik patah, Spike untuk lonjakan kilat, dan Soak untuk mencari kebocoran memori."
- **Visual Screen (9:16):**
  - Headline: `5 JENIS UJI BEBAN`
  - Visual: 5 Pola Beban: Smoke, Load, Stress, Spike, Soak (24h).
  - Metrik Utama: `5 TEST TYPES`
  - Sub-label: `COMPREHENSIVE TEST SUITE`

---

### BEAT 3 — SOAK TEST: PEMBURU MEMORY LEAK
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Soak test menahan beban konstan selama dua puluh empat jam. Jika grafik RAM naik terus menyerupai anak tangga, ada memory leak tersembunyi yang akan meledak minggu depan."
- **Visual Screen (9:16):**
  - Headline: `SOAK TEST LEAK HUNTER`
  - Visual: Grafik RAM menanjak pelan (Staircase) -> OOM Crash di jam ke-20.
  - Metrik Utama: `24h SOAK`
  - Sub-label: `MEMORY LEAK DETECTION`

---

### BEAT 4 — CHAOS ENGINEERING: NETFLIX MONKEY
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Dipelopori Netflix: Chaos Monkey mematikan pod dan memutuskan kabel jaringan secara acak. Tujuannya membuktikan bahwa sistem bisa pulih otomatis tanpa bantuan manusia."
- **Visual Screen (9:16):**
  - Headline: `CHAOS MONKEY ATTACK`
  - Visual: 1 Pod mati mendadak -> K8s Auto-Heal & Traffic Reroute dalam 800 ms.
  - Metrik Utama: `800 ms HEAL`
  - Sub-label: `CHAOS INJECTION EXPERIMENT`

---

### BEAT 5 — THRESHOLD CI/CD K6
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Tulis load test sebagai kode di k6. Kunci batas toleransi: p95 di bawah dua ratus milidetik dan error rate di bawah satu persen di pipeline CI/CD."
- **Visual Screen (9:16):**
  - Headline: `K6 AS CODE`
  - Visual: Script k6: p95 < 200ms, Error < 1%. Integrasi otomatis di Git PR.
  - Metrik Utama: `p95 < 200ms`
  - Sub-label: `CI/CD PERFORMANCE GATES`

---

### BEAT 6 — RINGKASAN SESI 27
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Uji sistemmu sampai patah. Ketahui batas kapasitas maksimum arsitekturmu sebelum pengguna yang membuktikannya padamu."
- **Visual Screen (9:16):**
  - Headline: `SESI 27 SUMMARY`
  - Visual: 3 Pilar: Stress & Spike Testing, 24h Soak Test, Chaos Simulation.
  - Metrik Utama: `BATTLE TESTED`
  - Sub-label: `PRODUCTION CONFIDENCE`

---

### BEAT 7 — TEASER: SESI 28 (FINAL GRAND FINALE)
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Bagaimana cara membedah isi perut ratusan microservices saat terjadi keanehan di tengah malam? Lanjut ke Sesi 28: Tiga Pilar Observability."
- **Visual Screen (9:16):**
  - Headline: `SESI 28: THE FINALE`
  - Visual: Dashboard Grafana & Tracing Span menyala di ruang gelap.
  - Metrik Utama: `GRAND FINALE`
  - Sub-label: `LOGS, METRICS, & TRACES`
