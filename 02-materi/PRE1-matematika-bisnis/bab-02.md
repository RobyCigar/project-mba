# Bab 2. Aljabar dan Fungsi untuk Bisnis

> PRE1 Matematika Bisnis. Lanjutan bab 1. Kamu perlu nyaman dengan persentase, markup, dan margin. Semua angka contoh adalah angka ilustrasi terpisah, bukan data usahamu dan bukan harga pasar.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menerjemahkan kalimat bisnis menjadi variabel dan persamaan.
2. Menyelesaikan persamaan dan pertidaksamaan linear, serta sistem dua persamaan.
3. Menulis fungsi biaya, pendapatan, dan laba, lalu menjelaskan arti tiap angkanya.
4. Menghitung titik impas dalam unit dan rupiah, serta volume untuk target laba.
5. Membandingkan dua pilihan (misalnya dua cara produksi) dengan mencari titik di mana keduanya sama.
6. Membaca grafik garis biaya dan pendapatan, serta mengenali batas berlakunya model.

## Cara Belajar Bab Ini

Siapkan satu sampai dua minggu. Gambar grafik dengan tangan minimal sekali, walaupun spreadsheet bisa membuatnya otomatis. Saat menggambar, kamu merasakan arti kemiringan dan titik potong.

Kalau kamu lulusan sistem informasi, anggap fungsi seperti fungsi di program: menerima masukan, mengeluarkan satu keluaran. Bedanya, di sini kamu juga sering bekerja mundur, yaitu mencari masukan yang menghasilkan keluaran tertentu.

## 2.1 Dari Kalimat ke Persamaan

**Variabel** adalah lambang untuk angka yang bisa berubah atau belum diketahui, misalnya Q untuk jumlah lusin atau P untuk harga. **Konstanta** adalah angka yang dianggap tetap dalam persoalan itu.

**Ekspresi** adalah gabungan angka dan variabel, seperti 20.000 x Q + 6.000.000. **Persamaan** menyatakan dua ekspresi sama. Menyelesaikan persamaan berarti mencari nilai variabel yang membuatnya benar.

### Cara menerjemahkan

Langkahnya:

1. Tentukan apa yang dicari, beri lambang, dan tulis satuannya.
2. Tulis hubungan yang diketahui dalam kalimat.
3. Ganti kalimat itu dengan lambang.
4. Selesaikan.
5. Masukkan kembali hasilnya untuk memeriksa, lalu tanyakan apakah masuk akal.

Contoh. "Setelah dipotong komisi 10% dari harga jual dan dikurangi biaya Rp 24.000, saya ingin tersisa 30% dari harga jual. Berapa harganya?"

Yang dicari: P, harga jual per lusin dalam rupiah. Hubungannya: harga dikurangi biaya dikurangi komisi sama dengan sisa yang diinginkan.

```
P - 24.000 - 0,10P = 0,30P
P - 0,10P - 0,30P  = 24.000
0,60P              = 24.000
P                  = 40.000
```

Periksa: komisi 4.000, biaya 24.000, sisa 12.000, dan 12.000 adalah 30% dari 40.000. Cocok. Dengan aljabar kamu tidak perlu mencoba-coba harga satu per satu.

### Aturan memindahkan

Persamaan seperti timbangan. Apa pun yang dilakukan pada satu sisi harus dilakukan juga pada sisi lain: menambah, mengurangi, mengalikan, atau membagi dengan angka yang sama (selain nol). "Pindah ruas lalu ganti tanda" hanyalah ringkasan dari aturan ini.

Dua hal yang sering meleset:

- Perkalian berlaku ke seluruh isi kurung: 5 x (Q + 100) = 5Q + 500.
- Suku sejenis boleh digabung: P - 0,1P = 0,9P, tetapi P - 24.000 tidak bisa digabung.

### Menyelesaikan untuk huruf lain

Rumus yang sama bisa diubah bentuknya sesuai pertanyaan. Dari rumus laba per unit dan margin di bab 1:

```
m = (P - C) / P
mP = P - C
C = P - mP = P(1 - m)
P = C / (1 - m)
```

Satu hubungan, tiga pertanyaan: berapa marginnya, berapa biaya maksimum yang diperbolehkan kalau harga sudah ditentukan pasar, dan berapa harga yang dibutuhkan. Pertanyaan kedua penting. Kalau pelanggan hanya mau membayar Rp 30.000 dan kamu ingin margin 25%, biaya per lusin paling banyak 30.000 x 0,75 = Rp 22.500.

### Contoh terpandu: berapa anggaran bahan yang tersedia

Kamu menerima pesanan dengan nilai total tetap Rp 12.000.000 untuk 300 lusin (angka ilustrasi). Upah dan kemasan Rp 9.000 per lusin. Kamu ingin margin kotor 25%. Berapa biaya bahan maksimum per lusin?

Langkah 1, beri nama: b adalah biaya bahan per lusin.

Langkah 2, tulis hubungan: pendapatan dikurangi biaya sama dengan 25% pendapatan.

```
12.000.000 - 300(b + 9.000) = 0,25 x 12.000.000
12.000.000 - 300b - 2.700.000 = 3.000.000
9.300.000 - 3.000.000 = 300b
b = 21.000
```

Langkah 3, periksa: biaya per lusin 30.000, total 9.000.000, sisa 3.000.000, yaitu 25% dari 12.000.000. Cocok.

Langkah 4, tanya apakah masuk akal: kalau resep yang biasa dipakai menghabiskan lebih dari Rp 21.000 bahan per lusin, pesanan ini tidak memenuhi target. Pilihanmu: menawar harga, memperkecil ukuran lilin, atau menerima margin lebih rendah dengan sadar.

### Persamaan yang punya syarat

Tidak semua persamaan punya jawaban yang berguna. 0,6P = 24.000 punya satu jawaban. Tetapi kalau potongan perantara 40% dan target sisa 65% dari harga, persamaannya menjadi P - 0,4P - 0,65P = 24.000, atau -0,05P = 24.000, sehingga P negatif. Artinya target itu **mustahil**: potongan dan sisa yang diminta sudah melebihi 100% harga sebelum biaya dihitung. Aljabar tidak rusak. Ia sedang memberi tahu bahwa permintaannya tidak konsisten.

## 2.2 Fungsi

**Fungsi** (function) adalah aturan yang memasangkan setiap masukan dengan tepat satu keluaran. Ditulis y = f(x), dibaca "y adalah fungsi dari x". Variabel x disebut **variabel bebas** (independent), y disebut **variabel terikat** (dependent).

Contoh: ongkos kirim Rp 20.000 ditambah Rp 3.000 per kilogram (angka ilustrasi).

```
f(x) = 20.000 + 3.000x
```

f(10) = 50.000. Artinya untuk kiriman 10 kg ongkosnya Rp 50.000.

### Fungsi linear

Bentuk umumnya:

```
y = a + bx
```

- a adalah **titik potong** (intercept): nilai y saat x = 0.
- b adalah **kemiringan** (slope): perubahan y setiap x naik satu satuan.

Kemiringan bisa dihitung dari dua titik:

```
b = (y2 - y1) / (x2 - x1)
```

Kalau biaya total Rp 16.000.000 saat produksi 500 lusin dan Rp 26.000.000 saat 1.000 lusin:

```
b = (26.000.000 - 16.000.000) / (1.000 - 500) = 20.000 per lusin
a = 16.000.000 - 20.000 x 500 = 6.000.000
```

Jadi C(Q) = 6.000.000 + 20.000Q. Dari dua pengamatan kamu memperkirakan biaya tetap dan biaya per unit. Ini cara kasar. Kalau datanya banyak dan tidak persis segaris, gunakan regresi yang dibahas di C05 Statistik & Analitik Bisnis.

### Satuan adalah bagian dari arti

Dalam C(Q) = 6.000.000 + 20.000Q, angka 6.000.000 bersatuan rupiah per bulan, angka 20.000 bersatuan rupiah per lusin, dan Q bersatuan lusin per bulan. Kalau kamu mencampur batang dengan lusin atau bulan dengan tahun, hasilnya salah walaupun hitungannya rapi.

### Tidak semua hubungan linear

Linear berarti kemiringannya sama di mana pun. Banyak hal tidak begitu: harga bahan bisa lebih murah untuk pembelian besar, upah bisa melonjak saat lembur, dan permintaan bisa turun tajam setelah harga melewati batas tertentu. Fungsi linear adalah penyederhanaan yang berguna dalam rentang tertentu, bukan hukum alam.

### Membaca fungsi linear sebagai cerita

Ambil tiga fungsi ongkos kirim yang berbeda (angka ilustrasi), dengan x berat dalam kilogram:

| Penawaran | Fungsi | Ongkos 5 kg | Ongkos 30 kg |
|---|---|---|---|
| Kurir A | 20.000 + 3.000x | 35.000 | 110.000 |
| Kurir B | 5.000x | 25.000 | 150.000 |
| Kurir C | 90.000 | 90.000 | 90.000 |

Kurir A punya biaya awal dan tarif per kilogram. Kurir B tanpa biaya awal tetapi tarifnya lebih tinggi. Kurir C tarif borongan, dengan kemiringan nol. Tidak ada yang "paling murah" secara umum. A dan B sama saat 20.000 + 3.000x = 5.000x, yaitu x = 10 kg. A dan C sama saat x = sekitar 23,3 kg. Jadi B untuk kiriman ringan, A untuk sedang, C untuk berat. Pola berpikir ini sama dengan titik indiferen di subbab 2.7.

Kalau tarif kurir membulatkan berat ke atas per kilogram, atau menghitung berat volume, fungsinya bukan lagi garis mulus. Baca ketentuannya sebelum memodelkan, dan cek tarif yang terbaru.

### Fungsi invers: bekerja mundur

Fungsi menjawab "kalau masukannya sekian, hasilnya berapa?". **Fungsi invers** (inverse) membalik pertanyaannya. Dari y = 20.000 + 3.000x, selesaikan untuk x:

```
x = (y - 20.000) / 3.000
```

Dengan anggaran kirim Rp 80.000, berat maksimum adalah 20 kg. Fungsi titik impas dan target laba di subbab berikutnya sebenarnya adalah fungsi invers dari fungsi laba: kamu menetapkan laba, lalu mencari volumenya.

### Fungsi dari fungsi

Fungsi bisa dirangkai. Kebutuhan bahan bergantung pada jumlah batang, dan biaya bahan bergantung pada kebutuhan bahan. Dengan berat batang 50 g, rendemen 96%, dan harga campuran Rp 31.500 per kg (ilustrasi terpisah):

```
Bahan (kg)  = n x 0,05 / 0,96
Biaya (Rp)  = Bahan x 31.500
```

Untuk n = 960 batang, bahan 50 kg dan biaya Rp 1.575.000. Menuliskan tiap tahap sebagai fungsi sendiri, seperti modul dalam program, membuat kamu mudah mengganti satu bagian tanpa merusak yang lain. Kalau harga campuran berubah, hanya baris kedua yang disentuh.

## 2.3 Fungsi Biaya

**Biaya tetap** (fixed cost) tidak berubah ketika volume berubah dalam rentang dan periode tertentu, misalnya sewa bulanan. **Biaya variabel** (variable cost) berubah sebanding dengan volume, misalnya bahan dan kemasan. Klasifikasi biaya yang lebih teliti, termasuk biaya yang campuran, dibahas di C02 bab 1.

```
Biaya total:     C(Q) = F + vQ
Biaya rata-rata: AC(Q) = C(Q) / Q = F/Q + v
```

dengan F biaya tetap per periode, v biaya variabel per unit, dan Q volume.

### Contoh lilin

Ilustrasi terpisah untuk satu lini lilin, per bulan:

| Komponen biaya tetap | Rupiah per bulan |
|---|---|
| Sewa | 1.000.000 |
| Gaji administrasi dan penjualan | 4.000.000 |
| Penyusutan peralatan | 1.000.000 |
| **Total F** | **6.000.000** |

Biaya variabel per lusin, v = Rp 20.000 (bahan, kemasan, dan upah borongan per lusin). Maka:

```
C(Q) = 6.000.000 + 20.000Q
```

| Lusin per bulan | Biaya total | Biaya rata-rata per lusin |
|---|---|---|
| 300 | 12.000.000 | 40.000 |
| 500 | 16.000.000 | 32.000 |
| 1.000 | 26.000.000 | 26.000 |
| 1.500 | 36.000.000 | 24.000 |
| 2.000 | 46.000.000 | 23.000 |

Perhatikan bahwa biaya rata-rata turun saat volume naik, karena biaya tetap dibagi ke lebih banyak lusin. Biaya per lusin Rp 24.000 yang dipakai di bab 1 ternyata hanya berlaku pada 1.500 lusin. **"Biaya per unit" tanpa menyebut volume adalah angka setengah jadi.**

### Biaya bertingkat

Sering kali biaya tetap hanya tetap sampai batas kapasitas. Kalau lebih dari 2.000 lusin butuh satu karyawan tetap tambahan Rp 3.000.000 per bulan, fungsinya berubah:

```
C(Q) = 6.000.000 + 20.000Q      untuk Q sampai 2.000
C(Q) = 9.000.000 + 20.000Q      untuk Q di atas 2.000
```

Ini disebut **fungsi bertahap** (piecewise function). Grafiknya melompat di 2.000. Saat menghitung apa pun, periksa dulu volume hasilnya jatuh di rentang mana.

## 2.4 Fungsi Pendapatan dan Laba

Kalau semua unit dijual dengan harga sama:

```
Pendapatan:  R(Q) = PQ
Laba:        L(Q) = R(Q) - C(Q) = PQ - F - vQ = (P - v)Q - F
```

Selisih P - v disebut **margin kontribusi per unit** (contribution margin): sumbangan tiap unit untuk menutup biaya tetap, dan sesudahnya menjadi laba. Persentasenya terhadap harga, (P - v) / P, disebut **rasio margin kontribusi**.

Dengan P = 32.000 dan v = 20.000:

```
Margin kontribusi = 12.000 per lusin
Rasio             = 12.000 / 32.000 = 37,5%
L(Q)              = 12.000Q - 6.000.000
```

Fungsi laba ini linear. Titik potongnya -6.000.000 (kalau tidak menjual apa pun, rugi sebesar biaya tetap), dan kemiringannya 12.000.

Bedakan margin kontribusi dengan margin kotor di bab 1. Margin kontribusi hanya mengurangkan biaya variabel. Margin kotor mengurangkan harga pokok, yang bisa memuat sebagian biaya tetap produksi. Jangan mencampur keduanya dalam satu hitungan.

## 2.5 Titik Impas

**Titik impas** (break-even point) adalah volume saat laba nol: pendapatan sama dengan biaya total.

```
PQ = F + vQ
(P - v)Q = F
Q impas = F / (P - v)
```

Dengan angka lilin:

```
Q impas = 6.000.000 / 12.000 = 500 lusin per bulan
```

Di bawah 500 lusin usaha rugi, di atasnya untung. Setiap lusin di atas 500 menambah laba Rp 12.000.

### Titik impas dalam rupiah

```
Pendapatan impas = F / rasio margin kontribusi
                 = 6.000.000 / 0,375 = 16.000.000
```

Cocok dengan 500 x 32.000. Bentuk rupiah berguna kalau produk banyak dan satuannya berbeda, asalkan rasio kontribusi rata-ratanya diketahui.

### Grafiknya

Sumbu mendatar adalah volume, sumbu tegak adalah rupiah.

```
Rupiah
  |                                   / pendapatan
  |                               /
  |                          /   .  . biaya total
  |                     X .
  |               . /
  |   biaya . .  /
  |   total .  /
  |  F ------/---------------- biaya tetap
  |      /
  |  /
  +----------------------------------- volume
                   500 lusin
```

Garis pendapatan mulai dari nol dengan kemiringan P. Garis biaya total mulai dari F dengan kemiringan v. Karena P lebih besar dari v, garis pendapatan lebih curam dan akhirnya memotong garis biaya. Titik potong itu titik impas. Kalau P lebih kecil atau sama dengan v, kedua garis tidak pernah bertemu di volume positif, dan menambah penjualan tidak akan menyelamatkan.

### Target laba

Untuk laba sebesar T, perlakukan T seperti tambahan biaya tetap:

```
Q target = (F + T) / (P - v)
```

Ingin laba Rp 9.000.000: (6.000.000 + 9.000.000) / 12.000 = 1.250 lusin.

### Margin pengaman

**Margin pengaman** (margin of safety) menunjukkan seberapa jauh penjualan boleh turun sebelum rugi.

```
Margin pengaman = (Penjualan sekarang - Penjualan impas) / Penjualan sekarang
```

Kalau sekarang menjual 1.500 lusin: (1.500 - 500) / 1.500 = 66,7%.

### Membulatkan

Kalau hasilnya 416,7 lusin, titik impas praktisnya 417 lusin, **dibulatkan ke atas**. Menjual 416 lusin masih rugi sedikit.

Titik impas untuk usaha dengan banyak produk memakai bauran penjualan. Itu bagian dari analisis cost-volume-profit di C02 bab 2, yang akan memperdalam semua yang ada di subbab ini.

### Contoh terpandu: dari catatan bulanan ke titik impas

Misalkan catatanmu hanya berisi dua bulan (ilustrasi terpisah):

| Bulan | Lusin terjual | Pendapatan | Total biaya |
|---|---|---|---|
| Juni | 800 | 25.600.000 | 22.000.000 |
| Juli | 1.100 | 35.200.000 | 28.000.000 |

Harga per lusin: 25.600.000 / 800 = 32.000. Biaya variabel dari kemiringan: (28.000.000 - 22.000.000) / (1.100 - 800) = 20.000. Biaya tetap: 22.000.000 - 800 x 20.000 = 6.000.000. Titik impas: 6.000.000 / 12.000 = 500 lusin.

Sebelum percaya, tanyakan: apakah ada harga bahan yang berubah antara Juni dan Juli? Apakah ada pengeluaran sekali jalan, misalnya servis alat, yang masuk ke salah satu bulan? Apakah yang diproduksi sama dengan yang terjual? Satu pengeluaran tidak biasa bisa menggeser garis dan membuat biaya tetap tampak negatif. Kalau hasilnya aneh, periksa datanya sebelum menyalahkan rumus. Kumpulkan beberapa bulan, lalu pakai regresi di C05.

### Biaya bertingkat dan titik impas

Dengan fungsi bertahap dari subbab 2.3, target laba Rp 20.000.000 dihitung begini. Coba rentang pertama: (6.000.000 + 20.000.000) / 12.000 = 2.167 lusin. Hasil itu di atas 2.000, sehingga tidak berlaku untuk rentang pertama. Coba rentang kedua: (9.000.000 + 20.000.000) / 12.000 = 2.417 lusin. Ini di atas 2.000, jadi sah. Dengan kata lain, melewati 2.000 lusin menuntut 250 lusin tambahan hanya untuk membayar karyawan baru. Pada 2.000 lusin laba Rp 18.000.000, sedangkan pada 2.001 lusin laba turun menjadi sekitar Rp 15.012.000. Pesanan kecil di atas batas kapasitas bisa mengurangi laba.

## 2.6 Apa yang Terjadi Kalau Angkanya Berubah

Kekuatan model bukan pada satu jawaban, melainkan pada kemampuan mengubah asumsi dan melihat akibatnya.

| Skenario | P | v | F | Kontribusi per lusin | Titik impas (lusin) | Laba pada 1.500 lusin |
|---|---|---|---|---|---|---|
| Dasar | 32.000 | 20.000 | 6.000.000 | 12.000 | 500 | 12.000.000 |
| Harga turun ke 30.000 | 30.000 | 20.000 | 6.000.000 | 10.000 | 600 | 9.000.000 |
| Biaya variabel naik 10% | 32.000 | 22.000 | 6.000.000 | 10.000 | 600 | 9.000.000 |
| Biaya tetap naik 1.500.000 | 32.000 | 20.000 | 7.500.000 | 12.000 | 625 | 10.500.000 |
| Harga naik ke 34.000 | 34.000 | 20.000 | 6.000.000 | 14.000 | 429 | 15.000.000 |

Harga turun sekitar 6% membuat laba turun 25%, pada volume yang sama. Ini pesan yang sama dengan diskon di bab 1, sekarang dalam bentuk fungsi.

Kolom "laba pada 1.500 lusin" mengasumsikan volume tidak berubah walaupun harga berubah. Asumsi itu sering tidak benar. Subbab 2.9 memasukkan hubungan harga dan permintaan.

Di spreadsheet, letakkan P, v, dan F di sel input terpisah dan hitung sisanya dengan rumus. Jangan mengetik angka langsung di dalam rumus. Analisis sensitivitas yang lebih rapi dibahas di PRE3.

## 2.7 Membandingkan Dua Pilihan

Banyak keputusan berbentuk "cara A atau cara B". Tulis biaya masing-masing sebagai fungsi, lalu cari volume saat keduanya sama. Titik itu sering disebut **titik indiferen** (indifference point).

Contoh (ilustrasi terpisah). Cara tuang manual dengan peralatan sederhana: biaya tetap Rp 1.000.000 per bulan, biaya variabel Rp 20.000 per lusin. Cara dengan cetakan otomatis: biaya tetap Rp 4.000.000 per bulan (cicilan atau penyusutan dan perawatan), biaya variabel Rp 17.000 per lusin.

```
1.000.000 + 20.000Q = 4.000.000 + 17.000Q
3.000Q = 3.000.000
Q = 1.000 lusin
```

Di bawah 1.000 lusin, cara manual lebih murah. Di atas 1.000 lusin, cetakan otomatis lebih murah. Periksa dengan satu titik di masing-masing sisi:

| Volume | Manual | Otomatis | Lebih murah |
|---|---|---|---|
| 600 | 13.000.000 | 14.200.000 | Manual |
| 1.000 | 21.000.000 | 21.000.000 | Sama |
| 1.600 | 33.000.000 | 31.200.000 | Otomatis |

Angka 1.000 bukan keputusannya. Itu **pertanyaan berikutnya**: seberapa yakin kamu volume akan tetap di atas 1.000 lusin? Berapa lama? Apa yang terjadi kalau mesin rusak? Analisis investasi yang memperhitungkan waktu dibahas di bab 3 dan lebih dalam di C03.

Cara yang sama berlaku di software company: memakai layanan berbayar per pemakaian atau mengelola server sendiri, membayar freelancer per proyek atau merekrut tetap. Harga layanan berubah cepat, jadi cek yang terbaru sebelum memasukkannya ke model.

## 2.8 Sistem Dua Persamaan dan Pertidaksamaan

Kadang ada dua hal yang tidak diketahui sekaligus. Butuh dua persamaan yang berbeda.

### Contoh: menelusuri komposisi penjualan

Catatan kasir bulan lalu hanya memuat total: 900 lusin terjual dengan pendapatan Rp 31.200.000. Ada dua produk, polos Rp 32.000 per lusin dan hias Rp 40.000 per lusin (angka ilustrasi). Berapa masing-masing?

```
x + y = 900
32.000x + 40.000y = 31.200.000
```

**Cara substitusi.** Dari persamaan pertama, x = 900 - y. Masukkan ke persamaan kedua:

```
32.000(900 - y) + 40.000y = 31.200.000
28.800.000 + 8.000y = 31.200.000
y = 300
x = 600
```

Jadi 600 lusin polos dan 300 lusin hias. Metode ini hanya bekerja kalau totalnya benar dan tidak ada diskon tersembunyi. Kalau hasilnya pecahan atau negatif, itu tanda ada asumsi yang salah, misalnya ada harga khusus yang tidak tercatat. Aljabar bisa menjadi alat periksa data, tetapi bukan pengganti pencatatan per produk.

**Cara eliminasi.** Kalikan persamaan pertama dengan 32.000, lalu kurangkan dari persamaan kedua. Suku x hilang dan tersisa 8.000y = 2.400.000. Hasilnya sama.

### Pertidaksamaan dan kendala

**Pertidaksamaan** memakai tanda lebih besar atau lebih kecil. Aturannya sama dengan persamaan, dengan satu tambahan: **kalau dikali atau dibagi angka negatif, arah tandanya berbalik**.

Contoh: berapa lusin supaya laba minimal Rp 3.000.000?

```
12.000Q - 6.000.000 >= 3.000.000
Q >= 750
```

Kapasitas juga pertidaksamaan. Misalkan jam kerja yang tersedia 320 jam sebulan, dan satu lusin polos butuh 0,25 jam, satu lusin hias 0,5 jam (ilustrasi terpisah). Kendalanya:

```
0,25x + 0,5y <= 320
```

Rencana 600 polos dan 300 hias butuh 150 + 150 = 300 jam, masih muat. Rencana 600 polos dan 400 hias butuh 350 jam, tidak muat. Memilih campuran terbaik di bawah kendala dibahas dengan Solver di PRE3 bab 5 dan dengan konsep bottleneck di C07 bab 3.

## 2.9 Harga, Permintaan, dan Pendapatan

Sejauh ini harga dan volume diperlakukan terpisah. Kenyataannya, harga yang lebih tinggi biasanya menurunkan jumlah yang dibeli. Model paling sederhana adalah **fungsi permintaan** linear.

Misalkan dari pengalaman (angka karangan): pada harga Rp 32.000 terjual 1.500 lusin, pada Rp 36.000 terjual 1.300 lusin. Untuk memudahkan, p dinyatakan dalam ribuan rupiah.

```
Kemiringan = (1.300 - 1.500) / (36 - 32) = -50
Q = 1.500 - 50(p - 32) = 3.100 - 50p
```

Setiap harga naik Rp 1.000, penjualan turun 50 lusin. Kemiringannya negatif.

Pendapatan sekarang bergantung pada harga:

```
R(p) = p x Q = p(3.100 - 50p) = 3.100p - 50p^2
```

Tanda p^2 berarti p dikali p. Fungsi dengan pangkat dua disebut **fungsi kuadrat** (quadratic), dan grafiknya melengkung, bukan lurus.

Laba, dalam ribuan rupiah, dengan v = 20 dan F = 6.000:

| Harga | Lusin terjual | Kontribusi per lusin | Laba (ribu rupiah) |
|---|---|---|---|
| 32 | 1.500 | 12 | 12.000 |
| 36 | 1.300 | 16 | 14.800 |
| 40 | 1.100 | 20 | 16.000 |
| 41 | 1.050 | 21 | 16.050 |
| 44 | 900 | 24 | 15.600 |
| 48 | 700 | 28 | 13.600 |

Laba naik, mencapai puncak di sekitar Rp 41.000, lalu turun. Harga yang memaksimalkan laba bukan harga yang memaksimalkan volume. Di bab 5 kamu akan belajar menemukan puncak itu tanpa mencoba satu per satu.

> Garis permintaan di atas hanya dibuat dari dua titik karangan. Permintaan sebenarnya dipengaruhi pesaing, musim, mutu, dan hubungan dengan pelanggan. Jangan menaikkan harga 28% hanya berdasarkan model seperti ini. Uji bertahap, dan pelajari permintaan dan elastisitas di C04.

### Contoh terpandu: harga setelah komisi

Kalau lilin dijual lewat perantara yang mengambil persentase t dari harga, fungsi laba menjadi:

```
L = (p - t x p - v) x Q - F = ((1 - t)p - v) x Q - F
```

Titik impasnya:

```
Q impas = F / ((1 - t)p - v)
```

Dengan p = 32.000, v = 20.000, F = 6.000.000, dan potongan ilustrasi 10%: kontribusi menjadi 8.800 dan titik impas 681,8, dibulatkan 682 lusin. Tanpa potongan hanya 500. Potongan 10% menaikkan titik impas sekitar 36%, karena ia memakan 3.200 dari kontribusi 12.000.

Berapa harga di saluran itu supaya kontribusinya tetap 12.000?

```
0,9p - 20.000 = 12.000
p = 35.555,6  ->  dibulatkan 35.600
```

Apakah pembeli mau membayar lebih mahal di saluran itu adalah pertanyaan pasar, bukan aljabar. Besaran potongan perantara berbeda-beda dan berubah, jadi cek yang terbaru.

### Dua saluran sekaligus

Kalau 60% volume dijual langsung dan 40% lewat perantara, kontribusi rata-rata tertimbangnya 0,6 x 12.000 + 0,4 x 8.800 = 10.720, dan titik impas 6.000.000 / 10.720 = 559,7 atau 560 lusin. Angka ini hanya berlaku selama porsinya tetap 60 : 40. Kalau penjualan perantara tumbuh lebih cepat, titik impas bergeser naik walaupun harga dan biaya tidak berubah sama sekali.

## 2.10 Memakai dan Membatasi Model

Semua fungsi di bab ini adalah **model**: gambaran sederhana dari kenyataan. Sebelum memakai hasilnya, periksa asumsinya.

Asumsi titik impas sederhana:

- Harga per unit sama untuk semua penjualan.
- Biaya variabel per unit tetap.
- Biaya tetap benar-benar tetap dalam rentang volume yang dibahas.
- Semua yang diproduksi terjual pada periode yang sama.
- Hanya ada satu produk, atau bauran produknya tidak berubah.

Kalau salah satunya jelas tidak terpenuhi, modelnya perlu diperbaiki atau hasilnya diperlakukan sebagai perkiraan kasar.

Ada satu hal lagi: **impas laba belum berarti impas kas**. Penyusutan adalah biaya tanpa uang keluar. Sebaliknya, cicilan pokok pinjaman dan prive adalah uang keluar yang tidak ada di fungsi biaya, dan penjualan tempo adalah pendapatan yang belum menjadi uang. C01 menjelaskan bedanya.

Untuk melihat gambaran kas kasar, ganti biaya tetap laba dengan uang tetap yang keluar. Dengan contoh ini: 6.000.000 dikurangi penyusutan 1.000.000, ditambah cicilan pokok 2.000.000 dan prive 5.000.000 (ilustrasi terpisah), menjadi 12.000.000. Volume untuk menutup kas = 12.000.000 / 12.000 = 1.000 lusin. Dua kali titik impas laba. Usaha yang "sudah lewat impas" masih bisa kekurangan uang.

## 2.11 Membangun Model Kecil di Spreadsheet

Sebelum ke studi kasus, susun model titik impas yang bisa kamu pakai berulang. Strukturnya:

| Sel | Label | Isi | Jenis |
|---|---|---|---|
| B2 | Harga per lusin | 32.000 | input |
| B3 | Biaya variabel per lusin | 20.000 | input |
| B4 | Biaya tetap per bulan | 6.000.000 | input |
| B5 | Volume rencana | 1.500 | input |
| B6 | Target laba | 9.000.000 | input |
| B8 | Kontribusi per lusin | =B2-B3 | hasil |
| B9 | Titik impas | =ROUNDUP(B4/B8;0) | hasil |
| B10 | Volume target | =ROUNDUP((B4+B6)/B8;0) | hasil |
| B11 | Laba pada volume rencana | =B8*B5-B4 | hasil |
| B12 | Margin pengaman | =(B5-B4/B8)/B5 | hasil |

Pemisah argumen fungsi (titik koma atau koma) mengikuti pengaturan wilayah aplikasimu.

Tambahkan dua penjaga. Pertama, kalau B8 nol atau negatif, tampilkan pesan "tidak bisa impas", bukan angka. Kedua, beri peringatan kalau B5 atau hasil B9 dan B10 melebihi kapasitas. Lalu uji modelmu dengan angka di bab ini: hasilnya harus 500 lusin, 1.250 lusin, laba 12.000.000, dan margin pengaman sekitar 66,7%. Menguji model dengan kasus yang jawabannya sudah diketahui adalah kebiasaan yang sama dengan menulis unit test.

Sesudah itu buat tabel sensitivitas sederhana: harga di baris, biaya variabel di kolom, dan titik impas di isinya.

| Harga / biaya variabel | 18.000 | 20.000 | 22.000 |
|---|---|---|---|
| 30.000 | 500 | 600 | 750 |
| 32.000 | 429 | 500 | 600 |
| 34.000 | 375 | 429 | 500 |

Perhatikan diagonalnya. Titik impas 500 muncul tiga kali, karena yang menentukan hanya selisih harga dan biaya variabel, yaitu 12.000. Tabel kecil ini sering lebih berguna dalam diskusi keluarga daripada satu angka, karena menunjukkan seberapa cepat keadaan berubah kalau asumsinya meleset.

## 2.12 Studi Kasus: Layak Menambah Produk Aroma?

> Kasus fiktif, ilustrasi terpisah.

Dina ingin menambah lini lilin aromaterapi di Pelita Jaya. Perkiraannya: harga jual Rp 60.000 per lusin, biaya variabel Rp 35.000 per lusin, tambahan biaya tetap Rp 4.000.000 per bulan (sewa rak, promosi, dan penyusutan cetakan baru). Ayahnya ragu. Seorang teman yakin bisa menjual "minimal 300 lusin".

**Langkah 1: titik impas lini baru.**

```
Kontribusi = 60.000 - 35.000 = 25.000
Q impas    = 4.000.000 / 25.000 = 160 lusin
```

**Langkah 2: skenario volume.**

| Skenario | Lusin | Laba lini per bulan |
|---|---|---|
| Buruk | 100 | -1.500.000 |
| Sedang | 200 | 1.000.000 |
| Optimis | 300 | 3.500.000 |

**Langkah 3: hal yang merembet.**

Kalau sebagian pembeli lilin aroma adalah pelanggan lama yang pindah dari produk polos, laba tambahan lebih kecil. Misalkan setiap 3 lusin aroma yang terjual menggantikan 1 lusin polos yang berkontribusi Rp 12.000. Maka kontribusi efektif per lusin aroma:

```
25.000 - 12.000 / 3 = 21.000
Q impas = 4.000.000 / 21.000 = 190,5  ->  191 lusin
```

Titik impas naik dari 160 ke 191 lusin, dan skenario sedang (200 lusin) hampir tidak menghasilkan apa-apa: 21.000 x 200 - 4.000.000 = 200.000.

**Langkah 4: keputusan bertahap.**

Daripada langsung membeli cetakan, Dina bisa menguji 50 lusin dengan alat yang ada, mencatat biaya sebenarnya, melihat apakah pembeli baru atau lama, lalu memutuskan. Tentukan sebelum uji angka batasnya, misalnya "lanjut kalau dalam tiga bulan rata-rata penjualan di atas 220 lusin". Menetapkan batas di depan mencegah kamu mencari pembenaran sesudahnya.

## 2.13 Studi Kasus: Harga Langganan Studio Kanvas

> Kasus fiktif, ilustrasi terpisah.

Studio Kanvas, perusahaan software kecil, menjual alat penjadwalan konten berlangganan Rp 250.000 per bulan. Biaya variabel per pelanggan Rp 50.000 (server, layanan pihak ketiga, dan biaya pembayaran). Biaya tetap Rp 40.000.000 per bulan, sebagian besar gaji tim. Pelanggan sekarang 260 orang. Ada usulan menambah fitur AI yang menaikkan biaya variabel menjadi Rp 90.000, dengan harga baru Rp 320.000. Biaya layanan AI cepat berubah, jadi angka nyata harus dicek yang terbaru.

**Keadaan sekarang.**

```
Kontribusi = 200.000
Impas      = 40.000.000 / 200.000 = 200 pelanggan
Laba       = 260 x 200.000 - 40.000.000 = 12.000.000
```

**Dengan fitur baru.**

```
Kontribusi = 320.000 - 90.000 = 230.000
Impas      = 40.000.000 / 230.000 = 173,9  ->  174 pelanggan
```

Pelanggan yang dibutuhkan agar laba tetap Rp 12.000.000: 52.000.000 / 230.000 = 226,1, jadi 227 pelanggan. Artinya boleh kehilangan sampai 33 dari 260 pelanggan, sekitar 12,7%, karena harga naik.

**Tetapi ada dua hal.** Pertama, pemakaian AI tidak merata. Kalau sebagian pelanggan memakainya sangat banyak, biaya variabel rata-rata bisa jauh di atas Rp 90.000. Pada biaya Rp 150.000, kontribusi turun menjadi Rp 170.000, dan laba pada 260 pelanggan hanya Rp 4.200.000. Kedua, pengembangan fitur butuh waktu tim. Kalau menambah biaya tetap Rp 6.000.000, angka impas dan target harus dihitung ulang dengan F = 46.000.000.

Keputusan yang hati-hati: tawarkan fitur sebagai paket tambahan dengan batas pemakaian, ukur biaya per pelanggan selama beberapa minggu, baru menetapkan harga untuk semua. Perhatikan bahwa rumus yang dipakai persis sama dengan rumus lilin. Yang berbeda adalah asumsi mana yang paling rapuh. Di lilin, biasanya volume dan harga bahan. Di software, sering kali biaya per pemakaian dan tingkat pelanggan yang berhenti.

## 2.14 Dari Angka ke Percakapan

Model yang benar belum berguna kalau tidak dipahami orang yang ikut memutuskan. Di usaha keluarga, menyodorkan rumus biasanya tidak membantu. Terjemahkan hasilnya ke kalimat yang memakai satuan sehari-hari:

- "Setiap lusin yang terjual menyisakan Rp 12.000 untuk menutup biaya bulanan."
- "Sekitar 500 lusin pertama tiap bulan habis untuk biaya tetap. Baru sesudahnya ada laba."
- "Kalau harga turun Rp 2.000, kita harus menjual 100 lusin lebih banyak hanya untuk impas."

Sertakan juga seberapa yakin kamu. "Biaya variabel Rp 20.000 ini perkiraan dari dua batch, belum termasuk yang gagal" jauh lebih berguna daripada angka yang terdengar pasti. Orang yang sudah lama menjalankan produksi sering langsung tahu kalau sebuah angka tidak masuk akal. Koreksi darinya adalah data, bukan bantahan.

Kalau kamu mendelegasikan pembuatan lembar hitung, mintalah tiga hal bersama hasilnya: daftar asumsi, sumber tiap angka input, dan satu pengecekan manual untuk satu baris. Tugasmu sebagai pemimpin adalah menguji asumsi itu, terutama yang paling memengaruhi keputusan. Cara mencarinya sederhana: ubah tiap input 10% satu per satu dan lihat mana yang paling menggeser hasil. Pada contoh di 1.500 lusin, harga 10% menggeser laba Rp 4.800.000, biaya variabel 10% menggeser Rp 3.000.000, dan biaya tetap 10% hanya Rp 600.000. Urutan itu memberi tahu angka mana yang harus diperiksa lebih dulu.

Jadwalkan juga waktu untuk meninjau model, misalnya sebulan sekali. Bandingkan volume, biaya, dan laba yang diperkirakan dengan yang benar-benar terjadi, tulis selisih terbesarnya, lalu perbaiki satu asumsi. Model yang tidak pernah dicocokkan dengan kenyataan pelan-pelan berubah menjadi cerita yang nyaman, bukan alat keputusan.

## Kesalahan Umum

- **Mencampur satuan**, misalnya harga per lusin dengan biaya per batang.
- **Memakai biaya rata-rata sebagai biaya variabel.** Rp 24.000 per lusin sudah memuat biaya tetap pada volume tertentu. Titik impas memakai v = Rp 20.000.
- **Lupa membulatkan ke atas** pada titik impas.
- **Menganggap biaya tetap tetap selamanya.** Periksa batas kapasitas.
- **Lupa membalik tanda** saat mengalikan pertidaksamaan dengan angka negatif.
- **Menyamakan impas laba dengan impas kas.**
- **Menganggap volume tidak terpengaruh harga.**
- **Memakai model di luar rentang datanya.** Garis permintaan dari harga 32 dan 36 tidak bisa dipercaya untuk harga 60.
- **Tidak memeriksa jawaban** dengan memasukkannya kembali.

## Rangkuman

- Mulai dari menamai variabel beserta satuannya, lalu tulis hubungan yang diketahui.
- Fungsi linear y = a + bx punya titik potong a dan kemiringan b.
- Biaya total C(Q) = F + vQ, pendapatan R(Q) = PQ, laba L(Q) = (P - v)Q - F.
- Titik impas Q = F / (P - v). Dalam rupiah, F dibagi rasio margin kontribusi. Target laba T: (F + T) / (P - v).
- Dua pilihan dibandingkan dengan menyamakan fungsi biayanya.
- Dua hal tak diketahui butuh dua persamaan. Kapasitas ditulis sebagai pertidaksamaan.
- Kalau volume bergantung pada harga, laba menjadi fungsi melengkung yang punya puncak.
- Hasil model hanya sebaik asumsinya.

## Glosarium

| Istilah | Arti |
|---|---|
| Variabel | Lambang untuk angka yang berubah atau belum diketahui |
| Fungsi (function) | Aturan yang memberi satu keluaran untuk tiap masukan |
| Titik potong (intercept) | Nilai fungsi saat masukan nol |
| Kemiringan (slope) | Perubahan keluaran per kenaikan satu satuan masukan |
| Biaya tetap (fixed cost) | Biaya yang tidak berubah oleh volume dalam rentang tertentu |
| Biaya variabel (variable cost) | Biaya yang berubah sebanding volume |
| Margin kontribusi | Harga dikurangi biaya variabel per unit |
| Titik impas (break-even point) | Volume saat laba nol |
| Margin pengaman | Jarak penjualan sekarang dari titik impas, dalam persen |
| Titik indiferen | Volume saat dua pilihan berbiaya sama |
| Fungsi permintaan | Hubungan antara harga dan jumlah yang dibeli |
| Fungsi kuadrat | Fungsi dengan pangkat tertinggi dua |

## Soal Latihan

### Bagian A: Konsep

1. Apa arti titik potong dan kemiringan pada fungsi biaya total?
2. Mengapa biaya rata-rata per unit turun saat volume naik?
3. Apa yang terjadi dengan titik impas kalau harga jual sama dengan biaya variabel per unit? Jelaskan.
4. Sebutkan tiga asumsi titik impas sederhana yang paling mungkin dilanggar di usahamu atau usaha yang kamu kenal.
5. Mengapa usaha yang sudah melewati titik impas masih bisa kehabisan kas?
6. Pada perbandingan dua cara produksi, mengapa titik indiferen belum merupakan keputusan?

### Bagian B: Hitungan

Semua angka adalah ilustrasi terpisah.

**B1.** Selesaikan: 0,85P - 27.000 = 0,25P.

**B2.** Biaya total Rp 14.000.000 pada 400 unit dan Rp 20.000.000 pada 700 unit. Tentukan fungsi biaya linearnya, lalu perkirakan biaya pada 1.000 unit.

**B3.** Harga Rp 45.000, biaya variabel Rp 27.000, biaya tetap Rp 9.000.000 per bulan. Hitung (a) titik impas dalam unit, (b) dalam rupiah, (c) unit untuk laba Rp 5.400.000, (d) margin pengaman pada penjualan 800 unit.

**B4.** Untuk data B3, biaya variabel naik 10%. Berapa harga baru supaya titik impas tetap sama?

**B5.** Studio Kanvas (fiktif) menjual langganan Rp 250.000 per bulan. Biaya variabel per pelanggan Rp 50.000, biaya tetap Rp 40.000.000 per bulan. (a) Berapa pelanggan untuk impas? (b) Berapa untuk laba Rp 10.000.000?

**B6.** Opsi A: biaya tetap Rp 2.000.000, biaya variabel Rp 9.000 per unit. Opsi B: biaya tetap Rp 5.000.000, biaya variabel Rp 6.500 per unit. Cari titik indiferen dan opsi yang lebih murah pada 900 unit.

**B7.** Terjual 500 paket, pendapatan Rp 13.500.000. Paket kecil Rp 25.000, paket besar Rp 35.000. Berapa masing-masing?

**B8.** Fungsi permintaan Q = 2.000 - 40p, dengan p dalam ribuan rupiah. Biaya variabel 15 (ribu) dan biaya tetap 5.000 (ribu). Hitung laba pada p = 28, 32, dan 36. Harga mana yang terbaik di antara ketiganya?

### Bagian C: Kasus

**C1. "Sewa kios."** Bu Sinta, pemilik usaha lilin fiktif, ingin menyewa kios pameran Rp 3.000.000 per bulan dan membayar penjaga Rp 2.000.000 per bulan. Lilin hias yang dijual di kios berharga Rp 50.000 per lusin dengan biaya variabel Rp 30.000, dan pengelola kios memotong 10% dari harga jual. (a) Berapa titik impas kios? (b) Berapa laba pada 300 lusin? (c) Kalau pengelola menawarkan sewa Rp 1.500.000 tetapi potongan 18%, mana yang lebih baik, dan pada volume berapa keduanya sama?

**C2. "Cetakan baru atau tetap manual?"** Sebuah usaha fiktif memproduksi 700 lusin per bulan. Manual: biaya tetap Rp 1.500.000, biaya variabel Rp 21.000. Cetakan baru: biaya tetap Rp 5.500.000, biaya variabel Rp 16.000. Pemilik memperkirakan permintaan bisa naik menjadi 1.100 lusin tahun depan, tetapi tidak yakin. Apa saranmu, dan data apa yang perlu dikumpulkan?

## Tugas Lapangan: Titik Impas Tiga Produk

Ini bagian kedua proyek PRE1. Gunakan tiga produk yang sama dengan bab 1.

### Langkah 1: Pisahkan biaya

| Pos biaya | Tetap atau variabel | Jumlah per bulan atau per unit | Sumber data | Keyakinan |
|---|---|---|---|---|
| | | | | |

Kalau ragu sebuah biaya tetap atau variabel, tanyakan: kalau bulan depan produksinya dua kali lipat, apakah biaya ini ikut dua kali lipat?

### Langkah 2: Alokasikan biaya tetap secara kasar

Karena biaya tetap dipakai bersama, bagi ke tiga produk dengan satu dasar yang kamu tulis terang, misalnya porsi pendapatan. Sadari bahwa ini pendekatan kasar. C02 bab 2 dan bab 4 memberi cara yang lebih baik.

### Langkah 3: Hitung

Untuk tiap produk: margin kontribusi, rasio, titik impas, dan margin pengaman terhadap penjualan rata-rata. Bandingkan dengan margin dari bab 1, dan jelaskan kenapa angkanya berbeda.

### Langkah 4: Uji tiga perubahan

Harga bahan naik 10%, harga jual turun 5%, dan biaya tetap naik karena satu karyawan baru. Produk mana yang paling rentan?

### Langkah 5: Tulis satu halaman

Jawab: produk mana yang paling banyak menyumbang, angka mana yang paling kamu ragukan, dan apa yang akan kamu catat mulai minggu depan supaya angkanya lebih baik. Kirim kepada Claude sebagai dosen untuk dinilai.

## Bacaan Lanjutan

- Frank S. Budnick, *Applied Mathematics for Business, Economics, and the Social Sciences*.
- Knut Sydsaeter dan Peter Hammond, *Essential Mathematics for Economic Analysis*.

Di bab 3 faktor waktu masuk ke hitungan: bunga, nilai sekarang, nilai masa depan, dan cicilan.
