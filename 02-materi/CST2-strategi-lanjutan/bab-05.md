# Bab 5. Skenario Lanjutan: Dari Cerita ke Keputusan yang Tahan Uji

> CST2 Analisis Strategi Lanjutan, bab 5. C10 bab 9 sudah mengajarkan dasar: beda risiko dan ketidakpastian, matriks dua sumbu, tabel hasil, nilai harapan, maximin, minimax regret, dan tanda peringatan dini. C03 bab 6 mengajarkan skenario pada arus kas. Bab ini tidak mengulangnya. Di sini kamu belajar membongkar asumsi yang menopang rencana, menyusun skenario dari lebih dari dua faktor, menghubungkan cerita dengan angka penggerak, mencari titik patah, menilai seberapa bisa dipercaya sebuah tanda, dan merancang jalur yang bisa dibelokkan. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menemukan asumsi penopang sebuah rencana dan menentukan mana yang paling rapuh.
2. Menyusun skenario dari beberapa faktor dengan memeriksa konsistensi, bukan hanya silang dua sumbu.
3. Menerjemahkan cerita skenario menjadi angka penggerak dan menghitung hasil tiap pilihan.
4. Menilai pilihan dengan kriteria tambahan: Hurwicz, ambang cukup, dan sapuan bobot peluang.
5. Mencari nilai penggerak yang membuat pilihanmu berbalik.
6. Menghitung seberapa jauh sebuah tanda peringatan boleh mengubah keyakinanmu.
7. Merancang jalur adaptif dengan pemicu, waktu tunggu, dan pemilik keputusan.

## Cara Belajar Bab Ini

Sediakan sembilan sampai sepuluh jam: empat jam membaca dan menghitung ulang contoh di spreadsheet, dua jam soal latihan, sisanya tugas lapangan. Buka lagi catatan tugas lapangan C10 bab 9 kalau kamu sudah mengerjakannya, karena bab ini paling berguna untuk memperbaiki skenario yang sudah ada.

Ada satu sikap yang perlu kamu pegang. Skenario bukan alat untuk terlihat teliti. Ia alat untuk menemukan, sebelum uang keluar, keadaan apa yang akan membuat rencanamu keliru. Kalau di akhir latihan tidak ada keputusan, tanda, atau tindakan yang berubah, hasilnya belum selesai.

## 5.1 Mengapa Matriks Dua Sumbu Sering Tidak Cukup

Matriks dua sumbu populer karena mudah dijelaskan dan memaksa empat dunia yang berbeda. Kelemahannya muncul saat kamu memakainya untuk keputusan sungguhan.

Pertama, dunia nyata punya lebih dari dua ketidakpastian penting. Untuk Pelita Jaya, pasokan parafin, permintaan lilin hias, pesaing baru, dan ketersediaan Pak Joko sebagai satu-satunya yang menakar warna sama-sama bisa mengubah keputusan. Memilih dua berarti membuang dua.

Kedua, pemilihan sumbu sering mengikuti apa yang paling sering dibicarakan, bukan apa yang paling bisa merusak rencana.

Ketiga, cerita yang menarik bisa tidak terhubung ke angka. Tim tertawa membaca nama "Badai Ganda", lalu tetap membuat anggaran seperti biasa.

Keempat, skenario sering diperlakukan sebagai pajangan. Tanpa tanda yang dipantau dan keputusan yang dikaitkan padanya, empat cerita itu tidak pernah dipakai lagi.

Bab ini menangani keempat masalah tersebut dengan urutan kerja berikut.

1. Tulis rencana yang akan diuji dan asumsi di bawahnya (5.2).
2. Kenali penggerak dan hubungannya (5.3).
3. Bangun skenario dari beberapa faktor dengan pemeriksaan konsistensi (5.4).
4. Beri angka pada tiap skenario dan hitung tiap pilihan (5.5).
5. Nilai, lalu cari titik patah (5.6 dan 5.7).
6. Tetapkan tanda dan jalur adaptif (5.8 dan 5.9).

Untuk keputusan kecil yang mudah dibatalkan, kamu tidak perlu menjalankan seluruh urutan. Pakai seluruhnya untuk keputusan yang mengunci uang, waktu, atau hubungan selama berbulan-bulan.

## 5.2 Mulai dari Asumsi yang Menopang Rencana

Peneliti di RAND Corporation, James Dewar dan rekan-rekannya, mengembangkan cara yang disebut **assumption-based planning** (perencanaan berbasis asumsi). Gagasannya sederhana: daripada mulai dari "apa yang bisa terjadi di dunia", mulailah dari rencana yang sudah ada, lalu tanyakan apa yang harus benar agar rencana itu berhasil.

### Menulis asumsi

Ambil rencana fiktif Pak Hasan: "Tahun depan kita tambah satu set cetakan supaya bisa memenuhi pesanan acara." Di bawah kalimat itu tersembunyi banyak keyakinan.

| No | Asumsi | Kalau salah, akibatnya |
|---|---|---|
| 1 | Pesanan acara terus bertambah | Cetakan menganggur, cicilan tetap jalan |
| 2 | Parafin bisa diperoleh sesuai kebutuhan | Cetakan tambahan tidak bisa diisi |
| 3 | Selisih harga jual dan biaya variabel tetap cukup lebar | Volume naik tetapi laba tidak |
| 4 | Pak Joko tersedia menakar dan mencampur | Mutu warna turun, pesanan ditolak |
| 5 | Bu Tini sanggup mengatur cetak dengan alat lebih banyak | Barang cacat naik |
| 6 | Pembeli membayar tepat waktu | Kas tidak cukup untuk bahan berikutnya |
| 7 | Ada ruang untuk pendinginan dan penyimpanan | Lilin rusak sebelum dikirim |

Cara mencari asumsi: baca rencana kalimat demi kalimat dan tanyakan "agar ini terjadi, apa yang kuanggap pasti?" Perhatikan juga hal yang tidak disebut sama sekali. Ruang pendinginan di nomor 7 mudah terlewat karena sampai hari ini tidak pernah menjadi masalah.

### Penopang dan rapuh

Tidak semua asumsi sama pentingnya. Nilai dua hal.

- **Penopang** (load-bearing): kalau asumsi ini salah, apakah rencana harus diubah besar-besaran?
- **Rapuh** (vulnerable): apakah ada kejadian yang masuk akal dalam horizon rencana yang bisa membuatnya salah?

Asumsi yang penopang sekaligus rapuh adalah tempat kerja skenario yang sebenarnya.

| Asumsi | Penopang | Rapuh | Perlakuan |
|---|---|---|---|
| 1 Pesanan acara bertambah | Ya | Ya | Masuk skenario |
| 2 Parafin tersedia | Ya | Ya | Masuk skenario |
| 3 Selisih harga cukup | Ya | Ya | Masuk skenario, diuji titik patahnya |
| 4 Pak Joko tersedia | Ya | Ya | Kejutan, dan dikurangi sekarang dengan kartu resep |
| 5 Bu Tini sanggup | Sedang | Rendah | Uji satu minggu dengan beban lebih |
| 6 Bayar tepat waktu | Ya | Sedang | Aturan kredit (FIN2 bab 3) |
| 7 Ruang cukup | Sedang | Rendah | Ukur sekarang, bukan diramal |

Perhatikan kolom terakhir. Tidak semua ketidakpastian harus masuk cerita. Asumsi 7 bisa diselesaikan dengan meteran dalam satu jam. Kalau sesuatu bisa diketahui dengan murah, cari tahu, jangan diramal.

### Tiga jenis tindakan terhadap asumsi

Untuk tiap asumsi penopang dan rapuh, ada tiga jenis tindakan.

- **Membentuk** (shaping): berbuat sesuatu agar asumsi tetap benar. Contoh: kontrak pembelian bahan dengan pemasok, atau melatih orang kedua untuk menakar.
- **Melindungi** (hedging): menyiapkan diri bila asumsi ternyata salah. Contoh: pemasok cadangan yang sudah diuji, atau cetakan yang bisa dipakai untuk produk lain.
- **Mengamati** (signpost): menetapkan tanda bahwa asumsi mulai goyah, dibahas di 5.8.

Banyak tim hanya mengamati. Padahal tindakan membentuk sering paling murah: menulis takaran Pak Joko di kartu resep lebih murah daripada kehilangan pesanan selama ia sakit.

## 5.3 Memetakan Penggerak

Setelah asumsi jelas, cari **penggerak** (driver), yaitu faktor luar yang mengubah nilai asumsi. Permintaan lilin acara digerakkan oleh jumlah acara, daya beli, selera dekorasi, dan pilihan pengganti seperti lampu hias.

Gambar rantai sebab-akibat pendek, jangan peta raksasa.

```
harga minyak dunia dan pasokan impor -> harga parafin -> biaya variabel -> selisih per lusin
jumlah acara dan daya beli           -> pesanan hias  -> volume terjual
pesaing baru masuk                   -> tekanan harga -> harga jual
```

Contoh di atas penyederhanaan. Apakah harga parafin di tempatmu mengikuti harga minyak, seberapa cepat, dan lewat pemasok mana, perlu kamu cek pada nota pembelian dan pemasokmu sendiri.

### Penggerak yang bergerak bersama

Kesalahan yang sering terjadi adalah menganggap semua penggerak bergerak sendiri-sendiri. Kalau ekonomi lesu, permintaan turun dan sebagian pesaing menjual murah untuk menghabiskan stok. Dua hal itu cenderung datang bersama. Sebaliknya, pasokan parafin yang terputus mengurangi kemungkinan pendatang baru, karena orang enggan membuka usaha yang bahannya sulit.

Catat hubungan semacam ini sebelum menyusun skenario. Hubungan tersebut menentukan kombinasi mana yang masuk akal.

### Membedakan tren, siklus, dan kejutan

- **Tren** bergerak ke satu arah cukup lama, misalnya kebiasaan memesan lewat pesan singkat. Masukkan ke semua skenario.
- **Siklus** naik turun berulang, misalnya musim acara. Jangan disangka perubahan struktural (bab 1 membahas pergeseran industri).
- **Kejutan** jarang dan sulit diperkirakan waktunya, misalnya kebakaran atau sakitnya orang kunci. Uji terpisah di atas skenario mana pun.

## 5.4 Lebih dari Dua Faktor: Analisis Morfologi

Ketika ada tiga, empat, atau lima faktor penting, pakai **analisis morfologi** (morphological analysis), cara yang dikaitkan dengan astronom Fritz Zwicky dan kemudian banyak dipakai perencana skenario. Kamu menulis tiap faktor beserta beberapa keadaan yang mungkin, lalu merangkai kombinasinya.

### Menyusun kotak faktor

| Faktor | Keadaan 1 | Keadaan 2 | Keadaan 3 |
|---|---|---|---|
| Parafin | Stabil | Mahal | Terputus berulang |
| Permintaan hias | Tumbuh | Datar | Turun |
| Pesaing baru | Sedikit | Banyak | |
| Penakar kunci | Tersedia | Tidak tersedia 3 bulan | |

Jumlah kombinasi adalah hasil kali jumlah keadaan tiap faktor.

```
Kombinasi = 3 x 3 x 2 x 2 = 36
```

Tiga puluh enam cerita terlalu banyak. Langkah berikutnya menyaring.

### Memeriksa konsistensi

Tandai pasangan keadaan yang tidak masuk akal muncul bersamaan. Untuk contoh ini, kita anggap dua pasangan tidak konsisten:

- Parafin terputus berulang bersama banyak pesaing baru.
- Permintaan turun bersama banyak pesaing baru.

Hitung berapa kombinasi yang dibuang.

```
Terputus dan banyak pesaing : 3 permintaan x 2 penakar = 6
Turun dan banyak pesaing    : 3 parafin x 2 penakar    = 6
Terhitung dua kali          : terputus, turun, banyak  = 2
Dibuang                     : 6 + 6 - 2 = 10
Tersisa                     : 36 - 10 = 26
```

Penilaian "tidak konsisten" adalah pendapat. Tulis alasannya agar bisa dibantah. Kalau seseorang berkata "pesaing bisa saja banyak saat permintaan turun karena pekerja yang kehilangan pekerjaan membuka usaha lilin", itu argumen yang layak. Lebih baik menerima kombinasi itu daripada membuang sesuatu yang mungkin.

### Memilih yang berbeda

Dari 26 kombinasi, pilih tiga sampai lima yang paling berbeda dan paling menguji rencana. Cara praktis:

1. Pilih satu kombinasi yang paling disukai rencana sekarang. Ia berguna sebagai pembanding.
2. Pilih kombinasi yang paling menyerang asumsi penopang pertama, lalu asumsi penopang kedua.
3. Periksa bahwa tiap keadaan penting muncul setidaknya sekali.
4. Hitung berapa faktor yang berbeda antar dua skenario terpilih. Bila dua skenario hanya berbeda di satu faktor, pertimbangkan mengganti salah satunya.

Contoh pilihan fiktif:

| Skenario | Parafin | Permintaan | Pesaing | Penakar |
|---|---|---|---|---|
| S1 Ramai Lancar | Stabil | Tumbuh | Sedikit | Tersedia |
| S2 Rebutan Parafin | Mahal | Datar | Sedikit | Tersedia |
| S3 Pasar Sepi | Stabil | Turun | Sedikit | Tersedia |
| S4 Cetak Murah | Stabil | Datar | Banyak | Tersedia |

Pilihan ini tidak memenuhi semua saran di atas dengan sempurna. S1 dan S3 hanya berbeda pada permintaan, dan keduanya dipertahankan agar pengaruh permintaan terlihat tersendiri. Parafin yang terputus berulang juga belum muncul, jadi uji secara terpisah dengan pertanyaan berapa lama stok cukup dan dari mana pasokan pengganti datang.

Di keempatnya penakar tersedia. Itu disengaja: ketidaktersediaan Pak Joko diperlakukan sebagai **kejutan** yang ditimpakan ke tiap skenario secara terpisah, dengan pertanyaan "apa yang terjadi pada tiap pilihan bila warna khusus tidak bisa ditakar selama tiga bulan?" Kalau kamu tidak pernah menempelkannya, keputusan yang bergantung pada satu orang akan tampak lebih aman daripada kenyataannya.

### Menulis cerita pendek dari kombinasi

Baris pada tabel belum menjadi skenario. Ubah tiap baris menjadi cerita 100 sampai 150 kata yang menjelaskan urutan kejadiannya. Ada tiga pertanyaan yang membantu: apa yang memulainya, siapa bereaksi dan bagaimana, serta apa yang dirasakan Pelita Jaya lebih dulu.

> **S2 Rebutan Parafin (fiktif).** Pasokan dari pemasok utama mulai tersendat setelah musim acara. Harga per kilogram naik dalam beberapa gelombang, dan pengiriman kadang datang sebagian. Permintaan tidak turun, tetapi juga tidak tumbuh karena pembeli menunggu. Toko besar meminta harga lama dipertahankan. Dina lebih dulu merasakannya lewat nota pembelian, lalu Pak Joko lewat pergantian mutu bahan yang membuat warna perlu disesuaikan, dan Bu Tini lewat jadwal cetak yang sering berubah.

Kalimat terakhir penting. Ia menunjukkan siapa yang akan melihat tanda paling awal, sehingga kamu tahu kepada siapa bertanya. Orang yang bekerja langsung dengan bahan sering mengetahui masalah berminggu-minggu sebelum laporan keuangan menunjukkannya.

## 5.5 Menghubungkan Cerita dengan Angka

Cerita yang baik harus bisa diterjemahkan menjadi nilai penggerak. Buat **lembar penggerak**: untuk tiap skenario, tulis angka tiap penggerak dan satu kalimat alasannya.

### Lembar penggerak Pelita Jaya

Semua angka ilustrasi terpisah. Satuan harga dalam ribu rupiah per lusin, volume dalam lusin per bulan.

| Penggerak | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Permintaan total | 1.200 | 1.000 | 650 | 800 |
| Di antaranya warna khusus | 250 | 200 | 100 | 220 |
| Harga lilin biasa | 60 | 63 | 58 | 54 |
| Biaya variabel lilin biasa | 42 | 50 | 42 | 43 |

Alasan singkat: S2 memberi harga sedikit naik karena sebagian pembeli menerima kenaikan, tetapi biaya naik lebih tinggi. S4 menekan harga karena pesaing menjual murah, sementara warna khusus justru banyak diminta karena pembeli mencari yang tidak disediakan pesaing. Alasan kedua itu dugaan yang harus diuji, bukan fakta.

### Tiga pilihan

- **Z. Pertahankan.** Kapasitas 1.000 lusin per bulan, biaya tetap 12.000 (Rp 12 juta).
- **A. Tambah cetakan.** Kapasitas 1.300 lusin, biaya tetap 15.000 (termasuk cicilan).
- **B. Jual warna khusus.** Kapasitas tetap 1.000, biaya tetap 13.500 (sampel dan pencatatan resep), dan lusin warna khusus dijual 15 lebih mahal dengan biaya variabel 4 lebih tinggi. Tambahan selisihnya 11 per lusin.

Rumus laba bulanan:

```
Volume terjual = terkecil dari (permintaan, kapasitas)
Laba           = volume x (harga - biaya variabel) - biaya tetap + lusin khusus x 11
```

Suku terakhir hanya berlaku untuk pilihan B.

### Menghitung S1

```
Z : terjual 1.000. Laba = 1.000 x 18 - 12.000             = 6.000
A : terjual 1.200. Laba = 1.200 x 18 - 15.000             = 6.600
B : terjual 1.000. Laba = 1.000 x 18 - 13.500 + 250 x 11  = 7.250
```

Hitungan ini menganggap bahwa pada pilihan B pesanan warna khusus didahulukan bila kapasitas penuh. Kalau dalam praktik pelanggan biasa yang lama akan pergi karena tidak dilayani, angkanya perlu dikoreksi.

### Tabel hasil lengkap

Dalam juta rupiah per bulan:

| Pilihan | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Z Pertahankan | 6,00 | 1,00 | -1,60 | -3,20 |
| A Tambah cetakan | 6,60 | -2,00 | -4,60 | -6,20 |
| B Warna khusus | 7,25 | 1,70 | -2,00 | -2,28 |

Kamu bisa memeriksa satu sel lagi. Untuk A di S2: permintaan 1.000, selisih 13, jadi 1.000 x 13 - 15.000 = -2.000.

Dua temuan langsung terlihat. Pertama, rencana Pak Hasan (A) hanya unggul atas "pertahankan" di S1, itu pun tipis: 0,6 juta. Di tiga dunia lain A tertinggal 3 juta, persis selisih biaya tetapnya, karena kapasitas tambahan tidak terpakai. Kedua, S4 merugikan semua pilihan. Skenario seperti itu meminta tindakan di luar ketiga pilihan, misalnya menurunkan biaya tetap atau mengubah sasaran pelanggan. Kalau satu dunia membuat semua pilihan rugi, artinya daftar pilihanmu belum lengkap.

### Menimpakan kejutan orang kunci

Sekarang tambahkan wild card: Pak Joko tidak bisa menakar selama tiga bulan. Kalau takaran warna khusus hanya ada di kepalanya, pilihan B tidak menjual warna khusus sama sekali, padahal biaya tetap tambahannya sudah jalan. Di S1:

```
B tanpa penakar : 1.000 x 18 - 13.500 = 4.500
Z di S1         : 6.000
```

B yang tadinya unggul 1,25 juta menjadi tertinggal 1,5 juta. Andaikan orang kedua sudah bisa menakar dengan kartu resep tetapi hanya sanggup 175 dari 250 lusin:

```
B dengan penakar cadangan : 4.500 + 175 x 11 = 6.425
```

B kembali unggul. Angka ini menunjukkan nilai kartu resep dalam rupiah, sebuah alasan yang jauh lebih mudah diterima keluarga daripada anjuran umum "dokumentasikan proses". Hitungan ini masih optimis, karena lilin biasa pun mungkin terganggu bila warnanya juga ditakar orang yang sama. Tanyakan hal itu kepada yang mengerjakannya.

## 5.6 Menilai dengan Lebih dari Satu Kriteria

C10 bab 9 memberimu nilai harapan, maximin, dan minimax regret. Tiga alat tambahan berikut membantu ketika ketiganya tidak sepakat atau ketika peluang sulit dipercaya.

### Hurwicz

Kriteria **Hurwicz**, dari ekonom Leonid Hurwicz, memberi bobot pada hasil terbaik dan terburuk. Bobot optimisme ditulis alfa, antara 0 dan 1.

```
Nilai = alfa x hasil terbaik + (1 - alfa) x hasil terburuk
```

Dengan alfa 0,3 (cenderung hati-hati):

```
Z = 0,3 x 6,00 + 0,7 x (-3,20) = -0,44
A = 0,3 x 6,60 + 0,7 x (-6,20) = -2,36
B = 0,3 x 7,25 + 0,7 x (-2,28) =  0,58
```

Alfa tidak bisa dihitung. Ia menyatakan selera. Manfaatnya membuat selera itu terucap: kalau Pak Hasan memakai alfa 0,8 dan Dina 0,2, perbedaan pendapat mereka mungkin bukan soal pasar, melainkan soal seberapa siap menanggung rugi.

### Ambang cukup

Kadang tujuanmu bukan hasil tertinggi, melainkan tidak jatuh di bawah batas. Peraih Nobel Herbert Simon menyebut perilaku mencari hasil yang cukup baik sebagai **satisficing**. Tentukan ambang, misalnya "tidak rugi lebih dari Rp 2,5 juta per bulan", lalu hitung di berapa skenario tiap pilihan memenuhinya.

| Pilihan | Skenario yang memenuhi ambang rugi maksimal 2,5 juta |
|---|---|
| Z | S1, S2, S3 (3 dari 4) |
| A | S1, S2 (2 dari 4) |
| B | S1, S2, S3, S4 (4 dari 4) |

B memenuhi ambang di semua dunia. Ambang harus berasal dari kas dan kewajiban nyata, bukan dipilih setelah melihat hasil agar pilihan favorit lolos.

### Sapuan bobot peluang

Daripada memperdebatkan peluang yang tepat, coba semua bobot. Bagi peluang empat skenario dalam kelipatan 10% sehingga jumlahnya 100%. Ada 286 susunan bobot seperti itu. Untuk tiap susunan, hitung pilihan dengan nilai harapan tertinggi.

| Pilihan | Menang pada susunan bobot |
|---|---|
| B | 271 dari 286 |
| Z | 15 dari 286 |
| A | 0 dari 286 |

Susunan yang dimenangkan Z adalah yang menumpuk bobot sangat besar pada S3, satu-satunya dunia tempat Z sedikit lebih baik daripada B. Jadi debat soal peluang hampir tidak perlu: A tidak pernah menang, dan B menang kecuali kamu sangat yakin pasar akan sepi.

Hati-hati membaca hasil ini. Sapuan bobot hanya menguji ketidakpastian tentang peluang, bukan ketidakpastian tentang isi tabel. Kalau premi warna khusus ternyata 6, bukan 15, seluruh hasil berubah. Karena itu kamu perlu mencari titik patah.

## 5.7 Mencari Titik Patah

Cara berpikir ini dipakai dalam **robust decision making** (pengambilan keputusan tangguh) yang dikembangkan antara lain oleh Robert Lempert dan rekan di RAND. Alih-alih bertanya "skenario mana yang benar", kamu bertanya "dalam kondisi apa pilihanku gagal, dan apakah kondisi itu masuk akal".

### Titik patah pilihan B

B menambah biaya tetap 1.500 (13.500 - 12.000) dan memperoleh 11 per lusin khusus.

```
Lusin khusus impas = 1.500 / 11 = 136,4 lusin per bulan
```

B lebih baik daripada Z hanya bila warna khusus terjual lebih dari sekitar 137 lusin per bulan. Di S3 perkiraannya 100 lusin, sehingga B tertinggal 0,4 juta. Ini angka yang jauh lebih berguna daripada "B bagus di kebanyakan skenario". Sekarang pertanyaannya konkret: apakah kita bisa memperoleh pesanan khusus minimal 137 lusin per bulan? Itu bisa diuji dengan mengirim sampel ke pelanggan acara, tugas yang cocok untuk Wati, dan mencatat pesanan berbayar.

Kalau preminya tidak 11, titik patahnya bergeser.

```
Premi bersih 6  : 1.500 / 6  = 250 lusin
Premi bersih 15 : 1.500 / 15 = 100 lusin
```

### Titik patah pilihan A

Di S1, A menjual 200 lusin lebih banyak daripada Z dan membayar biaya tetap 3.000 lebih besar.

```
200 x (60 - biaya variabel) = 3.000
biaya variabel = 45
```

Jadi bahkan di dunia terbaiknya, A kalah dari Z bila biaya variabel naik dari 42 ke atas 45, yaitu kenaikan sekitar 7%. Pada selisih 18 per lusin, A juga butuh permintaan di atas kira-kira 1.167 lusin.

```
Tambahan volume yang dibutuhkan = 3.000 / 18 = 166,7 lusin
Permintaan minimum              = 1.000 + 166,7 = 1.166,7 lusin
```

A adalah taruhan yang hanya menang dalam jendela sempit: permintaan tinggi dan biaya terkendali sekaligus.

### Tabel dua arah

Untuk dua penggerak sekaligus, buat tabel di spreadsheet: baris permintaan, kolom biaya variabel, isi tiap sel dengan pilihan terbaik. Kamu akan melihat daerah tiap pilihan. Daerah yang luas dan mencakup keadaan yang masuk akal menunjukkan pilihan yang tangguh. Daerah kecil di pojok menunjukkan taruhan.

Contoh tabel dua arah, dengan harga 60, warna khusus 20% dari permintaan untuk pilihan B, dan hasil dalam juta rupiah per bulan:

| Permintaan | Biaya variabel | Z | A | B | Terbaik |
|---|---|---|---|---|---|
| 700 | 40 | 2,00 | -1,00 | 2,04 | B (tipis) |
| 700 | 48 | -3,60 | -6,60 | -3,56 | B (tipis) |
| 900 | 40 | 6,00 | 3,00 | 6,48 | B |
| 900 | 48 | -1,20 | -4,20 | -0,72 | B |
| 1.100 | 44 | 4,00 | 2,60 | 4,92 | B |
| 1.300 | 40 | 8,00 | 11,00 | 9,36 | A |
| 1.300 | 44 | 4,00 | 5,80 | 5,36 | A |
| 1.300 | 48 | 0,00 | 0,60 | 1,36 | B |

Tabel ini memunculkan hal yang tidak terlihat pada empat skenario: A unggul bila permintaan 1.300 dan biaya rendah. Skenario S1 hanya memakai 1.200, sehingga Pak Hasan punya alasan yang sah untuk bertanya, "Bagaimana kalau pesanan lebih ramai lagi?" Jawabannya bukan menolak, melainkan menetapkan bukti yang diperlukan sebelum membeli, yaitu permintaan yang sungguh mendekati 1.300 lusin dan bertahan di luar musim ramai. Perhatikan pula keunggulan "tipis" pada permintaan 700. Selisih 40 ribu per bulan jauh di bawah ketelitian perkiraan, sehingga anggap seri.

## 5.8 Tanda Peringatan yang Tidak Menipu

C10 bab 9 menganjurkan tiap skenario punya tanda, ambang, dan pemilik. Pertanyaan lanjutannya: seberapa banyak sebuah tanda boleh mengubah keyakinanmu?

### Dua angka yang perlu ditanyakan

- **Tingkat deteksi** (hit rate): kalau dunia itu memang datang, seberapa sering tanda muncul?
- **Tingkat alarm palsu** (false alarm rate): kalau dunia itu tidak datang, seberapa sering tanda tetap muncul?

Tanda yang baik punya deteksi tinggi dan alarm palsu rendah.

### Memperbarui keyakinan

Contoh: kamu awalnya menaruh peluang 25% untuk S2 (Rebutan Parafin). Tandanya "waktu tunggu pasokan lebih dari 14 hari". Perkiraanmu: di dunia S2 tanda itu muncul 70% dari waktu, di dunia lain 20% dari waktu. Lalu tanda muncul. Teorema Bayes (dasarnya di C05) memberi:

```
Peluang S2 setelah tanda
= (0,70 x 0,25) / (0,70 x 0,25 + 0,20 x 0,75)
= 0,175 / (0,175 + 0,150)
= 0,538
```

Keyakinan naik dari 25% menjadi sekitar 54%. Naik besar, tetapi masih hampir seimbang. Satu tanda belum cukup untuk memborong stok enam bulan.

Tanda kedua: "pemasok menolak mengunci harga lebih dari dua minggu". Anggap deteksinya 60% dan alarm palsunya 30%. Mulai dari 0,538:

```
(0,60 x 0,538) / (0,60 x 0,538 + 0,30 x 0,462) = 0,70
```

Dua tanda membawa keyakinan ke 70%. Hitungan ini menganggap dua tanda tidak saling bergantung dalam tiap dunia. Kalau sebenarnya keduanya berasal dari sumber yang sama, misalnya satu pemasok yang sedang bermasalah sendiri, tanda kedua hampir tidak menambah informasi. Karena itu carilah tanda dari sumber berbeda, misalnya pemasok kedua atau sesama produsen. Jangan membicarakan kesepakatan harga jual dengan sesama produsen, karena hal itu bisa melanggar hukum persaingan usaha (cek aturan terbaru).

Angka deteksi dan alarm palsu untuk usaha kecil hampir selalu perkiraan. Nilainya bukan pada angka yang tepat, melainkan pada dua kebiasaan: bertanya "seberapa sering tanda ini muncul tanpa sebab serius", dan tidak melompat dari satu kejadian ke kesimpulan pasti.

### Memilih tanda yang baik

| Ciri | Tanda lemah | Tanda lebih baik |
|---|---|---|
| Bisa diamati | "Pasar terasa lesu" | Jumlah pesanan acara per bulan dibanding bulan sama tahun lalu |
| Lebih awal | Laba triwulan turun | Jumlah permintaan penawaran turun |
| Murah dicatat | Survei besar | Catatan nota dan waktu tunggu |
| Tidak mudah palsu | Satu pelanggan batal | Tiga pelanggan menunda dalam sebulan |

## 5.9 Jalur Adaptif: Keputusan yang Disusun Berurutan

Skenario tidak harus berakhir dengan satu pilihan untuk lima tahun. Peneliti pengelolaan air di Belanda, antara lain Marjolijn Haasnoot, mengembangkan **adaptive pathways** (jalur adaptif): tentukan sampai kondisi apa suatu tindakan masih memadai, lalu siapkan tindakan berikutnya sebelum batas itu tercapai. Gagasannya cocok untuk usaha kecil.

### Titik belok

**Titik belok** (tipping point) adalah keadaan ketika tindakan yang sekarang tidak lagi memenuhi tujuanmu. Rumuskan sebagai kondisi, bukan tanggal. "Kalau permintaan melampaui 1.150 lusin selama tiga bulan berturut-turut" lebih berguna daripada "pada tahun kedua".

### Waktu tunggu menentukan pemicu

Kalau menambah cetakan butuh delapan minggu (memesan, membuat, mencoba), pemicu harus muncul setidaknya delapan minggu sebelum kapasitas habis.

```
Kapasitas sekarang       : 1.000 lusin per bulan
Pertumbuhan diamati      : sekitar 40 lusin per bulan (ilustrasi)
Waktu siap tambah cetak  : 2 bulan
Pemicu                   : 1.000 - (2 x 40) = 920 lusin
Beri penyangga 1 bulan   : 1.000 - (3 x 40) = 880 lusin
```

Ketika permintaan mencapai 880 lusin dalam kondisi bahan lancar, keputusan menambah cetakan mulai ditinjau. Pemicu membuka rapat, bukan otomatis membeli. Di rapat, periksa dulu apakah pertumbuhan itu musiman, dan ingat dari 5.7 bahwa A baru mengungguli Z bila permintaan di atas kira-kira 1.167 lusin. Karena itu catat juga pesanan yang ditolak, agar permintaan di atas kapasitas tetap terlihat.

### Peta jalur Pelita Jaya

| Tahap | Tindakan | Berlaku selama | Pemicu pindah | Pemilik |
|---|---|---|---|---|
| Sekarang | Kartu resep, pemasok cadangan, uji warna khusus | Semua dunia | Hasil uji 3 bulan | Dina |
| Jalur 1 | Jalankan warna khusus | Pesanan khusus di atas 137 lusin | Di bawah 137 selama 3 bulan: kembali ke Z | Dina dan Wati |
| Jalur 2 | Tambah cetakan | Parafin lancar, permintaan tinggi | Ditinjau mulai permintaan 880; beli bila prospeknya melampaui sekitar 1.167 dan selisih cukup | Pak Hasan |
| Jalur 3 | Mode hemat | Permintaan turun atau harga ditekan | Laba negatif 2 bulan berturut | Pak Hasan |

"Mode hemat" harus sudah diisi sekarang: biaya apa yang ditunda, apa yang dibicarakan dengan pemasok, dan bagaimana karyawan diberi tahu dengan jujur. Keputusan yang menyangkut orang, seperti jam kerja atau upah, punya sisi hukum yang perlu dicek aturan terbarunya.

### Mundur dari masa depan yang diinginkan

Pendekatan **backcasting** membalik arah: gambarkan keadaan yang ingin kamu capai, lalu tanyakan langkah apa yang harus terjadi tepat sebelumnya, terus mundur sampai hari ini. Contoh: "Dalam tiga tahun, Pelita Jaya bisa melayani warna khusus tanpa bergantung pada satu orang." Mundur: dua orang bisa menakar dengan hasil setara, sebelumnya kartu resep teruji, sebelumnya takaran Pak Joko ditimbang dan dicatat pada tiap batch mulai bulan ini. Backcasting memberi arah, skenario menguji apakah arah itu masih layak di dunia yang berbeda.

## 5.10 Menjalankan Siklus Skenario di Tim Kecil

Satu lokakarya yang bagus lalu dilupakan tidak ada gunanya. Bangun irama ringan.

| Kapan | Kegiatan | Waktu |
|---|---|---|
| Bulanan | Perbarui angka tanda, tandai yang melewati ambang | 15 menit |
| Triwulanan | Tinjau pilihan aktif dan titik patah, ubah perkiraan bila ada data baru | 60 menit |
| Tahunan | Susun ulang asumsi dari awal | Setengah hari |
| Saat pemicu | Rapat khusus dengan keputusan tertulis | 45 menit |

Di Pelita Jaya fiktif, Dina mencatat tanda dan pesanan, Bu Tini melaporkan kapasitas cetak dan cacat, Pak Joko melaporkan ketersediaan pewarna, Wati mencatat tanggapan sampel, dan Pak Hasan memutuskan. Di Studio Kanvas, Raka memegang daftar asumsi, Bayu memantau biaya dan kemampuan teknis, Sinta mencatat apa yang klien tanyakan tentang konten.

Tiga aturan yang menjaga prosesnya jujur:

1. **Tulis perkiraan sebelum melihat hasil.** Tanpa catatan, ingatan menyesuaikan diri dengan yang terjadi.
2. **Tunjuk satu orang pembantah.** Tugasnya mencari bukti melawan pilihan yang disukai. Gilir peran ini.
3. **Jangan hukum orang karena tebakan meleset.** Kalau prosesnya baik, tebakan meleset adalah informasi. Kalau orang takut salah, mereka berhenti menulis angka.

Untuk memeriksa mutu keputusan dengan membayangkan kegagalan (pre-mortem), lihat bab 8.

## 5.11 Batas Alat Ini

Skenario tidak menemukan hal yang tidak pernah kamu bayangkan sama sekali. Ia memperluas bayanganmu, tetapi tetap dibatasi oleh pengetahuan dan keberanian orang di ruangan. Undang pandangan luar sesekali: pemasok, pelanggan lama, atau pemilik usaha di bidang lain.

Tabel hasil juga menyederhanakan. Ia mengukur laba bulanan rata-rata, bukan kas minggu demi minggu (FIN2 bab 2), bukan reputasi, dan bukan hubungan keluarga. Pilihan yang unggul di tabel tetap perlu diperiksa terhadap kas dan nilai yang kamu pegang.

Terakhir, ketelitian semu. Dua angka di belakang koma pada tabel yang seluruhnya perkiraan bisa membuat tim lupa bahwa semuanya tebakan. Bulatkan dan tandai sumber tiap angka.

## 5.12 Studi Kasus

### Kasus 1: Studio Kanvas dan asumsi yang tidak ditulis

Studio Kanvas (fiktif) berencana menjual layanan bulanan pembuatan konten berbasis AI kepada usaha kecil. Raka menulis target 15 pelanggan dalam setahun dengan harga Rp 2 juta per bulan (ilustrasi). Sinta akan mengurus mutu konten, Bayu membangun alur kerjanya.

Saat diminta menulis asumsi, mereka menemukan sembilan. Tiga yang penopang dan rapuh: biaya pemakaian model tetap kecil dibanding harga; klien tidak pindah ke alat umum yang membuat konten sendiri; dan waktu Sinta memeriksa hasil tidak lebih dari tiga jam per klien per bulan.

Tim lalu memilih tindakan per asumsi. Untuk biaya model: memasang batas pemakaian per klien dan memantau tagihan tiap minggu (cek harga layanan yang terbaru). Untuk klien pindah: menawarkan bagian yang tidak diberikan alat umum, yaitu pemahaman industri klien dan pemeriksaan manusia. Untuk jam Sinta: mencatat jam per klien sejak pelanggan pertama.

Perhatikan bahwa dua dari tiga tindakan bisa dimulai tanpa menunggu skenario apa pun. Asumsi ketiga malah bisa diukur dalam sebulan. Skenario disimpan untuk pertanyaan yang memang tidak bisa diukur sekarang, yaitu seberapa cepat alat umum menjadi cukup bagi klien.

### Kasus 2: Shell dan nilai asumsi yang terucap

Kisah yang sering dikutip tentang perencana Royal Dutch Shell pada awal 1970-an, dengan Pierre Wack sebagai salah satu tokohnya, sudah disinggung di C10 bab 9. Wack menulis pengalamannya dalam dua artikel di Harvard Business Review pada 1985 (cek sumbernya). Satu pelajaran yang relevan untuk bab ini: menurut ceritanya, cerita skenario saja tidak cukup menggerakkan para manajer. Yang perlu berubah adalah gambaran dalam kepala mereka tentang cara dunia minyak bekerja, sehingga tim perencana harus menunjukkan dengan jelas asumsi lama mana yang tidak lagi berlaku.

Terjemahan untuk usaha keluarga: menunjukkan empat cerita kepada Pak Hasan mungkin tidak mengubah apa pun. Menunjukkan bahwa rencananya hanya menang bila biaya variabel tidak naik lebih dari sekitar 7% jauh lebih mungkin memulai percakapan. Jangan menarik kesimpulan lebih jauh dari kisah Shell, karena cerita keberhasilan sering dirapikan setelah hasilnya diketahui.

### Kasus 3: Pesanan lembaga dan dua keputusan yang tercampur

Sebuah lembaga (fiktif) menawarkan pesanan 500 lusin lilin per bulan selama enam bulan dengan harga 55 (ribu per lusin, ilustrasi), pembayaran 45 hari. Dina menyusun tabel dengan asumsi permintaan reguler 800 lusin, kapasitas 1.000, selisih reguler 18, selisih pesanan lembaga 13.

Kalau pesanan diterima, pilihan yang ada: memotong pelanggan reguler 300 lusin, atau menambah cetakan. Skenario menunjukkan bahwa tambah cetakan masuk akal hanya bila pesanan diperpanjang, sementara kontrak hanya enam bulan. Pak Joko mengingatkan bahwa warna pesanan lembaga hanya satu, sehingga bebannya ringan, dan Bu Tini memperkirakan cetak tambahan bisa dikerjakan dengan jam lembur terbatas (cek ketentuan jam kerja dan upah lembur terbaru).

Pertanyaan yang lebih tajam ternyata bukan "terima atau tolak", melainkan "bisakah kita memperoleh kapasitas tambahan yang bisa dilepas lagi?" Misalnya menyewa cetakan, atau mengerjakan sebagian lewat produsen mitra dengan standar mutu tertulis. Skenario mengarahkan ke bentuk kapasitas yang bisa dibatalkan. Gagasan itu dikembangkan di bab 6. Tempo 45 hari juga perlu diuji terhadap kas, karena bahan dibayar lebih dulu.

## 5.13 Kesalahan Umum

1. **Mengumpulkan semua faktor menjadi sumbu.** Faktor yang bisa diketahui murah sebaiknya dicari tahu, faktor yang hampir pasti masuk ke semua cerita.
2. **Membuang kombinasi yang tidak disukai dengan alasan "tidak konsisten".** Konsistensi soal sebab-akibat, bukan soal nyaman.
3. **Skenario tanpa angka penggerak.** Cerita tidak bisa mengubah tabel kalau tidak diterjemahkan.
4. **Menganggap sapuan bobot sebagai bukti.** Ia tidak menguji isi tabel.
5. **Melompat karena satu tanda.** Hitung alarm palsunya lebih dulu.
6. **Pemicu tanpa waktu tunggu.** Pemicu yang menyala saat kapasitas sudah habis terlambat.
7. **Daftar pilihan terlalu pendek.** Kalau satu dunia merugikan semuanya, cari pilihan baru.
8. **Lupa menimpakan kejutan orang kunci.** Pilihan yang bergantung pada satu orang tampak aman sampai orang itu tidak ada.

## Rangkuman

- Mulai dari rencana dan asumsi penopang yang rapuh, lalu tentukan tindakan membentuk, melindungi, dan mengamati.
- Analisis morfologi menangani lebih dari dua faktor: rangkai kombinasi, buang yang tidak konsisten, pilih yang paling berbeda.
- Terjemahkan cerita menjadi angka penggerak agar tiap pilihan bisa dihitung.
- Pakai Hurwicz, ambang cukup, dan sapuan bobot untuk melihat ketergantungan pada selera dan peluang.
- Titik patah mengubah perdebatan tentang masa depan menjadi pertanyaan yang bisa diuji.
- Tanda peringatan punya tingkat deteksi dan alarm palsu. Satu tanda jarang cukup.
- Jalur adaptif menetapkan pemicu berdasarkan kondisi dan waktu tunggu, bukan tanggal saja.
- Rawat skenario dengan irama ringan dan catatan yang jujur.

## Glosarium

| Istilah | Arti |
|---|---|
| Assumption-based planning | Perencanaan yang mulai dari asumsi di bawah rencana |
| Load-bearing assumption | Asumsi yang bila salah memaksa rencana diubah besar |
| Driver | Penggerak luar yang mengubah nilai asumsi |
| Morphological analysis | Menyusun kombinasi keadaan dari beberapa faktor |
| Shaping action | Tindakan agar asumsi tetap benar |
| Hedging action | Persiapan bila asumsi salah |
| Hurwicz | Kriteria berbobot hasil terbaik dan terburuk |
| Satisficing | Memilih yang memenuhi ambang cukup |
| Robust decision making | Mencari pilihan yang baik di banyak kondisi dan menemukan titik gagalnya |
| Hit rate | Seberapa sering tanda muncul bila keadaan benar terjadi |
| False alarm rate | Seberapa sering tanda muncul bila keadaan tidak terjadi |
| Adaptive pathways | Rangkaian tindakan dengan pemicu untuk berpindah |
| Tipping point | Kondisi saat tindakan sekarang tidak lagi memadai |
| Backcasting | Merencanakan mundur dari keadaan yang diinginkan |

## Soal Latihan

Semua angka ilustrasi terpisah.

### A. Konsep

1. Apa bedanya asumsi penopang dan asumsi rapuh? Mengapa keduanya perlu diperiksa bersamaan?
2. Jelaskan mengapa analisis morfologi membutuhkan pemeriksaan konsistensi, dan apa bahaya memakainya terlalu ketat.
3. Apa bedanya tindakan membentuk, melindungi, dan mengamati? Beri contoh masing-masing untuk asumsi "pemasok tetap bisa memasok".
4. Mengapa sapuan bobot peluang tidak cukup untuk menyatakan sebuah pilihan aman?
5. Mengapa pemicu jalur adaptif harus mempertimbangkan waktu tunggu?

### B. Hitungan dan Penerapan

6. Studio Kanvas menyusun faktor: klien berlangganan (ya, sebagian, tidak), biaya model (turun, tetap, naik), pesaing (sedikit, banyak). Dua pasangan tidak konsisten menurut tim: "biaya model naik" dengan "pesaing banyak", dan "klien tidak berlangganan" dengan "pesaing banyak". Hitung jumlah kombinasi awal, yang dibuang, dan yang tersisa.
7. Pelita Jaya menimbang pilihan C: kapasitas 1.100 lusin, biaya tetap 13.000 (ribu), tanpa warna khusus. Pakai lembar penggerak di 5.5. Hitung laba C di S1 sampai S4 dalam juta rupiah, dan sebutkan pada skenario mana C lebih baik daripada Z.
8. Dua pilihan: P dengan hasil (8, 2, -1, -4) dan Q dengan hasil (5, 3, 1, -1) dalam juta rupiah. (a) Hitung Hurwicz dengan alfa 0,6 untuk keduanya. (b) Pada alfa berapa keduanya sama?
9. Peluang awal dunia "pasar sepi" 20%. Tanda "permintaan penawaran turun" muncul 75% dari waktu di dunia itu dan 25% di dunia lain. Tanda muncul. Berapa peluangnya sekarang?
10. Pilihan D memerlukan biaya tetap 2.400 (ribu) lebih besar daripada Z dan memberi tambahan selisih 8 (ribu) per lusin untuk lini kemasan hadiah. (a) Berapa lusin minimum agar D impas terhadap Z? (b) Kalau tambahan selisih turun menjadi 6, berapa minimumnya? (c) Data apa yang akan kamu kumpulkan untuk menguji apakah angka itu masuk akal?

### C. Kasus

11. Pak Hasan (fiktif) ingin membeli parafin untuk enam bulan sekarang karena pemasok mengabarkan harga akan naik. Kas tersedia cukup untuk pembelian itu tetapi hanya tersisa sedikit sesudahnya. Susun asumsi penopang, dua tanda dengan cara mengukurnya, satu titik patah yang perlu dihitung, dan rekomendasimu dalam bentuk jalur bertahap.
12. Raka (fiktif) memaparkan empat skenario dengan nama menarik, lalu tim sepakat "kita pantau saja". Tulis kritikmu dan susun langkah perbaikan dalam paling banyak satu halaman, termasuk pemilik, pemicu, dan tanggal tinjau.

## Tugas Lapangan: Lembar Asumsi dan Titik Patah

1. Ambil satu rencana nyata untuk pabrik atau usaha software dalam enam sampai dua puluh empat bulan ke depan.
2. Tulis minimal delapan asumsi. Minta satu orang lain menambah tiga, terutama orang yang mengerjakan prosesnya sehari-hari. Tanyakan dengan hormat dan tanpa membuat mereka merasa diuji.
3. Tandai penopang dan rapuh. Selesaikan yang bisa diketahui murah dalam minggu ini.
4. Susun kotak faktor tiga atau empat baris dan pilih tiga skenario.
5. Buat lembar penggerak dengan sumber tiap angka: nota, catatan pesanan, perkiraan, atau tebakan.
6. Hitung minimal dua pilihan dan satu titik patah.
7. Tetapkan tiga tanda dengan pemilik dan ambang, lalu satu pemicu yang memperhitungkan waktu tunggu.
8. Catat tanggal tinjau di kalender. Data pelanggan atau karyawan yang masuk lembar hanya yang perlu, dan simpan dengan aman.

## Bacaan Lanjutan

- Peter Schwartz, *The Art of the Long View*
- Kees van der Heijden, *Scenarios: The Art of Strategic Conversation*
- James A. Dewar, *Assumption-Based Planning*
- Robert J. Lempert, Steven W. Popper, dan Steven C. Bankes, *Shaping the Next One Hundred Years* (RAND)
- Rafael Ramírez dan Angela Wilkinson, *Strategic Reframing*
- Philip E. Tetlock dan Dan Gardner, *Superforecasting*
- Pierre Wack, "Scenarios: Uncharted Waters Ahead", Harvard Business Review, 1985
