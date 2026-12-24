# Bab 5. Analisis Investasi Mesin

> OPS4 Otomatisasi, Biaya Pabrik, dan Skala Produksi. Bab ini menjawab satu pertanyaan yang sering datang dengan penuh semangat: "Kita beli mesin saja, ya?" Siapkan spreadsheet. Metode dasar (NPV, payback, sensitivitas) sudah dibahas mendalam di C03 Corporate Finance bab 5 dan 6, jadi di sini kita memakainya untuk mesin di pabrik kecil.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Mengubah keinginan membeli mesin menjadi usulan investasi dengan garis dasar (baseline) yang terukur.
2. Menghitung biaya total kepemilikan sebuah alat, bukan hanya harga belinya.
3. Memisahkan manfaat yang benar-benar menjadi uang dari manfaat yang hanya terasa enak.
4. Menghitung payback dan NPV, lalu membaca artinya untuk keluarga pemilik usaha.
5. Menguji usulan dengan sensitivitas dan titik impas.
6. Membandingkan beli, sewa, dan rakit sendiri, termasuk risiko yang tidak tampak di angka.
7. Menyusun syarat beli, uji coba, dan aturan berhenti sebelum uang keluar.

## Cara Belajar Bab Ini

Bacalah 5.1 sampai 5.4 dulu, lalu buat sendiri tabel arus kas contoh di spreadsheet sebelum melihat hasilnya di 5.5. Setelah cocok, ubah-ubah asumsi dan perhatikan kapan jawaban berbalik. Di situlah pelajaran sebenarnya. Semua angka di bab ini **ilustrasi terpisah**: bukan data Pelita Jaya yang baku, bukan harga mesin di pasar. Harga alat, biaya sewa, dan bunga pinjaman berubah, jadi cek yang terbaru sebelum memakainya.

## 5.1 Dari Keinginan ke Pertanyaan Investasi

Bayangkan kamu berkunjung ke pameran industri. Ada alat pemanas dan penuang lilin yang rapi, dengan pengatur suhu digital dan keran takar. Penjualnya berkata, "Sekali pasang, produksi naik dua kali lipat." Pulang dari pameran, kamu ingin memesannya.

Keinginan itu wajar. Yang berbahaya adalah membeli berdasarkan demonstrasi. Demonstrasi dilakukan oleh operator terlatih, dengan bahan yang sudah dipilih, pada kondisi terbaik. Pabrikmu punya bahan, cetakan, ruang, listrik, dan orang yang berbeda.

Jadi ganti pertanyaan "mesin ini bagus tidak?" dengan pertanyaan yang lebih tajam:

- Masalah apa yang ingin diselesaikan, dan seberapa besar masalah itu dalam rupiah per bulan?
- Apa yang terjadi kalau kita tidak membeli apa-apa?
- Apakah ada cara lebih murah menyelesaikan masalah yang sama (memperbaiki tata letak, SOP, jadwal, atau alat bantu kecil)?
- Kalau membeli, arus kas apa yang **berubah** dibandingkan tidak membeli?
- Kapan kita tahu keputusan ini salah, dan apa yang kita lakukan saat itu?

Di bab 3 kamu sudah mempelajari urutan sederhanakan, standarkan, baru otomatiskan. Bab ini mengandaikan urutan itu sudah dijalankan. Kalau proses masih berubah-ubah tergantung siapa yang mengerjakan, mesin hanya akan memproduksi variasi lebih cepat. Di bab 4 kamu mengenal pilihan teknologinya. Sekarang kita bicara uang.

### Arus kas tambahan

Prinsip yang menjadi tulang punggung bab ini disebut **arus kas tambahan** (incremental cash flow): yang dihitung hanya uang yang berbeda antara "membeli" dan "tidak membeli". Gaji karyawan yang tetap sama di kedua skenario tidak masuk. Sewa bangunan yang tetap sama tidak masuk. Listrik tambahan karena alat baru masuk. Uang yang sudah terlanjur keluar untuk riset atau kunjungan pameran disebut **sunk cost** (biaya hangus) dan tidak masuk, karena keputusan apa pun tidak mengembalikannya.

## 5.2 Garis Dasar: Ukur Dulu Sebelum Membeli

**Garis dasar** (baseline) adalah potret kinerja sekarang, sebelum ada perubahan. Tanpa garis dasar, kamu tidak bisa membuktikan bahwa mesin memperbaiki apa pun. Yang terjadi kemudian biasanya perdebatan: "rasanya lebih cepat" melawan "rasanya sama saja".

Kumpulkan selama dua sampai empat minggu. Hal-hal yang biasanya perlu dicatat:

| Ukuran | Cara mengukur | Untuk menjawab |
|---|---|---|
| Batang jadi per hari | Hitung fisik di akhir hari | Kapasitas sekarang |
| Jam kerja per tahap | Catat mulai dan selesai tiap tahap | Di mana waktu habis |
| Waktu henti dan penyebabnya | Catatan singkat di papan | Masalah mesin atau proses |
| Batang gagal dan jenisnya | Check sheet cacat | Berapa bahan terbuang |
| Jam lembur | Daftar hadir | Berapa uang tambahan yang keluar |
| Pesanan ditolak atau ditunda | Buku pesanan | Apakah kapasitas benar-benar membatasi |

Baris terakhir sering dilupakan, padahal paling menentukan. Mesin yang menambah kapasitas hanya bernilai kalau **ada pembeli** untuk kapasitas tambahan itu. Kalau pesanan tidak pernah ditolak, tambahan kapasitas menjadi stok yang menumpuk atau mesin yang menganggur.

Hubungkan juga dengan bab 2 tentang OEE dan bottleneck: kalau hambatan ada di meja pendinginan, membeli pemanas lebih besar tidak menambah output sedikit pun. Perbaiki yang menjadi leher botol.

### Menulis masalah dalam satu kalimat

Sebelum mencari alat, tulis masalah dengan bentuk seperti ini:

```
Masalah: [ukuran] saat ini [angka], seharusnya [angka],
         akibatnya [rupiah per bulan atau pesanan hilang].
Dugaan penyebab: [...]
Bukti: [catatan tanggal ... sampai ...]
```

Contoh ilustrasi terpisah: "Batang gagal saat ini 5%, target 2%, akibatnya sekitar 100 batang terbuang atau dilebur ulang per bulan. Dugaan penyebab: suhu tuang tidak seragam. Bukti: check sheet 1 sampai 28 Maret."

Kalimat ini melindungimu dari membeli solusi untuk masalah yang belum terbukti. Kalau penyebabnya ternyata cetakan aus atau bahan dari supplier baru, mesin pemanas tidak menolong.

## 5.3 Biaya Total Kepemilikan

Harga di brosur hanya sebagian dari yang kamu bayar. **Biaya total kepemilikan** (total cost of ownership, TCO) adalah semua biaya untuk mendapatkan, menjalankan, memelihara, dan melepas sebuah alat selama masa pakainya.

| Kelompok | Contoh | Kapan muncul |
|---|---|---|
| Perolehan | Harga alat, ongkos kirim, pajak atau bea (cek aturan terbaru) | Awal |
| Pemasangan | Instalasi listrik, ventilasi, dudukan, perbaikan lantai | Awal |
| Belajar | Pelatihan, batch percobaan yang terbuang, hari produksi hilang | Awal dan bulan pertama |
| Operasi | Listrik atau gas, bahan penolong, pembersihan | Setiap bulan |
| Pemeliharaan | Servis, suku cadang, kalibrasi sensor | Berkala |
| Gangguan | Henti saat rusak, menunggu teknisi atau suku cadang | Tak terduga |
| Pelepasan | Bongkar, jual bekas, buang | Akhir |

Ada dua pos yang hampir selalu diremehkan. Pertama, **biaya belajar**: minggu-minggu pertama output justru turun karena orang belum terbiasa. Kedua, **suku cadang dan teknisi**: alat murah dari luar kota atau luar negeri bisa berhenti berminggu-minggu karena satu komponen.

Sebelum membeli, tanyakan kepada penjual secara tertulis:

1. Siapa yang memperbaiki, di kota mana, dan berapa lama datangnya?
2. Suku cadang apa yang paling sering diganti, harganya berapa, dan tersedia di mana?
3. Berapa daya listrik yang dibutuhkan, dan apakah instalasi di pabrik sanggup?
4. Apa isi garansi, apa yang tidak ditanggung?
5. Bisakah kami mencoba dengan bahan dan cetakan kami sendiri?
6. Siapa pembeli lain yang bisa kami hubungi?

Soal listrik dan panas, jangan anggap enteng. Lilin mudah terbakar. Penambahan alat pemanas perlu dinilai dengan identifikasi bahaya yang kamu pelajari di OPS1 bab 8, dan instalasi listrik harus dikerjakan teknisi berkompeten. Persyaratan teknis dan perizinan bisa berbeda menurut daerah, jadi cek aturan terbaru.

## 5.4 Manfaat: Mana yang Benar-Benar Uang

Manfaat adalah bagian yang paling mudah dilebih-lebihkan. Periksa satu per satu dengan pertanyaan: **uang mana yang berubah karenanya?**

### Penghematan jam kerja

Mesin menghemat 40 jam kerja per bulan. Apakah itu uang? Tergantung:

- Kalau jam yang dihemat adalah **lembur** yang dibayar, maka ya, pengeluaran turun.
- Kalau dipakai untuk mengerjakan pesanan tambahan yang sebelumnya ditolak, maka manfaatnya ada pada margin pesanan itu.
- Kalau karyawan tetap digaji sama dan hanya lebih santai, tidak ada uang yang berubah. Ada manfaat manusiawi (kelelahan berkurang), yang sah dan penting, tetapi jangan ditulis sebagai rupiah.

Perhatikan juga sisi etikanya. Di usaha keluarga kecil, "menghemat tenaga" mudah dibaca sebagai "akan ada yang diberhentikan". Jelaskan sejak awal apa rencananya untuk orang-orang itu. Bab 9 membahas cara mengajak mereka.

### Penghematan bahan

Kalau tingkat gagal turun, bahan yang terbuang berkurang. Hitung dengan jujur: sebagian lilin gagal bisa dilebur ulang, jadi penghematannya lebih kecil daripada "harga batang penuh". Gunakan biaya bahan yang kamu dapat dari BOM. Di OPS1 bab 5, biaya bahan per batang LP-80 bagus sekitar Rp 2.583 (angka ilustrasi).

### Tambahan penjualan

Tambahan penjualan bernilai sebesar **margin kontribusi** (contribution margin), yaitu harga jual dikurangi biaya variabel. Bukan sebesar omzet. Kalau satu batang dijual Rp 4.500 dan biaya variabelnya Rp 2.500, yang tersisa Rp 2.000. Dan tambahan itu hanya sah kalau ada bukti permintaan: pesanan ditolak, daftar tunggu, atau komitmen pelanggan.

### Kualitas dan keselamatan

Mutu yang lebih konsisten dan tempat kerja lebih aman adalah manfaat nyata, tetapi sulit diberi rupiah. Tulis terpisah dalam daftar "manfaat non-uang". Jangan memaksakan angka karangan supaya NPV terlihat bagus. Kalau investasi demi keselamatan memang wajib, putuskan atas dasar kewajiban itu, lalu cari pilihan termurah yang memenuhinya.

### Tabel manfaat dan keyakinan

Setiap manfaat diberi tingkat keyakinan. Ini membuat diskusi dengan Pak Hasan jauh lebih sehat daripada satu angka tunggal.

| Manfaat | Per bulan (Rp, ilustrasi) | Bukti | Keyakinan |
|---|---|---|---|
| Lembur berkurang 40 jam x Rp 20.000 | 800.000 | Daftar hadir 3 bulan | Sedang |
| Bahan terbuang berkurang (gagal 5% ke 2%) | 250.000 | Check sheet, uji coba | Sedang |
| Margin 400 batang tambahan x Rp 2.000 | 800.000 | Dua pelanggan menyatakan minat | Rendah |
| Tambahan listrik | (200.000) | Spesifikasi daya | Sedang |
| Perawatan | (150.000) | Penawaran penjual | Rendah |
| **Manfaat bersih per bulan** | **1.500.000** | | |

Angka lembur, gagal, dan tambahan penjualan di atas sengaja dibuat sederhana. Yang perlu kamu tiru adalah bentuk tabelnya.

## 5.5 Payback dan NPV untuk Satu Mesin

Kita pakai satu contoh yang akan menemani sisa bab ini.

> Ilustrasi terpisah. Pabrik Lilin Pelita Jaya (fiktif) mempertimbangkan unit pemanas-tuang dengan pengatur suhu.

| Pos | Nilai (Rp) |
|---|---|
| Harga alat | 36.000.000 |
| Instalasi listrik dan pemasangan | 4.000.000 |
| Pelatihan dan batch percobaan | 2.000.000 |
| **Investasi awal** | **42.000.000** |
| Tambahan stok bahan dan barang jadi (modal kerja) | 3.000.000 |
| Perkiraan harga jual bekas akhir tahun ke-5 | 5.000.000 |

Manfaat bersih Rp 1.500.000 per bulan berarti Rp 18.000.000 per tahun. Di tahun pertama, karena orang masih belajar, kita anggap hanya Rp 12.000.000. Tambahan stok dikembalikan di akhir tahun kelima. Pajak diabaikan demi kesederhanaan; C03 bab 6 menunjukkan cara memasukkannya, dan perlakuan pajak perlu dicek pada aturan terbaru.

```
Tahun        0      1     2     3     4     5
Arus kas   -45,0  12,0  18,0  18,0  18,0  26,0     (juta rupiah)
Tahun 5 = 18 manfaat + 5 jual bekas + 3 modal kerja kembali
```

### Payback

**Payback period** adalah lama waktu sampai uang yang keluar kembali.

```
Kumulatif: tahun 0 = -45
           tahun 1 = -33
           tahun 2 = -15
           tahun 3 = +3
Payback = 2 + 15/18 = sekitar 2,8 tahun
```

Payback mudah dijelaskan dan memberi gambaran risiko: semakin cepat uang kembali, semakin kecil peluang keadaan berubah sebelum modal pulih. Kelemahannya, payback tidak memperhitungkan nilai waktu uang dan mengabaikan arus kas setelah titik impas.

### NPV

**Net present value** (NPV) menjumlahkan arus kas yang sudah didiskontokan ke nilai hari ini. **Tingkat diskonto** (discount rate) mencerminkan imbal hasil yang layak diharapkan dari uang itu di tempat lain dengan risiko sebanding. Untuk ilustrasi kita pakai 15% per tahun. Ini bukan angka standar; C03 bab 4 membahas cara memikirkannya.

```
NPV = Σ arus kas tahun t / (1 + r)^t
```

| Tahun | Arus kas (juta) | Faktor diskonto 15% | Nilai sekarang (juta) |
|---|---|---|---|
| 0 | -45,0 | 1,0000 | -45,00 |
| 1 | 12,0 | 0,8696 | 10,43 |
| 2 | 18,0 | 0,7561 | 13,61 |
| 3 | 18,0 | 0,6575 | 11,84 |
| 4 | 18,0 | 0,5718 | 10,29 |
| 5 | 26,0 | 0,4972 | 12,93 |
| **NPV** | | | **sekitar 14,1** |

NPV positif Rp 14,1 juta berarti: **kalau semua asumsi benar**, mesin memberi imbal hasil di atas 15% per tahun dan menambah nilai setara Rp 14,1 juta hari ini. IRR (tingkat diskonto yang membuat NPV nol) sekitar 26%.

Di spreadsheet, fungsi NPV biasanya menganggap arus pertama terjadi satu periode lagi. Jadi tulis investasi awal di luar fungsi:

```
=B2 + NPV(0,15; C2:G2)
```

### Apa yang sebenarnya dikatakan angka itu

"NPV positif" bukan perintah membeli. Ia berarti usulan lolos saringan pertama. Pertanyaan berikutnya: seberapa yakin kita pada setiap asumsi, dan apakah keluarga sanggup menanggung kalau hasilnya buruk? Uang Rp 45 juta yang keluar di awal harus ada tanpa mengganggu gaji, bahan, dan cicilan. Periksa proyeksi kas, bukan hanya NPV. Ingat pelajaran C01: usaha yang untung bisa kehabisan uang.

### Menata spreadsheet supaya bisa diperdebatkan

Spreadsheet investasi yang baik bisa dibaca orang lain tanpa kamu dampingi. Pisahkan tiga bagian. Pertama, **asumsi**: semua angka yang bisa diperdebatkan, masing-masing di selnya sendiri, dengan kolom sumber. Kedua, **hitungan**: hanya rumus yang merujuk ke asumsi. Ketiga, **ringkasan**: NPV, payback, titik impas, dan rekomendasi.

| Asumsi | Nilai | Sumber | Keyakinan |
|---|---|---|---|
| Harga alat | 36.000.000 | Penawaran tertulis penjual | Tinggi |
| Jam lembur dihemat per bulan | 40 | Daftar hadir | Sedang |
| Upah lembur per jam | 20.000 | Catatan upah | Tinggi |
| Batang tambahan per bulan | 400 | Pembicaraan dengan dua pelanggan | Rendah |
| Margin kontribusi per batang | 2.000 | Perhitungan HPP bab 1 | Sedang |
| Tingkat diskonto | 15% | Kesepakatan keluarga | Sedang |

Semua nilai di tabel itu ilustrasi. Kalau Pak Hasan berkata, "Lembur tidak sebanyak itu," kamu cukup mengubah satu sel dan hasilnya ikut berubah di depan mata. Perdebatan bergeser dari "setuju atau tidak" menjadi "angka mana yang benar", dan itu jauh lebih produktif.

Hindari dua kebiasaan buruk: mengetik angka langsung di dalam rumus, dan menyimpan beberapa salinan berkas dengan nama seperti "final" dan "final banget". Satu berkas, dengan catatan perubahan, sudah cukup.

### Bias yang sering menyelinap

Angka investasi ditulis oleh orang yang punya keinginan, termasuk kamu. Kenali beberapa jebakan berikut.

- **Optimisme**: masa belajar dianggap singkat dan permintaan dianggap pasti datang.
- **Jangkar harga** (anchoring): harga pertama dari penjual menjadi patokan, sehingga potongan kecil terasa murah.
- **Mencari pembenaran**: setelah jatuh hati, kamu hanya mengumpulkan bukti yang mendukung.
- **Biaya hangus**: sudah membayar uang muka, lalu terus menambah uang pada alat yang jelas bermasalah.

Penangkalnya praktis. Tulis asumsi sebelum menghitung hasil. Minta satu orang bertugas mencari alasan usulan ini bisa gagal. Bayangkan setahun dari sekarang mesin itu menganggur, lalu tulis tiga penyebab paling mungkin. Latihan terakhir ini sering disebut pre-mortem, dan hasilnya biasanya langsung bisa diubah menjadi syarat pembelian atau aturan berhenti.

## 5.6 Sensitivitas dan Titik Impas

**Analisis sensitivitas** (sensitivity analysis) mengubah satu asumsi, menahan yang lain, lalu melihat dampaknya.

| Skenario (ilustrasi) | NPV (juta) | Keputusan bila hanya angka |
|---|---|---|
| Dasar | 14,1 | Lolos |
| Harga investasi naik 20% dari Rp 42 juta menjadi Rp 49,2 juta | 6,9 | Lolos tipis |
| Manfaat bersih turun 30% | -2,4 | Tidak |
| Alat hanya berguna 3 tahun, dijual Rp 10 juta | -0,6 | Tidak |
| Tingkat diskonto 25% | 1,2 | Nyaris nol |
| Tidak ada penjualan tambahan sama sekali (tanpa modal kerja) | -13,8 | Jelas tidak |

Baris terakhir adalah yang paling penting. Dari Rp 1.500.000 manfaat per bulan, Rp 800.000 berasal dari penjualan tambahan yang keyakinannya **rendah**. Tanpa itu, NPV berbalik menjadi negatif besar. Jadi keputusan ini sebenarnya bukan keputusan tentang mesin. Ini keputusan tentang **apakah permintaan tambahan itu nyata**.

Temuan seperti ini mengubah apa yang harus kamu lakukan minggu depan: bukan menawar harga mesin, melainkan memastikan komitmen pelanggan.

### Titik impas

**Titik impas NPV** adalah nilai asumsi yang membuat NPV tepat nol. Untuk contoh ini, dengan tahun pertama sebesar dua pertiga manfaat penuh, manfaat bersih minimum sekitar Rp 13,4 juta per tahun, atau **sekitar Rp 1,12 juta per bulan**. Bandingkan dengan perkiraan Rp 1,5 juta: ruang salahnya sekitar seperempat.

Di spreadsheet, gunakan fitur Goal Seek: minta sel NPV menjadi 0 dengan mengubah sel manfaat bulanan.

Angka titik impas sangat berguna untuk percakapan. "Alat ini layak kalau bisa menghasilkan atau menghemat minimal Rp 1,12 juta sebulan. Menurut Bapak, realistis tidak?" Pak Hasan mungkin tidak peduli pada NPV, tetapi punya puluhan tahun pengalaman tentang apakah angka bulanan itu masuk akal.

### Skenario gabungan

Di dunia nyata, asumsi jarang meleset satu per satu. Permintaan lemah sering datang bersamaan dengan masa belajar yang lebih panjang. Susun tiga skenario (buruk, dasar, baik) dengan beberapa asumsi bergerak sekaligus. Lalu tanyakan: di skenario buruk, apakah kita masih bisa membayar kewajiban? Kalau tidak, mengecilkan proyek lebih baik daripada berharap.

### Membandingkan dua penawaran mesin

Harga yang lebih murah belum tentu lebih murah dimiliki. Ilustrasi terpisah: penawaran A adalah unit di contoh kita, total Rp 42 juta dengan perawatan Rp 150.000 per bulan. Penawaran B hanya Rp 36 juta termasuk pasang dan pelatihan, jadi hemat Rp 6 juta di awal, tetapi perawatannya Rp 350.000 per bulan karena suku cadang didatangkan dari luar kota.

Selisih perawatan Rp 200.000 per bulan berarti Rp 2,4 juta per tahun. Faktor anuitas lima tahun pada 15% sekitar 3,352, sehingga nilai sekarang selisih itu sekitar Rp 8,0 juta. Penghematan awal Rp 6 juta habis, dan B menjadi lebih mahal sekitar Rp 2 juta dalam nilai sekarang. Itu pun belum menghitung hari produksi yang hilang saat menunggu suku cadang.

Saat membandingkan penawaran, samakan dulu isinya: apakah harga sudah termasuk kirim, pasang, pelatihan, garansi, dan suku cadang awal. Penawaran yang tampak murah sering murah karena sebagian pos belum ditulis.

### Jangan lupa pesaing termurah: perbaikan proses

Pembanding sebuah mesin bukan hanya mesin lain. Bandingkan juga dengan perbaikan proses. Ilustrasi terpisah: Dina memperkirakan bahwa termometer yang lebih baik, meja tuang yang ditata ulang, dan SOP suhu butuh biaya Rp 3 juta sekali saja, dengan manfaat bersih Rp 500.000 per bulan atau Rp 6 juta per tahun selama lima tahun.

```
NPV perbaikan = 6 x 3,352 - 3 = sekitar 17,1 juta
NPV mesin     = sekitar 14,1 juta
```

Perbaikan proses memberi nilai lebih besar dengan uang di muka jauh lebih kecil, dan hasilnya tidak bergantung pada penjualan tambahan. Langkah yang masuk akal adalah menjalankan perbaikan dulu, mengukur ulang garis dasar, lalu menghitung mesin lagi. Perhatikan bahwa setelah perbaikan, manfaat tambahan dari mesin akan **lebih kecil** daripada hitungan semula, karena sebagian masalah sudah selesai. Jangan menjumlahkan kedua manfaat itu begitu saja, supaya penghematan yang sama tidak dihitung dua kali.

## 5.7 Beli, Sewa, atau Rakit

Ada tiga cara mendapatkan kemampuan yang sama.

- **Beli**: membayar di depan, alat menjadi milik usaha, semua risiko kerusakan dan keusangan ditanggung sendiri.
- **Sewa** (lease atau rental): membayar berkala untuk memakai. Modal awal kecil, fleksibel, tetapi total bayar bisa lebih besar dan syarat kontraknya mengikat.
- **Rakit**: membuat sendiri atau memesan ke bengkel lokal. Bisa murah dan pas dengan kebutuhan, tetapi risiko keandalan dan keselamatan lebih tinggi.

Ada juga pilihan keempat yang sering terlupakan: **beli bekas**. Harga lebih rendah, tetapi kondisi, riwayat perawatan, dan ketersediaan suku cadang harus diperiksa.

### Membandingkan dengan angka

Ilustrasi terpisah, dengan manfaat operasional yang sama (Rp 18 juta per tahun, Rp 12 juta di tahun pertama sebelum memperhitungkan beda biaya pilihan):

- **Sewa**: sewa Rp 1.000.000 per bulan termasuk perawatan. Uang di awal: instalasi dan pelatihan Rp 6 juta, deposit Rp 3 juta, modal kerja Rp 3 juta. Deposit dan modal kerja kembali di tahun ke-5.
- **Rakit**: pembuatan Rp 22 juta plus instalasi dan pelatihan Rp 6 juta, modal kerja Rp 3 juta. Perawatan Rp 150.000 per bulan lebih mahal. Di tahun pertama hanya separuh manfaat karena penyesuaian. Alat rakitan dianggap bisa dijual Rp 2 juta.

Perhatikan bahwa sewa menghemat biaya perawatan Rp 1,8 juta per tahun dibandingkan beli, tetapi membayar Rp 12 juta sewa.

| Pilihan | Arus kas tahun 0 sampai 5 (juta) | NPV 15% (juta) | Payback |
|---|---|---|---|
| Beli | -45; 12; 18; 18; 18; 26 | 14,1 | 2,8 tahun |
| Sewa | -12; 1,8; 7,8; 7,8; 7,8; 13,8 | 11,9 | 2,3 tahun |
| Rakit | -31; 8,1; 16,2; 16,2; 16,2; 21,2 | 18,7 | 2,4 tahun |

Di atas kertas rakit menang. Tetapi uji versi buruknya: tahun pertama tidak menghasilkan apa-apa, tahun 2 sampai 5 hanya 60% manfaat, alat tidak laku dijual. NPV rakit menjadi sekitar **-5,4 juta**. Selain itu, pemanas rakitan untuk bahan mudah terbakar membawa risiko kebakaran dan sengatan listrik yang tidak masuk tabel. Untuk alat yang memanaskan lilin, merakit sendiri hanya layak kalau dikerjakan pihak yang kompeten, punya pengaman (pemutus suhu berlebih, pembumian, pengaman arus), dan diperiksa sebelum dipakai. Kalau tidak ada yang sanggup bertanggung jawab atas itu, coret pilihan rakit.

Sewa memberi satu hal yang tidak tertangkap NPV: **jalan keluar**. Kalau permintaan tidak datang, kontrak bisa dihentikan (tergantung syaratnya) dan kerugian terbatas. Nilai fleksibilitas ini besar justru ketika asumsi permintaan lemah, seperti dalam contoh kita. Pilihan yang masuk akal: sewa 6 sampai 12 bulan sebagai uji, lalu beli kalau angkanya terbukti.

### Hal yang dibaca di kontrak sewa

1. Lama kontrak minimum dan denda berhenti lebih awal.
2. Siapa menanggung perbaikan dan berapa batas waktu respons.
3. Kenaikan harga sewa di periode berikutnya.
4. Hak membeli alat di akhir masa sewa dan bagaimana harganya dihitung.
5. Tanggung jawab bila alat rusak karena kebakaran atau banjir, serta asuransi.

Untuk kontrak bernilai besar, minta pendapat ahli hukum. Perlakuan pajak dan pencatatan sewa bisa berbeda dari beli, jadi cek aturan terbaru dengan akuntan.

### Kalau mempertimbangkan mesin bekas

Mesin bekas bisa masuk akal untuk alat yang sederhana, mekanis, dan suku cadangnya umum. Untuk alat pemanas dan kelistrikan, risikonya lebih tinggi karena kerusakan isolasi atau pengaman tidak selalu terlihat. Periksa setidaknya hal-hal ini sebelum menawar:

- Mengapa dijual, sudah dipakai berapa lama, dan untuk bahan apa.
- Apakah alat bisa dinyalakan di hadapanmu dan bekerja selama satu batch penuh.
- Apakah angka pengatur suhu cocok dengan termometer terpisah.
- Kondisi kabel, sambungan, wadah, keran, dan bekas kebocoran atau gosong.
- Apakah suku cadangnya masih bisa dicari.
- Siapa teknisi yang bersedia memeriksa sebelum transaksi.

Dalam analisis, mesin bekas perlu masa pakai yang lebih pendek, biaya perawatan yang lebih tinggi, dan cadangan perbaikan di awal. Kalau dengan asumsi itu pun masih layak, barulah ia kandidat.

### Sesudah membeli: masa penerimaan

Keputusan belum selesai saat barang tiba. Rencanakan masa penerimaan selama beberapa minggu:

1. Pemeriksaan fisik dan kelengkapan dibandingkan dengan perjanjian.
2. Pemasangan oleh pihak yang disepakati, disertai pemeriksaan listrik.
3. Uji kosong, lalu uji dengan sedikit bahan, selalu diawasi.
4. Uji batch penuh terhadap kriteria lulus yang sudah ditulis.
5. Pelatihan minimal dua orang, supaya tidak tercipta orang kunci baru.
6. SOP baru atau revisi, termasuk cara menyalakan, mematikan, membersihkan, dan tindakan darurat.
7. Jadwal perawatan dan daftar suku cadang awal.
8. Pelunasan setelah semua kriteria terpenuhi.

Cara manual lama sebaiknya tetap siap dipakai selama masa ini, supaya pesanan tidak bergantung pada alat yang belum terbukti.

## 5.8 Cara Membayar Bukan Alasan Membeli

Usulan yang layak bisa tetap membahayakan kalau dibiayai dengan cara yang salah. Pisahkan dua pertanyaan: **apakah mesinnya layak**, dan **bagaimana membayarnya**.

| Sumber dana | Kelebihan | Yang perlu diwaspadai |
|---|---|---|
| Kas usaha sendiri | Tanpa bunga, cepat | Bantalan kas menipis saat paceklik |
| Cicilan bank atau lembaga pembiayaan | Kas awal ringan | Cicilan tetap jalan saat penjualan turun; bunga dan syarat berubah, cek yang terbaru |
| Tempo dari penjual | Sederhana | Harga bisa sudah dinaikkan |
| Pinjaman keluarga atau dari usaha lain | Fleksibel | Kabur kalau tidak tertulis; menyangkut hubungan |

Kalau kas software company dipakai untuk mesin pabrik, catat sebagai pinjaman antar usaha, seperti prinsip entitas di C01. Untuk cicilan, buat proyeksi kas bulanan: saldo terendah selama setahun harus tetap aman, termasuk di bulan sepi.

### Contoh: proyek layak, kas tetap seret

Ilustrasi terpisah: seluruh Rp 45 juta dipinjam dengan cicilan anuitas 24 bulan dan bunga 1,25% per bulan. Cicilannya sekitar Rp 2,18 juta per bulan. Ini bukan angka bunga pasar; cek penawaran terbaru.

| Periode | Manfaat bersih per bulan | Cicilan per bulan | Selisih kas per bulan |
|---|---|---|---|
| Tahun 1 (masa belajar) | 1.000.000 | 2.180.000 | -1.180.000 |
| Tahun 2 | 1.500.000 | 2.180.000 | -680.000 |
| Tahun 3 sampai 5 | 1.500.000 | 0 | +1.500.000 |

NPV proyeknya positif, tetapi selama dua tahun usaha harus menambal sekitar Rp 22 juta dari kas lain (12 x 1,18 juta ditambah 12 x 0,68 juta). Kalau bantalan itu tidak ada, pilihannya adalah tenor lebih panjang (bunga total naik), uang muka lebih besar, sewa, atau menunda. Kelayakan dan keterjangkauan adalah dua ujian yang berbeda, dan sebuah usulan harus lulus keduanya.

## 5.9 Sebelum Uang Keluar: Uji, Syarat, dan Aturan Berhenti

Mesin adalah keputusan yang sulit dibatalkan. Turunkan risikonya dengan langkah bertahap.

### Uji sebelum beli

Minta uji dengan bahan, cetakan, dan resep pabrik sendiri. Buat daftar **kriteria lulus** sebelum uji, bukan sesudahnya:

| Kriteria | Batas lulus (ilustrasi) |
|---|---|
| Batang gagal dalam 200 batang uji | Paling banyak 6 |
| Berat batang | 80 +/- 2 gram |
| Waktu per batch | Lebih pendek minimal 20% dari garis dasar |
| Suhu permukaan luar | Aman disentuh atau diberi pelindung |
| Pembersihan | Selesai dalam 20 menit oleh karyawan sendiri |

Menetapkan kriteria lebih dulu melindungimu dari godaan menurunkan standar karena sudah terlanjur jatuh hati. Uji coba juga harus menghormati resep yang sudah dikendalikan versinya di OPS1 bab 5: perubahan suhu atau takaran adalah perubahan resep, dan dicatat sebagai versi baru.

### Syarat pembelian

Tulis di perjanjian: spesifikasi yang dijanjikan, jadwal kirim, pelatihan, garansi, ketersediaan suku cadang, dan pembayaran bertahap. Misalnya sebagian saat pesan, sebagian saat tiba, sisanya setelah lolos uji di lokasi. Pembayaran bertahap membuat penjual punya alasan untuk menuntaskan masalah.

### Aturan berhenti dan pemicu

Sebelum membeli, sepakati:

- Kalau setelah 3 bulan manfaat bersih di bawah Rp 1,12 juta per bulan (titik impas), kita adakan rapat evaluasi.
- Kalau komitmen pelanggan untuk 400 batang tambahan tidak tertulis sampai tanggal tertentu, kita pilih sewa atau tunda.
- Kalau dua kali terjadi insiden keselamatan terkait alat, alat berhenti dipakai sampai diperiksa.

### Satu halaman usulan

```
Judul       : Unit pemanas-tuang (ilustrasi)
Masalah     : gagal 5%, lembur 40 jam, pesanan tambahan tertunda
Pilihan     : tidak melakukan apa-apa | perbaikan SOP | sewa | beli | rakit
Investasi   : Rp 45 juta termasuk modal kerja (beli)
Manfaat     : Rp 1,5 juta per bulan, titik impas Rp 1,12 juta
NPV 15%     : Rp 14,1 juta; tanpa penjualan tambahan negatif
Risiko utama: permintaan belum pasti; suku cadang; kebakaran
Rekomendasi : sewa uji 6 bulan, beli bila kriteria tercapai
Penanggung  : Dina; keputusan bersama Pak Hasan
```

### Membicarakannya dengan keluarga

Di usaha keluarga, usulan investasi bukan hanya soal angka. Ayahmu mungkin membangun pabrik dengan cara manual dan merasa mesin menyiratkan bahwa caranya salah. Atau sebaliknya, ia sudah lama ingin mesin itu dan tidak senang kalau angkanya diragukan.

Beberapa kebiasaan membantu:

- Mulai dari masalah yang ia sendiri keluhkan, bukan dari mesin.
- Minta ia menilai asumsi: "Menurut Bapak, pelanggan itu benar-benar akan tambah pesan?"
- Tampilkan skenario buruk dengan tenang, sebagai cara melindungi usaha, bukan menjatuhkan idenya.
- Sepakati lebih dulu siapa yang memutuskan dan sampai batas uang berapa. Kalau tidak disepakati, keputusan mudah dibatalkan di tengah jalan.
- Catat keputusan dan alasannya, supaya tinjauan nanti tidak berubah menjadi saling menyalahkan.

Kalau Pak Hasan tetap ingin membeli padahal angkanya lemah, sebagai penerus kamu boleh menyatakan keberatan dengan jelas, mengusulkan batas risiko (misalnya sewa dulu), lalu menghormati keputusan pemilik. Yang penting, keberatan dan asumsinya tertulis sehingga bisa ditinjau bersama.

## 5.10 Sebelum dan Sesudah: Tinjauan Pasca-Investasi

**Tinjauan pasca-investasi** (post-investment review) adalah membandingkan hasil nyata dengan asumsi usulan, biasanya pada bulan ke-3, ke-6, dan ke-12. Tujuannya belajar, bukan mencari siapa yang salah. Tanpa tinjauan, orang akan terus menulis usulan optimistis karena tidak pernah diminta mempertanggungjawabkannya.

| Ukuran | Asumsi | Bulan 3 | Bulan 6 | Tindakan |
|---|---|---|---|---|
| Jam lembur dihemat | 40 | | | |
| Tingkat gagal | 2% | | | |
| Batang tambahan terjual | 400 | | | |
| Biaya listrik tambahan | 200.000 | | | |
| Jam henti karena alat | 0 sampai 4 | | | |

Angka manfaat diambil dari catatan produksi dan pembukuan, bukan dari ingatan. Di bab 6 kita membangun sistem pencatatannya.

## 5.11 Investasi di Usaha Software dan Media

Cara berpikir ini berlaku juga di usaha keduamu. "Mesin" bisa berarti server sendiri, lisensi perangkat lunak, studio rekaman, atau komputer untuk pekerjaan AI. Pertanyaannya sama: masalah apa, garis dasar apa, manfaat mana yang benar-benar uang, dan bagaimana keluar kalau salah.

Ada dua perbedaan. Pertama, teknologi digital cepat usang, jadi masa pakai 5 tahun sering terlalu optimistis. Kedua, pilihan sewa (layanan cloud, langganan) sangat tersedia, sehingga membeli perangkat sendiri perlu alasan kuat. Harga layanan cloud dan model AI berubah cepat; cek yang terbaru saat membuat perhitungan, jangan memakai angka dari ingatan.

## 5.12 Studi Kasus

### Kasus 1: Cetakan otomatis untuk musim ramai (fiktif, ilustrasi terpisah)

Pelita Jaya menerima pesanan besar menjelang akhir tahun. Seorang penjual menawarkan mesin cetak berkapasitas tiga kali lipat seharga Rp 90 juta. Pak Hasan tertarik karena dua tahun terakhir ada pesanan yang ditolak di bulan November dan Desember.

Dina melihat buku pesanan. Penolakan hanya terjadi sekitar enam minggu dalam setahun. Sisanya, peralatan sekarang menganggur dua hari per minggu. Kalau mesin dibeli, kapasitas tambahan hanya terpakai enam minggu.

Alternatif yang diusulkan: membuat stok lebih awal (dengan biaya simpan dan risiko warna memudar, perlu diuji), menambah satu shift sementara, atau menyewa alat selama musim ramai. Pelajaran kasus ini: **kapasitas puncak** yang pendek sering lebih murah diselesaikan dengan stok atau sewa. Lihat juga perencanaan produksi di OPS3 bab 6.

Pertanyaan diskusi: informasi apa lagi yang kamu butuhkan sebelum memutuskan?

### Kasus 2: Komputer AI di Studio Kanvas (fiktif, ilustrasi terpisah)

Studio Kanvas membayar layanan cloud Rp 6 juta per bulan untuk memproses video. Seorang anggota tim mengusulkan membeli komputer berdaya tinggi seharga Rp 80 juta supaya "tidak bayar sewa terus".

Pertanyaan yang dilupakan: berapa biaya listrik, siapa yang merawat, berapa lama komputer itu masih layak, apakah beban kerja stabil, dan apa yang terjadi kalau pelanggan utama pergi? Kalau layanan cloud bisa dihentikan bulan depan sedangkan komputer tidak bisa, sewa memberi fleksibilitas yang bernilai. Tim memutuskan mengukur beban kerja tiga bulan lebih dulu.

### Kasus 3: Mesin yang menganggur (fiktif)

Sebuah usaha sabun kecil membeli mesin pengemas tanpa menguji dengan kemasannya sendiri. Kemasan ternyata sobek karena bahannya lebih tipis daripada yang dipakai saat demo. Mengganti bahan kemasan menaikkan biaya per unit, dan mesin akhirnya dipakai hanya untuk sebagian produk. Kerugian terbesar bukan harga mesin saja, melainkan waktu pemilik yang habis mencari solusi. Pelajarannya: uji dengan bahan sendiri, dan tulis kriteria lulus.

### Periksa dirimu sebelum lanjut

Jawab tanpa melihat catatan. Kalau ada yang belum bisa, kembali ke subbabnya.

1. Arus kas apa di contoh mesin yang akan berubah kalau tambahan 400 batang ternyata hanya 150? Hitung perkiraan manfaat bulanannya. (Margin tambahan menjadi 150 x Rp 2.000 = Rp 300.000, sehingga manfaat bersih menjadi Rp 1.000.000, di bawah titik impas Rp 1,12 juta.)
2. Mengapa deposit sewa dicatat sebagai arus keluar di awal dan arus masuk di akhir?
3. Apa beda pertanyaan "layak" dan "terjangkau"?
4. Kriteria lulus uji apa yang paling penting untuk produkmu sendiri, dan siapa yang mengukurnya?

Nomor 1 menunjukkan betapa berguna titik impas: begitu komitmen pelanggan lebih kecil dari harapan, kamu langsung tahu keputusan berubah, tanpa menghitung ulang semuanya.

Satu catatan terakhir: simpan usulan asli setelah keputusan dibuat. Saat meninjau hasilnya, bandingkan dengan dokumen itu, bukan dengan ingatan tentang apa yang dulu dijanjikan.

## Kesalahan Umum

**1. Membandingkan harga mesin dengan penghematan kotor.** Lupa listrik, perawatan, pelatihan, dan masa belajar.

**2. Menghitung jam yang dihemat sebagai uang padahal tidak ada pengeluaran yang turun.**

**3. Memakai omzet tambahan, bukan margin kontribusi.**

**4. Menganggap kapasitas tambahan pasti terjual.**

**5. Mengisi asumsi sampai NPV positif.** Kalau kamu mengubah angka setelah melihat hasil, yang kamu buat adalah pembenaran, bukan analisis.

**6. Lupa modal kerja.** Produksi lebih banyak berarti bahan, stok, dan piutang lebih banyak.

**7. Tidak ada pilihan "perbaiki proses dulu".** Sering kali perbaikan murah menghasilkan sebagian besar manfaat.

**8. Mengabaikan keselamatan.** Alat pemanas tanpa pengaman bisa menghabiskan seluruh usaha.

**9. Tidak pernah meninjau kembali.**

## Rangkuman

- Mulai dari masalah dan garis dasar, bukan dari katalog mesin.
- Hitung hanya arus kas tambahan, dan gunakan biaya total kepemilikan.
- Penghematan jam, bahan, dan tambahan penjualan harus diuji: apakah uangnya benar-benar berubah?
- Payback menunjukkan seberapa cepat modal kembali; NPV menunjukkan nilai yang ditambahkan setelah memperhitungkan nilai waktu uang.
- Sensitivitas dan titik impas menunjukkan asumsi mana yang menentukan. Di contoh kita, permintaan tambahan adalah penentunya.
- Bandingkan beli, sewa, rakit, dan bekas; nilai fleksibilitas dan risiko keselamatan juga.
- Uji dengan bahan sendiri, tulis kriteria lulus, sepakati aturan berhenti, lalu tinjau hasilnya.

## Glosarium

| Istilah | Arti |
|---|---|
| Baseline | Kinerja sebelum perubahan, sebagai pembanding |
| Incremental cash flow | Arus kas yang berubah karena keputusan |
| Sunk cost | Uang yang sudah keluar dan tidak bisa kembali |
| Total cost of ownership | Seluruh biaya memiliki dan memakai alat selama masa pakai |
| Contribution margin | Harga jual dikurangi biaya variabel |
| Payback period | Lama waktu sampai modal kembali |
| NPV | Jumlah nilai sekarang arus kas, dikurangi investasi |
| Discount rate | Tingkat imbal hasil pembanding untuk mendiskontokan |
| IRR | Tingkat diskonto yang membuat NPV nol |
| Sensitivity analysis | Menguji dampak perubahan asumsi |
| Lease | Memakai aset dengan pembayaran berkala |
| Post-investment review | Membandingkan hasil nyata dengan asumsi awal |

## Soal Latihan

### A. Konsep

1. Mengapa biaya kunjungan pameran yang sudah kamu keluarkan tidak boleh masuk analisis?
2. Sebutkan dua kondisi di mana penghematan jam kerja bukan penghematan uang.
3. Mengapa NPV positif belum cukup untuk memutuskan membeli?
4. Jelaskan satu keunggulan sewa yang tidak tertangkap oleh NPV.
5. Apa bahaya menetapkan kriteria lulus setelah uji coba selesai?

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah. Abaikan pajak.

**B1.** Sebuah alat bantu takar berharga Rp 24.000.000 (termasuk pemasangan). Manfaat bersih Rp 9.000.000 per tahun selama 4 tahun, lalu alat dijual Rp 4.000.000 di akhir tahun ke-4. Hitung payback dan NPV pada tingkat diskonto 12%.

**B2.** Untuk B1, bagaimana NPV jika manfaat bersih hanya Rp 6.000.000 per tahun? Lalu cari manfaat tahunan yang membuat NPV nol.

**B3.** Pilihan lain untuk B1: (a) beli Rp 30.000.000, perawatan Rp 2.000.000 per tahun, dijual Rp 6.000.000 di akhir tahun ke-4; (b) sewa Rp 11.000.000 per tahun termasuk perawatan, dibayar di akhir tiap tahun. Manfaat operasionalnya sama, jadi bandingkan nilai sekarang biayanya pada 12%. Mana lebih murah, dan apa pertimbangan di luar angka?

**B4.** Sebuah mesin membuat output naik 500 batang per bulan. Harga jual Rp 4.000 dan biaya variabel Rp 2.600 per batang. Pelanggan hanya berkomitmen membeli 300 batang tambahan. Berapa manfaat margin bulanan yang boleh kamu pakai?

### C. Kasus

**C1.** Penjual menawarkan diskon 15% kalau Pelita Jaya membayar lunas minggu ini. Kamu belum melakukan uji dengan bahan sendiri dan belum mengumpulkan garis dasar. Tulis rekomendasimu dan kalimat yang akan kamu sampaikan kepada Pak Hasan.

**C2.** Adik sepupu menawarkan merakit pemanas lilin dengan separuh harga pasar. Susun daftar syarat yang harus dipenuhi sebelum kamu menyetujui atau menolaknya.

## Tugas Lapangan: Usulan Investasi Satu Halaman

1. Pilih satu alat yang sedang atau pernah diinginkan di pabrik (boleh sekecil timbangan digital).
2. Kumpulkan garis dasar minimal dua minggu untuk masalah yang ingin diselesaikan.
3. Tulis masalah dalam bentuk di 5.2.
4. Minta penawaran harga dan pertanyaan 5.3 dijawab tertulis. Jangan membayar apa pun dulu.
5. Buat tabel manfaat dengan tingkat keyakinan.
6. Hitung payback, NPV, dan titik impas; uji dua skenario buruk.
7. Tulis usulan satu halaman, termasuk kriteria lulus dan aturan berhenti, lalu diskusikan dengan ayahmu.

Kirim usulan (angka boleh disamarkan) kepada Claude sebagai dosen. Yang dinilai: kejelasan masalah, kejujuran asumsi, dan apakah kamu tahu kapan harus mengatakan tidak.

## Bacaan Lanjutan

- Richard A. Brealey, Stewart C. Myers, dan Franklin Allen, *Principles of Corporate Finance*. Rujukan untuk capital budgeting.
- Eliyahu M. Goldratt dan Jeff Cox, *The Goal*. Novel tentang bottleneck dan mengapa mesin tambahan tidak selalu menambah hasil.
- Jeffrey K. Liker, *The Toyota Way*. Tentang memilih teknologi yang melayani proses.

Di bab berikutnya kita membangun sistem pencatatan yang membuat garis dasar dan tinjauan investasi mungkin dilakukan tanpa mengandalkan ingatan.
