# BEAT SHEET — SESI 31
**Judul:** Membaca Design Doc Seperti Orang Dalam
**Topik:** Capacity Planning, Daftar Pertanyaan Baku, Cell-Based Architecture, Blast Radius

---

### BEAT 0 — HOOK: 15 MENIT DAN SATU DIAGRAM
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Satu diagram arsitektur yang belum pernah kamu lihat. Lima belas menit untuk menemukan di mana dia akan patah. Dan satu daftar pertanyaan yang sama setiap kali."
- **Visual Screen (9:16):**
  - Headline: `15 MENIT · TEMUKAN YANG PATAH`
  - Visual: Diagram arsitektur kotak-kotak dengan 3 titik merah ditandai sebagai titik tekanan.
  - Metrik Utama: `TITIK TEKANAN`
  - Sub-label: `SEBELUM GO-LIVE, BUKAN SESUDAHNYA`

---

### BEAT 1 — BACA SLO DULU
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Sebelum memahami arsitektur, pahami janji yang dibuat ke pengguna: SLO. Availability, latency p99, throughput. Ini yang menentukan kapan sistem dianggap lulus."
- **Visual Screen (9:16):**
  - Headline: `SLO DULU`
  - Visual: Tiga kotak SLO: `99.9% UPTIME` · `p99 < 200ms` · `10.000 RPS MAX`.
  - Metrik Utama: `STANDAR KELULUSAN`
  - Sub-label: `AVAILABILITY · LATENCY · THROUGHPUT`

---

### BEAT 2 — TEMUKAN TITIK KONVERGENSI
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Di diagram, mana semua jalur bertemu? API Gateway, load balancer, database primer — itu kandidat pertama yang kolaps saat beban naik. Cari dulu titik ini."
- **Visual Screen (9:16):**
  - Headline: `TITIK KONVERGENSI`
  - Visual: Diagram dengan banyak garis panah bertemu di satu kotak tengah yang dilingkari merah.
  - Metrik Utama: `SINGLE CHOKE POINT`
  - Sub-label: `DI SINI YANG PERTAMA PATAH`

---

### BEAT 3 — CAPACITY DARI ANGKA BISNIS
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Bukan dari server yang kita punya. Dari transaksi per jam di puncak kampanye dikali waktu proses dikali faktor keamanan. Angka bisnis dulu, lalu infrastruktur."
- **Visual Screen (9:16):**
  - Headline: `CAPACITY PLANNING`
  - Visual: Formula: `PEAK TPS × AVG RT / 1000 × SAFETY`. Contoh angka: 140 TPS → 12 koneksi aktif → pool 40 koneksi.
  - Metrik Utama: `140 TPS PUNCAK`
  - Sub-label: `50.000 TRX/JAM → SPIKE 10×`

---

### BEAT 4 — DEPENDENSI TERSEMBUNYI
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Yang paling berbahaya tidak ada di diagram: layanan eksternal tanpa SLA, database bersama yang 'sudah ada dari dulu', legacy system tanpa circuit breaker."
- **Visual Screen (9:16):**
  - Headline: `DEPENDENSI TERSEMBUNYI`
  - Visual: Diagram bersih di kiri, diagram real di kanan dengan garis putus-putus ke kotak "LEGACY DB" dan "THIRD PARTY API (no SLA)".
  - Metrik Utama: `TIDAK ADA DI DIAGRAM`
  - Sub-label: `TANYA LANGSUNG KE TIM`

---

### BEAT 5 — DAFTAR PERTANYAAN BAKU
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Lima pertanyaan yang selalu sama, tidak peduli sistem apa yang ada di depan. Kapasitas — dependensi — failover — observability — uji beban. Kalau semua terjawab, kamu siap sign off."
- **Visual Screen (9:16):**
  - Headline: `5 CLUSTER PERTANYAAN`
  - Visual: Lima baris vertikal: KAPASITAS · DEPENDENSI · FAILOVER · OBSERVABILITY · UJI BEBAN.
  - Metrik Utama: `CHECKLIST BAKU`
  - Sub-label: `SETIAP REVIEW DESIGN DOC`

---

### BEAT 6 — BLAST RADIUS & CELL-BASED ARCH
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Blast radius: seberapa luas kerusakan satu kegagalan. Cell-based architecture membatasinya: tiap cell independen, satu cell mati tidak membunuh yang lain."
- **Visual Screen (9:16):**
  - Headline: `BLAST RADIUS`
  - Visual: Grid sel hexagonal, satu sel merah — sel lain tetap hijau. vs satu diagram tunggal yang semua merah.
  - Metrik Utama: `ISOLASI KEGAGALAN`
  - Sub-label: `CELL-BASED ARCHITECTURE`

---

### BEAT 7 — TEASER: LEVEL 4
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Level 3 selesai. Tiga puluh satu sesi, lima level hampir penuh. Pertanyaan terakhir: bagaimana log dari pod yang mati benar-benar sampai ke tempat yang bisa dibaca? Mulai Level 4."
- **Visual Screen (9:16):**
  - Headline: `LEVEL 4 DIMULAI`
  - Visual: Peta 5 level — Level 0–3 selesai (hijau), Level 4 menyala amber.
  - Metrik Utama: `SESI 32`
  - Sub-label: `PIPA LOG · FLUENT BIT · SIDECAR`
