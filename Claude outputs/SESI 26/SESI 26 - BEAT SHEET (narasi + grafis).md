# SESI 26 — BEAT SHEET (narasi + grafis)
**Judul:** Ketika Semua Mencoba Lagi: Retry Storms, Jitter, & Backoff
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)

---

### BEAT 0 — HOOK: BADAI RETRY SERENTAK
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Niat baik aplikasi untuk mencoba kembali request yang gagal justru membunuh server yang baru saja selesai restart. Ini bencana badai retry."
- **Visual Screen (9:16):**
  - Headline: `BADAI RETRY SERENTAK`
  - Visual: 10.000 klien retry serentak -> Server meledak 2x QPS.
  - Metrik Utama: `2x TRAFFIC SPIKE`
  - Sub-label: `SYNCHRONIZED RETRY STORM`

---

### BEAT 1 — EXPONENTIAL BACKOFF
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Langkah pertama: Exponential Backoff. Gandakan waktu tunggu setiap kegagalan: seratus milidetik, dua ratus, empat ratus, delapan ratus."
- **Visual Screen (9:16):**
  - Headline: `EXPONENTIAL BACKOFF`
  - Visual: Rumus: $2^n \times \text{Base}$. Tangga waktu tunggu meningkat tajam.
  - Metrik Utama: `2 ^ n BACKOFF`
  - Sub-label: `EXPANDING DELAY INTERVALS`

---

### BEAT 2 — JEBAKAN GELOMBANG HARMONIK
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Tapi backoff saja belum cukup. Jika ribuan klien gagal bersamaan, gelombang lonjakan trafik hanya bergeser waktu dan tetap memukul server secara harmonik."
- **Visual Screen (9:16):**
  - Headline: `HARMONIC SPIKES`
  - Visual: Grafik gelombang kejut periodik memukul server di detik ke-1, ke-2, ke-4.
  - Metrik Utama: `HARMONIC SPIKES`
  - Sub-label: `SYNCHRONIZED SHOCKWAVES`

---

### BEAT 3 — FULL JITTER: DERAU ACAK
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Suntikkan derau acak: Full Jitter. Waktu tunggu diacak antara nol hingga batas maksimal. Trafik padat seketika terurai menyebar rata."
- **Visual Screen (9:16):**
  - Headline: `FULL JITTER FORMULA`
  - Visual: Rumus $\text{Random}(0, 2^n \times \text{Base})$. Gelombang trafik berubah jadi garis datar tenang.
  - Metrik Utama: `SMOOTH FLAT QPS`
  - Sub-label: `RANDOMIZED SPREAD`

---

### BEAT 4 — IDEMPOTENCY KEY
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Jangan sampai user dipotong dua kali saat retry! Pasang Idempotency Key. Server tahu ini transaksi yang sama dan hanya memproses sekali."
- **Visual Screen (9:16):**
  - Headline: `IDEMPOTENCY KEY`
  - Visual: 3x Retry Bayar dengan UUID sama -> 1x Potong Saldo, 2x Replay Response.
  - Metrik Utama: `1x ONLY CHARGE`
  - Sub-label: `X-IDEMPOTENCY-KEY UUID`

---

### BEAT 5 — RETRY BUDGET
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Pasang batas kuota Retry Budget di level Gateway. Maksimal hanya sepuluh persen trafik yang boleh retry agar sistem tidak kebanjiran."
- **Visual Screen (9:16):**
  - Headline: `RETRY BUDGET`
  - Visual: Meteran kuota retry: Max 10% kuota. Sisa request langsung fail-fast.
  - Metrik Utama: `MAX 10% RETRY`
  - Sub-label: `ENVOY RETRY BUDGET`

---

### BEAT 6 — RINGKASAN SESI 26
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Jangan pernah me-retry secara membabi-buta. Selalu kombinasikan Exponential Backoff, Full Jitter, Idempotency, dan Retry Budget."
- **Visual Screen (9:16):**
  - Headline: `SESI 26 SUMMARY`
  - Visual: 4 Pilar: Backoff + Full Jitter + Idempotency Key + Retry Budget.
  - Metrik Utama: `STORM RESILIENT`
  - Sub-label: `SAFE CLIENT RETRY`

---

### BEAT 7 — TEASER: SESI 27
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Bagaimana cara menampung jutaan request tanpa membuat pengguna menunggu di depan layar? Lanjut ke Sesi 27: Message Queue & Backpressure."
- **Visual Screen (9:16):**
  - Headline: `MESSAGE QUEUE BUFFER`
  - Visual: Teaser: Antrean antarmuka Kafka / RabbitMQ menampung beban tanpa delay.
  - Metrik Utama: `SESI 27`
  - Sub-label: `MESSAGE QUEUE & BACKPRESSURE`
