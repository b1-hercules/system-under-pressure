# SESI 01 — Ke Mana 1,4 Detik Pergi
## Beat Sheet: naskah narasi + isyarat grafis · format vertikal 9:16

**Durasi:** 2 menit 47 detik · **Naskah:** 365 kata · **Kecepatan:** ±145 kata/menit
**Grafis:** `SESI 01 - SHORT 9-16 (Ke Mana 1,4 Detik Pergi).html` — tekan `Putar` untuk auto-advance, atau `←` `→` untuk manual
**Pendalaman:** `SESI 01 - Satu User, Satu Server.md`

---

## Pembagian tugas antara video dan dokumen

Naskah 3 menit tidak muat memuat template 7 bagian. Jadi dibagi:

| Bagian | Di video | Di dokumen |
|---|---|---|
| Bayangkan jika (skenario) | ✅ | ✅ |
| Apa yang sebenarnya terjadi | ✅ | ✅ |
| Solusi naif yang gagal | ✅ | ✅ |
| **Nama resminya** (istilah design doc) | ❌ | ✅ |
| **Di dunia kita** (konteks sistem produksi sungguhan) | ❌ | ✅ |
| **Lensa performance tester** | ❌ | ✅ |
| Pertanyaan untuk ronde berikutnya | ✅ | ✅ |

Video menanam **satu ide yang mengagetkan**. Dokumen yang mengubahnya jadi keahlian kerja. Di akhir video sebutkan bahwa dokumen lengkapnya ada — itu yang menarik tim dari penonton jadi pembaca.

> **Aturan grafis:** teks di layar maksimal 4–5 kata per beat. Narasi yang bicara, bukan tulisan. Tapi jangan nol teks — Shorts dan TikTok banyak ditonton tanpa suara, jadi kalimat kunci harus tetap muncul besar.

---

## BEAT 1 — Satu orang, sistem kosong
*21 detik · 47 kata*

**LAYAR** `SATU ORANG. SISTEM KOSONG.` · ponsel berdenyut pelan, riak ketukan · **0 ms**

> Bayangkan cuma ada satu orang di Indonesia yang pakai aplikasi ini. Namanya Pak Andi. Dia buka aplikasi, tekan cek status.
>
> Tidak ada pengguna lain. Server menganggur total. Ini kondisi paling ideal yang bisa dialami sebuah sistem.
>
> Statusnya muncul. Satu koma empat detik. Ke mana perginya?

---

## BEAT 2 — Server belum lihat apa pun
*25 detik · 55 kata*

**LAYAR** `SERVER BELUM LIHAT APA PUN` · DNS menyala, titik turun berulang · **530 ms**

> Sebelum satu byte pun dikirim, ponsel harus cari alamat servernya dulu. Itu DNS. Lalu saling menyapa tiga kali untuk membuka koneksi. Lalu bertukar kunci enkripsi, karena ini data pribadi.
>
> Lihat angkanya. Lima ratus tiga puluh milidetik sudah habis. Dan aplikasi kita belum melihat apa pun. Belum satu baris kode kita yang jalan.

---

## BEAT 3 — Kerja kita: 30 milidetik
*25 detik · 47 kata*

**LAYAR** `KERJA KITA: 30 MILIDETIK` · tiga kotak menyala · **680 ms**

> Baru sekarang request-nya masuk data center. Web server terima, aplikasi validasi, database dibaca, jawaban disusun.
>
> Perhatikan tiga kotak yang menyala itu. Itu seluruh pekerjaan kita. Web server, aplikasi, database. Semuanya.
>
> Tiga puluh milidetik. Lebih cepat dari satu kedipan mata.

---

## BEAT 4 — Selesai
*19 detik · 40 kata*

**LAYAR** `SELESAI` · titik naik kembali, ponsel menyala tanda centang · **1.400 ms**

> Jawabannya pulang lewat jaringan yang sama. Lalu ponsel Pak Andi masih harus menggambar layarnya.
>
> Statusnya muncul. Selesai. Seribu empat ratus milidetik.
>
> Batang di bawah itu anggaran waktunya, sekarang sudah utuh. Mari lihat siapa punya bagian yang mana.

---

## BEAT 5 — Dua persen ★
*27 detik · 57 kata*

**LAYAR** `DUA PERSEN` · segmen jaringan meredup, kaca pembesar menyorot 30 ms

> Ini yang saya mau kalian bawa pulang.
>
> Dari seribu empat ratus milidetik, yang benar-benar kita kendalikan cuma tiga puluh. Dua persen.
>
> Sembilan puluh delapan persen sisanya milik jaringan, milik operator, dan milik ponsel Pak Andi sendiri. Kita tidak pegang kendali atas satu pun dari itu.
>
> Dan ini terjadi waktu sistem benar-benar kosong.

**★ Beat paling penting.** Beri jeda satu detik penuh setelah kata *"dua persen"*. Kalau merekam, jangan potong jedanya — itu yang bikin angkanya mendarat.

---

## BEAT 6 — Optimasi tidak terasa
*25 detik · 57 kata*

**LAYAR** `OPTIMASI TIDAK TERASA` · dua batang bersanding, sama panjang · **1.383 ms**

> Sekarang coba yang paling wajar terpikirkan. Query database kita pangkas dari lima belas milidetik jadi tiga. CPU kita gandakan.
>
> Lihat dua batang ini. Atas sebelum, bawah sesudah. Sama saja.
>
> Hemat tujuh belas milidetik dari seribu empat ratus. Pak Andi tidak akan merasakan apa pun.
>
> Mengoptimasi bagian yang bukan penyumbang terbesar tidak menghasilkan apa-apa.

---

## BEAT 7 — 500 orang?
*25 detik · 57 kata*

**LAYAR** `500 ORANG?` · kerumunan bergetar, batang memerah melar ke 4.000 ms

> Tapi ceritanya berubah total begitu Pak Andi tidak sendirian.
>
> Bayangkan lima ratus orang menekan tombol yang sama, di detik yang sama. Jaringannya sama cepatnya. Query-nya masih lima belas milidetik.
>
> Tapi Pak Andi sekarang menunggu empat detik. Tidak ada satu tahap pun yang jadi lebih lambat.
>
> Jadi dari mana dua koma enam detik tambahan itu?

---

## Catatan produksi

**Judul untuk diunggah:** *"Aplikasimu cuma 2% dari waktu tunggu pengguna"* — angka yang melawan intuisi, bukan judul materi. Simpan "System Under Pressure #01" untuk deskripsi.

**Tiga detik pertama menentukan.** Beat 1 dibuka dengan pertanyaan, bukan perkenalan seri. Jangan pakai intro, jangan pakai "halo semuanya".

**Merekam:** tekan `Layar penuh` di grafisnya, lalu rekam layar. Nyalakan `Area aman TikTok` sekali sebelum merekam untuk memastikan tidak ada yang tertutup caption dan tombol — lalu matikan lagi.

**Kalau dibawakan live**, jangan pakai auto-play. Pakai `←` `→` supaya bisa berhenti waktu ada yang bertanya, dan tambahkan bagian "Lensa performance tester" dari dokumen — di kelas ada waktu untuk itu.

**Angkanya bisa diganti.** Kalau tim punya data APM dari sistem sendiri, ganti angka di grafis dengan latency yang benar-benar mereka lihat. Materinya jauh lebih menggigit dengan angka sendiri.
