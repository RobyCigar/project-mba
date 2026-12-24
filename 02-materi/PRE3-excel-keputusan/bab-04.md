# Bab 4. Analisis Skenario dan Sensitivitas

> PRE3 Excel untuk Keputusan. Bab ini membangun di atas pemisahan input, proses, dan output (bab 1) serta fungsi dasar (bab 2). Titik impas sudah diperkenalkan di PRE1 bab 2, dan di sini dipakai ulang di dalam model. Semua angka adalah ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membangun model laba sederhana yang siap diuji, dengan semua asumsi terkumpul di satu tempat.
2. Memakai Goal Seek untuk mencari nilai input yang menghasilkan target tertentu.
3. Membuat data table satu variabel dan dua variabel.
4. Mengukur variabel mana yang paling memengaruhi hasil dan menggambarnya sebagai grafik tornado.
5. Menyusun skenario pesimis, dasar, dan optimis yang masuk akal dan konsisten.
6. Membedakan sensitivitas, skenario, dan probabilitas.
7. Menyampaikan hasil analisis dalam bentuk keputusan, batas aman, dan pemicu tindakan.

Ukuran keberhasilannya: saat ditanya "kalau parafin naik, kita masih untung tidak?", kamu tidak menjawab "tergantung", melainkan "masih, selama biaya bahan per pak di bawah sekian, dan kalau melewati angka itu kita lakukan ini".

## Cara Belajar Bab Ini

Sediakan sekitar satu minggu. Bangun model pada bagian 4.2 di lembar kosong dengan alamat sel yang sama persis, supaya semua rumus sesudahnya bisa diketik apa adanya. Kerjakan tiap alat, lalu cocokkan hasil. Setelah cocok, ganti angkanya dan tebak dulu arah perubahan sebelum menekan Enter. Menebak lalu memeriksa adalah cara tercepat membangun intuisi tentang model.

## 4.1 Mengapa Satu Angka Tidak Cukup

Model yang hanya menghasilkan satu angka, misalnya "laba bulan depan Rp 23,2 juta", memberi kesan pasti yang tidak pernah ada. Harga bahan bisa berubah, volume bisa turun, pelanggan bisa menunda. Angka tunggal menjawab pertanyaan "berapa laba kalau semua asumsi tepat". Pengambil keputusan perlu jawaban atas pertanyaan lain:

- Seberapa salah asumsi boleh terjadi sebelum kita rugi?
- Asumsi mana yang paling berbahaya kalau meleset?
- Apa yang kita lakukan kalau kondisi buruk benar-benar datang?

Tiga alat di bab ini menjawab pertanyaan itu dengan cara berbeda.

| Alat | Pertanyaan | Yang diubah |
|---|---|---|
| Goal Seek | Input harus berapa supaya hasilnya sekian? | Satu input, dicari mundur |
| Data table | Bagaimana hasil berubah untuk banyak nilai input? | Satu atau dua input |
| Skenario | Bagaimana hasil pada beberapa gambaran masa depan? | Banyak input sekaligus |

**Analisis sensitivitas** adalah mengukur seberapa peka hasil terhadap perubahan input, biasanya satu per satu dengan yang lain ditahan tetap. **Analisis skenario** adalah menguji sekumpulan asumsi yang berubah bersamaan dan menceritakan satu keadaan yang masuk akal.

Tidak satu pun alat ini meramal masa depan. Mereka memperlihatkan konsekuensi dari asumsi. Kalau asumsinya asal, hasilnya juga asal, hanya tampil lebih rapi.

## 4.2 Model Dasar Pelita Jaya

### Penyederhanaan yang dipakai

Data baku C01 untuk Januari 2027 mencatat penjualan Rp 75.000.000, harga pokok penjualan Rp 43.000.000, gaji administrasi dan penjualan Rp 4.000.000, sewa Rp 1.000.000, penyusutan Rp 1.000.000, listrik Rp 2.500.000, bunga Rp 300.000, dan laba bersih Rp 23.200.000 (tanpa pajak).

Untuk menguji asumsi, kita perlu memecahnya menjadi volume dan biaya per unit. Pemecahan berikut adalah **ilustrasi terpisah**:

- Volume dinyatakan sebagai 5.000 pak setara, berharga rata-rata Rp 15.000. Ini penyederhanaan bauran produk menjadi satu "produk rata-rata", bukan rincian per produk seperti di bab 3.
- Harga pokok Rp 8.600 per pak, terdiri dari bahan Rp 6.900 dan upah produksi Rp 1.700.
- Bahan dan upah dianggap **biaya variabel** (variable cost), yaitu biaya yang totalnya naik turun mengikuti volume.
- Gaji administrasi, sewa, penyusutan, listrik, dan bunga dianggap **biaya tetap** (fixed cost) sebesar Rp 8.800.000 sebulan.

Asumsi upah dan listrik patut dipertanyakan di usaha nyata. Upah karyawan tetap tidak turun saat pesanan turun, dan listrik sebagian mengikuti produksi. Perlakuan biaya yang lebih teliti dipelajari di C02. Yang penting sekarang, asumsinya ditulis terang sehingga bisa dibantah.

### Susunan lembar kerja

Buat satu lembar bernama Model. Sel input diberi warna berbeda, sesuai kebiasaan di bab 1.

| Sel | Label (kolom A) | Isi (kolom B) |
|---|---|---|
| B3 | Volume (pak per bulan) | 5000 |
| B4 | Harga rata-rata per pak | 15000 |
| B5 | Biaya bahan per pak | 6900 |
| B6 | Upah produksi per pak | 1700 |
| B7 | Biaya tetap per bulan | 8800000 |
| B10 | Penjualan | =B3*B4 |
| B11 | Biaya variabel total | =B3*(B5+B6) |
| B12 | Margin kontribusi total | =B10-B11 |
| B13 | Biaya tetap | =B7 |
| B14 | Laba bersih | =B12-B13 |
| B16 | Margin kontribusi per pak | =B4-B5-B6 |
| B17 | Titik impas (pak) | =B13/B16 |
| B18 | Margin pengaman | =(B3-B17)/B3 |

Hasil yang harus muncul: penjualan 75.000.000, biaya variabel 43.000.000, margin kontribusi 32.000.000, laba 23.200.000, margin kontribusi per pak 6.400, titik impas 1.375 pak, dan margin pengaman 72,5%.

**Margin kontribusi** (contribution margin) adalah harga dikurangi biaya variabel, yaitu sumbangan tiap pak untuk menutup biaya tetap lalu menjadi laba. **Titik impas** (break-even point) adalah volume saat laba nol. **Margin pengaman** (margin of safety) adalah seberapa jauh volume bisa turun sebelum sampai titik impas.

Margin pengaman 72,5% terlihat sangat nyaman. Ingat bahwa ini angka karangan, dan ia sangat bergantung pada klasifikasi biaya. Kalau upah diperlakukan sebagai biaya tetap dan ada pengeluaran yang belum tercatat, misalnya upah keluarga yang tidak dibayar, gambarnya bisa jauh berbeda.

### Syarat model agar bisa diuji

1. Setiap asumsi hanya ditulis sekali, di sel input.
2. Tidak ada angka yang ditanam di dalam rumus. Rumus =B3*(6900+1700) akan membuat analisis bahan tidak berpengaruh apa-apa tanpa ada pesan error.
3. Input terhubung ke hasil lewat rantai rumus. Kalau satu mata rantai berupa angka ketikan, pengujian putus di situ.
4. Uji dengan nilai ekstrem. Volume 0 harus menghasilkan laba minus 8.800.000. Harga sama dengan biaya variabel harus menghasilkan laba minus biaya tetap.

Poin keempat adalah cara murah menemukan rumus salah sebelum hasilnya dipercaya.

### Membaca model sebelum menguji

Sebelum memakai alat apa pun, baca modelnya dengan tangan. Dari tiap pak terjual seharga Rp 15.000, sebanyak Rp 8.600 langsung keluar untuk bahan dan upah, dan Rp 6.400 tersisa. Dari sisa itu, 1.375 pak pertama setiap bulan dipakai menutup biaya tetap Rp 8.800.000. Setelah itu, setiap pak tambahan menambah laba Rp 6.400, selama biaya tetap tidak ikut naik.

Cara membaca ini memberi dugaan yang bisa diperiksa nanti:

- Tambahan 100 pak seharusnya menambah laba Rp 640.000.
- Kenaikan harga Rp 100 pada 5.000 pak seharusnya menambah laba Rp 500.000.
- Kenaikan biaya tetap Rp 1.000.000 seharusnya mengurangi laba persis Rp 1.000.000.

Ubah input, cocokkan, lalu kembalikan. Kalau hasilnya tidak sesuai dugaan, cari sebabnya sebelum melanjutkan.

Kenali juga batas berlakunya. Biaya tetap hanya tetap dalam rentang tertentu. Kalau volume melampaui kemampuan peralatan, kamu mungkin perlu cetakan baru, shift tambahan, atau tempat lebih besar, dan biaya tetap melompat. Model lurus seperti ini masuk akal untuk perubahan di sekitar keadaan sekarang, dan makin meragukan untuk volume dua atau tiga kali lipat. Catat batas itu di lembar model, misalnya "berlaku untuk 3.000 sampai 6.000 pak, angka ilustrasi", lalu pasang pemeriksaan:

```
=IF(OR(B3<3000, B3>6000), "Di luar rentang model", "OK")
```

## 4.3 Goal Seek: Menghitung Mundur

### Cara kerja

**Goal Seek** mencari nilai satu input yang membuat satu sel rumus mencapai target. Letaknya di Data, What-If Analysis, Goal Seek. Ada tiga isian:

- **Set cell**: sel hasil yang berisi rumus, misalnya B14.
- **To value**: angka target, diketik langsung.
- **By changing cell**: satu sel input berisi angka, misalnya B3.

Catat nilai asli sebelum menjalankannya. Goal Seek menimpa sel input. Pilih Cancel untuk mengembalikan, atau salin lembar dulu.

### Pertanyaan 1: volume untuk laba Rp 30 juta

Set cell B14, To value 30000000, By changing B3. Hasilnya 6.062,5 pak. Karena pak tidak bisa setengah, bulatkan ke atas menjadi 6.063.

Bisa diperiksa dengan tangan:

```
Volume = (Laba target + Biaya tetap) / Margin kontribusi per pak
Volume = (30.000.000 + 8.800.000) / 6.400 = 6.062,5 pak
```

Kalau rumus tertutupnya semudah ini, rumus lebih baik daripada Goal Seek, karena ia ikut berubah otomatis. Goal Seek berguna terutama saat hubungannya panjang dan sulit dibalik.

Angka 6.063 pak membuka pertanyaan berikutnya: apakah kapasitas cetak dan tenaga kerja cukup untuk 21% lebih banyak dari sekarang? Model ini tidak tahu. Kapasitas dibahas di matkul operasi, dan optimasi dengan kendala ada di bab 5.

### Pertanyaan 2: harga saat bahan naik 15%

Ubah B5 menjadi 7.935 (yaitu 6.900 dikali 1,15). Laba turun menjadi 18.025.000. Sekarang jalankan Goal Seek: Set cell B14, To value 23200000, By changing B4. Hasilnya Rp 16.035 per pak.

Artinya untuk mempertahankan laba pada volume yang sama, harga perlu naik Rp 1.035 atau 6,9%. Perhatikan syarat "pada volume yang sama". Kalau kenaikan harga membuat pembeli berkurang, jawaban itu belum cukup. Kita kembali ke sini di bagian 4.6.

### Pertanyaan 3: batas biaya bahan

Berapa biaya bahan per pak yang membuat laba nol? Kembalikan B5 ke 6.900, lalu Goal Seek B14 menjadi 0 dengan mengubah B5. Hasilnya Rp 11.540. Biaya bahan boleh naik sekitar 67% sebelum usaha impas, dengan asumsi lain tetap.

Ini disebut **nilai ambang** (breakeven value) suatu input. Ia sering lebih berguna daripada ramalan. Kamu tidak perlu tahu harga parafin tahun depan untuk mengatakan "selama biaya bahan per pak di bawah Rp 11.540, kita tidak rugi". Untuk keputusan, batas seperti "di bawah Rp 9.000 laba masih di atas Rp 12 juta" bisa lebih relevan daripada batas rugi.

### Keterbatasan Goal Seek

- Hanya satu input yang diubah.
- Mencari dengan coba-coba berulang, sehingga hasilnya bisa sedikit meleset dari target, misalnya 29.999.999,99.
- Bisa gagal bila tidak ada jawaban, atau bila hubungan tidak mulus, misalnya ada IF bertingkat.
- Hasilnya angka mati. Kalau asumsi lain berubah, harus dijalankan ulang. Simpan hasil beserta asumsinya.

## 4.4 Data Table Satu Variabel

### Gagasannya

**Data table** adalah fitur yang menghitung ulang model untuk sederet nilai input dan menuliskan hasilnya dalam tabel. Ini berbeda dari Excel Table di bab 3. Namanya mirip, fungsinya lain.

### Langkah: biaya bahan terhadap laba

1. Di D3 sampai D8, ketik 6000, 6500, 6900, 7500, 8000, 9000.
2. Di E2, ketik =B14.
3. Blok D2 sampai E8.
4. Pilih Data, What-If Analysis, Data Table.
5. Kosongkan Row input cell. Isi Column input cell dengan B5. Tekan OK.

| Biaya bahan per pak | Laba bersih |
|---|---|
| 6.000 | 27.700.000 |
| 6.500 | 25.200.000 |
| 6.900 | 23.200.000 |
| 7.500 | 20.200.000 |
| 8.000 | 17.700.000 |
| 9.000 | 12.700.000 |

Setiap kenaikan Rp 100 pada biaya bahan mengurangi laba Rp 500.000, karena volumenya 5.000 pak. Hubungan ini bisa langsung dipakai dalam percakapan dengan supplier: selisih harga Rp 200 per pak setara Rp 1 juta sebulan.

Untuk melihat beberapa hasil sekaligus, tambahkan =B17 di F2, lalu blok D2 sampai F8 sebelum membuat data table. Kamu akan melihat laba dan titik impas berdampingan.

### Hal teknis yang sering membuat bingung

- Sel input yang dirujuk **harus berada di lembar yang sama** dengan data table. Karena itu tabel ini diletakkan di lembar Model, atau input dipindahkan.
- Isi tabel berupa rumus khusus TABLE yang tidak bisa diedit per sel. Untuk menghapus, blok seluruh hasilnya.
- Data table dihitung ulang setiap kali ada perubahan, sehingga tabel besar bisa membuat berkas lambat. Ada pengaturan perhitungan otomatis kecuali data table. Kalau pengaturan itu aktif, tekan F9 sebelum membaca hasil, atau kamu akan membaca angka basi.
- Nilai di D boleh tidak berjarak sama, dan boleh berupa rumus, asal tidak bergantung pada sel input yang sedang diuji.

Baris 6.900 harus menghasilkan 23.200.000, sama dengan model. Selalu sertakan nilai dasar di deretan uji sebagai **pemeriksaan**. Kalau tidak sama, ada yang salah.

## 4.5 Data Table Dua Variabel

Dua input yang paling sering dibicarakan bersamaan adalah harga dan volume.

1. Di H2, ketik =B14.
2. Di I2 sampai M2, ketik volume: 4000, 4500, 5000, 5500, 6000.
3. Di H3 sampai H7, ketik harga: 14000, 14500, 15000, 15500, 16000.
4. Blok H2 sampai M7.
5. Buka Data Table. Row input cell B3 (volume), Column input cell B4 (harga).

Hasil dalam juta rupiah:

| Harga \ Volume | 4.000 | 4.500 | 5.000 | 5.500 | 6.000 |
|---|---|---|---|---|---|
| 14.000 | 12,80 | 15,50 | 18,20 | 20,90 | 23,60 |
| 14.500 | 14,80 | 17,75 | 20,70 | 23,65 | 26,60 |
| 15.000 | 16,80 | 20,00 | 23,20 | 26,40 | 29,60 |
| 15.500 | 18,80 | 22,25 | 25,70 | 29,15 | 32,60 |
| 16.000 | 20,80 | 24,50 | 28,20 | 31,90 | 35,60 |

Pakai format angka kustom atau bagi hasilnya supaya tampil dalam juta, lalu beri Conditional Formatting skala warna. Ubah tampilan sel H2 dengan format kustom seperti "Harga \ Volume" bila angka di pojok mengganggu.

Cara membacanya: cari sel yang nilainya setidaknya sama dengan posisi sekarang, 23,2 juta. Harga 14.000 dengan volume 6.000 menghasilkan 23,6 juta. Harga 16.000 dengan volume 4.500 menghasilkan 24,5 juta. Dua jalan berbeda menuju laba serupa, dengan konsekuensi operasional yang sangat berbeda. Jalan pertama memproduksi 1.500 pak lebih banyak, butuh bahan, tenaga, modal kerja, dan tempat lebih banyak. Model laba tidak memperlihatkan beban itu.

Tabel ini juga tidak mengatakan kombinasi mana yang **mungkin** terjadi. Harga 16.000 dengan volume 6.000 tampak indah, tetapi menaikkan harga biasanya tidak menaikkan volume.

## 4.6 Harga dan Volume yang Saling Terkait

Sensitivitas satu per satu menganggap input berdiri sendiri. Kenyataannya harga memengaruhi volume. Ukuran kepekaan permintaan terhadap harga disebut **elastisitas harga** (price elasticity), yang dipelajari di C04. Kamu belum perlu mengetahui nilainya untuk membuat keputusan lebih baik. Balik pertanyaannya: **berapa volume yang boleh hilang** agar kenaikan harga tidak merugikan?

```
Volume impas perubahan harga = Margin kontribusi total lama / Margin kontribusi per pak baru
```

Untuk kenaikan harga 5% menjadi 15.750, margin per pak menjadi 7.150:

```
Volume = 32.000.000 / 7.150 = 4.476 pak (dibulatkan ke atas)
```

| Perubahan harga | Harga baru | Margin per pak | Volume agar laba tetap | Perubahan volume |
|---|---|---|---|---|
| Turun 5% | 14.250 | 5.650 | 5.664 | Harus naik 13,3% |
| Tetap | 15.000 | 6.400 | 5.000 | 0% |
| Naik 5% | 15.750 | 7.150 | 4.476 | Boleh turun 10,5% |
| Naik 10% | 16.500 | 7.900 | 4.051 | Boleh turun 19,0% |

Perhatikan ketidakseimbangannya. Diskon 5% menuntut tambahan volume 13,3%, padahal kenaikan 5% memberi ruang kehilangan volume 10,5%. Penyebabnya, perubahan harga langsung mengenai margin, yang besarnya hanya sebagian dari harga.

Sekarang pertanyaannya menjadi bisa dijawab orang lapangan: "Kalau kita naikkan Rp 750 per pak, apakah kita akan kehilangan lebih dari satu dari sepuluh pak?" Pak Hasan mungkin bisa menilainya berdasarkan pengalaman, dan kamu bisa mengujinya pada sebagian pelanggan lebih dulu.

Di Excel, tambahkan input "perubahan harga (%)" dan "perubahan volume (%)", lalu rumuskan harga dan volume efektif dari keduanya. Dengan begitu data table dua variabel atas dua persentase itu langsung memperlihatkan daerah untung dan daerah rugi dibanding sekarang.

### Membawa elastisitas ke dalam model

Untuk melihatnya di Excel, tambahkan dua input di blok terpisah: B22 berisi perubahan harga dalam persen (misalnya 5%), dan B23 berisi perubahan volume dalam persen (misalnya -8%). Jangan mengubah model lama. Buat hitungan pembanding di bawahnya:

```
B24  harga baru    =B4*(1+B22)
B25  volume baru   =B3*(1+B23)
B26  laba baru     =B25*(B24-B5-B6)-B7
B27  selisih laba  =B26-B14
```

Dengan kenaikan harga 5% dan volume turun 8%, harga baru 15.750, volume 4.600, laba Rp 24.090.000, dan selisihnya naik Rp 890.000.

Lalu buat data table dua variabel dengan sel pojok =B27, perubahan volume di baris atas, perubahan harga di kolom kiri, Row input cell B23, dan Column input cell B22. Hasil dalam juta rupiah:

| Harga \ Volume | -15% | -10% | -5% | 0% |
|---|---|---|---|---|
| 0% | -4,80 | -3,20 | -1,60 | 0,00 |
| +5% | -1,61 | 0,18 | 1,96 | 3,75 |
| +10% | 1,58 | 3,55 | 5,53 | 7,50 |

Beri warna merah untuk angka negatif dan hijau untuk positif. Batas antara keduanya adalah garis impas keputusan harga. Siapa pun bisa membacanya: untuk kenaikan 5%, kehilangan 10% volume masih sedikit menguntungkan, sedangkan kehilangan 15% merugikan.

Tabel ini tetap tidak memberi tahu di kotak mana kamu akan berada. Itu hanya bisa dijawab oleh pengetahuan tentang pelanggan, pengujian kecil, dan harga pesaing yang benar-benar kamu cek.

## 4.7 Mencari Variabel yang Paling Berpengaruh

### Uji ayunan yang sama

Ubah setiap input 10% ke bawah dan ke atas, satu per satu, lalu catat laba.

| Input | Laba jika input turun 10% | Laba jika input naik 10% | Rentang |
|---|---|---|---|
| Harga | 15.700.000 | 30.700.000 | 15.000.000 |
| Biaya bahan | 26.650.000 | 19.750.000 | 6.900.000 |
| Volume | 20.000.000 | 26.400.000 | 6.400.000 |
| Biaya tetap | 24.080.000 | 22.320.000 | 1.760.000 |
| Upah produksi | 24.050.000 | 22.350.000 | 1.700.000 |

Harga jauh paling berpengaruh: perubahan 10% menggeser laba sekitar 32%. Bahan dan volume berikutnya. Biaya tetap dan upah relatif kecil dalam model ini.

Implikasinya untuk perhatian manajemen: satu jam membahas harga jual dan pemakaian bahan bisa jauh lebih bernilai daripada satu jam menekan biaya listrik. Tetapi ingat bahwa harga juga menggerakkan volume (bagian 4.6), sedangkan menghemat bahan lewat takaran yang konsisten tidak.

### Grafik tornado

**Grafik tornado** adalah batang mendatar yang memperlihatkan rentang hasil untuk tiap input, diurutkan dari yang terlebar di atas sehingga bentuknya mirip pusaran.

1. Buat tabel tiga kolom: nama input, selisih laba saat input turun (hasil dikurangi 23.200.000), dan selisih saat naik.
2. Urutkan dari rentang terbesar.
3. Sisipkan Clustered Bar.
4. Pada format seri, atur Series Overlap ke 100%.
5. Pada sumbu kategori, aktifkan urutan terbalik supaya yang terbesar di atas, dan pindahkan label sumbu ke posisi Low.

Beri legenda "input turun 10%" dan "input naik 10%". Untuk biaya, arah naik menurunkan laba, sehingga warnanya muncul di sisi berlawanan dari harga. Itu benar.

### Rentang yang realistis lebih jujur daripada 10% seragam

Ayunan 10% untuk semua input enak dibandingkan, tetapi menyiratkan semua sama mungkin melesetnya. Padahal biaya sewa yang sudah dikontrak hampir tidak berubah, sedangkan volume bisa meleset 30%. Versi kedua memakai rentang yang masuk akal untuk tiap input:

| Input | Rentang uji (ilustrasi) | Laba terendah sampai tertinggi | Lebar |
|---|---|---|---|
| Volume | 3.500 sampai 6.000 | 13.600.000 sampai 29.600.000 | 16.000.000 |
| Biaya bahan | 6.500 sampai 8.500 | 15.200.000 sampai 25.200.000 | 10.000.000 |
| Harga | 14.500 sampai 15.500 | 20.700.000 sampai 25.700.000 | 5.000.000 |

Urutannya berbalik. Harga paling **peka**, tetapi karena kita yang menetapkannya dan jarang berubah drastis, volume menjadi sumber **ketidakpastian** terbesar. Dua pertanyaan itu berbeda, dan keduanya berguna. Sebutkan selalu mana yang sedang kamu jawab, dan dari mana rentangnya berasal.

## 4.8 Skenario: Beberapa Gambaran yang Utuh

### Mengapa tidak cukup satu per satu

Kalau ekonomi lesu, volume turun dan pelanggan menawar lebih keras. Kalau bahan impor mahal, pesaing juga menaikkan harga. Variabel bergerak bersama. Skenario menangkapnya dengan cerita yang konsisten.

Susun ceritanya dulu, baru angkanya:

- **Pesimis**: pesanan grosir melemah, harga harus ditekan untuk mempertahankan toko, sementara bahan naik.
- **Dasar**: keadaan berlanjut seperti Januari.
- **Optimis**: satu saluran baru berjalan, harga sedikit naik, pembelian bahan lebih besar memberi harga lebih baik.

| Input | Pesimis | Dasar | Optimis |
|---|---|---|---|
| Volume (pak) | 4.000 | 5.000 | 5.800 |
| Harga per pak | 14.500 | 15.000 | 15.500 |
| Bahan per pak | 7.900 | 6.900 | 6.600 |
| Upah per pak | 1.800 | 1.700 | 1.650 |
| Biaya tetap | 9.300.000 | 8.800.000 | 9.000.000 |
| **Penjualan** | 58.000.000 | 75.000.000 | 89.900.000 |
| **Margin kontribusi** | 19.200.000 | 32.000.000 | 42.050.000 |
| **Laba bersih** | 9.900.000 | 23.200.000 | 33.050.000 |
| **Titik impas (pak)** | 1.938 | 1.375 | 1.242 |

"Optimis" bukan khayalan terbaik, dan "pesimis" bukan kiamat. Keduanya seharusnya keadaan yang bisa kamu bayangkan benar-benar terjadi. Perhatikan juga bahwa jarak ke bawah (13,3 juta) lebih besar daripada jarak ke atas (9,85 juta). Ketidaksimetrisan seperti ini wajar dan penting disampaikan.

### Cara 1: pemilih skenario dengan INDEX

Buat lembar atau blok Skenario berisi tabel input di atas, misalnya angka pesimis di kolom I, dasar di J, optimis di K, pada baris 11 sampai 15. Buat sel pemilih di B2 berisi 1, 2, atau 3. Lalu ubah sel input model menjadi rumus:

```
B3: =INDEX(I11:K11, $B$2)
B4: =INDEX(I12:K12, $B$2)
B5: =INDEX(I13:K13, $B$2)
B6: =INDEX(I14:K14, $B$2)
B7: =INDEX(I15:K15, $B$2)
```

Ganti B2 dari 1 ke 3, dan seluruh model mengikuti. Kelebihannya terang: semua asumsi terlihat berdampingan dan bisa diperiksa. Kekurangannya, sel B3 sampai B7 kini berisi rumus, sehingga Goal Seek tidak bisa mengubahnya dan data table yang menunjuk B5 akan menimpanya sementara saat menghitung. Kalau ingin keduanya, sediakan sel penyesuaian terpisah, misalnya "tambahan biaya bahan" bernilai 0 yang dijumlahkan ke B5, lalu uji sel penyesuaian itu.

Satu data table kecil dengan nilai 1, 2, 3 dan Column input cell B2 akan menampilkan hasil ketiga skenario sekaligus.

### Cara 2: Scenario Manager

Di Data, What-If Analysis, Scenario Manager, kamu bisa menyimpan beberapa set nilai untuk sel yang sama, lalu membuat lembar ringkasan. Cocok untuk kebutuhan cepat. Kelemahannya: nilai skenario tersembunyi di dalam dialog, dan lembar ringkasan bersifat statis, tidak ikut berubah. Beri nama pada sel input (misalnya Volume, Harga) supaya ringkasannya terbaca. Untuk model yang diwariskan ke orang lain, cara 1 lebih mudah diaudit.

### Probabilitas, kalau mau, dengan hati-hati

Kalau kamu memberi peluang 25% pesimis, 50% dasar, dan 25% optimis, **nilai harapan** (expected value) labanya:

```
0,25 x 9.900.000 + 0,50 x 23.200.000 + 0,25 x 33.050.000 = 22.337.500
```

Peluang itu pendapat, bukan hasil pengukuran, jadi tulis siapa yang menetapkannya. Nilai harapan juga menyembunyikan risiko. Rata-rata 22,3 juta tidak berguna kalau pada keadaan pesimis kas tidak cukup membayar supplier. Analisis keputusan dan simulasi Monte Carlo dibahas di C05 bab 9.

### Memeriksa apakah skenario konsisten

Sebelum hasil skenario dipakai, uji ceritanya dengan beberapa pertanyaan:

1. Apakah semua angka dalam satu kolom bisa terjadi bersamaan? Volume turun tajam sambil harga naik tinggi perlu penjelasan.
2. Apakah ada kendala fisik yang dilanggar? Volume 5.800 pak hanya masuk akal kalau kapasitas sanggup.
3. Apakah skenario optimis memuat biaya untuk mencapainya? Saluran baru butuh orang, ongkos kirim, atau potongan. Di tabel di atas, biaya tetap optimis naik Rp 200.000, dan angka itu mungkin terlalu murah hati.
4. Apakah asumsi punya asal? Tulis satu kolom "dasar angka" di samping tabel.
5. Apakah ada kejadian putus yang tidak tertangkap oleh perubahan halus, misalnya supplier berhenti atau pelanggan terbesar pergi? Buat skenario tersendiri untuk itu.

Contoh untuk butir kelima: data penjualan di bab 3, yang merupakan ilustrasi terpisah dari model ini, memperlihatkan satu toko menyumbang sekitar 31% penjualan triwulan. Kalau toko sebesar itu pergi dan model ini kehilangan 31% volume, volume menjadi 3.450 pak dan laba menjadi Rp 13,3 juta. Itu lebih rendah daripada turunnya volume di skenario pesimis, sehingga layak diperlakukan sebagai risiko tersendiri. Angkanya perkiraan kasar, karena bauran produk toko tersebut belum tentu sama dengan rata-rata.

Batasi jumlah skenario. Tiga atau empat bisa diingat orang. Dua belas skenario hanya memindahkan kebingungan dari satu tempat ke tempat lain.

## 4.9 Laba Bukan Kas

Model di atas mengukur laba. Usaha berhenti karena kehabisan kas. Dari data baku C01, laba Januari Rp 23,2 juta, tetapi sebagian penjualan dilakukan tempo, ada pembelian cetakan, cicilan pokok, dan prive. Karena itu, uji juga sisi kas.

Tambahkan model kas sederhana (ilustrasi terpisah): porsi penjualan tempo 40%, dibayar bulan berikutnya. Semua biaya dibayar pada bulan berjalan, dan penyusutan Rp 1.000.000 tidak keluar sebagai uang. Pada bulan pertama pesanan naik menjadi 6.000 pak:

| Pos | 5.000 pak (stabil) | 6.000 pak (bulan pertama naik) |
|---|---|---|
| Penjualan tunai 60% | 45.000.000 | 54.000.000 |
| Pelunasan tempo bulan lalu | 30.000.000 | 30.000.000 |
| Biaya variabel | (43.000.000) | (51.600.000) |
| Biaya tetap yang dibayar tunai | (7.800.000) | (7.800.000) |
| **Arus kas bulan itu** | **24.200.000** | **24.600.000** |
| Laba bulan itu | 23.200.000 | 29.600.000 |

Penjualan naik 20% dan laba naik Rp 6,4 juta, tetapi kas bulan itu hanya naik Rp 400.000. Uangnya tertahan di piutang. Ini belum memperhitungkan tambahan stok bahan. Kalau porsi tempo pada pesanan tambahan lebih besar, kas bisa turun saat laba naik. Jadikan porsi tempo dan lama tempo sebagai input yang diuji juga. Pengelolaan modal kerja dibahas lebih dalam di C03.

## 4.10 Menyampaikan Hasil dan Menetapkan Pemicu

Atasan, pemilik, atau keluarga tidak perlu melihat seluruh tabel. Beri satu halaman:

1. **Keputusan yang dipertimbangkan.** Misalnya menaikkan harga 5%.
2. **Hasil pada keadaan dasar.** Laba sebelum dan sesudah.
3. **Batasnya.** "Masih lebih baik selama volume tidak turun lebih dari 10,5%."
4. **Dua atau tiga asumsi paling rawan**, beserta asal angkanya.
5. **Skenario buruk** dan apakah kas cukup.
6. **Pemicu dan tindakan.**
7. **Yang belum diketahui.**

**Pemicu** (trigger) adalah batas terukur yang, kalau terlampaui, langsung mengaktifkan tindakan yang sudah disepakati.

| Pemicu (ilustrasi) | Dipantau | Tindakan | Penanggung jawab |
|---|---|---|---|
| Biaya bahan per pak di atas 7.500 | Tiap pembelian | Minta penawaran pembanding, hitung ulang harga | Dina |
| Volume di bawah 4.500 dua bulan beruntun | Rekap bulanan | Hubungi pelanggan grosir, tunda belanja cetakan | Pak Hasan |
| Kas di bawah satu bulan pengeluaran | Tiap minggu | Tagih piutang jatuh tempo, tahan prive tambahan | Dina dan Pak Hasan |

Menetapkan pemicu saat kepala dingin jauh lebih mudah daripada berdebat saat masalah sudah datang, apalagi di usaha keluarga.

### Jebakan presisi

Menulis "laba pesimis Rp 9.900.000" mengesankan ketelitian yang tidak dimiliki asumsinya. Dalam laporan, "sekitar Rp 10 juta" lebih jujur. Simpan angka persis di model, bulatkan di kesimpulan.

### Contoh lengkap: haruskah harga naik 5%?

Berikut alur utuh dari pertanyaan sampai keputusan, memakai model Pelita Jaya.

**Pertanyaan.** Apakah harga rata-rata dinaikkan dari Rp 15.000 menjadi Rp 15.750 mulai bulan depan?

**Keadaan dasar.** Laba Rp 23,2 juta pada 5.000 pak.

**Nilai ambang.** Kenaikan tidak merugikan selama volume minimal 4.476 pak, artinya kehilangan paling banyak 524 pak.

**Rentang hasil.** Volume setelah kenaikan belum diketahui, jadi diuji tiga kemungkinan.

| Volume setelah kenaikan | Penurunan | Laba | Selisih dari sekarang |
|---|---|---|---|
| 4.900 | 2% | 26.235.000 | +3.035.000 |
| 4.500 | 10% | 23.375.000 | +175.000 |
| 4.000 | 20% | 19.800.000 | -3.400.000 |

**Yang tidak ada di angka.** Kalau pelanggan yang pergi adalah satu toko besar, mereka tidak pergi sedikit-sedikit melainkan sekaligus. Hubungan yang rusak juga sulit dipulihkan dengan menurunkan harga lagi.

**Keputusan yang masuk akal.** Uji dulu pada saluran atau sebagian pelanggan selama satu sampai dua bulan, catat pesanan sebelum dan sesudah, lalu putuskan. Pasang pemicu: kalau volume pada kelompok uji turun lebih dari 8%, penerapan ke pelanggan lain ditunda. Angka 8% dipilih di bawah ambang 10,5% supaya ada jarak aman.

**Catatan hati-hati.** Perbandingan sebelum dan sesudah bisa dikacaukan oleh musim atau kejadian lain. Cara menguji yang lebih kuat dibahas di C05 bab 6.

Perhatikan bahwa analisisnya tidak memutuskan sendiri. Ia mengubah pertanyaan besar "naik atau tidak" menjadi pertanyaan kecil yang bisa dijawab dengan pengamatan: "apakah volume turun lebih dari sekian".

## 4.11 Studi Kasus

### Kasus 1: Royal Dutch Shell dan perencanaan skenario

Pada awal 1970-an, tim perencana Royal Dutch Shell, dengan Pierre Wack sebagai salah satu tokohnya, menyusun skenario yang memasukkan kemungkinan negara-negara produsen minyak membatasi pasokan dan harga melonjak. Pada 1973 krisis minyak terjadi. Shell sering disebut lebih siap secara mental menghadapinya daripada banyak pesaing, dan Wack kemudian menulis tentang pengalaman itu di *Harvard Business Review* pada 1985.

Pelajaran yang paling berguna bukan "Shell berhasil meramal". Wack menekankan bahwa skenario baru bernilai bila mengubah cara para manajer berpikir dan bertindak. Laporan skenario yang rapi tetapi tidak mengubah keputusan apa pun tidak banyak gunanya. Berapa besar keuntungan Shell yang benar-benar berasal dari skenario sulit dipastikan, jadi jangan memperlakukan cerita ini sebagai bukti terukur.

Pertanyaan diskusi:

1. Kejadian apa yang di usahamu dianggap "tidak mungkin" sehingga tidak pernah dibahas? Contohnya satu supplier berhenti memasok, atau pemegang resep tidak bisa bekerja sebulan.
2. Keputusan apa yang akan berubah kalau kejadian itu dimasukkan sebagai skenario?

### Kasus 2: Runway Studio Kanvas (fiktif, angka ilustrasi)

Studio Kanvas punya kas Rp 300 juta. Pendapatan sekarang Rp 40 juta per bulan dan pengeluaran Rp 70 juta, karena sedang membangun lini media dan AI. **Burn rate** bersih adalah pengeluaran dikurangi pendapatan, di sini Rp 30 juta. **Runway** adalah berapa bulan kas bertahan: 300 dibagi 30, yaitu 10 bulan.

Rumus itu menganggap semuanya diam. Buat model bulanan: pendapatan bulan ini sama dengan bulan lalu dikali satu tambah tingkat pertumbuhan, kas akhir sama dengan kas awal ditambah pendapatan dikurangi pengeluaran. Uji beberapa keadaan:

| Skenario | Pendapatan awal | Pertumbuhan per bulan | Pengeluaran | Bulan penuh sebelum kas habis |
|---|---|---|---|---|
| Diam | 40 juta | 0% | 70 juta | 10 |
| Tumbuh pelan | 40 juta | 3% | 70 juta | 14 |
| Tumbuh cepat | 40 juta | 6% | 70 juta | Tidak habis dalam 24 bulan |
| Rekrut lebih banyak, tumbuh pelan | 40 juta | 3% | 85 juta | 7 |
| Klien besar hilang, rekrut lebih banyak | 30 juta | 0% | 85 juta | 5 |

Selisih pertumbuhan 3% dan 6% per bulan terdengar kecil, tetapi mengubah usaha dari kehabisan kas menjadi bertahan. Itu karena pertumbuhan majemuk. Asumsi seperti ini paling mudah ditulis dan paling sulit dicapai, jadi tanyakan buktinya.

Kalau mencari proyek baru, pendanaan, atau menekan biaya butuh sekitar enam bulan, skenario lima bulan berarti tindakannya sudah terlambat sejak hari pertama. Pemicu yang masuk akal misalnya "kalau pendapatan tiga bulan rata-rata di bawah Rp 40 juta, rekrutmen ditahan". Keputusan merekrut juga sulit dibalik, menyangkut hidup orang, dan punya konsekuensi hukum ketenagakerjaan. Cek aturan terbaru sebelum merencanakan apa pun soal itu.

Pertanyaan diskusi:

1. Pemicu apa lagi yang akan kamu pasang?
2. Biaya mana yang bisa diubah dalam satu bulan, dan mana yang tidak?

### Kasus 3: Mengaudit analisis buatan orang lain

Kalau kamu sudah terbiasa mendelegasikan, suatu saat analisis seperti ini akan datang dari orang lain. Misalkan seorang staf di Studio Kanvas (fiktif) menyerahkan data table yang menunjukkan bahwa laba proyek tidak berubah sama sekali saat tarif tenaga kerja dinaikkan. Semua baris berisi angka yang sama.

Kemungkinan penyebabnya antara lain:

- Rumus biaya memakai tarif yang diketik langsung, bukan merujuk sel input.
- Column input cell menunjuk sel yang salah, misalnya sel label.
- Pengaturan perhitungan mengecualikan data table dan belum ditekan F9.

Kamu tidak perlu memeriksa setiap rumus. Ajukan lima pertanyaan ini:

1. Kalau input utama dibuat nol, apakah hasilnya masuk akal?
2. Apakah baris nilai dasar di data table sama dengan hasil model?
3. Tunjukkan satu sel hasil, lalu telusuri sampai ke input. Di Formulas tersedia Trace Precedents untuk itu.
4. Dari mana rentang uji berasal?
5. Keputusan apa yang berubah kalau angka paling rawan meleset dua kali lipat dari yang diuji?

Pertanyaan kelima sering membuka diskusi yang paling berguna. Sampaikan temuan sebagai masalah pada berkas, bukan pada orangnya, lalu sepakati aturan sederhana, misalnya setiap model disertai satu baris pemeriksaan yang membandingkan nilai dasar data table dengan hasil model:

```
=IF(E5=B14, "OK", "PERIKSA")
```

Di sini E5 adalah baris biaya bahan 6.900 pada data table di bagian 4.4.

## 4.12 Kesalahan Umum

- **Angka tertanam di rumus.** Perubahan input tidak berpengaruh, dan tidak ada peringatan.
- **Lupa nilai asli setelah Goal Seek.** Model diam-diam memakai angka hasil percobaan.
- **Sel input data table tertukar.** Row dan column terbalik menghasilkan angka yang tampak wajar tetapi salah. Periksa sel yang memuat nilai dasar.
- **Data table tidak dihitung ulang** karena pengaturan perhitungan.
- **Menguji satu per satu lalu menganggap dunia bergerak satu per satu.**
- **Skenario sebagai plus minus 10% semuanya.** Itu bukan cerita, hanya aritmetika.
- **Skenario pesimis yang tidak berani.** Kalau yang terburuk masih nyaman, kemungkinan belum cukup buruk.
- **Menganggap harga bisa naik tanpa memengaruhi volume.**
- **Berhenti di laba tanpa memeriksa kas.**
- **Memberi peluang karangan lalu memperlakukannya sebagai fakta.**
- **Membuat analisis sesudah keputusan diambil**, hanya untuk membenarkannya.
- **Tidak ada tindakan.** Tabel warna-warni tanpa pemicu tidak mengubah apa pun.

## Rangkuman

Angka tunggal menyembunyikan ketidakpastian. Model yang sehat, dengan asumsi terkumpul dan tanpa angka tertanam, bisa diuji dengan tiga alat. Goal Seek mencari mundur nilai input untuk mencapai target, termasuk nilai ambang tempat usaha impas. Data table memperlihatkan hasil untuk banyak nilai satu atau dua input. Skenario menggabungkan perubahan banyak input dalam cerita yang konsisten.

Grafik tornado mengurutkan pengaruh input, dengan catatan bahwa kepekaan dan ketidakpastian adalah dua hal berbeda. Karena harga memengaruhi volume, tanyakan berapa volume yang boleh hilang. Karena laba bukan kas, uji juga piutang dan waktu pembayaran. Hasil akhirnya adalah batas aman, pemicu, dan penanggung jawab.

## Glosarium

| Istilah | Arti |
|---|---|
| Biaya variabel | Biaya yang totalnya mengikuti volume |
| Biaya tetap | Biaya yang tidak berubah dalam rentang volume tertentu |
| Margin kontribusi | Harga dikurangi biaya variabel |
| Titik impas | Volume saat laba nol |
| Margin pengaman | Jarak volume sekarang ke titik impas |
| Goal Seek | Mencari input yang menghasilkan target |
| Data table | Perhitungan ulang model untuk deretan input |
| Sensitivitas | Kepekaan hasil terhadap perubahan input |
| Skenario | Sekumpulan asumsi konsisten tentang satu keadaan |
| Nilai ambang | Nilai input saat keputusan atau hasil berbalik |
| Grafik tornado | Batang rentang pengaruh yang diurutkan |
| Nilai harapan | Rata-rata hasil berbobot peluang |
| Burn rate | Kas bersih yang habis per bulan |
| Runway | Lama kas bertahan |
| Pemicu | Batas terukur yang mengaktifkan tindakan |

## Soal Latihan

### Bagian A: Konsep

1. Apa beda analisis sensitivitas dan analisis skenario?
2. Mengapa angka tertanam di rumus berbahaya untuk data table?
3. Mengapa diskon 5% dan kenaikan 5% tidak simetris pengaruhnya pada volume impas?
4. Apa yang disembunyikan oleh nilai harapan?
5. Mengapa input paling peka belum tentu sumber ketidakpastian terbesar?

### Bagian B: Hitungan dan Penerapan

Lini lilin aroma baru (ilustrasi terpisah): harga Rp 45.000, biaya variabel Rp 24.000 per unit, biaya tetap tambahan Rp 4.000.000 per bulan, perkiraan volume 400 unit.

1. Hitung laba bulanan dan titik impas.
2. Berapa volume untuk laba Rp 10.000.000?
3. Kalau volume tetap 400, berapa harga terendah agar tidak rugi?
4. Buat data table dua variabel: harga 40.000, 45.000, 50.000 dan volume 300, 400, 500.
5. Biaya variabel naik 10%. Berapa laba dan berapa persen turunnya?
6. Susun tiga skenario dengan cerita satu kalimat tiap skenario, lalu hitung labanya.

### Bagian C: Kasus

Seorang pelanggan grosir baru menawarkan tambahan 1.500 pak per bulan, dengan syarat harga seluruh penjualan grosir diratakan turun. Untuk menyederhanakan, anggap harga rata-rata **seluruh** penjualan menjadi Rp 13.800, total volume menjadi 6.500 pak, biaya tetap naik Rp 1.500.000 karena tambahan tenaga, biaya variabel per pak tetap Rp 8.600, dan pelanggan baru meminta tempo 60 hari.

Hitung laba, volume minimum agar laba tidak lebih rendah dari sekarang, dan jelaskan risiko kas. Beri rekomendasi beserta syarat yang akan kamu ajukan.

## Tugas Lapangan: Model Keputusan Pertama

1. Pilih satu keputusan nyata yang sedang dipertimbangkan, misalnya mengubah harga, membeli cetakan, atau menambah orang.
2. Tulis pertanyaan keputusannya dalam satu kalimat.
3. Bangun model dengan input terpisah. Di samping tiap input tulis sumbernya: nota, perkiraan ayah, atau tebakanmu, beserta tingkat keyakinan.
4. Jalankan satu Goal Seek untuk nilai ambang, satu data table dua variabel, dan tiga skenario.
5. Susun satu halaman sesuai bagian 4.10, lengkap dengan pemicu.
6. Tunjukkan ke ayahmu atau mitra usahamu. Catat asumsi mana yang dibantah dan mengapa. Bantahan itu sering berisi pengetahuan produksi yang belum pernah ditulis.
7. Satu bulan kemudian, bandingkan asumsi dengan kenyataan dan tulis selisihnya.

Jangan memasukkan takaran atau data supplier ke berkas yang akan dibagikan ke luar keluarga.

## Bacaan Lanjutan

- Wayne L. Winston, *Microsoft Excel Data Analysis and Business Modeling*. Bagian tentang Goal Seek, data table, dan skenario.
- Stephen G. Powell dan Kenneth R. Baker, *Management Science: The Art of Modeling with Spreadsheets*. Cara berpikir pemodelan dan sensitivitas.
- Peter Schwartz, *The Art of the Long View*. Perencanaan skenario untuk strategi.

Bab berikutnya memakai Solver untuk mencari pilihan terbaik di bawah kendala, lalu merangkum semuanya dalam dashboard satu halaman.
