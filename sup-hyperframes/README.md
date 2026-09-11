# SYSTEM UNDER PRESSURE — HyperFrames Edition

Kurikulum sistem terdistribusi 34 sesi, dikonversi ke HyperFrames format.

## Render command (WAJIB pakai flag ini)

```bash
cd sesi-XX
npx hyperframes render --output "../renders/sesi-XX.mp4" --fps 30 --experimental-fast-capture=false
```

> `--experimental-fast-capture=false` wajib — drawElement mode gagal verify di mesin ini (PSNR 24dB < 32dB threshold). Screenshot mode stabil dan menghasilkan output identik.

## Lint sebelum render

```bash
npx hyperframes lint        # 0 errors wajib sebelum render
npx hyperframes snapshot    # visual check per beat
```

## Struktur per sesi

```
sesi-XX/
  index.html                  ← parent composition + dot indicator
  compositions/
    b0-hook.html              ← tiap beat = sub-composition terpisah
    b1-*.html
    ...
  ../renders/sesi-XX.mp4
  ../snapshots/sesi-XX/
```

## Selesai

| Sesi | Status | Durasi | File |
|------|--------|--------|------|
| 09   | ✅ Rendered | 160s | renders/sesi-09.mp4 |
