# Bab 7. Regresi Sederhana dan Berganda

> C05 Statistik & Analitik Bisnis. Bab ini memakai ukuran pusat dan sebaran dari bab 1, distribusi dari bab 3, serta confidence interval dan p-value dari bab 4 dan 5. Siapkan spreadsheet, karena kamu akan ikut menghitung.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan apa yang dijawab regresi dan apa yang tidak bisa dijawabnya.
2. Menghitung garis regresi sederhana dengan tangan dan dengan spreadsheet.
3. Membaca koefisien, intercept, standard error, p-value, confidence interval, dan R-squared dalam bahasa keputusan.
4. Menafsirkan koefisien regresi berganda dengan frasa "kalau variabel lain tetap".
5. Memeriksa asumsi lewat residual.
6. Mengenali multikolinearitas, variabel yang terlewat, dan ekstrapolasi.
7. Memutuskan kapan sebuah model cukup baik untuk dipakai.

Ukuran keberhasilannya praktis: kalau seseorang menyodorkan output regresi, kamu bisa bilang apa artinya untuk keputusan, seberapa yakin, dan apa yang masih bisa salah.

## Cara Belajar Bab Ini

Alokasikan dua minggu. Minggu pertama untuk bagian 7.1 sampai 7.5: ketik data sepuluh pesanan ke spreadsheet, hitung garisnya dengan tangan, lalu cocokkan dengan fungsi bawaan. Minggu kedua untuk regresi berganda, diagnosis, dan soal. Jangan menghafal rumus standard error matriks. Yang perlu kamu kuasai adalah membaca hasilnya dan mencurigainya dengan cara yang benar.

## 7.1 Pertanyaan yang Dijawab Regresi

Bayangkan seorang pelanggan bertanya, "Kalau saya pesan 22 lusin lilin dengan tiga warna, selesai berapa lama?" Di pabrik kecil, jawabannya sering datang dari ingatan orang paling senior. Jawaban itu mungkin bagus, tetapi tidak bisa diwariskan, tidak bisa diperiksa, dan hilang kalau orangnya tidak ada.

**Regresi** (regression) adalah cara merangkum hubungan antara satu hasil yang ingin kamu jelaskan atau perkirakan dengan satu atau beberapa faktor. Istilahnya:

- **Variabel dependen** (dependent variable), biasa ditulis y: hasil yang ingin dijelaskan, misalnya jam kerja sebuah pesanan.
- **Variabel independen** (independent variable) atau prediktor, ditulis x: faktor yang dipakai untuk menjelaskan, misalnya jumlah lusin.

Regresi dipakai untuk tiga tujuan yang sering tercampur.

| Tujuan | Contoh pertanyaan | Yang paling penting |
|---|---|---|
| Menggambarkan | Seberapa erat jam kerja berkaitan dengan ukuran pesanan? | Arah dan kekuatan hubungan |
| Memperkirakan | Pesanan baru ini butuh berapa jam? | Ketepatan perkiraan pada data baru |
| Menjelaskan sebab | Kalau iklan ditambah, apakah pendaftar naik karena iklan itu? | Desain data, bukan hanya rumus |

Tujuan ketiga adalah yang paling sulit. Regresi selalu bisa menghitung garis, termasuk untuk dua hal yang sama sekali tidak saling memengaruhi. Untuk klaim sebab-akibat, eksperimen seperti di bab 6 jauh lebih kuat. Perbedaan korelasi dan kausalitas dibahas lebih dalam di bab 10.

### Mulai dari diagram pencar

Sebelum menghitung apa pun, gambar **diagram pencar** (scatter plot): satu titik untuk tiap unit, x di sumbu datar, y di sumbu tegak. Dari gambar kamu bisa melihat apakah polanya lurus atau melengkung, apakah sebarannya makin lebar, apakah ada titik yang jauh sendiri, dan apakah titik-titik itu sebenarnya terdiri dari dua kelompok berbeda. Kamu sudah melihat di bab 1 lewat Anscombe's quartet bahwa angka ringkasan yang sama bisa berasal dari bentuk data yang sangat berbeda. Regresi tidak kebal terhadap hal itu.

### Korelasi sebagai ringkasan kekuatan

**Koefisien korelasi** (correlation coefficient, r) mengukur kekuatan hubungan **linear**, dari -1 sampai 1. Nilai mendekati 1 berarti titik-titik rapat di sekitar garis yang naik, mendekati -1 rapat di garis yang turun, dan mendekati 0 berarti tidak ada pola lurus. Perhatikan kata "lurus": hubungan berbentuk huruf U bisa kuat sekali tetapi r-nya mendekati nol. Korelasi juga tidak punya satuan, sehingga tidak memberi tahu **berapa** y berubah kalau x berubah. Untuk itu kamu butuh garis regresi.

## 7.2 Garis Regresi Sederhana

Regresi sederhana punya satu prediktor:

```
y = b0 + b1 x + e
```

- b0 adalah **intercept**, nilai perkiraan y saat x = 0.
- b1 adalah **slope** atau koefisien, perubahan perkiraan y kalau x naik satu satuan.
- e adalah selisih antara nilai sebenarnya dan nilai pada garis. Perkiraannya dari data disebut **residual**.

Garis dengan topi, ditulis ŷ = b0 + b1 x, adalah nilai **prediksi** (fitted value). Residual satu titik adalah y dikurangi ŷ.

### Metode least squares

Banyak garis bisa ditarik di antara titik-titik. **Ordinary least squares** (OLS) memilih garis yang membuat jumlah kuadrat residual sekecil mungkin. Residual dikuadratkan supaya yang positif dan negatif tidak saling meniadakan, dan supaya meleset jauh dihukum lebih berat. Konsekuensinya, satu titik yang sangat aneh bisa menarik garis cukup kuat.

Rumusnya:

```
b1 = jumlah (x - rata x)(y - rata y)  /  jumlah (x - rata x)^2
b0 = rata y - b1 x rata x
```

Dari rumus kedua terlihat bahwa garis regresi selalu melewati titik (rata x, rata y).

## 7.3 Contoh: Jam Kerja Pesanan

Data berikut adalah sepuluh pesanan di Pabrik Lilin Pelita Jaya (usaha fiktif, ilustrasi terpisah). Jam kerja adalah total jam dari mulai menyiapkan bahan sampai selesai dikemas, dijumlahkan untuk semua pekerja. Kolom warna akan dipakai nanti.

| Pesanan | Lusin (x) | Jumlah warna | Jam kerja (y) |
|---|---|---|---|
| 1 | 5 | 1 | 7 |
| 2 | 8 | 3 | 12 |
| 3 | 10 | 1 | 11 |
| 4 | 12 | 2 | 14 |
| 5 | 15 | 4 | 21 |
| 6 | 18 | 2 | 19 |
| 7 | 20 | 1 | 19 |
| 8 | 25 | 3 | 29 |
| 9 | 30 | 2 | 31 |
| 10 | 37 | 1 | 35 |

Rata-rata x adalah 18 lusin dan rata-rata y adalah 19,8 jam. Untuk tiap baris, hitung (x - 18) dan (y - 19,8), kalikan keduanya, dan kuadratkan (x - 18). Jumlahnya:

```
jumlah (x - 18)(y - 19,8) = 832
jumlah (x - 18)^2         = 936

b1 = 832 / 936          = 0,889
b0 = 19,8 - 0,889 x 18  = 3,80

jam = 3,80 + 0,889 x lusin
```

Korelasinya sekitar 0,974.

### Tabel hitungannya

Kerjakan sekali dengan tangan supaya rumusnya tidak terasa seperti kotak hitam.

| Pesanan | x - 18 | y - 19,8 | Hasil kali | (x - 18) kuadrat |
|---|---|---|---|---|
| 1 | -13 | -12,8 | 166,4 | 169 |
| 2 | -10 | -7,8 | 78,0 | 100 |
| 3 | -8 | -8,8 | 70,4 | 64 |
| 4 | -6 | -5,8 | 34,8 | 36 |
| 5 | -3 | 1,2 | -3,6 | 9 |
| 6 | 0 | -0,8 | 0,0 | 0 |
| 7 | 2 | -0,8 | -1,6 | 4 |
| 8 | 7 | 9,2 | 64,4 | 49 |
| 9 | 12 | 11,2 | 134,4 | 144 |
| 10 | 19 | 15,2 | 288,8 | 361 |
| Jumlah | 0 | 0,0 | 832,0 | 936 |

Kolom hasil kali positif ketika sebuah pesanan sama-sama di atas rata-rata (atau sama-sama di bawah rata-rata) untuk lusin dan jam. Karena hampir semuanya positif, slope-nya positif. Perhatikan juga pesanan 10: sendirian ia menyumbang 288,8 dari 832. Pesanan besar seperti ini punya pengaruh kuat pada garis, sehingga catatannya layak diperiksa dua kali.

### Membaca koefisien

**Slope 0,889.** Di antara pesanan seperti ini, setiap tambahan satu lusin berkaitan dengan tambahan sekitar 0,89 jam kerja, atau sekitar 53 menit. Selalu sebutkan satuan. "Koefisiennya 0,889" tidak bermakna bagi Pak Hasan. "Tiap tambah selusin, kira-kira tambah 53 menit kerja" bisa langsung diperdebatkan.

**Intercept 3,80.** Secara matematis ini perkiraan jam untuk pesanan 0 lusin. Secara praktis bisa dibaca sebagai waktu persiapan: memanaskan alat, menyiapkan cetakan, membereskan. Hati-hati, karena tidak ada pesanan 0 lusin di data, bahkan tidak ada yang di bawah 5. Tafsiran "waktu persiapan 3,8 jam" adalah dugaan masuk akal yang perlu diperiksa dengan mengukur langsung, bukan temuan.

### Memakai garis untuk perkiraan

Untuk pesanan 22 lusin: 3,80 + 0,889 x 22 = sekitar 23,4 jam.

Angka ini perkiraan rata-rata, bukan janji. Pesanan 22 lusin tertentu bisa lebih cepat atau lebih lambat, dan seberapa jauh itu dibahas di bagian 7.5.

### Residual

Prediksi dan residual untuk tiap pesanan:

| Pesanan | y sebenarnya | Prediksi | Residual |
|---|---|---|---|
| 1 | 7 | 8,24 | -1,24 |
| 2 | 12 | 10,91 | 1,09 |
| 3 | 11 | 12,69 | -1,69 |
| 4 | 14 | 14,47 | -0,47 |
| 5 | 21 | 17,13 | 3,87 |
| 6 | 19 | 19,80 | -0,80 |
| 7 | 19 | 21,58 | -2,58 |
| 8 | 29 | 26,02 | 2,98 |
| 9 | 31 | 30,47 | 0,53 |
| 10 | 35 | 36,69 | -1,69 |

Lihat pesanan 5 dan 8, yang residual positifnya paling besar: keduanya memakai banyak warna (4 dan 3). Pesanan 7 yang hanya satu warna jauh lebih cepat dari garis. Residual sedang memberi petunjuk bahwa ada faktor lain. Membaca residual seperti ini adalah salah satu keterampilan paling berguna di bab ini: **sisa yang tidak dijelaskan model adalah daftar pertanyaan untuk orang lapangan**.

### Di spreadsheet

Misalkan lusin di kolom A baris 2 sampai 11, warna di kolom B, dan jam di kolom C.

```
=SLOPE(C2:C11; A2:A11)
=INTERCEPT(C2:C11; A2:A11)
=CORREL(A2:A11; C2:C11)
=RSQ(C2:C11; A2:A11)
=LINEST(C2:C11; A2:A11; TRUE; TRUE)
```

Pemisah argumen bisa koma atau titik koma, tergantung pengaturan regional. LINEST dengan argumen terakhir TRUE menampilkan tabel berisi koefisien, standard error, dan R-squared. Untuk banyak prediktor, LINEST menampilkan koefisien dalam urutan terbalik dari kolom datanya, jadi beri label dengan teliti. Excel juga punya menu Regression di Data Analysis ToolPak yang menghasilkan laporan lengkap.

## 7.4 Seberapa Baik Garisnya: R-squared dan Standard Error

### Memecah variasi

Kalau kamu tidak tahu ukuran pesanan, tebakan terbaikmu untuk jam kerja adalah rata-rata, 19,8 jam. Total kuadrat penyimpangan dari rata-rata itu disebut **SST** (total sum of squares), di sini 779,6. Setelah memakai garis, jumlah kuadrat residualnya disebut **SSE** (sum of squared errors), di sini sekitar 40,0.

```
R-squared = 1 - SSE / SST = 1 - 40,0 / 779,6 = 0,949
```

**R-squared** adalah bagian variasi y yang dijelaskan oleh model. Di sini sekitar 95% perbedaan jam kerja antar pesanan berkaitan dengan perbedaan ukuran pesanan. Pada regresi sederhana, R-squared sama dengan korelasi dikuadratkan.

### Salah paham tentang R-squared

- R-squared tinggi **tidak** berarti x menyebabkan y. Dua hal yang sama-sama naik dari tahun ke tahun bisa menghasilkan R-squared sangat tinggi.
- R-squared tinggi **tidak** berarti bentuk modelnya benar. Data melengkung pun bisa punya R-squared tinggi.
- R-squared rendah **tidak** berarti tidak berguna. Perilaku pelanggan sangat bervariasi, dan model yang menjelaskan 10% tetapi menunjukkan satu pengungkit nyata bisa bernilai.
- R-squared dari dua model dengan y berbeda tidak bisa dibandingkan langsung.

### Standard error of the estimate

Ukuran yang sering lebih berguna untuk keputusan adalah **standard error of the estimate** (di output Excel disebut Standard Error):

```
s = akar ( SSE / (n - k - 1) )
```

dengan n jumlah data dan k jumlah prediktor. Di sini s = akar (40,0 / 8) = sekitar 2,24 jam. Satuannya sama dengan y, jadi bisa langsung dibaca: perkiraan jam biasanya meleset sekitar dua jam lebih. Kalau jadwal pengiriman bisa menoleransi meleset dua jam, model ini sudah berguna. Kalau kamu harus menjanjikan selesai dalam hitungan menit, tidak.

## 7.5 Ketidakpastian pada Koefisien dan Prediksi

Sepuluh pesanan itu hanya sampel. Kalau kamu mengambil sepuluh pesanan lain, slope-nya akan sedikit berbeda. Logika ini sama dengan sampling distribution di bab 4.

### Standard error, t, dan p-value

Untuk model jam kerja:

| Suku | Koefisien | Standard error | t | p-value |
|---|---|---|---|---|
| Intercept | 3,80 | 1,49 | 2,54 | sekitar 0,03 |
| Lusin | 0,889 | 0,073 | 12,16 | kurang dari 0,001 |

**Statistik t** adalah koefisien dibagi standard error. **p-value** pada baris lusin menjawab: seandainya sebenarnya tidak ada hubungan linear (slope populasi nol), seberapa besar peluang memperoleh t sejauh ini atau lebih jauh? Seperti di bab 5, p-value kecil bukan peluang bahwa model benar, dan bukan ukuran pentingnya efek.

### Confidence interval untuk slope

```
CI 95% = b1 ± t kritis x SE
       = 0,889 ± 2,306 x 0,073
       = 0,72 sampai 1,06
```

Nilai t kritis 2,306 adalah untuk 8 derajat bebas (n - 2). Di Excel: =T.INV.2T(0,05; 8). Terjemahannya: data ini cocok dengan tambahan antara sekitar 43 menit dan 64 menit per lusin. Untuk menentukan harga jasa atau jadwal, rentang ini jauh lebih jujur daripada satu angka.

### Interval untuk prediksi

Ada dua pertanyaan yang berbeda:

- "Rata-rata semua pesanan 22 lusin butuh berapa jam?" Jawabannya **confidence interval untuk rata-rata**, relatif sempit.
- "Pesanan 22 lusin yang ini butuh berapa jam?" Jawabannya **prediction interval**, selalu lebih lebar karena memuat juga variasi antar pesanan.

Pendekatan kasar prediction interval 95% adalah prediksi ditambah dan dikurangi sekitar t kritis kali s: 23,4 ± 2,306 x 2,24, atau kira-kira 18 sampai 29 jam. Interval yang tepat sedikit lebih lebar lagi karena ketidakpastian koefisien, terutama untuk x yang jauh dari rata-rata. Untuk janji ke pelanggan, pakai ujung atas, bukan titik tengah.

### Signifikan secara statistik versus penting

Dengan ribuan data, slope sekecil apa pun bisa "signifikan". Dengan sepuluh data, efek besar bisa tidak signifikan. Selalu tanyakan dua hal terpisah: seberapa besar efeknya (koefisien dan intervalnya), dan seberapa yakin kita bahwa efek itu bukan kebetulan (p-value). Keputusan bisnis bergantung pada keduanya, dan mulai dari besarnya efek.

## 7.6 Regresi Berganda

Residual di bagian 7.3 menunjukkan jumlah warna berperan. **Regresi berganda** (multiple regression) memakai lebih dari satu prediktor:

```
y = b0 + b1 x1 + b2 x2 + ... + bk xk + e
```

Untuk data kita, hasil dari spreadsheet:

| Suku | Koefisien | Standard error | t |
|---|---|---|---|
| Intercept | -0,365 | 0,692 | -0,53 |
| Lusin | 0,907 | 0,024 | 38,38 |
| Jumlah warna | 1,917 | 0,229 | 8,38 |

R-squared naik dari 0,949 menjadi 0,995, dan s turun dari 2,24 jam menjadi 0,72 jam.

### Arti "kalau yang lain tetap"

- **Lusin 0,907**: di antara pesanan dengan jumlah warna yang sama, tambahan satu lusin berkaitan dengan tambahan sekitar 0,91 jam.
- **Warna 1,917**: di antara pesanan dengan ukuran yang sama, tambahan satu warna berkaitan dengan tambahan sekitar 1,9 jam.

Frasa "di antara ... yang sama" (atau *ceteris paribus*) adalah inti regresi berganda. Model sedang mencoba memisahkan pengaruh tiap faktor secara statistik.

Temuan warna punya arti bisnis. Kalau tiap warna tambahan memakan hampir dua jam, penawaran harga yang hanya dihitung per lusin membuat pesanan banyak warna disubsidi oleh pesanan satu warna. Apakah perlu biaya tambahan per warna? Itu keputusan harga. Cara membebankan biaya per aktivitas dibahas di C02, sedangkan regresi membantu memberi bukti besarnya.

Intercept sekarang -0,37 dan tidak berbeda nyata dari nol. Tafsiran "waktu persiapan 3,8 jam" dari model sederhana ternyata keliru: sebagian "waktu persiapan" itu sebenarnya waktu warna. Ini contoh mengapa intercept dan koefisien bisa berubah besar ketika variabel penting ditambahkan.

Perkiraan untuk 22 lusin dengan 3 warna:

```
jam = -0,365 + 0,907 x 22 + 1,917 x 3 = sekitar 25,3 jam
```

### Adjusted R-squared

R-squared tidak pernah turun ketika prediktor ditambahkan, bahkan prediktor yang tidak relevan seperti nomor urut hari lahir pelanggan. **Adjusted R-squared** memberi hukuman untuk tiap prediktor:

```
adjusted R2 = 1 - (1 - R2) x (n - 1) / (n - k - 1)
```

Untuk model dua prediktor: 1 - (1 - 0,9953) x 9 / 7 = sekitar 0,994, naik dari 0,942. Penambahan warna memang membantu.

### Variabel kategorik: dummy

Banyak faktor bisnis berupa golongan: saluran penjualan, jenis produk, ada atau tidaknya cetakan khusus. Ubah menjadi **variabel dummy** bernilai 0 atau 1. Untuk golongan dengan m pilihan, buat m - 1 dummy. Pilihan yang tidak dibuat menjadi **kelompok acuan**.

Contoh: jenis lilin ada tiga (meja, hias, aromaterapi). Buat dummy "hias" dan "aromaterapi", jadikan "meja" acuan. Kalau koefisien dummy hias 4,0 (angka ilustrasi), artinya pesanan lilin hias butuh sekitar 4 jam lebih lama daripada lilin meja dengan ukuran dan jumlah warna yang sama. Jangan memasukkan ketiga dummy sekaligus bersama intercept, karena ketiganya selalu berjumlah satu dan model tidak bisa memisahkannya.

Jangan juga memberi kode meja = 1, hias = 2, aromaterapi = 3 lalu memasukkannya sebagai angka. Itu memaksa model menganggap ada urutan dan jarak yang sama antar jenis.

### Interaksi dan hubungan melengkung

Kadang pengaruh satu faktor bergantung pada faktor lain. Misalnya tambahan warna lebih mahal pada pesanan besar. Ini ditangani dengan **interaction term**, yaitu hasil kali dua prediktor. Kalau hubungan melengkung, misalnya jam per lusin turun pada pesanan sangat besar, bisa ditambahkan x kuadrat atau dipakai logaritma. Tambahkan hanya kalau ada alasan proses yang jelas dan residualnya memang menunjukkan pola.

### Model log untuk persentase

Di analisis harga dan penjualan sering dipakai ln y dan ln x. Koefisiennya dibaca sebagai persentase: kalau koefisien ln harga adalah -1,5, kenaikan harga 1% berkaitan dengan penurunan jumlah terjual sekitar 1,5%. Itu adalah elastisitas, konsep yang dibahas di C04. Peringatannya sama: data harga historis sering bercampur dengan musim dan promosi, sehingga koefisien belum tentu mencerminkan reaksi pembeli terhadap harga.

## 7.7 Asumsi dan Cara Memeriksanya

Koefisien bisa selalu dihitung. Agar standard error, p-value, dan interval bisa dipercaya, ada asumsi yang perlu diperiksa. Cara mengingatnya: hubungan lurus, kesalahan saling bebas, sebaran kesalahan sama rata, dan kesalahan kira-kira normal.

| Asumsi | Cara memeriksa | Tanda masalah | Langkah yang mungkin |
|---|---|---|---|
| Linearity | Plot residual terhadap prediksi | Residual membentuk lengkung | Tambah suku kuadrat, transformasi |
| Independence | Plot residual menurut urutan waktu | Residual positif berkelompok, lalu negatif berkelompok | Masukkan tren atau musim, pakai metode deret waktu |
| Equal variance | Plot residual terhadap prediksi | Bentuk corong, makin besar makin menyebar | Transformasi log, standard error yang tahan heteroskedastisitas |
| Normality | Histogram atau Q-Q plot residual | Ekor panjang, miring jelas | Periksa outlier, transformasi, hati-hati pada interval prediksi |

Istilah **heteroskedasticity** berarti sebaran residual tidak sama di seluruh rentang. **Autocorrelation** berarti residual satu periode berhubungan dengan periode sebelumnya, yang sering terjadi pada data bulanan.

Selain empat itu ada syarat yang paling penting dan paling sulit diperiksa: **tidak ada faktor penting yang berhubungan dengan x yang tertinggal di e**. Ini dibahas di 7.9.

### Titik berpengaruh

Titik yang x-nya jauh dari yang lain disebut punya **leverage** tinggi. Kalau y-nya juga menyimpang, ia bisa memutar garis. Cara memeriksa yang sederhana: jalankan regresi dengan dan tanpa titik itu. Kalau kesimpulan berubah, laporkan keduanya dan cari tahu apa yang terjadi pada pesanan tersebut. Jangan menghapus titik hanya karena mengganggu. Hapus hanya kalau terbukti salah catat atau memang bukan bagian dari proses yang dipelajari, dan tulis alasannya.

### Berapa banyak data

Tidak ada angka ajaib. Patokan kasar yang sering dipakai adalah minimal 10 sampai 20 observasi per prediktor, dan lebih banyak kalau variasinya besar. Contoh sepuluh pesanan dengan dua prediktor sengaja kecil agar bisa dihitung. Untuk keputusan nyata, kumpulkan lebih banyak.

## 7.8 Multikolinearitas

Misalkan kamu menambahkan prediktor ketiga, berat parafin (kg), dengan harapan model makin baik. Datanya:

| Pesanan | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Parafin (kg) | 6,1 | 9,5 | 12,2 | 14,3 | 18,1 | 21,5 | 24,2 | 29,9 | 36,2 | 44,3 |

Hasilnya mengejutkan:

| Suku | Koefisien | Standard error | t |
|---|---|---|---|
| Intercept | -0,54 | 0,77 | -0,70 |
| Lusin | -0,55 | 2,24 | -0,25 |
| Jumlah warna | 1,97 | 0,25 | 7,83 |
| Parafin (kg) | 1,22 | 1,87 | 0,65 |

R-squared tetap tinggi, 0,996, tetapi koefisien lusin menjadi **negatif**, seakan makin banyak lilin makin cepat selesai, dan standard error-nya membengkak dari 0,024 menjadi 2,24, hampir seratus kali. Lusin dan parafin sama-sama tidak signifikan.

Penyebabnya: parafin yang dipakai hampir persis sebanding dengan jumlah lilin (korelasi sekitar 0,9999). Keduanya membawa informasi yang sama, sehingga model tidak punya dasar untuk membagi pengaruh di antara mereka. Ini disebut **multikolinearitas** (multicollinearity): prediktor saling berkorelasi kuat.

### Mengukurnya dengan VIF

**Variance inflation factor** (VIF) untuk satu prediktor didapat dengan meregresikan prediktor itu terhadap semua prediktor lain, lalu:

```
VIF = 1 / (1 - R2 dari regresi tersebut)
```

Di contoh ini VIF lusin dan parafin sekitar 8.300, sedangkan warna sekitar 1,1. Sebagai patokan kasar, VIF di atas 5 perlu diperhatikan dan di atas 10 serius. Patokan itu kebiasaan praktik, bukan hukum.

### Apa yang dirusak dan apa yang tidak

- Koefisien individual menjadi tidak stabil. Menambah atau membuang satu data bisa membalik tandanya.
- Standard error membesar, p-value jadi besar walau modelnya secara keseluruhan bagus.
- Prediksi untuk kasus yang pola prediktornya sama seperti data lama tetap bisa baik.
- Prediksi untuk kombinasi yang tidak pernah ada, misalnya 20 lusin dengan 5 kg parafin, tidak bisa dipercaya.

### Cara menangani

1. Buang salah satu, pilih yang paling mudah diukur saat prediksi dibutuhkan. Saat pelanggan bertanya, kamu tahu jumlah lusin, belum tentu berat parafin.
2. Gabungkan menjadi satu ukuran, atau ubah menjadi rasio yang bermakna, misalnya gram parafin per batang.
3. Kumpulkan data yang membuat keduanya bervariasi terpisah, misalnya produk dengan ukuran batang berbeda.
4. Kalau tujuanmu hanya memperkirakan dan polanya stabil, biarkan, tetapi jangan menafsirkan koefisiennya satu per satu.

Multikolinearitas sering muncul diam-diam di bisnis digital: belanja iklan, jumlah konten, dan jumlah email semuanya naik bersamaan saat tim sedang bersemangat. Regresi tidak bisa bilang mana yang bekerja kalau ketiganya selalu bergerak bersama. Solusi terbaik di situ adalah eksperimen.

## 7.9 Jebakan Besar

### Variabel yang terlewat

Di Studio Kanvas (usaha fiktif), seseorang meregresikan pendaftar mingguan terhadap belanja iklan dan mendapat koefisien besar. Ternyata iklan selalu dinaikkan menjelang musim peluncuran klien, saat minat memang sedang tinggi. Musim memengaruhi iklan **dan** pendaftar. Kalau musim tidak dimasukkan, pengaruhnya ikut menempel di koefisien iklan. Ini disebut **omitted variable bias**.

Uji pikiran yang berguna: "Faktor apa yang mungkin memengaruhi y dan sekaligus berkaitan dengan x?" Tanyakan kepada orang yang menjalankan prosesnya. Jawaban mereka sering lebih berharga daripada output tambahan.

### Kausalitas terbalik

Koefisien positif antara jam lembur dan jumlah cacat bisa berarti lembur menyebabkan cacat, atau cacat menyebabkan lembur untuk mengganti produk. Arah sebab tidak ditentukan oleh regresi.

### Ekstrapolasi

Data jam kerja hanya mencakup 5 sampai 37 lusin. Memperkirakan pesanan 300 lusin dengan garis yang sama adalah **ekstrapolasi**. Pada skala itu mungkin perlu dua gelombang, cetakan tambahan, atau tenaga tambahan, dan hubungannya berubah.

### Data urut waktu

Meregresikan dua deret yang sama-sama naik, misalnya penjualan lilin dan jumlah pengikut media sosial Studio Kanvas, akan menghasilkan R-squared tinggi walau tidak ada kaitan. Keduanya hanya punya tren. Peramalan data urut waktu dibahas di bab 8.

### Memancing model

Kalau kamu mencoba 30 prediktor lalu hanya menyimpan yang p-value-nya di bawah 0,05, beberapa akan lolos karena kebetulan. Ini masalah pengujian berulang. Penawarnya: tentukan prediktor berdasarkan alasan sebelum melihat hasil, dan uji model pada data yang tidak dipakai saat membangunnya.

### Regression to the mean

Kalau sebuah minggu cacatnya luar biasa tinggi lalu minggu berikutnya turun, sebagian penurunan itu wajar terjadi karena nilai ekstrem cenderung diikuti nilai yang lebih biasa. Teguran keras setelah minggu terburuk bisa tampak manjur padahal tidak berperan.

## 7.10 Membangun dan Memakai Model

Urutan kerja yang disarankan:

1. Tulis keputusan yang akan dibantu. "Menjanjikan tanggal selesai pesanan" berbeda dengan "menentukan biaya tambahan per warna".
2. Daftar calon prediktor dari pengetahuan proses, dan pastikan nilainya tersedia **saat** keputusan diambil.
3. Kumpulkan data dengan definisi operasional (bab 1).
4. Gambar diagram pencar tiap prediktor terhadap y.
5. Mulai dari model sederhana, tambahkan satu per satu dengan alasan.
6. Periksa residual, VIF, dan titik berpengaruh.
7. Uji pada data baru: simpan sebagian pesanan yang tidak dipakai membangun model, lalu lihat seberapa meleset.
8. Tulis kesimpulan dalam bahasa keputusan beserta batasnya.
9. Perbarui saat proses berubah, misalnya ganti cetakan atau tambah pekerja.

### Contoh: menguji pada pesanan baru

Misalkan setelah model dibuat, masuk empat pesanan baru yang tidak dipakai menghitung koefisien (ilustrasi terpisah).

| Lusin | Warna | Jam sebenarnya | Model satu prediktor | Model dua prediktor |
|---|---|---|---|---|
| 14 | 1 | 14 | 16,2 | 14,3 |
| 22 | 3 | 27 | 23,4 | 25,3 |
| 28 | 2 | 29 | 28,7 | 28,9 |
| 35 | 4 | 41 | 34,9 | 39,1 |

Rata-rata nilai mutlak selisihnya sekitar 3,1 jam untuk model satu prediktor dan 1,0 jam untuk model dua prediktor. Dua hal layak dicatat. Pertama, model dua prediktor tetap lebih baik pada data yang belum pernah dilihatnya, sehingga perbaikannya bukan sekadar hasil mencocokkan data lama. Kedua, meleset pada data baru (1,0 jam) lebih besar daripada yang disarankan s pada data lama (0,72 jam). Itu wajar dan hampir selalu terjadi. Kalau bedanya jauh sekali, curigai model terlalu mengikuti data lama (overfitting) atau prosesnya sudah berubah.

Perhatikan juga pesanan keempat. Keduanya meramal terlalu rendah, dan pesanan itu berada di tepi rentang data: besar sekaligus banyak warna. Mungkin ada interaksi antara ukuran dan warna. Satu titik belum cukup untuk menyimpulkan, tetapi cukup untuk dijadikan hal yang diamati.

### Membaca output yang dikirim orang lain

Saat menerima tabel regresi dari rekan, vendor, atau alat AI, ajukan pertanyaan berurutan ini:

1. Apa satu baris datanya, dari periode kapan, dan berapa banyak?
2. Apa satuan y dan tiap x?
3. Apakah tanda koefisiennya masuk akal menurut orang yang menjalankan proses?
4. Seberapa lebar confidence interval koefisien yang dipakai untuk keputusan?
5. Berapa standard error of the estimate, dan bisakah keputusan menoleransinya?
6. Apakah residualnya sudah digambar?
7. Faktor apa yang tidak dimasukkan?
8. Sudahkah diuji pada data yang tidak dipakai melatih?

Kalau jawaban nomor 1 atau 2 saja tidak bisa diberikan, jangan teruskan ke angka lainnya. Kamu tidak perlu lebih pintar daripada pembuat model untuk menanyakan ini. Sebagai pemimpin yang sudah terbiasa mendelegasikan, daftar ini adalah alat kendalimu atas pekerjaan analisis yang dikerjakan orang lain.

### Contoh ringkasan untuk pemilik usaha

> Dari sepuluh pesanan (angka ilustrasi), waktu kerja bisa diperkirakan sekitar 0,9 jam per lusin ditambah 1,9 jam per warna. Perkiraan biasanya meleset kurang dari satu jam. Model hanya berlaku untuk pesanan 5 sampai 37 lusin dan 1 sampai 4 warna dengan cara kerja sekarang. Sebelum dipakai untuk menetapkan harga, kami akan mencatat 20 pesanan lagi dan membandingkan hasilnya.

Perhatikan bahwa tidak ada kata "koefisien" atau "p-value". Angka teknis disimpan untuk yang bertanya.

### Kapan tidak perlu regresi

Regresi bukan jawaban untuk semua pertanyaan. Pertimbangkan cara yang lebih sederhana bila:

- Datanya hanya beberapa baris. Catat dulu, dan sementara itu pakai rentang dari pengalaman.
- Hasilnya hampir tidak bervariasi. Kalau semua pesanan selesai dalam dua hari, tidak ada yang perlu dijelaskan.
- Hubungannya sudah diketahui dari proses. Kebutuhan parafin dihitung dari takaran dikali jumlah batang ditambah susut. Regresi di sini paling berguna untuk **memeriksa** apakah pemakaian nyata sesuai takaran, bukan untuk menggantikan takaran.
- Keputusannya tidak akan berubah apa pun hasilnya.
- Pertanyaannya sebab-akibat dan eksperimen kecil bisa dilakukan dengan murah.

Contoh pemakaian sebagai pemeriksa: kalau takaran mengatakan 100 gram parafin per batang, tetapi slope dari catatan pemakaian terhadap jumlah batang adalah 108 gram (ilustrasi), selisih 8 gram itu adalah pertanyaan tentang susut, tumpahan, takaran yang sebenarnya dipakai, atau pencatatan stok. Lihat juga confidence interval-nya sebelum menyimpulkan ada pemborosan, dan bawa temuan itu ke ayahmu sebagai pertanyaan, bukan tuduhan.

## 7.11 Studi Kasus

### Kasus 1: Jadwal janji di Pelita Jaya (fiktif, angka ilustrasi)

Dina ingin berhenti menjanjikan tanggal kirim berdasarkan perasaan. Ia memakai model dua prediktor untuk sebuah pesanan 30 lusin, 4 warna:

```
jam = -0,365 + 0,907 x 30 + 1,917 x 4 = sekitar 34,5 jam
```

Kalau kapasitas yang benar-benar tersedia untuk pesanan itu 14 jam kerja per hari (dua pekerja, masing-masing 7 jam), dibutuhkan sekitar 2,5 hari kerja. Dengan cadangan sekitar dua kali s (kurang lebih 1,5 jam) dan waktu pendinginan yang tidak termasuk jam kerja, Dina menjanjikan 4 hari, bukan 2,5.

Pak Hasan keberatan: "Kalau cuacanya lembap, penyelesaiannya lebih lama." Itu masukan yang sangat baik. Cuaca tidak ada di model, dan jika memang berpengaruh, ia akan muncul sebagai residual besar pada hari-hari tertentu. Dina menambahkan kolom "kondisi cuaca" di lembar catat. Model tidak menggantikan pengetahuan ayahnya. Model menjadi tempat pengetahuan itu dituliskan dan diuji.

### Kasus 2: Konten panjang di Studio Kanvas (fiktif, angka ilustrasi)

Tim media Studio Kanvas meregresikan waktu baca terhadap panjang artikel dari 120 artikel dan menemukan koefisien positif. Usulnya: semua artikel dipanjangkan. Sebelum setuju, pemimpin tim bertanya tiga hal. Pertama, apakah waktu baca yang lebih lama wajar saja karena teksnya lebih panjang? Ya, sehingga ukuran yang lebih tepat mungkin persentase artikel yang dibaca sampai selesai. Kedua, siapa yang menulis artikel panjang? Ternyata penulis paling berpengalaman, jadi kualitas penulis tercampur di dalamnya. Ketiga, topik apa yang dipanjangkan? Kebanyakan topik teknis yang pembacanya memang tekun. Setelah penulis dan topik dimasukkan sebagai dummy, koefisien panjang mengecil jauh. Keputusan akhirnya: uji lewat eksperimen kecil, topik sama dalam dua panjang.

### Kasus 3: Tanda yang "salah" (fiktif)

Sebuah toko daring fiktif meregresikan penjualan harian terhadap harga dan menemukan koefisien **positif**: makin mahal makin laku. Sebelum percaya, lihat cara harga ditentukan: toko menaikkan harga saat permintaan ramai dan memberi diskon saat sepi. Harga bereaksi terhadap permintaan, bukan sebaliknya. Tanda koefisien yang bertentangan dengan akal sehat adalah alarm untuk memeriksa cara data terbentuk, bukan izin untuk menaikkan harga.

### Catatan untuk ketiga kasus

Pola yang sama muncul tiga kali. Regresi memberi angka yang tampak meyakinkan, lalu satu pertanyaan tentang **cara data itu terbentuk** mengubah tafsirannya. Siapa yang menentukan nilai x, kapan, dan berdasarkan apa? Kalau x dipilih orang sebagai reaksi terhadap sesuatu yang juga memengaruhi y, koefisiennya tercampur. Jam kerja pesanan relatif aman karena jumlah lusin ditentukan pelanggan sebelum pekerjaan dimulai. Panjang artikel, harga, dan belanja iklan jauh lebih rawan karena ditentukan oleh timmu sendiri berdasarkan penilaian.

## 7.12 Kesalahan Umum

- Menghitung regresi tanpa melihat diagram pencar.
- Membaca koefisien tanpa satuan, atau lupa frasa "kalau yang lain tetap" pada regresi berganda.
- Menganggap R-squared tinggi sebagai bukti sebab-akibat atau bukti model bagus.
- Menafsirkan intercept yang jauh di luar rentang data sebagai fakta.
- Menambah prediktor sampai R-squared tampak indah, tanpa melihat adjusted R-squared atau menguji pada data baru.
- Mengabaikan korelasi antar prediktor lalu memperdebatkan tanda koefisien yang tidak stabil.
- Memasukkan kategori sebagai angka 1, 2, 3.
- Menghapus outlier tanpa mencari tahu asalnya.
- Memakai prediktor yang baru diketahui setelah hasil terjadi, misalnya memperkirakan lama pengerjaan dengan jumlah jam lembur pesanan itu.
- Memberi satu angka prediksi tanpa rentang.

## Rangkuman

- Regresi merangkum hubungan antara hasil y dan satu atau beberapa prediktor x. Tujuannya bisa menggambarkan, memperkirakan, atau menjelaskan sebab, dan yang terakhir butuh desain yang baik.
- OLS memilih garis dengan jumlah kuadrat residual terkecil. Slope dibaca sebagai perubahan y per satu satuan x.
- R-squared adalah bagian variasi yang dijelaskan. Standard error of the estimate memberi tahu besar meleset dalam satuan y.
- Koefisien punya ketidakpastian. Lihat confidence interval, bukan hanya p-value. Untuk satu kasus baru, pakai prediction interval.
- Regresi berganda membaca pengaruh tiap prediktor dengan yang lain dianggap tetap. Kategori masuk lewat dummy.
- Periksa residual untuk linearitas, kebebasan, sebaran seragam, dan normalitas.
- Multikolinearitas membuat koefisien tidak stabil walau R-squared tinggi. VIF membantu mendeteksinya.
- Variabel terlewat, kausalitas terbalik, ekstrapolasi, dan memancing model adalah sumber kesimpulan yang salah.

## Glosarium

| Istilah | Arti singkat |
|---|---|
| Dependent / independent variable | Hasil yang dijelaskan / faktor penjelas |
| Scatter plot | Diagram titik dua variabel |
| Correlation coefficient | Kekuatan hubungan linear, -1 sampai 1 |
| Intercept / slope | Nilai saat x nol / perubahan y per satuan x |
| Residual | Nilai sebenarnya dikurangi prediksi |
| Ordinary least squares | Metode meminimalkan jumlah kuadrat residual |
| R-squared / adjusted R-squared | Bagian variasi dijelaskan / versi yang menghukum tambahan prediktor |
| Standard error of the estimate | Besar meleset tipikal model |
| Prediction interval | Rentang untuk satu kasus baru |
| Dummy variable | Penanda 0 atau 1 untuk kategori |
| Multicollinearity / VIF | Prediktor saling berkorelasi / ukurannya |
| Heteroskedasticity | Sebaran residual tidak seragam |
| Autocorrelation | Residual berhubungan antar waktu |
| Omitted variable bias | Bias karena faktor penting tidak dimasukkan |
| Extrapolation | Prediksi di luar rentang data |

## Soal Latihan

Kunci ada di file terpisah. Kerjakan dulu sebelum membuka.

### Bagian A: Konsep

**A1.** Seorang rekan berkata, "R-squared 0,92, berarti iklan terbukti menaikkan penjualan." Jelaskan dua alasan mengapa kesimpulan itu belum sah.

**A2.** Apa bedanya koefisien "lusin" pada regresi sederhana dengan pada regresi berganda yang juga memuat jumlah warna?

**A3.** Mengapa prediction interval lebih lebar daripada confidence interval untuk rata-rata pada x yang sama?

**A4.** Sebuah model memuat jumlah karyawan dan total jam kerja sebagai prediktor, keduanya tidak signifikan, tetapi R-squared 0,88. Apa yang kamu curigai dan bagaimana memeriksanya?

**A5.** Kategori saluran penjualan ada empat: toko, reseller, daring, pameran. Berapa dummy yang dibuat dan bagaimana membaca koefisien "daring" bila "toko" menjadi acuan?

### Bagian B: Hitungan

**B1.** Studio Kanvas (fiktif, angka ilustrasi terpisah) mencatat enam minggu: belanja iklan dalam juta rupiah x = 1, 2, 3, 4, 5, 6 dan jumlah pendaftar y = 12, 15, 19, 20, 26, 28. Hitung slope, intercept, dan persamaannya. Tafsirkan.

**B2.** Untuk data B1, SST = 190 dan SSE = 4,34. Hitung R-squared dan standard error of the estimate.

**B3.** Standard error slope pada B1 adalah 0,249 dan t kritis untuk 4 derajat bebas adalah 2,776. Susun confidence interval 95% untuk slope. Kalau satu pendaftar menghasilkan margin kontribusi Rp 400.000 (ilustrasi), apakah tambahan Rp 1 juta iklan menguntungkan menurut data ini? Sebutkan asumsimu.

**B4.** Model jam kerja: jam = -0,365 + 0,907 lusin + 1,917 warna. Perkirakan jam untuk 16 lusin dan 2 warna. Kalau pesanan itu ternyata butuh 20 jam, berapa residualnya dan apa yang akan kamu tanyakan?

**B5.** Sebuah model dengan n = 25 dan 4 prediktor punya R-squared 0,60. Model lain pada data sama dengan 9 prediktor punya R-squared 0,64. Hitung adjusted R-squared keduanya. Mana yang kamu pilih?

**B6.** Regresi satu prediktor terhadap prediktor lain menghasilkan R-squared 0,90. Berapa VIF-nya dan apa artinya?

### Bagian C: Kasus

**C1. "Pekerja baru bikin cacat."** Sebuah usaha lilin fiktif meregresikan persentase cacat harian terhadap jumlah pekerja baru yang hadir dan mendapat koefisien positif yang signifikan. Pemilik ingin berhenti merekrut. Pekerja baru ternyata hampir selalu ditambahkan pada minggu pesanan membludak. Jelaskan masalahnya, variabel yang perlu dimasukkan, dan cara mengumpulkan bukti yang lebih kuat.

**C2. "Model yang terlalu rapi."** Seorang analis menyajikan model penjualan bulanan dengan 14 bulan data, 9 prediktor, dan R-squared 0,99. Sebutkan setidaknya tiga kekhawatiranmu dan apa yang kamu minta sebelum model dipakai untuk menetapkan target.

## Tugas Lapangan: Model Pertama dari Catatanmu

Sasarannya satu model sederhana yang jujur, bukan model hebat. Alokasikan dua sampai empat minggu.

### Langkah 1: Pilih pertanyaan

Contoh untuk pabrik lilin: berapa jam kerja atau berapa hari sebuah pesanan. Contoh untuk usaha software atau media: berapa jam mengerjakan sebuah fitur atau konten. Pilih yang hasilnya akan dipakai untuk satu keputusan.

### Langkah 2: Wawancara proses

Tanyakan kepada ayahmu atau anggota tim: faktor apa yang membuat pekerjaan lebih lama? Catat semua, lalu pilih dua atau tiga yang bisa diukur sebelum pekerjaan dimulai.

### Langkah 3: Lembar catat

| Tanggal | Pekerjaan | Hasil (jam) | Faktor 1 | Faktor 2 | Catatan kejadian tidak biasa |
|---|---|---|---|---|---|
| | | | | | |

Kumpulkan minimal 20 baris. Catat juga perkiraan awal orang yang berpengalaman sebelum pekerjaan dimulai.

### Langkah 4: Analisis

Gambar diagram pencar, jalankan regresi, periksa residual, dan hitung korelasi antar prediktor. Bandingkan meleset model dengan meleset perkiraan orang berpengalaman. Kalau orangnya lebih akurat, itu temuan penting: cari tahu apa yang mereka tahu dan belum ada di kolommu.

### Langkah 5: Laporan satu halaman

Tulis pertanyaan, persamaan dalam kalimat biasa, besar meleset tipikal, batas pemakaian, dan langkah berikutnya. Kirim kepada Claude sebagai dosen untuk dinilai.

## Bacaan Lanjutan

- David R. Anderson dkk., *Statistics for Business and Economics*. Bab-bab regresi memberi penjelasan formal dan latihan.
- Charles Wheelan, *Naked Statistics*. Pengantar santai tentang regresi dan cara ia bisa disalahgunakan.
- Gareth James, Daniela Witten, Trevor Hastie, dan Robert Tibshirani, *An Introduction to Statistical Learning*. Untuk yang ingin melihat regresi sebagai pintu ke machine learning.

Di bab berikutnya kamu akan menghadapi data yang urutannya penting: memperkirakan penjualan bulan depan dari pola masa lalu.
