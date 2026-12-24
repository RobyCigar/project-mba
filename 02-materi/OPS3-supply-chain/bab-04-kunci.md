# Kunci Bab 4. EOQ, Reorder Point, dan Safety Stock

> Semua angka adalah angka ilustrasi. Pembulatan yang sedikit berbeda tidak masalah selama cara hitungnya benar.

## Bagian A: Konsep

**1. Kurva landai.** Jumlah pesan bisa dibulatkan ke kemasan, muatan, atau jadwal pemasok tanpa banyak rugi, dan perkiraan S atau H yang kurang tepat tidak merusak keputusan.

**2. EOQ dan EPQ.** EOQ menganggap barang datang sekaligus. EPQ untuk barang yang masuk bertahap dari produksi. Selama produksi, sebagian sudah terjual, sehingga stok tidak pernah mencapai Q. Puncaknya Q x (1 - d/p).

**3. Lead time.** Keterlambatan satu hari berarti seluruh pemakaian satu hari harus disangga, karena itu sigma_L dikalikan dengan d. Variasi pemakaian harian sebagian saling mengimbangi sepanjang lead time. Seberapa besar dampaknya bergantung pada angkanya: kalau lead time sangat stabil, variasi pemakaian yang dominan.

**4. Dua ukuran.** Cycle service level menghitung seberapa sering satu siklus lewat tanpa kehabisan. Fill rate menghitung berapa bagian dari jumlah permintaan yang terpenuhi. Kehabisan yang sering tetapi kecil bisa memberi service level rendah dengan fill rate tinggi.

**5. Periodic review.** Stok tidak dipantau di antara jadwal cek, sehingga cadangan harus menutup R + L, bukan hanya L.

## Bagian B: Hitungan

### B1

```
EOQ        = akar(2 x 2.400 x 120.000 / 4.000) = 379,5 kg
Pesanan    = 2.400 / 379,5 = 6,3 kali
Total      = sekitar Rp 1.517.900
Pesan 400  : (6 x 120.000) + (200 x 4.000) = 720.000 + 800.000 = Rp 1.520.000
Pesan 300  : (8 x 120.000) + (150 x 4.000) = 960.000 + 600.000 = Rp 1.560.000
```

Pesan 400 kg. Selisihnya dari optimum sangat kecil. 300 kg juga bisa diterima kalau kas atau ruang ketat.

### B2

```
d = 18.000 / 300 = 60 per hari
1 - d/p = 1 - 60/300 = 0,8
EPQ = akar(2 x 18.000 x 50.000 / (800 x 0,8)) = 1.677 batang
Stok maksimum = 1.677 x 0,8 = 1.342 batang
```

### B3

```
SS  = 2,05 x 6 x akar(4) = 24,6, dibulatkan 25 kg
ROP = 15 x 4 + 25 = 85 kg
```

### B4

```
sigma_total = akar(5 x 36 + 144 x 4) = akar(756) = 27,5
SS          = 1,65 x 27,5 = 45,4, dibulatkan 46
ROP         = 12 x 5 + 46 = 106
```

### B5

```
Kekurangan per siklus = 30 x 0,0206 = 0,62
Fill rate             = 1 - 0,62 / 300 = 99,79%
```

### B6

```
Level target = 12 x 15 + 1,65 x 4 x akar(15) = 180 + 25,6 = 205,6, dibulatkan 206
Pesan        = 206 - 70 = 136
```

### B7

Posisi = 150 + 200 - 180 = 170. Lebih kecil daripada ROP 189, jadi pesan sekarang, walaupun gabungan stok di rak dan pesanan jalan terlihat 350.

## Bagian C: Kasus

### C1. Sumbu

**1. Mengapa gagal.** Titik pesan 60 gulung hanya sama dengan pemakaian rata-rata selama lead time rata-rata (12 x 5). Tidak ada cadangan sama sekali, sehingga setiap pemakaian di atas rata-rata atau kiriman terlambat menghasilkan kekurangan. Kira-kira separuh siklus berisiko kehabisan.

**2. Tambahan stok.** Titik pesan naik dari 60 menjadi 106, sehingga stok rata-rata bertambah sekitar 46 gulung. Untuk menilainya perlu harga sumbu per gulung dan tingkat biaya simpan (biaya tambahan = 46 x harga x tingkat), biaya satu kali berhenti produksi, dan perkiraan frekuensi berhenti sesudah perubahan. Sumbu biasanya bernilai kecil, sehingga kemungkinan sepadan, tetapi tetap harus dicek dengan angka nyata. Catatan: dengan 95% per siklus, kekurangan masih bisa terjadi sesekali. Untuk bahan murah dan kritis, pertimbangkan 99%.

**3. Jadwal tetap.** Cadangan harus menutup R + L = 11 hari.

```
Level target = 12 x 11 + 1,65 x 6 x akar(11) = 132 + 32,8 = 165 gulung
```

Kalau variasi lead time ikut dihitung (tidak diminta), sigma = akar(11 x 36 + 144 x 4) = 31,2, sehingga target sekitar 184 gulung. Jadwal tetap memudahkan disiplin, tetapi tidak memperbaiki pemasok yang telat dan menambah stok.

**4. Pemasok kedua.** Lebih masuk akal kalau tambahan harga (8% x belanja sumbu setahun, atau hanya untuk porsi yang dibeli darurat) lebih kecil daripada gabungan penghematan cadangan dan berkurangnya biaya berhenti, atau kalau ketergantungan pada satu pemasok itu sendiri berbahaya. Pilihan tengah: pemasok lama sebagai utama, pemasok cepat untuk keadaan darurat atau sebagian kecil volume. Mutu sumbu pemasok baru harus diuji bakar dulu.

### C2. Jadwal kirim tetap dengan harga naik 1%

Jawaban yang baik mencakup:

- **Data:** pemakaian harian dan sebarannya, riwayat lead time sekarang, belanja parafin setahun, H, biaya per pesanan, biaya per kejadian kehabisan.
- **Biaya sekarang:** biaya pesan + simpan (termasuk safety stock sekarang) + kehabisan yang diharapkan.
- **Biaya tawaran:** sama, ditambah 1% x belanja setahun. Contoh: pada belanja Rp 150.000.000 tambahannya Rp 1.500.000 setahun.
- **Perbandingan:** jadwal dua mingguan berarti periodic review, sehingga cadangan harus menutup R + L walaupun sigma_L turun. Biaya pesan bisa naik atau turun. Dengan angka contoh bab ini (penurunan SS puluhan kg dan H Rp 5.000), penghematan simpan saja jauh di bawah Rp 1.500.000, sehingga tawaran hanya layak kalau kehabisan atau beli darurat berkurang banyak.
- **Risiko di luar angka:** apakah janji "pasti" tertulis dan ada akibatnya kalau dilanggar, fleksibilitas saat musim ramai, ketergantungan yang makin besar, dan mutu.

Keputusan bisa berupa uji coba beberapa bulan sambil mencatat ketepatan kirim sebelum berkomitmen lebih panjang.
