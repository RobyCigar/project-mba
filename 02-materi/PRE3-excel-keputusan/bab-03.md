# Bab 3. PivotTable dan Visualisasi

> PRE3 Excel untuk Keputusan. Bab ini memakai pemisahan input, proses, dan output dari bab 1 serta fungsi SUMIFS dan IF dari bab 2. Siapkan Excel, karena hampir semua bagian harus kamu kerjakan sendiri. Semua data penjualan di bab ini adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menyusun data transaksi dalam bentuk tabel yang layak diolah, dengan satu baris untuk satu kejadian.
2. Membuat PivotTable untuk merangkum penjualan menurut waktu, produk, saluran, pelanggan, dan cara bayar.
3. Memakai pengelompokan tanggal, persentase terhadap total, filter, dan slicer.
4. Mencocokkan hasil PivotTable dengan data sumber sebelum dipakai untuk mengambil keputusan.
5. Memilih jenis grafik berdasarkan pertanyaan yang ingin dijawab.
6. Mengenali grafik yang menyesatkan, termasuk buatanmu sendiri.
7. Mengubah rangkuman menjadi kalimat kesimpulan dan tindakan.

Ukuran keberhasilannya sederhana. Kalau ayahmu bertanya "bulan ini yang paling laku apa, siapa yang paling banyak beli, dan uangnya sudah masuk berapa", kamu bisa menjawab dalam lima menit, dengan angka yang bisa ditelusuri sampai ke nota.

## Cara Belajar Bab Ini

Alokasikan kira-kira satu minggu. Ketik sendiri data pada bagian 3.3. Jumlahnya hanya 26 baris, dan mengetiknya membuat kamu kenal isinya. Sesudah itu ikuti bagian 3.4 sampai 3.7 sambil membuat PivotTable. Cocokkan angkamu dengan tabel di bab ini. Kalau beda, cari baris yang salah ketik, jangan langsung menimpa angkanya.

Nama menu di Excel bisa sedikit berbeda antara Windows, Mac, dan versi web, dan berubah antar versi. Kalau tombol yang disebut tidak ada, pakai kotak pencarian perintah di bagian atas Excel, atau cek dokumentasi versi yang kamu pakai.

## 3.1 Dari Tumpukan Nota ke Jawaban

Usaha kecil jarang kekurangan data. Yang kurang biasanya data dalam bentuk yang bisa ditanya. Nota ada di laci, pesanan ada di aplikasi pesan, pembayaran ada di mutasi rekening, dan sisanya ada di kepala pemilik. Selama bentuknya seperti itu, pertanyaan "produk mana yang paling penting" dijawab dengan ingatan. Ingatan cenderung menonjolkan yang baru terjadi, yang besar, dan yang merepotkan.

**PivotTable** adalah fitur Excel untuk merangkum banyak baris data menjadi tabel ringkas, tanpa menulis rumus satu per satu. Kamu memilih apa yang menjadi baris, apa yang menjadi kolom, dan angka apa yang dijumlahkan. Disebut *pivot* (poros) karena sudut pandangnya bisa diputar: tadi per produk, sekarang per pelanggan, sebentar lagi per bulan, dari data yang sama.

**Visualisasi** adalah penyajian angka dalam bentuk grafik supaya pola terlihat cepat. Keduanya berpasangan. PivotTable menghitung, grafik memperlihatkan. Keputusan tetap ada di kamu.

Urutan kerja yang akan kita pakai di seluruh bab:

1. Rumuskan pertanyaan.
2. Siapkan data yang bersih.
3. Rangkum dengan PivotTable.
4. Cocokkan total dengan sumber.
5. Gambar, kalau gambar membantu.
6. Tulis kesimpulan dan tindakan.

Langkah pertama paling sering dilompati. Orang membuka Excel, menyeret semua kolom ke PivotTable, lalu berharap ada temuan yang muncul sendiri. Hasilnya tabel besar yang tidak menjawab apa pun. Tulis dulu pertanyaannya di sel paling atas lembar kerja, misalnya "Produk mana yang menyumbang penjualan terbesar pada triwulan pertama?"

## 3.2 Bentuk Data yang Layak Dirangkum

### Satu baris, satu kejadian

PivotTable bekerja paling baik pada data berbentuk **daftar**: setiap baris adalah satu kejadian (satu transaksi penjualan, satu pembelian bahan), dan setiap kolom adalah satu sifat dari kejadian itu (tanggal, produk, jumlah). Bentuk ini sering disebut **tabel datar** (flat table) atau data panjang. Kalau kamu pernah mengambil mata kuliah basis data, ini mirip tabel fakta: ada ukuran yang dijumlahkan dan ada atribut untuk mengelompokkan.

Aturan praktisnya:

- Satu baris judul kolom, nama unik, tanpa sel digabung (merged cells).
- Tidak ada baris kosong atau kolom kosong di tengah data.
- Tidak ada baris subtotal di dalam data. Subtotal adalah tugas PivotTable.
- Satu kolom berisi satu jenis isi. Jumlah diisi angka saja, misalnya 800, bukan "800 pak".
- Tanggal diisi sebagai tanggal sungguhan, bukan teks seperti "awal Januari".
- Ejaan konsisten. "Toko Berkah", "Tk. Berkah", dan "toko berkah " dengan spasi di akhir akan dianggap berbeda, kecuali soal huruf besar-kecil yang biasanya diabaikan.

### Bentuk yang enak dilihat tetapi sulit diolah

Banyak catatan usaha dibuat seperti ini:

| Produk | Januari | Februari | Maret |
|---|---|---|---|
| Rumah Tangga | 40.500.000 | 29.250.000 | 39.000.000 |
| Aroma | 15.750.000 | 15.300.000 | 18.000.000 |

Tabel ini bagus sebagai **laporan**, tetapi buruk sebagai **sumber data**. Bulan tersebar di kolom, sehingga menambah April berarti menambah kolom dan mengubah rumus. Informasi pelanggan dan saluran sudah hilang. Prinsipnya: simpan data serinci mungkin, ringkas belakangan. Dari data rinci kamu selalu bisa membuat tabel di atas. Sebaliknya tidak bisa.

### Jadikan Excel Table

Sebelum membuat PivotTable, klik satu sel di dalam data lalu tekan Ctrl+T (di Mac biasanya Cmd+T), dan pastikan opsi bahwa tabel punya judul kolom tercentang. Data itu menjadi **Excel Table**, yaitu rentang yang punya nama dan otomatis melebar saat kamu mengetik baris baru di bawahnya. Beri nama yang jelas, misalnya tblJual, lewat tab Table Design.

Manfaatnya besar. PivotTable yang bersumber dari tblJual akan ikut membaca baris baru setelah di-refresh. PivotTable yang bersumber dari alamat tetap seperti A1:H27 akan diam-diam mengabaikan baris ke-28. Ini sumber kesalahan yang sering terjadi karena tidak memunculkan pesan error apa pun.

### Daftar pilihan untuk mencegah salah ketik

Untuk kolom seperti produk dan saluran, pakai **Data Validation** dengan tipe List, yang mengambil isinya dari tabel referensi di lembar terpisah. Ini kelanjutan langsung dari gagasan pengecekan error di bab 1: lebih murah mencegah data salah masuk daripada membersihkannya kemudian.

### Contoh membersihkan catatan yang berantakan

Data nyata jarang datang serapi contoh. Misalkan catatan dari buku nota diketik apa adanya seperti ini (ilustrasi terpisah):

| Tgl | Pembeli | Barang | Banyak | Uang |
|---|---|---|---|---|
| 5 jan | SR | lilin biasa | 2 dus | 3jt |
| 05/01 | Toko Sumber Rejeki | Rumah tangga | 100 pak | 1.500.000 bon |
| | | aroma | 10 | sudah |

Ada lima masalah. Tanggal ditulis dua cara. Pembeli yang sama punya dua nama. Satuan bercampur antara dus dan pak. Kolom uang mencampur jumlah rupiah dengan status pembayaran. Baris ketiga kosong di tanggal dan pembeli, karena penulisnya menganggap "sama dengan atas".

Langkah membereskannya:

1. Simpan salinan asli di lembar tersendiri dan jangan diubah. Kalau nanti ada keraguan, kamu bisa kembali ke sana.
2. Buat tabel padanan, misalnya "SR" menjadi "Toko Sumber Rejeki" dan "lilin biasa" menjadi "Rumah Tangga". Padanan yang meragukan ditanyakan ke pencatatnya, bukan ditebak.
3. Tetapkan satu satuan dasar, misalnya pak, dan catat isi satu dus. Kalau isi dus berbeda antar produk, tulis di tabel referensi produk.
4. Pisahkan kolom Nilai (angka saja) dan kolom Bayar (Tunai atau Tempo).
5. Isi setiap baris lengkap. PivotTable tidak mengerti "sama dengan atas".
6. Tandai baris yang masih meragukan di kolom Catatan, jangan dihapus. Menghapus data yang membingungkan akan membuat total tidak cocok dengan kas.

Beberapa fungsi membantu pekerjaan ini: TRIM membuang spasi berlebih, sedangkan XLOOKUP dari bab 2 bisa mengambil nama baku dari tabel padanan. Untuk pembersihan yang berulang setiap bulan dari berkas yang sama bentuknya, Excel punya Power Query. Alat itu di luar cakupan bab ini, tetapi layak dipelajari kalau kamu mendapati diri menghapus dan menyalin hal yang sama tiap bulan.

Pelajaran yang lebih besar: pembersihan adalah gejala. Obatnya ada di cara mencatat, yaitu format nota atau formulir yang sejak awal memaksa satuan, nama baku, dan cara bayar diisi.

## 3.3 Data Latihan: Penjualan Triwulan Pertama

Pabrik Lilin Pelita Jaya adalah usaha fiktif milik Pak Hasan, dengan Dina, anaknya, yang sedang belajar mengelola. Rincian di bawah adalah **ilustrasi terpisah** yang dibuat untuk latihan. Total Januari sengaja disamakan dengan data baku C01, yaitu penjualan Rp 75.000.000 yang terdiri dari Rp 45.000.000 tunai dan Rp 30.000.000 tempo. Rincian per baris serta data Februari dan Maret adalah karangan tambahan.

Harga per pak: Rumah Tangga Rp 15.000, Aroma Rp 45.000, Hias Rp 30.000, Ulang Tahun Rp 10.000. Penjualan eceran dan pembeli online digabung per tanggal sebagai satu baris rekap.

| No | Tanggal | Pelanggan | Saluran | Produk | Jumlah | Harga | Nilai | Bayar |
|---|---|---|---|---|---|---|---|---|
| 1 | 05/01/2027 | Toko Sumber Rejeki | Grosir | Rumah Tangga | 1000 | 15000 | 15000000 | Tempo |
| 2 | 06/01/2027 | Penjualan Eceran | Eceran | Aroma | 200 | 45000 | 9000000 | Tunai |
| 3 | 08/01/2027 | Toko Berkah | Grosir | Rumah Tangga | 800 | 15000 | 12000000 | Tunai |
| 4 | 11/01/2027 | Pembeli Online | Marketplace | Aroma | 150 | 45000 | 6750000 | Tunai |
| 5 | 14/01/2027 | Toko Sumber Rejeki | Grosir | Ulang Tahun | 600 | 10000 | 6000000 | Tempo |
| 6 | 18/01/2027 | Penjualan Eceran | Eceran | Rumah Tangga | 300 | 15000 | 4500000 | Tunai |
| 7 | 19/01/2027 | Toko Berkah | Grosir | Hias | 150 | 30000 | 4500000 | Tunai |
| 8 | 21/01/2027 | Pembeli Online | Marketplace | Hias | 100 | 30000 | 3000000 | Tunai |
| 9 | 25/01/2027 | Koperasi Harapan | Grosir | Rumah Tangga | 600 | 15000 | 9000000 | Tempo |
| 10 | 27/01/2027 | Penjualan Eceran | Eceran | Ulang Tahun | 525 | 10000 | 5250000 | Tunai |
| 11 | 03/02/2027 | Toko Sumber Rejeki | Grosir | Rumah Tangga | 900 | 15000 | 13500000 | Tempo |
| 12 | 05/02/2027 | Pembeli Online | Marketplace | Aroma | 220 | 45000 | 9900000 | Tunai |
| 13 | 09/02/2027 | Toko Berkah | Grosir | Rumah Tangga | 700 | 15000 | 10500000 | Tunai |
| 14 | 12/02/2027 | Koperasi Harapan | Grosir | Hias | 250 | 30000 | 7500000 | Tempo |
| 15 | 16/02/2027 | Penjualan Eceran | Eceran | Aroma | 120 | 45000 | 5400000 | Tunai |
| 16 | 18/02/2027 | Toko Sumber Rejeki | Grosir | Ulang Tahun | 500 | 10000 | 5000000 | Tempo |
| 17 | 23/02/2027 | Pembeli Online | Marketplace | Hias | 140 | 30000 | 4200000 | Tunai |
| 18 | 26/02/2027 | Penjualan Eceran | Eceran | Rumah Tangga | 350 | 15000 | 5250000 | Tunai |
| 19 | 02/03/2027 | Toko Sumber Rejeki | Grosir | Rumah Tangga | 1200 | 15000 | 18000000 | Tempo |
| 20 | 04/03/2027 | Toko Berkah | Grosir | Rumah Tangga | 900 | 15000 | 13500000 | Tunai |
| 21 | 09/03/2027 | Pembeli Online | Marketplace | Aroma | 300 | 45000 | 13500000 | Tunai |
| 22 | 11/03/2027 | Koperasi Harapan | Grosir | Hias | 180 | 30000 | 5400000 | Tempo |
| 23 | 16/03/2027 | Penjualan Eceran | Eceran | Aroma | 100 | 45000 | 4500000 | Tunai |
| 24 | 18/03/2027 | Toko Berkah | Grosir | Ulang Tahun | 800 | 10000 | 8000000 | Tunai |
| 25 | 24/03/2027 | Pembeli Online | Marketplace | Hias | 160 | 30000 | 4800000 | Tunai |
| 26 | 30/03/2027 | Toko Sumber Rejeki | Grosir | Rumah Tangga | 500 | 15000 | 7500000 | Tempo |

Tanggal ditulis dengan urutan hari/bulan/tahun. Pastikan pengaturan wilayah komputermu membacanya begitu. Tandanya: tanggal yang dikenali akan rata kanan secara bawaan, sedangkan teks rata kiri. Kalau 05/01 terbaca sebagai 1 Mei, perbaiki dulu sebelum lanjut.

Kolom Nilai sebaiknya berupa rumus di dalam Table:

```
=[@Jumlah]*[@Harga]
```

Di luar tabel, buat satu sel kontrol:

```
=SUM(tblJual[Nilai])
```

Hasilnya harus 211.450.000. Angka ini akan menjadi pegangan untuk semua PivotTable sesudahnya.

## 3.4 Membuat PivotTable Pertama

### Langkah dasar

1. Klik satu sel di dalam tblJual.
2. Pilih Insert, lalu PivotTable.
3. Pastikan sumbernya tblJual, pilih lembar baru, lalu OK.
4. Di panel daftar field, seret Produk ke area Rows.
5. Seret Nilai ke area Values.

Empat area di panel itu perlu kamu pahami:

| Area | Fungsi | Contoh |
|---|---|---|
| Rows | Pengelompokan ke bawah | Produk, pelanggan |
| Columns | Pengelompokan ke samping | Bulan, cara bayar |
| Values | Angka yang dihitung | Jumlah nilai, jumlah pak |
| Filters | Menyaring seluruh tabel | Saluran = Grosir saja |

Hasil pertama, setelah diurutkan dari terbesar (klik kanan pada salah satu angka, pilih Sort, Largest to Smallest):

| Produk | Sum of Nilai |
|---|---|
| Rumah Tangga | 108.750.000 |
| Aroma | 49.050.000 |
| Hias | 29.400.000 |
| Ulang Tahun | 24.250.000 |
| **Grand Total** | **211.450.000** |

Grand Total sama dengan sel kontrol. Baru sekarang tabel ini boleh dipercaya.

### Sum atau Count

Kalau Values menampilkan "Count of Nilai", berarti Excel menghitung banyaknya baris, bukan menjumlahkan rupiah. Ini biasanya tanda ada sel kosong atau teks di kolom Nilai. Jangan hanya mengganti Count menjadi Sum lewat Value Field Settings. Cari dulu sel yang bermasalah, karena teks akan diabaikan oleh penjumlahan.

### Dua ukuran sekaligus

Seret Jumlah ke Values juga. Sekarang kamu melihat pak dan rupiah berdampingan:

| Produk | Jumlah pak | Nilai (Rp) | Porsi nilai |
|---|---|---|---|
| Rumah Tangga | 7.250 | 108.750.000 | 51,4% |
| Aroma | 1.090 | 49.050.000 | 23,2% |
| Hias | 980 | 29.400.000 | 13,9% |
| Ulang Tahun | 2.425 | 24.250.000 | 11,5% |

Perhatikan bedanya. Lilin Ulang Tahun terjual 2.425 pak, lebih dari dua kali Aroma, tetapi nilainya kurang dari setengah Aroma. "Paling laku" bisa berarti paling banyak pak atau paling banyak rupiah. Dan keduanya belum berarti paling menguntungkan, karena data ini tidak memuat biaya. Perhitungan biaya per produk dipelajari di C02. Sampai biaya tercatat, jangan menyimpulkan produk mana yang paling untung dari tabel penjualan.

Untuk kolom porsi, seret Nilai sekali lagi ke Values, lalu klik kanan, pilih Show Values As, kemudian % of Grand Total. Pilihan lain yang berguna adalah % of Row Total dan % of Column Total.

### Harga rata-rata dan jebakan Calculated Field

Misalkan kamu ingin harga rata-rata per pak menurut saluran. Jangan merata-ratakan kolom Harga, karena baris 600 pak dan baris 100 pak akan diberi bobot sama. Yang benar adalah total nilai dibagi total pak. Kamu bisa menghitungnya di samping PivotTable, atau memakai Calculated Field dengan rumus Nilai dibagi Jumlah. Calculated Field menjumlahkan dulu tiap field baru menghitung rumusnya, sehingga untuk rasio semacam ini hasilnya sesuai. Sebaliknya, jangan membuat Calculated Field berupa Jumlah dikali Harga, karena yang dikalikan adalah total jumlah dengan total harga, dan hasilnya sangat keliru.

## 3.5 Melihat Menurut Waktu

### Pengelompokan tanggal

Seret Tanggal ke Rows. Excel versi baru sering otomatis mengelompokkan menjadi bulan. Kalau tidak, klik kanan salah satu tanggal, pilih Group, lalu pilih Months dan Years. Selalu sertakan Years begitu datamu melewati pergantian tahun. Tanpa itu, Januari 2027 dan Januari 2028 akan dijumlahkan menjadi satu.

Kalau tombol Group menolak, hampir pasti ada tanggal yang tersimpan sebagai teks atau sel kosong.

### Tabel silang bulan dan produk

Taruh Produk di Rows dan bulan di Columns:

| Produk | Januari | Februari | Maret | Total |
|---|---|---|---|---|
| Rumah Tangga | 40.500.000 | 29.250.000 | 39.000.000 | 108.750.000 |
| Aroma | 15.750.000 | 15.300.000 | 18.000.000 | 49.050.000 |
| Hias | 7.500.000 | 11.700.000 | 10.200.000 | 29.400.000 |
| Ulang Tahun | 11.250.000 | 5.000.000 | 8.000.000 | 24.250.000 |
| **Total** | **75.000.000** | **61.250.000** | **75.200.000** | **211.450.000** |

Februari turun Rp 13.750.000 atau sekitar 18,3% dibanding Januari. Godaan pertama adalah membuat cerita: "Februari memang sepi." Tahan dulu. Data tiga bulan tidak cukup untuk menyimpulkan musiman, Februari lebih pendek, dan satu pesanan grosir yang bergeser beberapa hari bisa memindahkan belasan juta antar bulan. Yang boleh dikatakan: "Februari lebih rendah, terutama di Rumah Tangga dan Ulang Tahun. Perlu dicek apakah ada pesanan yang tertunda." Pola musiman dibahas dengan alat yang tepat di C05 bab 8.

### Perubahan antar bulan

Di Value Field Settings, tab Show Values As, ada pilihan % Difference From. Pilih field bulan sebagai dasar dan "(previous)" sebagai pembanding. Hati-hati membaca persentase pada angka kecil. Hias naik 56% dari Januari ke Februari, tetapi kenaikannya Rp 4.200.000. Turunnya Rumah Tangga 28% bernilai Rp 11.250.000. Tampilkan rupiah dan persentase bersama-sama.

## 3.6 Saluran, Pelanggan, dan Uang yang Belum Masuk

### Saluran

| Saluran | Januari | Februari | Maret | Total | Porsi |
|---|---|---|---|---|---|
| Grosir | 46.500.000 | 36.500.000 | 52.400.000 | 135.400.000 | 64,0% |
| Marketplace | 9.750.000 | 14.100.000 | 18.300.000 | 42.150.000 | 19,9% |
| Eceran | 18.750.000 | 10.650.000 | 4.500.000 | 33.900.000 | 16,0% |

Dua hal terlihat: grosir tetap tulang punggung, sementara marketplace naik dan eceran turun tiap bulan. Sekali lagi, ini tiga titik data dengan sedikit transaksi. Anggap sebagai pertanyaan untuk diperiksa, misalnya apakah eceran benar-benar turun atau hanya tidak tercatat.

### Saluran dan produk

Dengan Produk di Columns:

| Saluran | Rumah Tangga | Aroma | Hias | Ulang Tahun |
|---|---|---|---|---|
| Grosir | 99.000.000 | 0 | 17.400.000 | 19.000.000 |
| Marketplace | 0 | 30.150.000 | 12.000.000 | 0 |
| Eceran | 9.750.000 | 18.900.000 | 0 | 5.250.000 |

Lilin Aroma tidak pernah terjual lewat grosir. Ini bisa berarti toko grosir tidak berminat, atau belum pernah ditawari. PivotTable menunjukkan apa yang terjadi, bukan mengapa. Untuk tahu sebabnya kamu harus bertanya ke toko.

### Pelanggan dan analisis Pareto

Taruh Pelanggan di Rows, urutkan dari terbesar, lalu tambahkan Nilai sekali lagi dengan Show Values As, % Running Total In, dengan Pelanggan sebagai dasarnya.

| Pelanggan | Nilai (Rp) | Porsi | Porsi kumulatif |
|---|---|---|---|
| Toko Sumber Rejeki | 65.000.000 | 30,7% | 30,7% |
| Toko Berkah | 48.500.000 | 22,9% | 53,7% |
| Pembeli Online | 42.150.000 | 19,9% | 73,6% |
| Penjualan Eceran | 33.900.000 | 16,0% | 89,6% |
| Koperasi Harapan | 21.900.000 | 10,4% | 100,0% |

**Analisis Pareto** adalah mengurutkan penyumbang dari terbesar dan melihat akumulasinya, untuk menemukan sedikit hal yang menyumbang sebagian besar hasil. Angka "80 persen dari 20 persen" hanyalah ungkapan populer, bukan hukum. Lihat datamu sendiri.

Di sini perlu dibaca dengan teliti: "Pembeli Online" dan "Penjualan Eceran" adalah kumpulan banyak orang, bukan satu pelanggan. Di antara pelanggan tunggal, dua toko menyumbang 53,7% dari seluruh penjualan. Itu **konsentrasi pelanggan**. Kalau Toko Sumber Rejeki berhenti membeli, hampir sepertiga penjualan hilang.

### Tunai dan tempo

Taruh Bayar di Columns dan bulan di Rows:

| Bulan | Tunai | Tempo | Total |
|---|---|---|---|
| Januari | 45.000.000 | 30.000.000 | 75.000.000 |
| Februari | 35.250.000 | 26.000.000 | 61.250.000 |
| Maret | 44.300.000 | 30.900.000 | 75.200.000 |
| **Total** | **124.550.000** | **86.900.000** | **211.450.000** |

Sekitar 41,1% penjualan triwulan ini tempo, dan seluruhnya dari grosir. Tempo tidak berarti uangnya belum masuk sampai hari ini, karena tabel ini tidak mencatat pelunasan. Untuk tahu piutang yang masih terbuka, kamu butuh kolom tambahan seperti Tanggal Jatuh Tempo dan Tanggal Lunas. Umur piutang dibahas di C01 bab 6.

Menggabungkan dua temuan: Toko Sumber Rejeki adalah pelanggan terbesar dan seluruh pembeliannya di data ini tempo. Jadi risikonya dobel, pendapatan terkonsentrasi dan uang yang belum diterima juga terkonsentrasi. Inilah contoh temuan yang layak dibawa ke rapat keluarga.

## 3.7 Filter, Slicer, Refresh, dan Pemeriksaan

### Filter dan slicer

**Slicer** adalah tombol saring yang terlihat di lembar kerja. Buat lewat tab PivotTable Analyze, Insert Slicer, lalu pilih Saluran. Dibanding filter biasa, slicer memperlihatkan dengan jelas apa yang sedang disaring. Ini penting, karena angka yang tersaring diam-diam sering dikira total. Satu slicer bisa dihubungkan ke beberapa PivotTable lewat Report Connections. Penyusunannya menjadi satu dashboard dibahas di bab 5.

Untuk tanggal ada **Timeline**, slicer khusus untuk memilih rentang waktu.

### Drill-down

Klik ganda satu angka di PivotTable, dan Excel membuat lembar baru berisi baris-baris pembentuk angka itu. Ini alat audit yang sangat berguna: angka Rp 65.000.000 untuk Sumber Rejeki bisa ditelusuri ke baris 1, 5, 11, 16, 19, dan 26. Lembar hasil drill-down adalah salinan. Mengubahnya tidak mengubah data sumber, jadi hapus setelah selesai.

### Refresh

PivotTable tidak otomatis berubah saat data diubah. Klik kanan lalu Refresh, atau pakai Data, Refresh All. Buat kebiasaan: tambah data, refresh, cocokkan total.

### Daftar pemeriksaan sebelum dipakai

1. Grand Total PivotTable sama dengan SUM kolom sumber.
2. Banyaknya baris sesuai banyaknya nota yang dimasukkan.
3. Tidak ada label kembar karena salah eja, dan tidak ada label "(blank)".
4. Tidak ada filter yang tertinggal aktif.
5. Total sumber cocok dengan sesuatu di luar Excel: rekap nota, buku kas, atau mutasi rekening.

Butir kelima paling penting. Butir 1 sampai 4 hanya memastikan PivotTable setia pada data. Butir 5 memastikan datanya setia pada kenyataan. Kamu bisa membuat pemeriksaan silang dengan SUMIFS dari bab 2:

```
=SUMIFS(tblJual[Nilai], tblJual[Saluran], "Grosir")
```

Hasilnya harus 135.400.000. Di komputer dengan pengaturan Indonesia, pemisah argumen bisa berupa titik koma.

### Kapan SUMIFS, kapan PivotTable

| Situasi | Pilihan yang cocok |
|---|---|
| Eksplorasi, sudut pandang sering berganti | PivotTable |
| Laporan dengan susunan tetap yang dipakai tiap bulan | SUMIFS pada lembar output |
| Angka menjadi input model di lembar lain | SUMIFS, karena otomatis terhitung dan alamatnya stabil |
| Kategori baru sering muncul | PivotTable, karena tidak perlu menambah baris rumus |

### Latihan terpandu: dari pertanyaan sampai jawaban

Coba jalankan satu siklus penuh sendiri dengan pertanyaan: "Pelanggan grosir mana yang belanjanya paling tidak teratur, dan apa artinya untuk rencana produksi?"

Pertama, tentukan apa yang dimaksud tidak teratur. Untuk latihan ini, kita lihat nilai pembelian per bulan tiap toko grosir dan jarak antara bulan tertinggi dan terendah. Definisi lain boleh dipakai, misalnya jarak hari antar pesanan, asal ditulis lebih dulu.

Kedua, susun PivotTable: Pelanggan di Rows, bulan di Columns, Nilai di Values, dan Saluran di Filters dengan pilihan Grosir. Hasilnya:

| Toko | Januari | Februari | Maret | Rata-rata | Selisih tertinggi dan terendah |
|---|---|---|---|---|---|
| Toko Sumber Rejeki | 21.000.000 | 18.500.000 | 25.500.000 | 21.666.667 | 7.000.000 |
| Toko Berkah | 16.500.000 | 10.500.000 | 21.500.000 | 16.166.667 | 11.000.000 |
| Koperasi Harapan | 9.000.000 | 7.500.000 | 5.400.000 | 7.300.000 | 3.600.000 |

Ketiga, cocokkan. Jumlah seluruh sel bulanan harus sama dengan total grosir, Rp 135.400.000.

Keempat, baca. Toko Berkah paling bergejolak: Maret sekitar dua kali Februari. Koperasi Harapan berubah paling kecil dalam rupiah, tetapi turun dua bulan beruntun, dan itu hal yang berbeda dari tidak teratur. Satu ukuran tidak menangkap dua gejala ini.

Kelima, simpulkan untuk produksi. Kalau pesanan satu toko bisa berubah Rp 11 juta antar bulan, menyiapkan stok persis sebesar bulan lalu berisiko. Pilihannya antara lain menanyakan rencana pesanan lebih awal, atau menyimpan cadangan barang jadi untuk produk yang umum seperti Rumah Tangga. Pilihan kedua mengikat uang dalam persediaan, jadi ukurannya perlu dihitung. Pengelolaan persediaan dipelajari di matkul operasi.

Keenam, tulis keterbatasan: tiga bulan, sedikit transaksi, dan tidak diketahui apakah pesanan pernah ditolak karena stok habis. Penjualan yang tercatat bisa lebih kecil dari permintaan sebenarnya. Mulai catat pesanan yang tidak bisa dipenuhi.

## 3.8 Memilih Grafik yang Tepat

Mulailah dari pertanyaan, bukan dari menu grafik.

| Pertanyaan | Grafik yang biasanya cocok | Contoh Pelita Jaya |
|---|---|---|
| Mana yang lebih besar? | Batang (bar atau column) | Penjualan per produk |
| Bagaimana berubah dari waktu ke waktu? | Garis, atau kolom bila periodenya sedikit | Penjualan per bulan |
| Berapa porsi tiap bagian dari total? | Batang berurut atau kolom bertumpuk 100% | Porsi saluran |
| Apakah dua ukuran berhubungan? | Diagram sebar (scatter) | Jumlah pak dan besar diskon |
| Bagaimana sebaran nilai? | Histogram | Besar nilai per pesanan |
| Berapa angka pastinya? | Tabel | Rincian piutang |

### Batang: pilihan bawaan yang aman

Mata manusia cukup baik membandingkan panjang dari garis dasar yang sama. Karena itu grafik batang hampir selalu aman. Pakai batang mendatar (bar) kalau nama kategorinya panjang, dan urutkan dari terbesar, kecuali kategorinya punya urutan alami seperti bulan.

Satu aturan yang tidak boleh dilanggar: **sumbu nilai pada grafik batang mulai dari nol**. Panjang batang mewakili besarnya nilai. Kalau sumbu Januari 75,0 juta dan Maret 75,2 juta dimulai dari 74 juta, batang Maret tampak jauh lebih tinggi padahal selisihnya sekitar 0,3%.

### Garis: untuk perjalanan waktu

Garis menyiratkan kesinambungan, jadi cocok untuk waktu dan tidak cocok untuk kategori seperti produk. Sumbu grafik garis tidak wajib mulai dari nol, karena yang dibaca adalah posisi dan kemiringan, tetapi beri label sumbu yang jelas. Kalau lebih dari empat atau lima garis saling silang, pecah menjadi beberapa grafik kecil berskala sama.

### Lingkaran: pakai dengan hemat

Grafik lingkaran (pie chart) meminta pembaca membandingkan sudut dan luas, yang lebih sulit daripada panjang. Ia masih terbaca untuk dua atau tiga bagian dengan perbedaan mencolok, misalnya tunai 59% dan tempo 41%. Untuk empat produk dengan porsi 13,9% dan 11,5% yang berdekatan, batang berurut jauh lebih jelas. Hindari efek 3D pada grafik apa pun, karena perspektif mengubah ukuran yang tampak.

### Kolom bertumpuk

Kolom bertumpuk memperlihatkan total dan komposisi sekaligus. Kelemahannya: hanya lapisan paling bawah yang mudah dibandingkan antar kolom. Taruh bagian terpenting di bawah. Versi 100% memperlihatkan pergeseran porsi tetapi menyembunyikan total, jadi Februari yang turun akan tampak setinggi bulan lain.

### Kombinasi dan dua sumbu

Grafik Pareto biasanya berupa batang nilai ditambah garis persentase kumulatif di sumbu kedua. Ini pemakaian dua sumbu yang wajar karena garisnya turunan dari batangnya. Di luar kasus seperti itu, berhati-hatilah. Dengan dua sumbu, pembuat grafik bisa mengatur skala sehingga dua garis tampak bergerak bersama padahal tidak berhubungan.

### PivotChart

Klik di dalam PivotTable, pilih PivotChart, lalu pilih jenisnya. Grafik ini terikat pada PivotTable: saringan dan pengelompokan berubah, grafik ikut berubah. Kalau butuh grafik dengan susunan tetap, buat grafik biasa dari tabel output berbasis rumus.

### Membuat grafik Pareto pelanggan langkah demi langkah

1. Salin hasil PivotTable pelanggan ke lembar output dengan rumus, sehingga ada kolom Pelanggan, Nilai, dan Porsi Kumulatif, sudah urut dari terbesar.
2. Blok ketiga kolom, lalu pilih Insert dan grafik kombinasi (Combo).
3. Atur Nilai sebagai Clustered Column pada sumbu utama.
4. Atur Porsi Kumulatif sebagai Line pada sumbu sekunder.
5. Kunci sumbu sekunder dari 0% sampai 100%.
6. Ubah judul menjadi kalimat kesimpulan, misalnya "Dua toko menyumbang lebih dari separuh penjualan".

Excel juga menyediakan jenis grafik Pareto bawaan pada sebagian versi, tetapi versi buatan sendiri memberi kendali lebih atas label dan urutan. Ingat bahwa baris kumpulan seperti "Pembeli Online" perlu diberi tanda, misalnya warna abu-abu, supaya pembaca tidak mengira itu satu pelanggan.

### Menguji grafik sebelum dikirim

Lakukan uji lima detik. Tunjukkan grafik kepada seseorang yang tidak ikut menyusunnya, biarkan ia melihat sebentar, lalu tutup dan tanyakan apa yang ia tangkap. Kalau jawabannya bukan pesan yang kamu maksud, perbaiki grafiknya, bukan pembacanya. Cek juga hasil cetak hitam putih dan tampilan di layar ponsel, karena di situlah banyak laporan usaha kecil dibaca.

## 3.9 Grafik yang Jujur dan Mudah Dibaca

### Judul yang membawa kesimpulan

Bandingkan dua judul:

- "Penjualan per Saluran, Januari sampai Maret 2027"
- "Grosir menyumbang 64% penjualan triwulan pertama"

Yang kedua langsung memberi tahu apa yang perlu dilihat. Sertakan periode, satuan, dan sumber di bawahnya, misalnya "Rp juta, Januari sampai Maret 2027, rekap nota, angka ilustrasi". Judul berisi kesimpulan juga punya tanggung jawab: kalau data diperbarui, judulnya harus dicek lagi.

### Kurangi yang tidak bekerja

- Hapus garis kisi yang tebal, bingkai, bayangan, dan latar berwarna.
- Kalau sudah ada label angka pada batang, sumbu nilai bisa disembunyikan.
- Tulis angka dalam juta. "108,8" lebih cepat dibaca daripada "108.750.000".
- Pakai satu warna untuk semua batang, lalu satu warna tegas untuk hal yang ingin ditonjolkan.
- Jangan mengandalkan warna saja. Sebagian orang sulit membedakan merah dan hijau. Tambahkan label.

### Cara grafik menyesatkan

| Teknik | Akibat | Cara memeriksanya |
|---|---|---|
| Sumbu batang dipotong | Selisih kecil tampak besar | Lihat angka awal sumbu |
| Rentang waktu dipilih-pilih | Penurunan sementara tampak sebagai tren | Minta periode yang lebih panjang |
| Total kumulatif | Selalu naik, walau penjualan bulanan turun | Gambar angka per periode |
| Periode tidak setara | Bulan berjalan tampak anjlok | Tandai data yang belum lengkap |
| Persentase tanpa jumlah | "Naik 100%" padahal dari 1 menjadi 2 | Tampilkan angka dasarnya |
| Data yang tidak nyaman dibuang | Pola hilang | Tanyakan baris apa yang dikeluarkan |

Kamu akan menerima grafik dari supplier, agensi iklan, atau timmu sendiri. Enam pertanyaan di kolom terakhir itu berguna untuk memeriksanya tanpa harus curiga pada niat siapa pun.

## 3.10 Dari Temuan ke Tindakan

Tabel dan grafik belum menjadi keputusan. Untuk tiap temuan penting, tulis empat hal:

| Temuan | Artinya | Belum diketahui | Tindakan dan penanggung jawab |
|---|---|---|---|
| Dua toko menyumbang 53,7% penjualan | Ketergantungan tinggi | Rencana beli mereka, ketepatan bayar | Dina mencatat jatuh tempo dan pelunasan mulai bulan depan |
| Aroma tidak terjual lewat grosir | Mungkin ada peluang | Apakah toko berminat, apakah margin cukup | Pak Hasan menanyai dua toko, Dina menghitung biaya per pak |
| Eceran turun tiga bulan beruntun | Perlu diperiksa | Apakah pencatatan eceran lengkap | Cocokkan rekap eceran dengan kas harian |

Perhatikan kolom ketiga. Menulis apa yang belum diketahui mencegah kamu memperlakukan dugaan sebagai fakta, dan sekaligus menunjukkan data apa yang harus mulai dicatat.

Kalau kamu terbiasa mendelegasikan, bagian ini bisa dibagi jelas: satu orang memasukkan data dengan aturan yang sudah disepakati, kamu memeriksa total dan membaca hasil, pemilik usaha diajak menafsirkan. Ayahmu sering tahu sebab di balik angka yang tidak tercatat di mana pun. Catat penjelasan itu di kolom catatan, supaya pengetahuannya ikut pindah ke sistem.

### Contoh rekap bulanan satu halaman

Berikut contoh rekap Maret yang disusun dari data di atas. Bentuknya sengaja pendek, supaya bisa dibaca pemilik usaha dalam beberapa menit.

> **Rekap penjualan Maret 2027 (angka ilustrasi)**
> Penjualan Rp 75,2 juta, naik dari Rp 61,3 juta di Februari dan setara Januari.
> Rumah Tangga Rp 39,0 juta (52%), Aroma Rp 18,0 juta (24%).
> Grosir Rp 52,4 juta (70%). Eceran turun menjadi Rp 4,5 juta.
> Tempo Rp 30,9 juta (41%), status pelunasan belum dicatat.
> Perlu dicek: apakah rekap eceran lengkap, dan jatuh tempo piutang grosir.

Perhatikan susunannya. Baris pertama menjawab "bagaimana bulan ini". Tiga baris berikutnya memberi rincian yang paling berpengaruh. Baris terakhir menyatakan apa yang belum beres. Tidak ada kata "bagus" atau "buruk" tanpa pembanding.

Tentukan juga irama pemeriksaannya. Data diisi tiap hari, total dicocokkan dengan kas tiap minggu, rekap dibaca tiap bulan. Kalau pencocokan mingguan dilewati, selisih di akhir bulan sulit dilacak karena orang sudah lupa kejadiannya.

Terakhir, pertahankan bentuk rekap yang sama dari bulan ke bulan. Pembaca yang sudah hafal letaknya akan langsung melihat yang berubah. Kalau ada pertanyaan baru, tambahkan sebagai lampiran, jangan mengganti susunan utama.

## 3.11 Studi Kasus

### Kasus 1: Grafik yang tidak memuat seluruh data, pesawat ulang-alik Challenger

Pada Januari 1986, pesawat ulang-alik Challenger milik NASA hancur sesaat setelah diluncurkan. Penyelidikan resmi menemukan penyebab teknisnya adalah kegagalan segel karet berbentuk cincin (O-ring) pada roket pendorong, dan suhu dingin pada pagi peluncuran berperan dalam kegagalan itu. Menjelang peluncuran, para insinyur sempat membahas kekhawatiran soal suhu.

Kasus ini sering dipakai dalam pendidikan statistik dan desain informasi. Salah satu pelajarannya: kalau yang digambar hanya penerbangan yang pernah mengalami kerusakan O-ring, hubungan dengan suhu tampak tidak jelas, karena kerusakan muncul pada suhu rendah maupun cukup tinggi. Ketika penerbangan tanpa kerusakan ikut digambar, terlihat bahwa penerbangan pada suhu lebih hangat sebagian besar tidak bermasalah, sedangkan yang pada suhu rendah cenderung bermasalah. Suhu pada hari peluncuran itu jauh di bawah pengalaman penerbangan sebelumnya.

Keputusan tersebut dipengaruhi banyak hal, termasuk tekanan jadwal dan cara organisasi berkomunikasi, jadi jangan menyederhanakannya menjadi "salah grafik". Yang relevan untuk kita: pertanyaan "faktor apa yang berkaitan dengan masalah" tidak bisa dijawab dengan hanya melihat kejadian bermasalah. Di usaha lilin, kalau kamu ingin tahu mengapa sebagian batch retak, catat juga batch yang tidak retak beserta suhu tuang, takaran, dan pemasok bahannya.

Pertanyaan diskusi:

1. Data "tidak ada masalah" apa yang selama ini tidak dicatat di usahamu?
2. Grafik jenis apa yang cocok untuk melihat hubungan suhu dan jumlah cacat?

### Kasus 2: Rapat bulanan Studio Kanvas (fiktif, angka ilustrasi)

Studio Kanvas adalah software company kecil fiktif yang juga mulai menggarap media. Manajer proyeknya menyajikan grafik "Total pendapatan terus tumbuh" berupa garis kumulatif enam bulan. Pendapatan per bulan sebenarnya, dalam juta rupiah, adalah sebagai berikut.

| Bulan | Proyek klien | Iklan konten | Total | Kumulatif |
|---|---|---|---|---|
| Juli | 60 | 2 | 62 | 62 |
| Agustus | 55 | 3 | 58 | 120 |
| September | 48 | 4 | 52 | 172 |
| Oktober | 40 | 6 | 46 | 218 |
| November | 36 | 7 | 43 | 261 |
| Desember | 30 | 9 | 39 | 300 |

Garis kumulatif naik dari 62 ke 300 dan tampak meyakinkan. Kenyataannya total bulanan turun dari 62 ke 39, sekitar 37%. Pendapatan iklan naik 4,5 kali, dari 2 ke 9, tetapi tambahan Rp 7 juta itu jauh dari menutup penurunan proyek Rp 30 juta.

Grafik yang lebih jujur: kolom bertumpuk per bulan, proyek di bawah dan iklan di atas, sumbu mulai dari nol, dengan judul "Pendapatan proyek turun separuh, iklan belum menggantikan". Tidak ada yang perlu dituduh berbohong. Grafik kumulatif adalah pilihan bawaan banyak alat, dan orang memilih yang terlihat rapi. Tugas pemimpin rapat adalah menetapkan bentuk laporan standar sebelum angkanya diketahui, supaya bentuk tidak dipilih berdasarkan hasil.

Pertanyaan diskusi:

1. Bentuk laporan standar apa yang akan kamu tetapkan?
2. Tindakan apa yang berbeda kalau tim melihat grafik kedua, bukan yang pertama?

## 3.12 Kesalahan Umum

- **Menyimpan data dalam bentuk laporan.** Bulan jadi kolom, ada subtotal di tengah, sel digabung. PivotTable tidak bisa bekerja dengan baik.
- **Sumber berupa rentang tetap.** Baris baru tidak ikut terhitung. Pakai Excel Table.
- **Lupa refresh.** Angka lama disajikan sebagai angka baru.
- **Filter tertinggal.** Angka sebagian dikira total.
- **Menerima Count tanpa bertanya.** Biasanya ada data yang rusak.
- **Merata-ratakan harga per baris.** Bagi total nilai dengan total jumlah.
- **Mengelompokkan bulan tanpa tahun.** Dua tahun bercampur.
- **Menyamakan penjualan terbesar dengan laba terbesar.** Biaya belum dihitung.
- **Menyamakan penjualan dengan kas masuk.** Penjualan tempo belum tentu sudah dibayar.
- **Menyimpulkan tren dari tiga titik.** Tulis sebagai dugaan yang perlu dicek.
- **Grafik batang dengan sumbu terpotong.**
- **Terlalu banyak grafik.** Sepuluh grafik tanpa kesimpulan lebih buruk daripada satu tabel dengan tiga kalimat.

## Rangkuman

PivotTable mengubah daftar transaksi menjadi jawaban, asalkan datanya rapi: satu baris satu kejadian, disimpan sebagai Excel Table, dengan ejaan dan tipe data konsisten. Empat areanya (Rows, Columns, Values, Filters) cukup untuk melihat penjualan menurut produk, waktu, saluran, pelanggan, dan cara bayar. Fitur seperti Group, Show Values As, slicer, dan drill-down memperkaya pembacaan, tetapi setiap hasil harus dicocokkan dengan total sumber dan dengan catatan di luar Excel.

Grafik dipilih berdasarkan pertanyaan. Batang untuk perbandingan dengan sumbu dari nol, garis untuk waktu, scatter untuk hubungan, tabel untuk angka pasti. Grafik yang baik punya judul berisi kesimpulan, satuan dan periode yang jelas, serta tidak menyembunyikan data. Akhirnya, temuan baru bernilai kalau menjadi tindakan dengan penanggung jawab, disertai pengakuan atas apa yang belum diketahui.

## Glosarium

| Istilah | Arti |
|---|---|
| PivotTable | Fitur untuk merangkum data menurut kategori pilihan |
| Flat table | Data dengan satu baris per kejadian dan satu kolom per sifat |
| Excel Table | Rentang bernama yang melebar otomatis |
| Field | Kolom data yang bisa ditaruh di area PivotTable |
| Grand Total | Total seluruh data yang tampil |
| Show Values As | Cara menampilkan angka sebagai porsi, selisih, atau kumulatif |
| Slicer | Tombol penyaring yang terlihat di lembar kerja |
| Drill-down | Membuka baris pembentuk suatu angka ringkasan |
| Refresh | Membaca ulang data sumber |
| Pareto | Urutan penyumbang terbesar beserta akumulasinya |
| Konsentrasi pelanggan | Ketergantungan pada sedikit pelanggan |
| PivotChart | Grafik yang terikat pada PivotTable |
| Scatter | Diagram sebar untuk dua ukuran |

## Soal Latihan

### Bagian A: Konsep

1. Mengapa tabel dengan bulan sebagai kolom kurang cocok menjadi sumber PivotTable?
2. Apa risiko memakai sumber A1:I27 dibanding Excel Table?
3. PivotTable menampilkan "Count of Nilai". Apa kemungkinan sebabnya dan apa langkahmu?
4. Mengapa sumbu grafik batang harus mulai dari nol, sedangkan grafik garis tidak selalu?
5. Sebutkan dua hal yang tidak bisa disimpulkan dari data penjualan bab ini.
6. Kapan kamu memilih SUMIFS daripada PivotTable?

### Bagian B: Hitungan dan Penerapan

Pakai data 26 baris pada bagian 3.3.

1. Hitung jumlah pak dan nilai penjualan bulan Maret per produk.
2. Hitung porsi tiap saluran pada bulan Maret saja.
3. Berapa harga rata-rata per pak untuk saluran Grosir dan Marketplace selama triwulan? Jelaskan mengapa berbeda.
4. Berapa porsi penjualan tempo pada tiap bulan?
5. Seandainya Toko Sumber Rejeki berhenti membeli sejak awal April dan pelanggan lain membeli seperti rata-rata bulanan triwulan pertama, berapa perkiraan penjualan per bulan? Sebutkan kelemahan perkiraan ini.
6. Grafik apa yang kamu pilih untuk memperlihatkan perubahan porsi saluran dari Januari sampai Maret? Jelaskan alasannya dan tulis judulnya.

### Bagian C: Kasus

Seorang anggota keluarga mengusulkan menghentikan lilin Ulang Tahun karena "nilainya paling kecil, cuma 11,5%". Susun jawaban maksimal 250 kata: informasi apa yang sudah ada, informasi apa yang belum ada, data apa yang perlu dikumpulkan, dan keputusan sementara yang kamu sarankan.

## Tugas Lapangan: Catatan Penjualan yang Bisa Ditanya

Data usaha keluarga itu sensitif. Simpan dengan aman, dan samarkan nama pelanggan sebelum dibagikan.

1. Sepakati dengan ayahmu kolom minimum yang dicatat tiap penjualan: tanggal, pelanggan, saluran, produk, jumlah, satuan jual, harga, cara bayar, jatuh tempo, tanggal lunas.
2. Buat lembar referensi berisi nama produk dan pelanggan baku, lalu pasang daftar pilihan.
3. Masukkan data minimal dua minggu. Kalau ada nota lama, masukkan satu bulan.
4. Cocokkan totalnya dengan kas dan rekening. Tulis selisih dan dugaan sebabnya.
5. Buat tiga PivotTable dan dua grafik yang menjawab tiga pertanyaan yang kamu tulis sebelumnya.
6. Tulis satu halaman: tiga temuan, apa yang belum diketahui, dan tindakan.
7. Catat siapa yang mengisi data, kapan, dan siapa yang memeriksa tiap minggu.

Versi Studio Kanvas: ganti penjualan dengan daftar tagihan proyek atau pipeline, dengan kolom klien, jenis layanan, nilai, tahap, tanggal tagih, dan tanggal bayar. Berkas ini bisa menjadi bahan proyek PRE3.

## Bacaan Lanjutan

- Wayne L. Winston, *Microsoft Excel Data Analysis and Business Modeling*. Bagian tentang PivotTable dan grafik.
- Cole Nussbaumer Knaflic, *Storytelling with Data*. Memilih grafik dan menyampaikan pesan.
- Edward R. Tufte, *The Visual Display of Quantitative Information*. Klasik tentang kejujuran grafik.

Di bab berikutnya kamu akan beralih dari melihat apa yang sudah terjadi ke menguji apa yang mungkin terjadi: Goal Seek, data table, dan skenario.
