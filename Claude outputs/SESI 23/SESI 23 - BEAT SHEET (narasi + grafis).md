# BEAT SHEET — SESI 23
**Judul:** Bahasa yang Dipakai Layanan untuk Bicara
**Topik:** REST vs gRPC vs GraphQL — over-fetching, under-fetching, N+1, resolver

---

### BEAT 0 — HOOK: SATU ANGKA, SATU HALAMAN PENUH DIKIRIM
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Kamu cuma butuh satu angka: tier pelanggan. Yang dikirim: empat puluh field lengkap. Bandwidth habis, latency naik, dan kamu buang tiga puluh sembilan field ke tempat sampah."
- **Visual Screen (9:16):**
  - Headline: `SATU ANGKA · 40 FIELD DIKIRIM`
  - Visual: Sebuah paket data besar masuk, satu kotak kecil `loyalty_tier` diambil, sisanya dicoret.
  - Metrik Utama: `OVER-FETCHING`
  - Sub-label: `BANDWIDTH TERBUANG`

---

### BEAT 1 — REST: BAHASA YANG SEMUA ORANG PAHAM
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "REST berbicara dalam resource dan HTTP verb. Mudah — buka browser, lihat hasilnya. Tapi dia mengirim seluruh baris data, tidak peduli berapa banyak yang kamu butuhkan."
- **Visual Screen (9:16):**
  - Headline: `REST`
  - Visual: Kotak `GET /users/991` → respons JSON besar, field `loyalty_tier` dilingkari merah sebagai satu-satunya yang dipakai.
  - Metrik Utama: `OVER-FETCH`
  - Sub-label: `N+1 PROBLEM`

---

### BEAT 2 — gRPC: KONTRAK KETAT, FORMAT BINER
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "gRPC mendefinisikan kontrak dulu: kamu buat schema, kode di-generate otomatis. Data dikemas biner lewat HTTP/2 — lebih kecil, lebih cepat. Tapi tidak bisa dibaca manusia, dan browser butuh proxy."
- **Visual Screen (9:16):**
  - Headline: `gRPC`
  - Visual: File `.proto` → panah → binary stream → service lain. Dibandingkan JSON vs protobuf: `1200 byte` vs `340 byte`.
  - Metrik Utama: `3.5× LEBIH KECIL`
  - Sub-label: `PROTOBUF · HTTP/2 · STREAMING`

---

### BEAT 3 — GraphQL: KLIEN YANG MEMILIH
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "GraphQL membaliknya: klien yang menentukan bentuk jawaban. Satu query, tiga jawaban tepat sasaran. Tapi kalau resolver tidak dioptimasi, satu query bisa memicu ribuan hit ke database."
- **Visual Screen (9:16):**
  - Headline: `GRAPHQL`
  - Visual: Query `{ user { loyalty_tier } voucher { valid } }` → panah ke dua kotak kecil data — bukan seluruh tabel.
  - Metrik Utama: `ZERO OVER-FETCH`
  - Sub-label: `RESOLVER N+1 WATCH OUT`

---

### BEAT 4 — KAPAN MASING-MASING DIPAKAI
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Bukan soal mana yang terbaik. REST di API publik, gRPC di east-west internal, GraphQL di layer BFF untuk mobile. Ketiganya hidup bersamaan di satu sistem."
- **Visual Screen (9:16):**
  - Headline: `TIGA PROTOKOL · SATU SISTEM`
  - Visual: Tiga jalur berbeda dari diagram: Browser → REST → Gateway → gRPC antar service → GraphQL BFF → Mobile.
  - Metrik Utama: `REST · gRPC · GRAPHQL`
  - Sub-label: `NORTH-SOUTH · EAST-WEST · BFF`

---

### BEAT 5 — LENSA TESTER: PAYLOAD RATIO & RESOLVER DEPTH
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Tiga angka yang harus kamu tanyakan: payload ratio, connection overhead, dan seberapa dalam query GraphQL paling dalam bisa masuk — sebelum dia menyentuh database."
- **Visual Screen (9:16):**
  - Headline: `3 ANGKA WAJIB`
  - Visual: Tiga kartu: `PAYLOAD RATIO 10:1`, `CONNECTION POOL gRPC`, `QUERY DEPTH MAX 5`.
  - Metrik Utama: `PAYLOAD 1%`
  - Sub-label: `AUDIT SEBELUM GO-LIVE`

---

### BEAT 6 — RINGKASAN: FORMAT MENENTUKAN BIAYA
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Format percakapan menentukan berapa byte yang berpindah, berapa kali perjalanan yang dilakukan, dan di mana bottleneck pertama muncul saat beban naik."
- **Visual Screen (9:16):**
  - Headline: `FORMAT = BIAYA`
  - Visual: Tabel sederhana: REST Over-fetch · gRPC Biner/Cepat · GraphQL Presisi.
  - Metrik Utama: `CHOOSE WISELY`
  - Sub-label: `PROTOCOL MISMATCH = LATENCY`

---

### BEAT 7 — TEASER: SESI 24
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Sekarang kamu tahu bahasa antar layanan. Tapi siapa yang memastikan kalau satu layanan lambat — tidak ada yang ikut terseret? Lanjut ke Sesi 24: Envoy dan Service Mesh."
- **Visual Screen (9:16):**
  - Headline: `ENVOY & SERVICE MESH`
  - Visual: Sidecar proxy di samping setiap kotak layanan — shield kecil berwarna amber di tiap node.
  - Metrik Utama: `SESI 24`
  - Sub-label: `CIRCUIT BREAKER · mTLS · RETRY`
