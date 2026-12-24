# Bab 6. Real Options: Menjaga Pilihan Tetap Terbuka

> CST2 Analisis Strategi Lanjutan, bab 6. C10 bab 9 sudah memperkenalkan jenis-jenis opsi nyata, contoh "uji dulu atau beli sekarang", nilai informasi sempurna, dan taruhan kecil. C03 bab 6 menunjukkan hak berhenti dan pohon keputusan pada mesin. Bab ini tidak mengulangnya. Di sini kamu membedah apa yang membuat opsi bernilai, menghitung opsi menunda, meninggalkan, memperluas, dan bertahap, memperhitungkan uji yang bisa keliru, mengenali opsi yang tanpa sadar kamu berikan kepada orang lain, dan mengelola daftar opsi. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menguji apakah sebuah "pilihan" benar-benar opsi nyata.
2. Menjelaskan mengapa ketidakpastian bisa menaikkan nilai fleksibilitas.
3. Menghitung opsi menunda, meninggalkan, memperluas, dan bertahap dengan pohon keputusan.
4. Memahami logika dasar model binomial dan batas pemakaiannya untuk usaha kecil.
5. Memperbarui peluang setelah uji yang tidak sempurna.
6. Menghindari menjumlahkan nilai opsi yang saling tumpang tindih.
7. Menulis aturan pelaksanaan: pemicu, tenggat, dan pemilik.

## Cara Belajar Bab Ini

Sediakan sembilan sampai sepuluh jam. Hitung ulang setiap pohon keputusan di kertas sebelum melihat hasilnya, karena urutan "hitung dari belakang" baru terasa setelah dikerjakan sendiri. Bila pembagian dan diskonto masih asing, buka PRE1 dan C03 bab 6 sebentar.

Kalimat yang layak diingat: opsi adalah hak tanpa kewajiban. Kalau kamu tidak bisa memilih untuk tidak melakukannya, itu bukan opsi, itu komitmen. Kalau kamu tidak bisa memilih untuk melakukannya, itu bukan opsi, itu harapan.

## 6.1 Mengapa Proyeksi Sekali Jalan Meremehkan Fleksibilitas

Proyeksi arus kas biasa menganggap kamu memutuskan hari ini, lalu menjalankan rencana sampai akhir apa pun yang terjadi. Nilai sekarang bersih (NPV) yang dihasilkan disebut **NPV statis**. Kenyataannya, pengelola yang baik bereaksi: menambah saat bagus, mengurangi saat buruk, menunda saat kabur.

Cara meringkasnya:

```
NPV diperluas = NPV statis + nilai opsi
```

Istilah **expanded NPV** dipakai dalam literatur opsi nyata. Rumus ini bukan izin untuk menambahkan angka sesuka hati pada proyek yang tidak layak. Nilai opsi harus dihitung dari tindakan yang nyata, dengan biaya nyata, pada saat yang masih bisa dipilih.

Contoh yang menunjukkan bahayanya: seorang pemilik menghitung bahwa mesin baru ber-NPV negatif, lalu berkata "tapi nilainya strategis". Kalimat itu bisa benar, kalau mesin memberi hak untuk masuk ke produk berikutnya. Kalimat itu juga bisa hanya penutup untuk keinginan membeli. Uji di 6.3 membantu membedakannya.

## 6.2 Anatomi Sebuah Opsi

### Call dan put

Dalam keuangan, **call option** adalah hak membeli sesuatu pada harga tertentu, dan **put option** hak menjualnya pada harga tertentu. Di dunia nyata:

- Hak menambah kapasitas, masuk pasar, atau melanjutkan proyek mirip call.
- Hak menjual peralatan, keluar dari kontrak, atau menghentikan lini mirip put.

### Bentuk hasil yang tidak simetris

Nilai opsi datang dari ketidaksimetrisan. Saat keadaan bagus, kamu melaksanakannya dan menikmati kenaikan. Saat buruk, kamu membiarkannya dan kerugianmu terbatas pada biaya memperoleh opsi.

```
Hasil call = terbesar dari (nilai yang didapat - biaya melaksanakan, 0)
Hasil put  = terbesar dari (harga keluar - nilai yang dipertahankan, 0)
```

Angka nol di dalam rumus itu adalah hak untuk tidak berbuat apa-apa.

### Lima masukan

Model opsi keuangan memakai lima masukan utama. Padanannya di usaha nyata membantu kamu berpikir, walaupun angkanya tidak tersedia setepat di pasar saham.

| Opsi keuangan | Padanan pada opsi nyata | Kalau naik, nilai opsi call |
|---|---|---|
| Harga saham | Nilai sekarang arus kas yang akan diperoleh | Naik |
| Harga pelaksanaan | Biaya investasi saat dijalankan | Turun |
| Waktu sampai jatuh tempo | Lama kamu bisa menunggu | Umumnya naik |
| Volatilitas | Seberapa lebar kemungkinan nilai di masa depan | Naik |
| Suku bunga bebas risiko | Imbalan atas uang yang ditunda keluar | Naik |

Ada satu masukan tambahan yang penting untuk opsi nyata: **arus kas yang hilang selama menunggu**, mirip dividen. Kalau menunggu membuat kamu kehilangan penjualan atau didahului pesaing, waktu yang panjang tidak lagi gratis.

### Mengapa ketidakpastian bisa menguntungkan

Pada keputusan tanpa fleksibilitas, rentang hasil yang lebar hanya berarti risiko. Pada opsi, rentang yang lebar memperbesar hasil baik, sementara hasil buruk tetap dipotong di nol. Itu sebabnya opsi paling bernilai justru ketika masa depan paling tidak pasti, asalkan ketidakpastiannya akan terjawab sebagian sebelum kamu harus memutuskan.

## 6.3 Apakah Ini Benar-benar Opsi?

Periksa enam hal sebelum menyebut sesuatu sebagai opsi.

1. **Ada ketidakpastian yang akan berkurang.** Kalau setahun lagi kamu tetap tidak tahu lebih banyak, menunggu hanya menunda.
2. **Keputusannya sulit dibatalkan.** Kalau bisa dibatalkan gratis, kerjakan saja sekarang dan batalkan bila perlu.
3. **Ada ruang bertindak yang nyata.** Mesin yang tidak bisa dijual bukan hak untuk keluar.
4. **Haknya cukup aman.** Kalau siapa pun bisa mengambil peluang itu kapan saja, kamu mungkin kehilangannya sambil menunggu.
5. **Ada aturan pelaksanaan.** Kamu tahu informasi apa yang akan membuatmu menjalankan atau melepasnya.
6. **Biayanya sebanding.** Biaya uang, waktu, dan perhatian untuk menjaga opsi lebih kecil daripada nilai yang dilindunginya.

| Pernyataan | Opsi? | Alasan |
|---|---|---|
| "Kita sewa cetakan dulu enam bulan, boleh beli sesudahnya" | Ya | Hak membeli, kerugian terbatas pada sewa |
| "Nanti kalau sempat, kita belajar mencatat resep" | Tidak | Tanpa tenggat, pemilik, atau pemicu |
| "Kita beli mesin, siapa tahu dipakai produk lain" | Tergantung | Opsi hanya bila produk lain itu nyata dan mesinnya sanggup |
| "Klien boleh membatalkan kapan saja" | Opsi milik klien | Kamu yang menanggung risikonya (lihat 6.10) |

## 6.4 Opsi Menunda

### Contoh

Pelita Jaya fiktif menimbang satu paket mesin dan cetakan dengan biaya Rp 40 juta. Setahun dari sekarang akan jelas apakah pesanan acara kuat. Semua angka ilustrasi terpisah.

- Kalau kuat (peluang 50%), nilai sekarang arus kas sesudah tahun pertama, diukur pada akhir tahun pertama, adalah 66.
- Kalau lemah (50%), nilainya 28.
- Bila membeli sekarang, kamu juga memperoleh arus kas tahun pertama rata-rata 2,3.
- Tingkat diskonto 12% per tahun, dan biaya mesin dianggap tetap 40 juta bila dibeli tahun depan.

Nilai membeli sekarang:

```
Nilai sekarang = (0,5 x 66 + 0,5 x 28 + 2,3) / 1,12 = 49,3 / 1,12 = 44,0
NPV beli sekarang = 44,0 - 40 = 4,0
```

Aturan NPV biasa berkata beli, karena positif. Sekarang hitung menunggu. Tahun depan kamu membeli hanya bila nilainya lebih besar daripada biaya.

```
Kuat  : terbesar dari (66 - 40, 0) = 26
Lemah : terbesar dari (28 - 40, 0) = 0
Nilai menunggu = 0,5 x 26 / 1,12 = 11,6
```

Menunggu bernilai 11,6, lebih besar daripada membeli sekarang (4,0). Selisih 7,6 adalah keuntungan dari kemampuan menghindari keadaan lemah, setelah dikurangi arus kas yang hilang dan keterlambatan.

### Apa yang bisa membalik hasil

Ubah satu per satu.

- Kalau arus kas tahun pertama besar, misalnya pesanan lembaga sudah menunggu, nilai membeli sekarang naik.
- Kalau pesaing bisa merebut pelanggan acara selama setahun menunggu, nilai 66 pada keadaan kuat turun.
- Kalau biaya mesin naik tahun depan, nilai menunggu turun.
- Kalau keadaan lemah pun bernilai di atas 40, informasi tidak lagi mengubah keputusan. Yang tersisa adalah menimbang arus kas tahun pertama (2,3) dengan bunga atas 40 yang bisa ditunda (40 x 12% = 4,8 pada akhir tahun). Beli sekarang hanya bila arus kas yang hilang lebih besar.

Untuk mencari batasnya, misalkan biaya tahun depan naik menjadi B. Nilai menunggu = 0,5 x (66 - B) / 1,12. Menunggu sama dengan 4,0 ketika 66 - B = 8,96, yaitu B sekitar 57. Kenaikan biaya perlu besar sekali untuk membalikkan keputusan pada asumsi ini. Kehilangan pelanggan jauh lebih mungkin membaliknya.

### Catatan tentang tingkat diskonto

Contoh di atas memakai 12% yang sama untuk keduanya. Itu penyederhanaan. Hasil opsi lebih berisiko daripada aset dasarnya, sehingga secara teori tingkat diskontonya berbeda. Model di 6.5 adalah cara ahli keuangan menangani masalah ini.

## 6.5 Logika Model Binomial

**Model binomial**, dikenalkan antara lain oleh Cox, Ross, dan Rubinstein, menganggap nilai aset dalam satu periode hanya naik ke satu angka atau turun ke angka lain. Kamu tidak harus memakainya dalam praktik, tetapi memahaminya membuat kamu mengerti dari mana nilai opsi berasal.

### Contoh

Nilai sebuah proyek hari ini 100. Setahun lagi menjadi 140 atau 70. Biaya menjalankannya tahun depan 100. Suku bunga bebas risiko 6% (ilustrasi, cek yang terbaru). Hak menunggu itu sebuah call.

```
Hasil bila naik  : 140 - 100 = 40
Hasil bila turun : 0
```

### Portofolio peniru

Bayangkan kamu bisa membeli sebagian dari aset kembar yang nilainya bergerak persis seperti proyek, dibantu utang. Cari campuran yang hasilnya sama dengan opsi.

```
Bagian aset = (40 - 0) / (140 - 70) = 0,5714
Utang       = 0,5714 x 70 / 1,06 = 37,74
Nilai opsi  = 0,5714 x 100 - 37,74 = 19,4
```

Periksa: bila naik, aset bernilai 0,5714 x 140 = 80 dan utang dengan bunga menjadi 40, sisanya 40. Bila turun, aset bernilai 40 dan utang 40, sisanya 0. Persis seperti opsi.

### Peluang netral risiko

Cara singkat memberi hasil yang sama.

```
u = 1,4   d = 0,7
p = (1,06 - d) / (u - d) = (1,06 - 0,7) / 0,7 = 0,514
Nilai opsi = 0,514 x 40 / 1,06 = 19,4
```

Angka p ini disebut **peluang netral risiko** (risk-neutral probability). Ia bukan perkiraanmu tentang seberapa mungkin dunia bagus terjadi. Ia alat hitung yang sudah menyerap penyesuaian risiko, sehingga kamu boleh mendiskonto dengan suku bunga bebas risiko.

### Volatilitas

Ubah saja rentangnya menjadi naik ke 170 atau turun ke 40.

```
p = (1,06 - 0,4) / (1,7 - 0,4) = 0,508
Nilai opsi = 0,508 x (170 - 100) / 1,06 = 33,5
```

Rentang lebih lebar, nilai opsi naik dari 19,4 ke 33,5, padahal nilai proyek hari ini tetap 100.

### Kapan tidak memakainya

Model ini bertumpu pada adanya aset kembar yang bisa diperdagangkan, atau anggapan yang setara. Untuk harga komoditas yang punya pasar, anggapan itu bisa masuk akal. Untuk permintaan lilin warna khusus di satu kota, hampir tidak. Angka rentang dan nilai dasarnya pun tebakan. Untuk usaha kecil, pohon keputusan dengan peluang yang kamu nyatakan terus terang, diuji pada beberapa nilai, biasanya lebih jujur dan lebih mudah dibahas dengan keluarga. Pakai model binomial untuk memahami arah, bukan untuk memberi stempel ketelitian.

### Dua periode: pohon yang lebih panjang

Kalau kamu bisa menunggu dua tahun dengan pergerakan yang sama setiap tahun (naik 1,4 kali atau turun 0,7 kali), nilai 100 bisa menjadi 196, 98, atau 49. Dengan biaya tetap 100, hanya keadaan 196 yang layak dijalankan, hasilnya 96. Hitung dari belakang.

```
Simpul tahun 1 setelah naik  : 0,514 x 96 / 1,06 = 46,6
Simpul tahun 1 setelah turun : 0
Nilai hari ini               : 0,514 x 46,6 / 1,06 = 22,6
```

Waktu yang lebih panjang menaikkan nilai dari 19,4 menjadi 22,6. Kenaikan ini mengandaikan tidak ada arus kas yang hilang dan tidak ada pesaing selama dua tahun. Di usaha kecil, anggapan itu sering salah, sehingga tambahan nilai dari menunggu lebih lama bisa habis atau berbalik menjadi negatif. Cara yang sama berlaku pada pohon keputusan biasa: setiap simpul keputusan diisi pilihan terbaik, setiap simpul kejadian diisi rata-rata berbobot.

## 6.6 Opsi Meninggalkan

Kembali ke mesin 40 juta di 6.4, dibeli sekarang. Misalkan di akhir tahun pertama kamu bisa menjualnya dan memperoleh kembali 34 juta (termasuk modal kerja yang kembali). Kamu menjual hanya bila 34 lebih besar daripada nilai meneruskan.

```
Kuat  : terbesar dari (66, 34) = 66
Lemah : terbesar dari (28, 34) = 34
Nilai = (0,5 x 66 + 0,5 x 34 + 2,3) / 1,12 = 46,7
Nilai opsi meninggalkan = 46,7 - 44,0 = 2,7
```

NPV membeli sekarang naik dari 4,0 menjadi 6,7.

Dengan contoh binomial: nilai aset 100, tahun depan 140 atau 70, harga keluar 90.

```
Nilai dengan hak keluar = (0,514 x 140 + 0,486 x 90) / 1,06 = 109,2
Nilai hak keluar        = 109,2 - 100 = 9,2
```

### Syarat agar hak keluar nyata

- Ada pembeli untuk peralatan itu, dan kamu sudah menanyakan harga bekasnya.
- Harga jual memperhitungkan biaya bongkar, angkut, dan potongan karena terburu-buru.
- Tidak ada kontrak yang mengikat, seperti denda pelunasan cicilan.
- Ada orang yang berwenang dan bersedia memutuskan berhenti.

Syarat terakhir sering gagal. Berhenti terasa mengaku salah, apalagi bila mesin itu gagasan orang yang dihormati. Sepakati ambang berhenti saat membeli, ketika belum ada yang perlu membela diri. Bila berhenti menyangkut pekerjaan karyawan, pikirkan dampaknya, sampaikan dengan jujur, dan cek kewajiban menurut aturan ketenagakerjaan terbaru.

## 6.7 Opsi Memperluas

Kalau keadaan kuat, mungkin kamu bisa menambah satu set cetakan seharga 12 juta yang menaikkan nilai usaha mesin sebesar 40%.

```
Kuat  : tambahan = 40% x 66 - 12 = 26,4 - 12 = 14,4 (laksanakan)
Lemah : tambahan = 40% x 28 - 12 = -0,8 (jangan)
Nilai opsi memperluas = 0,5 x 14,4 / 1,12 = 6,4
```

Di keadaan lemah kamu tidak memperluas, jadi kontribusinya nol, bukan -0,8.

Opsi ini hanya ada bila disiapkan dari awal: ruang di tempat kerja, listrik yang cukup, cetakan yang bisa dipesan lagi dengan ukuran sama, dan Bu Tini punya cara mengatur pekerjaan bila alat bertambah. Menyiapkannya sering murah saat awal dan mahal sesudahnya. Di usaha software, padanannya rancangan modular: memisahkan bagian yang mungkin dipakai ulang sehingga Bayu tidak perlu membongkar semuanya bila produk kedua dibuat. Hati-hati, menyiapkan perluasan untuk semua kemungkinan adalah pemborosan lain.

### Membandingkan secara setara

Jumlah nilai membeli sekarang dengan hak keluar dan hak memperluas, karena keduanya bekerja di keadaan berbeda, menjadi:

```
4,0 + 2,7 + 6,4 = 13,1
```

Angka ini lebih tinggi daripada nilai menunggu 11,6. Tetapi perbandingan itu belum adil. Kalau kamu menunggu lalu membeli di keadaan kuat, hak memperluas mungkin masih ada. Dalam hal itu nilai menunggu menjadi:

```
Kuat  : 26 + 14,4 = 40,4
Nilai = 0,5 x 40,4 / 1,12 = 18,0
```

Pelajaran penting: bandingkan jalur yang lengkap, dengan hak yang sama-sama tersedia. Membeli sekarang tampak unggul hanya bila satu jalur diberi bonus yang tidak diberikan pada jalur lain. Sebaliknya, bila kesempatan memperluas hilang karena menunda, angka 13,1 yang berlaku.

### Opsi beralih dan pentingnya sumber yang berbeda

**Opsi beralih** (switching option) memberi hak memakai aset untuk hal lain. Contoh: cetakan khusus hanya bisa membuat lilin hias, sedangkan cetakan serbaguna, yang 3 juta lebih mahal, bisa juga membuat lilin rumah tangga. Laba tahunan lilin hias 20 bila ramai dan 8 bila sepi, masing-masing berpeluang 50%. Lilin rumah tangga memberi 12 dalam keadaan apa pun.

```
Cetakan khusus    : 0,5 x 20 + 0,5 x 8  = 14
Cetakan serbaguna : 0,5 x 20 + 0,5 x 12 = 16
Tambahan per tahun: 2
Nilai dua tahun, diskonto 10% : 2/1,1 + 2/1,21 = 3,47
```

Nilai 3,47 lebih besar daripada tambahan biaya 3, sehingga layak, meskipun tipis. Sekarang ganti produk kedua dengan sesuatu yang naik turun bersamaan dengan lilin hias: 18 saat ramai dan 6 saat sepi.

```
Cetakan serbaguna : 0,5 x terbesar(20, 18) + 0,5 x terbesar(8, 6) = 14
Tambahan          : 0
```

Hak beralih itu tidak bernilai apa pun, walaupun terdengar fleksibel. Peralihan hanya berharga bila tujuan alihnya bagus justru saat produk utama buruk. Pelajaran yang sama berlaku untuk Studio Kanvas: dua layanan yang dibeli klien dari anggaran yang sama akan turun bersamaan. Periksa juga biaya beralih yang nyata, seperti waktu bersih-bersih alat, latihan Bu Tini, dan pelanggan yang harus dicari untuk produk kedua.

## 6.8 Opsi Bertahap

Investasi yang dipecah menjadi tahap memberi opsi di atas opsi. Membayar tahap pertama membeli hak untuk membayar tahap kedua. Ini sering disebut **opsi majemuk** (compound option).

### Contoh Studio Kanvas

Raka mengusulkan produk pembuatan jadwal konten untuk usaha kecil. Semua angka ilustrasi, dalam juta rupiah, dan diskonto diabaikan agar struktur terlihat.

- Tahap 1, prototipe: biaya 10. Peluang lolos 60%.
- Tahap 2, uji berbayar dengan beberapa klien: biaya 25. Peluang berhasil 50%.
- Tahap 3, produk penuh: biaya 100. Bila uji berhasil, nilai arus kas 220. Bila uji gagal, nilainya hanya 60.

Hitung dari belakang.

```
Tahap 3, uji berhasil : terbesar dari (220 - 100, 0) = 120
Tahap 3, uji gagal    : terbesar dari (60 - 100, 0)  = 0

Tahap 2 : -25 + 0,5 x 120 + 0,5 x 0 = 35   (jalankan, karena positif)
Tahap 1 : -10 + 0,6 x 35 + 0,4 x 0  = 11
```

Bandingkan dengan menyetujui seluruh anggaran 135 sekaligus, tanpa gerbang. Kalau prototipe tidak lolos, anggap nilai akhirnya nol.

```
Nilai harapan hasil = 0,6 x (0,5 x 220 + 0,5 x 60) = 0,6 x 140 = 84
NPV sekaligus       = 84 - 135 = -51
```

Proyek yang sama bernilai +11 bila bertahap dan -51 bila sekaligus. Bedanya ada pada kemampuan menghentikan.

### Titik patah

Berapa peluang keberhasilan tahap 2 minimum agar tahap 1 layak?

```
-10 + 0,6 x (-25 + p x 120) = 0
120p = 25 + 10 / 0,6 = 41,67
p = 0,347
```

Pertanyaan untuk tim: apakah uji berbayar akan berhasil lebih dari sekitar 35% dari waktu? Kalau Sinta dan Bayu menebak 20%, jangan mulai, atau ubah rancangan tahap 1 agar lebih murah.

### Merancang gerbang

Gerbang yang baik punya kriteria tertulis sebelum tahap dimulai. Lolos prototipe berarti, misalnya, lima calon pelanggan memakai contoh dan tiga bersedia membayar uji. Uji berhasil berarti pembayaran terjadi, pemakaian berlanjut di bulan kedua, dan jam dukungan masih dalam batas. Pujian bukan bukti. Biaya tahap yang sudah keluar tidak dihitung lagi pada gerbang berikutnya, karena sudah tenggelam (sunk cost, C04).

Bertahap punya harga: lebih lambat, kadang lebih mahal per unit, dan ada peluang pasar yang hanya terbuka bagi yang datang penuh sejak awal. Kalau efek jaringan sangat kuat (bab 2), terlalu banyak gerbang bisa membuatmu kalah.

## 6.9 Uji yang Bisa Keliru

C10 bab 9 menghitung uji dulu dengan anggapan hasilnya pasti benar. Di sini kita longgarkan.

### Angka dasar

Peluang permintaan tinggi 40%. Beli sekarang: NPV +50 bila tinggi, -25 bila rendah, sehingga nilai harapannya 5. Uji berbiaya 4 membutuhkan waktu, sehingga bila membeli sesudahnya NPV tinggi menjadi 40, sementara NPV rendah tetap -25. Semua dalam juta, ilustrasi terpisah (mirip contoh C10, tetapi biaya ujinya berbeda).

Ujinya tidak sempurna:

- Bila permintaan memang tinggi, uji memberi hasil positif 80% dari waktu.
- Bila permintaan rendah, uji tetap memberi hasil positif 30% dari waktu.

### Memperbarui peluang

```
Peluang hasil positif = 0,4 x 0,8 + 0,6 x 0,3 = 0,50
Peluang tinggi bila positif = 0,32 / 0,50 = 0,64
Peluang tinggi bila negatif = 0,08 / 0,50 = 0,16
```

### Memutuskan di tiap cabang

```
Positif : 0,64 x 40 - 0,36 x 25 = 16,6   (beli)
Negatif : 0,16 x 40 - 0,84 x 25 = -14,6  (jangan beli)
Nilai uji = 0,5 x 16,6 + 0,5 x 0 - 4 = 4,3
```

Nilai uji 4,3, lebih kecil daripada membeli sekarang (5). Dengan mutu uji seperti ini, menguji tidak sepadan. Dengan uji sempurna, nilainya 0,4 x 40 - 4 = 12. Kesimpulan berbalik hanya karena mutu uji.

### Memperbaiki uji

Misalkan rancangan yang lebih baik punya hasil positif 90% saat tinggi dan 10% saat rendah, dengan biaya sama.

```
Peluang positif = 0,4 x 0,9 + 0,6 x 0,1 = 0,42
Nilai uji = 0,36 x 40 - 0,06 x 25 - 4 = 8,9
```

Sekarang uji jauh lebih baik daripada membeli langsung. Cara memperbaiki mutu uji:

- Uji perilaku membayar (pesanan dengan uang muka), bukan jawaban "tertarik".
- Uji pada kelompok pembeli yang menjadi sasaran, bukan teman.
- Lewati setidaknya satu periode yang bukan musim ramai.
- Tetapkan ambang "positif" sebelum melihat hasil.
- Hindari memberi potongan yang tidak akan ada saat penjualan sebenarnya.

Uang muka harus disertai syarat yang jelas tentang pengembalian dan waktu pengiriman. Jangan menjual sesuatu seolah sudah tersedia padahal masih uji. Katakan bahwa ini produk percobaan.

## 6.10 Opsi yang Kamu Berikan kepada Orang Lain

Fleksibilitas punya dua sisi. Saat kamu memberi orang lain hak tanpa kewajiban, kamu **menjual opsi**, sering tanpa dibayar.

Bentuk yang umum:

- Harga dikunci enam bulan, pembeli bebas memesan atau tidak.
- Pesanan boleh dibatalkan sampai sehari sebelum kirim.
- Klien software boleh meminta revisi tanpa batas.
- Penawaran berlaku tanpa tanggal kedaluwarsa.
- Eksklusivitas diberikan tanpa komitmen jumlah.

### Menghitung harga kunci

Pembeli meminta harga 60 (ribu per lusin) dikunci enam bulan untuk 200 lusin per bulan. Kamu perkirakan peluang 30% biaya bahan naik sehingga tanpa kunci kamu akan menaikkan harga menjadi 63.

```
Kehilangan bila naik = 3 x 200 x 6 = 3.600 (ribu)
Nilai harapan        = 0,3 x 3.600 = 1.080, atau sekitar Rp 1,08 juta
Per lusin            = 1.080 / 1.200 = 0,9 ribu
```

Ini hitungan kasar. Ia mengabaikan kemungkinan pembeli pergi bila harga naik dan hanya memakai satu tingkat kenaikan. Namun sudah cukup untuk memulai tawar-menawar: kunci harga boleh, asal ada komitmen jumlah, uang muka, harga sedikit lebih tinggi, masa lebih pendek, atau klausul penyesuaian bila harga bahan melewati ambang yang disepakati. Cara merundingkannya dibahas di C12, dan isi kontrak sebaiknya diperiksa secara hukum.

Memberi opsi tidak selalu salah. Garansi dan hak batal bisa menjadi alasan pelanggan memilihmu. Yang penting kamu tahu harganya, memberinya dengan sengaja, dan menepatinya. Menghilangkan hak yang sudah dijanjikan secara diam-diam, atau menyembunyikannya di syarat yang tak terbaca, merusak kepercayaan dan bisa melanggar aturan perlindungan konsumen (cek aturan terbaru).

### Membeli opsi lewat kontrak

Kebalikannya, kamu bisa membayar untuk memperoleh hak. Pemasok (fiktif) menawarkan: bayar premi 0,5 juta, lalu dalam tiga bulan kamu boleh, tanpa wajib, membeli 500 kg parafin pada harga 30 ribu per kg. Perkiraanmu, harga pasar tiga bulan lagi 36 ribu (peluang 40%) atau 28 ribu (60%). Angka ilustrasi, bukan harga pasar.

```
Hak (opsi):
  harga 36 : pakai hak, hemat 6 x 500 = 3.000 ribu
  harga 28 : abaikan, beli di pasar, hemat 0
  Nilai harapan = 0,4 x 3.000 = 1.200 ribu
  Bersih = 1.200 - 500 = 700 ribu

Kewajiban beli pada harga 30, tanpa premi:
  0,4 x 3.000 + 0,6 x (-1.000) = 600 ribu
```

Pada angka ini hak lebih bernilai daripada kewajiban, dan kerugian terburuknya hanya premi. Sebelum menerima, tanyakan apakah pemasok sanggup menepati bila harga sungguh melonjak, sebab hak atas pemasok yang tidak bisa mengirim tidak ada nilainya. Tanyakan pula mutu bahan yang dijamin, cara menyatakan bahwa hak dipakai, dan batas waktunya. Tulis semuanya. Kalau Pak Joko belum pernah memakai bahan dari pemasok itu, uji dulu dalam jumlah kecil.

## 6.11 Opsi Tidak Selalu Bisa Dijumlahkan

Dua opsi yang bekerja di keadaan berbeda, seperti keluar saat lemah dan memperluas saat kuat, nilainya kira-kira bisa dijumlahkan. Dua opsi yang bekerja di keadaan sama tidak.

Contoh: di keadaan lemah (nilai meneruskan 28), ada dua jalan. Menjual mesin memberi 34. Mengalihkan mesin ke produk lain memberi 32.

```
Hanya hak jual  : tambahan 34 - 28 = 6
Hanya hak alih  : tambahan 32 - 28 = 4
Keduanya        : terbesar dari (28, 34, 32) = 34, tambahan 6
```

Bukan 10. Kamu hanya bisa memilih satu jalan. Saat menyusun daftar opsi, kelompokkan menurut keadaan yang memicunya, lalu hitung pilihan terbaik di tiap keadaan.

Interaksi juga bisa berlawanan arah. Utang berjaminan mesin bisa membuat hak menjual mesin tidak bebas. Kontrak eksklusif bisa mematikan hak memperluas ke pelanggan lain.

## 6.12 Melaksanakan Opsi

Nilai opsi hanya terwujud bila dilaksanakan atau dilepas pada waktunya. Kegagalan yang sering terjadi bukan salah hitung, melainkan tidak ada yang memutuskan.

### Daftar opsi

Buat satu tabel yang hidup.

| Opsi | Biaya menjaga | Pemicu pelaksanaan | Tenggat | Pemilik |
|---|---|---|---|---|
| Sewa cetakan, boleh beli | Sewa per bulan | Pesanan diperpanjang tertulis | Sebulan sebelum sewa habis | Pak Hasan |
| Uji warna khusus | Sampel, waktu Wati | Pesanan berbayar di atas ambang | Akhir bulan ketiga | Dina |
| Kartu resep warna | Waktu Pak Joko | Dipakai orang kedua dengan hasil setara | Akhir bulan keenam | Dina |
| Prototipe jadwal konten | Jam Bayu dan Sinta | Kriteria gerbang 1 | Minggu keenam | Raka |

Kartu resep adalah opsi yang layak diperhatikan. Ia memberi hak melayani pesanan saat Pak Joko tidak ada, dan hanya bisa dibeli selama beliau bersedia mengajar. Sampaikan tujuannya dengan jujur, hargai pengetahuannya, sepakati siapa yang boleh mengakses resep, dan simpan dengan aman.

### Tanggal tinjau

Untuk tiap opsi, tulis tiga kemungkinan hasil di tanggal tinjau: laksanakan, perpanjang (dengan alasan dan biaya baru), atau lepas. Tanpa pilihan "lepas" yang sungguh-sungguh, daftar opsi berubah menjadi daftar proyek setengah jalan yang menghabiskan perhatian.

### Kapan tidak menunggu

Jangan menunggu bila arus kas yang hilang besar, pesaing bisa mengunci pelanggan atau pemasok, peluangnya punya tenggat, atau menunggu tidak akan menghasilkan informasi. Komitmen penuh kadang menjadi strategi yang benar. Menutup pintu belakang bisa membuat pelanggan dan karyawan percaya kamu serius (C10 bab 6 tentang komitmen).

### Contoh lembar satu opsi

Daftar di atas cukup untuk memantau. Untuk opsi yang biayanya terasa, tulis satu lembar sebelum dimulai. Contoh fiktif:

| Bagian | Isi |
|---|---|
| Hak yang dibeli | Memakai cetakan sewaan enam bulan dengan hak beli |
| Biaya memperoleh | Sewa 0,9 juta per bulan, angkut, satu hari uji cetak |
| Kerugian terburuk | Seluruh sewa ditambah barang cacat masa uji |
| Ketidakpastian yang ditunggu | Apakah pesanan diperpanjang |
| Kapan terjawab | Paling lambat bulan kelima, diminta tertulis kepada pembeli |
| Aturan | Diperpanjang dan selisih cukup: beli atau lanjut sewa setelah dibandingkan. Tidak: kembalikan |
| Pemilik | Pak Hasan memutuskan, Dina memantau, Bu Tini memeriksa mutu |
| Tanggal keputusan | Sebulan sebelum sewa habis |

Lembar ini juga alat bicara. Ketika anggota keluarga berbeda pendapat, perdebatan bisa dipersempit ke satu baris: apakah perpanjangan itu mungkin, atau apakah kerugian terburuknya sanggup ditanggung. Perbedaan yang sempit lebih mudah diselesaikan daripada "saya mau beli" melawan "saya tidak mau".

### Dua kekeliruan saat melaksanakan

Kekeliruan pertama, terlambat melepas. Sewa diperpanjang otomatis bulan demi bulan karena tidak ada yang mau membuat keputusan. Kekeliruan kedua, terlalu cepat melaksanakan: satu bulan ramai membuat tim membeli, lalu bulan berikutnya sepi. Aturan tertulis dengan ambang lebih dari satu periode, seperti "tiga bulan berturut-turut", melindungi dari keduanya. Aturan boleh diubah, tetapi ubahlah di rapat tinjau dengan alasan yang dicatat, bukan di tengah kegembiraan atau kepanikan.

## 6.13 Opsi dan Skenario

Skenario di bab 5 memberi keadaan yang mungkin, opsi memberi tindakan yang disiapkan untuknya. Hubungkan keduanya.

| Pilihan | Bentuknya sebagai opsi |
|---|---|
| Langkah membentuk asumsi | Sering bukan opsi, melainkan kerjakan saja |
| Langkah melindungi | Put: pemasok cadangan, peralatan yang bisa dijual |
| Langkah memanfaatkan dunia baik | Call: ruang perluasan, hak beli, uji pasar |
| Tanda peringatan | Aturan pelaksanaan opsi |

Timothy Luehrman, dalam artikel Harvard Business Review "Strategy as a Portfolio of Real Options" (1998, cek sumbernya), menggambarkan strategi sebagai kumpulan opsi yang matang pada waktu berbeda, sebagian siap dilaksanakan, sebagian perlu dirawat, sebagian dilepas. Cara pandang itu berguna asal jumlah opsinya sepadan dengan perhatian tim. Dua atau tiga orang dengan sepuluh opsi terbuka tidak sedang fleksibel, mereka sedang terpecah.

### Membicarakan opsi tanpa istilah teknis

Kata "real option" jarang membantu di meja makan. Terjemahkan menjadi pertanyaan sehari-hari yang bisa dijawab oleh orang yang tidak pernah membaca buku keuangan:

- "Kalau ternyata sepi, kita bisa mundur dengan rugi berapa?"
- "Apa yang perlu kita lihat dulu sebelum mengeluarkan uang yang besar?"
- "Kalau ternyata ramai, apa yang harus sudah siap supaya kita tidak ketinggalan?"
- "Sampai kapan kita menunggu, dan siapa yang mengingatkan?"
- "Janji apa yang sedang kita berikan kepada pembeli, dan berapa harganya kalau keadaan berubah?"

Pengalaman orang yang sudah lama di usaha sangat berguna untuk menjawabnya. Pak Hasan mungkin tahu bahwa cetakan bekas sulit dijual di luar musim, atau bahwa pemasok tertentu biasanya memberi kabar lebih dulu. Itu masukan langsung untuk harga keluar dan tanda pemicu. Dina bisa mencatat jawaban tersebut lalu menguji yang bisa diuji, misalnya menanyakan harga bekas kepada dua pembeli sebelum menganggapnya pasti.

Jangan memakai struktur opsi untuk memaksakan keinginanmu lewat jalan belakang, misalnya menyebut sebuah pembelian "hanya uji" padahal kamu sudah berniat tidak akan berhenti. Kalau keputusan sebenarnya sudah diambil, katakan sebagai keputusan, lengkap dengan risikonya. Kepercayaan di tim kecil jauh lebih sulit dipulihkan daripada uang sewa yang terbuang. Demikian juga kepada karyawan: bila sebuah peran dibuat untuk masa percobaan, sampaikan jangka waktu dan kriterianya sejak awal, bukan setelahnya, dan cek aturan ketenagakerjaan terbaru untuk bentuk hubungan kerjanya. Fleksibilitas yang diperoleh dengan memindahkan ketidakpastian kepada orang yang tidak diberi tahu bukan strategi yang baik.

## 6.14 Studi Kasus

### Kasus 1: Merck dan penelitian obat

Perusahaan farmasi Merck sering disebut sebagai contoh penggunaan pemikiran opsi. Dalam wawancara di Harvard Business Review pada 1994, direktur keuangannya saat itu, Judy Lewent, menjelaskan bahwa investasi penelitian dengan hasil sangat tidak pasti dapat dipandang seperti membeli opsi: pembayaran awal memberi hak, bukan kewajiban, untuk melanjutkan (cek sumbernya). Pelajaran yang aman: struktur bertahap dan sangat tidak pasti cocok dengan cara berpikir opsi. Jangan menyimpulkan bahwa rumus keuangan cocok untuk proyek apa pun di usaha kecil. Perusahaan besar punya banyak proyek sekaligus sehingga sebagian kegagalan tertutup oleh keberhasilan lain, sementara Studio Kanvas mungkin hanya sanggup gagal satu kali.

### Kasus 2: Pelita Jaya, sewa atau beli cetakan

Sebuah lembaga (fiktif) memesan selama enam bulan dan mungkin memperpanjang enam bulan lagi. Cetakan tambahan bisa dibeli 15 juta atau disewa 0,9 juta per bulan. Bila dibeli, ia bisa dijual lagi sekitar 8 juta setelah enam bulan atau 6 juta setelah dua belas bulan. Semua angka ilustrasi.

```
Beli sekarang:
  tidak diperpanjang : 15 - 8 = 7,0
  diperpanjang       : 15 - 6 = 9,0

Sewa dulu, beli bila diperpanjang:
  tidak diperpanjang : 6 x 0,9 = 5,4
  diperpanjang       : 5,4 + (15 - 8) = 12,4
```

Untuk jalur "diperpanjang" pada sewa, cetakan yang dibeli di bulan ketujuh dianggap kehilangan nilai 7 juta dalam enam bulan, sama seperti cetakan baru. Kalau p adalah peluang perpanjangan:

```
Biaya harapan beli = 7,0 + 2,0p
Biaya harapan sewa = 5,4 + 7,0p
Sama ketika 5p = 1,6, yaitu p = 32%
```

Di bawah 32%, sewa lebih murah. Di atasnya, beli. Ada opsi lain yang perlu diperiksa: melanjutkan sewa di periode kedua (total 10,8), yang lebih murah daripada 12,4. Dengan jalur itu, sewa menjadi 5,4 + 5,4p, dan titik impasnya bergeser ke sekitar 47%. Periksa selalu apakah daftar tindakanmu lengkap. Selain biaya harapan, sewa juga membatasi kerugian terburuk: bila cetakan beli ternyata tidak laku dijual, uang yang tertanam bisa mendekati 15 juta.

Bu Tini perlu memastikan cetakan sewaan menghasilkan mutu yang sama sebelum pesanan pertama dikerjakan.

### Kasus 3: Studio Kanvas dan klausul "boleh berhenti kapan saja"

Seorang calon klien (fiktif) meminta kontrak pengembangan enam bulan dengan hak berhenti kapan saja dengan pemberitahuan tujuh hari, dan harga bulanan yang sama dengan proyek penuh. Untuk memenuhinya, Studio Kanvas harus menolak pekerjaan lain dan mengontrak satu desainer lepas selama enam bulan.

Raka menghitung: hak berhenti itu adalah opsi yang diberikan kepada klien, sedangkan komitmen studio tetap penuh. Usul tandingan mereka: kontrak dibagi tiga tahap dua bulanan dengan serah terima jelas, pemberitahuan 30 hari, pembayaran di awal tiap tahap, dan kontrak desainer mengikuti tahap. Klien tetap bisa berhenti, studio tidak menanggung seluruh risikonya sendiri. Sinta menambahkan bahwa kepemilikan hasil desain per tahap harus tertulis. Isi kontrak diperiksa secara hukum.

## 6.15 Kesalahan Umum

1. **Menyebut penundaan sebagai opsi.** Tanpa informasi yang akan datang dan aturan pelaksanaan, itu hanya menunda.
2. **Membenarkan proyek buruk dengan "nilai strategis".** Sebutkan hak apa, pada keadaan apa, dengan biaya berapa.
3. **Lupa biaya menunggu.** Arus kas hilang, pesaing, dan kedaluwarsa harus masuk.
4. **Menganggap uji pasti benar.** Tanyakan seberapa sering hasil positif palsu.
5. **Membandingkan jalur yang tidak setara.** Beri hak yang sama pada kedua jalur.
6. **Menjumlahkan opsi yang saling meniadakan.**
7. **Memakai rumus keuangan dengan masukan karangan lalu percaya hasilnya.**
8. **Tidak pernah melepas.** Opsi yang tak berujung adalah beban.
9. **Memberi opsi gratis.** Kunci harga dan hak batal punya nilai.

## Rangkuman

- Opsi adalah hak tanpa kewajiban. Nilainya datang dari kemampuan menghindari keadaan buruk sambil tetap bisa mengambil keadaan baik.
- Periksa enam syarat sebelum menyebut sesuatu opsi.
- Hitung pohon keputusan dari belakang, dan bandingkan jalur yang lengkap.
- Model binomial menunjukkan logika nilai opsi, tetapi masukan usaha kecil jarang cukup baik untuk ketelitiannya.
- Bertahap bisa mengubah proyek bernilai negatif menjadi positif.
- Uji yang lemah bisa tidak sepadan. Mutu uji menentukan nilainya.
- Kamu juga bisa menjual opsi kepada pelanggan. Hargai atau batasi.
- Tulis pemicu, tenggat, pemilik, dan pilihan untuk melepas.

## Glosarium

| Istilah | Arti |
|---|---|
| Call option | Hak membeli atau memperluas pada biaya tertentu |
| Put option | Hak menjual atau keluar pada nilai tertentu |
| NPV statis | NPV tanpa memperhitungkan keputusan di kemudian hari |
| Expanded NPV | NPV statis ditambah nilai opsi |
| Volatilitas | Lebar kemungkinan nilai di masa depan |
| Binomial | Model dengan dua kemungkinan nilai per periode |
| Risk-neutral probability | Peluang alat hitung untuk mendiskonto dengan bunga bebas risiko |
| Compound option | Opsi atas opsi, seperti investasi bertahap |
| Gerbang (stage gate) | Titik keputusan antar tahap |
| Positif palsu | Uji memberi hasil baik padahal keadaan buruk |
| Opsi beralih | Hak memakai aset untuk tujuan lain |
| Premi opsi | Harga yang dibayar untuk memperoleh hak |

## Soal Latihan

Semua angka ilustrasi terpisah.

### A. Konsep

1. Apa bedanya opsi, komitmen, dan harapan? Beri contoh dari usaha.
2. Mengapa ketidakpastian yang lebih besar dapat menaikkan nilai opsi tetapi tidak menaikkan nilai proyek yang tidak fleksibel?
3. Sebutkan tiga keadaan ketika menunggu lebih buruk daripada bertindak sekarang.
4. Mengapa peluang netral risiko bukan perkiraan peluang kejadian?
5. Jelaskan bagaimana sebuah syarat penjualan bisa berarti kamu menjual opsi.

### B. Hitungan dan Penerapan

6. Investasi 60 juta. Setahun lagi nilai arus kas lanjutan menjadi 90 (peluang 50%) atau 40. Arus kas tahun pertama diabaikan, diskonto 10%. Hitung NPV membeli sekarang, nilai menunggu, dan nilai opsi menunda.
7. Nilai proyek hari ini 200, setahun lagi naik 1,5 kali atau turun menjadi 0,6 kali. Biaya menjalankannya setahun lagi 200, bunga bebas risiko 5%. Hitung nilai opsi dengan model binomial.
8. Tahap 1 berbiaya 8 dengan peluang lolos 50%. Tahap 2 berbiaya 40, berhasil dengan peluang 60% bernilai 100, gagal bernilai 10. Diskonto diabaikan. (a) Hitung nilai jalur bertahap. (b) Pada peluang tahap 2 berapa jalur ini impas?
9. Permintaan tinggi berpeluang 50%. NPV beli sekarang +30 atau -20. Uji berbiaya 3, hasil positif 80% saat tinggi dan 20% saat rendah, dan NPV sesudah uji sama dengan sekarang. Haruskah diuji?
10. Pembeli meminta harga dikunci empat bulan untuk 300 lusin per bulan. Peluang 25% kamu seharusnya bisa menaikkan harga Rp 4.000 per lusin. Berapa nilai harapan yang kamu lepas, total dan per lusin? Sebutkan dua syarat yang akan kamu minta.

### C. Kasus

11. Pak Hasan (fiktif) ingin membangun gudang permanen untuk menyimpan stok bahan enam bulan. Susun tiga bentuk tindakan yang memberi fleksibilitas lebih besar, sebutkan apa hak dan biayanya masing-masing, informasi apa yang akan membuatnya dilaksanakan atau dilepas, dan bagaimana kamu menyampaikannya.
12. Raka (fiktif) berkata, "Produk ini memang rugi di hitungan, tetapi ini opsi strategis." Susun lima pertanyaan yang akan kamu ajukan, dan sebutkan jawaban apa yang membuatmu setuju atau menolak.

## Tugas Lapangan: Daftar Opsi

1. Inventarisasi opsi yang sudah kamu punya di pabrik dan usaha software, termasuk yang tidak disadari.
2. Inventarisasi opsi yang kamu berikan kepada pelanggan, pemasok, dan klien.
3. Pilih satu keputusan investasi nyata dan gambar pohon keputusannya, paling sedikit dua jalur yang setara.
4. Cari satu titik patah dan bicarakan hasilnya dengan orang yang akan ikut menjalankan.
5. Rancang satu uji, tulis perkiraan positif palsunya dan ambang "positif".
6. Buat daftar opsi dengan biaya, pemicu, tenggat, dan pemilik. Tetapkan tanggal tinjau pertama.
7. Catat minimal satu opsi yang akan kamu lepas, dengan alasan.

## Bacaan Lanjutan

- Avinash K. Dixit dan Robert S. Pindyck, *Investment under Uncertainty* (teknis)
- Lenos Trigeorgis, *Real Options*
- Martha Amram dan Nalin Kulatilaka, *Real Options: Managing Strategic Investment in an Uncertain World*
- Tom Copeland dan Vladimir Antikarov, *Real Options: A Practitioner's Guide*
- Timothy A. Luehrman, "Strategy as a Portfolio of Real Options", Harvard Business Review, 1998
- Nancy A. Nichols, "Scientific Management at Merck: An Interview with CFO Judy Lewent", Harvard Business Review, 1994
