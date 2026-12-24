# Bab 3. Arsitektur sebagai Keputusan Bisnis: Menimbang Trade-off

> TEC3 Kepemimpinan Engineering dan Delivery, bab 3. Bab ini tidak mengajarkan cara menulis kode atau merancang sistem sampai rinci. Yang dipelajari adalah cara memimpin keputusan teknis yang akibatnya terasa di uang, waktu, dan pilihan masa depan. Technical debt dibahas di bab 4, rilis dan keandalan operasional di bab 5, keamanan di bab 6, serta vendor di bab 7. Studio Kanvas, produk Kanvas Pesanan, dan semua tokoh di dalamnya fiktif. Semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Mengenali keputusan teknis mana yang benar-benar arsitektur dan mana yang boleh diputuskan cepat oleh pengembang.
2. Menerjemahkan tujuan bisnis menjadi kebutuhan mutu yang terukur.
3. Membandingkan bentuk sistem yang umum beserta harga yang dibayar masing-masing.
4. Menghitung biaya total dua pilihan, titik impasnya, dan akibat perbedaan asumsi.
5. Membedakan keputusan yang mudah dibalik dari yang sulit dibalik.
6. Memakai matriks berbobot dan nilai harapan tanpa tertipu oleh angkanya.
7. Menulis catatan keputusan arsitektur satu halaman yang bisa dibaca ulang setahun kemudian.

## Cara Belajar Bab Ini

Sediakan sembilan jam: empat jam membaca dan menghitung ulang contoh, dua jam soal latihan, tiga jam tugas lapangan. Kamu tidak perlu bisa memprogram. Kalau kamu terbiasa mendelegasikan urusan teknis, justru bab ini untukmu, karena delegasi yang sehat butuh dua hal: kamu tahu pertanyaan apa yang harus diajukan, dan kamu tahu jawaban seperti apa yang cukup.

Saat membaca, siapkan satu sistem yang kamu kenal, misalnya aplikasi kasir yang dipakai toko, lembar kerja pesanan pabrik, atau produk yang sedang dibangun timmu. Di setiap bagian, tanyakan: keputusan apa yang tersembunyi di sana, siapa yang membuatnya, dan apa harga yang sedang dibayar tanpa disadari.

## 3.1 Keputusan yang Mahal Dibalik

Kata arsitektur sering membuat orang membayangkan diagram rumit dan istilah asing. Definisi kerja yang lebih berguna untuk pemimpin adalah ini: **arsitektur adalah kumpulan keputusan tentang susunan sistem yang mahal atau lambat diubah kemudian**. Memilih warna tombol bukan arsitektur. Memilih apakah data pesanan disimpan di ponsel pengguna atau di server bersama adalah arsitektur, karena setelah seratus usaha memakainya, memindahkan data itu menjadi proyek tersendiri.

Ada tiga ciri yang biasanya menandai keputusan arsitektur:

- Banyak bagian lain bergantung padanya, sehingga mengubahnya berarti mengubah banyak hal sekaligus.
- Ia menentukan apa yang mudah dan apa yang sulit dilakukan selama bertahun-tahun.
- Biayanya tidak hanya uang saat ini, tetapi juga pilihan yang tertutup.

Bayangkan Studio Kanvas sedang memulai Kanvas Pesanan. Raka, yang memegang peran product manager, bertemu Bayu, pengembang aplikasinya. Bayu bertanya, "Datanya mau disimpan di mana? Perlu jalan tanpa internet? Satu usaha satu akun, atau boleh banyak pegawai?" Raka bisa menjawab, "Terserah kamu, kamu yang paham." Jawaban itu terdengar menghargai keahlian, padahal tiga pertanyaan tadi adalah pertanyaan bisnis yang memakai bahasa teknis. Apakah pengguna di pasar bisa mengandalkan sinyal? Apakah pemilik ingin karyawan mencatat tetapi tidak melihat laba? Jawabannya ada pada pengetahuan tentang pelanggan, bukan pada keahlian memprogram.

### Pembagian peran yang wajar

Pembagian berikut bekerja baik di tim kecil:

| Jenis keputusan | Contoh | Pemutus utama | Yang diminta pendapat |
| --- | --- | --- | --- |
| Tujuan dan batas bisnis | Harus bisa dipakai saat sinyal hilang | Raka (PM) | Bayu, pengguna |
| Bentuk sistem | Satu aplikasi utuh atau beberapa layanan | Bayu | Raka |
| Pilihan yang mengikat biaya | Berlangganan platform tertentu | Raka dan Bayu bersama | Sinta |
| Detail pelaksanaan | Nama fungsi, susunan folder | Bayu | Tidak perlu |

Tabel ini bukan hukum. Intinya, pemutus harus jelas, dan orang yang menanggung akibat bisnis harus ikut bicara sebelum keputusan diambil, bukan sesudah tagihan datang.

## 3.2 Mulai dari Pendorong Bisnis, Bukan dari Teknologi

Kesalahan paling umum adalah memulai dari alat. "Kita pakai layanan terpisah karena perusahaan besar memakainya." "Kita pakai basis data ini karena Bayu baru belajar dan suka." Alat menjawab kebutuhan. Kalau kebutuhannya belum ditulis, alat apa pun tampak masuk akal.

Sebelum membahas teknologi, tulis **pendorong arsitektur**, yaitu hal-hal dari luar yang akan membentuk sistem. Cukup menjawab lima pertanyaan:

1. Siapa penggunanya, berapa banyak, dan bagaimana kondisi mereka memakai sistem?
2. Apa yang paling merugikan kalau gagal?
3. Apa yang kemungkinan besar berubah dalam setahun?
4. Berapa orang yang akan merawat sistem ini, dan berapa jam mereka per minggu?
5. Berapa uang dan waktu yang tersedia sampai pengguna pertama?

Untuk Kanvas Pesanan, jawaban Raka (ilustrasi) seperti ini. Penggunanya pemilik usaha kecil yang mencatat pesanan dari pesan singkat, sering di ponsel, kadang di tempat yang sinyalnya buruk. Target tahun pertama 200 usaha, masing-masing satu sampai tiga pemakai. Yang paling merugikan adalah pesanan hilang atau tercatat ganda. Yang kemungkinan berubah: bentuk laporan, cara pesanan masuk, dan harga paket. Perawatnya praktis satu orang, Bayu, sekitar 25 jam per minggu di produk ini. Waktu sampai pengguna pertama: tiga bulan.

Lihat apa yang dikatakan daftar itu tanpa menyebut teknologi apa pun. Dua ratus usaha bukan skala besar. Satu perawat berarti setiap bagian tambahan yang harus dipantau adalah beban nyata. Pesanan hilang lebih penting daripada tampilan laporan. Kebutuhan bentuk laporan akan berubah, jadi bagian itu harus gampang diubah. Separuh perdebatan arsitektur selesai hanya dengan menulis ini.

### Kendala adalah bagian dari rancangan

Kendala seperti jumlah orang, keahlian yang ada, dan uang bukan gangguan yang harus disingkirkan. Ia bahan rancangan. Sistem yang bagus untuk tim dua puluh orang bisa menjadi sistem yang buruk untuk tim satu setengah orang, karena tidak ada yang sanggup merawatnya pada malam ketika ia rusak. Ukuran "bagus" selalu relatif terhadap siapa yang akan hidup bersamanya.

## 3.3 Atribut Mutu dan Skenario yang Bisa Diuji

Kebutuhan fungsional menyebut apa yang dilakukan sistem: mencatat pesanan, menandai lunas. TEC1 bab 6 sudah membahas cara menulisnya, termasuk kebutuhan non-fungsional dalam requirement. Di arsitektur, yang menentukan bentuk sistem justru sering **atribut mutu**: seberapa cepat, seberapa andal, seberapa mudah diubah, seberapa aman.

Masalahnya, kata-kata itu kosong kalau tidak diukur. "Sistem harus cepat" tidak bisa disetujui atau ditolak. Ubahlah menjadi skenario dengan empat unsur: situasi, rangsangan, tanggapan, dan ukuran.

| Atribut | Rumusan kosong | Skenario terukur (ilustrasi) |
| --- | --- | --- |
| Kecepatan | Harus cepat | Di ponsel murah dengan sinyal lemah, daftar pesanan hari ini tampil dalam 3 detik |
| Ketahanan | Tidak boleh hilang data | Pesanan yang disimpan saat sinyal putus tetap ada dan terkirim sekali setelah sinyal pulih |
| Kemudahan diubah | Harus fleksibel | Menambah satu kolom laporan selesai dalam dua hari kerja tanpa mengubah layar pencatatan |
| Ketersediaan | Selalu hidup | Layanan hidup 99% waktu per bulan pada tahun pertama |
| Pemisahan data | Aman | Usaha A tidak bisa melihat data usaha B, diperiksa dengan uji otomatis |

Dengan bentuk ini, Bayu bisa menjawab "bisa, dan inilah biayanya" atau "bisa, tetapi butuh dua minggu tambahan". Raka bisa memutuskan apakah dua minggu itu sepadan.

### Tidak semua atribut bisa maksimal

Atribut mutu saling menarik. Menyimpan salinan di ponsel membuat aplikasi bisa jalan tanpa sinyal, tetapi menambah kerumitan ketika dua pegawai mengubah pesanan yang sama. Memeriksa setiap tindakan dengan ketat menambah keamanan dan memperlambat. Menambah lapisan agar mudah diganti menambah kode yang harus dipahami. **Trade-off** berarti mendapat sesuatu dengan menyerahkan sesuatu yang lain. Pemimpin yang baik tidak mencari pilihan tanpa harga, karena tidak ada. Ia memastikan harganya disebut.

Cara praktisnya: pilih dua atau tiga atribut yang diutamakan untuk tahun ini, lalu tulis terang-terangan yang dikorbankan. Contoh Raka: "Utamakan ketahanan data dan kemudahan diubah. Relakan tampilan yang serba instan dan kemampuan menampung sepuluh ribu usaha." Kalimat kedua sama pentingnya dengan yang pertama.

## 3.4 Bentuk Sistem yang Umum

Kamu akan mendengar beberapa istilah. Berikut yang cukup kamu pahami.

**Monolit** adalah satu aplikasi yang dibangun dan dirilis sebagai satu kesatuan. Semua fitur ada di satu tempat. Istilah ini sering dipakai dengan nada meremehkan, padahal untuk tim kecil ia sering pilihan terbaik: satu hal yang dirilis, satu tempat mencari kesalahan, satu tagihan server.

**Monolit modular** tetap satu kesatuan saat dirilis, tetapi di dalamnya dibagi menjadi modul dengan batas jelas. Modul pesanan, modul pembayaran, modul laporan. Aturannya: modul lain hanya boleh berhubungan lewat pintu yang disepakati, tidak boleh mengambil data dapur modul lain secara langsung. Kamu mendapat kerapian tanpa beban menjalankan banyak program.

**Layanan terpisah**, sering disebut microservices kalau kecil-kecil, memecah sistem menjadi beberapa program yang dirilis sendiri-sendiri dan saling berbicara lewat jaringan. Keuntungannya: tim yang berbeda bisa merilis tanpa saling menunggu, dan bagian yang sibuk bisa diperbesar sendiri. Harganya: jaringan bisa gagal, data tersebar, pelacakan kesalahan lebih sulit, dan setiap layanan perlu dipantau.

**Serverless** atau fungsi terkelola berarti potongan program dijalankan penyedia saat dipanggil, dan kamu tidak mengurus server. Cocok untuk pekerjaan sesekali. Biayanya naik mengikuti pemakaian dan cara kerjanya mengikuti aturan penyedia.

**Platform tanpa kode atau sedikit kode** memungkinkan aplikasi disusun dari komponen siap pakai. Sangat cepat untuk awal, tetapi batasnya ditentukan vendor.

| Bentuk | Cocok bila | Harga yang dibayar |
| --- | --- | --- |
| Monolit modular | Tim kecil, produk masih berubah | Butuh disiplin menjaga batas modul |
| Layanan terpisah | Banyak tim, beban sangat berbeda antarbagian | Operasi lebih rumit, butuh lebih banyak orang |
| Fungsi terkelola | Pekerjaan sesekali, beban naik turun | Ketergantungan pada penyedia, biaya ikut pemakaian |
| Tanpa kode | Menguji ide, alur sederhana | Batas fitur dan harga di tangan vendor |

Untuk Kanvas Pesanan, dengan satu perawat dan produk yang belum pasti bentuknya, monolit modular adalah titik awal yang masuk akal. Ia juga bukan jalan buntu: modul yang batasnya rapi lebih mudah dipisahkan kelak kalau memang perlu.

### Mengapa "nanti bisa sekalian disiapkan" sering mahal

Orang sering membenarkan kerumitan dengan "kalau nanti pengguna kita jutaan". Kalau nanti itu tidak datang, kerumitannya dibayar setiap minggu selama ia tidak dipakai. Kalau datang, bentuk yang dibutuhkan sering berbeda dari yang dibayangkan. Lebih aman merancang agar **mudah diubah** daripada merancang agar **sudah siap** untuk sesuatu yang belum diketahui.

## 3.5 Data: Keputusan yang Paling Lengket

Program bisa ditulis ulang. Data yang sudah masuk, apalagi yang salah struktur, jauh lebih sulit dibetulkan. Karena itu pertanyaan tentang data layak mendapat waktu paling banyak.

Tanyakan hal-hal ini sebelum pengembangan dimulai:

- Benda apa saja yang dicatat? Pesanan, pelanggan, barang, pembayaran. Bagaimana hubungannya? TEC2 bab 4 sudah membahas model objek dari sisi pengalaman pengguna.
- Apa yang menjadi penanda unik? Nama pelanggan bisa sama. Nomor telepon bisa berganti.
- Siapa pemilik data, dan bisakah pengguna mengunduhnya dalam bentuk yang bisa dibaca?
- Data pribadi apa yang disimpan, dan apakah benar-benar perlu? Kewajiban perlindungan data ditentukan peraturan; cek yang terbaru.
- Bagaimana data dicadangkan, dan kapan terakhir kali pemulihannya dicoba?
- Apa yang terjadi pada data saat pengguna berhenti berlangganan?

Contoh kecil yang sering terlewat. Kalau harga barang hanya disimpan di daftar barang, lalu pesanan menampilkan "harga barang saat ini", maka setiap perubahan harga mengubah total pesanan lama. Keputusan yang benar adalah menyalin harga ke baris pesanan saat pesanan dibuat. Keputusan itu gratis di hari pertama dan menjadi pekerjaan pembersihan data yang menyakitkan setelah setahun.

Aturan praktisnya: **simpan apa yang terjadi, bukan hanya keadaan sekarang**, untuk hal yang nanti akan dipertanyakan. Pembayaran yang dicatat sebagai baris demi baris bisa diperiksa ulang. Satu kolom "sisa tagihan" yang ditimpa tidak bisa.

## 3.6 Bangun, Beli, atau Sewa

Hampir setiap sistem adalah campuran buatan sendiri dan milik orang lain. Login, pengiriman pesan, pembayaran, penyimpanan, dan model AI bisa dibuat sendiri atau dipakai dari penyedia. Pertanyaannya bukan "mana yang lebih keren", melainkan "di mana usaha kita harus berbeda".

Pegangan sederhana: **bangun yang menjadi alasan pelanggan memilihmu, sewa yang sudah menjadi barang umum**. Pelanggan memilih Kanvas Pesanan karena pencatatan dari pesan singkat cepat dan rapi, bukan karena studio itu menulis sistem login sendiri. Login buatan sendiri bahkan menambah risiko keamanan (bab 6).

Sebaliknya, menyewa punya harga: tagihan berulang, batas fitur, perubahan harga sepihak, dan kemungkinan layanan ditutup. Karena itu tanyakan juga cara keluarnya. Cara menilai dan mengontrak vendor dibahas di bab 7; di sini cukup dicatat bahwa setiap pilihan sewa harus disertai jawaban atas "kalau penyedia ini hilang atau harganya naik dua kali, apa yang kita lakukan, dan berapa lama?"

## 3.7 Menghitung Biaya Total

Biaya arsitektur sering hanya dilihat dari tagihan bulanan. Padahal waktu orang biasanya lebih mahal daripada server. **Biaya total kepemilikan** menjumlahkan semua biaya selama periode tertentu: pembangunan awal, langganan, perawatan, dan biaya pindah.

Raka membandingkan dua pilihan untuk menjalankan Kanvas Pesanan. Semua angka ilustrasi dalam Rp juta, dengan nilai jam pengembang 0,15 (Rp150 ribu).

- Pilihan A, platform terkelola: pasang awal 30 jam. Biaya bulanan 0,3 ditambah 0,004 per usaha aktif. Perawatan 4 jam per bulan.
- Pilihan B, server yang dikelola sendiri: pasang awal 100 jam. Biaya bulanan 0,35 ditambah 0,0005 per usaha aktif. Perawatan 14 jam per bulan.

Ubah dulu semua jam menjadi uang.

```
A: pasang = 30 x 0,15 = 4,5
   per bulan = 0,3 + 4 x 0,15 + 0,004u = 0,9 + 0,004u

B: pasang = 100 x 0,15 = 15
   per bulan = 0,35 + 14 x 0,15 + 0,0005u = 2,45 + 0,0005u
```

Huruf u adalah jumlah usaha aktif. Pada u = 200, biaya bulanan A adalah 1,7 dan B 2,55. Selama dua tahun, dengan u tetap 200:

```
A = 4,5 + 24 x 1,70 = 45,3
B = 15  + 24 x 2,55 = 76,2
```

A lebih murah sekitar 30,9. Tetapi tagihan A naik bersama pemakaian. Titik impas biaya bulanan:

```
0,9 + 0,004u = 2,45 + 0,0005u
0,0035u = 1,55
u = 443 usaha (dibulatkan ke atas)
```

Di atas sekitar 443 usaha, B lebih murah per bulan. Itu belum cukup, karena B butuh pasang awal 10,5 lebih mahal. Pada u = 1.000, biaya bulanan A adalah 4,9 dan B 2,95, selisih 1,95. Tambahan pasang awal kembali dalam:

```
10,5 / 1,95 = 5,4 bulan
```

Kesimpulan yang baik bukan "A menang". Kesimpulannya: **A untuk sekarang, dan tinjau lagi ketika usaha aktif mendekati 400**. Itu keputusan dengan pemicu peninjauan.

### Uji asumsi yang paling berpengaruh

Hitungan itu bergantung pada jam perawatan. Kalau B ternyata hanya butuh 8 jam per bulan, biaya tetapnya turun menjadi 1,55, dan titik impasnya sekitar 186 usaha, di bawah target tahun pertama. Kesimpulan berbalik. Maka pertanyaan yang benar kepada Bayu adalah "dari mana angka 14 jam itu, dan apa yang membuatnya lebih kecil?" Untuk setiap perbandingan, cari satu atau dua asumsi yang kalau salah akan membalik hasilnya, lalu periksa itu dulu. Harga platform juga berubah; cek yang terbaru di halaman resmi penyedia.

Jangan lupa biaya kesempatan. Sepuluh jam per bulan yang habis merawat server adalah sepuluh jam yang tidak dipakai membangun fitur yang diminta pelanggan.

## 3.8 Ketersediaan: Berapa yang Cukup

"Selalu hidup" terdengar wajar sampai harganya dihitung. Ketersediaan ditulis dalam persen waktu. Dalam sebulan rata-rata 730 jam:

| Ketersediaan | Waktu mati yang diperbolehkan per bulan |
| --- | --- |
| 99% | 7,3 jam |
| 99,5% | 3,65 jam |
| 99,9% | 43,8 menit |

Ada satu hal yang sering mengejutkan. Kalau sistem membutuhkan beberapa komponen yang semuanya harus hidup, ketersediaannya dikalikan, bukan dirata-rata. Tiga komponen masing-masing 99,5% menghasilkan:

```
0,995 x 0,995 x 0,995 = 0,9851
Waktu mati = (1 - 0,9851) x 730 = sekitar 10,9 jam per bulan
```

Semakin banyak mata rantai wajib, semakin rapuh rantainya. Ini alasan lain untuk tidak menambah bagian tanpa sebab. Hitungan ini menyederhanakan, karena gangguan tidak selalu saling bebas, tetapi arah pelajarannya benar.

Lalu hitung nilainya. Misalkan setiap jam mati merugikan sekitar 0,1 (Rp juta) berupa keluhan, kerja ulang, dan pelanggan yang hilang (ilustrasi kasar). Naik dari 99% ke 99,9% mengurangi waktu mati sekitar 6,6 jam, bernilai 0,66 per bulan. Kalau kenaikan itu butuh tambahan 2 per bulan, belum sepadan. Beberapa bulan kemudian, atau dengan pelanggan lain, jawabannya bisa berubah, misalnya ketika pabrik bergantung pada aplikasi untuk mengirim barang. Cara menjaga dan mengukur keandalan dibahas di bab 5; yang diputuskan di sini adalah targetnya.

## 3.9 Pintu Satu Arah dan Pintu Dua Arah

Tidak semua keputusan layak dibahas lama. Bedakan dua jenis. **Pintu dua arah** bisa dibalik dengan biaya kecil: mengganti pustaka tampilan di satu layar, mengubah susunan menu. Putuskan cepat, biarkan orang terdekat memutuskan, perbaiki bila salah. **Pintu satu arah** sulit dibalik: format data inti, bahasa pemrograman utama, penyedia tempat data pengguna bersarang, janji kepada pelanggan tentang penyimpanan. Untuk yang ini, pelan sedikit.

Dua teknik menurunkan risiko pintu satu arah.

Pertama, **ubah menjadi pintu dua arah**. Bungkus layanan luar di balik satu modul milik sendiri, sehingga seluruh aplikasi berbicara dengan modul itu, bukan langsung dengan penyedia. Mengganti penyedia pesan berarti mengubah satu modul. Sediakan juga ekspor data dalam format umum.

Kedua, **tunda sampai saat terakhir yang masih bertanggung jawab**. Menunda bukan menghindar. Menunda berarti menetapkan kapan keputusan harus diambil dan informasi apa yang dicari sampai saat itu. "Kita putuskan soal banyak cabang setelah berbicara dengan lima calon pengguna bercabang, paling lambat akhir bulan depan."

### Membayar untuk menjaga pilihan

Kadang kamu bisa membayar sedikit sekarang untuk mempertahankan pilihan nanti. Contoh: Bayu bisa menambahkan kolom penanda cabang pada data sejak awal (biaya kecil), tanpa membangun fitur cabang (biaya besar). Kalau cabang dibutuhkan, migrasinya jauh lebih ringan. Kalau tidak, yang terbuang sedikit. Pertanyaannya selalu sama: berapa harga mempertahankan pilihan itu, dibanding harga kehilangannya.

## 3.10 Matriks Keputusan Berbobot

Ketika pilihan lebih dari dua dan kriterianya beberapa, matriks berbobot membantu membuat pertimbangan terlihat. Langkahnya: tetapkan kriteria, beri bobot berjumlah 100%, beri skor 1 sampai 5 untuk tiap pilihan, kalikan, jumlahkan.

Raka, Bayu, dan Sinta menilai tiga pilihan (ilustrasi):

| Kriteria | Bobot | Monolit modular | Layanan terpisah | Tanpa kode |
| --- | --- | --- | --- | --- |
| Cepat ke pengguna pertama | 35% | 4 | 2 | 5 |
| Sanggup dirawat satu orang | 30% | 4 | 2 | 3 |
| Biaya dua tahun | 20% | 4 | 2 | 3 |
| Ruang tumbuh | 15% | 3 | 5 | 2 |

```
Monolit modular  = 0,35x4 + 0,30x4 + 0,20x4 + 0,15x3 = 3,85
Layanan terpisah = 0,35x2 + 0,30x2 + 0,20x2 + 0,15x5 = 2,45
Tanpa kode       = 0,35x5 + 0,30x3 + 0,20x3 + 0,15x2 = 3,55
```

Monolit modular unggul tipis atas tanpa kode. Selisih 0,3 pada skor yang berasal dari perkiraan tidak besar. Matriks tidak memutuskan; ia menunjukkan di mana perbedaan pendapat berada. Sinta mungkin memberi tanpa kode skor 4 untuk perawatan, dan percakapan tentang alasannya jauh lebih bernilai daripada angka akhirnya.

Uji kepekaannya. Kalau ruang tumbuh dinaikkan menjadi 35% dan kecepatan diturunkan menjadi 15%:

```
Monolit modular  = 0,15x4 + 0,30x4 + 0,20x4 + 0,35x3 = 3,65
Layanan terpisah = 0,15x2 + 0,30x2 + 0,20x2 + 0,35x5 = 3,05
Tanpa kode       = 0,15x5 + 0,30x3 + 0,20x3 + 0,35x2 = 2,95
```

Monolit modular tetap teratas. Itu tanda keputusan cukup kokoh. Kalau peringkat berbalik hanya karena bobot digeser sedikit, keputusan sebenarnya belum matang.

Tiga jebakan matriks: kriteria yang tumpang tindih sehingga satu hal dihitung dua kali, skor yang disesuaikan sampai pilihan favorit menang, dan syarat mutlak yang dicampur dengan bobot. Syarat mutlak, misalnya "data tiap usaha harus terpisah", dipakai untuk menyaring sebelum menilai, bukan diberi bobot.

## 3.11 Nilai Harapan untuk Taruhan yang Belum Pasti

Sering pertanyaannya: bayar sekarang untuk kemungkinan yang belum pasti, atau bayar nanti bila terjadi? Contoh: menyiapkan dukungan banyak cabang sejak awal butuh tambahan 18 (Rp juta). Menambahkannya kemudian butuh 45. Peluang dibutuhkan dalam dua tahun tidak diketahui.

Kalau peluangnya p, nilai harapan biaya menunggu adalah p x 45. Titik impasnya:

```
p x 45 = 18
p = 40%
```

Di bawah 40%, menunggu lebih murah dalam nilai harapan. Sekarang masukkan biaya membawa: fitur yang tidak dipakai tetap harus diuji dan dirawat, misalnya 0,5 per bulan selama 12 bulan sebelum ternyata berguna. Biaya membangun sekarang menjadi 24, dan titik impasnya:

```
p = 24 / 45 = 53%
```

Angka peluang tidak perlu persis. Cukup bertanya: apakah kamu sungguh yakin lebih dari separuh? Kalau jawabannya "mungkin seperempat", tunggu, dan cari bukti lewat discovery (TEC1 bab 2). Ingat juga bahwa nilai harapan menyembunyikan sebaran. Bila membayar 45 pada saat yang salah akan menghabiskan kas studio, pilihan yang lebih aman bisa lebih baik walaupun rata-ratanya sedikit lebih mahal.

## 3.12 Catatan Keputusan Arsitektur

Setahun kemudian orang bertanya "kenapa dulu pilih ini?" dan tidak ada yang ingat. Lalu keputusan lama dibongkar tanpa memahami alasannya, atau dipertahankan padahal alasannya sudah gugur. Obatnya murah: **catatan keputusan arsitektur**, sering disebut ADR (architecture decision record). Satu keputusan, satu catatan pendek, disimpan bersama proyek.

```
Judul   : ADR-003 Menjalankan Kanvas Pesanan di platform terkelola
Status  : Diterima, tanggal ...
Konteks : Satu perawat (Bayu), target 200 usaha, tiga bulan ke rilis.
Pilihan : (a) platform terkelola (b) server sendiri (c) tunda
Keputusan: (a).
Alasan  : Biaya dua tahun 45 vs 76 (ilustrasi); waktu rawat lebih kecil.
Akibat  : Terikat pada penyedia; ekspor data bulanan diuji; akses
          penyimpanan dibungkus satu modul.
Tinjau  : Saat usaha aktif mencapai 400, atau tarif berubah berarti.
```

Isi yang paling berharga adalah konteks, pilihan yang ditolak, dan pemicu tinjau. Catatan yang sudah diterima tidak disunting diam-diam. Kalau keputusan berubah, buat catatan baru yang menyatakan menggantikan yang lama. Dengan begitu sejarahnya tetap terbaca.

## 3.13 Arsitektur dan Susunan Tim

Pengamatan yang dikenal sebagai **hukum Conway** menyatakan bahwa rancangan sistem cenderung meniru cara orang di organisasi berkomunikasi. Tiga kelompok yang jarang bicara cenderung menghasilkan tiga bagian dengan sambungan canggung.

Untuk tim kecil, pelajarannya terbalik dari perusahaan besar. Kalau pengembangnya satu, memecah sistem menjadi lima layanan berarti satu orang memerankan lima tim. Susun sistem sesuai orang yang ada.

Tanyakan juga: kalau Bayu sakit dua minggu, siapa yang bisa memperbaiki pesanan yang macet? Arsitektur yang hanya dipahami satu orang adalah risiko bisnis. Jawabannya tidak harus orang kedua yang penuh waktu. Cukup dokumen menjalankan sistem, akses yang disimpan aman dan bisa dibuka pemilik usaha, serta seorang rekan yang pernah mencoba langkah daruratnya. Pabrik lilin keluarga mengenal masalah serupa: takaran warna yang hanya ada di kepala satu orang. Obatnya sama, yaitu pengetahuan dipindahkan ke tempat yang bisa dibaca orang lain.

## 3.14 Komponen AI dalam Arsitektur

Memasukkan model AI menambah beberapa keputusan baru. Studio Kanvas mempertimbangkan fitur yang membaca pesan pelanggan dan mengisi formulir pesanan otomatis.

Pertama, **biaya per pemakaian**. Fitur biasa hampir tidak bertambah biaya per klik. Model yang dipanggil lewat layanan bertambah biaya per panggilan. Misalkan (ilustrasi) 200 usaha mengirim 150 pesan per bulan:

```
Panggilan = 200 x 150 = 30.000 per bulan
Biaya     = 30.000 x Rp50 = Rp1,5 juta per bulan
Per usaha = Rp7.500
```

Kalau langganan Rp75 ribu per usaha, biaya model memakan 10% pendapatan. Pemakai berat yang mengirim 900 pesan menghabiskan Rp45 ribu, atau 60%. Keputusan harga (paket dengan batas pemakaian) dan keputusan arsitektur menjadi satu. Tarif penyedia berubah; cek yang terbaru.

Kedua, **hasil yang tidak pasti**. Model bisa salah membaca jumlah atau tanggal. Rancangan yang bertanggung jawab menampilkan hasil sebagai usulan yang dikonfirmasi pengguna sebelum disimpan, dan menyediakan jalan manual ketika layanan mati.

Ketiga, **data yang dikirim keluar**. Pesan pelanggan bisa memuat nama, alamat, dan nomor telepon. Putuskan apa yang benar-benar perlu dikirim, baca ketentuan penyedia tentang penyimpanan dan pemakaian data, dan beri tahu pengguna. Ini kewajiban privasi, bukan hiasan.

Keempat, **ketergantungan**. Model bisa diganti atau dihentikan penyedianya. Simpan sekumpulan contoh pesan beserta jawaban benarnya, sehingga model pengganti bisa diuji sebelum dipakai.

## 3.15 Percobaan Teknis Singkat

Ketika perdebatan berputar karena tidak ada yang tahu jawabannya, hentikan debat dan lakukan **spike**: percobaan teknis pendek dengan batas waktu dan satu pertanyaan. "Dalam dua hari, apakah pesanan yang disimpan tanpa sinyal bisa terkirim tepat sekali setelah tersambung?" Hasilnya adalah jawaban, bukan kode yang langsung dipakai. Tulis hasilnya di catatan keputusan. Spike tanpa pertanyaan dan tanpa batas waktu berubah menjadi proyek sampingan yang tidak pernah selesai.

## 3.16 Memimpin Keputusan Tanpa Menjadi Arsitek

Raka tidak perlu tahu cara membangun sistem. Ia perlu memimpin percakapan dengan pertanyaan yang baik:

- Masalah bisnis apa yang diselesaikan pilihan ini?
- Apa pilihan paling sederhana yang memenuhi kebutuhan, dan mengapa tidak itu?
- Apa yang menjadi sulit setelah ini diputuskan?
- Asumsi mana yang kalau salah akan membalik keputusan?
- Berapa jam per bulan untuk merawatnya, dan oleh siapa?
- Bagaimana cara keluar, dan apa pemicu kita meninjau lagi?

Cara bertanya menentukan kejujuran jawabannya. "Kenapa kamu pilih yang rumit?" membuat orang membela diri. "Bantu aku memahami apa yang kita dapat dari bagian tambahan ini" membuka diskusi. Beri ruang bagi Bayu untuk berkata "aku belum tahu", lalu sediakan waktu untuk mencari tahu. Dan setelah diputuskan bersama, dukung keputusan itu walaupun bukan pilihan favorit semua orang, sambil menjaga pemicu tinjaunya.

Waspadai juga dorongan yang tidak diucapkan. Pengembang boleh ingin belajar teknologi baru; itu wajar dan baik bagi motivasi. Yang tidak sehat adalah menyamarkannya sebagai kebutuhan produk. Sediakan waktu belajar yang diakui sebagai waktu belajar, terpisah dari keputusan inti.

## 3.17 Menggambar Sistem agar Bisa Dibicarakan

Perdebatan arsitektur sering kacau karena setiap orang membayangkan gambar yang berbeda. Kamu tidak butuh notasi resmi. Cukup dua gambar kasar.

Gambar pertama adalah **peta konteks**: sistemmu sebagai satu kotak, dikelilingi orang dan sistem lain yang berhubungan dengannya.

```
  Pemilik usaha ----\
  Pegawai ----------->  [ KANVAS PESANAN ]  ----> Layanan pesan
  Pembeli (tidak login)        |       |
                               |       +------> Penyedia pembayaran
                               +--------------> Model AI (opsional)
```

Gambar ini menjawab: siapa yang bergantung pada kita, kepada siapa kita bergantung, dan data apa yang keluar masuk. Setiap panah keluar adalah sesuatu yang bisa gagal, bisa berubah harga, dan mungkin membawa data pribadi.

Gambar kedua adalah **bagian di dalam kotak**: aplikasi di ponsel, program di server, tempat penyimpanan, dan pekerjaan terjadwal seperti pengiriman laporan. Untuk setiap bagian, tulis satu kalimat tugasnya dan siapa yang tahu cara memperbaikinya. Pendekatan berlapis seperti ini dikenal luas lewat model C4 dari Simon Brown, tetapi kamu boleh berhenti di dua lapis.

Lalu lakukan **penelusuran satu kejadian**. Ambil satu pesanan dan ikuti dengan jari: dicatat di ponsel, sinyal putus, tersimpan lokal, sinyal pulih, dikirim, disimpan di server, muncul di laporan. Di setiap panah, tanyakan "kalau gagal di sini, apa yang dilihat pengguna, dan bagaimana kita tahu?" Penelusuran ini sering menemukan lubang yang tidak terlihat di diagram, misalnya pesanan yang terkirim dua kali karena pengguna menekan tombol lagi saat mengira gagal. Obat yang umum adalah memberi setiap pesanan penanda unik sejak dibuat di ponsel, sehingga server bisa mengenali kiriman ulang dan tidak mencatat dua kali.

## 3.18 Mengubah Arsitektur Secara Bertahap

Arsitektur tidak selesai sekali jadi. Yang benar pada dua puluh usaha bisa salah pada dua ribu. Perubahan besar yang aman biasanya dilakukan bertahap.

Pola yang sering dipakai dikenal sebagai **strangler fig**, istilah yang dipopulerkan Martin Fowler dari pohon ara yang tumbuh membungkus pohon inang. Bagian baru dibangun di samping yang lama. Sebagian lalu lintas dialihkan ke bagian baru, hasilnya diperiksa, kemudian sisanya dialihkan. Bagian lama dimatikan paling akhir. Selama proses, produk tetap melayani pengguna.

Contoh: Bayu ingin memisahkan pembuatan laporan karena laporan bulanan membuat aplikasi lambat di akhir bulan. Urutannya:

1. Ukur dulu: seberapa lambat, kapan, dan bagi siapa. Tanpa angka awal, kamu tidak tahu apakah perubahan berhasil.
2. Rapikan batas modul laporan di dalam aplikasi yang sama. Sering langkah ini saja sudah cukup.
3. Jalankan perhitungan laporan sebagai pekerjaan terjadwal malam hari.
4. Bandingkan angka laporan lama dan baru untuk periode yang sama. Harus cocok sampai rupiah.
5. Alihkan pengguna sedikit demi sedikit, dengan cara kembali yang jelas.
6. Hapus jalur lama setelah satu atau dua siklus bulanan berjalan baik.

Perhatikan bahwa memisahkan menjadi layanan tersendiri tidak muncul di daftar itu, kecuali langkah 2 dan 3 ternyata tidak cukup. Pilih perubahan terkecil yang menyelesaikan masalah yang terukur.

### Kapan meninjau

Selain pemicu yang tertulis di ADR, jadwalkan tinjauan ringan tiap enam bulan. Tanyakan empat hal: asumsi mana yang sudah tidak benar, bagian mana yang paling sering menghambat perubahan, biaya mana yang naik lebih cepat dari pendapatan, dan bagian mana yang hanya dipahami satu orang. Jawabannya menjadi bahan bab 4 tentang technical debt.

## 3.19 Contoh Utuh: Rapat Keputusan Satu Jam

Berikut cara Studio Kanvas memutuskan penyimpanan foto bukti transfer yang diunggah pembeli (fiktif).

**Sebelum rapat.** Bayu menulis satu halaman: kebutuhan, dua pilihan, perkiraan biaya, dan yang belum diketahui. Raka menambahkan pendorong bisnis. Semua membacanya lebih dulu.

**Sepuluh menit pertama: sepakati masalah.** Pembeli mengirim bukti transfer, pemilik usaha sulit menemukannya kembali. Skenario: foto yang ditempel pada pesanan bisa dibuka dalam 5 detik, hanya oleh usaha pemiliknya.

**Dua puluh menit: bahas pilihan.** (a) Menyimpan foto di basis data bersama data pesanan. Sederhana, tetapi basis data membengkak dan cadangan menjadi lambat. (b) Menyimpan foto di layanan penyimpanan berkas, basis data hanya menyimpan alamatnya. Satu komponen tambahan, biaya per ukuran, dan aturan akses harus disetel benar.

**Lima belas menit: cari yang bisa salah.** Sinta bertanya apakah foto perlu disimpan selamanya. Raka mengakui belum tahu. Disepakati simpan 12 bulan, dapat diunduh, dan diberitahukan kepada pengguna. Bayu mengingatkan bahwa alamat berkas tidak boleh bisa ditebak dan aksesnya harus diperiksa.

**Sepuluh menit: putuskan.** Pilihan (b). Pemicu tinjau: biaya penyimpanan lebih dari 5% pendapatan bulanan, atau pengguna meminta simpan lebih lama.

**Lima menit: tugas.** Bayu menulis ADR dan uji akses antarusaha; Raka menulis teks pemberitahuan; Sinta menguji alur unggah di ponsel murah.

Rapat ini berhasil karena bahannya dibaca sebelumnya, perdebatan dimulai dari masalah, dan hasilnya tertulis. Kalau sebuah keputusan tidak bisa diambil karena ada yang belum diketahui, rapat menghasilkan spike dengan pemilik dan tanggal, bukan rapat ulang tanpa bahan baru.

## 3.20 Satu Sistem untuk Banyak Usaha

Produk seperti Kanvas Pesanan melayani banyak usaha dari satu sistem. Keputusan tentang cara memisahkan mereka termasuk pintu satu arah, jadi layak dibahas sejak awal. Ada dua pendekatan yang sering dipakai.

Pada **penyimpanan bersama**, semua usaha berbagi tabel yang sama dan setiap baris diberi penanda usaha. Murah dan sederhana dirawat: satu perubahan struktur berlaku untuk semua. Risikonya, satu kelalaian di satu kueri bisa menampilkan data usaha lain. Karena itu penyaringan menurut usaha sebaiknya dilakukan di satu tempat yang pasti dilewati, bukan ditulis ulang di setiap fitur, dan diuji otomatis dengan dua usaha contoh.

Pada **penyimpanan terpisah**, setiap usaha punya basis data sendiri. Kebocoran antarusaha lebih sulit terjadi dan data satu pelanggan mudah diekspor atau dipulihkan. Harganya: dua ratus basis data berarti dua ratus perubahan struktur, dua ratus cadangan, dan biaya yang naik per pelanggan.

Untuk tim satu pengembang dengan pelanggan kecil, penyimpanan bersama dengan pemisahan yang diuji biasanya lebih realistis. Yang penting, keputusan itu ditulis dengan risikonya, dan pemicu tinjau disebut, misalnya bila ada pelanggan yang secara kontrak meminta data terpisah. Jangan menjanjikan kepada pelanggan bentuk pemisahan yang tidak kamu jalankan.

Ada juga pertanyaan tentang **tetangga berisik**: satu usaha yang mengimpor puluhan ribu baris bisa memperlambat semua yang lain. Obat awalnya sederhana, yaitu batas ukuran impor dan pekerjaan besar dijalankan di belakang layar. Tidak perlu membangun sistem antrean rumit sebelum masalahnya nyata, tetapi catat batasnya supaya penjualan tidak menjanjikan yang tidak sanggup dipenuhi.

## 3.21 Studi Kasus

### Kasus 1: Lima layanan untuk dua puluh pengguna (fiktif)

Seorang pendiri merekrut pengembang lepas yang membangun aplikasi pemesanan katering sebagai lima layanan terpisah. Pengguna awalnya dua puluh. Setelah enam bulan pengembang itu pindah, dan penggantinya butuh tiga minggu hanya untuk menjalankan sistem di laptopnya. Perubahan kecil pada harga menu menyentuh tiga layanan.

Pendiri menyadari tidak pernah bertanya siapa yang akan merawat. Ia meminta penggabungan bertahap menjadi satu aplikasi dengan modul yang jelas, dimulai dari dua layanan yang paling sering berubah bersama. Pelajaran: ukuran sistem harus mengikuti ukuran tim dan beban nyata. Penggabungan dilakukan bertahap karena menulis ulang sekaligus membuat produk berhenti berkembang.

### Kasus 2: Aplikasi tanpa kode yang kehabisan ruang (fiktif)

Sebuah usaha jasa membuat aplikasi jadwal dengan platform tanpa kode dalam seminggu. Berhasil. Setahun kemudian mereka butuh aturan pembagian jadwal yang tidak didukung, dan harga paket yang cocok jauh lebih mahal. Ekspor data hanya menghasilkan sebagian kolom.

Keputusan awalnya tidak salah: ia membuktikan orang mau memakai. Kesalahannya tidak menulis pemicu tinjau dan tidak mencoba ekspor sejak awal. Perbaikannya: memetakan kolom yang hilang, meminta data lengkap kepada penyedia, lalu memindahkan satu fungsi demi satu fungsi.

### Kasus 3: Kanvas Pesanan dan mode tanpa sinyal

Dua pengguna uji mengeluh pesanan sulit dicatat di pasar. Bayu mengusulkan mode tanpa sinyal penuh: semua fitur jalan luring dan disamakan belakangan, perkiraan lima minggu. Sinta mengingatkan bahwa yang dikeluhkan hanya pencatatan pesanan baru.

Raka menulis skenario mutunya: "Pesanan baru bisa disimpan tanpa sinyal dan terkirim sekali saat tersambung." Laporan dan pengubahan pesanan lama tetap butuh sinyal. Bayu memperkirakan dua minggu untuk versi sempit, setelah spike dua hari membuktikan pengiriman tanpa duplikat bisa dilakukan. Raka mencatat keputusan beserta yang dikorbankan, dengan pemicu tinjau: bila keluhan tentang mengubah pesanan luring muncul dari lebih dari tiga usaha.

## 3.22 Kesalahan Umum

- Memulai dari teknologi favorit, lalu mencari kebutuhan untuk membenarkannya.
- Menyerahkan seluruh keputusan kepada pengembang, termasuk bagian yang sebenarnya pertanyaan bisnis.
- Menulis kebutuhan mutu tanpa ukuran.
- Menyiapkan sistem untuk skala yang tidak ada buktinya.
- Membandingkan biaya hanya dari tagihan bulanan, tanpa jam perawatan.
- Menganggap skor matriks sebagai kebenaran, atau menggeser bobot sampai pilihan favorit menang.
- Tidak mencatat alasan, sehingga keputusan diperdebatkan ulang setiap beberapa bulan.
- Tidak pernah mencoba memulihkan cadangan atau mengekspor data.
- Menganggap semua keputusan sama berat: lambat untuk hal sepele, terburu-buru untuk hal yang mengikat.

## Rangkuman

Arsitektur adalah keputusan susunan sistem yang mahal dibalik, dan karena itu keputusan bisnis. Mulai dari pendorong: pengguna, kerugian terbesar, hal yang akan berubah, perawat, dan batas waktu. Ubah atribut mutu menjadi skenario terukur, lalu akui trade-off-nya. Untuk tim kecil, monolit modular sering menjadi awal yang waras. Data adalah keputusan paling lengket. Hitung biaya total termasuk jam orang, cari titik impas dan asumsi yang bisa membalik hasil. Ingat bahwa komponen berantai menurunkan ketersediaan. Perlakukan pintu satu arah dengan hati-hati, pakai matriks dan nilai harapan sebagai alat berpikir, dan tulis catatan keputusan dengan pemicu tinjau.

## Glosarium

- **Arsitektur**: keputusan susunan sistem yang mahal diubah.
- **Atribut mutu**: sifat seperti kecepatan, ketahanan, dan kemudahan diubah.
- **Skenario mutu**: kebutuhan mutu dengan situasi, rangsangan, tanggapan, dan ukuran.
- **Trade-off**: memperoleh sesuatu dengan mengorbankan yang lain.
- **Monolit modular**: satu aplikasi dirilis utuh dengan modul berbatas jelas.
- **Layanan terpisah**: beberapa program yang dirilis sendiri-sendiri.
- **Biaya total kepemilikan**: seluruh biaya selama periode, termasuk waktu orang.
- **Ketersediaan**: persentase waktu sistem bisa dipakai.
- **ADR**: catatan keputusan arsitektur.
- **Spike**: percobaan teknis singkat dengan batas waktu untuk menjawab satu pertanyaan.
- **Hukum Conway**: rancangan sistem cenderung meniru pola komunikasi organisasi.

## Soal Latihan

### A. Konsep

1. Apa yang membuat sebuah keputusan teknis layak disebut arsitektur? Beri satu contoh yang bukan.
2. Ubah kalimat "aplikasinya harus gampang dikembangkan" menjadi skenario mutu yang bisa diperiksa.
3. Mengapa monolit modular sering cocok untuk tim satu atau dua pengembang? Kapan alasan itu gugur?
4. Jelaskan perbedaan pintu satu arah dan pintu dua arah, serta satu cara mengubah yang pertama menjadi lebih mirip yang kedua.
5. Bagian mana dari catatan keputusan arsitektur yang paling sering hilang, dan mengapa itu berbahaya?

### B. Hitungan dan Penerapan

6. Pilihan P: pasang 40 jam, biaya bulanan 0,5 ditambah 0,003 per usaha, perawatan 5 jam. Pilihan Q: pasang 120 jam, biaya bulanan 0,6 ditambah 0,001 per usaha, perawatan 12 jam. Nilai jam 0,15 (Rp juta). Hitung titik impas biaya bulanan, lalu waktu pengembalian selisih pasang awal pada 1.500 usaha.
7. Sebuah fitur butuh tiga komponen wajib dengan ketersediaan 99,9%, 99,5%, dan 99%. Berapa ketersediaan gabungannya dan perkiraan waktu mati per bulan (730 jam)? Komponen mana yang layak diperbaiki dulu?
8. Kriteria dan bobot: kecepatan 40%, perawatan 35%, biaya 25%. Pilihan X berskor 5, 2, 3 dan pilihan Y berskor 3, 4, 4. Hitung skornya. Pada bobot kecepatan berapa keduanya seri bila bobot biaya tetap 25%?
9. Menyiapkan integrasi pembayaran sejak awal menambah 12 (Rp juta) dan biaya rawat 0,4 per bulan selama 10 bulan. Membangunnya belakangan 32. Hitung peluang impasnya.
10. Fitur AI dipakai 120 usaha, rata-rata 250 pesan per bulan, biaya Rp40 per pesan, langganan Rp60 ribu per usaha. Hitung biaya total, biaya per usaha, persentasenya terhadap langganan, dan batas pesan per usaha bila biaya model maksimal 15% langganan.

### C. Kasus

11. Pak Hasan ingin aplikasi pencatatan produksi pabrik lilin. Internet di area produksi tidak stabil, pencatatnya karyawan yang tidak terbiasa mengetik, dan tidak ada orang teknis tetap. Tulis pendorong arsitektur, dua skenario mutu, pilihan bentuk yang kamu usulkan, dan apa yang dikorbankan.
12. Bayu ingin memecah Kanvas Pesanan menjadi layanan terpisah "supaya siap tumbuh", perkiraan enam minggu, padahal usaha aktif baru 60. Bagaimana kamu memimpin percakapannya dan apa keputusanmu? Sertakan pemicu tinjau.

## Tugas Lapangan: Satu Catatan Keputusan dan Satu Perbandingan Biaya

1. Pilih satu keputusan teknis nyata yang sedang atau pernah dibuat di usahamu, misalnya tempat menyimpan data pesanan.
2. Tulis lima pendorong arsitekturnya.
3. Tulis tiga skenario mutu terukur dan tandai yang diutamakan.
4. Bandingkan dua pilihan dengan biaya total dua tahun, termasuk jam orang. Gunakan tarif yang kamu cek sendiri dan catat tanggalnya.
5. Cari satu asumsi yang bisa membalik hasil.
6. Tulis ADR satu halaman dengan pemicu tinjau, lalu minta seorang rekan membacanya tanpa penjelasanmu. Catat pertanyaan yang muncul dan perbaiki.
7. Coba ekspor data atau pemulihan cadangan sekali, dengan data uji bila perlu, dan catat hasilnya.

## Bacaan Lanjutan

- Mark Richards dan Neal Ford, *Fundamentals of Software Architecture*.
- Neal Ford, Mark Richards, Pramod Sadalage, dan Zhamak Dehghani, *Software Architecture: The Hard Parts*.
- Martin Kleppmann, *Designing Data-Intensive Applications*, untuk yang ingin memahami data lebih dalam.
- Len Bass, Paul Clements, dan Rick Kazman, *Software Architecture in Practice*.
- Sam Newman, *Monolith to Microservices*.
