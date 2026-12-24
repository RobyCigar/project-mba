# Bab 4. Variasi dan Kontrol Proses Statistik

> OPS2 Manajemen Kualitas dan Perbaikan Proses. Bab ini mengajarkan cara membedakan naik turun yang wajar dari tanda bahwa proses berubah, lalu menilai apakah proses mampu memenuhi spesifikasi. Siapkan spreadsheet, timbangan digital, dan data dari bab 3.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan variasi sebab wajar (common cause) dan sebab khusus (special cause), serta tindakan yang berbeda untuk masing-masing.
2. Membuat run chart dan menafsirkannya.
3. Memilih jenis control chart yang sesuai dengan data.
4. Menghitung dan membaca chart I-MR, X-bar dan R, p, serta c.
5. Menerapkan aturan sinyal tanpa membuang data seenaknya.
6. Menghitung Cp, Cpk, Pp, dan Ppk, serta menjelaskan batasnya.
7. Menjalankan control chart sebagai kebiasaan di tim kecil.

Kalau di akhir bab kamu bisa menjawab, "Apakah hari ini ada yang tidak beres, atau ini hanya naik turun biasa, dan apakah cara kerja kita sekarang cukup untuk memenuhi janji kepada pelanggan?", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Bab ini banyak hitungan. Alokasikan dua sampai tiga minggu. Hitung setiap contoh sendiri di spreadsheet sebelum membaca hasilnya. Yang lebih penting daripada rumus adalah kebiasaan bertanya: data ini urut waktu atau tidak, dan apa yang akan saya lakukan kalau titiknya keluar batas?

C07 bab 5 memperkenalkan p-chart, X-bar dan R, serta Cp dan Cpk secara ringkas. C05 memberimu dasar rata-rata, simpangan baku, dan distribusi normal. Di sini kamu memperdalam pemilihan chart, pengambilan subgroup, aturan sinyal, dan penafsiran kapabilitas. Kalau simpangan baku terasa asing, baca ulang C05 bab 1 sebelum lanjut.

## 4.1 Mengapa Angka Naik Turun

Timbang sepuluh batang LP-80 dari satu cetakan yang sama. Kamu tidak akan mendapat sepuluh angka identik. Suhu parafin sedikit berbeda di awal dan akhir tuang, tangan menuang tidak persis sama, cetakan punya volume yang sedikit berbeda, dan timbangan punya ketidakpastian sendiri. Ribuan hal kecil ini selalu ada.

Variasi tidak bisa dihilangkan sepenuhnya. Yang bisa dilakukan adalah memahaminya, mengecilkannya kalau perlu, dan mengenali kapan ada sesuatu yang baru.

### Sebab wajar dan sebab khusus

Gagasan ini dikembangkan Walter Shewhart pada 1920-an saat bekerja di lingkungan Western Electric dan Bell Labs.

| Aspek | Sebab wajar | Sebab khusus |
|---|---|---|
| Sumber | Banyak faktor kecil yang selalu ada | Kejadian tertentu yang tidak biasa |
| Pola | Acak dalam rentang tertentu | Lonjakan, pergeseran, atau tren |
| Contoh pabrik lilin | Sedikit beda tuang antar batang | Drum parafin baru, timbangan rusak, listrik mati |
| Siapa bisa memperbaiki | Umumnya pemilik proses, dengan mengubah sistem | Sering orang di lantai, dengan menemukan kejadiannya |
| Tindakan | Ubah alat, metode, atau bahan | Cari, hilangkan, dan cegah terulang |

Proses yang hanya punya sebab wajar disebut **stabil** atau **terkendali** (in control). Hasilnya bisa diperkirakan dalam rentang tertentu. Terkendali tidak berarti baik: proses bisa stabil menghasilkan 8% cacat setiap hari.

### Dua jenis kesalahan

Ketika melihat angka buruk, kamu bisa salah dengan dua cara.

- **Menganggap sebab wajar sebagai sebab khusus.** Kamu mencari kambing hitam atau mengubah setelan karena hari yang sebenarnya normal. Mengubah setelan berdasarkan naik turun acak disebut **tampering** dan biasanya memperbesar variasi.
- **Menganggap sebab khusus sebagai sebab wajar.** Kamu mengabaikan tanda, lalu masalahnya berlanjut berhari-hari.

Control chart adalah alat untuk menyeimbangkan kedua risiko. Ia tidak menghapus keduanya.

### Demonstrasi tampering

Bayangkan proses stabil di 80 gram dengan sebaran acak. Seorang operator mengatur takaran setelah tiap batang: kalau batang 0,5 gram terlalu berat, takaran dikurangi 0,5 gram untuk batang berikutnya. Koreksi itu mengejar galat yang sudah lewat. Galat batang berikutnya acak dan tidak ada hubungannya dengan batang tadi, sehingga hasilnya mendapat dua sumber acak sekaligus: galat alami dan penyesuaian dari galat sebelumnya. Untuk model sederhana ini, variansinya menjadi sekitar dua kali lipat, atau simpangan baku naik sekitar 40%.

Deming memakai percobaan corong (funnel experiment) untuk menunjukkan hal serupa. Pelajarannya: atur proses hanya bila ada bukti bahwa pusatnya bergeser.

## 4.2 Run Chart: Langkah Pertama

**Run chart** adalah grafik data berurutan waktu dengan garis median. Tidak butuh rumus, cukup untuk melihat pola.

Langkahnya:

1. Catat data berurutan waktu, jangan diurutkan menurut nilai.
2. Gambar titik dan hubungkan.
3. Tarik garis median.
4. Cari pola: deret panjang di satu sisi, tren naik atau turun terus, atau lompatan.

Contoh ilustrasi terpisah, jumlah batang retak per hari dalam 12 hari: 4, 6, 3, 5, 4, 7, 5, 8, 9, 10, 9, 11. Mediannya 6,5. Lima hari terakhir semua di atas median, dan angkanya cenderung naik. Itu alasan untuk bertanya apa yang berubah. Run chart tidak bilang apa penyebabnya.

Angka tanpa urutan waktu menyembunyikan banyak hal. Rata-rata bulanan 80,0 gram bisa berasal dari proses yang tenang atau dari proses yang bergeser dari 79 ke 81. Histogram yang sama bisa muncul dari keduanya.

## 4.3 Anatomi Control Chart

**Control chart** adalah run chart yang ditambah garis tengah dan dua batas kendali:

```
Garis tengah (CL) = rata-rata proses
UCL               = CL + 3 x simpangan yang diharapkan
LCL               = CL - 3 x simpangan yang diharapkan
```

Pilihan tiga simpangan baku adalah kompromi praktis: cukup lebar sehingga alarm palsu jarang, cukup sempit sehingga pergeseran besar terdeteksi. Kalau sebarannya mendekati normal, sekitar 99,7% titik jatuh di dalam batas, sehingga satu titik di luar adalah kejadian yang jarang.

### Batas kendali bukan batas spesifikasi

| | Batas kendali | Batas spesifikasi |
|---|---|---|
| Sumber | Data proses | Kebutuhan pelanggan atau standar |
| Pertanyaan | Apakah proses berubah? | Apakah produk diterima? |
| Contoh LP-80 | Dihitung dari rata-rata sampel | 78 sampai 82 gram |
| Berubah kalau | Proses diubah secara sengaja | Pelanggan atau keputusan berubah |

Jangan menggambar garis spesifikasi pada chart rata-rata. Rata-rata lima batang jauh lebih tenang daripada batang tunggal, sehingga garis spesifikasi di sana memberi rasa aman palsu.

## 4.4 Memilih Chart

Pertanyaan pertama adalah jenis datanya.

| Data | Situasi | Chart |
|---|---|---|
| Variabel, satu nilai per waktu | Takaran pewarna per batch, suhu tuang | I-MR |
| Variabel, sampel kecil 2 sampai 9 | Berat 5 batang per batch | X-bar dan R |
| Atribut, proporsi unit cacat | Batang cacat dari yang diperiksa | p |
| Atribut, jumlah unit cacat, n tetap | Batang cacat dari tepat 200 | np |
| Atribut, jumlah cacat, area tetap | Cacat permukaan per 100 batang | c |
| Atribut, jumlah cacat per unit, area berubah | Cacat per batang dengan ukuran batch berbeda | u |

Aturan cepat: kalau bisa diukur dalam angka, pakai chart variabel. Chart variabel mendeteksi pergeseran jauh lebih cepat dengan sampel kecil, karena berat 81,8 gram memberi peringatan sebelum ada batang yang gagal.

## 4.5 Chart I-MR: Satu Nilai per Batch

**I** berarti individual, **MR** berarti moving range, yaitu selisih mutlak antara dua nilai berurutan. Chart ini cocok kalau hanya ada satu ukuran per batch.

```
MR(i)  = | x(i) - x(i-1) |
MR-bar = rata-rata MR
Batas I  = x-bar +/- 2,66 x MR-bar
Batas MR = 3,267 x MR-bar (bawah 0)
```

Angka 2,66 berasal dari 3 dibagi konstanta d2 = 1,128 untuk pasangan dua nilai.

### Contoh: takaran pewarna

Dina menimbang pewarna 20 batch. Target resep 17,6 gram dengan toleransi 0,5 gram, mengikuti contoh di OPS1 (angka ilustrasi terpisah).

| Batch | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Gram | 17,6 | 17,5 | 17,7 | 17,6 | 17,4 | 17,6 | 17,8 | 17,5 | 17,6 | 17,7 |

| Batch | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| Gram | 17,5 | 17,6 | 17,4 | 17,7 | 17,6 | 18,4 | 17,5 | 17,6 | 17,7 | 17,5 |

```
x-bar  = 352,5 / 20 = 17,625 gram
MR-bar = 4,5 / 19   = 0,237 gram
UCL    = 17,625 + 2,66 x 0,237 = 18,26
LCL    = 17,625 - 2,66 x 0,237 = 17,00
UCL MR = 3,267 x 0,237 = 0,77
```

Batch 16 bernilai 18,4, di atas UCL. MR batch 16 adalah 0,8 dan batch 17 adalah 0,9, keduanya di atas 0,77. Itu sinyal. Nilai itu juga di luar toleransi 17,1 sampai 18,1.

Penelusuran menunjukkan bahwa pada batch 16 pewarna ditakar dengan sendok karena timbangan dipakai di meja lain (ilustrasi). Sebabnya ditemukan dan bisa dicegah, sehingga batas dihitung ulang tanpa batch itu:

```
x-bar  = 17,58
MR-bar = 0,161
UCL    = 18,01      LCL = 17,16
UCL MR = 0,53
```

Perhatikan bahwa batasnya menjadi lebih sempit. Satu titik ekstrem memperlebar batas dan bisa menyembunyikan sinyal lain. Karena itu batas yang dipakai untuk memantau ke depan sebaiknya berasal dari periode stabil. Batas 17,16 sampai 18,01 ternyata berada di dalam toleransi 17,1 sampai 18,1, sebuah pertanda baik yang akan kamu ukur dengan kapabilitas.

### Hati-hati dengan alat ukur yang terlalu kasar

Kalau timbangan hanya berskala 1 gram untuk pewarna sekitar 17 gram, sebagian besar MR akan nol, MR-bar kecil, dan batasnya menjadi aneh. Alat harus bisa membedakan variasi yang ingin dilihat, seperti dibahas di OPS1 dan bab 3.

## 4.6 Chart X-bar dan R: Sampel Kecil

### Subgroup rasional

**Subgroup rasional** adalah kumpulan unit yang dibuat dalam kondisi semirip mungkin, misalnya lima batang berurutan dari satu tuang. Tujuannya: variasi **di dalam** subgroup hanya mencerminkan sebab wajar, sehingga perubahan **antar** subgroup terlihat.

Kalau kamu mengambil satu batang dari lima cetakan berbeda ke dalam satu subgroup dan cetakan-cetakan itu memang berbeda, rentang subgroup membesar, batas melebar, dan sinyal tersembunyi. Sebaliknya, pilih cara pengelompokan yang menjawab pertanyaanmu, lalu tuliskan caranya.

```
Untuk tiap subgroup: rata-rata dan R (maks - min)
X-double-bar = rata-rata dari semua rata-rata
R-bar        = rata-rata semua R
Batas X-bar  = X-double-bar +/- A2 x R-bar
Batas R      = D4 x R-bar (atas), D3 x R-bar (bawah)
```

| n | A2 | D3 | D4 | d2 |
|---|---|---|---|---|
| 2 | 1,880 | 0 | 3,267 | 1,128 |
| 3 | 1,023 | 0 | 2,575 | 1,693 |
| 4 | 0,729 | 0 | 2,282 | 2,059 |
| 5 | 0,577 | 0 | 2,114 | 2,326 |
| 6 | 0,483 | 0 | 2,004 | 2,534 |

Ini konstanta baku yang tercantum di buku kontrol mutu (buku lain bisa berbeda di angka ketiga karena pembulatan). Untuk n lebih besar dari sekitar 9, chart X-bar dan S (simpangan baku) lebih tepat.

### Contoh: berat LP-80

Dina mengambil 5 batang berurutan dari satu tuang, sekali per batch, selama 20 batch (angka ilustrasi terpisah). Spesifikasi 80 gram plus minus 2 gram.

| Batch | Berat lima batang (gram) | Rata-rata | R |
|---|---|---|---|
| 1 | 80,0; 80,4; 80,0; 79,9; 79,6 | 79,98 | 0,8 |
| 2 | 79,8; 80,5; 80,1; 80,5; 80,0 | 80,18 | 0,7 |
| 3 | 80,4; 80,3; 79,3; 80,7; 80,5 | 80,24 | 1,4 |
| 4 | 80,1; 78,9; 78,8; 79,3; 79,5 | 79,32 | 1,3 |
| 5 | 80,2; 80,0; 80,3; 79,6; 80,2 | 80,06 | 0,7 |
| 6 | 80,5; 79,9; 81,2; 80,6; 81,0 | 80,64 | 1,3 |
| 7 | 79,6; 79,5; 79,7; 79,8; 80,2 | 79,76 | 0,7 |
| 8 | 80,2; 79,9; 79,6; 79,8; 80,8 | 80,06 | 1,2 |
| 9 | 79,6; 80,1; 80,2; 79,2; 80,0 | 79,82 | 1,0 |
| 10 | 80,5; 78,7; 79,6; 79,7; 79,4 | 79,58 | 1,8 |
| 11 | 80,5; 80,2; 79,4; 80,7; 80,6 | 80,28 | 1,3 |
| 12 | 80,6; 80,9; 80,3; 80,2; 79,4 | 80,28 | 1,5 |
| 13 | 80,2; 79,6; 79,7; 79,2; 79,4 | 79,62 | 1,0 |
| 14 | 81,0; 82,0; 80,2; 80,5; 81,4 | 81,02 | 1,8 |
| 15 | 80,8; 80,3; 79,0; 78,6; 80,2 | 79,78 | 2,2 |
| 16 | 79,5; 79,3; 80,4; 80,5; 80,0 | 79,94 | 1,2 |
| 17 | 80,2; 80,3; 81,0; 80,4; 80,4 | 80,46 | 0,8 |
| 18 | 80,5; 79,3; 80,9; 80,7; 80,5 | 80,38 | 1,6 |
| 19 | 78,7; 79,5; 80,3; 78,8; 79,7 | 79,40 | 1,6 |
| 20 | 80,6; 79,3; 80,9; 80,3; 79,9 | 80,20 | 1,6 |

Seluruh 100 batang berada dalam spesifikasi (nilai tertinggi 82,0, yaitu tepat di batas).

```
X-double-bar = 80,05
R-bar        = 1,275
UCL X-bar    = 80,05 + 0,577 x 1,275 = 80,79
LCL X-bar    = 80,05 - 0,577 x 1,275 = 79,31
UCL R        = 2,114 x 1,275 = 2,70
LCL R        = 0
```

Baca chart R lebih dulu. Semua R di bawah 2,70, jadi sebaran di dalam subgroup stabil dan batas X-bar bisa dipakai. Pada chart X-bar, batch 14 dengan 81,02 berada di atas UCL. Tidak satu pun batangnya dinyatakan gagal, tetapi prosesnya jelas bergeser. Inilah keunggulan data variabel: peringatan datang sebelum ada produk yang ditolak.

Misalkan catatan kejadian menunjukkan parafin batch 14 diisi ke cetakan yang baru dibersihkan dengan sisa lapisan lama yang membuat batang lebih penuh (ilustrasi). Setelah sebabnya ditangani, hitung ulang dari 19 subgroup:

```
X-double-bar = 80,00
R-bar        = 1,247
UCL X-bar    = 80,72      LCL X-bar = 79,28
UCL R        = 2,64
```

Batch 4 (79,32) masih di dalam batas, tipis. Jangan menghapusnya hanya karena dekat.

### Menerapkan zona pada data LP-80

Aturan sinyal di bagian 4.8 memakai satuan s, yaitu sepertiga jarak garis tengah ke batas. Untuk chart X-bar stabil di atas:

```
s      = (80,72 - 80,00) / 3 = 0,24 gram
Zona 1s: 79,76 sampai 80,24
Zona 2s: 79,52 sampai 80,48
Zona 3s: 79,28 sampai 80,72
```

Dari 19 subgroup, batch 6 (80,64) berada di luar 2s atas dan batch 4 (79,32) serta batch 19 (79,40) di luar 2s bawah. Masing-masing berdiri sendiri, tidak membentuk dua dari tiga titik berurutan di sisi yang sama, sehingga tidak ada sinyal tambahan. Menandai zona dengan garis tipis atau warna di kertas chart membuat pemeriksaan ini bisa dilakukan sekilas.

### Seberapa sering dan sebesar apa sampelnya

Pilihan ukuran dan jeda sampel adalah pertukaran antara biaya dan kecepatan mendeteksi. Sampel lebih besar membuat batas lebih sempit sehingga pergeseran kecil lebih cepat terlihat. Sampel lebih sering memperpendek waktu antara masalah muncul dan diketahui. Untuk pabrik kecil, lima batang satu kali per batch adalah titik awal yang wajar. Kalau masalah sering muncul di tengah batch, lebih baik mengambil dua kali per batch daripada menambah jumlah batang sekali ambil.

Catat juga urutan pengambilan. Lima batang dari awal tuang dan lima batang dari akhir tuang bisa berbeda karena suhu parafin turun. Kalau kamu selalu mengambil dari awal, chart tidak akan pernah melihat masalah di akhir.

### Variasi dari alat ukur dan penimbang

Angka di chart memuat dua hal: variasi produk dan variasi pengukuran. Uji sederhana: minta dua orang menimbang 10 batang yang sama, masing-masing dua kali, tanpa melihat hasil sebelumnya. Kalau selisih pengukuran ulang hampir sebesar rentang antar batang, chart kamu lebih banyak menggambarkan cara menimbang daripada proses. Bereskan cara menimbang (meja rata, posisi piring, tunggu angka stabil, tanpa angin) sebelum menghitung batas. Gagasan ini sama dengan uji kesepakatan penilai di bab 3, hanya diterapkan pada angka.

## 4.7 Chart p, c, dan u: Data Cacat

### Chart p dengan ukuran sampel berubah

Produksi harian tidak selalu sama. Chart p menghitung batas yang menyesuaikan ukuran sampel.

```
p-bar = total unit cacat / total diperiksa
s(i)  = akar( p-bar x (1 - p-bar) / n(i) )
UCL(i) = p-bar + 3 x s(i)
LCL(i) = p-bar - 3 x s(i)   (kalau negatif, pakai 0)
```

Contoh sepuluh hari, angka ilustrasi terpisah:

| Hari | Diperiksa | Cacat | p | UCL | LCL |
|---|---|---|---|---|---|
| 1 | 200 | 10 | 5,00% | 10,30% | 0,65% |
| 2 | 180 | 8 | 4,44% | 10,57% | 0,39% |
| 3 | 220 | 13 | 5,91% | 10,08% | 0,88% |
| 4 | 200 | 9 | 4,50% | 10,30% | 0,65% |
| 5 | 150 | 7 | 4,67% | 11,05% | 0% |
| 6 | 240 | 11 | 4,58% | 9,88% | 1,07% |
| 7 | 200 | 21 | 10,50% | 10,30% | 0,65% |
| 8 | 210 | 10 | 4,76% | 10,19% | 0,77% |
| 9 | 190 | 9 | 4,74% | 10,43% | 0,53% |
| 10 | 200 | 11 | 5,50% | 10,30% | 0,65% |

```
p-bar = 109 / 1.990 = 5,48%
```

Hari 7 dengan 10,50% sedikit di atas UCL 10,30%. Sinyal tipis tetap sinyal: cek apa yang berbeda. Kalau tidak ditemukan apa pun, catat dan lanjutkan, jangan membuang titik. Batas yang dihitung dari sepuluh titik juga masih goyah, jadi hitung ulang setelah 20 sampai 25 titik.

### Syarat sampel untuk chart p

Kalau p kecil dan n kecil, sebagian besar hari akan nol dan grafiknya tidak informatif. Pegangan kasar yang sering dipakai: n cukup besar sehingga n x p-bar paling tidak sekitar 5. Pada p-bar 5%, berarti n minimal sekitar 100.

### Chart c

Chart c dipakai untuk **jumlah cacat** pada area pemeriksaan yang tetap, misalnya jumlah cacat permukaan pada 100 batang per hari. Variansinya diperkirakan sama dengan rata-ratanya (model Poisson).

```
c-bar = rata-rata jumlah cacat
UCL   = c-bar + 3 x akar(c-bar)
LCL   = c-bar - 3 x akar(c-bar)  (kalau negatif, 0)
```

Contoh 15 hari, masing-masing 100 batang diperiksa (ilustrasi terpisah): 4, 6, 3, 5, 7, 4, 2, 5, 6, 3, 4, 5, 14, 4, 3.

```
c-bar = 75 / 15 = 5,0
UCL   = 5 + 3 x 2,236 = 11,7
LCL   = 0
```

Hari ke-13 dengan 14 cacat adalah sinyal. Setelah sebabnya ditemukan, c-bar baru = 61 / 14 = 4,36 dan UCL = 10,6.

### Chart u

Kalau ukuran pemeriksaan berubah, pakai **u**, yaitu jumlah cacat dibagi jumlah unit, dengan batas u-bar plus minus 3 x akar(u-bar / n). Logikanya sama dengan chart p: batas menyempit saat n besar.

## 4.8 Aturan Sinyal

Titik di luar batas adalah aturan pertama. Pergeseran kecil bisa lolos dari aturan itu, sehingga dipakai aturan tambahan. Salah satu kumpulan yang terkenal berasal dari buku pegangan Western Electric tahun 1956. Zona dihitung dari garis tengah dalam satuan simpangan (s).

| Sinyal | Ketentuan |
|---|---|
| 1 | Satu titik di luar 3s |
| 2 | Dua dari tiga titik berurutan di luar 2s, pada sisi yang sama |
| 3 | Empat dari lima titik berurutan di luar 1s, pada sisi yang sama |
| 4 | Delapan titik berurutan di satu sisi garis tengah |
| Tambahan | Enam atau tujuh titik terus naik atau turun |

Ambang tren dan deret berbeda antar sumber. Pilih satu set aturan, tulis di chart, dan jangan mengganti setelah melihat hasil.

Makin banyak aturan dipakai, makin cepat mendeteksi perubahan, tetapi makin sering alarm palsu. Untuk usaha kecil yang baru mulai, pakai aturan 1 dan 4 dulu. Tambahkan yang lain setelah tim terbiasa.

### Pola yang layak dicermati

- **Lompatan**: tingkat baru tiba-tiba. Cari bahan, alat, atau orang yang berganti.
- **Tren**: naik pelan. Curigai keausan, penumpukan kotoran, atau suhu musiman.
- **Siklus**: tinggi setiap Senin pagi. Curigai pemanasan awal atau pergantian shift.
- **Terlalu rapi**: hampir semua titik menempel di garis tengah. Curigai data dibulatkan, dikarang, atau subgroup mencampur sumber berbeda.

Sinyal ke arah **baik** juga penting. Kalau cacat tiba-tiba turun, cari tahu apa yang berbeda, lalu pertahankan.

### Rencana reaksi

Chart tanpa rencana reaksi hanya hiasan. Tulis sebelum dibutuhkan.

| Kalau | Siapa | Tindakan segera | Catat |
|---|---|---|---|
| Titik di luar batas | Petugas batch | Tahan batch, periksa timbangan dan bahan | Waktu, kondisi |
| Delapan titik satu sisi | Penanggung jawab mutu | Bandingkan drum, cetakan, dan jadwal | Temuan |
| Cacat kritis | Siapa saja | Hentikan, panggil pemilik | Foto |

Pemilik keputusan untuk menghentikan produksi harus jelas. Di Toyota, pekerja dapat menarik tali andon untuk meminta bantuan saat melihat masalah. Prinsip yang bisa dipinjam: orang yang melihat harus merasa aman untuk bersuara.

### Ketika sinyal muncul: lima pertanyaan

Begitu ada sinyal, jangan langsung mengubah setelan. Tanyakan berurutan:

1. Apakah angkanya benar? Periksa salah tulis, salah hitung, dan timbangan.
2. Apakah cara ambil sampelnya sama seperti biasa?
3. Apa yang berbeda pada waktu itu: bahan, orang, alat, cetakan, suhu ruang, jadwal?
4. Apakah produk yang terdampak perlu ditahan, dan sejak kapan?
5. Apa bukti bahwa dugaan sebabnya benar?

Pertanyaan pertama sering menyelesaikan urusan dalam dua menit. Pertanyaan keempat melindungi pelanggan: kalau sampel terakhir yang baik diambil pukul 09.00 dan sinyal muncul pukul 11.00, produk di antara keduanya patut diperiksa.

## 4.9 Kapabilitas Proses

Control chart menjawab "apakah stabil". Kapabilitas menjawab "apakah cukup baik untuk spesifikasi". Urutannya penting: hitung kapabilitas hanya setelah proses stabil, karena tanpa stabilitas tidak ada satu perilaku proses yang bisa diperkirakan.

```
USL = batas spesifikasi atas, LSL = batas bawah
sigma (dalam subgroup) = R-bar / d2
Cp  = (USL - LSL) / (6 x sigma)
Cpu = (USL - rata-rata) / (3 x sigma)
Cpl = (rata-rata - LSL) / (3 x sigma)
Cpk = minimum(Cpu, Cpl)
```

**Cp** mengukur lebar spesifikasi dibanding sebaran, tanpa melihat posisi. **Cpk** memperhitungkan seberapa dekat rata-rata ke salah satu batas. Kalau Cpk jauh di bawah Cp, masalahnya pemusatan. Kalau keduanya rendah dan hampir sama, masalahnya sebaran.

### Contoh LP-80

Memakai data 19 subgroup stabil:

```
sigma = 1,247 / 2,326 = 0,536 gram
Cp    = (82 - 78) / (6 x 0,536) = 1,24
Cpk   = min(82 - 80,00; 80,00 - 78) / (3 x 0,536) = 1,24
```

Dengan asumsi sebaran mendekati normal, perkiraan batang di luar spesifikasi sekitar 0,019%, atau sekitar 2 dari 10.000. Perkiraan ujung sebaran seperti ini kasar, karena data 95 batang tidak cukup untuk membuktikan bentuk sebaran di ekornya.

### Pergeseran pusat

Kalau rata-rata bergeser ke 80,8 gram dan sigma tetap:

```
Cp  = 1,24 (tidak berubah)
Cpk = (82 - 80,8) / (3 x 0,536) = 0,75
```

Perkiraan batang di atas 82 gram menjadi sekitar 1,3%. Tanpa memperbesar sebaran sedikit pun, cacat naik puluhan kali. Karena itu pemusatan sering menjadi perbaikan termurah: cukup menyesuaikan takaran atau cara tuang.

### Membaca angka

| Cpk | Tafsiran kasar |
|---|---|
| di bawah 1,00 | Tidak mampu; sebagian hasil di luar spesifikasi |
| 1,00 sampai 1,33 | Pas-pasan; perlu pemantauan ketat |
| 1,33 ke atas | Sering dipakai sebagai target minimum di industri |

Ambang 1,33 adalah kebiasaan industri, bukan hukum alam. Sebagian industri dengan risiko tinggi meminta lebih. Untuk LP-80, 1,24 berarti proses cukup baik tetapi ruang geraknya tipis.

### Cp dan Cpk versus Pp dan Ppk

**Pp** dan **Ppk** memakai simpangan baku seluruh data (s keseluruhan), bukan R-bar / d2. Mereka mencakup pergeseran antar subgroup.

Dengan seluruh 100 batang, termasuk batch 14: rata-rata 80,05 dan s keseluruhan 0,631.

```
Pp  = 4 / (6 x 0,631) = 1,06
Ppk = min(82 - 80,05; 80,05 - 78) / (3 x 0,631) = 1,03
```

Cp dan Cpk menggambarkan **potensi** proses saat hanya ada sebab wajar. Pp dan Ppk menggambarkan **yang benar-benar terjadi** pada periode itu. Selisih keduanya (1,24 lawan 1,03) menunjukkan nilai dari menghilangkan sebab khusus. Saat membandingkan laporan dari pihak lain, tanyakan selalu sigma mana yang dipakai.

### Kapabilitas untuk waktu nyala

Sebagian spesifikasi hanya punya satu batas. Contoh: pelanggan dijanjikan lilin menyala minimal 4 jam (angka ilustrasi terpisah). Tidak ada batas atas, sehingga Cp tidak berarti dan yang dipakai hanya sisi bawah:

```
Cpl = (rata-rata - LSL) / (3 x sigma)
```

Dengan rata-rata 4,6 jam dan sigma 0,25 jam, Cpl = 0,6 / 0,75 = 0,80. Sebagian batang akan padam sebelum janji terpenuhi, meskipun rata-ratanya tampak nyaman. Uji nyala merusak produk dan memakan waktu, jadi datanya sedikit. Pakai I-MR, kumpulkan pelan-pelan, dan perlakukan angkanya sebagai perkiraan. Uji nyala harus selalu diawasi dan dilakukan di permukaan tahan api.

### Bahaya angka tunggal

- Cpk dari proses tidak stabil tidak bermakna.
- Data yang miring (misalnya waktu nyala dengan ekor panjang) membuat rumus berbasis normal menyesatkan.
- Sampel kecil memberi Cpk yang sangat tidak pasti. Dengan 25 batang, angkanya bisa meleset cukup jauh ke atas atau ke bawah.
- Spesifikasi yang dikarang akan menghasilkan Cpk yang dikarang juga.

## 4.10 Menjalankan SPC di Tim Kecil

**SPC** (statistical process control) adalah kegiatan memantau dan memperbaiki proses memakai alat di atas. Di pabrik 3 sampai 4 orang, mulai sangat kecil.

### Langkah memulai

1. Pilih **satu** ukuran yang penting dan mudah diukur, misalnya berat atau pewarna per batch.
2. Sepakati alat, waktu, dan cara ambil sampel.
3. Kumpulkan 20 sampai 25 titik tanpa mengubah apa pun dengan sengaja, sambil mencatat kejadian.
4. Hitung batas, periksa sinyal, temukan sebab khusus.
5. Bekukan batas dan pakai untuk memantau ke depan.
6. Hitung ulang batas hanya setelah perubahan proses yang disengaja.

Di spreadsheet, simpan data satu baris per batch dan hitung batas di sel terpisah dari titik baru, supaya batas tidak bergeser setiap kali data bertambah. Kesalahan yang sering terjadi adalah memakai AVERAGE pada seluruh kolom, sehingga batas ikut menyesuaikan diri dengan masalah.

```
B1 = batas atas (isi sebagai nilai, bukan rumus berjalan)
B2 = batas bawah
D2 = IF(OR(C2>$B$1; C2<$B$2); "PERIKSA"; "")
```

Pemisah argumen tergantung pengaturan bahasa spreadsheet.

### Chart kertas di lantai produksi

Cetak kertas grafik dengan garis batas yang sudah digambar. Petugas menimbang lima batang, menghitung rata-rata dengan kalkulator, dan menaruh titik. Lima menit per batch. Titik yang keluar batas langsung terlihat oleh orang yang bisa bertindak, bukan di akhir bulan oleh pemilik.

### Membawa ayah ikut

Orang berpengalaman sering merasakan perubahan proses jauh sebelum data menunjukkannya. Minta Pak Hasan menandai batch yang menurutnya "terasa beda" sebelum titik dihitung. Setelah sebulan, bandingkan. Di mana firasatnya cocok, catat apa yang ia rasakan, karena itu ukuran yang layak ditambahkan. Di mana tidak cocok, bicarakan tanpa menang-menangan.

### Indikator apakah SPC berguna

Setelah dua atau tiga bulan, tanyakan hal berikut. Apakah sinyal ditindaklanjuti dalam hari yang sama? Apakah minimal satu sebab khusus sudah ditemukan dan dicegah? Apakah perubahan setelan yang tidak perlu berkurang? Apakah petugas bisa menjelaskan arti titik di luar batas? Kalau semua jawabannya tidak, chart itu pajangan. Sederhanakan, atau hentikan chart yang tidak pernah memicu keputusan dan pindahkan perhatian ke ukuran lain.

Jangan juga memelihara terlalu banyak chart. Satu chart yang dibaca setiap hari lebih berguna daripada enam yang hanya diisi. Tambahkan yang baru hanya ketika yang pertama sudah menjadi kebiasaan dan ada pertanyaan baru yang perlu dijawab.

## 4.11 Contoh di Luar Pabrik Lilin

**Studio Kanvas** (fiktif) memantau waktu dari permintaan revisi sampai revisi terkirim, satu nilai per pekerjaan, dengan chart I-MR. Data semacam ini sering miring, dengan sebagian kecil pekerjaan sangat lama, sehingga batas normal kurang pas. Tim bisa memakai transformasi atau cukup run chart dan median. Titik ekstrem diperiksa satu per satu.

**Katering** (fiktif) memantau jumlah keluhan per 100 pesanan dengan chart c atau u, tergantung apakah jumlah pesanannya tetap.

Contoh perusahaan yang sering disebut: Motorola mempopulerkan Six Sigma pada 1980-an, yang memakai gagasan sigma dan variasi sebagai bahasa bersama untuk perbaikan. Kerangka proyeknya, DMAIC, kamu temui di bab 6.

## 4.12 Menyusun Chart di Spreadsheet Langkah demi Langkah

Berikut susunan yang rapi untuk chart X-bar dan R. Gunakan satu tab untuk data dan satu tab untuk batas.

1. Di tab data, buat kolom: nomor batch, tanggal, jam, petugas, lima kolom berat, rata-rata, R, dan catatan kejadian.
2. Rata-rata dihitung dengan AVERAGE atas lima berat, dan R dengan MAX dikurangi MIN.
3. Di tab batas, isi periode acuan (misalnya batch 1 sampai 20), lalu hitung X-double-bar, R-bar, UCL, dan LCL.
4. Setelah batas disepakati, salin sebagai nilai tetap, beri tanggal, dan tulis alasan setiap kali diganti.
5. Buat grafik garis dengan empat seri: rata-rata batch, garis tengah, UCL, dan LCL. Ulangi untuk R.
6. Tambahkan kolom status yang menandai titik di luar batas.

```
J2 = AVERAGE(E2:I2)              rata-rata batch
K2 = MAX(E2:I2) - MIN(E2:I2)     rentang
M2 = IF(OR(J2>batas!$B$1; J2<batas!$B$2); "PERIKSA"; "")
```

Sebelum mengandalkannya, hitung tangan satu baris dan bandingkan. Periksa juga sel kosong: baris yang baru diisi tiga berat akan menghasilkan rata-rata dari tiga angka tanpa peringatan. Tambahkan pengecekan jumlah isian dengan COUNT, dan tandai baris yang jumlahnya bukan lima.

Simpan versi berkas per bulan atau catat riwayat perubahan batas. Ketika enam bulan kemudian kamu ingin menunjukkan bahwa sebaran berat mengecil, riwayat itu adalah buktinya: batas lama, tanggal perubahan proses, dan batas baru.

## 4.13 Contoh Terpandu: Satu Minggu Membaca Chart

Cerita ini fiktif, angkanya ilustrasi terpisah.

Setelah menetapkan batas 79,28 sampai 80,72 untuk rata-rata berat, Dina menempel chart di meja. Senin sampai Rabu titik berada di sekitar 80. Kamis titiknya 79,9, tetapi dua batang dalam subgroup beratnya 78,9 dan 80,9, rentang 2,0, masih di bawah 2,64. Sari ingin menambah takaran karena ada batang "ringan". Dina menunjuk chart: rata-rata normal, rentang normal. Tidak ada tindakan, hanya catatan.

Jumat titiknya 80,9, di atas UCL. Sesuai rencana reaksi, batch ditahan, timbangan diperiksa dengan benda acuan (baik), lalu drum parafin diperiksa. Drum baru dipakai pagi itu. Dina mencatat nomor lot dan menimbang lima batang tambahan. Hasilnya tetap tinggi.

Di sini berhenti dulu. Data menunjukkan ada perubahan yang bertepatan dengan drum baru, bukan bahwa drum itu penyebabnya. Mengujinya adalah pekerjaan bab 5.

## Pertanyaan yang Sering Muncul

**Data saya belum sampai 20 titik. Boleh menghitung batas?** Boleh, sebagai batas sementara. Tulis "sementara" di chart dan hitung ulang setelah data cukup. Jangan memakai batas sementara untuk menilai orang.

**Apakah data harus berdistribusi normal?** Chart X-bar cukup tahan terhadap data yang agak tidak normal karena yang diplot adalah rata-rata. Perkiraan persentase di luar spesifikasi jauh lebih peka terhadap bentuk sebaran, terutama di ekornya. Lihat histogram sebelum mempercayai angka ppm (parts per million, bagian per sejuta).

**Bagaimana kalau produksinya tidak setiap hari?** Urutkan titik menurut batch, bukan tanggal. Catat jeda panjang di chart, karena proses sering berperilaku lain setelah lama berhenti.

**Produk saya banyak warna dan ukuran. Perlu chart untuk tiap varian?** Mulai dari varian yang paling banyak diproduksi. Jangan mencampur ukuran berbeda dalam satu chart berat. Untuk varian kecil, selisih dari target bisa dipakai sebagai data, dengan syarat sebarannya mirip.

**Apakah sinyal selalu berarti ada masalah?** Tidak. Alarm palsu memang ada, terutama kalau banyak aturan dipakai. Kalau penelusuran tidak menemukan apa pun, catat "sebab tidak ditemukan" dan biarkan titiknya.

## 4.14 Batas Kegunaan SPC

Control chart punya batas, dan mengetahuinya mencegah kecewa.

Pertama, chart memberi tahu **kapan**, bukan **mengapa**. Sinyal hanya mempersempit waktu pencarian. Sebabnya tetap harus ditemukan lewat catatan kejadian, pengamatan, dan uji.

Kedua, chart tidak memperbaiki proses yang stabil tetapi buruk. Kalau p-bar 5% dan stabil, menunggu titik keluar batas tidak akan menurunkannya. Perbaikan datang dari perubahan yang disengaja, lalu chart dipakai untuk memastikan perubahan itu benar menggeser hasil. Setelah perubahan yang berhasil, hitung batas baru dan tandai tanggalnya. Grafik dengan garis batas yang turun bertahap adalah catatan kemajuan yang mudah dipahami siapa pun di pabrik.

Ketiga, chart tidak menggantikan pencegahan. Kalau suatu kesalahan bisa dibuat mustahil, misalnya sumbu yang hanya bisa dipasang di tengah dengan alat bantu, itu lebih baik daripada memantaunya. Cara itu dibahas di bab 9.

Keempat, chart hanya melihat ukuran yang kamu pilih. Berat bisa terkendali sempurna sementara warna bergeser. Padankan chart dengan check sheet dari bab 3, supaya jenis masalah yang tidak diukur tetap terlihat.

Kelima, chart tidak boleh menjadi alat hukuman. Begitu angka dipakai untuk menyalahkan, data akan dirapikan sebelum dicatat, dan chart yang tampak terkendali menjadi cermin yang berbohong. Tanggung jawab pemimpin adalah menjaga agar berita buruk tetap aman untuk disampaikan.

## Studi Kasus

### Kasus 1: Bonus untuk hari terbaik (fiktif)

Pemilik memberi bonus kepada petugas pada hari dengan cacat terendah dan menegur petugas pada hari terburuk. Data menunjukkan proses stabil dengan p-bar 5% dan semua hari di dalam batas. Artinya perbedaan antar hari sebagian besar kebetulan. Bonus dan teguran menghargai dan menghukum undian. Akibat yang wajar: orang belajar menyembunyikan cacat. Alternatifnya: beri penghargaan untuk pelaporan dan usulan perbaikan, dan ubah proses untuk menurunkan p-bar.

### Kasus 2: Rata-rata yang sempurna (fiktif, ilustrasi)

Laporan bulanan: rata-rata berat 80,0 gram. Ternyata separuh bulan rata-ratanya 79 gram dan separuh lagi 81. Chart harian akan menampilkan dua tingkat yang jelas. Rata-rata bulanan menghapus sinyal. Pelajaran: simpan urutan waktu.

## Kesalahan Umum

- Menggambar batas spesifikasi sebagai batas kendali.
- Menghitung ulang batas setiap kali ada titik baru.
- Membuang titik luar batas tanpa menemukan sebabnya.
- Menyesuaikan setelan setiap kali angka naik turun.
- Memakai chart pada data yang dicatat tidak urut waktu.
- Subgroup mencampur sumber yang berbeda.
- Menghitung Cpk sebelum proses stabil.
- Memilih chart p padahal datanya bisa diukur.
- Memasang chart tanpa rencana reaksi.
- Menghukum orang berdasarkan variasi wajar.

## Rangkuman

- Semua proses bervariasi. Sebab wajar butuh perubahan sistem, sebab khusus butuh penelusuran kejadian.
- Run chart memperlihatkan pola, control chart menambahkan batas berbasis data.
- Batas kendali tidak sama dengan batas spesifikasi.
- I-MR untuk satu nilai, X-bar dan R untuk sampel kecil, p untuk proporsi, c dan u untuk jumlah cacat.
- Baca rentang sebelum rata-rata.
- Aturan sinyal ditetapkan di awal dan disertai rencana reaksi.
- Cp melihat lebar, Cpk melihat posisi, Pp dan Ppk melihat kinerja aktual.

## Glosarium

| Istilah | Arti |
|---|---|
| Common cause | Variasi dari banyak sebab kecil yang selalu ada |
| Special cause | Variasi dari kejadian tertentu |
| Tampering | Mengubah proses stabil akibat naik turun acak |
| Run chart | Grafik urut waktu dengan median |
| Control chart | Grafik urut waktu dengan batas kendali |
| UCL, LCL | Batas kendali atas dan bawah |
| USL, LSL | Batas spesifikasi atas dan bawah |
| Subgroup rasional | Sampel dari kondisi yang semirip mungkin |
| Moving range | Selisih mutlak dua nilai berurutan |
| Cp, Cpk | Potensi kapabilitas proses |
| Pp, Ppk | Kinerja aktual proses |
| SPC | Pengendalian proses statistik |

## Soal Latihan

### A. Konsep

1. Apa perbedaan tindakan untuk sebab wajar dan sebab khusus?
2. Mengapa menyesuaikan takaran setelah setiap batang yang sedikit berat bisa memperburuk hasil?
3. Mengapa batas spesifikasi tidak ditaruh pada chart X-bar?
4. Apa arti Cp 1,5 dengan Cpk 0,8?
5. Mengapa proses yang terkendali belum tentu memuaskan?

### B. Hitungan dan Penerapan

**B1.** Berat campuran (kg) 10 batch, ilustrasi terpisah: 17,58; 17,61; 17,55; 17,60; 17,57; 17,62; 17,59; 17,56; 17,60; 17,62. Hitung batas I-MR dan tentukan apakah ada titik di luar batas.

**B2.** Delapan subgroup berisi 5 batang (ilustrasi terpisah), rata-rata: 80,1; 79,8; 80,3; 80,0; 79,9; 80,2; 81,1; 80,0. R: 1,2; 1,0; 1,4; 1,1; 1,3; 1,5; 1,2; 1,1. Hitung batas X-bar dan R. Adakah sinyal? Kalau sebabnya ditemukan, hitung ulang.

**B3.** Selama 20 hari, 150 batang diperiksa per hari, total 135 batang cacat. Pada hari ke-9 ada 18 cacat. Hitung p-bar, batas, dan status hari itu.

**B4.** Rata-rata proses 80,6 gram, sigma 0,5 gram, spesifikasi 78 sampai 82. Hitung Cp dan Cpk. Apa perbaikan pertama yang kamu usulkan, dan apa Cpk kalau pusatnya 80,0?

**B5.** Kamu mencatat lama pelelehan satu panci per batch. Chart mana yang dipakai? Bagaimana bila kamu juga mencatat jumlah gores per 100 batang?

### C. Kasus

**C1.** Delapan hari berturut-turut cacat berada di bawah garis tengah, tanpa ada perubahan yang diketahui. Apa yang kamu lakukan?

**C2.** Ayahmu menolak chart: "Saya lihat saja sudah tahu." Rancang uji dua minggu yang menghormati pengalamannya dan bisa membuktikan manfaat atau ketidakbergunaan chart.

## Tugas Lapangan: Chart Pertama

1. Pilih satu ukuran (berat, pewarna, atau suhu) dan tulis mengapa ukuran itu.
2. Periksa alat ukur dan tulis cara ambil sampel.
3. Kumpulkan minimal 20 titik berurutan dengan catatan kejadian. Jangan mengubah setelan hanya karena naik turun.
4. Buat chart yang sesuai, hitung batas, tandai sinyal, dan telusuri sebabnya.
5. Kalau proses tampak stabil dan spesifikasinya jelas, hitung Cpk dan Ppk, lalu jelaskan asumsinya.
6. Tulis rencana reaksi satu tabel dan satu halaman refleksi: apa yang kamu pelajari tentang prosesmu.

Ikuti aturan keselamatan saat mengukur suhu parafin panas: pelindung tangan dan mata, jangan meninggalkan panci, dan ikuti batas suhu dari pemasok. Kirim data, grafik, dan refleksimu kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Donald J. Wheeler, *Understanding Variation: The Key to Managing Chaos*. Pengantar singkat dan sangat mudah dibaca.
- Douglas C. Montgomery, *Introduction to Statistical Quality Control*. Rujukan teknis untuk chart dan kapabilitas.
- W. Edwards Deming, *Out of the Crisis*. Tentang variasi dan tanggung jawab manajemen.

Di bab berikutnya kamu menelusuri akar masalah: dari sinyal di chart dan dugaan di Pareto, menuju penyebab yang dibuktikan dengan data.
