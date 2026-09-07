# SESI 08 — Membesarkan atau Memperbanyak
## Beat Sheet: naskah narasi + isyarat grafis · format vertikal 9:16

**Durasi:** 2 menit 35 detik · **Naskah:** 362 kata · **Kecepatan:** ±145 kata/menit  
**Grafis:** `SESI 08 - SHORT 9-16 (Membesarkan atau Memperbanyak).html`  
**Pendalaman:** `SESI 08 - Membesarkan atau Memperbanyak.md`

---

## Pembagian Tugas

- **Di Video:** Skenario loket raksasa vs banyak loket, batas fisik silikon, kurva biaya eksponensial vs linear, single point of failure, cliffhanger pintu pembagi.
- **Di Dokumen:** NUMA bus bandwidth, memory channel bottlenecks, stateless architecture prerequisites, analisis kurva hockey stick performance tester.

> **Aturan Layar TikTok:** Maksimal 3–4 kata judul per beat. Teks layar hanya berupa punchline, angka metrik raksasa, dan ikon vektor native (`ICONS.server`, `ICONS.cpu`, `ICONS.warning`). Detail cerita 100% dipikul voiceover.

---

## BEAT 1 — Beli Mesin Lebih Besar
*21 detik · 48 kata*

**LAYAR** `BELI MESIN LEBIH BESAR` · 1 kotak server tumbuh membesar · **32 CORE · 64 GB**

> Saat aplikasi mulai terasa lambat karena kebanjiran pengguna, refleks pertama hampir semua orang sama: beli server yang lebih besar.
>
> Gandakan prosesornya. Tambah memorinya dua kali lipat.
>
> Ini namanya vertical scaling, atau scale up. Cara paling mudah karena aplikasi kita tidak perlu diubah sama sekali.

---

## BEAT 2 — Tembok Fisik Silikon
*24 detik · 56 kata*

**LAYAR** `TEMBOK FISIK SILIKON` · server membara merah, batas mentok · **MAX: 128 CORE**

> Tapi trik ini punya batas keras. Kamu tidak bisa terus-menerus membesarkan satu mesin fisik.
>
> Di batas atas, hukum termal dan fisika silikon menghadang. Kamu tidak bisa membeli satu prosesor berkecepatan 50 gigahertz.
>
> Ada titik di mana server terbesar yang bisa kamu beli di dunia tetap tidak cukup kuat menampung trafikmu.

---

## BEAT 3 — Kurva Biaya Eksponensial
*25 detik · 58 kata*

**LAYAR** `BIAYA NAIK EKSPONENSIAL` · grafik harga melonjak tajam · **12× LIPAT BIAYA**

> Masalah kedua adalah harga.
>
> Mesin dengan spesifikasi dua kali lipat harganya bukan dua kali lipat. Di kelas monster, harganya bisa melonjak sepuluh sampai dua puluh kali lipat karena arsitektur motherboard multi-socket yang sangat rumit.
>
> Di titik ini, membesarkan mesin tunggal adalah cara paling boros membakar anggaran infrastruktur.

---

## BEAT 4 — Satu Mati, Semua Mati ★
*22 detik · 52 kata*

**LAYAR** `SATU MATI, SEMUA MATI` · ikon server raksasa retak & padam · **100% DOWN**

> Yang lebih mengerikan adalah risiko kematian.
>
> Kalau kamu menaruh seluruh sistemmu di dalam satu server raksasa, dan suatu malam komponen motherboard atau memorinya rusak...
>
> Seluruh bisnismu padam seratus persen. Tidak ada cadangan. Ini yang disebut single point of failure.

---

## BEAT 5 — Memperbanyak Mesin Biasa
*22 detik · 50 kata*

**LAYAR** `MEMPERBANYAK MESIN BIASA` · 1 server membelah jadi 4 node paralel · **4 × 16 CORE**

> Solusi sebenarnya adalah horizontal scaling, atau scale out.
>
> Alih-alih mencari satu monster superkomputer, kita pakai empat atau sepuluh server biasa yang diproduksi massal.
>
> Harganya jauh lebih murah, dan kapasitasnya secara teori bisa kita tambah terus tanpa ada batas atas.

---

## BEAT 6 — Satu Terbakar, Sembilan Tetap Jalan
*20 detik · 46 kata*

**LAYAR** `TOLERAN KEGAGALAN` · 1 node padam merah, 3 node tetap melayani · **75% KAPASITAS AKTIF**

> Keuntungan terbesarnya adalah ketahanan bencana.
>
> Kalau satu dari empat server tiba-tiba mati terbakar, tiga server lainnya tetap berdiri tegak melayani pengguna.
>
> Sistemmu tidak padam total, hanya mengalami penurunan kapasitas sementara sampai server baru dinyalakan.

---

## BEAT 7 — Masalah Baru: Siapa Pembaginya?
*21 detik · 42 kata*

**LAYAR** `SIAPA PEMBAGI TRAFIK?` · tanda tanya besar di depan 4 node · **SESI 09**

> Tapi horizontal scaling melahirkan satu masalah baru yang belum pernah kita hadapi sebelumnya:
>
> Kalau sekarang ada empat pintu server yang identik... siapa yang berdiri di depan untuk menentukan pengunjung mana masuk ke server mana?
>
> Kita bahas jawabannya di Sesi Sembilan.
