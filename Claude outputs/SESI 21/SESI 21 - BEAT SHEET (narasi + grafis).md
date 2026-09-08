# SESI 21 — BEAT SHEET (narasi + grafis)
**Judul:** Memisahkan Jalur Baca dan Jalur Tulis: CQRS & Materialized Views
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)

---

### BEAT 0 — HOOK: KUITANSI VS LAPORAN
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Bentuk data yang paling cepat untuk mencatat uang masuk ternyata bentuk yang paling lambat untuk menampilkan riwayat transaksi di layar pengguna. Menggabungkan delapan tabel mematikan performa."
- **Visual Screen (9:16):**
  - Headline: `DILEMA TULIS VS BACA`
  - Visual: Tulis (1 ms cepat) vs Baca dengan 8 JOIN Tables (450 ms lambat).
  - Metrik Utama: `450 ms JOIN`
  - Sub-label: `OLTP QUERY BOTTLENECK`

---

### BEAT 1 — POLA CQRS: PISAHKAN MODEL
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Inilah pola CQRS: Command Query Responsibility Segregation. Pisahkan Model Tulis untuk mencatat transaksi, dan Model Baca untuk menampilkan data siap saji tanpa perlu join."
- **Visual Screen (9:16):**
  - Headline: `POLA ARSITEKTUR CQRS`
  - Visual: Kiri = Command (Write Model 3NF), Kanan = Query (Read Model Denormalized Document).
  - Metrik Utama: `WRITE != READ`
  - Sub-label: `SEPARATED DATA MODELS`

---

### BEAT 2 — PROJECTION: TRANSFORMASI DATA
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Setiap kali transaksi baru disimpan di Write Model, event dikirim ke background projector untuk menyusun satu dokumen JSON siap saji di Read Model dalam tempo hitungan milidetik."
- **Visual Screen (9:16):**
  - Headline: `ASYNC PROJECTION`
  - Visual: Write Event -> Projector Worker -> Read Store (Elastic / Mongo / Read DB).
  - Metrik Utama: `1 ms QUERY`
  - Sub-label: `PRE-COMPUTED DOCUMENTS`

---

### BEAT 3 — MATERIALIZED VIEWS DI DATABASE
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Bentuk paling sederhananya adalah Materialized View di PostgreSQL. Hasil query berat disimpan sebagai tabel fisik dan di-refresh secara berkala di latar belakang."
- **Visual Screen (9:16):**
  - Headline: `MATERIALIZED VIEW`
  - Visual: Tabel kalkulasi hasil query disimpan di disk, di-refresh di background tanpa mengunci tabel utama.
  - Metrik Utama: `PRE-COMPUTED`
  - Sub-label: `PERIODIC AUTO REFRESH`

---

### BEAT 4 — HARGA MAHAL: EVENTUAL CONSISTENCY
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Harganya? Eventual Consistency. Ada jeda waktu proyeksi. User yang baru bayar mungkin butuh setengah detik sebelum invoice tampil di layar riwayat."
- **Visual Screen (9:16):**
  - Headline: `PROJECTION LAG`
  - Visual: Jeda sinkronisasi antara event tulis dan kemunculan data di Read Model.
  - Metrik Utama: `200 ms LAG`
  - Sub-label: `ASYNC SYNC WINDOW`

---

### BEAT 5 — KAPAN HARUS PAKAI CQRS
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Jangan pakai CQRS untuk CRUD sederhana. CQRS hanya masuk akal jika rasio baca dan tulis sangat ekstrem atau kebutuhan visual menuntut agregasi puluhan tabel."
- **Visual Screen (9:16):**
  - Headline: `KAPAN BUTUH CQRS`
  - Visual: Checklist: Extreme Read Ratio, Complex Search Dashboard, High Scale.
  - Metrik Utama: `HIGH SCALE`
  - Sub-label: `NOT FOR SIMPLE CRUD`

---

### BEAT 6 — RINGKASAN LEVEL 2
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Level Dua selesai. Kita sudah mengamankan database dari koneksi liar, membagi beban baca, memasang cache, dan membelah model data."
- **Visual Screen (9:16):**
  - Headline: `LEVEL 2 COMPLETE`
  - Visual: Ringkasan 6 Sesi Level 2: Pooler, Replicas, Cache, Sharding, CQRS.
  - Metrik Utama: `6 SESI DATA`
  - Sub-label: `DATABASE SCALED`

---

### BEAT 7 — TEASER: LEVEL 3 GATEWAY (SESI 22)
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Selamat datang di Level 3: Sistem yang Saling Bergantung. Ketika aplikasi dipecah jadi puluhan microservices, apa yang terjadi saat satu service ngadat? Lanjut ke Sesi 22."
- **Visual Screen (9:16):**
  - Headline: `LEVEL 3 GATEWAY`
  - Visual: Gateway panel menuju Level 3 (Microservices & Interdependent Systems).
  - Metrik Utama: `LEVEL 3`
  - Sub-label: `SESI 22: LAYANAN DIPECAH`
