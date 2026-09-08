# SESI 15 — BEAT SHEET (narasi + grafis)
**Judul:** Robot yang Menjaga Pod Tetap Hidup: Kubernetes, HPA, & Probe
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)

---

### BEAT 0 — HOOK: MATI JAM 3 PAGI
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Bayangkan satu server pod crash jam tiga pagi karena out of memory. Di era dulu, alarm berdering membangunkan engineer. Di era Kubernetes, penggantinya sudah aktif melayani user sebelum satu orang pun bangun."
- **Visual Screen (9:16):**
  - Headline: `AUTO-HEALING PODS`
  - Visual: Pod rusak (`ICONS.container` merah dengan X) diganti pod baru (`ICONS.container` hijau kilat).
  - Metrik Utama: `800 ms`
  - Sub-label: `SELF-HEALING RECOVERY`

---

### BEAT 1 — CONTROL LOOP: DESIRED VS CURRENT
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Kuncinya ada pada Control Loop. Kubernetes terus memeriksa: Berapa jumlah pod yang kamu minta, dan berapa yang sedang hidup? Jika target sepuluh dan yang hidup sembilan, satu pod baru langsung dijadwalkan."
- **Visual Screen (9:16):**
  - Headline: `DESIRED VS CURRENT`
  - Visual: Bar perbandingan: Target = 10 Pods, Current = 9 Pods, Action = +1 Pod.
  - Metrik Utama: `10 / 10`
  - Sub-label: `REPLICAS RECONCILED`

---

### BEAT 2 — DUA SATPAM: LIVENESS VS READINESS
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Kubernetes punya dua probe pengawas. Liveness Probe bertanya: kamu masih hidup? Kalau mati, pod di-restart. Readiness Probe bertanya: kamu siap terima trafik? Kalau masih startup, trafik ditahan agar user tidak kena error lima ratus dua."
- **Visual Screen (9:16):**
  - Headline: `LIVENESS VS READINESS`
  - Visual: Dua status checker: Liveness (Kill if fail), Readiness (Route traffic only when ready).
  - Metrik Utama: `2 PROBES`
  - Sub-label: `HEALTH & READINESS CHECK`

---

### BEAT 3 — HPA: AUTOSCALING DINAMIS
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Saat trafik melonjak, Horizontal Pod Autoscaler membaca beban CPU. Begitu rata-rata pemakaian di atas tujuh puluh persen, jumlah pod dilipatgandakan secara otomatis dari empat menjadi dua puluh pod."
- **Visual Screen (9:16):**
  - Headline: `AUTOSCALING HPA`
  - Visual: Meter CPU 85% memicu penggandaan grid pods dari 4 pod ke 20 pod.
  - Metrik Utama: `4 -> 20`
  - Sub-label: `DYNAMIC POD SCALING`

---

### BEAT 4 — KONTRAK SUMBER DAYA: REQUESTS & LIMITS
- **Durasi:** ~25 detik
- **Narasi Voiceover:** "Tapi hati-hati dengan limits. Requests adalah garansi minimum kapasitas di node, sedangkan Limits adalah batas mati. Begitu RAM menembus limit, kernel Linux langsung mengeksekusi OOMKilled."
- **Visual Screen (9:16):**
  - Headline: `REQUESTS VS LIMITS`
  - Visual: Gauge RAM mendekati 100% Limit -> Warning badge `OOMKILLED (137)`.
  - Metrik Utama: `OOM 137`
  - Sub-label: `MEMORY LIMIT BREACH`

---

### BEAT 5 — JEBAKAN AUTOSCALE TANPA BATAS
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Banyak orang mengira menambah pod adalah solusi segalanya. Tapi jika seratus pod masing-masing membuka dua puluh koneksi database, ada dua ribu koneksi yang menyerbu database bersamaan."
- **Visual Screen (9:16):**
  - Headline: `CONNECTION STORM`
  - Visual: 100 Pods mengalirkan 2.000 koneksi ke satu DB dengan max capacity 300.
  - Metrik Utama: `2,000 CONN`
  - Sub-label: `DATABASE SATURATION`

---

### BEAT 6 — RINGKASAN ORKESTRASI
- **Durasi:** ~20 detik
- **Narasi Voiceover:** "Orkestrasi container membuat penggandaan aplikasi menjadi instan dan tahan banting. Tapi ingat: menambah pod tidak menghilangkan bottleneck, hanya memindahkannya."
- **Visual Screen (9:16):**
  - Headline: `K8S REKONSILIASI`
  - Visual: Ringkasan 3 pilar: Desired State, Probes Filter, HPA Controller.
  - Metrik Utama: `99.99%`
  - Sub-label: `AUTOMATED RESILIENCE`

---

### BEAT 7 — TEASER: LEVEL 2 GATEWAY (SESI 16)
- **Durasi:** ~15 detik
- **Narasi Voiceover:** "Selamat menyelesaikan Level 1. Sekarang kita masuk ke Level 2: inti dari seluruh seri ini. Sesi 16: Pods Naik, Database Tumbang."
- **Visual Screen (9:16):**
  - Headline: `LEVEL 2 GATEWAY`
  - Visual: Gateway panel menuju Level 2 (Database adalah Leher Botol).
  - Metrik Utama: `LEVEL 2`
  - Sub-label: `DATABASE IS THE BOTTLENECK`
