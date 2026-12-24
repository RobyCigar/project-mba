# Bab 7. Peluncuran

> TEC1 Product Management, bab 7. Bab-bab sebelumnya membahas cara memilih masalah, menetapkan arah, mengurutkan prioritas, menyusun roadmap, dan menulis requirement. Bab ini membahas cara membawa hasilnya ke tangan pengguna: go-to-market. Validasi ide sudah dibahas di ENT1, sedangkan segmentasi, positioning, dan saluran pemasaran secara umum ada di C06. Di sini keduanya hanya dirujuk dan dipakai untuk satu keputusan: bagaimana merilis sebuah produk dengan aman dan bisa dipelajari. Metrik produk dibahas lebih rinci di bab 8. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan rilis, ketersediaan, dan pengumuman, lalu memutuskan mana yang dibutuhkan.
2. Menentukan ukuran peluncuran sesuai risiko dan dampak perubahan.
3. Memilih kelompok pengguna pertama dan menulis pesan peluncuran yang jujur.
4. Menghitung kapasitas tim untuk menerima pengguna baru.
5. Menyusun rilis bertahap dengan kriteria lanjut, tahan, dan mundur.
6. Membuat rencana hari peluncuran, termasuk cara membatalkan bila terjadi masalah.
7. Menilai hasil peluncuran dan mengubahnya menjadi keputusan berikutnya.

## Cara Belajar Bab Ini

Siapkan sembilan sampai sepuluh jam: empat jam membaca dan menghitung ulang contoh, dua jam soal latihan, sisanya untuk tugas lapangan. Ambil satu hal yang benar-benar akan kamu rilis dalam waktu dekat. Ia tidak perlu besar. Fitur ekspor laporan, halaman pemesanan untuk pelanggan lilin, atau template konten baru untuk klien Studio Kanvas semuanya bisa dipakai.

Kebiasaan mendelegasikan akan berguna di sini, karena peluncuran melibatkan banyak pekerjaan. Tetapi ada satu hal yang tidak boleh kamu delegasikan tanpa sadar: siapa yang memutuskan "lanjut" atau "berhenti". Tuliskan namanya sejak awal.

## 7.1 Apa Artinya Meluncurkan

Banyak tim kecil menganggap peluncuran adalah saat tombol "publikasikan" ditekan. Padahal ada tiga peristiwa berbeda yang sering tercampur.

- **Rilis**: kode atau produk baru dipasang di tempat yang dipakai orang. Ini pekerjaan teknis.
- **Ketersediaan**: orang tertentu bisa memakainya. Sebuah fitur bisa sudah dirilis tetapi hanya dibuka untuk lima usaha.
- **Pengumuman**: kamu memberi tahu orang bahwa fitur itu ada. Ini pekerjaan komunikasi dan penjualan.

Ketiganya tidak harus terjadi pada hari yang sama, dan sering lebih baik bila tidak. Studio Kanvas bisa memasang fitur baru pada hari Selasa, membukanya untuk tiga pengguna pada hari Rabu, dan baru mengumumkannya dua minggu kemudian setelah yakin fitur itu bekerja di ponsel murah dengan sinyal lemah.

Dengan memisahkan ketiganya, kesalahan menjadi murah. Bila ada galat saat hanya tiga orang yang memakai, kamu bisa menelepon mereka satu per satu. Bila galat muncul setelah pengumuman ke ratusan orang, yang rusak bukan hanya data tetapi juga kepercayaan.

### Go-to-market dalam arti praktis

**Go-to-market** adalah rencana bagaimana sebuah produk sampai ke pengguna yang tepat, dipahami, dicoba, dipakai, dan akhirnya dibayar. Rencana itu menjawab enam pertanyaan:

1. Untuk siapa rilis ini, secara spesifik?
2. Masalah apa yang diselesaikan, dan apa yang mereka pakai sekarang?
3. Apa yang kita janjikan, dan apa buktinya?
4. Lewat jalan apa mereka tahu dan mencobanya?
5. Siapa yang membantu mereka setelah mendaftar?
6. Angka apa yang membuat kita melanjutkan, memperbaiki, atau berhenti?

Perhatikan bahwa hanya satu dari enam pertanyaan itu soal promosi. Selebihnya soal pemilihan, kejujuran, kesiapan, dan belajar.

### Peran product manager

Di tim kecil, tidak ada departemen peluncuran. Product manager, sebagai peran, bertugas memastikan keenam pertanyaan itu punya jawaban dan setiap pekerjaan punya pemilik. Ia tidak harus membuat semua materi atau menjawab semua pertanyaan pengguna. Di Studio Kanvas, misalnya, Raka memegang peran ini untuk produk Kanvas Pesanan, Sinta mengurus desain dan materi, sedangkan Bayu mengurus teknis. Bila Raka juga menulis kode, ia tetap perlu memakai "topi" product manager pada jam tertentu agar keputusan peluncuran tidak diambil sambil terburu-buru menambal galat.

## 7.2 Ukuran Peluncuran

Tidak semua rilis layak diperlakukan sama. Memperbaiki salah ketik tidak butuh rapat. Mengubah cara harga dihitung butuh persiapan panjang. Sebuah cara sederhana adalah menilai dua hal: seberapa besar manfaatnya bagi pengguna, dan seberapa besar risikonya bila salah.

| Ukuran | Contoh | Persiapan |
| --- | --- | --- |
| Kecil | Perbaikan tampilan, salah ketik, perbaikan galat kecil | Catatan rilis singkat, cek setelah pasang |
| Sedang | Fitur baru yang tidak mengubah data lama, misalnya ringkasan penjualan mingguan | Uji dengan beberapa pengguna, pesan di dalam aplikasi, panduan singkat |
| Besar | Produk baru, perubahan harga, perubahan cara data disimpan | Rilis bertahap, rencana mundur, komunikasi ke pengguna, kesiapan dukungan |

Risiko tidak sama dengan besar pekerjaan. Mengubah satu baris perhitungan total pesanan bisa selesai dalam sepuluh menit, tetapi bila salah, pemilik usaha bisa menagih pelanggannya dengan angka keliru. Perubahan seperti ini masuk ukuran besar walaupun kodenya kecil.

### Tiga pertanyaan risiko

Sebelum menentukan ukuran, jawab ketiganya:

- **Apakah bisa dibatalkan?** Tombol yang disembunyikan bisa dikembalikan. Pesan yang sudah terkirim ke pelanggan tidak bisa ditarik.
- **Apakah menyentuh uang atau data pribadi?** Bila ya, naikkan satu tingkat.
- **Apakah orang bergantung padanya untuk pekerjaan hari ini?** Aplikasi pesanan yang mati pada hari pengiriman jauh lebih mahal daripada aplikasi hiburan yang mati.

Untuk Pak Hasan sebagai calon pengguna, perubahan yang memengaruhi daftar pesanan menjelang musim ramai adalah risiko besar. Jadwalkan rilis seperti itu jauh sebelum atau sesudah puncak permintaan, bukan di tengahnya.

## 7.3 Memilih Kelompok Pertama

Keinginan alami ketika meluncurkan adalah "semua usaha kecil". Kelompok seperti itu tidak punya alamat, tidak punya kesamaan kebiasaan, dan tidak bisa kamu kunjungi. C06 sudah membahas segmentasi. Untuk peluncuran, yang kamu perlukan adalah satu kelompok kecil yang memenuhi lima syarat:

1. Masalahnya sering terjadi, bukan setahun sekali.
2. Mereka sudah berusaha mengatasinya dengan cara seadanya.
3. Kamu bisa menjangkau mereka tanpa biaya besar.
4. Mereka mau memberi tahu kamu ketika ada yang salah.
5. Keberhasilan mereka bisa menjadi contoh bagi kelompok serupa.

Syarat kedua penting. Usaha yang sudah menulis pesanan di buku, lalu memfotonya dan mengirimnya ke grup keluarga, sedang menunjukkan bahwa masalahnya nyata. Usaha yang mengatakan "iya, menarik juga" tetapi tidak pernah mencatat apa pun belum tentu membutuhkan aplikasi.

### Contoh: Kanvas Pesanan

Kanvas Pesanan adalah aplikasi pencatatan pesanan fiktif yang dibuat Studio Kanvas. Setelah discovery, tim memilih kelompok pertama: usaha produksi rumahan dengan 2 sampai 15 orang yang menerima pesanan lewat pesan singkat dan punya tanggal kirim. Pabrik Lilin Pelita Jaya masuk kelompok ini. Warung makan yang dibayar tunai di tempat tidak masuk, karena mereka tidak punya masalah "pesanan lupa dikirim".

Tim menyusun daftar 120 usaha yang cocok dari kenalan, komunitas, dan kunjungan. Mereka tidak mengumumkan ke 120 orang sekaligus. Gelombang pertama hanya mengundang 40.

### Pengguna awal yang tepat

Pengguna awal yang baik tidak selalu pelanggan terbesar. Cari orang yang cukup terganggu oleh masalah, cukup sabar terhadap kekurangan, dan cukup jujur untuk mengeluh. Teman dekat sering memberi pujian yang tidak berguna. Kerabat mungkin memakai karena sungkan. Bila Dina menjadi pengguna awal untuk usaha ayahnya sendiri, catat bahwa motivasinya berbeda dari usaha lain dan jangan jadikan datanya satu-satunya bukti.

### Apa yang diminta dari pengguna awal

Jelaskan kesepakatan sejak awal: produk belum sempurna, data mereka bisa diekspor kapan saja, mereka bisa berhenti, dan tim akan bertanya apa yang tidak berjalan. Bila kamu menawarkan harga khusus, tulis berapa lama berlakunya. Jangan menyembunyikan syarat di balik tombol "setuju".

## 7.4 Pesan Peluncuran

Positioning sudah dibahas di C06. Untuk peluncuran, cukup satu kalimat kerja yang bisa dipakai seluruh tim:

```
Untuk [kelompok] yang [masalah yang sering terjadi],
[produk] membantu [hasil yang bisa dilihat],
tidak seperti [cara sekarang], karena [alasan yang bisa dibuktikan].
```

Contoh untuk Kanvas Pesanan:

```
Untuk usaha produksi rumahan yang menerima pesanan lewat chat,
Kanvas Pesanan membantu melihat pesanan yang harus dikirim minggu ini,
tidak seperti buku atau riwayat chat, karena pesanan tersusun
menurut tanggal kirim.
```

Kalimat ini sengaja tidak memuat kata "revolusioner", "otomatis sepenuhnya", atau "tidak akan pernah lupa lagi". Janji terakhir tidak bisa dipenuhi, sebab orang masih bisa lupa memasukkan pesanan.

### Janji dan bukti

Untuk setiap janji, tulis buktinya dan batasnya.

| Janji | Bukti yang dimiliki | Batas yang disebut |
| --- | --- | --- |
| Pesanan minggu ini terlihat dalam satu layar | Layar daftar berdasarkan tanggal kirim, sudah diuji dengan pengguna awal | Hanya pesanan yang dimasukkan |
| Bisa dipakai di ponsel | Diuji di beberapa ponsel kelas bawah | Perlu koneksi untuk menyimpan |
| Data bisa dibawa pergi | Tombol ekspor ke berkas tabel | Format mengikuti kolom aplikasi |

Bila sebuah janji belum punya bukti, hapus atau ubah menjadi rencana. Menyatakan fitur yang belum ada seolah sudah ada adalah penipuan, meskipun kamu yakin akan membuatnya. Hal yang sama berlaku untuk testimoni: pakai hanya ucapan nyata dari pengguna yang sudah memberi izin, dan jangan mengarang atau membayar pujian tanpa menyebutnya.

### Bahasa pengguna

Gunakan kata yang dipakai pengguna sendiri. Saat discovery, Pak Hasan tidak mengatakan "manajemen pesanan". Ia mengatakan "takut ada yang kelewat". Pesan peluncuran yang memakai kalimat itu lebih mudah dipahami. Kumpulkan kalimat semacam ini dari catatan wawancara, tetapi jangan mengutip nama orang tanpa izin.

### Pesan untuk orang yang bukan pengguna

Sering kali orang yang membayar, orang yang memakai, dan orang yang bisa menghalangi berbeda. Di usaha keluarga, anak yang mencoba aplikasi, orang tua yang memutuskan, dan karyawan yang harus mengisi datanya. Siapkan jawaban pendek untuk masing-masing: apa untungnya bagi saya, apa yang berubah dalam pekerjaan saya, dan apa yang terjadi bila tidak cocok. Karyawan yang merasa aplikasi itu dipakai untuk mengawasinya tidak akan mengisinya dengan jujur. Jelaskan apa yang dicatat dan siapa yang bisa melihatnya.

## 7.5 Harga dan Paket Saat Rilis

Peluncuran sering memaksa keputusan harga. Cara menetapkan harga dibahas dalam mata kuliah pemasaran dan keuangan. Yang perlu kamu lakukan di sini adalah memilih bentuk yang bisa dipelajari.

Beberapa pilihan untuk rilis awal:

- **Gratis tanpa batas waktu.** Mudah mendapat pendaftar, tetapi kamu tidak tahu apakah orang mau membayar.
- **Uji coba berbatas waktu lalu berbayar.** Memberi bukti kemauan membayar, asal syaratnya jelas dan cara berhenti mudah.
- **Berbayar sejak awal dengan harga pengguna awal.** Pendaftar lebih sedikit, tetapi sinyalnya lebih kuat.

Jangan memakai uji coba yang otomatis menagih tanpa pemberitahuan yang jelas. Ingatkan sebelum penagihan pertama dan sediakan cara berhenti semudah cara mendaftar.

### Titik impas produk

Misalkan Kanvas Pesanan dipatok Rp49.000 per usaha per bulan. Biaya yang naik tiap tambahan usaha (server, pesan, pembayaran, sebagian dukungan) diperkirakan Rp9.000. Biaya tetap khusus produk, seperti alat dan sebagian waktu tim, Rp3.000.000 per bulan.

```
Sumbangan per usaha = 49.000 - 9.000 = 40.000
Usaha berbayar untuk impas = 3.000.000 / 40.000 = 75
```

Skenario ini sengaja berbeda dari bab 3 (harga Rp99.000, biaya variabel Rp24.000, biaya tetap Rp7,5 juta): Rp49.000 adalah harga pengguna awal, dan biayanya diandaikan lebih hemat. Kalau biaya bab 3 yang berlaku sementara harganya Rp49.000, sumbangannya tinggal Rp25.000 dan impas menjadi 7.500.000 / 25.000 = 300 usaha. Periksa biaya nyatamu sebelum memilih harga.

Angka 75 memberi konteks. Daftar kelompok pertama hanya 120 usaha, sehingga impas dari daftar itu saja menuntut 63% dari mereka membayar. Itu tidak realistis sebagai asumsi. Artinya, gelombang pertama adalah sarana belajar, bukan sumber untung, dan tim perlu punya uang atau pendapatan jasa untuk bertahan sambil belajar. Harga ini ilustrasi; uji dan cek harga alternatif yang tersedia di pasarmu.

## 7.6 Saluran: Cara Mencapai Pengguna Pertama

C06 membahas saluran secara umum. Untuk peluncuran awal, pilih sedikit saluran dan ukur masing-masing terpisah. Ukuran yang lebih berguna daripada jumlah pendaftar adalah biaya per pengguna yang benar-benar memakai.

Misalkan "aktif" untuk sementara berarti mencatat minimal lima pesanan dalam tujuh hari pertama (definisinya diperdalam di bab 8). Waktu tim dihitung Rp75.000 per jam, angka ilustrasi yang sama dengan bab 3.

| Saluran | Biaya | Pendaftar | Aktif | Biaya per aktif |
| --- | --- | --- | --- | --- |
| Kunjungan langsung (20 jam + transport Rp300.000) | 1.800.000 | 10 | 7 | 257.143 |
| Grup komunitas usaha (4 jam) | 300.000 | 15 | 4 | 75.000 |
| Iklan berbayar | 1.500.000 | 40 | 4 | 375.000 |

Iklan menghasilkan pendaftar terbanyak, tetapi paling mahal per pengguna aktif. Grup komunitas paling murah, tetapi jumlahnya terbatas. Kunjungan langsung mahal dalam waktu, namun 70% pendaftarnya aktif, dan kunjungan itu sekaligus menjadi riset.

Jangan menarik kesimpulan terlalu jauh dari angka sekecil ini. Empat pengguna aktif dari sebuah saluran bisa menjadi enam atau dua pada percobaan berikutnya. Pakai tabel untuk memilih saluran yang akan diuji lagi, bukan untuk menyatakan saluran mana yang "terbaik" selamanya.

### Etika saluran

Grup komunitas punya aturan. Minta izin admin sebelum mempromosikan. Jangan memasukkan nomor orang ke daftar kiriman tanpa persetujuan, jangan membeli daftar kontak, dan jangan menyamar sebagai pengguna untuk memuji produk sendiri. Cek aturan perlindungan data dan pemasaran yang berlaku sebelum mengirim pesan massal.

## 7.7 Kesiapan Lintas Fungsi

Produk yang siap tidak berarti peluncuran siap. Periksa lima area, dan beri satu nama pada setiap baris.

| Area | Pertanyaan kunci | Pemilik contoh |
| --- | --- | --- |
| Produk | Apakah alur inti selesai tanpa bantuan? Apakah galat berat tertutup? | Bayu |
| Data | Apakah ada cadangan dan sudah dicoba dipulihkan? Apakah peristiwa penting tercatat? | Bayu |
| Dukungan | Lewat mana pengguna bertanya? Berapa lama dijawab? | Sinta |
| Kebijakan dan privasi | Apa data yang dikumpulkan, untuk apa, bagaimana dihapus? | Raka |
| Komunikasi dan penjualan | Pesan, panduan singkat, harga, dan jawaban atas keberatan siap? | Sinta, Raka |

### Uji pemulihan

Cadangan yang tidak pernah dipulihkan hanyalah harapan. Sebelum gelombang pertama, Bayu menghapus satu akun uji, memulihkannya dari cadangan, dan mencatat berapa lama prosesnya. Bila ternyata perlu enam jam, itu fakta yang harus diketahui sebelum pengguna bergantung pada aplikasi.

### Halaman privasi dan syarat

Tuliskan dengan bahasa biasa data apa yang disimpan. Pesanan sering berisi nama, nomor telepon, dan alamat pelanggan dari pengguna, yang berarti kamu menyimpan data orang yang tidak pernah mendaftar ke produkmu. Kumpulkan seperlunya, batasi siapa di tim yang bisa melihat, dan sediakan penghapusan. Kewajiban hukum berubah dan berbeda menurut kasus; cek yang terbaru dan minta nasihat yang kompeten bila perlu.

### Daftar periksa satu halaman

Daftar periksa yang panjang tidak dibaca. Ambil hanya hal yang bila terlewat akan merusak:

1. Alur daftar sampai pesanan pertama dicoba di ponsel nyata.
2. Cadangan dipulihkan sekali.
3. Ada cara mematikan fitur baru.
4. Ada satu nomor atau kanal dukungan yang dijaga.
5. Pesan peluncuran sudah dicek tidak menjanjikan hal yang belum ada.
6. Kriteria lanjut dan berhenti tertulis.
7. Nama pengambil keputusan tertulis.

## 7.8 Kapasitas Menerima Pengguna

Banyak peluncuran gagal bukan karena tidak ada peminat, melainkan karena peminat datang lebih cepat daripada kemampuan tim membantu. Pengguna yang tidak terbantu di minggu pertama sering tidak kembali.

Misalkan setiap usaha baru butuh 1,5 jam pendampingan awal, lalu 0,5 jam dukungan per minggu selama empat minggu pertama. Tim menyediakan 16 jam per minggu untuk ini. Itu sebagian besar dari jatah 84 jam per bulan di bab 3, jadi selama gelombang pendampingan berjalan, pembangunan fitur melambat, kecuali jatahnya ditambah sementara. Bila tiap minggu masuk `w` usaha baru, maka setelah beberapa minggu ada sekitar `4w` usaha yang masih dalam bulan pertama.

```
Jam per minggu = 1,5w + 0,5 x 4w = 3,5w
3,5w <= 16
w <= 4,57, sehingga maksimal 4 usaha baru per minggu
```

Rumus ini menghitung keadaan yang sudah berjalan beberapa minggu. Pada minggu pertama bebannya lebih ringan, sehingga tim bisa tergoda menambah gelombang, lalu kewalahan sebulan kemudian.

Empat puluh undangan dengan 24 pendaftar tidak boleh semuanya didampingi dalam satu minggu: 24 kali 1,5 jam sudah 36 jam, belum dukungan lanjutan. Ada tiga jalan: membagi undangan menjadi beberapa gelombang kecil, mengurangi waktu pendampingan dengan panduan dan contoh data, atau menambah kapasitas. Jalan kedua biasanya paling berguna, karena setiap perbaikan panduan menghemat jam pada semua gelombang berikutnya.

### Dukungan sebagai sumber belajar

Catat setiap pertanyaan dengan tiga kolom: apa yang ditanyakan, di layar mana, dan apa yang dilakukan. Bila lima orang bertanya cara mengubah tanggal kirim, masalahnya bukan pada lima orang itu. Ubah layarnya, lalu cek apakah pertanyaan berkurang. Ini lebih berharga daripada menambah dokumen panjang.

## 7.9 Rilis Bertahap

Rilis bertahap membuka produk kepada kelompok yang makin besar, dengan pintu pemeriksaan di antaranya.

| Tahap | Siapa | Tujuan | Ukuran contoh |
| --- | --- | --- | --- |
| Alfa | Tim sendiri dan data contoh | Menemukan galat kasar | 3 orang |
| Beta tertutup | Pengguna diundang | Menguji apakah masalah terselesaikan | 5 sampai 15 usaha |
| Beta terbatas | Gelombang undangan | Menguji dukungan dan saluran | 20 sampai 50 usaha |
| Terbuka | Siapa saja yang cocok | Menumbuhkan pemakaian | Sesuai kapasitas |

Nama tahap tidak penting. Yang penting adalah setiap tahap punya pertanyaan yang hendak dijawab. Beta tertutup yang hanya menghasilkan komentar "bagus" tidak menjawab apa pun.

### Saklar fitur

**Saklar fitur** (feature flag) adalah pengaturan yang memungkinkan sebuah fitur dinyalakan atau dimatikan untuk kelompok tertentu tanpa memasang ulang aplikasi. Untuk tim kecil, bentuknya bisa sesederhana satu kolom di basis data yang menandai akun mana yang melihat fitur baru. Manfaatnya dua: rilis bisa dilakukan bertahap, dan pembatalan bisa terjadi dalam hitungan menit.

Saklar punya biaya. Setiap saklar menambah kemungkinan keadaan yang harus diuji. Catat pemilik dan tanggal penghapusannya.

### Kriteria pintu

Tulis kriteria sebelum melihat hasil. Bila ditulis sesudahnya, orang cenderung memilih angka yang membuat hasil terlihat lolos.

Contoh pintu dari beta tertutup ke beta terbatas:

- Minimal 70% pendaftar menyelesaikan pengaturan awal.
- Minimal 50% pendaftar mencatat lima pesanan dalam tujuh hari.
- Tidak ada kehilangan atau kebocoran data.
- Rata-rata waktu pendampingan maksimal 2 jam per usaha.

Misalkan hasil beta: 40 diundang, 24 mendaftar, 18 selesai pengaturan, 12 mencatat lima pesanan.

```
Daftar dari undangan     = 24 / 40 = 60%
Selesai pengaturan       = 18 / 24 = 75%
Pemakaian inti           = 12 / 24 = 50%
Dari yang selesai atur   = 12 / 18 = 66,7%
```

Angka pengaturan 75% dan pemakaian inti 50% memenuhi kriteria, tepat di batas untuk yang kedua. Keputusan yang jujur adalah mencatat bahwa batasnya pas: dengan 24 pendaftar, satu usaha setara sekitar 4 poin persen. Tim bisa lanjut dengan gelombang kecil sambil memperbaiki langkah antara pengaturan dan lima pesanan.

### Lanjut, tahan, mundur

Sediakan tiga hasil, bukan dua.

- **Lanjut**: semua kriteria terpenuhi. Buka gelombang berikutnya.
- **Tahan**: ada kriteria yang belum terpenuhi tetapi tidak berbahaya. Perbaiki, jangan tambah pengguna, ukur lagi pada tanggal tertentu.
- **Mundur**: ada kehilangan data, kebocoran, salah hitung uang, atau kerugian nyata. Matikan fitur, hubungi yang terdampak, perbaiki, baru mulai lagi dari tahap sebelumnya.

Tulis juga siapa yang berhak menekan tombol mundur. Sebaiknya siapa pun di tim boleh mematikan fitur bila melihat masalah data, tanpa menunggu rapat. Menyalakannya kembali baru butuh persetujuan pengambil keputusan.

## 7.10 Onboarding: Bagian dari Peluncuran

Pendaftaran bukan keberhasilan. Pekerjaan selesai ketika pengguna merasakan manfaat pertama. Untuk Kanvas Pesanan, momen itu adalah saat pemilik usaha melihat daftar "kirim minggu ini" berisi pesanan miliknya sendiri.

Rancang jalan terpendek ke momen itu:

1. Buat akun dengan isian seminimal mungkin.
2. Tawarkan memasukkan tiga pesanan yang sedang berjalan.
3. Langsung tampilkan daftar menurut tanggal kirim.
4. Ajak menambahkan produk dan pelanggan belakangan.

Setiap isian yang tidak perlu adalah kesempatan orang berhenti. Bila kamu meminta nama usaha, alamat lengkap, logo, daftar produk, dan daftar pelanggan sebelum pesanan pertama, banyak orang tidak akan sampai ke ujungnya.

### Pendampingan manual di awal

Pada gelombang pertama, mendampingi satu per satu bukan pemborosan. Kamu melihat di mana orang ragu. Saat Sinta mendampingi Dina memasukkan pesanan lilin, ia melihat bahwa "satu pesanan" di pabrik itu bisa berisi beberapa warna dengan jumlah berbeda. Formulir satu produk per pesanan memaksa Dina membuat tiga pesanan untuk satu pembeli. Temuan ini tidak akan muncul dari angka pendaftaran.

Tetapi pendampingan manual harus punya akhir. Setelah pola bantuan terlihat, pindahkan ke dalam produk: contoh isian, petunjuk singkat di layar, atau impor dari berkas.

### Rencana bila pengguna berhenti

Tentukan sebelumnya apa yang dilakukan ketika pengguna baru tidak membuat pesanan selama beberapa hari. Satu pesan sopan yang menawarkan bantuan wajar, asal pengguna menyetujui dihubungi. Deretan pengingat harian, hitungan mundur palsu, atau kalimat yang membuat orang merasa bersalah tidak wajar. Bila jawaban mereka adalah tidak cocok, tanyakan alasannya sekali, ucapkan terima kasih, dan bantu mereka mengekspor data.

## 7.11 Hari Peluncuran dan Minggu Pertama

Rencana hari peluncuran sebaiknya muat di satu halaman.

| Waktu | Kegiatan | Penanggung jawab |
| --- | --- | --- |
| Sehari sebelum | Cadangan, cek alur inti, matikan perubahan lain | Bayu |
| Pagi | Pasang rilis, uji dengan akun uji | Bayu |
| Setelah lolos uji | Buka untuk gelombang, kirim pesan undangan | Raka, Sinta |
| Siang dan sore | Pantau galat dan pertanyaan, catat | Semua |
| Akhir hari | Tinjau 15 menit: angka, masalah, keputusan | Raka |
| Hari ke-3 dan ke-7 | Hubungi pengguna yang berhenti, perbarui daftar perbaikan | Sinta |

Jangan meluncurkan menjelang libur panjang atau ketika satu-satunya orang yang bisa memperbaiki sedang tidak ada. Jangan juga menggabungkan peluncuran dengan pemindahan server.

### Komunikasi saat ada masalah

Siapkan pesan sebelum dibutuhkan. Pesan insiden yang baik berisi empat hal: apa yang terjadi, siapa yang terdampak, apa yang sedang dilakukan, dan kapan kabar berikutnya.

```
Sejak pukul 09.00 sebagian pesanan baru gagal tersimpan.
Pesanan yang sudah ada tidak terpengaruh.
Kami sudah mematikan fitur baru dan sedang memeriksa data.
Sementara ini, catat pesanan baru di buku.
Kabar berikutnya pukul 11.00.
```

Jangan menyatakan "data aman" sebelum memeriksanya. Jangan menyalahkan pengguna. Bila kamu menjanjikan kabar pukul 11.00, kirim kabar pukul 11.00, walaupun isinya "masih diperiksa".

### Setelah masalah selesai

Tulis catatan tanpa mencari kambing hitam: urutan kejadian, penyebab, mengapa tidak tertangkap lebih awal, dan satu atau dua perubahan yang akan dilakukan. Daftar sepuluh tindakan biasanya tidak satu pun dikerjakan.

### Menyiapkan tim sendiri

Sebelum pengguna diberi tahu, pastikan orang di dalam tim tahu lebih dulu. Lakukan pertemuan pendek, cukup 30 menit, dan jawab lima hal: apa yang dirilis, untuk siapa, apa yang **belum** bisa dilakukannya, ke mana pertanyaan diteruskan, dan siapa yang memutuskan bila ada masalah. Poin ketiga paling sering dilewati. Orang yang tidak tahu batas produk akan menjawab "bisa" kepada calon pengguna dengan niat baik, lalu tim harus menanggung janji itu.

Coba juga satu latihan kecil. Seorang anggota tim berperan sebagai pengguna yang melaporkan pesanannya hilang. Yang lain menjalankan rencana: siapa mengangkat pesan, di mana dicatat, siapa mematikan saklar, dan bagaimana kabar pertama ditulis. Latihan sepuluh menit ini biasanya menemukan hal sederhana yang fatal, misalnya hanya satu orang yang punya akses ke server atau nomor dukungan ternyata ponsel pribadi yang sering mati. Perbaiki sebelum gelombang pertama, lalu tulis akses cadangan tanpa menaruh kata sandi di dokumen yang dibagikan.

## 7.12 Evaluasi Peluncuran

Tetapkan tanggal evaluasi sebelum meluncurkan, misalnya dua minggu dan enam minggu setelah gelombang pertama. Dua minggu cukup untuk menilai pengaturan dan pemakaian awal, tetapi belum cukup untuk menilai apakah orang bertahan. Enam minggu memberi gambaran awal retensi, yang dibahas di bab 8.

Pertanyaan evaluasi:

1. Apakah kelompok yang kami pilih memang merasakan masalahnya?
2. Di langkah mana orang paling banyak hilang?
3. Pertanyaan apa yang berulang?
4. Saluran mana yang layak diuji lagi?
5. Apa yang kami janjikan tetapi tidak terpenuhi?
6. Keputusan apa yang berubah karena data ini?

Pertanyaan keenam menentukan apakah evaluasi berguna. Bila tidak ada keputusan yang mungkin berubah, evaluasinya hanya laporan.

### Membaca corong dengan hati-hati

Dari 40 undangan, 24 mendaftar, 18 selesai pengaturan, 12 memakai inti, dan 8 masih mencatat pesanan di minggu keempat.

| Langkah | Jumlah | Hilang dari langkah sebelumnya |
| --- | --- | --- |
| Diundang | 40 | - |
| Mendaftar | 24 | 16 |
| Selesai pengaturan | 18 | 6 |
| Mencatat 5 pesanan | 12 | 6 |
| Masih mencatat minggu ke-4 | 8 | 4 |

Kehilangan terbesar terjadi sebelum mendaftar. Penyebabnya bisa pesan undangan, waktu yang tidak pas, atau masalah yang tidak cukup terasa. Data corong tidak memberi tahu yang mana. Hubungi beberapa dari 16 orang itu dengan sopan dan tanyakan. Angka menunjukkan di mana mencari, percakapan menjelaskan mengapa.

### Memutuskan langkah sesudah evaluasi

Akhiri evaluasi dengan salah satu dari empat keputusan, dan tuliskan alasannya.

- **Perluas**: kelompok yang sama ditambah gelombangnya, karena pemakaian inti dan dukungan sehat.
- **Perbaiki**: tahan pendaftar baru sampai satu hambatan yang jelas diatasi.
- **Ganti kelompok**: produk bekerja untuk sebagian kecil yang ternyata berbeda dari dugaan, misalnya toko bahan kue lebih rajin memakai daripada usaha kerajinan.
- **Hentikan**: masalahnya tidak cukup terasa atau biaya melayani tidak mungkin tertutup.

Menghentikan bukan aib bila dilakukan dengan tertib. Beri tahu pengguna dengan tanggal penutupan, sediakan ekspor data, kembalikan pembayaran untuk masa yang tidak terpakai, dan hapus data sesuai yang dijanjikan. Orang yang diperlakukan baik saat produk ditutup masih mau mencoba produkmu berikutnya.

## 7.13 Meluncurkan Perubahan bagi Pengguna Lama

Peluncuran tidak hanya untuk produk baru. Sebagian besar rilis setelahnya mengubah sesuatu yang sudah dipakai orang, dan di sini risikonya berbeda. Pengguna baru belum punya kebiasaan. Pengguna lama punya, dan kebiasaan itu bagian dari cara mereka bekerja.

### Migrasi dari cara lama

Calon pengguna Kanvas Pesanan juga "pengguna lama" dari sesuatu: buku pesanan, riwayat chat, atau ingatan pemilik. Jangan meminta mereka meninggalkannya pada hari pertama. Sarankan **jalan paralel**: selama satu atau dua minggu, pesanan tetap ditulis di buku dan juga dimasukkan ke aplikasi. Pada akhir periode, bandingkan keduanya. Bila ada pesanan yang hanya muncul di salah satu, cari sebabnya.

Jalan paralel menambah pekerjaan, sehingga harus punya tanggal akhir. Sepakati sejak awal apa yang membuat buku boleh ditinggalkan, misalnya dua minggu tanpa selisih. Untuk Pelita Jaya, keputusan itu milik Pak Hasan, bukan tim pembuat aplikasi.

Hanya pindahkan data yang dibutuhkan. Memasukkan pesanan tiga tahun terakhir ke aplikasi terlihat rapi, tetapi menghabiskan waktu pengguna sebelum mereka merasakan manfaat apa pun. Mulai dari pesanan yang belum dikirim.

### Mengubah alur yang sudah dipakai

Bila susunan layar berubah, beri tahu sebelumnya, tunjukkan letak tombol yang lama pindah ke mana, dan bila mungkin sediakan masa ketika versi lama masih bisa dipilih. Perubahan yang bagi tim terasa sebagai perbaikan bisa terasa sebagai gangguan bagi karyawan yang baru saja hafal urutan lamanya.

### Menaikkan harga dan menghapus fitur

Dua hal ini adalah peluncuran juga, dan harus direncanakan dengan cara yang sama.

- Beri tahu jauh sebelum berlaku, dengan tanggal yang jelas.
- Jelaskan apa yang berubah dan siapa yang terdampak.
- Tawarkan jalan: paket lain, masa peralihan, atau ekspor data.
- Penuhi janji harga pengguna awal yang sudah tertulis.
- Jangan menyembunyikan pengumuman di tengah berita gembira.

Sebelum menghapus fitur, lihat datanya: berapa usaha yang memakainya dalam 90 hari terakhir dan untuk apa. Fitur yang dipakai sedikit orang bisa saja sangat penting bagi mereka. Hubungi mereka langsung.

## 7.14 Bahan Bantu dan Contoh Rencana Utuh

### Bahan seperlunya

Untuk gelombang pertama, empat bahan biasanya cukup: pesan undangan pendek, panduan satu halaman dengan tangkapan layar berisi data contoh (bukan data pengguna asli), daftar jawaban atas pertanyaan yang sering muncul, dan catatan rilis. Video panjang dan situs mewah bisa menunggu sampai kamu tahu apa yang sebenarnya membingungkan.

Contoh pesan undangan:

```
Halo Bu/Pak, kami sedang menguji aplikasi kecil untuk mencatat
pesanan menurut tanggal kirim. Masih tahap coba, jadi mungkin
ada kekurangan. Gratis selama masa uji empat minggu, data bisa
diambil kapan saja. Bila berkenan, kami bantu pasang sekitar satu
jam. Bila tidak tertarik, cukup balas "tidak" dan kami tidak akan
mengirim lagi.
```

### Menjawab keberatan dengan jujur

| Keberatan | Jawaban yang jujur |
| --- | --- |
| "Buku saya sudah cukup." | "Bila jarang ada pesanan terlewat, mungkin memang cukup. Kapan terakhir kali ada yang terlewat?" |
| "Kalau internet mati?" | "Menyimpan perlu koneksi. Catat dulu di buku, masukkan kemudian." |
| "Data pelanggan saya aman?" | "Ini yang kami simpan, ini yang bisa melihat, dan ini cara menghapusnya." |
| "Karyawan saya tidak biasa." | "Mari coba bersama mereka. Bila tetap merepotkan, jangan dipaksakan." |

Perhatikan bahwa jawaban pertama membuka kemungkinan bahwa produkmu tidak diperlukan. Itu lebih baik daripada mendapat pengguna yang berhenti setelah tiga hari.

### Rencana Kanvas Pesanan dalam satu halaman

| Bagian | Isi |
| --- | --- |
| Kelompok | Usaha produksi rumahan 2 sampai 15 orang, pesanan lewat chat, punya tanggal kirim |
| Pesan | Pesanan yang harus dikirim minggu ini terlihat di satu layar |
| Ukuran | Besar, karena produk baru dan menyimpan data pelanggan pengguna |
| Gelombang | 40 undangan, pendampingan maksimal 4 usaha baru per minggu |
| Saluran | Kunjungan langsung dan grup komunitas; iklan ditunda |
| Harga | Gratis 4 minggu, lalu Rp49.000 per bulan dengan persetujuan jelas |
| Dukungan | Satu kanal pesan, dijawab pada hari kerja yang sama |
| Lanjut bila | Pengaturan 70%, pemakaian inti 50%, pendampingan maksimal 2 jam |
| Mundur bila | Ada data hilang atau terlihat oleh usaha lain |
| Pengambil keputusan | Raka; siapa pun boleh mematikan fitur saat ada masalah data |
| Evaluasi | Minggu ke-2 dan ke-6 |

Dengan 24 pendaftar dan batas empat usaha per minggu, gelombang ini butuh enam minggu pendampingan. Undangan dikirim bertahap mengikuti kapasitas, bukan sekaligus, sehingga tanggal evaluasi minggu ke-2 hanya menilai dua kelompok pertama. Catat hal ini agar tidak ada yang mengira angka minggu ke-2 mewakili seluruh 40 undangan.

## 7.15 Studi Kasus

### Kasus 1: Pengumuman yang Mendahului Produk

Studio Kanvas pernah mengumumkan fitur "pengingat otomatis ke pelanggan lewat pesan" di media sosial sebelum fiturnya selesai, karena ingin memanfaatkan momen menjelang hari raya. Dua puluh orang bertanya. Fitur itu baru bisa mengirim pengingat ke pemilik usaha, bukan ke pelanggannya, dan pengiriman ke pelanggan masih memerlukan izin dan integrasi yang belum ada.

Tim punya tiga pilihan: diam dan berharap fitur segera jadi, menjelaskan bahwa fitur "dalam pengembangan" tanpa menyebut perbedaannya, atau mengoreksi dengan terang. Raka memilih yang ketiga. Ia menulis: pengingat saat ini dikirim ke pemilik usaha; pengiriman ke pelanggan belum tersedia dan belum punya tanggal. Beberapa orang mundur. Sisanya mencoba dengan harapan yang benar.

Pelajaran: kehilangan minat karena jujur lebih murah daripada kehilangan kepercayaan setelah orang membayar. Aturan tim kemudian: pengumuman hanya boleh menyebut apa yang sudah dipakai oleh setidaknya satu pengguna nyata.

### Kasus 2: Gelombang yang Terlalu Besar

Setelah beta tertutup berjalan mulus dengan sembilan usaha, Bayu mengusulkan membuka ke semua 120 kontak. Sinta menghitung: bila separuhnya mendaftar, ada 60 usaha yang butuh 90 jam pendampingan awal, sementara kapasitas tim 16 jam per minggu. Pendampingan awal saja butuh hampir enam minggu, belum dukungan lanjutan.

Tim membagi menjadi gelombang empat usaha per minggu, sambil membuat impor daftar produk dari foto catatan yang diketik ulang lebih cepat dan panduan satu halaman. Setelah waktu pendampingan turun menjadi satu jam per usaha, kapasitas menjadi:

```
1w + 0,5 x 4w = 3w <= 16, sehingga w <= 5,33 atau 5 usaha per minggu
```

Kenaikan dari empat menjadi lima terlihat kecil, tetapi berulang setiap minggu. Pelajaran: perbaikan onboarding adalah bagian dari pertumbuhan, bukan pekerjaan sampingan.

### Kasus 3: Mundur pada Waktu yang Tepat

Dua hari setelah fitur "salin pesanan lama" dibuka untuk delapan usaha, Dina melaporkan bahwa pesanan salinan memakai tanggal kirim yang lama. Dua pesanan hampir tidak dikirim. Bayu ingin memperbaikinya langsung di sistem yang berjalan dalam satu jam.

Raka mematikan saklar fitur lebih dulu, lalu menghubungi delapan usaha dan meminta mereka memeriksa pesanan yang disalin. Perbaikan dibuat dengan tenang: tanggal kirim pada salinan dikosongkan dan wajib diisi. Fitur dibuka kembali untuk dua usaha, lalu untuk semua setelah tiga hari.

Pelajaran: matikan dulu, perbaiki kemudian. Saklar fitur yang sudah disiapkan membuat keputusan ini murah. Tanpa saklar, pilihan tim hanya memperbaiki dengan terburu-buru atau mengembalikan seluruh aplikasi ke versi lama.

## 7.16 Kesalahan Umum

- **Menganggap rilis teknis sama dengan peluncuran.** Kode terpasang tidak berarti ada yang tahu, mengerti, atau terbantu.
- **Meluncurkan untuk semua orang.** Pesan menjadi kabur dan dukungan tidak bisa diarahkan.
- **Menulis kriteria setelah melihat hasil.** Angka apa pun bisa dibuat terlihat berhasil.
- **Mengejar pendaftar.** Iklan yang menghasilkan banyak akun kosong terlihat ramai tetapi tidak mengajarkan apa pun.
- **Menjanjikan yang belum ada.** Termasuk kata "segera" tanpa dasar.
- **Tidak punya cara mundur.** Akibatnya perbaikan dilakukan dalam kepanikan.
- **Membuka lebih besar daripada kapasitas dukungan.** Pengguna pertama yang kecewa sulit diajak kembali.
- **Meluncurkan lalu pindah proyek.** Minggu pertama adalah waktu belajar paling padat.
- **Menganggap pujian sebagai bukti.** Lihat apa yang dilakukan orang, bukan hanya yang mereka katakan.
- **Mengabaikan orang yang harus mengisi data.** Pemilik setuju, karyawan tidak memakai, datanya kosong.

## Rangkuman

Peluncuran adalah serangkaian keputusan, bukan satu hari. Rilis, ketersediaan, dan pengumuman sebaiknya dipisah agar kesalahan tetap murah. Ukuran persiapan mengikuti risiko, terutama bila menyentuh uang, data pribadi, atau pekerjaan harian orang. Mulai dari kelompok sempit yang benar-benar merasakan masalah, sampaikan pesan yang bisa dibuktikan, dan sebut batasnya.

Kapasitas tim membatasi kecepatan. Hitung jam pendampingan dan dukungan sebelum mengundang orang. Buka bertahap dengan kriteria yang ditulis di muka dan tiga hasil: lanjut, tahan, mundur. Siapkan saklar fitur, cadangan yang sudah dicoba, dan pesan insiden. Setelah meluncur, baca corong untuk menemukan tempat orang hilang, lalu tanyakan alasannya. Evaluasi berguna bila mengubah keputusan.

## Glosarium

- **Alfa**: tahap uji awal oleh tim sendiri.
- **Beta**: tahap uji dengan pengguna nyata sebelum dibuka luas.
- **Corong**: urutan langkah dari kenal sampai memakai, beserta jumlah orang di tiap langkah.
- **Go-to-market**: rencana membawa produk ke pengguna yang tepat sampai mereka memakai dan membayar.
- **Insiden**: kejadian yang mengganggu layanan atau membahayakan data atau uang.
- **Onboarding**: proses membantu pengguna baru sampai merasakan manfaat pertama.
- **Pintu pemeriksaan**: titik keputusan antar tahap rilis dengan kriteria tertulis.
- **Rilis**: pemasangan produk atau fitur baru di lingkungan yang dipakai.
- **Rilis bertahap**: membuka fitur kepada kelompok yang makin besar.
- **Saklar fitur**: pengaturan untuk menyalakan atau mematikan fitur bagi kelompok tertentu.
- **Saluran**: jalan yang dipakai untuk menjangkau calon pengguna.
- **Titik impas**: jumlah pelanggan saat sumbangan menutup biaya tetap.

## Soal Latihan

### A. Konsep

1. Jelaskan perbedaan rilis, ketersediaan, dan pengumuman, serta mengapa memisahkannya mengurangi risiko.
2. Mengapa perubahan satu baris perhitungan total pesanan bisa diperlakukan sebagai peluncuran besar?
3. Sebutkan minimal empat ciri kelompok pengguna pertama yang baik.
4. Mengapa kriteria lanjut atau berhenti harus ditulis sebelum hasil terlihat?
5. Apa bedanya keputusan "tahan" dan "mundur"? Berikan satu contoh masing-masing.

### B. Hitungan dan Penerapan

6. Sebuah gelombang peluncuran: 80 usaha diundang, 44 mendaftar, 33 selesai pengaturan, 22 mencapai pemakaian inti. Hitung konversi tiap langkah, konversi keseluruhan dari undangan, dan sebutkan di mana jumlah orang hilang paling banyak. Apa yang akan kamu lakukan?
7. Tiga saluran: A berbiaya Rp900.000, 12 pendaftar, 6 aktif. B berbiaya Rp2.400.000, 48 pendaftar, 8 aktif. C memakai 8 jam tim pada Rp75.000 per jam, 10 pendaftar, 5 aktif. Hitung biaya per pendaftar dan per pengguna aktif. Saluran mana yang kamu uji lagi dan mengapa?
8. Pendampingan awal 2 jam per usaha, dukungan 0,5 jam per minggu selama empat minggu, kapasitas 20 jam per minggu. Berapa usaha baru maksimal per minggu? Bila panduan menurunkan pendampingan awal menjadi 1 jam, berapa maksimalnya?
9. Harga Rp60.000 per bulan, biaya variabel Rp12.000, biaya tetap produk Rp3.600.000. Hitung jumlah pelanggan untuk impas. Bila harga diturunkan menjadi Rp45.000, berapa? Apa yang harus diketahui sebelum memutuskan menurunkan harga?
10. Kriteria pintu: selesai pengaturan minimal 70% pendaftar, pemakaian inti minimal 50% pendaftar, tanpa kehilangan data, pendampingan maksimal 2 jam per usaha. Hasil: 30 pendaftar, 24 selesai pengaturan, 13 memakai inti, tidak ada kehilangan data, rata-rata pendampingan 2,4 jam. Tentukan lanjut, tahan, atau mundur, dan susun tindakan.

### C. Kasus

11. Seorang rekan ingin mengumumkan bahwa Kanvas Pesanan "sudah dipakai ratusan usaha" dan "menjamin tidak ada pesanan terlewat". Kenyataannya ada 14 usaha beta. Tulis tanggapanmu beserta pesan pengganti.
12. Sehari setelah peluncuran terbuka, beberapa pengguna melihat daftar pesanan milik usaha lain. Susun tindakan jam demi jam, isi pesan pertama kepada pengguna, dan syarat untuk membuka kembali.

## Tugas Lapangan: Rencana Peluncuran Satu Halaman

Pilih satu hal nyata yang akan kamu rilis, sekecil apa pun. Susun satu halaman berisi:

1. Kelompok pengguna pertama, dengan nama atau daftar yang bisa dijangkau (jangan menyalin data pribadi ke dokumen yang dibagikan).
2. Satu kalimat pesan peluncuran beserta bukti dan batasnya.
3. Ukuran peluncuran dan alasannya.
4. Perhitungan kapasitas pendampingan per minggu.
5. Kriteria lanjut, tahan, dan mundur.
6. Cara membatalkan dan siapa yang memutuskan.
7. Tanggal evaluasi dan pertanyaan yang ingin dijawab.

Mintalah satu orang di luar tim membaca pesan peluncuranmu, lalu menjelaskan kembali dengan kata-kata mereka apa yang dijanjikan. Bila penjelasannya berbeda dari maksudmu, perbaiki pesannya. Jika kamu benar-benar meluncurkan, catat hasil hari ke-7 dan bawa ke bab 8.

## Bacaan Lanjutan

- Geoffrey A. Moore, *Crossing the Chasm*. Tentang memilih segmen sempit sebagai pijakan.
- April Dunford, *Obviously Awesome*. Cara merumuskan positioning.
- Marty Cagan, *Inspired*. Peran product manager dalam membawa produk ke pasar.
- Eric Ries, *The Lean Startup*. Belajar dari rilis kecil.
- Rob Fitzpatrick, *The Mom Test*. Cara bertanya kepada pengguna tanpa memancing pujian.
