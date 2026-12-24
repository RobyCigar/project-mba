# Bab 5. Klasifikasi dan Stock Opname

> OPS3 Supply Chain, Persediaan, dan Perencanaan. Bab ini melanjutkan bab 3 (dasar persediaan) dan bab 4 (EOQ, reorder point, safety stock). Dasar kartu stok dan analisis ABC sudah pernah kamu temui di C07 bab 6. Di sini kita masuk lebih dalam: bagaimana membuat catatan yang benar-benar dipercaya, bagaimana menghitung tanpa menghentikan pabrik, dan bagaimana membaca selisih. Semua angka contoh adalah angka ilustrasi terpisah.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menyusun klasifikasi ABC lengkap dan menambahkan pertimbangan kekritisan, variasi permintaan (XYZ), serta kecepatan pakai.
2. Menerjemahkan hasil klasifikasi menjadi aturan kerja yang berbeda untuk tiap kelompok barang.
3. Merancang pencatatan stok: daftar kode barang, satuan, lokasi, jenis transaksi, dan bukti.
4. Menjalankan stock opname dengan cut-off, hitung buta, dan rekonsiliasi.
5. Menyusun jadwal cycle counting dan menghitung akurasi catatan persediaan.
6. Menelusuri akar penyebab selisih dan memutuskan penyesuaian dengan kontrol yang wajar.
7. Menangani stok mati, stok lambat, dan barang yang kondisinya meragukan.

Kalau di akhir bab kamu bisa menjawab "berapa stok parafin kita sekarang, seberapa yakin kita, dan apa yang terjadi kalau angkanya salah 10%", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Alokasikan satu sampai dua minggu. Baca 5.1 sampai 5.4 lebih dulu, lalu susun tabel ABC contoh di spreadsheet tanpa melihat hasilnya. Lanjutkan ke 5.5 sampai 5.9, kerjakan rekonsiliasi dengan tangan, baru kerjakan soal. Bagian paling berharga ada di tugas lapangan, karena pencatatan stok tidak bisa dipelajari hanya dengan membaca. Kamu akan menemukan hal yang tidak terduga saat pertama kali menghitung karung sungguhan.

Satu pesan sebelum mulai. Menghitung stok bisa terasa seperti memeriksa orang. Di usaha keluarga, hal itu sensitif. Posisikan kegiatan ini sebagai memeriksa **sistem**: di mana catatan bisa lolos, bukan siapa yang salah.

## 5.1 Mengapa Klasifikasi dan Hitung Stok Saling Terkait

Bayangkan sebuah gudang kecil dengan 40 jenis barang: parafin, stearin, beberapa pewarna, pewangi, sumbu berbagai ukuran, gelas, kardus, label, plastik, lakban. Kamu punya satu orang yang bisa meluangkan satu jam seminggu untuk urusan stok. Kalau semua barang diperlakukan sama, tiap barang mendapat 90 detik per minggu. Itu tidak cukup untuk parafin yang nilainya besar, dan terlalu banyak untuk lakban.

**Klasifikasi** adalah cara membagi perhatian yang terbatas. **Stock opname** dan **hitung siklus** (cycle counting) adalah cara memeriksa apakah perhatian itu menghasilkan catatan yang benar. Keduanya berpasangan: klasifikasi menentukan seberapa sering dan seberapa ketat sebuah barang dihitung, sedangkan hasil hitungan memberi tahu apakah klasifikasi dan aturannya perlu diubah.

Ingat juga bahwa keputusan di bab 4 bergantung pada angka stok. **Reorder point** (titik pemesanan ulang) berkata "pesan ketika stok tinggal sekian". Kalau catatan menunjukkan 200 kg padahal di gudang hanya 120 kg, pesanan terlambat dan rumus yang rapi itu tidak menolong. Kalau catatan menunjukkan lebih sedikit dari kenyataan, kamu memesan terlalu cepat dan uang terikat tanpa perlu.

Jadi ada urutan yang logis:

1. Catatan yang bisa dipercaya.
2. Klasifikasi untuk membagi perhatian.
3. Aturan pemesanan per kelompok.
4. Hitungan berkala untuk menjaga catatan tetap jujur.

Banyak usaha langsung melompat ke nomor 3, biasanya dengan membeli aplikasi, lalu kecewa karena angka di aplikasi tidak cocok dengan gudang. Aplikasi tidak menghitung karung untukmu. Ia hanya menyimpan apa yang diketik.

### Akurasi lebih dulu daripada kecanggihan

Spreadsheet dengan lima kolom yang diisi setiap hari lebih berguna daripada sistem lengkap yang diisi seminggu sekali dari ingatan. Keputusan tentang alat (spreadsheet, aplikasi stok, atau ERP ringan) dibahas di OPS4. Di bab ini anggap alatnya spreadsheet atau buku, dan yang kita rancang adalah **cara kerjanya**.

## 5.2 Analisis ABC: Dari Nilai ke Perhatian

**Analisis ABC** mengurutkan barang menurut **nilai pemakaian tahunan**: jumlah pemakaian setahun dikali harga per satuan. Ide dasarnya adalah pola yang sering disebut prinsip Pareto: sebagian kecil jenis barang biasanya menguasai sebagian besar nilai.

Perhatikan kata "pemakaian", bukan "stok saat ini". Barang yang stoknya banyak di gudang hari ini belum tentu penting. Barang yang penting adalah yang banyak mengalirkan uang sepanjang tahun.

### Contoh Pelita Jaya

Dina mengumpulkan perkiraan pemakaian setahun untuk 12 barang (angka ilustrasi terpisah, bukan harga pasar).

| Barang | Satuan | Pemakaian setahun | Harga per satuan (Rp) | Nilai setahun (Rp) |
|---|---|---|---|---|
| Parafin | kg | 4.800 | 24.000 | 115.200.000 |
| Gelas kaca | buah | 6.000 | 3.500 | 21.000.000 |
| Pewangi | kg | 90 | 220.000 | 19.800.000 |
| Stearin | kg | 600 | 30.000 | 18.000.000 |
| Sumbu | buah | 150.000 | 110 | 16.500.000 |
| Kardus | lembar | 9.000 | 1.800 | 16.200.000 |
| Pewarna merah | kg | 24 | 250.000 | 6.000.000 |
| Label | lembar | 40.000 | 120 | 4.800.000 |
| Plastik bungkus | kg | 120 | 38.000 | 4.560.000 |
| Pewarna lain | kg | 18 | 240.000 | 4.320.000 |
| Sumbu khusus gelas | buah | 6.500 | 300 | 1.950.000 |
| Lakban | gulung | 150 | 12.000 | 1.800.000 |

Total nilai pemakaian setahun Rp 230.130.000.

### Menghitung persen kumulatif

Urutkan dari nilai terbesar, hitung persen tiap barang, lalu jumlahkan secara berurutan.

| Barang | Persen nilai | Persen kumulatif | Kelas |
|---|---|---|---|
| Parafin | 50,1% | 50,1% | A |
| Gelas kaca | 9,1% | 59,2% | A |
| Pewangi | 8,6% | 67,8% | A |
| Stearin | 7,8% | 75,6% | A |
| Sumbu | 7,2% | 82,8% | B |
| Kardus | 7,0% | 89,8% | B |
| Pewarna merah | 2,6% | 92,4% | B |
| Label | 2,1% | 94,5% | B |
| Plastik bungkus | 2,0% | 96,5% | C |
| Pewarna lain | 1,9% | 98,4% | C |
| Sumbu khusus gelas | 0,8% | 99,2% | C |
| Lakban | 0,8% | 100,0% | C |

Ambang yang dipakai di sini: kelas A sampai sekitar 80% nilai kumulatif, B sampai sekitar 95%, sisanya C. Ambang ini hanya kebiasaan, bukan hukum alam. Kalau sebuah barang berada tepat di batas, gunakan pertimbangan, dan tulis alasannya.

Hasilnya: 4 dari 12 barang (33% jumlah jenis) menguasai 75,6% nilai. Parafin sendirian setengah dari seluruh nilai. Itu berarti satu keputusan tentang parafin (harga, jumlah pesan, susut) lebih besar dampaknya daripada semua keputusan tentang lakban selama setahun.

### Kesalahan umum saat menghitung

- Memakai harga lama untuk sebagian barang dan harga baru untuk sebagian lain. Pakai periode harga yang sama.
- Mencampur satuan, misalnya sebagian sumbu dihitung per gulung dan sebagian per buah.
- Memakai data tiga bulan musim ramai lalu dikali empat. Hasilnya melebih-lebihkan. Tandai angka hasil perkiraan.
- Lupa memasukkan bahan yang dibeli tunai di toko sekitar karena tidak ada notanya.

## 5.3 Melampaui Nilai: Kekritisan, XYZ, dan Kecepatan Pakai

Nilai rupiah hanya satu sudut pandang. Sumbu khusus gelas nilainya kurang dari 1%, tetapi tanpanya lini lilin gelas berhenti. Karena itu tambahkan lensa lain.

### Kekritisan

Tanyakan tiga hal untuk tiap barang:

1. Kalau habis, apa yang berhenti: seluruh produksi, satu produk, atau tidak ada?
2. Berapa lama mendapat pengganti dalam keadaan normal, dan dalam keadaan buruk?
3. Adakah pengganti atau pemasok lain yang sudah pernah dicoba?

Beri skor tinggi, sedang, atau rendah. Skor ini sebaiknya diisi bersama orang yang memegang produksi. Pak Hasan mungkin tahu bahwa satu jenis pewarna hanya datang dari satu toko yang sering kosong, sesuatu yang tidak tampak di angka mana pun.

### Analisis XYZ: seberapa bisa ditebak

**Analisis XYZ** mengelompokkan barang menurut **variasi permintaan**. Ukurannya adalah **coefficient of variation** (CV), yaitu standar deviasi permintaan dibagi rata-ratanya. Semakin kecil CV, semakin stabil.

```
CV = standar deviasi permintaan / rata-rata permintaan
```

Contoh angka ilustrasi terpisah untuk lilin jadi, permintaan enam bulan:

| Produk | Permintaan per bulan (batang) | Rata-rata | Standar deviasi | CV | Kelas |
|---|---|---|---|---|---|
| Lilin putih | 2.000, 2.100, 1.950, 2.050, 1.980, 2.020 | 2.017 | 49 | 0,02 | X |
| Lilin merah | 400, 900, 300, 700, 350, 750 | 567 | 227 | 0,40 | Y |
| Lilin aroma | 0, 50, 400, 0, 30, 600 | 180 | 234 | 1,30 | Z |

Di sini standar deviasi dihitung dengan seluruh enam data sebagai populasi (rumus STDEV.P di spreadsheet). Batas yang dipakai contoh ini: X untuk CV di bawah 0,25, Y untuk 0,25 sampai 0,75, Z di atas itu. Batasnya kamu tentukan sendiri.

Maknanya:

- **X** bisa diramal dengan metode sederhana (bab 2). Stok bisa dijaga rutin.
- **Y** berubah-ubah, mungkin karena musim atau pelanggan besar. Perlu dipantau dan disesuaikan.
- **Z** tidak bisa diandalkan untuk diramal. Pilihan yang sering masuk akal adalah produksi berdasarkan pesanan, atau stok kecil bahan dasarnya.

Perhatikan bahwa CV yang tinggi kadang menipu. Lilin yang hanya laku di bulan tertentu tampak "tidak stabil", padahal polanya bisa ditebak kalau kamu melihat data dua atau tiga tahun. Itu pola musiman, dan cara menanganinya ada di bab 2.

### Matriks ABC-XYZ

Gabungkan keduanya untuk menentukan perlakuan:

| Kelompok | Ciri | Perlakuan yang masuk akal |
|---|---|---|
| AX | Nilai besar, stabil | Pesan rutin, safety stock tipis, hitung sering |
| AY | Nilai besar, berubah | Tinjau mingguan, sesuaikan dengan pesanan dan musim |
| AZ | Nilai besar, tak terduga | Beli setelah ada pesanan, minta uang muka |
| BX, BY | Nilai menengah | Reorder point sederhana, tinjau bulanan |
| CX | Nilai kecil, stabil | Sistem dua wadah |
| CZ | Nilai kecil, tak terduga | Stok seperlunya, evaluasi apakah perlu dijual sama sekali |

Matriks ini alat bantu. Barang yang kritis tetap dinaikkan perlakuannya walaupun ada di kotak C.

### FSN: kecepatan gerak

**FSN** membagi barang menjadi *fast moving*, *slow moving*, dan *non-moving* menurut seberapa lama sejak terakhir dipakai. Ini lensa paling murah: cukup lihat tanggal pemakaian terakhir di kartu stok. Contoh aturan ilustrasi:

- **Fast**: dipakai dalam 30 hari terakhir.
- **Slow**: terakhir dipakai 31 sampai 180 hari lalu.
- **Non-moving**: tidak dipakai lebih dari 180 hari.

FSN membantu menemukan uang yang tidur dan ruang gudang yang terpakai percuma. Ini dibahas lagi di 5.10.

## 5.4 Dari Kelas ke Aturan Kerja

Klasifikasi yang hanya menjadi tabel di laptop tidak mengubah apa pun. Terjemahkan menjadi aturan yang bisa dijalankan karyawan.

| Aturan | Kelas A atau kritis | Kelas B | Kelas C tidak kritis |
|---|---|---|---|
| Pencatatan | Setiap gerak, saat itu juga | Setiap gerak, hari itu | Saat wadah dibuka |
| Hitung fisik | Bulanan atau lebih sering | Triwulanan | Dua kali setahun |
| Toleransi selisih | 1% | 3% | 5% |
| Pemesanan | Reorder point dan safety stock dihitung | Reorder point sederhana | Dua wadah |
| Siapa memutuskan pesanan | Pemilik atau penerus | Penanggung jawab gudang | Penanggung jawab gudang |
| Tinjauan pemasok | Berkala, dengan cadangan | Sesekali | Bila bermasalah |

### Sistem dua wadah

**Two-bin system** adalah cara paling sederhana untuk barang kelas C. Stok dibagi dua wadah. Wadah pertama dipakai. Saat kosong, kamu mulai memakai wadah kedua dan pada saat itu juga menulis pesanan. Isi wadah kedua harus cukup menutup pemakaian selama waktu tunggu ditambah cadangan.

Contoh angka ilustrasi terpisah: lakban dipakai sekitar 3 gulung seminggu, lead time satu minggu, cadangan satu minggu. Wadah kedua diisi 6 gulung. Tidak perlu kartu stok harian. Cukup kartu kecil di wadah kedua bertuliskan "Kalau kartu ini sudah terlihat, pesan lakban".

Ide serupa dipakai dalam **kanban** di sistem produksi Toyota: sinyal fisik yang memberi tahu kapan sesuatu perlu diisi ulang, tanpa harus menunggu rencana dari atas.

### Aturan untuk barang jadi

Barang jadi juga perlu diklasifikasi, tetapi ukurannya berbeda. Gunakan **kontribusi margin** atau nilai penjualan, bukan hanya volume. Produk yang laku banyak tetapi marginnya tipis dan memakan banyak waktu panci belum tentu layak disimpan banyak. Hitungan margin per menit bottleneck sudah kamu pelajari di C07 bab 3, dan penjadwalannya ada di bab 6 buku ini.

## 5.5 Merancang Pencatatan Stok

Sebelum menghitung apa pun, rapikan dulu cara mencatat. Ada lima keputusan.

### 1. Kode barang

Setiap barang yang berbeda perlu satu kode. "Berbeda" berarti tidak bisa saling menggantikan. Sumbu ukuran 2 dan sumbu ukuran 3 adalah dua barang. Contoh kode sederhana:

| Kode | Nama | Satuan stok | Satuan beli | Konversi |
|---|---|---|---|---|
| BB-PRF | Parafin | kg | karung | 1 karung = 25 kg |
| BB-STR | Stearin | kg | karung | 1 karung = 25 kg |
| BP-SMB-02 | Sumbu ukuran 2 | buah | gulung | 1 gulung = 1.000 buah |
| KM-KRD-25 | Kardus isi 25 | lembar | ikat | 1 ikat = 50 lembar |
| BJ-PTH-50 | Lilin putih 50 gram | batang | tidak dibeli | |

Konversi di atas angka ilustrasi. Timbang dan hitung sendiri isi satu karung dan satu gulung, karena isi yang tertulis kadang tidak tepat.

Kode tidak perlu cerdas. Yang penting tidak ganda, tidak berubah, dan bisa dibaca orang. Jangan membuat kode yang menyandi pemasok atau harga, karena keduanya berubah.

### 2. Satuan

Pilih satu **satuan stok** untuk tiap barang, dan catat konversi dari satuan beli. Kesalahan satuan termasuk penyebab selisih paling sering: nota bertuliskan "10" tanpa keterangan, padahal maksudnya 10 karung, lalu dimasukkan sebagai 10 kg.

### 3. Lokasi

Beri setiap rak atau area sebuah kode, misalnya A1, A2, B1. Satu barang sebaiknya punya satu lokasi utama. Kalau harus disimpan di dua tempat (misalnya cadangan di ruang belakang), catat keduanya. Hitungan stok yang hanya memeriksa lokasi utama akan selalu "kurang".

Untuk parafin dan bahan mudah terbakar, lokasi juga soal keselamatan: jauh dari sumber panas, tidak menghalangi jalan keluar. Keselamatan dibahas di C07 bab 9.

### 4. Jenis transaksi

Semua pergerakan stok harus masuk salah satu jenis ini:

| Jenis | Arah | Contoh | Bukti |
|---|---|---|---|
| Penerimaan | Masuk | Kiriman pemasok | Surat jalan, hasil timbang |
| Pemakaian produksi | Keluar | Parafin ke panci | Lembar batch |
| Hasil produksi | Masuk (barang jadi) | Lilin lolos periksa | Lembar batch |
| Lelehan ulang | Keluar barang jadi, masuk bahan | Lilin cacat dilelehkan | Catatan cacat |
| Pengiriman penjualan | Keluar | Pesanan toko | Surat jalan |
| Retur | Masuk | Barang dikembalikan | Catatan retur |
| Sampel dan hadiah | Keluar | Sampel ke calon pelanggan | Catatan sampel |
| Rusak atau buang | Keluar | Sumbu kusut, kardus basah | Berita singkat, foto |
| Penyesuaian | Masuk atau keluar | Hasil opname | Persetujuan pemilik |

Jenis yang paling sering terlupa adalah lelehan ulang, sampel, dan pemakaian pribadi. Lilin yang diambil untuk dipakai di rumah saat listrik mati tetap keluar dari stok. Catat saja, tanpa menghakimi.

### 5. Siapa mencatat dan kapan

Tentukan satu penanggung jawab per jenis transaksi, dan satu cadangan untuk hari ia tidak masuk. Prinsipnya: **dicatat oleh orang yang menggerakkan barang, pada saat barang bergerak, di tempat barang bergerak**. Lembar kertas di dinding gudang lebih mungkin diisi daripada laptop di ruang lain.

### Contoh kartu stok yang lengkap

| Tanggal | Jam | Jenis | Referensi | Masuk (kg) | Keluar (kg) | Saldo (kg) | Paraf |
|---|---|---|---|---|---|---|---|
| 1/3 | 08.00 | Saldo awal | Opname Februari | | | 420 | DN |
| 2/3 | 10.30 | Penerimaan | SJ-118 | 600 | | 1.020 | DN |
| 3/3 | 08.15 | Pemakaian | Batch 41 | | 50 | 970 | KA |

Referensi adalah kolom yang membuat catatan bisa ditelusuri. Tanpa nomor surat jalan atau nomor batch, kamu tidak bisa memeriksa balik.

### Spreadsheet: pisahkan transaksi dari saldo

Di spreadsheet, hindari mengetik saldo secara manual. Buat satu lembar **transaksi** (satu baris per gerak: tanggal, kode, jenis, jumlah masuk, jumlah keluar, referensi), lalu satu lembar **saldo** yang menghitungnya.

```
Saldo = saldo awal
        + SUMIFS(kolom_masuk, kolom_kode, kode_ini)
        - SUMIFS(kolom_keluar, kolom_kode, kode_ini)
```

Keuntungannya: kesalahan ketik bisa ditemukan di satu baris, riwayat tidak tertimpa, dan saldo tidak bisa diubah diam-diam. Kalau ada kesalahan, jangan hapus barisnya. Tambahkan baris koreksi dengan keterangan.

## 5.6 Akurasi Catatan Persediaan

**Inventory record accuracy** (IRA) adalah persentase barang yang catatannya cocok dengan fisik dalam batas toleransi.

```
IRA = jumlah barang yang selisihnya dalam toleransi / jumlah barang yang dihitung x 100%
```

Selisih diukur dalam nilai mutlak. Kelebihan 3% di satu barang dan kekurangan 3% di barang lain tidak saling meniadakan. Keduanya kesalahan.

Contoh angka ilustrasi terpisah, hasil hitungan lima barang:

| Barang | Catatan | Fisik | Selisih | Selisih % | Toleransi | Lolos |
|---|---|---|---|---|---|---|
| Parafin (kg) | 500 | 496 | -4 | 0,8% | 1% | Ya |
| Stearin (kg) | 80 | 78 | -2 | 2,5% | 1% | Tidak |
| Sumbu (buah) | 12.000 | 12.450 | +450 | 3,8% | 3% | Tidak |
| Label (lembar) | 5.000 | 4.900 | -100 | 2,0% | 3% | Ya |
| Lakban (gulung) | 20 | 19 | -1 | 5,0% | 5% | Ya |

IRA = 3 dari 5 = 60%. Persen selisih dihitung terhadap catatan.

Dua catatan. Pertama, toleransi dibedakan menurut kelas. Untuk barang yang dihitung satuan kecil seperti sumbu, menimbang sampel lebih praktis daripada menghitung satu per satu, sehingga toleransi sedikit lebih longgar wajar. Kedua, IRA tidak mengukur besar uang. Lengkapi dengan **nilai selisih mutlak**, yaitu jumlah dari selisih (tanpa tanda) dikali harga.

```
Nilai selisih mutlak = jumlah dari |fisik - catatan| x harga satuan
```

Kamu bisa menyebut targetmu sendiri, misalnya IRA 95% untuk kelas A dalam enam bulan. Yang lebih penting daripada angka target adalah arahnya: apakah membaik dari bulan ke bulan.

## 5.7 Stock Opname

**Stock opname** adalah penghitungan fisik menyeluruh pada satu titik waktu. Dipakai untuk menetapkan saldo awal, untuk laporan keuangan akhir periode, dan ketika catatan sudah terlalu diragukan. Nilai persediaan akhir memengaruhi harga pokok penjualan dan laba, seperti yang kamu lihat di C01.

### Persiapan

1. **Tentukan tanggal dan jam.** Pilih saat produksi berhenti atau paling sepi.
2. **Rapikan gudang** sehari sebelumnya. Satukan barang yang sama. Pisahkan barang rusak, barang titipan, dan barang pesanan yang belum dikirim.
3. **Siapkan daftar hitung** yang hanya memuat kode, nama, lokasi, satuan, dan kolom kosong. Jangan tampilkan saldo catatan.
4. **Siapkan timbangan** yang sudah dicek, dan alat tulis.
5. **Tentukan tim**: satu orang menghitung, satu orang mencatat.

### Cut-off

**Cut-off** adalah garis waktu yang memisahkan transaksi sebelum dan sesudah hitungan. Ini bagian yang paling sering merusak hasil. Aturannya:

- Semua transaksi sebelum jam cut-off harus sudah masuk catatan.
- Selama hitungan, tidak ada barang keluar atau masuk. Kalau terpaksa, taruh di area terpisah dan catat sebagai "setelah cut-off".
- Barang yang sudah ditagih tetapi belum dikirim, barang titipan orang lain, dan barang milikmu yang berada di tempat lain harus diputuskan statusnya sebelum menghitung.

Barang titipan (misalnya gelas milik pelanggan yang menunggu diisi) bukan persediaanmu. Barang milikmu yang dititipkan di toko dengan sistem konsinyasi masih milikmu sampai terjual. Pembahasan akuntansinya ada di C01, dan untuk perlakuan yang tepat tanyakan akuntan.

### Hitung buta

**Blind count** berarti penghitung tidak tahu angka di catatan. Kalau ia tahu catatan bilang 440 kg, godaan untuk "menemukan" 440 sangat besar, tanpa niat buruk sekalipun.

### Label hitung

Tempel kertas bernomor di tiap tumpukan yang sudah dihitung: kode, jumlah, satuan, paraf, jam. Label mencegah tumpukan dihitung dua kali atau terlewat. Di akhir, periksa apakah semua nomor label kembali.

### Cara menghitung barang yang sulit

- **Karung utuh**: hitung karung, kalikan isi rata-rata yang sudah diuji timbang.
- **Karung terbuka**: timbang, kurangi berat karung.
- **Sumbu atau label**: timbang 100 buah, lalu hitung dari berat total.
- **Lilin jadi**: hitung per kardus penuh, lalu eceran. Buka beberapa kardus secara acak untuk memeriksa isinya benar.
- **Bahan cair atau lilin beku di wadah**: tandai garis volume di wadah, atau timbang.

```
Perkiraan jumlah = (berat total - berat wadah) / berat per 100 buah x 100
```

Contoh angka ilustrasi terpisah: berat 100 label 40 gram, berat tumpukan bersih 1.960 gram. Jumlahnya 1.960 / 40 x 100 = 4.900 lembar.

## 5.8 Rekonsiliasi: Membaca Selisih

Setelah hitungan selesai, jangan langsung mengubah catatan. Lakukan **rekonsiliasi**, yaitu menjelaskan perbedaan antara catatan dan fisik.

### Langkah rekonsiliasi

1. Hitung ulang barang yang selisihnya melewati toleransi, sebaiknya oleh orang lain.
2. Periksa transaksi yang belum tercatat sebelum cut-off.
3. Periksa kesalahan satuan, kode, dan salah ketik.
4. Periksa lokasi lain.
5. Sisa selisih yang tidak bisa dijelaskan dicatat sebagai penyesuaian, dengan persetujuan.

### Contoh: parafin Pelita Jaya

Angka ilustrasi terpisah. Kartu stok parafin: saldo awal bulan 420 kg, penerimaan 600 kg, pemakaian tercatat 580 kg. Saldo buku:

```
420 + 600 - 580 = 440 kg
```

Hitungan fisik pukul 17.00 menunjukkan 446 kg. Sekilas lebih 6 kg, kelihatan tidak masalah. Penelusuran menemukan dua hal:

- Pukul 16.00 datang tambahan kiriman 50 kg yang sudah ditumpuk di gudang tetapi belum dicatat.
- 25 kg diambil untuk batch terakhir hari itu dan belum ditulis.

Saldo buku setelah koreksi:

```
440 + 50 - 25 = 465 kg
Selisih = fisik - buku = 446 - 465 = -19 kg
Selisih % = 19 / 465 = 4,1%
Nilai selisih = 19 x Rp 24.000 = Rp 456.000
```

Pelajarannya penting. Selisih mentah +6 kg menyembunyikan kekurangan 19 kg. Dua kesalahan pencatatan hampir saling meniadakan dengan kekurangan yang sebenarnya.

Penyebab 19 kg itu belum diketahui. Kandidatnya: susut di dasar panci yang tidak pernah dicatat, takaran nyata lebih besar dari resep, batang lebih berat dari standar, atau tumpahan. Dina tidak menebak. Ia menimbang sisa panci selama seminggu dan menimbang 20 batang dari tiap batch.

### Penelusuran akar penyebab

| Penyebab | Tanda khas | Cara memeriksa | Perbaikan |
|---|---|---|---|
| Lupa catat | Selisih bervariasi, sering kurang | Bandingkan lembar batch dengan kartu stok | Catat di titik gerak |
| Takaran nyata beda dari resep | Kurang secara konsisten, sebanding produksi | Timbang bahan per batch | Perbarui resep atau latih |
| Berat produk melebihi standar | Kurang bahan, jumlah batang sesuai | Timbang sampel batang | Perbaiki takaran cetak |
| Salah satuan | Selisih besar dan bulat, misalnya kelipatan 25 | Cek nota dan surat jalan | Satuan wajib di formulir |
| Barang salah kode | Satu barang lebih, barang mirip kurang | Periksa pasangan barang serupa | Label rak dan warna |
| Kiriman kurang dari nota | Kurang setelah penerimaan | Timbang saat terima | Periksa sebelum tanda tangan |
| Susut alami atau rusak | Kurang kecil pada barang tertentu | Catat barang rusak | Penyimpanan lebih baik |
| Hilang atau diambil | Tidak terjelaskan setelah semua di atas | Batasi akses, periksa pola | Kontrol akses |

Perhatikan urutannya. Kehilangan diletakkan paling akhir. Di usaha kecil, sebagian besar selisih berasal dari pencatatan dan proses. Menuduh lebih dulu merusak kepercayaan dan membuat orang menyembunyikan kesalahan.

Alat **fishbone** dan **5 Why** dari C07 bab 5 dan OPS2 cocok dipakai di sini. Contoh: parafin kurang, mengapa? Takaran lebih. Mengapa? Gayung yang dipakai lebih besar dari dulu. Mengapa? Gayung lama rusak dan diganti tanpa diukur. Mengapa tidak diukur? Takaran didefinisikan sebagai "tiga gayung", bukan sebagai berat.

### Penyesuaian dan kontrol

Penyesuaian catatan adalah transaksi yang berisiko, karena bisa dipakai menutupi masalah. Aturan minimum:

- Orang yang memegang gudang tidak boleh sendirian menyetujui penyesuaiannya sendiri.
- Penyesuaian di atas batas nilai tertentu harus disetujui pemilik atau penerus.
- Setiap penyesuaian punya alasan tertulis.
- Riwayat tidak dihapus.

Dalam usaha dengan tiga atau empat orang, **pemisahan tugas** (segregation of duties) penuh sulit dilakukan. Gantinya: pemilik atau penerus memeriksa acak, dan hitungan dilakukan berdua.

## 5.9 Cycle Counting

Menghitung semua barang sekaligus menghentikan kerja dan hasilnya sudah basi begitu ada gerak pertama. **Cycle counting** menghitung sebagian barang secara bergiliran sepanjang tahun, sehingga kesalahan ditemukan selagi penyebabnya masih diingat.

### Menyusun jadwal

Contoh angka ilustrasi terpisah: 40 jenis barang, terdiri dari 6 kelas A, 10 kelas B, 24 kelas C. Frekuensi: A tiap bulan (12 kali setahun), B tiap triwulan (4 kali), C dua kali setahun.

```
Hitungan A = 6 x 12  = 72
Hitungan B = 10 x 4  = 40
Hitungan C = 24 x 2  = 48
Total setahun        = 160 hitungan
Per minggu (50 minggu kerja) = 160 / 50 = 3,2
```

Artinya sekitar tiga atau empat barang per minggu. Kalau tiap hitungan memakan 10 menit, itu 30 sampai 40 menit seminggu. Jauh lebih ringan daripada satu hari penuh tutup.

### Contoh jadwal empat minggu

| Minggu | Senin | Kamis |
|---|---|---|
| 1 | Parafin, stearin | 1 barang B, 1 barang C |
| 2 | Pewangi, gelas | 1 barang B, 1 barang C |
| 3 | Dua barang A lainnya | 1 barang B, 1 barang C |
| 4 | Barang yang minggu ini selisih | 2 barang C |

Jadwal di atas hanya contoh bentuk. Pastikan jumlah per tahun sesuai hitungan.

### Pemicu hitung tambahan

Selain jadwal, hitung barang tertentu ketika:

- Catatan menunjukkan stok nol atau negatif.
- Stok mencapai reorder point (menghitung saat stok sedikit lebih cepat dan sekaligus memastikan pesanan tepat).
- Produksi melaporkan "tidak ketemu".
- Ada penerimaan atau pengiriman besar yang dipertanyakan.

### Control group

Sebelum memulai cycle counting penuh, hitung 5 sampai 10 barang yang sama berulang kali selama beberapa minggu. Kelompok uji ini disebut **control group**. Tujuannya bukan memperbaiki angka, melainkan menemukan cacat proses pencatatan. Kalau barang yang sama selisih lagi beberapa hari setelah dikoreksi, ada kebocoran di proses, dan itu yang harus dibereskan.

### Ukuran yang dipantau

- IRA per kelas, bulanan.
- Nilai selisih mutlak.
- Jumlah penyesuaian dan alasannya, dikelompokkan menurut penyebab.
- Kejadian kehabisan bahan yang menurut catatan masih ada.

Tampilkan di satu lembar di gudang. Karyawan yang melihat angka membaik karena catatan mereka rapi punya alasan untuk terus mencatat.

## 5.10 Stok Mati, Stok Lambat, dan Barang Meragukan

Setelah catatan akurat, kamu akan melihat barang yang tidak bergerak.

### Menghitung hari persediaan

```
Hari persediaan = stok saat ini / pemakaian setahun x 365
```

Contoh angka ilustrasi terpisah:

- Parafin: stok 400 kg, pemakaian 4.800 kg setahun. Hari persediaan = 400 / 4.800 x 365 = sekitar 30 hari.
- Pewarna hijau: stok 6 kg, pemakaian 1,5 kg setahun. Hari persediaan = 6 / 1,5 x 365 = 1.460 hari, atau empat tahun.

Pewarna hijau itu mungkin dibeli dalam jumlah besar karena diskon, atau untuk pesanan yang batal. Nilainya (misalnya 6 x Rp 240.000 = Rp 1.440.000) tidak besar, tetapi menunjukkan cara membeli yang perlu diubah.

### Pilihan penanganan

1. Pakai dalam produk lain, setelah uji kecil.
2. Buat edisi terbatas atau paket bundling.
3. Jual dengan diskon atau kembalikan ke pemasok bila diizinkan.
4. Buang dengan cara aman sesuai jenis bahannya. Untuk bahan kimia, ikuti petunjuk pemasok dan cek aturan terbaru tentang pembuangan.

Ingat **sunk cost** (biaya yang sudah terlanjur keluar, dibahas di C04): harga yang dulu dibayar tidak boleh menentukan keputusan. Pertanyaannya adalah apa yang paling bernilai dilakukan dari sekarang.

### Barang yang kondisinya meragukan

Beri area terpisah berlabel "tahan". Barang di sana tidak boleh dipakai sampai diputuskan, dan tidak dihitung sebagai stok siap pakai. Di catatan, pindahkan ke lokasi "tahan". Beri batas waktu keputusan, misalnya dua minggu. Tanpa batas waktu, area ini menjadi tempat pembuangan yang tidak pernah dikosongkan.

## 5.11 Menjaga Sistem Tetap Berjalan

Banyak sistem stok hidup dua minggu lalu ditinggalkan. Penyebabnya jarang soal rumus. Biasanya pencatatan terasa sebagai tambahan pekerjaan yang hasilnya tidak pernah dilihat lagi. Ada beberapa cara mencegahnya.

### Buat pencatatan menjadi bagian dari pekerjaan

- Lembar batch yang sudah dipakai untuk produksi sekaligus menjadi bukti pemakaian bahan. Jangan meminta orang menulis hal yang sama dua kali.
- Barang tidak boleh keluar dari area gudang untuk dikirim tanpa surat jalan. Surat jalan itu sekaligus transaksi stok.
- Saat menerima kiriman, timbang atau hitung dulu, baru tanda tangani nota.
- Masukkan data ke spreadsheet pada jam tetap, misalnya sebelum pulang, selagi lembar kertas masih lengkap.

### Perlihatkan bahwa catatan dipakai

Kalau pesanan bahan dibuat berdasarkan kartu stok, sebutkan itu kepada karyawan. "Sumbu kita pesan hari ini karena kartumu menunjukkan tinggal dua gulung" adalah umpan balik yang lebih kuat daripada teguran.

### Siapkan untuk orang tidak hadir

Tulis prosedur satu halaman: di mana lembarnya, apa yang diisi, siapa pengganti, dan apa yang dilakukan bila menemukan selisih. Ujilah dengan meminta orang yang belum pernah mengurus stok menjalankannya. Kalau ia bingung, yang perlu diperbaiki adalah dokumennya. Cara menulis dan menguji SOP sudah kamu pelajari di OPS1 dan C07 bab 4.

### Tinjauan bulanan 20 menit

Sebulan sekali, lihat empat hal: IRA per kelas, nilai selisih mutlak, penyebab selisih terbanyak, dan barang yang tidak bergerak. Akhiri dengan **satu** perbaikan untuk bulan depan. Satu perbaikan yang selesai lebih berguna daripada lima yang hanya ditulis.

Kamu sudah terbiasa mendelegasikan. Delegasikan hitungan dan input, tetapi tetap pegang tinjauan bulanannya. Di sanalah kamu belajar bagaimana bahan sebenarnya mengalir di pabrik, pengetahuan yang selama ini hanya ada di kepala orang yang memegang gudang.

## Contoh Terpandu: Opname Pertama Pelita Jaya

Dina merencanakan opname pertama pada hari Sabtu sore, setelah batch terakhir dituang. Urutan yang ia jalankan:

1. **Rabu**: menjelaskan tujuan kepada Pak Hasan dan dua karyawan. Ia mengatakan, "Kita mau tahu kapan harus beli, supaya tidak kehabisan sumbu lagi." Ia tidak mengatakan "mau cek kebocoran".
2. **Kamis**: membuat daftar 40 barang dengan kode dan satuan. Menimbang isi tiga karung parafin untuk memastikan isi rata-rata.
3. **Jumat**: merapikan gudang. Ditemukan sumbu di dua tempat, pewarna tanpa label, dan satu dus lilin retur yang belum dicatat.
4. **Sabtu 16.00**: cut-off. Semua nota dan lembar batch dimasukkan.
5. **Sabtu 16.15 sampai 18.00**: hitung berpasangan, buta, dengan label.
6. **Minggu**: rekonsiliasi. Delapan barang melewati toleransi dihitung ulang.

Hasil awal: IRA hanya 55% (22 dari 40 barang dalam toleransi), angka ilustrasi. Pak Hasan berkomentar, "Selama ini jalan saja kok." Dina tidak berdebat. Ia menunjukkan satu contoh yang menyentuh pengalaman ayahnya: sumbu yang habis bulan lalu ternyata ada 2.000 buah di rak belakang. Itu lebih meyakinkan daripada persentase.

Tindak lanjut yang disepakati hanya tiga, supaya tidak gagal karena terlalu banyak: label di setiap rak, lembar pemakaian di dinding dekat panci (ditempel jauh dari panas), dan hitung lima barang kelas A tiap Senin pagi.

## Studi Kasus: Aplikasi Stok Baru, Angka Lama

> Kasus fiktif.

Studio Kanvas, sebuah usaha software dan media kecil, membantu seorang klien pemilik toko bahan kerajinan memasang aplikasi stok. Klien senang: ada pemindai barcode, dashboard, dan notifikasi stok rendah. Dua bulan kemudian ia menelepon dengan marah. Aplikasi menunjukkan 300 botol pewarna, rak hanya berisi 180. Notifikasi pemesanan ulang tidak pernah muncul.

Tim Studio Kanvas menelusuri dan menemukan:

- Saldo awal diimpor dari catatan lama tanpa opname.
- Karyawan memindai barang masuk, tetapi penjualan ke pelanggan tetap dicatat di buku dan "nanti dimasukkan".
- Botol ukuran 30 ml dan 100 ml memakai kode yang sama.
- Barang pecah dan sampel tidak punya jenis transaksi di aplikasi.

Aplikasinya bekerja sesuai rancangan. Prosesnya yang tidak ada.

Perbaikan yang diusulkan: opname penuh sebagai saldo awal baru, kode terpisah per ukuran, jenis transaksi "rusak" dan "sampel", pemindaian di kasir sebagai satu-satunya cara penjualan keluar, dan cycle counting 10 barang per minggu.

Pertanyaan diskusi:

1. Bagian mana dari masalah ini yang bisa diselesaikan oleh software, dan mana yang hanya bisa diselesaikan oleh kebiasaan kerja?
2. Sebagai penyedia jasa, apa yang seharusnya ditanyakan Studio Kanvas sebelum memasang aplikasi?
3. Bagaimana kamu meyakinkan klien bahwa opname ulang bukan pengakuan bahwa aplikasinya gagal?

## Kesalahan Umum

- **Mengklasifikasi berdasarkan stok saat ini**, bukan pemakaian setahun.
- **Menganggap kelas C tidak penting**, lalu kehabisan sumbu khusus di minggu tersibuk.
- **Tidak pernah memperbarui kelas** walaupun produk berubah.
- **Menunjukkan saldo catatan kepada penghitung.**
- **Melupakan cut-off**, sehingga barang terhitung dua kali atau hilang.
- **Langsung mengubah catatan** tanpa mencari sebab selisih.
- **Membiarkan selisih positif dan negatif saling meniadakan** dalam laporan.
- **Menyalahkan orang** sebelum memeriksa proses.
- **Membuat sistem terlalu rumit** sehingga hanya bisa dijalankan oleh perancangnya.

## Rangkuman

Klasifikasi membagi perhatian yang terbatas. ABC memakai nilai pemakaian tahunan, lalu dilengkapi kekritisan, variasi permintaan (XYZ), dan kecepatan gerak (FSN). Hasilnya harus menjadi aturan kerja: seberapa sering dicatat, dihitung, dan siapa yang memutuskan.

Catatan stok yang baik butuh kode yang tidak ganda, satu satuan stok, lokasi, jenis transaksi yang lengkap, dan bukti. Stock opname memakai cut-off, hitung buta, dan label hitung. Selisih direkonsiliasi sebelum disesuaikan, karena selisih mentah bisa menyembunyikan masalah yang lebih besar. Cycle counting menjaga akurasi sepanjang tahun dengan beban ringan, dan IRA serta nilai selisih mutlak menunjukkan arahnya.

## Glosarium

- **Analisis ABC**: pengelompokan barang menurut nilai pemakaian tahunan.
- **Analisis XYZ**: pengelompokan menurut variasi permintaan.
- **FSN**: pengelompokan fast, slow, dan non-moving.
- **Coefficient of variation (CV)**: standar deviasi dibagi rata-rata.
- **Two-bin system**: dua wadah, pesan saat wadah pertama kosong.
- **Kartu stok**: catatan masuk, keluar, dan saldo per barang.
- **Inventory record accuracy (IRA)**: persentase barang yang catatannya dalam toleransi.
- **Stock opname**: hitung fisik menyeluruh pada satu waktu.
- **Cycle counting**: hitung bergiliran sepanjang tahun.
- **Cut-off**: batas waktu pemisah transaksi.
- **Blind count**: hitung tanpa melihat catatan.
- **Rekonsiliasi**: menjelaskan selisih antara catatan dan fisik.
- **Penyesuaian**: transaksi koreksi saldo yang disetujui.
- **Control group**: kelompok kecil barang yang dihitung berulang untuk menguji proses.

## Soal Latihan

### Konsep

**K1.** Mengapa ABC memakai nilai pemakaian setahun, bukan nilai stok hari ini?

**K2.** Berikan contoh barang kelas C yang harus diperlakukan seperti kelas A, dan jelaskan sebabnya.

**K3.** Apa beda stock opname dan cycle counting? Kapan masing-masing dipakai?

**K4.** Mengapa hitungan sebaiknya buta?

**K5.** Mengapa selisih positif di satu barang tidak boleh menutupi selisih negatif di barang lain?

### Hitungan dan penerapan

**H1.** (angka ilustrasi terpisah) Enam barang, nilai pemakaian setahun: P Rp 60.000.000, Q Rp 8.000.000, R Rp 20.000.000, S Rp 2.000.000, T Rp 6.000.000, U Rp 4.000.000. Urutkan, hitung persen kumulatif, dan beri kelas dengan batas A sampai 80% dan B sampai 95%.

**H2.** (angka ilustrasi terpisah) Permintaan empat bulan: 100, 140, 60, 100 lusin. Hitung rata-rata, standar deviasi populasi, CV, dan kelas XYZ dengan batas di 5.3.

**H3.** (angka ilustrasi terpisah) Saldo awal sumbu 8.000, penerimaan 10.000, pemakaian tercatat 12.000. Hitung fisik 5.400. Setelah penelusuran, pemakaian 500 buah belum tercatat. Hitung saldo buku terkoreksi, selisih, persen selisih terhadap buku terkoreksi, dan nilai selisih bila harga Rp 110.

**H4.** (angka ilustrasi terpisah) Ada 5 barang kelas A, 12 kelas B, 30 kelas C. Frekuensi hitung A 12 kali, B 4 kali, C 1 kali setahun. Berapa hitungan per tahun dan per minggu (50 minggu)?

**H5.** (angka ilustrasi terpisah) Stok stearin 90 kg, pemakaian 600 kg setahun. Berapa hari persediaan?

### Kasus

**KS1.** Di gudang ditemukan parafin lebih banyak dari catatan, sedangkan stearin kurang dalam jumlah hampir sama. Sebutkan dua penjelasan yang mungkin dan cara memeriksanya.

**KS2.** Seorang karyawan senior menolak mengisi lembar pemakaian karena "sudah hafal dan tidak pernah kehabisan". Susun cara kamu membicarakannya, termasuk apa yang kamu ubah supaya pencatatan lebih ringan baginya.

## Tugas Lapangan: Gudang yang Bisa Dipercaya

Lanjutkan tugas lapangan C07 bab 6 kalau sudah pernah dikerjakan. Alokasikan tiga sampai empat minggu.

> Sepakati dulu dengan ayahmu. Jelaskan bahwa tujuannya supaya pabrik tidak kehabisan bahan dan uang tidak menumpuk di gudang. Jangan memindahkan bahan berat atau bahan dekat sumber panas tanpa izin dan tanpa bantuan. Data usaha bersifat sensitif, simpan dengan aman.

1. Buat daftar barang dengan kode, satuan stok, satuan beli, konversi, dan lokasi.
2. Lakukan satu opname dengan cut-off dan hitung buta. Catat lama waktu yang dibutuhkan.
3. Rekonsiliasi semua selisih di luar toleransi, dan tulis dugaan penyebabnya.
4. Susun ABC (dari data atau perkiraan yang ditandai), tambahkan kekritisan.
5. Jalankan cycle counting tiga minggu untuk lima barang terpenting.
6. Laporkan: IRA awal dan akhir, nilai selisih mutlak, tiga penyebab terbanyak, dan satu perubahan proses yang diterapkan.

Kirim laporanmu kepada Claude sebagai dosen. Angka boleh disamarkan.

## Bacaan Lanjutan

- Max Muller, *Essentials of Inventory Management*. Pengantar praktis tentang pencatatan, hitung fisik, dan akurasi.
- Edward A. Silver, David F. Pyke, dan Douglas J. Thomas, *Inventory and Production Management in Supply Chains*. Rujukan lengkap dan lebih teknis.
- Tony Wild, *Best Practice in Inventory Management*. Fokus pada praktik pengendalian persediaan.

Di bab berikutnya, stok yang sudah bisa dipercaya menjadi dasar untuk merencanakan produksi: berapa yang sanggup dibuat, kapan, dan apa yang dilakukan sebelum musim ramai.
