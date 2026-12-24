# Bab 7. Game Theory

> C04 Managerial Economics. Bab ini memakai cara berpikir marginal dan biaya peluang dari bab 1, elastisitas dari bab 3, biaya dari bab 4, serta struktur pasar dari bab 5. Siapkan kertas, karena kamu akan sering menggambar tabel dua kali dua.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Mengenali kapan sebuah keputusan bersifat strategis, yaitu hasilnya bergantung pada apa yang dilakukan pihak lain.
2. Menyusun matriks payoff, mencari strategi dominan, respons terbaik, dan keseimbangan Nash.
3. Menjelaskan dilema tahanan dan mengapa dua pihak yang rasional bisa sama-sama rugi.
4. Menganalisis permainan berurutan dengan penalaran mundur, lalu menilai apakah sebuah ancaman atau janji kredibel.
5. Menghitung volume yang dibutuhkan agar pemotongan harga tidak merugikan, dan memilih respons terhadap perang harga.
6. Menjelaskan mengapa hubungan berulang membuat kerja sama lebih mungkin, serta batas hukum dari kerja sama antarpesaing.

Kalau di akhir bab kamu bisa menjawab "kalau saya melakukan ini, apa yang paling mungkin dia lakukan, dan apakah saya masih senang sesudahnya?", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Bab ini cukup untuk satu sampai dua minggu. Baca 7.1 sampai 7.3 sambil menyalin setiap tabel payoff di kertas dan mencari sendiri jawabannya sebelum membaca penjelasan. Lanjutkan ke permainan berurutan dan komitmen. Bagian perang harga (7.7) paling dekat dengan usaha nyata, jadi hitung ulang angkanya dengan spreadsheet dan ganti dengan angkamu sendiri. Setelah itu kerjakan soal tanpa melihat kunci.

Semua angka tentang Pabrik Lilin Pelita Jaya (fiktif) dan pesaingnya adalah **angka ilustrasi**. Studio Kanvas juga usaha fiktif.

## 7.1 Ketika Hasilmu Bergantung pada Orang Lain

Di bab-bab sebelumnya, sebagian besar keputusan diperlakukan seperti keputusan melawan alam. Kamu menghitung biaya, memperkirakan permintaan, lalu memilih. Dunia di luar dianggap tidak sedang memikirkanmu.

Kenyataannya sering berbeda. Kalau Pak Hasan menurunkan harga lilin, produsen lain di pasar yang sama mungkin ikut menurunkan. Kalau Studio Kanvas menawarkan garansi perbaikan gratis, studio pesaing bisa menirunya. Kalau Dina meminta supplier memberi tempo lebih panjang, supplier akan menimbang apa akibatnya terhadap pelanggan lain.

**Game theory** (teori permainan) adalah cara berpikir terstruktur tentang situasi seperti ini: beberapa pengambil keputusan, masing-masing punya pilihan, dan hasil setiap orang bergantung pada pilihan semuanya. Kata "permainan" tidak berarti main-main. Ia hanya berarti ada aturan, pemain, langkah, dan hasil.

### Empat unsur sebuah permainan

| Unsur | Arti | Contoh di pasar lilin |
|---|---|---|
| Pemain (players) | Siapa yang keputusannya memengaruhi hasil | Pelita Jaya dan satu pesaing |
| Strategi (strategies) | Pilihan yang tersedia | Harga tetap atau harga turun |
| Payoff | Hasil bagi tiap pemain untuk tiap kombinasi pilihan | Margin kontribusi per bulan |
| Aturan dan informasi | Siapa bergerak dulu, apa yang diketahui, apakah diulang | Harga diumumkan bersamaan atau satu dulu |

Menuliskan empat unsur ini sudah separuh manfaatnya. Banyak keputusan buruk terjadi karena pengambil keputusan hanya menulis pilihannya sendiri dan lupa menulis pilihan pihak lain.

### Kapan game theory berguna

Game theory paling berguna kalau jumlah pemain yang penting sedikit. Di pasar persaingan sempurna (bab 5), satu penjual terlalu kecil untuk memengaruhi harga, sehingga tidak perlu memikirkan reaksi siapa pun. Di monopoli murni, tidak ada pesaing yang perlu dipikirkan, walaupun pelanggan dan regulator tetap ada. Di oligopoli, atau di pasar lokal dengan dua atau tiga pemasok utama, reaksi lawan sangat menentukan.

Pasar produk seperti lilin bisa terlihat punya banyak penjual, tetapi untuk satu toko grosir di satu kota, pilihan pemasok yang sungguh dipertimbangkan mungkin hanya dua atau tiga. Di tingkat itulah permainannya terjadi.

### Tiga hal yang tidak dijanjikan

Pertama, game theory tidak meramal dengan pasti. Ia menunjukkan pola yang masuk akal kalau pemain bertindak sesuai payoff yang kamu tulis. Kalau payoff yang kamu tulis salah, kesimpulannya ikut salah.

Kedua, orang tidak selalu menghitung. Pemilik usaha bisa marah, gengsi, atau sedang butuh kas. Semua itu sah, dan bisa dimasukkan ke payoff.

Ketiga, game theory tidak menyuruhmu curiga kepada semua orang. Banyak hasil terbaiknya justru tentang cara membangun kerja sama.

## 7.2 Matriks Payoff, Respons Terbaik, dan Keseimbangan

Bentuk paling sederhana adalah permainan dua pemain dengan dua pilihan, dimainkan **serentak** (simultaneous). Serentak bukan berarti pada detik yang sama, melainkan masing-masing memilih tanpa tahu pilihan lawan.

Permainannya ditulis dalam **matriks payoff**. Pilihan pemain pertama di baris, pilihan pemain kedua di kolom. Tiap sel berisi dua angka: payoff pemain baris, lalu payoff pemain kolom.

Contoh. Pelita Jaya dan sebuah pesaing fiktif, Lilin Cahaya Timur, masing-masing sedang memutuskan apakah akan ikut bazar akhir tahun. Angka dalam juta rupiah, margin tambahan setelah biaya stan (angka ilustrasi).

| Pelita Jaya / Cahaya Timur | Ikut | Tidak ikut |
|---|---|---|
| Ikut | 2 , 2 | 5 , 0 |
| Tidak ikut | 0 , 5 | 1 , 1 |

Angka 1 pada sel kanan bawah berarti kalau keduanya tidak ikut, masing-masing tetap mendapat sedikit penjualan tambahan lewat jalur biasa.

### Strategi dominan

Lihat dari sudut Pelita Jaya. Kalau Cahaya Timur ikut, Pelita Jaya mendapat 2 bila ikut dan 0 bila tidak. Lebih baik ikut. Kalau Cahaya Timur tidak ikut, Pelita Jaya mendapat 5 bila ikut dan 1 bila tidak. Lebih baik ikut.

Apa pun yang dilakukan lawan, ikut lebih baik. Pilihan seperti ini disebut **strategi dominan** (dominant strategy). Kalau kamu punya strategi dominan, keputusanmu mudah: jalankan, tanpa perlu menebak lawan.

Cahaya Timur punya payoff simetris, jadi strategi dominannya juga ikut. Hasil yang diperkirakan: keduanya ikut, masing-masing mendapat 2.

Kebalikannya adalah **strategi yang didominasi** (dominated strategy): pilihan yang selalu lebih buruk daripada pilihan lain. Pilihan seperti itu bisa dicoret. Kadang, setelah satu pilihan dicoret, pilihan lawan menjadi jelas, lalu pilihanmu ikut menjadi jelas.

### Respons terbaik

Tidak semua permainan punya strategi dominan. Alat yang selalu bisa dipakai adalah **respons terbaik** (best response): pilihan terbaikmu untuk satu pilihan lawan tertentu.

Cara praktisnya:

1. Untuk setiap kolom (pilihan lawan), lingkari payoff pertama yang tertinggi.
2. Untuk setiap baris (pilihanmu), lingkari payoff kedua yang tertinggi.
3. Sel yang kedua angkanya terlingkari adalah keseimbangan.

### Keseimbangan Nash

**Keseimbangan Nash** (Nash equilibrium), dinamai dari matematikawan John Nash, adalah kombinasi pilihan di mana tidak ada pemain yang bisa mendapat hasil lebih baik dengan mengubah pilihannya sendirian. Setiap pilihan adalah respons terbaik terhadap pilihan yang lain.

Ada tiga hal yang perlu diingat.

- Keseimbangan tidak sama dengan hasil terbaik bersama. Ia hanya stabil.
- Sebuah permainan bisa punya lebih dari satu keseimbangan.
- Sebagian permainan tidak punya keseimbangan dalam pilihan pasti. Contohnya suit batu, gunting, kertas: pemain terbaik mengacak pilihannya. Ini disebut **strategi campuran** (mixed strategy). Di bisnis, contohnya pemeriksaan mutu acak, yang akan muncul lagi di bab 8.

### Contoh dengan respons terbaik

Dua toko lilin hias fiktif, A dan B, memilih tema koleksi untuk musim depan: klasik atau wangi. Payoff dalam juta rupiah (angka ilustrasi).

| A / B | Klasik | Wangi |
|---|---|---|
| Klasik | 3 , 3 | 7 , 6 |
| Wangi | 6 , 7 | 4 , 4 |

Kalau B memilih klasik, A lebih baik memilih wangi (6 dibanding 3). Kalau B memilih wangi, A lebih baik klasik (7 dibanding 4). Tidak ada strategi dominan. Dengan cara yang sama untuk B, muncul dua keseimbangan: (klasik, wangi) dan (wangi, klasik). Keduanya ingin berbeda, tetapi masing-masing lebih suka menjadi yang klasik (mendapat 7).

Di situasi begini, siapa yang bergerak dulu dan mengumumkan dengan jelas biasanya mendapat posisi yang diinginkan. Kita kembali ke soal ini di 7.5.

## 7.3 Dilema Tahanan

Permainan paling terkenal di game theory adalah **dilema tahanan** (prisoner's dilemma).

### Cerita klasiknya

Dua tersangka ditahan terpisah. Masing-masing bisa diam atau mengaku. Kalau keduanya diam, keduanya dihukum ringan, misalnya 1 tahun. Kalau satu mengaku dan yang lain diam, yang mengaku bebas dan yang diam dihukum 10 tahun. Kalau keduanya mengaku, keduanya dihukum 6 tahun.

| Tersangka 1 / Tersangka 2 | Diam | Mengaku |
|---|---|---|
| Diam | -1 , -1 | -10 , 0 |
| Mengaku | 0 , -10 | -6 , -6 |

Mengaku adalah strategi dominan bagi keduanya. Hasilnya (-6, -6), padahal kalau keduanya diam hasilnya (-1, -1). Masing-masing bertindak masuk akal, dan hasil bersamanya buruk.

### Versi harga lilin

Sekarang pindahkan ke pasar. Pelita Jaya dan Cahaya Timur sama-sama menjual lilin polos ke toko grosir seharga Rp 6.000 per batang. Biaya variabel Rp 3.600. Masing-masing menjual 8.000 batang per bulan (angka ilustrasi). Keduanya mempertimbangkan menurunkan harga ke Rp 5.400.

Perkiraan volume:

- Keduanya bertahan di Rp 6.000: masing-masing 8.000 batang.
- Satu turun, satu bertahan: yang turun menjual 12.000, yang bertahan 5.000.
- Keduanya turun: masing-masing 8.800, karena pasar hanya membesar sedikit.

Margin kontribusi per bulan, dalam juta rupiah:

```
Bertahan berdua  : 8.000  x (6.000 - 3.600) = 19,20 juta
Turun sendirian  : 12.000 x (5.400 - 3.600) = 21,60 juta
Ditinggal turun  : 5.000  x (6.000 - 3.600) = 12,00 juta
Turun berdua     : 8.800  x (5.400 - 3.600) = 15,84 juta
```

| Pelita Jaya / Cahaya Timur | Tetap Rp 6.000 | Turun Rp 5.400 |
|---|---|---|
| Tetap Rp 6.000 | 19,20 , 19,20 | 12,00 , 21,60 |
| Turun Rp 5.400 | 21,60 , 12,00 | 15,84 , 15,84 |

Periksa respons terbaiknya. Kalau pesaing tetap, turun memberi 21,60 dibanding 19,20. Kalau pesaing turun, turun memberi 15,84 dibanding 12,00. Turun adalah strategi dominan. Keduanya turun, dan masing-masing kehilangan 3,36 juta per bulan dibanding kalau tidak ada yang bergerak.

Perhatikan dua hal. Pertama, tidak ada yang bodoh di sini. Kedua, pembeli menikmati harga lebih murah. Dari sudut masyarakat, persaingan seperti ini sering baik. Dari sudut dua produsen, ia menyakitkan.

### Ciri dilema tahanan

Sebuah situasi adalah dilema tahanan kalau urutan payoff tiap pemain seperti ini:

```
T (menyimpang sendirian) > R (kerja sama berdua) > P (menyimpang berdua) > S (dikhianati)
Contoh harga: 21,60 > 19,20 > 15,84 > 12,00
```

Huruf-huruf itu singkatan yang lazim: *temptation*, *reward*, *punishment*, dan *sucker*.

Pola yang sama muncul di banyak tempat.

| Situasi | "Kerja sama" | "Menyimpang" |
|---|---|---|
| Dua produsen lilin | Menjaga harga | Banting harga |
| Dua studio software | Menawar dengan lingkup wajar | Menjanjikan revisi tanpa batas |
| Dua media | Judul jujur | Judul memancing klik |
| Dua karyawan satu target tim | Sama-sama bekerja penuh | Menumpang hasil teman |

### Kalau volume tidak seperti perkiraan

Kesimpulan di atas bergantung pada angka volume. Kalau pembeli ternyata setia dan hanya sedikit yang pindah, misalnya penurunan sendirian hanya menaikkan volume ke 9.500, maka margin menjadi 9.500 x 1.800 = 17,10 juta, lebih rendah dari 19,20. Turun bukan lagi godaan, dan permainannya berubah. Ini hubungannya dengan bab 3: semakin elastis permintaan terhadap selisih harga antarpenjual, semakin tajam dilemanya. Produk yang sulit dibedakan membuat pembeli mudah pindah. Diferensiasi (bab 5) melemahkan godaan untuk banting harga.

## 7.4 Permainan Koordinasi dan Adu Nyali

Tidak semua konflik berbentuk dilema tahanan. Dua pola lain sering muncul.

### Koordinasi

Dalam **permainan koordinasi**, pemain ingin memilih hal yang cocok satu sama lain. Contoh: Pelita Jaya dan tiga toko pelanggannya memutuskan ukuran kemasan standar.

| Pelita Jaya / Toko | Dus isi 12 | Dus isi 20 |
|---|---|---|
| Dus isi 12 | 4 , 4 | 1 , 1 |
| Dus isi 20 | 1 , 1 | 3 , 3 |

Ada dua keseimbangan, keduanya cocok. Masalahnya bukan niat jahat, melainkan ketidakpastian tentang apa yang dipilih pihak lain. Obatnya sederhana dan murah: bicara, sepakati, tulis. Banyak gesekan di usaha kecil adalah permainan koordinasi yang disangka konflik kepentingan, misalnya dua orang yang sama-sama mengira yang lain akan memesan parafin.

Kebiasaan, tradisi, dan standar adalah jawaban yang sudah disepakati untuk permainan koordinasi. Schelling menunjukkan bahwa tanpa komunikasi pun orang sering bertemu di pilihan yang menonjol, yang disebut **titik fokus** (focal point), misalnya harga bulat atau pembagian setengah-setengah.

### Adu nyali

Dalam **adu nyali** (chicken), tiap pihak ingin maju kalau lawan mundur, tetapi hasil terburuk terjadi kalau keduanya maju. Contoh: dua produsen fiktif mempertimbangkan membeli mesin cetak besar untuk pasar yang hanya cukup menampung satu (angka ilustrasi, juta rupiah per tahun).

| A / B | Ekspansi | Tahan |
|---|---|---|
| Ekspansi | -20 , -20 | 40 , 0 |
| Tahan | 0 , 40 | 10 , 10 |

Keseimbangannya dua: satu ekspansi dan satu tahan. Yang berhasil meyakinkan lawan bahwa ia pasti ekspansi akan menang. Karena itu muncul gertakan, dan karena itu pula risiko tabrakan nyata. Sebelum masuk permainan adu nyali, tanyakan: apakah usaha saya sanggup menanggung sel terburuk? Kalau tidak, jangan ikut adu nyali, seberapa pun menariknya sel terbaik.

## 7.5 Permainan Berurutan dan Penalaran Mundur

Sering kali pemain bergerak bergantian. Yang kedua melihat langkah yang pertama. Permainan seperti ini digambar sebagai **pohon permainan** (game tree) dan diselesaikan dengan **penalaran mundur** (backward induction): mulai dari keputusan paling akhir, tentukan apa yang akan dipilih di sana, lalu mundur.

### Contoh: pendatang baru

Seorang pengusaha fiktif menimbang membuka produksi lilin di kota yang sama. Ia bergerak dulu: masuk atau tidak. Kalau masuk, Pelita Jaya memilih: berbagi pasar atau perang harga. Payoff dalam juta rupiah per bulan, ditulis (Pelita Jaya, pendatang), angka ilustrasi.

```
Pendatang
  |-- Tidak masuk ----------------------> (20 , 0)
  |-- Masuk
        Pelita Jaya
          |-- Berbagi pasar ------------> (12 , 6)
          |-- Perang harga -------------> ( 5 , -4)
```

Pak Hasan bisa berkata keras, "Kalau dia berani masuk, saya banting harga." Kalau pendatang percaya, ia tidak masuk, karena -4 lebih buruk daripada 0.

Tetapi lakukan penalaran mundur. Seandainya pendatang sudah masuk, Pelita Jaya memilih antara 12 (berbagi) dan 5 (perang). Orang yang menghitung akan berbagi. Pendatang yang juga menghitung tahu hal ini, sehingga membandingkan 6 (masuk) dengan 0 (tidak masuk), lalu masuk.

Ancaman perang harga itu **tidak kredibel** (non-credible threat): kalau saatnya tiba, pengancamnya sendiri tidak ingin melaksanakannya.

### Keuntungan penggerak pertama dan kedua

Kembali ke dua toko lilin hias di 7.2. Kalau A bergerak dulu dan memilih klasik secara terbuka, B akan menjawab wangi (6 dibanding 3). A mendapat 7. Inilah **keuntungan penggerak pertama** (first-mover advantage).

Namun tidak selalu yang pertama menang. Penggerak kedua bisa belajar dari kesalahan yang pertama, melihat harga yang sudah diumumkan lalu memotong sedikit di bawahnya, atau meniru produk yang sudah terbukti laku tanpa menanggung biaya uji coba. Apakah lebih baik duluan atau belakangan bergantung pada seberapa mudah ditiru, seberapa besar pelanggan terkunci, dan seberapa mahal mencoba.

### Cara memakai pohon permainan

1. Tulis siapa bergerak kapan.
2. Tulis pilihan di tiap titik, termasuk "tidak melakukan apa-apa".
3. Perkirakan payoff di ujung cabang, dengan sudut pandang pemiliknya, bukan sudut pandangmu.
4. Mulai dari ujung, coret pilihan yang tidak akan diambil.
5. Uji kepekaan: angka mana yang kalau berubah akan membalik kesimpulan?

Langkah ketiga paling sering salah. Kita cenderung mengira lawan memikirkan hal yang sama dengan kita. Padahal pendatang baru bisa punya modal lebih kecil, biaya lebih rendah, atau tujuan lain, misalnya sekadar memberi pekerjaan kepada keluarganya.

## 7.6 Komitmen dan Kredibilitas

Kalau ancaman kosong tidak bekerja, apa yang bekerja? Mengubah payoff-mu sendiri sehingga melaksanakan ancaman atau janji itu memang menjadi pilihan terbaikmu. Inilah **komitmen** (commitment). Gagasan bahwa membatasi pilihan sendiri bisa menguntungkan banyak dikembangkan oleh Thomas Schelling dalam *The Strategy of Conflict*.

### Contoh: kapasitas sebagai komitmen

Misalkan sebelum pendatang memutuskan, Pelita Jaya lebih dulu menambah kapasitas cetak dan menandatangani kontrak pasokan jangka panjang dengan beberapa toko. Biayanya setara 3 juta per bulan kalau kapasitas tambahan menganggur. Kalau terjadi perang harga, kapasitas itu terpakai penuh untuk melayani volume besar, sehingga perang menghasilkan 10, bukan 5.

```
Pendatang (setelah Pelita Jaya berinvestasi)
  |-- Tidak masuk ----------------------> (17 , 0)
  |-- Masuk
        Pelita Jaya
          |-- Berbagi pasar ------------> ( 9 , 6)
          |-- Perang harga -------------> (10 , -4)
```

Sekarang, seandainya pendatang masuk, Pelita Jaya memilih perang (10 dibanding 9). Ancamannya kredibel. Pendatang tidak masuk. Pelita Jaya mendapat 17, lebih baik daripada 12 yang akan diperoleh tanpa investasi, meskipun investasi itu terlihat "mubazir".

Dua peringatan. Pertama, hasil ini bergantung penuh pada angka. Kalau pendatang punya biaya rendah dan tetap untung saat perang, investasi itu hanya membuang uang. Kedua, komitmen sulit dibatalkan, sehingga risikonya besar kalau perkiraanmu salah. Selain itu, tindakan yang sengaja bertujuan menyingkirkan pesaing, apalagi oleh pelaku usaha yang dominan, bisa bersinggungan dengan hukum persaingan usaha. Cek aturan terbaru.

### Bentuk komitmen yang lebih wajar

| Komitmen | Apa yang dikunci | Contoh |
|---|---|---|
| Kontrak tertulis | Janji jadi bisa ditagih | Harga tetap untuk pelanggan grosir selama satu musim |
| Garansi | Kalau bohong, penjual yang rugi | Ganti lilin yang retak saat diterima |
| Reputasi publik | Ingkar merusak kepercayaan banyak orang | Daftar harga resmi yang berlaku untuk semua reseller |
| Investasi khusus | Uang sudah tertanam di satu arah | Cetakan khusus untuk satu lini produk |
| Aturan internal | Mengurangi godaan sesaat | "Tidak ada diskon di atas 5% tanpa persetujuan berdua" |

Contoh terakhir penting untuk usaha keluarga. Aturan yang disepakati sebelum ada tekanan membuat jawaban "tidak" kepada pembeli lebih mudah dan lebih kredibel: "Maaf, itu aturan kami."

### Janji juga butuh kredibilitas

Ancaman menakut-nakuti, janji mengajak. Keduanya diuji dengan pertanyaan sama: saat waktunya tiba, apakah pembuatnya ingin menepati? Kalau Dina menjanjikan bonus kepada karyawan "nanti kalau usaha maju", karyawan yang menghitung akan bertanya: maju itu berapa, siapa yang menilai, dan apa yang terjadi kalau pemilik memutuskan belum? Janji dengan ukuran tertulis jauh lebih kredibel. Desain insentif dibahas di bab 8.

## 7.7 Perang Harga

Perang harga adalah dilema tahanan yang dimainkan terang-terangan dan berulang: tiap potongan dibalas potongan.

### Hitung dulu: berapa volume yang dibutuhkan

Sebelum menurunkan harga, hitung volume yang membuat margin total tidak berkurang.

```
Volume impas = volume sekarang x margin per unit sekarang / margin per unit baru
```

Dengan harga Rp 6.000, biaya variabel Rp 3.600, dan volume 8.000:

| Harga baru | Margin per batang | Volume impas | Kenaikan volume yang dibutuhkan |
|---|---|---|---|
| Rp 5.700 (turun 5%) | Rp 2.100 | 9.143 | 14,3% |
| Rp 5.400 (turun 10%) | Rp 1.800 | 10.667 | 33,3% |
| Rp 5.100 (turun 15%) | Rp 1.500 | 12.800 | 60,0% |

Potongan harga 10% membutuhkan kenaikan volume sepertiga hanya untuk kembali ke titik semula. Ini belum menghitung tambahan lembur, cacat, piutang, dan modal untuk bahan baku. Makin tipis margin awalmu, makin berat syaratnya.

### Kalau lawan yang memulai

Misalkan Cahaya Timur turun ke Rp 5.400. Pelita Jaya tidak harus langsung ikut. Bandingkan dua pilihan.

- Ikut turun, volume bertahan 8.000: margin 8.000 x 1.800 = Rp 14.400.000.
- Bertahan di Rp 6.000, volume turun ke angka tertentu: margin volume x 2.400.

Keduanya sama kalau volume bertahan = 14.400.000 / 2.400 = 6.000 batang. Artinya, selama kehilangan volume kurang dari 25%, bertahan lebih baik daripada ikut. Pertanyaan strategisnya menjadi pertanyaan lapangan: berapa banyak pelanggan yang benar-benar akan pindah demi Rp 600 per batang? Pelanggan mana? Untuk berapa lama?

Catatan: dalam matriks 7.3, kehilangan volume diperkirakan dari 8.000 ke 5.000, atau 37,5%, sehingga ikut turun memang lebih baik. Dengan pelanggan yang lebih setia, jawabannya terbalik. Angka itulah yang harus kamu cari tahu.

### Menu respons selain membalas penuh

| Respons | Cocok kalau | Risikonya |
|---|---|---|
| Tidak bereaksi dulu, amati | Potongan tampak sementara atau kapasitas lawan kecil | Terlambat kalau pelanggan besar sudah pindah |
| Turun hanya di segmen yang peka harga | Kamu bisa memisahkan pelanggan (bab 6) | Pelanggan lain tahu dan menuntut hal sama |
| Buat varian ekonomis | Produk bisa dibuat lebih murah dengan jelas berbeda | Menggerus penjualan produk utama |
| Tambah nilai, harga tetap | Kamu punya keunggulan layanan atau mutu | Nilai tambah tidak dihargai pembeli |
| Kunci pelanggan utama | Ada pelanggan yang menyumbang porsi besar | Harus memberi sesuatu sebagai gantinya |
| Balas penuh | Biayamu lebih rendah dan kasmu kuat | Semua pihak bisa terluka lama |

### Kapan perang harga lebih mungkin terjadi

- Produk sulit dibedakan.
- Ada kapasitas menganggur, sehingga tambahan penjualan terasa murah (bab 1 dan 4).
- Biaya tetap tinggi dibanding biaya variabel.
- Permintaan sedang turun.
- Ada pendatang baru yang ingin merebut pangsa.
- Harga lawan sulit diamati, sehingga muncul kecurigaan.
- Ada pihak yang butuh kas segera.

Tiga hal yang mengurangi risiko: diferensiasi, hubungan pelanggan yang tidak hanya soal harga, dan struktur biaya yang efisien. Yang terakhir juga berarti kalau perang tetap terjadi, kamu bertahan lebih lama.

### Dua ilustrasi dari dunia nyata

Pada 1992, industri penerbangan Amerika Serikat mengalami perang tarif yang terkenal. American Airlines menyederhanakan struktur tarifnya, pesaing membalas dengan potongan dan promosi yang lebih agresif, dan industri yang sudah lemah menanggung kerugian besar. Pelajarannya: satu langkah harga yang dimaksudkan untuk menertibkan pasar bisa dibaca lawan sebagai serangan.

Di India, masuknya Reliance Jio ke telekomunikasi seluler pada 2016 dengan penawaran sangat murah diikuti penurunan tarif tajam dan penggabungan serta keluarnya beberapa operator. Pendatang dengan modal sangat kuat dan kesediaan rugi di awal mengubah seluruh payoff pemain lama. Penalaran "mereka tidak akan sanggup lama" bisa sangat keliru.

### Batas hukum

Godaan setelah membaca dilema tahanan adalah menelepon pesaing dan bersepakat: "Kita sama-sama jangan turun." **Jangan.** Kesepakatan harga, pembagian wilayah, atau pengaturan produksi antarpesaing termasuk praktik kartel yang dilarang di banyak negara. Di Indonesia, persaingan usaha diatur antara lain lewat Undang-Undang Nomor 5 Tahun 1999 dan diawasi KPPU. Cek aturan terbaru dan minta pendapat ahli hukum kalau ragu. Etika dan hukum bisnis dibahas di C11.

Yang boleh kamu lakukan adalah mengelola sisi sendiri: menjelaskan nilai produk, menerbitkan daftar harga, konsisten, dan berbeda.

## 7.8 Permainan Berulang

Dilema tahanan sekali main berakhir buruk. Tetapi Pelita Jaya dan Cahaya Timur tidak bertemu sekali. Mereka bertemu setiap bulan, bertahun-tahun. Dalam **permainan berulang** (repeated game), tindakan hari ini memengaruhi perlakuan yang kamu terima besok.

### Bayangan masa depan

Menyimpang memberi keuntungan sekarang, tetapi memancing balasan nanti. Kerja sama bertahan kalau nilai masa depan yang dipertaruhkan lebih besar daripada godaan sekarang.

Misalkan lawan memakai aturan keras: "Sekali kamu banting harga, saya banting harga seterusnya." Ini disebut **grim trigger**. Dengan angka 7.3, menyimpang memberi tambahan 21,60 - 19,20 = 2,40 juta satu kali, lalu kehilangan 19,20 - 15,84 = 3,36 juta setiap bulan sesudahnya.

Seberapa berat masa depan dinilai dinyatakan dengan **faktor diskonto** (discount factor), angka antara 0 dan 1, sering dilambangkan d. Nilai d mendekati 1 berarti masa depan sangat penting. Kerja sama bertahan kalau:

```
d >= (T - R) / (T - P)
d >= (21,60 - 19,20) / (21,60 - 15,84) = 2,40 / 5,76 = 0,42
```

Jadi selama sebulan ke depan dinilai setidaknya sekitar 0,42 kali bulan ini, menjaga harga lebih menguntungkan. Faktor d turun kalau hubungan mungkin segera berakhir, kalau pemain sangat butuh kas, atau kalau balasan datang lambat karena harga lawan sulit diketahui. Nilai uang terhadap waktu dibahas mendalam di C03.

### Tit-for-tat

Ilmuwan politik Robert Axelrod mengadakan turnamen komputer: berbagai strategi bermain dilema tahanan berulang kali satu sama lain. Salah satu yang paling berhasil sangat sederhana, yaitu **tit-for-tat**, dikirim oleh Anatol Rapoport: mulai dengan bekerja sama, lalu tiru langkah terakhir lawan. Hasilnya dibahas dalam buku Axelrod, *The Evolution of Cooperation*.

Axelrod menyoroti beberapa sifat strategi yang berhasil:

- **Baik**: tidak pernah menyimpang lebih dulu.
- **Tegas**: membalas kalau dikhianati.
- **Pemaaf**: kembali bekerja sama begitu lawan kembali.
- **Jelas**: lawan bisa memahami polanya.

Grim trigger tidak pemaaf, sehingga satu salah paham bisa menghancurkan hubungan selamanya. Di dunia nyata, sinyal sering berisik: pesaing terlihat menurunkan harga padahal hanya menghabiskan stok cacat. Karena itu strategi yang sedikit lebih sabar, yang memeriksa dulu sebelum membalas, sering lebih baik daripada membalas otomatis.

Turnamen itu adalah model, bukan hukum alam. Strategi terbaik bergantung pada siapa lawannya dan seberapa besar gangguan informasinya.

### Akhir yang diketahui

Kalau semua pihak tahu pasti permainan berakhir pada bulan ke-12, penalaran mundur memberi hasil yang tidak enak: di bulan ke-12 tidak ada masa depan, sehingga menyimpang. Kalau bulan ke-12 sudah pasti begitu, bulan ke-11 pun tidak punya masa depan untuk dijaga, dan seterusnya mundur. Kenyataannya orang sering tetap bekerja sama sampai mendekati akhir. Pelajaran praktisnya: berhati-hatilah dengan hubungan yang tanggal akhirnya jelas, misalnya minggu-minggu terakhir sebuah kontrak, dan ciptakan kelanjutan, misalnya kesempatan kontrak berikutnya.

## 7.9 Game Theory dalam Hubungan Sehari-hari

Pesaing bukan satu-satunya "pemain".

### Supplier

Kalau Pelita Jaya membayar tepat waktu selama setahun, supplier punya alasan memberi prioritas saat parafin langka. Kalau setiap tagihan ditawar ulang setelah barang diterima, supplier akan membalas dengan harga lebih tinggi atau minta bayar di muka. Hubungan berulang adalah aset walaupun tidak muncul di neraca. Teknik tawar-menawarnya dibahas di C12.

### Pelanggan grosir

Toko yang tahu kamu pasti memberi diskon kalau ia mengancam pindah akan terus mengancam. Toko yang tahu kebijakanmu konsisten akan berhenti mencoba. Setiap pengecualian diskon adalah langkah dalam permainan berulang yang dilihat oleh pelanggan berikutnya.

### Tim

Tugas tim adalah permainan dengan godaan menumpang (*free riding*). Kerja sama lebih mudah dalam tim kecil, kontribusi terlihat, dan anggota akan bersama lama. Dinamika tim dibahas di C08.

### Software, media, dan AI

Studio Kanvas (fiktif) sering diundang mengajukan penawaran bersama dua studio lain. Kalau semua berlomba paling murah dengan lingkup kabur, pemenangnya adalah yang paling salah menghitung. Ini dikenal sebagai **kutukan pemenang** (winner's curse) dalam situasi lelang. Obatnya: lingkup tertulis, batas revisi, dan kesediaan untuk tidak menang.

Di pasar layanan AI, penyedia model besar sering mengubah harga dan fitur sebagai respons satu sama lain. Keadaannya cepat berubah, jadi cek yang terbaru. Untuk studio kecil yang menjadi pemakai, pelajarannya: jangan menyusun model bisnis yang hanya hidup kalau harga hari ini tidak pernah berubah.

## 7.10 Batas dan Cara Memakai Game Theory

Model dua kali dua terlalu sederhana untuk dipercaya mentah-mentah, tetapi sangat baik untuk memaksa pertanyaan yang tepat. Gunakan daftar ini sebelum langkah strategis.

1. Siapa pemain yang benar-benar penting? Adakah yang terlewat, misalnya produk pengganti seperti lampu darurat untuk lilin penerangan?
2. Apa pilihan mereka yang realistis?
3. Apa yang mereka kejar? Laba, kas, pangsa, gengsi, atau bertahan?
4. Apa yang mereka tahu dan bisa amati?
5. Ini sekali main atau berulang?
6. Ancaman dan janji mana yang kredibel?
7. Apa hasil terburuk, dan sanggupkah saya menanggungnya?
8. Bisakah saya mengubah permainannya, misalnya lewat diferensiasi, kontrak, atau memilih segmen lain?

Pertanyaan kedelapan sering paling bernilai. Daripada memenangkan perang harga, lebih baik berada di tempat di mana perang itu kurang relevan. Strategi persaingan yang lebih luas dibahas di C10.

## 7.11 Studi Kasus: Harga Cahaya Timur Menjelang Musim Ramai

Semua angka di bagian ini angka ilustrasi.

Dua bulan sebelum musim ramai, seorang pemilik toko grosir memberi tahu Dina bahwa Cahaya Timur menawarkan lilin polos seharga Rp 5.400. Pak Hasan marah: "Turunkan ke Rp 5.200. Biar tahu rasa." Dina meminta waktu tiga hari.

Data yang ia kumpulkan:

- Penjualan Pelita Jaya 8.000 batang per bulan: 3.000 ke dua toko grosir besar yang sangat peka harga, 3.500 ke toko kecil yang membeli karena antar cepat dan tempo, 1.500 ke pembeli eceran dan acara.
- Biaya variabel Rp 3.600 per batang.
- Cahaya Timur diperkirakan hanya punya kapasitas tambahan sekitar 2.000 batang per bulan. Ini perkiraan dari obrolan, keyakinan rendah.
- Kalau Pelita Jaya tidak berbuat apa-apa, Dina memperkirakan dua toko grosir memindahkan separuh pembeliannya, 1.500 batang.

### Analisis

**Usul Pak Hasan.** Pada Rp 5.200, margin per batang Rp 1.600. Kalau volume tetap 8.000, margin Rp 12.800.000, turun dari Rp 19.200.000. Untuk impas dibutuhkan 12.000 batang, yaitu 50% lebih banyak. Kemungkinan lawan membalas juga besar.

**Ikut Rp 5.400 untuk semua.** Margin 8.000 x 1.800 = Rp 14.400.000. Kehilangan Rp 4.800.000 per bulan, termasuk potongan kepada pelanggan yang tidak meminta apa-apa.

**Diam saja.** Volume 6.500 x 2.400 = Rp 15.600.000.

**Respons terarah.** Harga tetap untuk toko kecil dan eceran. Untuk dua toko grosir, tawarkan Rp 5.600 dengan syarat pembelian minimum bulanan selama satu musim. Kalau keduanya menerima, margin = 3.000 x 2.000 + 5.000 x 2.400 = 6.000.000 + 12.000.000 = Rp 18.000.000.

| Pilihan | Margin per bulan (Rp) | Catatan |
|---|---|---|
| Turun ke Rp 5.200 | 12.800.000 | Berisiko memicu perang |
| Ikut Rp 5.400 | 14.400.000 | Potongan menyebar ke semua |
| Diam | 15.600.000 | Grosir pindah sebagian |
| Terarah Rp 5.600 | 18.000.000 | Bergantung pada penerimaan grosir |

Berapa peluang tawaran terarah diterima agar layak dicoba? Kalau ditolak, anggap hasilnya sama dengan diam, Rp 15.600.000. Karena tawaran terarah tidak lebih buruk dari diam pada skenario itu, ia layak dicoba selama tidak membuat toko kecil ikut menuntut. Itu risiko yang perlu dikelola: syarat volume harus jelas dan berlaku untuk siapa pun yang memenuhinya. Perbedaan harga antarpembeli juga punya sisi hukum dan hubungan, jadi buat dasarnya objektif, yaitu volume dan komitmen.

Ada satu hal lagi. Kapasitas tambahan lawan yang terbatas berarti ia tidak bisa mengambil banyak. Kalau perkiraan itu benar, ancaman kehilangan pelanggan lebih kecil daripada yang terasa. Tetapi keyakinannya rendah, sehingga perlu diverifikasi.

Dina juga menulis **aturan tindak lanjut**: tinjau setiap dua minggu, catat pesanan per toko, dan tetapkan batas bawah Rp 5.400 yang tidak akan dilewati tanpa hitungan ulang. Pak Hasan setuju, dengan satu tambahan dari pengalamannya: toko grosir yang satu pernah pindah dan kembali karena sumbu lilin pemasok lain sering padam. Informasi seperti ini tidak ada di spreadsheet, dan mengubah perkiraan payoff.

### Sebulan kemudian

Dua minggu pertama, satu toko grosir menerima tawaran Rp 5.600 dan satu lagi memindahkan 500 batang. Volume toko kecil tetap. Dina tidak mengubah harga lagi, karena angka itu masih di atas skenario diam, dan ia mencatat bahwa perkiraannya tentang toko kedua meleset. Keputusan strategis jarang selesai sekali jalan. Yang membedakan pemain baik adalah mencatat dugaan, membandingkannya dengan kejadian, lalu memperbarui payoff. Kalau tidak pernah ditulis, semua hasil akan terasa "sudah saya duga".

### Sebulan kemudian

Dua minggu pertama, satu toko grosir menerima tawaran Rp 5.600 dan satu lagi memindahkan 500 batang. Volume toko kecil tetap. Dina tidak mengubah harga lagi, karena angka itu masih di atas skenario diam, dan ia mencatat bahwa perkiraannya tentang toko kedua meleset. Keputusan strategis jarang selesai sekali jalan. Yang membedakan pemain baik adalah mencatat dugaan, membandingkannya dengan kejadian, lalu memperbarui payoff. Kalau tidak pernah ditulis, semua hasil akan terasa "sudah saya duga".

## Kesalahan Umum

- Menyusun payoff hanya dari sudut pandang sendiri, seolah lawan punya biaya dan tujuan yang sama.
- Menganggap keseimbangan Nash sebagai hasil terbaik. Ia hanya stabil.
- Mengancam tanpa kemampuan atau niat melaksanakan, lalu kehilangan kredibilitas.
- Memotong harga tanpa menghitung volume impas.
- Membalas semua potongan lawan di semua segmen.
- Menganggap lawan akan diam.
- Mengira semua persaingan adalah dilema tahanan, padahal sebagian hanya masalah koordinasi.
- Mencoba "berdamai" dengan menyepakati harga bersama pesaing. Ini melanggar hukum persaingan.
- Lupa bahwa hubungan akan berulang, sehingga mengorbankan kepercayaan demi keuntungan sekali.

## Rangkuman

- Keputusan strategis adalah keputusan yang hasilnya bergantung pada pilihan pihak lain. Tulis pemain, strategi, payoff, dan urutan geraknya.
- Strategi dominan lebih baik apa pun yang dilakukan lawan. Kalau tidak ada, cari respons terbaik dan keseimbangan Nash.
- Dilema tahanan: masing-masing terdorong menyimpang, padahal keduanya lebih baik kalau bekerja sama.
- Koordinasi diselesaikan dengan komunikasi dan standar. Adu nyali berbahaya kalau sel terburuk tidak tertanggung.
- Permainan berurutan diselesaikan dengan penalaran mundur. Ancaman yang tidak ingin dilaksanakan tidak kredibel.
- Komitmen mengubah payoff sendiri sehingga ancaman atau janji menjadi kredibel.
- Volume impas menunjukkan betapa mahalnya potongan harga. Respons terarah sering lebih baik daripada membalas penuh.
- Permainan berulang membuka jalan kerja sama kalau masa depan cukup berharga, tetapi kartel tetap dilarang.

## Glosarium

| Istilah | Arti |
|---|---|
| Game theory | Kajian keputusan yang hasilnya saling bergantung |
| Payoff | Hasil bagi pemain pada satu kombinasi pilihan |
| Strategi dominan | Pilihan terbaik apa pun pilihan lawan |
| Respons terbaik | Pilihan terbaik terhadap satu pilihan lawan tertentu |
| Keseimbangan Nash | Keadaan ketika tidak ada yang untung dengan berubah sendirian |
| Strategi campuran | Memilih secara acak dengan proporsi tertentu |
| Dilema tahanan | Permainan di mana menyimpang dominan tetapi merugikan bersama |
| Titik fokus | Pilihan yang menonjol sehingga memudahkan koordinasi |
| Penalaran mundur | Menyelesaikan permainan berurutan dari ujung |
| Komitmen | Tindakan yang mengikat diri sehingga mengubah insentif |
| Kredibel | Akan benar-benar ingin dilaksanakan saat waktunya tiba |
| Faktor diskonto | Bobot masa depan relatif terhadap sekarang |
| Tit-for-tat | Mulai bekerja sama, lalu meniru langkah terakhir lawan |
| Kutukan pemenang | Pemenang lelang cenderung yang paling terlalu optimis |

## Soal Latihan

### Bagian A: Konsep

**A1.** Apa bedanya keputusan strategis dengan keputusan melawan alam? Beri satu contoh masing-masing dari usaha produksi.

**A2.** Jelaskan mengapa hasil dilema tahanan stabil tetapi tidak memuaskan kedua pemain.

**A3.** Kapan sebuah ancaman disebut tidak kredibel? Bagaimana komitmen mengubahnya?

**A4.** Sebutkan tiga hal yang membuat kerja sama dalam permainan berulang lebih rapuh.

**A5.** Mengapa diferensiasi produk mengurangi risiko perang harga?

### Bagian B: Hitungan dan penerapan

**B1.** Dua pemasok kemasan fiktif, X dan Y, memilih beriklan atau tidak (juta rupiah, urutan X lalu Y). Beriklan berdua: 6 , 5. X beriklan, Y tidak: 12 , 3. Y beriklan, X tidak: 4 , 9. Tidak ada yang beriklan: 9 , 7. (a) Susun matriksnya. (b) Adakah strategi dominan? (c) Apa keseimbangannya? (d) Apakah ini dilema tahanan?

**B2.** Harga Rp 8.000, biaya variabel Rp 5.000, volume 5.000 unit per bulan (angka ilustrasi). (a) Hitung volume impas untuk harga Rp 7.200. (b) Kalau pesaing turun ke Rp 7.200 dan kamu bertahan, berapa persen volume boleh hilang sebelum ikut turun menjadi lebih baik, dengan anggapan ikut turun mempertahankan 5.000 unit?

**B3.** Pohon permainan: sebuah studio fiktif memutuskan masuk ke pasar kursus daring atau tidak. Kalau tidak: pemain lama 30, studio 0. Kalau masuk, pemain lama memilih membiarkan (18, 8) atau memotong harga (14, -5). (a) Selesaikan dengan penalaran mundur. (b) Berapa minimal payoff "memotong harga" bagi pemain lama agar ancamannya kredibel? (c) Kalau pemain lama bisa mengeluarkan biaya komitmen yang mengurangi payoff "tidak masuk" menjadi 30 - K, payoff "membiarkan" menjadi 18 - K, dan payoff "memotong" menjadi 19, berapa rentang K yang membuat komitmen itu layak?

**B4.** Payoff dilema tahanan: T = 30, R = 24, P = 14, S = 8 (juta per bulan). (a) Hitung faktor diskonto minimum agar kerja sama bertahan menghadapi grim trigger. (b) Apa artinya kalau pemain sedang sangat butuh kas dan d miliknya hanya 0,3?

**B5.** Dua produsen fiktif menimbang membuka kios di satu pasar yang hanya cukup untuk satu (juta rupiah per bulan). Buka berdua: -3 , -3. Satu buka: 5 untuk yang buka, 0 untuk yang tidak. Tidak ada: 0 , 0. (a) Cari keseimbangannya. (b) Jenis permainan apa ini? (c) Apa yang bisa dilakukan salah satu pihak agar hasil yang menguntungkannya terjadi?

### Bagian C: Kasus

**C1. "Diskon yang menular."** Sebuah produsen lilin fiktif punya kebiasaan memberi diskon berbeda ke tiap toko, tergantung siapa yang paling keras menawar. Sekarang toko-toko saling bertukar cerita dan semuanya minta diskon tertinggi. Analisis dengan konsep permainan berulang dan komitmen, lalu rancang kebijakan baru beserta cara peralihannya.

**C2. "Tender tiga studio."** Studio Kanvas fiktif diundang tender bersama dua studio lain untuk aplikasi pemesanan. Anggaran klien tidak diumumkan. Salah satu pemilik studio lain mengajak "saling atur" agar harga tidak jatuh. Apa jawabanmu, apa alasannya, dan strategi sah apa yang bisa dipakai?

## Tugas Lapangan: Peta Permainan Pesaing

Alokasikan satu sampai dua minggu. Jangan mengubah harga apa pun selama tugas ini.

> Kumpulkan informasi hanya dari sumber yang wajar: daftar harga terbuka, pengamatan di toko, obrolan biasa dengan pelanggan. Jangan menyamar, jangan meminta rahasia dagang, dan jangan membicarakan harga masa depan dengan pesaing.

### Langkah 1: Daftar pemain

Tulis tiga pemain terpenting untuk satu produk utama, termasuk satu produk pengganti. Untuk tiap pemain, tulis apa yang kamu tahu, apa yang kamu duga, dan tingkat keyakinannya.

### Langkah 2: Tanyakan pengalaman

Wawancarai ayahmu atau orang yang paling lama di usaha: pernahkah ada perang harga, siapa yang memulai, bagaimana berakhirnya, dan pelanggan mana yang pindah lalu kembali.

### Langkah 3: Satu matriks

Susun satu matriks dua kali dua untuk satu keputusan nyata. Tulis asumsi volume di bawahnya. Tandai angka yang paling meragukan.

### Langkah 4: Volume impas

Hitung volume impas untuk potongan 5% dan 10% dengan perkiraan biaya variabelmu. Kalau biaya variabel belum diketahui, tulis itu sebagai temuan.

### Langkah 5: Aturan respons

Tulis satu halaman: kalau pesaing menurunkan harga, siapa memutuskan, data apa yang dicek dulu, dan batas bawah harga. Kirim ke Claude sebagai dosen untuk ditinjau.

## Bacaan Lanjutan

- Avinash K. Dixit dan Barry J. Nalebuff, *The Art of Strategy*. Pengantar yang enak dibaca.
- Robert Axelrod, *The Evolution of Cooperation*. Tentang permainan berulang.
- Thomas C. Schelling, *The Strategy of Conflict*. Tentang komitmen dan titik fokus.
- Robert S. Pindyck dan Daniel L. Rubinfeld, *Microeconomics*. Bab tentang oligopoli dan game theory.

Di bab berikutnya kamu akan melihat apa yang terjadi ketika para pemain tidak mengetahui hal yang sama: informasi tidak merata, perilaku yang tidak terlihat, dan cara merancang insentif.
