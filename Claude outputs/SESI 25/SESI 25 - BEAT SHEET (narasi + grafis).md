# SESI 25 — BEAT SHEET (narasi + grafis)
**Judul:** Efek Domino: Cascading Failure, Timeout, & Circuit Breaker
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)

---

### BEAT 0 — HOOK: SATU SERVICE MELAMBAT, SEMUA MATI
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Satu layanan pembayaran di ujung jaringan melambat sepuluh detik. Dalam dua menit, seluruh sistem e-commerce tumbang total. Inilah efek domino kegagalan berantai."
- **Visual Screen (9:16):**
  - Headline: `EFEK DOMINO RUSAK`
  - Visual: Payment melambat -> Order habis thread -> Gateway 504 -> All Crash.
  - Metrik Utama: `DOMINO CRASH`
  - Sub-label: `CASCADING FAILURE CHAIN`

---

### BEAT 1 — ANATOMI THREAD STARVATION
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Tanpa batas timeout ketat, worker thread tertahan menunggu balasan. Dua ratus request masuk, dua ratus thread terkunci, dan server membeku kehabisan napas."
- **Visual Screen (9:16):**
  - Headline: `THREAD EXHAUSTION`
  - Visual: 200/200 worker threads status BLOCKED menunggu downstream.
  - Metrik Utama: `100% BLOCKED`
  - Sub-label: `THREAD POOL DEPLETED`

---

### BEAT 2 — PRINSIP CIRCUIT BREAKER (SEKRING)
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Solusinya adalah Circuit Breaker. Seperti sekring listrik di rumah, ia memantau rasio kegagalan. Jika bahaya, sirkuit langsung putus seketika."
- **Visual Screen (9:16):**
  - Headline: `SEKRING SISTEM`
  - Visual: Tiga status Circuit Breaker: CLOSED (Hijau), OPEN (Merah), HALF-OPEN (Kuning).
  - Metrik Utama: `FAIL-FAST 0ms`
  - Sub-label: `CIRCUIT BREAKER PATTERN`

---

### BEAT 3 — STATUS OPEN: POTONG ARUS
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Saat status OPEN, request berikutnya langsung ditolak dalam nol milidetik dengan fallback response, memberi waktu bagi downstream untuk pulih."
- **Visual Screen (9:16):**
  - Headline: `STATUS OPEN (TRIPPED)`
  - Visual: Request masuk langsung mental di Gateway tanpa menyentuh service downstream yang sekarat.
  - Metrik Utama: `0 ms REJECT`
  - Sub-label: `PROTECT DOWNSTREAM`

---

### BEAT 4 — STATUS HALF-OPEN: PROBE UJI COBA
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Setelah masa istirahat tiga puluh detik, status berubah menjadi Half-Open. Beberapa request uji coba dikirim untuk memastikan service hilir sudah sehat kembali."
- **Visual Screen (9:16):**
  - Headline: `HALF-OPEN PROBE`
  - Visual: Sirkuit mengirim 5 request percobaan. Jika 200 OK -> Sirkuit CLOSED kembali normal.
  - Metrik Utama: `PROBE TEST`
  - Sub-label: `AUTO RECOVERY CHECK`

---

### BEAT 5 — BULKHEAD: SEKAT KOMPARTEMEN
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Terapkan Bulkhead pattern. Sekat kolam thread untuk tiap service. Jika SMS provider macet, katalog produk tetap melaju kencang tanpa terganggu."
- **Visual Screen (9:16):**
  - Headline: `BULKHEAD ISOLASI`
  - Visual: Kompartemen kapal terisolasi: Pool Catalog (50), Pool SMS (10). SMS bocor, Catalog aman.
  - Metrik Utama: `ISOLATED POOLS`
  - Sub-label: `COMPARTMENTALIZATION`

---

### BEAT 6 — RINGKASAN SESI 25
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Sistem tangguh bukan sistem yang tidak pernah gagal, melainkan sistem yang membatasi radius kehancuran saat kegagalan terjadi."
- **Visual Screen (9:16):**
  - Headline: `SESI 25 SUMMARY`
  - Visual: 3 Pilar: Strict Timeout SLA, Circuit Breaker Trip, Bulkhead Compartment.
  - Metrik Utama: `FAULT TOLERANT`
  - Sub-label: `BLAST RADIUS CONTAINED`

---

### BEAT 7 — TEASER: SESI 26
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Jangan buru-buru menekan tombol coba lagi! Ketika sepuluh ribu aplikasi me-retry serentak, itu adalah badai yang membunuh server. Lanjut ke Sesi 26."
- **Visual Screen (9:16):**
  - Headline: `BADAI RETRY STORM`
  - Visual: Teaser: 10.000 retries menyerang server yang baru bangun tidur.
  - Metrik Utama: `SESI 26`
  - Sub-label: `RETRY STORMS & JITTER`
