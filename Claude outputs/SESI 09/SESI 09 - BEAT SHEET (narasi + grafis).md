# SESI 09 — BEAT SHEET (narasi + grafis)
**Judul:** Kalau Ada Dua Server, Siapa yang Menentukan? (Load Balancer & HAProxy)
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat
**Aspek Rasio:** 9:16 (1080×1920)
**Mode Visual:** Dark Mode Monitor (`#090D12`), Ikon Native (SVG/Path2D), Metrik Raksasa, Safe Zone (Bawah 400px, Kanan 160px, Atas 200px)

---

## BEAT 0 — HOOK (0:00–0:18)
**Narasi:**
> "Kamu sudah punya satu server. Lalu bisnis tumbuh, kamu beli satu lagi. Sekarang ada **dua server** di belakang satu domain. Pertanyaannya: user request ke **mana**? Siapa yang memilih?"

**Visual:**
- Ikon `ICONS.server` besar di tengah (label `1 SERVER`) → *pop* → duplikat menjadi **2 server** bersebelahan (label `A`, `B`).
- Panah dari globe (`ICONS.globe` di atas) menembus ke satu titik **VIP** (Virtual IP), lalu **split** ke A & B.
- Metrik raksasa di tengah: **"2 SERVER"** (80px, warna mint `#6EB8A6`).
- *Sub-label* (18px, abu-abu): "Satu Domain → Dua Mesin".

---

## BEAT 1 — MASALAH: SIAPA YANG MEMILIH? (0:18–0:38)
**Narasi:**
> "User di internet cuma kenal `api.tokomu.com`. DNS mengarah ke **satu IP publik** — itu Virtual IP. Di balik VIP itu, ada **Load Balancer**. Dia yang jadi 'petugas pintu' memutuskan: request ini ke A, request itu ke B."

**Visual:**
- Layer tumpuk vertikal (top-down):
  1. `ICONS.globe` — "User / DNS"
  2. `ICONS.server` (badge `VIP`) — "Virtual IP"
  3. `ICONS.server` (badge `LB`) — "Load Balancer (HAProxy)"
  4. `ICONS.server` `A` & `ICONS.server` `B` — "Backend Pool"
- Panah alur data (`ICONS.gauge` style flow) dari atas ke bawah.
- **Zero teks paragraf**. Hanya label 1–2 kata per node.

---

## BEAT 2 — ALGORITMA 1: ROUND ROBIN (0:38–0:58)
**Narasi:**
> "Strategi paling sederhana: **Round Robin**. Request 1 ke A, Request 2 ke B, Request 3 ke A lagi. Adil di kertas, tapi berbahaya di realita."

**Visual:**
- Animasi **step-by-step** (detik per detik):
  - `t=0` → Panah ke A (`REQ 1`)
  - `t=1` → Panah ke B (`REQ 2`)
  - `t=2` → Panah ke A (`REQ 3`)
- **Ikon peringatan** `ICONS.warning` muncul di Server A saat diberi request berat (visual: `ICONS.gauge` naik tajam di A).
- Metrik raksasa: **"RR"** (Round Robin) di tengah layar.
- *Label kecil*: "Adil di Kertas, Berbahaya di Nyata".

---

## BEAT 3 — ALGORITMA 2: LEAST CONNECTIONS (0:58–1:18)
**Narasi:**
> "Cerdasnya: lihat **siapa yang paling sibuk sekarang**. Kirim ke yang paling santai. Itu **Least Connections**."

**Visual:**
- Dua server berdampingan, masing-masing dengan **badge angka koneksi aktif** (animasi naik turun):
  - Server A: `CONN: 47` (merah, `ICONS.warning`)
  - Server B: `CONN: 12` (hijau, `ICONS.gauge` rendah)
- Panah request baru **melengkung ke B** (bukan A).
- Metrik raksasa: **"LEAST CONN"**.
- Ikon `ICONS.queue` kecil di samping angka koneksi.

---

## BEAT 4 — ALGORITMA 3: WEIGHTED & IP HASH (1:18–1:38)
**Narasi:**
> "Ada server 8-core, ada 4-core. **Weighted Round Robin** bagi beban proporsional. Atau **IP Hash** — user IP sama selalu ke server sama. Cocok untuk *sticky session* sementara, tapi bahaya jika ribu user lewat 1 NAT kantor."

**Visual:**
- Split screen kiri-kanan:
  - **Kiri (Weighted):** Server A (`WEIGHT 2`), Server B (`WEIGHT 1`). Flow panah 2:1 ke A.
  - **Kanan (IP Hash):** `ICONS.globe` (label `IP 203.0.113.5`) → hash → Server A. `ICONS.globe` (label `IP 198.51.100.2`) → hash → Server B.
- Metrik raksasa: **"WEIGHT"** / **"HASH"**.
- Ikon `ICONS.warning` di sisi kanan: "NAT Hotspot!"

---

## BEAT 5 — HEALTH CHECK & GRACEFUL DRAIN (1:38–2:00)
**Narasi:**
> "Load Balancer buta tanpa **Health Check**. Cek `/ping` saja? Bahaya — Nginx hidup, tapi DB-nya mati. Butuh **Deep Health Check** cek DB, Redis, disk. Dan saat deploy: **Graceful Drain** — hentikan traffic baru, biarkan yang lama selesai, baru restart."

**Visual:**
- **Health Check Loop** (animasi bergulir):
  - `GET /healthz` → Server A: `200 OK` ✅ (`ICONS.lock` hijau)
  - `GET /healthz` → Server B: `TIMEOUT` ❌ (`ICONS.warning` merah) → **DRAINED** badge.
- **Drain Timeline** horizontal:
  1. `DRAIN START` (henti traffic baru)
  2. `ACTIVE CONN: 23 → 0` (hitung mundur animasi)
  3. `DEPLOY` (restart)
  4. `HEALTH PASS` → `READY`
- Metrik raksasa: **"HEALTH"** → **"DRAIN"**.

---

## BEAT 6 — RINGKASAN ARSITEKTUR (2:00–2:20)
**Narasi:**
> "Satu **VIP**, satu **Load Balancer**, satu **Backend Pool**. Algoritma memilih, Health Check menjaga, Drain memungkinkan update tanpa downtime. Itu fondasi horizontal scaling yang sehat."

**Visual:**
- Diagram arsitektur ringkas (5 node vertikal, compact):
  ```
  ICONS.globe     "DNS"
       │
  ICONS.server     "VIP"
       │
  ICONS.server     "LB (HAProxy)"
       │
  ┌──┴──┐
  ▼     ▼
ICONS.server  ICONS.server
 "A"          "B"
  ```
- Badge status: `HEALTHY` / `HEALTHY` (hijau).
- Metrik raksasa: **"LB READY"**.

---

## BEAT 7 — LEVEL GATEWAY (2:20–2:30)
**Narasi:**
> "Load Balancer siap. Tapi bagaimana jika traffic HTTPS? Butuh **TLS Termination**, **L4 vs L7**, dan **Sticky Session** yang menyelamatkan hari ini tapi membunuh besok. Lanjut: **Sesi 10 — Layer 4 dan Layer 7**."

**Visual:**
- Kotak bergaris tebal (seperti Sesi 06 Level Gateway) berisi daftar sesi Level 1:
  - `07  Server yang Kamu Pesan` ✅
  - `08  Membesarkan atau Memperbanyak` ✅
  - `09  Kalau Ada Dua Server` ✅ (highlight)
  - `10  Layer 4 dan Layer 7` → (next)
  - `11  Satu Pintu untuk Semua`
  - `12  Stateless adalah Syarat`
  - ...
- Ikon `ICONS.globe` / `ICONS.lock` / `ICONS.server` kecil di depan tiap baris.
- **Zero paragraf**. Hanya daftar 1 baris per sesi.

---

## CATATAN PRODUKSI (untuk AI Visual)
1. **Ikon Wajib Pakai:** `ICONS.server`, `ICONS.globe`, `ICONS.gauge`, `ICONS.warning`, `ICONS.lock`, `ICONS.queue`.
2. **Teks Layar Maksimal:** 3–4 kata headline (54–68px) + 1 metrik raksasa (80–120px) + label node 1 kata.
3. **Safe Zone:** Jangan taruh elemen visual di bawah Y=1520px, kanan X=920px, atas Y=200px.
4. **Animasi Ambient:** `requestAnimationLoop` — panah flow bergerak pelan, angka koneksi naik turun, health check blink.
5. **Navigasi:** ← / → / Space untuk pindah beat. `window.__BEATS = 8` (0–7).
6. **Ekspor:** `window.__setBeat(n)`, `window.__step(dt)` untuk render deterministik.