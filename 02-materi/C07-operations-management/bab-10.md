# Bab 10. Operasi Jasa dan Software

## Tujuan Belajar

Setelah bab ini kamu bisa:

1. Menjelaskan beda operasi jasa dan manufaktur, dan apa yang tetap sama.
2. Menghitung ukuran dasar antrian satu pelayan dan memahami mengapa utilisasi tinggi membuat tunggu meledak.
3. Membuat papan Kanban, menetapkan WIP limit, dan membaca alirannya.
4. Menghitung lead time, throughput, dan flow efficiency dari catatan sederhana.
5. Menjelaskan DevOps, CI/CD, dan empat ukuran pengiriman software.
6. Memutuskan proses mana yang layak diotomasi, termasuk dengan bantuan AI.
7. Menilai mutu jasa dari sudut pelanggan.

## Cara Belajar Bab Ini

Pakai pekerjaanmu sendiri sebagai laboratorium. Ambil daftar pekerjaan software atau konten yang sedang berjalan, tulis tanggal mulai dan selesainya, lalu kerjakan hitungan di bab ini dengan data itu. Latar belakang S1 Sistem Informasi akan membuat subbab DevOps terasa akrab. Perhatikan bagian yang bukan soal alat: antrian, batas pekerjaan, dan kesepakatan tim. Di situlah sebagian besar masalah berada.

Studio Kanvas yang dipakai sebagai contoh adalah usaha fiktif, dan semua angkanya angka ilustrasi.

## 10.1 Jasa Bukan Pabrik, tetapi Tetap Proses

Jasa dan software mengubah input menjadi output, sama seperti pabrik lilin. Bedanya ada pada sifat barang dan pelanggan.

| Ciri | Arti | Akibat pada operasi |
|---|---|---|
| Tidak berwujud | Hasil sulit dilihat sebelum jadi | Perlu contoh, prototipe, dan kriteria selesai |
| Tidak bisa disimpan | Waktu yang lewat tidak bisa dipakai lagi | Kapasitas harus dicocokkan dengan permintaan |
| Pelanggan ikut terlibat | Klien memberi bahan, persetujuan, revisi | Keterlambatan klien menjadi bagian proses |
| Bervariasi | Tiap permintaan agak berbeda | Standar perlu lentur, bukan kaku |

Lilin yang dibuat di bulan sepi bisa dijual di bulan ramai. Jam desainer yang kosong minggu ini tidak bisa disimpan untuk minggu depan. Akibatnya, tim jasa menyerap lonjakan dengan antrian: pelanggan menunggu.

Garis antara jasa dan barang juga kabur. Pelita Jaya menjual barang, tetapi menerima pesanan, menjawab pertanyaan, dan mengurus pengiriman adalah jasa. Studio Kanvas menjual jasa, tetapi menghasilkan berkas dan aplikasi yang bisa dipakai ulang.

### Front office dan back office

**Front office** adalah bagian yang bersentuhan dengan pelanggan, **back office** yang tidak. Di front office variasi dan emosi tinggi, sehingga butuh keluwesan. Di back office pekerjaan bisa lebih distandarkan. Cara sederhana merancang jasa adalah **service blueprint**: peta proses seperti di bab 2, dengan garis pemisah antara yang dilihat pelanggan dan yang tidak, plus tanda titik tempat pelanggan menunggu dan tempat kesalahan sering terjadi.

## 10.2 Antrian

Antrian muncul setiap kali permintaan datang tidak beraturan dan pelayanannya butuh waktu yang juga tidak seragam. Perhatikan: antrian bisa terbentuk walaupun rata-rata kapasitas lebih besar daripada rata-rata permintaan, karena permintaan datang berkelompok.

Komponen sebuah antrian:

- **Kedatangan**: berapa permintaan per satuan waktu, dilambangkan λ (lambda).
- **Pelayanan**: berapa yang bisa diselesaikan satu pelayan per satuan waktu, dilambangkan μ (mu).
- **Jumlah pelayan**.
- **Aturan urutan**: siapa dulu.

### Aturan urutan

| Aturan | Arti | Kelebihan | Risiko |
|---|---|---|---|
| FCFS | Datang dulu dilayani dulu | Terasa adil | Pekerjaan kecil tertahan di belakang yang besar |
| SPT | Waktu proses terpendek dulu | Rata-rata tunggu rendah | Pekerjaan besar bisa terus tertunda |
| EDD | Tenggat terdekat dulu | Mengurangi keterlambatan | Perlu tenggat yang jujur |
| Prioritas | Kelas tertentu didahulukan | Melayani yang genting | Semua orang mengaku genting |

### Model satu pelayan

Model paling sederhana disebut **M/M/1**: satu pelayan, kedatangan acak (proses Poisson), lama pelayanan acak (distribusi eksponensial), urutan FCFS, dan antrian tanpa batas. Syaratnya λ harus lebih kecil dari μ. Kalau tidak, antrian tumbuh terus.

```
Utilisasi                      rho = λ / μ
Rata-rata di dalam sistem      L   = λ / (μ - λ)
Rata-rata yang mengantri       Lq  = rho^2 / (1 - rho)
Rata-rata waktu di sistem      W   = 1 / (μ - λ)
Rata-rata waktu mengantri      Wq  = rho / (μ - λ)
```

**Contoh.** Satu orang di Studio Kanvas menangani permintaan perbaikan kecil. Rata-rata datang 6 per hari, dan ia mampu menyelesaikan 8 per hari.

```
λ = 6, μ = 8
rho = 6 / 8 = 0,75
L   = 6 / (8 - 6) = 3 permintaan
Lq  = 0,75^2 / 0,25 = 2,25 permintaan
W   = 1 / (8 - 6) = 0,5 hari
Wq  = 0,75 / 2 = 0,375 hari
```

Dengan hari kerja 8 jam, rata-rata permintaan menunggu 3 jam sebelum mulai dikerjakan, dan selesai 4 jam setelah masuk.

Perhatikan hubungan L = λ x W: 6 x 0,5 = 3. Itu **Little's Law** yang sudah kamu kenal dari bab 3, berlaku juga di sini.

### Kurva yang menjebak

Sekarang pertahankan μ = 8 dan naikkan kedatangan.

| λ per hari | Utilisasi | Waktu di sistem (hari) | Rata-rata mengantri |
|---|---|---|---|
| 4 | 50% | 0,25 | 0,5 |
| 6 | 75% | 0,50 | 2,25 |
| 7 | 87,5% | 1,00 | 6,13 |
| 7,6 | 95% | 2,50 | 18,05 |

Dari 75% ke 95%, permintaan hanya naik 27%, tetapi waktu di sistem menjadi lima kali lipat. Ini pelajaran terpenting bab ini: **tim yang dijadwalkan penuh 100% bukan tim yang efisien, melainkan tim yang antriannya tak terkendali**. Kapasitas cadangan adalah harga untuk bisa cepat.

Angka persisnya bergantung pada asumsi model. Kalau variasi kedatangan dan pelayanan lebih kecil, antrian lebih pendek. Tetapi bentuk kurvanya, landai lalu curam, tetap ada. Karena itu ada tiga tuas: kurangi kedatangan (misalnya menyaring permintaan), tambah kapasitas, atau kurangi variasi (misalnya formulir permintaan yang jelas dan ukuran pekerjaan yang seragam).

### Menambah pelayan dan menggabungkan antrian

Dua orang yang melayani satu antrian bersama biasanya memberi tunggu jauh lebih pendek daripada dua orang dengan antrian masing-masing, karena tidak ada kasus satu orang menganggur sementara antrian rekannya panjang. Syaratnya, keduanya harus bisa mengerjakan jenis pekerjaan yang sama. Di tim kecil, ini alasan kuat untuk melatih silang dan menulis dokumentasi, seperti di bab 4.

### Psikologi menunggu

Orang tidak hanya merasakan lamanya, tetapi juga ketidakpastiannya. Tunggu yang tidak dijelaskan terasa lebih lama. Balasan singkat "sudah kami terima, dikerjakan Kamis" mengurangi keluhan tanpa menambah kapasitas. Janji itu harus ditepati. Perkiraan yang dibuat terlalu optimis merusak kepercayaan lebih dari tunggu yang panjang tetapi jujur.

### Mengelola permintaan dan kapasitas

Karena jam kerja tidak bisa disimpan, usaha jasa mengelola dua sisi sekaligus.

| Sisi | Cara | Contoh di Studio Kanvas |
|---|---|---|
| Permintaan | Janji temu atau slot | Revisi diterima pada hari tertentu saja |
| Permintaan | Harga berbeda | Tarif lebih tinggi untuk pekerjaan mendadak |
| Permintaan | Menyaring | Menolak proyek di luar keahlian inti |
| Permintaan | Swalayan | Halaman tanya jawab dan panduan untuk klien |
| Kapasitas | Silang keterampilan | Desainer bisa memperbarui konten situs |
| Kapasitas | Tenaga lepas | Editor video saat musim ramai |
| Kapasitas | Menggeser pekerjaan | Perapihan dokumentasi dikerjakan di minggu sepi |

Tenaga lepas bukan kapasitas gratis. Ia butuh waktu pengarahan, standar tertulis, dan peninjauan, yang semuanya memakai waktu orang inti. Kalau orang inti sudah menjadi bottleneck, menambah tenaga lepas tanpa dokumentasi bisa memperparah antrian.

### Menyesuaikan jumlah pelayan dengan jam ramai

Rata-rata harian bisa menipu. Contoh ilustrasi: sebuah layanan menerima 24 pertanyaan per hari, dan satu orang mampu menjawab 4 per jam. Rata-rata 3 per jam terlihat aman untuk satu orang. Tetapi kalau 16 pertanyaan datang dalam dua jam pagi, yaitu 8 per jam, sementara kemampuan hanya 4 per jam, maka dalam dua jam itu menumpuk 16 - 8 = 8 pertanyaan. Catat jam kedatangan selama satu sampai dua minggu sebelum menyimpulkan bahwa orang cukup atau kurang.

## 10.3 Mutu Jasa

Cacat pada lilin bisa dilihat. Cacat pada jasa sering hanya dirasakan pelanggan. Kerangka yang banyak dipakai, dikenal dari penelitian Parasuraman, Zeithaml, dan Berry (SERVQUAL), memakai lima dimensi.

| Dimensi | Pertanyaan pelanggan | Ukuran sederhana |
|---|---|---|
| Keandalan | Apakah janji ditepati? | Persentase pekerjaan selesai sesuai tanggal |
| Daya tanggap | Apakah cepat direspons? | Waktu sampai balasan pertama |
| Jaminan | Apakah mereka kompeten dan bisa dipercaya? | Kesalahan yang ditemukan klien |
| Empati | Apakah kebutuhan saya dipahami? | Jumlah revisi karena salah paham |
| Bukti fisik | Apakah hasil dan penampilannya meyakinkan? | Kerapian dokumen dan demo |

Kesenjangan mutu muncul antara yang diharapkan pelanggan dan yang dirasakan. Ada dua cara memperkecilnya: memperbaiki hasil, atau mengelola harapan dengan jujur sejak awal.

Teknik pencegahan kesalahan dari bab 9 juga berlaku. Formulir permintaan dengan kolom wajib mencegah pekerjaan dimulai tanpa informasi. Pemeriksaan otomatis mencegah kode bermasalah digabung. Daftar periksa sebelum tayang mencegah konten keluar dengan nama klien yang salah eja. Data kesalahan bisa dianalisis dengan Pareto dan fishbone dari bab 5: misalnya, ternyata sebagian besar revisi berasal dari brief yang tidak lengkap, sehingga yang perlu diperbaiki adalah pintu masuk, bukan desainernya.

## 10.4 Mengapa Software Sering Macet

Pekerjaan software dan konten punya masalah khusus: tumpukannya tidak terlihat. Di pabrik, lilin setengah jadi memenuhi meja dan semua orang melihatnya. Di software, sepuluh fitur setengah jadi hanya berupa cabang kode dan pesan yang belum dibalas.

Pekerjaan yang sudah dimulai tetapi belum selesai disebut **WIP** (work in process, atau work in progress). Terlalu banyak WIP menimbulkan:

- Waktu selesai yang panjang.
- Biaya pindah konteks, karena otak perlu waktu untuk kembali ke masalah.
- Umpan balik terlambat, sehingga kesalahan ketahuan setelah menumpuk.
- Janji yang tidak bisa dipercaya.

Little's Law menjelaskan yang pertama:

```
Lead time rata-rata = WIP rata-rata / throughput rata-rata
```

**Throughput** adalah jumlah pekerjaan yang selesai per satuan waktu. **Lead time** adalah waktu dari permintaan diterima (atau dikomitmenkan) sampai hasil diterima pelanggan. **Cycle time** dalam konteks Kanban biasanya berarti waktu dari mulai dikerjakan sampai selesai. Istilah ini dipakai tidak seragam, dan berbeda dari cycle time per unit di bab 2, jadi tuliskan definisi timmu.

**Contoh.** Studio Kanvas punya 12 pekerjaan berjalan dan menyelesaikan rata-rata 4 per minggu.

```
Lead time = 12 / 4 = 3 minggu
```

Kalau WIP diturunkan menjadi 6 sementara throughput tetap 4 per minggu:

```
Lead time = 6 / 4 = 1,5 minggu
```

Tidak ada orang yang bekerja lebih cepat. Yang berubah hanya jumlah pekerjaan yang dibuka sekaligus. Syarat Little's Law perlu diingat: rata-rata diambil pada periode yang cukup stabil, dengan satuan yang konsisten, dan pekerjaan yang masuk akhirnya keluar.

## 10.5 Kanban

**Kanban** berarti kartu atau tanda dalam bahasa Jepang. Di Toyota, kartu menandai kebutuhan untuk memproduksi atau memindahkan barang, sehingga produksi ditarik oleh pemakaian. Ini disebut sistem **pull** (tarik), lawan dari **push** (dorong), yaitu memasukkan pekerjaan sebanyak mungkin tanpa melihat kesanggupan hilir. Kanban untuk pekerjaan pengetahuan, yang banyak dikembangkan oleh David J. Anderson dan komunitasnya, memakai prinsip yang sama.

### Papan

Buat kolom sesuai langkah nyata, bukan langkah ideal. Contoh Studio Kanvas:

| Antrian | Analisis (maks 2) | Kerjakan (maks 3) | Tinjau (maks 2) | Menunggu klien | Selesai |
|---|---|---|---|---|---|
| Formulir kontak | Laporan bulanan | Halaman produk | Video promo | Logo baru | Perbaikan login |
| Iklan musiman | | Skrip konten | | | |

### Enam praktik yang lazim

1. Visualisasikan pekerjaan.
2. Batasi WIP.
3. Kelola aliran.
4. Buat aturan kerja eksplisit.
5. Pasang putaran umpan balik.
6. Perbaiki bersama dan berkembang lewat percobaan.

Kanban tidak menuntut kamu mengganti cara kerja sekaligus. Mulai dari yang ada, lalu ubah sedikit demi sedikit.

### WIP limit

**WIP limit** adalah jumlah maksimum pekerjaan di satu kolom. Kalau kolom penuh, pekerjaan baru tidak boleh masuk. Orang yang kosong membantu menyelesaikan yang macet di hilir. Aturan singkatnya: berhenti memulai, mulai menyelesaikan.

Cara menentukan angka awal: hitung WIP sekarang, lalu turunkan sedikit. Sebagian tim memulai dari satu atau dua pekerjaan per orang. Sesuaikan setelah beberapa minggu. Batas yang tidak pernah terasa mengganggu biasanya terlalu longgar. Batas yang terasa mengganggu sedang menunjukkan masalah, misalnya peninjauan yang hanya bisa dilakukan satu orang. Itu bottleneck seperti di bab 3.

### Aturan kerja eksplisit

Tuliskan kapan kartu boleh pindah. **Definition of done** adalah daftar syarat selesai, misalnya: sudah diuji, ditinjau orang kedua, terpasang di server, dan klien sudah diberi tahu. Tambahkan jalur **expedite** untuk kejadian genting, misalnya situs klien mati, dengan batas satu kartu dan definisi genting yang tertulis. Tanpa batas itu, semua permintaan akan menjadi genting.

Kolom "Menunggu klien" perlu diperhatikan. Pekerjaan di sana tetap bagian dari WIP secara nyata, karena akan kembali dan menuntut pindah konteks. Catat tanggal masuknya, sepakati tindak lanjut setelah sekian hari, dan tulis di kontrak apa yang terjadi bila klien tidak menjawab.

### Membaca aliran

Catat tanggal mulai dan selesai tiap kartu. Contoh ilustrasi lima kartu:

| Kartu | Mulai (hari ke) | Selesai (hari ke) | Cycle time (hari) | Waktu dikerjakan aktif (hari) |
|---|---|---|---|---|
| A | 1 | 5 | 4 | 1,0 |
| B | 2 | 12 | 10 | 2,0 |
| C | 3 | 6 | 3 | 1,5 |
| D | 4 | 18 | 14 | 2,0 |
| E | 6 | 15 | 9 | 1,5 |

```
Rata-rata cycle time = (4+10+3+14+9) / 5 = 40 / 5 = 8 hari
Total waktu aktif    = 1 + 2 + 1,5 + 2 + 1,5 = 8 hari
Flow efficiency      = 8 / 40 = 20%
```

**Flow efficiency** adalah bagian cycle time saat pekerjaan sungguh disentuh. Angka 20% berarti empat dari lima hari dihabiskan untuk menunggu. Mempercepat ketikan tidak banyak membantu. Yang perlu dipangkas adalah tunggu: persetujuan, peninjauan, dan klien.

Rata-rata juga menyembunyikan sebaran. Lihat kartu D, 14 hari. Untuk berjanji kepada klien, lebih aman memakai **persentil**, misalnya "85% pekerjaan sejenis selesai dalam sekian hari", dihitung dari data beberapa bulan.

### Mencari bottleneck dari papan

Papan yang baik menunjukkan di mana aliran tersumbat tanpa rapat panjang. Perhatikan tiga tanda: kolom yang selalu penuh, kolom di hilirnya yang sering kosong, dan kartu yang umurnya jauh di atas biasanya.

Contoh ilustrasi: alur konten Studio Kanvas punya tiga langkah dengan kapasitas per minggu sebagai berikut.

| Langkah | Kapasitas (konten per minggu) |
|---|---|
| Naskah | 8 |
| Produksi dan sunting | 6 |
| Peninjauan oleh Raka | 4 |

Kapasitas keseluruhan adalah 4 per minggu, ditentukan peninjauan. Kalau naskah dan produksi terus bekerja penuh, setiap minggu 6 - 4 = 2 konten menumpuk di depan peninjau. Dalam lima minggu ada 10 konten menunggu, dan sebagian sudah basi.

Langkahnya mengikuti theory of constraints dari bab 3. Pertama, pastikan waktu Raka untuk meninjau tidak terpotong hal lain. Kedua, kurangi beban peninjauan: daftar periksa dikerjakan pembuat sebelum menyerahkan. Ketiga, selaraskan langkah hulu dengan kemampuan peninjau, yaitu membatasi kolom menunggu tinjau, misalnya dua kartu. Keempat, kalau masih kurang, latih Sinta untuk meninjau jenis konten tertentu. Menambah kapasitas naskah sebelum itu tidak menambah satu konten pun yang tayang.

### Umur kartu dan rapat papan

Cycle time baru diketahui setelah pekerjaan selesai. Untuk bertindak lebih cepat, lihat **umur kartu**, yaitu sudah berapa hari pekerjaan yang belum selesai berada di papan. Kalau 85% pekerjaan biasanya selesai dalam 10 hari dan sebuah kartu sudah berumur 8 hari tetapi masih di tahap awal, bicarakan hari ini.

Rapat papan cukup 10 sampai 15 menit. Baca papan dari kanan ke kiri, dari yang paling dekat selesai. Tanyakan apa yang menghalangi kartu itu dan siapa yang membantu, bukan apa yang dikerjakan tiap orang kemarin. Cara ini membuat percakapan berpusat pada aliran, sehingga orang tidak merasa sedang diabsen. Masalah yang butuh diskusi panjang dibahas sesudahnya oleh orang yang terkait saja.

Sekali seminggu, catat jumlah kartu di tiap kolom. Kalau digambar bertumpuk dari waktu ke waktu, hasilnya disebut **cumulative flow diagram**. Lapisan yang terus melebar menunjukkan tempat pekerjaan menumpuk, seringkali beberapa minggu sebelum klien mulai mengeluh. Spreadsheet sederhana sudah cukup untuk membuatnya, dengan satu baris per minggu dan satu kolom per tahap.

### Kanban dan Scrum

**Scrum** bekerja dengan sprint berdurasi tetap, peran tertentu (Product Owner, Scrum Master, Developers), dan acara rutin. Kanban bekerja dengan aliran menerus dan batas WIP. Scrum cocok bila pekerjaan bisa direncanakan per satu sampai empat minggu. Kanban cocok bila permintaan datang kapan saja, seperti dukungan klien. Tim berisi dua atau tiga orang sering cukup dengan Kanban plus rapat singkat mingguan. Ambil yang membantu, jangan memakai ritual hanya karena populer. Panduan Scrum diperbarui dari waktu ke waktu, jadi cek yang terbaru.

### Menerima pekerjaan: pintu yang paling menentukan

Banyak antrian panjang berasal dari pintu masuk yang terlalu longgar. Sebelum sebuah permintaan menjadi kartu, minta jawaban atas lima hal:

1. Masalah apa yang ingin diselesaikan klien?
2. Seperti apa hasil yang dianggap selesai?
3. Bahan apa yang harus disediakan klien, dan kapan?
4. Kapan tenggatnya, dan apa yang terjadi kalau terlambat?
5. Siapa yang berwenang menyetujui?

Kalau salah satu belum terjawab, kartu tetap di antrian dengan tanda "belum siap". Syarat ini disebut sebagian tim **definition of ready**. Waktu 15 menit untuk bertanya di depan sering menghemat beberapa hari revisi di belakang.

Untuk proyek yang lebih besar, pecah menjadi potongan yang bisa diperlihatkan ke klien tiap satu atau dua minggu. Klien melihat hasil lebih awal, salah paham ketahuan saat masih murah diperbaiki, dan pembayaran bertahap bisa dikaitkan dengan potongan tersebut. Potongan yang baik menghasilkan sesuatu yang bisa dicoba, misalnya "klien bisa mengisi formulir dan datanya tersimpan", bukan "database selesai".

### Janji berbasis data

Setelah punya catatan beberapa bulan, kamu bisa berjanji dengan lebih jujur. Urutkan cycle time pekerjaan sejenis dari yang tercepat. Contoh ilustrasi sepuluh pekerjaan, dalam hari: 3, 4, 4, 5, 6, 6, 7, 9, 12, 20.

```
Rata-rata = 76 / 10 = 7,6 hari
Persentil 50 = di antara nilai ke-5 dan ke-6 = 6 hari
Sekitar 80% selesai dalam 9 hari (8 dari 10)
Sekitar 90% selesai dalam 12 hari (9 dari 10)
```

Kalau kamu berjanji "7 hari" berdasarkan rata-rata, tiga dari sepuluh pekerjaan ini akan terlambat. Berjanji 12 hari lebih aman, lalu selidiki pekerjaan yang butuh 20 hari. Sepuluh data masih sedikit, jadi perbarui angkanya seiring waktu.

## 10.6 DevOps

Secara tradisional, pengembang dinilai dari banyaknya perubahan, sementara tim operasi dinilai dari stabilitas. Tujuan yang bertabrakan itu membuat serah terima jadi medan perang. **DevOps** adalah cara kerja yang menyatukan keduanya: orang yang membuat ikut bertanggung jawab atas yang berjalan, dengan bantuan otomasi dan umpan balik cepat. DevOps bukan nama jabatan dan bukan nama alat.

Novel *The Phoenix Project* menceritakan gagasan ini lewat tim TI fiktif, dengan bayangan kuat dari *The Goal* dan theory of constraints. Gagasan "tiga jalan" di dalamnya:

1. **Aliran**: percepat kerja dari ide ke pelanggan, buat terlihat, batasi WIP, kecilkan batch.
2. **Umpan balik**: temukan masalah sedekat mungkin dengan sumbernya.
3. **Belajar terus**: bereksperimen, belajar dari kegagalan tanpa mencari kambing hitam.

### Batch kecil

Merilis satu perubahan kecil setiap hari lebih aman daripada seratus perubahan setiap tiga bulan. Kalau rusak, penyebabnya mudah ditemukan dan dibatalkan. Ini gagasan lot size dari bab 8, diterapkan pada kode: biaya ganti (merilis) harus ditekan lewat otomasi supaya batch bisa kecil.

### CI/CD

- **Version control**: semua kode dan konfigurasi tercatat riwayatnya.
- **Continuous integration (CI)**: perubahan digabung sering, dan setiap gabungan otomatis dibangun serta diuji.
- **Continuous delivery**: kode selalu dalam keadaan siap rilis, rilis tinggal disetujui.
- **Continuous deployment**: rilis berjalan otomatis tanpa persetujuan manual.
- **Monitoring**: sistem yang berjalan dipantau, dengan peringatan yang bisa ditindaklanjuti.
- **Rollback**: cara kembali ke versi sebelumnya yang sudah dicoba.

Untuk tim dua atau tiga orang, urutan yang masuk akal: version control, satu perintah untuk build dan deploy, pengujian otomatis untuk jalur paling penting (login, pembayaran, penyimpanan data), cadangan data yang pernah dicoba dipulihkan, lalu pemantauan sederhana. Cadangan yang belum pernah dipulihkan belum terbukti ada.

### Kisah peringatan: Knight Capital

Pada Agustus 2012 perusahaan perdagangan saham Knight Capital merilis kode baru, dan salah satu server tidak ikut diperbarui. Kode lama di server itu aktif kembali dan mengirim order dalam jumlah besar. Dalam kurang lebih 45 menit, kerugiannya sekitar 440 juta dolar AS, dan perusahaan itu kemudian diakuisisi. Pelajarannya: rilis manual yang tidak diverifikasi, kode mati yang dibiarkan, dan tidak adanya cara cepat mematikan sistem adalah risiko operasi, bukan sekadar urusan teknis.

### Mengukur pengiriman software

Riset **DORA** (DevOps Research and Assessment) mempopulerkan empat ukuran. Dua mengukur kecepatan, dua mengukur stabilitas.

| Ukuran | Arti |
|---|---|
| Deployment frequency | Seberapa sering rilis ke produksi |
| Lead time for changes | Waktu dari kode disimpan (commit) sampai berjalan di produksi |
| Change failure rate | Persentase rilis yang menimbulkan gangguan atau perlu diperbaiki segera |
| Time to restore service | Waktu memulihkan layanan setelah gangguan |

Nama, definisi, dan jumlah ukurannya pernah direvisi: cek yang terbaru. Temuan yang banyak dikutip dari riset itu, seperti dibahas dalam buku *Accelerate*, adalah kecepatan dan stabilitas tidak harus saling dikorbankan. Jangan jadikan angka ini target individu, karena orang bisa memecah rilis hanya supaya angkanya bagus.

**Contoh ilustrasi.** Dalam sebulan Studio Kanvas melakukan 20 rilis, 3 di antaranya perlu diperbaiki segera, dan waktu pemulihannya 30, 90, dan 60 menit.

```
Change failure rate     = 3 / 20 = 15%
Rata-rata waktu pulih   = (30 + 90 + 60) / 3 = 60 menit
```

### Ketersediaan dan insiden

**Ketersediaan** (availability) adalah persentase waktu layanan bisa dipakai. Sebulan 30 hari berisi 43.200 menit.

```
Target 99%    : boleh mati 432 menit (7,2 jam) per bulan
Target 99,9%  : boleh mati 43,2 menit per bulan
```

Janji ketersediaan kepada klien disebut **SLA** (service level agreement). Jangan menjanjikan angka yang belum pernah kamu ukur, apalagi kalau server dan layanan pihak ketiga di luar kendalimu.

Setelah insiden, buat **tinjauan tanpa menyalahkan** (blameless postmortem): apa yang terjadi, urutan waktunya, dampaknya, mengapa sistem memungkinkan itu, dan apa tindakannya, dengan penanggung jawab dan tanggal. Semangatnya sama dengan laporan near miss di bab 9.

### Pengetahuan yang hanya ada di satu kepala

Masalah yang kamu lihat pada takaran pewarna di pabrik juga ada di software. Hanya satu orang tahu cara memasang server, di mana kunci akses disimpan, atau mengapa sebuah baris kode aneh tidak boleh dihapus. Tulis **runbook**, yaitu panduan langkah untuk pekerjaan operasional yang berulang dan untuk gangguan yang pernah terjadi. Isinya: gejala, cara memeriksa, langkah pemulihan, siapa yang dihubungi, dan kapan terakhir dicoba. Minta orang kedua menjalankannya sendiri. Kalau ia tersangkut, runbook itu belum selesai.

Simpan kata sandi di pengelola kata sandi, bukan di dokumen atau chat. Aktifkan autentikasi dua faktor untuk akun penting, dan catat apa yang dilakukan kalau seorang anggota tim keluar: akses mana yang dicabut dan oleh siapa. Akun domain dan server sebaiknya atas nama usaha, bukan akun pribadi salah satu orang.

### Utang teknis

**Utang teknis** (technical debt) adalah jalan pintas yang mempercepat hari ini dan memperlambat nanti: kode tanpa pengujian, pustaka yang usang, atau konfigurasi manual. Jalan pintas kadang keputusan yang sah, asalkan dicatat. Sisakan porsi kapasitas tetap untuk melunasinya, dan buat kartunya terlihat di papan yang sama. Pekerjaan perbaikan yang tidak terlihat akan selalu kalah dari permintaan klien.

## 10.7 Otomasi Proses

Otomasi adalah membuat mesin menjalankan langkah yang sebelumnya dikerjakan orang. Urutan yang aman sudah disinggung di bab 2: hilangkan, sederhanakan, standarkan, baru otomatiskan. Mengotomasi proses yang kacau hanya mempercepat kekacauan.

Calon yang baik:

- Sering dilakukan.
- Aturannya jelas dan stabil.
- Inputnya terstruktur.
- Salahnya mahal bila dikerjakan manual, atau membosankan sehingga rawan lengah.

Calon yang buruk: jarang dilakukan, sering berubah, butuh pertimbangan tinggi, atau kesalahannya berbahaya dan sulit terdeteksi.

### Menghitung kelayakan

Contoh ilustrasi terpisah: laporan klien dibuat manual 3 jam per minggu. Otomasi memerlukan 30 jam kerja, lalu 1 jam pemeliharaan per bulan. Anggap 4 minggu per bulan.

```
Waktu manual per bulan   = 3 x 4 = 12 jam
Hemat bersih per bulan   = 12 - 1 = 11 jam
Balik modal waktu        = 30 / 11 = 2,7 bulan
```

Layak, asalkan laporan itu memang dibutuhkan. Tanyakan dulu apakah klien membacanya. Kalau tidak, solusi terbaik adalah menghapusnya.

### Jenis otomasi

| Jenis | Contoh | Catatan |
|---|---|---|
| Skrip dan penjadwalan | Cadangan malam hari | Murah, perlu pemantauan gagal |
| Integrasi antar aplikasi | Formulir masuk langsung jadi kartu Kanban | Bisa rusak bila salah satu aplikasi berubah |
| RPA | Robot mengisi layar aplikasi lama | Rapuh terhadap perubahan tampilan |
| Alat berbasis AI | Draf teks, ringkasan, klasifikasi tiket, bantuan kode | Hasil bisa salah dengan meyakinkan |

### Otomasi dengan AI

Model AI berguna untuk pekerjaan yang hasilnya mudah diperiksa. Kemampuan, harga, dan syarat pemakaian model berubah cepat: cek yang terbaru sebelum menghitung biaya atau menjanjikan sesuatu ke klien.

Perlakukan keluaran AI seperti pekerjaan karyawan baru yang cepat: perlu peninjauan. Tetapkan:

1. Tugas mana yang boleh dan tidak boleh diserahkan.
2. Data apa yang dilarang dimasukkan, terutama data pribadi klien, kata sandi, dan resep keluarga. Aturan perlindungan data: cek aturan terbaru, lihat C11.
3. Siapa yang memeriksa sebelum keluar ke pelanggan.
4. Bagaimana mengukur tingkat salah dan biaya per pekerjaan.

Ingat theory of constraints. Kalau bottleneck-nya peninjauan, alat yang mempercepat pembuatan draf justru menambah antrian di meja peninjau. Ukur throughput keseluruhan, bukan kecepatan satu langkah. Ekonomi dan model bisnis AI dibahas di konsentrasi AIM.

## 10.8 Operasi Konten dan Media

Studio Kanvas yang merambah media punya irama lain: konten punya jadwal tayang. Perlakukan seperti lini produksi ringan dengan kalender, stok konten siap tayang (**buffer**), dan langkah baku: ide, naskah, produksi, sunting, periksa fakta dan hak pakai, tayang, evaluasi.

Buffer melindungi dari sakit atau kejadian mendadak. Terlalu besar, konten menjadi basi. Misalnya tayang 3 kali seminggu dan buffer 6 konten berarti cadangan dua minggu. Periksa fakta dan izin musik, gambar, serta merek sebagai titik cek mutu, seperti check sheet di bab 5. Aturan platform berubah: cek yang terbaru. Model bisnis media dibahas di konsentrasi AIM.

## 10.9 Menata Operasi Studio Kanvas

Gabungan semua alat, dalam bentuk yang bisa dipakai tim kecil:

1. **Satu pintu masuk.** Semua permintaan dicatat di satu antrian, termasuk yang datang lewat pesan pribadi.
2. **Saring.** Setiap permintaan punya pemilik, tujuan, ukuran kira-kira, dan tenggat yang nyata.
3. **Batasi WIP.** Mulai dari dua pekerjaan per orang.
4. **Sisakan kapasitas.** Jangan menjadwalkan lebih dari sekitar 70 sampai 80% waktu untuk pekerjaan terencana. Ini patokan awal ilustrasi yang harus disesuaikan dengan data.
5. **Tulis definition of done** dan jalur genting.
6. **Tinjau mingguan 30 menit**: throughput, cycle time, kartu tertua, insiden.
7. **Otomasi satu hal per bulan** yang paling sering berulang.

### Menghitung kapasitas yang jujur

Contoh ilustrasi terpisah: tim 3 orang, 40 jam per minggu.

```
Jam tersedia           = 3 x 40 = 120 jam
Rapat dan administrasi = 3 x 6  = 18 jam
Dukungan klien lama    = 24 jam
Sisa untuk proyek      = 120 - 18 - 24 = 78 jam
Target terencana 80%   = 0,8 x 78 = 62,4 jam
```

Kalau penjualan berjanji 100 jam proyek per minggu, antrian akan tumbuh sekitar 100 - 78 = 22 jam setiap minggu, bahkan dengan asumsi semua berjalan mulus. Tidak ada papan yang bisa menyelamatkan janji seperti itu. Yang bisa dilakukan: menolak, menjadwal ulang, menaikkan harga, atau menambah kapasitas.

## 10.10 Kembali ke Pabrik Lilin

Alat di bab ini tidak hanya untuk software. Pelita Jaya punya pekerjaan jasa: menerima pesanan, mengonfirmasi warna, menagih, dan menjawab keluhan. Di situ pesanan sering hilang bukan karena produksinya lambat, tetapi karena tidak ada yang mencatat.

Tiga penerapan yang murah:

- **Papan pesanan** dengan kartu per pesanan, seperti yang dirancang di bab 2, ditambah batas jumlah batch yang boleh berjalan.
- **Satu format pesanan**: nama, produk, warna, jumlah, tanggal janji, uang muka. Pesanan lisan langsung disalin ke format itu dan dibacakan ulang ke pelanggan.
- **Ukuran sederhana**: persentase pesanan tepat waktu dan rata-rata hari dari pesanan sampai kirim.

Contoh ilustrasi terpisah: rata-rata ada 9 pesanan terbuka dan 6 pesanan selesai per minggu, sehingga lead time rata-rata 9 / 6 = 1,5 minggu. Kalau pelanggan baru bertanya kapan jadi, angka ini titik awal yang lebih baik daripada tebakan, lalu disesuaikan dengan ukuran pesanannya dan ketersediaan bahan.

Perlu diingat bahwa otomasi tidak selalu jawaban. Papan tulis di dinding pabrik yang berlilin dan panas mungkin lebih andal daripada aplikasi yang harus dibuka dengan tangan kotor. Sebagai orang berlatar sistem informasi, godaanmu adalah membangun aplikasi. Jalankan dulu versi kertas beberapa minggu. Dari situ kamu tahu kolom apa yang benar-benar dipakai, dan apakah aplikasi memang diperlukan.

### Saat rencana berubah di tengah jalan

Tidak ada rencana operasi jasa yang bertahan utuh. Klien mengubah arah, orang sakit, layanan pihak ketiga mati. Yang membedakan tim yang rapi bukan tidak adanya gangguan, melainkan cara memutuskan saat gangguan datang. Sepakati dari awal siapa yang boleh mengubah urutan antrian, apa yang harus digeser bila ada kartu baru yang genting, dan bagaimana klien yang tergeser diberi tahu. Sebagai pemimpin yang biasa mendelegasikan, serahkan keputusan harian kepada satu orang pengelola antrian, lalu tinjau keputusannya pada rapat mingguan. Kalau setiap perubahan harus menunggu kamu, kamulah bottleneck berikutnya. Catat juga berapa kali urutan diubah dalam sebulan. Kalau terlalu sering, masalahnya ada pada penyaringan di pintu masuk atau pada janji penjualan, bukan pada tim pengerja.

Satu catatan penutup untuk pemimpin tim: semua alat di bab ini hanya bekerja bila orang merasa aman mengatakan bahwa pekerjaannya macet. Kalau kartu yang tua membuat pemiliknya dimarahi, papan akan segera penuh dengan status yang dibuat tampak baik, dan kamu kehilangan informasi yang paling berguna. Sambut kabar buruk yang datang awal, lalu bantu menyelesaikannya. Sikap ini sama dengan sikap terhadap laporan near miss di bab 9 dan terhadap tinjauan insiden tanpa menyalahkan.

## Studi Kasus: Semua Genting di Studio Kanvas

Studio Kanvas (fiktif), tiga orang: Raka memimpin, Sinta membuat desain dan konten, Bayu mengembangkan aplikasi. Semua angka ilustrasi.

Keadaan awal: 15 pekerjaan dibuka sekaligus, rata-rata 3 selesai per minggu, klien mengeluh, dan setiap orang merasa lembur. Permintaan masuk lewat empat jalur pesan. Peninjauan hanya dilakukan Raka. Bulan lalu ada satu rilis yang membuat formulir pemesanan klien mati selama sehari, baru diketahui dari telepon klien.

Lead time menurut Little's Law: 15 / 3 = 5 minggu.

Raka membuat perubahan bertahap:

1. Minggu 1: semua pekerjaan ditulis di satu papan. Ternyata ada 4 pekerjaan yang sudah tidak diinginkan klien.
2. Minggu 2: empat kartu itu ditutup setelah dikonfirmasi. WIP menjadi 11, lalu tidak ada kartu baru sampai turun ke 6.
3. Minggu 3: Sinta ikut meninjau pekerjaan non-kode dengan daftar periksa.
4. Minggu 4: pemantauan formulir dipasang dan prosedur rollback ditulis serta dicoba.

Setelah delapan minggu, pada keadaan yang relatif stabil, WIP rata-rata 6 dan throughput 4 per minggu.

```
Lead time baru = 6 / 4 = 1,5 minggu
```

Raka berhati-hati membaca hasil ini. Throughput naik dari 3 ke 4 mungkin karena WIP turun, mungkin karena pekerjaan bulan itu lebih kecil, atau karena tinjauan tidak lagi menumpuk di satu orang. Ia mencatat ukuran pekerjaan untuk bulan berikutnya sebelum menyimpulkan.

Pertanyaan untuk dipikirkan: langkah mana yang menurutmu paling besar dampaknya? Apa yang kamu lakukan bila klien terbesar menolak antri?

## Pertanyaan yang Sering Muncul

**Tim kami cuma dua orang. Perlukah papan Kanban?** Perlu kalau pekerjaanmu lebih banyak daripada yang bisa diingat dengan yakin. Papan di kertas pun cukup. Manfaatnya terutama memaksa keputusan tentang apa yang tidak dikerjakan sekarang.

**Bukankah orang yang menganggur itu pemborosan?** Kapasitas cadangan membuat antrian pendek. Waktu luang bisa dipakai untuk dokumentasi, pengujian, dan belajar. Yang mahal adalah pekerjaan menunggu, bukan hanya orang menunggu.

**Bagaimana kalau pekerjaan sangat berbeda ukurannya?** Pecah yang besar menjadi bagian yang bisa selesai dalam beberapa hari, atau pisahkan kelas layanan dengan batas masing-masing. Ukur cycle time per kelas.

**Apakah DevOps relevan untuk pabrik lilin?** Gagasannya ya: batch kecil, umpan balik cepat, dan belajar tanpa menyalahkan. Alatnya tidak perlu.

## Kesalahan Umum

- **Menjadwalkan orang 100%.** Antrian meledak dan tidak ada ruang untuk kejadian mendadak.
- **Membuat papan tanpa WIP limit.** Itu hanya daftar tugas yang lebih cantik.
- **Mengabaikan kolom menunggu.** Tunggu sering merupakan bagian terbesar lead time.
- **Membeli alat DevOps sebelum membenahi cara kerja.**
- **Menyebut selesai padahal belum dipakai pelanggan.**
- **Mengotomasi proses yang seharusnya dihapus.**
- **Memasukkan data klien ke alat AI tanpa izin dan tanpa memeriksa syaratnya.**
- **Memakai ukuran tim untuk menilai individu.** Angkanya akan direkayasa.

## Rangkuman

Jasa dan software tidak bisa distok, melibatkan pelanggan, dan bervariasi, sehingga antrian menjadi masalah utama. Pada model satu pelayan, waktu tunggu meledak ketika utilisasi mendekati 100%. Little's Law menghubungkan WIP, throughput, dan lead time: menurunkan WIP memendekkan lead time tanpa menyuruh orang lebih cepat. Kanban membuat pekerjaan terlihat, membatasi WIP, dan menarik pekerjaan sesuai kesanggupan. DevOps menyatukan pembuatan dan pengoperasian dengan batch kecil, otomasi, dan umpan balik, diukur dari kecepatan sekaligus stabilitas. Otomasikan setelah proses disederhanakan, dan periksa hasil AI sebelum sampai ke pelanggan.

## Glosarium

- **Blameless postmortem**: tinjauan insiden tanpa mencari kambing hitam.
- **Cumulative flow diagram**: grafik jumlah kartu per tahap dari waktu ke waktu.
- **CI/CD**: integrasi serta pengiriman atau penyebaran perubahan secara otomatis dan sering.
- **Definition of done**: syarat tertulis sebuah pekerjaan dianggap selesai.
- **DevOps**: cara kerja yang menyatukan pengembangan dan operasi.
- **Expedite**: jalur khusus untuk pekerjaan genting.
- **Flow efficiency**: porsi cycle time saat pekerjaan benar-benar dikerjakan.
- **Kanban**: sistem tarik dengan visualisasi dan batas WIP.
- **Lead time**: waktu dari permintaan sampai diterima pelanggan.
- **M/M/1**: model antrian satu pelayan dengan kedatangan dan pelayanan acak.
- **Runbook**: panduan langkah untuk pekerjaan operasional dan pemulihan gangguan.
- **RPA**: robotic process automation.
- **SLA**: perjanjian tingkat layanan.
- **Throughput**: jumlah pekerjaan selesai per satuan waktu.
- **Utang teknis**: jalan pintas yang menambah biaya pengerjaan di masa depan.
- **WIP**: pekerjaan yang sudah dimulai dan belum selesai.

## Soal Latihan

### A. Konsep

1. Sebutkan tiga ciri jasa yang membuat operasinya berbeda dari pabrik lilin.
2. Mengapa antrian bisa muncul walaupun kapasitas rata-rata melebihi permintaan rata-rata?
3. Apa beda sistem tarik dan dorong?
4. Mengapa WIP limit memaksa masalah muncul ke permukaan?
5. Apa beda continuous delivery dan continuous deployment?
6. Mengapa kecepatan dan stabilitas rilis bisa naik bersamaan?
7. Sebutkan urutan sebelum mengotomasi sebuah proses.

### B. Hitungan dan Penerapan

Semua angka ilustrasi.

1. Loket layanan klien: λ = 9 per hari, μ = 12 per hari. Hitung utilisasi, L, Lq, W, dan Wq (dalam jam, hari kerja 8 jam).
2. Dari soal 1, λ naik menjadi 11. Hitung W baru dalam jam dan bandingkan.
3. Sebuah tim punya WIP rata-rata 18 dan menyelesaikan 6 kartu per minggu. Berapa lead time? Berapa WIP agar lead time 1,5 minggu dengan throughput sama?
4. Empat kartu punya cycle time 5, 7, 12, dan 8 hari, dengan waktu aktif 1, 2, 2, dan 1 hari. Hitung rata-rata cycle time dan flow efficiency.
5. Dalam sebulan ada 25 rilis dan 4 bermasalah. Hitung change failure rate. Kalau target ketersediaan 99,5% dan bulan 30 hari, berapa menit gangguan yang masih boleh?
6. Tugas manual 45 menit per hari, 20 hari per bulan. Otomasi butuh 36 jam dan pemeliharaan 3 jam per bulan. Berapa bulan balik modal waktunya?

### C. Kasus

**C1.** Klien Studio Kanvas minta "semua selesai minggu ini" untuk lima pekerjaan, sementara tim sanggup dua. Susun jawaban dan aturan operasinya.

**C2.** Pelita Jaya menerima pesanan lewat telepon, pesan singkat, dan datang langsung, lalu sering ada yang terlupa. Rancang papan pesanan dengan kolom, WIP limit, dan aturan pindah.

## Tugas Lapangan: Papan Aliran Dua Minggu

1. Pilih satu tim atau satu alur: pekerjaan software, konten, atau pesanan lilin.
2. Kumpulkan semua pekerjaan terbuka, termasuk yang hanya ada di chat.
3. Buat papan sesuai langkah nyata dan tetapkan WIP limit awal.
4. Tulis definition of done dan definisi genting.
5. Catat tanggal mulai dan selesai selama minimal dua minggu.
6. Hitung throughput, cycle time rata-rata, flow efficiency kira-kira, dan lead time menurut Little's Law.
7. Tulis satu perubahan yang akan dicoba bulan depan, ukurannya, dan kapan dievaluasi.

Dua minggu terlalu pendek untuk kesimpulan pasti. Anggap hasilnya sebagai garis awal.

## Bacaan Lanjutan

- Gene Kim, Kevin Behr, dan George Spafford, *The Phoenix Project*.
- Gene Kim, Jez Humble, Patrick Debois, dan John Willis, *The DevOps Handbook*.
- Nicole Forsgren, Jez Humble, dan Gene Kim, *Accelerate*.
- David J. Anderson, *Kanban: Successful Evolutionary Change for Your Technology Business*.
- Donald G. Reinertsen, *The Principles of Product Development Flow*.
