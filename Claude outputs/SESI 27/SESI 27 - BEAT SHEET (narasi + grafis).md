# SESI 27 — BEAT SHEET (narasi + grafis)
**Judul:** Menampung Beban Tanpa Menunggu: Message Queue, Backpressure, & DLQ
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)

---

### BEAT 0 — HOOK: JANGAN TAHAN USER
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "User menekan tombol beli, jangan suruh dia menunggu lima belas detik sampai server selesai membuat PDF dan mengirim tiga email. Pisahkan proses sinkron dan asinkron."
- **Visual Screen (9:16):**
  - Headline: `PISAHKAN PROSES ASYNC`
  - Visual: Sync Hot Path (20 ms response) vs Async Worker Queue.
  - Metrik Utama: `20 ms HOT PATH`
  - Sub-label: `IMMEDIATE 202 ACCEPTED`

---

### BEAT 1 — DUA RAJA BROKER: KAFKA VS RABBITMQ
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Ada dua pola utama: RabbitMQ untuk antrean tugas berbasis pesan yang dihapus setelah selesai, dan Kafka untuk log event permanen yang bisa dibaca ulang."
- **Visual Screen (9:16):**
  - Headline: `KAFKA VS RABBITMQ`
  - Visual: RabbitMQ (Task Queue Pop) vs Kafka (Append-Only Commit Log Replay).
  - Metrik Utama: `LOG VS QUEUE`
  - Sub-label: `BROKER ARCHITECTURE`

---

### BEAT 2 — CONSUMER LAG: METRIK PALING JUJUR
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Metrik paling jujur di dunia asinkron adalah Consumer Lag. Selisih antara pesan yang masuk dan yang selesai diproses. Jika lag meroket, sistemmu sedang tertimbun."
- **Visual Screen (9:16):**
  - Headline: `CONSUMER LAG ALERT`
  - Visual: Producer Ingress (5.000/s) vs Consumer (1.000/s) -> Lag menumpuk 40.000 items.
  - Metrik Utama: `40,000 LAG`
  - Sub-label: `UNPROCESSED BACKLOG`

---

### BEAT 3 — MEKANISME BACKPRESSURE
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Pasang Backpressure. Saat penampung hilir mulai sesak napas, ia mengirim sinyal rem ke produsen hulu untuk memperlambat laju semburan data."
- **Visual Screen (9:16):**
  - Headline: `SIGNAL BACKPRESSURE`
  - Visual: Consumer overload -> Sinyal REM ke Producer -> Flow rate disesuaikan otomatis.
  - Metrik Utama: `FLOW CONTROL`
  - Sub-label: `UPSTREAM THROTTLING`

---

### BEAT 4 — POISON PILL & DEAD LETTER QUEUE
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Awas pesan beracun: Poison Pill! Satu payload rusak bisa membuat worker crash berulang tanpa henti. Karantina pesan gagal ke Dead Letter Queue setelah tiga percobaan."
- **Visual Screen (9:16):**
  - Headline: `DEAD LETTER QUEUE (DLQ)`
  - Visual: Poison Pill (Merah) -> 3x Retry Gagal -> Diisolasi ke DLQ -> Antrean utama lancar.
  - Metrik Utama: `3x RETRY -> DLQ`
  - Sub-label: `POISON PILL ISOLATION`

---

### BEAT 5 — POLA ARSITEKTUR ASYNC AMAN
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Pastikan consumer bersifat idempotent, monitor consumer lag secara real-time, dan pisahkan DLQ alert untuk inspeksi manual engineer."
- **Visual Screen (9:16):**
  - Headline: `ATURAN MAIN ASYNC`
  - Visual: Idempotent Consumer, Real-time Lag Dashboard, Auto-scaling Workers.
  - Metrik Utama: `IDEMPOTENT`
  - Sub-label: `SAFE EVENT CONSUMPTION`

---

### BEAT 6 — RINGKASAN SESI 27
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Message queue adalah peredam kejut terbaik sistem terdistribusi. Menampung beban lonjakan tanpa pernah membuat layar pengguna macet."
- **Visual Screen (9:16):**
  - Headline: `SESI 27 SUMMARY`
  - Visual: 3 Pilar: Async Decoupling, Consumer Lag Health, Poison Pill DLQ.
  - Metrik Utama: `ASYNC BUFFERED`
  - Sub-label: `SHOCK ABSORBER READY`

---

### BEAT 7 — TEASER: SESI 28
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Bagaimana cara menangkis serbuan jutaan request jahat bot scraper dan serangan DDoS di pintu gerbang utama? Lanjut ke Sesi 28."
- **Visual Screen (9:16):**
  - Headline: `MEMBATASI ARUS`
  - Visual: Teaser: Pintu gerbang Rate Limiter & Token Bucket menangkis banjir bot.
  - Metrik Utama: `SESI 28`
  - Sub-label: `RATE LIMITING & TOKEN BUCKET`
