# SYSTEM UNDER PRESSURE — HyperFrames Edition

Kurikulum sistem terdistribusi 34 sesi, dikonversi ke HyperFrames.

## Aturan yang mengikat

`../Claude outputs/00 - PEDOMAN VISUAL SCREEN.md` adalah sumber tunggal untuk bahasa, palet, safe zone, durasi, dan animasi. Kalau README ini bentrok dengan pedoman itu, pedoman yang menang.

Tiga hal yang paling sering dilanggar:

1. **Semua teks di layar English.** Nol kata Indonesia di canvas. Beat sheet lama masih memuat label Indonesia — terjemahkan saat konversi.
2. **Palet hanya dari pedoman §6.** Background `#090D12`, panel `#0F1720`. Zero bright fills.
3. **Safe zone X 60–960, Y 200–1480.**

## Bahasa: satu visual, dua track audio

Visual master tidak punya varian bahasa. Yang bervariasi hanya audio + caption:

```
sesi-XX/                    ← satu build visual (teks English)
vo/*.wav                    ← VO Bahasa Indonesia
vo-en/*.wav                 ← VO Bahasa Inggris
renders/sesi-XX-id.mp4      ← visual + VO-ID + caption ID
renders/sesi-XX-en.mp4      ← visual + VO-EN + caption EN
```

## Struktur per sesi

```
sesi-XX/
  index.html                  ← parent composition + CSS token + dot indicator
  compositions/
    b0-hook.html              ← tiap beat = sub-composition dalam <template>
    b1-*.html
    ...
```

## Perintah

```bash
cd sesi-XX
npx hyperframes lint          # 0 errors wajib sebelum render
npx hyperframes snapshot      # cek visual per beat
npx hyperframes render --output "../renders/sesi-XX.mp4" --fps 30 --experimental-fast-capture=false
```

`--experimental-fast-capture=false` **wajib** — mode drawElement gagal verify di mesin ini (PSNR 24dB < threshold 32dB). Mode screenshot stabil, output identik. Render 160s @30fps butuh ~10–15 menit.

## Jebakan yang sudah terbukti

| # | Jebakan | Solusi |
|---|---|---|
| 1 | `hyperframes init --example blank` gagal `EISDIR` di Windows (symlink junction NTFS) | Buat `hyperframes.json` + `index.html` manual |
| 2 | Sub-composition dalam bare `<div>` → lint error `missing_or_empty_sub_composition` | Bungkus `<template data-composition-id="...">` |
| 3 | Host `data-composition-src` tanpa id → `host_missing_composition_id` | Tiap host butuh `data-composition-id` sendiri |
| 4 | Engine tidak bisa seek timeline | `window.__timelines[compositionId] = tl` di setiap file yang punya GSAP timeline |
| 5 | `gsap.from({opacity:0})` + inline `style="opacity:0"` = noop (0→0) | Hapus inline opacity, biarkan GSAP set initial state |
| 6 | CSS token tidak terbaca di sub-composition | Taruh semua token di `sesi-XX/index.html` — sub-composition inherit via template mounting |
| 7 | Icon SVG hilang di render | CDN pernah balas 200 berisi string `Couldn't find the requested file`. Grep setiap file SVG setelah unduh |
| 8 | "Continuing render despite lint issues" | Warning, bukan fatal. Render tetap jalan selama bukan pre-flight error |

## Mux VO (ffmpeg)

- Hitung index input dengan benar — `-map 0:v?` salah saat video jadi input terakhir; pakai `-map <n>:v:0`.
- `apad=whole_dur=<durasi>` di dalam `filter_complex`, **tanpa** `-shortest` — kalau tidak, video kepotong sepanjang audio.
- `amix` wajib `normalize=false`, kalau tidak volume 7 track diatenuasi 1/7.
- Audio VO mono 24kHz → output aac 192k mono.

## Status

| Sesi | Visual | VO-ID | VO-EN | BGM | Caption |
|---|---|---|---|---|---|
| 09 | ✅ v5 rendered (160s, 1.9MB) | ✅ 7 beat (Mimo v2.5-TTS) | ⬜ | ⬜ | ⬜ |
| 01–08, 10–34 | ⬜ belum dikonversi | ⬜ | ⬜ | ⬜ | ⬜ |

Quality gate: Sesi 09 harus lengkap (visual + VO + BGM + caption + thumbnail) sebelum batch convert 33 sesi lain.
