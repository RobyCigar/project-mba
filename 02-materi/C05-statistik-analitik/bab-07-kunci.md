# Kunci Bab 7

Cocokkan setelah mengerjakan sendiri. Untuk soal konsep dan kasus, yang dinilai adalah alasannya, bukan kesamaan kalimat.

## Bagian A: Konsep

**A1.** Pertama, regresi hanya menunjukkan keterkaitan. Ada kemungkinan variabel ketiga, misalnya musim, menaikkan iklan dan penjualan sekaligus. Kedua, arahnya bisa terbalik: anggaran iklan sering ditetapkan sebagai persentase penjualan, sehingga penjualan yang menentukan iklan. Alasan lain yang sah: kedua deret hanya sama-sama bertren naik, data terlalu sedikit, atau R-squared didapat setelah mencoba banyak model. Bukti yang lebih kuat datang dari eksperimen (bab 6).

**A2.** Pada regresi sederhana, koefisien lusin memuat pengaruh lusin beserta apa pun yang ikut berubah bersama lusin. Pada regresi berganda, koefisien itu adalah perubahan jam per tambahan lusin di antara pesanan dengan jumlah warna yang sama. Di contoh bab, angkanya 0,889 dan 0,907. Selisihnya kecil karena lusin dan warna hampir tidak berkorelasi.

**A3.** Confidence interval untuk rata-rata hanya memuat ketidakpastian letak garis. Prediction interval memuat ketidakpastian itu **ditambah** variasi satu pesanan di sekitar garis. Variasi individu ini tidak hilang walau data diperbanyak.

**A4.** Curigai multikolinearitas, karena total jam kerja hampir pasti sebanding dengan jumlah karyawan. Periksa korelasi antar prediktor dan VIF, lalu coba model dengan salah satu saja. Bisa juga diganti menjadi jumlah karyawan dan jam per karyawan.

**A5.** Tiga dummy: reseller, daring, pameran. Koefisien daring adalah selisih perkiraan y antara saluran daring dan saluran toko, dengan prediktor lain tetap.

## Bagian B: Hitungan

**B1.** Rata-rata x = 3,5 dan rata-rata y = 20.

```
jumlah (x - 3,5)(y - 20) = 57
jumlah (x - 3,5)^2       = 17,5
b1 = 57 / 17,5 = 3,26
b0 = 20 - 3,26 x 3,5 = 8,60
pendaftar = 8,60 + 3,26 x iklan (juta rupiah)
```

Tafsiran: dalam rentang Rp 1 juta sampai Rp 6 juta, tambahan Rp 1 juta iklan per minggu berkaitan dengan tambahan sekitar 3,3 pendaftar. Intercept sekitar 8,6 adalah perkiraan tanpa iklan, tetapi itu di luar rentang data.

**B2.** R-squared = 1 - 4,34 / 190 = 0,977. s = akar (4,34 / 4) = sekitar 1,04 pendaftar.

**B3.** 3,26 ± 2,776 x 0,249 = 3,26 ± 0,69, yaitu sekitar 2,57 sampai 3,95 pendaftar per Rp 1 juta.

Dengan margin kontribusi Rp 400.000 per pendaftar: titik tengah menghasilkan sekitar Rp 1,30 juta, ujung bawah sekitar Rp 1,03 juta, ujung atas sekitar Rp 1,58 juta. Semuanya di atas biaya Rp 1 juta, tetapi di ujung bawah hampir impas. Asumsi yang harus disebut: hubungan itu sebab-akibat (belum terbukti, hanya enam minggu), tidak ada faktor waktu atau musim yang ikut naik, tetap berlaku pada tingkat belanja tambahan, dan margin sudah memperhitungkan pendaftar yang berhenti. Langkah wajar: naikkan bertahap sambil diuji.

**B4.** jam = -0,365 + 0,907 x 16 + 1,917 x 2 = -0,365 + 14,512 + 3,834 = sekitar 17,98 jam. Residual = 20 - 17,98 = sekitar 2,0 jam. Itu hampir tiga kali s (0,72), jadi layak ditanyakan: apakah ada kerusakan alat, pekerja pengganti, warna yang sulit, pengerjaan ulang, cuaca, atau salah catat?

**B5.**

```
Model 4 prediktor: 1 - 0,40 x 24 / 20 = 0,520
Model 9 prediktor: 1 - 0,36 x 24 / 15 = 0,424
```

Pilih model 4 prediktor. Tambahan lima prediktor tidak sebanding dengan kenaikan R-squared yang kecil. Konfirmasikan dengan uji pada data baru.

**B6.** VIF = 1 / (1 - 0,90) = 10. Variansi koefisien prediktor itu sekitar 10 kali lipat dibanding bila tidak berkorelasi, atau standard error sekitar 3,2 kali. Termasuk serius bila kamu ingin menafsirkan koefisiennya.

## Bagian C: Kasus

**C1.** Masalah utamanya variabel terlewat: beban pesanan memengaruhi jumlah pekerja baru **dan** kemungkinan cacat (terburu-buru, lembur, alat dipakai lebih lama). Koefisien pekerja baru menyerap sebagian pengaruh itu. Masukkan volume produksi atau pesanan harian, jam lembur, jenis produk, dan mungkin shift atau cetakan. Perhatikan bahwa pekerja baru dan volume bisa berkorelasi tinggi, jadi periksa VIF. Bukti yang lebih kuat: catat cacat per orang atau per batch, tambahkan pekerja baru juga pada minggu biasa sehingga keduanya bervariasi terpisah, dan bandingkan batch dengan dan tanpa pendampingan. Jawaban yang baik juga menyarankan memperbaiki pelatihan, bukan langsung berhenti merekrut, karena belum terbukti pekerja baru penyebabnya.

**C2.** Kekhawatiran: (1) 14 data dengan 9 prediktor hanya menyisakan 4 derajat bebas, sehingga model bisa mencocokkan kebetulan. (2) R-squared setinggi itu pada data penjualan bulanan mencurigakan, mungkin ada prediktor yang sebenarnya bagian dari penjualan (misalnya jumlah faktur) atau baru diketahui setelah bulan selesai. (3) Data urut waktu dengan tren bersama menghasilkan hubungan semu. (4) Kemungkinan multikolinearitas. (5) Prediktor dipilih setelah mencoba-coba. Yang diminta: daftar prediktor dan alasan pemilihannya, apakah nilainya tersedia saat peramalan, plot residual menurut waktu, VIF, model yang jauh lebih sederhana, serta uji pada bulan yang tidak dipakai melatih, dibandingkan dengan tebakan sederhana seperti "sama dengan bulan lalu" (bab 8).

## Panduan menilai tugas lapangan

- Keputusan yang dibantu disebut jelas.
- Definisi variabel tertulis dan prediktornya tersedia sebelum pekerjaan dimulai.
- Ada diagram pencar dan pemeriksaan residual.
- Besar meleset dilaporkan dalam satuan asli.
- Batas pemakaian (rentang data, kondisi proses) disebut.
- Tidak ada klaim sebab-akibat tanpa dasar.
