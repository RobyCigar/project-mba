# Bab 8. Informasi dan Insentif

> C04 Managerial Economics. Bab ini memakai berpikir marginal dan biaya peluang dari bab 1 serta permainan berulang dan komitmen dari bab 7. Tidak ada matematika berat: cukup perkalian, peluang sederhana, dan kejujuran melihat perilaku sendiri.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Mengenali informasi yang tidak merata dalam sebuah transaksi atau hubungan kerja.
2. Membedakan adverse selection (masalah sebelum kesepakatan) dan moral hazard (masalah sesudah kesepakatan).
3. Menjelaskan sinyal dan screening, serta menguji apakah sebuah sinyal bisa dipercaya.
4. Menganalisis hubungan principal-agent dan menghitung insentif minimum dalam contoh sederhana.
5. Menemukan cara sebuah insentif bisa diakali, lalu memperbaiki desainnya.
6. Memetakan pengetahuan yang hanya ada di kepala satu orang dan merancang cara yang adil untuk memindahkannya.

Kalau di akhir bab kamu bisa bertanya "siapa tahu apa, siapa bisa melakukan apa tanpa terlihat, dan apa untungnya bagi mereka kalau jujur?", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Alokasikan satu sampai dua minggu. Baca 8.1 sampai 8.4 untuk memahami masalahnya, lalu 8.5 sampai 8.7 untuk obatnya. Saat membaca setiap contoh, coba peran keduanya: kamu sebagai pemilik, lalu kamu sebagai karyawan, supplier, atau pembeli. Banyak desain insentif gagal karena perancangnya hanya membayangkan satu sisi.

Pabrik Lilin Pelita Jaya dan Studio Kanvas adalah usaha fiktif. Semua angka tentang keduanya adalah **angka ilustrasi**.

## 8.1 Dunia dengan Informasi yang Tidak Merata

Model pasar di bab 2 diam-diam menganggap pembeli dan penjual tahu apa yang mereka tukarkan. Kenyataannya jarang begitu.

Supplier tahu lebih banyak tentang mutu parafinnya daripada Pelita Jaya. Karyawan tahu lebih banyak tentang seberapa teliti ia menakar pewarna daripada pemilik. Toko yang meminta tempo tahu lebih banyak tentang keuangannya daripada pemberi tempo. Studio Kanvas tahu lebih banyak tentang mutu kodenya daripada klien.

Keadaan ketika satu pihak punya informasi relevan yang tidak dimiliki pihak lain disebut **asimetri informasi** (information asymmetry). Pada 2001, George Akerlof, Michael Spence, dan Joseph Stiglitz menerima Nobel Ekonomi atas analisis pasar dengan informasi asimetris.

### Dua jenis ketidaktahuan

| Jenis | Yang tidak terlihat | Waktunya | Nama masalah |
|---|---|---|---|
| Karakteristik tersembunyi | Sifat barang atau orang | Sebelum sepakat | Adverse selection |
| Tindakan tersembunyi | Perilaku seseorang | Sesudah sepakat | Moral hazard |

Cara mengingatnya: adverse selection soal **siapa atau apa** yang kamu pilih, moral hazard soal **apa yang dilakukan** setelah dipilih.

### Informasi tidak merata bukan selalu kecurangan

Pembagian kerja memang membuat orang tahu hal berbeda. Kamu membayar dokter justru karena ia tahu lebih banyak. Kamu mendelegasikan produksi karena tidak mungkin mengawasi semuanya. Masalah muncul ketika perbedaan pengetahuan bertemu perbedaan kepentingan dan tidak ada yang menjaga keduanya.

Karena itu, tujuan bab ini bukan mengajarimu curiga. Tujuannya merancang hubungan di mana berperilaku jujur juga merupakan pilihan yang masuk akal.

## 8.2 Adverse Selection

**Adverse selection** (seleksi yang merugikan) terjadi ketika ketidaktahuan satu pihak membuat pilihan yang datang kepadanya cenderung yang buruk.

### Pasar "lemon"

Akerlof menjelaskannya lewat pasar mobil bekas pada tulisan tahun 1970, *The Market for Lemons*. "Lemon" adalah sebutan untuk mobil yang ternyata bermasalah. Berikut versi angka sederhana (juta rupiah, ilustrasi).

| Jenis mobil | Nilai minimum penjual | Nilai bagi pembeli |
|---|---|---|
| Bagus | 100 | 120 |
| Bermasalah | 50 | 60 |

Kalau mutu terlihat, kedua jenis terjual dan semua untung. Sekarang anggap pembeli tidak bisa membedakan, dan separuh mobil bagus. Nilai harapan bagi pembeli:

```
0,5 x 120 + 0,5 x 60 = 90
```

Pembeli tidak mau membayar lebih dari 90. Pemilik mobil bagus minta minimal 100, sehingga mundur. Yang tersisa hanya mobil bermasalah. Pembeli yang paham akan menawar paling tinggi 60. Mobil bagus lenyap dari pasar, padahal ada pembeli yang bersedia membayarnya dengan layak.

Barang buruk mengusir barang baik. Yang rugi bukan hanya pembeli, tetapi juga penjual jujur.

### Di mana adverse selection muncul

- **Asuransi.** Orang yang paling berisiko paling ingin membeli. Kalau premi dihitung untuk risiko rata-rata, peminatnya condong ke yang berisiko tinggi. Premi naik, yang sehat mundur.
- **Kredit dan tempo.** Toko yang paling ngotot minta tempo panjang tanpa keberatan atas harga mungkin justru yang paling sulit membayar.
- **Rekrutmen.** Upah yang terlalu rendah menarik lebih sedikit pelamar terampil, karena mereka punya pilihan lain.
- **Jasa software.** Klien yang mencari harga termurah bisa mengumpulkan vendor yang paling optimis atau paling asal.
- **Supplier.** Pemasok yang menawarkan harga jauh di bawah pasar mungkin punya alasan yang tidak terlihat: campuran berbeda, pasokan tidak tetap, atau takaran berat yang kurang.

### Contoh: tempo untuk toko

Pelita Jaya menjual pesanan Rp 5.000.000 dengan margin kontribusi Rp 2.000.000, sehingga biaya variabelnya Rp 3.000.000. Kalau dibayar, untung Rp 2.000.000. Kalau tidak dibayar, rugi Rp 3.000.000 (angka ilustrasi, tanpa biaya penagihan dan bunga).

```
Untung harapan = p x 2.000.000 - (1 - p) x 3.000.000
Impas: p = 3.000.000 / 5.000.000 = 0,6
```

Tempo layak kalau peluang dibayar di atas 60%. Toko lama yang tertib jelas di atas itu. Toko baru yang tidak kamu kenal? Kamu tidak tahu. Dan kalau pemasok lain sudah menolaknya, peminat tempo yang datang kepadamu condong ke yang berisiko.

Catatan: angka 60% terlihat longgar karena belum menghitung kas yang tertahan dan waktu menagih. Untuk usaha kecil, satu piutang macet bisa mengganggu pembelian bahan. Pakai batas yang lebih ketat daripada titik impas.

## 8.3 Sinyal dan Screening

Kalau informasi tersembunyi merugikan, pihak yang punya informasi baik ingin membuktikannya, dan pihak yang tidak tahu ingin menggalinya.

### Sinyal

**Sinyal** (signaling) adalah tindakan pihak yang berinformasi untuk menunjukkan sifatnya. Michael Spence mengembangkan gagasan ini lewat pasar tenaga kerja: pendidikan bisa berfungsi sebagai sinyal kemampuan, terlepas dari isinya.

Syarat sinyal yang bisa dipercaya: **lebih mahal atau lebih sulit ditiru oleh pihak yang mutunya buruk**. Ucapan "barang kami berkualitas" tidak memenuhi syarat, karena siapa pun bisa mengucapkannya dengan biaya nol.

Contoh terkenal: Hyundai pada akhir 1990-an menawarkan garansi mesin dan transmisi yang panjang di Amerika Serikat, ketika merek itu masih diragukan mutunya. Garansi panjang akan sangat mahal bagi pabrikan yang mobilnya sering rusak, sehingga menawarkannya menyampaikan keyakinan.

### Menguji sinyal dengan angka

Pelita Jaya ingin meyakinkan pembeli acara bahwa lilinnya tidak mudah retak. Ia menimbang garansi ganti lilin rusak. Pembeli yang percaya mau membayar tambahan Rp 500 per batang untuk pesanan 1.000 batang, yaitu Rp 500.000. Biaya mengganti satu batang rusak Rp 6.000 (angka ilustrasi).

| Produsen | Tingkat rusak | Biaya garansi per 1.000 batang | Dibanding premi Rp 500.000 |
|---|---|---|---|
| Mutu baik | 2% | 20 x 6.000 = Rp 120.000 | Layak memberi garansi |
| Mutu buruk | 20% | 200 x 6.000 = Rp 1.200.000 | Rugi memberi garansi |

Karena hanya produsen bermutu baik yang untung memberi garansi, garansi itu memisahkan keduanya. Kalau tingkat rusak produsen buruk hanya 5%, biayanya Rp 300.000, ia pun bisa meniru, dan sinyalnya kehilangan daya.

Perhatikan syarat lain: garansinya harus sungguh ditepati dan bisa diklaim dengan mudah. Garansi yang syaratnya berbelit adalah ucapan murah dengan baju lain.

Bentuk sinyal lain: contoh gratis, masa percobaan, portofolio yang bisa diperiksa, rujukan pelanggan lama, sertifikasi dari lembaga tepercaya (persyaratannya cek aturan terbaru), dan investasi merek yang akan hangus kalau mutu buruk.

### Screening

**Screening** (penyaringan) adalah tindakan pihak yang tidak tahu untuk membuat pihak lain mengungkapkan sifatnya, sering dengan menawarkan pilihan.

| Situasi | Alat screening | Mengapa bekerja |
|---|---|---|
| Toko baru minta tempo | Tawarkan tunai dengan diskon kecil, atau uang muka 50% | Toko yang kasnya sehat tidak keberatan |
| Supplier baru | Pesanan percobaan kecil dan uji tiap karung | Mutu buruk ketahuan sebelum taruhan besar |
| Calon karyawan | Masa percobaan dengan tugas nyata (cek aturan ketenagakerjaan terbaru) | Kemampuan terlihat dari kerja, bukan cerita |
| Calon klien software | Tahap penemuan berbayar sebelum proyek | Klien serius bersedia membayar kecil |
| Pelanggan produk digital | Beberapa paket harga | Pelanggan memilih sesuai kebutuhannya (bab 6) |

Screening yang baik tidak menghina. Ia berlaku sama untuk semua yang berada di situasi serupa.

### Screening lewat menu pilihan

Screening yang paling halus tidak mengajukan pertanyaan apa pun. Kamu menyusun dua atau tiga pilihan sehingga tiap jenis pelanggan memilih sendiri yang dirancang untuknya. Ini disebut **seleksi mandiri** (self-selection).

Contoh untuk tempo. Pelita Jaya menawarkan dua paket kepada toko baru (angka ilustrasi, pesanan 1.000 batang dengan harga daftar Rp 6.000, total Rp 6.000.000).

| Paket | Syarat | Yang dibayar toko |
|---|---|---|
| Tunai | Bayar saat barang diterima, potongan 3% | Rp 5.820.000 |
| Tempo | Uang muka 30%, sisa 30 hari, harga penuh | Rp 6.000.000 |

Toko yang kasnya cukup akan menimbang potongan Rp 180.000 dan cenderung memilih tunai. Toko yang kasnya sedang sempit memilih tempo, tetapi uang muka 30% menyaring mereka yang bahkan tidak sanggup membayar sebagian. Pilihan mereka memberi informasi yang tidak akan kamu dapat dari bertanya, "Usaha Bapak lancar?"

Potongan 3% punya harga. Dari margin Rp 2.400 per batang, potongan Rp 180 per batang adalah 7,5% dari margin. Kamu membayar informasi dan kas yang lebih cepat dengan angka itu. Apakah sepadan bergantung pada seberapa sering piutang macet dan seberapa ketat kasmu.

Uji sebuah menu dengan tiga pertanyaan. Apakah pelanggan yang baik benar-benar lebih suka paket yang kamu maksud untuknya? Apakah paket itu tidak menguntungkan bagi yang berisiko untuk ditiru? Apakah syaratnya mudah dijelaskan dalam satu kalimat? Cara memakai menu untuk harga kepada kelompok pelanggan berbeda dibahas di bab 6.

### Sinyal yang mahal tetapi sia-sia

Tidak semua sinyal menambah nilai. Kalau semua produsen berlomba memakai kemasan makin mewah hanya untuk terlihat bermutu, biaya naik sementara pembeli tidak mendapat lilin yang lebih baik. Spence sendiri menunjukkan bahwa sinyal bisa memisahkan orang sekaligus memboroskan sumber daya. Pilih sinyal yang sekaligus berguna bagi pembeli, misalnya garansi atau petunjuk pemakaian yang aman, bukan yang hanya berkilau.

### Screening lewat menu pilihan

Screening yang paling halus tidak mengajukan pertanyaan apa pun. Kamu menyusun dua atau tiga pilihan sehingga tiap jenis pelanggan memilih sendiri yang dirancang untuknya. Ini disebut **seleksi mandiri** (self-selection).

Contoh untuk tempo. Pelita Jaya menawarkan dua paket kepada toko baru (angka ilustrasi, pesanan 1.000 batang dengan harga daftar Rp 6.000, total Rp 6.000.000).

| Paket | Syarat | Yang dibayar toko |
|---|---|---|
| Tunai | Bayar saat barang diterima, potongan 3% | Rp 5.820.000 |
| Tempo | Uang muka 30%, sisa 30 hari, harga penuh | Rp 6.000.000 |

Toko yang kasnya cukup akan menimbang potongan Rp 180.000 dan cenderung memilih tunai. Toko yang kasnya sedang sempit memilih tempo, tetapi uang muka 30% menyaring mereka yang bahkan tidak sanggup membayar sebagian. Pilihan mereka memberi informasi yang tidak akan kamu dapat dari bertanya, "Usaha Bapak lancar?"

Potongan 3% punya harga. Dari margin Rp 2.400 per batang, potongan Rp 180 per batang adalah 7,5% dari margin. Kamu membayar informasi dan kas yang lebih cepat dengan angka itu. Apakah sepadan bergantung pada seberapa sering piutang macet dan seberapa ketat kasmu.

Uji sebuah menu dengan tiga pertanyaan. Apakah pelanggan yang baik benar-benar lebih suka paket yang kamu maksud untuknya? Apakah paket itu tidak menguntungkan bagi yang berisiko untuk ditiru? Apakah syaratnya mudah dijelaskan dalam satu kalimat? Cara memakai menu untuk harga kepada kelompok pelanggan berbeda dibahas di bab 6.

### Sinyal yang mahal tetapi sia-sia

Tidak semua sinyal menambah nilai. Kalau semua produsen berlomba memakai kemasan makin mewah hanya untuk terlihat bermutu, biaya naik sementara pembeli tidak mendapat lilin yang lebih baik. Spence sendiri menunjukkan bahwa sinyal bisa memisahkan orang sekaligus memboroskan sumber daya. Pilih sinyal yang sekaligus berguna bagi pembeli, misalnya garansi atau petunjuk pemakaian yang aman, bukan yang hanya berkilau.

## 8.4 Moral Hazard

**Moral hazard** terjadi ketika setelah sebuah kesepakatan, satu pihak berperilaku lebih berisiko atau kurang teliti karena sebagian akibatnya ditanggung orang lain, dan perilakunya tidak mudah diamati.

Istilah itu berasal dari dunia asuransi. "Moral" di sini tidak selalu berarti orangnya jahat. Orang biasa menyesuaikan perilaku dengan akibat yang ia tanggung.

### Contoh-contoh

- Barang yang diasuransikan penuh dijaga kurang hati-hati.
- Karyawan bergaji tetap tanpa umpan balik menghemat tenaga di bagian yang tidak diperiksa.
- Supplier yang sudah menerima uang muka penuh mengirim lebih lambat.
- Pengemudi mobil sewaan memperlakukan mobil lebih kasar daripada mobil sendiri.
- Pemberi pinjaman yang langsung menjual pinjamannya ke pihak lain kurang teliti menilai peminjam. Ini salah satu mekanisme yang banyak dibahas dalam krisis keuangan 2008.

Moral hazard bisa berjalan dua arah. Pemilik juga bisa: menjanjikan bonus lalu mengubah syaratnya setelah karyawan bekerja keras. Karyawan tidak bisa mengamati niat pemilik, sehingga mereka menahan usaha sejak awal.

### Kenapa mengawasi saja tidak cukup

Mengawasi butuh biaya: waktu, alat, dan suasana. Pemilik yang berdiri di belakang setiap pekerja tidak sempat mencari pelanggan. Pertanyaannya bukan "bagaimana mengawasi semuanya", melainkan "kombinasi pemeriksaan, insentif, dan kepercayaan apa yang paling murah untuk hasil yang cukup baik".

### Berapa sering harus memeriksa

Misalkan karyawan yang bertugas memeriksa sumbu bisa melewati pemeriksaan dan "menghemat" tenaga yang baginya setara Rp 20.000 per kejadian. Kalau ketahuan, ia kehilangan bonus harian Rp 100.000. Dari sudut hitungan murni, melewati tidak menarik kalau:

```
peluang ketahuan x denda >= keuntungan
p x 100.000 >= 20.000
p >= 0,2
```

Jadi pemeriksaan acak pada sekitar satu dari lima batch sudah cukup secara hitungan, tidak perlu semuanya. Ini alasan **pemeriksaan acak** efektif, dan mengapa jadwalnya tidak boleh bisa ditebak (ingat strategi campuran di bab 7).

Hitungan ini hanya kerangka. Orang juga digerakkan oleh rasa bangga, keadilan, dan hubungan. Selain itu, pemotongan upah diatur oleh hukum ketenagakerjaan. Jangan menerapkan denda apa pun tanpa mengecek aturan terbaru. Cara yang lebih aman biasanya adalah bonus yang diperoleh, bukan upah yang dipotong.

### Moral hazard dan jaminan

Obat yang lazim di asuransi adalah membuat tertanggung tetap ikut menanggung, misalnya lewat **risiko sendiri** (deductible), yaitu bagian kerugian pertama yang dibayar sendiri, atau pembagian biaya. Logikanya berlaku di luar asuransi: orang lebih hati-hati kalau sebagian akibat jatuh kepadanya.

Contoh: Pelita Jaya menanggung seluruh penggantian lilin yang rusak saat diangkut oleh jasa kurir lokal. Kurir tidak punya alasan menata dus dengan hati-hati. Kalau perjanjian menyebut bahwa kerusakan akibat penanganan dibagi, dan serah terima difoto di kedua ujung, kehati-hatian menjadi urusan bersama. Syaratnya, bagian yang dibebankan wajar. Kalau terlalu berat, kurir yang baik menolak, dan yang menerima justru yang tidak berniat membayar. Itu adverse selection yang lahir dari obat moral hazard.

Pertukarannya selalu ada: makin penuh perlindungan bagi agent, makin lemah dorongannya untuk hati-hati. Makin besar risiko yang dibebankan, makin kuat dorongannya, tetapi makin mahal imbalan yang ia minta untuk mau bergabung.

### Moral hazard dan jaminan

Obat yang lazim di asuransi adalah membuat tertanggung tetap ikut menanggung, misalnya lewat **risiko sendiri** (deductible), yaitu bagian kerugian pertama yang dibayar sendiri, atau pembagian biaya. Logikanya berlaku di luar asuransi: orang lebih hati-hati kalau sebagian akibat jatuh kepadanya.

Contoh: Pelita Jaya menanggung seluruh penggantian lilin yang rusak saat diangkut oleh jasa kurir lokal. Kurir tidak punya alasan menata dus dengan hati-hati. Kalau perjanjian menyebut bahwa kerusakan akibat penanganan dibagi, dan serah terima difoto di kedua ujung, kehati-hatian menjadi urusan bersama. Syaratnya, bagian yang dibebankan wajar. Kalau terlalu berat, kurir yang baik menolak, dan yang menerima justru yang tidak berniat membayar. Itu adverse selection yang lahir dari obat moral hazard.

Pertukarannya selalu ada: makin penuh perlindungan bagi agent, makin lemah dorongannya untuk hati-hati. Makin besar risiko yang dibebankan, makin kuat dorongannya, tetapi makin mahal imbalan yang ia minta untuk mau bergabung.

## 8.5 Principal dan Agent

Banyak hubungan bisnis bisa dibaca sebagai hubungan **principal-agent**: **principal** menugaskan, **agent** menjalankan atas nama principal.

| Principal | Agent | Kepentingan yang bisa berbeda |
|---|---|---|
| Pemilik | Karyawan produksi | Mutu dibanding kecepatan dan lelah |
| Pemilik | Reseller | Harga dan citra dibanding volume cepat |
| Klien | Studio Kanvas | Hasil yang berguna dibanding jam kerja atau lingkup minimum |
| Pemegang saham | Manajer | Nilai jangka panjang dibanding bonus tahun ini |
| Studio | Freelancer | Kode yang terawat dibanding selesai cepat |

**Biaya keagenan** (agency cost) adalah seluruh kerugian akibat beda kepentingan ini: biaya mengawasi, biaya membuat jaminan, dan sisa kerugian yang tetap terjadi.

### Dua syarat kontrak yang baik

1. **Syarat partisipasi** (participation constraint): agent mau menerima, karena hasilnya minimal setara pilihan lain yang ia punya (biaya peluangnya, bab 1).
2. **Syarat insentif** (incentive compatibility): setelah menerima, pilihan yang terbaik bagi agent sejalan dengan yang diinginkan principal.

### Contoh: bonus untuk mencari pelanggan

Pelita Jaya meminta seorang tenaga penjualan mendekati pelanggan korporat. Keberhasilan bernilai tambahan Rp 5.000.000 margin. Kalau ia berusaha sungguh-sungguh, peluang berhasil 80%. Kalau seadanya, 40%. Berusaha sungguh-sungguh baginya setara biaya tambahan Rp 600.000 (tenaga, waktu, ongkos pribadi). Usahanya tidak bisa diamati, hanya hasilnya. Angka ilustrasi.

Bonus B dibayar kalau berhasil. Ia memilih berusaha kalau:

```
0,8 x B - 600.000 >= 0,4 x B
0,4 x B >= 600.000
B >= 1.500.000
```

Apakah layak bagi Pelita Jaya?

| Desain | Margin harapan | Bonus harapan | Bersih bagi usaha |
|---|---|---|---|
| Tanpa bonus (usaha seadanya) | 0,4 x 5.000.000 = 2.000.000 | 0 | Rp 2.000.000 |
| Bonus Rp 1.500.000 | 0,8 x 5.000.000 = 4.000.000 | 0,8 x 1.500.000 = 1.200.000 | Rp 2.800.000 |

Bonus layak. Namun bonus Rp 1.000.000 adalah yang terburuk: tidak cukup mengubah perilaku, tetapi tetap dibayar 40% dari waktu, sehingga bersih hanya Rp 1.600.000. Insentif yang tanggung bisa lebih mahal daripada tanpa insentif.

Perhatikan juga bahwa gaji pokoknya tetap harus memenuhi syarat partisipasi.

### Membaca tabelnya dengan hati-hati

Hitungan tadi bertumpu pada peluang 80% dan 40%. Di dunia nyata, kamu jarang tahu angka itu. Uji kepekaannya: kalau usaha penuh hanya menaikkan peluang dari 40% ke 55%, bonus minimum menjadi 600.000 / 0,15 = Rp 4.000.000. Margin harapan dengan usaha penuh 0,55 x 5.000.000 = Rp 2.750.000, dikurangi bonus harapan 0,55 x 4.000.000 = Rp 2.200.000, tersisa Rp 550.000, jauh lebih buruk daripada Rp 2.000.000 tanpa bonus.

Pelajarannya: insentif berbasis hasil paling murah ketika usaha sangat menentukan hasil. Kalau hasil lebih banyak ditentukan keberuntungan, membayar berdasarkan hasil berarti membeli undian. Dalam keadaan itu, gaji tetap dengan pemeriksaan kegiatan yang bisa diamati (jumlah kunjungan, tindak lanjut tercatat) sering lebih masuk akal.

### Bonus tim dan penumpang

Misalkan tiga orang di bagian produksi mendapat bonus Rp 900.000 dibagi rata kalau tim mencapai target. Seorang anggota yang menambah usaha senilai Rp 200.000 baginya hanya menikmati sepertiga dari hasil usahanya sendiri. Kalau tambahan usahanya menaikkan peluang tim mencapai target sebesar 30 poin persen, tambahan bonus harapan untuk dirinya hanya 0,3 x 300.000 = Rp 90.000, lebih kecil daripada Rp 200.000. Hitungan murni menyuruhnya menumpang, walaupun bagi usaha usaha itu mungkin sangat bernilai.

Bonus tim bekerja lebih baik kalau timnya kecil, kontribusi saling terlihat, anggota bekerja sama untuk jangka panjang (permainan berulang, bab 7), dan ada rasa saling bertanggung jawab. Pada tim tiga atau empat orang yang saling mengenal, syarat itu sering terpenuhi, tetapi jangan diasumsikan. Perhatikan.

### Membaca tabelnya dengan hati-hati

Hitungan tadi bertumpu pada peluang 80% dan 40%. Di dunia nyata, kamu jarang tahu angka itu. Uji kepekaannya: kalau usaha penuh hanya menaikkan peluang dari 40% ke 55%, bonus minimum menjadi 600.000 / 0,15 = Rp 4.000.000. Margin harapan dengan usaha penuh 0,55 x 5.000.000 = Rp 2.750.000, dikurangi bonus harapan 0,55 x 4.000.000 = Rp 2.200.000, tersisa Rp 550.000, jauh lebih buruk daripada Rp 2.000.000 tanpa bonus.

Pelajarannya: insentif berbasis hasil paling murah ketika usaha sangat menentukan hasil. Kalau hasil lebih banyak ditentukan keberuntungan, membayar berdasarkan hasil berarti membeli undian. Dalam keadaan itu, gaji tetap dengan pemeriksaan kegiatan yang bisa diamati (jumlah kunjungan, tindak lanjut tercatat) sering lebih masuk akal.

### Bonus tim dan penumpang

Misalkan tiga orang di bagian produksi mendapat bonus Rp 900.000 dibagi rata kalau tim mencapai target. Seorang anggota yang menambah usaha senilai Rp 200.000 baginya hanya menikmati sepertiga dari hasil usahanya sendiri. Kalau tambahan usahanya menaikkan peluang tim mencapai target sebesar 30 poin persen, tambahan bonus harapan untuk dirinya hanya 0,3 x 300.000 = Rp 90.000, lebih kecil daripada Rp 200.000. Hitungan murni menyuruhnya menumpang, walaupun bagi usaha usaha itu mungkin sangat bernilai.

Bonus tim bekerja lebih baik kalau timnya kecil, kontribusi saling terlihat, anggota bekerja sama untuk jangka panjang (permainan berulang, bab 7), dan ada rasa saling bertanggung jawab. Pada tim tiga atau empat orang yang saling mengenal, syarat itu sering terpenuhi, tetapi jangan diasumsikan. Perhatikan.

### Insentif dan risiko

Kalau seluruh penghasilan bergantung pada hasil, agent menanggung risiko hal yang di luar kendalinya, misalnya pelanggan korporat memangkas anggaran. Orang yang tidak menyukai risiko akan meminta imbalan rata-rata lebih tinggi, atau pergi. Karena itu kombinasi yang lazim adalah gaji pokok yang layak ditambah bagian variabel.

Semakin hasil ditentukan usaha agent dan semakin bisa diukur, semakin masuk akal porsi variabelnya besar. Semakin banyak faktor luar, semakin kecil.

## 8.6 Ketika Insentif Salah Arah

Orang merespons insentif (bab 1). Masalahnya, mereka merespons insentif yang kamu tulis, bukan yang kamu maksud.

### Kisah yang layak diingat

Di Hanoi awal abad ke-20, pemerintah kolonial Prancis membayar hadiah untuk setiap ekor tikus yang dibunuh, dengan ekor sebagai bukti. Orang menyerahkan ekor, sementara tikus tanpa ekor dibiarkan hidup, dan muncul pula pembiakan tikus. Yang dibeli pemerintah adalah ekor, bukan kota bebas tikus.

Pada 2016, terungkap bahwa karyawan bank Wells Fargo di Amerika Serikat telah membuka banyak rekening tanpa persetujuan nasabah, di bawah tekanan target penjualan produk. Bank itu didenda dan reputasinya rusak berat. Target yang agresif tanpa penjagaan bisa membeli kecurangan.

### Masalah banyak tugas

Bengt Holmström dan Paul Milgrom menunjukkan persoalan **multitasking**: kalau pekerjaan punya beberapa sisi dan hanya sebagian yang diukur dan dibayar, tenaga akan pindah ke sisi yang dibayar.

| Yang dibayar | Yang mungkin dikorbankan |
|---|---|
| Jumlah batang | Mutu, keselamatan, kebersihan, perawatan cetakan |
| Jumlah penjualan | Kelancaran bayar, margin, kejujuran janji |
| Jumlah baris kode atau tiket selesai | Mutu kode, pencegahan masalah |
| Jumlah klik | Kepercayaan pembaca |

Pernyataan yang sering disebut **hukum Goodhart** merangkumnya: ketika sebuah ukuran dijadikan target, ia cenderung berhenti menjadi ukuran yang baik.

### Upah per unit: kekuatan dan bahayanya

Edward Lazear mempelajari Safelite, perusahaan pemasang kaca mobil di Amerika Serikat, yang beralih dari upah per jam ke upah per unit dengan jaminan minimum. Produktivitas per pekerja naik sekitar 44%, sebagian karena orang bekerja lebih giat dan sebagian karena komposisi pekerja berubah: orang produktif lebih tertarik tinggal atau bergabung. Desainnya juga membuat pemasang menanggung perbaikan hasil yang buruk.

Jadi upah per unit bisa sangat efektif kalau hasilnya terukur dan mutu terjaga. Tanpa penjagaan mutu, hasilnya bisa sebaliknya.

### Contoh di pabrik lilin

Pelita Jaya mempertimbangkan bonus Rp 200 per batang di atas 300 batang per hari per orang. Margin kontribusi per batang baik Rp 2.400. Batang cacat membuang biaya variabel Rp 3.600 (angka ilustrasi, anggap tidak bisa dilebur ulang dan semua batang baik terjual).

| Kondisi | Produksi | Cacat | Batang baik | Bonus (Rp) | Margin baik dikurangi cacat dan bonus (Rp) |
|---|---|---|---|---|---|
| Tanpa bonus | 300 | 2% (6) | 294 | 0 | 684.000 |
| Bonus per batang | 380 | 12% (45,6) | 334,4 | 16.000 | 622.400 |
| Bonus per batang baik | 350 | 3% (10,5) | 339,5 | 7.900 | 769.100 |

Cara hitung baris pertama: margin 294 batang = 294 x 2.400 = Rp 705.600. Harga beli pelajaran dari 6 batang cacat = 6 x 3.600 = Rp 21.600. Selisihnya Rp 684.000. Baris kedua: 334,4 x 2.400 = 802.560, dikurangi cacat 45,6 x 3.600 = 164.160 dan bonus 80 x 200 = 16.000, menjadi 622.400. Baris ketiga: bonus dibayar untuk batang baik di atas 300, yaitu 39,5 x 200 = 7.900.

Produksi naik paling banyak pada baris kedua, tetapi hasil usaha justru turun. Kalau kamu hanya melihat jumlah batang, kamu akan merayakan kerugian.

### Daftar periksa anti-akal

Sebelum meluncurkan insentif, tanyakan:

1. Kalau saya karyawan yang cerdik, bagaimana cara termudah mendapatkan bonus tanpa memberi nilai?
2. Sisi pekerjaan mana yang tidak diukur?
3. Siapa yang menghitung, dan apakah ia bisa memengaruhi angkanya?
4. Apakah hasil bisa ditunda atau dipindahkan antarperiode?
5. Apakah orang bisa menolong rekan tanpa rugi?
6. Apa yang terjadi kalau targetnya tidak mungkin dicapai?
7. Apakah pernah ada kasus target dinaikkan setelah tercapai?

Pertanyaan ketujuh menyangkut **ratchet effect**: kalau capaian bagus hari ini menjadi standar minimum besok, orang belajar untuk tidak terlalu bagus.

## 8.7 Alat Merancang Insentif

Uang bukan satu-satunya alat.

| Alat | Bekerja dengan cara | Cocok kalau | Batasnya |
|---|---|---|---|
| Bonus individu | Mengaitkan hasil ke imbalan | Hasil terukur dan individual | Mengabaikan kerja sama |
| Bonus tim | Berbagi hasil bersama | Pekerjaan saling bergantung, tim kecil | Ada penumpang |
| Pemeriksaan acak | Menaikkan peluang ketahuan | Tindakan sulit diamati terus | Butuh tindak lanjut adil |
| Jejak catatan | Membuat tindakan terlihat | Proses berulang | Bisa diisi asal |
| Hubungan jangka panjang | Masa depan yang berharga | Kedua pihak ingin lanjut | Lambat dibangun |
| Reputasi | Perilaku diketahui orang lain | Komunitas kecil, ulasan publik | Ulasan bisa dipalsukan |
| Jaminan dan uang muka | Pihak agent ikut menanggung risiko | Transaksi bernilai besar | Bisa menyaring orang baik yang modalnya kecil |
| Bagi hasil atau kepemilikan | Kepentingan disatukan | Peran kunci jangka panjang | Rumit, perlu perjanjian dan nasihat hukum |
| Makna, kebanggaan, keadilan | Motivasi dari dalam | Selalu relevan | Tidak bisa dibeli, mudah rusak |

Baris terakhir bukan pelengkap. Insentif uang yang kecil dan kaku bisa menggeser niat baik menjadi hitung-hitungan: orang yang tadinya membantu karena merasa bagian dari tim mulai bertanya berapa bayarannya. Motivasi dibahas mendalam di C08, dan sistem kompensasi di konsentrasi HRO.

### Urutan kerja yang disarankan

1. Perjelas hasil yang diinginkan, dalam kalimat biasa.
2. Perbaiki proses dan alat dulu. Cacat akibat cetakan rusak tidak bisa diperbaiki dengan bonus.
3. Buat tindakan penting terlihat lewat catatan sederhana.
4. Baru tambahkan insentif, mulai kecil, dengan ukuran ganda: jumlah dan mutu.
5. Tulis aturan, masa uji coba, dan kapan ditinjau.
6. Dengarkan yang menjalankan.

Nasihat kedua penting. Banyak "masalah orang" sebenarnya masalah sistem. Manajemen mutu dan proses dibahas di C07.

### Janji yang tidak bisa ditulis

Banyak hal penting tidak mungkin dimasukkan kontrak: "bekerja dengan hati", "bantu kalau ada yang kewalahan", "beri tahu kalau mesin mulai aneh". Para ekonom menyebut kesepakatan yang dijaga oleh hubungan, bukan oleh pengadilan, sebagai **kontrak relasional** (relational contract). Ia bertahan karena kedua pihak menilai masa depan hubungan lebih berharga daripada keuntungan mengingkari, persis logika permainan berulang di bab 7.

Kontrak semacam ini rapuh di saat pergantian generasi. Karyawan punya kesepahaman tak tertulis dengan Pak Hasan: pinjaman kecil saat mendesak, kelonggaran saat ada hajatan, tambahan saat musim ramai. Kalau penerus datang membawa lembar aturan dan menghapus semua itu karena "tidak tercatat", karyawan membaca bahwa janji lama tidak berlaku, lalu memberi tepat sebatas yang tertulis. Sebelum membenahi, tanyakan apa saja kesepahaman yang ada, mana yang akan dilanjutkan, dan sampaikan terang-terangan kalau ada yang berubah beserta alasannya.

### Memberi tahu kabar buruk

Satu informasi yang paling berharga bagi pemimpin adalah kabar buruk yang datang cepat: batch gagal, pesanan salah, bahan hampir habis. Kalau orang yang melapor dimarahi, insentifnya adalah menyembunyikan. Aturan sederhana yang bisa dicoba: kesalahan yang dilaporkan sendiri dibahas sebagai masalah proses, sedangkan penyembunyian dibahas sebagai masalah kepercayaan. Aturan itu hanya kredibel kalau pemimpin menepatinya pada kesalahan pertama yang mahal. Kepemimpinan dan rasa aman untuk berbicara dibahas di C08 dan C09.

### Janji yang tidak bisa ditulis

Banyak hal penting tidak mungkin dimasukkan kontrak: "bekerja dengan hati", "bantu kalau ada yang kewalahan", "beri tahu kalau mesin mulai aneh". Para ekonom menyebut kesepakatan yang dijaga oleh hubungan, bukan oleh pengadilan, sebagai **kontrak relasional** (relational contract). Ia bertahan karena kedua pihak menilai masa depan hubungan lebih berharga daripada keuntungan mengingkari, persis logika permainan berulang di bab 7.

Kontrak semacam ini rapuh di saat pergantian generasi. Karyawan punya kesepahaman tak tertulis dengan Pak Hasan: pinjaman kecil saat mendesak, kelonggaran saat ada hajatan, tambahan saat musim ramai. Kalau penerus datang membawa lembar aturan dan menghapus semua itu karena "tidak tercatat", karyawan membaca bahwa janji lama tidak berlaku, lalu memberi tepat sebatas yang tertulis. Sebelum membenahi, tanyakan apa saja kesepahaman yang ada, mana yang akan dilanjutkan, dan sampaikan terang-terangan kalau ada yang berubah beserta alasannya.

### Memberi tahu kabar buruk

Satu informasi yang paling berharga bagi pemimpin adalah kabar buruk yang datang cepat: batch gagal, pesanan salah, bahan hampir habis. Kalau orang yang melapor dimarahi, insentifnya adalah menyembunyikan. Aturan sederhana yang bisa dicoba: kesalahan yang dilaporkan sendiri dibahas sebagai masalah proses, sedangkan penyembunyian dibahas sebagai masalah kepercayaan. Aturan itu hanya kredibel kalau pemimpin menepatinya pada kesalahan pertama yang mahal. Kepemimpinan dan rasa aman untuk berbicara dibahas di C08 dan C09.

## 8.8 Pengetahuan yang Hanya Ada di Satu Kepala

Asimetri informasi tidak hanya terjadi antara usaha dan pihak luar. Di banyak usaha keluarga, asimetri terbesar ada di dalam.

Di Pelita Jaya, Pak Hasan tahu takaran pewarna, tanda parafin yang sudah terlalu panas, supplier mana yang bisa diandalkan saat langka, dan pelanggan mana yang selalu terlambat tetapi pasti membayar. Dina tidak tahu, dan pembukuan tidak mencatatnya.

### Mengapa pengetahuan tidak berpindah

Sering bukan karena pelit. Kemungkinan alasannya:

- Pengetahuan itu sudah menjadi kebiasaan tubuh sehingga sulit diucapkan. Ini disebut **tacit knowledge**.
- Menulis dan mengajar butuh waktu yang terasa tidak produktif.
- Pemegangnya khawatir tidak lagi dibutuhkan atau dihormati.
- Karyawan khawatir posisinya bisa diganti begitu ilmunya dicatat.
- Belum ada yang meminta dengan serius.

Lihat dari sisi pemegang pengetahuan: kalau berbagi mengurangi posisi tawarnya dan tidak memberi apa-apa, diam adalah respons yang masuk akal. Desain yang baik membuat berbagi tidak merugikan.

### Menurunkan risiko tanpa merusak hubungan

| Kekhawatiran | Jawaban yang bisa dirancang |
|---|---|
| "Nanti saya tidak dibutuhkan" | Peran baru yang jelas dan dihormati, misalnya penjaga mutu atau pelatih |
| "Buang waktu" | Jadwal pendek dan tetap, dicatat oleh orang lain |
| "Susah dijelaskan" | Rekam video saat bekerja, lalu tulis bersama, lalu pemula mencoba sambil dikoreksi |
| "Rahasia bisa bocor" | Akses terbatas, kesepakatan tertulis, dokumen disimpan aman |
| "Karyawan takut diganti" | Katakan tujuannya terus terang, hargai pelatihan lintas tugas |

Untuk uji apakah pengetahuan sudah berpindah, jangan bertanya "sudah paham?". Minta orang kedua menjalankan satu batch penuh tanpa bantuan, lalu bandingkan mutunya. Itu screening dalam arti yang ramah.

### Ketergantungan pada satu pemasok

Masalah serupa muncul ketika hanya satu supplier tahu spesifikasi bahan yang cocok, atau hanya satu programmer paham sistem. Setelah ketergantungan terbentuk, pihak itu bisa menaikkan tuntutan, yang disebut **hold-up**. Penjagaannya: spesifikasi tertulis milik usaha, pemasok cadangan yang pernah diuji, dan dokumentasi serta akses kode milik studio.

## 8.9 Informasi dan Insentif di Software, Media, dan AI

### Bentuk kontrak proyek

| Kontrak | Siapa menanggung risiko biaya membengkak | Godaan vendor | Godaan klien |
|---|---|---|---|
| Harga tetap | Vendor | Memangkas mutu yang tidak terlihat | Menambah permintaan terus |
| Waktu dan bahan | Klien | Mengulur jam | Mendesak dan mempersoalkan tiap jam |
| Bertahap per milestone | Berbagi | Mengejar syarat tahap, bukan manfaat | Menunda persetujuan |

Tidak ada yang sempurna. Studio Kanvas biasanya memakai tahap penemuan berbayar, lalu tahap dengan harga tetap untuk lingkup yang sudah jelas, dengan demo berkala supaya klien melihat kemajuan.

### Mutu yang tidak terlihat

Klien tidak bisa menilai keamanan dan keterawatan kode dari tampilan. Studio bermutu baik perlu sinyal yang mahal ditiru: garansi perbaikan bug dengan jangka jelas, serah terima repositori dan dokumentasi, serta rujukan klien yang bisa dihubungi.

### Layanan AI

Pemakai model AI menghadapi asimetri: penyedia tahu lebih banyak tentang cara kerja, perubahan, dan batas modelnya. Di sisi lain, pengguna produk Studio Kanvas tidak tahu kapan jawaban otomatis salah. Obatnya: uji sendiri dengan kumpulan contoh milikmu, pantau setelah dipakai, dan beri tahu pengguna kapan mereka berhadapan dengan hasil mesin. Harga, syarat, dan kemampuan model cepat berubah, cek yang terbaru.

Paket langganan tanpa batas untuk fitur yang biayanya naik per pemakaian juga mengundang adverse selection: pemakai terberat paling tertarik. Batas wajar atau harga berdasarkan pemakaian adalah screening. Ekonomi biaya inference dibahas di bab 9.

### Media dan iklan

Pengiklan tidak tahu berapa banyak penonton yang nyata. Pembaca tidak tahu apakah sebuah ulasan dibayar. Sinyalnya: laporan dari alat pihak ketiga, penandaan konten berbayar (kewajiban dan formatnya cek aturan terbaru), dan konsistensi. Bayaran per klik mendorong judul memancing, bayaran per pelanggan yang bertahan mendorong mutu.

## 8.10 Studi Kasus: Bonus Produksi dan Supplier Murah

Semua angka di bagian ini angka ilustrasi.

Menjelang musim ramai, Pelita Jaya harus menaikkan produksi. Dina mengusulkan dua hal: bonus Rp 200 untuk setiap batang di atas 300 per orang per hari, dan pindah sebagian pembelian parafin ke pemasok baru yang Rp 1.000 per kilogram lebih murah dan meminta uang muka 100%.

Setelah dua minggu, jumlah produksi naik tajam, tetapi dua toko mengembalikan lilin yang retak dan tidak menyala rata. Karyawan saling menyalahkan. Pak Hasan yakin parafinnya, Dina menduga kerja yang terburu-buru.

### Analisis

**Masalah informasi pertama: karyawan.** Bonus dibayar per batang, mutu tidak diukur. Ini multitasking. Perilaku terburu-buru adalah respons yang bisa diperkirakan, bukan tanda karakter buruk.

**Masalah kedua: supplier.** Mutu bahan adalah karakteristik tersembunyi. Harga lebih murah bisa berarti efisiensi, bisa juga mutu lain. Uang muka penuh menghapus alat tekan pembeli, dan membuka moral hazard soal pengiriman.

**Masalah ketiga: dua perubahan sekaligus.** Penyebab retak tidak bisa dipisahkan. Ini soal desain percobaan, yang dibahas di C05.

### Apakah hemat bahan sepadan

Misalkan satu batang memakai 0,1 kilogram parafin. Penghematan Rp 1.000 per kilogram hanya Rp 100 per batang. Untuk 10.000 batang, Rp 1.000.000. Satu batang cacat membuang Rp 3.600 biaya variabel, belum termasuk ongkos retur dan kepercayaan.

```
Tambahan cacat yang menghabiskan penghematan = 1.000.000 / 3.600 = 278 batang = 2,8% dari 10.000
```

Kalau pemasok baru menaikkan tingkat cacat lebih dari sekitar 3 poin persen, penghematannya habis.

### Rancangan perbaikan

1. Pisahkan penyebab: selama dua minggu, tandai setiap batch dengan asal bahan dan orang yang mengerjakan.
2. Bonus diubah menjadi bonus tim untuk batang **baik** di atas standar, dengan syarat tingkat cacat batch di bawah batas yang disepakati. Bonus yang sudah dijanjikan untuk dua minggu pertama tetap dibayar, supaya janji pemilik kredibel.
3. Pemeriksaan acak beberapa batang per batch, hasilnya dipajang, dipakai untuk belajar.
4. Pemasok baru: pesanan percobaan kecil, uji leleh dan nyala berdasarkan cara Pak Hasan yang kini ditulis, pembayaran bertahap setelah barang diperiksa. Kalau pemasok menolak sama sekali, itu pun informasi.
5. Tinjau setelah satu bulan dengan tiga angka: batang baik per jam orang, tingkat cacat, dan retur.

### Refleksi

Dina memulai dengan menyalahkan orang, sedangkan akar masalahnya ada pada desain: ukuran yang tidak lengkap dan informasi yang tidak dicatat. Pak Hasan, di sisi lain, memegang cara menguji parafin yang tidak pernah ditulis. Perbaikan butuh keduanya.

## 8.11 Lembar Kerja: Lima Pertanyaan

Sebelum sebuah kesepakatan baru, baik dengan karyawan, reseller, supplier, klien, maupun vendor AI, isi lima baris ini.

| Pertanyaan | Contoh isian untuk pemasok parafin baru (ilustrasi) |
|---|---|
| Apa yang mereka tahu dan saya tidak? | Komposisi campuran, kestabilan pasokan |
| Apa yang bisa mereka lakukan tanpa saya lihat? | Mengganti mutu setelah pesanan pertama |
| Apa untungnya bagi mereka kalau berperilaku baik? | Pesanan berulang tiap bulan |
| Bagaimana saya akan tahu? | Uji leleh dan nyala tiap kiriman |
| Apa yang terjadi kalau dilanggar? | Retur, pembayaran tahap dua ditahan sesuai perjanjian, pindah ke cadangan |

Kalau baris ketiga kosong, kamu mengandalkan niat baik semata. Kalau baris keempat kosong, janji apa pun di baris kelima tidak akan pernah dipakai. Lalu baca tabel itu sekali lagi dari sisi mereka, dengan menukar "saya" dan "mereka": apa yang membuat mereka ragu terhadap usahamu, dan sinyal apa yang bisa kamu berikan? Membayar tepat waktu dan memberi perkiraan pesanan lebih awal adalah sinyal yang murah bagi usaha yang sehat.

## 8.11 Lembar Kerja: Lima Pertanyaan

Sebelum sebuah kesepakatan baru, baik dengan karyawan, reseller, supplier, klien, maupun vendor AI, isi lima baris ini.

| Pertanyaan | Contoh isian untuk pemasok parafin baru (ilustrasi) |
|---|---|
| Apa yang mereka tahu dan saya tidak? | Komposisi campuran, kestabilan pasokan |
| Apa yang bisa mereka lakukan tanpa saya lihat? | Mengganti mutu setelah pesanan pertama |
| Apa untungnya bagi mereka kalau berperilaku baik? | Pesanan berulang tiap bulan |
| Bagaimana saya akan tahu? | Uji leleh dan nyala tiap kiriman |
| Apa yang terjadi kalau dilanggar? | Retur, pembayaran tahap dua ditahan sesuai perjanjian, pindah ke cadangan |

Kalau baris ketiga kosong, kamu mengandalkan niat baik semata. Kalau baris keempat kosong, janji apa pun di baris kelima tidak akan pernah dipakai. Lalu baca tabel itu sekali lagi dari sisi mereka, dengan menukar "saya" dan "mereka": apa yang membuat mereka ragu terhadap usahamu, dan sinyal apa yang bisa kamu berikan? Membayar tepat waktu dan memberi perkiraan pesanan lebih awal adalah sinyal yang murah bagi usaha yang sehat.

## Kesalahan Umum

- Menganggap semua masalah perilaku sebagai masalah karakter, bukan desain.
- Membayar jumlah tanpa mengukur mutu.
- Membuat target lalu menaikkannya setiap kali tercapai.
- Percaya pada klaim yang tidak mahal untuk dibuat.
- Memberi tempo kepada siapa pun yang meminta dengan ramah.
- Mengawasi segalanya sehingga biaya pengawasan melebihi kerugian yang dicegah.
- Menerapkan potongan upah tanpa mengecek aturan ketenagakerjaan.
- Meminta orang membagikan ilmunya tanpa memikirkan apa yang mereka pertaruhkan.
- Mengubah banyak hal sekaligus sehingga tidak tahu penyebab hasilnya.

## Rangkuman

- Asimetri informasi: satu pihak tahu hal relevan yang tidak diketahui pihak lain.
- Adverse selection terjadi sebelum sepakat karena sifat tersembunyi. Moral hazard terjadi sesudah sepakat karena tindakan tersembunyi.
- Sinyal dipakai pihak berinformasi dan harus lebih mahal ditiru oleh yang mutunya buruk. Screening dipakai pihak yang tidak tahu.
- Kontrak yang baik memenuhi syarat partisipasi dan syarat insentif. Bonus yang tanggung bisa membuang uang.
- Orang merespons ukuran yang dibayar. Ukur jumlah dan mutu, lalu cari celahnya sebelum diluncurkan.
- Pemeriksaan acak, hubungan jangka panjang, reputasi, dan keadilan sama pentingnya dengan uang.
- Pengetahuan yang hanya di satu kepala adalah risiko. Pindahkan dengan cara yang tidak merugikan pemegangnya.

## Glosarium

| Istilah | Arti |
|---|---|
| Asimetri informasi | Pihak-pihak punya informasi relevan yang berbeda |
| Adverse selection | Sifat tersembunyi membuat pilihan yang datang cenderung buruk |
| Moral hazard | Perilaku berubah karena akibatnya ditanggung pihak lain dan sulit diamati |
| Sinyal | Tindakan pihak berinformasi untuk menunjukkan sifatnya |
| Screening | Cara pihak yang tidak tahu agar pihak lain mengungkap sifatnya |
| Principal | Pihak yang memberi tugas |
| Agent | Pihak yang menjalankan tugas |
| Biaya keagenan | Kerugian dan biaya akibat beda kepentingan |
| Syarat partisipasi | Kontrak cukup menarik untuk diterima |
| Syarat insentif | Kontrak membuat perilaku yang diinginkan menjadi pilihan terbaik agent |
| Multitasking | Tenaga pindah ke sisi pekerjaan yang diukur |
| Ratchet effect | Capaian baik dijadikan standar baru sehingga orang menahan diri |
| Tacit knowledge | Pengetahuan yang dikuasai tetapi sulit diucapkan |
| Hold-up | Memanfaatkan ketergantungan setelah terbentuk untuk menuntut lebih |

## Soal Latihan

### Bagian A: Konsep

**A1.** Bedakan adverse selection dan moral hazard dengan satu contoh masing-masing dari usaha produksi.

**A2.** Mengapa iklan "kualitas terjamin" bukan sinyal yang kuat, sedangkan garansi ganti barang bisa kuat?

**A3.** Jelaskan dua syarat kontrak yang baik dalam hubungan principal-agent.

**A4.** Apa itu masalah multitasking? Beri satu contoh di usaha jasa.

**A5.** Mengapa pemegang ilmu produksi mungkin enggan menuliskannya, walaupun ia sayang pada usahanya?

### Bagian B: Hitungan dan penerapan

**B1.** Barang bekas: mutu baik bernilai 80 bagi penjual dan 100 bagi pembeli, mutu buruk 30 dan 40 (juta rupiah). Pembeli tidak bisa membedakan. (a) Kalau 70% barang bermutu baik, apa yang terjadi? (b) Berapa proporsi minimum barang baik agar penjualnya tetap ikut?

**B2.** Pesanan tempo Rp 8.000.000 dengan margin kontribusi Rp 2.400.000. (a) Berapa peluang bayar minimum agar impas? (b) Dengan uang muka 40% yang tidak dikembalikan, berapa peluang impasnya?

**B3.** Keberhasilan sebuah penjualan bernilai Rp 10.000.000 margin. Peluang berhasil 70% bila tenaga penjual berusaha penuh, 30% bila tidak. Biaya usaha tambahan baginya Rp 1.200.000. (a) Berapa bonus minimum? (b) Bandingkan hasil bersih usaha dengan dan tanpa bonus itu. (c) Bagaimana kalau bonusnya hanya Rp 2.000.000?

**B4.** Melewatkan satu langkah pemeriksaan memberi "keuntungan" setara Rp 30.000 bagi pelaku, dan bila ketahuan ia kehilangan bonus Rp 150.000. (a) Berapa peluang pemeriksaan minimum? (b) Sebutkan dua hal yang tidak ditangkap hitungan ini.

**B5.** Garansi memberi tambahan penerimaan Rp 900.000 untuk 1.500 unit. Biaya per klaim Rp 5.000. (a) Pada tingkat rusak berapa garansi menjadi impas? (b) Produsen baik rusak 3%, produsen buruk 9%. Apakah garansi ini memisahkan keduanya?

### Bagian C: Kasus

**C1. "Reseller yang banting harga."** Sebuah produsen lilin hias fiktif memberi reseller komisi besar per unit terjual. Beberapa reseller menjual di bawah harga anjuran dan menjanjikan barang yang tidak bisa dipenuhi. Analisis masalah insentifnya dan rancang perbaikan, dengan memperhatikan batas hukum pengaturan harga jual kembali (cek aturan terbaru).

**C2. "Bonus selesai tepat waktu."** Studio Kanvas fiktif memberi bonus kepada pengembang kalau fitur selesai sesuai tanggal. Tiga bulan kemudian, hampir semua tepat waktu, tetapi keluhan bug naik dan estimasi jadi jauh lebih panjang. Jelaskan dua fenomena yang terjadi dan rancang ulang aturannya.

## Tugas Lapangan: Peta Siapa Tahu Apa

Alokasikan dua sampai tiga minggu.

> Jelaskan tujuanmu kepada ayahmu dan karyawan: melindungi usaha dan meringankan beban orang yang paling tahu, bukan memeriksa siapa pun. Jangan merekam tanpa izin. Catatan resep dan supplier bersifat rahasia.

### Langkah 1: Inventaris pengetahuan

Buat tabel: pengetahuan, siapa yang memegang, sudah tertulis atau belum, akibat kalau orang itu tidak ada selama sebulan, dan prioritas.

### Langkah 2: Satu proses

Pilih satu proses berprioritas tinggi. Amati, rekam bila diizinkan, tulis langkahnya, lalu minta pemegang ilmu mengoreksi. Coba jalankan sendiri dengan pendampingan.

### Langkah 3: Satu insentif yang sudah ada

Temukan satu insentif yang sekarang berlaku, resmi atau tidak. Tanyakan: perilaku apa yang sebenarnya didorongnya? Jalankan daftar periksa anti-akal di 8.6. Jangan mengubahnya dulu.

### Langkah 4: Satu hubungan luar

Pilih satu supplier atau pelanggan tempo. Tulis apa yang tidak kamu ketahui tentang mereka dan satu cara screening yang sopan.

### Langkah 5: Usulan satu halaman

Usulkan satu perubahan kecil, ukuran keberhasilannya, risikonya, dan kapan ditinjau. Kirim ke Claude sebagai dosen. Samarkan resep dan nama.

## Bacaan Lanjutan

- Robert S. Pindyck dan Daniel L. Rubinfeld, *Microeconomics*. Bab tentang pasar dengan informasi asimetris.
- George A. Akerlof, "The Market for Lemons", *Quarterly Journal of Economics*, 1970.
- Paul Milgrom dan John Roberts, *Economics, Organization and Management*.
- Carl Shapiro dan Hal R. Varian, *Information Rules*. Jembatan ke bab berikutnya.

Di bab berikutnya kamu akan melihat ekonomi produk digital: network effect, platform, dan biaya marginal yang mendekati nol.
