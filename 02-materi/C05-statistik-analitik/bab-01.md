# Bab 1. Data dan Statistik Deskriptif

> C05 Statistik & Analitik Bisnis. Bab pembuka. Kamu cukup bisa menjumlah, membagi, menghitung persentase (PRE1), dan memakai spreadsheet (PRE3 membantu). Siapkan kertas dan Excel, karena hampir semua angka di bab ini bisa kamu hitung ulang sendiri.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Mengenali jenis data (kategorik, numerik, urut waktu, antar unit) dan menentukan ringkasan serta grafik yang cocok untuk tiap jenis.
2. Menyusun data mentah menjadi tabel yang rapi, dengan definisi yang jelas untuk tiap kolom.
3. Menghitung dan menafsirkan mean, median, modus, dan rata-rata tertimbang, serta tahu kapan masing-masing menyesatkan.
4. Menghitung dan menafsirkan range, interquartile range, variance, standard deviation, dan coefficient of variation.
5. Membaca bentuk sebaran, menemukan outlier, dan memutuskan apa yang dilakukan terhadapnya.
6. Membuat grafik yang jujur dan mengenali grafik yang memanipulasi pembacanya.
7. Menulis ringkasan data satu halaman yang membantu orang mengambil keputusan.

Ukuran keberhasilan bab ini sederhana. Kalau seseorang berkata "rata-rata pesanan kita selesai tujuh hari", kamu otomatis bertanya: rata-rata yang mana, seberapa lebar sebarannya, dari berapa pesanan, periode kapan, dan "selesai" itu dihitung dari titik mana.

## Cara Belajar Bab Ini

Alokasikan satu sampai dua minggu dengan beban 8 sampai 10 jam per minggu. Baca 1.1 sampai 1.3 sekali jalan. Untuk 1.4 sampai 1.6, ketik ulang dataset contoh ke spreadsheet dan hitung sendiri, minimal satu kali dengan cara manual agar rumusnya tidak terasa seperti kotak hitam. Baca 1.7 sambil membuka satu laporan atau infografik dari media apa saja, lalu nilai grafiknya. Sisakan waktu untuk tugas lapangan, karena data yang kamu kumpulkan sendiri akan mengajarkan hal yang tidak ada di buku.

## 1.1 Mengapa Belajar Statistik

Bayangkan tiga kalimat berikut diucapkan di sebuah rapat usaha kecil:

- "Sejak ganti supplier, cacatnya berkurang."
- "Konten video jelas lebih laku daripada carousel."
- "Pelanggan kita rata-rata beli dua juta."

Ketiganya terdengar seperti fakta. Ketiganya bisa benar, bisa juga hanya kesan. Cacat mungkin berkurang karena produksi bulan itu lebih sedikit. Video mungkin terlihat lebih laku karena satu video kebetulan viral. "Rata-rata dua juta" mungkin ditarik naik oleh satu pelanggan besar, sementara kebanyakan pelanggan hanya membeli ratusan ribu.

**Statistik** (statistics) adalah cara mengumpulkan, merangkum, dan menafsirkan data sambil jujur terhadap ketidakpastiannya. **Analitik bisnis** (business analytics) adalah pemakaian data dan metode itu untuk membantu keputusan usaha. Mata kuliah ini punya satu benang merah: belajar mengambil kesimpulan dari data tanpa tertipu oleh kebetulan.

Statistik punya dua wilayah besar. **Statistik deskriptif** (descriptive statistics) merangkum data yang sudah ada di tanganmu. **Statistik inferensial** (inferential statistics) menarik kesimpulan tentang sesuatu yang lebih luas daripada data yang kamu pegang, misalnya menilai seluruh produksi dari 50 lilin yang diperiksa. Bab ini membahas yang deskriptif. Probabilitas di bab 2, distribusi di bab 3, lalu sampling dan pengujian di bab 4 dan 5 membangun jembatan ke inferensi.

Dengan latar Sistem Informasi, kamu mungkin sudah akrab dengan tabel, query, dan fungsi agregasi. Itu keuntungan besar. Tetapi `AVG()` yang dijalankan dengan benar tetap bisa menghasilkan jawaban yang salah arah, kalau datanya keliru, definisinya kabur, atau rata-rata memang bukan ukuran yang tepat. Bagian teknisnya mudah. Bagian sulitnya adalah bertanya dengan benar.

### Alur kerja dari pertanyaan ke keputusan

Gunakan lima langkah ini setiap kali menghadapi data:

1. **Pertanyaan.** Keputusan apa yang mau diambil, dan informasi apa yang bisa mengubahnya?
2. **Data.** Apa yang perlu dicatat, oleh siapa, kapan, dan dengan definisi apa?
3. **Ringkasan.** Angka dan grafik apa yang menggambarkan data dengan jujur?
4. **Tafsiran.** Apa yang bisa dan tidak bisa disimpulkan?
5. **Tindakan.** Apa yang dilakukan, dan data apa yang akan dipantau sesudahnya?

Banyak orang mulai dari langkah ketiga: ada data, dibuat grafik, lalu dicari-cari maknanya. Akibatnya grafik menjadi hiasan. Mulailah dari keputusan. Kalau jawaban apa pun tidak akan mengubah tindakanmu, datanya tidak perlu dikumpulkan.

## 1.2 Jenis Data

Jenis data menentukan alat yang boleh dipakai. Kesalahan di sini sering terjadi karena komputer tidak protes: spreadsheet dengan senang hati menghitung rata-rata kode pos.

### Unit observasi dan variabel

**Unit observasi** (observation unit) adalah "satu baris itu mewakili apa". Satu baris bisa berarti satu pesanan, satu batch produksi, satu pelanggan, satu hari, atau satu lilin. **Variabel** (variable) adalah ciri yang dicatat pada tiap unit, misalnya tanggal, produk, jumlah, dan status.

Tentukan unit observasi sebelum mencatat apa pun. Data per pesanan bisa diringkas menjadi data per bulan kapan saja. Sebaliknya, data yang hanya dicatat sebagai total bulanan tidak bisa dipecah lagi menjadi pesanan.

### Kategorik dan numerik

**Data kategorik** (categorical data) menyatakan golongan.

- **Nominal**: golongan tanpa urutan, misalnya warna lilin, nama pelanggan, saluran penjualan.
- **Ordinal**: golongan berurutan tetapi jaraknya tidak pasti sama, misalnya penilaian "buruk, cukup, baik" atau prioritas "rendah, sedang, tinggi".

**Data numerik** (numerical data) menyatakan besaran.

- **Diskrit**: hasil mencacah, misalnya jumlah pesanan atau jumlah lilin retak.
- **Kontinu**: hasil mengukur, yang secara prinsip bisa bernilai berapa saja, misalnya berat, suhu, atau lama pengerjaan.

Ada satu pembedaan lagi untuk data numerik. Pada **skala interval**, selisih bermakna tetapi nol hanya titik yang disepakati. Contohnya suhu Celsius: 40 derajat bukan "dua kali lebih panas" daripada 20 derajat. Pada **skala rasio**, nol berarti tidak ada, sehingga perbandingan kali bermakna. Contohnya berat dan rupiah: Rp 2.000.000 memang dua kali Rp 1.000.000.

| Jenis | Contoh | Ringkasan yang wajar | Grafik yang wajar |
|---|---|---|---|
| Nominal | Warna, saluran jual | Jumlah, proporsi, modus | Diagram batang |
| Ordinal | Skor kepuasan 1 sampai 5 | Proporsi per tingkat, median, modus | Batang berurutan |
| Diskrit | Lilin cacat per batch | Mean, median, sebaran | Batang atau histogram |
| Kontinu | Berat lilin, hari pengerjaan | Mean, median, standard deviation, kuartil | Histogram, box plot |

Skor kepuasan 1 sampai 5 adalah kasus yang sering diperdebatkan. Secara ketat ia ordinal, karena belum tentu jarak "1 ke 2" sama dengan "4 ke 5". Dalam praktik, orang sering merata-ratakannya. Kalau kamu melakukannya, tampilkan juga proporsi per skor. Rata-rata 3,0 bisa berasal dari semua orang menjawab 3, atau separuh menjawab 1 dan separuh menjawab 5. Dua situasi itu butuh tindakan yang sangat berbeda.

Angka yang berfungsi sebagai label, seperti nomor invoice, kode produk, atau nomor telepon, adalah data nominal. Jangan dijumlahkan atau dirata-ratakan.

### Lintas unit, urut waktu, dan panel

- **Cross-section**: banyak unit pada satu waktu, misalnya penjualan tiap pelanggan selama Januari.
- **Time series**: satu hal diukur berulang dari waktu ke waktu, misalnya penjualan per bulan. Urutannya penting.
- **Panel**: banyak unit diikuti dari waktu ke waktu, misalnya pembelian tiap pelanggan per bulan.

Data urut waktu jangan diringkas dengan rata-rata saja. Deret 10, 20, 30, 40, 50 dan deret 50, 40, 30, 20, 10 punya rata-rata sama, yaitu 30, tetapi yang pertama kabar baik dan yang kedua alarm. Cara menangani tren dan musiman dibahas di bab 8.

### Populasi dan sampel

**Populasi** (population) adalah seluruh unit yang ingin kamu ketahui. **Sampel** (sample) adalah bagian yang benar-benar kamu amati. Angka yang menggambarkan populasi disebut **parameter**, dan angka yang dihitung dari sampel disebut **statistik** (statistic). Kalau kamu memeriksa 50 lilin dari satu minggu produksi, proporsi cacat pada 50 lilin itu adalah statistik. Proporsi cacat seluruh produksi adalah parameter yang sedang kamu perkirakan. Persoalan seberapa bisa dipercaya perkiraan itu dibahas di bab 4.

## 1.3 Data yang Rapi Sebelum Dihitung

Sebagian besar kesalahan analisis lahir sebelum rumus pertama diketik.

### Definisi operasional

**Definisi operasional** (operational definition) adalah aturan tertulis tentang cara mengukur sesuatu, cukup jelas sehingga dua orang berbeda akan mencatat angka yang sama. Ambil "lama pengerjaan pesanan". Mulainya kapan: saat pelanggan bertanya, saat harga disepakati, saat uang muka masuk, atau saat produksi dimulai? Selesainya kapan: saat lilin jadi, saat dikemas, saat dikirim, atau saat diterima? Hari libur dihitung atau tidak?

Tidak ada jawaban yang paling benar. Yang penting satu definisi dipilih, ditulis, dan dipakai konsisten. Hal yang sama berlaku untuk "cacat" (retak rambut dihitung?), "pelanggan aktif" (membeli dalam 30 hari atau 90 hari?), dan "lead" (mengisi formulir, atau sekadar mengirim pesan?).

### Bentuk tabel yang rapi

Aturan praktisnya: satu baris satu unit observasi, satu kolom satu variabel, satu sel satu nilai. Contoh catatan pesanan (angka ilustrasi terpisah):

| ID | Tanggal pesan | Pelanggan | Produk | Jumlah (lusin) | Nilai (Rp) | Tanggal kirim |
|---|---|---|---|---|---|---|
| P-001 | 2027-03-02 | Toko A | Lilin meja | 20 | 1.800.000 | 2027-03-07 |
| P-002 | 2027-03-02 | Toko B | Lilin hias | 8 | 1.200.000 | 2027-03-06 |
| P-003 | 2027-03-04 | Toko A | Lilin meja | 30 | 2.700.000 | |

Sel tanggal kirim P-003 yang kosong punya arti: belum dikirim. Jangan diisi nol, strip, atau "nanti". Nol akan ikut terhitung dan merusak rata-rata.

Hindari kebiasaan berikut: menggabungkan sel, menaruh subtotal di tengah data, menulis "20 lusin" dalam satu sel, memakai warna sebagai satu-satunya penanda status, dan membuat satu sheet baru per bulan dengan susunan kolom berbeda.

### Memeriksa data sebelum percaya

Lakukan pemeriksaan singkat ini:

- **Jumlah baris.** Cocok dengan jumlah nota atau pesanan?
- **Nilai minimum dan maksimum tiap kolom.** Ada lilin seberat 10 kilogram atau jumlah pesanan negatif?
- **Duplikat.** ID yang sama muncul dua kali?
- **Nilai kosong.** Berapa banyak, dan apakah kosongnya berpola?
- **Konsistensi kategori.** "Toko A", "toko a", dan "Tk. A" akan dibaca sebagai tiga pelanggan.
- **Satuan.** Lusin dan pieces tercampur?

Nilai kosong yang berpola lebih berbahaya daripada yang acak. Kalau tanggal kirim sering kosong justru pada pesanan yang terlambat (karena orang gudang sedang sibuk), rata-rata lama pengerjaan akan terlihat lebih bagus daripada kenyataan.

Simpan data mentah tanpa diubah. Semua pembersihan dilakukan di salinan atau kolom tambahan, dan dicatat: apa yang diubah, mengapa, oleh siapa. Kalau ada data pribadi pelanggan, batasi siapa yang bisa melihatnya. Tata kelola data dibahas lebih jauh di bab 10.

## 1.4 Ukuran Pusat

**Ukuran pusat** (measure of central tendency) menjawab "nilai yang khas itu sekitar berapa".

### Mean

**Mean** (rata-rata aritmetika) adalah jumlah semua nilai dibagi banyaknya nilai.

```
mean = (x1 + x2 + ... + xn) / n
```

Kita pakai dataset ini sepanjang bab: lama 15 pesanan dari disepakati sampai dikirim, dalam hari, di Pabrik Lilin Pelita Jaya (usaha fiktif, angka ilustrasi terpisah).

```
3, 4, 4, 5, 5, 5, 6, 6, 7, 7, 8, 8, 9, 12, 16
```

Jumlahnya 105, banyaknya 15, sehingga mean = 7 hari.

Mean punya sifat yang berguna: kalau dikalikan banyaknya data, hasilnya total. Karena itu mean cocok untuk perencanaan jumlah, misalnya rata-rata pemakaian bahan per batch dikali jumlah batch. Kelemahannya, mean sensitif terhadap nilai ekstrem.

### Median

**Median** adalah nilai tengah setelah data diurutkan. Kalau banyaknya data ganjil, median adalah nilai di posisi (n + 1) / 2. Kalau genap, median adalah rata-rata dua nilai tengah.

Pada data di atas, n = 15, posisi tengahnya ke-8, dan nilainya 6 hari. Artinya sekitar separuh pesanan selesai dalam 6 hari atau kurang.

Median lebih rendah daripada mean (6 dibanding 7) karena ada pesanan 12 dan 16 hari yang menarik mean ke atas.

### Modus

**Modus** (mode) adalah nilai yang paling sering muncul. Di sini modusnya 5 hari. Modus paling berguna untuk data kategorik ("warna yang paling sering dipesan") dan untuk melihat apakah ada dua puncak. Kalau waktu pengerjaan menumpuk di 4 hari dan di 11 hari, mungkin ada dua jenis pesanan yang sebaiknya tidak digabung, misalnya pesanan stok dan pesanan custom.

### Memilih di antara ketiganya

Lihat contoh yang lebih tajam: nilai 11 pesanan dalam juta rupiah (ilustrasi terpisah).

```
1,2  1,5  1,5  1,8  2,0  2,2  2,5  2,8  3,0  3,5  23,0
```

Totalnya 45,0. Mean-nya sekitar 4,09 juta, sedangkan median 2,2 juta. Sepuluh dari sebelas pesanan berada **di bawah** mean. Kalau kamu berkata "pesanan khas kita empat juta", kamu keliru hampir di semua kasus.

Tanpa pesanan 23 juta, mean sepuluh pesanan lain menjadi 2,2 juta dan median 2,1 juta. Satu baris data menggeser mean hampir dua kali lipat, tetapi median hampir tidak bergerak.

| Pertanyaan | Ukuran yang cocok |
|---|---|
| Berapa nilai pesanan yang khas? | Median |
| Kalau ada 100 pesanan, kira-kira berapa totalnya? | Mean, dengan catatan soal pesanan besar |
| Produk mana yang paling sering dipilih? | Modus |
| Waktu kirim yang bisa dijanjikan ke pelanggan? | Persentil tinggi (lihat 1.6), bukan mean atau median |

Baris terakhir penting. Kalau kamu menjanjikan "7 hari" karena mean-nya 7, sebagian pelanggan akan kecewa. Pada data 15 pesanan tadi, 5 pesanan (8, 8, 9, 12, dan 16 hari) memakan waktu lebih dari 7 hari, sepertiga dari semuanya.

Ada juga **trimmed mean**, yaitu mean setelah membuang sebagian kecil nilai tertinggi dan terendah. Ini kompromi yang berguna, asalkan kamu menyebutkan bahwa data dipangkas dan berapa banyak.

### Rata-rata tertimbang

**Rata-rata tertimbang** (weighted mean) dipakai ketika tiap nilai mewakili porsi yang berbeda. Misalkan tiga produk dijual dengan harga per lusin berbeda (ilustrasi terpisah):

| Produk | Harga per lusin (Rp) | Lusin terjual |
|---|---|---|
| Lilin kecil | 4.000 | 500 |
| Lilin sedang | 6.000 | 200 |
| Lilin besar | 15.000 | 50 |

Rata-rata sederhana dari tiga harga adalah Rp 8.333. Tetapi rata-rata harga per lusin yang benar-benar terjual adalah:

```
(4.000 x 500 + 6.000 x 200 + 15.000 x 50) / 750 = 3.950.000 / 750 = Rp 5.267
```

Selisihnya besar, karena produk termurah paling banyak terjual. Kekeliruan yang sama muncul saat merata-ratakan persentase. Tingkat cacat 10% pada batch 20 lilin dan 2% pada batch 500 lilin tidak menghasilkan tingkat cacat gabungan 6%. Yang benar: (2 + 10) / 520 = 2,3%.

## 1.5 Ukuran Sebaran

Pusat saja tidak cukup. Dalam operasi, sebaran sering lebih penting daripada rata-rata, karena pelanggan merasakan pengalaman satu per satu, bukan rata-ratanya.

Dua cara membuat lilin (angka ilustrasi terpisah) menghasilkan berat dalam gram, target 100 gram:

| Cara | Delapan lilin yang ditimbang | Mean |
|---|---|---|
| A | 99, 100, 100, 101, 100, 99, 101, 100 | 100 |
| B | 92, 108, 95, 105, 100, 90, 110, 100 | 100 |

Mean keduanya persis sama. Kualitasnya jelas tidak sama. Cara B membuat sebagian lilin terlalu ringan (pelanggan merasa dirugikan) dan sebagian terlalu berat (bahan terbuang).

### Range

**Range** adalah nilai terbesar dikurangi nilai terkecil. Cara A: 101 - 99 = 2 gram. Cara B: 110 - 90 = 20 gram. Mudah, tetapi hanya memakai dua angka dan sangat dipengaruhi nilai ekstrem.

### Kuartil dan interquartile range

**Kuartil** (quartile) membagi data terurut menjadi empat bagian. Q1 adalah batas 25% terbawah, Q2 adalah median, Q3 adalah batas 75%. **Interquartile range** (IQR) = Q3 - Q1, yaitu lebar separuh data yang di tengah.

Untuk 15 lama pengerjaan, dengan metode interpolasi yang dipakai fungsi QUARTILE.INC di Excel, Q1 = 5, median = 6, Q3 = 8, sehingga IQR = 3 hari. Perlu diketahui, ada beberapa metode menghitung kuartil. Perangkat lunak yang berbeda bisa memberi hasil yang sedikit berbeda pada data kecil. Itu bukan kesalahan, asal kamu konsisten.

### Variance dan standard deviation

**Variance** adalah rata-rata kuadrat jarak tiap nilai dari mean. **Standard deviation** (simpangan baku) adalah akar variance, sehingga satuannya kembali sama dengan data asli.

```
variance sampel = jumlah (x - mean)^2 / (n - 1)
standard deviation = akar dari variance
```

Hitung untuk data kecil ini: 4, 6, 8, 6, 6. Mean = 6.

| Nilai | Jarak dari mean | Kuadrat jarak |
|---|---|---|
| 4 | -2 | 4 |
| 6 | 0 | 0 |
| 8 | 2 | 4 |
| 6 | 0 | 0 |
| 6 | 0 | 0 |
| Jumlah | 0 | 8 |

Variance sampel = 8 / 4 = 2. Standard deviation = akar 2, sekitar 1,41.

Mengapa jaraknya dikuadratkan? Karena jumlah jarak biasa selalu nol, yang positif dan negatif saling menghapus. Kuadrat menghilangkan tanda dan memberi bobot lebih besar pada penyimpangan besar.

Mengapa dibagi n - 1, bukan n? Kalau data adalah sampel, jarak diukur dari mean sampel, yang posisinya "menyesuaikan diri" dengan data itu. Akibatnya sebaran cenderung terlihat terlalu kecil, dan pembagian dengan n - 1 mengoreksinya. Kalau data benar-benar seluruh populasi, bagi dengan n. Di Excel: STDEV.S untuk sampel, STDEV.P untuk populasi. Untuk data usaha, hampir selalu pakai STDEV.S.

Untuk lama pengerjaan, standard deviation-nya sekitar 3,38 hari. Untuk berat lilin, cara A sekitar 0,76 gram dan cara B sekitar 7,35 gram. Cara membaca kasarnya: standard deviation menunjukkan seberapa jauh nilai khas menyimpang dari mean. Arti yang lebih tepat untuk data berbentuk lonceng akan dibahas di bab 3.

### Coefficient of variation

Standard deviation 3 hari itu besar atau kecil? Tergantung mean-nya. **Coefficient of variation** (CV) adalah standard deviation dibagi mean, dipakai untuk membandingkan sebaran relatif antar hal yang skalanya berbeda.

```
CV = standard deviation / mean
```

Lama pengerjaan: 3,38 / 7 = 0,48, atau 48%. Berat lilin cara A: 0,8%. Cara B: 7,3%. CV hanya bermakna untuk skala rasio dengan mean positif yang tidak mendekati nol.

Contoh pemakaian: dua bahan baku dengan rata-rata lead time sama tetapi CV berbeda membutuhkan stok pengaman yang berbeda. Pemasok yang lambat tetapi konsisten sering lebih mudah dikelola daripada pemasok yang cepat tetapi tak terduga. Pengelolaan persediaan adalah urusan C07; di sini cukup tangkap bahwa variasi punya biaya.

## 1.6 Bentuk Sebaran, Persentil, dan Outlier

### Histogram

**Histogram** mengelompokkan data numerik ke dalam rentang (bin) lalu menghitung isinya. Untuk 15 lama pengerjaan:

| Rentang hari | Jumlah pesanan | Gambaran |
|---|---|---|
| 3 sampai 5 | 6 | ###### |
| 6 sampai 8 | 6 | ###### |
| 9 sampai 11 | 1 | # |
| 12 sampai 14 | 1 | # |
| 15 sampai 17 | 1 | # |

Terlihat ekor panjang ke kanan. Sebaran seperti ini disebut **miring ke kanan** (right-skewed): sebagian besar nilai kecil, beberapa sangat besar, dan mean biasanya lebih besar daripada median. Nilai pesanan, lama pengerjaan, dan jumlah tontonan konten sering berbentuk begini. Sebaran yang kurang lebih sama di kedua sisi disebut simetris.

Lebar bin memengaruhi kesan. Bin terlalu lebar menyembunyikan pola, terlalu sempit membuat grafik bergerigi karena kebetulan. Coba dua atau tiga lebar, dan pilih yang jujur, bukan yang paling mendukung pendapatmu.

### Persentil

**Persentil** (percentile) ke-p adalah nilai yang kira-kira p persen datanya berada di bawah atau sama dengannya. Median adalah persentil ke-50.

Persentil sangat berguna untuk janji layanan. Dari 15 pesanan, 13 selesai dalam 9 hari atau kurang, yaitu sekitar 87%. Kalau kamu menjanjikan 9 hari, berdasarkan catatan ini sekitar 13 dari 100 pesanan masih akan lewat. Dengan data sekecil ini angka itu kasar, tetapi arah berpikirnya benar: tentukan dulu tingkat pemenuhan janji yang kamu inginkan, baru tentukan angkanya.

### Box plot

**Box plot** merangkum lima angka: minimum, Q1, median, Q3, maksimum. Kotaknya membentang dari Q1 ke Q3 dengan garis di median. Kumis memanjang ke nilai terjauh yang masih wajar, dan titik di luarnya digambar tersendiri. Box plot unggul untuk membandingkan beberapa kelompok berdampingan, misalnya lama pengerjaan per jenis produk.

### Outlier

**Outlier** adalah nilai yang jauh dari kelompok data lainnya. Aturan bantu yang umum:

```
batas bawah = Q1 - 1,5 x IQR
batas atas  = Q3 + 1,5 x IQR
```

Untuk lama pengerjaan: batas bawah = 5 - 4,5 = 0,5 dan batas atas = 8 + 4,5 = 12,5. Pesanan 16 hari berada di luar batas. Pesanan 12 hari masih di dalam.

Aturan ini adalah alarm, bukan vonis. Setelah menemukan outlier, selidiki:

1. **Salah catat?** Misalnya 16 seharusnya 6. Perbaiki berdasarkan bukti, dan catat perbaikannya.
2. **Kejadian khusus?** Misalnya mati listrik dua hari. Simpan datanya, beri catatan.
3. **Bagian wajar dari proses?** Misalnya pesanan custom memang lama. Mungkin perlu dipisah menjadi kelompok sendiri.

Jangan menghapus outlier hanya karena membuat angka terlihat jelek. Dalam usaha, outlier sering justru informasi paling berharga: satu pelanggan yang memborong, satu batch yang gagal total, satu konten yang meledak. Kalau kamu mengeluarkannya dari ringkasan, sebutkan, dan tampilkan hasil dengan dan tanpanya.

## 1.7 Visualisasi yang Jujur

Grafik bekerja lebih cepat daripada angka, sehingga juga lebih cepat menipu. Grafik yang jujur membuat kesan visual sebanding dengan kenyataan di data.

### Memilih grafik menurut pertanyaan

| Pertanyaan | Grafik |
|---|---|
| Mana yang lebih besar di antara beberapa kategori? | Batang, diurutkan |
| Bagaimana perubahan dari waktu ke waktu? | Garis |
| Bagaimana sebaran satu variabel? | Histogram atau box plot |
| Apakah dua variabel numerik bergerak bersama? | Scatter plot |
| Berapa porsi tiap bagian dari keseluruhan? | Batang; pie hanya bila kategorinya sangat sedikit |

### Trik yang sering menyesatkan

**Sumbu yang dipotong.** Penjualan dua bulan adalah Rp 75.000.000 dan Rp 78.000.000 (ilustrasi terpisah), naik 4%. Kalau sumbu tegak diagram batang dimulai dari Rp 74.000.000, batang pertama setinggi 1 satuan dan batang kedua setinggi 4 satuan. Mata membaca "naik empat kali lipat". Pada diagram batang, sumbu harus mulai dari nol, karena panjang batang adalah pesannya. Pada diagram garis, sumbu yang tidak mulai dari nol bisa diterima bila tujuannya menunjukkan variasi, asal diberi label jelas.

**Rentang waktu yang dipilih-pilih.** Memulai grafik tepat di bulan terburuk membuat apa pun terlihat naik. Tampilkan rentang yang cukup panjang dan bandingkan dengan periode yang setara.

**Dua sumbu tegak.** Dengan mengatur skala kiri dan kanan, dua garis apa pun bisa dibuat terlihat berimpit, seolah berhubungan. Lebih aman memakai dua grafik terpisah atau scatter plot.

**Efek 3D dan ikon yang membesar.** Kalau sebuah gambar lilin diperbesar dua kali tinggi dan dua kali lebar, luasnya menjadi empat kali, padahal datanya hanya naik dua kali.

**Angka mutlak tanpa pembanding.** "Keluhan naik dari 5 menjadi 10" terdengar gawat. Kalau pesanan naik dari 100 menjadi 400, tingkat keluhan justru turun dari 5% menjadi 2,5%.

**Persentase tanpa jumlah.** "Penjualan produk baru naik 200%" bisa berarti dari 1 lusin menjadi 3 lusin.

### Persen dan poin persentase

Kalau tingkat cacat naik dari 2% menjadi 3%, itu naik 1 **poin persentase** (percentage point), atau naik 50% secara relatif. Keduanya benar, kesannya jauh berbeda. Sebutkan yang mana.

### Daftar periksa grafik

- Judul menyatakan isi: apa, di mana, periode kapan.
- Sumbu berlabel dan bersatuan.
- Sumber data dan banyaknya observasi (n) disebut.
- Diagram batang mulai dari nol.
- Warna punya fungsi, dan grafik tetap terbaca bila dicetak hitam putih.
- Orang lain bisa menyimpulkan hal yang sama tanpa kamu jelaskan.

## 1.8 Mengerjakannya di Excel

Dengan data di kolom A baris 2 sampai 16:

```
=COUNT(A2:A16)
=AVERAGE(A2:A16)
=MEDIAN(A2:A16)
=MODE.SNGL(A2:A16)
=MIN(A2:A16)
=MAX(A2:A16)
=STDEV.S(A2:A16)
=QUARTILE.INC(A2:A16;1)
=QUARTILE.INC(A2:A16;3)
=PERCENTILE.INC(A2:A16;0,9)
```

Pemisah argumen bisa titik koma atau koma, tergantung pengaturan regional komputermu. Untuk rata-rata tertimbang gunakan `=SUMPRODUCT(harga;jumlah)/SUM(jumlah)`. PivotTable cocok untuk menghitung jumlah, total, dan rata-rata per kategori, sedangkan median per kategori bisa dihitung dengan MEDIAN yang dipadu FILTER pada versi Excel yang mendukungnya.

MODE.SNGL hanya memberi satu modus walaupun ada beberapa. MODE.MULT memberi semuanya. Untuk histogram, gunakan jenis chart Histogram atau hitung per bin dengan COUNTIFS.

### Contoh lengkap: membandingkan dua kelompok

Angka ringkasan paling berguna ketika dipakai untuk membandingkan. Misalkan Dina mencatat lama pengerjaan (hari) untuk dua jenis pesanan, masing-masing tujuh pesanan (angka ilustrasi terpisah, bukan pecahan dari 15 pesanan di atas):

```
Warna standar : 3, 4, 4, 5, 5, 6, 8
Warna khusus  : 5, 6, 8, 9, 10, 12, 13
```

Langkah pertama, hitung pusatnya. Warna standar berjumlah 35, sehingga mean 5 hari dan median 5 hari. Warna khusus berjumlah 63, sehingga mean 9 hari dan median 9 hari.

Langkah kedua, lihat sebarannya. Warna standar membentang dari 3 sampai 8 (range 5). Warna khusus dari 5 sampai 13 (range 8). Pesanan khusus bukan hanya lebih lama, tetapi juga lebih sulit diduga.

Langkah ketiga, lihat tumpang tindihnya. Ada pesanan khusus yang selesai dalam 5 hari, sama dengan pesanan standar yang khas. Jadi "warna khusus selalu lama" tidak benar. Yang bisa dikatakan: warna khusus cenderung lebih lama.

Langkah keempat, terjemahkan menjadi janji. Menjanjikan 6 hari untuk warna standar akan terpenuhi pada enam dari tujuh pesanan di catatan ini. Untuk warna khusus, angka 6 hari hanya terpenuhi pada dua dari tujuh. Satu angka janji untuk keduanya pasti mengecewakan salah satu pihak: terlalu longgar untuk yang standar atau terlalu ketat untuk yang khusus.

Langkah kelima, tulis batasnya. Tujuh pesanan per kelompok sangat sedikit, periode pencatatannya mungkin tidak mewakili musim ramai, dan jenis warna mungkin bercampur dengan hal lain, misalnya jumlah lusin. Kesimpulan ini layak dipakai untuk membuat estimasi sementara dan terus dicatat, bukan untuk memutuskan investasi.

### Perubahan, indeks, dan data urut waktu

Untuk data urut waktu, gambar dulu sebagai grafik garis, lalu lengkapi dengan perubahan antar periode.

```
perubahan persen = (nilai sekarang - nilai sebelumnya) / nilai sebelumnya
```

Dua hal perlu diingat. Pertama, turun 20% lalu naik 20% tidak mengembalikan ke posisi awal: 100 menjadi 80, lalu menjadi 96. Kedua, rata-rata pertumbuhan beberapa periode dihitung secara majemuk (CAGR di PRE1), bukan dengan menjumlah persentase lalu membagi. Kalau usaha punya pola musiman, membandingkan bulan ini dengan bulan yang sama tahun lalu sering lebih adil daripada dengan bulan sebelumnya.

Perhatikan juga apakah angka rupiah naik karena volume atau karena harga. Penjualan naik 10% ketika harga naik 10% berarti jumlah barang yang terjual tidak bertambah. Kalau memungkinkan, catat rupiah dan unit berdampingan.

## 1.9 Studi Kasus

### Kasus 1: "Kita biasanya kirim seminggu" (fiktif, angka ilustrasi terpisah)

Di Pelita Jaya, Dina bertanya kepada ayahnya berapa lama pesanan selesai. Jawab Pak Hasan, "Biasanya seminggu." Sebuah toko mitra mulai mengeluh bahwa kiriman sering telat. Dina mencatat 15 pesanan berturut-turut, menghasilkan data yang sudah kamu kenal: mean 7, median 6, modus 5, standard deviation 3,38, dengan satu pesanan 16 hari.

Pak Hasan tidak salah. Rata-ratanya memang seminggu. Tetapi toko mitra tidak merasakan rata-rata. Lima dari 15 pesanan lebih dari seminggu, dan satu lebih dari dua minggu.

Dina lalu menambahkan satu kolom: jenis pesanan. Ternyata (masih ilustrasi) tiga pesanan terlama adalah pesanan warna khusus yang menunggu takaran pewarna dari Pak Hasan. Temuan ini tidak membuktikan bahwa warna khusus selalu menjadi penyebab, karena hanya tiga kasus. Tetapi ia menghasilkan tindakan yang murah dan masuk akal:

1. Janji kirim dipisah: warna standar dan warna khusus diberi estimasi berbeda.
2. Takaran warna khusus yang pernah dibuat dicatat bersama Pak Hasan, sehingga tidak bergantung pada satu kepala.
3. Pencatatan dilanjutkan dua bulan, dengan kolom alasan keterlambatan.

Perhatikan alurnya. Statistik deskriptif tidak memberi jawaban akhir. Ia menunjukkan di mana harus bertanya.

### Kasus 2: Anscombe's quartet

Pada 1973 ahli statistik Francis Anscombe menerbitkan empat dataset kecil, masing-masing berisi sebelas pasang angka. Keempatnya memiliki mean, variance, korelasi, dan garis regresi yang hampir sama persis. Ketika digambar, bentuknya sama sekali berbeda: satu berupa awan titik yang wajar di sekitar garis, satu melengkung, satu lurus sempurna kecuali satu outlier, dan satu hampir semua titiknya menumpuk di satu nilai dengan satu titik jauh yang menentukan seluruh garis.

Pelajarannya: angka ringkasan membuang informasi. Itu memang tugasnya, tetapi kamu harus melihat bentuk datanya sebelum mempercayai ringkasannya. Gambar dulu, hitung kemudian. Regresi dan korelasi dibahas di bab 7.

### Kasus 3: Studio Kanvas dan konten yang meledak (fiktif, angka ilustrasi terpisah)

Studio Kanvas, usaha software dan media fiktif, menilai dua format konten dari jumlah tontonan (dalam ribuan) pada sepuluh unggahan Format X:

```
12, 15, 11, 14, 18, 13, 15, 14, 45, 13
```

Format Y rata-rata 14 ribu dengan hasil yang stabil. Format X punya mean 17 ribu, sehingga tim menyimpulkan X lebih baik. Median X ternyata 14 ribu, sama dengan Y. Tanpa unggahan 45 ribu, mean sembilan unggahan X sekitar 13,9 ribu.

Apakah 45 ribu harus dibuang? Tidak. Pertanyaannya: apakah ledakan seperti itu bisa diulang? Kalau topiknya kebetulan sedang ramai, format tidak berperan. Kalau ada unsur yang bisa ditiru, X mungkin punya peluang ekor kanan yang berharga. Dari sepuluh unggahan, data belum bisa membedakan keduanya. Jawaban jujurnya: tontonan khas X dan Y mirip, X pernah sekali jauh lebih tinggi, dan perlu eksperimen yang lebih terkontrol (bab 6).

## 1.10 Menyajikan Ringkasan untuk Keputusan

Angka baru berguna kalau dibaca orang yang memutuskan. Format satu halaman yang bisa kamu pakai:

1. **Pertanyaan**: keputusan apa yang sedang dibantu.
2. **Data**: sumber, periode, n, definisi, dan yang tidak tercakup.
3. **Temuan**: tiga angka terpenting dan satu grafik.
4. **Batas**: apa yang belum bisa disimpulkan.
5. **Usulan**: tindakan, penanggung jawab, dan kapan dicek lagi.

Contoh ringkasan untuk Kasus 1: "Dari 15 pesanan berturut-turut (ilustrasi), median waktu kirim 6 hari, 13 pesanan selesai dalam 9 hari, dan tiga yang terlama semuanya warna khusus. Data belum cukup untuk memastikan penyebab. Usul: janji kirim warna standar dan khusus dipisah, takaran dicatat, dan data dicek lagi setelah dua bulan."

Sebagai orang yang terbiasa mendelegasikan, kamu bisa menyerahkan pencatatan dan perhitungan. Yang tidak boleh diserahkan adalah tiga pertanyaan: definisinya apa, datanya lengkap atau tidak, dan sebarannya bagaimana.

### Kapan angka belum boleh dipercaya

Sebelum memutuskan, ajukan lima pertanyaan kepada siapa pun yang membawa angka, termasuk dirimu sendiri:

- **Siapa yang tidak masuk data?** Pesanan yang dibatalkan, pelanggan yang tidak membalas, dan lilin yang langsung dilelehkan ulang sering tidak tercatat.
- **Apakah cara mencatat berubah di tengah jalan?** Lonjakan keluhan bisa terjadi karena baru ada nomor keluhan, bukan karena mutu turun.
- **Apakah orang yang mencatat punya kepentingan?** Kalau bonus bergantung pada angka cacat rendah, sebagian cacat bisa "hilang".
- **Apakah periodenya mewakili?** Dua minggu sepi tidak menggambarkan musim ramai.
- **Apakah angkanya bisa ditelusuri ke catatan asli?** Ambil tiga baris acak dan cocokkan dengan nota.

Pertanyaan ini tidak memerlukan rumus, tetapi sering mengubah kesimpulan lebih banyak daripada rumus mana pun. Ajukan dengan nada ingin memperbaiki pencatatan, bukan mencurigai orang.

### Ritme yang bisa dijalankan

Ringkasan data paling berguna kalau berulang. Untuk usaha kecil, satu lembar per bulan yang dibahas 30 menit sudah cukup: tiga sampai lima ukuran dengan definisi tetap, grafik garis 12 bulan terakhir bila sudah ada, dan catatan kejadian khusus. Lebih baik sedikit ukuran yang benar-benar diisi daripada dua puluh ukuran yang ditinggalkan pada minggu ketiga. Setiap ukuran perlu satu penanggung jawab. Tinjau tiap tiga bulan, lalu hapus ukuran yang tidak pernah mengubah keputusan apa pun.

## 1.11 Kesalahan Umum

- **Hanya melaporkan mean.** Selalu sertakan median atau ukuran sebaran, dan n.
- **Merata-ratakan persentase** dari kelompok yang ukurannya berbeda. Hitung dari total.
- **Merata-ratakan kode atau label** seperti nomor produk.
- **Mengisi data kosong dengan nol** tanpa sadar.
- **Menghapus outlier** supaya angka rapi, tanpa memberi tahu.
- **Menyimpulkan sebab dari ringkasan.** Dua hal bergerak bersama belum berarti satu menyebabkan yang lain (bab 10).
- **Membandingkan periode yang tidak setara**, misalnya bulan dengan hari raya melawan bulan biasa.
- **Terlalu banyak desimal.** Menulis "7,0000 hari" dari 15 catatan memberi kesan presisi palsu.
- **Menganggap data kecil sebagai bukti kuat.** Lima pesanan bisa memberi petunjuk, bukan kepastian.
- **Mengumpulkan data tanpa pertanyaan**, lalu tim kelelahan mencatat dan berhenti.

## Rangkuman

- Statistik deskriptif merangkum data yang ada; inferensi menarik kesimpulan lebih luas dan butuh teori peluang.
- Mulai dari keputusan, lalu tentukan unit observasi, variabel, dan definisi operasional.
- Jenis data (nominal, ordinal, diskrit, kontinu; cross-section, time series, panel) menentukan ringkasan yang boleh.
- Mean cocok untuk total tetapi sensitif terhadap nilai ekstrem; median menggambarkan nilai khas pada data miring; modus untuk kategori.
- Sebaran (range, IQR, standard deviation, CV) sering lebih penting daripada pusat.
- Persentil berguna untuk menetapkan janji layanan.
- Outlier diselidiki, bukan otomatis dibuang.
- Grafik jujur punya sumbu yang benar, pembanding, satuan, periode, dan n.
- Selalu lihat bentuk data sebelum percaya pada angka ringkasan.

## Glosarium

| Istilah | Arti singkat |
|---|---|
| Unit observasi | Hal yang diwakili satu baris data |
| Variabel | Ciri yang dicatat pada tiap unit |
| Data kategorik | Data golongan (nominal atau ordinal) |
| Data numerik | Data besaran (diskrit atau kontinu) |
| Time series | Data berurutan menurut waktu |
| Populasi, sampel | Seluruh unit yang ditanyakan, dan bagian yang diamati |
| Definisi operasional | Aturan tertulis cara mengukur |
| Mean | Jumlah dibagi banyaknya |
| Median | Nilai tengah data terurut |
| Modus | Nilai paling sering muncul |
| Weighted mean | Rata-rata dengan bobot |
| IQR | Q3 dikurangi Q1 |
| Variance | Rata-rata kuadrat penyimpangan |
| Standard deviation | Akar dari variance |
| Coefficient of variation | Standard deviation dibagi mean |
| Skewed | Sebaran dengan ekor lebih panjang di satu sisi |
| Persentil | Batas di bawah mana sekian persen data berada |
| Outlier | Nilai yang jauh dari kelompoknya |

## Soal Latihan

### Bagian A: Konsep

**A1.** Tentukan jenis data (nominal, ordinal, diskrit, kontinu) untuk: (a) nomor nota, (b) suhu lelehan, (c) jumlah lilin retak per batch, (d) ukuran kemasan "kecil, sedang, besar", (e) saluran penjualan.

**A2.** Mengapa mean bisa menyesatkan pada data nilai pesanan? Kapan mean tetap berguna untuk data yang sama?

**A3.** Dua pemasok punya rata-rata waktu kirim 5 hari. Informasi apa lagi yang kamu minta sebelum memilih, dan mengapa?

**A4.** Sebutkan tiga cara grafik bisa menyesatkan tanpa satu pun angkanya palsu.

**A5.** Tulis definisi operasional untuk "lilin cacat" dan "pesanan terlambat" yang bisa dipakai dua orang berbeda dengan hasil sama.

### Bagian B: Hitungan

**B1.** Data waktu pengerjaan (hari): 2, 3, 5, 8, 12. Hitung mean, median, variance sampel, standard deviation, dan CV.

**B2.** Nilai pesanan (ribu rupiah): 200, 250, 300, 300, 350, 400, 2.300. Hitung mean, median, dan modus. Ukuran mana yang menggambarkan pesanan khas?

**B3.** Cacat pada tiga batch: batch 1 ada 6 cacat dari 50 lilin, batch 2 ada 8 dari 400, batch 3 ada 6 dari 150. Hitung tingkat cacat tiap batch, rata-rata sederhana ketiganya, dan tingkat cacat gabungan. Jelaskan bedanya.

**B4.** Untuk data 15 lama pengerjaan di bab ini, berapa persen pesanan yang selesai dalam 7 hari atau kurang? Berapa batas atas outlier kalau IQR dihitung dari Q1 = 5 dan Q3 = 8, dan data mana yang melewatinya?

**B5.** Penjualan bulan lalu Rp 50.000.000 dan bulan ini Rp 53.000.000. Seseorang membuat diagram batang dengan sumbu mulai dari Rp 49.000.000. Berapa kenaikan sebenarnya, dan berapa kali lipat tinggi batang kedua dibanding batang pertama pada grafik itu?

### Bagian C: Kasus

**C1. "Kepuasan rata-rata 4,0".** Studio Kanvas (fiktif) menerima skor kepuasan 1 sampai 5 dari 20 klien: skor 5 sebanyak 12 orang, skor 4 sebanyak 2, skor 3 tidak ada, skor 2 sebanyak 6. Hitung mean dan median. Apa yang hilang kalau hanya mean yang dilaporkan, dan apa tindakanmu?

**C2. "Supplier baru lebih baik".** Seorang teman pengusaha (fiktif) berkata sejak ganti supplier, jumlah lilin cacat turun dari 40 menjadi 24 per bulan. Produksi bulan sebelumnya 2.000 lilin, bulan sesudahnya 1.000 lilin. Hitung tingkat cacatnya. Apa kesimpulanmu, dan data apa yang kamu minta?

## Tugas Lapangan: Catatan Pertama yang Rapi

Tujuannya mendapat minimal 30 baris data nyata tentang satu proses di salah satu usahamu. Kalau belum memungkinkan, mulai dulu pencatatannya dan kerjakan analisisnya dengan data yang sudah terkumpul.

> Bicarakan dulu dengan ayahmu atau timmu. Jelaskan bahwa yang diukur adalah proses, bukan orang. Catatan yang dirasa sebagai alat mencari kesalahan cenderung diisi asal-asalan.

### Langkah 1: Pilih satu pertanyaan

Contoh: berapa lama pesanan sampai terkirim, berapa berat lilin hasil cetak, atau berapa lama tiket klien diselesaikan.

### Langkah 2: Tulis definisi dan buat lembar catat

Maksimal enam kolom. Tulis definisi tiap kolom di baris paling atas atau sheet terpisah, dan tentukan siapa yang mengisi serta kapan.

| Kolom | Definisi | Pengisi | Waktu pengisian |
|---|---|---|---|
| | | | |

### Langkah 3: Kumpulkan dan periksa

Jalankan pemeriksaan di 1.3: jumlah baris, minimum, maksimum, duplikat, kosong, dan konsistensi kategori.

### Langkah 4: Ringkas satu halaman

Sertakan n, periode, mean, median, standard deviation, persentil ke-90, satu histogram atau box plot, daftar outlier beserta penjelasannya, dan satu usulan tindakan. Ikuti format di 1.10.

### Langkah 5: Simpan

Data ini bisa dipakai lagi untuk distribusi (bab 3), sampling (bab 4), dan proyek forecasting matkul ini. Teruskan pencatatannya.

Kirim lembar data (boleh disamarkan) dan ringkasanmu kepada Claude sebagai dosen untuk dinilai.

## Bacaan Lanjutan

- David R. Anderson dkk., *Statistics for Business and Economics*. Bab-bab awalnya membahas statistik deskriptif dengan contoh bisnis.
- Charles Wheelan, *Naked Statistics*. Penjelasan intuitif yang enak dibaca.
- Darrell Huff, *How to Lie with Statistics*. Buku tipis dan lama tentang cara angka dan grafik menyesatkan.
- Edward R. Tufte, *The Visual Display of Quantitative Information*. Rujukan klasik tentang grafik yang jujur.

Di bab berikutnya kamu akan belajar bahasa ketidakpastian: probabilitas, peluang bersyarat, dan teorema Bayes, yang menjadi dasar semua kesimpulan yang melampaui data di tanganmu.
