# Bab 3. Bunga dan Nilai Waktu Uang

> PRE1 Matematika Bisnis. Bab ini memakai persentase dari bab 1 dan cara menyusun persamaan dari bab 2. Siapkan kalkulator yang punya tombol pangkat, atau spreadsheet.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan mengapa Rp 1.000.000 hari ini tidak sama nilainya dengan Rp 1.000.000 tahun depan.
2. Menghitung bunga tunggal dan bunga majemuk, dan mengenali kapan masing-masing dipakai.
3. Menghitung nilai masa depan (future value) dan nilai sekarang (present value) untuk satu jumlah uang.
4. Menghitung cicilan tetap, menyusun jadwal angsuran, dan menghitung total bunga yang dibayar.
5. Membedakan bunga flat dengan bunga efektif, sehingga tidak tertipu oleh angka yang terlihat kecil.
6. Menilai tawaran "bayar sekarang dapat diskon" atau "bayar tempo" dengan hitungan, bukan perasaan.

Ujian sederhana untuk dirimu sendiri di akhir bab: kalau ada yang menawarkan pinjaman "bunga cuma 1% per bulan", kamu otomatis bertanya, "1% dari apa?"

## Cara Belajar Bab Ini

Alokasikan satu sampai dua minggu. Bagian 3.1 sampai 3.5 adalah fondasi: kerjakan setiap contoh dengan kalkulator, jangan hanya dibaca. Bagian 3.7 sampai 3.10 adalah bagian yang paling sering dipakai dalam keputusan nyata, jadi bangun ulang jadwal angsurannya sendiri di spreadsheet. Kalau hasilmu beda beberapa rupiah, itu karena pembulatan dan tidak masalah. Kalau beda ribuan rupiah atau lebih, telusuri.

Semua angka tentang pabrik lilin di bab ini adalah **angka ilustrasi (ilustrasi terpisah)**, bukan data usaha keluargamu dan bukan tawaran bank mana pun. Suku bunga yang dipakai hanya untuk latihan. Untuk keputusan nyata, cek suku bunga, biaya, dan syarat yang terbaru dari pemberi pinjaman.

## 3.1 Mengapa Uang Punya Waktu

Seorang pelanggan memberi dua pilihan atas pesanan lilin: bayar Rp 30.000.000 satu tahun lagi, atau Rp 27.000.000 hari ini. Sekilas pilihan pertama lebih besar Rp 3.000.000. Tetapi uang yang diterima hari ini bisa dipakai untuk membeli bahan, diputar menjadi lilin, dijual, lalu menghasilkan uang lagi. Uang itu juga bisa dipakai melunasi utang sehingga bunga berhenti berjalan. Sementara itu, janji bayar setahun lagi mengandung kemungkinan tidak dibayar.

Ada tiga alasan uang hari ini lebih bernilai daripada uang yang sama di masa depan:

- **Kesempatan**: uang yang dipegang sekarang bisa dipakai untuk sesuatu yang memberi hasil. Hasil yang kamu lepaskan karena uangnya belum di tangan disebut **biaya peluang** (opportunity cost).
- **Inflasi**: harga barang cenderung naik, sehingga jumlah rupiah yang sama membeli lebih sedikit di kemudian hari. Ini dibahas di bab 4.
- **Risiko**: makin jauh waktunya, makin banyak hal yang bisa terjadi. Pelanggan bisa bangkrut, pindah, atau sekadar menunda terus.

Konsep yang merangkum ketiganya disebut **nilai waktu uang** (time value of money). Alat untuk menerjemahkannya menjadi angka adalah **suku bunga** (interest rate). Suku bunga adalah harga dari waktu: berapa tambahan yang diminta supaya seseorang mau menunggu, atau berapa yang harus dibayar supaya bisa memakai uang lebih dulu.

Akibat praktisnya satu: **uang pada waktu yang berbeda tidak boleh langsung dijumlahkan atau dibandingkan.** Sama seperti kamu tidak menjumlahkan rupiah dan dolar tanpa kurs, kamu tidak menjumlahkan rupiah tahun ini dan rupiah tahun depan tanpa "kurs waktu", yaitu suku bunga.

## 3.2 Istilah dan Garis Waktu

Lima istilah berikut akan muncul terus.

| Simbol | Istilah | Arti |
|---|---|---|
| PV | Present value, nilai sekarang | Jumlah uang pada titik awal |
| FV | Future value, nilai masa depan | Jumlah uang pada titik akhir |
| r | Suku bunga per periode | Ditulis desimal, 1% menjadi 0,01 |
| n | Jumlah periode | Banyaknya bulan, kuartal, atau tahun |
| A | Angsuran atau setoran tetap | Jumlah sama yang dibayar tiap periode |

Pokok pinjaman sering disebut **principal** dan ditulis P. Dalam rumus, P dan PV menunjuk hal yang sama.

Aturan terpenting: **r dan n harus memakai satuan periode yang sama.** Kalau n dihitung dalam bulan, r harus bunga per bulan. Kesalahan memasukkan bunga tahunan untuk periode bulanan adalah salah satu kesalahan paling mahal dalam spreadsheet.

Sebelum menghitung, gambar **garis waktu**. Tidak perlu indah.

```
Bulan:   0 ---- 1 ---- 2 ---- 3 ---- ... ---- 12
Uang:   +60jt  -A     -A     -A              -A
```

Tanda plus berarti uang masuk ke kamu, tanda minus berarti keluar. Garis waktu memaksa kamu menjawab: kapan uang bergerak, ke arah mana, dan berapa kali. Sebagian besar kebingungan hilang setelah gambarnya ada.

## 3.3 Bunga Tunggal

Pada **bunga tunggal** (simple interest), bunga selalu dihitung dari pokok awal saja. Bunga yang sudah terkumpul tidak ikut berbunga.

```
Bunga (I) = P x r x t
Jumlah akhir (FV) = P x (1 + r x t)
```

Di sini t adalah lama waktu, dalam satuan yang sama dengan r.

**Contoh 3.1.** Pelita Jaya meminjam Rp 20.000.000 dari kerabat dengan kesepakatan bunga tunggal 1% per bulan, dikembalikan sekaligus setelah 6 bulan.

```
Bunga        = 20.000.000 x 0,01 x 6 = 1.200.000
Jumlah bayar = 20.000.000 + 1.200.000 = 21.200.000
```

Kalau waktunya dalam hari, ubah ke pecahan tahun atau bulan. Pinjaman Rp 10.000.000 dengan bunga 12% per tahun selama 90 hari, dengan konvensi 360 hari, berbunga 10.000.000 x 0,12 x 90/360 = Rp 300.000. Sebagian kontrak memakai 365 hari, sehingga hasilnya sedikit berbeda. Baca kontraknya.

Bunga tunggal lazim muncul pada kesepakatan jangka pendek, denda, atau pinjaman informal. Ia mudah dihitung, tetapi tidak menggambarkan cara uang tumbuh kalau hasilnya diputar lagi.

## 3.4 Bunga Majemuk

Pada **bunga majemuk** (compound interest), bunga periode ini ditambahkan ke pokok, lalu periode berikutnya bunga dihitung dari jumlah yang sudah membesar itu. Bunga berbunga.

Lihat Rp 20.000.000 dengan 1% per bulan:

| Bulan | Saldo awal (Rp) | Bunga 1% (Rp) | Saldo akhir (Rp) |
|---|---|---|---|
| 1 | 20.000.000 | 200.000 | 20.200.000 |
| 2 | 20.200.000 | 202.000 | 20.402.000 |
| 3 | 20.402.000 | 204.020 | 20.606.020 |

Setiap bulan bunganya sedikit lebih besar. Karena tiap periode saldo dikalikan (1 + r), setelah n periode:

```
FV = PV x (1 + r)^n
```

**Contoh 3.2.** Kalau pinjaman di Contoh 3.1 dihitung majemuk bulanan selama 6 bulan:

```
FV = 20.000.000 x (1,01)^6 = 21.230.403
```

Selisihnya dengan bunga tunggal hanya sekitar Rp 30.000. Untuk jangka pendek dan bunga rendah, keduanya hampir sama. Bedanya membesar seiring waktu.

**Contoh 3.3.** Rp 50.000.000 ditanam dengan hasil 10% per tahun.

| Tahun | Bunga tunggal (Rp) | Bunga majemuk (Rp) | Selisih (Rp) |
|---|---|---|---|
| 1 | 55.000.000 | 55.000.000 | 0 |
| 2 | 60.000.000 | 60.500.000 | 500.000 |
| 3 | 65.000.000 | 66.550.000 | 1.550.000 |
| 4 | 70.000.000 | 73.205.000 | 3.205.000 |
| 5 | 75.000.000 | 80.525.500 | 5.525.500 |

Bunga tunggal tumbuh seperti garis lurus, yaitu fungsi linear yang sudah kamu kenal di bab 2. Bunga majemuk tumbuh melengkung ke atas, yaitu fungsi eksponensial. Dalam jangka panjang lengkungan itu yang menentukan, baik saat menguntungkanmu (tabungan, laba yang ditanam kembali) maupun saat merugikanmu (utang yang bunganya tidak dibayar).

### Aturan 72

Untuk perkiraan cepat berapa lama uang menjadi dua kali lipat, bagi 72 dengan suku bunga dalam persen.

```
Waktu dobel (periode) kira-kira = 72 / r%
```

Pada 8% per tahun, sekitar 9 tahun. Pada 2% per bulan, sekitar 36 bulan. Ini pendekatan, bukan rumus pasti, tetapi cukup tajam untuk mengecek apakah sebuah janji masuk akal. Kalau seseorang menawarkan investasi yang "menggandakan uang dalam 6 bulan", itu setara sekitar 12% per bulan secara majemuk. Janji setinggi itu patut dicurigai keras.

## 3.5 Frekuensi Penggandaan: Bunga Nominal dan Efektif

Dua tawaran sama-sama menulis "12% per tahun". Yang satu menghitung bunga sekali setahun, yang lain 1% setiap bulan. Hasilnya berbeda.

- Sekali setahun: Rp 100 menjadi Rp 112,00.
- 1% tiap bulan: Rp 100 x (1,01)^12 = Rp 112,68.

Angka 12% yang ditulis tanpa memperhitungkan penggandaan disebut **bunga nominal**. Angka 12,68% yang benar-benar terjadi dalam setahun disebut **bunga efektif tahunan** (effective annual rate, EAR).

```
EAR = (1 + r_nominal / m)^m - 1
```

Di sini m adalah jumlah penggandaan dalam setahun.

| Bunga nominal 12% per tahun, digandakan | m | EAR |
|---|---|---|
| Tahunan | 1 | 12,00% |
| Semesteran | 2 | 12,36% |
| Kuartalan | 4 | 12,55% |
| Bulanan | 12 | 12,68% |
| Harian | 365 | 12,75% |

Selalu bandingkan tawaran dalam bunga efektif pada periode yang sama. Pembahasan suku bunga efektif yang lebih dalam ada di C03 Corporate Finance bab 2.

## 3.6 Nilai Sekarang: Membalik Waktu

Kalau FV = PV x (1 + r)^n, maka dengan aljabar sederhana dari bab 2:

```
PV = FV / (1 + r)^n
```

Proses ini disebut **diskonto** (discounting), dan r yang dipakai disebut **tingkat diskonto** (discount rate). Pertanyaannya: berapa uang yang harus saya pegang hari ini supaya setara dengan sekian di masa depan?

**Contoh 3.4.** Kembali ke pelanggan tadi: Rp 27.000.000 hari ini atau Rp 30.000.000 setahun lagi. Misalkan uang di usaha bisa menghasilkan atau menghemat 1% per bulan.

```
PV dari 30.000.000 = 30.000.000 / (1,01)^12 = 26.623.477
```

Nilai sekarang janji itu sekitar Rp 26,6 juta, lebih kecil dari Rp 27 juta tunai. Jadi ambil yang tunai, apalagi risiko gagal bayar belum diperhitungkan.

Bisa juga dicek dari arah sebaliknya: Rp 27.000.000 x (1,01)^12 = Rp 30.424.276, lebih besar daripada Rp 30.000.000. Kesimpulannya sama.

### Memilih tingkat diskonto

Angka r menentukan kesimpulan, jadi pilih dengan sadar. Pertanyaan penuntunnya: kalau uang itu ada di tangan sekarang, apa penggunaan terbaik yang realistis?

- Kalau usaha punya utang berbunga, melunasinya memberi "hasil" sebesar bunga itu.
- Kalau tidak punya utang dan uang akan diam di rekening, hasilnya hanya bunga simpanan.
- Kalau uang bisa dipakai membeli bahan untuk pesanan yang sekarang ditolak karena kekurangan modal, hasilnya bisa jauh lebih tinggi.

Kalau ragu, hitung dengan dua atau tiga nilai r. Kalau keputusannya sama, kamu boleh tenang. Kalau berubah, berarti keputusan itu peka terhadap asumsi dan perlu dipikirkan lebih matang. Untuk Contoh 3.4, pada r = 0,5% per bulan, PV janji itu sekitar Rp 28,26 juta, sehingga menunggu terlihat lebih baik (dengan catatan pelanggan benar-benar membayar).

## 3.7 Tempo Supplier dan Diskon Bayar Cepat

Supplier sering menawarkan: "Bayar 30 hari lagi boleh, tetapi kalau bayar sekarang potong 2%." Banyak pemilik usaha memilih tempo karena terasa gratis. Hitung dulu.

**Contoh 3.5.** Tagihan Rp 10.000.000. Bayar sekarang cukup Rp 9.800.000. Menunda 30 hari berarti membayar Rp 200.000 lebih mahal untuk "meminjam" Rp 9.800.000.

```
Bunga tersirat per 30 hari = 200.000 / 9.800.000 = 2,04%
Disetahunkan sederhana     = 2,04% x 12 = 24,5%
Disetahunkan majemuk       = (1,0204)^12 - 1 = 27,4%
```

Perhatikan pembaginya 9.800.000, bukan 10.000.000, karena itulah uang yang sebenarnya kamu pinjam. Kalau kamu bisa memperoleh dana dengan biaya jauh di bawah angka itu, atau kas menganggur, ambil diskonnya. Kalau kas sangat ketat dan sumber dana lain lebih mahal atau tidak ada, memakai tempo masuk akal. Keputusan ini juga menyangkut hubungan dengan supplier, yang tidak muncul di rumus. Pengelolaan utang dagang dan piutang dibahas di C02 bab 7 dan C03 bab 7.

Logika yang sama berlaku terbalik. Kalau kamu memberi pelanggan tempo 30 hari tanpa beda harga, kamu memberi pinjaman tanpa bunga.

## 3.8 Rangkaian Pembayaran Tetap

Banyak arus uang berbentuk jumlah yang sama, berulang dalam jarak yang sama: menabung tiap bulan, membayar cicilan, menerima sewa. Rangkaian seperti ini disebut **anuitas** (annuity). Di bab ini anggap pembayaran terjadi di **akhir** tiap periode, yang disebut anuitas biasa.

### Nilai masa depan dari setoran rutin

Kalau kamu menyetor A setiap periode, setoran pertama berbunga paling lama dan setoran terakhir belum berbunga. Jumlah semuanya bisa diringkas menjadi:

```
FV anuitas = A x [ (1 + r)^n - 1 ] / r
```

**Contoh 3.6.** Studio Kanvas (fiktif, ilustrasi terpisah) menyisihkan Rp 2.000.000 tiap akhir bulan selama 24 bulan dengan hasil 0,5% per bulan.

```
FV = 2.000.000 x [ (1,005)^24 - 1 ] / 0,005 = 50.863.910
```

Total setoran Rp 48.000.000. Selisih sekitar Rp 2,86 juta adalah hasil bunga.

### Mencari besarnya setoran untuk sebuah target

Pelita Jaya ingin punya Rp 60.000.000 dalam dua tahun untuk mengganti cetakan dan tungku. Dengan hasil 0,5% per bulan:

```
A = Target x r / [ (1 + r)^n - 1 ]
A = 60.000.000 x 0,005 / [ (1,005)^24 - 1 ] = 2.359.237 per bulan
```

Cara ini sering disebut **dana cadangan** atau *sinking fund*. Manfaat terbesarnya bukan bunganya, tetapi kebiasaan: mesin rusak tidak lagi menjadi krisis.

### Nilai sekarang dari rangkaian pembayaran

```
PV anuitas = A x [ 1 - (1 + r)^-n ] / r
```

Pangkat negatif artinya satu dibagi pangkat positifnya. Di spreadsheet ditulis (1+r)^-n.

**Contoh 3.7.** Seorang pelanggan menawarkan mencicil Rp 3.000.000 per bulan selama 24 bulan untuk pesanan besar. Dengan tingkat diskonto 1% per bulan:

```
PV = 3.000.000 x [ 1 - (1,01)^-24 ] / 0,01 = 63.730.162
```

Jumlah nominalnya Rp 72.000.000, tetapi nilai sekarangnya sekitar Rp 63,7 juta. Kalau ada pembeli lain menawarkan Rp 66.000.000 tunai untuk barang yang sama, yang tunai lebih baik.

Variasi lain seperti anuitas di awal periode dan pembayaran selamanya (perpetuitas) dibahas di C03 bab 2.

## 3.9 Cicilan dan Jadwal Angsuran

Saat meminjam, jumlah yang diterima hari ini adalah nilai sekarang dari semua cicilan. Maka rumus PV anuitas tinggal dibalik:

```
A = P x r / [ 1 - (1 + r)^-n ]
```

**Contoh 3.8.** Pinjaman Rp 60.000.000, bunga efektif 1% per bulan dari sisa pokok, 12 bulan.

```
A = 60.000.000 x 0,01 / [ 1 - (1,01)^-12 ] = 5.330.927
```

Setiap cicilan terdiri dari dua bagian: **bunga** atas sisa pokok, dan **pelunasan pokok** dari sisanya. Jadwalnya disebut **tabel amortisasi**.

| Bulan | Cicilan (Rp) | Bunga (Rp) | Pokok (Rp) | Sisa pokok (Rp) |
|---|---|---|---|---|
| 1 | 5.330.927 | 600.000 | 4.730.927 | 55.269.073 |
| 2 | 5.330.927 | 552.691 | 4.778.237 | 50.490.836 |
| 3 | 5.330.927 | 504.908 | 4.826.019 | 45.664.817 |
| 4 | 5.330.927 | 456.648 | 4.874.279 | 40.790.538 |
| 5 | 5.330.927 | 407.905 | 4.923.022 | 35.867.516 |
| 6 | 5.330.927 | 358.675 | 4.972.252 | 30.895.264 |
| 7 | 5.330.927 | 308.953 | 5.021.975 | 25.873.289 |
| 8 | 5.330.927 | 258.733 | 5.072.194 | 20.801.095 |
| 9 | 5.330.927 | 208.011 | 5.122.916 | 15.678.178 |
| 10 | 5.330.927 | 156.782 | 5.174.146 | 10.504.033 |
| 11 | 5.330.927 | 105.040 | 5.225.887 | 5.278.146 |
| 12 | 5.330.927 | 52.781 | 5.278.146 | 0 |

Total dibayar Rp 63.971.128, jadi total bunga sekitar Rp 3.971.128.

Amati polanya. Cicilan tetap, tetapi porsi bunga mengecil dan porsi pokok membesar. Ini penting saat ingin melunasi lebih cepat: penghematan bunga paling besar kalau dilakukan di awal. Cek juga apakah ada denda pelunasan dipercepat.

Penting untuk pembukuan: hanya bagian **bunga** yang merupakan beban. Bagian pokok adalah pengurangan utang, bukan biaya. Kalau kamu mencatat seluruh cicilan sebagai biaya, laba akan terlihat lebih kecil daripada kenyataan.

### Pengaruh tenor

**Tenor** adalah lama pinjaman.

| Tenor | Cicilan per bulan (Rp) | Total bunga (Rp) |
|---|---|---|
| 12 bulan | 5.330.927 | 3.971.128 |
| 24 bulan | 2.824.408 | 7.785.800 |
| 36 bulan | 1.992.859 | 11.742.909 |

Tenor panjang meringankan kas bulanan tetapi memperbesar total bunga. Tidak ada yang selalu benar. Pilih tenor yang cicilannya masih aman pada bulan penjualan paling sepi, bukan pada bulan paling ramai.

## 3.10 Bunga Flat Melawan Bunga Efektif

Pada **bunga flat**, bunga setiap bulan dihitung dari pokok **awal**, walaupun pokok sudah banyak dilunasi.

```
Cicilan flat = P / n + P x r_flat
```

**Contoh 3.9.** Rp 60.000.000, "bunga cuma 1% per bulan flat", 12 bulan.

```
Cicilan     = 60.000.000 / 12 + 60.000.000 x 0,01 = 5.600.000
Total bayar = 67.200.000
Total bunga = 7.200.000
```

Bandingkan dengan Contoh 3.8 yang juga "1% per bulan" tetapi efektif: total bunga hanya Rp 3.971.128. Angka persentasenya sama, biayanya hampir dua kali lipat.

Berapa bunga efektif yang setara dengan cicilan Rp 5.600.000? Kita mencari r yang membuat nilai sekarang 12 cicilan sama dengan Rp 60.000.000. Persamaan ini tidak bisa diselesaikan dengan aljabar biasa, jadi pakai fungsi RATE di spreadsheet atau coba-coba. Hasilnya sekitar **1,79% per bulan**, atau sekitar 21,5% per tahun nominal dan 23,7% efektif tahunan.

Pelajarannya: bunga flat 1% bukan bunga 1%. Sebagai perkiraan kasar, bunga efektif sering mendekati 1,7 sampai 1,9 kali bunga flat, tergantung tenor dan besarnya bunga. Jangan pakai perkiraan itu untuk memutuskan, hitung yang sebenarnya.

Selain bunga, tanyakan biaya lain: provisi, administrasi, asuransi, biaya notaris, denda terlambat. Biaya yang dipotong di muka membuat uang yang kamu terima lebih kecil daripada pokok yang kamu cicil, sehingga biaya sebenarnya naik lagi. Produk pembiayaan syariah memakai akad dan istilah berbeda, tetapi arus kasnya tetap bisa dan perlu dihitung dengan cara yang sama agar bisa dibandingkan. Ketentuan produk pembiayaan berubah, cek yang terbaru.

## 3.11 Menghitung di Spreadsheet

Lima fungsi ini cukup untuk hampir semua soal bab ini.

| Fungsi | Menghitung | Contoh |
|---|---|---|
| FV(rate; nper; pmt; pv) | Nilai masa depan | =FV(1%;6;0;-20000000) |
| PV(rate; nper; pmt; fv) | Nilai sekarang | =PV(1%;12;0;-30000000) |
| PMT(rate; nper; pv) | Cicilan | =PMT(1%;12;-60000000) |
| RATE(nper; pmt; pv) | Suku bunga per periode | =RATE(12;-5600000;60000000) |
| NPER(rate; pmt; pv) | Jumlah periode | =NPER(1%;-3000000;60000000) |

Pemisah argumen bisa titik koma atau koma, tergantung pengaturan regional. Fungsi-fungsi ini memakai aturan tanda: uang masuk positif, uang keluar negatif. Kalau hasilmu negatif atau muncul error pada RATE, periksa tandanya. RATE untuk cicilan bulanan menghasilkan bunga **per bulan**.

Susun lembarmu dengan sel input terpisah (pokok, bunga, tenor) dan sel rumus yang merujuk ke sana. Dengan begitu kamu bisa mengganti satu angka dan melihat akibatnya. Cara merancang model yang sehat dibahas di PRE3.

## 3.12 Mencari yang Tidak Diketahui: r dan n

Sejauh ini kamu mencari FV, PV, atau cicilan. Rumus yang sama bisa dipakai untuk mencari suku bunga atau lama waktu. Dari empat besaran PV, FV, r, dan n, asal tiga diketahui, yang keempat bisa dihitung.

### Mencari suku bunga

```
r = (FV / PV)^(1/n) - 1
```

**Contoh 3.10.** Seorang kenalan menawarkan: titip Rp 75.000.000, dikembalikan Rp 90.000.000 setelah 6 bulan. Berapa hasil per bulannya?

```
r = (90 / 75)^(1/6) - 1 = 3,09% per bulan
```

Disetahunkan secara majemuk, hasilnya sekitar 44%. Angka setinggi itu seharusnya memicu pertanyaan, bukan antusiasme: dari kegiatan apa uang itu dihasilkan, apa buktinya, apa yang terjadi kalau gagal, dan apakah penawarnya berizin. Hitungan tidak bisa menilai kejujuran orang, tetapi bisa memberi tahu seberapa besar janji yang sedang kamu percayai.

### Mencari lama waktu

Untuk mencari n, pangkatnya harus "diturunkan" dengan logaritma. Kamu tidak perlu menghitung logaritma dengan tangan.

```
n = ln(FV / PV) / ln(1 + r)
```

Di spreadsheet, fungsi LN menghitung logaritma natural, atau pakai NPER langsung.

**Contoh 3.11.** Saldo Rp 50.000.000 dengan hasil 1,5% per bulan. Kapan menjadi Rp 80.000.000?

```
n = ln(1,6) / ln(1,015) = 31,6
```

Jadi pada bulan ke-32 targetnya baru terlampaui. Untuk soal seperti ini, bulatkan ke atas, karena pada bulan ke-31 uangnya belum cukup.

**Contoh 3.12.** Kalau Studio Kanvas sanggup menyisihkan Rp 1.500.000 per bulan dengan hasil 0,5% per bulan, berapa lama sampai terkumpul Rp 40.000.000? Dengan =NPER(0,5%;-1500000;0;40000000) hasilnya sekitar 25,1, jadi 26 bulan. Tanpa bunga sama sekali dibutuhkan 27 bulan (40 dibagi 1,5 = 26,7). Bedanya tipis. Pada jangka dua tahun, yang menentukan adalah besar setorannya, bukan bunganya.

## 3.13 Arus Uang yang Tidak Seragam

Di dunia nyata pembayaran jarang rapi. Caranya tetap sama: diskonto setiap jumlah ke hari ini, satu per satu, lalu jumlahkan.

**Contoh 3.13.** Dua pembeli menawar pesanan yang sama. Pembeli P membayar Rp 31.000.000 sekaligus satu bulan lagi. Pembeli Q membayar Rp 10.000.000 sekarang, Rp 10.000.000 dua bulan lagi, dan Rp 12.000.000 enam bulan lagi. Tingkat diskonto 1% per bulan.

| Pembeli | Bulan | Jumlah (Rp) | Faktor 1/(1,01)^t | Nilai sekarang (Rp) |
|---|---|---|---|---|
| P | 1 | 31.000.000 | 0,9901 | 30.693.069 |
| Q | 0 | 10.000.000 | 1,0000 | 10.000.000 |
| Q | 2 | 10.000.000 | 0,9803 | 9.802.960 |
| Q | 6 | 12.000.000 | 0,9420 | 11.304.543 |
| Total Q | | 32.000.000 | | 31.107.503 |

Q sedikit lebih baik, sekitar Rp 414.000 dalam nilai sekarang. Tetapi selisih sekecil itu mudah terbalik oleh risiko. Kalau pembayaran terakhir Q terlambat atau tidak datang, keunggulannya hilang. Sebaliknya, uang muka Rp 10.000.000 dari Q membantu membeli bahan sekarang. Hitungan memberi dasar, penilaian terhadap pelanggannya tetap milikmu.

Di spreadsheet, susun satu kolom bulan, satu kolom jumlah, dan satu kolom nilai sekarang dengan rumus =jumlah/(1+r)^bulan. Susunan ini lebih mudah diperiksa daripada satu rumus panjang, dan nanti menjadi dasar menghitung NPV di C03.

## 3.14 Melunasi Lebih Cepat dan Biaya di Muka

### Berapa sisa utang hari ini?

Sisa pokok pinjaman efektif sama dengan nilai sekarang dari cicilan yang belum dibayar. Pada Contoh 3.8, setelah cicilan ke-6 masih ada 6 cicilan:

```
Sisa pokok = 5.330.927 x [1 - (1,01)^-6] / 0,01 = 30.895.264
```

Angkanya sama dengan baris ke-6 di tabel amortisasi. Kalau kamu melunasi saat itu, kamu membayar sisa pokok tersebut ditambah denda bila ada. Enam cicilan sisanya berjumlah Rp 31.985.564, jadi bunga yang dihemat sekitar Rp 1,09 juta. Kalau denda pelunasan lebih besar dari itu, pelunasan cepat tidak menguntungkan.

Pada kontrak flat, jangan mengira sisa utang turun dengan cara yang sama. Cara lembaga menghitung pelunasan dipercepat berbeda-beda. Minta angka pelunasan tertulis dan bandingkan dengan sisa cicilan.

### Biaya yang dipotong di muka

Pada pinjaman Rp 60.000.000 dengan cicilan Rp 5.330.927, misalkan provisi dan administrasi Rp 1.800.000 dipotong saat pencairan. Kamu hanya menerima Rp 58.200.000, tetapi cicilanmu tetap dihitung dari Rp 60.000.000. Bunga sebenarnya:

```
=RATE(12; -5330927; 58200000)  menghasilkan sekitar 1,49% per bulan
```

Dari 1% menjadi sekitar 1,49%. Secara efektif tahunan, dari 12,7% menjadi sekitar 19,4%. Makin pendek tenornya, makin berat pengaruh biaya di muka, karena biaya yang sama disebar ke periode yang lebih sedikit. Karena itu minta rincian semua potongan, lalu hitung RATE dari **uang yang benar-benar masuk** dan **semua uang yang benar-benar keluar**.

## 3.15 Paylater, Denda, dan Bunga Harian

Bentuk utang jangka pendek sering dikutip dalam angka kecil per hari atau per bulan. Contoh ilustrasi: denda atau bunga 0,1% per hari terdengar ringan.

```
Disetahunkan sederhana = 0,1% x 365 = 36,5%
Disetahunkan majemuk   = (1,001)^365 - 1 = sekitar 44%
```

Versi majemuk berlaku kalau bunga yang tertunggak ikut berbunga. Banyak produk punya aturan batas denda atau cara hitung sendiri, dan ketentuannya berubah, jadi cek yang terbaru pada kontrak dan aturan yang berlaku.

Ada dua hal lain yang sering luput. Pertama, "cicilan 0%" bisa disertai biaya layanan, atau harga tunainya lebih murah daripada harga cicilan. Kalau harga tunai Rp 9.500.000 dan harga "0%" Rp 10.000.000, selisih itu adalah bunga dengan nama lain. Kedua, pembayaran minimum pada tagihan bergulir membuat pokok turun sangat pelan, sehingga bunga terus dihitung dari jumlah yang besar. Untuk usaha, pakai utang jenis ini hanya kalau kamu sudah tahu dari uang mana dan kapan akan dilunasi.

## 3.16 Uang Muka Pelanggan dan Harga Tempo

Nilai waktu uang juga berguna saat kamu yang menetapkan syarat. Misalkan harga tunai satu pesanan Rp 20.000.000 dan pelanggan minta tempo 3 bulan. Kalau tingkat diskontomu 1% per bulan, harga tempo yang setara adalah:

```
FV = 20.000.000 x (1,01)^3 = 20.606.020
```

Itu belum memasukkan risiko tidak dibayar. Kamu boleh tetap memberi tempo tanpa beda harga kepada pelanggan lama yang baik, tetapi sebaiknya sebagai keputusan sadar: biayanya sekitar Rp 606.000 untuk pesanan ini. Kalikan dengan semua pesanan tempo setahun, dan angkanya bisa cukup besar untuk dibicarakan dengan ayahmu.

Uang muka bekerja ke arah sebaliknya. Meminta 40% di depan memperkecil modal yang harus kamu talangi untuk bahan dan mengurangi risiko pembatalan. Ingat dari C01 bahwa uang muka yang diterima belum menjadi pendapatan selama barangnya belum diserahkan.

### Latihan terpandu: peka terhadap bunga dan tenor

Sebelum meminjam, buat tabel kecil yang menunjukkan cicilan pada beberapa kombinasi bunga dan tenor. Untuk pokok Rp 60.000.000 dengan bunga efektif per bulan (cicilan dalam rupiah):

| Bunga per bulan | 12 bulan | 24 bulan | 36 bulan |
|---|---|---|---|
| 0,8% | 5.263.798 | 2.757.632 | 1.924.783 |
| 1,0% | 5.330.927 | 2.824.408 | 1.992.859 |
| 1,2% | 5.398.526 | 2.892.124 | 2.062.334 |
| 1,5% | 5.500.800 | 2.995.446 | 2.169.144 |
| 2,0% | 5.673.576 | 3.172.266 | 2.353.971 |

Baca tabel ini dua arah. Ke bawah, kamu melihat harga dari bunga yang lebih tinggi. Ke samping, kamu melihat berapa keringanan bulanan yang dibeli dengan tenor lebih panjang. Perhatikan bahwa pindah dari 24 ke 36 bulan meringankan cicilan jauh lebih sedikit daripada pindah dari 12 ke 24 bulan, sementara bunga terus berjalan setahun lagi.

Lalu tanyakan pertanyaan yang lebih penting daripada "berapa cicilannya": berapa uang yang tersisa tiap bulan setelah semua kewajiban lain? Misalkan kas operasi bulanan yang tersisa pada bulan biasa Rp 7.000.000 dan pada bulan sepi Rp 4.000.000 (angka ilustrasi). Cicilan 12 bulan pada 1% sebesar Rp 5,33 juta aman di bulan biasa tetapi tidak di bulan sepi. Cicilan 24 bulan sebesar Rp 2,82 juta masih menyisakan ruang di keduanya. Banyak pemilik usaha memilih tenor lebih panjang lalu melunasi lebih cepat saat kas longgar. Strategi itu hanya bekerja kalau denda pelunasannya ringan dan disiplinnya ada.

Di spreadsheet, tabel seperti ini dibuat sekali dengan rumus PMT yang merujuk ke judul baris dan kolom. Kunci referensinya dengan tanda dolar agar rumus bisa disalin ke semua sel. Fitur data table untuk hal yang sama dibahas di PRE3 bab 4.

### Latihan terpandu: dari cerita ke rumus

Sebagian besar kesulitan bukan pada hitungan, melainkan pada menentukan rumus mana yang dipakai. Tiga pertanyaan ini hampir selalu cukup:

1. Apakah hanya ada satu jumlah yang berpindah waktu, atau rangkaian pembayaran yang sama?
2. Yang dicari ada di masa depan, di hari ini, atau besarnya pembayaran berkala?
3. Satuan periodenya apa, dan apakah r sudah memakai satuan itu?

| Cerita | Bentuk | Yang dipakai |
|---|---|---|
| "Kalau kusimpan sekarang, jadi berapa?" | Satu jumlah, cari masa depan | FV = PV(1 + r)^n |
| "Janji bayar tahun depan itu setara berapa sekarang?" | Satu jumlah, cari hari ini | PV = FV / (1 + r)^n |
| "Kalau kusetor tiap bulan, terkumpul berapa?" | Rangkaian, cari masa depan | FV anuitas |
| "Tawaran cicilan dari pembeli ini bernilai berapa?" | Rangkaian, cari hari ini | PV anuitas |
| "Aku pinjam sekian, cicilannya berapa?" | Rangkaian, cari A | PMT |
| "Harus setor berapa supaya terkumpul sekian?" | Rangkaian, cari A dari target | Dana cadangan |

Setelah mendapat jawaban, lakukan cek akal sehat. FV harus lebih besar daripada PV kalau bunganya positif. Cicilan dikali jumlah bulan harus lebih besar daripada pokok. Kalau hasilmu melanggar salah satunya, ada tanda atau satuan yang tertukar.

### Latihan terpandu: meminjam untuk stok musiman

Usaha lilin biasanya punya musim ramai, dan bahan harus dibeli sebelum uangnya masuk. Misalkan (angka ilustrasi) Pelita Jaya butuh tambahan Rp 30.000.000 untuk membeli bahan, dengan bunga efektif 1,5% per bulan selama 3 bulan. Ada dua cara mengembalikannya.

**Cara 1: dicicil tiga kali.**

```
A = 30.000.000 x 0,015 / [1 - (1,015)^-3] = 10.301.489
Total bayar = sekitar 30.904.466
Total bunga = sekitar 904.466
```

**Cara 2: dibayar sekaligus di bulan ketiga, bunga berbunga.**

```
FV = 30.000.000 x (1,015)^3 = 31.370.351
Total bunga = 1.370.351
```

Bunga cara 2 lebih besar, bukan karena suku bunganya lebih tinggi, tetapi karena seluruh pokok dipakai penuh selama tiga bulan. Cara 1 lebih murah dalam rupiah bunga, tetapi cicilan pertamanya jatuh tempo saat penjualan musim ramai mungkin belum masuk. Cara 2 lebih cocok dengan pola kas, kalau pemberi pinjaman mengizinkan.

Lalu uji apakah pinjaman itu layak. Kalau tambahan stok diperkirakan memberi tambahan laba kotor Rp 4.500.000, dan bunganya sekitar Rp 1.370.000, masih ada selisih sekitar Rp 3.130.000 sebelum biaya lain. Sekarang balik pertanyaannya: bagaimana kalau hanya separuh stok yang terjual sebelum jatuh tempo? Laba tambahan mengecil, sisa stok menahan uang, dan pinjaman tetap harus dibayar penuh. Susun rencana untuk keadaan itu sebelum meminjam, bukan sesudahnya. Proyeksi kas per minggu yang membantu melihat hal ini dibahas di C02 bab 7.

## 3.17 Kebiasaan Berpikir

Tiga kebiasaan yang layak dibawa dari bab ini:

1. **Samakan waktunya dulu.** Bawa semua angka ke satu titik, biasanya hari ini.
2. **Tulis asumsi r.** Keputusan yang tidak menyebut tingkat diskonto menyembunyikan asumsi terpentingnya.
3. **Pisahkan untung secara hitungan dan aman secara kas.** Pilihan termurah belum tentu bisa dibayar.

## Studi Kasus: Tiga Cara Membeli Tungku Pelelehan

Pak Hasan (Pelita Jaya, fiktif) ingin mengganti tungku pelelehan lama. Semua angka di bawah adalah angka ilustrasi (ilustrasi terpisah). Harga tunai Rp 45.000.000. Dina, anaknya, mengumpulkan tiga pilihan:

- **A. Tunai** Rp 45.000.000.
- **B. Kredit toko**: uang muka Rp 9.000.000, sisa Rp 36.000.000 dicicil 18 bulan dengan bunga flat 0,9% per bulan.
- **C. Pinjaman koperasi**: uang muka Rp 9.000.000, sisa Rp 36.000.000 dengan bunga efektif 1,2% per bulan, 18 bulan, biaya administrasi Rp 500.000 dibayar di muka.

Pak Hasan condong ke B. "0,9 lebih kecil daripada 1,2," katanya.

**Langkah 1: cicilan.**

```
B: 36.000.000 / 18 + 36.000.000 x 0,009 = 2.324.000
C: 36.000.000 x 0,012 / [1 - (1,012)^-18] = 2.235.700
```

Cicilan C lebih ringan, walaupun angka bunganya terlihat lebih besar.

**Langkah 2: bunga efektif B.** Dengan RATE, cicilan 2.324.000 atas 36.000.000 selama 18 bulan setara sekitar 1,63% per bulan, atau 21,4% efektif tahunan. C: 1,2% per bulan setara 15,4% efektif tahunan, sebelum memperhitungkan biaya administrasi.

**Langkah 3: bandingkan nilai sekarang semua pengeluaran.** Dina memakai tingkat diskonto 1% per bulan.

| Pilihan | Dibayar sekarang (Rp) | PV cicilan (Rp) | Total PV (Rp) |
|---|---|---|---|
| A. Tunai | 45.000.000 | 0 | 45.000.000 |
| B. Kredit toko | 9.000.000 | sekitar 38.110.000 | sekitar 47.110.000 |
| C. Koperasi | 9.500.000 | sekitar 36.662.000 | sekitar 46.162.000 |

Secara hitungan, tunai paling murah, lalu C, lalu B.

**Langkah 4: cek kas.** Dina melihat buku kas. Misalkan saldo kas usaha Rp 52.000.000, dan setiap bulan dibutuhkan sekitar Rp 30.000.000 untuk bahan dan upah sebelum uang penjualan masuk. Membayar tunai menyisakan Rp 7.000.000, jauh di bawah kebutuhan. Satu pelanggan terlambat bayar saja, produksi bisa berhenti.

**Keputusan.** Dina mengusulkan C. Ia lebih mahal sekitar Rp 1,2 juta dalam nilai sekarang dibanding tunai, dan selisih itu dianggap harga untuk menjaga kas aman. Ia juga mengajukan tiga pertanyaan kepada koperasi: apakah ada denda pelunasan dipercepat, apakah ada biaya lain di luar Rp 500.000, dan apa yang dijaminkan.

Pertanyaan diskusi:

1. Kalau saldo kas Rp 120.000.000 dan tidak ada rencana lain, pilihan mana yang kamu ambil? Mengapa?
2. Kalau uang di usaha bisa menghasilkan 2,5% per bulan, apakah urutan ketiga pilihan berubah? Hitung.
3. Informasi apa yang belum ada di kasus ini, misalnya penghematan bahan bakar dari tungku baru, yang bisa mengubah keputusan apakah perlu membeli sama sekali?

## Kesalahan Umum

- **Mencampur satuan periode.** Bunga 12% per tahun dimasukkan sebagai r untuk n dalam bulan.
- **Menganggap bunga flat sama dengan bunga efektif.** Ini kesalahan yang paling sering merugikan peminjam.
- **Menjumlahkan uang dari waktu berbeda.** "Total diterima 72 juta, lebih besar dari 66 juta tunai" mengabaikan waktu.
- **Menganggap tempo selalu gratis.** Kalau ada diskon bayar cepat, tempo punya harga.
- **Membagi bunga tahunan dengan 12 lalu menyebutnya efektif.** Itu hanya pembagian nominal.
- **Mencatat seluruh cicilan sebagai beban.** Pokok bukan beban.
- **Membulatkan r terlalu dini.** Membulatkan 1,79% menjadi 2% mengubah hasil secara nyata.
- **Lupa biaya di luar bunga.** Provisi dan administrasi adalah bagian dari harga pinjaman.

## Rangkuman

- Uang punya nilai waktu karena ada biaya peluang, inflasi, dan risiko.
- Bunga tunggal dihitung dari pokok awal: FV = P(1 + rt). Bunga majemuk berbunga atas bunga: FV = PV(1 + r)^n.
- Diskonto membalik proses: PV = FV / (1 + r)^n.
- Bunga nominal perlu diubah menjadi efektif sebelum dibandingkan.
- Anuitas adalah pembayaran sama yang berulang. Rumusnya dipakai untuk dana cadangan dan cicilan.
- Cicilan efektif berisi bunga atas sisa pokok dan pelunasan pokok. Porsi bunga mengecil seiring waktu.
- Bunga flat jauh lebih mahal daripada bunga efektif dengan angka persentase yang sama.
- Keputusan pembiayaan dinilai dari dua sisi: nilai sekarang (mana termurah) dan kas (mana yang sanggup dipikul).

## Glosarium

| Istilah | Arti |
|---|---|
| Time value of money | Nilai waktu uang |
| Principal | Pokok pinjaman atau simpanan |
| Simple interest | Bunga tunggal |
| Compound interest | Bunga majemuk |
| Present value | Nilai sekarang |
| Future value | Nilai masa depan |
| Discount rate | Tingkat diskonto untuk menarik uang masa depan ke hari ini |
| Nominal rate | Bunga tahunan yang belum memperhitungkan penggandaan |
| Effective annual rate | Bunga yang benar-benar terjadi dalam setahun |
| Annuity | Rangkaian pembayaran sama dengan jarak sama |
| Amortization | Pelunasan bertahap lewat cicilan |
| Tenor | Lama pinjaman |
| Flat rate | Bunga yang dihitung dari pokok awal sepanjang tenor |
| Sinking fund | Dana cadangan yang dikumpulkan bertahap |
| Opportunity cost | Hasil dari pilihan terbaik yang dilepaskan |

## Soal Latihan

Pakai angka apa adanya (semua angka ilustrasi). Bulatkan hasil akhir ke rupiah terdekat.

### Bagian A: Konsep

1. Sebutkan tiga alasan uang hari ini lebih bernilai daripada uang tahun depan, masing-masing dengan contoh usaha.
2. Mengapa bunga majemuk dan bunga tunggal hampir sama pada jangka pendek tetapi jauh berbeda pada jangka panjang?
3. Temanmu berkata, "Bunga 1% per bulan itu pasti 12% per tahun." Luruskan.
4. Mengapa porsi bunga dalam cicilan efektif mengecil dari bulan ke bulan?
5. Kapan menolak diskon bayar cepat dari supplier bisa menjadi keputusan yang masuk akal?

### Bagian B: Hitungan

1. Hitung bunga dan jumlah bayar untuk pinjaman Rp 15.000.000, bunga tunggal 1,5% per bulan, 8 bulan.
2. Rp 25.000.000 disimpan dengan bunga majemuk 0,8% per bulan selama 18 bulan. Berapa saldonya?
3. Berapa nilai sekarang Rp 100.000.000 yang diterima 4 tahun lagi dengan tingkat diskonto 9% per tahun?
4. Studio Kanvas menyisihkan Rp 1.500.000 tiap akhir bulan selama 36 bulan dengan hasil 0,6% per bulan. Berapa jumlahnya di akhir?
5. Supplier parafin memberi diskon 3% kalau dibayar dalam 15 hari, atau harga penuh dalam 60 hari. Kalau kamu membayar di hari ke-15 atau ke-60, berapa bunga tersirat per 45 hari dan per tahun (majemuk, 365 hari)?
6. Pinjaman Rp 24.000.000, bunga efektif 1,5% per bulan, 10 bulan. Hitung cicilan, total bunga, dan susun tiga baris pertama tabel amortisasinya.

### Bagian C: Kasus

**C1. "Flat yang murah."** Bu Ratna (fiktif) ditawari pinjaman Rp 40.000.000 selama 24 bulan dengan bunga flat 0,8% per bulan. Lembaga lain menawarkan bunga efektif 1,1% per bulan untuk pokok dan tenor yang sama. Ia memilih yang pertama karena angkanya kecil. Hitung kedua cicilan dan total bunganya, taksir bunga efektif tawaran pertama (pakai RATE), lalu tulis saran singkat beserta dua pertanyaan yang harus ia ajukan sebelum tanda tangan.

## Tugas Lapangan: Peta Uang dan Waktu

Alokasikan sekitar satu minggu. Bicarakan dulu dengan ayahmu, dan jelaskan bahwa tujuannya membantu, bukan memeriksa.

1. Daftar semua kesepakatan yang melibatkan waktu: pelanggan yang membayar tempo, supplier yang memberi tempo atau diskon, cicilan yang sedang berjalan, pinjaman keluarga. Kalau tidak ada salah satunya, tulis "tidak ada".
2. Untuk satu cicilan atau pinjaman, susun tabel amortisasi di spreadsheet dan cari tahu apakah bunganya flat atau efektif. Kalau tidak ada pinjaman, pakai satu brosur tawaran yang bisa kamu temukan dan cek syarat terbarunya.
3. Untuk satu pelanggan tempo, hitung berapa "biaya" menunggu pembayarannya dengan tingkat diskonto pilihanmu, dan jelaskan mengapa kamu memilih angka itu.
4. Tentukan satu barang modal yang suatu saat harus diganti, lalu hitung setoran bulanan untuk dana cadangannya.

Kirim ringkasan satu halaman kepada Claude sebagai dosen. Angka usaha boleh disamarkan.

## Bacaan Lanjutan

- Frank S. Budnick, *Applied Mathematics for Business, Economics, and the Social Sciences*. Bagian matematika keuangan.
- Richard A. Brealey, Stewart C. Myers, dan Franklin Allen, *Principles of Corporate Finance*. Bab awal tentang present value, sebagai jembatan ke C03.
- Knut Sydsaeter dan Peter Hammond, *Essential Mathematics for Economic Analysis*. Bagian deret dan fungsi eksponensial.

Di bab berikutnya kamu akan mengukur pertumbuhan dari tahun ke tahun, menghitung rata-rata yang adil, menyusun angka indeks, dan memisahkan kenaikan yang nyata dari kenaikan karena inflasi.
