# Bab 2. Peramalan Permintaan

> OPS3 Supply Chain, Persediaan, dan Perencanaan. Melanjutkan bab 1. Kalau kamu sudah membaca C07 bab 8, kamu sudah kenal moving average, exponential smoothing, dan indeks musiman. Di sini kita membahasnya lebih dalam: dari data mentah sampai angka yang dipakai untuk memesan. Siapkan spreadsheet.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menyiapkan data permintaan yang layak diramal, termasuk memisahkan permintaan dari penjualan dan menandai kejadian luar biasa.
2. Mengenali level, tren, musiman, dan acak dalam data.
3. Menghitung moving average, exponential smoothing, metode Holt untuk tren, dan indeks musiman.
4. Mengukur kesalahan dengan bias, MAD, RMSE, MAPE, WAPE, dan tracking signal, lalu memilih metode dengan uji yang jujur.
5. Menangani permintaan yang jarang dan bergumpal.
6. Menggabungkan hitungan dengan pengetahuan lapangan, dan memeriksa apakah penyesuaian manusia benar-benar membantu.

Kalau di akhir bab kamu bisa berkata "perkiraan bulan depan sekitar sekian, biasanya meleset sekian, dan alasan saya mengubahnya adalah ini", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Alokasikan dua minggu. Jangan hanya membaca rumus. Ketik data contoh ke spreadsheet dan buat sendiri kolom perkiraan dan kesalahannya, lalu cocokkan dengan tabel di bab ini. Kalau hasilmu berbeda, periksa dulu dua sumber kesalahan yang paling umum: baris yang tergeser satu periode, dan nilai awal yang berbeda.

Semua data di bab ini **angka ilustrasi terpisah**, tidak terkait dengan laporan keuangan Pelita Jaya dan bukan data usahamu. Pelita Jaya adalah usaha fiktif.

## 2.1 Mengapa Meramal, dan Untuk Keputusan Apa

Di bab 1 kamu melihat bahwa waktu yang diminta pelanggan sering lebih pendek daripada lead time rantai. Sebagian pekerjaan harus dilakukan sebelum pesanan datang. Untuk itu kamu butuh dugaan yang terstruktur tentang permintaan: **peramalan** (forecasting).

Mulai dari keputusannya, bukan dari metodenya. Keputusan yang berbeda butuh ramalan yang berbeda.

| Keputusan | Jangka ke depan | Tingkat rincian | Contoh |
|---|---|---|---|
| Memesan bahan | Sepanjang lead time | Per bahan | Parafin dua minggu ke depan |
| Jadwal cetak mingguan | Satu sampai empat minggu | Per produk | Lilin putih ukuran kecil |
| Persiapan musim ramai | Tiga sampai enam bulan | Per kelompok produk | Total lilin warna |
| Rencana kapasitas | Setahun atau lebih | Total | Perlu cetakan tambahan? |

Tiga sifat yang hampir selalu berlaku, seperti di C07: ramalan pasti meleset, ramalan gabungan lebih akurat daripada per varian, dan ramalan dekat lebih akurat daripada yang jauh. Dari sini muncul tiga siasat praktis. Pertama, selalu sertakan ukuran melesetnya. Kedua, ramalkan pada tingkat setinggi yang masih berguna, lalu bagi ke varian. Ketiga, pendekkan lead time, karena itu memperpendek jarak yang harus ditebak.

## 2.2 Data yang Layak Diramal

Metode paling canggih tidak bisa memperbaiki data yang salah. Bagian ini membosankan dan paling penting.

### Permintaan bukan penjualan

**Penjualan** adalah yang berhasil dikirim. **Permintaan** adalah yang diinginkan pelanggan. Keduanya berbeda saat stok habis. Data yang terpotong seperti ini disebut **censored demand**. Kalau kamu meramal dari penjualan saat sering kehabisan, ramalanmu rendah, stokmu rendah, dan kamu makin sering kehabisan.

Cara praktisnya: buat kolom "diminta" dan "dikirim". Catat juga pesanan yang ditolak, dikurangi, atau diganti barang lain.

### Tanggal yang dipakai

Pilih satu: tanggal pesanan masuk, tanggal diminta dikirim, atau tanggal terkirim. Untuk meramal permintaan, tanggal **diminta dikirim** biasanya paling berguna. Jangan mencampur.

### Kejadian luar biasa

Pesanan sekali seumur hidup, promo, kebakaran pasar, atau pemadaman panjang yang membuat lilin laris adalah kejadian yang mengganggu pola. Jangan menghapusnya diam-diam. Beri tanda, tulis alasannya, dan putuskan: apakah kejadian itu akan berulang? Kalau tidak, ganti dengan nilai wajar untuk keperluan hitungan, sambil menyimpan nilai aslinya.

| Bulan | Diminta | Catatan | Dipakai untuk hitungan |
|---|---|---|---|
| Mei | 5.100 | Normal | 5.100 |
| Juni | 9.800 | Pesanan sekali dari panitia 4.500 | 5.300 |
| Juli | 4.200 (terkirim) | Stok habis, ditolak sekitar 900 | 5.100 |

### Satuan

Batang, lusin, kilogram, atau rupiah? Untuk operasi, pakai satuan fisik. Rupiah berubah karena harga, bukan karena permintaan. Kalau varian banyak, kelompokkan dengan satuan setara, misalnya kilogram lilin.

### Kalender

Jumlah hari kerja tiap bulan tidak sama. Pertimbangkan permintaan per hari kerja kalau selisihnya besar. Hari raya yang mengikuti kalender Hijriah atau Imlek bergeser di kalender Masehi, jadi "April tahun lalu" belum tentu sebanding dengan April tahun ini. Tandai posisi setiap hari raya di data, misalnya "4 minggu sebelum Lebaran", dan cek kalender tahun yang direncanakan.

## 2.3 Membaca Pola

Sebelum menghitung, **gambar grafiknya**. Mata manusia cepat melihat pola yang tidak terlihat di tabel.

Deret waktu (time series) biasanya bisa dipandang sebagai gabungan beberapa unsur:

| Unsur | Arti | Contoh |
|---|---|---|
| Level | Tingkat dasar saat ini | Sekitar 5.000 batang per bulan |
| Tren | Kecenderungan naik atau turun | Naik rata-rata 130 batang per bulan |
| Musiman | Pola berulang dalam periode tetap | Kuartal 2 selalu tinggi |
| Siklus | Naik turun panjang tanpa periode tetap | Kondisi ekonomi |
| Acak | Sisanya, tidak bisa diramal | Pelanggan datang tiba-tiba |

Bagian acak tidak bisa dihapus dengan metode apa pun. Metode yang baik menangkap pola dan **tidak** mengejar acak. Kalau sebuah model menjelaskan setiap naik turun masa lalu, curigai **overfitting**: ia menghafal kebetulan.

Tabel pemilihan awal:

| Pola data | Metode awal yang layak dicoba |
|---|---|
| Datar | Moving average atau exponential smoothing |
| Ada tren | Holt |
| Ada musiman | Indeks musiman atau Holt-Winters |
| Sering nol | Croston atau kebijakan berbasis pesanan |

## 2.4 Pembanding Dasar: Naive

**Naive forecast** memakai nilai terakhir sebagai perkiraan periode berikutnya. **Seasonal naive** memakai nilai periode yang sama satu siklus sebelumnya, misalnya kuartal 2 tahun lalu untuk kuartal 2 tahun ini.

Metode ini hampir tanpa biaya. Fungsinya sebagai **pembanding** (benchmark). Metode apa pun yang lebih rumit harus mengalahkannya secara jelas. Kalau tidak, pakai yang sederhana.

## 2.5 Moving Average

Data contoh bab ini adalah permintaan lilin putih per bulan, Januari sampai Desember (angka ilustrasi terpisah):

| Bulan | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Batang | 4.200 | 4.400 | 4.100 | 4.600 | 4.800 | 4.700 | 5.000 | 5.200 | 5.100 | 5.400 | 5.600 | 5.500 |

**Moving average** n periode adalah rata-rata n data terakhir.

```
F(t+1) = [A(t) + A(t-1) + ... + A(t-n+1)] / n
```

Contoh MA 3 untuk bulan 7:

```
F7 = (4.600 + 4.800 + 4.700) / 3 = 4.700
```

| Bulan | Aktual | MA 3 | Kesalahan | MA 6 | Kesalahan |
|---|---|---|---|---|---|
| 7 | 5.000 | 4.700,0 | 300,0 | 4.466,7 | 533,3 |
| 8 | 5.200 | 4.833,3 | 366,7 | 4.600,0 | 600,0 |
| 9 | 5.100 | 4.966,7 | 133,3 | 4.733,3 | 366,7 |
| 10 | 5.400 | 5.100,0 | 300,0 | 4.900,0 | 500,0 |
| 11 | 5.600 | 5.233,3 | 366,7 | 5.033,3 | 566,7 |
| 12 | 5.500 | 5.366,7 | 133,3 | 5.166,7 | 333,3 |

Perkiraan bulan 13 dengan MA 3 adalah (5.400 + 5.600 + 5.500) / 3 = 5.500.

Lihat tanda kesalahannya: semuanya positif. Ramalan selalu terlalu rendah. Ini ciri khas perata terhadap data yang sedang naik. Makin besar n, makin halus tetapi makin tertinggal. MA 6 tertinggal hampir dua kali MA 3.

Aturan memilih n:

- n kecil: cepat mengikuti perubahan, tetapi ikut terbawa acak.
- n besar: stabil, tetapi lambat.
- Kalau ada musiman, n sepanjang satu siklus (12 bulan) akan meratakan musimnya. Itu berguna untuk melihat tren, tetapi buruk untuk meramal bulan tertentu.

**Weighted moving average** memberi bobot lebih besar pada data terbaru. Contoh dengan bobot 0,5, 0,3, 0,2 untuk bulan 13:

```
F13 = 0,5 x 5.500 + 0,3 x 5.600 + 0,2 x 5.400 = 5.510
```

## 2.6 Exponential Smoothing

**Simple exponential smoothing** memperbarui perkiraan dengan sebagian dari kesalahan terakhir.

```
F(t+1) = F(t) + alpha x (A(t) - F(t))
atau
F(t+1) = alpha x A(t) + (1 - alpha) x F(t)
```

Kalau bentuk kedua diuraikan terus, data lama mendapat bobot alpha x (1 - alpha), lalu alpha x (1 - alpha) kuadrat, dan seterusnya. Bobotnya mengecil secara eksponensial, itulah asal namanya. Semua data ikut, tetapi yang baru lebih berpengaruh.

Kamu hanya perlu menyimpan satu angka (perkiraan terakhir), sehingga cocok untuk ratusan produk.

### Memilih alpha

| Alpha | Sifat | Cocok untuk |
|---|---|---|
| 0,1 sampai 0,2 | Tenang | Permintaan datar dan banyak acaknya |
| 0,3 sampai 0,5 | Cepat bereaksi | Level sering bergeser |
| Mendekati 1 | Hampir sama dengan naive | Jarang layak |

Jangan memilih alpha dengan perasaan. Coba beberapa nilai pada data lama dan bandingkan kesalahannya.

### Nilai awal

Perkiraan pertama belum ada. Pilihan umum: pakai aktual pertama, atau rata-rata beberapa periode awal. Pengaruhnya memudar seiring waktu, tetapi masih terasa kalau datanya pendek dan alpha kecil. Catat pilihanmu.

### Hasil pada data contoh

Dengan F1 = 4.200:

| Bulan | Aktual | ES alpha 0,2 | Kesalahan | ES alpha 0,5 | Kesalahan |
|---|---|---|---|---|---|
| 7 | 5.000 | 4.453,3 | 546,7 | 4.650,0 | 350,0 |
| 8 | 5.200 | 4.562,7 | 637,3 | 4.825,0 | 375,0 |
| 9 | 5.100 | 4.690,1 | 409,9 | 5.012,5 | 87,5 |
| 10 | 5.400 | 4.772,1 | 627,9 | 5.056,2 | 343,8 |
| 11 | 5.600 | 4.897,7 | 702,3 | 5.228,1 | 371,9 |
| 12 | 5.500 | 5.038,2 | 461,8 | 5.414,1 | 85,9 |

Perkiraan bulan 13: alpha 0,2 memberi 5.130,5 dan alpha 0,5 memberi 5.457. Keduanya kemungkinan terlalu rendah, karena tren tidak ditangani. Alpha yang lebih besar mengurangi ketertinggalan, tetapi tidak menghilangkannya.

## 2.7 Tren: Metode Holt

**Metode Holt** (double exponential smoothing) menyimpan dua angka: **level** (L) dan **tren** (T), masing-masing diperbarui dengan bobot sendiri.

```
F(t)  = L(t-1) + T(t-1)
L(t)  = alpha x A(t) + (1 - alpha) x F(t)
T(t)  = beta x [L(t) - L(t-1)] + (1 - beta) x T(t-1)
h periode ke depan: F(t+h) = L(t) + h x T(t)
```

Contoh dengan alpha 0,3 dan beta 0,2. Nilai awal: L1 = 4.200 dan T1 = 150 (perkiraan kasar dari kenaikan rata-rata beberapa bulan pertama).

Langkah bulan 2:

```
F2 = 4.200 + 150 = 4.350
L2 = 0,3 x 4.400 + 0,7 x 4.350 = 4.365
T2 = 0,2 x (4.365 - 4.200) + 0,8 x 150 = 153
```

| Bulan | Aktual | Perkiraan | Kesalahan | Level | Tren |
|---|---|---|---|---|---|
| 2 | 4.400 | 4.350,0 | 50,0 | 4.365,0 | 153,0 |
| 3 | 4.100 | 4.518,0 | -418,0 | 4.392,6 | 127,9 |
| 4 | 4.600 | 4.520,5 | 79,5 | 4.544,4 | 132,7 |
| 5 | 4.800 | 4.677,1 | 122,9 | 4.713,9 | 140,1 |
| 6 | 4.700 | 4.854,0 | -154,0 | 4.807,8 | 130,8 |
| 7 | 5.000 | 4.938,6 | 61,4 | 4.957,0 | 134,5 |
| 8 | 5.200 | 5.091,5 | 108,5 | 5.124,1 | 141,0 |
| 9 | 5.100 | 5.265,1 | -165,1 | 5.215,6 | 131,1 |
| 10 | 5.400 | 5.346,7 | 53,3 | 5.362,7 | 134,3 |
| 11 | 5.600 | 5.497,0 | 103,0 | 5.527,9 | 140,5 |
| 12 | 5.500 | 5.668,4 | -168,4 | 5.617,9 | 130,4 |

Perkiraan bulan 13 = 5.617,9 + 130,4 = 5.748,3. Untuk bulan 15 (tiga bulan ke depan) = 5.617,9 + 3 x 130,4 = sekitar 6.009.

Kesalahannya sekarang bergantian tanda. Itu yang kita cari: tidak ada kecenderungan sistematis.

Hati-hati dengan tren jauh ke depan. Tren linear yang diteruskan 18 bulan menganggap pertumbuhan tidak pernah berhenti. Varian **damped trend** mengecilkan tren secara bertahap dan sering lebih masuk akal untuk jarak jauh.

## 2.8 Musiman

Musiman adalah pola yang berulang pada jarak tetap. Untuk lilin, sumbernya bisa hari raya, musim acara, atau musim hujan yang disertai pemadaman. Jangan menganggap ada sebelum datamu menunjukkannya, minimal dari dua atau tiga siklus.

Data contoh tiga tahun per kuartal (angka ilustrasi terpisah):

| Tahun | K1 | K2 | K3 | K4 |
|---|---|---|---|---|
| 1 | 12.000 | 15.600 | 10.400 | 14.000 |
| 2 | 13.000 | 17.000 | 11.200 | 15.200 |
| 3 | 14.000 | 18.400 | 12.000 | 16.400 |

Kuartal dipakai supaya hitungan ringkas. Di usaha nyata dengan hari raya bergeser, data mingguan dengan penanda kalender lebih akurat.

### Mengapa rata-rata biasa bisa menyesatkan

Cara sederhana (rata-rata tiap kuartal dibagi rata-rata seluruhnya) sudah dikenalkan di C07. Kalau data punya tren, cara itu sedikit bias: kuartal akhir tahun tampak lebih tinggi hanya karena terjadi belakangan. Cara yang lebih baik adalah **ratio to moving average**.

### Langkah 1: centered moving average

Rata-rata 4 kuartal jatuh di antara dua kuartal. Untuk memusatkannya, rata-ratakan lagi dua rata-rata yang berurutan. Ringkasnya:

```
CMA(t) = [0,5 x A(t-2) + A(t-1) + A(t) + A(t+1) + 0,5 x A(t+2)] / 4
```

Untuk tahun 1 K3:

```
CMA = (0,5 x 12.000 + 15.600 + 10.400 + 14.000 + 0,5 x 13.000) / 4 = 13.125
Rasio = 10.400 / 13.125 = 0,792
```

### Langkah 2: rasio tiap kuartal

| Periode | Aktual | CMA | Rasio |
|---|---|---|---|
| T1 K3 | 10.400 | 13.125 | 0,792 |
| T1 K4 | 14.000 | 13.425 | 1,043 |
| T2 K1 | 13.000 | 13.700 | 0,949 |
| T2 K2 | 17.000 | 13.950 | 1,219 |
| T2 K3 | 11.200 | 14.225 | 0,787 |
| T2 K4 | 15.200 | 14.525 | 1,046 |
| T3 K1 | 14.000 | 14.800 | 0,946 |
| T3 K2 | 18.400 | 15.050 | 1,223 |

### Langkah 3: rata-rata dan normalisasi

Rata-ratakan rasio per kuartal, lalu sesuaikan agar jumlah keempat indeks tepat 4. Jumlah rata-rata rasio adalah sekitar 4,0026, sehingga koreksinya sangat kecil.

| Kuartal | Indeks |
|---|---|
| K1 | 0,947 |
| K2 | 1,220 |
| K3 | 0,789 |
| K4 | 1,044 |

Artinya permintaan K2 biasanya 22% di atas rata-rata, K3 sekitar 21% di bawah.

### Langkah 4: hilangkan musim

**Deseasonalize** berarti membagi aktual dengan indeksnya, sehingga tersisa level dan tren.

```
Data tanpa musim = aktual / indeks
T1 K1 = 12.000 / 0,947 = sekitar 12.674
```

| Periode (t) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tanpa musim | 12.674 | 12.789 | 13.175 | 13.410 | 13.730 | 13.936 | 14.189 | 14.560 | 14.786 | 15.084 | 15.202 | 15.709 |

Deretnya sekarang naik cukup mulus.

### Langkah 5: ramalkan tren, lalu pasang kembali musimnya

Tarik garis regresi linear pada data tanpa musim (di spreadsheet: fungsi SLOPE dan INTERCEPT, atau FORECAST.LINEAR; regresi sudah dibahas di C05). Hasilnya:

```
Tren(t) = 12.329 + 273 x t
Perkiraan(t) = Tren(t) x indeks kuartal
```

| Tahun 4 | t | Tren | Indeks | Perkiraan |
|---|---|---|---|---|
| K1 | 13 | 15.878 | 0,947 | 15.034 |
| K2 | 14 | 16.152 | 1,220 | 19.702 |
| K3 | 15 | 16.425 | 0,789 | 12.965 |
| K4 | 16 | 16.698 | 1,044 | 17.432 |
| **Total** | | | | **65.133** |

Bandingkan dengan total tahun 3 sebesar 60.800. Pertumbuhan sekitar 7% itu berasal dari tren yang diteruskan. Tanyakan apakah masih masuk akal: pelanggan baru, pesaing, kapasitas.

### Holt-Winters secara ringkas

**Holt-Winters** menambahkan komponen ketiga, indeks musiman, yang ikut diperbarui. Versi perkalian (multiplicative):

```
F(t)  = (L + T) x S
L baru = alpha x (A / S) + (1 - alpha) x (L + T)
T baru = beta x (L baru - L) + (1 - beta) x T
S baru = gamma x (A / L baru) + (1 - gamma) x S
```

Contoh satu langkah: L = 14.800, T = 200, S kuartal ini 0,95, alpha 0,3, beta 0,1, gamma 0,2, aktual 14.300.

```
F = (14.800 + 200) x 0,95 = 14.250
L baru = 0,3 x 14.300 / 0,95 + 0,7 x 15.000 = sekitar 15.016
T baru = 0,1 x (15.016 - 14.800) + 0,9 x 200 = sekitar 201,6
S baru = 0,2 x 14.300 / 15.016 + 0,8 x 0,95 = sekitar 0,950
```

Spreadsheet menyediakan FORECAST.ETS yang memakai keluarga metode ini. Fungsinya tersedia di beberapa aplikasi spreadsheet, jadi cek di versimu. Jangan memakainya sebagai kotak hitam: bandingkan selalu dengan naive.

Musiman **aditif** dipakai kalau kenaikan musimnya kurang lebih tetap dalam jumlah batang. **Perkalian** dipakai kalau kenaikannya sebanding dengan level.

## 2.9 Mengukur Kesalahan

Kesalahan (error) = aktual dikurangi perkiraan. Positif berarti ramalan terlalu rendah.

| Ukuran | Rumus ringkas | Arti | Kelemahan |
|---|---|---|---|
| Bias (ME) | Rata-rata kesalahan | Arah meleset | Positif dan negatif saling meniadakan |
| MAD | Rata-rata nilai mutlak kesalahan | Besar meleset dalam batang | Tidak bisa dibandingkan antarproduk |
| MSE dan RMSE | Rata-rata kuadrat, lalu akar | Menghukum meleset besar lebih berat | Peka pada satu kejadian aneh |
| MAPE | Rata-rata (mutlak kesalahan / aktual) | Persen meleset | Tidak bisa dihitung saat aktual nol, membesar saat aktual kecil |
| WAPE | Jumlah mutlak kesalahan / jumlah aktual | Persen meleset tertimbang volume | Produk kecil tidak terlihat |
| Tracking signal | Jumlah kesalahan / MAD | Apakah bias sedang menumpuk | Butuh cukup periode |

### Perbandingan pada data bulanan, bulan 7 sampai 12

| Metode | Bias | MAD | RMSE | MAPE | Tracking signal |
|---|---|---|---|---|---|
| Naive | 133,3 | 200,0 | 216,0 | 3,8% | 4,0 |
| MA 3 | 266,7 | 266,7 | 284,1 | 5,0% | 6,0 |
| MA 6 | 483,3 | 483,3 | 493,5 | 9,1% | 6,0 |
| ES 0,2 | 564,3 | 564,3 | 573,6 | 10,6% | 6,0 |
| ES 0,5 | 269,0 | 269,0 | 298,5 | 5,1% | 6,0 |
| Holt 0,3 dan 0,2 | -1,2 | 109,9 | 118,7 | 2,1% | -0,1 |

Pelajaran penting: **naive mengalahkan MA dan ES** pada data ini. Itu sebabnya pembanding wajib ada. Holt menang karena cocok dengan pola trennya.

### Membaca tracking signal

Tracking signal mendekati nol berarti kesalahan bergantian. Nilai yang jauh dari nol, sering dipakai batas sekitar plus minus 4 sebagai pemicu pemeriksaan, berarti ramalan konsisten meleset ke satu arah. Batas itu kebiasaan, bukan hukum. Saat terlampaui, cari penyebabnya: tren baru, pelanggan baru, data keliru.

### Akurasi yang berguna

Jangan bertanya "apakah MAPE 10% bagus?" tanpa konteks. Bandingkan dengan naive pada produk yang sama. Rasio MAD metode terhadap MAD naive adalah gagasan di balik ukuran **MASE**: di bawah 1 berarti lebih baik dari naive. Pada tabel di atas, rasio Holt sekitar 0,55.

## 2.10 Menguji dengan Jujur

Menilai metode pada data yang dipakai untuk menyetelnya terlalu murah hati. Gunakan **holdout**:

1. Bagi data menjadi periode latihan dan periode uji.
2. Pilih parameter (alpha, beta) hanya dari periode latihan.
3. Ramalkan periode uji, satu langkah demi satu, sambil memperbarui model.
4. Bandingkan kesalahan dengan naive di periode uji yang sama.

Lebih baik lagi, ulangi dengan titik potong berbeda (**rolling origin**).

Perlu diakui: contoh Holt di 2.7 memakai parameter dan nilai awal yang dipilih untuk ilustrasi, dan diuji pada data yang sama yang kamu lihat. Dengan data 12 bulan, kemenangannya belum membuktikan banyak. Kumpulkan data dan uji ulang.

Cocokkan juga jarak uji dengan jarak keputusan. Kalau kamu memesan sumbu dua minggu sebelumnya, uji ramalan dua minggu ke depan, bukan satu minggu.

## 2.11 Permintaan Jarang dan Bergumpal

Sebagian produk, misalnya lilin warna khusus, lama tidak ada pesanan lalu datang banyak sekaligus. Ini **intermittent demand**. Moving average di sini menyesatkan: setelah pesanan besar ramalan naik, setelah lama kosong turun, padahal polanya tidak berubah.

Data ilustrasi 12 bulan:

| Bulan | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Batang | 0 | 0 | 300 | 0 | 0 | 0 | 250 | 0 | 400 | 0 | 0 | 350 |

**Metode Croston** meramal dua hal terpisah dengan smoothing: ukuran pesanan (z) dan jarak antarpesanan (p). Perkiraan rata-rata per periode = z / p. Keduanya hanya diperbarui saat ada pesanan.

Dengan alpha 0,2 dan nilai awal dari pesanan pertama (z = 300, p = 3):

| Pesanan di bulan | Ukuran | Jarak | z | p | z / p |
|---|---|---|---|---|---|
| 3 | 300 | 3 | 300 | 3,00 | 100,0 |
| 7 | 250 | 4 | 290,0 | 3,20 | 90,6 |
| 9 | 400 | 2 | 312,0 | 2,96 | 105,4 |
| 12 | 350 | 3 | 319,6 | 2,97 | 107,7 |

Hasilnya sekitar 108 batang per bulan. Angka ini **bukan** berarti akan ada pesanan 108 batang bulan depan. Kenyataannya nol atau sekitar 320. Untuk produk seperti ini, keputusan yang lebih baik sering berupa kebijakan: dibuat hanya berdasarkan pesanan, simpan bahan yang bisa dipakai bersama, minta uang muka, dan janjikan lead time yang jujur.

## 2.12 Menggabungkan Angka dan Pengetahuan

Model hanya tahu masa lalu. Orang tahu rencana: toko langganan membuka cabang, panitia akan memesan, pesaing tutup. Penyesuaian manusia berharga, asal diperiksa.

### Catat penyesuaian

| Periode | Angka model | Penyesuaian | Alasan | Siapa | Aktual |
|---|---|---|---|---|---|
| Bulan 13 | 5.750 | +500 | Pesanan acara sudah dikonfirmasi lisan | Dina | (diisi nanti) |

### Forecast value added

**Forecast value added** (FVA) membandingkan kesalahan di tiap tahap: naive, model, lalu angka setelah disesuaikan. Kalau angka setelah disesuaikan lebih buruk daripada model selama beberapa bulan, penyesuaian itu lebih banyak memasukkan harapan daripada informasi.

Contoh ilustrasi: aktual 6.100, naive 5.500, model 5.750, setelah disesuaikan 6.250. Kesalahan mutlak: 600, 350, 150. Penyesuaian bulan ini membantu. Satu bulan belum membuktikan apa pun.

### Pisahkan tiga angka

- **Ramalan**: yang paling mungkin terjadi.
- **Target**: yang ingin dicapai.
- **Rencana stok**: ramalan ditambah cadangan untuk ketidakpastian.

Kalau ketiganya dicampur, target penjualan yang optimistis berubah menjadi tumpukan stok. Hindari juga kebalikannya: orang produksi menurunkan angka supaya tidak disalahkan.

### Pertemuan bulanan 30 menit

Versi kecil dari proses yang di perusahaan besar disebut **S&OP** (sales and operations planning):

1. Aktual bulan lalu dibanding ramalan. Mengapa meleset?
2. Informasi baru dari pelanggan.
3. Angka model, lalu penyesuaian dengan alasan.
4. Implikasi ke bahan, kapasitas, dan kas.
5. Satu keputusan dan penanggung jawabnya.

Di usaha keluarga, pertemuan ini juga cara halus memindahkan pengetahuan ayahmu ke catatan: minta ia menjelaskan alasan angkanya, lalu tulis.

## 2.13 Dari Kesalahan ke Cadangan

Ramalan tanpa ukuran meleset tidak lengkap. Kalau MAD ramalan bulanan 110 batang, rencana stok perlu memperhitungkannya. Sebagai pendekatan, untuk kesalahan yang menyebar mendekati distribusi normal, simpangan baku kira-kira 1,25 x MAD. Cara mengubahnya menjadi **safety stock** dibahas di bab 4. Untuk sekarang, simpan setiap kesalahan, karena itu bahan baku hitungan tersebut.

Biaya meleset ke atas dan ke bawah juga tidak sama. Lebih banyak lilin putih hanya menambah biaya simpan. Lebih banyak lilin edisi hari raya bisa tidak laku setelah hari raya. Jadi keputusan produksi boleh sengaja di atas atau di bawah ramalan, asalkan ramalannya sendiri tetap dicatat apa adanya.

## 2.14 Peramalan di Studio Kanvas

Studio Kanvas (fiktif) meramal jam kerja yang akan diminta klien pemeliharaan dan jumlah permintaan dukungan. Metode yang sama berlaku, dengan catatan:

- Jumlah klien sedikit, jadi satu klien mengubah pola. Ramalkan per klien besar, sisanya digabung.
- Pekerjaan proyek lebih cocok dilihat dari daftar peluang (pipeline) dengan peluang jadi, misalnya proyek 200 jam dengan peluang 40% bernilai harapan 80 jam. Ingat, nilai harapan bukan kenyataan: proyek itu jadi 200 atau nol.
- Biaya layanan AI yang dibayar per pemakaian perlu diramal dari pemakaian, sedangkan harganya berubah, jadi cek yang terbaru sebelum membuat anggaran.

Kapasitas manusia tidak bisa disimpan seperti lilin. Jam kosong minggu ini hilang. Karena itu ramalan di usaha jasa terutama dipakai untuk keputusan menerima proyek, menyewa tenaga lepas, dan menjanjikan tanggal.

## 2.15 Meramal Total, Lalu Membaginya

Ramalan per varian kecil biasanya sangat bergoyang. Permintaan yang pindah dari ukuran kecil ke ukuran sedang membuat keduanya meleset, sementara totalnya tetap. Karena itu sering lebih baik meramal total kelompok, lalu membaginya dengan proporsi. Cara ini disebut **top-down**. Kebalikannya, meramal tiap varian lalu menjumlahkan, disebut **bottom-up**.

### Mengapa gabungan lebih stabil

Kalau dua produk punya kesalahan yang tidak saling berkaitan, masing-masing dengan simpangan baku 100 batang, simpangan baku totalnya bukan 200 melainkan:

```
akar (100 x 100 + 100 x 100) = sekitar 141 batang
```

Sebagian kesalahan saling meniadakan. Ini disebut **risk pooling**. Manfaatnya muncul kalau kesalahan tidak bergerak bersama. Kalau semua varian naik turun serentak, misalnya karena hari raya, manfaatnya jauh berkurang.

Gagasan yang sama menjelaskan mengapa menunda pewarnaan atau pengemasan membantu: kamu cukup meramal total lilin polos, yang lebih stabil, dan memutuskan warnanya belakangan.

### Membagi dengan proporsi

Contoh ilustrasi terpisah: total lilin putih bulan 13 diramalkan 5.750 batang. Proporsi tiga bulan terakhir:

| Ukuran | Proporsi | Ramalan (batang) |
|---|---|---|
| Kecil | 60% | 3.450 |
| Sedang | 25% | 1.440 |
| Besar | 15% | 860 |
| Total | 100% | 5.750 |

Angkanya dibulatkan. Periksa proporsi secara berkala, dan jangan memakai proporsi bulan biasa untuk musim ramai kalau komposisinya berubah.

## 2.16 Produk Baru, Promo, dan Perubahan Mendadak

Semua metode deret waktu menganggap masa depan mirip masa lalu. Ada tiga keadaan ketika anggapan itu gagal.

### Produk baru

Produk baru tidak punya data. Pilihan yang masuk akal:

- **Analogi**: pakai data produk yang mirip, misalnya warna baru diperlakukan seperti warna lama yang pembelinya serupa, lalu sesuaikan.
- **Uji kecil**: buat satu atau dua batch, titipkan di beberapa toko, ukur laju jualnya, baru putuskan volume.
- **Pesanan di muka**: tawarkan lebih dulu ke pelanggan besar, dengan uang muka bila wajar.

Tulis asumsinya secara terbuka, misalnya "diperkirakan 300 batang per bulan karena warna emas tahun lalu sekitar itu, keyakinan rendah". Tinjau tiap minggu pada bulan pertama. Siapkan juga aturan berhenti sebelum mulai: kalau setelah delapan minggu penjualan di bawah batas tertentu, produk tidak dibuat lagi.

### Promo dan perubahan harga

Promo sering hanya memindahkan pembelian dari minggu depan ke minggu ini. Ukur permintaan selama promo **dan** beberapa minggu sesudahnya. Contoh ilustrasi terpisah: permintaan biasa 1.000 batang per minggu. Minggu promo 1.600, lalu dua minggu berikutnya 800 dan 850.

```
Tambahan saat promo   = 1.600 - 1.000 = 600
Penurunan sesudahnya  = (1.000 - 800) + (1.000 - 850) = 350
Tambahan bersih       = 600 - 350 = 250 batang
```

Angka 600 terlihat mengesankan, tetapi tambahan bersihnya hanya 250. Bandingkan dengan potongan harga yang diberikan untuk seluruh 1.600 batang. Keputusan harga dibahas di C04 dan C06. Untuk peramalan, tandai minggu promo dan minggu sesudahnya supaya tidak mencemari level normal.

### Pergeseran permanen

Pelanggan besar datang atau pergi, pesaing tutup, atau kebiasaan berubah. Tanda-tandanya: tracking signal menumpuk dan kesalahan tidak kembali ke nol. Jangan menunggu model mengejar. Atur ulang level secara manual, tulis alasannya, dan lanjutkan dari sana. Sebaliknya, jangan mengatur ulang hanya karena satu minggu yang aneh. Tunggu beberapa titik data yang searah, atau konfirmasi dari pelanggan.

### Ramalan sebagai rentang

Untuk keputusan besar, sebutkan rentang, bukan satu angka: "sekitar 6.000, kemungkinan besar antara 5.200 dan 6.800". Rentang bisa disusun dari sebaran kesalahan masa lalu. Kalau delapan dari sepuluh kesalahan sebelumnya berada di antara minus 800 dan plus 800, rentang itu bisa dipakai sebagai perkiraan kasar, dengan catatan bahwa masa ramai biasanya lebih bergejolak. Orang yang menerima rentang akan bertanya apa yang terjadi di ujung bawah dan ujung atas, dan pertanyaan itu jauh lebih berguna daripada perdebatan soal angka tunggal.

## Contoh Terpandu: Dari Ramalan ke Kebutuhan Parafin

> Contoh fiktif, angka ilustrasi terpisah.

Ramalan baru berguna kalau berubah menjadi tindakan. Dina ingin tahu berapa parafin yang dibutuhkan bulan depan.

### Langkah 1: ambil ramalan produk jadi

Ramalan Holt untuk bulan 13 sekitar 5.750 batang.

### Langkah 2: kurangi stok jadi dan tambah cadangan

Misalkan stok lilin putih jadi saat ini 900 batang, dan usaha ingin menutup bulan dengan 600 batang.

```
Rencana produksi = ramalan + stok akhir yang diinginkan - stok awal
                 = 5.750 + 600 - 900 = 5.450 batang
```

### Langkah 3: ubah ke bahan

Daftar bahan per satuan produk disebut **bill of materials** (BOM). Misalkan satu batang memakai 0,08 kg parafin dan sekitar 3% bahan hilang dalam proses.

```
Parafin bersih = 5.450 x 0,08 = 436 kg
Parafin dibutuhkan = 436 / (1 - 0,03) = sekitar 449,5 kg
```

Angka takaran dan susut harus diukur di lantai produksimu. Jangan memakai angka contoh ini.

### Langkah 4: bandingkan dengan stok dan lead time

Stok parafin 150 kg. Kebutuhan yang belum tertutup sekitar 300 kg, belum termasuk cadangan bahan. Dengan 25 hari kerja sebulan, pemakaian rata-rata sekitar 18 kg per hari. Stok 150 kg cukup untuk sekitar 8 hari kerja. Lead time pemasok 5 hari, jadi pesanan harus dibuat dalam beberapa hari ke depan. Kapan tepatnya dan berapa sekali pesan dihitung di bab 4.

### Langkah 5: uji kalau ramalan meleset

| Skenario | Ramalan batang | Rencana produksi | Parafin (kg) |
|---|---|---|---|
| Rendah | 5.500 | 5.200 | 428,9 |
| Dasar | 5.750 | 5.450 | 449,5 |
| Tinggi | 6.000 | 5.700 | 470,1 |

Selisih antara skenario rendah dan tinggi sekitar 41 kg, atau kira-kira dua hari pemakaian. Kesimpulannya: untuk bulan ini, ketidakpastian ramalan bisa ditutup cadangan kecil. Untuk bulan menjelang hari raya, rentangnya akan jauh lebih lebar, dan keputusan pesan perlu dibuat lebih awal.

### Susunan spreadsheet

Buat satu lembar dengan kolom berikut, satu baris per periode per produk: periode, penanda kalender, diminta, dikirim, angka dipakai, ramalan naive, ramalan model, penyesuaian, alasan, ramalan akhir, kesalahan, kesalahan mutlak. Kolom kesalahan diisi setelah periode selesai. Parameter seperti alpha diletakkan di sel terpisah supaya mudah diubah. Jangan menimpa ramalan lama dengan angka baru, karena tanpa catatan asli kamu tidak bisa mengukur apa pun.

## Studi Kasus: Lilin Warna Menjelang Hari Raya

> Kasus fiktif, angka ilustrasi terpisah.

Pak Hasan selalu memperkirakan musim ramai dari ingatan. Tahun lalu ia membuat 6.000 batang lilin merah, terjual 3.800, sisanya tersimpan berbulan-bulan dan sebagian memudar. Tahun sebelumnya ia kehabisan lilin putih dua minggu sebelum hari raya.

Dina mengumpulkan nota dua tahun. Ia menemukan tiga masalah data: tanggal yang tercatat adalah tanggal bayar, bukan tanggal kirim; pesanan yang ditolak tidak dicatat; dan hari raya kedua tahun itu jatuh di tanggal Masehi yang berbeda sehingga membandingkan per bulan menyesatkan.

Ia lalu:

1. Menyusun data per minggu, diberi label "minggu ke-n sebelum hari raya".
2. Menambahkan pesanan yang ditolak dari ingatan karyawan, diberi tanda keyakinan rendah.
3. Membandingkan seasonal naive, indeks musiman, dan tebakan ayahnya.
4. Memisahkan lilin putih (diramal dari data) dan lilin merah (dari pesanan toko yang diminta lebih awal dengan uang muka, ditambah stok kecil).
5. Menunda pewarnaan: menyiapkan bahan, baru mewarnai setelah pola pesanan terlihat.

Pak Hasan berkata, "Saya sudah 20 tahun di sini, masa dikalahkan tabel?" Dina menjawab bahwa tabel itu memakai angka ayahnya sebagai salah satu kolom, dan mereka akan melihat bersama siapa yang lebih dekat, untuk tiap jenis lilin.

Pertanyaan diskusi: mengapa pendekatan "kolom berdampingan" lebih mudah diterima? Kalau tebakan ayah lebih akurat tiga bulan berturut-turut, apa yang harus Dina lakukan? Risiko apa yang tersisa walaupun pewarnaan ditunda?

## Pertanyaan yang Sering Muncul

**"Data saya cuma tiga bulan. Bisa apa?"** Pakai naive atau rata-rata sederhana, tambah pendapat pelanggan besar, dan mulai catat hari ini.

**"Perlu AI atau machine learning?"** Untuk beberapa puluh produk dan data pendek, metode sederhana biasanya cukup dan lebih mudah diperiksa. Kalau suatu saat mencoba alat baru, bandingkan dengan naive dan Holt-Winters pada data uji yang sama. Kemampuan dan harga alat berubah cepat, jadi cek yang terbaru.

**"Berapa sering metode diganti?"** Tinjau tiap kuartal. Jangan ganti hanya karena satu bulan buruk.

**"Ramalan per varian atau total?"** Ramalkan total kelompok, lalu bagi dengan proporsi, kecuali varian itu punya pola sangat berbeda.

## Kesalahan Umum

- Meramal dari penjualan saat stok sering habis.
- Membandingkan bulan Masehi untuk permintaan yang mengikuti hari raya bergeser.
- Memilih metode rumit tanpa membandingkan dengan naive.
- Hanya melihat MAD atau MAPE, tanpa melihat bias.
- Menyetel parameter pada seluruh data lalu mengklaim akurasinya.
- Meneruskan tren naik jauh ke depan tanpa bertanya apa yang membatasinya.
- Menganggap hasil Croston sebagai pesanan yang akan datang.
- Mencampur ramalan dengan target.
- Mengubah angka tanpa menulis alasan.

## Rangkuman

Peramalan dimulai dari keputusan yang akan diambil, lalu dari data yang bersih: permintaan, bukan hanya penjualan, dengan kejadian luar biasa dan kalender ditandai. Gambar datanya untuk melihat level, tren, musiman, dan acak. Naive adalah pembanding wajib. Moving average dan exponential smoothing cocok untuk data datar dan tertinggal pada tren. Holt menangani tren, indeks musiman dengan ratio to moving average menangani pola berulang, dan Holt-Winters menggabungkannya. Ukur bias, besar meleset, dan tracking signal, lalu uji pada data yang tidak dipakai menyetel. Permintaan jarang perlu cara dan kebijakan sendiri. Pengetahuan lapangan ditambahkan dengan alasan tertulis dan diperiksa dengan FVA.

## Glosarium

| Istilah | Arti |
|---|---|
| Time series | Data berurutan menurut waktu |
| Censored demand | Permintaan yang tidak terekam karena stok habis |
| Naive forecast | Perkiraan sama dengan nilai terakhir |
| Moving average | Rata-rata n periode terakhir |
| Exponential smoothing | Perata dengan bobot yang mengecil untuk data lama |
| Holt | Exponential smoothing dengan komponen tren |
| Holt-Winters | Holt dengan komponen musiman |
| Indeks musiman | Perbandingan suatu musim terhadap rata-rata |
| Deseasonalize | Menghilangkan pengaruh musim |
| Bias | Kecenderungan meleset ke satu arah |
| MAD, RMSE, MAPE, WAPE | Ukuran besar kesalahan |
| Tracking signal | Jumlah kesalahan dibagi MAD |
| Holdout | Data yang disisihkan untuk menguji |
| Intermittent demand | Permintaan jarang dengan banyak periode nol |
| Croston | Metode untuk permintaan jarang |
| FVA | Ukuran apakah suatu langkah memperbaiki ramalan |
| S&OP | Proses menyelaraskan penjualan dan operasi |

## Soal Latihan

### A. Konsep

**A1.** Mengapa data penjualan bisa menipu saat usaha sering kehabisan stok?

**A2.** Mengapa moving average tertinggal pada data yang naik?

**A3.** Apa fungsi naive forecast kalau kamu tidak akan memakainya?

**A4.** MAD dua metode sama, tetapi bias salah satunya jauh lebih besar. Mana yang kamu pilih dan mengapa?

**A5.** Mengapa indeks musiman sebaiknya dihitung dengan ratio to moving average bila ada tren?

**A6.** Beda ramalan, target, dan rencana stok?

### B. Hitungan

Semua angka ilustrasi terpisah. Data permintaan 8 minggu (batang):

| Minggu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Permintaan | 800 | 850 | 780 | 900 | 880 | 940 | 920 | 990 |

**B1.** Hitung perkiraan minggu 9 dengan naive, MA 4, dan weighted MA 3 minggu (bobot 0,5, 0,3, 0,2).

**B2.** Dengan alpha 0,3 dan F1 = 800, hitung perkiraan sampai minggu 9.

**B3.** Untuk minggu 5 sampai 8, hitung bias, MAD, MAPE, dan tracking signal untuk naive dan untuk exponential smoothing dari B2. Metode mana lebih baik?

**B4.** Dengan Holt, L = 940, T = 25, alpha 0,4, beta 0,3, aktual periode berikutnya 990. Hitung perkiraan, level baru, tren baru, dan perkiraan dua periode setelahnya.

**B5.** Indeks musiman K1 sampai K4 adalah 0,90, 1,30, 0,75, 1,05. Aktual K2 tahun ini 6.500. Berapa nilai tanpa musimnya? Kalau tren tanpa musim K3 diperkirakan 5.100, berapa perkiraan K3?

**B6.** Permintaan jarang: z = 200, p = 4, alpha 0,2. Datang pesanan 260 batang setelah jarak 2 periode. Hitung z, p, dan z/p yang baru.

### C. Kasus

**C1.** Distributor memberi "ramalan" 10.000 batang untuk musim ramai, tanpa uang muka dan tanpa komitmen. Model kamu menunjukkan 6.500. Apa yang kamu lakukan?

**C2.** Selama empat bulan, penyesuaian manual membuat MAPE naik dari 8% menjadi 14%. Penyesuaian itu dibuat oleh ayahmu. Bagaimana menyampaikannya dan apa yang diubah?

## Tugas Lapangan: Buku Ramalan Pertama

> Kerjakan bersama ayahmu. Angka permintaan adalah informasi sensitif, simpan dengan aman.

1. Pilih dua produk: satu yang laku rutin, satu yang musiman atau jarang.
2. Kumpulkan data minimal 12 minggu, lebih baik dua tahun. Tandai kalender hari raya dan kejadian luar biasa.
3. Buat grafik dan tulis pola yang terlihat.
4. Hitung naive dan satu metode lain yang sesuai polanya, dengan tabel kesalahan.
5. Minta ayahmu menebak periode berikutnya beserta alasannya, sebelum melihat hasil hitunganmu.
6. Selama empat minggu ke depan, isi kolom aktual, termasuk pesanan yang ditolak.
7. Tulis satu halaman: siapa paling dekat, seberapa besar melesetnya, dan apa yang akan diubah.

Kirim lembar ramalan (boleh disamarkan) kepada Claude sebagai dosen. Kesalahan yang kamu catat akan dipakai untuk menghitung safety stock di bab 4.

## Bacaan Lanjutan

- Rob J. Hyndman dan George Athanasopoulos, *Forecasting: Principles and Practice*. Tersedia daring dari penulisnya.
- Spyros Makridakis, Steven Wheelwright, dan Rob Hyndman, *Forecasting: Methods and Applications*.
- Michael Gilliland, *The Business Forecasting Deal*.
- J. D. Croston, "Forecasting and Stock Control for Intermittent Demands", *Operational Research Quarterly*, 1972.

Di bab 3 kamu akan membahas persediaan itu sendiri: jenisnya, biaya menyimpan, biaya memesan, dan biaya kehabisan.
