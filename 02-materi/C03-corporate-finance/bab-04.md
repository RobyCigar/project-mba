# Bab 4. Biaya Modal

> C03 Corporate Finance. Bab ini melanjutkan bab 3 tentang risiko dan imbal hasil, serta bab 2 tentang suku bunga efektif. Hasilnya, sebuah tingkat diskonto, akan kamu pakai di bab 5 sampai bab 10.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan biaya modal sebagai biaya peluang, bukan sekadar bunga pinjaman.
2. Menghitung biaya utang efektif, termasuk mengenali bunga flat dan biaya tambahan.
3. Menjelaskan pengaruh pajak terhadap biaya utang dan kapan pengaruh itu tidak ada.
4. Memperkirakan biaya ekuitas dengan beberapa pendekatan, termasuk untuk usaha yang tidak tercatat di bursa.
5. Menghitung WACC dengan bobot yang masuk akal.
6. Menentukan kapan WACC perusahaan boleh dan tidak boleh dipakai untuk sebuah proyek.
7. Menyusun rentang biaya modal untuk usaha kecil dan menjelaskannya kepada keluarga atau mitra.

Kalau di akhir bab kamu bisa menjawab "uang yang dipakai usaha ini harganya berapa, dan proyek baru minimal harus menghasilkan berapa", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Sediakan dua minggu. Kerjakan 4.2 dengan spreadsheet yang terbuka, terutama fungsi RATE, karena hitungan bunga efektif tidak nyaman dikerjakan dengan tangan. Setelah 4.6, coba hitung ulang WACC Pelita Jaya dengan asumsimu sendiri dan lihat seberapa jauh hasilnya bergeser.

Semua angka di bab ini adalah **angka ilustrasi**. Tingkat bunga, premi risiko, tarif pajak, dan beta bukan data pasar. Untuk keputusan nyata, cek yang terbaru.

## 4.1 Apa Itu Biaya Modal

### Uang tidak pernah gratis

Setiap usaha memakai uang orang: uang pemberi pinjaman, uang pemilik, atau laba yang tidak dibagikan. Masing-masing punya alternatif. Bank bisa meminjamkannya ke orang lain. Pak Hasan bisa menaruhnya di instrumen lain, membeli tanah, atau membiayai pendidikan cucunya.

**Biaya modal** (cost of capital) adalah imbal hasil harapan yang dikorbankan penyedia dana karena menaruh uangnya di sini, bukan di pilihan lain **yang risikonya sebanding**. Ia adalah **biaya peluang** (opportunity cost), konsep yang juga dibahas di C04.

Kata "sebanding" penting. Alternatif untuk modal di pabrik lilin bukan deposito, karena risikonya jauh berbeda. Alternatif sebanding adalah usaha atau penyertaan lain dengan ketidakpastian setara.

### Tiga nama untuk angka yang berkerabat

| Istilah | Sudut pandang | Arti |
|---|---|---|
| Imbal hasil yang diminta | Penyedia dana | Minimum yang membuat mereka mau menaruh uang |
| Biaya modal | Perusahaan | Harga yang harus "dibayar" untuk memakai uang itu |
| Hurdle rate | Pengambil keputusan | Batas minimum yang harus dilewati proyek |

Hurdle rate bisa sama dengan biaya modal, bisa juga sengaja dibuat lebih tinggi. Kita kembali ke situ di 4.8.

### Mengapa laba saja tidak cukup

Bayangkan usaha dengan modal pemilik Rp 200 juta dan laba setahun Rp 24 juta. Terlihat untung. Tetapi kalau pemilik pantas meminta 18% untuk risiko seperti itu, ia mengharapkan Rp 36 juta. Usaha ini laba secara akuntansi tetapi **mengurangi nilai** sebesar kira-kira Rp 12 juta setahun dibanding alternatifnya. Ini lanjutan dari pembedaan nilai dan laba di bab 1.

Perhatikan juga bahwa laporan laba rugi mencatat bunga sebagai beban, tetapi tidak mencatat apa pun untuk modal pemilik. Biaya ekuitas tidak kelihatan, sehingga paling sering dilupakan.

## 4.2 Biaya Utang

### Yang dicari adalah biaya utang baru

**Biaya utang** (cost of debt) adalah tingkat yang harus kamu bayar **kalau meminjam sekarang**, untuk pinjaman dengan risiko dan jangka waktu serupa. Bukan bunga pinjaman lama yang diteken dulu.

Di data Pelita Jaya (C01), utang bank awal Rp 30.000.000 dan bunga Januari Rp 300.000, yaitu 1% per bulan atau 12% per tahun secara nominal, sekitar 12,7% efektif. Misalkan bank sekarang menawarkan pinjaman baru serupa pada sekitar 14% efektif (ilustrasi terpisah). Untuk keputusan ke depan, angka 14% yang relevan.

### Bunga flat

Bunga **flat** dihitung dari pokok awal sepanjang masa pinjaman, padahal pokok yang benar-benar kamu pegang terus berkurang. Contoh ilustrasi terpisah: pinjaman Rp 60 juta, "bunga 12% flat per tahun", 24 bulan.

```
Total bunga   = 60.000.000 x 12% x 2 = 14.400.000
Cicilan bulan = (60.000.000 + 14.400.000) / 24 = 3.100.000
```

Untuk mencari bunga sebenarnya, cari tingkat per bulan yang membuat nilai sekarang 24 cicilan Rp 3.100.000 sama dengan Rp 60 juta (anuitas, bab 2). Di spreadsheet:

```
=RATE(24; -3100000; 60000000)
```

Hasilnya sekitar 1,80% per bulan, atau 21,6% nominal per tahun, atau **sekitar 23,8% efektif per tahun**. Hampir dua kali angka "12%" yang diucapkan. Pemisah argumen rumus bisa koma atau titik koma, tergantung pengaturan spreadsheet.

### Biaya di muka

Provisi, administrasi, dan asuransi wajib ikut menaikkan biaya. Kalau dari pinjaman di atas dipotong biaya Rp 1,2 juta di muka, yang kamu terima hanya Rp 58,8 juta sementara cicilannya sama.

```
=RATE(24; -3100000; 58800000)
```

Sekitar 1,97% per bulan, atau **sekitar 26,5% efektif per tahun**.

### Daftar periksa tawaran pinjaman

| Tanyakan | Mengapa |
|---|---|
| Berapa uang yang benar-benar diterima? | Potongan menaikkan biaya |
| Berapa cicilan, berapa kali? | Inilah arus kas sebenarnya |
| Bunga flat, efektif, atau anuitas? | Angka yang sama artinya berbeda |
| Bunga tetap atau mengambang? | Risiko kenaikan bunga |
| Ada denda pelunasan dipercepat? | Mengurangi kelenturan |
| Agunan apa yang diminta? | Risiko yang tidak tampak di bunga |

Baris terakhir penting untuk usaha keluarga. Kalau rumah keluarga dijadikan agunan, bunga yang lebih rendah dibayar dengan risiko yang lebih besar di luar usaha.

### Utang dagang dan pinjaman keluarga

Tempo dari supplier terlihat gratis. Sering tidak. Kalau supplier memberi diskon 2% untuk bayar tunai dan harga penuh untuk tempo 30 hari, maka menunda pembayaran berharga 2 / 98 untuk 30 hari, atau sekitar 27,9% efektif per tahun. Bab 7 membahas ini lebih dalam.

Pinjaman "tanpa bunga" dari kerabat juga punya biaya peluang. Untuk analisis, pakai tingkat pasar, walaupun yang dibayar nol. Kalau tidak, sebuah proyek bisa tampak layak hanya karena disubsidi paman, dan subsidi itu bisa berhenti kapan saja.

Pembiayaan syariah memakai akad seperti jual beli dengan margin atau bagi hasil, bukan bunga. Untuk membandingkan biaya, susun arus kas yang diterima dan dibayar lalu hitung tingkat efektifnya, tanpa menyamakan akadnya secara hukum atau syariah. Sumber dana dibahas di bab 8.

### Dari tingkat efektif ke keputusan pinjaman

Menghitung tingkat efektif baru setengah pekerjaan. Setengah lainnya adalah mencocokkan bentuk pinjaman dengan kebutuhan.

- **Jangka waktu mengikuti umur manfaat.** Bahan baku yang habis dalam dua bulan jangan dibiayai pinjaman lima tahun, dan mesin berumur lima tahun jangan dibiayai pinjaman enam bulan yang harus diperpanjang terus.
- **Cicilan mengikuti kas.** Usaha musiman yang penjualannya menumpuk di beberapa bulan bisa kesulitan dengan cicilan rata, walaupun rata-rata setahunnya cukup.
- **Biaya efektif rendah tidak selalu menang.** Pinjaman sedikit lebih mahal tanpa denda pelunasan dan tanpa agunan rumah bisa lebih baik untuk keluarga.

Contoh: dua tawaran sama-sama Rp 60 juta (ilustrasi). Tawaran pertama sekitar 24% efektif tanpa agunan, tawaran kedua 14% efektif dengan agunan rumah. Selisih bunganya nyata dan bisa dihitung. Yang harus ditimbang keluarga adalah apakah selisih itu sepadan dengan kemungkinan kehilangan rumah kalau usaha macet. Kalkulator tidak bisa menjawab bagian itu, tetapi bisa memastikan angkanya benar sebelum keluarga memutuskan.

## 4.3 Pajak dan Biaya Utang

Dalam sistem pajak yang membolehkan bunga dikurangkan dari penghasilan kena pajak, bunga mengurangi pajak. Penghematan ini disebut **tax shield** (perisai pajak).

```
Biaya utang setelah pajak = biaya utang sebelum pajak x (1 - tarif pajak)
```

Contoh: utang 14% dan tarif pajak 22% (angka hitungan saja). Biaya setelah pajak 14 x (1 - 0,22) = 10,92%.

Tiga syarat supaya penghematan itu nyata:

1. Pajak usahamu dihitung dari **laba**, bukan dari omzet. Kalau usaha memakai skema pajak final berdasarkan omzet, bunga tidak mengurangi pajak, sehingga tidak ada tax shield.
2. Usaha memang punya laba kena pajak. Usaha rugi tidak bisa langsung menikmatinya.
3. Bunga itu diakui secara pajak, dengan bukti dan syarat yang dipenuhi.

Skema pajak untuk usaha kecil di Indonesia, batasan, tarif, dan masa berlakunya berubah dari waktu ke waktu. Cek aturan terbaru atau tanyakan konsultan pajak. Untuk contoh Pelita Jaya di bab ini, kita **anggap tidak ada tax shield** supaya tidak melebih-lebihkan manfaat utang.

## 4.4 Biaya Ekuitas

### Mengapa lebih mahal daripada utang

**Biaya ekuitas** (cost of equity) adalah imbal hasil yang diminta pemilik. Ia hampir selalu lebih tinggi daripada biaya utang perusahaan yang sama, karena pemilik berada di antrean paling belakang. Pemberi pinjaman dibayar dulu sesuai perjanjian dan sering memegang agunan. Pemilik mendapat sisanya, kalau ada.

Jadi kalau seseorang berkata "pakai modal sendiri saja, tidak ada biayanya", itu keliru dua kali: ada biayanya, dan biasanya lebih besar daripada bunga bank.

Laba ditahan juga ekuitas. Menahan laba berarti pemilik tidak menerimanya, sehingga biayanya sama dengan biaya ekuitas (kebijakan laba dibahas di bab 9).

### Pendekatan 1: CAPM

Dari bab 3:

```
ke = Rf + beta x premi risiko pasar
```

Dengan Rf 6%, premi pasar 7%, dan beta 1,2, biaya ekuitas 6 + 1,2 x 7 = 14,4%.

### Pendekatan 2: model pertumbuhan dividen

Kalau pembagian kepada pemilik diperkirakan tumbuh tetap selamanya, nilai penyertaan adalah perpetuitas bertumbuh (bab 2). Rumusnya bisa dibalik:

```
ke = D1 / P0 + g

D1 = pembagian tahun depan
P0 = nilai penyertaan sekarang
g  = tingkat pertumbuhan tetap (harus lebih kecil daripada ke)
```

Contoh ilustrasi: porsi bernilai Rp 100 juta, pembagian tahun depan Rp 12 juta, pertumbuhan 5%. Maka ke = 12% + 5% = 17%.

Kelemahannya: butuh nilai penyertaan yang jelas dan pembagian yang stabil. Usaha keluarga jarang punya keduanya.

### Pendekatan 3: biaya utang ditambah premi

Cara praktis: ambil biaya utang usaha itu, lalu tambahkan premi karena posisi pemilik lebih berisiko. Kalau utang 14% dan preminya 4 sampai 6 poin, biaya ekuitas 18% sampai 20%. Premi itu pertimbangan, bukan rumus. Kelebihannya: mudah dijelaskan di meja makan.

### Perbandingan

| Pendekatan | Masukan utama | Kelebihan | Kelemahan |
|---|---|---|---|
| CAPM | Rf, beta, premi pasar | Disiplin soal risiko sistematis | Beta sulit untuk usaha tertutup |
| Pertumbuhan dividen | Nilai, dividen, pertumbuhan | Sederhana | Butuh nilai pasar dan dividen stabil |
| Utang plus premi | Biaya utang | Intuitif | Premi subjektif |

Gunakan lebih dari satu. Kalau hasilnya berdekatan, kamu lebih tenang. Kalau jauh, cari tahu asumsi mana yang berbeda.

## 4.5 Biaya Ekuitas untuk Usaha yang Tidak Tercatat

### Meminjam beta dari perusahaan sebanding

Usaha tertutup tidak punya beta. Jalan yang umum adalah **bottom-up beta**: ambil beta perusahaan publik yang bisnisnya mirip, lalu sesuaikan dengan utang.

Utang memperbesar beta ekuitas, karena bunga dan pokok harus dibayar lebih dulu sehingga sisa untuk pemilik lebih bergejolak. Salah satu rumus penyesuaian yang populer (dikenal sebagai rumus Hamada):

```
beta berutang  = beta tanpa utang x (1 + (1 - t) x D/E)
beta tanpa utang = beta berutang / (1 + (1 - t) x D/E)

D/E = nilai utang dibagi nilai ekuitas
t   = tarif pajak
```

Rumus ini memakai penyederhanaan, antara lain menganggap utang tidak berisiko bagi pasar.

Langkahnya:

1. Kumpulkan beta beberapa perusahaan sebanding. Cek yang terbaru.
2. Hilangkan pengaruh utang masing-masing (unlever), lalu ambil nilai tengah.
3. Pasang struktur utang usahamu (relever).
4. Masukkan ke CAPM.

### Melihat langkah unlever satu per satu

Dari mana angka 0,8 untuk beta tanpa utang? Misalkan kamu menemukan tiga perusahaan publik yang bisnisnya agak mirip. Semua data berikut **ilustrasi**, bukan perusahaan nyata, dengan tarif pajak hitungan 22%.

| Pembanding | Beta berutang | D/E | Pembagi 1 + 0,78 x D/E | Beta tanpa utang |
|---|---|---|---|---|
| Perusahaan A | 0,9 | 0,2 | 1,156 | 0,78 |
| Perusahaan B | 1,1 | 0,5 | 1,390 | 0,79 |
| Perusahaan C | 1,3 | 0,9 | 1,702 | 0,76 |

Beta berutang ketiganya tampak sangat berbeda, dari 0,9 sampai 1,3. Setelah pengaruh utang dibuang, ketiganya berkumpul di sekitar 0,8. Artinya perbedaan mereka terutama soal cara membiayai, bukan soal jenis bisnisnya. Data nyata jarang serapi ini.

Saat memilih pembanding, tanyakan: apakah pelanggannya mirip, apakah barangnya kebutuhan pokok atau bisa ditunda, apakah biaya tetapnya sebanding, dan apakah pasarnya sama? Kalau tidak ada yang benar-benar mirip, pakai kelompok industri yang lebih luas dan akui bahwa ketidakpastiannya bertambah.

### Contoh Pelita Jaya

Asumsi ilustrasi terpisah: beta tanpa utang usaha sebanding 0,8. Utang berbunga Pelita Jaya Rp 28 juta (utang bank per 31 Januari 2027). Nilai wajar ekuitas ditaksir Rp 200 juta. Taksiran ini **bukan** angka buku Rp 116,2 juta dan bukan hasil valuasi sungguhan (valuasi ada di bab 10). Tidak ada tax shield.

```
D/E           = 28 / 200 = 0,14
beta berutang = 0,8 x (1 + 0,14) = 0,912
ke (CAPM)     = 6 + 0,912 x 7 = sekitar 12,4%
```

Apakah 12,4% masuk akal? Itu lebih rendah daripada biaya utang 14%. Mustahil pemilik meminta lebih sedikit daripada bank. Ada yang hilang: perusahaan publik sebanding jauh lebih besar, sahamnya bisa dijual kapan saja, dan investornya terdiversifikasi. Pelita Jaya tidak begitu.

### Penyesuaian yang sering dipakai

- **Premi ukuran dan premi spesifik usaha**: tambahan untuk ketergantungan pada orang kunci, sedikit pelanggan, dan pencatatan yang lemah.
- **Ketidaklikuidan** (illiquidity): penyertaan sulit dijual. Ada yang menaikkan tingkat diskonto, ada yang memotong nilai akhir. Jangan dua-duanya untuk hal yang sama.
- **Total beta**: beta dibagi korelasi dengan pasar (bab 3), untuk pemilik yang sama sekali tidak terdiversifikasi.

Contoh ilustrasi:

| Cara | Perhitungan | Biaya ekuitas |
|---|---|---|
| CAPM murni | 6 + 0,912 x 7 | 12,4% |
| CAPM plus premi usaha kecil 5 poin | 12,4 + 5 | 17,4% |
| Total beta (korelasi 0,4) | 6 + (0,912 / 0,4) x 7 | 22,0% |
| Utang plus premi 4 sampai 6 poin | 14 + 4 sampai 6 | 18% sampai 20% |

Rentang yang wajar untuk dibicarakan: sekitar **17% sampai 22%**, dengan titik tengah kerja **18%**. Kita pakai 18% untuk contoh, sambil ingat bahwa itu pilihan.

Premi 5 poin tidak punya dasar ilmiah yang presisi. Ia pertimbangan yang harus ditulis beserta alasannya. Premi yang turun karena resep sudah terdokumentasi dan pelanggan makin beragam adalah cara berpikir yang berguna: perbaikan manajemen menurunkan biaya modal.

## 4.6 WACC

### Rumus

Kalau usaha dibiayai campuran utang dan ekuitas, biaya modal gabungannya adalah **weighted average cost of capital** (WACC), rata-rata tertimbang biaya modal.

```
WACC = (E / V) x ke + (D / V) x kd x (1 - t)

E  = nilai ekuitas
D  = nilai utang berbunga
V  = E + D
ke = biaya ekuitas
kd = biaya utang sebelum pajak
t  = tarif pajak (nol bila tidak ada tax shield)
```

### Bobot: nilai pasar, bukan nilai buku

Idealnya bobot memakai **nilai pasar** (atau nilai wajar), karena investor meminta imbal hasil atas nilai uang mereka sekarang, bukan atas angka historis di neraca. Untuk utang bank, nilai buku biasanya cukup dekat. Untuk ekuitas, selisihnya bisa sangat besar.

Alternatif yang juga sah: memakai **struktur target**, yaitu campuran yang ingin dipertahankan ke depan.

### Apa yang masuk utang

| Masuk D | Tidak masuk D |
|---|---|
| Pinjaman bank | Utang usaha ke supplier |
| Pinjaman dari pihak lain yang berbunga atau wajib dikembalikan terjadwal | Utang listrik dan beban yang masih harus dibayar |
| Kewajiban sewa jangka panjang yang setara utang | Uang muka pelanggan |

Kewajiban operasional di kolom kanan sudah diperhitungkan sebagai modal kerja di arus kas (bab 6 dan bab 7). Memasukkannya lagi ke WACC berarti menghitung dua kali.

### Contoh Pelita Jaya

```
E = 200 juta, D = 28 juta, V = 228 juta
E/V = 87,7%, D/V = 12,3%

WACC = 0,877 x 18% + 0,123 x 14% = sekitar 17,5%
```

Perbandingan:

| Asumsi | WACC |
|---|---|
| ke 17,4%, bobot taksiran nilai wajar | sekitar 17,0% |
| ke 18%, bobot taksiran nilai wajar | sekitar 17,5% |
| ke 18%, bobot nilai buku (116,2 dan 28) | sekitar 17,2% |
| ke 22%, bobot taksiran nilai wajar | sekitar 21,0% |

Perhatikan mana yang berpengaruh. Mengganti bobot hampir tidak mengubah apa-apa karena utangnya kecil. Mengganti biaya ekuitas mengubah banyak. Habiskan waktumu pada asumsi yang paling menentukan.

### Apakah menambah utang menurunkan WACC?

Sekilas ya, karena utang lebih murah. Kalau separuh dibiayai utang 14% dan ke tetap 18%, WACC turun menjadi 16%. Tetapi ke **tidak** akan tetap. Makin besar utang, makin berisiko posisi pemilik, sehingga ke naik. Pemberi pinjaman juga menaikkan bunga. Pada tingkat tertentu risiko gagal bayar mengalahkan manfaatnya. Berapa campuran yang sehat dibahas di bab 8.

### WACC dan arus kas harus sepasang

- WACC dipakai untuk arus kas yang tersedia bagi **seluruh** penyedia dana, sebelum bunga dan pembayaran utang. Biaya ekuitas dipakai untuk arus kas milik pemilik saja.
- Arus kas nominal (sudah memuat inflasi) didiskontokan dengan tingkat nominal.
- Arus kas rupiah didiskontokan dengan tingkat berbasis rupiah.
- Tahunan dengan tahunan, bulanan dengan bulanan (konversi efektif, bab 2).

## 4.7 Satu WACC untuk Semua Proyek?

WACC perusahaan mencerminkan risiko **rata-rata kegiatan yang sudah ada**. Ia cocok untuk proyek yang risikonya mirip, misalnya menambah cetakan untuk produk yang sama.

Ia tidak cocok untuk proyek yang risikonya berbeda. Ingat dari bab 3: imbal hasil yang diminta bergantung pada risiko proyek, bukan pada siapa yang mengerjakannya.

Apa jadinya kalau satu angka dipakai untuk semuanya?

| Proyek | Risiko | Perkiraan imbal hasil | Diminta sesuai risiko | Dengan satu WACC 17,5% | Seharusnya |
|---|---|---|---|---|---|
| Ganti alat lama dengan alat serupa | Rendah | 16% | 14% | Ditolak | Diterima |
| Ekspansi produk yang sama | Sedang | 20% | 17,5% | Diterima | Diterima |
| Lini parfum ruangan untuk pasar baru | Tinggi | 21% | 26% | Diterima | Ditolak |

Angka tabel ini ilustrasi. Polanya: satu WACC membuat perusahaan menolak proyek aman yang bagus dan menerima proyek berisiko yang buruk. Lama-lama usaha menjadi lebih berisiko tanpa dibayar untuk itu.

### Cara praktis untuk usaha kecil

Buat tiga kelas saja, dan sepakati sebelum ada proposal yang harus dinilai.

| Kelas | Contoh | Tingkat (ilustrasi) |
|---|---|---|
| Penggantian dan penghematan | Alat tuang pengganti, pengurangan cacat | WACC - 2 sampai 3 poin |
| Perluasan yang dikenal | Menambah kapasitas produk laris | WACC |
| Hal baru | Produk baru, pasar baru, teknologi belum dikuasai | WACC + 5 sampai 10 poin |

Menentukan kelas sebelum menilai mencegah orang memilih tingkat diskonto yang membuat proyek kesayangannya lolos.

### Contoh pengaruhnya

Sebuah usulan butuh Rp 95 juta dan diperkirakan menghasilkan Rp 30 juta per tahun selama 5 tahun (ilustrasi terpisah). Nilai sekarang arus masuk dikurangi modal awal, memakai anuitas dari bab 2:

| Tingkat diskonto | Nilai sekarang dikurangi Rp 95 juta |
|---|---|
| 15% | sekitar + Rp 5,6 juta |
| 18% | sekitar - Rp 1,2 juta |
| 22% | sekitar - Rp 9,1 juta |

Proyek yang sama berubah dari layak menjadi tidak layak hanya karena tingkat diskontonya. Selisih ini disebut net present value, dibahas penuh di bab 5.

### Jangan campur risiko dan optimisme

Menaikkan tingkat diskonto tidak memperbaiki taksiran penjualan yang terlalu optimistis. Tingkat diskonto untuk risiko sistematis dan premi yang wajar. Kemungkinan spesifik seperti "pelanggan utama batal" lebih jelas diperlakukan lewat skenario arus kas (bab 6).

### Menguji apakah keputusan berubah

Daripada memperdebatkan angka tunggal, cari **tingkat impas**: tingkat diskonto yang membuat nilai proyek tepat nol. Untuk usulan Rp 95 juta di atas, tingkat itu sekitar 17,4% (nama resminya internal rate of return, dibahas di bab 5). Lalu bandingkan dengan rentang biaya modalmu.

- Kalau seluruh rentang jauh di **bawah** tingkat impas, proyek lolos tanpa perlu berdebat.
- Kalau seluruh rentang jauh di **atas** tingkat impas, tolak atau rancang ulang.
- Kalau tingkat impas berada **di dalam atau dekat** rentang, seperti di sini (WACC 17,0% sampai 21,0%), keputusannya peka. Perbaiki taksiran arus kas, cari cara menurunkan modal awal, atau uji kecil dulu.

Pada kasus ketiga, tambahan ketelitian pada beta tidak banyak menolong. Informasi yang lebih berharga biasanya ada di lapangan: berapa pesanan tambahan yang benar-benar sudah pasti.

## 4.8 Tantangan Menerapkan di Usaha Kecil

### Angkanya tercampur

Sebelum bicara biaya modal, usaha harus terpisah dari keluarga (C01). Tiga hal yang sering mengaburkan:

- **Gaji pemilik yang tidak dibayar.** Kalau Pak Hasan bekerja penuh tanpa gaji, laba tampak besar karena sebagian sebenarnya upah. Masukkan gaji yang wajar untuk pekerjaannya, baru ukur imbal hasil atas modal.
- **Aset keluarga dipakai usaha.** Ruang produksi di rumah punya nilai sewa walau tidak dibayar.
- **Utang pribadi untuk usaha, atau sebaliknya.** Catat dan pisahkan.

Contoh ilustrasi terpisah: laba usaha setahun Rp 90 juta, ekuitas ditaksir Rp 200 juta. Terlihat 45%. Kalau gaji wajar Pak Hasan Rp 60 juta dan sewa wajar ruang Rp 12 juta belum dibebankan, laba ekonomisnya Rp 18 juta, atau 9%. Itu **di bawah** biaya ekuitas 18%.

Temuan seperti ini bukan vonis bahwa usaha harus ditutup. Ia berarti sebagian "laba" selama ini adalah upah, dan ada ruang perbaikan: harga, biaya, cacat produksi, atau modal yang menganggur di stok.

Cara menyampaikannya juga penting. Orang tua yang membangun usaha puluhan tahun bisa merasa diadili kalau anaknya datang membawa kata "tidak menutup biaya modal". Mulai dari pertanyaan: apa yang membuat beliau mau terus menjalankan usaha ini, dan hasil seperti apa yang beliau anggap cukup?

### Manfaat yang bukan uang

Keluarga sering menerima imbal hasil di luar uang: pekerjaan untuk anggota keluarga, nama baik di lingkungan, kemandirian. Sah untuk mempertimbangkannya. Yang tidak sehat adalah tidak sadar berapa harganya. Tulis terpisah: "kita menerima imbal hasil 4 poin lebih rendah demi mempertahankan hal ini."

### Data tipis

Tidak ada beta, tidak ada harga saham, taksiran nilai kasar. Jawabannya bukan menyerah, melainkan:

1. Pakai rentang, bukan satu angka.
2. Tulis asumsi, sumber, dan tanggal.
3. Uji apakah keputusan berubah di ujung bawah dan atas rentang. Kalau tidak berubah, perdebatan soal angka tidak perlu dilanjutkan.
4. Tinjau sekali setahun, atau saat suku bunga berubah banyak.

### Hurdle rate yang sengaja tinggi

Banyak pemilik menetapkan batas jauh di atas biaya modal, misalnya "harus balik 30%". Alasannya bisa masuk akal: waktu pemimpin terbatas, kas terbatas, dan taksiran proyek cenderung optimistis. Risikonya: proyek bagus yang membosankan, seperti perbaikan proses, tertolak bersama proyek spekulatif, sementara proposal dibuat makin optimistis agar lolos. Kalau masalahnya keterbatasan kas atau waktu, katakan begitu terang-terangan dan urutkan proyek, daripada menyamarkannya di dalam persentase.

## 4.9 Merawat Angka Biaya Modal

### Biaya modal berubah

Biaya modal bukan sifat tetap sebuah usaha. Ia bergerak karena dua kelompok sebab.

- **Dari luar**: suku bunga umum, inflasi, selera risiko pemberi dana, dan kondisi industri.
- **Dari dalam**: besarnya utang, ketergantungan pada pelanggan atau orang tertentu, stabilitas penjualan, dan mutu pencatatan.

Lihat apa yang terjadi bila tingkat bebas risiko naik 2 poin dan bunga pinjaman ikut naik 2 poin, sementara hal lain tetap (ilustrasi). Biaya ekuitas Pelita Jaya menjadi 8 + 0,912 x 7 + 5 = sekitar 19,4%. Biaya utang menjadi 16%. WACC menjadi sekitar 19,0%, naik dari 17,5%. Proyek yang tadinya di garis batas sekarang jelas tidak lolos, padahal mesin, pelanggan, dan produknya tidak berubah. Lingkungan makro dibahas di C04.

Kelompok kedua bisa kamu pengaruhi. Mendokumentasikan resep, menambah pelanggan, dan merapikan pembukuan tidak otomatis mengubah rumus, tetapi mengurangi alasan untuk memasang premi besar. Pemberi pinjaman pun lebih mudah menilai usaha yang catatannya rapi.

### Nominal dan riil

Angka 18% di contoh kita adalah **nominal**, artinya sudah memuat perkiraan inflasi. Tingkat **riil** sudah mengeluarkan inflasi.

```
1 + tingkat riil = (1 + tingkat nominal) / (1 + inflasi)
```

Dengan inflasi ilustrasi 3%, tingkat riilnya 1,18 / 1,03 - 1, sekitar 14,6%. Keduanya boleh dipakai asal sepasang dengan arus kasnya. Kesalahan yang sering terjadi: arus kas diproyeksikan rata Rp 30 juta setiap tahun (tanpa kenaikan harga sama sekali), lalu didiskontokan dengan tingkat nominal. Itu menghukum proyek dua kali. Entah naikkan arus kasnya mengikuti perkiraan harga dan biaya, atau pakai tingkat riil.

### Lembar biaya modal satu halaman

Simpan hasil hitunganmu dalam satu halaman yang bisa dibaca orang lain. Contoh isian (ilustrasi):

| Masukan | Nilai | Sumber atau alasan | Keyakinan |
|---|---|---|---|
| Tingkat bebas risiko | 6% | Ilustrasi, cek yang terbaru | Sedang |
| Premi risiko pasar | 7% | Ilustrasi, cek yang terbaru | Rendah |
| Beta tanpa utang | 0,8 | Tiga pembanding | Rendah |
| Premi usaha kecil | 5 poin | Orang kunci, pelanggan sedikit, likuiditas | Rendah |
| Biaya utang | 14% | Tawaran pinjaman baru | Tinggi |
| Utang dan ekuitas | 28 juta dan 200 juta | Catatan bank dan taksiran | Utang tinggi, ekuitas rendah |
| Biaya ekuitas kerja | 18%, rentang 17 sampai 22% | Pertimbangan atas beberapa cara | Sedang |
| WACC kerja | 17,5% | Hitungan 4.6 | Sedang |
| Tanggal tinjau ulang | 12 bulan lagi | Atau bila bunga berubah banyak | |

Kolom keyakinan membuat diskusi jujur. Kalau pamanmu bertanya "kenapa 18%?", kamu bisa menunjukkan bagian mana yang data dan bagian mana yang pertimbangan.

### Menjelaskan tanpa jargon

Di rapat keluarga, kalimat "WACC kita 17,5%" tidak menolong siapa pun. Coba ini: "Setiap Rp 100 juta yang kita tanam untuk hal baru harus menghasilkan setidaknya sekitar Rp 17 sampai 18 juta setahun sebagai imbalan, **di luar** pengembalian modalnya sendiri. Kalau tidak, uang itu lebih baik tidak ditanam." Kalimat ini penyederhanaan, tetapi cukup untuk membuka percakapan yang benar.

### Pertanyaan yang sering muncul

**"Proyek ini dibiayai seluruhnya dari kas sendiri. Perlukah memakai WACC?"** Perlu. Kas yang dipakai punya alternatif, dan memakainya berarti mengurangi cadangan usaha. Yang menentukan tingkat diskonto adalah risiko proyek dan campuran pendanaan usaha dalam jangka panjang, bukan rekening mana yang kebetulan dipotong.

**"Proyek ini dibiayai seluruhnya dengan pinjaman khusus. Boleh pakai bunganya saja?"** Tidak. Pinjaman itu bisa diperoleh karena ada ekuitas, agunan, dan arus kas usaha lama yang menopangnya. Utang hari ini mengurangi kemampuan meminjam besok.

**"Kalau tahun ini usaha rugi, apakah biaya ekuitas turun?"** Tidak. Biaya ekuitas adalah imbal hasil yang diminta ke depan, bukan yang sudah diperoleh. Rugi justru bisa menandakan risiko yang lebih besar daripada perkiraan.

**"Apakah biaya untuk mencari dana ikut dihitung?"** Ya. Biaya notaris, provisi, atau jasa perantara adalah uang keluar. Untuk pinjaman, masukkan ke tingkat efektif seperti di 4.2. Untuk penyertaan, masukkan sebagai arus kas keluar proyek.

**"Perlukah usaha sekecil ini menghitung semua ini?"** Tidak setiap hari. Cukup sekali setahun menyusun lembar satu halaman, lalu memakainya setiap ada keputusan besar. Nilai terbesarnya ada pada kebiasaan bertanya sebelum menanam uang: apa pilihan lainnya, seberapa berisiko, dan hasil berapa yang pantas.

## 4.10 Biaya Modal di Software, Media, dan AI

Studio Kanvas (fiktif) nyaris tidak punya aset fisik dan tidak punya pinjaman bank. Apakah berarti modalnya murah? Tidak.

- **Hampir seluruhnya ekuitas.** WACC kira-kira sama dengan biaya ekuitas.
- **Risiko lebih tinggi.** Teknologi berubah cepat, pelanggan bisa pindah, dan produk baru bisa digantikan fitur gratis dari pemain besar.
- **Modal terbesarnya waktu tim.** Enam bulan dua orang membangun produk adalah investasi, walaupun di pembukuan sederhana terlihat sebagai gaji biasa.
- **Sulit dijaminkan.** Bank umumnya sulit menerima kode atau keahlian sebagai agunan.

Untuk perusahaan yang sedang ekspansi ke media dan AI, ada dua profil risiko dalam satu atap. Jasa pengembangan untuk klien punya kontrak dan arus kas relatif jelas. Produk AI atau konten punya sebaran hasil jauh lebih lebar. Memakai satu tingkat diskonto untuk keduanya akan membuat produk baru tampak lebih menarik daripada seharusnya. Harga layanan model AI dan kondisi pasar pendanaan berubah cepat, jadi cek yang terbaru sebelum memasukkannya ke hitungan.

Investor tahap awal sering menyebut imbal hasil yang diminta sangat tinggi. Sebagian karena banyak penyertaan mereka gagal total. Angka setinggi itu memasukkan peluang gagal ke dalam tingkat diskonto. Lebih jernih bila peluang gagal dimodelkan di arus kas, lalu didiskontokan pada tingkat yang lebih wajar.

### Benang merah bab ini

Sebelum ke studi kasus, ingat urutan kerjanya. Pertama, pisahkan angka usaha dari angka keluarga. Kedua, hitung biaya efektif setiap utang. Ketiga, perkirakan biaya ekuitas dengan lebih dari satu cara dan tulis alasannya. Keempat, gabungkan dengan bobot nilai wajar atau target. Kelima, sesuaikan dengan risiko proyek yang sedang dinilai. Kalau salah satu langkah dilompati, angka akhirnya tetap terlihat rapi, tetapi kamu tidak tahu lagi apa yang diwakilinya. Untuk pabrik lilin, langkah pertama dan kedua saja sudah bisa mengubah cara keluarga memandang "modal sendiri" dan "pinjaman murah". Kamu tidak perlu menunggu data beta yang sempurna untuk memulainya.

## 4.11 Studi Kasus

### Kasus 1: Cetakan baru Pelita Jaya (fiktif, ilustrasi terpisah)

Dina mengusulkan mesin cetak lilin senilai Rp 95 juta yang diperkirakan menambah arus kas Rp 30 juta per tahun selama 5 tahun. Ayahnya berkata: "Pinjaman bank 14%. Ini menghasilkan lebih dari itu, ambil."

Dina menghitung: 30 juta setahun selama 5 tahun atas 95 juta setara imbal hasil sekitar 17,5% per tahun. Memang di atas 14%. Tetapi apakah 14% pembanding yang tepat?

Tidak. Bank meminjamkan pada 14% karena ada agunan dan jaminan keluarga. Risiko mesin ditanggung pemilik. Kalau mesin dibiayai penuh utang, utang itu memakai "kapasitas pinjam" yang disokong ekuitas yang sudah ada. Pembanding yang tepat adalah biaya modal gabungan sesuai risiko proyek. Untuk kelas perluasan yang dikenal, sekitar 17,5%, proyek ini hampir persis di garis batas. Di 18% sedikit di bawah.

Keputusan yang masuk akal: jangan putuskan dulu. Periksa asumsi Rp 30 juta: apakah pesanan cukup untuk kapasitas tambahan, berapa biaya perawatan, apakah ada nilai jual mesin di akhir, dan berapa tambahan stok yang dibutuhkan. Semua itu dibahas di bab 5 dan bab 6.

### Kasus 2: Satu angka untuk dua bisnis (fiktif, ilustrasi)

Sebuah grup punya usaha percetakan yang stabil (biaya modal sesuai risikonya sekitar 13%) dan rintisan aplikasi (sekitar 25%). Manajemen memakai satu WACC 17% untuk semua. Selama beberapa tahun, usulan mesin baru di percetakan dengan taksiran imbal hasil 15% selalu ditolak, sementara fitur-fitur aplikasi dengan taksiran 20% selalu disetujui.

Akibatnya percetakan, sumber kas grup, kekurangan investasi dan kalah mutu. Dana mengalir ke usaha yang imbal hasilnya tidak menutup risikonya. Kesalahannya bukan pada ketelitian hitungan, tetapi pada memakai tingkat yang sama untuk risiko yang berbeda. Perbaikannya: tetapkan biaya modal per unit usaha, gunakan perusahaan sebanding masing-masing, dan tinjau tiap tahun. Alokasi modal antarbisnis dibahas lagi di konsentrasi AIM.

### Kasus 3: Tawaran pendanaan untuk Studio Kanvas (fiktif, ilustrasi)

Studio Kanvas butuh Rp 200 juta untuk membangun produk. Ada dua tawaran. Tawaran pertama pinjaman bank 15% efektif, cicilan bulanan mulai bulan depan, dengan jaminan pribadi para pendiri. Tawaran kedua penyertaan modal dari seorang investor yang meminta 25% kepemilikan, tanpa cicilan.

Salah satu pendiri berkata pinjaman jelas lebih murah. Yang lain berkata modal investor lebih murah karena tidak ada bunga. Keduanya terburu-buru.

Penyertaan modal tidak punya bunga, tetapi punya harga: investor mengharapkan imbal hasil yang jauh di atas 15% karena bisa kehilangan semuanya, dan ia memperolehnya lewat 25% dari nilai masa depan. Kalau produk berhasil besar, harga itu bisa sangat mahal. Kalau gagal, para pendiri tidak menanggung utang.

Pinjaman lebih murah di atas kertas, tetapi cicilan dimulai sebelum produk menghasilkan apa pun. Cicilan harus dibayar dari proyek klien, sehingga gangguan di jasa klien bisa menyeret seluruh usaha, termasuk rumah tangga pendirinya.

Untuk arus kas yang belum pasti dan lambat datang, ekuitas sering lebih cocok walaupun "harganya" lebih tinggi. Pilihan ketiga, membangun versi kecil dengan dana sendiri dari proyek klien, juga layak dipertimbangkan. Struktur modal dan sumber dana dibahas mendalam di bab 8.

## 4.12 Kesalahan Umum

- **Menganggap modal sendiri gratis.** Biasanya justru paling mahal.
- **Memakai bunga pinjaman sebagai biaya modal seluruh proyek.** Itu hanya sebagian sumber, dan risikonya ditopang ekuitas.
- **Membaca bunga flat sebagai bunga efektif.** Selisihnya bisa hampir dua kali.
- **Memakai bunga historis, bukan biaya utang baru.**
- **Menghitung tax shield pada skema pajak yang tidak memberikannya.**
- **Memakai nilai buku ekuitas tanpa berpikir.**
- **Memasukkan utang dagang ke WACC sekaligus ke modal kerja.**
- **Satu WACC untuk proyek dengan risiko berbeda.**
- **Mengutak-atik tingkat diskonto sampai proyek lolos.**
- **Presisi palsu.** "WACC 17,509%" dari asumsi kasar tidak berarti apa-apa.

## Rangkuman

- Biaya modal adalah biaya peluang pada risiko sebanding.
- Biaya utang adalah tingkat efektif pinjaman baru, termasuk semua biaya. Tax shield hanya ada bila pajak dihitung dari laba dan usaha berlaba.
- Biaya ekuitas lebih tinggi daripada biaya utang. Perkirakan dengan CAPM, pertumbuhan dividen, atau utang plus premi.
- Untuk usaha tertutup, pinjam beta dari perusahaan sebanding, sesuaikan utang, lalu tambahkan pertimbangan ukuran dan ketidaklikuidan.
- WACC = bobot ekuitas x ke + bobot utang x kd x (1 - t), dengan bobot nilai wajar atau target.
- WACC hanya cocok untuk proyek berisiko serupa.
- Di usaha kecil, pisahkan dulu gaji pemilik dan aset keluarga, lalu kerjakan dengan rentang.

## Glosarium

| Istilah | Arti |
|---|---|
| Cost of capital | Imbal hasil yang dikorbankan penyedia dana pada risiko sebanding |
| Cost of debt | Tingkat efektif pinjaman baru |
| Cost of equity | Imbal hasil yang diminta pemilik |
| WACC | Rata-rata tertimbang biaya utang dan ekuitas |
| Hurdle rate | Batas minimum imbal hasil proyek |
| Tax shield | Penghematan pajak karena bunga dapat dikurangkan |
| Bunga flat | Bunga dihitung dari pokok awal sepanjang pinjaman |
| Unlever dan relever | Menghilangkan lalu memasang kembali pengaruh utang pada beta |
| Illiquidity | Sulit dijual cepat pada harga wajar |
| Struktur target | Campuran utang dan ekuitas yang ingin dipertahankan |

## Soal Latihan

### Bagian A: Konsep

1. Mengapa biaya modal disebut biaya peluang, dan mengapa harus pada risiko sebanding?
2. Mengapa biaya ekuitas biasanya lebih tinggi daripada biaya utang?
3. Sebutkan dua keadaan ketika bunga tidak menghemat pajak.
4. Mengapa nilai buku ekuitas bisa menyesatkan sebagai bobot?
5. Mengapa utang dagang biasanya tidak dimasukkan ke WACC?
6. Temanmu berkata "tambah utang terus, WACC pasti turun." Jawab.
7. Apa bahaya memakai satu WACC untuk semua proyek?
8. Mengapa gaji pemilik perlu dibebankan sebelum menilai imbal hasil modal?

### Bagian B: Hitungan

**B1.** Pinjaman Rp 36 juta, bunga 10% flat per tahun, 12 bulan. Hitung total bunga, cicilan bulanan, dan tingkat efektif tahunan (pakai RATE).

**B2.** Biaya utang 12%, tarif pajak 22% (angka hitungan). Berapa biaya setelah pajak? Berapa bila usaha memakai pajak final atas omzet?

**B3.** Porsi penyertaan bernilai Rp 150 juta. Pembagian tahun depan Rp 15 juta, tumbuh 6%. Hitung biaya ekuitas.

**B4.** Beta berutang perusahaan sebanding 1,2, D/E 0,6, pajak 22%. Usahamu berbentuk badan dengan D/E 0,3 dan pajak sama. Rf 6%, premi pasar 7%. Hitung beta usahamu dan biaya ekuitas CAPM.

**B5.** Ekuitas 60%, utang 40%, ke 18%, kd 12%, pajak 22%. Hitung WACC, lalu hitung bila tidak ada tax shield.

**B6.** Laba usaha setahun Rp 75 juta, ekuitas ditaksir Rp 250 juta, gaji wajar pemilik yang belum dibebankan Rp 48 juta, biaya ekuitas 18%, tanpa utang. Hitung imbal hasil ekonomis dan selisihnya dalam rupiah terhadap yang diminta.

**B7.** Tingkat nominal 20% dan inflasi 4%. Hitung tingkat riilnya.

### Bagian C: Kasus

**C1. Pinjaman paman.** Paman menawarkan Rp 50 juta tanpa bunga untuk lini produk baru. Ayahmu berkata proyek ini "modalnya gratis". Bagaimana kamu menilainya? Apa yang perlu disepakati?

**C2. Studio Kanvas.** Studio Kanvas (fiktif) punya dua usulan: (a) otomatisasi pengujian yang menghemat jam kerja proyek klien, (b) produk konten berbasis AI untuk pasar yang belum dikenal. Keduanya ditaksir memberi 24%. Biaya modal rata-rata studio 20%. Beri rekomendasi beserta cara menetapkan tingkatnya.

## Tugas Lapangan: Harga Uang di Usahamu

> Angka keuangan keluarga itu sensitif. Simpan dengan aman dan samarkan sebelum dibagikan.

1. Daftar semua sumber dana usaha: modal pemilik, laba yang ditahan, pinjaman bank, pinjaman keluarga, tempo supplier, uang muka pelanggan.
2. Untuk tiap pinjaman, catat uang yang diterima, cicilan, jangka waktu, agunan. Hitung tingkat efektifnya.
3. Tanyakan kepada ayahmu: "Kalau uang di usaha ini ditaruh di tempat lain, di mana, dan hasil berapa yang Ayah anggap pantas untuk risiko usaha ini?" Catat jawabannya apa adanya.
4. Perkirakan gaji wajar untuk pekerjaan tiap anggota keluarga yang belum digaji.
5. Susun rentang biaya ekuitas dengan minimal dua cara, lalu rentang WACC.
6. Tulis satu halaman: apakah usaha menutup biaya modalnya, asumsi paling lemah, dan data apa yang akan kamu kumpulkan tiga bulan ke depan. Kirim ke Claude sebagai dosen.

## Bacaan Lanjutan

- Richard A. Brealey, Stewart C. Myers, dan Franklin Allen, *Principles of Corporate Finance*. Bagian tentang biaya modal.
- Jonathan Berk dan Peter DeMarzo, *Corporate Finance*. Pembahasan WACC dan beta.
- Tim Koller, Marc Goedhart, dan David Wessels, *Valuation*. Praktik menaksir biaya modal.
- Aswath Damodaran, *Investment Valuation*. Termasuk pembahasan beta dan perusahaan tertutup.

Di bab 5 angka ini dipakai untuk memutuskan investasi: NPV, IRR, dan payback.
