# Bab 3. DCF: Proyeksi dan Terminal Value

> FIN3 Valuasi Bisnis, bab 3. C03 bab 10 sudah mengenalkan DCF: rumus, perpetuitas bertumbuh, dan jembatan ke nilai pemilik. Bab ini tidak mengulang dari nol. Di sini kamu merancang proyeksi dari pendorong usaha, memilih panjang periode, membangun terminal value yang konsisten dengan investasi yang dibutuhkan, dan memeriksa hasilnya dengan beberapa cara. Arus kas bebas dan normalisasinya dibahas di bab 2, tingkat diskonto di bab 4, multiple di bab 5, pendekatan aset di bab 6, diskon di bab 7, serta skenario dan sensitivitas lengkap di bab 8. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi. Ini bahan belajar, bukan saran investasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menentukan tanggal valuasi, waktu arus kas, dan panjang periode proyeksi.
2. Menyusun proyeksi arus kas bebas dari pendorong usaha yang bisa diperiksa.
3. Menghitung terminal value dengan perpetuitas bertumbuh dan memahami kepekaannya.
4. Memeriksa apakah pertumbuhan yang diasumsikan didukung oleh investasi.
5. Membandingkan terminal value dengan multiple tersirat dan arus kas tersirat.
6. Menghitung nilai usaha dan nilai pemilik, lalu menjelaskan sumber nilainya.
7. Mengenali kapan DCF menghasilkan angka yang menyesatkan.

## Cara Belajar Bab Ini

Siapkan sembilan sampai sepuluh jam: empat jam membaca sambil membangun lembar kerja di Excel, dua setengah jam soal latihan, sisanya untuk tugas lapangan. Cara terbaik mempelajari DCF bukan menghafal rumus, tetapi mengetik ulang setiap tabel di spreadsheet, lalu mengubah satu angka dan melihat apa yang ikut bergerak. Kamu terbiasa dengan data dan logika program, jadi perlakukan model ini seperti program kecil: ada masukan, ada aturan, ada keluaran, dan ada pengujian.

Pisahkan tiga warna di lembar kerjamu: masukan yang boleh diubah, rumus, dan hasil akhir. Jangan mengetik angka mentah di dalam rumus. Dengan begitu kamu bisa menunjukkan kepada Pak Hasan asumsi mana yang menghasilkan angka mana.

## 3.1 DCF Menjawab Pertanyaan Apa

DCF (discounted cash flow) menghitung nilai suatu usaha dari uang yang diperkirakan bisa dikeluarkan usaha itu di masa depan, setelah usaha membiayai dirinya sendiri, lalu dikembalikan ke nilai hari ini. Dasarnya sederhana: pembeli yang rasional tidak membayar lebih dari nilai sekarang arus kas yang akan ia terima, disesuaikan dengan risikonya.

Perhatikan kata "diperkirakan". DCF tidak menemukan nilai yang sudah ada seperti mengukur panjang meja. Ia menerjemahkan keyakinanmu tentang masa depan menjadi satu angka. Kalau keyakinanmu lemah, angkanya lemah juga, walaupun hitungannya rapi sampai dua desimal.

### Kapan DCF berguna

DCF paling berguna bila:

- Arus kas masa depan bisa diperkirakan dari pendorong yang dikenal, misalnya jumlah pelanggan, harga, dan biaya bahan.
- Ada catatan yang cukup untuk menilai apa yang normal.
- Kamu ingin tahu asumsi mana yang menentukan nilai.
- Ada rencana perubahan yang akan diuji, misalnya menambah mesin atau menaikkan harga.

### Kapan DCF lemah

DCF lemah bila arus kas sangat bergantung pada peristiwa yang belum terjadi, misalnya produk yang belum punya pembeli. Ia juga lemah bila usaha nilainya terutama ada pada aset (tanah, bangunan) yang tidak tercermin di arus kas, atau bila catatan bercampur dengan uang keluarga dan tidak bisa dipisahkan. Untuk kasus pertama, kamu butuh skenario yang tegas. Untuk kasus kedua, lihat pendekatan aset di bab 6. Untuk kasus ketiga, rapikan catatan dulu, karena model tidak memperbaiki data yang buruk.

### Peta hitungan

Urutannya selalu sama:

1. Tetapkan tanggal valuasi.
2. Proyeksikan arus kas bebas untuk beberapa tahun.
3. Hitung nilai setelah tahun terakhir proyeksi (terminal value).
4. Diskontokan semuanya ke tanggal valuasi.
5. Jumlahkan menjadi nilai usaha (enterprise value, EV).
6. Ubah menjadi nilai pemilik: kurangi utang berbunga, tambah kas berlebih.
7. Periksa apakah hasilnya masuk akal.

Langkah ketujuh sering dilewati. Di bab ini porsi terbesarnya justru di sana.

## 3.2 Tanggal, Waktu, dan Panjang Periode

### Tanggal valuasi

Tanggal valuasi adalah hari tempat semua nilai "dikumpulkan". Di contoh berjalan bab ini, tanggalnya adalah akhir tahun X2, tepat setelah neraca X2 disusun. Arus kas pertama yang didiskontokan adalah arus kas X3, satu tahun dari tanggal valuasi. Kas dan utang harus diambil pada tanggal yang sama. Kalau kamu memakai kas akhir X2 tetapi utang tiga bulan kemudian, ada uang yang terhitung dua kali atau hilang.

### Akhir tahun atau pertengahan tahun

Rumus diskonto biasa menganggap arus kas diterima pada akhir tahun. Dalam kenyataan, uang dari penjualan lilin masuk sepanjang tahun. Untuk mendekati itu, sebagian orang memakai **konvensi pertengahan tahun** (mid-year convention): arus kas tahun ke-t dianggap diterima pada t dikurangi setengah tahun.

```
Faktor akhir tahun      = 1 / (1 + r)^t
Faktor pertengahan tahun = 1 / (1 + r)^(t - 0,5)
```

Pada tingkat diskonto 22%, perbedaannya tidak kecil. Seluruh faktor naik sebesar (1,22)^0,5, sekitar 10%. Karena itu pilih satu konvensi, tulis di lembar asumsi, dan jangan menggantinya di tengah jalan demi mendapat angka yang lebih besar. Di bab ini kita memakai akhir tahun, sedikit konservatif. Kalau usahamu musiman, misalnya lilin ramai menjelang hari raya, konvensi pertengahan tahun hanyalah pendekatan kasar; proyeksi bulanan lebih tepat untuk melihat kebutuhan kas (FIN2 bab 2), walau tidak perlu untuk valuasi jangka panjang.

### Tahun berjalan yang belum lengkap

Kalau tanggal valuasi jatuh di tengah tahun, misalnya akhir Juni, arus kas paruh kedua tahun itu saja yang masuk, dan jarak diskontonya lebih pendek. Kesalahan yang umum adalah memasukkan arus kas setahun penuh, padahal separuhnya sudah diterima dan mungkin sudah tercermin di saldo kas. Itu hitung ganda.

### Berapa tahun diproyeksikan

Tidak ada jumlah tahun yang benar secara universal. Prinsipnya: proyeksikan sampai usaha mencapai keadaan **stabil**, yaitu pertumbuhan, margin, dan kebutuhan investasinya sudah bisa dianggap tetap. Untuk usaha kecil yang matang, tiga sampai lima tahun biasanya cukup. Untuk usaha yang sedang berubah besar, seperti Studio Kanvas yang membangun produk baru, mungkin perlu tujuh tahun atau lebih, dan ketidakpastiannya pun membesar.

Panjang proyeksi bukan jalan untuk menaikkan atau menurunkan nilai. Kalau kamu menambah tahun proyeksi dengan pertumbuhan tinggi, nilai naik bukan karena kamu lebih tahu, tetapi karena kamu memperpanjang masa optimistis. Di bagian 3.8 kamu akan melihat contohnya.

## 3.3 Membangun Proyeksi dari Pendorong

### Jangan mulai dari angka akhir

Cara yang buruk: mengambil arus kas tahun lalu, mengalikan 8% setiap tahun, dan selesai. Cara itu memberi kesan tidak ada yang berubah, padahal pertumbuhan menuntut bahan lebih banyak, persediaan lebih besar, piutang lebih panjang, dan kadang alat baru.

Cara yang lebih baik: mulai dari **pendorong** (driver), yaitu hal nyata yang bisa ditanya dan diperiksa.

| Baris | Pendorong yang ditanyakan |
|---|---|
| Penjualan | Jumlah batang, harga rata-rata, pelanggan, musim |
| Margin laba usaha | Harga bahan, upah, cacat produksi, beban tetap |
| Pajak | Bentuk usaha dan aturan yang berlaku (cek yang terbaru) |
| Penyusutan | Aset yang ada dan umur pakainya |
| Belanja modal | Alat yang rusak, kapasitas yang perlu ditambah |
| Modal kerja | Lama tagih, lama simpan persediaan, tempo pemasok |

Setiap baris harus punya kalimat "karena". Penjualan naik karena ada satu pelanggan baru yang sudah berdiskusi serius. Margin naik karena cacat turun setelah takaran ditulis. Belanja modal naik karena cetakan sudah penuh. Kalau tidak ada "karena", baris itu harapan, bukan asumsi.

### Tiga pengingat dari laporan Pelita Jaya

Dari laporan X1 dan X2 (contoh berjalan, Rp juta):

| Pos | X1 | X2 |
|---|---|---|
| Penjualan | 720 | 840 |
| Laba usaha | 90 | 96 |
| Penyusutan (termasuk dalam beban usaha) | 18 | 20 |
| Piutang akhir tahun | 70 | 120 |
| Persediaan akhir tahun | 110 | 160 |
| Utang usaha akhir tahun | 50 | 70 |

Penjualan naik 16,7% tetapi laba usaha hanya naik 6,7%. Margin laba usaha turun dari 12,5% ke 11,4%. Pada saat yang sama, modal kerja operasi (piutang ditambah persediaan dikurangi utang usaha) naik dari 130 ke 210. Dengan kata lain, pertumbuhan X2 memakan 80 kas untuk modal kerja. Proyeksi yang tidak menampung perilaku seperti ini akan terlihat jauh lebih kaya daripada usaha aslinya.

Karena itu arus kas bebas dinormalkan untuk X3 adalah **30**, bukan 96. Laba usaha bukan kas. Antara keduanya ada normalisasi (upah dan beban wajar), pajak, belanja modal, dan modal kerja. Perhitungan resminya ada di bab 2; kita memakainya sebagai masukan.

### Jembatan ilustrasi dari pendorong ke arus kas

Supaya kamu melihat bentuk model berbasis pendorong, berikut susunan bab 2 bagian 2.7 yang diteruskan sampai X7. Titik awal X3 sama persis: laba usaha dinormalkan 54, pajak 10% (hanya untuk hitungan, cek aturan terbaru), penyusutan 20, belanja modal 22, dan kenaikan modal kerja 16,8. Asumsi terusannya: penjualan tumbuh 8% per tahun; margin laba usaha dinormalkan tetap sekitar 6% (54 dari 907,2, jauh di bawah 11,4% di laporan); penyusutan dan belanja modal ikut naik 8% per tahun; modal kerja operasi tetap 25% dari penjualan (seperti X2: 210 dari 840).

```
FCF = laba usaha - pajak + penyusutan - belanja modal - kenaikan modal kerja
```

| Rp juta | X3 | X4 | X5 | X6 | X7 |
|---|---|---|---|---|---|
| Penjualan | 907,2 | 979,8 | 1.058,2 | 1.142,8 | 1.234,2 |
| Laba usaha dinormalkan | 54,0 | 58,3 | 63,0 | 68,0 | 73,5 |
| Pajak (10%) | 5,4 | 5,8 | 6,3 | 6,8 | 7,3 |
| Penyusutan | 20,0 | 21,6 | 23,3 | 25,2 | 27,2 |
| Belanja modal | 22,0 | 23,8 | 25,7 | 27,7 | 29,9 |
| Kenaikan modal kerja | 16,8 | 18,1 | 19,6 | 21,2 | 22,9 |
| **Arus kas bebas** | **29,8** | **32,2** | **34,8** | **37,5** | **40,5** |

Angka hasil pembulatan. Selisih kecil terhadap deret yang dipakai selanjutnya (30, lalu naik 8% per tahun) disebabkan 29,8 dibulatkan menjadi 30. Perhatikan pelajarannya: kenaikan modal kerja saja, sekitar 17 sampai 23 per tahun, lebih dari separuh arus kas yang tersisa. Kalau lama tagih bisa diturunkan, arus kas naik tanpa satu batang lilin pun tambahan.

Bab 2 meminta belanja modal 22 diperiksa di sini, karena angkanya hanya sedikit di atas penyusutan dan bersandar pada andaian bahwa belanja besar X2 sudah menyediakan kapasitas. Kalau andaian itu keliru dan belanja modal X3 ternyata 32, lalu selisih 10 itu ikut tumbuh 8% per tahun, arus kas X3 turun dari sekitar 30 menjadi 20. Dengan cara hitung bagian 3.4 dan 3.5, EV turun sekitar sepertiga, dari 185 menjadi sekitar 123, dan nilai pemilik dari sekitar 90 menjadi sekitar 28. Satu baris asumsi itu layak diperiksa ke lantai produksi sebelum angka apa pun disampaikan.

### Pertanyaan uji kapasitas

Penjualan tumbuh 8% selama lima tahun berarti volume kurang lebih menjadi 1,47 kali volume X2 bila harga tetap. Tanyakan:

- Apakah cetakan, tungku, dan ruang jemur cukup untuk itu?
- Apakah 3 sampai 4 karyawan masih cukup, atau perlu tambahan orang (yang menambah beban)?
- Apakah pemasok parafin bisa memenuhi?
- Apakah pasar menyerap, atau sebagian pertumbuhan hanya kenaikan harga?

Kalau sebagian dari 8% itu kenaikan harga, modal kerja dalam rupiah tetap naik, tetapi volume produksi tidak. Tuliskan pembagiannya. Kalau volume benar-benar naik melebihi kapasitas, belanja modal harus naik lebih dari yang ada di tabel.

### Pertumbuhan 8% bukan hak

Dari X1 ke X2 penjualan tumbuh 16,7%. Ada godaan memakai angka itu seterusnya. Jangan. Satu tahun tidak menunjukkan tren; bisa jadi ada satu pesanan besar atau kenaikan harga bahan yang diteruskan ke pelanggan. Asumsi 8% lebih hati-hati, tetapi tetap butuh pembenaran: pelanggan mana, kapasitas apa, harga apa. Untuk usaha kecil, proyeksi yang baik sering kali berupa daftar pelanggan yang diberi nama, bukan persentase.

## 3.4 Menghitung Nilai Sekarang Periode Proyeksi

### Asumsi bersama

Untuk seluruh mata kuliah ini, contoh Pelita Jaya memakai asumsi berikut (ilustrasi, Rp juta):

| Asumsi | Nilai |
|---|---|
| Arus kas bebas dinormalkan X3 | 30 |
| Pertumbuhan X4 sampai X7 | 8% per tahun |
| Pertumbuhan terminal | 4% |
| Tingkat diskonto | 22% |
| Utang berbunga akhir X2 (60 + 70) | 130 |
| Kas akhir X2 | 35 |

Tingkat 22% dijelaskan di bab 4. C03 bab 10 memakai contoh lain (tanggal lain, utang 28, WACC 17,5%), jadi hasilnya tidak bisa dibandingkan langsung. Perbedaan asumsi menghasilkan perbedaan nilai, dan itu memang tujuan latihan.

### Deret arus kas

```
FCF X3 = 30
FCF X4 = 30 x 1,08       = 32,40
FCF X5 = 32,40 x 1,08    = 34,99
FCF X6 = 34,99 x 1,08    = 37,79
FCF X7 = 37,79 x 1,08    = 40,81
```

Faktor diskonto tahun ke-t adalah 1 dibagi 1,22 pangkat t.

| Tahun | t | FCF | Faktor | Nilai sekarang |
|---|---|---|---|---|
| X3 | 1 | 30,00 | 0,8197 | 24,59 |
| X4 | 2 | 32,40 | 0,6719 | 21,77 |
| X5 | 3 | 34,99 | 0,5507 | 19,27 |
| X6 | 4 | 37,79 | 0,4514 | 17,06 |
| X7 | 5 | 40,81 | 0,3700 | 15,10 |
| **Jumlah** | | | | **97,79** |

Arus kas lima tahun bernilai nominal sekitar 176, tetapi nilai sekarangnya hanya 98. Tingkat diskonto tinggi menghukum uang yang jauh. Arus kas X7 sebesar 40,81 hanya bernilai 15,10 hari ini.

### Di Excel

Kalau arus kas ada di sel B5 sampai F5 dan tingkat di B1:

```
=NPV($B$1; B5:F5)
```

Fungsi NPV menganggap nilai pertama diterima satu periode dari sekarang, persis konvensi akhir tahun. Pemisah argumen (koma atau titik koma) tergantung pengaturan komputermu. Lebih aman membuat juga kolom faktor diskonto sendiri, lalu cocokkan jumlahnya dengan NPV. Kalau keduanya berbeda, ada rentang sel yang salah.

## 3.5 Terminal Value: Perpetuitas Bertumbuh

### Mengapa dibutuhkan

Usaha tidak berhenti di tahun kelima. **Terminal value** (TV) adalah nilai seluruh arus kas sesudah periode proyeksi, dihitung pada akhir tahun terakhir proyeksi. Cara yang paling umum: anggap arus kas tumbuh tetap selamanya (perpetuitas bertumbuh, sering disebut model Gordon).

```
TV pada akhir X7 = FCF(X8) / (r - g)
FCF(X8) = FCF(X7) x (1 + g)
```

Dengan r = 22% dan g = 4%:

```
FCF X8 = 40,81 x 1,04 = 42,45
TV     = 42,45 / (0,22 - 0,04) = 235,82
```

Nilai itu berada di akhir X7, jadi harus didiskontokan lagi ke hari ini dengan faktor tahun kelima:

```
PV TV = 235,82 x 0,3700 = 87,25
```

Dua kesalahan yang paling sering di langkah ini: memakai FCF X7 langsung di pembilang (lupa mengalikan 1 + g), dan mendiskontokan TV dengan faktor tahun keenam (seharusnya tahun kelima, karena rumus sudah menempatkan TV di akhir X7).

### Nilai usaha

```
EV = PV proyeksi + PV TV = 97,79 + 87,25 = 185,04
```

Jadi nilai usaha Pelita Jaya sekitar **Rp185 juta** pada akhir X2, dengan seluruh asumsi di atas.

### Seberapa besar porsi TV

```
Porsi TV = 87,25 / 185,04 = 47%
```

Hampir separuh nilai datang dari masa setelah X7. Angka ini lebih rendah daripada contoh C03 karena tingkat diskonto di sini lebih tinggi; semakin tinggi r, semakin kecil bobot masa jauh. Pada usaha yang tumbuh cepat dengan tingkat diskonto lebih rendah, porsi TV bisa jauh di atas separuh. Itu bukan kesalahan, tetapi peringatan bahwa sebagian besar jawabanmu bergantung pada bagian yang paling sedikit diketahui.

### Kepekaan terhadap g

| g terminal | EV |
|---|---|
| 2% | 174,8 |
| 4% | 185,0 |
| 6% | 197,8 |

Pada tingkat 22%, mengubah g empat poin hanya menggeser EV sekitar 23. Pada tingkat diskonto rendah, pergeseran yang sama jauh lebih besar, karena selisih r - g menyempit. Perhatikan: bila g mendekati r, penyebut mendekati nol dan TV melonjak tanpa batas. Rumus ini hanya bermakna bila g jauh di bawah r.

### Batas wajar untuk g

g adalah pertumbuhan **selamanya**. Tidak ada usaha yang tumbuh lebih cepat daripada ekonomi tempatnya berada selamanya, karena pada akhirnya ia akan lebih besar daripada ekonominya. Patokan yang lazim: g nominal tidak melebihi pertumbuhan ekonomi nominal jangka panjang, yang mencakup inflasi (cek perkiraan terbaru dari sumber resmi). Untuk pabrik kecil yang pasarnya terbatas, memakai g di bawah patokan itu bisa lebih jujur, bahkan mendekati inflasi saja.

Nilai g juga harus satu bahasa dengan r. Kalau r nominal (memuat inflasi), g juga nominal. Tingkat 22% dan g 4% adalah pasangan nominal.

## 3.6 Konsistensi Pertumbuhan dan Investasi

### Pertumbuhan butuh reinvestasi

Untuk tumbuh, usaha harus menanam sebagian laba kembali: alat, persediaan, piutang. Hubungannya:

```
g = tingkat reinvestasi x imbal hasil atas modal baru
```

Tingkat reinvestasi adalah bagian laba usaha setelah pajak yang dipakai untuk investasi neto (belanja modal dikurangi penyusutan, ditambah kenaikan modal kerja). Imbal hasil atas modal baru (sering disingkat RONIC, return on new invested capital) adalah tambahan laba yang diperoleh dari setiap rupiah investasi itu.

Dibalik:

```
Tingkat reinvestasi = g / RONIC
```

Rumus terminal yang memasukkan hubungan ini:

```
TV = NOPAT(N+1) x (1 - g / RONIC) / (r - g)
```

NOPAT adalah laba usaha setelah pajak. Kekuatan rumus ini: kamu tidak bisa lagi mengasumsikan pertumbuhan tanpa membayar investasinya.

### Uji pada Pelita Jaya

Misalkan kita menganggap arus kas terminal 42,45 konsisten dengan imbal hasil atas modal baru yang sama dengan tingkat diskonto, 22%. Maka reinvestasi = 4% / 22% = 18,2%, dan NOPAT X8 yang tersirat sekitar 51,9 (karena 51,9 x (1 - 0,182) = 42,45).

Sekarang ubah RONIC, dengan NOPAT X8 tetap 51,9:

| RONIC | TV | Catatan |
|---|---|---|
| 15% | 211,4 | Pertumbuhan menghancurkan nilai |
| 22% | 235,8 | Pertumbuhan netral |
| 30% | 249,8 | Pertumbuhan menambah nilai |
| 50% | 265,2 | Perlu keunggulan yang kuat |

Ada dua hal yang penting. Pertama, bila RONIC sama dengan tingkat diskonto, pertumbuhan tidak menambah atau mengurangi nilai; TV sama saja dengan NOPAT dibagi r, berapa pun g. Kedua, bila RONIC di bawah tingkat diskonto, tumbuh justru **mengurangi** nilai. Kalau sebuah usaha meminjam untuk tumbuh dengan hasil di bawah biaya modalnya, pemilik menjadi lebih miskin walaupun penjualan naik. Ini hal yang sering tidak disadari pemilik usaha yang bangga dengan omzet.

Bandingkan dengan jembatan bagian 3.3. Di sana NOPAT X8 sekitar 68,8, bukan 51,9. Kalau arus kas terminal hanya 42,45, berarti sekitar 26 dari 68,8 ditanam kembali (38%), dan untuk tumbuh 4% itu menyiratkan RONIC hanya sekitar 10%, jauh di bawah 22%. Jadi kasus dasar 185 secara tersirat berhati-hati: ia menganggap investasi masa terminal tetap seberat masa tumbuh 8%. Tabel di atas menguji pengaruh RONIC pada NOPAT 51,9 saja, bukan pada jembatan itu.

RONIC yang jauh di atas r selamanya berarti usaha punya keunggulan yang tidak bisa ditiru. Untuk pabrik lilin kecil, klaim itu perlu bukti yang sangat kuat.

### Arus kas tahun terminal harus dinormalkan

Ada jebakan halus. Di periode proyeksi penjualan tumbuh 8%, sehingga kenaikan modal kerja besar. Di masa terminal pertumbuhan turun ke 4%, sehingga kenaikan modal kerja jauh lebih kecil, dan arus kas semestinya melompat. Rumus "FCF X7 x 1,04" tidak menangkap lompatan itu.

Dalam jembatan ilustrasi bagian 3.3, bila X8 dihitung ulang dengan pertumbuhan 4%:

```
Penjualan X8          = 1.234,2 x 1,04 = 1.283,6
Laba usaha setelah pajak = 73,5 x 1,04 x 90% = 68,8
Penyusutan            = 28,3
Belanja modal         = 31,1
Kenaikan modal kerja  = 25% x (1.283,6 - 1.234,2) = 12,3
FCF X8                = sekitar 53,6
TV                    = 53,6 / 0,18 = 297,7
PV TV                 = 297,7 x 0,3700 = 110,2
EV                    = 97,8 + 110,2 = sekitar 208
```

EV menjadi sekitar 208, bukan 185. Mana yang benar? Tergantung apakah penghematan modal kerja dan investasi itu memang terjadi. Bila kamu yakin pertumbuhan melambat dan belanja modal tidak perlu naik, hitungan normalisasi lebih tepat. Bila kamu ragu, dasar yang lebih rendah (185) adalah pilihan hati-hati. Yang tidak boleh: memakai satu cara tanpa menyebutnya. Kita tetap memakai **185** sebagai kasus dasar bersama, dan mencatat bahwa ada ruang ke atas.

Kesalahan yang berlawanan juga ada: tahun terakhir kebetulan tanpa belanja modal, lalu angka itu diperpanjang selamanya. Terminal value harus memakai arus kas "rata-rata sepanjang siklus", termasuk penggantian alat.

## 3.7 Memeriksa Terminal Value dengan Cara Lain

### Multiple tersirat

Bagi TV dengan ukuran arus kas atau laba:

```
TV / FCF X8 = 1 / (r - g) = 1 / 0,18 = 5,6 kali
TV / FCF X7 = 235,8 / 40,81 = 5,8 kali
```

Lalu tanyakan: apakah pembeli akan membayar kelipatan seperti itu untuk usaha sejenis pada saat itu? Metode pembanding dibahas di bab 5. Sebagian praktisi menghitung TV langsung dari multiple (exit multiple). Itu sah sebagai pemeriksaan, tetapi hati-hati: bila multiple diambil dari perusahaan publik yang jauh lebih besar, kamu memasukkan optimisme dan likuiditas yang tidak dimiliki usaha kecil. Bila kamu memakai keduanya dan hasilnya jauh berbeda, jelaskan sebabnya, jangan dirata-ratakan diam-diam.

### EV terhadap laba

Bandingkan EV dengan laba X2:

```
EV / laba usaha X2 = 185,04 / 96 = 1,9 kali
EV / (laba usaha + penyusutan) = 185,04 / 116 = 1,6 kali
```

Itu rendah. Apakah salah? Belum tentu, tetapi harus dijelaskan. Ada tiga sebab. Pertama, arus kas yang dipakai (30) hanya sekitar 31% dari laba usaha 96; sisanya terserap normalisasi, pajak, belanja modal, dan modal kerja. Kedua, tingkat diskonto 22% mencerminkan risiko usaha kecil. Ketiga, pertumbuhan terminal hanya 4%. Kalau menurutmu nilai 1,9 kali laba tidak masuk akal, periksa jembatan 96 ke 30 di bab 2 lebih dulu, bukan menurunkan tingkat diskonto sampai angkanya terasa enak.

### Bandingkan dengan modal yang tertanam

Modal yang tertanam di operasi pada akhir X2 sekitar:

```
Piutang + persediaan + aset tetap - utang usaha = 120 + 160 + 185 - 70 = 395
```

Nilai DCF (185) jauh di bawah modal yang tertanam (395). Artinya, menurut asumsi ini, usaha belum menghasilkan imbal hasil yang sebanding dengan modalnya pada tingkat 22%. Itu temuan penting, bukan kegagalan model. Ada tiga kemungkinan: arus kas dinormalkan terlalu rendah; ada modal yang menganggur (piutang menua, stok mati, aset tak terpakai); atau memang usahanya menghasilkan di bawah biaya modal. Kemungkinan kedua sering paling mudah diperbaiki. Pendekatan aset di bab 6 membantu menguji apakah aset itu bisa dijual atau dipakai lebih baik.

## 3.8 Periode yang Lebih Panjang dan Pertumbuhan Bertahap

### Pengaruh panjang proyeksi

Dengan pertumbuhan 8% diperpanjang selama N tahun, lalu 4%:

| Tahun proyeksi | EV | Porsi TV |
|---|---|---|
| 3 | 177,0 | 63% |
| 5 | 185,0 | 47% |
| 7 | 191,4 | 36% |
| 10 | 198,4 | 24% |

Nilai naik bukan karena tambahan pengetahuan, tetapi karena asumsi bahwa 8% bertahan lebih lama. Porsi TV turun sehingga terlihat "lebih dapat diandalkan", padahal asumsi yang rapuh hanya dipindahkan ke proyeksi.

### Tiga tahap

Kalau peralihan dari 8% ke 4% terasa terlalu mendadak, gunakan tahap peralihan. Misalnya setelah X7 tumbuh 7% di X8, 6% di X9, dan 5% di X10, baru 4% selamanya. Arus kas: 43,7; 46,3; 48,6. TV pada akhir X10 = 48,6 x 1,04 / 0,18 = 280,8. EV menjadi sekitar 189,7. Bedanya dengan 185 hanya sekitar 5, menunjukkan bahwa di tingkat diskonto setinggi ini, bentuk peralihan tidak terlalu menentukan. Jangan menambah kerumitan yang tidak mengubah keputusan.

### Arus kas negatif

Usaha yang sedang membangun sering punya arus kas bebas negatif di awal. DCF tetap berlaku: nilai negatif didiskontokan seperti biasa. Yang perlu diperiksa: apakah ada uang untuk menutup masa negatif itu? Nilai positif di atas kertas tidak berarti apa-apa bila usaha kehabisan kas di tahun kedua. Hitung jumlah dana yang dibutuhkan sebagai bagian terpisah (proyeksi kas, FIN2 bab 2).

Contoh Studio Kanvas (fiktif, ilustrasi terpisah, Rp juta, tingkat diskonto 30%, g 5%):

| Tahun | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| FCF | (40) | (10) | 30 | 60 | 80 |
| Nilai sekarang | (30,8) | (5,9) | 13,7 | 21,0 | 21,5 |

Jumlah nilai sekarang periode proyeksi hanya sekitar 19,5. TV = 80 x 1,05 / (0,30 - 0,05) = 336, dan nilai sekarangnya sekitar 90,5. EV sekitar 110, dengan porsi TV sekitar 82%. Nilai hampir sepenuhnya bergantung pada hal yang belum terjadi. Untuk kasus seperti ini, satu angka dasar menyesatkan; lebih jujur memberi beberapa skenario dengan peluang (bab 8).

## 3.9 Dari Nilai Usaha ke Nilai Pemilik

### Jembatan

```
Nilai ekuitas = EV - utang berbunga + kas berlebih + aset non-operasi - kewajiban lain yang belum dihitung
```

Untuk Pelita Jaya pada akhir X2:

```
Nilai ekuitas = 185,04 - 130 + 35 = sekitar 90
```

Jadi nilai porsi seluruh pemilik menurut DCF sekitar **Rp90 juta**, sementara ekuitas buku 300. Selisih sebesar itu harus dijelaskan kepada keluarga dengan hati-hati. Nilai buku adalah catatan historis; DCF adalah pandangan ke depan pada tingkat risiko tertentu. Keduanya menjawab pertanyaan berbeda.

Perhatikan juga betapa peka nilai ekuitas. Utang 130 besar dibanding EV 185, sehingga kesalahan 10% pada EV (sekitar 18,5) mengubah nilai pemilik sekitar 20%. Ini yang disebut pengungkit (leverage): utang membuat nilai pemilik bergoyang lebih keras daripada nilai usaha.

### Kas berlebih dan kas operasi

Contoh ini menganggap seluruh kas 35 berlebih, sesuai asumsi bersama. Dalam praktik usaha butuh kas minimum untuk bayar gaji dan bahan. Bila sebagian dari 35 adalah kas yang harus tetap ada, kurangi dari tambahan itu. Misalnya kas minimum 25, maka kas berlebih 10 dan nilai ekuitas menjadi 65. Tulis anggapan yang kamu pakai, karena pengaruhnya besar pada usaha kecil.

### Hal yang sering lupa di jembatan

- Utang dari keluarga atau pemilik yang dicatat sebagai pinjaman: ikut mengurangi nilai bila memang harus dibayar.
- Kewajiban kepada karyawan yang belum dicatat (cek aturan ketenagakerjaan terbaru).
- Uang muka pelanggan yang barangnya belum dikirim: pastikan biaya mengirimnya ada di proyeksi.
- Aset pribadi yang tercatat di usaha (misalnya kendaraan keluarga): keluarkan atau perlakukan sebagai aset non-operasi, tetapi jangan dua kali.

### Membalik hitungan

Kalau seseorang menawar ekuitas 300 (sama dengan nilai buku), EV yang tersirat adalah 300 + 130 - 35 = 395. Dengan tingkat 22% dan g yang sama, arus kas X3 harus sekitar:

```
395 / 185,04 x 30 = sekitar 64
```

Arus kas pertama harus lebih dari dua kali lipat. Bisakah? Dari mana? Penurunan lama tagih, harga yang lebih baik, pengurangan cacat? Cara ini mengubah perdebatan "harganya berapa" menjadi "apa yang harus terjadi", yang jauh lebih berguna di meja makan.

## 3.10 Contoh Terpadu: Nilai dari Memperbaiki Penagihan

Model yang sudah jadi bisa dipakai untuk menimbang tindakan, dan inilah kegunaannya yang paling praktis. Ambil satu pertanyaan: berapa tambahan nilai bila Pelita Jaya menurunkan modal kerja dari 25% menjadi 22% dari penjualan, terutama dengan menurunkan lama tagih dari 52 ke sekitar 40 hari? Cara menagih dan batas kredit dibahas di FIN2 bab 3; di sini kita hanya menghitung akibatnya.

### Langkah 1: pisahkan pengaruh sekali dan pengaruh berkelanjutan

Pada akhir X2 modal kerja operasi 210. Kalau pada akhir X3 rasionya 22% dari penjualan 907,2, modal kerja menjadi 199,6. Jadi modal kerja turun 10,4, padahal pada rasio 25% ia akan naik 16,8. Selisih di X3 adalah:

```
Tambahan FCF X3 = 16,8 + 10,4 = 27,2
```

Itu pelepasan yang terjadi sekali. Pada tahun-tahun berikutnya manfaatnya hanya dari kenaikan modal kerja yang lebih kecil: 3% dari tambahan penjualan, yaitu sekitar 2,2 sampai 2,7 per tahun.

### Langkah 2: diskontokan

| Tahun | Tambahan FCF | Nilai sekarang |
|---|---|---|
| X3 | 27,2 | 22,3 |
| X4 | 2,2 | 1,5 |
| X5 | 2,4 | 1,3 |
| X6 | 2,5 | 1,1 |
| X7 | 2,7 | 1,0 |
| Terminal (nilai sekarang) | | 3,0 |
| **Jumlah** | | **30,3** |

Nilai terminal tambahan dihitung dari penghematan modal kerja pada pertumbuhan 4%: sekitar 1,5 per tahun, dibagi 0,18, lalu didiskontokan lima tahun.

Hasilnya, EV naik dari 185 menjadi sekitar 215, dan nilai ekuitas dari sekitar 90 menjadi sekitar 120. Kenaikan nilai pemilik sekitar sepertiga, tanpa satu batang lilin tambahan.

### Langkah 3: tanyakan apa yang bisa salah

- Apakah pelanggan akan pergi bila tempo diperketat? Kalau penjualan turun, sebagian manfaat hilang. Hitung juga skenario penjualan lebih rendah.
- Apakah biaya menagih (waktu Dina, potongan pelunasan cepat) sudah dikurangkan?
- Apakah rasio 22% bisa dipertahankan, atau kembali ke 25% setelah semangat awal hilang? Bila kembali, pengaruh sekali itu berbalik menjadi beban.
- Apakah persediaan juga bisa diturunkan tanpa kehabisan bahan saat musim ramai?

Perhatikan bahwa sebagian besar nilai (22,3 dari 30,3) berasal dari pelepasan sekali di tahun pertama. Itu uang sungguhan, tetapi jangan menghitungnya berulang di setiap tahun. Kesalahan "pelepasan sekali diperlakukan sebagai penghematan tahunan" bisa menaikkan nilai berkali lipat tanpa dasar.

## 3.11 Menyusun Lembar Asumsi dan Uji Kewajaran

Sebelum menyampaikan angka kepada siapa pun, buat satu halaman yang memuat:

- Tanggal valuasi dan sumber angka (laporan mana).
- Konvensi waktu (akhir atau pertengahan tahun).
- Tabel pendorong dengan alasan satu baris masing-masing.
- Tingkat diskonto dan alasannya (bab 4).
- g terminal dan alasannya.
- EV, porsi TV, jembatan ke ekuitas.
- Hal yang belum diketahui.

Lalu jalankan uji berikut:

1. Apakah penjualan tahun terakhir bisa diproduksi dengan kapasitas yang diinvestasikan?
2. Apakah margin terakhir lebih tinggi daripada yang pernah tercapai? Bila ya, apa buktinya?
3. Apakah modal kerja bergerak sejalan dengan penjualan?
4. Apakah belanja modal setidaknya sebanding dengan penyusutan dalam jangka panjang?
5. Apakah g di bawah r dengan jarak cukup?
6. Apakah RONIC tersirat masuk akal?
7. Apakah nilai sebanding dengan modal tertanam dan dengan laba?

Satu lagi: tulis ulang hasil sebagai rentang. "Nilai pemilik sekitar Rp65 sampai 115 juta, tergantung perlakuan kas dan arus kas terminal" lebih jujur daripada "Rp90.041.739".

### Kebiasaan yang membantu

- Simpan setiap versi dengan tanggal, sehingga kamu bisa melihat asumsi mana yang berubah.
- Bandingkan proyeksi dengan kenyataan setiap tahun. Proyeksi yang tidak pernah ditinjau tidak mengajarkan apa pun.
- Jangan membentuk asumsi mundur dari angka yang diinginkan. Bila seseorang ingin nilai 300, tunjukkan apa yang harus terjadi, bukan memutar tombol.

## 3.12 Studi Kasus

### Kasus 1: Proyeksi yang terlalu mulus

Dina (fiktif) diminta menghitung nilai untuk pembicaraan keluarga. Ia membuat proyeksi penjualan tumbuh 17% selama lima tahun, margin naik ke 15%, dan belanja modal sama dengan penyusutan. Hasilnya EV di atas 400.

Masalahnya ada di tiga tempat. Penjualan 17% selama lima tahun berarti sekitar 2,2 kali lipat penjualan X2; cetakan dan tenaga tidak mungkin tetap. Margin 15% tidak pernah tercapai (X1 12,5%, X2 11,4%). Belanja modal sama dengan penyusutan berarti tidak ada tambahan kapasitas. Perbaikannya: turunkan pertumbuhan, tambahkan belanja modal yang sejalan, buat margin mengikuti bukti, dan sertakan kenaikan modal kerja. Pelajaran: ketidakkonsistenan antar-baris lebih berbahaya daripada satu angka yang salah.

### Kasus 2: Tahun terakhir yang kebetulan murah

Seorang penasihat (fiktif) menghitung TV untuk bengkel kecil dengan tahun terakhir tanpa belanja modal, karena semua mesin baru dibeli setahun sebelumnya. Arus kas tahun itu 60, padahal rata-rata sepanjang siklus penggantian hanya 40. Dengan r 22% dan g 4%:

```
TV dengan 60 = 60 x 1,04 / 0,18 = 346,7
TV dengan 40 = 40 x 1,04 / 0,18 = 231,1
```

Selisih 115,6 di akhir periode, atau sekitar 43 nilai sekarang bila periode lima tahun. Pembeli yang tidak memeriksa akan membayar untuk mesin yang akan rusak. Cara memeriksanya: minta daftar aset, tanggal beli, dan perkiraan penggantian; hitung belanja modal rata-rata per tahun.

### Kasus 3: Produk AI Studio Kanvas

Raka (fiktif) ingin menilai produk berbasis AI dengan DCF. Sinta mengingatkan bahwa arus kas tahun 4 dan 5 bergantung pada pelanggan yang belum ada dan harga layanan model AI yang berubah cepat (cek yang terbaru). Bayu mengusulkan menaikkan tingkat diskonto menjadi 60% agar "aman".

Menaikkan tingkat diskonto sampai angkanya terasa hati-hati menyembunyikan asumsi sebenarnya. Lebih jernih: buat tiga skenario (gagal, sedang, berhasil) dengan arus kas berbeda dan peluang yang ditulis, lalu diskontokan pada tingkat yang wajar (bab 4 dan bab 8). Tambahkan batas dana: berapa yang sanggup hilang bila skenario gagal terjadi. Keputusan yang tepat bisa berupa uji kecil berbayar sebelum membangun penuh, sehingga asumsi berubah menjadi data.

## 3.13 Kesalahan Umum

- **Memperpanjang laju tahun terbaik.** Satu tahun tumbuh tinggi bukan tren.
- **Menganggap laba sama dengan arus kas.** Laba usaha 96 dan arus kas bebas 30 adalah dua hal berbeda.
- **Lupa (1 + g) di TV**, atau mendiskontokan TV dengan faktor tahun yang salah.
- **g mendekati atau melebihi pertumbuhan ekonomi.** TV membengkak tanpa dasar.
- **Mencampur nominal dan riil.** g memuat inflasi tetapi r tidak, atau sebaliknya.
- **Pertumbuhan tanpa investasi.** Penjualan naik, tetapi belanja modal dan modal kerja diam.
- **Tahun terminal tidak normal.** Alat baru, pesanan luar biasa, atau penghematan sementara diperpanjang selamanya.
- **Kas dan utang pada tanggal berbeda.**
- **Menghitung dua kali.** Utang usaha sudah ada di modal kerja, lalu dikurangkan lagi.
- **Satu angka tanpa rentang.** Ketelitian semu menimbulkan keyakinan palsu.
- **Menyetel asumsi demi hasil yang diinginkan.** Ini bukan valuasi, tetapi pembenaran. Di pembicaraan jual beli, mengubah angka untuk mengelabui pihak lain juga masalah etika dan bisa berujung sengketa.

## Rangkuman

DCF menilai usaha dari arus kas bebas masa depan yang didiskontokan. Tetapkan tanggal valuasi dan konvensi waktu, lalu bangun proyeksi dari pendorong yang punya alasan, dengan modal kerja dan belanja modal yang sejalan dengan pertumbuhan. Terminal value dengan perpetuitas bertumbuh adalah FCF tahun berikutnya dibagi (r - g), lalu didiskontokan dari akhir periode proyeksi. Ia harus konsisten dengan hubungan g sama dengan reinvestasi kali RONIC, dan diperiksa dengan multiple tersirat, modal tertanam, serta perbandingan dengan laba. Pada contoh Pelita Jaya, EV sekitar 185, porsi TV 47%, dan nilai pemilik sekitar 90 setelah mengurangi utang 130 dan menambah kas 35. Angka itu bergantung pada asumsi, dan temuan bahwa nilainya di bawah modal tertanam justru paling berguna untuk ditindaklanjuti.

## Glosarium

- **Arus kas bebas (FCF)**: kas yang tersedia bagi seluruh penyedia dana setelah operasi dan investasi.
- **DCF**: metode menilai dari arus kas masa depan yang didiskontokan.
- **Tanggal valuasi**: hari acuan semua nilai sekarang.
- **Konvensi pertengahan tahun**: anggapan arus kas diterima di tengah tiap tahun.
- **Pendorong (driver)**: hal nyata yang menentukan angka proyeksi.
- **Terminal value**: nilai arus kas setelah periode proyeksi, pada akhir tahun terakhir.
- **Perpetuitas bertumbuh**: arus kas tak berujung dengan pertumbuhan tetap.
- **g**: laju pertumbuhan terminal.
- **RONIC**: imbal hasil atas modal baru yang diinvestasikan.
- **NOPAT**: laba usaha setelah pajak.
- **Tingkat reinvestasi**: bagian NOPAT yang diinvestasikan kembali secara neto.
- **Enterprise value (EV)**: nilai kegiatan usaha bagi semua penyedia dana.
- **Nilai ekuitas**: nilai bagian pemilik setelah utang dan kas diperhitungkan.
- **Multiple tersirat**: kelipatan yang muncul dari hasil hitungan.

## Soal Latihan

Jawab sebelum membuka kunci. Tingkat diskonto dan angka lain tercantum di tiap soal.

### A. Konsep

1. Jelaskan mengapa terminal value didiskontokan dengan faktor tahun terakhir proyeksi, bukan tahun sesudahnya.
2. Apa yang terjadi pada nilai bila imbal hasil atas modal baru di bawah tingkat diskonto, sementara pertumbuhan dinaikkan? Jelaskan dengan logika.
3. Mengapa memperpanjang periode proyeksi dengan pertumbuhan tinggi menurunkan porsi terminal value tetapi tidak membuat hasil lebih andal?
4. Sebutkan tiga pemeriksaan untuk terminal value dan apa yang dideteksi masing-masing.
5. Mengapa nilai ekuitas lebih peka daripada EV bila usaha berutang besar?

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah, Rp juta, konvensi akhir tahun kecuali disebut lain.

6. Arus kas bebas tahun 1 sampai 3 adalah 50, 55, 60. Tingkat diskonto 20%, g setelah tahun 3 sebesar 5%. Hitung PV arus kas, TV pada akhir tahun 3, PV TV, EV, dan porsi TV.
7. Dari soal 6, utang berbunga 70 dan kas berlebih 15. Hitung nilai ekuitas. Lalu hitung perubahan nilai ekuitas dalam persen bila EV turun 10%.
8. NOPAT tahun terminal pertama 80, r 20%, g 4%. Hitung TV dengan RONIC 15%, 20%, dan 40%. Apa kesimpulanmu?
9. Penjualan tahun dasar 600 tumbuh 10% per tahun selama dua tahun. Margin laba usaha 10%, pajak 10% (hitungan saja), penyusutan 12 dan 13, belanja modal 20 dan 22, modal kerja 20% dari penjualan. Hitung FCF dua tahun itu.
10. Arus kas tahun 1 sampai 5 masing-masing 40. Tingkat 22%. Hitung PV dengan konvensi akhir tahun dan pertengahan tahun. Berapa selisih persennya?

### C. Kasus

11. Keluarga (fiktif) mendapat tawaran membeli seluruh ekuitas usaha mereka sebesar 250. Utang berbunga 90, kas 20, FCF tahun depan 45, pertumbuhan 6% selama empat tahun berikutnya, g terminal 4%, tingkat diskonto 22%. Nilai tawaran itu dibandingkan DCF, dan tulis apa yang perlu diperiksa sebelum menjawab.
12. Seorang teman memperlihatkan model aplikasi: penjualan tumbuh 60% per tahun selama tujuh tahun, margin 30%, tanpa belanja modal atau modal kerja, g terminal 9%, diskonto 18%. Tulis tinjauanmu: kesalahan apa yang ada, urutan prioritas perbaikannya, dan pertanyaan yang akan kamu ajukan.

## Tugas Lapangan: DCF Pertama untuk Usahamu

Pilih pabrik lilin keluarga atau usaha software. Kerjakan di spreadsheet.

1. Tulis tanggal valuasi dan sumber angka. Kalau catatan belum lengkap, buat daftar apa yang hilang dan pakai perkiraan yang diberi label.
2. Susun pendorong untuk lima tahun, masing-masing dengan alasan satu kalimat. Untuk pabrik lilin, tanyakan kepada Pak Hasan atau ayahmu soal kapasitas, alat yang akan diganti, dan musim.
3. Hitung arus kas bebas (bab 2), PV, TV, EV, dan nilai ekuitas.
4. Jalankan tujuh uji kewajaran di bagian 3.11.
5. Buat tabel tiga nilai g dan tiga tingkat diskonto.
6. Tulis satu halaman yang menjawab: asumsi mana yang paling menentukan, apa yang belum kamu ketahui, dan satu tindakan operasional yang bisa menaikkan arus kas.

Jangan menunjukkan angka kepada keluarga sebagai "harga usaha". Sampaikan sebagai peta asumsi yang akan diperbarui. Bila angka keluarga bersifat pribadi, jangan masukkan ke layanan daring yang tidak kamu percayai.

## Bacaan Lanjutan

- McKinsey & Company (Koller, Goedhart, Wessels), *Valuation: Measuring and Managing the Value of Companies*. Rujukan utama untuk proyeksi dan terminal value.
- Aswath Damodaran, *Investment Valuation*. Lengkap, termasuk usaha muda dan usaha yang sulit dinilai.
- Aswath Damodaran, *The Little Book of Valuation*. Pengantar ringkas.
- Shannon P. Pratt dan Alina V. Niculita, *Valuing a Business*. Banyak membahas usaha tertutup.
