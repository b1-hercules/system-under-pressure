# SESI 20 — BEAT SHEET (narasi + grafis)
**Judul:** Kalau Satu Database Tidak Cukup: Sharding & Shard Key
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)

---

### BEAT 0 — HOOK: BUKU BESAR 5 METER
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Ketika data transaksi sudah mencapai puluhan terabyte dan disk satu server database tidak muat lagi, tidak ada pilihan lain: kita harus membelah database itu menjadi sepuluh bagian."
- **Visual Screen (9:16):**
  - Headline: `SATU DISK TIDAK MUAT`
  - Visual: Database raksasa terbelah menjadi 4 Shard Node independen.
  - Metrik Utama: `50 TB DATA`
  - Sub-label: `SPLIT TO 4 SHARDS`

---

### BEAT 1 — MEMILIH SHARD KEY
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Kuncinya ada pada Shard Key. Nilai User ID di-hash untuk menentukan ke server mana data disimpan. Shard key yang baik membagi beban secara merata ke seluruh server."
- **Visual Screen (9:16):**
  - Headline: `MEMILIH SHARD KEY`
  - Visual: Hashing formula: `Hash(User_ID) % 4` -> Merata ke Shard 1, 2, 3, 4.
  - Metrik Utama: `HASH(ID) % N`
  - Sub-label: `EVEN DISTRIBUTION`

---

### BEAT 2 — BAHAYA: HOT SHARD
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Tapi kalau salah memilih shard key—misalnya berdasarkan negara—shard Indonesia akan menanggung sembilan puluh persen beban, sementara shard lain menganggur. Ini disebut Hot Shard."
- **Visual Screen (9:16):**
  - Headline: `BAHAYA HOT SHARD`
  - Visual: Shard 1 (Indonesia) 95% CPU/Disk merah, Shard 2-4 hanya 2% idle.
  - Metrik Utama: `95% VS 2%`
  - Sub-label: `TRAFFIC SKEW DISASTER`

---

### BEAT 3 — BIAYA SCATTER-GATHER
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Query yang menyertakan Shard Key langsung meluncur ke satu server. Tapi query tanpa Shard Key memaksa sistem memanggil semua server sekaligus—Scatter-Gather—dan latensi melonjak drastis."
- **Visual Screen (9:16):**
  - Headline: `SCATTER GATHER`
  - Visual: Query tanpa Shard Key menyebar ke 4 Shard -> Menunggu respon terlambat -> Menggabungkan di memori.
  - Metrik Utama: `500 ms`
  - Sub-label: `CROSS-SHARD LATENCY`

---

### BEAT 4 — TRANSAKSI TERDISTRIBUSI & SAGA
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Transfer uang antar dua shard tidak bisa memakai transaksi biasa. Two-Phase Commit terlalu lambat dan rawan mengunci jaringan. Kita butuh Pola Saga dengan compensating transaction."
- **Visual Screen (9:16):**
  - Headline: `TRANSAKSI SAGA`
  - Visual: Alur Saga: Kurang Saldo Shard A -> Tambah Saldo Shard B -> Rollback kompensasi jika gagal.
  - Metrik Utama: `SAGA PATTERN`
  - Sub-label: `EVENTUAL CONSISTENCY`

---

### BEAT 5 — DISTRIBUTED SQL MODERN
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Di era modern, database Distributed SQL seperti CockroachDB dan TiDB mengotomatisasi sharding di level mesin dengan konsensus Raft, tanpa perlu routing manual di aplikasi."
- **Visual Screen (9:16):**
  - Headline: `DISTRIBUTED SQL`
  - Visual: Cluster Raft multi-node otomatis membelah range partisi dan menyeimbangkan data.
  - Metrik Utama: `RAFT CONSENSUS`
  - Sub-label: `AUTO-REBALANCING`

---

### BEAT 6 — RINGKASAN SHARDING
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Sharding adalah senjata pamungkas kapasitas data, tetapi bayarlah harganya dengan desain shard key yang sangat matang."
- **Visual Screen (9:16):**
  - Headline: `SHARDING READY`
  - Visual: Ringkasan 3 pilar: Good Hash Shard Key, Avoid Scatter-Gather, Saga Distributed Flow.
  - Metrik Utama: `PETA TERBELAH`
  - Sub-label: `HORIZONTAL DB SCALING`

---

### BEAT 7 — TEASER: SESI 21
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Bagaimana kalau struktur data untuk mencatat transaksi ternyata bertolak belakang dengan kebutuhan laporan analitik? Lanjut ke Sesi 21: CQRS."
- **Visual Screen (9:16):**
  - Headline: `SESI 21 CQRS ARCH`
  - Visual: Gateway panel menuju Sesi 21 (Command Query Responsibility Segregation).
  - Metrik Utama: `NEXT: CQRS`
  - Sub-label: `SEPARATE WRITE & READ MODELS`
