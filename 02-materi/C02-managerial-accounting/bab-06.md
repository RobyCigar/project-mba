# Bab 6. Anggaran Induk

> C02 Managerial Accounting. Bab ini memakai kartu biaya standar dari bab 5 dan neraca Pelita Jaya per 31 Januari 2027 dari C01. Pengelolaan kas musiman dan modal kerja yang lebih dalam dibahas di bab 7. Sangat disarankan mengerjakan bab ini di spreadsheet.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan fungsi anggaran sebagai alat perencanaan, koordinasi, dan pengendalian.
2. Menggambarkan susunan anggaran induk (master budget) dan ketergantungan antar bagiannya.
3. Menyusun anggaran penjualan, produksi, bahan baku, tenaga kerja, overhead, dan beban operasional.
4. Menyusun jadwal penerimaan dan pembayaran kas serta anggaran kas, termasuk kebutuhan pinjaman.
5. Menyusun proyeksi laporan laba rugi dan neraca, lalu memeriksa konsistensinya.
6. Menguji asumsi dengan skenario, serta mengenali jebakan perilaku dalam penganggaran.

Ukuran keberhasilan praktisnya: kamu bisa menjawab hari ini, "Kalau penjualan tiga bulan ke depan seperti perkiraan, di bulan mana uang kita paling menipis, dan apa yang harus disiapkan?"

## Cara Belajar Bab Ini

Jangan hanya membaca. Buat spreadsheet kosong dengan satu lembar untuk asumsi dan lembar lain untuk tiap anggaran. Masukkan semua angka contoh sebagai input, lalu bangun sisanya dengan rumus. Kalau neraca akhirmu seimbang, kemungkinan besar rumusmu benar. Setelah itu ubah satu asumsi dan lihat apa yang ikut bergerak. Di situlah kamu benar-benar memahami anggaran. Disiplin desain model (input terpisah dari proses) dibahas di PRE3.

Alokasikan satu sampai dua minggu, ditambah tugas lapangan.

## 6.1 Apa Itu Anggaran dan Mengapa Perlu

**Anggaran** (budget) adalah rencana kegiatan untuk periode tertentu yang dinyatakan dalam angka. Bukan sekadar daftar batas pengeluaran. Anggaran yang baik menjawab: kita akan menjual berapa, maka harus membuat berapa, maka harus membeli apa dan kapan, maka uang akan keluar dan masuk seperti apa.

| Fungsi | Artinya | Contoh |
|---|---|---|
| Perencanaan | Memikirkan masalah sebelum terjadi | Tahu di Januari bahwa bulan Maret butuh bahan dua kali lipat |
| Koordinasi | Menyatukan rencana penjualan, produksi, dan pembelian | Bagian penjualan tidak menjanjikan 500 lusin saat kapasitas habis |
| Komunikasi | Semua orang tahu targetnya | Karyawan tahu bulan sibuk dan bisa mengatur cuti |
| Pengendalian | Pembanding untuk kenyataan | Analisis varians (bab 5) |
| Alokasi sumber daya | Memilih di antara keinginan | Beli cetakan baru atau tambah stok |

Manfaat terbesar sering datang dari proses menyusunnya, bukan dari dokumennya. Saat menyusun, kamu dipaksa menuliskan asumsi: berapa pesanan diharapkan, berapa hari pelanggan menunda bayar, kapan supplier minta dilunasi.

### Anggaran bukan ramalan dan bukan target belaka

Tiga hal ini berbeda dan sebaiknya tidak dicampur.

- **Ramalan** (forecast): perkiraan paling jujur tentang apa yang akan terjadi.
- **Target**: apa yang ingin dicapai, boleh ambisius.
- **Anggaran**: rencana tindakan dan sumber daya yang disiapkan.

Kalau satu angka dipaksa menjadi ketiganya, orang akan bermain aman saat meramal supaya targetnya mudah, dan kas direncanakan dengan angka yang tidak jujur.

### Siapkan lembar asumsi dulu

Sebelum menghitung apa pun, kumpulkan semua asumsi di satu tempat. Ini yang dipakai untuk Pelita Jaya sepanjang bab ini (angka ilustrasi terpisah).

| Asumsi | Nilai |
|---|---|
| Harga jual per lusin | Rp 60.000 |
| Stok akhir barang jadi | 30% penjualan bulan berikutnya |
| Stok akhir bahan | 20% kebutuhan produksi bulan berikutnya |
| Penjualan tunai | 60%, sisanya bulan berikutnya |
| Pembayaran bahan | 40% bulan beli, 60% bulan berikutnya |
| Kas minimum | Rp 50.000.000 |
| Prive | Rp 7.000.000 per bulan |

Di spreadsheet, tidak boleh ada angka asumsi yang diketik langsung di dalam rumus. Kalau 60% tersebar di sepuluh sel, mengubahnya menjadi 40% hampir pasti menyisakan satu yang terlupa. Minta satu orang lain membaca lembar asumsi ini. Orang di produksi atau penjualan sering langsung melihat angka yang tidak masuk akal.

## 6.2 Peta Anggaran Induk

**Anggaran induk** (master budget) adalah rangkaian anggaran yang saling terhubung untuk seluruh usaha. Ia dimulai dari penjualan, karena hampir semua hal lain bergantung pada berapa yang bisa dijual.

```
Anggaran penjualan
   -> Anggaran produksi
        -> Anggaran bahan baku (pemakaian dan pembelian)
        -> Anggaran tenaga kerja langsung
        -> Anggaran overhead pabrik
   -> Anggaran beban penjualan dan administrasi
   -> Anggaran modal (pembelian aset tetap)
        -> Anggaran kas
             -> Proyeksi laba rugi
             -> Proyeksi neraca
```

Kelompok pertama (penjualan sampai beban operasional) disebut **anggaran operasional** (operating budget). Anggaran kas dan proyeksi laporan disebut **anggaran keuangan** (financial budget). Kalau penjualan salah, semuanya ikut salah. Itu sebabnya anggaran penjualan layak mendapat perhatian paling besar.

Untuk perusahaan jasa, rantainya lebih pendek: tidak ada anggaran produksi barang, tetapi ada anggaran **kapasitas jam** (lihat 6.10).

## 6.3 Anggaran Penjualan

Kita susun anggaran Pelita Jaya (usaha fiktif) untuk **Februari sampai April 2027**. Titik awalnya adalah neraca baku per 31 Januari 2027 dari C01. Semua asumsi ke depan di bab ini adalah **angka ilustrasi terpisah**.

Dina memperkirakan penjualan dalam lusin setara seharga Rp 60.000, seperti di bab 5.

| Bulan | Februari | Maret | April | Triwulan |
|---|---|---|---|---|
| Lusin terjual | 1.200 | 1.500 | 1.400 | 4.100 |
| Harga per lusin (Rp) | 60.000 | 60.000 | 60.000 | |
| Penjualan (Rp) | 72.000.000 | 90.000.000 | 84.000.000 | 246.000.000 |

Dina juga memperkirakan penjualan Mei dan Juni masing-masing 1.200 lusin. Angka itu dibutuhkan untuk menghitung stok akhir April.

### Dari mana perkiraan datang

Perkiraan penjualan untuk usaha kecil bisa dibangun dari beberapa sumber sekaligus:

1. Pesanan yang sudah pasti, termasuk yang sudah membayar uang muka.
2. Pelanggan tetap: tanyakan rencana mereka.
3. Pola tahun lalu untuk bulan yang sama, kalau datanya ada.
4. Peristiwa yang diketahui, misalnya hari raya, musim hajatan, atau pemadaman yang membuat permintaan lilin naik.
5. Kapasitas: angka yang tidak bisa diproduksi tidak boleh dijanjikan.

Catat alasan di samping tiap angka. Bulan depan kamu akan membandingkannya dengan kenyataan, dan dari situ kemampuan memperkirakanmu membaik. Teknik statistik untuk peramalan bisa dipelajari di C05.

### Contoh menyusun perkiraan dari bawah

Supaya angka Maret 1.500 lusin tidak muncul begitu saja, begini contoh rinciannya (ilustrasi terpisah).

| Sumber | Lusin | Keyakinan |
|---|---|---|
| Pelanggan toko tetap | 900 | Tinggi |
| Pesanan yang sudah dikonfirmasi | 300 | Tinggi |
| Penjualan eceran, mengikuti rata-rata | 200 | Sedang |
| Calon pelanggan baru | 100 | Rendah |
| **Total** | **1.500** | |

Kolom keyakinan memberi bahan untuk skenario. Kalau hanya sumber berkeyakinan tinggi yang terjadi, penjualan Maret 1.200 lusin. Dari situ kamu tahu sisi buruk yang wajar adalah turun sekitar 300 lusin, bukan angka acak.

Hati-hati dengan calon pelanggan. Kalau ada lima calon dengan peluang kecil, jangan memasukkan semuanya penuh. Salah satu cara: kalikan volume dengan peluangnya, lalu jumlahkan. Cara itu masuk akal untuk banyak calon kecil, tetapi menyesatkan untuk satu pesanan raksasa, karena kenyataannya pesanan itu akan terjadi penuh atau tidak sama sekali. Untuk yang seperti itu, buat skenario terpisah.

Ingat juga satuan. Pabrik lilin bisa menjual banyak ukuran dan warna. Total dalam lusin setara berguna untuk anggaran kas, tetapi produksi harian tetap perlu rincian per jenis, karena kekurangan warna putih tidak tertolong oleh kelebihan warna merah. Pengaruh bauran produk terhadap laba dibahas di bab 2.

## 6.4 Anggaran Produksi

Produksi tidak sama dengan penjualan, karena ada persediaan barang jadi.

```
Produksi = Penjualan + Persediaan akhir yang diinginkan - Persediaan awal
```

Kebijakan Dina: stok akhir barang jadi 30% dari penjualan bulan berikutnya, sebagai penyangga. Stok awal 1 Februari adalah Rp 18.000.000 di neraca. Pada biaya standar Rp 37.500 per lusin, nilainya setara 480 lusin.

| Lusin | Februari | Maret | April |
|---|---|---|---|
| Penjualan | 1.200 | 1.500 | 1.400 |
| Ditambah stok akhir | 450 | 420 | 360 |
| Total kebutuhan | 1.650 | 1.920 | 1.760 |
| Dikurangi stok awal | 480 | 450 | 420 |
| **Produksi** | **1.170** | **1.470** | **1.340** |

Stok akhir satu bulan selalu menjadi stok awal bulan berikutnya. Stok akhir April (360) adalah 30% dari penjualan Mei (1.200).

Ada satu pemeriksaan yang sering terlewat: **apakah pabrik sanggup?** Kalau kapasitas nyaman 1.200 lusin per bulan, produksi Maret 1.470 lusin berarti lembur, tambahan tenaga, atau harus memproduksi sebagian lebih awal di Februari. Anggaran yang mustahil dikerjakan bukan anggaran. Kendala kapasitas dibahas lebih jauh di bab 8 dan di C07.

### Mengapa stok penyangga punya harga

Kebijakan stok akhir 30% bukan angka suci. Stok yang lebih besar melindungi dari pesanan mendadak, tetapi menahan uang. Pada biaya standar Rp 37.500, stok akhir Februari 450 lusin bernilai Rp 16.875.000. Kalau kebijakan diturunkan menjadi 15%, stoknya 225 lusin dan sekitar Rp 8,4 juta tidak perlu tertanam di gudang. Sebagai gantinya, risiko mengecewakan pelanggan naik.

Pertanyaan untuk memilih persentasenya: seberapa sering pesanan datang melebihi perkiraan, berapa hari yang dibutuhkan untuk memproduksi tambahan, apakah pelanggan mau menunggu, dan apakah warnanya bisa luntur atau bentuknya berubah kalau disimpan lama. Untuk produk musiman atau warna khusus, stok sisa bisa sulit dijual, jadi penyangganya sebaiknya lebih kecil daripada produk putih polos yang selalu dicari.

Cara lain menyiasati puncak adalah meratakan produksi: membuat lebih banyak di bulan sepi untuk dijual di bulan ramai. Beban kerja lebih stabil dan lembur berkurang, tetapi kas keluar lebih awal. Anggaran induk memungkinkan kamu membandingkan kedua pilihan itu dengan angka. Perencanaan produksi dibahas lebih dalam di C07.

## 6.5 Anggaran Bahan Baku

Bahan dihitung dalam dua langkah: pemakaian, lalu pembelian.

```
Pembelian = Pemakaian produksi + Persediaan akhir bahan - Persediaan awal bahan
```

Takaran dan harga mengikuti kartu standar bab 5: 1,2 kg parafin (Rp 22.000 per kg) dan 1 set pelengkap (Rp 3.600) per lusin. Kebijakan stok akhir: 20% dari kebutuhan produksi bulan berikutnya. Produksi Mei diperkirakan 1.200 lusin.

Stok bahan awal Rp 23.000.000 terdiri dari 845 kg parafin (Rp 18.590.000) dan 1.225 set pelengkap (Rp 4.410.000).

### Parafin

| Kg | Februari | Maret | April |
|---|---|---|---|
| Pemakaian produksi | 1.404,0 | 1.764,0 | 1.608,0 |
| Ditambah stok akhir | 352,8 | 321,6 | 288,0 |
| Dikurangi stok awal | 845,0 | 352,8 | 321,6 |
| **Pembelian** | **911,8** | **1.732,8** | **1.574,4** |
| Nilai pembelian (Rp) | 20.059.600 | 38.121.600 | 34.636.800 |

Di lapangan parafin dibeli dalam kemasan tertentu, jadi angkanya dibulatkan ke kelipatan kemasan. Di sini dibiarkan apa adanya supaya hitungannya bisa dilacak.

### Pelengkap

| Set | Februari | Maret | April |
|---|---|---|---|
| Pemakaian produksi | 1.170 | 1.470 | 1.340 |
| Ditambah stok akhir | 294 | 268 | 240 |
| Dikurangi stok awal | 1.225 | 294 | 268 |
| **Pembelian** | **239** | **1.444** | **1.312** |
| Nilai pembelian (Rp) | 860.400 | 5.198.400 | 4.723.200 |

Total pembelian bahan: Februari Rp 20.920.000, Maret Rp 43.320.000, April Rp 39.360.000.

Perhatikan polanya. Februari pembeliannya kecil karena gudang masih penuh. Maret melonjak lebih dari dua kali lipat. Kalau Dina hanya melihat Februari, ia akan mengira uangnya longgar. Perbandingan ini juga mengingatkan bahwa stok awal yang besar adalah uang yang sudah dikeluarkan sebelumnya.

## 6.6 Anggaran Tenaga Kerja, Overhead, dan Beban Operasional

### Tenaga kerja langsung

```
Biaya tenaga kerja = Produksi x Jam per lusin x Tarif
                   = Produksi x 0,25 x 16.000
```

| Pos | Februari | Maret | April |
|---|---|---|---|
| Jam kerja | 292,5 | 367,5 | 335,0 |
| Upah (Rp) | 4.680.000 | 5.880.000 | 5.360.000 |

Di usaha dengan gaji tetap, angka ini lebih tepat dipakai untuk memeriksa apakah jam yang dibutuhkan masih tertampung. Untuk contoh ini, kita anggap upah produksi dibayar menurut jam, pada bulan yang sama.

### Overhead pabrik

Overhead dipisah menurut perilakunya (bab 1 dan 4).

- **Variabel**: Rp 4.000 per jam kerja, atau Rp 1.000 per lusin.
- **Tetap**, Februari dan Maret: Rp 3.000.000 per bulan, terdiri dari penyusutan peralatan Rp 1.100.000, porsi sewa Rp 1.000.000 (sudah dibayar di muka pada Januari), serta pemeliharaan dan utilitas tetap Rp 900.000.

Penyusutan naik dari Rp 1.000.000 di Januari karena cetakan Rp 6.000.000 yang dibeli 31 Januari mulai disusutkan (lima tahun, Rp 100.000 per bulan).

Pada bulan Maret Pelita Jaya berencana membeli mesin pencetak seharga Rp 36.000.000 tunai. Penyusutannya mulai April, Rp 600.000 per bulan (60 bulan), sehingga overhead tetap April menjadi Rp 3.600.000.

| Rupiah | Februari | Maret | April |
|---|---|---|---|
| Overhead variabel | 1.170.000 | 1.470.000 | 1.340.000 |
| Overhead tetap | 3.000.000 | 3.000.000 | 3.600.000 |
| Di antaranya bukan kas (penyusutan dan sewa) | 2.100.000 | 2.100.000 | 2.700.000 |

Pemisahan baris bukan kas sangat penting. Penyusutan dan porsi sewa adalah beban di laba rugi, tetapi tidak ada uang keluar pada bulan itu. Kalau keduanya masuk anggaran kas, kas akan terhitung dua kali berkurang.

Kas overhead (variabel ditambah utilitas tetap Rp 900.000) dibayar **bulan berikutnya**, mengikuti pola tagihan listrik Januari yang dibayar Februari.

### Beban penjualan dan administrasi

Gaji administrasi dan penjualan Rp 4.000.000 per bulan, ongkos kirim Rp 1.500 per lusin terjual, keduanya dibayar di bulan yang sama.

| Rupiah | Februari | Maret | April |
|---|---|---|---|
| Gaji | 4.000.000 | 4.000.000 | 4.000.000 |
| Ongkos kirim | 1.800.000 | 2.250.000 | 2.100.000 |
| **Total** | **5.800.000** | **6.250.000** | **6.100.000** |

Perhatikan bahwa ongkos kirim mengikuti **penjualan**, sedangkan biaya pabrik variabel mengikuti **produksi**.

### Memeriksa anggaran operasional sebelum lanjut

Berhenti sebentar dan uji kewajarannya sebelum masuk ke kas. Cara cepatnya:

- **Bahan per lusin.** Total pemakaian bahan triwulan dibagi total produksi harus sama dengan Rp 30.000. Di sini pemakaian parafin 4.776 kg x 22.000 ditambah 3.980 set x 3.600 = Rp 119.400.000, untuk 3.980 lusin.
- **Arus stok.** Stok awal ditambah produksi dikurangi penjualan harus sama dengan stok akhir: 480 + 3.980 - 4.100 = 360 lusin.
- **Arus bahan.** Stok awal parafin ditambah pembelian dikurangi pemakaian: 845 + 4.219 - 4.776 = 288 kg.
- **Kapasitas.** Jam kerja Maret 367,5 jam. Bagi dengan jumlah orang produksi dan jam kerja sebulan, lalu tanyakan apakah masuk akal bersama persiapan dan bersih-bersih.

Pemeriksaan seperti ini murah, dan menangkap kesalahan rumus sebelum menjalar ke kas, laba rugi, dan neraca. Di spreadsheet, buat sel pemeriksaan yang menampilkan selisih. Selama semuanya nol, kamu boleh melanjutkan.

## 6.7 Penerimaan, Pembayaran, dan Anggaran Kas

Di bagian inilah banyak usaha yang terlihat untung ternyata kehabisan uang.

### Jadwal penerimaan

Asumsi: 60% penjualan dibayar tunai pada bulan penjualan, 40% dibayar bulan berikutnya. Ada dua sisa dari Januari: piutang Rp 20.000.000 (seluruhnya tertagih Februari) dan uang muka Rp 5.000.000 untuk barang yang dikirim Februari.

Uang muka itu sudah diterima, jadi penjualan Februari yang masih harus dibayar hanya Rp 72.000.000 - Rp 5.000.000 = Rp 67.000.000.

| Rupiah | Februari | Maret | April |
|---|---|---|---|
| Piutang bulan sebelumnya | 20.000.000 | 26.800.000 | 36.000.000 |
| Penjualan tunai bulan ini (60%) | 40.200.000 | 54.000.000 | 50.400.000 |
| **Total penerimaan** | **60.200.000** | **80.800.000** | **86.400.000** |

Piutang akhir April adalah 40% x Rp 84.000.000 = Rp 33.600.000.

### Jadwal pembayaran bahan

Asumsi: 40% pembelian dibayar di bulan pembelian, 60% bulan berikutnya. Utang usaha Januari Rp 26.000.000 dilunasi Februari.

| Rupiah | Februari | Maret | April |
|---|---|---|---|
| Sisa bulan sebelumnya | 26.000.000 | 12.552.000 | 25.992.000 |
| 40% pembelian bulan ini | 8.368.000 | 17.328.000 | 15.744.000 |
| **Total pembayaran** | **34.368.000** | **29.880.000** | **41.736.000** |

Utang usaha akhir April adalah 60% x Rp 39.360.000 = Rp 23.616.000.

### Pinjaman, bunga, dan prive

- Utang bank lama Rp 28.000.000, cicilan pokok Rp 2.000.000 per bulan, bunga 1% per bulan dari saldo awal bulan. Angka bunga ini ilustrasi, bukan tarif pasar.
- Prive Pak Hasan Rp 7.000.000 per bulan.
- Dina menetapkan **saldo kas minimum** Rp 50.000.000, kira-kira satu bulan pengeluaran rutin. Kalau kas diperkirakan di bawah itu, usaha meminjam pada awal bulan dalam kelipatan Rp 5.000.000, bunga 1% per bulan, dan dikembalikan saat kas cukup.
- Pajak penghasilan diabaikan, seperti di C01. Cek aturan terbaru untuk usahamu.

### Anggaran kas

| Rupiah | Februari | Maret | April |
|---|---|---|---|
| **Kas awal** | **52.700.000** | **56.272.000** | **52.682.000** |
| Penerimaan dari pelanggan | 60.200.000 | 80.800.000 | 86.400.000 |
| Bayar bahan | (34.368.000) | (29.880.000) | (41.736.000) |
| Bayar upah produksi | (4.680.000) | (5.880.000) | (5.360.000) |
| Bayar overhead bulan lalu | (2.500.000) | (2.070.000) | (2.370.000) |
| Gaji dan ongkos kirim | (5.800.000) | (6.250.000) | (6.100.000) |
| Beli mesin | 0 | (36.000.000) | 0 |
| Cicilan pokok bank | (2.000.000) | (2.000.000) | (2.000.000) |
| Bunga bank lama | (280.000) | (260.000) | (240.000) |
| Prive | (7.000.000) | (7.000.000) | (7.000.000) |
| **Kas sebelum pendanaan tambahan** | **56.272.000** | **47.732.000** | **74.276.000** |
| Pinjaman baru | 0 | 5.000.000 | 0 |
| Pengembalian pinjaman baru | 0 | 0 | (5.000.000) |
| Bunga pinjaman baru | 0 | (50.000) | (50.000) |
| **Kas akhir** | **56.272.000** | **52.682.000** | **69.226.000** |

Perhatikan urutan ceritanya. Februari terasa aman. Maret, bulan penjualan tertinggi, justru bulan kas paling tertekan: ada pembelian mesin, dan tanpa pinjaman kas turun ke Rp 47.732.000, di bawah batas minimum. April longgar lagi dan pinjaman kecil itu dikembalikan.

Karena Dina melihatnya di awal Februari, ia punya pilihan: meminjam Rp 5.000.000, menunda pembelian mesin ke April, merundingkan mesin dibayar dua kali, atau menunda sebagian prive. Kalau baru tahu pada 25 Maret, pilihannya tinggal yang mahal atau yang memalukan.

Satu catatan jujur: saldo kas bulanan hanya memotret akhir bulan. Di tengah bulan, gaji dan supplier mungkin jatuh tempo sebelum pelanggan membayar. Untuk bulan yang ketat, buat rincian mingguan. Bab 7 membahas siklus konversi kas dan pola musiman.

### Turun ke minggu untuk bulan yang ketat

Maret layak dirinci. Total bulanannya sama dengan anggaran di atas, sebelum pendanaan tambahan. Pembagian per minggu ini ilustrasi terpisah.

| Rupiah (ribuan) | Minggu 1 | Minggu 2 | Minggu 3 | Minggu 4 |
|---|---|---|---|---|
| Kas awal | 56.272 | 53.390 | 22.450 | 28.450 |
| Penerimaan | 14.000 | 16.000 | 18.000 | 32.800 |
| Bahan | (12.552) | (8.000) | (5.000) | (4.328) |
| Upah | 0 | (2.940) | 0 | (2.940) |
| Overhead bulan lalu | (2.070) | 0 | 0 | 0 |
| Cicilan dan bunga | (2.260) | 0 | 0 | 0 |
| Mesin | 0 | (36.000) | 0 | 0 |
| Prive | 0 | 0 | (7.000) | 0 |
| Gaji dan ongkos kirim | 0 | 0 | 0 | (6.250) |
| **Kas akhir** | **53.390** | **22.450** | **28.450** | **47.732** |

Ternyata titik terendah bukan Rp 47,7 juta di akhir bulan, melainkan Rp 22,5 juta di minggu kedua. Dengan pinjaman Rp 5 juta pun, titik itu hanya sekitar Rp 27,5 juta, jauh di bawah batas minimum. Kalau Dina sungguh ingin menjaga Rp 50 juta setiap saat, ia perlu pinjaman jauh lebih besar, atau lebih baik: membayar mesin setelah penerimaan minggu keempat, atau memecah pembayarannya. Alternatifnya ia menetapkan bahwa batas minimum hanya berlaku di akhir bulan dan menerima batas bawah yang lebih rendah di tengah bulan. Itu keputusan kebijakan yang harus diambil dengan sadar.

### Pilihan menutup celah kas

Sebelum meminjam, periksa pilihan ini satu per satu, lengkap dengan biayanya.

| Pilihan | Keuntungan | Harga yang dibayar |
|---|---|---|
| Tagih piutang lebih cepat | Tanpa bunga | Bisa mengganggu hubungan pelanggan |
| Minta uang muka pesanan besar | Kas datang lebih awal | Pelanggan bisa keberatan |
| Tempo supplier lebih panjang | Menahan kas | Harga bisa naik atau prioritas turun |
| Tunda atau cicil aset | Meringankan bulan puncak | Kapasitas tertunda |
| Kurangi stok | Membebaskan uang | Risiko kehabisan bahan |
| Pinjaman jangka pendek | Cepat dan terukur | Bunga, syarat, dan kewajiban bayar |

Aturan praktisnya: aset berumur panjang seperti mesin sebaiknya tidak dibiayai dengan uang yang harus kembali dalam beberapa minggu. Cocokkan jangka pinjaman dengan umur manfaatnya. Pembiayaan dibahas lebih jauh di C03.

## 6.8 Proyeksi Laba Rugi dan Neraca

### Harga pokok penjualan

Persediaan dinilai pada biaya standar Rp 37.500 per lusin, termasuk overhead tetap Rp 2.500. Karena overhead tetap yang sebenarnya tidak persis sama dengan yang dibebankan, selisihnya (varians volume dan anggaran, bab 5) langsung dimasukkan ke HPP bulan itu.

| Rupiah | Februari | Maret | April |
|---|---|---|---|
| Overhead tetap anggaran | 3.000.000 | 3.000.000 | 3.600.000 |
| Dibebankan (produksi x 2.500) | 2.925.000 | 3.675.000 | 3.350.000 |
| Selisih ditambahkan ke HPP | 75.000 | (675.000) | 250.000 |
| HPP standar (terjual x 37.500) | 45.000.000 | 56.250.000 | 52.500.000 |
| **HPP proyeksi** | **45.075.000** | **55.575.000** | **52.750.000** |

Di April, sebagian selisih muncul karena mesin baru menambah penyusutan sementara tarif standar belum diperbarui. Ini sinyal untuk meninjau kartu standar.

### Proyeksi laba rugi

| Rupiah | Februari | Maret | April | Triwulan |
|---|---|---|---|---|
| Penjualan | 72.000.000 | 90.000.000 | 84.000.000 | 246.000.000 |
| HPP | (45.075.000) | (55.575.000) | (52.750.000) | (153.400.000) |
| **Laba kotor** | **26.925.000** | **34.425.000** | **31.250.000** | **92.600.000** |
| Beban penjualan dan administrasi | (5.800.000) | (6.250.000) | (6.100.000) | (18.150.000) |
| Beban bunga | (280.000) | (310.000) | (290.000) | (880.000) |
| **Laba bersih** | **20.845.000** | **27.865.000** | **24.860.000** | **73.570.000** |

Maret labanya tertinggi tetapi kasnya paling ketat. Ini inti pelajaran dari C01 yang sekarang bisa kamu lihat **sebelum** terjadi.

Angka laba di sini terlihat besar karena contoh ini karangan. Jangan menjadikannya patokan margin pabrik lilin. Perhatikan juga bahwa gaji pemilik tidak tercatat sebagai beban, karena Pak Hasan mengambil prive. Saat menilai apakah usaha benar-benar menguntungkan, tanyakan berapa biaya menggaji orang untuk menggantikan pekerjaannya.

### Proyeksi neraca per 30 April 2027

| Aset | Jumlah (Rp) | Cara mendapatkan |
|---|---|---|
| Kas | 69.226.000 | Anggaran kas |
| Piutang usaha | 33.600.000 | 40% penjualan April |
| Persediaan bahan baku | 7.200.000 | 288 kg parafin dan 240 set |
| Persediaan barang jadi | 13.500.000 | 360 lusin x 37.500 |
| Sewa dibayar di muka | 8.000.000 | 11.000.000 dikurangi 3 bulan |
| Peralatan | 102.000.000 | 66.000.000 ditambah mesin |
| Akumulasi penyusutan | (16.900.000) | 13.000.000 + 1.100.000 + 1.100.000 + 1.700.000 |
| **Total aset** | **216.626.000** | |

| Liabilitas dan ekuitas | Jumlah (Rp) | Cara mendapatkan |
|---|---|---|
| Utang usaha | 23.616.000 | 60% pembelian April |
| Utang overhead | 2.240.000 | Overhead variabel April ditambah 900.000 |
| Utang bank | 22.000.000 | 28.000.000 dikurangi 3 cicilan |
| Modal Pak Hasan | 168.770.000 | 116.200.000 + 73.570.000 - 21.000.000 |
| **Total liabilitas dan ekuitas** | **216.626.000** | |

Neraca seimbang. Ini pemeriksaan otomatis terkuat: kalau tidak seimbang, ada arus yang tercatat hanya di satu sisi. Tersangka paling sering adalah uang muka yang lupa dikurangkan, penyusutan yang ikut masuk anggaran kas, atau utang bulan lalu yang lupa dibayar.

Kenaikan modal juga menunjukkan hal lain: laba tertahan sekarang tersebar di kas, piutang, dan mesin. Rencana itu bisa dibaca bank, mitra, atau anggota keluarga.

## 6.9 Skenario dan Sensitivitas

Anggaran satu angka memberi ilusi kepastian. Tanyakan: apa yang terjadi kalau asumsi meleset?

Pilih dua atau tiga asumsi yang paling menentukan dan paling tidak pasti. Untuk Pelita Jaya: volume penjualan, harga parafin, dan kecepatan pelanggan membayar.

| Skenario (ilustrasi terpisah) | Asumsi | Dampak perkiraan |
|---|---|---|
| Dasar | Seperti di atas | Kas terendah Rp 52,7 juta dengan pinjaman Rp 5 juta |
| Penagihan lambat | Maret hanya 40% tunai, bukan 60% | Penerimaan Maret turun Rp 18.000.000 |
| Penjualan lemah | Maret turun 300 lusin, produksi sudah telanjur | Penerimaan Maret turun Rp 10.800.000, stok menumpuk |
| Bahan mahal | Parafin naik 10% sejak Februari | Pembayaran Februari sampai April naik sekitar Rp 7,2 juta |

Hitungan skenario penagihan lambat: 20% x Rp 90.000.000 = Rp 18.000.000 bergeser ke April. Kas Maret turun dari Rp 47,7 juta menjadi sekitar Rp 29,7 juta sebelum pinjaman, sehingga pinjaman yang dibutuhkan jauh lebih besar daripada Rp 5 juta. Dari semua asumsi di atas, perilaku bayar pelanggan bisa jadi yang paling menentukan, dan itu sesuatu yang bisa dikelola lewat syarat penjualan dan penagihan.

Untuk tiap skenario, tulis **pemicu** dan **tindakan**: "Kalau sampai tanggal 15 penerimaan kurang dari separuh rencana, pembelian mesin ditunda sebulan." Keputusan yang diambil saat tenang jauh lebih baik daripada saat panik.

### Meninjau anggaran setelah bulan berjalan

Anggaran baru berguna kalau dibandingkan dengan kenyataan. Misalkan Februari sudah lewat dan penjualan hanya 1.100 lusin (ilustrasi terpisah), dengan harga tetap. Gaji dan ongkos kirim aktual Rp 5.900.000.

| Pos (Rp) | Anggaran awal (1.200) | Anggaran fleksibel (1.100) | Aktual |
|---|---|---|---|
| Penjualan | 72.000.000 | 66.000.000 | 66.000.000 |
| Gaji dan ongkos kirim | 5.800.000 | 5.650.000 | 5.900.000 |

Penjualan turun Rp 6.000.000 karena volume. Biaya tampak hanya Rp 100.000 di atas anggaran awal, padahal dibanding anggaran fleksibel kelebihannya Rp 250.000. Itu logika yang sama dengan bab 5.

Lalu perbarui yang di depan. Kalau 100 lusin itu hilang permanen, turunkan perkiraan Maret dan April, lalu rencana produksi dan pembelian ikut turun. Kalau hanya bergeser ke Maret, periksa kapasitas. Rapat tinjauan cukup menjawab empat pertanyaan: apa yang meleset, mengapa, apakah akan berulang, dan apa yang diubah mulai minggu ini.

## 6.10 Anggaran untuk Software Company

Studio Kanvas (fiktif) tidak menjual lusin. Yang terbatas adalah jam orang. Angka berikut **ilustrasi terpisah**.

Tiga orang, masing-masing 160 jam kerja per bulan, dengan perkiraan 65% bisa ditagihkan (sisanya penjualan, administrasi, belajar, produk internal). Kapasitas tertagih = 3 x 160 x 65% = 312 jam per bulan.

| Pos per bulan | Jumlah (Rp) |
|---|---|
| Proyek: 312 jam x Rp 200.000 | 62.400.000 |
| Retainer media | 10.000.000 |
| **Total pendapatan** | **72.400.000** |
| Gaji dan tunjangan tim | (36.000.000) |
| Server, lisensi, dan layanan AI | (6.000.000) |
| Sewa dan operasional | (5.000.000) |
| **Laba usaha anggaran** | **25.400.000** |

Retainer di contoh ini diasumsikan tidak memakan jam dari 312 jam tersebut. Kalau memakan, kapasitas proyek harus dikurangi.

Tiga hal khas jasa:

1. **Uang datang menurut termin**, misalnya uang muka, saat serah terima, dan pelunasan. Pendapatan akrual dan kas bisa berjarak berbulan-bulan. Buat anggaran kas per proyek.
2. **Persentase jam tertagih** adalah asumsi paling sensitif. Turun dari 65% menjadi 50% berarti 240 jam, pendapatan proyek Rp 48 juta, turun Rp 14,4 juta sementara biaya hampir tidak berubah.
3. **Biaya layanan AI** sering berbasis pemakaian, dan harga serta model layanannya cepat berubah. Cek yang terbaru, anggarkan dengan cadangan, dan pantau bulanan.

Untuk ekspansi ke media dan AI, buat **anggaran terpisah** untuk inisiatif baru: berapa uang dan jam yang disediakan, sampai kapan, dan tanda apa yang membuatmu lanjut atau berhenti. Kalau dicampur dengan operasi inti, kerugian eksperimen tidak terlihat sampai menggerogoti kas.

## 6.11 Cara Menganggarkan dan Jebakan Perilakunya

### Beberapa pendekatan

| Pendekatan | Cara kerja | Kekuatan | Kelemahan |
|---|---|---|---|
| Inkremental | Angka lalu ditambah atau dikurangi persentase | Cepat | Mewarisi pemborosan |
| Berbasis nol (zero-based) | Tiap pos dibenarkan dari nol | Menguji kebiasaan lama | Makan waktu |
| Bergulir (rolling) | Setiap bulan selesai, tambahkan bulan baru | Selalu melihat ke depan | Butuh disiplin |
| Partisipatif | Orang yang mengerjakan ikut menyusun | Lebih realistis dan diterima | Bisa dilonggarkan |

Penganggaran berbasis nol dikenal luas lewat Peter Pyhrr yang menerapkannya di Texas Instruments sekitar tahun 1970. Sebaliknya, bank Swedia Svenska Handelsbanken dikenal meninggalkan anggaran tahunan tradisional sejak 1970-an dan mengendalikan kinerja dengan cara lain, sebuah contoh yang kemudian sering dibahas dalam gerakan *Beyond Budgeting*. Pelajarannya bukan "anggaran itu buruk", melainkan anggaran adalah alat, dan alat bisa dirancang ulang.

Untuk usahamu, saran praktis: **anggaran kas bergulir 13 minggu** atau tiga bulan, diperbarui rutin, lebih berguna daripada anggaran tahunan tebal yang dibuka sekali.

### Jebakan perilaku

- **Kelonggaran anggaran** (budget slack): penjualan sengaja diperkirakan rendah dan biaya tinggi supaya target mudah.
- **Habiskan atau hilang**: pos yang tidak terpakai dipotong tahun depan, sehingga orang menghabiskannya.
- **Kaku**: peluang bagus ditolak karena "tidak ada di anggaran".
- **Optimisme pemilik**: perkiraan penjualan dibuat dari harapan, bukan dari pesanan.
- **Anggaran sebagai cambuk**: selisih langsung dicari pelakunya, sehingga orang berhenti jujur.

Penawarnya: tuliskan asumsi, pisahkan ramalan dari target, bandingkan secara berkala dengan anggaran fleksibel (bab 5), dan bicarakan selisih sebagai informasi. Kaitan anggaran dengan penilaian kinerja dibahas di bab 10.

### Di usaha keluarga

Anggaran sering berbenturan dengan uang keluarga. Prive yang diambil "seperlunya" membuat anggaran kas mustahil dipercaya. Usulkan angka prive tetap per bulan, dengan aturan yang disepakati kalau keluarga butuh lebih. Sampaikan kepada ayahmu sebagai perlindungan bagi keduanya: keluarga punya kepastian uang rumah, usaha punya kepastian uang bahan.

### Siapa melakukan apa

Di usaha kecil, anggaran sering berhenti karena tidak ada pemiliknya. Kamu sudah terbiasa mendelegasikan, jadi pakai itu. Contoh pembagian:

| Tugas | Penanggung jawab | Kapan |
|---|---|---|
| Mencatat pesanan masuk dan perkiraan penjualan | Orang yang melayani pelanggan | Tiap Jumat |
| Hitung stok bahan dan barang jadi | Kepala produksi | Akhir bulan |
| Catat kas dan daftar piutang | Pembukuan | Harian |
| Memperbarui anggaran dan membahas selisih | Dina | Awal bulan |
| Menyetujui pembelian besar dan pinjaman | Pak Hasan | Sesuai kebutuhan |

Satu orang bisa memegang beberapa tugas. Yang penting setiap baris punya nama dan waktu. Simpan versi anggaran yang disetujui sebagai file terpisah dan jangan ditimpa. Perkiraan terbaru dibuat di salinan lain. Kalau anggaran awal terus diubah diam-diam, kamu kehilangan pembanding dan tidak bisa belajar seberapa jauh perkiraanmu meleset.

## Studi Kasus: Pesanan Besar yang Menggoda

(Fiktif, angka ilustrasi terpisah.) Pada awal Maret, sebuah distributor menawarkan pesanan tambahan 600 lusin untuk dikirim akhir Maret, harga Rp 55.000, dibayar 60 hari setelah kirim. Pak Hasan antusias. Dina diminta menghitung.

**Laba tambahan**, dengan biaya variabel standar Rp 35.000 dan ongkos kirim Rp 1.500:

```
Margin kontribusi per lusin = 55.000 - 35.000 - 1.500 = 18.500
Tambahan laba = 600 x 18.500 = 11.100.000
```

**Kas yang dibutuhkan**: biaya variabel dan kirim 600 x Rp 36.500 = Rp 21.900.000, sebagian besar keluar di Maret dan April, sementara uangnya (Rp 33.000.000) baru masuk akhir Mei. Maret sudah bulan terketat.

**Kapasitas**: produksi Maret menjadi 2.070 lusin, jauh di atas rencana 1.470 yang sudah tinggi.

Pesanan ini menguntungkan di laba rugi, tetapi bisa mematikan di kas dan produksi. Pilihan yang bisa dirundingkan: uang muka 40%, pengiriman bertahap, sebagian diproduksi di Februari memakai stok bahan, atau menolak. Keputusan terima atau tolak pesanan khusus dibahas rinci di bab 8. Pelajaran di sini: **setiap keputusan besar sebaiknya dilewatkan dulu ke anggaran kas.**

### Mulai kecil

Kalau semua tabel di bab ini terasa terlalu banyak untuk bulan pertama, mulai dari tiga: perkiraan penjualan, daftar pembayaran wajib, dan saldo kas per minggu. Jalankan dua bulan. Setelah orang terbiasa memberi angka tepat waktu, tambahkan anggaran produksi dan bahan. Proyeksi neraca bisa menyusul ketika catatan stok dan piutang sudah dipercaya. Model sederhana yang diperbarui jauh lebih berharga daripada model lengkap yang ditinggalkan. Ukur kemajuanmu dari satu hal: apakah bulan ini kamu lebih jarang dikejutkan oleh tagihan daripada bulan lalu.

## Kesalahan Umum

1. **Memulai dari biaya**, bukan dari penjualan.
2. **Menyamakan produksi dengan penjualan** dan melupakan perubahan stok.
3. **Menyamakan penjualan dengan uang masuk** dan pembelian dengan uang keluar.
4. **Memasukkan penyusutan ke anggaran kas**, atau melupakan pembelian aset dan cicilan pokok di sana.
5. **Melupakan prive** sebagai arus keluar.
6. **Tidak memeriksa kapasitas** produksi atau jam tim.
7. **Hanya satu skenario.**
8. **Membuat anggaran lalu disimpan.** Tanpa perbandingan bulanan, anggaran hanyalah latihan menulis.

## Rangkuman

- Anggaran induk adalah rangkaian anggaran yang berangkat dari penjualan dan berakhir pada proyeksi kas, laba rugi, dan neraca.
- Produksi = penjualan + stok akhir - stok awal. Pembelian = pemakaian + stok akhir - stok awal.
- Anggaran kas mengikuti waktu uang benar-benar bergerak, tidak mengikuti pengakuan pendapatan dan beban.
- Bulan paling menguntungkan belum tentu bulan paling aman secara kas.
- Neraca proyeksi yang seimbang adalah alat periksa model.
- Skenario dengan pemicu dan tindakan membuat anggaran berguna saat keadaan berubah.

## Glosarium

| Istilah | Arti |
|---|---|
| Anggaran induk (master budget) | Seluruh anggaran usaha yang saling terhubung |
| Anggaran operasional | Penjualan, produksi, biaya, dan beban |
| Anggaran keuangan | Kas dan proyeksi laporan keuangan |
| Saldo kas minimum | Batas kas yang dijaga sebagai penyangga |
| Proyeksi (pro forma) | Laporan keuangan perkiraan |
| Zero-based budgeting | Penganggaran yang membenarkan tiap pos dari nol |
| Rolling budget | Anggaran yang terus diperpanjang |
| Budget slack | Kelonggaran yang sengaja disisipkan |
| Sensitivitas | Seberapa besar hasil berubah saat satu asumsi berubah |
| Jam tertagih (billable hours) | Jam kerja yang bisa dibebankan ke klien |

## Soal Latihan

### Bagian A: Konsep

**A1.** Mengapa anggaran induk dimulai dari penjualan? Sebutkan satu keadaan ketika titik awalnya justru kapasitas.

**A2.** Jelaskan perbedaan ramalan, target, dan anggaran.

**A3.** Sebutkan tiga pos yang muncul di laba rugi tetapi tidak di anggaran kas bulan yang sama, atau sebaliknya.

**A4.** Apa itu budget slack, dan bagaimana menguranginya tanpa menghukum orang?

### Bagian B: Hitungan

**B1.** Penjualan: Juli 500, Agustus 700, September 600, Oktober 500 unit. Stok akhir 20% dari penjualan bulan berikutnya. Stok 1 Juli 120 unit. Hitung produksi Juli sampai September.

**B2.** Memakai hasil B1: 0,5 kg bahan per unit pada Rp 30.000 per kg. Stok akhir bahan 10% dari kebutuhan bulan berikutnya. Stok awal Juli 40 kg. Hitung pembelian Juli dan Agustus. Kalau 50% dibayar di bulan pembelian, 50% bulan berikutnya, dan utang awal Rp 3.000.000, hitung pembayaran Juli dan Agustus.

**B3.** Penjualan: Mei Rp 40 juta, Juni Rp 50 juta, Juli Rp 60 juta. Pola tagih: 30% di bulan jual, 50% bulan berikutnya, 18% dua bulan kemudian, 2% tidak tertagih. Hitung penerimaan Juli dan piutang yang masih bisa ditagih pada akhir Juli.

**B4.** Kas awal Rp 8 juta, penerimaan Rp 50,2 juta, pembayaran operasional Rp 52 juta, prive Rp 5 juta. Kas minimum Rp 10 juta, pinjaman dalam kelipatan Rp 1 juta, bunga diabaikan. Berapa pinjaman dan kas akhir?

**B5.** Penjualan 1.000 lusin x Rp 60.000, biaya standar Rp 37.500 per lusin, overhead tetap anggaran Rp 3.000.000 dengan volume normal 1.200 lusin, produksi 1.100 lusin. Beban penjualan dan administrasi Rp 4.000.000 ditambah Rp 1.500 per lusin, bunga Rp 200.000. Susun proyeksi laba rugi.

### Bagian C: Kasus

**C1.** Pada model Pelita Jaya, harga parafin naik 10% (menjadi Rp 24.200) untuk semua pembelian mulai Februari. (a) Berapa tambahan nilai pembelian Februari sampai April? (b) Berapa tambahan uang yang dibayar dalam periode itu? (c) Apakah pinjaman Rp 5 juta di Maret masih cukup menjaga saldo minimum? (d) Tindakan apa yang kamu usulkan?

**C2.** Seorang pemilik usaha fiktif berkata, "Anggaran tidak berguna, kenyataannya selalu beda." Susun jawaban singkatmu, lengkap dengan satu cara memulai yang ringan.

## Tugas Lapangan: Anggaran Kas Tiga Bulan

Tujuannya membuat anggaran kas tiga bulan untuk pabrik lilin, atau software company, memakai data nyata sejauh tersedia.

> Ajak ayahmu memperkirakan bersama. Kalau sebuah angka tidak diketahui, tulis perkiraan dan tandai keyakinannya rendah.

1. Kumpulkan penjualan beberapa bulan terakhir, pesanan yang sudah masuk, dan peristiwa yang akan datang.
2. Catat pola bayar pelanggan utama dan syarat tiap supplier.
3. Daftarkan pengeluaran tetap, pembelian besar yang direncanakan, cicilan, dan kebutuhan keluarga.
4. Susun anggaran penjualan, produksi, bahan, dan kas dengan tabel seperti bab ini.
5. Buat dua skenario buruk, lengkap dengan pemicu dan tindakan.
6. Setelah bulan pertama lewat, bandingkan dengan kenyataan dan tulis tiga pelajaran tentang cara kamu memperkirakan.

| Asumsi | Nilai | Sumber | Keyakinan |
|---|---|---|---|
| | | | |

Kirim tabel asumsi, anggaran kas, dan refleksinya (angka boleh disamarkan) kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Ray H. Garrison, Eric W. Noreen, dan Peter C. Brewer, *Managerial Accounting*. Bab anggaran induk.
- Jeremy Hope dan Robin Fraser, *Beyond Budgeting*. Kritik terhadap anggaran tradisional.
- Mike Michalowicz, *Profit First*. Cara pandang praktis mengatur kas usaha kecil. Bandingkan dengan pendekatan akrual yang kamu pelajari di sini.

Di bab 7, anggaran kas diperdalam: siklus konversi kas, pola musiman, dan cara bernegosiasi soal tempo pembayaran.
