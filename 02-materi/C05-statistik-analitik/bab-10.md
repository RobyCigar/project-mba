# Bab 10. Analitik Terapan dan AI

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu bisa:

1. Membedakan korelasi dan kausalitas, lalu menyebutkan penjelasan alternatif untuk sebuah pola di data.
2. Mengenali confounding, reverse causality, selection bias, regression to the mean, dan Simpson's paradox.
3. Memilih cara yang layak untuk menguji sebab-akibat, dengan atau tanpa eksperimen.
4. Menjelaskan cara kerja dasar machine learning: data latih, data uji, overfitting, dan baseline.
5. Membaca confusion matrix dan memilih ambang keputusan berdasarkan biaya dan manfaat.
6. Menilai usulan proyek analitik atau AI sebelum mengeluarkan uang.
7. Menyusun tata kelola data sederhana untuk usaha kecil.

## Cara Belajar Bab Ini

Alokasikan sekitar 9 jam. Bab ini lebih sedikit rumus dan lebih banyak pertimbangan. Latar Sistem Informasimu berguna di sini: basis data, hak akses, dan integrasi sistem bukan hal baru. Yang perlu dilatih adalah kebiasaan bertanya "dari mana angka ini datang" dan "apa yang akan berubah kalau kita bertindak".

Modal yang dipakai: statistik deskriptif (bab 1), peluang bersyarat (bab 2), sampling dan bias (bab 4), pengujian hipotesis (bab 5), eksperimen (bab 6), regresi (bab 7), forecasting (bab 8), dan analisis keputusan (bab 9).

## 10.1 Tiga Jenis Pertanyaan

Sebelum membuka data, tentukan jenis pertanyaanmu. Metode dan standar buktinya berbeda.

| Jenis | Pertanyaan | Contoh di usaha | Alat yang umum |
|---|---|---|---|
| Deskriptif | Apa yang terjadi? | Berapa lusin terjual per bulan? | Ringkasan, grafik |
| Prediktif | Apa yang kemungkinan terjadi? | Pelanggan mana yang mungkin berhenti? | Forecasting, regresi, machine learning |
| Kausal | Apa yang terjadi kalau kita melakukan sesuatu? | Apakah diskon menaikkan penjualan? | Eksperimen, perbandingan yang dirancang |

Kebingungan paling umum adalah memakai jawaban prediktif untuk pertanyaan kausal. Model bisa sangat tepat menebak bahwa pelanggan yang sering menghubungi dukungan cenderung berhenti berlangganan. Itu tidak berarti melarang mereka menghubungi dukungan akan membuat mereka bertahan. Kontak dukungan adalah gejala masalah, bukan penyebab kepergiannya.

Uji cepatnya: kalau keputusanmu adalah "mengubah X supaya Y berubah", kamu butuh bukti kausal. Kalau keputusanmu "bersiap untuk Y" atau "memilih siapa yang dihubungi lebih dulu", prediksi mungkin cukup.

## 10.2 Korelasi

**Korelasi** adalah kecenderungan dua variabel bergerak bersama. Ukuran yang paling sering dipakai adalah **Pearson correlation coefficient**, ditulis r, bernilai antara -1 dan +1.

- r mendekati +1: keduanya cenderung naik bersama mengikuti garis lurus.
- r mendekati -1: satu naik, yang lain turun mengikuti garis lurus.
- r mendekati 0: tidak ada hubungan **linear** yang jelas.

Di Excel, rumusnya CORREL(rentang_x; rentang_y). Pada regresi sederhana (bab 7), R-squared sama dengan r dikuadratkan. Jadi r = 0,5 berarti hanya sekitar 25% variasi Y yang terkait secara linear dengan X.

Contoh (angka ilustrasi terpisah): jam promosi per minggu dan pesanan masuk selama delapan minggu.

| Jam promosi | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|
| Pesanan | 21 | 24 | 30 | 31 | 38 | 40 | 45 | 49 |

r = 0,99. Sangat erat. Apakah berarti menambah jam promosi akan menambah pesanan? Belum tentu. Kalau delapan minggu itu berjalan menuju musim hari raya, pesanan naik karena musim, dan jam promosi juga ditambah karena orang tahu musim sedang datang.

### Empat peringatan tentang r

1. **Hanya linear.** Hubungan berbentuk huruf U bisa menghasilkan r mendekati nol padahal hubungannya kuat.
2. **Peka terhadap outlier.** Satu titik ekstrem bisa menciptakan atau menghapus korelasi. Selalu lihat scatter plot, ingat Anscombe's quartet di bab 1.
3. **Tren palsu.** Dua hal yang sama-sama naik dari waktu ke waktu akan tampak berkorelasi walaupun tidak berhubungan. Untuk data urut waktu, bandingkan juga perubahan antar-periode, bukan hanya levelnya.
4. **Sampel kecil.** Dengan sedikit data, r besar bisa muncul kebetulan. Kalau kamu memeriksa puluhan pasangan variabel, beberapa akan tampak menarik hanya karena kebetulan (masalah multiple testing dari bab 5).

### Membaca korelasi di lapangan

Misalkan kamu membuat tabel korelasi dari catatan harian produksi (angka ilustrasi terpisah):

| Pasangan variabel | r | Pertanyaan lanjutan |
|---|---|---|
| Suhu ruang dan jumlah retak | -0,45 | Apakah ruang dingin mempercepat pendinginan? |
| Lama lembur dan jumlah retak | 0,38 | Apakah lembur terjadi di hari tertentu atau musim tertentu? |
| Jumlah produksi dan jumlah retak | 0,70 | Tentu saja: makin banyak dibuat, makin banyak yang retak |

Baris ketiga adalah jebakan yang sering lolos. Jumlah retak ikut besar karena jumlah produksinya besar. Ukuran yang benar adalah **tingkat** retak, yaitu retak dibagi produksi. Sebaliknya, membandingkan dua rasio yang berpenyebut sama juga bisa menghasilkan korelasi semu. Sebelum menghitung r, tanyakan apakah satuannya membandingkan hal yang adil.

Tabel korelasi paling berguna sebagai daftar dugaan yang akan diperiksa, bukan daftar temuan. Tulis untuk tiap angka yang menarik: mekanisme apa yang mungkin, siapa di usaha yang bisa membenarkan atau membantahnya, dan data apa yang akan membedakan penjelasan-penjelasannya.

## 10.3 Mengapa Korelasi Bukan Kausalitas

Kalau A dan B berkorelasi, setidaknya ada lima penjelasan.

| Penjelasan | Arti | Contoh (ilustrasi) |
|---|---|---|
| A menyebabkan B | Seperti dugaanmu | Suhu tuang terlalu tinggi membuat lilin retak |
| B menyebabkan A | **Reverse causality** | Toko yang penjualannya tinggi diberi lebih banyak materi promosi |
| C menyebabkan keduanya | **Confounding** | Musim ramai menaikkan lembur dan cacat |
| Cara data terpilih | **Selection bias** | Hanya pelanggan yang bertahan yang mengisi survei |
| Kebetulan | Variasi acak | Penjualan naik tiap kali kamu memakai baju tertentu |

### Confounding

**Confounder** adalah variabel ketiga yang memengaruhi dugaan sebab dan akibat sekaligus. Misalkan data menunjukkan minggu dengan lembur banyak punya tingkat cacat tinggi. Kesimpulan "lembur membuat karyawan lelah dan ceroboh" masuk akal. Tetapi minggu lembur juga minggu ramai, saat cetakan dipakai lebih cepat dan lilin dikeluarkan sebelum cukup dingin. Kalau penyebab utamanya waktu pendinginan, membatasi lembur tidak akan memperbaiki apa pun.

Cara awal memeriksanya: bandingkan **di dalam kelompok** confounder. Pada minggu ramai saja, apakah hari dengan lembur tetap lebih banyak cacatnya? Cara lain: masukkan confounder sebagai variabel kontrol dalam regresi berganda (bab 7). Keduanya hanya mengendalikan confounder yang kamu pikirkan dan kamu catat. Yang tidak tercatat tetap bersembunyi.

### Reverse causality

Studio Kanvas (fiktif) melihat pengguna yang memakai fitur templat lebih jarang berhenti berlangganan. Mungkin templat membuat orang betah. Mungkin juga orang yang sudah berniat bertahan lebih rajin menjelajahi fitur. Kalau arah kedua yang benar, memaksa semua pengguna baru memakai templat tidak banyak gunanya.

Urutan waktu membantu: sebab harus mendahului akibat. Tetapi urutan waktu saja tidak cukup, karena niat bisa sudah ada sebelum tindakan terlihat.

### Selection bias dan survivorship bias

Kalau kamu hanya mempelajari usaha yang sukses untuk mencari rahasia sukses, kamu tidak melihat usaha gagal yang mungkin melakukan hal yang sama. Ini **survivorship bias**. Di usahamu: bertanya kepada pelanggan lama mengapa mereka suka lilinmu tidak menjelaskan mengapa pelanggan lain pergi.

### Regression to the mean

Hasil yang sangat ekstrem cenderung diikuti hasil yang lebih dekat ke rata-rata, tanpa sebab apa pun, karena sebagian ekstremnya berasal dari keberuntungan. Ini **regression to the mean**.

Skenario yang sering terjadi: bulan dengan cacat terburuk diikuti teguran keras, lalu bulan berikutnya membaik. Orang menyimpulkan teguran itu manjur. Padahal setelah bulan terburuk, perbaikan adalah hal yang paling mungkin terjadi, ditegur atau tidak. Sebaliknya, pujian setelah bulan terbaik tampak "membuat karyawan malas". Keduanya ilusi yang berbahaya untuk cara memimpin. Periksa lewat kelompok pembanding atau deretan data yang lebih panjang (control chart sederhana, lihat bab 3).

## 10.4 Simpson's Paradox

Pola yang terlihat pada data gabungan bisa berbalik ketika data dipecah per kelompok. Ini **Simpson's paradox**.

Pelita Jaya membandingkan dua pemasok parafin (angka ilustrasi terpisah). Cacat dicatat per 1.000 lilin dari tiap pemasok.

| Jenis lilin | Pemasok A: cacat / diperiksa | Tingkat A | Pemasok B: cacat / diperiksa | Tingkat B |
|---|---|---|---|---|
| Polos | 20 / 800 | 2,5% | 4 / 200 | 2,0% |
| Hias | 16 / 200 | 8,0% | 56 / 800 | 7,0% |
| Gabungan | 36 / 1.000 | 3,6% | 60 / 1.000 | 6,0% |

Pemasok B lebih baik untuk lilin polos dan lebih baik untuk lilin hias, tetapi lebih buruk secara gabungan. Tidak ada yang salah hitung. Lilin hias memang lebih rawan cacat, dan sebagian besar bahan dari B dipakai untuk lilin hias. Perbandingan gabungan sebenarnya membandingkan campuran produk, bukan mutu pemasok.

Di sini angka per jenis yang lebih relevan untuk memilih pemasok, karena jenis lilin ditentukan sebelum dan terlepas dari mutu bahan. Ini tidak berarti data yang dipecah selalu benar. Yang menentukan adalah cerita sebab-akibatnya. Kalau variabel pemecah justru **akibat** dari hal yang diuji (misalnya lilin turun kelas menjadi polos karena bahannya buruk), memecahnya malah menyesatkan.

Kebiasaan praktisnya: sebelum membandingkan dua rata-rata atau dua persentase, tanyakan apakah komposisi keduanya sama. Komposisi produk, wilayah, saluran penjualan, pelanggan baru atau lama.

### Memeriksanya dengan pivot table

Kalau datamu satu baris per lilin atau per batch, dengan kolom pemasok, jenis lilin, jumlah diperiksa, dan jumlah cacat, buat pivot table dengan pemasok di baris. Jumlahkan diperiksa dan cacat, lalu hitung tingkatnya dari kedua jumlah itu. Setelah itu tambahkan jenis lilin ke kolom dan lihat apakah urutannya berubah.

Jangan merata-ratakan persentase antarbaris. Rata-rata sederhana dari 2,5% dan 8,0% adalah 5,25%, padahal tingkat gabungan pemasok A 3,6%, karena 80% bahannya dipakai untuk lilin polos. Jumlahkan pembilang dan penyebut lebih dulu.

Kalau kamu ingin satu angka perbandingan yang adil, terapkan tingkat tiap pemasok pada **campuran produk yang sama**, misalnya separuh polos dan separuh hias. Pemasok A menjadi 0,5 x 2,5% + 0,5 x 8,0% = 5,25%, pemasok B menjadi 0,5 x 2,0% + 0,5 x 7,0% = 4,5%. Cara ini disebut **standardization**. B unggul, sesuai dengan perbandingan per jenis. Sebelum pindah pemasok, tetap periksa ketidakpastiannya (bab 4 dan 5): jumlah cacat lilin polos dari B hanya 4, sehingga angkanya mudah berubah.

## 10.5 Menguji Sebab-Akibat

### Menggambar dugaan

Sebelum memilih metode, gambar dugaan hubungannya sebagai panah. Misalnya:

```
musim ramai ---> lembur
musim ramai ---> pendinginan dipersingkat ---> cacat
lembur ---> kelelahan ---> cacat
```

Diagram seperti ini memaksa asumsi terlihat. Ia juga menunjukkan variabel apa yang harus dicatat. Ajak ayahmu menggambarnya: orang yang menguasai proses sering tahu jalur sebab yang tidak pernah muncul di spreadsheet.

### Eksperimen

Cara terkuat adalah mengacak: siapa atau apa yang mendapat perlakuan ditentukan undian, sehingga confounder, yang diketahui maupun tidak, tersebar rata secara rata-rata. Desain, ukuran sampel, dan jebakannya ada di bab 6. Untuk pabrik, acak per batch atau per hari, bukan per selera.

### Ketika tidak bisa mengacak

Beberapa hal tidak praktis diacak, misalnya memindahkan lokasi produksi. Alternatifnya berupa **quasi-experiment**, perbandingan yang dirancang agar mendekati eksperimen.

Salah satu yang mudah dipakai adalah **difference-in-differences**: bandingkan perubahan di kelompok yang diberi perlakuan dengan perubahan di kelompok pembanding pada periode yang sama.

Contoh (angka ilustrasi terpisah): cara pendinginan baru dipakai di meja cetak 1, sedangkan meja cetak 2 tetap memakai cara lama.

| Meja | Cacat sebelum | Cacat sesudah | Perubahan |
|---|---|---|---|
| 1 (cara baru) | 6,0% | 3,0% | -3,0 poin |
| 2 (cara lama) | 5,5% | 4,5% | -1,0 poin |

Perbandingan sebelum-sesudah di meja 1 memberi penurunan 3 poin. Tetapi meja 2 juga membaik 1 poin tanpa perubahan apa pun, mungkin karena cuaca atau bahan. Perkiraan efek cara baru adalah -3,0 - (-1,0) = **-2,0 poin persentase**.

Metode ini bersandar pada asumsi bahwa tanpa perlakuan, kedua kelompok akan berubah dengan arah dan besar yang sama (**parallel trends**). Periksa dengan melihat beberapa periode sebelum perubahan. Perhatikan juga apakah karyawan meja 2 ikut meniru cara baru, yang akan mengaburkan selisihnya.

Cara lain yang perlu kamu kenal namanya:

- **Natural experiment**: kejadian luar membagi kelompok hampir secara acak, misalnya listrik padam hanya di satu shift.
- **Matching**: membandingkan unit yang mirip pada ciri-ciri penting.
- **Interrupted time series**: melihat apakah ada lompatan atau perubahan kemiringan tepat saat intervensi.

### Kekuatan bukti

Dari lemah ke kuat: cerita satu kejadian, perbandingan sebelum-sesudah, perbandingan antarkelompok tanpa kontrol, perbandingan dengan kontrol variabel, quasi-experiment yang asumsinya diperiksa, dan eksperimen acak yang dijalankan dengan benar. Tidak setiap keputusan butuh tingkat tertinggi. Keputusan murah dan bisa dibatalkan boleh jalan dengan bukti lemah asalkan hasilnya dipantau. Keputusan mahal dan sulit dibatalkan perlu bukti lebih kuat. Pakai logika nilai informasi dari bab 9.

## 10.6 Pengantar Machine Learning

**Machine learning** adalah cara membuat program yang belajar pola dari contoh, alih-alih diberi aturan satu per satu. Alat di bab ini dijelaskan di tingkat konsep, cukup untuk mengambil keputusan dan bertanya kepada orang teknis. Model ekonomi dan bisnis AI dibahas di AIM2.

### Jenis utama

| Jenis | Data contoh | Tugas | Contoh |
|---|---|---|---|
| Supervised, regresi | Ada jawaban berupa angka | Menebak angka | Perkiraan nilai pesanan |
| Supervised, klasifikasi | Ada jawaban berupa kategori | Menebak kelas | Akan berhenti atau tidak |
| Unsupervised | Tidak ada jawaban | Mencari struktur | Mengelompokkan pelanggan |

Kolom masukan disebut **feature**, jawaban yang ingin ditebak disebut **label** atau target. Regresi di bab 7 adalah salah satu bentuk paling sederhana supervised learning, dengan penekanan berbeda: di bab 7 kamu menafsirkan koefisien, di sini yang diutamakan ketepatan tebakan pada data baru.

Model yang sering kamu dengar namanya antara lain logistic regression (menghasilkan peluang untuk kelas), decision tree (serangkaian pertanyaan ya atau tidak), random forest dan gradient boosting (gabungan banyak pohon), serta neural network. Untuk data tabel berukuran kecil, model sederhana sering sudah bersaing dan lebih mudah dijelaskan.

### Data latih dan data uji

Model yang dinilai pada data yang sama dengan data belajarnya seperti murid yang diuji dengan soal yang sudah dibagikan kuncinya. Karena itu data dibagi:

- **Training set**: tempat model belajar.
- **Validation set**: untuk memilih model dan pengaturannya.
- **Test set**: disimpan dan dipakai sekali di akhir untuk menaksir kinerja.

Untuk data urut waktu, jangan bagi secara acak. Latih pada periode lama dan uji pada periode sesudahnya, seperti pemakaian nyata. **Cross-validation**, membagi data beberapa kali secara bergiliran, membantu saat data sedikit.

### Overfitting

**Overfitting** terjadi ketika model menghafal kebisingan data latih. Kinerjanya cemerlang di data latih dan jeblok di data baru.

| Model (ilustrasi) | Galat rata-rata data latih | Galat rata-rata data uji |
|---|---|---|
| Terlalu sederhana | 18% | 19% |
| Sedang | 9% | 11% |
| Sangat rumit | 1% | 24% |

Model ketiga paling buruk untuk dipakai, walaupun paling mengesankan di presentasi. Kalau ada yang hanya menunjukkan angka data latih, minta angka data uji.

### Data leakage

**Data leakage** terjadi ketika model diam-diam memakai informasi yang tidak akan tersedia saat menebak. Contoh: model penebak pelanggan berhenti memakai kolom "tanggal pengembalian dana", yang baru terisi setelah pelanggan berhenti. Akurasinya luar biasa, dan sama sekali tidak berguna. Tanyakan untuk tiap feature: apakah nilai ini sudah diketahui pada saat tebakan harus dibuat?

### Baseline

Selalu bandingkan dengan cara paling bodoh yang masuk akal. Untuk forecasting: "sama dengan periode lalu" atau "sama dengan musim yang sama tahun lalu" (bab 8). Untuk klasifikasi: tebak kelas terbanyak. Model yang tidak mengalahkan baseline dengan selisih berarti tidak layak dipelihara.

### Unsupervised: mengelompokkan pelanggan

Tanpa label, algoritma **clustering** seperti k-means mencari kelompok yang anggotanya mirip. Untuk pelanggan, ciri yang sering dipakai adalah **RFM**: recency (kapan terakhir membeli), frequency (seberapa sering), dan monetary (berapa nilainya).

Kamu bisa mendapat manfaat yang sama tanpa algoritma. Beri tiap pelanggan nilai 1 sampai 3 untuk masing-masing R, F, dan M, lalu lihat polanya (ilustrasi):

| Kelompok | Ciri | Tindakan yang mungkin |
|---|---|---|
| Langganan inti | Baru membeli, sering, nilai besar | Jaga pelayanan, tanyakan kebutuhan musim depan |
| Mulai menjauh | Dulu sering, sekarang lama tidak membeli | Hubungi dan tanyakan alasannya |
| Sesekali | Jarang, nilai kecil | Cukup komunikasi berbiaya rendah |

Kelompok hasil clustering bukan kenyataan yang ditemukan, melainkan cara membagi yang bergantung pada ciri yang dipilih, skalanya, dan jumlah kelompok yang diminta. Ujinya: apakah tiap kelompok membuatmu bertindak berbeda? Kalau tidak, pengelompokannya hanya hiasan. Pemakaian segmentasi untuk strategi pemasaran dibahas di C06.

### Alur membangun model pertama

Kalau Studio Kanvas benar-benar membangun model pelanggan berhenti, urutannya kira-kira begini:

1. Definisikan "berhenti", misalnya tidak memperpanjang dalam 14 hari setelah jatuh tempo (ilustrasi).
2. Tentukan kapan tebakan dibuat, misalnya tujuh hari sebelum jatuh tempo.
3. Kumpulkan feature yang sudah diketahui pada saat itu saja.
4. Bagi data menurut waktu: bulan-bulan lama untuk latih, bulan terbaru untuk uji.
5. Tetapkan baseline, misalnya aturan "tandai yang tidak masuk selama 14 hari".
6. Latih model sederhana, lalu bandingkan dengan aturan itu pada data uji.
7. Pilih ambang berdasarkan biaya dan manfaat, lalu uji tindakannya dengan kelompok yang diacak.

Sebagian besar waktu habis di langkah 1 sampai 3. Kalau jumlah pelanggan yang berhenti hanya belasan, berhentilah di aturan sederhana dan hubungi mereka satu per satu. Percakapan dengan belasan orang itu kemungkinan mengajarkan lebih banyak daripada model apa pun.

## 10.7 Menilai Klasifikasi dan Memilih Ambang

Studio Kanvas (fiktif) membuat model untuk menandai pelanggan yang berisiko berhenti bulan depan. Data uji berisi 1.000 pelanggan, 100 di antaranya benar berhenti (angka ilustrasi terpisah). Model menandai 150.

**Confusion matrix**:

| | Benar berhenti | Benar bertahan | Total |
|---|---|---|---|
| Ditandai | 60 (true positive) | 90 (false positive) | 150 |
| Tidak ditandai | 40 (false negative) | 810 (true negative) | 850 |
| Total | 100 | 900 | 1.000 |

Ukuran utamanya:

```
Accuracy  = (60 + 810) / 1.000 = 87%
Precision = 60 / 150 = 40%   (dari yang ditandai, berapa yang benar)
Recall    = 60 / 100 = 60%   (dari yang berhenti, berapa yang tertangkap)
```

Model yang selalu menebak "bertahan" punya accuracy 90%, lebih tinggi daripada 87%, tetapi tidak menangkap satu pun. Pada kejadian yang jarang, accuracy menyesatkan. Ini saudara dekat base rate neglect di bab 2. Recall sama dengan sensitivity, sedangkan precision sama dengan posterior yang kamu hitung dengan Bayes.

### Dari skor ke tindakan

Model klasifikasi biasanya mengeluarkan skor atau peluang. **Threshold** (ambang) menentukan mulai skor berapa seseorang ditandai. Menurunkan ambang menaikkan recall dan biasanya menurunkan precision.

Ambang bukan urusan teknis saja. Ia keputusan bisnis. Misalkan menghubungi satu pelanggan yang ditandai berbiaya Rp 50.000, peluang tawaran itu menyelamatkan pelanggan yang memang mau berhenti 30%, dan nilai pelanggan yang terselamatkan Rp 1.000.000 (ilustrasi).

| Ambang | Ditandai | Benar berhenti | Manfaat | Biaya | Bersih |
|---|---|---|---|---|---|
| Ketat | 60 | 36 | 36 x 0,3 x 1 juta = 10,8 juta | 3 juta | 7,8 juta |
| Sedang | 150 | 60 | 18 juta | 7,5 juta | 10,5 juta |
| Longgar | 300 | 80 | 24 juta | 15 juta | 9 juta |

Ambang sedang paling menguntungkan walaupun precision ambang ketat paling tinggi dan recall ambang longgar paling tinggi. Secara marginal, menghubungi seseorang layak bila peluang ia akan berhenti dikali 0,3 x Rp 1.000.000 melebihi Rp 50.000, yaitu bila peluangnya di atas sekitar 17%.

Angka 30% itu sendiri adalah klaim **kausal**: tawaran mengubah perilaku. Model prediksi tidak bisa memberikannya. Ukurlah dengan eksperimen: dari pelanggan yang ditandai, pilih acak sebagian untuk tidak dihubungi, lalu bandingkan. Bisa terjadi, pelanggan berisiko tertinggi justru tidak bisa diselamatkan, atau tawaran diskon mengingatkan orang untuk membatalkan.

## 10.8 AI Generatif: Manfaat dan Batas

**Generative AI**, termasuk **large language model** (LLM), menghasilkan teks, gambar, suara, atau kode berdasarkan pola yang dipelajari dari data sangat besar. Kemampuan, nama model, harga, dan syarat layanannya berubah cepat, jadi cek yang terbaru sebelum memutuskan apa pun.

Beberapa sifat yang relatif penting untuk diingat:

- Keluarannya bisa terdengar yakin tetapi salah, sering disebut **hallucination**.
- Ia tidak otomatis tahu data usahamu. Data itu harus diberikan, dan pemberiannya punya konsekuensi kerahasiaan.
- Jawaban untuk masukan yang sama bisa berbeda.
- Untuk hitungan penting, minta rumus atau kode yang bisa diperiksa, lalu periksa.

Cara mengevaluasinya sama dengan model lain: kumpulkan contoh nyata berikut jawaban yang benar, jalankan, hitung tingkat kesalahan, dan bedakan kesalahan ringan dari yang berbahaya. Demo yang bagus pada tiga contoh pilihan bukan bukti.

Atur peran manusia menurut risikonya. Draf caption media boleh longgar dengan pemeriksaan ringan. Takaran bahan, angka keuangan, janji kepada pelanggan, dan hal hukum harus diperiksa orang yang bertanggung jawab.

### Contoh evaluasi kecil

Studio Kanvas ingin memakai LLM untuk membuat draf balasan tiket dukungan (angka ilustrasi). Tim mengambil 100 tiket lama yang sudah disamarkan, menjalankan alatnya, lalu dua orang menilai tiap draf dengan tiga label: layak kirim, perlu disunting, atau berbahaya (misalnya menjanjikan pengembalian dana yang tidak ada). Hasilnya 62, 33, dan 5.

Angka 62% layak kirim terdengar lumayan, tetapi 5 draf berbahaya yang menentukan rancangan: tidak ada balasan yang terkirim tanpa dibaca manusia, dan topik uang ditulis manual. Ukur juga waktu menyunting dibanding menulis dari nol. Kalau memeriksa draf memakan waktu sama lama, manfaatnya belum ada. Simpan 100 tiket itu sebagai set uji, lalu jalankan ulang setiap kali model, perintah, atau layanannya berubah.

## 10.9 Dari Data ke Keputusan: Alur Proyek Analitik

Proyek analitik sering gagal bukan karena model, melainkan karena tidak ada yang mengubah tindakan setelah hasilnya keluar. Susun dari keputusan, bukan dari data. Kerangka **CRISP-DM** yang umum dipakai membagi pekerjaan menjadi pemahaman bisnis, pemahaman data, penyiapan data, pemodelan, evaluasi, dan penerapan, yang dilalui bolak-balik.

Sebelum menyetujui sebuah usulan, jawab tujuh pertanyaan ini:

1. Keputusan apa yang akan berubah, dan siapa pemiliknya?
2. Seberapa sering keputusan itu diambil, dan berapa nilai kesalahannya?
3. Apa yang dilakukan sekarang (baseline)?
4. Data apa yang ada, seberapa lengkap, dan siapa yang mengisinya?
5. Apa biaya salah tebak di masing-masing arah?
6. Siapa memelihara, memantau, dan bisa mematikannya?
7. Bagaimana kita tahu dalam tiga bulan bahwa ini berguna?

Setelah diterapkan, pantau. Dunia berubah: pelanggan baru, produk baru, pemasok baru. Kinerja model yang menurun karena itu disebut **drift**. Tetapkan ukuran yang dicek berkala dan ambang yang memicu peninjauan.

Untuk usaha berisi beberapa orang, jawaban terbaik sering berupa lembar catat yang rapi dan tinjauan mingguan, bukan model. Itu bukan kegagalan. Data rapi adalah syarat untuk semua langkah berikutnya.

### Ukuran yang menjadi target

Begitu sebuah angka dipakai untuk menilai orang, orang akan mengejar angkanya. Gagasan ini dikenal sebagai **Goodhart's law**. Kalau penyortir dinilai dari rendahnya cacat tercatat, cacat bisa berkurang di kertas karena standar sortir melonggar. Kalau penulis dinilai dari jumlah klik, judulnya bisa makin menyesatkan.

Penangkalnya: pasangkan ukuran utama dengan **guardrail metric**, yaitu ukuran penjaga yang tidak boleh memburuk. Cacat tercatat dipasangkan dengan keluhan pelanggan. Jumlah klik dipasangkan dengan waktu baca atau langganan yang dibatalkan. Kecepatan produksi dipasangkan dengan keselamatan kerja.

### Dasbor yang dipakai

Dasbor yang baik untuk usaha kecil memuat sedikit angka, masing-masing dengan pembanding dan pemilik.

| Ukuran (ilustrasi) | Pembanding | Pemilik | Tindakan bila menyimpang |
|---|---|---|---|
| Tingkat cacat mingguan | Rata-rata 8 minggu terakhir | Kepala produksi | Periksa catatan batch |
| Pesanan terkirim tepat waktu | Target yang disepakati | Admin | Tinjau jadwal dan stok bahan |
| Penjualan lusin per minggu | Perkiraan dari bab 8 | Dina | Sesuaikan rencana produksi |

Kalau sebuah angka tidak pernah memicu tindakan dalam beberapa bulan, pertimbangkan membuangnya. Jangan bereaksi pada tiap naik-turun kecil, karena variasi acak selalu ada (bab 3).

## 10.10 Tata Kelola Data

**Data governance** (tata kelola data) adalah kesepakatan tentang siapa bertanggung jawab atas data apa, bagaimana ia didefinisikan, siapa boleh mengakses, dan berapa lama disimpan. Di perusahaan besar ini berupa kebijakan tebal. Di usahamu cukup beberapa halaman yang benar-benar dipatuhi.

### Pemilik dan definisi

Tiap kumpulan data punya satu penanggung jawab. Tiap ukuran penting punya definisi tertulis, atau disebut **data dictionary**.

| Kolom | Definisi (ilustrasi) | Satuan | Pengisi | Kapan |
|---|---|---|---|---|
| tanggal_produksi | Tanggal lilin dituang | tanggal | Karyawan produksi | Saat menuang |
| jumlah_cacat | Retak, miring, atau warna tidak rata saat sortir | batang | Penyortir | Akhir sortir |
| pesanan_tepat_waktu | Terkirim pada atau sebelum tanggal yang dijanjikan | ya/tidak | Admin | Saat kirim |

Tanpa definisi, "cacat" versi Senin berbeda dengan versi Jumat, dan tren yang kamu lihat mungkin hanya pergantian penyortir.

### Mutu data

Periksa berkala: kelengkapan, ketepatan, konsistensi antarsumber, ketepatan waktu, dan duplikasi. Cara paling murah memperbaiki mutu adalah di titik pengisian: pilihan daftar alih-alih teks bebas, validasi angka, dan kolom sesedikit mungkin. Tunjukkan kepada pengisi bahwa datanya dipakai. Orang berhenti mengisi dengan teliti kalau tidak pernah melihat manfaatnya.

### Akses, cadangan, dan keamanan

- Beri akses seperlunya saja (**least privilege**). Daftar pelanggan dan resep tidak perlu terbuka untuk semua.
- Pakai akun per orang, kata sandi yang kuat, dan verifikasi dua langkah bila tersedia.
- Simpan cadangan di tempat terpisah, dan sesekali coba pulihkan. Cadangan yang tidak pernah diuji belum bisa diandalkan.
- Saat seseorang keluar, cabut aksesnya hari itu juga.

### Data pribadi

Nama, nomor telepon, alamat, dan riwayat pembelian pelanggan adalah data pribadi. Indonesia memiliki undang-undang pelindungan data pribadi (UU PDP). Kewajiban, aturan turunan, pengawas, dan sanksinya bisa berubah, jadi cek aturan terbaru dan minta nasihat profesional bila perlu. Aspek hukum dan etikanya dibahas di C11.

Praktik yang masuk akal dalam keadaan apa pun: kumpulkan hanya yang dibutuhkan, beri tahu untuk apa, jangan pakai untuk tujuan lain diam-diam, hapus yang tidak lagi diperlukan, dan punya rencana bila terjadi kebocoran. Sebelum menempelkan data pelanggan ke layanan AI pihak ketiga, baca ketentuan penyimpanan dan pemakaian datanya (cek yang terbaru), atau samarkan dulu.

### Kalau terjadi kebocoran atau kehilangan

Tulis rencana satu halaman sebelum dibutuhkan: siapa yang diberi tahu lebih dulu, bagaimana mencabut akses dan mengganti kata sandi, bagaimana memulihkan dari cadangan, data siapa yang terdampak, dan apa yang harus disampaikan kepada mereka. Tenggat dan kewajiban pelaporan menurut hukum perlu dicek dengan aturan terbaru. Latih sekali: pura-pura ponsel admin hilang hari ini, lalu lihat berapa lama kalian bisa bekerja normal kembali.

### Jadwal yang ringan

| Frekuensi | Kegiatan |
|---|---|
| Mingguan | Cek catatan yang kosong atau tidak wajar |
| Bulanan | Pastikan cadangan berjalan, tinjau dasbor |
| Triwulanan | Tinjau daftar akses, coba pulihkan satu berkas dari cadangan |
| Tahunan | Tinjau data dictionary, hapus data yang tidak diperlukan lagi, cek aturan terbaru |

### Keadilan model

Model belajar dari keputusan masa lalu, termasuk yang tidak adil. Kalau dulu tempo pembayaran hanya diberikan kepada kenalan, model kelayakan tempo akan belajar bahwa orang asing berisiko, karena tidak pernah ada data tentang mereka yang membayar. Periksa apakah kesalahan model menumpuk pada kelompok tertentu, dan sediakan jalan bagi orang untuk minta keputusan ditinjau manusia.

### Pengetahuan yang belum menjadi data

Di pabrik keluargamu, sebagian data terpenting masih ada di kepala ayahmu: takaran pewarna, cara mengenali bahan yang kurang baik, pemasok cadangan. Itu risiko tata kelola yang nyata. Mulailah dari lembar catat per batch berisi resep yang dipakai, kondisi, hasil, dan komentar beliau. Jelaskan tujuannya dengan hormat, sepakati siapa yang boleh melihat, dan simpan salinannya dengan aman. Resep adalah aset usaha, perlakukan seperti itu.

## 10.11 Studi Kasus

### Kasus 1: Diskon yang "berhasil" (fiktif, angka ilustrasi terpisah)

Toko daring Pelita Jaya mengirim kode diskon kepada pelanggan yang paling sering membeli. Penerima kode membeli rata-rata 4 lusin pada bulan berikutnya, yang tidak menerima 1 lusin. Usulan: kirim ke semua orang.

Penerima dipilih justru karena sering membeli. Selisih 3 lusin sebagian besar, mungkin seluruhnya, adalah perbedaan yang sudah ada sebelumnya. Diskon bahkan bisa merugikan karena memotong harga untuk pembelian yang tetap akan terjadi. Rancangan yang benar: dari daftar yang sama, acak siapa yang menerima kode, lalu bandingkan margin, bukan hanya jumlah lusin.

### Kasus 2: Google Flu Trends

Google pernah memperkirakan tingkat penyakit mirip flu dari pola pencarian. Layanan ini sempat dipuji, lalu diketahui meleset jauh, antara lain memperkirakan terlalu tinggi pada musim 2012-2013, dan kemudian dihentikan sebagai layanan publik. Para peneliti yang menganalisisnya menyoroti bahwa korelasi antara kata pencarian dan penyakit tidak stabil, perilaku pencarian berubah, dan sistem pencarinya sendiri juga berubah. Pelajarannya: data besar tidak menghapus kebutuhan akan pemahaman sebab, pembanding sederhana, dan pemantauan.

### Kasus 3: Permintaan model dari rekan (fiktif)

Rekan di Studio Kanvas mengusulkan model AI untuk menebak artikel mana yang akan laris. Data yang ada: 60 artikel. Setelah menjawab tujuh pertanyaan di 10.9, tim sadar keputusan yang berubah hanya urutan terbit, biaya salahnya kecil, dan 60 contoh terlalu sedikit dibanding banyaknya ciri yang ingin dipakai. Mereka memilih mencatat konsisten topik, judul, saluran, dan hasil, menguji dua gaya judul secara acak, lalu meninjau lagi setelah datanya bertambah.

### Kasus 4: Cacat naik setelah pewarna diganti (fiktif, angka ilustrasi terpisah)

Cacat warna naik dari 2% menjadi 5% pada bulan pergantian pemasok pewarna. Pak Hasan menuduh pewarna baru. Dina memeriksa catatan: pada bulan yang sama ada karyawan baru di bagian campur dan volume pesanan naik. Tiga hal berubah serentak, jadi data itu tidak bisa memisahkannya.

Ia merancang percobaan kecil: selama dua minggu, tiap hari diundi pewarna lama atau baru, dengan pencampur dan jumlah yang dicatat. Percobaan kecil ini mungkin tidak cukup untuk mendeteksi selisih kecil (bab 5), tetapi selisih sebesar beberapa poin persentase pada volume yang memadai bisa mulai terlihat. Sambil menunggu, ia memastikan stok pewarna lama cukup sehingga pilihan untuk kembali tetap terbuka.

### Kasus 5: Konten dan langganan (fiktif, angka ilustrasi terpisah)

Data Studio Kanvas menunjukkan pembaca yang mengikuti buletin mingguan berlangganan berbayar 8%, sedangkan yang tidak mengikuti 2%. Seorang anggota tim mengusulkan memasukkan semua pengunjung ke buletin otomatis, dengan harapan konversi naik empat kali.

Pembaca yang memilih ikut buletin sudah lebih tertarik sejak awal. Memaksa orang lain masuk tidak memberi mereka ketertarikan yang sama, dan mendaftarkan orang tanpa persetujuan bermasalah dari sisi privasi. Rancangan yang lebih baik: tampilkan ajakan berlangganan buletin yang lebih menonjol kepada separuh pengunjung yang dipilih acak, lalu bandingkan konversi berbayar **seluruh** separuh itu dengan separuh lainnya, bukan hanya mereka yang mendaftar. Dengan membandingkan seluruh kelompok sesuai undian, seleksi diri tidak kembali masuk lewat pintu belakang. Prinsip ini disebut **intention-to-treat**.

## 10.12 Merangkai Seluruh C05 dalam Satu Pertanyaan

Contoh ini memakai alat dari sepuluh bab untuk satu pertanyaan: "Apakah cara tuang baru layak dipakai di Pelita Jaya?" Semua keadaannya ilustrasi.

| Langkah | Yang dikerjakan | Bab |
|---|---|---|
| Definisikan | Cacat berarti retak, miring, atau warna tidak rata saat sortir, dicatat per batch | 1, 10 |
| Lihat kondisi sekarang | Tingkat cacat per minggu, sebarannya, dan batch yang ekstrem | 1, 3 |
| Cari petunjuk penyebab | Tingkat cacat menurut meja cetak, jenis lilin, dan waktu | 2, 10 |
| Rencanakan bukti | Undi cara lama atau baru per batch, tentukan ukuran sampel lebih dulu | 4, 6 |
| Nilai hasilnya | Selisih, interval, dan uji hipotesis | 4, 5 |
| Kendalikan faktor lain | Regresi dengan suhu ruang dan jenis lilin | 7 |
| Perkirakan volume | Forecast produksi beberapa bulan ke depan | 8 |
| Putuskan | Hemat dari cacat dibandingkan biaya alat dan latihan, lalu cari titik baliknya | 9 |
| Pantau | Cek tingkat cacat mingguan dan pemilik tindakannya | 10 |

Tidak semua langkah diperlukan setiap kali. Untuk perubahan murah yang mudah dibatalkan, definisi yang jelas, catatan dua minggu, dan perbandingan dengan undian mungkin sudah cukup. Untuk pembelian peralatan mahal, kerjakan lebih lengkap. Ukuran usaha analisis mengikuti ukuran keputusannya.

Perhatikan juga urutannya. Model dan rumus muncul di tengah. Awalnya definisi dan pertanyaan, akhirnya tindakan dan pemantauan. Kalau kamu hanya punya waktu untuk memperbaiki satu hal di usahamu setelah C05, perbaiki catatannya.

## 10.13 Kesalahan Umum

1. **Membaca koefisien atau korelasi sebagai efek tindakan.** Tanyakan confounder dan arah sebab.
2. **Perbandingan sebelum-sesudah tanpa pembanding.** Musim dan regression to the mean ikut terhitung.
3. **Membandingkan angka gabungan dengan komposisi berbeda.** Pecah per kelompok yang relevan.
4. **Menilai model dengan data latih.** Minta hasil pada data yang belum pernah dilihat.
5. **Terpukau accuracy.** Lihat precision, recall, dan biaya tiap jenis kesalahan.
6. **Tidak membandingkan dengan baseline.** Cara sederhana sering sudah cukup.
7. **Membangun model tanpa pemilik keputusan.** Hasilnya menjadi dasbor yang tidak dibuka.
8. **Menganggap tata kelola data urusan perusahaan besar.** Satu ponsel hilang bisa membawa seluruh daftar pelanggan.
9. **Mempercayai keluaran AI generatif tanpa memeriksa.** Tingkat pemeriksaan mengikuti besarnya risiko.

## Rangkuman

- Pertanyaan deskriptif, prediktif, dan kausal membutuhkan bukti yang berbeda.
- Korelasi bisa berasal dari sebab-akibat, arah terbalik, confounder, cara data terpilih, atau kebetulan.
- Simpson's paradox menunjukkan komposisi kelompok bisa membalik kesimpulan.
- Eksperimen acak paling kuat. Difference-in-differences dan quasi-experiment lain membantu dengan asumsi yang harus diperiksa.
- Machine learning dinilai pada data baru. Waspadai overfitting, leakage, dan drift.
- Ambang klasifikasi adalah keputusan bisnis yang menimbang biaya dan manfaat.
- Tata kelola data berarti pemilik, definisi, mutu, akses, cadangan, dan perlindungan data pribadi.
- Mulai dari keputusan dan catatan yang rapi. Model baru layak dibangun kalau mengalahkan cara sederhana dan ada yang bertindak atas hasilnya.

## Glosarium

| Istilah | Arti singkat |
|---|---|
| Correlation | Kecenderungan dua variabel bergerak bersama |
| Causality | Perubahan pada satu hal menghasilkan perubahan pada yang lain |
| Confounder | Variabel ketiga yang memengaruhi sebab dan akibat |
| Reverse causality | Arah sebab-akibat terbalik dari dugaan |
| Regression to the mean | Nilai ekstrem cenderung diikuti nilai lebih biasa |
| Simpson's paradox | Arah pola berbalik saat data digabung atau dipecah |
| Difference-in-differences | Selisih perubahan antara kelompok perlakuan dan pembanding |
| Feature dan label | Masukan model dan jawaban yang ditebak |
| Overfitting | Model menghafal kebisingan data latih |
| Data leakage | Informasi yang tidak tersedia saat menebak ikut dipakai |
| Precision | Bagian yang benar dari yang ditandai |
| Recall | Bagian kejadian nyata yang tertangkap |
| Drift | Penurunan kecocokan model karena keadaan berubah |
| Data dictionary | Daftar definisi kolom dan ukuran |
| Least privilege | Akses hanya sebatas yang diperlukan |

## Soal Latihan

### Bagian A: Konsep

1. Beri contoh pertanyaan deskriptif, prediktif, dan kausal dari satu usaha.
2. Sebutkan empat penjelasan selain "A menyebabkan B" untuk sebuah korelasi.
3. Mengapa pengacakan mengatasi confounder yang tidak tercatat?
4. Apa itu overfitting, dan bagaimana mendeteksinya?
5. Mengapa accuracy menyesatkan untuk kejadian langka?

### Bagian B: Penerapan dan Hitungan

Semua angka ilustrasi terpisah.

1. Dari 2.000 transaksi, 40 curang. Model menandai 100, dan 30 di antaranya benar curang. Susun confusion matrix, lalu hitung accuracy, precision, dan recall.
2. Dari soal 1, memeriksa satu tanda berbiaya Rp 20.000 dan tiap kecurangan yang tertangkap menyelamatkan Rp 500.000. Hitung manfaat bersih. Berapa precision minimum agar pemeriksaan impas?
3. Toko X memakai pajangan baru: penjualan rata-rata naik dari 80 menjadi 100 lusin. Toko Y tanpa pajangan naik dari 70 menjadi 82. Perkirakan efeknya dan sebutkan asumsinya.
4. Metode A: pelanggan baru 30 dari 100 membeli ulang, pelanggan lama 240 dari 400. Metode B: baru 140 dari 400, lama 65 dari 100. Hitung tingkat per kelompok dan gabungan, lalu jelaskan.

### Bagian C: Kasus

**C1. "Karyawan yang dilatih lebih produktif."** Sebuah usaha lilin fiktif menemukan karyawan yang ikut pelatihan sukarela menghasilkan lebih banyak. Pemilik ingin mewajibkan pelatihan. Jelaskan masalahnya dan rancang cara menguji.

**C2. "Skor kelayakan tempo."** Studio Kanvas atau pabrik fiktif ingin memakai model untuk memutuskan pelanggan mana yang boleh membayar tempo, berdasarkan data tiga tahun. Sebutkan risiko data, evaluasi, keadilan, dan privasi, serta rancangan penerapan yang hati-hati.

## Tugas Lapangan: Peta Data dan Satu Klaim yang Diuji

Alokasikan dua minggu.

### Langkah 1: Petakan data

Daftar semua data yang sekarang ada di salah satu usahamu: tempat simpan, pengisi, pemakai, yang punya akses, dan cadangannya. Tandai data pribadi.

### Langkah 2: Tulis data dictionary

Pilih lima kolom terpenting dan definisikan. Uji dengan meminta dua orang mengisi kasus yang sama, lalu lihat apakah hasilnya sama.

### Langkah 3: Uji satu klaim

Pilih keyakinan yang beredar, misalnya "promosi di hari tertentu lebih laku". Gambar diagram sebabnya, tulis penjelasan tandingan, dan rancang cara mengujinya.

### Langkah 4: Tutup satu lubang

Perbaiki satu hal nyata: cadangan, akses, atau lembar catat.

### Langkah 5: Laporkan

Tulis dua halaman dan kirim kepada Claude sebagai dosen. Samarkan data pelanggan, dan jangan sertakan resep atau kata sandi.

## Bacaan Lanjutan

- Foster Provost dan Tom Fawcett, *Data Science for Business*.
- Charles Wheelan, *Naked Statistics*.
- Judea Pearl dan Dana Mackenzie, *The Book of Why*.
- Cathy O'Neil, *Weapons of Math Destruction*.

Bab ini menutup C05. Benang merahnya: ukur dengan definisi yang jelas, nyatakan ketidakpastian, curigai penjelasan pertama, dan hubungkan setiap analisis dengan keputusan yang akan diambil.
