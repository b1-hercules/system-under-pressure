# SYSTEM UNDER PRESSURE

**Seri pembelajaran sistem berskala besar untuk tim Performance Tester**
Dari satu user di satu server, sampai arsitektur yang menahan jutaan transaksi.

---

## Kenapa seri ini ada

Tim performance tester setiap hari membaca angka: TPS, response time, error rate. Tapi ketika membuka dokumen desain sistem produksi perusahaan mereka, muncul deretan kotak dan panah bernama **HAProxy**, **Redis**, **Envoy**, **read replica**, **CQRS** — dan tidak semua orang di tim punya gambaran yang sama tentang apa fungsinya, kenapa dia ada di situ, dan apa yang terjadi kalau dia hilang.

Seri ini menutup jarak itu.

Bukan dengan menghafal daftar istilah. Tapi dengan membangun ulang sistem itu dari nol — satu masalah pada satu waktu — sampai setiap komponen muncul sebagai **jawaban dari rasa sakit yang sudah kita rasakan sendiri**.

Kalau seri ini berhasil, seorang anggota tim yang membuka design doc tidak lagi bertanya *"HAProxy itu apa?"* melainkan *"kenapa mereka pakai least-connection di sini, padahal koneksinya long-lived?"*

---

## Prinsip penyusunan

**1. Setiap komponen adalah jawaban, bukan istilah.**
Redis tidak diperkenalkan di bab "Redis". Redis muncul di Sesi 12 ketika kita sudah punya tiga server, dan sadar bahwa session user yang disimpan di memori server A membuat user ter-logout ketika request-nya jatuh ke server B. Baru setelah masalahnya terasa, namanya disebut.

**2. Semuanya dimulai dari "bagaimana jika" dan "bayangkan jika".**
Setiap sesi dibuka dengan skenario, bukan definisi. Otak mengingat cerita jauh lebih lama daripada bullet point.

**3. Tidak ada koding.**
Seri ini tentang cara berpikir soal sistem, bukan cara membangunnya. Tidak ada satu pun baris kode yang perlu ditulis peserta. Yang dilatih adalah kemampuan **membaca arsitektur dan menebak di mana dia akan patah**.

**4. Selalu kembali ke lensa performance tester.**
Setiap sesi ditutup dengan: *"kalau kamu menguji sistem yang punya komponen ini, angka apa yang harus kamu minta, dan skenario apa yang harus kamu buat?"*

**5. Sistem tidak mati karena satu hal.**
Tema besar yang diulang sepanjang seri: sistem berskala besar jarang tumbang karena komponen yang paling lemah. Dia tumbang karena **komponen kuat yang diperkuat, lalu memindahkan tekanan ke komponen lain yang tidak ikut diperkuat.** Pods di-scale, database yang tumbang. Itu bukan kecelakaan — itu pola.

---

## Bahasa & bentuk output (ringkas — detail di pedoman visual)

Satu visual master per sesi, dua track audio.

- **Semua teks yang tampil di layar, gambar, dan peraga: Bahasa Inggris.** Tanpa pengecualian.
- **Voiceover: Bahasa Indonesia ATAU Bahasa Inggris**, dipilih per render. Caption dan metadata upload mengikuti bahasa VO.
- **Dokumen ini, dokumen sesi, dan beat sheet: Bahasa Indonesia**, istilah teknis tetap Inggris.

Tiga file per sesi (di `Claude outputs/SESI NN/`):

```
SESI NN - <judul>.md                          ← dokumen lengkap 7 bagian
SESI NN - BEAT SHEET (narasi + grafis).md     ← SCREEN TEXT (EN) + VO-ID + VO-EN per beat
SESI NN - SHORT 9-16 (<judul>).html           ← grafis vertikal 1080×1920
```

Video hanya membawa 4 dari 7 bagian: skenario → mekanisme → solusi naif yang gagal → cliffhanger. Bagian "Nama resminya", "Di dunia kita", dan "Lensa performance tester" tinggal di dokumen lengkap.

Aturan visual, palet, safe zone, durasi, dan animasi: **`00 - PEDOMAN VISUAL SCREEN.md`** — itu yang menang kalau ada bentrokan.

---

## Peta seri: 6 level, 38 sesi

| Level | Judul | Sesi | Pertanyaan besar yang dijawab |
|---|---|---|---|
| **0** | Membaca Tekanan | 1–6 | Apa sebenarnya yang habis ketika sistem "lambat"? |
| **1** | Menggandakan Mesin | 7–15 | Kalau satu server tidak cukup, apa harga dari "banyak server" — dan siapa/apa yang sebenarnya menggandakannya? |
| **2** | Database adalah Leher Botol | 16–21 | Kenapa menambah pods justru membunuh sistem? |
| **3** | Sistem yang Saling Bergantung | 22–31 | Bagaimana ratusan layanan bisa gagal bersamaan — dan bagaimana mencegahnya? |
| **4** | Mata yang Tak Pernah Tidur | 32–34 | Kalau sistem sudah bisa bicara, siapa yang mengangkut, menyimpan, dan menampilkan isi pembicaraannya? |
| **5** | Hidup-Mati Pod di OpenShift | 35–38 | Di mana pod ditempatkan, kapan dia dianggap hidup, berapa koneksi yang dia bawa, dan bagaimana dia mati tanpa error? |

---

# LEVEL 0 — MEMBACA TEKANAN
*Sesi 1–6 · Membangun bahasa bersama sebelum bicara komponen*

Di level ini belum ada Redis, belum ada load balancer. Kita hanya punya satu server, dan kita belajar melihat apa yang sebenarnya terjadi di dalamnya. Tanpa level ini, semua komponen di level berikutnya cuma jadi hafalan.

### Sesi 1 — Satu User, Satu Server
> *Bayangkan jika hanya ada satu orang di dunia yang memakai aplikasi ini, dan kamu bisa mengikuti request-nya seperti mengikuti satu tetes air dari keran sampai ke laut.*

Anatomi lengkap satu request: dari jari menyentuh layar, DNS, koneksi TCP, TLS handshake, web server, application thread, query database, dan kembali. Di mana waktunya habis, dan mana yang sebenarnya bukan salah aplikasi.

**Istilah yang akan dikenali:** request lifecycle, round trip, handshake, thread, connection.

### Sesi 2 — Ke Mana Waktu Pergi
> *Bagaimana jika query database kamu 20ms, aplikasi memproses 30ms, tapi user merasakan 3 detik? Ke mana 2.950ms sisanya pergi?*

Memecah response time menjadi komponennya: network time, service time, dan yang paling sering diabaikan — **waiting time**. Kenapa "cepat di lab, lambat di produksi" hampir selalu soal antrean, bukan soal kode.

**Istilah yang akan dikenali:** latency vs response time, service time, queue time, tail latency.

### Sesi 3 — Antrean Tidak Pernah Bohong
> *Bagaimana jika CPU server baru terpakai 80%, tapi user sudah mengeluh sistem lambat? Apakah kita masih punya sisa 20%?*

Teori antrean secara intuitif. Kenapa response time tidak naik secara garis lurus, tapi meledak setelah titik tertentu. Little's Law sebagai alat hitung sederhana yang bisa dipakai setiap hari.

**Istilah yang akan dikenali:** utilization, saturation, queue depth, Little's Law, knee point.

### Sesi 4 — Tiga Angka yang Sering Tertukar
> *Bagaimana jika kita menaikkan jumlah virtual user di script, tapi TPS tidak naik sama sekali? Apa artinya?*

Throughput, concurrency, dan response time — hubungan segitiga di antara ketiganya. Membaca kurva load test: fase linear, knee, dan buckle. Kenapa menambah VU setelah titik jenuh justru menurunkan throughput.

**Istilah yang akan dikenali:** throughput, TPS/RPS, concurrency, virtual user, buckle point, think time.

### Sesi 5 — Yang Sebenarnya Habis
> *Bayangkan jika sistem punya lemari dengan enam laci, dan sistem berhenti bekerja begitu SATU laci kosong — walaupun lima laci lainnya masih penuh.*

Enam sumber daya yang bisa habis: CPU, memori, disk I/O, network, file descriptor, dan connection/thread pool. Setiap insiden performa di dunia nyata adalah salah satu dari ini. Cara mengenali gejalanya dari luar.

**Istilah yang akan dikenali:** resource saturation, thread pool exhaustion, connection pool, file descriptor limit, GC pause.

### Sesi 6 — Hukum yang Membatasi Segalanya
> *Bagaimana jika kita menambah server dari 10 jadi 20, tapi kapasitas hanya naik 40%? Dan bagaimana jika dari 20 jadi 40, kapasitasnya justru TURUN?*

Amdahl's Law dan Universal Scalability Law — dijelaskan tanpa matematika berat. Dua musuh scaling: **contention** (antre di sumber daya bersama) dan **coherency** (biaya menjaga semua node tetap sepakat). Ini fondasi untuk memahami seluruh Level 2.

**Istilah yang akan dikenali:** Amdahl's Law, USL, contention, coherency, serial fraction, diminishing return.

---

# LEVEL 1 — MENGGANDAKAN MESIN
*Sesi 7–15 · Semua masalah yang lahir dari kata "banyak"*

Level ini dulu 6 sesi, sekarang 9 — diperluas ke dua ujung. Di ujung awal, mundur satu langkah untuk bertanya apa sebenarnya "satu server" itu (VM, container, atau bare metal) sebelum bicara menggandakannya. Di ujung akhir, majunya sampai ke lintas gedung/wilayah (GTM/LTM, co-location) dan ke robot yang menggandakan mesin itu tanpa campur tangan manusia (orkestrasi container). Di tengahnya, komponen infrastruktur pertama muncul di dokumen desain: load balancer, reverse proxy, dan Redis.

### Sesi 7 — Server yang Kamu Pesan, Bukan yang Kamu Dapat
> *Bagaimana jika "satu server" yang kamu sewa ternyata berbagi prosesor fisik yang sama dengan sepuluh penyewa lain yang tidak pernah kamu temui?*

Sebelum bicara menggandakan server, dulu dari apa sebenarnya server itu tersusun. Bare metal (mesin fisik utuh, tidak dibagi siapa pun), virtual machine (satu mesin fisik dipotong hypervisor jadi banyak mesin virtual), dan container (banyak proses berbagi satu kernel OS yang sama, isolasi lebih tipis tapi jauh lebih ringan dan cepat dinyalakan). Kenapa provider bisa menjual lebih banyak vCPU daripada core fisik yang benar-benar ada — **overcommit** — dan apa yang terjadi begitu asumsi "tidak semua tenant sibuk bersamaan" itu salah.

**Istilah yang akan dikenali:** bare metal, hypervisor, virtual machine, container, kernel namespace, cgroups, overcommit, noisy neighbor.

### Sesi 8 — Membesarkan atau Memperbanyak
> *Bagaimana jika kita tinggal beli server yang dua kali lebih besar? Sampai kapan trik itu bisa dipakai?*

Scale up vs scale out — **vertical scaling** dan **horizontal scaling**. Batas fisik dan ekonomi dari mesin tunggal. Kenapa vertikal selalu terasa lebih mudah tapi selalu berakhir. Dan kenapa horizontal itu murah di hardware tapi mahal di kompleksitas.

**Istilah yang akan dikenali:** vertical scaling, horizontal scaling, commodity hardware, node, replica, pod.

### Sesi 9 — Kalau Ada Dua Server, Siapa yang Menentukan?
> *Bayangkan jika ada dua loket layanan yang sama persis, dan seorang petugas berdiri di depan mengarahkan pengunjung. Bagaimana petugas itu memilih?*

**HAProxy** dan konsep load balancer. Algoritma pemilihan: round robin, weighted, least connection, source hashing — dan kapan tiap algoritma justru salah. Health check: bagaimana LB tahu satu server sudah sakit, dan apa yang terjadi kalau health check-nya terlalu dangkal.

**Istilah yang akan dikenali:** load balancer, HAProxy, backend pool, round robin, least connection, health check, drain, virtual IP.

### Sesi 10 — Layer 4 dan Layer 7
> *Bagaimana jika satpam tadi hanya boleh melihat baju pengunjung, tanpa boleh bertanya keperluannya? Apa yang jadi lebih cepat, dan apa yang jadi mustahil?*

Perbedaan LB yang bekerja di level koneksi (L4) dan di level HTTP (L7). Routing berbasis path dan header. TLS termination dan konsekuensinya. Sticky session: kenapa dia menyelamatkan di jangka pendek dan menghukum di jangka panjang.

**Istilah yang akan dikenali:** L4/L7, TCP passthrough, TLS termination, SSL offloading, sticky session, session affinity, path-based routing.

### Sesi 11 — Satu Pintu untuk Semua
> *Bagaimana jika ada satu pengunjung yang mengisi formulir sangat lambat, dan petugas harus menunggu dia selesai sebelum melayani orang lain?*

Reverse proxy (Nginx dan sejenisnya) dan apa bedanya dengan load balancer — dua peran yang sering berada di satu produk. Request/response buffering, dan bagaimana klien lambat bisa menghabiskan thread aplikasi. Static offload, compression, dan rate limiting sebagai lapisan pertahanan pertama.

**Istilah yang akan dikenali:** reverse proxy, forward proxy, buffering, keep-alive, slow client, rate limiting, edge.

### Sesi 12 — Stateless adalah Syarat
> *Bayangkan jika kamu login di loket 1, lalu pindah ke loket 2 dan mereka tidak mengenalimu sama sekali. Siapa yang salah — kamu, atau desain loketnya?*

Di sesi inilah **Redis** akhirnya muncul — bukan sebagai "database in-memory", tapi sebagai jawaban atas satu masalah konkret: state yang menempel di satu server membuat horizontal scaling mustahil. Session store terpusat, distributed lock, dan apa artinya "stateless" bagi orang yang membaca design doc.

**Istilah yang akan dikenali:** stateless, shared state, session store, Redis, distributed lock, idempotency.

### Sesi 13 — Semua Server Hidup, Sistem Tetap Mati
> *Bagaimana jika kita punya 10 server aplikasi, tapi semuanya lewat satu perangkat yang tidak punya kembaran?*

Single point of failure dan konsep high availability. Active-active vs active-passive. Failover, failback, dan split brain. Kenapa redundansi tanpa uji failover hanyalah asumsi.

**Istilah yang akan dikenali:** SPOF, HA, active-active, active-passive, failover, split brain, quorum, RTO/RPO.

### Sesi 14 — Ketika Satu Gedung Tidak Cukup
> *Bagaimana jika seluruh gedung yang menampung sistem kita padam bersamaan — dan ternyata cadangan yang tadi menyelamatkan kita di Sesi 13 ada di gedung yang sama?*

Semua yang dibahas sejak Sesi 9 bekerja di dalam satu gedung — itu **LTM (Local Traffic Manager)**. Sesi ini naik satu lapis: **GTM (Global Traffic Manager) / GSLB**, DNS yang mengarahkan pengguna ke gedung atau wilayah yang tepat berdasarkan lokasi, kesehatan, dan latency. **Co-location** dan **availability zone** sebagai satuan kegagalan fisik yang sebenarnya — listrik, jaringan, dan pendingin sendiri-sendiri. Kenapa "kita punya dua data center" tidak otomatis berarti tahan bencana, kalau keduanya diam-diam berbagi satu titik gagal yang sama (provider DNS yang sama, upstream jaringan yang sama).

**Istilah yang akan dikenali:** GTM/GSLB, LTM, co-location, availability zone, region, anycast, DNS-based failover, multi-DC replication lag.

### Sesi 15 — Robot yang Menjaga Pod Tetap Hidup
> *Bagaimana jika pod yang mati jam tiga pagi sudah digantikan sebelum satu orang pun sempat terbangun?*

**Kubernetes/OCP** dan orkestrasi container — jawaban atas pertanyaan yang sejak Sesi 8 belum pernah dijawab: siapa sebenarnya yang menggandakan dan menjaga mesin-mesin ini. Pod sebagai unit terkecil, **ReplicaSet** yang menjaga jumlahnya tetap sesuai target, **HPA** yang menambah/mengurangi pod berdasarkan beban, **requests/limits** sebagai kontrak sumber daya (bukan jaminan), dan **liveness/readiness probe** sebagai cara platform tahu satu pod itu sehat atau siap menerima trafik. Sesi ini sengaja ditutup, bukan dengan solusi — tapi dengan pertanyaan yang menyeret kita langsung ke Level 2: kalau menambah pod semudah menekan satu angka, apa yang menahan kita menambahnya tanpa batas?

**Istilah yang akan dikenali:** pod, container orchestration, ReplicaSet, Deployment, HPA, requests/limits, liveness probe, readiness probe, node, scheduler.

---

# LEVEL 2 — DATABASE ADALAH LEHER BOTOL
*Sesi 16–21 · Inti dari seri ini*

Level ini menjawab pertanyaan yang paling sering muncul di ruang war room: **"pods sudah ditambah, kenapa masih lambat?"** Jawabannya hampir selalu ada di lapisan data.

### Sesi 16 — Pods Naik, Database Tumbang
> *Bagaimana jika menambah 50 pod justru membuat sistem lebih lambat daripada sebelum ditambah?*

Sesi paling penting di seluruh seri — dan sekarang datang tepat setelah Sesi 15, jadi kata "pod" sudah bukan istilah asing lagi. Aritmatika sederhana yang sering dilupakan: 100 pod × 20 koneksi = 2.000 koneksi ke database yang hanya sanggup melayani 300. Kenapa database punya batas yang tidak bisa dinaikkan dengan CPU. Lock contention, buffer pool, dan checkpoint I/O. Pola "memindahkan bottleneck", bukan menghilangkannya.

**Istilah yang akan dikenali:** connection storm, max_connections, lock contention, buffer pool, IOPS, bottleneck shifting.

### Sesi 17 — Penjaga Pintu Database
> *Bayangkan jika 2.000 orang ingin bicara dengan satu petugas, dan kita menaruh resepsionis yang hanya memperbolehkan 100 orang masuk sekaligus. Apakah 1.900 sisanya jadi lebih lambat — atau justru semuanya jadi lebih cepat?*

**SQL proxy / connection pooler** (PgBouncer, ProxySQL, dan sejenisnya). Session pooling vs transaction pooling dan jebakannya. Kenapa membatasi koneksi justru menaikkan throughput total — konsekuensi langsung dari Sesi 3.

**Istilah yang akan dikenali:** connection pooling, PgBouncer/ProxySQL, transaction pooling, admission control, queueing at the gate.

### Sesi 18 — Membaca Jauh Lebih Sering daripada Menulis
> *Bagaimana jika 95% beban database ternyata hanya orang yang mengecek status, bukan orang yang mengubah datanya?*

Read replica dan pemisahan beban baca. Replication lag: kenapa data yang baru saja berubah bisa terlihat lama. Read-your-own-write problem dan cara arsitek menghindarinya. Kapan replica menolong, dan kapan dia justru menyembunyikan masalah.

**Istilah yang akan dikenali:** read replica, primary/standby, replication lag, eventual consistency, read-after-write, async vs sync replication.

### Sesi 19 — Menunda Pertanyaan ke Database
> *Bagaimana jika 10.000 orang menanyakan hal yang sama persis dalam satu detik — dan kita menanyakannya ke database 10.000 kali?*

**Redis kembali, kali ini sebagai cache.** Pola cache-aside. TTL dan invalidasi. Hit ratio dan cara menghitung dampaknya. Lalu tiga cara cache membunuh sistem: cache stampede, hot key, dan cache yang tiba-tiba kosong saat restart.

**Istilah yang akan dikenali:** cache-aside, write-through, TTL, cache hit ratio, cache stampede/thundering herd, hot key, cache warming.

### Sesi 20 — Kalau Satu Database Tidak Cukup
> *Bayangkan jika satu buku besar sudah terlalu tebal untuk dibolak-balik, lalu kita membaginya jadi sepuluh buku berdasarkan huruf awal nama pelanggan. Apa yang jadi mudah, dan apa yang jadi mimpi buruk?*

Partitioning dan sharding. Memilih shard key dan akibat memilih yang salah (hot shard). Kenapa query lintas shard mahal. Distributed transaction dan pola saga — dikenalkan sebagai konsep, bukan implementasi.

**Istilah yang akan dikenali:** partitioning, sharding, shard key, hot shard, cross-shard query, 2PC, saga.

### Sesi 21 — Memisahkan Jalur Baca dan Jalur Tulis
> *Bagaimana jika bentuk data yang paling efisien untuk menyimpan transaksi ternyata bentuk yang paling buruk untuk menampilkan riwayat transaksinya?*

**CQRS** — kenapa model tulis dan model baca dipisah. Materialized view dan denormalisasi yang disengaja. Harga yang dibayar: eventual consistency dan kompleksitas operasional. Kapan CQRS masuk akal, dan kapan dia hanya menambah masalah.

**Istilah yang akan dikenali:** CQRS, command vs query, write model, read model, projection, materialized view, event sourcing (sekilas).

---

# LEVEL 3 — SISTEM YANG SALING BERGANTUNG
*Sesi 22–31 · Ketika ada ratusan layanan, dan semuanya bisa gagal bersamaan*

Level ini adalah dunia produksi berskala besar yang sebenarnya: banyak layanan, banyak tim, banyak jalur, dan kegagalan yang menular.

### Sesi 22 — Ketika Layanan Dipecah
> *Bagaimana jika satu tim tidak bisa rilis karena harus menunggu sebelas tim lain selesai?*

Dari monolith ke banyak layanan. Peran **ESB** dan **API Gateway** — apa bedanya, dan kenapa keduanya sering jadi titik tekanan baru. Chatty communication: satu request user yang diam-diam menjadi tiga puluh panggilan internal. Fan-out dan efeknya pada latency.

**Istilah yang akan dikenali:** monolith, microservice, ESB, API gateway, north-south vs east-west traffic, fan-out, chattiness.

### Sesi 23 — Bahasa yang Dipakai Layanan untuk Bicara
> *Bagaimana jika satu layanan cuma butuh balasan satu angka, tapi yang dikirim balik adalah seluruh isi baris data yang tidak dia perlukan — sementara layanan lain di sebelahnya harus memanggil tiga kali cuma untuk mengumpulkan data yang seharusnya bisa diminta sekaligus?*

Sekarang setelah tahu layanan-layanan ini terpecah (Sesi 22), pertanyaan berikutnya: dengan bahasa apa mereka saling bicara. **REST** — sederhana, berbasis resource dan HTTP verb, tapi rawan over-fetching/under-fetching. **gRPC** — kontrak ketat lewat schema (protobuf), biner dan cepat, mendukung streaming, tapi lebih sulit di-debug manusia dan butuh HTTP/2. **GraphQL** — klien yang menentukan bentuk balasannya sendiri, menghapus over-fetching, tapi memindahkan kerumitan query ke satu titik (resolver) yang bisa diam-diam mahal. Bukan soal mana yang "terbaik" — soal trade-off yang harus dikenali begitu melihat pilihan protokol di design doc.

**Istilah yang akan dikenali:** REST, gRPC, GraphQL, over-fetching/under-fetching, schema/contract (protobuf), HTTP/2, streaming RPC, resolver, N+1 query.

### Sesi 24 — Lalu Lintas Antar Layanan
> *Bayangkan jika setiap layanan punya sopir pribadi yang tahu jalan mana yang macet, kapan harus putar balik, dan kapan harus berhenti mencoba.*

**Envoy** dan konsep service mesh / sidecar. Retry, timeout, circuit breaker, dan outlier detection — dijelaskan sebagai perilaku, bukan konfigurasi. mTLS antar layanan. Kenapa observability antar service jauh lebih sulit daripada di monolith.

**Istilah yang akan dikenali:** Envoy, sidecar, service mesh, data plane vs control plane, circuit breaker, outlier detection, mTLS.

### Sesi 25 — Efek Domino: Cascading Failure, Timeout, & Circuit Breaker
> *Bagaimana jika satu layanan kecil yang melambat sepuluh detik menyedot seluruh connection pool dan worker thread di dua puluh server di atasnya, lalu meruntuhkan seluruh platform dalam waktu kurang dari dua menit?*

Bagaimana kegagalan menular ke atas, bukan ke bawah. Thread dan connection pool yang habis karena menunggu, bukan karena sibuk. Timeout yang tidak dipasang (atau dipasang terlalu panjang) sebagai penyebab paling sering. Penawarnya: circuit breaker yang berhenti mencoba, bulkhead yang mengurung kerusakan, load shedding, dan degradasi anggun. Sesi ini mengubah cara tim mendesain skenario uji negatif.

**Istilah yang akan dikenali:** cascading failure, timeout, circuit breaker (closed/open/half-open), bulkhead, load shedding, graceful degradation, thread pool exhaustion, fail fast.

### Sesi 26 — Ketika Semua Mencoba Lagi: Retry Storm, Backoff, & Jitter
> *Bagaimana jika niat baik aplikasi di sepuluh ribu ponsel untuk "mencoba kembali" secara serentak justru membunuh server yang baru selesai restart — mengubah pemadaman sepuluh detik menjadi bencana tiga jam?*

Kelanjutan langsung Sesi 25: setelah sistem terlindungi dari kegagalan yang menular, masalah berikutnya justru datang dari klien yang berusaha menolong. Retry naif sebagai pengganda beban. Thundering herd saat layanan kembali hidup. Exponential backoff, jitter, dan retry budget sebagai penawar. Kenapa retry di setiap lapis (klien, gateway, service) berlipat jadi puluhan kali beban asli.

**Istilah yang akan dikenali:** retry storm, thundering herd, exponential backoff, jitter, retry budget, retry amplification, backpressure, idempotent retry.

### Sesi 27 — Antrean sebagai Peredam Kejut
> *Bagaimana jika pengguna tidak perlu menunggu notifikasi terkirim untuk tahu bahwa pesanannya berhasil diproses?*

Message queue dan arsitektur event-driven. Sinkron vs asinkron: apa yang boleh ditunda dan apa yang tidak. Queue sebagai buffer terhadap lonjakan beban — dan queue sebagai tempat masalah bersembunyi (lag, backlog, poison message). Konsekuensi bagi cara kita mengukur "selesai". Dua model dikontraskan berdampingan, bukan sebagai sesi terpisah: **Kafka** sebagai log — pesan tersusun di partition dengan offset, bisa dibaca ulang, banyak consumer independen membaca log yang sama; **RabbitMQ** sebagai broker klasik — pesan dikirim lewat exchange dan routing key, begitu di-ack pesan itu hilang dari antrean. Kapan "antrean" berarti log yang bisa diputar ulang, dan kapan dia berarti kotak surat yang begitu dibuka isinya kosong.

**Istilah yang akan dikenali:** message queue, Kafka, RabbitMQ, broker vs log, exchange/routing key, producer/consumer, consumer lag, at-least-once, idempotent consumer, dead letter queue.

### Sesi 28 — Satu Pintu yang Terlalu Populer: Rate Limiting
> *Bagaimana jika satu pengguna yang request-nya datang 10.000 kali per menit bisa menghabiskan seluruh kapasitas yang sebenarnya milik ribuan pengguna lain?*

**Token Bucket** dan **Leaky Bucket** sebagai mekanisme pembatasan laju yang berbeda perilakunya. Sliding window vs fixed window: mengapa fixed window bisa dijebol di batas menit. Bagaimana rate limiter yang salah ditempatkan tidak melindungi—di klien, di edge, atau di sisi database. Pengaruh terhadap desain uji: cara mengukur apakah limitnya cukup dan apakah responsnya benar saat dilanggar.

**Istilah yang akan dikenali:** rate limiting, token bucket, leaky bucket, sliding window, throttle, 429 Too Many Requests, burst allowance.

### Sesi 29 — Menembak Server Sendiri: Load & Chaos Testing
> *Bagaimana jika kita baru tahu batas kapasitas sistem saat pengguna nyata yang merasakannya, bukan saat kita yang mengujinya?*

**k6** sebagai tool pengujian beban berbasis kode: virtual users, ramp-up, threshold, dan check. Perbedaan load test, stress test, soak test, dan spike test — dan kapan masing-masing dipakai. **Chaos engineering**: mematikan pod, memperlambat jaringan, menghabiskan disk — bukan untuk merusak, tapi untuk membuktikan sistem sudah punya cadangan yang dibutuhkan. Kenapa setiap perubahan arsitektur butuh satu siklus uji lengkap sebelum ke produksi.

**Istilah yang akan dikenali:** k6, virtual user, ramp-up, threshold, load test, stress test, soak test, spike test, chaos monkey, fault injection, steady state hypothesis.

### Sesi 30 — Rata-Rata Menipu: Observability Tiga Pilar
> *Bagaimana jika rata-rata response time 200ms, tapi 1 dari 100 pengguna menunggu 9 detik? Apakah dashboard kita akan memberi tahu?*

Observability: metric, log, dan trace. Kenapa rata-rata menipu dan persentil (p95, p99) adalah bahasa yang benar. Metode RED dan USE untuk membaca dashboard sistem yang belum pernah kita lihat. **OpenTelemetry** sebagai standar pengiriman sinyal lintas bahasa dan vendor. SLI, SLO, dan error budget sebagai jembatan antara tim performa dan bisnis. Skenario insiden nyata: CPU hijau, pengguna beku — bagaimana trace mengungkap apa yang metric sembunyikan.

**Istilah yang akan dikenali:** observability, metric/log/trace, distributed tracing, p50/p95/p99, RED method, USE method, OpenTelemetry, SLI/SLO, error budget, MTTD/MTTR.

### Sesi 31 — Membaca Design Doc Seperti Orang Dalam
> *Bayangkan jika kamu diberi satu diagram arsitektur yang belum pernah kamu lihat, dan hanya punya 15 menit untuk menemukan di mana dia akan patah.*

Sesi sintesis Level 3. Membedah satu arsitektur berlapis dari ujung ke ujung dan menandai setiap titik tekanan. Capacity planning: menghitung kebutuhan dari angka bisnis, bukan dari tebakan. Cell-based architecture sebagai bulkhead tingkat sistem. Ditutup dengan **daftar pertanyaan baku** yang harus diajukan seorang performance tester pada setiap dokumen desain yang mendarat di mejanya.

**Istilah yang akan dikenali:** capacity planning, headroom, cell-based architecture, blast radius, chaos engineering, peak factor.

---

# LEVEL 4 — MATA YANG TAK PERNAH TIDUR
*Sesi 32–34 · Dari "log itu penting" sampai log benar-benar bisa dibaca saat insiden*

Level 3 menutup dengan observability sebagai konsep: metric, log, trace, p95/p99, SLI/SLO. Tapi konsep itu tidak mengangkut dirinya sendiri. Level ini menjawab pertanyaan yang selalu muncul begitu tim benar-benar memasangnya: **siapa yang mengambil log dari container, lewat mana dia bepergian, di mana dia disimpan, berapa harganya, dan siapa yang menampilkannya saat jam tiga pagi.**

### Sesi 32 — Pipa yang Tak Terlihat
> *Bagaimana jika aplikasi sudah menulis log dengan benar, tapi saat insiden tiba, log dari pod yang sudah mati ikut hilang bersamanya — dan tidak ada satu orang pun yang tahu file itu pernah ada?*

**Sidecar** sebagai pola, bukan produk: kontainer pendamping yang mengambil alih satu tanggung jawab — log, proxy trafik, atau pemburu serangan — supaya kontainer utama tetap fokus. Kenapa log diambil dari **stdout** dan bukan dari file di dalam pod, dan apa yang terjadi pada log begitu pod dibunuh. Tiga pola penempatan yang berbeda konsekuensinya: **sidecar** (satu per pod, isolasi bersih, boros), **DaemonSet / node agent** (satu per node, hemat, tapi berbagi sumber daya), dan **library langsung di aplikasi** (paling hemat, tapi mencampur urusan bisnis dengan pipa log). Lalu alatnya: **Fluent Bit** sebagai forwarder ringan di tepi (~1 MB, hemat RAM, cocok di node), **Fluentd** sebagai aggregator di tengah (plugin ratusan, kaya transformasi, lebih berat). Kegagalan yang senyap: buffer penuh, log dibuang, multi-line log yang pecah jadi puluhan baris terpisah.

**Istilah yang akan dikenali:** sidecar, DaemonSet, node agent, stdout/stderr, log driver, Fluent Bit, Fluentd, forwarder vs aggregator, buffer, flush interval, multiline parser, backpressure, log loss.

### Sesi 33 — Harga Sebuah Index
> *Bagaimana jika menyimpan satu log lebih mahal daripada menjalankan satu transaksi bisnis — dan tim baru sadar setelah tagihan bulan ketiga datang?*

Log sudah lengkap sampai titik ini, tapi masih tersebar. Sekarang harus **disimpan supaya bisa dicari dalam hitungan detik**, dan di situlah harga sebenarnya muncul. **Elasticsearch**: inverted index, shard dan replica, dan **mapping explosion**. **ILM**: hot, warm, cold, delete — kenapa disk watermark yang terlewat akan membuat index tiba-tiba **read-only**, yang efeknya bukan cuma "log tidak bisa dibaca" tapi "aplikasi ikut gagal menulis log". **Kibana**: Discover, dashboard, dan saved search. Berapa lama log harus disimpan, dan apa yang sebenarnya dibeli dari retensi yang panjang.

**Istilah yang akan dikenali:** Elasticsearch, inverted index, shard, replica, mapping explosion, index template, ILM, hot-warm-cold, disk watermark, read-only index, Kibana, Discover, ELK vs EFK.

### Sesi 34 — Beli Mata atau Rakit Sendiri
> *Bagaimana jika dua perusahaan bisa melihat gejala insiden yang persis sama, tapi satu melihatnya dalam 10 detik dan satu lagi dalam 40 menit — dan yang cepat itu membayar sepuluh kali lebih mahal?*

Sesi penutup yang meletakkan dua jalur berdampingan. Jalur **beli**: **Dynatrace** dengan OneAgent yang menyuntik dirinya ke aplikasi tanpa mengubah satu baris pun kode, PurePath yang memotret satu request utuh lintas layanan, **Davis AI** yang menelusuri akar masalah secara kausal, Grail/DQL untuk query data yang sangat besar, dan harga per host per GB yang membuat setiap penambahan node terasa di tagihan. Jalur **rakit sendiri**: OpenTelemetry + Prometheus + Loki + Tempo + Grafana — bebas vendor lock-in, biaya infrastruktur lebih rendah, tapi seluruh beban operasional ada di tim sendiri. Yang dibandingkan bukan "mana yang lebih baik", tapi tiga sumbu trade-off yang nyata: **auto-instrumentation vs instrumentasi manual**, **capture penuh vs sampling**, dan **dukungan vendor vs kemandirian tim**.

**Istilah yang akan dikenali:** Dynatrace, OneAgent, auto-instrumentation, PurePath, Davis AI, Grail/DQL, vendor lock-in, OpenTelemetry, Prometheus, Loki, Tempo, Grafana, sampling, MTTD/MTTR, observability overhead.

---

# LEVEL 5 — HIDUP-MATI POD DI OPENSHIFT
*Sesi 35–38 · Dari YAML yang terlihat benar sampai pod yang benar-benar tahan beban*

Sesi 15 memperkenalkan pod, probe, dan HPA sebagai konsep. Level ini membedah detail yang paling sering menjatuhkan sistem saat load test dan deploy: probe yang membunuh pod sehat, request yang terputus saat pod dimatikan, koneksi Redis yang berlipat ganda, dan pod yang menumpuk di satu node.

### Sesi 35 — Probe yang Membunuh Pod Sehat
> *Bagaimana jika aplikasimu sehat, tapi Kubernetes sendiri yang terus membunuhnya karena satu angka di YAML?*

Arti tiap parameter probe (initialDelaySeconds, periodSeconds, timeoutSeconds, failureThreshold), hitungan waktu sampai restart, startupProbe, dan apa yang boleh dicek di /healthz vs /ready. Studi kasus: YAML liveness/readiness tim.

**Istilah yang akan dikenali:** livenessProbe, readinessProbe, startupProbe, failureThreshold, CrashLoopBackOff, CPU throttling, endpoint.

### Sesi 36 — Detik-Detik Terakhir Sebuah Pod
> *Bagaimana jika setiap kali deploy, ada ratusan user mendapat 502 — padahal tidak ada satu pun pod yang crash?*

Urutan terminasi pod: SIGTERM, terminationGracePeriodSeconds, SIGKILL. Race condition antara pod berhenti dan Service/router berhenti mengirim trafik. Kenapa preStop hook perlu dan berapa lama sleep-nya.

**Istilah yang akan dikenali:** graceful shutdown, SIGTERM, SIGKILL, terminationGracePeriodSeconds, preStop hook, EndpointSlice, PID 1, keep-alive.

### Sesi 37 — Satu Pod 10 Koneksi, 200 Pod 2.000 Koneksi
> *Bagaimana jika Redis menolak koneksi baru padahal CPU-nya baru 15%?*

Lanjutan Sesi 16 untuk Redis: aritmetika pool × pod × worker, maxclients, pool terlalu kecil vs terlalu besar, multiplexing (Lettuce) vs pool (Jedis), timeout, dan reconnect storm saat rolling update atau failover.

**Istilah yang akan dikenali:** connection pool, maxTotal, maxIdle, minIdle, borrow timeout, maxclients, multiplexing, reconnect storm.

### Sesi 38 — Semua Telur di Satu Keranjang
> *Bagaimana jika 6 replika terlihat aman, tapi 5 di antaranya tinggal di node yang sama?*

topologySpreadConstraints dan maxSkew, topologyKey node vs zone, DoNotSchedule vs ScheduleAnyway, pod anti-affinity, dan PodDisruptionBudget. Sesi penutup yang menyatukan seluruh siklus hidup pod.

**Istilah yang akan dikenali:** topologySpreadConstraints, maxSkew, topologyKey, whenUnsatisfiable, podAntiAffinity, PodDisruptionBudget, Pending, N+1.

---

## Anatomi setiap sesi

Tujuh bagian di bawah ini adalah struktur **dokumen lengkap** (`SESI NN - <judul>.md`). Videonya hanya membawa bagian 1, 2, 3, dan 7 — bagian 4, 5, dan 6 tinggal di dokumen, dan video menyebut dokumen itu di akhir sebagai ajakan pendalaman.

**1. Bayangkan jika —** skenario pembuka. Konkret, visual, tanpa istilah teknis satu pun.

**2. Apa yang sebenarnya terjadi —** mekanisme di balik skenario itu. Ini bagian penjelasan utama.

**3. Bagaimana jika kita coba... —** solusi naif yang paling wajar terpikirkan, dan alasan kenapa dia gagal atau tidak cukup. Bagian ini yang membuat solusi sebenarnya terasa perlu.

**4. Nama resminya —** baru di sini istilah teknis diperkenalkan, lengkap dengan cara dia muncul di dokumen desain (nama komponen, bentuk kotaknya di diagram, atribut yang biasa ditulis).

**5. Di dunia kita —** bagaimana konsep ini muncul di sistem produksi sungguhan: nama komponennya, di mana dia duduk di arsitektur, dan kapan dia benar-benar diuji — jam sibuk, musim kampanye, migrasi besar.

**6. Lensa performance tester —** angka apa yang harus diminta, metrik apa yang harus dipantau, dan skenario uji apa yang menjadi masuk akal setelah memahami sesi ini.

**7. Pertanyaan untuk ronde berikutnya —** satu pertanyaan menggantung yang jawabannya ada di sesi selanjutnya. Ini yang menyambung 34 sesi menjadi satu cerita, bukan 34 dokumen terpisah.

---

## Cara memakai seri ini

**Ritme.** Satu sesi per minggu selama 34 minggu terasa masuk akal untuk tim yang punya pekerjaan utama. Anggota tim membaca mandiri di awal minggu, lalu 30 menit diskusi bersama di akhir minggu membahas bagian "lensa performance tester" — karena di situlah materi berubah jadi pekerjaan.

**Urutan.** Level 0 tidak boleh dilompati, walaupun terasa paling mendasar. Seluruh Level 2 bertumpu pada Sesi 3 dan Sesi 6. Setelah Level 0 selesai, Level 1 sampai 4 bisa disesuaikan urutannya dengan kebutuhan proyek yang sedang berjalan. Level 4 berdiri di atas Sesi 24 (service mesh) dan Sesi 30 (tiga pilar observability) — jangan dibaca lebih dulu.

**Untuk anggota tim yang sudah senior.** Mereka bisa mulai dari Sesi 16 dan memakai Level 0–1 sebagai rujukan. Tapi ajak mereka membaca Sesi 6 — Universal Scalability Law adalah bagian yang paling sering belum pernah ditemui bahkan oleh orang yang sudah lama di bidang ini.

**Rencana visual.** Beberapa sesi memang menuntut gambar bergerak untuk benar-benar masuk: Sesi 3 (kurva antrean yang meledak), Sesi 16 (pods bertambah sementara koneksi database menumpuk), Sesi 19 (cache stampede), dan Sesi 26 (retry storm menjalar). Naskah keempat sesi itu akan ditulis dengan pembagian per-scene supaya siap diangkat jadi animasi.

---

*Dokumen ini adalah peta penomoran resmi. Kalau ada catatan, folder, atau percakapan lama yang menyebut nomor sesi berbeda, nomor di dokumen ini yang berlaku.*

**Riwayat penomoran (untuk membaca catatan lama):**
- Level 1 tumbuh dari 6 → 9 sesi (sisipan Sesi 7, 14, 15) → semua nomor Level 2 ke atas bergeser +3. Sesi 13 lama ("Pods Naik, Database Tumbang") = **Sesi 16** sekarang.
- Sisipan Sesi 23 (REST/gRPC/GraphQL) dan Sesi 24 (Envoy/service mesh) → Level 3 lama bergeser lagi.
- Cascading failure dan retry storm adalah **dua sesi terpisah** (25 dan 26), bukan satu. Versi kurikulum yang menggabungkannya salah dan sudah dikoreksi 2026-09-23.
