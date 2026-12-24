# Kunci Bab 4

Gunakan kunci setelah mengerjakan sendiri. Untuk soal terbuka, yang dinilai adalah alasanmu. Semua angka adalah ilustrasi.

## Bagian A: Konsep

**1. Sensitivitas dan skenario.** Sensitivitas mengubah satu (atau dua) input sambil menahan yang lain, untuk mengukur kepekaan hasil. Skenario mengubah banyak input bersamaan mengikuti satu cerita yang konsisten, untuk melihat hasil pada suatu keadaan.

**2. Angka tertanam.** Data table mengganti nilai sel input. Kalau rumus tidak merujuk sel itu, hasilnya tidak berubah atau hanya berubah sebagian, tanpa pesan error. Pembaca bisa menyimpulkan bahwa variabel itu tidak berpengaruh.

**3. Tidak simetris.** Perubahan harga seluruhnya mengenai margin kontribusi per unit, yang lebih kecil dari harga. Pada model ini diskon 5% memangkas margin dari 6.400 ke 5.650 sehingga volume harus naik 13,3%, sedangkan kenaikan 5% menambah margin ke 7.150 sehingga volume boleh turun 10,5%.

**4. Nilai harapan** menyembunyikan sebaran hasil dan kemungkinan terburuk, termasuk apakah usaha mampu bertahan pada keadaan itu. Ia juga bergantung pada peluang yang sering hanya pendapat.

**5. Peka versus tidak pasti.** Kepekaan adalah besar perubahan hasil per perubahan input. Ketidakpastian adalah seberapa jauh input itu mungkin meleset. Input yang sangat peka tetapi kita kendalikan atau jarang berubah, seperti harga, bisa memberi rentang hasil lebih kecil daripada input yang kurang peka tetapi sangat bergejolak, seperti volume.

## Bagian B: Hitungan dan Penerapan

**1. Laba dan titik impas.**

```
Margin kontribusi per unit = 45.000 - 24.000 = 21.000
Laba = 400 x 21.000 - 4.000.000 = Rp 4.400.000
Titik impas = 4.000.000 / 21.000 = 190,5, dibulatkan menjadi 191 unit
```

**2. Volume untuk laba Rp 10 juta.**

```
(10.000.000 + 4.000.000) / 21.000 = 666,7, dibulatkan menjadi 667 unit
```

**3. Harga terendah pada 400 unit.**

```
24.000 + 4.000.000 / 400 = Rp 34.000
```

**4. Data table.** Laba dalam juta rupiah. Row input cell adalah sel volume, Column input cell adalah sel harga.

| Harga \ Volume | 300 | 400 | 500 |
|---|---|---|---|
| 40.000 | 0,8 | 2,4 | 4,0 |
| 45.000 | 2,3 | 4,4 | 6,5 |
| 50.000 | 3,8 | 6,4 | 9,0 |

**5. Biaya variabel naik 10%** menjadi 26.400.

```
Laba = 400 x (45.000 - 26.400) - 4.000.000 = Rp 3.440.000
Penurunan = 960.000 / 4.400.000 = 21,8%
```

**6. Skenario** (contoh, angkamu boleh berbeda asal konsisten dengan ceritanya).

| Skenario | Cerita | Volume | Harga | Biaya variabel | Laba |
|---|---|---|---|---|---|
| Pesimis | Pembeli sepi, harga ditekan, bahan naik | 300 | 42.000 | 26.400 | 680.000 |
| Dasar | Sesuai perkiraan awal | 400 | 45.000 | 24.000 | 4.400.000 |
| Optimis | Repeat order bagus, pembelian bahan lebih hemat | 550 | 45.000 | 23.000 | 8.100.000 |

Biaya tetap Rp 4.000.000 pada ketiganya. Catatan yang bernilai tambah: apakah lini baru ini mengurangi penjualan lilin aroma yang sudah ada, dan apakah kapasitas tersedia.

## Bagian C: Kasus

**Laba setelah tawaran.**

```
Margin kontribusi per pak = 13.800 - 8.600 = 5.200
Biaya tetap = 8.800.000 + 1.500.000 = 10.300.000
Laba = 6.500 x 5.200 - 10.300.000 = Rp 23.500.000
```

Hanya Rp 300.000 di atas laba sekarang, dengan volume 30% lebih besar.

**Volume minimum.**

```
(23.200.000 + 10.300.000) / 5.200 = 6.442,3, dibulatkan menjadi 6.443 pak
```

Ruang melesetnya hanya sekitar 57 pak. Dilihat dari sisi lain: pelanggan lama (5.000 pak) kehilangan margin 5.000 x 1.200 = Rp 6 juta, sedangkan pesanan baru menyumbang 1.500 x 5.200 - 1.500.000 = Rp 6,3 juta.

**Risiko kas.** Penjualan ke pelanggan baru 1.500 x 13.800 = Rp 20,7 juta per bulan. Dengan tempo 60 hari, sekitar Rp 41,4 juta tertahan sebagai piutang pada keadaan berjalan. Selama dua bulan pertama belum ada uang masuk dari mereka, sementara tambahan bahan, upah, dan tenaga sekitar 12,9 + 1,5 = Rp 14,4 juta per bulan harus dibayar, totalnya sekitar Rp 28,8 juta. Itu belum termasuk penerimaan yang berkurang dari pelanggan lama karena harga turun, dan tambahan stok bahan. Kalau pelanggan baru gagal bayar, kerugiannya jauh lebih besar daripada tambahan laba Rp 300.000.

**Rekomendasi.** Tolak dalam bentuk sekarang. Syarat yang bisa diajukan:

- Harga khusus hanya untuk pelanggan baru, tidak diratakan ke semua grosir.
- Uang muka atau tempo lebih pendek, dengan batas piutang maksimum.
- Volume minimum tertulis dan masa percobaan.
- Pastikan kapasitas sanggup 6.500 pak sebelum menyanggupi.

Kalau harga lama bisa dipertahankan untuk pelanggan lain, hasilnya sangat berbeda. Misalnya 5.000 pak tetap di Rp 15.000 dan 1.500 pak baru di Rp 13.800: laba menjadi 32.000.000 + 7.800.000 - 10.300.000 = Rp 29.500.000. Perlu diingat, harga khusus bisa bocor ke pelanggan lama dan memicu permintaan yang sama.

## Tugas Lapangan: Rubrik

| Aspek | Bobot | Baik bila |
|---|---|---|
| Pertanyaan keputusan | 10 | Spesifik dan bisa dijawab |
| Model | 25 | Input terpisah, tanpa angka tertanam, ada uji ekstrem |
| Sumber asumsi | 15 | Tiap input punya asal dan tingkat keyakinan |
| Analisis | 25 | Nilai ambang, data table, dan skenario yang konsisten, termasuk kas |
| Kesimpulan | 15 | Batas aman, pemicu, penanggung jawab |
| Tinjauan | 10 | Asumsi dibandingkan dengan kenyataan |
