# Bab 6. Strategi Penetapan Harga

> C04 Managerial Economics. Bab ini melanjutkan bab 5. Di sana kamu mengukur seberapa besar ruang hargamu. Di sini kamu belajar memakai ruang itu dengan cerdas dan jujur.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan penetapan harga berbasis biaya, pesaing, dan nilai, serta tahu kapan masing-masing berguna.
2. Menghitung harga yang memaksimalkan laba dari elastisitas dan menghitung volume impas sebelum mengubah harga.
3. Menjelaskan tiga derajat diskriminasi harga dan syarat agar berhasil.
4. Merancang versioning dan bundling berdasarkan perbedaan kesediaan membayar.
5. Menilai model langganan dan tarif dua bagian dengan margin, churn, dan lifetime value.
6. Merancang eksperimen harga kecil yang aman, lengkap dengan hipotesis elastisitas.

## Cara Belajar Bab Ini

Sediakan satu sampai dua minggu. Ulangi dulu konsep elastisitas (bab 3) dan MR = MC (bab 5). Kerjakan setiap contoh di spreadsheet, lalu ubah satu angka dan lihat apakah kesimpulannya berubah. Di bab harga, kepekaan terhadap asumsi lebih penting daripada angka hasilnya.

Semua angka tentang Pelita Jaya (pabrik lilin fiktif) dan Studio Kanvas (studio software fiktif) adalah **angka ilustrasi terpisah**, bukan data usahamu dan bukan harga pasar.

## 6.1 Tiga Titik Tolak Harga

### Harga berbasis biaya

Cara paling umum di usaha kecil: hitung biaya per unit, tambah sekian persen. Ini disebut **cost-plus pricing**. Kelebihannya mudah dan terasa adil. Kelemahannya tiga:

1. Biaya per unit bergantung pada volume (biaya tetap dibagi jumlah), padahal volume bergantung pada harga. Logikanya berputar.
2. Tidak melihat pembeli. Barang yang sangat dihargai dijual terlalu murah, barang yang kurang diminati dipasang terlalu mahal.
3. Saat penjualan turun, biaya per unit naik, harga dinaikkan, penjualan turun lagi.

Contoh putaran itu (ilustrasi): biaya variabel Rp 35.000, biaya tetap Rp 3.000.000, markup 30%.

| Volume (lusin) | Biaya per unit (Rp) | Harga cost-plus (Rp) |
|---|---|---|
| 600 | 40.000 | 52.000 |
| 300 | 45.000 | 58.500 |
| 150 | 55.000 | 71.500 |

Semakin sepi, semakin mahal. Itu kebalikan dari yang biasanya masuk akal.

Biaya tetap penting sebagai **lantai**. Dalam jangka pendek lantainya biaya variabel atau marginal. Dalam jangka panjang harga rata-rata harus menutup semua biaya. Cara menghitung biaya per unit dibahas di C02.

### Harga berbasis pesaing

Menyamakan, sedikit di bawah, atau sedikit di atas pesaing. Berguna di pasar dengan barang hampir seragam. Bahayanya, kamu mewarisi kesalahan hitung pesaing dan mengabaikan perbedaan produkmu.

### Harga berbasis nilai

**Value-based pricing** berangkat dari pertanyaan: berapa nilai produk ini bagi pembeli dibandingkan alternatif terbaiknya? Jumlah maksimum yang bersedia dibayar seseorang disebut **kesediaan membayar** (willingness to pay, WTP).

Cara kasar memperkirakannya:

```
Nilai bagi pembeli = harga alternatif terbaik
                   + nilai kelebihan produkmu
                   - nilai kekuranganmu
```

Contoh (ilustrasi): sebuah penyelenggara dekorasi bisa membeli lilin pesaing Rp 60.000 per lusin, dengan warna yang sering tidak seragam sehingga sekitar 1 dari 12 batang tidak terpakai. Kalau lilin Pelita Jaya seragam, pembeli menghemat sekitar Rp 5.000 per lusin (1/12 dari Rp 60.000), belum termasuk repot mengganti di lokasi acara. Harga Rp 63.000 bisa terasa lebih murah daripada Rp 60.000.

Ketiga titik tolak ini dipakai bersama: biaya memberi lantai, nilai memberi plafon, pesaing memberi gambaran posisi di antaranya.

### Menyusun tiga angka sebelum memutuskan

Sebelum menetapkan harga sebuah produk, tulis tiga angka di satu baris: lantai, plafon, dan titik tengah pasar.

| Angka | Cara mendapatkannya | Contoh per lusin (ilustrasi) |
|---|---|---|
| Lantai | Biaya variabel atau marginal, ditambah biaya khusus | Rp 35.000 |
| Harga pengganti | Pengamatan harga pesaing terdekat, dengan tanggalnya | Rp 60.000 |
| Plafon menurut nilai | Harga pengganti ditambah nilai kelebihan yang bisa dibuktikan | Rp 65.000 |

Kalau harga pengganti berada di bawah lantaimu, masalahnya bukan di penetapan harga. Kamu perlu menurunkan biaya, membedakan produk, atau berhenti membuat varian itu. Kalau jarak antara lantai dan plafon lebar, keputusan harga layak diberi waktu dan diuji. Kalau sempit, perhatian lebih baik diarahkan ke biaya dan volume.

Tulis juga tingkat keyakinan untuk tiap angka. Di usaha yang pencatatannya baru mulai, lantai sering menjadi angka paling tidak pasti, karena susut, cacat, dan waktu kerja keluarga belum terukur. Harga yang dibangun di atas lantai yang keliru bisa merugikan pada setiap penjualan tanpa ada yang menyadarinya. Karena itu, perbaikan catatan biaya (C02) dan percobaan harga sebaiknya berjalan bersamaan, bukan berurutan.

## 6.2 Harga Tunggal yang Optimal

### Aturan markup dari elastisitas

Di bab 5 kamu bertemu indeks Lerner. Disusun ulang:

```
P = MC / (1 - 1 / |e|)
```

e adalah elastisitas harga permintaan di sekitar harga itu. Rumus hanya masuk akal kalau |e| lebih besar dari 1. Dengan MC Rp 35.000:

| Elastisitas | Harga menurut aturan (Rp) |
|---|---|
| -1,5 | 105.000 |
| -2 | 70.000 |
| -2,5 | 58.333 |
| -4 | 46.667 |

Dua pelajaran. Pertama, kalau permintaan di harga sekarang tidak elastis (|e| di bawah 1), menaikkan harga menambah pendapatan sekaligus mengurangi biaya, jadi harga sekarang terlalu rendah. Kedua, elastisitas berubah sepanjang kurva dan hasil perkiraannya kasar, jadi gunakan rumus ini untuk menentukan arah, bukan angka sampai ratusan rupiah.

### Volume impas untuk perubahan harga

Karena elastisitas jarang diketahui, balik pertanyaannya: berapa perubahan volume yang membuat perubahan harga ini impas?

```
Perubahan volume impas = - perubahan harga / (margin kontribusi lama + perubahan harga)
```

Pelita Jaya, harga Rp 60.000, biaya variabel Rp 35.000, margin kontribusi Rp 25.000:

| Perubahan harga | Harga baru (Rp) | Volume impas |
|---|---|---|
| Naik Rp 6.000 (10%) | 66.000 | Boleh turun sampai 19,4% |
| Naik Rp 3.000 (5%) | 63.000 | Boleh turun sampai 10,7% |
| Turun Rp 3.000 (5%) | 57.000 | Harus naik 13,6% |
| Turun Rp 6.000 (10%) | 54.000 | Harus naik 31,6% |

Lihat ketidaksimetrisannya. Diskon 10% menuntut volume naik hampir sepertiga hanya untuk kembali ke posisi semula, belum menghitung lembur atau cetakan tambahan. Sebelum memberi diskon, tulis angka impas ini, lalu tanyakan apakah kamu benar-benar percaya volumenya akan setinggi itu.

## 6.3 Mengapa Satu Harga Meninggalkan Uang

Dengan satu harga, ada dua kelompok yang "terlewat". Pembeli yang sebenarnya mau membayar lebih menikmati selisihnya sebagai surplus konsumen. Pembeli yang mau membayar di atas biaya tetapi di bawah hargamu tidak membeli sama sekali.

Bayangkan lima calon pembeli satu paket hampers lilin dengan WTP (ribu rupiah): 120, 100, 80, 60, 45. Biaya variabel 40.

| Harga | Pembeli | Kontribusi |
|---|---|---|
| 120 | 1 | 80 |
| 100 | 2 | 120 |
| 80 | 3 | 120 |
| 60 | 4 | 80 |
| 45 | 5 | 25 |

Harga tunggal terbaik memberi 120. Kalau setiap orang bisa dikenai persis WTP-nya, kontribusinya 80 + 60 + 40 + 20 + 5 = 205. Selisih 85 itulah yang dikejar oleh semua teknik di bab ini. Kamu hampir tidak pernah bisa mengambil seluruhnya, tetapi bisa mengambil sebagian.

### Memperkirakan WTP tanpa riset mahal

Kamu jarang bisa bertanya "berapa maksimum yang mau kamu bayar" dan mendapat jawaban jujur. Orang cenderung menyebut angka rendah saat ditawari, atau angka tinggi saat ingin terlihat sopan. Cara yang lebih bisa dipercaya:

- **Lihat apa yang sudah dibayar.** Pengganti yang benar-benar dibeli pelanggan dan harganya adalah bukti yang lebih kuat daripada jawaban survei.
- **Tanyakan cerita, bukan angka.** "Terakhir kali pesananmu bermasalah, apa yang terjadi dan apa biayanya?" Jawabannya menunjukkan nilai keandalan.
- **Tawarkan pilihan nyata.** Dua varian dengan harga berbeda memperlihatkan mana yang dipilih saat uang sungguh keluar.
- **Catat penolakan.** Penawaran yang ditolak, beserta alasannya, memberi petunjuk tentang batas atas. Penawaran yang diterima tanpa tawar sama sekali, berulang kali, bisa berarti hargamu terlalu rendah.

Buat catatan sederhana berisi tanggal, pembeli, harga yang ditawarkan, diterima atau ditolak, dan alasan. Setelah beberapa puluh baris, pola segmennya mulai terlihat. Simpan data pelanggan dengan hati-hati.

## 6.4 Diskriminasi Harga

**Diskriminasi harga** (price discrimination) adalah menjual barang yang sama atau nyaris sama dengan harga berbeda yang tidak sepenuhnya disebabkan perbedaan biaya. Kata "diskriminasi" di sini istilah teknis. Diskon pelajar dan harga grosir termasuk di dalamnya.

Syarat agar berhasil:

1. Penjual punya daya pasar.
2. Kesediaan membayar berbeda antar pembeli, dan penjual bisa mengenalinya atau membuat pembeli memilah diri.
3. Sulit menjual kembali (**arbitrase**) dari pembeli murah ke pembeli mahal.

### Derajat pertama

Setiap pembeli dikenai harga setinggi WTP-nya. Murninya hampir mustahil. Yang mendekati: tawar-menawar, penawaran proyek yang disusun khusus untuk tiap klien, dan lelang tertentu. Studio Kanvas yang menyusun proposal per klien sedang melakukan sebagian dari ini. Risikonya, pelanggan yang tahu dikenai harga jauh lebih mahal dari tetangganya bisa merasa ditipu.

### Derajat kedua

Penjual tidak perlu tahu siapa pembelinya. Ia menawarkan menu, dan pembeli memilih sendiri. Contoh utamanya **diskon kuantitas**.

Misalkan Pelita Jaya menawarkan:

| Jumlah per pesanan | Harga per lusin (Rp) |
|---|---|
| 1 sampai 9 lusin | 60.000 |
| 10 sampai 49 lusin | 55.000 |
| 50 lusin atau lebih | 50.000 |

Kalau harga berlaku untuk **semua unit**, muncul keanehan. Pesanan 49 lusin berharga 49 x 55.000 = Rp 2.695.000, sedangkan 50 lusin hanya Rp 2.500.000. Pembeli akan memesan 50 walau hanya butuh 49, dan kamu kehilangan uang sekaligus memproduksi lebih.

Perbaikannya, **diskon bertingkat** (incremental): harga lebih rendah hanya untuk unit di atas batas.

```
50 lusin = 9 x 60.000 + 40 x 55.000 + 1 x 50.000
         = 540.000 + 2.200.000 + 50.000
         = Rp 2.790.000
```

Total selalu naik seiring jumlah. Diskon kuantitas masuk akal kalau pesanan besar memang menurunkan biaya (sekali setel, sekali kirim), mendorong pembeli membeli lebih banyak, atau keduanya. Pastikan harga terendah tetap di atas biaya marginal plus risiko tempo.

### Derajat ketiga

Pembeli dikelompokkan berdasarkan ciri yang bisa diamati, lalu tiap kelompok diberi harga berbeda. Contoh: tarif pelajar, harga anggota, harga eceran dan harga reseller, harga berbeda antar negara.

Aturannya: di tiap segmen berlaku MR = MC. Segmen yang permintaannya kurang elastis mendapat harga lebih tinggi.

Contoh Pelita Jaya (ribu rupiah, MC = 35):

```
Segmen eceran dan hampers : P = 95 - 0,1 Q
  MR = 95 - 0,2 Q = 35  ->  Q = 300, P = 65

Segmen reseller           : P = 65 - 0,025 Q
  MR = 65 - 0,05 Q = 35  ->  Q = 600, P = 50
```

Kalau hanya satu harga, permintaan digabung (untuk harga di bawah 65): Q = 10 x (95 - P) + 40 x (65 - P) = 3.550 - 50 P. Harga terbaiknya 53 dengan 900 lusin.

| Skema | Harga (Rp) | Lusin | Kontribusi (Rp) |
|---|---|---|---|
| Satu harga | 53.000 | 900 | 16.200.000 |
| Dua harga | 65.000 dan 50.000 | 300 + 600 | 18.000.000 |

Tambahan Rp 1.800.000 per bulan tanpa memproduksi satu lusin pun lebih banyak. Syaratnya, reseller tidak bisa menjadi pintu bagi pembeli eceran. Caranya misalnya minimum pesanan, atau kemasan polos untuk reseller dan kemasan hadiah untuk eceran.

### Harga menurut waktu

Permintaan yang musiman (bab 2) membuka peluang **peak-load pricing**: harga lebih tinggi saat kapasitas penuh, lebih rendah atau dengan bonus saat sepi. Tiket pesawat dan kamar hotel contoh yang akrab. Untuk pabrik lilin, pilihan yang lebih lembut: harga pesan-awal untuk pesanan yang dikonfirmasi jauh sebelum musim ramai. Kamu mendapat kepastian produksi, pembeli mendapat harga lebih baik.

Berhati-hati dengan kebutuhan mendesak. Melipatgandakan harga lilin saat listrik padam panjang mungkin laku hari itu, tetapi merusak kepercayaan lama.

### Batas etika dan hukum

Harga berbeda bisa sah dan wajar, tetapi ada batasnya. Membedakan harga berdasarkan ciri yang dilindungi, menyesatkan pembeli, atau memakai harga untuk menyingkirkan pesaing secara tidak sehat bisa melanggar aturan persaingan atau perlindungan konsumen. Begitu juga "diskon" dari harga coret yang tidak pernah berlaku, dan memaksa reseller menjual di harga tertentu. Cek aturan terbaru dan lihat C11.

Uji praktisnya: kalau pelanggan tahu mengapa ia membayar berbeda, apakah alasanmu bisa ia terima?

## 6.5 Versioning

### Gagasan dasarnya

**Versioning** adalah membuat beberapa versi produk supaya pembeli memilah diri menurut kesediaan membayarnya. Ini bentuk diskriminasi derajat kedua yang sangat lazim di software dan media. Carl Shapiro dan Hal Varian membahasnya panjang dalam *Information Rules*: untuk barang informasi, biaya menyalin sangat kecil, sehingga versi bisa dibuat dengan menambah atau membatasi fitur.

Dimensi yang bisa dibedakan: fitur, kapasitas, kecepatan, batas pemakaian, waktu akses (baru atau tertunda), tingkat dukungan, hak pemakaian komersial.

### Masalah memilah diri

Studio Kanvas menjual alat pencatatan pesanan. Ada dua tipe pelanggan (ilustrasi, per bulan):

| Tipe | Jumlah | WTP versi Basic (Rp) | WTP versi Pro (Rp) |
|---|---|---|---|
| Usaha kecil | 70 | 200.000 | 250.000 |
| Usaha besar | 30 | 300.000 | 700.000 |

Anggap biaya marginal mendekati nol. Studio tidak bisa bertanya "kamu tipe mana".

| Strategi | Harga | Pendapatan per bulan (Rp) |
|---|---|---|
| Hanya Pro, harga tinggi | 700.000 | 21.000.000 |
| Hanya Pro, harga rendah | 250.000 | 25.000.000 |
| Hanya Basic | 200.000 | 20.000.000 |
| Basic dan Pro | 200.000 dan 600.000 | 32.000.000 |

Mengapa Pro dipasang Rp 600.000, bukan Rp 700.000? Usaha besar akan membandingkan. Dari Basic ia mendapat surplus 300.000 - 200.000 = Rp 100.000. Agar tetap memilih Pro, surplus dari Pro minimal sama: 700.000 - harga Pro, sehingga harga Pro paling tinggi Rp 600.000. (Saat persis sama kita anggap ia memilih Pro. Dalam praktik beri selisih sedikit.) Syarat ini disebut **kendala pemilahan diri** (self-selection constraint).

Akibatnya, kalau versi murah terlalu bagus, pelanggan mahal turun kelas. Kalau versi murah terlalu buruk, pelanggan kecil tidak membeli. Rancang versi murah cukup berguna, tetapi tidak memuat hal yang sangat dibutuhkan pelanggan besar, misalnya banyak pengguna, ekspor ke sistem akuntansi, atau dukungan cepat.

### Tiga tingkat

Banyak perusahaan menawarkan tiga versi (good, better, best). Versi tengah sering jadi pilihan terbanyak, dan versi teratas membuat yang tengah terlihat masuk akal. Ini pengaruh **jangkar** (anchoring), yaitu kecenderungan menilai angka dengan membandingkannya pada angka lain yang dilihat lebih dulu. Pakai untuk menata pilihan yang jujur, bukan untuk membuat versi palsu yang tidak pernah dimaksudkan dijual. Terlalu banyak versi membuat pembeli bingung dan menambah beban produksi serta dukungan.

Contoh global: produsen ponsel menjual model yang sama dengan kapasitas penyimpanan berbeda, dan selisih harganya tidak harus sama dengan selisih biaya. Layanan streaming seperti Netflix menawarkan beberapa paket, termasuk paket dengan iklan di sebagian negara. Susunan dan harganya cek yang terbaru.

Di pabrik lilin, versioning berarti misalnya: kemasan standar, kemasan hadiah, dan edisi dengan warna khusus. Ingat bahwa berbeda dengan software, tiap versi fisik menambah stok, cetakan, dan waktu ganti warna (bab 4 tentang ruang lingkup, dan C02 tentang biaya kerumitan).

### Merancang versi untuk produk fisik

Untuk lilin, latihan versioning yang aman dimulai dari satu resep dasar yang sama. Versi dibedakan pada hal yang murah dibuat tetapi bernilai bagi sebagian pembeli: kemasan, label bertuliskan nama acara, pilihan warna, atau jaminan tanggal kirim. Proses tuang tetap satu, sehingga gangguan produksi kecil.

| Versi | Pembeda | Tambahan biaya per lusin (Rp) | Tambahan harga per lusin (Rp) | Tambahan kontribusi (Rp) |
|---|---|---|---|---|
| Polos | Tanpa label | 0 | 0 | 0 |
| Hadiah | Kotak dan pita | 7.000 | 15.000 | 8.000 |
| Acara | Kotak, label nama, warna pilihan | 14.000 | 28.000 | 14.000 |

Angka di tabel ini ilustrasi terpisah. Sebelum menjalankannya, tanyakan tiga hal. Apakah ada pembeli yang sungguh meminta pembeda itu? Berapa menit tambahan per lusin, dan apakah menit itu tersedia di musim ramai? Berapa sisa stok kemasan khusus yang akan menganggur kalau tidak laku? Versi yang tampak bermargin tinggi bisa rugi kalau waktu merakitnya memakan kapasitas produksi inti.

## 6.6 Bundling

### Kapan paket menguntungkan

**Bundling** adalah menjual dua produk atau lebih sebagai satu paket. **Pure bundling** berarti hanya tersedia paket. **Mixed bundling** berarti bisa beli paket atau satuan.

Contoh (ribu rupiah, ilustrasi). Biaya lilin aroma 20, tatakan 10.

| Pembeli | WTP lilin | WTP tatakan | WTP paket |
|---|---|---|---|
| Ani | 40 | 15 | 55 |
| Budi | 25 | 30 | 55 |

Dijual terpisah, harga terbaik lilin memberi kontribusi 20 (Rp 40 untuk satu pembeli, atau Rp 25 untuk dua pembeli menghasilkan 10, jadi pilih 40). Tatakan: harga 30 memberi 20, harga 15 memberi 10. Total 40. Sebagai paket seharga 55, keduanya membeli dengan kontribusi 2 x (55 - 30) = 50.

Bundling bekerja karena WTP **berlawanan arah**: yang sangat menghargai lilin kurang menghargai tatakan, dan sebaliknya. Penggabungan membuat WTP total lebih seragam sehingga satu harga lebih pas.

Kalau WTP searah, manfaatnya hilang:

| Pembeli | WTP lilin | WTP tatakan | WTP paket |
|---|---|---|---|
| Citra | 40 | 30 | 70 |
| Dedi | 25 | 15 | 40 |

Terpisah: kontribusi lilin 20 dan tatakan 20, total 40. Paket 70: hanya Citra, kontribusi 40. Paket 40: keduanya, kontribusi 20. Tidak lebih baik daripada dijual terpisah.

### Peringatan

- Kalau biaya salah satu komponen lebih tinggi daripada nilai yang diberikan pembeli kepadanya, memaksanya ikut paket membuang sumber daya.
- Untuk barang digital dengan biaya marginal kecil, paket besar lebih sering menguntungkan. Paket aplikasi perkantoran Microsoft contoh yang akrab.
- Mixed bundling biasanya aman untuk memulai: pembeli tetap punya pilihan, dan kamu bisa melihat mana yang laku.
- Memaksa pembeli membeli produk yang tidak diinginkan untuk mendapat produk dominan (**tying**) bisa menjadi masalah hukum persaingan. Cek aturan terbaru.
- Paket hampers juga menyembunyikan margin. Hitung kontribusi tiap komponen, termasuk kotak, pita, tenaga merakit, dan barang rusak.

## 6.7 Tarif Dua Bagian dan Langganan

### Tarif dua bagian

**Two-part tariff** terdiri dari biaya akses dan biaya per pemakaian: biaya bulanan plus per transaksi, keanggotaan plus harga anggota, atau mesin murah dengan isi ulang berulang. Walter Oi membahas versi taman hiburan dalam artikel klasik tentang dilema Disneyland (1971): apakah sebaiknya mahal di tiket masuk atau di wahana?

Logika sederhananya, untuk pembeli yang seragam: pasang biaya per pemakaian dekat biaya marginal supaya pemakaian banyak, lalu ambil nilainya lewat biaya akses. Contoh (ilustrasi): tiap klien Studio Kanvas punya permintaan layanan cetak laporan P = 10 - 0,1 Q (ribu rupiah per laporan), MC = 2. Dengan harga per laporan 2, klien memakai 80 laporan dan surplusnya 0,5 x 8 x 80 = 320 ribu. Biaya akses bisa mendekati Rp 320.000. Kalau pembeli beragam, biaya akses tinggi mengusir pembeli kecil, sehingga biaya akses diturunkan dan harga per pakai dinaikkan.

### Langganan

**Langganan** (subscription) menukar pembayaran sekali besar dengan pembayaran berkala. Bagi penjual, pendapatan lebih terduga. Bagi pembeli, biaya awal lebih ringan. Adobe adalah contoh yang banyak dibahas: sekitar 2013 perusahaan mengalihkan rangkaian kreatifnya dari lisensi sekali beli ke langganan Creative Cloud.

Tiga angka wajib:

- **Margin kontribusi per pelanggan per bulan**.
- **Churn**: persentase pelanggan yang berhenti tiap bulan.
- **Customer acquisition cost (CAC)**: biaya mendapatkan satu pelanggan.

Perkiraan sederhana:

```
Rata-rata umur pelanggan (bulan) = 1 / churn
LTV  = margin kontribusi per bulan / churn
Balik modal CAC (bulan) = CAC / margin kontribusi per bulan
```

**LTV** (lifetime value) adalah perkiraan total kontribusi dari satu pelanggan selama berlangganan. Rumus ini mengabaikan nilai waktu uang (dibahas di C03) dan menganggap churn konstan.

Studio Kanvas (ilustrasi): harga Rp 200.000, biaya variabel Rp 40.000, margin Rp 160.000, CAC Rp 800.000.

| Churn bulanan | Umur rata-rata | LTV (Rp) | LTV dibagi CAC | Balik modal CAC |
|---|---|---|---|---|
| 3% | 33 bulan | 5.333.333 | 6,7 | 5 bulan |
| 5% | 20 bulan | 3.200.000 | 4,0 | 5 bulan |
| 10% | 10 bulan | 1.600.000 | 2,0 | 5 bulan |

Harga sama, hasil sangat berbeda. Menurunkan churn sering lebih berharga daripada menaikkan harga. Perhatikan juga kas: CAC dibayar di depan, kembali pelan-pelan. Langganan yang tumbuh cepat bisa kehabisan kas (C01).

Paket tahunan dengan potongan menukar sebagian harga dengan kepastian dan kas di muka. Uang di muka itu liabilitas sampai layanan diberikan, seperti uang muka pelanggan di C01.

### Freemium

**Freemium** memberi versi gratis dan menjual versi berbayar. Ini masuk akal kalau biaya melayani pengguna gratis kecil, sebagian cukup besar akan naik kelas, atau pengguna gratis mendatangkan pengguna lain. Contoh hitungan (ilustrasi): 1.000 pengguna gratis dengan biaya Rp 3.000 per bulan berarti Rp 3.000.000. Dengan margin pelanggan berbayar Rp 160.000, butuh 19 pelanggan berbayar hanya untuk menutup biaya pengguna gratis.

### Langganan dengan biaya per pemakaian tinggi

Untuk fitur berbasis AI, tiap permintaan punya biaya. Harga flat bisa jebol oleh pemakai berat. Misalkan biaya per permintaan Rp 200 (ilustrasi, harga model berubah cepat, cek yang terbaru) dan langganan Rp 200.000.

| Tipe pemakai | Permintaan per bulan | Biaya (Rp) | Margin (Rp) |
|---|---|---|---|
| Ringan | 200 | 40.000 | 160.000 |
| Sedang | 700 | 140.000 | 60.000 |
| Berat | 2.000 | 400.000 | -200.000 |

Pilihannya: kuota dalam paket dengan biaya tambahan di atasnya, tingkatan paket menurut kuota, atau harga berbasis pemakaian penuh. Apa pun pilihannya, tulis batasnya dengan jelas. Ekonomi biaya inference dibahas lebih dalam di bab 9.

### Menghitung churn dengan jujur

Churn bulanan dihitung dari pelanggan yang berhenti dibagi pelanggan di awal bulan. Misalkan awal bulan ada 80 pelanggan, 4 berhenti, dan 10 baru masuk. Churn = 4 / 80 = 5%, bukan 4 / 86. Pelanggan baru tidak boleh menutupi yang hilang. Dengan jumlah pelanggan kecil, angka bulanan sangat bergejolak: satu klien berhenti dari 20 sudah 5%. Lihat rata-rata beberapa bulan, dan catat alasan tiap klien berhenti. Untuk usaha kecil, catatan alasan itu sering lebih berguna daripada persentasenya.

Perhatikan juga kelompok menurut bulan bergabung (**cohort**). Kalau pelanggan yang masuk lewat promosi berhenti jauh lebih cepat, LTV rata-rata akan menipu, dan promosi yang tampak berhasil bisa merugikan.

## 6.8 Harga dan Perilaku Pembeli

Pembeli tidak selalu menghitung seperti model. Beberapa pola yang sering diamati:

- **Harga acuan**: orang membandingkan dengan harga yang pernah ia bayar. Kenaikan mendadak terasa lebih menyakitkan daripada kenaikan kecil yang dijelaskan.
- **Rasa adil**: kenaikan yang beralasan biaya lebih mudah diterima daripada kenaikan karena pembeli sedang butuh.
- **Harga sebagai sinyal mutu**: untuk barang hadiah, terlalu murah bisa menimbulkan curiga.
- **Kerumitan**: menu yang membingungkan membuat orang menunda membeli.

Efeknya berbeda antar pasar, jadi ujilah, jangan diasumsikan.

### Menaikkan harga dengan baik

Kalau biaya bahan naik, beri tahu pelanggan tetap lebih awal, jelaskan secukupnya, tetapkan tanggal berlaku, hormati pesanan yang sudah disepakati, dan tawarkan pilihan (ukuran atau kemasan lain). Jangan diam-diam mengurangi berat atau mutu tanpa memberi tahu. Informasi berat di kemasan harus sesuai isi.

### Harga di saluran yang berbeda

Usaha kecil sering menjual lewat beberapa saluran sekaligus: langsung di tempat produksi, pesan lewat telepon, reseller, toko titipan, dan marketplace. Tiap saluran punya biaya berbeda. Marketplace memungut potongan dan sering meminta ikut program promosi. Toko titipan mengambil bagian dan membayar belakangan. Besarnya potongan dan syarat program berubah dari waktu ke waktu, jadi cek yang terbaru.

Yang dibandingkan antar saluran bukan harga jualnya, melainkan **kontribusi bersih per unit**. Contoh (ilustrasi terpisah, per lusin):

| Saluran | Harga jual (Rp) | Potongan saluran (Rp) | Kemasan dan kirim tambahan (Rp) | Biaya variabel produk (Rp) | Kontribusi (Rp) |
|---|---|---|---|---|---|
| Ambil di tempat | 60.000 | 0 | 0 | 35.000 | 25.000 |
| Reseller | 52.000 | 0 | 0 | 35.000 | 17.000 |
| Marketplace | 72.000 | 9.000 | 8.000 | 35.000 | 20.000 |
| Titipan toko | 65.000 | 13.000 | 2.000 | 35.000 | 15.000 |

Harga tertinggi ada di marketplace, tetapi kontribusi tertinggi ada di penjualan langsung. Ini tidak berarti saluran lain harus ditutup. Kalau kapasitas longgar, semua saluran dengan kontribusi positif menambah hasil. Kalau kapasitas penuh, dahulukan yang kontribusinya paling besar per jam produksi, sambil menimbang risiko bergantung pada satu saluran.

Perhatikan juga **konflik saluran** (channel conflict): reseller yang melihat kamu menjual lebih murah daripada harga mereka akan berhenti membawa barangmu. Pagar yang biasa dipakai adalah produk atau kemasan khusus per saluran, atau harga eceran milik sendiri yang tidak di bawah harga eceran wajar reseller. Jangan memaksa reseller dengan harga jual tertentu tanpa memeriksa aturannya lebih dulu.

### Harga untuk pesanan khusus dan proyek

Pesanan khusus, baik lilin warna pesanan maupun proyek software, mudah dipasang terlalu murah karena biaya tersembunyinya tidak terlihat: contoh dan revisi, ganti warna, percakapan berulang, dan risiko batal. Susun penawaran dari tiga lapis:

1. **Lantai**: biaya variabel ditambah biaya khusus pesanan itu (percobaan, cetakan, lembur).
2. **Biaya peluang**: kontribusi yang dikorbankan kalau kapasitas itu bisa dipakai untuk hal lain.
3. **Nilai**: apa yang dipertaruhkan pembeli, misalnya acara dengan tanggal yang tidak bisa mundur.

Harga minimum adalah lapis 1 ditambah lapis 2. Ruang di atasnya ditentukan lapis 3 dan alternatif yang dimiliki pembeli. Sertakan syarat tertulis yang sederhana: uang muka, batas revisi, tanggal kunci desain, dan apa yang terjadi kalau dibatalkan. Syarat-syarat itu bagian dari harga. Pembeli yang meminta harga lebih rendah bisa ditawari syarat yang menurunkan biayamu, misalnya warna standar, waktu kirim longgar, atau jumlah lebih besar. Dengan begitu potongan harga punya imbalan, dan pembeli lain punya alasan jelas mengapa harganya berbeda. Teknik menawarnya dibahas di C12.

Contoh (ilustrasi terpisah): pesanan 40 lusin warna khusus. Biaya variabel 40 x 35.000 = Rp 1.400.000, percobaan warna dan pembersihan Rp 300.000, lantai Rp 1.700.000. Kalau jam yang dipakai menggusur 10 lusin penjualan biasa dengan kontribusi Rp 25.000, biaya peluangnya Rp 250.000. Harga minimum Rp 1.950.000, atau Rp 48.750 per lusin. Di musim sepi tanpa penjualan tergusur, lantainya Rp 42.500 per lusin. Angka yang sama untuk pesanan 400 lusin akan berbeda, karena biaya percobaan tersebar dan penjualan yang tergusur mungkin jauh lebih besar.

## 6.9 Eksperimen Harga Kecil yang Aman

### Mengapa bereksperimen

Elastisitas produkmu tidak tertulis di mana pun. Cara mengetahuinya adalah mengamati. Data lama sering menipu karena harga berubah bersamaan dengan musim, stok, atau promosi. Eksperimen kecil yang dirancang baik memberi petunjuk lebih bersih.

### Prinsip aman

1. **Kecil**: satu produk, satu saluran, waktu terbatas.
2. **Bisa dibatalkan**: tidak mengunci kontrak panjang.
3. **Jangan korbankan pelanggan inti**: mulai dari produk atau varian baru, atau pembeli baru.
4. **Jujur**: tidak menampilkan harga coret palsu.
5. **Tetapkan batas berhenti** sebelum mulai.
6. **Izin** pemilik usaha, yaitu ayahmu.

### Lembar rancangan

| Unsur | Contoh isian (ilustrasi) |
|---|---|
| Produk | Paket hampers lilin isi 4, varian baru |
| Saluran | Toko online sendiri |
| Harga A dan B | Rp 85.000 dan Rp 95.000 |
| Cara membagi | Bergantian per minggu, 6 minggu, hindari minggu hari raya |
| Yang diukur | Pengunjung, pesanan, kontribusi per 100 pengunjung, keluhan |
| Hipotesis | Elastisitas sekitar -2: harga naik 11,8% membuat pesanan per pengunjung turun sekitar 24% |
| Batas berhenti | Keluhan serius, atau nol pesanan dua minggu berturut-turut |
| Keputusan | Pakai harga dengan kontribusi per 100 pengunjung tertinggi, lalu uji ulang |

Perhitungan contoh hasil (ilustrasi), biaya variabel paket Rp 50.000:

| Harga (Rp) | Pengunjung | Pesanan | Konversi | Kontribusi per 100 pengunjung (Rp) |
|---|---|---|---|---|
| 85.000 | 600 | 36 | 6,0% | 210.000 |
| 95.000 | 600 | 30 | 5,0% | 225.000 |

Elastisitas titik tengah: perubahan jumlah = (5 - 6) / 5,5 = -18,2%. Perubahan harga = (95 - 85) / 90 = 11,1%. Elastisitas sekitar -1,6. Harga B tampak sedikit lebih baik. Tetapi selisihnya hanya enam pesanan, yang bisa terjadi karena kebetulan. Perlakukan sebagai petunjuk, ulangi dengan data lebih banyak. Cara menilai apakah selisih nyata secara statistik ada di C05.

### Meninjau harga secara berkala

Harga bukan keputusan sekali jadi. Biaya bahan bergerak, pesaing berubah, dan musim berganti. Tetapi mengubah harga setiap minggu juga melelahkan pelanggan. Jalan tengahnya adalah jadwal tinjauan tetap, misalnya tiap tiga bulan dan sebelum musim ramai, ditambah pemicu yang disepakati lebih dulu.

| Pemicu | Contoh ambang (ilustrasi) | Tindakan |
|---|---|---|
| Biaya bahan utama berubah | Naik atau turun lebih dari 8% | Hitung ulang margin kontribusi tiap varian |
| Volume bergeser | Pesanan turun 15% dari periode yang sebanding | Cari sebabnya sebelum mengubah harga |
| Margin menipis | Kontribusi per lusin di bawah batas minimum | Tinjau harga, ukuran, atau proses |
| Kapasitas penuh | Pesanan ditolak berulang | Pertimbangkan harga musim atau pesan-awal |

Di tiap tinjauan, isi satu halaman: harga sekarang, biaya variabel terbaru, kontribusi, volume, apa yang didengar dari pelanggan, keputusan, dan tanggal tinjauan berikutnya. Simpan halaman lama. Setelah setahun kamu punya riwayat harga dan reaksi pembeli, bahan yang jauh lebih berharga untuk memperkirakan elastisitas daripada ingatan.

Halaman itu juga alat delegasi yang baik. Orang lain bisa menyiapkan angkanya, sementara kamu dan ayahmu memutuskan. Pisahkan dua peran itu dengan jelas: siapa yang mengumpulkan data, siapa yang boleh mengusulkan perubahan, dan siapa yang menyetujui. Ketika perubahan sudah disetujui, pastikan daftar harga di semua saluran diperbarui pada hari yang sama dan semua yang melayani pelanggan tahu penjelasannya. Dua harga berbeda untuk barang yang sama karena daftar lama masih beredar adalah cara cepat kehilangan kepercayaan.

## Contoh Terpadu: Menu Harga Pelita Jaya

Dina ingin merapikan harga yang selama ini diputuskan per percakapan. Rancangan awalnya (ilustrasi):

| Segmen | Harga per lusin (Rp) | Pagar pemisah |
|---|---|---|
| Eceran dan hadiah | 65.000 | Kemasan hadiah, tanpa minimum |
| Reseller | 52.000 | Minimum 20 lusin, kemasan polos, bayar di muka atau tempo 14 hari |
| Pesan awal musim ramai | 58.000 | Konfirmasi 8 minggu sebelumnya, uang muka 30% |

Sebelum dipakai, ia memeriksa:

1. Apakah semua harga di atas biaya variabel Rp 35.000 dengan jarak cukup? Ya.
2. Apakah reseller bisa menjual ke pelanggan eceran dengan merusak harga? Kemasan polos mengurangi, tidak menghilangkan.
3. Apakah pelanggan lama yang biasanya membayar Rp 60.000 akan merasa dirugikan? Perlu masa transisi.
4. Apakah kapasitas cukup kalau pesan awal laku? Hitung dengan data produksi ayahnya.
5. Siapa yang boleh memberi pengecualian, dan dicatat di mana?

Poin terakhir sering dilupakan. Tanpa aturan diskon, setiap orang bisa "memberi harga teman" dan menu harga hanya tinggal kertas. Sebagai orang yang terbiasa mendelegasikan, tulis batas wewenang: misalnya karyawan boleh memberi potongan sampai 3%, di atas itu perlu persetujuan.

## Contoh Terpadu Kedua: Paket Langganan Studio Kanvas

Studio Kanvas ingin mengganti harga per percakapan dengan paket tertulis untuk alat pesanannya (ilustrasi terpisah).

| Paket | Harga per bulan (Rp) | Isi | Pembeli sasaran |
|---|---|---|---|
| Dasar | 200.000 | 1 pengguna, laporan standar, 200 ringkasan AI | Usaha rumahan |
| Tim | 600.000 | 8 pengguna, ekspor akuntansi, 1.000 ringkasan AI | Usaha dengan beberapa staf |
| Tambahan kuota | 30.000 per 100 ringkasan | Di atas jatah paket | Pemakai berat |

Pemeriksaannya, dengan biaya Rp 200 per ringkasan:

1. Paket Dasar dengan kuota habis: biaya AI Rp 40.000, margin Rp 160.000 sebelum biaya variabel lain.
2. Paket Tim dengan kuota habis: biaya AI Rp 200.000, margin Rp 400.000 sebelum biaya variabel lain.
3. Kuota tambahan: harga Rp 30.000, biaya Rp 20.000 per 100. Marginnya tipis, tetapi tidak rugi.
4. Kalau biaya model naik 50%, tambahan kuota menjadi impas (biaya Rp 30.000). Maka kontrak perlu memberi ruang meninjau harga dengan pemberitahuan lebih dulu.

Lalu tentukan nasib klien lama. Pilihan yang umum: harga lama dipertahankan selama masa tertentu, lalu dipindahkan dengan pemberitahuan jelas. Hitung berapa klien yang boleh hilang sebelum perubahan ini merugikan, memakai cara volume impas di 6.2. Misalnya margin lama rata-rata Rp 160.000 dan harga dinaikkan Rp 40.000, maka jumlah klien boleh turun sampai 40 / 200 = 20% sebelum total margin lebih kecil daripada sebelumnya. Perhitungan itu belum memasukkan reputasi: klien yang pergi dengan kesal bisa bercerita kepada calon klien lain.

### Kapan tidak mengubah harga

Tidak semua temuan perlu dijawab dengan harga baru. Tahan dulu kalau catatan biayamu masih sangat tidak pasti, kalau musim ramai tinggal hitungan hari dan pesanan sudah disepakati, kalau penurunan penjualan ternyata disebabkan keterlambatan kirim atau mutu yang tidak konsisten, atau kalau tidak ada orang yang sanggup menjalankan aturan barunya. Menu harga yang rumit di atas proses yang belum rapi hanya menambah salah tagih dan perdebatan.

Dalam keadaan seperti itu, langkah yang lebih berguna adalah membereskan sebabnya: ukur susut, seragamkan takaran, catat pesanan di satu tempat, lalu tinjau harga setelah datanya cukup. Sebaliknya, kalau kontribusi sebuah produk negatif, jangan menunggu sempurna. Setiap unit yang terjual memperbesar rugi. Hentikan penawaran baru pada harga itu, hormati pesanan yang sudah dijanjikan, dan jelaskan perubahan kepada pelanggan dengan jujur. Keberanian menunda dan keberanian bertindak sama-sama perlu, dan yang membedakannya adalah angka yang kamu catat, bukan rasa cemas pada hari itu.

## Studi Kasus

### Kasus 1: Adobe beralih ke langganan

Peralihan Adobe ke Creative Cloud menurunkan biaya awal bagi pengguna baru dan memberi perusahaan pendapatan berulang. Sebagian pelanggan lama keberatan karena tidak lagi "memiliki" perangkat lunaknya dan harus terus membayar. Dalam masa transisi, pola pendapatan perusahaan juga berubah karena penjualan besar di muka diganti pembayaran bertahap. Bertahun-tahun kemudian langganan menjadi dasar bisnisnya. Syarat dan harga paket saat ini cek yang terbaru.

Pertanyaan:

1. Pelanggan seperti apa yang diuntungkan dan dirugikan?
2. Mengapa transisi bisa menekan pendapatan jangka pendek?
3. Apa yang harus benar pada produk supaya pelanggan terus membayar tiap bulan?

### Kasus 2: Studio Kanvas dan harga per klien (fiktif)

Studio Kanvas memberi harga berbeda ke tiap klien untuk alat yang sama, berkisar Rp 150.000 sampai Rp 900.000 per bulan, tanpa dasar tertulis. Dua klien saling mengenal dan mengetahui selisihnya.

Pertanyaan: rancang tiga paket dengan pembeda yang bisa dijelaskan, rencana transisi untuk klien lama, dan aturan diskon.

### Kasus 3: Hampers hari raya (fiktif)

Usaha lilin fiktif Cahaya Lestari menjual hampers hari raya seharga Rp 90.000 dengan biaya variabel Rp 55.000, habis dua minggu sebelum hari raya tahun lalu. Tahun ini kapasitas tetap 500 paket. Karyawan mengusulkan harga tetap supaya pelanggan senang. Anak pemilik mengusulkan naik ke Rp 110.000.

Pertimbangkan:

1. Habis lebih awal menunjukkan apa tentang harga tahun lalu?
2. Berapa volume minimal pada Rp 110.000 agar kontribusi sama dengan 500 paket pada Rp 90.000? Margin lama Rp 35.000, sehingga total Rp 17.500.000. Margin baru Rp 55.000, sehingga butuh sekitar 319 paket.
3. Bagaimana harga pesan-awal bisa memberi pelanggan tetap harga lebih baik tanpa mengorbankan margin dari pembeli mendadak?
4. Apa yang kamu lakukan dengan sisa paket kalau permintaan ternyata jauh di bawah dugaan, tanpa membuat pembeli awal merasa dirugikan?

## Kesalahan Umum

**1. Menambah markup pada biaya lalu berhenti berpikir.** Pembeli dan pesaing belum dipertimbangkan.

**2. Memberi diskon tanpa menghitung volume impas.**

**3. Diskon semua unit dengan ambang yang membuat total turun.**

**4. Membuat harga berbeda tanpa pagar**, sehingga semua pembeli pindah ke harga termurah.

**5. Versi murah terlalu lengkap**, sehingga pelanggan besar turun kelas.

**6. Menghitung LTV dari pendapatan, bukan margin**, atau memakai churn yang terlalu optimis.

**7. Harga flat untuk layanan berbiaya per pemakaian tanpa batas.**

**8. Menyimpulkan elastisitas dari satu eksperimen kecil.**

**9. Mengejar laba jangka pendek dengan merusak kepercayaan.**

## Rangkuman

- Biaya memberi lantai, nilai memberi plafon, pesaing memberi konteks.
- Harga tunggal optimal mengikuti P = MC / (1 - 1/|e|). Volume impas membantu saat elastisitas belum diketahui.
- Diskriminasi harga butuh daya pasar, perbedaan WTP, dan pagar terhadap penjualan kembali.
- Versioning membiarkan pembeli memilah diri, dibatasi kendala pemilahan diri.
- Bundling menguntungkan terutama saat WTP antar produk berlawanan.
- Langganan dinilai lewat margin, churn, CAC, dan kas.
- Eksperimen kecil, jujur, dan bisa dibatalkan adalah cara belajar tentang permintaanmu.

## Glosarium

| Istilah | Arti |
|---|---|
| Cost-plus pricing | Harga dari biaya ditambah markup |
| Value-based pricing | Harga berdasarkan nilai bagi pembeli |
| Willingness to pay (WTP) | Harga maksimum yang bersedia dibayar |
| Price discrimination | Harga berbeda yang tidak sepenuhnya karena biaya |
| Arbitrage | Beli murah lalu jual ke segmen mahal |
| Peak-load pricing | Harga berbeda menurut beban atau musim |
| Versioning | Beberapa versi agar pembeli memilah diri |
| Self-selection constraint | Syarat agar tiap tipe memilih versi yang dirancang untuknya |
| Bundling | Menjual beberapa produk sebagai paket |
| Tying | Mewajibkan pembelian produk lain |
| Two-part tariff | Biaya akses ditambah biaya per pemakaian |
| Churn | Persentase pelanggan yang berhenti per periode |
| CAC | Biaya memperoleh satu pelanggan |
| LTV | Perkiraan kontribusi seumur hubungan pelanggan |
| Freemium | Versi gratis dan versi berbayar |

## Soal Latihan

### Soal konsep

**K1.** Jelaskan putaran yang bisa terjadi pada cost-plus pricing saat penjualan turun.

**K2.** Sebutkan tiga syarat diskriminasi harga dan beri contoh ketika salah satunya gagal.

**K3.** Bedakan diskriminasi harga derajat kedua dan ketiga.

**K4.** Mengapa bundling lebih berguna ketika WTP berlawanan arah?

**K5.** Mengapa churn sangat memengaruhi nilai pelanggan langganan?

### Soal hitungan

**H1.** Harga Rp 80.000, biaya variabel Rp 50.000. Hitung volume impas untuk kenaikan harga Rp 8.000 dan penurunan Rp 8.000. Jika MC Rp 50.000 dan elastisitas -3, berapa harga menurut aturan markup?

**H2.** Dua segmen: A dengan P = 100 - 0,2 Q dan B dengan P = 60 - 0,05 Q (ribu rupiah), MC = 20. Tentukan harga, jumlah, dan kontribusi tiap segmen. Bandingkan dengan harga tunggal.

**H3.** Tiga pembeli punya WTP (ribu rupiah) untuk produk X dan Y: P1 = 50 dan 20, P2 = 40 dan 40, P3 = 20 dan 50. Biaya X = 15, Y = 15. Cari kontribusi terbaik bila dijual terpisah, sebagai paket saja, dan mixed bundling.

**H4.** Langganan Rp 300.000, biaya variabel Rp 90.000, churn 6% per bulan, CAC Rp 1.050.000. Hitung LTV, rasio LTV terhadap CAC, dan lama balik modal. Berapa LTV kalau churn turun menjadi 4%?

### Soal kasus

**C1.** Sebuah usaha lilin fiktif memberi diskon 10% sepanjang bulan. Harga Rp 60.000, biaya variabel Rp 35.000, penjualan biasa 1.000 lusin, selama diskon 1.150 lusin. Apakah diskon berhasil? Apa yang perlu diperiksa selain bulan itu?

**C2.** Studio Kanvas menawarkan fitur ringkasan AI "tanpa batas" seharga tambahan Rp 100.000 per bulan. Biaya per ringkasan Rp 250 (ilustrasi). Rata-rata klien memakai 250 ringkasan, tetapi 10% klien memakai 2.000. Dengan 100 klien, hitung margin total dan margin dari kelompok berat, lalu usulkan struktur harga baru.

## Tugas Lapangan: Satu Eksperimen Harga

Ini bagian proyek matkul C04.

1. Pilih satu produk atau varian lilin yang risikonya kecil.
2. Hitung biaya variabelnya bersama ayahmu (lihat C02 kalau sudah dipelajari). Kalau belum yakin, tulis tingkat keyakinan.
3. Tulis hipotesis elastisitas dalam satu kalimat yang bisa terbukti salah, misalnya "kalau harga naik 10%, pesanan turun kurang dari 15%".
4. Isi lembar rancangan di 6.9, termasuk batas berhenti.
5. Hitung volume impas sebelum mulai.
6. Jalankan hanya setelah disetujui. Catat hal lain yang memengaruhi: musim, stok habis, promosi.
7. Tulis satu halaman: apa yang terjadi, seberapa yakin kamu, dan keputusan berikutnya.

Kirim rancangan kepada Claude sebagai dosen **sebelum** dijalankan, lalu kirim hasilnya sesudahnya.

## Bacaan Lanjutan

- Carl Shapiro dan Hal R. Varian, *Information Rules*. Versioning dan bundling barang informasi.
- Robert S. Pindyck dan Daniel L. Rubinfeld, *Microeconomics*. Bab tentang penetapan harga dengan daya pasar.
- Thomas T. Nagle dan Georg Müller, *The Strategy and Tactics of Pricing*. Sisi praktis untuk manajer.

Di bab 7 kamu akan melihat apa yang terjadi ketika pesaing juga menyusun strategi harga: game theory, perang harga, dan komitmen.
