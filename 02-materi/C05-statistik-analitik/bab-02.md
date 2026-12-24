# Bab 2. Probabilitas

> C05 Statistik & Analitik Bisnis. Melanjutkan Bab 1. Kamu perlu nyaman dengan pecahan, desimal, dan persentase. Siapkan kertas, karena sebagian besar soal di bab ini lebih mudah dikerjakan dengan menggambar tabel atau pohon.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan arti peluang dan tiga cara menetapkannya (klasik, frekuensi relatif, subjektif), beserta kelemahan masing-masing.
2. Memakai aturan komplemen, penjumlahan, dan perkalian dengan benar.
3. Membaca tabel dua arah untuk menghitung peluang gabungan, marjinal, dan bersyarat.
4. Membedakan P(A dengan syarat B) dari P(B dengan syarat A), kesalahan yang sangat sering dan mahal.
5. Menguji apakah dua kejadian saling bebas, dan mengenali kapan anggapan bebas berbahaya.
6. Memakai teorema Bayes untuk memperbarui keyakinan setelah ada bukti baru.
7. Menerapkan semuanya pada keputusan usaha: mutu, pemasok, prospek pelanggan, dan sistem penyaring otomatis.

## Cara Belajar Bab Ini

Perkirakan satu sampai dua minggu. Kunci bab ini ada di 2.4 dan 2.7. Setiap kali bertemu soal peluang, jangan langsung mencari rumus. Tuliskan dulu "dari 1.000 kasus, berapa yang ..." lalu isi tabelnya. Cara ini lambat di awal dan sangat cepat sesudahnya. Kalau jawaban intuisimu berbeda dari hasil tabel, berhenti dan cari di mana intuisinya tersandung. Di situlah belajarnya.

## 2.1 Mengapa Peluang Penting

Hampir semua keputusan usaha diambil sebelum hasilnya diketahui. Apakah pesanan ini akan dibayar? Apakah batch ini akan cacat? Apakah klien yang meminta demo akan menandatangani? Apakah pemasok akan tepat waktu menjelang musim ramai?

Kamu tidak bisa tahu pasti, tetapi kamu juga tidak sepenuhnya buta. **Probabilitas** (probability), atau peluang, adalah bahasa untuk menyatakan seberapa mungkin sesuatu terjadi dengan angka antara 0 dan 1 (atau 0% sampai 100%). Nol berarti mustahil, satu berarti pasti.

Bahasa ini membuat keyakinan bisa dibandingkan, diperiksa, dan diperbaiki. "Kayaknya klien ini jadi" tidak bisa diperiksa. "Peluangnya sekitar 60%" bisa: kumpulkan semua prospek yang kamu beri 60%, lalu lihat apakah kira-kira enam dari sepuluh memang jadi. Orang yang perkiraannya cocok dengan kenyataan disebut terkalibrasi dengan baik (well calibrated), dan kemampuan itu bisa dilatih.

Di bab 1 kamu merangkum data yang sudah terjadi. Peluang adalah jembatan ke hal yang belum terjadi dan belum diamati. Distribusi (bab 3), sampling (bab 4), pengujian hipotesis (bab 5), dan analisis keputusan (bab 9) semuanya berdiri di atas bab ini.

## 2.2 Kosakata Dasar

**Percobaan acak** (random experiment) adalah proses yang hasilnya belum pasti, misalnya memeriksa satu lilin atau menunggu satu pembayaran. **Ruang sampel** (sample space) adalah daftar semua hasil yang mungkin. **Kejadian** (event) adalah kumpulan hasil yang kamu minati.

Contoh: percobaan "melempar satu dadu" punya ruang sampel 1 sampai 6. Kejadian "genap" berisi 2, 4, dan 6.

Dua syarat ruang sampel yang baik: hasil-hasilnya **saling lepas** (mutually exclusive, tidak bisa terjadi bersamaan) dan **lengkap** (collectively exhaustive, pasti salah satu terjadi). Kalau kamu membagi status pesanan menjadi "tepat waktu", "terlambat", dan "dibatalkan", pastikan tidak ada pesanan yang masuk dua kategori dan tidak ada yang tertinggal. Total peluang semua hasil selalu 1.

### Tiga cara menetapkan peluang

**Klasik.** Kalau semua hasil sama mungkinnya, peluang = banyaknya hasil yang diinginkan dibagi banyaknya semua hasil. Peluang dadu genap = 3/6 = 0,5. Cocok untuk dadu dan undian, jarang cocok untuk usaha, karena hasil usaha hampir tidak pernah sama mungkinnya. "Pelanggan membayar" dan "tidak membayar" adalah dua hasil, tetapi peluangnya tidak otomatis 50:50.

**Frekuensi relatif.** Peluang diperkirakan dari proporsi kejadian di masa lalu. Kalau 18 dari 200 pengiriman terlambat (ilustrasi terpisah), perkiraan peluang terlambat 9%. Cara ini paling berguna untuk operasi, asalkan kondisi masa depan cukup mirip dengan masa lalu. Data musim sepi tidak otomatis berlaku untuk musim ramai.

**Subjektif.** Peluang berdasarkan penilaian orang yang paham, misalnya peluang sebuah proyek baru diterima pasar. Ini sah dan sering satu-satunya pilihan. Syaratnya: ditulis, diberi alasan, dan diperbarui ketika ada bukti.

Saat memakai frekuensi relatif, ingat bahwa data sedikit memberi perkiraan yang goyah. Satu keterlambatan dari lima pengiriman memberi 20%, tetapi satu kejadian tambahan bisa mengubahnya menjadi 40% atau lebih. Seberapa lebar ketidakpastiannya akan dihitung di bab 4.

## 2.3 Aturan Dasar

Kita menulis P(A) untuk peluang kejadian A.

### Aturan komplemen

**Komplemen** dari A adalah "A tidak terjadi".

```
P(bukan A) = 1 - P(A)
```

Kalau peluang kirim tepat waktu 0,91, peluang tidak tepat waktu 0,09. Aturan ini sangat berguna untuk soal berbunyi "setidaknya satu", seperti akan kamu lihat di bawah.

### Aturan penjumlahan: A atau B

```
P(A atau B) = P(A) + P(B) - P(A dan B)
```

Misalkan dari catatan pesanan (ilustrasi terpisah), 30% pesanan berasal dari toko grosir, 20% adalah warna khusus, dan 8% keduanya. Peluang sebuah pesanan grosir **atau** warna khusus (atau keduanya):

```
0,30 + 0,20 - 0,08 = 0,42
```

Kalau 8% tidak dikurangkan, pesanan yang memenuhi keduanya terhitung dua kali. Kalau A dan B saling lepas, P(A dan B) = 0 sehingga cukup dijumlahkan.

Perhatikan bahwa "atau" dalam peluang berarti "salah satu atau keduanya", berbeda dari "atau" sehari-hari yang sering berarti pilih satu.

### Aturan perkalian: A dan B

```
P(A dan B) = P(A) x P(B dengan syarat A)
```

Dibaca: peluang A terjadi, lalu peluang B terjadi mengingat A sudah terjadi. Misalkan peluang sebuah prospek setuju diajak bertemu 0,40, dan di antara yang bertemu, 0,25 menandatangani. Peluang satu prospek baru bertemu **dan** menandatangani = 0,40 x 0,25 = 0,10.

Ini cara kerja funnel penjualan dan pemasaran. Funnel empat tahap dengan peluang lolos 0,5, 0,4, 0,5, dan 0,3 menghasilkan 0,5 x 0,4 x 0,5 x 0,3 = 0,03. Tiga persen. Menaikkan satu tahap dari 0,3 ke 0,36 (naik 20% secara relatif) juga menaikkan hasil akhir 20%.

### Berantai dan "setidaknya satu"

Kalau tiga pengiriman masing-masing tepat waktu dengan peluang 0,9 dan saling tidak memengaruhi:

```
P(ketiganya tepat) = 0,9 x 0,9 x 0,9 = 0,729
P(setidaknya satu terlambat) = 1 - 0,729 = 0,271
```

Masing-masing tampak aman, tetapi gabungannya gagal lebih dari seperempat waktu. Inilah mengapa proses dengan banyak langkah yang "hampir selalu berhasil" bisa sering bermasalah.

Contoh lain: kalau tiap lilin punya peluang cacat 2% secara bebas, peluang satu dus isi 12 mengandung setidaknya satu cacat:

```
1 - 0,98^12 = 1 - 0,785 = 0,215
```

Sekitar satu dari lima dus. Toko pelanggan tidak merasakan "cacat 2%", mereka merasakan "dus kelima ada masalah lagi". Cara menghitung peluang tepat satu atau dua cacat memakai distribusi binomial di bab 3.

Dua peringatan. Pertama, hitungan ini mengandaikan cacat tiap lilin saling bebas. Kalau cacat biasanya muncul berkelompok karena satu adonan terlalu panas, angka 21,5% salah: lebih sedikit dus yang bermasalah, tetapi yang bermasalah bisa berisi banyak cacat. Kedua, angka 2% sendiri adalah perkiraan.

## 2.4 Tabel Dua Arah dan Peluang Bersyarat

**Tabel kontingensi** (contingency table) menyilangkan dua variabel kategorik. Ini alat paling praktis di seluruh bab.

Pelita Jaya memakai dua cetakan (angka ilustrasi terpisah). Dalam satu periode, 1.000 lilin diperiksa:

| Cetakan | Cacat | Baik | Total |
|---|---|---|---|
| Lama | 32 | 368 | 400 |
| Baru | 18 | 582 | 600 |
| Total | 50 | 950 | 1.000 |

Dari tabel ini ada tiga macam peluang.

**Marjinal** (marginal probability), hanya memakai total tepi. P(cacat) = 50 / 1.000 = 0,05. P(cetakan lama) = 400 / 1.000 = 0,40.

**Gabungan** (joint probability), dua hal sekaligus, dibagi total semua. P(lama dan cacat) = 32 / 1.000 = 0,032.

**Bersyarat** (conditional probability), pembaginya dipersempit ke kelompok yang diketahui. Ditulis P(cacat | lama), dibaca "peluang cacat jika diketahui dari cetakan lama".

```
P(cacat | lama) = 32 / 400 = 0,08
P(cacat | baru) = 18 / 600 = 0,03
```

Rumus umumnya:

```
P(A | B) = P(A dan B) / P(B)
```

Lilin dari cetakan lama cacat dengan peluang 8%, dari cetakan baru 3%. Ini informasi yang bisa ditindaklanjuti.

### Jangan balik syaratnya

Sekarang pertanyaan lain: kalau kamu menemukan lilin cacat, berapa peluang ia dari cetakan lama?

```
P(lama | cacat) = 32 / 50 = 0,64
```

P(cacat | lama) = 8% dan P(lama | cacat) = 64% adalah dua pertanyaan berbeda dengan pembagi berbeda. Kekeliruan membaliknya kadang disebut **confusion of the inverse**. Contoh di luar pabrik: "sebagian besar klien yang akhirnya membeli pernah meminta demo" tidak sama dengan "sebagian besar peminta demo akhirnya membeli".

Cara menghindarinya: setiap melihat persentase, tanyakan "persen **dari apa**?" Pembagi adalah segalanya.

### Membaca tabel dengan hati-hati

Apakah cetakan lama penyebab cacat? Tabel menunjukkan hubungan, belum sebab. Bisa jadi cetakan lama lebih sering dipakai pekerja baru, atau dipakai untuk warna yang lebih sulit, atau pada sore hari ketika ruangan panas. Sebelum membuang cetakan, periksa apakah pembagian kerja, warna, dan jamnya sebanding. Kausalitas dibahas di bab 10, dan cara mengujinya dengan sengaja di bab 6.

### Simpson's paradox

Hubungan bisa berbalik ketika data dipecah. Contoh ilustrasi terpisah: dua tenaga penjual menangani prospek kecil dan besar.

| Penjual | Prospek kecil: jadi / total | Prospek besar: jadi / total | Gabungan |
|---|---|---|---|
| Rani | 18 / 20 (90%) | 24 / 80 (30%) | 42 / 100 (42%) |
| Bimo | 64 / 80 (80%) | 4 / 20 (20%) | 68 / 100 (68%) |

Rani lebih tinggi di prospek kecil **dan** di prospek besar, tetapi lebih rendah secara gabungan. Penyebabnya, Rani kebanyakan menangani prospek besar yang memang sulit. Menilai keduanya dari angka gabungan akan tidak adil. Gejala ini disebut **Simpson's paradox**. Sebelum membandingkan orang, pemasok, atau produk, periksa apakah campuran kasusnya sebanding.

## 2.5 Kejadian Bebas

A dan B **saling bebas** (independent) kalau mengetahui B terjadi tidak mengubah peluang A.

```
P(A | B) = P(A)
atau setara: P(A dan B) = P(A) x P(B)
```

Pada tabel cetakan: P(cacat) = 5%, sedangkan P(cacat | lama) = 8%. Tidak sama, jadi "cacat" dan "cetakan lama" **tidak** bebas menurut data ini. Untuk data nyata, angka hampir tidak pernah sama persis, sehingga perlu dinilai apakah selisihnya lebih besar daripada yang wajar karena kebetulan. Itu pekerjaan bab 5.

### Bebas berbeda dari saling lepas

Ini sering tertukar. Kalau A dan B saling lepas (tidak bisa bersamaan) dan keduanya berpeluang lebih dari nol, maka mereka justru **tidak** bebas: begitu kamu tahu A terjadi, peluang B menjadi nol.

### Bahaya mengandaikan bebas

Misalkan dua pemasok parafin masing-masing terlambat dengan peluang 10%. Kalau keduanya bebas, peluang keduanya terlambat bersamaan hanya 1%. Kalau keduanya mengambil dari importir yang sama atau lewat pelabuhan yang sama, keterlambatan mereka cenderung datang bersamaan. Peluang gabungannya bisa mendekati 10%, sepuluh kali lipat dari perkiraan. Punya dua pemasok belum tentu berarti punya cadangan. Tanyakan: apa yang bisa membuat keduanya gagal sekaligus?

Hal yang sama berlaku untuk software: dua server cadangan di penyedia dan wilayah yang sama, atau dua sumber pendapatan yang bergantung pada satu platform media.

### Gambler's fallacy dan hukum bilangan besar

Setelah lima lemparan koin berturut-turut keluar angka, apakah gambar "sudah waktunya"? Tidak. Koin tidak punya ingatan. Lemparan berikutnya tetap 50%. Keyakinan bahwa hasil harus "menyeimbangkan diri" dalam jangka pendek disebut **gambler's fallacy**.

**Hukum bilangan besar** (law of large numbers) berkata bahwa proporsi hasil cenderung mendekati peluang sebenarnya ketika percobaan sangat banyak. Ia bekerja dengan menenggelamkan penyimpangan awal di antara banyak percobaan baru, bukan dengan membalasnya.

Implikasinya untuk usaha: proporsi dari angka kecil sangat bergejolak. Toko atau minggu dengan sedikit transaksi akan lebih sering tampak sebagai "terbaik" atau "terburuk", semata karena sedikit data.

Gejala terkait adalah **regresi ke rata-rata** (regression to the mean): setelah hasil yang luar biasa buruk, hasil berikutnya cenderung lebih baik walau tidak ada tindakan apa pun. Kalau kamu menegur tim tepat setelah minggu terburuk, lalu minggu depan membaik, jangan buru-buru menyimpulkan teguran itu yang bekerja.

## 2.6 Peluang Total dan Diagram Pohon

Sering kali peluang sebuah hasil bergantung pada jalur yang dilewati. **Diagram pohon** (tree diagram) menggambar jalur itu. Kalikan sepanjang cabang, jumlahkan antar cabang yang menuju hasil yang sama.

Contoh (ilustrasi terpisah): 70% parafin datang dari pemasok A dengan tingkat batch bermasalah 2%, dan 30% dari pemasok B dengan 6%.

```
Batch
|-- A (0,70)
|     |-- bermasalah (0,02)  -> 0,70 x 0,02 = 0,014
|     |-- baik       (0,98)  -> 0,70 x 0,98 = 0,686
|-- B (0,30)
      |-- bermasalah (0,06)  -> 0,30 x 0,06 = 0,018
      |-- baik       (0,94)  -> 0,30 x 0,94 = 0,282
```

Peluang sebuah batch bermasalah:

```
P(bermasalah) = 0,014 + 0,018 = 0,032
```

Ini disebut **hukum peluang total** (law of total probability): peluang hasil adalah rata-rata tertimbang peluang bersyaratnya, dengan bobot peluang tiap jalur. Kamu sudah mengenal rata-rata tertimbang di bab 1.

Periksa: keempat ujung pohon (0,014 + 0,686 + 0,018 + 0,282) berjumlah 1.

## 2.7 Teorema Bayes

Lanjutkan contoh di atas. Sebuah batch ternyata bermasalah. Dari pemasok mana?

Sebelum tahu hasilnya, peluang batch dari B adalah 30%. Setelah tahu bermasalah:

```
P(B | bermasalah) = 0,018 / 0,032 = 0,5625
```

Sekitar 56%. Walaupun B hanya memasok 30%, ia menyumbang lebih dari setengah masalah.

Inilah **teorema Bayes** (Bayes' theorem): cara memperbarui keyakinan setelah melihat bukti.

```
P(H | E) = P(E | H) x P(H) / P(E)
```

- H adalah hipotesis (batch dari pemasok B).
- E adalah bukti (batch bermasalah).
- P(H) adalah **prior**, keyakinan sebelum melihat bukti.
- P(E | H) adalah **likelihood**, seberapa mungkin bukti muncul kalau hipotesis benar.
- P(H | E) adalah **posterior**, keyakinan sesudah melihat bukti.
- P(E) dihitung dengan hukum peluang total.

### Contoh yang mengejutkan: alat pemeriksa mutu

Contoh ini layak dikerjakan pelan-pelan. Sebuah usaha mempertimbangkan pemeriksaan otomatis dengan kamera untuk lilin retak (angka ilustrasi terpisah):

- 3% lilin memang cacat (prior).
- Kalau cacat, alat menandainya dengan peluang 90% (disebut **sensitivity**).
- Kalau baik, alat keliru menandainya dengan peluang 8% (**false positive rate**). Artinya **specificity**, yaitu peluang lilin baik dinyatakan baik, adalah 92%.

Sebuah lilin ditandai. Berapa peluang ia benar-benar cacat? Banyak orang menjawab sekitar 90%. Hitung dengan 10.000 lilin:

| | Ditandai | Tidak ditandai | Total |
|---|---|---|---|
| Cacat | 270 | 30 | 300 |
| Baik | 776 | 8.924 | 9.700 |
| Total | 1.046 | 8.954 | 10.000 |

```
P(cacat | ditandai) = 270 / 1.046 = 0,258
```

Hanya sekitar 26%. Tiga dari empat lilin yang ditandai sebenarnya baik. Alatnya tidak rusak. Lilin baik jauh lebih banyak daripada lilin cacat, sehingga 8% dari kelompok besar itu mengalahkan 90% dari kelompok kecil. Mengabaikan prior seperti ini disebut **base rate neglect**.

Tetapi lihat kolom sebelahnya. Dari 8.954 lilin yang tidak ditandai, hanya 30 yang cacat, sekitar 0,3%. Jadi alat ini sangat berguna untuk **meloloskan**, dan kurang layak untuk **membuang**. Keputusan operasionalnya: lilin yang ditandai diperiksa ulang oleh manusia, tidak langsung dilelehkan.

### Bukti kedua

Kalau lilin yang ditandai diperiksa lagi oleh pemeriksa kedua dengan kemampuan yang sama (90% dan 8%) dan hasilnya tidak bergantung pada pemeriksaan pertama, posterior pertama menjadi prior baru. Dari 1.046 lilin yang ditandai, 270 cacat dan 776 baik:

| | Ditandai lagi |
|---|---|
| Cacat: 270 x 0,90 | 243 |
| Baik: 776 x 0,08 | 62 |

```
P(cacat | dua kali ditandai) = 243 / (243 + 62) = 0,80
```

Naik dari 26% ke sekitar 80%. Syarat "tidak bergantung" penting. Kalau pemeriksa kedua memakai kamera dan pencahayaan yang sama, pantulan yang menipu pertama kali akan menipu lagi, dan bukti kedua hampir tidak menambah apa-apa.

### Bentuk odds (opsional, berguna untuk hitung cepat)

**Odds** adalah peluang terjadi dibagi peluang tidak terjadi. Bayes bisa ditulis:

```
posterior odds = prior odds x likelihood ratio
likelihood ratio = P(E | H) / P(E | bukan H)
```

Pada contoh kamera: prior odds 3 : 97, sekitar 0,031. Likelihood ratio 0,90 / 0,08 = 11,25. Posterior odds 0,031 x 11,25 = 0,35, atau peluang 0,35 / 1,35 = 26%. Angka likelihood ratio menunjukkan kekuatan sebuah bukti: mendekati 1 berarti bukti itu hampir tidak berguna.

## 2.8 Penerapan di Usahamu

### Mutu dan pemasok

Catat batch, pemasok, cetakan, pekerja, dan hasil pemeriksaan. Dengan tabel dua arah kamu bisa menghitung tingkat cacat bersyarat per faktor. Mulai dengan pertanyaan "di kelompok mana tingkat cacatnya berbeda jauh?", lalu periksa campuran kasusnya sebelum menyalahkan pemasok atau orang.

### Kredit pelanggan

Dari catatan piutang, hitung proporsi tagihan yang dibayar lewat tempo, bersyarat pada jenis pelanggan atau besar pesanan. Hasilnya bisa menjadi dasar aturan uang muka. Jaga agar aturan tetap adil dan alasannya bisa dijelaskan. Dampak piutang pada arus kas sudah kamu lihat di C01.

### Menyaring prospek di Studio Kanvas (fiktif, angka ilustrasi terpisah)

Dari 200 prospek terakhir, 40 menjadi klien. Di antara 40 klien, 30 pernah meminta demo. Di antara 160 yang batal, 32 meminta demo.

| | Minta demo | Tidak | Total |
|---|---|---|---|
| Jadi klien | 30 | 10 | 40 |
| Tidak jadi | 32 | 128 | 160 |
| Total | 62 | 138 | 200 |

```
P(klien) = 40 / 200 = 20%
P(klien | minta demo) = 30 / 62 = 48%
P(klien | tidak minta demo) = 10 / 138 = 7%
```

Permintaan demo adalah sinyal yang kuat. Tim sebaiknya menindaklanjuti peminta demo lebih dulu. Hati-hati pada satu hal: data ini tidak berkata bahwa **memaksa** prospek ikut demo akan menaikkan peluang jadi klien. Orang yang meminta demo mungkin sudah lebih berminat sejak awal.

### Sistem penyaring dan AI

Filter spam, deteksi penipuan, moderasi konten, dan penilai otomatis berbasis AI semuanya mirip alat pemeriksa mutu di 2.7. Saat menilai tawaran seperti itu, jangan berhenti di "akurasi 95%". Tanyakan:

1. Seberapa sering hal yang dicari memang muncul di data kita (base rate)?
2. Berapa sensitivity dan false positive rate-nya, diukur pada data yang mirip punya kita?
3. Apa biaya tiap jenis kesalahan, dan siapa yang menanggungnya?
4. Apa yang terjadi setelah sesuatu ditandai: otomatis ditolak, atau diperiksa manusia?

Kalau kasus yang dicari hanya 1 dari 1.000, sistem yang selalu menjawab "tidak ada" akurat 99,9% dan sama sekali tidak berguna. Kemampuan dan harga model AI berubah cepat, jadi untuk angka kinerja atau biaya produk tertentu, cek yang terbaru dan uji sendiri pada datamu.

### Peluang dan keputusan

Peluang saja belum memutuskan apa-apa. Peluang 10% kebakaran dan 10% pesanan terlambat punya konsekuensi sangat berbeda. Keputusan menggabungkan peluang dengan nilai hasilnya, yang disebut **expected value**. Contoh singkat: peluang 26% lilin yang ditandai memang cacat membuat "buang semua yang ditandai" berarti membuang hampir tiga lilin baik untuk tiap satu lilin cacat. Apakah itu sepadan bergantung pada biaya lilin dibanding biaya keluhan pelanggan. Cara menghitungnya secara sistematis ada di bab 9.

### Menghitung keandalan sebuah proses

Aturan perkalian dan komplemen bisa dipakai untuk memetakan titik lemah operasi. Misalkan satu pesanan lilin hanya terkirim tepat waktu kalau tiga hal berhasil: bahan tersedia (0,95), produksi selesai sesuai rencana (0,90), dan pengiriman tersedia (0,98). Angka ini ilustrasi terpisah, dan untuk sementara dianggap saling bebas.

```
P(tepat waktu) = 0,95 x 0,90 x 0,98 = 0,838
```

Sekitar 84%, lebih rendah daripada angka terlemah di antara ketiganya. Di mana perbaikan paling berarti? Kalau produksi dinaikkan menjadi 0,95, hasilnya 0,884, naik sekitar 4,7 poin. Kalau pengiriman dinaikkan menjadi 1, hasilnya hanya 0,855. Perbaiki dulu mata rantai yang paling lemah, sambil mempertimbangkan biayanya.

Cadangan bekerja sebaliknya. Kalau ada dua jalur pengiriman, masing-masing berhasil 0,9 dan benar-benar bebas, proses gagal hanya bila keduanya gagal:

```
P(minimal satu berhasil) = 1 - 0,1 x 0,1 = 0,99
```

Ingat peringatan di 2.5: hujan deras yang menutup jalan akan menggagalkan dua kurir sekaligus, sehingga angka 99% terlalu optimistis.

### Melatih perkiraan subjektif

Banyak keputusanmu tidak punya data historis: apakah klien ini memperpanjang kontrak, apakah format konten baru diterima. Perkiraan tetap bisa dibuat lebih disiplin dengan **jurnal prediksi**.

| Tanggal | Prediksi yang bisa diperiksa | Peluang | Alasan | Tenggat | Hasil |
|---|---|---|---|---|---|
| 1 Maret | Klien X menandatangani proposal | 60% | Sudah minta demo, anggaran belum jelas | 31 Maret | |
| 1 Maret | Parafin pesanan ini tiba dalam 10 hari | 80% | Tiga kiriman terakhir tepat | 11 Maret | |

Aturannya empat. Prediksi harus bisa dinilai benar atau salah tanpa debat. Angka ditulis sebelum hasil diketahui. Alasan dicatat singkat. Penilaian dilakukan berkala, dengan mengelompokkan semua prediksi 60%, semua 80%, dan seterusnya.

Kalau prediksi 80%-mu ternyata hanya benar separuh waktu, kamu terlalu percaya diri. Kalau prediksi 60% hampir selalu benar, kamu terlalu hati-hati. Butuh puluhan prediksi sebelum pola ini bisa dibaca. Di tim, minta tiap orang menulis angkanya sendiri dulu sebelum berdiskusi, supaya angka orang paling senior tidak menarik semua yang lain. Selisih yang besar antar orang adalah bahan diskusi yang berharga: biasanya salah satu tahu sesuatu yang lain tidak tahu.

### Kalimat persentase yang perlu kamu terjemahkan

Latih diri menerjemahkan klaim menjadi notasi, karena di situ pembaginya terlihat.

| Kalimat | Artinya | Pembaginya |
|---|---|---|
| "20% pesanan grosir terlambat" | P(terlambat dengan syarat grosir) | Semua pesanan grosir |
| "20% keterlambatan berasal dari grosir" | P(grosir dengan syarat terlambat) | Semua pesanan terlambat |
| "20% pesanan adalah grosir yang terlambat" | P(grosir dan terlambat) | Semua pesanan |

Tiga kalimat ini memakai angka dan kata yang hampir sama, tetapi menggambarkan tiga keadaan usaha yang sangat berbeda. Saat menerima laporan dari tim, minta mereka menuliskan jumlah mentahnya, misalnya "6 dari 30 pesanan grosir", bukan hanya persentasenya.

Dengan cara yang sama, waspadai **risiko relatif** tanpa angka dasar. "Cetakan baru menurunkan cacat 50%" bisa berarti dari 8% ke 4%, yang menghemat 4 lilin per 100, atau dari 0,2% ke 0,1%, yang menghemat 1 lilin per 1.000. Keputusan membeli cetakan bergantung pada selisih mutlaknya.

### Latihan terpandu: uang muka dan pembatalan

Kerjakan contoh ini sebelum melihat jawabannya. Catatan 400 pesanan (angka ilustrasi terpisah) menunjukkan bahwa 250 pesanan memakai uang muka dan 150 tidak. Dari yang memakai uang muka, 10 dibatalkan. Dari yang tidak, 30 dibatalkan.

Pertanyaannya: berapa peluang sebuah pesanan dibatalkan? Berapa peluang batal jika ada uang muka, dan jika tidak ada? Kalau sebuah pesanan batal, berapa peluang ia pesanan tanpa uang muka? Apakah pembatalan bebas dari uang muka?

Langkah 1, isi tabel.

| | Batal | Tidak batal | Total |
|---|---|---|---|
| Dengan uang muka | 10 | 240 | 250 |
| Tanpa uang muka | 30 | 120 | 150 |
| Total | 40 | 360 | 400 |

Langkah 2, peluang marjinal: P(batal) = 40 / 400 = 10%.

Langkah 3, peluang bersyarat: P(batal | uang muka) = 10 / 250 = 4%, sedangkan P(batal | tanpa uang muka) = 30 / 150 = 20%.

Langkah 4, balik pertanyaannya dengan pembagi yang benar: P(tanpa uang muka | batal) = 30 / 40 = 75%.

Langkah 5, periksa kebebasan: 4% dan 20% berbeda jauh dari 10%, jadi menurut catatan ini keduanya tidak bebas.

Langkah 6, tafsirkan. Menggoda untuk berkata "wajibkan uang muka, maka pembatalan turun dari 20% menjadi 4%". Data ini belum menjamin itu. Pelanggan lama yang dipercaya mungkin justru dibebaskan dari uang muka, atau pelanggan yang memang serius lebih mau membayar di depan. Kewajiban uang muka juga bisa membuat sebagian calon pembeli tidak jadi memesan, dan mereka tidak akan muncul di tabel pembatalan. Uji coba yang wajar adalah menerapkannya pada pesanan baru dari satu kelompok pelanggan, lalu memantau pembatalan **dan** jumlah pesanan masuk.

### Tiga hipotesis sekaligus

Teorema Bayes tidak terbatas pada dua kemungkinan. Misalkan sebuah pesanan klien Studio Kanvas terlambat dibayar, dan kamu punya tiga penjelasan (angka ilustrasi terpisah, hanya untuk latihan). Sebelum menelepon, perkiraanmu: lupa 70%, kesulitan kas 20%, tidak puas dengan hasil 10%. Lalu klien tidak membalas dua pesan. Menurut penilaianmu, peluang tidak membalas adalah 20% kalau mereka sekadar lupa, 60% kalau kasnya sulit, dan 80% kalau tidak puas.

| Penjelasan | Prior | P(tidak membalas, jika benar) | Prior x likelihood | Posterior |
|---|---|---|---|---|
| Lupa | 0,70 | 0,20 | 0,14 | 41% |
| Kesulitan kas | 0,20 | 0,60 | 0,12 | 35% |
| Tidak puas | 0,10 | 0,80 | 0,08 | 24% |
| Jumlah | 1,00 | | 0,34 | 100% |

Posterior diperoleh dengan membagi tiap hasil kali dengan jumlahnya, 0,34. "Lupa" masih paling mungkin, tetapi tidak lagi dominan. Gabungan dua penjelasan yang serius sekarang sekitar 59%, sehingga mengirim pengingat otomatis ketiga kurang tepat. Lebih baik menelepon dan bertanya.

Angka-angka ini subjektif, jadi hasilnya hanya sebaik tebakanmu. Manfaatnya ada pada disiplinnya: kamu dipaksa menyebut semua penjelasan, memberi bobot awal, dan bertanya seberapa cocok bukti dengan **masing-masing** penjelasan, bukan hanya dengan penjelasan favoritmu. Bukti yang sama-sama mungkin muncul di semua penjelasan tidak mengubah apa pun.

## 2.9 Studi Kasus

### Kasus 1: Sally Clark, ketika peluang salah dipakai

Sally Clark, seorang pengacara di Inggris, dinyatakan bersalah pada 1999 atas kematian dua bayinya. Salah satu bukti yang disampaikan saksi ahli adalah bahwa peluang dua kematian mendadak bayi dalam satu keluarga seperti itu sekitar 1 banding 73 juta. Royal Statistical Society kemudian menyatakan keprihatinan atas angka tersebut. Putusan itu dibatalkan pada banding tahun 2003.

Ada dua kesalahan yang relevan untukmu. Pertama, angka 73 juta diperoleh dengan mengkuadratkan peluang satu kejadian, seolah kedua kematian saling bebas. Padahal faktor genetik atau lingkungan dalam satu keluarga bisa membuat keduanya berkaitan. Kedua, angka itu mudah dibaca sebagai "peluang terdakwa tidak bersalah". Itu membalik syarat. Peluang dua kematian alami memang kecil, tetapi peluang dua pembunuhan oleh ibu juga sangat kecil. Yang seharusnya dibandingkan adalah penjelasan-penjelasan tersebut satu sama lain, mengingat dua kematian sudah terjadi.

Dalam usaha taruhannya tidak seberat itu, tetapi polanya sama: "kecil sekali peluang ini terjadi kebetulan, jadi pasti ada yang curang". Sebelum menuduh, bandingkan peluang penjelasan lain.

### Kasus 2: Monty Hall

Ada tiga pintu, satu berisi hadiah. Kamu memilih satu. Pembawa acara, yang **tahu** letak hadiah, membuka satu pintu lain yang kosong, lalu menawarimu pindah. Haruskah pindah?

Ya. Peluang pilihan awalmu benar adalah 1/3. Kalau benar, pindah membuatmu kalah. Kalau salah (peluang 2/3), pembawa acara terpaksa membuka satu-satunya pintu kosong yang lain, sehingga pindah membuatmu menang. Jadi pindah menang dengan peluang 2/3.

Kuncinya, pembawa acara tidak membuka pintu secara acak. Arti sebuah bukti bergantung pada **proses yang menghasilkannya**. Testimoni yang dipilih penjual, studi kasus di brosur vendor, dan contoh sukses di seminar juga tidak dipilih secara acak.

### Kasus 3: Pesanan hari raya (fiktif, angka ilustrasi terpisah)

Sebulan sebelum musim ramai, Dina memperkirakan peluang permintaan tinggi 60% berdasarkan pengalaman ayahnya. Catatan dua puluh musim yang sudah disusun menunjukkan: pada musim yang ternyata ramai, toko mitra memesan lebih awal pada 75% kejadian. Pada musim yang ternyata biasa, pesanan awal terjadi pada 25% kejadian. Tahun ini pesanan awal sudah masuk.

Dari 100 musim serupa: 60 ramai, 45 di antaranya ada pesanan awal. 40 biasa, 10 di antaranya ada pesanan awal.

```
P(ramai | pesanan awal) = 45 / (45 + 10) = 0,82
```

Keyakinan naik dari 60% ke sekitar 82%. Itu cukup untuk menambah pembelian bahan, tetapi masih menyisakan hampir satu dari lima kemungkinan musim biasa. Keputusan yang bijak misalnya membeli bahan bertahap, bukan sekaligus. Perlu diakui, dengan hanya dua puluh musim, angka 75% dan 25% sendiri masih kasar. Coba hitung ulang dengan 65% dan 35% untuk melihat seberapa sensitif kesimpulannya: hasilnya 39 / 53 atau sekitar 74%.

### Kasus 4: Dua penyebab, satu lilin retak (fiktif, angka ilustrasi terpisah)

Pelita Jaya menerima keluhan lilin retak. Pak Hasan yakin penyebabnya pendinginan yang terlalu cepat di malam hari. Dari catatan, 25% batch didinginkan malam hari. Batch malam retak pada 12% kejadian, batch siang pada 4% kejadian.

```
P(retak) = 0,25 x 0,12 + 0,75 x 0,04 = 0,03 + 0,03 = 0,06
P(malam | retak) = 0,03 / 0,06 = 0,50
```

Pak Hasan ada benarnya: risiko batch malam tiga kali batch siang. Tetapi separuh batch retak tetap berasal dari siang hari, karena batch siang jauh lebih banyak. Menghentikan produksi malam paling banyak menurunkan tingkat retak dari 6% menuju 4%, itu pun kalau malam memang penyebabnya dan bukan hal lain yang kebetulan terjadi pada malam hari, misalnya jenis lilin yang berbeda. Tindakan yang masuk akal adalah mencatat jenis lilin dan suhu ruang, lalu mencoba memperlambat pendinginan pada sebagian batch malam sambil membandingkan hasilnya. Cara merancang percobaan seperti itu ada di bab 6.

### Membawa peluang ke rapat

Cara menyampaikan peluang menentukan apakah ia dipakai atau disalahpahami. Empat kebiasaan berikut membantu.

**Pakai frekuensi alami.** "Dari 100 lilin yang ditandai, kira-kira 26 benar cacat" jauh lebih mudah dipahami daripada "posterior 0,258". Ini berlaku untuk karyawan produksi, anggota keluarga, dan klien.

**Sebutkan kejadian dan rentang waktunya.** "Peluang terlambat 10%" belum jelas: per pengiriman, per minggu, atau sepanjang musim? Peluang 10% per pengiriman, dengan dua puluh pengiriman yang saling bebas, berarti peluang setidaknya satu keterlambatan sekitar 88%.

**Pisahkan peluang dari dampak.** Buat dua kolom: seberapa mungkin, dan seberapa parah. Kejadian jarang yang dampaknya menghancurkan, seperti kebakaran di tempat produksi lilin, tetap perlu pencegahan walaupun peluangnya kecil. Peluang kecil bukan alasan untuk tidak memeriksa kompor, penyimpanan bahan, dan alat pemadam.

**Tulis asal angkanya.** Tandai apakah berasal dari catatan (sebut berapa kasus), dari penilaian orang (sebut siapa), atau dari sumber luar (cek yang terbaru dan cek apakah konteksnya sama dengan usahamu).

Contoh catatan singkat untuk rapat: "Pengiriman pemasok B terlambat 3 dari 12 kali sejak Januari (ilustrasi). Data masih sedikit. Kalau pemesanan musim ramai dilakukan seminggu lebih awal, keterlambatan sebesar yang pernah terjadi masih tertampung. Biayanya modal tertahan di stok lebih lama. Usul: pesan lebih awal musim ini, catat tanggal janji dan tanggal tiba, tinjau lagi setelah musim selesai."

Perhatikan bahwa catatan itu memuat jumlah mentah, mengakui keterbatasan, menghubungkan peluang dengan tindakan beserta biayanya, dan menetapkan kapan diperiksa ulang. Kamu tidak perlu angka yang sempurna untuk membuat keputusan yang lebih baik daripada tebakan yang tidak pernah ditulis.

### Ketika peluangnya belum bisa dipercaya

Kadang jawaban yang jujur adalah "belum tahu". Kalau sebuah hasil baru diamati tiga kali, atau prosesnya baru saja diubah (cetakan baru, pemasok baru, karyawan baru), proporsi lama tidak lagi menggambarkan keadaan sekarang. Dalam situasi itu, pakai tiga langkah. Pertama, buat rentang, misalnya peluang cacat antara 2% dan 10%, bukan satu angka. Kedua, hitung keputusanmu pada kedua ujung rentang. Kalau keputusannya sama, kamu tidak perlu angka yang lebih teliti. Kalau berbeda, itulah tanda bahwa data tambahan layak dikumpulkan. Ketiga, pilih tindakan yang mudah dibatalkan selagi data masih sedikit, misalnya memesan bahan dalam jumlah kecil dulu atau menguji proses baru pada sebagian batch.

Cara berpikir ini menjaga peluang tetap menjadi alat bantu. Angka dengan dua desimal yang berasal dari tiga pengamatan tidak lebih berguna daripada pengakuan terbuka bahwa datanya belum cukup.

Setelah data bertambah, perbarui angkanya dan catat tanggal pembaruan. Peluang yang tertulis tahun lalu belum tentu masih berlaku hari ini. Jadikan pemeriksaan itu bagian dari tinjauan bulanan yang sama dengan ringkasan data di bab 1, sehingga tim tidak perlu membuat rapat baru hanya untuk membahas angka peluang, dan keputusan lama bisa ditinjau bersama alasannya.

## 2.10 Kesalahan Umum

- **Membalik syarat**: menyamakan P(A | B) dengan P(B | A).
- **Mengabaikan base rate** saat menilai hasil tes, alarm, atau penyaring.
- **Menganggap bebas tanpa alasan**, lalu mengalikan peluang yang sebenarnya berkaitan.
- **Menyamakan saling lepas dengan saling bebas.**
- **Menjumlahkan peluang yang tumpang tindih** tanpa mengurangi irisannya.
- **Percaya "sudah waktunya"** setelah serangkaian hasil.
- **Membaca perbaikan setelah hasil buruk sebagai bukti tindakan berhasil**, padahal bisa regresi ke rata-rata.
- **Menganggap dua hasil pasti berpeluang 50:50.**
- **Menulis peluang subjektif seperti fakta.** Catat sebagai perkiraan, beri alasan, dan periksa kembali.
- **Membandingkan angka gabungan** tanpa memeriksa campuran kasus (Simpson's paradox).

## Rangkuman

- Peluang bernilai 0 sampai 1 dan bisa ditetapkan secara klasik, dari frekuensi, atau secara subjektif.
- Komplemen: 1 - P(A). Gabungan "atau": jumlahkan lalu kurangi irisan. "Dan": kalikan P(A) dengan P(B | A).
- "Setidaknya satu" paling mudah dihitung lewat komplemen.
- Tabel dua arah memperlihatkan peluang marjinal, gabungan, dan bersyarat; perhatikan selalu pembaginya.
- Saling bebas berarti informasi tentang satu kejadian tidak mengubah peluang yang lain; risiko dengan penyebab bersama tidak bebas.
- Hukum peluang total merata-ratakan peluang bersyarat dengan bobot jalurnya.
- Teorema Bayes memperbarui prior menjadi posterior. Ketika hal yang dicari jarang, sebagian besar alarm bisa palsu.
- Cara termudah mengerjakan Bayes: bayangkan 10.000 kasus dan isi tabelnya.

## Glosarium

| Istilah | Arti singkat |
|---|---|
| Probabilitas | Ukuran kemungkinan, dari 0 sampai 1 |
| Ruang sampel | Semua hasil yang mungkin |
| Kejadian | Kumpulan hasil yang diminati |
| Saling lepas | Tidak bisa terjadi bersamaan |
| Komplemen | Kejadian "tidak terjadi" |
| Peluang marjinal | Peluang satu kejadian, tanpa syarat |
| Peluang gabungan | Peluang dua kejadian sekaligus |
| Peluang bersyarat | Peluang jika sesuatu sudah diketahui |
| Saling bebas | Satu kejadian tidak mengubah peluang lainnya |
| Gambler's fallacy | Keyakinan keliru bahwa hasil acak harus menyeimbangkan diri |
| Regresi ke rata-rata | Hasil ekstrem cenderung diikuti hasil yang lebih biasa |
| Prior | Keyakinan sebelum bukti |
| Likelihood | Peluang bukti jika hipotesis benar |
| Posterior | Keyakinan sesudah bukti |
| Base rate | Seberapa sering hal itu muncul secara umum |
| Sensitivity | Peluang kasus positif tertandai |
| False positive rate | Peluang kasus negatif salah tertandai |
| Simpson's paradox | Arah hubungan berubah ketika data dipecah |

## Soal Latihan

### Bagian A: Konsep

**A1.** Apa bedanya kejadian saling lepas dan saling bebas? Beri satu contoh masing-masing dari usaha.

**A2.** "Kebanyakan pelanggan yang komplain membeli lilin hias, jadi lilin hias paling sering bermasalah." Apa yang salah, dan angka apa yang kamu butuhkan?

**A3.** Kapan frekuensi masa lalu menjadi perkiraan peluang yang buruk?

**A4.** Mengapa alat dengan sensitivity tinggi masih bisa menghasilkan banyak alarm palsu?

**A5.** Sesudah penjualan terburuk tahun ini, tim promosi diganti dan bulan berikutnya membaik. Apa penjelasan lain selain keberhasilan tim baru?

### Bagian B: Hitungan

**B1.** P(A) = 0,3, P(B) = 0,2, P(A dan B) = 0,08. Hitung P(A atau B), P(A | B), P(B | A), dan tentukan apakah A dan B bebas.

**B2.** Dari 500 pesanan: 200 dari grosir (30 terlambat) dan 300 eceran (24 terlambat). Buat tabel dua arah, lalu hitung P(terlambat), P(terlambat | grosir), dan P(grosir | terlambat).

**B3.** Bahan dipasok X (50%, batch bermasalah 1%), Y (30%, 3%), dan Z (20%, 5%). Hitung peluang sebuah batch bermasalah, dan peluang batch bermasalah berasal dari masing-masing pemasok.

**B4.** Sebuah penyaring konten otomatis: 2% konten memang melanggar, sensitivity 95%, false positive rate 5%. Kalau sebuah konten ditandai, berapa peluang ia benar melanggar?

**B5.** Tiap unit produk punya peluang cacat 5%, saling bebas. Berapa peluang satu paket isi 10 tidak mengandung cacat, dan berapa peluang setidaknya satu cacat?

### Bagian C: Kasus

**C1. "Sudah lima batch bagus."** Seorang kepala produksi (fiktif) berkata, "Lima batch terakhir bagus, batch berikutnya pasti ada yang gagal, jadi kurangi saja ukurannya." Tingkat kegagalan historis 10% per batch. Nilai pernyataan itu. Dalam kondisi apa lima batch bagus **memang** memberi informasi tentang batch berikutnya?

**C2. "Akurasi 98%".** Vendor (fiktif) menawari Studio Kanvas sistem pendeteksi transaksi curang dengan "akurasi 98%". Curang terjadi pada sekitar 0,5% transaksi (ilustrasi terpisah). Dengan anggapan sensitivity 98% dan false positive rate 2%, hitung peluang transaksi yang ditandai memang curang pada 10.000 transaksi. Apa rancangan proses yang kamu usulkan?

## Tugas Lapangan: Tabel Dua Arah Pertamamu

### Langkah 1: Pilih hasil dan faktor

Pilih satu hasil ya atau tidak (cacat, terlambat, batal, bayar lewat tempo) dan satu faktor yang mungkin terkait (cetakan, jenis pelanggan, hari, saluran). Kalau data lama belum ada, pakai lembar catat dari tugas bab 1 dan kumpulkan minimal 50 kejadian.

### Langkah 2: Tebak dulu

Sebelum menghitung, tulis perkiraanmu (dan bila bisa, perkiraan ayahmu atau rekanmu secara terpisah) untuk peluang hasil secara umum dan bersyarat.

### Langkah 3: Isi tabel dan hitung

| Faktor | Terjadi | Tidak terjadi | Total |
|---|---|---|---|
| | | | |
| | | | |
| Total | | | |

Hitung peluang marjinal, P(hasil | faktor), dan P(faktor | hasil).

### Langkah 4: Refleksi satu halaman

1. Seberapa jauh tebakanmu dari data?
2. Apa penjelasan lain untuk selisih yang kamu lihat?
3. Data tambahan apa yang akan membedakan penjelasan itu?

Simpan tabelnya. Di bab 5 kamu akan menguji apakah selisih semacam ini lebih besar daripada yang wajar karena kebetulan. Kirim ke Claude sebagai dosen untuk didiskusikan.

## Bacaan Lanjutan

- David R. Anderson dkk., *Statistics for Business and Economics*. Bab probabilitas dengan banyak latihan.
- Charles Wheelan, *Naked Statistics*. Bagian tentang probabilitas dan kesalahan memakainya.
- Daniel Kahneman, *Thinking, Fast and Slow*. Tentang base rate, regresi ke rata-rata, dan intuisi peluang.
- Leonard Mlodinow, *The Drunkard's Walk*. Kisah-kisah tentang peran kebetulan.

Di bab berikutnya kamu akan bertemu distribusi: pola peluang yang berulang, seperti binomial, Poisson, dan normal, dan bagaimana memakainya di operasi.
