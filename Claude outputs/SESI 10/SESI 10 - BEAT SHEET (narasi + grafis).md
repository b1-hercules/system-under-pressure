# SESI 10 — BEAT SHEET (narasi + grafis)
**Judul:** Layer 4 dan Layer 7: Satpam Buta vs Satpam Pintar
**Target Durasi:** 2:30–2:45
**Jumlah Beat:** 7 beat (0–7)
**Aspek Rasio:** 9:16 (1080×1920)
**Mode Visual:** Dark Mode Monitor (`#090D12`), Ikon Native (SVG/Path2D), Metrik Raksasa, Safe Zone (Bawah 400px, Kanan 160px, Atas 200px)

---

## BEAT 0 — HOOK: DUA TINGKAT KEPUTUSAN (0:00–0:18)
**Narasi:**
> "Bayangkan satpam di pintu masuk gedung. Satu cuma lihat nomor tiket di jaket tamu. Yang satu lagi buka tas, baca surat izin, lalu tentukan ruangan. Itu bedanya **Layer 4** dan **Layer 7**."

**Visual:**
- Diagram stack 2 kotak perbandingan kiri-kanan:
  - **Kiri:** `ICONS.gauge` (badge `L4`) — "TRANSPORT (IP:PORT)"
  - **Kanan:** `ICONS.server` (badge `L7`) — "APPLICATION (HTTP/URL)"
- Metrik raksasa di tengah: **"L4 vs L7"** (100px, warna mint `#6EB8A6`).
- *Sub-label*: "Koneksi Cepat vs Inspeksi Cerdas".

---

## BEAT 1 — LAYER 4: TCP PASSTHROUGH (0:18–0:38)
**Narasi:**
> "Di **Layer 4**, Load Balancer cuma peduli IP dan Port TCP. Enkripsi HTTPS tidak dibuka, isi pesan tidak dibaca. Cepat luar biasa — jutaan paket per detik dengan CPU sangat kecil."

**Visual:**
- Alur pipa cepat (fast binary stream):
  - `ICONS.globe` (label `CLIENT`) ──► `ICONS.gauge` (label `L4 LB`) ──► `ICONS.server` (label `BACKEND`)
- Paket data biner bergerak cepat (partikel glow meluncur tanpa henti).
- Badge status: `TLS PASSTHROUGH` (kunci gembok `ICONS.lock` tetap tertutup lewat LB).
- Metrik raksasa: **"1,000,000"** PPS (Packets Per Sec).
- *Sub-label*: "Protokol Agnostik • Zero Decrypt Overhead".

---

## BEAT 2 — LAYER 7: TLS TERMINATION & HTTP PARSING (0:38–0:58)
**Narasi:**
> "Tapi di **Layer 7**, Load Balancer membuka sertifikat SSL. Enkripsi didekripsi di depan — itu **TLS Termination**. LB membaca method GET, POST, header, dan URL path."

**Visual:**
- Diagram TLS Termination:
  - Client ──(Gembok Terkunci `ICONS.lock` `#6EB8A6`)──► `ICONS.server` (LB dengan kunci emas `#D4B78A`) ──(Data Terbuka / Plain HTTP)──► Backend Nodes.
- Animasi inspeksi HTTP request: kotak payload dengan baris `GET /api/v1/checkout HTTP/2`.
- Metrik raksasa: **"TLS OFFLOAD"** (80px, amber `#D4B78A`).
- *Sub-label*: "Backend Bebas Beban Enkripsi".

---

## BEAT 3 — FITUR L7: PATH-BASED ROUTING (0:58–1:18)
**Narasi:**
> "Karena paham HTTP, L7 bisa routing pintar: `/api/pay` dilempar ke server Payment, `/static` ke server gambar, `/ws` ke server WebSocket."

**Visual:**
- Diagram percabangan cerdas:
  - Satu pintu masuk L7 LB di tengah.
  - Cabang atas: `/api/checkout` ──► `ICONS.server` (Cluster Payment)
  - Cabang tengah: `/static/*` ──► `ICONS.database` (Cluster Storage/CDN)
  - Cabang bawah: `/ws` ──► `ICONS.queue` (Cluster WebSocket)
- Panah animasi berpendar sesuai jenis request.
- Metrik raksasa: **"PATH ROUTE"** (90px, mint `#6EB8A6`).
- *Sub-label*: "Satu Domain, Banyak Microservices".

---

## BEAT 4 — STICKY SESSION (SESSION AFFINITY) (1:18–1:38)
**Narasi:**
> "Bagaimana jika login user tersimpan di memori server A? L7 bisa pasang **Sticky Session** via cookie. User yang sama selalu balik ke server yang sama."

**Visual:**
- Dua user berbeda masuk:
  - User 1 (Cookie `SRV=A`) ──► selalu belok ke Server A (`ICONS.server`)
  - User 2 (Cookie `SRV=B`) ──► selalu belok ke Server B (`ICONS.server`)
- Ikon gembok/tali pengikat antara User dan Server.
- Metrik raksasa: **"STICKY"** (100px, warna slate `#7993A8`).
- *Sub-label*: "Session Affinity via Cookie Header".

---

## BEAT 5 — JEBAKAN STICKY SESSION (1:38–2:00)
**Narasi:**
> "Penyelamat instan, tapi jebakan jangka panjang. Kalau Server A crash atau restart: semua user-nya **ter-logout paksa**. Dan server tidak bisa autoscaling karena koneksi 'lengket'."

**Visual:**
- Server A tiba-tiba meledak / crash (`ICONS.warning` merah menyala).
- User 1 terputus: status **"SESSION LOST / 502 ERROR"** merah tebal.
- Beban tidak merata: Server A merah `100% CPU`, Server B hijau `5% CPU`.
- Metrik raksasa: **"SPOF SINK"** (90px, rose `#C97373`).
- *Sub-label*: "Solusi Nyata: Buat Stateless (Sesi 12)".

---

## BEAT 6 — TABEL PERBANDINGAN L4 VS L7 (2:00–2:20)
**Narasi:**
> "Pilih L4 untuk database, game, dan throughput murni jutaan koneksi. Pilih L7 untuk web microservices, path routing, dan SSL offloading."

**Visual:**
- Matrix perbandingan 2 kolom (L4 vs L7) bersih dengan ikon:
  - **L4:** Ikon `ICONS.gauge` • "TCP/UDP" • "Passthrough" • "Ekstrem Cepat"
  - **L7:** Ikon `ICONS.server` • "HTTP/JSON" • "TLS Offload" • "Path Routing"
- Metrik raksasa: **"L4 + L7"** (90px, mint `#6EB8A6`).
- *Sub-label*: "Kombinasi Standar Arsitektur Modern".

---

## BEAT 7 — LEVEL GATEWAY (2:20–2:30)
**Narasi:**
> "Traffic sudah terbagi rapi. Tapi bagaimana menangani koneksi lambat yang menyedot worker backend? Lanjut: **Sesi 11 — Satu Pintu untuk Semua (Reverse Proxy & Buffering)**."

**Visual:**
- Kotak bergaris tebal berisi roadmap Level 1:
  - `07  Server yang Kamu Pesan` ✅
  - `08  Membesarkan atau Memperbanyak` ✅
  - `09  Kalau Ada Dua Server` ✅
  - `10  Layer 4 dan Layer 7` ✅ (highlight selesai)
  - `11  Satu Pintu untuk Semua` → (next)
  - `12  Stateless adalah Syarat`
  - ...
- Metrik raksasa: **"SESI 11"** (90px, amber `#D4B78A`).
- *Sub-label*: "REVERSE PROXY • BUFFERING • RATE LIMIT".

---

## CATATAN PRODUKSI (untuk AI Visual)
1. **Ikon Wajib Digunakan:** `ICONS.gauge`, `ICONS.server`, `ICONS.lock`, `ICONS.globe`, `ICONS.database`, `ICONS.queue`, `ICONS.warning`.
2. **Pedoman Visual Layar:** Zero paragraf, metrik 80–120px, Safe Zones (Bottom 400px, Right 160px, Top 200px).
3. **Navigasi:** ← / → / Space. Ekspor `window.__setBeat(n)`, `window.__step(dt)`, `window.__BEATS = 8`.
