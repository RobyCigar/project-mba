# Bab 4. Pertumbuhan, Indeks, dan Rata-rata

> PRE1 Matematika Bisnis. Bab ini melanjutkan persentase (bab 1) dan bunga majemuk (bab 3). Siapkan spreadsheet, karena sebagian besar latihan berbentuk tabel.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menghitung pertumbuhan antarperiode dan memahami mengapa persentase tidak boleh dijumlahkan begitu saja.
2. Menghitung CAGR dan menggunakannya dengan hati-hati, termasuk mengenali apa yang disembunyikannya.
3. Memilih ukuran rata-rata yang tepat: rata-rata biasa, median, modus, geometrik, atau tertimbang.
4. Menghitung rata-rata tertimbang untuk margin, harga beli bahan, dan penilaian keputusan.
5. Menyusun angka indeks sederhana dan indeks gabungan untuk sekeranjang bahan baku.
6. Memisahkan pertumbuhan nominal dari pertumbuhan riil setelah memperhitungkan inflasi.

Ukuran keberhasilannya: kalau ada yang berkata "penjualan kita naik terus", kamu bisa bertanya "naik berapa, dibanding apa, dan setelah dikoreksi harga apakah masih naik?"

## Cara Belajar Bab Ini

Alokasikan satu sampai dua minggu. Bagian 4.1 sampai 4.4 bisa dikerjakan dengan kalkulator. Bagian 4.5 sampai 4.9 lebih enak di spreadsheet. Setiap kali melihat sebuah rata-rata atau persentase di bab ini, tanyakan pada dirimu: dibagi dengan apa, dan diberi bobot apa?

Semua angka pabrik lilin dan Studio Kanvas di bab ini adalah **angka ilustrasi (ilustrasi terpisah)**. Angka inflasi yang dipakai juga karangan untuk latihan, bukan data resmi. Untuk inflasi sebenarnya, cek rilis terbaru Badan Pusat Statistik (BPS).

## 4.1 Mengapa Angka Ringkas Bisa Menipu

Pemilik usaha jarang membaca ribuan transaksi. Yang dibaca adalah ringkasan: "penjualan tumbuh 8%", "margin rata-rata 30%", "harga bahan naik 9%". Ringkasan itu berguna karena membuang detail, dan berbahaya karena alasan yang sama.

Perhatikan tiga kalimat berikut. Semuanya bisa benar sekaligus:

- Penjualan naik dibanding tahun lalu.
- Jumlah lusin lilin yang terjual turun.
- Laba kotor turun.

Harga jual naik bisa membuat rupiah penjualan naik walau barang yang keluar berkurang. Pergeseran pembeli ke produk bermargin tipis bisa membuat laba turun walau penjualan naik. Bab ini memberi alat untuk membongkar ringkasan seperti itu.

## 4.2 Pertumbuhan Antarperiode

Pertumbuhan dari satu periode ke periode berikutnya sudah kamu kenal dari perubahan persentase:

```
g = (Nilai baru - Nilai lama) / Nilai lama
```

Dalam laporan, perbandingan yang umum adalah **year on year** (yoy), yaitu dibanding periode yang sama tahun lalu, dan **month on month** (mom), yaitu dibanding bulan sebelumnya. Untuk usaha yang musiman seperti lilin, yoy biasanya lebih adil, karena membandingkan bulan ramai dengan bulan ramai.

### Persentase tidak bisa dijumlahkan

Misalkan penjualan Rp 100 juta naik 50%, lalu turun 50%.

```
100 x 1,5 = 150
150 x 0,5 = 75
```

Jumlah persentasenya nol, tetapi hasilnya turun 25%. Setiap persentase punya dasar yang berbeda. Pertumbuhan berantai harus **dikalikan**:

```
Faktor total = (1 + g1) x (1 + g2) x ... x (1 + gn)
```

Akibat yang sama: kalau penjualan turun 20%, ia perlu naik 25% untuk kembali ke semula, bukan 20%.

### Poin persentase dan persen

Kalau margin naik dari 20% menjadi 25%, kenaikannya **5 poin persentase** (percentage points), tetapi **25 persen** secara relatif. Sebutkan yang mana. Laporan yang bilang "margin naik 5%" bisa berarti 20% menjadi 25% atau 20% menjadi 21%.

### Dasar yang kecil

Naik dari 2 pelanggan menjadi 6 pelanggan adalah pertumbuhan 200%. Benar, tetapi kurang bermakna. Untuk dasar kecil, tulis angka mentahnya bersama persentasenya. Kebiasaan ini penting untuk bisnis baru seperti lini AI atau media di software company.

## 4.3 Rata-rata Pertumbuhan dan CAGR

Penjualan Pelita Jaya (angka ilustrasi, juta rupiah):

| Tahun | Penjualan | Pertumbuhan |
|---|---|---|
| 2022 | 480 | |
| 2023 | 540 | 12,50% |
| 2024 | 500 | -7,41% |
| 2025 | 610 | 22,00% |
| 2026 | 660 | 8,20% |

Berapa pertumbuhan rata-rata per tahun? Kalau keempat persentase dijumlahkan lalu dibagi empat, hasilnya 8,82%. Tetapi coba terapkan: 480 x (1,0882)^4 = sekitar 673, bukan 660. Rata-rata biasa melebih-lebihkan pertumbuhan.

Yang benar adalah mencari satu angka tetap yang, kalau diterapkan setiap tahun, membawa 480 tepat menjadi 660. Itulah **CAGR** (compound annual growth rate), pertumbuhan majemuk tahunan.

```
CAGR = (Nilai akhir / Nilai awal)^(1/n) - 1
```

Di sini n adalah jumlah **selang** tahun, bukan jumlah titik data. Dari 2022 ke 2026 ada lima angka tetapi empat selang.

```
CAGR = (660 / 480)^(1/4) - 1 = 8,29%
```

Rumus ini adalah FV = PV x (1 + r)^n dari bab 3 yang dibalik untuk mencari r. Di spreadsheet: =(660/480)^(1/4)-1, atau =RATE(4;0;-480;660).

### Rata-rata geometrik

CAGR adalah contoh **rata-rata geometrik** (geometric mean) dari faktor pertumbuhan: kalikan semua faktor, lalu ambil akar pangkat jumlahnya. Rata-rata biasa disebut rata-rata **aritmetik**. Aturannya: untuk hal yang bertumpuk dengan cara dikalikan (pertumbuhan, imbal hasil), pakai geometrik. Untuk hal yang dijumlahkan (penjualan per bulan), pakai aritmetik.

Contoh ekstrem: naik 50% lalu turun 50%. Rata-rata aritmetik 0%. Rata-rata geometrik: akar dari (1,5 x 0,5) = 0,866, artinya -13,4% per periode. Yang kedua yang sesuai dengan kenyataan (100 menjadi 75).

### Apa yang disembunyikan CAGR

CAGR hanya melihat titik awal dan akhir.

- Penurunan 2024 hilang dari pandangan.
- Memilih tahun awal yang buruk membuat CAGR terlihat hebat. Dari 2024 ke 2026, CAGR Pelita Jaya sekitar 14,9%, jauh di atas 8,29%.
- CAGR bukan ramalan. Menulis "tahun depan 660 x 1,0829 = 715 juta" adalah asumsi bahwa masa lalu berlanjut, yang belum tentu benar.

Karena itu selalu tampilkan CAGR **bersama** data tahunannya, dan sebutkan periode yang dipakai. Cara meramal yang lebih serius dibahas di C05 bab 8.

### Menggunakan CAGR untuk menguji target

Kalau pemilik ingin penjualan dua kali lipat dalam 5 tahun, berapa pertumbuhan yang dibutuhkan?

```
CAGR = 2^(1/5) - 1 = 14,9% per tahun
```

Bandingkan dengan rekam jejak 8,29%. Target itu berarti usaha harus tumbuh hampir dua kali lebih cepat daripada biasanya, selama lima tahun berturut-turut. Pertanyaan berikutnya menjadi konkret: kapasitas cukup, tenaga cukup, pasar ada?

## 4.4 Memilih Rata-rata

Tiga ukuran pusat yang paling sering dipakai:

- **Mean** (rata-rata aritmetik): jumlah semua nilai dibagi banyaknya.
- **Median**: nilai tengah setelah diurutkan. Kalau banyak datanya genap, rata-rata dua nilai tengah.
- **Modus**: nilai yang paling sering muncul.

Contoh nilai pesanan dalam sebulan (juta rupiah): 2, 2, 3, 3, 3, 4, 4, 45.

```
Mean   = 66 / 8 = 8,25
Median = (3 + 3) / 2 = 3
Modus  = 3
```

Satu pesanan besar menarik mean ke 8,25, padahal hampir semua pesanan bernilai 2 sampai 4 juta. Kalau kamu merencanakan stok berdasarkan "pesanan rata-rata 8 juta", rencanamu meleset. Median lebih tahan terhadap nilai ekstrem.

Namun mean juga punya kegunaan yang tidak bisa diganti: mean dikali banyaknya menghasilkan total. Untuk menghitung kas atau kebutuhan bahan setahun, itu yang kamu perlukan. Pertanyaannya bukan mana yang benar, tetapi mana yang menjawab pertanyaanmu. Ukuran sebaran dan visualisasi yang jujur dibahas di C05 bab 1.

## 4.5 Rata-rata Tertimbang

Rata-rata biasa menganggap semua item sama penting. Dalam bisnis, itu hampir tidak pernah benar. **Rata-rata tertimbang** (weighted average) memberi setiap nilai bobot sesuai besarnya.

```
Rata-rata tertimbang = jumlah (nilai x bobot) / jumlah bobot
```

### Harga beli bahan

Pelita Jaya membeli parafin tiga kali (angka ilustrasi):

| Pembelian | Kg | Harga per kg (Rp) | Nilai (Rp) |
|---|---|---|---|
| 1 | 200 | 28.000 | 5.600.000 |
| 2 | 500 | 26.000 | 13.000.000 |
| 3 | 100 | 32.000 | 3.200.000 |
| Jumlah | 800 | | 21.800.000 |

```
Rata-rata biasa harga     = (28.000 + 26.000 + 32.000) / 3 = 28.667
Rata-rata tertimbang      = 21.800.000 / 800 = 27.250
```

Harga biaya per kg yang benar adalah Rp 27.250, karena sebagian besar parafin dibeli pada harga termurah. Cara ini juga salah satu metode menilai persediaan di akuntansi (lihat C01).

### Margin campuran

Tiga produk (angka ilustrasi, per lusin). Margin di sini adalah margin kotor terhadap harga jual, seperti di bab 1.

| Produk | Harga jual (Rp) | Biaya (Rp) | Margin | Terjual (lusin) | Penjualan (Rp) | Laba kotor (Rp) |
|---|---|---|---|---|---|---|
| Lilin rumah | 60.000 | 36.000 | 40% | 600 | 36.000.000 | 14.400.000 |
| Lilin doa | 120.000 | 84.000 | 30% | 300 | 36.000.000 | 10.800.000 |
| Lilin hias | 250.000 | 200.000 | 20% | 100 | 25.000.000 | 5.000.000 |
| Jumlah | | | | 1.000 | 97.000.000 | 30.200.000 |

Rata-rata biasa dari tiga margin: (40% + 30% + 20%) / 3 = 30%. Margin sebenarnya:

```
Margin campuran = 30.200.000 / 97.000.000 = 31,13%
```

Margin campuran adalah rata-rata tertimbang margin dengan **rupiah penjualan** sebagai bobot, bukan jumlah lusin. Aturan praktisnya: bobot harus sama dengan penyebut dari persentase yang dirata-ratakan. Margin dibagi penjualan, maka bobotnya penjualan. Persentase cacat dibagi jumlah produksi, maka bobotnya jumlah produksi.

### Efek bauran

Bulan berikutnya harga dan biaya tidak berubah sama sekali, tetapi campurannya bergeser:

| Produk | Terjual (lusin) | Penjualan (Rp) | Laba kotor (Rp) |
|---|---|---|---|
| Lilin rumah | 400 | 24.000.000 | 9.600.000 |
| Lilin doa | 300 | 36.000.000 | 10.800.000 |
| Lilin hias | 250 | 62.500.000 | 12.500.000 |
| Jumlah | 950 | 122.500.000 | 32.900.000 |

Penjualan naik dari 97 juta menjadi 122,5 juta (sekitar 26%). Laba kotor naik lebih pelan, dari 30,2 juta menjadi 32,9 juta (sekitar 9%). Margin campuran turun dari 31,13% menjadi 26,86%, walaupun **tidak ada satu produk pun yang marginnya turun**. Ini disebut **efek bauran** (mix effect).

Kalau kamu hanya melihat margin total, kamu mungkin mencari kebocoran bahan yang tidak ada. Selalu pecah perubahan margin menjadi dua pertanyaan: apakah margin tiap produk berubah, atau apakah campurannya yang berubah? Keputusan bauran produk dengan margin kontribusi dibahas di C02 bab 2.

### Penilaian berbobot

Rata-rata tertimbang juga bisa dipakai untuk membandingkan pilihan, misalnya supplier (angka skor ilustrasi, skala 1 sampai 5):

| Kriteria | Bobot | Supplier X | Supplier Y |
|---|---|---|---|
| Harga | 40% | 5 | 3 |
| Konsistensi mutu | 35% | 2 | 4 |
| Ketepatan kirim | 25% | 3 | 4 |
| Skor tertimbang | 100% | 3,45 | 3,60 |

Y menang tipis walaupun lebih mahal. Perlu diingat, bobot adalah pendapat, bukan fakta. Coba ubah bobot harga menjadi 50% dan lihat apakah pemenangnya berubah. Kalau mudah berbalik, keputusannya belum kokoh.

## 4.6 Angka Indeks

**Angka indeks** (index number) menyatakan nilai relatif terhadap satu **periode dasar** (base period) yang diberi angka 100.

```
Indeks periode t = (Nilai periode t / Nilai periode dasar) x 100
```

Kalau harga parafin Rp 25.000 pada tahun dasar dan Rp 27.500 sekarang, indeksnya 110, artinya naik 10% sejak tahun dasar.

Kegunaan indeks:

- Membandingkan hal dengan satuan berbeda. Harga sumbu per gulung dan parafin per kg bisa dilihat pergerakannya pada skala yang sama.
- Membaca tren panjang dengan cepat.
- Menyembunyikan angka mentah saat berbagi data sensitif.

### Membaca selisih indeks

Indeks naik dari 120 menjadi 132 adalah 12 **poin**, tetapi kenaikannya 10% (132/120 - 1). Jangan tertukar.

### Mengganti periode dasar

Kalau ingin tahun 2024 menjadi dasar, bagi semua indeks dengan indeks 2024 lalu kalikan 100. Urutan dan persentase perubahan antarperiode tidak berubah, hanya skalanya.

| Tahun | Indeks dasar 2022 | Indeks dasar 2024 |
|---|---|---|
| 2022 | 100 | 91,7 |
| 2023 | 104 | 95,4 |
| 2024 | 109 | 100,0 |
| 2025 | 112 | 102,8 |
| 2026 | 117 | 107,3 |

## 4.7 Indeks Gabungan: Berapa Sebenarnya Bahan Naik?

Lilin memakai beberapa bahan yang harganya bergerak berbeda. Berapa "kenaikan harga bahan" secara keseluruhan? Data ilustrasi:

| Bahan | Jumlah tahun dasar | Harga tahun dasar (Rp) | Harga sekarang (Rp) | Naik |
|---|---|---|---|---|
| Parafin (kg) | 500 | 25.000 | 27.500 | 10% |
| Sumbu (gulung) | 100 | 40.000 | 42.000 | 5% |
| Pewarna (kg) | 5 | 200.000 | 240.000 | 20% |
| Pewangi (liter) | 10 | 150.000 | 156.000 | 4% |

Rata-rata biasa keempat kenaikan adalah 9,75%. Angka ini memberi pewarna, yang porsinya kecil, pengaruh sama besar dengan parafin.

### Indeks Laspeyres

Pertanyaannya: berapa biaya membeli **keranjang tahun dasar** dengan harga sekarang?

```
Laspeyres = jumlah (P1 x Q0) / jumlah (P0 x Q0) x 100
```

| Bahan | P0 x Q0 (Rp) | P1 x Q0 (Rp) |
|---|---|---|
| Parafin | 12.500.000 | 13.750.000 |
| Sumbu | 4.000.000 | 4.200.000 |
| Pewarna | 1.000.000 | 1.200.000 |
| Pewangi | 1.500.000 | 1.560.000 |
| Jumlah | 19.000.000 | 20.710.000 |

```
Laspeyres = 20.710.000 / 19.000.000 x 100 = 109,0
```

Biaya keranjang bahan naik 9%. Parafin mendominasi karena porsinya sekitar 66% dari keranjang, sedangkan pewarna hanya sekitar 5% walaupun kenaikannya tertinggi.

### Indeks Paasche dan Fisher

**Paasche** memakai jumlah periode sekarang sebagai bobot:

```
Paasche = jumlah (P1 x Q1) / jumlah (P0 x Q1) x 100
```

Misalkan jumlah sekarang: parafin 450, sumbu 100, pewarna 6, pewangi 12. Maka P1 x Q1 = 12.375.000 + 4.200.000 + 1.440.000 + 1.872.000 = 19.887.000, dan P0 x Q1 = 11.250.000 + 4.000.000 + 1.200.000 + 1.800.000 = 18.250.000. Hasilnya sekitar 108,97.

Laspeyres memakai keranjang lama sehingga mudah dipantau, tetapi cenderung mengabaikan bahwa orang beralih ke bahan yang relatif lebih murah. Paasche memakai keranjang baru, tetapi jumlahnya harus diperbarui terus. **Indeks Fisher** mengambil akar dari hasil kali keduanya:

```
Fisher = akar (Laspeyres x Paasche)
```

Di contoh ini ketiganya hampir sama, sekitar 109. Untuk usaha kecil, Laspeyres dengan keranjang yang diperbarui setahun sekali biasanya sudah cukup.

### Dari indeks ke keputusan harga

Kalau bahan adalah 60% dari biaya per lusin dan indeks bahan naik 9%, sementara biaya lain tetap:

```
Kenaikan biaya total = 60% x 9% = 5,4%
```

Ini lagi-lagi rata-rata tertimbang. Kalau harga jual tidak naik dan margin semula 40%, biaya per Rp 100 penjualan naik dari 60 menjadi 63,24, sehingga margin turun menjadi sekitar 36,8%. Untuk mempertahankan margin 40% dalam persen, harga harus naik 5,4%. Untuk mempertahankan laba kotor rupiah per lusin, cukup naik sekitar 3,24%. Keduanya tujuan yang berbeda, jadi putuskan yang mana. Apakah pelanggan menerima kenaikan itu adalah pertanyaan elastisitas, yang dibahas di C04 bab 3.

### Masalah praktis saat menyusun indeks sendiri

Rumusnya pendek, tetapi datanya sering berantakan. Lima masalah berikut hampir pasti kamu temui.

**Satuan tidak konsisten.** Nota bulan ini menulis parafin per karung, nota bulan lalu per kg. Ubah semua ke satu satuan dasar sebelum menghitung. Catat juga isi per kemasan, karena karung dari supplier berbeda bisa berisi berat yang berbeda.

**Mutu berubah.** Harga sumbu naik 15%, tetapi jenisnya juga ganti menjadi yang lebih baik. Sebagian kenaikan itu adalah pembayaran untuk mutu, bukan inflasi. Kalau tidak bisa dipisahkan, tulis catatan di samping angkanya.

**Ongkos kirim dan potongan.** Harga di nota belum tentu biaya sampai di pabrik. Pilih satu definisi, misalnya harga setelah potongan ditambah ongkos kirim, dan pakai untuk semua periode.

**Data kosong.** Bahan yang tidak dibeli pada bulan tertentu tidak punya harga bulan itu. Cara sederhana: pakai harga pembelian terakhir dan beri tanda. Jangan mengisinya dengan nol, karena indeks akan terlihat turun tajam.

**Terlalu banyak bahan.** Kamu tidak perlu memasukkan semuanya. Urutkan dari nilai pembelian terbesar, lalu ambil bahan yang bersama-sama mencakup sebagian besar pengeluaran bahan. Bahan kecil jarang mengubah hasil.

Lalu tetapkan aturan main sebelum melihat hasilnya: periode dasar yang mana, seberapa sering dihitung, siapa yang mengisi, dan pada angka berapa harga jual harus ditinjau. Misalnya, "kalau indeks bahan naik lebih dari 5 poin sejak tinjauan terakhir, hitung ulang biaya per lusin". Angka batas itu hanya contoh. Indeks yang tidak dikaitkan dengan tindakan akan berhenti diisi setelah beberapa bulan. Indeks yang memicu keputusan akan dirawat, bahkan oleh orang yang tidak menyukai spreadsheet.

## 4.8 Inflasi: Nominal Melawan Riil

**Inflasi** adalah kenaikan tingkat harga secara umum dari waktu ke waktu. Pengukur yang paling sering dikutip adalah **indeks harga konsumen** (consumer price index, CPI), yaitu indeks gabungan atas sekeranjang barang dan jasa rumah tangga. Di Indonesia angkanya dirilis BPS. Cek yang terbaru.

Dua istilah kunci:

- **Nilai nominal**: angka rupiah seperti yang tercatat.
- **Nilai riil**: angka yang sudah dikoreksi perubahan harga, sehingga mencerminkan daya beli.

```
Nilai riil = Nilai nominal / Indeks harga x 100
```

### Apakah usaha benar-benar tumbuh?

Gunakan penjualan Pelita Jaya dan indeks harga ilustrasi di atas.

| Tahun | Penjualan nominal (juta) | Indeks harga | Penjualan riil (juta, harga 2022) |
|---|---|---|---|
| 2022 | 480 | 100 | 480,0 |
| 2023 | 540 | 104 | 519,2 |
| 2024 | 500 | 109 | 458,7 |
| 2025 | 610 | 112 | 544,6 |
| 2026 | 660 | 117 | 564,1 |

CAGR nominal 8,29%. CAGR riil hanya sekitar 4,12%. Kira-kira separuh "pertumbuhan" adalah harga yang naik, bukan usaha yang membesar.

Catatan penting: CPI mengukur belanja rumah tangga, bukan bahan lilin. Untuk memahami apakah **jumlah** lilin yang terjual bertambah, data lusin lebih langsung. Untuk biaya, indeks bahanmu sendiri (bagian 4.7) lebih relevan. Pilih pengoreksi sesuai pertanyaannya.

### Rumus pertumbuhan riil

```
Pertumbuhan riil = (1 + g nominal) / (1 + inflasi) - 1
```

Penjualan naik 10% saat inflasi 5%:

```
1,10 / 1,05 - 1 = 4,76%
```

Pengurangan sederhana 10% - 5% = 5% hanya pendekatan. Pendekatan itu cukup untuk obrolan bila angkanya kecil, tetapi makin meleset bila inflasi tinggi.

### Bunga riil

Rumus yang sama berlaku untuk bunga dari bab 3. Simpanan 6% saat inflasi 4% memberi hasil riil 1,06 / 1,04 - 1 = 1,92%. Kalau bunga simpanan lebih kecil daripada inflasi, saldo bertambah tetapi daya belinya menyusut. Pajak atas bunga juga memengaruhi hasil bersih, cek aturan terbaru.

### Inflasi dan keputusan sehari-hari

- **Harga jual yang tidak pernah direvisi** berarti diskon diam-diam yang membesar tiap tahun.
- **Laba nominal** bisa terlihat naik saat stok lama dijual dengan harga baru, padahal mengisi ulang stok sekarang lebih mahal.
- **Upah** yang tetap dalam rupiah berarti turun dalam daya beli. Ini memengaruhi apakah karyawan bertahan. Ketentuan upah minimum berubah, cek aturan terbaru.
- **Target tahunan** sebaiknya menyebut apakah nominal atau riil.

Mengapa inflasi terjadi dan bagaimana kaitannya dengan suku bunga dan kurs dibahas di C04 bab 10.

## 4.9 Rata-rata Bergerak

Data bulanan sering naik turun sehingga trennya sulit dilihat. **Rata-rata bergerak** (moving average) merata-ratakan beberapa periode terakhir, lalu jendelanya digeser maju.

Penjualan bulanan ilustrasi (juta rupiah): 40, 38, 45, 62, 44, 41.

| Bulan | Penjualan | Rata-rata bergerak 3 bulan |
|---|---|---|
| 1 | 40 | |
| 2 | 38 | |
| 3 | 45 | 41,0 |
| 4 | 62 | 48,3 |
| 5 | 44 | 50,3 |
| 6 | 41 | 49,0 |

Jendela panjang lebih halus tetapi lambat menangkap perubahan. Jendela pendek cepat tetapi masih bergerigi. Untuk produk musiman, jendela 12 bulan menghapus pengaruh musim karena setiap jendela berisi satu kali tiap bulan. Bila bulan 4 adalah bulan perayaan, jangan menganggap turunnya bulan 5 sebagai masalah sebelum membandingkan dengan bulan yang sama tahun lalu. Peramalan dibahas di C05 bab 8.

### Indeks musiman sederhana

Gagasan indeks juga bisa dipakai untuk menggambarkan pola musim. Ambil penjualan per kuartal selama dua tahun (juta rupiah, ilustrasi):

| Kuartal | Tahun 1 | Tahun 2 | Rata-rata | Indeks musiman |
|---|---|---|---|---|
| K1 | 120 | 132 | 126,0 | 86,0 |
| K2 | 180 | 196 | 188,0 | 128,3 |
| K3 | 110 | 119 | 114,5 | 78,2 |
| K4 | 150 | 165 | 157,5 | 107,5 |

Indeks musiman adalah rata-rata kuartal itu dibagi rata-rata semua kuartal (146,5), dikali 100. Indeks 128,3 berarti kuartal kedua biasanya sekitar 28% di atas kuartal rata-rata. Keempat indeks berjumlah 400, sehingga rata-ratanya 100.

Pemakaiannya praktis. Kalau target tahun depan Rp 660 juta, jangan membaginya rata menjadi 165 juta per kuartal. Kalikan 165 juta dengan indeks tiap kuartal: sekitar 141,9; 211,7; 129,0; dan 177,4 juta. Rencana pembelian bahan, jam kerja, dan kas bisa mengikuti pola itu.

Dua tahun data adalah dasar yang tipis. Satu pesanan besar bisa membentuk "musim" yang sebenarnya tidak ada. Perbarui indeksnya setiap tahun, dan tanyakan kepada orang yang sudah lama di usaha apakah polanya cocok dengan ingatan mereka. Di data ini tren naik juga ikut tercampur sedikit. Cara memisahkan tren dan musim dengan lebih teliti dibahas di C05 bab 8.

## 4.10 Membedah Kenaikan Penjualan: Harga atau Jumlah?

Penjualan adalah harga dikali jumlah. Saat totalnya berubah, kamu bisa memisahkan berapa yang berasal dari masing-masing. Data ilustrasi satu produk:

| Periode | Jumlah (lusin) | Harga per lusin (Rp) | Penjualan (Rp) |
|---|---|---|---|
| Tahun lalu | 1.000 | 100.000 | 100.000.000 |
| Tahun ini | 950 | 112.000 | 106.400.000 |

Penjualan naik Rp 6.400.000. Pecah menjadi dua bagian:

```
Efek jumlah = (Q1 - Q0) x P0 = (950 - 1.000) x 100.000 = -5.000.000
Efek harga  = (P1 - P0) x Q1 = (112.000 - 100.000) x 950 = 11.400.000
Total       = -5.000.000 + 11.400.000 = 6.400.000
```

Ceritanya sekarang jelas: kenaikan penjualan seluruhnya berasal dari harga, sementara jumlah barang turun 5%. Dua cerita itu menuntut tindakan yang berbeda. Kalau jumlah turun karena pelanggan keberatan dengan harga, kenaikan berikutnya bisa menurunkan penjualan. Kalau jumlah turun karena kapasitas produksi tidak cukup, masalahnya ada di pabrik, bukan di harga.

Rumus di atas menimbang efek jumlah dengan harga lama dan efek harga dengan jumlah baru, sehingga keduanya pas berjumlah sama dengan total perubahan. Ada cara pembagian lain yang memisahkan suku "gabungan". Pilih satu cara dan pakai konsisten. Untuk banyak produk, ditambah satu efek lagi, yaitu efek bauran dari bagian 4.5. Analisis selisih harga dan pemakaian bahan dengan logika yang sama ada di C02 bab 5.

Perhatikan juga hubungannya dengan indeks: faktor harga (112.000 / 100.000 = 1,12) dikali faktor jumlah (950 / 1.000 = 0,95) sama dengan faktor penjualan (1,064). Persentasenya dikalikan, tidak dijumlahkan: +12% dan -5% menghasilkan +6,4%, bukan +7%.

## 4.11 Membaca Data Bulanan: yoy, mom, dan Kumulatif

Data ilustrasi penjualan enam bulan (juta rupiah):

| Bulan | Tahun lalu | Tahun ini | yoy | mom (tahun ini) |
|---|---|---|---|---|
| 1 | 40 | 42 | 5,0% | |
| 2 | 38 | 41 | 7,9% | -2,4% |
| 3 | 45 | 46 | 2,2% | 12,2% |
| 4 | 62 | 70 | 12,9% | 52,2% |
| 5 | 44 | 45 | 2,3% | -35,7% |
| 6 | 41 | 44 | 7,3% | -2,2% |
| Jumlah | 270 | 288 | 6,7% | |

Kalau hanya melihat mom, bulan 5 tampak seperti bencana: turun 35,7%. Melihat yoy, bulan itu masih sedikit lebih baik daripada tahun lalu. Penurunan itu hanya kembalinya penjualan ke tingkat biasa setelah bulan ramai.

Baris jumlah memberi pertumbuhan **kumulatif** (year to date, ytd), yaitu 288 / 270 - 1 = 6,7%. Angka ini juga rata-rata tertimbang dari enam angka yoy, dengan penjualan tahun lalu sebagai bobot. Ia bukan rata-rata biasa dari keenam persentase.

Hati-hati dengan kalender. Perayaan yang mengikuti kalender lunar bergeser tanggalnya setiap tahun, sehingga bulan ramai tahun ini bisa bukan bulan ramai tahun lalu. Dalam kasus itu, bandingkan musim perayaan dengan musim perayaan, bukan bulan dengan bulan. Jumlah hari kerja yang berbeda antarbulan juga bisa membuat selisih kecil yang tidak berarti apa-apa.

## 4.12 Indeks Berantai

Kalau keranjang barang sering berubah, indeks bisa dihitung dari satu periode ke periode berikutnya, lalu disambung dengan perkalian. Ini disebut **indeks berantai** (chain index).

| Tahun | Kenaikan harga terhadap tahun sebelumnya | Indeks berantai |
|---|---|---|
| 1 | | 100,0 |
| 2 | 4,0% | 104,0 |
| 3 | 4,8% | 109,0 |
| 4 | 2,8% | 112,0 |
| 5 | 4,5% | 117,1 |

Setiap indeks adalah indeks sebelumnya dikali (1 + kenaikan). Jumlah keempat persentase adalah 16,1%, sedangkan kenaikan sebenarnya sekitar 17,1%. Selisih itu adalah "bunga atas bunga" dari bab 3, sekarang pada harga.

Keunggulan indeks berantai: bahan baru bisa dimasukkan atau bahan lama dikeluarkan tanpa mengulang dari awal. Kelemahannya: kesalahan pada satu tahun terbawa terus. Catat isi keranjang setiap tahun supaya angkanya bisa ditelusuri.

## 4.13 Contoh Software Company: Rata-rata yang Menentukan Keputusan

Studio Kanvas (fiktif, ilustrasi terpisah) punya tiga jenis pendapatan dalam satu kuartal.

| Lini | Pendapatan (juta) | Margin kotor | Laba kotor (juta) |
|---|---|---|---|
| Proyek sekali jadi | 300 | 35% | 105 |
| Retainer bulanan | 150 | 55% | 82,5 |
| Konten media | 50 | 10% | 5 |
| Jumlah | 500 | | 192,5 |

Margin campuran = 192,5 / 500 = 38,5%. Rata-rata biasa ketiga margin adalah 33,3%, angka yang tidak menggambarkan apa pun.

Misalkan kuartal berikutnya konten media naik menjadi 150 juta, lini lain tetap, dan semua margin tetap. Laba kotor menjadi 105 + 82,5 + 15 = 202,5 juta dari pendapatan 600 juta, sehingga margin campuran turun menjadi 33,75%. Laba rupiah naik Rp 10 juta, tetapi margin persen turun. Apakah itu baik? Tergantung apa yang dipakai: kalau tim yang sama harus mengerjakan konten tambahan sehingga proyek lain tertunda, tambahan Rp 10 juta mungkin tidak sepadan. Kalau kapasitasnya memang menganggur, bisa jadi layak. Angka ringkas menunjukkan bahwa ada pertanyaan, bukan menjawabnya.

Hal serupa berlaku untuk pertumbuhan lini baru. Konten media "tumbuh 200%". Porsinya dalam pendapatan memang naik dari 10% menjadi 25%, tetapi porsinya dalam laba kotor hanya naik dari sekitar 2,6% menjadi 7,4%. Sebutkan pertumbuhan bersama porsinya.

## 4.14 Menyajikan Angka kepada Orang Lain

Sebagai penerus, kamu akan sering menyampaikan angka kepada ayahmu, karyawan, supplier, atau bank. Beberapa kebiasaan membuatnya lebih dipercaya:

- Tulis satu kalimat kesimpulan, lalu tabel pendukungnya. Contoh: "Penjualan naik 7% tetapi jumlah lusin turun 5%."
- Sebut periode dan dasar pembanding di judul tabel.
- Bulatkan untuk dibaca (Rp 564 juta), simpan angka penuh di spreadsheet.
- Pisahkan data tercatat, hasil hitungan, dan perkiraan. Beri tanda pada perkiraan.
- Kalau kesimpulan bergantung pada satu asumsi, sebutkan asumsinya.
- Untuk grafik batang, mulai sumbu dari nol, supaya kenaikan kecil tidak terlihat raksasa.

Kepada orang yang lebih lama di usaha daripada kamu, angka paling diterima sebagai bahan bertanya. "Data ini menunjukkan margin turun, menurut Bapak apa sebabnya?" sering menghasilkan penjelasan yang tidak ada di tabel mana pun, misalnya pelanggan tertentu yang sengaja diberi harga khusus.

### Latihan terpandu: dari data mentah ke cerita

Cobalah urutan ini setiap kali kamu mendapat data penjualan beberapa periode. Data ilustrasi satu produk:

| Tahun | Lusin terjual | Penjualan (Rp) | Indeks harga umum |
|---|---|---|---|
| 1 | 5.000 | 300.000.000 | 100 |
| 2 | 5.100 | 326.400.000 | 105 |
| 3 | 5.000 | 345.000.000 | 111 |

**Pertama, hitung harga rata-rata per lusin.** Tahun 1: Rp 60.000. Tahun 2: Rp 64.000. Tahun 3: Rp 69.000.

**Kedua, hitung pertumbuhan nominal.** Tahun 2 naik 8,8%, tahun 3 naik 5,7%. CAGR dua tahun sekitar 7,2%.

**Ketiga, pisahkan jumlah dan harga.** Jumlah lusin naik 2% lalu turun sekitar 2%. Setelah dua tahun, jumlahnya kembali ke titik semula. Seluruh pertumbuhan rupiah selama dua tahun berasal dari harga.

**Keempat, bandingkan harga jual dengan inflasi.** Harga per lusin naik 15% (dari 60.000 ke 69.000), sementara indeks harga umum naik 11%. Harga produk naik sedikit lebih cepat daripada harga umum, sekitar 3,6% secara riil (1,15 / 1,11 - 1).

**Kelima, tulis ceritanya.** "Dalam dua tahun penjualan naik 15% menjadi Rp 345 juta. Jumlah lusin tidak bertambah. Kenaikan berasal dari harga, sedikit di atas inflasi. Belum diketahui apakah margin ikut terjaga, karena data biaya belum dikumpulkan."

Perhatikan kalimat terakhir. Menyebut apa yang belum diketahui adalah bagian dari analisis yang baik. Dari titik itu pertanyaan lanjutannya jelas: apakah biaya per lusin naik lebih dari 15%, dan mengapa jumlah lusin turun pada tahun ketiga. Jawabannya mungkin ada di nota pembelian, mungkin di kepala ayahmu.

### Latihan terpandu: memilih bobot

| Yang dirata-ratakan | Bobot yang tepat |
|---|---|
| Margin persen beberapa produk | Rupiah penjualan |
| Harga beli per kg dari beberapa pembelian | Jumlah kg |
| Persentase cacat beberapa batch | Jumlah lusin yang diproduksi |
| Lama pembayaran beberapa pelanggan | Nilai tagihan |
| Skor supplier beberapa kriteria | Tingkat kepentingan kriteria |

Misalnya, pelanggan A menunggak Rp 2 juta selama 10 hari dan pelanggan B Rp 18 juta selama 60 hari. Rata-rata biasa lama tunggakan adalah 35 hari. Rata-rata tertimbang nilai adalah (2 x 10 + 18 x 60) / 20 = 55 hari. Angka kedua lebih menggambarkan berapa lama uangmu tertahan. Mengaitkan ini dengan bab 3, setiap hari tambahan punya biaya.

## 4.15 Daftar Periksa Saat Membaca Angka Ringkas

Sebelum percaya atau menyajikan sebuah angka ringkas, tanyakan:

1. Dibanding periode apa? Mengapa periode itu yang dipilih?
2. Dasarnya berapa? Persentase dari angka kecil perlu angka mentah.
3. Rata-rata jenis apa, dan bobotnya apa?
4. Nominal atau riil?
5. Apakah campurannya berubah?
6. Apa yang terjadi di antara titik awal dan akhir?

Enam pertanyaan ini juga berguna saat kamu menerima laporan dari tim. Kamu tidak perlu menghitung ulang semuanya, cukup bertanya pada titik yang tepat.

## Studi Kasus: "Penjualan Naik Terus, Kok Uang Terasa Sempit?"

Semua angka adalah angka ilustrasi (ilustrasi terpisah). Pak Hasan (fiktif) bangga karena penjualan Pelita Jaya naik setiap tahun selama empat tahun. Dina, anaknya, merasa ada yang tidak cocok: laba terasa tidak bertambah. Ia mengumpulkan data:

| Tahun | Penjualan (juta) | Laba kotor (juta) | Indeks harga umum |
|---|---|---|---|
| 1 | 900 | 270 | 100 |
| 2 | 990 | 287 | 108 |
| 3 | 1.080 | 302 | 118 |
| 4 | 1.180 | 318 | 127 |

**Langkah 1: pertumbuhan nominal.** Per tahun sekitar 10,0%, 9,1%, dan 9,3%. CAGR (1.180 / 900)^(1/3) - 1 = sekitar 9,45%. Pak Hasan benar, penjualan naik terus.

**Langkah 2: koreksi inflasi.** Penjualan riil: 900,0; 916,7; 915,3; 929,1. CAGR riil hanya sekitar 1,07% per tahun. Dalam daya beli, usaha nyaris diam di tempat.

**Langkah 3: margin.** Margin kotor turun: 30,0%; 29,0%; 28,0%; 26,9%. Penjualan bertambah tetapi setiap rupiahnya menyisakan lebih sedikit.

**Langkah 4: cari sebabnya.** Dina punya dua dugaan. Pertama, harga bahan naik lebih cepat daripada harga jual. Kedua, bauran bergeser ke produk bermargin tipis untuk satu pelanggan grosir. Keduanya meninggalkan jejak berbeda:

- Kalau penyebabnya bahan, margin **tiap produk** turun.
- Kalau penyebabnya bauran, margin tiap produk relatif tetap tetapi **porsi** produk bermargin rendah naik.

Ia tidak bisa membedakannya, karena usaha hanya mencatat total rupiah, bukan lusin per produk.

**Langkah 5: tindakan.** Dina tidak menyimpulkan lebih jauh daripada datanya. Ia mengusulkan: catat penjualan per produk dalam lusin dan rupiah mulai bulan ini, hitung indeks bahan dari nota pembelian, dan tinjau harga setiap enam bulan. Ia menyampaikannya kepada Pak Hasan bukan sebagai "Bapak salah", tetapi "penjualan kita memang naik, sekarang kita cari tahu ke mana larinya".

Pertanyaan diskusi:

1. Mengapa kalimat "penjualan naik terus" benar tetapi menyesatkan?
2. Data tambahan apa yang paling cepat memisahkan dua dugaan Dina?
3. Kalau target tahun ke-5 adalah pertumbuhan riil 5% dengan inflasi diperkirakan 8%, berapa penjualan nominal yang dibutuhkan?

## Kesalahan Umum

- **Menjumlahkan persentase pertumbuhan** antarperiode.
- **Menghitung CAGR dengan jumlah titik data**, bukan jumlah selang.
- **Menganggap CAGR sebagai ramalan.**
- **Merata-ratakan persentase tanpa bobot**, misalnya margin tiga produk dengan penjualan yang sangat berbeda.
- **Memakai bobot yang salah**, misalnya menimbang margin dengan jumlah lusin.
- **Menukar poin indeks atau poin persentase dengan persen.**
- **Membandingkan rupiah antartahun tanpa melihat inflasi.**
- **Memakai CPI untuk semua hal**, padahal biaya bahanmu bisa bergerak sangat berbeda.
- **Memilih periode awal yang menguntungkan** agar cerita terlihat bagus. Selain menyesatkan orang lain, ini juga menipu diri sendiri.

## Rangkuman

- Pertumbuhan berantai dikalikan, tidak dijumlahkan.
- CAGR = (akhir/awal)^(1/n) - 1. Ia meringkas dan sekaligus menyembunyikan naik turun.
- Mean peka terhadap nilai ekstrem, median lebih tahan, geometrik untuk pertumbuhan.
- Rata-rata tertimbang memberi bobot sesuai besaran yang relevan. Margin campuran ditimbang dengan penjualan.
- Efek bauran bisa mengubah margin total tanpa mengubah margin satu produk pun.
- Indeks menyatakan nilai terhadap periode dasar 100. Indeks gabungan memakai bobot jumlah (Laspeyres, Paasche, Fisher).
- Pertumbuhan riil = (1 + nominal) / (1 + inflasi) - 1.
- Rata-rata bergerak membantu melihat tren di balik naik turun bulanan.

## Glosarium

| Istilah | Arti |
|---|---|
| Year on year | Perbandingan dengan periode sama tahun sebelumnya |
| Percentage point | Selisih langsung antara dua persentase |
| CAGR | Pertumbuhan majemuk rata-rata per tahun |
| Geometric mean | Rata-rata dari faktor yang dikalikan |
| Median | Nilai tengah data terurut |
| Weighted average | Rata-rata tertimbang |
| Mix effect | Perubahan hasil gabungan karena campuran bergeser |
| Base period | Periode dasar indeks, bernilai 100 |
| Laspeyres index | Indeks harga berbobot jumlah periode dasar |
| Paasche index | Indeks harga berbobot jumlah periode sekarang |
| CPI | Indeks harga konsumen |
| Nominal value | Nilai seperti tercatat |
| Real value | Nilai setelah dikoreksi perubahan harga |
| Moving average | Rata-rata bergerak |

## Soal Latihan

Semua angka ilustrasi.

### Bagian A: Konsep

1. Mengapa penurunan 40% tidak bisa dipulihkan oleh kenaikan 40%?
2. Kapan median lebih berguna daripada mean, dan kapan sebaliknya?
3. Mengapa CAGR bisa menyesatkan? Beri dua alasan.
4. Margin semua produk tidak berubah, tetapi margin total turun. Jelaskan.
5. Apa beda indeks Laspeyres dan Paasche, dan mana yang lebih praktis untuk usaha kecil?

### Bagian B: Hitungan

1. Penjualan (juta) selama lima tahun: 200, 230, 207, 260, 300. Hitung pertumbuhan tiap tahun, rata-rata aritmetiknya, dan CAGR.
2. Studio Kanvas menargetkan pendapatan naik 1,5 kali dalam 4 tahun. Berapa CAGR yang dibutuhkan?
3. Parafin dibeli 30 kg pada Rp 30.000, 60 kg pada Rp 34.000, dan 35 kg pada Rp 36.000. Hitung harga rata-rata tertimbang per kg.
4. Tiga produk dengan (harga; biaya) per lusin: (40.000; 26.000), (90.000; 63.000), (200.000; 170.000). Bulan 1 terjual 500, 200, dan 50 lusin. Bulan 2 terjual 300, 200, dan 120 lusin. Hitung margin campuran tiap bulan dan jelaskan perubahannya.
5. Tahun dasar: A 300 unit pada Rp 24.000, B 20 unit pada Rp 100.000, C 50 unit pada Rp 30.000. Harga sekarang: Rp 26.400, Rp 95.000, dan Rp 36.000. Hitung indeks Laspeyres.
6. Penjualan naik dari Rp 800 juta ke Rp 950 juta dalam 3 tahun, sementara indeks harga naik dari 100 ke 115. Hitung CAGR nominal dan CAGR riil.

### Bagian C: Kasus

**C1. "Laporan yang terlalu indah."** Kepala pemasaran sebuah usaha fiktif melaporkan: "Pelanggan korporat tumbuh 300%, rata-rata nilai pesanan Rp 12 juta, dan penjualan naik 8%." Diketahui: pelanggan korporat naik dari 1 menjadi 4; nilai delapan pesanan bulan ini (juta) 3, 4, 4, 5, 5, 6, 6, 63; inflasi ilustrasi 6%. Uji ketiga klaim dan tulis ulang laporannya dalam tiga kalimat yang jujur.

## Tugas Lapangan: Indeks Bahan Pabrik Lilin

Alokasikan sekitar satu sampai dua minggu. Bicarakan dulu dengan ayahmu. Harga dan supplier adalah informasi sensitif, jadi simpan dengan aman.

1. Daftar 3 sampai 6 bahan utama beserta satuannya.
2. Kumpulkan harga dan jumlah pembelian dari nota, sejauh yang tersedia. Kalau catatan lama tidak ada, jadikan bulan ini periode dasar dan tulis itu dengan jujur.
3. Hitung harga rata-rata tertimbang tiap bahan, lalu indeks gabungan Laspeyres.
4. Perkirakan porsi bahan dalam biaya per lusin satu produk, lalu hitung dampak kenaikan bahan 10% terhadap marginnya. Tandai angka perkiraan.
5. Mulai catat penjualan per produk dalam lusin dan rupiah, supaya tiga bulan lagi kamu bisa memisahkan efek harga dan efek bauran.

Kirim tabel (boleh disamarkan menjadi indeks) dan satu paragraf temuan kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Frank S. Budnick, *Applied Mathematics for Business, Economics, and the Social Sciences*.
- David Spiegelhalter, *The Art of Statistics*. Cara membaca angka ringkas dengan kritis.
- Darrell Huff, *How to Lie with Statistics*. Ringan, dengan contoh lama yang polanya masih relevan.

Di bab berikutnya kamu akan memakai gagasan perubahan lebih jauh: apa arti "marginal", dan bagaimana mencari titik laba maksimum atau biaya minimum.
