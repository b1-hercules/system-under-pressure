# SESI 18 — BEAT SHEET (narasi + grafis)
**Judul:** Membaca Jauh Lebih Sering daripada Menulis: Read Replica & Replication Lag
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)

---

### BEAT 0 — HOOK: 95% HANYA BACA
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Sembilan puluh lima persen beban di database bukan orang yang mengubah data, tapi orang yang cuma mengecek saldo dan melihat katalog. Membebani satu server untuk semuanya adalah pemborosan besar."
- **Visual Screen (9:16):**
  - Headline: `95% QUERY HANYA BACA`
  - Visual: Pie chart / Bar: 95% Read (Hijau) vs 5% Write (Kuning).
  - Metrik Utama: `95% READ`
  - Sub-label: `READ-HEAVY WORKLOAD`

---

### BEAT 1 — PRIMARY DAN READ REPLICAS
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Solusinya adalah memisahkan jalur. Satu Primary Database khusus menerima operasi Write, lalu menyebarkan salinan log secara asinkron ke beberapa Read Replicas untuk melayani query Read."
- **Visual Screen (9:16):**
  - Headline: `PISAHKAN BACA & TULIS`
  - Visual: Primary DB (Write) mereplikasi stream ke 3 Read Replicas (Read Only).
  - Metrik Utama: `1 WRITE : 3 READ`
  - Sub-label: `STREAMING REPLICATION`

---

### BEAT 2 — BAHAYA: REPLICATION LAG
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Tapi karena replikasi berjalan asinkron agar tidak membebani Primary, selalu ada jeda waktu. Saat beban tulis tinggi, salinan di replica bisa tertinggal beberapa detik di belakang Primary."
- **Visual Screen (9:16):**
  - Headline: `REPLICATION LAG`
  - Visual: Jeda waktu antara transaksi di Primary (10:00:00) dan Replica (09:59:58).
  - Metrik Utama: `2.4s LAG`
  - Sub-label: `ASYNC GAP UNDER LOAD`

---

### BEAT 3 — JEBAKAN: DATA BARU TAPI HILANG
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Inilah masalah Read-Your-Own-Writes. User mengupdate profil di Primary, lalu me-refresh halaman. Karena request baca dilempar ke Replica yang masih lag, profil lama muncul lagi dan user panik."
- **Visual Screen (9:16):**
  - Headline: `READ YOUR OWN WRITE`
  - Visual: Update sukses -> Baca dari Replica -> Data lama tampil -> Warning!
  - Metrik Utama: `STALE DATA`
  - Sub-label: `EVENTUAL CONSISTENCY`

---

### BEAT 4 — SOLUSI: STICKY PRIMARY ROUTING
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Arsitek mengatasinya dengan Sticky Primary. Setelah user menulis data, kunci semua request bacanya ke Primary selama lima detik sampai replica selesai menyusul."
- **Visual Screen (9:16):**
  - Headline: `STICKY PRIMARY`
  - Visual: Timer 5 detik mengunci rute user ke Primary sebelum beralih kembali ke Replicas.
  - Metrik Utama: `5s PINNING`
  - Sub-label: `CAUSAL CONSISTENCY`

---

### BEAT 5 — JEBAKAN REPLIKASI SINKRON
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Jangan coba membuat replikasi sinkron ke semua replica demi konsistensi seratus persen. Begitu satu replica ngadat, seluruh transaksi tulis di aplikasi akan macet total."
- **Visual Screen (9:16):**
  - Headline: `SYNC REPLICA TRAP`
  - Visual: Satu replica lambat membuat Primary terblokir merah.
  - Metrik Utama: `WRITE BLOCKED`
  - Sub-label: `LATENCY SPIKE`

---

### BEAT 6 — RINGKASAN REPLIKASI
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Read replica melipatgandakan kapasitas baca, asalkan aplikasi siap menghadapi eventual consistency."
- **Visual Screen (9:16):**
  - Headline: `READ REPLICA READY`
  - Visual: Ringkasan 3 pilar: Read/Write Splitting, Lag Monitoring, Sticky Pinning.
  - Metrik Utama: `10x SCALE`
  - Sub-label: `READ THROUGHPUT UNLOCKED`

---

### BEAT 7 — TEASER: SESI 19
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Tapi kalau ada sepuluh ribu orang menanyakan data yang sama dalam satu detik, jangan tanya database sama sekali. Lanjut ke Sesi 19: Redis Caching."
- **Visual Screen (9:16):**
  - Headline: `SESI 19 REDIS CACHE`
  - Visual: Gateway panel menuju Sesi 19 (Redis Cache, Hit Ratio, & Thundering Herd).
  - Metrik Utama: `NEXT: CACHE`
  - Sub-label: `OFFLOAD THE DATABASE`
