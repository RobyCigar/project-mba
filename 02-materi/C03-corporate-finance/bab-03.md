# Bab 3. Risiko dan Imbal Hasil

> C03 Corporate Finance. Bab ini memakai ide nilai waktu uang dari bab 2 dan cara pandang "nilai, bukan sekadar laba" dari bab 1. Siapkan spreadsheet, karena kamu akan menghitung simpangan baku dan beta sendiri.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menghitung imbal hasil satu periode dan beberapa periode, serta membedakan rata-rata aritmetik dan geometrik.
2. Mengukur risiko dengan nilai harapan, varians, dan simpangan baku, dan memahami apa yang tidak ditangkap ukuran itu.
3. Menjelaskan mengapa menggabungkan dua sumber pendapatan bisa menurunkan risiko, dan kapan tidak.
4. Membedakan risiko sistematis dan risiko spesifik.
5. Menafsirkan dan menghitung beta sederhana.
6. Memakai CAPM untuk memperkirakan imbal hasil yang diminta, sambil tahu keterbatasannya.
7. Menyusun peta risiko untuk usaha keluarga yang pemiliknya tidak terdiversifikasi.

Kalau di akhir bab kamu bisa menjawab pertanyaan "usaha ini seberapa berisiko, risiko yang mana, dan imbal hasil berapa yang pantas diminta untuk menanggungnya", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Sediakan sekitar dua minggu. Minggu pertama: 3.1 sampai 3.5, lalu hitung ulang contoh di spreadsheet tanpa melihat hasilnya. Minggu kedua: 3.6 sampai akhir, soal, dan tugas lapangan.

Di bab ini ada istilah statistik seperti varians, kovarians, dan korelasi. Kamu tidak perlu menguasai teori statistiknya dulu (itu urusan C05). Cukup pahami artinya dan cara menghitungnya. Latar Sistem Informasi kamu membantu di sini: anggap saja ini fungsi agregasi atas sebuah deret data.

Semua angka usaha di bab ini adalah **angka ilustrasi** atau **ilustrasi terpisah**. Angka tingkat bunga, premi risiko, dan beta juga karangan untuk latihan. Untuk keputusan nyata, cek yang terbaru.

## 3.1 Mengapa Risiko Harus Masuk Hitungan

Bayangkan kamu punya Rp 100 juta. Ada dua tawaran. Tawaran pertama: setahun lagi kamu pasti menerima Rp 108 juta. Tawaran kedua: setahun lagi kamu menerima Rp 140 juta kalau sebuah proyek berhasil, atau Rp 80 juta kalau gagal, dengan peluang sama. Rata-rata tawaran kedua adalah Rp 110 juta, lebih tinggi dari tawaran pertama.

Apakah tawaran kedua lebih baik? Tergantung. Kalau Rp 100 juta itu dana sekolah anak yang harus dibayar tahun depan, kemungkinan kehilangan Rp 20 juta bisa sangat menyakitkan. Kalau itu sebagian kecil dari kekayaanmu, tambahan rata-rata Rp 2 juta mungkin terasa terlalu kecil untuk risiko sebesar itu. Dua orang waras bisa memilih berbeda.

Dari sini muncul gagasan inti keuangan: **imbal hasil** (return) tidak bisa dinilai tanpa **risiko** (risk). Proyek dengan untung 20% belum tentu lebih baik daripada proyek dengan untung 12%. Yang perlu ditanyakan: 20% itu seberapa pasti, dan kalau meleset, melesetnya sejauh apa?

Di bab 2 kamu mendiskontokan arus kas dengan sebuah tingkat bunga. Angka itu tidak jatuh dari langit. Ia mencerminkan dua hal: kompensasi karena menunggu, dan kompensasi karena menanggung ketidakpastian. Bab ini membahas bagian kedua. Bab 4 lalu menggabungkannya menjadi biaya modal.

### Orang umumnya tidak suka risiko

Dalam keuangan, kita biasanya menganggap orang bersifat **risk averse** (enggan risiko). Artinya bukan "tidak mau mengambil risiko sama sekali", melainkan "mau menanggung risiko tambahan hanya kalau ada tambahan imbal hasil yang diharapkan". Tambahan itu disebut **premi risiko** (risk premium).

```
Imbal hasil yang diminta = imbal hasil bebas risiko + premi risiko
```

**Imbal hasil bebas risiko** (risk-free rate) adalah imbal hasil dari instrumen yang risiko gagal bayarnya dianggap sangat kecil. Dalam praktik orang memakai imbal hasil surat utang pemerintah dengan mata uang dan jangka waktu yang sesuai. Angkanya berubah terus, jadi cek yang terbaru. Di bab ini kita pakai 6% sebagai angka ilustrasi.

Perhatikan kata "diharapkan". Premi risiko bukan jaminan. Kalau pasti dapat, namanya bukan risiko.

## 3.2 Mengukur Imbal Hasil

### Imbal hasil satu periode

Imbal hasil selama satu periode terdiri dari dua sumber: uang yang kamu terima selama periode itu (dividen, bagi hasil, sewa, kupon) dan perubahan nilai asetnya.

```
Imbal hasil = (Nilai akhir - Nilai awal + Penerimaan selama periode) / Nilai awal
```

Contoh ilustrasi terpisah: kamu menyertakan Rp 10.000.000 ke usaha teman. Setahun kemudian kamu menerima bagi hasil Rp 500.000 dan porsimu ditaksir bernilai Rp 11.000.000. Imbal hasilnya (11.000.000 - 10.000.000 + 500.000) dibagi 10.000.000, yaitu 15%.

Untuk usaha yang tidak diperjualbelikan di bursa, "nilai akhir" adalah taksiran. Jujurlah soal itu. Bagi hasil Rp 500.000 adalah fakta, sedangkan kenaikan nilai porsi Rp 1.000.000 adalah pendapat sampai ada orang yang mau membelinya.

### Imbal hasil beberapa periode

Misalkan sebuah investasi menghasilkan +20% di tahun pertama, -10% di tahun kedua, dan +15% di tahun ketiga. Ada dua cara merata-ratakan.

**Rata-rata aritmetik** (arithmetic mean): jumlahkan lalu bagi banyaknya periode. (20 - 10 + 15) / 3 = 8,33%.

**Rata-rata geometrik** (geometric mean): tingkat tetap yang menghasilkan nilai akhir yang sama.

```
Rata-rata geometrik = (1,20 x 0,90 x 1,15)^(1/3) - 1 = 7,49%
```

Selisihnya muncul karena naik turun. Contoh ekstrem: tahun pertama +50%, tahun kedua -50%. Rata-rata aritmetik 0%, seolah kamu impas. Kenyataannya Rp 100 menjadi Rp 150, lalu menjadi Rp 75. Kamu rugi 25%, atau rata-rata geometrik sekitar -13,4% per tahun.

Kapan memakai yang mana:

| Pertanyaan | Ukuran yang cocok |
|---|---|
| Sebenarnya uang saya tumbuh berapa per tahun selama tiga tahun lalu? | Geometrik |
| Kira-kira berapa nilai harapan imbal hasil untuk satu tahun ke depan? | Aritmetik, dengan hati-hati |

Kalau ada orang menawarkan investasi dengan "rata-rata 25% setahun", tanyakan rata-rata yang mana, dari periode apa, dan berapa tahun terburuknya.

## 3.3 Mengukur Risiko

### Dari satu angka ke sebaran

Untuk masa depan, kita tidak punya satu angka. Kita punya beberapa kemungkinan. Cara paling sederhana adalah menyusun beberapa keadaan, memberi peluang pada tiap keadaan, dan menaksir imbal hasil di masing-masing keadaan.

Contoh, ilustrasi terpisah dari data baku Pelita Jaya. Dina membayangkan dua lini produk dan mencoba menaksir imbal hasil tahunan atas modal yang ditanam di masing-masing lini. Lini pertama lilin rumah tangga, yang permintaannya naik ketika listrik sering padam. Lini kedua lilin hias untuk hampers, yang laku ketika orang sedang longgar membelanjakan uang.

| Keadaan tahun depan | Peluang | Lilin rumah tangga | Lilin hias |
|---|---|---|---|
| Banyak gangguan listrik | 30% | 30% | 5% |
| Normal | 50% | 14% | 25% |
| Ekonomi lesu | 20% | 10% | -10% |

Peluang dan imbal hasil di atas adalah tebakan terdidik, bukan data pasar. Nilai latihan ini justru karena memaksa kamu menuliskan tebakanmu.

### Nilai harapan

**Nilai harapan** (expected return) adalah rata-rata tertimbang dengan peluang sebagai bobot.

```
E(rumah tangga) = 0,3 x 30 + 0,5 x 14 + 0,2 x 10 = 18%
E(hias)         = 0,3 x 5  + 0,5 x 25 + 0,2 x (-10) = 12%
```

### Varians dan simpangan baku

**Varians** (variance) mengukur seberapa jauh hasil menyebar dari nilai harapan. Selisih tiap hasil dengan nilai harapan dikuadratkan, lalu dirata-rata dengan bobot peluang. **Simpangan baku** (standard deviation) adalah akar dari varians, sehingga satuannya kembali persen.

Untuk lilin rumah tangga:

| Keadaan | Selisih dari 18% | Kuadrat selisih | Peluang x kuadrat |
|---|---|---|---|
| Gangguan listrik | 12 | 144 | 43,2 |
| Normal | -4 | 16 | 8,0 |
| Lesu | -8 | 64 | 12,8 |
| **Varians** | | | **64,0** |

Simpangan baku = akar 64 = 8%. Untuk lilin hias, dengan cara yang sama, varians 196 dan simpangan baku 14%.

Ringkasnya: lilin rumah tangga punya nilai harapan lebih tinggi **dan** sebaran lebih kecil. Kalau hanya boleh memilih satu lini dan angkanya dipercaya, pilihannya jelas. Tetapi tunggu sampai 3.5, karena lilin hias ternyata masih berguna.

### Cara membaca simpangan baku

Simpangan baku 8% berarti hasil "khas" meleset sekitar 8 poin persen di sekitar 18%. Kalau sebaran imbal hasil kira-kira berbentuk lonceng (distribusi normal), sekitar dua pertiga hasil berada dalam satu simpangan baku, yaitu 10% sampai 26%. Anggapan bentuk lonceng ini sering terlalu optimistis. Di dunia nyata kejadian ekstrem lebih sering muncul daripada ramalan kurva lonceng.

### Yang tidak ditangkap simpangan baku

- **Arah.** Simpangan baku menghukum kejutan naik sama besar dengan kejutan turun. Padahal yang kamu takutkan biasanya kejutan turun.
- **Kehancuran.** Dua usaha bisa punya simpangan baku sama, tetapi yang satu punya peluang kecil bangkrut total dan yang lain tidak.
- **Ketidakpastian yang tidak bisa diberi angka.** Perubahan aturan, gudang terbakar, atau orang kunci sakit sulit diberi peluang yang meyakinkan.

Karena itu, lengkapi angka dengan dua pertanyaan sederhana: berapa kerugian terburuk yang masuk akal, dan apakah usaha masih hidup kalau itu terjadi? Analisis sensitivitas dan skenario untuk proyek dibahas lebih dalam di bab 6.

### Koefisien variasi

Kalau nilai harapan dua pilihan sangat berbeda, bandingkan risiko per unit imbal hasil.

```
Koefisien variasi = Simpangan baku / Nilai harapan
```

Lilin rumah tangga: 8 / 18 = 0,44. Lilin hias: 14 / 12 = 1,17. Artinya lilin hias menanggung jauh lebih banyak sebaran untuk tiap poin imbal hasil. Ukuran ini tidak berguna kalau nilai harapan mendekati nol atau negatif.

## 3.4 Hubungan Risiko dan Imbal Hasil

Di pasar yang berjalan wajar, aset yang lebih berisiko harus **menawarkan** imbal hasil harapan lebih tinggi. Kalau tidak, tidak ada yang mau membelinya, harganya turun, dan karena harga turun, imbal hasil harapan bagi pembeli baru menjadi naik.

| Jenis | Urutan risiko umum | Urutan imbal hasil yang diminta |
|---|---|---|
| Surat utang pemerintah jangka pendek | Paling rendah | Paling rendah |
| Surat utang perusahaan yang kuat | Rendah sampai sedang | Sedikit di atas pemerintah |
| Saham perusahaan besar | Tinggi | Lebih tinggi |
| Penyertaan di usaha kecil yang tidak likuid | Sangat tinggi | Paling tinggi |

Tabel ini urutan konseptual, bukan janji. Dalam satu tahun tertentu, saham bisa menghasilkan jauh di bawah deposito. Itulah arti risiko.

Dua kesalahan logika sering muncul di sini. Pertama, "berisiko tinggi, jadi imbal hasilnya tinggi." Yang benar: risiko tinggi membuat kamu **berhak meminta** imbal hasil tinggi, tetapi banyak usaha berisiko tinggi yang tidak mampu memberikannya, dan itu investasi buruk. Kedua, "imbal hasil tinggi dan dijamin." Tawaran seperti itu layak dicurigai. Cek izin dan legalitas pihak yang menawarkan ke otoritas yang berwenang.

## 3.5 Diversifikasi

### Dua lini sekaligus

Kembali ke dua lini lilin. Apa yang terjadi kalau Dina membagi modal 50:50? Imbal hasil gabungan di tiap keadaan adalah rata-ratanya.

| Keadaan | Peluang | Gabungan 50:50 |
|---|---|---|
| Gangguan listrik | 30% | 17,5% |
| Normal | 50% | 19,5% |
| Lesu | 20% | 0% |

Nilai harapannya 15%, tepat di tengah antara 18% dan 12%. Tetapi simpangan bakunya sekitar 7,5%, **lebih kecil daripada masing-masing lini** (8% dan 14%). Menambahkan lini yang lebih berisiko justru menurunkan sebaran gabungan. Ini inti **diversifikasi** (diversification).

Sebabnya: kedua lini tidak bergerak searah. Saat listrik sering padam, lilin rumah tangga bagus sementara lilin hias lemah. Saat normal, sebaliknya.

### Kovarians dan korelasi

**Kovarians** (covariance) mengukur apakah dua hasil cenderung menyimpang ke arah yang sama.

```
Kovarians = jumlah dari: peluang x (A - E(A)) x (B - E(B))
Korelasi  = Kovarians / (simpangan baku A x simpangan baku B)
```

Untuk contoh kita kovariansnya -16, sehingga korelasinya -16 / (8 x 14) = -0,14. **Korelasi** (correlation) selalu berada antara -1 dan +1:

| Korelasi | Arti | Manfaat diversifikasi |
|---|---|---|
| +1 | Selalu bergerak seirama | Tidak ada |
| Antara 0 dan +1 | Cenderung searah | Ada, sebagian |
| 0 | Tidak berhubungan | Cukup besar |
| Negatif | Cenderung berlawanan | Besar |
| -1 | Selalu berlawanan sempurna | Risiko bisa dihapus dengan campuran tertentu |

### Risiko portofolio dua aset

**Portofolio** (portfolio) adalah kumpulan aset yang dipegang bersamaan. Varians portofolio dua aset:

```
Varians = wA^2 x sA^2 + wB^2 x sB^2 + 2 x wA x wB x r x sA x sB

wA, wB = bobot tiap aset (jumlahnya 1)
sA, sB = simpangan baku
r      = korelasi
```

Coba beberapa bobot untuk dua lini tadi.

| Porsi rumah tangga | Porsi hias | Nilai harapan | Simpangan baku |
|---|---|---|---|
| 0% | 100% | 12,0% | 14,0% |
| 25% | 75% | 13,5% | 10,4% |
| 50% | 50% | 15,0% | 7,5% |
| 75% | 25% | 16,5% | 6,5% |
| 100% | 0% | 18,0% | 8,0% |

Ada campuran dengan risiko paling rendah, sekitar 73% rumah tangga dan 27% hias, dengan simpangan baku sekitar 6,5% dan nilai harapan 16,4%. Perhatikan bahwa porsi 0% sampai sekitar 70% rumah tangga tidak masuk akal: kamu bisa mendapat imbal hasil lebih tinggi dengan risiko lebih rendah hanya dengan menambah porsi rumah tangga. Portofolio yang tidak bisa diperbaiki seperti itu disebut **efisien** (efficient). Gagasan ini dirumuskan Harry Markowitz pada 1950-an dan menjadi dasar teori portofolio modern.

### Pengaruh korelasi

Misalkan aset A punya simpangan baku 20% dan aset B 30%, dengan bobot sama. Lihat apa yang terjadi saat korelasinya berbeda.

| Korelasi | Simpangan baku portofolio |
|---|---|
| +1 | 25,0% |
| +0,3 | 20,4% |
| 0 | 18,0% |
| -1 | 5,0% |

Pelajarannya praktis. Membuka lini baru yang pelanggannya sama, musimnya sama, dan bahan bakunya sama bukan diversifikasi yang berarti. Kamu hanya memperbesar taruhan yang sama.

### Hati-hati: diversifikasi usaha tidak gratis

Dalam contoh di atas kita membagi modal seolah tanpa biaya. Di usaha nyata, lini baru butuh cetakan, pembelajaran, stok, perhatian, dan saluran penjualan. Perhatian pemimpin adalah sumber daya paling terbatas di usaha 3 sampai 4 orang. Diversifikasi yang membuat kedua lini dikerjakan setengah-setengah bisa menambah risiko operasi. Diversifikasi di tingkat korporasi dibahas khusus di konsentrasi AIM.

### Mencari diversifikasi yang nyata

Di usaha kecil, korelasi jarang bisa dihitung dengan rapi. Kamu masih bisa menilainya dengan bertanya: **kejadian apa yang akan memukul keduanya sekaligus?** Semakin panjang daftarnya, semakin tinggi korelasinya.

| Usulan | Yang dibagi bersama | Perkiraan keseiramaan |
|---|---|---|
| Warna lilin baru untuk pelanggan yang sama | Pelanggan, bahan, mesin, musim | Sangat tinggi |
| Lilin hias untuk pembeli hampers | Bahan dan proses, pembeli berbeda | Sedang |
| Pelanggan baru di daerah lain | Bahan dan proses, pasar lokal berbeda | Sedang |
| Supplier bahan kedua | Mengurangi risiko pasokan, harga dasar mungkin sama | Tergantung sumber bahan supplier |

Baris terakhir sering mengecoh. Dua supplier yang membeli dari importir yang sama akan kosong pada saat yang sama. Tanyakan dari mana mereka mengambil barang. Diversifikasi dinilai dari sumber risikonya, bukan dari jumlah nama di daftar.

## 3.6 Risiko Sistematis dan Risiko Spesifik

Sekarang bayangkan bukan dua aset, tetapi puluhan. Apakah risiko bisa habis?

Misalkan setiap aset punya simpangan baku 40%, korelasi antaraset rata-rata 0,25, dan bobotnya sama rata.

| Jumlah aset | Simpangan baku portofolio |
|---|---|
| 1 | 40,0% |
| 2 | 31,6% |
| 5 | 25,3% |
| 10 | 22,8% |
| 30 | 21,0% |
| 100 | 20,3% |

Penurunannya tajam di awal, lalu mendatar di sekitar 20%. Ada bagian yang tidak bisa hilang betapapun banyaknya aset. Maka risiko total dibagi dua.

- **Risiko spesifik** (specific risk, disebut juga unsystematic atau diversifiable risk): kejadian yang menimpa satu usaha atau satu industri kecil. Mesin rusak, supplier tunggal berhenti, pelanggan terbesar pindah, orang kunci sakit. Sebagian besar bisa diredam dengan memegang banyak aset yang berbeda.
- **Risiko sistematis** (systematic risk, disebut juga market risk): kejadian yang memengaruhi hampir semua usaha sekaligus. Resesi, lonjakan suku bunga, pelemahan kurs, pandemi. Tidak bisa hilang dengan menambah aset.

Lalu muncul kesimpulan yang penting sekaligus sering disalahpahami: **pasar hanya memberi premi untuk risiko sistematis**. Alasannya, investor bisa membuang risiko spesifik dengan murah lewat diversifikasi, sehingga tidak ada yang mau membayar mereka karena sengaja menanggungnya.

Kesimpulan itu berlaku untuk investor yang terdiversifikasi. Pak Hasan dan keluarganya bukan investor seperti itu. Kita bahas di 3.10 dan 3.11.

### Latihan memilah

| Kejadian | Jenis |
|---|---|
| Harga parafin melonjak karena gejolak harga minyak dunia | Sebagian besar sistematis, terasa di banyak industri |
| Supplier pewarna langganan tutup | Spesifik |
| Daya beli turun karena resesi | Sistematis |
| Satu batch lilin retak karena suhu tuang salah | Spesifik |
| Suku bunga naik | Sistematis |

Batasnya tidak selalu tegas. Yang penting adalah pertanyaannya: apakah kejadian ini kemungkinan menimpa hampir semua usaha pada saat bersamaan?

## 3.7 Beta

### Apa yang diukur

**Beta** mengukur seberapa peka imbal hasil suatu aset terhadap pergerakan pasar secara keseluruhan. Pasar diwakili portofolio yang sangat luas, dalam praktik sebuah indeks saham.

| Beta | Arti |
|---|---|
| 1,0 | Rata-rata bergerak sebesar pasar |
| Di atas 1 | Menguatkan gerakan pasar (misalnya 1,5: pasar turun 10%, aset cenderung turun 15%) |
| Antara 0 dan 1 | Meredam gerakan pasar |
| 0 | Tidak berhubungan dengan pasar |
| Negatif | Cenderung berlawanan (jarang) |

Beta bukan risiko total. Usaha tambang eksplorasi bisa punya risiko total sangat besar tetapi beta sedang, karena sebagian besar ketidakpastiannya spesifik.

Sebagai intuisi, usaha yang menjual kebutuhan pokok cenderung berbeta lebih rendah daripada usaha yang menjual barang mewah atau barang yang pembeliannya bisa ditunda. Dua hal lain memperbesar beta: biaya tetap operasional yang tinggi (operating leverage, lihat C02) dan utang yang besar (dibahas lagi di bab 4 dan bab 8).

### Menghitung beta

```
Beta = Kovarians(aset, pasar) / Varians(pasar)
```

Contoh, ilustrasi terpisah, dengan imbal hasil lima periode dalam persen.

| Periode | Pasar | Saham S | Selisih pasar | Selisih S | Hasil kali | Kuadrat selisih pasar |
|---|---|---|---|---|---|---|
| 1 | 5 | 8 | 3 | 5 | 15 | 9 |
| 2 | -4 | -7 | -6 | -10 | 60 | 36 |
| 3 | 8 | 11 | 6 | 8 | 48 | 36 |
| 4 | -2 | -2 | -4 | -5 | 20 | 16 |
| 5 | 3 | 5 | 1 | 2 | 2 | 1 |
| Jumlah | 10 | 15 | 0 | 0 | 145 | 98 |

Rata-rata pasar 2% dan rata-rata S 3%. Beta = 145 / 98 = sekitar 1,48. Pembaginya sama-sama jumlah periode, jadi boleh langsung membagi jumlah. Di spreadsheet, fungsi SLOPE dengan imbal hasil aset sebagai Y dan pasar sebagai X memberi angka yang sama.

Lima titik data jauh terlalu sedikit untuk keputusan nyata. Analis biasanya memakai data bertahun-tahun, dan hasilnya tetap bergantung pada periode, frekuensi data (harian, mingguan, bulanan), dan indeks yang dipilih. Dua sumber bisa memberi beta berbeda untuk perusahaan yang sama. Kalau memakai beta dari penyedia data, cek yang terbaru dan cek cara hitungnya.

### Beta portofolio

Beta portofolio adalah rata-rata tertimbang beta isinya. Portofolio 60% aset berbeta 0,8 dan 40% aset berbeta 1,5 punya beta 0,6 x 0,8 + 0,4 x 1,5 = 1,08. Ini lebih sederhana daripada simpangan baku portofolio, karena beta hanya mengukur bagian sistematis, yang tidak saling menghapus.

## 3.8 Capital Asset Pricing Model (CAPM)

### Rumusnya

**CAPM** menghubungkan beta dengan imbal hasil yang diminta. Model ini dikembangkan pada 1960-an, antara lain oleh William Sharpe dan John Lintner.

```
E(R) = Rf + beta x (E(Rm) - Rf)

E(R)         = imbal hasil yang diminta atas aset
Rf           = imbal hasil bebas risiko
E(Rm)        = imbal hasil harapan pasar
E(Rm) - Rf   = premi risiko pasar (market risk premium)
```

Bacanya seperti tarif: mulai dari imbalan menunggu (Rf), lalu tambahkan jumlah risiko sistematis (beta) dikali harga per unit risiko (premi pasar).

### Contoh

Angka ilustrasi: Rf 6%, imbal hasil harapan pasar 13%, sehingga premi pasar 7%.

| Aset | Beta | Perhitungan | Imbal hasil diminta |
|---|---|---|---|
| Surat utang bebas risiko | 0 | 6 + 0 x 7 | 6,0% |
| Usaha defensif | 0,6 | 6 + 0,6 x 7 | 10,2% |
| Rata-rata pasar | 1,0 | 6 + 1,0 x 7 | 13,0% |
| Saham S dari 3.7 | 1,48 | 6 + 1,48 x 7 | sekitar 16,4% |

Kalau seluruh baris itu digambar dengan beta di sumbu datar dan imbal hasil diminta di sumbu tegak, hasilnya garis lurus yang disebut **security market line** (SML).

### Memakai CAPM untuk menilai peluang

Misalkan seorang analis menaksir saham S akan memberi 14%. CAPM bilang untuk beta 1,48 kamu seharusnya meminta sekitar 16,4%. Jadi taksiran 14% tidak cukup untuk risikonya, walaupun 14% lebih tinggi daripada rata-rata pasar 13%. Selisih antara imbal hasil yang ditaksir dan yang diminta model sering disebut **alpha**. Di sini alpha-nya negatif.

Hal yang sama berlaku untuk proyek. Imbal hasil yang diminta atas sebuah proyek bergantung pada risiko **proyek itu**, bukan pada risiko perusahaan yang kebetulan mengerjakannya. Ini akan penting di bab 4.

## 3.9 Keterbatasan CAPM

CAPM bertahan karena sederhana dan memaksa orang memikirkan risiko dengan disiplin. Tetapi asumsinya berat: investor terdiversifikasi, bisa meminjam dan meminjamkan pada tingkat bebas risiko, tidak ada pajak atau biaya transaksi, informasinya sama, dan semua aset bisa diperdagangkan.

Secara empiris, beta saja tidak menjelaskan seluruh perbedaan imbal hasil antarsaham. Eugene Fama dan Kenneth French, misalnya, menunjukkan bahwa faktor ukuran perusahaan dan rasio nilai buku terhadap nilai pasar punya daya jelas tambahan dalam data yang mereka pelajari. Model multifaktor semacam itu banyak dipakai di riset, dengan perdebatan yang belum selesai.

Sikap yang sehat terhadap CAPM:

- Pakai sebagai **titik awal**, bukan jawaban akhir.
- Sajikan hasil sebagai rentang. Ubah beta 0,3 poin saja, dan angkanya bergeser sekitar 2 poin persen pada premi pasar 7%.
- Tulis sumber tiap masukan dan tanggalnya.
- Jangan memakai ketelitian palsu. "16,37%" dari masukan tebakan tidak lebih akurat daripada "sekitar 16%".

## 3.10 Risiko dari Sudut Usaha Keluarga

### Pemilik yang tidak terdiversifikasi

Kekayaan keluarga pemilik usaha kecil sering menumpuk di satu tempat: stok, peralatan, piutang, dan kadang rumah yang dijadikan agunan. Penghasilan bulanan keluarga juga datang dari sana. Kalau usaha jatuh, mereka kehilangan modal dan pendapatan sekaligus.

Bagi pemilik seperti ini, risiko spesifik **sangat terasa**. CAPM berkata pasar tidak memberi premi untuk risiko itu, tetapi keluarga tetap menanggungnya. Konsekuensinya:

- Imbal hasil yang pantas diminta keluarga lebih tinggi daripada angka CAPM biasa.
- Mengurangi risiko spesifik punya nilai nyata, meski tidak menaikkan laba rata-rata.
- Sebagian kekayaan keluarga sebaiknya berada di luar usaha, misalnya dana darurat yang terpisah. Ini sejalan dengan konsep entitas di C01.

Satu cara kasar menggambarkannya adalah **total beta**, yaitu beta dibagi korelasi usaha dengan pasar. Kalau beta 0,9 dan korelasinya hanya 0,4, total beta menjadi 2,25. Ukuran ini memperlakukan seluruh risiko sebagai hal yang harus dibayar. Ia berguna sebagai batas atas, bukan angka presisi. Bab 4 memakainya lagi.

### Peta risiko Pelita Jaya

Dina menyusun daftar berikut. Penilaian di bawah adalah contoh, bukan hasil pengamatan usaha mana pun.

| Risiko | Jenis | Dampak | Peluang | Tindakan awal |
|---|---|---|---|---|
| Takaran dan proses hanya diketahui Pak Hasan | Spesifik | Sangat besar | Sedang | Tulis resep, rekam proses, latih Dina dan satu karyawan |
| Satu supplier bahan utama | Spesifik | Besar | Sedang | Uji supplier kedua dengan pesanan kecil |
| Satu pelanggan porsi penjualan terbesar | Spesifik | Besar | Sedang | Batasi tempo, cari pelanggan baru |
| Kebakaran | Spesifik | Sangat besar | Rendah | Alat pemadam, pisahkan bahan, tanyakan asuransi |
| Harga bahan naik | Sebagian besar sistematis | Sedang | Tinggi | Tinjau harga jual berkala |
| Daya beli melemah | Sistematis | Sedang | Sedang | Jaga kas cadangan, kendalikan biaya tetap |

Perhatikan baris pertama. Ilmu produksi yang hanya ada di kepala satu orang adalah **key person risk** (risiko orang kunci). Ia tidak muncul di neraca, tetapi bisa lebih besar daripada semua risiko lain. Mendokumentasikannya mungkin investasi dengan imbal hasil terbaik di seluruh usaha.

### Empat cara menangani risiko

| Cara | Arti | Contoh |
|---|---|---|
| Hindari | Tidak melakukan kegiatannya | Menolak pesanan bertempo panjang dari pembeli yang tidak dikenal |
| Kurangi | Perkecil peluang atau dampak | Dokumentasi resep, prosedur keselamatan |
| Alihkan | Pindahkan ke pihak lain | Asuransi, uang muka pelanggan |
| Terima | Sadar menanggungnya | Fluktuasi kecil harga kemasan, dengan cadangan kas |

Setiap cara punya biaya. Premi asuransi dan stok cadangan mengurangi imbal hasil rata-rata. Keputusannya: apakah biaya itu sepadan dengan berkurangnya kemungkinan bencana?

## 3.11 Mengukur Risiko Usaha yang Tidak Punya Harga Pasar

Pelita Jaya tidak punya harga saham, sehingga tidak ada deret imbal hasil harian untuk dihitung. Itu bukan alasan untuk tidak mengukur apa pun. Ada tiga sumber yang hampir selalu bisa dikumpulkan: penjualan per bulan, struktur biaya, dan kewajiban tetap.

### Langkah 1: variasi penjualan

Misalkan Dina berhasil mengumpulkan penjualan dua belas bulan dari nota. Deret berikut **ilustrasi terpisah**, bukan bagian dari data baku 2027, dalam juta rupiah.

| Bulan ke | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Penjualan | 60 | 70 | 65 | 80 | 75 | 60 | 55 | 70 | 90 | 100 | 75 | 60 |

Rata-ratanya 860 / 12 = sekitar 71,7. Simpangan baku sampel (fungsi STDEV di spreadsheet) sekitar 13,4, sehingga koefisien variasinya sekitar 0,19. Bulan terendah 55, atau kira-kira 23% di bawah rata-rata.

Gunakan STDEV ketika datamu dianggap contoh dari kemungkinan yang lebih luas, seperti di sini. Contoh di 3.3 memakai peluang yang sudah mencakup seluruh keadaan, sehingga cara hitungnya berbeda.

Sebelum menyimpulkan, pisahkan variasi yang bisa ditebak dari yang tidak. Kalau penjualan selalu naik di bulan ke-9 dan ke-10 karena pesanan tertentu, itu **musiman**. Ia perlu direncanakan (stok dan kas), tetapi bukan kejutan. Dengan satu tahun data kamu belum bisa membedakannya. Dua atau tiga tahun akan jauh lebih berguna.

### Langkah 2: seberapa keras penjualan memukul laba

Variasi penjualan yang sama bisa menghasilkan variasi laba yang sangat berbeda, tergantung struktur biaya. Bandingkan dua susunan (ilustrasi terpisah) yang sama-sama menghasilkan laba 8 juta pada penjualan 70 juta.

- Susunan P: margin kontribusi 40% dari penjualan, biaya tetap 20 juta.
- Susunan Q: margin kontribusi 25%, biaya tetap 9,5 juta.

| Penjualan | Laba susunan P | Laba susunan Q |
|---|---|---|
| 56 (turun 20%) | 2,4 | 4,5 |
| 70 | 8,0 | 8,0 |
| 84 (naik 20%) | 13,6 | 11,5 |

Pada susunan P, penjualan turun 20% membuat laba turun 70%. Pada susunan Q turun sekitar 44%. Titik impas P adalah 20 / 0,40 = 50 juta, sedangkan Q 9,5 / 0,25 = 38 juta. Konsep titik impas dan margin kontribusi dibahas di C02. Di sini yang penting: biaya tetap bekerja seperti pengungkit, ke atas maupun ke bawah.

### Langkah 3: tambahkan kewajiban tetap

Cicilan pinjaman tidak ikut turun ketika penjualan turun. Kalau susunan P masih harus membayar cicilan pokok dan bunga 5 juta per bulan, maka pada penjualan 56 juta laba 2,4 juta tidak cukup menutupnya (walaupun laba dan kas tidak persis sama, lihat C01). Inilah sebabnya usaha dengan penjualan bergejolak sebaiknya berhati-hati menumpuk biaya tetap dan utang sekaligus.

### Langkah 4: tulis kesimpulan dengan bahasa biasa

Contoh catatan Dina: "Penjualan biasanya berayun sekitar 13 juta dari rata-rata 72 juta. Bulan terburuk 55 juta. Dengan biaya tetap sekarang, kita harus tahu apakah kas cukup bila tiga bulan berturut-turut ada di angka 55 juta." Kalimat seperti ini lebih berguna untuk rapat keluarga daripada "koefisien variasi kita 0,19".

## 3.12 Contoh Terpadu: Menimbang Lini Lilin Hias

Sekarang gabungkan alat-alatnya. Ayah dan Dina mempertimbangkan menambah lini lilin hias. Semua angka **ilustrasi terpisah** dan memakai taksiran dari 3.3.

**Pertanyaan 1: apa yang diharapkan?** Kalau 25% modal dipindah ke lini hias, nilai harapan imbal hasil turun dari 18% menjadi 16,5%. Simpangan baku turun dari 8% menjadi 6,5%. Keluarga melepas 1,5 poin rata-rata demi sebaran yang lebih sempit.

**Pertanyaan 2: apa yang terjadi di keadaan buruk?** Hitung per keadaan. Dengan 100% rumah tangga, keadaan lesu memberi 10%. Dengan campuran 75:25, keadaan lesu memberi 0,75 x 10 + 0,25 x (-10) = 5%. Jadi campuran ini **memperburuk** hasil saat ekonomi lesu, walaupun simpangan bakunya lebih kecil. Sebaliknya, pada keadaan normal hasilnya naik dari 14% menjadi 16,75%, dan pada keadaan gangguan listrik turun dari 30% menjadi 23,75%.

Ini contoh nyata mengapa satu angka risiko tidak cukup. Simpangan baku turun terutama karena hasil yang sangat tinggi dan hasil normal saling mendekat, bukan karena keadaan terburuk membaik. Kalau yang dikhawatirkan keluarga adalah tahun lesu, lini hias bukan obatnya. Obatnya mungkin cadangan kas, biaya tetap yang rendah, atau produk yang tetap laku saat orang berhemat.

**Pertanyaan 3: seberapa yakin pada masukannya?** Peluang 30%, 50%, 20% dan imbal hasil tiap keadaan adalah tebakan. Coba ubah peluang lesu menjadi 35% dan normal 35%. Nilai harapan lini hias menjadi 0,3 x 5 + 0,35 x 25 + 0,35 x (-10) = 6,75%. Kesimpulan berubah cukup jauh hanya karena satu pergeseran peluang.

**Pertanyaan 4: apa yang tidak ada di tabel?** Waktu Pak Hasan untuk mengajari proses baru, stok cetakan dan warna yang mungkin tidak terjual, dan perhatian yang terbagi dari lini utama.

**Keputusan yang masuk akal.** Jangan langsung memindahkan 25% modal. Uji dengan produksi kecil yang kerugian maksimumnya sudah disepakati, misalnya satu seri hampers. Catat biaya, waktu, dan penjualannya. Setelah punya data, ganti tebakan dengan angka. Cara ini membeli informasi dengan harga murah.

## 3.13 Studi Kasus

### Kasus 1: Studio Kanvas dan klien raksasa (fiktif, ilustrasi terpisah)

Studio Kanvas punya pendapatan Rp 600 juta setahun. Satu klien menyumbang Rp 390 juta atau 65%. Klien itu puas, membayar tepat waktu, dan menawarkan menambah pekerjaan. Marginnya baik.

Di atas kertas, tahun ini imbal hasil studio tinggi. Tetapi sebarannya tersembunyi. Data tahun-tahun tenang tidak akan menunjukkan apa-apa sampai suatu hari klien mengganti manajer, memangkas anggaran, atau membangun tim sendiri. Kalau itu terjadi dan biaya tetap studio Rp 35 juta per bulan, pendapatan tersisa Rp 17,5 juta per bulan tidak cukup menutupnya.

Pilihan yang dibahas tim:

1. Menerima tambahan pekerjaan dan merekrut dua orang tetap.
2. Menerima tambahan pekerjaan dengan tenaga lepas, sehingga biaya bisa turun saat pekerjaan berhenti.
3. Membatasi porsi klien itu dan menyisihkan waktu untuk mencari klien lain.

Pilihan 1 memberi laba harapan tertinggi dan risiko tertinggi: ketergantungan naik dan biaya tetap naik bersamaan. Pilihan 2 mengurangi sebagian laba tetapi menjaga kelenturan. Pilihan 3 melepas pendapatan sekarang untuk sebaran yang lebih sempit. Tidak ada jawaban otomatis. Yang salah adalah memilih nomor 1 tanpa menghitung berapa bulan studio bertahan bila klien itu pergi.

### Kasus 2: Long-Term Capital Management, 1998

Long-Term Capital Management (LTCM) adalah hedge fund di Amerika Serikat yang didirikan pada 1990-an oleh John Meriwether, dengan mitra yang antara lain termasuk Myron Scholes dan Robert Merton, dua peraih Nobel ekonomi. Strateginya banyak mengandalkan selisih harga kecil antara instrumen yang mirip, dengan perkiraan bahwa selisih itu akan menyempit. Karena keuntungan per transaksi kecil, mereka memakai utang dalam jumlah sangat besar.

Pada 1998, setelah Rusia gagal memenuhi sebagian kewajiban utangnya, investor di banyak pasar serentak lari ke aset yang dianggap aman. Posisi yang dikira saling terpisah bergerak merugikan bersamaan. Kerugian yang diperbesar utang menggerus modal LTCM dengan cepat. Bank sentral Amerika cabang New York memfasilitasi pertemuan, dan sekelompok lembaga keuangan menyuntikkan modal sekitar US$3,6 miliar agar posisinya bisa diurai secara tertib.

Pelajaran untuk kita, walaupun skalanya jauh berbeda:

- Korelasi yang rendah di masa tenang bisa naik tajam di masa krisis, tepat saat diversifikasi paling dibutuhkan.
- Model yang canggih tetap bergantung pada data masa lalu.
- Utang memperbesar akibat kesalahan dan bisa memaksa kamu menyerah sebelum sempat terbukti benar.

## 3.14 Kesalahan Umum

- **Menilai pilihan hanya dari imbal hasil harapan.** Dua pilihan dengan rata-rata sama bisa punya kemungkinan bangkrut yang sangat berbeda.
- **Memakai rata-rata aritmetik untuk menceritakan pertumbuhan masa lalu.** Pakai geometrik.
- **Menganggap banyak produk berarti terdiversifikasi.** Kalau semuanya bergantung pada pelanggan, musim, atau bahan yang sama, korelasinya tinggi.
- **Menyamakan beta dengan risiko total.** Beta hanya bagian sistematis.
- **Menganggap risiko spesifik tidak penting untuk usaha keluarga.** Teorinya untuk investor terdiversifikasi.
- **Menambah premi risiko untuk menutupi arus kas yang terlalu optimistis.** Lebih baik perbaiki taksiran arus kasnya, lalu pakai tingkat diskonto yang sesuai dengan risikonya.
- **Percaya pada dua angka desimal.** Masukannya tebakan.
- **Menganggap tidak pernah terjadi sama dengan tidak mungkin terjadi.**

## Rangkuman

- Imbal hasil terdiri dari penerimaan dan perubahan nilai. Untuk beberapa periode, geometrik menggambarkan pertumbuhan sebenarnya.
- Risiko bisa diukur dengan simpangan baku, tetapi ukuran itu tidak menangkap kehancuran dan ketidakpastian yang tak terukur.
- Menggabungkan aset dengan korelasi di bawah +1 menurunkan sebaran tanpa harus menurunkan imbal hasil sebanding.
- Risiko spesifik bisa diredam dengan diversifikasi, risiko sistematis tidak.
- Beta mengukur kepekaan terhadap pasar. CAPM: E(R) = Rf + beta x premi pasar.
- Pemilik usaha yang tidak terdiversifikasi menanggung risiko total, sehingga pantas meminta lebih dan aktif mengurangi risiko spesifik.

## Glosarium

| Istilah | Arti |
|---|---|
| Return | Imbal hasil dari penerimaan dan perubahan nilai |
| Risk premium | Tambahan imbal hasil yang diminta karena menanggung risiko |
| Risk-free rate | Imbal hasil instrumen yang dianggap bebas risiko gagal bayar |
| Expected return | Rata-rata imbal hasil tertimbang peluang |
| Standard deviation | Simpangan baku, ukuran sebaran |
| Correlation | Ukuran keseiramaan dua hasil, dari -1 sampai +1 |
| Diversification | Menggabungkan hal yang tidak seirama untuk menurunkan risiko |
| Systematic risk | Risiko yang memengaruhi hampir semua usaha |
| Specific risk | Risiko khas satu usaha atau aset |
| Beta | Kepekaan imbal hasil terhadap pasar |
| CAPM | Model yang menghubungkan beta dengan imbal hasil yang diminta |
| Security market line | Garis hubungan beta dan imbal hasil menurut CAPM |
| Key person risk | Risiko akibat ketergantungan pada satu orang |

## Soal Latihan

### Bagian A: Konsep

1. Jelaskan arti "risk averse" tanpa memakai kata "takut".
2. Mengapa rata-rata geometrik biasanya lebih rendah daripada aritmetik ketika imbal hasil naik turun?
3. Sebutkan dua hal yang tidak ditangkap simpangan baku.
4. Kapan menggabungkan dua aset tidak memberi manfaat diversifikasi sama sekali?
5. Mengapa pasar, menurut teori, tidak memberi premi untuk risiko spesifik?
6. Sebuah usaha punya risiko total besar tetapi beta kecil. Bagaimana mungkin?
7. Mengapa kesimpulan soal 5 tidak bisa langsung dipakai keluarga pemilik pabrik kecil?
8. Sebutkan tiga asumsi CAPM yang sulit dipenuhi di dunia nyata.

### Bagian B: Hitungan

**B1.** Kamu menyertakan Rp 20.000.000. Setahun kemudian menerima bagi hasil Rp 1.200.000 dan porsimu ditaksir Rp 19.500.000. Hitung imbal hasilnya.

**B2.** Imbal hasil tiga tahun: +30%, -20%, +10%. Hitung rata-rata aritmetik dan geometrik.

**B3.** Ilustrasi terpisah:

| Keadaan | Peluang | Proyek X | Proyek Y |
|---|---|---|---|
| Baik | 25% | 24% | 2% |
| Sedang | 50% | 12% | 10% |
| Buruk | 25% | 0% | 18% |

Hitung nilai harapan dan simpangan baku tiap proyek, kovarians, korelasi, lalu nilai harapan dan simpangan baku portofolio 50:50. Komentari hasilnya.

**B4.** Dua aset masing-masing bersimpangan baku 20% dan 30%, bobot 50:50. Hitung simpangan baku portofolio untuk korelasi 0,3.

**B5.** Imbal hasil lima periode (persen): pasar 4, -2, 6, 0, 2. Saham T 3, 0, 5, 1, 1. Hitung beta T.

**B6.** Rf 6%, imbal hasil pasar 13%. Berapa imbal hasil yang diminta untuk beta 0,6 dan untuk portofolio 30% beta 0,6 ditambah 70% beta 1,4?

**B7.** Penjualan 70 juta, margin kontribusi 40%, biaya tetap 25 juta. Hitung laba sekarang, laba bila penjualan turun 20%, dan titik impasnya.

### Bagian C: Kasus

**C1. Dua pesanan.** Pelita Jaya ditawari dua peluang (ilustrasi terpisah). Peluang A: pasokan bulanan ke satu toko besar, porsinya akan menjadi 50% penjualan, tempo 60 hari. Peluang B: banyak warung kecil, margin sedikit lebih rendah, bayar tunai, butuh tambahan waktu pengantaran. Analisis risiko keduanya dan beri rekomendasi beserta syaratnya.

**C2. Tawaran investasi.** Kerabat menawarkan penyertaan dengan "imbal hasil 3% per bulan, pasti". Dana yang diminta berasal dari kas usaha. Tulis daftar pertanyaan dan keputusanmu.

## Tugas Lapangan: Peta Risiko Usaha

> Bicarakan dulu dengan ayahmu. Bingkai sebagai upaya menjaga usaha, bukan mencari kelemahan cara kerja beliau.

1. Wawancarai ayahmu: kejadian apa dalam beberapa tahun terakhir yang paling mengganggu penjualan atau produksi? Apa yang paling beliau khawatirkan?
2. Susun minimal delapan risiko dalam tabel seperti di 3.10: jenis, dampak, peluang, tindakan.
3. Kumpulkan penjualan per bulan selama mungkin yang tersedia. Hitung rata-rata, simpangan baku, dan koefisien variasinya. Catat keterbatasan datanya.
4. Hitung porsi pelanggan terbesar dan porsi supplier terbesar.
5. Pilih satu risiko spesifik terbesar dan jalankan satu tindakan kecil dalam 30 hari, misalnya mendokumentasikan takaran satu warna.
6. Tulis satu halaman refleksi dan kirim ke Claude sebagai dosen. Angka boleh disamarkan.

## Bacaan Lanjutan

- Richard A. Brealey, Stewart C. Myers, dan Franklin Allen, *Principles of Corporate Finance*. Bagian tentang risiko dan portofolio.
- Jonathan Berk dan Peter DeMarzo, *Corporate Finance*. Penjelasan CAPM yang runtut.
- Peter L. Bernstein, *Against the Gods: The Remarkable Story of Risk*. Sejarah cara manusia memikirkan risiko.
- Roger Lowenstein, *When Genius Failed*. Kisah LTCM.

Di bab 4 imbal hasil yang diminta ini berubah nama dari sisi perusahaan: ia menjadi **biaya modal**.
