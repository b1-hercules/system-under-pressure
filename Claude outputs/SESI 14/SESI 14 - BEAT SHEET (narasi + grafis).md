# SESI 14 — BEAT SHEET (narasi + grafis)
**Judul:** Ketika Satu Gedung Tidak Cukup: GTM, Multi-DC, & Anycast DNS
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)

---

### BEAT 0 — HOOK: SATU KOTA PADAM
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Kemarin kita berhasil bikin server cadangan dengan failover otomatis. Tapi bagaimana kalau gardu listrik satu kota meledak dan seluruh gedung data center padam bersamaan?"
- **Visual Screen (9:16):**
  - Headline: `SATU GEDUNG PADAM`
  - Visual: Satu gedung data center (`ICONS.server`) dengan petir / status `OFFLINE` merah.
  - Metrik Utama: `0% AVAILABILITY`
  - Sub-label: `LOCAL HA TUMBANG`

---

### BEAT 1 — LTM VS GTM
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Semua load balancer yang kita bahas kemarin adalah LTM—Local Traffic Manager. Dia cuma berkuasa di dalam satu gedung. Untuk membagi beban antar kota dan antar negara, kita butuh GTM: Global Traffic Manager."
- **Visual Screen (9:16):**
  - Headline: `LOKAL VS GLOBAL`
  - Visual: Atas = `GTM (DNS)` (`ICONS.globe`), Bawah = Dua data center terpisah (DC JKT & DC SGP).
  - Metrik Utama: `2 REGION`
  - Sub-label: `GLOBAL SERVER LOAD BALANCING`

---

### BEAT 2 — ROUTING BERBASIS LOKASI (GEODNS)
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Saat pengguna membuka aplikasi, GTM tidak memeriksa server langsung, melainkan menjawab pertanyaan DNS. Pengguna di Jakarta dikasih IP Jakarta dengan latensi 5 milidetik, sementara pengguna di Tokyo dikasih IP Tokyo."
- **Visual Screen (9:16):**
  - Headline: `RUTE TERDEKAT`
  - Visual: User Jakarta terhubung ke DC Jakarta (5 ms, hijau), User Tokyo ke DC Tokyo (12 ms, hijau).
  - Metrik Utama: `5 ms`
  - Sub-label: `LATENCY ROUTING`

---

### BEAT 3 — JEBAKAN DNS CACHING
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Tapi DNS failover punya satu kelemahan fatal: cache ISP. Meskipun kita set TTL 60 detik, banyak ISP lokal yang menolak memperbarui DNS selama berjam-jam. Trafik masih terus dikirim ke gedung yang sudah mati."
- **Visual Screen (9:16):**
  - Headline: `JEBAKAN DNS TTL`
  - Visual: DC Jakarta merah/mati, tapi panah trafik dari Resolver ISP masih terus mengalir ke DC mati.
  - Metrik Utama: `3,600s`
  - Sub-label: `STALE DNS CACHE`

---

### BEAT 4 — ANYCAST BGP: SATU IP UNTUK SELURUH DUNIA
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Solusi modernnya adalah Anycast. Semua data center di seluruh dunia mengumumkan satu IP address yang persis sama. Router internet yang memilih rute tercepat secara otomatis lewat protokol BGP."
- **Visual Screen (9:16):**
  - Headline: `ANYCAST BGP`
  - Visual: Satu Global VIP (`1.1.1.1`), otomatis di-route ke PoP / DC terdekat tanpa re-resolve DNS.
  - Metrik Utama: `< 1s`
  - Sub-label: `INSTANT BGP FAILOVER`

---

### BEAT 5 — HARGA MAHAL: REPLICATION LAG
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Memindahkan trafik itu mudah, tapi memindahkan data antar benua terbentur kecepatan cahaya. Selalu ada jeda replikasi database. Saat failover mendadak, data beberapa detik terakhir bisa hilang."
- **Visual Screen (9:16):**
  - Headline: `REPLICATION LAG`
  - Visual: Primary DB Jakarta mereplikasi async ke Standby DB Singapura, ada gap waktu.
  - Metrik Utama: `850 ms`
  - Sub-label: `CROSS-REGION DATA GAP`

---

### BEAT 6 — RINGKASAN STRATEGI MULTI-DC
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Jangan pernah merasa aman hanya karena punya dua data center, jika keduanya berbagi upstream jaringan yang sama atau replikasi datanya belum pernah diuji dalam skenario bencana."
- **Visual Screen (9:16):**
  - Headline: `MULTI-REGION HA`
  - Visual: Ringkasan 3 pilar: Anycast Routing, GeoDNS GTM, Async DB Replication.
  - Metrik Utama: `99.99%`
  - Sub-label: `TRUE DISASTER RECOVERY`

---

### BEAT 7 — TEASER: LEVEL GATEWAY SESI 15
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Sekarang trafik global sudah terbagi rapi. Tapi di dalam data center, siapa robot yang bertugas menggandakan dan menyembuhkan ratusan container server secara otomatis? Lanjut ke Sesi 15."
- **Visual Screen (9:16):**
  - Headline: `SESI 15 KUBERNETES`
  - Visual: Gateway panel menuju Sesi 15 (Container Orchestration & Auto-healing).
  - Metrik Utama: `NEXT: K8S`
  - Sub-label: `AUTO-HEALING PODS`
