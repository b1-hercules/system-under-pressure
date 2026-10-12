# SESI 01 — BEAT SHEET (narasi + grafis)

**Judul:** Satu User, Satu Server — *Where Do 1,400 Milliseconds Go?*
**Durasi target:** 154 detik (2:34) · 7 beat
**Rasio:** 9:16 · 1080×1920 · 30 fps
**Grafis:** `sup-hyperframes/sesi-01/` (HyperFrames)
**Pendalaman:** `SESI 01 - Satu User, Satu Server.md`

> **Aturan bahasa (pedoman visual v3):** semua teks di layar English. VO tersedia dua track: Indonesia (`vo/`) dan English (`vo-en/`). Caption ikut bahasa VO. Satu visual master, dua mux audio.

---

## Pembagian video vs dokumen

| Bagian | Video | Dokumen |
|---|---|---|
| Bayangkan jika (skenario) | ✅ | ✅ |
| Apa yang sebenarnya terjadi | ✅ | ✅ |
| Solusi naif yang gagal | ✅ | ✅ |
| Nama resminya | ❌ | ✅ |
| Di dunia kita | ❌ | ✅ |
| Lensa performance tester | ❌ | ✅ |
| Pertanyaan ronde berikutnya | ✅ | ✅ |

Video menanam **satu ide yang mengagetkan**: kode kita cuma 2% dari waktu tunggu pengguna. Dokumen yang mengubahnya jadi keahlian kerja.

---

## Peta waktu

| Beat | Mulai | Durasi | Screen text (EN) | Metrik |
|---|---|---|---|---|
| b0 | 0:00 | 20s | `ONE USER. EMPTY SYSTEM.` | `0 ms` |
| b1 | 0:20 | 23s | `OUR CODE HASN'T RUN YET` | `530 ms` |
| b2 | 0:43 | 22s | `OUR WORK: 30 MS` | `30 ms` |
| b3 | 1:05 | 19s | `DONE` | `1,400 ms` |
| b4 ★ | 1:24 | 25s | `TWO PERCENT` | `2%` |
| b5 | 1:49 | 23s | `OPTIMIZING CHANGES NOTHING` | `1,383 ms` |
| b6 | 2:12 | 22s | `NOW ADD 500 USERS` | `4,000 ms` |

Total **154 detik**.

---

## BEAT 0 — ONE USER, EMPTY SYSTEM
*0:00–0:20 · 20s*

**SCREEN TEXT (EN):**
- Punchline: `ONE USER. EMPTY SYSTEM.`
- Sub: `Zero contention`
- Metric: `0 ms` · label `ELAPSED`
- Nodes: `Phone` → (idle) → `Server`

**VO-ID:**
> Bayangkan cuma ada satu orang di Indonesia yang pakai aplikasi ini. Namanya Pak Andi.
> Dia buka aplikasi, tekan cek status. Tidak ada pengguna lain. Server menganggur total.
> Ini kondisi paling ideal yang bisa dialami sebuah sistem.
> Statusnya muncul. Satu koma empat detik. Ke mana perginya?

**VO-EN:**
> Imagine only one person in the country uses this app. Call him Andi.
> He opens it and taps check status. No other users. The server is completely idle.
> This is the most ideal condition a system can ever be in.
> The status appears. One point four seconds. Where did it go?

**VISUAL:** Ikon phone di atas, ikon server di bawah, jalur kosong di antaranya. Counter `0 ms` besar. Grid bernapas, dust naik. Belum ada request bergerak — ini keadaan diam.

---

## BEAT 1 — OUR CODE HASN'T RUN YET
*0:20–0:43 · 23s*

**SCREEN TEXT (EN):**
- Punchline: `OUR CODE HASN'T RUN YET`
- Sub: `DNS · TCP · TLS`
- Metric: `530 ms` · label `BEFORE OUR CODE`
- Node labels: `DNS Lookup` `120 ms` · `TCP Handshake` `180 ms` · `TLS Handshake` `230 ms`

**VO-ID:**
> Sebelum satu byte pun dikirim, ponsel harus cari alamat servernya dulu. Itu DNS.
> Lalu saling menyapa tiga kali untuk membuka koneksi. Lalu bertukar kunci enkripsi, karena ini data pribadi.
> Lihat angkanya. Lima ratus tiga puluh milidetik sudah habis.
> Dan aplikasi kita belum melihat apa pun. Belum satu baris kode kita yang jalan.

**VO-EN:**
> Before a single byte is sent, the phone has to find the server's address. That's DNS.
> Then a three-way greeting to open the connection. Then an exchange of encryption keys, because this is private data.
> Look at the number. Five hundred thirty milliseconds are already gone.
> And our application hasn't seen anything yet. Not one line of our code has run.

**VISUAL:** Tiga baris handshake muncul berurutan. Titik cahaya **pulang-pergi** (round trip) di tiap baris — wajib bolak-balik, karena itu yang membuat handshake mahal. Counter naik 0 → 530 dengan `snap`.

---

## BEAT 2 — OUR WORK: 30 MS
*0:43–1:05 · 22s*

**SCREEN TEXT (EN):**
- Punchline: `OUR WORK: 30 MS`
- Sub: `Everything we control`
- Metric: `30 ms`
- Node labels: `Web Server` `5 ms` · `App Logic` `10 ms` · `Database` `15 ms`

**VO-ID:**
> Baru sekarang request-nya masuk data center. Web server terima, aplikasi validasi, database dibaca, jawaban disusun.
> Perhatikan tiga kotak yang menyala itu. Itu seluruh pekerjaan kita. Web server, aplikasi, database. Semuanya.
> Tiga puluh milidetik. Lebih cepat dari satu kedipan mata.

**VO-EN:**
> Only now does the request reach the data center. Web server receives, app validates, database is read, response is built.
> Look at those three boxes lighting up. That is all of our work. Web server, app, database. All of it.
> Thirty milliseconds. Faster than a single blink.

**VISUAL:** Tiga node amber menyala berurutan mengikuti titik yang lewat (ripple saat titik tiba). Metrik `30 ms` amber. Kontras: tiga node kita kecil di tengah, sisa layar gelap.

---

## BEAT 3 — DONE
*1:05–1:24 · 19s*

**SCREEN TEXT (EN):**
- Punchline: `DONE`
- Sub: `Full time budget`
- Metric: `1,400 ms`
- Stacked bar segments: `Network 530` · `Ours 30` · `Return 240` · `Device Render 600`

**VO-ID:**
> Jawabannya pulang lewat jaringan yang sama. Lalu ponsel Pak Andi masih harus menggambar layarnya.
> Statusnya muncul. Selesai. Seribu empat ratus milidetik.
> Batang di bawah itu anggaran waktunya, sekarang sudah utuh. Mari lihat siapa punya bagian yang mana.

**VO-EN:**
> The answer travels home through the same network. Then Andi's phone still has to paint the screen.
> The status appears. Done. One thousand four hundred milliseconds.
> That bar at the bottom is the time budget, now complete. Let's see who owns which part.

**VISUAL:** Titik pulang ke atas, phone menyala centang. Stacked bar terisi kiri→kanan dalam 4 segmen berwarna beda. Metrik `1,400 ms`.

---

## BEAT 4 — TWO PERCENT ★
*1:24–1:49 · 25s* · **beat paling penting**

**SCREEN TEXT (EN):**
- Punchline: `TWO PERCENT`
- Sub: `Ours to control`
- Metric: `2%` (raksasa, amber, glow)
- Side labels: `98% NOT OURS` (rose) · `30 / 1,400 ms`

**VO-ID:**
> Ini yang saya mau kalian bawa pulang.
> Dari seribu empat ratus milidetik, yang benar-benar kita kendalikan cuma tiga puluh. Dua persen.
> Sembilan puluh delapan persen sisanya milik jaringan, milik operator, dan milik ponsel Pak Andi sendiri. Kita tidak pegang kendali atas satu pun dari itu.
> Dan ini terjadi waktu sistem benar-benar kosong.

**VO-EN:**
> This is the one thing I want you to take home.
> Out of fourteen hundred milliseconds, what we actually control is thirty. Two percent.
> The other ninety-eight percent belongs to the network, to the carrier, and to Andi's own phone. We hold no control over any of it.
> And this happened while the system was completely empty.

**VISUAL:** Segmen jaringan meredup ke slate gelap, segmen `Ours` tetap amber terang + glow. Metrik `2%` muncul dengan pulse. **Beri jeda satu detik penuh setelah "dua persen" / "two percent"** — jangan dipotong saat mux VO, itu yang bikin angkanya mendarat.

---

## BEAT 5 — OPTIMIZING CHANGES NOTHING
*1:49–2:12 · 23s*

**SCREEN TEXT (EN):**
- Punchline: `OPTIMIZING CHANGES NOTHING`
- Sub: `Query 15 ms → 3 ms`
- Metric: `1,383 ms` · sub `SAVED 17 MS`
- Bar labels: `BEFORE 1,400 ms` · `AFTER 1,383 ms`

**VO-ID:**
> Sekarang coba yang paling wajar terpikirkan. Query database kita pangkas dari lima belas milidetik jadi tiga. CPU kita gandakan.
> Lihat dua batang ini. Atas sebelum, bawah sesudah. Sama saja.
> Hemat tujuh belas milidetik dari seribu empat ratus. Pak Andi tidak akan merasakan apa pun.
> Mengoptimasi bagian yang bukan penyumbang terbesar tidak menghasilkan apa-apa.

**VO-EN:**
> Now try the most obvious fix. Cut the database query from fifteen milliseconds down to three. Double the CPU.
> Look at these two bars. Top is before, bottom is after. The same.
> Seventeen milliseconds saved out of fourteen hundred. Andi will not feel a thing.
> Optimizing something that isn't the biggest contributor produces nothing.

**VISUAL:** Dua batang bersanding, panjangnya nyaris identik — selisihnya sengaja terlihat sia-sia. Metrik `1,383 ms` slate (bukan warna kemenangan). Ini beat "solusi naif yang gagal".

---

## BEAT 6 — NOW ADD 500 USERS
*2:12–2:34 · 22s*

**SCREEN TEXT (EN):**
- Punchline: `NOW ADD 500 USERS`
- Sub: `Nothing got slower`
- Metric: `4,000 ms` (rose)
- Labels: `Network: same` · `Query: still 15 ms` · `Wait: ??? `
- CTA pill: `NEXT · WHERE TIME WAITS`

**VO-ID:**
> Tapi ceritanya berubah total begitu Pak Andi tidak sendirian.
> Bayangkan lima ratus orang menekan tombol yang sama, di detik yang sama. Jaringannya sama cepatnya. Query-nya masih lima belas milidetik.
> Tapi Pak Andi sekarang menunggu empat detik. Tidak ada satu tahap pun yang jadi lebih lambat.
> Jadi dari mana dua koma enam detik tambahan itu? Itu isi sesi berikutnya.

**VO-EN:**
> But the story changes completely once Andi is not alone.
> Imagine five hundred people pressing the same button in the same second. The network is just as fast. The query is still fifteen milliseconds.
> But Andi now waits four seconds. Not a single stage became slower.
> So where do the extra two point six seconds come from? That's the next session.

**VISUAL:** Kerumunan partikel bergetar di sumber, arus titik rose mengalir ke server. Bar melar dari 1,400 ke 4,000 ms dan memerah. Tiga label "tidak berubah" tetap tenang di samping — kontrasnya yang bikin pertanyaannya menggantung. Pill CTA di bawah.

---

## Catatan produksi

**Judul unggah (ID):** *"Aplikasimu cuma 2% dari waktu tunggu pengguna"*
**Judul unggah (EN):** *"Your code is only 2% of what users wait for"*
Nomor seri (`System Under Pressure #01`) masuk deskripsi, bukan judul.

**Tiga detik pertama:** langsung skenario. Tanpa intro, tanpa "halo semuanya", tanpa menyebut nomor sesi.

**Jeda wajib:** satu detik penuh setelah "dua persen" / "two percent" di Beat 4.

**Angka bisa diganti:** kalau tim punya data APM sendiri, ganti 530/30/1400 dengan latency yang benar-benar mereka lihat. Materinya jauh lebih menggigit dengan angka sendiri.

**Output:**
```
renders/sesi-01-id.mp4   ← visual + vo/*.wav      + caption ID
renders/sesi-01-en.mp4   ← visual + vo-en/*.wav   + caption EN
```
