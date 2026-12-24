# Bab 4. Prioritas Analisis: Prinsip 80/20

> CST1 Pemecahan Masalah Terstruktur, bab 4. Setelah masalah dirumuskan (bab 1), dipecah menjadi issue tree (bab 2), dan diberi dugaan (bab 3), kamu biasanya punya lebih banyak hal untuk diperiksa daripada waktu yang tersedia. Bab ini membahas cara memilih: analisis mana yang dikerjakan, mana yang ditunda, mana yang dibuang, dan dalam urutan apa. Cara membuat diagram Pareto untuk data cacat sudah dikenalkan di C07 bab 5 dan diperdalam di OPS2 bab 3, jadi di sini hanya dirujuk. Cara mengumpulkan datanya ada di bab 5. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan mengapa memilih analisis sama pentingnya dengan mengerjakannya.
2. Memakai prinsip 80/20 sebagai alat mencari konsentrasi, tanpa menganggapnya sebagai hukum.
3. Memilih ukuran yang tepat (jumlah, uang, jam, atau keparahan) sebelum mengurutkan.
4. Menilai cabang issue tree dengan kepekaan sederhana, matriks dampak dan upaya, serta skor dugaan.
5. Menyusun urutan pengujian yang menghemat jam kerja.
6. Membuat rencana analisis satu halaman lengkap dengan bentuk hasil, pemilik, dan tenggat.
7. Memangkas cabang secara terbuka dan meninjau prioritas ketika informasi baru masuk.

## Cara Belajar Bab Ini

Siapkan sekitar sembilan jam: tiga setengah jam membaca dan menghitung ulang contoh, dua jam soal latihan, dan tiga setengah jam untuk tugas lapangan. Kerjakan hitungannya sendiri di spreadsheet. Angkanya sederhana, tetapi penilaian baru terasa ketika kamu mengubah satu angka dan melihat urutan prioritasnya bergeser.

Siapkan juga issue tree dan daftar dugaan dari bab 2 dan 3. Kalau belum ada, pakai contoh berjalan bab ini: sebagian pesanan di Pabrik Lilin Pelita Jaya terlambat dikirim, dan Pak Hasan harus memutuskan bulan depan apakah menambah cetakan, menambah orang (paling cepat setelah musim ramai berikutnya), atau mengubah cara memesan bahan.

Satu kebiasaan yang perlu dibawa: sebelum mulai mengerjakan sebuah analisis, tulis satu kalimat tentang keputusan apa yang bisa berubah karena hasilnya. Kalau kalimat itu tidak bisa ditulis, analisisnya belum pantas masuk daftar.

## 4.1 Mengapa Harus Memilih

Issue tree yang baik bersifat lengkap. Itu memang tujuannya: tidak ada kemungkinan yang terlewat. Tetapi kelengkapan yang berguna untuk berpikir berubah menjadi beban kalau semua cabangnya diperlakukan sama saat dikerjakan.

Hitung kasar saja. Pohon Dina untuk keterlambatan di bab 2 punya tiga belas ujung cabang. Kalau setiap cabang rata-rata butuh empat jam untuk diperiksa dengan layak:

```
13 cabang x 4 jam = 52 jam
Waktu tersedia    = 4 jam per minggu (dari jatah 8 sampai 10 jam)
Lama pengerjaan   = 52 / 4 = 13 minggu
```

Keputusan Pak Hasan jatuh bulan depan. Rencana tiga belas minggu akan selesai jauh setelah keputusan diambil, dan analisis yang datang setelah keputusan hanya berfungsi sebagai catatan sejarah. Jadi pertanyaannya bukan apakah kamu akan melewatkan sesuatu. Kamu pasti melewatkan sesuatu. Pertanyaannya apakah yang dilewati itu dipilih dengan sadar atau terjadi karena kehabisan waktu.

Bila prioritas tidak dipilih, ia dipilih oleh hal lain: data yang paling mudah diambil, cabang yang paling kamu pahami, keluhan yang paling baru terdengar, atau pendapat orang yang paling keras suaranya. Tak satu pun berhubungan dengan besarnya pengaruh pada keputusan.

### Tiga pertanyaan penyaring

Sebelum teknik apa pun, ajukan tiga pertanyaan untuk setiap cabang:

1. **Seberapa besar pengaruhnya** terhadap masalah atau keputusan bila cabang ini memang penyebabnya?
2. **Seberapa mungkin** cabang ini berperan, berdasarkan apa yang sudah diketahui?
3. **Seberapa murah** memeriksanya, dalam jam, uang, dan gangguan kepada orang?

Cabang yang besar pengaruhnya, masuk akal, dan murah diperiksa jelas didahulukan. Cabang yang kecil, tidak masuk akal, dan mahal jelas dibuang. Sisanya butuh pertimbangan, dan seluruh bab ini membantu mempertimbangkannya dengan tertib.

### Tidak mengerjakan adalah keputusan

Orang yang rajin sering merasa bersalah ketika tidak memeriksa sesuatu. Ubah cara pandangnya. Jam yang dipakai untuk memeriksa hal kecil diambil dari jam untuk hal besar. Menolak satu analisis berarti melindungi analisis lain. Yang perlu kamu jaga hanya dua hal: alasan penolakan ditulis, dan ada syarat yang akan membuat cabang itu dibuka lagi.

## 4.2 Prinsip 80/20

Pengamatan yang melatarbelakangi prinsip ini sederhana: akibat jarang tersebar merata di antara sebab. Sebagian kecil pelanggan sering menyumbang sebagian besar penjualan, sebagian kecil jenis kesalahan menghasilkan sebagian besar kerugian, sebagian kecil fitur dipakai untuk sebagian besar pekerjaan. Nama Vilfredo Pareto dilekatkan pada gagasan ini, dan Joseph Juran mempopulerkannya dalam manajemen mutu.

Angka 80 dan 20 hanya julukan. Di datamu bisa jadi 70/30, 90/10, atau hampir rata. Dua angka itu juga tidak perlu berjumlah seratus, karena yang satu menghitung sebab dan yang lain menghitung akibat. Kalimat yang benar adalah: periksa apakah akibat terkonsentrasi, dan bila ya, mulailah dari tempat konsentrasinya.

### Contoh pertama: biaya per lilin

Di bab 3, margin Pelita Jaya turun terutama karena biaya variabel per lilin naik Rp1.100. Rinciannya:

| Komponen | Kenaikan per lilin (Rp) | Persen dari kenaikan | Kumulatif |
| --- | --- | --- | --- |
| Parafin | 600 | 54,5% | 54,5% |
| Upah borongan | 400 | 36,4% | 90,9% |
| Pewarna dan sumbu | 100 | 9,1% | 100,0% |
| Kemasan | 0 | 0,0% | 100,0% |

Dua dari empat komponen menjelaskan sekitar 91 persen kenaikan. Analisis mendalam tentang harga sumbu atau kotak kemasan, seberapa rapi pun, paling banyak menyentuh Rp100. Itu bukan berarti sumbu tidak penting untuk mutu. Artinya, untuk pertanyaan "mengapa biaya per lilin naik", ia bukan tempat memulai.

### Contoh kedua: konsentrasi yang tidak setajam harapan

Dina juga mendaftar penjualan satu triwulan menurut pelanggan, dalam juta rupiah:

| Pelanggan | Penjualan | Kumulatif | Persen kumulatif |
| --- | --- | --- | --- |
| A | 62 | 62 | 33,2% |
| B | 48 | 110 | 58,8% |
| C | 21 | 131 | 70,1% |
| D | 14 | 145 | 77,5% |
| E | 11 | 156 | 83,4% |
| F | 9 | 165 | 88,2% |
| G | 7 | 172 | 92,0% |
| H | 6 | 178 | 95,2% |
| I | 5 | 183 | 97,9% |
| J | 4 | 187 | 100,0% |

Untuk mencapai sekitar 80 persen diperlukan lima pelanggan dari sepuluh, bukan dua. Polanya tetap berguna, karena dua pelanggan teratas menyumbang hampir 59 persen. Tetapi kalau Dina memaksakan kalimat "20 persen pelanggan menghasilkan 80 persen penjualan", ia akan salah, dan lima pelanggan yang bersama-sama menyumbang kurang dari 17 persen mungkin diperlakukan seakan tidak ada.

Perhatikan pula risiko yang muncul dari konsentrasi: kehilangan pelanggan A saja berarti kehilangan sepertiga penjualan. Daftar yang sama dipakai untuk dua pertanyaan berbeda, yaitu di mana usaha mencari perbaikan dan di mana usaha paling rapuh.

### Cara membuat tabel konsentrasi

Langkahnya empat:

1. Tentukan akibat yang diukur (rupiah, jam, jumlah kejadian) dan periodenya.
2. Jumlahkan per kategori, lalu urutkan dari terbesar.
3. Hitung persen masing-masing dan persen kumulatif.
4. Tandai berapa kategori teratas yang bersama-sama mencapai sebagian besar, lalu periksa apakah daftar itu masuk akal.

Di spreadsheet, langkah ketiga cukup satu rumus untuk jumlah berjalan dibagi total. Kategori "lain-lain" yang besar adalah tanda pengelompokanmu belum selesai, karena bisa jadi penyebab utama bersembunyi di dalamnya.

### Satu lapis lagi

Konsentrasi di lapisan pertama jarang cukup untuk bertindak. "Parafin menyumbang 54,5 persen kenaikan" belum mengatakan apa yang harus diubah. Ambil kategori teratas lalu pecah sekali lagi. Biaya parafin per lilin adalah harga per kilogram dikalikan kilogram per lilin, dan di bab 3 terlihat bahwa harganya tetap sementara pemakaiannya naik. Pemakaian bisa dipecah lagi: bahan yang menjadi lilin jadi, bahan yang terbuang, dan bahan dari lilin gagal.

Berhentilah memecah ketika kategori yang kamu temukan sudah menunjuk ke tindakan atau pemeriksaan yang jelas. "Lilin gagal dari satu set cetakan" sudah bisa diperiksa. "Parafin" belum. Sebaliknya, memecah sampai setiap kelompok hanya berisi satu atau dua kejadian membuat urutannya ditentukan kebetulan.

Waspadai juga periode. Konsentrasi pada satu bulan bisa lahir dari satu kejadian besar, misalnya satu pesanan hotel yang seluruhnya diulang. Sebelum menyimpulkan bahwa sebuah kategori dominan, lihat apakah ia tetap di atas pada periode lain. Kalau hanya sekali, perlakukan sebagai kejadian yang perlu dipahami, bukan pola.

## 4.3 Pilih Ukuran yang Tepat

Urutan prioritas bisa terbalik hanya karena ukurannya diganti. Ini sumber kesalahan yang halus: tabelnya benar, hitungannya benar, tetapi jawabannya untuk pertanyaan lain.

### Contoh Studio Kanvas

Studio Kanvas punya produk kecil berbayar. Bayu mencatat permintaan bantuan selama sebulan beserta rata-rata jam penanganannya.

| Jenis permintaan | Jumlah | Jam per kasus | Total jam |
| --- | --- | --- | --- |
| Lupa sandi | 60 | 0,1 | 6,0 |
| Pertanyaan tagihan | 20 | 0,25 | 5,0 |
| Impor data gagal | 8 | 2,5 | 20,0 |
| Angka laporan salah | 5 | 3,0 | 15,0 |
| Lain-lain | 7 | 0,5 | 3,5 |
| Total | 100 | | 49,5 |

Menurut jumlah, lupa sandi adalah juaranya dengan 60 persen. Menurut jam, ia hanya sekitar 12 persen. Impor data gagal dan angka laporan salah, hanya 13 kasus, menghabiskan 35 dari 49,5 jam, atau 70,7 persen.

Kalau pertanyaannya "bagaimana mengurangi beban tim", ukurannya jam, dan sasarannya impor serta laporan. Kalau pertanyaannya "bagaimana mengurangi gangguan yang dirasakan pengguna", jumlah kasus lebih relevan. Kalau pertanyaannya "apa yang bisa membuat pelanggan pergi", angka laporan yang salah mungkin berada paling atas walau jumlahnya paling kecil, karena ia merusak kepercayaan terhadap produk.

### Empat ukuran yang umum

- **Jumlah kejadian.** Mudah dihitung. Cocok bila setiap kejadian bobotnya hampir sama.
- **Uang.** Kerugian, biaya, atau margin. Cocok untuk keputusan investasi dan harga.
- **Waktu.** Jam kerja atau lama tunggu. Cocok bila kapasitas orang menjadi kendala.
- **Keparahan.** Risiko keselamatan, pelanggaran, atau hilangnya kepercayaan. Tidak selalu bisa dirupiahkan, dan tidak boleh tenggelam karena jarang.

Untuk penjualan, hati-hati memakai omzet ketika yang dimaksud adalah keuntungan. Pelanggan terbesar menurut omzet bisa mendapat potongan paling besar, meminta pengiriman paling sering, dan membayar paling lambat. Margin kontribusi (C02) lebih mendekati pertanyaan "siapa yang menghidupi usaha".

### Mengecek dengan dua ukuran

Kebiasaan yang murah: urutkan menurut dua ukuran yang berbeda. Kategori yang berada di atas pada keduanya adalah sasaran yang aman. Kategori yang posisinya berubah jauh meminta kamu memilih dengan sadar ukuran mana yang sesuai dengan keputusan, dan menuliskan alasannya.

Tentukan ukuran utama sebelum melihat hasil. Kalau ukuran dipilih sesudahnya, selalu ada satu ukuran yang membuat cabang favoritmu naik ke puncak.

## 4.4 Kepekaan: Variabel Mana yang Menggerakkan Hasil

Pareto bekerja untuk hal yang sudah terjadi dan bisa dijumlahkan. Untuk pertanyaan ke depan, seperti "tuas mana yang paling memengaruhi laba", pakai analisis kepekaan: ubah satu variabel, biarkan yang lain tetap, dan lihat seberapa jauh hasil bergerak.

### Laba triwulan Pelita Jaya

Angka dari bab 3, ditambah biaya tetap ilustrasi Rp40.000.000 per triwulan:

```
Lilin terjual        = 10.400
Harga jual           = Rp21.000
Biaya variabel       = Rp15.100 per lilin
Margin kontribusi    = Rp5.900 per lilin
Laba = 10.400 x 5.900 - 40.000.000 = Rp21.360.000
```

Sekarang gerakkan setiap variabel sebesar 5 persen ke arah yang menguntungkan.

| Perubahan 5 persen | Tambahan laba (Rp) |
| --- | --- |
| Harga jual naik Rp1.050 | 10.920.000 |
| Biaya variabel turun Rp755 | 7.852.000 |
| Jumlah terjual naik 520 lilin | 3.068.000 |
| Biaya tetap turun Rp2.000.000 | 2.000.000 |

Harga adalah tuas yang paling peka, lalu biaya variabel. Menambah penjualan 5 persen memberi kurang dari sepertiga dampak kenaikan harga 5 persen, karena setiap lilin tambahan hanya menyumbang margin Rp5.900 sementara kenaikan harga seluruhnya masuk margin.

### Jangan berhenti di persentase yang sama

Tabel di atas mengandaikan setiap variabel sama mudahnya digerakkan. Kenyataannya tidak. Menaikkan harga 5 persen bisa membuat sebagian pembeli pergi, yang berarti asumsi "yang lain tetap" tidak berlaku (elastisitas dibahas di C04 dan penetapan harga di MKT4). Karena itu tambahkan pertanyaan kedua: **seberapa jauh variabel ini masuk akal digerakkan, dan siapa yang mengendalikannya?**

Contoh: bila pemakaian parafin bisa dikembalikan dari 0,30 ke 0,28 kg per lilin, biaya turun Rp600 per lilin.

```
Penghematan = 600 x 10.400 = Rp6.240.000 per triwulan
```

Nilainya di bawah kenaikan harga 5 persen, tetapi tidak bergantung pada reaksi pembeli dan sebelumnya memang pernah dicapai. Untuk Dina, menyelidiki pemakaian parafin kemungkinan lebih layak didahulukan daripada studi panjang tentang cara menambah penjualan.

### Kepekaan sebagai penghemat waktu

Kepekaan juga menunjukkan variabel mana yang tidak perlu diperkirakan dengan teliti. Kalau hasil hampir tidak berubah saat biaya tetap digeser jauh, jangan habiskan sehari merapikan catatan biaya tetap. Pakai angka kasar. Ketelitian diberikan kepada variabel yang bisa membalikkan keputusan.

Cara membuat angka kasar yang jujur dibahas di bab 6. Untuk saat ini cukup ingat urutannya: hitung kasar dulu seluruh pohon, baru teliti cabang yang ternyata menentukan.

## 4.5 Matriks Dampak dan Upaya, serta Skor Dugaan

Banyak cabang tidak punya angka apa pun. Untuk itu pakai penilaian terstruktur.

### Matriks dua sumbu

Buat dua sumbu: dampak bila cabang ini benar (rendah atau tinggi) dan upaya untuk memeriksanya (rendah atau tinggi).

| | Upaya rendah | Upaya tinggi |
| --- | --- | --- |
| Dampak tinggi | Kerjakan sekarang | Rencanakan, pecah menjadi langkah kecil |
| Dampak rendah | Kerjakan bila sekalian lewat | Buang atau parkir |

Matriks ini cepat dan bisa dipakai bersama orang lain di selembar kertas. Kelemahannya: ia tidak memuat seberapa mungkin cabang itu benar. Cabang berdampak besar yang hampir mustahil bisa masuk kotak "kerjakan sekarang".

### Skor tiga faktor

Tambahkan faktor ketiga. Beri nilai 1 sampai 5 untuk:

- **Dampak** bila dugaan ini benar (5 berarti menentukan keputusan).
- **Peluang** dugaan ini benar (5 berarti petunjuk yang ada sudah kuat).
- **Kemudahan** memeriksanya (5 berarti bisa selesai dalam satu atau dua jam).

Kalikan ketiganya. Dina mengisinya bersama Pak Hasan dan Bu Tini untuk tujuh dugaan penyebab keterlambatan.

| Dugaan | Dampak | Peluang | Kemudahan | Skor |
| --- | --- | --- | --- | --- |
| H3: tanggal janji tidak dicocokkan dengan jadwal | 4 | 4 | 4 | 64 |
| H1: bahan datang terlambat | 4 | 3 | 4 | 48 |
| H2: kapasitas cetak tidak cukup saat pesanan menumpuk | 4 | 3 | 3 | 36 |
| Tenaga kurang karena absen | 3 | 2 | 4 | 24 |
| Pengulangan karena warna meleset | 3 | 2 | 3 | 18 |
| Kurir terlambat menjemput | 2 | 2 | 4 | 16 |
| Alat rusak | 2 | 1 | 5 | 10 |

Tiga dugaan teratas, H3, H1, dan H2, dibawa ke pengumpulan data di bab 5 (nomornya hanya label, bukan peringkat, dan berbeda dari H1 dan seterusnya untuk kasus margin di bab 3). Di keluarga, keyakinan awal yang paling kuat justru soal pemasok. Skor tidak membantahnya, sebab dugaan itu tetap masuk tiga besar, tetapi ia tidak lagi sendirian.

### Membaca skor dengan rendah hati

Angka 1 sampai 5 adalah urutan, bukan ukuran. Skor 48 tidak berarti dua kali lebih penting daripada 24. Perkalian juga memperbesar selisih kecil: menaikkan satu faktor dari 3 ke 4 mengubah skor sepertiganya.

Karena itu lakukan uji goyah. Ubah satu nilai yang paling kamu ragukan sebesar satu tingkat ke atas dan ke bawah. Kalau peluang dugaan kapasitas cetak dinaikkan dari 3 ke 4, skornya menjadi 48, sama dengan dugaan bahan, dan tiga besar tidak berubah. Kalau diturunkan menjadi 2, skornya 24, seri dengan tenaga kurang, sehingga tempat ketiga tidak sekokoh dua di atasnya. Dina tetap memilih kapasitas cetak karena keputusan membeli cetakan bergantung padanya. Kalau satu perubahan kecil mengeluarkan sebuah dugaan dari tiga besar, anggap keduanya setara dan pilih berdasarkan biaya atau risiko.

Perhatikan juga dugaan pengulangan warna yang hanya mendapat 18. Skor rendah mencerminkan apa yang diketahui saat itu, bukan kenyataan. Di bab 5, sebuah wawancara memunculkan pengulangan warna sebagai penjelasan yang patut diperiksa. Prioritas memang harus bisa berubah.

### Isi skor secara terpisah dulu

Kalau beberapa orang ikut menilai, minta masing-masing mengisi sendiri sebelum dibahas. Bila Pak Hasan menyebut angkanya lebih dulu, yang lain cenderung mengikuti. Selisih besar antar penilai justru berharga: biasanya salah satu tahu sesuatu yang tidak diketahui yang lain.

## 4.6 Urutan Pengujian

Memilih apa yang diperiksa belum menjawab mana yang lebih dulu. Urutan bisa menghemat banyak jam, terutama ketika dugaan utama bergantung pada beberapa syarat dan satu kegagalan sudah menggugurkannya.

### Syarat rapuh dan murah dulu

Di bab 3, Raka menduga Studio Kanvas akan lebih untung bila jam video dialihkan ke software. Ada empat syarat awal (syarat kelima soal arus kas, usul Sinta, diperiksa setelah keempatnya lolos). Bayu memberi perkiraan kasar berapa jam untuk memeriksanya dan seberapa mungkin masing-masing gagal.

| Syarat | Jam periksa | Peluang gagal | Peluang gagal per jam |
| --- | --- | --- | --- |
| S1: pendapatan per jam video lebih rendah | 12 | 0,48 | 0,040 |
| S2: permintaan software cukup | 6 | 0,30 | 0,050 |
| S3: tim mampu mengerjakan tambahan | 3 | 0,10 | 0,033 |
| S4: klien video bukan sumber klien software | 1 | 0,30 | 0,300 |

Aturan praktisnya: urutkan menurut peluang gagal per jam, dari yang tertinggi. Di sini S4, lalu S2, S1, S3. Pemeriksaan berhenti begitu satu syarat gagal. Dengan anggapan keempat syarat tidak saling memengaruhi, jam yang diharapkan:

```
Urutan S4, S2, S1, S3:
1 + (0,70 x 6) + (0,70 x 0,70 x 12) + (0,70 x 0,70 x 0,52 x 3)
= 1 + 4,2 + 5,88 + 0,76 = sekitar 11,8 jam

Urutan S1, S3, S2, S4:
12 + (0,52 x 3) + (0,52 x 0,90 x 6) + (0,52 x 0,90 x 0,70 x 1)
= 12 + 1,56 + 2,81 + 0,33 = sekitar 16,7 jam
```

Selisihnya hampir lima jam, atau lebih dari satu minggu jatah belajarmu, hanya karena urutan. Peluang-peluang tadi tentu tebakan. Tidak perlu tepat. Yang penting urutannya: pemeriksaan satu jam yang punya peluang nyata menggugurkan seluruh rencana hampir selalu pantas berada di depan.

### Ketergantungan antar analisis

Sebagian analisis tidak bisa dimulai sebelum yang lain selesai. Membandingkan jumlah pesanan mingguan dengan kemampuan cetak membutuhkan tanggal pesanan yang sudah disalin. Tandai ketergantungan ini. Analisis yang menjadi bahan banyak analisis lain (biasanya menyalin data dasar) sering harus dikerjakan lebih awal walau sendirian tidak menjawab apa pun.

Tandai juga yang bergantung pada orang lain: menunggu balasan pemasok, menunggu jadwal kosong narasumber, atau menunggu data terkumpul dua minggu. Mulai yang seperti itu lebih awal, lalu kerjakan hal lain sambil menunggu. Lembar catat harian yang dipasang hari Senin sudah berisi ketika kamu selesai menyalin nota.

## 4.7 Cukup Teliti, Bukan Seteliti Mungkin

Prioritas tidak hanya soal cabang mana, tetapi juga sedalam apa.

### Hasil yang menurun

Jam pertama sebuah analisis biasanya memberi paling banyak. Menyalin dua puluh pesanan sudah menunjukkan pola kasar. Dua puluh berikutnya mempertajam. Menyalin dua tahun penuh mungkin tidak mengubah urutan penyebab sama sekali. Berikan batas waktu di awal (**timebox**): "Saya pakai dua jam untuk pemasok, lalu menilai apakah perlu diteruskan."

Timebox bukan alasan bekerja asal. Di akhir waktu, kamu menulis temuan sementara, tingkat keyakinannya, dan apa yang akan didapat dari tambahan jam. Lalu memutuskan.

### Bertahap: kasar, lalu rinci

Kerjakan seluruh cabang prioritas secara kasar lebih dulu sebelum menyempurnakan satu. Kalau kamu menyelesaikan analisis pemasok sampai sempurna pada minggu pertama, lalu baru menyentuh jadwal pada minggu ketiga, kamu bisa terlambat mengetahui bahwa pemasok hanya menyumbang sebagian kecil. Versi kasar dari tiga analisis lebih berguna daripada versi sempurna dari satu.

### Sesuaikan dengan taruhan dan kemudahan dibalik

Keputusan murah yang bisa dibatalkan, misalnya mencoba papan jadwal di dinding selama dua minggu, cukup dengan petunjuk kasar. Keputusan mahal yang sulit dibalik, misalnya membeli cetakan baru atau menambah karyawan tetap, layak mendapat analisis lebih dalam. Menghitung nilai sebuah informasi secara formal dibahas di C05 bab 9, dan versi kasarnya dipakai di bab 5.

Pertanyaan praktis yang bisa kamu ajukan kapan saja: "Seandainya angka ini ternyata dua kali lipat atau separuhnya, apakah keputusanku berubah?" Bila tidak, ketelitian tambahan tidak membeli apa pun.

## 4.8 Yang Tidak Boleh Diukur dengan Skor

Skor dan Pareto membantu membandingkan hal yang sejenis. Beberapa hal harus ditangani di luar antrean.

- **Keselamatan.** Kabel terkelupas dekat parafin panas tidak menunggu skor. Kemungkinannya boleh kecil, tetapi akibatnya tidak bisa diperbaiki. Tangani dulu, analisis belakangan.
- **Kewajiban hukum dan janji yang sudah dibuat.** Kewajiban pajak, izin, atau kontrak bukan cabang yang boleh dipangkas karena dampaknya pada laba kecil. Cek aturan terbaru (lihat juga C11).
- **Kerugian yang sedang berjalan.** Bila data pelanggan terbuka bagi umum atau uang tampak hilang, hentikan dulu kebocorannya.
- **Perlakuan terhadap orang.** Keluhan serius dari karyawan tidak diurutkan menurut rupiah.

Perlakukan hal-hal ini sebagai syarat: semua rencana harus memenuhinya, baru sisanya diprioritaskan.

### Mendesak dan penting

Prioritas analisis juga sering dirampas oleh yang mendesak. Pelanggan menagih pesanan, pemasok menelepon, klien minta revisi. Semua itu perlu ditangani, tetapi menangani bukan menganalisis. Pisahkan keduanya di jadwal. Misalnya, keluhan hari ini diselesaikan oleh Wati, sementara satu blok dua jam di hari Sabtu dikunci untuk mencari mengapa keluhan itu terus datang. Tanpa blok yang dilindungi, analisis selalu kalah dari pemadaman kebakaran, dan kebakaran yang sama muncul lagi bulan depan. Kebiasaan menjaga waktu untuk hal penting yang belum mendesak banyak dibahas dalam literatur manajemen diri; yang perlu kamu ambil di sini hanya disiplinnya.

## 4.9 Rencana Analisis Satu Halaman

Prioritas yang hanya ada di kepala akan bergeser tanpa disadari. Tulis menjadi **rencana analisis**: daftar pekerjaan yang dipilih, lengkap dengan bentuk hasil yang diharapkan.

| Dugaan | Analisis | Data | Bentuk hasil | Pemilik | Jam | Tenggat |
| --- | --- | --- | --- | --- | --- | --- |
| H3 janji tanpa cek jadwal | Telusuri pesanan terlambat, tandai apakah jadwal dilihat | Riwayat pesan, nota | Tabel: kasus, dicek atau tidak | Dina | 3 | Minggu 2 |
| H1 bahan telat | Bandingkan tanggal bahan datang dengan jadwal mulai cetak | Nota pemasok | Jumlah kasus bahan datang setelah jadwal | Dina | 2 | Minggu 2 |
| H2 cetakan kurang | Hitung lubang cetak terpakai per minggu | Buku pesanan, lembar catat | Grafik batang per minggu dengan garis kapasitas | Dina (dibantu Bu Tini) | 3 | Minggu 3 |
| Data dasar | Salin pesanan tiga bulan | Buku pesanan | Satu baris per pesanan | Wati | 2 | Minggu 1 |

Total sepuluh jam. Bandingkan dengan 52 jam untuk seluruh pohon.

Jumlah jam harus diperiksa terhadap jam yang benar-benar tersedia. Kalau Dina punya empat jam per minggu selama tiga minggu, ia punya dua belas jam, dan rencana sepuluh jam menyisakan cadangan dua jam untuk hal tak terduga. Rencana yang mengisi seluruh waktu tanpa cadangan hampir pasti meleset.

### Gambar bentuk hasil sebelum bekerja

Kolom "bentuk hasil" adalah yang paling berguna dan paling sering dilewati. Sebelum ada data, gambar tabel atau grafik yang ingin kamu lihat, dengan judul, kolom, dan baris kosong. Untuk H2: sumbu mendatar minggu 1 sampai 12, batang lubang cetak yang dibutuhkan, garis lubang cetak yang tersedia.

Latihan ini langsung mengungkap tiga masalah. Data apa persisnya yang dibutuhkan (jumlah batang per pesanan dan tanggal jadwalnya). Definisi apa yang belum jelas (apa arti "kapasitas": satu kali cetak per hari atau dua). Dan apakah hasilnya akan menjawab sesuatu (kalau batang tidak pernah melewati garis, H2 gugur; kalau melewati pada minggu yang sama dengan keterlambatan, H2 didukung).

Lalu ajukan pertanyaan **"lalu kenapa?"** pada tabel kosong itu. Untuk setiap kemungkinan isinya, apa yang akan dilakukan? Tabel yang menarik tetapi tidak mengarah ke tindakan apa pun dicoret sebelum ada satu jam pun terbuang.

### Satu pemilik per baris

Setiap baris punya satu pemilik, walau dibantu orang lain. Bila tertulis "Dina dan Wati", sering masing-masing mengira yang lain sedang mengerjakan. Pemilik bertugas melaporkan status pada tanggal yang disepakati, termasuk bila jawabannya "datanya tidak ada".

### Latihan terbimbing: rencana dalam satu jam

Kalau kamu belum pernah menyusun rencana seperti ini, pakai satu jam dengan pembagian berikut.

1. **Sepuluh menit.** Tulis ulang pertanyaan dan tanggal keputusannya di bagian atas kertas. Di bawahnya tulis jam yang tersedia sampai tanggal itu, setelah dikurangi cadangan seperlima.
2. **Lima menit.** Keluarkan dari antrean semua hal yang menyangkut keselamatan atau kewajiban, dan tentukan siapa yang menanganinya.
3. **Lima belas menit.** Beri skor pada dugaan, lalu lakukan uji goyah pada dua nilai yang paling meragukan.
4. **Dua puluh menit.** Untuk dua atau tiga dugaan teratas, gambar tabel kosong dan isi baris rencana analisisnya.
5. **Sepuluh menit.** Jumlahkan jamnya. Bila melebihi yang tersedia, jangan mengecilkan perkiraan jam agar muat. Buang satu analisis, persempit periodenya, atau minta bantuan.

Godaan terbesar ada di langkah kelima. Menulis "1 jam" untuk pekerjaan yang biasanya tiga jam membuat rencana tampak rapi dan pasti gagal. Catat jam yang sebenarnya terpakai di samping perkiraan. Setelah beberapa kali, kamu akan tahu seberapa jauh perkiraanmu biasanya meleset, dan bisa mengalikannya sejak awal.

## 4.10 Memangkas Cabang secara Terbuka

Cabang yang tidak dikerjakan jangan dihapus dari pohon. Pindahkan ke **daftar parkir**, yaitu catatan cabang yang sengaja ditunda beserta alasan dan pemicunya.

| Cabang | Alasan ditunda | Pemicu untuk membuka lagi |
| --- | --- | --- |
| Alat rusak | Tidak ada kejadian yang diingat tiga bulan ini | Lembar catat menunjukkan cetak berhenti karena alat |
| Kurir terlambat menjemput | Dampak kecil, ukuran janji dihitung sampai keluar bengkel | Definisi terlambat diubah menjadi tanggal diterima pelanggan |
| Tenaga kurang | Absen jarang disebut dan skornya rendah | Keterlambatan menumpuk pada minggu dengan absen |

Daftar ini punya tiga kegunaan. Ketika seseorang bertanya, "Sudah dicek kurirnya?", kamu bisa menjawab bahwa itu dipertimbangkan dan mengapa ditunda. Ketika dugaan utama gugur, kamu punya antrean berikutnya. Dan pengusul cabang yang ditunda merasa didengar, sehingga lebih bersedia membantu.

Menyampaikan pemangkasan perlu cara yang baik. "Itu tidak penting" menutup percakapan. "Kita cek tiga ini dulu karena paling menentukan; soal kurir saya catat, dan kita buka lagi kalau tanggal terima ikut dihitung" menunjukkan alasan dan memberi jalan kembali.

## 4.11 Meninjau Ulang Prioritas

Prioritas dibuat dengan informasi hari pertama, yang paling sedikit. Ia harus diperbarui.

Sediakan lima belas menit setiap minggu untuk empat pertanyaan:

1. Temuan apa yang mengubah peluang atau dampak sebuah dugaan?
2. Adakah penjelasan baru yang belum ada di pohon?
3. Adakah pekerjaan yang masih berjalan walau jawabannya sudah cukup?
4. Apakah tenggat keputusan atau jam yang tersedia berubah?

Contoh: di minggu kedua, Dina menemukan bahwa hanya sebagian kecil keterlambatan berhubungan dengan bahan. Ia menghentikan analisis pemasok lebih awal, memindahkan sisa jamnya ke pengulangan warna yang baru muncul dari wawancara, dan menulis alasannya. Menghentikan pekerjaan yang sudah separuh jalan terasa sayang, tetapi jam yang sudah terpakai tidak kembali dengan menambah jam lagi. Jebakan ini disebut biaya hangus, dan dibahas bersama bias lain di bab 8.

Waspadai juga kebalikannya: mengganti prioritas setiap kali ada cerita baru. Perubahan harus dipicu temuan yang mengubah penilaian dampak, peluang, atau biaya. Cerita yang menarik tetapi belum mengubah ketiganya masuk daftar parkir.

## 4.12 Mendelegasikan dan Menjaga Etika

### Mendelegasikan dengan prioritas yang ikut serta

Orang yang menerima tugas analisis perlu tahu bukan hanya apa yang dikerjakan, tetapi juga mengapa dan sampai sejauh mana. Permintaan yang baik memuat:

- Keputusan yang didukung.
- Bentuk hasil yang diminta, misalnya tabel kosong yang sudah digambar.
- Batas jam dan tingkat ketelitian ("angka bulat cukup").
- Aturan berhenti ("kalau lima nota pertama tidak memuat tanggal terima, berhenti dan kabari saya").
- Hal yang tidak perlu dikerjakan.

Butir terakhir menghemat paling banyak. Tanpanya, orang yang rajin akan menambah rincian per warna, per bulan, dan per pelanggan yang tidak ada yang meminta.

Alat AI juga bisa membantu menyusun daftar cabang, mengusulkan tabel kosong, atau mengurutkan data yang kamu berikan. Penilaian dampak dan peluang tetap milikmu, karena alat itu tidak mengetahui keadaan bengkelmu kecuali yang kamu tuliskan, dan bisa mengisi celah dengan tebakan yang terdengar yakin. Jangan menempelkan data pelanggan atau takaran rahasia ke layanan pihak ketiga tanpa persetujuan pemiliknya.

### Etika memilih

Memilih apa yang diperiksa juga berarti memilih apa yang mungkin tidak pernah diketahui. Beberapa batas:

- Jangan memangkas cabang hanya karena hasilnya bisa tidak enak bagi orang yang berkuasa, termasuk dirimu sendiri. "Cara saya berjanji ke pelanggan" adalah cabang yang sah.
- Jangan menyusun skor supaya analisis menunjuk ke keputusan yang sudah diambil. Bila keputusannya sudah bulat, katakan begitu, daripada menghias pilihan dengan angka.
- Sampaikan apa yang tidak diperiksa ketika melaporkan hasil. Pembaca perlu tahu batas jawabanmu.
- Perhatikan kelompok kecil yang hilang dalam total. Pelanggan kecil, pengguna dengan kebutuhan khusus, atau satu karyawan bisa menanggung akibat besar walau porsinya kecil di tabel.

## 4.13 Studi Kasus

### Kasus 1: Pelita Jaya dan keinginan membeli cetakan

Setelah pesanan hotel dua kali terlambat, Pak Hasan ingin membeli satu set cetakan baru seharga Rp10 juta (angka ilustrasi). Ia meminta Dina "mencari harga cetakan yang paling bagus".

Dina menyusun pohonnya lebih dulu dan melihat bahwa membandingkan penjual cetakan hanya berguna bila kapasitas memang penyebabnya. Ia mengusulkan urutan lain: dua jam menghitung lubang cetak yang dibutuhkan per minggu dari buku pesanan, sebelum menghubungi penjual mana pun.

Hasil kasarnya: dari dua belas minggu, kebutuhan melewati kemampuan cetak hanya pada dua minggu, keduanya minggu dengan pesanan hotel. Ini belum menutup H2, karena dua minggu itu justru yang paling menyakitkan. Tetapi pertanyaannya menyempit dari "cetakan mana yang dibeli" menjadi "apa yang terjadi pada minggu pesanan besar, dan apakah pesanan itu bisa dimulai lebih awal". Pertanyaan baru itu bisa dijawab dengan melihat kapan pesanan hotel biasanya masuk, pekerjaan satu jam.

Pelajaran: urutan analisis mencegah waktu terpakai untuk rincian sebuah solusi sebelum masalahnya dipastikan. Pak Hasan tidak diberi tahu bahwa idenya salah. Ia diberi tahu apa yang perlu benar agar idenya tepat.

### Kasus 2: Studio Kanvas dan daftar 30 permintaan fitur

Studio Kanvas mengumpulkan tiga puluh permintaan fitur untuk produknya. Raka ingin mengerjakan yang diminta pelanggan terbesar. Bayu ingin mengerjakan yang paling menarik secara teknis. Sinta membawa hitungan: berapa pelanggan meminta masing-masing, dan berapa hari mengerjakannya.

Menurut jumlah peminta, ekspor ke spreadsheet berada di atas. Menurut pendapatan peminta, integrasi khusus yang diminta satu klien besar berada di atas. Ketiganya sepakat lebih dulu bahwa ukuran utama bulan ini adalah mengurangi pelanggan yang berhenti, karena itulah masalah yang dirumuskan. Mereka lalu memeriksa alasan yang dicatat saat pelanggan berhenti. Datanya sedikit: tujuh pelanggan, empat di antaranya menyebut kesulitan mengimpor data awal.

Impor data tidak berada di puncak daftar permintaan, sebab orang yang gagal di langkah awal jarang sempat meminta fitur. Tim memilih memperbaiki impor, menunda integrasi khusus sambil memberi tahu klien besar secara terus terang, dan membatasi pekerjaan itu dua minggu sebelum menilai lagi. Angka tujuh terlalu kecil untuk kepastian, tetapi arahnya cukup untuk keputusan berbiaya dua minggu.

Pelajaran: daftar yang diurutkan hanya sebaik ukurannya, dan data yang tersedia bisa tidak memuat suara orang yang sudah pergi.

### Kasus 3: Pareto yang benar tetapi berbahaya

Seorang pekerja di bengkel lilin lain (contoh fiktif) mencatat gangguan kerja selama sebulan: cetakan macet 22 kali, sumbu bergeser 18 kali, label habis 9 kali, dan bau hangus dari sambungan listrik dekat panci 2 kali. Pemiliknya menyusun Pareto menurut jumlah, menangani dua teratas, dan menunda sisanya.

Hitungannya benar: dua kategori teratas mencakup 40 dari 51 kejadian, atau 78 persen. Tetapi bau hangus di dekat bahan yang mudah terbakar tidak boleh ikut antrean. Kejadian yang jarang dengan akibat berat harus dikeluarkan dari tabel dan ditangani segera oleh orang yang kompeten. Setelah itu barulah Pareto berguna untuk sisanya.

Pelajaran: sebelum mengurutkan, saring dulu hal yang tidak boleh diurutkan.

## 4.14 Kesalahan Umum

- **Menganalisis semuanya.** Tampak teliti, hasilnya terlambat dan dangkal di semua cabang.
- **Memulai dari yang mudah.** Data yang rapi dikerjakan dulu walau tidak menyentuh keputusan.
- **Memperlakukan 80/20 sebagai hukum.** Memaksa angka agar cocok, atau membuang sisanya tanpa dilihat.
- **Salah ukuran.** Mengurutkan menurut jumlah ketika yang dipersoalkan uang atau jam.
- **Membaca skor sebagai pengukuran.** Selisih tiga angka diperlakukan seakan pasti.
- **Mengisi skor sesuai keinginan.** Nilai digeser sampai dugaan favorit menang.
- **Menyempurnakan satu cabang sebelum menyentuh yang lain.**
- **Tidak menulis bentuk hasil.** Data terkumpul, lalu baru dipikirkan akan diapakan.
- **Menghapus cabang tanpa catatan.** Pertanyaan yang sama dibahas berulang kali.
- **Mempertahankan rencana lama** walau temuan sudah mengubah gambaran.
- **Mengantrekan urusan keselamatan.**

## Rangkuman

Issue tree yang lengkap tidak perlu diperiksa seluruhnya. Prioritas ditentukan oleh pengaruh pada keputusan, peluang benar, dan biaya memeriksa. Prinsip 80/20 mengajakmu mencari konsentrasi akibat pada sedikit sebab, tetapi angkanya bukan hukum, dan hasilnya bergantung pada ukuran yang dipilih.

Kepekaan menunjukkan variabel mana yang menggerakkan hasil, asal dibarengi pertanyaan seberapa jauh variabel itu realistis digerakkan. Matriks dampak dan upaya serta skor tiga faktor membantu ketika angka belum ada, dengan uji goyah agar kamu tidak terlalu percaya pada skor. Syarat yang rapuh dan murah diperiksa lebih dulu.

Rencana analisis satu halaman memuat bentuk hasil, pemilik, jam, dan tenggat. Cabang yang ditunda masuk daftar parkir dengan alasan dan pemicu. Keselamatan dan kewajiban berada di luar antrean. Prioritas ditinjau setiap minggu dan berubah karena temuan, bukan karena suasana.

## Glosarium

- **Prinsip 80/20**: kecenderungan sebagian besar akibat berasal dari sebagian kecil sebab; perbandingannya bervariasi.
- **Konsentrasi**: tingkat terkumpulnya akibat pada sedikit kategori.
- **Persen kumulatif**: jumlah berjalan dibagi total.
- **Analisis kepekaan**: mengubah satu variabel untuk melihat perubahan hasil.
- **Matriks dampak dan upaya**: pembagian pekerjaan menurut pengaruh dan biaya memeriksa.
- **Uji goyah**: mengubah nilai yang diragukan untuk melihat apakah urutan prioritas bertahan.
- **Jam yang diharapkan**: rata-rata jam terpakai dengan memperhitungkan peluang berhenti lebih awal.
- **Timebox**: batas waktu yang ditetapkan sebelum pekerjaan dimulai.
- **Rencana analisis**: daftar pekerjaan terpilih beserta data, bentuk hasil, pemilik, dan tenggat.
- **Daftar parkir**: cabang yang sengaja ditunda, dengan alasan dan pemicu membukanya lagi.

## Soal Latihan

### A. Konsep

1. Mengapa analisis yang lengkap terhadap seluruh cabang bisa menghasilkan keputusan yang lebih buruk daripada analisis yang terpilih?
2. Temanmu berkata, "Menurut aturan 80/20, 20 persen pelangganku pasti menghasilkan 80 persen laba." Tanggapi.
3. Beri contoh dari usahamu ketika urutan menurut jumlah berbeda dari urutan menurut uang atau jam.
4. Apa kegunaan menggambar tabel atau grafik kosong sebelum mengumpulkan data?
5. Mengapa sebuah dugaan dengan skor rendah tetap perlu dicatat di daftar parkir?

### B. Hitungan dan Penerapan

6. Dalam sebulan tercatat 80 keluhan: retak 34, warna 27, sumbu 9, label 5, kemasan 3, lain-lain 2. Susun tabel persen dan persen kumulatif. Berapa kategori teratas yang dibutuhkan untuk melewati 80 persen?
7. Kerugian per keluhan (Rp): retak 4.000, warna 9.000, sumbu 12.000, label 1.000, kemasan 6.000, lain-lain 3.000. Susun ulang soal 6 menurut kerugian. Apa yang berubah pada prioritas?
8. Sebuah usaha menjual 2.000 unit per bulan dengan harga Rp30.000, biaya variabel Rp18.000 per unit, dan biaya tetap Rp15.000.000. Hitung laba, lalu tambahan laba dari perbaikan 5 persen pada harga, biaya variabel, jumlah terjual, dan biaya tetap, satu per satu. Mana yang akan kamu selidiki lebih dulu, dan informasi apa yang bisa mengubah pilihanmu?
9. Empat dugaan dinilai (dampak, peluang, kemudahan): A (5, 2, 2), B (3, 4, 5), C (4, 4, 3), D (2, 5, 5). Hitung skor perkalian dan skor penjumlahan. Bandingkan urutannya dan jelaskan apa yang akan kamu lakukan.
10. Sebuah dugaan butuh tiga syarat. X: 2 jam, peluang gagal 0,20. Y: 8 jam, peluang gagal 0,60. Z: 1 jam, peluang gagal 0,05. Tentukan urutan menurut peluang gagal per jam, lalu hitung jam yang diharapkan untuk urutan itu dan untuk urutan Z, Y, X. Anggap ketiganya tidak saling memengaruhi.

### C. Kasus

11. Ayahmu ingin kamu memeriksa semua hal yang mungkin membuat laba turun, "biar tidak ada yang terlewat", sementara keputusan harga harus diambil dalam tiga minggu dan waktumu empat jam per minggu. Susun prioritas, rencana analisis, daftar parkir, dan cara menjelaskannya kepada ayahmu.
12. Studio Kanvas melihat pendapatan turun. Raka ingin menganalisis semua kanal pemasaran, Bayu ingin membangun dasbor lengkap, Sinta melaporkan bahwa satu klien menyumbang sebagian besar pendapatan dan baru saja mengurangi pesanan. Sementara itu, Bayu juga menemukan bahwa data pelanggan di produk bisa diakses tanpa masuk akun. Apa yang dikerjakan, dalam urutan apa, dan mengapa?

## Tugas Lapangan: Prioritas dan Rencana Analisis

Waktu sekitar tiga setengah jam.

1. Ambil issue tree dan dugaan dari bab 2 dan 3. Catat berapa jam yang dibutuhkan bila semua cabang diperiksa dan berapa jam yang benar-benar tersedia.
2. Saring hal yang menyangkut keselamatan, kewajiban, atau kerugian yang sedang berjalan. Tentukan tindakan segeranya.
3. Cari satu data yang bisa dijumlahkan (keluhan, penjualan, jam) dan buat tabel konsentrasinya menurut dua ukuran.
4. Beri skor tiga faktor untuk minimal lima dugaan. Minta satu orang lain menilai secara terpisah, lalu bahas selisih terbesar.
5. Lakukan uji goyah pada nilai yang paling kamu ragukan.
6. Tulis rencana analisis satu halaman untuk dua atau tiga dugaan teratas, dan gambar tabel atau grafik kosong untuk masing-masing.
7. Isi daftar parkir dengan alasan dan pemicu.

Simpan hasilnya. Rencana ini menjadi masukan untuk rencana data di bab 5.

## Bacaan Lanjutan

- Charles Conn dan Robert McLean, *Bulletproof Problem Solving*. Memuat cara memangkas pohon masalah dan menyusun rencana kerja.
- Ethan M. Rasiel, *The McKinsey Way*. Ringkas, membahas kebiasaan memusatkan kerja pada penggerak utama.
- Richard Koch, *The 80/20 Principle*. Pembahasan populer tentang konsentrasi; baca dengan sikap kritis terhadap klaim yang terlalu luas.
- Eliyahu M. Goldratt dan Jeff Cox, *The Goal*. Novel bisnis tentang mencari kendala yang menentukan hasil seluruh sistem.
- Stephen R. Covey, *The 7 Habits of Highly Effective People*. Bagian tentang membedakan yang penting dari yang mendesak.
