# Kunci Bab 4

## Bagian A: Konsep

**A1.** Sebab wajar ditangani dengan mengubah sistem (alat, metode, bahan). Sebab khusus ditangani dengan menemukan kejadiannya, menghilangkannya, dan mencegah terulang.

**A2.** Selisih satu batang sebagian besar acak dan tidak memprediksi batang berikutnya. Koreksi menambahkan variasi dari galat sebelumnya, sehingga sebaran membesar (tampering).

**A3.** Rata-rata subgroup sebarannya lebih sempit daripada batang tunggal, sehingga rata-rata bisa di dalam spesifikasi padahal ada batang yang gagal. Spesifikasi berlaku untuk tiap unit.

**A4.** Sebarannya cukup sempit (potensi baik), tetapi rata-rata terlalu dekat ke satu batas. Perbaiki pemusatan dulu.

**A5.** Terkendali hanya berarti bisa diperkirakan. Tingkat cacatnya bisa stabil tinggi atau tidak memenuhi kebutuhan pelanggan.

## Bagian B: Hitungan

### B1

```
x-bar  = 17,59
MR     = 0,03; 0,06; 0,05; 0,03; 0,05; 0,03; 0,03; 0,04; 0,02
MR-bar = 0,34 / 9 = 0,0378
UCL    = 17,59 + 2,66 x 0,0378 = 17,69
LCL    = 17,49
UCL MR = 3,267 x 0,0378 = 0,123
```

Semua titik dan semua MR di dalam batas. Tidak ada sinyal. Dengan hanya 10 titik, batasnya masih sementara.

### B2

```
X-double-bar = 80,18     R-bar = 1,225
UCL X-bar    = 80,18 + 0,577 x 1,225 = 80,88
LCL X-bar    = 79,47
UCL R        = 2,114 x 1,225 = 2,59
```

Subgroup 7 (81,1) di atas UCL. Semua R di dalam batas. Setelah sebabnya ditemukan dan dikeluarkan:

```
X-double-bar = 80,04     R-bar = 1,229
UCL X-bar    = 80,75     LCL X-bar = 79,33
UCL R        = 2,60
```

### B3

```
p-bar = 135 / 3.000 = 4,5%
s     = akar(0,045 x 0,955 / 150) = 0,0169
UCL   = 4,5% + 3 x 1,69% = 9,58%
LCL   = 0 (hasil negatif)
Hari 9 = 18 / 150 = 12%, di atas UCL
```

Hari 9 adalah sinyal. Batas 9,58% setara sekitar 14,4 batang.

### B4

```
Cp  = 4 / (6 x 0,5) = 1,33
Cpk = min(82 - 80,6; 80,6 - 78) / 1,5 = 1,4 / 1,5 = 0,93
```

Perbaikan pertama: geser pusat ke 80 (sesuaikan takaran atau cara tuang), bukan memperkecil sebaran. Di pusat 80,0, Cpk = 2,0 / 1,5 = 1,33. Perkiraan di atas 82 gram turun dari sekitar 0,26% ke sekitar 0,003% di tiap sisi (sekitar 0,006% total), dengan asumsi normal.

### B5

Lama pelelehan: satu nilai per batch, pakai I-MR. Gores per 100 batang dengan jumlah tetap: chart c. Kalau jumlah yang diperiksa berubah, chart u.

## Bagian C: Kasus

### C1

Delapan titik di satu sisi adalah sinyal ke arah baik. Cari yang berubah: cara periksa, penilai, definisi, bahan, orang, cuaca. Pastikan bukan pengukuran yang berubah (uji kesepakatan bab 3). Kalau perbaikan nyata, temukan sebabnya, jadikan standar, lalu hitung ulang batas. Kalau tidak ditemukan, jangan dipakai sebagai alasan menghukum atau memberi bonus.

### C2

Jawaban baik memuat: satu ukuran yang juga dikhawatirkan ayah; ia menandai batch yang "terasa beda" sebelum titik dihitung; data dicatat tanpa mengubah cara kerja; kriteria keberhasilan disepakati di awal (misalnya apakah chart menangkap masalah yang tidak ia rasakan, atau sebaliknya); hasil "chart tidak membantu" diterima; ia dilibatkan menyusun rencana reaksi.

## Panduan Membahas Jawaban

Untuk B1 dan B2, periksa urutan kerja: rentang dihitung dan dibaca lebih dulu, baru nilai individual atau rata-rata. Siswa yang menghitung batas dengan simpangan baku seluruh data akan mendapat batas yang lebih lebar bila ada pergeseran. Jelaskan bahwa chart memakai MR-bar atau R-bar agar pergeseran tidak ikut masuk ke dalam batas.

Untuk B3, ingatkan bahwa batas bawah negatif ditulis nol, dan bahwa kesimpulan "sinyal" belum menyebut sebab. Jawaban lengkap menambahkan langkah penelusuran: periksa pencatatan, lalu bahan, alat, orang, dan kejadian hari itu.

Untuk B4, jawaban yang hanya menyebut Cpk rendah belum cukup. Siswa perlu membandingkannya dengan Cp dan menyimpulkan bahwa masalahnya pemusatan. Sebelum menggeser takaran di pabrik nyata, perubahan diuji pada batch kecil bersama orang yang paling mengenal proses, dan hasilnya dicatat di chart.

## Tugas Lapangan: Rubrik Singkat

| Unsur | Bobot |
|---|---|
| Alasan pemilihan ukuran, alat diperiksa, cara sampel jelas | 20 |
| Data berurutan dengan catatan kejadian | 20 |
| Chart dan batas dihitung benar | 25 |
| Sinyal ditelusuri, titik tidak dibuang tanpa sebab | 20 |
| Kapabilitas hanya bila layak, asumsi dinyatakan, rencana reaksi ada | 15 |

Kesalahan yang paling sering: memakai batas spesifikasi sebagai batas kendali, dan menghitung Cpk dari proses yang masih punya sinyal. Keduanya mengurangi nilai pada unsur terkait.
