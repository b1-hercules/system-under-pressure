# SESI 33 — Harga Sebuah Index
## Beat Sheet: naskah narasi + isyarat grafis · format vertikal 9:16

**Durasi:** 2 menit 45 detik · **Naskah:** 385 kata · **Kecepatan:** ±145 kata/menit
**Grafis:** `SESI 33 - SHORT 9-16 (Harga Sebuah Index).html`
**Pendalaman:** `SESI 33 - Harga Sebuah Index.md`

---

## Pembagian Tugas

- **Di Video:** log tersebar tidak bisa dicari, inverted index (cepat baca / mahal tulis), shard & replica, mapping explosion, ILM hot-warm-cold-delete, disk watermark → read-only yang menjatuhkan aplikasi, Kibana, cliffhanger Dynatrace.
- **Di Dokumen:** over-sharding, rollover, perhitungan field count, kebijakan query mahal, kalibrasi watermark.

> **Aturan Layar TikTok:** Maksimal 3–4 kata judul per beat. Teks layar hanya berupa punchline, angka metrik raksasa, dan ikon vektor native (`ICONS.database`, `ICONS.queue`, `ICONS.warning`, `ICONS.doc`). Detail cerita 100% dipikul voiceover.

---

## BEAT 1 — Tersebar Berarti Tidak Bisa Dicari
*23 detik · 52 kata*

**LAYAR** `CARI 1 REQUEST` · satu request menyebar ke 50 pod, jejaknya berserakan · **3 HARI**

> Log-nya sudah terkumpul, tapi masih tersebar di puluhan node.
>
> Sekarang bayangkan jam dua pagi, dan kamu harus menjawab satu pertanyaan: request dengan ID ini gagal di layanan mana?
>
> Kalau kamu harus masuk ke tiap server satu per satu dan mencari manual, jawabannya butuh tiga hari. Terlambat jauh.

---

## BEAT 2 — Cari Instan, Tulis Mahal
*26 detik · 60 kata*

**LAYAR** `CEPAT BACA, MAHAL TULIS` · pencarian instan vs penulisan yang berat · **30× LEBIH MAHAL**

> Solusinya mesin pencari khusus log: Elasticsearch. Kekuatannya adalah index terbalik — seperti daftar isi di akhir buku.
>
> Untuk mencari satu kata, dia tidak membaca seluruh isi. Dia langsung menunjuk halaman mana yang memuatnya. Sangat cepat.
>
> Tapi harga dari kecepatan itu dibayar di sisi lain: menulis satu dokumen baru jauh lebih mahal, bisa tiga puluh kali lipat biaya membacanya.

---

## BEAT 3 — Dipotong Biar Paralel
*23 detik · 52 kata*

**LAYAR** `DIPOTONG JADI SHARD` · satu index terbelah jadi banyak potongan paralel · **PARALEL**

> Supaya pencarian tetap cepat saat data membengkak, satu index tidak disimpan di satu tempat.
>
> Dia dipotong jadi banyak bagian yang bisa dicari bersamaan, dan setiap potongan punya salinan untuk keandalan.
>
> Satu hal yang harus diingat: jumlah potongan ini ditentukan di awal, dan salah pilih berarti harus membangun ulang seluruh data.

---

## BEAT 4 — Kolom yang Meledak ★
*26 detik · 58 kata*

**LAYAR** `KOLOM MELEDAK` · 40 kolom tumbuh jadi ribuan tanpa kendali · **40.000 KOLOM**

> Ini kegagalan paling khas dari sistem log, dan datang dari kebiasaan yang terdengar bagus: mengirim log dalam bentuk JSON yang lengkap.
>
> Kalau tidak dibatasi, setiap nama field baru otomatis jadi kolom baru di index. Satu hari ratusan. Setahun puluhan ribu.
>
> Node kehabisan memori hanya untuk memegang daftar kolom. Bukan datanya yang berat — katalognya.

---

## BEAT 5 — Panas, Dingin, Hapus
*24 detik · 54 kata*

**LAYAR** `HOT → WARM → COLD` · data menua berpindah kelas penyimpanan lalu dihapus · **90 HARI**

> Log yang baru satu jam dan log yang berumur satu tahun tidak butuh perlakuan sama.
>
> Karena itu ada siklus hidup index. Log terbaru disimpan di penyimpanan tercepat karena sedang aktif dibaca. Setelah seminggu, dia pindah ke penyimpanan lebih murah. Setelah tiga bulan, dia dihapus.
>
> Berapa lama menyimpan bukan keputusan teknis — itu keputusan bisnis.

---

## BEAT 6 — Disk Penuh, Aplikasi Ikut Mati ★
*25 detik · 56 kata*

**LAYAR** `DISK PENUH → READ ONLY` · ambang disk terlewati, index menolak tulisan, rantai ke aplikasi · **95% DISK**

> Ada ambang batas disk yang harus diingat: kalau pemakaian disk melewati sembilan puluh lima persen, index log otomatis jadi hanya-baca.
>
> Efeknya bukan cuma log tidak bisa dibaca. Aplikasi yang mencoba menulis log akan gagal, dan sebagian aplikasi menganggap itu kesalahan transaksi.
>
> Dari satu disk penuh, jadilah insiden produksi total.

---

## BEAT 7 — Jendela ke Dalam
*22 detik · 42 kata*

**LAYAR** `JENDELA KE DALAM` · kibana sebagai pintu masuk pertanyaan insiden · **SESI 34**

> Untuk bertanya, butuh satu jendela: Kibana. Di sana kita menelusuri log, membuat dashboard, dan menyimpan pencarian yang sering dipakai.
>
> Tapi satu catatan: query yang sembarangan bisa membebani seluruh cluster log untuk semua orang.
>
> Lalu, ada yang memilih membeli semuanya. Kita bahas di Sesi Tiga Puluh Empat: Beli Mata atau Rakit Sendiri.
