# Bab 2. Nilai Waktu Uang Lanjutan

> C03 Corporate Finance. Lanjutan dari PRE1 bab 3. Kamu diharapkan sudah paham bunga majemuk, present value, future value, dan cicilan dasar. Siapkan spreadsheet, karena banyak hitungan di bab ini lebih enak dicek di sana.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menilai rangkaian pembayaran tetap (anuitas), baik yang dibayar di akhir periode, di awal periode, maupun yang baru mulai beberapa periode lagi.
2. Menilai arus kas tanpa akhir (perpetuitas), dengan dan tanpa pertumbuhan, serta tahu batas pemakaiannya.
3. Menyusun tabel amortisasi dan menghitung sisa pokok pinjaman kapan saja.
4. Mengubah suku bunga antar periode dan menghitung suku bunga efektif tahunan.
5. Membongkar penawaran "bunga flat", biaya provisi, dan diskon pembayaran untuk menemukan biaya sebenarnya.
6. Menjaga konsistensi antara periode, waktu pembayaran, dan inflasi.

Ukuran keberhasilan: ketika ada tawaran "cicilan ringan, bunga cuma 1% sebulan", kamu bisa menghitung berapa sebenarnya dalam waktu lima menit.

## Cara Belajar Bab Ini

Alokasikan satu sampai dua minggu. Untuk setiap rumus, lakukan tiga hal: gambar garis waktunya, hitung dengan rumus, lalu cocokkan dengan fungsi spreadsheet atau dengan menjumlahkan satu per satu. Jangan menghafal rumus sebelum mengerti gambarnya. Sebagian besar kesalahan di dunia nyata bukan karena salah rumus, tetapi salah periode.

## 2.1 Garis Waktu dan Aturan Dasar

Rangkuman singkat dari PRE1:

```
FV = PV x (1 + r)^n
PV = FV / (1 + r)^n
```

Di sini r adalah suku bunga **per periode** dan n adalah **jumlah periode**. Tiga aturan yang dipakai sepanjang bab ini:

1. Uang hanya boleh dijumlahkan atau dibandingkan kalau sudah berada di **titik waktu yang sama**.
2. Untuk memindahkan uang ke masa depan, kalikan dengan (1 + r). Untuk menariknya ke belakang, bagi dengan (1 + r).
3. Periode r, periode n, dan frekuensi pembayaran harus **sama**. Kalau cicilannya bulanan, r harus bulanan dan n dalam bulan.

### Garis waktu

Biasakan menggambar. Angka 0 berarti hari ini. Angka 1 berarti **akhir** periode pertama.

```
Waktu :   0        1        2        3
          |--------|--------|--------|
Kas   : -10 juta  +4 juta  +4 juta  +4 juta
```

Arus kas keluar diberi tanda minus, arus kas masuk plus. Tanda ini penting di spreadsheet.

### Arus kas tidak rata

Kalau jumlahnya berbeda tiap periode, hitung satu per satu lalu jumlahkan. Contoh: sebuah proyek konten diharapkan menghasilkan 10, 15, 20, 20, dan 20 juta di akhir tahun 1 sampai 5, dengan tingkat diskonto 12% per tahun (ilustrasi terpisah).

| Tahun | Arus kas (juta) | Faktor diskonto | PV (juta) |
|---|---|---|---|
| 1 | 10 | 0,8929 | 8,93 |
| 2 | 15 | 0,7972 | 11,96 |
| 3 | 20 | 0,7118 | 14,24 |
| 4 | 20 | 0,6355 | 12,71 |
| 5 | 20 | 0,5674 | 11,35 |
| Total | 85 | | 59,18 |

**Faktor diskonto** adalah 1 / (1 + r)^n, yaitu nilai hari ini dari satu rupiah yang diterima pada periode n. Uang Rp 85 juta yang datang bertahap itu setara sekitar Rp 59,18 juta hari ini. Cara memakainya untuk memutuskan investasi ada di bab 5.

Kalau arus kasnya berpola, ada jalan pintas. Itulah isi tiga subbab berikut.

### Memindahkan semua ke satu titik

Kamu boleh memilih titik waktu mana saja sebagai titik temu, asalkan semua jumlah dipindahkan ke sana. Misalkan ada dua pembayaran: Rp 10.000.000 hari ini dan Rp 10.000.000 di akhir tahun ke-2, dengan r 10% per tahun (ilustrasi terpisah).

```
Di titik 0 : 10.000.000 + 10.000.000 / 1,10^2 = 18.264.463
Di titik 2 : 10.000.000 x 1,10^2 + 10.000.000 = 22.100.000
Cek        : 18.264.463 x 1,21                = 22.100.000
```

Kedua angka itu menyatakan hal yang sama pada waktu berbeda. Yang salah adalah menjumlahkannya menjadi Rp 20.000.000 lalu menyebutnya nilai. Titik 0 paling sering dipakai karena keputusan dibuat hari ini.

## 2.2 Anuitas Biasa

**Anuitas** (annuity) adalah rangkaian pembayaran yang **jumlahnya sama**, dengan **jarak waktu yang sama**, selama **jumlah periode tertentu**. Cicilan motor, sewa bulanan, retainer klien, dan tabungan rutin adalah contohnya. Kalau pembayaran terjadi di **akhir** tiap periode, disebut **anuitas biasa** (ordinary annuity).

### Present value anuitas

```
PV = C x [1 - (1 + r)^(-n)] / r
```

C adalah pembayaran per periode. Bagian setelah C disebut **faktor anuitas**: nilai hari ini dari Rp 1 yang diterima setiap periode selama n periode.

Dari mana rumus itu datang? Bayangkan dua aliran tanpa akhir: satu mulai periode 1, satu lagi mulai periode n + 1. Selisihnya adalah pembayaran periode 1 sampai n. Kamu akan melihatnya lagi di 2.4.

### Contoh: retainer dua tahun

Studio Kanvas (fiktif) ditawari kontrak pemeliharaan Rp 5.000.000 per bulan selama 24 bulan, dibayar di akhir bulan. Tingkat diskonto 1% per bulan (ilustrasi terpisah).

```
Faktor anuitas = [1 - 1,01^(-24)] / 0,01 = 21,2434
PV             = 5.000.000 x 21,2434     = 106.216.937
```

Total nominalnya Rp 120.000.000, tetapi setara sekitar Rp 106,2 juta hari ini. Kalau ada pihak yang mau membayar Rp 110.000.000 sekaligus sekarang untuk pekerjaan yang sama, itu lebih bernilai, selama kamu yakin asumsi 1% per bulan mencerminkan biaya menunggu dan risikomu.

### Future value anuitas

```
FV = C x [(1 + r)^n - 1] / r
```

Kalau Rp 5.000.000 itu disisihkan tiap akhir bulan dengan hasil 1% per bulan selama 24 bulan:

```
FV = 5.000.000 x 26,9735 = 134.867.000 (dibulatkan)
```

Hubungan keduanya: FV = PV x (1 + r)^n. Gunakan ini untuk memeriksa hitungan.

### Menabung menuju target

Kalau yang diketahui targetnya, balik rumusnya:

```
C = FV / {[(1 + r)^n - 1] / r}
```

Dina ingin mengumpulkan Rp 60.000.000 dalam 24 bulan untuk dana penggantian alat, dengan hasil simpanan 0,5% per bulan (ilustrasi terpisah, cek imbal hasil simpanan yang terbaru).

```
C = 60.000.000 / 25,4320 = 2.359.237 per bulan
```

Tanpa hasil sama sekali, ia perlu Rp 2.500.000. Selisihnya bantuan bunga. Dana cadangan seperti ini dikenal sebagai **sinking fund**.

### Seberapa peka hasilnya

Pada retainer 24 bulan tadi, ubah tingkat diskontonya (ilustrasi terpisah).

| r per bulan | Faktor anuitas | PV (juta) |
|---|---|---|
| 0% | 24,0000 | 120,00 |
| 0,5% | 22,5629 | 112,81 |
| 1% | 21,2434 | 106,22 |
| 2% | 18,9139 | 94,57 |

Makin tinggi r, makin kecil nilai pembayaran yang jauh. Kalau dua pihak berbeda pendapat tentang nilai sebuah kontrak, sering kali yang berbeda bukan hitungannya, melainkan r. Bicarakan r secara terbuka: seberapa yakin klien bertahan 24 bulan, dan apa yang kamu lepaskan untuk menunggu.

Perhatikan juga bahwa risiko klien berhenti bukan sekadar soal r. Kalau kemungkinan berhentinya nyata, lebih jujur membuat beberapa skenario, misalnya berhenti di bulan ke-6, ke-12, dan penuh, lalu menimbangnya dengan peluang masing-masing. Teknik skenario dibahas di bab 6.

## 2.3 Anuitas di Awal Periode dan Anuitas Tertunda

### Anuitas dibayar di muka

Sewa biasanya dibayar di **awal** periode. Ini disebut **annuity due**. Karena setiap pembayaran datang satu periode lebih cepat, nilainya lebih tinggi:

```
PV annuity due = PV anuitas biasa x (1 + r)
FV annuity due = FV anuitas biasa x (1 + r)
```

Untuk retainer di atas, kalau dibayar di awal bulan:

```
PV = 106.216.937 x 1,01 = 107.279.106
```

Bedanya sekitar Rp 1,06 juta hanya karena waktu penagihan. Untuk software company, menagih retainer di awal bulan adalah perbaikan yang murah, asal klien setuju.

### Anuitas tertunda

Kadang pembayaran baru mulai setelah masa tunggu. Misalnya pelanggan membayar lisensi Rp 4.000.000 per bulan selama 36 bulan, tetapi pembayaran pertama baru di akhir bulan ke-7 karena 6 bulan pertama masa implementasi.

Kerjakan dua langkah:

1. Hitung anuitas biasa. Hasilnya berada di **satu periode sebelum pembayaran pertama**, yaitu akhir bulan ke-6.
2. Diskontokan lagi ke hari ini.

Dengan r = 1% per bulan (ilustrasi terpisah):

```
Nilai di bulan ke-6 = 4.000.000 x 30,1075  = 120.430.020
Nilai hari ini      = 120.430.020 / 1,01^6 = 113.450.527 (dibulatkan)
```

Kesalahan paling sering adalah mendiskontokan 7 periode. Ingat: rumus anuitas sudah "mundur satu langkah" sendiri.

### Potong rangkaian yang rumit

Arus kas nyata sering campuran: uang muka, cicilan rata, lalu pelunasan besar di akhir (**balloon payment**). Pecah menjadi bagian-bagian, nilai masing-masing, lalu jumlahkan di hari ini.

```
PV = uang muka + C x faktor anuitas + balloon / (1 + r)^n
```

### Uang muka, cicilan, dan pelunasan akhir

Sebuah pemasok alat menawarkan uang muka Rp 5.000.000, lalu 12 cicilan Rp 1.000.000 di akhir bulan, ditambah pelunasan Rp 8.000.000 bersamaan dengan cicilan terakhir. Biaya uang pembeli 1,5% per bulan (ilustrasi terpisah). Berapa setara harga tunainya?

```
Uang muka                                  =  5.000.000
Cicilan   : 1.000.000 x 10,9075            = 10.907.505
Balloon   : 8.000.000 / 1,015^12           =  6.691.099
PV total                                   = 22.598.604
```

Total nominalnya Rp 25.000.000. Kalau penjual mau menerima tunai di bawah sekitar Rp 22,6 juta, tunai lebih murah pada biaya uang tersebut. Kalau harga tunainya Rp 24 juta, mencicil lebih murah. Balloon perlu diwaspadai: cicilan bulanannya tampak kecil, padahal ada tagihan besar menunggu. Siapkan dananya sejak awal dengan sinking fund.

## 2.4 Perpetuitas

**Perpetuitas** (perpetuity) adalah pembayaran tetap yang berlangsung **tanpa akhir**. Pembayaran pertama satu periode dari sekarang.

```
PV = C / r
```

Logikanya: kalau kamu punya Rp 25.000.000 yang menghasilkan 12% per tahun, kamu bisa mengambil Rp 3.000.000 setiap tahun selamanya tanpa menyentuh pokok. Maka aliran Rp 3.000.000 per tahun selamanya bernilai 3.000.000 / 0,12 = Rp 25.000.000.

Instrumen yang mendekati ini pernah ada. Pemerintah Inggris pernah menerbitkan obligasi tanpa jatuh tempo yang dikenal sebagai consols, dan sisa obligasi jenis itu baru dilunasi pada 2015.

### Mengapa "selamanya" masuk akal dipakai

Uang yang sangat jauh nilainya hari ini sangat kecil. Pada 12% per tahun, Rp 3.000.000 yang diterima 40 tahun lagi hanya bernilai sekitar Rp 32.000 hari ini. Jadi perpetuitas tidak menuntut kamu percaya usaha hidup abadi. Ia hanya pendekatan yang rapi untuk "sangat lama". Semakin kecil r, semakin berbahaya pendekatan ini, karena tahun-tahun jauh ikut menyumbang banyak.

### Perpetuitas bertumbuh

Kalau arus kas tumbuh dengan laju tetap g setiap periode:

```
PV = C1 / (r - g)        syarat: r > g
```

C1 adalah arus kas **periode pertama di depan**, bukan yang baru saja diterima. Kalau yang diketahui arus kas tahun ini (C0), maka C1 = C0 x (1 + g).

Contoh (ilustrasi terpisah): arus kas yang baru diterima Rp 3.000.000, tumbuh 4% per tahun, r = 12%.

```
C1 = 3.000.000 x 1,04           = 3.120.000
PV = 3.120.000 / (0,12 - 0,04)  = 39.000.000
```

Bandingkan dengan tanpa pertumbuhan: Rp 25.000.000.

### Sensitivitas yang harus kamu waspadai

Arus kas tahun depan Rp 3.000.000, r = 12%:

| Asumsi g | PV |
|---|---|
| 0% | 25.000.000 |
| 2% | 30.000.000 |
| 4% | 37.500.000 |
| 6% | 50.000.000 |

Mengubah g dari 0% ke 6% menggandakan nilai. Orang yang ingin nilai tinggi tinggal menaikkan g sedikit. Sebuah usaha tidak bisa tumbuh selamanya lebih cepat daripada ekonomi tempatnya berada, jadi g jangka sangat panjang harus rendah. Pemakaian rumus ini untuk menilai usaha dibahas di bab 10.

### Anuitas bertumbuh

Kalau pertumbuhan terjadi hanya selama n periode:

```
PV = C1 / (r - g) x [1 - ((1 + g) / (1 + r))^n]      untuk r tidak sama dengan g
```

Contoh: kontrak 5 tahun dengan bayaran tahun pertama Rp 20.000.000, naik 5% per tahun, r = 12% (ilustrasi terpisah).

```
PV = 20.000.000 / 0,07 x [1 - (1,05 / 1,12)^5] = 78.801.000 (dibulatkan)
```

Pembayarannya 20; 21; 22,05; 23,15; dan 24,31 juta. Coba diskontokan satu per satu, hasilnya sama.

## 2.5 Pinjaman dan Tabel Amortisasi

Pinjaman dengan cicilan tetap adalah anuitas dilihat dari sisi peminjam. Uang yang diterima hari ini sama dengan PV semua cicilan.

```
Cicilan C = Pokok / faktor anuitas = P x r / [1 - (1 + r)^(-n)]
```

### Contoh

Sebuah usaha meminjam Rp 36.000.000 selama 24 bulan dengan bunga 1,5% per bulan dari sisa pokok (ilustrasi terpisah, cek suku bunga pinjaman yang terbaru).

```
Faktor anuitas = [1 - 1,015^(-24)] / 0,015 = 20,0304
Cicilan        = 36.000.000 / 20,0304      = 1.797.268 per bulan
Total dibayar  = 24 x 1.797.268            = 43.134.424
Total bunga    = 43.134.424 - 36.000.000   =  7.134.424
```

Angka total dihitung dari cicilan sebelum dibulatkan.

### Tabel amortisasi

**Amortisasi** adalah pelunasan bertahap. Setiap cicilan terdiri dari bunga (sisa pokok x r) dan pengurang pokok (cicilan dikurangi bunga).

| Bulan | Cicilan | Bunga | Pokok | Sisa pokok |
|---|---|---|---|---|
| 0 | | | | 36.000.000 |
| 1 | 1.797.268 | 540.000 | 1.257.268 | 34.742.732 |
| 2 | 1.797.268 | 521.141 | 1.276.127 | 33.466.606 |
| 3 | 1.797.268 | 501.999 | 1.295.269 | 32.171.337 |
| 12 | 1.797.268 | 316.271 | 1.480.997 | 19.603.706 |
| 23 | 1.797.268 | 52.729 | 1.744.539 | 1.770.707 |
| 24 | 1.797.268 | 26.561 | 1.770.707 | 0 |

Selisih satu rupiah bisa muncul karena pembulatan.

Dua hal penting. Pertama, porsi bunga besar di awal dan mengecil. Kedua, setelah 12 bulan sisa pokok masih Rp 19,6 juta, lebih dari setengah, padahal separuh waktu sudah lewat.

### Sisa pokok tanpa tabel

Sisa pokok kapan pun sama dengan PV dari cicilan yang **belum dibayar**:

```
Sisa setelah bulan ke-12 = 1.797.268 x faktor anuitas 12 bulan = 19.603.706
```

Ini berguna kalau kamu ingin melunasi lebih awal. Tanyakan juga penalti pelunasan dipercepat, karena ketentuannya berbeda antar lembaga.

### Masa tenggang dan bunga saja

Sebagian pinjaman memberi **masa tenggang** (grace period): beberapa bulan pertama kamu hanya membayar bunga, atau tidak membayar sama sekali. Ini meringankan kas di awal, misalnya saat mesin baru belum menghasilkan, tetapi ada harganya.

Pakai pinjaman Rp 36.000.000 tadi, tenor 24 bulan, dengan 3 bulan pertama hanya bunga (ilustrasi terpisah).

```
Bulan 1-3  : bunga saja = 36.000.000 x 1,5%                 =    540.000
Bulan 4-24 : cicilan    = 36.000.000 / faktor anuitas 21 bln =  2.011.158
Total dibayar = 3 x 540.000 + 21 x 2.011.158                = 43.854.314
```

Total bunganya sekitar Rp 7,85 juta, lebih besar daripada Rp 7,13 juta tanpa masa tenggang, dan cicilan setelah tenggang naik. Suku bunga efektifnya sama, tetapi uangnya dipinjam lebih lama. Sebelum memilih tenggang, pastikan arus kas bulan ke-4 memang sanggup menanggung cicilan yang lebih besar.

Kalau selama tenggang tidak ada pembayaran sama sekali, bunga biasanya menumpuk ke pokok, sehingga pokok di awal cicilan sudah lebih besar. Cara penghitungannya bergantung pada perjanjian, jadi baca dan tanyakan.

### Kaitan dengan akuntansi

Ingat dari C01: hanya **bunga** yang menjadi beban di laporan laba rugi. Pengurangan pokok bukan beban, tetapi tetap menguras kas. Pinjaman bisa terasa "ringan" di laba dan berat di kas. Cek kemampuan bayar dari arus kas, bukan dari laba.

### Melunasi lebih cepat

Kembali ke pinjaman Rp 36.000.000. Kalau kamu mampu membayar Rp 2.300.000 per bulan, bukan Rp 1.797.268, dan perjanjian mengizinkan tanpa penalti (ilustrasi terpisah), berapa lama lunasnya?

```
=NPER(1,5%; -2300000; 36000000)   ->  sekitar 17,97 bulan
```

Jadi 18 bulan, dengan pembayaran terakhir lebih kecil. Total yang dibayar turun menjadi sekitar Rp 41,3 juta, dari Rp 43,1 juta. Manfaat itu harus ditimbang dengan hilangnya cadangan kas. Uang yang sudah masuk ke bank pemberi pinjaman tidak bisa ditarik lagi saat bahan baku mendadak mahal. Membandingkan bunga yang dihemat dengan risiko kehabisan kas adalah inti pengelolaan modal kerja di bab 7.

## 2.6 Frekuensi Bunga dan Suku Bunga Efektif

"Bunga 12% per tahun" belum cukup menjelaskan. Seberapa sering bunganya dihitung?

- **Suku bunga nominal** (stated atau nominal rate) adalah angka tahunan yang ditulis, tanpa memperhitungkan penggandaan di dalam tahun. Sering disebut APR di literatur asing.
- **Suku bunga efektif tahunan** (effective annual rate, EAR) adalah pertumbuhan sebenarnya selama satu tahun.

```
EAR = (1 + nominal / m)^m - 1
```

m adalah jumlah penggandaan per tahun.

| Penggandaan untuk nominal 12% | m | EAR |
|---|---|---|
| Tahunan | 1 | 12,00% |
| Semesteran | 2 | 12,36% |
| Triwulanan | 4 | 12,55% |
| Bulanan | 12 | 12,68% |
| Harian | 365 | 12,75% |

Ada juga **penggandaan kontinu**, FV = PV x e^(rt), yang banyak dipakai dalam teori keuangan. Untuk urusan sehari-hari, kamu cukup mengenal namanya.

### Dari bulanan ke tahunan

```
EAR = (1 + suku bunga bulanan)^12 - 1
```

| Per bulan | Dikali 12 | EAR |
|---|---|---|
| 1% | 12% | 12,68% |
| 1,5% | 18% | 19,56% |
| 2% | 24% | 26,82% |
| 3% | 36% | 42,58% |

Semakin tinggi bunganya, semakin lebar jarak antara "dikali 12" dan kenyataan.

### Dari tahunan ke bulanan

Jangan membagi 12 kalau yang diketahui adalah suku bunga efektif.

```
r bulanan = (1 + EAR)^(1/12) - 1
```

Untuk EAR 18%, r bulanan sekitar 1,389%, bukan 1,5%.

Aturan praktis: kalau angka tahunan adalah nominal dengan penggandaan bulanan, bagi 12. Kalau angka tahunan sudah efektif, pakai akar pangkat 12. Kalau tidak jelas, tanyakan.

### Membandingkan simpanan dengan pinjaman

EAR juga berlaku untuk sisi penerimaan. Simpanan berbunga 6% per tahun yang dibayarkan bulanan memberi EAR (1 + 0,005)^12 - 1 = sekitar 6,17%, sebelum pajak dan biaya (angka ilustrasi, cek imbal hasil dan pajak yang terbaru). Kalau pada saat yang sama usaha membayar pinjaman dengan EAR 19,56%, menyimpan uang lebih sambil berutang berarti membayar selisih sekitar 13 poin persentase atas uang yang sama. Sebagian kas memang perlu disimpan sebagai cadangan, dan selisih itu adalah harga rasa aman. Ketahui harganya, lalu putuskan berapa cadangan yang cukup.

## 2.7 Membongkar Biaya yang Tersembunyi

### Bunga flat

**Bunga flat** dihitung dari **pokok awal** sepanjang masa pinjaman, walaupun pokoknya terus dicicil. Penawaran semacam ini sering ditemui, misalnya pada pembiayaan kendaraan atau barang.

Pinjaman Rp 36.000.000, 24 bulan, "bunga flat 1% per bulan" (ilustrasi terpisah).

```
Bunga total = 36.000.000 x 1% x 24         =  8.640.000
Cicilan     = (36.000.000 + 8.640.000) / 24 =  1.860.000
```

Berapa bunga sebenarnya? Cari r yang membuat PV dari 24 cicilan Rp 1.860.000 sama dengan Rp 36.000.000. Tidak ada rumus aljabar langsung, jadi pakai spreadsheet:

```
=RATE(24; -1860000; 36000000)
```

Hasilnya sekitar 1,80% per bulan, atau EAR sekitar 23,84%. Hampir dua kali dari kesan "1% sebulan". Bandingkan dengan pinjaman 1,5% per bulan di 2.5: cicilannya Rp 1.797.268, lebih murah daripada "flat 1%".

Pemisah argumen di rumus spreadsheet bisa titik koma atau koma, tergantung pengaturan wilayah.

### Biaya di muka

**Provisi**, biaya administrasi, dan asuransi yang dipotong dari pencairan menaikkan biaya sebenarnya, karena uang yang kamu terima lebih sedikit sementara cicilannya tetap. Kalau pinjaman flat di atas dipotong provisi 3% (Rp 1.080.000):

```
=RATE(24; -1860000; 34920000)   ->  sekitar 2,07% per bulan
EAR                             ->  sekitar 27,8%
```

Cara yang benar membandingkan pinjaman: tulis **uang bersih yang diterima** dan **semua yang dibayar beserta tanggalnya**, lalu hitung satu angka EAR untuk masing-masing.

### Diskon pembayaran dari supplier

Supplier menawarkan "diskon 2% kalau bayar dalam 10 hari, kalau tidak bayar penuh dalam 30 hari". Melepas diskon berarti meminjam selama 20 hari dengan biaya 2 per 98.

```
Biaya per 20 hari = 2 / 98                = 2,04%
EAR               = (1 + 2/98)^(365/20) - 1 = sekitar 44,6%
```

Kalau pinjaman lain lebih murah daripada itu dan supplier memang menawarkan syarat ini, membayar cepat biasanya menguntungkan, asalkan kas cukup. Pengelolaan utang dagang dibahas di bab 7.

### Tunai atau cicil

Untuk memilih antara bayar tunai dan mencicil, bandingkan **nilai sekarang semua pembayaran** dengan harga tunai, memakai tingkat diskonto yang mencerminkan biaya uangmu. Contohnya ada di studi kasus.

### Pembiayaan syariah

Pembiayaan syariah memakai akad seperti jual beli dengan margin (murabahah) atau bagi hasil, bukan bunga. Secara hukum dan prinsip berbeda, tetapi untuk perencanaan kas kamu tetap bisa menghitung biaya efektif dari uang yang diterima dan dibayar, supaya tawaran bisa dibandingkan. Perbandingan sumber dana dibahas di bab 8. Ketentuan akad dan regulasinya, cek yang terbaru.

## 2.8 Mencari Variabel yang Tidak Diketahui

Lima variabel saling terkait: PV, FV, pembayaran (C), suku bunga (r), dan jumlah periode (n). Kalau empat diketahui, yang kelima bisa dicari.

| Dicari | Fungsi spreadsheet |
|---|---|
| Nilai sekarang | PV(rate; nper; pmt; fv; type) |
| Nilai masa depan | FV(rate; nper; pmt; pv; type) |
| Pembayaran per periode | PMT(rate; nper; pv; fv; type) |
| Suku bunga per periode | RATE(nper; pmt; pv; fv; type) |
| Jumlah periode | NPER(rate; pmt; pv; fv; type) |
| Efektif dari nominal | EFFECT(nominal; m) |
| Nominal dari efektif | NOMINAL(effective; m) |

Argumen type bernilai 0 untuk akhir periode dan 1 untuk awal periode.

### Aturan tanda

Uang yang kamu terima bertanda positif, uang yang kamu keluarkan negatif. Kalau RATE atau NPER menghasilkan galat, biasanya semua arus kas diberi tanda sama.

### Berapa lama melunasi

Kalau pinjaman Rp 30.000.000 berbunga 1,5% per bulan dan kamu sanggup membayar Rp 1.500.000 per bulan:

```
n = -ln(1 - P x r / C) / ln(1 + r)
  = -ln(1 - 30.000.000 x 0,015 / 1.500.000) / ln(1,015)
  = sekitar 23,96 bulan
```

Jadi 24 bulan, dengan pembayaran terakhir sedikit lebih kecil. Perhatikan syarat logisnya: cicilan harus lebih besar daripada bunga bulan pertama (Rp 450.000). Kalau tidak, utang tidak akan pernah lunas.

## 2.9 Inflasi dan Konsistensi

Inflasi membuat uang yang sama membeli lebih sedikit. PRE1 bab 4 membahas angkanya. Di sini yang penting adalah konsistensi.

- **Arus kas nominal** memasukkan kenaikan harga. Diskontokan dengan **suku bunga nominal**.
- **Arus kas riil** dinyatakan dalam daya beli hari ini. Diskontokan dengan **suku bunga riil**.

```
(1 + r nominal) = (1 + r riil) x (1 + inflasi)
```

Contoh: r nominal 12% dan inflasi 4% (ilustrasi terpisah) berarti r riil = 1,12 / 1,04 - 1 = sekitar 7,69%, bukan persis 8%. Mencampur arus kas riil dengan suku bunga nominal membuat nilai terlalu rendah. Sebaliknya membuat terlalu tinggi.

Konsistensi yang sama berlaku untuk hal lain:

- Arus kas setelah pajak didiskontokan dengan suku bunga setelah pajak. Cek aturan pajak terbaru.
- Arus kas rupiah didiskontokan dengan suku bunga rupiah, bukan suku bunga dolar.
- Arus kas berisiko tidak didiskontokan dengan suku bunga simpanan yang hampir bebas risiko (bab 3).

### Ringkasan rumus

| Pola arus kas | Nilai sekarang |
|---|---|
| Satu kali, periode n | C / (1 + r)^n |
| Anuitas biasa | C x [1 - (1 + r)^(-n)] / r |
| Anuitas di awal periode | anuitas biasa x (1 + r) |
| Anuitas mulai periode k + 1 | anuitas biasa / (1 + r)^k |
| Perpetuitas | C / r |
| Perpetuitas bertumbuh | C1 / (r - g) |
| Anuitas bertumbuh | C1 / (r - g) x [1 - ((1 + g)/(1 + r))^n] |

### Suku bunga yang bisa berubah

Suku bunga untuk arus kas yang lebih panjang tidak harus sama dengan yang pendek. Pinjaman tiga bulan dan pinjaman lima tahun bisa berbeda harganya, karena ketidakpastian dan permintaan berbeda. Untuk perhitungan usaha kecil, memakai satu r untuk seluruh periode biasanya cukup, asalkan kamu menyadarinya. Kalau suku bunga pinjamanmu mengambang, jangan memperlakukan cicilan hari ini sebagai angka tetap. Hitung juga skenario bunga naik beberapa poin, dan cek ketentuan penyesuaiannya di perjanjian.

Contoh: sisa pinjaman Rp 19.603.706 dengan 12 bulan tersisa. Kalau bunganya naik dari 1,5% menjadi 2% per bulan (ilustrasi terpisah):

```
Cicilan baru = 19.603.706 / faktor anuitas(2%; 12) = 19.603.706 / 10,5753 = 1.853.720
```

Naik sekitar Rp 56.000 per bulan dari Rp 1.797.268. Di pinjaman yang lebih besar dan lebih panjang, dampaknya jauh lebih terasa.

## 2.10 Contoh Terpadu

Dua contoh berikut menggabungkan beberapa alat sekaligus. Kerjakan sendiri dulu sebelum membaca langkahnya.

### Tiga tawaran pinjaman

Pelita Jaya butuh Rp 30.000.000 untuk menambah stok bahan menjelang musim ramai (ilustrasi terpisah, bukan tawaran nyata).

| Tawaran | Bunga | Tenor | Biaya di muka |
|---|---|---|---|
| A | 1,4% per bulan dari sisa pokok | 24 bulan | Provisi 2% |
| B | Flat 0,8% per bulan | 24 bulan | Tidak ada |
| C | 1,7% per bulan dari sisa pokok | 12 bulan | Tidak ada |

Langkahnya selalu sama: hitung cicilan, catat uang bersih yang diterima, lalu cari suku bunga yang menyamakan keduanya.

| Tawaran | Uang bersih | Cicilan | Total bunga dan biaya | Per bulan efektif | EAR |
|---|---|---|---|---|---|
| A | 29.400.000 | 1.480.000 | 6,13 juta | 1,57% | 20,6% |
| B | 30.000.000 | 1.490.000 | 5,76 juta | 1,46% | 18,9% |
| C | 30.000.000 | 2.785.000 | 3,42 juta | 1,70% | 22,4% |

Angka cicilan dibulatkan ke ribuan.

Ada tiga kejutan. Pertama, di sini tawaran flat (B) justru paling murah menurut EAR, karena angka flatnya cukup rendah. Jadi jangan menolak sesuatu hanya karena labelnya, hitunglah. Kedua, C membayar bunga paling sedikit dalam rupiah, tetapi EAR-nya paling tinggi. Total rupiah kecil karena uangnya dipinjam sebentar. Ketiga, cicilan C hampir dua kali B.

Pilihan akhirnya bergantung pada kas. Kalau stok itu baru berubah menjadi uang dalam empat sampai enam bulan, cicilan C sebesar Rp 2,8 juta bisa menekan. Kalau pinjaman hanya dibutuhkan sementara, tanyakan penalti pelunasan dipercepat pada A dan B, lalu hitung ulang EAR-nya dengan jadwal pelunasan yang kamu rencanakan. Ingat juga bahwa pada pinjaman flat, pelunasan lebih awal belum tentu menghapus bunga sisa. Itu tergantung perjanjiannya.

### Dana hari tua Pak Hasan

Dina ingin ayahnya kelak tidak bergantung pada kas pabrik. Asumsi (semuanya ilustrasi terpisah, bukan saran investasi):

- Mulai 10 tahun lagi, Pak Hasan menerima Rp 8.000.000 per bulan selama 15 tahun, di akhir tiap bulan.
- Dana menghasilkan 0,6% per bulan.
- Sudah ada tabungan Rp 50.000.000 hari ini.

**Langkah 1.** Berapa yang harus tersedia di akhir bulan ke-120? Ini PV anuitas 180 bulan.

```
V = 8.000.000 x [1 - 1,006^(-180)] / 0,006 = 8.000.000 x 109,8845 = 879.076.000
```

**Langkah 2.** Berapa nilai tabungan yang sudah ada saat itu?

```
50.000.000 x 1,006^120 = 102.501.000
```

**Langkah 3.** Kekurangannya ditutup dengan setoran bulanan selama 120 bulan.

```
Kekurangan = 879.076.000 - 102.501.000 = 776.575.000
Faktor FV  = (1,006^120 - 1) / 0,006   = 175,003
Setoran    = 776.575.000 / 175,003     = 4.437.500 per bulan (dibulatkan)
```

Perhatikan garis waktunya: anuitas penerimaan dinilai di bulan ke-120, lalu setoran menuju titik yang sama. Titik temu itu adalah kunci hampir semua soal bertahap.

**Peringatan inflasi.** Rp 8.000.000 sepuluh tahun lagi tidak membeli sebanyak Rp 8.000.000 hari ini. Kalau inflasi 3% per tahun, daya beli setara Rp 6.000.000 hari ini kira-kira menjadi Rp 8,06 juta saat itu. Selama masa pensiun pun harga terus naik, sehingga versi yang lebih teliti memakai suku bunga riil atau anuitas bertumbuh. Imbal hasil dan inflasi nyata tidak pasti, jadi cek yang terbaru dan hitung ulang secara berkala.

Dari sisi usaha, angka Rp 4,4 juta per bulan itu harus muncul dari kas Pelita Jaya atau sumber lain. Ia bersaing dengan pembelian alat dan cadangan kas. Keputusan pembagian hasil seperti ini dibahas di bab 9.

### Memeriksa hitungan

Sebelum mempercayai hasil, lakukan empat pemeriksaan cepat:

1. **Arah.** PV uang masa depan harus lebih kecil daripada nominalnya, selama suku bunganya positif.
2. **Batas.** PV anuitas tidak boleh melebihi C x n, dan tidak boleh melebihi C / r.
3. **Ekstrem.** Kalau suku bunga dinaikkan, PV harus turun dan cicilan harus naik.
4. **Balik arah.** Susun tabel beberapa periode dan pastikan saldonya berakhir nol.

Di spreadsheet, taruh suku bunga, tenor, dan pokok di sel tersendiri, lalu rujuk sel itu di rumus. Jangan mengetik angka langsung di dalam rumus. Dengan begitu kamu bisa mengubah satu asumsi dan melihat semua hasil bergerak, dan orang yang kamu delegasikan bisa memeriksa asumsinya.

### Menjelaskan hasil kepada orang lain

Hitungan yang benar belum tentu dipahami. Ketika menyampaikan hasil ke ayahmu atau rekan pendiri, jangan mulai dari rumus atau istilah EAR. Mulai dari perbandingan yang bisa dirasakan, lalu tunjukkan asumsinya. Contoh untuk tiga tawaran di atas: "Tawaran B total biayanya sekitar Rp 5,8 juta dengan cicilan Rp 1,49 juta sebulan. Tawaran C biayanya paling sedikit, tetapi cicilannya Rp 2,8 juta sebulan dan sebenarnya paling mahal kalau dihitung per tahun. Pilihan saya B, dengan syarat pesanan musim ramai sesuai perkiraan."

Sertakan selalu tiga hal: angka utamanya, asumsi yang paling menentukan, dan apa yang akan membuat kesimpulannya berubah. Kalau kamu meminta orang lain menyiapkan hitungan, minta format yang sama. Dengan begitu kamu bisa memeriksa keputusannya tanpa harus mengulang seluruh perhitungannya.

Terakhir, simpan lembar hitungnya bersama perjanjian asli. Enam bulan kemudian, ketika ada tawaran pelunasan atau pembiayaan ulang, kamu tidak perlu mulai dari nol, dan kamu bisa memeriksa apakah asumsi yang dulu dipakai ternyata benar.

## 2.11 Studi Kasus

### Kasus 1: Mesin cetak lilin, tunai atau cicil (fiktif, ilustrasi terpisah)

Sebuah penjual alat menawarkan mesin cetak lilin kepada Pelita Jaya dengan dua cara: tunai Rp 48.000.000, atau uang muka Rp 10.000.000 lalu 18 cicilan bulanan Rp 2.900.000 di akhir bulan. Penjualnya berkata, "Cicilannya ringan."

**Langkah 1: biaya pembiayaannya.** Yang sebenarnya dipinjam adalah 48.000.000 - 10.000.000 = Rp 38.000.000.

```
=RATE(18; -2900000; 38000000)   ->  sekitar 3,58% per bulan
EAR = 1,0358^12 - 1             ->  sekitar 52,5%
```

**Langkah 2: nilai sekarang cicilan pada biaya uang pembanding.** Misalkan Pelita Jaya bisa meminjam pada 1,5% per bulan.

```
PV = 10.000.000 + 2.900.000 x 15,6726 = 55.450.000 (dibulatkan)
```

Mencicil setara membayar Rp 55,45 juta hari ini, jauh di atas harga tunai Rp 48 juta.

**Langkah 3: kemampuan kas.** Di data baku C01, kas 31 Januari 2027 Rp 52.700.000. Membayar Rp 48 juta tunai hanya menyisakan Rp 4,7 juta, padahal utang usaha saja Rp 26 juta. Tunai dari kas sendiri berbahaya, walaupun lebih murah.

**Alternatif:** pinjaman 1,5% per bulan sebesar Rp 38 juta untuk membayar tunai, menawar harga cicilan, atau menunda pembelian sambil menabung. Jangan lupa pertanyaan yang lebih dulu: apakah mesinnya memang menambah nilai? Itu dijawab di bab 5 dan 6.

### Kasus 2: Klien minta diskon bayar tahunan (fiktif, ilustrasi terpisah)

Klien Studio Kanvas membayar retainer Rp 8.000.000 di awal setiap bulan. Ia menawarkan membayar setahun di muka sekaligus, Rp 86.400.000 (diskon 10% dari Rp 96.000.000).

Bandingkan PV 12 pembayaran bulanan (annuity due) dengan Rp 86.400.000.

| Biaya uang per bulan | PV bayar bulanan | Lebih baik secara hitungan |
|---|---|---|
| 1% | 90.941.000 | Bulanan |
| 2% | 86.295.000 | Tahunan di muka, selisih sangat tipis |
| 3% | 82.021.000 | Tahunan di muka |

Titik imbangnya sekitar 1,98% per bulan (EAR sekitar 26,5%). Artinya menerima tawaran itu sama dengan "meminjam" dari klien dengan biaya setahun sekitar 26,5%.

Hitungan ini belum memasukkan faktor lain:

- **Risiko berhenti di tengah jalan.** Kalau klien bisa memutus kontrak bulanan kapan saja, uang di muka lebih bernilai daripada angka di tabel.
- **Kewajiban.** Uang yang diterima di muka adalah pendapatan diterima di muka, bukan laba (C01). Kalau dihabiskan bulan pertama, sebelas bulan berikutnya bekerja tanpa pemasukan.
- **Ketentuan pengembalian.** Tulis apa yang terjadi kalau kontrak dibatalkan.
- **Alternatif.** Tawarkan diskon 5% dan lihat apakah klien tetap mau.

### Kasus 3: Membeli atau berlangganan (fiktif, ilustrasi terpisah)

Studio Kanvas membutuhkan perangkat kerja untuk tim desain. Pilihannya membeli seharga Rp 30.000.000, dengan perkiraan bisa dijual lagi Rp 6.000.000 di akhir bulan ke-36, atau menyewa Rp 1.100.000 di awal tiap bulan selama 36 bulan. Biaya uang 1% per bulan.

```
Beli : 30.000.000 - 6.000.000 / 1,01^36          = 30.000.000 - 4.193.500 = 25.806.500
Sewa : 1.100.000 x 30,1075 x 1,01                = 33.448.600 (dibulatkan)
```

Membeli lebih murah sekitar Rp 7,6 juta dalam nilai sekarang. Tetapi periksa apa yang belum dibandingkan secara adil: apakah sewa mencakup perbaikan dan penggantian, seberapa cepat perangkat usang, apakah nilai jual kembali Rp 6 juta realistis, dan apakah kas sanggup mengeluarkan Rp 30 juta sekaligus. Kalau nilai jual kembali ternyata nol, PV membeli menjadi Rp 30 juta, masih lebih murah. Menguji asumsi yang paling lemah seperti ini adalah pengantar analisis sensitivitas di bab 6.

## 2.12 Kesalahan Umum

- **Periode tidak cocok**: memakai bunga tahunan dengan jumlah bulan.
- **Membagi 12 suku bunga efektif**, padahal harus diakar.
- **Menganggap bunga flat sama dengan bunga efektif.**
- **Mengabaikan biaya di muka** saat membandingkan pinjaman.
- **Salah titik waktu pada anuitas tertunda**: mendiskontokan satu periode terlalu banyak.
- **Lupa membedakan awal dan akhir periode.**
- **Memakai arus kas C0 untuk perpetuitas bertumbuh**, padahal harus C1.
- **Memilih g yang terlalu tinggi**, atau mendekati r, sehingga nilainya meledak.
- **Menjumlahkan uang dari waktu berbeda** tanpa mendiskontokan.
- **Membandingkan cicilan terkecil**, bukan biaya efektif. Cicilan kecil sering berarti tenor panjang dan total lebih mahal.
- **Menganggap yang lebih murah pasti lebih aman.** Periksa dampaknya pada kas.

## Rangkuman

- Anuitas adalah pembayaran tetap berjarak sama selama periode tertentu. Rumus PV-nya menempatkan nilai satu periode sebelum pembayaran pertama.
- Pembayaran di awal periode bernilai (1 + r) kali pembayaran di akhir.
- Perpetuitas bernilai C / r. Dengan pertumbuhan, C1 / (r - g), hanya jika r lebih besar dari g, dan sangat peka terhadap asumsi.
- Cicilan pinjaman adalah anuitas. Sisa pokok sama dengan PV cicilan yang tersisa.
- EAR adalah ukuran yang adil untuk membandingkan biaya dengan frekuensi berbeda.
- Bunga flat, provisi, dan diskon pembayaran menyembunyikan biaya sebenarnya.
- Arus kas dan suku bunga harus konsisten dalam periode, inflasi, pajak, dan mata uang.

## Glosarium

| Istilah | Arti |
|---|---|
| Amortisasi | Pelunasan pinjaman secara bertahap |
| Anuitas | Pembayaran tetap berjarak sama selama sejumlah periode |
| Annuity due | Anuitas yang dibayar di awal periode |
| Balloon payment | Pelunasan besar di akhir masa pinjaman |
| Bunga flat | Bunga yang dihitung dari pokok awal sepanjang tenor |
| EAR | Suku bunga efektif tahunan |
| Faktor diskonto | Nilai hari ini dari satu rupiah di masa depan |
| Penggandaan | Proses bunga dihitung atas bunga sebelumnya |
| Perpetuitas | Pembayaran tanpa akhir |
| Provisi | Biaya yang dikenakan saat pinjaman diberikan |
| Sinking fund | Dana yang disisihkan rutin untuk tujuan tertentu |
| Suku bunga nominal | Angka tahunan sebelum memperhitungkan penggandaan |
| Suku bunga riil | Suku bunga setelah dikoreksi inflasi |
| Tenor | Jangka waktu pinjaman |

## Soal Latihan

Semua angka adalah ilustrasi terpisah.

### Bagian A: Konsep

1. Mengapa PV annuity due lebih besar daripada anuitas biasa?
2. Kapan rumus perpetuitas bertumbuh tidak boleh dipakai?
3. Mengapa bunga flat 1% per bulan lebih mahal daripada kelihatannya?
4. Jelaskan perbedaan suku bunga nominal, efektif, dan riil.

### Bagian B: Hitungan

5. Hitung PV dan FV dari Rp 2.000.000 per bulan selama 36 bulan pada 1% per bulan.
6. Berapa tabungan bulanan untuk mencapai Rp 100.000.000 dalam 36 bulan pada 0,5% per bulan?
7. Lisensi Rp 3.000.000 per bulan selama 12 bulan, pembayaran pertama di akhir bulan ke-4, r = 1% per bulan. Hitung PV.
8. Arus kas tahun depan Rp 50.000.000, tumbuh 3% selamanya, r = 15%. Hitung PV. Berapa kalau g = 6%?
9. Pinjaman Rp 24.000.000, 12 bulan, 1,5% per bulan atas sisa pokok. Hitung cicilan, bunga bulan pertama, dan sisa pokok setelah 6 bulan.
10. Pinjaman yang sama ditawarkan dengan bunga flat 0,9% per bulan. Hitung cicilan, suku bunga efektif per bulan, dan EAR. Mana yang lebih murah?
11. Syarat supplier: diskon 3% jika bayar dalam 7 hari, jatuh tempo 45 hari. Hitung EAR melepas diskon.

### Bagian C: Kasus

12. Pelita Jaya ditawari sewa gudang: Rp 24.000.000 dibayar di muka untuk dua tahun, atau Rp 1.150.000 di awal setiap bulan selama 24 bulan. Dengan biaya uang 1,5% per bulan, mana yang lebih murah? Faktor apa lagi yang kamu pertimbangkan?
13. Seorang pendiri Studio Kanvas berkata, "Produk ini akan menghasilkan Rp 200.000.000 setahun dan tumbuh 20% selamanya, jadi nilainya luar biasa." Dengan r = 18%, apa yang salah? Susun cara menilai yang lebih masuk akal dengan 5 tahun pertumbuhan 20% lalu 3% selamanya, dan hitung nilainya.

## Tugas Lapangan: Audit Biaya Uang

1. Daftar semua kewajiban berbayar usahamu (dan, kalau relevan, yang menjadi jaminan keluarga): pinjaman, cicilan alat, kartu kredit, sewa, syarat supplier.
2. Untuk tiap pinjaman, catat uang bersih diterima, jadwal pembayaran, dan biaya tambahan. Minta salinan perjanjiannya.
3. Hitung EAR tiap kewajiban dengan RATE dan EFFECT. Urutkan dari yang termahal.
4. Buat tabel amortisasi satu pinjaman di spreadsheet dan cocokkan sisa pokoknya dengan catatan pemberi pinjaman.
5. Tulis satu rekomendasi: kewajiban mana yang dilunasi, dinegosiasi, atau dibiarkan, beserta dampaknya pada kas bulanan.

Kalau belum ada pinjaman sama sekali, pakai satu brosur penawaran pembiayaan asli dan bongkar biayanya. Kirim hasilnya (boleh disamarkan) kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Richard A. Brealey, Stewart C. Myers, dan Franklin Allen, *Principles of Corporate Finance*. Bagian tentang cara menghitung present value.
- Jonathan Berk dan Peter DeMarzo, *Corporate Finance*. Bagian tentang nilai waktu uang dan suku bunga.
- Stephen A. Ross, Randolph W. Westerfield, dan Bradford D. Jordan, *Fundamentals of Corporate Finance*.

Di bab berikutnya kamu akan menjawab pertanyaan yang sengaja ditunda: dari mana angka tingkat diskonto berasal, dimulai dari hubungan risiko dan imbal hasil.
