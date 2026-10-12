# Handover — SYSTEM UNDER PRESSURE

**Untuk:** AI berikutnya yang melanjutkan proyek ini
**Dari:** sesi sebelumnya (percakapan 2026-09-04 s/d 2026-09-07)
**Terakhir direkonsiliasi:** 2026-09-23 — kontradiksi lintas dokumen dibersihkan, aturan bahasa dinaikkan ke matriks bahasa (teks layar EN wajib, VO ID atau EN).
**Baca dokumen ini duluan, sebelum membuka file lain di folder ini.** Kalau ada yang bertentangan antara dokumen ini dan asumsi Anda sendiri, dokumen ini yang menang — ini rangkuman dari semua keputusan yang sudah diambil user, termasuk yang membatalkan keputusan sebelumnya.

---

## 1. Apa proyek ini, dan untuk siapa

User (iqbal) memimpin tim **performance tester** di sebuah perusahaan. Masalahnya konkret: timnya membaca dokumen desain sistem produksi perusahaan sendiri, tapi knowledge-nya belum rata — sebagian tidak paham kegunaan HAProxy, Redis, reverse proxy, SQL proxy, CQRS, Envoy, dst. Tujuannya bikin **seri pembelajaran dari nol sampai lanjutan**, sehingga tim itu bisa buka design doc dan langsung paham kenapa tiap komponen ada di situ.

**Yang eksplisit TIDAK diminta:** implementasi, koding, tutorial hands-on. Ini murni pembelajaran konsep dan cara berpikir.

**Prinsip inti kurikulum (jangan dilanggar):** setiap komponen (Redis, HAProxy, dst) diperkenalkan sebagai **jawaban dari rasa sakit yang sudah dirasakan pembaca**, bukan sebagai istilah yang didefinisikan duluan. Contoh: Redis baru disebut namanya di Sesi 12, setelah pembaca sudah merasakan sendiri masalah session hilang waktu server di-scale. Tema besar berulang: sistem tumbang bukan karena komponen terlemah, tapi karena komponen kuat diperkuat lalu memindahkan tekanan ke komponen lain yang tidak ikut diperkuat ("bottleneck shifting") — lihat Sesi 16.

---

## 2. Riwayat keputusan bentuk output — BACA URUTANNYA, keputusan terakhir yang berlaku

Bentuk output ini **berubah dua kali** sepanjang percakapan. AI berikutnya harus pakai keputusan TERAKHIR (bagian 2.3), bukan yang di tengah.

**2.1 — Keputusan awal:** dokumen bacaan lengkap per sesi, ~24 sesi, format markdown, 1 sesi/minggu.

**2.2 — Revisi pertama:** ditambah 2 output per sesi — *beat sheet* (naskah voice over + isyarat grafis) dan *grafis interaktif* (layout desktop, landscape-ish, dibawakan dengan tombol maju/mundur manual). Target durasi 5–6 menit, ~800 kata. **INI SUDAH TIDAK BERLAKU LAGI.**

**2.3 — KEPUTUSAN FINAL (yang berlaku sekarang):** user ingin seluruh seri jadi **video penjelasan di bawah 3 menit** (target 140–170 detik), untuk diunggah ke **YouTube Shorts dan TikTok**. Konsekuensinya:
- Ikuti **`00 - PEDOMAN VISUAL SCREEN.md`** secara ketat — dokumen itu yang menang kalau bentrok dengan catatan di sini:
  - Layar murni visual, meteran, indikator gerak, dan angka besar.
  - **DILARANG** menaruh paragraf penjelas, kotak definisi, atau slide teks di layar canvas. Detail logika 100% dibawakan oleh Voiceover.
  - Punchline di layar maksimal **5 kata** + satu angka metrik raksasa per beat.
- Semua grafis **wajib rasio 9:16 vertikal (1080x1920)**.
- Naskah berdurasi 2–3 menit (330–400 kata) dipertahankan utuh untuk narasi voiceover.
- Karena naskah sependek itu, **template 7-bagian tidak muat di video.** Videonya cuma bawa: skenario → mekanisme → solusi naif yang gagal → cliffhanger. Bagian "Nama resminya" (istilah design doc), "Di dunia kita" (konteks sistem produksi sungguhan), dan "Lensa performance tester" **pindah seluruhnya ke dokumen lengkap**, dan video menyebut dokumen itu di akhir sebagai ajakan pendalaman.
- Dokumen bacaan lengkap (dari 2.1) **tetap dipertahankan**, statusnya jadi "untuk tim yang mau mendalami", bukan lagi sumber utama yang dibaca semua orang.
- Judul unggahan pakai angka yang melawan intuisi (misal *"Aplikasimu cuma 2% dari waktu tunggu pengguna"*), bukan judul materi ("Sesi 01: ..."). Nomor seri masuk ke deskripsi, bukan judul. Tiga detik pertama harus langsung isi, tanpa intro/perkenalan.

**2.4 — KEPUTUSAN BAHASA (2026-09-23, paling baru — ini yang berlaku):**
- **Semua teks yang tampil di layar, gambar, dan peraga WAJIB Bahasa Inggris.** Tanpa pengecualian: punchline, label node, angka & satuan, state (`SATURATED`/`HEALTHY`), tombol nav, legenda diagram, teks di thumbnail.
- **Voiceover boleh Bahasa Indonesia ATAU Bahasa Inggris**, dipilih per render. Satu visual master melayani dua track audio — jangan bikin dua versi grafis.
- **Caption/subtitle dan metadata upload mengikuti bahasa VO track** yang dipakai.
- **Dokumen lengkap, beat sheet, dan catatan internal tetap Bahasa Indonesia** (istilah teknis tetap Inggris) — itu bahan baca tim, bukan yang tampil di layar.
- **Beat sheet wajib punya tiga kolom narasi:** `SCREEN TEXT (EN)`, `VO-ID`, `VO-EN`. Beat sheet Sesi 01–34 yang sudah ada masih memuat label layar berbahasa Indonesia — itu tidak valid lagi, terjemahkan ke English saat sesi itu dikonversi ke HyperFrames.

**Belum diputuskan user:** apakah live-classroom (dibawakan langsung dengan tombol manual) masih dibutuhkan sebagai output terpisah, atau grafis 9:16 yang sama dipakai untuk live juga. Sejauh ini grafis 9:16 punya dua mode navigasi (auto-play untuk rekaman, panah kiri/kanan untuk manual) — jadi satu file melayani dua kebutuhan itu. Jangan bikin versi desktop terpisah lagi kecuali user minta eksplisit.

---

## 3. Struktur kurikulum

**Status saat ini (2026-09-11, DIPERBARUI): 34 sesi, 5 level.** Ada draf lengkap di `00 - KURIKULUM SYSTEM UNDER PRESSURE.md` — sudah direnumbering secara menyeluruh, ini yang berlaku sekarang.

| Level | Judul | Sesi | Pertanyaan besar |
|---|---|---|---|
| 0 | Membaca Tekanan | 1–6 | Apa yang sebenarnya habis ketika sistem "lambat"? |
| 1 | Menggandakan Mesin | 7–15 | Apa harga dari kata "banyak server"? (bare metal/VM/container, HAProxy, L4/L7, reverse proxy, Redis sebagai session store, HA, GTM/LTM/co-location, OCP/Kubernetes) |
| 2 | Database adalah Leher Botol | 16–21 | Kenapa menambah pods justru membunuh sistem? (SQL proxy, read replica, Redis cache, sharding, CQRS) |
| 3 | Sistem yang Saling Bergantung | 22–31 | Bagaimana ratusan layanan gagal bersamaan? (ESB/API gateway, REST/gRPC/GraphQL, Envoy/service mesh, cascading failure, retry storm, Kafka/RabbitMQ, rate limiting, load & chaos test, observability, capacity planning & design doc) |
| 4 | Mata yang Tak Pernah Tidur | 32–34 | Kenapa log yang "pasti ada" tetap hilang saat insiden, dan berapa harga benar-benar melihat sistem? (sidecar/Fluent Bit/Fluentd, Elasticsearch/ILM/Kibana, Dynatrace vs OTel+Prometheus+Loki+Tempo+Grafana) |

**✅ RESTRUKTURISASI BESAR (2026-09-11) — merespons pertanyaan user "Materi tentang redis envoy sudah ada?":**
- Investigasi menemukan: Redis sudah ada (Sesi 12 & 19), tapi **Envoy belum ada file-nya** meski ada di kurikulum.
- Investigasi juga menemukan **ketidakcocokan total antara kurikulum dan file di disk** (Sesi 23–28 lama).
- Solusi: renumber Sesi 23–31 lama → 25–34 (geser +2), lalu sisipkan 3 sesi baru: **Sesi 23** (REST/gRPC/GraphQL), **Sesi 24** (Envoy & service mesh), **Sesi 31** (membaca design doc / synthesis Level 3).
- Kurikulum kini **34 sesi / 5 level** — Level 3 menjadi 10 sesi (22–31), Level 4 bergeser ke 32–34.

**✅ LUBANG KURIKULUM YANG SEMPAT DICATAT DI VERSI SEBELUMNYA — SUDAH DIPUTUSKAN USER (2026-09-07):**
- Kafka: sudah ada (sekarang Sesi 26).
- RabbitMQ: **diputuskan** — dikontraskan di dalam Sesi 26 (broker vs log), bukan sesi terpisah. Sudah masuk ke draf kurikulum.
- OCP/OpenShift/Kubernetes: **usul 2-sesi diterima user**, plus diperluas — bukan cuma 2 sesi. Sekarang ada **3 sesi baru** di Level 1: Sesi 7 (bare metal/VM/container/overcommit), Sesi 14 (GTM/LTM/co-location/availability zone — ini permintaan baru yang tidak ada di draf sebelumnya), dan Sesi 15 (OCP/Kubernetes: ReplicaSet, HPA, requests/limits, probe).
- **Permintaan baru lain yang sudah masuk ke draf:** REST vs gRPC vs GraphQL — sekarang Sesi 23 di Level 3, ditempatkan tepat setelah "Ketika Layanan Dipecah" karena bahas bagaimana layanan-layanan yang baru dipecah itu benar-benar saling bicara.
- Horizontal scaling vs vertical scaling: user sempat minta ini ditambahkan lagi — **sudah ada sejak awal** di Sesi 8 (dulu Sesi 7, "Membesarkan atau Memperbanyak"). Tidak dibuatkan sesi baru; kalau user masih merasa kurang dalam, tanyakan apakah Sesi 8 perlu diperdalam.

**Karena Level 1 tumbuh dari 6 jadi 9 sesi, SEMUA nomor sesi dari Level 2 dan Level 3 lama ikut bergeser +3** (lalu Level 3 bergeser +1 lagi karena sisipan Sesi 23). Contoh penting: Sesi 13 lama ("Pods Naik, Database Tumbang") **sekarang Sesi 16**. File `SESI 13 - GRAFIS (Pods Naik, DB Tumbang).html` sudah di-rename jadi `SESI 16 - GRAFIS (Pods Naik, DB Tumbang).html` — kalau ada referensi lama ke "Sesi 13" di percakapan atau catatan, itu sekarang Sesi 16.

Isi lengkap (skenario, mekanisme, istilah) untuk 4 sesi baru (7, 14, 15, 23) **sudah ditulis di level capsule/peta**, tapi **belum ada dokumen lengkap 7-bagian, beat sheet, atau grafis** untuk sesi-sesi itu — sama seperti sesi lain yang belum diproduksi penuh.

---

## 4. Format output per sesi (3 file, semua di folder ini)

```
SESI NN - <judul>.md                          ← dokumen lengkap (7 bagian, sumber pendalaman)
SESI NN - BEAT SHEET (narasi + grafis).md     ← per beat: SCREEN TEXT (EN) + VO-ID + VO-EN + durasi
SESI NN - SHORT 9-16 (<judul grafis>).html    ← grafis vertikal, standalone, INI yang dipublikasikan sbg Artifact juga
```

**Dokumen lengkap** — template 7 bagian: (1) Bayangkan jika, (2) Apa yang sebenarnya terjadi, (3) Bagaimana jika kita coba... (solusi naif yang gagal), (4) Nama resminya, (5) Di dunia kita, (6) Lensa performance tester, (7) Pertanyaan untuk ronde berikutnya (cliffhanger ke sesi selanjutnya).

**Beat sheet** — aturan penulisan naskah lisan itu beda dari dokumen:
- Kalimat pendek, tanpa tanda kurung/tabel/catatan kaki — itu alat baca, bukan alat dengar.
- Angka di narasi ditulis cara diucapkan: "lima ratus tiga puluh milidetik" (VO-ID) / "five hundred thirty milliseconds" (VO-EN). Di layar tetap `530 ms`.
- Pengulangan itu KELEBIHAN di lisan (pendengar tidak bisa mundur baca ulang) — poin penting disebut dua kali dengan kalimat berbeda.
- **Setiap beat catat empat hal:** `SCREEN TEXT (EN)` ≤5 kata, `VO-ID`, `VO-EN`, dan durasi detik.
- 6–8 beat per sesi (7 = standar) pas untuk 330–400 kata per bahasa, total 140–170 detik.

Format beat yang benar:

```markdown
## BEAT 2 — ROUND ROBIN (0:44–1:06 · 22s)
**SCREEN TEXT (EN):** `ROUND ROBIN` · sub: `Fair On Paper` · metric: `REQ 1 → A`
**VO-ID:** "Strategi paling sederhana: round robin. Request satu ke A, request dua ke B..."
**VO-EN:** "The simplest strategy: round robin. Request one goes to A, request two goes to B..."
**VISUAL:** icon `haproxy` 48px di tengah, panah bergantian ke node A dan B, gauge A naik tajam.
```

**Grafis 9:16** — lihat bagian 5 untuk detail visual & teknis lengkap.

---

## 5. Identitas visual (dirombak 2026-09-04, direkonsiliasi 2026-09-23)

Rombakan pertama (teal, kotak rounded datar, ala dashboard SaaS) **ditolak user** karena "masih sama" dan generik. Versi finalnya:

### Konsep
**Layar monitor tanda-vital / oscilloscope** — gelap total, disengaja, satu dunia visual tanpa mode terang (sah menurut skill artifact-design: desain yang komit ke satu suasana boleh single-theme). Groundingnya dari subjek: performance tester = orang yang membaca instrumen; latency = sinyal yang berjalan, diukur dalam milidetik.

### Palet warna — JANGAN salin dari sini, ambil dari pedoman visual

Palet kanonik hidup di **`00 - PEDOMAN VISUAL SCREEN.md` §6**. Itu satu-satunya sumber.

Ringkas: void `#090D12`, panel `#0F1720` / `#141E28`, border `#1C2936` / `#2B3D4F`, teks `#E8E8E8` / `#8A9BB0` / `#5A6E7C`, aksen mint `#6EB8A6`, amber `#D4B78A`, slate `#7993A8`, lavender `#B8A1D9`, rose `#C97373`.

**Dark mode wajib, tidak ada mode terang, tidak ada background yang berubah drastis antar beat.** Warna aksen hanya untuk tipografi bold, stroke, glow icon, dan highlight angka metrik — bukan untuk mengisi bidang besar. Icon SVG berwarna dikecualikan.

**Palet neon versi pertama sudah MATI** (`--void:#070B10`, `--pulse:#7FF4D2`, `--ours:#FFB454`, `--crit:#FF5D5D`, `--net:#5B84A3`, `--dev:#B392FF`). Terlalu terang, bikin mata capek. Kalau menemukan nilai itu di file HTML lama, ganti ke padanannya di pedoman visual — jangan dihidupkan kembali.

### Tipografi (final — JANGAN kembali ke Archivo/teal)
- **Big Shoulders Display** 700/800/900 — kalimat kunci besar di layar (gothic kondensasi industrial)
- **IBM Plex Mono** 500/600 — angka, label node, data
- **IBM Plex Sans** 400/500/600 — kontrol UI di luar frame (tombol, caption)
- Semua dari Google Fonts via `<link>`, bukan @font-face custom.

### Arsitektur animasi — INI YANG PALING PENTING, jangan diulang kesalahannya
Bug pertama yang ditemukan user: animasi terasa "manual" walau sudah bergerak. Akar masalahnya arsitektur, bukan kurang animasi — nilai di-set instan (`value = beatIsX ? A : B`) alih-alih mengalir.

**Pola wajib dipakai:** setiap nilai visual (posisi menyala, lebar segmen, opacity fokus, skala elemen) punya `current` dan `target`. Tiap frame: `current = lerp_exponential(current, target, dt, rate)` — bukan pernah di-assign langsung. Efeknya seluruh transisi otomatis mengalir dengan inersia, tanpa perlu menganimasikan satu-satu.

```js
function smooth(cur, target, dt, rate){ return cur + (target-cur)*(1-Math.exp(-rate*dt)); }
```

**Dua jam terpisah — WAJIB, jangan digabung:**
- `at` (ambient time) — bertambah SETIAP frame tanpa syarat, termasuk saat dijeda/manual. Dipakai untuk partikel, scanline, breathing/denyut, osilasi. Ini yang membuat layar tidak pernah "mati" walau user sedang bicara panjang di satu beat.
- `bt` (playback time) — hanya bertambah saat auto-play aktif. Dipakai untuk auto-advance ke beat berikutnya.

Bug yang pernah terjadi karena menyatukan kedua jam ini: seluruh animasi beku saat dijeda — persis kondisi waktu dibawakan live manual dengan tombol panah. Kalau AI berikutnya menulis ulang dari nol, JANGAN ulangi ini — pisahkan sejak awal.

### Makna gerakan (konsistensi lintas sesi — pertahankan encoding ini)
- **1 titik cahaya dengan ekor komet** (pakai `globalCompositeOperation='lighter'` untuk efek glow aditif) = **satu request yang sedang berjalan**. BUKAN koneksi, bukan user. Kalau nanti perlu menggambarkan koneksi (state tetap, bukan request lewat), pakai encoding lain (garis/pipa statis), jangan titik bergerak — supaya tidak tertukar makna antar sesi.
- **Titik pulang-pergi (round trip)** = WAJIB untuk handshake/DNS/TLS. Ini sempat jadi bug — titik digambar satu arah padahal narasinya "saling menyapa tiga kali". Handshake itu mahal justru KARENA bolak-balik; animasi satu arah menghapus alasannya.
- **Node menyala berurutan mengikuti titik lewat** = urutan pemrosesan.
- **Ripple/cincin di sebuah node** = event-driven — muncul TEPAT saat titik tiba (dideteksi lewat perubahan index leg lintasan), bukan timer independen yang kebetulan sinkron.
- **Partikel ambient (~40 titik debu melayang) + scanline yang menyapu terus + reticle/bingkai yang "bernapas" pelan (sin wave kecil)** = lapisan hidup yang jalan terus dari jam `at`, terlepas dari beat atau status play. Ini yang menjawab keluhan "grafis mati saat idle".
- **Kerumunan (beat banyak user)** = banyak partikel bergetar di sekitar sumber + arus titik warna bahaya (`--crit`) mengalir menuju tujuan.

### Kanvas dan area aman
- Kanvas virtual **1080×1920**, semua elemen (termasuk teks) digambar di `<canvas>`, discale via `ctx.setTransform`. Bingkai halaman `aspect-ratio:9/16` = persis yang direkam layar.
- **Area aman TikTok/Shorts:** zona visual aman X `60–960`, Y `200–1480`. Artinya hindari atas 200px, bawah 440px (caption + tombol platform), kanan 160px (like/share). Angka lama (atas 130 / bawah 330 / kanan 165) sudah tidak dipakai — pakai angka di `00 - PEDOMAN VISUAL SCREEN.md` §5. Setiap grafis wajib punya toggle "Area aman" untuk cek sebelum merekam.
- Auto-play (untuk rekam) DAN navigasi manual panah kiri/kanan (untuk live) — dua-duanya wajib ada di setiap grafis baru.

### Cara bikin file standalone yang bisa diklik langsung
File sumber untuk Artifact tool TIDAK punya `<!doctype>/<head>/<body>` (ditambah otomatis saat publish). Untuk file yang bisa dibuka langsung dari folder (dobel klik), bungkus manual: potong di penanda pembuka konten (misal `<div class="wrap">`), semua sebelum itu (title/link font/style) masuk `<head>`, sisanya masuk `<body>`, tambah reset kecil (`color-scheme:dark`, margin 0, viewport meta). Pola pembungkusnya sederhana — cari-ganti string, bukan library.

### Struktur Folder & Pengorganisasian
Setiap sesi disimpan di folder terpisah di dalam `Claude outputs/`:
- `Claude outputs/SESI 01/`
- `Claude outputs/SESI 02/`
- `Claude outputs/SESI 03/` ... dst.
Dokumen umum/kurikulum (`0 - HANDOVER UNTUK AI BERIKUTNYA.md`, `00 - KURIKULUM SYSTEM UNDER PRESSURE.md`) tetap berada di root `Claude outputs/`.

### Verifikasi sebelum kirim ke user (WAJIB, jangan lewati)
Chromium + Playwright ada di container cloud (`/opt/pw-browsers/chromium` — **jangan** jalankan `playwright install`, sudah terpasang). Sebelum mengirim grafis baru ke user:
1. Buka file via `file://` di Playwright, pasang listener `pageerror` dan `console` (error).
2. Klik semua beat satu-satu, screenshot tiap satu.
3. **Ambil 2 screenshot kondisi idle berjarak ~500ms tanpa play** — harus BEDA secara piksel. Kalau identik, berarti jam ambient tidak jalan (bug fatal, animasi beku).
4. Baru setelah bersih dari error dan ambient terbukti hidup, publish + kirim.

Bug nyata yang pernah lolos sampai hampir terkirim: variabel yang dipakai di luar cakupannya (`ReferenceError: b is not defined`) yang membuat SELURUH render gagal total dan layar kosong — tidak kelihatan dari membaca kode, hanya kelihatan dari menjalankannya sungguhan di browser. **Jangan asumsikan kode benar hanya karena tidak ada typo yang kelihatan — selalu jalankan.**

---

## 6. Status file per sesi saat ini

| Sesi | File Terbuat | Status |
|---|---|---|
| **Kurikulum** | `00 - KURIKULUM SYSTEM UNDER PRESSURE.md` | **Final, 34 sesi / 5 level.** Level 3 = Sesi 22–31, Level 4 = Sesi 32–34. Penomoran disinkronkan dengan folder di disk 2026-09-23. |
| **Sesi 01** | `SESI 01 - Satu User, Satu Server.md`<br>`SESI 01 - BEAT SHEET (narasi + grafis).md`<br>`SESI 01 - SHORT 9-16 (Ke Mana 1,4 Detik Pergi).html`<br>`renders/SESI_01_FULL_1080x1920.mp4` | **100% Selesai & Video Ter-render** (Icon Native) |
| **Sesi 02** | `SESI 02 - Ke Mana Waktu Pergi.md`<br>`SESI 02 - BEAT SHEET (narasi + grafis).md`<br>`SESI 02 - SHORT 9-16 (Ke Mana Waktu Pergi).html`<br>`renders/SESI_02_FULL_1080x1920.mp4` | **100% Selesai & Video Ter-render** (Icon Native) |
| **Sesi 03** | `SESI 03 - Antrean Tidak Pernah Bohong.md`<br>`SESI 03 - BEAT SHEET (narasi + grafis).md`<br>`SESI 03 - SHORT 9-16 (Antrean Tidak Pernah Bohong).html`<br>`renders/SESI_03_FULL_1080x1920.mp4` | **100% Selesai & Video Ter-render** (Icon Native) |
| **Sesi 04** | `SESI 04 - Tiga Angka yang Sering Tertukar.md`<br>`SESI 04 - BEAT SHEET (narasi + grafis).md`<br>`SESI 04 - SHORT 9-16 (Tiga Angka yang Sering Tertukar).html`<br>`renders/SESI_04_FULL_1080x1920.mp4` | **100% Selesai & Video Ter-render** (Icon Native) |
| **Sesi 05** | `SESI 05 - Yang Sebenarnya Habis.md`<br>`SESI 05 - BEAT SHEET (narasi + grafis).md`<br>`SESI 05 - SHORT 9-16 (Yang Sebenarnya Habis).html`<br>`renders/SESI_05_FULL_1080x1920.mp4` | **100% Selesai & Video Ter-render** (Icon Native) |
| **Sesi 06** | `SESI 06 - Hukum yang Membatasi Segalanya.md`<br>`SESI 06 - BEAT SHEET (narasi + grafis).md`<br>`SESI 06 - SHORT 9-16 (Hukum yang Membatasi Segalanya).html`<br>`renders/SESI_06_FULL_1080x1920.mp4` | **100% Selesai & Video Ter-render** (Icon Native, Level 0 Selesai!) |
| **Sesi 07** | `SESI 07 - Server yang Kamu Pesan, Bukan yang Kamu Dapat.md`<br>`SESI 07 - BEAT SHEET (narasi + grafis).md`<br>`SESI 07 - SHORT 9-16 (Server yang Kamu Pesan).html`<br>`renders/SESI_07_FULL_1080x1920.mp4` | **100% Selesai & Video Ter-render** (Icon Native, Level 1 Pembuka) |
| **Sesi 08** | `SESI 08 - Membesarkan atau Memperbanyak.md`<br>`SESI 08 - BEAT SHEET (narasi + grafis).md`<br>`SESI 08 - SHORT 9-16 (Membesarkan atau Memperbanyak).html`<br>`renders/SESI_08_FULL_1080x1920.mp4` | **100% Selesai — HTML REBUILD 2026-09-10** (Canvas 2D murni + ICONS native, template Sesi 09, 7 beat, tanpa p5.js, verified Playwright) |
| **Sesi 09** | `SESI 09 - Kalau Ada Dua Server, Siapa yang Menentukan.md`<br>`SESI 09 - BEAT SHEET (narasi + grafis).md`<br>`SESI 09 - SHORT 9-16 (Kalau Ada Dua Server).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) |
| **Sesi 10** | `SESI 10 - Layer 4 dan Layer 7.md`<br>`SESI 10 - BEAT SHEET (narasi + grafis).md`<br>`SESI 10 - SHORT 9-16 (Layer 4 dan Layer 7).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) |
| **Sesi 11** | `SESI 11 - Satu Pintu untuk Semua.md`<br>`SESI 11 - BEAT SHEET (narasi + grafis).md`<br>`SESI 11 - SHORT 9-16 (Satu Pintu untuk Semua).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) |
| **Sesi 12** | `SESI 12 - Stateless adalah Syarat.md`<br>`SESI 12 - BEAT SHEET (narasi + grafis).md`<br>`SESI 12 - SHORT 9-16 (Stateless adalah Syarat).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) |
| **Sesi 13** | `SESI 13 - Semua Server Hidup, Sistem Tetap Mati.md`<br>`SESI 13 - BEAT SHEET (narasi + grafis).md`<br>`SESI 13 - SHORT 9-16 (Semua Server Hidup, Sistem Tetap Mati).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) |
| **Sesi 14** | `SESI 14 - Ketika Satu Gedung Tidak Cukup.md`<br>`SESI 14 - BEAT SHEET (narasi + grafis).md`<br>`SESI 14 - SHORT 9-16 (Ketika Satu Gedung Tidak Cukup).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) |
| **Sesi 15** | `SESI 15 - Robot yang Menjaga Pod Tetap Hidup.md`<br>`SESI 15 - BEAT SHEET (narasi + grafis).md`<br>`SESI 15 - SHORT 9-16 (Robot yang Menjaga Pod).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) |
| **Sesi 16** | `SESI 16 - Pods Naik Database Tumbang.md`<br>`SESI 16 - BEAT SHEET (narasi + grafis).md`<br>`SESI 16 - SHORT 9-16 (Pods Naik DB Tumbang).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) |
| **Sesi 17** | `SESI 17 - Penjaga Pintu Database.md`<br>`SESI 17 - BEAT SHEET (narasi + grafis).md`<br>`SESI 17 - SHORT 9-16 (Penjaga Pintu Database).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) |
| **Sesi 18** | `SESI 18 - Membaca Jauh Lebih Sering daripada Menulis.md`<br>`SESI 18 - BEAT SHEET (narasi + grafis).md`<br>`SESI 18 - SHORT 9-16 (Membaca Jauh Lebih Sering).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) |
| **Sesi 19** | `SESI 19 - Menunda Pertanyaan ke Database.md`<br>`SESI 19 - BEAT SHEET (narasi + grafis).md`<br>`SESI 19 - SHORT 9-16 (Menunda Pertanyaan ke Database).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) |
| **Sesi 20** | `SESI 20 - Kalau Satu Database Tidak Cukup.md`<br>`SESI 20 - BEAT SHEET (narasi + grafis).md`<br>`SESI 20 - SHORT 9-16 (Kalau Satu Database Tidak Cukup).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) |
| **Sesi 21** | `SESI 21 - Memisahkan Jalur Baca dan Jalur Tulis.md`<br>`SESI 21 - BEAT SHEET (narasi + grafis).md`<br>`SESI 21 - SHORT 9-16 (Memisahkan Jalur Baca dan Tulis).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) |
| **Sesi 22** | `SESI 22 - Ketika Layanan Dipecah.md`<br>`SESI 22 - BEAT SHEET (narasi + grafis).md`<br>`SESI 22 - SHORT 9-16 (Ketika Layanan Dipecah).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) |
| **Sesi 23** | `SESI 23 - Bahasa yang Dipakai Layanan untuk Bicara.md`<br>`SESI 23 - BEAT SHEET (narasi + grafis).md`<br>`SESI 23 - SHORT 9-16 (Bahasa Antar Layanan).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) — **BARU 2026-09-11** |
| **Sesi 24** | `SESI 24 - Lalu Lintas Antar Layanan.md`<br>`SESI 24 - BEAT SHEET (narasi + grafis).md`<br>`SESI 24 - SHORT 9-16 (Lalu Lintas Antar Layanan).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) — **BARU 2026-09-11 (ENVOY / SERVICE MESH)** |
| **Sesi 25** | `SESI 25 - Efek Domino Cascading Failure.md`<br>`SESI 25 - BEAT SHEET (narasi + grafis).md`<br>`SESI 25 - SHORT 9-16 (Efek Domino Cascading Failure).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) — *Renumber dari Sesi 23 lama* |
| **Sesi 26** | `SESI 26 - Ketika Semua Mencoba Lagi.md`<br>`SESI 26 - BEAT SHEET (narasi + grafis).md`<br>`SESI 26 - SHORT 9-16 (Ketika Semua Mencoba Lagi).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) — *Renumber dari Sesi 24 lama* |
| **Sesi 27** | `SESI 27 - Menampung Beban Tanpa Menunggu.md`<br>`SESI 27 - BEAT SHEET (narasi + grafis).md`<br>`SESI 27 - SHORT 9-16 (Menampung Beban Tanpa Menunggu).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) — *Renumber dari Sesi 25 lama* |
| **Sesi 28** | `SESI 28 - Membatasi Arus.md`<br>`SESI 28 - BEAT SHEET (narasi + grafis).md`<br>`SESI 28 - SHORT 9-16 (Membatasi Arus).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) — *Renumber dari Sesi 26 lama* |
| **Sesi 29** | `SESI 29 - Menembak Server Sendiri.md`<br>`SESI 29 - BEAT SHEET (narasi + grafis).md`<br>`SESI 29 - SHORT 9-16 (Menembak Server Sendiri).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) — *Renumber dari Sesi 27 lama* |
| **Sesi 30** | `SESI 30 - Tiga Pilar Observability.md`<br>`SESI 30 - BEAT SHEET (narasi + grafis).md`<br>`SESI 30 - SHORT 9-16 (Tiga Pilar Observability).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) — *Renumber dari Sesi 28 lama* |
| **Sesi 31** | `SESI 31 - Membaca Design Doc Seperti Orang Dalam.md`<br>`SESI 31 - BEAT SHEET (narasi + grafis).md`<br>`SESI 31 - SHORT 9-16 (Membaca Design Doc Seperti Orang Dalam).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) — **BARU 2026-09-11 (Level 3 Synthesis)** |
| **Sesi 32** | `SESI 32 - Pipa yang Tak Terlihat.md`<br>`SESI 32 - BEAT SHEET (narasi + grafis).md`<br>`SESI 32 - SHORT 9-16 (Pipa yang Tak Terlihat).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) — *Renumber dari Sesi 29 lama* |
| **Sesi 33** | `SESI 33 - Harga Sebuah Index.md`<br>`SESI 33 - BEAT SHEET (narasi + grafis).md`<br>`SESI 33 - SHORT 9-16 (Harga Sebuah Index).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) — *Renumber dari Sesi 30 lama* |
| **Sesi 34** | `SESI 34 - Beli Mata atau Rakit Sendiri.md`<br>`SESI 34 - BEAT SHEET (narasi + grafis).md`<br>`SESI 34 - SHORT 9-16 (Beli Mata atau Rakit Sendiri).html` | **100% Selesai & Terverifikasi Playwright** (Tanpa Render) — *Renumber dari Sesi 31 lama* |

---

## 6b. Ringkasan Akhir Kurikulum
Seluruh 34 Sesi kurikulum **SYSTEM UNDER PRESSURE** telah berhasil diselesaikan secara utuh 100%:
- **Level 0 (Sesi 01–06):** Anatomi Mesin Tunggal & Batas Fisik Hardware.
- **Level 1 (Sesi 07–15):** Menggandakan Mesin (Horizontal Scaling, L4/L7 LB, Stateless, HA, Multi-DC, Kubernetes).
- **Level 2 (Sesi 16–21):** Database adalah Leher Botol (PgBouncer, Read Replica, Redis cache & session store, Sharding, CQRS).
- **Level 3 (Sesi 22–31):** Sistem yang Saling Bergantung (ESB/API Gateway, REST/gRPC/GraphQL, Envoy/service mesh, Cascading Failure, Retry Storm & Jitter, Kafka/RabbitMQ, Rate Limiter, Load & Chaos Test, Observability 3 Pilar, Design Doc Synthesis).
- **Level 4 (Sesi 32–34):** Mata yang Tak Pernah Tidur (pipa log & sidecar, Elasticsearch & Kibana, Dynatrace vs jalur DIY).

---

## 7. Tool terpasang: video-use (untuk edit rekaman, BUKAN untuk bikin grafis animasi)

Kalau nanti user mulai merekam rekaman asli (dirinya bicara + layar), ada editor video terpasang di **komputer user** (bukan container cloud) di `$HOME/Developer/video-use` (clone dari github.com/browser-use/video-use). VM sesi user itu **hilang tiap sesi baru** — karena itu ada script bootstrap idempoten di `D:\SYSTEM UNDER PRESSURE\_tools\bootstrap-video-use.sh` yang harus dijalankan di awal tiap sesi baru sebelum pakai video-use:

```bash
bash "$HOME/mnt/SYSTEM UNDER PRESSURE/_tools/bootstrap-video-use.sh"
```

Script ini clone/pull repo, bikin venv, pasang numpy+pillow+requests (bukan librosa/matplotlib penuh seperti di `pyproject.toml` — helper-nya ternyata cuma butuh 3 paket itu), dan menyalin API key ElevenLabs dari lokasi persisten kalau sudah ada.

**⚠️ API key ElevenLabs BELUM DIBERIKAN user.** Kalau user mulai minta transkripsi rekaman, minta key-nya sekali (elevenlabs.io/app/settings/api-keys), simpan ke `_tools/video-use-credentials.env` (bukan langsung ke repo, karena repo hilang tiap sesi). Jangan pernah menjalankan transkripsi tanpa diminta — itu memotong kredit berbayar.

**Jebakan yang sudah ditemukan:** folder yang di-mount dari disk Windows (`D:\...`) tidak bisa dipakai operasi git (`clone` gagal di file lock `.git/config`). Repo HARUS ada di `$HOME/Developer`, bukan di dalam `mnt/`.

Catatan penting: video-use itu **editor footage rekaman kamera**, bukan alat bikin animasi seperti grafis 9:16 di atas. Animasi dibangun manual sebagai HTML/canvas (bagian 5), bukan lewat video-use.

---

## 8. Pertanyaan yang harus ditanyakan ke user di awal, sebelum lanjut produksi

1. ~~Hasil review kurikulum dari user~~ — **SELESAI (2026-09-07).** User sudah mereview dan menambahkan: GTM/LTM/co-location/zone, REST vs gRPC vs GraphQL, RabbitMQ (dikontraskan di Sesi 26), dan mengonfirmasi usul OCP/container. Hasilnya sudah masuk ke `00 - KURIKULUM SYSTEM UNDER PRESSURE.md` (28 sesi). Tidak perlu ditanyakan lagi kecuali user membuka topik baru.
2. ~~Apakah usul tambah 2 sesi (OCP/VM) diterima?~~ — **SELESAI**, diterima dan diperluas jadi 3 sesi baru di Level 1 (lihat bagian 3).
3. Prioritas berikutnya: lanjut Sesi 2, atau bangun ulang Sesi 16 (dulu 13) dulu supaya konsisten dengan identitas visual final? **Atau** mulai tulis dokumen/beat sheet/grafis untuk salah satu dari 4 sesi baru (7, 14, 15, 23)? — ini yang masih perlu ditanyakan.
4. Apakah key ElevenLabs sudah mau diberikan (kalau rekaman sudah mau dimulai)?

---

## 9. Catatan gaya komunikasi dengan user

- User selalu berbahasa Indonesia, dan mengharapkan respons dalam Bahasa Indonesia natural (bukan formal kaku).
- User memberi kritik langsung dan spesifik ("masih sama", "apa animasinya, titik bergerak yang menggambarkan koneksi kah?") — dia menguji pemahaman, bukan basa-basi. Jawab pertanyaan itu presisi, baru lanjut kerjakan perbaikan.
- User menghargai transparansi soal bug yang ditemukan sendiri, bukan diklaim "sudah sempurna". Pola yang berhasil di sesi ini: tunjukkan apa yang salah, buktikan dengan cara terukur (pixel-diff, angka dari model), baru klaim beres.
- Semua file kerja disimpan ke folder `D:\SYSTEM UNDER PRESSURE\` di komputer user (bukan hanya dikirim di chat) — pola: `Artifact` publish (untuk versi bisa-dibagikan) → `SendUserFile` → `device_commit_files` ke folder yang sama.
