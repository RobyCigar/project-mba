# Bab 5. Formulasi dan Resep Produk

> OPS1 Proses Produksi dan Dokumentasi Pengetahuan. Bab ini mengubah "takaran di kepala" menjadi bill of materials, resep per batch, batas toleransi, dan sistem versi. Siapkan kalkulator atau spreadsheet. Kalau kamu sudah punya timbangan digital, letakkan di dekatmu.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan formulasi, resep, bill of materials (BOM), dan instruksi proses, serta menjelaskan hubungan di antaranya.
2. Menyusun BOM bertingkat untuk produk tunggal dan produk paket.
3. Menghitung kebutuhan bahan per batch dengan memperhitungkan susut proses dan produk gagal.
4. Menetapkan toleransi yang masuk akal untuk takaran dan hasil, lalu memilih alat ukur yang cukup teliti.
5. Menghitung biaya bahan per unit bagus dan melihat dampak susut.
6. Mengelola versi resep sehingga setiap batch bisa ditelusuri ke resep yang dipakai.
7. Melindungi resep sebagai rahasia usaha tanpa membuat usaha bergantung pada satu orang.

## Cara Belajar Bab Ini

Baca 5.1 sampai 5.4 lebih dulu, lalu hitung ulang contoh LP-80 di kertas tanpa melihat hasil. Setelah cocok, lanjutkan ke toleransi dan versi. Bagian terakhir, tugas lapangan, baru akan terasa manfaatnya kalau kamu benar-benar menimbang satu batch di pabrik.

Di C07 bab 4 kamu sudah belajar dasar mencatat takaran: menimbang "satu sendok", menulis gram per kilogram bahan utama, kartu resep, dan buku batch. Bab ini tidak mengulang dari nol. Kita memperdalam bagian yang membuat resep benar-benar bisa dipakai untuk membeli bahan, menghitung biaya, menjaga konsistensi, dan berubah dengan terkendali.

Satu peringatan sejak awal. Semua takaran, suhu, harga, dan komposisi dalam bab ini adalah **angka ilustrasi terpisah** yang dibuat untuk latihan berhitung. Itu **bukan resep** dan jangan dipakai untuk memasak lilin. Komposisi yang aman dan cocok harus berasal dari praktik ayahmu yang sudah terbukti, informasi teknis dari pemasok bahan, dan uji kecil yang hati-hati.

## 5.1 Empat Dokumen yang Sering Dicampur

Ketika seseorang bilang "resep lilinnya ada di Bapak", sebenarnya ada beberapa jenis pengetahuan yang tercampur. Memisahkannya membuat masing-masing lebih mudah dicatat dan diperiksa.

| Dokumen | Menjawab pertanyaan | Contoh isi |
|---|---|---|
| Formulasi | Apa komposisi materialnya? | 92% parafin, 8% aditif pengeras, pewarna 1 gram per kg campuran (karangan) |
| Bill of materials | Barang apa saja dan berapa untuk satu unit atau satu batch? | Parafin, sumbu, dudukan sumbu, label, kotak |
| Resep batch | Berapa yang disiapkan hari ini untuk jumlah tertentu? | Untuk 200 batang: parafin 16,18 kg dan seterusnya |
| Instruksi proses | Urutan, suhu, waktu, dan alat | Lelehkan, campur pewarna, tuang, dinginkan |

**Formulasi** (formulation) adalah perbandingan bahan yang menentukan sifat produk: warna, kekerasan, penampilan permukaan, dan cara menyala. **Bill of materials** (BOM) adalah daftar seluruh komponen beserta jumlah yang dibutuhkan untuk menghasilkan satu satuan produk. BOM mencakup hal yang tidak ikut meleleh, seperti sumbu, label, dan kemasan. **Resep batch** adalah BOM yang sudah dikalikan dengan ukuran batch, termasuk tambahan untuk susut. **Instruksi proses** menjelaskan cara mengerjakannya, dan akan dibahas sebagai SOP di bab 6.

Mengapa dipisah? Karena yang berubah dan yang berhak melihat berbeda. Tim pembelian butuh BOM untuk memesan, tetapi tidak perlu tahu seluruh formulasi. Karyawan cetak butuh resep batch dan instruksi proses. Pemilik butuh formulasi untuk mengembangkan produk baru.

Ada satu lagi yang sering dilupakan: **spesifikasi produk**, yaitu seperti apa hasil yang diterima (berat, warna, tinggi, permukaan). Resep menjelaskan apa yang dimasukkan, spesifikasi menjelaskan apa yang harus keluar. Cara menurunkan spesifikasi dari keluhan pelanggan akan kamu dalami di OPS2. Di bab ini kita cukup menuliskannya singkat di kepala resep.

## 5.2 Menyusun Bill of Materials

### Mulai dari satu unit

Ambil satu lilin jadi, letakkan di meja, dan bongkar di kepala: ada apa saja? Badan lilin, sumbu, dudukan sumbu kalau ada, stiker atau label, lalu kotak atau plastik. Setiap komponen yang dibeli atau dibuat harus tercatat, karena yang tidak tercatat tidak akan dipesan sampai habis.

Untuk setiap baris BOM, catat:

- **Kode bahan**, supaya "parafin" dari dua pemasok tidak tertukar.
- **Nama dan spesifikasi**, misalnya tipe atau ukuran.
- **Jumlah per unit** beserta **satuan**.
- **Faktor susut** (dibahas di 5.3).
- **Catatan**, misalnya pemasok yang sudah teruji.

Data pemasok, harga historis, dan cadangan disimpan di master data bahan yang dibahas di bab 9. BOM cukup merujuk kodenya. Kalau harga ditulis di BOM, di daftar supplier, dan di spreadsheet biaya sekaligus, tiga tempat itu lama-lama tidak sama.

### Contoh: LP-80, lilin pilar 80 gram

Berikut BOM untuk satu batang lilin pilar fiktif Pabrik Lilin Pelita Jaya. Semua angka **ilustrasi terpisah**.

| Kode | Komponen | Jumlah per batang | Satuan |
|---|---|---|---|
| RM-01 | Parafin | 73,6 | gram |
| RM-02 | Aditif pengeras (stearin) | 6,4 | gram |
| RM-03 | Pewarna merah | 0,08 | gram |
| PK-01 | Sumbu jadi dengan dudukan | 1 | buah |
| PK-02 | Label | 1 | lembar |
| PK-03 | Kotak isi 12 | 1/12 | buah |

Parafin ditambah aditif sama dengan 80 gram, yaitu berat badan lilin. Pewarna sangat kecil, hanya 0,08 gram per batang atau 1 gram per kilogram campuran. Untuk penyederhanaan, berat pewarna diabaikan dalam berat badan lilin.

Perhatikan satuan. Satu baris memakai gram, lainnya buah, satu lagi pecahan. Tulis satuan di setiap baris, jangan hanya di judul kolom. Kesalahan satuan bisa mahal. Wahana Mars Climate Orbiter milik NASA hilang pada 1999 karena satu pihak mengirim data gaya dorong dalam satuan imperial sementara pihak lain mengharapkan satuan metrik. Di pabrik kecil bentuknya lebih sederhana: "1 bungkus" pewarna yang dulu 100 gram, sekarang 50 gram, dan tidak ada yang mengubah catatan.

Aturan praktisnya:

- Pakai satuan berat (gram, kg) untuk bahan yang ditimbang, bukan sendok atau gayung.
- Kalau satuan beli berbeda dari satuan pakai, catat konversinya, misalnya "1 slab = 25 kg".
- Sebelum memakai konversi dari pemasok, timbang sendiri beberapa kemasan.

### BOM bertingkat

Banyak usaha menjual paket. Misalnya, paket hadiah **SET-3** berisi tiga lilin pilar merah, satu kotak hadiah, dan satu pita (fiktif). Kotak isi 12 tidak dipakai, karena lilinnya langsung masuk kotak hadiah. BOM-nya punya dua tingkat: paket terdiri dari komponen, dan salah satu komponennya (lilin) punya BOM sendiri.

| Tingkat | Induk | Komponen | Jumlah |
|---|---|---|---|
| 1 | SET-3 | LP-80 tanpa kotak isi 12 | 3 batang |
| 1 | SET-3 | PK-10 kotak hadiah | 1 buah |
| 1 | SET-3 | PK-11 pita | 1 buah |
| 2 | LP-80 | RM-01 parafin | 73,6 gram |
| 2 | LP-80 | RM-02 aditif | 6,4 gram |
| 2 | LP-80 | RM-03 pewarna | 0,08 gram |
| 2 | LP-80 | PK-01 sumbu | 1 buah |
| 2 | LP-80 | PK-02 label | 1 lembar |

Proses mengurai pesanan menjadi kebutuhan bahan disebut **ledakan BOM** (BOM explosion). Kalau ada pesanan 150 paket, kebutuhan lilinnya 150 x 3 = 450 batang, kotak hadiah 150, pita 150. Dari 450 batang itu kita turun ke tingkat 2 untuk menghitung bahan. Perhitungan ini menjadi dasar perencanaan kebutuhan bahan yang akan kamu pelajari di OPS3.

Jangan membuat tingkat lebih banyak daripada yang dibutuhkan. Buat tingkat terpisah kalau komponennya disimpan sebagai stok tersendiri, dipakai di beberapa produk, atau dikerjakan oleh orang berbeda. Kalau pewarna selalu dilarutkan dulu menjadi "bibit warna" yang disimpan, bibit warna layak punya BOM sendiri. Kalau tidak, cukup satu baris.

## 5.3 Dari BOM ke Resep per Batch

BOM menggambarkan produk ideal. Kenyataannya ada bahan yang menempel di panci, tumpah, terpotong saat merapikan, dan ada batang yang tidak lolos pemeriksaan. Resep batch harus memperhitungkan keduanya.

### Dua jenis kehilangan

**Susut proses** (process loss) adalah bahan yang hilang selama pengerjaan, misalnya sisa di dasar panci dan tetesan. Ukuran pasangannya adalah **rendemen** (yield), yaitu persentase bahan masuk yang berakhir di produk.

**Produk gagal** (reject) adalah unit yang sudah jadi tetapi tidak memenuhi spesifikasi, misalnya retak atau belang. Sebagian mungkin bisa dilelehkan ulang. Jangan mengandalkannya dalam resep sebelum kamu yakin lelehan ulang tidak mengubah warna dan mutu, dan sebelum ayahmu menyetujui caranya.

Kedua angka ini harus **diukur**, bukan ditebak. Caranya: timbang semua bahan sebelum dipakai, timbang hasil bagus, timbang sisa dan yang gagal, lalu ulangi beberapa batch.

```
Rendemen       = berat bahan yang menjadi batang / berat bahan yang disiapkan
Tingkat gagal  = jumlah batang gagal / jumlah batang yang dibuat
```

### Menghitung resep 200 batang bagus

Target: 200 batang LP-80 yang lolos. Ilustrasi terpisah: tingkat gagal 5% dan rendemen 96%.

```
Batang yang harus dibuat = 200 / (1 - 0,05) = 210,5  -> bulatkan naik 211
Campuran yang disiapkan  = 211 x 0,080 kg / 0,96 = 17,58 kg
Parafin (92%)            = 16,18 kg
Aditif (8%)              = 1,41 kg
Pewarna (1 g per kg)     = 17,6 gram
Sumbu (susut 2%)         = 211 / 0,98 = 215,3  -> 216 buah
Label                    = 200 lembar (hanya batang lolos yang diberi label)
Kotak isi 12             = 200 / 12 = 16,7  -> 17 buah
```

Perhatikan tiga hal. Pertama, rumusnya **dibagi**, bukan dikali. Menambah 5% ke 200 menghasilkan 210, padahal dari 210 batang dengan 5% gagal hanya tersisa 199,5. Selisihnya kecil di sini, tetapi membesar saat persentasenya besar. Kedua, pembulatan untuk barang utuh selalu ke atas. Ketiga, tiap bahan mengikuti dasar yang berbeda: sumbu dipakai di semua batang yang dibuat, label hanya di batang yang lolos.

### Tabel skala

Daripada menghitung ulang setiap pagi, siapkan tabel untuk ukuran batch yang biasa dipakai (ilustrasi terpisah, asumsi sama seperti di atas).

| Batang bagus | Batang dibuat | Campuran (kg) | Parafin (kg) | Aditif (kg) | Pewarna (gram) | Sumbu |
|---|---|---|---|---|---|---|
| 50 | 53 | 4,42 | 4,06 | 0,35 | 4,4 | 55 |
| 200 | 211 | 17,58 | 16,18 | 1,41 | 17,6 | 216 |
| 500 | 527 | 43,92 | 40,40 | 3,51 | 43,9 | 538 |

Tabel skala punya dua batas. Pertama, **kapasitas aman panci**. Batch 500 batang butuh hampir 44 kg campuran. Kalau panci tidak boleh diisi sebanyak itu, resepnya harus ditulis sebagai beberapa batch. Jangan pernah mengisi panci melewati batas aman demi mengejar pesanan. Kedua, **skala tidak selalu linear**. Lama pemanasan, pendinginan, dan penurunan suhu saat menuang bisa berubah pada ukuran berbeda. Ukuran batch baru sebaiknya dicoba dulu dan diberi tanda "belum terbukti" sampai lolos.

### Rumus spreadsheet

Di spreadsheet, simpan asumsi di sel tersendiri (berat per batang, tingkat gagal, rendemen, persentase tiap bahan), lalu buat resep merujuk ke sana. Jangan mengetik angka 0,95 di dalam rumus di sepuluh tempat.

```
B1 = batang bagus
B2 = tingkat gagal
B3 = berat per batang (kg)
B4 = rendemen
B6 = ROUNDUP(B1/(1-B2); 0)          batang dibuat
B7 = B6*B3/B4                       campuran (kg)
B8 = B7*persen_parafin              parafin (kg)
```

Pemisah argumen (titik koma atau koma) tergantung pengaturan bahasa spreadsheet kamu.

## 5.4 Biaya Bahan per Unit Bagus

Resep yang lengkap langsung bisa menghasilkan biaya bahan. Harga di bawah adalah **angka ilustrasi terpisah**, bukan harga pasar. Untuk harga sebenarnya, cek yang terbaru ke pemasok.

| Bahan | Jumlah untuk 200 bagus | Harga satuan (Rp) | Jumlah (Rp) |
|---|---|---|---|
| Parafin | 16,18 kg | 22.000 per kg | 355.960 |
| Aditif | 1,41 kg | 30.000 per kg | 42.300 |
| Pewarna | 17,6 gram | 200.000 per kg | 3.520 |
| Sumbu | 216 buah | 150 | 32.400 |
| Label | 200 lembar | 200 | 40.000 |
| Kotak isi 12 | 17 buah | 2.500 | 42.500 |
| **Total** | | | **516.680** |

```
Biaya bahan per batang bagus = 516.680 / 200 = sekitar Rp 2.583
```

Sekarang bandingkan dengan BOM ideal tanpa susut dan gagal: parafin 14,72 kg (Rp 323.840), aditif 1,28 kg (Rp 38.400), pewarna 16 gram (Rp 3.200), sumbu 200 (Rp 30.000), label (Rp 40.000), dan kotak (Rp 42.500). Totalnya Rp 477.940. Selisihnya Rp 38.740 per batch, atau sekitar 8% di atas biaya ideal.

Angka itu memberi dua pelajaran. Pertama, penawaran harga yang dihitung dari BOM ideal akan selalu terlalu rendah. Kedua, selisihnya menunjukkan nilai dari memperbaiki proses, sebelum memperhitungkan tenaga dan gas. Cara menggabungkan biaya bahan dengan tenaga kerja dan overhead sudah dibahas di C02.

Perhatikan juga bahwa pewarna hanya Rp 3.520 dari Rp 516.680, di bawah 1%. Penghematan pewarna hampir tidak ada artinya, tetapi salah takar pewarna bisa membuat seluruh batch ditolak. Itulah alasan ketelitian ditentukan oleh **dampak kesalahan**, bukan oleh harga bahan.

## 5.5 Toleransi

Tidak ada dua batch yang persis sama. **Toleransi** adalah rentang penyimpangan yang masih diterima. Tanpa toleransi, ada dua kemungkinan buruk: karyawan menghabiskan waktu mengejar angka yang tidak penting, atau menganggap semua penyimpangan boleh.

### Bentuk penulisan

```
Berat batang      : 80 gram, toleransi +/- 2 gram (lolos: 78 sampai 82)
Pewarna per batch : 17,6 gram, toleransi +/- 0,5 gram
Suhu tuang        : ___ sampai ___ derajat (isi dari pengamatan dan data pemasok)
Warna             : sama dengan contoh induk; contoh batas terang dan gelap disimpan
```

Nilai tengah disebut **nominal** atau target. Batas atas dan bawah disebut **batas spesifikasi**. Untuk hal yang tidak bisa diangkakan, pakai **contoh batas** (limit sample): satu potong yang paling terang yang masih diterima dan satu yang paling gelap.

### Dari mana toleransi berasal

Ada tiga sumber, dipakai bersama:

- **Kebutuhan pelanggan.** Apakah pelanggan akan mengeluh kalau beratnya 79 gram? Kalau mereka menimbang, batas lebih ketat.
- **Kemampuan proses saat ini.** Kalau hasil cetak sehari-hari memang bervariasi 3 gram, menulis toleransi 0,5 gram hanya membuat semua batch "gagal".
- **Batas fisik dan keselamatan.** Sebagian bahan punya batas pakai dari pemasok. Jangan melewatinya.

Kalau kebutuhan pelanggan lebih ketat daripada kemampuan proses, jangan sembunyikan dengan melonggarkan angka. Itu masalah perbaikan proses, yang dibahas di OPS2. Sementara itu, lakukan sortir dan catat.

### Contoh: apakah batch ini lolos?

Dina menimbang 10 batang dari satu batch (ilustrasi terpisah):

| Batang | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Berat (gram) | 79,1 | 80,4 | 81,2 | 78,6 | 80,0 | 82,3 | 79,5 | 80,8 | 79,9 | 80,2 |

```
Rata-rata = 802,0 / 10 = 80,2 gram
Rentang   = 82,3 - 78,6 = 3,7 gram
Di luar 78 sampai 82: batang nomor 6 (82,3)
```

Rata-ratanya bagus, tetapi satu batang di luar batas. Rata-rata tidak cukup untuk menilai, karena batang terlalu berat dan terlalu ringan bisa saling meniadakan. Lihat juga nilai tiap batang. Sampel 10 dari 200 juga tidak membuktikan bahwa 190 lainnya lolos. Ia hanya memberi tanda. Rancangan pengambilan sampel dan control chart ada di OPS2.

### Alat ukur yang cukup teliti

Toleransi hanya berarti kalau alatnya bisa membedakan. Patokan praktis yang sering dipakai: skala terkecil alat sebaiknya sekitar sepersepuluh dari lebar rentang toleransi. Untuk pewarna +/- 0,5 gram (lebar 1 gram), pakai timbangan dengan skala 0,1 gram. Untuk berat batang +/- 2 gram (lebar 4 gram), skala 0,1 atau paling kasar 0,5 gram.

Periksa timbangan secara berkala dengan benda acuan yang beratnya sudah diketahui, catat hasilnya, dan pakai di permukaan rata yang tidak terkena angin atau getaran. Timbangan yang meleset 1 gram membuat resep yang benar menghasilkan warna yang salah, dan tidak ada yang curiga pada alatnya.

### Toleransi yang menumpuk

Kalau tiga bahan masing-masing boleh meleset, penyimpangannya bisa menumpuk ke hasil akhir. Misalnya berat campuran bergantung pada parafin +/- 0,1 kg dan aditif +/- 0,05 kg. Dalam kondisi terburuk keduanya meleset ke arah sama, total +/- 0,15 kg. Untuk berat ini tidak masalah, tetapi untuk perbandingan komposisi, parafin di batas bawah dan aditif di batas atas menghasilkan campuran yang proporsinya bergeser. Karena itu uji batas terburuk dalam batch kecil untuk sifat yang penting, dengan pendampingan ayahmu.

## 5.6 Parameter Proses adalah Bagian Resep

Bahan yang sama dengan cara berbeda bisa menghasilkan produk berbeda. Resep yang hanya berisi takaran belum lengkap. Catat **parameter proses** yang mempengaruhi hasil.

| Parameter | Contoh pertanyaan untuk ayahmu | Cara mencatat |
|---|---|---|
| Suhu saat pewarna masuk | Kapan Bapak tahu sudah waktunya? | Baca termometer saat ia memutuskan |
| Lama dan cara aduk | Diaduk sampai seperti apa? | Menit dan tanda visual |
| Suhu tuang | Apa jadinya kalau terlalu panas atau dingin? | Rentang dari beberapa batch |
| Waktu dingin | Kapan boleh dilepas? | Jam dan cara mengetes |
| Kondisi ruang | Hujan atau panas mempengaruhi apa? | Catatan cuaca di buku batch |

Kosongkan yang belum diketahui dan beri tanda. Jangan mengisi suhu dari internet, karena sifat bahan berbeda-beda. Batas suhu bahaya harus berasal dari lembar data keselamatan pemasok, dan penanganan bahaya dibahas di bab 8.

Kalau kamu ingin mencari tahu parameter mana yang paling berpengaruh, ubah **satu hal sekali** dalam batch kecil. Cara merancang uji terkontrol dibahas di OPS2 bab 8. Untuk sekarang, cukup catat apa yang sudah berjalan.

### Kartu resep induk

Gabungkan semuanya dalam satu kartu induk. Contoh ringkas, ilustrasi:

```
MR-01  Lilin pilar merah 80 g                 Versi 1.0
Berlaku sejak : ___            Disetujui : ___
Spesifikasi   : 80 +/- 2 g, warna sesuai contoh induk M-03, sumbu di tengah
BOM           : lihat tabel skala (parafin 92%, aditif 8%, pewarna 1 g/kg)
Kehilangan    : gagal 5%, rendemen 96% (diperbarui tiap tiga bulan)
Proses        : urutan campur, suhu ___, waktu dingin ___
Pemasok bahan : RM-01 pemasok A, tipe ___ (jangan ganti tanpa uji)
```

## 5.7 Kontrol Versi Resep

Resep akan berubah: pemasok berganti, pelanggan minta warna sedikit lebih tua, atau ayahmu menemukan cara mengurangi retak. Masalahnya bukan perubahan, tetapi perubahan yang tidak tercatat.

Coca-Cola memberi pelajaran terkenal pada 1985 ketika mengganti formula minuman utamanya. Reaksi konsumen yang keras membuat perusahaan mengembalikan formula lama dengan nama Coca-Cola Classic dalam beberapa bulan. Pelajaran untuk usaha kecil bukan "jangan pernah berubah", tetapi ketahuilah apa yang pelanggan hargai, uji perubahan, dan pastikan kamu bisa kembali ke versi sebelumnya.

### Penomoran

Pakai aturan sederhana yang bisa diingat:

- **0.x** untuk draf yang belum disetujui.
- **1.0** versi resmi pertama.
- **1.1, 1.2** perubahan kecil yang tidak mengubah hasil yang dirasakan pelanggan, misalnya perbaikan kalimat atau penambahan batas.
- **2.0** perubahan yang bisa mengubah hasil, misalnya komposisi, pemasok, atau parameter proses.

Kalau ragu, anggap besar. Versi 2.0 wajib diuji batch kecil.

### Catatan perubahan

Setiap versi baru punya satu baris di **log perubahan**.

| Versi | Tanggal | Apa yang berubah | Alasan | Bukti uji | Disetujui |
|---|---|---|---|---|---|
| 1.0 | 5 Feb 2027 | Versi resmi pertama | Dokumentasi awal | 3 batch lolos | Pak Hasan |
| 1.1 | 2 Mar 2027 | Menulis batas pewarna +/- 0,5 g | Karyawan bertanya batas | Tidak perlu | Pak Hasan |
| 2.0 | 20 Apr 2027 | Ganti pemasok aditif | Pemasok lama tutup | 2 batch kecil lolos | Pak Hasan |

(Semua tanggal dan kejadian dalam tabel adalah ilustrasi.)

### Aturan agar versi benar-benar terkendali

1. Hanya ada **satu** versi berlaku per produk. Versi lama ditarik dari meja kerja, dicap "tidak berlaku", dan disimpan sebagai arsip, bukan dibuang.
2. Setiap batch mencatat **nomor versi** resep yang dipakai.
3. Perubahan diajukan oleh siapa saja, tetapi disetujui oleh satu orang yang ditunjuk.
4. Perubahan sementara, misalnya karena bahan habis, ditulis sebagai **penyimpangan** (deviation) dengan tanggal berakhir, bukan diam-diam menjadi kebiasaan.
5. Contoh induk warna diberi nomor versi resep yang sama.

### Kode batch dan penelusuran

Beri setiap batch kode pendek yang menempel pada cetakan, rak, dan kardus, misalnya:

```
MR01-270312-1  =  resep MR-01, tanggal 12 Maret 2027, batch pertama hari itu
```

Buku batch lalu mengaitkan kode ini dengan versi resep, nomor lot bahan, berat aktual, orang yang mengerjakan, dan hasil pemeriksaan. Kalau pelanggan mengeluh warna luntur, kamu bisa mencari batch itu, melihat bahan lot mana yang dipakai, dan memeriksa batch lain yang memakai lot sama. Kemampuan ini disebut **ketertelusuran** (traceability). Untuk pabrik kecil, satu buku yang diisi disiplin sudah cukup.

## 5.8 Menyimpan dan Melindungi Resep

Resep adalah aset penting yang tidak tercatat di neraca, seperti yang disinggung di C01. Ada dua risiko yang berlawanan: bocor ke pesaing, dan hilang bersama satu orang.

| Lapisan akses | Siapa | Isi |
|---|---|---|
| Lembar kerja batch | Karyawan cetak | Berat bahan yang disiapkan, kode, langkah |
| Resep lengkap | Pemilik dan penerus | Formulasi, parameter, pemasok, log versi |
| Arsip cadangan | Disimpan terpisah | Salinan cetak terkunci dan salinan digital |

Satu cara yang dipakai banyak usaha adalah menyiapkan campuran pewarna atau aditif yang sudah ditimbang dalam kantong berkode, sehingga karyawan tidak perlu tahu seluruh komposisi. Cara ini baru aman kalau minimal dua orang bisa menyiapkan kantong itu. Kalau hanya ayahmu yang bisa, kamu hanya memindahkan ketergantungan ke tempat lain.

Perlindungan hukum atas resep, misalnya lewat rahasia dagang, punya syarat dan aturan yang bisa berubah. Cek yang terbaru dan konsultasikan, apalagi sebelum membagikan resep ke pihak luar seperti maklon atau mitra.

Di keluarga, soal akses juga soal kepercayaan. Bicarakan terang-terangan dengan ayahmu: tujuan dokumentasi adalah agar usaha tetap berjalan kalau ia sakit, liburan, atau ingin beristirahat, bukan agar ia tidak dibutuhkan lagi.

## 5.9 Resep di Usaha Software dan Media

Gagasan BOM dan versi juga berlaku di Studio Kanvas (fiktif). "BOM" sebuah situs klien adalah daftar komponen: kode, pustaka pihak ketiga beserta versinya, layanan berbayar, aset desain, font dan lisensinya. File pengunci dependensi (lockfile) berfungsi seperti resep yang membekukan versi bahan. Git menyimpan log perubahan secara otomatis.

Di produksi media, "resep" episode video bisa berupa templat: durasi, urutan segmen, pengaturan suara, dan daftar aset. Di layanan berbasis AI, prompt, nama model, dan pengaturannya adalah formulasi. Model dan harganya cepat berubah, jadi catat versi yang dipakai dan cek yang terbaru sebelum mengandalkannya. Prinsipnya sama: kalau hasil berubah, kamu harus bisa menjawab apa yang berubah.

## 5.10 Menggali Takaran Tanpa Mengubah Hasil

Menulis resep sering gagal bukan di hitungan, tetapi di saat pengambilan data. Begitu kamu meminta orang berpengalaman "pakai timbangan, ya", ia berhenti bekerja seperti biasa. Takaran yang kamu dapat adalah takaran yang sedang diawasi, bukan takaran yang selama ini menghasilkan lilin bagus.

### Metode timbang selisih

Cara yang paling tidak mengganggu adalah menimbang wadah sumber, bukan bahan yang sedang dipakai.

1. Sebelum produksi, timbang karung parafin, botol pewarna, dan wadah aditif. Catat.
2. Biarkan ayahmu bekerja seperti biasa. Ia boleh memakai sendok, gayung, atau perasaan.
3. Setelah selesai, timbang lagi wadah yang sama.
4. Selisihnya adalah pemakaian aktual satu batch.

```
Pemakaian = berat wadah sebelum - berat wadah sesudah
```

Kalau bahan diambil dari wadah yang sama di tengah batch untuk tambahan, selisih tetap menangkapnya. Kalau ada karung baru yang dibuka di tengah jalan, timbang juga karung itu. Catat pula apa yang dibuang atau tumpah, karena itu bahan yang keluar dari wadah tetapi tidak masuk produk.

### Berapa batch yang cukup

Satu batch tidak cukup. Cuaca, ukuran pesanan, dan suasana hati berpengaruh. Sebagai patokan awal, amati tiga sampai lima batch produk yang sama. Kalau angkanya dekat, pakai rata-ratanya sebagai nominal. Kalau jauh berbeda, jangan dirata-rata dulu. Tanyakan apa bedanya: "Kemarin pewarnanya lebih banyak, Pak. Memang sengaja?" Jawaban seperti "iya, soalnya parafinnya dari karung baru, lebih putih" adalah pengetahuan tacit yang baru saja muncul ke permukaan. Tulis sebagai aturan jika-maka, bukan dihilangkan lewat rata-rata.

### Menyimpan bahan pewarna sebagai bibit warna

Menimbang 4 atau 10 gram pewarna menuntut timbangan teliti, dan kesalahan kecil terasa besar. Satu cara yang lazim dalam berbagai industri adalah membuat **bibit warna** (masterbatch): pewarna dicampur lebih dulu ke sebagian kecil bahan dasar dalam jumlah yang lebih besar dan mudah ditimbang. Apakah cara ini cocok untuk pewarna dan lilinmu harus diuji dan dikonfirmasi ke pemasok.

Contoh ilustrasi terpisah: 10 gram pewarna dicampur ke 490 gram parafin, menjadi 500 gram bibit dengan kadar 2%. Untuk batch 200 batang yang butuh 17,6 gram pewarna:

```
Bibit yang dipakai = 17,6 / 0,02 = 880 gram
Parafin di bibit   = 880 x 0,98 = 862 gram
Parafin tambahan   = 16,18 - 0,86 = 15,32 kg
```

Baris terakhir sering terlupa. Parafin yang sudah ada di dalam bibit harus dikurangkan dari parafin batch. Kalau tidak, campuran kelebihan hampir satu kilogram dan warnanya lebih muda. Bibit warna menjadi item setengah jadi dengan BOM, kode, tanggal buat, dan cara simpan sendiri. Ia juga memperkecil jumlah orang yang harus tahu komposisi pewarna, dengan syarat tetap ada dua orang yang bisa membuatnya.

## 5.11 Dari Pesanan ke Lembar Kerja Batch

Sekarang semua potongan disatukan. Toko hadiah memesan 150 paket SET-3 (kasus fiktif, angka ilustrasi terpisah). Dina mengerjakannya dalam lima langkah.

### Langkah 1: ledakkan BOM

```
Lilin bagus   = 150 x 3 = 450 batang
Lilin dibuat  = 450 / 0,95 = 473,7 -> 474 batang
Campuran      = 474 x 0,080 / 0,96 = 39,50 kg
Parafin (92%) = 36,34 kg
Aditif (8%)   = 3,16 kg
Pewarna       = 39,5 gram
Sumbu         = 474 / 0,98 = 483,7 -> 484 buah
```

### Langkah 2: bandingkan dengan stok

| Bahan | Dibutuhkan | Stok terhitung | Kurang |
|---|---|---|---|
| Parafin | 36,34 kg | 28 kg | 8,34 kg |
| Aditif | 3,16 kg | 5 kg | 0 |
| Pewarna | 39,5 gram | 30 gram | 9,5 gram |
| Sumbu | 484 buah | 600 buah | 0 |
| Kotak hadiah | 150 buah | 100 buah | 50 buah |
| Pita | 150 buah | 200 buah | 0 |

Stok harus **dihitung fisik**, bukan diingat. Kekurangan menjadi daftar belanja, dibulatkan ke kemasan yang dijual pemasok. Kalau parafin hanya dijual per slab 25 kg, beli satu slab dan catat sisanya sebagai stok. Perhatikan juga bahwa pewarna dan kotak bisa punya waktu tunggu lebih panjang daripada parafin. Satu bahan kecil yang terlambat menahan seluruh pesanan.

### Langkah 3: pecah sesuai kapasitas panci

Misalkan batas aman panci di pabrik fiktif ini 12 kg campuran (ilustrasi). Maka 39,50 / 12 = 3,3, sehingga dibutuhkan 4 batch. Membagi rata lebih baik daripada tiga batch penuh dan satu batch kecil, karena tiap batch memakai angka yang sama dan mudah diperiksa.

```
Per batch: campuran 9,88 kg = parafin 9,09 kg + aditif 0,79 kg
           pewarna 9,9 gram
```

Empat batch warna yang sama punya risiko sedikit berbeda satu sama lain. Untuk paket berisi tiga lilin, pelanggan akan melihat perbedaannya berdampingan. Dina memutuskan isi tiap paket diambil dari batch yang sama, dan menulis itu di lembar kerja.

### Langkah 4: cetak lembar kerja batch

```
LEMBAR BATCH   Resep MR-01 versi 1.0     Pesanan: SET-3 (150)
Kode batch : ______       Tanggal : ______     Pelaksana : ______

Bahan            Rencana     Aktual     Nomor lot
Parafin          9,09 kg     ______     ______
Aditif           0,79 kg     ______     ______
Pewarna          9,9 g       ______     ______
Tambahan pewarna 0 g         ______     alasan: ______

Suhu tuang (baca)  : ______
Batang bagus       : ______     Batang gagal : ______     Jenis cacat : ______
Diperiksa oleh     : ______
```

Kolom "aktual" adalah bagian terpenting. Lembar yang hanya berisi rencana tidak mengajarkan apa-apa.

### Langkah 5: tutup pesanan

Setelah selesai, bandingkan total aktual dengan rencana. Contoh (ilustrasi): parafin aktual 38,0 kg dibanding rencana 36,34 kg.

```
Selisih = 38,0 - 36,34 = 1,66 kg, atau 1,66 / 36,34 = 4,6% lebih banyak
```

Penyebabnya bisa rendemen yang lebih rendah daripada asumsi, batang gagal yang lebih banyak, atau bahan yang tidak tercatat. Jangan mengubah asumsi resep hanya dari satu pesanan. Tinjau angka rendemen dan tingkat gagal secara berkala, misalnya tiap tiga bulan, lalu terbitkan pembaruan dengan versi baru.

## 5.12 Mengganti Bahan dengan Terkendali

Pemasok habis, harga naik, atau kualitas turun. Cepat atau lambat ada bahan yang harus diganti. Perlakukan penggantian sebagai perubahan resep dengan urutan tetap:

1. Kumpulkan informasi teknis dan lembar data keselamatan bahan pengganti dari pemasok.
2. Tandai bahan sebagai "uji" dan pisahkan dari stok produksi.
3. Buat batch kecil dengan resep yang sama, dengan pendampingan orang berpengalaman.
4. Bandingkan dengan contoh induk: warna, permukaan, berat, dan cara menyala di tempat yang aman dan diawasi.
5. Simpan hasil uji beberapa hari sampai minggu, karena sebagian perubahan warna atau permukaan baru muncul kemudian.
6. Kalau lolos, terbitkan versi baru dan catat pemasok serta lotnya. Kalau tidak, catat juga, supaya tidak dicoba ulang oleh orang yang lupa.

Catatan tentang bahan yang **gagal** sama berharganya dengan yang berhasil. Ayahmu mungkin sudah pernah mencoba lima pewarna dan tahu mengapa empat di antaranya tidak dipakai. Tanyakan itu sebelum hilang.

## 5.13 Menata Resep di Spreadsheet

Kartu kertas cocok di meja kerja, tetapi sumber utamanya sebaiknya satu spreadsheet yang rapi. Satu susunan sederhana:

| Lembar | Isi | Siapa mengubah |
|---|---|---|
| Bahan | Kode, nama, satuan, konversi | Penanggung jawab resep |
| BOM | Induk, komponen, jumlah, satuan, versi | Penanggung jawab resep |
| Asumsi | Rendemen, tingkat gagal, berat per batang | Diperbarui berkala |
| Kalkulator batch | Isi jumlah pesanan, keluar lembar kerja | Siapa saja yang diberi akses |
| Log versi | Perubahan, alasan, persetujuan | Penyetuju |
| Log batch | Aktual per batch | Diisi setelah produksi |

Pisahkan sel **masukan** dari sel **rumus** dengan warna, dan kunci sel rumus kalau bisa. Uji kalkulator dengan angka yang sudah kamu hitung tangan, misalnya 200 batang harus menghasilkan 17,58 kg. Kalau hasilnya beda, cari sebabnya sebelum dipakai. Simpan salinan cetak versi berlaku, karena ponsel habis baterai dan laptop bisa rusak.

## Studi Kasus: Merah yang Tidak Sama

> Kasus ini fiktif.

Pada bulan Mei 2027, sebuah toko perlengkapan memesan ulang 600 batang LP-80 merah dari Pelita Jaya. Tiga bulan sebelumnya pesanan yang sama diterima tanpa keluhan. Kali ini pemilik toko mengembalikan 2 kardus: warnanya lebih oranye dan sebagian permukaannya bebercak.

Dina memeriksa buku batch. Kedua pesanan tercatat memakai "MR-01 versi 1.0". Berat pewarna sama, 1 gram per kg. Lalu Dina membaca nota pembelian dan menemukan pewarna datang dari toko lain sejak April, karena pemasok lama sempat kosong. Ayahnya menjelaskan, "Sama saja, sama-sama merah." Karyawan juga bercerita bahwa saat batch itu dibuat, mereka menambah sedikit pewarna karena warnanya terlihat muda, tetapi tidak dicatat karena "cuma sedikit". Timbangan kecil ternyata dipakai anak tetangga untuk menimbang benda lain dan sejak itu tidak pernah diperiksa.

Ada tiga kegagalan sistem, bukan satu orang yang salah:

- Perubahan pemasok tidak memicu versi baru dan uji.
- Penyesuaian di lapangan tidak punya jalur pencatatan atau batas wewenang.
- Alat ukur tidak diperiksa.

Perbaikan yang diusulkan Dina: aturan "bahan dari pemasok atau tipe baru tidak boleh dipakai sebelum uji batch kecil", kolom "nomor lot dan pemasok" di buku batch, kolom "tambahan pewarna" yang harus diisi walaupun nol, serta pengecekan timbangan setiap Senin dengan anak timbangan. Ia juga menulis versi 2.0 untuk pewarna baru setelah uji, dan menyimpan contoh induk keduanya.

Pertanyaan diskusi:

1. Mana dari tiga kegagalan yang paling murah diperbaiki, dan mana yang paling berdampak?
2. Bagaimana cara membicarakan ini dengan Pak Hasan tanpa membuatnya merasa disalahkan?
3. Apa yang akan kamu katakan kepada pemilik toko hari ini, sebelum penyebabnya pasti?

## Kesalahan Umum

**1. Menulis takaran dalam satuan wadah.** "Dua gayung" bergantung pada gayung dan cara mengisinya.

**2. Menambah persentase susut dengan perkalian.** Yang benar membagi dengan (1 - persentase gagal) atau dengan rendemen.

**3. Menganggap BOM ideal sebagai biaya sebenarnya.** Penawaran jadi terlalu murah.

**4. Menulis toleransi ketat tanpa memeriksa kemampuan proses.** Karyawan akhirnya mengabaikan semua batas.

**5. Mengganti pemasok tanpa menganggapnya sebagai perubahan resep.** Nama bahan sama belum tentu sifatnya sama.

**6. Menyimpan beberapa versi di meja kerja.** Yang dipakai biasanya yang paling lusuh, bukan yang terbaru.

**7. Menyalin suhu atau takaran dari internet.** Sumbernya tidak mengenal bahan, panci, dan cetakanmu, dan kesalahan bisa berbahaya.

**8. Mengunci resep sedemikian rupa sampai hanya satu orang yang bisa membacanya.** Rahasia yang tidak bisa diwariskan adalah risiko.

**9. Mengabaikan penyesuaian di lapangan.** Kalau karyawan sering "menambah sedikit", resepnya belum lengkap.

## Rangkuman

- Formulasi, BOM, resep batch, dan instruksi proses adalah empat hal berbeda dengan pemakai berbeda.
- BOM mencatat semua komponen dengan kode dan satuan. BOM bertingkat dipakai untuk paket dan setengah jadi, dan "diledakkan" untuk menghitung kebutuhan bahan.
- Resep batch memperhitungkan rendemen dan tingkat gagal dengan pembagian, serta pembulatan ke atas untuk barang utuh.
- Biaya bahan dihitung per unit **bagus**.
- Toleransi ditentukan dari kebutuhan pelanggan, kemampuan proses, dan batas keselamatan, lalu didukung alat ukur yang cukup teliti.
- Satu versi berlaku per produk. Perubahan punya alasan, bukti uji, dan persetujuan. Kode batch menghubungkan produk ke versi resep dan lot bahan.
- Resep perlu dilindungi sekaligus diwariskan: minimal dua orang memegang akses penuh.

## Glosarium

| Istilah | Arti |
|---|---|
| Formulasi (formulation) | Perbandingan bahan yang menentukan sifat produk |
| Bill of materials (BOM) | Daftar komponen dan jumlah untuk satu satuan produk |
| BOM bertingkat | BOM yang komponennya punya BOM sendiri |
| Ledakan BOM | Mengurai jumlah produk menjadi kebutuhan tiap komponen |
| Resep batch | Jumlah bahan yang disiapkan untuk satu ukuran batch |
| Rendemen (yield) | Persentase bahan masuk yang menjadi produk |
| Susut proses | Bahan yang hilang selama pengerjaan |
| Produk gagal (reject) | Unit yang tidak memenuhi spesifikasi |
| Toleransi | Rentang penyimpangan yang diterima |
| Nominal | Nilai target |
| Contoh batas | Sampel fisik di ujung rentang yang diterima |
| Penyimpangan (deviation) | Perubahan sementara yang dicatat dan punya batas waktu |
| Ketertelusuran (traceability) | Kemampuan melacak produk ke bahan, resep, dan proses |

## Soal Latihan

### A. Konsep

**A1.** Jelaskan perbedaan BOM dan resep batch dengan contoh lilin.

**A2.** Mengapa pewarna yang nilainya di bawah 1% biaya tetap perlu ditakar teliti?

**A3.** Kapan sebuah komponen layak punya BOM sendiri?

**A4.** Sebutkan tiga sumber untuk menetapkan toleransi.

**A5.** Perubahan apa yang menurutmu membuat resep naik dari versi 1.x ke 2.0?

**A6.** Mengapa rata-rata berat sampel saja tidak cukup untuk menilai batch?

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah.

**B1.** Pesanan 300 batang bagus, berat 60 gram per batang, tingkat gagal 4%, rendemen 95%. Komposisi: parafin 90%, aditif 10%, pewarna 1,5 gram per kg campuran. Hitung batang yang dibuat, campuran, parafin, aditif, dan pewarna.

**B2.** Pesanan 120 paket, tiap paket berisi 4 lilin dan 1 kotak. Tingkat gagal lilin 5%, susut sumbu 2%. Berapa lilin bagus, lilin yang dibuat, sumbu yang disiapkan, dan kotak?

**B3.** Untuk B1, harga parafin Rp 22.000 per kg, aditif Rp 30.000 per kg, pewarna Rp 200.000 per kg, sumbu Rp 150 dan disiapkan 320 buah. Hitung biaya bahan per batang bagus.

**B4.** Takaran pewarna 25 gram dengan toleransi +/- 1 gram. Timbangan berskala 1 gram, 0,5 gram, dan 0,1 gram tersedia. Mana yang dipakai dan mengapa?

**B5.** Berat delapan batang: 59, 61, 60, 62, 58, 60, 63, 57 gram. Spesifikasi 60 +/- 2 gram. Hitung rata-rata, rentang, dan jumlah di luar batas. Beri komentar singkat.

**B6.** Buat BOM bertingkat untuk produk paket yang kamu karang sendiri, minimal dua tingkat.

### C. Kasus

**C1. "Lebih wangi, lebih laku."** Seorang karyawan (fiktif) menambah pewangi dua kali lipat pada satu batch karena pelanggan bilang wanginya kurang. Ia tidak mencatatnya. Pelanggan senang dan memesan 1.000 batang "seperti yang kemarin". Apa yang salah, apa risikonya, dan apa langkahmu? Sertakan bagaimana kamu memperlakukan karyawan itu.

**C2. "Resep titipan."** Sebuah mitra ingin memesan lilin bermerek sendiri dan meminta seluruh formulasi "untuk keperluan dokumen". Susun tanggapanmu: apa yang boleh diberikan, apa yang tidak, dan apa yang perlu dicek dulu.

## Tugas Lapangan: Satu Produk, Satu Resep Induk

Pilih produk yang paling sering dibuat. Alokasikan dua sampai tiga minggu.

1. Minta izin ayahmu dan jelaskan tujuannya. Kamu akan menimbang, bukan mengubah cara kerja.
2. Susun BOM untuk satu unit, termasuk kemasan.
3. Amati minimal tiga batch. Timbang bahan disiapkan, sisa, hasil bagus, dan hasil gagal. Hitung rendemen dan tingkat gagal.
4. Catat parameter proses dengan tanda pasti, kata ahli, atau belum jelas.
5. Timbang 10 batang per batch, hitung rata-rata dan rentang, lalu usulkan toleransi.
6. Tulis kartu resep induk versi 0.1 beserta tabel skala untuk dua ukuran batch.
7. Minta orang lain menyiapkan bahan hanya dari kartu itu, dengan pendampingan, untuk satu batch kecil.
8. Perbaiki, minta persetujuan, dan terbitkan versi 1.0.

Kirim kepada Claude sebagai dosen: kartu resep (takaran sebenarnya boleh disamarkan, misalnya dikali angka rahasia), tabel pengukuran, dan setengah halaman tentang apa yang paling sulit diangkakan.

> Jangan mengirim resep asli ke layanan apa pun tanpa izin pemiliknya.

## Bacaan Lanjutan

- Michael Polanyi, *The Tacit Dimension*. Tentang pengetahuan yang sulit diucapkan, latar belakang mengapa resep sering tidak tertulis.
- Atul Gawande, *The Checklist Manifesto*. Tentang menerjemahkan keahlian menjadi daftar yang dipakai.
- F. Robert Jacobs dan Richard B. Chase, *Operations and Supply Chain Management*. Membahas BOM dan perencanaan kebutuhan bahan.

Di bab berikutnya, resep dan parameter yang sudah kamu kumpulkan akan menjadi bagian dari SOP yang benar-benar dipakai di meja kerja.
