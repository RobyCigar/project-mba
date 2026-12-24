# Bab 3. Ekonomi per Unit AI

> AIM2 Ekonomi dan Model Bisnis AI. Siapkan spreadsheet, karena bab ini banyak berhitung. Semua harga, biaya, dan volume di bab ini adalah **angka ilustrasi (ilustrasi terpisah)**. Harga model AI berubah cepat, jadi untuk keputusan nyata cek yang terbaru di halaman harga penyedia.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Memilih "unit" yang tepat untuk menghitung ekonomi sebuah fitur atau produk AI.
2. Menjelaskan apa itu token dan menghitung biaya inferensi satu tugas dari jumlah token dan harga per juta token.
3. Menghitung biaya per unit secara lengkap, termasuk percobaan ulang, biaya pihak ketiga, dan pengawasan manusia.
4. Menghitung margin kotor per pelanggan dan menunjukkan bagaimana pengguna berat mengubahnya.
5. Membandingkan tuas penurunan biaya beserta harga yang harus dibayar masing-masing.
6. Menghitung titik impas produk AI dan menguji sensitivitasnya terhadap asumsi yang paling rapuh.

Kalau di akhir bab kamu bisa menjawab "satu tugas ini sebenarnya memakan biaya berapa, dan pada pemakaian berapa pelanggan ini membuat kita rugi", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Perkirakan satu sampai dua minggu. Baca 3.1 sampai 3.3 sambil mencatat istilah. Mulai 3.4, buat satu spreadsheet dengan kolom asumsi terpisah dari kolom hitungan, lalu bangun ulang contoh Studio Kanvas dari nol. Setelah angkamu cocok, ubah satu asumsi setiap kali dan amati margin bergerak. Latihan mengutak-atik asumsi itu lebih berharga daripada menghafal rumus. Kalau kamu belum nyaman dengan margin kontribusi dan titik impas, buka lagi C02 Managerial Accounting sebentar. Bab 1 dan 2 matkul ini sudah membahas apa itu model bahasa dan di mana posisi tiap pemain di rantai nilai, jadi bab ini tidak mengulanginya.

## 3.1 Mengapa Biaya per Unit Penting di AI

Di software tradisional, ada anggapan yang cukup lama bertahan: setelah produk jadi, melayani satu pengguna tambahan hampir gratis. Server dan penyimpanan memang ada biayanya, tetapi kecil dibanding harga langganan. Akibatnya banyak pendiri software terbiasa berpikir dalam urutan "cari pengguna dulu, biaya belakangan".

Produk berbasis AI generatif sering tidak mengikuti anggapan itu. Setiap kali pengguna menekan tombol, ada komputasi yang dijalankan dan ditagih. Proses menjalankan model untuk menghasilkan jawaban disebut **inferensi** (inference). Semakin sering dipakai, semakin besar tagihan. Semakin panjang teks yang dibaca dan ditulis model, semakin besar lagi. Selain itu, hasil AI bisa salah, sehingga sering perlu ada manusia yang memeriksa. Waktu manusia itu juga bertambah seiring volume.

Jadi ada tiga sifat yang perlu kamu pegang:

- **Biaya variabel nyata.** Satu pengguna tambahan menambah biaya yang terukur.
- **Biaya tidak seragam antar pengguna.** Pengguna yang mengunggah dokumen panjang bisa puluhan kali lebih mahal daripada yang hanya bertanya singkat.
- **Biaya tersembunyi di luar tagihan model.** Pemeriksaan, koreksi, dan dukungan pelanggan bisa lebih besar daripada tagihan model itu sendiri.

Produk yang laku keras bisa tetap merugi kalau setiap penjualan membawa biaya lebih besar daripada pendapatan. Orang sering berkata "nanti harga model turun". Harga model memang bisa berubah, tetapi kamu tidak mengendalikan arah dan waktunya, dan pesaing menikmati penurunan yang sama. Jangan menjadikan harapan itu satu-satunya rencana.

### Hubungan dengan yang sudah kamu pelajari

Kalau kamu sudah mengerjakan C02, kamu kenal biaya variabel, biaya tetap, margin kontribusi, dan titik impas. Ekonomi per unit AI memakai alat yang sama. Yang baru adalah sumber biayanya dan betapa lebarnya sebaran pemakaian antar pelanggan.

## 3.2 Memilih Unit

**Unit ekonomi** (unit economics) adalah cara melihat pendapatan dan biaya pada satu satuan terkecil yang bermakna. Salah memilih unit membuat hitungan tampak rapi tetapi tidak berguna.

| Calon unit | Cocok untuk | Kelemahan |
|---|---|---|
| Satu panggilan model | Mengoptimalkan teknis | Pelanggan tidak membeli "panggilan" |
| Satu tugas selesai | Membandingkan dengan cara manual | Perlu definisi "selesai" yang jelas |
| Satu pelanggan per bulan | Harga langganan | Menyembunyikan pengguna berat |
| Satu hasil bisnis | Harga berbasis hasil | Sulit dibuktikan penyebabnya |

Saran praktisnya: hitung **dua tingkat**. Tingkat pertama adalah biaya per tugas selesai, karena di situlah biaya terjadi. Tingkat kedua adalah margin per pelanggan per bulan, karena di situlah uang masuk. Jembatan antara keduanya adalah volume tugas per pelanggan.

Definisikan "tugas selesai" sebelum menghitung. Untuk asisten balas pesan, tugas selesai bisa berarti satu percakapan pelanggan dari pertanyaan pertama sampai ditutup, bukan satu balasan. Untuk peringkas rapat, tugas selesai adalah satu ringkasan yang diterima pengguna tanpa harus dibuat ulang. Perhatikan frasa "tanpa harus dibuat ulang". Kalau dari sepuluh ringkasan tiga dibuang, biaya sepuluh percobaan harus ditanggung tujuh hasil yang dipakai.

```
Biaya per hasil yang dipakai = Total biaya semua percobaan / Jumlah hasil yang dipakai
```

## 3.3 Token dan Cara Penagihan

Model bahasa tidak membaca kata per kata. Ia memecah teks menjadi potongan yang disebut **token**. Satu token bisa berupa satu kata pendek, sebagian kata, atau tanda baca. Jumlah token untuk teks yang sama berbeda antar model dan antar bahasa. Teks bahasa Indonesia bisa memakai jumlah token yang berbeda dari terjemahan Inggrisnya. Jangan menebak dengan rasio yang kamu dengar dari orang. Ukur dengan contoh teks milikmu memakai alat penghitung token atau laporan pemakaian dari penyedia.

Penyedia model yang dipakai lewat **API** (application programming interface, pintu untuk program memanggil layanan lain) umumnya menagih per juta token, dengan harga berbeda untuk:

- **Token input**: semua yang kamu kirim ke model, termasuk instruksi sistem, dokumen rujukan, riwayat percakapan, dan pertanyaan pengguna.
- **Token output**: teks yang dihasilkan model. Biasanya lebih mahal per token daripada input.

Beberapa penyedia juga menawarkan hal berikut. Nama dan syaratnya berbeda-beda, jadi cek yang terbaru.

- **Cache prompt**: bagian input yang berulang ditagih lebih murah.
- **Batch**: pekerjaan yang tidak mendesak diproses belakangan dengan tarif lebih rendah.
- **Tingkatan model**: model kecil yang murah dan cepat, model besar yang lebih mahal dan umumnya lebih mampu.
- **Tarif tambahan**: untuk gambar, audio, pencarian, atau alat tertentu.

Ada cara lain mengakses AI: berlangganan aplikasi per pengguna, atau menjalankan model sendiri di server sewaan. Berlangganan membuat biaya terlihat tetap tetapi biasanya dibatasi kuota. Menjalankan sendiri mengubah biaya variabel menjadi biaya tetap (sewa mesin dan orang yang merawatnya), yang baru masuk akal kalau volumenya tinggi dan stabil. Untuk tim dua sampai tiga orang, API biasanya titik mulai yang paling sederhana, dan itu yang dipakai di bab ini.

### Jebakan yang sering luput

Input hampir selalu lebih besar daripada yang dibayangkan. Pertanyaan pengguna mungkin hanya 30 kata, tetapi program mengirim instruksi panjang, katalog produk, dan seluruh riwayat percakapan. Pada percakapan bertahap, riwayat yang dikirim ulang membesar di setiap giliran. Fitur "agen" yang merencanakan lalu memanggil model berkali-kali untuk satu permintaan bisa melipatgandakan token tanpa terlihat oleh pengguna.

## 3.4 Menghitung Biaya Inferensi

Rumus dasarnya:

```
Biaya satu panggilan = (token input x harga input per juta / 1.000.000)
                     + (token output x harga output per juta / 1.000.000)

Biaya satu tugas     = biaya per panggilan x jumlah panggilan x (1 + tingkat percobaan ulang)
```

**Percobaan ulang** (retry) mencakup panggilan yang gagal, jawaban yang dibuang pengguna, dan jawaban yang ditolak pemeriksaan otomatis lalu dibuat lagi.

### Contoh Studio Kanvas: Balas Cepat

Studio Kanvas (fiktif) sedang merancang produk bernama Balas Cepat. Produk ini menyusun draf balasan pesan pelanggan untuk toko kecil. Sinta merancang isinya, Bayu membangun sistemnya, dan Raka menghitung apakah ini layak dijual.

Unit: satu percakapan. Rata-rata satu percakapan butuh 4 panggilan model. Setiap panggilan membawa:

| Komponen input | Token |
|---|---|
| Instruksi sistem | 1.500 |
| Potongan katalog dan aturan toko | 2.000 |
| Riwayat percakapan | 800 |
| Pesan pelanggan | 200 |
| Total input per panggilan | 4.500 |

Output rata-rata 300 token per panggilan. Untuk satu percakapan: input 18.000 token, output 1.200 token.

Ada dua pilihan model fiktif dengan harga ilustrasi:

| Model | Harga input per juta token | Harga output per juta token |
|---|---|---|
| Model Hemat | Rp 5.000 | Rp 20.000 |
| Model Kuat | Rp 50.000 | Rp 250.000 |

Hitungan per percakapan:

```
Model Hemat: input  18.000 x 5.000 / 1.000.000   = Rp 90
             output  1.200 x 20.000 / 1.000.000  = Rp 24
             jumlah                              = Rp 114
             dengan percobaan ulang 10%          = Rp 125,4

Model Kuat : input  18.000 x 50.000 / 1.000.000  = Rp 900
             output  1.200 x 250.000 / 1.000.000 = Rp 300
             jumlah                              = Rp 1.200
             dengan percobaan ulang 10%          = Rp 1.320
```

Model Kuat sekitar 10,5 kali lebih mahal untuk pekerjaan yang sama. Apakah mutunya sepadan adalah pertanyaan pengukuran, dan cara mengukurnya dibahas di bab 8. Yang penting di sini: pilihan model adalah keputusan ekonomi, bukan hanya teknis.

Perhatikan juga komposisinya. Pada Model Hemat, input menyumbang Rp 90 dari Rp 114, sekitar 79 persen. Kalau mau menghemat, yang pertama dirapikan adalah apa yang dikirim ke model, bukan panjang jawabannya.

### Riwayat yang membesar

Angka riwayat 800 token di atas adalah rata-rata. Pada percakapan bertahap, setiap giliran mengirim ulang giliran sebelumnya. Misalkan bagian yang tetap 3.700 token (instruksi, katalog, pesan), dan riwayat mulai 200 token lalu bertambah 400 token setiap panggilan. Pada 4 panggilan, riwayatnya 200, 600, 1.000, dan 1.400, rata-rata 800, persis seperti tabel tadi.

Sekarang bayangkan pembeli yang banyak bertanya sehingga terjadi 10 panggilan.

```
Input  : (10 x 3.700) + (200 + 600 + ... + 3.800) = 37.000 + 20.000 = 57.000 token
Output : 10 x 300 = 3.000 token
Biaya  : 57.000 x 5.000 / 1.000.000 + 3.000 x 20.000 / 1.000.000 = Rp 345
Dengan percobaan ulang 10%                                        = Rp 379,5
```

Jumlah panggilan naik 2,5 kali, tetapi biayanya naik sekitar 3 kali. Kalau percakapannya lebih panjang lagi, selisih itu makin lebar. Tiga cara menahannya: hanya mengirim beberapa giliran terakhir, meringkas riwayat lama, atau menyerahkan percakapan ke manusia setelah jumlah giliran tertentu. Ketiganya perlu diuji, karena model yang lupa bisa menanyakan hal yang sama dua kali dan membuat pembeli kesal.

### Alur bertahap dan agen

Makin banyak fitur dibuat sebagai rangkaian langkah: mengklasifikasi pesan, mencari data, menyusun jawaban, lalu memeriksa jawaban. Setiap langkah bisa menjadi panggilan terpisah. Pada **agen**, yaitu sistem yang memilih sendiri langkah berikutnya, jumlah panggilan tidak pasti dan bisa melingkar. Untuk menghitungnya, jangan memakai jumlah langkah yang kamu rancang. Ambil catatan dari 50 sampai 100 tugas nyata, lalu lihat jumlah panggilan rata-rata dan yang tertinggi. Pasang juga batas keras jumlah langkah dan batas pengeluaran harian, supaya satu kesalahan program tidak menghasilkan tagihan besar dalam semalam.

### Mengukur, bukan menebak

Sejak hari pertama, catat untuk setiap panggilan: nama fitur, pelanggan, model, token input, token output, apakah percobaan ulang, dan waktunya. Dengan latar sistem informasimu, ini pekerjaan yang akrab. Tanpa catatan itu, tagihan bulanan hanya memberi tahu totalnya, tidak memberi tahu siapa dan apa yang menghabiskannya. Hati-hati menyimpan isi percakapan di log, karena bisa berisi data pribadi (cek aturan terbaru). Untuk hitungan biaya, angka token sudah cukup.

## 3.5 Biaya Lain di Luar Model

Tagihan model hanya satu baris. Daftar periksa berikut membantu supaya tidak ada yang terlewat.

| Jenis biaya | Contoh | Sifat |
|---|---|---|
| Kanal dan pihak ketiga | Biaya pesan, transkripsi audio, pencarian, pembayaran | Per tugas atau per transaksi |
| Infrastruktur | Server, basis data, penyimpanan, pencatatan log | Sebagian tetap, sebagian per tugas |
| Evaluasi dan pemantauan | Menguji ulang kualitas, memeriksa sampel | Keduanya |
| Dukungan pelanggan | Menjawab keluhan, membantu pengaturan | Per pelanggan |
| Orientasi pelanggan (onboarding) | Menyiapkan katalog dan aturan toko | Sekali per pelanggan |
| Pemeliharaan | Memperbaiki saat model atau kanal berubah | Tetap |

Untuk Balas Cepat, Raka menambahkan dua biaya per percakapan: kanal pesan Rp 150 dan pencatatan log serta pemantauan Rp 25. Angka kanal pesan sangat tergantung penyedia dan kebijakannya, jadi untuk rencana nyata cek yang terbaru.

Onboarding sering dilupakan karena tidak muncul tiap bulan. Kalau menyiapkan satu toko makan 3 jam kerja, biaya itu nyata. Cara memperlakukannya: tagih sebagai biaya pemasangan, atau masukkan ke biaya memperoleh pelanggan dan pastikan margin bulanan bisa menutupnya dalam waktu yang masuk akal. Soal ini dibahas lagi di bab 4.

## 3.6 Biaya Pengawasan Manusia

Ini bagian yang paling sering dihilangkan dari presentasi penjualan. **Pengawasan manusia** (human in the loop) berarti ada orang yang memeriksa, menyetujui, mengoreksi, atau mengambil alih hasil AI. Di bab ini kita hanya menghitung biayanya. Bagaimana menentukan tingkat pemeriksaan yang aman berdasarkan mutu dan risiko dibahas di bab 8.

```
Biaya pengawasan per tugas = (porsi diperiksa x menit periksa x biaya per menit)
                           + (porsi dikoreksi x menit koreksi x biaya per menit)
```

**Biaya per menit** harus memakai biaya penuh orang tersebut, bukan hanya gaji pokok: tambahkan tunjangan, waktu jeda, dan waktu rapat. Orang yang dibayar 8 jam tidak memeriksa selama 8 jam penuh.

Untuk Balas Cepat: 20 persen percakapan diperiksa selama 2 menit, dan 5 persen percakapan butuh koreksi 6 menit. Biaya pemeriksa Rp 30.000 per jam, atau Rp 500 per menit.

```
Periksa : 20% x 2 menit x Rp 500 = Rp 200
Koreksi :  5% x 6 menit x Rp 500 = Rp 150
Total pengawasan per percakapan  = Rp 350
```

### Biaya lengkap per percakapan

| Komponen | Model Hemat (Rp) | Porsi |
|---|---|---|
| Inferensi termasuk percobaan ulang | 125,4 | 19% |
| Kanal pesan | 150 | 23% |
| Log dan pemantauan | 25 | 4% |
| Pengawasan manusia | 350 | 54% |
| Total biaya variabel | 650,4 | 100% |

Lihat baris pengawasan. Lebih dari separuh biaya variabel adalah manusia. Kalau Bayu menghabiskan sebulan untuk menurunkan tagihan model 30 persen, penghematannya sekitar Rp 38 per percakapan. Kalau Sinta berhasil membuat draf yang cukup baik sehingga porsi yang diperiksa turun separuh, penghematannya Rp 100. Urutan prioritas seharusnya mengikuti besarnya biaya, bukan mengikuti bagian yang paling menarik secara teknis.

### Siapa yang menanggung pengawasan

Pengawasan bisa dilakukan oleh tim Studio Kanvas atau oleh staf toko. Kalau staf toko yang memeriksa draf sebelum dikirim, biaya Rp 350 keluar dari pembukuan studio, tetapi tidak hilang. Ia berpindah ke pelanggan, yang akan memasukkannya dalam penilaian apakah produk ini menghemat waktu. Kamu boleh memilih siapa yang menanggung, asalkan jujur menghitungnya dari sisi pelanggan juga.

### Biaya kesalahan yang lolos

Ada biaya ketiga: kesalahan yang tidak tertangkap. Draf yang menyebut harga salah bisa berujung pada toko menanggung selisih, pelanggan kecewa, atau sengketa. Rumus perkiraannya:

```
Biaya harapan kesalahan lolos = peluang lolos per tugas x kerugian rata-rata per kejadian
```

Kalau peluangnya 0,2 persen dan kerugian rata-rata Rp 100.000, biaya harapannya Rp 200 per percakapan. Angka ini tidak masuk tabel di atas karena sulit diukur dan penanggungnya bergantung pada kontrak. Namun jangan menganggapnya nol. Di pekerjaan berisiko tinggi, misalnya kesehatan atau keuangan, angka ini bisa menentukan apakah otomatisasi layak sama sekali.

## 3.7 Margin Kotor per Pelanggan

**Margin kotor** (gross margin) adalah pendapatan dikurangi biaya langsung untuk menghasilkan dan mengirim layanan, dibagi pendapatan. Biaya langsung itu sering disebut **COGS** (cost of goods sold) atau biaya pokok layanan. Biaya penjualan, pemasaran, pengembangan fitur baru, dan administrasi umum ada di bawah garis margin kotor.

```
Margin kotor % = (Pendapatan - Biaya pokok layanan) / Pendapatan x 100%
```

Batas antara biaya pokok dan biaya operasional tidak selalu tegas. Waktu developer untuk menjaga sistem tetap jalan lebih dekat ke biaya pokok atau biaya tetap produk, sedangkan waktu untuk fitur baru adalah pengembangan. Tulis pilihanmu dan pakai secara konsisten. Perlakuan akuntansi yang resmi mengikuti standar yang berlaku, cek yang terbaru.

### Paket Balas Cepat

Harga rencana: Rp 750.000 per toko per bulan, sampai 600 percakapan. Selain biaya variabel, setiap toko memakan biaya tetap per pelanggan sebesar Rp 120.000 per bulan (porsi hosting dan 2 jam dukungan). Pemakaian tipikal 400 percakapan.

| Pemakaian per bulan | 200 | 400 | 600 |
|---|---|---|---|
| Pendapatan (Rp) | 750.000 | 750.000 | 750.000 |
| Biaya variabel (Rp) | 130.080 | 260.160 | 390.240 |
| Biaya per pelanggan (Rp) | 120.000 | 120.000 | 120.000 |
| Total biaya pokok (Rp) | 250.080 | 380.160 | 510.240 |
| Margin kotor (Rp) | 499.920 | 369.840 | 239.760 |
| Margin kotor (%) | 66,7% | 49,3% | 32,0% |

Harga sama, margin berbeda dua kali lipat hanya karena pemakaian. Kalau batas 600 tidak ada dan sebuah toko ramai memakai 1.500 percakapan, biaya pokoknya Rp 1.095.600 dan studio rugi Rp 345.600 pada toko itu setiap bulan. Batas pemakaian bukan sikap pelit, melainkan pagar ekonomi.

### Dengan Model Kuat

Kalau semua percakapan memakai Model Kuat dan porsi pemeriksaan bisa turun menjadi 10 persen dengan koreksi 2 persen (asumsi ilustrasi), biaya pengawasan menjadi Rp 100 + Rp 60 = Rp 160. Biaya variabel menjadi 1.320 + 150 + 25 + 160 = Rp 1.655. Pada 400 percakapan, biaya pokok Rp 782.000, lebih besar daripada harga. Margin kotornya sekitar minus 4,3 persen. Mutu yang lebih baik tidak otomatis membayar dirinya sendiri. Model Kuat baru masuk akal kalau harga bisa dinaikkan, atau hanya dipakai untuk sebagian percakapan yang sulit.

## 3.8 Pengguna Berat dan Sebaran Pemakaian

Rata-rata bisa menipu. Misalkan sepuluh pelanggan, sembilan memakai 200 percakapan dan satu memakai 2.200. Rata-ratanya 400, sama persis dengan asumsi Raka, tetapi satu pelanggan itu membuat rugi besar kalau tidak ada batas, sementara sembilan lainnya menutupinya. Kalau kemudian studio menjual ke segmen toko ramai, rata-rata bergeser dan seluruh hitungan runtuh.

Karena itu, lihat sebaran, bukan hanya rata-rata:

- Berapa **median** pemakaian (nilai tengah)?
- Berapa pemakaian di kelompok 10 persen teratas?
- Berapa porsi total biaya yang dihabiskan kelompok itu?
- Apakah pelanggan berat juga bersedia membayar lebih?

Pengguna berat bukan musuh. Sering kali merekalah yang paling merasakan manfaat produk. Masalahnya bukan pemakaian tinggi, melainkan harga yang tidak mengikuti pemakaian. Pilihan struktur harga untuk mengatasinya dibahas di bab 4.

Studio belum punya pelanggan, jadi sebaran pemakaian belum diketahui. Cara jujurnya: tulis asumsi sebaran, tandai sebagai dugaan, lalu ukur di uji coba. Cara merancang uji coba yang baik dibahas di bab 7.

## 3.9 Tuas Menurunkan Biaya

Setiap penghematan punya harga. Tabel berikut membantu kamu menanyakannya.

| Tuas | Yang dihemat | Harga yang mungkin dibayar |
|---|---|---|
| Memendekkan instruksi dan konteks | Token input | Jawaban kehilangan informasi |
| Cache prompt | Input berulang | Syarat teknis penyedia, manfaat kecil kalau jarang berulang |
| Batch | Tarif inferensi | Hasil tidak langsung tersedia |
| Model lebih kecil | Tarif inferensi | Mutu bisa turun, koreksi naik |
| Routing (mudah ke model murah, sulit ke model kuat) | Tarif rata-rata | Perlu aturan pemilah yang bisa salah |
| Membatasi panjang output | Token output | Jawaban terpotong |
| Mengurangi porsi pemeriksaan | Waktu manusia | Lebih banyak kesalahan lolos |
| Antarmuka periksa yang lebih cepat | Waktu manusia | Biaya pengembangan |

**Routing** artinya sistem memilih model berdasarkan jenis permintaan. Untuk Balas Cepat, kalau 80 persen percakapan ke Model Hemat dan 20 persen ke Model Kuat, biaya inferensi rata-rata:

```
80% x Rp 125,4 + 20% x Rp 1.320 = Rp 364,32
```

Itu hampir tiga kali lipat biaya Model Hemat saja. Dengan biaya lain tetap, biaya variabel menjadi Rp 889,32 dan margin kotor pada 400 percakapan turun dari 49,3 persen menjadi sekitar 36,6 persen. Routing menghemat dibanding memakai Model Kuat untuk semua, tetapi menambah biaya dibanding memakai Model Hemat untuk semua. Selalu sebutkan pembandingnya.

Sebaliknya, dua perubahan yang lebih murah:

- Memendekkan input per panggilan dari 4.500 menjadi 3.000 token membuat inferensi turun dari Rp 125,4 menjadi Rp 92,4. Margin kotor naik dari 49,3 persen menjadi sekitar 51,1 persen.
- Menurunkan porsi pemeriksaan dari 20 persen menjadi 10 persen membuat biaya variabel Rp 550,4. Margin kotor menjadi sekitar 54,6 persen.

Tuas kedua lebih kuat, tetapi juga lebih berisiko. Jangan menurunkan pemeriksaan hanya karena spreadsheet memintanya. Turunkan setelah ada bukti mutu.

## 3.10 Titik Impas dan Sensitivitas

Margin kotor positif belum berarti produk menguntungkan. Ada biaya tetap produk yang harus ditutup: pemeliharaan, alat kerja, dan waktu orang yang tidak bergantung pada jumlah pelanggan.

Untuk Balas Cepat: pemeliharaan 40 jam x Rp 100.000 = Rp 4.000.000, ditambah alat dan langganan Rp 1.000.000. Total Rp 5.000.000 per bulan. Margin kontribusi per pelanggan pada 400 percakapan adalah Rp 369.840.

```
Titik impas = Rp 5.000.000 / Rp 369.840 = 13,5 pelanggan, dibulatkan naik menjadi 14
```

Empat belas toko hanya untuk tidak rugi setiap bulan, belum mengembalikan biaya membangun produk dan belum membayar upaya penjualan. Pertanyaan berikutnya untuk Raka: seberapa realistis tiga orang memperoleh dan melayani 30 toko?

### Uji sensitivitas

**Analisis sensitivitas** berarti mengubah satu asumsi dan melihat akibatnya pada hasil. Basis: 400 percakapan, margin kotor 49,3 persen.

| Perubahan asumsi | Margin kotor |
|---|---|
| Harga model turun separuh | 52,7% |
| Porsi pemeriksaan turun menjadi 10% | 54,6% |
| Pemakaian naik menjadi 600 | 32,0% |
| Biaya pengawasan naik dua kali lipat | 30,6% |

Harga model turun separuh hanya menambah sekitar tiga poin. Pengawasan naik dua kali lipat menghapus hampir 19 poin. Artinya, asumsi yang paling perlu dibuktikan bukan harga model, melainkan seberapa sering dan seberapa lama manusia harus turun tangan. Kesimpulan ini berlaku untuk angka di contoh ini. Produk dengan dokumen panjang dan tanpa pemeriksaan manusia bisa sebaliknya, didominasi biaya model. Karena itu, hitung sendiri setiap kali.

### Kurs

Kalau penyedia menagih dalam dolar dan kamu menjual dalam rupiah, perubahan kurs langsung menggeser biaya. Tambahkan kurs sebagai asumsi terpisah di spreadsheet dan uji skenario rupiah melemah. Risiko perubahan harga dan ketergantungan pada penyedia dibahas lebih dalam di bab 6.

### Gambaran sebulan pada 30 pelanggan

Titik impas menjawab kapan tidak rugi. Raka juga ingin tahu seperti apa bentuk bulanannya kalau target 30 toko tercapai, masing-masing 400 percakapan.

| Baris | Perhitungan | Rupiah per bulan |
|---|---|---|
| Pendapatan | 30 x 750.000 | 22.500.000 |
| Biaya variabel | 30 x 400 x 650,4 | 7.804.800 |
| Biaya per pelanggan | 30 x 120.000 | 3.600.000 |
| Margin kotor | pendapatan dikurangi dua baris di atas | 11.095.200 |
| Biaya tetap produk | pemeliharaan dan alat | 5.000.000 |
| Sisa sebelum penjualan dan pengembangan | | 6.095.200 |

Sisa sekitar Rp 6,1 juta masih harus membayar pencarian pelanggan baru, pengganti pelanggan yang berhenti, dan fitur baru. Perhatikan juga beban kerjanya. Pemeriksaan untuk 12.000 percakapan adalah 20 persen x 2 menit ditambah 5 persen x 6 menit, rata-rata 0,7 menit per percakapan, atau 8.400 menit, sama dengan 140 jam per bulan. Itu hampir satu orang penuh. Dukungan menambah 60 jam dan pemeliharaan 40 jam. Spreadsheet yang untung bisa tetap mustahil dijalankan oleh tiga orang yang juga punya proyek klien. Karena itu, hitung **jam**, bukan hanya rupiah.

### Biaya membangun

Semua hitungan di atas belum memasukkan biaya membuat produk. Kalau Bayu butuh 300 jam dengan nilai Rp 100.000 per jam, ada Rp 30.000.000 yang harus kembali. Dengan sisa Rp 6,1 juta per bulan pada 30 toko, butuh sekitar 5 bulan, dan itu pun baru dimulai setelah 30 toko tercapai. Biaya yang sudah terlanjur keluar tidak boleh menjadi alasan meneruskan produk yang unit ekonominya buruk. Namun sebelum membangun, biaya itu jelas harus masuk keputusan.

### Menyusun spreadsheet

Susunan yang rapi membuat asumsi mudah diperiksa orang lain. Pakai empat lembar:

1. **Asumsi**: satu baris per asumsi, berisi nilai, satuan, sumber, dan tanggal dicek. Hanya di sini angka diketik.
2. **Per tugas**: token, biaya inferensi, biaya pihak ketiga, dan pengawasan, semuanya rumus yang merujuk lembar Asumsi.
3. **Per pelanggan**: tabel margin untuk pemakaian ringan, tipikal, dan berat.
4. **Skenario**: jumlah pelanggan, biaya tetap, jam yang dibutuhkan, dan titik impas.

Kalau harga model berubah, kamu cukup mengganti satu sel. Kalau seseorang meragukan hasilnya, ia bisa menunjuk asumsi mana yang ia ragukan, dan diskusinya menjadi jauh lebih produktif.

## 3.11 Untuk Pelita Jaya: Pemakaian Internal

AI tidak harus dijual. Pelita Jaya (fiktif) bisa memakainya sendiri, misalnya membaca foto nota pembelian dan memasukkannya ke catatan stok. Unit: satu nota. Volume: 150 nota per bulan (ilustrasi terpisah).

Cara manual: 4 menit per nota, total 600 menit atau 10 jam. Dengan biaya staf Rp 20.000 per jam, Rp 200.000.

Cara dengan AI: biaya model Rp 80 per nota, setiap nota diperiksa 1 menit, dan 10 persen butuh perbaikan 5 menit. Ada langganan alat Rp 100.000 per bulan.

| Komponen | Perhitungan | Biaya (Rp) |
|---|---|---|
| Model | 150 x 80 | 12.000 |
| Waktu periksa dan perbaikan | (150 menit + 75 menit) = 3,75 jam x 20.000 | 75.000 |
| Langganan alat | tetap | 100.000 |
| Total | | 187.000 |

Penghematan di atas kertas Rp 13.000 per bulan. Nyaris tidak ada, belum menghitung waktu menyiapkan. Waktu yang dibebaskan 6,25 jam, dan itu baru bernilai kalau dipakai untuk hal lain yang berguna. Namun mungkin ada manfaat lain: data pembelian jadi rapi dan bisa dianalisis, atau harga bahan yang naik lebih cepat terlihat. Manfaat itu boleh dipertimbangkan, asalkan disebut sebagai manfaat yang belum diukur, bukan disulap menjadi angka. Sebelum ke AI, tanyakan juga apakah formulir sederhana di spreadsheet sudah cukup. Perhitungan balik modal yang lengkap dibahas di bab 7.

## Contoh Lengkap: Peringkas Rapat

Bayu mengusulkan produk kedua, Ringkas Rapat. Satu jam rekaman diubah menjadi teks lalu diringkas (semua angka ilustrasi terpisah).

```
Transkripsi 1 jam audio                       = Rp 6.000
Ringkasan dengan Model Kuat:
  input  15.000 token x Rp 50.000 / 1.000.000  = Rp 750
  output  1.000 token x Rp 250.000 / 1.000.000 = Rp 250
Total per jam rekaman                          = Rp 7.000
```

Tanpa pemeriksaan manusia dari studio, karena pengguna memeriksa sendiri. Di sini tagihan pihak ketiga, yaitu transkripsi, mendominasi: 6.000 dari 7.000, sekitar 86 persen. Mengganti model ringkasan dengan yang lebih murah hampir tidak berpengaruh. Menegosiasikan atau mengganti layanan transkripsi jauh lebih penting. Struktur biaya tiap produk berbeda, jadi jangan membawa kesimpulan dari satu produk ke produk lain.

### Apa yang berubah kalau penggunanya juga memeriksa

Ringkas Rapat tampak bebas biaya pengawasan karena studio tidak memeriksa ringkasan. Dari sisi pengguna, hitungannya lain. Misalkan membaca dan memperbaiki ringkasan memakan 10 menit per jam rapat, sedangkan membuat catatan sendiri memakan 30 menit. Penghematan bersihnya 20 menit per jam rapat, bukan 30. Pada pengguna median dengan 6 jam rapat, itu 2 jam per bulan. Kalau nilai waktunya Rp 50.000 per jam (ilustrasi), manfaatnya Rp 100.000, lebih kecil daripada harga Rp 150.000. Pengguna ini kemungkinan berhenti, walaupun margin kotor studio pada dirinya 72 persen.

Jadi ada dua hitungan yang harus lolos sekaligus. Penjual perlu margin, pembeli perlu manfaat yang lebih besar daripada harga ditambah waktu yang ia keluarkan. Produk yang hanya lolos di salah satunya tidak bertahan lama.

### Membandingkan dengan cara manual secara adil

Waktu membandingkan biaya AI dengan biaya manusia, bandingkan hasil yang mutunya setara. Catatan manual yang berantakan dan ringkasan rapi bukan barang yang sama, begitu juga sebaliknya kalau ringkasan AI melewatkan keputusan penting. Masukkan juga waktu tunggu, waktu memperbaiki, dan kerugian kalau ada yang salah. Lalu tanyakan apakah waktu yang dibebaskan benar-benar akan terpakai. Sepuluh menit yang tersebar di sepanjang hari jarang berubah menjadi penghematan uang.

## Latihan Terpandu: Membaca Pesanan Tertulis

Sebelum studi kasus, coba hitung sendiri contoh ini. Tutup penyelesaiannya dengan kertas, lalu cocokkan. Studio Kanvas diminta membaca pesanan tertulis yang dikirim sebagai dokumen dan memasukkannya ke sistem klien (ilustrasi terpisah).

Datanya: setiap dokumen diproses dua panggilan Model Hemat, satu untuk mengambil isi dan satu untuk memeriksa. Tiap panggilan membawa 8.000 token input dan menghasilkan 1.000 token output. Percobaan ulang 10 persen. Sebanyak 25 persen dokumen diperiksa orang selama 3 menit, dan 8 persen dikoreksi selama 8 menit. Biaya orang Rp 600 per menit. Harga ke klien Rp 2.500 per dokumen.

Penyelesaian:

```
Satu panggilan   : 8.000 x 5.000 / 1.000.000 + 1.000 x 20.000 / 1.000.000 = Rp 60
Inferensi        : 60 x 2 panggilan x 1,1                                 = Rp 132
Pemeriksaan      : 25% x 3 menit x 600                                    = Rp 450
Koreksi          : 8% x 8 menit x 600                                     = Rp 384
Biaya variabel   : 132 + 450 + 384                                        = Rp 966
Margin           : (2.500 - 966) / 2.500                                  = 61,4%
```

Margin 61,4 persen ini belum memuat biaya per pelanggan dan biaya tetap, jadi lebih tepat disebut margin kontribusi per dokumen. Tagihan model hanya sekitar 14 persen dari biaya variabel.

Sekarang pikirkan tiga hal. Pertama, dokumen dengan tulisan tangan atau foto buram bisa membuat porsi koreksi jauh lebih tinggi daripada 8 persen. Minta contoh dokumen asli, termasuk yang paling jelek, sebelum memberi harga. Kedua, kalau panggilan pemeriksa otomatis berhasil menurunkan porsi yang diperiksa orang, tambahan Rp 66 per dokumen itu sangat murah. Kalau tidak menurunkan apa-apa, ia hanya biaya. Ketiga, kontrak perlu menyebut jenis dokumen yang dicakup, karena klien bisa mulai mengirim dokumen 20 halaman dengan harga yang sama.

## Kapan Berhenti Menghemat

Menekan biaya per unit bisa menjadi pekerjaan tanpa akhir. Bandingkan penghematan bulanan dengan jam yang dipakai untuk mendapatkannya. Misalkan pemendekan instruksi menghemat Rp 33 per percakapan pada 12.000 percakapan, sekitar Rp 396.000 per bulan. Kalau butuh 20 jam developer senilai Rp 2.000.000, uangnya kembali dalam sekitar lima bulan, itu pun kalau mutu tidak turun. Pada 1.000 percakapan per bulan, penghematannya hanya Rp 33.000 dan pekerjaan itu tidak layak dilakukan sekarang. Urutan yang sehat: pastikan produk berguna, ukur biayanya, pasang batas pengeluaran, lalu optimalkan baris terbesar ketika volumenya sudah cukup.

## Studi Kasus: "Sepuasnya" yang Tidak Sepuasnya

Studio Kanvas (fiktif) berencana menjual Ringkas Rapat seharga Rp 150.000 per pengguna per bulan, tanpa batas. Bayu berpendapat harga sederhana lebih mudah dijual. Raka meminta angka dulu. Biaya per jam rekaman Rp 7.000 seperti di atas, dan biaya lain diabaikan supaya fokus pada sebaran pemakaian.

Dugaan awal: pengguna median memakai 6 jam per bulan, pengguna berat memakai 40 jam.

| Jenis pengguna | Jam | Biaya (Rp) | Margin kotor |
|---|---|---|---|
| Median | 6 | 42.000 | 72,0% |
| Berat | 40 | 280.000 | -86,7% |

Dengan 100 pengguna, dua skenario campuran:

| Skenario | Komposisi | Pendapatan (Rp) | Biaya (Rp) | Margin kotor |
|---|---|---|---|---|
| A | 90 median, 10 berat | 15.000.000 | 6.580.000 | 56,1% |
| B | 75 median, 25 berat | 15.000.000 | 10.150.000 | 32,3% |

Sinta mengingatkan bahwa paket tanpa batas menarik justru bagi pengguna berat. Orang yang rapatnya sedikit mungkin memilih tidak berlangganan, sedangkan yang rapatnya sepanjang hari langsung mendaftar. Gejala ini sering disebut **adverse selection**: penawaranmu lebih menarik bagi pelanggan yang paling mahal dilayani.

Tim membahas tiga jalan:

1. Kuota 15 jam per bulan, kelebihan Rp 10.000 per jam. Pengguna 15 jam memakan biaya Rp 105.000 (margin 30 persen), dan setiap jam tambahan menyumbang Rp 3.000.
2. Harga naik menjadi Rp 300.000 tanpa batas. Pengguna 40 jam menjadi untung Rp 20.000, tetapi pengguna median mungkin pergi.
3. Dua paket: Dasar dengan kuota kecil dan Tim dengan kuota besar.

Pertanyaan diskusi:

1. Asumsi mana yang paling perlu diuji sebelum memilih, dan bagaimana mengujinya dengan murah?
2. Pada pemakaian berapa jam pengguna Rp 150.000 mulai merugikan? Jawab dengan hitungan.
3. Jalan mana yang kamu pilih, dan apa yang akan kamu katakan kepada pengguna berat?

Keputusan sementara Raka: uji coba dengan kuota yang longgar untuk mengukur pemakaian nyata, dengan batas keras supaya kerugian maksimal diketahui, dan harga final ditentukan setelah satu sampai dua bulan data.

## Membaca Klaim Biaya dari Penjual

Suatu hari kamu akan berada di sisi pembeli, atau timmu membawa proposal dari pihak lain. Kalimat seperti "biaya AI-nya hanya beberapa rupiah per chat" atau "menghemat 80 persen waktu" perlu ditanya lebih jauh.

- Beberapa rupiah itu per panggilan, per percakapan, atau per hasil yang dipakai?
- Apakah sudah termasuk percobaan ulang, biaya kanal, dan penyimpanan?
- Siapa yang memeriksa hasilnya, berapa menit, dan apakah waktunya sudah dihitung?
- Pada volume berapa harga itu berlaku, dan apa yang terjadi kalau volume kita sepersepuluhnya?
- Kalau harga model atau kanal berubah, siapa yang menanggung?
- Boleh tidak kami mencoba dengan 50 contoh dari data kami sendiri sebelum berkomitmen?

Penjual yang baik bisa menjawabnya atau mengakui belum tahu. Sebagai pemimpin, kamu tidak perlu menghitung token sendiri setiap kali, tetapi kamu harus bisa meminta orang yang kamu beri tugas untuk menunjukkan hitungan per unitnya dalam satu halaman. Format halaman itu sederhana: definisi unit, tabel komponen biaya, margin pada tiga tingkat pemakaian, dan dua asumsi yang paling belum terbukti.

## Tinjauan Bulanan Ekonomi per Unit

Hitungan yang dibuat sekali akan usang. Harga, perilaku pengguna, dan isi produk berubah. Jadwalkan tinjauan singkat sekali sebulan, sekitar 30 menit, dan minta satu orang menjadi pemiliknya. Di Studio Kanvas, Bayu menyiapkan angka pemakaian, Sinta melaporkan keluhan dan porsi koreksi, dan Raka memutuskan tindakan.

| Ukuran | Pertanyaan | Tanda perlu bertindak |
|---|---|---|
| Biaya per tugas selesai | Naik atau turun? | Naik tanpa fitur baru |
| Token input rata-rata | Apakah instruksi dan riwayat membengkak? | Naik terus |
| Porsi diperiksa dan dikoreksi | Sesuai asumsi? | Jauh di atas rencana |
| Pelanggan dengan margin negatif | Siapa dan mengapa? | Ada satu saja |
| Total tagihan penyedia | Cocok dengan jumlah catatan sendiri? | Selisih tidak bisa dijelaskan |
| Jam pengawasan | Masih sanggup dengan tim sekarang? | Mengganggu pekerjaan lain |

Setiap tinjauan berakhir dengan satu keputusan atau pernyataan bahwa tidak ada yang perlu diubah. Kalau sebuah angka tidak pernah mengubah keputusan apa pun, berhenti mengumpulkannya. Kebiasaan ini juga melatih tim berbicara dengan bahasa yang sama: bukan "modelnya mahal", melainkan "biaya per percakapan naik karena riwayat makin panjang".

## Kesalahan Umum

- **Hanya menghitung tagihan model.** Kanal, transkripsi, log, dukungan, dan pengawasan manusia sering lebih besar.
- **Menghitung input hanya dari pertanyaan pengguna.** Instruksi, dokumen, dan riwayat ikut dikirim dan ditagih.
- **Mengabaikan percobaan ulang dan hasil yang dibuang.** Biayanya tetap ditagih.
- **Memakai rata-rata sebagai pelanggan tipikal.** Sebaran pemakaian bisa sangat miring.
- **Menganggap waktu pemeriksaan gratis** karena dilakukan pendiri. Waktu pendiri adalah sumber daya paling terbatas.
- **Menyimpan harga model di kepala.** Catat di spreadsheet beserta tanggal pengecekan.
- **Menyamakan margin kotor dengan laba.** Biaya tetap, pengembangan, dan penjualan belum dikurangi.
- **Mengoptimalkan sebelum mengukur.** Cari baris biaya terbesar dulu.

## Rangkuman

Produk AI sering punya biaya variabel yang nyata dan tidak seragam. Mulailah dengan memilih unit, biasanya satu tugas selesai dan satu pelanggan per bulan. Biaya inferensi dihitung dari token input dan output, harga per juta token, jumlah panggilan, dan percobaan ulang. Di atasnya ada biaya pihak ketiga, infrastruktur, dukungan, dan pengawasan manusia, yang bisa menjadi komponen terbesar. Margin kotor per pelanggan bergantung pada pemakaian, sehingga pengguna berat harus diperhitungkan lewat batas atau struktur harga. Setiap tuas penghematan punya harga. Titik impas menunjukkan berapa pelanggan yang dibutuhkan untuk menutup biaya tetap, dan analisis sensitivitas menunjukkan asumsi mana yang harus dibuktikan lebih dulu.

## Glosarium

| Istilah | Arti |
|---|---|
| Inferensi (inference) | Menjalankan model untuk menghasilkan keluaran |
| Token | Potongan teks yang menjadi satuan hitung model |
| API | Pintu bagi program untuk memanggil layanan lain |
| Token input dan output | Teks yang dikirim ke model dan teks yang dihasilkannya |
| Cache prompt | Potongan harga untuk input yang berulang |
| Batch | Pemrosesan yang ditunda dengan tarif tertentu |
| Routing | Memilih model sesuai jenis permintaan |
| Unit ekonomi | Pendapatan dan biaya pada satu satuan bermakna |
| Biaya pokok layanan (COGS) | Biaya langsung untuk menghasilkan dan mengirim layanan |
| Margin kotor | Pendapatan dikurangi biaya pokok, dibagi pendapatan |
| Human in the loop | Manusia yang memeriksa atau mengoreksi hasil AI |
| Titik impas | Jumlah penjualan yang menutup seluruh biaya |
| Adverse selection | Penawaran lebih menarik bagi pelanggan yang paling mahal |
| Analisis sensitivitas | Menguji pengaruh perubahan satu asumsi |

## Soal Latihan

Semua angka di soal adalah ilustrasi.

### Bagian A: Konsep

1. Mengapa anggapan "pengguna tambahan hampir gratis" berbahaya untuk produk AI?
2. Sebutkan dua unit yang sebaiknya dihitung dan jembatan antara keduanya.
3. Mengapa jumlah token input sering jauh lebih besar daripada panjang pertanyaan pengguna?
4. Apa bedanya biaya per percobaan dengan biaya per hasil yang dipakai?
5. Mengapa memindahkan pemeriksaan ke staf pelanggan tidak menghilangkan biaya?
6. Berikan contoh biaya pokok layanan dan contoh biaya pengembangan untuk Balas Cepat.
7. Mengapa rata-rata pemakaian bisa menyesatkan?
8. Sebutkan dua tuas penghematan beserta risiko masing-masing.

### Bagian B: Hitungan

**B1.** Satu tugas butuh 3 panggilan model, masing-masing 6.000 token input dan 500 token output. Harga input Rp 10.000 dan output Rp 40.000 per juta token. Percobaan ulang 5 persen. Hitung biaya inferensi per tugas dan per bulan untuk 2.000 tugas.

**B2.** Untuk tugas di B1, 30 persen diperiksa selama 3 menit dan 4 persen dikoreksi selama 10 menit. Biaya pemeriksa Rp 40.000 per jam. Hitung biaya pengawasan per tugas. Bandingkan dengan biaya inferensi.

**B3.** Harga langganan Rp 2.000.000 per klien per bulan. Klien memakai 1.000 tugas, biaya variabel Rp 900 per tugas, dan biaya per klien Rp 200.000. Hitung margin kotor. Berapa margin kalau pemakaian naik menjadi 1.800 tugas?

**B4.** Biaya tetap produk Rp 9.000.000 per bulan dan margin kontribusi per klien Rp 900.000. Berapa klien untuk impas? Berapa untuk laba Rp 6.000.000 per bulan?

**B5.** Ada 10.000 tugas per bulan. Model murah Rp 100 per tugas, model kuat Rp 1.500. Dengan routing, 70 persen ke model murah. Hitung biaya rata-rata per tugas dan penghematan bulanan dibanding memakai model kuat untuk semua. Kemudian, routing menaikkan porsi koreksi dari 2 persen menjadi 6 persen dengan biaya Rp 5.000 per koreksi. Hitung penghematan bersih.

**B6.** Paket tanpa batas Rp 200.000 per bulan, biaya Rp 2.000 per unit pemakaian, tidak ada biaya lain. Pada pemakaian berapa margin kotor menjadi nol? Berapa pemakaian maksimal supaya margin kotor minimal 60 persen?

### Bagian C: Kasus

**C1. "Asisten klinik."** Studio Kanvas diminta membuat asisten yang menjawab pertanyaan pasien sebuah klinik fiktif. Klinik menawarkan Rp 3.000.000 per bulan untuk perkiraan 2.000 percakapan, dan meminta semua jawaban diperiksa perawat studio. Biaya variabel selain pemeriksaan Rp 300 per percakapan, pemeriksaan 2 menit dengan biaya Rp 1.000 per menit, dan biaya per klien Rp 200.000. Hitung margin kotor, lalu usulkan apa yang harus diubah dalam penawaran. Sebutkan juga risiko di luar angka.

**C2. "Chatbot untuk pabrik."** Dina (fiktif) ingin Pelita Jaya memakai chatbot untuk menjawab pesanan. Pesan masuk 300 per bulan. Apa saja yang perlu kamu ketahui sebelum menghitung, dan apa alternatif tanpa AI yang harus dibandingkan?

## Tugas Lapangan

Pilih satu pekerjaan berulang di Studio Kanvas versimu (software company-mu) atau di pabrik lilin keluarga, yang berbentuk teks, suara, atau gambar. Kerjakan selama satu sampai dua minggu.

1. Definisikan unit dan "tugas selesai" dalam satu kalimat.
2. Catat cara sekarang: volume per bulan, menit per tugas, dan tingkat kesalahan yang diketahui.
3. Coba 20 contoh nyata dengan alat AI yang tersedia. Jangan memasukkan data rahasia atau data pelanggan sebelum memeriksa ketentuan alat dan kewajibanmu (cek aturan terbaru, lihat bab 9).
4. Ukur token atau biaya per contoh dari laporan alat, menit periksa, dan berapa yang harus dikoreksi.
5. Isi tabel di bawah dan hitung biaya per hasil yang dipakai.
6. Uji sensitivitas: ubah dua asumsi yang paling kamu ragukan.

| Asumsi | Nilai | Sumber | Tanggal dicek | Keyakinan |
|---|---|---|---|---|
| Harga input per juta token | | | | |
| Harga output per juta token | | | | |
| Menit periksa per tugas | | | | |
| Porsi dikoreksi | | | | |
| Volume per bulan | | | | |

Tutup dengan satu paragraf keputusan: lanjut, ubah, atau berhenti, beserta alasannya. Kirim spreadsheet (tanpa data sensitif) dan paragraf itu kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Carl Shapiro dan Hal R. Varian, *Information Rules*. Dasar ekonomi barang informasi, berguna sebagai pembanding dengan struktur biaya AI.
- Ajay Agrawal, Joshua Gans, dan Avi Goldfarb, *Prediction Machines*. Cara berpikir ekonomi tentang AI sebagai penurunan biaya prediksi.
- Dokumentasi dan halaman harga resmi penyedia model yang kamu pakai. Cek yang terbaru, karena isinya sering berubah.

Di bab berikutnya kamu akan memakai biaya per unit ini untuk memilih cara menagih: proyek, langganan, pemakaian, atau hasil.
