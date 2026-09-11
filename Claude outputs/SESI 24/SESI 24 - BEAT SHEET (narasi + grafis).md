# BEAT SHEET — SESI 24
**Judul:** Lalu Lintas Antar Layanan
**Topik:** Envoy, Service Mesh, Sidecar, Circuit Breaker, mTLS

---

### BEAT 0 — HOOK: SATU LAYANAN LAMBAT, SEMUA IKUT MATI
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Satu layanan inventory mulai timeout. Tanpa yang menjaga jalur: semua layanan yang memanggilnya ikut menunggu, thread pool habis, sistem mati bersamaan."
- **Visual Screen (9:16):**
  - Headline: `SATU LAMBAT · SEMUA MATI`
  - Visual: Rantai 4 kotak layanan, satu kotak merah "TIMEOUT", garis merah menyebar ke atas.
  - Metrik Utama: `CASCADE FAILURE`
  - Sub-label: `TANPA PENJAGA JALUR`

---

### BEAT 1 — ENVOY: PROXY YANG BERPIKIR
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Envoy adalah L7 proxy yang duduk di east-west. Dia memahami HTTP2, gRPC, dan mengekspos semua yang terjadi lewat metrics dan trace — tanpa mengubah satu baris kode aplikasi."
- **Visual Screen (9:16):**
  - Headline: `ENVOY`
  - Visual: Dua kotak layanan, di antara keduanya ada kotak kecil Envoy dengan label "L7 PROXY".
  - Metrik Utama: `ZERO CODE CHANGE`
  - Sub-label: `HTTP2 · gRPC · METRICS NATIVE`

---

### BEAT 2 — SIDECAR: SATU PROXY PER POD
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Di Kubernetes, Envoy jalan sebagai sidecar — container di pod yang sama. Semua traffic keluar dan masuk pod melewati Envoy. Aplikasi bicara HTTP biasa ke localhost, Envoy yang mengurus sisanya."
- **Visual Screen (9:16):**
  - Headline: `SIDECAR`
  - Visual: Kotak POD berisi dua container: "APP" dan "ENVOY" berdampingan. Panah traffic masuk ke ENVOY dulu, baru ke APP.
  - Metrik Utama: `1 PROXY / POD`
  - Sub-label: `APP TIDAK TAHU ADA PROXY`

---

### BEAT 3 — EMPAT PERILAKU KUNCI
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Empat hal yang Envoy lakukan tanpa kode aplikasi: retry dengan limit, timeout hierarkis, circuit breaker saat upstream sakit, dan mTLS supaya tidak ada penyusup."
- **Visual Screen (9:16):**
  - Headline: `4 KEMAMPUAN ENVOY`
  - Visual: Empat kartu kecil: RETRY · TIMEOUT · CIRCUIT BREAKER · mTLS.
  - Metrik Utama: `ZERO APPLICATION CODE`
  - Sub-label: `KONFIGURASI YAML, BUKAN KODE`

---

### BEAT 4 — CONTROL PLANE: YANG MEMBERI PERINTAH
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Envoy adalah data plane — dia yang memindahkan paket. Istiod adalah control plane — dia yang mendistribusikan konfigurasi ke semua Envoy di cluster. Ubah satu policy, ribuan sidecar update otomatis."
- **Visual Screen (9:16):**
  - Headline: `CONTROL vs DATA PLANE`
  - Visual: Di atas: kotak "ISTIOD (Control Plane)" dengan panah ke bawah ke banyak kotak "ENVOY" di pod berbeda.
  - Metrik Utama: `1 CONFIG · N SIDECAR`
  - Sub-label: `ISTIOD · LINKERD · CONSUL`

---

### BEAT 5 — CIRCUIT BREAKER IN ACTION
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Inventory timeout 3 kali berturut-turut. Envoy membuka sirkuit: langsung return 503 tanpa menunggu. Layanan lain tetap hidup. Inventory recover dalam dua menit. Tim dapat alert 10 detik setelah sirkuit terbuka."
- **Visual Screen (9:16):**
  - Headline: `CIRCUIT BREAKER`
  - Visual: Timeline: 3 error → CIRCUIT OPEN (merah) → 503 langsung → timer 60s → HALF-OPEN → test → CLOSED (hijau).
  - Metrik Utama: `10s ALERT`
  - Sub-label: `BUKAN 30 MENIT DOWNTIME`

---

### BEAT 6 — LENSA TESTER: 4 ANGKA WAJIB
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Empat angka yang harus ada di konfigurasi Envoy sebelum load test: timeout per call, retry budget, circuit breaker threshold, dan resource limit per sidecar."
- **Visual Screen (9:16):**
  - Headline: `4 ANGKA SEBELUM LOADTEST`
  - Visual: Empat kartu: TIMEOUT ≤ SLO · RETRY BUDGET 20% · CB THRESHOLD X ERR · SIDECAR CPU/RAM.
  - Metrik Utama: `AUDIT ENVOY CONFIG`
  - Sub-label: `SEBELUM, BUKAN SETELAH INSIDEN`

---

### BEAT 7 — TEASER: SESI 25
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Circuit breaker menjaga jalur. Tapi bagaimana jika semua klien retry bersamaan saat sirkuit baru saja menutup — dan mereka semua menghantam downstream sekaligus? Lanjut ke Sesi 25."
- **Visual Screen (9:16):**
  - Headline: `RETRY STORM`
  - Visual: Ratusan panah merah menghantam satu kotak layanan dari berbagai arah.
  - Metrik Utama: `SESI 25`
  - Sub-label: `CASCADING FAILURE · JITTER · BACKOFF`
