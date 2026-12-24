# Bab 1. Persentase, Rasio, dan Proporsi

> PRE1 Matematika Bisnis. Bab pembuka. Cukup berbekal hitungan SD dan kalkulator atau spreadsheet. Semua angka contoh di bab ini adalah angka ilustrasi, bukan data usahamu, bukan takaran asli, dan bukan harga pasar.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menghitung persentase ke tiga arah: mencari bagian, mencari persennya, dan mencari angka dasarnya.
2. Membedakan perubahan persen dengan perubahan poin persentase, dan menghitung perubahan beruntun dengan benar.
3. Membedakan markup dengan margin, mengonversi satu ke yang lain, dan menentukan harga jual dari target margin.
4. Menghitung dampak diskon terhadap laba dan volume yang dibutuhkan untuk menutupnya.
5. Memakai rasio dan proporsi untuk membagi, membandingkan, dan mengubah satuan.
6. Menulis resep campuran (lilin, pewarna, pewangi, dan bahan lain) yang bisa diperbesar atau diperkecil ke ukuran batch berapa pun, termasuk memperhitungkan susut.

Ukuran keberhasilannya sederhana. Kalau ada pembeli berkata "minta diskon 10%", kamu bisa menghitung dalam dua menit apa akibatnya. Kalau ada pesanan 730 batang, kamu bisa menghitung berapa gram pewarna yang harus ditimbang.

## Cara Belajar Bab Ini

Bab ini kira-kira cukup untuk satu minggu dengan ritme 8-10 jam. Kerjakan setiap contoh dengan tangan sebelum membaca jawabannya. Sesudah itu buat ulang di spreadsheet, karena tugas lapangan akan memakainya.

Satu kebiasaan yang perlu dibangun sejak sekarang: setiap kali melihat angka persen, tanyakan **"persen dari apa?"**. Sebagian besar kesalahan di bab ini lahir karena pertanyaan itu dilewati.

## 1.1 Mengapa Matematika Ini Penting untuk Keputusan

Matematika bisnis bukan soal rumus yang rumit. Yang dipakai sehari-hari justru hitungan sederhana: persen, perbandingan, dan sedikit aljabar. Masalahnya bukan sulit, melainkan licin. Orang yang sudah dua puluh tahun berdagang pun bisa keliru antara untung 25% dari modal dan untung 25% dari harga jual.

Beberapa keputusan di pabrik lilin yang bergantung pada hitungan bab ini:

- Berapa harga jual satu lusin supaya masih menyisakan untung yang cukup.
- Apakah permintaan diskon dari toko besar layak diterima.
- Berapa bahan yang harus dibeli untuk satu pesanan.
- Apakah kenaikan harga parafin perlu diteruskan ke pelanggan, dan sebesar apa.
- Berapa persen lilin yang gagal, dan apakah angkanya membaik bulan ini.

Di software company atau usaha media, bentuknya berbeda tetapi hitungannya sama: berapa persen pengunjung yang menjadi pelanggan, berapa margin sebuah paket langganan, berapa porsi pendapatan yang berasal dari satu klien.

## 1.2 Persentase: Bagian dari Seratus

**Persen** (percent) berarti per seratus. Menulis 35% sama dengan menulis 35/100 atau 0,35. Di spreadsheet, sel berisi 0,35 yang diformat sebagai persen akan tampil 35%.

Ada tiga besaran yang selalu muncul bersama:

- **Angka dasar** (base): keseluruhan yang menjadi acuan.
- **Persentase** (rate): berapa per seratus.
- **Bagian** (part): hasilnya.

```
Bagian = Persentase x Angka dasar
Persentase = Bagian / Angka dasar
Angka dasar = Bagian / Persentase
```

### Tiga arah hitungan

**Mencari bagian.** Dari 1.200 batang yang diproduksi, 4% retak. Jumlah retak = 0,04 x 1.200 = 48 batang.

**Mencari persentase.** Dari 850 batang, 17 gagal. Tingkat gagal = 17 / 850 = 0,02 = 2%.

**Mencari angka dasar.** Uang muka Rp 1.500.000 adalah 30% dari nilai pesanan. Nilai pesanan = 1.500.000 / 0,30 = Rp 5.000.000.

Arah ketiga paling sering salah. Banyak orang mengalikan 1.500.000 dengan 30%, padahal yang dicari adalah keseluruhannya. Cara memeriksa: hasil akhir dimasukkan kembali. 30% dari 5.000.000 memang 1.500.000.

### Menghitung cepat di kepala

Kamu tidak selalu memegang kalkulator saat bernegosiasi. Beberapa jalan pintas:

- 10% adalah geser koma satu angka. 10% dari Rp 2.350.000 = Rp 235.000.
- 5% adalah setengah dari 10%, dan 1% adalah geser koma dua angka.
- 15% = 10% + 5%.
- x% dari y sama dengan y% dari x. Jadi 8% dari 50 sama dengan 50% dari 8, yaitu 4.

### Contoh terpandu: tiga pertanyaan dari satu tagihan

Sebuah pesanan bernilai Rp 6.400.000. Pembeli membayar uang muka 35%, lalu meminta potongan 2% dari sisa tagihan kalau melunasi cepat (angka ilustrasi).

```
Uang muka        = 0,35 x 6.400.000 = 2.240.000
Sisa tagihan     = 6.400.000 - 2.240.000 = 4.160.000
Potongan         = 0,02 x 4.160.000 = 83.200
Pelunasan        = 4.160.000 - 83.200 = 4.076.800
Total diterima   = 2.240.000 + 4.076.800 = 6.316.800
Potongan efektif = 83.200 / 6.400.000 = 1,3%
```

Potongan "2%" hanya 1,3% dari nilai pesanan, karena angka dasarnya adalah sisa tagihan. Kalau pembeli mengartikannya 2% dari seluruh pesanan (Rp 128.000), ada selisih yang bisa menjadi sengketa. Tulis dasar perhitungan di kesepakatan.

### Komposisi: persen dari total

Persentase juga dipakai untuk menunjukkan susunan sebuah keseluruhan. Misalkan biaya satu lusin lilin Rp 24.000 (angka ilustrasi):

| Komponen biaya | Rupiah | Persen dari total |
|---|---|---|
| Bahan | 15.000 | 62,5% |
| Upah | 6.000 | 25,0% |
| Kemasan | 3.000 | 12,5% |
| **Total** | **24.000** | **100,0%** |

Tabel seperti ini memberi tahu ke mana perhatian harus diarahkan. Menghemat 10% pada bahan menghemat Rp 1.500 per lusin. Menghemat 10% pada kemasan hanya Rp 300. Persentase komposisi membantu kamu memilih pertempuran.

Periksa selalu bahwa jumlah persentasenya 100%. Karena pembulatan, kadang hasilnya 99,9% atau 100,1%. Itu wajar, tetapi selisih yang lebih besar berarti ada komponen terlewat atau terhitung dua kali.

## 1.3 Perubahan Persentase

**Perubahan persentase** (percentage change) mengukur besarnya perubahan relatif terhadap nilai **awal**.

```
Perubahan % = (Nilai baru - Nilai lama) / Nilai lama x 100%
```

Harga satu bahan naik dari Rp 20.000 menjadi Rp 23.000 per kilogram (angka ilustrasi). Perubahannya (23.000 - 20.000) / 20.000 = 15%.

Kalau kemudian turun dari Rp 23.000 ke Rp 20.000, perubahannya (20.000 - 23.000) / 23.000 = -13,0%. Selisih rupiahnya sama, persennya berbeda, karena angka dasarnya berbeda.

### Naik lalu turun tidak kembali ke awal

Omzet Rp 100 juta naik 20% lalu turun 20%. Hasilnya bukan Rp 100 juta.

```
100 juta x 1,20 = 120 juta
120 juta x 0,80 = 96 juta
```

Turun 4% dari awal. Penurunan 20% dikenakan pada angka yang sudah lebih besar.

### Faktor pengali

Cara paling aman menghitung perubahan adalah memakai **faktor pengali** (multiplier). Naik 15% berarti dikali 1,15. Turun 8% berarti dikali 0,92. Beberapa perubahan beruntun tinggal dikalikan.

```
Nilai akhir = Nilai awal x (1 + p1) x (1 + p2) x ...
```

Harga bahan naik 10% di kuartal pertama dan 10% lagi di kuartal kedua: 1,10 x 1,10 = 1,21. Total naik 21%, bukan 20%. Ide ini adalah dasar bunga majemuk yang akan kamu pelajari di bab 3 dan pertumbuhan di bab 4.

### Membalik perubahan

Setelah naik 25%, harga sebuah barang menjadi Rp 50.000. Berapa harga sebelumnya? Bukan 50.000 dikurangi 25%, yang menghasilkan 37.500. Yang benar:

```
Harga lama = 50.000 / 1,25 = 40.000
```

Aturannya: untuk membatalkan sebuah perubahan, **bagi** dengan faktor pengalinya.

Ini sering dipakai pada harga yang sudah termasuk pajak. Misalkan harga Rp 110.000 sudah termasuk pajak dengan tarif ilustrasi 10%. Harga sebelum pajak 110.000 / 1,10 = Rp 100.000, pajaknya Rp 10.000. Tarif dan dasar pengenaan pajak yang sebenarnya bisa berubah, cek aturan terbaru.

### Persen dan poin persentase

Margin usahamu naik dari 20% menjadi 25%. Kamu bisa menyebutnya dengan dua cara:

- Naik **5 poin persentase** (percentage points): 25 - 20.
- Naik **25 persen**: 5 / 20.

Keduanya benar, tetapi artinya berbeda jauh. Kalau seseorang melaporkan "tingkat konversi kami naik 50%", tanyakan dari berapa ke berapa. Naik dari 2% ke 3% memang naik 50%, tetapi hanya 1 poin persentase. Di Studio Kanvas, perusahaan software fiktif, dari 4.000 pengunjung halaman uji coba bulan lalu, 80 mendaftar (2%). Bulan ini dari 2.000 pengunjung, 60 mendaftar (3%). Tingkat konversi naik, tetapi jumlah pendaftar turun. Persentase tanpa angka dasarnya bisa menipu.

## 1.4 Markup dan Margin

Ini bagian terpenting bab ini. Keduanya mengukur selisih antara harga jual dan biaya, tetapi angka dasarnya berbeda.

Misalkan:

- C = biaya per unit (cost).
- P = harga jual per unit (price).
- L = P - C = laba kotor per unit.

```
Markup = (P - C) / C      -> dibandingkan dengan BIAYA
Margin = (P - C) / P      -> dibandingkan dengan HARGA JUAL
```

**Markup** menjawab: "Di atas biaya, saya menambahkan berapa persen?" **Margin** menjawab: "Dari setiap rupiah penjualan, berapa persen yang tersisa setelah biaya barangnya?"

### Contoh satu lusin lilin

Biaya Rp 24.000, harga jual Rp 32.000 (angka ilustrasi). Laba kotor Rp 8.000.

```
Markup = 8.000 / 24.000 = 33,3%
Margin = 8.000 / 32.000 = 25,0%
```

Satu transaksi, dua angka. Keduanya benar. Yang berbahaya adalah kalau satu orang bicara markup dan orang lain mendengarnya sebagai margin.

### Contoh Pelita Jaya

Ingat data baku Pabrik Lilin Pelita Jaya (fiktif) di C01 bab 1: penjualan Januari 2027 Rp 75.000.000 dan harga pokok penjualan Rp 43.000.000. Laba kotornya Rp 32.000.000.

```
Margin kotor = 32.000.000 / 75.000.000 = 42,7%
Markup kotor = 32.000.000 / 43.000.000 = 74,4%
```

Angka markup terlihat jauh lebih besar daripada margin, padahal keduanya menggambarkan uang yang sama.

### Konversi

Misalkan m adalah margin dan k adalah markup, keduanya dalam desimal.

```
m = k / (1 + k)
k = m / (1 - m)
```

| Markup | Margin |
|---|---|
| 10% | 9,1% |
| 25% | 20,0% |
| 33,3% | 25,0% |
| 50% | 33,3% |
| 100% | 50,0% |
| 150% | 60,0% |

Perhatikan bahwa margin selalu lebih kecil daripada markup (selama ada untung), dan margin tidak pernah mencapai 100% kecuali biayanya nol. Markup bisa ratusan persen.

### Menentukan harga dari target

Kalau targetnya **markup**, kalikan:

```
P = C x (1 + k)
```

Kalau targetnya **margin**, bagi:

```
P = C / (1 - m)
```

Biaya Rp 24.000, ingin margin 40%. Harga = 24.000 / 0,60 = Rp 40.000. Periksa: laba 16.000 dibagi 40.000 = 40%.

Kesalahan klasik adalah menghitung 24.000 x 1,40 = 33.600 lalu mengira marginnya 40%. Margin sebenarnya hanya 9.600 / 33.600 = 28,6%.

### Margin kotor bukan laba bersih

Margin 25% per lusin belum berarti 25% uang itu boleh dibawa pulang. Laba kotor masih harus menutup sewa, gaji administrasi, penyusutan, listrik yang tidak masuk biaya produk, bunga, dan pajak. Selain itu, "biaya per lusin" sendiri perlu didefinisikan dengan jelas: apakah sudah termasuk upah, kemasan, dan bahan yang terbuang? Cara menghitung biaya produk dengan teliti dibahas di C02 Managerial Accounting.

### Potongan untuk perantara

Kalau kamu menjual lewat toko atau marketplace yang memotong persentase dari harga jual, potongan itu ikut mengurangi margin. Misalkan potongan 10% (angka ilustrasi, besaran sebenarnya cek yang terbaru), biaya Rp 24.000, harga Rp 32.000. Yang kamu terima 32.000 x 0,90 = Rp 28.800. Laba kotor 4.800, hanya 15% dari harga jual. Potongan 10% dari harga memangkas laba per lusin dari Rp 8.000 ke Rp 4.800, turun 40%.

## 1.5 Diskon dan Pengaruhnya pada Laba

Diskon dihitung dari harga, tetapi dampaknya terasa pada laba. Karena laba hanya sebagian kecil dari harga, diskon kecil bisa memakan bagian besar dari laba.

### Berapa volume tambahan yang dibutuhkan

Biaya Rp 24.000, harga Rp 40.000, laba Rp 16.000 per lusin. Kamu memberi diskon 15%.

```
Harga baru = 40.000 x 0,85 = 34.000
Laba baru  = 34.000 - 24.000 = 10.000
```

Laba per lusin turun 37,5%. Untuk mendapat total laba yang sama, volume harus menjadi:

```
Faktor volume = Laba lama per unit / Laba baru per unit
             = 16.000 / 10.000 = 1,6
```

Penjualan harus naik 60% hanya untuk tetap di tempat. Itu pun dengan anggapan biaya per unit tidak berubah dan kapasitas produksi masih cukup.

Bandingkan dengan produk yang marginnya tipis: biaya Rp 24.000, harga Rp 32.000. Diskon 15% menghasilkan harga Rp 27.200 dan laba Rp 3.200. Faktor volume 8.000 / 3.200 = 2,5. Penjualan harus naik 150%. **Makin tipis margin, makin mahal sebuah diskon.**

| Diskon | Margin awal 25% | Margin awal 40% |
|---|---|---|
| 5% | volume perlu naik 25% | volume perlu naik 14% |
| 10% | volume perlu naik 67% | volume perlu naik 33% |
| 15% | volume perlu naik 150% | volume perlu naik 60% |
| 20% | volume perlu naik 400% | volume perlu naik 100% |

Rumus umumnya, dengan d sebagai diskon dan m margin awal:

```
Kenaikan volume yang dibutuhkan = d / (m - d)
```

Kalau diskon sama dengan atau lebih besar dari margin, tidak ada volume berapa pun yang bisa menutupnya, karena setiap unit tambahan tidak menyumbang laba atau malah merugi.

### Diskon beruntun

Diskon "20% lalu tambah 10%" bukan 30%. Faktornya 0,80 x 0,90 = 0,72, jadi total diskon 28%. Urutannya tidak berpengaruh, karena perkalian bisa dibolak-balik.

### Kenaikan harga bahan

Arah sebaliknya juga berlaku. Kalau bahan naik, biaya total naik lebih sedikit daripada persen kenaikan bahan, karena bahan hanya sebagian dari biaya. Dari komposisi di 1.2, bahan adalah 62,5% biaya. Bahan naik 12%:

```
Kenaikan biaya total = 62,5% x 12% = 7,5%
Biaya baru = 24.000 x 1,075 = 25.800
```

Kalau harga jual tetap Rp 32.000, margin turun dari 25% ke 19,4%, sebab laba per lusin turun dari 8.000 ke 6.200. Untuk mempertahankan **margin 25%**, harga menjadi 25.800 / 0,75 = Rp 34.400. Untuk mempertahankan **laba Rp 8.000 per lusin**, harga cukup Rp 33.800. Dua target, dua harga. Kamu yang memilih, dan pilihan itu bergantung pada seberapa sensitif pelangganmu terhadap harga. Topik sensitivitas itu (elastisitas) dibahas di C04.

## 1.6 Rasio dan Proporsi

**Rasio** (ratio) membandingkan dua besaran atau lebih, ditulis dengan titik dua atau pecahan. Parafin dan stearin dengan rasio 9 : 1 berarti setiap 9 bagian parafin disertai 1 bagian stearin.

Hati-hati membedakan **bagian terhadap bagian** dan **bagian terhadap keseluruhan**. Pada rasio 9 : 1, stearin adalah 1/9 dari parafin (11,1%), tetapi 1/10 dari total (10%).

### Membagi sesuai rasio

Laba Rp 12.000.000 dibagi antara tiga pihak dengan rasio 5 : 3 : 2. Jumlah bagian 10, sehingga satu bagian Rp 1.200.000. Hasilnya Rp 6.000.000, Rp 3.600.000, dan Rp 2.400.000. Periksa jumlahnya kembali ke Rp 12.000.000.

Pembagian hasil usaha keluarga punya sisi yang jauh lebih luas daripada hitungan, dan akan dibahas di konsentrasi Bisnis Keluarga. Di sini cukup cara menghitungnya.

### Proporsi

**Proporsi** (proportion) adalah pernyataan bahwa dua rasio sama.

```
a / b = c / d      maka  a x d = b x c
```

Kalau 8 kg bahan menghasilkan 150 batang, berapa bahan untuk 600 batang?

```
8 / 150 = x / 600
x = 8 x 600 / 150 = 32 kg
```

Proporsi berlaku hanya kalau hubungannya **sebanding langsung**: dua kali batang berarti dua kali bahan. Tidak semua hal begitu. Waktu memanaskan bahan dua kali lebih banyak belum tentu dua kali lebih lama, dan sisa lilin yang menempel di panci hampir sama untuk batch kecil maupun besar. Jangan memperbesar proses hanya dengan mengalikan. Ukuran bahan bisa dikalikan, sedangkan suhu, waktu, dan cara kerja harus diuji dan dicatat tersendiri.

### Sebanding terbalik

Kadang satu besaran naik saat yang lain turun. Kalau 2 orang butuh 6 jam untuk mengemas sebuah pesanan, 3 orang butuh 4 jam, dengan anggapan semua bekerja dengan kecepatan sama dan tidak saling menghalangi. Hasil kalinya tetap: 12 orang-jam. Anggapan itu sering tidak terpenuhi di dunia nyata, jadi perlakukan sebagai perkiraan.

### Konversi satuan

Konversi satuan adalah perkalian dengan rasio yang nilainya satu. Tuliskan satuannya dan coret yang sama.

```
2,5 kg x (1.000 g / 1 kg) = 2.500 g
2.500 g / (50 g per batang) = 50 batang
```

Catat beberapa kebiasaan:

- Timbang bahan dalam satuan massa (gram, kilogram), bukan "satu gayung" atau "tiga sendok". Takaran volume berubah tergantung alat, cara mengisi, dan suhu.
- Satu lusin adalah 12, satu gross adalah 144, satu kodi adalah 20. Pastikan pelanggan dan kamu memakai arti yang sama.
- Gram dan mililiter tidak sama untuk bahan cair selain air. Kalau supplier menjual pewangi per liter, kamu perlu tahu berat jenisnya atau menimbangnya sendiri.

## 1.7 Komposisi Campuran Bahan

Resep lilin adalah persoalan rasio. Menuliskannya dengan benar membuat ilmu yang ada di kepala seseorang bisa dipindahkan ke kertas, lalu ke orang lain.

> Seluruh takaran di bagian ini **karangan untuk latihan**. Jangan dipakai untuk produksi. Takaran yang cocok bergantung pada jenis parafin, pewarna, pewangi, sumbu, dan wadah, serta harus diuji. Ikuti lembar data keselamatan bahan dari pemasok. Bekerja dengan lilin panas berisiko kebakaran dan luka bakar, yang dibahas di C07 bab 9.

### Dua cara menyatakan persen

Ini sumber kekeliruan terbesar dalam resep.

**Cara 1: persen dari total campuran.** Semua bahan dijumlah menjadi 100%. Kalau pewangi 5%, berarti 5 g pewangi dalam setiap 100 g campuran.

**Cara 2: persen dari bahan dasar** (misalnya dari berat parafin). Bahan dasar dianggap 100, lainnya ditambahkan di atasnya. Total campuran lebih dari 100.

Pewangi "6% dari parafin" berarti 6 g untuk setiap 100 g parafin. Kalau resep lengkapnya seperti di bawah, total beratnya 116,2 g, sehingga pewangi hanya 6 / 116,2 = 5,2% dari total. Selisih 6% dan 5,2% tampak kecil, tetapi bisa terasa pada bau, warna, dan biaya. **Selalu tulis "persen dari apa" pada kartu resep.**

### Resep dasar ilustrasi

| Bahan | Takaran per 100 g parafin | Persen dari total |
|---|---|---|
| Parafin | 100,0 g | 86,06% |
| Stearin | 10,0 g | 8,61% |
| Pewangi | 6,0 g | 5,16% |
| Pewarna | 0,2 g | 0,17% |
| **Total** | **116,2 g** | **100,00%** |

### Memperbesar berdasarkan bahan dasar

Kamu punya 20 kg parafin. Faktor pengalinya 20.000 g / 100 g = 200. Stearin 2.000 g, pewangi 1.200 g, pewarna 40 g. Total 23,24 kg.

### Memperbesar berdasarkan ukuran batch

Lebih sering, yang diketahui adalah berat akhir yang diinginkan. Untuk batch 25 kg:

```
Faktor = Berat batch yang diinginkan / Total resep dasar
       = 25.000 g / 116,2 g = 215,146
```

| Bahan | Perhitungan | Berat |
|---|---|---|
| Parafin | 100 x 215,146 | 21.515 g |
| Stearin | 10 x 215,146 | 2.151 g |
| Pewangi | 6 x 215,146 | 1.291 g |
| Pewarna | 0,2 x 215,146 | 43 g |
| **Total** | | **25.000 g** |

Pewarna hanya 43 g. Selisih 10 g saja berarti meleset sekitar 23%, jadi pewarna harus ditimbang dengan timbangan yang lebih teliti daripada timbangan parafin. Ketelitian alat mengikuti ukuran bahan.

### Memperhitungkan susut

Tidak semua campuran menjadi lilin jadi. Ada yang menempel di panci, tumpah, menetes, atau menjadi produk gagal. **Rendemen** (yield) adalah persentase keluaran yang layak dibanding bahan yang dimasukkan.

```
Rendemen = Berat produk baik / Berat bahan masuk
Bahan yang harus disiapkan = Berat produk yang dibutuhkan / Rendemen
```

Pesanan 480 batang, masing-masing 50 g. Berat produk = 24.000 g. Kalau rendemen 96% (angka ilustrasi):

```
Bahan disiapkan = 24.000 / 0,96 = 25.000 g
```

Perhatikan bahwa yang benar adalah membagi dengan 0,96, bukan mengalikan 24.000 dengan 1,04. Cara kedua menghasilkan 24.960 g, kurang 40 g.

Sisa yang bisa dilelehkan ulang tidak sama dengan sisa yang terbuang. Catat keduanya terpisah, dan uji dulu apakah bahan daur ulang memengaruhi warna atau mutu sebelum memasukkannya ke resep.

### Kartu resep yang bisa diskalakan

Susun satu lembar dengan struktur berikut:

```
INPUT
  Jumlah batang dipesan      = n
  Berat per batang (g)       = w
  Rendemen                   = y

PROSES
  Berat bahan disiapkan      = n x w / y
  Faktor skala               = berat bahan disiapkan / total resep dasar

OUTPUT
  Berat tiap bahan           = takaran dasar x faktor skala
```

Dengan lembar ini, pesanan apa pun tinggal diketik tiga angkanya. Desain spreadsheet yang rapi dibahas di PRE3.

### Mencampur dua bahan dengan harga berbeda

Misalkan bahan dasar A berharga Rp 20.000 per kg dan bahan B Rp 26.000 per kg (angka ilustrasi). Campuran 70% A dan 30% B berharga:

```
0,70 x 20.000 + 0,30 x 26.000 = 21.800 per kg
```

Ini disebut **rata-rata tertimbang** (weighted average), yang akan dibahas lebih lanjut di bab 4. Kebalikannya juga bisa: kalau kamu ingin biaya campuran Rp 23.600, porsi B adalah:

```
Porsi B = (23.600 - 20.000) / (26.000 - 20.000) = 0,60
```

Jadi 60% B dan 40% A. Harga hanyalah satu pertimbangan. Campuran yang lebih murah belum tentu menghasilkan lilin yang sama mutunya.

### Mengoreksi campuran yang sudah telanjur

Kadang satu bahan tertimbang berlebih. Misalkan resep meminta pewangi 6 g per 100 g parafin, kamu punya 5.000 g parafin, tetapi yang masuk 360 g pewangi, bukan 300 g (angka ilustrasi). Takaran yang terjadi 7,2 g per 100 g. Kalau mutunya masih bisa diselamatkan dengan menambah bahan lain, supaya kembali ke rasio semula semua bahan harus mengikuti pewangi:

```
Parafin yang seharusnya = 360 / 6 x 100 = 6.000 g
Parafin tambahan        = 6.000 - 5.000 = 1.000 g
```

Stearin dan pewarna juga ditambah mengikuti 6.000 g parafin, dan batch menjadi lebih besar 20%. Periksa dulu apakah panci muat dan apakah ada pesanan yang memakai kelebihannya. Kalau pewarna yang berlebih, hitungannya sama. Hitungan ini tidak menjamin mutu, karena bahan yang sudah dipanaskan lebih lama bisa berperilaku lain. Tanyakan ke orang yang berpengalaman, catat kejadiannya, dan uji sebelum dijual.

### Membaca resep lama

Saat memindahkan ilmu dari kepala ke kertas, kamu akan mendengar kalimat seperti "pewarnanya secubit untuk satu panci". Jangan mengoreksinya. Minta ia menyiapkan takaran seperti biasa, lalu timbang sebelum dimasukkan. Ulangi beberapa kali pada hari berbeda, dan catat beratnya. Misalkan lima timbangan menghasilkan 41, 44, 43, 47, dan 40 g. Rata-ratanya 43 g, dengan rentang 40 sampai 47 g. Rentang itu informasi penting: ia menunjukkan seberapa konsisten takaran sekarang. Catat rata-rata **dan** rentangnya, serta ukuran panci dan warna targetnya. Penyusunan SOP yang lengkap dibahas di C07 bab 4.

### Harga pokok bahan per batang

Gabungkan resep dengan harga (angka ilustrasi): parafin Rp 24.000 per kg, stearin Rp 30.000 per kg, pewangi Rp 150.000 per kg, pewarna Rp 300.000 per kg.

| Bahan | Berat per batch 25 kg | Biaya |
|---|---|---|
| Parafin | 21,515 kg | Rp 516.360 |
| Stearin | 2,151 kg | Rp 64.530 |
| Pewangi | 1,291 kg | Rp 193.650 |
| Pewarna | 0,043 kg | Rp 12.900 |
| **Total** | **25,000 kg** | **Rp 787.440** |

Dengan 480 batang baik, biaya bahan campuran per batang sekitar Rp 1.640. Belum termasuk sumbu, kemasan, upah, dan lainnya. Perhatikan bahwa pewangi hanya sekitar 5% berat tetapi hampir 25% biaya campuran. Komposisi berat dan komposisi biaya sering sangat berbeda.

## 1.8 Rasio Operasional: Mengubah Catatan Menjadi Sinyal

Angka mentah sulit dibandingkan. "Bulan ini ada 90 batang gagal" tidak berarti apa-apa sebelum kamu tahu berapa yang diproduksi. Rasio membuat periode yang volumenya berbeda bisa disandingkan.

### Memilih pembilang dan penyebut

Sebuah rasio ditentukan oleh dua pilihan: apa yang dihitung di atas, dan dibandingkan dengan apa di bawah. Tulis definisinya sekali, lalu jangan diubah diam-diam. Beberapa rasio sederhana untuk pabrik lilin:

| Rasio | Rumus | Menjawab |
|---|---|---|
| Tingkat cacat | batang gagal / batang dicetak | Apakah proses membaik? |
| Rendemen | berat produk baik / berat bahan masuk | Berapa bahan yang menjadi uang? |
| Produktivitas | batang baik / jam kerja | Berapa hasil tiap jam? |
| Porsi pelanggan terbesar | penjualan ke pelanggan itu / total penjualan | Seberapa bergantung pada satu pembeli? |
| Ketepatan kirim | pesanan tepat waktu / total pesanan | Apakah janji ditepati? |

### Membaca dengan hati-hati

Data ilustrasi tiga bulan:

| Bulan | Batang dicetak | Batang gagal | Tingkat cacat | Jam kerja | Batang baik per jam |
|---|---|---|---|---|---|
| Maret | 3.000 | 90 | 3,0% | 300 | 9,7 |
| April | 5.000 | 125 | 2,5% | 500 | 9,75 |
| Mei | 2.000 | 70 | 3,5% | 250 | 7,72 |

Jumlah batang gagal tertinggi ada di April, tetapi tingkat cacatnya justru terendah. Mei terlihat paling baik kalau hanya melihat jumlah gagal, padahal paling buruk secara rasio. Rasio juga tidak menjelaskan sebabnya. Mungkin pada Mei ada warna baru, karyawan baru, atau cetakan yang aus. Angka memberi tahu di mana harus bertanya, bukan jawabannya. Cara menelusuri sebab cacat dibahas di C07 bab 5.

### Menggabungkan persentase

Tingkat cacat gabungan tiga bulan itu bukan rata-rata dari 3,0%, 2,5%, dan 3,5%. Jumlahkan dulu pembilang dan penyebutnya:

```
(90 + 125 + 70) / (3.000 + 5.000 + 2.000) = 285 / 10.000 = 2,85%
```

Rata-rata biasa menghasilkan 3,0%, karena memberi bulan kecil bobot yang sama dengan bulan besar.

### Persen dari persen

Kadang dua persentase dirantai. Misalkan 60% penjualan berasal dari toko, dan 25% penjualan toko dibayar tempo. Porsi penjualan tempo lewat toko terhadap seluruh penjualan adalah 0,60 x 0,25 = 15%. Rantai seperti ini sering muncul di corong penjualan (sales funnel). Di Studio Kanvas (fiktif), dari 5.000 pengunjung, 4% mencoba gratis, lalu 15% dari yang mencoba menjadi pelanggan:

```
5.000 x 0,04 x 0,15 = 30 pelanggan baru
```

Konversi menyeluruhnya 0,6%. Menaikkan tahap pertama dari 4% ke 5% atau tahap kedua dari 15% ke 18,75% memberi hasil yang sama, yaitu naik 25%. Pilih tahap yang paling murah diperbaiki.

### Konsentrasi pelanggan

Kalau satu toko membeli Rp 30 juta dari total penjualan Rp 75 juta (ilustrasi terpisah), porsinya 40%. Kehilangan toko itu bukan hanya kehilangan 40% omzet. Dengan biaya tetap yang tidak ikut turun, labanya bisa turun jauh lebih besar. Hitungan biaya tetap ada di bab 2.

## 1.9 Menyusun Lembar Hitung yang Bisa Dipercaya

Hitungan yang benar sekali tidak cukup. Kamu ingin lembar yang tetap benar saat angkanya diganti, bahkan oleh orang lain.

### Pisahkan input dari rumus

Letakkan angka yang bisa berubah (biaya, harga, potongan, rendemen) di satu area berlabel. Semua hasil dihitung dari sel itu. Contoh susunan:

| Sel | Isi | Jenis |
|---|---|---|
| B2 | Biaya per lusin | input |
| B3 | Harga jual | input |
| B4 | Diskon | input |
| B6 | =B3*(1-B4) | harga setelah diskon |
| B7 | =B6-B2 | laba per lusin |
| B8 | =B7/B6 | margin |
| B9 | =B7/B2 | markup |

Kalau diskon diketik langsung di dalam rumus, suatu hari seseorang akan lupa bahwa angka itu ada.

### Pasang pengecekan

- Jumlah persentase komposisi harus 100%.
- Jumlah berat bahan hasil skala harus sama dengan berat batch yang diminta.
- Margin tidak mungkin lebih besar dari 100%.
- Harga setelah diskon yang lebih rendah dari biaya harus diberi tanda peringatan.

### Pembulatan

Simpan angka penuh di perhitungan, bulatkan hanya pada tampilan atau pada keputusan akhir. Arah pembulatan keputusan mengikuti risikonya: kebutuhan bahan dibulatkan ke atas supaya tidak kurang, sedangkan takaran pewarna mengikuti ketelitian timbangan dan hasil uji. Harga jual sering dibulatkan ke angka yang enak dibayar, lalu margin akhirnya **dihitung ulang** dari harga bulat itu.

### Cek kewajaran

Sebelum mempercayai hasil, perkirakan kasarnya. Batch 25 kg dengan sekitar 6 bagian pewangi per 100 parafin seharusnya memerlukan sedikit di atas 1 kg pewangi. Kalau lembar menampilkan 12 kg atau 120 g, ada satuan atau koma yang salah.

## 1.10 Studi Kasus: Pesanan Besar dan Permintaan Diskon

> Kasus fiktif. Semua angka adalah ilustrasi terpisah.

Dina, penerus di Pabrik Lilin Pelita Jaya, menerima permintaan dari sebuah toko: 200 lusin lilin hias sebulan, dengan syarat diskon 10% dari harga Rp 32.000 per lusin. Biaya per lusin Rp 24.000, terdiri dari bahan Rp 15.000, upah Rp 6.000, dan kemasan Rp 3.000. Saat ini pabrik menjual 500 lusin sebulan produk itu di harga penuh. Ayahnya berkata, "Terima saja, pesanan besar."

**Langkah 1: laba per lusin.**

Harga diskon 32.000 x 0,90 = Rp 28.800. Laba kotor 4.800, margin 16,7%. Harga penuh memberi laba 8.000, margin 25%.

**Langkah 2: skenario tambahan murni.**

Kalau 200 lusin itu pesanan baru, pelanggan lama tidak terpengaruh, dan kapasitas masih ada:

```
Laba kotor lama      = 500 x 8.000 = 4.000.000
Tambahan dari toko   = 200 x 4.800 =   960.000
Total                              = 4.960.000
```

**Langkah 3: skenario merembet.**

Kalau pelanggan lama tahu harga toko dan 200 lusin dari 500 itu ikut meminta harga yang sama:

```
300 x 8.000 = 2.400.000
400 x 4.800 = 1.920.000
Total       = 4.320.000
```

Masih di atas Rp 4.000.000, tetapi tambahan laba tinggal Rp 320.000 untuk 200 lusin tambahan. Kalau **semua** pelanggan meminta: 700 x 4.800 = Rp 3.360.000, lebih rendah daripada sebelum ada pesanan toko.

**Langkah 4: pertanyaan yang angka saja tidak jawab.**

- Apakah kapasitas cukup untuk 700 lusin tanpa lembur? Kalau butuh lembur, upah per lusin naik dan laba 4.800 bisa habis.
- Apakah toko membayar tempo? Kalau ya, uang untuk bahan keluar duluan.
- Apakah kenaikan harga bahan bisa diteruskan ke toko, atau harganya terkunci?
- Apakah toko itu akan menjadi porsi yang terlalu besar dari penjualan? Di skenario ini porsinya 200 / 700 = 28,6% volume.

Keputusan yang masuk akal: menerima dengan syarat, misalnya diskon hanya berlaku untuk minimum 200 lusin dengan kemasan khusus toko (supaya tidak merembet), harga bisa ditinjau kalau bahan naik di atas persentase tertentu, dan ada uang muka. Kasus ini tidak punya satu jawaban benar. Yang penting, keputusannya dibuat setelah melihat angka, bukan hanya melihat besarnya pesanan.

### Latihan refleksi atas kasus

Sebelum melanjutkan, ubah satu asumsi dan hitung sendiri. Bagaimana kalau bahan naik 12% sementara harga toko terkunci di Rp 28.800? Biaya per lusin menjadi Rp 25.800 dan laba per lusin toko tinggal Rp 3.000, turun dari Rp 4.800 atau 37,5%. Pada 200 lusin, tambahan labanya hanya Rp 600.000. Sekarang tanyakan: apakah angka itu sepadan dengan modal kerja yang tertahan untuk bahan, tenaga untuk 200 lusin, dan risiko toko terlambat membayar? Itulah gunanya menulis klausul peninjauan harga sebelum sepakat, bukan sesudah bahan telanjur naik.

Perhatikan juga urutan berpikirnya. Pertama hitung per unit, lalu totalkan per skenario, lalu uji asumsi yang paling goyah, baru putuskan. Urutan ini akan kamu pakai berulang kali sepanjang program, termasuk untuk keputusan yang jauh lebih besar daripada satu pesanan toko.

## Kesalahan Umum

- **Menyamakan markup dengan margin.** Markup dibagi biaya, margin dibagi harga jual.
- **Menghitung harga dari target margin dengan perkalian.** Target margin memakai pembagian: C / (1 - m).
- **Membalik perubahan dengan persen yang sama.** Untuk mencari nilai sebelum naik 25%, bagi dengan 1,25.
- **Menjumlahkan persen beruntun.** Naik 10% dua kali adalah 21%.
- **Mencampur persen dengan poin persentase.** Sebutkan dari berapa ke berapa.
- **Lupa "persen dari apa" pada resep.** Persen dari parafin berbeda dengan persen dari total.
- **Mengalikan untuk susut.** Kebutuhan bahan dibagi rendemen.
- **Merata-ratakan persentase tanpa bobot.** Margin 20% pada penjualan Rp 90 juta dan 60% pada Rp 10 juta tidak menjadi margin gabungan 40%, melainkan 24%.
- **Menganggap semua hal sebanding.** Berat bahan bisa diskalakan, waktu dan suhu proses harus diuji.
- **Pembulatan terlalu dini.** Bulatkan di akhir, bukan di tiap langkah.

## Rangkuman

- Setiap persentase punya angka dasar. Tanyakan "persen dari apa?".
- Perubahan persen diukur terhadap nilai awal. Perubahan beruntun dikalikan, dan untuk membatalkannya dibagi.
- Markup = laba / biaya. Margin = laba / harga. Konversinya m = k / (1 + k) dan k = m / (1 - m).
- Harga untuk target margin adalah C / (1 - m).
- Diskon memakan laba jauh lebih besar daripada memakan harga. Volume tambahan yang dibutuhkan adalah d / (m - d).
- Rasio bagian terhadap bagian berbeda dengan bagian terhadap total.
- Resep yang baik menyebut satuan massa, basis persen, dan rendemen, sehingga bisa diskalakan dengan satu faktor.

## Glosarium

| Istilah | Arti |
|---|---|
| Persen (percent) | Bagian per seratus |
| Angka dasar (base) | Nilai acuan sebuah persentase |
| Poin persentase | Selisih antara dua persentase |
| Faktor pengali (multiplier) | 1 ditambah atau dikurangi persentase perubahan |
| Markup | Laba dibanding biaya |
| Margin | Laba dibanding harga jual |
| Laba kotor (gross profit) | Penjualan dikurangi biaya barang yang dijual |
| Rasio (ratio) | Perbandingan dua besaran atau lebih |
| Proporsi (proportion) | Kesamaan dua rasio |
| Rendemen (yield) | Keluaran layak dibanding bahan masuk |
| Susut | Bahan yang hilang atau tidak menjadi produk layak |
| Rata-rata tertimbang | Rata-rata yang memperhitungkan porsi tiap komponen |

## Soal Latihan

### Bagian A: Konsep

1. Mengapa margin selalu lebih kecil daripada markup untuk produk yang untung?
2. Seorang karyawan berkata, "Harga naik 50% lalu turun 50%, jadi kembali semula." Jelaskan kesalahannya.
3. Apa bedanya "tingkat gagal turun 2 persen" dengan "turun 2 poin persentase" kalau tingkat gagal awalnya 5%?
4. Mengapa diskon lebih berbahaya pada produk bermargin tipis?
5. Jelaskan perbedaan "pewangi 6% dari parafin" dengan "pewangi 6% dari total campuran".
6. Sebutkan dua hal dalam proses pembuatan lilin yang tidak boleh diskalakan hanya dengan mengalikan.

### Bagian B: Hitungan

Semua angka adalah angka ilustrasi.

**B1.** Dari 2.400 batang, 66 gagal. (a) Berapa persen tingkat gagal? (b) Kalau targetnya 2%, berapa batang gagal maksimum untuk jumlah produksi yang sama?

**B2.** Harga bahan Rp 25.000 per kg naik 8% lalu naik lagi 5%. Berapa harga akhir dan total persen kenaikannya?

**B3.** Setelah diskon 12%, harga sebuah paket Rp 44.000. Berapa harga sebelum diskon?

**B4.** Biaya per unit Rp 18.000 dan harga jual Rp 30.000. Hitung markup dan margin.

**B5.** Biaya per unit Rp 26.000. Tentukan harga jual untuk (a) markup 40% dan (b) margin 35%. Bulatkan ke rupiah terdekat.

**B6.** Margin awal 30%. Toko meminta diskon 10%. Berapa persen volume harus naik agar total laba kotor tetap?

**B7.** Resep ilustrasi per 100 g parafin: stearin 12 g, pewangi 5 g, pewarna 0,3 g. Hitung berat tiap bahan untuk batch total 30 kg.

**B8.** Pesanan 900 batang, masing-masing 40 g, rendemen 95%. Berapa gram bahan campuran yang harus disiapkan?

**B9.** Bahan X Rp 18.000 per kg dan bahan Y Rp 27.000 per kg. Kamu ingin campuran seharga Rp 21.600 per kg. Berapa porsi masing-masing, dan berapa kg masing-masing untuk 50 kg campuran?

**B10.** Studio Kanvas (fiktif) menjual paket Rp 500.000 per bulan lewat mitra yang memotong 20% dari harga. Biaya layanan per pelanggan Rp 150.000. Berapa margin kotor terhadap harga jual?

### Bagian C: Kasus

**C1. "Untung 30% kok uangnya tipis?"** Pak Joko, pemilik usaha lilin fiktif, menetapkan harga dengan cara biaya bahan dikali 1,30 karena ingin "untung 30%". Data per lusin (ilustrasi): bahan Rp 20.000, upah Rp 5.000, kemasan Rp 2.000. Penjualan sebulan 600 lusin, dan sewa serta biaya tetap lain Rp 2.000.000 per bulan. (a) Berapa harga jualnya sekarang? (b) Berapa margin kotor sebenarnya jika semua biaya per lusin dihitung? (c) Berapa hasil setelah biaya tetap? (d) Berapa harga per lusin supaya margin kotor 30%, dan apa yang harus dipertimbangkan sebelum menaikkannya?

**C2. "Pesanan warna khusus."** Sebuah hotel fiktif memesan 1.500 batang lilin warna khusus, 30 g per batang, rendemen 92% karena warna baru. Resep ilustrasi per 100 g parafin: stearin 10 g, pewangi 0 g, pewarna 0,4 g. (a) Berapa total bahan campuran? (b) Berapa gram pewarna? (c) Kalau timbangan hanya teliti sampai 5 g, apa risikonya dan apa saranmu?

## Tugas Lapangan: Lembar Markup, Margin, dan Resep

Ini bagian pertama proyek PRE1. Bagian titik impas disambung di bab 2.

> Bicarakan dulu dengan ayahmu bahwa tujuanmu belajar dan membantu mencatat. Takaran dan harga supplier adalah informasi sensitif. Simpan dengan aman.

### Langkah 1: Pilih tiga produk

Pilih tiga produk yang paling sering dijual. Untuk tiap produk catat harga jual, satuan jual (per batang, per pak, per lusin), dan perkiraan jumlah terjual sebulan.

### Langkah 2: Perkirakan biaya per satuan

| Produk | Bahan | Sumbu | Upah | Kemasan | Lain-lain | Total | Keyakinan |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Tandai angka yang masih tebakan. Nanti C02 akan memperhalusnya.

### Langkah 3: Hitung markup dan margin

Untuk tiap produk, tulis laba kotor per satuan, markup, dan margin. Lalu simulasikan diskon 5%, 10%, dan kenaikan harga bahan 10%.

### Langkah 4: Catat satu batch bersama ayahmu

Dampingi satu kali produksi. Timbang setiap bahan sebelum masuk panci. Catat berat bahan, jumlah batang baik, batang gagal, dan sisa yang bisa dipakai lagi. Jangan mengubah cara kerja dulu. Tugasmu mengamati.

### Langkah 5: Buat kartu resep

Susun kartu dengan input (jumlah batang, berat per batang, rendemen) dan output (berat tiap bahan). Uji dengan dua ukuran batch. Sertakan tanggal, nama warna, merek bahan, dan siapa yang memverifikasi.

Kirim lembar hitung dan catatanmu (boleh disamarkan) kepada Claude sebagai dosen, beserta tiga pertanyaan yang muncul saat mengerjakannya.

## Bacaan Lanjutan

- Frank S. Budnick, *Applied Mathematics for Business, Economics, and the Social Sciences*.
- Knut Sydsaeter dan Peter Hammond, *Essential Mathematics for Economic Analysis*.

Di bab 2 kamu akan memakai huruf untuk mewakili angka yang belum diketahui, menulis biaya dan pendapatan sebagai fungsi, lalu mencari titik impas.
