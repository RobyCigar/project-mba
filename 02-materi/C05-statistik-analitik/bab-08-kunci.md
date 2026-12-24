# Kunci Bab 8

Cocokkan setelah mengerjakan sendiri. Untuk soal konsep dan kasus, alasan lebih penting daripada kesamaan kalimat.

## Bagian A: Konsep

**A1.** Forecast adalah perkiraan paling mungkin ("permintaan sekitar 90 lusin"), target adalah yang ingin dicapai ("110 lusin"), rencana adalah tindakan ("produksi 98 lusin dan cari dua reseller"). Jawaban yang baik menjelaskan akibat bila dicampur, misalnya produksi berdasarkan target menumpuk stok.

**A2.** Rata-rata bergerak adalah rata-rata nilai masa lalu, yang berpusat kira-kira di tengah jendela. Pada deret naik, nilai-nilai itu lebih rendah daripada nilai berikutnya, sehingga ramalannya terlalu rendah. Jendela lebih panjang membuat ketertinggalannya lebih besar.

**A3.** Alpha = 1: ramalan sama dengan aktual terakhir, yaitu naive forecast. Alpha mendekati 0: ramalan hampir tidak berubah dari nilai awal dan hampir mengabaikan data baru.

**A4.** Pembagian acak membuat model belajar dari masa depan untuk "meramal" masa lalu, sehingga error tampak kecil secara palsu. Di kenyataan, saat meramal kamu hanya punya masa lalu.

**A5.** Permintaan tampak lebih rendah daripada sebenarnya, ramalan turun, produksi turun, dan stok habis lagi. Tandai bulan itu, perkirakan permintaan yang hilang dari pesanan yang ditolak atau laju penjualan sebelum habis, dan tulis bahwa angka itu perkiraan.

## Bagian B: Hitungan

**B1.** Ramalan minggu 4 = 42,0. Minggu 5 = 44,7. Minggu 6 = 45,3. Minggu 7 = (48 + 46 + 50) / 3 = 48,0.

Error minggu 4 sampai 6: 6,0, 1,3, 4,7. MAE = 4,0 dan bias = +4,0. Semua ramalan terlalu rendah karena ada tren naik.

**B2.**

| Minggu | Ramalan |
|---|---|
| 2 | 40,00 |
| 3 | 41,20 |
| 4 | 41,44 |
| 5 | 43,41 |
| 6 | 44,19 |
| 7 | 45,93 |

**B3.** Error A: 10, -10, -10, 10. Error B: 0, 0, 0, 30.

| Metode | Bias | MAE | RMSE | MAPE |
|---|---|---|---|---|
| A | 0 | 10,0 | 10,0 | 10,0% |
| B | 7,5 | 7,5 | 15,0 | 6,8% |

MAE dan MAPE memilih B, RMSE dan bias memilih A. Kalau satu kekurangan besar sangat mahal (pelanggan utama hilang), pilih A. Kalau biaya sebanding dengan besar meleset, B boleh, tetapi cari tahu apa yang terjadi di periode keempat. Empat titik terlalu sedikit untuk keputusan akhir.

**B4.** Tren t = 13 sampai 16: 630, 640, 650, 660. Ramalan: 630 x 0,80 = 504, 640 x 1,00 = 640, 650 x 0,90 = 585, 660 x 1,30 = 858.

Aktual K1 520: bebas musim = 520 / 0,80 = 650, sekitar 3,2% di atas tren 630. Satu titik belum cukup untuk menyatakan tren berubah. Pantau kuartal berikutnya.

**B5.** Stok pengaman = 1,645 x 15 = 24,7, dibulatkan 25. Kebutuhan tersedia = 240 + 25 = 265. Produksi = 265 - 40 = 225 lusin. Asumsi: stok 40 layak jual, ramalan tidak bias, dan tidak ada batas kapasitas.

**B6.**

```
L baru = 0,4 x 220 + 0,6 x (200 + 10) = 88 + 126 = 214
T baru = 0,2 x (214 - 200) + 0,8 x 10 = 2,8 + 8 = 10,8
ramalan dua periode ke depan = 214 + 2 x 10,8 = 235,6
```

## Bagian C: Kasus

**C1.** Karena forecast menentukan bonus, tim punya insentif merendahkannya. Yang dihasilkan adalah target yang aman, bukan forecast. Akibatnya produksi dan pembelian bahan terlalu kecil, stok habis atau lembur mendadak, dan pelanggan menunggu. Perbaikan: pisahkan forecast dari target bonus, ukur akurasi dan bias forecast secara terbuka, mulai dari ramalan statistik lalu catat penyesuaian beserta alasannya, dan jangan menghukum orang yang jujur soal angka tinggi yang tidak tercapai karena sebab wajar.

**C2.** Cara kerja yang baik: gambar data, tandai bulan pesanan instansi, ramal permintaan rutin tanpa bulan itu, dan perlakukan pesanan instansi sebagai kejadian terpisah yang ditanyakan langsung (apakah akan berulang, kapan). Pakai naive dan moving average atau SES sebagai baseline, bertanya kepada orang berpengalaman tentang bulan ramai, sajikan rentang atau skenario, dan perbarui tiap bulan. Produksi bertahap agar bisa dikoreksi. Yang tidak boleh diklaim: pola musiman (belum ada dua siklus), tren jangka panjang yang pasti, atau akurasi yang belum diuji.

## Panduan menilai tugas lapangan

- Data punya definisi yang jelas, permintaan dibedakan dari pengiriman.
- Ramalan ditulis sebelum periodenya terjadi.
- Ada baseline naive dan perbandingan error pada periode yang sama.
- Kejadian khusus ditandai.
- Rekomendasi produksi disertai rentang dan asumsi.
- Keterbatasan data ditulis terus terang.
