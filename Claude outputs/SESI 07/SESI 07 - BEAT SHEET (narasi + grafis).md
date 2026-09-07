# SESI 07 — Server yang Kamu Pesan, Bukan yang Kamu Dapat
## Beat Sheet: naskah narasi + isyarat grafis · format vertikal 9:16

**Durasi:** 2 menit 35 detik · **Naskah:** 367 kata · **Kecepatan:** ±145 kata/menit  
**Grafis:** `SESI 07 - SHORT 9-16 (Server yang Kamu Pesan).html` — tekan `Putar` untuk auto-advance, atau `←` `→` untuk manual  
**Pendalaman:** `SESI 07 - Server yang Kamu Pesan, Bukan yang Kamu Dapat.md`

---

## Pembagian tugas antara video dan dokumen

| Bagian | Di video | Di dokumen |
|---|---|---|
| Bayangkan jika (Senin lancar, Kamis lemot di server sama) | ✅ | ✅ |
| Tiga wujud server: Bare Metal, VM, Container | ✅ | ✅ |
| Overcommit & Noisy Neighbor | ✅ | ✅ |
| **Nama resminya** (istilah design doc & arsitektur) | ❌ | ✅ |
| **Di dunia kita** (kasus bank digital & latency spike p99) | ❌ | ✅ |
| **Lensa performance tester** (%steal, benchmark fio/iperf3) | ❌ | ✅ |
| Penutup Sesi 07 & Teaser Sesi 08 | ✅ | ✅ |

---

## BEAT 1 — Misteri Dua Hari Berbeda
*22 detik · 50 kata*

**LAYAR** `SERVER SAMA · HASIL BUMI DAN LANGIT` · Senin p99 180ms (Hijau) ➔ Kamis p99 3.200ms (Merah) padahal CPU 35%

> Di hari Senin kamu menguji server cloud delapan core: hasilnya cepat, respons time seratus delapan puluh milidetik.
> 
> Hari Kamis kamu uji ulang dengan script yang sama: respons time hancur jadi tiga detik!
> 
> CPU internalmu adem tiga puluh lima persen.
> 
> Kenapa server yang sama bisa memberi hasil berbeda?

---

## BEAT 2 — Tiga Wujud Server Modern
*25 detik · 58 kata*

**LAYAR** `BARE METAL · VIRTUAL MACHINE · CONTAINER` · 3 lapisan arsitektur komputasi

> Server yang kamu sewa di dashboard cloud bukanlah komputer fisik tersendiri.
> 
> Ada tiga wujud server:
> 
> Pertama, Bare Metal: mesin fisik utuh tanpa dibagi siapa pun.
> 
> Kedua, Virtual Machine: satu mesin fisik dipotong-potong oleh Hypervisor dengan OS masing-masing.
> 
> Ketiga, Container: proses ringan yang berbagi satu kernel OS bersama.

---

## BEAT 3 — Rahasia Cloud: Overcommit
*24 detik · 55 kata*

**LAYAR** `OVERCOMMIT: 64 CORE FISIK ➔ 256 vCPU` · diagram rasio overcommit cloud provider

> Kenapa sewa server cloud bisa sangat murah?
> 
> Karena provider menggunakan teknik Overcommit.
> 
> Satu server fisik enam puluh empat core riil bisa mereka jual menjadi dua ratus lima puluh enam virtual CPU ke puluhan pelanggan.
> 
> Mereka bertaruh bahwa tidak semua pelanggan akan menggunakan prosesor secara bersamaan di detik yang sama.

---

## BEAT 4 — Bahaya Noisy Neighbor
*26 detik · 60 kata*

**LAYAR** `NOISY NEIGHBOR (TETANGGA BERISIK)` · tetangga boros I/O & prosesor menyedot kapasitas fisik

> Masalah meledak ketika penyewa lain di mesin fisik yang sama tiba-tiba menjalankan komputasi berat.
> 
> Fenomena ini dinamakan Noisy Neighbor alias tetangga berisik.
> 
> Thread aplikasimu terhenti mengantre giliran prosesor fisik.
> 
> Jalur jaringan dan disk storage tersumbat.
> 
> Kodemu tidak salah, aplikasimu sehat, tapi prosesor fisik di bawahmu sedang direbut orang lain.

---

## BEAT 5 — Metrik Detektif: CPU Steal
*24 detik · 54 kata*

**LAYAR** `METRIK DETEKTIF: %STEAL TIME` · grafik %steal melonjak di atas 40%

> Bagaimana membuktikannya?
> 
> Buka terminal servermu dan periksa metrik CPU Steal.
> 
> Nilai persen steal menunjukkan berapa lama prosesormu menganggur hanya untuk menunggu jatah giliran dari hypervisor.
> 
> Jika persen steal melonjak di atas lima persen, aplikasi manapun pasti akan mengalami lonjakan latensi dan penumpukan antrean transaksi.

---

## BEAT 6 — Lensa Tester: Ukur Sebelum Percaya
*23 detik · 52 kata*

**LAYAR** `LENSA TESTER: ISOLASI UJI BEBAN` · 3 checklist verifikasi environment performa

> Lensa seorang performance tester:
> 
> Jangan pernah percaya hasil uji beban di cloud tanpa memantau metrik persen steal.
> 
> Jalankan uji benchmark disk dan jaringan sebelum load test dimulai.
> 
> Dan pastikan environment pengujian menggunakan tipe server dedicated yang terisolasi dari gangguan tetangga.

---

## BEAT 7 — Menuju Sesi Delapan
*20 detik · 38 kata*

**LAYAR** `SESI 07 TUNTAS · SESI 08: MEMBESARKAN ATAU MEMPERBANYAK?` · scale up vs scale out teaser

> Sekarang kita tahu apa sebenarnya satu server itu.
> 
> Pertanyaan berikutnya: ketika satu mesin mulai sesak, apakah kita harus membeli satu server raksasa, atau menyewa sepuluh server kecil?
> 
> Jawabannya ada di Sesi delapan: Membesarkan atau Memperbanyak.

---

## Catatan produksi

**Judul untuk diunggah:** *"Server yang kamu sewa di cloud bukan milikmu sendiri!"*

**Merekam:** Tekan `Full` di grafis `SESI 07 - SHORT 9-16 (Server yang Kamu Pesan).html` lalu rekam layar.
