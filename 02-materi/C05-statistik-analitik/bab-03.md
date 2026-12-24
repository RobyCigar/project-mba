# Bab 3. Distribusi

> C05 Statistik & Analitik Bisnis. Melanjutkan bab 1 (statistik deskriptif) dan bab 2 (probabilitas). Siapkan spreadsheet, karena hampir semua hitungan di bab ini bisa kamu ulangi dengan satu baris rumus.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan apa itu variabel acak dan distribusi probabilitas, serta membedakan yang diskrit dari yang kontinu.
2. Menghitung dan menafsirkan nilai harapan dan standar deviasi sebuah variabel acak.
3. Mengenali situasi yang cocok untuk distribusi binomial, Poisson, dan normal, lalu menghitung probabilitasnya.
4. Memakai distribusi untuk keputusan operasi: target produksi, toleransi mutu, stok pengaman, dan kapasitas.
5. Menjelaskan mengapa variasi dari banyak hal yang independen tidak bertambah secepat jumlahnya.
6. Memeriksa apakah sebuah distribusi masuk akal untuk datamu, dan tahu kapan harus curiga.

Kalau di akhir bab kamu bisa menjawab "seberapa sering hal ini akan terjadi, dan seberapa banyak cadangan yang perlu disiapkan", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Sediakan sekitar satu sampai dua minggu. Baca 3.1 sampai 3.4 sambil mengetik ulang setiap contoh di spreadsheet. Jangan hanya membaca angkanya. Ubah satu input, misalnya tingkat cacat dari 4% menjadi 8%, lalu tebak dulu arah perubahannya sebelum melihat hasilnya. Kebiasaan menebak itu yang membangun intuisi. Setelah itu lanjutkan ke pemakaian di operasi (3.5 sampai 3.8), studi kasus, dan soal.

Kamu tidak perlu menghafal rumus. Yang perlu kamu hafal adalah **pertanyaan untuk memilih**: apa yang saya hitung, dari mana variasinya, dan asumsi apa yang harus benar.

## 3.1 Dari Data ke Distribusi

Di bab 1 kamu belajar meringkas data yang sudah terjadi: rata-rata, median, standar deviasi, histogram. Di bab 2 kamu belajar menghitung peluang sebuah kejadian. Bab ini menyatukan keduanya. Kita ingin punya **model** tentang angka yang belum terjadi.

Pertanyaan bisnis hampir selalu berbentuk seperti ini:

- Besok berapa pesanan mendadak yang masuk?
- Dari satu dus lilin, berapa yang retak?
- Berapa berat batang lilin berikutnya yang keluar dari cetakan?
- Minggu depan permintaan lilin berapa batang?

Tidak ada yang bisa menjawabnya dengan satu angka pasti. Yang bisa kita berikan adalah daftar kemungkinan beserta peluangnya. Itulah **distribusi probabilitas** (probability distribution).

### Variabel acak

**Variabel acak** (random variable) adalah angka yang nilainya ditentukan oleh proses yang hasilnya belum pasti. "Jumlah lilin retak dalam satu dus" adalah variabel acak. "Berat batang berikutnya" juga.

Ada dua jenis:

- **Diskrit** (discrete): nilainya bisa dihitung satu per satu, biasanya hasil mencacah. Contohnya jumlah cacat, jumlah pesanan, jumlah tiket dukungan.
- **Kontinu** (continuous): nilainya bisa berapa saja dalam sebuah rentang, biasanya hasil mengukur. Contohnya berat, panjang, waktu pendinginan, suhu lelehan.

Perbedaan ini penting untuk cara bertanya. Untuk variabel diskrit, kamu bisa bertanya "berapa peluang tepat 2 cacat?". Untuk variabel kontinu, peluang tepat 50,000000 gram pada dasarnya nol. Yang bermakna adalah peluang berada dalam rentang, misalnya antara 48 dan 52 gram.

### Nilai harapan

**Nilai harapan** (expected value), ditulis E(X), adalah rata-rata jangka panjang: kalau prosesnya diulang sangat banyak kali, rata-rata hasilnya akan mendekati angka ini. Untuk variabel diskrit, kalikan tiap nilai dengan peluangnya lalu jumlahkan.

Misalnya, catatan ilustrasi terpisah menunjukkan jumlah pesanan grosir per minggu di sebuah usaha lilin:

| Jumlah pesanan | Peluang | Nilai x peluang |
|---|---|---|
| 0 | 0,10 | 0,00 |
| 1 | 0,20 | 0,20 |
| 2 | 0,40 | 0,80 |
| 3 | 0,20 | 0,60 |
| 4 | 0,10 | 0,40 |
| Total | 1,00 | 2,00 |

Nilai harapannya 2 pesanan per minggu. Perhatikan bahwa 2 bukan janji. Ada peluang 10% tidak ada pesanan sama sekali, dan 10% ada empat.

### Variansi dan standar deviasi

Dua proses bisa punya nilai harapan sama tetapi perilaku sangat berbeda. **Variansi** (variance) adalah rata-rata kuadrat jarak dari nilai harapan, dan **standar deviasi** (standard deviation, SD) adalah akarnya, sehingga satuannya kembali sama dengan data.

```
Variansi = jumlah dari (nilai - E(X))^2 x peluang
         = 4x0,10 + 1x0,20 + 0x0,40 + 1x0,20 + 4x0,10
         = 1,20
SD = akar 1,20 = 1,10 pesanan
```

Dalam bahasa sehari-hari, SD menjawab: "biasanya meleset seberapa jauh dari rata-rata?". Di operasi, angka inilah yang menentukan berapa cadangan yang perlu kamu simpan. Rata-rata menentukan kebutuhan dasar, SD menentukan bantalannya.

### PMF, PDF, dan CDF

Kamu akan bertemu tiga istilah di dokumentasi spreadsheet dan library:

| Istilah | Arti | Contoh pertanyaan |
|---|---|---|
| PMF (probability mass function) | Peluang tepat satu nilai, untuk diskrit | Peluang tepat 2 cacat? |
| PDF (probability density function) | Tinggi kurva, untuk kontinu. Bukan peluang | Di sekitar nilai mana data paling padat? |
| CDF (cumulative distribution function) | Peluang kurang dari atau sama dengan sebuah nilai | Peluang paling banyak 2 cacat? |

Di Excel, argumen terakhir fungsi distribusi (TRUE atau FALSE) memilih antara CDF dan PMF atau PDF. Salah memilih argumen ini adalah salah satu kesalahan paling sering. Kalau pengaturan regional komputermu memakai titik koma, ganti koma pemisah argumen dengan titik koma.

## 3.2 Distribusi Binomial: Menghitung Berapa dari Sejumlah Percobaan

### Kapan dipakai

**Distribusi binomial** menjawab: dari n percobaan, berapa yang "kena"? Kata "kena" netral: bisa berarti cacat, bisa berarti membeli, bisa berarti klik. Empat syaratnya:

1. Jumlah percobaan n tetap dan diketahui.
2. Setiap percobaan hanya punya dua hasil: ya atau tidak.
3. Peluang "ya", ditulis p, sama untuk setiap percobaan.
4. Percobaan saling independen: hasil satu tidak memengaruhi yang lain.

Contoh yang biasanya cocok: jumlah lilin retak dari 24 batang, jumlah pengunjung yang mendaftar dari 200 pengunjung, jumlah invoice yang dibayar terlambat dari 30 invoice.

### Rumus

```
P(X = k) = C(n, k) x p^k x (1 - p)^(n - k)

C(n, k) = banyaknya cara memilih k dari n
E(X)    = n x p
SD      = akar (n x p x (1 - p))
```

Logikanya: p^k adalah peluang k percobaan tertentu "kena", (1 - p)^(n - k) peluang sisanya tidak, dan C(n, k) menghitung ada berapa susunan posisi yang mungkin.

Di Excel:

```
=BINOM.DIST(k, n, p, FALSE)   peluang tepat k
=BINOM.DIST(k, n, p, TRUE)    peluang paling banyak k
```

### Contoh: satu dus berisi 24 batang

Di contoh Pelita Jaya (fiktif, ilustrasi terpisah), misalkan catatan menunjukkan 4% batang keluar cetakan dengan cacat kecil. Satu dus berisi 24 batang yang diambil dari proses biasa.

| Jumlah cacat | Peluang |
|---|---|
| 0 | 37,5% |
| 1 | 37,5% |
| 2 | 18,0% |
| 3 atau lebih | 6,9% |

Nilai harapannya 24 x 0,04 = 0,96 batang, dan SD-nya sekitar 0,96 batang.

Baca tabel itu pelan-pelan. Rata-rata cacat hampir 1 per dus, tetapi 37,5% dus bersih sama sekali, dan sekitar 7% dus berisi tiga cacat atau lebih. Kalau toko langganan menerima dus dengan tiga lilin cacat lalu menelepon marah, ayahmu mungkin berkata, "Ada yang salah hari itu." Bisa jadi benar. Bisa juga itu sekadar ekor distribusi yang wajar: dari 100 dus yang dikirim, kira-kira 7 akan begitu tanpa ada perubahan apa pun di proses.

Ini pelajaran pertama yang paling berharga dari statistik: **variasi acak juga menghasilkan kejadian yang tampak punya sebab.**

### Contoh: berapa yang harus diproduksi?

Sebuah toko memesan 500 batang dan menuntut semuanya mulus. Dengan cacat 4%, kalau kamu membuat tepat 500, peluang semuanya mulus praktis nol. Kalau membuat 521 (yaitu 500 dibagi 0,96, dibulatkan ke atas), peluang mendapat minimal 500 batang bagus hanya sekitar 57%.

```
P(bagus >= 500) = 1 - BINOM.DIST(499, n, 0,96, TRUE)
```

| Diproduksi (n) | Peluang minimal 500 bagus |
|---|---|
| 500 | hampir 0% |
| 521 | 57% |
| 525 | 84% |
| 528 | 94% |
| 529 | 96% |

Untuk tingkat keyakinan 95%, produksi 529 batang. Membagi dengan 0,96 hanya memberi jumlah yang cukup **secara rata-rata**, artinya hampir separuh waktu kamu masih kurang. Tambahan 8 batang di atas 521 adalah harga untuk kepastian.

### Kapan binomial tidak cocok

Asumsi independen dan p tetap sering dilanggar di pabrik. Kalau suhu lelehan turun selama satu jam, semua batang dari jam itu punya peluang retak lebih tinggi. Cacatnya datang **bergerombol**. Akibatnya, dus dengan banyak cacat jauh lebih sering daripada ramalan binomial. Kalau kamu melihat pola seperti itu, jangan memaksakan modelnya. Itu informasi: ada sebab bersama yang perlu dicari, per batch, per shift, atau per bahan.

## 3.3 Distribusi Poisson: Menghitung Kejadian per Rentang

### Kapan dipakai

**Distribusi Poisson** menjawab: berapa kali sebuah kejadian muncul dalam satu rentang waktu, luas, atau volume, kalau kejadiannya datang satu-satu secara acak? Tidak ada n yang jelas. Kamu tidak tahu berapa "kesempatan" yang ada, kamu hanya tahu rata-ratanya.

Contoh:

- Pesanan eceran mendadak per hari.
- Tiket dukungan pelanggan per hari di Studio Kanvas.
- Gangguan server per bulan.
- Mati listrik per bulan di bengkel produksi.

Syaratnya, secara ringkas: kejadian independen satu sama lain, laju rata-ratanya (ditulis λ, dibaca lambda) stabil selama rentang yang dibahas, dan dua kejadian tidak muncul secara terikat pada saat yang sama.

```
P(X = k) = e^(-λ) x λ^k / k!

E(X) = λ
SD   = akar λ
e    = konstanta 2,71828...
```

Di Excel:

```
=POISSON.DIST(k, λ, FALSE)   peluang tepat k
=POISSON.DIST(k, λ, TRUE)    peluang paling banyak k
```

### Contoh: pesanan mendadak

Misalkan Pelita Jaya rata-rata menerima 3 pesanan eceran mendadak per hari (angka ilustrasi).

| Pesanan hari itu | Peluang tepat | Peluang paling banyak |
|---|---|---|
| 0 | 5,0% | 5,0% |
| 1 | 14,9% | 19,9% |
| 2 | 22,4% | 42,3% |
| 3 | 22,4% | 64,7% |
| 4 | 16,8% | 81,5% |
| 5 | 10,1% | 91,6% |
| 6 | 5,0% | 96,6% |

Kalau satu orang sanggup menangani 5 pesanan mendadak per hari, peluang kewalahan pada suatu hari adalah 1 dikurangi 91,6%, yaitu sekitar 8,4%. Dalam 25 hari kerja, itu kira-kira 2 hari.

Perhatikan cara berpikirnya. Rata-rata 3 dan kapasitas 5 terdengar sangat longgar, tetapi kamu tetap kewalahan dua hari sebulan. Apakah itu bisa diterima adalah keputusan bisnis, bukan keputusan statistik. Statistik hanya memberi tahu harganya.

### Mengubah rentang

Kalau lajunya stabil, λ bisa diskalakan. Tiga per hari berarti 18 per minggu kerja enam hari. Tetapi probabilitasnya tidak boleh diskalakan begitu saja. Peluang nol pesanan sehari 5%, sedangkan peluang nol pesanan seminggu jauh lebih kecil lagi, bukan 5% x 6. Ganti λ dulu, baru hitung ulang.

### Cek cepat: rata-rata dan variansi

Sifat khas Poisson: variansinya sama dengan rata-ratanya. Jadi kalau catatan harianmu menunjukkan rata-rata 3 tetapi variansinya 12, Poisson jelas tidak cocok. Biasanya artinya lajunya tidak stabil: hari tertentu ramai, menjelang hari raya melonjak, atau satu pelanggan memesan lima kali sekaligus. Pisahkan datanya (misalnya hari biasa dan menjelang hari raya) sebelum memodelkan.

### Hubungan dengan binomial

Kalau n sangat besar dan p sangat kecil, binomial mendekati Poisson dengan λ = n x p. Contohnya 1.000 transaksi dengan peluang gagal 0,2% mendekati Poisson dengan λ = 2. Ini masuk akal: Poisson adalah binomial untuk situasi "banyak sekali kesempatan, masing-masing jarang kena".

## 3.4 Distribusi Normal: Kurva Lonceng

### Bentuk dan dua parameter

**Distribusi normal** adalah kurva simetris berbentuk lonceng. Seluruh bentuknya ditentukan dua angka: rata-rata µ (dibaca mu) sebagai pusat, dan SD σ (dibaca sigma) sebagai lebar. Ia sering muncul ketika sebuah angka adalah jumlah dari banyak pengaruh kecil yang independen: berat batang lilin dipengaruhi suhu, lama tuang, getaran cetakan, komposisi, dan seterusnya.

Aturan yang layak dihafal, sering disebut aturan 68-95-99,7:

| Rentang | Kira-kira berisi |
|---|---|
| µ ± 1σ | 68% data |
| µ ± 2σ | 95% data |
| µ ± 3σ | 99,7% data |

### Skor z

**Skor z** (z-score) mengubah nilai apa pun menjadi "berapa SD jauhnya dari rata-rata".

```
z = (x - µ) / σ
```

Misalnya berat batang rata-rata 50 gram, SD 1,2 gram (angka ilustrasi). Batang seberat 47,6 gram punya z = (47,6 - 50) / 1,2 = -2. Artinya ia dua SD di bawah rata-rata, cukup jarang. Skor z juga membuatmu bisa membandingkan hal yang satuannya berbeda: berat yang meleset 2 SD sama "anehnya" dengan waktu pendinginan yang meleset 2 SD.

### Fungsi spreadsheet

```
=NORM.DIST(x, µ, σ, TRUE)   peluang nilai <= x
=NORM.INV(peluang, µ, σ)    nilai x yang peluang di bawahnya sebesar itu
=NORM.S.INV(peluang)        sama, untuk z (µ = 0, σ = 1)
```

NORM.DIST menjawab "seberapa sering". NORM.INV menjawab sebaliknya: "di batas mana".

### Contoh: toleransi berat

Toko mitra menerima batang dengan berat 48 sampai 52 gram. Proses saat ini punya µ = 50 dan σ = 1,2.

```
P(di bawah 48) = NORM.DIST(48; 50; 1,2; TRUE)       = 4,8%
P(di atas 52)  = 1 - NORM.DIST(52; 50; 1,2; TRUE)   = 4,8%
P(sesuai)      = 100% - 4,8% - 4,8%                 = 90,4%
```

Hampir 1 dari 10 batang di luar toleransi. Ada dua cara berbeda untuk memperbaikinya, dan bedanya penting.

**Menggeser rata-rata.** Kalau rata-rata turun ke 49,5 gram untuk hemat bahan, batang di atas 52 turun menjadi 1,9%, tetapi batang di bawah 48 melonjak menjadi 10,6%. Total sesuai hanya 87,6%.

**Mengecilkan variasi.** Kalau σ turun menjadi 0,8 gram (misalnya karena suhu dan waktu tuang lebih konsisten) dengan rata-rata tetap 50, batang di bawah 48 tinggal 0,6% dan yang sesuai naik menjadi 98,8%.

Menggeser rata-rata itu mudah, cukup memutar setelan. Mengecilkan variasi butuh memahami proses. Itulah sebabnya pengurangan variasi adalah inti manajemen mutu, yang akan kamu dalami di konsentrasi OPS.

### Contoh: harga dari variasi

Misalkan Pelita Jaya ingin paling banyak 1% batang berada di bawah 48 gram. Di mana rata-rata harus diset?

```
µ = 48 - NORM.S.INV(0,01) x σ
  = 48 + 2,326 x σ
```

| σ (gram) | Rata-rata yang dibutuhkan (gram) |
|---|---|
| 1,2 | 50,79 |
| 0,8 | 49,86 |

Selisihnya 0,93 gram per batang. Pada 20.000 batang per bulan (angka ilustrasi), itu sekitar 18,6 kg parafin. Variasi ternyata punya harga yang bisa dihitung: proses yang tidak konsisten memaksamu memberi "bonus" bahan supaya pelanggan tidak menerima barang kurang. Sekarang kamu bisa membandingkan biaya alat ukur suhu yang lebih baik dengan bahan yang dihemat, memakai harga parafin yang nyata dari catatanmu.

### Tidak semua data normal

Normal sering dipakai terlalu cepat. Waspadai data seperti ini:

- **Miring** (skewed): nilai pesanan, lama pembayaran piutang, pendapatan per pelanggan. Kebanyakan kecil, sedikit yang sangat besar.
- **Tidak bisa negatif tetapi SD besar**: kalau rata-rata permintaan 20 dan SD 25, model normal memberi peluang besar untuk permintaan negatif. Itu tanda model salah.
- **Dua puncak**: berat dari dua cetakan berbeda yang dicampur. Pisahkan dulu.
- **Ekor tebal** (fat tails): kejadian ekstrem jauh lebih sering daripada ramalan normal, misalnya lalu lintas situs saat konten viral.

Kalau data miring ke kanan, kadang logaritma datanya lebih mendekati normal (distribusi lognormal). Cukup kenali namanya dulu.

## 3.5 Pemakaian di Operasi: Stok Pengaman

### Permintaan selama satu periode

Misalkan permintaan mingguan lilin polos rata-rata 2.000 batang dengan SD 300, kira-kira normal (angka ilustrasi). Kalau kamu menyiapkan stok 2.000, peluang kehabisan 50%. Berapa yang disiapkan supaya peluang cukup 95%?

```
Stok = NORM.INV(0,95; 2000; 300) = 2.493 batang
```

Selisih 493 batang di atas rata-rata disebut **stok pengaman** (safety stock). Persentase 95% disebut **tingkat layanan** (service level): peluang tidak kehabisan dalam satu siklus.

| Tingkat layanan | z | Stok disiapkan | Stok pengaman |
|---|---|---|---|
| 50% | 0 | 2.000 | 0 |
| 90% | 1,28 | 2.384 | 384 |
| 95% | 1,64 | 2.493 | 493 |
| 99% | 2,33 | 2.698 | 698 |

Perhatikan bahwa dari 95% ke 99% kamu menambah 205 batang untuk mengejar 4 poin persentase. Semakin dekat ke 100%, semakin mahal tiap poinnya. Tidak ada stok yang menjamin 100%.

### Lead time

Kalau butuh dua minggu dari memutuskan produksi sampai barang siap (**lead time**, atau waktu tunggu), yang perlu ditutup adalah permintaan dua minggu. Rata-ratanya 4.000. SD-nya bukan 600, melainkan:

```
SD dua minggu = 300 x akar 2 = 424
Titik pesan ulang = 4.000 + 1,645 x 424 = 4.698 batang
```

**Titik pesan ulang** (reorder point) adalah level stok yang memicu pemesanan atau produksi baru. Rumus ini mengasumsikan permintaan antarminggu independen dan lead time tetap. Kalau lead time supplier juga bervariasi, cadangannya harus lebih besar. Manajemen persediaan secara lengkap dibahas di C07.

### Batasan yang harus kamu ingat

Angka stok pengaman hanya sebagus data permintaannya. Kalau catatanmu mencatat **penjualan**, bukan permintaan, minggu saat stok habis akan tampak sepi padahal pembeli pergi. Catat juga pesanan yang ditolak atau ditunda. Kalau ada musim hari raya, jangan campur dengan minggu biasa. Pemodelan tren dan musiman adalah urusan bab 8.

## 3.6 Pemakaian di Operasi: Kapasitas

Stok bisa disimpan. Kapasitas pelayanan, seperti waktu teknisi atau waktu menjawab pelanggan, tidak bisa. Jam yang menganggur hari ini tidak bisa dipakai besok. Karena itu variasi kedatangan sangat terasa.

Studio Kanvas (fiktif) menerima tiket dukungan rata-rata 4 per hari kerja (angka ilustrasi), dan datanya kira-kira Poisson.

| Kapasitas per hari | Peluang tiket melebihi kapasitas |
|---|---|
| 4 | 37,1% |
| 6 | 11,1% |
| 8 | 2,1% |

Kalau kapasitas disamakan dengan rata-rata, lebih dari sepertiga hari akan berakhir dengan tunggakan, dan tunggakan menumpuk ke hari berikutnya. Untuk tim 2 sampai 3 orang, pilihannya bukan hanya menambah orang. Bisa juga menetapkan janji waktu respons yang jujur, mengumpulkan jawaban untuk pertanyaan berulang, atau mengurangi penyebab tiket.

Prinsip umumnya: **merencanakan kapasitas berdasarkan rata-rata menjamin antrean.** Kamu perlu ruang di atas rata-rata, dan ukuran ruang itu ditentukan oleh variasi serta seberapa mahal antreannya.

## 3.7 Menjumlahkan Variabel Acak

Bagian ini terlihat teknis tetapi menjadi fondasi bab 4.

Kalau X dan Y variabel acak:

```
E(X + Y) = E(X) + E(Y)                      selalu
Var(X + Y) = Var(X) + Var(Y)                kalau independen
SD(X + Y) = akar (SD(X)^2 + SD(Y)^2)        kalau independen
```

Yang dijumlahkan adalah variansi, bukan SD. Akibatnya, untuk n hal yang independen dan serupa:

```
SD dari total = akar n x SD satu satuan
SD dari rata-rata = SD satu satuan / akar n
```

Contoh: satu batang punya SD berat 1,2 gram. Satu dus berisi 100 batang punya total rata-rata 5.000 gram dengan SD 1,2 x akar 100 = 12 gram, bukan 120 gram. Batang yang berat dan ringan saling meniadakan sebagian. Akibat praktisnya, menimbang dus bisa mendeteksi dus yang kurang isi, karena variasi dus relatif sangat kecil: 12 dari 5.000 hanya 0,24%.

Manfaat yang sama berlaku untuk stok. Menyimpan stok di satu gudang untuk dua wilayah biasanya butuh stok pengaman lebih kecil daripada dua gudang terpisah, asalkan permintaan kedua wilayah tidak bergerak bersama. Ini disebut **risk pooling**.

Hati-hati dengan syarat independen. Kalau permintaan semua pelanggan naik bersamaan menjelang hari raya, variasinya tidak saling meniadakan. Di dunia keuangan, menganggap risiko independen padahal bergerak bersama adalah kesalahan yang berakibat besar.

## 3.8 Memilih dan Memeriksa Distribusi

### Pertanyaan penuntun

| Yang kamu hitung | Calon distribusi | Contoh |
|---|---|---|
| Berapa "ya" dari n percobaan | Binomial | Cacat dari 24 batang |
| Berapa kejadian per rentang | Poisson | Tiket per hari |
| Ukuran yang dipengaruhi banyak faktor kecil | Normal | Berat batang |
| Jumlah atau rata-rata dari banyak hal | Sering mendekati normal | Berat satu dus |

Untuk n besar, binomial juga mendekati normal. Pegangan kasarnya, kalau n x p dan n x (1 - p) keduanya minimal sekitar 10, pendekatan normal cukup baik.

### Periksa dengan data

1. Buat histogram (cara di bab 1). Apakah simetris, miring, atau berpuncak dua?
2. Plot data menurut urutan waktu. Kalau ada tren atau lompatan, satu distribusi tidak cukup.
3. Bandingkan frekuensi nyata dengan frekuensi ramalan model.
4. Untuk hitungan kejadian, bandingkan variansi dengan rata-rata.
5. Perhatikan ekornya. Keputusan stok dan mutu bergantung pada ekor, dan di situlah model paling lemah.

Contoh perbandingan: 50 hari catatan pesanan mendadak (angka ilustrasi) dibandingkan ramalan Poisson dengan λ = 3.

| Pesanan per hari | Hari nyata | Ramalan Poisson |
|---|---|---|
| 0-1 | 11 | 10,0 |
| 2-3 | 20 | 22,4 |
| 4-5 | 14 | 13,4 |
| 6 atau lebih | 5 | 4,2 |

Cukup dekat untuk perencanaan. Tidak ada data nyata yang cocok sempurna, dan selisih kecil dengan 50 pengamatan adalah hal biasa. Uji formal tentang kecocokan memakai logika pengujian hipotesis di bab 5.

### Simulasi sebagai cara memahami

Kamu bisa membangkitkan angka acak di spreadsheet:

```
=NORM.INV(RAND(); 2000; 300)
```

Salin ke 1.000 baris, buat histogramnya, hitung berapa persen yang melebihi 2.493. Hasilnya akan sekitar 5% dan berubah sedikit setiap kali dihitung ulang. Simulasi untuk keputusan yang lebih rumit dibahas di bab 9.

## 3.9 Dua Distribusi Pendukung: Seragam dan Eksponensial

### Distribusi seragam: kalau yang kamu tahu hanya batasnya

**Distribusi seragam** (uniform) berlaku kalau semua nilai di antara batas bawah a dan batas atas b sama mungkinnya.

```
E(X) = (a + b) / 2
SD   = (b - a) / akar 12
P(X antara c dan d) = (d - c) / (b - a)
```

Misalnya kurir berkata barang akan datang "antara jam 3 dan jam 7", dan kamu tidak punya alasan menganggap satu jam lebih mungkin (angka ilustrasi). Nilai harapannya jam 5, SD sekitar 1,15 jam, dan peluang datang sebelum jam 5 adalah 50%. Model ini kasar. Ia berguna sebagai titik awal saat data belum ada, dan harus diganti begitu kamu punya catatan. Kalau kamu merasa nilai tengah lebih mungkin daripada ujung, orang sering memakai **distribusi segitiga** (triangular) dengan tiga angka: paling rendah, paling mungkin, paling tinggi. Cara ini akan berguna untuk simulasi di bab 9.

### Distribusi eksponensial: jarak antar kejadian

Kalau jumlah kejadian per rentang mengikuti Poisson, waktu tunggu antara satu kejadian dan berikutnya mengikuti **distribusi eksponensial**.

```
P(menunggu paling lama t) = 1 - e^(-λ x t)
Rata-rata waktu antar kejadian = 1 / λ

Excel: =EXPON.DIST(t; λ; TRUE)
```

Contoh: pesanan mendadak 3 per hari kerja 8 jam, jadi λ = 0,375 per jam (angka ilustrasi). Rata-rata jarak antar pesanan sekitar 2,7 jam. Peluang pesanan berikutnya datang dalam 1 jam sekitar 31%, dan peluang tidak ada pesanan selama 4 jam sekitar 22%.

Perhatikan bahwa rata-rata 2,7 jam tidak berarti pesanan datang teratur tiap 2,7 jam. Banyak jarak yang sangat pendek, diselingi beberapa jeda panjang. Itulah sebabnya kedatangan acak terasa "kadang sepi sekali, lalu serbuan". Perasaan itu benar dan tidak perlu dijelaskan dengan teori lain. Perhatikan juga satu satuan waktu: kalau t dalam jam, λ harus per jam.

## 3.10 Dua Alat Mutu yang Lahir dari Distribusi

### Pemeriksaan penerimaan: menolak atau menerima satu kiriman

Misalkan kamu menerima satu kiriman besar sumbu. Kamu memeriksa 20 buah acak, dan menerima kiriman kalau yang cacat paling banyak 1 (aturan dan angka ilustrasi). Ini disebut **acceptance sampling**. Binomial memberi tahu seberapa tajam aturan itu.

| Tingkat cacat sebenarnya | Peluang kiriman diterima |
|---|---|
| 1% | 98% |
| 2% | 94% |
| 5% | 74% |
| 10% | 39% |
| 20% | 7% |

Baca baris 10%: kiriman yang satu dari sepuluh sumbunya cacat masih lolos hampir 4 dari 10 kali. Baris 2%: kiriman yang bagus pun sesekali ditolak, sekitar 6%. Dua jenis kekeliruan ini selalu ada, dan akan kamu temui lagi dengan nama resmi di bab 5. Aturan bisa dipertajam dengan memeriksa lebih banyak, dengan biaya lebih besar. Sebelum memakai aturan pemeriksaan apa pun, hitung dulu tabel seperti ini. Banyak aturan "cek beberapa biji" yang ternyata hampir tidak menyaring apa pun.

### Batas kendali: kapan harus bertindak

Ingat dus berisi 100 batang dengan total rata-rata 5.000 gram dan SD 12 gram. Kalau proses normal, hampir semua dus (99,7%) berada dalam 3 SD:

```
Batas bawah = 5.000 - 3 x 12 = 4.964 gram
Batas atas  = 5.000 + 3 x 12 = 5.036 gram
```

Timbang tiap dus dan plot menurut urutan waktu. Titik di dalam batas dianggap variasi biasa, jadi jangan mengutak-atik setelan hanya karena satu dus lebih ringan 15 gram. Titik di luar batas layak diselidiki, karena peluangnya hanya sekitar 0,3% kalau tidak ada yang berubah. Grafik ini disebut **peta kendali** (control chart), gagasan yang dipelopori Walter Shewhart pada 1920-an. Pendalamannya ada di konsentrasi OPS.

Dua hal sering dikacaukan. Batas kendali berasal dari **perilaku proses**. Batas toleransi berasal dari **kebutuhan pelanggan**. Proses bisa terkendali tetapi tetap sering di luar toleransi, seperti contoh berat batang di 3.4.

Batas 3 SD juga tidak menangkap semua perubahan. Kalau rata-rata dus turun menjadi 4.950 gram, sebagian besar dus akan jatuh di bawah 4.964, sekitar 88%, sehingga cepat ketahuan. Pergeseran yang jauh lebih kecil bisa luput berkali-kali. Karena itu orang juga memperhatikan pola, misalnya banyak titik berturut-turut di satu sisi garis tengah.

## 3.11 Latihan Terbimbing

### Dari 12 angka ke satu keputusan stok

Ikuti urutan ini dengan spreadsheet. Data berikut adalah permintaan lilin polos selama 12 minggu biasa (angka ilustrasi terpisah).

| Minggu | Permintaan | Minggu | Permintaan |
|---|---|---|---|
| 1 | 1.850 | 7 | 1.650 |
| 2 | 2.100 | 8 | 2.050 |
| 3 | 1.720 | 9 | 2.400 |
| 4 | 2.300 | 10 | 1.900 |
| 5 | 1.980 | 11 | 1.780 |
| 6 | 2.250 | 12 | 2.020 |

**Langkah pertama: lihat urutannya.** Plot permintaan terhadap minggu. Di data ini angkanya naik turun tanpa arah yang jelas. Kalau terlihat terus menanjak, berhenti di sini, karena rata-rata 12 minggu akan terlalu rendah untuk minggu depan. Itu urusan peramalan di bab 8.

**Langkah kedua: ringkas.** =AVERAGE memberi 2.000, =MEDIAN juga 2.000, dan =STDEV.S memberi sekitar 235. Rata-rata dan median yang berdekatan adalah tanda awal bahwa datanya tidak terlalu miring.

**Langkah ketiga: periksa bentuk.** Rentang rata-rata ± 1 SD adalah 1.765 sampai 2.235. Ada 7 dari 12 minggu di dalamnya, atau 58%. Aturan normal menyebut sekitar 68%. Dengan 12 data, selisih satu atau dua minggu tidak berarti apa-apa. Kita belum bisa membuktikan datanya normal, hanya belum melihat alasan kuat untuk menolaknya.

**Langkah keempat: hitung.** Untuk tingkat layanan 95%:

```
Stok = 2.000 + 1,645 x 235 = sekitar 2.387 batang
```

**Langkah kelima: cocokkan dengan kenyataan.** Dari 12 minggu itu, hanya satu (2.400) yang melebihi 2.387. Kira-kira sejalan dengan 5%, walaupun 12 minggu terlalu sedikit untuk menguji angka sekecil itu.

**Terakhir, catat.** Tulis asumsi di samping angkanya: minggu biasa, tidak ada pelanggan besar baru, permintaan yang ditolak sudah tercatat, lead time satu minggu. Lalu tulis kapan angka ini dihitung ulang, misalnya setiap bulan. Angka stok tanpa asumsi tertulis akan terus dipakai lama setelah keadaannya berubah, dan tidak ada yang ingat asalnya.

### Pendekatan normal untuk binomial: berguna, tetapi tahu batasnya

Untuk n = 200 dan p = 5%, nilai harapannya 10 dan SD-nya sekitar 3,08. Berapa peluang lebih dari 15 cacat? Pendekatan normal dengan batas 15,5 (tambahan 0,5 disebut koreksi kontinuitas) memberi sekitar 3,7%, sedangkan hitungan binomial memberi sekitar 4,4%. Cukup dekat untuk gambaran cepat, tetapi di ekor selisih relatifnya terasa. Kalau spreadsheet ada di depanmu, pakai BINOM.DIST langsung. Nilai pendekatan normal adalah membuatmu bisa memperkirakan di luar kepala: rata-rata 10, SD sekitar 3, jadi 16 ke atas sekitar dua SD di atas rata-rata dan patut diperhatikan.

## 3.12 Studi Kasus

### Kasus 1: Toko yang merasa mutu menurun (fiktif, angka ilustrasi)

Toko Berkah membeli lilin dari Pelita Jaya dalam dus berisi 24. Selama ini mereka jarang mengeluh. Bulan ini, dari 40 dus, ada 3 dus dengan tiga cacat atau lebih. Pemilik toko berkata mutu menurun, dan Pak Hasan mulai menuduh parafin dari supplier baru.

Dina menghitung sebelum bereaksi. Dengan tingkat cacat 4%, peluang satu dus berisi 3 cacat atau lebih adalah 6,9%. Dari 40 dus, ramalannya 40 x 0,069 = sekitar 2,8 dus. Temuan 3 dus justru hampir persis ramalan.

Apakah berarti tidak ada masalah? Belum tentu. Dina mengajukan tiga pertanyaan lanjutan:

1. Apakah 4% masih angka yang benar, atau itu catatan lama? Kalau tingkat cacat sebenarnya sudah 8%, ramalannya berubah banyak.
2. Apakah ketiga dus itu berasal dari tanggal produksi yang sama? Kalau ya, itu gerombolan, dan sebab bersama layak dicari.
3. Apakah 3 cacat per dus memang bisa diterima pelanggan? Kalau tidak, proses yang "normal" pun tidak cukup baik.

Poin ketiga sering terlewat. Statistik bisa mengatakan bahwa sesuatu wajar menurut proses saat ini. Wajar tidak sama dengan memuaskan. Untuk mengurangi keluhan, tingkat cacatnya yang harus turun, atau ada pemeriksaan sebelum dus ditutup.

Dina memutuskan tidak mengganti supplier dulu, mulai mencatat cacat per tanggal produksi, dan mengganti lilin cacat toko tersebut. Keputusan itu murah, menjaga hubungan, dan menghasilkan data untuk keputusan berikutnya.

### Kasus 2: Motorola dan bahasa sigma

Motorola memperkenalkan program mutu yang disebut Six Sigma pada 1980-an, dan pendekatan itu kemudian dipakai luas, termasuk oleh General Electric pada 1990-an. Gagasan dasarnya memakai apa yang baru kamu pelajari: ukur variasi proses dalam satuan σ, lalu perkecil variasi sampai batas toleransi berada jauh dari rata-rata. Semakin banyak σ yang muat antara rata-rata dan batas, semakin jarang cacat.

Ada dua pelajaran untuk usaha kecil. Pertama, sasaran yang layak ditiru bukan angka "enam"-nya, melainkan kebiasaan mendefinisikan cacat, mengukur, dan mengurangi variasi. Pabrik lilin tidak butuh standar industri semikonduktor. Kedua, angka peluang di ekor yang sangat jauh sangat bergantung pada asumsi normal. Proses nyata bergeser dari waktu ke waktu dan punya kejutan yang tidak ada di kurva. Jangan percaya pada peluang "satu dalam sejuta" yang dihitung dari 50 data.

### Kasus 3: Merencanakan minggu menjelang hari raya (fiktif, angka ilustrasi)

Pak Hasan biasanya menyiapkan stok "dua kali lipat minggu biasa" menjelang hari raya. Tahun lalu ternyata habis. Dina mengumpulkan catatan beberapa musim dan memperkirakan permintaan minggu itu rata-rata 5.000 batang dengan SD 900. Minggu biasa rata-rata 2.000 dengan SD 300.

Untuk tingkat layanan 95%, minggu biasa butuh sekitar 2.493 batang, sedangkan minggu hari raya sekitar 6.480. Dua kali lipat dari stok minggu biasa (4.986) bahkan sedikit di bawah rata-rata permintaan hari raya, sehingga peluang kehabisan sekitar separuh. Yang naik bukan hanya rata-rata, tetapi juga ketidakpastiannya.

Dina tidak berhenti di angka. Lilin yang tidak terjual masih bisa dijual kemudian, tetapi mengikat uang dan tempat, dan kapasitas cetak per hari terbatas sehingga produksi harus dimulai lebih awal. SD 900 juga diperkirakan dari sedikit musim, jadi angkanya sendiri kurang pasti. Keputusannya: mulai produksi bertahap, catat pesanan awal dari toko langganan sebagai sinyal, dan sepakati tanggal terakhir untuk menambah produksi. Keputusan yang bisa disesuaikan di tengah jalan lebih aman daripada satu tebakan besar di awal.

### Kasus 4: Server yang "selalu jatuh di akhir bulan" (fiktif, angka ilustrasi)

Studio Kanvas mengalami rata-rata 2 gangguan layanan per bulan. Pada satu bulan terjadi 5 gangguan, tiga di antaranya pada minggu terakhir. Seorang anggota tim mengusulkan pindah penyedia hosting.

Dengan model Poisson berlaju 2, peluang 5 gangguan atau lebih dalam sebulan sekitar 5%. Itu jarang, tetapi dalam dua tahun kejadian seperti ini bisa diharapkan muncul sekitar sekali tanpa ada perubahan apa pun. Sebaliknya, syarat Poisson adalah kejadian independen. Kalau tiga gangguan minggu terakhir berasal dari satu rilis yang bermasalah, ketiganya pada dasarnya satu kejadian dengan tiga gejala, dan cara menghitungnya harus diubah.

Tim memutuskan menelusuri penyebab tiap gangguan sebelum berbicara soal pindah penyedia. Catatan yang diminta sederhana: waktu mulai, waktu pulih, penyebab yang diduga, dan perubahan terakhir sebelum kejadian. Hitungan peluang tidak menjawab "apa penyebabnya". Ia hanya membantu menentukan seberapa kaget kita seharusnya, supaya keputusan besar tidak diambil karena satu bulan yang buruk.

## 3.13 Menjelaskan Distribusi kepada Orang yang Tidak Belajar Statistik

Hasil bab ini baru berguna kalau bisa dipakai orang lain. Pak Hasan tidak perlu mendengar kata "Poisson" untuk memakai kesimpulannya, dan karyawan cetak tidak perlu tahu apa itu skor z. Yang mereka butuhkan adalah kalimat yang bisa ditindaklanjuti. Latih tiga cara berikut.

**Pakai frekuensi, bukan persentase.** "Kira-kira 7 dari 100 dus akan berisi tiga cacat atau lebih" lebih mudah dibayangkan daripada "peluangnya 6,9%". "Sekitar dua hari sebulan pesanan mendadak lebih dari lima" lebih jelas daripada "peluang 8,4%".

**Sebut akibat dan pilihannya.** Jangan berhenti di peluang. Misalnya: "Kalau stok 2.000, separuh minggu kita kurang. Kalau 2.500, hanya sekitar 1 dari 20 minggu, tetapi ada 500 batang yang menunggu di rak." Sekarang orang bisa ikut menimbang, karena yang dibandingkan adalah dua hal yang mereka rasakan sehari-hari.

**Sepakati aturan sebelum kejadian.** Contohnya: "Dus di luar 4.964 sampai 5.036 gram dibuka dan diperiksa. Dus di dalam rentang itu tidak perlu diutak-atik." Aturan yang dibuat saat kepala dingin mencegah dua perilaku yang sama-sama merugikan: mengabaikan sinyal nyata, dan mengubah setelan setiap kali ada angka yang sedikit berbeda.

Sebagai pemimpin, ada satu hal lagi. Ketika hasil buruk masih berada dalam variasi wajar, jangan mencari orang untuk disalahkan. Kalau sebuah proses secara alami menghasilkan beberapa dus jelek dari seratus, karyawan yang kebetulan bertugas pada hari itu tidak melakukan apa-apa yang berbeda. Perbaikan proses adalah tanggung jawab orang yang berwenang mengubah proses, yaitu pemilik dan manajer. Menegur karena kebetulan hanya mengajarkan orang menyembunyikan cacat, dan setelah itu datamu tidak bisa dipercaya lagi.

## 3.14 Kesalahan Umum

- **Menganggap rata-rata sebagai rencana.** Merencanakan stok atau kapasitas sebesar rata-rata berarti sekitar separuh waktu atau sebagian besar hari sibuk kamu kekurangan.
- **Memakai normal tanpa melihat data.** Selalu buat histogram dulu.
- **Menukar TRUE dan FALSE.** "Paling banyak 2" berbeda dari "tepat 2".
- **Lupa komplemen.** "Minimal 3" sama dengan 1 dikurangi "paling banyak 2", bukan 1 dikurangi "paling banyak 3".
- **Menjumlahkan SD langsung.** Yang dijumlahkan variansi, dan hanya kalau independen.
- **Mengabaikan gerombolan.** Cacat dari satu batch biasanya tidak independen.
- **Gambler's fallacy.** Setelah tiga hari sepi, hari keempat tidak "berutang" ramai kalau kejadiannya independen.
- **Menganggap hal jarang sebagai tidak mungkin.** Peluang 1% per hari berarti beberapa kali dalam setahun.
- **Presisi palsu.** Menulis peluang 4,779% dari data 30 pengamatan memberi kesan pasti yang tidak ada. Bab 4 membahas seberapa yakin kita pada angka input.

## Rangkuman

- Variabel acak adalah angka yang belum pasti. Distribusi menggambarkan kemungkinan nilainya.
- Nilai harapan adalah rata-rata jangka panjang. SD mengukur sebaran dan menentukan besar cadangan.
- Binomial untuk jumlah "ya" dari n percobaan independen dengan p tetap. E = n x p.
- Poisson untuk jumlah kejadian per rentang dengan laju stabil. Rata-rata sama dengan variansi.
- Normal simetris, ditentukan µ dan σ. Kira-kira 68%, 95%, 99,7% data ada dalam 1, 2, 3 SD.
- Skor z menyatakan jarak dari rata-rata dalam satuan SD.
- Memperkecil variasi sering lebih bernilai daripada menggeser rata-rata, dan punya nilai uang yang bisa dihitung.
- Stok pengaman = z x SD permintaan selama lead time, dengan asumsi yang harus diperiksa.
- Variansi hal independen dijumlahkan, sehingga SD total tumbuh sebesar akar n.
- Eksponensial menggambarkan jarak antar kejadian Poisson; seragam dan segitiga berguna saat data masih sangat sedikit.
- Batas kendali menggambarkan proses, batas toleransi menggambarkan kebutuhan pelanggan.
- Model adalah penyederhanaan. Periksa dengan data, terutama di ekornya.

## Glosarium

| Istilah | Arti singkat |
|---|---|
| Random variable | Variabel acak, angka hasil proses yang belum pasti |
| Probability distribution | Daftar atau kurva kemungkinan nilai beserta peluangnya |
| Discrete / continuous | Hasil mencacah / hasil mengukur |
| Expected value | Nilai harapan, rata-rata jangka panjang |
| Variance / standard deviation | Ukuran sebaran; SD adalah akar variansi |
| CDF | Peluang kurang dari atau sama dengan suatu nilai |
| Binomial | Distribusi jumlah "ya" dari n percobaan |
| Poisson | Distribusi jumlah kejadian per rentang |
| Normal | Distribusi kurva lonceng |
| z-score | Jarak dari rata-rata dalam satuan SD |
| Safety stock | Stok di atas rata-rata permintaan untuk menahan variasi |
| Service level | Peluang tidak kehabisan dalam satu siklus |
| Lead time | Waktu dari memesan atau memulai sampai barang tersedia |
| Reorder point | Level stok yang memicu pemesanan ulang |
| Risk pooling | Menggabungkan permintaan supaya variasi relatif mengecil |
| Uniform distribution | Semua nilai dalam rentang sama mungkin |
| Exponential distribution | Waktu antar kejadian acak berlaju tetap |
| Acceptance sampling | Menerima atau menolak kiriman dari pemeriksaan sampel |
| Control chart | Grafik menurut waktu dengan batas variasi wajar |

## Soal Latihan

### Bagian A: Konsep

1. Jelaskan beda variabel acak diskrit dan kontinu, masing-masing dengan contoh dari pabrik lilin.
2. Mengapa membuat 521 batang tidak cukup untuk "hampir pasti" mendapat 500 batang bagus kalau cacat 4%?
3. Sebutkan empat syarat binomial. Beri satu situasi pabrik yang melanggar salah satunya.
4. Catatan menunjukkan jumlah pesanan harian rata-rata 5 dengan variansi 20. Apa artinya untuk model Poisson, dan apa yang akan kamu periksa?
5. Mengapa SD total 100 batang bukan 100 kali SD satu batang?
6. Beri contoh data bisnismu yang kemungkinan besar tidak normal, dan jelaskan mengapa.

### Bagian B: Hitungan

Semua angka ilustrasi.

1. Tingkat cacat 8%. Diambil 10 batang. Hitung peluang tidak ada cacat, peluang paling banyak 1 cacat, peluang 2 cacat atau lebih, nilai harapan, dan SD.
2. Gangguan produksi rata-rata 2,5 kali per bulan (Poisson). Hitung peluang tidak ada gangguan, peluang paling banyak 2, dan peluang 5 atau lebih.
3. Waktu pendinginan satu batch berdistribusi normal, rata-rata 12 jam, SD 0,5 jam. Hitung peluang di bawah 11 jam, peluang antara 11 dan 13 jam, dan waktu yang cukup untuk 98% batch.
4. Permintaan mingguan normal, rata-rata 1.200, SD 200. Tentukan stok untuk tingkat layanan 95% bila lead time 1 minggu, lalu titik pesan ulang bila lead time 3 minggu.

### Bagian C: Kasus

**C1. "Dua mesin, satu keputusan."** Sebuah usaha lilin fiktif punya batas bawah berat 48 gram. Cara tuang A menghasilkan rata-rata 50,5 gram dengan SD 1,5. Cara tuang B menghasilkan rata-rata 49,8 gram dengan SD 0,7, tetapi butuh peralatan tambahan. Produksi 20.000 batang per bulan. Bandingkan persentase batang di bawah batas dan pemakaian bahan. Keputusan apa yang kamu ambil, dan informasi apa lagi yang kamu butuhkan?

**C2. "Janji respons."** Studio Kanvas ingin menjanjikan "semua tiket dijawab di hari yang sama". Tiket rata-rata 4 per hari, satu orang sanggup 6 per hari. Berapa kira-kira hari dalam 22 hari kerja janji itu terancam? Kalau menjelang peluncuran produk rata-rata naik menjadi 6 per hari, apa yang terjadi? Susun janji yang lebih jujur.

## Tugas Lapangan: Kenali Variasi di Usahamu

Alokasikan dua minggu. Tujuannya melihat variasi nyata, bukan mencari siapa yang salah. Jelaskan itu kepada ayahmu dan karyawan sebelum mulai.

### Langkah 1: Pilih tiga ukuran

Satu hasil mengukur (misalnya berat batang), satu hasil mencacah dari sejumlah tertentu (cacat per 24 batang), dan satu kejadian per hari (pesanan masuk).

### Langkah 2: Buat definisi

Tulis dengan jelas apa yang dihitung sebagai cacat, alat ukur yang dipakai, siapa yang mencatat, dan kapan. Tanpa definisi, dua orang akan menghasilkan dua data berbeda.

### Langkah 3: Kumpulkan

| Tanggal | Batch atau shift | Berat sampel (gram) | Diperiksa | Cacat | Pesanan masuk | Catatan kejadian |
|---|---|---|---|---|---|---|
| | | | | | | |

Target minimal: 50 batang ditimbang, 20 kali pemeriksaan cacat, 14 hari catatan pesanan.

### Langkah 4: Analisis

Buat histogram berat, hitung rata-rata dan SD, bandingkan dengan aturan 68-95. Hitung tingkat cacat dan bandingkan sebarannya dengan ramalan binomial. Bandingkan rata-rata dan variansi pesanan harian.

### Langkah 5: Satu keputusan

Tulis satu halaman: satu hal yang ternyata wajar, satu hal yang layak diselidiki, dan satu perubahan kecil yang akan dicoba. Tanyakan ayahmu: menurut beliau, apa penyebab variasi terbesar? Pengetahuan itu sering tidak tertulis di mana pun, dan inilah kesempatan merekamnya.

## Bacaan Lanjutan

- David R. Anderson dkk., *Statistics for Business and Economics*. Bab tentang distribusi probabilitas diskrit dan kontinu.
- Charles Wheelan, *Naked Statistics*. Intuisi tanpa banyak rumus.
- Sam L. Savage, *The Flaw of Averages*. Mengapa merencanakan dengan rata-rata sering menyesatkan.

Di bab 4 pertanyaannya berbalik. Di bab ini kita menganggap angka seperti p, µ, dan λ sudah diketahui. Kenyataannya angka itu harus diperkirakan dari sampel, dan perkiraan selalu punya ketidakpastian.
