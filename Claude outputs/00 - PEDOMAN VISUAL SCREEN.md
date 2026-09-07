# PEDOMAN VISUAL LAYAR (SYSTEM UNDER PRESSURE)

Pedoman ini mengikat seluruh visual HTML 9:16 (1080x1920) agar bersih, fokus pada motion/diagram, menggunakan ikon visual, dan tidak membebani penonton dengan teks bacaan di TikTok & YouTube Shorts.

---

## 1. Prinsip Utama: Visual Bergerak, Bukan Slide Presentasi

- **Voiceover (Audio):** Membawa 100% narasi, analogi, penjelasan konsep, dan alur cerita. Durasi bebas (2–3 menit per sesi tetap dipertahankan).
- **Layar (Canvas):** Menampilkan simulasi interaktif, aliran paket data, meteran beban, perubahan angka metrik, ikon grafis, dan perbandingan visual.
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

## 3. Standar Ikonografi Layar (Native Vector Icons)

Setiap komponen atau status di layar **wajib menggunakan ikon vektor visual**, bukan hanya kotak polos atau teks. Seluruh ikon digambar native via canvas path (tanpa dependensi file gambar luar).

Katalog acuan: **`Claude outputs/00 - ICON CATALOG.html`** (`icon_catalog.png`).

### Mapping Komponen ke Ikon:
- **Klien / Ponsel:** `ICONS.phone` / `ICONS.user` (menggantikan teks "Pak Andi / Pengguna")
- **DNS / Network Global:** `ICONS.globe` (ikon bola dunia garis bujur/lintang)
- **Web & App Server:** `ICONS.server` (ikon rack blade 3 slot + LED indikator)
- **Database / Storage:** `ICONS.database` (tabung silinder bersusun + glow)
- **CPU / Compute Bound:** `ICONS.cpu` (chip prosesor dengan pin kontak luar)
- **Memori / RAM:** `ICONS.ram` (modul memori dengan notch & golden pin)
- **Utilisasi / Kecepatan:** `ICONS.gauge` (speedometer dial dengan jarum merah)
- **Antrean / Buffer:** `ICONS.queue` (pipa antrean dengan elemen kotak FIFO)
- **Keamanan / TLS:** `ICONS.lock` (gembok enkripsi)
- **Bottleneck / Alert:** `ICONS.warning` (segitiga bahaya dengan tanda seru)
- **Container / Pod:** `ICONS.container` (peti kontainer Docker bergaris rusuk)

---

## 4. Aturan Penggantian Elemen Visual

1. **Ganti Tabel Teks dengan Komparator Visual:**
   - Jangan buat tabel 3 kolom berisi teks deskripsi.
   - Gunakan diagram split (kiri vs kanan) atau stack bar dengan warna pembeda + ikon + angka metrik.

2. **Ganti Daftar/List Sesi dengan Badge/Progress:**
   - Dilarang menulis daftar teks sesi yang panjang di layar.
   - Gunakan bar progress, badge level ringkas, atau ikon gateway.

3. **Safe Zone TikTok / Shorts (1080×1920):**
   - **Atas (0–180px):** Hindari elemen interaktif / teks penting.
   - **Bawah (1520–1920px):** Area tertutup caption, username, dan judul audio TikTok.
   - **Kanan (920–1080px):** Area tombol like, komentar, share.
   - **Zona Visual Utama:** Y: 220px s/d Y: 1480px, X: 100px s/d X: 980px.

---

## 5. Palet Warna Baku (Strict Dark Mode)

- **Latar belakang (Void):** `#090D12` (hitam kebiruan pekat, zero glare)
- **Panel / Kotak:** `#0F1720` dan `#141E28`
- **Garis & Batas:** `#1C2936` dan `#2B3D4F`
- **Aksen Mint (Aliran normal / respons cepat):** `#6EB8A6` (glowing `#6EB8A6`)
- **Aksen Amber (Komputasi lokal / server / DB):** `#D4B78A`
- **Aksen Slate (Jaringan eksternal / network latency):** `#7993A8`
- **Aksen Rose (Bottleneck / saturasi / CPU steal / bahaya):** `#C97373`
