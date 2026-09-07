# SESI 04 — Tiga Angka yang Sering Tertukar
## Beat Sheet: naskah narasi + isyarat grafis · format vertikal 9:16

**Durasi:** 2 menit 38 detik · **Naskah:** 370 kata · **Kecepatan:** ±145 kata/menit  
**Grafis:** `SESI 04 - SHORT 9-16 (Tiga Angka yang Sering Tertukar).html` — tekan `Putar` untuk auto-advance, atau `←` `→` untuk manual  
**Pendalaman:** `SESI 04 - Tiga Angka yang Sering Tertukar.md`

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

## BEAT 1 — Misteri Tambah User, TPS Stagnan
*22 detik · 49 kata*

**LAYAR** `USER DITAMBAH · TPS STAGNAN?` · grafik VU melonjak tapi garis TPS datar mendatar · **0 ms**

> Bayangkan kamu menaikkan jumlah Virtual User saat uji beban dari lima ratus jadi seribu orang.
> 
> Pengujinya berharap transaksi yang selesai per detik ikut melipat dua kali lipat.
> 
> Tapi angka TPS di layar tidak bergeming sama sekali.
> 
> Kenapa menambah pengguna tidak membuat transaksi selesai lebih banyak?

---

## BEAT 2 — Hubungan Segitiga
*25 detik · 56 kata*

**LAYAR** `SEGITIGA PERFORMA` · segitiga Concurrency = Throughput × (Response Time + Think Time)

> Tiga metrik performa ini terikat dalam hubungan segitiga yang tidak bisa dipisahkan.
> 
> Throughput adalah jumlah transaksi selesai per detik.
> 
> Concurrency adalah berapa orang yang sedang berada di dalam jalan tol sistem.
> 
> Dan Response Time adalah waktu tempuh satu transaksi.
> 
> Kamu tidak bisa mengubah satu angka tanpa menggeser dua angka lainnya.

---

## BEAT 3 — Tiga Fase Kurva Load Test
*27 detik · 60 kata*

**LAYAR** `TIGA FASE UJI BEBAN` · kurva 3 warna: 1. Linear ➔ 2. Saturation (Knee) ➔ 3. Buckle (Anjlok)

> Setiap uji beban selalu melewati tiga fase utama.
> 
> Pertama, Fase Linear: penambahan pengguna menaikkan TPS sebanding.
> 
> Kedua, Fase Kejenuhan atau Knee: TPS menyentuh batas maksimum dan mendatar lurus.
> 
> Dan ketiga, Fase Buckle: sistem kewalahan, TPS justru anjlok jatuh sementara waktu tunggu membengkak parah.

---

## BEAT 4 — Mitos "1 VU = 1 TPS"
*24 detik · 54 kata*

**LAYAR** `MITOS: 1 VU = 1 TPS` · tanda silang merah besar di atas rumus salah

> Jebakan paling sering di kalangan penguji pemula adalah menganggap satu Virtual User sama dengan satu TPS.
> 
> Kalau waktu respon aplikasimu dua detik, lima ratus Virtual User tanpa jeda cuma menghasilkan dua ratus lima puluh TPS.
> 
> Tanpa memperhitungkan response time dan think time, angka simulasi uji bebanmu dipastikan bohong.

---

## BEAT 5 — Klaim Ambigu 10.000 User ★
*26 detik · 58 kata*

**LAYAR** `KLAIM 10.000 USER BISNIS` · 2 skenario: Pembaca (333 TPS) vs Pembeli Checkout (10.000 TPS)

> Jangan pernah menerima klaim: aplikasi kita sanggup menahan sepuluh ribu pengguna.
> 
> Kalimat itu ambigu total.
> 
> Sepuluh ribu pengguna yang sedang santai membaca artikel cuma butuh tiga ratus TPS.
> 
> Tapi sepuluh ribu pengguna yang menekan checkout bersamaan di detik yang sama butuh sepuluh ribu TPS.
> 
> Selalu minta ketiga angkanya lengkap.

---

## BEAT 6 — Mencari Buckle Point
*24 detik · 53 kata*

**LAYAR** `MENCARI BUCKLE POINT` · grafik melengkung turun dengan reticle merah penanda titik patah

> Pengujian daya tahan bertujuan mendorong sistem sengaja melewati knee point sampai menemukan titik patahnya.
> 
> Mengetahui Buckle Point memberi tahu tim operasi di angka berapa pembatasi lalu lintas harus menyala.
> 
> Lebih baik menolak pengguna baru dengan cepat daripada membiarkan seluruh sistem tumbang bersama.

---

## BEAT 7 — Tebakan Tebal Sesi 05
*20 detik · 40 kata*

**LAYAR** `APA YANG SEBENARNYA HABIS?` · 6 laci ikon sumber daya terunci

> Tapi ketika sistem patah dan runtuh di titik Buckle Point...
> 
> Apa yang sebenarnya habis di dalam server?
> 
> Apakah CPU-nya? Memorinya? Atau ada laci sumber daya rahasia di dalam OS yang kosong tanpa disadari?
> 
> Jawabannya ada di Sesi lima: Yang Sebenarnya Habis.

---

## Catatan produksi

**Judul untuk diunggah:** *"User dinaikkan 2x, kenapa TPS justru anjlok?"* — topik mendasar load testing.

**Merekam:** Tekan `Layar penuh` di grafis `SESI 04 - SHORT 9-16 (Tiga Angka yang Sering Tertukar).html` lalu rekam layar.
