# Bab 2. Fungsi Penting untuk Bisnis

> PRE3 Excel untuk Keputusan. Lanjutan bab 1. Siapkan file baru untuk mengetik data latihan, karena hampir semua contoh di sini memakai satu tabel penjualan yang sama.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Mengambil data dari daftar induk dengan XLOOKUP dan memahami risikonya.
2. Menjumlahkan dan menghitung dengan banyak syarat memakai SUMIFS, COUNTIFS, dan AVERAGEIFS.
3. Menulis logika dengan IF, IFS, AND, dan OR tanpa membuat rumus yang tidak terbaca.
4. Menghitung jatuh tempo, umur piutang, dan hari kerja dengan fungsi tanggal.
5. Memakai PMT, IPMT, PPMT, FV, PV, NPV, dan IRR dengan tanda dan satuan waktu yang benar.
6. Menggabungkan fungsi-fungsi itu menjadi laporan kecil yang bisa direkonsiliasi.

Menghafal fungsi bukan tujuan. Tujuannya adalah mengenali bentuk pertanyaan bisnis, lalu tahu alat mana yang menjawabnya.

| Pertanyaan | Alat |
|---|---|
| Berapa harga produk dengan kode ini? | XLOOKUP |
| Berapa penjualan tempo ke pelanggan X bulan ini? | SUMIFS |
| Apakah piutang ini sudah lewat jatuh tempo? | IF dan tanggal |
| Berapa cicilan per bulan? | PMT |
| Apakah mesin ini layak dibeli? | NPV dan IRR |

## Cara Belajar Bab Ini

Perkirakan sekitar satu sampai satu setengah minggu. Ketik tabel data di 2.1 lebih dulu, lalu kerjakan setiap bagian di file yang sama. Sesudah mengetik satu rumus, tebak hasilnya sebelum menekan Enter.

Ketersediaan fungsi berbeda antaraplikasi dan versi. XLOOKUP tersedia di Microsoft 365 dan Excel versi yang lebih baru, juga di Google Sheets, tetapi tidak ada di versi Excel lama. Cek versi yang dipakai di komputermu dan di komputer orang yang akan membuka filemu. Pemisah argumen di rumus bisa koma atau titik koma, tergantung pengaturan wilayah.

## 2.1 Data Latihan

> Tabel berikut adalah **ilustrasi terpisah**. Totalnya sengaja dibuat sama dengan penjualan Januari 2027 Pelita Jaya di C01 (Rp 75.000.000, terdiri dari Rp 45.000.000 tunai dan Rp 30.000.000 tempo), tetapi rincian transaksi, pelanggan, harga, dan biaya per produk adalah karangan untuk latihan.

Lembar Produk (jadikan Table bernama tblProduk):

| Kode | Nama | Harga per lusin | Biaya per lusin |
|---|---|---|---|
| LP | Lilin putih | 30000 | 18000 |
| LW | Lilin warna | 40000 | 23000 |
| LA | Lilin aroma | 60000 | 31000 |

Lembar Jual (Table bernama tblJual), tahun 2027. Ketik tanggalnya sebagai tanggal sungguhan:

| No | Tanggal | Pelanggan | Kode | Lusin | Bayar |
|---|---|---|---|---|---|
| 1 | 04/01/2027 | Agen Cahaya | LP | 300 | Tempo |
| 2 | 05/01/2027 | Eceran | LW | 150 | Tunai |
| 3 | 07/01/2027 | Toko Berkah | LP | 200 | Tunai |
| 4 | 09/01/2027 | Toko Sumber Terang | LW | 200 | Tempo |
| 5 | 11/01/2027 | Hotel Melati | LA | 100 | Tempo |
| 6 | 13/01/2027 | Eceran | LA | 80 | Tunai |
| 7 | 15/01/2027 | Agen Cahaya | LP | 400 | Tunai |
| 8 | 18/01/2027 | Toko Berkah | LW | 120 | Tunai |
| 9 | 21/01/2027 | Toko Sumber Terang | LW | 70 | Tempo |
| 10 | 23/01/2027 | Eceran | LW | 90 | Tunai |
| 11 | 26/01/2027 | Hotel Melati | LA | 70 | Tempo |
| 12 | 28/01/2027 | Agen Cahaya | LA | 80 | Tunai |
| 13 | 30/01/2027 | Eceran | LP | 100 | Tunai |

Anggap data berada di A2:F14, dengan judul di baris 1. Di contoh berikut dipakai dua gaya: alamat biasa (D2) untuk rumus per baris, dan nama kolom Table (tblJual[Lusin]) untuk rumus ringkasan.

### Kenali dulu butiran datanya

Sebelum menulis fungsi apa pun, jawab satu pertanyaan: satu baris di tabel ini mewakili apa? Di tabel latihan, satu baris adalah satu produk dalam satu transaksi. Ini disebut butiran (grain) data. Kalau satu nota memuat dua produk, ada dua baris dengan nomor nota yang sama. Akibatnya, COUNTIFS menghitung baris, bukan nota, dan jumlah kunjungan pelanggan bisa terlihat lebih banyak daripada kenyataannya.

Butiran juga menentukan di mana sebuah kolom harus tinggal. Harga per lusin milik baris. Alamat pelanggan milik daftar pelanggan, bukan diulang di tiap transaksi. Pembayaran punya tabel sendiri karena satu nota bisa dibayar beberapa kali. Orang yang pernah merancang basis data akan mengenali ini sebagai normalisasi sederhana. Di spreadsheet, tidak perlu sejauh basis data: cukup pastikan satu fakta tidak diketik di dua tempat.

Pasang juga cek dasar sebelum mulai menghitung: nomor transaksi tidak dobel, semua tanggal berada dalam periode yang masuk akal, dan jumlah lusin lebih dari nol.

```
=IF(COUNTIF(tblJual[No], A2)>1, "NOMOR DOBEL", "OK")
=IF(AND(ISNUMBER(B2), B2>=DATE(2027,1,1), E2>0), "OK", "CEK BARIS")
```

Tanggal batas pada rumus kedua sebaiknya dipindah ke sel input kalau filemu dipakai lintas tahun.

## 2.2 Mencari Data dengan XLOOKUP

Tabel transaksi hanya menyimpan kode. Harga dan nama ada di daftar induk. Ini desain yang baik: kalau nama produk dibetulkan, cukup di satu tempat. **XLOOKUP** menghubungkan keduanya.

Bentuk dasarnya:

```
=XLOOKUP(nilai_dicari, kolom_pencarian, kolom_hasil, [jika_tidak_ada], [mode_cocok], [mode_cari])
```

Di kolom G (Harga) baris 2:

```
=XLOOKUP(D2, tblProduk[Kode], tblProduk[Harga per lusin], "KODE TIDAK ADA")
```

Di kolom H (Nilai):

```
=E2*G2
```

Di kolom I (Biaya):

```
=E2*XLOOKUP(D2, tblProduk[Kode], tblProduk[Biaya per lusin])
```

Baris 1 menghasilkan harga 30.000 dan nilai 9.000.000. Setelah disalin ke bawah, jumlah kolom Nilai harus **75.000.000**. Itu pengecekan pertamamu. Kalau tidak sama, ada salah ketik pada kode, jumlah, atau harga.

### Harga berubah dari waktu ke waktu

Ada jebakan desain. Kalau bulan Maret harga LP naik dan kamu mengubah tblProduk, nilai transaksi Januari ikut berubah, karena dihitung ulang dengan harga baru. Itu salah. Harga yang benar-benar ditagihkan adalah fakta sejarah. Ada dua solusi:

1. Simpan harga pada baris transaksi sebagai nilai (diisi saat mencatat, boleh dibantu XLOOKUP lalu ditempel sebagai nilai).
2. Buat daftar harga dengan tanggal berlaku, lalu cari harga terakhir yang berlaku pada tanggal transaksi.

Untuk cara kedua, misalkan lembar Harga berisi kolom Mulai dan HargaLP yang diurutkan berdasarkan tanggal:

```
=XLOOKUP(B2, Harga!A2:A10, Harga!B2:B10, "belum ada harga", -1)
```

Angka -1 pada mode cocok berarti: kalau tidak ada yang sama persis, ambil yang lebih kecil terdekat. Untuk tanggal, itu berarti harga terakhir yang sudah berlaku.

### Cocok persis dan tidak persis

Secara bawaan XLOOKUP mencari yang sama persis. Mode -1 dan 1 berguna untuk tabel bertingkat, misalnya diskon volume.

| Minimum lusin | Diskon |
|---|---|
| 0 | 0% |
| 100 | 2% |
| 300 | 5% |

```
=XLOOKUP(E2, Diskon!A2:A4, Diskon!B2:B4, , -1)
```

Untuk 250 lusin hasilnya 2%. Untuk 300 lusin hasilnya 5%. Besaran diskon ini ilustrasi; keputusan diskon dibahas di C06.

### Kalau tidak pakai XLOOKUP

Di file lama kamu akan bertemu VLOOKUP atau gabungan INDEX dan MATCH:

```
=VLOOKUP(D2, Produk!A2:D4, 3, FALSE)
=INDEX(Produk!C2:C4, MATCH(D2, Produk!A2:A4, 0))
```

VLOOKUP mengandalkan nomor kolom (3), sehingga menyisipkan kolom bisa membuatnya mengambil data yang salah tanpa error. Argumen terakhir FALSE penting; tanpa itu VLOOKUP mencari kecocokan perkiraan. INDEX dan MATCH lebih tahan perubahan dan tersedia di versi lama.

### Sumber masalah pencarian

- Spasi tersembunyi: "LP " tidak sama dengan "LP". Bersihkan dengan TRIM.
- Kode angka yang tersimpan sebagai teks di satu tempat dan angka di tempat lain.
- Kode dobel di daftar induk. XLOOKUP mengambil yang pertama ditemukan, diam-diam. Pasang cek:

```
=IF(COUNTIF(tblProduk[Kode], A2)>1, "KODE DOBEL", "OK")
```

### Membersihkan teks sebelum mencari

Data yang diketik banyak orang jarang bersih. Fungsi teks yang paling sering berguna:

| Fungsi | Kegunaan | Contoh |
|---|---|---|
| TRIM | Membuang spasi berlebih | =TRIM(" LP ") menghasilkan LP |
| UPPER, PROPER | Menyeragamkan huruf | =UPPER("lp") menghasilkan LP |
| LEFT, RIGHT, MID | Mengambil potongan teks | =LEFT("LP-25",2) menghasilkan LP |
| VALUE | Mengubah teks angka jadi angka | =VALUE("300") |
| & | Menggabungkan | ="Nota "&A2 |
| TEXT | Memformat angka jadi teks | =TEXT(B2,"dd/mm/yyyy") |

Kode format pada TEXT dan pemisah desimal mengikuti pengaturan wilayah, jadi uji di komputer pemakainya.

Pembersihan sebaiknya dilakukan di kolom bantu, bukan menimpa data mentah. Dengan begitu kamu masih bisa melihat apa yang sebenarnya diketik. Namun yang lebih baik adalah mencegah: data validation di kolom kode membuat TRIM hampir tidak diperlukan.

Hindari menyimpan dua informasi dalam satu sel, misalnya "LP-Tempo-300". Memecahnya kembali dengan fungsi teks memang bisa, tetapi rapuh. Sediakan tiga kolom sejak awal.

## 2.3 Penjumlahan dan Perhitungan Bersyarat

**SUMIFS** menjumlahkan angka yang memenuhi semua syarat. Urutannya: kolom yang dijumlahkan dulu, lalu pasangan kolom syarat dan nilai syarat.

```
=SUMIFS(kolom_jumlah, kolom_syarat1, syarat1, kolom_syarat2, syarat2)
```

Penjualan tunai:

```
=SUMIFS(tblJual[Nilai], tblJual[Bayar], "Tunai")
```

Hasil: 45.000.000. Penjualan tempo: 30.000.000. Keduanya berjumlah 75.000.000, sama dengan total seluruh kolom. Selalu pasang rekonsiliasi ini.

### Ringkasan per produk

Buat lembar ringkasan dengan kode di kolom A, lalu:

```
Lusin:  =SUMIFS(tblJual[Lusin], tblJual[Kode], A2)
Nilai:  =SUMIFS(tblJual[Nilai], tblJual[Kode], A2)
Biaya:  =SUMIFS(tblJual[Biaya], tblJual[Kode], A2)
Laba kotor: =C2-D2
Margin: =IF(C2=0, "-", E2/C2)
```

| Kode | Lusin | Nilai | Biaya | Laba kotor | Margin |
|---|---|---|---|---|---|
| LP | 1.000 | 30.000.000 | 18.000.000 | 12.000.000 | 40,0% |
| LW | 630 | 25.200.000 | 14.490.000 | 10.710.000 | 42,5% |
| LA | 330 | 19.800.000 | 10.230.000 | 9.570.000 | 48,3% |
| **Total** | **1.960** | **75.000.000** | **42.720.000** | **32.280.000** | **43,0%** |

Di C01, HPP Januari Rp 43.000.000. Hitungan biaya per lusin di sini menghasilkan Rp 42.720.000, selisih Rp 280.000. Data latihan ini terpisah, tetapi selisih semacam itu akan sering kamu temui di dunia nyata: biaya standar per unit hampir tidak pernah sama persis dengan biaya aktual. Penyebabnya bisa susut bahan, perubahan harga beli, atau catatan yang belum lengkap. Jangan memaksakan angka agar cocok. Tampilkan selisihnya dan cari penjelasannya. Analisis selisih dibahas di C02.

Lihat juga pelajaran keputusannya. LP menyumbang lusin terbanyak, tetapi marginnya paling rendah. LA marginnya tertinggi, tetapi volumenya kecil. Itu belum cukup untuk menyuruh berhenti menjual LP, karena kamu belum tahu kapasitas, permintaan, dan pelanggan mana yang membeli gabungan produk. Fungsi memberi bahan pertanyaan, bukan vonis.

### Syarat dengan operator dan sel

Syarat angka atau tanggal ditulis dalam tanda kutip dan digabung dengan sel memakai &:

```
=SUMIFS(tblJual[Nilai], tblJual[Tanggal], ">="&$B$1, tblJual[Tanggal], "<="&$B$2)
```

Kalau B1 = 01/01/2027 dan B2 = 15/01/2027, hasilnya 51.800.000, yaitu transaksi 1 sampai 7. Dengan tanggal di sel input, satu rumus bisa melayani periode apa saja. Jangan menulis tanggal di dalam rumus.

### Dua syarat sekaligus

Penjualan tempo ke Agen Cahaya:

```
=SUMIFS(tblJual[Nilai], tblJual[Pelanggan], "Agen Cahaya", tblJual[Bayar], "Tempo")
```

Hasil 9.000.000. Total pembelian Agen Cahaya adalah 25.800.000, terbesar di antara semua pelanggan, sekitar 34,4% dari penjualan. Konsentrasi pada satu pelanggan adalah risiko yang patut diperhatikan pemilik.

### Matriks dua arah

Satu rumus SUMIFS dengan referensi campuran bisa mengisi tabel silang. Letakkan nama pelanggan di A2:A6 dan kode produk di B1:D1, lalu di B2:

```
=SUMIFS(tblJual[Nilai], tblJual[Pelanggan], $A2, tblJual[Kode], B$1)
```

Saat menyalin rumus yang memakai nama kolom Table ke samping, salin dengan tempel biasa, bukan menyeret gagang isi, karena Excel bisa menggeser nama kolomnya. Hasilnya untuk data latihan:

| Pelanggan | LP | LW | LA | Total |
|---|---|---|---|---|
| Agen Cahaya | 21.000.000 | 0 | 4.800.000 | 25.800.000 |
| Eceran | 3.000.000 | 9.600.000 | 4.800.000 | 17.400.000 |
| Toko Berkah | 6.000.000 | 4.800.000 | 0 | 10.800.000 |
| Toko Sumber Terang | 0 | 10.800.000 | 0 | 10.800.000 |
| Hotel Melati | 0 | 0 | 10.200.000 | 10.200.000 |
| **Total** | **30.000.000** | **25.200.000** | **19.800.000** | **75.000.000** |

Total baris dan total kolom harus bertemu di angka yang sama. Kalau tidak, ada nama pelanggan atau kode yang tidak masuk daftar. Tabel ini juga langsung bercerita: hotel hanya membeli lilin aroma, sedangkan agen terutama membeli lilin putih. Informasi semacam itu berguna saat kamu memikirkan siapa yang akan terdampak kalau harga atau pasokan satu produk berubah.

### COUNTIFS dan AVERAGEIFS

```
=COUNTIFS(tblJual[Bayar], "Tempo")
=AVERAGEIFS(tblJual[Nilai], tblJual[Bayar], "Tunai")
```

Ada 5 transaksi tempo dan 8 transaksi tunai. Rata-rata nilai transaksi tunai 5.625.000. Ingat bahwa rata-rata bisa menipu jika satu transaksi sangat besar; statistik ringkas dibahas di C05.

Untuk rata-rata harga per lusin, jangan merata-ratakan tiga harga produk. Hitung rata-rata tertimbang:

```
=SUM(tblJual[Nilai]) / SUM(tblJual[Lusin])
```

Hasilnya 75.000.000 / 1.960, sekitar Rp 38.265 per lusin. SUMPRODUCT memberi cara lain tanpa kolom bantu:

```
=SUMPRODUCT(tblProduk[Harga per lusin], Ringkas!B2:B4)
```

dengan B2:B4 berisi lusin per produk dalam urutan yang sama. Urutan yang berbeda akan menghasilkan angka salah tanpa peringatan, jadi pasang cek terhadap total.

Untuk merangkum banyak dimensi sekaligus dengan cepat, PivotTable lebih praktis. Itu topik bab 3. SUMIFS tetap unggul ketika kamu butuh laporan dengan bentuk tetap yang masuk ke model.

### Pembulatan yang sesuai kenyataan

Angka hasil hitungan sering pecahan, sedangkan kenyataan tidak. Pilih pembulatan sesuai keputusannya.

| Fungsi | Arah | Kapan dipakai |
|---|---|---|
| ROUND | Terdekat | Menyajikan angka uang |
| ROUNDUP | Menjauhi nol | Kebutuhan kemasan, titik impas |
| ROUNDDOWN | Mendekati nol | Unit utuh yang bisa dibuat dari bahan tersedia |
| CEILING | Ke atas, ke kelipatan | Harga dibulatkan ke kelipatan 500 |
| FLOOR | Ke bawah, ke kelipatan | Pesanan sesuai kelipatan kemasan |

Contoh (angka ilustrasi): pesanan 500 lusin berarti 6.000 batang. Satu dus memuat 144 batang.

```
=ROUNDUP(6000/144, 0)     hasil 42 dus
=CEILING(38265, 500)      hasil 38.500
```

Tanpa ROUNDUP, hitungan 41,67 dus bisa dibaca sebagai 41 dan pengiriman kekurangan. Bedakan juga membulatkan nilai dengan hanya mengubah tampilan. Format sel tanpa desimal tidak mengubah angka yang tersimpan, sehingga total bisa tampak berbeda satu atau dua rupiah dari jumlah angka yang terlihat. Bulatkan di titik yang memang terjadi di dunia nyata, misalnya nilai nota, bukan di setiap langkah antara.

### Contoh stok dengan SUMIFS

Lembar Stok mencatat pergerakan bahan, satu baris per kejadian, dengan kolom Tanggal, Bahan, Jenis (Masuk atau Keluar), dan Jumlah (kg). Angkanya ilustrasi.

| Bahan | Saldo awal | Masuk | Keluar | Stok akhir | Minimum |
|---|---|---|---|---|---|
| Parafin | 500 | 400 | 640 | 260 | 280 |

Rumus kolom Masuk dan Keluar:

```
=SUMIFS(tblStok[Jumlah], tblStok[Bahan], A2, tblStok[Jenis], "Masuk", tblStok[Tanggal], "<="&inp_tgl_lap)
=SUMIFS(tblStok[Jumlah], tblStok[Bahan], A2, tblStok[Jenis], "Keluar", tblStok[Tanggal], "<="&inp_tgl_lap)
```

Stok akhir adalah saldo awal ditambah masuk dikurangi keluar, yaitu 260 kg, di bawah minimum 280 kg, sehingga statusnya perlu dipesan. Lakukan hitung fisik secara berkala dan bandingkan. Selisih antara stok catatan dan stok timbang adalah informasi tentang susut, takaran yang tidak sesuai resep, atau pencatatan yang terlewat. Untuk bisnis lilin, ini salah satu jalan paling nyata untuk mengetahui takaran produksi yang sebenarnya.

## 2.4 Logika: IF, IFS, AND, OR

**IF** memilih satu dari dua hasil berdasarkan sebuah pertanyaan ya atau tidak.

```
=IF(syarat, hasil_jika_benar, hasil_jika_salah)
```

Menandai transaksi besar, dengan batas di sel input inp_batas_besar = 8.000.000:

```
=IF(H2>=inp_batas_besar, "Besar", "Biasa")
```

Transaksi 1 (9.000.000), 4 (8.000.000), dan 7 (12.000.000) akan bertanda "Besar". Perhatikan bahwa >= menyertakan batasnya. Memilih > atau >= adalah keputusan kebijakan, tulis di Panduan.

### AND dan OR

```
=IF(AND(F2="Tempo", H2>=inp_batas_besar), "Perlu persetujuan", "")
=IF(OR(E2<=0, G2="KODE TIDAK ADA"), "CEK BARIS", "OK")
```

AND benar hanya kalau semua syarat benar. OR benar kalau salah satu saja benar. Pada data latihan, rumus pertama menandai transaksi 1 dan 4.

Ada kehati-hatian dengan OR di atas: kalau G2 berisi error, rumusnya ikut error. Itu sebabnya pencarian sebaiknya memakai argumen "jika tidak ada" yang berupa teks.

### Bertingkat: IF di dalam IF, atau IFS

Status stok bahan, dengan stok di B2, batas minimum di C2, dan batas maksimum di D2:

```
=IF(B2<C2, "PESAN", IF(B2>D2, "BERLEBIH", "AMAN"))
```

Dengan IFS:

```
=IFS(B2<C2, "PESAN", B2>D2, "BERLEBIH", TRUE, "AMAN")
```

IFS memeriksa dari kiri dan berhenti pada syarat benar pertama, jadi urutan penting. TRUE di akhir berperan sebagai "selain itu".

Kalau tingkatnya lebih dari tiga atau empat, ganti dengan tabel acuan dan XLOOKUP mode -1. Tabel bisa diubah pemakai tanpa menyentuh rumus, sedangkan IF bertingkat lima hampir tidak bisa diperiksa.

### Logika sebagai aturan bisnis

Setiap IF yang berdampak pada uang adalah kebijakan. Siapa yang menentukan batas persetujuan? Kapan stok dianggap kurang? Contohnya batas minimum stok sebaiknya mempertimbangkan pemakaian harian dan lama tunggu supplier. Kalau pemakaian parafin 40 kg per hari dan supplier butuh 7 hari (angka ilustrasi), pemakaian selama menunggu adalah 280 kg, lalu ditambah cadangan. Teori persediaan lengkap ada di mata kuliah operasi. Di sini yang penting: batas itu input, dengan sumber dan pemilik, bukan angka di dalam rumus.

### Menerjemahkan keputusan menjadi rumus

Latihan yang berguna: tulis aturannya dulu dalam satu kalimat, baru rumusnya. "Pesanan tempo dari pelanggan yang masih punya tagihan lewat jatuh tempo harus disetujui pemilik." Kalau kalimatnya saja masih diperdebatkan, rumus belum bisa dibuat. Sering kali menulis model memaksa keluarga menyepakati aturan yang selama ini hanya berdasarkan perasaan.

### Menguji rumus logika

Untuk setiap rumus dengan syarat angka, uji tiga nilai: sedikit di bawah batas, tepat di batas, dan sedikit di atas batas. Untuk batas 8.000.000, coba 7.999.999, 8.000.000, dan 8.000.001. Lalu coba sel kosong. Sel kosong dalam perbandingan angka diperlakukan sebagai nol, sehingga stok yang belum diisi bisa terbaca "PESAN" atau bahkan "HABIS". Bedakan keduanya:

```
=IF(B2="", "BELUM DIISI", IF(B2<C2, "PESAN", "AMAN"))
```

Buat juga daftar kasus uji kecil di lembar terpisah: input, hasil yang diharapkan, hasil rumus. Ini versi spreadsheet dari unit test yang sudah kamu kenal. Jalankan lagi setiap kali aturan diubah.

## 2.5 Fungsi Tanggal

Excel menyimpan tanggal sebagai nomor urut hari. Karena itu, selisih dua tanggal adalah jumlah hari, dan tanggal ditambah 30 adalah tanggal 30 hari kemudian. Tanggal yang diketik sebagai teks tidak bisa dihitung. Tanda cepatnya: teks biasanya rata kiri, tanggal rata kanan. Hati-hati juga dengan format hari/bulan dibanding bulan/hari; 04/01/2027 bisa dibaca 1 April di pengaturan Amerika.

| Fungsi | Kegunaan |
|---|---|
| TODAY() | Tanggal hari ini, berubah setiap file dibuka |
| DATE(th, bl, hr) | Membentuk tanggal dari angka |
| YEAR, MONTH, DAY | Memecah tanggal |
| EOMONTH(tgl, n) | Akhir bulan, n bulan dari tgl |
| EDATE(tgl, n) | Tanggal sama, n bulan kemudian |
| NETWORKDAYS(a, b, libur) | Jumlah hari kerja Senin sampai Jumat |
| NETWORKDAYS.INTL | Hari kerja dengan pola akhir pekan sendiri |
| WORKDAY(tgl, n, libur) | Tanggal setelah n hari kerja |

### Jatuh tempo dan umur piutang

Misalkan tempo 30 hari (input inp_tempo). Untuk transaksi tempo, jatuh tempo:

```
=IF(F2="Tempo", B2+inp_tempo, "")
```

Kalau kebijakanmu "30 hari setelah akhir bulan", pakai `=EOMONTH(B2,0)+inp_tempo`. Dua kebijakan menghasilkan tanggal yang sangat berbeda, jadi samakan dengan apa yang tertulis di nota.

Untuk umur piutang, jangan langsung memakai TODAY(). Buat input "tanggal laporan" (inp_tgl_lap). Dengan begitu laporan 28 Februari tetap bisa dibuka ulang dengan hasil yang sama.

```
Hari lewat: =MAX(0, inp_tgl_lap - J2)
```

Dengan J2 berisi jatuh tempo dan tanggal laporan 28/02/2027, serta anggapan belum ada pembayaran sama sekali:

| No | Pelanggan | Nilai | Jatuh tempo | Hari lewat |
|---|---|---|---|---|
| 1 | Agen Cahaya | 9.000.000 | 03/02/2027 | 25 |
| 4 | Toko Sumber Terang | 8.000.000 | 08/02/2027 | 20 |
| 5 | Hotel Melati | 6.000.000 | 10/02/2027 | 18 |
| 9 | Toko Sumber Terang | 2.800.000 | 20/02/2027 | 8 |
| 11 | Hotel Melati | 4.200.000 | 25/02/2027 | 3 |

Anggapan "belum dibayar" hanya untuk latihan. Di model nyata, kamu butuh tabel pembayaran terpisah, lalu sisa tagihan dihitung sebagai nilai dikurangi SUMIFS pembayaran untuk nomor nota itu:

```
=H2 - SUMIFS(tblBayar[Jumlah], tblBayar[NoNota], A2)
```

Ini menangani cicilan dan pembayaran sebagian. Pengelompokan umur piutang dan cadangan kerugian dibahas di C01 bab 6.

Kelompok umur bisa dibuat dengan tabel acuan:

| Mulai hari | Kelompok |
|---|---|
| 0 | Belum lewat |
| 1 | 1-30 hari |
| 31 | 31-60 hari |
| 61 | Di atas 60 hari |

```
=XLOOKUP(K2, Umur!A2:A5, Umur!B2:B5, , -1)
```

### Hari kerja

Pesanan masuk Senin 4 Januari 2027 dan dijanjikan selesai dalam 10 hari kerja:

```
=WORKDAY(DATE(2027,1,4), 10, tblLibur[Tanggal])
```

Tanpa hari libur dalam rentang itu, hasilnya 18 Januari 2027. Daftar libur nasional dan cuti bersama ditetapkan pemerintah dan bisa berubah, jadi cek yang terbaru dan simpan sebagai tabel, bukan ditanam di rumus. Kalau pabrik bekerja Senin sampai Sabtu, pakai WORKDAY.INTL dengan kode akhir pekan 11 (hanya Minggu libur).

### Contoh pembayaran sebagian

Tabel pembayaran (angka ilustrasi):

| Tanggal bayar | NoNota | Jumlah |
|---|---|---|
| 05/02/2027 | 1 | 4.000.000 |
| 08/02/2027 | 4 | 8.000.000 |
| 20/02/2027 | 1 | 3.000.000 |

Dengan rumus sisa tagihan, per 28 Februari nota 1 bersisa 2.000.000 dan nota 4 bersisa 0. Status bisa ditulis:

```
=IF(Sisa<=0, "LUNAS", IF(inp_tgl_lap>JatuhTempo, "LEWAT TEMPO", "BERJALAN"))
```

"Sisa" dan "JatuhTempo" di atas mewakili sel pada baris yang sama. Agar laporan per tanggal bisa diulang, SUMIFS pembayaran juga perlu syarat tanggal bayar tidak melewati inp_tgl_lap. Kalau tidak, laporan 15 Februari akan menghitung pembayaran 20 Februari dan menampilkan sisa yang terlalu kecil.

Sisa negatif berarti pelanggan membayar lebih atau nomor nota salah ketik. Jangan disembunyikan; tandai untuk diperiksa. Pasang juga rekonsiliasi: total tagihan dikurangi total pembayaran harus sama dengan jumlah kolom sisa.

## 2.6 Fungsi Keuangan

Fungsi keuangan Excel menghitung konsep nilai waktu uang dari PRE1. Tiga aturan sebelum memakai:

1. **Satuan waktu harus cocok.** Kalau cicilan bulanan, bunga juga per bulan dan jumlah periode dalam bulan.
2. **Tanda menunjukkan arah kas.** Uang masuk positif, uang keluar negatif.
3. **Bedakan bunga efektif dari bunga flat.** Fungsi PMT menghitung bunga atas sisa pokok. Penawaran pinjaman dengan bunga flat menghitung bunga atas pokok awal, sehingga biaya sebenarnya lebih tinggi daripada angka persennya terlihat. Tanyakan ke pemberi pinjaman dan baca perjanjiannya.

### PMT, IPMT, PPMT

Ilustrasi terpisah: pinjaman Rp 30.000.000, bunga 12% per tahun dihitung atas sisa pokok, 24 bulan. Angka ini bukan penawaran bank mana pun.

```
=PMT(12%/12, 24, -30000000)
```

Hasilnya sekitar Rp 1.412.204 per bulan. Total yang dibayar 24 kali sekitar Rp 33.892.900, jadi total bunga sekitar Rp 3.892.900. Pada bulan pertama:

```
=IPMT(1%, 1, 24, -30000000)   bunga  = 300.000
=PPMT(1%, 1, 24, -30000000)   pokok  = 1.112.204
```

Bunga bulan pertama adalah 1% dari 30 juta. Sisa cicilan mengurangi pokok, sehingga bulan berikutnya bunganya lebih kecil. Ingat dari C01: hanya bunga yang menjadi beban; pokok mengurangi utang.

Kalau tenor dipendekkan menjadi 12 bulan, cicilan menjadi sekitar Rp 2.665.464 dan total bunga sekitar Rp 1.985.564. Bunga lebih hemat, tetapi kas tiap bulan jauh lebih berat. Pilihan itu bergantung pada kemampuan kas, bukan hanya total bunga.

Untuk jadwal angsuran, buat tabel dengan kolom bulan, saldo awal, bunga, pokok, saldo akhir. Cek bahwa saldo akhir bulan terakhir nol dan jumlah pokok sama dengan pinjaman. Pada contoh 24 bulan, sisa pokok sesudah 12 bulan sekitar Rp 15.894.467, lebih dari separuh, karena porsi bunga lebih besar di awal.

### Membaca jadwal angsuran

Tiga bulan pertama dari pinjaman 24 bulan di atas, dibulatkan ke rupiah:

| Bulan | Saldo awal | Bunga | Pokok | Saldo akhir |
|---|---|---|---|---|
| 1 | 30.000.000 | 300.000 | 1.112.204 | 28.887.796 |
| 2 | 28.887.796 | 288.878 | 1.123.326 | 27.764.470 |
| 3 | 27.764.470 | 277.645 | 1.134.560 | 26.629.910 |

Rumusnya sederhana dan tidak membutuhkan IPMT: bunga adalah saldo awal dikali bunga per bulan, pokok adalah cicilan dikurangi bunga, saldo akhir adalah saldo awal dikurangi pokok, dan saldo awal bulan berikutnya mengambil saldo akhir bulan sebelumnya. Membangun jadwal ini dengan tangan sekali saja membuatmu paham apa yang dikerjakan PMT. Ia juga berguna untuk mencocokkan tagihan pemberi pinjaman. Kalau angka mereka berbeda jauh, tanyakan metode bunga dan biaya tambahannya, seperti provisi atau asuransi (ketentuan dan besaran cek yang terbaru). Biaya itu tidak muncul di PMT, padahal tetap menambah ongkos pinjaman.

### FV dan PV

Menabung Rp 500.000 setiap akhir bulan selama 12 bulan dengan bunga ilustrasi 0,5% per bulan:

```
=FV(0.5%, 12, -500000)
```

Hasilnya sekitar Rp 6.167.781. Sebaliknya, berapa setoran bulanan agar terkumpul Rp 6.000.000 untuk cetakan baru?

```
=PMT(0.5%, 12, 0, -6000000)
```

Sekitar Rp 486.399. Tanda negatif pada target membuat hasil positif; yang penting kamu tahu arah uangnya: setoran keluar dari kas usaha, saldo tabungan kembali kepadamu. Angka bunga simpanan sebenarnya cek yang terbaru.

**PV** menjawab kebalikannya: berapa nilai hari ini dari serangkaian uang di masa depan.

```
=PV(1%, 12, -1000000)
```

Sekitar Rp 11.255.077. Menerima Rp 1.000.000 per bulan selama setahun setara dengan jumlah itu hari ini, bila uangmu "berharga" 1% per bulan.

### NPV dan IRR

Ilustrasi terpisah: mesin tuang lilin Rp 24.000.000 dibayar hari ini, diperkirakan menambah kas bersih Rp 7.000.000 per tahun selama 5 tahun. Tingkat diskonto 12% per tahun.

Taruh arus kas di B2:B7: B2 = -24.000.000, B3 sampai B7 = 7.000.000.

```
=B2 + NPV(12%, B3:B7)
```

Hasilnya sekitar Rp 1.233.433. Perhatikan jebakan penting: fungsi NPV di Excel menganggap nilai pertama dalam rentangnya terjadi **satu periode dari sekarang**. Karena itu investasi hari ini ditambahkan di luar fungsi. Menulis `=NPV(12%, B2:B7)` menggeser semua arus satu tahun dan menghasilkan angka yang lebih kecil.

```
=IRR(B2:B7)
```

Hasilnya sekitar 14,05%, yaitu tingkat diskonto yang membuat NPV nol. Karena NPV positif pada 12%, mesin itu lolos dengan asumsi ini. Tetapi marginnya tipis. Kalau tambahan kas ternyata hanya Rp 6.500.000 per tahun, NPV menjadi negatif sekitar Rp 569.000. Angka 7.000.000 adalah tebakan yang perlu diuji; cara mengujinya ada di bab 4. Pemilihan tingkat diskonto dan kriteria investasi dibahas di C03.

XNPV dan XIRR menerima tanggal untuk arus kas yang jaraknya tidak teratur, misalnya termin proyek software.

```
=XNPV(12%, B2:B7, A2:A7)
```

### Ketika hasilnya aneh

- #NUM! pada IRR: sering karena semua arus bertanda sama, atau tidak ada tingkat yang membuat NPV nol.
- Cicilan yang terasa terlalu besar: bunga tahunan dimasukkan sebagai bunga bulanan.
- Hasil negatif yang tidak kamu harapkan: periksa konvensi tanda.
- Lebih dari satu IRR: bisa terjadi kalau arus kas berganti tanda beberapa kali. Andalkan NPV.

### Memilih fungsi keuangan dari pertanyaannya

| Yang ingin diketahui | Fungsi | Yang harus sudah diketahui |
|---|---|---|
| Cicilan per periode | PMT | Bunga, jumlah periode, pokok |
| Lama pelunasan | NPER | Bunga, cicilan, pokok |
| Bunga tersirat | RATE | Jumlah periode, cicilan, pokok |
| Nilai tabungan nanti | FV | Bunga, periode, setoran |
| Nilai hari ini | PV | Bunga, periode, arus masa depan |
| Layak tidaknya investasi | NPV, IRR | Perkiraan arus kas |

RATE berguna untuk membongkar tawaran cicilan. Misalkan sebuah alat berharga tunai Rp 12.000.000 ditawarkan dengan 12 cicilan Rp 1.120.000 di akhir bulan (angka ilustrasi).

```
=RATE(12, -1120000, 12000000)
```

Hasilnya sekitar 1,79% per bulan, atau sekitar 21,5% jika dikalikan 12, dan sekitar 23,7% kalau dihitung efektif setahun. Penjual mungkin menyebutnya "bunga 1% saja", karena tambahan Rp 1.440.000 dari Rp 12.000.000 memang 12% dari pokok awal. Itulah bedanya bunga flat dan bunga atas sisa pokok.

## 2.7 Menggabungkan Fungsi dan Menjaga Keterbacaan

Kekuatan muncul ketika fungsi digabung. Contoh: laporan singkat per pelanggan untuk tanggal laporan tertentu.

```
Total beli:  =SUMIFS(tblJual[Nilai], tblJual[Pelanggan], A2, tblJual[Tanggal], "<="&inp_tgl_lap)
Tempo:       =SUMIFS(tblJual[Nilai], tblJual[Pelanggan], A2, tblJual[Bayar], "Tempo")
Lewat tempo: =SUMIFS(tblJual[Nilai], tblJual[Pelanggan], A2, tblJual[Bayar], "Tempo", tblJual[JatuhTempo], "<"&inp_tgl_lap)
Tindakan:    =IF(D2>0, "TAGIH", "-")
```

Rumus "Lewat tempo" ini menganggap belum ada pembayaran. Kalau ada tabel pembayaran, buat kolom sisa tagihan di tblJual lalu jumlahkan kolom itu.

### LET untuk rumus panjang

Di versi yang mendukung, **LET** memberi nama pada hasil antara di dalam satu rumus:

```
=LET(jual, SUMIFS(tblJual[Nilai], tblJual[Kode], A2),
     biaya, SUMIFS(tblJual[Biaya], tblJual[Kode], A2),
     IF(jual=0, "-", (jual-biaya)/jual))
```

Rumus lebih terbaca dan tidak menghitung hal yang sama dua kali. Namun kolom bantu yang terlihat sering lebih mudah diaudit orang lain. Pilih berdasarkan siapa yang akan memeliharanya.

### Fungsi dinamis

Versi baru Excel dan Google Sheets punya FILTER, UNIQUE, dan SORT yang menghasilkan banyak baris dari satu rumus:

```
=UNIQUE(tblJual[Pelanggan])
=FILTER(tblJual, tblJual[Bayar]="Tempo")
```

Praktis, tetapi cek dulu apakah semua pemakai file punya versi yang mendukung.

### Memakai AI untuk menulis rumus

Asisten AI bisa menulis rumus dengan cepat. Perlakukan hasilnya seperti pekerjaan staf baru: minta penjelasan, uji dengan baris yang jawabannya sudah kamu tahu, dan cek kasus tepi seperti data kosong. Jangan menempel data pelanggan atau keuangan ke layanan yang belum kamu pahami aturan penyimpanannya; cek kebijakan yang terbaru.

### Urutan membangun laporan

Ketika menghadapi laporan baru, urutan berikut mengurangi kerja ulang:

1. Tulis pertanyaannya dalam satu kalimat, lengkap dengan periode. "Berapa tagihan tempo yang sudah lewat per 28 Februari, per pelanggan?"
2. Periksa apakah datanya memuat jawabannya. Kalau tidak ada tabel pembayaran, pertanyaan di atas belum bisa dijawab dengan jujur.
3. Hitung satu baris dengan kalkulator sebagai patokan.
4. Tulis rumusnya, cocokkan dengan patokan, baru salin ke seluruh baris.
5. Rekonsiliasi total ke sumber lain.
6. Tulis di bawah laporan apa yang belum tercakup.

Saat rumus tidak memberi hasil yang diharapkan, jangan menulis ulang semuanya. Kurangi syaratnya satu per satu. SUMIFS dengan tiga syarat yang menghasilkan nol bisa diuji dengan satu syarat dulu, lalu dua. Syarat yang membuat hasil mendadak nol adalah tersangkanya. Di Excel, menu Formulas lalu Evaluate Formula memperlihatkan hitungan langkah demi langkah. Menyorot sebagian rumus di bilah rumus lalu menekan F9 juga menampilkan hasil bagian itu; tekan Esc sesudahnya, bukan Enter, supaya rumus tidak berubah menjadi angka.

Dua penyebab nol yang paling sering adalah tanggal yang tersimpan sebagai teks dan nama yang memuat spasi tambahan. Uji dengan `=ISNUMBER(B2)` untuk tanggal dan `=LEN(C2)` untuk menghitung panjang teks. Kalau "Eceran" terbaca tujuh karakter, ada satu karakter yang tidak terlihat.

Terakhir, beri setiap laporan judul yang memuat periode dan tanggal laporannya, misalnya dengan menggabungkan teks dan TEXT. Cetakan tanpa tanggal cepat menjadi sumber salah paham, karena orang tidak tahu apakah angka yang dipegangnya masih berlaku.

## Studi Kasus: Laporan Jumat Sore

Kasus ini fiktif.

Pak Hasan ingin setiap Jumat sore tahu tiga hal: berapa penjualan minggu ini, siapa yang harus ditagih, dan bahan apa yang harus dipesan. Selama ini ia bertanya ke dua karyawan dan mengandalkan ingatan. Dina diminta membuat laporan yang bisa diisi karyawan.

Rancangan Dina:

- Lembar Input: tanggal laporan, tempo hari, batas persetujuan, batas minimum stok per bahan.
- Lembar Jual dan Bayar: satu baris per kejadian, kode dipilih dari daftar.
- Lembar Stok: saldo awal, masuk, keluar, dan stok per bahan dengan SUMIFS.
- Lembar Output: penjualan tujuh hari terakhir, daftar tagihan lewat tempo, bahan yang berstatus PESAN, serta status pengecekan.

Rumus penjualan tujuh hari:

```
=SUMIFS(tblJual[Nilai], tblJual[Tanggal], ">="&(inp_tgl_lap-6), tblJual[Tanggal], "<="&inp_tgl_lap)
```

Pada data latihan dengan tanggal laporan 29/01/2027, rentangnya 23 sampai 29 Januari, mencakup transaksi 10, 11, dan 12, total 12.600.000.

Minggu pertama, angka stok lilin aroma menunjukkan hasil negatif. Ternyata karyawan mencatat pengiriman tetapi lupa mencatat produksi. Dina tidak menutupi angka negatif itu dengan MAX(0, ...). Ia menambahkan pengecekan "stok negatif" dan menjadikan pencatatan produksi bagian dari rutinitas harian. Error itu justru memperlihatkan lubang proses.

Pertanyaan diskusi:

1. Mengapa tanggal laporan dijadikan input, bukan TODAY()?
2. Apa risiko kalau batas minimum stok diisi sekali lalu tidak pernah ditinjau?
3. Bagaimana kamu memastikan karyawan mau mengisi? Pikirkan jumlah kolom, waktu yang dibutuhkan, dan manfaat yang mereka rasakan sendiri.

Jawaban pertanyaan ketiga sering menentukan hidup matinya sebuah model. Lima kolom yang diisi setiap hari mengalahkan lima belas kolom yang diisi kalau sempat.

## Kesalahan Umum

- **Rentang SUMIFS berbeda ukuran.** Semua rentang harus sama panjang.
- **Syarat teks tidak konsisten.** "Tunai", "tunai " (dengan spasi), dan "cash" dibaca berbeda, kecuali huruf besar kecil yang memang diabaikan. Pakai data validation.
- **Lupa $ saat menyalin XLOOKUP dengan alamat biasa.** Rentang pencarian bergeser dan sebagian baris gagal.
- **Harga sejarah dihitung ulang** dengan daftar harga terbaru.
- **Tanggal berupa teks**, sehingga SUMIFS periode mengembalikan nol.
- **TODAY() untuk laporan yang harus bisa diulang.**
- **Bunga tahunan dipakai per bulan** pada PMT.
- **Investasi awal dimasukkan ke dalam NPV.**
- **Menganggap hasil fungsi sebagai keputusan.** NPV positif berdasarkan tebakan tetaplah tebakan.
- **IF bertingkat panjang** padahal tabel acuan lebih jelas.

## Rangkuman

- XLOOKUP menghubungkan transaksi ke daftar induk; siapkan penanganan kode yang tidak ada dan cegah kode dobel.
- Harga yang sudah ditagihkan adalah fakta sejarah, jangan dihitung ulang.
- SUMIFS, COUNTIFS, dan AVERAGEIFS merangkum dengan banyak syarat; selalu rekonsiliasi terhadap total.
- IF, AND, OR, dan IFS menerjemahkan kebijakan menjadi rumus. Batasnya adalah input.
- Tanggal adalah angka. Pakai tanggal laporan sebagai input.
- Fungsi keuangan menuntut satuan waktu dan tanda yang konsisten. NPV Excel dimulai dari periode 1.
- Rumus yang bisa diperiksa orang lain lebih berharga daripada rumus yang pendek dan cerdik.

## Glosarium

| Istilah | Arti |
|---|---|
| XLOOKUP | Mencari nilai dan mengambil hasil dari kolom lain |
| SUMIFS | Menjumlahkan dengan beberapa syarat |
| Master data | Daftar induk yang menjadi acuan |
| Rata-rata tertimbang | Rata-rata yang memperhitungkan bobot seperti volume |
| Jatuh tempo | Tanggal paling lambat pembayaran |
| Umur piutang | Lama tagihan belum dibayar atau lewat jatuh tempo |
| PMT | Pembayaran tetap per periode |
| IPMT, PPMT | Bagian bunga dan pokok dari cicilan |
| FV, PV | Nilai masa depan dan nilai sekarang |
| NPV | Nilai sekarang bersih dari arus kas |
| IRR | Tingkat diskonto yang membuat NPV nol |
| Bunga flat | Bunga dihitung dari pokok awal sepanjang tenor |

## Soal Latihan

Gunakan data di 2.1. Kunci ada di bab-02-kunci.md. Semua angka adalah angka ilustrasi.

### Bagian A: Konsep

1. Mengapa transaksi menyimpan kode produk dan bukan hanya nama bebas?
2. Apa risiko mengubah harga di daftar induk terhadap transaksi lama?
3. Jelaskan arti mode cocok -1 pada XLOOKUP dan beri satu pemakaian.
4. Mengapa urutan syarat penting pada IFS?
5. Mengapa `=NPV(r, investasi_dan_arus)` memberi hasil yang salah jika investasi dilakukan hari ini?
6. Apa beda bunga flat dan bunga atas sisa pokok?

### Bagian B: Hitungan dan penerapan

**B1.** Tulis rumus dan hasil untuk: (a) total nilai penjualan lilin warna (LW) secara tunai; (b) jumlah transaksi Eceran; (c) penjualan tanggal 16 sampai 31 Januari.

**B2.** Berapa laba kotor dan margin kalau harga LP naik menjadi 33.000 dan volume tetap? Berapa total laba kotor baru?

**B3.** Dengan tabel diskon di 2.2, hitung nilai setelah diskon untuk transaksi 1, 5, dan 7.

**B4.** Dengan tempo 30 hari dan tanggal laporan 15 Februari 2027, serta belum ada pembayaran, nota mana yang sudah lewat jatuh tempo, berapa hari, dan berapa totalnya?

**B5.** Pinjaman Rp 12.000.000, 12% per tahun atas sisa pokok, 12 bulan. Tulis rumus cicilan, hitung bunga bulan pertama, dan jelaskan mengapa total bunga lebih kecil dari 1.440.000. (Cicilan per bulan sekitar Rp 1.066.185.)

**B6.** Arus kas: hari ini -10.000.000, lalu +4.000.000 tiap akhir tahun selama 3 tahun. Diskonto 10%. Tulis rumus dan hitung NPV.

**B7.** Tulis satu rumus status untuk stok di B2 dan batas minimum di C2: "HABIS" jika stok nol atau kurang, "PESAN" jika di bawah minimum, selain itu "AMAN".

### Bagian C: Kasus

**C1. Tagihan Hotel Melati.** Pada data latihan, Hotel Melati membeli tempo dua kali. Pada 28 Februari belum membayar, dan meminta pesanan baru Rp 7.000.000 secara tempo. Buat aturan persetujuan, tulis dalam kalimat lalu rumus, dan jelaskan apa yang akan kamu lakukan sebagai penerus yang menjaga hubungan.

**C2. Studio Kanvas.** Studio Kanvas (fiktif) menagih proyek Rp 90.000.000 dalam tiga termin: 30% di awal, 40% di tengah, 30% saat selesai. Proyek dimulai 1 Maret 2027, termin kedua 60 hari sesudahnya, termin ketiga 120 hari sesudahnya, masing-masing dibayar 14 hari setelah ditagih. Tentukan nilai dan tanggal perkiraan kas masuk, rancang kolom tabelnya, dan sebutkan rumus untuk mengetahui kas masuk per bulan.

## Tugas Lapangan: Tabel Penjualan yang Hidup

1. Buat daftar induk produk dan pelanggan untuk usahamu, masing-masing dengan kode.
2. Catat penjualan nyata selama minimal dua minggu dalam satu baris per kejadian. Jika belum memungkinkan, simulasikan dan beri label "angka ilustrasi".
3. Tambahkan XLOOKUP, kolom nilai, dan jatuh tempo.
4. Buat ringkasan per produk dan per pelanggan dengan SUMIFS, lengkap dengan rekonsiliasi terhadap catatan kas atau nota.
5. Tulis satu halaman: apa yang baru kamu ketahui, apa yang tidak bisa dijawab, dan data apa yang perlu dicatat berikutnya.

> Data pelanggan dan penjualan keluarga bersifat sensitif. Batasi akses dan samarkan nama kalau mengirimnya untuk dinilai.

## Bacaan Lanjutan

- Wayne L. Winston, *Microsoft Excel Data Analysis and Business Modeling*.
- Stephen G. Powell dan Kenneth R. Baker, *Management Science: The Art of Modeling with Spreadsheets*.

Di bab berikutnya, data penjualan seperti yang kamu buat di sini akan dirangkum dengan PivotTable dan divisualisasikan dengan grafik yang tepat.
