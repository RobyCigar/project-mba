# Bab 8. Forecasting

> C05 Statistik & Analitik Bisnis. Bab ini memakai rata-rata dan sebaran (bab 1), stok pengaman dari bab distribusi (bab 3), dan garis tren dari regresi (bab 7). Siapkan spreadsheet. Semua angka contoh adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan forecast, target, dan rencana.
2. Mengenali level, tren, musiman, dan variasi acak pada data urut waktu.
3. Menghitung peramalan naive, moving average, weighted moving average, dan exponential smoothing.
4. Menambahkan tren dan musiman ke dalam peramalan.
5. Mengukur kesalahan dengan bias, MAE, RMSE, dan MAPE, lalu membandingkan metode secara adil.
6. Menyampaikan peramalan sebagai rentang dan menghubungkannya ke keputusan produksi.
7. Membangun rutinitas peramalan bulanan yang sederhana.

## Cara Belajar Bab Ini

Alokasikan dua sampai tiga minggu. Ketik ulang setiap dataset dan bangun rumusnya sendiri di spreadsheet. Minggu pertama: 8.1 sampai 8.5 (pola, baseline, moving average, smoothing). Minggu kedua: 8.6 sampai 8.8 (tren, musiman, error). Minggu ketiga: soal dan tugas lapangan. Bab ini juga bahan utama proyek mata kuliah, jadi mulailah catatan penjualanmu sekarang juga.

## 8.1 Apa Itu Forecasting

**Forecasting** (peramalan) adalah memperkirakan nilai di masa depan berdasarkan informasi yang ada sekarang. Setiap usaha sudah melakukannya. Saat pabrik lilin membeli parafin untuk bulan depan, seseorang telah menebak permintaan bulan depan, walau tebakannya tidak pernah ditulis.

Bedanya antara tebakan diam-diam dan forecasting yang baik ada tiga: ditulis sebelum kejadian, dibuat dengan cara yang bisa diulang, dan dibandingkan dengan kenyataan sesudahnya. Tanpa yang ketiga, tidak ada yang belajar.

### Forecast, target, rencana

| Istilah | Pertanyaan | Contoh |
|---|---|---|
| Forecast | Apa yang paling mungkin terjadi? | Permintaan bulan depan sekitar 90 lusin |
| Target | Apa yang ingin kita capai? | Kita ingin menjual 110 lusin |
| Rencana | Apa yang akan kita lakukan? | Produksi 98 lusin, cari dua reseller baru |

Mencampur ketiganya berbahaya. Kalau target disebut forecast, pabrik memproduksi berdasarkan harapan dan gudang penuh barang tidak laku. Kalau forecast diturunkan supaya target mudah terlampaui, bahan baku kurang. Biasakan menulis ketiganya di kolom terpisah.

### Horizon dan frekuensi

**Horizon** adalah seberapa jauh ke depan yang diramal, dan **frekuensi** adalah satuan waktunya. Keduanya ditentukan oleh keputusan. Kalau bahan baku butuh tiga minggu untuk datang, meramal hanya untuk minggu depan tidak berguna. Kalau keputusan jadwal kerja dibuat mingguan, ramalan tahunan tidak cukup rinci. Aturan lain: semakin jauh horizonnya, semakin lebar ketidakpastiannya, dan semakin kecil satuannya, semakin berisik datanya.

### Kualitatif dan kuantitatif

**Peramalan kualitatif** memakai penilaian: pendapat pemilik, tenaga penjual, atau pelanggan. Cocok untuk produk baru atau kondisi yang belum pernah terjadi. **Peramalan kuantitatif** memakai data masa lalu. Cocok saat polanya cukup stabil. Keduanya bisa digabung, dan cara menggabungkannya dibahas di 8.10.

## 8.2 Komponen Data Urut Waktu

**Time series** adalah satu ukuran yang diamati berulang menurut waktu. Selalu mulai dengan menggambar grafik garisnya. Carilah:

- **Level**: ketinggian rata-rata deret saat ini.
- **Trend** (tren): kecenderungan naik atau turun dalam jangka panjang.
- **Seasonality** (musiman): pola yang berulang dengan periode tetap, misalnya tiap tahun atau tiap minggu.
- **Cycle** (siklus): naik turun yang panjang dan tidak berperiode tetap, misalnya kondisi ekonomi.
- **Noise**: variasi acak yang tidak bisa dijelaskan.

Ditambah satu lagi yang sering dilupakan: **kejadian khusus**, seperti satu pesanan raksasa dari instansi, promosi, mesin rusak, atau stok habis. Tandai di catatan, jangan biarkan ikut dianggap pola.

### Penjualan bukan permintaan

Catatan penjualan menunjukkan apa yang **berhasil dijual**. Kalau stok habis di pertengahan bulan, penjualan lebih rendah daripada permintaan. Kalau angka itu dipakai apa adanya, ramalan jadi rendah, produksi dikurangi, stok habis lagi. Catat pesanan yang ditolak atau ditunda, walaupun hanya perkiraan.

### Model aditif dan multiplikatif

Musiman bisa ditambahkan sebagai jumlah tetap (model **aditif**: "kuartal keempat lebih tinggi 80 lusin") atau sebagai proporsi (model **multiplikatif**: "kuartal keempat 29% di atas rata-rata"). Kalau ayunan musiman membesar seiring naiknya level, pakai multiplikatif.

## 8.3 Baseline: Peramalan yang Paling Sederhana

Sebelum metode canggih, tetapkan **baseline**, yaitu cara paling sederhana yang harus dikalahkan.

- **Naive forecast**: ramalan periode depan sama dengan nilai terakhir.
- **Seasonal naive**: ramalan sama dengan periode yang setara di siklus sebelumnya, misalnya Desember tahun ini sama dengan Desember tahun lalu.
- **Rata-rata keseluruhan**: ramalan sama dengan rata-rata semua data.

Baseline bukan lelucon. Kalau model rumit tidak lebih akurat daripada naive, model itu hanya menambah pekerjaan. Kompetisi peramalan terbuka yang dipimpin Spyros Makridakis berulang kali menunjukkan bahwa metode sederhana sering sangat kompetitif dan bahwa menggabungkan beberapa metode cenderung membantu. Kesimpulannya bukan "selalu pakai yang sederhana", melainkan "buktikan bahwa yang rumit memang lebih baik di datamu".

## 8.4 Moving Average

Data berikut adalah permintaan lilin meja Pabrik Lilin Pelita Jaya selama dua belas bulan, dalam lusin (usaha fiktif, ilustrasi terpisah).

| Bulan | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lusin | 78 | 85 | 80 | 88 | 83 | 91 | 86 | 84 | 92 | 87 | 95 | 89 |

Deret ini naik pelan dan berisik, tanpa pola musiman yang jelas. **Moving average** (rata-rata bergerak) meramal periode depan dengan rata-rata beberapa periode terakhir. Dengan jendela 3 bulan:

```
ramalan bulan 4  = (78 + 85 + 80) / 3 = 81,0
ramalan bulan 5  = (85 + 80 + 88) / 3 = 84,3
ramalan bulan 13 = (87 + 95 + 89) / 3 = 90,3
```

Perhatikan aturan penting: ramalan bulan 4 hanya memakai data bulan 1 sampai 3. Kalau bulan 4 ikut dirata-ratakan, kamu "meramal" sesuatu yang sudah kamu ketahui.

| Bulan | Aktual | Ramalan MA3 | Error (aktual - ramalan) |
|---|---|---|---|
| 4 | 88 | 81,0 | 7,0 |
| 5 | 83 | 84,3 | -1,3 |
| 6 | 91 | 83,7 | 7,3 |
| 7 | 86 | 87,3 | -1,3 |
| 8 | 84 | 86,7 | -2,7 |
| 9 | 92 | 87,0 | 5,0 |
| 10 | 87 | 87,3 | -0,3 |
| 11 | 95 | 87,7 | 7,3 |
| 12 | 89 | 91,3 | -2,3 |

Error positif lebih besar daripada yang negatif. Itu tanda ramalan cenderung terlalu rendah, yang wajar karena deretnya naik sedangkan rata-rata bergerak selalu melihat ke belakang.

### Memilih panjang jendela

Jendela pendek cepat mengikuti perubahan tetapi mudah terbawa noise. Jendela panjang halus tetapi lambat. Jendela 12 bulan pada data bulanan menghapus pola musiman, berguna untuk melihat tren, buruk untuk meramal bulan tertentu.

### Weighted moving average

Kalau data terbaru dianggap lebih informatif, beri bobot lebih besar. Bobot harus berjumlah 1. Dengan bobot 0,2, 0,3, dan 0,5 (terlama ke terbaru):

```
ramalan bulan 13 = 0,2 x 87 + 0,3 x 95 + 0,5 x 89 = 90,4
```

## 8.5 Exponential Smoothing

**Simple exponential smoothing** (SES) memperbarui ramalan dengan sebagian dari kesalahan terakhir:

```
ramalan baru = ramalan lama + alpha x (aktual - ramalan lama)

atau, sama saja:
ramalan baru = alpha x aktual + (1 - alpha) x ramalan lama
```

**Alpha** (smoothing constant) antara 0 dan 1. Alpha besar berarti cepat bereaksi terhadap data baru. Alpha kecil berarti lebih percaya pada ramalan lama. Disebut "exponential" karena bobot data lama mengecil secara bertingkat: alpha, lalu alpha x (1 - alpha), lalu alpha x (1 - alpha) kuadrat, dan seterusnya. Semua data masa lalu ikut, tetapi yang lama hampir tak terasa.

SES butuh ramalan awal. Cara paling sederhana: ramalan bulan 1 dianggap sama dengan aktual bulan 1, yaitu 78.

Dengan alpha 0,5:

```
ramalan bulan 2 = 78 + 0,5 x (78 - 78)        = 78,00
ramalan bulan 3 = 78 + 0,5 x (85 - 78)        = 81,50
ramalan bulan 4 = 81,5 + 0,5 x (80 - 81,5)    = 80,75
ramalan bulan 5 = 80,75 + 0,5 x (88 - 80,75)  = 84,38
```

Perbandingan dua nilai alpha:

| Bulan | Aktual | SES alpha 0,2 | SES alpha 0,5 |
|---|---|---|---|
| 4 | 88 | 79,52 | 80,75 |
| 5 | 83 | 81,22 | 84,38 |
| 6 | 91 | 81,57 | 83,69 |
| 7 | 86 | 83,46 | 87,34 |
| 8 | 84 | 83,97 | 86,67 |
| 9 | 92 | 83,97 | 85,34 |
| 10 | 87 | 85,58 | 88,67 |
| 11 | 95 | 85,86 | 87,83 |
| 12 | 89 | 87,69 | 91,42 |
| 13 | belum ada | 87,95 | 90,21 |

Alpha 0,2 tertinggal terus di bawah deret yang naik. SES pada dasarnya mengasumsikan **tidak ada tren dan tidak ada musiman**. Ramalannya untuk bulan 13, 14, dan seterusnya adalah angka yang sama.

### Memilih alpha

Coba beberapa nilai, hitung ukuran error, pilih yang kecil. Di Excel bisa memakai Solver untuk meminimalkan jumlah kuadrat error. Tetapi alpha yang dioptimalkan pada dua belas titik bisa hanya mengikuti kebetulan. Kalau hasil terbaik ternyata alpha mendekati 1, itu pada dasarnya naive forecast, dan mungkin ada tren atau lonjakan yang belum ditangani.

## 8.6 Menangkap Tren

### Garis tren dengan regresi

Cara paling mudah: regresikan permintaan terhadap nomor periode t, seperti di bab 7.

```
ramalan = b0 + b1 x t
```

Slope b1 dibaca sebagai pertambahan rata-rata per periode. Cara ini memberi bobot sama pada data lama dan baru, dan mengasumsikan tren lurus berlanjut. Jangan memperpanjangnya terlalu jauh. Tren 5% per bulan selama setahun bisa nyata, tetapi tidak ada tren yang naik selamanya.

### Holt: smoothing dengan tren

Metode Holt memperbarui dua hal, level (L) dan tren (T), masing-masing dengan konstanta sendiri, alpha dan beta.

```
L baru = alpha x aktual + (1 - alpha) x (L lama + T lama)
T baru = beta x (L baru - L lama) + (1 - beta) x T lama
ramalan h periode ke depan = L + h x T
```

Contoh: pendaftar bulanan produk Studio Kanvas (fiktif, angka ilustrasi terpisah) 100, 106, 109, 115, 122, 126. Ambil alpha 0,5, beta 0,3, level awal 100, tren awal 6 (selisih dua data pertama).

| Bulan | Aktual | Level | Tren |
|---|---|---|---|
| 1 | 100 | 100,00 | 6,00 |
| 2 | 106 | 106,00 | 6,00 |
| 3 | 109 | 110,50 | 5,55 |
| 4 | 115 | 115,53 | 5,39 |
| 5 | 122 | 121,46 | 5,55 |
| 6 | 126 | 126,51 | 5,40 |

Ramalan bulan 7 = 126,51 + 5,40 = sekitar 131,9. Ramalan bulan 8 = 126,51 + 2 x 5,40 = sekitar 137,3.

Perluasan yang juga menangani musiman disebut **Holt-Winters**. Excel menyediakan FORECAST.ETS yang memakai keluarga metode ini. Pahami dulu logikanya, baru pakai fungsinya.

## 8.7 Menangkap Musiman

Banyak usaha punya musim: hari raya, akhir tahun, tahun ajaran baru, atau kebiasaan pelanggan tertentu. Jangan mengandaikan musim usahamu. Temukan dari data dan dari orang yang sudah lama menjalaninya.

Berikut permintaan seluruh produk Pelita Jaya per kuartal selama tiga tahun dalam lusin (ilustrasi terpisah, sengaja dibuat rapi agar polanya mudah diikuti; data nyata akan jauh lebih berantakan).

| Tahun | K1 | K2 | K3 | K4 |
|---|---|---|---|---|
| 1 | 200 | 230 | 210 | 320 |
| 2 | 224 | 260 | 236 | 362 |
| 3 | 248 | 288 | 262 | 404 |

Terlihat dua hal: tiap tahun K4 paling tinggi, dan kuartal yang sama naik dari tahun ke tahun.

### Langkah 1: Centered moving average

Rata-rata empat kuartal mencakup satu siklus penuh sehingga musim saling meniadakan. Karena jumlah periodenya genap, rata-ratanya jatuh di antara dua kuartal. Supaya tepat di satu kuartal, pakai **centered moving average** (CMA): kuartal di ujung diberi bobot setengah.

```
CMA kuartal t = (0,5 y(t-2) + y(t-1) + y(t) + y(t+1) + 0,5 y(t+2)) / 4

CMA tahun 1 K3 = (0,5x200 + 230 + 210 + 320 + 0,5x224) / 4 = 243,0
```

### Langkah 2: Rasio aktual terhadap CMA

| Periode | Aktual | CMA | Rasio |
|---|---|---|---|
| T1 K3 | 210 | 243,00 | 0,864 |
| T1 K4 | 320 | 249,75 | 1,281 |
| T2 K1 | 224 | 256,75 | 0,872 |
| T2 K2 | 260 | 265,25 | 0,980 |
| T2 K3 | 236 | 273,50 | 0,863 |
| T2 K4 | 362 | 280,00 | 1,293 |
| T3 K1 | 248 | 286,75 | 0,865 |
| T3 K2 | 288 | 295,25 | 0,975 |

### Langkah 3: Indeks musiman

Rata-ratakan rasio untuk kuartal yang sama, lalu sesuaikan agar jumlah keempatnya tepat 4.

| Kuartal | Indeks musiman |
|---|---|
| K1 | 0,869 |
| K2 | 0,979 |
| K3 | 0,864 |
| K4 | 1,288 |

**Indeks musiman** 1,288 berarti K4 biasanya sekitar 29% di atas level rata-rata. Indeks 0,864 berarti K3 sekitar 14% di bawahnya.

### Langkah 4: Deseasonalize dan cari tren

Bagi tiap aktual dengan indeksnya untuk mendapat angka **deseasonalized** (bebas musim):

| t | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bebas musim | 230,1 | 234,9 | 243,1 | 248,4 | 257,8 | 265,6 | 273,1 | 281,1 | 285,4 | 294,2 | 303,2 | 313,7 |

Regresi terhadap t menghasilkan:

```
tren = 220,28 + 7,53 x t
```

### Langkah 5: Ramalan = tren x indeks

| Kuartal tahun 4 | t | Tren | Indeks | Ramalan |
|---|---|---|---|---|
| K1 | 13 | 318,2 | 0,869 | 276,5 |
| K2 | 14 | 325,7 | 0,979 | 318,8 |
| K3 | 15 | 333,2 | 0,864 | 287,9 |
| K4 | 16 | 340,7 | 1,288 | 438,9 |

Angka bebas musim juga berguna sehari-hari. Penjualan K4 yang tinggi tidak otomatis berarti usaha sedang membaik. Bandingkan angka bebas musimnya, atau bandingkan dengan kuartal yang sama tahun lalu.

### Hari raya yang berpindah

Hari raya yang mengikuti kalender lunar, seperti Idulfitri dan Imlek, jatuh pada tanggal Masehi yang berbeda tiap tahun. Indeks "bulan April" bisa menyesatkan kalau pengaruh hari raya berpindah bulan. Catat jarak ke hari raya (misalnya "empat minggu sebelum") sebagai kolom tersendiri, atau tambahkan dummy pada regresi (bab 7). Apakah dan seberapa besar hari raya memengaruhi usahamu harus dilihat dari catatanmu sendiri.

## 8.8 Mengukur Kesalahan

**Forecast error** didefinisikan sebagai aktual dikurangi ramalan. Positif berarti ramalan terlalu rendah.

| Ukuran | Cara hitung | Kegunaan | Kelemahan |
|---|---|---|---|
| Bias (mean error) | Rata-rata error dengan tandanya | Apakah cenderung terlalu tinggi atau rendah | Positif dan negatif saling meniadakan |
| MAE | Rata-rata nilai mutlak error | Mudah dipahami, satuan asli | Tidak menghukum khusus error besar |
| RMSE | Akar rata-rata error kuadrat | Menghukum error besar | Sensitif terhadap satu kejadian ekstrem |
| MAPE | Rata-rata error mutlak dibagi aktual, dalam persen | Bisa dibandingkan antar produk | Rusak bila aktual nol atau sangat kecil |

Untuk data bulanan tadi, dihitung pada bulan 4 sampai 12 agar adil:

| Metode | Bias | MAE | RMSE | MAPE |
|---|---|---|---|---|
| Naive | 1,00 | 6,11 | 6,42 | 6,9% |
| MA 3 bulan | 2,07 | 3,85 | 4,69 | 4,3% |
| SES alpha 0,2 | 4,68 | 4,68 | 5,98 | 5,2% |
| SES alpha 0,5 | 2,10 | 4,21 | 4,96 | 4,7% |

MA 3 bulan paling kecil MAE-nya di sini. Semua metode punya bias positif karena tidak ada yang menangani tren. SES alpha 0,2 punya bias sama dengan MAE-nya, artinya setiap ramalannya terlalu rendah. Naive hampir tidak bias tetapi paling berisik.

Selisih 3,85 dengan 4,21 pada sembilan titik terlalu kecil untuk menyatakan pemenang. Data tambahan bisa membaliknya.

### Uji pada data yang tidak dipakai

Error pada data yang dipakai membangun model selalu terlalu optimistis. Cara yang benar: bagi data menjadi **training set** (untuk membangun) dan **test set** atau holdout (untuk menguji), menurut urutan waktu. Jangan mengacak data urut waktu.

Untuk data kuartal: bangun indeks dan tren hanya dari tahun 1 dan 2, lalu ramal tahun 3. Indeks dari data latih adalah 0,873, 0,981, 0,865, 1,282 dan trennya 219,89 + 7,60 t.

| Kuartal tahun 3 | Aktual | Dekomposisi | Seasonal naive | Naive |
|---|---|---|---|---|
| K1 | 248 | 251,7 | 224 | 362 |
| K2 | 288 | 290,3 | 260 | 362 |
| K3 | 262 | 262,5 | 236 | 362 |
| K4 | 404 | 398,8 | 362 | 362 |
| MAE | | 2,9 | 30,0 | 82,5 |
| MAPE | | 0,9% | 9,9% | 30,1% |
| Bias | | -0,3 | 30,0 | -61,5 |

Naive di sini berarti seluruh tahun 3 diramal dari nilai terakhir yang diketahui, 362. Ia hancur karena tidak mengenal musim. Seasonal naive mengenal musim tetapi tidak mengenal pertumbuhan, sehingga selalu terlalu rendah. Dekomposisi menangkap keduanya. Error sekecil 1% muncul karena datanya dibuat rapi. Jangan berharap angka seperti itu dari usaha nyata.

Cara yang lebih teliti adalah **rolling forecast**: ramal satu periode, tambahkan aktualnya ke data latih, ramal periode berikutnya, dan seterusnya. Ini meniru cara kamu benar-benar bekerja.

### MASE dan WAPE

**MASE** (mean absolute scaled error) membagi MAE model dengan MAE metode naive pada data latih. Nilai di bawah 1 berarti lebih baik daripada naive. Untuk banyak produk kecil, **WAPE** (weighted absolute percentage error), yaitu total error mutlak dibagi total aktual, lebih stabil daripada MAPE.

### Contoh: MAPE menipu pada produk kecil

Tiga produk dalam satu bulan (ilustrasi terpisah):

| Produk | Aktual | Ramalan | Error mutlak | Persen error |
|---|---|---|---|---|
| Lilin meja | 400 | 380 | 20 | 5,0% |
| Lilin hias | 90 | 100 | 10 | 11,1% |
| Lilin aromaterapi | 12 | 20 | 8 | 66,7% |

Rata-rata sederhana persen error (MAPE antar produk) sekitar 27,6%, terdengar buruk. WAPE adalah 38 / 502, sekitar 7,6%, karena produk kecil tidak diberi bobot yang sama dengan produk besar. Keduanya benar, tetapi menjawab pertanyaan berbeda. Untuk kebutuhan bahan total, WAPE lebih mewakili. Untuk memperbaiki ramalan per produk, lihat tiap baris: lilin aromaterapi butuh perhatian, walau dampaknya pada total kecil.

Kalau produkmu banyak, jangan memperlakukan semuanya sama. Ramal dengan teliti produk yang menyumbang sebagian besar penjualan atau margin, dan pakai aturan sederhana untuk sisanya. Meramal total atau kelompok produk biasanya lebih akurat daripada meramal tiap varian warna, karena naik turun antar varian saling meniadakan. Salah satu caranya: ramal total per jenis lilin, lalu bagi ke warna menurut proporsi beberapa bulan terakhir.

### Permintaan yang jarang dan berkelompok

Pabrik kecil sering punya produk atau pelanggan yang pesanannya seperti ini (lusin per bulan, ilustrasi terpisah): 0, 0, 60, 0, 0, 0, 45, 0, 0, 75, 0, 0. Rata-ratanya 15 lusin per bulan, padahal tidak ada satu bulan pun yang permintaannya sekitar 15. Ini disebut **intermittent demand**. Moving average dan SES menghasilkan angka yang menyesatkan untuk rencana produksi.

Yang lebih berguna adalah memisahkan dua pertanyaan: seberapa sering pesanan datang (di sini sekitar tiga kali setahun) dan seberapa besar kalau datang (sekitar 60 lusin). Lalu cari tahu siapa pemesannya. Sering kali jawaban terbaik bukan rumus, melainkan menghubungi pelanggan itu lebih awal, meminta uang muka, atau memproduksi setelah pesanan pasti. Ada metode khusus seperti Croston untuk pola ini, cukup kamu tahu namanya dulu.

### Membaca error seperti membaca residual

Angka ringkasan error tidak cukup. Gambar error menurut waktu, seperti residual di bab 7, lalu cari polanya.

| Pola error | Kemungkinan arti | Yang dicoba |
|---|---|---|
| Hampir selalu positif | Ada tren naik yang tidak tertangkap | Holt atau garis tren |
| Positif di bulan yang sama tiap tahun | Musiman terlewat | Indeks musiman |
| Satu error raksasa | Kejadian khusus | Tandai, tanyakan apakah akan berulang |
| Membesar seiring waktu | Proses atau pasar berubah | Bangun ulang dengan data terbaru |
| Berganti tanda tajam | Metode terlalu bereaksi pada noise | Alpha lebih kecil atau jendela lebih panjang |

Untuk error besar, tulis satu kalimat penyebab saat ingatan masih segar. Setelah setahun, catatan itu menjadi daftar hal yang memang menggerakkan permintaan usahamu. Daftar tersebut sering lebih berharga daripada metode peramalannya sendiri, dan merupakan salah satu cara memindahkan pengetahuan dari kepala orang senior ke dalam usaha.

### Berapa akurasi yang cukup

Tidak ada batas MAPE yang berlaku untuk semua usaha. Ramalan cukup baik bila keputusan yang dibuat dengannya lebih baik daripada keputusan tanpanya. Bandingkan dengan baseline, lalu lihat akibatnya: berapa kali stok habis, berapa nilai barang yang menumpuk, berapa lembur mendadak. Kalau error turun dari 20% menjadi 15% tetapi keputusan produksi tidak berubah karena kamu selalu memproduksi per gelombang 100 lusin, perbaikan itu belum bernilai. Sebaliknya, kadang lebih murah memperpendek waktu produksi atau waktu datang bahan daripada memperbaiki ramalan, karena horizon yang perlu diramal menjadi lebih pendek.

Ingat juga bahwa sebagian naik turun permintaan memang acak. Mengejar model sampai error mendekati nol pada data lama hampir selalu berarti model sedang menghafal noise.

## 8.9 Dari Ramalan ke Keputusan

### Rentang, bukan satu angka

Ramalan titik "90 lusin" hampir pasti meleset. Yang berguna adalah "sekitar 90, biasanya antara 81 dan 99". Cara kasar: pakai RMSE dari error ramalan sebagai perkiraan standard deviation, lalu ramalan ± 2 x RMSE untuk rentang sekitar 95%. Ini mengandaikan error tak bias dan kira-kira normal, dan dengan sedikit data rentangnya sendiri tidak pasti. Untuk horizon yang lebih jauh, lebarkan.

### Stok pengaman

Di bab 3 kamu memakai variasi permintaan untuk menghitung stok pengaman. Kalau sudah memakai forecasting, yang perlu ditutup adalah **kesalahan ramalan**, bukan seluruh naik turun permintaan. Misalkan RMSE bulanan 4,69 lusin dan kamu ingin peluang tidak kehabisan sekitar 95% dalam satu siklus:

```
stok pengaman = 1,645 x 4,69 = sekitar 7,7 lusin
rencana tersedia = ramalan + stok pengaman = 90,3 + 7,7 = 98 lusin
```

Kalau ramalan bias ke bawah, perbaiki biasnya dulu. Jangan menutup bias dengan stok pengaman. Keputusan seberapa tinggi tingkat layanan bergantung pada biaya kehabisan dibanding biaya menyimpan. Cara menimbang keduanya berkaitan dengan bab 9 dan dengan OPS.

### Skenario di samping rentang statistik

Rentang dari RMSE hanya mencerminkan variasi yang pernah terjadi. Ia tidak memuat kemungkinan yang belum ada di data, misalnya pelanggan besar berhenti atau pesanan instansi masuk. Untuk itu buat skenario dengan asumsi tertulis (angka ilustrasi terpisah).

| Skenario | Asumsi | Permintaan bulan depan | Tindakan |
|---|---|---|---|
| Rendah | Satu reseller menunda pesanan | 72 lusin | Produksi bertahap, tahan pembelian kedua |
| Tengah | Pola berjalan seperti biasa | 90 lusin | Ikuti rencana |
| Tinggi | Pesanan acara masuk | 130 lusin | Pastikan bahan dan tenaga bisa ditambah |

Yang membuat skenario berguna adalah **pemicu**: tanda yang memberi tahu skenario mana yang sedang terjadi, dan kapan paling lambat keputusan harus diambil. Misalnya, "kalau uang muka pesanan acara belum masuk tanggal 10, jangan beli bahan tambahan".

### Menggabungkan ramalan

Kalau punya dua atau tiga ramalan yang cukup baik dan dibuat dengan cara berbeda, rata-ratanya sering lebih stabil daripada memilih satu. Contohnya rata-rata antara ramalan metode statistik dan tebakan orang berpengalaman. Catat ketiganya terpisah, supaya sesudah beberapa bulan kamu tahu apakah gabungan itu memang membantu.

### Kebutuhan bahan

Ramalan produk diturunkan menjadi kebutuhan bahan lewat takaran per unit. Kalau satu lusin lilin meja memakai sekitar 1,2 kg parafin (angka ilustrasi), 98 lusin butuh sekitar 118 kg, dikurangi stok yang ada, ditambah cadangan susut. Takaran sebenarnya adalah ilmu ayahmu. Menuliskannya adalah bagian dari pekerjaan suksesi, bukan hanya pekerjaan statistik.

## 8.10 Penilaian Manusia dan Rutinitas

### Menambahkan penilaian dengan disiplin

Data tidak tahu bahwa pelanggan terbesar akan pindah, atau bahwa ada pesanan instansi bulan depan. Orang tahu. Tetapi penilaian manusia cenderung optimistis, terpengaruh kejadian terakhir, dan senang melihat pola pada kebetulan. Aturan yang membantu:

- Buat ramalan statistik dulu, baru sesuaikan.
- Setiap penyesuaian ditulis: berapa, mengapa, dan oleh siapa.
- Sesuaikan hanya karena informasi yang belum ada di data, bukan karena "rasanya".
- Ukur error sebelum dan sesudah penyesuaian. Ini disebut **forecast value added**. Kalau penyesuaian tidak memperbaiki, hentikan.

### Rutinitas bulanan 30 menit

1. Catat aktual bulan lalu, termasuk pesanan yang ditolak.
2. Hitung error terhadap ramalan yang dibuat sebelumnya.
3. Tulis penyebab untuk error besar.
4. Buat ramalan untuk horizon yang dibutuhkan, dengan rentang.
5. Catat penyesuaian dan alasannya.
6. Putuskan produksi dan pembelian.

### Susunan lembar kerja

Buat satu lembar dengan kolom berikut, satu baris per periode per produk:

| Kolom | Isi | Kapan diisi |
|---|---|---|
| Periode | Bulan atau minggu | Sebelum periode |
| Ramalan statistik | Hasil rumus | Sebelum periode |
| Penyesuaian dan alasan | Angka dan satu kalimat | Sebelum periode |
| Ramalan final | Statistik ditambah penyesuaian | Sebelum periode |
| Permintaan aktual | Termasuk yang ditolak | Sesudah periode |
| Error | Aktual dikurangi ramalan final | Sesudah periode |
| Catatan | Stok habis, pesanan khusus | Sesudah periode |

Kunci baris setelah diisi: jangan mengubah ramalan lama setelah aktualnya diketahui. Kalau cara menghitung diganti, tulis mulai periode mana. Rapat bulanan cukup membahas tiga hal: error terbesar dan sebabnya, arah bias tiga sampai enam periode terakhir, dan keputusan produksi berikutnya. Jangan jadikan rapat ini ajang mencari siapa yang salah menebak. Begitu orang takut salah, mereka akan memberi angka aman, dan ramalanmu kehilangan isinya.

### Tracking signal

Untuk memantau bias, hitung **tracking signal**, yaitu jumlah error dibagi MAE. Kalau nilainya terus membesar ke satu arah (sebagai patokan kasar, di luar -4 sampai 4), metodenya perlu ditinjau. Pada MA3 di atas: jumlah error 18,7 dibagi 3,85 = sekitar 4,8, tanda bahwa tren perlu ditangani.

### Di spreadsheet

```
=AVERAGE(B2:B4)                          moving average, ditaruh di baris bulan ke-4
=C4 + $H$1*(B4 - C4)                     SES: alpha di H1, hasil di baris berikutnya
=FORECAST.LINEAR(13; B2:B13; A2:A13)     garis tren
=FORECAST.ETS(A14; B2:B13; A2:A13)       exponential smoothing otomatis
=SUMPRODUCT(ABS(B5:B13 - C5:C13))/9      MAE
```

Ketersediaan fungsi ETS berbeda antar aplikasi spreadsheet, jadi periksa dokumentasi aplikasi yang kamu pakai.

## 8.11 Saat Data Sedikit atau Belum Ada

Banyak usaha keluarga tidak punya catatan bulanan yang bisa dipakai. Itu bukan alasan menunda.

- **Mulai mencatat sekarang.** Tanggal pesan, tanggal kirim, produk, jumlah, pelanggan, dan pesanan yang ditolak.
- **Gali bukti lama.** Nota, buku pesanan, mutasi rekening, percakapan pesanan. Tandai mana yang perkiraan.
- **Wawancarai ingatan.** Tanyakan bulan apa paling ramai dan paling sepi, dan mengapa. Perlakukan sebagai hipotesis.
- **Gunakan rentang dan skenario.** Rendah, tengah, tinggi, masing-masing dengan alasan.
- **Jangan meramal musim dari kurang dari dua siklus.** Dengan satu tahun data, kamu tidak bisa membedakan musim dari kebetulan.

Untuk produk baru di Studio Kanvas yang belum punya sejarah, pakai analogi (produk serupa sebelumnya), hitungan funnel (pengunjung, pendaftar, pembayar), dan uji kecil seperti di bab 6, lalu ganti asumsi dengan data secepatnya.

### Kapasitas dan penumpukan stok sebelum musim ramai

Ramalan musiman baru berguna kalau dibandingkan dengan kapasitas. Misalkan kapasitas produksi 350 lusin per kuartal, stok awal nol, sedangkan ramalan tahun depan 276,5, 318,8, 287,9, dan 438,9 lusin (angka ilustrasi). Kuartal keempat melebihi kapasitas sekitar 89 lusin.

Ada beberapa pilihan, dan semuanya harus diputuskan sebelum kuartal keempat tiba:

- Memproduksi lebih di kuartal ketiga, yang kapasitas sisanya sekitar 62 lusin, lalu menyimpannya.
- Menambah sisa kekurangan sekitar 27 lusin dari kapasitas menganggur kuartal kedua, atau dengan lembur atau tenaga sementara.
- Menerima pesanan lebih awal dengan uang muka, sehingga ramalan berubah menjadi kepastian.
- Menolak sebagian pesanan secara sadar, dimulai dari yang marginnya paling rendah.

Tiap pilihan punya biaya: tempat simpan, modal yang tertahan di stok, risiko lilin rusak atau warna tidak diminati, upah lembur, atau pelanggan kecewa. Ramalan tidak memilihkan. Ia hanya membuat masalahnya terlihat beberapa bulan lebih awal, saat pilihan masih banyak. Untuk barang yang dibuat jauh hari, dahulukan produk yang permintaannya paling stabil, seperti warna dasar, dan buat yang khusus belakangan. Cara mengelola kapasitas dan persediaan dibahas lebih dalam di C07 Operations Management.

## 8.12 Studi Kasus

### Kasus 1: Gudang penuh setelah akhir tahun (fiktif, angka ilustrasi)

Sebuah usaha lilin fiktif menjual 150 lusin pada Desember. Pemiliknya memakai moving average 3 bulan untuk Januari: (95 + 100 + 150) / 3 = 115 lusin, lalu memproduksi sesuai angka itu. Januari hanya laku 80 lusin. Rata-rata bergerak menyeret lonjakan musiman Desember ke bulan berikutnya. Yang seharusnya dilakukan: bersihkan data dari musim dengan indeks, ramal levelnya, lalu kalikan indeks Januari. Kalau indeks belum bisa dihitung, setidaknya lihat Januari tahun lalu.

### Kasus 2: Google Flu Trends

Google pernah memperkirakan tingkat penyakit mirip flu dari pola pencarian. Awalnya hasilnya tampak sangat baik dibanding data pengawasan kesehatan, tetapi kemudian model itu menaksir jauh terlalu tinggi, terutama pada musim 2012-2013. Peneliti, antara lain David Lazer dan rekan-rekannya dalam artikel tahun 2014 di jurnal *Science*, menunjuk beberapa hal: mencocokkan sangat banyak istilah pencarian ke sedikit data, serta perubahan pada mesin pencari dan perilaku pengguna. Pelajarannya untukmu: hubungan yang dipakai model bisa berubah, data yang besar tidak menggantikan pemeriksaan, dan model harus terus dibandingkan dengan kenyataan dan dengan baseline sederhana.

### Kasus 3: Ramalan pendaftar Studio Kanvas (fiktif, angka ilustrasi)

Tim memperpanjang tren tiga bulan pertama sebuah produk (pertumbuhan 30% per bulan) menjadi proyeksi dua tahun untuk bahan rekrutmen. Pemimpin tim menghitung: 1,3 pangkat 24 lebih dari 500 kali lipat. Ia meminta tiga skenario dengan asumsi funnel yang eksplisit, ramalan hanya enam bulan yang diperbarui tiap bulan, dan keputusan rekrutmen dikaitkan pada angka aktual yang tercapai, bukan pada proyeksi.

### Catatan untuk ketiga kasus

Ketiganya gagal, atau hampir gagal, bukan karena rumus yang salah hitung. Masalahnya ada pada anggapan bahwa pola yang dilihat akan terus berlaku: lonjakan akhir tahun dianggap level baru, hubungan antara pencarian dan penyakit dianggap tetap, dan pertumbuhan awal dianggap berlanjut dua tahun. Sebelum memakai sebuah ramalan untuk keputusan yang sulit dibatalkan, seperti membeli mesin atau merekrut orang tetap, tulis anggapan itu dalam satu kalimat, lalu tentukan tanda apa yang akan memberi tahu bahwa anggapannya sudah tidak berlaku.

Satu kebiasaan penutup: setiap kali menyerahkan ramalan kepada orang lain, sertakan empat hal dalam satu paragraf, yaitu angkanya, rentangnya, anggapan terpentingnya, dan tanggal kapan ramalan itu akan diperbarui. Penerima jadi tahu seberapa jauh boleh bergantung padanya, dan kamu punya janji yang jelas untuk kembali membandingkannya dengan kenyataan.

## 8.13 Kesalahan Umum

- Menyebut target sebagai forecast.
- Memakai data penjualan saat stok habis sebagai data permintaan.
- Memakai SES atau moving average pada data bertren atau bermusim lalu heran selalu meleset.
- Menilai model dari kecocokan pada data latih saja.
- Membandingkan metode pada periode yang berbeda.
- Memakai MAPE untuk produk yang sering terjual nol.
- Memberi satu angka tanpa rentang.
- Menyesuaikan ramalan tanpa mencatat alasan.
- Tidak pernah kembali membandingkan ramalan dengan kenyataan.
- Memperpanjang tren jauh melampaui data.

## Rangkuman

- Forecast adalah perkiraan paling mungkin, berbeda dari target dan rencana.
- Data urut waktu bisa memuat level, tren, musiman, siklus, noise, dan kejadian khusus. Gambar dulu.
- Tetapkan baseline naive atau seasonal naive. Model harus mengalahkannya.
- Moving average dan SES cocok untuk deret tanpa tren dan musiman. Holt menangani tren, Holt-Winters menambah musiman.
- Dekomposisi: hitung indeks musiman, bersihkan data dari musim, cari tren, kalikan kembali.
- Ukur bias dan besar error (MAE, RMSE, MAPE), uji pada data yang tidak dipakai, menurut urutan waktu.
- Sampaikan rentang, turunkan ke keputusan produksi, dan jalankan rutinitas bulanan.

## Glosarium

| Istilah | Arti singkat |
|---|---|
| Forecast horizon | Jarak waktu yang diramal |
| Trend / seasonality | Kecenderungan jangka panjang / pola berperiode tetap |
| Naive / seasonal naive | Ramalan = nilai terakhir / nilai periode setara sebelumnya |
| Moving average | Rata-rata beberapa periode terakhir |
| Exponential smoothing | Pembaruan ramalan dengan sebagian error terakhir |
| Alpha, beta | Konstanta penghalus untuk level dan tren |
| Seasonal index | Faktor pengali per musim |
| Deseasonalized | Data setelah pengaruh musim dibuang |
| Forecast error / bias | Aktual dikurangi ramalan / kecenderungan arah error |
| MAE, RMSE, MAPE | Ukuran besar error |
| Holdout | Data yang disisihkan untuk menguji |
| Forecast value added | Perbaikan yang dibawa suatu langkah peramalan |
| Tracking signal | Pemantau bias: jumlah error dibagi MAE |

## Soal Latihan

Kunci ada di file terpisah.

### Bagian A: Konsep

**A1.** Jelaskan perbedaan forecast, target, dan rencana dengan contoh dari usahamu atau usaha fiktif.

**A2.** Mengapa moving average selalu tertinggal pada deret yang terus naik?

**A3.** Apa yang terjadi pada SES bila alpha = 1? Bila alpha mendekati 0?

**A4.** Mengapa data latih dan data uji untuk deret waktu tidak boleh dibagi secara acak?

**A5.** Stok habis pada dua minggu terakhir bulan lalu. Apa akibatnya kalau angka penjualan bulan itu dipakai apa adanya, dan apa yang kamu lakukan?

### Bagian B: Hitungan

**B1.** Data enam minggu (lusin, ilustrasi terpisah): 40, 44, 42, 48, 46, 50. Hitung ramalan MA 3 untuk minggu 4 sampai 7, lalu MAE dan bias untuk minggu 4 sampai 6.

**B2.** Dengan data B1 dan SES alpha 0,3 (ramalan minggu 1 = 40), hitung ramalan minggu 2 sampai 7.

**B3.** Aktual empat periode: 100, 120, 80, 110. Metode A meramal 90, 130, 90, 100. Metode B meramal 100, 120, 80, 80. Hitung bias, MAE, RMSE, dan MAPE keduanya. Mana yang kamu pilih, dan bergantung pada apa?

**B4.** Indeks musiman kuartalan: 0,80, 1,00, 0,90, 1,30. Tren bebas musim = 500 + 10 t, dengan t = 13 untuk K1 tahun depan. Ramal keempat kuartal. Kalau aktual K1 ternyata 520, berapa angka bebas musimnya dan bagaimana dibanding tren?

**B5.** Ramalan bulan depan 240 lusin, RMSE 15 lusin, stok barang jadi sekarang 40 lusin. Dengan z = 1,645, berapa yang perlu diproduksi?

**B6.** Dengan metode Holt, alpha 0,4 dan beta 0,2, level lama 200, tren lama 10, aktual periode ini 220. Hitung level baru, tren baru, dan ramalan dua periode ke depan.

### Bagian C: Kasus

**C1. "Ramalan yang selalu tercapai."** Tim penjualan sebuah usaha fiktif diminta membuat forecast yang juga menjadi dasar bonus. Selama setahun aktual selalu 15% sampai 25% di atas forecast. Apa yang terjadi, apa akibatnya untuk produksi, dan bagaimana kamu mengubah sistemnya?

**C2. "Tahun pertama."** Kamu hanya punya 10 bulan catatan penjualan lilin, dengan satu bulan ketika ada pesanan instansi yang besar sekali. Kamu diminta merencanakan produksi tiga bulan ke depan. Jelaskan cara kerjamu, termasuk apa yang tidak akan kamu klaim.

## Tugas Lapangan: Mulai Peramalan Bulanan

Tugas ini sekaligus fondasi proyek mata kuliah.

### Langkah 1: Kumpulkan data

Pilih satu sampai tiga produk terpenting. Kumpulkan catatan bulanan atau mingguan dari sumber yang ada. Kalau belum ada, buat lembar catat ini dan mulai hari ini.

| Tanggal pesan | Produk | Jumlah diminta | Jumlah terkirim | Alasan selisih | Catatan khusus |
|---|---|---|---|---|---|
| | | | | | |

### Langkah 2: Wawancara ayahmu

Tanyakan bulan ramai dan sepi, pelanggan yang memesan berkala, dan cara beliau memutuskan jumlah produksi. Minta beliau menulis tebakannya untuk bulan depan sebelum kamu menghitung. Jelaskan bahwa tujuannya belajar dari beliau, bukan mengadu.

### Langkah 3: Grafik dan baseline

Gambar grafik garis, tandai kejadian khusus, dan hitung naive forecast.

### Langkah 4: Tiga ramalan berdampingan

Selama minimal tiga periode, tulis sebelum periode dimulai: ramalan naive, ramalan satu metode dari bab ini, dan tebakan ayahmu. Sesudahnya, hitung errornya.

### Langkah 5: Laporan dua halaman

Berisi grafik, metode, tabel error, rentang ramalan, keputusan produksi yang disarankan, dan keterbatasan data. Kirim kepada Claude sebagai dosen. Kalau kamu memilih proyek funnel dan A/B test, gunakan rutinitas yang sama untuk pendaftar atau pendapatan produk media atau AI-mu.

## Bacaan Lanjutan

- Rob J. Hyndman dan George Athanasopoulos, *Forecasting: Principles and Practice*. Tersedia daring dari penulisnya, contoh memakai R atau Python tergantung edisi.
- David R. Anderson dkk., *Statistics for Business and Economics*. Bab deret waktu dan peramalan.
- Nate Silver, *The Signal and the Noise*. Bacaan santai tentang mengapa ramalan berhasil atau gagal.

Di bab berikutnya kamu akan memakai rentang dan peluang dari ramalan untuk memilih tindakan: expected value, pohon keputusan, dan simulasi Monte Carlo.
