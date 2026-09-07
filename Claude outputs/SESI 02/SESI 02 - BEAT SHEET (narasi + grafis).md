# SESI 02 — Ke Mana Waktu Pergi
## Beat Sheet: naskah narasi + isyarat grafis · format vertikal 9:16

**Durasi:** 2 menit 35 detik · **Naskah:** 370 kata · **Kecepatan:** ±145 kata/menit  
**Grafis:** `SESI 02 - SHORT 9-16 (Ke Mana Waktu Pergi).html` — tekan `Putar` untuk auto-advance, atau `←` `→` untuk manual  
**Pendalaman:** `SESI 02 - Ke Mana Waktu Pergi.md`

---

## Pembagian tugas antara video dan dokumen

| Bagian | Di video | Di dokumen |
|---|---|---|
| Bayangkan jika (skenario) | ✅ | ✅ |
| Apa yang sebenarnya terjadi | ✅ | ✅ |
| Solusi naif yang gagal | ✅ | ✅ |
| **Nama resminya** (istilah design doc) | ❌ | ✅ |
| **Di dunia kita** (konteks sistem produksi sungguhan) | ❌ | ✅ |
| **Lensa performance tester** | ❌ | ✅ |
| Pertanyaan untuk ronde berikutnya | ✅ | ✅ |

---

## BEAT 1 — Query 30ms, User 3 Detik
*22 detik · 50 kata*

**LAYAR** `QUERY 30 ms · USER 3 DETIK` · batang latensi pecah 2 segmen bergetar · **0 ms**

> Bayangkan log database bilang query-mu cuma tiga puluh milidetik. Kode aplikasimu juga cepat.
> 
> Tapi waktu pengguna menekan tombol di ponselnya, dia harus menunggu tiga detik penuh.
> 
> Tidak ada error. Server tidak crash. Tiga ratus milidetik kerja murni, dua koma tujuh detik menghilang.
> 
> Ke mana waktu itu pergi?

---

## BEAT 2 — Tiga Komponen Waktu
*25 detik · 55 kata*

**LAYAR** `TIGA KOMPONEN WAKTU` · 3 blok warna (Jaringan / Antrean / Kerja) · **3.000 ms**

> Waktu tunggu pengguna itu bukan angka tunggal. Dia adalah penjumlahan dari tiga tempat berbeda.
> 
> Pertama, waktu perjalanan jaringan.
> 
> Kedua, waktu pemrosesan murni oleh CPU dan database — ini service time.
> 
> Dan ketiga — yang paling sering diabaikan — waktu antre di depan pintu server sebelum kodenya sempat dipanggil.

---

## BEAT 3 — Kebohongan APM Dashboard
*25 detik · 52 kata*

**LAYAR** `DASHBOARD HANYA CATAT KERJA` · grafik APM hijau vs jam pengguna memerah · **30 ms vs 3.000 ms**

> Di sinilah jebakan terbesarnya.
> 
> Kebanyakan alat pemantau aplikasi cuma memasang timer di dalam fungsi kode. Dia cuma mencatat waktu kerja yang tiga puluh milidetik itu.
> 
> Dashboard APM-mu berwarna hijau cerah, melaporkan sistem sangat cepat.
> 
> Sementara pengguna di luar pintu sudah memaki-maki karena request-nya tertahan di antrean memori.

---

## BEAT 4 — Optimasi Kode Sia-Sia
*25 detik · 56 kata*

**LAYAR** `OPTIMASI KODE SIA-SIA` · memotong service time dari 30ms ke 10ms, total tetap 2.980 ms

> Sekarang bayangkan kamu kerja keras semalaman memotong query dari tiga puluh milidetik jadi sepuluh milidetik.
> 
> Logika kodenya tiga kali lebih cepat!
> 
> Tapi kalau antrean di depan pintu menumpuk dua koma tujuh detik, pengguna sekarang menunggu dua koma sembilan puluh delapan detik.
> 
> Kamu membuang waktu mengoptimasi bagian yang cuma menyumbang satu persen masalah.

---

## BEAT 5 — Antrean Menyerap 99% Waktu ★
*27 detik · 58 kata*

**LAYAR** `ANTREAN MENYERAP 99% WAKTU` · blok antrean membesar merah mendominasi layar

> Ini poin paling penting di sesi ini.
> 
> Ketika sistem mulai penuh, yang membunuh waktu tunggu pengguna bukan kodenya yang lambat, tapi antreannya yang mengular.
> 
> Sembilan puluh sembilan persen waktu tunggu pelanggan habis hanya untuk berdiri di garis antrean.
> 
> Menggandakan kecepatan kasir tidak ada gunanya kalau pintunya tetap tersumbat.

---

## BEAT 6 — Bahaya Angka Rata-Rata
*24 detik · 53 kata*

**LAYAR** `RATA-RATA ADALAH KEBOHONGAN` · p50 50ms vs p99 3.000ms

> Jangan pernah percaya angka rata-rata waktu respon.
> 
> Rata-rata dua ratus milidetik bisa berarti sembilan puluh orang menunggu sangat cepat, tapi sepuluh orang mengalami latensi tiga detik di antrean.
> 
> Itu dinamakan tail latency.
> 
> Penguji performa yang baik tidak pernah melihat rata-rata. Mereka selalu mengejar angka persentil sembilan puluh sembilan.

---

## BEAT 7 — Mitos CPU 70%
*22 detik · 46 kata*

**LAYAR** `CPU BARU 70%?` · indikator CPU 70% tapi antrean meledak tegak lurus

> Tapi ada satu teka-teki ganjil.
> 
> Kenapa saat pemakaian CPU server baru tujuh puluh persen, antrean sudah meledak tajam?
> 
> Bukankah kita masih punya sisa tiga puluh persen CPU bebas? Kenapa antrean tidak naik pelan-pelan secara garis lurus?
> 
> Jawabannya ada di matematika antrean Sesi tiga.

---

## Catatan produksi

**Judul untuk diunggah:** *"APM bilang 30ms, kenapa pengguna tunggu 3 detik?"* — angka yang memicu rasa ingin tahu.

**Merekam:** Tekan `Layar penuh` di grafis `SESI 02 - SHORT 9-16 (Ke Mana Waktu Pergi).html` lalu rekam layar. Nyalakan `Area aman TikTok` sekali untuk verifikasi bebas dari UI media sosial.
