# SESI 03 — Antrean Tidak Pernah Bohong
## Beat Sheet: naskah narasi + isyarat grafis · format vertikal 9:16

**Durasi:** 2 menit 35 detik · **Naskah:** 365 kata · **Kecepatan:** ±145 kata/menit  
**Gaya:** Dokumenter teknis ringan, nada percakapan, visual monitor tanda-vital gelap

---

### BEAT 1 — 0:00–0:20 (20 detik) · `mode: clinic`
**Punch:** `KLINIK 1 DOKTER\nPASIEN 6/JAM`  
**Sub:** `Utilisasi 80% → Waktu tunggu 32 menit`  
**Visual:** Klinik sederhana: 1 kotak dokter (stroke Mint), antrean 5 pasien (stroke Crimson), timer 8 menit per pasien. Label: `λ=6/jam, μ=7.5/jam, U=80%`.

---

### BEAT 2 — 0:20–0:42 (22 detik) · `mode: formula`
**Punch:** `RUMUS ANTREAN\nTR = TS / (1 - U)`  
**Sub:** `Service 8 menit jadi total 40 menit`  
**Visual:** Persamaan besar di tengah layar: `T_r = 8 / (1 - 0.8) = 40`. Anotasi panah: `Service Time (8) → Response Time (40)`. Warna Mint untuk service, Crimson untuk response.

---

### BEAT 3 — 0:42–1:05 (23 detik) · `mode: exponential`
**Punch:** `NAIK 9 POIN\nLATENSI 2x LIPAT`  
**Sub:** `80% → 89% utilisasi, 40 → 73 menit`  
**Visual:** Kurva eksponensial naik tajam. Titik Knee Point (75%) diberi marker Mint. Area di atas Knee di-stroke Crimson. Teks: `KURVA EKSPONENSIAL — TIDAK LINEAR`.

---

### BEAT 4 — 1:05–1:28 (23 detik) · `mode: terms`
**Punch:** `ISTILAH YANG HARUS DIHAFAL`  
**Sub:** `Utilisasi, Saturation, Little's Law, Knee, Buckle`  
**Visual:** 5 kartu vertikal, masing-masing stroke warna berbeda: Utilisasi (Mint), Saturation (Crimson), Little's Law (Amber), Knee Point (Slate Blue), Buckle Point (Lavender). Hanya outline & teks.

---

### BEAT 5 — 1:28–1:50 (22 detik) · `mode: mapping`
**Punch:** `KLINIK = SERVER\nPASIEN = REQUEST`  
**Sub:** `DB Pool 100 koneksi, spike 20k req/s`  
**Visual:** Tabel mapping 2 kolom (Klinik ↔ Software). Baris DB Connection Pool diberi highlight Crimson. Rumus Little: `L = λ × R` → `75 = 15000 × 0.005`.

---

### BEAT 6 — 1:50–2:12 (22 detik) · `mode: tester_lens`
**Punch:** `JANGAN PERCAYA\nRATA-RATA`  
**Sub:** `Cari Knee Point via step-load test`  
**Visual:** Checklist 4 poin (stroke Mint, checklist icon). Poin 4: `Saturation ≠ Error` — stroke Crimson, ikon peringatan. Background panel gelap.

---

### BEAT 7 — 2:12–2:35 (23 detik) · `mode: cliffhanger`
**Punch:** `CONCURRENCY ≠\nTHROUGHPUT ≠ LATENCY`  
**Sub:** `Little's Law mengikat ketiganya — Sesi 04`  
**Visual:** Segitiga besar (Little's Law) di tengah: `N = X × R`. Tiap sisi stroke warna berbeda: Concurrency (Mint), Throughput (Amber), Latency (Crimson). Teks penutup: `Sampai jumpa di Sesi 04`.