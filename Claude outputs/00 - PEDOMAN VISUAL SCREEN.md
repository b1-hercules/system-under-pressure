# PEDOMAN VISUAL LAYAR — SYSTEM UNDER PRESSURE (v2)

> Revisi: 2026-09-12 — Icon catalog V2 (SVG berwarna), teks visual English, VO Bahasa Indonesia.

Pedoman ini mengikat seluruh visual HyperFrames 9:16 (1080×1920) agar bersih, fokus motion/diagram, menggunakan icon SVG berwarna, dan tidak membebani penonton di TikTok & YouTube Shorts.

---

## 1. Prinsip Utama: Visual Bergerak, Bukan Slide Presentasi

- **Voiceover (Audio):** Menanggung 100% narasi, analogi, penjelasan konsep, dan alur cerita. Bahasa Indonesia. Istilah teknis tetap dalam bahasa Inggris.
- **Layar (Canvas):** Menampilkan simulasi interaktif, aliran data, metrik, icon, dan diagram arsitektur. **Semua teks di layar dalam Bahasa Inggris.**
- **Dokumen (Markdown):** Tempat teks lengkap, istilah teknis resmi, rumus, dan arsitektur mendalam.

---

## 2. Aturan Bahasa

### Teks di Layar → Bahasa Inggris (WAJIB)

| Elemen | Contoh Benar (EN) | Yang Dilarang |
|---|---|---|
| Judul beat / punchline | `EIGHT NEIGHBORS, ONE CPU` | `SERVER BELUM LIHAT APA PUN` |
| Label komponen | `Load Balancer`, `Redis Cache`, `Message Queue` | `Penyeimbang Beban`, `Antrean` |
| Angka & satuan | `1,400 ms`, `98%`, `4× slower` | Teks deskripsi angka berbahasa Indonesia |
| State / status | `SATURATED`, `HEALTHY`, `TIMEOUT` | `Jenuh`, `Sehat`, `Habis Waktu` |
| Tombol navigasi | `NEXT →`, `← PREV` | `Selanjutnya` |

### Narasi Voiceover → Bahasa Indonesia

Semua narasi diucapkan dalam Bahasa Indonesia. Istilah teknis **tidak diterjemahkan** — dipertahankan persis dalam bahasa Inggris:

> Berikut ini adalah istilah yang wajib dipertahankan dalam bentuk aslinya:
> `server`, `service`, `load balancer`, `cache`, `queue`, `pod`, `replica`,
> `timeout`, `fallback`, `circuit breaker`, `retry`, `rate limit`, `deploy`,
> `container`, `cluster`, `node`, `shard`, `partition`, `replication`,
> `throughput`, `latency`, `availability`, `consistency`, `durability`,
> `health check`, `graceful shutdown`, `backpressure`, `idempotent`.

---

## 3. Aturan Teks di Layar (Strict Screen Text Budget)

| Elemen | Batasan | Contoh Benar | Yang Dilarang |
|---|---|---|---|
| **Punchline / Beat Title** | Maks 4–5 kata (Font 72–80px, bold) | `EIGHT NEIGHBORS, ONE CPU` | Judul bertingkat 3 baris |
| **Sub-label** | Maks 3 kata (Font 24–28px) | `Network Latency`, `Overcommit Ratio` | Kalimat penjelasan |
| **Angka & Satuan** | Sangat besar (Font 100–140px) | `1,400 ms`, `98%`, `4×` | Angka kecil tertimbun tabel |
| **Label Komponen** | 1–2 kata per node (Font 20–26px) | `DNS`, `Web Server`, `Redis` | Deskripsi fungsi di dalam kotak |
| **Paragraf / Narasi** | **0 KATA — DILARANG** | *(nol teks paragraf)* | Kotak teks penjelasan cara kerja |

---

## 4. Icon SVG Berwarna (V2 — Menggantikan Path2D)

Icon catalog baru: **`ICON-CATALOG-V2.html`** — 57 SVG berwarna, Apache 2.0, dari `homarr-labs/dashboard-icons`.

### Cara Embed Icon

**Opsi A — Inline SVG (direkomendasikan untuk HyperFrames):**
```html
<!-- Salin SVG code dari ICON-CATALOG-V2.html, paste langsung -->
<div class="icon-wrap">
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="...">...</svg>
</div>
```

**Opsi B — CDN URL (untuk prototyping cepat):**
```html
<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/svg/redis.svg"
     width="48" height="48" />
```

### Mapping Komponen SUP → Icon

| Konsep / Komponen | Icon | CDN Slug |
|---|---|---|
| Web / App Server | Server rack | `server` |
| Database (relasional) | PostgreSQL | `postgresql` |
| Database (dokumen) | MongoDB | `mongodb` |
| Database (relasional alt) | MySQL | `mysql` |
| In-memory Cache | Redis | `redis` |
| Message Queue (heavy) | Kafka | `kafka` |
| Message Queue (classic) | RabbitMQ | `rabbitmq` |
| Message Queue (lightweight) | NATS | `nats` |
| Load Balancer / Reverse Proxy | Nginx | `nginx` |
| Load Balancer (alt) | HAProxy | `haproxy` |
| API Gateway / Edge Proxy | Traefik | `traefik` |
| Service Proxy / Sidecar | Envoy | `envoy` |
| Container Runtime | Docker | `docker` |
| Orchestration | Kubernetes | `kubernetes` |
| Service Mesh | Istio | `istio` |
| Service Discovery | Consul | `consul` |
| Config / Secrets | Vault | `vault` |
| Cluster State Store | etcd | `etcd` |
| Metrics / Monitoring | Prometheus | `prometheus` |
| Dashboarding | Grafana | `grafana` |
| Log Aggregation | Loki | `loki` |
| Distributed Tracing | Jaeger | `jaeger` |
| Error Tracking | Sentry | `sentry` |
| CDN / Edge Network | Cloudflare | `cloudflare` |
| Search Engine | Elasticsearch | `elasticsearch` |
| Object Storage | MinIO | `minio` |
| IaC / Provisioning | Terraform | `terraform` |
| Config Management | Ansible | `ansible` |
| CI/CD | Jenkins | `jenkins` |

### Aturan Ukuran Icon di Canvas

| Konteks | Ukuran |
|---|---|
| Icon utama (hero, node tunggal) | 80×80px |
| Icon dalam flow diagram | 48×48px |
| Icon dalam card / list | 36×36px |
| Icon navigasi / pill | 20×20px |

### Aturan Warna Icon di Dark Background

- Icon SVG berwarna **tidak dimodifikasi** — tampilkan as-is di atas panel `#0F1720`.
- Beri container `border-radius: 10px; background: rgba(255,255,255,0.04)` agar icon "float" di atas dark bg tanpa glare.
- Hindari white-fill icon tanpa background — akan hilang di dark panel.
- Icon dengan warna terlalu terang (putih total/kuning terang): tambahkan `filter: brightness(0.85)`.

---

## 5. Safe Zone TikTok / Shorts (1080×1920)

```
┌─────────────────────────────┐  Y: 0
│  ⚠ AVOID: TikTok username   │  Y: 0–200
├─────────────────────────────┤  Y: 200
│                             │
│   VISUAL UTAMA              │
│   X: 60 – 960               │
│   Y: 200 – 1480             │
│                             │
│               ⚠ AVOID:      │
│               Like / Share  │
│               X: 920–1080   │
├─────────────────────────────┤  Y: 1480
│  ⚠ AVOID: Caption & Audio   │  Y: 1480–1920
└─────────────────────────────┘  Y: 1920
```

**Zona visual aman:** X: `60px` – `960px`, Y: `200px` – `1480px`

---

## 6. Palet Warna Baku (Strict Dark Mode)

| Token | Hex | Penggunaan |
|---|---|---|
| `--bg` | `#090D12` | Background canvas utama (void) |
| `--panel` | `#0F1720` | Card, panel, box background |
| `--panel2` | `#141E28` | Panel secondary / nested |
| `--border` | `#1C2936` | Garis border tipis |
| `--border2` | `#2B3D4F` | Border tebal / separator |
| `--txt` | `#E8E8E8` | Teks utama |
| `--dim` | `#8A9BB0` | Teks sekunder / label dim |
| `--mint` | `#6EB8A6` | Aliran normal, healthy, response cepat |
| `--amber` | `#D4B78A` | Compute lokal, server, DB, warning ringan |
| `--slate` | `#7993A8` | Network, eksternal, latency |
| `--rose` | `#C97373` | Error, bottleneck, saturasi, CPU steal |

**Aturan warna ketat:**
- Background & panel: HARUS gelap — `#090D12` / `#0F1720`. Zero bright fills.
- Warna terang (`--mint`, `--amber`, `--rose`) **hanya** untuk: teks tipografi bold, stroke/border aksen, icon glow, highlight angka metrik.
- Icon SVG berwarna dikecualikan dari aturan ini — tampilkan as-is.

---

## 7. Layout Canvas 9:16 (1080×1920)

### Prinsip Distribusi Vertikal

Konten harus **merentang penuh** dari top ke bottom zona aman (Y:200–Y:1480). Gunakan `justify-content: space-evenly` atau `space-between` — bukan `center` atau `flex-start`.

### Ukuran Font Standar

| Elemen | Font Size | Weight |
|---|---|---|
| Beat title / punchline | `72–80px` | 800 |
| Metric angka besar | `120–140px` | 800 |
| Sub-label / keterangan | `24–28px` | 500 |
| Label node / komponen | `20–24px` | 600 |
| Flow arrow label | `18px` | 500 |
| Navigation pill | `20–22px` | 600 |

### Card / Container

```css
.card {
  width: 960px;           /* hampir full 1080px */
  padding: 40px 48px;
  background: var(--panel);
  border: 1px solid var(--border);
  border-radius: 20px;
}
```

---

## 8. Aturan Animasi (HyperFrames / GSAP)

- Setiap beat memiliki timeline GSAP yang di-register ke `window.__timelines[compositionId]`.
- Durasi per beat: **20–25 detik**. Total sesi: **140–160 detik**.
- Transisi antar beat: `gsap.to({opacity: 0}, {duration: 0.3})` fade out, lalu beat baru fade in.
- Angka metrik: gunakan `gsap.to({textContent: target}, {duration: 1.5, snap: 'textContent'})` untuk counting animation.
- Icon SVG: fade in dari `opacity:0, y:20` ke `opacity:1, y:0` dengan `stagger: 0.08`.

---

## 9. Checklist Sebelum Render

- [ ] Semua teks di layar → Bahasa Inggris
- [ ] Tidak ada teks paragraf / narasi di layar (0 kata narasi)
- [ ] Semua node menggunakan icon SVG dari ICON-CATALOG-V2.html
- [ ] Icon container: `background: rgba(255,255,255,0.04); border-radius: 10px`
- [ ] Layout: `justify-content: space-evenly`, konten merentang Y:200–Y:1480
- [ ] Beat title: min 72px, bold, kontras tinggi di atas dark bg
- [ ] Metrik angka: min 120px, menggunakan warna aksen (`--mint`/`--amber`/`--rose`)
- [ ] Lint HyperFrames: 0 errors sebelum render
- [ ] Render: `--experimental-fast-capture=false` wajib
