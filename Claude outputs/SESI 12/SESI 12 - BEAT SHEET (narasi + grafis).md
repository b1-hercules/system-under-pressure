# SESI 12 — BEAT SHEET (narasi + grafis)
**Judul:** Stateless adalah Syarat: Mengapa Redis Bukan Sekadar Cache
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)
**Mode Visual:** Dark Mode Monitor (`#090D12`), Ikon Native (SVG/Path2D), Metrik Raksasa, Safe Zone (Bawah 400px, Kanan 160px, Atas 200px)

---

## BEAT 0 — HOOK: LOKET 1 VS LOKET 2 (0:00–0:18)
**Narasi:**
> "Kamu login di Server A. Detik berikutnya klik 'Bayar', Load Balancer kirim request ke Server B. Server B bilang: 'Kamu siapa?' — lalu kamu ter-logout. Kenapa? Karena aplikasimu **Stateful**."

**Visual:**
- Dua server berdampingan:
  - Server A: `ICONS.server` dengan badge status `SESSION #123 OK` (hijau).
  - Server B: `ICONS.server` dengan badge `KOSONG` ──► `ICONS.warning` (merah `#C97373`, label `401 LOGOUT`).
- User melompat dari A ke B dan ditolak.
- Metrik raksasa: **"401 ERROR"** (100px, rose `#C97373`).
- *Sub-label*: "Session Terkunci di RAM Server A".

---

## BEAT 1 — ARSITEKTUR STATELESS (0:18–0:38)
**Narasi:**
> "Solusinya: buat aplikasi **Stateless**. Server aplikasi cuma otak pemroses logika. Nol data user disimpan di RAM atau disk lokal. Semua node identik dan bisa diganti detik ini juga."

**Visual:**
- Diagram 3 server identik berjejer (`A`, `B`, `C` — semua `ICONS.server` mint `#6EB8A6`).
- Tanda silang merah tipis di atas RAM lokal masing-masing: "0% LOCAL STATE".
- Panah masuk dari atas bisa ke A, B, atau C dengan hasil yang sama persis.
- Metrik raksasa: **"STATELESS"** (100px, mint `#6EB8A6`).
- *Sub-label*: "Compute Engine Murni • Node Bebas Dihapus".

---

## BEAT 2 — REDIS SEBAGAI SHARED STATE STORE (0:38–0:58)
**Narasi:**
> "Di sinilah **Redis** sebenarnya dibutuhkan — bukan cuma cache query, tapi **Shared State Store**. Session disimpan terpusat di Redis dengan kecepatan sub-milidetik."

**Visual:**
- Top-Down Architecture:
  - Top: `ICONS.globe` (Users)
  - Mid: `ICONS.server` Cluster (Server A, B, C)
  - Bottom: `ICONS.database` / `ICONS.queue` besar di tengah (label `REDIS SHARED STORE` amber `#D4B78A`).
- Garis panah dua arah kilat dari tiap server ke Redis.
- Metrik raksasa: **"< 1 MS"** (90px, amber `#D4B78A`).
- *Sub-label*: "Shared Session Store • Auto TTL Expire".

---

## BEAT 3 — ROLLING DEPLOY & ZERO DOWNTIME (0:58–1:18)
**Narasi:**
> "Karena stateless, kamu bisa matikan Server A, ganti kode baru, lalu nyalakan lagi. User di tengah transaksi **tidak merasakan apa-apa** — request berikutnya langsung dilayani Server B dari session Redis."

**Visual:**
- Animasi Rolling Update:
  - Server A berubah jadi `REBOOT / UPDATE` (merah/abu-abu).
  - Traffic user otomatis mengalir ke Server B & C tanpa jeda.
  - Redis di bawah tetap menyala hijau konstan.
- Badge: `0 USER LOGOUT` (hijau tebal).
- Metrik raksasa: **"0 DOWNTIME"** (90px, mint `#6EB8A6`).
- *Sub-label*: "Bebas Scale-Out & Rolling Update".

---

## BEAT 4 — MASALAH CONCURRENCY: DOUBLE PAYMENT (1:18–1:38)
**Narasi:**
> "Tapi ada bahaya baru: jika user klik 'Bayar' dua kali bersamaan, Server A dan Server B bisa memproses di detik yang sama. Saldo terpotong dua kali! Perlu **Distributed Lock**."

**Visual:**
- Dua request bersamaan masuk:
  - Req 1 ──► Server A (`EXEC PAY $50`)
  - Req 2 ──► Server B (`EXEC PAY $50`)
- Saldo user terancam terpotong ganda (`-$100` merah berkedip `ICONS.warning`).
- Metrik raksasa: **"RACE CONDITION"** (80px, rose `#C97373`).
- *Sub-label*: "Dua Server Eksekusi Aksi Sama".

---

## BEAT 5 — REDIS DISTRIBUTED LOCK (SETNX) (1:38–2:00)
**Narasi:**
> "Dengan Redis **Distributed Lock** (`SETNX`), Server A mengambil kunci gembok lebih dulu. Server B ditolak dan disuruh menunggu. Transaksi aman dari eksekusi ganda."

**Visual:**
- Visualisasi Mutex Gembok:
  - Redis di tengah mengeluarkan `ICONS.lock` emas `#D4B78A` ke Server A (`LOCK ACQUIRED`).
  - Server B mencoba minta lock ──► tanda silang merah (`LOCK DENIED: WAIT`).
  - Setelah Server A selesai ──► Lock dilepas (`DELETE KEY`).
- Kode mini: `SET order:123 NX EX=10`.
- Metrik raksasa: **"MUTEX LOCK"** (90px, amber `#D4B78A`).

---

## BEAT 6 — TABEL STATEFUL VS STATELESS + REDIS (2:00–2:20)
**Narasi:**
> "Stateful mengunci kamu di satu mesin. Stateless + Redis memberi kebebasan scaling tak terbatas dan keandalan sejati."

**Visual:**
- Perbandingan 2 kolom (Stateful vs Stateless):
  - **STATEFUL (RAPUH):** `ICONS.warning` RAM Lokal | Gagal Scaledown | Crash = Logout | Lock Lokal
  - **STATELESS (SKALABEL):** `ICONS.lock` Redis Shared | Autoscaling Bebas | Zero Downtime | Distributed Lock
- Metrik raksasa: **"CLOUD READY"** (100px, mint `#6EB8A6`).
- *Sub-label*: "Fondasi Utama Sistem Terdistribusi".

---

## BEAT 7 — LEVEL GATEWAY (2:20–2:30)
**Narasi:**
> "Aplikasi sudah stateless, server bisa digandakan sesuka hati. Tapi bagaimana kalau sepuluh server kamu hijau semua, dan web-mu tetap mati total? Lanjut: **Sesi 13 — Semua Server Hidup, Sistem Tetap Mati (SPOF, HA, & Split Brain)**."

**Visual:**
- Kotak bergaris tebal (Level 1 Roadmap):
  - `07  Server yang Kamu Pesan` ✅
  - `08  Membesarkan / Memperbanyak` ✅
  - `09  Load Balancer & HAProxy` ✅
  - `10  Layer 4 dan Layer 7` ✅
  - `11  Satu Pintu untuk Semua` ✅
  - `12  Stateless adalah Syarat` ✅ (highlight selesai)
  - `13  Otomasi Penggandaan` → (next)
  - ...
- Metrik raksasa: **"SESI 13"** (90px, amber `#D4B78A`).
- *Sub-label*: "KUBERNETES • AUTOSCALING • DESIRED STATE".

---

## CATATAN PRODUKSI (untuk AI Visual)
1. **Ikon Wajib Digunakan:** `ICONS.server`, `ICONS.database`, `ICONS.lock`, `ICONS.warning`, `ICONS.globe`, `ICONS.queue`, `ICONS.gauge`.
2. **Pedoman Visual Layar:** Zero paragraf, metrik 80–120px, Safe Zones (Bottom 400px, Right 160px, Top 200px).
3. **Navigasi:** ← / → / Space. Ekspor `window.__setBeat(n)`, `window.__step(dt)`, `window.__BEATS = 8`.