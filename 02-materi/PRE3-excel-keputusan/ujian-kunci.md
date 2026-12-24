# Kunci Ujian Akhir PRE3

## Rubrik Umum

Total 100: Bagian A 30, Bagian B 70. Kesalahan yang terbawa dari langkah sebelumnya tidak dihukum dua kali. Rumus atau tata letak yang berbeda diterima bila hasilnya benar dan bisa diaudit. Penilai membuka file, mengubah satu input, dan memeriksa apakah hasil ikut berubah dengan benar.

## Bagian A

**A1.** Masalah: angka harga, biaya variabel, dan biaya tetap tertanam di rumus; input, proses, output tidak dipisah dan tidak berlabel. Perbaikan: letakkan ketiganya di sel input bernama, lalu `=Lusin*(Harga-BiayaVar)-BiayaTetap`. Pengecekan, misalnya `=IF(AND(ISNUMBER(Lusin), Lusin>=0), "OK", "CEK LUSIN")`. Poin: 2 untuk dua masalah, 2 perbaikan, 1 pengecekan.

**A2.** Contoh:

```
(a) =XLOOKUP(B2, tblHarga[Kode], tblHarga[Harga], "Kode tidak ada")
(b) =SUMIFS(tblJual[Nilai], tblJual[Kode], "L02",
            tblJual[Tanggal], ">="&F1, tblJual[Tanggal], "<="&F2)
(c) =PMT(1%, 12, -24000000)     hasil sekitar Rp 2.132.371
```

Poin: 2, 2, 1. INDEX dan MATCH diterima untuk (a).

**A3.** Rows: tanggal dikelompokkan per bulan (dan tahun); Columns: saluran; Values: jumlah nilai. Grafik garis untuk tren karena urutan waktu; grafik batang untuk membandingkan saluran, sumbu mulai nol. Poin: 3 susunan, 2 grafik dengan alasan.

**A4.** Goal Seek: satu input untuk mencapai target (volume impas). Data table dua arah: hasil pada banyak kombinasi dua input (harga dan volume). Skenario: beberapa asumsi berubah bersamaan sebagai satu paket (pesimis, dasar, optimis). Poin: 5 bila ketiganya benar dengan contoh; kurangi 1,5 per yang salah.

**A5.** Sewa 20 jam, karena Rp 80.000 lebih besar dari Rp 60.000. Tambahan bersih 20 x 20.000 = Rp 400.000. Di atas 20 jam harus dihitung ulang. Slack berarti kendala tidak habis, shadow price-nya nol, menambah batasnya tidak menambah nilai. Poin: 2 jam dan angka, 1 batas berlaku, 2 slack.

**A6.** Contoh ciri: menjawab pertanyaan pemakai, ada pembanding dan status dengan kata (bukan warna saja), urutan dari yang terpenting, angka terdefinisi dan berperiode. Kebiasaan: sel pengecekan, jadwal dan penanggung jawab pengisian. Poin: 3 ciri, 2 kebiasaan.

## Bagian B

### 1. Struktur model (10)

| Unsur | Poin |
|---|---|
| Input, data, hitung, output terpisah dan berlabel | 4 |
| Tidak ada angka tertanam, penamaan konsisten | 3 |
| Dua pengecekan yang bekerja | 3 |

Pengecekan contoh: total per produk sama dengan total per saluran; tidak ada kode tak dikenal; rencana April tidak melanggar kapasitas.

### 2. Perhitungan Maret (10)

Transaksi 1 April harus tidak ikut.

| Produk | Lusin | Penjualan | Biaya variabel | Margin |
|---|---|---|---|---|
| L01 | 450 | 18.000.000 | 12.600.000 | 5.400.000 |
| L02 | 400 | 22.000.000 | 14.800.000 | 7.200.000 |
| L03 | 150 | 18.000.000 | 11.250.000 | 6.750.000 |
| Total | 1.000 | 58.000.000 | 38.650.000 | 19.350.000 |

Laba Maret = 19.350.000 - 5.000.000 = **Rp 14.350.000**. Rasio margin kontribusi 33,4%.

Poin: lusin dan penjualan 4, biaya dan margin 4, laba 2. Bila transaksi April ikut, kurangi 3.

### 3. Ringkasan (8)

| Saluran | Penjualan (Rp) |
|---|---|
| Reseller | 24.050.000 |
| Toko | 18.450.000 |
| Online | 15.500.000 |
| Total | 58.000.000 |

Poin: pivot benar dengan produk dan saluran 5, grafik batang berlabel dan sesuai 3.

### 4. Skenario dan sensitivitas (14)

| Skenario | Penjualan (Rp) | Laba (Rp) |
|---|---|---|
| Pesimis | 46.400.000 | 7.528.000 |
| Dasar | 58.000.000 | 14.350.000 |
| Optimis | 66.700.000 | 18.667.000 |

Pemakaian parafin Maret 1.230 kg pada volume 100%. Goal Seek: laba nol pada volume sekitar **25,8%** dari Maret (pada harga parafin tetap).

Data table (laba, Rp):

| Volume / kenaikan parafin | 0 | 3.000 | 6.000 |
|---|---|---|---|
| 80% | 10.480.000 | 7.528.000 | 4.576.000 |
| 100% | 14.350.000 | 10.660.000 | 6.970.000 |
| 120% | 18.220.000 | 13.792.000 | 9.364.000 |

Poin: skenario 6, Goal Seek 3, data table 5.

### 5. Solver April (14)

Rencana: **putih 400, warna 700, aromaterapi 300** lusin. Margin kontribusi Rp 30.900.000, laba setelah biaya tetap Rp 25.900.000. Parafin 1.840 kg dan jam 530 mengikat; kontrak putih juga mengikat. Permintaan warna dan aromaterapi tidak mengikat. Pembelian parafin 1.840 - 900 = 940 kg, ini hanya untuk produksi April dan belum menyisakan stok akhir. Shadow price: parafin Rp 2.500 per kg, jam Rp 50.000 per jam.

Poin: model dan kendala benar 6, hasil 4, kendala mengikat dan pembelian 2, shadow price 2.

### 6. Dashboard (8)

Pemakaian per minggu 1.230 / 4 = 307,5 kg. Titik pesan ulang 307,5 x 2,5 = 768,75 kg. Batas waspada sekitar 960,9 kg. Stok 900 kg: **WASPADA**. Kas Rp 35.000.000 di atas batas Rp 20.000.000: AMAN.

Poin: angka dan status benar 4, tata letak terbaca dalam satu halaman dengan pembanding 4.

### 7. Kesimpulan (6)

Jawaban kuat memuat:

- Rekomendasi rencana April dan alasannya (parafin dan jam yang membatasi, bukan pasar).
- Risiko: parafin April 1.840 kg jauh di atas pemakaian Maret 1.230 kg, jadi pasokan dan kas untuk membeli harus dipastikan; lead time 2 minggu berarti pesanan harus segera, padahal laju April (sekitar 460 kg per minggu) lebih cepat dari laju Maret, sehingga status WASPADA sebenarnya terlalu optimis.
- Risiko lain: rencana April (1.400 lusin) lebih besar dari penjualan Maret (1.000 lusin), jadi batas permintaan perlu diverifikasi.
- Data yang perlu dicek: jam nyata per lusin, harga parafin, pesanan yang sudah pasti, kapasitas cetakan dan simpan.

Poin: rekomendasi 2, risiko 2, data yang dicek 2.
