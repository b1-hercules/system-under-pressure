# SYSTEM UNDER PRESSURE — Pipeline Content Creation

> Dokumen living. Update setiap ada progres, temuan, atau keputusan baru.
> Last updated: 2026-09-12 (rev 3)

---

## 🎯 TUJUAN PIPELINE

Menghasilkan konten edukasi sistem terdistribusi (34 sesi) yang **profesional dan scalable**:
- Video 9:16 (TikTok / YouTube Shorts)
- Voiceover natural + BGM + Caption
- Render otomatis via HyperFrames
- Output siap upload per sesi

---

## ✅ DONE

### Kurikulum & Konten
- [x] Master curriculum `00 - KURIKULUM SYSTEM UNDER PRESSURE.md` — 34 sesi / 5 level
- [x] Visual guidelines `00 - PEDOMAN VISUAL SCREEN.md` — strict screen text budget
- [x] Icon catalog `00 - ICON CATALOG.html` — 11 native Path2D icons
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

### Visual Guidelines & Icon Catalog (rev 2026-09-12)
- [x] `ICON-CATALOG-V2.html` — 57 SVG berwarna, 7 kategori, Apache 2.0 (homarr-labs)
- [x] Icon tersimpan di `_icons/homarr/*.svg` — 57 file siap pakai
- [x] CDN endpoint: `cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/<name>.svg`
- [x] `00 - PEDOMAN VISUAL SCREEN.md` diupdate ke v2:
  - Teks di layar → Bahasa Inggris (wajib)
  - VO / narasi → Bahasa Indonesia + pertahankan istilah teknis EN
  - Icon Path2D digantikan inline SVG berwarna dari catalog
  - Mapping 29 komponen SUP → icon slug
  - Layout: `space-evenly`, punchline 72–80px, metrik 120–140px
  - Checklist 9 poin sebelum render

---

## 🔄 IN PROGRESS

### Sesi 09 v3 — Rebuild dengan Icon SVG + Teks EN
- [x] Baca beat sheet Sesi 09 untuk mapping konten → icon
- [x] Rebuild `sesi-09/compositions/b0–b6.html` dengan:
  - Semua teks → Bahasa Inggris
  - Icon SVG berwarna (nginx, haproxy, server, redis, postgresql, kafka, prometheus, grafana)
  - Layout `space-evenly`, punchline 72–76px, metrik 120–140px
- [x] Lint: **0 errors**, 2 warnings (non-blocking) ✅
- [x] Snapshot v3: 5 frame PNG + contact-sheet.jpg ✅
- [ ] Render v3 MP4 — background (proc_3c8ac5bd5b6d)

---

## 📋 TODO

### Pipeline: Voiceover
- [ ] **Engine terpilih: Mimo v2.5-TTS** (gratis, OpenAI-compatible, natural, support style control)
  - Model: `mimo-v2.5-tts` (built-in voices) atau `mimo-v2.5-tts-voicedesign` (custom prompt)
  - Rekomendasi voice design prompt: *"Young male Indonesian educator, confident and clear, moderate pace, warm tone"*
  - API: `https://api.xiaomimimo.com/v1` — sama persis format OpenAI
  - Output: WAV/MP3, streaming support 24kHz PCM16
- [ ] Daftar + ambil API key di `mimo.mi.com` (saat ini FREE)
- [ ] Test generate VO Sesi 09 Beat 0 (intro) — evaluasi naturalness
- [ ] Tulis script generate VO per-beat dari beat sheet narasi
- [ ] Mix VO ke dalam HyperFrames composition (`/hyperframes-audio`)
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
- [x] ~~Teks di visual: Bahasa Inggris~~ **SELESAI — tercantum di pedoman v2**
- [x] ~~Narasi VO: Bahasa Indonesia + istilah teknis EN~~ **SELESAI**
- [x] ~~Update `00 - PEDOMAN VISUAL SCREEN.md`~~ **SELESAI**
- [ ] Rebuild Sesi 09 sebagai proof of concept (→ IN PROGRESS di atas)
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
| 2026-09-12 | Bahasa: teks di layar → English, narasi VO → Bahasa Indonesia + istilah teknis tetap EN. |
| 2026-09-12 | Voiceover engine: Mimo v2.5-TTS (gratis, OpenAI-compatible). API key tersimpan di `mimo-api-key.txt`. |
