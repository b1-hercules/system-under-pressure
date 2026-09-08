# SESI 28 — BEAT SHEET (narasi + grafis)
**Judul:** Melihat Apa yang Terjadi di Dalam: Tiga Pilar Observability (Logs, Metrics, & Traces)
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)

---

### BEAT 0 — HOOK: CPU HIJAU, SISTEM HANCUR
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "CPU dan RAM semua server menunjukkan warna hijau lima belas persen. Tapi jutaan checkout pengguna macet berputar tanpa ada pesan error. Monitoring tradisionalmu buta."
- **Visual Screen (9:16):**
  - Headline: `CPU 15% SISTEM HANCUR`
  - Visual: CPU 15% Hijau tenang vs Ribuan Spinner Checkout Macet.
  - Metrik Utama: `CPU 15% OK`
  - Sub-label: `BLIND TRADITIONAL MONITORING`

---

### BEAT 1 — TIGA PILAR OBSERVABILITY
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Inilah Tiga Pilar Observability modern: Metrics untuk tahu ada yang salah, Traces untuk tahu di mana letak masalahnya, dan Logs untuk tahu penyebab pastinya."
- **Visual Screen (9:16):**
  - Headline: `3 PILAR OBSERVABILITY`
  - Visual: Segitiga Emas: Metrics (Prometheus) + Traces (Jaeger) + Logs (Loki).
  - Metrik Utama: `METRICS TRACES LOGS`
  - Sub-label: `THE GOLDEN TRIAD`

---

### BEAT 2 — METODE RED DI METRICS
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Gunakan metode RED: Rate untuk laju trafik masuk, Errors untuk persentase kegagalan, dan Duration untuk histogram latensi persentil p99."
- **Visual Screen (9:16):**
  - Headline: `METODE RED METRICS`
  - Visual: 3 Gauge Meter: Rate (5k QPS), Errors (0.01%), Duration (p99 120ms).
  - Metrik Utama: `p99 LATENCY`
  - Sub-label: `RATE ERRORS DURATION`

---

### BEAT 3 — DISTRIBUTED TRACING: WATERFALL SPAN
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Satu Trace ID dialirkan melintasi puluhan microservices. Waterfall chart langsung membongkar bahwa kueri MySQL lock di service pembayaran memakan waktu satu detik."
- **Visual Screen (9:16):**
  - Headline: `WATERFALL TRACE SPAN`
  - Visual: Span Chart: Gateway (1.2s) -> Auth (10ms) -> Cart (15ms) -> MySQL Lock (1.13s MERAH).
  - Metrik Utama: `TRACE ID #8921`
  - Sub-label: `OPENTELEMETRY SPAN TREE`

---

### BEAT 4 — STRUCTURED JSON LOGS
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Cukup salin Trace ID yang merah ke Grafana Loki. Structured JSON log langsung menampilkan baris kode exact penyebab kegagalan dalam tempo satu detik."
- **Visual Screen (9:16):**
  - Headline: `STRUCTURED JSON LOG`
  - Visual: Log Box terformat rapi: `{ trace_id: "8921", error: "Lock wait timeout", row: 9821 }`.
  - Metrik Utama: `1s DISCOVERY`
  - Sub-label: `EXACT ROOT CAUSE FOUND`

---

### BEAT 5 — ALUR INVESTIGASI 60 DETIK
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Investigasi tuntas dalam enam puluh detik: Prometheus memicu alert, Grafana Tempo menemukan span merah, dan Loki membongkar kueri penyebab lock."
- **Visual Screen (9:16):**
  - Headline: `60s TRIAGE FLOW`
  - Visual: Alert (0-10s) -> Trace Span (11-30s) -> Exact Log (31-60s) -> Fix Landed.
  - Metrik Utama: `60s MTTR`
  - Sub-label: `FAST INCIDENT RESOLUTION`

---

### BEAT 6 — RANGKUMAN LENGKAP 28 SESI
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Dua puluh delapan sesi selesai! Dari anatomi mesin tunggal, scaling multi-server, arsitektur basis data, hingga sistem terdistribusi berskala masif."
- **Visual Screen (9:16):**
  - Headline: `28 SESI SELESAI`
  - Visual: 4 Level Terbuka Penuh: L0 Mesin, L1 Multi-Server, L2 Database, L3 Terdistribusi.
  - Metrik Utama: `28 SESI 100%`
  - Sub-label: `SYSTEM UNDER PRESSURE COMPLETE`

---

### BEAT 7 — CURRICULUM MASTER GRADUATION
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Kamu telah menguasai cara membangun sistem yang tidak pernah menyerah di bawah tekanan. Selamat menjadi Performance & System Architect."
- **Visual Screen (9:16):**
  - Headline: `SYSTEM ARCHITECT`
  - Visual: Golden Badge & Master Certificate of Completion "SYSTEM UNDER PRESSURE".
  - Metrik Utama: `MASTERED`
  - Sub-label: `SYSTEMS UNDER PRESSURE ARCHITECT`
