# Ujian Akhir PRE3

> Excel untuk Keputusan. Waktu 3 jam. Total nilai 100. Bagian A: 6 soal pendek (30 poin, saran 1 jam). Bagian B: membangun model dari studi kasus (70 poin, 2 jam), dinilai dari ketepatan, kerapian, dan kesimpulan. Boleh membuka catatan. Kumpulkan jawaban Bagian A dan satu file spreadsheet untuk Bagian B. Semua angka adalah angka ilustrasi.

## Bagian A. Soal Pendek (5 poin per soal)

**A1.** Sebuah lembar menghitung laba dengan rumus `=B4*55000-B4*37000-5000000`. Sebutkan dua masalah desainnya, perbaiki susunannya, dan usulkan satu sel pengecekan error.

**A2.** Tuliskan rumus untuk (a) mengambil harga berdasarkan kode produk di sel B2 dari tabel harga, dengan pesan "Kode tidak ada" bila gagal; (b) menjumlahkan penjualan kode L02 antara tanggal di sel F1 dan F2; (c) cicilan bulanan pinjaman Rp 24.000.000, bunga 1% per bulan, 12 bulan. Untuk rumus, anggap nama kolom atau rentang sesukamu asal jelas.

**A3.** Kamu punya 2.000 baris penjualan berisi tanggal, produk, saluran, dan nilai. Jelaskan susunan PivotTable untuk melihat penjualan per bulan per saluran, dan pilih jenis grafik untuk (a) tren bulanan dan (b) perbandingan antar saluran. Beri alasan singkat.

**A4.** Kapan kamu memakai Goal Seek, data table dua arah, dan skenario? Beri satu contoh untuk masing-masing.

**A5.** Dalam sebuah model Solver, kendala jam mesin mengikat dengan shadow price Rp 80.000 per jam, berlaku sampai tambahan 20 jam. Sewa mesin tambahan Rp 60.000 per jam. Berapa jam sebaiknya disewa dan berapa tambahan margin bersihnya? Apa artinya bila sebuah kendala punya slack?

**A6.** Sebutkan tiga ciri dashboard satu halaman yang baik untuk pemilik usaha, dan satu kebiasaan yang menjaga angkanya tetap dipercaya.

## Bagian B. Studi Kasus: Model Keputusan Pelita Jaya (70 poin)

Pabrik Lilin Pelita Jaya (fiktif) ingin mengevaluasi Maret 2027 dan merencanakan April 2027. Data berikut **angka ilustrasi terpisah** untuk ujian ini.

### Data produk

| Kode | Produk | Harga per lusin (Rp) | Biaya variabel per lusin (Rp) | Parafin per lusin (kg) | Jam per lusin |
|---|---|---|---|---|---|
| L01 | Lilin putih | 40.000 | 28.000 | 1,0 | 0,2 |
| L02 | Lilin warna | 55.000 | 37.000 | 1,2 | 0,3 |
| L03 | Lilin aromaterapi | 120.000 | 75.000 | 2,0 | 0,8 |

Biaya tetap: Rp 5.000.000 per bulan.

### Transaksi

| Tanggal | Kode | Saluran | Lusin |
|---|---|---|---|
| 02/03/2027 | L01 | Toko | 120 |
| 03/03/2027 | L02 | Reseller | 90 |
| 05/03/2027 | L03 | Online | 25 |
| 08/03/2027 | L01 | Reseller | 150 |
| 10/03/2027 | L02 | Toko | 110 |
| 12/03/2027 | L03 | Toko | 30 |
| 15/03/2027 | L01 | Toko | 100 |
| 17/03/2027 | L02 | Online | 60 |
| 19/03/2027 | L03 | Reseller | 45 |
| 22/03/2027 | L01 | Online | 80 |
| 26/03/2027 | L02 | Reseller | 140 |
| 29/03/2027 | L03 | Online | 50 |
| 01/04/2027 | L02 | Toko | 70 |

### Data tambahan

- Stok parafin 31 Maret: 900 kg. Pemakaian per minggu dihitung dari pemakaian Maret dibagi 4. Lead time 2 minggu, stok pengaman 0,5 minggu. Status: PESAN bila di bawah titik pesan ulang, WASPADA bila di bawah 1,25 kali titik itu, selain itu AMAN.
- Kas 31 Maret: Rp 35.000.000. Batas minimum pemilik: Rp 20.000.000.
- Kapasitas April: parafin yang tersedia paling banyak 1.840 kg (termasuk stok), jam kerja 530. Permintaan maksimum: putih 800, warna 900, aromaterapi 360 lusin. Kontrak: putih minimal 400 lusin. Harga, biaya, dan koefisien sama dengan tabel produk.

### Tugas

1. **Struktur model (10 poin).** Pisahkan lembar atau blok input, data, hitung, dan output. Tidak ada angka asumsi tertanam di rumus. Sertakan minimal dua pengecekan error.
2. **Perhitungan Maret (10 poin).** Gunakan XLOOKUP (atau setara) dan SUMIFS. Hitung lusin, penjualan, biaya variabel, margin kontribusi per produk, dan laba Maret.
3. **Ringkasan dan grafik (8 poin).** PivotTable penjualan per saluran dan produk, plus satu grafik yang tepat.
4. **Skenario dan sensitivitas (14 poin).** Berdasarkan volume dan bauran Maret: pesimis (volume 80%, harga parafin naik Rp 3.000 per kg), dasar (100%, tetap), optimis (115%, turun Rp 1.000 per kg). Perubahan harga parafin mengubah biaya variabel sesuai pemakaian per lusin. Dengan Goal Seek, cari persentase volume Maret yang membuat laba nol. Buat data table dua arah: volume 80%, 100%, 120% dan kenaikan parafin Rp 0, 3.000, 6.000.
5. **Rencana April dengan Solver (14 poin).** Maksimalkan margin kontribusi. Laporkan rencana, margin, laba setelah biaya tetap, kendala mengikat, parafin yang harus dibeli, dan shadow price parafin serta jam.
6. **Dashboard (8 poin).** Satu halaman: penjualan, laba, kas, status parafin, rencana April.
7. **Kesimpulan (6 poin).** Maksimal 200 kata: rekomendasi, risiko terbesar, dan data yang perlu dicek sebelum dijalankan.
