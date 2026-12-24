# Kunci Bab 3

> Semua angka adalah angka ilustrasi. Untuk soal konsep, yang dinilai adalah ketepatan alasan, bukan kesamaan kalimat. Selisih beberapa rupiah karena pembulatan diterima.

## Bagian A: Konsep

**1. Tiga alasan.** Biaya peluang: uang muka hari ini bisa dipakai membeli parafin untuk pesanan lain. Inflasi: rupiah yang sama tahun depan mungkin membeli bahan lebih sedikit. Risiko: toko yang berjanji membayar tahun depan bisa tutup sebelum membayar.

**2. Majemuk dan tunggal.** Perbedaannya adalah bunga atas bunga. Pada jangka pendek bunga yang terkumpul masih kecil, sehingga bunga atasnya hampir tidak berarti. Makin lama, saldo bunga makin besar dan pertumbuhannya melengkung (eksponensial), sementara bunga tunggal tetap garis lurus.

**3. 1% per bulan.** 12% hanyalah angka nominal. Kalau bunga digandakan bulanan, efektif tahunannya (1,01)^12 - 1 = 12,68%. Kalau "1%" itu flat, bunga efektifnya jauh lebih tinggi lagi, sekitar 1,8% per bulan untuk tenor 12 bulan.

**4. Porsi bunga mengecil.** Bunga dihitung dari sisa pokok. Setiap cicilan mengurangi pokok, sehingga bunga bulan berikutnya lebih kecil. Karena cicilan tetap, bagian yang melunasi pokok makin besar.

**5. Menolak diskon.** Kalau kas tidak cukup dan dana pengganti lebih mahal daripada bunga tersirat atau tidak tersedia, atau kas itu dibutuhkan untuk hal yang hasilnya lebih tinggi. Hubungan dengan supplier juga perlu dipertimbangkan.

## Bagian B: Hitungan

### B1

```
Bunga = 15.000.000 x 0,015 x 8 = 1.800.000
Jumlah bayar = 16.800.000
```

### B2

```
FV = 25.000.000 x (1,008)^18 = 28.855.565
```

### B3

```
PV = 100.000.000 / (1,09)^4 = 70.842.521
```

### B4

```
FV = 1.500.000 x [(1,006)^36 - 1] / 0,006 = 60.075.401
```

Total setoran Rp 54.000.000, hasil sekitar Rp 6.075.401.

### B5

Untuk setiap Rp 100 tagihan, membayar di hari ke-15 cukup Rp 97. Menunda 45 hari berarti tambahan Rp 3 atas Rp 97.

```
Per 45 hari   = 3 / 97 = 3,09%
Per tahun     = (1 + 3/97)^(365/45) - 1 = sekitar 28,0%
```

Kesalahan yang sering terjadi: memakai 60 hari, padahal tambahan waktu yang "dibeli" hanya 45 hari.

### B6

```
A = 24.000.000 x 0,015 / [1 - (1,015)^-10] = 2.602.420
Total bayar = 26.024.202 (dengan cicilan sebelum dibulatkan)
Total bunga = 2.024.203
```

| Bulan | Cicilan (Rp) | Bunga (Rp) | Pokok (Rp) | Sisa pokok (Rp) |
|---|---|---|---|---|
| 1 | 2.602.420 | 360.000 | 2.242.420 | 21.757.580 |
| 2 | 2.602.420 | 326.364 | 2.276.057 | 19.481.523 |
| 3 | 2.602.420 | 292.223 | 2.310.197 | 17.171.326 |

## Bagian C: Kasus

### C1

**Tawaran flat 0,8%.**

```
Cicilan = 40.000.000 / 24 + 40.000.000 x 0,008 = 1.986.667
Total bunga = 320.000 x 24 = 7.680.000
```

**Tawaran efektif 1,1%.**

```
Cicilan = 40.000.000 x 0,011 / [1 - (1,011)^-24] = 1.905.433
Total bunga = sekitar 5.730.000
```

**Bunga efektif tawaran flat.** RATE(24; -1.986.667; 40.000.000) menghasilkan sekitar 1,46% per bulan, atau sekitar 18,9% efektif tahunan. Angka ini di atas 1,1% per bulan.

**Saran.** Ambil tawaran efektif 1,1% kalau biaya lain setara: cicilannya sekitar Rp 81.000 lebih ringan per bulan dan total bunganya sekitar Rp 1,95 juta lebih kecil.

**Pertanyaan sebelum tanda tangan** (dua di antaranya cukup): Berapa provisi, administrasi, dan asuransi, dan apakah dipotong dari pencairan? Berapa denda terlambat? Apakah ada penalti pelunasan dipercepat? Apa jaminannya? Apakah bunga tetap sepanjang tenor?

Catatan tambahan yang bernilai lebih: apakah pinjaman itu memang diperlukan, dan apakah cicilannya aman pada bulan penjualan paling sepi.

## Jawaban Pertanyaan Diskusi Studi Kasus

**1. Kas Rp 120.000.000.** Tunai masuk akal. Ia termurah, dan sisa kas Rp 75.000.000 masih jauh di atas kebutuhan bulanan Rp 30.000.000.

**2. Tingkat diskonto 2,5% per bulan.** PV cicilan 18 bulan memakai faktor sekitar 14,353. Total PV B menjadi sekitar 9.000.000 + 33.357.000 = Rp 42.357.000. Total PV C sekitar 9.500.000 + 32.090.000 = Rp 41.590.000. Tunai tetap Rp 45.000.000. Urutannya berubah: C paling murah, lalu B, lalu tunai. Alasannya, uang yang ditahan menghasilkan lebih tinggi daripada biaya pinjaman.

**3. Informasi yang belum ada.** Penghematan bahan bakar, tambahan kapasitas dan apakah ada pesanan untuk mengisinya, biaya perawatan, umur pakai, nilai jual tungku lama, dan risiko kalau tungku lama rusak. Kelayakan investasi dibahas dengan NPV di C03 bab 5.

## Catatan untuk Kasus Flat

Jawaban yang hanya menulis "pilih yang efektif" tanpa hitungan belum cukup. Tunjukkan tiga angka: cicilan, total bunga, dan bunga efektif setara. Ingat juga bahwa RATE memberi bunga per bulan, jadi jangan dibaca sebagai bunga tahunan.

## Catatan Penilaian Tugas Lapangan

Jawaban yang baik menyebut jenis bunga (flat atau efektif) dengan bukti, menulis tingkat diskonto beserta alasannya, dan menandai angka perkiraan sebagai perkiraan. Daftar kesepakatan yang jujur, termasuk yang tidak tertulis, lebih bernilai daripada tabel rapi berisi tebakan.
