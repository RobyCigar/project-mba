# Bab 3. Likuiditas dan Solvabilitas

> FIN1 Analisis Laporan Keuangan, bab 3. C01 bab 10 sudah mengenalkan current ratio, quick ratio, debt to equity, dan times interest earned. Bab ini tidak mengulang pengenalan itu, melainkan menguji seberapa jauh angka-angka tersebut bisa dipercaya, dan apa yang harus dilihat ketika tidak bisa. Profitabilitas dibahas di bab 2, perputaran persediaan dan piutang di bab 4, arus kas di bab 5. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan pertanyaan likuiditas dari pertanyaan solvabilitas, dan menjelaskan mengapa usaha yang satu bisa bermasalah tanpa yang lain.
2. Menilai mutu tiap komponen aset lancar sebelum memasukkannya ke rasio.
3. Menghitung rasio likuiditas, defensive interval, dan rasio solvabilitas, termasuk beberapa versi definisinya.
4. Menjelaskan batas tafsir setiap rasio: kapan angka yang bagus menipu dan angka yang jelek tidak apa-apa.
5. Membaca jadwal jatuh tempo, kewajiban yang tidak tampak di neraca, dan syarat pinjaman (covenant).
6. Menguji ketahanan usaha dengan skenario sederhana.
7. Menulis kesimpulan yang menyatakan apa yang diketahui, apa yang diperkirakan, dan apa yang belum diketahui.

## Cara Belajar Bab Ini

Siapkan sembilan sampai sepuluh jam. Buat spreadsheet berisi neraca dan laba rugi Pelita Jaya X1 dan X2 di bawah, lalu kerjakan semua rasio dengan rumus sel, bukan mengetik angka hasil. Setelah itu, ubah satu angka (misalnya piutang) dan lihat rasio mana yang bergerak. Latihan kecil ini mengajarkan lebih banyak daripada menghafal rumus.

Bila waktumu sempit, utamakan 3.3, 3.4, 3.6, 3.9, dan 3.11. Bagian lain memperdalam.

## 3.1 Dua Pertanyaan yang Berbeda

**Likuiditas** (liquidity) menanyakan apakah usaha bisa membayar kewajibannya saat jatuh tempo, terutama dalam beberapa minggu atau bulan ke depan. **Solvabilitas** (solvency) menanyakan apakah usaha, dalam jangka panjang, menanggung utang yang masuk akal dibanding aset, modal, dan kemampuannya menghasilkan kas.

Keduanya berhubungan tetapi tidak sama. Usaha bisa solvabel tetapi tidak likuid: asetnya jauh lebih besar daripada utangnya, tetapi sebagian besar berupa tanah, bangunan, atau piutang yang baru cair berbulan-bulan lagi, sedangkan gaji jatuh tempo Jumat. Sebaliknya, usaha bisa likuid tetapi tidak solvabel: kasnya cukup untuk beberapa bulan karena baru meminjam, padahal usahanya merugi terus dan utangnya melampaui kemampuan bayar.

| Pertanyaan | Likuiditas | Solvabilitas |
|---|---|---|
| Rentang waktu | Hari sampai satu tahun | Beberapa tahun |
| Yang dibandingkan | Aset yang cepat jadi kas dan kewajiban dekat | Utang dan modal, serta laba atau kas dan beban utang |
| Penanya utama | Supplier, karyawan, bank jangka pendek | Bank jangka panjang, pemilik, calon penerus |
| Kegagalan tampak sebagai | Telat bayar, cek ditolak, pinjaman darurat | Utang tidak terbayar, modal habis |

Di usaha kecil, kegagalan likuiditas jarang datang tiba-tiba dari neraca. Ia datang dari urutan: piutang terlambat, lalu pembayaran supplier ditunda, lalu upah mundur. Karena itu analis likuiditas yang baik tidak hanya menghitung rasio, tetapi juga menanyakan urutan pembayaran minggu depan.

### Mengapa tidak cukup satu angka

Tidak ada rasio tunggal yang menjawab "apakah usaha ini aman?". Setiap rasio menyederhanakan. Current ratio menganggap semua aset lancar setara; kenyataannya tidak. Debt to equity menganggap modal dicatat pada nilai yang benar; kenyataannya pada biaya historis. Analisis yang baik memakai beberapa rasio, membacanya bersama, lalu mencari bukti di luar angka.

## 3.2 Data Contoh Berjalan

Bab ini memakai Pabrik Lilin Pelita Jaya dalam contoh berjalan dua tahun, X1 dan X2 (angka ilustrasi, Rp juta). Pak Hasan adalah pemilik dan Dina anaknya.

| Laba rugi | X1 | X2 |
|---|---|---|
| Penjualan | 720 | 840 |
| Harga pokok penjualan (HPP) | 468 | 563 |
| Laba kotor | 252 | 277 |
| Beban usaha (termasuk penyusutan 18 dan 20) | 162 | 181 |
| Laba usaha | 90 | 96 |
| Beban bunga | 8 | 12 |
| Pajak | 8 | 9 |
| Laba bersih | 74 | 75 |

| Neraca akhir tahun | X1 | X2 |
|---|---|---|
| Kas | 60 | 35 |
| Piutang usaha | 70 | 120 |
| Persediaan | 110 | 160 |
| Aset tetap neto | 160 | 185 |
| **Total aset** | **400** | **500** |
| Utang usaha | 50 | 70 |
| Utang bank jangka pendek | 30 | 60 |
| Utang bank jangka panjang | 60 | 70 |
| Ekuitas | 260 | 300 |
| **Total liabilitas dan ekuitas** | **400** | **500** |

Ekuitas bergerak dari 260 menjadi 300 karena laba 75 dikurangi pengambilan pemilik 35. Tidak ada setoran modal.

Kita menganggap seluruh utang bank jangka pendek jatuh tempo dalam setahun dan sudah memuat porsi lancar pinjaman jangka panjang. Kalau di usahamu porsi lancar belum dipisahkan, pisahkan dulu. Ini salah satu kesalahan yang paling sering membuat rasio likuiditas tampak terlalu baik.

Sekilas, X2 lebih besar di hampir semua hal: penjualan, laba, aset, ekuitas. Yang turun hanya kas. Bab ini menunjukkan mengapa kata "hanya" di situ berbahaya.

## 3.3 Mutu Aset Lancar Sebelum Rasio

Rasio likuiditas membagi "sumber" dengan "kewajiban". Mutu sumber menentukan arti hasilnya. Sebelum membagi, periksa satu per satu.

| Pos | Pertanyaan mutu | Contoh masalah |
|---|---|---|
| Kas dan bank | Bebas dipakai? Ada yang dijaminkan atau dititipkan? | Uang muka pelanggan bercampur, rekening pribadi |
| Piutang | Berapa umurnya? Terkumpul di siapa? Ada sengketa? | Satu toko memegang sebagian besar piutang |
| Persediaan | Laku? Rusak? Usang? Dinilai berapa? | Lilin varian musiman yang tersisa |
| Uang muka dan biaya dibayar di muka | Bisa jadi kas? | Tidak; hanya menghemat pembayaran nanti |
| Piutang pemilik atau keluarga | Benar-benar akan dibayar? | "Pinjaman" keluarga tanpa jadwal |

Pinjaman kepada pemilik atau keluarga yang dicatat sebagai aset lancar adalah contoh klasik. Kalau tidak ada jadwal dan tidak ada niat membayar, ia sebenarnya pengambilan pemilik. Bab 6 membahas cara menormalkannya. Untuk sekarang, keluarkan dari rasio likuiditas.

### Likuiditas bertahap

Aset lancar punya "jarak" berbeda menuju kas:

1. Kas dan setara kas: sudah siap.
2. Piutang lancar: siap setelah ditagih.
3. Persediaan barang jadi: harus dijual dulu, lalu ditagih.
4. Barang dalam proses dan bahan baku: harus diproduksi, dijual, lalu ditagih.

Semakin jauh jaraknya, semakin besar ketidakpastian nilainya. Persediaan Pelita Jaya X2 sebesar 160 adalah lebih dari separuh aset lancar 315. Rasio yang memperlakukan semuanya sama akan memberi gambaran terlalu cerah.

### Penyesuaian dengan potongan

Analis, terutama bank, kadang memotong nilai aset menurut mutunya. Potongan ini disebut **haircut**. Contoh (ilustrasi, bukan standar): kas dihitung penuh, piutang 90%, persediaan 50%.

```
Sumber disesuaikan X2 = 35 + 0,9 x 120 + 0,5 x 160 = 35 + 108 + 80 = 223
Rasio disesuaikan     = 223 / 130 = 1,72
```

Angka 1,72 jauh di bawah current ratio 2,42. Persentase potongannya bukan hukum. Yang penting adalah kamu menyebutkan asumsinya, lalu menguji apakah kesimpulan berubah bila asumsinya lebih keras. Misalnya persediaan hanya 30% dan piutang 80%:

```
35 + 0,8 x 120 + 0,3 x 160 = 35 + 96 + 48 = 179
179 / 130 = 1,38
```

## 3.4 Rasio Likuiditas dan Modal Kerja

Mari hitung Pelita Jaya.

```
Aset lancar X1       = 60 + 70 + 110 = 240
Liabilitas lancar X1 = 50 + 30       = 80
Aset lancar X2       = 35 + 120 + 160 = 315
Liabilitas lancar X2 = 70 + 60        = 130
```

| Ukuran | Rumus | X1 | X2 |
|---|---|---|---|
| Modal kerja bersih | Aset lancar - liabilitas lancar | 160 | 185 |
| Current ratio | Aset lancar / liabilitas lancar | 3,00 | 2,42 |
| Quick ratio | (Kas + piutang) / liabilitas lancar | 1,63 | 1,19 |
| Cash ratio | Kas / liabilitas lancar | 0,75 | 0,27 |

Perhatikan pertentangan antara baris pertama dan tiga baris di bawahnya. Modal kerja bersih naik dari 160 menjadi 185, seakan bantalan makin tebal. Ketiga rasio turun, cash ratio turun paling tajam. Keduanya benar. Bantalan dalam rupiah membesar, tetapi kewajiban membesar lebih cepat, dan bantalan yang baru berbentuk piutang dan persediaan, bukan kas.

### Apa yang diceritakan selisih antarrasio

Selisih current dan quick ratio mengukur ketergantungan pada persediaan. Pada X2, current ratio 2,42 dan quick ratio 1,19: lebih dari separuh "bantalan" bergantung pada barang yang belum terjual.

Selisih quick dan cash ratio mengukur ketergantungan pada penagihan. Pada X2, quick 1,19 tetapi cash 0,27. Hampir seluruh sumber cepat berasal dari piutang. Kalau dua pelanggan besar menunda, apa yang terjadi? Rasio tidak menjawab; daftar piutang yang menjawab (bab 4).

### Komposisi, bukan hanya jumlah

Buat tabel komposisi aset lancar:

| Komponen | X1 | Bagian X1 | X2 | Bagian X2 |
|---|---|---|---|---|
| Kas | 60 | 25,0% | 35 | 11,1% |
| Piutang | 70 | 29,2% | 120 | 38,1% |
| Persediaan | 110 | 45,8% | 160 | 50,8% |
| Jumlah | 240 | 100% | 315 | 100% |

Dalam setahun, bagian kas turun lebih dari separuh. Ini temuan yang lebih berguna daripada "current ratio masih di atas 2".

## 3.5 Defensive Interval: Berapa Hari Bisa Bertahan

Current ratio membandingkan dua saldo. Ia tidak memberi tahu berapa lama sumber itu cukup untuk menutup pengeluaran. **Defensive interval** (interval pertahanan) menjawabnya.

```
Pengeluaran kas harian = (HPP + beban usaha - penyusutan) / 365
Defensive interval     = (Kas + piutang) / pengeluaran kas harian
```

Penyusutan dikeluarkan karena tidak keluar sebagai uang. Untuk Pelita Jaya, seluruh penyusutan ada di beban usaha.

```
X1: (468 + 162 - 18) / 365 = 612 / 365 = 1,68 juta per hari
    (60 + 70) / 1,68 = 77,5 hari
X2: (563 + 181 - 20) / 365 = 724 / 365 = 1,98 juta per hari
    (35 + 120) / 1,98 = 78,1 hari
```

Menariknya, interval hampir tidak berubah walau quick ratio turun tajam, karena angka piutang membesar mengimbangi kas yang turun. Ini contoh bagaimana dua rasio bisa "bertentangan": keduanya memakai piutang sebagai sumber, tetapi pembaginya berbeda.

Batas tafsirnya jelas. Angka 78 hari menganggap seluruh piutang tertagih tepat waktu dan pengeluaran merata. Kalau yang benar-benar tersedia hanya kas, hasilnya sangat lain:

```
X1: 60 / 1,68 = 35,8 hari
X2: 35 / 1,98 = 17,6 hari
```

Delapan belas hari kas. Itu jauh berbeda rasanya dengan 78 hari. Tulis kedua angka berdampingan dan sebutkan asumsinya. Angka 78 atau 18 sendirian tidak cukup.

Pendekatan lain untuk usaha kecil, yang sudah kamu lihat di C01, adalah runway dari daftar pengeluaran bulanan nyata, termasuk cicilan pokok, pajak, dan pengambilan pemilik yang tidak muncul di laba rugi. Daftar nyata lebih baik daripada perkiraan dari laporan tahunan.

## 3.6 Batas Tafsir Rasio Likuiditas

Ini bagian terpenting bab ini. Rasio likuiditas adalah salah satu alat yang paling mudah disalahartikan.

### Ia foto, bukan film

Neraca adalah keadaan pada satu tanggal. Kalau tanggal itu kebetulan setelah pelanggan besar membayar, kas tampak tebal. Seminggu kemudian, setelah upah dan supplier dibayar, gambarnya lain. Usaha musiman sangat terpengaruh: produsen lilin yang menumpuk stok menjelang musim permintaan akan punya current ratio tinggi dan cash ratio rendah tepat pada puncak persiapan, lalu kebalikannya setelah penjualan.

Ambil beberapa tanggal. Bila hanya punya laporan tahunan, mintalah saldo bank bulanan dan daftar piutang serta utang per akhir bulan.

### Window dressing

**Window dressing** adalah mengatur waktu transaksi agar laporan terlihat lebih baik pada tanggal pelaporan. Melunasi utang jatuh tempo tepat sebelum tanggal neraca, menunda pembelian, atau menagih pelanggan lebih keras di minggu terakhir semuanya bisa menaikkan rasio tanpa memperbaiki usaha.

Contoh (ilustrasi): pada 31 Desember X2 Pelita Jaya memakai 20 dari kas untuk melunasi utang usaha.

```
Aset lancar  = 315 - 20 = 295
Liab lancar  = 130 - 20 = 110
Current ratio = 295 / 110 = 2,68
Cash ratio    = 15 / 110  = 0,14
```

Current ratio naik dari 2,42 menjadi 2,68 sementara kas tinggal 15. Pelajaran matematikanya: bila rasio di atas 1, mengurangi pembilang dan penyebut dengan jumlah sama akan menaikkan rasio. Itu sebabnya current ratio tinggi tidak selalu kabar baik. Cash ratio di sini justru menunjukkan kenyataan.

### Angka tinggi bisa berarti masalah

Current ratio 3 atau 4 bisa lahir dari piutang yang menumpuk karena tidak tertagih, atau stok yang tidak laku. Keduanya menaikkan pembilang. Jadi pertanyaan yang benar bukan "apakah rasionya cukup tinggi?" melainkan "apa yang membuatnya sebesar ini?".

### Angka rendah belum tentu masalah

Usaha yang menerima tunai setiap hari, punya stok yang berputar cepat, dan mendapat tempo dari supplier bisa beroperasi dengan current ratio di bawah 1. Yang membuatnya aman bukan rasio, melainkan arus masuk yang teratur. Namun keamanan itu rapuh kalau arus masuk terganggu.

### Fasilitas yang tidak tampak

Fasilitas kredit yang belum ditarik (misalnya pinjaman rekening koran yang disetujui) menambah kemampuan bayar tanpa muncul di neraca. Sebaliknya, kewajiban yang sudah pasti keluar tetapi belum dicatat, seperti bonus, tunjangan hari raya yang jatuh di bulan tertentu, atau pajak yang belum dihitung, mengurangi kemampuan bayar tanpa muncul di neraca. Keduanya harus ditanyakan. Ketentuan tunjangan dan pajak berubah, jadi cek yang terbaru.

### Jangan pakai patokan universal

Kalimat "current ratio sehat minimal 2" atau "quick ratio harus di atas 1" sering diulang. Perlakukan sebagai kebiasaan, bukan kebenaran. Angka yang wajar bergantung pada model usaha, kecepatan perputaran, keandalan pelanggan, musim, dan akses ke pinjaman. Patokan yang lebih berguna adalah yang kamu tetapkan sendiri dari riwayat usahamu: pada saat apa dulu kamu mulai kesulitan bayar, dan seperti apa rasionya waktu itu.

### Latihan terbimbing: dua usaha dengan rasio sama

Usaha A dan usaha B masing-masing punya liabilitas lancar 100 dan aset lancar 200 (ilustrasi terpisah). Current ratio keduanya persis 2,00.

| Pos | Usaha A | Usaha B |
|---|---|---|
| Kas | 100 | 5 |
| Piutang | 50 | 45 |
| Persediaan | 50 | 150 |
| Aset lancar | 200 | 200 |
| Current ratio | 2,00 | 2,00 |
| Quick ratio | 1,50 | 0,50 |
| Cash ratio | 1,00 | 0,05 |

Sebelum membaca pembahasan, tebak mana yang lebih aman dan apa yang akan kamu tanyakan kepada masing-masing.

**Pembahasan.** A jelas punya sumber yang lebih cepat. Namun A belum tentu lebih baik: kas sebesar liabilitas lancar bisa berarti uang menganggur, atau sedang disiapkan untuk pembelian besar yang sudah disepakati. Tanyakan rencana pemakaiannya.

B bergantung pada persediaan. Kalau barangnya bahan baku tahan lama yang dibeli murah untuk musim ramai dan penjualannya terbukti, risikonya bisa diterima. Kalau barang jadi yang sudah berbulan-bulan tidak laku, angka 2,00 hanyalah hiasan. Kas 5 berarti B tidak punya ruang untuk satu minggu buruk. Pertanyaan untuk B: kapan supplier jatuh tempo, berapa hari lagi piutang cair, dan berapa stok yang lambat?

Pelajaran: rasio yang sama tidak berarti risiko yang sama. Selalu turun satu tingkat ke komponen sebelum menyimpulkan.

## 3.7 Proyeksi Kas Pendek sebagai Pelengkap

Rasio melihat ke belakang. Untuk pertanyaan "apakah minggu depan aman?", gunakan **proyeksi kas** mingguan. Pengelolaan modal kerja secara menyeluruh dibahas di FIN2; di sini cukup pakai sebagai alat periksa.

Contoh empat minggu (ilustrasi terpisah, Rp juta) dari kas awal 35:

| Minggu | Kas awal | Masuk (tagihan, tunai) | Keluar (supplier, upah, lainnya) | Kas akhir |
|---|---|---|---|---|
| 1 | 35 | 14 | 18 | 31 |
| 2 | 31 | 12 | 24 | 19 |
| 3 | 19 | 10 | 22 | 7 |
| 4 | 7 | 26 | 16 | 17 |

Rasio akhir tahun tidak akan memperlihatkan bahwa minggu ketiga kas tinggal 7. Kalau lebih dari 17 dari penerimaan 26 di minggu keempat terlambat, kas akhir menjadi negatif. Dari tabel ini muncul keputusan konkret: tagih lebih awal, geser sebagian belanja dengan persetujuan supplier, atau siapkan fasilitas sebelum dibutuhkan.

Proyeksi mingguan yang jujur memakai perkiraan penerimaan yang konservatif. Pelanggan yang biasa terlambat dua minggu jangan ditulis tepat waktu.

## 3.8 Struktur Modal dan Rasio Solvabilitas

Sekarang pindah ke jangka panjang. Pertanyaannya: dari mana aset dibiayai, dan seberapa berat utangnya?

Pertama, definisikan "utang". Ada dua pilihan umum:

- **Total liabilitas**: semua kewajiban, termasuk utang usaha dan beban terutang.
- **Utang berbunga** (interest-bearing debt): pinjaman yang membebankan bunga, di Pelita Jaya pinjaman bank jangka pendek dan jangka panjang.

| Rasio | Rumus | X1 | X2 |
|---|---|---|---|
| Debt to equity (DER) | Total liabilitas / ekuitas | 0,54 | 0,67 |
| Debt to assets | Total liabilitas / total aset | 35,0% | 40,0% |
| Equity ratio | Ekuitas / total aset | 65,0% | 60,0% |
| Utang berbunga / ekuitas | (Bank pendek + panjang) / ekuitas | 0,35 | 0,43 |
| Utang berbunga neto | Utang berbunga - kas | 30 | 95 |

Ketiga baris pertama memakai seluruh liabilitas. Baris keempat hanya utang berbunga. Saat membandingkan dengan sumber lain, pastikan definisinya sama; selisih definisi bisa mengubah kesimpulan.

**Utang neto** (net debt) mengurangkan kas dari utang karena kas bisa dipakai melunasi. Utang neto Pelita Jaya lebih dari tiga kali lipat, dari 30 menjadi 95, walau utang bruto hanya naik dari 90 menjadi 130. Dari kenaikan 65 itu, 40 berasal dari tambahan utang dan 25 dari kas yang turun. Hati-hati bila kas sedang ditahan untuk kewajiban lain; mengurangkannya seolah bebas dipakai menipu.

### Ekuitas buku bukan nilai usaha

Ekuitas dicatat pada biaya historis dikurangi penyusutan. Tanah atau bangunan yang dibeli lama bisa dinilai jauh di bawah harga kini, sehingga DER tampak lebih tinggi daripada kenyataan ekonomi. Sebaliknya, mesin khusus atau stok lama bisa dinilai lebih tinggi daripada harga jual bila dipaksa dijual, sehingga DER tampak terlalu rendah. Valuasi dibahas di FIN3. Di sini cukup sadari bahwa rasio utang terhadap ekuitas memakai ekuitas buku.

### Utang kepada pemilik dan keluarga

Pinjaman dari pemilik atau keluarga perlu dicatat jujur. Kalau tanpa jadwal dan bunga dan keluarga tidak akan menagih saat usaha sulit, analis bisa memperlakukannya sebagai modal dengan catatan. Kalau keluarga akan menagih saat usaha kesulitan, itu utang sungguhan. Tanyakan, jangan menebak.

## 3.9 Kemampuan Membayar Beban Utang

Rasio neraca hanya membandingkan saldo. Utang dibayar dari laba dan kas, jadi ukur juga alirannya.

### Times interest earned

```
TIE = Laba usaha / Beban bunga
X1 = 90 / 8  = 11,3 kali
X2 = 96 / 12 = 8,0 kali
```

Laba usaha naik 6,7%, tetapi bunga naik 50%, sehingga bantalan bunga menyusut. Perlu dicek juga apakah bunga setahun penuh sudah tercermin: pinjaman yang ditambah di akhir tahun baru akan membebani penuh tahun depan.

```
EBITDA = Laba usaha + penyusutan
X1 = 90 + 18 = 108
X2 = 96 + 20 = 116
EBITDA / bunga: X1 = 13,5 kali; X2 = 9,7 kali
```

**EBITDA** adalah laba sebelum bunga, pajak, penyusutan, dan amortisasi. Ia dipakai sebagai perkiraan kasar kemampuan menghasilkan uang dari operasi. Perhatikan kata "kasar". EBITDA mengabaikan uang yang tertahan di piutang dan persediaan, pajak, dan belanja aset tetap. Pada Pelita Jaya X2, EBITDA 116 tetapi arus kas operasi hanya 15 (hitungannya di bab 5). Menyimpulkan "kuat membayar utang" dari EBITDA di sini sangat keliru.

### Utang terhadap EBITDA

```
Utang berbunga / EBITDA : X1 = 90 / 108 = 0,83 ; X2 = 130 / 116 = 1,12
Utang neto / EBITDA     : X1 = 30 / 108 = 0,28 ; X2 = 95 / 116  = 0,82
```

Cara membacanya: seandainya seluruh EBITDA dipakai melunasi utang, perlu kurang dari setahun. Andaian itu tidak pernah terjadi, karena usaha masih perlu membayar pajak, modal kerja, dan peralatan. Gunakan rasio ini untuk membandingkan arah antar tahun, bukan sebagai jadwal pelunasan.

### Debt service coverage ratio

**Debt service** adalah pokok ditambah bunga yang harus dibayar dalam periode. **DSCR** membandingkan kas tersedia dengan jumlah itu. Laba rugi tidak memuat pokok, jadi kamu butuh jadwal pinjaman.

Angka berikut adalah ilustrasi terpisah: pada X2, pokok pinjaman panjang yang dibayar 20 (pinjaman baru 30, sehingga saldo naik neto 10) dan bunga 12. Arus kas operasi X2 adalah 15 setelah membayar bunga, jadi arus kas sebelum bunga 27.

```
Versi arus kas : DSCR = 27 / (20 + 12)  = 0,84
Versi EBITDA   : DSCR = 116 / (20 + 12) = 3,63
```

Dua angka, dua cerita. Versi arus kas menunjukkan kas dari kegiatan usaha tidak cukup untuk membayar utang tahun itu, sehingga harus ditambal dari saldo kas atau pinjaman baru. Versi EBITDA menunjukkan kelonggaran lebar. Keduanya sah sebagai definisi, tetapi hanya yang pertama yang menggambarkan uang nyata. Bank punya rumus sendiri, jadi tanyakan rumusnya sebelum menandatangani syarat pinjaman.

Satu periode juga bisa menipu. Arus kas X2 tertekan karena piutang dan persediaan membesar. Bila itu sekali saja, tahun depan bisa membaik. Bila berulang, ini masalah struktural. Lihat beberapa tahun sebelum memutuskan.

### Fixed charge coverage

Sewa dan cicilan tetap lain berperilaku mirip utang. **Fixed charge coverage** menambahkan beban tetap itu:

```
(Laba usaha + sewa) / (Bunga + sewa)
```

Contoh (ilustrasi terpisah): laba usaha 96, sewa tempat 24, bunga 12.

```
(96 + 24) / (12 + 24) = 120 / 36 = 3,33 kali
```

Bandingkan dengan TIE 8,0 kali. Usaha yang menyewa terlihat jauh lebih ringan bila sewanya tidak dihitung. Perlakuan akuntansi sewa berbeda menurut standar yang dipakai, jadi cek yang terbaru dan baca catatan laporan.

### Berapa utang yang masih masuk akal

Rasio menjawab "seberapa berat utang sekarang". Pemilik sering ingin menjawab pertanyaan sebaliknya: berapa pinjaman baru yang sanggup ditanggung? Kerjakan dari kas, bukan dari rasio neraca.

1. Perkirakan kas operasi normal sebelum bunga dalam setahun, dari beberapa tahun, bukan tahun terbaik.
2. Tentukan bantalan yang ingin kamu pertahankan, misalnya DSCR 1,5 (angka pilihanmu, bukan standar).
3. Bagi kas dengan bantalan untuk mendapat pembayaran maksimal per tahun.
4. Kurangi pembayaran utang yang sudah ada.
5. Ubah sisanya menjadi pokok pinjaman sesuai bunga dan lama.

Contoh (ilustrasi terpisah): kas operasi normal 80, bantalan 1,5, belum ada utang lain.

```
Debt service maksimal = 80 / 1,5 = 53,3 per tahun
```

Untuk pinjaman 5 tahun dengan bunga 10% dan cicilan tahunan tetap, faktor anuitas sekitar 3,79, jadi:

```
Pokok maksimal = 53,3 x 3,79 = sekitar 202
```

Rumus anuitas sudah kamu kenal dari PRE1. Sekarang lihat kepekaannya. Bila kas operasi normal ternyata hanya 60, pembayaran maksimal 40 dan pokok maksimal sekitar 152. Bila bantalan dinaikkan menjadi 2,0 dengan kas 80, pokok maksimal sekitar 152 juga. Jawabannya sangat bergantung pada dua perkiraan itu. Sajikan sebagai rentang, bukan satu angka, dan jangan memakai batas atas bank sebagai tujuan. Bank menghitung risikonya sendiri, bukan risiko keluargamu.

Untuk Pelita Jaya, kas operasi X2 yang hanya 15 tidak boleh langsung dipakai sebagai "normal" tanpa memahami penyebabnya. Demikian juga tidak boleh mengabaikannya. Bab 5 membahas cara menilai kualitas kas dan laba sebelum memakai angka itu.

## 3.10 Jatuh Tempo dan Komposisi Utang

Dua usaha dengan utang sama besar bisa berbeda nasibnya karena jadwal bayar. Susun **jadwal jatuh tempo** (maturity schedule).

| Sumber utang (ilustrasi terpisah) | Saldo | Jatuh tempo | Bunga | Jaminan |
|---|---|---|---|---|
| Kredit modal kerja | 60 | Diperpanjang tiap tahun | Mengambang | Persediaan dan piutang |
| Pinjaman mesin | 40 | Cicil 30 bulan | Tetap | Mesin |
| Pinjaman renovasi | 30 | Cicil 48 bulan | Tetap | Sertifikat rumah |

Pertanyaan yang harus dijawab:

- Utang mana yang harus diperpanjang tahun ini? Perpanjangan tidak dijamin.
- Utang jangka pendek membiayai apa? Membiayai persediaan musiman masuk akal; membiayai mesin yang umurnya lima tahun berbahaya.
- Bunga mana yang bisa naik?
- Aset siapa yang menjadi jaminan? Rumah pribadi berarti risiko keluarga ikut menanggung.

Prinsip yang sering dipakai disebut **pencocokan jatuh tempo** (matching): aset berumur panjang dibiayai sumber berumur panjang, aset lancar musiman dengan sumber jangka pendek. Ini prinsip, bukan aturan mutlak, tetapi pelanggarannya perlu alasan.

Di Pelita Jaya, utang jangka pendek naik dua kali lipat (30 menjadi 60) sementara belanja aset tetap juga terjadi (aset tetap neto naik 25 di samping penyusutan 20, berarti belanja sekitar 45). Ada kemungkinan sebagian mesin dibiayai pinjaman pendek. Itu dugaan yang harus dibuktikan dengan dokumen pinjaman, bukan kesimpulan.

## 3.11 Kewajiban yang Tidak Tampak di Neraca

Sebagian risiko tidak muncul sebagai angka utang.

| Jenis | Contoh | Cara menemukannya |
|---|---|---|
| Jaminan pribadi atau jaminan bagi pihak lain | Menjamin pinjaman saudara atau mitra | Tanya pemilik, baca akad |
| Komitmen pembelian | Kontrak bahan baku wajib ambil | Baca kontrak supplier |
| Sengketa dan klaim | Komplain kebakaran, gugatan pekerja | Tanya, catatan laporan |
| Kewajiban imbalan kerja | Pesangon dan hak karyawan sesuai aturan | Konsultan; cek aturan terbaru |
| Pajak yang belum diselesaikan | Selisih pelaporan | Konsultan pajak |
| Janji lisan | Bagi hasil kepada kerabat | Percakapan keluarga |

Standar akuntansi mengatur kapan kewajiban bersyarat dicatat dan kapan hanya diungkapkan. Di usaha kecil tanpa catatan atas laporan, semua ini hanya ada di kepala orang. Cara menemukannya adalah bertanya spesifik, misalnya "Apakah usaha ini atau Bapak pernah menandatangani jaminan untuk siapa pun?" Pertanyaan umum seperti "Ada utang lain?" sering dijawab "tidak".

Untuk pabrik lilin, risiko kebakaran adalah contoh kewajiban yang belum ada angkanya tetapi bisa besar. Periksa asuransi dan cakupannya.

## 3.12 Covenant dan Ruang Gerak

**Covenant** adalah syarat dalam perjanjian pinjaman yang harus dipenuhi, misalnya current ratio minimal tertentu, DER maksimal, atau larangan mengambil dividen melewati batas. Melanggarnya bisa membuat pinjaman jatuh tempo lebih cepat atau bunga naik, walau cicilan dibayar tepat waktu.

Yang perlu dihitung adalah **headroom**, yaitu seberapa jauh posisi sekarang dari batas. Contoh (ilustrasi terpisah): bank mensyaratkan current ratio minimal 1,50 dan DER maksimal 1,00.

```
Current ratio X2 = 2,42 ; batas 1,50
DER X2           = 0,67 ; batas 1,00
```

Terlihat jauh. Hitung seberapa buruk yang bisa terjadi sebelum dilanggar. Liabilitas lancar tetap 130, aset lancar boleh turun sampai 1,50 x 130 = 195, turun 120 dari 315. Untuk DER, ekuitas tetap 300, liabilitas boleh naik sampai 300, naik 100 dari 200.

Kemudian perhatikan hubungan antar angka. Kalau piutang tak tertagih, aset lancar turun sekaligus ekuitas turun karena kerugian. Satu kejadian bisa memperburuk dua syarat sekaligus:

```
Piutang dihapus 40 : liabilitas 200, ekuitas 260, DER = 0,77
Current ratio      = 275 / 130 = 2,12
```

Bacalah definisi dalam akad. "Utang" di bank bisa berarti utang berbunga saja atau seluruh liabilitas, dan tanggal ukurnya bisa akhir kuartal, bukan akhir tahun.

## 3.13 Uji Ketahanan Sederhana

**Stress test** menanyakan apa yang terjadi bila keadaan memburuk. Ubah satu atau dua asumsi, lalu lihat rasio dan kas.

### Skenario penagihan melambat

Misalkan piutang naik lagi dari 120 menjadi 150 (tambahan 30 tertahan), dan seluruhnya dibiayai dengan menarik pinjaman pendek.

```
Aset lancar      = 315 + 30 = 345
Liab lancar      = 130 + 30 = 160
Current ratio    = 345 / 160 = 2,16
Quick ratio      = (35 + 150) / 160 = 1,16
Liabilitas total = 230 ; DER = 230 / 300 = 0,77
```

Rasio turun sedikit saja, padahal usaha kini berutang untuk membiayai pelanggan. Ini alasan lain mengapa rasio perlu dibaca bersama aliran kas.

### Skenario laba turun

Laba usaha Pelita Jaya X2 adalah 96 dan bunga 12. Lihat TIE bila laba turun.

| Penurunan laba usaha | Laba usaha | TIE |
|---|---|---|
| 0% | 96 | 8,0 |
| 25% | 72 | 6,0 |
| 50% | 48 | 4,0 |
| 75% | 24 | 2,0 |

Bunga tampak masih tertutup bahkan saat laba turun separuh. Namun tambahkan pokok 20 dan pengambilan pemilik 35 (ilustrasi): kebutuhan kas 12 + 20 + 35 = 67. Laba usaha 48 tidak menutup itu. Sekalipun penyusutan 20 ditambahkan kembali (EBITDA 68), sisanya hanya 1 untuk pajak, modal kerja, dan peralatan.

### Skenario gabungan

Penurunan penjualan jarang sendirian. Ia biasanya datang bersama penagihan melambat dan stok menumpuk. Uji skenario gabungan dengan menulis satu cerita yang masuk akal, misalnya "pelanggan terbesar berhenti membeli", lalu turunkan penjualan, naikkan hari piutang, dan tahan stok sekaligus. Bab 8 menunjukkan cara menyambungkannya dalam model tiga laporan.

## 3.14 Likuiditas dan Solvabilitas pada Usaha Software dan Media

Studio Kanvas (fiktif, dipimpin Raka, Sinta, dan Bayu) tidak punya persediaan berarti. Yang menentukan adalah piutang proyek, uang muka klien, dan biaya tim. Contoh neraca ringkas (ilustrasi terpisah, Rp juta):

| Pos | Jumlah |
|---|---|
| Kas | 90 |
| Piutang | 60 |
| Aset tetap neto | 20 |
| Utang usaha dan beban terutang | 25 |
| Pendapatan diterima di muka | 70 |
| Utang pemilik (tanpa jadwal) | 30 |
| Ekuitas | 45 |

```
Aset lancar       = 150
Liabilitas lancar = 25 + 70 = 95 (utang pemilik dianggap panjang)
Current ratio     = 150 / 95 = 1,58
DER               = (25 + 70 + 30) / 45 = 2,78
```

DER 2,78 tampak menakutkan. Namun sebagian besar "utang" adalah pendapatan diterima di muka, yang dibayar dengan pekerjaan, bukan uang, selama klien tidak meminta pengembalian. Sisanya utang pemilik tanpa jadwal. Sebaliknya, kas 90 tampak nyaman padahal 70 di antaranya sudah "berutang jam kerja". Kas yang benar-benar bebas hanya sekitar 20 sebelum biaya bulan depan.

```
Kas bebas perkiraan = 90 - 70 = 20
```

Perhitungan ini kasar, karena sebagian uang muka sudah dipakai menutup biaya pekerjaan yang sedang berjalan. Intinya: untuk usaha jasa, baca pendapatan diterima di muka dan sisa pekerjaan sebelum menyimpulkan.

Untuk solvabilitas usaha jasa, laba atau arus kas lebih penting daripada neraca, karena aset berwujudnya sedikit. Bank sering meminta jaminan di luar usaha.

## 3.15 Menarik Kesimpulan tentang Pelita Jaya

Gabungkan semua temuan X2.

**Yang diketahui dari angka:**

- Modal kerja bersih naik, rasio likuiditas turun, kas turun dari 60 menjadi 35.
- Piutang dan persediaan naik jauh lebih cepat daripada penjualan.
- DER naik dari 0,54 menjadi 0,67, utang neto naik dari 30 menjadi 95.
- Bantalan bunga turun tetapi masih lebar; kas operasi tidak menutup pembayaran pokok dalam skenario ilustrasi.

**Yang diduga dan perlu diuji:**

- Pelanggan diberi tempo lebih longgar atau penagihan melemah.
- Stok dinaikkan untuk mengantisipasi permintaan yang belum datang.
- Sebagian aset tetap dibiayai pinjaman pendek.

**Yang belum diketahui:**

- Umur piutang dan konsentrasinya.
- Umur dan kelayakan persediaan.
- Jadwal dan syarat pinjaman, serta jaminan.
- Pola musiman saldo kas.

**Penilaian sementara:** Pelita Jaya tidak tampak terancam gagal bayar pada saat ini, tetapi arahnya memburuk. Kalau tahun depan piutang dan persediaan tumbuh lagi seperti X2, kas akan habis lebih dulu daripada laba menghilang. Tindakan: daftar piutang menurut umur dalam dua minggu (Dina), hitung stok fisik dan pisahkan yang lambat (Dina dan Pak Hasan), dan susun proyeksi kas mingguan sebelum menambah pinjaman.

Perhatikan susunan itu. Memisahkan "diketahui", "diduga", dan "belum diketahui" melindungimu dari dua kesalahan: terlalu yakin, dan terlalu ragu sehingga tidak bertindak.

## 3.16 Urutan Kerja Saat Menilai Likuiditas dan Solvabilitas

Agar tidak melompat-lompat, ikuti urutan ini:

1. Bersihkan data: pisahkan porsi lancar utang, keluarkan "pinjaman keluarga", cocokkan kas dengan rekening.
2. Periksa mutu aset lancar satu per satu.
3. Hitung current, quick, cash ratio, modal kerja, dan komposisinya untuk minimal dua tanggal.
4. Hitung defensive interval atau runway.
5. Susun proyeksi kas pendek bila ada tanda tekanan.
6. Hitung rasio utang dengan definisi yang disebutkan.
7. Hitung kemampuan bayar beban utang dari laba dan dari kas.
8. Baca jadwal jatuh tempo, jaminan, covenant, dan kewajiban tak tercatat.
9. Uji satu atau dua skenario buruk.
10. Tulis kesimpulan dengan tiga lapis: diketahui, diduga, belum diketahui.

## 3.17 Studi Kasus

### Kasus 1: Pelita Jaya yang "masih sehat" (fiktif)

Pak Hasan berkata, "Current ratio kita masih 2,4, laba naik, apa yang perlu dikhawatirkan?" Dina baru belajar dan belum yakin. Ia melihat kas turun dari 60 menjadi 35 dan utang bank naik dari 90 menjadi 130. Pak Hasan ingin membeli mesin pengaduk baru dengan pinjaman pendek karena "bunganya sama saja".

Pertanyaan diskusi:

- Rasio mana yang mendukung Pak Hasan, dan mana yang membantah?
- Apa risiko membiayai mesin dengan pinjaman yang harus diperpanjang tiap tahun?
- Informasi apa yang harus Dina minta sebelum menyetujui?
- Bagaimana menyampaikannya kepada ayah tanpa membuat percakapan menjadi pertengkaran? (Lihat C12 dan FAM1.)

### Kasus 2: Northern Rock dan pendanaan jangka pendek

Northern Rock adalah bank pemberi kredit perumahan di Inggris yang pada 2007 sangat bergantung pada pendanaan dari pasar uang dan sekuritisasi, bukan hanya simpanan nasabah. Saat pasar kredit membeku pada pertengahan 2007, bank itu tidak bisa memperbarui pendanaannya, meminta bantuan bank sentral, dan pada September 2007 terjadi antrean nasabah menarik uang. Pada Februari 2008 bank itu dinasionalisasi.

Bank berbeda jauh dari pabrik lilin, dan rasio pabrik tidak berlaku untuknya. Pelajaran yang berlaku umum: utang jangka pendek yang membiayai aset jangka panjang bekerja baik selama bisa diperpanjang. Ketika perpanjangan gagal, aset yang baik sekalipun tidak bisa dicairkan cukup cepat.

Pertanyaan diskusi:

- Di usahamu, pendanaan mana yang bergantung pada perpanjangan?
- Apa yang terjadi bila pemberinya menolak bulan depan?

### Kasus 3: Studio Kanvas dan uang muka (fiktif)

Studio Kanvas menerima uang muka Rp 70 juta untuk proyek aplikasi yang akan dikerjakan enam bulan. Melihat kas Rp 90 juta, Bayu mengusulkan membeli perangkat Rp 40 juta, Sinta ingin merekrut satu orang, dan Raka ingin membagi laba.

Pertanyaan diskusi:

- Berapa kas yang benar-benar bebas?
- Apa yang terjadi bila proyek dibatalkan di bulan ketiga dan klien meminta pengembalian sebagian?
- Aturan sederhana apa yang bisa disepakati untuk uang muka? (Misalnya rekening terpisah dan pelepasan sesuai kemajuan pekerjaan.)

## 3.18 Kesalahan Umum

- **Menyimpulkan aman dari satu rasio.** Current ratio tinggi bisa lahir dari piutang macet.
- **Memakai patokan universal.** "Harus 2" tidak memperhitungkan model usaha.
- **Melupakan porsi lancar utang jangka panjang.** Liabilitas lancar jadi terlalu kecil.
- **Memasukkan pinjaman keluarga sebagai aset lancar.** Sumber bayar menjadi palsu.
- **Melihat satu tanggal.** Musim dan window dressing menipu.
- **Menyamakan EBITDA dengan kas.** Modal kerja, pajak, dan belanja aset diabaikan.
- **Mencampur definisi utang antar perbandingan.** Total liabilitas dibandingkan dengan utang berbunga.
- **Mengabaikan kewajiban di luar neraca.** Jaminan pribadi baru diingat saat ditagih.
- **Menganggap pinjaman pendek selalu diperpanjang.** Perpanjangan adalah keputusan bank, bukan hakmu.

## Rangkuman

1. Likuiditas menanyakan kemampuan bayar dekat; solvabilitas menanyakan beban utang jangka panjang. Satu tidak menjamin yang lain.
2. Mutu aset lancar harus diperiksa sebelum rasio dihitung.
3. Current, quick, dan cash ratio dibaca bersama; selisihnya menunjukkan ketergantungan pada stok dan penagihan.
4. Defensive interval dan proyeksi mingguan menjawab pertanyaan yang tidak dijawab rasio.
5. Rasio adalah foto pada satu tanggal dan bisa dipoles.
6. Kemampuan membayar utang diukur dari laba dan dari kas; keduanya bisa berbeda tajam.
7. Jadwal jatuh tempo, jaminan, covenant, dan kewajiban tak tercatat sama pentingnya dengan angka neraca.
8. Tidak ada patokan universal; pakai riwayat usahamu dan asumsi yang disebutkan.

## Glosarium

- **Cash ratio**: kas dibagi liabilitas lancar.
- **Covenant**: syarat dalam perjanjian pinjaman.
- **Debt service**: pembayaran pokok dan bunga dalam satu periode.
- **Defensive interval**: berapa hari sumber cepat cukup menutup pengeluaran kas.
- **DSCR**: kas tersedia dibagi pokok dan bunga.
- **EBITDA**: laba sebelum bunga, pajak, penyusutan, dan amortisasi.
- **Haircut**: potongan nilai aset untuk analisis konservatif.
- **Headroom**: jarak posisi sekarang dari batas covenant.
- **Kewajiban bersyarat**: kewajiban yang timbul bila peristiwa tertentu terjadi.
- **Likuiditas**: kemampuan membayar kewajiban jangka pendek.
- **Solvabilitas**: kemampuan bertahan dengan struktur utang yang ada.
- **Stress test**: uji hasil saat keadaan memburuk.
- **Utang neto**: utang berbunga dikurangi kas.
- **Window dressing**: mengatur waktu transaksi agar laporan tampak lebih baik.

## Soal Latihan

### A. Konsep

1. Jelaskan bagaimana sebuah usaha bisa solvabel tetapi tidak likuid.
2. Mengapa current ratio bisa naik walau usaha tidak membaik? Beri satu contoh.
3. Apa informasi yang ditambahkan selisih antara quick ratio dan cash ratio?
4. Mengapa EBITDA tidak sama dengan arus kas yang tersedia untuk membayar utang?
5. Sebutkan dua kewajiban yang bisa tidak tampak di neraca dan cara menemukannya.

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah (Rp juta).

6. Sebuah toko: kas 20, piutang 45, persediaan 85, biaya dibayar di muka 10, utang usaha 40, utang bank pendek 35, porsi lancar utang panjang 5. Hitung current ratio, quick ratio, cash ratio, dan modal kerja bersih.
7. Usaha dengan HPP 400, beban usaha 110 (termasuk penyusutan 10), kas 30, piutang 50. Hitung pengeluaran kas harian dan defensive interval, dengan dan tanpa piutang. Pakai 365 hari.
8. Laba usaha 60, penyusutan 12, bunga 9, pokok dibayar 15, arus kas operasi setelah bunga 14. Hitung TIE, DSCR versi arus kas, dan DSCR versi EBITDA. Apa yang kamu simpulkan?
9. Total aset 600, total liabilitas 240, utang berbunga 160, kas 40. Hitung DER, debt to assets, utang berbunga terhadap ekuitas, dan utang neto.
10. Bank mensyaratkan current ratio minimal 1,4. Aset lancar 210, liabilitas lancar 120. Berapa penurunan aset lancar yang masih diperbolehkan bila liabilitas lancar tetap? Sebagai kasus terpisah, bila usaha melunasi utang lancar 30 dengan kas, berapa current ratio sesudahnya, dan mengapa arahnya berbeda dari penurunan aset lancar saja?

### C. Kasus

11. Gunakan Kasus 1. Tulis memo maksimum 400 kata kepada Pak Hasan: apa yang kuat, apa yang rapuh, apa yang belum diketahui, dan keputusan tentang mesin pengaduk.
12. Gunakan Kasus 3. Usulkan aturan penggunaan uang muka untuk Studio Kanvas, termasuk cara menghitung kas bebas dan kapan uang boleh dibagi.

## Tugas Lapangan: Peta Kewajiban Usaha

Ambil satu usaha yang bisa kamu akses (pabrik lilin keluarga atau usaha software). Buat tiga lembar:

1. Daftar semua kewajiban yang akan jatuh tempo dalam 12 bulan, dengan tanggal dan jumlah, termasuk yang belum tercatat (upah, pajak, tunjangan, cicilan). Jangan mengarang; tulis "belum diketahui" bila memang belum ada datanya.
2. Daftar jaminan dan janji yang pernah diberikan.
3. Proyeksi kas empat minggu dengan penerimaan yang konservatif.

Tandai tiga risiko terbesar dan satu tindakan untuk masing-masing. Angka asli tidak perlu dibagikan; kirim ringkasan dengan angka yang disamarkan secara proporsional kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Robert C. Higgins, *Analysis for Financial Management*.
- K. R. Subramanyam, *Financial Statement Analysis*.
- Martin Fridson dan Fernando Alvarez, *Financial Statement Analysis: A Practitioner's Guide*.
- Karen Berman dan Joe Knight, *Financial Intelligence*.

Bab berikutnya membahas efisiensi: seberapa cepat persediaan dan piutang berputar, dan mengapa itu menentukan kebutuhan kas.
