# SESI 06 — Hukum yang Membatasi Segalanya
## Beat Sheet: naskah narasi + isyarat grafis · format vertikal 9:16

**Durasi:** 2 menit 38 detik · **Naskah:** 370 kata · **Kecepatan:** ±145 kata/menit  
**Grafis:** `SESI 06 - SHORT 9-16 (Hukum yang Membatasi Segalanya).html` — tekan `Putar` untuk auto-advance, atau `←` `→` untuk manual  
**Pendalaman:** `SESI 06 - Hukum yang Membatasi Segalanya.md`

---

## Pembagian tugas antara video dan dokumen

| Bagian | Di video | Di dokumen |
|---|---|---|
| Bayangkan jika (tambah server anjlok) | ✅ | ✅ |
| Apa yang sebenarnya terjadi | ✅ | ✅ |
| Dua musuh: Contention & Coherency | ✅ | ✅ |
| **Nama resminya** (istilah design doc) | ❌ | ✅ |
| **Di dunia kita** (konteks sistem produksi sungguhan) | ❌ | ✅ |
| **Lensa performance tester** | ❌ | ✅ |
| Penutup Level 0 & Teaser Level 1 | ✅ | ✅ |

---

## BEAT 1 — Paradoks Tambah Server
*22 detik · 50 kata*

**LAYAR** `TAMBAH SERVER · KAPASITAS ANJLOK?` · grafik 10 node (8x) ➔ 20 node (+40%) ➔ 40 node (-30% menukik)

> Bayangkan perusahaanmu menambah server dari sepuluh menjadi dua puluh mesin.
> 
> Kapasitasnya hanya naik sedikit.
> 
> Lalu ketika ditambah lagi jadi empat puluh server, hal tak masuk akal terjadi: kecepatan sistem justru anjlok tiga puluh persen lebih lambat.
> 
> Kenapa menambah mesin baru bisa membuat sistem berjalan lebih lambat?

---

## BEAT 2 — Musuh Pertama: Amdahl's Law
*25 detik · 56 kata*

**LAYAR** `HUKUM AMDAHL (SERIAL FRACTION)` · bar 95% paralel (hijau) terhambat 5% porsi serial (kuning)

> Hukum pertama dinamakan Hukum Amdahl.
> 
> Setiap aplikasi selalu punya porsi kerja yang harus dieksekusi berurutan satu per satu.
> 
> Kalau lima persen kodemu harus mengantre di satu baris tabel database, maka seribu server tercanggih pun tidak akan pernah bisa mempercepat sistem lebih dari dua puluh kali lipat.

---

## BEAT 3 — Musuh Kedua: Coherency (Biaya Gosip)
*27 detik · 62 kata*

**LAYAR** `COHERENCY PENALTY (KAPPA)` · jaring komunikasi kusut antar 40 node `N(N-1)/2` garis

> Tapi ada musuh kedua yang jauh lebih mematikan: Coherency Penalty alias biaya menjaga semua server tetap sepakat.
> 
> Saat server bertambah banyak, mereka menghabiskan sebagian besar waktu dan jaringan hanya untuk saling berkabar, menyamakan data cache, dan menunggu kunci transaksi terbuka.
> 
> Komunikasi antar-node meledak secara kuadratik.

---

## BEAT 4 — Universal Scalability Law
*25 detik · 58 kata*

**LAYAR** `UNIVERSAL SCALABILITY LAW` · rumus USL di tengah layar + kurva perbandingan Amdahl vs USL

> Dr. Neil Gunther menggabungkan kedua musuh ini ke dalam satu rumus: Universal Scalability Law.
> 
> Ada faktor Contention yaitu antrean di sumber daya bersama.
> 
> Dan ada faktor Coherency yaitu keterlambatan akibat sinkronisasi.
> 
> Begitu faktor kedua ini muncul, kurva performa tidak hanya mendatar, tapi akan menukik tajam ke bawah.

---

## BEAT 5 — Titik Puncak Skalabilitas
*24 detik · 54 kata*

**LAYAR** `TITIK PUNCAK (N-MAX)` · reticle penanda puncak kurva sebelum fase Retrograde Scalability

> Fenomena ini disebut Skalabilitas Mundur.
> 
> Setiap arsitektur memiliki angka batas server maksimal.
> 
> Menambah server melebihi titik puncak ini tidak hanya membakar anggaran infrastruktur secara sia-sia, tetapi secara aktif merusak waktu respon dan memperparah kemacetan di ruang produksi.

---

## BEAT 6 — Lensa Performance Tester
*24 detik · 53 kata*

**LAYAR** `LENSA TESTER: UKUR SEBELUM SEWA` · 3 langkah regresi USL dari data load test

> Tugas utama seorang tester performa adalah memodelkan kurva ini sebelum perusahaan memutuskan menyewa puluhan mesin baru.
> 
> Jalankan uji beban bertahap pada dua, empat, dan delapan server.
> 
> Cari nilai gesekan serial dan biaya gosipnya.
> 
> Menghilangkan satu persen kerja serial jauh lebih murah daripada menyewa dua puluh server.

---

## BEAT 7 — Selamat Datang di Level 1
*21 detik · 37 kata*

**LAYAR** `LEVEL 0 SELESAI · LEVEL 1: MENGGANDAKAN MESIN` · gateway Level 1 terbuka

> Selamat, kamu telah menuntaskan fondasi Level Nol: Membaca Tekanan!
> 
> Sekarang kita siap melangkah ke Level Satu: Menggandakan Mesin.
> 
> Tapi sebelum kita menggandakannya... apa sebenarnya satu server itu?
> 
> Jawabannya ada di Sesi tujuh: Server yang Kamu Pesan, Bukan yang Kamu Dapat.

---

## Catatan produksi

**Judul untuk diunggah:** *"Kenapa tambah 40 server justru bikin sistem tambah lambat?"*

**Merekam:** Tekan `Full` di grafis `SESI 06 - SHORT 9-16 (Hukum yang Membatasi Segalanya).html` lalu rekam layar.
