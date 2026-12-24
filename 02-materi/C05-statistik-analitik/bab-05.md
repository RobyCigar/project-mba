# Bab 5. Pengujian Hipotesis

> C05 Statistik & Analitik Bisnis. Melanjutkan bab 4: kamu sudah mengenal standard error dan confidence interval. Sekarang alat yang sama dipakai untuk menjawab "bedanya nyata atau kebetulan?". Siapkan spreadsheet.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Mengubah pertanyaan bisnis menjadi null hypothesis dan alternative hypothesis.
2. Menjelaskan p-value dengan bahasa sendiri, termasuk apa yang *bukan* artinya.
3. Menjalankan uji untuk rata-rata, proporsi, data berpasangan, dan tabel kategori.
4. Membedakan kesalahan tipe I dan II, dan memilih batasnya menurut biayanya.
5. Menghitung perkiraan ukuran sampel agar uji punya peluang cukup menemukan efek yang penting.
6. Memisahkan signifikansi statistik dari signifikansi praktis.
7. Mengenali p-hacking dan uji berganda.
8. Menulis kesimpulan yang bisa dipakai untuk keputusan.

Kalau di akhir bab kamu terbiasa bertanya "seberapa besar bedanya, seberapa pasti, dan cukupkah untuk mengubah tindakan?", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Sediakan sekitar dua minggu dengan beban 8 sampai 10 jam per minggu. Bagian 5.1 sampai 5.4 adalah fondasi logika. Baca pelan dan coba jelaskan ulang kepada orang lain tanpa melihat catatan. Bagian 5.5 sampai 5.7 adalah resep hitungan: ketik ulang tiap contoh di spreadsheet. Bagian 5.8 sampai 5.11 paling sering menyelamatkan keputusan, jadi jangan dilewati karena rumusnya sedikit.

Kamu tidak perlu menghafal semua rumus. Yang perlu diingat adalah urutan berpikirnya, dan uji apa cocok untuk pertanyaan apa.

## 5.1 Nyata atau Kebetulan

Di Pabrik Lilin Pelita Jaya (usaha fiktif), Dina mencatat bahwa dari 500 lilin dengan sumbu lama ada 30 yang cacat bakar, atau 6%. Dari 500 lilin dengan sumbu baru ada 15, atau 3% (angka ilustrasi terpisah). Separuhnya. Haruskah seluruh produksi pindah ke sumbu baru?

Ada dua penjelasan yang mungkin:

- Sumbu baru memang menghasilkan lebih sedikit cacat.
- Kedua sumbu sebenarnya sama saja, dan selisih itu muncul karena kebetulan lilin mana yang masuk ke tiap kelompok.

Penjelasan kedua tidak boleh diremehkan. Lempar koin 20 kali, dan kamu bisa mendapat 13 sisi gambar tanpa ada yang salah dengan koinnya. Proses produksi juga begitu: hasilnya berayun walau tidak ada yang diubah. Dari bab 4, kamu tahu besarnya ayunan itu diukur dengan standard error.

**Pengujian hipotesis** (hypothesis testing) adalah prosedur untuk menanyakan: kalau sebenarnya tidak ada perbedaan, seberapa anehkah data yang kita lihat? Kalau sangat aneh, kita punya alasan meragukan anggapan "tidak ada perbedaan". Kalau biasa saja, data belum cukup untuk membedakan.

Uji ini tidak menjawab semua pertanyaan. Ia tidak memberi tahu apakah datanya dikumpulkan dengan benar, apakah perbedaannya cukup besar untuk dibayar, atau *mengapa* ada perbedaan. Kalau sumbu lama dipakai minggu lalu oleh satu karyawan dan sumbu baru minggu ini oleh karyawan lain, uji bisa menyatakan bedanya nyata, tetapi penyebabnya bisa orangnya, cuacanya, atau parafinnya. Cara merancang perbandingan agar penyebabnya bisa ditunjuk dibahas di bab 6.

### Analogi pengadilan

Di pengadilan, terdakwa dianggap tidak bersalah sampai bukti cukup kuat. Pengujian hipotesis memakai pola serupa. Anggapan awalnya adalah "tidak ada efek" dan data adalah buktinya. Kalau bukti kuat, anggapan awal ditolak. Kalau bukti lemah, terdakwa dibebaskan, tetapi "tidak terbukti bersalah" tidak sama dengan "terbukti tidak bersalah". Kalimat terakhir ini akan muncul berkali-kali di bab ini.

### Membayangkan dunia tanpa efek

Cara paling intuitif memahami uji adalah simulasi. Ambil 1.000 kartu. Tulis "cacat" pada 45 kartu, yaitu jumlah seluruh lilin cacat dari kedua kelompok, dan "baik" pada 955 lainnya. Kocok, bagi menjadi dua tumpukan berisi 500, lalu hitung selisih jumlah cacatnya. Ulangi ribuan kali.

Tumpukan itu menggambarkan dunia di mana sumbu tidak berpengaruh: cacat tetap terjadi, tetapi jatuh ke kelompok mana pun secara acak. Sebagian besar kocokan menghasilkan selisih kecil. Sesekali selisihnya 15 atau lebih, sebesar yang dilihat Dina. Seberapa sering "sesekali" itu adalah inti jawabannya. Cara ini disebut **permutation test** (uji permutasi). Rumus-rumus di bawah adalah jalan pintas untuk perhitungan yang serupa. Dengan latar Sistem Informasi, menulis simulasi ini adalah latihan setengah jam yang membuat p-value tidak lagi terasa gaib.

## 5.2 Merumuskan Hipotesis

### Null dan alternative

**Null hypothesis** (H0, hipotesis nol) adalah pernyataan "tidak ada perubahan atau perbedaan" yang akan diuji. **Alternative hypothesis** (H1) adalah pernyataan yang kita terima kalau H0 ditolak.

Keduanya berbicara tentang **parameter populasi**, bukan angka sampel. Kamu tidak perlu menguji apakah 3% berbeda dari 6%, karena itu jelas. Yang diuji adalah apakah tingkat cacat jangka panjang kedua proses berbeda.

| Pertanyaan bisnis | H0 | H1 |
|---|---|---|
| Apakah berat rata-rata berbeda dari 50 gram? | µ = 50 | µ ≠ 50 |
| Apakah tingkat cacat melebihi 3%? | p = 3% | p > 3% |
| Apakah sumbu baru mengubah tingkat cacat? | p baru = p lama | p baru ≠ p lama |
| Apakah jig baru mengubah waktu kerja? | selisih rata-rata = 0 | selisih rata-rata ≠ 0 |

### Dua arah atau satu arah

**Uji dua arah** (two-sided test) mencari perbedaan ke arah mana pun. **Uji satu arah** (one-sided test) hanya mencari perbedaan ke arah yang sudah ditentukan.

Uji satu arah memberi p-value sekitar setengah dari uji dua arah, sehingga menggoda. Aturannya: pilih sebelum melihat data, dan hanya kalau hasil ke arah sebaliknya akan diperlakukan persis sama dengan "tidak ada beda". Untuk sumbu baru, kalau ternyata ia *menambah* cacat, kamu pasti ingin tahu. Jadi pakai dua arah. Sebagai kebiasaan bawaan, gunakan dua arah, dan tulis alasannya kalau menyimpang.

### Tulis sebelum melihat data

Sebelum uji apa pun, tulis lima baris:

1. Keputusan apa yang akan berubah.
2. H0 dan H1.
3. Ukuran yang dipakai beserta definisinya (lihat bab 1 tentang definisi operasional).
4. Batas signifikansi dan ukuran sampel.
5. Selisih terkecil yang cukup berarti untuk bertindak.

Lima menit pekerjaan ini mencegah sebagian besar penyalahgunaan yang dibahas di 5.11.

## 5.3 Statistik Uji dan p-value

### Statistik uji

**Statistik uji** (test statistic) mengukur seberapa jauh data dari H0, dalam satuan standard error:

```
statistik uji = (perkiraan dari sampel - nilai menurut H0) / standard error
```

Kalau hasilnya 0, data persis seperti ramalan H0. Kalau 0,5, selisihnya kecil dibanding ayunan biasa. Kalau 3, data berada tiga standard error dari ramalan H0, dan itu jarang terjadi karena kebetulan. Ini perluasan dari skor z di bab 3.

### p-value

**p-value** adalah peluang memperoleh data yang *setidaknya seekstrem* yang kamu lihat, **dengan anggapan H0 benar** dan asumsi ujinya terpenuhi.

Contoh koin membuatnya konkret. H0: koin seimbang. H1: koin lebih sering keluar gambar. Kamu melempar 20 kali dan mendapat 15 gambar. Peluang mendapat 15 atau lebih dari koin seimbang, dihitung dengan binomial (bab 3), sekitar 2,1%. Itulah p-value satu arahnya. Kalau koinnya seimbang, hasil seekstrem ini hanya muncul sekitar 1 dari 50 percobaan. Kamu boleh curiga.

p-value kecil berarti data sulit dijelaskan oleh H0 saja. p-value besar berarti data tidak aneh menurut H0.

### Yang bukan arti p-value

Bagian ini penting karena kekeliruannya ada di mana-mana, termasuk di klaim vendor.

- p = 0,02 **bukan** berarti "peluang H0 benar adalah 2%". p-value dihitung dengan *menganggap* H0 benar.
- p = 0,02 **bukan** berarti "peluang hasil ini kebetulan adalah 2%".
- p = 0,02 **bukan** berarti "98% yakin sumbu baru lebih baik".
- p kecil **bukan** berarti efeknya besar. Efek sangat kecil bisa punya p sangat kecil kalau sampelnya raksasa.
- p besar **bukan** berarti tidak ada efek. Bisa jadi sampelnya terlalu kecil untuk melihatnya.

Ingat teorema Bayes dari bab 2: peluang data kalau hipotesis benar berbeda dari peluang hipotesis benar kalau datanya begitu. p-value berada di keluarga yang pertama. Untuk mendapatkan yang kedua, kamu butuh peluang awal (prior) hipotesis itu, yang tidak ada dalam uji ini.

Hitungan berikut menunjukkan akibatnya. Misalkan timmu menguji 100 ide, dan hanya 10 yang benar-benar berpengaruh (angka ilustrasi terpisah). Uji memakai α = 5% dan power 80% (kedua istilah dijelaskan di bawah). Dari 10 ide yang benar, sekitar 8 terdeteksi. Dari 90 ide yang tidak berpengaruh, sekitar 4,5 lolos sebagai alarm palsu. Jadi dari 12,5 hasil "signifikan", sekitar 4,5 atau 36% sebenarnya tidak berpengaruh, padahal batasnya 5%. Makin jarang ide yang benar, makin besar porsi temuan "signifikan" yang palsu.

Pada 2016, American Statistical Association menerbitkan pernyataan resmi tentang p-value yang menekankan hal serupa: p-value tidak mengukur peluang hipotesis benar, tidak mengukur besarnya efek, dan keputusan tidak semestinya hanya bergantung pada apakah p melewati satu ambang.

### Batas signifikansi

Sebelum melihat data, kamu menetapkan **significance level** (alpha, α), yaitu ambang untuk menolak H0. Kebiasaan umumnya 0,05.

```
Kalau p-value <= α : tolak H0 (disebut "signifikan secara statistik")
Kalau p-value  > α : gagal menolak H0
```

Kata yang dipakai adalah "gagal menolak", bukan "menerima H0". Angka 0,05 hanyalah kebiasaan. Tidak ada perubahan alam antara p = 0,049 dan p = 0,051. Keduanya bukti sedang yang kira-kira sama kuat.

## 5.4 Dua Jenis Kesalahan dan Power

Karena keputusan diambil dari sampel, kamu bisa salah dengan dua cara.

| Keputusanmu | H0 sebenarnya benar | H0 sebenarnya salah |
|---|---|---|
| Menolak H0 | Kesalahan tipe I (alarm palsu) | Keputusan tepat |
| Gagal menolak H0 | Keputusan tepat | Kesalahan tipe II (terlewat) |

**Type I error** terjadi kalau kamu menyatakan ada perbedaan padahal tidak ada. Peluangnya, bila H0 benar, dibatasi sebesar α. **Type II error** terjadi kalau perbedaannya ada tetapi ujimu tidak menangkapnya. Peluangnya disebut beta (β).

**Power** (kekuatan uji) adalah 1 - β: peluang uji menemukan efek dengan ukuran tertentu, kalau efek itu memang ada. Patokan yang lazim adalah 80%. Artinya kamu masih menerima risiko 1 dari 5 melewatkan efek sebesar itu.

### Biaya menentukan batas

Jangan memilih α hanya karena kebiasaan. Bandingkan biaya kedua kesalahan.

| Situasi (ilustrasi) | Alarm palsu berarti | Terlewat berarti | Kecenderungan |
|---|---|---|---|
| Ganti supplier parafin utama | Pindah dan menanggung risiko tanpa manfaat | Kehilangan penghematan | α ketat, data banyak |
| Ganti warna tombol di situs | Mengganti tombol percuma | Kehilangan sedikit konversi | α boleh longgar |
| Cek kebocoran wadah lilin gel | Menahan batch yang baik | Produk bocor sampai ke pembeli | Utamakan power, α longgar |

Untuk pemeriksaan keselamatan, melewatkan masalah jauh lebih mahal daripada alarm palsu. Untuk keputusan mahal yang sulit dibatalkan, alarm palsu yang lebih perlu dijaga.

Dengan sampel tetap, memperketat α menaikkan β. Untuk menurunkan keduanya sekaligus, kamu perlu menambah data atau mengurangi variasi, misalnya dengan pengukuran yang lebih teliti dan kondisi yang lebih terkendali.

## 5.5 Uji Satu Rata-rata

Kamu punya satu sampel dan ingin membandingkan rata-ratanya dengan angka acuan: target, standar, atau klaim.

```
t  = (x̄ - µ0) / (s / akar n)
df = n - 1

p dua arah di Excel: =T.DIST.2T(ABS(t); df)
p satu arah:         =T.DIST.RT(t; df)     bila H1 ">" dan t positif
```

µ0 adalah nilai menurut H0. Distribusi t dipakai karena SD populasi tidak diketahui, sama seperti di bab 4.

### Contoh: berat batang

Di bab 4, Dina menimbang 36 batang acak: rata-rata 50,4 gram, s = 1,5 gram. Intervalnya 49,89 sampai 50,91 gram. Sekarang pertanyaannya formal: apakah rata-rata jangka panjang berbeda dari 50 gram?

```
H0: µ = 50          H1: µ ≠ 50
SE = 1,5 / akar 36 = 0,25
t  = (50,4 - 50) / 0,25 = 1,60
df = 35
p dua arah ≈ 0,119
```

p lebih besar dari 0,05, jadi H0 gagal ditolak. Kesimpulan yang benar: "Data 36 batang belum cukup untuk memastikan rata-rata berbeda dari 50 gram." Kesimpulan yang salah: "Terbukti rata-ratanya 50 gram."

Seandainya sejak awal pertanyaannya "apakah rata-rata di atas 50?", p satu arahnya sekitar 0,059, tetap di atas 0,05. Dan mengganti ke satu arah *setelah* melihat angka 50,4 adalah kecurangan kecil yang dibahas di 5.11.

### Contoh yang sama dengan sampel lebih besar

Misalkan 144 batang memberi rata-rata dan s yang sama.

```
SE = 1,5 / akar 144 = 0,125
t  = 0,4 / 0,125 = 3,20
p dua arah ≈ 0,002
```

Selisihnya tetap 0,4 gram. Yang berubah hanya keyakinan kita bahwa selisih itu nyata. p-value mencampur dua hal: besar efek dan banyaknya data. Karena itu kamu tidak boleh membaca p sebagai ukuran besar efek.

Apakah 0,4 gram penting? Itu pertanyaan bisnis. Kalau dikali ratusan ribu batang berarti parafin yang terbuang cukup banyak, ya. Kalau tidak, mungkin lebih baik mengurus hal lain.

Ingat juga bahwa uji ini hanya berbicara tentang rata-rata. Proses bisa lolos uji "rata-rata 50 gram" sambil menghasilkan banyak batang 45 dan 55 gram. Untuk mutu, variasi sering sama pentingnya (bab 1 dan 3). Tampilkan SD dan histogram di samping hasil uji.

## 5.6 Uji Satu Proporsi

```
z = (p̂ - p0) / akar (p0 x (1 - p0) / n)
```

SE di sini memakai p0 (nilai menurut H0), berbeda dari interval di bab 4 yang memakai p̂. Alasannya: p-value dihitung dengan menganggap H0 benar.

### Contoh: batas cacat

Pelita Jaya menargetkan cacat tidak lebih dari 3%. Sampel acak 200 batang berisi 11 cacat, atau 5,5% (angka ini juga dipakai di bab 4). Apakah proses melebihi target?

```
H0: p = 0,03        H1: p > 0,03
SE = akar (0,03 x 0,97 / 200) = 0,01206
z  = (0,055 - 0,03) / 0,01206 = 2,07
p satu arah ≈ 0,019
```

Uji satu arah dipakai karena tindakan hanya dipicu kalau cacat *melebihi* target, dan ini ditetapkan sejak awal.

Namun ada catatan. Menurut H0, jumlah cacat yang diharapkan hanya 200 x 3% = 6 batang. Itu kecil, sehingga pendekatan normal kurang akurat. Perhitungan binomial eksak (bab 3) untuk peluang mendapat 11 cacat atau lebih:

```
=1 - BINOM.DIST(10; 200; 0,03; TRUE)   ≈ 0,040
```

Hasil eksaknya 0,040, bukan 0,019. Keduanya masih di bawah 0,05, tetapi selisihnya dua kali lipat. Pelajarannya: kalau jumlah kejadian yang diharapkan kecil (patokan kasar kurang dari 10), pakai hitungan eksak. Spreadsheet membuatnya sama mudah.

## 5.7 Membandingkan Kelompok

Ini yang paling sering kamu butuhkan: dua supplier, dua versi halaman, sebelum dan sesudah perubahan.

### Dua proporsi

```
p̂ gabungan = (x1 + x2) / (n1 + n2)
SE = akar (p̂gab x (1 - p̂gab) x (1/n1 + 1/n2))
z  = (p̂2 - p̂1) / SE
p dua arah: =2 * (1 - NORM.S.DIST(ABS(z); TRUE))
```

Kembali ke sumbu lilin. Lama: 30 cacat dari 500. Baru: 15 dari 500. Lilin dibuat pada hari yang sama, dari parafin yang sama, dengan urutan pemakaian sumbu diacak.

```
p̂1 = 6,0%     p̂2 = 3,0%     gabungan = 45 / 1.000 = 4,5%
SE = akar (0,045 x 0,955 x (1/500 + 1/500)) = 0,01311
z  = -0,030 / 0,01311 = -2,29
p dua arah ≈ 0,022
```

Untuk besarnya selisih, hitung juga intervalnya. SE untuk interval memakai masing-masing proporsi:

```
SE interval = akar (0,06 x 0,94 / 500 + 0,03 x 0,97 / 500) = 0,01308
Interval 95% selisih = -3,0 ± 2,6 = -5,6 sampai -0,4 poin persentase
```

Laporannya: "Sumbu baru menurunkan cacat sekitar 3 poin persentase, tetapi penurunan sebenarnya bisa sekecil 0,4 poin atau sebesar 5,6 poin." Kalimat itu jauh lebih berguna daripada "signifikan".

Dengan proporsi yang sama tetapi hanya 200 per kelompok (12 lawan 6 cacat), hasilnya z ≈ -1,45, p ≈ 0,148, dan interval -7,1 sampai +1,1 poin. Tidak signifikan. Apakah sumbu baru tidak berguna? Tidak bisa disimpulkan. Interval itu memuat nol, tetapi juga memuat penurunan 7 poin. Datanya belum bisa membedakan.

### Dua rata-rata dari kelompok terpisah

Kalau dua kelompok berisi unit yang berbeda, pakai **Welch's t-test**, yang tidak mengandaikan kedua kelompok punya sebaran sama.

```
SE = akar (s1^2 / n1 + s2^2 / n2)
t  = (x̄2 - x̄1) / SE
Excel: =T.TEST(data1; data2; 2; 3)     2 = dua arah, 3 = variansi tidak sama
```

Argumen terakhir 3 adalah Welch. Fungsi itu langsung memberi p-value dari data mentah.

Contoh (angka ilustrasi terpisah): lama pengerjaan 30 pesanan sebelum perubahan alur rata-rata 9,0 hari (s = 3,0), dan 30 pesanan sesudahnya 7,6 hari (s = 2,6).

```
SE = akar (3,0^2/30 + 2,6^2/30) = 0,725
t  = (7,6 - 9,0) / 0,725 = -1,93
df ≈ 56,9
p dua arah ≈ 0,058
Interval 95% selisih: -2,85 sampai +0,05 hari
```

Orang yang terpaku pada 0,05 akan berkata "gagal, perubahan tidak berpengaruh". Bacaan yang lebih jujur: perkiraan terbaiknya pesanan 1,4 hari lebih cepat, data konsisten dengan perbaikan sampai hampir 3 hari, dan belum sepenuhnya menutup kemungkinan tidak ada perbaikan. Kalau perubahan alurnya murah dan mudah dibatalkan, teruskan dan terus ukur. Kalau mahal, kumpulkan data lebih banyak dulu.

Perhatikan juga: ini perbandingan sebelum dan sesudah, bukan eksperimen acak. Musim sepi setelah hari raya bisa mempercepat pengerjaan tanpa bantuan alur baru.

### Data berpasangan

Kalau tiap pengamatan di kelompok pertama punya pasangan alami di kelompok kedua (orang, cetakan, atau hari yang sama), pakai **paired t-test**: hitung selisih tiap pasangan, lalu uji apakah rata-rata selisihnya nol.

Contoh: waktu (menit) melepas lilin dari delapan cetakan, cara lama dan dengan jig (alat bantu) baru (angka ilustrasi terpisah).

| Cetakan | Lama | Baru | Selisih (lama - baru) |
|---|---|---|---|
| 1 | 34 | 31 | 3 |
| 2 | 31 | 30 | 1 |
| 3 | 38 | 33 | 5 |
| 4 | 29 | 29 | 0 |
| 5 | 36 | 32 | 4 |
| 6 | 33 | 31 | 2 |
| 7 | 35 | 34 | 1 |
| 8 | 30 | 27 | 3 |

```
rata-rata selisih = 2,375 menit     SD selisih = 1,685
SE = 1,685 / akar 8 = 0,596
t  = 2,375 / 0,596 = 3,99      df = 7
p dua arah ≈ 0,005
Interval 95% = 2,375 ± 2,365 x 0,596 = 0,97 sampai 3,78 menit
Excel: =T.TEST(lama; baru; 2; 1)       1 = berpasangan
```

Kalau data yang sama secara keliru diperlakukan sebagai dua kelompok terpisah, p-value-nya sekitar 0,10, dan efek yang jelas jadi tidak terlihat. Perbedaan antar cetakan (ada yang memang lebih sulit) menenggelamkan efek jig. Berpasangan membuang variasi itu. Ini pelajaran rancangan: membandingkan pada unit yang sama sering jauh lebih hemat data. Urutan cara lama dan baru sebaiknya diacak, supaya kelelahan atau latihan tidak menguntungkan salah satu.

### Tabel kategori: uji chi-square

Kalau hasilnya berupa beberapa kategori, pakai **chi-square test of independence**. Contoh: jenis cacat dari dua supplier parafin (angka ilustrasi terpisah).

| Supplier | Retak | Berlubang | Warna belang | Total |
|---|---|---|---|---|
| A | 18 | 8 | 4 | 30 |
| B | 9 | 12 | 9 | 30 |
| Total | 27 | 20 | 13 | 60 |

H0: komposisi jenis cacat tidak bergantung pada supplier. Kalau H0 benar, angka yang diharapkan di tiap sel:

```
harapan = total baris x total kolom / total keseluruhan
retak A = 30 x 27 / 60 = 13,5
```

Harapan untuk tiap supplier: 13,5; 10; 6,5.

```
chi-square = jumlah dari (amatan - harapan)^2 / harapan ≈ 5,72
df = (baris - 1) x (kolom - 1) = 2
p ≈ 0,057
Excel: =CHISQ.TEST(rentang_amatan; rentang_harapan)
```

Buktinya sedang. Polanya (A lebih banyak retak, B lebih banyak belang) layak ditelusuri, misalnya dengan menanyakan titik leleh kedua parafin, tetapi belum cukup untuk vonis. Dua catatan. Pertama, uji ini tidak menilai supplier mana yang cacatnya lebih sedikit, hanya komposisinya. Kedua, pakai hanya kalau angka harapan tiap sel kira-kira minimal 5.

### Ringkasan memilih uji

| Pertanyaan | Jenis data | Uji |
|---|---|---|
| Rata-rata satu kelompok lawan acuan | Numerik | t satu sampel |
| Proporsi satu kelompok lawan acuan | Ya/tidak | z proporsi atau binomial eksak |
| Rata-rata dua kelompok terpisah | Numerik | Welch t |
| Rata-rata pada pasangan yang sama | Numerik | t berpasangan |
| Dua proporsi | Ya/tidak | z dua proporsi |
| Hubungan dua variabel kategorik | Kategori | chi-square |
| Rata-rata tiga kelompok atau lebih | Numerik | ANOVA |

**ANOVA** (analysis of variance) menguji sekaligus apakah ada perbedaan di antara beberapa rata-rata. Kamu tidak perlu menghitungnya manual sekarang. Cukup tahu bahwa menjalankan banyak t-test antar kelompok akan menaikkan alarm palsu (lihat 5.11). Hubungan antara dua variabel numerik diuji lewat regresi di bab 7.

Ada juga uji **nonparametrik**, misalnya Mann-Whitney untuk dua kelompok, yang bekerja dengan peringkat dan tidak mengandaikan bentuk normal. Berguna untuk sampel kecil yang sangat miring atau data ordinal seperti skor kepuasan.

### Asumsi yang perlu diperiksa

- **Sampel acak atau penugasan acak.** Bias dari bab 4 tidak diperbaiki oleh p-value.
- **Pengamatan independen.** 500 lilin dari satu adukan yang gagal bukan 500 bukti terpisah. Mereka berbagi satu penyebab.
- **Bentuk data tidak terlalu ekstrem** untuk uji t pada sampel kecil. Lihat histogramnya dulu.
- **Cara ukur sama** di kedua kelompok, idealnya oleh pemeriksa yang tidak tahu lilin itu dari kelompok mana.

Pelanggaran independensi paling berbahaya dan paling sering tidak terlihat. Kalau satu pelanggan grosir menyumbang 40 baris pesanan, 40 baris itu bukan 40 pendapat.

## 5.8 Hubungan dengan Confidence Interval

Uji dua arah pada α = 0,05 dan interval 95% biasanya memberi jawaban yang sejalan: kalau nilai H0 berada di luar interval, p lebih kecil dari 0,05. Pada proporsi bisa ada sedikit beda di tepi batas karena rumus SE-nya tidak persis sama.

Interval memberi lebih banyak informasi: arah, besar, dan ketidakpastian sekaligus. Kebiasaan yang baik adalah selalu melaporkan selisih beserta intervalnya, lalu p-value sebagai pelengkap.

Baca interval terhadap dua garis: nol, dan selisih terkecil yang berarti bagi usaha.

| Posisi interval selisih (positif = perbaikan) | Arti | Tindakan yang wajar |
|---|---|---|
| Seluruhnya di atas batas berarti | Ada efek dan cukup besar | Jalankan |
| Di atas nol tetapi memuat batas berarti | Ada efek, mungkin terlalu kecil | Timbang biaya atau ukur lagi |
| Seluruhnya di antara nol dan batas berarti | Ada efek tetapi remeh | Biasanya abaikan |
| Memuat nol dan batas berarti | Belum tahu | Kumpulkan data |
| Memuat nol, seluruhnya di bawah batas berarti | Efek penting kecil kemungkinannya | Cari ide lain |

Baris terakhir adalah cara yang sah untuk mengatakan "praktis tidak ada bedanya". p-value besar saja tidak cukup untuk mengatakan itu.

## 5.9 Signifikansi Praktis

**Statistical significance** menjawab "apakah ini lebih dari sekadar kebetulan?". **Practical significance** (kebermaknaan praktis) menjawab "apakah ini cukup besar untuk dipedulikan?".

### Effect size

**Effect size** adalah ukuran besarnya perbedaan. Dalam bisnis, bentuk terbaiknya biasanya satuan asli: poin persentase, gram, hari, rupiah. Ada juga ukuran tanpa satuan seperti **Cohen's d**:

```
d = selisih rata-rata / SD gabungan
SD gabungan (ukuran kelompok sama) = akar ((s1^2 + s2^2) / 2)
```

Untuk contoh alur pesanan, d = 1,4 / 2,81, sekitar 0,5. Patokan "0,2 kecil, 0,5 sedang, 0,8 besar" sering dikutip, tetapi Cohen sendiri memaksudkannya hanya sebagai pegangan kasar bila tidak ada acuan lain. Untuk keputusan usaha, rupiah dan hari lebih jujur daripada label.

### Menerjemahkan ke rupiah

Sumbu baru menurunkan cacat 3 poin. Misalkan (angka ilustrasi terpisah) produksi 20.000 lilin per bulan, kerugian per lilin cacat Rp 1.500, dan sumbu baru lebih mahal Rp 30 per lilin.

```
manfaat   = 20.000 x 3% x 1.500 = Rp 900.000 per bulan
tambahan  = 20.000 x 30         = Rp 600.000 per bulan
bersih    = Rp 300.000 per bulan
```

Sekarang pakai ujung interval. Kalau penurunan sebenarnya hanya 0,4 poin, manfaatnya sekitar Rp 120.000 dan hasil bersihnya rugi sekitar Rp 480.000. Kalau 5,6 poin, manfaatnya Rp 1.680.000 dan untungnya Rp 1.080.000.

Uji statistik mengatakan "signifikan". Hitungan uang mengatakan "kemungkinan menguntungkan, belum pasti". Keduanya benar. Langkah masuk akal: pakai sumbu baru di satu lini dulu, teruskan pencatatan, hitung ulang setelah beberapa ribu lilin. Atau negosiasikan harga sumbu, karena titik impasnya terlihat jelas: selisih harga Rp 45 per lilin untuk penurunan cacat 3 poin.

Cacat bakar juga bisa berarti pelanggan yang tidak kembali atau risiko keselamatan. Biaya itu sulit diangkakan, tetapi jangan dianggap nol. Tulis sebagai catatan di samping hitungan.

## 5.10 Power dan Ukuran Sampel

Ukuran sampel di bab 4 ditentukan dari lebar interval yang diinginkan. Untuk uji perbandingan, ukurannya ditentukan dari empat hal:

1. Selisih terkecil yang ingin kamu deteksi.
2. α.
3. Power yang diinginkan.
4. Variasi data: p dasar untuk proporsi, atau σ untuk rata-rata.

### Rumus pendekatan

Untuk dua rata-rata, n **per kelompok**:

```
n = 2 x ((z_α + z_β) x σ / δ)^2

z_α = 1,96 (α = 0,05 dua arah)
z_β = 0,84 (power 80%) atau 1,28 (power 90%)
δ   = selisih terkecil yang ingin dideteksi
```

Contoh: σ lama pengerjaan sekitar 3 hari, ingin mendeteksi percepatan 1 hari.

```
n = 2 x ((1,96 + 0,84) x 3 / 1)^2 ≈ 141,3, dibulatkan 142 per kelompok
```

Untuk dua proporsi:

```
p̄ = (p1 + p2) / 2
n = (z_α x akar(2 x p̄ x (1 - p̄)) + z_β x akar(p1 x (1 - p1) + p2 x (1 - p2)))^2 / (p1 - p2)^2
```

Contoh: cacat 6% ingin terdeteksi turun ke 3%. Dengan power 80%, n sekitar 749 per kelompok. Dengan power 90%, sekitar 1.002.

Perhatikan bahwa percobaan sumbu tadi (500 per kelompok) hanya punya power sekitar 63% untuk selisih sebesar itu. Dina agak beruntung mendapat hasil signifikan.

| n per kelompok | Power mendeteksi 6% menjadi 3% |
|---|---|
| 200 | sekitar 31% |
| 500 | sekitar 63% |
| 750 | sekitar 80% |
| 1.000 | sekitar 90% |

Dengan 200 per kelompok, peluang melewatkan efek yang benar-benar ada lebih dari dua pertiga. Percobaan seperti itu kemungkinan besar membuang waktu, lalu melahirkan kesimpulan salah "sudah dicoba, tidak ada bedanya".

### Efek setengah, data empat kali

Karena δ dikuadratkan di penyebut, mendeteksi selisih setengahnya butuh sampel kira-kira empat kali. Untuk usaha kecil, ini berarti sebagian perbaikan kecil tidak akan pernah bisa dibuktikan secara statistik. Itu bukan alasan menyerah. Itu alasan untuk menguji perubahan yang cukup berani, atau memutuskan hal kecil yang murah dan bisa dibatalkan berdasarkan biaya dan logika proses saja.

Menghitung power memakai selisih yang *teramati* setelah uji selesai tidak menambah informasi, karena angkanya hanya terjemahan lain dari p-value. Power berguna **sebelum** data dikumpulkan, memakai selisih yang bermakna bagi usaha. Setelah data ada, baca confidence interval.

## 5.11 Uji Berganda dan p-hacking

### Banyak uji, banyak alarm palsu

Kalau H0 benar dan α = 0,05, tiap uji punya peluang 5% memberi alarm palsu. Dengan 20 uji independen:

```
P(minimal satu alarm palsu) = 1 - 0,95^20 ≈ 64%
```

Bandingkan 20 warna, 20 hari, atau 20 segmen pelanggan, dan kemungkinan besar ada yang "signifikan" tanpa sebab. Untuk lima uji, peluangnya sudah sekitar 23%.

Koreksi paling sederhana adalah **Bonferroni**: bagi α dengan jumlah uji. Untuk 5 uji, pakai 0,05 / 5 = 0,01. Koreksi ini konservatif, artinya menurunkan power, tetapi mudah diingat. Cara yang lebih longgar adalah pengendalian **false discovery rate**, yaitu membatasi porsi temuan palsu di antara semua temuan.

### p-hacking

**p-hacking** adalah mencoba-coba analisis sampai keluar p di bawah 0,05. Bentuknya sering tidak terasa curang:

- Menambah data sedikit demi sedikit lalu berhenti begitu signifikan.
- Membuang "pencilan" yang mengganggu hasil.
- Mengganti uji dua arah menjadi satu arah.
- Memecah data ke segmen sampai ada yang menonjol.
- Mengganti ukuran keberhasilan dari "pendapatan" ke "klik" karena klik lebih bagus.

**HARKing** (hypothesizing after results are known) adalah kerabatnya: menyusun hipotesis sesudah melihat hasil, lalu menyajikannya seolah direncanakan sejak awal.

Menjelajah data itu boleh dan berguna. Yang salah adalah menyamarkan temuan jelajahan sebagai hasil uji. Temuan jelajahan adalah hipotesis baru, yang harus diuji dengan **data baru**.

Kalau hanya hasil "signifikan" yang dilaporkan, di jurnal, blog vendor, atau rapat tim, gambaran yang terbentuk akan berlebihan. Biasakan tim mencatat semua percobaan, termasuk yang tidak menghasilkan apa-apa.

### Peran kamu sebagai pemimpin

Orang mengutak-atik angka kalau hasil "gagal" dihukum. Kalau kamu memimpin tim, puji rancangan yang jujur, bukan hanya hasil yang positif. Kalimat sederhana seperti "tidak ada beda juga jawaban, kita jadi tidak buang uang" mengubah apa yang berani dilaporkan orang kepadamu.

## 5.12 Mengerjakannya di Excel

| Keperluan | Fungsi |
|---|---|
| p dari t, dua arah | =T.DIST.2T(ABS(t); df) |
| p dari t, ekor kanan | =T.DIST.RT(t; df) |
| Uji t dari data mentah | =T.TEST(data1; data2; ekor; tipe) |
| p dari z, dua arah | =2*(1-NORM.S.DIST(ABS(z); TRUE)) |
| Binomial eksak, P(X >= k) | =1-BINOM.DIST(k-1; n; p; TRUE) |
| Chi-square | =CHISQ.TEST(amatan; harapan) |
| z untuk power | =NORM.S.INV(0,8) |

Buat satu sheet "kalkulator uji": kotak masukan untuk n dan jumlah kejadian tiap kelompok, lalu keluaran selisih, interval, z, dan p. Uji kalkulator itu dengan contoh sumbu: kamu harus mendapat p sekitar 0,022. Pemisah argumen di Excel bisa titik koma atau koma, tergantung pengaturan regional.

## 5.13 Melaporkan Hasil Uji

Laporan yang baik berisi: pertanyaan, cara data diambil, angka tiap kelompok beserta n, selisih beserta interval, p-value, terjemahan ke dampak usaha, dan saran tindakan.

Contoh buruk:

> Sumbu baru terbukti lebih baik (p < 0,05).

Contoh baik:

> Kami membuat 500 lilin dengan tiap sumbu, pada hari dan parafin yang sama, dengan urutan acak. Cacat bakar 6,0% (lama) dan 3,0% (baru). Selisih 3 poin, interval 95% sekitar 0,4 sampai 5,6 poin, p sekitar 0,02. Dengan harga sumbu sekarang, hasil bersih diperkirakan untung Rp 300.000 per bulan, tetapi bisa rugi kalau penurunan sebenarnya di bawah 2 poin. Saran: pakai di satu lini selama dua bulan, catat cacat harian, lalu hitung ulang.

Kalau menyampaikannya kepada ayahmu atau karyawan, lewati istilahnya: "Sumbu baru tampaknya mengurangi cacat kira-kira separuh. Kita belum pasti seberapa besar, jadi kita coba dulu di satu jalur." Dengarkan juga jawabannya. Orang yang sudah lama memegang proses sering tahu variabel yang tidak ada di datamu, misalnya bahwa sumbu tertentu rewel untuk diameter besar.

### Pertanyaan saat menerima laporan orang lain

Sebagai orang yang mendelegasikan analisis, kamu lebih sering membaca hasil uji daripada menghitungnya. Lima pertanyaan ini cukup:

1. Apa yang diputuskan sebelum data dilihat?
2. Bagaimana unit dibagi ke kelompok?
3. Berapa n tiap kelompok, dan berapa yang dikeluarkan dari analisis?
4. Seberapa besar selisihnya, dengan interval berapa?
5. Berapa banyak perbandingan lain yang sudah dicoba?

## 5.14 Studi Kasus

### Kasus 1: Pewarna yang "tidak ada bedanya" (fiktif, angka ilustrasi terpisah)

Pak Hasan ditawari pewarna yang 15% lebih murah. Ia setuju mencoba dengan syarat: "Kalau warnanya tidak lebih sering belang, kita ganti." Dina membuat 60 lilin dengan tiap pewarna. Belang: 3 lilin (5%) pada pewarna lama, 6 lilin (10%) pada pewarna baru. Uji dua proporsi memberi p sekitar 0,30. Dina menulis: "Tidak signifikan, berarti sama. Ganti."

Di mana salahnya?

1. "Gagal menolak H0" dibaca sebagai "H0 terbukti".
2. Tingkat belang yang teramati dua kali lipat.
3. Sampelnya terlalu kecil. Interval 95% untuk selisihnya kira-kira -4 sampai +14 poin. Data itu masih cocok dengan pewarna baru yang jauh lebih buruk.
4. Jumlah belang sangat kecil, sehingga pendekatan normal pun kasar.

Pertanyaan yang benar bukan "apakah berbeda?", melainkan "bisakah kita menyingkirkan kemungkinan pewarna baru lebih buruk dari batas yang masih kita terima?". Ini disebut **non-inferiority**: tetapkan dulu batas, misalnya tambahan belang tidak lebih dari 3 poin, lalu kumpulkan cukup data sampai ujung atas interval selisih berada di bawah batas itu.

Dina juga menambahkan pemeriksaan yang tidak bisa digantikan hitungan: menyimpan contoh lilin dari kedua pewarna selama beberapa minggu untuk melihat warna pudar, dan bertanya kepada pemasok tentang spesifikasi bahan.

### Kasus 2: Orang yang mencicipi teh

Statistikawan Ronald Fisher, dalam bukunya *The Design of Experiments* (1935), memakai contoh seseorang yang mengaku bisa membedakan apakah susu atau teh yang dituang lebih dulu. Rancangannya: delapan cangkir, empat untuk tiap urutan, disajikan dalam urutan acak, dan si pencicip diberi tahu bahwa ada empat dari tiap jenis.

Kalau ia hanya menebak, ada 70 cara memilih empat cangkir dari delapan, dan hanya satu yang benar semua. Peluang benar semua karena kebetulan adalah 1/70, sekitar 1,4%. Kalau ia memang benar semua, itu bukti yang cukup kuat. Kalau hanya tiga dari empat yang benar, peluang hasil setidaknya sebaik itu karena tebakan adalah 17/70, sekitar 24%, yang tidak meyakinkan.

Pelajarannya ada tiga. H0 ("hanya menebak") memberi cara menghitung peluang secara persis. Rancangan dan aturan penilaian ditetapkan sebelum percobaan. Pengacakan membuat petunjuk lain tidak bisa membantu si pencicip. Kamu bisa memakai rancangan yang sama untuk menguji klaim "pelanggan bisa membedakan wangi parafin lama dan campuran baru".

### Kasus 3: Klaim alat AI di Studio Kanvas (fiktif, angka ilustrasi terpisah)

Vendor alat bantu kode menawarkan klaim "tim selesai 30% lebih cepat". Studio Kanvas mencobanya dua minggu. Pada 14 tiket, rata-rata waktunya 5,1 jam, dibanding 6,0 jam pada tiket minggu-minggu sebelumnya. Seorang anggota tim ingin langsung berlangganan tahunan.

Sebelum menghitung apa pun, ada masalah rancangan. Tiket yang dibandingkan berbeda jenis dan sulitnya. Orang tahu mereka sedang dinilai. Dua minggu pertama memuat kurva belajar sekaligus rasa penasaran. Uji t pada data ini akan memberi angka, tetapi tidak bisa memisahkan efek alat dari semua itu.

Rancangan yang lebih baik: susun daftar tiket sejenis, undi tiap tiket "pakai alat" atau "tanpa alat" sebelum dikerjakan, catat juga jumlah perbaikan setelahnya (kecepatan yang menambah bug bukan keuntungan), dan jalankan cukup lama. Harga, fitur, dan syarat alat AI berubah cepat, jadi cek yang terbaru sebelum memutuskan, dan pertimbangkan langganan bulanan selama masa uji.

## 5.15 Kesalahan Umum

- **Membaca p sebagai peluang H0 benar.** p dihitung dengan menganggap H0 benar.
- **Menyamakan "tidak signifikan" dengan "sama".** Periksa interval dan power.
- **Menyamakan "signifikan" dengan "penting".** Hitung dampaknya dalam satuan usaha.
- **Memilih arah uji atau ukuran setelah melihat data.**
- **Berhenti mengumpulkan data begitu p turun di bawah 0,05.** Tentukan n lebih dulu. Dibahas lagi di bab 6.
- **Menguji puluhan hal lalu melaporkan yang menonjol.**
- **Memakai uji dua kelompok untuk data berpasangan**, atau sebaliknya.
- **Menghitung item yang tidak independen sebagai bukti terpisah.**
- **Menganggap uji memperbaiki data yang bias.** Sampel kemudahan tetap sampel kemudahan.
- **Menguji ulang data yang sama** yang dipakai untuk menemukan hipotesis.

## Rangkuman

- Pengujian hipotesis bertanya seberapa aneh data kalau sebenarnya tidak ada perbedaan.
- H0 dan H1 berbicara tentang parameter, dan ditulis sebelum melihat data.
- Statistik uji adalah jarak data dari H0 dalam satuan standard error.
- p-value adalah peluang data setidaknya seekstrem ini bila H0 benar. Bukan peluang H0 benar.
- Kesalahan tipe I adalah alarm palsu, tipe II adalah efek yang terlewat. Pilih batas menurut biayanya.
- Power naik dengan sampel lebih besar, efek lebih besar, dan variasi lebih kecil.
- Pilih uji menurut jenis data dan apakah pengamatannya berpasangan.
- Laporkan selisih dan intervalnya, lalu p-value, lalu dampaknya dalam rupiah atau satuan operasi.
- Banyak uji atau analisis yang diulang-ulang menghasilkan temuan palsu.

## Glosarium

| Istilah | Arti singkat |
|---|---|
| Hypothesis testing | Menilai apakah data cocok dengan anggapan "tidak ada efek" |
| Null hypothesis (H0) | Anggapan awal tidak ada perbedaan |
| Alternative hypothesis (H1) | Pernyataan yang diterima bila H0 ditolak |
| One-sided / two-sided | Mencari efek satu arah / dua arah |
| Test statistic | Jarak data dari H0 dalam satuan SE |
| p-value | Peluang hasil seekstrem ini bila H0 benar |
| Significance level (α) | Ambang menolak H0 |
| Type I error | Alarm palsu |
| Type II error (β) | Efek ada tetapi terlewat |
| Power | Peluang mendeteksi efek yang ada |
| Welch's t-test | Uji dua rata-rata tanpa asumsi variansi sama |
| Paired t-test | Uji rata-rata selisih pada pasangan |
| Chi-square test | Uji hubungan antar variabel kategorik |
| ANOVA | Uji perbedaan beberapa rata-rata sekaligus |
| Permutation test | Uji dengan mengacak ulang label kelompok |
| Effect size | Besarnya perbedaan |
| Practical significance | Apakah efek cukup besar untuk dipedulikan |
| Non-inferiority | Menunjukkan yang baru tidak lebih buruk melebihi batas |
| p-hacking | Mengutak-atik analisis sampai signifikan |

## Soal Latihan

Semua angka ilustrasi terpisah.

### Bagian A: Konsep

**A1.** Seorang rekan berkata "p = 0,03, jadi hanya 3% kemungkinan versi baru tidak lebih baik." Perbaiki kalimatnya.

**A2.** Jelaskan kesalahan tipe I dan II untuk pemeriksaan "apakah batch wadah gel ini bocor melebihi batas?". Mana yang lebih mahal, dan apa akibatnya bagi pilihan α?

**A3.** Mengapa "tidak signifikan" tidak sama dengan "tidak ada efek"? Gambarkan dengan dua confidence interval.

**A4.** Kapan uji satu arah bisa dibenarkan?

**A5.** Sebuah tim menguji 12 judul artikel satu per satu lawan judul lama dan menemukan satu dengan p = 0,04. Apa komentarmu?

### Bagian B: Hitungan dan penerapan

**B1.** Target waktu pendinginan 8 jam. Dari 36 batch acak, rata-rata 7,4 jam dengan s = 1,8 jam. Uji dua arah apakah rata-rata berbeda dari 8 jam. Diketahui t kritis untuk df 35 sekitar 2,030. Buat juga interval 95%.

**B2.** Dari 400 pengiriman acak, 54 terlambat (13,5%). Janji layanan adalah keterlambatan 10%. Uji apakah keterlambatan berbeda dari 10% (dua arah).

**B3.** Studio Kanvas mengirim dua versi email penawaran, penerima diacak. Versi A: 48 balasan dari 600. Versi B: 69 dari 600. Uji selisihnya, hitung interval 95%, dan beri saran tindakan.

**B4.** Nilai 50 pesanan acak dari toko langganan rata-rata Rp 120 ribu (s = 30 ribu), dan 50 dari pembeli daring rata-rata Rp 134 ribu (s = 36 ribu). Hitung SE, t, dan interval 95% (t kritis sekitar 1,99). Apa yang bisa dan tidak bisa disimpulkan?

**B5.** Berapa sampel per kelompok agar kenaikan tingkat pembelian ulang dari 10% ke 13% terdeteksi dengan α = 0,05 dua arah dan power 80%? Kalau hanya ada 300 pelanggan per kelompok, apa saranmu?

### Bagian C: Kasus

**C1. "Mesin pengaduk baru."** Penjual mesin menunjukkan bahwa satu pabrik pelanggannya mengalami cacat turun dari 8% ke 5% sebulan setelah pemasangan, "p < 0,05". Buat daftar pertanyaanmu sebelum percaya, minimal lima.

**C2. "Segmen ajaib."** Di Studio Kanvas, fitur baru tidak menaikkan konversi secara keseluruhan. Seorang anggota tim menemukan bahwa pada pengguna tablet yang mendaftar hari Jumat konversinya naik tajam, p = 0,01, dan ingin meluncurkannya untuk segmen itu. Bagaimana kamu memimpin diskusinya tanpa mematahkan semangat?

## Tugas Lapangan: Satu Uji yang Direncanakan

Alokasikan dua sampai tiga minggu.

### Langkah 1: Pilih satu perbandingan yang penting

Contoh: dua jenis sumbu, dua suhu tuang, dua cara mengemas, atau dua versi pesan penawaran. Pilih yang murah dicoba dan aman. Untuk percobaan yang menyangkut api, panas, atau bahan kimia, libatkan orang yang paham prosesnya.

### Langkah 2: Tulis rencana satu halaman sebelum mengambil data

| Butir | Isi |
|---|---|
| Keputusan yang dipengaruhi | |
| H0 dan H1 | |
| Ukuran dan definisinya | |
| Uji yang dipakai | |
| α dan alasannya | |
| Selisih terkecil yang berarti | |
| Ukuran sampel dan power | |
| Cara membagi unit ke kelompok | |
| Aturan berhenti | |

### Langkah 3: Jalankan dan catat penyimpangan

Catat apa pun yang tidak sesuai rencana: karyawan diganti, bahan habis, hari yang panas sekali.

### Langkah 4: Analisis dan laporkan

Ikuti format 5.13. Kalau sampel yang bisa kamu kumpulkan terlalu kecil, tulis power-nya dan jangan memaksakan vonis.

### Langkah 5: Tanyakan pada pemegang proses

Ceritakan hasilnya kepada orang yang paling mengenal prosesnya, misalnya ayahmu. Catat penjelasan atau keberatan mereka. Kirim rencana dan laporanmu kepada Claude sebagai dosen untuk dinilai.

## Bacaan Lanjutan

- David R. Anderson dkk., *Statistics for Business and Economics*. Bab tentang pengujian hipotesis dan perbandingan dua populasi.
- Charles Wheelan, *Naked Statistics*. Bab tentang inferensi.
- Alex Reinhart, *Statistics Done Wrong*. Buku pendek tentang kesalahan yang sering terjadi.
- David Salsburg, *The Lady Tasting Tea*. Sejarah statistik yang enak dibaca.

Di bab 6 kamu akan merancang perbandingan dari awal: A/B testing dan eksperimen untuk produk, konten, dan harga.
