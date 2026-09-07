# SESI 05 — Yang Sebenarnya Habis
## Beat Sheet: naskah narasi + isyarat grafis · format vertikal 9:16

**Durasi:** 2 menit 36 detik · **Naskah:** 368 kata · **Kecepatan:** ±145 kata/menit  
**Grafis:** `SESI 05 - SHORT 9-16 (Yang Sebenarnya Habis).html` — tekan `Putar` untuk auto-advance, atau `←` `→` untuk manual  
**Pendalaman:** `SESI 05 - Yang Sebenarnya Habis.md`

---

## Pembagian tugas antara video dan dokumen

| Bagian | Di video | Di dokumen |
|---|---|---|
| Bayangkan jika (skenario 6 laci) | ✅ | ✅ |
| Apa yang sebenarnya terjadi | ✅ | ✅ |
| Solusi naif yang gagal | ✅ | ✅ |
| **Nama resminya** (istilah design doc) | ❌ | ✅ |
| **Di dunia kita** (konteks sistem produksi sungguhan) | ❌ | ✅ |
| **Lensa performance tester** | ❌ | ✅ |
| Pertanyaan untuk ronde berikutnya | ✅ | ✅ |

---

## BEAT 1 — Misteri CPU Dingin, Server Tumbang
*22 detik · 48 kata*

**LAYAR** `CPU HANYA 15% · SISTEM LUMPUH?` · dial CPU hijau adem tapi indikator error HTTP 504 menyala merah

> Bayangkan dashboard pemantauanmu menunjukkan beban CPU server hanya lima belas persen.
> 
> Sangat hijau dan terlihat aman.
> 
> Tapi di luar sana, ribuan transaksi pengguna mendadak gagal dan mengalami timeout massal.
> 
> Kenapa server bisa lumpuh total padahal prosesornya sama sekali tidak bekerja keras?

---

## BEAT 2 — Lemari Enam Laci
*25 detik · 57 kata*

**LAYAR** `LEMARI ENAM LACI` · 6 kotak laci sumber daya: CPU, RAM, Disk I/O, Network, File Descriptor, Thread Pool

> Server bekerja seperti lemari dengan enam laci sumber daya yang berbeda.
> 
> Ada prosesor, memori, saluran disk, *bandwidth* jaringan, batas berkas atau soket, dan jumlah thread pengeksekusi.
> 
> Aturan operasinya sederhana tapi mematikan: sistem akan berhenti total begitu SATU laci kosong melompong, meski lima laci lainnya masih sangat penuh.

---

## BEAT 3 — Jebakan File Descriptor
*27 detik · 62 kata*

**LAYAR** `FILE DESCRIPTOR EXHAUSTION` · laci FD merah 1024/1024 penuh · koneksi baru mental `Too many open files`

> Salah satu laci yang paling sering kosong diam-diam adalah File Descriptor.
> 
> Di sistem operasi, setiap koneksi HTTP yang masuk dan setiap soket database memakan satu slot file.
> 
> Kalau batas sistem masih standar seribu dua puluh empat, trafik tiga ribu request akan langsung terpental di pintu gerbang sebelum CPU sempat menyentuhnya.

---

## BEAT 4 — Laci Kolam Koneksi & Thread
*24 detik · 55 kata*

**LAYAR** `CONNECTION & THREAD POOL` · 50 worker terkunci menunggu database · antrean luar mengular

> Laci kedua yang sering bocor adalah kolam koneksi database dan thread pekerja aplikasi.
> 
> Saat aplikasi kehabisan koneksi aktif untuk bertanya ke database, seluruh thread pengeksekusi ikut tersangkut mengantre.
> 
> Server tidak mati kehabisan memori, ia hanya kehabisan petugas untuk memproses kiriman formulir yang terus berdatangan.

---

## BEAT 5 — Jebakan %IOWait & GC Pause
*26 detik · 58 kata*

**LAYAR** `I/O WAIT & GC PAUSE` · grafik CPU 100% palsu terisi blok I/O Wait + Stop-The-World pause bar

> Jebakan berikutnya adalah I-O Wait dan Garbage Collection Pause.
> 
> Saat disk kewalahan menulis log transaksi, CPU tampak seratus persen bukan karena memproses logika, melainkan sedang menunggu harddisk selesai berputar.
> 
> Sementara di Java, jeda pembersihan memori bisa membekukan seluruh proses kerja aplikasi selama beberapa detik secara tiba-tiba.

---

## BEAT 6 — Jangan Cuma Pantau CPU & RAM
*24 detik · 52 kata*

**LAYAR** `CHECKLIST ENAM LACI` · radar 6 arah menampilkan status lengkap sistem

> Jangan pernah melakukan uji beban dengan hanya memandangi grafik prosesor dan memori.
> 
> Pantau keenam lacinya secara serentak: soket jaringan, waktu tunggu disk, kolam koneksi database, dan jeda pembersihan memori.
> 
> Mengetahui laci mana yang habis lebih dulu adalah separuh jalan menyelesaikan insiden performa di ruang operasi.

---

## BEAT 7 — Tebakan Tebal Sesi 06
*20 detik · 36 kata*

**LAYAR** `TAMBAH SERVER BIKIN ANJLOK?` · grafik USL memuncak lalu melengkung turun

> Kalau satu server punya enam batas laci...
> 
> Bagaimana jika kita menggandakan mesinnya jadi dua puluh server?
> 
> Kenapa kapasitasnya tidak naik dua kali lipat, dan justru anjlok saat ditambah terlalu banyak?
> 
> Jawabannya di Sesi enam: Hukum yang Membatasi Segalanya.

---

## Catatan produksi

**Judul untuk diunggah:** *"CPU cuma 15%, kenapa server bisa mendadak tumbang?"*

**Merekam:** Tekan `Full` di grafis `SESI 05 - SHORT 9-16 (Yang Sebenarnya Habis).html` lalu rekam layar.
