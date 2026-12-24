# Bab 7. Persediaan

> C01 Financial Accounting. Bagi pabrik lilin, persediaan adalah jantung usaha: parafin, sumbu, pewarna, kemasan, lilin yang sedang dicetak, dan lilin jadi yang menunggu pembeli. Di bab ini kamu belajar mencatatnya, menghargainya, menghitungnya, dan menjaganya.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan bahan baku, barang dalam proses, dan barang jadi, serta menelusuri aliran biayanya sampai menjadi harga pokok penjualan.
2. Menjelaskan apa saja yang masuk ke biaya persediaan.
3. Membedakan sistem pencatatan perpetual dan periodik.
4. Menghitung nilai persediaan dengan FIFO dan rata-rata, serta menjelaskan dampaknya pada laba dan neraca.
5. Menerapkan penurunan nilai ketika persediaan tidak lagi bernilai sebesar biayanya.
6. Melakukan stok opname dan menelusuri selisihnya.
7. Membaca perputaran persediaan dan menentukan titik pemesanan sederhana.

Ukuran keberhasilan praktisnya: kamu bisa menjawab "stok apa yang kita punya, berapa nilainya, berapa biaya satu lusin lilin, dan mana yang berlebih atau terancam habis."

## Cara Belajar Bab Ini

Alokasikan satu sampai dua minggu. Bagian 7.4 tentang metode biaya adalah inti hitungan. Kerjakan tabelnya sendiri dengan spreadsheet sebelum melihat hasil. Bila kamu terbiasa dengan basis data, bayangkan persediaan sebagai antrean data: setiap penerimaan menambah baris berisi jumlah dan harga, setiap pemakaian mengurangi baris menurut aturan tertentu. Metode biaya hanyalah aturan pengurangan itu.

Seperti bab sebelumnya, skenario berlabel **ilustrasi terpisah** tidak mengubah laporan Januari 2027 Pelita Jaya.

## 7.1 Apa Itu Persediaan

**Persediaan** (inventory) adalah aset yang (a) dimiliki untuk dijual dalam kegiatan usaha biasa, (b) sedang dalam proses produksi untuk dijual, atau (c) berupa bahan yang akan dipakai dalam produksi atau pemberian jasa.

Kata kuncinya "untuk dijual dalam kegiatan usaha biasa". Panci pelelehan bukan persediaan bagi pabrik lilin, karena tidak untuk dijual. Ia aset tetap (bab 8). Bagi toko yang menjual panci, panci itu persediaan. Jenis benda tidak menentukan, tujuannya yang menentukan.

### Tiga jenis persediaan di pabrik

| Jenis | Istilah Inggris | Contoh di pabrik lilin |
|---|---|---|
| Bahan baku | Raw materials | Parafin, sumbu, pewarna, pewangi, kemasan |
| Barang dalam proses | Work in process (WIP) | Lilin yang sudah dituang tetapi belum dirapikan atau dikemas |
| Barang jadi | Finished goods | Lilin siap jual di gudang |

Selain itu ada **bahan pembantu** (supplies) yang dipakai tetapi tidak menempel jelas pada produk, misalnya lap pembersih atau minyak pelumas cetakan. Nilainya sering kecil sehingga dibebankan langsung atau masuk overhead.

Usaha dagang (toko) hanya punya satu jenis: **barang dagangan** (merchandise). Perusahaan software biasanya hampir tidak punya persediaan fisik, sehingga bab ini lebih relevan untuk pabrik lilin. Namun gagasan "pekerjaan yang sudah dikerjakan tetapi belum ditagih" di proyek software punya kemiripan dengan barang dalam proses, dan perlakuannya berkaitan erat dengan pengakuan pendapatan yang kamu pelajari di bab 5.

### Mengapa persediaan penting

Persediaan memengaruhi dua laporan sekaligus. Di neraca ia aset. Di laporan laba rugi, ketika terjual ia berubah menjadi harga pokok penjualan. Kesalahan menghitungnya langsung mengubah laba. Lalu ada sisi kas: setiap bahan di gudang adalah uang yang sudah keluar (atau utang yang akan jatuh tempo) dan belum kembali.

Persediaan juga menyimpan tiga risiko: rusak atau usang, hilang, dan terlalu banyak sehingga kas habis. Di sisi lain, terlalu sedikit berarti produksi berhenti atau pesanan hilang. Tugas pengelola bukan "menyimpan sebanyak mungkin" atau "sesedikit mungkin", melainkan sejumlah yang tepat.

## 7.2 Aliran Biaya: dari Bahan sampai HPP

### Jalur biaya

Di pabrik, biaya berpindah tempat mengikuti barang fisik:

```
Bahan baku  ->  Barang dalam proses  ->  Barang jadi  ->  Harga pokok penjualan
(gudang)        (dicetak, didinginkan)   (siap jual)      (sudah terjual)
```

Tiga komponen biaya produksi masuk ke barang dalam proses:

- **Bahan langsung** (direct materials): bahan yang jelas menjadi bagian produk, misalnya parafin dan sumbu.
- **Tenaga kerja langsung** (direct labor): upah orang yang membuat produk.
- **Overhead pabrik** (manufacturing overhead): biaya produksi lain yang tidak bisa ditelusuri ke satu unit, misalnya listrik pemanas, gas, penyusutan cetakan, sewa ruang produksi, dan upah pengawas.

Biaya penjualan dan administrasi, seperti gaji bagian penjualan, iklan, atau biaya kirim ke pelanggan, **tidak** masuk persediaan. Biaya itu langsung menjadi beban periode.

### Melihat ulang Januari Pelita Jaya

Di bab 1, transaksi T3 disederhanakan: bahan Rp 32.000.000 dan upah Rp 9.000.000 langsung menjadi barang jadi, dan semua selesai di bulan itu. Sekarang kita urai jurnalnya. Saldo awal bahan Rp 25.000.000, barang jadi Rp 20.000.000.

Pembelian bahan tempo (T1):

```
Persediaan bahan baku        30.000.000
    Utang usaha                                30.000.000
```

Produksi (T3):

```
Persediaan barang jadi       41.000.000
    Persediaan bahan baku                      32.000.000
    Kas                                         9.000.000
```

Penjualan (bagian HPP dari T4):

```
Harga pokok penjualan        43.000.000
    Persediaan barang jadi                     43.000.000
```

Cek aliran:

```
Bahan baku  : 25.000.000 + 30.000.000 - 32.000.000 = 23.000.000
Barang jadi : 20.000.000 + 41.000.000 - 43.000.000 = 18.000.000
```

Keduanya cocok dengan neraca 31 Januari. Rumus yang dipakai di setiap tahap selalu sama:

```
Saldo awal + Tambahan - Pemakaian (atau keluar) = Saldo akhir
```

### Kalau ada barang dalam proses

Di dunia nyata, di akhir bulan sebagian lilin mungkin belum selesai. Perhatikan **ilustrasi terpisah** ini: bahan langsung dipakai Rp 32.000.000, upah Rp 9.000.000, overhead pabrik Rp 3.000.000, tidak ada WIP awal, dan WIP akhir Rp 4.000.000.

| Pos | Jumlah (Rp) |
|---|---|
| Barang dalam proses awal | 0 |
| Bahan langsung | 32.000.000 |
| Tenaga kerja langsung | 9.000.000 |
| Overhead pabrik | 3.000.000 |
| Total biaya yang ditangani | 44.000.000 |
| Dikurangi barang dalam proses akhir | (4.000.000) |
| **Biaya barang selesai diproduksi** | **40.000.000** |

Angka Rp 40.000.000 disebut **harga pokok produksi** (cost of goods manufactured). Jurnalnya:

```
Barang dalam proses          44.000.000
    Persediaan bahan baku                      32.000.000
    Upah produksi (kas atau utang upah)         9.000.000
    Overhead pabrik (akun penampung)            3.000.000

Persediaan barang jadi       40.000.000
    Barang dalam proses                        40.000.000
```

Lalu HPP dihitung dari barang jadi:

```
HPP = Barang jadi awal + Harga pokok produksi - Barang jadi akhir
```

### Penyederhanaan di bab 1

Di bab 1, penyusutan peralatan dan listrik diperlakukan sebagai beban bulan berjalan. Akuntansi biaya yang lengkap memasukkan bagian yang terkait produksi ke overhead, sehingga menempel pada lilin yang belum terjual dan baru menjadi beban saat terjual. Kamu akan merapikan alokasi overhead di C02. Untuk bab ini cukup pahami prinsipnya: **biaya produksi mengikuti barangnya**.

### Membaca aliran sebagai alat tanya

Persamaan aliran di atas juga bisa dipakai terbalik untuk mencari angka yang hilang. Kalau kamu tahu saldo awal, pembelian, dan hasil hitung fisik akhir, pemakaian bisa dihitung. Kalau pemakaian menurut resep sudah diketahui, saldo akhir yang seharusnya ada bisa diperkirakan, lalu dibandingkan dengan isi gudang. Empat angka, satu di antaranya selalu bisa diturunkan dari tiga lainnya. Masalah muncul ketika keempatnya dicatat secara terpisah dan tidak saling cocok, dan justru ketidakcocokan itu informasi yang kamu cari.

## 7.3 Apa yang Termasuk Biaya Persediaan

Biaya persediaan bukan hanya harga di nota. Ia mencakup semua biaya yang perlu untuk membawa barang ke tempat dan kondisi sekarang:

- **Biaya pembelian**: harga beli dikurangi potongan dagang, ditambah ongkos angkut masuk (freight-in), bea, dan pajak yang tidak bisa dikreditkan (cek aturan terbaru).
- **Biaya konversi**: upah langsung dan overhead produksi.
- **Biaya lain** yang perlu untuk membawa barang ke kondisinya.

Yang **tidak** termasuk: pemborosan tidak wajar (misalnya satu panci parafin gosong karena lalai), biaya penyimpanan setelah barang jadi (kecuali memang bagian proses), biaya administrasi umum, dan biaya penjualan.

Contoh (angka ilustrasi). Beli parafin Rp 6.600.000, ongkos angkut Rp 150.000. Biaya persediaan Rp 6.750.000. Kalau ongkos angkut dibebankan langsung sebagai beban, HPP tiap kilogram terlihat lebih murah dari seharusnya dan harga jual bisa terlalu rendah.

### Retur dan potongan pembelian

Tidak semua barang yang datang diterima. Parafin bisa kotor, sumbu bisa salah ukuran. Barang yang dikembalikan atau harga yang dikurangi oleh supplier menurunkan biaya persediaan, bukan menjadi pendapatan. Contoh (ilustrasi terpisah): dari pembelian tempo, barang senilai Rp 500.000 dikembalikan.

```
Utang usaha                    500.000
    Persediaan bahan baku                        500.000
```

Potongan tunai dari supplier karena bayar cepat diperlakukan sejalan: mengurangi biaya persediaan. Misalnya faktur Rp 10.000.000 bersyarat 2/10, n/30 dibayar dalam masa potongan:

```
Utang usaha                  10.000.000
    Kas                                        9.800.000
    Persediaan bahan baku                        200.000
```

Kalau bahannya sudah terpakai atau terjual, sebagian potongan semestinya mengurangi HPP. Untuk jumlah kecil, banyak usaha menyederhanakannya, asalkan konsisten. Ingat hitungan bab 6: melewatkan potongan 2/10 setara bunga tahunan sekitar 37%, jadi sebagai pembeli, mengambil potongan sering kali layak bila kasnya ada.

Retur yang benar membutuhkan bukti: catatan kondisi barang saat diterima, foto bila perlu, dan persetujuan supplier. Tanpa pemeriksaan saat penerimaan, kerusakan baru ketahuan ketika produksi, dan sulit diklaim.

### Cacat normal dan cacat tidak wajar

Produksi lilin bisa menghasilkan sisa: retak, lubang udara, atau pewarnaan gagal. **Sisa normal** yang memang bagian proses ditanggung oleh unit bagus yang selesai. **Kehilangan tidak wajar** dibebankan langsung sebagai beban, supaya terlihat.

Contoh satu batch ilustrasi untuk 1.000 lilin:

| Komponen | Jumlah (Rp) |
|---|---|
| Parafin 100 kg x 22.000 | 2.200.000 |
| Sumbu 1.000 x 150 | 150.000 |
| Pewarna 0,5 kg x 200.000 | 100.000 |
| Kemasan 1.000 x 300 | 300.000 |
| Upah langsung | 600.000 |
| Overhead yang dialokasikan | 250.000 |
| **Total** | **3.600.000** |

Kalau semua 1.000 lilin bagus, biaya per unit Rp 3.600. Kalau 40 lilin rusak dan itu wajar menurut pengalaman, biaya per unit bagus menjadi Rp 3.600.000 / 960 = Rp 3.750. Selisih Rp 150 per lilin itu nyata, dan hilang kalau kamu membagi dengan 1.000.

Kalau kali ini ada 100 lilin rusak, yaitu 60 di atas sisa normal, biaya 60 unit kelebihan itu (60 x Rp 3.750 = Rp 225.000) dicatat sebagai beban kerugian produksi. Jangan disembunyikan di biaya produk bagus. Angka kerugian yang terpisah memancing pertanyaan yang berguna: apa yang salah pada batch itu? Suhu? Cetakan? Bahan baru? Orang baru tanpa panduan?

Catatan: bahan sisa yang bisa dilebur ulang punya nilai. Catat nilainya sebagai pengurang biaya atau sebagai persediaan bahan kembali, asal metodenya konsisten.

### Membagi overhead ke produk

Bahan dan upah langsung bisa ditelusuri ke produk. Overhead tidak, sehingga harus **dialokasikan** memakai suatu dasar, dan pilihan dasarnya mengubah biaya per produk. Contoh (ilustrasi terpisah): overhead sebulan Rp 1.500.000, dengan dua produk.

| Produk | Unit | Parafin dipakai (kg) |
|---|---|---|
| Lilin kecil | 2.400 | 120 |
| Lilin besar | 600 | 180 |

| Dasar alokasi | Lilin kecil (Rp per unit) | Lilin besar (Rp per unit) |
|---|---|---|
| Jumlah unit (Rp 500 per unit) | 500 | 500 |
| Berat parafin (Rp 5.000 per kg) | 250 | 1.500 |

Total yang dibagikan sama, Rp 1.500.000, tetapi gambaran untung per produk sangat berbeda. Kalau dibagi rata per unit, lilin besar tampak lebih murah daripada kenyataannya, dan lilin kecil tampak lebih mahal. Harga bisa terlalu rendah untuk yang satu dan terlalu tinggi untuk yang lain.

Tidak ada dasar yang sempurna. Pilih yang paling mendekati penyebab biaya: kalau overhead didominasi gas untuk melelehkan, berat bahan masuk akal. Kalau didominasi waktu memasang cetakan, jumlah batch mungkin lebih tepat. C02 membahasnya lebih dalam lewat activity-based costing. Yang penting sekarang: tulis dasar yang kamu pakai dan pakai konsisten.

## 7.4 Menentukan Harga: FIFO dan Rata-rata

### Masalahnya

Harga parafin bisa berubah antar pembelian. Di gudang, parafin dari pembelian lama dan baru bercampur. Ketika 350 kg dipakai, harga yang mana yang menjadi biaya?

Jawabannya adalah asumsi aliran biaya. Asumsi ini tidak harus sama dengan aliran fisik barang. Kamu boleh secara fisik mengambil karung mana saja, lalu menghitung biayanya dengan metode yang dipilih secara konsisten.

### Data contoh

**Ilustrasi terpisah** untuk sebulan contoh, parafin (harga karangan, bukan harga pasar):

| Tanggal | Peristiwa | Kg | Harga per kg (Rp) | Nilai (Rp) |
|---|---|---|---|---|
| 1 | Saldo awal | 200 | 20.000 | 4.000.000 |
| 5 | Beli | 300 | 22.000 | 6.600.000 |
| 10 | Pakai | 350 | ? | ? |
| 18 | Beli | 400 | 23.000 | 9.200.000 |
| 25 | Pakai | 420 | ? | ? |

Total tersedia: 900 kg senilai Rp 19.800.000. Total dipakai 770 kg. Sisa 130 kg. Apa pun metodenya:

```
Biaya dipakai + Nilai sisa = 19.800.000
```

Metode hanya menentukan **pembagian** total itu antara yang dipakai dan yang tersisa.

### FIFO: masuk pertama, keluar pertama

**FIFO** (first in, first out) menganggap barang yang paling lama masuk, paling dulu keluar.

Pemakaian tanggal 10, sebanyak 350 kg:

```
200 kg x 20.000 = 4.000.000
150 kg x 22.000 = 3.300.000
Jumlah            7.300.000
```

Sisa setelah itu: 150 kg @22.000. Pemakaian tanggal 25, 420 kg:

```
150 kg x 22.000 = 3.300.000
270 kg x 23.000 = 6.210.000
Jumlah            9.510.000
```

Sisa akhir: 130 kg @23.000 = Rp 2.990.000. Total dipakai Rp 16.810.000.

### Rata-rata bergerak

Pada **rata-rata bergerak** (moving average), setiap pembelian menghasilkan harga rata-rata baru. Pemakaian memakai rata-rata saat itu.

Setelah pembelian tanggal 5: (4.000.000 + 6.600.000) / 500 kg = Rp 21.200 per kg. Pemakaian 350 kg = Rp 7.420.000. Sisa 150 kg = Rp 3.180.000.

Setelah pembelian tanggal 18: (3.180.000 + 9.200.000) / 550 kg = sekitar Rp 22.509 per kg. Pemakaian 420 kg = sekitar Rp 9.453.818. Sisa 130 kg = sekitar Rp 2.926.182.

Total dipakai sekitar Rp 16.873.818.

### Rata-rata tertimbang periodik

Kalau harga rata-rata baru dihitung di akhir periode:

```
Rata-rata = 19.800.000 / 900 kg = 22.000 per kg
Dipakai   = 770 x 22.000 = 16.940.000
Sisa      = 130 x 22.000 =  2.860.000
```

### Bagaimana dengan LIFO

**LIFO** (last in, first out) menganggap barang terbaru keluar dulu. Metode ini diperbolehkan dalam standar Amerika (US GAAP), tetapi **tidak** diperbolehkan dalam IFRS, dan standar akuntansi Indonesia sejalan dengan itu untuk persediaan. Kamu perlu mengenalnya karena muncul di buku teks dan laporan perusahaan Amerika. Untuk data di atas (secara perpetual), LIFO menghasilkan biaya dipakai Rp 17.200.000 dan sisa Rp 2.600.000.

### Perbandingan

| Metode | Biaya dipakai (Rp) | Nilai sisa (Rp) |
|---|---|---|
| FIFO | 16.810.000 | 2.990.000 |
| Rata-rata bergerak | 16.873.818 | 2.926.182 |
| Rata-rata periodik | 16.940.000 | 2.860.000 |
| LIFO (pembanding) | 17.200.000 | 2.600.000 |

Misalkan semua bahan itu dipakai pada produk yang terjual dengan pendapatan Rp 26.950.000 (770 kg x Rp 35.000, angka ilustrasi, hanya komponen bahan yang dihitung):

| Metode | Pendapatan (Rp) | Biaya bahan (Rp) | Sisa sebelum biaya lain (Rp) |
|---|---|---|---|
| FIFO | 26.950.000 | 16.810.000 | 10.140.000 |
| Rata-rata bergerak | 26.950.000 | 16.873.818 | 10.076.182 |
| Rata-rata periodik | 26.950.000 | 16.940.000 | 10.010.000 |

Ketika harga **naik**, FIFO menghasilkan biaya lebih rendah, laba lebih tinggi, dan nilai persediaan lebih dekat ke harga terkini. Ketika harga turun, arahnya berbalik. Perbedaan metode tidak mengubah satu rupiah pun kas yang dibayar ke supplier. Ia mengubah **kapan** biaya diakui.

Hati-hati: laba FIFO yang lebih tinggi saat harga naik sebagian merupakan "laba dari menyimpan stok lama". Untuk mengganti stok, kamu harus membeli dengan harga baru. Jadi saat menetapkan harga jual, pertimbangkan **biaya pengganti** terkini, bukan hanya biaya historis.

### Memilih metode

- **FIFO** cocok bila barang punya masa simpan atau kamu ingin nilai neraca mendekati harga sekarang. Butuh pencatatan lapisan harga.
- **Rata-rata** cocok bila barang bercampur dan sulit dipisahkan, misalnya parafin cair. Lebih sederhana dan meredam gejolak.
- Pilih satu, pakai konsisten. Ganti metode hanya dengan alasan kuat, dan catat dampaknya (standar mengatur caranya).
- Untuk barang unik bernilai tinggi, ada metode **identifikasi khusus** (specific identification): biaya tiap barang dilacak satu per satu. Tidak cocok untuk lilin massal.

Perlakuan pajak atas metode persediaan bisa membatasi pilihan, jadi cek aturan terbaru atau tanya konsultan pajak.

### Kartu stok

**Kartu stok** (stock card) adalah buku pembantu persediaan, satu per jenis barang. Kolomnya: tanggal, keterangan, masuk, keluar, saldo, dan harga. Contoh FIFO:

| Tgl | Masuk (kg @ harga) | Keluar (kg @ harga) | Saldo lapisan |
|---|---|---|---|
| 1 | | | 200@20.000 |
| 5 | 300@22.000 | | 200@20.000, 300@22.000 |
| 10 | | 200@20.000 dan 150@22.000 | 150@22.000 |
| 18 | 400@23.000 | | 150@22.000, 400@23.000 |
| 25 | | 150@22.000 dan 270@23.000 | 130@23.000 |

Bagi orang sistem informasi, ini mudah diotomatisasi dengan antrean lapisan harga. Namun kartu stok tetap tidak bisa lebih benar daripada input yang dicatat di gudang.

## 7.5 Perpetual versus Periodik

### Dua cara mengetahui stok

Pada **sistem perpetual**, setiap masuk dan keluar dicatat saat terjadi, sehingga saldo dan HPP selalu tersedia. Pada **sistem periodik**, pembelian dicatat, tetapi pemakaian tidak dicatat harian. HPP dihitung di akhir periode dari hitung fisik:

```
HPP = Persediaan awal + Pembelian - Persediaan akhir (hasil hitung fisik)
```

| Aspek | Perpetual | Periodik |
|---|---|---|
| Saldo stok | Selalu tersedia di catatan | Hanya setelah hitung fisik |
| HPP | Dicatat setiap penjualan atau pemakaian | Dihitung di akhir periode |
| Kehilangan | Terlihat saat hitung fisik dibandingkan catatan | Tersembunyi di dalam HPP |
| Beban kerja | Lebih tinggi, butuh disiplin | Ringan, tetapi informasi sedikit |

Kelemahan besar sistem periodik ada di baris "kehilangan": parafin yang tumpah atau dicuri otomatis "menjadi" HPP, dan kamu tidak pernah tahu. Untuk bahan bernilai besar dan mudah hilang, perpetual walau sederhana jauh lebih berguna. Catatan perpetual dalam bentuk buku gudang (bahan keluar berapa, untuk batch apa, oleh siapa) sudah cukup untuk awal.

Di toko dengan sistem periodik, pembelian sering ditampung di akun **Pembelian** dan baru dipindahkan di akhir periode. Perpetual langsung memakai akun persediaan seperti contoh Pelita Jaya.

### Memperkirakan stok dengan metode laba kotor

Kadang stok perlu diperkirakan tanpa hitung fisik, misalnya untuk laporan sementara atau setelah gudang terbakar. **Metode laba kotor** (gross profit method) memakai margin historis. Contoh (ilustrasi terpisah): persediaan awal Rp 20.000.000, pembelian Rp 50.000.000, penjualan Rp 80.000.000, margin kotor biasanya 30%.

| Langkah | Jumlah (Rp) |
|---|---|
| Barang tersedia (20 juta + 50 juta) | 70.000.000 |
| Perkiraan HPP (70% x 80 juta) | (56.000.000) |
| **Perkiraan persediaan akhir** | **14.000.000** |

Kalau hitung fisik kemudian menunjukkan Rp 11.000.000, selisih Rp 3.000.000 perlu dijelaskan: margin berubah, ada kehilangan, atau ada catatan yang salah. Metode ini alat pemeriksa, bukan pengganti stok opname, karena ia mengandaikan margin masa lalu masih berlaku.

## 7.6 Ketika Nilai Turun

### Biaya atau nilai realisasi neto, mana yang lebih rendah

Persediaan tidak boleh dicatat lebih tinggi dari manfaat yang bisa diperoleh darinya. Dalam IFRS dan standar akuntansi Indonesia untuk entitas yang lebih besar, persediaan diukur sebesar **yang lebih rendah antara biaya dan nilai realisasi neto**.

**Nilai realisasi neto** (net realizable value, NRV) adalah perkiraan harga jual dikurangi perkiraan biaya menyelesaikan dan menjual. Standar sederhana untuk usaha kecil punya ketentuan sendiri mengenai penurunan nilai, jadi cek aturan terbaru.

Penyebab NRV turun: barang rusak, warna pudar, kemasan penyok, model tidak lagi diminati, harga pasar turun, atau biaya penyelesaian naik.

### Contoh

Satu batch lilin warna tertentu (ilustrasi terpisah): 1.000 unit, biaya Rp 3.600 per unit. Karena warnanya memudar, hanya bisa dijual Rp 3.500 dengan biaya penjualan Rp 300.

```
NRV  = 3.500 - 300 = 3.200 per unit
Turun = (3.600 - 3.200) x 1.000 = 400.000
```

Jurnal:

```
Beban penurunan nilai persediaan     400.000
    Persediaan barang jadi (atau cadangan)          400.000
```

Penurunan dinilai **per barang atau kelompok sejenis**, bukan dijumlahkan seluruh gudang. Kalau dijumlahkan, kerugian di satu barang tertutup untung di barang lain, dan masalahnya tak terlihat.

Bahan baku yang dipakai membuat produk biasanya tidak diturunkan nilainya selama produk jadinya masih akan dijual di atas biaya.

Bila NRV naik lagi, IFRS memperbolehkan pemulihan penurunan, maksimal sampai biaya semula.

### Kasus nyata: persediaan yang menumpuk

Pada 2001, Cisco Systems, perusahaan perangkat jaringan asal Amerika, membebankan penurunan nilai persediaan sekitar US$2 miliar lebih setelah permintaan turun tajam dan stok komponen terlanjur besar. Pelajarannya bukan bahwa persediaan itu jahat, melainkan bahwa stok besar adalah taruhan atas permintaan masa depan. Kalau taruhannya salah, kerugiannya nyata, dan baru tercatat ketika diakui.

Kasus Indonesia yang sering dibahas: Kimia Farma pada laporan 2001 menyajikan laba terlalu tinggi, salah satunya karena nilai persediaan terlalu tinggi, lalu menyajikan kembali laporannya setelah pemeriksaan. Untuk rincian, baca dokumen resmi regulator dan perusahaan.

## 7.7 Stok Opname dan Pengendalian

### Hitung fisik

**Stok opname** (physical count) adalah menghitung barang yang benar-benar ada. Dilakukan sekurang-kurangnya setahun sekali, dan untuk usaha kecil sebaiknya bulanan.

Langkah yang rapi:

1. Tentukan waktu, idealnya saat produksi dan pengiriman berhenti.
2. Siapkan lembar hitung bernomor, tanpa mencantumkan angka catatan supaya hitungnya jujur (blind count).
3. Dua orang: satu menghitung atau menimbang, satu mencatat.
4. Tandai barang yang sudah dihitung.
5. Pisahkan barang rusak, barang titipan, dan barang milik orang lain.
6. Bandingkan dengan catatan, lalu hitung ulang yang selisihnya besar.
7. Cari penyebab, baru sesuaikan.

### Selisih

Misalnya catatan parafin 150 kg, hasil timbang 138 kg (ilustrasi terpisah). Selisih 12 kg x Rp 22.000 = Rp 264.000.

```
Beban selisih persediaan          264.000
    Persediaan bahan baku                          264.000
```

Penyebab yang perlu diperiksa: pemakaian lupa dicatat, takaran lebih boros dari standar, tumpah atau susut karena pemanasan, timbangan tidak akurat, salah satuan (karung dan kilogram tercampur), barang diterima kurang dari nota, atau diambil tanpa izin.

Angka selisih sendiri tidak membuktikan pencurian. Ia memberi tahu bahwa catatan dan kenyataan berbeda, dan kamu harus mencari mengapa.

### Kepemilikan: barang mana yang dihitung

Yang dihitung adalah barang yang **dikuasai dan milik usaha**, bukan sekadar yang berada di gudang.

- **Barang dalam perjalanan** (goods in transit): tergantung syarat pengiriman. Pada syarat *FOB shipping point*, barang sudah milik pembeli saat diserahkan ke pengangkut. Pada *FOB destination*, baru milik pembeli saat tiba.
- **Barang konsinyasi** (consignment): barang yang dititipkan di toko lain tetap milik pengirim sampai terjual. Toko penerima tidak mencatatnya sebagai persediaan. Ingat soal C2 di bab 1.
- **Barang pelanggan** yang dititip untuk diproses bukan milikmu.

### Pengendalian persediaan

Prinsipnya sama dengan kas di bab 6:

- Pemisahan tugas: yang menerima barang, mencatat, dan memeriksa sebaiknya tidak satu orang.
- Barang masuk diperiksa (jumlah dan kondisi) sebelum tanda terima diparaf.
- Barang keluar dengan catatan: untuk apa, batch berapa, oleh siapa.
- Gudang tertata dengan label, dan akses terbatas untuk bahan bernilai tinggi.
- Cocokkan penjualan dengan pengurangan stok. Barang keluar tanpa penjualan tercatat adalah pertanyaan.

### Persediaan yang tidak pernah ada

Kisah klasik dari Amerika: pada 1938 perusahaan obat McKesson & Robbins terbongkar melaporkan persediaan dan piutang fiktif dalam jumlah besar. Kasus itu mendorong auditor diwajibkan untuk mengamati penghitungan fisik persediaan dan mengonfirmasi piutang. Pelajarannya sama dengan Wirecard di bab 6: angka di catatan harus bisa dibuktikan di dunia nyata.

### Menata gudang agar catatannya mungkin benar

Catatan sebaik apa pun akan gagal di gudang yang berantakan. Beberapa kebiasaan sederhana:

- Setiap barang punya **tempat tetap** yang diberi label berisi nama dan satuan.
- Barang datang diberi **tanggal terima**, sehingga yang lama mudah diambil lebih dulu. Untuk barang yang punya tanggal kedaluwarsa, ambil yang paling cepat kedaluwarsa dulu, disebut *FEFO* (first expired, first out).
- Ada area terpisah untuk barang rusak, barang retur, dan barang titipan, supaya tidak ikut terhitung atau terpakai.
- Barang keluar gudang selalu lewat satu lembar **permintaan bahan**: tanggal, nomor batch, jenis, jumlah, dan paraf.
- Parafin, pewangi, dan bahan lain yang bisa terbakar disimpan jauh dari sumber panas. Untuk ketentuan keselamatan kerja dan penyimpanan, cek aturan terbaru dan lembar data keselamatan dari supplier.

### Alur dokumen dari pesan sampai jual

| Tahap | Dokumen | Yang diperiksa |
|---|---|---|
| Pesan bahan | Catatan pesanan | Jumlah, harga, jadwal |
| Terima bahan | Tanda terima | Jumlah dan kondisi |
| Tagihan supplier | Faktur atau nota | Cocok dengan pesanan dan penerimaan |
| Produksi | Lembar batch dan permintaan bahan | Takaran, hasil bagus, rusak |
| Simpan barang jadi | Kartu stok barang jadi | Jumlah dan lokasi |
| Kirim | Surat jalan bernomor | Cocok dengan faktur penjualan |

Tiga dokumen pertama adalah pencocokan tiga arah dari bab 6. Lembar batch adalah sumber paling berharga: ia menghubungkan bahan, hasil, dan biaya. Cukup selembar kertas per batch pada awalnya.

### Mendelegasikan tanpa kehilangan kendali

Kamu sudah biasa membagi tugas. Untuk stok, tetapkan dengan jelas siapa yang mencatat bahan keluar, siapa yang menghitung fisik, dan siapa yang menindaklanjuti selisih. Penghitung sebaiknya bukan satu-satunya pencatat. Tugas pemilik atau penerus adalah melihat ringkasan mingguan: stok kelompok A, pemakaian dibanding resep, sisa rusak, dan barang yang mendekati titik pesan ulang. Empat angka itu bisa dibaca dalam sepuluh menit.

Sebelum membuat aplikasi, jalankan lembar kertas atau spreadsheet selama satu atau dua bulan. Kamu akan menemukan bahwa masalah utamanya sering bukan perangkat lunak, melainkan satuan yang tidak konsisten ("satu karung" untuk berat berapa?), dan kebiasaan mengambil bahan tanpa mencatat.

### Persediaan di software dan media

Perusahaan software atau media biasanya tidak punya gudang, tetapi ada hal yang mirip: proyek yang sudah dikerjakan tetapi belum ditagih, lisensi atau perangkat yang dibeli untuk dijual lagi, dan konten yang sedang diproduksi. Perlakuannya tidak otomatis sama dengan persediaan pabrik, karena tergantung siapa yang menguasai hasilnya dan jenis kontraknya (lihat bab 5, dan bab 8 untuk aset takberwujud). Prinsip yang bisa dibawa tetap berlaku: tahu apa yang sedang "tertanam", berapa nilainya, dan sejak kapan diam.

### Rutinitas akhir bulan

Supaya persediaan di laporan bisa dipercaya, lakukan urutan ini setiap akhir bulan:

1. Pastikan semua penerimaan bahan sudah dicatat, termasuk yang notanya belum datang.
2. Pastikan semua lembar batch dan surat jalan masuk ke kartu stok.
3. Hitung fisik barang kelompok A, dan sebagian barang lain bergiliran.
4. Bandingkan dengan catatan, cari penyebab selisih, lalu jurnalkan.
5. Tandai barang rusak atau lama tidak bergerak, dan nilai apakah NRV masih di atas biaya.
6. Hitung HPP dan bandingkan margin kotor dengan bulan sebelumnya.

Butir 1 disebut masalah **pisah batas** (cut-off): transaksi di sekitar tanggal tutup buku harus jatuh di periode yang benar. Barang yang sudah diterima dan dihitung tanggal 31 tetapi utangnya baru dicatat bulan depan membuat persediaan naik tanpa utang, sehingga HPP terlalu rendah. Sebaliknya, barang yang sudah dikirim dan diakui sebagai penjualan tetapi masih ikut dihitung di gudang membuat HPP terlalu rendah juga. Cek beberapa dokumen terakhir sebelum dan sesudah tanggal tutup.

Butir 6 adalah detektor sederhana. Kalau margin kotor turun tanpa kenaikan harga bahan yang kamu ketahui, periksa pemakaian, sisa rusak, hitung fisik, dan harga jual yang diberikan. Kalau margin naik mendadak, jangan langsung senang: mungkin persediaan akhir salah hitung.

Simpan lembar hitung, kartu stok, dan jurnal penyesuaian setiap bulan dalam satu folder. Enam bulan data yang rapi sudah cukup untuk melihat pola musiman, pemakaian bahan yang sebenarnya, dan barang mana yang sebaiknya tidak diproduksi lagi.

## 7.8 Kesalahan Persediaan dan Efeknya

Karena HPP = awal + pembelian - akhir, salah hitung persediaan akhir langsung mengubah laba.

Kalau persediaan akhir **terlalu tinggi** Rp 2.000.000, HPP terlalu rendah Rp 2.000.000, laba terlalu tinggi Rp 2.000.000. Di periode berikutnya, persediaan awal terlalu tinggi, HPP terlalu tinggi, laba terlalu rendah Rp 2.000.000.

| Kesalahan persediaan akhir | Laba periode ini | Aset periode ini | Laba periode berikut |
|---|---|---|---|
| Terlalu tinggi | Terlalu tinggi | Terlalu tinggi | Terlalu rendah |
| Terlalu rendah | Terlalu rendah | Terlalu rendah | Terlalu tinggi |

Dalam dua periode, efeknya saling menghapus dalam total, tetapi masing-masing periode salah, dan keputusan yang diambil di antaranya (pinjaman, prive, harga) sudah telanjur memakai angka keliru. Karena sifatnya begini, persediaan adalah tempat favorit untuk mempercantik laba.

## 7.9 Mengukur: Perputaran Persediaan

### Rumus

```
Perputaran persediaan = HPP / Rata-rata persediaan
Hari persediaan (DIO) = Rata-rata persediaan / HPP x jumlah hari
```

**DIO** (days inventory outstanding) menunjukkan rata-rata berapa hari barang diam sebelum keluar.

Untuk Januari Pelita Jaya: persediaan total awal Rp 45.000.000, akhir Rp 41.000.000, rata-rata Rp 43.000.000. HPP Rp 43.000.000. Perputaran 1,0 kali per bulan, DIO 31 hari.

Lebih informatif kalau dipecah:

| Jenis | Rata-rata (Rp) | Pemakaian atau keluar (Rp) | Hari |
|---|---|---|---|
| Bahan baku | 24.000.000 | 32.000.000 | sekitar 23 |
| Barang jadi | 19.000.000 | 43.000.000 | sekitar 14 |

Angka sebulan bisa dipengaruhi musim, misalnya permintaan menjelang hari raya, jadi bandingkan dengan bulan yang sama di tahun lalu kalau sudah punya data. Perputaran tinggi tidak selalu baik: bisa berarti stok terlalu tipis dan sering kehabisan.

### Siklus konversi kas

Gabungkan dengan bab 6. Uang keluar untuk bahan, lalu bahan diam di gudang (hari persediaan), lalu menjadi piutang (hari tagih), dikurangi hari kamu menunda bayar supplier (hari utang). Hasilnya **siklus konversi kas** (cash conversion cycle), berapa lama uang terkunci. Kamu akan mengolahnya di C02 dan C03.

### Membaca persediaan seperti seorang pemilik

Saat menerima laporan bulanan, jangan berhenti di angka total persediaan. Ajukan pertanyaan berikut.

- **Apakah persediaan naik lebih cepat daripada penjualan?** Kalau penjualan naik 5% tetapi persediaan naik 40%, ada stok yang menumpuk, produksi yang tidak mengikuti permintaan, atau persiapan musim ramai. Ketiganya butuh tindakan yang berbeda.
- **Jenis mana yang berubah?** Bahan baku menumpuk berbeda artinya dengan barang jadi menumpuk. Yang pertama soal pembelian, yang kedua soal penjualan atau perencanaan produksi. Barang dalam proses yang membengkak sering berarti ada hambatan di salah satu tahap.
- **Berapa yang sudah lama tidak bergerak?** Buat daftar barang tanpa pergerakan lebih dari tiga bulan. Perlakukan seperti daftar umur piutang di bab 6.
- **Apakah margin kotor konsisten?** Margin yang bergeser tanpa alasan adalah pintu masuk ke kesalahan hitung, pemborosan, atau perubahan harga.
- **Siapa yang menghitung, dan kapan terakhir kali?** Angka yang tidak pernah diverifikasi adalah perkiraan, berapa pun rapinya tabelnya.

Bank atau calon mitra juga akan membaca persediaanmu dengan curiga yang sehat, karena nilai stok sulit diverifikasi dari luar. Stok opname yang tercatat rutin membuat angkamu jauh lebih meyakinkan. Untuk penerus usaha, daftar persediaan juga jawaban atas pertanyaan penting: berapa uang keluarga yang sebenarnya sedang berbentuk barang, dan berapa di antaranya yang masih bisa kembali menjadi uang.

## 7.10 Mengelola Jumlah Stok

### Titik pemesanan ulang

**Titik pemesanan ulang** (reorder point, ROP) adalah saldo yang memicu pesanan baru:

```
ROP = (pemakaian harian x waktu tunggu) + stok pengaman
```

Contoh (ilustrasi): pemakaian 30 kg parafin per hari, supplier butuh 7 hari, stok pengaman 90 kg.

```
ROP = 30 x 7 + 90 = 300 kg
```

Saat stok menyentuh 300 kg, pesan. **Waktu tunggu** (lead time) dan **stok pengaman** (safety stock) biasanya hanya diketahui oleh orang yang lama mengurusnya. Itu sebabnya menanyakannya sekarang penting. C07 Operations Management membahas ukuran pesanan ekonomis (EOQ) dan variasi permintaan lebih dalam.

### Klasifikasi ABC

Tidak semua barang perlu perhatian yang sama. **Analisis ABC** mengelompokkan barang menurut nilai pemakaiannya:

| Kelompok | Ciri | Perlakuan |
|---|---|---|
| A | Sedikit jenis, sebagian besar nilai (mungkin parafin) | Catat detail, hitung mingguan |
| B | Menengah | Hitung bulanan |
| C | Banyak jenis, nilai kecil | Catat sederhana, hitung berkala |

Jangan habiskan waktu menghitung karet gelang satu per satu, sementara drum parafin tidak pernah ditimbang.

### Resep sebagai dasar stok

Takaran per batch, yang sering disebut **bill of materials** (BOM) atau daftar bahan, menghubungkan produksi dengan stok. Kalau resep 100 kg parafin per 1.000 lilin dan minggu ini dibuat 3.000 lilin, pemakaian seharusnya 300 kg. Jika catatan menunjukkan 340 kg, ada 40 kg yang harus dijelaskan. Tanpa resep tertulis, tidak ada pembanding. Di usaha keluarga, resep sering hanya ada di kepala satu orang, jadi mendokumentasikannya adalah perlindungan usaha sekaligus dasar pengendalian biaya.

## 7.11 Contoh Terpadu: Satu Bulan Persediaan

Contoh ini menyatukan hampir semua konsep. Semuanya **ilustrasi terpisah**: usaha fiktif dengan angka karangan, bukan data Januari Pelita Jaya.

### Data

- Bahan baku awal Rp 5.000.000.
- Barang jadi awal 500 lilin, biaya Rp 4.000 per unit (Rp 2.000.000).
- Membeli bahan tempo Rp 10.000.000, ongkos angkut tunai Rp 200.000.
- Retur bahan ke supplier Rp 500.000.
- Bahan dipakai produksi Rp 9.000.000, upah langsung Rp 3.000.000, overhead Rp 1.500.000.
- Barang dalam proses awal nol, akhir Rp 900.000.
- Hasil produksi 3.360 lilin bagus.
- Terjual 3.000 lilin seharga Rp 5.500, metode FIFO.
- Hasil opname bahan baku Rp 5.550.000.

### Jurnal

```
Persediaan bahan baku        10.000.000
    Utang usaha                                10.000.000

Persediaan bahan baku           200.000
    Kas                                           200.000

Utang usaha                     500.000
    Persediaan bahan baku                         500.000

Barang dalam proses          13.500.000
    Persediaan bahan baku                       9.000.000
    Kas                                         3.000.000
    Overhead pabrik                             1.500.000

Persediaan barang jadi       12.600.000
    Barang dalam proses                        12.600.000

Kas                          16.500.000
    Penjualan                                  16.500.000

Harga pokok penjualan        11.375.000
    Persediaan barang jadi                     11.375.000
```

Penjualan dianggap tunai supaya sederhana.

### Hitungan pendukung

Harga pokok produksi:

```
9.000.000 + 3.000.000 + 1.500.000 - 900.000 = 12.600.000
Per unit bagus: 12.600.000 / 3.360 = 3.750
```

HPP secara FIFO, 3.000 lilin terdiri dari stok awal dulu:

```
500 unit x 4.000     = 2.000.000
2.500 unit x 3.750   = 9.375.000
Total                 11.375.000
```

Sisa barang jadi: 860 unit x 3.750 = Rp 3.225.000.

Bahan baku menurut catatan: 5.000.000 + 10.000.000 + 200.000 - 500.000 - 9.000.000 = 5.700.000. Hasil opname 5.550.000, selisih 150.000:

```
Beban selisih persediaan        150.000
    Persediaan bahan baku                         150.000
```

### Hasil

| Pos | Jumlah (Rp) |
|---|---|
| Penjualan | 16.500.000 |
| Harga pokok penjualan | (11.375.000) |
| **Laba kotor** | **5.125.000** |
| Beban selisih persediaan | (150.000) |
| **Sisa sebelum beban lain** | **4.975.000** |

Di neraca: bahan baku Rp 5.550.000, barang dalam proses Rp 900.000, barang jadi Rp 3.225.000, total persediaan Rp 9.675.000.

Margin kotor sekitar 31%. Perhatikan juga kasnya: penjualan memasukkan Rp 16.500.000, sedangkan yang keluar di transaksi ini hanya angkut dan upah, Rp 3.200.000. Utang supplier Rp 9.500.000 belum dibayar dan overhead diasumsikan sudah dibayar atau terutang lewat akun penampungnya. Jadi kas yang tampak longgar masih punya janji di belakangnya.

Cara memeriksa pekerjaanmu: jumlah bahan awal dan pembelian neto harus sama dengan bahan dipakai, ditambah selisih, ditambah sisa akhir. 5.000.000 + 10.000.000 + 200.000 - 500.000 = 14.700.000, sama dengan 9.000.000 + 150.000 + 5.550.000.

## 7.12 Studi Kasus

### Kasus 1: Harga bahan naik (fiktif, angka ilustrasi)

Lilin Kencana, usaha fiktif, menjual lilin Rp 5.000 per unit. Biaya per unit bagus Rp 3.750 (dari batch contoh di 7.3), margin 25%. Harga parafin naik 20%.

```
Biaya parafin baru  = 2.200.000 x 1,2 = 2.640.000
Total batch baru    = 3.600.000 + 440.000 = 4.040.000
Biaya per unit      = 4.040.000 / 960 = sekitar 4.208
Margin di 5.000     = sekitar 15,8%
```

Margin turun dari 25% menjadi sekitar 16% hanya karena satu bahan. Untuk mempertahankan 25%:

```
Harga = 4.208 / (1 - 0,25) = sekitar 5.611
```

Pilihan: naikkan harga (seluruhnya atau bertahap), kurangi sisa (turunkan cacat dari 40 menjadi 20 per batch), cari supplier atau syarat lain, ubah ukuran produk secara jujur, atau menerima margin lebih rendah untuk sementara. Perhatikan juga stok lama: kalau masih ada parafin yang dibeli dengan harga lama, laporan FIFO akan terlihat baik untuk beberapa minggu, lalu margin turun mendadak. Tetapkan harga dengan biaya pengganti.

### Kasus 2: Stok banyak, tetapi sering habis (fiktif)

Usaha fiktif Lilin Bintang punya persediaan Rp 80.000.000, tetapi dua minggu lalu produksi berhenti karena sumbu habis. Setelah dihitung, Rp 55.000.000 adalah lilin warna musim lalu dan kemasan lama. Sumbu yang paling sering dipakai justru tanpa batas pemesanan.

Masalahnya bukan jumlah total, melainkan **komposisi** dan **aturan**. Tindakan: kartu stok untuk barang A, ROP untuk sumbu dan parafin, obral atau lebur ulang barang lambat, serta penurunan nilai pada barang yang NRV-nya sudah di bawah biaya.

Pertanyaan diskusi: apa yang terjadi pada laba bulan ini bila barang lama diturunkan nilainya, dan apa yang terjadi pada kasnya?

## 7.13 Kesalahan Umum

**1. Membebankan pembelian bahan saat dibeli.** Bahan di gudang adalah aset.

**2. Lupa ongkos angkut dan biaya lain** sehingga biaya per unit terlalu rendah.

**3. Memasukkan beban penjualan ke persediaan.** Ongkos kirim ke pelanggan bukan biaya persediaan.

**4. Membagi biaya dengan unit yang diproduksi, bukan unit bagus.**

**5. Menyembunyikan pemborosan tidak wajar** di biaya produk.

**6. Berganti-ganti metode** supaya laba terlihat bagus.

**7. Mengira FIFO berarti barang fisik harus keluar berurutan.** Itu asumsi biaya. Untuk barang yang bisa rusak, mengambil yang lama dulu tetap kebiasaan baik.

**8. Menghitung barang titipan sebagai milik sendiri,** atau lupa barang sendiri yang dititip di toko.

**9. Tidak pernah hitung fisik.** Catatan dan kenyataan melenceng tanpa disadari.

**10. Menilai stok dari jumlah, bukan kualitas dan perputaran.**

**11. Menyimpan takaran hanya di ingatan.** Tidak ada standar untuk dibandingkan.

## Rangkuman

- Persediaan pabrik terdiri dari bahan baku, barang dalam proses, dan barang jadi. Biaya mengikuti barang sampai menjadi HPP.
- Biaya persediaan mencakup pembelian, angkut masuk, dan biaya konversi. Biaya penjualan dan pemborosan tidak wajar tidak ikut.
- FIFO dan rata-rata membagi biaya tersedia secara berbeda. LIFO tidak diperbolehkan dalam IFRS.
- Perpetual membuat kehilangan terlihat, periodik menyembunyikannya di HPP.
- Persediaan tidak boleh dicatat di atas NRV (menurut IFRS dan standar Indonesia untuk entitas lebih besar).
- Stok opname dan pengendalian menjaga catatan tetap jujur.
- Kesalahan persediaan akhir membalik arah di periode berikut.
- Perputaran, hari persediaan, ROP, dan ABC membantu memutuskan jumlah stok.

## Glosarium

| Istilah | Arti |
|---|---|
| ABC analysis | Pengelompokan barang menurut nilai pemakaian |
| Bill of materials | Daftar dan takaran bahan per produk atau batch |
| Consignment | Barang titip jual, milik pengirim sampai terjual |
| Conversion cost | Upah langsung ditambah overhead |
| Cost of goods manufactured | Harga pokok produksi, biaya barang yang selesai |
| Days inventory outstanding (DIO) | Rata-rata hari persediaan tersimpan |
| Direct labor | Tenaga kerja langsung |
| Direct materials | Bahan langsung |
| FIFO | Masuk pertama, keluar pertama |
| Finished goods | Barang jadi |
| FOB | Syarat pengiriman yang menentukan perpindahan kepemilikan |
| Freight-in | Ongkos angkut masuk |
| Lead time | Waktu tunggu pesanan tiba |
| Manufacturing overhead | Biaya produksi tidak langsung |
| Moving average | Rata-rata bergerak |
| Net realizable value (NRV) | Harga jual dikurangi biaya penyelesaian dan penjualan |
| Perpetual system | Stok diperbarui tiap transaksi |
| Periodic system | Stok dan HPP ditentukan di akhir periode |
| Raw materials | Bahan baku |
| Reorder point | Titik pemesanan ulang |
| Safety stock | Stok pengaman |
| Stock opname | Penghitungan fisik persediaan |
| Work in process | Barang dalam proses |

## Soal Latihan

Kunci ada di bab-07-kunci.md. Semua angka adalah angka ilustrasi.

### Bagian A: Konsep

1. Mengapa panci pelelehan bukan persediaan bagi pabrik lilin?
2. Sebutkan tiga komponen biaya produksi dan satu biaya yang tidak boleh masuk persediaan.
3. Mengapa metode biaya tidak mengubah kas yang dibayar ke supplier?
4. Saat harga naik, mana yang biasanya menghasilkan laba lebih tinggi, FIFO atau rata-rata? Mengapa?
5. Apa keunggulan perpetual dibanding periodik untuk mendeteksi kehilangan?
6. Apa itu NRV dan kapan penurunan nilai diperlukan?
7. Siapa pemilik barang konsinyasi yang belum terjual?
8. Jelaskan apa yang terjadi pada laba dua periode bila persediaan akhir dicatat terlalu tinggi.
9. Mengapa resep tertulis membantu pengendalian stok?
10. Apakah DIO yang sangat rendah selalu baik?

### Bagian B: Hitungan

**B1.** Data kain: saldo awal 100 unit @ Rp 10.000, beli 200 unit @ Rp 11.000, beli 300 unit @ Rp 12.000. Terjual 450 unit (periodik). Hitung HPP dan persediaan akhir dengan FIFO dan rata-rata tertimbang.

**B2.** Data sama, tetapi perpetual: saldo awal 100 @ 10.000, beli 200 @ 11.000, jual 180 unit, beli 300 @ 12.000, jual 270 unit. Hitung HPP dan persediaan akhir dengan FIFO dan rata-rata bergerak.

**B3.** Bahan baku awal Rp 8.000.000, pembelian Rp 40.000.000, akhir Rp 10.000.000. Upah langsung Rp 12.000.000, overhead Rp 6.000.000. WIP awal Rp 5.000.000, akhir Rp 7.000.000. Barang jadi awal Rp 9.000.000, akhir Rp 11.000.000. Hitung bahan dipakai, harga pokok produksi, dan HPP.

**B4.** Tiga produk:

| Produk | Unit | Biaya per unit | Harga jual perkiraan | Biaya jual per unit |
|---|---|---|---|---|
| A | 500 | 4.000 | 6.000 | 500 |
| B | 200 | 7.000 | 7.200 | 600 |
| C | 300 | 5.000 | 3.500 | 200 |

Tentukan nilai tiap produk di neraca dan total penurunan nilai.

**B5.** Penjualan Rp 200.000.000 dan HPP Rp 120.000.000. Kemudian diketahui persediaan akhir terlalu tinggi Rp 5.000.000. Hitung laba kotor yang benar dan jelaskan efeknya ke periode berikut.

**B6.** Persediaan awal Rp 30.000.000, akhir Rp 50.000.000, HPP setahun Rp 240.000.000. Hitung perputaran dan DIO (365 hari).

### Bagian C: Kasus

**C1.** Pemilik usaha lilin fiktif berkata, "Parafin sedang murah, saya mau borong untuk setahun." Susun pertimbangan akuntansi dan kas yang perlu dibahas sebelum setuju, minimal lima.

**C2.** Catatan menunjukkan pemakaian parafin 340 kg untuk 3.000 lilin, padahal resep 100 kg per 1.000 lilin. Susun urutan penyelidikan tanpa menuduh, dan sebutkan data yang dikumpulkan.

## Tugas Lapangan: Kartu Stok dan Opname Pertama

> Kerjakan bersama ayahmu. Takaran dan supplier adalah pengetahuan berharga keluarga. Simpan dengan aman dan jangan dibagikan ke pihak luar.

### Langkah 1: Daftar barang

Tulis semua bahan, kemasan, barang setengah jadi, dan barang jadi, lengkap dengan satuan. Sepakati satuannya (kg, lembar, buah).

### Langkah 2: Opname pertama

Timbang dan hitung dua orang. Isi lembar berikut.

| Barang | Satuan | Jumlah fisik | Harga beli terakhir | Nilai | Kondisi |
|---|---|---|---|---|---|
| | | | | | |

### Langkah 3: Kartu stok dua minggu

Untuk dua atau tiga barang kelompok A, catat setiap masuk dan keluar beserta batch dan penanggung jawab. Akhiri dengan opname dan hitung selisih.

### Langkah 4: Satu resep

Pilih satu produk. Amati dan catat takaran nyata per batch, jumlah hasil bagus, dan jumlah rusak. Hitung biaya per unit bagus. Gunakan lembar pengamatan dan template SOP dari folder buku pabrik bila sudah ada.

### Langkah 5: Aturan pesan ulang

Tanyakan kepada ayahmu pemakaian rata-rata, waktu tunggu supplier, dan kejadian kehabisan stok terakhir. Susun ROP untuk dua bahan.

Kirim hasil opname (nilai boleh disamarkan), kartu stok, dan hitungan biaya per unit kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Jerry J. Weygandt, Paul D. Kimmel, dan Donald E. Kieso, *Financial Accounting*. Bab persediaan.
- Ray H. Garrison, Eric W. Noreen, dan Peter C. Brewer, *Managerial Accounting*. Untuk aliran biaya produksi.
- Edward A. Silver, David F. Pyke, dan Douglas J. Thomas, *Inventory and Production Management in Supply Chains*. Lanjutan teknis pengendalian stok.
- Eliyahu M. Goldratt dan Jeff Cox, *The Goal*. Novel tentang hambatan dan stok di pabrik.

Bab berikutnya membahas aset tetap dan aset takberwujud. Di sana kamu akan bertemu peralatan, cetakan, dan biaya pengembangan software, yaitu aset yang tidak untuk dijual tetapi dipakai bertahun-tahun.
