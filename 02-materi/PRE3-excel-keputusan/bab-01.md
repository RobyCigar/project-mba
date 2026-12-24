# Bab 1. Desain Model yang Sehat

> PRE3 Excel untuk Keputusan. Bab pembuka. Kamu tidak perlu mahir Excel. Yang dibutuhkan adalah satu aplikasi spreadsheet (Excel, Google Sheets, atau LibreOffice Calc) dan kemauan membangun ulang contoh dengan tanganmu sendiri.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan beda antara spreadsheet sebagai catatan, sebagai kalkulator, dan sebagai model keputusan.
2. Memisahkan input, proses, dan output dalam satu file yang bisa dipahami orang lain.
3. Menerapkan konvensi penamaan untuk file, lembar (sheet), kolom, dan named range secara konsisten.
4. Memakai referensi relatif, absolut, dan campuran dengan sengaja.
5. Memasang pengecekan error dan rekonsiliasi yang memberi tahu kamu kalau model rusak.
6. Mengaudit spreadsheet buatan orang lain, termasuk buatanmu sendiri enam bulan lalu.

Ukuran keberhasilannya sederhana. Berikan filemu kepada orang yang belum pernah melihatnya. Kalau dalam sepuluh menit ia bisa mengganti harga jual, membaca laba yang baru, dan tahu apakah hasilnya bisa dipercaya, desainmu sudah sehat.

## Cara Belajar Bab Ini

Bab ini cukup untuk sekitar satu minggu dengan ritme 8 sampai 10 jam. Baca 1.1 sampai 1.3, lalu bangun model laba lilin di 1.4 dari lembar kosong. Jangan menyalin angka hasil; ketik rumusnya dan cocokkan. Setelah itu baru baca pengecekan error dan audit, lalu pasang pengecekan itu ke modelmu.

Sebagai lulusan Sistem Informasi, kamu mungkin merasa rumus adalah bagian yang mudah. Itu benar, dan di situlah jebakannya. Orang yang cepat membuat rumus sering juga cepat membuat file yang hanya bisa dipahami pembuatnya. Anggap bab ini sebagai rekayasa perangkat lunak untuk lembar kerja: struktur, penamaan, pengujian, dan serah terima.

Contoh rumus di buku ini memakai koma sebagai pemisah argumen. Jika pengaturan wilayah komputermu memakai format Indonesia, Excel atau Google Sheets mungkin meminta titik koma. Jadi `=IF(A1>0,1,0)` bisa ditulis `=IF(A1>0;1;0)`.

## 1.1 Spreadsheet sebagai Alat Keputusan

Sebuah spreadsheet bisa dipakai untuk tiga pekerjaan yang berbeda, dan masing-masing menuntut mutu yang berbeda.

| Pemakaian | Contoh | Pertanyaan yang dijawab | Risiko kalau salah |
|---|---|---|---|
| Catatan (daftar) | Buku penjualan harian | Apa yang terjadi? | Data hilang atau dobel |
| Kalkulator sekali pakai | Hitung ongkos satu pesanan | Berapa angkanya sekarang? | Satu keputusan keliru |
| Model | Simulasi laba bulanan | Apa yang terjadi kalau kita ubah sesuatu? | Keliru berulang, dipercaya banyak orang |

**Model** adalah gambaran yang disederhanakan tentang cara sebuah sistem bekerja, ditulis dalam bentuk hubungan antarangka. Model laba lilin tidak memuat seluruh pabrik. Ia hanya memuat hal yang menentukan jawaban: harga, biaya, volume, dan beban tetap. Memilih apa yang dimasukkan dan apa yang dibuang adalah keputusan desain yang paling penting, dan Excel tidak akan membuatkannya untukmu.

### Mulai dari keputusan, bukan dari data

Sebelum membuka file baru, tulis tiga kalimat di kertas:

1. Keputusan apa yang akan dibantu? Misalnya, "apakah pesanan 500 lusin dengan harga khusus layak diterima".
2. Siapa yang memutuskan, dan seberapa sering? Misalnya, pemilik, setiap ada pesanan besar.
3. Angka apa yang akan membuat keputusan berubah? Misalnya, tambahan laba dan kas yang harus dikeluarkan sebelum dibayar.

Kalimat ketiga adalah daftar keluaranmu. Dari keluaran, kamu mundur ke hitungan, lalu ke input yang dibutuhkan. Urutan ini mencegah kebiasaan memasukkan semua data yang tersedia lalu berharap ada jawaban yang muncul.

### Mengapa kesalahan spreadsheet berbahaya

Program yang salah biasanya gagal dengan berisik. Spreadsheet yang salah sering menampilkan angka yang rapi dan tampak masuk akal. Beberapa kejadian nyata memberi gambaran.

Pada 2013, peneliti Thomas Herndon, Michael Ash, dan Robert Pollin menunjukkan bahwa hitungan dalam makalah terkenal Carmen Reinhart dan Kenneth Rogoff tentang utang pemerintah dan pertumbuhan memuat, di antara masalah lain, kesalahan rentang rumus yang membuat beberapa negara tidak ikut dirata-rata. Penulisnya mengakui kesalahan pengodean tersebut, walau tetap berbeda pendapat soal kesimpulan besarnya.

Pada 2012, JPMorgan mengalami kerugian perdagangan besar yang dikenal sebagai kasus "London Whale". Laporan internal bank itu antara lain menyebut model risiko yang dijalankan lewat spreadsheet dengan salin-tempel manual, serta sebuah rumus yang membagi dengan jumlah padahal seharusnya dengan rata-rata.

Pada 2020, otoritas kesehatan Inggris (Public Health England) terlambat memasukkan ribuan hasil tes COVID-19 positif ke sistem pelacakan kontak, sebagian karena file format Excel lama memiliki batas jumlah baris dan data yang melampauinya terpotong.

Tiga kejadian, tiga jenis kegagalan: rentang yang salah, proses manual yang rapuh, dan batas alat yang tidak diperiksa. Tidak ada yang membutuhkan rumus canggih untuk dicegah. Yang dibutuhkan adalah desain dan pengecekan.

### Seberapa rinci model perlu dibuat

Godaan setelah membaca tentang risiko adalah membuat model yang memuat segalanya. Model yang terlalu rinci punya dua biaya: waktu untuk mengisinya, dan lebih banyak tempat untuk salah. Uji sederhana untuk tiap tambahan: "Kalau angka ini berubah cukup besar, apakah keputusannya ikut berubah?" Kalau tidak, gabungkan atau buang.

Contohnya, untuk memutuskan pesanan 500 lusin, harga bahan utama perlu dipisah karena besar dan sering berubah. Biaya lem label bisa digabung ke dalam "bahan penolong". Sebaliknya, kalau keputusanmu adalah mengganti jenis lem, rincian itulah yang dibutuhkan. Tingkat rinci mengikuti pertanyaan.

Sesuaikan juga mutu dengan taruhan. Hitungan sekali pakai untuk pesanan kecil tidak perlu lembar Panduan. Model yang menentukan harga semua produk selama setahun perlu pengecekan, pemilik, dan orang kedua yang meninjau. Sebelum membangun, tanyakan berapa rupiah yang dipertaruhkan dan berapa kali file ini akan dipakai ulang.

Mulailah dengan sketsa di kertas: kotak input, panah ke hitungan, panah ke keluaran. Kalau sketsanya tidak bisa kamu jelaskan kepada ayahmu atau rekan setim dalam dua menit, file-nya tidak akan lebih jelas.

## 1.2 Pemisahan Input, Proses, dan Output

Prinsip inti bab ini satu kalimat: **setiap angka dimasukkan di satu tempat saja, dihitung di tempat lain, dan ditampilkan di tempat lain lagi.**

- **Input** adalah angka yang diketik manusia atau diimpor dari luar: harga, biaya, volume, tanggal.
- **Proses** (sering disebut kalkulasi) adalah rumus yang mengubah input menjadi angka antara dan hasil.
- **Output** adalah tampilan untuk pengambil keputusan: ringkasan, tabel, grafik.

Orang sistem informasi mengenal pola ini sebagai pemisahan data, logika, dan presentasi. Manfaatnya sama: bisa mengubah satu lapisan tanpa merusak lapisan lain.

### Angka yang ditanam di dalam rumus

Lawan utama prinsip ini adalah **hardcode**, yaitu angka yang diketik langsung di dalam rumus. Contoh:

```
=B5*40000-B5*24000-8500000
```

Rumus ini benar pada hari dibuat. Masalahnya muncul kemudian. Apa arti 40000? Harga jual lilin yang mana? Kalau harga naik, di berapa sel angka itu harus diganti? Bagaimana kalau satu sel terlewat?

Versi yang sehat menunjuk ke sel input:

```
=Input!C4*(Input!C3-Input!C8)-Input!C9
```

Lebih baik lagi dengan nama (dibahas di 1.3):

```
=inp_volume*(inp_harga-hit_biaya_variabel)-hit_biaya_tetap
```

Tidak semua angka dalam rumus adalah dosa. Konstanta yang tidak akan pernah berubah dan jelas artinya, seperti 12 untuk jumlah bulan dalam setahun atau 100 untuk mengubah ke persen, boleh ditulis langsung. Aturan praktisnya: kalau angka itu bisa berubah karena keputusan, negosiasi, atau peraturan, ia harus menjadi input. Tarif pajak misalnya harus menjadi input berlabel, dengan catatan "cek aturan terbaru".

### Susunan lembar yang disarankan

Untuk model kecil, lima lembar sudah cukup.

| Lembar | Isi | Siapa yang mengubah |
|---|---|---|
| Panduan | Tujuan, cara pakai, daftar sumber, riwayat perubahan | Pembuat model |
| Input | Semua asumsi dengan satuan dan sumber | Pemakai |
| Data | Transaksi mentah, satu baris satu kejadian | Pencatat |
| Hitung | Rumus antara dan hasil | Tidak diubah pemakai |
| Output | Ringkasan untuk keputusan dan status pengecekan | Tidak diubah pemakai |

Pengecekan bisa ditaruh di lembar tersendiri bernama Cek kalau jumlahnya banyak. Model yang sangat kecil boleh berada di satu lembar, asalkan tiga area dipisahkan secara jelas: input di atas, hitungan di tengah, output di bawah atau di samping.

Arah alur sebaiknya satu: Input dan Data mengalir ke Hitung, Hitung mengalir ke Output. Kalau sel Input mengambil nilai dari Output, kamu mulai membuat jalur melingkar yang sulit ditelusuri.

### Tanda visual

Warna membantu pemakai tahu sel mana yang boleh disentuh. Konvensi yang umum dipakai di pemodelan keuangan:

| Jenis sel | Tanda yang disarankan |
|---|---|
| Input yang diketik | Huruf biru, latar kuning muda |
| Rumus | Huruf hitam, latar putih |
| Tautan ke lembar lain | Huruf hijau (opsional) |
| Pengecekan | Latar hijau jika lolos, merah jika gagal |

Pilihan warnanya tidak sakral. Yang penting konsisten dan dijelaskan di lembar Panduan. Jangan mengandalkan warna saja untuk menyampaikan arti; tulis juga kata "INPUT" atau "OK" supaya orang yang sulit membedakan warna, dan hasil cetak hitam putih, tetap terbaca.

### Setiap input punya empat keterangan

Sebuah angka tanpa keterangan hampir tidak berguna. Di lembar Input, sediakan kolom berikut:

| Nama | Nilai | Satuan | Sumber dan tanggal |
|---|---|---|---|
| Harga jual | 40.000 | Rp per lusin | Daftar harga, ditetapkan pemilik (ilustrasi) |
| Bahan baku | 15.000 | Rp per lusin | Perkiraan dari nota pembelian (ilustrasi) |

Satuan mencegah kesalahan klasik seperti mengalikan harga per lusin dengan jumlah batang. Sumber memberi tahu pembaca seberapa boleh ia percaya. "Perkiraan Pak Hasan, belum diukur" adalah keterangan yang jujur dan berharga, karena menunjukkan apa yang harus diukur berikutnya.

## 1.3 Konvensi Penamaan dan Struktur Data

Nama yang baik adalah dokumentasi yang tidak bisa terpisah dari modelnya.

### Nama file

Pakai pola yang bisa diurutkan dan tidak ambigu:

```
PJ_model-laba_2027-01-31_v03.xlsx
```

Bagiannya: entitas, isi, tanggal (tahun-bulan-hari supaya urut), dan versi. Hindari nama seperti "final", "final revisi", atau "final benar". Kalau filenya ada di penyimpanan awan yang menyimpan riwayat versi, manfaatkan riwayat itu, tetapi tetap catat perubahan penting di lembar Panduan. Riwayat versi memberi tahu *apa* yang berubah, bukan *mengapa*.

### Nama lembar

Singkat, tanpa spasi kalau bisa, dan menunjukkan fungsi: `Panduan`, `Input`, `Data_Jual`, `Hitung`, `Output`, `Cek`. Nama tanpa spasi membuat rumus antarlembar lebih bersih, karena `Data_Jual!A2` tidak perlu tanda kutip seperti `'Data Jual'!A2`.

### Named range

**Named range** adalah nama yang kamu berikan ke sel atau rentang. Di Excel, cara tercepat adalah memilih sel lalu mengetik nama di kotak nama di kiri atas bilah rumus, atau lewat menu Formulas lalu Name Manager. Di Google Sheets ada menu Data lalu Named ranges.

Konvensi sederhana dengan awalan:

| Awalan | Arti | Contoh |
|---|---|---|
| inp_ | Input | inp_harga, inp_volume, inp_upah |
| hit_ | Hasil antara | hit_biaya_variabel, hit_kontribusi |
| out_ | Hasil utama | out_laba, out_margin |
| cek_ | Hasil pengecekan | cek_total_penjualan |

Jangan menamai semua sel. Namai input dan hasil penting. Terlalu banyak nama sama membingungkannya dengan tidak ada nama.

### Struktur data: satu baris satu kejadian

Data mentah sebaiknya berbentuk tabel rata. Aturannya:

- Satu baris mewakili satu kejadian, misalnya satu baris nota penjualan untuk satu produk.
- Satu kolom memuat satu jenis informasi dengan satu satuan.
- Baris pertama adalah judul kolom yang unik.
- Tidak ada baris kosong, sel gabung (merge), atau baris subtotal di tengah data.
- Tanggal ditulis sebagai tanggal, bukan teks. Angka ditulis sebagai angka, bukan "Rp 40.000 " yang diketik manual.

Bandingkan dua bentuk ini. Bentuk pertama enak dilihat tetapi susah diolah:

| Pelanggan | Januari minggu 1 | Januari minggu 2 |
|---|---|---|
| Agen Cahaya | 300 lusin putih | 400 putih |

Bentuk kedua sedikit membosankan tetapi bisa dijumlahkan, disaring, dan dirangkum:

| Tanggal | Pelanggan | Kode produk | Lusin | Harga per lusin | Cara bayar |
|---|---|---|---|---|---|
| 04/01/2027 | Agen Cahaya | LP | 300 | 30000 | Tempo |
| 15/01/2027 | Agen Cahaya | LP | 400 | 30000 | Tunai |

Di Excel, jadikan data seperti ini sebagai **Table** (tombol pintas Ctrl+T, atau Cmd+T di Mac). Table memperluas rentang secara otomatis ketika baris bertambah, sehingga rumus tidak diam-diam meninggalkan data baru. Kamu juga bisa menulis rumus yang terbaca, misalnya `=SUM(tblJual[Nilai])`.

### Kode, bukan nama bebas

"Lilin putih", "lilin Putih", dan "putih polos" bagi komputer adalah tiga benda berbeda. Buat daftar induk (master) produk dan pelanggan dengan kode pendek, lalu pakai **data validation** supaya kolom kode hanya bisa diisi dari daftar. Di Excel: Data, Data Validation, pilih List. Ini mencegah kesalahan di sumbernya, jauh lebih murah daripada membereskannya kemudian.

### Data mentah jangan disentuh

Kalau data berasal dari ekspor bank, marketplace, atau aplikasi kasir, simpan apa adanya di lembar tersendiri. Semua pembersihan dilakukan di kolom bantu atau lembar berikutnya. Saat impor bulan depan, kamu cukup menempel data baru di bawahnya dan rumus pembersih bekerja sendiri. Kalau kamu membetulkan data mentah langsung di selnya, jejak aslinya hilang, dan tidak ada yang bisa membuktikan mana yang salah: sumbernya atau perbaikanmu. Koreksi yang perlu dilakukan, misalnya nota dibatalkan, dicatat sebagai baris pembalik dengan jumlah negatif dan keterangan, bukan dengan menghapus baris lama. Cara ini sama dengan jurnal koreksi di akuntansi.

### Referensi relatif, absolut, dan campuran

Waktu rumus disalin, referensi bisa ikut bergeser atau tetap.

| Penulisan | Nama | Saat disalin |
|---|---|---|
| B2 | relatif | baris dan kolom bergeser |
| $B$2 | absolut | tetap |
| B$2 | campuran | kolom bergeser, baris tetap |
| $B2 | campuran | kolom tetap, baris bergeser |

Contoh: tabel harga setelah diskon, dengan harga di kolom A (A3 ke bawah) dan persentase diskon di baris 2 (B2 ke kanan). Di B3 tulis:

```
=$A3*(1-B$2)
```

Satu rumus ini bisa disalin ke seluruh tabel. Kalau kamu lupa tanda $, sebagian sel akan mengambil angka yang salah dan sering tidak menampilkan error sama sekali. Tombol F4 (di Mac biasanya Cmd+T) memutar jenis referensi saat mengetik rumus.

Prinsip pendukungnya: **satu rumus per baris atau kolom**. Kalau di satu kolom hitungan ada 40 baris, keempat puluh rumusnya harus berpola sama. Kalau ada satu baris yang harus diperlakukan beda, jangan diam-diam menimpa rumusnya; buat kolom penyesuaian terpisah berisi angka dan alasannya.

## 1.4 Contoh Terpandu: Model Laba Bulanan Lilin

> Semua angka di bagian ini **angka ilustrasi**, terpisah dari data baku Pelita Jaya di C01. Angkanya bukan data usahamu dan bukan harga pasar.

Dina, penerus di Pabrik Lilin Pelita Jaya (fiktif), ingin menjawab satu pertanyaan: "Dengan harga sekarang, berapa laba sebulan, dan berapa lusin minimal supaya tidak rugi?"

### Langkah 1: lembar Input

| Baris | Kolom A: nama | Kolom B: nilai | Kolom C: satuan |
|---|---|---|---|
| 2 | Harga jual | 40.000 | Rp per lusin |
| 3 | Volume terjual | 1.000 | lusin per bulan |
| 4 | Bahan baku | 15.000 | Rp per lusin |
| 5 | Upah borongan | 6.000 | Rp per lusin |
| 6 | Kemasan | 3.000 | Rp per lusin |
| 7 | Gaji tetap | 4.000.000 | Rp per bulan |
| 8 | Sewa | 1.000.000 | Rp per bulan |
| 9 | Penyusutan | 1.000.000 | Rp per bulan |
| 10 | Listrik (dianggap tetap) | 2.500.000 | Rp per bulan |

Beri nama untuk B2 sampai B10: inp_harga, inp_volume, inp_bahan, inp_upah, inp_kemasan, inp_gaji, inp_sewa, inp_susut, inp_listrik.

Perhatikan label "Listrik (dianggap tetap)". Kenyataannya, listrik atau bahan bakar untuk melelehkan lilin mungkin naik mengikuti produksi. Itu asumsi penyederhanaan, dan asumsi harus ditulis supaya bisa diperdebatkan.

### Langkah 2: lembar Hitung

| Baris | Nama | Rumus | Hasil |
|---|---|---|---|
| 2 | Biaya variabel per lusin | =inp_bahan+inp_upah+inp_kemasan | 24.000 |
| 3 | Kontribusi per lusin | =inp_harga-hit_biaya_variabel | 16.000 |
| 4 | Pendapatan | =inp_harga*inp_volume | 40.000.000 |
| 5 | Total biaya variabel | =hit_biaya_variabel*inp_volume | 24.000.000 |
| 6 | Total kontribusi | =hit_pendapatan-hit_total_variabel | 16.000.000 |
| 7 | Biaya tetap | =inp_gaji+inp_sewa+inp_susut+inp_listrik | 8.500.000 |
| 8 | Laba usaha | =hit_total_kontribusi-hit_biaya_tetap | 7.500.000 |
| 9 | Margin laba | =hit_laba/hit_pendapatan | 18,75% |
| 10 | Titik impas (lusin) | =ROUNDUP(hit_biaya_tetap/hit_kontribusi,0) | 532 |

**Kontribusi** adalah harga dikurangi biaya variabel: uang dari tiap lusin yang tersedia untuk menutup biaya tetap, lalu menjadi laba. Titik impas 8.500.000 dibagi 16.000 adalah 531,25 lusin, dibulatkan ke atas menjadi 532 karena kamu tidak bisa menjual seperempat lusin untuk menutup sisanya. Konsep titik impas sudah diperkenalkan di PRE1, dan dibahas lebih dalam di C02.

### Langkah 3: lembar Output

Output hanya memuat yang dibutuhkan untuk keputusan, ditulis dengan bahasa manusia:

| Indikator | Nilai |
|---|---|
| Laba usaha per bulan | Rp 7.500.000 |
| Margin laba | 18,75% |
| Titik impas | 532 lusin |
| Jarak di atas titik impas | 468 lusin |
| Status pengecekan | SEMUA OK |

Tambahkan satu kalimat kesimpulan di bawahnya: "Pada asumsi ini usaha masih untung selama penjualan di atas 532 lusin; volume bisa turun sekitar 46,8% sebelum rugi." Kalimat itu bisa disusun dengan rumus:

```
="Impas pada "&TEXT(hit_impas,"0")&" lusin per bulan"
```

### Langkah 4: coba ubah

Ganti inp_bahan menjadi 17.000. Kontribusi turun menjadi 14.000, laba menjadi 5.500.000, dan titik impas naik menjadi 608 lusin. Kamu hanya mengubah satu sel, dan semua hasil mengikuti. Kalau ada angka di Output yang tidak bergerak padahal seharusnya bergerak, hampir pasti ada hardcode di suatu tempat. Ini uji paling murah yang bisa kamu lakukan. Cara mencoba banyak asumsi sekaligus secara sistematis dibahas di bab 4.

### Apa yang tidak dijawab model ini

Model ini tidak memberi tahu kapan uang masuk. Penjualan tempo bisa membuat laba positif sementara kas menipis. Model ini juga tidak membedakan produk, tidak menghitung pajak (cek aturan terbaru), dan menganggap semua yang diproduksi terjual. Menulis batas model di lembar Panduan bukan tanda kelemahan. Itu yang membuat orang tahu kapan tidak boleh memakainya.

### Menambah dimensi waktu

Model satu bulan menjawab "apakah menguntungkan". Pemilik juga bertanya "kapan uangnya ada". Untuk itu, susun waktu ke samping: satu kolom per bulan, satu baris per besaran. Aturan desainnya tiga:

1. Urutan baris sama di semua bulan.
2. Rumus di kolom Februari disalin ke Maret tanpa diubah.
3. Asumsi yang berbeda tiap bulan, seperti volume, punya baris input sendiri.

Misalkan volume Januari 1.000 lusin, Februari 900, dan Maret 1.200. Input lain seperti di atas. Ditambah dua asumsi: 60% penjualan dibayar tunai pada bulan yang sama dan 40% dibayar bulan berikutnya (input inp_porsi_tunai), serta kas awal Rp 10.000.000 (inp_kas_awal). Anggap tidak ada tagihan dari Desember, semua biaya variabel dibayar pada bulan produksi, dan produksi sama dengan penjualan.

Di Hitung, kolom B, C, dan D mewakili Januari sampai Maret. Baris pendapatan di baris 3, kas masuk di baris 6. Untuk Februari:

```
=C3*inp_porsi_tunai + B3*(1-inp_porsi_tunai)
```

Untuk Januari tidak ada bulan sebelumnya, jadi sisakan satu kolom "saldo awal" berisi piutang lama (nol pada contoh) agar rumusnya tetap seragam. Kas keluar adalah biaya variabel ditambah biaya tetap **tanpa penyusutan** (Rp 7.500.000), karena penyusutan tidak mengeluarkan uang.

| Pos (Rp juta) | Januari | Februari | Maret |
|---|---|---|---|
| Volume (lusin) | 1.000 | 900 | 1.200 |
| Pendapatan | 40,0 | 36,0 | 48,0 |
| Laba usaha | 7,5 | 5,9 | 10,7 |
| Kas masuk | 24,0 | 37,6 | 43,2 |
| Kas keluar | 31,5 | 29,1 | 36,3 |
| Kas bersih | -7,5 | 8,5 | 6,9 |
| Saldo kas akhir | 2,5 | 11,0 | 17,9 |

Januari labanya Rp 7.500.000 tetapi kas turun Rp 7.500.000. Saldo kas tinggal Rp 2.500.000. Kalau kas awalnya hanya Rp 5.000.000, usaha kehabisan uang di bulan pertama walaupun untung. Pengecekan yang wajib ada di model seperti ini:

```
=IF(MIN(hit_saldo_kas)<inp_kas_minimum,"KAS KURANG","OK")
```

Perhatikan juga piutang akhir Maret sebesar 40% dari Rp 48.000.000, yaitu Rp 19.200.000. Total pendapatan tiga bulan (Rp 124.000.000) harus sama dengan total kas masuk (Rp 104.800.000) ditambah piutang akhir (Rp 19.200.000). Itu rekonsiliasi yang menangkap rumus bergeser.

### Jangan campur satuan waktu dan satuan barang

Kesalahan yang paling sering di model usaha produksi bukan rumus yang rumit, melainkan satuan. Harga per lusin dikalikan jumlah batang menghasilkan angka dua belas kali terlalu besar. Gaji per minggu dijumlahkan dengan sewa per bulan menghasilkan biaya yang tidak berarti apa-apa. Pencegahannya:

- Tentukan satu satuan dasar per besaran, misalnya lusin untuk barang dan bulan untuk waktu.
- Kalau sumber data memakai satuan lain, konversi sekali di Hitung, dengan faktor yang berlabel (inp_isi_lusin = 12).
- Tulis satuan di judul kolom: "Berat (kg)", bukan "Berat".

Minggu kerja tidak sama dengan seperempat bulan. Kalau upah dibayar mingguan, ada bulan dengan empat dan ada bulan dengan lima hari bayar. Laba bisa dihitung per bulan secara rata, tetapi kas harus mengikuti tanggal bayar.

## 1.5 Pengecekan Error dan Rekonsiliasi

Model yang sehat tidak mengandalkan ketelitian mata. Ia memeriksa dirinya sendiri.

### Jenis error bawaan

| Kode | Arti umum | Penyebab yang sering |
|---|---|---|
| #DIV/0! | Membagi dengan nol | Volume atau penyebut kosong |
| #REF! | Referensi hilang | Baris atau kolom yang dirujuk dihapus |
| #VALUE! | Jenis data salah | Teks dipakai dalam hitungan |
| #NAME? | Nama tidak dikenal | Salah ketik fungsi atau nama range |
| #N/A | Data tidak ditemukan | Kode tidak ada di daftar induk |
| #NUM! | Angka tidak bisa dihitung | Argumen fungsi keuangan tidak masuk akal |

Error yang tampil sebenarnya teman. Yang berbahaya adalah kesalahan yang diam: angka salah yang tampak normal.

### Jangan menyembunyikan error

Fungsi IFERROR mengganti error dengan nilai pilihanmu. Godaannya adalah membungkus semua rumus seperti ini:

```
=IFERROR(B5/B6,0)
```

Kalau B6 kosong karena data belum masuk, hasilnya 0, dan pembaca mengira margin memang nol. Lebih baik menyatakan kondisi yang kamu antisipasi:

```
=IF(B6=0,"belum ada data",B5/B6)
```

Dengan cara ini, error lain yang tidak kamu antisipasi tetap muncul dan bisa diperbaiki.

### Empat keluarga pengecekan

**Pertama, validitas input.** Apakah nilainya masuk akal?

```
=IF(AND(ISNUMBER(inp_harga),inp_harga>0),"OK","CEK harga")
=IF(inp_harga>hit_biaya_variabel,"OK","CEK: harga di bawah biaya variabel")
```

**Kedua, kelengkapan.** Apakah ada baris yang belum lengkap? Misalnya, menghitung baris yang punya tanggal tetapi tidak punya kode produk:

```
=COUNTIFS(Data_Jual!A2:A500,"<>",Data_Jual!C2:C500,"")
```

Hasil yang diharapkan 0.

**Ketiga, rekonsiliasi.** Angka yang sama dihitung dengan dua jalan berbeda harus sama. Ini pengecekan paling kuat. Contoh: total penjualan dari tabel transaksi harus sama dengan jumlah penjualan tunai dan tempo, dan harus sama dengan catatan di buku penjualan.

```
=IF(ABS(SUM(tblJual[Nilai])-(hit_tunai+hit_tempo))<1,"OK","SELISIH")
```

Pemakaian ABS dengan toleransi 1 rupiah berguna karena hitungan desimal di komputer bisa menyisakan selisih yang sangat kecil.

**Keempat, keseimbangan akuntansi.** Kalau modelmu memuat neraca, aset harus sama dengan liabilitas ditambah ekuitas. Pada data baku Pelita Jaya per 31 Januari 2027 (angka ilustrasi dari C01): aset 177.700.000, liabilitas 61.500.000, ekuitas 116.200.000. Pengecekannya:

```
=IF(ABS(aset-(liabilitas+ekuitas))<1,"OK","TIDAK SEIMBANG")
```

### Satu saklar utama

Kumpulkan semua hasil cek di satu tempat, lalu buat satu status ringkas:

```
=IF(COUNTIF(Cek!B2:B20,"OK")=COUNTA(Cek!A2:A20),"SEMUA OK","ADA MASALAH: lihat lembar Cek")
```

Kolom A berisi nama pengecekan, kolom B hasilnya. Tampilkan status ini di bagian atas Output. Pemilik tidak perlu tahu cara kerja pengecekan. Cukup tahu bahwa kalau bukan "SEMUA OK", angkanya jangan dipakai dulu.

### Uji dengan angka ekstrem

Sebelum menyerahkan model, lakukan uji coba seperti menguji aplikasi:

1. Volume = 0. Laba harus sama dengan minus biaya tetap (-8.500.000 pada contoh).
2. Volume = titik impas 532. Laba harus sedikit di atas nol (532 x 16.000 - 8.500.000 = 12.000).
3. Harga = biaya variabel. Model harus menandai masalah, bukan menampilkan titik impas aneh.
4. Input diisi teks. Pengecekan harus menyala.
5. Volume digandakan. Pendapatan dan biaya variabel berlipat dua, biaya tetap tidak.

Kalau hasil uji sudah bisa kamu tebak sebelum menekan Enter, kamu memahami modelmu.

### Contoh: mencari kesalahan yang diam

Lembar berikut tampak rapi. Coba temukan masalahnya sebelum membaca penjelasan (angka ilustrasi).

| Sel | Isi | Tampil |
|---|---|---|
| A2:A5 | Produk LP, LW, LA, LK | |
| B2:B5 | Penjualan: 10.000.000, 8.000.000, 6.000.000, 4.000.000 | |
| B6 | =SUM(B2:B4) | 24.000.000 |
| C6 | 28.000.000 (diketik, "dari buku") | 28.000.000 |
| D6 | =IFERROR(B6/C7,1) | 100% "cocok" |

Ada tiga kesalahan yang saling menutupi. Rumus di B6 berhenti di baris 4 sehingga produk LK yang baru ditambahkan tidak ikut. Sel D6 membagi dengan C7 yang kosong, bukan C6. IFERROR mengganti error pembagian nol dengan 1, sehingga tampil "100% cocok". Pemilik yang melihatnya akan tenang, padahal ada Rp 4.000.000 yang tidak terhitung.

Perbaikannya: jadikan data sebagai Table supaya total ikut meluas, buang IFERROR, dan tulis pengecekan sebagai selisih rupiah yang terlihat:

```
=C6-SUM(B2:B5)
```

Hasil yang diharapkan 0. Menampilkan besar selisih lebih berguna daripada hanya "OK" atau "SALAH", karena angka selisih sering menunjuk penyebabnya. Selisih persis sebesar satu transaksi biasanya berarti baris terlewat atau dobel. Selisih yang habis dibagi 9 sering muncul dari angka yang tertukar digitnya, misalnya 54.000 diketik 45.000.

### Siapa yang menindaklanjuti

Pengecekan yang menyala tetapi tidak ditindaklanjuti sama dengan tidak ada. Untuk tiap pengecekan, tulis di lembar Cek: apa artinya kalau gagal, siapa yang memeriksa, dan batas waktunya. Kamu sudah terbiasa mendelegasikan, jadi perlakukan ini seperti pembagian tugas biasa. Contoh: "Selisih kas: karyawan pencatat memeriksa hari itu juga, Dina meninjau setiap Jumat."

## 1.6 Mengaudit, Melindungi, dan Menyerahkan Model

### Cara mengaudit spreadsheet orang lain

Kamu akan sering mewarisi file. Jangan langsung memperbaiki. Lakukan urutan ini:

1. Simpan salinan asli, jangan diubah.
2. Catat semua lembar, termasuk yang disembunyikan (klik kanan pada tab, pilih Unhide).
3. Temukan output yang dipakai untuk keputusan, lalu telusuri ke belakang.
4. Gunakan Trace Precedents dan Trace Dependents di menu Formulas untuk melihat aliran.
5. Tampilkan rumus dengan Ctrl dan tombol aksen grave (`) supaya hardcode di tengah kolom rumus terlihat.
6. Gunakan Go To Special (Ctrl+G lalu Special) untuk menyorot semua sel Constants di area yang seharusnya berisi rumus.
7. Cocokkan satu atau dua hasil dengan hitungan manual.
8. Tulis temuan dalam daftar: lokasi sel, masalah, dampak, usulan.

Perhatikan juga tautan ke file lain (external links). Tautan ke file di komputer orang lain adalah sumber angka basi yang umum.

### Melindungi tanpa mengunci pengetahuan

Fitur proteksi lembar mencegah rumus tertimpa tanpa sengaja. Caranya: buka kunci sel input (Format Cells, Protection, hilangkan centang Locked), lalu aktifkan Protect Sheet. Ingat bahwa proteksi lembar bukan pengaman data rahasia; ia hanya pagar terhadap kecelakaan. Untuk data sensitif seperti gaji dan utang keluarga, atur siapa yang punya akses ke file itu sendiri.

Simpan kata sandi di tempat yang juga bisa diakses penerus yang sah. Model yang hanya bisa dibuka satu orang mengulang masalah lama: ilmu yang terkunci di satu kepala.

### Lembar Panduan

Isinya cukup setengah halaman:

- Tujuan model dan keputusan yang dibantu.
- Cara memakai: sel mana diisi, seberapa sering, dari sumber apa.
- Arti warna dan status.
- Asumsi penting dan batasan.
- Pemilik model (satu nama) dan cadangannya.
- Riwayat perubahan: tanggal, siapa, apa, mengapa.

Karena kamu terbiasa mendelegasikan, pikirkan peran dengan jelas. Siapa mengisi data harian? Siapa memeriksa status cek tiap minggu? Siapa boleh mengubah rumus? Tanpa jawaban itu, file bagus akan rusak dalam beberapa bulan.

### Kapan Excel bukan alat yang tepat

Spreadsheet unggul untuk model, analisis, dan pencatatan kecil. Ia mulai rapuh ketika banyak orang menulis bersamaan, data tumbuh ratusan ribu baris, butuh jejak audit per transaksi, atau kesalahan berdampak besar. Pada titik itu, aplikasi akuntansi, basis data, atau sistem khusus lebih layak. Sebagai orang SI kamu mungkin tergoda membangun aplikasi sejak awal. Tahan dulu. Spreadsheet yang dipakai dan dipahami lebih berguna daripada aplikasi yang belum selesai, dan ia membantumu menemukan kebutuhan yang sebenarnya.

### Desain untuk orang yang mengisi

Model yang dipakai sendiri boleh sedikit kasar. Model yang diisi orang lain harus dirancang seperti formulir. Karyawan pabrik mungkin mengisi dari ponsel, sambil berdiri, dengan tangan yang baru memegang lilin. Pertimbangkan:

- Minta hanya data yang benar-benar dipakai. Setiap kolom tambahan menurunkan peluang data terisi.
- Pakai daftar pilihan untuk kode, bukan ketikan.
- Isi otomatis apa yang bisa dihitung, misalnya nama produk dan nilai.
- Beri satu baris contoh di Panduan.
- Sediakan kolom "catatan" untuk kejadian yang tidak muat, supaya orang tidak memaksakan angka ke kolom yang salah.

Lakukan uji lapangan selama seminggu sebelum menganggap desain selesai. Lihat baris mana yang kosong dan tanyakan alasannya tanpa menyalahkan. Kolom yang selalu kosong biasanya menandakan bahwa informasinya tidak tersedia pada saat pengisian, bukan bahwa orangnya malas.

### Mencatat asumsi dan tingkat keyakinan

Di bisnis keluarga, banyak input berasal dari ingatan. Tambahkan kolom "keyakinan" (tinggi, sedang, rendah) di lembar Input, seperti pada tugas neraca awal di C01. Lalu prioritaskan pengukuran pada input yang keyakinannya rendah **dan** berpengaruh besar terhadap hasil. Pada model laba lilin, biaya bahan yang keliru Rp 1.000 per lusin menggeser laba Rp 1.000.000 per bulan pada volume 1.000 lusin. Sewa yang keliru Rp 100.000 hanya menggeser Rp 100.000. Jadi waktumu lebih berharga untuk menimbang dan mencatat bahan daripada memperdebatkan sewa. Cara mengukur pengaruh ini secara sistematis ada di bab 4.

Untuk takaran dan proses yang masih dipegang ayahmu, lembar Input bisa menjadi tempat pertama ilmu itu tertulis. Catat angkanya, tanggalnya, dan siapa yang menyebutkannya. Lalu cocokkan dengan timbangan.

### Uji serah terima

Sebelum model dianggap jadi, lakukan uji serah terima. Berikan file kepada satu orang lain tanpa penjelasan lisan, lalu minta ia melakukan empat hal sambil kamu diam dan mencatat:

1. Menjelaskan dengan kalimatnya sendiri keputusan apa yang dibantu file ini.
2. Menaikkan biaya bahan Rp 1.000 per lusin dan menyebutkan laba barunya.
3. Menemukan dari mana angka harga jual berasal dan kapan terakhir diperbarui.
4. Menjelaskan apa yang akan ia lakukan kalau status pengecekan tidak "SEMUA OK".

Setiap pertanyaan balik darinya adalah temuan. Perbaikannya hampir selalu di file: judul yang lebih jelas, satuan yang ditulis, atau satu baris petunjuk. Menambah penjelasan lisan tidak menyelesaikan apa pun, karena penjelasan itu tidak ikut terkirim bersama file.

Daftar periksa singkat untuk diulang setiap kali model berubah:

| Butir | Sudah? |
|---|---|
| Tidak ada angka yang bisa berubah tertanam di rumus | |
| Setiap input punya satuan, sumber, dan tanggal | |
| Data mentah tidak diedit langsung | |
| Semua pengecekan lolos dan status tampil di Output | |
| Uji angka ekstrem diulang | |
| Riwayat perubahan diperbarui | |
| Salinan cadangan tersimpan di tempat lain | |

Butir cadangan sering dianggap sepele sampai laptop rusak. Simpan setidaknya satu salinan di luar komputer utama, dengan akses terbatas pada orang yang memang berhak.

## Studi Kasus: File "Harga Lilin" Peninggalan Sepupu

Kasus ini fiktif, dengan angka ilustrasi.

Dina menemukan file bernama `harga lilin FIX 2.xlsx` yang dibuat sepupunya dua tahun lalu. Pak Hasan masih memakainya untuk menentukan harga pesanan besar. Isinya satu lembar. Kolom A nama produk, kolom B "modal", kolom C "harga jual". Rumus di C2 adalah `=B2*1,3`, di C3 `=B3*1,3`, tetapi C4 berisi angka 42.000 yang diketik, dan C5 berisi `=B5*1,25+1000`. Kolom B seluruhnya angka ketikan tanpa keterangan. Di bawah daftar ada subtotal, lalu daftar produk lain dimulai lagi.

Saat harga parafin naik, Pak Hasan bilang sudah "menyesuaikan". Dina memeriksa dan menemukan sebagian angka modal sudah diubah, sebagian belum. Untuk satu produk, modal yang tercatat Rp 30.000 per lusin, sementara hitungan Dina dari nota terbaru menunjukkan Rp 34.000 (keduanya angka ilustrasi). Dengan harga di file Rp 39.000, usaha mengira untung Rp 9.000 per lusin padahal hanya Rp 5.000. Pada pesanan 800 lusin, selisih harapan itu Rp 3.200.000.

Pertanyaan untuk dipikirkan sebelum membaca lanjutannya:

1. Sebutkan minimal lima masalah desain.
2. Mana yang paling mendesak, dan mengapa?
3. Bagaimana kamu membicarakannya tanpa membuat sepupu atau ayah merasa diserang?

Satu jalan yang masuk akal: Dina tidak membongkar file lama di depan ayahnya. Ia membuat salinan, lalu bertanya, "Ayah, angka modal ini dihitung dari apa saja?" Jawabannya menjadi daftar komponen biaya. Ia membangun lembar Input dengan komponen itu, satu rumus markup yang sama untuk semua produk, dan kolom penyesuaian dengan alasan tertulis untuk produk yang memang diberi harga khusus. Ternyata C4 yang diketik 42.000 adalah harga langganan lama yang disepakati lisan. Informasi itu penting, dan versi baru menyimpannya sebagai pengecualian bernama, bukan angka misterius.

Pelajarannya: hardcode sering menyimpan keputusan bisnis yang nyata. Menghapusnya tanpa bertanya berarti membuang pengetahuan. Tugasmu memindahkannya ke tempat yang terlihat.

Perhatikan juga soal istilah. Rumus `=B2*1,3` adalah **markup** 30% dari modal, bukan margin 30%. Margin dari harga jualnya sekitar 23,1%. Kolom di versi baru harus berlabel jelas, dan PRE1 bab 1 sudah membahas perbedaannya.

## Kesalahan Umum

- **Menanam angka dalam rumus.** Perbaikan: pindahkan ke lembar Input dan beri satuan.
- **Satu lembar untuk semua hal.** Data, hitungan, dan ringkasan bercampur sehingga menambah baris merusak total.
- **Merge cell di area data.** Mengganggu sortir, filter, dan rumus. Gunakan Center Across Selection kalau hanya ingin judul di tengah.
- **Menimpa rumus dengan angka "sementara".** Sementara itu biasanya menjadi permanen.
- **IFERROR di mana-mana.** Menyembunyikan masalah, bukan menyelesaikannya.
- **Tanpa rekonsiliasi.** Total terlihat rapi tetapi tidak pernah dibandingkan dengan sumber lain.
- **Rentang tidak diperluas.** SUM berhenti di baris 100 padahal data sudah 130. Pakai Table.
- **Format menipu.** Angka 0,1875 ditampilkan "19%" lalu dipakai ulang dengan diketik 19%. Selalu rujuk selnya, bukan mengetik ulang tampilannya.
- **Terlalu rumit.** Rumus sepanjang tiga baris sulit diperiksa. Pecah menjadi langkah-langkah.
- **Tidak ada pemilik model.** Semua orang mengubah, tidak ada yang bertanggung jawab.

## Rangkuman

- Model adalah alat keputusan. Mulai dari keputusan dan keluaran, baru mundur ke input.
- Pisahkan input, proses, dan output. Setiap angka yang bisa berubah diketik satu kali dengan satuan dan sumbernya.
- Penamaan konsisten untuk file, lembar, range, dan kode data membuat model bisa dibaca orang lain.
- Data mentah berbentuk tabel rata: satu baris satu kejadian.
- Pengecekan validitas, kelengkapan, rekonsiliasi, dan keseimbangan memberi peringatan dini. Jangan menyembunyikan error.
- Audit dimulai dari salinan, ditelusuri dari output ke belakang, dan temuan dicatat.
- File yang baik punya panduan, pemilik, cadangan, dan batasan yang tertulis.

## Glosarium

| Istilah | Arti |
|---|---|
| Model | Gambaran sederhana hubungan antarangka untuk membantu keputusan |
| Input | Angka atau data yang diketik atau diimpor |
| Output | Hasil yang ditampilkan untuk pengambil keputusan |
| Hardcode | Angka yang ditanam langsung di dalam rumus |
| Named range | Nama untuk sel atau rentang |
| Table | Rentang data terstruktur yang meluas otomatis |
| Data validation | Pembatas isian sel |
| Referensi absolut | Referensi yang tetap saat rumus disalin, ditandai $ |
| Rekonsiliasi | Mencocokkan angka dari dua sumber atau dua jalur hitung |
| Kontribusi | Harga jual dikurangi biaya variabel per unit |
| Master data | Daftar induk seperti produk dan pelanggan |
| Audit spreadsheet | Pemeriksaan sistematis struktur dan rumus |

## Soal Latihan

Kerjakan tanpa membuka kunci (bab-01-kunci.md). Semua angka adalah angka ilustrasi.

### Bagian A: Konsep

1. Apa beda spreadsheet sebagai catatan, kalkulator, dan model?
2. Mengapa desain model dimulai dari keputusan, bukan dari data yang tersedia?
3. Kapan angka di dalam rumus masih bisa diterima? Beri satu contoh yang boleh dan satu yang tidak.
4. Sebutkan empat keterangan yang sebaiknya menyertai setiap input.
5. Mengapa `=IFERROR(x,0)` bisa berbahaya?
6. Jelaskan beda B$2 dan $B2.
7. Sebutkan tiga ciri data yang berbentuk tabel rata.
8. Mengapa rekonsiliasi lebih kuat daripada memeriksa rumus satu per satu dengan mata?

### Bagian B: Hitungan dan penerapan

**B1.** Dengan model di 1.4, hitung laba dan titik impas kalau harga menjadi 38.000 dan volume 1.100 lusin. Semua input lain tetap.

**B2.** Masih dengan input awal, berapa harga jual minimum supaya laba usaha Rp 10.000.000 pada volume 1.000 lusin?

**B3.** Tabel diskon: harga di A3:A5 adalah 30.000, 40.000, 60.000. Diskon di B2:D2 adalah 5%, 10%, 15%. Tulis satu rumus di B3 yang bisa disalin ke B3:D5, lalu hitung isi D5.

**B4.** Pesanan khusus 500 lusin ditawar Rp 30.000 per lusin di luar 1.000 lusin penjualan biasa. Biaya variabel 24.000, dan biaya tetap tidak berubah. Berapa laba bulan itu kalau diterima? Sebutkan dua hal yang tidak ditangkap hitungan ini.

**B5.** Rancang tiga rumus pengecekan untuk tabel penjualan dengan kolom Tanggal (A), Kode (C), Lusin (D), dan Harga (E), baris 2 sampai 500.

### Bagian C: Kasus

**C1. "Angkanya beda dengan uang di laci."** Ringkasan di spreadsheet sebuah usaha lilin fiktif menunjukkan penjualan tunai bulan ini Rp 45.000.000, tetapi setoran ke bank ditambah kas fisik yang berasal dari penjualan hanya Rp 42.600.000. Tabel transaksi punya baris subtotal di tengah, dan rumus total memakai rentang tetap. Susun langkah pemeriksaan, sebutkan minimal empat kemungkinan penyebab (termasuk yang bukan kesalahan file), dan usulkan perbaikan desain.

**C2. Studio Kanvas.** Studio Kanvas (fiktif), software company kecil, menghitung harga proyek dengan rumus `=hari_kerja*1500000+5000000` di puluhan sel. Rancang ulang strukturnya: input apa saja, di lembar mana, pengecekan apa, dan siapa yang boleh mengubah.

## Tugas Lapangan: Model Pertama untuk Usahamu

1. Pilih satu keputusan nyata di pabrik lilin atau software company-mu, misalnya menerima pesanan besar atau menentukan harga proyek.
2. Tulis tiga kalimat keputusan seperti di 1.1.
3. Bangun model dengan lembar Panduan, Input, Hitung, dan Output. Isi dengan angka nyata jika sudah ada catatannya. Kalau belum, beri label "angka ilustrasi" atau "perkiraan".
4. Pasang minimal tiga pengecekan dan satu status utama.
5. Minta satu orang mencoba mengubah satu input tanpa bantuanmu. Catat di mana ia bingung.
6. Perbaiki, lalu kirim file (boleh disamarkan) beserta catatan uji itu kepada Claude sebagai dosen.

> Kalau memakai angka usaha keluarga, bicarakan dulu dengan ayahmu. Jelaskan bahwa tujuannya membantu dan belajar. Simpan file dengan akses terbatas.

## Bacaan Lanjutan

- Stephen G. Powell dan Kenneth R. Baker, *Management Science: The Art of Modeling with Spreadsheets*. Kuat pada cara berpikir dan merancang model.
- Wayne L. Winston, *Microsoft Excel Data Analysis and Business Modeling*. Banyak contoh penerapan.

Di bab berikutnya kamu akan mempelajari fungsi yang membuat model benar-benar bekerja: pencarian data, penjumlahan bersyarat, logika, tanggal, dan fungsi keuangan.
