# Bab 3. Kapasitas dan Bottleneck

> C07 Operations Management. Lanjutan bab 2. Siapkan peta proses yang sudah kamu buat, catatan waktu pengamatan, kalkulator atau Excel, dan jumlah nyata panci serta cetakan yang dimiliki. Semua angka contoh adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan design capacity, effective capacity, dan output aktual.
2. Menghitung utilisasi dan efisiensi, serta menjelaskan mengapa angka tinggi tidak selalu baik.
3. Menghitung kapasitas tiap sumber daya dan menemukan bottleneck.
4. Menerapkan lima langkah theory of constraints.
5. Memakai Little's Law untuk menghubungkan WIP, throughput, dan flow time.
6. Menilai berapa nilai satu jam di bottleneck dan apakah penambahan kapasitas layak diuji.
7. Menyusun rencana perbaikan bottleneck yang diukur sebelum dan sesudah.

Ukuran keberhasilan bab ini sederhana: ketika ayahmu atau pelanggan bertanya "minggu depan sanggup berapa?", kamu bisa menjawab dengan angka, menyebut apa yang membatasinya, dan menyebut asumsi di balik angka itu.

## Cara Belajar Bab Ini

Bab ini berisi hitungan, tetapi hitungannya hanya perkalian dan pembagian. Yang sulit adalah menentukan sumber daya apa saja yang dipakai dan berapa lama. Kerjakan setiap contoh dengan tangan sekali, lalu buat lembar Excel dengan satu baris per sumber daya. Setelah itu ganti angkanya dengan data pabrikmu.

Alokasikan satu minggu untuk membaca dan berlatih, lalu satu minggu untuk mengamati panci dan cetakan. Kalau kamu memakai bisnis software, sumber dayanya adalah orang, waktu review, atau lingkungan pengujian. Logikanya sama.

Satu peringatan sebelum mulai. Mengejar kapasitas lebih tinggi di dekat bahan panas bisa mendorong orang mengambil jalan pintas. Kapasitas yang dihitung di bab ini selalu kapasitas **dengan cara kerja yang aman**. Kalau sebuah angka hanya bisa dicapai dengan meninggalkan panci tanpa pengawasan atau bekerja terburu-buru, angka itu bukan kapasitas. Pembahasan keselamatan ada di bab 9.

## 3.1 Apa Itu Kapasitas

**Kapasitas** (capacity) adalah jumlah keluaran maksimum yang bisa dihasilkan sebuah sumber daya atau proses dalam satu periode. Definisi ini punya dua bagian yang sering hilang dalam percakapan sehari-hari.

Pertama, kapasitas selalu punya **satuan waktu**. "Panci ini kapasitasnya 8 kilogram" hanyalah ukuran wadah. Kapasitas operasi baru jelas kalau dikatakan berapa kilogram atau berapa batch per hari, karena itu bergantung pada lamanya tiap siklus.

Kedua, kapasitas bergantung pada **apa yang dibuat**. Panci yang sama mungkin menghasilkan lebih banyak batch kalau seharian warna putih, dan lebih sedikit kalau berganti warna empat kali. Cetakan lilin kecil mungkin dingin lebih cepat daripada cetakan lilin besar. Jadi kalimat yang benar adalah "kapasitas untuk campuran produk seperti ini".

### Tiga tingkat kapasitas

| Istilah | Arti | Pertanyaan yang dijawab |
|---|---|---|
| Design capacity | Keluaran maksimum secara rancangan, dalam kondisi ideal | Kalau tidak ada jeda dan gangguan sama sekali, berapa? |
| Effective capacity | Keluaran maksimum yang wajar setelah dikurangi hal yang memang direncanakan: istirahat, bersih-bersih, ganti warna, perawatan | Dengan jadwal kerja nyata, berapa? |
| Actual output | Keluaran baik yang benar-benar dihasilkan | Kemarin jadi berapa? |

Selisih antara design dan effective capacity berasal dari keputusan yang disengaja. Selisih antara effective capacity dan output aktual berasal dari gangguan: listrik padam, bahan habis, cetakan belum dilepas, orang dipanggil mengerjakan hal lain, atau lilin cacat.

Contoh angka ilustrasi terpisah. Sebuah usaha fiktif punya dua set cetakan, masing-masing 100 batang. Satu siklus satu set, dari memasang sumbu sampai lilin dilepas, makan 240 menit. Jam kerja di tempat adalah 480 menit, tetapi setelah istirahat dan bersih-bersih terjadwal tinggal 420 menit. Kemarin jadi 300 batang yang lolos periksa.

```
Design capacity    = 2 set x (480 / 240) siklus x 100 batang = 400 batang per hari
Effective capacity = 2 set x (420 / 240) siklus x 100 batang = 350 batang per hari
Actual output      = 300 batang per hari
```

Angka 1,75 siklus per hari terlihat aneh karena tidak bulat. Artinya, dalam jangka panjang satu set rata-rata menyelesaikan 1,75 siklus per hari, misalnya dengan siklus yang dimulai hari ini dan diselesaikan besok. Kalau di tempatmu satu siklus tidak boleh terpotong hari, kamu harus membulatkan ke bawah menjadi 1 siklus, dan kapasitasnya tinggal 200 batang. Asumsi ini harus ditulis, karena selisihnya besar.

## 3.2 Utilisasi dan Efisiensi

Dua rasio dipakai untuk membandingkan output dengan kapasitas.

```
Utilisasi = output aktual / design capacity
Efisiensi = output aktual / effective capacity
```

Dengan contoh di atas:

```
Utilisasi = 300 / 400 = 75,0%
Efisiensi = 300 / 350 = 85,7%
```

Beberapa buku dan perusahaan memakai istilah **utilisasi** untuk waktu sibuk dibagi waktu tersedia. Itu juga sah, asalkan definisinya ditulis. Untuk satu sumber daya, rumusnya:

```
Utilisasi sumber daya = waktu dipakai / waktu tersedia
```

Kalau panci dipakai 240 menit dari 420 menit, utilisasinya 57,1%.

### Utilisasi tinggi bukan tujuan

Naluri pemilik usaha adalah tidak suka melihat orang atau alat menganggur. Akibatnya setiap sumber daya didorong sibuk terus. Ini keliru karena dua alasan.

Alasan pertama: kalau sumber daya yang bukan pembatas bekerja terus, hasilnya hanya tumpukan. Panci yang melelehkan delapan batch padahal cetakan hanya sanggup menerima tiga setengah batch akan menghasilkan parafin cair yang menunggu, atau harus dibiarkan membeku lalu dipanaskan lagi. Itu memboroskan energi, waktu, dan menambah risiko.

Alasan kedua: kalau sebuah sumber daya hampir 100% sibuk dan kedatangan pekerjaannya tidak teratur, antrean membengkak. Di teori antrean ada model sederhana (satu pelayan, kedatangan dan lama layanan acak dengan pola tertentu) yang menunjukkan bahwa rata-rata waktu menunggu sebanding dengan utilisasi dibagi sisanya.

| Utilisasi | Pengali waktu tunggu, u / (1 - u) | Arti kalau satu pekerjaan makan 1 jam |
|---|---|---|
| 50% | 1 | Menunggu sekitar 1 jam |
| 80% | 4 | Menunggu sekitar 4 jam |
| 90% | 9 | Menunggu sekitar 9 jam |
| 95% | 19 | Menunggu sekitar 19 jam |

Angka tabel ini berlaku untuk model tersebut, bukan untuk semua tempat kerja. Yang perlu kamu bawa pulang adalah bentuknya: mendekati penuh, waktu tunggu naik jauh lebih cepat daripada utilisasinya. Orang yang jadwalnya terisi 95% tidak punya ruang untuk pesanan mendadak, kesalahan, atau pertanyaan karyawan.

### Cadangan kapasitas

Ruang kosong yang disengaja disebut **capacity cushion**.

```
Capacity cushion = 100% - utilisasi rata-rata
```

Usaha dengan permintaan naik turun tajam, misalnya menjelang hari raya tertentu, atau yang menjanjikan pengiriman cepat, butuh cadangan lebih besar. Usaha dengan produk standar dan permintaan stabil bisa lebih ketat. Pilihan ini terhubung dengan strategi di bab 1: kalau kamu menang lewat kecepatan, kamu harus membayar dengan sebagian kapasitas yang sengaja menganggur.

## 3.3 Menghitung Kapasitas Tiap Sumber Daya

Kapasitas proses tidak bisa dibaca dari satu alat. Hitung tiap **sumber daya** (resource) yang dilalui produk: alat, tempat, dan orang.

```
Kapasitas sumber daya = waktu tersedia / waktu yang dipakai per batch
Kapasitas kalau ada beberapa unit = jumlah unit x waktu tersedia / waktu per batch
```

Waktu yang dipakai per batch adalah selama sumber daya itu **tidak bisa dipakai untuk batch lain**. Ini bukan sama dengan waktu kerja orang. Cetakan yang sedang berisi lilin yang mendingin tidak disentuh siapa pun, tetapi tetap terpakai.

### Kembali ke Pelita Jaya

Kita lanjutkan contoh bab 2. Semua angka ilustrasi. Satu batch 100 batang. Waktu bersih 420 menit per hari. Ada satu panci, dua set cetakan, dan tiga orang dengan pembagian seperti di bab 2.

| Sumber daya | Kegiatan yang memakainya | Menit per batch | Jumlah unit |
|---|---|---|---|
| Panci | Lelehkan 40 + campur 8 | 48 | 1 |
| Cetakan | Sumbu 25 + tuang 15 + dingin 180 + lepas 20 | 240 | 2 set |
| Orang A | Timbang 10 + campur 8 + sumbu 25 + tuang 15 | 58 | 1 |
| Orang B | Lepas 20 + rapikan 30 | 50 | 1 |
| Orang C | Periksa 10 + kemas 35 | 45 | 1 |

Perhatikan bahwa menit yang sama bisa membebani dua sumber daya sekaligus. Saat menuang, orang A terpakai dan cetakan juga terpakai. Itu benar, karena kita menghitung tiap sumber daya secara terpisah, bukan menjumlahkan semuanya.

```
Panci    = 420 / 48       = 8,75 batch = 875 batang per hari
Cetakan  = 2 x 420 / 240  = 3,50 batch = 350 batang per hari
Orang A  = 420 / 58       = 7,24 batch = 724 batang per hari
Orang B  = 420 / 50       = 8,40 batch = 840 batang per hari
Orang C  = 420 / 45       = 9,33 batch = 933 batang per hari
```

Kapasitas proses adalah **yang paling kecil**: 350 batang per hari, dibatasi oleh cetakan.

Di bab 2, tabel pembagian kerja menunjukkan tiga orang sanggup memenuhi takt 42 detik, yaitu 600 batang per hari. Sekarang terlihat bahwa janji itu tidak bisa dipenuhi. Orangnya cukup, cetakannya tidak. Seandainya Pak Hasan menambah satu karyawan karena merasa produksi kurang, biaya upah naik dan output tidak berubah.

### Utilisasi saat berjalan di kapasitas proses

Kalau pabrik memproduksi 350 batang atau 3,5 batch per hari:

| Sumber daya | Menit terpakai | Utilisasi |
|---|---|---|
| Panci | 3,5 x 48 = 168 | 40,0% |
| Cetakan (per set) | 1,75 x 240 = 420 | 100,0% |
| Orang A | 3,5 x 58 = 203 | 48,3% |
| Orang B | 3,5 x 50 = 175 | 41,7% |
| Orang C | 3,5 x 45 = 157,5 | 37,5% |

Orang-orang terlihat "santai". Pemilik yang tidak menghitung bisa menyimpulkan karyawannya kurang rajin. Sebenarnya mereka tidak bisa menghasilkan lebih banyak tanpa cetakan kosong. Waktu luang mereka bisa dipakai untuk menyiapkan sumbu, membersihkan cetakan cadangan, mencatat takaran, atau belajar tugas orang lain.

### Asumsi yang disembunyikan angka rata-rata

Hitungan di atas adalah **kapasitas keadaan mantap** (steady state). Ia mengandaikan sumber daya sudah berjalan bergantian dengan mulus. Pada hari pertama setelah libur, cetakan kosong dan panci dingin, sehingga output hari itu lebih sedikit. Ia juga mengandaikan tidak ada cacat, tidak ada ganti warna, dan bahan selalu ada. Perlakukan 350 sebagai batas atas yang perlu diperiksa dengan jadwal jam per jam, bukan sebagai janji ke pelanggan.

Satu jebakan khusus: kalau lilin cacat dilelehkan ulang, ia memakai panci dan cetakan lagi. Dengan cacat 8% di ujung proses, 350 batang dicetak hanya menghasilkan:

```
Output baik = 350 x (1 - 0,08) = 322 batang per hari
```

### Uji dengan jadwal hari pertama

Cara terbaik memeriksa angka kapasitas adalah menyusunnya sebagai jadwal. Contoh angka ilustrasi, dimulai dari cetakan kosong dan panci dingin, dengan urutan seperti jadwal bab 2. Waktu dalam menit sejak mulai.

| Batch | Set cetakan | Leleh dan campur | Tuang | Dingin | Lepas |
|---|---|---|---|---|---|
| 1 | Set 1 | 10 sampai 58 | 58 sampai 73 | 73 sampai 253 | 253 sampai 273 |
| 2 | Set 2 | 58 sampai 106 | 106 sampai 121 | 121 sampai 301 | 301 sampai 321 |
| 3 | Set 1 | 250 sampai 298 | 298 sampai 313 | 313 sampai 493 | Melewati jam kerja |
| 4 | Set 2 | 298 sampai 346 | 346 sampai 361 | 361 sampai 541 | Melewati jam kerja |

Sumbu untuk batch 3 dipasang pada menit 273 sampai 298, segera setelah set 1 kosong. Pada hari pertama ini hanya 200 batang yang dilepas sebelum menit 420. Dua batch lagi masih ada di cetakan. Kalau cetakan berisi boleh ditinggal semalam dengan aman, keduanya dilepas pagi berikutnya, dan rata-rata jangka panjang bisa mendekati 350. Kalau tidak boleh, batch 3 dan 4 tidak boleh dituang, dan kapasitas harian pabrik ini sebenarnya 200 batang.

Selisih 200 dan 350 sangat besar, dan asalnya hanya satu asumsi. Karena itu jangan berhenti di rumus. Tanyakan kepada ayahmu apa yang biasa terjadi pada cetakan menjelang pulang, lalu buat jadwal yang sesuai dengan jawabannya. Sisa bab ini memakai 350 dengan asumsi cetakan berisi boleh ditinggal setelah semua sumber panas dimatikan.

Jadwal juga memperlihatkan hal yang tidak tampak di tabel kapasitas: panci menganggur dari menit 106 sampai 250. Itu bukan pemborosan yang perlu diisi. Di jam itu tidak ada cetakan yang bisa menerima isinya.

### Ganti warna dan setup

**Setup** atau changeover adalah pekerjaan untuk beralih dari satu jenis produk ke jenis lain, misalnya membersihkan sisa warna. Pengaruhnya pada kapasitas bergantung pada sumber daya mana yang terkena.

Contoh angka ilustrasi terpisah. Kalau pembersihan panci makan 20 menit dan terjadi tiga kali sehari, panci kehilangan 60 menit. Sisa 360 menit masih cukup untuk 360 / 48 = 7,5 batch, jauh di atas kebutuhan cetakan. Output tidak berubah.

Sebaliknya, kalau tiap set cetakan harus dibersihkan 15 menit sebanyak dua kali sehari karena ganti warna:

```
Waktu cetakan tersisa = 420 - (2 x 15) = 390 menit
Kapasitas cetakan     = 2 x 390 / 240 = 3,25 batch = 325 batang
```

Hilang 25 batang per hari. Obatnya bisa berupa urutan warna dari muda ke tua, mengelompokkan pesanan sewarna, atau membersihkan di luar waktu cetakan dibutuhkan. Penjadwalan urutan dibahas di bab 8.

### Uji dengan jadwal hari pertama

Cara terbaik memeriksa angka kapasitas adalah menyusunnya sebagai jadwal. Contoh angka ilustrasi, dimulai dari cetakan kosong dan panci dingin, dengan urutan seperti jadwal bab 2. Waktu dalam menit sejak mulai.

| Batch | Set cetakan | Leleh dan campur | Tuang | Dingin | Lepas |
|---|---|---|---|---|---|
| 1 | Set 1 | 10 sampai 58 | 58 sampai 73 | 73 sampai 253 | 253 sampai 273 |
| 2 | Set 2 | 58 sampai 106 | 106 sampai 121 | 121 sampai 301 | 301 sampai 321 |
| 3 | Set 1 | 250 sampai 298 | 298 sampai 313 | 313 sampai 493 | Melewati jam kerja |
| 4 | Set 2 | 298 sampai 346 | 346 sampai 361 | 361 sampai 541 | Melewati jam kerja |

Sumbu untuk batch 3 dipasang pada menit 273 sampai 298, segera setelah set 1 kosong. Pada hari pertama ini hanya 200 batang yang dilepas sebelum menit 420. Dua batch lagi masih ada di cetakan. Kalau cetakan berisi boleh ditinggal semalam dengan aman, keduanya dilepas pagi berikutnya, dan rata-rata jangka panjang bisa mendekati 350. Kalau tidak boleh, batch 3 dan 4 tidak boleh dituang, dan kapasitas harian pabrik ini sebenarnya 200 batang.

Selisih 200 dan 350 sangat besar, dan asalnya hanya satu asumsi. Karena itu jangan berhenti di rumus. Tanyakan kepada ayahmu apa yang biasa terjadi pada cetakan menjelang pulang, lalu buat jadwal yang sesuai dengan jawabannya. Sisa bab ini memakai 350 dengan asumsi cetakan berisi boleh ditinggal setelah semua sumber panas dimatikan.

Jadwal juga memperlihatkan hal yang tidak tampak di tabel kapasitas: panci menganggur dari menit 106 sampai 250. Itu bukan pemborosan yang perlu diisi. Di jam itu tidak ada cetakan yang bisa menerima isinya.

### Ganti warna dan setup

**Setup** atau changeover adalah pekerjaan untuk beralih dari satu jenis produk ke jenis lain, misalnya membersihkan sisa warna. Pengaruhnya pada kapasitas bergantung pada sumber daya mana yang terkena.

Contoh angka ilustrasi terpisah. Kalau pembersihan panci makan 20 menit dan terjadi tiga kali sehari, panci kehilangan 60 menit. Sisa 360 menit masih cukup untuk 360 / 48 = 7,5 batch, jauh di atas kebutuhan cetakan. Output tidak berubah.

Sebaliknya, kalau tiap set cetakan harus dibersihkan 15 menit sebanyak dua kali sehari karena ganti warna:

```
Waktu cetakan tersisa = 420 - (2 x 15) = 390 menit
Kapasitas cetakan     = 2 x 390 / 240 = 3,25 batch = 325 batang
```

Hilang 25 batang per hari. Obatnya bisa berupa urutan warna dari muda ke tua, mengelompokkan pesanan sewarna, atau membersihkan di luar waktu cetakan dibutuhkan. Penjadwalan urutan dibahas di bab 8.

### Uji dengan jadwal hari pertama

Cara terbaik memeriksa angka kapasitas adalah menyusunnya sebagai jadwal. Contoh angka ilustrasi, dimulai dari cetakan kosong dan panci dingin, dengan urutan seperti jadwal bab 2. Waktu dalam menit sejak mulai.

| Batch | Set cetakan | Leleh dan campur | Tuang | Dingin | Lepas |
|---|---|---|---|---|---|
| 1 | Set 1 | 10 sampai 58 | 58 sampai 73 | 73 sampai 253 | 253 sampai 273 |
| 2 | Set 2 | 58 sampai 106 | 106 sampai 121 | 121 sampai 301 | 301 sampai 321 |
| 3 | Set 1 | 250 sampai 298 | 298 sampai 313 | 313 sampai 493 | Melewati jam kerja |
| 4 | Set 2 | 298 sampai 346 | 346 sampai 361 | 361 sampai 541 | Melewati jam kerja |

Sumbu untuk batch 3 dipasang pada menit 273 sampai 298, segera setelah set 1 kosong. Pada hari pertama ini hanya 200 batang yang dilepas sebelum menit 420. Dua batch lagi masih ada di cetakan. Kalau cetakan berisi boleh ditinggal semalam dengan aman, keduanya dilepas pagi berikutnya, dan rata-rata jangka panjang bisa mendekati 350. Kalau tidak boleh, batch 3 dan 4 tidak boleh dituang, dan kapasitas harian pabrik ini sebenarnya 200 batang.

Selisih 200 dan 350 sangat besar, dan asalnya hanya satu asumsi. Karena itu jangan berhenti di rumus. Tanyakan kepada ayahmu apa yang biasa terjadi pada cetakan menjelang pulang, lalu buat jadwal yang sesuai dengan jawabannya. Sisa bab ini memakai 350 dengan asumsi cetakan berisi boleh ditinggal setelah semua sumber panas dimatikan.

Jadwal juga memperlihatkan hal yang tidak tampak di tabel kapasitas: panci menganggur dari menit 106 sampai 250. Itu bukan pemborosan yang perlu diisi. Di jam itu tidak ada cetakan yang bisa menerima isinya.

### Ganti warna dan setup

**Setup** atau changeover adalah pekerjaan untuk beralih dari satu jenis produk ke jenis lain, misalnya membersihkan sisa warna. Pengaruhnya pada kapasitas bergantung pada sumber daya mana yang terkena.

Contoh angka ilustrasi terpisah. Kalau pembersihan panci makan 20 menit dan terjadi tiga kali sehari, panci kehilangan 60 menit. Sisa 360 menit masih cukup untuk 360 / 48 = 7,5 batch, jauh di atas kebutuhan cetakan. Output tidak berubah.

Sebaliknya, kalau tiap set cetakan harus dibersihkan 15 menit sebanyak dua kali sehari karena ganti warna:

```
Waktu cetakan tersisa = 420 - (2 x 15) = 390 menit
Kapasitas cetakan     = 2 x 390 / 240 = 3,25 batch = 325 batang
```

Hilang 25 batang per hari. Obatnya bisa berupa urutan warna dari muda ke tua, mengelompokkan pesanan sewarna, atau membersihkan di luar waktu cetakan dibutuhkan. Penjadwalan urutan dibahas di bab 8.

## 3.4 Bottleneck

**Bottleneck** adalah sumber daya yang kapasitasnya paling kecil dibandingkan kebutuhan, sehingga menentukan output seluruh proses. Namanya diambil dari leher botol: seberapa pun besar botolnya, air keluar selebar lehernya.

Ada satu istilah yang perlu dibedakan. Kalau permintaan 200 batang per hari sedangkan kapasitas cetakan 350, cetakan adalah sumber daya paling ketat di dalam pabrik, tetapi yang membatasi penjualan adalah **pasar**. Menambah cetakan tidak akan menambah uang. Jadi selalu bandingkan kapasitas dengan permintaan.

```
Output proses = nilai terkecil dari (kapasitas bottleneck, permintaan)
```

### Cara menemukan bottleneck di lapangan

Hitungan memberi dugaan. Lantai produksi memberi bukti. Cari tanda berikut.

- Pekerjaan menumpuk **sebelum** sebuah sumber daya. Lelehan menunggu cetakan kosong adalah tanda khas.
- Sumber daya **sesudahnya** sering menunggu kiriman. Orang kemas berdiri menunggu lilin.
- Sumber daya itu hampir tidak pernah berhenti, dan kalau berhenti, semua orang merasakannya.
- Jadwal disusun di sekitarnya, walaupun tidak pernah diucapkan. "Tunggu cetakannya dulu."
- Lembur selalu dipakai untuk hal yang sama.

Tumpukan tidak selalu berarti bottleneck. Di bab 2, lilin menunggu dikemas 240 menit. Padahal orang C sanggup memeriksa dan mengemas 933 batang per hari. Antrean itu berasal dari **kebijakan** (kemas dilakukan sore sekali jalan), bukan dari kurangnya kapasitas. Membedakan keduanya penting, karena obatnya berbeda.

### Jenis pembatas

| Jenis | Contoh | Cara mengenali |
|---|---|---|
| Fisik | Cetakan, panci, luas rak pendingin | Hitungan kapasitas dan tumpukan |
| Orang atau keterampilan | Hanya Pak Hasan yang boleh menentukan warna | Pekerjaan berhenti saat dia pergi |
| Kebijakan | Plastik diambil sekali sehari, pewarna dibeli hanya akhir bulan | Antrean tanpa alat yang penuh |
| Bahan atau pemasok | Parafin telat datang | Alat dan orang menganggur bersama |
| Pasar | Permintaan lebih kecil dari kapasitas | Stok jadi menumpuk, atau produksi dihentikan |
| Modal kerja | Tidak ada kas untuk membeli bahan bagi pesanan besar | Pesanan ditolak atau ditunda walaupun alat kosong |

Pembatas keterampilan sering paling berbahaya di usaha keluarga, karena tidak terlihat di daftar aset. Kalau penentuan takaran hanya bisa dilakukan satu orang, seluruh pabrik berkapasitas sebesar ketersediaan orang itu. Bab 4 membahas cara memindahkan pengetahuannya.

## 3.5 Theory of Constraints

**Theory of constraints** (TOC) adalah cara berpikir yang dipopulerkan Eliyahu Goldratt, terutama lewat novel bisnis *The Goal* yang ditulis bersama Jeff Cox. Gagasan intinya: kinerja sebuah sistem dibatasi oleh sangat sedikit pembatas, sering hanya satu pada satu waktu. Tenaga perbaikan sebaiknya diarahkan ke sana.

Lima langkahnya disebut **five focusing steps**.

1. **Identify**: temukan pembatas sistem.
2. **Exploit**: peras hasil maksimal dari pembatas dengan yang sudah ada, tanpa belanja besar.
3. **Subordinate**: atur semua yang lain supaya melayani keputusan di langkah 2.
4. **Elevate**: kalau masih kurang, tambah kapasitas pembatas.
5. **Ulangi**: kalau pembatas pindah, kembali ke langkah 1. Jangan biarkan kebiasaan lama menjadi pembatas baru.

Urutannya penting. Banyak pemilik usaha langsung melompat ke langkah 4, yaitu membeli alat, padahal alat yang ada masih sering menganggur karena hal sepele.

### Exploit: jangan biarkan pembatas menganggur

Satu jam yang hilang di bottleneck adalah satu jam yang hilang untuk seluruh pabrik. Satu jam yang dihemat di bukan bottleneck sering tidak menghasilkan apa-apa.

Untuk cetakan di Pelita Jaya, pertanyaannya: kapan cetakan terisi udara kosong, atau terisi lilin yang sudah siap dilepas tetapi dibiarkan?

- Lilin sudah cukup dingin, tetapi menunggu karena orang B sedang mengerjakan hal lain. Berikan prioritas: cetakan siap lepas didahulukan daripada merapikan.
- Cetakan kosong menunggu sumbu yang belum dipotong. Potong sumbu sebelumnya, saat orang sedang luang.
- Istirahat jatuh tepat ketika cetakan siap. Atur giliran istirahat.
- Cacat yang baru ketahuan setelah dicetak. Periksa sumbu dan warna **sebelum** menuang, karena setiap batang cacat membuang satu tempat di bottleneck.

Contoh angka ilustrasi terpisah. Kalau sumbu dipotong dan disiapkan lebih dulu sehingga pemasangan turun dari 25 menjadi 15 menit, cetakan terpakai 230 menit per batch.

```
Kapasitas cetakan = 2 x 420 / 230 = 3,65 batch = 365 batang per hari
```

Tambahan sekitar 15 batang per hari tanpa membeli apa pun. Menghemat 10 menit yang sama pada merapikan tidak akan menambah satu batang pun, karena orang B bukan pembatas.

Ada juga gagasan menuang batch terakhir menjelang pulang supaya pendinginan terjadi di luar jam kerja. Secara hitungan ini menarik, karena waktu dingin tidak butuh tenaga. Tetapi ia harus diuji dulu: apakah mutu lilin tetap sama, apakah lilin masih bisa dilepas dengan baik esok harinya, dan apakah semua sumber panas sudah mati dan area aman. Tanyakan kepada ayahmu. Mungkin ada alasan yang belum kamu ketahui mengapa ia tidak dilakukan.

### Subordinate: yang lain mengikuti irama pembatas

Langkah ini paling tidak enak, karena meminta sebagian orang atau alat untuk **sengaja** tidak bekerja penuh. Kalau cetakan hanya sanggup 3,5 batch per hari, panci tidak perlu melelehkan lebih dari itu.

Goldratt menggambarkan pengaturan ini dengan istilah **drum-buffer-rope**.

| Unsur | Arti | Contoh di pabrik lilin |
|---|---|---|
| Drum (genderang) | Irama bottleneck menjadi irama seluruh proses | Jadwal disusun dari jam cetakan siap diisi |
| Buffer (penyangga) | Cadangan kecil di depan bottleneck agar tidak pernah kelaparan | Satu set sumbu siap pasang dan bahan satu batch sudah ditimbang |
| Rope (tali) | Sinyal yang menahan pelepasan bahan sebelum waktunya | Mulai melelehkan hanya sekitar satu jam sebelum cetakan akan kosong |

Mengapa perlu penyangga? Karena proses nyata punya dua sifat: langkah-langkahnya bergantung satu sama lain, dan lama tiap langkah bervariasi. Keterlambatan di hulu menular ke hilir, sedangkan kecepatan yang lebih tidak selalu menular, karena orang hilir hanya bisa mengerjakan apa yang sudah sampai. Tanpa penyangga di depan bottleneck, setiap gangguan kecil di panci menjadi output yang hilang.

Penyangga tidak berarti lelehan panas dibiarkan menunggu lama. Untuk bahan yang berisiko, penyangganya adalah bahan yang sudah ditimbang dan peralatan yang sudah siap, bukan cairan panas.

### Elevate: menambah kapasitas

Setelah exploit dan subordinate dijalankan, baru hitung penambahan. Contoh angka ilustrasi untuk set cetakan:

| Jumlah set | Kapasitas cetakan | Kapasitas proses | Pembatas |
|---|---|---|---|
| 2 | 350 | 350 | Cetakan |
| 3 | 525 | 525 | Cetakan |
| 4 | 700 | 700 | Cetakan |
| 5 | 875 | 724 | Orang A |

Dari 2 ke 3 set, output naik 175 batang. Dari 4 ke 5 set, naik hanya 24 batang, karena orang A sekarang menjadi pembatas. Set kelima hampir tidak berguna kalau pembagian tugas tidak diubah, misalnya dengan memindahkan menimbang ke orang C.

Tabel ini belum memeriksa hal lain yang bisa menjadi pembatas: luas tempat menaruh set tambahan, jarak aman dari sumber panas, daya listrik atau pasokan gas, dan uang untuk bahan. Periksa semuanya sebelum membeli.

### Ulangi: pembatas pindah

Ketika cetakan sudah cukup, pembatas bisa pindah ke orang A, ke pengemasan, atau ke pasar. Aturan lama yang dibuat untuk pembatas lama harus ditinjau. Misalnya kebiasaan "selalu dahulukan lepas cetakan" masuk akal ketika cetakan menjadi pembatas, tetapi bisa mengganggu kalau pembatasnya sudah pindah ke penimbangan.

## 3.6 Berapa Nilai Satu Jam di Bottleneck

Menyebut "cetakan itu penting" kurang menggerakkan. Angka rupiah lebih kuat.

Di TOC ada istilah **throughput** dalam arti uang, yaitu penjualan dikurangi biaya yang benar-benar berubah mengikuti tiap unit, terutama bahan. Di Little's Law nanti, kata throughput berarti jumlah unit per waktu. Perhatikan konteksnya.

Contoh angka ilustrasi terpisah. Setiap batang baik menyumbang Rp 1.500 setelah dikurangi bahan dan biaya variabel lain. Permintaan lebih besar daripada kapasitas. Bottleneck menghasilkan 350 batang dalam 420 menit, atau 50 batang per jam.

```
Nilai satu jam di bottleneck  = 50 batang x Rp 1.500 = Rp 75.000
Nilai 30 menit terbuang per hari, 25 hari kerja
                              = 0,5 jam x 25 x Rp 75.000 = Rp 937.500 per bulan
```

Perhatikan syaratnya: angka ini hanya berlaku kalau tambahan lilin memang laku. Kalau permintaan sudah terpenuhi, nilai jam tambahan mendekati nol.

### Menilai pembelian set cetakan

Lanjutkan contoh. Set ketiga seharga Rp 9.000.000 (angka ilustrasi). Permintaan diperkirakan 450 batang baik per hari, lebih besar dari 350 tetapi lebih kecil dari 525.

```
Tambahan yang bisa dijual   = 450 - 350 = 100 batang per hari
Tambahan margin per bulan   = 100 x Rp 1.500 x 25 = Rp 3.750.000
Balik modal sederhana       = 9.000.000 / 3.750.000 = 2,4 bulan
```

Yang dihitung adalah 100 batang, bukan 175 batang, karena sisa kapasitas tidak ada pembelinya. Hitungan ini kasar: belum memasukkan tambahan upah lembur, energi, stok bahan yang harus dibeli lebih dulu, piutang yang belum cair, dan kemungkinan permintaan tambahan itu hanya musiman. Cara menilai investasi yang lebih lengkap ada di C03, dan peran margin kontribusi ada di C02.

### Memilih produk saat kapasitas terbatas

Kalau beberapa produk berebut bottleneck, bandingkan **margin per menit bottleneck**, bukan margin per unit. Kamu sudah melihatnya di bab 1.10 dengan menit panci sebagai pembatas. Sekarang pembatasnya cetakan.

| Produk (angka ilustrasi terpisah) | Margin per batch | Menit cetakan per batch | Margin per menit cetakan |
|---|---|---|---|
| Lilin putih standar | Rp 150.000 | 240 | Rp 625 |
| Lilin dekorasi besar | Rp 260.000 | 480 | Rp 542 |

Lilin dekorasi memberi margin per batch lebih besar, tetapi mengunci cetakan dua kali lebih lama. Selama permintaan lilin putih cukup dan cetakannya bisa dipakai bergantian, lilin putih lebih menguntungkan per menit. Kalau cetakan kedua produk berbeda jenis, mereka tidak berebut cetakan, dan kamu harus mencari sumber daya apa yang benar-benar mereka bagi. Keputusan juga mempertimbangkan pelanggan dan strategi. C02 bab 8 membahas keputusan kapasitas terbatas lebih lanjut.

## 3.7 Little's Law

Ada satu hubungan sederhana yang menghubungkan tumpukan, kecepatan keluar, dan lama tinggal. Ia dikenal sebagai **Little's Law**, dari John Little yang membuktikannya secara umum pada 1961.

```
L = λ x W

L = rata-rata jumlah unit di dalam sistem (WIP)
λ = rata-rata laju keluar per satuan waktu (throughput)
W = rata-rata lama satu unit berada di dalam sistem (flow time)
```

**WIP** (work in process) adalah barang atau pekerjaan yang sudah dimulai tetapi belum selesai. Lambang λ dibaca "lambda". Dalam bahasa sehari-hari:

```
WIP = throughput x flow time
Flow time = WIP / throughput
Throughput = WIP / flow time
```

### Mengapa masuk akal

Bayangkan antrean kasir. Kalau tiap menit keluar 2 orang dan tiap orang berada di antrean rata-rata 5 menit, maka di antrean rata-rata ada 10 orang. Hubungan ini tidak bergantung pada urutan layanan atau pola kedatangannya.

Syaratnya:

- Yang dipakai adalah **rata-rata** jangka cukup panjang.
- Sistemnya kurang lebih stabil: yang masuk seimbang dengan yang keluar, tumpukan tidak terus membesar.
- Satuan konsisten: kalau laju per jam, waktu juga dalam jam.
- Batas sistemnya sama untuk ketiga angka.

### Contoh 1: mencari lama tanpa stopwatch

Contoh angka ilustrasi terpisah. Dina menghitung di akhir beberapa hari, rata-rata ada 900 batang di pabrik yang belum selesai dikemas. Rata-rata 300 batang selesai per hari kerja.

```
Flow time = 900 / 300 = 3 hari kerja
```

Padahal pendinginan hanya beberapa jam. Tiga hari itu kebanyakan menunggu. Dina mendapat temuan besar hanya dengan menghitung barang, tanpa mengikuti satu batch pun.

### Contoh 2: WIP dari peta bab 2

Flow time as-is di bab 2 adalah 653 menit dan setelah perbaikan kemas menjadi 473 menit. Kalau pabrik menghasilkan 50 batang per jam:

```
WIP sebelum = 50 x (653 / 60) = sekitar 544 batang
WIP sesudah = 50 x (473 / 60) = sekitar 394 batang
```

Sekitar 150 batang lebih sedikit yang berserakan setengah jadi. Itu berarti lebih sedikit rak terpakai, lebih sedikit risiko tergores atau berdebu, dan lebih sedikit bahan yang uangnya tertahan. Laju produksinya tetap, karena pembatasnya tetap cetakan.

### Contoh 3: janji ke pelanggan

Contoh angka ilustrasi terpisah. Sudah ada pesanan antre sebanyak 2.800 batang, dan kapasitas baik 350 batang per hari.

```
Waktu menghabiskan antrean = 2.800 / 350 = 8 hari kerja
```

Pesanan baru yang dikerjakan setelahnya tidak akan selesai lusa, seberapa pun sederhananya. Untuk menjanjikan tanggal, tambahkan waktu produksi pesanan itu sendiri, pengemasan, pengiriman, dan sedikit cadangan.

### Contoh 4: tim software

Contoh angka ilustrasi terpisah. Studio Kanvas rata-rata punya 24 tugas yang sedang berjalan dan menyelesaikan 8 tugas per minggu.

```
Flow time = 24 / 8 = 3 minggu
```

Kalau pekerjaan baru dibatasi sehingga yang berjalan hanya 12 tugas, dan laju selesai tetap 8 per minggu, flow time turun menjadi 1,5 minggu. Tidak ada yang bekerja lebih keras. Mereka hanya berhenti memulai terlalu banyak hal. Gagasan membatasi WIP ini dibahas di bab 10.

Hati-hati dengan arah sebab akibat. Little's Law adalah hubungan antar rata-rata, bukan mesin. Menurunkan WIP terlalu jauh bisa membuat bottleneck kelaparan sehingga throughput ikut turun.

## 3.8 Keputusan Kapasitas Jangka Panjang

Menambah kapasitas biasanya dilakukan dalam lompatan: satu set cetakan, satu panci, satu karyawan, satu ruang. Ada tiga pola waktu.

| Strategi | Cara | Keuntungan | Risiko |
|---|---|---|---|
| Lead (mendahului) | Tambah sebelum permintaan datang | Tidak kehilangan pesanan | Alat menganggur dan kas tertahan kalau perkiraan salah |
| Lag (mengikuti) | Tambah setelah permintaan terbukti | Risiko investasi kecil | Pelanggan pergi karena menunggu |
| Match (menyusul bertahap) | Tambah sedikit demi sedikit | Seimbang | Butuh pemantauan rutin |

Untuk usaha keluarga dengan kas terbatas, mengikuti dengan langkah kecil biasanya lebih aman, ditambah cara sementara menghadapi lonjakan:

- Membuat stok produk standar di bulan sepi (kalau tahan disimpan).
- Lembur terbatas, dengan memperhatikan kelelahan dan keselamatan.
- Menggeser waktu pengiriman dengan kesepakatan pelanggan.
- Menyerahkan sebagian pekerjaan tidak kritis, misalnya pengemasan.
- Menyewa atau meminjam alat.
- Menolak atau menaikkan harga pesanan yang memakan bottleneck terlalu banyak.

Aturan ketenagakerjaan soal jam kerja dan lembur bisa berubah; cek aturan terbaru sebelum menyusun jadwal.

### Permintaan tidak rata

Kalau pesanan menumpuk pada bulan tertentu, rata-rata tahunan menipu. Contoh angka ilustrasi terpisah: kapasitas 350 batang per hari dan 25 hari kerja sebulan, yaitu 8.750 batang. Permintaan sebelas bulan 7.000 batang, satu bulan 14.000 batang. Rata-rata bulanan 7.583 batang, terlihat aman. Kenyataannya di bulan puncak kurang 5.250 batang. Pabrik harus mulai menimbun stok beberapa bulan sebelumnya. Tiap bulan biasa punya sisa 1.750 batang, jadi tiga bulan cukup untuk menimbun 5.250 batang. Itu pun menganggap ada tempat, kas, dan mutu lilin terjaga selama disimpan. Perencanaan seperti ini dibahas di bab 8.

## 3.9 Contoh Perusahaan

### Southwest Airlines dan waktu di darat

Pesawat hanya menghasilkan uang saat terbang membawa penumpang. Southwest Airlines, maskapai Amerika Serikat, lama dikenal karena waktu putar (turnaround) pesawat yang singkat. Penggunaan satu keluarga pesawat, Boeing 737, menyederhanakan pelatihan dan perawatan, dan kru darat bekerja serempak. Pelajarannya sejalan dengan langkah exploit: ketika sumber daya termahal menjadi pembatas, kurangi setiap menit ia berhenti dengan cara mengatur pekerjaan di sekelilingnya.

### Barisan pendaki dalam *The Goal*

Dalam novel Goldratt, tokoh utamanya memimpin rombongan anak pramuka berjalan. Barisan terus memanjang karena ada satu anak yang lambat. Menaruh anak itu di belakang membuat yang di depan makin jauh. Menaruhnya di depan membuat seluruh barisan rapat, dan membagi beban ranselnya membuat semua sampai lebih cepat. Cerita ini fiksi, tetapi memperagakan tiga hal dengan jelas: pembatas menentukan irama, yang lain perlu menyesuaikan, dan bantuan paling berharga diberikan kepada pembatas.

## Contoh Terpandu: Rencana Kapasitas untuk Pesanan Tambahan

Contoh angka ilustrasi terpisah. Sebuah toko meminta tambahan 1.200 batang lilin putih, selesai dalam 6 hari kerja. Pesanan rutin memakai 180 batang per hari. Kapasitas cetak 350 batang per hari dengan cacat 8%.

Langkah 1: hitung kapasitas baik.

```
Kapasitas baik = 350 x 0,92 = 322 batang per hari
```

Langkah 2: kurangi komitmen yang sudah ada.

```
Sisa per hari = 322 - 180 = 142 batang
Sisa 6 hari   = 142 x 6 = 852 batang
```

Langkah 3: bandingkan dengan permintaan.

```
Kekurangan = 1.200 - 852 = 348 batang
```

Langkah 4: susun pilihan dan ujilah masing-masing.

| Pilihan | Tambahan yang didapat | Yang perlu dicek |
|---|---|---|
| Lembur pada bottleneck: perpanjang waktu cetakan 60 menit per hari | 2 x 60 / 240 x 100 x 0,92 x 6 = 276 batang | Kesediaan karyawan, upah lembur, keselamatan |
| Siapkan sumbu lebih dulu (230 menit per batch) | Sekitar 15 x 0,92 x 6 = 83 batang | Waktu siapa yang dipakai menyiapkan |
| Kirim bertahap: 850 batang di hari ke-6, sisanya hari ke-8 | Menggeser kebutuhan | Persetujuan pelanggan |
| Pakai stok jadi yang ada | Sebanyak stok yang lolos periksa | Jumlah dan kondisi fisik |

Dua pilihan pertama bila digabung memberi lebih dari 348 batang secara hitungan kasar, walaupun penjumlahannya tidak persis karena waktu lembur juga dibagi 230 menit. Dina memutuskan tidak langsung berjanji. Ia bertanya kepada toko apakah pengiriman dua tahap bisa diterima, karena itu pilihan yang tidak menambah risiko di tempat kerja. Perhatikan bahwa panci dan orang tidak perlu ditambah sama sekali.

## Studi Kasus: Antrean di Meja Review Studio Kanvas

> Kasus fiktif, angka ilustrasi terpisah.

Studio Kanvas sedang menambah layanan konten berbantuan AI. Sebuah video pendek melewati empat tahap. Tim punya 40 jam kerja per orang per minggu.

| Tahap | Pelaku | Jam kerja per video | Jumlah orang | Jam tersedia untuk tahap ini per minggu |
|---|---|---|---|---|
| Naskah | Penulis | 2 | 1 | 30 |
| Produksi awal berbantuan AI | Editor | 1,5 | 1 | 30 |
| Edit akhir | Editor lain | 3 | 1 | 36 |
| Review dan persetujuan | Pendiri | 1 | 1 | 10 |

```
Naskah      = 30 / 2   = 15 video per minggu
Produksi    = 30 / 1,5 = 20 video per minggu
Edit akhir  = 36 / 3   = 12 video per minggu
Review      = 10 / 1   = 10 video per minggu
```

Bottleneck-nya review oleh pendiri, 10 video per minggu. Setelah membeli alat AI yang mempercepat produksi awal dua kali lipat, kapasitas produksi naik dari 20 menjadi 40 video per minggu. Output tetap 10. Yang berubah hanya tumpukan draf yang menunggu pendiri.

Di meja pendiri rata-rata menunggu 30 video, dan 10 disetujui per minggu. Menurut Little's Law, tiap video menunggu sekitar 3 minggu di tahap itu saja.

Pilihan sesuai urutan TOC:

- Exploit: pendiri hanya memeriksa hal yang butuh dirinya, dengan daftar periksa dan jadwal review tetap, sehingga 1 jam per video turun menjadi 0,5 jam.
- Subordinate: produksi hanya memulai sebanyak yang bisa direview minggu itu.
- Elevate: melatih editor senior untuk menyetujui video rutin.

Kalau review turun menjadi 0,5 jam, kapasitas review menjadi 20 video, dan bottleneck pindah ke edit akhir dengan 12 video per minggu. Output naik dari 10 ke 12, bukan ke 20.

Pertanyaan diskusi: risiko apa yang muncul kalau pemeriksaan mutu dipersingkat, dan bagaimana kamu memantaunya?

## Pertanyaan yang Sering Muncul

**Bagaimana kalau bottleneck berpindah tiap hari?** Itu sering terjadi kalau campuran produk berubah. Hitung kapasitas untuk dua atau tiga campuran yang paling umum. Kalau pembatasnya berbeda, susun jadwal supaya produk yang membebani sumber daya berbeda saling berselang, dan pilih satu sumber daya yang paling sering membatasi sebagai fokus perbaikan.

**Bagaimana kalau tidak ada satu pun yang penuh, tetapi pesanan tetap telat?** Berarti masalahnya bukan kapasitas rata-rata. Periksa keterlambatan bahan, pesanan yang menunggu diteruskan, keputusan yang menunggu satu orang, dan permintaan yang menumpuk di hari tertentu. Peta lead time di bab 2 lebih berguna daripada tabel kapasitas untuk kasus ini.

**Perlukah data berbulan-bulan sebelum menghitung?** Tidak. Hitungan kasar dari tiga batch sudah cukup untuk menunjukkan sumber daya mana yang jauh lebih sempit. Kalau dua sumber daya angkanya berdekatan, atau keputusannya mahal, ukur lebih banyak.

**Apakah karyawan yang tidak di bottleneck boleh dibiarkan menunggu?** Menunggu sesekali wajar. Tetapi siapkan daftar pekerjaan pendukung yang tidak menambah tumpukan: menyiapkan sumbu, merawat alat, membersihkan, mencatat, dan berlatih tugas lain. Jelaskan alasannya, supaya orang tidak merasa harus terlihat sibuk.

## Pertanyaan yang Sering Muncul

**Bagaimana kalau bottleneck berpindah tiap hari?** Itu sering terjadi kalau campuran produk berubah. Hitung kapasitas untuk dua atau tiga campuran yang paling umum. Kalau pembatasnya berbeda, susun jadwal supaya produk yang membebani sumber daya berbeda saling berselang, dan pilih satu sumber daya yang paling sering membatasi sebagai fokus perbaikan.

**Bagaimana kalau tidak ada satu pun yang penuh, tetapi pesanan tetap telat?** Berarti masalahnya bukan kapasitas rata-rata. Periksa keterlambatan bahan, pesanan yang menunggu diteruskan, keputusan yang menunggu satu orang, dan permintaan yang menumpuk di hari tertentu. Peta lead time di bab 2 lebih berguna daripada tabel kapasitas untuk kasus ini.

**Perlukah data berbulan-bulan sebelum menghitung?** Tidak. Hitungan kasar dari tiga batch sudah cukup untuk menunjukkan sumber daya mana yang jauh lebih sempit. Kalau dua sumber daya angkanya berdekatan, atau keputusannya mahal, ukur lebih banyak.

**Apakah karyawan yang tidak di bottleneck boleh dibiarkan menunggu?** Menunggu sesekali wajar. Tetapi siapkan daftar pekerjaan pendukung yang tidak menambah tumpukan: menyiapkan sumbu, merawat alat, membersihkan, mencatat, dan berlatih tugas lain. Jelaskan alasannya, supaya orang tidak merasa harus terlihat sibuk.

## Pertanyaan yang Sering Muncul

**Bagaimana kalau bottleneck berpindah tiap hari?** Itu sering terjadi kalau campuran produk berubah. Hitung kapasitas untuk dua atau tiga campuran yang paling umum. Kalau pembatasnya berbeda, susun jadwal supaya produk yang membebani sumber daya berbeda saling berselang, dan pilih satu sumber daya yang paling sering membatasi sebagai fokus perbaikan.

**Bagaimana kalau tidak ada satu pun yang penuh, tetapi pesanan tetap telat?** Berarti masalahnya bukan kapasitas rata-rata. Periksa keterlambatan bahan, pesanan yang menunggu diteruskan, keputusan yang menunggu satu orang, dan permintaan yang menumpuk di hari tertentu. Peta lead time di bab 2 lebih berguna daripada tabel kapasitas untuk kasus ini.

**Perlukah data berbulan-bulan sebelum menghitung?** Tidak. Hitungan kasar dari tiga batch sudah cukup untuk menunjukkan sumber daya mana yang jauh lebih sempit. Kalau dua sumber daya angkanya berdekatan, atau keputusannya mahal, ukur lebih banyak.

**Apakah karyawan yang tidak di bottleneck boleh dibiarkan menunggu?** Menunggu sesekali wajar. Tetapi siapkan daftar pekerjaan pendukung yang tidak menambah tumpukan: menyiapkan sumbu, merawat alat, membersihkan, mencatat, dan berlatih tugas lain. Jelaskan alasannya, supaya orang tidak merasa harus terlihat sibuk.

## Kesalahan Umum

- **Menyebut kapasitas tanpa satuan waktu atau campuran produk.** "Sanggup 350" harus disertai per apa dan produk apa.
- **Menjumlahkan semua waktu untuk mencari kapasitas.** Hitung tiap sumber daya terpisah, ambil yang terkecil.
- **Menyamakan waktu kerja orang dengan waktu terpakai alat.** Pendinginan tidak butuh orang tetapi mengunci cetakan.
- **Menambah orang atau alat di bukan bottleneck.** Biaya naik, output tetap.
- **Menyangka tumpukan selalu berarti bottleneck.** Bisa jadi kebijakan mengumpulkan pekerjaan.
- **Mengejar semua orang sibuk 100%.** Hasilnya WIP dan antrean.
- **Menghitung manfaat kapasitas tambahan melebihi permintaan.** Lilin yang tidak laku bukan pendapatan.
- **Berjanji berdasarkan kapasitas ideal.** Kurangi cacat, ganti warna, dan komitmen yang sudah ada.
- **Memakai Little's Law dengan satuan campur** atau batas sistem berbeda.
- **Mengorbankan keselamatan demi angka.** Kapasitas yang tidak aman bukan kapasitas.

## Rangkuman

Kapasitas adalah keluaran maksimum per periode untuk campuran produk tertentu. Design capacity adalah kondisi ideal, effective capacity memperhitungkan jeda terencana, dan output aktual adalah yang benar-benar jadi. Kapasitas proses ditentukan sumber daya terkecil, yaitu bottleneck, selama permintaan cukup. Theory of constraints mengarahkan perbaikan dengan lima langkah: temukan, manfaatkan penuh, selaraskan yang lain, tambah, lalu ulangi. Utilisasi tinggi di luar pembatas hanya menambah tumpukan. Little's Law, WIP = throughput x flow time, memberi cara cepat memperkirakan lama dari jumlah barang dan sebaliknya. Nilai penambahan kapasitas hanya sebesar tambahan yang bisa dijual.

## Glosarium

| Istilah | Arti |
|---|---|
| Kapasitas | Keluaran maksimum per periode |
| Design capacity | Kapasitas rancangan dalam kondisi ideal |
| Effective capacity | Kapasitas setelah jeda terencana |
| Utilisasi | Output atau waktu terpakai dibagi kapasitas rancangan atau waktu tersedia |
| Efisiensi | Output aktual dibagi effective capacity |
| Capacity cushion | Cadangan kapasitas yang tidak dipakai |
| Bottleneck | Sumber daya yang membatasi output proses |
| Theory of constraints | Cara memperbaiki sistem dengan berfokus pada pembatas |
| Drum-buffer-rope | Pengaturan irama, penyangga, dan pelepasan bahan di sekitar bottleneck |
| WIP | Pekerjaan yang sudah dimulai tetapi belum selesai |
| Throughput | Laju keluaran; dalam TOC juga berarti penjualan dikurangi biaya variabel murni |
| Little's Law | L = λ x W |
| Steady state | Kondisi berjalan rutin, bukan saat mulai atau berhenti |

## Soal Latihan

### A. Konsep

1. Mengapa kalimat "kapasitas panci kami 8 kilogram" belum menjelaskan kapasitas operasi?
2. Jelaskan beda utilisasi dan efisiensi.
3. Mengapa menghemat waktu di bukan bottleneck sering tidak menambah output?
4. Sebutkan lima focusing steps dan jelaskan mengapa exploit mendahului elevate.
5. Beri contoh pembatas berupa kebijakan dan pembatas berupa keterampilan.
6. Apa fungsi buffer di depan bottleneck, dan mengapa di pabrik lilin buffer tidak boleh sembarang berupa apa saja?
7. Sebutkan syarat memakai Little's Law.
8. Kapan bottleneck sebuah usaha sebenarnya adalah pasar?

### B. Hitungan

**B1.** (angka ilustrasi terpisah) Sebuah pengemas dirancang 500 kotak per hari. Effective capacity 420 kotak. Output aktual 357 kotak. Hitung utilisasi dan efisiensi.

**B2.** (angka ilustrasi terpisah) Waktu tersedia 450 menit. Satu batch 60 batang memakai: panci 30 menit (1 panci), cetakan 150 menit (2 set), orang pertama 45 menit, orang kedua 36 menit. Hitung kapasitas tiap sumber daya dalam batang per hari, tentukan bottleneck, dan utilisasi panci saat proses berjalan di kapasitas.

**B3.** (angka ilustrasi terpisah) Lanjutan B2. Berapa kapasitas proses kalau ditambah satu set cetakan? Kalau ditambah dua set? Apa pembatas pada tiap kasus?

**B4.** (angka ilustrasi terpisah) Rata-rata ada 1.200 batang WIP dan 400 batang selesai per hari. Hitung flow time. Kalau targetnya flow time 1,5 hari dengan laju sama, berapa WIP yang diperbolehkan?

**B5.** (angka ilustrasi terpisah) Margin kontribusi Rp 2.000 per batang. Bottleneck menghasilkan 300 batang dalam 400 menit. Permintaan melebihi kapasitas. Hari kerja 24 per bulan. Berapa nilai kehilangan per bulan kalau bottleneck berhenti 40 menit per hari?

### C. Penerapan dan Kasus

**B6.** (angka ilustrasi terpisah) Alat tambahan seharga Rp 12.000.000 menaikkan kapasitas dari 300 menjadi 450 unit per hari. Permintaan 380 unit per hari. Margin Rp 1.200 per unit, 25 hari kerja. Hitung balik modal sederhana dan sebutkan dua hal yang belum dihitung.

**C1.** "Tambah karyawan saja." Pak Joko, pemilik usaha lilin fiktif, ingin merekrut dua orang karena pesanan sering telat. Pengamatanmu: cetakan selalu penuh, karyawan sering menunggu, dan lilin jadi menumpuk di meja kemas sampai sore. Tulis saranmu: data apa yang dikumpulkan, apa yang dilakukan lebih dulu, dan bagaimana menyampaikannya.

**C2.** Untuk kasus Studio Kanvas, pendiri menolak mendelegasikan review karena takut mutu turun. Rancang uji coba dua minggu yang aman, lengkap dengan ukuran sebelum dan sesudah.

## Tugas Lapangan: Berapa Sanggup Pabrik Kita

> Jangan mengubah cara kerja di dekat panci tanpa persetujuan ayahmu. Tugas ini terutama mengamati dan menghitung.

1. **Daftar semua sumber daya** yang dipakai satu produk utama: panci, set cetakan, rak, meja, dan orang.
2. **Catat lama tiap sumber daya terpakai** per batch, dari minimal tiga batch.
3. **Hitung kapasitas** tiap sumber daya dan tandai yang terkecil.
4. **Buktikan di lapangan** dengan mengamati di mana tumpukan dan penantian terjadi selama dua hari.
5. **Hitung WIP** fisik di akhir lima hari kerja, lalu perkirakan flow time dengan Little's Law.
6. **Pilih satu tindakan exploit** yang murah dan aman. Tulis ukuran sebelum, jalankan satu sampai dua minggu, dan ukur sesudah.
7. **Tulis jawaban satu paragraf** untuk pertanyaan "minggu depan sanggup berapa?", lengkap dengan asumsinya.

Kirim tabel kapasitas, hasil pengukuran, dan asumsi kepada Claude sebagai dosen. Ini bagian perbaikan bottleneck dalam proyek matkul.

## Bacaan Lanjutan

- Eliyahu M. Goldratt dan Jeff Cox, *The Goal*. Novel tentang bottleneck dan lima langkahnya.
- Jay Heizer, Barry Render, dan Chuck Munson, *Operations Management*. Bab perencanaan kapasitas dan antrean.
- Wallace J. Hopp dan Mark L. Spearman, *Factory Physics*. Pembahasan mendalam Little's Law dan variabilitas, lebih teknis.
- Gene Kim, Kevin Behr, dan George Spafford, *The Phoenix Project*. Bottleneck dan WIP di dunia IT.

Di bab 4 kita menangani pembatas yang tidak terlihat di tabel mana pun: pengetahuan yang hanya ada di kepala satu orang.
