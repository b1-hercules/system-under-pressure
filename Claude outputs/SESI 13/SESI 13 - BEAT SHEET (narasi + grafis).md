# SESI 13 — BEAT SHEET (narasi + grafis)
**Judul:** Semua Server Hidup, Sistem Tetap Mati (SPOF, HA, & Split Brain)
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)
**Mode Visual:** Dark Mode Monitor (`#090D12`), Ikon Native (SVG/Path2D), Metrik Raksasa, Safe Zone (Bawah 400px, Kanan 160px, Atas 200px)

---

## BEAT 0 — HOOK: ILUSI REDUNDANSI (0:00–0:18)
**Narasi:**
> "Kamu punya sepuluh web server super cepat. Semuanya hijau, CPU lima persen. Tapi jutaan user mengeluh web-mu mati total. Kenapa? Karena ada satu perangkat tunggal di depan yang tidak punya kembaran — itu **Single Point of Failure**."

**Visual:**
- Diagram piramida terbalik:
  - Atas: 1 Switch / LB tunggal (`ICONS.server` merah `#C97373` meledak dengan tanda silang `ICONS.warning`).
  - Bawah: 6 Server aplikasi hijau terang (`ICONS.server` mint `#6EB8A6`, label `100% UP`).
- Garis penghubung putus dari atas ke bawah.
- Metrik raksasa: **"1 SPOF"** (100px, rose `#C97373`).
- *Sub-label*: "Semua Node Hidup • Jalur Masuk Mati".

---

## BEAT 1 — HIGH AVAILABILITY: HILANGKAN TITIK TUNGGAL (0:18–0:38)
**Narasi:**
> "Prinsip **High Availability**: tidak boleh ada satu pun komponen penting yang berdiri sendirian. Tiap kabel, switch, load balancer, dan database wajib punya pasangan redundan."

**Visual:**
- Diagram jalur ganda paralel (Dual-Path Topology):
  - 2 Globe `ICONS.globe` ──► 2 Load Balancer `ICONS.server` (Master & Backup) ──► 4 Server App `ICONS.server`.
  - Semua node memiliki garis silang *cross-connect* (jaring pengaman).
- Metrik raksasa: **"DUAL PATH"** (100px, mint `#6EB8A6`).
- *Sub-label*: "Nol Titik Tunggal Kegagalan (Zero SPOF)".

---

## BEAT 2 — ACTIVE-PASSIVE VS ACTIVE-ACTIVE (0:38–0:58)
**Narasi:**
> "**Active-Passive**: satu kerja penuh, satu siaga monitor detak jantung (*heartbeat*). Simpel tapi boros 50%. **Active-Active**: dua-duanya kerja bareng. Efisien, tapi butuh cadangan kapasitas saat satu tumbang."

**Visual:**
- Split screen perbandingan 2 mode:
  - **Kiri (Active-Passive):** Node A `100% LOAD` (mint `#6EB8A6`), Node B `STANDBY 0%` (abu-abu `#7993A8`). Heartbeat berdenyut.
  - **Kanan (Active-Active):** Node 1 `50% LOAD` (mint `#6EB8A6`), Node 2 `50% LOAD` (mint `#6EB8A6`).
- Metrik raksasa: **"A / P"** vs **"A / A"**.
- *Sub-label*: "Master-Standby vs Dual-Active Fleet".

---

## BEAT 3 — BAHAYA MEMATIKAN: SPLIT BRAIN (0:58–1:18)
**Narasi:**
> "Tapi ada musuh paling berbahaya: **Split Brain**. Jika kabel komunikasi antara dua server putus, dua-duanya mengira temannya mati. Keduanya sama-sama jadi Master dan menulis data berbeda — **database korup permanen!**"

**Visual:**
- Dua server besar berhadapan:
  - Node A: `ICONS.server` mengklaim `SAYA MASTER!` (merah).
  - Node B: `ICONS.server` mengklaim `SAYA MASTER!` (merah).
  - Kabel komunikasi di tengah putus dengan percikan api `ICONS.warning`.
- Panah menulis data bertabrakan ke storage di bawah: **"DATA CORRUPT!"**.
- Metrik raksasa: **"SPLIT BRAIN"** (80px, rose `#C97373`).

---

## BEAT 4 — SOLUSI SPLIT BRAIN: QUORUM GANJIL (1:18–1:38)
**Narasi:**
> "Jangan pernah buat cluster 2 node. Pakai **aturan angka ganjil: 3, 5, atau 7 node**. Keputusan sah butuh **Quorum mayoritas**. Jika jaringan terbelah, kubu 2 node menang, kubu 1 node otomatis mundur."

**Visual:**
- Visualisasi Quorum 3 Node:
  - Kubu Kiri: 2 Node (`Node A` + `Node B`) ──► Badge: `QUORUM 2/3 (LEADER AKTIF)` (hijau `ICONS.lock`).
  - Kubu Kanan: 1 Node (`Node C` terisolasi) ──► Badge: `NO QUORUM 1/3 (ISOLATED / READ-ONLY)` (abu-abu).
- Formula: $\text{Quorum} = \lfloor N/2 \rfloor + 1$.
- Metrik raksasa: **"QUORUM 2/3"** (90px, amber `#D4B78A`).

---

## BEAT 5 — METRIK BENCANA: RTO & RPO (1:38–2:00)
**Narasi:**
> "Berapa lama sistem boleh mati? Itu **RTO** (Recovery Time Objective). Berapa banyak transaksi yang boleh hilang? Itu **RPO** (Recovery Point Objective). HA sejati menargetkan RTO hitungan detik dan RPO nol data hilang."

**Visual:**
- Timeline Bencana Grafis:
  - Titik Bencana (merah `ICONS.warning`) di tengah garis waktu.
  - Panah ke belakang: `RPO (DATA LOSS WINDOW: 0 SEC)` (hijau `#6EB8A6`).
  - Panah ke depan: `RTO (DOWNTIME TO RECOVERY: < 3 SEC)` (amber `#D4B78A`).
- Metrik raksasa: **"RTO / RPO"** (90px, mint `#6EB8A6`).

---

## BEAT 6 — REDUNDANSI TANPA UJI ADALAH ASUMSI (2:00–2:20)
**Narasi:**
> "Jangan percaya arsitektur di atas kertas. Script failover yang tidak pernah diuji sengaja (*Chaos GameDay*), dijamin akan gagal saat bencana nyata terjadi."

**Visual:**
- Kotak Uji Chaos (Simulasi Cabut Kabel / Kill Node):
  - Server primer ditembak petir / mati ──► Server cadangan otomatis ambil alih Virtual IP dalam `0.8 detik`.
  - Badge: `FAILOVER TEST PASSED (0.8s)`.
- Metrik raksasa: **"TESTED HA"** (100px, mint `#6EB8A6`).
- *Sub-label*: "Failover Terbukti Nyata Bukan Teori".

---

## BEAT 7 — LEVEL GATEWAY (2:20–2:30)
**Narasi:**
> "Redundansi satu gedung sudah aman. Tapi bagaimana kalau seluruh gedung data center terbakar atau listrik padam total? Lanjut: **Sesi 14 — Ketika Satu Gedung Tidak Cukup (GTM, Multi-DC, & Anycast)**."

**Visual:**
- Kotak bergaris tebal (Level 1 Roadmap):
  - `07  Server yang Kamu Pesan` ✅
  - `08  Membesarkan / Memperbanyak` ✅
  - `09  Load Balancer & HAProxy` ✅
  - `10  Layer 4 dan Layer 7` ✅
  - `11  Satu Pintu untuk Semua` ✅
  - `12  Stateless adalah Syarat` ✅
  - `13  Semua Server Hidup` ✅ (highlight selesai)
  - `14  Ketika Satu Gedung Tidak Cukup` → (next)
  - `15  Robot Orkestrasi Pod` ...
- Metrik raksasa: **"SESI 14"** (90px, amber `#D4B78A`).
- *Sub-label*: "GTM / GSLB • MULTI-DC • ANYCAST DNS".

---

## CATATAN PRODUKSI (untuk AI Visual)
1. **Ikon Wajib Digunakan:** `ICONS.server`, `ICONS.warning`, `ICONS.lock`, `ICONS.globe`, `ICONS.gauge`, `ICONS.queue`, `ICONS.database`.
2. **Pedoman Visual Layar:** Zero paragraf, metrik 80–120px, Safe Zones (Bottom 400px, Right 160px, Top 200px).
3. **Navigasi:** ← / → / Space. Ekspor `window.__setBeat(n)`, `window.__step(dt)`, `window.__BEATS = 8`.