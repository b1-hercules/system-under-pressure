# STYLE BRIEF — Sesi 09 "Load Balancer & HAProxy"

> Bang Motion: style lahir dari TEMA, bukan starter. Ditulis & disetujui sebelum kode.

## Tema & premis cerita
Sesi 09 = "Kalau ada dua server, siapa yang menentukan?" (Load Balancer & HAProxy).
Bukan sekadar menjelaskan LB — ini cerita: **satu API diburu banyak request, dua server harus dikoordinasi oleh petugas pintu (Load Balancer)**.

## Rasa / mood
"Ops console dini hari" — dark ops dashboard, fokus, presisi, sedikit tension yang hilang saat solusi tiba.
Tema ops/monitoring **memang** gelap (dibenarkan, bukan default malas): ini identitas branding SYSTEM-UNDER-PRESSURE.

## Palet (dari brand SUP — FIXED, tidak diubah)
- Void `#090D12`, Panel `#0F1720`
- Mint `#6EB8A6` (solusi/sehat) · Amber `#D4B78A` (pilihan/petugas) · Slate `#7993A8` (netral) · Rose `#C97373` (masalah/bahaya)
- Teks `#E6EDF3`, Dim `#8B949E`
- **Bright color STRICTLY** untuk teks typography bold + key/rim light pada subjek. Lingkungan selalu gelap.

## Font
- Display: **JetBrains Mono 700/800** (tech, ops identity — cocok tema). Sentence case, bukan ALL-CAPS.
- Body/label: JetBrains Mono 400.

## Permukaan latar (≥2 lapis, TIDAK flat, tapi tetap gelap — dari tema ops)
1. **Breathing grid** — grid `rgba(121,147,168,0.04)` berdenyut skala pelan (18s loop) = "rasa terminal hidup"
2. **Glow horizon mint** — radial glow di dasar (dekat bottom) aksen mint `6EB8A6` ~15%, berdenyut pelan
3. **Rising dust / data particles** — ~14 tetes data kecil warna slate naik pelan, seeded deterministik
Latar berganti nuansa per beat (tint) tapi tetap satu dunia.

## Bahasa gerak latar (BIKIN BERGERAK TIAP DETIK)
- Camera **bernapas**: drift-zoom pelan ±1.5% sepanjang durasi (bukan sentak)
- Breathing grid + glow + rising particles — selalu ada yang bergerak
- Posisi/grafik keyframe dari `t` (deterministik, seeded sekali di load)

## Benang merah visual (THROUGH-LINE yang bertahan tiap beat)
**Hero = dua server ikon** (ikon server mint) yang persisten dari Beat 0 sampai Beat 6:
- Beat 0: dua server muncul "siapa yang memilih?"
- Beat 1-5: dua server itu "monitor" di dunia, tetap terlihat, gerak halus
- Beat 6: dua server jadi HEALTHY, ringkas
Ini objek yang DIBIawa penonton — ikon server konsisten, warna, posisi.

## Tanda tangan gerak (motion signature, gerak OBJEK bukan latar)
- Masuk: naik pelan-tegas 0.8s `power4.out` (asimetris)
- Keluar: cepat 0.4s `power2.in` ke atas + blur
- Satu kata sorotan per kalimat (pill amber).
- Icon tile: rounded-square, naik `back.out(1.9)` stagger 0.15.

## Satu shot = satu pernyataan
- Punchline ≤ 5 kata besar + satu label dunia kecil. Bukan paragraf.
- Angka raksasa jadi statement (2 SERVER, 47/12, 1 IP, 1000x, 0).

## Transisi antar beat (ELEMENT CHOREOGRAPHY, bukan section-fade)
- Elemen lama keluar ke atas dengan blur SAMBIL elemen baru naik (overlap).
- Push-through halus: dunia naik 1.05x di peralihan, beat baru lahir 1.08 → settle 1 dalam 0.8s.
- Kamera tetap bernapas di antara.

## Sudut pandang
Variasi: close (beat 0 hook), diagram flow (beat 1), deretan request (beat 2), perbandingan (beat 3), kartu warning (beat 4), drain timeline (beat 5), ringkasan (beat 6). Tidak ada 3 adegan dari sudut sama.

## Special moment (jatah 1-2) 
Satu: di Beat 5 metric raksasa "0" muncul dengan glow + pulse — momen puncak "zero downtime".

## Menghindari
- Tidak ada paragraf teks di layar (hanya punchline + label).
- Tidak ada section di-fade: dunia/elemen bergerak.
- Tidak flat satu warna: selalu bernapas + glow + particles.
- Tidak ALL-CAPS berantakan: sentence case, satu sorotan.

## Durasi & rasio
- 9:16, 1080×1920, 180s (3:00) — diperpanjang dari 160s agar narasi Chloe (yang natural/lambat) muat. Beat window ikut durasi VO.

## VO
- Chrys... Chloe voice, Bahasa Indonesia natural, director-mode style (karakter+scene+guidance).
- Video dibangun dulu (durasi baca), VO dilihatkan belakangan. Durasi akhir beat = durasi paragraf VO.