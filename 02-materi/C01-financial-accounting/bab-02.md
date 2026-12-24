# Bab 2. Siklus Akuntansi

> C01 Financial Accounting. Di bab 1 kamu melihat hasil akhirnya: tiga laporan Pelita Jaya untuk Januari 2027. Di bab ini kamu membangun laporan itu sendiri, mulai dari transaksi mentah sampai buku ditutup. Semua angka Pelita Jaya adalah **angka ilustrasi** dan usahanya **fiktif**.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan urutan siklus akuntansi dari bukti transaksi sampai neraca saldo setelah penutupan.
2. Menyusun daftar akun (chart of accounts) yang masuk akal untuk sebuah usaha kecil.
3. Menerapkan aturan debit dan kredit tanpa menghafal mati, dengan bertumpu pada persamaan akuntansi.
4. Menjurnal transaksi, memindahkannya ke buku besar, dan menyusun neraca saldo.
5. Membuat jurnal penyesuaian untuk biaya dibayar di muka, penyusutan, beban terutang, dan pendapatan diterima di muka.
6. Menutup akun pendapatan, beban, dan prive, lalu memastikan buku siap dipakai untuk bulan berikutnya.
7. Menemukan dan memperbaiki kesalahan pencatatan secara sistematis.

Ujian sederhananya begini: kalau kamu diberi tumpukan nota sebulan dan neraca awal, kamu bisa menghasilkan neraca akhir yang seimbang dan bisa ditelusuri balik ke setiap nota.

## Cara Belajar Bab Ini

Bab ini bab keterampilan, bukan bab bacaan. Membaca jurnal orang lain terasa mudah, menulisnya sendiri jauh lebih sulit. Siapkan spreadsheet atau kertas bergaris, lalu lakukan seperti ini:

1. Baca 2.1 sampai 2.4 untuk memahami aturan mainnya.
2. Di bagian 2.5, tutup jurnalnya, baca uraian transaksinya, tulis jurnalmu sendiri, baru cocokkan.
3. Di bagian 2.6 dan seterusnya, buat buku besarmu sendiri. Jangan hanya melihat.
4. Kerjakan soal, lalu tugas lapangan.

Perkiraan waktu: dua sampai tiga minggu dengan 8 sampai 10 jam per minggu. Kalau neraca saldomu tidak seimbang, itu bukan kegagalan. Itu latihan terbaik yang akan kamu dapat, dan bagian 2.11 memberi cara melacaknya.

## 2.1 Gambaran Besar Siklus Akuntansi

**Siklus akuntansi** (accounting cycle) adalah urutan langkah yang diulang setiap periode untuk mengubah kejadian menjadi laporan. Periodenya bisa bulanan, kuartalan, atau tahunan. Untuk usaha kecil yang ingin mengambil keputusan, bulanan adalah pilihan yang masuk akal.

```
1. Kumpulkan bukti transaksi
2. Analisis transaksi
3. Jurnal
4. Posting ke buku besar
5. Neraca saldo (sebelum penyesuaian)
6. Jurnal penyesuaian, lalu posting
7. Neraca saldo setelah penyesuaian
8. Susun laporan keuangan
9. Jurnal penutup, lalu posting
10. Neraca saldo setelah penutupan
```

Sebagai lulusan sistem informasi, kamu bisa membacanya sebagai sebuah *pipeline* data. Bukti adalah data mentah. Jurnal adalah *log* kejadian yang diurutkan menurut waktu. Buku besar adalah data yang sama, dikelompokkan menurut akun. Neraca saldo adalah pengecekan konsistensi. Laporan adalah tampilan untuk pengguna. Bedanya dengan pipeline biasa: banyak langkahnya meminta **pertimbangan manusia**, terutama di analisis transaksi dan penyesuaian.

Aplikasi akuntansi mengotomatisasi langkah 4, 5, 7, dan sebagian 9. Yang tidak bisa diotomatisasi sepenuhnya adalah memutuskan akun apa yang dipakai, berapa nilainya, dan periode mana yang menanggungnya. Kalau keputusan itu salah, aplikasi akan memproses kesalahan dengan sangat rapi.

### Bukti transaksi

Setiap jurnal harus punya sumber. Contoh bukti di pabrik lilin:

| Kejadian | Bukti yang lazim |
|---|---|
| Beli bahan tempo | Faktur supplier, surat jalan, catatan penerimaan barang |
| Bayar supplier | Bukti transfer atau kuitansi yang ditandatangani |
| Penjualan | Nota penjualan bernomor, surat jalan |
| Terima pembayaran | Mutasi rekening, salinan kuitansi |
| Upah | Daftar upah dengan tanda terima |
| Produksi | Catatan produksi: tanggal, produk, bahan dipakai, hasil jadi |
| Prive | Catatan pengambilan yang diparaf pemilik |

Kalau sebuah usaha selama ini tidak punya bukti, jangan menunggu sempurna. Mulai dari buku nota bernomor dan foto setiap kuitansi. Nomor urut penting karena nomor yang hilang akan langsung terlihat.

## 2.2 Akun dan Daftar Akun

**Akun** (account) adalah wadah untuk mencatat perubahan satu pos, misalnya Kas, Utang usaha, atau Beban listrik. Setiap akun punya saldo, yaitu angka yang tersisa setelah semua penambahan dan pengurangan.

**Daftar akun** (chart of accounts) adalah daftar semua akun yang dipakai usaha, biasanya diberi kode. Kode memudahkan pencarian, pengurutan, dan pengelompokan. Polanya bebas, asal konsisten. Pola yang umum:

- 1 untuk aset
- 2 untuk liabilitas
- 3 untuk ekuitas
- 4 untuk pendapatan
- 5 untuk beban

Daftar akun Pelita Jaya:

| Kode | Nama akun | Kelompok | Saldo normal |
|---|---|---|---|
| 1-101 | Kas | Aset lancar | Debit |
| 1-102 | Piutang usaha | Aset lancar | Debit |
| 1-103 | Persediaan bahan baku | Aset lancar | Debit |
| 1-104 | Persediaan barang jadi | Aset lancar | Debit |
| 1-105 | Sewa dibayar di muka | Aset lancar | Debit |
| 1-201 | Peralatan | Aset tetap | Debit |
| 1-202 | Akumulasi penyusutan peralatan | Kontra aset | Kredit |
| 2-101 | Utang usaha | Liabilitas | Kredit |
| 2-102 | Utang listrik | Liabilitas | Kredit |
| 2-103 | Pendapatan diterima di muka | Liabilitas | Kredit |
| 2-201 | Utang bank | Liabilitas | Kredit |
| 3-101 | Modal Pak Hasan | Ekuitas | Kredit |
| 3-102 | Prive Pak Hasan | Kontra ekuitas | Debit |
| 3-103 | Ikhtisar laba rugi | Akun sementara penutup | Tergantung hasil |
| 4-101 | Penjualan | Pendapatan | Kredit |
| 5-101 | Harga pokok penjualan | Beban | Debit |
| 5-201 | Beban gaji administrasi dan penjualan | Beban | Debit |
| 5-202 | Beban sewa | Beban | Debit |
| 5-203 | Beban penyusutan | Beban | Debit |
| 5-204 | Beban listrik | Beban | Debit |
| 5-301 | Beban bunga | Beban | Debit |

Tiga istilah baru muncul di tabel itu:

- **Akun kontra** (contra account) adalah akun yang mengurangi akun pasangannya. Akumulasi penyusutan mengurangi Peralatan. Prive mengurangi Modal. Dipisahkan supaya angka aslinya tetap terlihat. Kamu bisa tahu peralatan dibeli seharga berapa **dan** sudah disusutkan berapa.
- **Akun riil** atau permanen (permanent accounts): aset, liabilitas, dan modal. Saldonya dibawa ke periode berikutnya.
- **Akun nominal** atau sementara (temporary accounts): pendapatan, beban, dan prive. Saldonya dinolkan di akhir periode lewat jurnal penutup.

### Seberapa rinci sebaiknya

Godaan pertama adalah membuat akun untuk segala hal. Godaan kedua adalah memasukkan semuanya ke "biaya lain-lain". Keduanya buruk. Uji sederhana untuk menentukan perlu tidaknya sebuah akun: **apakah angka ini akan memengaruhi keputusan?** Kalau kamu ingin memantau biaya gas untuk melelehkan parafin secara terpisah dari listrik, buat akun sendiri. Kalau pembelian lakban hanya terjadi dua kali setahun, masukkan ke perlengkapan.

Sisakan jarak di antara kode supaya akun baru bisa disisipkan. Setelah daftar akun dipakai, jangan sering mengubah arti sebuah akun, karena perbandingan antar bulan jadi rusak.

## 2.3 Debit dan Kredit

### Bentuk akun T

Cara paling sederhana menggambarkan akun adalah **akun T**: nama akun di atas, sisi kiri disebut **debit**, sisi kanan disebut **kredit**.

```
                 Kas
       Debit      |     Kredit
                  |
```

**Debit** hanya berarti sisi kiri. **Kredit** hanya berarti sisi kanan. Keduanya bukan "tambah" atau "kurang", bukan "baik" atau "buruk". Di percakapan sehari-hari, "dikredit" di rekening bank terdengar menyenangkan. Itu karena bank mencatat dari sudut pandangnya sendiri: uang simpananmu adalah utang bank kepadamu, sehingga kenaikannya dikredit. Di buku usahamu, uang yang sama adalah aset dan kenaikannya didebit.

### Aturan yang diturunkan dari persamaan

Ingat persamaan dari bab 1:

```
Aset = Liabilitas + Ekuitas
```

Aset ada di sisi kiri persamaan, jadi aset **bertambah di debit**. Liabilitas dan ekuitas ada di sisi kanan, jadi keduanya **bertambah di kredit**. Sisanya mengikuti:

- Pendapatan menaikkan ekuitas, jadi pendapatan bertambah di **kredit**.
- Beban menurunkan ekuitas, jadi beban bertambah di **debit**.
- Prive menurunkan ekuitas, jadi prive bertambah di **debit**.

Rangkumannya:

| Jenis akun | Bertambah di | Berkurang di | Saldo normal |
|---|---|---|---|
| Aset | Debit | Kredit | Debit |
| Liabilitas | Kredit | Debit | Kredit |
| Modal | Kredit | Debit | Kredit |
| Pendapatan | Kredit | Debit | Kredit |
| Beban | Debit | Kredit | Debit |
| Prive | Debit | Kredit | Debit |

**Saldo normal** (normal balance) adalah sisi tempat saldo akun biasanya berada, yaitu sisi penambahannya. Kalau Kas tiba-tiba bersaldo kredit, ada yang salah: entah ada penerimaan yang lupa dicatat, entah pengeluaran dicatat dua kali, entah rekening memang cerukan (overdraft).

Cara mengingat yang sering dipakai adalah singkatan **DEA-LER**: **D**ividends (atau prive), **E**xpenses, **A**ssets bertambah di debit. **L**iabilities, **E**quity, **R**evenue bertambah di kredit.

### Aturan pembukuan berpasangan

Setiap transaksi dicatat dengan minimal satu debit dan minimal satu kredit, dan **total debit harus sama dengan total kredit**. Inilah **double-entry bookkeeping**. Cara ini sudah dipakai pedagang Italia sejak abad pertengahan, dan uraian tercetaknya yang terkenal ditulis Luca Pacioli pada 1494.

Manfaatnya dua. Pertama, setiap angka punya asal dan tujuan: kalau kas bertambah, tercatat juga dari mana. Kedua, ada pengecekan otomatis: kalau total debit dan kredit tidak sama, pasti ada kesalahan.

## 2.4 Jurnal

**Jurnal** (journal) adalah catatan kronologis setiap transaksi dalam bentuk debit dan kredit. Jurnal umum memuat tanggal, akun yang didebit, akun yang dikredit, jumlah, dan keterangan singkat.

Di bab ini jurnal ditulis seperti ini, dengan **Dr** untuk debit dan **Kr** untuk kredit:

```
2 Jan
Dr Persediaan bahan baku              30.000.000
    Kr Utang usaha                              30.000.000
(Beli bahan secara tempo)
```

Kebiasaannya: akun yang didebit ditulis dulu, akun yang dikredit menjorok ke dalam.

### Empat pertanyaan sebelum menjurnal

Untuk setiap transaksi, jawab berurutan:

1. **Akun apa saja** yang terpengaruh?
2. **Jenis** masing-masing akun apa (aset, liabilitas, modal, pendapatan, beban, prive)?
3. Masing-masing **naik atau turun**?
4. Berdasarkan tabel aturan, itu berarti **debit atau kredit**?

Contoh untuk pembelian bahan tempo: akunnya Persediaan bahan baku dan Utang usaha. Jenisnya aset dan liabilitas. Keduanya naik. Aset naik berarti debit, liabilitas naik berarti kredit. Selesai.

Kalau kamu bingung, mulai dari akun Kas. Uang masuk berarti Kas didebit. Uang keluar berarti Kas dikredit. Lalu tanyakan: uang ini masuk **karena apa**, atau keluar **untuk apa**? Jawabannya adalah akun pasangannya.

## 2.5 Menjurnal Seluruh Transaksi Januari

### Saldo awal

Posisi 1 Januari 2027 dari bab 1 menjadi saldo awal buku besar:

| Akun | Debit (Rp) | Kredit (Rp) |
|---|---|---|
| Kas | 40.000.000 | |
| Piutang usaha | 15.000.000 | |
| Persediaan bahan baku | 25.000.000 | |
| Persediaan barang jadi | 20.000.000 | |
| Peralatan | 60.000.000 | |
| Akumulasi penyusutan peralatan | | 12.000.000 |
| Utang usaha | | 18.000.000 |
| Utang bank | | 30.000.000 |
| Modal Pak Hasan | | 100.000.000 |
| **Total** | **160.000.000** | **160.000.000** |

Total ini Rp 160.000.000, bukan Rp 148.000.000 seperti total aset di neraca. Sebabnya, di neraca akumulasi penyusutan mengurangi aset, sedangkan di daftar saldo ia berdiri di sisi kredit. Selisihnya tepat Rp 12.000.000.

### Cara membaca tanggal

Bab 1 memberi nomor transaksi T1 sampai T13. Tanggal di bawah ini tambahan untuk latihan (**ilustrasi**), kecuali pembelian cetakan yang memang tanggal 31 Januari.

Dari tiga belas peristiwa itu, ada yang dicatat saat terjadi (**transaksi harian**) dan ada yang baru dicatat di akhir bulan (**penyesuaian**):

- Dijurnal saat terjadi: T1 sampai T7, pembayaran sewa pada T8, T11, T12, dan T13.
- Dijurnal sebagai penyesuaian di bagian 2.8: pembebanan sewa (bagian kedua T8), T9 penyusutan, dan T10 listrik.

### T1: beli bahan baku tempo Rp 30.000.000

Aset (bahan) naik, liabilitas (utang usaha) naik.

```
T1, 3 Jan
Dr Persediaan bahan baku              30.000.000
    Kr Utang usaha                              30.000.000
```

Perhatikan bahwa tidak ada beban. Kita memakai pencatatan persediaan **perpetual**: akun persediaan diperbarui setiap ada barang masuk dan keluar. Cara lain, **periodik**, mencatat pembelian ke akun Pembelian lalu menghitung HPP di akhir periode setelah stok dihitung fisik. Keduanya akan dibahas lebih dalam di bab persediaan.

### T2: bayar utang usaha Rp 22.000.000

Liabilitas turun (debit), kas turun (kredit).

```
T2, 5 Jan
Dr Utang usaha                        22.000.000
    Kr Kas                                      22.000.000
```

### T3: produksi

Bahan baku terpakai Rp 32.000.000 dan upah produksi Rp 9.000.000 dibayar tunai. Keduanya berubah menjadi lilin jadi senilai Rp 41.000.000. Satu jurnal dengan satu debit dan dua kredit disebut **jurnal majemuk** (compound entry).

```
T3, 8 Jan
Dr Persediaan barang jadi             41.000.000
    Kr Persediaan bahan baku                    32.000.000
    Kr Kas                                       9.000.000
```

Di pabrik sungguhan, ada tahap **barang dalam proses** (work in process): parafin sudah dilelehkan tetapi lilinnya belum selesai. Kita menyederhanakannya karena semua produksi selesai pada bulan itu. Perhitungan biaya produksi yang lebih rinci, termasuk penyusutan alat dan listrik produksi, adalah urusan C02.

### T4: penjualan

Penjualan selalu dijurnal dua kali dalam pencatatan perpetual. Jurnal pertama mencatat nilai jualnya:

```
T4a, 12 Jan
Dr Kas                                45.000.000
Dr Piutang usaha                      30.000.000
    Kr Penjualan                                75.000.000
```

Jurnal kedua memindahkan biaya barang yang keluar gudang:

```
T4b, 12 Jan
Dr Harga pokok penjualan              43.000.000
    Kr Persediaan barang jadi                   43.000.000
```

Dalam praktik, penjualan sebulan terjadi dalam banyak nota. Kita merekapnya menjadi satu jurnal. Rekap seperti ini boleh, asalkan rinciannya tersimpan dan bisa ditelusuri.

Kesalahan yang sangat sering terjadi adalah lupa jurnal T4b. Akibatnya persediaan di buku terlalu besar dan laba terlalu tinggi sebesar Rp 43.000.000, padahal neraca tetap seimbang.

### T5: terima pelunasan piutang Rp 25.000.000

```
T5, 15 Jan
Dr Kas                                25.000.000
    Kr Piutang usaha                            25.000.000
```

Tidak ada akun Penjualan di sini. Penjualannya sudah dicatat saat barang diserahkan.

### T6: terima uang muka Rp 5.000.000

```
T6, 18 Jan
Dr Kas                                 5.000.000
    Kr Pendapatan diterima di muka               5.000.000
```

Nama akunnya mengandung kata "pendapatan", tetapi ini **liabilitas**. Saat barang dikirim di Februari, barulah saldonya dipindahkan ke Penjualan.

### T7: bayar gaji administrasi dan penjualan Rp 4.000.000

```
T7, 25 Jan
Dr Beban gaji adm dan penjualan        4.000.000
    Kr Kas                                       4.000.000
```

Bandingkan dengan upah produksi di T3. Upah produksi masuk ke persediaan karena menempel pada barang. Gaji administrasi dan penjualan langsung menjadi beban periode berjalan.

### T8: bayar sewa satu tahun Rp 12.000.000

Saat membayar, yang diperoleh adalah hak menempati selama dua belas bulan. Itu aset.

```
T8, 26 Jan
Dr Sewa dibayar di muka               12.000.000
    Kr Kas                                      12.000.000
```

Pembebanan bulan Januari sebesar Rp 1.000.000 dicatat di penyesuaian. Ada juga cara lain, yaitu mencatat seluruhnya sebagai beban lalu di akhir bulan memindahkan bagian yang belum terpakai ke aset. Hasil akhirnya sama. Pilih satu cara dan konsisten.

### T11: cicilan bank

```
T11, 28 Jan
Dr Utang bank                          2.000.000
Dr Beban bunga                           300.000
    Kr Kas                                       2.300.000
```

Satu pembayaran, dua sifat. Pokok mengurangi utang, bunga menjadi beban. Kalau kamu hanya punya mutasi rekening "keluar 2.300.000", kamu tidak bisa memisahkannya. Minta jadwal angsuran dari bank.

### T12: beli cetakan tunai Rp 6.000.000

```
T12, 31 Jan
Dr Peralatan                           6.000.000
    Kr Kas                                       6.000.000
```

### T13: prive Rp 7.000.000

```
T13, 31 Jan
Dr Prive Pak Hasan                     7.000.000
    Kr Kas                                       7.000.000
```

Kita memakai akun Prive, bukan langsung mendebit Modal, supaya total pengambilan keluarga bisa dipantau. Di usaha keluarga, angka ini layak dilihat setiap bulan.

### Cek cepat jurnal

Sebelum posting, jumlahkan semua debit dan kredit transaksi harian di atas:

| Jurnal | Jumlah debit (Rp) | Jumlah kredit (Rp) |
|---|---|---|
| T1 | 30.000.000 | 30.000.000 |
| T2 | 22.000.000 | 22.000.000 |
| T3 | 41.000.000 | 41.000.000 |
| T4a | 75.000.000 | 75.000.000 |
| T4b | 43.000.000 | 43.000.000 |
| T5 | 25.000.000 | 25.000.000 |
| T6 | 5.000.000 | 5.000.000 |
| T7 | 4.000.000 | 4.000.000 |
| T8 | 12.000.000 | 12.000.000 |
| T11 | 2.300.000 | 2.300.000 |
| T12 | 6.000.000 | 6.000.000 |
| T13 | 7.000.000 | 7.000.000 |
| **Total** | **272.300.000** | **272.300.000** |

## 2.6 Buku Besar

**Buku besar** (general ledger) adalah kumpulan semua akun beserta mutasi dan saldonya. **Posting** adalah memindahkan setiap baris jurnal ke akun yang bersangkutan. Jurnal menjawab "apa yang terjadi pada tanggal ini?". Buku besar menjawab "apa saja yang terjadi pada akun ini?".

Saat posting, tulis nomor referensi (T1, T2, dan seterusnya). Referensi membuat kamu bisa berjalan dua arah: dari saldo ke jurnal, dari jurnal ke bukti.

Format buku besar yang lengkap biasanya punya kolom saldo berjalan. Contoh untuk Kas:

| Tanggal | Ref | Debit (Rp) | Kredit (Rp) | Saldo (Rp) |
|---|---|---|---|---|
| 1 Jan | Saldo awal | | | 40.000.000 |
| 5 Jan | T2 | | 22.000.000 | 18.000.000 |
| 8 Jan | T3 | | 9.000.000 | 9.000.000 |
| 12 Jan | T4a | 45.000.000 | | 54.000.000 |
| 15 Jan | T5 | 25.000.000 | | 79.000.000 |
| 18 Jan | T6 | 5.000.000 | | 84.000.000 |
| 25 Jan | T7 | | 4.000.000 | 80.000.000 |
| 26 Jan | T8 | | 12.000.000 | 68.000.000 |
| 28 Jan | T11 | | 2.300.000 | 65.700.000 |
| 31 Jan | T12 | | 6.000.000 | 59.700.000 |
| 31 Jan | T13 | | 7.000.000 | 52.700.000 |

Saldo akhir kas Rp 52.700.000, sama dengan laporan di bab 1. Perhatikan juga titik terendahnya: Rp 9.000.000 pada 8 Januari, sebelum penjualan masuk. Kalau penjualan terlambat seminggu, gaji dan sewa tidak bisa dibayar. Saldo akhir bulan tidak memperlihatkan hal itu, buku besar memperlihatkannya.

Akun lain ditampilkan dalam bentuk ringkas. Huruf di depan angka adalah referensi jurnal.

```
Piutang usaha
  Debit                          Kredit
  Saldo awal   15.000.000        T5    25.000.000
  T4a          30.000.000
  Saldo debit  20.000.000

Persediaan bahan baku
  Debit                          Kredit
  Saldo awal   25.000.000        T3    32.000.000
  T1           30.000.000
  Saldo debit  23.000.000

Persediaan barang jadi
  Debit                          Kredit
  Saldo awal   20.000.000        T4b   43.000.000
  T3           41.000.000
  Saldo debit  18.000.000

Sewa dibayar di muka
  Debit                          Kredit
  T8           12.000.000
  Saldo debit  12.000.000

Peralatan
  Debit                          Kredit
  Saldo awal   60.000.000
  T12           6.000.000
  Saldo debit  66.000.000

Akumulasi penyusutan peralatan
  Debit                          Kredit
                                 Saldo awal   12.000.000

Utang usaha
  Debit                          Kredit
  T2           22.000.000        Saldo awal   18.000.000
                                 T1           30.000.000
                                 Saldo kredit 26.000.000

Pendapatan diterima di muka
  Debit                          Kredit
                                 T6            5.000.000

Utang bank
  Debit                          Kredit
  T11           2.000.000        Saldo awal   30.000.000
                                 Saldo kredit 28.000.000

Modal Pak Hasan
  Debit                          Kredit
                                 Saldo awal  100.000.000

Prive Pak Hasan
  Debit                          Kredit
  T13           7.000.000

Penjualan
  Debit                          Kredit
                                 T4a          75.000.000

Harga pokok penjualan
  Debit                          Kredit
  T4b          43.000.000

Beban gaji adm dan penjualan
  Debit                          Kredit
  T7            4.000.000

Beban bunga
  Debit                          Kredit
  T11             300.000
```

### Buku pembantu

Akun Piutang usaha hanya memberi tahu bahwa pelanggan berutang Rp 20.000.000. Ia tidak memberi tahu **siapa**. Karena itu usaha biasanya punya **buku pembantu** (subsidiary ledger) untuk piutang, utang, dan persediaan: satu catatan per pelanggan, per supplier, atau per jenis barang. Jumlah seluruh saldo buku pembantu harus sama dengan saldo akun induknya di buku besar. Akun induk itu disebut **akun kontrol** (control account).

Contoh buku pembantu piutang (nama pelanggan fiktif, angka ilustrasi):

| Pelanggan | Saldo (Rp) | Jatuh tempo |
|---|---|---|
| Toko Melati | 11.000.000 | 11 Februari |
| Toko Sinar | 6.000.000 | 11 Februari |
| Grosir Jaya | 3.000.000 | Sudah lewat tempo |
| **Total, harus sama dengan akun kontrol** | **20.000.000** | |

Untuk usaha keluarga, buku pembantu piutang dan utang sering kali merupakan catatan yang **paling cepat terasa manfaatnya**, karena langsung menjawab siapa yang harus ditagih dan siapa yang harus dibayar.

## 2.7 Neraca Saldo

**Neraca saldo** (trial balance) adalah daftar semua akun beserta saldonya pada satu tanggal, dipisah kolom debit dan kredit. Tujuannya memeriksa bahwa total debit sama dengan total kredit, dan menjadi bahan penyesuaian.

**Pabrik Lilin Pelita Jaya**, Neraca Saldo sebelum penyesuaian, 31 Januari 2027

| Akun | Debit (Rp) | Kredit (Rp) |
|---|---|---|
| Kas | 52.700.000 | |
| Piutang usaha | 20.000.000 | |
| Persediaan bahan baku | 23.000.000 | |
| Persediaan barang jadi | 18.000.000 | |
| Sewa dibayar di muka | 12.000.000 | |
| Peralatan | 66.000.000 | |
| Akumulasi penyusutan peralatan | | 12.000.000 |
| Utang usaha | | 26.000.000 |
| Pendapatan diterima di muka | | 5.000.000 |
| Utang bank | | 28.000.000 |
| Modal Pak Hasan | | 100.000.000 |
| Prive Pak Hasan | 7.000.000 | |
| Penjualan | | 75.000.000 |
| Harga pokok penjualan | 43.000.000 | |
| Beban gaji adm dan penjualan | 4.000.000 | |
| Beban bunga | 300.000 | |
| **Total** | **246.000.000** | **246.000.000** |

Perhatikan bahwa Modal masih Rp 100.000.000. Laba bulan ini belum masuk ke sana. Ia masih tersebar di akun pendapatan dan beban, menunggu jurnal penutup.

### Yang bisa dan tidak bisa dideteksi

Neraca saldo yang seimbang hanya membuktikan bahwa jumlah debit sama dengan jumlah kredit. Ia **tidak** mendeteksi:

- Transaksi yang tidak dicatat sama sekali.
- Transaksi yang dicatat dua kali.
- Akun yang salah dipilih, misalnya cetakan didebit ke beban.
- Jumlah yang salah tetapi sama di kedua sisi.
- Debit dan kredit yang tertukar penuh.

Untuk menangkap kesalahan jenis ini, kamu butuh pemeriksaan terhadap dunia nyata: hitung kas fisik, cocokkan rekening bank, hitung stok, konfirmasi piutang kepada pelanggan, dan bandingkan dengan tagihan supplier.

## 2.8 Jurnal Penyesuaian

### Mengapa perlu

Di akhir periode, sebagian akun belum mencerminkan keadaan sebenarnya. Sewa dibayar di muka masih tercatat Rp 12.000.000 padahal satu bulan sudah terpakai. Peralatan sudah aus tetapi belum dicatat. Listrik sudah dipakai tetapi tagihannya belum dibayar. **Jurnal penyesuaian** (adjusting entries) membereskan hal-hal ini supaya pendapatan dan beban masuk ke periode yang tepat.

Penyesuaian biasanya tidak dipicu oleh bukti dari luar. Tidak ada nota bertuliskan "satu bulan sewa sudah terpakai". Kamu yang harus ingat. Karena itu, buat **daftar periksa tutup bulan**.

### Empat jenis utama

| Jenis | Keadaannya | Pola jurnal |
|---|---|---|
| Biaya dibayar di muka | Uang sudah keluar, manfaat terpakai sebagian | Dr Beban, Kr Aset |
| Pendapatan diterima di muka | Uang sudah masuk, janji dipenuhi sebagian | Dr Liabilitas, Kr Pendapatan |
| Beban terutang (accrual) | Manfaat sudah dipakai, belum dibayar | Dr Beban, Kr Liabilitas |
| Pendapatan yang masih harus diterima | Sudah dikerjakan, belum ditagih | Dr Aset, Kr Pendapatan |

Penyusutan termasuk keluarga yang pertama: harga aset dibayar di muka, lalu dibebankan sedikit demi sedikit, hanya saja pengurangnya dicatat di akun kontra.

Dua kelompok pertama sering disebut **deferral** (penangguhan: uang bergerak dulu, pengakuan belakangan). Dua kelompok terakhir disebut **accrual** (pengakuan dulu, uang belakangan). Penyesuaian hampir tidak pernah menyentuh akun Kas.

### Penyesuaian 1: sewa

```
P1, 31 Jan
Dr Beban sewa                          1.000.000
    Kr Sewa dibayar di muka                      1.000.000
(Satu dari dua belas bulan sewa sudah terpakai)
```

Saldo sewa dibayar di muka menjadi Rp 11.000.000.

### Penyesuaian 2: penyusutan

```
P2, 31 Jan
Dr Beban penyusutan                    1.000.000
    Kr Akumulasi penyusutan peralatan            1.000.000
(Rp 60.000.000 dibagi 60 bulan)
```

Saldo akumulasi penyusutan menjadi Rp 13.000.000. Cetakan baru Rp 6.000.000 belum disusutkan karena baru dibeli tanggal 31.

### Penyesuaian 3: listrik terutang

```
P3, 31 Jan
Dr Beban listrik                       2.500.000
    Kr Utang listrik                             2.500.000
(Tagihan Januari, dibayar Februari)
```

Di Februari, saat tagihan dibayar, jurnalnya adalah Dr Utang listrik, Kr Kas. **Bukan** Dr Beban listrik lagi. Kalau didebit ke beban, listrik Januari terhitung dua kali.

### Penyesuaian yang tidak ada bulan ini

Daftar periksa tetap harus menanyakannya, walaupun jawabannya nol:

- Uang muka Rp 5.000.000: barang belum dikirim, jadi tidak ada penyesuaian. Ini data Pelita Jaya.
- Bunga bank: sudah dibayar pada 28 Januari, dan dalam contoh ini dianggap tidak ada bunga yang belum tercatat. Dalam kenyataan, periksa apakah bunga dari tanggal bayar sampai akhir bulan perlu diakui.
- Upah: dianggap sudah dibayar penuh.
- Piutang yang diragukan tertagih: dibahas di bab piutang. Grosir Jaya yang lewat tempo tetap layak ditindaklanjuti.
- Stok rusak atau hilang: hitung fisik. Di contoh ini dianggap cocok.

Contoh **ilustrasi terpisah** untuk dua jenis yang tidak muncul di Januari. Sebuah studio software fiktif menerima Rp 24.000.000 di muka untuk pemeliharaan 12 bulan, lalu di akhir bulan pertama mengakui satu bulan:

```
Ilustrasi terpisah
Dr Pendapatan diterima di muka         2.000.000
    Kr Pendapatan jasa                           2.000.000
```

Studio yang sama sudah menyelesaikan pekerjaan tambahan senilai Rp 3.500.000 tetapi belum mengirim tagihan:

```
Ilustrasi terpisah
Dr Piutang usaha                       3.500.000
    Kr Pendapatan jasa                           3.500.000
```

## 2.9 Neraca Saldo Setelah Penyesuaian dan Penyusunan Laporan

Setelah P1 sampai P3 diposting:

**Pabrik Lilin Pelita Jaya**, Neraca Saldo setelah penyesuaian, 31 Januari 2027

| Akun | Debit (Rp) | Kredit (Rp) |
|---|---|---|
| Kas | 52.700.000 | |
| Piutang usaha | 20.000.000 | |
| Persediaan bahan baku | 23.000.000 | |
| Persediaan barang jadi | 18.000.000 | |
| Sewa dibayar di muka | 11.000.000 | |
| Peralatan | 66.000.000 | |
| Akumulasi penyusutan peralatan | | 13.000.000 |
| Utang usaha | | 26.000.000 |
| Utang listrik | | 2.500.000 |
| Pendapatan diterima di muka | | 5.000.000 |
| Utang bank | | 28.000.000 |
| Modal Pak Hasan | | 100.000.000 |
| Prive Pak Hasan | 7.000.000 | |
| Penjualan | | 75.000.000 |
| Harga pokok penjualan | 43.000.000 | |
| Beban gaji adm dan penjualan | 4.000.000 | |
| Beban sewa | 1.000.000 | |
| Beban penyusutan | 1.000.000 | |
| Beban listrik | 2.500.000 | |
| Beban bunga | 300.000 | |
| **Total** | **249.500.000** | **249.500.000** |

Sekarang laporan tinggal disalin. Urutannya penting karena saling memberi masukan.

**Langkah 1: laporan laba rugi** dari akun pendapatan dan beban.

| Pos | Jumlah (Rp) |
|---|---|
| Penjualan | 75.000.000 |
| Harga pokok penjualan | (43.000.000) |
| **Laba kotor** | **32.000.000** |
| Beban gaji administrasi dan penjualan | (4.000.000) |
| Beban sewa | (1.000.000) |
| Beban penyusutan | (1.000.000) |
| Beban listrik | (2.500.000) |
| **Laba usaha** | **23.500.000** |
| Beban bunga | (300.000) |
| **Laba bersih** | **23.200.000** |

**Langkah 2: perubahan modal.**

```
Modal 1 Januari           100.000.000
Laba bersih               + 23.200.000
Prive                     -  7.000.000
Modal 31 Januari          116.200.000
```

**Langkah 3: neraca** dari akun aset, liabilitas, dan modal akhir.

| Aset | Rp | Liabilitas dan ekuitas | Rp |
|---|---|---|---|
| Kas | 52.700.000 | Utang usaha | 26.000.000 |
| Piutang usaha | 20.000.000 | Utang listrik | 2.500.000 |
| Persediaan bahan baku | 23.000.000 | Pendapatan diterima di muka | 5.000.000 |
| Persediaan barang jadi | 18.000.000 | Utang bank | 28.000.000 |
| Sewa dibayar di muka | 11.000.000 | Total liabilitas | 61.500.000 |
| Peralatan | 66.000.000 | Modal Pak Hasan | 116.200.000 |
| Akumulasi penyusutan | (13.000.000) | | |
| **Total aset** | **177.700.000** | **Total liabilitas dan ekuitas** | **177.700.000** |

**Langkah 4: laporan arus kas** dari mutasi akun Kas. Setiap baris buku besar Kas diberi label operasi, investasi, atau pendanaan.

| Ref | Uraian | Aktivitas | Jumlah (Rp) |
|---|---|---|---|
| T4a, T5, T6 | Penerimaan dari pelanggan | Operasi | 75.000.000 |
| T2 | Bayar supplier | Operasi | (22.000.000) |
| T3 | Upah produksi | Operasi | (9.000.000) |
| T7 | Gaji | Operasi | (4.000.000) |
| T8 | Sewa | Operasi | (12.000.000) |
| T11 | Bunga | Operasi | (300.000) |
| T12 | Cetakan | Investasi | (6.000.000) |
| T11 | Pokok utang bank | Pendanaan | (2.000.000) |
| T13 | Prive | Pendanaan | (7.000.000) |
| | **Kenaikan kas bersih** | | **12.700.000** |

Keempat laporan itu **sama persis** dengan yang ada di bab 1. Bedanya, sekarang setiap angka punya jejak: angka di laporan berasal dari saldo buku besar, saldo berasal dari jurnal, dan jurnal berasal dari bukti. Itulah **jejak audit** (audit trail).

### Neraca lajur

Sebelum ada aplikasi, akuntan memakai **neraca lajur** (worksheet): satu lembar lebar berisi kolom neraca saldo, penyesuaian, neraca saldo disesuaikan, laba rugi, dan neraca. Neraca lajur bukan bagian resmi dari laporan, tetapi di spreadsheet ia masih sangat berguna sebagai alat tutup bulan, karena seluruh alurnya terlihat dalam satu layar.

## 2.10 Jurnal Penutup

### Tujuan

Akun pendapatan, beban, dan prive mengukur **satu periode**. Kalau saldonya tidak dinolkan, penjualan Februari akan menumpuk di atas penjualan Januari. **Jurnal penutup** (closing entries) menolkan akun sementara dan memindahkan hasilnya ke Modal.

Kita memakai akun perantara **Ikhtisar laba rugi** (income summary). Ada empat langkah.

### Langkah 1: tutup pendapatan

Pendapatan bersaldo kredit, jadi didebit supaya nol.

```
C1, 31 Jan
Dr Penjualan                          75.000.000
    Kr Ikhtisar laba rugi                       75.000.000
```

### Langkah 2: tutup beban

Beban bersaldo debit, jadi dikredit.

```
C2, 31 Jan
Dr Ikhtisar laba rugi                 51.800.000
    Kr Harga pokok penjualan                    43.000.000
    Kr Beban gaji adm dan penjualan              4.000.000
    Kr Beban sewa                                1.000.000
    Kr Beban penyusutan                          1.000.000
    Kr Beban listrik                             2.500.000
    Kr Beban bunga                                 300.000
```

Sekarang Ikhtisar laba rugi bersaldo kredit Rp 75.000.000 dikurangi Rp 51.800.000, yaitu Rp 23.200.000. Itu laba bersih. Kalau angka ini tidak sama dengan laporan laba rugi, ada akun yang terlewat.

### Langkah 3: pindahkan laba ke modal

```
C3, 31 Jan
Dr Ikhtisar laba rugi                 23.200.000
    Kr Modal Pak Hasan                          23.200.000
```

Kalau usaha rugi, arahnya terbalik: Modal didebit dan Ikhtisar laba rugi dikredit.

### Langkah 4: tutup prive

Prive **tidak** lewat Ikhtisar laba rugi, karena bukan beban.

```
C4, 31 Jan
Dr Modal Pak Hasan                     7.000.000
    Kr Prive Pak Hasan                           7.000.000
```

Akun Modal setelah penutupan:

```
Modal Pak Hasan
  Debit                          Kredit
  C4            7.000.000        Saldo awal  100.000.000
                                 C3           23.200.000
                                 Saldo kredit 116.200.000
```

### Neraca saldo setelah penutupan

| Akun | Debit (Rp) | Kredit (Rp) |
|---|---|---|
| Kas | 52.700.000 | |
| Piutang usaha | 20.000.000 | |
| Persediaan bahan baku | 23.000.000 | |
| Persediaan barang jadi | 18.000.000 | |
| Sewa dibayar di muka | 11.000.000 | |
| Peralatan | 66.000.000 | |
| Akumulasi penyusutan peralatan | | 13.000.000 |
| Utang usaha | | 26.000.000 |
| Utang listrik | | 2.500.000 |
| Pendapatan diterima di muka | | 5.000.000 |
| Utang bank | | 28.000.000 |
| Modal Pak Hasan | | 116.200.000 |
| **Total** | **190.700.000** | **190.700.000** |

Yang tersisa hanya akun riil. Daftar ini menjadi saldo awal Februari.

Aplikasi akuntansi sering tidak menampilkan jurnal penutup, karena saldo laba dihitung otomatis menurut rentang tanggal. Konsepnya tetap sama. Yang penting dalam aplikasi adalah **mengunci periode** setelah tutup buku, supaya angka Januari yang sudah dilaporkan tidak berubah diam-diam.

### Jurnal pembalik

Sebagian usaha membuat **jurnal pembalik** (reversing entry) di awal periode berikutnya untuk penyesuaian akrual, supaya pembayaran rutin bisa dicatat langsung ke beban tanpa terhitung dua kali. Ini opsional. Untuk tahap belajar, tidak perlu dipakai.

## 2.11 Menemukan dan Memperbaiki Kesalahan

### Kalau neraca saldo tidak seimbang

Hitung selisihnya, lalu ikuti urutan ini:

1. **Jumlahkan ulang** kedua kolom.
2. **Cari angka sebesar selisih.** Mungkin ada satu baris jurnal yang tidak terposting.
3. **Bagi selisih dengan 2**, cari angka sebesar itu. Mungkin ada debit yang terposting sebagai kredit. Contoh: selisih Rp 10.000.000 dapat berasal dari angka Rp 5.000.000 yang salah sisi.
4. **Bagi selisih dengan 9.** Kalau habis dibagi, kemungkinan ada **angka tertukar** (transposition), misalnya 5.400.000 ditulis 4.500.000, atau **angka bergeser** (slide), misalnya 250.000 ditulis 2.500.000.
5. **Cocokkan saldo awal** dengan neraca saldo penutupan periode sebelumnya.
6. **Telusuri posting** satu per satu, beri tanda centang pada setiap baris yang sudah cocok.

### Memperbaiki kesalahan

Jangan menghapus atau menimpa. Buat **jurnal koreksi** (correcting entry), sehingga kesalahan dan perbaikannya sama-sama terlihat.

Contoh (**ilustrasi terpisah**): pembelian cetakan Rp 6.000.000 terlanjur dicatat sebagai beban listrik.

```
Yang tercatat (salah)
Dr Beban listrik                       6.000.000
    Kr Kas                                       6.000.000

Koreksi
Dr Peralatan                           6.000.000
    Kr Beban listrik                             6.000.000
```

Kas tidak disentuh, karena pencatatan kasnya sudah benar. Jurnal koreksi hanya membetulkan bagian yang salah.

Jejak perbaikan yang terbuka melindungi semua orang. Di usaha keluarga, angka yang bisa diubah tanpa jejak adalah sumber curiga, bahkan ketika tidak ada yang berniat buruk.

## 2.12 Studi Kasus

### Kasus 1: WorldCom dan debit yang salah tempat

Ini kasus nyata, diringkas. WorldCom, perusahaan telekomunikasi Amerika Serikat, pada 2002 mengungkap bahwa biaya sewa jaringan yang seharusnya menjadi beban periode berjalan telah dicatat sebagai aset. Pengumuman awalnya menyebut sekitar US$3,8 miliar, dan penyelidikan lanjutan menemukan penyimpangan yang jauh lebih besar. Perusahaan mengajukan kebangkrutan pada tahun yang sama. Tim audit internal yang dipimpin Cynthia Cooper berperan penting membongkarnya.

Secara mekanis, masalahnya sangat sederhana: debit yang seharusnya masuk akun beban dimasukkan ke akun aset. Akibatnya beban terlihat kecil, laba terlihat besar, dan aset terlihat besar. Debit tetap sama dengan kredit, jadi neraca saldo tetap seimbang.

Pertanyaan diskusi:

- Mengapa neraca saldo tidak bisa mendeteksi hal ini?
- Mengapa arus kas operasi ikut terlihat lebih baik ketika pengeluaran rutin dipindahkan ke aktivitas investasi?
- Siapa di usahamu yang berwenang memutuskan bahwa sebuah pengeluaran adalah aset atau beban, dan siapa yang memeriksanya?

Pelajarannya: pilihan akun adalah keputusan yang punya dampak besar, dan pemeriksa independen di dalam usaha punya nilai nyata.

### Kasus 2: tutup buku di studio software (fiktif, angka ilustrasi)

Studio Kanvas, usaha fiktif berisi tiga orang, menagih klien saat proyek selesai. Pemiliknya menyimpulkan kinerja dari saldo rekening. Pada bulan Mei saldo naik tajam karena tiga pelunasan masuk, dan ia memutuskan merekrut satu orang. Pada bulan Juli saldo menipis.

Setelah tutup buku bulanan diterapkan, terlihat bahwa:

- Penerimaan Mei sebagian besar berasal dari pekerjaan bulan Februari dan Maret.
- Uang muka proyek baru dianggap pendapatan, padahal pekerjaannya belum dimulai.
- Langganan server tahunan dibayar sekaligus dan membuat satu bulan tampak sangat boros.
- Beberapa pekerjaan selesai tetapi belum ditagih, sehingga tidak tercatat di mana pun.

Pertanyaan diskusi:

- Penyesuaian jenis apa yang diperlukan untuk masing-masing temuan?
- Laporan apa yang seharusnya dilihat sebelum keputusan merekrut?
- Kalau kamu pemiliknya, siapa yang kamu beri tugas tutup buku, dan apa yang tetap kamu periksa sendiri?

## 2.13 Membangun Ritme Tutup Buku

### Daftar periksa tutup bulan

Salin dan sesuaikan daftar ini. Beri kolom penanggung jawab dan tanggal selesai.

| Langkah | Yang dilakukan |
|---|---|
| 1 | Pastikan semua nota bulan ini sudah dijurnal, cek nomor yang hilang |
| 2 | Hitung kas fisik dan cocokkan rekening bank |
| 3 | Cocokkan buku pembantu piutang dan utang dengan akun kontrol |
| 4 | Hitung stok bahan dan barang jadi, catat selisih |
| 5 | Jurnal biaya dibayar di muka yang sudah terpakai |
| 6 | Jurnal penyusutan |
| 7 | Jurnal beban yang belum dibayar: listrik, air, upah, bunga |
| 8 | Periksa uang muka pelanggan yang sudah dipenuhi |
| 9 | Cetak neraca saldo, periksa saldo yang tidak normal |
| 10 | Susun laporan, tulis tiga catatan tentang perubahan penting |
| 11 | Jurnal penutup atau kunci periode |

Tetapkan tenggat, misalnya laporan selesai paling lambat tanggal 10 bulan berikutnya. Di bulan pertama mungkin selesai tanggal 25. Itu wajar. Yang penting setiap bulan ada kemajuan.

### Kalau didelegasikan

Serahkan langkah 1 sampai 8 kepada orang yang teliti, dengan contoh jurnal untuk transaksi yang berulang. Simpan untuk dirimu: persetujuan jurnal yang tidak rutin, pemeriksaan hitungan kas dan stok secara mendadak sesekali, serta pembacaan laporan. Jurnal manual bernilai besar tanpa penjelasan adalah tanda yang layak kamu tanyakan.

### Kalau diotomatisasi

Sebelum memilih aplikasi atau membuat sendiri, pastikan ada: daftar akun yang disepakati, aturan jurnal untuk transaksi berulang, jejak perubahan, dan penguncian periode. Secara desain sistem, jurnal sebaiknya bersifat *append-only*: koreksi ditambahkan, bukan menimpa. Saldo adalah hasil turunan dari jurnal, bukan angka yang bisa diketik langsung.

## 2.14 Kesalahan Umum

**1. Menganggap debit berarti tambah.** Debit hanya sisi kiri. Artinya tergantung jenis akun.

**2. Menghafal jurnal tanpa memahami.** Begitu bertemu transaksi baru, hafalan gagal. Pakai empat pertanyaan di 2.4.

**3. Lupa jurnal HPP.** Penjualan tercatat, persediaan tidak berkurang, laba terlalu tinggi.

**4. Mendebit beban saat melunasi utang akrual.** Beban terhitung dua kali.

**5. Mencatat uang muka sebagai penjualan.** Liabilitas hilang dari buku, laba terlalu tinggi.

**6. Menutup prive lewat Ikhtisar laba rugi.** Laba jadi salah.

**7. Menutup akun riil.** Kas, utang, dan modal tidak pernah dinolkan.

**8. Menghapus atau menimpa catatan yang salah.** Jejak hilang dan kepercayaan ikut hilang.

**9. Menunda pencatatan.** Nota yang dicatat tiga bulan kemudian sering sudah tidak bisa dijelaskan.

**10. Menganggap neraca saldo seimbang sebagai bukti benar.** Ia hanya satu lapis pemeriksaan.

**11. Membiarkan akun "lain-lain" membesar.** Kalau jumlahnya berarti, pecah dan beri nama.

## Rangkuman

- Siklus akuntansi: bukti, analisis, jurnal, buku besar, neraca saldo, penyesuaian, neraca saldo disesuaikan, laporan, penutup, neraca saldo setelah penutupan.
- Aset, beban, dan prive bertambah di debit. Liabilitas, modal, dan pendapatan bertambah di kredit.
- Setiap jurnal harus seimbang antara debit dan kredit.
- Buku besar mengelompokkan jurnal per akun. Buku pembantu merinci siapa dan barang apa.
- Neraca saldo memeriksa keseimbangan, bukan kebenaran.
- Penyesuaian memastikan pendapatan dan beban masuk periode yang tepat, dan hampir tidak pernah menyentuh kas.
- Penutupan menolkan pendapatan, beban, dan prive, lalu memperbarui modal.
- Januari Pelita Jaya menghasilkan laba Rp 23.200.000, modal akhir Rp 116.200.000, total aset Rp 177.700.000, dan kas Rp 52.700.000, sama dengan bab 1.

## Glosarium

| Istilah | Arti |
|---|---|
| Account | Akun, wadah pencatatan satu pos |
| Accrual | Pengakuan sebelum uang bergerak |
| Adjusted trial balance | Neraca saldo setelah penyesuaian |
| Audit trail | Jejak yang menghubungkan laporan sampai ke bukti |
| Chart of accounts | Daftar akun beserta kodenya |
| Closing entry | Jurnal penutup akun sementara |
| Compound entry | Jurnal dengan lebih dari dua baris |
| Contra account | Akun pengurang akun pasangannya |
| Control account | Akun induk di buku besar yang dirinci buku pembantu |
| Correcting entry | Jurnal koreksi |
| Credit | Sisi kanan akun |
| Debit | Sisi kiri akun |
| Deferral | Penangguhan pengakuan setelah uang bergerak |
| General journal | Jurnal umum |
| General ledger | Buku besar |
| Income summary | Ikhtisar laba rugi |
| Normal balance | Saldo normal |
| Permanent account | Akun riil, saldonya dibawa |
| Perpetual inventory | Pencatatan persediaan yang diperbarui terus |
| Posting | Pemindahan jurnal ke buku besar |
| Reversing entry | Jurnal pembalik |
| Subsidiary ledger | Buku pembantu |
| Temporary account | Akun nominal, ditutup tiap periode |
| Trial balance | Neraca saldo |
| Work in process | Barang dalam proses |

## Soal Latihan

Kerjakan tanpa membuka kunci (bab-02-kunci.md). Semua angka di soal adalah angka ilustrasi dan merupakan **ilustrasi terpisah** dari data Januari Pelita Jaya, kecuali disebut lain.

### Bagian A: Konsep

1. Apa perbedaan jurnal dan buku besar?
2. Mengapa beban bertambah di sisi debit?
3. Mengapa rekening tabunganmu "dikredit" bank saat uang masuk, padahal di bukumu Kas didebit?
4. Apa fungsi akun kontra? Beri dua contoh.
5. Sebutkan tiga kesalahan yang tidak terdeteksi neraca saldo.
6. Mengapa jurnal penyesuaian hampir tidak pernah melibatkan Kas?
7. Akun mana yang ditutup dan mana yang tidak?
8. Mengapa prive tidak ditutup ke Ikhtisar laba rugi?
9. Apa risiko memperbaiki kesalahan dengan menghapus catatan lama?
10. Apa hubungan akun kontrol dengan buku pembantu?

### Bagian B: Hitungan dan Jurnal

**B1.** Untuk tiap akun berikut, sebutkan jenisnya dan saldo normalnya: Utang gaji, Perlengkapan, Pendapatan jasa, Akumulasi penyusutan kendaraan, Prive, Beban iklan, Sewa diterima di muka, Piutang karyawan.

**B2.** Jurnallah transaksi berikut untuk Bengkel Lilin Cahaya (fiktif):

1. Pemilik menyetor modal tunai Rp 50.000.000.
2. Meminjam dari bank Rp 20.000.000.
3. Membeli peralatan tunai Rp 24.000.000.
4. Membeli bahan baku tempo Rp 15.000.000.
5. Memakai bahan Rp 9.000.000 dan membayar upah produksi Rp 4.000.000. Semua produksi selesai.
6. Menjual seluruh hasil produksi itu seharga Rp 22.000.000, diterima tunai Rp 12.000.000 dan sisanya tempo.
7. Membayar utang supplier Rp 10.000.000.
8. Membayar sewa 4 bulan Rp 6.000.000.
9. Pemilik mengambil Rp 2.000.000.

**B3.** Dari B2 (buku dimulai dari nol), posting ke akun T untuk Kas, lalu susun neraca saldo sebelum penyesuaian.

**B4.** Lanjutkan B3 dengan penyesuaian akhir bulan: sewa satu bulan terpakai; penyusutan peralatan dengan umur 4 tahun, nilai sisa nol, garis lurus, penuh satu bulan; bunga pinjaman 1% per bulan belum dibayar; listrik Rp 800.000 belum dibayar. Buat jurnal penyesuaian, hitung laba bersih, lalu buat jurnal penutup dan neraca saldo setelah penutupan.

**B5.** Neraca saldo tidak seimbang: total debit lebih besar Rp 5.400.000 daripada kredit. Kamu menemukan bahwa penerimaan kas dari pelunasan piutang Rp 2.700.000 diposting ke debit Kas dan juga ke debit Piutang usaha. (a) Jelaskan mengapa satu kesalahan itu menimbulkan selisih Rp 5.400.000. (b) Apa yang akan kamu curigai kalau selisihnya Rp 2.700.000? (c) Sebutkan satu jenis kesalahan lain yang masih mungkin tersembunyi walaupun neraca saldo sudah seimbang, dan cara menemukannya.

**B6.** Tulis jurnal koreksi untuk: (a) pembayaran utang usaha Rp 3.000.000 tercatat sebagai Dr Beban lain-lain, Kr Kas; (b) prive Rp 1.500.000 tercatat sebagai Dr Beban gaji, Kr Kas; (c) penjualan tempo Rp 4.200.000 tercatat Rp 2.400.000.

**B7.** Pada 1 Maret sebuah studio menerima Rp 18.000.000 di muka untuk layanan 6 bulan, dan pada 1 April membayar lisensi software 12 bulan Rp 4.800.000. Buat jurnal saat transaksi dan jurnal penyesuaian pada 30 April (penyesuaian Maret sudah dibuat). Berapa saldo liabilitas dan aset terkait per 30 April?

### Bagian C: Kasus

**C1. "Buku sudah seimbang, kok."** Admin sebuah usaha lilin fiktif menunjukkan neraca saldo yang seimbang dengan laba Rp 14.000.000. Kamu menemukan bahwa: (1) listrik bulan ini Rp 1.200.000 belum dicatat; (2) penyusutan Rp 900.000 belum dicatat; (3) uang muka Rp 3.000.000 dicatat sebagai penjualan; (4) sewa setahun Rp 7.200.000 yang dibayar awal bulan ini dicatat seluruhnya sebagai beban. Berapa laba yang benar? Buat jurnal koreksi atau penyesuaiannya, dan jelaskan mengapa neraca saldo tetap seimbang.

**C2. "Kas selalu selisih."** Di sebuah usaha keluarga fiktif, kas fisik hampir setiap minggu berbeda dari buku. Satu orang menerima uang, mencatat, dan menghitung sendiri. Keluarga sering mengambil uang dari laci tanpa catatan. Rancang perbaikan yang realistis untuk tim tiga sampai empat orang: aturan pencatatan, pembagian tugas, jurnal untuk selisih, dan cara menyampaikannya kepada anggota keluarga.

## Tugas Lapangan: Satu Bulan Siklus Penuh di Pabrik Lilin

Tugas ini melanjutkan tugas bab 1. Targetnya menjalankan seluruh siklus untuk satu bulan data nyata.

> Angka usaha keluarga itu sensitif. Minta izin ayahmu lebih dulu, simpan dengan aman, dan samarkan nama pelanggan atau supplier sebelum dibagikan.

### Langkah 1: daftar akun versi pabrikmu

Mulai dari daftar akun Pelita Jaya. Coret yang tidak relevan dan tambahkan yang perlu, misalnya gas, air, ongkos kirim, atau perlengkapan. Batasi sekitar 25 sampai 30 akun.

### Langkah 2: kartu aturan jurnal

Tulis satu halaman berisi jurnal untuk transaksi yang paling sering terjadi. Uji apakah orang lain di tim bisa memakainya tanpa bertanya kepadamu.

| Kejadian | Debit | Kredit | Bukti wajib |
|---|---|---|---|
| | | | |

### Langkah 3: jalankan satu bulan

Jurnal setiap hari atau paling lambat setiap tiga hari. Buat buku pembantu piutang dan utang. Di akhir bulan, lakukan seluruh daftar periksa di 2.13.

### Langkah 4: catat yang macet

| Masalah | Penyebab | Perbaikan yang dicoba |
|---|---|---|
| | | |

Khusus perhatikan informasi yang hanya bisa dijawab ayahmu, misalnya "ini uang untuk apa" atau "bahan ini dipakai berapa". Daftar itu adalah bahan untuk bagian produksi dan suksesi nanti.

### Langkah 5: kirim ke dosen

Kirim neraca saldo sebelum dan sesudah penyesuaian, laporan laba rugi, neraca, dan catatan masalahmu kepada Claude untuk dinilai.

## Bacaan Lanjutan

- Jerry J. Weygandt, Paul D. Kimmel, dan Donald E. Kieso, *Financial Accounting*. Bab tentang proses pencatatan, penyesuaian, dan penutupan.
- Mike Piper, *Accounting Made Simple*. Ringkas dan cocok untuk memperkuat logika debit dan kredit.
- Jane Gleeson-White, *Double Entry*. Sejarah pembukuan berpasangan, dibaca santai.

Di bab berikutnya, dua laporan yang baru saja kamu susun akan dibedah: bagaimana neraca dan laporan laba rugi diklasifikasikan, apa arti tiap tingkat laba, dan standar apa yang berlaku.
