# SYSTEM UNDER PRESSURE — Pipeline Content Creation

> Dokumen living. Update setiap ada progres, temuan, atau keputusan baru.
> Last updated: 2026-09-23 (rev 5) — rekonsiliasi kontradiksi lintas dokumen + matriks bahasa (teks layar EN wajib, VO ID atau EN).

---

## STATUS VIDEO (update 2026-10-05)

Video final ada di `sup-hyperframes/renders/APPROVED/`. Detail di `sup-hyperframes/renders/STATUS.md`.

| Sesi | ID | EN |
|---|---|---|
| 01 | **APPROVED 2026-10-05** (`APPROVED/sesi-01-id.mp4`, 143.2s) | **APPROVED 2026-10-06** (`APPROVED/sesi-01-en.mp4`, 104.9s) |
| 09 | **APPROVED 2026-10-11** (`APPROVED/sesi-09-id.mp4`, 152.8s) | **APPROVED 2026-10-11** (`APPROVED/sesi-09-en.mp4`, 124.8s) |
| 02 | **APPROVED 2026-10-06** (`APPROVED/sesi-02-id.mp4`, 163.1s) | **APPROVED 2026-10-06** (`APPROVED/sesi-02-en.mp4`, 125.9s) |
| 03 | **APPROVED 2026-10-06** (`APPROVED/sesi-03-id.mp4`, 174.5s) | **APPROVED 2026-10-06** (`APPROVED/sesi-03-en.mp4`, 136.3s) |
| 04 | **APPROVED 2026-10-06** (`APPROVED/sesi-04-id.mp4`, 161.0s) | **APPROVED 2026-10-06** (`APPROVED/sesi-04-en.mp4`, 133.2s) |
| 05 | **APPROVED 2026-10-07** (`APPROVED/sesi-05-id.mp4`, 144.2s) | **APPROVED 2026-10-07** (`APPROVED/sesi-05-en.mp4`, 116.0s) |
| 06 | **APPROVED 2026-10-07** (`APPROVED/sesi-06-id.mp4`, 153.8s) | **APPROVED 2026-10-07** (`APPROVED/sesi-06-en.mp4`, 124.9s) |
| 07 | **APPROVED 2026-10-11** (`APPROVED/sesi-07-id.mp4`, 165.4s) | **APPROVED 2026-10-11** (`APPROVED/sesi-07-en.mp4`, 123.5s) |
| 08 | **APPROVED 2026-10-11** (`APPROVED/sesi-08-id.mp4`, 147.7s) | **APPROVED 2026-10-11** (`APPROVED/sesi-08-en.mp4`, 111.2s) |
| 10-38 | belum | belum |

Keputusan 2026-10-05: VO-ID pakai Sonna Labs (ElevenLabs Multilingual v2, Putra), naskah bahasa gaul, singkatan dibaca ala English (ti-si-pi). VO-EN tetap Mimo. Visual ID dan EN boleh beda timing (sinkron per kata ke VO masing-masing). Nama karakter dan mata uang ala Amerika (Mike, $).

---

## 🎯 TUJUAN PIPELINE

Menghasilkan konten edukasi sistem terdistribusi (34 sesi) yang **profesional dan scalable**:
- Video 9:16 (TikTok / YouTube Shorts), 1080×1920, 30fps, 140–170 detik
- Satu visual master (teks layar English) → dua track VO: Indonesia & English
- Voiceover natural + BGM + Caption (caption ikut bahasa VO)
- Render otomatis via HyperFrames
- Output per sesi: `sesi-XX-id.mp4` dan `sesi-XX-en.mp4`

---

## ✅ DONE

### Kurikulum & Konten
- [x] Master curriculum `00 - KURIKULUM SYSTEM UNDER PRESSURE.md` — 34 sesi / 5 level
- [x] Visual guidelines `00 - PEDOMAN VISUAL SCREEN.md` — strict screen text budget
- [x] ~~Icon catalog `00 - ICON CATALOG.html` — 11 native Path2D icons~~ **LEGACY** — digantikan `ICON-CATALOG-V2.html` (57 SVG berwarna). Hanya untuk membaca grafis Canvas 2D lama.
- [x] Handover doc `0 - HANDOVER UNTUK AI BERIKUTNYA.md` — status tracker lengkap
- [x] Deep-dive markdown + beat sheet + HTML short untuk **Sesi 01–31** (native Canvas 2D)
- [x] Sesi 32–34 (Level 4) — selesai
- [x] Renumber dan sinkronisasi folder (25 folder → 34 sesi)

### HyperFrames POC (Sesi 09)
- [x] Install HyperFrames CLI v0.8.35
- [x] Buat project `sup-hyperframes/` dengan `hyperframes.json`
- [x] Convert Sesi 09 ke format HyperFrames:
  - `sesi-09/index.html` — parent composition + GSAP timeline + `__timelines` registry
  - `sesi-09/compositions/b0–b6.html` — 7 sub-compositions dalam `<template>`
- [x] Lint: **0 errors**, 2 warnings (non-blocking)
- [x] Snapshot: 5 frame PNG + contact-sheet.jpg
- [x] Render MP4 v1: `renders/sesi-09.mp4` — 160s, 30fps, 3.1MB ✅
- [x] Fix render: `--experimental-fast-capture=false` wajib (drawElement gagal PSNR < 32dB)
- [x] Render MP4 v2: layout dioptimalkan (font lebih besar, space-evenly, card lebih lebar)

### Temuan Teknis HyperFrames
- [x] Catat di TEMUAN section bawah

### Sesi 09 HyperFrames v5 — Complete ✅
- [x] Rebuild compositions dengan icon SVG berwarna + teks EN
- [x] Fix bug icon SVG "couldn't find file" (CDN error string)
- [x] Snapshot bersih v5 (5 frame + contact sheet)
- [x] Render MP4 v5: 160s, 30fps, 1080×1920, **1.9MB**
- [x] Generate VO 7 beat via Mimo v2.5-TTS → `vo/*.wav`
- [x] Mux VO → `renders/sesi-09-v5-vo.mp4` (160s, 3.3MB, h264+aac)

### Voiceover Engine — Mimo v2.5-TTS ✅
- [x] API ditemukan & terkonfirmasi (endpoint `chat/completions`, header `api-key`, OpenAI-compatible)
- [x] Generate 7 narasi Bahasa Indonesia sukses
- [x] Style control (role user) + text (role assistant) jalan
- [x] Mux ke video dengan timestamp presisi per beat

### Visual Guidelines & Icon Catalog (rev 2026-09-12)
- [x] `ICON-CATALOG-V2.html` — 57 SVG berwarna, 7 kategori, Apache 2.0 (homarr-labs)
- [x] Icon tersimpan di `_icons/homarr/*.svg` — 57 file siap pakai
- [x] CDN endpoint: `cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/<name>.svg`
- [x] `00 - PEDOMAN VISUAL SCREEN.md` diupdate ke v3 (2026-09-23):
  - Teks di layar / gambar / peraga → Bahasa Inggris (wajib, tanpa pengecualian)
  - VO → Bahasa Indonesia ATAU English, dipilih per render; caption & metadata ikut bahasa VO
  - Beat sheet wajib 3 baris narasi: SCREEN TEXT (EN) + VO-ID + VO-EN
  - Icon Path2D digantikan inline SVG berwarna dari catalog
  - Mapping 29 komponen SUP → icon slug
  - Layout: `space-evenly`, punchline 72–80px, metrik 120–140px
  - Checklist 9 poin sebelum render

---

## 🔄 IN PROGRESS

### Sesi 09 v5 — Complete (Render + VO)
> Sesi 09 HyperFrames **selesai end-to-end** (render + voiceover). Quality gate berikutnya: BGM, caption, transisi.

- [x] Rebuild `sesi-09/compositions/b0–b6.html` dengan icon SVG + teks EN
- [x] Fix bug icon SVG "couldn't find file" (CDN error string bukan SVG valid)
- [x] Snapshot v5 bersih (5 frame + contact sheet) — semua icon muncul ✅
- [x] Render MP4 v5: `renders/sesi-09-v5.mp4` — 160s, 30fps, **1.9MB** ✅
- [x] Generate VO 7 beat via Mimo v2.5-TTS → `sup-hyperframes/vo/*.wav`
- [x] Mux VO ke video: `renders/sesi-09-v5-vo.mp4` — **160s, 3.3MB, h264 + aac** ✅
- [ ] Tambah BGM (duck di bawah VO)
- [ ] Tambah caption SRT (+ karaoke highlight)
- [ ] Tambah transisi antar beat (sekarang hard cut)

### Timestamp VO (sudah disetel presisi)
| Beat | Offset | Durasi | Alur |
|-----|--------|--------|------|
| b0 Hook | 0:00 | 17.4s | Hook, 2 server |
| b1 Masalah | 0:22 | 17.1s | VIP + Load Balancer |
| b2 Round Robin | 0:44 | 14.7s | Algoritma 1 |
| b3 Least Conn | 1:06 | 10.1s | Algoritma 2 |
| b4 Weighted/IP Hash | 1:28 | 14.6s | Algoritma 3 |
| b5 Health Check | 1:50 | 21.4s | Health + Drain |
| b6 CTA | 2:12 | 17.1s | Ringkasan + next session |

---

## 📋 TODO

### Pipeline: Voiceover
- [x] **Engine terpilih: Mimo v2.5-TTS** (gratis, OpenAI-compatible, natural, support style control) ✅
- [x] Daftar + ambil API key di `mimo.mi.com` (FREE) — tersimpan `mimo-api-key.txt`
- [x] Test generate VO Sesi 09 Beat 0 (intro) — **berhasil, natural**
- [x] Script generate VO per-beat dari beat sheet narasi — **berhasil 7 beat**
- [x] Mix VO ke video HyperFrames — **`sesi-09-v5-vo.mp4` (160s)**
- [ ] Evaluasi apakah perlu `voiceclone` (rekam suara sendiri sebagai referensi)

### Pipeline: Background Music
- [ ] Generate 1 track ambient/lo-fi techno via Suno AI atau HyperFrames `/generate-music`
- [ ] Mix BGM di bawah voiceover (duck -18dB saat VO aktif)
- [ ] Pastikan royalty-free / tidak ada copyright claim

### Pipeline: Caption / Subtitle
- [ ] Generate SRT dari VO transcript
- [ ] Inject caption ke video via HyperFrames `/embedded-captions`
- [ ] Style: bottom-third, transparent bg, highlight kata aktif (karaoke style)

### Pipeline: Transisi Antar Beat
- [ ] Tambah fade/slide/wipe antar beat (sekarang hard cut)
- [ ] Gunakan HyperFrames `/hyperframes-animation` shader transitions
- [ ] Test di Sesi 09 dulu, baru template ke sesi lain

### Pipeline: Icon Catalog (REVISI)
- [x] ~~Ganti Path2D custom icon dengan SVG berwarna open source~~ **SELESAI**
- [x] ~~Buat `ICON-CATALOG-V2.html`~~ **SELESAI — 57 icon, 7 kategori**
- [x] ~~Update pedoman visual~~ **SELESAI — lihat DONE section**

### Pipeline: Visual Guidelines (REVISI)
- [x] ~~Teks di visual: Bahasa Inggris~~ **SELESAI — pedoman v3**
- [x] ~~Update `00 - PEDOMAN VISUAL SCREEN.md`~~ **SELESAI — v3, 2026-09-23**
- [x] ~~Rebuild Sesi 09 sebagai proof of concept~~ **SELESAI (v5)**
- [ ] **Audit teks layar Sesi 01–34:** beat sheet lama masih memuat label layar berbahasa Indonesia (`2 SERVER · Satu Domain → Dua Mesin`, `Adil di Kertas, Berbahaya di Nyata`). Terjemahkan ke English saat tiap sesi dikonversi ke HyperFrames — jangan render label Indonesia.
- [ ] **Tambah track VO-EN:** generate narasi English per beat, simpan `vo-en/*.wav` di samping `vo/*.wav` (ID). Satu render visual, dua mux audio.
### Pipeline: Konversi Sesi Lain ke HyperFrames
- [ ] Convert Sesi 01–08 (sudah ada MP4 versi Canvas lama — pertimbangkan re-render atau skip)
- [ ] Convert Sesi 10–34 ke format HyperFrames secara batch
- [ ] Buat template generator script agar per-sesi tidak manual dari nol

### Pipeline: Thumbnail
- [ ] Ambil frame terbaik per sesi (bukan frame-00 yang sering blank)
- [ ] Tambah overlay teks judul sesi untuk thumbnail
- [ ] Output: PNG 1080×1920 per sesi

### Pipeline: Upload Automation
- [ ] Script upload ke TikTok / YouTube Shorts via API atau scheduling tool
- [ ] Metadata: judul, deskripsi, hashtag per sesi (dari beat sheet)
- [ ] Jadwal posting (1 sesi / hari atau 2 sesi / hari)

### Quality Gate (sebelum scale ke 34 sesi)
- [ ] Sesi 09 end-to-end selesai: render + VO + BGM + caption + thumbnail ✅ → baru lanjut
- [ ] Review oleh WTF Dude sebelum batch convert

---

## 🔍 TEMUAN

### HyperFrames CLI (v0.8.35)

| # | Temuan | Status |
|---|--------|--------|
| 1 | `npx hyperframes init --example blank` gagal di Windows dengan `EISDIR` — symlink junction NTFS bermasalah. **Workaround:** buat `hyperframes.json` + `index.html` manual. | ✅ Solved |
| 2 | `--experimental-fast-capture` (default ON) gagal verify frame di mesin ini — PSNR 24dB < threshold 32dB. Engine auto-fallback ke screenshot mode. **Wajib tambahkan `--experimental-fast-capture=false`** ke semua render command. | ✅ Solved |
| 3 | Sub-composition butuh dibungkus `<template data-composition-id="...">` bukan bare `<div>` — tanpa ini lint error `missing_or_empty_sub_composition`. | ✅ Solved |
| 4 | Setiap `data-composition-src` host element butuh `data-composition-id` sendiri — lint error `host_missing_composition_id`. | ✅ Solved |
| 5 | `window.__timelines[compositionId] = tl` wajib ada di setiap file yang punya GSAP timeline — tanpa ini engine tidak temukan timeline untuk seek. | ✅ Solved |
| 6 | `gsap.from({opacity:0})` + inline `style="opacity:0"` = noop (animates 0→0). Hapus inline opacity, biarkan GSAP yang handle initial state. | ✅ Solved |
| 7 | Render 160s @ 30fps (screenshot mode) butuh ~10–15 menit di mesin lokal. Normal. | 📝 Info |
| 8 | "Continuing render despite lint issues" bukan fatal — hanya warning, render tetap jalan selama bukan pre-flight error. | 📝 Info |

### Layout / Visual

| # | Temuan | Status |
|---|--------|--------|
| 1 | v1 terlalu banyak space kosong — elemen numpuk di tengah atas, bawah kosong. Fix: `justify-content:space-evenly` + font/card lebih besar (76px punchline, 980px card, 140px metric). | 🔄 v2 rendering |
| 2 | CSS design tokens (`.punchline`, `.card`, `.flow-node`, dll) harus ada di `sesi-XX/index.html` karena sub-compositions inherit CSS dari parent via template mounting. | ✅ Confirmed |

### Voiceover Mimo v2.5-TTS
| # | Temuan | Status |
|---|--------|--------|
| 1 | **Endpoint benar:** `POST https://api.xiaomimimo.com/v1/chat/completions` (bukan `/audio/speech`). Header: `api-key: <KEY>`. | ✅ Solved |
| 2 | **Format:** OpenAI-compatible. Model `mimo-v2.5-tts`. Text SAKTI di `role: assistant` `content`; style control di `role: user` `content`. Audio balik base64 di `choices[0].message.audio.data`, `format: wav`. | ✅ Solved |
| 3 | **Live check:** berhasil generate 7 beat (8.3s–26.9s per beat). Gratis untuk saat ini. | ✅ Solved |
| 4 | Beat sheet default 7 narasi, tapi window beat bisa berubah → **pastikan durasi VO < durasi beat window**, kalau lebih pakai narasi ringkas + style "lebih cepat". | 📝 Info |

### ffmpeg Mux VO
| # | Temuan | Status |
|---|--------|--------|
| 1 | `-map 0:v?` salah saat video jadi input terakhir — gunakan `-map 7:v:0` (index video). Penting: hitung indeks input dengan benar. | ✅ Solved |
| 2 | `apad` + `-shortest` bareng — video kecepotong durasi audio. Fix: `apad=whole_dur=160` **di dalam filter_complex**, tanpa `-shortest`. | ✅ Solved |
| 3 | Audio mono 24kHz sample rate — output dipaksa aac 192k mono. | 📝 Info |
| 4 | **Amix normalize=false** wajib — tanpa ini volume 7 track di-attenuate 1/7. | ✅ Solved |

### Icon SVG Error (CDN)
| # | Temuan | Status |
|---|--------|--------|
| 1 | Beberapa file `_icons/homarr/*.svg` berisi string error ``"Couldn't find the requested file"`` dari CDN (bukan SVG valid) — disk bilang 200, isi salah. Deteksi: `grep "Couldn't find"`. | ✅ Solved (fallback SVG) |
| 2 | Sebagian slug homarr-labs tidak ada (`load-balancer`, `ubuntu`, dll) — ganti fallback SVG custom geometric yang berwarna. | ✅ Solved |
| 3 | **Lesson:** selalu grep broken-string setelah download icon SVG dari CDN, jangan asumsi 200-clean. | 🔴 Important |

### Render Command Standar
```bash
cd "D:/SYSTEM-UNDER-PRESSURE/sup-hyperframes/sesi-XX"
npx hyperframes render --output "../renders/sesi-XX.mp4" --fps 30 --experimental-fast-capture=false
```

---

## 📌 KEPUTUSAN

| Tanggal | Keputusan |
|---------|-----------|
| 2026-09-11 | Kurikulum diexpand ke 34 sesi / 5 level. Level 3: Sesi 22–31, Level 4: Sesi 32–34. |
| 2026-09-11 | Native Canvas 2D + anime.js tetap dipakai untuk Sesi 01–34 versi lama. |
| 2026-09-12 | HyperFrames dipilih sebagai engine baru untuk pipeline profesional (seekable GSAP, built-in render, lint, Studio). |
| 2026-09-12 | Prioritas pipeline: Voiceover → BGM → Caption → Transisi → Upload automation. |
| 2026-09-12 | Quality gate: Sesi 09 harus selesai end-to-end (VO+BGM+caption) sebelum batch convert 34 sesi. |
| 2026-09-12 | Icon catalog: ganti Path2D dengan SVG berwarna open source (homarr-labs, Apache 2.0). |
| 2026-09-12 | ~~Bahasa: teks di layar → English, narasi VO → Bahasa Indonesia saja.~~ **DIGANTI 2026-09-23 (lihat baris di bawah).** |
| **2026-09-23** | **Matriks bahasa final: SEMUA teks di layar/gambar/peraga → English wajib. VO → Indonesia ATAU English (dipilih per render, satu visual master untuk dua track audio). Caption & metadata upload ikut bahasa VO. Dokumen + beat sheet tetap Indonesia.** |
| 2026-09-23 | Icon catalog lama (Path2D, 11 icon) berstatus legacy. Semua build baru pakai ICON-CATALOG-V2 (57 SVG). |
| 2026-09-23 | Safe zone kanonik: X 60–960, Y 200–1480 (atas 200 / bawah 440 / kanan 160). Angka lama 130/330/165 dibuang. |
| 2026-09-23 | Palet neon versi pertama (#070B10, #7FF4D2, #FFB454, #FF5D5D) dimatikan. Palet tunggal = pedoman visual §6. |
| 2026-09-23 | Durasi target 140–170 detik, 30 fps, 6–8 beat (7 standar). Hard cap di bawah 3:00. |
| 2026-09-23 | Penomoran kurikulum disinkronkan dengan folder di disk: Sesi 25 = cascading failure, Sesi 26 = retry storm (dua sesi terpisah), Sesi 30 = observability, Sesi 33 = Elasticsearch. Duplikat sesi Elasticsearch di kurikulum dihapus. |
| 2026-09-12 | Voiceover engine: Mimo v2.5-TTS (gratis, OpenAI-compatible). API key tersimpan di `mimo-api-key.txt`. |
| 2026-09-12 | **Quality gate HALF met:** Sesi 09 selesai render MP4 + VO (via Mimo). Belum BGM + caption. Lanjut BGM → caption → thumbnail sebelum batch convert. |
