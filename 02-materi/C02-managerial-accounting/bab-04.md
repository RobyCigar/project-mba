# Bab 4. Alokasi Overhead dan Activity-Based Costing

> C02 Managerial Accounting. Di bab 3 overhead dibagikan dengan satu tarif per jam kerja. Bab ini menunjukkan kapan cara itu menyesatkan dan apa gantinya. Semua angka adalah **angka ilustrasi** dan **ilustrasi terpisah** dari data baku Pelita Jaya di C01.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan mengapa overhead harus dialokasikan dan mengapa hasil alokasi adalah model, bukan fakta.
2. Memilih pemicu biaya (cost driver) dengan alasan sebab-akibat.
3. Menghitung biaya produk dengan tarif tunggal, tarif per departemen, dan activity-based costing (ABC).
4. Mengenali distorsi biaya dan subsidi silang antar produk.
5. Menerapkan ABC berbasis waktu (time-driven ABC) pada usaha jasa.
6. Menilai apakah ABC layak diterapkan, dan memakai hasilnya untuk bertindak, bukan hanya melapor.

Ukuran keberhasilan praktisnya: kamu bisa berkata "produk ini terlihat untung karena cara kita membagi biaya, bukan karena memang untung", lengkap dengan angkanya.

## Cara Belajar Bab Ini

Siapkan satu spreadsheet. Ketik ulang data contoh di 4.4, hitung sendiri dengan tiga metode, baru cocokkan. Bab ini terasa berat di angka, tetapi intinya satu: **biaya per produk berubah tergantung cara kamu membaginya, padahal total biayanya tidak berubah sama sekali**. Simpan kalimat itu di kepala saat membaca.

## 4.1 Mengapa Overhead Jadi Masalah

Bahan langsung mudah ditelusuri: kamu tahu berapa kilogram parafin masuk ke sebuah batch. Upah langsung juga cukup mudah. Tetapi gas untuk memanaskan panci dipakai bergantian, orang yang membersihkan cetakan mengerjakan semua produk, sewa tempat menaungi semuanya, dan waktu Pak Hasan memeriksa warna tidak menempel di satu lilin.

Biaya seperti ini disebut **biaya tidak langsung** atau **overhead**. Ia tidak bisa diabaikan, karena harus tertutup oleh harga jual. Ia juga tidak bisa ditelusuri dengan murah. Jadi kita **mengalokasikan** (allocate): membagikan biaya ke objek biaya memakai suatu aturan.

Aturan itu adalah pilihan. Karena pilihan, hasilnya adalah **model**: penyederhanaan yang berguna kalau mendekati kenyataan dan menyesatkan kalau jauh darinya. Tidak ada angka "biaya sebenarnya" yang tunggal untuk overhead bersama. Yang ada adalah angka yang cukup baik untuk mengambil keputusan tertentu.

### Mengapa dulu tidak terasa

Di banyak pabrik lama, biaya terbesar adalah bahan dan upah, sementara produknya sedikit dan mirip. Membagi overhead berdasarkan jam kerja tidak banyak merusak. Ketika produk makin beragam, pesanan makin kecil, mesin dan sistem pendukung makin besar, porsi overhead naik dan cara lama mulai membuat kesalahan besar. Inilah konteks munculnya ABC, yang dipopulerkan akademisi seperti Robert Kaplan dan Robin Cooper pada akhir 1980-an.

## 4.2 Pemicu Biaya

**Pemicu biaya** (cost driver) adalah sesuatu yang, kalau bertambah, cenderung membuat biaya bertambah. Alokasi yang baik mengikuti sebab-akibat.

| Biaya | Pemicu yang masuk akal | Pemicu yang lemah |
|---|---|---|
| Gas dan listrik pelelehan | Kilogram parafin atau jam pemanasan | Jumlah pelanggan |
| Ganti warna dan pasang cetakan | Jumlah setup atau batch | Jumlah unit |
| Pemeriksaan kualitas | Jam atau jumlah pemeriksaan | Jam kerja total |
| Memesan dan menerima bahan | Jumlah pesanan pembelian | Kilogram saja |
| Pengemasan dan pengiriman | Jumlah pesanan kirim | Nilai penjualan |
| Sewa bangunan | Luas area atau jam pemakaian | Jumlah unit |

Cara menemukan pemicu: berdiri di lantai produksi dan tanyakan "kenapa biaya ini muncul? Apa yang membuatnya lebih besar minggu ini dibanding minggu lalu?" Kalau jawabannya "karena banyak ganti warna", pemicunya adalah jumlah ganti warna, bukan jumlah lilin.

Pemicu juga harus bisa diukur dengan murah. Pemicu sempurna yang perlu satu orang penuh untuk mencatatnya lebih buruk daripada pemicu cukup baik yang dicatat dalam lima detik.

### Dua jenis pemicu

- **Transaction driver**: menghitung berapa kali sesuatu terjadi, misalnya jumlah setup. Murah, tetapi menganggap setiap setup sama beratnya.
- **Duration driver**: menghitung berapa lama, misalnya menit setup. Lebih tepat bila lamanya sangat bervariasi, misalnya ganti dari warna gelap ke putih jauh lebih lama daripada sebaliknya.

### Menguji apakah sebuah pemicu masuk akal

Intuisi perlu diuji dengan data, walaupun data itu sederhana. Misalkan Dina ingin tahu apakah tagihan gas lebih mengikuti kilogram parafin atau jumlah unit. Ia mencatat empat bulan (ilustrasi terpisah):

| Bulan | Kg parafin | Jumlah unit | Biaya gas (Rp) | Gas per kg (Rp) | Gas per unit (Rp) |
|---|---|---|---|---|---|
| 1 | 800 | 10.000 | 1.700.000 | 2.125 | 170 |
| 2 | 1.000 | 10.000 | 2.100.000 | 2.100 | 210 |
| 3 | 1.200 | 9.000 | 2.500.000 | 2.083 | 278 |
| 4 | 900 | 12.000 | 1.900.000 | 2.111 | 158 |

Gas per kilogram hampir tidak berubah, sedangkan gas per unit naik turun jauh. Kilogram jelas pemicu yang lebih baik. Pada bulan 4, unitnya paling banyak tetapi gas per unitnya paling rendah, karena yang dibuat lilin kecil.

Empat titik data tidak membuktikan apa pun secara statistik, dan ada faktor lain seperti harga gas, kebocoran, atau cara menyalakan kompor. Namun uji kasar seperti ini sudah cukup untuk menolak pemicu yang jelas salah. Alat yang lebih teliti, seperti regresi, ada di C05 Statistik dan Analitik Bisnis.

Perhatikan juga bahwa sebagian biaya punya bagian tetap dan bagian variabel, seperti yang kamu pelajari di bab 1. Listrik yang punya biaya beban bulanan, misalnya, tidak turun ke nol saat produksi berhenti. Untuk bagian tetap, pemicu volume akan selalu tampak meleset.

## 4.3 Tiga Tingkat Kecanggihan

1. **Tarif tunggal** (plantwide rate): satu tarif untuk seluruh pabrik, misalnya per jam kerja langsung.
2. **Tarif per departemen** (departmental rate): tiap departemen punya tarif dan pemicu sendiri.
3. **Activity-based costing** (ABC): biaya dikelompokkan menurut **aktivitas**, lalu dibebankan ke produk berdasarkan seberapa banyak produk memakai aktivitas itu.

Alurnya pada ABC:

```
Sumber daya (gaji, gas, sewa)
   --> Kelompok biaya per aktivitas (activity cost pool)
   --> Tarif per pemicu aktivitas
   --> Produk, pelanggan, atau proyek
```

Makin tinggi tingkatnya, makin banyak data yang dibutuhkan. Makin tinggi bukan berarti selalu lebih baik.

## 4.4 Contoh: Tiga Lilin Pelita Jaya

### Data satu bulan (angka ilustrasi)

| Data | Putih polos | Warna | Aroma hias |
|---|---|---|---|
| Unit diproduksi | 8.000 | 1.500 | 500 |
| Bahan langsung per unit (Rp) | 2.000 | 2.600 | 4.500 |
| Jam kerja langsung per unit | 0,02 | 0,04 | 0,12 |
| Total jam kerja langsung | 160 | 60 | 60 |
| Harga jual per unit (Rp) | 3.800 | 6.000 | 14.000 |

Upah langsung Rp 18.000 per jam, jadi upah per unit: putih Rp 360, warna Rp 720, hias Rp 2.160. Overhead bulanan Rp 11.200.000, total jam kerja langsung 280 jam.

### Metode 1: tarif tunggal

```
Tarif = 11.200.000 / 280 jam = Rp 40.000 per jam kerja langsung
```

| Komponen per unit (Rp) | Putih | Warna | Hias |
|---|---|---|---|
| Bahan | 2.000 | 2.600 | 4.500 |
| Upah | 360 | 720 | 2.160 |
| Overhead (jam x 40.000) | 800 | 1.600 | 4.800 |
| **Biaya per unit** | **3.160** | **4.920** | **11.460** |
| Harga jual | 3.800 | 6.000 | 14.000 |
| **Margin per unit** | **640** | **1.080** | **2.540** |

Menurut tarif tunggal, semua produk untung, dan lilin hias adalah bintang. Wajar kalau Dina tergoda mendorong penjualan lilin hias.

### Metode 2: ABC

Dina mengamati pekerjaan selama beberapa minggu dan mengelompokkan overhead menjadi enam aktivitas.

| Aktivitas | Biaya (Rp) | Pemicu | Putih | Warna | Hias | Total pemicu | Tarif (Rp) |
|---|---|---|---|---|---|---|---|
| Setup: ganti warna dan cetakan | 3.600.000 | Jumlah setup | 4 | 10 | 10 | 24 | 150.000 |
| Pelelehan | 2.500.000 | Kg parafin | 800 | 150 | 50 | 1.000 | 2.500 |
| Pemeriksaan dan perbaikan | 1.500.000 | Jam QC | 10 | 15 | 35 | 60 | 25.000 |
| Pesan dan tangani bahan | 1.200.000 | Jumlah pesanan beli | 4 | 8 | 12 | 24 | 50.000 |
| Siapkan pengiriman | 1.000.000 | Jumlah pesanan kirim | 10 | 15 | 25 | 50 | 20.000 |
| Fasilitas (sewa, penyusutan) | 1.400.000 | Jam kerja langsung | 160 | 60 | 60 | 280 | 5.000 |
| **Total** | **11.200.000** | | | | | | |

Sekarang bebankan tarif dikalikan pemicu yang dipakai tiap produk.

| Aktivitas (Rp) | Putih | Warna | Hias | Total |
|---|---|---|---|---|
| Setup | 600.000 | 1.500.000 | 1.500.000 | 3.600.000 |
| Pelelehan | 2.000.000 | 375.000 | 125.000 | 2.500.000 |
| Pemeriksaan | 250.000 | 375.000 | 875.000 | 1.500.000 |
| Pesan bahan | 200.000 | 400.000 | 600.000 | 1.200.000 |
| Pengiriman | 200.000 | 300.000 | 500.000 | 1.000.000 |
| Fasilitas | 800.000 | 300.000 | 300.000 | 1.400.000 |
| **Total overhead** | **4.050.000** | **3.250.000** | **3.900.000** | **11.200.000** |
| Unit | 8.000 | 1.500 | 500 | |
| **Overhead per unit** | **506** | **2.167** | **7.800** | |

Total overhead tetap Rp 11.200.000. Yang berubah hanya pembagiannya.

| Per unit (Rp) | Putih | Warna | Hias |
|---|---|---|---|
| Bahan dan upah | 2.360 | 3.320 | 6.660 |
| Overhead ABC | 506 | 2.167 | 7.800 |
| **Biaya ABC** | **2.866** | **5.487** | **14.460** |
| Harga jual | 3.800 | 6.000 | 14.000 |
| **Margin ABC** | **934** | **513** | **-460** |

Lilin hias yang tadinya untung Rp 2.540 per unit ternyata **rugi** Rp 460 per unit. Lilin putih, yang dianggap biasa saja, justru yang paling menyokong usaha.

Catatan tentang laporan keuangan: biaya pengiriman ke pelanggan pada dasarnya biaya penjualan, sehingga tidak masuk nilai persediaan untuk pelaporan. ABC untuk keputusan manajemen boleh memasukkannya. Untuk perlakuan akuntansi dan pajak yang berlaku, cek aturan terbaru. Simpan dua angka itu terpisah agar tidak tertukar.

### Dari mana angka biaya aktivitas berasal

Tabel aktivitas di atas tidak muncul dari buku besar. Buku besar mencatat biaya menurut jenisnya (gaji, listrik, sewa), bukan menurut aktivitasnya. Jadi ada **tahap pertama**: membagi tiap jenis biaya ke aktivitas. Dina melakukannya dengan wawancara, pengamatan, meteran listrik seadanya, dan perkiraan luas area.

| Jenis biaya (Rp) | Setup | Leleh | Periksa | Pesan bahan | Kirim | Fasilitas | Total |
|---|---|---|---|---|---|---|---|
| Upah tidak langsung | 2.800.000 | 0 | 1.000.000 | 700.000 | 500.000 | 0 | 5.000.000 |
| Gas dan listrik | 300.000 | 2.300.000 | 100.000 | 0 | 100.000 | 0 | 2.800.000 |
| Sewa dan penyusutan | 200.000 | 200.000 | 100.000 | 100.000 | 0 | 1.400.000 | 2.000.000 |
| Perlengkapan dan lain-lain | 300.000 | 0 | 300.000 | 400.000 | 400.000 | 0 | 1.400.000 |
| **Total aktivitas** | 3.600.000 | 2.500.000 | 1.500.000 | 1.200.000 | 1.000.000 | 1.400.000 | 11.200.000 |

Jumlah ke samping dan ke bawah harus sama dengan total overhead. Ini pemeriksaan pertama yang wajib.

Untuk upah, pertanyaan yang dipakai Dina sederhana: "Dalam seminggu biasa, waktumu paling banyak habis untuk apa?" Hasilnya perkiraan, dan itu tidak apa-apa selama ditulis sebagai perkiraan. Yang perlu dihindari adalah dua hal. Pertama, orang menjawab seperti yang menurutnya ingin didengar. Kedua, angka ditanyakan pada minggu yang tidak biasa, misalnya menjelang hari raya saat pesanan menumpuk. Ambil beberapa minggu yang berbeda.

Kalau ayahmu atau anggota keluarga bekerja tanpa gaji, waktunya tetap biaya ekonomi. Catatan akuntansi mungkin tidak memuatnya, tetapi untuk keputusan harga masukkan upah yang wajar, beri label "perkiraan". Kalau tidak, usaha terlihat menguntungkan hanya karena ada orang yang bekerja gratis, dan keuntungan itu hilang saat orang itu digantikan karyawan.

## 4.5 Hierarki Aktivitas

Mengapa hasilnya bergeser sejauh itu? Karena tidak semua biaya naik mengikuti jumlah unit. ABC lazim mengelompokkan aktivitas menjadi empat tingkat:

| Tingkat | Naik karena | Contoh lilin | Contoh software |
|---|---|---|---|
| Unit | Tiap unit dibuat | Parafin, listrik pelelehan per kg | Biaya server per pengguna aktif |
| Batch | Tiap batch atau pesanan | Setup cetakan, ganti warna, pemeriksaan contoh | Rilis dan pengujian tiap versi |
| Produk | Keberadaan suatu jenis produk | Pengembangan wangi baru, desain kemasan | Pemeliharaan satu modul atau satu aplikasi |
| Fasilitas | Keberadaan usaha | Sewa, keamanan, pembukuan | Sewa tempat, administrasi umum |

Tarif tunggal berbasis jam kerja memperlakukan semua biaya seperti biaya tingkat unit. Akibatnya produk bervolume besar menanggung bagian biaya setup yang bukan buatannya, sedangkan produk bervolume kecil yang sering ganti cetakan menanggung terlalu sedikit.

Biaya tingkat fasilitas paling sulit dibagikan secara sebab-akibat. Ada dua pendekatan: dibagikan dengan pemicu yang disepakati (seperti di contoh) atau tidak dialokasikan sama sekali dan dibiarkan ditutup oleh total margin produk. Untuk keputusan menghentikan produk, pendekatan kedua sering lebih jujur, karena sewa tidak hilang kalau satu produk dihentikan.

### Cek cepat: pangsa overhead dibanding pangsa volume

Cara mudah melihat mengapa hasil bergeser adalah membandingkan pangsa tiap produk.

| Ukuran | Putih | Warna | Hias |
|---|---|---|---|
| Pangsa unit | 80% | 15% | 5% |
| Pangsa jam kerja langsung | 57% | 21% | 21% |
| Pangsa setup | 17% | 42% | 42% |
| Pangsa pesanan beli | 17% | 33% | 50% |
| Pangsa overhead menurut ABC | 36% | 29% | 35% |

Lilin hias hanya 5% dari unit, tetapi memakai sekitar 42% setup dan separuh pesanan beli bahan, karena desainnya membutuhkan wangi, pewarna, dan kemasan yang beragam. Tarif berbasis jam kerja hanya membebankan sekitar 21% overhead ke hias, sedangkan ABC sekitar 35%.

Tabel pangsa ini bisa dibuat sebelum menghitung ABC lengkap. Kalau pangsa unit, jam, dan aktivitas pendukung hampir sama untuk semua produk, ABC tidak akan banyak mengubah apa pun dan kamu boleh berhenti di tarif tunggal. Kalau berbeda jauh seperti di sini, lanjutkan.

## 4.6 Distorsi dan Subsidi Silang

**Subsidi silang** (cross-subsidization) terjadi ketika satu produk terlihat lebih mahal dari kenyataannya sehingga menanggung biaya produk lain yang terlihat lebih murah. Di contoh tadi:

| Per unit (Rp) | Putih | Warna | Hias |
|---|---|---|---|
| Biaya tarif tunggal | 3.160 | 4.920 | 11.460 |
| Biaya ABC | 2.866 | 5.487 | 14.460 |
| Selisih | 294 terlalu mahal | 567 terlalu murah | 3.000 terlalu murah |

Kalikan dengan volume: putih menanggung kelebihan 294 x 8.000 = sekitar Rp 2.350.000. Warna kurang 567 x 1.500 = Rp 850.000 dan hias kurang 3.000 x 500 = Rp 1.500.000. Jumlah kekurangan Rp 2.350.000 sama dengan kelebihan di putih. Alokasi hanya memindahkan biaya antar produk.

### Ciri produk yang tersubsidi

- Volume kecil tetapi banyak variasi.
- Memerlukan setup, penyesuaian, atau pemeriksaan ekstra.
- Pesanannya kecil dan sering.
- Menang tender atau cepat laku padahal harga sama atau lebih murah daripada pesaing.

Tanda terakhir patut dicurigai. Kalau pelanggan berebut produk yang kamu anggap paling menguntungkan, tanyakan apakah mereka berebut karena harganya di bawah biaya.

### Spiral kematian

Misalkan Dina memakai tarif tunggal untuk menghentikan produk. Kalau lilin hias dihentikan dan hanya Rp 1.200.000 overhead yang benar-benar hilang, sisa overhead Rp 10.000.000 dibagi ke 220 jam (putih 160 dan warna 60).

```
Tarif baru = 10.000.000 / 220 = sekitar Rp 45.455 per jam
Overhead putih per unit = 0,02 x 45.455 = Rp 909 (sebelumnya Rp 800)
Overhead warna per unit = 0,04 x 45.455 = Rp 1.818 (sebelumnya Rp 1.600)
```

Kalau harga produk tersisa dinaikkan mengikuti biaya baru, sebagian pelanggan pergi, volume turun, tarif naik lagi, dan seterusnya. Pola ini disebut **death spiral**. Penyebabnya adalah membagi biaya yang tidak hilang ke volume yang makin kecil.

## 4.7 Tarif per Departemen: Jalan Tengah

Sebelum ABC, banyak usaha memakai tarif per departemen. Contoh (ilustrasi terpisah, total overhead tetap Rp 11.200.000):

- Departemen pelelehan dan pencetakan: overhead Rp 6.000.000, pemicu kg parafin (1.000 kg), tarif Rp 6.000 per kg.
- Departemen finishing: overhead Rp 5.200.000, pemicu jam finishing (putih 100, warna 100, hias 60, total 260), tarif Rp 20.000 per jam.

| Per produk | Putih | Warna | Hias |
|---|---|---|---|
| Pelelehan (kg x 6.000) | 4.800.000 | 900.000 | 300.000 |
| Finishing (jam x 20.000) | 2.000.000 | 2.000.000 | 1.200.000 |
| Total overhead | 6.800.000 | 2.900.000 | 1.500.000 |
| Overhead per unit | 850 | 1.933 | 3.000 |

Perhatikan lilin hias: Rp 3.000 per unit di sini, lebih kecil daripada Rp 4.800 versi tarif tunggal, dan jauh dari Rp 7.800 versi ABC. **Lebih rinci belum tentu lebih dekat.** Tarif departemen tetap buta terhadap biaya setingkat batch, karena setup 10 kali untuk 500 unit hias tersembunyi di dalam angka departemen. Tambahan rincian harus mengikuti penyebab biaya, bukan sekadar menambah jumlah tarif.

### Bila ada departemen pendukung

Di usaha yang lebih besar, sebagian departemen tidak membuat produk, hanya melayani departemen produksi, misalnya perawatan alat dan gudang. Biayanya dipindahkan dulu ke departemen produksi, baru dibagikan ke produk. Cara paling sederhana disebut **metode langsung** (direct method): biaya departemen pendukung dibagikan hanya ke departemen produksi, mengabaikan jasa antar pendukung.

Contoh (ilustrasi terpisah): perawatan Rp 1.200.000 dibagi menurut jam perbaikan (pelelehan 75%, finishing 25%), dan gudang Rp 800.000 menurut jumlah permintaan bahan (pelelehan 60%, finishing 40%).

| Departemen produksi | Biaya sendiri (Rp) | Dari perawatan (Rp) | Dari gudang (Rp) | Total (Rp) |
|---|---|---|---|---|
| Pelelehan | 4.000.000 | 900.000 | 480.000 | 5.380.000 |
| Finishing | 3.000.000 | 300.000 | 320.000 | 3.620.000 |
| **Total** | 7.000.000 | 1.200.000 | 800.000 | 9.000.000 |

Ada metode yang memperhitungkan jasa antar departemen pendukung (step-down dan reciprocal). Untuk usaha berisi beberapa orang, itu tidak diperlukan. Yang penting kamu tahu bahwa tarif departemen sudah membawa biaya pendukung di dalamnya, dan dasar pemindahannya juga pilihan yang bisa diperdebatkan.

## 4.8 Time-Driven ABC untuk Usaha Jasa

ABC klasik meminta karyawan memperkirakan persentase waktunya untuk tiap aktivitas. Di usaha kecil ini melelahkan dan angkanya cenderung berjumlah 100%, seolah tidak pernah ada waktu kosong. Kaplan dan Steven Anderson mengusulkan **time-driven ABC** (TDABC) pada 2004. Cukup dua perkiraan:

1. **Biaya kapasitas per jam**: total biaya tim dibagi jam **kapasitas praktis**.
2. **Waktu** yang dibutuhkan tiap aktivitas atau transaksi.

### Contoh Studio Kanvas

Studio Kanvas (fiktif) mengeluarkan Rp 39.000.000 per bulan (gaji Rp 30.000.000 dan overhead Rp 9.000.000). Kapasitas praktis tiga orang diperkirakan 390 jam, yaitu 130 jam per orang, termasuk waktu klien yang tidak bisa ditagihkan.

```
Biaya kapasitas per jam = 39.000.000 / 390 = Rp 100.000
```

Di bab 3 jam yang ditagihkan 360 dan menghasilkan tarif lain. Keduanya sah untuk tujuan berbeda: bab 3 menentukan biaya jam yang ditagihkan ke proyek, sedangkan TDABC memasukkan seluruh waktu melayani klien, termasuk rapat dan dukungan.

Dua klien dengan paket bulanan:

| Aktivitas (jam) | Klien A | Klien B |
|---|---|---|
| Pengembangan | 30 | 35 |
| Rapat | 4 | 16 |
| Revisi | 6 | 24 |
| Dukungan dan bug | 2 | 20 |
| **Total jam** | **42** | **95** |

| Klien | Biaya (Rp) | Biaya langganan (Rp) | Margin (Rp) |
|---|---|---|---|
| A | 4.200.000 | 8.000.000 | 3.800.000 |
| B | 9.500.000 | 10.000.000 | 500.000 |

Klien B membayar lebih mahal dan tampak lebih penting, tetapi hampir tidak menyumbang laba. Ini bukan berarti B harus dilepas. Pilihannya: batasi jam rapat di kontrak, tetapkan putaran revisi, buat panduan atau dokumentasi untuk mengurangi permintaan dukungan, atau naikkan harga pada perpanjangan.

### Kapasitas menganggur

Kalau total jam terpakai bulan itu 300 dari 390, ada 90 jam kosong senilai Rp 9.000.000. Jangan membebankannya diam-diam ke klien. Tampilkan sebagai baris tersendiri, karena itu keputusan manajemen: isi dengan penjualan, bangun produk sendiri, atau sesuaikan kapasitas.

### Di pabrik

TDABC juga bisa dipakai di pabrik, misalnya "waktu setup dari putih ke merah 20 menit, dari merah ke putih 45 menit". Kalau biaya kapasitas tim setup diketahui per menit, biaya setiap urutan produksi bisa dihitung dan dijadwalkan agar ganti warna murah.

### Menyusun persamaan waktu

Kekuatan TDABC terasa ketika waktu sebuah aktivitas berbeda-beda menurut kerumitan. Alih-alih membuat banyak aktivitas, kamu membuat **persamaan waktu** (time equation). Contoh untuk satu rilis fitur di Studio Kanvas (ilustrasi terpisah):

```
Menit per rilis = 240 (dasar)
                + 180 jika ada perubahan basis data
                + 120 jika ada integrasi pembayaran
                +  60 per perangkat tambahan yang diuji
```

Sebuah rilis dengan perubahan basis data dan dua perangkat tambahan memakan 240 + 180 + 120 = 540 menit, atau 9 jam. Pada biaya kapasitas Rp 100.000 per jam, biayanya Rp 900.000. Rilis sederhana hanya 240 menit, atau Rp 400.000.

Persamaan waktu punya dua kegunaan tambahan. Pertama, estimasi penawaran menjadi lebih konsisten antar orang. Kedua, ia bisa diperiksa: bandingkan jam perkiraan dengan timesheet, lalu perbaiki angkanya. Hal yang sama bisa dibuat untuk pabrik, misalnya waktu satu batch = waktu dasar + tambahan untuk warna khusus + tambahan untuk kemasan bertali.

### Bila layanan memakai AI atau layanan berbayar per pemakaian

Studio Kanvas yang menambah fitur berbasis AI akan menghadapi biaya yang naik mengikuti pemakaian pengguna, misalnya tagihan model atau server per permintaan. Perlakukan itu sebagai biaya tingkat unit dengan pemicu sendiri, misalnya jumlah permintaan per klien, dan jangan leburkan ke overhead studio. Kalau dilebur, klien yang sangat aktif disubsidi klien yang jarang memakai. Harga layanan semacam ini cepat berubah, jadi cek yang terbaru sebelum menghitung.

## 4.9 Dari Angka ke Tindakan

ABC yang hanya menghasilkan laporan adalah pemborosan. Penggunaan angka untuk memperbaiki cara kerja disebut **activity-based management** (ABM). Untuk lilin hias Pelita Jaya, pilihannya:

1. **Kurangi setup.** Jadwalkan produksi dari warna terang ke gelap, gabungkan pesanan warna sama, standarkan ukuran cetakan.
2. **Kurangi pemeriksaan ulang.** Cari penyebab cacat: suhu tuang, jenis sumbu, urutan memasukkan pewangi.
3. **Ubah syarat pesanan.** Minimum pesanan per desain, biaya cetakan khusus di awal, atau harga lebih tinggi untuk jumlah kecil.
4. **Naikkan harga** bila pelanggan menghargai desainnya.
5. **Hentikan** hanya setelah memeriksa apa yang benar-benar hilang (bab 8).

### Peringatan penting: biaya tidak hilang sendiri

Kalau setup lilin hias turun dari 10 menjadi 6, laporan ABC menunjukkan hemat 4 x 150.000 = Rp 600.000. Uang itu **tidak otomatis** tersimpan. Pekerja tetap digaji dan sewa tetap dibayar. Penghematan baru nyata kalau kapasitas yang bebas dipakai (produksi tambahan yang terjual) atau dikurangi (lembur turun, pembelian jasa luar berkurang). ABC memberi tahu di mana kapasitas dipakai. Ia tidak menghapus biaya.

### Melibatkan orang

Minta pendapat orang yang mengerjakan setup. Mereka sering sudah tahu mengapa setup lama. Jelaskan bahwa data dipakai untuk memperbaiki alur, bukan mencari siapa yang lambat. Kalau data berubah jadi alat hukuman, angka yang kamu terima akan tidak jujur.

### Contoh: menjadwalkan urutan warna

Ganti dari warna terang ke gelap biasanya cukup dibilas, sedangkan dari gelap ke terang panci harus dibersihkan sampai tuntas. Misalkan (ilustrasi terpisah) ganti terang ke gelap 15 menit, gelap ke terang 60 menit. Minggu ini ada empat warna: putih, merah, kuning, biru.

| Urutan | Perpindahan | Total menit |
|---|---|---|
| Sesuai datangnya pesanan: putih, merah, kuning, biru | 15 + 60 + 15 | 90 |
| Dari terang ke gelap: putih, kuning, merah, biru | 15 + 15 + 15 | 45 |

Setengah waktu setup bisa hilang tanpa membeli alat apa pun. Jumlah setup sama, yaitu tiga, sehingga pemicu berbasis jumlah setup tidak akan menunjukkan perbaikan ini. Di sinilah pemicu berbasis durasi lebih berguna. Sebelum menerapkannya, periksa tanggal kirim: urutan yang hemat tidak boleh membuat pesanan mendesak terlambat. Tanyakan juga ayahmu, karena orang berpengalaman sering sudah mengurutkan warna secara naluriah, dan pengetahuan itu layak ditulis menjadi aturan.

### Contoh: biaya desain untuk pesanan kecil

Lilin hias di contoh 4.4 dibuat 500 unit dengan 10 setup, rata-rata 50 unit per setup, sehingga biaya setup Rp 3.000 per unit. Bila syarat minimum dinaikkan menjadi 100 unit per desain dan setup turun menjadi 5, biaya setup hias menjadi 5 x 150.000 = Rp 750.000, atau Rp 1.500 per unit. Alternatifnya, tagih biaya persiapan desain sebesar Rp 150.000 per setup kepada pemesan, terpisah dari harga lilin.

Kedua aturan punya risiko. Sebagian pelanggan kecil mungkin pergi, volume hias turun, dan penghematan setup baru menjadi uang kalau waktu yang bebas dipakai. Uji dulu pada pelanggan baru, ukur selama dua atau tiga bulan, lalu putuskan. Tarif Rp 150.000 per setup sendiri hanya sahih pada tingkat kapasitas saat ini.

## 4.10 Apakah ABC Layak?

ABC bernilai kalau beberapa hal berikut benar:

- Overhead merupakan porsi besar biaya.
- Produk, pelanggan, atau proyek sangat berbeda dalam volume dan kerumitan.
- Keputusan penting (harga, bauran, menerima pesanan) bergantung pada biaya per unit.
- Persaingan ketat dan margin tipis.
- Data pemicu bisa dikumpulkan dengan murah.

ABC berlebihan kalau produk hampir seragam, overhead kecil, atau tidak ada keputusan yang akan berubah.

### Langkah penerapan versi kecil

1. **Pilih pertanyaan.** Misalnya "apakah lilin hias untung?"
2. **Daftar aktivitas**, cukup lima sampai tujuh.
3. **Kumpulkan biaya** tiga bulan, lalu bagi ke aktivitas lewat wawancara dan pengamatan.
4. **Pilih pemicu** yang murah diukur.
5. **Hitung** biaya per produk, lalu **uji kepekaan**: ubah perkiraan 20% dan lihat apakah kesimpulan berubah. Kalau tidak, perkiraan itu cukup baik.
6. **Bertindak** pada satu atau dua temuan, lalu ulangi pengukuran setelah tiga bulan.

Contoh uji kepekaan: kalau biaya setup ternyata 20% lebih kecil (Rp 2.880.000) dan selisih Rp 720.000 itu pindah ke fasilitas, overhead hias per unit turun dari 7.800 menjadi sekitar 7.500 (setup 10 x 120.000 = 1.200.000, fasilitas 60 jam dari 280 x 2.120.000 = sekitar 454.000, total overhead sekitar 3.754.000, per unit 7.509). Margin tetap negatif (14.000 - 6.660 - 7.509 = -169). Kesimpulan "hias belum untung" cukup kuat.

### Keterbatasan

- Biaya fasilitas tetap dibagi dengan aturan yang bisa diperdebatkan.
- Perkiraan waktu bisa bias.
- Biaya ABC adalah biaya penuh. Untuk keputusan jangka pendek yang relevan hanya biaya yang berubah karena keputusan itu (bab 1 dan bab 8).
- Model yang tidak diperbarui cepat usang.

### Kapasitas praktis dalam tarif aktivitas

Tarif aktivitas di 4.4 dibagi dengan pemicu yang **terjadi** bulan itu. Kalau bulan depan hanya ada 16 setup padahal tim setup mampu mengerjakan 24, tarif per setup melonjak dari Rp 150.000 menjadi Rp 225.000 (3.600.000 dibagi 16), dan produk yang kebetulan dibuat bulan sepi terlihat mahal. Padahal tidak ada yang berubah pada cara kerjanya.

Cara yang lebih stabil: bagi biaya aktivitas dengan **kapasitas praktis**. Dengan tarif tetap Rp 150.000 dan hanya 16 setup, yang dibebankan Rp 2.400.000 dan sisanya Rp 1.200.000 ditampilkan sebagai kapasitas menganggur.

| Pendekatan | Tarif per setup (Rp) | Dibebankan ke produk (Rp) | Tampak sebagai menganggur (Rp) |
|---|---|---|---|
| Dibagi pemicu aktual (16) | 225.000 | 3.600.000 | 0 |
| Dibagi kapasitas praktis (24) | 150.000 | 2.400.000 | 1.200.000 |

Angka menganggur itu memancing pertanyaan yang tepat: apakah pesanan sedang sepi, apakah waktu itu bisa dipakai untuk mendokumentasikan resep dan melatih orang kedua, atau apakah kapasitasnya memang terlalu besar. Untuk usaha keluarga, pilihan kedua sering paling berharga, karena mengurangi ketergantungan pada satu orang.

### Membaca hasil bersama tim

Sajikan hasil ABC sebagai satu tabel pendek dan tiga pertanyaan, bukan lembar hitung penuh. Misalnya: "Produk mana yang paling sering membuat kita ganti cetakan? Apa yang membuat ganti cetakan lama? Apa yang bisa kita coba bulan depan?" Catat satu penanggung jawab dan satu tanggal tinjau untuk setiap percobaan. Kamu sudah terbiasa mendelegasikan, jadi delegasikan pencatatan dan perbaikan, tetapi pegang sendiri pemilihan pertanyaan dan asumsi modelnya.

## 4.11 Studi Kasus

### Kasus 1: John Deere Component Works

Salah satu studi kasus Harvard Business School yang sering dipakai tentang ABC berlatar divisi komponen John Deere. Inti pelajarannya: ketika komponen yang dibuat beragam, sistem biaya berbasis pemicu volume membuat sebagian komponen tampak terlalu mahal dan sebagian terlalu murah, sehingga keputusan penawaran keliru. Di sini kita mengambil pelajarannya saja, tanpa mengutip angka dari kasus aslinya.

### Kasus 2: Lilin Kencana dan pelanggan pesanan kecil (fiktif, angka ilustrasi)

Lilin Kencana punya dua jenis pelanggan. Grosir memesan 4 kali sebulan dalam jumlah besar. Toko hadiah memesan 30 kali sebulan dalam jumlah kecil, dengan warna yang berbeda tiap kali. Harga per lilin sama. Biaya memproses satu pesanan (menyiapkan, mengemas, mengantar) sekitar Rp 40.000. Grosir membebankan 4 x 40.000 = Rp 160.000, toko hadiah 30 x 40.000 = Rp 1.200.000, untuk omzet yang sama besar.

Pertanyaan:

1. Mengapa laporan laba per produk tidak menunjukkan masalah ini?
2. Aturan pesanan apa yang bisa diuji tanpa kehilangan toko hadiah?
3. Kalau toko hadiah adalah pintu masuk ke pelanggan baru, bagaimana itu diperhitungkan?

Konsep yang dipakai di sini adalah **customer profitability**: objek biayanya pelanggan, bukan produk.

### Kasus 3: Studio Kanvas dan modul lama (fiktif)

Studio Kanvas masih memelihara modul lama yang hanya dipakai satu klien. Biaya pemeliharaan (biaya tingkat produk) tidak pernah dicatat, sehingga proyek itu tampak bermargin baik. Setelah timesheet dipisah, ternyata pemeliharaan memakan 15 jam per bulan, atau Rp 1.500.000 pada tarif kapasitas Rp 100.000. Pilihannya: menagih biaya pemeliharaan, memigrasi klien ke versi baru, atau mengakhiri dukungan dengan pemberitahuan yang wajar sesuai kontrak (periksa isi kontrak dan aturan terbaru).

### Contoh memo keputusan

Berikut contoh ringkas memo yang bisa ditulis Dina kepada Pak Hasan setelah analisis. Perhatikan urutannya: temuan, keyakinan, tindakan, ukuran.

> **Temuan.** Menurut perkiraan biaya aktivitas, lilin hias belum menutup biayanya (biaya Rp 14.460, harga Rp 14.000). Lilin putih menyumbang margin paling besar per unit di atas biaya aktivitas.
>
> **Keyakinan.** Sedang. Pembagian upah ke aktivitas masih perkiraan. Kesimpulan tetap sama walau biaya setup diturunkan 20%.
>
> **Usul.** Bulan depan, urutkan produksi dari warna terang ke gelap, tetapkan minimum 100 unit per desain untuk pesanan hias baru, dan catat menit setup. Belum ada produk yang dihentikan.
>
> **Ukuran.** Menit setup per minggu, jumlah cacat hias, dan jumlah pesanan hias yang batal karena minimum pesanan. Ditinjau setelah delapan minggu.

Memo semacam ini tidak menyalahkan siapa pun dan tidak mendahului keputusan. Ia membuka percobaan kecil yang bisa dibatalkan, yang cocok untuk usaha keluarga di mana perubahan mendadak mudah memicu penolakan.

Sebelum mengirimnya, periksa tiga hal: apakah semua angka bisa ditelusuri ke lembar hitung, apakah perkiraan diberi label, dan apakah ada satu orang yang bertanggung jawab atas setiap tindakan.

### Lima pertanyaan saat menerima laporan biaya dari orang lain

Suatu saat kamu tidak akan menghitung sendiri. Orang lain atau sebuah aplikasi akan menyodorkan angka "biaya per unit". Sebelum memakainya, ajukan lima pertanyaan:

1. **Apa saja yang masuk?** Apakah hanya bahan, atau sudah termasuk upah, overhead, pengiriman, dan waktu keluarga yang tidak digaji?
2. **Overhead dibagi dengan dasar apa?** Kalau jawabannya "rata per unit" sementara produknya sangat beragam, berhati-hatilah.
3. **Volume yang dipakai berapa?** Volume aktual bulan itu, rencana setahun, atau kapasitas praktis? Ketiganya memberi angka berbeda.
4. **Angka mana yang diukur dan mana yang diperkirakan?** Minta keduanya ditandai.
5. **Keputusan apa yang mau diambil?** Biaya penuh cocok untuk menilai harga jangka panjang. Untuk keputusan jangka pendek, hanya biaya yang berubah karena keputusan itu yang relevan.

Orang yang menyusun laporan dengan baik akan bisa menjawab semuanya. Kalau tidak bisa, itu belum berarti angkanya salah, tetapi belum layak dipakai untuk menghentikan produk atau mengubah harga. Pertanyaan ini juga cara mendelegasikan yang sehat: kamu tidak perlu memeriksa setiap sel, cukup memastikan asumsinya terlihat dan bisa diperdebatkan.

Biasakan pula membawa dua angka ke meja keputusan ketika asumsinya masih goyah, misalnya "biaya lilin hias antara Rp 13.500 dan Rp 15.000 tergantung cara kita membagi waktu pekerja". Rentang yang jujur lebih berguna daripada satu angka sampai satuan rupiah yang memberi kesan pasti. Bila kedua ujung rentang menghasilkan keputusan yang sama, bertindaklah. Bila ujung-ujungnya memberi keputusan berbeda, kumpulkan data pada asumsi yang paling memengaruhi hasil lebih dulu.

## 4.12 Kesalahan Umum

**1. Menganggap alokasi sebagai fakta.** Selalu tanyakan dasar dan asumsinya.

**2. Memilih pemicu karena datanya mudah, bukan karena sebab-akibat.**

**3. Membuat puluhan aktivitas.** Model menjadi mahal dipelihara dan tidak dipercaya.

**4. Menganggap penghematan ABC otomatis menjadi kas.**

**5. Menghentikan produk hanya karena margin ABC negatif.** Periksa biaya yang benar-benar hilang dan dampaknya pada produk lain.

**6. Lupa kapasitas menganggur**, lalu membebankannya ke pelanggan.

**7. Menaikkan harga mengikuti biaya per unit yang naik karena volume turun.** Ini jalan menuju death spiral.

**8. Sekali hitung lalu tidak diperbarui.** Cek yang terbaru: tagihan, upah, dan waktu aktivitas berubah.

## Rangkuman

- Overhead harus dialokasikan, dan alokasi adalah model yang bergantung pada pemicu.
- Total overhead tidak berubah oleh metode, tetapi biaya per produk bisa berubah sangat jauh.
- Tarif tunggal cenderung membebani produk bervolume besar dan memurahkan produk rumit bervolume kecil.
- ABC mengelompokkan biaya menurut aktivitas pada tingkat unit, batch, produk, dan fasilitas.
- TDABC cukup memerlukan biaya kapasitas per jam dan waktu per aktivitas, serta menampakkan kapasitas menganggur.
- Manfaat ABC muncul saat dipakai untuk mengubah jadwal, syarat pesanan, harga, atau proses.

## Glosarium

| Istilah | Arti |
|---|---|
| Allocation | Pembagian biaya tidak langsung ke objek biaya |
| Cost pool | Kelompok biaya yang dibagikan bersama |
| Cost driver | Pemicu biaya |
| Plantwide rate | Tarif overhead tunggal untuk seluruh pabrik |
| Departmental rate | Tarif overhead per departemen |
| Activity-based costing | Penentuan biaya berdasarkan aktivitas |
| Activity-based management | Pengelolaan usaha memakai informasi aktivitas |
| Unit, batch, product, facility level | Empat tingkat hierarki aktivitas |
| Cross-subsidization | Subsidi silang antar produk |
| Death spiral | Lingkaran harga naik dan volume turun |
| Time-driven ABC | ABC berbasis biaya kapasitas dan waktu |
| Practical capacity | Kapasitas yang realistis bisa dicapai |
| Customer profitability | Analisis laba per pelanggan |

## Soal Latihan

### Bagian A: Konsep

1. Mengapa dua metode alokasi bisa memberi biaya produk berbeda dengan total overhead yang sama?
2. Berikan contoh biaya tingkat batch dan tingkat produk di pabrik lilin.
3. Produk seperti apa yang biasanya dimurahkan oleh tarif tunggal?
4. Mengapa biaya fasilitas sulit dialokasikan?
5. Apa itu death spiral dan bagaimana mencegahnya?
6. Apa kelebihan TDABC dibanding ABC berbasis persentase waktu?
7. Mengapa penghematan di laporan ABC belum tentu penghematan kas?

### Bagian B: Hitungan

**B1.** Overhead Rp 7.000.000, total jam kerja 350 jam. Produk X memakai 0,05 jam per unit dan produk Y 0,2 jam. Hitung tarif tunggal dan overhead per unit.

**B2.** Tiga aktivitas: setup Rp 2.000.000 (X 5 kali, Y 15 kali), pelelehan Rp 3.000.000 (X 900 kg, Y 100 kg), pemeriksaan Rp 2.000.000 (X 10 jam, Y 30 jam). Volume X 5.000 unit dan Y 500 unit. Hitung tarif dan overhead per unit tiap produk.

**B3.** Memakai B1 dan B2 (dengan jam per unit dari B1), bahan dan upah X Rp 2.000, Y Rp 5.000, harga X Rp 4.000 dan Y Rp 9.000. Bandingkan margin kedua metode.

**B4.** Tim berbiaya Rp 24.000.000 per bulan dengan kapasitas praktis 240 jam. Klien C memakai 20 jam pengembangan dan 12 jam dukungan, bayar Rp 4.000.000. Hitung biaya dan margin. Kalau jam terpakai total 180, berapa nilai kapasitas menganggur?

### Bagian C: Kasus

**C1.** Dina melihat lilin hias rugi Rp 460 per unit dan ingin menghentikannya besok. Tulis minimal empat hal yang harus diperiksa lebih dulu.

**C2.** Pak Hasan menolak ABC: "Total biayanya sama saja, buat apa repot?" Jawab dalam satu paragraf yang bisa dipahami Pak Hasan.

## Tugas Lapangan: Peta Aktivitas Pabrik

1. Pilih dua atau tiga produk yang berbeda volume dan kerumitannya.
2. Selama dua minggu, catat setiap setup, ganti warna, pemeriksaan ulang, pesanan beli, dan pesanan kirim dengan tanda centang per produk. Perkirakan menit setup.
3. Kumpulkan overhead tiga bulan dan kelompokkan ke lima sampai enam aktivitas.
4. Hitung biaya per unit dengan tarif tunggal dan ABC. Beri label "perkiraan" pada angka yang belum pasti.
5. Tulis memo satu halaman: produk yang tersubsidi, satu tindakan perbaikan, cara mengukur hasilnya, dan risiko kalau kesimpulanmu salah.

Untuk software company, lakukan TDABC untuk dua klien atau dua proyek. Kirim memo dan lembar hitung (angka boleh disamarkan) kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Robert S. Kaplan dan Robin Cooper, *Cost and Effect*. Penjelasan menyeluruh tentang sistem biaya berbasis aktivitas.
- Robert S. Kaplan dan Steven R. Anderson, *Time-Driven Activity-Based Costing*.
- Ray H. Garrison, Eric W. Noreen, dan Peter C. Brewer, *Managerial Accounting*. Bab activity-based costing.

Sebelum lanjut, pastikan kamu sudah punya satu lembar hitung ABC kecil dengan data sendiri, walau masih berlabel perkiraan. Lembar itu akan dipakai lagi saat membahas standar, anggaran, dan keputusan jangka pendek.

Di bab 5 kamu akan belajar biaya standar dan analisis varians: cara menetapkan takaran dan jam yang seharusnya, lalu membaca selisihnya.
