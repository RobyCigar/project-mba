# Bab 6. Perencanaan Produksi

> OPS3 Supply Chain, Persediaan, dan Perencanaan. Bab ini memakai peramalan (bab 2), persediaan (bab 3 sampai 5), serta dasar kapasitas dan penjadwalan dari C07 bab 3 dan bab 8. Di sini semuanya dirangkai menjadi satu rencana yang sanggup dijalankan, terutama menghadapi musim ramai. Semua angka contoh adalah angka ilustrasi terpisah, bukan data usahamu dan bukan tolok ukur.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menyusun rencana produksi bertingkat: jangka menengah, mingguan, dan harian.
2. Menerjemahkan ramalan permintaan dan pesanan menjadi kebutuhan produksi dalam satuan kapasitas.
3. Menghitung kapasitas efektif, menyusun profil beban, dan menemukan bottleneck, termasuk yang berpindah.
4. Menyusun jadwal harian yang memperhitungkan ketergantungan antar sumber daya dan urutan warna.
5. Merancang rencana musim ramai dengan mempertimbangkan kapasitas, ruang, bahan, uang, orang, dan keselamatan.
6. Menyiapkan skenario, pemicu, dan rencana cadangan, serta mengukur apakah rencana dipatuhi.

Kalau di akhir bab kamu bisa menjawab "pesanan sebesar ini, sanggup tidak, kapan selesai, dan apa yang harus disiapkan mulai minggu ini", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Alokasikan dua minggu. Minggu pertama: baca 6.1 sampai 6.6 dan hitung ulang semua tabel di spreadsheet. Jangan hanya membaca tabel musim ramai; ubah angka permintaan atau kapasitasnya dan lihat rencananya pecah di mana. Minggu kedua: baca sisanya, kerjakan soal, dan mulai tugas lapangan. Kalau kamu belum punya data permintaan, gunakan perkiraan yang ditandai jelas sebagai perkiraan, lalu perbaiki setelah ada catatan.

## 6.1 Apa yang Direncanakan dan Seberapa Jauh

**Perencanaan produksi** (production planning) menjawab: apa yang dibuat, berapa, kapan, dengan sumber daya apa. Jawaban untuk "kapan" berbeda menurut jaraknya, sehingga rencana dibagi bertingkat.

| Tingkat | Rentang | Yang diputuskan | Contoh di pabrik lilin | Siapa |
|---|---|---|---|---|
| Menengah | 3 sampai 12 bulan | Kapasitas, tenaga, stok musiman, kontrak bahan | Apakah perlu set cetakan tambahan sebelum musim ramai | Pemilik dan penerus |
| Mingguan | 2 sampai 8 minggu | Jumlah per produk per minggu, bahan yang dipesan | Minggu depan 24 batch, sebagian merah | Penerus dengan kepala produksi |
| Harian | Hari ini sampai 3 hari | Urutan batch, siapa mengerjakan apa | Putih dulu, merah sore | Kepala produksi |

Semakin jauh rentangnya, semakin kasar satuannya dan semakin besar kemungkinannya salah. Jangan menyusun jadwal per jam untuk tiga bulan ke depan. Itu usaha yang akan dibatalkan kenyataan.

### Rolling plan

**Rolling plan** (rencana bergulir) berarti rencana diperbarui berkala sambil jendelanya bergeser. Setiap Jumat, misalnya, minggu yang baru lewat dibuang, satu minggu baru ditambahkan di ujung, dan angka di tengah diperbarui. Rencana yang tidak diperbarui cepat menjadi pajangan.

### Make-to-stock, make-to-order, dan campuran

- **Make-to-stock** (MTS): produksi ke stok berdasarkan ramalan, dikirim saat ada pesanan. Cocok untuk produk standar yang stabil.
- **Make-to-order** (MTO): produksi setelah ada pesanan. Cocok untuk warna, ukuran, atau label khusus.
- **Assemble atau finish-to-order**: menyiapkan bagian umum lebih dulu, diselesaikan setelah pesanan. Misalnya lilin polos distok, label dan kemasan khusus dipasang setelah pesanan datang.

Hasil klasifikasi XYZ di bab 5 membantu memilih: produk X cocok MTS, produk Z cocok MTO. Titik di mana produksi berubah dari "berdasarkan ramalan" menjadi "berdasarkan pesanan" disebut **decoupling point** (titik pemisah). Menggeser titik itu ke belakang (menunda diferensiasi) sering mengurangi risiko stok salah jenis.

## 6.2 Dari Permintaan ke Kebutuhan Produksi

Ramalan dari bab 2 menyatakan apa yang mungkin dibeli pelanggan. Produksi butuh angka lain: apa yang harus **dibuat**.

```
Kebutuhan produksi = permintaan + stok akhir yang diinginkan - stok awal
```

Lalu sesuaikan dengan cacat.

```
Jumlah yang harus dicetak = kebutuhan produksi baik / persentase lolos
```

### Contoh

Permintaan bulan depan 9.000 batang, stok awal 700, stok akhir yang diinginkan 300 (safety stock), persentase lolos 96%.

```
Kebutuhan produksi = 9.000 + 300 - 700 = 8.600 batang baik
Yang harus dicetak = 8.600 / 0,96     = 8.959 batang
Dalam batch 100    = 90 batch (9.000 batang)
```

Pembulatan ke atas selalu dipakai untuk batch, karena setengah batch biasanya tidak efisien.

### Pesanan pasti dan ramalan

Untuk minggu-minggu dekat, pesanan yang sudah masuk lebih dapat dipercaya daripada ramalan. Aturan sederhana yang kamu lihat di C07 bab 8 adalah memakai nilai yang lebih besar antara ramalan dan pesanan untuk minggu dekat. Pisahkan juga:

- **Pesanan pasti**: sudah disepakati, idealnya dengan uang muka.
- **Pesanan kemungkinan**: pelanggan bertanya atau biasanya pesan.
- **Ramalan dasar**: dari data masa lalu.

Jangan mencampur ketiganya menjadi satu angka tanpa tanda. Saat kapasitas sempit, pesanan pasti didahulukan.

### Satuan setara

Kalau ada beberapa produk, jumlahkan dalam satu satuan yang mewakili **beban pada sumber daya tersempit**, bukan jumlah batang. Contoh angka ilustrasi terpisah: lilin gelas memakai cetakan dan waktu perapian dua kali lipat lilin batang. Maka 1 lilin gelas = 2 satuan setara. Pesanan 1.000 lilin batang ditambah 300 lilin gelas adalah 1.600 satuan setara, bukan 1.300.

## 6.3 Kapasitas Efektif

**Kapasitas** adalah output maksimum per satuan waktu. Yang berguna untuk perencanaan adalah **kapasitas efektif**: yang benar-benar bisa dicapai setelah istirahat, ganti warna, pembersihan, dan alat yang rusak, dengan cara kerja yang aman.

Lima hal yang biasa mengurangi kapasitas:

1. Waktu persiapan di awal hari, misalnya memanaskan panci.
2. Ganti warna dan pembersihan.
3. Cetakan rusak atau bocor.
4. Cacat yang harus dilelehkan ulang.
5. Orang tidak hadir.

### Menghitung per sumber daya

Contoh Pelita Jaya versi bab ini (angka ilustrasi terpisah, sengaja dibedakan dari contoh C07):

- Waktu kerja 420 menit per hari, 6 hari per minggu.
- Satu batch 100 batang.
- Panci: 40 menit per batch.
- Cetakan: 2 set, masing-masing 100 lubang. Satu siklus (tuang 10, dingin 135, lepas 25) = 170 menit.
- Rapikan dan kemas: satu orang, 100 menit per batch.
- Persentase lolos 96%.

Kapasitas tiap sumber daya per hari:

```
Panci         = 420 / 40               = 10,5 batch
Cetakan       = 2 set x 2 siklus       = 4 batch
Rapikan-kemas = 420 / 100              = 4,2 batch
```

Untuk cetakan, siklus dihitung sebagai bilangan bulat: 420 / 170 = 2,47, tetapi siklus ketiga tidak selesai dalam jam kerja, jadi hanya 2 yang dihitung.

Kapasitas pabrik mengikuti sumber daya terkecil: **4 batch per hari**, atau 24 batch per minggu.

```
Output baik per minggu = 24 x 100 x 96% = 2.304 batang
```

Cetakan adalah **bottleneck**. Rapikan-kemas hanya sedikit di atasnya (4,2), dan ini akan penting nanti.

## 6.4 Profil Beban: Melihat Masalah Sebelum Datang

**Profil beban** (load profile) membandingkan kebutuhan kapasitas dengan kapasitas yang tersedia, periode demi periode.

```
Beban (%) = kebutuhan produksi baik / kapasitas baik x 100%
```

Permintaan delapan minggu menuju dan melewati puncak (angka ilustrasi terpisah):

| Minggu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Permintaan | 1.800 | 1.900 | 2.000 | 2.200 | 2.800 | 3.300 | 3.400 | 2.600 |
| Kapasitas reguler | 2.304 | 2.304 | 2.304 | 2.304 | 2.304 | 2.304 | 2.304 | 2.304 |
| Beban | 78% | 82% | 87% | 95% | 122% | 143% | 148% | 113% |

Total permintaan 20.000 batang. Total kapasitas reguler 18.432. Kekurangannya 1.568 batang, belum dihitung safety stock.

Bacaan penting:

- Empat minggu pertama punya ruang kosong. Ruang itu bisa dipakai menimbun stok, tetapi **hanya kalau direncanakan sekarang**. Kapasitas minggu 1 yang tidak dipakai tidak bisa disimpan.
- Minggu 5 sampai 8 melebihi kapasitas.
- Beban mendekati 100% sudah berbahaya, karena tidak ada ruang untuk gangguan. Satu cetakan bocor atau satu orang sakit langsung berarti keterlambatan.

Rata-rata beban delapan minggu adalah 2.500 / 2.304 = 109%. Rata-rata menyembunyikan puncak 148%. Selalu lihat per periode.

## 6.5 Menutup Kekurangan: Pilihan dan Biaya

Ada dua jenis pilihan.

**Mengubah kapasitas atau waktunya:**

- Memproduksi lebih awal (pre-build).
- Lembur.
- Tenaga tambahan.
- Menambah alat.
- Menyerahkan sebagian ke pihak lain (maklon, dibahas di OPS4).

**Mengubah permintaan:**

- Diskon untuk pesanan yang mau diterima lebih awal.
- Batas tanggal pesan untuk musim ramai.
- Mengurangi variasi warna selama puncak.
- Menaikkan harga atau menolak pesanan yang marginnya kecil.

Menolak pesanan adalah keputusan sah. Janji yang tidak bisa dipenuhi lebih mahal daripada penolakan yang jujur.

### Lembur di contoh ini

Dengan lembur 200 menit, waktu kerja menjadi 620 menit, cetakan mendapat 3 siklus per set, sehingga 6 batch per hari. Rapikan-kemas sanggup 620 / 100 = 6,2 batch, sehingga cetakan tetap bottleneck. Kalau lembur dilakukan paling banyak 3 hari per minggu, kapasitas menjadi:

```
3 hari x 4 batch + 3 hari x 6 batch = 30 batch per minggu
Output baik = 30 x 96 = 2.880 batang
```

Aturan jam kerja, batas lembur, dan upah lembur diatur ketentuan ketenagakerjaan yang bisa berubah, cek aturan terbaru. Lembur dengan bahan panas saat orang lelah juga menaikkan risiko cedera. Jangan menjadikan lembur sebagai rencana utama tanpa memikirkan keduanya.

### Menambah alat: hati-hati bottleneck berpindah

Misalkan Dina membeli satu set cetakan ketiga. Cetakan menjadi 6 batch per hari tanpa lembur. Tetapi rapikan-kemas tetap 4,2 batch. Kapasitas pabrik naik hanya dari 4 ke 4,2 batch:

```
4,2 x 6 hari = 25,2 batch per minggu = 2.419 batang baik
```

Kenaikannya hanya 115 batang per minggu, bukan 1.152. **Bottleneck berpindah.** Set cetakan itu baru berguna penuh bila ada tambahan tenaga di rapikan-kemas. Ini inti **theory of constraints** yang kamu lihat di C07 bab 3: setelah satu kendala diangkat, cari kendala berikutnya.

## 6.6 Rencana Musim Ramai

Sekarang susun rencananya. Batasannya (angka ilustrasi):

- Stok awal 400 batang, safety stock 300.
- Rak barang jadi muat paling banyak 1.500 batang.
- Kapasitas reguler 24 batch per minggu, dengan lembur sampai 30 batch.
- Batch lembur menambah biaya Rp 75.000 per batch.
- Biaya simpan Rp 40 per batang stok akhir per minggu.
- Bahan per batang Rp 2.500.

### Rencana 1: tanpa lembur

Produksi 24 batch setiap minggu. Stok akhir:

| Minggu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Stok akhir | 904 | 1.308 | 1.612 | 1.716 | 1.220 | 224 | -872 | -1.168 |

Tidak layak. Angka negatif berarti pesanan tidak terpenuhi. Selain itu, stok minggu 3 dan 4 melewati kapasitas rak 1.500.

### Rencana 2: lembur di minggu 5 sampai 7

Minggu 5, 6, dan 7 memakai 30 batch.

| Minggu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Stok akhir | 904 | 1.308 | 1.612 | 1.716 | 1.796 | 1.376 | 856 | 560 |

Semua permintaan terpenuhi. Tetapi stok minggu 3 sampai 5 melebihi rak. Rencana yang benar di spreadsheet bisa gagal di lantai gudang: kardus ditumpuk di lorong, dekat panas, atau di teras.

### Rencana 3: mengikuti batas rak

| Minggu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Batch | 21 | 24 | 24 | 24 | 28 | 30 | 30 | 27 |
| Produksi baik | 2.016 | 2.304 | 2.304 | 2.304 | 2.688 | 2.880 | 2.880 | 2.592 |
| Permintaan | 1.800 | 1.900 | 2.000 | 2.200 | 2.800 | 3.300 | 3.400 | 2.600 |
| Stok akhir | 616 | 1.020 | 1.324 | 1.428 | 1.316 | 896 | 376 | 368 |

Semua stok ada di antara 300 dan 1.500. Perhatikan minggu 1: produksi sengaja **dikurangi** menjadi 21 batch. Memproduksi penuh di minggu 1 membuat rak penuh di minggu 4.

### Perbandingan biaya

```
Rencana 2: batch lembur = 6 + 6 + 6 = 18 -> 18 x 75.000 = Rp 1.350.000
           jumlah stok akhir = 10.128    -> x 40        = Rp   405.120
           total                                          Rp 1.755.120

Rencana 3: batch lembur = 4 + 6 + 6 + 3 = 19 -> x 75.000 = Rp 1.425.000
           jumlah stok akhir = 7.344          -> x 40    = Rp   293.760
           total                                          Rp 1.718.760
```

Rencana 3 sedikit lebih murah dan muat di rak. Selisih biayanya kecil, Rp 36.360. Yang membedakan sebenarnya adalah kelayakan.

Rencana 3 punya kelemahan yang jujur. Stok akhir minggu 7 hanya 376, sedikit di atas safety stock, dan minggu 6 serta 7 sudah di kapasitas lembur penuh. Tidak ada cadangan kapasitas di dua minggu itu. Gangguan satu hari di minggu 6 harus ditutup dari stok. Siapkan rencana cadangan (6.10).

### Memeriksa uang

Stok tertinggi 1.428 batang mengikat bahan sekitar:

```
1.428 x Rp 2.500 = Rp 3.570.000
```

Itu belum termasuk bahan yang dibeli lebih awal dan uang yang tertahan di piutang toko yang membayar tempo. Di usaha kecil, rencana produksi adalah juga rencana kas. Kalau kas tidak cukup, rencana yang layak secara kapasitas tetap gagal. Cara menyusun anggaran kas ada di C02, dan pengelolaan modal kerja di FIN2.

### Memeriksa bahan

Total batch rencana 3 adalah 208. Dengan pemakaian 8,2 kg campuran dan 105 sumbu per batch (ilustrasi, termasuk susut dan sumbu rusak):

```
Campuran lilin = 208 x 8,2 = 1.705,6 kg
Sumbu          = 208 x 105 = 21.840 buah
```

Pemakaian puncak per minggu 30 batch: 246 kg campuran dan 3.150 sumbu. Periksa apakah pemasok sanggup mengirim dengan irama itu, dan pesan lebih awal. Lead time menjelang musim ramai sering lebih panjang dari biasanya. Pakai lead time yang tercatat (bab 4 dan bab 7), bukan janji lisan.

## 6.7 Urutan dan Jadwal Harian

Rencana mingguan 30 batch belum mengatakan siapa mengerjakan apa jam berapa. Di sinilah **penjadwalan** (scheduling) berperan.

### Jadwal dengan kapasitas terbatas

**Finite capacity scheduling** berarti setiap pekerjaan diberi waktu pada sumber daya yang nyata, dan dua pekerjaan tidak boleh memakai satu alat pada saat yang sama. Berikut jadwal hari reguler dengan 4 batch. Waktu dalam menit sejak mulai kerja.

| Batch | Panci (leleh dan campur) | Cetakan | Tuang | Lepas selesai |
|---|---|---|---|---|
| 1 | 0 sampai 40 | Set A | 40 | 210 |
| 2 | 40 sampai 80 | Set B | 80 | 250 |
| 3 | 170 sampai 210 | Set A | 210 | 380 |
| 4 | 210 sampai 250 | Set B | 250 | 420 |

Tepat 420 menit, tanpa jeda sisa. Siklus 170 menit sudah mencakup tuang, dingin, dan lepas. Jadwal yang pas seperti ini rapuh: keterlambatan 15 menit di batch 1 menunda batch 3, dan seterusnya. Dalam praktik, tambahkan penyangga atau terima bahwa batch 4 kadang selesai besok.

Perhatikan bahwa panci menganggur dari menit 80 sampai 170. Itu normal, karena tidak ada cetakan kosong. Jangan mengisinya dengan lelehan yang harus menunggu lama di panas.

Di hari lembur, batch 5 dituang di Set A pada menit 380 (selesai 550) dan batch 6 di Set B pada menit 420 (selesai 590), dengan sisa 30 menit untuk bersih-bersih.

### Urutan warna

Pindah warna butuh pembersihan panci, dan lamanya tergantung arahnya. Contoh angka ilustrasi terpisah, dalam menit:

| Dari / ke | Putih | Krem | Merah | Biru tua |
|---|---|---|---|---|
| Putih | 0 | 5 | 5 | 5 |
| Krem | 15 | 0 | 5 | 5 |
| Merah | 40 | 30 | 0 | 15 |
| Biru tua | 45 | 35 | 20 | 0 |

Dari terang ke gelap murah, dari gelap ke terang mahal. Urutan putih, krem, merah, biru butuh 5 + 5 + 15 = 25 menit. Urutan biru, putih, merah, krem butuh 45 + 5 + 30 = 80 menit.

Aturan praktis: **terang ke gelap**, kumpulkan warna yang sama, dan bersihkan menyeluruh di akhir hari. Karena panci di contoh ini bukan bottleneck, 55 menit yang dihemat tidak menambah output. Manfaatnya adalah tenaga lebih ringan, risiko warna tercampur lebih kecil, dan cadangan waktu lebih besar. Kalau panci menjadi bottleneck (misalnya setelah cetakan ditambah), menit itu langsung bernilai.

### Aturan prioritas

Kalau beberapa pesanan antre, pilih aturan yang disepakati, misalnya **earliest due date** (tanggal janji terdekat dulu), lalu sesuaikan dengan urutan warna. C07 bab 8 membahas aturan urutan lebih rinci. Yang penting di pabrik kecil: satu daftar antrean yang terlihat semua orang, dan hanya satu orang yang boleh mengubah urutannya.

### Zona beku

**Frozen zone** (zona beku) adalah periode dekat di mana jadwal tidak diubah kecuali darurat, misalnya dua atau tiga hari ke depan. Tanpa zona beku, pesanan mendadak mengacak urutan, panci dibersihkan berkali-kali, dan bahan setengah jadi menunggu. Kalau pesanan mendadak masuk ke zona beku, jawabannya: "Bisa di hari keempat. Kalau harus lebih cepat, pesanan mana yang boleh digeser?" Keputusan itu harus dibuat sadar, dengan konsekuensi yang terlihat.

## 6.8 Heijunka: Meratakan Beban

Sistem produksi Toyota mengenal **heijunka**, yaitu meratakan jumlah dan jenis produksi sehingga hulu tidak diguncang. Daripada membuat seluruh lilin putih satu minggu penuh lalu seluruh merah minggu berikutnya, porsi kecil tiap jenis dibuat secara teratur.

Untuk pabrik lilin, penerapan sederhananya: Senin dan Rabu selalu ada batch merah, hari lain putih. Keuntungannya: stok tiap jenis lebih kecil, pelanggan tidak menunggu seminggu untuk warna tertentu, dan karyawan punya ritme. Kerugiannya: ganti warna lebih sering. Imbangi dengan biaya ganti warna yang sudah kamu ukur.

Perataan tidak sama dengan memaksa output identik setiap minggu. Di contoh musim ramai, rencana 3 sengaja menaikkan produksi bertahap.

## 6.9 Rapat Perencanaan: Menyatukan Penjualan, Produksi, dan Uang

Banyak rencana gagal bukan karena hitungan, melainkan karena orang penjualan, produksi, dan keuangan memegang angka berbeda. Perusahaan besar memakai proses **sales and operations planning** (S&OP): rapat rutin yang menyepakati satu angka rencana. Di usaha keluarga, versi kecilnya cukup 30 sampai 45 menit per minggu.

Agenda:

1. Apa yang terjadi minggu lalu: rencana lawan kenyataan, dan penyebabnya.
2. Pesanan baru dan perubahan ramalan.
3. Profil beban empat sampai delapan minggu.
4. Stok bahan kritis dan pesanan ke pemasok.
5. Kas: pembayaran besar dan penerimaan yang diharapkan.
6. Keputusan, penanggung jawab, tenggat.

Aturan rapat: keluar ruangan dengan **satu** rencana. Perbedaan pendapat boleh dibahas, tetapi karyawan tidak boleh menerima dua perintah berbeda. Kalau Pak Hasan dan Dina berbeda pendapat tentang lembur, putuskan di rapat, bukan lewat karyawan. Ini juga soal peran penerus, yang dibahas di FAM1.

## 6.10 Skenario, Pemicu, dan Rencana Cadangan

Ramalan pasti meleset. Yang membedakan rencana baik adalah apa yang dilakukan saat meleset.

### Tiga skenario

Susun rendah, dasar, dan tinggi. Contoh angka ilustrasi terpisah untuk minggu 5 sampai 8:

| Skenario | Permintaan relatif terhadap dasar | Total minggu 5 sampai 8 |
|---|---|---|
| Rendah | 85% | 10.285 |
| Dasar | 100% | 12.100 |
| Tinggi | 115% | 13.915 |

Rencana 3 memproduksi 11.040 batang baik di minggu 5 sampai 8, dengan stok awal minggu 5 sebesar 1.428. Pasokan tersedia 12.468 batang, atau 12.168 tanpa memakai safety stock. Skenario tinggi (13.915) kekurangan sekitar 1.450 batang dibanding seluruh pasokan termasuk safety stock. Skenario rendah menyisakan sekitar 2.180 batang di akhir minggu 8 kalau rencana tidak diubah, melebihi rak.

Dari sini terlihat: rencana perlu **pemicu** ke dua arah.

### Pemicu

**Trigger** (pemicu) adalah ambang yang sudah disepakati untuk mengambil tindakan.

| Pemicu | Tindakan |
|---|---|
| Pesanan pasti minggu 5 sampai 8 di akhir minggu 3 sudah di atas 80% ramalan | Aktifkan opsi tambahan: batas tanggal pesan, tawaran kirim bertahap |
| Permintaan dua minggu berturut-turut 10% di atas ramalan | Tinjau ulang rencana, hentikan penerimaan warna khusus |
| Permintaan dua minggu berturut-turut 10% di bawah ramalan | Kurangi batch lembur, tunda pembelian bahan |
| Stok lilin jadi di bawah 300 | Prioritaskan pesanan pasti |
| Sumbu di bawah reorder point | Pesan hari itu juga |

Angka ambang di tabel adalah ilustrasi. Yang penting: ditulis sebelum musim ramai, saat kepala masih dingin.

### Rencana cadangan per gangguan

| Gangguan | Rencana cadangan |
|---|---|
| Satu set cetakan rusak | Cetakan cadangan atau kontak perbaikan, prioritaskan pesanan bermargin dan pelanggan tetap |
| Satu karyawan sakit | Karyawan lain sudah dilatih untuk tugas itu (lihat OPS1) |
| Pemasok terlambat | Stok penyangga bahan A, pemasok kedua yang sudah dicoba |
| Listrik atau gas terganggu | Geser jam produksi, pakai stok barang jadi |
| Cacat naik | Berhenti dan cari sebab, jangan menambah jam untuk menutup cacat |

Risiko rantai pasok yang lebih luas dibahas di bab 10.

### Pelajaran dari Studio Kanvas

Perencanaan berlaku juga untuk jasa. Studio Kanvas punya tiga orang. Kapasitas efektifnya bukan 3 x 40 jam, karena rapat, dukungan pelanggan, dan perbaikan bug memakan waktu. Kalau waktu yang benar-benar untuk proyek hanya sekitar 25 jam per orang per minggu (angka ilustrasi terpisah), kapasitasnya 75 jam. Menerima proyek berdasarkan 120 jam menghasilkan profil beban 160% yang tidak tampak di kalender, lalu muncul sebagai lembur dan tenggat terlewat. Logika dan alatnya sama: kapasitas efektif, profil beban, zona beku (sprint yang tidak disela), dan pemicu.

## 6.11 Mengukur Rencana

Rencana tanpa ukuran tidak pernah membaik. Empat ukuran cukup untuk usaha kecil.

```
Schedule adherence = batch selesai sesuai jadwal / batch dijadwalkan x 100%
On-time delivery   = pesanan terkirim tepat janji / total pesanan x 100%
Akurasi ramalan    = lihat ukuran error di bab 2, misalnya MAPE
Utilisasi bottleneck = waktu produktif cetakan / waktu tersedia x 100%
```

Contoh angka ilustrasi terpisah: minggu ini dijadwalkan 24 batch, selesai sesuai jadwal 21. Schedule adherence = 87,5%. Tiga batch yang gagal: dua karena sumbu terlambat, satu karena cetakan bocor. Catatan sebab ini lebih berharga daripada angkanya.

Jangan menghukum orang karena angka rendah di bulan pertama. Kalau dihukum, orang akan membuat jadwal yang longgar atau melaporkan selesai padahal belum.

Hati-hati juga dengan utilisasi. Utilisasi 100% pada non-bottleneck bukan prestasi. Ia menghasilkan tumpukan barang setengah jadi.

## 6.12 Alat: Spreadsheet yang Cukup

Satu file spreadsheet dengan empat lembar cukup untuk memulai:

1. **Permintaan**: per produk per minggu, dipisah pesanan pasti, kemungkinan, dan ramalan.
2. **Kapasitas**: jam kerja, siklus, jumlah alat, persentase lolos.
3. **Rencana**: batch per minggu, stok akhir proyeksi, beban persen.
4. **Bahan**: kebutuhan turunan dari rencana dan tanggal pesan.

Rumus stok proyeksi:

```
Stok akhir minggu ini = stok akhir minggu lalu
                        + batch x isi batch x persentase lolos
                        - permintaan
```

Gunakan pemformatan bersyarat untuk menandai stok di bawah safety stock dan di atas kapasitas rak. Simpan asumsi (siklus, persentase lolos, isi batch) di sel terpisah supaya bisa diubah tanpa mengedit rumus.

## 6.13 Menurunkan Rencana Bahan Bertahap Waktu

Total kebutuhan bahan belum cukup. Kamu perlu tahu **kapan** pesanan harus dibuat. Logikanya sama dengan MRP sederhana di C07 bab 8: mulai dari rencana batch, turunkan kebutuhan bahan per minggu, lalu mundur sebesar lead time.

Contoh angka ilustrasi terpisah untuk sumbu, memakai 105 buah per batch dari rencana 3. Stok awal 6.000, stok pengaman 1.500, lead time pemasok 2 minggu.

| Minggu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Batch | 21 | 24 | 24 | 24 | 28 | 30 | 30 | 27 |
| Kebutuhan sumbu | 2.205 | 2.520 | 2.520 | 2.520 | 2.940 | 3.150 | 3.150 | 2.835 |

```
Sisa tanpa pesanan:
Akhir minggu 1 = 6.000 - 2.205 = 3.795
Akhir minggu 2 = 3.795 - 2.520 = 1.275  -> di bawah 1.500
```

Kiriman pertama harus tiba paling lambat di awal minggu 2. Dengan lead time 2 minggu, pesanannya seharusnya sudah dibuat sebelum minggu 1 dimulai. Ini peringatan yang hanya muncul kalau bahan dihitung bertahap waktu. Total sumbu delapan minggu adalah 21.840, angka yang tampak biasa saja kalau dilihat sendirian.

Pilihannya: minta pengiriman dipercepat, pakai sementara sebagian stok pengaman sambil menunggu, atau tinjau apakah lead time 2 minggu itu masih benar. Untuk minggu-minggu puncak, sepakati jadwal kirim bertahap dengan pemasok sejak awal, sehingga kamu tidak perlu menampung semua bahan sekaligus. Cara membicarakan termin dan jumlah minimum ada di bab 8.

Satu hal lagi: kalau lead time pemasok memanjang menjadi 4 minggu menjelang puncak, pesanan untuk minggu 5 harus dibuat di minggu 1. Catat lead time nyata tiap kiriman, supaya rencana tahun depan memakai data.

## 6.14 Pelajaran Setelah Musim Ramai

Dalam satu sampai dua minggu setelah puncak, selagi ingatan segar, adakan tinjauan. Tujuannya memperbaiki rencana berikutnya, bukan mencari siapa yang salah.

Pertanyaan yang dibahas:

1. Berapa permintaan nyata per minggu dan per produk, dibandingkan ramalan?
2. Di minggu mana kapasitas menjadi sempit, dan apakah bottlenecknya sesuai dugaan?
3. Pesanan mana yang terlambat atau ditolak, dan berapa nilainya?
4. Bahan apa yang hampir habis atau tersisa banyak?
5. Apakah lembur menaikkan cacat atau memunculkan kejadian nyaris celaka?
6. Apakah pemicu berbunyi, dan apakah tindakannya dijalankan?
7. Apa yang dikerjakan orang di luar rencana untuk menyelamatkan keadaan?

Pertanyaan terakhir sering paling berharga. Kalau Pak Hasan selalu menyiapkan panci lebih pagi di minggu ramai, itu pengetahuan yang belum ada di rencana. Tulis, lalu masukkan.

Simpan hasilnya dalam satu halaman: data permintaan, kapasitas nyata, lead time nyata, tiga hal yang dipertahankan, dan tiga hal yang diubah. Halaman itu menjadi titik awal musim berikutnya. Setelah dua atau tiga musim, perencanaanmu bersandar pada catatan usaha sendiri, bukan pada ingatan satu orang.

### Tanda bahwa kapasitas perlu ditambah permanen

Satu puncak yang ditutup dengan lembur belum tentu alasan membeli alat. Pertimbangkan investasi bila beban di atas kapasitas muncul di banyak bulan, pesanan bermargin baik berulang kali ditolak, atau lembur menjadi kebiasaan yang memengaruhi mutu dan keselamatan. Sebelum membeli, periksa dulu apakah kapasitas yang ada sudah dipakai baik, lalu hitung kelayakannya. Metode payback dan NPV untuk keputusan mesin dibahas di OPS4.

## 6.15 Pertanyaan yang Sering Muncul

**Data permintaan saya belum ada. Apakah bisa mulai?** Bisa. Tulis perkiraan dari orang yang paling tahu, tandai sebagai perkiraan, lalu catat permintaan nyata setiap minggu, termasuk pesanan yang ditolak. Dalam dua bulan kamu sudah punya sesuatu untuk dibandingkan.

**Ayah saya merencanakan di kepala dan jarang meleset. Untuk apa ditulis?** Perkiraan orang berpengalaman sering baik. Yang belum ada adalah cara bagi orang lain untuk memakainya. Minta ia menebak permintaan minggu depan, tulis, lalu bandingkan bersama. Itu cara belajar yang menghormati keahliannya.

**Seberapa besar penyangga yang wajar?** Tidak ada satu angka. Mulailah dari gangguan yang pernah terjadi: berapa output hilang saat cetakan bocor atau orang sakit. Penyangga yang menutup gangguan paling sering lebih masuk akal daripada persentase yang ditebak.

## 6.16 Menyerahkan Perencanaan dari Satu Kepala

Di banyak usaha keluarga, rencana produksi sudah ada, hanya tidak tertulis. Pendiri tahu bahwa toko tertentu biasanya memesan banyak menjelang hari raya tertentu, bahwa cetakan yang kiri lebih lambat dingin, dan bahwa satu pemasok sering terlambat kalau hujan panjang. Kalau kamu datang membawa spreadsheet dan mengabaikan semua itu, rencanamu akan kalah akurat, dan kepercayaan ikut hilang.

Pendekatan yang lebih baik berjalan dalam tiga tahap. Lamanya tiap tahap tergantung keadaan, dan satu musim ramai penuh sebaiknya dilalui bersama.

1. **Mengamati dan mencatat.** Ayah tetap merencanakan. Kamu mencatat keputusannya beserta alasannya: mengapa mulai menimbun sekarang, mengapa pesanan itu ditunda, tanda apa yang ia lihat.
2. **Merencanakan berdampingan.** Kamu menyusun rencana lebih dulu, lalu ia mengoreksi. Bandingkan keduanya dengan kenyataan. Selisih antara rencanamu dan koreksinya adalah daftar hal yang belum kamu pahami.
3. **Memimpin dengan tinjauan.** Kamu memutuskan rencana mingguan, ayah meninjau pengecualian seperti pesanan besar, pemasok bermasalah, atau perubahan kapasitas.

Catat alasan dalam bentuk aturan yang bisa diuji. "Kalau toko A bertanya soal stok, biasanya dua minggu lagi mereka pesan" adalah dugaan yang bisa dicek terhadap catatan pesanan. Sebagian akan terbukti, sebagian tidak, dan keduanya berguna.

Tentukan juga siapa yang boleh mengubah rencana. Kalau pelanggan lama masih menelepon ayahmu langsung dan ia mengiyakan tanpa melihat jadwal, zona beku tidak berarti apa-apa. Sepakati satu kalimat yang nyaman diucapkan, misalnya: "Saya cek jadwal dulu, nanti sore dikabari." Kalimat itu melindungi hubungan dengan pelanggan sekaligus melindungi rencana. Cara membangun kredibilitas sebagai penerus dibahas lebih dalam di FAM1.

Ukuran keberhasilan tahap ini sederhana: apakah pabrik bisa menyusun dan menjalankan rencana satu minggu ketika salah satu dari kalian tidak ada.

Mulailah kecil. Untuk minggu pertama, cukup satu kertas di dinding yang memuat batch per hari, pesanan yang harus dikirim, dan bahan yang perlu dipesan. Kertas itu dicoret saat selesai dan diberi catatan saat meleset. Spreadsheet bisa menyusul setelah semua orang terbiasa melihat rencana yang sama. Rencana yang dibaca karyawan setiap pagi lebih bernilai daripada model rinci yang hanya kamu pahami sendiri.

## Contoh Terpandu: Satu Jumat Sore

Dina duduk bersama Pak Hasan pada akhir minggu 2 dari rencana musim ramai.

**Kenyataan**: minggu 1 diproduksi 21 batch sesuai rencana, lolos 95%, sehingga 1.995 batang baik, bukan 2.016. Permintaan 1.850. Minggu 2 diproduksi 23 batch (satu batch batal karena cetakan bocor), lolos 96%, yaitu 2.208 batang baik. Permintaan 2.050.

```
Stok akhir minggu 1 = 400 + 1.995 - 1.850 = 545
Stok akhir minggu 2 = 545 + 2.208 - 2.050 = 703
Rencana minggu 2    = 1.020
Selisih             = -317 batang
```

Permintaan dua minggu 3.900, lawan rencana 3.700, atau 5,4% di atas. Belum melewati pemicu 10%, tetapi arahnya perlu dipantau.

**Dampak**: kalau tidak diapa-apakan, seluruh kurva stok turun 317. Stok akhir minggu 7 menjadi 376 - 317 = 59, jauh di bawah safety stock.

**Pilihan**: rak minggu 3 dan 4 sekarang punya ruang. Lembur satu hari (2 batch) di minggu 3 dan satu hari di minggu 4 menambah 384 batang baik, dengan biaya 4 x Rp 75.000 = Rp 300.000 ditambah biaya simpan. Proyeksi stok akhir minggu 3 menjadi 1.199 dan minggu 4 menjadi 1.495, masih muat di rak.

**Keputusan**: Pak Hasan setuju, dengan syarat cetakan yang bocor diperbaiki sebelum Senin dan lembur cukup satu hari per minggu pada minggu 3 dan 4. Dina menulis tiga tugas dengan penanggung jawab dan tanggal. Rapat selesai dalam 35 menit.

Perhatikan polanya: rencana tidak "salah" karena meleset. Rencana memberi alat untuk melihat selisih lebih awal, saat masih ada ruang untuk bertindak.

## Studi Kasus: Pesanan Besar di Minggu Terburuk

> Kasus fiktif, angka ilustrasi terpisah.

Sebuah toko besar menawarkan pesanan 1.500 lilin putih, diminta kirim di akhir minggu 6. Margin kontribusinya Rp 1.200 per batang, lebih rendah dari rata-rata Rp 2.000 untuk pelanggan tetap. Pak Hasan ingin langsung menerima: "Toko besar, sayang kalau lepas."

Dina melihat rencana 3. Stok akhir minggu 6 diproyeksikan 896, dan safety stock 300, sehingga hanya sekitar 596 batang yang bisa diambil tanpa mengganggu rencana minggu 6. Stok minggu 7 hanya 376. Mengambil 596 pada minggu 6 membuat minggu 7 negatif, karena kapasitas minggu 7 sudah penuh.

```
Stok minggu 7 setelah mengambil 596 = 376 - 596 = -220
```

Jadi pesanan baru tidak bisa dipenuhi tanpa kapasitas tambahan. Pilihan yang ada:

1. Menerima penuh dan mengorbankan pelanggan tetap.
2. Menawarkan sebagian, misalnya 500 batang dikirim di minggu 8 atau sesudahnya.
3. Menerima penuh dengan menambah lembur di minggu 3 dan 4, selama rak cukup. Ruang rak di minggu 4 hanya 1.500 - 1.428 = 72 batang, sehingga pilihan ini tidak muat kecuali ada tempat simpan tambahan yang aman.
4. Menolak dengan sopan dan menawarkan jadwal setelah musim ramai.

Di minggu 8 rencana memakai 27 batch dari maksimum 30, sehingga masih ada 3 batch atau 288 batang. Stok akhir minggu 8 adalah 368, hanya 68 di atas safety stock. Jadi yang bisa ditawarkan di minggu 8 tanpa menyentuh safety stock sekitar 356 batang.

Dina memilih menawarkan 350 batang di minggu 8 dan sisanya dua minggu kemudian, dengan uang muka.

Pertanyaan diskusi:

1. Informasi apa tentang toko itu yang akan mengubah keputusanmu?
2. Bagaimana kamu menjelaskan kepada Pak Hasan bahwa menerima penuh berarti mengecewakan pelanggan lain?
3. Kalau kamu menyewa tempat simpan tambahan, biaya dan risiko apa yang harus masuk hitungan?

## Kesalahan Umum

- **Merencanakan dengan kapasitas brosur** atau kapasitas "kalau semua lancar".
- **Melihat rata-rata**, bukan per periode.
- **Menambah alat di tempat yang bukan bottleneck**, atau lupa bahwa bottleneck berpindah.
- **Mengabaikan ruang simpan, uang, dan bahan** setelah kapasitas tampak cukup.
- **Menganggap lembur gratis** dan tidak berisiko.
- **Jadwal tanpa penyangga** lalu heran meleset.
- **Mengubah jadwal setiap ada telepon.**
- **Mengurutkan warna gelap lalu terang** tanpa alasan.
- **Tidak menulis pemicu**, sehingga keputusan diambil dalam kepanikan.
- **Dua rencana**: satu di kepala ayah, satu di laptop anak.

## Rangkuman

Perencanaan produksi bertingkat: menengah untuk kapasitas dan stok musiman, mingguan untuk jumlah dan bahan, harian untuk urutan. Permintaan diubah menjadi kebutuhan produksi dengan memperhitungkan stok dan cacat. Kapasitas efektif ditentukan sumber daya tersempit, dan menambah alat bisa memindahkan bottleneck.

Profil beban menunjukkan puncak lebih awal. Rencana musim ramai harus diuji terhadap kapasitas, ruang, bahan, kas, orang, dan keselamatan, bukan hanya permintaan. Jadwal harian dibuat dengan kapasitas terbatas, urutan terang ke gelap, dan zona beku. Rapat rutin menyatukan angka, pemicu membuat perubahan bisa diputuskan dengan tenang, dan ukuran seperti schedule adherence menunjukkan apakah rencana makin baik.

## Glosarium

- **Perencanaan produksi**: penentuan apa, berapa, kapan, dan dengan apa produksi dilakukan.
- **Rolling plan**: rencana yang diperbarui berkala dengan jendela yang bergeser.
- **MTS, MTO**: make-to-stock dan make-to-order.
- **Decoupling point**: titik peralihan dari produksi berdasarkan ramalan ke berdasarkan pesanan.
- **Satuan setara**: satuan gabungan menurut beban pada sumber daya tersempit.
- **Kapasitas efektif**: output yang benar-benar bisa dicapai dengan aman.
- **Bottleneck**: sumber daya yang membatasi output sistem.
- **Profil beban**: perbandingan kebutuhan dan kapasitas per periode.
- **Pre-build**: produksi lebih awal untuk menutup puncak.
- **Finite capacity scheduling**: penjadwalan yang menghormati batas tiap sumber daya.
- **Frozen zone**: periode jadwal yang tidak diubah kecuali darurat.
- **Heijunka**: perataan jumlah dan jenis produksi.
- **S&OP**: proses menyepakati satu rencana antara penjualan, produksi, dan keuangan.
- **Trigger**: ambang yang memicu tindakan yang sudah disepakati.
- **Schedule adherence**: persentase rencana yang selesai sesuai jadwal.

## Soal Latihan

### Konsep

**K1.** Mengapa rencana dibuat bertingkat?

**K2.** Mengapa kapasitas yang menganggur di minggu sepi tidak bisa dipakai nanti, dan apa yang bisa dilakukan?

**K3.** Jelaskan bagaimana bottleneck bisa berpindah, dengan contoh.

**K4.** Apa fungsi zona beku, dan apa risikonya kalau terlalu panjang?

**K5.** Mengapa pemicu sebaiknya ditulis sebelum musim ramai?

### Hitungan dan penerapan

**H1.** (angka ilustrasi terpisah) Permintaan 5.000, stok awal 800, stok akhir yang diinginkan 400, persentase lolos 92%, batch 100. Berapa batch yang dibutuhkan?

**H2.** (angka ilustrasi terpisah) Waktu 480 menit. Panci 45 menit per batch. Cetakan 3 set, siklus 150 menit. Kemas 110 menit per batch dengan satu orang. Hitung kapasitas tiap sumber daya per hari (siklus cetakan bilangan bulat), tentukan bottleneck, dan output baik per hari bila batch 100 dan lolos 95%.

**H3.** Pada soal H2, apa yang terjadi bila satu orang kemas ditambah, sehingga kemas menjadi dua kali lipat?

**H4.** (angka ilustrasi terpisah) Stok awal 200. Produksi baik 1.000 per minggu selama empat minggu. Permintaan 700, 900, 1.300, 1.500. Hitung stok akhir tiap minggu. Apakah rencana layak bila safety stock 100? Kalau tidak, di minggu mana produksi tambahan paling lambat harus ada, dan berapa minimal?

**H5.** (angka ilustrasi terpisah) Dengan matriks ganti warna di 6.7, hitung waktu pembersihan untuk urutan putih, merah, biru tua, krem, lalu usulkan urutan yang lebih baik.

### Kasus

**KS1.** Pelanggan tetap minta tambahan 400 batang dalam dua hari, sementara jadwal sudah di zona beku. Susun jawabanmu kepada pelanggan dan langkah internalnya.

**KS2.** Pak Hasan menolak membuat stok sebelum musim ramai karena "takut tidak laku". Susun usulan yang membatasi risikonya, memakai pemicu dan klasifikasi produk.

## Tugas Lapangan: Rencana Delapan Minggu

Alokasikan tiga sampai empat minggu.

> Sepakati dulu dengan ayahmu. Jangan mengubah cara kerja di dekat panci atau menambah jam kerja tanpa persetujuannya. Keselamatan didahulukan daripada target.

1. Kumpulkan permintaan delapan minggu ke depan: pesanan pasti, kemungkinan, dan ramalan. Tandai mana yang perkiraan.
2. Ukur siklus tiap sumber daya minimal tiga kali, dan persentase lolos.
3. Hitung kapasitas efektif dan profil beban.
4. Susun dua rencana, periksa rak, bahan, dan kas.
5. Tulis minimal tiga pemicu dan tiga rencana cadangan.
6. Jalankan rapat mingguan dua kali, catat rencana lawan kenyataan dan schedule adherence.
7. Tulis refleksi: apa yang meleset, mengapa, dan apa yang akan kamu ubah.

Kirim rencana dan refleksimu kepada Claude sebagai dosen untuk dinilai dan didiskusikan.

## Bacaan Lanjutan

- F. Robert Jacobs, William L. Berry, D. Clay Whybark, dan Thomas E. Vollmann, *Manufacturing Planning and Control for Supply Chain Management*. Rujukan lengkap tentang perencanaan dan pengendalian produksi.
- Eliyahu M. Goldratt dan Jeff Cox, *The Goal*. Novel tentang bottleneck dan theory of constraints.
- Jeffrey K. Liker, *The Toyota Way*. Termasuk pembahasan heijunka.

Di bab berikutnya kamu akan memilih dari siapa bahan untuk rencana ini dibeli: kriteria, scorecard, dan keputusan satu pemasok atau beberapa.
