# PEDOMAN VISUAL LAYAR — SYSTEM UNDER PRESSURE (v3)

> Revisi: 2026-09-23 — Aturan bahasa dinaikkan jadi **matriks bahasa**: seluruh teks yang tampil di layar/gambar/peraga WAJIB Bahasa Inggris, voiceover boleh Indonesia ATAU Inggris. Palet, safe zone, tipografi, dan arsitektur animasi disatukan ke dokumen ini.

## 0. Status dokumen — sumber tunggal untuk visual & bahasa

Dokumen ini **mengikat** seluruh grafis 9:16 (1080×1920), baik yang dibangun native Canvas 2D (Sesi 01–34 versi lama) maupun HyperFrames (pipeline baru).

Urutan menang kalau ada bentrokan:

1. `00 - PEDOMAN VISUAL SCREEN.md` (dokumen ini) — visual, bahasa, palet, safe zone, animasi.
2. `00 - KURIKULUM SYSTEM UNDER PRESSURE.md` — isi & penomoran sesi.
3. `0 - HANDOVER UNTUK AI BERIKUTNYA.md` — status proyek & riwayat keputusan.
4. `TASK.md` — pipeline produksi & temuan teknis.

Kalau dokumen lain menyebut palet, safe zone, atau aturan bahasa yang berbeda dari sini, **dokumen ini yang benar** — dan dokumen itu yang harus diperbaiki, bukan dilanggar.

---

## 1. Prinsip Utama: Visual Bergerak, Bukan Slide Presentasi

- **Layar (Canvas):** simulasi, aliran data, metrik, icon, diagram arsitektur. Tidak ada paragraf.
- **Voiceover (Audio):** menanggung 100% narasi, analogi, penjelasan konsep, dan alur cerita.
- **Dokumen (Markdown):** teks lengkap, istilah resmi, rumus, arsitektur mendalam.

Video hanya membawa 4 tahap: skenario → mekanisme → solusi naif yang gagal → cliffhanger. Bagian "Nama resminya", "Di dunia kita", dan "Lensa performance tester" hidup di dokumen lengkap, disebut di akhir video sebagai ajakan pendalaman.

---

## 2. Matriks Bahasa (WAJIB)

| Lapisan | Bahasa | Aturan |
|---|---|---|
| **Teks di layar** (punchline, label node, angka, satuan, state, tombol nav, watermark) | **English — selalu, tanpa pengecualian** | Tidak ada satu kata Indonesia pun yang boleh ter-render di canvas |
| **Gambar & peraga** (thumbnail, diagram, chart, badge, legenda, screenshot buatan) | **English** | Termasuk teks di dalam ilustrasi dan icon label |
| **Voiceover** | **Indonesia ATAU English** | Dipilih per render. Satu visual master melayani dua track audio |
| **Subtitle / caption terbakar** | **Mengikuti bahasa VO track** | VO Indonesia → caption Indonesia; VO English → caption English |
| **Metadata upload** (judul, deskripsi, hashtag) | **Mengikuti bahasa VO track** | Satu visual, dua paket upload |
| **Dokumen lengkap + beat sheet + catatan internal** | **Indonesia**, istilah teknis tetap English | Ini bahan baca tim, bukan yang tampil di layar |

### Konsekuensi untuk beat sheet

Setiap beat WAJIB mencatat empat hal:

1. `SCREEN TEXT (EN)` — persis seperti yang akan ter-render, ≤5 kata.
2. `VO-ID` — narasi Bahasa Indonesia.
3. `VO-EN` — narasi Bahasa Inggris (padanan, bukan terjemahan kata-per-kata).
4. Durasi detik.

Beat sheet lama (Sesi 01–34) masih memuat label layar berbahasa Indonesia seperti `2 SERVER · Satu Domain → Dua Mesin`. Itu **tidak valid lagi**. Terjemahkan ke English saat sesi itu dikonversi ke HyperFrames — jangan render ulang label Indonesia.

### Teks layar yang benar vs dilarang

| Elemen | Benar (EN) | Dilarang |
|---|---|---|
| Punchline | `EIGHT NEIGHBORS, ONE CPU` | `SERVER BELUM LIHAT APA PUN` |
| Label komponen | `Load Balancer`, `Redis Cache`, `Message Queue` | `Penyeimbang Beban`, `Antrean` |
| Angka & satuan | `1,400 ms`, `98%`, `4× slower` | `1.400 md`, `4× lebih lambat` |
| State | `SATURATED`, `HEALTHY`, `TIMEOUT` | `Jenuh`, `Sehat`, `Habis Waktu` |
| Sub-label | `Network Latency`, `Overcommit Ratio` | `Adil di Kertas, Berbahaya di Nyata` |
| Tombol nav | `NEXT →`, `← PREV` | `Selanjutnya` |

### Istilah teknis di VO Bahasa Indonesia — jangan diterjemahkan

`server`, `service`, `load balancer`, `cache`, `queue`, `pod`, `replica`, `timeout`, `fallback`, `circuit breaker`, `retry`, `rate limit`, `deploy`, `container`, `cluster`, `node`, `shard`, `partition`, `replication`, `throughput`, `latency`, `availability`, `consistency`, `durability`, `health check`, `graceful shutdown`, `backpressure`, `idempotent`.

---

## 3. Batas Teks di Layar (Strict Screen Text Budget)

| Elemen | Batasan | Font | Contoh |
|---|---|---|---|
| Punchline / beat title | maks **5 kata** | 72–80px / 800 | `EIGHT NEIGHBORS, ONE CPU` |
| Angka & satuan | 1 metrik dominan per beat | 120–140px / 800 | `1,400 ms` |
| Sub-label | maks 3 kata | 24–28px / 500 | `Network Latency` |
| Label node | 1–2 kata | 20–26px / 600 | `DNS`, `Redis` |
| Flow arrow label | 1–2 kata | 18px / 500 | `40 ms` |
| Navigation pill | 1–2 kata | 20–22px / 600 | `NEXT →` |
| **Paragraf / narasi** | **0 kata — DILARANG** | — | *(nol)* |

---

## 4. Icon SVG Berwarna (V2 — kanonik)

**Katalog:** `D:\SYSTEM-UNDER-PRESSURE\ICON-CATALOG-V2.html` — 57 SVG berwarna, Apache 2.0, dari `homarr-labs/dashboard-icons`.
**File lokal:** `D:\SYSTEM-UNDER-PRESSURE\_icons\homarr\*.svg` (57 file, siap inline).
**CDN:** `https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/<slug>.svg`

Katalog lama `Claude outputs/00 - ICON CATALOG.html` (11 icon Path2D) statusnya **legacy** — hanya untuk membaca kembali grafis Canvas 2D versi lama. Semua build baru pakai SVG V2. Jangan campur dua sistem icon di satu sesi.

### Embed

```html
<!-- Opsi A (dipakai di HyperFrames): inline SVG dari _icons/homarr -->
<div class="icon-wrap"><svg xmlns="http://www.w3.org/2000/svg" viewBox="...">...</svg></div>

<!-- Opsi B: CDN, untuk prototyping cepat saja -->
<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/redis.svg" width="48" height="48" />
```

**Wajib:** setelah mengunduh icon dari CDN, grep `"Couldn't find"` di seluruh file SVG. CDN pernah membalas 200 dengan isi string error, bukan SVG — dan icon-nya diam-diam hilang di render.

### Mapping komponen → slug

| Komponen | Slug | Komponen | Slug |
|---|---|---|---|
| Web / App Server | `server` | Service Discovery | `consul` |
| Database relasional | `postgresql` / `mysql` | Config / Secrets | `vault` |
| Database dokumen | `mongodb` | Cluster state store | `etcd` |
| In-memory cache | `redis` | Metrics | `prometheus` |
| Queue (log) | `kafka` | Dashboard | `grafana` |
| Queue (broker) | `rabbitmq` | Log aggregation | `loki` |
| Queue (lightweight) | `nats` | Tracing | `jaeger` |
| Load balancer / reverse proxy | `nginx` / `haproxy` | Error tracking | `sentry` |
| API gateway | `traefik` | CDN / edge | `cloudflare` |
| Sidecar proxy | `envoy` | Search | `elasticsearch` |
| Container runtime | `docker` | Object storage | `minio` |
| Orchestration | `kubernetes` | IaC | `terraform` |
| Service mesh | `istio` | Config mgmt | `ansible` |
| | | CI/CD | `jenkins` |

### Ukuran & warna

| Konteks | Ukuran |
|---|---|
| Icon hero / node tunggal | 80×80 |
| Icon di flow diagram | 48×48 |
| Icon di card / list | 36×36 |
| Icon nav / pill | 20×20 |

- Icon SVG berwarna tampil **as-is** — dikecualikan dari aturan "zero bright fills".
- Container wajib: `border-radius: 10px; background: rgba(255,255,255,0.04)` supaya icon float tanpa glare.
- Icon putih total / kuning terang: `filter: brightness(0.85)`.
- Jangan pakai white-fill icon tanpa container — hilang di panel gelap.

---

## 5. Safe Zone TikTok / Shorts (1080×1920) — angka kanonik

```
┌─────────────────────────────┐  Y: 0
│  AVOID: username platform   │  Y: 0–200
├─────────────────────────────┤  Y: 200
│   ZONA VISUAL AMAN          │
│   X: 60 – 960               │
│   Y: 200 – 1480             │
│               AVOID:        │
│               like / share  │
│               X: 920–1080   │
├─────────────────────────────┤  Y: 1480
│  AVOID: caption & audio     │  Y: 1480–1920
└─────────────────────────────┘  Y: 1920
```

**Zona aman: X 60–960, Y 200–1480.** Atas 200px, bawah 440px, kanan 160px. Angka lain yang pernah beredar (atas 130 / bawah 330 / kanan 165) sudah tidak dipakai. Setiap grafis wajib punya toggle "safe zone" untuk cek sebelum rekam.

---

## 6. Palet Warna Baku (Strict Dark Mode) — satu-satunya palet

| Token | Hex | Penggunaan |
|---|---|---|
| `--bg` / `--void` | `#090D12` | Background canvas (void) |
| `--panel` | `#0F1720` | Card, panel, node |
| `--panel2` | `#141E28` | Panel secondary / nested |
| `--border` | `#1C2936` | Border tipis |
| `--border2` | `#2B3D4F` | Border tebal / separator |
| `--txt` / `--ink` | `#E8E8E8` | Teks utama |
| `--dim` / `--ink2` | `#8A9BB0` | Teks sekunder |
| `--ink3` | `#5A6E7C` | Teks tersier / garis label |
| `--mint` | `#6EB8A6` | Request berjalan, healthy, respons cepat |
| `--amber` | `#D4B78A` | Compute & data kita, server, DB, warning ringan |
| `--slate` | `#7993A8` | Network, segmen eksternal, latency |
| `--lavender` | `#B8A1D9` | Segmen perangkat / device |
| `--rose` | `#C97373` | Error, bottleneck, saturasi, ditolak |

**Aturan ketat:**
- Background & panel HARUS gelap (`#090D12` / `#0F1720`). Zero bright fills. Tidak ada mode terang, tidak ada background yang berubah drastis antar beat.
- Warna aksen **hanya** untuk: tipografi bold, stroke/border, glow icon, highlight angka metrik.
- Icon SVG berwarna dikecualikan.

Palet neon lama (`#7FF4D2`, `#FFB454`, `#FF5D5D`, `#5B84A3`, `#B392FF`, void `#070B10`) **sudah tidak berlaku** — terlalu terang untuk kenyamanan mata. Jangan hidupkan kembali.

---

## 7. Tipografi

- **Big Shoulders Display** 700/800/900 — punchline & kalimat kunci besar.
- **IBM Plex Mono** 500/600 — angka, label node, data.
- **IBM Plex Sans** 400/500/600 — kontrol UI di luar frame (tombol, caption).
- Semua via Google Fonts `<link>`, bukan @font-face custom.

---

## 8. Layout Canvas 9:16

- Konten **merentang penuh** Y:200–Y:1480. Pakai `justify-content: space-evenly` atau `space-between` — bukan `center`, bukan `flex-start`.
- Card standar:

```css
.card {
  width: 960px;
  padding: 40px 48px;
  background: var(--panel);
  border: 1px solid var(--border);
  border-radius: 20px;
}
```

- CSS design token (`.punchline`, `.card`, `.flow-node`, dll) harus ada di `sesi-XX/index.html` — sub-composition inherit CSS dari parent via template mounting.

---

## 9. Arsitektur Animasi

### 9a. Aturan yang tidak boleh dilanggar (berlaku di Canvas 2D maupun GSAP)

**Nilai visual mengalir, tidak di-assign.** Setiap nilai (posisi, lebar segmen, opacity, skala) punya `current` dan `target`. Tiap frame:

```js
function smooth(cur, target, dt, rate){ return cur + (target-cur)*(1-Math.exp(-rate*dt)); }
```

Pola `value = beatIsX ? A : B` menghasilkan animasi yang terasa "manual" walau bergerak. Itu akar masalahnya, bukan kurang animasi.

**Dua jam terpisah — jangan digabung:**
- `at` (ambient time) — naik SETIAP frame, termasuk saat dijeda. Untuk partikel, scanline, breathing, osilasi. Ini yang membuat layar tidak pernah mati saat narator bicara panjang di satu beat.
- `bt` (playback time) — hanya naik saat auto-play. Untuk auto-advance beat.

Menggabungkan keduanya = seluruh animasi beku saat dijeda (bug nyata yang pernah terjadi).

### 9b. Makna gerakan (konsisten lintas sesi)

- **Titik cahaya berekor komet** (`globalCompositeOperation='lighter'`) = **satu request berjalan**. Bukan koneksi, bukan user. Koneksi digambar sebagai pipa/garis statis.
- **Titik pulang-pergi** = WAJIB untuk handshake/DNS/TLS. Handshake mahal justru karena bolak-balik; animasi satu arah menghapus alasannya.
- **Node menyala berurutan** mengikuti titik lewat = urutan pemrosesan.
- **Ripple/cincin di node** = event-driven, muncul TEPAT saat titik tiba (deteksi perubahan index leg), bukan timer independen.
- **Partikel ambient ±40 titik + scanline + reticle bernapas** = lapisan hidup dari jam `at`.
- **Kerumunan** = banyak partikel bergetar di sumber + arus titik `--rose` menuju tujuan.

### 9c. HyperFrames

- Tiap beat = sub-composition dibungkus `<template data-composition-id="...">`.
- Tiap host element `data-composition-src` butuh `data-composition-id` sendiri.
- Tiap file dengan timeline WAJIB `window.__timelines[compositionId] = tl` — tanpa itu engine tidak bisa seek.
- `gsap.from({opacity:0})` + inline `style="opacity:0"` = noop. Hapus inline opacity.
- Counting angka: `gsap.to({textContent: target}, {duration: 1.5, snap: 'textContent'})`.
- Icon masuk: `opacity:0, y:20` → `opacity:1, y:0`, `stagger: 0.08`.
- Transisi antar beat: fade `duration: 0.3`.

---

## 10. Durasi & Frame Rate

| Parameter | Nilai |
|---|---|
| Durasi per beat | 20–25 detik |
| Jumlah beat per sesi | 6–8 (7 = standar) |
| Total durasi video | **140–170 detik (2:20–2:50)** — hard cap di bawah 3:00 |
| Panjang narasi VO | 330–400 kata per bahasa |
| Frame rate render | **30 fps** |
| Resolusi | 1080×1920 |

VO per beat harus **lebih pendek** dari window beat-nya. Kalau lebih panjang: ringkas narasi atau naikkan style "lebih cepat" — jangan panjangkan beat sampai total melewati 3 menit.

---

## 11. Render & Verifikasi

```bash
cd "D:/SYSTEM-UNDER-PRESSURE/sup-hyperframes/sesi-XX"
npx hyperframes lint                 # 0 errors wajib
npx hyperframes snapshot             # cek visual per beat
npx hyperframes render --output "../renders/sesi-XX.mp4" --fps 30 --experimental-fast-capture=false
```

`--experimental-fast-capture=false` **wajib** — mode drawElement gagal verify di mesin ini (PSNR 24dB < threshold 32dB). Render 160s @30fps di mode screenshot butuh ~10–15 menit; itu normal.

### Verifikasi grafis standalone sebelum dikirim (jangan dilewati)

1. Buka file via `file://` di browser otomatis (Playwright/CDP), pasang listener `pageerror` + `console.error`.
2. Klik semua beat satu per satu, screenshot tiap beat.
3. Ambil **2 screenshot idle berjarak ±500ms tanpa play** — harus beda piksel. Identik = jam ambient mati (bug fatal).
4. Bersih dari error + ambient terbukti hidup → baru kirim.

Bug yang pernah hampir lolos: `ReferenceError: b is not defined` yang membuat layar kosong total. Tidak kelihatan dari membaca kode. Selalu jalankan.

---

## 12. Checklist Sebelum Render

- [ ] Semua teks di layar English — nol kata Indonesia
- [ ] Nol paragraf / narasi di canvas
- [ ] Punchline ≤5 kata, ≥72px, bold
- [ ] Satu metrik dominan ≥120px pakai warna aksen
- [ ] Semua node pakai icon SVG dari ICON-CATALOG-V2
- [ ] Icon container `rgba(255,255,255,0.04)` + `border-radius: 10px`
- [ ] Palet hanya dari tabel §6; background `#090D12` / `#0F1720`
- [ ] Konten merentang Y:200–1480, `space-evenly`
- [ ] Tidak ada elemen penting di atas 200 / bawah 1480 / kanan 920
- [ ] Nilai visual pakai `smooth()`, dua jam (`at`/`bt`) terpisah
- [ ] Ambient hidup saat dijeda (uji pixel-diff 2 screenshot idle)
- [ ] Total durasi 140–170s, 30fps
- [ ] Beat sheet punya SCREEN TEXT (EN) + VO-ID + VO-EN
- [ ] Lint HyperFrames 0 errors
- [ ] Render pakai `--experimental-fast-capture=false`
