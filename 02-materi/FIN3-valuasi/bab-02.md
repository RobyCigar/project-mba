# Bab 2. Free Cash Flow: Menghitung dan Menormalkan

> FIN3 Valuasi Bisnis, bab 2. C03 bab 6 mengajarkan arus kas bebas untuk sebuah proyek, FIN1 bab 5 mengajarkan arus kas bebas dari laporan yang sudah terjadi, dan FIN1 bab 6 mengajarkan penyesuaian laba. Bab ini menggabungkan ketiganya untuk satu tujuan: menyusun angka arus kas bebas tahun depan yang layak dipakai menilai usaha. Proyeksi banyak tahun dan terminal value ada di bab 3, tingkat diskonto di bab 4. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi (Rp juta). Tidak ada bagian yang merupakan saran investasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan mengapa valuasi memakai arus kas bebas, bukan laba.
2. Membedakan arus kas bebas untuk usaha (FCFF) dan untuk pemilik (FCFE).
3. Menghitung FCFF dari laba usaha dan memeriksanya dari arus kas operasi.
4. Memperlakukan pajak, belanja modal, dan modal kerja secara konsisten.
5. Menormalkan arus kas dan menulis alasan setiap penyesuaian.
6. Membaca kepekaan arus kas terhadap asumsi.
7. Menyusun lembar arus kas bebas yang bisa diperiksa orang lain.

## Cara Belajar Bab Ini

Sediakan sembilan sampai sepuluh jam: empat jam membaca sambil menghitung ulang, tiga jam soal, sisanya tugas lapangan. Buat spreadsheet kecil untuk contoh Pelita Jaya sejak awal. Angka-angkanya akan dipakai lagi di bab 3 sampai bab 8, jadi pahami asal setiap angka, bukan hanya hasilnya.

Bila kamu mendelegasikan hitungan ini, bagian yang tidak boleh kamu serahkan sepenuhnya adalah daftar penyesuaian. Itu keputusan pemimpin usaha, karena ia menyatakan apa yang kamu anggap normal.

## 2.1 Mengapa Bukan Laba

Laba adalah hasil pencatatan menurut aturan akrual. Kas adalah uang yang benar-benar bisa dibagikan, dipakai membayar utang, atau diinvestasikan. Pembeli usaha membayar dengan uang dan ingin mendapat uang kembali, sehingga yang dinilai adalah arus kas.

Pelita Jaya X2 memberi contoh yang tajam:

| Ukuran | X2 |
|---|---|
| Laba bersih | 75 |
| Arus kas operasi (AKO) | 15 |
| Belanja aset tetap | 45 |
| AKO dikurangi belanja aset | -30 |

Laba 75, tetapi setelah operasi dan investasi usaha kekurangan 30. Sebabnya sudah kamu lihat di FIN1 bab 5: piutang dan persediaan membengkak. Valuasi yang memakai laba akan memberi nilai pada uang yang belum ada.

### Arus kas bebas

**Arus kas bebas** (free cash flow) adalah kas yang tersisa setelah usaha membayar biaya operasi dan pajak, serta menanam kembali apa yang diperlukan agar tetap berjalan dan tumbuh sesuai rencana. Kata "bebas" berarti bebas dipakai oleh penyedia dana. Uang yang harus ditanam lagi belum bebas.

Perhatikan kata "sesuai rencana". Arus kas bebas yang tinggi karena berhenti berinvestasi bukan tanda usaha yang lebih baik. Jika rencananya tumbuh, investasinya harus ikut masuk.

## 2.2 Untuk Siapa Arus Kas Itu

Ada dua versi yang harus dibedakan sejak awal.

| Versi | Milik siapa | Bunga dan utang | Dipakai untuk |
|---|---|---|---|
| FCFF (free cash flow to firm) | Semua penyedia dana | Tidak dikurangkan | Nilai usaha (EV) |
| FCFE (free cash flow to equity) | Pemilik saja | Bunga, pelunasan, dan utang baru diperhitungkan | Nilai ekuitas |

Aturan pasangannya: FCFF didiskontokan dengan biaya modal gabungan lalu utang dikurangkan sekali; FCFE didiskontokan dengan biaya ekuitas dan utang tidak dikurangkan lagi. Mencampur keduanya menghasilkan hitungan ganda atau hilang. Bab 3 dan 4 memakai pendekatan FCFF. FCFE dibahas di bagian 2.9 sebagai alat untuk melihat apa yang bisa diterima keluarga.

### Mengapa bunga tidak masuk FCFF

Bunga adalah imbalan bagi salah satu penyedia dana, yaitu pemberi pinjaman. FCFF mengukur hasil usaha sebelum dibagi kepada mereka. Biaya utang sudah tercermin di tingkat diskonto. Kalau bunga dikurangkan dari FCFF **dan** dicerminkan di diskonto, pemberi pinjaman dihitung dua kali.

### Contoh akibat mencampur

Pakai angka yang akan kita peroleh di bagian 2.7 dan 2.9: FCFF 30 dan FCFE 19. Gunakan perpetuitas tanpa pertumbuhan pada 22% hanya untuk memperlihatkan mekanismenya.

```
Jalur benar (FCFF) : 30 / 0,22 = 136,4; dikurangi utang 130, ditambah kas 35 = 41,4
Jalur salah        : 19 / 0,22 =  86,4; dikurangi utang 130, ditambah kas 35 = -8,6
```

Jalur kedua menghukum utang dua kali: bunganya sudah dipotong dari arus kas, lalu pokoknya dipotong lagi. Hasilnya negatif padahal hitungan yang konsisten tidak begitu. Jalur FCFE yang benar berhenti di nilai sekarang FCFE, tanpa mengurangkan utang, dan memakai biaya ekuitas yang sesuai, yang untuk usaha berutang biasanya lebih tinggi daripada biaya modal gabungan (bab 4). Karena tingkatnya berbeda, hasil kedua jalur yang benar pun tidak otomatis sama bila asumsi utangnya tidak konsisten.

Cara cepat mengenali kesalahan ini pada hitungan orang lain: cari baris bunga. Kalau bunga sudah dikurangkan sebelum arus kas didiskontokan, baris "kurang utang" seharusnya tidak muncul sesudahnya.

## 2.3 Dua Jalur Menghitung

### Jalur dari laba usaha

```
NOPAT = laba usaha x (1 - tarif pajak efektif)
FCFF  = NOPAT + penyusutan - belanja modal - kenaikan modal kerja neto
```

**NOPAT** (net operating profit after tax) adalah laba operasi setelah pajak, seolah usaha tidak punya utang. **Penyusutan** ditambahkan kembali karena bukan pengeluaran kas. **Belanja modal** adalah uang untuk aset tetap. **Modal kerja neto operasi** adalah uang yang tertahan dalam piutang dan persediaan, dikurangi sumber dana dari operasi seperti utang usaha.

### Jalur dari arus kas operasi

Bila kamu sudah punya laporan arus kas:

```
FCFF = AKO + bunga dibayar x (1 - t) - belanja modal
```

Bunga ditambahkan kembali karena AKO dalam contoh ini sudah dikurangi bunga (penggolongan bunga dalam laporan arus kas bisa berbeda; periksa catatan laporan). Faktor (1 - t) dipakai karena bunga mengurangi pajak.

### Contoh: Pelita Jaya X2

Kita andaikan tarif pajak efektif ilustrasi 10%. Jalur laba usaha:

```
NOPAT                       = 96 x 0,90       = 86,4
Tambah penyusutan                              + 20
Kurang belanja modal                           - 45
Kurang kenaikan modal kerja neto               - 80
FCFF X2                                        = -18,6
```

Jalur arus kas operasi:

```
AKO                                   15,0
Tambah bunga setelah pajak (12 x 0,9) 10,8
Kurang belanja modal                  45,0
FCFF X2                              -19,2
```

Keduanya hampir sama, selisih 0,6. Sebabnya ada di pajak. Jalur pertama memotong pajak 10% x 96 = 9,6. Jalur kedua secara tersirat memotong 9 (pajak yang benar-benar dibayar, sekitar 10,7% dari laba sebelum pajak 84) ditambah penghematan bunga 1,2, jadi 10,2. Selisih kecil seperti ini wajar dan harus bisa dijelaskan. Selisih besar yang tidak bisa dijelaskan berarti ada pos yang terlewat.

### Dari mana AKO 15 datang

Sebelum memercayai jalur kedua, periksa AKO-nya. Metode tidak langsung (FIN1 bab 5) berangkat dari laba bersih:

| Langkah | X2 |
|---|---|
| Laba bersih | 75 |
| Tambah penyusutan | +20 |
| Kurang kenaikan piutang (70 ke 120) | -50 |
| Kurang kenaikan persediaan (110 ke 160) | -50 |
| Tambah kenaikan utang usaha (50 ke 70) | +20 |
| Arus kas operasi | 15 |

```
75 + 20 - 50 - 50 + 20 = 15
```

Perhatikan bahwa tiga baris modal kerja berjumlah -80, sama dengan kenaikan yang baru dihitung. Itu bukan kebetulan, dan menjadi pemeriksaan yang murah: kalau kenaikan modal kerja dari neraca tidak cocok dengan baris modal kerja di arus kas, ada pos yang salah golong atau terlewat.

Kamu juga bisa mencocokkan dengan kas. Kas turun dari 60 ke 35, turun 25. Arus kas operasi 15, investasi -45, pendanaan +5 (utang bank bertambah 40, dikurangi pengambilan pemilik 35). Jumlahnya 15 - 45 + 5 = -25, cocok.

### Menghitung kenaikan modal kerja neto

```
Modal kerja neto = piutang + persediaan - utang usaha
X1 = 70 + 110 - 50  = 130
X2 = 120 + 160 - 70 = 210
Kenaikan            =  80
```

Delapan puluh juta tertanam di piutang dan stok dalam satu tahun, hampir sebesar laba usaha. Kas dan utang bank **tidak** dimasukkan ke modal kerja operasi, karena keduanya bagian dari pendanaan.

## 2.4 Pajak

Di usaha kecil, pajak sering menjadi sumber kekeliruan karena beberapa hal.

- **Skema bisa tidak berbasis laba.** Ada skema yang menghitung pajak dari omzet. Bila begitu, tulis pajak sebagai biaya dari penjualan, dan jangan memakai "laba usaha x tarif". Penghematan pajak dari penyusutan dan bunga juga tidak berlaku.
- **Bentuk usaha berbeda** (perorangan, CV, PT) memberi perlakuan berbeda.
- **Tarif efektif bisa berubah** ketika usaha tumbuh melewati batas tertentu.
- **Penyesuaian normalisasi** bisa mengubah dasar pajak, tetapi tidak otomatis diakui petugas pajak.

Jangan mengambil tarif dari buku ini untuk usaha nyata. Cek aturan terbaru atau tanyakan konsultan pajak. Angka 10% di bab ini murni ilustrasi agar mekanismenya terlihat.

Satu lagi: bila kamu memakai pajak yang lebih rendah karena skema khusus yang masa berlakunya terbatas, arus kas jauh ke depan sebaiknya memakai pajak normal. Cek batas waktunya.

## 2.5 Belanja Modal

### Pemeliharaan dan pertumbuhan

FIN1 bab 5 membedakan **belanja pemeliharaan** (menjaga kemampuan sekarang) dan **belanja pertumbuhan** (menambah kemampuan). Untuk valuasi, pembedaan ini menentukan apakah proyeksi penjualan bisa dicapai.

Laporan jarang memisahkannya. Cara menaksir pemeliharaan:

1. **Daftar alat.** Tulis setiap alat utama, umur, sisa umur, dan harga ganti sekarang (tanya penjual, cek yang terbaru). Ratakan penggantian per tahun.
2. **Riwayat belanja.** Rata-rata beberapa tahun, setelah mengeluarkan belanja yang jelas untuk kapasitas baru.
3. **Penyusutan sebagai patokan awal.** Murah dan cepat, tetapi bisa jauh meleset bila aset tua, harga ganti naik, atau aset habis susut masih dipakai.

### Contoh daftar alat

Ilustrasi terpisah, untuk melihat bentuknya:

| Alat | Harga ganti | Umur manfaat (tahun) | Rata-rata per tahun |
|---|---|---|---|
| Tungku pelelehan | 40 | 8 | 5,0 |
| Cetakan | 36 | 4 | 9,0 |
| Kendaraan antar | 60 | 10 | 6,0 |
| Alat timbang dan lain-lain | 10 | 5 | 2,0 |
| **Jumlah** | **146** | | **22,0** |

Jumlah 22 per tahun sedikit di atas penyusutan 20. Kebetulan ini dekat dengan asumsi yang akan kita pakai untuk X3. Pemakaian rata-rata tidak berarti uang itu keluar setiap tahun dalam jumlah sama. Ada tahun besar, ada tahun kecil. Valuasi memakai rata-rata normal, sedangkan proyeksi kas pendek harus memakai jadwal nyata (FIN2 bab 2).

### Pertumbuhan butuh alat

Bila penjualan diproyeksikan naik 8% per tahun, tanyakan: apakah cetakan dan orang yang ada cukup? Kalau cukup karena investasi X2 (cetakan baru), tulis alasan itu, dan tulis sampai tahun berapa. Kalau tidak cukup, masukkan belanja pertumbuhan. Proyeksi yang tumbuh selamanya dengan belanja modal setara penyusutan patut dicurigai.

## 2.6 Modal Kerja Neto

### Memakai rasio terhadap penjualan

Cara yang umum dan mudah diperiksa:

```
Modal kerja neto = rasio x penjualan
Kenaikan         = rasio x kenaikan penjualan
```

Rasio Pelita Jaya:

| | X1 | X2 |
|---|---|---|
| Penjualan | 720 | 840 |
| Modal kerja neto | 130 | 210 |
| Rasio terhadap penjualan | 18,1% | 25,0% |

Rasio naik tajam karena tempo pelanggan melonggar dan stok menumpuk (FIN1 bab 4). Untuk tahun depan kamu harus memilih:

- **25%** (keadaan sekarang dianggap menetap). Konservatif dibanding pilihan berikutnya, tetapi bukan yang terburuk, karena rasio masih bisa naik.
- **18,1%** (kembali seperti X1). Lebih optimis, dan hanya boleh dipakai bila ada rencana penagihan dan pengurangan stok yang benar-benar berjalan.

Kita memilih 25% untuk angka normal, karena normalisasi menggambarkan usaha yang ada, bukan usaha yang diimpikan (FIN1 bab 6). Perbaikan penagihan dicatat terpisah sebagai skenario.

### Saldo dan perubahan

Yang masuk arus kas adalah **perubahan** saldo, bukan saldonya. Bila penjualan X3 naik 8% dari 840 menjadi 907,2:

```
Kenaikan penjualan     = 67,2
Kenaikan modal kerja   = 25% x 67,2 = 16,8
```

Bila penjualan turun, modal kerja bisa turun dan menambah kas, asalkan stok benar-benar terjual dan piutang tertagih. Jangan mengandalkan pelepasan kas yang tidak punya dasar.

### Pelepasan sekali bukan arus kas tahunan

Andaikan Pelita Jaya berhasil kembali ke rasio 18,1% pada X3:

```
Modal kerja neto baru   = 18,1% x 907,2 = 164,2
Dari 210 berarti lepas  = 45,8
```

Itu kas sekali. Kalau arus kas X3 yang memuatnya dipakai sebagai dasar perpetuitas, nilai akan membengkak karena pelepasan 45,8 seolah terjadi setiap tahun, selamanya.

### Saldo akhir tahun bisa menipu

Rasio di atas memakai saldo satu hari, yaitu tanggal neraca. Usaha lilin bisa punya musim: stok menumpuk sebelum hari raya atau musim pesanan, piutang membengkak sesudahnya. Bila tanggal neraca jatuh di puncak, modal kerja tampak lebih besar daripada rata-ratanya; bila jatuh di lembah, tampak lebih kecil.

Obatnya murah: catat saldo piutang, persediaan, dan utang usaha setiap akhir bulan, lalu pakai rata-ratanya. Ilustrasi terpisah: modal kerja akhir empat triwulan 180, 250, 170, dan 210 memberi rata-rata 202,5. Memakai 250 atau 170 sebagai "normal" akan menggeser nilai tanpa ada yang berubah dalam usaha. Selisih antara rata-rata dan puncak juga menunjukkan kebutuhan pendanaan musiman yang perlu disiapkan pembeli (FIN2).

Perhatikan juga tanggal valuasi. Penjual yang memilih tanggal saat modal kerja rendah menerima lebih banyak kas, sedangkan usaha yang diterima pembeli kekurangan stok. Karena itu dalam transaksi sering disepakati tingkat modal kerja normal yang harus ditinggalkan, dan selisihnya disesuaikan pada harga (bab 8).

## 2.7 Menormalkan Arus Kas

**Normalisasi** menyusun arus kas sebagaimana akan terjadi di tangan pemilik yang membayar semua hal dengan harga wajar, dalam tahun yang biasa. FIN1 bab 6 sudah mengajarkan jenis penyesuaian. Di valuasi ada tiga tambahan.

1. **Menghadap ke depan.** Yang dinormalkan adalah perkiraan tahun depan, bukan hanya tahun lalu.
2. **Seluruh arus kas, bukan hanya laba.** Belanja modal dan modal kerja juga harus normal.
3. **Sesuai tujuan.** Penyesuaian bergantung siapa yang dibayangkan mengelola usaha (bab 1). Pembeli yang hadir sendiri dan pembeli yang harus menggaji manajer menghasilkan angka berbeda.

### Jembatan Pelita Jaya X3

Kita susun dengan asumsi yang ditulis satu per satu. Anggap tujuan: menaksir nilai berdiri sendiri, bila pembeli menempatkan seorang pengelola.

Langkah pertama: perkiraan laba usaha X3 menurut pola pencatatan lama. Dengan pertumbuhan 8% dari 96:

```
96 x 1,08 = 103,7, dibulatkan 104
```

Angka 104 mengandaikan tidak ada pos sekali jalan seperti perbaikan atap dan penjualan mesin pada X3.

Langkah kedua: penyesuaian.

| Langkah | X3 | Alasan |
|---|---|---|
| Laba usaha perkiraan menurut catatan | 104 | Tumbuh 8% dari X2 |
| Tambah: pengeluaran pribadi keluarga | +12 | Tidak akan ditanggung pembeli |
| Kurang: upah pengelola | -36 | Pengganti Pak Hasan |
| Kurang: staf administrasi paruh waktu | -8 | Pekerjaan pembukuan Dina yang tidak diambil pengelola |
| Kurang: sewa bangunan | -18 | Bangunan milik keluarga tidak ikut dijual |
| Laba usaha dinormalkan | 54 | |

```
104 + 12 - 36 - 8 - 18 = 54
```

Langkah ketiga: dari laba usaha ke FCFF.

```
NOPAT            = 54 x 0,90           = 48,6
Penyusutan                              + 20
Belanja modal                           - 22
Kenaikan modal kerja neto               - 16,8
FCFF X3 dinormalkan                     = 29,8
```

Dibulatkan menjadi **30**. Angka ini menjadi titik awal bab 3 sampai bab 8.

Beberapa catatan jujur:

- Penyusutan 20 dibiarkan tetap walaupun aset X2 bertambah. Pada usaha nyata, hitung dari daftar aset.
- Belanja modal 22 hanya sedikit di atas penyusutan. Ini wajar **hanya** karena ada andaian bahwa belanja besar X2 (45) sudah menyediakan kapasitas untuk beberapa tahun. Kalau ternyata tidak, angka ini terlalu rendah. Bab 3 harus memeriksanya.
- Pajak 10% ilustrasi.
- Bab 3 meneruskan susunan yang sama sampai X7 dan menguji apa akibatnya bila belanja modal ternyata lebih besar. Periksa komponennya, bukan hanya hasil akhirnya.

### Inflasi dalam angka

Pertumbuhan 8% di contoh ini adalah pertumbuhan **nominal**, gabungan kenaikan harga dan kenaikan jumlah barang. Keduanya berbeda akibatnya. Kenaikan harga tidak butuh cetakan tambahan, tetapi tetap butuh modal kerja lebih besar karena stok dan tagihan dinilai lebih mahal, dan alat pengganti juga lebih mahal. Kenaikan jumlah butuh kapasitas, orang, dan waktu.

Tulis pecahannya walaupun kasar, misalnya sebagian dari harga dan sisanya dari volume (ilustrasi; cek inflasi terbaru). Lalu periksa apakah harga memang bisa dinaikkan tanpa kehilangan pelanggan. Bila biaya parafin naik lebih cepat daripada harga jual, marjin menyusut dan pertumbuhan penjualan nominal justru bisa disertai arus kas yang turun.

### Mengapa beda dengan 34 di FIN1

FIN1 bab 6 menghasilkan laba usaha X2 dinormalkan 34. Di sini X3 menjadi 54. Jangan dibiarkan tanpa penjelasan:

| Penyebab | Pengaruh |
|---|---|
| Titik awal FIN1 (X2) | 34 |
| Pertumbuhan perkiraan X3 (104 - 96) | +8 |
| Pos sekali jalan X2 tidak diulang (atap +10, untung mesin -6) | -4 |
| Upah Dina 24 diganti staf paruh waktu 8 | +16 |
| Hasil X3 | 54 |

Bagian terbesar adalah asumsi soal Dina. FIN1 menghitung seluruh upah wajar Dina 24. Di sini diandaikan pengelola pengganti mengambil sebagian besar pekerjaan Dina, sehingga yang dibutuhkan hanya staf paruh waktu. Ini **keputusan penilaian, bukan fakta**. Ia harus diuji: apa sebenarnya yang dikerjakan Dina selama seminggu, dan siapa yang akan mengerjakannya? Kalau Dina memegang hal yang tidak bisa diambil pengelola, pakai 24.

Inilah mengapa kedua angka tidak saling membantah. 34 adalah uji ketat atas tahun lalu, sedangkan 54 adalah perkiraan tahun depan dengan susunan orang tertentu.

### Uji pertanyaan untuk setiap penyesuaian

Sebelum sebuah penyesuaian diterima, jawab:

1. Buktinya apa? Nota, mutasi bank, penawaran sewa, upah di daerah.
2. Apakah akan terulang? Kalau ya, ia bukan pos sekali jalan.
3. Apakah sudah dihitung di tempat lain? Jangan memotong upah dua kali.
4. Apakah simetris? Bila biaya pribadi ditambahkan, pendapatan yang tidak tercatat harus bisa dibuktikan, dan biaya yang belum dicatat harus ikut dikurangkan.
5. Apakah pembaca yang curiga akan menerimanya?

## 2.8 Kepekaan Arus Kas

Sebelum melangkah ke nilai, lihat seberapa goyah angka 30. Ubah satu asumsi, yang lain tetap. Angka dihitung dari 29,8.

| Perubahan asumsi | FCFF X3 | Selisih |
|---|---|---|
| Kasus dasar | 29,8 | |
| Upah Dina penuh 24, bukan 8 | 15,4 | -14,4 |
| Belanja modal 32, bukan 22 | 19,8 | -10,0 |
| Modal kerja 30% dari penjualan | 26,4 | -3,4 |
| Pertumbuhan 4%, bukan 8% | 34,5 | +4,7 |
| Pengelola digaji 48, bukan 36 | 19,0 | -10,8 |

Hitungannya:

```
Upah Dina 24        : NOPAT turun 16 x 0,9 = 14,4
Belanja modal 32    : turun 10
Modal kerja 30%     : kenaikan = 30% x 67,2 = 20,2, turun 3,4
Pengelola 48        : NOPAT turun 12 x 0,9 = 10,8
```

Untuk pertumbuhan 4%, ubah penjualan dan laba sekaligus: penjualan 873,6, laba usaha catatan 99,8, laba dinormalkan 99,8 + 12 - 36 - 8 - 18 = 49,8, NOPAT 44,8, modal kerja naik 8,4, sehingga FCFF = 44,8 + 20 - 22 - 8,4 = 34,5 (memakai angka tanpa pembulatan). Arus kas tahun pertama malah **naik**, karena pertumbuhan yang lebih lambat menahan lebih sedikit modal kerja. Pertumbuhan punya biaya, dan penurunan arus kas jangka panjangnya baru terlihat saat diproyeksikan banyak tahun.

### Apa artinya bagi usaha

Dua asumsi yang paling menggerakkan hasil, upah pengganti dan belanja alat, adalah hal yang bisa diteliti sebelum transaksi. Wawancarai pekerja, catat tugas, dan buat daftar alat. Itu lebih murah daripada berdebat di meja negosiasi.

## 2.9 Arus Kas untuk Pemilik

FCFE menjawab: setelah pemberi pinjaman dilayani, berapa yang tersisa bagi pemilik?

```
FCFE = FCFF - bunga x (1 - t) + utang baru - pelunasan pokok
```

Pelita Jaya X3, dengan bunga 12 tetap dan tanpa utang baru atau pelunasan:

```
FCFE = 29,8 - 12 x 0,9 = 29,8 - 10,8 = 19,0
```

Bila bank meminta pokok dilunasi 10 per tahun:

```
FCFE = 19,0 - 10 = 9,0
```

Bandingkan dengan pengambilan keluarga 35 di X2. Dalam susunan normal, keluarga tidak bisa mengambil 35 sebagai **bagi hasil** di atas upah. Kalau Pak Hasan menjadi pengelola dengan upah 36 (seperti sudah dipotong dalam normalisasi), pengambilan sekitar itu adalah upah. Di atasnya, yang tersedia untuk pemilik hanya sekitar 9 sampai 19 per tahun, sebelum cadangan.

Utang baru menaikkan FCFE di tahun itu, tetapi bukan hasil usaha. Kalau FCFE terlihat bagus karena pinjaman, periksa apakah pinjaman itu bisa diulang.

## 2.10 Memakai Sejarah

Satu tahun bisa menyesatkan. Pelita Jaya X2 memberi FCFF -18,6 (atas angka yang belum dinormalkan), sedangkan normal X3 memberi 29,8. Selisih 48 harus bisa diuraikan:

| Komponen | X2 | X3 normal | Pengaruh |
|---|---|---|---|
| NOPAT | 86,4 | 48,6 | -37,8 |
| Penyusutan | 20 | 20 | 0 |
| Belanja modal | -45 | -22 | +23 |
| Kenaikan modal kerja | -80 | -16,8 | +63,2 |
| FCFF | -18,6 | 29,8 | +48,4 |

Perubahan terbesar ada di modal kerja. Pertanyaan yang wajar dari pembeli: apakah kenaikan 80 di X2 benar-benar sekali jalan, atau pola baru? Kalau rasio modal kerja terus naik, misalnya menjadi 30% di X3, kenaikannya:

```
30% x 907,2 - 210 = 272,2 - 210 = 62,2
FCFF = 48,6 + 20 - 22 - 62,2 = -15,6
```

Angka normal 30 runtuh. Maka normalisasi 16,8 hanya sah bila rasio 25% sungguh bisa dipertahankan. Tulis itu sebagai syarat.

Bila tersedia tiga sampai lima tahun, hitung rata-rata FCFF dan rasio-rasionya, tandai tahun yang luar biasa, dan jelaskan alasannya. Rata-rata bukan obat bila usahanya sudah berubah bentuk. Bila tahun-tahun lama menggambarkan usaha yang lebih kecil, bobot yang lebih besar pada tahun terakhir lebih masuk akal.

## 2.11 Pos di Luar Arus Kas Operasi

Sebagian hal bernilai atau membebani usaha tetapi tidak boleh ikut di FCFF. Mereka ditambahkan atau dikurangkan **satu kali** pada jembatan dari nilai usaha ke nilai ekuitas (bab 1).

| Pos | Perlakuan | Mengapa |
|---|---|---|
| Kas di atas kebutuhan operasi | Ditambahkan ke ekuitas | Tidak diperlukan untuk menghasilkan arus kas |
| Utang bank dan pinjaman keluarga berbunga | Dikurangkan | Hak pemberi pinjaman |
| Kendaraan pribadi atas nama usaha | Dipisahkan; hasil jualnya ditambahkan bila dijual | Bukan bagian operasi |
| Tanah menganggur | Ditaksir sendiri | Pendapatannya tidak ada di arus kas |
| Sengketa atau tagihan yang tertunda | Dikurangkan sebesar taksiran atau dibahas terpisah | Kas keluar tidak berulang |
| Pinjaman kepada kerabat | Ditaksir peluang kembalinya | Sering tidak pernah kembali |

Aturannya sederhana: bila pendapatan atau biaya dari suatu aset sudah ada dalam FCFF, asetnya jangan ditambahkan lagi. Kalau Pelita Jaya menyewakan sebagian bengkel dan sewanya masuk laba usaha, nilai ruang itu sudah terhitung. Kalau ruangnya kosong dan tidak menghasilkan apa-apa, ia tidak ada di FCFF dan boleh ditaksir terpisah (bab 6).

### Kas minimum

Tidak semua kas berlebih. Usaha butuh bantalan untuk gaji dan bahan. Kalau Pelita Jaya memerlukan kas minimum 20 (ilustrasi), maka dari kas 35 hanya 15 yang benar-benar bebas, dan jembatan ekuitas turun 20 dibanding menganggap seluruh kas bebas. Contoh di bab 1 memakai seluruh 35 agar sederhana, dan angka bersama di bab-bab berikutnya mengikuti itu. Dalam transaksi nyata, tingkat kas dan modal kerja yang ditinggalkan ikut dirundingkan.

### Kewajiban yang tidak tercatat

Tunggakan pajak, upah lembur yang belum dibayar, jaminan produk, dan janji lisan kepada karyawan bisa berubah menjadi kas keluar. Daftarkan, taksir, dan perlakukan sekali. Cek aturan ketenagakerjaan dan pajak yang terbaru dengan ahlinya. Menyembunyikannya dari pembeli merugikan dan bisa berakibat hukum.

## 2.12 Latihan Berpandu: Percetakan Kemasan Rukun

Sebelum beralih ke software, kerjakan satu kasus utuh dari awal. Usaha ini fiktif, pemiliknya Bu Ratna (ilustrasi terpisah).

| Pos | Tahun 1 | Tahun 2 |
|---|---|---|
| Penjualan | 400 | 460 |
| Laba usaha tercatat | 60 | 66 |
| Penyusutan | 10 | 11 |
| Piutang | 40 | 55 |
| Persediaan | 30 | 36 |
| Utang usaha | 25 | 28 |

Catatan tahun 2: belanja aset 25, di antaranya 15 untuk mesin potong baru; laba usaha memuat klaim asuransi 8 yang tidak akan berulang; Bu Ratna mengelola penuh tanpa gaji, sedangkan upah pengelola sewajarnya 30. Pajak 10%.

### Langkah 1: modal kerja

```
Tahun 1 = 40 + 30 - 25 = 45    (11,25% dari penjualan)
Tahun 2 = 55 + 36 - 28 = 63    (13,70% dari penjualan)
Kenaikan                = 18
```

### Langkah 2: FCFF tahun 2 sebagaimana tercatat

```
NOPAT              = 66 x 0,9 = 59,4
Penyusutan                     + 11
Belanja modal                  - 25
Kenaikan modal kerja           - 18
FCFF tercatat                  = 27,4
```

### Langkah 3: laba usaha normal

```
66 - 8 (klaim) - 30 (upah pengelola) = 28
Marjin = 28 / 460 = 6,1%
```

Laba usaha normal kurang dari separuh yang tercatat.

### Langkah 4: tahun depan

Andaikan penjualan tumbuh 5% menjadi 483, marjin normal tetap, belanja modal normal 12 (mesin baru sudah dibeli), penyusutan 11.

```
Laba usaha   = 483 x 28/460           = 29,4
NOPAT        = 29,4 x 0,9             = 26,46
Modal kerja  = 13,70% x 23            = 3,15
FCFF         = 26,46 + 11 - 12 - 3,15 = 22,31
```

### Membaca hasilnya

FCFF tercatat 27,4 dan normal 22,3 tampak berdekatan, tetapi alasannya berbeda sama sekali. Angka tercatat ditekan oleh mesin baru dan modal kerja, lalu diangkat oleh upah yang tidak dibayar dan klaim asuransi. Dua kesalahan yang saling menutupi tidak membuat angkanya benar.

Tiga hal yang harus ditanyakan: apakah mesin lama akan butuh penggantian sehingga belanja 12 terlalu kecil; apakah kenaikan piutang berasal dari satu pelanggan; dan apakah 30 benar-benar harga pengelola di daerah itu. Mengubah upah menjadi 40 memangkas FCFF sekitar 9, atau dua perlima.

## 2.13 Studio Kanvas: Ketika Aset Ada di Kepala dan Kode

Usaha software dan media punya pola arus kas yang berbeda. Berikut ilustrasi terpisah setahun.

| Pos menurut catatan | Jumlah |
|---|---|
| Laba usaha | 200 |
| di dalamnya: laba dari satu proyek besar yang tidak berulang | 50 |
| Upah wajar tiga pendiri yang belum dibebankan | 120 |
| Penyusutan | 6 |
| Belanja perangkat | 10 |
| Pengembangan produk yang dicatat sebagai aset, bukan beban | 30 |
| Kenaikan piutang | 15 |
| Kenaikan uang muka klien | 25 |

Pandangan yang tergesa:

```
NOPAT (10%)                    = 180
Penyusutan                       +6
Belanja perangkat               -10
Kenaikan piutang                -15
Kenaikan uang muka               +25
FCFF "apa adanya"              = 186
```

Pandangan itu mengabaikan pengembangan yang dibayar 30, memasukkan proyek sekali jalan, tidak membayar pendiri, dan menganggap uang muka akan terus naik. Sekarang dinormalkan:

```
Laba usaha dinormalkan = 200 - 50 - 120          = 30
NOPAT                  = 30 x 0,9                = 27
Penyusutan                                        +6
Belanja perangkat                                 -10
Pengembangan produk                               -30
Modal kerja: piutang naik 15, uang muka normal 5  -10
FCFF dinormalkan                                  = -17
```

Dari 186 menjadi -17. Pendiri perlu tahu ini sebelum membayangkan angka besar. Itu tidak berarti studio tidak bernilai: mungkin pengembangan produk akan menghasilkan pendapatan berulang. Tetapi nilai itu harus diargumenkan lewat proyeksi (bab 3) dan skenario (bab 8), bukan disembunyikan di dalam angka tahun ini.

### Hal khusus yang diperiksa

- **Uang muka klien** adalah kewajiban untuk bekerja. Ia menambah kas sekarang, tetapi biaya pengerjaannya masih akan datang. Jangan menganggapnya hasil.
- **Biaya pengembangan** yang dikapitalisasi tetap merupakan uang keluar. Perlakukan sebagai belanja modal, atau bebankan seluruhnya. Pilih satu, jangan hilangkan.
- **Biaya komputasi dan layanan AI** yang naik seiring pemakaian adalah biaya operasi. Harganya berubah cepat; cek yang terbaru, dan jangan mengandaikan turun.
- **Pendapatan dari satu platform** bisa hilang karena aturan platform berubah. Itu risiko arus kas, yang masuk di proyeksi atau tingkat diskonto, sekali saja.
- **Pendapatan proyek** dan **pendapatan berulang** dipisahkan. Keduanya tidak sama kualitasnya.

## 2.14 Menyusun Lembar Arus Kas Bebas

Lembar yang baik bisa dibaca orang yang tidak membuatnya.

| Bagian | Isi |
|---|---|
| Sumber | Laporan yang dipakai, tanggal, siapa yang memeriksa |
| Penyesuaian | Satu baris per penyesuaian, angka, alasan, bukti, keyakinan |
| Asumsi | Pertumbuhan, rasio modal kerja, belanja modal, pajak |
| Hitungan | Hanya rumus, tanpa angka yang diketik |
| Pemeriksaan | Jalur laba usaha dan jalur arus kas harus cocok untuk tahun lalu |
| Kepekaan | Lima asumsi terbesar dan akibatnya |

Contoh baris penyesuaian:

| Penyesuaian | Angka | Alasan | Bukti | Keyakinan |
|---|---|---|---|---|
| Sewa bangunan | -18 | Bangunan tidak ikut dijual | Belum ada penawaran sewa | Rendah |

Kolom keyakinan memaksa kamu mengakui mana yang masih tebakan. Penyesuaian dengan keyakinan rendah dan dampak besar adalah prioritas pemeriksaan.

### Aturan konsistensi

- Pajak di NOPAT dan di bunga setelah pajak memakai tarif yang sama.
- Pertumbuhan penjualan, modal kerja, dan belanja modal harus satu cerita.
- Satuan dan tahun jelas; arus kas tahunan diandaikan diterima di akhir tahun kecuali disebut lain.
- Angka nominal (memuat inflasi) dipasangkan dengan diskonto nominal.

Data keuangan yang dipakai bersifat rahasia. Kalau kamu memakai layanan daring atau alat AI untuk membantu menghitung, samarkan nama orang dan pelanggan, dan periksa syarat privasinya.

### Mendelegasikan tanpa kehilangan kendali

Kalau orang lain yang menyusun lembar ini, tetapkan urutan penyerahannya. Pertama, daftar sumber data dan apa yang tidak tersedia. Kedua, daftar penyesuaian tanpa angka akhir, sehingga kamu bisa menyetujui atau menolaknya sebelum tahu dampaknya. Ketiga, baru hitungan dan kepekaan. Urutan ini mengurangi godaan memilih penyesuaian berdasarkan hasil.

Minta penyusun menjawab tiga hal dalam satu halaman: angka mana yang paling ia ragukan, data apa yang paling ingin ia miliki, dan apa yang akan mengubah kesimpulannya. Kalau ia tidak bisa menjawab, ia mungkin hanya mengisi rumus. Sebagai pemimpin, kamu tidak harus menguasai setiap sel, tetapi harus bisa menjelaskan jembatan dari laba tercatat ke FCFF dengan kalimatmu sendiri kepada keluarga atau pembeli.

### Pemeriksaan akhir sebelum angka dipakai

Sebelum angka arus kas masuk ke model nilai, baca dengan lantang lima kalimat ini dan pastikan semuanya benar.

1. Angka ini untuk tahun tertentu, dengan susunan pengelola yang disebutkan.
2. Semua orang dan tempat yang dipakai usaha sudah dibayar dengan harga wajar di dalamnya.
3. Alat yang rusak dan stok yang dibutuhkan untuk pertumbuhan sudah dibiayai.
4. Tidak ada kas sekali jalan yang menyamar sebagai kas tahunan.
5. Ada daftar hal yang masih tebakan beserta cara memeriksanya.

Bila salah satu kalimat tidak bisa diucapkan, angkanya masih rancangan. Tandai demikian di lembar, supaya tidak ada yang mengutipnya sebagai hasil.

## 2.15 Studi Kasus

### Kasus 1: Penjual yang memperbagus arus kas

Menjelang pembicaraan dengan pembeli, seorang pemilik menunda penggantian tungku, menunggak pembayaran ke pemasok selama dua bulan, dan menagih keras pelanggan dengan diskon besar. Arus kas tahun itu tampak sangat tinggi.

Pembeli yang teliti akan membandingkan hari utang dengan tahun-tahun sebelumnya, melihat umur alat, dan menanyakan diskon. Ketiganya terbongkar, dan yang rusak bukan hanya angkanya tetapi kepercayaan. Normalisasi yang benar mengembalikan hari utang ke pola biasa, memasukkan penggantian tungku, dan memperlakukan penagihan luar biasa sebagai kas sekali jalan. Menampilkan arus kas yang dipoles sebagai arus kas normal adalah penyesatan yang bisa berakibat hukum.

### Kasus 2: Dina dan "staf paruh waktu"

Dina membaca jembatan X3 dan protes: staf paruh waktu seharga 8 tidak bisa menggantikan pekerjaannya. Ia mencatat selama dua minggu (ilustrasi): pembukuan dan nota, pemesanan bahan, menjawab toko, mengantar ketika sopir libur, dan memeriksa kemasan.

Hasil catatan menunjukkan separuh waktunya pada pekerjaan yang butuh pertimbangan, bukan administrasi. Keluarga bisa memilih: menaikkan biaya pengganti menjadi 24 (FCFF turun ke sekitar 15), atau menyerahkan sebagian tugas ke pengelola dan sisanya ke staf 14 (FCFF sekitar 29,8 - 6 x 0,9 = 24,4). Pelajarannya: catatan kerja dua minggu lebih kuat daripada tebakan, dan hasilnya menggeser valuasi secara nyata.

### Kasus 3: Proyek besar Studio Kanvas

Sinta ingin memasukkan proyek besar tahun ini ke arus kas normal karena klien "mungkin memesan lagi". Raka ingin membuang seluruhnya.

Jalan yang lebih jujur: lihat riwayat. Bila dalam tiga tahun ada dua proyek sebesar itu, masukkan rata-rata per tahun sebagai bagian arus kas normal, dengan biaya pengerjaannya, dan sebutkan konsentrasi klien. Bila hanya sekali, keluarkan dari normal dan taruh sebagai skenario. Yang tidak boleh adalah memilih perlakuan berdasarkan hasil yang diinginkan.

## 2.16 Kesalahan Umum

1. Memakai laba bersih sebagai arus kas.
2. Mengurangi bunga dari FCFF lalu mendiskontokan dengan biaya modal gabungan.
3. Mengabaikan kenaikan modal kerja padahal penjualan diproyeksikan tumbuh.
4. Memasukkan pelepasan modal kerja sekali jalan ke arus kas tahunan.
5. Menyamakan belanja modal dengan penyusutan tanpa memeriksa alat.
6. Memakai tarif pajak dari buku, atau memakai tarif laba untuk pajak berbasis omzet.
7. Lupa upah pemilik, atau memotongnya dua kali.
8. Hanya menerima penyesuaian yang menaikkan angka.
9. Menganggap uang muka klien sebagai penghasilan.
10. Menulis angka normal tanpa daftar penyesuaian dan syarat yang mendasarinya.

## Rangkuman

- Valuasi memakai arus kas bebas karena pembeli dibayar dengan kas, bukan laba.
- FCFF milik semua penyedia dana dan tidak dikurangi bunga; FCFE milik pemilik.
- FCFF = NOPAT + penyusutan - belanja modal - kenaikan modal kerja neto.
- Cocokkan jalur laba usaha dengan jalur arus kas operasi, dan jelaskan selisihnya.
- Pelita Jaya: FCFF X2 sekitar -19, sedangkan FCFF X3 yang dinormalkan sekitar 30. Selisihnya bisa diurai dan bersyarat.
- Setiap penyesuaian punya bukti, alasan, dan tingkat keyakinan.
- Upah pengganti dan belanja alat bisa mengubah hasil hampir separuh.

## Glosarium

- **AKO**: arus kas operasi.
- **Arus kas bebas**: kas tersisa setelah biaya, pajak, dan investasi yang diperlukan.
- **Belanja modal**: pengeluaran untuk aset tetap dan aset jangka panjang.
- **Belanja pemeliharaan**: belanja untuk menjaga kemampuan yang ada.
- **Belanja pertumbuhan**: belanja untuk menambah kemampuan.
- **Dikapitalisasi**: dicatat sebagai aset, bukan beban pada saat dikeluarkan.
- **FCFE**: arus kas bebas bagi pemilik.
- **FCFF**: arus kas bebas bagi seluruh penyedia dana.
- **Modal kerja neto operasi**: piutang dan persediaan dikurangi kewajiban operasi.
- **NOPAT**: laba operasi setelah pajak.
- **Normalisasi**: penyesuaian agar angka mencerminkan tahun biasa dengan harga wajar.
- **Uang muka klien**: pembayaran di depan untuk pekerjaan yang belum selesai.

## Soal Latihan

Angka soal adalah ilustrasi terpisah, dalam Rp juta, kecuali disebut lain.

### A. Konsep

1. Mengapa usaha yang labanya naik bisa punya arus kas bebas negatif?
2. Apa perbedaan FCFF dan FCFE, dan mengapa tidak boleh dicampur?
3. Kapan menyamakan belanja pemeliharaan dengan penyusutan menyesatkan?
4. Mengapa pelepasan modal kerja tidak boleh masuk dasar perpetuitas?
5. Sebutkan tiga pertanyaan untuk menguji sebuah penyesuaian.

### B. Hitungan dan Penerapan

6. Laba usaha 80, pajak efektif 10%, penyusutan 15, belanja modal 20, kenaikan modal kerja neto 12. Hitung FCFF.
7. Tahun lalu: piutang 40, persediaan 70, utang usaha 30, uang muka pelanggan 5. Tahun ini: 55, 90, 36, 15. Hitung modal kerja neto kedua tahun dan pengaruhnya pada kas.
8. Laba usaha tercatat 150. Pengeluaran pribadi 10 ada di dalamnya, untung sekali jalan 20 ikut masuk, upah pemilik wajar 60 belum dicatat, sewa wajar 12 belum dicatat. Pajak 10%, penyusutan 8, belanja modal 14, kenaikan modal kerja 10. Hitung laba usaha dinormalkan dan FCFF.
9. Pakai hasil soal 8. Bunga 9, pelunasan pokok 15, tanpa utang baru. Hitung FCFE.
10. Penjualan naik dari 500 ke 550, modal kerja 20% dari penjualan, laba usaha 70, pajak 10%, penyusutan 15, belanja modal 18. Hitung FCFF. Lalu hitung ulang bila modal kerja tahun lalu tetap 100 tetapi rasio tahun depan naik menjadi 22%. Jelaskan selisihnya.

### C. Kasus

11. Sebuah bengkel menyodorkan arus kas yang dinormalkan dengan enam penyesuaian, semuanya menaikkan angka: menghapus "pengeluaran pribadi" 40, menghapus biaya perbaikan tiap tahun 15 sebagai "sekali jalan", tidak memasukkan upah pemilik, dan menghapus tiga pos lain. Apa yang kamu periksa dan minta?
12. Studio kecil menerima uang muka besar di akhir tahun sehingga arus kas tampak dua kali lipat. Pemiliknya ingin memakai angka itu untuk menawarkan sebagian saham. Jelaskan masalahnya, cara menormalkannya, dan apa yang harus disampaikan kepada calon investor.

## Tugas Lapangan: Lembar Arus Kas Bebas Usahamu

Kerjakan untuk satu usaha nyata dengan izin pemiliknya, atau usaha contoh bila data belum ada.

1. Kumpulkan laporan atau catatan dua tahun. Bila hanya ada mutasi bank dan nota, susun rekap sederhana dan tulis keterbatasannya.
2. Hitung modal kerja neto kedua tahun dan rasionya terhadap penjualan.
3. Hitung FCFF tahun terakhir lewat jalur laba usaha, lalu periksa dengan perubahan kas dan arus pendanaan.
4. Tulis daftar penyesuaian dengan alasan, bukti, dan keyakinan.
5. Buat catatan kerja dua minggu untuk orang yang paling sulit digantikan, tanpa mencatat hal pribadi.
6. Susun FCFF tahun depan yang dinormalkan, dan tabel kepekaan tiga asumsi terbesar.

Hasil yang diharapkan: dua halaman. Simpan di tempat yang hanya bisa diakses orang yang berhak.

## Bacaan Lanjutan

- Tim Koller, Marc Goedhart, David Wessels (McKinsey & Company), *Valuation: Measuring and Managing the Value of Companies*. Bab-bab tentang menata ulang laporan dan arus kas bebas.
- Aswath Damodaran, *Investment Valuation*. Pembahasan mendalam tentang arus kas, reinvestasi, dan normalisasi.
- Howard Schilit, *Financial Shenanigans*. Cara angka kas dan laba bisa dipoles, untuk mengenali dan menghindarinya.
- Thornton O'glove, *Quality of Earnings*. Buku lama tentang membedakan laba yang bertahan dan yang tidak.
