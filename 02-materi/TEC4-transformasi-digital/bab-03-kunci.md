# Kunci Bab 3

## Bagian A: Konsep

**1.** POS menjawab "apa yang baru dibayar di konter", misalnya penjualan 2 paket tunai. CRM menjawab "siapa pelanggan kita dan apa yang sedang berlangsung", misalnya janji mengirim penawaran ke hotel hari Rabu. ERP menjawab "apa dampak kejadian pada stok, produksi, dan uang", misalnya pengiriman yang mengurangi stok dan menambah piutang.

**2.** Karena perangkat lunak memaksa jawaban atas hal yang kabur (stok minus, batas diskon, kapan percakapan menjadi pesanan). Bila tidak diputuskan, setelan bawaan yang memutuskan, dan itu dibuat untuk usaha lain. Keputusan tertulis juga menjadi bahan uji terima.

**3.** Sistem acuan adalah tempat resmi data dibuat dan diubah; yang lain hanya membaca salinan. Bila alamat bisa diubah di dua tempat, keduanya akan berbeda dan tidak ada aturan untuk memilih yang benar. Kiriman bisa salah alamat dan tagihan tidak sampai.

**4.** Rata-rata bisa menutupi kegagalan pada kebutuhan wajib. Aplikasi dengan skor tinggi tetapi tidak bisa melacak batch atau mengekspor data tetap tidak bisa dipakai. Tetapkan syarat gugur lebih dulu.

**5.** Siapa boleh melihat, siapa boleh mengubah, dan di mana salinan disimpan. Persetujuan pemegang rahasia (Pak Hasan) harus ada. Jawaban yang juga menyebut alternatif (hanya kode versi di sistem) lebih baik.

## Bagian B: Hitungan

**6.**

```
Penjualan  = 60 x 25.000 = 1.500.000
Harga pokok = 60 x 16.000 = 960.000
Laba kotor  = 540.000
```

Berubah: stok barang jadi turun 60, status pesanan menjadi Dikirim, piutang naik 1.500.000, jurnal penjualan dan harga pokok tercatat.

**7.**

```
Nilai tertimbang = 20x20% + 50x40% + 10x75% = 4 + 20 + 7,5 = 31,5 juta
Riwayat B = 5/20 = 25%
Hitung ulang = 4 + 50x25% + 7,5 = 4 + 12,5 + 7,5 = 24 juta
```

Catat bahwa 20 peluang masih sampel kecil.

**8.**

```
Seharusnya = 300.000 + 2.140.000 - 125.000 = 2.315.000
Selisih    = 2.290.000 - 2.315.000 = -25.000
```

Periksa, misalnya: struk dengan diskon atau retur yang tidak diinput, bukti pengeluaran dari laci, kesalahan kembalian, atau pembayaran nontunai yang tercatat sebagai tunai.

**9.**

```
Waktu per bulan = 18 x 3 x 26 = 1.404 menit = 23,4 jam
Biaya per bulan = 23,4 x 18.000 = 421.200
Hemat bersih    = 421.200 - 90.000 = 331.200
Balik modal     = 2.400.000 / 331.200 = sekitar 7,2 bulan
```

Sebutkan asumsi: waktu benar-benar terpakai ulang dan integrasi jarang gagal.

**10.**

```
Skor = (3x0,8 + 3x1,0 + 2x0,4 + 1x0,3) / 9 = (2,4 + 3,0 + 0,8 + 0,3) / 9 = 6,5 / 9 = 72,2%
```

Ragu pada kebutuhan bobot 2 (akal-akalan): di luar sistem, mudah terlupa. Kalau bobot 3 juga dianggap wajib, status 0,8 memenuhi ambang tetapi perlu dibuktikan di uji coba.

## Bagian C: Kasus

**11.** Jawaban baik menolak ERP penuh bulan depan. Contoh tahapan: bulan 1, beri kode pelanggan dan produk, tentukan aturan kredit dan pesanan, ukur angka dasar. Bulan 2, saldo piutang dicocokkan dan alur pesanan ke kas dijalankan di spreadsheet atau aplikasi ringan. Bulan 3-4, stok barang jadi dengan hitung fisik dan tanggal potong. Bulan 5-6, evaluasi apakah perlu ERP ringan, dengan fit-gap dan syarat gugur; dokumentasi proses berjalan paralel. Ditunda: modul produksi dan BOM berisi takaran, integrasi otomatis. Risiko orang tunggal (hanya Dina) diatasi dengan pengganti dan dokumen satu halaman. Takaran tetap dipegang Pak Hasan sampai aturan akses disepakati.

**12.** Untung: pesanan lebih cepat, lebih sedikit salah ketik, hubungan lebih erat. Rugi: ketergantungan pada satu pelanggan, jadwal dan stok terlihat (bisa dipakai menekan harga atau tempo), beban perawatan, risiko keamanan. Boleh dibuka: ketersediaan untuk produk yang mereka beli (misalnya "tersedia" atau batas jumlah), status pesanan milik mereka. Tidak boleh: stok total, jadwal pelanggan lain, biaya, BOM, takaran, data pelanggan lain. Syarat: akun baca saja dan terbatas, pesanan masuk sebagai draf yang dikonfirmasi pabrik, batas kredit tetap berlaku, bisa dicabut, perjanjian tertulis. Alternatif yang lebih murah (laporan mingguan atau formulir pesanan) patut ditawarkan dulu.

## Penjelasan Tambahan

- Persentase per tahap pipeline bukan fakta; ganti dengan riwayat saat datanya cukup.
- Balik modal pada soal 9 tidak menghitung waktu pemeriksaan kegagalan. Siswa yang mengurangi manfaat dengan asumsi wajar boleh diberi nilai penuh bila asumsinya ditulis.
- Contoh fit-gap di bab menghasilkan X 80,8% dan Y 68,3%, tetapi keduanya belum lolos syarat gugur.

## Rambu Pemeriksaan Esai

Nilai baik bila jawaban 11 dan 12:

1. Mulai dari alur dan data dasar, bukan dari nama produk.
2. Menyebut apa yang ditunda dan alasannya.
3. Menetapkan orang penanggung jawab dan penggantinya.
4. Melindungi takaran dan data pelanggan lain secara eksplisit.
5. Menyertakan jalan mundur atau cara mencabut akses.

## Catatan Penilaian

Total 100: Bagian A 25 (lima soal, masing-masing 5), Bagian B 45 (lima soal, masing-masing 9), Bagian C 30 (dua soal, masing-masing 15). Cara benar tetapi salah hitung mendapat separuh nilai soal itu. Pembulatan wajar diterima.
