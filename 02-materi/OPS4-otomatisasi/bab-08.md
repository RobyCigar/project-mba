# Bab 8. Skala dan Kapasitas

> OPS4 Otomatisasi, Biaya Pabrik, dan Skala Produksi. Bab tentang membesarkan kapasitas dengan masuk akal: kapan skala menurunkan biaya, kapan malah menaikkannya, dan berapa uang yang harus disiapkan.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan skala ekonomi, skala tidak ekonomis, dan biaya tetap bertangga dengan angka.
2. Membedakan kapasitas desain, kapasitas efektif, dan output nyata, serta menghitung utilisasi.
3. Menyusun pilihan ekspansi bertahap dan menghitung titik impas tambahannya.
4. Menilai pilihan ekspansi di bawah permintaan yang tidak pasti dengan skenario.
5. Menghitung dampak pertumbuhan terhadap modal kerja dan kas, termasuk siklus konversi kas.
6. Menetapkan pemicu (trigger) kapan ekspansi dijalankan, ditunda, atau dibatalkan.

Kalau di akhir bab kamu bisa menjawab "kalau kapasitas dinaikkan, apa yang terjadi pada biaya per batang, berapa uang yang harus ada, dan apa tandanya saya harus berhenti", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Alokasikan satu sampai dua minggu. Kerjakan contoh di spreadsheet sambil membaca, karena bab ini penuh angka yang saling terkait. Cara mengukur kapasitas dan bottleneck sudah dibahas di C07 dan di bab 2 matkul ini; analisis investasi mesin (payback, NPV) ada di bab 5. Di sini kamu memakai keduanya untuk keputusan yang lebih besar: seberapa besar pabrik harus menjadi, dan dengan urutan apa.

## 8.1 Apa Arti Membesar

"Kami mau scale up" bisa berarti banyak hal: menambah cetakan, menambah orang, menambah shift, pindah tempat, menambah varian produk, atau membuka cabang. Masing-masing punya biaya dan risiko berbeda. Sebelum membahas cara, pisahkan tiga hal ini.

| Istilah | Arti | Contoh pabrik lilin |
|---|---|---|
| Volume | Jumlah yang diproduksi dan dijual | 9.000 batang per bulan |
| Kapasitas | Jumlah maksimum yang bisa dihasilkan secara wajar | 10.000 batang per bulan |
| Skala | Ukuran keseluruhan sistem: fasilitas, orang, proses, organisasi | Satu lini dengan 4 orang |

Menambah volume selama kapasitas masih longgar itu murah. Menambah kapasitas berarti investasi. Menambah skala berarti mengubah cara organisasi bekerja, termasuk cara mengelola orang.

### Tumbuh bukan tujuan

Usaha bisa omzet dua kali lipat dan laba sama. Usaha bisa omzet tetap dan laba naik karena cacat turun. Tanyakan dulu: tumbuh untuk apa? Menambah pendapatan keluarga, menjaga pelanggan besar, atau mengurangi ketergantungan pada satu produk? Jawabannya menentukan jenis pertumbuhan yang cocok.

### Titik awal: potret pabrik hari ini

Sebelum membayangkan pabrik yang lebih besar, tulis potret yang sekarang dalam satu halaman: output baik rata-rata per bulan, bulan tertinggi dan terendah, tingkat cacat, jumlah set cetakan dan jam pakainya, jumlah orang dan tugasnya, lama stok dan piutang, serta saldo kas terendah dalam setahun terakhir. Kalau sebagian belum ada catatannya, tulis "belum tahu" dan jadikan itu pekerjaan pertama. Potret ini menjadi garis dasar. Tanpa garis dasar, kamu tidak bisa membuktikan bahwa ekspansi memperbaiki apa pun, dan setiap diskusi akan kembali ke ingatan masing-masing.

## 8.2 Skala Ekonomi

**Skala ekonomi** (economies of scale) adalah turunnya biaya rata-rata per unit ketika volume atau ukuran bertambah. Sumbernya antara lain:

- **Penyebaran biaya tetap.** Sewa dan gaji pengawas dibagi ke lebih banyak unit.
- **Pembelian lebih besar.** Harga bahan bisa lebih murah dan ongkir per kilogram turun.
- **Spesialisasi.** Orang yang fokus pada satu tugas lebih cepat dan lebih rapi.
- **Peralatan yang lebih efisien.** Alat besar kadang lebih hemat energi per unit.
- **Kurva belajar.** Waktu per unit turun ketika tim makin terlatih.

### Contoh biaya rata-rata

Angka ilustrasi terpisah. Biaya tetap Rp 18.000.000 per bulan dan biaya variabel Rp 6.000 per batang, dengan kapasitas 9.000 batang.

```
Biaya rata-rata = biaya variabel per unit + biaya tetap / volume
```

| Volume per bulan | Biaya tetap per batang | Biaya variabel | Biaya rata-rata |
|---|---|---|---|
| 3.000 | Rp 6.000 | Rp 6.000 | Rp 12.000 |
| 6.000 | Rp 3.000 | Rp 6.000 | Rp 9.000 |
| 9.000 | Rp 2.000 | Rp 6.000 | Rp 8.000 |

Penurunannya paling tajam di awal. Dari 3.000 ke 6.000 biaya turun Rp 3.000, sedangkan dari 6.000 ke 9.000 hanya Rp 1.000. Makin dekat kapasitas, makin kecil tambahan manfaat dari mengisi lebih penuh.

### Hati-hati dengan ilusi biaya turun

Biaya rata-rata turun karena volume, bukan karena pabrik menjadi lebih pandai. Kalau barangnya tidak terjual, biaya tetap yang "tersebar" ke unit itu hanya pindah ke persediaan. Laporan terlihat bagus, kas berkurang. Skala ekonomi hanya berharga kalau produknya terjual pada harga yang cukup.

### Skala ekonomi dalam pembelian

Pembelian besar sering dijadikan alasan membesar: "kalau beli parafin lebih banyak, harganya turun." Bisa benar, tetapi hitung dua sisinya. Angka ilustrasi terpisah: harga bahan Rp 5.000 per batang turun menjadi Rp 4.800 kalau membeli untuk tiga bulan sekaligus, sementara pemakaian 9.000 batang per bulan.

```
Penghematan per tiga bulan   = 27.000 x 200                = Rp 5.400.000
Stok rata-rata, beli bulanan = 45.000.000 / 2              = Rp 22.500.000
Stok rata-rata, beli 3 bulan = 27.000 x 4.800 / 2          = Rp 64.800.000
Tambahan uang tertanam       = 64.800.000 - 22.500.000     = Rp 42.300.000
Biaya modal 2% per bulan     = 42.300.000 x 2% x 3         = Rp 2.538.000
```

Penghematan bersih sekitar Rp 2.862.000 per tiga bulan, sebelum biaya tempat, susut, dan risiko harga turun setelah kamu membeli. Masih positif, tetapi jauh dari angka pertama. Dan Rp 42.300.000 itu tidak bisa dipakai untuk hal lain. Harga bahan berubah, jadi pakai penawaran terbaru saat menghitung sungguhan.

### Scope economies

Ada juga **skala ruang lingkup** (economies of scope): biaya turun karena beberapa produk berbagi sumber daya yang sama. Panci, gudang, pelanggan toko, dan pengiriman bisa dipakai untuk lilin rumah tangga sekaligus lilin hias. Menambah varian bisa mengisi kapasitas yang kosong. Tetapi setiap varian menambah waktu ganti, cetakan, kemasan, dan stok, sehingga terlalu banyak varian berbalik menjadi skala tidak ekonomis. Ukur berapa jam hilang karena pergantian sebelum menambah satu pilihan warna lagi.

## 8.3 Skala Tidak Ekonomis dan Biaya Bertangga

**Skala tidak ekonomis** (diseconomies of scale) adalah naiknya biaya per unit karena ukuran bertambah. Penyebab umumnya: koordinasi makin rumit, mutu lebih sulit dijaga, antrean di bottleneck, lembur, dan kesalahan karena tim belum siap.

Ada juga **biaya tetap bertangga** (step-fixed cost), biaya yang tetap sampai batas tertentu lalu melompat. Contoh: di atas 9.000 batang, pabrik butuh shift tambahan dan seperangkat cetakan baru. Biaya tetap naik menjadi Rp 27.000.000, dan biaya variabel naik menjadi Rp 6.200 karena lembur dan pemborosan saat belajar.

| Volume | Biaya rata-rata | Catatan |
|---|---|---|
| 9.000 | Rp 8.000 | Sebelum lompatan |
| 10.000 | Rp 8.900 | Baru melompat, belum terisi |
| 13.000 | sekitar Rp 8.277 | Masih di atas Rp 8.000 |
| 16.000 | sekitar Rp 7.888 | Baru mengalahkan angka semula |

Pelajaran penting: ada wilayah di mana membesar membuat setiap batang lebih mahal. Menerima pesanan sehingga volume naik dari 9.000 ke 10.000 bisa mengharuskanmu menaikkan harga, menunggu volume lebih besar, atau menolak. Sebelum lompatan, tanyakan: apakah permintaan cukup jauh di atas anak tangga, atau hanya sedikit melewatinya?

### Biaya koordinasi

Dengan empat karyawan, ayahmu bisa melihat semuanya. Dengan sepuluh, ada yang perlu memimpin regu, jadwal tertulis, standar mutu yang bisa dipakai tanpa bertanya, dan catatan stok. Biaya ini tidak selalu muncul sebagai satu baris di laporan, tetapi terasa sebagai cacat, salah paham, dan waktu pemilik yang habis. Karena itu ekspansi sebaiknya menyusul setelah SOP dan data dasar rapi, sesuai OPS1.

## 8.4 Kapasitas dan Utilisasi

Tiga angka yang sering tercampur:

- **Kapasitas desain** (design capacity): output maksimum dalam kondisi ideal.
- **Kapasitas efektif** (effective capacity): output yang realistis setelah jeda, setup, perawatan, dan pergantian warna.
- **Output nyata** (actual output): yang benar-benar dihasilkan dalam keadaan baik.

```
Utilisasi = output nyata / kapasitas desain
Efisiensi = output nyata / kapasitas efektif
```

Contoh angka ilustrasi terpisah: kapasitas desain 12.000 batang, efektif 10.000, output baik 9.000. Utilisasi 75% dan efisiensi 90%.

### Kapasitas ditentukan bottleneck

Kapasitas pabrik sama dengan kapasitas tahap paling sempit, bukan rata-rata semua tahap. Di pabrik lilin, sering kali cetakan atau waktu pendinginan yang menentukan, bukan panci atau jumlah orang. Menambah orang pada tahap yang bukan bottleneck tidak menambah output.

### Utilisasi 100% bukan sasaran

Pabrik yang selalu penuh tidak punya ruang untuk mesin rusak, pesanan mendadak, atau pelatihan. Antrean dan keterlambatan memburuk tajam saat utilisasi mendekati penuh dan variasinya tinggi. Sediakan **capacity cushion** (bantalan kapasitas), yaitu kapasitas cadangan yang sengaja tidak dipakai. Besarnya bergantung pada seberapa tidak pasti permintaan dan seberapa mahal mengecewakan pelanggan.

### Ukur dulu sebelum beli

Sebelum menambah apa pun, periksa apakah kapasitas yang ada sudah dipakai baik. Kurangi waktu ganti warna, urutkan jadwal dari warna terang ke gelap, rawat cetakan, dan turunkan cacat. Kalau cacat turun dari 8% menjadi 3%, output baik dari 10.000 percobaan naik dari 9.200 menjadi 9.700 tanpa membeli apa pun. Ini sering lebih murah daripada ekspansi.

### Contoh: ke mana bottleneck pindah

Angka ilustrasi terpisah, waktu tersedia 420 menit per hari, satu batch 100 batang.

| Sumber daya | Kebutuhan | Kapasitas per hari |
|---|---|---|
| Panci, 1 unit | 30 menit per batch | 1.400 batang |
| Cetakan, 2 set | 210 menit per batch per set | 400 batang |
| Orang tuang dan sumbu, 1 orang | 60 menit per batch | 700 batang |
| Orang kemas, 1 orang | 0,8 menit per batang | 525 batang |

Bottleneck adalah cetakan, jadi kapasitas pabrik 400 batang. Kalau ditambah satu set cetakan, kapasitas cetakan menjadi 600 batang. Tetapi kapasitas pabrik hanya naik menjadi 525, karena sekarang pengemasan yang membatasi. Tambahan nyata 125 batang, bukan 200.

```
Kapasitas cetakan 3 set = 3 x 420 / 210 x 100 = 600 batang
Kapasitas pabrik        = paling kecil dari (1.400, 600, 700, 525) = 525 batang
```

Kalau pekerjaan kemas sebagian bisa dibantu orang tuang saat ia menunggu, kapasitas bisa naik lagi tanpa investasi. Karena itu hitung ulang seluruh tahap setiap kali satu tahap diubah. Analisis investasi set cetakan harus memakai 125 batang tambahan, bukan 200.

## 8.5 Kapan Menambah: Lead, Lag, atau Match

Ada tiga sikap dasar terhadap permintaan.

| Strategi | Caranya | Untung | Rugi |
|---|---|---|---|
| Lead | Tambah kapasitas sebelum permintaan datang | Tidak kehilangan penjualan | Risiko kapasitas menganggur dan kas tertanam |
| Lag | Tambah setelah permintaan terbukti | Hemat dan aman | Kehilangan penjualan, pelanggan bisa pindah |
| Match | Tambah sedikit-sedikit mengikuti permintaan | Seimbang | Lebih sering berubah, biaya per tahap bisa lebih tinggi |

Untuk usaha kecil dengan kas terbatas, lag atau match biasanya lebih aman. Lead hanya masuk akal kalau ada bukti permintaan yang kuat, misalnya kontrak dengan uang muka, dan kamu sanggup menanggungnya kalau batal.

### Kapasitas musiman

Kalau permintaan melonjak hanya menjelang Lebaran atau Natal, ekspansi permanen mungkin salah jawaban. Pilihan lain: produksi lebih awal dan simpan, lembur, tenaga musiman, maklon (bab 7), atau membatasi pesanan. Rencana musim ramai dibahas di OPS3. Bandingkan biaya simpan dan risiko stok sisa dengan biaya kapasitas yang menganggur sebelas bulan.

### Membandingkan tiga cara memenuhi puncak

Angka ilustrasi terpisah. Bulan puncak kurang 3.000 batang. Biaya variabel Rp 6.000 per batang.

1. **Produksi lebih awal.** Buat 1.000 batang di tiap bulan dari tiga bulan sebelum puncak. Biaya simpan modal 2% per bulan dari nilai stok, yaitu Rp 120 per batang per bulan, ditambah tempat Rp 300.000 per bulan.
2. **Lembur.** Tambahan biaya Rp 1.500 per batang.
3. **Maklon.** Tambahan biaya Rp 4.400 per batang dibanding membuat sendiri.

```
Produksi awal = 1.000 x (3 + 2 + 1) x 120 + 3 x 300.000 = 720.000 + 900.000 = Rp 1.620.000
Lembur        = 3.000 x 1.500                                              = Rp 4.500.000
Maklon        = 3.000 x 4.400                                              = Rp 13.200.000
```

Produksi awal paling murah, tetapi punya dua biaya tersembunyi. Pertama, sekitar Rp 18.000.000 uang keluar lebih awal untuk biaya variabel. Kedua, kalau permintaan ternyata 1.000 batang lebih rendah, stok senilai Rp 6.000.000 tertinggal, mungkin harus didiskon, dan warnanya mungkin tidak laku di luar musim. Gabungan produksi awal untuk warna yang pasti laku dan lembur untuk sisanya sering lebih aman daripada salah satu secara penuh. Pastikan juga kapasitas di bulan-bulan sebelumnya memang longgar dan penyimpanan aman dari panas.

### Menambah shift atau menambah alat

Shift kedua menambah jam pakai cetakan dan panci tanpa membeli alat baru, sehingga investasinya kecil. Harganya: pengawasan di jam yang tidak biasa, risiko keselamatan saat orang lelah, serah terima antar shift, dan kemungkinan biaya upah lebih tinggi. Untuk pabrik keluarga, pertanyaan terbesarnya sering kali sederhana: siapa yang bertanggung jawab saat kamu dan ayahmu tidak ada? Kalau belum ada jawabannya, shift kedua belum siap.

## 8.6 Ekspansi Bertahap

**Ekspansi bertahap** (staged expansion) berarti membesar dalam langkah-langkah kecil, dengan keputusan baru di setiap langkah berdasarkan bukti. Ini menjaga **opsionalitas**: hak untuk melanjutkan tanpa kewajiban.

### Dua pilihan Pelita Jaya

Angka ilustrasi terpisah. Kapasitas sekarang 9.000 batang, harga Rp 10.000, biaya variabel Rp 6.000, sehingga margin kontribusi Rp 4.000 per batang. Untuk kesederhanaan, pilihan di bawah memakai biaya variabel Rp 6.000 dan mengabaikan pajak serta nilai waktu uang.

| Pilihan | Investasi | Kapasitas baru | Biaya tetap tambahan per bulan |
|---|---|---|---|
| A: cetakan dan rak tambahan | Rp 9.000.000 | 10.500 | Rp 500.000 |
| B: lini kedua | Rp 60.000.000 | 16.000 | Rp 8.000.000 |

Titik impas tambahan, yaitu jumlah batang tambahan yang dibutuhkan untuk menutup biaya tetap tambahan:

```
A: 500.000 / 4.000   = 125 batang tambahan per bulan
B: 8.000.000 / 4.000 = 2.000 batang tambahan per bulan
```

B baru bermanfaat kalau permintaan di atas 11.000, dan itu belum membayar investasi Rp 60.000.000.

### Payback di dua tingkat permintaan

Kalau permintaan stabil 13.000 batang:

```
Tambahan dengan B = (13.000 - 9.000) x 4.000 - 8.000.000 = Rp 8.000.000 per bulan
Payback           = 60.000.000 / 8.000.000               = 7,5 bulan
```

Kalau permintaan hanya 10.000 batang:

```
Tambahan dengan B = 1.000 x 4.000 - 8.000.000 = minus Rp 4.000.000 per bulan
```

Investasi yang sama bisa sangat bagus atau menguras kas, tergantung satu angka yang belum pasti: permintaan.

## 8.7 Memutuskan di Bawah Ketidakpastian

Daripada satu perkiraan, susun beberapa skenario dengan peluang yang jujur. Peluang ini tebakan terdidik, bukan fakta, jadi tulis dari mana asalnya: pesanan tertulis, riwayat penjualan, atau pembicaraan dengan pelanggan.

| Skenario | Permintaan per bulan | Peluang |
|---|---|---|
| Rendah | 9.500 | 30% |
| Menengah | 11.000 | 50% |
| Tinggi | 14.000 | 20% |

Tambahan laba bulanan dibanding tidak berbuat apa-apa, dengan output dibatasi kapasitas:

| Skenario | Pilihan A | Pilihan B |
|---|---|---|
| Rendah | 500 x 4.000 - 500.000 = 1.500.000 | 500 x 4.000 - 8.000.000 = minus 6.000.000 |
| Menengah | 1.500 x 4.000 - 500.000 = 5.500.000 | 2.000 x 4.000 - 8.000.000 = 0 |
| Tinggi | 1.500 x 4.000 - 500.000 = 5.500.000 | 5.000 x 4.000 - 8.000.000 = 12.000.000 |

**Nilai harapan** (expected value) adalah rata-rata tertimbang peluang.

```
EV A = 0,3 x 1.500.000 + 0,5 x 5.500.000 + 0,2 x 5.500.000 = Rp 4.300.000
EV B = 0,3 x (-6.000.000) + 0,5 x 0 + 0,2 x 12.000.000     = Rp 600.000
```

A jauh lebih unggul, padahal investasinya kurang dari seperenam B. B hanya menang di skenario tinggi. Pilihan yang masuk akal: jalankan A sekarang, lalu tinjau B kalau permintaan terbukti mendekati kapasitas A selama beberapa bulan berturut-turut.

### Keterbatasan nilai harapan

Nilai harapan cocok untuk keputusan yang bisa diulang. Ekspansi besar sering hanya sekali. Perhatikan juga skenario terburuk: B kehilangan Rp 6.000.000 per bulan pada permintaan rendah. Tanyakan apakah usaha keluarga sanggup menanggungnya selama enam bulan. Kalau tidak, nilai harapan tinggi pun bukan alasan cukup.

### Uji juga asumsi harga

Ekspansi sering diikuti diskon untuk mengisi kapasitas. Kalau harga turun Rp 1.000 menjadi Rp 9.000, margin kontribusi turun menjadi Rp 3.000 dan titik impas B naik menjadi sekitar 2.667 batang tambahan. Diskon juga berlaku pada volume lama, sehingga kerugiannya lebih besar daripada yang terlihat.

### Dari mana angka permintaan berasal

Skenario hanya berguna kalau ada dasarnya. Kumpulkan setidaknya sumber berikut, dan urutkan dari yang paling kuat.

| Sumber | Kekuatan bukti | Catatan |
|---|---|---|
| Pesanan tertulis dengan uang muka | Kuat | Tetap periksa syarat pembatalan |
| Riwayat penjualan 12 bulan atau lebih | Cukup kuat | Pisahkan lonjakan musiman dan pesanan sekali |
| Pesanan yang terpaksa ditolak | Cukup | Mulai catat sekarang, lengkap dengan tanggal dan jumlah |
| Pembicaraan dengan pelanggan | Lemah sampai cukup | Janji lisan tidak sama dengan order |
| Perasaan bahwa pasar sedang ramai | Lemah | Jangan jadikan dasar investasi |

Catatan pesanan yang ditolak adalah data termurah dan paling sering tidak dikumpulkan. Tanpanya, kamu hanya melihat apa yang berhasil dijual, yang dibatasi kapasitas, bukan permintaan sebenarnya. Teknik peramalan seperti moving average dan musiman sudah dibahas di OPS3.

### Berapa peluang harus berubah supaya jawaban berbeda?

Kalau kamu tidak yakin dengan peluang, balik pertanyaannya. Misalkan hanya ada skenario menengah (11.000) dan tinggi (14.000). Pada skenario tinggi, B memberi Rp 12.000.000 dan A Rp 5.500.000. Pada menengah, B memberi nol dan A Rp 5.500.000. Dengan p sebagai peluang skenario tinggi, keduanya setara saat:

```
12.000.000 x p = 5.500.000
p = sekitar 0,46
```

B baru lebih baik dari A kalau kamu percaya peluang skenario tinggi di atas 46%, dan itu belum memperhitungkan bahwa investasi B Rp 51.000.000 lebih besar. Pertanyaan "apakah kita cukup yakin lebih dari separuh?" jauh lebih mudah didiskusikan daripada menebak angka persis.

## 8.8 Modal Kerja: Uang yang Dimakan Pertumbuhan

Banyak usaha gagal bukan karena tidak laku, tetapi karena tumbuh lebih cepat daripada kasnya. **Modal kerja** (working capital) operasional secara sederhana adalah persediaan ditambah piutang dikurangi utang usaha. Saat volume naik, ketiganya naik.

### Siklus konversi kas

**Siklus konversi kas** (cash conversion cycle) menunjukkan berapa hari uang tertahan.

```
Siklus = hari persediaan + hari piutang - hari utang
```

Contoh angka ilustrasi terpisah: hari persediaan 30, hari piutang 30, hari utang 15, maka siklus 45 hari. Artinya uang yang keluar untuk bahan baru kembali sekitar satu setengah bulan kemudian.

### Dampak ekspansi ke 13.000 batang

Asumsi: biaya tetap produksi Rp 18.000.000 sebelum dan Rp 26.000.000 sesudah, biaya variabel Rp 6.000 per batang, pembelian bahan Rp 5.000 per batang, harga Rp 10.000, dan sebulan 30 hari.

```
HPP bulanan     = biaya tetap + 6.000 x volume
Persediaan      = HPP x hari persediaan / 30
Piutang         = penjualan x hari piutang / 30
Utang usaha     = pembelian x hari utang / 30
```

| Pos | 9.000 batang | 13.000 batang |
|---|---|---|
| Penjualan bulanan | Rp 90.000.000 | Rp 130.000.000 |
| HPP bulanan | Rp 72.000.000 | Rp 104.000.000 |
| Persediaan (30 hari) | Rp 72.000.000 | Rp 104.000.000 |
| Piutang (30 hari) | Rp 90.000.000 | Rp 130.000.000 |
| Utang usaha (15 hari) | Rp 22.500.000 | Rp 32.500.000 |
| Modal kerja operasional | Rp 139.500.000 | Rp 201.500.000 |

Pertumbuhan itu butuh tambahan modal kerja Rp 62.000.000, lebih besar daripada harga lini kedua. Total uang yang harus disiapkan sekitar Rp 122.000.000 (investasi Rp 60.000.000 ditambah modal kerja Rp 62.000.000). Payback 7,5 bulan yang dihitung sebelumnya hanya melihat mesin. Kalau modal kerja ikut dihitung, 122.000.000 / 8.000.000 sekitar 15 bulan, dan itu dengan anggapan permintaan langsung penuh.

Dua catatan. Modal kerja bukan biaya yang hilang; sebagian bisa kembali kalau volume turun atau usaha ditutup. Tetapi selama usaha berjalan di skala itu, uangnya tertahan. Kedua, tambahan laba Rp 8.000.000 di atas adalah angka laba yang disederhanakan, belum memperhitungkan penyusutan, bunga, pajak, dan cicilan.

### Memendekkan siklus sebelum membesar

Kalau hari piutang dipangkas menjadi 20 dan hari utang diperpanjang menjadi 30 pada volume 13.000:

```
Modal kerja = 104.000.000 + 86.700.000 - 65.000.000 = sekitar Rp 125.700.000
```

Kebutuhan uang turun sekitar Rp 75.800.000 dibanding Rp 201.500.000, bahkan lebih rendah daripada posisi sekarang. Caranya bisa berupa uang muka untuk pesanan besar, penagihan rutin, pembelian bahan sesuai jadwal, dan termin yang dinegosiasikan. Negosiasi termin dengan supplier dibahas di OPS3; jangan memaksakannya sampai hubungan rusak atau supplier menaikkan harga diam-diam.

### Proyeksi kas bulan per bulan

Payback rata-rata menyembunyikan lembah kas. Buat tabel bulanan selama 12 bulan: saldo awal, penerimaan dari penjualan (ingat jeda piutang), pembayaran bahan, upah, biaya tetap, investasi, cicilan, pengambilan keluarga, dan saldo akhir. Cari bulan dengan saldo terendah. Itulah angka yang menentukan apakah ekspansi bisa dibiayai.

### Sumber dana

Pilihannya antara lain laba ditahan, setoran keluarga, uang muka pelanggan, kredit modal kerja, atau kredit investasi. Jangan membiayai mesin berumur panjang dengan utang jangka pendek. Syarat dan bunga pinjaman bisa berubah, jadi cek yang terbaru ke lembaga keuangan sebelum menghitung.

### Contoh proyeksi enam bulan

Angka ilustrasi terpisah untuk pilihan B, dengan penyederhanaan: penjualan diterima satu bulan kemudian, biaya variabel dibayar satu bulan sebelum barang dijual (karena stok 30 hari), biaya tetap Rp 26.000.000 sejak bulan pertama, pengambilan keluarga Rp 7.000.000, dan saldo awal Rp 100.000.000. Utang usaha diabaikan. Volume jual naik bertahap: 9.000, 10.000, 11.000, 12.000, 13.000, 13.000, lalu tetap 13.000.

Angka dalam juta rupiah.

| Bulan | Volume jual | Terima | Variabel | Tetap dan keluarga | Investasi | Saldo akhir |
|---|---|---|---|---|---|---|
| 1 | 9.000 | 90 | 60 | 33 | 60 | 37 |
| 2 | 10.000 | 90 | 66 | 33 | 0 | 28 |
| 3 | 11.000 | 100 | 72 | 33 | 0 | 23 |
| 4 | 12.000 | 110 | 78 | 33 | 0 | 22 |
| 5 | 13.000 | 120 | 78 | 33 | 0 | 31 |
| 6 | 13.000 | 130 | 78 | 33 | 0 | 50 |

Kolom variabel memakai volume bulan berikutnya, karena barang diproduksi lebih dulu. Saldo terendah Rp 22.000.000 ada di bulan 4, tiga bulan setelah mesin dibayar. Inilah lembah kas yang tidak terlihat di hitungan payback. Kalau saldo awalmu hanya Rp 70.000.000, saldo bulan 4 menjadi minus Rp 8.000.000, dan ekspansi gagal di tengah jalan walaupun usahanya untung.

Sekarang bayangkan permintaan berhenti di 10.000. Kas tidak langsung ambruk, tetapi sisa bulanan hanya 100 - 60 - 33, yaitu Rp 7.000.000. Sebelum ekspansi, pada 9.000 batang dengan biaya tetap Rp 18.000.000, sisanya 90 - 54 - 25, yaitu Rp 11.000.000. Usaha bekerja lebih keras, memegang lebih banyak risiko, dan menghasilkan kas lebih sedikit.

### Membaca proyeksi dengan uji tekanan

Satu proyeksi hanyalah satu cerita. Ubah beberapa asumsi dan lihat saldo terendahnya. Dari contoh di atas:

- **Pelanggan membayar dua bulan setelah kirim, bukan satu.** Satu bulan penerimaan tertunda, sekitar Rp 90.000.000 sampai Rp 130.000.000. Saldo awal Rp 100.000.000 tidak akan cukup.
- **Harga bahan naik 10%.** Bahan Rp 5.000 naik menjadi Rp 5.500, sehingga pada 13.000 batang tambahan keluar Rp 6.500.000 per bulan.
- **Pemasangan mesin mundur dua bulan.** Uang sudah keluar, biaya tetap mungkin sudah jalan, tetapi volume tambahan belum ada.
- **Cacat naik saat tim belajar.** Bahan terbuang dan pesanan telat, sehingga penerimaan ikut mundur.

Tentukan sejak awal tindakan untuk tiap kejadian: menunda pengambilan keluarga, meminta uang muka, menahan perekrutan, atau menyiapkan fasilitas pinjaman sebelum dibutuhkan. Meminta pinjaman saat kas sudah hampir habis jauh lebih sulit daripada saat keuanganmu masih terlihat sehat.

### Siapa memegang proyeksi

Proyeksi kas bisa kamu delegasikan, termasuk kepada orang administrasi atau dibantu spreadsheet dan alat AI. Yang tetap menjadi tugasmu adalah tiga pertanyaan mingguan: berapa saldo terendah yang diproyeksikan, asumsi mana yang berubah sejak minggu lalu, dan keputusan apa yang harus diambil sekarang. Kalau pemegang proyeksi tidak bisa menjawab ketiganya, perbaiki format laporannya sebelum membeli apa pun.

## 8.9 Pemicu, Batas Berhenti, dan Risiko Ekspansi

Keputusan bertahap butuh aturan yang ditulis sebelum emosi ikut campur.

| Jenis | Contoh aturan (angka ilustrasi) |
|---|---|
| Pemicu lanjut | Permintaan di atas 10.000 selama tiga bulan berturut-turut dan cacat di bawah 4% |
| Syarat kas | Saldo kas terendah dalam proyeksi 12 bulan tetap di atas dua bulan biaya tetap |
| Tanda tunda | Piutang lewat 45 hari naik, atau satu pelanggan menyumbang sebagian besar tambahan |
| Batas berhenti | Volume di bawah titik impas tambahan selama empat bulan |

### Risiko yang sering diabaikan

- **Konsentrasi permintaan.** Kalau tambahan volume datang dari satu pelanggan, ekspansimu adalah taruhan pada mereka.
- **Mutu saat belajar.** Karyawan baru dan alat baru menaikkan cacat sementara. Sisihkan waktu dan biayanya.
- **Waktu pemilik.** Pemimpin menjadi bottleneck kalau semua keputusan masih lewat satu orang.
- **Keselamatan.** Lebih banyak bahan dan panas berarti risiko kebakaran naik. Tinjau ulang identifikasi bahaya dan prosedur darurat dari OPS1, dan cek perizinan terbaru.
- **Ketergantungan bahan.** Volume besar membutuhkan pasokan yang lebih andal; siapkan pemasok cadangan.

### Perubahan peran saat tim bertambah

Di tim kecil, ayahmu bisa menjadi pengawas, ahli resep, pembeli, dan pemeriksa mutu sekaligus. Saat volume naik, peran itu harus dipecah. Tulis siapa yang memutuskan apa: siapa boleh menghentikan produksi karena mutu, siapa memesan bahan dan sampai nilai berapa, siapa mengatur jadwal, dan kapan sesuatu harus naik ke pemilik. Ukur keberhasilannya dengan satu pertanyaan sederhana: apakah pabrik bisa berjalan satu minggu dengan baik tanpa orang yang paling berpengalaman? Kalau belum, menambah kapasitas berarti menambah beban pada satu orang yang sama.

### Skala dengan organisasi

Ketika tim bertambah, pendelegasian menjadi bagian dari kapasitas. Kamu sudah biasa mendelegasikan, dan itu keunggulan. Manfaatkan dengan menunjuk penanggung jawab mutu, jadwal, dan stok sebelum ekspansi, bukan sesudahnya.

### Rencana mundur

Rencana ekspansi yang lengkap juga menjawab cara mengecil. Tanyakan sebelum membeli: apakah alat bisa dijual lagi dan kira-kira berapa, apakah sewa tempat bisa dihentikan, apakah tenaga tambahan direkrut dengan status yang jelas sejak awal, dan apakah ada komitmen pembelian bahan yang mengikat. Aturan ketenagakerjaan dan pemutusan hubungan kerja penting dan bisa berubah, jadi cek aturan terbaru sebelum merekrut.

Pilihan yang mudah dibalik bernilai lebih daripada yang terlihat di spreadsheet. Sewa alat, maklon sementara, dan shift percobaan mungkin lebih mahal per batang, tetapi harga tambahan itu adalah semacam premi asuransi terhadap ramalan yang salah. Bandingkan preminya dengan kerugian yang dihindari, bukan hanya dengan biaya per unit termurah.

### Contoh memo keputusan ekspansi

Satu halaman cukup, asal jujur. Contoh ilustrasi:

> Keputusan: jalankan pilihan A (cetakan dan rak, Rp 9.000.000) bulan depan. Pilihan B ditunda. Alasan: nilai harapan tambahan A Rp 4.300.000 per bulan dibanding B Rp 600.000, dan B rugi Rp 6.000.000 per bulan pada skenario rendah. Syarat meninjau B: permintaan di atas 10.000 selama tiga bulan, cacat di bawah 4%, dan proyeksi kas 12 bulan tidak pernah di bawah batas yang disepakati. Penanggung jawab data: Dina. Tinjau ulang: tiga bulan lagi.

Memo seperti ini membuat diskusi dengan ayahmu berpindah dari "berani atau takut" menjadi "apa yang harus terjadi supaya langkah berikutnya masuk akal". Ia juga melindungimu dari godaan mengubah alasan setelah hasilnya keluar.

## 8.10 Studi Kasus

### Kasus 1: Ford dan lini perakitan bergerak

Ford memperkenalkan lini perakitan bergerak untuk Model T pada 1913. Waktu merakit satu mobil turun drastis, dan bersama standardisasi, harga mobil bisa ditekan sehingga pasarnya meluas. Ini contoh klasik skala ekonomi yang nyata: volume besar, produk seragam, proses disusun ulang. Belakangan, keseragaman yang membuatnya efisien juga menyulitkan ketika konsumen menginginkan variasi.

Pelajaran: skala paling kuat untuk produk yang seragam. Kalau pabrikmu menjual banyak warna dan bentuk dalam jumlah kecil, biaya ganti cetakan dan warna menggerogoti keuntungan skala.

Pertanyaan: produk mana di pabrikmu yang cukup seragam untuk diskalakan, dan mana yang harus tetap dikerjakan secara batch kecil?

### Kasus 2: Webvan dan ekspansi mendahului permintaan

Webvan, layanan belanja bahan makanan daring di Amerika Serikat, berinvestasi besar pada gudang otomatis dan ekspansi ke banyak kota pada akhir 1990-an. Permintaan tidak tumbuh secepat kapasitas yang dibangun, dan perusahaan bangkrut pada 2001.

Pelajaran: kapasitas yang tidak terisi tetap meminta biaya. Membuktikan model di satu tempat lebih dulu lebih murah daripada membangun banyak sekaligus.

Pertanyaan: apa "satu tempat" bagi usahamu, dan ukuran apa yang membuktikan bahwa ia bekerja?

### Kasus 3: Lilin Terang Bersama dan pesanan Lebaran (fiktif, angka ilustrasi)

Usaha fiktif ini menghasilkan 5.000 batang sebulan dan menerima tawaran 9.000 batang selama dua bulan menjelang Lebaran. Pemiliknya ingin membeli lini kedua Rp 50.000.000. Tambahan hanya terjadi dua bulan, yaitu 8.000 batang dengan margin kontribusi Rp 3.000, total Rp 24.000.000 per tahun sebelum biaya tetap tambahan. Alternatifnya: mulai memproduksi tiga bulan lebih awal dan menyimpan stok.

Dengan mesin baru, pemilik menanggung perawatan dan ruang sepanjang tahun. Dengan produksi awal, biaya utama adalah modal tertanam di stok dan tempat penyimpanan, plus risiko lilin berubah bentuk kalau disimpan di tempat panas.

Pertanyaan: data apa yang harus kamu kumpulkan untuk membandingkan keduanya? Sebutkan minimal empat.

### Kasus 4: Studio Kanvas dan skala software (fiktif)

Studio Kanvas menjual aplikasi berlangganan. Menambah pelanggan terlihat hampir gratis karena salinan perangkat lunak tidak perlu dibuat ulang. Kenyataannya, dukungan pelanggan, layanan cloud, dan pemakaian layanan AI berbayar tumbuh bersama jumlah pengguna.

Angka ilustrasi terpisah: biaya tetap Rp 40.000.000 per bulan, biaya variabel per pelanggan Rp 60.000, harga Rp 200.000.

```
200 pelanggan:   biaya per pelanggan = 40.000.000 / 200 + 60.000 = Rp 260.000
1.000 pelanggan: biaya per pelanggan = 40.000.000 / 1.000 + 60.000 = Rp 100.000
```

Pada 200 pelanggan usaha rugi per pelanggan; pada 1.000 untung. Tetapi kalau dukungan memerlukan satu orang tambahan per 300 pelanggan, biaya melompat bertangga seperti di pabrik. Harga layanan cloud dan AI cepat berubah, jadi cek yang terbaru sebelum memakai angka apa pun.

## 8.11 Langkah Praktis Menyusun Rencana Kapasitas

1. Ukur output baik per bulan selama minimal tiga bulan dan catat musimnya.
2. Temukan bottleneck dengan menghitung kapasitas tiap tahap.
3. Perbaiki yang murah dulu: cacat, waktu ganti, jadwal.
4. Buat tiga skenario permintaan dengan sumber buktinya.
5. Susun dua atau tiga pilihan kapasitas, termasuk "tidak berbuat apa-apa" dan maklon.
6. Hitung titik impas tambahan, nilai harapan, dan skenario terburuk.
7. Proyeksikan modal kerja dan kas bulanan 12 bulan.
8. Tulis pemicu, batas berhenti, penanggung jawab, dan tanggal tinjau.

Rencana ini nanti menjadi bagian dari rencana modernisasi pabrik di bab 10.

### Ukuran yang dipantau setelah ekspansi

Setelah alat terpasang, bandingkan kenyataan dengan rencana tiap bulan. Pilih sedikit ukuran yang benar-benar dibaca.

| Ukuran | Mengapa penting |
|---|---|
| Output baik per bulan | Apakah kapasitas baru benar-benar terpakai |
| Tingkat cacat | Tanda tim belum siap atau alat belum disetel |
| Biaya rata-rata per batang | Apakah skala memang menurunkan biaya |
| Hari persediaan dan piutang | Apakah modal kerja membengkak |
| Saldo kas terendah bulan itu | Apakah usaha masih aman |
| Jam lembur | Apakah kapasitas semu ditopang kelelahan |

Sepakati juga siapa yang mengisi, kapan dibaca, dan apa yang terjadi kalau angkanya melenceng. Ukuran yang tidak pernah memicu tindakan hanyalah hiasan dinding.

### Latihan terbimbing: haruskah menambah satu set cetakan?

Angka ilustrasi terpisah, memakai tabel bottleneck pada 8.4. Set cetakan tambahan seharga Rp 4.000.000 menaikkan kapasitas dari 400 menjadi 525 batang per hari, dengan 25 hari kerja dan margin kontribusi Rp 4.000 per batang. Permintaan rata-rata 460 batang per hari, tanpa biaya tetap tambahan.

Coba hitung dulu. Tambahan yang bisa dijual bukan 125 batang, karena permintaan hanya 60 batang di atas kapasitas sekarang.

```
Tambahan per bulan = 60 x 25 x 4.000 = Rp 6.000.000
Payback            = 4.000.000 / 6.000.000 = sekitar 0,7 bulan
```

Layak sekali, asalkan permintaan itu nyata. Sekarang periksa modal kerja: tambahan 1.500 batang per bulan dengan biaya variabel Rp 6.000 berarti Rp 9.000.000 biaya produksi per bulan, yang tertahan selama siklus kas. Dengan siklus 45 hari, sekitar Rp 13.500.000 harus tersedia, lebih dari tiga kali harga cetakan. Bahkan ekspansi kecil pun perlu dicek kasnya.

Terakhir, periksa apakah pengemasan benar-benar sanggup 525 batang pada hari yang panjang dan panas. Kapasitas di kertas dihitung dari kecepatan rata-rata. Uji selama seminggu dengan cetakan pinjaman, kalau memungkinkan, sebelum membeli.

### Pertanyaan penutup untuk setiap ide ekspansi

- Apa bukti permintaannya, dan seberapa kuat?
- Tahap mana yang membatasi sekarang, dan tahap mana yang membatasi sesudahnya?
- Berapa uang keluar sebelum uang pertama kembali?
- Apa yang terjadi pada skenario terburuk, dan apakah keluarga sanggup?
- Langkah terkecil apa yang bisa menguji ide ini?

## 8.12 Kesalahan Umum

- **Menganggap biaya per unit selalu turun kalau produksi naik.** Biaya bertangga dan koordinasi bisa membaliknya.
- **Menghitung kapasitas dari rata-rata tahap.** Yang menentukan adalah bottleneck.
- **Membeli alat untuk tahap yang bukan bottleneck.**
- **Mengejar utilisasi 100%.**
- **Membeli kapasitas permanen untuk puncak musiman.**
- **Menghitung payback tanpa modal kerja.**
- **Memakai satu perkiraan permintaan yang paling optimis.**
- **Memberi diskon untuk mengisi kapasitas tanpa menghitung efeknya pada volume lama.**
- **Ekspansi sebelum SOP, data, dan penanggung jawab siap.**

## Rangkuman

Skala ekonomi menurunkan biaya rata-rata terutama karena biaya tetap tersebar, tetapi hanya berharga kalau produk terjual. Biaya bertangga dan koordinasi bisa membuat pertumbuhan kecil justru mahal. Kapasitas ditentukan bottleneck, dan utilisasi penuh bukan sasaran. Ekspansi bertahap menjaga pilihan: nilai tiap langkah dengan titik impas tambahan, skenario, dan skenario terburuk. Pertumbuhan memakan modal kerja, kadang lebih besar daripada harga mesin, sehingga proyeksi kas bulanan wajib ada. Perpendek siklus konversi kas sebelum membesar, dan tulis pemicu serta batas berhenti di awal.

## Glosarium

| Istilah | Arti |
|---|---|
| Skala ekonomi | Biaya rata-rata turun saat volume atau ukuran naik |
| Skala tidak ekonomis | Biaya rata-rata naik karena ukuran bertambah |
| Biaya tetap bertangga | Biaya tetap yang melompat saat melewati batas tertentu |
| Kapasitas desain | Output maksimum ideal |
| Kapasitas efektif | Output realistis setelah jeda dan setup |
| Utilisasi | Output nyata dibagi kapasitas desain |
| Capacity cushion | Cadangan kapasitas yang sengaja disisakan |
| Ekspansi bertahap | Membesar dalam langkah kecil dengan keputusan per langkah |
| Nilai harapan | Rata-rata hasil tertimbang peluang |
| Modal kerja operasional | Persediaan ditambah piutang dikurangi utang usaha |
| Siklus konversi kas | Hari persediaan ditambah hari piutang dikurangi hari utang |

## Soal Latihan

### Bagian A: Konsep

1. Sebutkan tiga sumber skala ekonomi dan dua penyebab skala tidak ekonomis.
2. Mengapa biaya rata-rata bisa terlihat turun sementara kas memburuk?
3. Apa bedanya kapasitas desain, efektif, dan output nyata?
4. Kapan strategi lead masuk akal untuk usaha kecil?
5. Mengapa pertumbuhan bisa menghabiskan kas walaupun usaha untung?
6. Apa fungsi batas berhenti yang ditulis sejak awal?

### Bagian B: Hitungan

**B1.** (angka ilustrasi terpisah) Biaya tetap Rp 24.000.000, variabel Rp 5.000 per unit. Hitung biaya rata-rata pada 4.000, 6.000, dan 8.000 unit.

**B2.** (angka ilustrasi terpisah) Lanjutan B1: di atas 8.000 unit biaya tetap menjadi Rp 34.000.000. Berapa volume minimum agar biaya rata-rata sama dengan pada 8.000 unit?

**B3.** (angka ilustrasi terpisah) Ekspansi Rp 45.000.000 menaikkan kapasitas dari 6.000 ke 9.000 unit dengan biaya tetap tambahan Rp 3.000.000 per bulan, margin kontribusi Rp 3.000. Hitung titik impas tambahan dan payback pada permintaan 8.500 unit.

**B4.** (angka ilustrasi terpisah) Untuk B3, permintaan 6.500 (40%), 8.000 (40%), 10.000 (20%). Hitung nilai harapan tambahan laba bulanan.

**B5.** (angka ilustrasi terpisah) Penjualan bulanan naik dari Rp 60.000.000 menjadi Rp 90.000.000. HPP 70% dari penjualan, pembelian 50% dari penjualan. Hari persediaan 45, piutang 30, utang 20. Hitung tambahan modal kerja.

### Bagian C: Kasus

**C1.** Pelanggan besar berjanji lisan akan menggandakan pesanan tahun depan dan ayahmu ingin membeli lini kedua sekarang. Susun tanggapan dan rencana bertahap yang menghormati peluang itu.

**C2.** Pabrik berjalan 95% utilisasi, sering telat, dan pemilik ingin merekrut dua orang. Langkah apa yang kamu lakukan lebih dulu?

## Tugas Lapangan: Peta Kapasitas dan Kas

1. Catat output baik harian selama empat minggu, dengan penyebab setiap jeda.
2. Hitung kapasitas tiap tahap dan tentukan bottleneck.
3. Kumpulkan data hari persediaan, piutang, dan utang dari catatan nyata. Kalau belum ada, tulis sebagai perkiraan.
4. Susun tiga skenario permintaan 12 bulan dan dua pilihan kapasitas.
5. Buat proyeksi kas bulanan, tandai bulan terendah, dan tulis pemicu serta batas berhenti.

Kirim peta kapasitas dan proyeksi kas ke Claude sebagai dosen untuk dinilai. Samarkan angka sensitif kalau perlu.

## Bacaan Lanjutan

- Alfred D. Chandler Jr., *Scale and Scope*. Sejarah bagaimana skala membentuk perusahaan industri.
- Eliyahu M. Goldratt dan Jeff Cox, *The Goal*. Novel tentang bottleneck.
- Edward Hess, *Grow to Greatness*. Tentang risiko pertumbuhan pada usaha kecil.

Di bab berikutnya kamu akan belajar mengajak orang di lantai produksi menjalankan perubahan yang sudah kamu rencanakan.
