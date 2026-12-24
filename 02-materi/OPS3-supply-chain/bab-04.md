# Bab 4. EOQ, Reorder Point, dan Safety Stock

> OPS3 Supply Chain, Persediaan, dan Perencanaan. Lanjutan bab 3. Siapkan spreadsheet dan catatan pemakaian harian kalau sudah ada. Semua angka contoh adalah angka ilustrasi terpisah, bukan data pabrikmu dan bukan harga pasar.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menghitung EOQ dan menilai seberapa rugi kalau jumlah pesanan menyimpang darinya.
2. Menyesuaikan jumlah pesan dengan kemasan, MOQ, diskon, ruang, kas, dan pesanan gabungan.
3. Menghitung ukuran batch produksi ketika barang masuk bertahap (EPQ).
4. Menghitung reorder point dengan posisi persediaan dan lead time yang benar-benar terjadi.
5. Menghitung safety stock dari data, dari ketidakpastian pemasok, dan dari keduanya.
6. Memilih service level dengan alasan biaya, serta membedakannya dari fill rate.
7. Memilih sistem pengisian ulang, mengujinya dengan simulasi sederhana, dan menuangkannya menjadi kartu aturan.

Kalau di akhir bab orang lain bisa memesan bahan dengan benar hanya dari kartu yang kamu buat, tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Alokasikan dua minggu. C07 bab 6 sudah memperkenalkan EOQ, reorder point, dan safety stock. Di sini kamu melangkah lebih jauh: kendala nyata, batch produksi, pemilihan service level, dan pengujian aturan.

Ketik setiap contoh di spreadsheet dan ubah angkanya. Rumus yang hanya dibaca cepat terlupa. Rumus yang kamu ubah-ubah akan memberimu rasa: mana angka yang sensitif dan mana yang tidak. Untuk biaya S dan H, pakai cara bab 3. Untuk ramalan permintaan dan ukuran error, pakai bab 2.

## 4.1 Dua Pertanyaan yang Harus Dijawab

Setiap aturan persediaan menjawab dua hal: **berapa** sekali pesan, dan **kapan** memesan. EOQ menjawab yang pertama. Reorder point menjawab yang kedua. Safety stock adalah bagian dari jawaban kedua.

Kebiasaan yang paling umum di usaha kecil menjawab keduanya dengan penglihatan: "kalau kelihatan tinggal sedikit, pesan seperti biasa". Cara ini bekerja selama orang yang melihat hadir, ingat, dan tidak sedang sibuk. Tujuan bab ini memindahkan aturan dari mata seseorang ke kertas yang bisa dibaca siapa pun.

Data yang dibutuhkan:

| Simbol | Arti | Sumber |
|---|---|---|
| D | Permintaan atau pemakaian setahun | Kartu stok, rencana produksi |
| d | Pemakaian rata-rata per hari kerja | D dibagi hari kerja |
| sigma_d | Standar deviasi pemakaian harian | Catatan harian |
| L | Lead time rata-rata, dalam hari kerja | Tanggal pesan dan terima |
| sigma_L | Standar deviasi lead time | Riwayat pesanan |
| S | Biaya per pesanan atau setup | Bab 3 |
| H | Biaya simpan per satuan per tahun | Bab 3 |

Satuan harus konsisten. Kalau d dalam kg per hari kerja, L harus dalam hari kerja. Kalau D per tahun, H per tahun. Kesalahan satuan adalah penyebab paling sering hasil yang aneh.

## 4.2 EOQ: Berapa Sekali Pesan

**Economic order quantity** (EOQ) adalah jumlah pesan yang membuat biaya pesan ditambah biaya simpan paling kecil.

```
Biaya pesan setahun  = (D / Q) x S
Biaya simpan setahun = (Q / 2) x H
Total                = (D / Q) x S + (Q / 2) x H

EOQ = akar(2 x D x S / H)
```

Intinya tarik-menarik: pesanan besar berarti jarang memesan tetapi menyimpan banyak. Total terendah terjadi saat biaya pesan sama dengan biaya simpan. Ini berguna sebagai pemeriksaan: kalau hitunganmu menghasilkan dua biaya yang jauh berbeda, ada yang salah.

Contoh parafin: D = 6.000 kg, S = Rp 150.000, H = Rp 5.000 per kg per tahun, 300 hari kerja.

```
EOQ               = akar(2 x 6.000 x 150.000 / 5.000) = 600 kg
Pesanan per tahun = 6.000 / 600 = 10 kali
Jarak antar pesan = 300 / 10    = 30 hari kerja
Total biaya       = 1.500.000 + 1.500.000 = Rp 3.000.000
```

### Seberapa rugi kalau menyimpang

Ada rumus ringkas untuk membandingkan jumlah pesan apa pun (Q) dengan EOQ (Q*):

```
Total(Q) / Total(Q*) = 0,5 x (Q* / Q + Q / Q*)
```

| Q (kg) | Q / Q* | Total dibanding optimum | Total (Rp) |
|---|---|---|---|
| 300 | 0,5 | 1,25 kali | 3.750.000 |
| 600 | 1,0 | 1,00 kali | 3.000.000 |
| 800 | 1,33 | 1,04 kali | 3.125.000 |
| 1.200 | 2,0 | 1,25 kali | 3.750.000 |

Pesan dua kali EOQ hanya menambah biaya 25%, dan menyimpang sepertiga hanya menambah sekitar 4%. Kurvanya landai. Dua akibat praktis: kamu bebas membulatkan ke ukuran karung atau muatan, dan perkiraan S atau H yang agak meleset tidak merusak keputusan.

Perhatikan bahwa persentase itu hanya untuk biaya pesan dan simpan, bukan seluruh pengeluaran. Harga beli parafin setahun Rp 150.000.000 jauh lebih besar daripada Rp 3.000.000 ini. Jangan menghabiskan tenaga mengoptimalkan Rp 125.000 sementara selisih harga pemasok atau cacat produksi bernilai jutaan.

### Asumsinya

EOQ menganggap pemakaian rata sepanjang tahun, biaya tetap, seluruh pesanan datang sekaligus, dan tidak ada potongan menurut jumlah. Untuk bahan dengan pemakaian musiman yang tajam, hitung per musim dengan D yang disetahunkan untuk musim itu, atau rencanakan berdasarkan kebutuhan per minggu (bab 6).

## 4.3 EOQ Bertemu Kenyataan

### Kemasan dan MOQ

Pemasok menjual stearin per karung 25 kg. D = 1.200 kg, S = Rp 150.000, H = Rp 6.000.

```
EOQ = akar(2 x 1.200 x 150.000 / 6.000) = 245 kg
```

Bulatkan ke 250 kg (10 karung). Biayanya praktis sama. Kalau pemasok punya **MOQ** (minimum order quantity) 500 kg, yaitu sekitar dua kali EOQ, biaya pesan dan simpan naik sekitar seperempat, dari kira-kira Rp 1.470.000 menjadi Rp 1.860.000. Itu harga dari MOQ tersebut. Angka ini berguna saat bernegosiasi: kamu tahu berapa yang layak dibayar untuk MOQ lebih kecil.

### Diskon jumlah

Untuk diskon, biaya harga beli ikut masuk karena sekarang berbeda antar pilihan. Langkahnya: hitung EOQ pada tiap tingkat harga, naikkan ke batas minimum tingkat itu kalau perlu, lalu bandingkan D x harga + biaya pesan + biaya simpan. Contoh lengkapnya ada di C07 bab 6 dan studi kasus bab 3. Ingat dua filter sesudahnya: kas untuk sekali bayar dan ruang aman.

Cara lain melihat diskon adalah membandingkan tambahan hemat dengan tambahan modal. Contoh: diskon menghemat Rp 1.500.000 setahun, tetapi butuh stok rata-rata tambahan senilai Rp 7.000.000. Hemat bersih sesudah biaya simpan pada tambahan itu (20% x 7.000.000 = 1.400.000) hanya Rp 100.000. Tidak layak diambil kalau ada risiko apa pun.

### Batas kas dan ruang

EOQ dihitung satu bahan demi satu bahan, seolah kas dan ruang tidak terbatas. Kalau tiga bahan kebetulan dipesan pada minggu yang sama, totalnya bisa melampaui kas. Periksa dengan dua angka:

```
Nilai stok puncak = jumlah (safety stock + Q) x harga, untuk semua bahan
Ruang puncak      = jumlah (safety stock + Q) x ruang per satuan
```

Nilai puncak ini kasus terburuk, karena tidak semua bahan mencapai puncak bersamaan. Kalau melampaui batas, kecilkan Q semua bahan secara proporsional atau atur jadwal supaya puncaknya bergiliran. Karena kurva biaya landai, mengecilkan Q seperlima hanya menambah biaya pesan dan simpan sekitar 2 sampai 3%.

### Pesanan gabungan

Kalau satu pemasok menjual parafin, stearin, dan pewarna, satu kali kirim bisa membawa semuanya. Biaya perjalanan dibayar sekali. Cara sederhananya: tentukan satu jarak antar pesan untuk ketiganya.

Contoh: nilai pakai setahun parafin Rp 150.000.000, stearin Rp 18.000.000, pewarna dan lain-lain Rp 9.000.000, total Rp 177.000.000. Biaya satu kali kirim gabungan Rp 200.000 (Rp 150.000 untuk perjalanan ditambah Rp 25.000 untuk tiap bahan tambahan). Tingkat simpan 20%.

```
T (tahun) = akar( 2 x S gabungan / (tingkat simpan x total nilai pakai) )
          = akar( 2 x 200.000 / (0,2 x 177.000.000) )
          = 0,106 tahun, sekitar 32 hari kerja
```

Artinya cukup pesan bersama kira-kira sebulan sekali, dan jumlah tiap bahan adalah kebutuhannya selama periode itu. Dibanding memesan sendiri-sendiri dengan biaya Rp 150.000 per bahan, total biaya pesan dan simpan turun dari sekitar Rp 4.774.000 menjadi Rp 3.763.000. Selain hemat, jadwal tetap membuat kebiasaan lebih mudah diingat.

## 4.4 Batch Produksi Sendiri: EPQ

Untuk lilin yang kamu buat sendiri, barang tidak datang sekaligus. Ia menumpuk sedikit demi sedikit selama produksi, sambil sebagian langsung dijual. **Economic production quantity** (EPQ) memperhitungkan hal itu.

Simbol tambahan: p adalah laju produksi per hari, d laju permintaan per hari (p harus lebih besar daripada d), dan S biaya setup.

```
Stok maksimum = Q x (1 - d / p)
EPQ = akar( 2 x D x S / ( H x (1 - d / p) ) )
```

Contoh: lilin putih D = 36.000 batang setahun, 300 hari kerja sehingga d = 120 per hari. Saat memproduksi putih, p = 400 batang per hari. Setup ganti warna S = Rp 60.000 (bab 3). H = 20% x biaya Rp 3.500 = Rp 700 per batang per tahun.

```
1 - d/p = 1 - 120/400 = 0,7
EPQ     = akar( 2 x 36.000 x 60.000 / (700 x 0,7) )
        = sekitar 2.970 batang, bulatkan 3.000
Lama produksi satu batch = 3.000 / 400 = 7,5 hari
Satu batch cukup untuk    = 3.000 / 120 = 25 hari
Stok maksimum             = 3.000 x 0,7 = 2.100 batang
```

| Batch (batang) | Biaya setup (Rp) | Biaya simpan (Rp) | Total (Rp) |
|---|---|---|---|
| 1.000 | 2.160.000 | 245.000 | 2.405.000 |
| 3.000 | 720.000 | 735.000 | 1.455.000 |
| 6.000 | 360.000 | 1.470.000 | 1.830.000 |

Perhatikan keterbatasannya. Contoh ini melihat satu produk. Di lapangan, panci dan cetakan dipakai bergantian oleh beberapa warna, dan selama 7,5 hari memproduksi putih, warna lain menunggu. Sebelum memakai EPQ, periksa apakah siklus semua produk muat dalam kapasitas dan apakah stok tiap warna cukup menutup masa gilirannya. Kalau tidak, batch harus diperkecil, yang membuat biaya setup lebih penting untuk diturunkan. Penjadwalan antar produk dan bottleneck dibahas di bab 6.

## 4.5 Reorder Point: Kapan Memesan

**Reorder point** (ROP) adalah level yang memicu pesanan baru.

```
ROP = pemakaian selama lead time + safety stock
    = d x L + SS
```

Contoh parafin: d = 20 kg per hari kerja (6.000 / 300), L = 6 hari kerja. Pemakaian selama menunggu adalah 120 kg. Tanpa ketidakpastian, pesan saat sisa 120 kg.

### Posisi persediaan

Yang dibandingkan dengan ROP bukan stok di rak saja:

```
Posisi persediaan = stok di tangan + sudah dipesan belum datang - sudah dijanjikan
```

"Sudah dijanjikan" adalah bahan yang harus disisihkan, misalnya untuk pesanan besar yang sudah diterima tetapi belum diproduksi. Contoh: di rak 300 kg, tidak ada pesanan dalam perjalanan, dan 150 kg sudah dijanjikan untuk pesanan khusus. Posisimu 150 kg, bukan 300 kg. Dengan ROP 189 kg, kamu harus memesan hari ini.

### Mengukur lead time yang sebenarnya

Lead time dimulai saat kebutuhan diketahui dan selesai saat barang siap dipakai. Termasuk waktu menunggu keputusan, konfirmasi pemasok, pengiriman, dan pemeriksaan. Janji pemasok "tiga hari" sering hanya bagian pengiriman. Catat tiga tanggal untuk setiap pesanan: diputuskan pesan, dipesan, dan siap dipakai.

| Pesanan ke | Diputuskan | Dipesan | Siap dipakai | Lead time (hari kerja) |
|---|---|---|---|---|
| 1 | Senin 4 | Senin 4 | Sabtu 9 | 5 |
| 2 | Kamis 14 | Sabtu 16 | Senin 25 | 9 |

Di pesanan kedua, dua hari hilang hanya karena menunggu orang yang berwenang memesan. Perbaikan paling murah untuk lead time sering ada di dalam rumah sendiri.

## 4.6 Safety Stock

**Safety stock** adalah cadangan untuk menghadapi pemakaian yang lebih tinggi atau kiriman yang lebih lambat daripada rata-rata.

### Cara sederhana saat data belum ada

```
SS = (pemakaian tertinggi per hari x lead time terlama) - (d x L)
```

Kalau tertinggi 30 kg dan lead time terlama 10 hari: (30 x 10) - (20 x 6) = 180 kg. Cara ini cepat dan bisa ditanyakan langsung kepada Pak Hasan, tetapi cenderung boros karena menganggap dua hal terburuk terjadi bersamaan.

### Menghitung standar deviasi

**Standar deviasi** mengukur seberapa jauh data biasanya menyimpang dari rata-rata. Contoh sepuluh hari pemakaian parafin (kg): 18, 22, 25, 15, 20, 27, 17, 21, 19, 16. Rata-ratanya 20.

```
Jumlah kuadrat selisih = 4 + 4 + 25 + 25 + 0 + 49 + 9 + 1 + 1 + 16 = 134
Standar deviasi        = akar(134 / (10 - 1)) = 3,86 kg
```

Di spreadsheet cukup `=STDEV(B2:B11)`. Sepuluh data hanya cukup untuk belajar. Untuk aturan sungguhan, kumpulkan paling tidak beberapa puluh hari, dan pisahkan musim ramai dari musim biasa. Di contoh berikut kita pakai sigma_d = 5 kg, yang sedikit lebih hati-hati.

Kalau kamu sudah membuat ramalan (bab 2), yang perlu disangga bukan naik turunnya pemakaian, melainkan **kesalahan ramalan**. Pakai standar deviasi dari selisih ramalan dan kenyataan. Pola musiman yang sudah diramalkan tidak perlu disangga lagi dengan safety stock.

### Permintaan tidak pasti, lead time tetap

```
SS  = z x sigma_d x akar(L)
ROP = d x L + SS
```

z adalah faktor yang ditentukan service level.

| Service level per siklus | z | SS parafin (kg) | ROP (kg) |
|---|---|---|---|
| 90% | 1,28 | 16 | 136 |
| 95% | 1,65 | 21 | 141 |
| 98% | 2,05 | 26 | 146 |
| 99% | 2,33 | 29 | 149 |

Angka SS dibulatkan ke atas. Mengapa akar(L), bukan L? Karena hari yang boros dan hari yang hemat saling mengimbangi sebagian selama lead time. Ini berlaku kalau pemakaian antar hari tidak saling berkaitan. Kalau satu pesanan besar membuat beberapa hari berturut-turut tinggi, cadangan sebenarnya perlu lebih tebal.

### Lead time juga tidak pasti

```
sigma_total = akar( L x sigma_d^2 + d^2 x sigma_L^2 )
SS          = z x sigma_total
```

Dengan sigma_L = 2 hari:

```
sigma_total = akar(6 x 25 + 400 x 4) = akar(1.750) = 41,8 kg
SS          = 1,65 x 41,8 = 69 kg
ROP         = 120 + 69 = 189 kg
```

Cadangan melonjak dari 21 menjadi 69 kg. Hampir semuanya karena pemasok yang tidak tepat waktu. Kalau sigma_L bisa diturunkan menjadi 1 hari:

```
sigma_total = akar(150 + 400) = 23,5 kg
SS          = 1,65 x 23,5 = 39 kg
```

Penghematan stok 30 kg hanya senilai Rp 750.000 modal, atau sekitar Rp 150.000 biaya simpan setahun. Nilainya kecil untuk parafin, tetapi untuk bahan mahal atau lead time panjang bisa besar. Angka ini membantumu memutuskan seberapa keras perlu memperbaiki jadwal kirim dibanding sekadar menambah stok.

## 4.7 Memilih Service Level

### Dua ukuran yang sering tertukar

**Cycle service level** adalah peluang tidak kehabisan dalam satu siklus pemesanan. **Fill rate** adalah persentase permintaan yang terpenuhi langsung dari stok.

Fill rate dihitung dari perkiraan jumlah kekurangan per siklus:

```
Kekurangan per siklus = sigma_total x L(z)
Fill rate             = 1 - kekurangan per siklus / Q
```

L(z) adalah **loss function** normal baku, angka dari tabel yang menyatakan rata-rata kekurangan.

| z | L(z) | Kekurangan per siklus (kg) | Fill rate (Q = 600) |
|---|---|---|---|
| 1,28 | 0,0475 | 1,99 | 99,67% |
| 1,65 | 0,0206 | 0,86 | 99,86% |
| 2,05 | 0,0074 | 0,31 | 99,95% |
| 2,33 | 0,0034 | 0,14 | 99,98% |

Sigma_total = 41,8 kg. Dengan z = 1,65, kamu kehabisan pada sekitar 1 dari 20 siklus, tetapi 99,86% kebutuhan tetap terpenuhi. Dua kalimat itu sama-sama benar. Saat seseorang berkata "kami mau layanan 99%", tanyakan ukuran yang mana.

### Menurunkan service level dari biaya

Kalau kamu bisa memperkirakan biaya kekurangan per satuan (B), ada pendekatan untuk barang yang permintaannya bisa ditunda:

```
Peluang kehabisan per siklus yang masuk akal = (H x Q) / (B x D)
```

Contoh: H = 5.000, Q = 600, D = 6.000, dan kekurangan 1 kg parafin diperkirakan merugikan B = Rp 20.000 (upah menunggu, beli darurat, dan margin hilang).

```
Peluang kehabisan = (5.000 x 600) / (20.000 x 6.000) = 0,025
Service level      = 97,5%, z sekitar 1,96
```

Jangan menganggap hasilnya presisi, karena B adalah dugaan. Gunanya sebagai arah: bahan yang murah disimpan dan mahal kalau habis layak diberi service level tinggi. Bahan mahal disimpan dan mudah diganti cukup sedang.

| Bahan | Sifat | Service level contoh |
|---|---|---|
| Sumbu ukuran khusus | Murah, satu pemasok, kritis | 99% |
| Parafin | Bahan utama, pemasok terbatas | 95% sampai 98% |
| Kardus standar | Mudah dicari gantinya | 90% sampai 95% |

Untuk barang musiman sekali jual, pendekatan newsvendor di C07 bab 6 lebih tepat daripada ROP.

### Risk pooling

Ingat lilin polos berlabel tiga pelanggan di bab 3. Misalkan tiap label punya sigma harian 10 satuan, lead time 6 hari, z = 1,65, dan permintaan ketiganya tidak saling berkaitan.

```
Disimpan terpisah : 3 x 1,65 x 10 x akar(6)           = 121 satuan
Disimpan gabungan : 1,65 x akar(3 x 10^2) x akar(6)   =  70 satuan
```

Cadangan turun sekitar 42% dengan perlindungan yang sama. Kalau permintaan ketiganya naik bersamaan, misalnya karena hari raya yang sama, manfaat ini jauh lebih kecil.

## 4.8 Sistem Pengisian Ulang

| Sistem | Aturan | Kebutuhan | Cocok untuk |
|---|---|---|---|
| Continuous review (s, Q) | Saat posisi mencapai s, pesan Q | Catatan stok tiap gerak | Bahan bernilai besar |
| Periodic review (R, S) | Tiap R hari, pesan sampai level S | Jadwal tetap | Banyak bahan satu pemasok |
| Min-max (s, S) | Tiap cek, kalau posisi di bawah s, pesan sampai S | Catatan dan jadwal | Pemakaian bergerak besar |
| Two-bin | Wadah pertama kosong, pesan | Dua wadah fisik | Barang murah, banyak macam |

Huruf s dan S di tabel adalah level stok, bukan biaya pesan.

Pada periodic review, cadangan harus menutup jarak cek ditambah lead time:

```
Level target = d x (R + L) + z x sigma_d x akar(R + L)
Jumlah pesan = level target - posisi persediaan
```

Contoh: R = 7, L = 6, d = 20, sigma_d = 5, z = 1,65. Level target = 260 + 30 = 290 kg. Kalau posisi 110 kg saat dicek, pesan 180 kg. Contoh ini menganggap lead time tetap.

Perhatikan cadangannya 30 kg, dibanding 21 kg pada continuous review dengan asumsi yang sama. Selisih itu harga dari tidak memantau setiap hari. Sebaliknya, jadwal tetap mengurangi beban ingatan dan memudahkan pesanan gabungan.

Aturan continuous review juga hanya benar kalau posisi stok dicek setiap hari. Kalau kartu stok baru dilihat Jumat, secara praktis kamu memakai periodic review dengan R = 7, sehingga ROP hasil rumus continuous terlalu rendah.

## 4.9 Permintaan Musiman dan Perubahan

Satu ROP untuk sepanjang tahun cocok hanya kalau pemakaian relatif rata. Untuk usaha lilin yang punya masa ramai, buat dua atau tiga set angka.

| Parameter | Musim biasa | Musim ramai |
|---|---|---|
| d (kg per hari) | 20 | 35 |
| sigma_d (kg) | 5 | 9 |
| L (hari) | 6 | 9 |
| sigma_L (hari) | 2 | 3 |
| SS pada z 1,65 (kg) | 69 | 179 |
| ROP (kg) | 189 | 494 |

Lead time ikut naik karena pemasok juga ramai. Tulis tanggal pergantian di kalender, dan pasang tanggal itu cukup awal, yaitu sebelum pemakaian naik dikurangi lead time. Menurunkan kembali sesudah musim lewat sama pentingnya, supaya sisa bahan tidak menumpuk.

Pesanan besar yang sudah diketahui jangan ditutup dengan safety stock. Kurangi dari posisi persediaan sebagai barang dijanjikan, atau pesan bahan khusus untuknya.

Tinjau angka kalau terjadi salah satu hal ini: pemasok berganti, pemakaian rata-rata bergeser lebih dari kira-kira 20%, ada produk baru, atau kehabisan terjadi dua kali dengan sebab yang sama. Ambang 20% hanya patokan awal, sesuaikan.

## 4.10 Menguji Aturan Sebelum Dipakai

Sebelum menempel aturan di dinding, jalankan di atas kertas. Ambil data pemakaian harian lama dan lihat apa yang akan terjadi kalau aturan itu sudah berlaku.

Contoh: Q = 600, ROP = 189, stok awal 260 kg. Pesanan dibuat di akhir hari ketika posisi 189 atau kurang, dan siap dipakai pada awal hari kerja ketujuh sesudahnya (enam hari penuh menunggu).

| Hari | Stok awal | Datang | Pakai | Stok akhir | Posisi | Pesan |
|---|---|---|---|---|---|---|
| 1 | 260 | 0 | 22 | 238 | 238 | - |
| 2 | 238 | 0 | 25 | 213 | 213 | - |
| 3 | 213 | 0 | 18 | 195 | 195 | - |
| 4 | 195 | 0 | 27 | 168 | 168 | 600 |
| 5 | 168 | 0 | 21 | 147 | 747 | - |
| 6 | 147 | 0 | 24 | 123 | 723 | - |
| 7 | 123 | 0 | 19 | 104 | 704 | - |
| 8 | 104 | 0 | 26 | 78 | 678 | - |
| 9 | 78 | 0 | 23 | 55 | 655 | - |
| 10 | 55 | 0 | 20 | 35 | 635 | - |
| 11 | 35 | 600 | 28 | 607 | 607 | - |

Di hari 5 sampai 10, stok di rak sudah jauh di bawah 189, tetapi tidak ada pesanan baru karena posisi persediaan sudah memperhitungkan 600 kg yang sedang datang. Stok terendah 35 kg, jadi cadangan terpakai sebagian tetapi tidak habis. Itu memang gunanya: kalau cadangan tidak pernah tersentuh selama bertahun-tahun, mungkin terlalu tebal.

Coba ubah dua hal di spreadsheetmu. Buat pesanan datang tiga hari terlambat, lalu naikkan pemakaian hari 5 sampai 10 menjadi 30 kg. Kapan stok habis? Simulasi kecil ini sering lebih meyakinkan bagi pemilik daripada rumus.

## 4.11 Dari Spreadsheet ke Kartu Aturan

### Susunan spreadsheet

Satu baris per bahan. Kolom masukan diberi warna berbeda dari kolom hitungan. Contoh untuk baris 2, dengan kolom B = D, C = hari kerja, D = S, E = H, F = sigma_d, G = L, H = sigma_L, I = z:

```
J2 (d)     =B2/C2
K2 (EOQ)   =SQRT(2*B2*D2/E2)
L2 (SS)    =I2*SQRT(G2*F2^2 + J2^2*H2^2)
M2 (ROP)   =J2*G2+L2
```

Pembulatan ke kemasan dilakukan di kolom terpisah, misalnya `=CEILING(K2,25)` untuk karung 25 kg, supaya angka asli tetap terlihat. Nama fungsi bisa sedikit berbeda antar aplikasi spreadsheet.

### Kartu aturan

| Isi kartu | Contoh parafin |
|---|---|
| Bahan dan spesifikasi | Parafin, sesuai contoh yang disimpan |
| Pesan kalau | Posisi stok 189 kg atau kurang |
| Pesan sebanyak | 600 kg |
| Pemasok utama dan cadangan | Nama dan nomor kontak |
| Lead time biasa dan terlama | 6 dan 10 hari kerja |
| Siapa mengecek dan kapan | Kepala produksi, tiap akhir hari produksi |
| Siapa memesan dan penggantinya | Dina, lalu Pak Hasan |
| Cek saat terima | Berat, warna, kebersihan |
| Tanggal tinjau | Sebelum musim ramai |

Uji kartunya: minta orang yang belum pernah memesan menjalankannya sambil kamu diam. Setiap pertanyaan yang ia ajukan menunjukkan bagian kartu yang kurang.

### Berbagi peran dengan ayahmu

Angka EOQ dan ROP bisa terasa seperti menggantikan pengalaman. Perlakukan sebaliknya: pengalaman ayahmu adalah sumber angkanya. Lead time terlama, masa pemasok libur, dan tanda mutu parafin jelek hanya ada padanya. Sepakati masa uji, misalnya dua bulan, saat rumus memberi saran dan keputusan tetap di tangannya. Catat tiap kali ia memutuskan berbeda beserta alasannya. Catatan itu memperbaiki aturan.

## 4.12 Gagasan yang Sama di Studio Kanvas

Studio Kanvas (fiktif) memakai kredit layanan komputasi yang dibeli per paket. Pemakaiannya naik turun sesuai proyek. Gagasan ROP tetap berlaku: beli paket berikutnya ketika sisa kredit cukup untuk pemakaian selama waktu persetujuan pembelian ditambah cadangan. Kalau sistem pembayaran otomatis tersedia, batas atas tetap perlu supaya satu kesalahan program tidak menghabiskan anggaran. Harga, masa berlaku kredit, dan cara penagihan layanan berubah cepat, jadi cek yang terbaru.

Untuk stok konten, aturan min-max cocok: kalau video siap tayang kurang dari dua minggu jadwal, adakan sesi rekaman sampai ada enam minggu. Sesi rekaman punya biaya setup, sehingga logika EPQ juga muncul di sini.

## 4.13 Contoh Terpandu: Aturan untuk Tiga Bahan

Sekarang gabungkan semua langkah. Semua angka ilustrasi terpisah, dengan 300 hari kerja setahun.

### Parafin

Sudah dihitung: Q = 600 kg, lead time 6 hari dengan sigma_L 2 hari, service level 95%, sehingga SS 69 kg dan ROP 189 kg.

### Stearin

D = 1.200 kg, sehingga d = 4 kg per hari. sigma_d = 2, L = 6, sigma_L = 2, S = Rp 150.000, H = Rp 6.000, karung 25 kg.

```
EOQ         = 245 kg, dibulatkan 250 kg (10 karung)
sigma_total = akar(6 x 4 + 16 x 4) = akar(88) = 9,4 kg
SS          = 1,65 x 9,4 = 15,5, dibulatkan 16 kg
ROP         = 4 x 6 + 16 = 40 kg
```

Karena karungnya 25 kg, ROP 40 kg mudah diterjemahkan untuk orang gudang menjadi "pesan saat tinggal dua karung" (50 kg). Pembulatan ke atas seperti ini menambah cadangan sedikit, dan sepadan dengan aturan yang tidak perlu ditimbang.

### Pewarna merah

D = 96 kg, sehingga d = 0,32 kg per hari. sigma_d = 0,15, L = 8, sigma_L = 3, S = Rp 100.000, H = Rp 30.000, kemasan 1 kg, service level 99% karena murah disimpan dan mengganggu kalau habis.

```
EOQ         = akar(2 x 96 x 100.000 / 30.000) = 25 kg
sigma_total = akar(8 x 0,0225 + 0,1024 x 9) = 1,05 kg
SS          = 2,33 x 1,05 = 2,45, dibulatkan 2,5 kg
ROP         = 0,32 x 8 + 2,5 = 5,1 kg, dibulatkan 6 kg
```

EOQ 25 kg setara sekitar tiga bulan pemakaian. Di bab 3 kamu sudah menetapkan batas simpan dua bulan untuk pewarna, yaitu 16 kg. Pakai 16 kg. Seberapa mahal batas itu?

```
Q / Q*      = 16 / 25 = 0,64
Total       = 0,5 x (1/0,64 + 0,64) = 1,10 kali optimum
Tambahan    = 10% x sekitar Rp 759.000 = sekitar Rp 76.000 setahun
```

Harga yang kecil untuk menghindari pewarna menggumpal. Ini contoh batas praktis yang sah mengalahkan hasil rumus, dengan biayanya diketahui.

### Ringkasan dan pemeriksaan kas

| Bahan | Pesan kalau posisi | Pesan sebanyak | Stok rata-rata (Q/2 + SS) | Nilai rata-rata (Rp) |
|---|---|---|---|---|
| Parafin | 189 kg atau kurang | 600 kg | 369 kg | 9.225.000 |
| Stearin | 50 kg atau kurang | 250 kg | 141 kg | 4.230.000 |
| Pewarna merah | 6 kg atau kurang | 16 kg | 10,5 kg | 1.575.000 |

Total nilai rata-rata sekitar Rp 15.000.000, dengan biaya simpan sekitar Rp 3.000.000 setahun pada tingkat 20%. Nilai puncaknya, kalau ketiganya baru datang bersamaan, adalah (69 + 600) x 25.000 + (16 + 250) x 30.000 + (2,5 + 16) x 150.000, sekitar Rp 27.500.000. Bandingkan dengan kas yang tersedia dan ruang aman. Angka rata-rata stearin dan pewarna memakai SS hasil hitungan, sehingga titik pesan yang dibulatkan ke atas akan membuat angka nyatanya sedikit lebih tinggi.

Yang juga penting adalah apa yang tidak ada di tabel: siapa yang mencatat pemakaian setiap hari. Tanpa catatan itu, tiga baris aturan ini hanya hiasan dinding.

### Ketika aturan berbeda dengan kebiasaan

Misalkan selama masa uji, Pak Hasan memesan parafin saat posisi masih 300 kg. Jangan langsung menyimpulkan ia salah. Tanyakan alasannya. Kemungkinan jawabannya beragam: pemasok akan libur, ada pesanan besar yang belum dicatat, atau ia memang sedang khawatir. Dua yang pertama adalah informasi yang harus masuk ke aturan, yaitu lead time musiman dan barang dijanjikan. Yang ketiga adalah tanda bahwa ia belum percaya pada cadangan, dan kepercayaan itu dibangun dengan menunjukkan catatan beberapa bulan tanpa kehabisan.

Hal sebaliknya juga perlu diperhatikan. Kalau aturan menyuruh memesan tetapi tidak ada yang memesan, cari sebabnya: tidak ada wewenang, tidak ada uang tunai, nomor pemasok tidak diketahui, atau kartu tidak dibaca. Aturan persediaan adalah proses, dan proses yang macet biasanya macet di serah terima antar orang, bukan di rumus.

### Ukuran untuk menilai aturan

Tentukan sejak awal cara menilai berhasil atau tidak, misalnya tiap bulan:

1. Jumlah kejadian kehabisan dan hampir kehabisan.
2. Jumlah pembelian darurat beserta biaya tambahannya.
3. Nilai persediaan bahan rata-rata.
4. Persentase pesanan yang dibuat sesuai kartu.
5. Lead time nyata terlama bulan itu.

Kalau kehabisan turun tetapi nilai stok melonjak, periksa apakah cadangannya terlalu tebal. Kalau nilai stok turun tetapi pembelian darurat naik, cadangan terlalu tipis atau data lead time salah. Satu bulan belum cukup untuk menyimpulkan, terutama untuk bahan yang hanya dipesan beberapa kali setahun.

## Pertanyaan yang Sering Muncul

**Data saya belum cukup untuk standar deviasi. Bagaimana?** Pakai cara sederhana dengan pemakaian tertinggi dan lead time terlama dari ingatan orang produksi, tandai sebagai perkiraan, dan mulai mencatat. Ganti dengan cara statistik setelah punya beberapa puluh hari data.

**Bagaimana untuk bahan yang jarang dipakai, misalnya sekali sebulan?** Rumus berbasis sebaran normal tidak cocok untuk pemakaian yang jarang dan tiba-tiba. Lebih sederhana menyimpan jumlah cukup untuk satu atau dua kali pakai dan memesan lagi setiap kali dipakai.

**Apakah safety stock boleh dipakai?** Boleh, untuk itulah ia ada. Yang harus dilakukan adalah memastikan pesanan sudah jalan dan mencatat mengapa cadangan tersentuh.

**Perlukah perangkat lunak persediaan?** Untuk belasan bahan, spreadsheet dan kartu sudah cukup kalau diisi disiplin. Perangkat lunak tidak memperbaiki catatan yang tidak diisi. Kalau nanti mempertimbangkannya, cek fitur dan harga terbaru.

**Bagaimana kalau EOQ saya lebih kecil daripada satu kemasan?** Beli satu kemasan. Hitung berapa bulan kemasan itu habis, dan pastikan masih di bawah masa simpannya.

## Studi Kasus: Sumbu yang Selalu Datang Terlambat

> Kasus fiktif, angka ilustrasi terpisah.

Pelita Jaya memakai sumbu rata-rata 12 gulung per hari kerja, standar deviasi 6. Lead time pemasok dijanjikan 5 hari. Catatan sepuluh pesanan terakhir menunjukkan rata-rata 5 hari dengan standar deviasi 2 hari, dan sekali sampai 10 hari. Pak Hasan memesan ketika tumpukan "tinggal satu peti", sekitar 60 gulung. Dalam setahun produksi berhenti empat kali karena sumbu.

Dina menghitung. Kalau lead time pasti, safety stock pada 95% adalah 1,65 x 6 x akar(5), sekitar 23 gulung, sehingga ROP 83 gulung. Dengan ketidakpastian lead time, sigma_total = akar(5 x 36 + 144 x 4) = 27,5 gulung, sehingga SS 46 gulung dan ROP 106 gulung.

Ada tiga usulan. Pertama, ubah titik pesan menjadi 106. Kedua, pesan dengan jadwal tetap tiap Senin. Ketiga, cari pemasok kedua yang harganya 8% lebih mahal tetapi mengirim dalam 3 hari.

Pertanyaan diskusi:

1. Mengapa aturan "satu peti" pasti sering gagal?
2. Berapa tambahan stok rata-rata dari usulan pertama dibanding kebiasaan sekarang, dan informasi apa yang kamu perlukan untuk menilai apakah itu sepadan?
3. Apa yang berubah kalau usulan kedua dijalankan? Hitung level target dengan R = 6 hari kerja dan lead time 5 hari, abaikan variasi lead time.
4. Kapan pemasok kedua lebih masuk akal daripada menambah stok?

**Siapa yang sebaiknya memegang aturan ini?** Satu orang penanggung jawab dan satu pengganti yang pernah mencobanya sendiri. Pemilik tetap berhak mengubah angka, tetapi setiap perubahan ditulis di kartu beserta tanggal dan alasannya. Dengan begitu, pengetahuan tentang kapan harus memesan pelan-pelan pindah dari kepala seseorang ke catatan usaha, dan penerus bisa membaca riwayat keputusannya, bukan hanya angka terakhir.

**Seberapa sering angka dihitung ulang?** Untuk usaha kecil, sekali sebelum musim ramai dan sekali sesudahnya sudah merupakan awal yang baik. Di luar itu, hitung ulang kalau salah satu pemicu di bagian 4.9 terjadi. Menghitung ulang tiap minggu biasanya hanya membuat orang bingung karena titik pesannya selalu berubah.

## Kesalahan Umum

- Mencampur satuan waktu antara d, L, dan H.
- Membandingkan ROP dengan stok di rak, lupa pesanan yang sedang jalan dan bahan yang dijanjikan.
- Memakai lead time janji pemasok, bukan lead time yang terjadi.
- Memakai rumus continuous review padahal stok hanya dicek seminggu sekali.
- Memakai satu ROP sepanjang tahun untuk pemakaian musiman.
- Menganggap service level 95% berarti 5% pesanan tidak terpenuhi.
- Mengikuti EOQ sampai desimal dan mengabaikan kemasan, kas, ruang, dan keamanan.
- Memakai EPQ per produk tanpa memeriksa apakah semua produk muat di kapasitas.
- Menghitung sekali lalu tidak pernah meninjau.

## Rangkuman

- EOQ = akar(2DS/H). Kurva biayanya landai sehingga pembulatan aman.
- MOQ, diskon, kas, ruang, dan pesanan gabungan mengubah jumlah yang sebaiknya dipesan.
- EPQ dipakai saat barang masuk bertahap dari produksi sendiri.
- ROP = pemakaian selama lead time ditambah safety stock, dibandingkan dengan posisi persediaan.
- Safety stock bergantung pada variasi permintaan, variasi lead time, dan service level. Memperbaiki pemasok sering lebih murah daripada menumpuk.
- Cycle service level dan fill rate adalah ukuran berbeda.
- Pilih sistem sesuai nilai bahan dan disiplin pencatatan yang nyata, uji dengan simulasi, lalu tuliskan sebagai kartu.

## Glosarium

| Istilah | Arti |
|---|---|
| Continuous review | Stok dipantau terus, pesan saat mencapai titik tertentu |
| Cycle service level | Peluang tidak kehabisan dalam satu siklus pesan |
| EOQ | Jumlah pesan dengan biaya pesan dan simpan terkecil |
| EPQ | Ukuran batch optimum saat barang masuk bertahap |
| Fill rate | Persentase permintaan yang terpenuhi dari stok |
| Lead time | Waktu dari kebutuhan diketahui sampai barang siap dipakai |
| Loss function | Ukuran rata-rata kekurangan untuk nilai z tertentu |
| MOQ | Jumlah pesanan minimum dari pemasok |
| Periodic review | Stok dicek tiap jarak waktu tetap |
| Posisi persediaan | Stok di tangan ditambah pesanan jalan dikurangi janji |
| Reorder point | Level stok pemicu pesanan |
| Safety stock | Cadangan terhadap ketidakpastian |
| Standar deviasi | Ukuran sebaran data di sekitar rata-rata |

## Soal Latihan

### A. Konsep

1. Mengapa kurva biaya yang landai berguna dalam praktik?
2. Apa beda EOQ dan EPQ, dan mengapa stok maksimum EPQ lebih kecil daripada Q?
3. Mengapa ketidakpastian lead time bisa jauh lebih mahal daripada ketidakpastian pemakaian?
4. Jelaskan perbedaan cycle service level dan fill rate dengan kalimatmu sendiri.
5. Mengapa periodic review butuh cadangan lebih banyak?

### B. Hitungan

**B1.** D = 2.400 kg, S = Rp 120.000, H = Rp 4.000. Hitung EOQ, jumlah pesanan per tahun, dan total biaya pesan dan simpan. Pemasok hanya menjual per 100 kg. Berapa yang kamu pesan?

**B2.** Lilin merah: D = 18.000 batang, 300 hari kerja, laju produksi 300 batang per hari, S = Rp 50.000, H = Rp 800. Hitung EPQ dan stok maksimum.

**B3.** d = 15 kg per hari, sigma_d = 6 kg, lead time tetap 4 hari, service level 98% (z = 2,05). Hitung safety stock dan ROP.

**B4.** d = 12, sigma_d = 6, L = 5 hari, sigma_L = 2 hari, z = 1,65. Hitung safety stock dan ROP.

**B5.** Q = 300, sigma selama lead time = 30, z = 1,65 (L(z) = 0,0206). Hitung kekurangan per siklus dan fill rate.

**B6.** Periodic review: R = 10 hari, L = 5 hari, d = 12, sigma_d = 4, z = 1,65. Posisi persediaan saat dicek 70. Berapa yang dipesan?

**B7.** Stok di rak 150, pesanan dalam perjalanan 200, sudah dijanjikan 180, ROP 189. Apakah harus memesan sekarang?

### C. Kasus

**C1.** Jawab empat pertanyaan studi kasus sumbu.

**C2.** Pemasok parafin menawarkan jadwal kirim tetap dua minggu sekali dengan lead time yang jauh lebih pasti, tetapi harga naik 1%. Susun cara menilainya: data apa yang dibutuhkan, hitungan apa yang dibandingkan, dan risiko apa yang tidak tertangkap angka.

## Tugas Lapangan: Kartu Aturan Pertama

1. Pilih satu bahan utama dan satu bahan kecil yang kritis.
2. Catat pemakaian harian selama minimal empat minggu dan lead time nyata dari pesanan yang ada.
3. Hitung EOQ, safety stock, dan ROP. Tulis asumsi serta tingkat keyakinan.
4. Simulasikan aturan itu dengan data yang kamu kumpulkan, lalu coba skenario kiriman terlambat.
5. Buat kartu aturan untuk bahan utama dan sistem dua wadah untuk bahan kecil.
6. Jalankan sebulan. Catat tiap penyimpangan dan alasannya, lalu revisi.

Kirim kartu, simulasi, dan catatan penyimpangan kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Sunil Chopra dan Peter Meindl, *Supply Chain Management: Strategy, Planning, and Operation*. Bab tentang cycle inventory dan safety inventory.
- Edward A. Silver, David F. Pyke, dan Douglas J. Thomas, *Inventory and Production Management in Supply Chains*. Rujukan lengkap untuk sistem pengisian ulang.
- Wallace J. Hopp dan Mark L. Spearman, *Factory Physics*. Lanjutan tentang variabilitas dan persediaan.

Di bab 5 kamu akan memastikan angka stok yang dipakai aturan-aturan ini bisa dipercaya, lewat klasifikasi ABC, pencatatan, dan hitung siklus.
