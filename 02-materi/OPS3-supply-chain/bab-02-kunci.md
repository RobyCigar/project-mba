# Kunci Bab 2

> Semua angka adalah angka ilustrasi. Pembulatan kecil yang berbeda tidak masalah.

## Bagian A: Konsep

**A1.** Saat stok habis, penjualan hanya mencatat yang terkirim, bukan yang diminta. Ramalan jadi terlalu rendah, stok rendah, dan kehabisan berulang.

**A2.** Rata-rata memakai data lama yang levelnya lebih rendah daripada sekarang, sehingga hasilnya selalu di belakang.

**A3.** Sebagai pembanding. Metode yang tidak mengalahkan naive tidak layak dengan kerumitan tambahannya.

**A4.** Pilih yang biasnya lebih kecil. Bias menunjukkan kesalahan sistematis yang membuat stok terus terlalu rendah atau terus menumpuk. Periksa juga RMSE dan biaya meleset ke masing-masing arah.

**A5.** Tanpa memusatkan pada tren, kuartal yang jatuh belakangan tampak lebih tinggi karena tren, sehingga pengaruh tren tercampur ke indeks musim.

**A6.** Ramalan: yang paling mungkin terjadi. Target: yang ingin dicapai. Rencana stok: ramalan ditambah cadangan sesuai ketidakpastian dan biaya meleset.

## Bagian B: Hitungan

**B1.** Naive = **990**. MA 4 = (880 + 940 + 920 + 990) / 4 = **932,5**. Weighted MA 3 = 0,5 x 990 + 0,3 x 920 + 0,2 x 940 = **959**.

**B2.**

| Minggu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Perkiraan | 800,0 | 800,0 | 815,0 | 804,5 | 833,2 | 847,2 | 875,0 | 888,5 | 919,0 |

**B3.** Kesalahan naive minggu 5 sampai 8: -20, 60, -20, 70. Kesalahan ES: 46,9; 92,8; 45,0; 101,5.

| Metode | Bias | MAD | MAPE | Tracking signal |
|---|---|---|---|---|
| Naive | 22,5 | 42,5 | 4,5% | 2,1 |
| ES 0,3 | 71,5 | 71,5 | 7,6% | 4,0 |

**Naive lebih baik** pada periode ini. ES tertinggal karena data naik. Langkah berikutnya: coba Holt. Empat titik terlalu sedikit untuk kesimpulan tetap.

**B4.**

```
F = 940 + 25 = 965
L = 0,4 x 990 + 0,6 x 965 = 975
T = 0,3 x (975 - 940) + 0,7 x 25 = 28
Perkiraan 1 periode ke depan = 975 + 28 = 1.003
Perkiraan 2 periode ke depan = 975 + 2 x 28 = 1.031
```

Jawaban untuk dua periode ke depan adalah **1.031**.

**B5.** Tanpa musim = 6.500 / 1,30 = **5.000**. Perkiraan K3 = 5.100 x 0,75 = **3.825**.

**B6.** z = 200 + 0,2 x (260 - 200) = **212**. p = 4 + 0,2 x (2 - 4) = **3,6**. z / p = **58,9** batang per periode.

## Bagian C: Kasus

**C1.** Jangan memproduksi 10.000 hanya berdasarkan angka tanpa komitmen. Tanyakan dasar angkanya dan data penjualan mereka. Minta komitmen bertahap: uang muka atau pesanan pasti untuk sebagian, dengan tanggal konfirmasi. Produksi dasar mengacu pada sekitar 6.500, siapkan bahan yang bisa dipakai ulang untuk selisihnya, tunda pewarnaan, dan sampaikan batas waktu pesanan tambahan.

**C2.** Sampaikan sebagai data bersama, bukan kesalahan ayah: tampilkan kolom model dan kolom penyesuaian, lalu tanyakan informasi apa yang mendasari tiap penyesuaian. Pisahkan penyesuaian berdasar fakta (pesanan terkonfirmasi) dari perasaan. Aturan baru: penyesuaian wajib punya alasan tertulis, dan FVA ditinjau tiga bulan lagi. Jangan membuang pengetahuan ayah: mungkin ia tepat untuk jenis produk tertentu.

## Cara Memeriksa Jawabanmu

Kalau angkamu di B1 sampai B3 berbeda, periksa tiga hal. Pertama, barisnya: perkiraan untuk minggu t hanya boleh memakai data sampai minggu t - 1. Perkiraan yang diam-diam memakai aktual minggu itu sendiri akan tampak sangat akurat. Kedua, tanda kesalahan: selalu aktual dikurangi perkiraan, sehingga angka positif berarti ramalan terlalu rendah. Ketiga, pembulatan: simpan angka penuh di spreadsheet dan bulatkan hanya saat menampilkan.

Untuk B5 dan B6, perhatikan arah operasinya. Menghilangkan musim berarti membagi dengan indeks, sedangkan memasang musim berarti mengalikan. Pada Croston, z dan p hanya diperbarui saat ada pesanan, bukan di setiap periode kosong.

## Catatan untuk Studi Kasus Hari Raya

Kolom berdampingan menghormati pengalaman sambil membuatnya bisa diperiksa. Kalau tebakan ayah terus lebih akurat, pakai angkanya, catat alasannya, dan pelajari sinyal apa yang ia lihat. Risiko yang tersisa setelah pewarnaan ditunda: total permintaan salah, bahan lain habis, kapasitas pewarnaan dan pendinginan tidak cukup saat pesanan datang bersamaan.

## Catatan Penilaian Tugas Lapangan

| Aspek | Bobot | Ciri jawaban kuat |
|---|---|---|
| Kualitas data | 30 | Diminta dan dikirim dipisah, kejadian ditandai |
| Grafik dan pola | 20 | Pola disimpulkan dari data, keraguan ditulis |
| Hitungan dan kesalahan | 30 | Dibandingkan dengan naive, bias diperiksa |
| Refleksi | 20 | Alasan penyesuaian dicatat, tindakan jelas |
