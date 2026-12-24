# Bab 9. Network Effect dan Ekonomi Digital

> C04 Managerial Economics. Bab ini memakai biaya marginal (bab 1), elastisitas (bab 3), skala dan ruang lingkup ekonomi (bab 4), struktur pasar (bab 5), strategi harga (bab 6), dan game theory (bab 7). Semua angka di bab ini angka ilustrasi. Harga, model, dan kemampuan layanan AI berubah sangat cepat, jadi cek yang terbaru sebelum memakainya untuk keputusan.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan struktur biaya barang digital dan mengapa biaya marginal yang mendekati nol mengubah cara menetapkan harga.
2. Membedakan network effect langsung, tidak langsung, dan data, serta membedakannya dari skala ekonomi.
3. Menganalisis platform dua sisi, termasuk siapa yang disubsidi dan siapa yang membayar.
4. Menghitung titik kritis (critical mass) dalam model sederhana dan menjelaskan masalah ayam dan telur.
5. Menghitung biaya inference per permintaan, per pengguna, dan per paket langganan untuk produk berbasis AI.
6. Menilai apakah suatu bisnis benar-benar punya network effect atau hanya terlihat seperti punya.

Kalau di akhir bab kamu bisa menjawab "produk ini makin murah atau makin mahal kalau penggunanya bertambah, dan apakah makin berharga bagi pengguna lain", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Sisihkan satu sampai dua minggu. Bagian 9.1 sampai 9.6 adalah konsep yang berlaku lama. Bagian 9.7 tentang biaya inference adalah cara berpikirnya, bukan daftar harga. Kerjakan hitungannya di spreadsheet dengan sel terpisah untuk harga per token, supaya kamu bisa mengganti angka ketika harga berubah. Untuk Studio Kanvas, yaitu studio software fiktif, bab ini paling relevan. Untuk pabrik lilin, bab ini berguna terutama sebagai pelindung: supaya kamu tidak tergoda menyebut sesuatu "platform" padahal bukan.

## 9.1 Barang Digital dan Struktur Biayanya

### Mahal membuat yang pertama, murah membuat yang berikutnya

Ambil sebatang lilin. Untuk membuat lilin ke-10.001, kamu tetap butuh parafin, sumbu, pewarna, waktu kerja, dan kemasan. Biaya lilin tambahan itu nyata dan tidak jauh berbeda dengan lilin ke-101.

Sekarang ambil sebuah aplikasi, buku elektronik, video, atau templat desain. Membuat salinan pertama butuh biaya besar: riset, desain, penulisan kode, pengujian. Salinan kedua nyaris gratis. Ini disebut **biaya salinan pertama** (first-copy cost) yang tinggi, dengan **biaya marginal** (marginal cost) yang rendah. Ingat dari bab 1, biaya marginal adalah tambahan biaya untuk melayani satu unit atau satu pelanggan lagi.

| Unsur | Lilin | Software atau konten digital | Fitur berbasis AI |
|---|---|---|---|
| Biaya membuat pertama kali | Sedang: cetakan, uji resep | Tinggi: waktu pengembangan | Tinggi: pengembangan, pengujian mutu |
| Biaya per unit tambahan | Nyata: bahan, upah | Sangat kecil: hosting, dukungan | Nyata: biaya inference tiap permintaan |
| Kapasitas | Dibatasi cetakan dan orang | Longgar | Dibatasi anggaran, kuota penyedia, atau perangkat keras |
| Dipakai satu orang mengurangi jatah orang lain? | Ya | Hampir tidak | Sebagian, karena tiap pemakaian berbiaya |

Barang yang pemakaiannya oleh satu orang tidak mengurangi jatah orang lain disebut **non-rival**. File digital bersifat non-rival. Layanan yang memakai server atau model AI tidak sepenuhnya begitu, karena setiap pemakaian menghabiskan daya komputasi.

### Biaya rata-rata turun tajam

Misalkan Studio Kanvas punya aplikasi penjadwal konten dengan biaya tetap bulanan Rp 30.000.000 (gaji perawatan, server dasar, alat kerja) dan biaya marginal Rp 2.000 per pengguna per bulan (ilustrasi terpisah).

```
Biaya rata-rata per pengguna = Biaya tetap / Jumlah pengguna + Biaya marginal
AC = 30.000.000 / Q + 2.000
```

| Pengguna | Biaya tetap per pengguna | Biaya rata-rata per pengguna |
|---|---|---|
| 100 | Rp 300.000 | Rp 302.000 |
| 1.000 | Rp 30.000 | Rp 32.000 |
| 10.000 | Rp 3.000 | Rp 5.000 |

Pada 100 pengguna, harga Rp 50.000 per bulan membuat rugi besar. Pada 10.000 pengguna, harga yang sama sangat menguntungkan. Produknya sama, yang berbeda hanya jumlah pengguna. Ini bentuk ekstrem skala ekonomi dari bab 4, sering disebut **skala ekonomi sisi pasokan** (supply-side economies of scale): makin banyak yang dilayani, makin murah biaya per orang.

Perhatikan juga bahwa biaya tetap digital tidak benar-benar tetap selamanya. Ketika pengguna naik sepuluh kali lipat, biasanya kamu perlu menambah orang dukungan, meningkatkan server, dan menangani keamanan lebih serius. Biaya seperti ini **bertangga** (step cost): datar dalam rentang tertentu, lalu melompat.

### "Mendekati nol" bukan "nol"

Kalimat "biaya marginal software hampir nol" sering dipakai untuk membenarkan paket gratis atau tanpa batas. Hati-hati. Biaya tambahan per pelanggan yang sering terlupa:

- Dukungan pelanggan, termasuk waktu kamu sendiri membalas pesan.
- Biaya pemrosesan pembayaran dan potongan toko aplikasi atau marketplace.
- Penyimpanan dan transfer data, terutama untuk video.
- Panggilan ke layanan pihak ketiga, termasuk model AI, peta, atau pengiriman pesan.
- Penipuan, penyalahgunaan, dan permintaan pengembalian dana.

Satu pelanggan yang rewel atau sangat berat bisa membuat biaya marginalnya jauh di atas rata-rata. Selalu lihat sebaran pemakaian, bukan hanya rata-rata.

## 9.2 Akibat bagi Harga dan Persaingan

### Harga cenderung tertekan ke biaya marginal

Di bab 5 kamu melihat bahwa dalam persaingan yang mirip persaingan sempurna, harga cenderung mendekati biaya marginal. Kalau biaya marginal mendekati nol dan banyak produk mirip, harga pun terdorong mendekati nol. Akibatnya, biaya tetap yang besar tidak pernah tertutup. Banyak aplikasi utilitas, konten umum, dan alat sederhana berada dalam posisi ini.

Jalan keluarnya adalah tidak menjadi "salah satu yang mirip":

1. **Diferensiasi**: melayani kebutuhan spesifik yang tidak dipenuhi produk umum, misalnya alur kerja untuk satu jenis usaha.
2. **Versioning**: menawarkan beberapa versi untuk kesediaan membayar berbeda (bab 6).
3. **Bundling**: menggabungkan produk sehingga nilai totalnya lebih mudah dijual (bab 6).
4. **Layanan yang biayanya nyata**: pendampingan, pemasangan, integrasi, dan dukungan.
5. **Biaya berpindah dan jaringan**, yang dibahas di bagian berikut.

### Harga berdasarkan nilai, bukan biaya

Kalau biaya marginal Rp 2.000, apakah harga harus Rp 2.400 supaya "wajar"? Tidak. Untuk barang digital, menghitung harga dari biaya marginal hampir selalu menghasilkan harga yang tidak bisa menutup biaya tetap. Harga sebaiknya berangkat dari nilai bagi pembeli dan kesediaan membayar, lalu diperiksa apakah jumlah pembeli pada harga itu cukup untuk menutup biaya tetap.

Contoh: aplikasi penjadwal tadi menghemat sebuah toko daring sekitar lima jam kerja per bulan. Kalau toko menilai satu jam kerja adminnya Rp 25.000, nilai hematnya sekitar Rp 125.000 per bulan (ilustrasi terpisah). Harga Rp 49.000 memberi pembeli alasan jelas, dan kontribusi per pengguna Rp 47.000. Untuk menutup biaya tetap Rp 30.000.000 dibutuhkan:

```
Pengguna impas = 30.000.000 / (49.000 - 2.000) = sekitar 639 pengguna
```

Pertanyaan bisnisnya lalu berubah dari "berapa biayanya" menjadi "bisakah kita mendapatkan dan mempertahankan lebih dari 639 pelanggan yang merasakan nilai itu".

### Churn mengikis skala

Untuk produk langganan, sebagian pelanggan berhenti setiap bulan. Tingkat berhenti ini disebut **churn**. Kalau churn 8% per bulan dari 800 pelanggan, kamu kehilangan 64 pelanggan tiap bulan dan harus mendapatkan 64 pelanggan baru hanya untuk tetap di tempat. Skala digital tidak otomatis terkumpul. Ia bocor, dan kebocorannya perlu diukur.

## 9.3 Network Effect

### Definisi

**Network effect** (efek jaringan) terjadi ketika nilai suatu produk bagi seorang pengguna bertambah karena jumlah pengguna lain bertambah. Contoh paling tua adalah telepon. Satu telepon tidak berguna. Dua telepon memungkinkan satu sambungan. Makin banyak orang punya telepon, makin berguna teleponmu.

Skala ekonomi dari sisi pasokan membuat **biaya** per unit turun. Network effect, sering disebut **skala ekonomi sisi permintaan** (demand-side economies of scale), membuat **nilai** bagi pembeli naik. Keduanya berbeda dan bisa muncul bersamaan.

| Aspek | Skala ekonomi | Network effect |
|---|---|---|
| Yang berubah | Biaya per unit | Nilai bagi pengguna |
| Sumbernya | Biaya tetap terbagi, efisiensi | Interaksi antar pengguna |
| Contoh | Pabrik lilin membeli parafin partai besar | Aplikasi pesan yang dipakai banyak kenalan |
| Kalau pesaing menyamai biaya | Keunggulan hilang | Keunggulan bisa tetap ada |

Pabrik yang membesar tidak otomatis punya network effect. Pembeli lilin tidak mendapat manfaat tambahan karena orang lain juga membeli lilin yang sama.

### Tiga jenis

**Langsung** (direct network effect): pengguna mendapat manfaat dari pengguna lain di kelompok yang sama. Aplikasi pesan, telepon, permainan daring.

**Tidak langsung atau lintas sisi** (indirect atau cross-side network effect): pengguna mendapat manfaat dari bertambahnya kelompok lain. Makin banyak penumpang, makin menarik bagi pengemudi; makin banyak pengemudi, makin cepat penumpang terlayani. Sistem operasi ponsel dan pengembang aplikasi juga begitu.

**Data** (data network effect): pemakaian menghasilkan data yang dipakai untuk memperbaiki produk, yang menarik lebih banyak pemakaian. Peta dengan informasi kemacetan adalah contoh yang mudah dibayangkan. Jenis ini paling sering dibesar-besarkan. Data hanya menghasilkan keunggulan kalau data baru benar-benar memperbaiki produk secara terasa, sulit diperoleh pesaing, dan manfaatnya belum mentok. Menyimpan banyak log percakapan tidak otomatis membuat produk lebih pintar. Penggunaan data pelanggan juga tunduk pada aturan perlindungan data pribadi, jadi cek aturan terbaru.

### Menghitung hubungan yang mungkin

Jumlah pasangan yang bisa terhubung di antara n pengguna:

```
Pasangan = n x (n - 1) / 2
```

| Pengguna | Pasangan yang mungkin |
|---|---|
| 2 | 1 |
| 10 | 45 |
| 100 | 4.950 |
| 1.000 | 499.500 |

Pasangan tumbuh jauh lebih cepat daripada jumlah pengguna. Gagasan ini sering dikaitkan dengan **hukum Metcalfe**, yang menyatakan nilai jaringan sebanding dengan kira-kira kuadrat jumlah penggunanya. Anggap itu sebagai gambaran arah, bukan rumus valuasi. Kenyataannya, tidak semua sambungan bernilai sama. Kamu tidak peduli pada sebagian besar dari sejuta orang di jaringan; kamu peduli pada beberapa puluh yang kamu kenal atau yang relevan.

### Jaringan lokal

Karena itu banyak network effect bersifat **lokal** (local network effect). Lokal di sini tidak selalu berarti geografis. Bisa berarti kelompok yang saling berinteraksi: satu sekolah, satu kantor, satu komunitas pedagang. Aplikasi transportasi membutuhkan cukup pengemudi di kota tempat kamu berdiri. Pengemudi di kota lain tidak membantumu.

Akibat praktisnya besar. Usaha kecil tidak perlu menang di seluruh negeri. Ia bisa mencari satu kelompok sempit, membuatnya padat, baru meluas.

### Efek negatif

Penambahan pengguna bisa mengurangi nilai. Grup yang terlalu ramai membuat pesan penting tenggelam. Marketplace yang penuh penjual bermutu rendah membuat pembeli lelah memilih. Server yang penuh membuat layanan lambat. Ini disebut **efek jaringan negatif** atau **kemacetan** (congestion). Kurasi, aturan, dan penyaringan adalah cara platform menjaga nilai ketika ramai.

## 9.4 Biaya Berpindah dan Lock-in

**Biaya berpindah** (switching cost) adalah semua yang harus dikorbankan pelanggan untuk pindah ke pesaing: uang, waktu belajar, memindahkan data, mengubah kebiasaan, kehilangan riwayat atau reputasi. Kalau biaya ini besar, pelanggan cenderung bertahan walaupun ada tawaran yang sedikit lebih baik. Keadaan itu disebut **lock-in** (terkunci).

| Sumber biaya berpindah | Contoh |
|---|---|
| Data dan riwayat | Catatan transaksi bertahun-tahun di aplikasi kasir |
| Keterampilan | Tim yang sudah hafal satu alat desain |
| Integrasi | Sistem yang tersambung ke banyak proses |
| Reputasi | Ulasan dan peringkat penjual di satu marketplace |
| Kontrak | Diskon yang hilang jika berhenti lebih awal |

Biaya berpindah berbeda dari network effect. Aplikasi akuntansi yang menyimpan datamu bertahun-tahun punya biaya berpindah tinggi, tetapi tidak jadi lebih berguna bagimu karena orang lain juga memakainya (kecuali, misalnya, banyak akuntan yang hanya menguasai aplikasi itu, yang berarti muncul network effect tidak langsung).

Sebaliknya, pengguna bisa memakai beberapa platform sekaligus. Ini disebut **multihoming**. Pengemudi yang membuka dua aplikasi, penjual yang hadir di tiga marketplace, dan pembeli yang membandingkan harga di semuanya melemahkan daya kunci setiap platform. Kalau multihoming murah, keunggulan jaringan rapuh.

Sebagai pembeli, kamu juga perlu waspada dikunci pemasok. Sebelum memilih alat penting, tanyakan: bisakah datanya diekspor, dalam format apa, dan apa yang terjadi kalau harganya naik dua kali lipat? Sebagai penjual, membuat pelanggan betah karena nilai nyata jauh lebih tahan lama daripada menyandera datanya. Pelanggan yang merasa terjebak akan pergi begitu ada kesempatan, dan menceritakannya.

### Menghitung besarnya kunci

Biaya berpindah bisa dirupiahkan, sehingga tidak hanya menjadi perasaan. Misalkan sebuah toko memakai aplikasi kasir seharga Rp 150.000 per bulan, dan pesaing menawarkan Rp 100.000 (ilustrasi terpisah). Pindah butuh 30 jam memasukkan ulang data dan melatih karyawan, senilai Rp 25.000 per jam, ditambah risiko salah catat selama masa peralihan yang diperkirakan Rp 500.000.

```
Biaya berpindah = 30 x 25.000 + 500.000 = 1.250.000
Penghematan per bulan = 150.000 - 100.000 = 50.000
Waktu balik modal = 1.250.000 / 50.000 = 25 bulan
```

Toko itu kemungkinan besar tidak pindah, walaupun pesaing lebih murah sepertiga. Untuk menarik pelanggan seperti ini, pesaing harus menurunkan biaya berpindahnya, misalnya dengan memindahkan data secara gratis, melatih karyawan, atau menjalankan dua sistem berdampingan selama sebulan. Kalau bantuan itu memangkas biaya berpindah menjadi Rp 300.000, waktu balik modal tinggal enam bulan.

Dari sisi penjual, pelanggan yang terkunci punya nilai jangka panjang, sehingga pesaing berani memberi diskon besar di awal untuk merebutnya. Dari sisi pembeli, waspadai harga perkenalan yang murah pada produk yang sulit ditinggalkan. Hitung biaya selama beberapa tahun, bukan bulan pertama.

Pelajaran yang sama berlaku untuk pengetahuan di kepala ayahmu. Kalau takaran pewarna hanya diketahui satu orang, usaha "terkunci" pada orang itu. Biaya berpindahnya sangat besar dan tidak muncul di laporan mana pun. Menuliskannya menjadi catatan resep adalah cara menurunkan risiko tersebut.

## 9.5 Platform Dua Sisi

### Apa yang dijual platform

**Platform** adalah usaha yang nilai utamanya mempertemukan dua atau lebih kelompok yang saling membutuhkan. **Pasar dua sisi** (two-sided market) punya dua kelompok dengan network effect lintas sisi. Contoh yang akrab: marketplace (pembeli dan penjual), layanan transportasi daring seperti Gojek dan Grab (penumpang dan pengemudi), dan standar pembayaran QR seperti QRIS (pembayar dan pedagang).

Bandingkan dengan **pipeline**, usaha yang membeli atau membuat lalu menjual. Pabrik lilin adalah pipeline. Pertanyaan utamanya biaya dan mutu. Pertanyaan utama platform adalah: bagaimana membuat kedua sisi mau hadir bersamaan?

### Siapa yang membayar

Platform bisa menetapkan harga berbeda untuk tiap sisi, bahkan nol atau negatif (subsidi) pada satu sisi. Aturan pikirnya:

- Subsidi sisi yang **lebih peka harga** (elastisitas tinggi, bab 3).
- Subsidi sisi yang kehadirannya **paling menarik** bagi sisi lain.
- Tarik biaya dari sisi yang **paling banyak mendapat manfaat** dan paling sulit pindah.

Mal yang menggratiskan masuk pengunjung dan menagih sewa toko memakai logika ini. Media yang memberi konten gratis dan menjual iklan juga. Akan tetapi, di media iklan, perlu diingat siapa pelanggannya: pengiklan membayar untuk perhatian pembaca.

**Take rate** adalah porsi nilai transaksi yang diambil platform. Nilai seluruh transaksi yang lewat platform disebut **GMV** (gross merchandise value). GMV bukan pendapatan platform.

```
Pendapatan platform = GMV x take rate
```

### Contoh: bursa editor video

Studio Kanvas menimbang membuat bursa yang mempertemukan pemilik usaha kecil dengan editor video lepas. Proyeksi bulan ke-12 (ilustrasi terpisah): 200 proyek per bulan, rata-rata Rp 500.000, take rate 12%, biaya pemrosesan dan penanganan sengketa 4% dari GMV, biaya tetap Rp 15.000.000.

```
GMV = 200 x 500.000 = 100.000.000
Pendapatan = 100.000.000 x 12% = 12.000.000
Biaya variabel = 100.000.000 x 4% = 4.000.000
Kontribusi = 8.000.000
Hasil setelah biaya tetap = 8.000.000 - 15.000.000 = -7.000.000
```

GMV Rp 100.000.000 terdengar besar, padahal usahanya masih rugi Rp 7.000.000 per bulan. Impas membutuhkan kontribusi Rp 15.000.000, atau:

```
GMV impas = 15.000.000 / (12% - 4%) = 187.500.000
Proyek impas = 187.500.000 / 500.000 = 375 proyek per bulan
```

Menaikkan take rate menjadi 20% menurunkan GMV impas menjadi Rp 93.750.000, tetapi memperbesar godaan bagi klien dan editor untuk bertransaksi langsung setelah berkenalan. Gejala ini disebut **disintermediasi** atau kebocoran platform. Platform yang hanya mempertemukan sekali, lalu tidak memberi nilai tambahan (jaminan pembayaran, penyelesaian sengketa, alat kerja, reputasi), paling rentan bocor.

### Mutu dan kepercayaan

Di bab 8 kamu belajar asimetri informasi. Platform pada dasarnya juga usaha mengurangi asimetri: ulasan, verifikasi, penahanan dana sampai pekerjaan diterima, dan aturan sengketa. Tanpa itu, pembeli tidak percaya, penjual baik keluar, dan yang tersisa penjual bermutu rendah. Membangun kepercayaan ini membutuhkan biaya yang sering tidak dimasukkan dalam rencana awal.

### Subsidi yang punya batas

Subsidi adalah investasi, bukan kemurahan hati, jadi perlakukan seperti investasi. Tetapkan tiga hal sebelum mulai: anggaran maksimum, ukuran keberhasilan, dan tanggal keputusan.

Contoh: Studio Kanvas menimbang membebaskan take rate untuk editor selama tiga bulan dan memberi kredit Rp 100.000 untuk 150 klien pertama (ilustrasi terpisah).

```
Biaya kredit = 150 x 100.000 = 15.000.000
Take rate yang hilang = 3 bulan x 100 proyek x 500.000 x 12% = 18.000.000
Total biaya subsidi = 33.000.000
```

Ukuran keberhasilannya bukan jumlah pendaftar, melainkan porsi klien yang memesan lagi tanpa kredit. Kalau setelah tiga bulan hanya 10 dari 150 klien yang kembali membayar penuh, jaringan itu belum hidup, dan menambah subsidi hanya memperbesar kerugian. Sebaliknya, kalau 60 kembali, ada alasan untuk meneruskan. Menentukan angka ini di awal mencegah sunk cost fallacy (bab 1) ketika hasilnya mengecewakan.

Subsidi juga bisa memicu perang (bab 7). Kalau pesaing membalas dengan subsidi yang sama, keduanya membakar uang tanpa mengubah posisi relatif. Pemain kecil biasanya lebih baik bersaing lewat fokus pada satu kelompok daripada lewat besarnya subsidi.

## 9.6 Ayam dan Telur, Critical Mass, dan Tipping

### Masalah ayam dan telur

Pembeli tidak mau datang kalau tidak ada penjual. Penjual tidak mau datang kalau tidak ada pembeli. Ini **masalah ayam dan telur** (chicken-and-egg problem). Cara mengatasinya yang lazim:

1. **Mulai dari satu sisi yang punya nilai tanpa jaringan.** Berikan alat berguna bagi satu kelompok sekalipun sendirian (misalnya alat pembukuan untuk pedagang), baru tambahkan sisi lain.
2. **Bawa sendiri salah satu sisi.** Di awal, Studio Kanvas bisa mengerjakan proyek dengan editor sendiri, lalu pelan-pelan membuka untuk editor luar.
3. **Subsidi satu sisi** untuk sementara, dengan batas anggaran dan tanggal berakhir.
4. **Fokus pada kelompok sempit** supaya cepat padat, misalnya hanya video produk untuk toko makanan di satu kota.
5. **Ajak pemain jangkar** (anchor), satu pihak besar yang kehadirannya menarik banyak pihak lain.

### Model critical mass sederhana

**Critical mass** (massa kritis) adalah jumlah pengguna minimum yang membuat jaringan bisa tumbuh sendiri karena nilainya sudah melebihi harganya bagi pengguna berikut.

Misalkan sebuah komunitas berbayar untuk pedagang. Setiap anggota menilai manfaatnya Rp 500 per bulan untuk tiap anggota lain yang hadir (ilustrasi terpisah). Biaya bulanan Rp 100.000.

```
Nilai bagi satu anggota = 500 x (jumlah anggota lain)
Layak bergabung jika nilai >= harga
500 x n >= 100.000
n >= 200
```

Di bawah sekitar 200 anggota, orang rasional ragu bergabung dan yang sudah bergabung cenderung keluar. Di atas itu, tiap anggota baru membuatnya makin menarik. Ada dua keadaan stabil: hampir kosong, atau ramai. Ekspektasi menentukan arah. Kalau orang percaya komunitas akan ramai, mereka bergabung dan ramai. Itu sebabnya peluncuran sering menekankan momentum.

Cara menurunkan titik kritis: tambah nilai yang tidak bergantung pada jumlah anggota. Kalau komunitas itu juga menyediakan templat dan pelatihan senilai Rp 60.000 bagi tiap anggota:

```
60.000 + 500 x n >= 100.000
n >= 80
```

Titik kritis turun dari 200 menjadi 80. Ini alasan banyak platform berhasil memulai sebagai alat berguna, lalu baru menjadi jaringan.

### Tipping dan winner-take-most

Kalau network effect kuat, pengguna cenderung berkumpul di satu pilihan. Pasar "miring" ke pemimpin. Ini disebut **tipping**, dan hasilnya **winner-take-most**. Persaingan format kaset video antara VHS dan Betamax sering dipakai sebagai contoh: ketersediaan isi dan perangkat saling memperkuat satu format. Sebaliknya, Google+ menunjukkan bahwa perusahaan besar dengan banyak pengguna di produk lain pun tidak otomatis bisa menarik orang dari jaringan sosial yang sudah mereka pakai; layanan versi konsumennya kemudian ditutup.

Tipping lebih mungkin terjadi jika:

- Network effect kuat dan luas, bukan hanya lokal.
- Multihoming mahal.
- Biaya berpindah tinggi.
- Kebutuhan pengguna seragam, sehingga tidak ada ruang untuk pemain khusus.

Kalau syarat-syarat itu tidak terpenuhi, beberapa pemain bisa hidup berdampingan. Jangan berasumsi "yang pertama pasti menang". Pelopor bisa disusul oleh produk yang lebih baik ketika biaya berpindah masih rendah.

Perusahaan dominan juga menjadi perhatian hukum persaingan. Kalau usahamu sampai di posisi itu, atau dirugikan oleh pihak yang dominan, cek aturan terbaru dan minta nasihat ahli hukum.

## 9.7 Ekonomi Biaya Inference AI

### Dua biaya yang berbeda

**Training** adalah proses membuat model dari data. Ini biaya besar di muka, mirip biaya salinan pertama. **Inference** adalah menjalankan model untuk menjawab satu permintaan. Ini biaya yang muncul **setiap kali** produk dipakai.

Kebanyakan usaha kecil tidak melatih model sendiri. Mereka memakai model lewat API penyedia, atau menjalankan model terbuka di server sewaan. Akibatnya, produk AI tidak punya biaya marginal mendekati nol. Ia lebih mirip usaha dengan bahan baku: tiap pemakaian menghabiskan sesuatu.

### Token

Banyak layanan model bahasa menagih berdasarkan **token**, potongan teks yang diproses model. Satu kata bisa menjadi satu token atau lebih, tergantung bahasa dan model. Umumnya ada harga untuk **token masukan** (input, yaitu instruksi, dokumen, dan riwayat percakapan yang dikirim) dan harga terpisah untuk **token keluaran** (output, jawaban yang dihasilkan). Keluaran biasanya lebih mahal. Layanan gambar, audio, dan video bisa memakai satuan lain. Struktur dan harga berubah, jadi cek yang terbaru di halaman resmi penyedia.

### Menghitung biaya satu permintaan

Pakai harga contoh yang sengaja dibuat bulat dan **bukan harga penyedia mana pun**: Rp 20 per 1.000 token masukan, Rp 100 per 1.000 token keluaran. Satu permintaan membuat caption di Studio Kanvas mengirim 3.000 token masukan (instruksi, contoh gaya merek, deskripsi produk) dan menghasilkan 800 token keluaran.

```
Biaya masukan  = 3.000 / 1.000 x 20  = 60
Biaya keluaran = 800 / 1.000 x 100  = 80
Biaya per permintaan                 = Rp 140
```

Rp 140 terasa kecil. Kalikan dengan pemakaian:

| Pemakaian per pengguna per bulan | Biaya inference per pengguna | Sisa dari langganan Rp 99.000 |
|---|---|---|
| 100 permintaan | Rp 14.000 | Rp 85.000 |
| 200 permintaan | Rp 28.000 | Rp 71.000 |
| 600 permintaan | Rp 84.000 | Rp 15.000 |
| 3.000 permintaan | Rp 420.000 | minus Rp 321.000 |

Pengguna berat merugikan. Pada paket "tanpa batas", pengguna yang paling antusias adalah yang paling mahal, dan orang yang paling tertarik pada paket tanpa batas sering kali adalah pengguna berat. Ini adverse selection (bab 8).

Satu hal lain: dalam percakapan panjang, riwayat sering dikirim ulang di tiap giliran, sehingga token masukan membesar terus. Fitur "agen" yang memanggil model berkali-kali untuk satu tugas juga mengalikan biaya. Ukur biaya **per tugas yang selesai**, bukan per panggilan.

### Tuas untuk menekan biaya

1. **Perpendek konteks.** Kirim hanya bagian dokumen yang relevan, ringkas riwayat, hapus instruksi yang tidak dipakai.
2. **Batasi keluaran.** Minta format singkat jika memang cukup.
3. **Caching.** Simpan jawaban untuk permintaan yang berulang, atau pakai fitur diskon penyedia untuk bagian masukan yang sama (ketersediaan dan syaratnya cek yang terbaru).
4. **Model routing.** Kirim tugas mudah ke model murah dan tugas sulit ke model mahal.
5. **Batch.** Untuk pekerjaan yang tidak harus segera, sebagian penyedia menawarkan tarif lebih rendah (cek yang terbaru).
6. **Batas pemakaian dan tingkatan paket.** Kuota yang jelas, lalu top-up atau paket lebih tinggi.
7. **Jangan pakai AI untuk yang bisa dikerjakan aturan biasa.** Mengecek format tanggal tidak perlu model bahasa.

Contoh routing: 70% permintaan cukup ditangani model murah yang harganya sepersepuluh (ilustrasi).

```
Biaya rata-rata = 70% x 14 + 30% x 140 = 9,8 + 42 = Rp 51,8 per permintaan
```

Biaya turun dari Rp 140 menjadi Rp 51,8, sekitar 63% lebih rendah. Syaratnya, mutu di 70% tugas itu benar-benar cukup. Uji dengan kumpulan contoh nyata sebelum dan sesudah, jangan menebak.

### Mutu adalah bagian dari biaya

Jawaban salah punya biaya: koreksi manual, keluhan, pengembalian dana, atau kerusakan reputasi. Model murah yang menghasilkan lebih banyak pekerjaan ulang bisa lebih mahal secara total.

```
Biaya per hasil yang layak = (biaya inference + biaya pemeriksaan manusia + biaya perbaikan) / jumlah hasil layak
```

Kalau pemeriksaan seorang editor memakan dua menit per hasil dan biaya waktunya Rp 1.000 per menit, pemeriksaan Rp 2.000 jauh lebih besar daripada inference Rp 140. Dalam kasus itu, mengurangi waktu pemeriksaan lebih berharga daripada menghemat token.

### API atau menjalankan sendiri

Menyewa perangkat untuk menjalankan model sendiri mengubah biaya variabel menjadi biaya tetap bertangga. Misalkan sewa dan pengelolaan Rp 40.000.000 per bulan, dibandingkan API Rp 140 per permintaan (ilustrasi).

```
Impas jika biaya variabel sendiri diabaikan:
40.000.000 / 140 = sekitar 285.714 permintaan per bulan

Impas jika sendiri masih berbiaya Rp 20 per permintaan:
40.000.000 / (140 - 20) = sekitar 333.333 permintaan per bulan
```

Di bawah volume itu, API lebih murah. Di atasnya, menjalankan sendiri **mungkin** lebih murah, asalkan kapasitasnya cukup, mutunya setara, pemakaian tersebar sepanjang hari (kapasitas yang menganggur tetap dibayar), dan ada orang yang sanggup mengurusnya. Untuk tim 2-3 orang, biaya perhatian dan risiko gangguan sering lebih menentukan daripada selisih rupiahnya. Data sensitif bisa menjadi alasan tersendiri untuk memilih cara tertentu. Cek aturan terbaru dan ketentuan penyedia tentang penggunaan data.

### Harga turun bukan alasan berhenti menghitung

Biaya per token untuk tingkat kemampuan tertentu pernah turun cukup cepat, tetapi arah dan lajunya ke depan tidak pasti, dan produk sering beralih ke model yang lebih kuat atau pemakaian yang lebih boros. Total biaya bisa naik walaupun harga per token turun. Selain itu, kalau biaya turun untukmu, ia juga turun untuk pesaing, sehingga harga jual ikut tertekan. Keunggulan jarang berasal dari akses ke model yang sama dengan orang lain. Ia lebih mungkin berasal dari pemahaman alur kerja pelanggan, data dan contoh milik sendiri, distribusi, dan kepercayaan. Model bisnis AI dibahas lebih dalam di AIM2.

### Memilih cara menagih produk AI

Karena biaya mengikuti pemakaian, cara menagih menentukan siapa yang menanggung risikonya.

| Cara menagih | Kelebihan | Risiko |
|---|---|---|
| Langganan tetap tanpa batas | Mudah dijual | Pengguna berat bisa membuat rugi |
| Langganan dengan kuota | Biaya maksimum per pelanggan diketahui | Pelanggan kesal kalau kuota tidak jelas |
| Per pemakaian | Pendapatan sejalan dengan biaya | Tagihan sulit diperkirakan pembeli |
| Per hasil, misalnya per video selesai | Mudah dikaitkan dengan nilai | Hasil gagal atau revisi ditanggung penjual |
| Langganan dasar plus top-up | Seimbang | Aturan lebih rumit dijelaskan |

Untuk kuota, periksa **kasus terburuk**, yaitu pelanggan yang menghabiskan seluruh jatah. Dengan biaya Rp 140 per permintaan dan kuota 500 permintaan pada paket Rp 99.000:

```
Biaya terburuk = 500 x 140 = 70.000
Kontribusi terburuk = 99.000 - 70.000 = 29.000
```

Paket ini tidak pernah rugi di level inference, sekalipun semua pelanggan memakai habis. Bandingkan dengan kuota 1.500, yang biaya terburuknya Rp 210.000: paket itu hanya aman kalau sebagian besar pelanggan memakai jauh di bawah jatah. Itu boleh saja, asal kamu sadar sedang bertaruh pada sebaran pemakaian dan memantaunya.

Beri juga peringatan kepada pelanggan ketika pemakaiannya mendekati batas, dan pasang batas belanja di akun penyedia supaya kesalahan kode atau penyalahgunaan tidak menghasilkan tagihan kejutan. Tanyakan pada diri sendiri: kalau seseorang menjalankan skrip otomatis ke produkmu semalaman, apa yang menghentikannya?

## 9.8 Cara Memeriksa Klaim "Kami Punya Network Effect"

Ajukan pertanyaan ini sebelum percaya, termasuk pada rencanamu sendiri.

| Pertanyaan | Kalau jawabannya "tidak" |
|---|---|
| Apakah pengguna ke-1.000 membuat produk lebih berguna bagi pengguna ke-1? | Mungkin hanya skala biaya atau merek |
| Apakah pengguna benar-benar berinteraksi atau saling memberi data yang berguna? | Tidak ada efek langsung |
| Apakah berpindah atau multihoming mahal? | Keunggulan rapuh |
| Apakah efeknya masih terasa setelah jaringan besar, atau sudah mentok? | Pesaing bisa menyusul |
| Apakah ada sisi yang membayar dengan margin setelah biaya variabel? | Ramai belum berarti usaha |

Untuk pabrik lilin, jawabannya hampir semua "tidak", dan itu tidak apa-apa. Banyak usaha bagus tidak punya network effect. Keunggulannya ada pada mutu konsisten, ketepatan kirim, hubungan dengan grosir, dan biaya yang terkendali.

Yang relevan bagi pabrik justru **ketergantungan pada platform orang lain**. Kalau sebagian penjualan lewat marketplace, perhatikan:

- Potongan dan biaya layanan bisa berubah. Cek syarat terbaru dan hitung margin per pesanan setelah semua potongan.
- Peringkat toko ditentukan platform, dan akun bisa dibatasi.
- Data pelanggan sering tidak sepenuhnya milikmu.
- Pelanggan tetap yang memesan langsung adalah aset yang perlu dijaga, tanpa melanggar aturan platform.

Contoh: lilin hias dijual Rp 25.000, biaya variabel termasuk kemasan kirim Rp 14.000, total potongan platform 10% (ilustrasi terpisah).

```
Kontribusi = 25.000 - 14.000 - 2.500 = Rp 8.500
Kalau potongan menjadi 15%:
Kontribusi = 25.000 - 14.000 - 3.750 = Rp 7.250
Penurunan = 1.250 / 8.500 = sekitar 14,7%
```

Kenaikan potongan lima poin memangkas kontribusi hampir 15%. Karena itu, jangan menaruh seluruh penjualan di satu saluran tanpa rencana cadangan.

## 9.9 Studi Kasus: Paket Tanpa Batas Studio Kanvas

*Seluruh tokoh dan angka fiktif. Harga inference adalah harga contoh.*

Studio Kanvas meluncurkan "asisten caption" seharga Rp 99.000 per bulan, tanpa batas. Setelah tiga bulan ada 500 pelanggan. Pendiri senang karena pelanggan terus naik, tetapi tagihan API naik lebih cepat. Data pemakaian menunjukkan:

| Kelompok | Pelanggan | Permintaan per orang per bulan | Biaya per orang | Biaya kelompok |
|---|---|---|---|---|
| Ringan | 400 | 100 | Rp 14.000 | Rp 5.600.000 |
| Sedang | 80 | 600 | Rp 84.000 | Rp 6.720.000 |
| Berat | 20 | 5.000 | Rp 700.000 | Rp 14.000.000 |
| Total | 500 | | | Rp 26.320.000 |

### Analisis

Pendapatan 500 x Rp 99.000 = Rp 49.500.000. Setelah inference Rp 26.320.000, tersisa Rp 23.180.000. Dengan biaya tetap Rp 18.000.000, hasilnya Rp 5.180.000. Dua puluh pelanggan berat, hanya 4% dari total, menyumbang lebih dari separuh biaya inference. Tiap orang dari kelompok itu merugikan sekitar Rp 601.000 per bulan.

Tiga pilihan dibahas:

1. **Membiarkan.** Sederhana, tetapi makin banyak pengguna berat datang, makin buruk hasilnya.
2. **Menaikkan harga semua orang.** Pelanggan ringan yang menguntungkan bisa pergi, sementara pengguna berat tetap bertahan karena masih untung bagi mereka.
3. **Membuat kuota.** Paket dasar 1.500 permintaan, dengan paket agensi terpisah.

Simulasi pilihan 3: dari 20 pengguna berat, 5 berhenti dan 15 bertahan memakai 1.500 permintaan (belum menghitung yang membeli paket agensi).

```
Pendapatan = 495 x 99.000 = 49.005.000
Biaya inference = 5.600.000 + 6.720.000 + 15 x 210.000 = 15.470.000
Hasil = 49.005.000 - 15.470.000 - 18.000.000 = 15.535.000
```

Hasil naik dari Rp 5.180.000 menjadi Rp 15.535.000 walaupun pelanggan berkurang. Jumlah pelanggan bukan ukuran keberhasilan yang cukup.

Apakah produk ini punya network effect? Caption milik satu toko tidak membuat produk lebih berguna bagi toko lain. Pertumbuhan pelanggan tidak menurunkan biaya inference per permintaan. Jadi pertumbuhan hanya membantu menutup biaya tetap, dan hanya bila kontribusi per pelanggan positif.

Pertanyaan diskusi: bagaimana kamu mengumumkan kuota kepada pelanggan lama secara adil? Data apa yang harus dipantau tiap minggu? Apa risiko kalau penyedia menaikkan harga atau menghentikan model yang dipakai?

## Kesalahan Umum

- **Menyamakan banyak pengguna dengan network effect.** Banyak pengguna bisa hanya berarti banyak penjualan.
- **Menganggap biaya marginal digital selalu nol**, lalu memberi paket tanpa batas.
- **Menganggap biaya AI sama seperti biaya software biasa.** Inference dibayar setiap pemakaian.
- **Menghitung dari rata-rata saja**, padahal sebagian kecil pengguna memakan sebagian besar biaya.
- **Menyebut GMV sebagai pendapatan.**
- **Meluncurkan platform dengan harapan kedua sisi datang sendiri.**
- **Membayar subsidi tanpa batas waktu** dan tanpa ukuran kapan jaringan mandiri.
- **Mengandalkan satu platform atau satu penyedia** tanpa rencana pindah.
- **Menyimpan harga AI di kepala.** Harga berubah; simpan di satu sel spreadsheet dan perbarui.

## Rangkuman

- Barang digital punya biaya salinan pertama tinggi dan biaya marginal rendah, sehingga biaya rata-rata turun tajam saat pengguna bertambah.
- Harga sebaiknya berangkat dari nilai bagi pembeli, lalu diperiksa terhadap titik impas.
- Network effect menaikkan nilai bagi pengguna; skala ekonomi menurunkan biaya. Keduanya berbeda.
- Biaya berpindah mengunci, multihoming melonggarkan.
- Platform dua sisi bisa mensubsidi satu sisi. Pendapatan platform adalah GMV dikali take rate, bukan GMV.
- Critical mass bisa diturunkan dengan memberi nilai yang tidak bergantung pada jumlah pengguna.
- Produk AI punya biaya inference per pemakaian. Hitung per tugas selesai, pantau sebaran pengguna, dan sertakan biaya pemeriksaan mutu.
- Usaha tanpa network effect tetap bisa sangat baik. Yang berbahaya adalah mengaku punya padahal tidak.

## Glosarium

| Istilah | Arti |
|---|---|
| Biaya salinan pertama | Biaya membuat versi pertama produk informasi |
| Non-rival | Pemakaian oleh satu orang tidak mengurangi jatah orang lain |
| Network effect | Nilai bagi pengguna naik karena pengguna lain bertambah |
| Efek lintas sisi | Manfaat dari bertambahnya kelompok pengguna lain |
| Data network effect | Pemakaian menghasilkan data yang memperbaiki produk |
| Switching cost | Pengorbanan untuk berpindah ke pesaing |
| Lock-in | Keadaan sulit pindah karena biaya berpindah tinggi |
| Multihoming | Memakai beberapa platform sekaligus |
| Platform dua sisi | Usaha yang mempertemukan dua kelompok yang saling membutuhkan |
| GMV | Nilai total transaksi yang lewat platform |
| Take rate | Porsi GMV yang menjadi pendapatan platform |
| Disintermediasi | Pengguna bertransaksi langsung, melewati platform |
| Critical mass | Jumlah minimum agar jaringan tumbuh sendiri |
| Tipping | Pasar condong dan berkumpul pada satu pemain |
| Inference | Menjalankan model untuk menjawab permintaan |
| Token | Satuan potongan teks yang diproses model |
| Model routing | Memilih model sesuai tingkat kesulitan tugas |
| Caching | Menyimpan hasil atau masukan berulang agar tidak dibayar penuh lagi |

## Soal Latihan

### Bagian A: Konsep

1. Apa beda skala ekonomi dan network effect? Beri satu contoh masing-masing.
2. Mengapa persaingan antar produk digital yang mirip cenderung mendorong harga sangat rendah?
3. Sebutkan tiga biaya per pelanggan yang sering terlupa pada produk digital.
4. Mengapa hukum Metcalfe tidak boleh dipakai sebagai rumus nilai usaha?
5. Apa beda biaya berpindah dan network effect?
6. Sisi mana yang biasanya disubsidi platform, dan mengapa?
7. Mengapa paket AI tanpa batas menghadapi adverse selection?
8. Kapan multihoming melemahkan posisi sebuah platform?

### Bagian B: Hitungan dan penerapan

**B1.** Aplikasi punya biaya tetap Rp 24.000.000 per bulan dan biaya marginal Rp 3.000 per pengguna. (a) Hitung biaya rata-rata pada 200 dan 4.000 pengguna. (b) Pada harga Rp 43.000, berapa pengguna untuk impas?

**B2.** Marketplace jasa fiktif memproses 800 transaksi senilai rata-rata Rp 250.000 per bulan, take rate 10%, biaya variabel 3% dari GMV, biaya tetap Rp 18.000.000. Hitung GMV, pendapatan, hasil bulanan, dan GMV impas.

**B3.** Di komunitas berbayar, tiap anggota menilai Rp 400 per anggota lain, ditambah konten senilai Rp 30.000. Biaya Rp 150.000. (a) Berapa critical mass? (b) Berapa jika konten dinaikkan nilainya menjadi Rp 70.000?

**B4.** Harga contoh: Rp 20 per 1.000 token masukan dan Rp 100 per 1.000 token keluaran. Satu permintaan memakai 5.000 token masukan dan 600 token keluaran. (a) Biaya per permintaan? (b) Pada langganan Rp 120.000, berapa permintaan per bulan sebelum biaya inference menghabiskan seluruh pendapatan? (c) Kalau masukan dipangkas menjadi 2.000 token, berapa biaya baru dan batas barunya?

**B5.** Lilin hias dijual Rp 40.000 lewat marketplace, biaya variabel Rp 22.000, potongan 8% (ilustrasi terpisah). Hitung kontribusi, lalu kontribusi jika potongan 14%, dan persentase penurunannya.

### Bagian C: Kasus

**C1. "Bikin marketplace lilin saja."** Seorang teman mengusulkan pabrik lilin fiktif membuat marketplace untuk semua pengrajin lilin Indonesia, dengan komisi 10%. Nilai usul itu: apakah ada network effect, siapa kedua sisinya, bagaimana masalah ayam dan telur diatasi, apa risikonya bagi pabrik, dan alternatif apa yang lebih murah untuk diuji.

**C2. "Agen AI untuk UMKM."** Studio Kanvas ingin menjual asisten AI yang menjawab chat pelanggan toko. Satu percakapan rata-rata memanggil model 8 kali, tiap panggilan 4.000 token masukan dan 300 token keluaran, dengan harga contoh di B4. Hitung biaya per percakapan, biaya per bulan untuk toko dengan 1.500 percakapan, usulkan struktur paket, dan sebutkan tiga hal yang harus dipantau.

## Tugas Lapangan: Peta Biaya dan Jaringan

1. Untuk Studio Kanvas atau usaha digitalmu: daftar semua biaya, pisahkan tetap, bertangga, dan variabel per pelanggan. Kalau belum ada data, ukur 20 permintaan AI nyata dan catat token serta biayanya dari halaman tagihan penyedia (cek harga terbaru).
2. Buat sebaran pemakaian: urutkan pelanggan dari paling ringan sampai paling berat, dan hitung porsi biaya dari 10% pengguna teratas.
3. Isi tabel pemeriksaan di 9.8 untuk satu produk, dengan bukti pada tiap jawaban.
4. Untuk pabrik lilin: hitung margin bersih per pesanan di tiap saluran penjualan setelah potongan, dan catat porsi penjualan yang bergantung pada satu platform.
5. Tulis setengah halaman: satu perubahan harga, kuota, atau saluran yang akan kamu uji, ukurannya, dan kapan dievaluasi.

## Bacaan Lanjutan

- Carl Shapiro dan Hal R. Varian, *Information Rules*. Dasar ekonomi barang informasi, lock-in, dan standar.
- Geoffrey G. Parker, Marshall W. Van Alstyne, dan Sangeet Paul Choudary, *Platform Revolution*. Pengantar platform yang mudah dibaca.
- Ajay Agrawal, Joshua Gans, dan Avi Goldfarb, *Prediction Machines*. Cara ekonom memandang AI sebagai turunnya biaya prediksi.
- Dokumentasi harga resmi penyedia model yang kamu pakai. Cek yang terbaru.

Bab berikutnya keluar dari pasar dan usaha, menuju faktor yang tidak bisa kamu kendalikan tetapi harus kamu hadapi: inflasi, kurs, dan suku bunga.
