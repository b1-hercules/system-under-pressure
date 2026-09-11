# SESI 32 — Pipa yang Tak Terlihat
## Beat Sheet: naskah narasi + isyarat grafis · format vertikal 9:16

**Durasi:** 2 menit 40 detik · **Naskah:** 372 kata · **Kecepatan:** ±145 kata/menit
**Grafis:** `SESI 32 - SHORT 9-16 (Pipa yang Tak Terlihat).html`
**Pendalaman:** `SESI 32 - Pipa yang Tak Terlihat.md`

---

## Pembagian Tugas

- **Di Video:** Pod mati membawa lognya, ambil dari stdout bukan file, pola sidecar, tiga pilihan penempatan, Fluent Bit vs Fluentd, kegagalan senyap buffer penuh, cliffhanger harga index.
- **Di Dokumen:** 12-Factor faktor 11, log driver runtime, konfigurasi multiline parser, perhitungan buffer dan drain time, kebijakan drop/retry.

> **Aturan Layar TikTok:** Maksimal 3–4 kata judul per beat. Teks layar hanya berupa punchline, angka metrik raksasa, dan ikon vektor native (`ICONS.container`, `ICONS.server`, `ICONS.warning`, `ICONS.queue`). Detail cerita 100% dipikul voiceover.

---

## BEAT 1 — Pod Mati, Lognya Ikut Mati
*23 detik · 52 kata*

**LAYAR** `LOG IKUT MATI` · kotak pod retak & padam, jejak log menguap bersamanya · **0 LOG TERSISA**

> Malam ini pukul tiga dini hari, satu kontainer aplikasi mati dan digantikan kontainer baru dalam hitungan detik. Semua kembali hijau.
>
> Tapi log dari kontainer yang mati tadi ikut hilang bersamanya. Kenapa? Karena log itu disimpan di dalam kotak yang baru saja dibuang.

---

## BEAT 2 — Ambil dari Luar, Bukan dari Dalam
*25 detik · 58 kata*

**LAYAR** `BUKAN DARI FILE` · dua jalur: file di dalam pod dicoret, aliran stdout menyala · **STDOUT SAJA**

> Prinsip pertamanya: jangan pernah menyimpan log di dalam pod.
>
> Aplikasi cukup menulis ke stdout, dan runtime container yang menangkap aliran itu dari luar. Dengan begitu, pod boleh mati seratus kali, lognya tetap aman.
>
> Ini kesalahan paling umum: aplikasi menulis ke file di dalam pod, dan tidak ada yang pernah melihatnya.

---

## BEAT 3 — Kontainer Pendamping
*24 detik · 54 kata*

**LAYAR** `DUA KONTAINER, SATU POD` · satu pod dengan aplikasi + pengambil log berdampingan · **SIDECAR**

> Ini namanya pola sidecar. Satu kontainer pendamping duduk di samping kontainer utama di dalam pod yang sama.
>
> Kontainer utama fokus melayani pengguna. Kontainer pendamping fokus mengangkut log keluar.
>
> Tapi sidecar bukan satu-satunya pilihan, dan tidak selalu yang termurah.

---

## BEAT 4 — Tiga Cara Menaruh Pengambil Log
*26 detik · 60 kata*

**LAYAR** `SATU PER NODE` · 12 pod menyusut jadi 3 agent node · **3 AGENT, BUKAN 12**

> Kalau kamu taruh sidecar di setiap pod, lima puluh pod berarti lima puluh proses tambahan.
>
> Alternatifnya, taruh satu agent di setiap node. Tiga node, tiga agent — semuanya kebaca.
>
> Pilihan ketiga menaruh pengirim langsung di dalam aplikasi. Paling murah, tapi begitu ganti penyimpanan, kamu harus merilis ulang semua layanan.

---

## BEAT 5 — Yang Ringan di Tepi, Yang Pintar di Tengah
*23 detik · 52 kata*

**LAYAR** `RINGAN DI TEPI` · Fluent Bit kecil di node, Fluentd besar di tengah · **1 MB**

> Di tepi, kita menaruh alat yang sangat ringan: Fluent Bit, ukurannya sekitar satu megabita.
>
> Di tengah, baru kita taruh otak pipa log itu: Fluentd. Dia yang memilah, memberi label, dan mengarahkan ke penyimpanan.
>
> Menaruh alat yang berat di setiap node adalah pilihan yang mahal dan tidak perlu.

---

## BEAT 6 — Kegagalan yang Tidak Berteriak
*24 detik · 54 kata*

**LAYAR** `BUFFER PENUH → LOG DIBUANG` · tangki buffer penuh, tetesan log jatuh terbuang · **DROP SENYAP**

> Ini bagian paling berbahaya. Pipa log tidak pernah error dengan suara keras.
>
> Kalau penyimpanan lambat, buffer penuh, dan log paling lama dibuang diam-diam. Tepat saat insiden terbesar, justru log insiden itu yang hilang.
>
> Kalau dibalik jadi jangan pernah buang, memori node yang habis — dan aplikasinya ikut tumbang.

---

## BEAT 7 — Masalah Baru: Berapa Harganya?
*22 detik · 42 kata*

**LAYAR** `HARGA SEBUAH INDEX` · gudang log penuh, angka biaya naik · **SESI 33**

> Log-nya sekarang sudah terkumpul rapi di satu tempat. Tapi pertanyaan berikutnya jauh lebih mahal:
>
> kalau semua log ini harus bisa dicari dalam satu detik, berapa biaya penyimpanannya? Dan kenapa disk penuh bisa membuat aplikasi gagal menulis log sama sekali?
>
> Kita bahas di Sesi Tiga Puluh.
