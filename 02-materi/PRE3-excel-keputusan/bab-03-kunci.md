# Kunci Bab 3

Gunakan kunci setelah mengerjakan sendiri. Untuk soal terbuka, yang dinilai adalah alasanmu. Semua angka adalah ilustrasi.

## Bagian A: Konsep

**1. Bulan sebagai kolom.** Tabel itu sudah berupa rangkuman. Satu sifat (bulan) tersebar ke banyak kolom, sehingga menambah bulan berarti mengubah struktur, pengelompokan menurut waktu tidak bisa dilakukan, dan rincian seperti pelanggan serta saluran sudah hilang. Bentuk yang tepat adalah satu baris per transaksi dengan kolom Tanggal.

**2. Rentang tetap.** Baris di bawah baris 27 tidak ikut terbaca walaupun sudah di-refresh, dan tidak ada pesan error. Excel Table melebar otomatis, sehingga cukup refresh.

**3. Count of Nilai.** Kemungkinan ada sel kosong atau angka tersimpan sebagai teks di kolom Nilai. Cari dan perbaiki sel itu (filter kolomnya), refresh, ubah ringkasan ke Sum, lalu cocokkan Grand Total dengan sel kontrol. Mengganti ke Sum tanpa memperbaiki data membuat teks diabaikan.

**4. Sumbu dari nol.** Batang menyampaikan nilai lewat panjangnya, jadi memotong sumbu merusak perbandingan panjang. Garis dibaca dari posisi dan kemiringan, sehingga sumbu boleh tidak dari nol asalkan diberi label jelas.

**5. Yang tidak bisa disimpulkan** (dua di antaranya cukup): produk paling menguntungkan, piutang yang masih terbuka, sebab penurunan Februari, pola musiman, permintaan yang tidak terpenuhi, kas yang benar-benar diterima.

**6. SUMIFS** lebih cocok untuk laporan bersusunan tetap yang dipakai berulang, atau saat angkanya menjadi input model lain dan alamat selnya harus stabil.

## Bagian B: Hitungan dan Penerapan

**1. Maret per produk.**

| Produk | Pak | Nilai (Rp) |
|---|---|---|
| Rumah Tangga | 2.600 | 39.000.000 |
| Aroma | 400 | 18.000.000 |
| Hias | 340 | 10.200.000 |
| Ulang Tahun | 800 | 8.000.000 |
| **Total** | **4.140** | **75.200.000** |

**2. Porsi saluran Maret.** Grosir 52,4 juta (69,7%), Marketplace 18,3 juta (24,3%), Eceran 4,5 juta (6,0%).

**3. Harga rata-rata triwulan.**

```
Grosir      = 135.400.000 / 9.080 pak = Rp 14.912
Marketplace =  42.150.000 / 1.070 pak = Rp 39.393
```

Perbedaannya berasal dari bauran produk, bukan dari harga produk yang sama. Harga per produk di data ini sama di semua saluran. Grosir banyak membeli Rumah Tangga dan Ulang Tahun yang murah, sedangkan marketplace hanya menjual Aroma dan Hias. Rata-rata sederhana dari kolom Harga akan memberi angka yang salah.

**4. Porsi tempo.** Januari 30,0 / 75,0 = 40,0%. Februari 26,0 / 61,25 = 42,4%. Maret 30,9 / 75,2 = 41,1%.

**5. Tanpa Toko Sumber Rejeki.**

```
(211.450.000 - 65.000.000) / 3 = Rp 48.816.667 per bulan
```

Kelemahannya: hanya tiga bulan data, menganggap pelanggan lain tidak berubah, mengabaikan kemungkinan sebagian pembeli akhir toko itu pindah ke pelanggan lain atau membeli langsung, mengabaikan musim, dan tidak mengatakan apa pun tentang laba.

**6. Grafik porsi saluran.** Pilihan yang baik: kolom bertumpuk 100% per bulan (Grosir di bawah), atau garis porsi per saluran. Jumlah periodenya sedikit dan yang ditanyakan adalah komposisi. Porsinya:

| Saluran | Januari | Februari | Maret |
|---|---|---|---|
| Grosir | 62,0% | 59,6% | 69,7% |
| Marketplace | 13,0% | 23,0% | 24,3% |
| Eceran | 25,0% | 17,4% | 6,0% |

Contoh judul: "Porsi eceran turun dari 25% ke 6% dalam tiga bulan". Cantumkan total rupiah tiap bulan karena grafik 100% menyembunyikannya, dan catat bahwa kelengkapan rekap eceran belum diperiksa.

## Bagian C: Kasus

Contoh jawaban:

*Yang sudah ada:* Ulang Tahun menyumbang Rp 24,25 juta (11,5%) dari 2.425 pak selama triwulan, dibeli lewat grosir (Rp 19 juta) dan eceran (Rp 5,25 juta).

*Yang belum ada:* biaya bahan dan tenaga per pak, waktu kerja dan pemakaian cetakan, apakah toko yang membeli Ulang Tahun juga membeli produk lain karena lini ini lengkap, stok yang tidak laku, dan biaya tetap mana yang benar-benar hilang kalau lini dihentikan.

*Data yang dikumpulkan:* pemakaian bahan dan jam kerja per batch selama satu bulan, serta wawancara singkat dengan dua toko pembeli.

*Keputusan sementara:* jangan dihentikan dulu. Nilai penjualan terkecil bukan bukti rugi. Kalau margin kontribusinya positif dan kapasitas tidak sedang penuh, menghentikannya kemungkinan menurunkan laba. Tinjau lagi setelah data biaya ada, pada tanggal yang disepakati.

Jawaban yang lemah: langsung setuju atau menolak tanpa menyebut biaya dan dampak ke pelanggan.

## Tugas Lapangan: Rubrik

| Aspek | Bobot | Baik bila |
|---|---|---|
| Struktur data | 25 | Satu baris satu kejadian, nama baku, tipe data konsisten |
| Pencocokan | 25 | Total dicocokkan dengan kas atau rekening, selisih dijelaskan |
| PivotTable dan grafik | 20 | Menjawab pertanyaan yang ditulis lebih dulu, grafik jujur |
| Kesimpulan | 20 | Temuan, keterbatasan, tindakan, penanggung jawab |
| Keberlanjutan | 10 | Jelas siapa mengisi, kapan, dan siapa memeriksa |
