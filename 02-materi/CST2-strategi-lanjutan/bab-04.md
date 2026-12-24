# Bab 4. Game Theory Lanjutan: Membaca dan Membentuk Reaksi Pesaing

> CST2 Analisis Strategi Lanjutan, bab 4. C04 bab 7 sudah mengajarkan matriks payoff, keseimbangan Nash, dilema tahanan, permainan berurutan, komitmen, perang harga, dan permainan berulang. C10 bab 6 memberi cara membaca pesaing. Bab ini tidak mengulang dasarnya. Di sini kamu belajar memetakan seluruh permainan, mengukur daya tawar, mengambil keputusan saat tidak tahu lawanmu seperti apa, memperbarui keyakinan, membaca sinyal, menawar tender, dan berlatih lewat simulasi. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Memetakan sebuah permainan bisnis lewat pemain, nilai tambah, aturan, taktik, dan lingkup.
2. Menghitung nilai tambahmu dan memakainya untuk memperkirakan batas harga dalam tawar-menawar.
3. Memilih tindakan saat tipe pesaing belum pasti, dan menghitung ambang peluangnya.
4. Memperbarui dugaan tentang pesaing dari sinyal yang diamati.
5. Membedakan sinyal yang dapat dipercaya dari sekadar klaim.
6. Menawar pada tender tanpa terkena kutukan pemenang.
7. Menyelenggarakan simulasi reaksi pesaing yang singkat dan jujur.
8. Menjaga semua itu dalam batas hukum persaingan dan etika.

## Cara Belajar Bab Ini

Siapkan sembilan jam: empat jam membaca dan menghitung, dua jam soal latihan, tiga jam untuk simulasi di tugas lapangan. Kalau lupa cara membaca matriks dan pohon, baca ulang rangkuman C04 bab 7 dulu, sepuluh menit cukup.

Pegang satu sikap selama membaca. Game theory tidak memberi tahu apa yang akan dilakukan pesaingmu. Ia memaksa kamu menulis apa yang kamu anggap ia inginkan, apa yang ia ketahui, dan apa yang akan ia lakukan bila kamu bergerak. Setelah tertulis, dugaan itu bisa diperiksa dan diperbaiki.

## 4.1 Dari Matriks ke Peta Permainan

Matriks dua kali dua menjawab pertanyaan sempit: dua pemain, pilihan sudah ditentukan. Di lapangan, pertanyaan yang lebih berharga sering datang lebih dulu: permainan apa sebenarnya yang sedang dimainkan, dan bisakah permainannya diubah?

Adam Brandenburger dan Barry Nalebuff dalam *Co-opetition* mengusulkan lima unsur yang biasa disingkat PARTS:

| Unsur | Pertanyaan | Contoh pertanyaan untuk Pelita Jaya |
|---|---|---|
| Players (pemain) | Siapa ikut, dan siapa bisa ditambah atau dikeluarkan? | Bisakah mendapat pemasok parafin kedua? |
| Added values (nilai tambah) | Berapa nilai yang hilang bila seorang pemain tidak ada? | Apa yang hilang bagi toko bila Pelita Jaya tidak ada? |
| Rules (aturan) | Kontrak, kebiasaan, dan hukum apa yang mengikat? | Adakah syarat kirim atau pengembalian yang bisa ditulis? |
| Tactics (taktik) | Bagaimana persepsi pemain lain dibentuk? | Apa yang toko ketahui tentang mutu kami? |
| Scope (lingkup) | Permainan lain apa yang terhubung? | Apakah harga di satu toko memengaruhi toko lain? |

### Mengisi peta

Untuk satu keputusan, tulis lima baris itu di satu halaman. Contoh untuk rencana Pelita Jaya masuk ke pesanan suvenir pernikahan:

- Pemain: penata acara, pembuat suvenir lain, penjual lilin grosir, calon pengantin, penjual kemasan.
- Nilai tambah: warna yang bisa dicocokkan dan kemampuan mengirim tepat tanggal.
- Aturan: uang muka, batas perubahan desain, tanggal pengiriman.
- Taktik: sampel fisik dan foto hasil pesanan nyata, dengan izin.
- Lingkup: pelanggan acara mungkin membeli lilin hias rumah, dan penata acara membawa pesanan berulang.

Baris "pemain" langsung memunculkan pertanyaan yang tidak ada di matriks: penata acara bisa menjadi sekutu, penghalang, atau pesaing.

### Kesalahan yang umum di peta

Peta yang buruk hanya berisi pesaing. Tambahkan pemasok, pelanggan, pengganti, pelengkap, dan orang di dalam usaha yang keputusannya memengaruhi hasil. Dalam usaha keluarga, Pak Joko yang belum mau menulis takarannya juga pemain, karena pilihan dan motivasinya memengaruhi kapasitas usaha. Perlakukan ia sebagai orang yang punya alasan, bukan sebagai rintangan.

## 4.2 Nilai Tambah dan Daya Tawar

**Nilai tambah** (added value) seorang pemain adalah total nilai yang tercipta bila ia ikut, dikurangi total nilai yang tercipta bila ia tidak ikut. Dalam tawar-menawar bebas, pemain umumnya tidak bisa mendapat lebih dari nilai tambahnya. Kalau ia meminta lebih, pihak lain lebih baik berjalan tanpanya.

### Hitungan dasar

Sebuah toko mendapat nilai Rp50 juta per musim dari pasokan lilin Pelita Jaya (nilai dari keuntungan menjual dan kemudahan). Biaya Pelita Jaya melayani toko itu Rp30 juta. Pemasok alternatif memberi nilai Rp46 juta dengan biaya Rp33 juta.

```
Total nilai dengan Pelita Jaya       = 50 - 30 = 20
Total nilai dengan alternatif saja   = 46 - 33 = 13
Nilai tambah Pelita Jaya             = 20 - 13 = 7
```

Kalau pemasok alternatif bisa menjual seharga biayanya (Rp33 juta), toko mendapat surplus 13. Pelita Jaya harus memberi toko setidaknya surplus yang sama: 50 dikurangi harga minimal 13, sehingga harga maksimal Rp37 juta. Harga Pelita Jaya yang wajar berada antara biaya 30 dan batas 37.

### Apa yang bisa diubah

Ada dua cara menaikkan batas atas itu:

1. **Menaikkan nilai bagi pelanggan.** Kirim sesuai jadwal musim ramai, bantu penataan rak, sediakan warna yang tidak dimiliki pesaing. Kalau nilai naik menjadi 54 dengan biaya 31, nilai tambah menjadi 54 - 31 - 13 = 10.
2. **Menurunkan biaya sendiri** tanpa menurunkan nilai, misalnya mengurangi cacat. Biaya turun dari 30 ke 28 menambah nilai tambah 2.

Perhatikan yang tidak ada di daftar: meyakinkan toko bahwa alternatifnya buruk lewat cerita yang tidak benar. Itu merusak reputasi dan bisa melanggar hukum.

### Ketika banyak yang serupa

Bila ada tiga pemasok yang persis sama nilainya, nilai tambah masing-masing mendekati nol, karena pasar tetap berjalan tanpa salah satunya. Harga tertekan ke biaya. Inilah arti praktis komoditas. Jalan keluarnya bukan bernegosiasi lebih keras, melainkan menjadi tidak sama.

### Uji di kepalamu

Tanyakan untuk tiap pelanggan utama: kalau kami berhenti besok, apa yang benar-benar hilang bagi mereka, dan dalam berapa minggu tergantikan? Jawaban jujur "tidak banyak, dua minggu" lebih berguna daripada keyakinan bahwa mereka setia.

Pemasok pun sama. Kalau Pelita Jaya hanya punya satu pemasok sumbu, nilai tambah pemasok itu sangat besar. Mencari pemasok kedua, walau pembeliannya kecil, mengurangi nilai tambah pemasok pertama secara sah. Biayanya perlu ditimbang terhadap potongan jumlah yang mungkin hilang.

## 4.3 Mengubah Permainan

Setelah peta dibuat, cari gerakan yang mengubah struktur, bukan hanya memilih kotak di matriks.

| Gerakan | Contoh fiktif | Yang perlu diperiksa |
|---|---|---|
| Menambah pemain | Mengundang pemasok kemasan kedua | Biaya kelola dan mutu |
| Menggandeng pelengkap | Studio bekerja sama dengan konsultan pajak UMKM | Pembagian tanggung jawab dan data |
| Mengubah aturan sendiri | Uang muka 50% untuk pesanan khusus | Apakah pelanggan menerima |
| Mengubah lingkup | Menawarkan pemeliharaan tahunan bersama pembuatan sistem | Kapasitas dukungan |
| Mengubah informasi | Menerbitkan contoh mutu dan waktu kirim yang nyata | Janji yang sanggup ditepati |

### Contoh: dari proyek sekali menjadi hubungan

Studio Kanvas (fiktif) bersaing dalam tender proyek sekali jadi. Tiap tender adalah permainan sekali main, dan harga menjadi penentu. Bayu mengusulkan paket: pembuatan sistem dengan pemeliharaan satu tahun dan tinjauan bulanan. Permainan berubah dari sekali menjadi berulang, dan klien tidak hanya membandingkan harga awal. Studio pun punya alasan menulis kode yang mudah dipelihara.

Syaratnya, klien tetap bebas pergi setelah masa kontrak dan data serta kode diserahkan sesuai perjanjian. Hubungan berulang yang bertahan karena pelanggan dijebak adalah hal yang berbeda dan merusak.

## 4.4 Saat Kamu Tidak Tahu Lawanmu

Matriks C04 mengandaikan payoff diketahui. Kenyataannya kamu sering tidak tahu biaya, kas, atau watak pesaing. Game theory menyebut ini **informasi tidak lengkap** (incomplete information). Pendekatan praktisnya: tulis beberapa **tipe** yang masuk akal, beri peluang, lalu pilih tindakan terbaik rata-rata sambil melihat kasus terburuk.

### Dua tipe pesaing

Cahaya Abadi (fiktif) mulai menjual murah. Dina menimbang dua tipe:

- **Tipis kas:** harga rendah hanya sementara.
- **Kuat:** biaya rendah dan sanggup lama.

Pilihan Pelita Jaya: bertahan atau menyamakan harga. Payoff Pelita Jaya per bulan (Rp juta, ilustrasi):

| Pilihan Pelita Jaya | Bila tipis kas | Bila kuat |
|---|---|---|
| Bertahan | 18 | 10 |
| Menyamakan | 13 | 12 |

Dengan p sebagai peluang tipe tipis kas:

```
Nilai bertahan   = 18p + 10(1 - p) = 10 + 8p
Nilai menyamakan = 13p + 12(1 - p) = 12 + p

Sama ketika 10 + 8p = 12 + p
                  7p = 2
                   p = 28,6%
```

Kalau Dina menilai peluang tipis kas di atas 28,6%, bertahan memberi nilai rata-rata lebih tinggi. Di bawah itu, menyamakan lebih baik. Ia tidak perlu tahu p dengan tepat. Cukup menjawab: "apakah peluangnya lebih dari sekitar seperempat?"

### Melihat sisi buruk

Nilai rata-rata bukan satu-satunya pertimbangan. Bertahan punya hasil terburuk 10, menyamakan punya hasil terburuk 12. Kalau kas Pelita Jaya sangat terbatas dan 10 juta per bulan tidak cukup menutup gaji, pilihan bertahan berbahaya walaupun nilai rata-ratanya lebih tinggi. Tulis batas bertahan hidup lebih dulu, baru hitung rata-rata.

### Pilihan ketiga

Jangan terjebak dua pilihan. Bertahan untuk pelanggan yang membeli karena warna khusus dan jadwal, sambil memberi tawaran terbatas kepada dua toko grosir yang peka harga, sering memberi hasil yang lebih baik pada kedua tipe. Uji gagasan ketiga dengan menghitung payoff-nya pada tiap tipe, sama seperti di atas.

## 4.5 Memperbarui Dugaan

Peluang tipe bukan angka yang dibuat sekali. Setiap pengamatan baru seharusnya menggesernya.

### Pakai frekuensi, bukan rumus

Dina awalnya menilai peluang Cahaya Abadi tipis kas 40%. Lalu ia mendengar mereka mulai meminta uang muka penuh dari toko. Menurut perkiraan Dina, perilaku itu terjadi pada 70% usaha yang tipis kas, tetapi hanya 20% usaha yang kuat.

Bayangkan 100 usaha serupa:

| Tipe | Jumlah | Meminta uang muka penuh |
|---|---|---|
| Tipis kas | 40 | 40 x 70% = 28 |
| Kuat | 60 | 60 x 20% = 12 |
| Total | 100 | 40 |

Di antara 40 usaha yang meminta uang muka penuh, 28 tipis kas. Jadi peluang baru 28/40 = 70%. Ini aturan Bayes dalam bentuk hitungan orang, yang sudah kamu kenal di C05.

Peluang 70% jauh di atas ambang 28,6%, sehingga bertahan makin didukung.

### Hati-hati

- Perkiraan 70% dan 20% juga dugaan. Catat sumbernya.
- Satu sinyal bisa punya banyak sebab. Uang muka penuh mungkin hanya kebijakan baru.
- Sinyal yang saling terkait tidak boleh dihitung dua kali. Dua toko yang bercerita hal sama dari satu sumber adalah satu pengamatan.
- Cari juga bukti yang melawan. Kalau kamu hanya mencari tanda bahwa lawan lemah, kamu akan menemukannya.

### Buku catatan dugaan

| Tanggal | Pengamatan | Sumber | Arah pengaruh | Peluang sesudahnya |
|---|---|---|---|---|
| 3 Maret | Harga 13% lebih murah | Toko A | Belum jelas | 40% |
| 17 Maret | Meminta uang muka penuh | Toko B | Tipis kas | 70% |
| 2 April | Membuka gudang baru | Terlihat sendiri | Kuat | Turunkan, hitung ulang |

Baris ketiga penting: bukti baru bisa membalikkan arah. Buku ini juga mengajar seberapa sering dugaanmu benar.

## 4.6 Membaca Tujuan Lawan, Bukan Tujuanmu

Kesalahan paling mahal dalam menyusun payoff adalah mengisi angka lawan dengan tujuanmu sendiri. Kamu mengejar laba per bulan, lalu menganggap ia juga begitu. Padahal ia bisa mengejar volume agar mesinnya tidak menganggur, kas cepat untuk membayar utang, gengsi di lingkungan pedagang, atau pelajaran sebelum memperluas usaha.

Tujuan yang berbeda menghasilkan reaksi yang berbeda pada langkah yang sama.

| Yang dikejar lawan | Bila kamu bertahan di harga | Bila kamu ikut menurunkan |
|---|---|---|
| Laba | Berhenti bila rugi | Cenderung berhenti cepat |
| Volume | Terus menekan selama kapasitas ada | Bisa turun lagi |
| Kas cepat | Mendorong pembayaran di muka | Sulit bertahan |
| Gengsi | Sukar ditebak, angka rugi tidak segera menghentikan | Bisa memburuk menjadi perang terbuka |

Tabel ini dugaan awal, bukan hukum. Pakai untuk memilih pertanyaan yang akan dicari jawabannya.

### Contoh: angka yang sama, lawan yang berbeda

Cahaya Abadi (fiktif) menjual 1.000 lusin dengan margin Rp2.000 per lusin dan biaya tetap Rp5 juta per bulan.

```
Hasil bulanan = 1.000 x 2.000 - 5.000.000 = -3.000.000
```

Menurut kacamata laba, mereka akan segera berhenti karena rugi Rp3 juta. Tetapi bila biaya tetap itu sudah terlanjur dibayar sewanya untuk setahun, setiap lusin masih menyumbang Rp2.000 yang lebih baik daripada mesin diam. Mereka bisa bertahan sampai kontrak sewa habis. Ini logika biaya hangus dan margin kontribusi dari C02, sekarang dipakai untuk menebak orang lain. Yang perlu diperhatikan bukan hanya apakah mereka rugi, melainkan kapan kewajiban tetapnya bisa mereka lepaskan dan berapa kas yang tersisa. Keduanya sering hanya bisa diduga, jadi tulis sebagai dugaan.

### Latihan tukar kursi

Sebelum menetapkan langkah, tulis satu paragraf sebagai pesaing, memakai kata "saya": apa yang saya kejar, apa yang saya takutkan, apa yang saya kira tentang Pelita Jaya, dan apa yang akan saya lakukan bila mereka diam. Minta orang lain menulis paragrafnya sendiri tanpa melihat punyamu. Perbedaan di antara keduanya menunjukkan asumsi yang belum punya bukti. Pak Joko, yang menakar dan mencampur bahan setiap hari, mungkin lebih dulu melihat perubahan mutu atau pasokan yang tidak terpikir oleh Dina. Tanyakan yang ia lihat sendiri, dan jangan meminta informasi yang diberikan pemasok secara rahasia tentang pelanggan lain.

## 4.7 Sinyal dan Penyaringan

**Sinyal** (signaling) adalah tindakan pihak yang tahu lebih banyak untuk menunjukkan tipenya. **Penyaringan** (screening) adalah tindakan pihak yang kurang tahu untuk membuat pihak lain menunjukkan tipenya sendiri. Gagasan pensinyalan banyak dikaitkan dengan Michael Spence, penyaringan dengan Joseph Stiglitz.

### Syarat sinyal yang dapat dipercaya

Klaim "lilin kami bermutu" murah diucapkan oleh siapa saja. Sinyal yang berarti harus lebih mahal bagi yang berbohong daripada yang jujur.

Contoh: jaminan ganti untuk lilin retak. Biaya ganti Rp50.000 per kasus, dihitung per 100 pesanan.

| Tipe pemasok | Tingkat klaim | Biaya jaminan per 100 pesanan |
|---|---|---|
| Mutu tinggi | 2% | 2 x 50.000 = Rp100.000 |
| Mutu rendah | 15% | 15 x 50.000 = Rp750.000 |

Andaikan jaminan membuat pembeli mau membayar tambahan total Rp400.000 per 100 pesanan.

```
Mutu tinggi: 400.000 - 100.000 = +300.000  -> mau memberi jaminan
Mutu rendah: 400.000 - 750.000 = -350.000  -> tidak mau
```

Jaminan memisahkan kedua tipe. Kalau tambahan yang dibayar pembeli Rp900.000, pemasok mutu rendah pun mau menjamin, dan sinyalnya tidak lagi memisahkan. Sinyal hanya bekerja bila selisih biaya cukup besar dibanding manfaatnya.

Jaminan harus benar-benar ditepati. Jaminan dengan syarat yang dibuat mustahil diklaim adalah penipuan, bukan sinyal.

### Penyaringan lewat pilihan

Studio Kanvas tidak tahu apakah calon klien serius. Ia menawarkan dua paket: konsultasi awal berbayar yang biayanya dipotong dari proyek, atau proposal singkat gratis tanpa analisis. Klien yang serius cenderung memilih yang pertama karena biayanya kembali. Klien yang hanya mencari harga pembanding memilih yang kedua atau pergi. Waktu tim terjaga, dan tidak ada orang yang dibohongi.

Penyaringan yang baik terbuka: syaratnya diketahui dan berlaku untuk semua. Jangan memakai penyaringan untuk membedakan orang berdasarkan hal yang tidak boleh, seperti suku atau agama. Cek aturan terbaru.

## 4.8 Pohon dengan Ketidakpastian

Permainan berurutan C04 punya hasil pasti di tiap ujung. Sering kali ada **simpul peluang** (chance node): hasil yang tidak dikendalikan siapa pun, atau tipe lawan yang belum diketahui.

Studio Kanvas (fiktif) menimbang meluncurkan paket langganan murah. Setelah itu studio pesaing memilih meniru atau mengabaikan, dengan peluang yang bergantung pada tipe mereka. Keuntungan tahunan studio (Rp juta):

```
Luncurkan
  |-- Pesaing meniru (peluang 0,4)
  |       |-- Bertahan   -> 20
  |       |-- Berhenti   -> -15
  |-- Pesaing abaikan (peluang 0,6)
          |-- Kembangkan -> 90
          |-- Tetap      -> 50
Tidak luncurkan          -> 30
```

Selesaikan dari belakang. Bila pesaing meniru, studio memilih bertahan (20 lebih baik daripada -15). Bila pesaing abaikan, studio memilih kembangkan (90). Lalu rata-ratakan:

```
Nilai meluncurkan = 0,4 x 20 + 0,6 x 90 = 8 + 54 = 62
```

62 lebih besar daripada 30, sehingga meluncurkan lebih baik menurut angka ini. Berapa peluang peniruan agar keduanya seimbang?

```
20q + 90(1 - q) = 30
90 - 70q = 30
q = 85,7%
```

Peluang peniruan harus di atas 85% agar tidak meluncurkan lebih baik. Keputusan ini tidak peka terhadap q. Yang lebih layak diperiksa adalah angka 90 dan 20 itu sendiri, serta apakah studio sanggup menanggung hasil terburuk.

### Pelajaran dari pohon

Pilihan lanjutan punya nilai. Karena studio bisa memilih setelah melihat reaksi pesaing, meluncurkan menjadi lebih menarik daripada bila keputusan harus dibuat sekali untuk selamanya. Gagasan ini diperdalam di bab 6 tentang real options.

## 4.9 Permainan Berulang: Berapa Besar Masa Depan

C04 menunjukkan bahwa kerja sama bisa bertahan bila permainan berulang. Di sini kita menghitung ambangnya.

Beri nama payoff per periode: T (godaan, bila kamu menyimpang sendirian), R (hasil bila sama-sama menahan diri), P (hasil bila sama-sama menyerang). Dengan strategi balasan keras, kerja sama bertahan bila peluang hubungan berlanjut ke periode berikutnya, disebut δ (dibaca delta), minimal:

```
δ minimal = (T - R) / (T - P)
```

Contoh: T = 12, R = 10, P = 7 (Rp juta per bulan).

```
δ minimal = (12 - 10) / (12 - 7) = 2/5 = 40%
```

Selama peluang bulan depan masih berinteraksi di atas 40%, menyimpang tidak sepadan menurut model. Rumus ini belum memasukkan nilai waktu uang, yang membuat ambang sedikit lebih tinggi.

Apa yang menurunkan δ: satu pihak akan menutup usaha, pasar menyusut, pemilik akan berganti, atau kas mendesak. Pada kondisi itu jangan mengandalkan kebiasaan lama. Perhatikan juga bahwa rumus ini menjelaskan mengapa pesaing menahan diri, bukan izin untuk bersepakat. Kesepakatan harga antarpesaing tetap dilarang.

### Salah paham dan pemaafan

Di lapangan, informasi tidak jelas. Kamu mungkin mengira pesaing memotong harga padahal toko salah menyebut angka. Balasan keras seketika bisa memulai perang dari salah dengar. Aturan yang lebih tahan gangguan:

1. Periksa dulu dari sumber kedua.
2. Balas secara terbatas dan sebanding, di segmen yang terkena.
3. Kembali normal setelah lawan kembali normal.
4. Tulis aturan itu sebelum ada tekanan.

Robert Axelrod dalam *The Evolution of Cooperation* menemukan bahwa strategi yang ramah, membalas, memaafkan, dan mudah dipahami berhasil baik dalam turnamen komputernya. Temuan itu berasal dari model, bukan jaminan di pasar.

## 4.10 Tender dan Kutukan Pemenang

Dalam tender, semua penawar menaksir biaya. Penawar yang paling optimis cenderung menawar paling rendah, lalu menang. Ia menang karena salah hitung. Ini **kutukan pemenang** (winner's curse).

### Gambaran sederhana

Tiga studio menaksir jam kerja proyek: 400, 500, dan 600 jam. Jumlah sebenarnya 500. Bila harga ditentukan dari taksiran, studio yang menaksir 400 menang dan bekerja 100 jam tanpa dibayar.

Penawar tidak tahu bahwa taksirannya yang paling rendah. Tetapi ia bisa tahu bahwa kalau ia menang, kemungkinan besar ia terlalu optimis. Karena itu tambahkan cadangan, terutama bila lingkup kabur dan penawar banyak.

### Menimbang harga

Biaya Studio Kanvas diperkirakan Rp48 juta dan peluang menang tergantung harga:

| Harga (Rp juta) | Peluang menang | Laba bila menang | Nilai harapan |
|---|---|---|---|
| 60 | 0,70 | 12 | 8,4 |
| 70 | 0,45 | 22 | 9,9 |
| 80 | 0,20 | 32 | 6,4 |

Harga 70 memberi nilai harapan tertinggi. Ingat tiga hal yang tidak ada di tabel: biaya menyusun proposal, nilai portofolio atau hubungan bila menang, dan risiko biaya lebih tinggi. Kalau biaya sebenarnya Rp58 juta, laba bila menang pada harga 70 tinggal 12, dan nilai harapannya 0,45 x 12 = 5,4.

### Aturan praktis

- Tulis lingkup dan yang tidak termasuk.
- Tetapkan harga minimum sebelum tahu siapa pesaingnya, dan patuhi.
- Catat taksiran dan jam sebenarnya tiap proyek. Setelah sepuluh proyek kamu tahu seberapa optimis timmu.
- Boleh mundur dari tender.
- Jangan pernah mengatur harga atau pemenang bersama penawar lain. Persekongkolan tender dilarang; cek aturan terbaru.

## 4.11 Adu Tahan

Sebagian persaingan bukan soal satu gerak, melainkan siapa lebih lama bertahan. Dua penjual sama-sama rugi karena harga rendah, menunggu yang lain menyerah. Dalam teori ini disebut **perang atrisi** (war of attrition).

Sebelum memasukinya, hitung daya tahan sendiri.

```
Daya tahan (bulan) = Kas yang boleh dipakai / Kerugian kas per bulan
```

Pelita Jaya: kas boleh dipakai Rp24 juta dan kerugian kas Rp4 juta per bulan, sehingga tahan 6 bulan. Kalau pesaing diperkirakan tahan 3 sampai 12 bulan, ada peluang besar kamu yang menyerah lebih dulu setelah membakar seluruh kas. Uang yang sudah hilang tidak boleh menjadi alasan bertahan; yang dihitung adalah kerugian berikutnya dibanding hasil yang mungkin.

Tiga cara menghindari adu tahan: pindah ke segmen yang tidak diperebutkan, mengurangi kerugian per bulan sehingga daya tahan memanjang, atau menetapkan batas keluar sebelum masuk. Ketahanan modal dibahas lagi di FIN dan bab 5.

## 4.12 Simulasi Reaksi Pesaing

**Simulasi permainan** (war game) adalah latihan kecil: sebagian orang berperan sebagai pesaing dan berusaha mengalahkanmu. Manfaatnya bukan ramalan, melainkan menemukan asumsi yang kamu anggap pasti padahal tidak.

### Susunan untuk tim kecil, 90 menit

| Tahap | Waktu | Isi |
|---|---|---|
| Siapkan fakta | 15 menit | Fakta, dugaan, dan hal yang tidak diketahui dipisahkan |
| Tetapkan peran | 5 menit | Satu orang menjadi pesaing, satu pelanggan, satu tim sendiri |
| Putaran 1 | 20 menit | Tim sendiri mengumumkan langkah, peran lain bereaksi |
| Putaran 2 | 20 menit | Balasan dan reaksi kedua |
| Bahas | 30 menit | Asumsi mana yang runtuh, sinyal apa, aturan respons |

Di Studio Kanvas, Raka memerankan studio besar, Sinta memerankan klien klinik, dan Bayu menjalankan rencana studio. Di Pelita Jaya, Bu Tini bisa memerankan pembeli toko karena ia tahu keluhan produk, Dina memerankan pesaing, dan Pak Hasan menjawab sebagai pemilik.

### Aturan agar jujur

1. Peran pesaing boleh memakai informasi publik dan wajar saja.
2. Pemain pesaing dinilai dari seberapa masuk akal gerakannya, bukan seberapa menyenangkan bagi tim.
3. Orang paling senior bicara terakhir, agar yang lain tidak ikut saja.
4. Tidak ada yang disalahkan karena menemukan kelemahan rencana.
5. Hasilnya berupa maksimal tiga asumsi yang akan diuji dan satu aturan respons.

### Contoh catatan hasil simulasi

Catatan simulasi Studio Kanvas (fiktif) cukup singkat. Raka, sebagai pemeran studio besar, tidak menurunkan harga seperti yang diduga. Ia menawarkan pelatihan gratis kepada klien klinik, gerakan yang tidak ada di rencana. Sinta, sebagai klien, mengaku lebih takut kehilangan data saat pindah daripada tertarik pada potongan harga. Dari situ tim menulis tiga asumsi yang harus diuji:

| Asumsi | Cara menguji | Pemilik | Kapan |
|---|---|---|---|
| Klien memilih terutama karena harga | Tanyakan alasan pada lima penawaran berikutnya | Raka | Enam minggu |
| Pemindahan data menjadi penghalang pindah | Wawancarai dua klien lama | Sinta | Empat minggu |
| Modul pemesanan sulit ditiru dalam setahun | Hitung jam membangun ulang dan bandingkan | Bayu | Dua minggu |

Temuan tentang data juga membawa kewajiban: karena klien takut kehilangan data, sediakan cara ekspor yang jelas. Itu menambah kepercayaan, bukan menguncinya.

Simulasi dianggap gagal bila semua peran sepakat rencana sudah baik. Biasanya itu tanda pemeran pesaing terlalu sopan. Ganti pemerannya, atau beri ia tugas yang tegas: temukan cara termurah untuk mengambil pelanggan terbaik kami secara sah.

## 4.13 Memilih Kapan Bergerak Dulu

Dalam permainan berurutan, urutan menentukan hasil. Bergerak dulu tidak selalu baik. C04 memberi contoh komitmen yang menguntungkan pelaku pertama. Ada juga permainan tempat pihak yang bergerak kedua lebih diuntungkan.

### Dua pola

| Pola | Ciri | Lebih baik | Contoh fiktif |
|---|---|---|---|
| Keuntungan bergerak pertama | Gerakanmu mempersempit pilihan lawan | Dulu | Mengikat jadwal pasok dengan penata acara sebelum musim |
| Keuntungan bergerak kedua | Lawan membayar biaya belajar dan kamu melihat jawabannya | Belakangan | Menunggu pesaing mengumumkan paket, lalu menyusun yang menutup celahnya |

### Menghitung dengan pohon kecil

Dua studio fiktif memilih satu dari dua ceruk: klinik atau sekolah. Kalau memilih ceruk yang sama, keduanya kalah harga. Laba tahunan (Rp juta), ditulis (Studio Kanvas, studio lain):

| Kanvas / Lain | Klinik | Sekolah |
|---|---|---|
| Klinik | 20, 20 | 80, 50 |
| Sekolah | 50, 80 | 10, 10 |

Bila serentak, ada dua keseimbangan: (klinik, sekolah) dan (sekolah, klinik). Keduanya berbeda, sehingga masing-masing bisa salah menebak dan bertabrakan. Bila Kanvas bergerak dulu dengan pengumuman yang dapat dipercaya, misalnya merilis modul klinik dan menempatkan Sinta penuh di sana, studio lain melihat klinik sudah diambil. Pilihan mereka: klinik memberi 20, sekolah memberi 50. Mereka memilih sekolah, dan Kanvas mendapat 80.

Syaratnya: komitmen harus terlihat dan sulit dibatalkan. Sekadar berkata "kami akan fokus di klinik" tanpa modul dan tanpa orang tidak mengubah apa pun. Dan bila ternyata klinik tidak membayar, komitmen itu yang paling mahal untuk dilepas.

Mengumumkan fokus kepada pasar adalah hal yang biasa. Menghubungi studio lain untuk membagi ceruk ("kalian sekolah, kami klinik") adalah pembagian pasar yang dilarang. Perbedaannya ada pada kesepakatan.

### Mengacak pada hal kecil

C04 menyinggung strategi campuran. Penggunaan praktisnya di usaha kecil terbatas tetapi nyata: pemeriksaan acak. Bila Bu Tini memeriksa mutu cetakan selalu pukul sepuluh, siapa pun tahu kapan harus berhati-hati. Pemeriksaan pada waktu yang tidak bisa ditebak, dengan aturan yang diumumkan terbuka, menjaga mutu sepanjang hari tanpa memeriksa semuanya. Umumkan bahwa pemeriksaan acak dilakukan dan untuk apa. Tujuannya mutu, bukan menjebak orang.

## 4.14 Tiga Pemain dan Koalisi yang Sah

Banyak permainan melibatkan lebih dari dua pihak, dan hasilnya bergantung pada siapa bekerja sama dengan siapa. Nilai tambah membantu membacanya.

Contoh: seorang penata acara fiktif, Pelita Jaya, dan pembuat tempat lilin. Paket suvenir lengkap bernilai Rp30 juta bagi penyelenggara acara per musim dan hanya terjadi bila ketiganya ikut. Penata acara sendirian bernilai nol, demikian pula Pelita Jaya sendirian untuk paket ini, dan pembuat tempat bisa diganti dengan pembuat lain yang membuat paket bernilai Rp26 juta.

```
Nilai tambah penata acara = 30 - 0  = 30
Nilai tambah Pelita Jaya  = 30 - 0  = 30
Nilai tambah pembuat tempat = 30 - 26 = 4
```

Jumlah nilai tambah (64) melebihi nilai total (30). Artinya, tidak semua pihak bisa mendapat sebesar nilai tambahnya, sehingga pembagian diputuskan oleh tawar-menawar. Pembuat tempat punya posisi terlemah: ia sulit menuntut lebih dari sekitar 4 di atas biayanya. Bila Pelita Jaya juga bisa digantikan pemasok lain yang membuat paket bernilai 28, nilai tambahnya tinggal 2, dan posisinya berubah drastis.

Pelajaran praktisnya:

- Jadilah bagian yang sulit diganti dalam paket, misalnya lewat warna yang dicocokkan dan ketepatan tanggal.
- Jangan menekan mitra yang lemah sampai ia tidak sanggup lagi. Mitra yang keluar membuat nilai paket turun.
- Tulis pembagian, tanggung jawab cacat, dan cara keluar sebelum pesanan pertama.

Kerja sama pelengkap seperti ini sah karena pihak-pihaknya bukan pesaing yang mengatur harga. Bila mitra juga pesaing, minta nasihat hukum lebih dulu.

## 4.15 Contoh Terpadu: Menjelang Musim Ramai

Semua angka ilustrasi. Pelita Jaya mendengar bahwa Cahaya Abadi akan menawari dua toko grosir sebelum musim ramai.

**Peta.** Pemain: Pelita Jaya, Cahaya Abadi, dua toko grosir, toko kecil, pemasok parafin. Nilai tambah: warna khusus dan antar cepat. Aturan: tempo toko saat ini. Taktik: sampel dan jadwal tertulis. Lingkup: harga di grosir mudah terdengar oleh toko kecil.

**Tipe.** Tipis kas atau kuat, dengan peluang awal 40% tipis.

**Sinyal.** Dalam dua minggu terlihat syarat uang muka penuh, sehingga peluang tipis menjadi 70% seperti hitungan 4.5.

**Ambang.** Ambang pindah ke bertahan 28,6%. Peluang 70% jauh di atasnya.

**Batas terburuk.** Margin per bulan minimal agar gaji dan bahan tertutup, ditetapkan Pak Hasan sebesar Rp9 juta. Bertahan pada hasil terburuk 10 masih di atas batas.

**Keputusan.** Harga umum dipertahankan. Dua toko grosir ditawari jadwal kirim tertulis dan potongan bersyarat volume yang berlaku bagi siapa pun yang memenuhi syarat.

**Aturan respons.** Bila salah satu toko mengurangi pesanan lebih dari sepertiga dalam sebulan, Dina memeriksa alasannya langsung, lalu Pak Hasan memutuskan. Bila Cahaya Abadi menunjukkan tanda kuat, misalnya pengiriman stabil tiga bulan dan syarat uang muka dicabut, peluang dihitung ulang.

**Pencatatan.** Setelah musim selesai, bandingkan dugaan dengan kejadian. Dugaan yang meleset dicatat tanpa mencari kambing hitam.

### Aturan respons satu halaman

Hasil akhir semua analisis di bab ini sebaiknya muat di satu halaman yang bisa dibaca saat keadaan panas. Susunannya:

| Bagian | Isi | Contoh fiktif Pelita Jaya |
|---|---|---|
| Pemicu | Kejadian yang mengaktifkan aturan | Toko utama menyebut tawaran lebih murah |
| Periksa dulu | Data dan sumber kedua | Pesanan tiga bulan, konfirmasi dari satu sumber lain |
| Pilihan yang diizinkan | Respons yang sudah disetujui | Potongan bersyarat volume, jadwal kirim tertulis |
| Batas | Angka yang tidak dilewati | Harga minimum dan margin bulanan minimum |
| Pemutus | Siapa berhak memutuskan | Dina sampai batas tertentu, di atasnya Pak Hasan |
| Dilarang | Hal yang tidak pernah dilakukan | Membahas harga dengan pesaing |
| Tinjau | Kapan aturan diperiksa ulang | Setelah musim ramai |

Aturan ini mengurangi keputusan yang dibuat saat marah. Ia juga memudahkan delegasi: orang yang bertemu pelanggan tahu apa yang boleh dijanjikan dan kapan harus menahan jawaban. Kalimat yang berguna bagi mereka sederhana, misalnya "Saya cek dulu, besok saya kabari." Tidak perlu membalas tawaran di tempat.

Jangan membagikan batas harga minimum lebih luas daripada yang perlu, dan tinjau aturan bila biaya bahan berubah. Aturan yang dibuat dari biaya tahun lalu bisa menyuruhmu menjual rugi.

## 4.16 Batas, Hukum, dan Etika

Model mengandaikan pemain punya tujuan yang bisa ditulis. Orang juga bertindak karena gengsi, takut, atau balas budi. Masukkan hal itu sebagai tipe atau payoff, tetapi akui ketidakpastiannya. Pohon yang terlalu rumit memberi rasa pasti yang palsu. Dua lapis reaksi biasanya cukup.

Batas yang tidak boleh dilanggar:

- Tidak bertukar informasi harga, biaya, rencana produksi, atau wilayah dengan pesaing. Di Indonesia rujukan dasarnya Undang-Undang Nomor 5 Tahun 1999 dan pengawasannya oleh KPPU. Cek aturan terbaru.
- Tidak mengirim "sinyal" lewat pihak ketiga untuk mengoordinasikan harga.
- Tidak menyebarkan klaim palsu tentang pesaing.
- Tidak mengumumkan rencana fiktif untuk menakut-nakuti bila isinya menyesatkan pelanggan atau pasar.
- Tidak memperoleh rahasia pesaing lewat penyamaran atau mantan karyawannya.

Kalau ragu apakah sebuah langkah sah, tanyakan ahli hukum sebelum melakukannya. Uji sederhana: apakah kamu nyaman bila langkah itu dan alasannya dibaca pelanggan?

## 4.17 Studi Kasus

### Kasus 1: Toko meminta harga khusus

Toko langganan terbesar Pelita Jaya meminta potongan 12% dengan alasan ada tawaran lain. Pak Hasan ingin setuju agar tidak kehilangan.

Dina menghitung nilai tambah: apa yang hilang bagi toko bila pindah? Ia menemukan bahwa pemasok lain tidak menyediakan dua warna yang laku dan pernah terlambat. Dina juga tidak menganggap tawaran lain bohong, hanya belum terverifikasi. Ia mengusulkan penyaringan: potongan 6% bila toko berkomitmen volume minimum satu musim dan membayar tepat waktu. Toko yang memang punya tawaran jauh lebih murah akan menolak dan menunjukkan alasannya; toko yang hanya menguji mungkin menerima. Batas bawah harga ditetapkan sebelum pertemuan. Bila ditolak, keputusan dibuat dari margin, bukan dari rasa takut.

### Kasus 2: Tender yang terasa harus dimenangkan

Studio Kanvas diundang tender sistem pemesanan. Sinta ingin menang demi portofolio dan mengusulkan harga di bawah biaya. Raka menanyakan batas jam.

Portofolio punya nilai, tetapi harus diberi angka dan batas: misalnya bersedia rugi maksimal Rp5 juta untuk satu proyek rujukan per tahun. Lingkup yang kabur membuat kutukan pemenang sangat mungkin. Langkah yang masuk akal: ajukan pertanyaan lingkup tertulis, tawarkan fase penemuan berbayar, dan tetapkan harga minimum. Bayu mencatat taksiran jamnya untuk dibandingkan bila proyek jalan.

### Kasus 3: Pesaing "mengajak damai"

Pemilik usaha lilin lain (fiktif) menghubungi Pak Hasan: "Jangan turunkan harga, kami juga tidak." Pak Hasan merasa itu masuk akal karena perang merugikan.

Jawabannya tidak. Itu ajakan menyepakati harga, yang dilarang. Pak Hasan sebaiknya menolak dengan sopan dan jelas, tidak membalas dengan detail harga apa pun, mencatat tanggal dan isi percakapan, serta meminta nasihat hukum bila ajakan diulang. Jalan yang sah adalah memperbesar nilai tambah sendiri dan menulis aturan harga sendiri.

## 4.18 Kesalahan Umum

- **Hanya memetakan pesaing.** Pelanggan, pemasok, pelengkap, dan orang dalam juga pemain.
- **Mengira dirimu tak tergantikan.** Hitung nilai tambah dengan alternatif yang nyata.
- **Memberi satu tipe untuk lawan.** Tulis minimal dua.
- **Hanya melihat nilai rata-rata.** Periksa hasil terburuk terhadap batas bertahan.
- **Tidak memperbarui peluang.** Sinyal baru seharusnya menggeser angka.
- **Percaya klaim murah.** Cari tindakan yang mahal bila bohong.
- **Menawar dari taksiran paling optimis.** Catat jam sebenarnya.
- **Masuk adu tahan tanpa batas keluar.** Tetapkan dulu.
- **Membalas dari satu kabar.** Periksa dari sumber kedua.
- **Menganggap "tidak saling perang" boleh disepakati.** Tidak boleh.

## Rangkuman

- Peta PARTS (pemain, nilai tambah, aturan, taktik, lingkup) membantu mengubah permainan, bukan hanya memilih kotak.
- Nilai tambah membatasi berapa yang bisa kamu dapat. Menaikkan nilai atau menurunkan biaya menaikkan batas itu.
- Saat tipe lawan tidak pasti, tulis peluang dan cari ambang yang membalik keputusan, sambil menjaga batas terburuk.
- Perbarui peluang dengan hitungan frekuensi dan catat sumbernya.
- Sinyal dipercaya bila mahal dipalsukan. Penyaringan membuat pihak lain memilih sesuai tipenya.
- Kerja sama dalam permainan berulang bergantung pada seberapa besar peluang hubungan berlanjut.
- Pemenang tender sering yang paling optimis. Cadangan dan harga minimum melindungimu.
- Simulasi reaksi mengungkap asumsi. Hukum persaingan adalah batas tegas.

## Glosarium

| Istilah | Arti |
|---|---|
| PARTS | Pemain, nilai tambah, aturan, taktik, dan lingkup sebuah permainan |
| Added value | Nilai total dengan seorang pemain dikurangi nilai total tanpanya |
| Informasi tidak lengkap | Pemain tidak tahu pasti payoff atau tipe pemain lain |
| Tipe | Versi yang mungkin dari lawan, dengan tujuan dan biaya berbeda |
| Signaling | Pihak yang tahu lebih banyak menunjukkan tipenya lewat tindakan |
| Screening | Pihak yang kurang tahu membuat pihak lain memilih sesuai tipenya |
| Simpul peluang | Titik di pohon yang hasilnya tidak dipilih pemain |
| δ (delta) | Peluang hubungan berlanjut ke periode berikutnya |
| Winner's curse | Pemenang lelang cenderung yang terlalu optimis |
| War of attrition | Adu bertahan sampai satu pihak menyerah |
| War game | Latihan berperan sebagai pesaing untuk menguji rencana |

## Soal Latihan

### A. Konsep

**1.** Sebutkan lima unsur PARTS dan beri satu contoh cara mengubah permainan lewat salah satunya.

**2.** Mengapa pemain tidak bisa berharap mendapat lebih dari nilai tambahnya dalam tawar-menawar bebas?

**3.** Apa syarat sebuah sinyal dapat dipercaya? Mengapa slogan "mutu terbaik" bukan sinyal yang kuat?

**4.** Apa itu kutukan pemenang dan dua cara mengurangi risikonya?

**5.** Mengapa balasan keras seketika bisa berbahaya bila informasi tidak jelas?

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah.

**6.** Sebuah toko memperoleh nilai Rp100 juta per musim dari pasokan usahamu dengan biaya kamu Rp60 juta. Alternatifnya memberi nilai Rp90 juta dengan biaya Rp62 juta. Hitung nilai tambahmu. Bila alternatif mau menjual seharga biayanya, berapa harga maksimum yang bisa kamu minta?

**7.** Payoff usahamu per bulan: bertahan memberi 24 bila pesaing tipis kas dan 14 bila kuat; menyamakan harga memberi 18 bila tipis kas dan 17 bila kuat. Pada peluang tipis kas berapa keduanya sama? Pilihan mana bila batas bertahan hidupmu 16?

**8.** Peluang awal pesaing agresif 30%. Ia menambah kapasitas. Perilaku itu muncul pada 80% pesaing agresif dan 25% pesaing lainnya. Hitung peluang agresif setelah pengamatan.

**9.** Payoff per bulan: T = 15, R = 11, P = 8. Berapa δ minimal? Apakah kerja menahan diri bertahan bila peluang hubungan berlanjut 90%? Apa arti praktisnya bila pesaing akan menutup usaha dalam beberapa bulan?

**10.** Biaya proyek Rp34 juta, biaya menyusun proposal Rp1 juta. Peluang menang pada harga 40, 50, dan 60 juta masing-masing 0,75; 0,50; dan 0,20. Hitung nilai harapan tiap harga. Bila biaya proyek sebenarnya Rp42 juta, berapa nilai harapan harga 50?

### C. Kasus

**11.** Sebuah pesaing fiktif menurunkan harga 15% di dua toko pelangganmu. Susun peta PARTS singkat, dua tipe pesaing beserta sinyal yang membedakan, pilihan respons termasuk satu pilihan ketiga, batas terburuk, dan aturan tinjauan.

**12.** Seorang rekanan studio mengusulkan "bergantian menang tender" dengan dua studio lain agar semua dapat bagian. Jelaskan keberatanmu, risikonya, apa yang harus dilakukan, dan cara bersaing yang sah.

## Tugas Lapangan: Satu Simulasi Reaksi

Alokasikan tiga sampai empat jam dalam dua minggu.

1. Pilih satu keputusan nyata yang akan diambil dalam tiga bulan, misalnya harga paket atau syarat kredit. Jangan mengubah apa pun sebelum simulasi selesai.
2. Isi peta PARTS satu halaman.
3. Tulis dua tipe pesaing, peluang awal, dan sinyal yang akan menggesernya.
4. Jalankan simulasi 90 menit dengan susunan di 4.12, bersama ayahmu atau timmu.
5. Hitung satu ambang peluang dan satu batas terburuk.
6. Tulis aturan respons satu halaman: siapa memutuskan, data apa yang diperiksa, batas harga, dan tanggal tinjau.

Gunakan hanya informasi yang kamu dapat secara wajar. Jangan menghubungi pesaing untuk membahas harga. Samarkan nama pelanggan sebelum membagikan hasil untuk ditinjau.

## Bacaan Lanjutan

- Adam M. Brandenburger dan Barry J. Nalebuff, *Co-opetition*.
- Avinash K. Dixit dan Barry J. Nalebuff, *The Art of Strategy*.
- Thomas C. Schelling, *The Strategy of Conflict*.
- Robert Axelrod, *The Evolution of Cooperation*.
- Richard H. Thaler, *The Winner's Curse*.
