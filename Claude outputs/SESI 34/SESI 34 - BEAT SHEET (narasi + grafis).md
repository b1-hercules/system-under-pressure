# SESI 34 — Beli Mata atau Rakit Sendiri
## Beat Sheet: naskah narasi + isyarat grafis · format vertikal 9:16

**Durasi:** 2 menit 42 detik · **Naskah:** 380 kata · **Kecepatan:** ±145 kata/menit
**Grafis:** `SESI 34 - SHORT 9-16 (Beli Mata atau Rakit Sendiri).html`
**Pendalaman:** `SESI 34 - Beli Mata atau Rakit Sendiri.md`

---

## Pembagian Tugas

- **Di Video:** insiden sama dua kecepatan, OneAgent tanpa ubah kode, PurePath satu request lintas layanan, Davis AI akar masalah kausal, harga per host per GB, jalur DIY OTel+Prometheus+Loki+Tempo+Grafana, tiga sumbu trade-off, overhead agent & MTTD/MTTR.
- **Di Dokumen:** komparasi tabel lengkap, kapan tiap jalur menang, strategi hibrida, daftar pertanyaan sebelum memilih, uji negatif pipa observability.

> **Aturan Layar TikTok:** Maksimal 3–4 kata judul per beat. Teks layar hanya berupa punchline, angka metrik raksasa, dan ikon vektor native (`ICONS.server`, `ICONS.globe`, `ICONS.database`, `ICONS.gauge`, `ICONS.warning`). Detail cerita 100% dipikul voiceover.

---

## BEAT 1 — Insiden Sama, Dua Kecepatan
*23 detik · 52 kata*

**LAYAR** `10 DETIK vs 40 MENIT` · dua jalur dari gejala yang sama ke akar masalah · **50× LEBIH CEPAT**

> Dua perusahaan menghadapi insiden yang gejalanya persis sama: sistem lambat, tidak ada pesan error jelas.
>
> Yang pertama menemukan akar masalahnya dalam sepuluh detik. Yang kedua butuh empat puluh menit, karena timnya harus menyusun sendiri potongan-potongan bukti.
>
> Bedanya bukan kepintaran timnya. Bedanya alat yang mereka pilih.

---

## BEAT 2 — Menyuntik Diri Tanpa Ubah Kode ★
*25 detik · 56 kata*

**LAYAR** `TANPA UBAH KODE` · satu agen masuk ke dalam layanan tanpa menyentuh baris kode · **0 BARIS KODE**

> Jalur pertama adalah membeli. Ada platform yang menaruh satu agen di setiap host, dan agen itu menyuntikkan alat ukur ke dalam aplikasi secara otomatis.
>
> Engineer tidak menambah satu baris kode pun. Tidak ada rilis ulang, tidak ada proyek instrumentasi berbulan-bulan.
>
> Itu keuntungan terbesarnya — bukan fitur dashboardnya, tapi pekerjaan yang tidak perlu dikerjakan.

---

## BEAT 3 — Satu Request, Seluruh Jejaknya
*24 detik · 54 kata*

**LAYAR** `SATU REQUEST UTUH` · jejak satu request melintasi 12 layanan dalam satu pandangan · **12 LAYANAN**

> Begitu terpasang, sistem itu merekam perjalanan satu request dari ujung ke ujung, melintasi semua layanan yang dia singgahi.
>
> Jadi ketika sesuatu lambat, kamu tidak menebak. Kamu melihat langsung layanan mana yang menahan, seberapa lama, dan sejak kapan.
>
> Ditambah analisis kausal yang menunjuk akar masalah, bukan sekadar mengirim alarm.

---

## BEAT 4 — Bayarnya Mengikuti Pertumbuhan
*23 detik · 52 kata*

**LAYAR** `PER HOST, PER GB` · tagihan naik seiring node dan volume log bertambah · **LINEAR**

> Tapi ada harga yang harus dihitung jujur: biayanya mengikuti jumlah host dan jumlah data yang dikirim.
>
> Artinya setiap node baru dan setiap lonjakan log langsung terasa di tagihan. Makin besar sistemmu, makin besar biayanya.
>
> Dan keluar dari platform itu nanti bukan pekerjaan satu hari.

---

## BEAT 5 — Jalur Rakit Sendiri
*26 detik · 60 kata*

**LAYAR** `RAKIT SENDIRI` · lima komponen terbuka disusun bertumpuk jadi satu jendela · **5 KOMPONEN**

> Jalur kedua adalah merakit sendiri, dari komponen terbuka. Standar instrumentasi untuk menghasilkan data. Penyimpanan metrik. Penyimpanan log. Penyimpanan jejak. Dan satu jendela yang menyatukan semuanya.
>
> Biaya infrastrukturnya jauh lebih murah, dan datanya tetap milikmu sepenuhnya.
>
> Tapi bebannya juga nyata: memasang alat ukurnya dilakukan manual, dan merawat seluruh pipanya jadi pekerjaan timmu sendiri.

---

## BEAT 6 — Tiga Pilihan yang Tidak Bisa Dihindari
*24 detik · 54 kata*

**LAYAR** `TIGA SUMBU KEPUTUSAN` · otomatis vs manual, penuh vs sampel, vendor vs mandiri · **PILIH SATU**

> Pilihannya sebenarnya bukan cepat lawan murah. Ada tiga sumbu.
>
> Pertama, alat ukur dipasang otomatis atau manual? Kedua, rekam semuanya atau cukup sebagian, karena menyimpan semuanya mahal?
>
> Ketiga, mau ada vendor yang bisa dihubungi jam tiga pagi, atau mau mandiri sepenuhnya tanpa tagihan kejutan?

---

## BEAT 7 — Yang Harus Diukur dari Pipa Ini
*23 detik · 52 kata*

**LAYAR** `OVERHEAD & MTTD` · agen diukur saat beban puncak, waktu deteksi turun · **< 2% CPU**

> Dan inilah bagian yang paling sering lupa: pipa penglihatan itu sendiri adalah beban tambahan pada sistem yang sedang diuji.
>
> Jadi ukur dia seperti layanan produksi lain. Berapa CPU dan memorinya saat beban puncak? Berapa lama dia bertahan kalau penyimpanannya mati?
>
> Dan buktikan waktunya benar-benar turun — dengan angka, bukan klaim.
>
> Level 4 selesai. Sekarang kita masuk ke Level 5: hidup-mati pod di OpenShift. Bagaimana kalau aplikasimu sehat, tapi Kubernetes sendiri yang terus membunuhnya? Lanjut ke **Sesi 35 — Probe yang Membunuh Pod Sehat**.
