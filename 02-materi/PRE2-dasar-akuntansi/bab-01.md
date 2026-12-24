# Bab 1. Persamaan Akuntansi

> PRE2 Dasar Akuntansi. Bab pertama, untuk pemula total. Tidak ada prasyarat, walaupun PRE1 bab 1 (persentase dan rasio) akan membantu. Siapkan kertas, pensil, dan kalkulator atau spreadsheet.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan aset, liabilitas, dan ekuitas, termasuk pada kasus yang membingungkan.
2. Menulis dan memakai persamaan akuntansi untuk mencari angka yang belum diketahui.
3. Menganalisis dampak sebuah transaksi terhadap persamaan, dan memastikan persamaan tetap seimbang.
4. Menjelaskan empat hal yang mengubah ekuitas: setoran modal, pendapatan, beban, dan prive.
5. Memisahkan uang pribadi dari uang usaha, termasuk menangani talangan, pengambilan barang, dan biaya bersama.
6. Menyusun daftar posisi usaha pada satu tanggal, lengkap dengan sumber data dan tingkat keyakinannya.

Ukuran keberhasilan bab ini sederhana. Kalau seseorang menyebut sebuah peristiwa, misalnya "kemarin kami beli sumbu belum dibayar", kamu bisa langsung menjawab: apa yang naik, apa yang turun, dan mengapa kedua sisi tetap sama.

## Cara Belajar Bab Ini

Anggap bab ini sebagai latihan cara berpikir, bukan hafalan. Perkiraan waktunya sekitar satu minggu dengan 8 sampai 10 jam belajar.

Saran urutannya:

1. Baca 1.1 sampai 1.5 untuk memahami unsur dan persamaannya.
2. Di 1.6 dan 1.8, tutup bagian penjelasan dan tebak dulu jawabannya. Tebakan yang salah justru paling berguna, karena menunjukkan bagian mana yang belum nyambung.
3. Baca 1.9 tentang pemisahan uang pelan-pelan, karena bagian ini langsung bisa dipraktikkan minggu ini.
4. Kerjakan soal tanpa membuka kunci, lalu lakukan tugas lapangan.

Di bab ini belum ada debit dan kredit. Kita hanya memakai kata "naik" dan "turun". Debit dan kredit dipelajari di bab 2, setelah logikanya kokoh. Kalau kamu belajar debit dan kredit sebelum paham persamaan, yang terjadi biasanya hafalan yang gampang tertukar.

## 1.1 Satu Aturan yang Tidak Boleh Dilanggar

Bayangkan kamu diminta mengambil alih sebuah usaha. Pemiliknya berkata, "Semuanya aman, barang ada, uang ada." Lalu kamu melihat gudang penuh parafin, sebuah laci berisi uang tunai, sebuah buku berisi nama pelanggan yang belum bayar, dan beberapa nota dari supplier yang belum dicap lunas.

Pertanyaan pertamamu kemungkinan dua: **apa saja yang dimiliki usaha ini**, dan **siapa yang membiayainya**. Barang di gudang itu dibeli pakai uang siapa? Apakah sudah dibayar lunas? Kalau sebagian masih utang ke supplier, maka sebagian gudang itu "milik" supplier secara ekonomi sampai utangnya lunas.

Dua pertanyaan itu dirangkum dalam satu persamaan:

```
Aset = Liabilitas + Ekuitas
```

Sisi kiri adalah apa yang dikuasai usaha. Sisi kanan adalah siapa yang punya klaim atas semua itu: pihak lain yang harus dibayar (liabilitas) dan pemilik (ekuitas). Persamaan ini tidak pernah tidak seimbang kalau pencatatannya benar, karena setiap barang pasti datang dari suatu sumber.

Kamu berlatar sistem informasi, jadi mungkin terbantu dengan analogi ini. Persamaan akuntansi adalah sebuah *invariant*, yaitu kondisi yang harus selalu benar sebelum dan sesudah setiap operasi. Transaksi adalah operasinya. Kalau setelah sebuah operasi invariant-nya rusak, pasti ada bug: ada yang terlewat, salah angka, atau salah pos.

Analogi lain yang lebih sehari-hari: kamu membeli motor seharga Rp 20.000.000 dengan uang muka Rp 5.000.000 dan sisanya kredit (angka ilustrasi). Motornya Rp 20.000.000 (aset). Yang masih kamu utang Rp 15.000.000 (liabilitas). Bagian yang benar-benar milikmu Rp 5.000.000 (ekuitas). Kalau motor itu dijual seharga nilai bukunya dan utang dilunasi, yang tersisa di tanganmu Rp 5.000.000.

## 1.2 Aset: Apa yang Dikuasai Usaha

**Aset** (assets) adalah sumber daya yang dikuasai usaha karena peristiwa yang sudah terjadi, dan diharapkan memberi manfaat di masa depan. Ada tiga syarat yang tersembunyi dalam kalimat itu, dan ketiganya perlu terpenuhi.

- **Dikuasai usaha.** Usaha bisa memakai atau mengendalikannya. Motor pribadi adikmu yang sesekali dipinjam untuk mengantar lilin bukan aset usaha.
- **Dari peristiwa yang sudah terjadi.** Mesin yang baru direncanakan untuk dibeli bulan depan belum menjadi aset.
- **Ada manfaat ke depan.** Bisa berupa uang, bisa dijual, bisa dipakai untuk membuat produk, atau memberi hak atas layanan.

### Jenis aset yang akan sering kamu temui

| Aset | Penjelasan | Contoh di pabrik lilin |
|---|---|---|
| Kas (cash) | Uang tunai dan saldo rekening usaha | Uang di laci, saldo rekening usaha |
| Piutang usaha (accounts receivable) | Tagihan ke pelanggan yang belum dibayar | Toko yang ambil lilin dengan tempo |
| Persediaan (inventory) | Barang untuk diproses atau dijual | Parafin, sumbu, pewarna, lilin jadi |
| Perlengkapan (supplies) | Barang pakai habis untuk operasional | Lakban, sarung tangan, alat tulis |
| Biaya dibayar di muka (prepaid expense) | Sudah dibayar, manfaatnya belum diterima | Sewa tempat yang dibayar untuk beberapa bulan |
| Peralatan (equipment) | Dipakai lebih dari satu periode | Panci pelelehan, cetakan, timbangan |

Perhatikan perbedaan antara **persediaan** dan **perlengkapan**. Parafin menjadi bagian dari produk yang dijual, jadi ia persediaan. Lakban untuk menutup kardus biasanya dianggap perlengkapan. Batasnya tidak selalu kaku, yang penting usaha memperlakukannya secara konsisten.

### Aset bukan hanya benda

Piutang tidak bisa dipegang, tetapi tetap aset. Hak memakai software berlangganan yang sudah dibayar setahun juga aset. Sebaliknya, tidak semua hal berharga tercatat sebagai aset. Pengetahuan ayahmu tentang takaran pewarna, hubungan baik dengan supplier, dan reputasi usaha jelas berharga, tetapi biasanya tidak muncul di catatan akuntansi karena tidak dibeli dalam sebuah transaksi dan sulit diukur dengan andal. Jangan salah paham: tidak tercatat bukan berarti tidak penting. Justru karena tidak tercatat, risiko kehilangannya mudah terlupakan.

### Berapa nilainya

Pada tahap dasar, aset dicatat sebesar **biaya perolehan** (cost), yaitu uang atau kewajiban yang dikeluarkan untuk mendapatkannya. Cetakan yang dibeli Rp 500.000 dicatat Rp 500.000, walaupun menurut ayahmu cetakan itu "kalau dijual bisa laku Rp 900.000". Harga perkiraan bisa berubah-ubah dan sulit dibuktikan, sedangkan biaya perolehan punya nota.

Peralatan lama nilainya juga akan dikurangi secara bertahap lewat penyusutan. Itu dibahas di bab 4, jadi untuk sekarang cukup tahu bahwa harga beli bukan selalu angka yang tertulis di neraca selamanya.

## 1.3 Liabilitas: Apa yang Harus Dibayar atau Dipenuhi

**Liabilitas** (liabilities), sering juga disebut kewajiban atau utang, adalah kewajiban usaha sekarang akibat peristiwa yang sudah terjadi, yang penyelesaiannya akan mengorbankan sumber daya, misalnya uang, barang, atau jasa.

| Liabilitas | Penjelasan | Contoh |
|---|---|---|
| Utang usaha (accounts payable) | Belanja barang atau jasa yang belum dibayar | Parafin diterima, bayar 30 hari lagi |
| Utang gaji | Kerja sudah dilakukan, upah belum dibayar | Upah minggu terakhir yang dibayar awal bulan depan |
| Utang bank (bank loan) | Pokok pinjaman yang belum lunas | Pinjaman modal kerja |
| Pendapatan diterima di muka (unearned revenue) | Uang pelanggan sudah diterima, barang belum diserahkan | Uang muka pesanan lilin untuk acara bulan depan |
| Utang kepada pemilik atau keluarga | Uang yang dipinjamkan ke usaha dan harus dikembalikan | Pinjaman dari paman untuk beli mesin |

Yang paling sering mengejutkan pemula adalah **uang muka pelanggan**. Uang masuk, rasanya seperti penghasilan. Padahal usaha sekarang berutang barang. Kalau barangnya tidak jadi dikirim, uang itu harus dikembalikan atau diperhitungkan lain. Selama janji belum ditepati, itu liabilitas.

Sebaliknya, **rencana** bukan liabilitas. "Bulan depan kami pasti beli parafin Rp 10.000.000" belum menimbulkan kewajiban apa pun sebelum barang dipesan dan diterima sesuai kesepakatan. Gaji bulan depan juga belum utang, karena kerjanya belum dilakukan.

Urutan pembayaran juga penting. Dalam pembubaran sebuah usaha, pada umumnya pihak yang meminjamkan dan supplier didahulukan sebelum pemilik. Aturan hukumnya tergantung bentuk usaha, jadi cek aturan terbaru dan tanyakan ahlinya. Inti akuntansinya: ekuitas adalah **sisa**.

## 1.4 Ekuitas: Bagian Pemilik

**Ekuitas** (equity) adalah hak pemilik atas aset setelah seluruh liabilitas dikurangi. Untuk usaha perseorangan, sering disebut **modal pemilik** (owner's equity).

```
Ekuitas = Aset - Liabilitas
```

Karena rumusnya berupa selisih, ekuitas juga sering disebut **aset neto** (net assets). Tiga hal yang perlu dipahami tentang ekuitas:

**Pertama, ekuitas bukan tumpukan uang.** Kalau ekuitas Rp 100.000.000, bukan berarti ada Rp 100.000.000 di laci. Angka itu bisa saja sebagian besar berbentuk stok, piutang, dan peralatan.

**Kedua, ekuitas bukan harga jual usaha.** Seorang pembeli bisa menawar jauh di atas atau di bawah angka ekuitas, tergantung prospek laba, pelanggan, merek, dan risiko. Menilai harga usaha adalah topik keuangan yang jauh lebih lanjut.

**Ketiga, ekuitas bisa negatif.** Kalau liabilitas lebih besar daripada aset, pemilik secara ekonomi tidak punya bagian lagi. Misalnya aset Rp 30.000.000 dan liabilitas Rp 45.000.000 (angka ilustrasi) berarti ekuitas minus Rp 15.000.000. Ini tanda bahaya serius, walaupun usahanya masih bisa berjalan selama kas cukup.

## 1.5 Memakai Persamaan untuk Mencari Angka

Persamaan ini punya tiga unsur. Kalau dua diketahui, yang ketiga bisa dihitung.

| Diketahui | Dicari | Rumus |
|---|---|---|
| Liabilitas dan ekuitas | Aset | Liabilitas + Ekuitas |
| Aset dan liabilitas | Ekuitas | Aset - Liabilitas |
| Aset dan ekuitas | Liabilitas | Aset - Ekuitas |

### Contoh 1 (angka ilustrasi)

Sebuah usaha kecil punya kas Rp 7.000.000, piutang Rp 4.000.000, persediaan Rp 11.000.000, dan peralatan Rp 18.000.000. Ia berutang ke supplier Rp 6.000.000 dan ke koperasi Rp 9.000.000.

```
Aset       = 7.000.000 + 4.000.000 + 11.000.000 + 18.000.000 = 40.000.000
Liabilitas = 6.000.000 + 9.000.000                           = 15.000.000
Ekuitas    = 40.000.000 - 15.000.000                         = 25.000.000
```

### Contoh 2: perubahan dalam satu periode

Persamaan juga berlaku untuk **perubahan**. Kalau selama sebulan aset naik Rp 8.000.000 dan liabilitas naik Rp 3.000.000, ekuitas pasti naik Rp 5.000.000.

```
Perubahan aset = Perubahan liabilitas + Perubahan ekuitas
8.000.000      = 3.000.000            + 5.000.000
```

Ini alat periksa yang sangat praktis. Kalau pemilik mengklaim "usaha untung Rp 15.000.000 bulan ini", sementara aset hampir tidak berubah, utang tidak turun, dan ia tidak mengambil apa-apa, klaimnya perlu dipertanyakan.

### Contoh 3: posisi awal Pelita Jaya

Sepanjang program ini kamu akan sering bertemu **Pabrik Lilin Pelita Jaya**, usaha fiktif milik Pak Hasan. Anaknya, Dina, sedang disiapkan menjadi penerus. Berikut posisinya pada 1 Januari 2027 (angka ilustrasi).

| Aset | Jumlah (Rp) | Liabilitas dan ekuitas | Jumlah (Rp) |
|---|---|---|---|
| Kas | 40.000.000 | Utang usaha | 18.000.000 |
| Piutang usaha | 15.000.000 | Utang bank | 30.000.000 |
| Persediaan bahan baku | 25.000.000 | Total liabilitas | 48.000.000 |
| Persediaan barang jadi | 20.000.000 | Modal Pak Hasan | 100.000.000 |
| Peralatan | 60.000.000 | | |
| Akumulasi penyusutan | (12.000.000) | | |
| **Total aset** | **148.000.000** | **Total liabilitas dan ekuitas** | **148.000.000** |

Angka dalam kurung berarti pengurang. **Akumulasi penyusutan** adalah bagian harga peralatan yang sudah dianggap terpakai pada masa lalu (rinciannya di bab 4).

Sekarang baca tabel itu seperti sebuah cerita. Dari setiap Rp 100 aset, sekitar Rp 32 dibiayai pihak lain dan Rp 68 oleh pemilik, karena 48 dibagi 148 sekitar 32,4%. Kas hanya Rp 40.000.000, padahal modal Rp 100.000.000. Sebagian besar "kekayaan" Pak Hasan di usaha ini terikat pada peralatan, stok, dan piutang. Kalau besok ia perlu Rp 60.000.000 tunai, angka modal yang besar tidak menolong.

## 1.6 Bagaimana Transaksi Mengubah Persamaan

**Transaksi** (transaction) adalah peristiwa yang berdampak pada aset, liabilitas, atau ekuitas usaha dan bisa diukur dengan uang. Tanda tangan kontrak kerja karyawan baru, misalnya, biasanya belum mengubah apa pun sampai orangnya bekerja.

Setiap transaksi menyentuh **minimal dua pos**. Perhatikan sembilan pola berikut. Hampir semua transaksi harian jatuh ke salah satunya atau gabungannya.

| Pola | Dampak | Contoh |
|---|---|---|
| 1 | Aset naik, aset lain turun | Beli timbangan tunai |
| 2 | Aset naik, liabilitas naik | Beli parafin dengan tempo |
| 3 | Aset naik, ekuitas naik | Pemilik menyetor uang ke usaha |
| 4 | Aset turun, liabilitas turun | Membayar utang supplier |
| 5 | Aset turun, ekuitas turun | Membayar listrik bulan berjalan |
| 6 | Liabilitas naik, ekuitas turun | Menerima tagihan yang belum dibayar |
| 7 | Liabilitas turun, ekuitas naik | Menyerahkan barang yang uang mukanya sudah diterima |
| 8 | Liabilitas naik, liabilitas lain turun | Utang supplier diubah menjadi pinjaman |
| 9 | Ekuitas naik, ekuitas lain turun | Pemindahan antar pos modal |

Pola 9 jarang muncul di usaha kecil, jadi jangan dipusingkan. Pola yang **mustahil** adalah yang hanya menyentuh satu sisi satu arah, misalnya aset naik tanpa apa pun yang lain berubah. Barang tidak muncul dari udara. Kalau stok bertambah tanpa ada uang keluar atau utang baru, pasti ada sumbernya yang belum kamu temukan: hadiah, setoran pemilik, retur, atau kesalahan hitung.

### Cara menganalisis: empat pertanyaan

Untuk setiap peristiwa, tanyakan berurutan:

1. **Apa yang diterima atau bertambah?**
2. **Apa yang diberikan atau berkurang?** Kalau tidak ada yang diberikan sekarang, apakah timbul janji untuk memberi nanti?
3. **Masing-masing termasuk aset, liabilitas, atau ekuitas?**
4. **Setelah diubah, apakah kedua sisi masih sama?**

Contoh: "Pelita Jaya meminjam Rp 10.000.000 dari bank" (ilustrasi terpisah). Yang bertambah: uang. Janji yang timbul: mengembalikan pinjaman. Uang adalah aset, janji itu liabilitas. Aset naik 10, liabilitas naik 10. Seimbang. Tidak ada laba, karena uang pinjaman bukan hasil jualan.

## 1.7 Empat Penggerak Ekuitas

Pola yang melibatkan ekuitas perlu perhatian khusus. Dalam usaha perseorangan, ekuitas berubah karena empat hal.

```
Ekuitas akhir = Ekuitas awal + Setoran modal + Pendapatan - Beban - Prive
```

- **Setoran modal** (owner's investment): pemilik memasukkan uang atau barang ke usaha. Menaikkan ekuitas.
- **Pendapatan** (revenue): nilai barang atau jasa yang sudah diserahkan ke pelanggan. Menaikkan ekuitas.
- **Beban** (expense): sumber daya yang terpakai untuk menjalankan usaha dan menghasilkan pendapatan. Menurunkan ekuitas.
- **Prive** (owner's drawing): pemilik mengambil uang atau barang untuk keperluan pribadi. Menurunkan ekuitas.

Selisih pendapatan dan beban disebut **laba** atau **rugi**.

```
Laba = Pendapatan - Beban
```

Perhatikan bahwa setoran modal dan prive **tidak ikut** dalam hitungan laba. Laba mengukur hasil kegiatan usaha. Setoran dan prive adalah urusan antara pemilik dan usahanya.

### Pasangan yang sering tertukar

| Terlihat mirip | Yang satu | Yang lain |
|---|---|---|
| Uang masuk | Penjualan: pendapatan | Pinjaman: liabilitas, bukan pendapatan |
| Uang masuk dari pemilik | Setoran modal: ekuitas | Pinjaman dari pemilik: liabilitas |
| Uang keluar | Bayar listrik: beban | Ambil untuk belanja dapur: prive |
| Uang keluar | Bayar utang supplier: liabilitas turun | Beli parafin: aset naik |

Kuncinya bukan arah uangnya, melainkan **mengapa** uang itu bergerak.

### Pendapatan dan beban tidak selalu bersamaan dengan uang

Ketika Pelita Jaya mengirim lilin dengan tempo, pendapatan sudah diakui walaupun uang belum masuk. Asetnya berupa piutang. Ketika listrik sudah dipakai tetapi tagihannya belum dibayar, bebannya sudah ada dan muncul sebagai utang. Cara mencatat berdasarkan terjadinya peristiwa ini disebut **basis akrual** (accrual basis). Rincian penyesuaiannya dipelajari di bab 4.

### Menjual barang punya dua sisi

Menjual lilin seharga Rp 500.000 tunai, yang biaya membuatnya Rp 300.000 (ilustrasi terpisah), adalah dua kejadian sekaligus:

1. Kas naik 500.000, pendapatan menaikkan ekuitas 500.000.
2. Persediaan barang jadi turun 300.000, beban harga pokok menurunkan ekuitas 300.000.

Beban yang kedua disebut **harga pokok penjualan** (HPP, cost of goods sold). Dampak bersihnya: aset naik 200.000 dan ekuitas naik 200.000. Kalau kamu hanya mencatat sisi pertama, usaha akan terlihat jauh lebih untung daripada kenyataannya, dan stok di catatan akan lebih banyak daripada stok di gudang.

## 1.8 Contoh Penuh: Bulan Pertama Studio Kanvas

> **Studio Kanvas** adalah studio software fiktif. Untuk latihan ini, anggap ia baru dibuka oleh satu pemilik bernama Raka. Semua angka adalah **ilustrasi terpisah** dan tidak berhubungan dengan contoh Studio Kanvas di matkul lain.

Usaha jasa enak untuk latihan pertama karena tidak ada persediaan bahan yang rumit. Ikuti transaksinya satu per satu. Tutup kolom penjelasan, tebak dampaknya, baru cocokkan.

- **S1.** Raka menyetor uang tunai Rp 50.000.000 sebagai modal. Kas naik, modal naik.
- **S2.** Raka memasukkan laptop pribadinya, disepakati bernilai Rp 12.000.000, untuk dipakai usaha. Peralatan naik, modal naik. Tidak ada uang bergerak, tetapi usaha sekarang menguasai aset baru.
- **S3.** Membeli monitor dan perangkat jaringan Rp 8.000.000 dengan tempo. Peralatan naik, utang usaha naik.
- **S4.** Meminjam Rp 20.000.000 dari koperasi. Kas naik, utang pinjaman naik.
- **S5.** Membayar sewa ruang untuk bulan ini Rp 3.000.000. Kas turun, beban sewa menurunkan ekuitas.
- **S6.** Menyelesaikan pekerjaan website dan dibayar tunai Rp 15.000.000. Kas naik, pendapatan menaikkan ekuitas.
- **S7.** Menyelesaikan proyek aplikasi dan menagih klien Rp 18.000.000, jatuh tempo bulan depan. Piutang naik, pendapatan menaikkan ekuitas.
- **S8.** Membayar sebagian utang perangkat Rp 5.000.000. Kas turun, utang usaha turun.
- **S9.** Membayar gaji karyawan Rp 9.000.000. Kas turun, beban gaji menurunkan ekuitas.
- **S10.** Menerima sebagian pelunasan piutang S7 Rp 10.000.000. Kas naik, piutang turun. Pendapatan tidak dicatat lagi.
- **S11.** Menerima uang muka Rp 6.000.000 untuk proyek yang dikerjakan bulan depan. Kas naik, pendapatan diterima di muka naik.
- **S12.** Raka mengambil Rp 4.000.000 untuk keperluan pribadi. Kas turun, prive menurunkan ekuitas.
- **S13.** Menerima tagihan internet dan listrik bulan ini Rp 1.200.000, belum dibayar. Utang tagihan naik, beban menurunkan ekuitas.
- **S14.** Raka membayar perpanjangan domain dan hosting usaha Rp 600.000 dari dompet pribadinya, dan sepakat dianggap tambahan modal. Beban menurunkan ekuitas, setoran modal menaikkan ekuitas. Aset tidak berubah.
- **S15.** Membayar cicilan koperasi: pokok Rp 2.000.000 dan bunga Rp 200.000. Kas turun 2.200.000, utang pinjaman turun 2.000.000, beban bunga menurunkan ekuitas 200.000.

### Lembar kerja persamaan

Angka dalam ribuan rupiah. Tanda minus berarti turun.

| Transaksi | Kas | Piutang | Peralatan | Liabilitas | Ekuitas |
|---|---|---|---|---|---|
| S1 setor modal | +50.000 | | | | +50.000 |
| S2 setor laptop | | | +12.000 | | +12.000 |
| S3 beli perangkat tempo | | | +8.000 | +8.000 | |
| S4 pinjam koperasi | +20.000 | | | +20.000 | |
| S5 sewa | -3.000 | | | | -3.000 |
| S6 jasa tunai | +15.000 | | | | +15.000 |
| S7 jasa tempo | | +18.000 | | | +18.000 |
| S8 bayar utang usaha | -5.000 | | | -5.000 | |
| S9 gaji | -9.000 | | | | -9.000 |
| S10 terima piutang | +10.000 | -10.000 | | | |
| S11 uang muka | +6.000 | | | +6.000 | |
| S12 prive | -4.000 | | | | -4.000 |
| S13 tagihan internet dan listrik | | | | +1.200 | -1.200 |
| S14 domain dibayar pemilik | | | | | 0 |
| S15 cicilan | -2.200 | | | -2.000 | -200 |
| **Saldo akhir** | **77.800** | **8.000** | **20.000** | **28.200** | **77.600** |

Periksa:

```
Aset       = 77.800 + 8.000 + 20.000 = 105.800
Liabilitas + Ekuitas = 28.200 + 77.600 = 105.800
```

Seimbang.

### Membaca hasilnya

Rincian liabilitas 28.200 adalah utang usaha 3.000, utang pinjaman 18.000, pendapatan diterima di muka 6.000, dan utang tagihan 1.200.

Rincian ekuitas 77.600:

| Komponen | Jumlah (Rp) |
|---|---|
| Setoran modal (S1, S2, S14) | 62.600.000 |
| Pendapatan (S6, S7) | 33.000.000 |
| Beban (S5, S9, S13, S14, S15) | (14.000.000) |
| Prive (S12) | (4.000.000) |
| **Ekuitas akhir** | **77.600.000** |

Laba bulan pertama adalah 33.000.000 dikurangi 14.000.000, yaitu Rp 19.000.000. Padahal kas bertambah dari nol menjadi Rp 77.800.000. Selisih yang jauh itu datang dari setoran modal, pinjaman, uang muka, dan piutang yang belum tertagih. Orang yang hanya melihat saldo rekening akan menyangka bulan pertama ini luar biasa. Kenyataannya, sebagian besar uang itu titipan pemilik, koperasi, dan klien.

Catatan: pada kenyataannya peralatan akan mulai disusutkan, yang menambah beban. Kita abaikan dulu sampai bab 4.

## 1.9 Memisahkan Uang Pribadi dan Uang Usaha

Bagian ini sering dianggap soal sopan santun atau kerapian. Sebenarnya ini fondasi. Kalau uang tercampur, persamaan akuntansi kehilangan arti karena kamu tidak tahu lagi mana aset usaha.

### Konsep entitas usaha

**Konsep entitas usaha** (business entity concept) mengatakan: untuk tujuan pencatatan, usaha adalah pihak yang terpisah dari pemiliknya. Ini berlaku juga bagi usaha yang belum berbadan hukum. Soal tanggung jawab hukum dan pajak berbeda lagi menurut bentuk usaha, jadi cek aturan terbaru dan tanyakan ahlinya. Untuk pembukuan, aturannya satu: **pisahkan**.

Bayangkan usaha sebagai "orang" tersendiri yang punya dompet sendiri. Setiap kali uang berpindah antara dompetmu dan dompet usaha, harus ada alasan yang dicatat.

### Empat alasan uang berpindah

| Arah | Alasan | Cara mencatat |
|---|---|---|
| Keluarga ke usaha | Menambah modal | Aset naik, ekuitas naik |
| Keluarga ke usaha | Meminjamkan, harus kembali | Aset naik, liabilitas naik |
| Usaha ke keluarga | Upah atas kerja nyata | Aset turun, beban naik (ekuitas turun) |
| Usaha ke keluarga | Pengambilan untuk kebutuhan rumah | Aset turun, prive (ekuitas turun) |

Ada dua alasan lain yang juga mungkin: usaha **membayar kembali** pinjaman keluarga (liabilitas turun), dan usaha **meminjamkan** uang ke anggota keluarga yang akan mengembalikan (itu piutang). Yang tidak boleh ada adalah perpindahan "tanpa alasan". Tentukan saat itu juga, sebelum orangnya lupa.

Perbedaan antara upah dan prive punya dampak besar. Upah masuk ke beban, sehingga laba terlihat lebih kecil dan lebih jujur. Kalau Dina bekerja penuh waktu di Pelita Jaya tanpa dibayar, laba usaha terlihat besar padahal sebagian sebenarnya hasil keringat Dina. Perlakuan pajak gaji untuk pemilik dan keluarga bisa berbeda menurut bentuk usaha, jadi cek aturan terbaru. Untuk keperluan manajemen, catat upah yang wajar.

### Enam situasi yang sering terjadi

**Situasi 1: Ambil uang laci untuk belanja dapur.** Catat sebagai prive saat itu juga. Tulis tanggal, jumlah, dan nama pengambil. Jangan menunggu akhir bulan.

**Situasi 2: Menalangi biaya usaha dari dompet pribadi.** Misalnya kamu membayar ongkos kirim Rp 150.000 karena laci kosong. Simpan notanya. Putuskan: diganti oleh usaha (jadi utang usaha kepadamu) atau dianggap tambahan modal.

**Situasi 3: Keluarga memakai produk sendiri.** Lilin jadi dengan biaya Rp 80.000 dibawa pulang untuk dipakai di rumah (ilustrasi terpisah). Persediaan turun Rp 80.000, dan ini prive, bukan penjualan atau beban usaha. Kalau tidak dicatat, stok di catatan tidak akan cocok dengan gudang.

**Situasi 4: Aset dipakai bersama.** Motor keluarga dipakai untuk antar barang. Cara paling sederhana: motor tetap milik keluarga, dan usaha mengganti bensin atau membayar sewa pemakaian yang disepakati. Kalau motor memang sebagian besar untuk usaha dan diserahkan ke usaha, catat sebagai setoran modal berupa aset.

**Situasi 5: Biaya bersama.** Listrik rumah dan bengkel produksi satu meteran. Tentukan dasar pembagian yang masuk akal, misalnya perkiraan daya alat produksi, atau lebih baik lagi pasang meteran terpisah kalau memungkinkan. Contoh ilustrasi terpisah: tagihan Rp 1.500.000 dan disepakati 70% untuk produksi. Beban usaha Rp 1.050.000, sisanya Rp 450.000 kalau dibayar dari kas usaha dicatat sebagai prive.

**Situasi 6: Dua usaha dalam satu keluarga.** Kalau kamu juga punya software company, itu entitas ketiga. Kas software yang dipakai menalangi parafin adalah pinjaman antar usaha: piutang di software company, utang di pabrik lilin. Jangan dibiarkan dengan alasan "sama-sama uang kita". Dua usaha itu bisa punya pemilik, risiko, dan kewajiban yang berbeda.

### Rutinitas praktis

1. Buka rekening khusus untuk usaha. Semua penjualan masuk ke sana dan semua biaya usaha keluar dari sana.
2. Sediakan **kas kecil** (petty cash) untuk belanja receh, dengan jumlah tetap, misalnya Rp 1.000.000 (ilustrasi). Setiap pengeluaran ada nota. Saat menipis, isi ulang sebesar total nota, sehingga jumlahnya kembali tetap. Cara ini disebut sistem dana tetap (imprest).
3. Sepakati jadwal dan jumlah pengambilan keluarga, misalnya sekali sebulan. Pengambilan di luar jadwal boleh saja, asalkan dicatat.
4. Sepakati upah untuk anggota keluarga yang benar-benar bekerja.
5. Cocokkan saldo catatan dengan uang fisik dan mutasi rekening setidaknya seminggu sekali.

Hitungan kas kecil: dana tetap Rp 1.000.000. Nota yang terkumpul Rp 780.000 dan uang di kotak Rp 210.000. Seharusnya uang tersisa Rp 220.000. Ada selisih kurang Rp 10.000. Selisih sekecil itu pun dicatat, bukan ditutup diam-diam, karena yang diuji adalah kebiasaannya.

### Sisi manusiawinya

Di usaha keluarga, mengubah cara memegang uang bisa terasa seperti menuduh. Jelaskan bahwa tujuannya supaya keluarga tahu dengan pasti berapa yang aman diambil, dan supaya penerus tidak mewarisi kebingungan. Mulai dengan satu kebiasaan, misalnya satu buku kecil di dekat laci untuk semua pengambilan. Jangan langsung meminta semua orang berubah sekaligus. Kamu sudah terbiasa mendelegasikan, jadi tentukan satu penanggung jawab catatan kas dan satu pemeriksa.

### Kasus abu-abu: aset, beban, atau apa

Banyak kebingungan muncul bukan pada transaksi yang jelas, melainkan pada yang berada di perbatasan. Semua contoh berikut memakai angka ilustrasi terpisah. Coba jawab dulu, baru baca.

**Perbaikan atap bengkel Rp 4.000.000.** Kalau hanya menambal kebocoran supaya kondisinya kembali seperti semula, biasanya dianggap beban. Kalau mengganti seluruh atap sehingga umur pakainya jauh lebih panjang atau ruangnya jadi bisa dipakai untuk hal baru, lebih mirip menambah aset. Pertanyaan pembantunya: apakah manfaatnya habis dalam waktu dekat, atau dinikmati bertahun-tahun?

**Membeli lima sendok takar Rp 75.000.** Secara teori bisa dipakai lama, tetapi nilainya kecil. Praktik yang lazim adalah menetapkan batas nilai: di bawah batas itu langsung menjadi beban, di atasnya dicatat sebagai aset. Tulis batasnya, misalnya Rp 500.000, lalu terapkan konsisten. Angka itu hanya contoh, bukan aturan resmi, dan aturan pajak bisa berbeda (cek aturan terbaru).

**Uang jaminan sewa Rp 2.000.000 yang akan dikembalikan.** Ini bukan beban. Usaha punya hak menerima uangnya kembali, jadi dicatat sebagai aset.

**Uang muka ke supplier Rp 1.500.000 untuk parafin yang belum dikirim.** Ini juga aset: usaha berhak atas barang atau pengembalian uang. Perhatikan bahwa ini cermin dari uang muka pelanggan. Di sisi penjual ia liabilitas, di sisi pembeli ia aset.

**Lilin yang meleleh dan rusak di gudang, berbiaya Rp 300.000.** Barang itu tidak lagi memberi manfaat penuh. Kalau tidak bisa dilebur ulang, nilainya keluar dari persediaan dan menjadi beban kerugian. Membiarkannya tetap tercatat membuat aset dan ekuitas terlalu besar.

**Gaji karyawan yang dibayar minggu depan untuk kerja minggu ini.** Kerjanya sudah dilakukan, jadi ada beban dan utang gaji sekarang, walaupun uang belum keluar.

Pola yang bisa dipakai untuk kasus baru:

1. Apakah usaha masih akan mendapat manfaat atau hak dari pengeluaran ini? Kalau ya, kemungkinan aset.
2. Kalau manfaatnya sudah habis terpakai, kemungkinan beban.
3. Kalau yang menikmati adalah keluarga pemilik, itu prive.
4. Kalau yang berkurang adalah kewajiban lama, itu pelunasan utang.

Ketika masih ragu, catat apa adanya di keterangan, beri tanda untuk ditinjau, dan putuskan satu perlakuan yang dipakai seterusnya. Keputusan yang tercatat lebih baik daripada perlakuan yang berubah-ubah mengikuti keinginan melihat laba besar atau kecil.

### Membaca posisi dengan pertanyaan penerus

Kalau kamu sedang disiapkan menjadi penerus, angka di daftar posisi adalah titik awal percakapan. Untuk tiap baris, tanyakan satu hal:

| Pos | Pertanyaan yang layak diajukan |
|---|---|
| Kas | Cukup untuk berapa minggu pengeluaran rutin? |
| Piutang | Siapa yang paling lama belum membayar? |
| Persediaan | Berapa yang rusak, lama tidak bergerak, atau tidak terhitung? |
| Peralatan | Mana yang kalau rusak menghentikan produksi? |
| Utang usaha | Kapan jatuh temponya, dan siapa yang hafal? |
| Utang lain | Apakah ada kesepakatan tertulis? |
| Ekuitas | Berapa yang sudah diambil keluarga tahun ini? |

Jawaban "hanya Bapak yang tahu" adalah temuan penting. Itu risiko usaha yang tidak tampak di angka mana pun, dan alasan untuk mulai menuliskannya sekarang.

## 1.10 Satu Hari di Pelita Jaya

Latihan tambahan dengan suasana pabrik (ilustrasi terpisah, tidak mengubah data Januari). Coba tentukan dampaknya sebelum membaca tabel.

1. Parafin Rp 3.000.000 diterima, bayar dua minggu lagi.
2. Lilin terjual tunai Rp 1.200.000, dengan biaya produksi Rp 700.000.
3. Kemasan Rp 250.000 dibeli tunai.
4. Ongkos kirim Rp 100.000 untuk mengantar pesanan dibayar dari kas.
5. Pak Hasan mengambil Rp 300.000 untuk keperluan rumah.
6. Pelanggan lama melunasi Rp 2.000.000.

| No | Aset (Rp) | Liabilitas (Rp) | Ekuitas (Rp) | Penjelasan |
|---|---|---|---|---|
| 1 | +3.000.000 | +3.000.000 | 0 | Persediaan naik, utang usaha naik |
| 2 | +500.000 | 0 | +500.000 | Kas +1.200.000, persediaan -700.000 |
| 3 | 0 | 0 | 0 | Persediaan kemasan naik, kas turun |
| 4 | -100.000 | 0 | -100.000 | Beban pengiriman |
| 5 | -300.000 | 0 | -300.000 | Prive |
| 6 | 0 | 0 | 0 | Kas naik, piutang turun |
| **Total** | **+3.100.000** | **+3.000.000** | **+100.000** | Seimbang |

Laba hari itu adalah pendapatan 1.200.000 dikurangi HPP 700.000 dan ongkos kirim 100.000, yaitu Rp 400.000. Ekuitas hanya naik Rp 100.000 karena ada prive Rp 300.000. Kas sendiri berubah +1.200.000 -250.000 -100.000 -300.000 +2.000.000, yaitu naik Rp 2.550.000. Tiga angka yang berbeda, semuanya benar.

## 1.11 Kalau Persamaannya Tidak Seimbang

Selisih pasti akan terjadi. Perlakukan seperti debugging.

1. **Cek hitungan.** Jumlahkan ulang tiap kolom.
2. **Cek per transaksi.** Setiap baris harus seimbang sendiri. Cari baris yang perubahan asetnya tidak sama dengan perubahan liabilitas ditambah ekuitas.
3. **Lihat besarnya selisih.** Kalau selisihnya sama dengan salah satu transaksi, mungkin transaksi itu hanya dicatat satu sisi. Kalau selisihnya dua kali sebuah transaksi, mungkin arahnya terbalik.
4. **Kembali ke bukti.** Nota, mutasi rekening, dan surat jalan.
5. **Jangan membuat pos "lain-lain" untuk menutup selisih.** Itu menghapus petunjuk.

Ingat batas alat ini. Seimbang tidak berarti benar. Kalau sebuah penjualan sama sekali tidak dicatat, kedua sisi tetap seimbang. Kalau prive dicatat sebagai beban, persamaan tetap seimbang, tetapi laba salah. Kebenaran butuh bukti dan penilaian, bukan hanya keseimbangan.

### Membiasakan cek persamaan setiap minggu

Kamu tidak perlu menunggu tutup bulan untuk memakai persamaan ini. Sekali seminggu, pilih lima peristiwa yang terjadi di usaha, lalu untuk tiap peristiwa tulis satu baris: apa yang naik, apa yang turun, dan buktinya apa. Latihan ini hanya butuh sekitar lima belas menit, tetapi dua manfaatnya terasa cepat.

Pertama, kamu menemukan peristiwa yang selama ini tidak dicatat. Barang yang diberikan sebagai contoh ke calon pembeli, potongan harga yang diucapkan lisan, atau ongkos yang dibayar karyawan dari kantong sendiri sering baru muncul ketika ditanyakan.

Kedua, kamu menemukan perbedaan pemahaman di dalam keluarga. Pak Hasan mungkin menyebut uang dari kerabat sebagai "bantuan", sedangkan kerabat itu menganggapnya pinjaman. Lebih baik perbedaan seperti ini terungkap sekarang, saat orangnya masih bisa duduk bersama, daripada bertahun-tahun kemudian.

Kalau tugas mencatat diserahkan ke orang lain, mintalah ia menjelaskan satu baris pilihanmu dengan bahasanya sendiri. Kalau ia bisa berkata "stok naik karena barang datang, utang naik karena belum dibayar", ia sudah paham. Kalau jawabannya hanya "memang biasanya begitu", ajari lagi dari empat pertanyaan di bagian 1.6. Orang yang mengerti alasannya akan lebih jarang keliru saat bertemu kejadian yang belum pernah ia lihat.

Simpan lembar mingguan itu dalam satu map. Setelah sebulan, baca ulang dan tandai peristiwa yang paling sering muncul. Daftar itu akan menjadi bahan pertama untuk menyusun daftar akun di bab 2.

## 1.12 Studi Kasus

### Kasus 1: Laci yang sama (fiktif, angka ilustrasi)

Bu Sari menjual lilin hias dari rumah. Uang penjualan dan uang belanja keluarga ada di satu dompet. Di awal bulan dompet berisi Rp 2.000.000. Selama sebulan:

- Penjualan tunai Rp 9.000.000.
- Beli bahan tunai Rp 4.000.000, semuanya terpakai dan produknya terjual.
- Suami memasukkan uang gajinya Rp 3.000.000 ke dompet.
- Belanja rumah tangga Rp 5.500.000.
- Ongkos kirim usaha Rp 500.000.

Di akhir bulan dompet berisi Rp 4.000.000. Bu Sari berkata, "Untung saya Rp 2.000.000, naik segitu dompetnya."

Kita pisahkan. Pendapatan 9.000.000 dikurangi beban (bahan 4.000.000 dan ongkos kirim 500.000) memberi laba Rp 4.500.000. Uang suami adalah setoran dari luar usaha, bukan pendapatan. Belanja rumah adalah prive.

```
Kas akhir = 2.000.000 + 9.000.000 - 4.000.000 - 500.000 + 3.000.000 - 5.500.000
          = 4.000.000
```

Usahanya untung Rp 4.500.000, lebih besar dari dugaan Bu Sari. Tetapi keluarga mengambil Rp 5.500.000, lebih besar dari laba, dan selisihnya tertutup oleh gaji suami. Tanpa uang suami, kas akan tinggal Rp 1.000.000, dan bulan depan mungkin tidak cukup membeli bahan.

Pertanyaan diskusi:

- Berapa pengambilan keluarga yang aman kalau Bu Sari ingin kas usaha naik tiap bulan?
- Kalau uang suami dianggap pinjaman, apa yang berubah pada persamaan dan pada laba?
- Kebiasaan apa yang paling murah untuk mulai dijalankan minggu depan?

### Kasus 2: Warisan yang belum dipisahkan (fiktif)

Sebuah bengkel kerajinan keluarga punya gudang, mobil bak, dan stok besar. Ketika pendirinya sakit, anak-anaknya berbeda pendapat. Seorang anak menganggap mobil itu milik usaha karena dipakai mengantar pesanan. Anak lain menganggapnya warisan pribadi karena dibeli dari tabungan orang tua. Tidak ada catatan. Ada juga Rp 40.000.000 (angka ilustrasi) yang pernah "dipinjamkan" seorang kerabat, tetapi kerabat lain menyebutnya hibah.

Akuntansi tidak bisa menyelesaikan sengketa hukum, tetapi catatan yang dibuat **saat peristiwanya terjadi** mencegah sebagian besar pertengkaran semacam ini. Tiga keputusan sederhana seharusnya dibuat sejak awal: aset mana yang diserahkan ke usaha, uang mana yang pinjaman dan mana yang modal, dan siapa yang menyetujui.

Pertanyaan diskusi:

- Bagaimana dua penafsiran atas Rp 40.000.000 itu mengubah liabilitas dan ekuitas?
- Siapa yang perlu dilibatkan untuk menyepakati daftar aset usaha, dan bagaimana cara membuka percakapan itu tanpa menyinggung?
- Soal waris dan bentuk usaha punya aturan sendiri. Kepada siapa kamu akan bertanya?

## 1.13 Kesalahan Umum

**1. Menganggap ekuitas sama dengan uang tunai.** Ekuitas adalah klaim atas seluruh aset, bukan isi laci.

**2. Menganggap semua uang masuk sebagai pendapatan.** Pinjaman, setoran, uang muka, dan pelunasan piutang bukan pendapatan baru.

**3. Menganggap semua uang keluar sebagai beban.** Bayar utang, beli aset, dan prive bukan beban.

**4. Mencatat penjualan tanpa mengurangi persediaan.** Laba dan stok jadi terlalu besar.

**5. Tidak mencatat transaksi tanpa uang.** Pembelian tempo, penjualan tempo, dan setoran aset tetap harus dicatat.

**6. Mencampur uang pribadi lalu "dirapikan nanti".** Nanti biasanya berarti tidak pernah, dan ingatan tidak bisa diverifikasi.

**7. Menyangka neraca seimbang berarti benar.** Seimbang hanya berarti dua sisi konsisten.

**8. Mencatat rencana sebagai utang atau aset.** Catat peristiwa yang sudah terjadi.

**9. Menilai aset dengan harga "kalau dijual".** Untuk pencatatan dasar, pakai biaya perolehan yang bisa dibuktikan.

## Rangkuman

- Persamaan dasar akuntansi adalah Aset = Liabilitas + Ekuitas. Sisi kiri adalah apa yang dikuasai, sisi kanan adalah siapa yang punya klaim.
- Aset adalah sumber daya yang dikuasai dan memberi manfaat ke depan. Liabilitas adalah kewajiban yang sudah timbul. Ekuitas adalah sisa milik pemilik.
- Setiap transaksi menyentuh minimal dua pos dan menjaga keseimbangan.
- Ekuitas berubah karena setoran modal, pendapatan, beban, dan prive. Laba hanya memakai pendapatan dan beban.
- Usaha diperlakukan terpisah dari pemiliknya. Setiap perpindahan uang antara keluarga dan usaha harus punya alasan: modal, pinjaman, upah, prive, atau pembayaran kembali.
- Keseimbangan adalah alat periksa yang berguna, tetapi tidak membuktikan kebenaran.

## Glosarium

| Istilah | Arti |
|---|---|
| Accounting equation | Persamaan akuntansi |
| Accounts payable | Utang usaha kepada supplier |
| Accounts receivable | Piutang usaha dari pelanggan |
| Accrual basis | Pencatatan saat peristiwa terjadi, bukan saat uang berpindah |
| Asset | Aset, sumber daya yang dikuasai dan bermanfaat ke depan |
| Business entity concept | Usaha terpisah dari pemiliknya dalam pencatatan |
| Cost | Biaya perolehan |
| Cost of goods sold | Harga pokok penjualan |
| Equity | Ekuitas atau modal |
| Expense | Beban |
| Imprest | Kas kecil dengan dana tetap |
| Inventory | Persediaan |
| Liability | Liabilitas atau kewajiban |
| Net assets | Aset dikurangi liabilitas |
| Owner's drawing | Prive |
| Revenue | Pendapatan |
| Transaction | Peristiwa yang mengubah aset, liabilitas, atau ekuitas |
| Unearned revenue | Pendapatan diterima di muka |

## Soal Latihan

Kerjakan tanpa membuka kunci. Kunci ada di berkas bab-01-kunci.md. Semua angka adalah angka ilustrasi terpisah.

### Bagian A: Konsep

1. Jelaskan dengan bahasamu sendiri arti sisi kiri dan sisi kanan persamaan akuntansi.
2. Mengapa uang muka pelanggan adalah liabilitas?
3. Apa bedanya prive dan beban? Mengapa bedanya penting?
4. Apakah membeli peralatan secara tunai mengurangi ekuitas? Jelaskan.
5. Sebutkan dua hal berharga di usaha keluarga yang biasanya tidak tercatat sebagai aset.
6. Berikan contoh transaksi untuk pola "liabilitas turun, ekuitas naik".
7. Apa perbedaan pencatatan antara setoran modal dan pinjaman dari pemilik?
8. Mengapa persamaan yang seimbang belum menjamin pencatatan benar?

### Bagian B: Hitungan dan penerapan

**B1.** Lengkapi: (a) aset Rp 120.000.000 dan liabilitas Rp 45.000.000, berapa ekuitas? (b) liabilitas Rp 30.000.000 dan ekuitas Rp 85.000.000, berapa aset? (c) aset Rp 60.000.000 dan ekuitas Rp 72.000.000, berapa liabilitas, dan apakah hasilnya masuk akal?

**B2.** Selama sebulan, aset sebuah usaha naik Rp 14.000.000 dan liabilitas turun Rp 6.000.000. Pemilik menyetor modal Rp 5.000.000 dan mengambil prive Rp 3.000.000. Berapa laba bulan itu?

**B3.** Untuk tiap peristiwa, tentukan dampak pada aset, liabilitas, dan ekuitas:

1. Membeli sumbu Rp 2.000.000 dengan tempo.
2. Membayar upah bulan ini Rp 4.500.000.
3. Menerima uang muka Rp 3.000.000.
4. Menyerahkan pesanan yang uang mukanya Rp 3.000.000 tadi, biaya barangnya Rp 1.800.000.
5. Membayar utang supplier Rp 2.000.000.
6. Membawa pulang lilin berbiaya Rp 150.000 untuk dipakai keluarga.
7. Meminjam Rp 10.000.000 dari bank.
8. Membeli cetakan tunai Rp 2.500.000.

**B4.** Sebuah usaha jasa fiktif memulai dengan nol. Transaksinya: (1) pemilik menyetor Rp 25.000.000; (2) membeli peralatan Rp 10.000.000, dibayar Rp 4.000.000 tunai dan sisanya tempo; (3) memperoleh pendapatan tunai Rp 8.000.000; (4) memperoleh pendapatan tempo Rp 5.000.000; (5) membayar sewa bulan ini Rp 2.000.000; (6) membayar utang peralatan Rp 3.000.000; (7) pemilik mengambil Rp 1.500.000. Buat tabel persamaan, hitung saldo akhir, dan hitung laba.

**B5.** Kas kecil dana tetap Rp 750.000. Nota yang terkumpul Rp 615.000 dan uang di kotak Rp 120.000. Berapa selisihnya, dan berapa uang yang diisikan untuk mengembalikan dana ke Rp 750.000?

**B6.** Tagihan air dan listrik gabungan rumah dan bengkel Rp 2.400.000, disepakati 65% untuk usaha, dan seluruhnya dibayar dari kas usaha. Berapa beban usaha, berapa prive, dan apa dampaknya pada persamaan?

### Bagian C: Kasus

**C1. "Modalnya habis ke mana?"** Pak Darto (fiktif) memulai usaha lilin dengan setoran Rp 30.000.000 tunai. Setelah tiga bulan, kas tinggal Rp 4.000.000. Ia yakin usahanya rugi. Data: peralatan dibeli tunai Rp 12.000.000; stok bahan yang masih ada Rp 7.000.000; piutang pelanggan Rp 9.000.000; utang supplier Rp 5.000.000; pengambilan untuk keluarga Rp 8.000.000; tidak ada setoran lain atau pinjaman. Hitung ekuitas sekarang dan laba tiga bulan (abaikan penyusutan). Apa yang akan kamu katakan kepadanya?

**C2. "Dua usaha, satu rekening."** Sebuah keluarga menerima pembayaran pabrik lilin dan studio software di rekening yang sama. Bulan ini masuk Rp 20.000.000 dari pelanggan lilin dan Rp 30.000.000 dari klien software. Keluar Rp 12.000.000 untuk bahan lilin, Rp 18.000.000 untuk gaji software, dan Rp 10.000.000 untuk kebutuhan rumah. Susun rencana pemisahan: rekening apa saja, bagaimana mencatat rupiah yang pindah antar usaha, dan bagaimana menentukan asal pengambilan rumah tangga. Data ini belum cukup untuk menghitung laba masing-masing. Jelaskan informasi apa yang kurang.

## Tugas Lapangan: Daftar Posisi Usaha

Tujuannya membuat potret sederhana "apa yang dimiliki dan apa yang diutang" usaha keluargamu pada satu tanggal. Kalau belum bisa mengakses data asli, buat simulasi berlabel angka ilustrasi.

> Bicarakan dulu dengan ayahmu. Katakan bahwa tujuannya membantu dan belajar, bukan memeriksa. Simpan data dengan aman.

1. Pilih satu tanggal dan jam pencatatan.
2. Hitung uang tunai dan cek saldo rekening usaha.
3. Hitung fisik stok bahan dan lilin jadi. Nilai dengan biaya perolehan kalau notanya ada.
4. Daftar pelanggan yang belum membayar dan supplier yang belum dibayar.
5. Daftar peralatan utama beserta perkiraan tahun dan harga beli.
6. Isi tabel berikut dan hitung ekuitas sebagai selisih.

| Pos | Jenis (aset, liabilitas) | Jumlah (Rp) | Sumber data | Keyakinan (tinggi, sedang, rendah) |
|---|---|---|---|---|
| | | | | |

7. Tulis tiga kebiasaan pencampuran uang yang kamu temukan, dan usulkan satu yang akan diperbaiki lebih dulu beserta penanggung jawabnya.

Kirim tabel (boleh disamarkan) kepada Claude sebagai dosen untuk didiskusikan.

## Bacaan Lanjutan

- Jerry J. Weygandt, Paul D. Kimmel, dan Donald E. Kieso, *Accounting Principles*. Bab awal membahas persamaan akuntansi.
- Mike Piper, *Accounting Made Simple*. Ringkas dan ramah pemula.
- Ikatan Akuntan Indonesia, *SAK EMKM*. Standar untuk usaha mikro, kecil, dan menengah. Cek versi dan aturan terbaru.

Di bab 2 kamu akan belajar cara menuliskan transaksi yang sama dengan debit, kredit, dan jurnal.
