# Kunci Bab 5

Semua angka adalah angka ilustrasi. Untuk soal terbuka, jawaban lain yang beralasan tetap bisa benar.

## Bagian A: Konsep

1. Kesesuaian spesifikasi berarti produk memenuhi ukuran dan kriteria yang ditetapkan. Cocok dipakai berarti memenuhi kebutuhan pemakai. Lilin dengan berat dan warna tepat tetapi sumbunya terlalu tipis sehingga mati di tengah lolos yang pertama dan gagal yang kedua. Lilin bergores halus di dasar bisa gagal yang pertama tetapi tetap cocok dipakai.
2. Banyak pelanggan kecewa tidak mengeluh atau tidak meretur. Mereka diam dan pindah. Penjualan yang hilang dan reputasi tidak tercatat.
3. Batas kendali dihitung dari data proses dan menunjukkan rentang biasa proses. Batas spesifikasi ditetapkan dari kebutuhan pelanggan dan menunjukkan apa yang boleh diterima. Proses bisa terkendali tetapi tidak memenuhi spesifikasi.
4. Naik turun satu hari bisa jadi sebab biasa dari sistem. Menegur orang tidak mengubah sistem, membuat data disembunyikan, dan mendorong tampering. Periksa dulu apakah titik itu sinyal.
5. Contoh: gelas ukur khusus untuk satu bahan, colokan atau konektor yang hanya bisa masuk satu arah, wadah bumbu berwarna beda untuk garam dan gula, pemisah timbangan per warna.

## Bagian B: Hitungan dan Penerapan

### B1

Total 120.

| Jenis | Jumlah | Persen | Kumulatif |
|---|---|---|---|
| Berlubang | 48 | 40% | 40% |
| Sumbu miring | 36 | 30% | 70% |
| Warna | 18 | 15% | 85% |
| Patah | 12 | 10% | 95% |
| Lain-lain | 6 | 5% | 100% |

Sasaran pertama: berlubang, lalu sumbu miring. Keduanya 70%. Periksa juga biaya dan keparahan.

### B2

```
Total cacat = 75, total diperiksa = 1.500
p-bar = 0,05
s     = akar(0,05 x 0,95 / 150) = 0,0178
UCL   = 0,05 + 3 x 0,0178 = 0,1034 (sekitar 15,5 batang)
LCL   = negatif, dipakai 0
```

Hari ke-10 dengan 15 cacat (10%) masih di bawah UCL 10,34%. Menurut aturan titik di luar batas, belum ada sinyal, walaupun dekat batas. Wajar untuk mengamati dan mencatat kondisi hari itu, tetapi belum ada dasar mengubah proses.

### B3

```
Batas X-bar = 100,4 +/- 0,577 x 3,0 = 98,67 sampai 102,13 gram
Batas R     = 0 sampai 2,114 x 3,0 = 6,34 gram
sigma       = 3,0 / 2,326 = 1,29 gram
Cp          = 8 / (6 x 1,29) = 1,03
Cpk         = (104 - 100,4) / (3 x 1,29) = 0,93
```

Proses hampir tidak muat di spesifikasi dan rata-ratanya condong ke atas. Pertama, pusatkan rata-rata ke 100 gram (juga menghemat bahan). Setelah di tengah, Cpk menjadi sama dengan Cp, sekitar 1,03, masih tipis. Karena itu kurangi juga variasi, misalnya lewat cara tuang yang baku dan alat bantu takar. Pastikan dulu prosesnya stabil.

### B4

```
Sekarang: 200.000 + 500.000 + 1.800.000 + 1.500.000 = Rp 4.000.000
Baru:
  Pencegahan  = 200.000 + 600.000 = 800.000
  Penilaian   = 500.000
  Internal    = 1.800.000 x 50% = 900.000
  Eksternal   = 1.500.000 x 60% = 900.000
  Total       = Rp 3.100.000
Penghematan   = Rp 900.000 per bulan
```

Ini perkiraan. Uji dalam skala kecil dan ukur apakah penurunannya benar terjadi.

## Bagian C: Kasus

### C1. Lilin merah pucat

Contoh sebab menurut 6M:

- Material: pewarna dari batch atau pemasok berbeda, pewarna lama atau kena panas, jenis parafin atau stearin berubah.
- Method: takaran dikira-kira, urutan atau suhu saat mencampur berbeda, pengadukan kurang.
- Man: orang yang menimbang berbeda.
- Machine: panci masih berisi sisa lilin putih.
- Measurement: timbangan bergeser, tidak ada contoh batas warna.
- Lingkungan: stok jadi terkena matahari.

Dua yang sebaiknya diuji dulu: takaran dan batch pewarna. Caranya, buat batch kecil dengan takaran ditimbang tepat memakai pewarna baru dan lama, sisanya sama, lalu bandingkan dengan contoh batas di bawah cahaya yang sama setelah dingin. Tindakan segera: tahan stok dari batch yang sama dan hubungi pelanggan.

### C2. Studio Kanvas

Yang ditanyakan: apakah rilis itu lebih besar (jumlah fitur atau baris yang berubah), apakah cara menghitung atau label bug berubah, apakah pengujian lebih teliti, apakah ada orang atau teknologi baru, apakah tenggat dipotong, dan berapa yang kritis. Jumlah mentah menyesatkan karena ukuran rilis berbeda. Lebih adil membandingkan bug per fitur atau per unit pekerjaan, dan memisahkan menurut keparahan serta tempat ditemukan. Kalau tetap tinggi setelah disesuaikan, perlakukan sebagai sinyal dan cari sebab khususnya.

## Catatan untuk Studi Kasus Lilin Retak

1. Belum didukung data dan anak baru tidak bekerja di tahap yang menyebabkan retak. Kalau dipercaya, penyebab asli tetap jalan dan orang yang salah disalahkan.
2. Kalau retak mengikuti tempat (set lain yang dipindah ke dekat pintu ikut tinggi, set A di rak dalam turun), sebabnya tempat. Kalau set A tetap tinggi di rak dalam, sebabnya cetakan. Kalau keduanya berubah sebagian, mungkin dua sebab.
3. Periksa stok jadi dari set A, pisahkan yang retak, dan pertimbangkan memeriksa lebih ketat sebelum dikirim.
4. Tunjukkan data sebagai pertanyaan bersama, minta penjelasan ayah soal rak dekat pintu, dan ajak ia merancang percobaan.

## Catatan Penilaian Tugas Lapangan

Yang dinilai: definisi cacat bisa dipakai orang lain, data harian konsisten dengan konteks, Pareto benar, dugaan diuji dengan satu perubahan, ada angka sebelum dan sesudah dengan jumlah produksi yang sebanding, dan keputusan Act yang jelas. Hasil "tidak berhasil" yang dilaporkan jujur tetap bernilai penuh.
