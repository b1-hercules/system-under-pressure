# SESI 22 — BEAT SHEET (narasi + grafis)
**Judul:** Ketika Layanan Dipecah: Dari Monolith ke Microservices & Bahaya Fan-Out
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)

---

### BEAT 0 — HOOK: 1 KLIK = 30 PANGGILAN
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Memecah aplikasi besar menjadi microservices terdengar keren. Sampai kamu sadar bahwa satu klik pengguna di aplikasi diam-diam memicu 30 panggilan jaringan internal."
- **Visual Screen (9:16):**
  - Headline: `BAHAYA FAN-OUT`
  - Visual: 1 User Click -> API Gateway -> 30 Microservice arrows meledak keluar.
  - Metrik Utama: `1 : 30 CALLS`
  - Sub-label: `REQUEST AMPLIFICATION`

---

### BEAT 1 — MONOLITH VS MICROSERVICES
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Di Monolith, fungsi dipanggil di memori dalam nol koma nol satu milidetik. Di microservices, fungsi itu menjadi panggilan HTTP lintas kabel fisik yang bisa delay atau hilang."
- **Visual Screen (9:16):**
  - Headline: `MEMORY VS NETWORK`
  - Visual: Memory Function (0.01 ms) vs Network RPC (30 ms).
  - Metrik Utama: `3,000x SLOWER`
  - Sub-label: `NETWORK HOP LATENCY`

---

### BEAT 2 — ARITMATIKA TAIL LATENCY (P99 TRAP)
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Inilah jebakan matematisnya: jika setiap service punya reliabilitas 99%, maka 30 service paralel membuat 26% request pengguna berakhir lambat atau gagal total!"
- **Visual Screen (9:16):**
  - Headline: `TAIL LATENCY TRAP`
  - Visual: Rumus: $0.99^{30} = 74\%$. Grafik kegagalan akumulatif menumpuk.
  - Metrik Utama: `26% FAIL`
  - Sub-label: `0.99 ^ 30 SERVICES`

---

### BEAT 3 — API GATEWAY & BFF PATTERN
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Solusi lapis pertama: pasang API Gateway atau Backend For Frontend. Satukan puluhan respons internal menjadi satu payload ringkas sebelum dikirim ke smartphone pengguna."
- **Visual Screen (9:16):**
  - Headline: `API GATEWAY & BFF`
  - Visual: Mobile Client -> BFF Gateway -> Parallel Aggregate downstream services.
  - Metrik Utama: `PARALLEL AGGREGATE`
  - Sub-label: `ONE CLEAN INGRESS`

---

### BEAT 4 — GRACEFUL DEGRADATION
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Jangan batalkan seluruh layar hanya karena service rekomendasi timeout. Kirim halaman utama dengan section rekomendasi kosong atau fallback statis."
- **Visual Screen (9:16):**
  - Headline: `GRACEFUL DEGRADATION`
  - Visual: Dashboard UI: Header OK, Cart OK, Promo OK, Recommendation FALLBACK.
  - Metrik Utama: `PARTIAL SUCCESS`
  - Sub-label: `FALLBACK CONTENT`

---

### BEAT 5 — STANDAR ARSITEKTUR AMAN
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Terapkan batas kedalaman fan-out maksimal, gunakan panggilan paralel asinkron, dan tentukan SLA timeout ketat untuk setiap service hilir."
- **Visual Screen (9:16):**
  - Headline: `ATURAN MAIN FAN-OUT`
  - Visual: Max Fanout Depth, Strict Async Non-Blocking, Default Timeout SLA.
  - Metrik Utama: `NON-BLOCKING`
  - Sub-label: `ASYNC PARALLEL CALLS`

---

### BEAT 6 — RINGKASAN SESI 22
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Microservices memberi kemudahan organisasi tim, tapi menuntut disiplin penanganan latensi jaringan yang sangat ketat."
- **Visual Screen (9:16):**
  - Headline: `SESI 22 SUMMARY`
  - Visual: Ringkasan 3 pilar: Parallel Fanout, BFF Aggregator, Graceful Fallback.
  - Metrik Utama: `CONTROLLED FAN-OUT`
  - Sub-label: `LATENCY RESILIENT`

---

### BEAT 7 — TEASER: SESI 23
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Tiga puluh panggilan internal per satu request. Tapi dengan bahasa apa layanan-layanan itu saling bicara — dan berapa byte yang dibayar untuk setiap kata? Lanjut ke Sesi 23."
- **Visual Screen (9:16):**
  - Headline: `BAHASA ANTAR LAYANAN`
  - Visual: Teaser: tiga ikon layanan saling bicara dengan tiga bentuk balon bicara berbeda (REST, gRPC, GraphQL).
  - Metrik Utama: `SESI 23`
  - Sub-label: `REST · gRPC · GRAPHQL`
