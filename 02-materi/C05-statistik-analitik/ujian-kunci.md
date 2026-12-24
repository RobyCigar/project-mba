# Kunci Ujian Akhir C05

## Pedoman Umum

Total 100. Beri nilai parsial untuk cara yang benar walaupun hasil akhirnya keliru. Kesalahan yang terbawa ke langkah berikutnya hanya dikurangi sekali. Selisih pembulatan diterima.

## Bagian A (20)

**A1 (5).** Rata-rata menyembunyikan sebaran, ekor panjang, outlier, dan perbedaan antarkelompok (1-3 nilai menurut kelengkapan). Tambahan: median, persentil (misalnya ke-90), SD atau IQR, histogram, persentase terlambat (2 nilai).

**A2 (5).** p-value: peluang memperoleh hasil seekstrem ini atau lebih bila hipotesis nol benar (2). Bukan peluang hipotesis nol benar, bukan ukuran besarnya efek (1). Tipe I: menolak batch yang sebenarnya baik. Tipe II: meloloskan batch yang sebenarnya buruk, dengan hipotesis nol "batch baik" (2).

**A3 (5).** Sampling frame tidak memuat pelanggan yang sudah pergi, ditambah nonresponse (3). Ukuran sampel besar mengecilkan galat acak, bukan bias (2).

**A4 (5).** Confounder seperti musim atau hari raya menaikkan keduanya (2). Periksa: bandingkan di dalam musim yang sama, lihat perubahan antarperiode, pertanyakan mekanismenya (2). Bila hendak bertindak, uji dengan eksperimen (1).

## Bagian B (30)

**B1 (5).** Mean = 56/8 = 7 (1). Median = (6 + 7)/2 = 6,5 (1). Jumlah kuadrat simpangan = 9+4+4+1+0+0+1+49 = 68, variance = 68/7 = 9,71, SD = 3,12 (2). Median, karena nilai 14 menarik mean. Sebaiknya laporkan juga bahwa ada satu pengiriman 14 hari yang perlu diperiksa (1).

**B2 (5).** P(ditandai) = 0,04 x 0,90 + 0,96 x 0,05 = 0,036 + 0,048 = 0,084 (2). P(cacat | ditandai) = 0,036/0,084 = 42,9% (2). Lilin yang ditandai diperiksa ulang, jangan langsung dibuang (1).

**B3 (5).** (a) P(X >= 6) = 1 - P(X <= 5) = 1 - 0,916 = 0,084 (3). Excel: =1-POISSON.DIST(5;3;TRUE). (b) z = (48 - 50)/1,2 = -1,67, sekitar 4,8% (2).

**B4 (5).** p = 18/400 = 4,5% (1). SE = akar(0,045 x 0,955 / 400) = 0,0104 (1). Interval 2,5% sampai 6,5% (2). Klaim di bawah 3% tidak didukung: perkiraan titik 4,5%, dan sebagian besar interval di atas 3%. Data juga tidak sepenuhnya menutup kemungkinan nilai di bawah 3% (1).

**B5 (5).**

| Bulan | Aktual | MA 3 | ES |
|---|---|---|---|
| April | 900 | 840,0 | 834,4 |
| Mei | 930 | 866,7 | 854,1 |
| Juni | 910 | 890,0 | 876,9 |

Perkiraan (2). MAE moving average = (60 + 63,3 + 20)/3 = 47,8. MAE ES = (65,6 + 75,9 + 33,1)/3 = 58,2 (1). Juli dengan MA = (900 + 930 + 910)/3 = 913,3 (1). Keterbatasan: hanya tiga titik uji, alpha tidak dioptimalkan, keduanya tertinggal bila ada tren, musiman tidak terlihat dalam enam bulan (1).

**B6 (5).** (a) Besar: 30 - 12 = 18 juta. Kecil: 15 - 2 = 13 juta. Tidak: 0 (2). (b) Dengan informasi sempurna: 0,6 x 50 + 0,4 x 0 = 30 juta, EVPI = 12 juta (2). (c) 80p - 30 = 30p - 5, p = 0,5 (1). Catatan baik (tanpa nilai tambahan): pilihan besar membawa risiko rugi Rp 30 juta.

## Bagian C (25)

### C1 (10)

a. (3) Dengan variabel lain tetap, harga naik Rp 1.000 per lusin terkait dengan penjualan rata-rata turun 28 lusin per minggu. Minggu berpromo terkait dengan 65 lusin lebih banyak.

b. (2) Model menjelaskan sekitar 68% variasi penjualan mingguan. Kesalahan perkiraan khasnya sekitar 48 lusin.

c. (1) 1.450 - 28 x 30 + 65 + 4 x 5 = 695 lusin.

d. (2) p = 0,20 berarti data belum cukup untuk membedakan koefisien dari nol, bukan bukti tanpa efek. Interval kira-kira 4,0 plus minus 2 x 3,1, yaitu -2,2 sampai 10,2, mencakup efek yang mungkin berarti. Usulkan variasi belanja iklan yang dirancang.

e. (2) Ekstrapolasi di luar rentang data. Selain itu: apakah efek harga kausal (harga mungkin diturunkan saat sepi), asumsi residual dan linearitas, multikolinearitas antara harga, promo, dan iklan, serta musim yang belum dimasukkan. Dua hal mana pun yang beralasan mendapat nilai.

### C2 (8)

a. (2) Dengan batas 5%, selisih signifikan: B lebih tinggi daripada A.

b. (4) Perkiraan titik 1,4 poin melewati batas praktis 1 poin, tetapi interval 0,23 sampai 2,57 masih mencakup nilai di bawah 1. Signifikan secara statistik belum pasti cukup secara praktis. Pilihan yang dapat diterima: pakai B sambil memantau bila biaya salah kecil dan mudah dibatalkan, atau lanjutkan pengumpulan data dengan rencana uji baru yang ditetapkan di muka. Nilai penuh untuk keputusan yang konsisten dengan alasannya.

c. (2) Misalnya: pembagian benar-benar acak dan proporsinya sesuai rencana, ukuran sampel dan lama uji ditetapkan sebelumnya (tidak dihentikan saat hasil tampak bagus), mencakup siklus mingguan, pencatatan pendaftaran sama di dua versi, mutu pendaftar tidak turun.

### C3 (7)

a. (3) Accuracy = 428/500 = 85,6%. Precision = 24/80 = 30%. Recall = 24/40 = 60%.

b. (2) Baseline accuracy 460/500 = 92%, lebih tinggi, tetapi recall-nya nol. Model menandai kelompok dengan tingkat berhenti 30% dibanding rata-rata 8%, jadi bisa berguna.

c. (2) Biaya tindakan per tanda, nilai pelanggan, peluang tindakan benar-benar mengubah perilaku (diukur dengan kelompok yang diacak), dan kinerja pada periode lain.

## Bagian D (25)

### Hitungan acuan

Keseluruhan: rata-rata 515,3, median 510, SD sekitar 110,8 lusin.

| Kelompok | Dengan promo | Tanpa promo | Selisih | Minggu promo |
|---|---|---|---|---|
| Semua | 579,4 | 451,3 | 128,1 | 8 dari 16 |
| Biasa | 427,5 | 403,3 | 24,2 (6%) | 2 dari 8 |
| Ramai | 630,0 | 595,0 | 35,0 (6%) | 6 dari 8 |

Selisih gabungan 128 lusin sebagian besar berasal dari musim: promo lebih sering dijalankan di minggu ramai.

Margin rata-rata per minggu:

| Musim | Tanpa promo | Dengan promo |
|---|---|---|
| Biasa | 403,3 x 8.000 = Rp 3,23 juta | 427,5 x 6.000 = Rp 2,57 juta |
| Ramai | 595 x 8.000 = Rp 4,76 juta | 630 x 6.000 = Rp 3,78 juta |

Agar impas, promo harus menaikkan penjualan 8.000/6.000 - 1 = 33%. Yang terlihat sekitar 6%.

### Rubrik

| Unsur | Nilai penuh | Nilai sebagian |
|---|---|---|
| Ringkasan dan visual jujur (4) | Ringkasan tepat, sumbu dan label jelas, musim terlihat | 2: ringkasan tanpa memisahkan musim |
| Perbandingan per musim (6) | Gabungan dan per musim benar, confounding dijelaskan | 3: hanya gabungan ditambah catatan musim |
| Analisis margin (5) | Margin per musim benar dan titik impas disebut | 3: margin gabungan saja |
| Batas kesimpulan (3) | Promo tidak diacak, sampel kecil (hanya 2 minggu di tiap sel terkecil), faktor lain, kemungkinan pembelian hanya digeser ke minggu promo | 1-2: satu atau dua hal |
| Rancangan uji (4) | Promo diundi per minggu di dalam tiap musim, ukuran keberhasilan margin, durasi dan aturan keputusan ditetapkan di muka | 2: usul uji tanpa pengacakan |
| Rekomendasi (3) | Jelas, tanpa jargon, sesuai bukti: jangan jadikan promo mingguan, uji dulu bila masih ragu | 1-2: kabur atau tidak sejalan dengan hitungan |

Laporan lebih dari 2 halaman: minta diringkas, dan nilai unsur rekomendasi dikurangi maksimal 2.
