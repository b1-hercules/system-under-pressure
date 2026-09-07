# PEDOMAN VISUAL LAYAR (SYSTEM UNDER PRESSURE)

Pedoman ini mengikat seluruh visual HTML 9:16 (1080x1920) agar bersih, fokus pada motion/diagram, dan tidak membebani penonton dengan teks bacaan.

---

## 1. Prinsip Utama: Visual Bergerak, Bukan Slide Presentasi

- **Voiceover (Audio):** Membawa 100% narasi, analogi, penjelasan konsep, dan alur cerita. Durasi bebas (2–3 menit per sesi tetap dipertahankan).
- **Layar (Canvas):** Menampilkan simulasi interaktif, aliran paket data, meteran beban, perubahan angka metrik, dan perbandingan grafis.
- **Dokumen (Markdown):** Tempat teks lengkap, istilah teknis resmi, rumus, dan arsitektur mendalam.

---

## 2. Aturan Teks di Layar (Strict Screen Text Budget)

| Elemen | Batasan | Contoh yang Benar | Yang Dilarang |
|---|---|---|---|
| **Punchline / Judul Beat** | Maks 3–4 kata (Font 54–68px) | `SERVER BELUM LIHAT APA PUN`, `DIPEREBUTKAN 8 TETANGGA` | Paragraf judul bertingkat 3 baris |
| **Sub-label** | Maks 2–3 kata (Font 24–28px) | `LATENCY JARINGAN`, `OVERCOMMIT RATIO` | Penjelasan definisi konsep |
| **Angka & Satuan** | Sangat besar (Font 80–120px) | `1.400 ms`, `98%`, `38% STEAL`, `4×` | Angka kecil tertimbun tabel |
| **Label Komponen** | 1 kata per node (Font 20–26px) | `DNS`, `WEB`, `APP`, `DB`, `HYPERVISOR` | Deskripsi fungsi di dalam kotak |
| **Paragraf / Teks Narasi** | **0 KATA (DILARANG)** | *(Nol teks paragraf)* | Kotak teks penjelasan cara kerja |

---

## 3. Aturan Penggantian Elemen

1. **Ganti Tabel Teks dengan Komparator Visual:**
   - Jangan buat tabel 3 kolom berisi teks deskripsi.
   - Gunakan diagram split (kiri vs kanan) atau stack bar dengan warna pembeda + angka metrik.

2. **Ganti Daftar/List dengan Simbol & Status:**
   - Hindari menulis daftar sesi / list teks panjang di layar.
   - Tampilkan bar progress atau badge status ikonik.

3. **Safe Zone TikTok / Shorts (1080×1920):**
   - **Atas (0–180px):** Hindari elemen interaktif / teks penting.
   - **Bawah (1520–1920px):** Area tertutup caption, username, dan judul audio TikTok.
   - **Kanan (920–1080px):** Area tombol like, komentar, share.
   - **Zona Visual Utama:** Y: 220px s/d Y: 1480px, X: 100px s/d X: 980px.
