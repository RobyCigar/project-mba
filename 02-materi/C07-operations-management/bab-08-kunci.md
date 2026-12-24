# Kunci Bab 8

## A. Konsep

**A1.** Penjualan dibatasi stok dan kapasitas. Kalau pesanan ditolak tidak dicatat, forecast terlalu rendah dan kekurangan berulang.

**A2.** Aktual terus lebih tinggi daripada forecast, sehingga metode tertinggal, misalnya karena tren naik. Akibatnya cenderung kehabisan stok. Sesuaikan metode atau tambahkan tren.

**A3.** Level: ritme dan mutu stabil, tetapi stok dan kas terikat. Chase: stok kecil, tetapi lembur dan tenaga naik turun, dan bisa tidak layak saat puncak.

**A4.** Independen ditentukan pasar dan diperkirakan. Dependen diturunkan dari rencana produk induk dan dihitung.

**A5.** MRP dasar menganggap kapasitas tak terbatas dan bergantung pada akurasi stok, BOM, dan lead time.

## B. Hitungan

**B1.** Moving average 3 minggu: (420 + 480 + 500) / 3 = 466,7. Exponential smoothing: F2 = 400; F3 = 420; F4 = 420; F5 = 444; F6 = 466,4.

**B2.** Kesalahan 10, -5, 20, -5. MAD = 40 / 4 = 10. Bias = 20 / 4 = 5. MAPE = (10/110 + 5/115 + 20/130 + 5/125) / 4 = sekitar 8,2%.

**B3.**

```
Stok akhir : 200, 200, 0, 0
Lembur     : bulan 3 = 200
Simpan     : 400 x 200 = 80.000
Lembur     : 200 x 500 = 100.000
Total      : Rp 180.000
```

**B4.**

| Minggu | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Kebutuhan kotor | 900 | 900 | 1.200 | 900 |
| Penerimaan | 0 | 500 | 1.000 | 1.000 |
| Stok proyeksi | 1.100 | 700 | 500 | 600 |
| Pesanan dilepas | 500 | 1.000 | 1.000 | 0 |

Minggu 2: tanpa pesanan 200, di bawah 300, terima 500. Minggu 3: tanpa pesanan -500, butuh 800, terima 1.000. Minggu 4: tanpa pesanan -400, butuh 700, terima 1.000.

**B5.**

| Aturan | Urutan | Selesai | Rata-rata flow time | Terlambat |
|---|---|---|---|---|
| FCFS | P Q R S | 3, 4, 8, 10 | 6,25 | Q (2 hari), S (4 hari): 2 pesanan |
| SPT | Q S P R | 1, 3, 6, 10 | 5,00 | P (1 hari): 1 pesanan |
| EDD | Q P S R | 1, 4, 6, 10 | 5,25 | Tidak ada |

## C. Kasus (pedoman)

**C1.** Tanyakan: apakah 3.000 itu bisa dicicil, spesifikasinya apa, berapa marginnya, berapa ATP, apakah bahan dan cetakan cukup, pesanan siapa yang akan mundur, apakah lembur aman dan sesuai aturan (cek aturan terbaru). Pilihan: kirim bertahap, sebagian tepat waktu, produk standar dari stok, tenggat baru, sebagian dikerjakan pihak lain yang sudah teruji, atau menolak dengan baik. Jawaban yang baik menghitung kapasitas sebelum berjanji.

**C2.** Mulai dengan meminta ayah menjelaskan cara ia memperkirakan, lalu tuliskan sebagai aturan. Uji pada satu produk selama beberapa minggu, posisikan papan sebagai alat bantu karyawan dan sebagai cadangan saat ayah tidak ada, dan bandingkan hasil bersama tanpa menyalahkan.

## Latihan Terpandu di 8.11

Kalau kamu mengulang contoh 8.11 sendiri, periksa tiga hal. Pertama, permintaan tiap produk memakai nilai terbesar antara forecast dan pesanan, bukan jumlah keduanya. Kedua, pembagian dengan 0,95 dilakukan sebelum pembulatan ke batch penuh. Ketiga, jadwal diperiksa terhadap tenggat tiap pesanan, bukan hanya terhadap total kapasitas mingguan. Kesalahan yang paling sering adalah menganggap rencana layak hanya karena total batch lebih kecil daripada kapasitas seminggu, padahal pesanan tertentu jatuh tempo di awal minggu.

## Cara Menilai Jawabanmu

Untuk bagian hitungan, beri nilai pada langkah, bukan hanya angka akhir: apakah rumus yang dipakai benar, apakah lead time digeser dengan arah yang tepat pada MRP, dan apakah kelayakan kapasitas diperiksa. Untuk bagian konsep dan kasus, jawaban yang kuat menyebut trade-off dan informasi yang masih perlu dicari.

## Catatan Studi Kasus

Sebelum memilih pilihan 2, periksa kapasitas bulan sebelumnya, ruang simpan, apakah lilin tahan disimpan, ketersediaan bahan, dan kas. Menimbun berarti uang bahan dan upah lembur keluar lebih dulu, sedangkan penerimaan datang belakangan. Kepada Pak Hasan, mulai dari pengalamannya: minta ia menunjuk kapan puncak terjadi dan masalah apa yang biasa muncul, lalu tunjukkan rencana sebagai cara supaya pengalaman itu bisa dipakai lebih awal.

## Rubrik Tugas Lapangan

| Aspek | Baik | Kurang |
|---|---|---|
| Data permintaan | Termasuk pesanan tidak terpenuhi | Hanya penjualan |
| Forecast | Ada kesalahan dan bias | Hanya angka tebakan |
| Kelayakan | Kapasitas dan bahan diperiksa | MPS melebihi kapasitas |
| Tindak lanjut | Sebab meleset dicatat dan satu perubahan diuji | Tidak ada perbaikan |
