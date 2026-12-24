# Bab 7. Peralatan, Tata Letak, dan Alur Kerja

> OPS1 Proses Produksi dan Dokumentasi Pengetahuan. Bab ini melanjutkan peta proses (bab 4), resep (bab 5), dan SOP (bab 6). Semua angka tentang pabrik lilin di bab ini adalah **angka ilustrasi**.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membuat daftar induk peralatan pabrik kecil beserta fungsi, kondisi, kapasitas, dan siapa yang paham cara merawatnya.
2. Menggambar denah berskala dan menghitung jarak gerak satu batch dengan tabel dari-ke (from-to chart).
3. Menyusun usulan tata letak yang memendekkan gerak tanpa mengorbankan keselamatan dan jalur keluar.
4. Menata stasiun kerja berdasarkan jangkauan tangan, tinggi meja, dan urutan gerak.
5. Membedakan perawatan korektif, preventif, dan berbasis kondisi, lalu menyusun jadwal perawatan alat dasar.
6. Menghitung MTBF, MTTR, availability, dan membandingkan biaya perawatan dengan biaya kerusakan.
7. Menghitung apakah alat yang ada cukup untuk sebuah target produksi.
8. Menangkap pengetahuan ayahmu tentang "kelakuan" alat sebelum hilang.

## Cara Belajar Bab Ini

Bab ini paling baik dipelajari sambil berdiri di pabrik. Bawa meteran, buku catatan, dan ponsel. Sisihkan satu sampai dua minggu. Baca 7.1 sampai 7.4, lalu ukur ruangan dan gambar denah apa adanya. Setelah itu baru baca bagian perawatan dan pasang daftar alatmu sendiri.

Di C07 Operations Management bab 9 kamu sudah mengenal 5S, bentuk-bentuk tata letak, dan spaghetti diagram. Bab ini tidak mengulang dasarnya. Fokus di sini adalah menerapkannya pada pabrik yang kecil dan sudah berjalan, di mana alat-alatnya punya riwayat, dan di mana pemiliknya adalah orang tuamu.

## 7.1 Alat sebagai Bagian dari Pengetahuan Pabrik

Resep yang sama bisa menghasilkan lilin yang berbeda di alat yang berbeda. Panci yang dasarnya tipis memanas tidak merata. Cetakan yang sudah tergores membuat permukaan kusam atau sulit dilepas. Meja yang miring sedikit membuat permukaan lilin ikut miring. Timbangan yang meleset membuat takaran pewarna salah walaupun orangnya teliti.

Karena itu dokumentasi pabrik tidak lengkap kalau hanya berisi resep dan SOP. Ada pengetahuan yang menempel pada alat: "panci yang kiri lebih cepat panas", "cetakan seri lama harus diolesi dulu", "timbangan itu harus dinyalakan beberapa menit sebelum dipakai", "stop kontak dekat pintu jangan dipakai untuk dua alat sekaligus". Kalimat-kalimat seperti ini jarang tertulis. Biasanya baru terucap saat seseorang sudah melakukan kesalahan.

Perlakukan setiap kalimat itu sebagai data. Gunakan teknik observasi dan wawancara dari bab 3: tanyakan saat alatnya sedang dipakai, bukan di meja makan, dan tanyakan "apa yang bikin Bapak tahu alat ini lagi rewel?"

### Tiga pertanyaan untuk setiap alat

1. Kalau alat ini rusak hari ini, produksi apa yang berhenti?
2. Siapa yang tahu cara memakainya dengan benar, dan siapa yang tahu cara memperbaikinya?
3. Kalau harus diganti, barang apa yang harus dicari, dari mana, dan berapa lama datangnya?

Jawaban "hanya Bapak" pada pertanyaan kedua adalah risiko orang kunci (bab 2) yang berwujud benda.

## 7.2 Daftar Induk Peralatan

**Daftar induk peralatan** (equipment register) adalah satu tabel yang memuat semua alat yang memengaruhi produksi, mutu, atau keselamatan. Tidak perlu memasukkan sendok dan kain lap satu per satu. Masukkan yang kalau rusak atau salah akan berdampak.

Contoh untuk Pelita Jaya, usaha fiktif milik Pak Hasan (angka ilustrasi terpisah):

| Kode | Alat | Fungsi | Kapasitas | Kondisi | Kritis | Penanggung jawab |
| --- | --- | --- | --- | --- | --- | --- |
| P-01 | Panci leleh besar | Melelehkan bahan | 20 kg per isi | Baik | A | Pak Hasan |
| P-02 | Panci leleh kecil | Lilin warna dan hias | 5 kg per isi | Dasar mulai penyok | B | Pak Hasan |
| K-01 | Kompor dengan regulator | Sumber panas | 1 panci | Baik | A | Karyawan 1 |
| C-01 | Cetakan batang set 1 | Membentuk lilin | 100 batang | Baik | A | Karyawan 2 |
| C-02 | Cetakan batang set 2 | Membentuk lilin | 100 batang | 6 lubang tergores | B | Karyawan 2 |
| T-01 | Timbangan digital kecil | Menimbang pewarna | Sampai 2 kg | Perlu dicek | A | Dina |
| T-02 | Timbangan duduk | Menimbang parafin | Sampai 50 kg | Baik | B | Dina |
| M-01 | Meja tuang | Tempat cetakan | 2 set | Satu kaki goyang | A | Karyawan 1 |
| R-01 | Rak pendingin | Menyimpan lilin lunak | 600 batang | Baik | C | Karyawan 2 |

### Arti kolom kritis

- **A**: rusak berarti produksi berhenti atau keselamatan terancam.
- **B**: produksi masih jalan tetapi lebih lambat atau mutunya turun.
- **C**: gangguannya kecil atau ada pengganti.

Klasifikasi ini menentukan perhatian. Alat A diperiksa lebih sering dan punya rencana cadangan. Alat C cukup diperbaiki saat rusak. Tidak semua alat layak dirawat dengan intensitas yang sama, dan memaksakannya hanya membuat jadwal perawatan ditinggalkan orang.

### Kapasitas yang benar-benar terpakai

Kapasitas di brosur jarang sama dengan kapasitas di lantai. Panci 20 kg mungkin hanya diisi 16 kg supaya tidak tumpah saat diaduk atau diambil. Set cetakan 100 lubang dengan 6 lubang rusak hanya berkapasitas 94. Tulis kapasitas efektif, yaitu jumlah yang benar-benar dipakai orang di lapangan, dan catat alasannya.

```
Utilisasi alat = waktu alat dipakai / waktu alat tersedia
```

Kalau meja tuang tersedia 480 menit sehari dan terisi cetakan 360 menit, utilisasinya 75%. Utilisasi tinggi tidak selalu baik. Alat yang terisi terus tidak punya celah untuk dibersihkan atau dirawat. Yang perlu dicermati adalah alat di titik sempit (bab 1), karena satu jam hilang di situ adalah satu jam hilang untuk seluruh pabrik.

### Label di badan alat

Tempel kode di setiap alat. Kartu kecil berisi kode, nama, batas pakai, dan tanggal cek terakhir membuat daftar induk hidup di lantai, bukan hanya di laptop. Orang baru bisa mencocokkan SOP yang berkata "pakai P-01" dengan benda yang benar.

## 7.3 Menggambar Denah Apa Adanya

Sebelum memindahkan apa pun, gambar keadaan sekarang. Alatnya sederhana:

1. Ukur panjang dan lebar ruangan dengan meteran.
2. Gambar di kertas berpetak dengan skala, misalnya satu kotak untuk 0,5 meter.
3. Tandai pintu, jendela, sumber air, stop kontak, sumber panas, dan bahan mudah terbakar.
4. Gambar meja, rak, dan alat sesuai ukuran aslinya.
5. Tandai jalur yang dipakai orang berjalan, termasuk jalan pintas yang tidak direncanakan.

Langkah kelima sering paling menarik. Kalau orang selalu memutar lewat belakang rak karena ada karung di jalur utama, itu informasi penting tentang tata letak yang sebenarnya.

Jangan merapikan pabrik sebelum menggambar. Yang ingin kamu lihat adalah hari biasa.

### Stasiun dan titik

Beri nama setiap tempat di mana sesuatu dikerjakan atau disimpan. Untuk pabrik lilin kecil, delapan stasiun biasanya cukup:

- A: gudang bahan
- B: meja timbang
- C: area leleh
- D: meja tuang
- E: rak pendingin
- F: meja rapikan dan periksa
- G: meja kemas
- H: rak barang jadi

Tentukan titik tengah tiap stasiun dengan dua angka, yaitu jarak dari dinding kiri dan jarak dari dinding depan. Dua angka ini cukup untuk menghitung jarak.

## 7.4 Mengukur Jarak Gerak dengan Tabel Dari-Ke

Spaghetti diagram memberi gambaran visual. **Tabel dari-ke** (from-to chart) memberi angka yang bisa dibandingkan antar rancangan. Isinya: untuk setiap pasangan stasiun, berapa kali perpindahan terjadi per batch dan berapa jaraknya.

```
Jarak total per batch = jumlah dari (frekuensi perpindahan x jarak)
Jarak siku-siku = selisih posisi kiri-kanan + selisih posisi depan-belakang
```

Jarak siku-siku (rectilinear) dipakai karena orang berjalan mengitari meja, bukan menembusnya. Kalau jalurmu memang lurus tanpa halangan, pakai jarak lurus. Yang penting metodenya sama untuk rancangan lama dan baru.

### Contoh Pelita Jaya

Ruangan 7 x 5 meter (angka ilustrasi terpisah). Posisi ditulis sebagai (kiri-kanan, depan-belakang) dalam meter.

| Stasiun | Posisi sekarang | Posisi usulan |
| --- | --- | --- |
| A gudang bahan | (0, 0) | (0, 1) |
| B timbang | (7, 0) | (1, 0) |
| C leleh | (1, 5) | (3, 0) |
| D tuang | (6, 5) | (5, 0) |
| E rak pendingin | (2, 1) | (7, 1) |
| F rapikan | (7, 3) | (7, 4) |
| G kemas | (0, 3) | (5, 5) |
| H barang jadi | (7, 5) | (2, 5) |

Frekuensi dihitung dari pengamatan: berapa kali orang berjalan membawa sesuatu di rute itu untuk satu batch.

| Perpindahan | Frekuensi | Jarak sekarang (m) | Total sekarang (m) | Jarak usulan (m) | Total usulan (m) |
| --- | --- | --- | --- | --- | --- |
| A ke B | 4 | 7 | 28 | 2 | 8 |
| B ke C | 5 | 11 | 55 | 2 | 10 |
| C ke D | 8 | 5 | 40 | 2 | 16 |
| D ke E | 10 | 8 | 80 | 3 | 30 |
| E ke F | 10 | 7 | 70 | 3 | 30 |
| F ke G | 6 | 7 | 42 | 3 | 18 |
| G ke H | 4 | 9 | 36 | 3 | 12 |
| F ke C (leleh ulang) | 2 | 8 | 16 | 8 | 16 |
| Jumlah | | | 367 | | 140 |

Penghematannya 227 meter per batch, sekitar 62%. Dengan 3 batch sehari dan 300 hari kerja setahun, selisihnya sekitar 204 kilometer setahun (angka ilustrasi). Angka itu terdengar besar, tetapi ubah ke waktu supaya jujur: dengan kecepatan jalan sekitar 1 meter per detik, 681 meter sehari hanya sekitar 11 menit.

Jadi mengapa tetap penting? Karena sebagian perjalanan itu membawa lilin panas. Rute C ke D yang turun dari 5 meter menjadi 2 meter, delapan kali per batch, berarti jauh lebih sedikit kesempatan tersandung sambil membawa cairan panas. Manfaat keselamatannya lebih besar daripada menitnya.

### Perhatikan rute yang tidak membaik

Rute leleh ulang F ke C tetap 8 meter. Ini contoh trade-off: memendekkan semua rute sekaligus hampir tidak mungkin. Pilih yang frekuensinya tinggi atau risikonya besar. Frekuensi leleh ulang hanya 2, jadi masuk akal dikorbankan. Kalau cacat naik dan leleh ulang menjadi sering, hitung lagi.

## 7.5 Menyusun Usulan: Hubungan Antar Stasiun

Jarak bukan satu-satunya pertimbangan. Ada stasiun yang harus dekat, ada yang sebaiknya jauh. Alat bantunya adalah **diagram hubungan** (relationship chart), yang diambil dari metode perencanaan tata letak sistematis (Systematic Layout Planning) yang dipopulerkan Richard Muther. Versi sederhananya cukup memakai empat huruf:

- **H** (harus dekat)
- **D** (sebaiknya dekat)
- **N** (netral)
- **J** (harus jauh)

| Pasangan | Nilai | Alasan |
| --- | --- | --- |
| Leleh dan tuang | H | Membawa cairan panas harus sependek mungkin |
| Timbang dan leleh | D | Bahan dibawa berulang |
| Tuang dan rak pendingin | D | Frekuensi tinggi |
| Leleh dan kardus kemasan | J | Kardus mudah terbakar |
| Leleh dan penyimpanan bahan bakar cadangan | J | Risiko kebakaran |
| Rapikan dan kemas | D | Menghindari tumpukan barang setengah jadi |
| Timbang pewarna dan area berangin | J | Serbuk atau cairan mudah terganggu |

Aturan urutannya: penuhi semua J dulu, karena itu soal keselamatan. Lalu penuhi H. Baru optimalkan D dengan tabel jarak. Usulan yang jaraknya paling pendek tetapi menaruh kardus di samping kompor harus dibuang tanpa diskusi.

### Aliran satu arah

Sebisa mungkin bahan bergerak satu arah: masuk dari satu sisi, keluar di sisi lain, tanpa saling berpotongan. Pada ruangan kecil bentuk U sering cocok, karena bahan masuk dan barang jadi keluar dari sisi yang berdekatan dengan pintu, sementara satu orang di tengah bisa menjangkau beberapa stasiun. Potongan jalur antara orang yang membawa lilin panas dan orang yang membawa kardus adalah hal pertama yang perlu dihilangkan.

### Jalur keluar

Jalur keluar tidak boleh terhalang dan tidak boleh melewati area leleh. Bayangkan panci terbakar: apakah semua orang masih bisa keluar tanpa mendekati api? Kalau satu-satunya pintu ada di belakang kompor, itu masalah tata letak yang serius dan lebih penting daripada jarak mana pun. Bab 8 membahas prosedur daruratnya.

### Uji dengan selotip

Sebelum mengangkat meja, tandai posisi usulan di lantai dengan selotip, lalu lakukan satu batch pura-pura tanpa panas. Minta ayahmu dan karyawan menjalankannya. Kamu akan menemukan hal yang tidak muncul di kertas: pintu yang membentur meja, stop kontak yang tidak sampai, cahaya yang kurang di meja periksa, atau kebiasaan meletakkan sesuatu yang belum kamu catat.

## 7.6 Menata Stasiun Kerja

Setelah posisi antar stasiun, perhatikan bagian dalam tiap stasiun. Di sinilah tubuh karyawan bekerja delapan jam.

### Zona jangkauan

- **Zona utama**: bisa diambil dengan lengan bawah, siku dekat badan. Taruh barang yang dipakai tiap batang, seperti sumbu dan alat perapi.
- **Zona kedua**: bisa diambil dengan lengan lurus. Taruh barang yang dipakai beberapa kali per batch.
- **Zona luar**: perlu membungkuk, memutar badan, atau melangkah. Taruh barang yang jarang dipakai.

### Tinggi meja

Patokan umum ergonomi: untuk pekerjaan ringan seperti merapikan, permukaan kerja sedikit di bawah siku. Untuk pekerjaan yang butuh tenaga, lebih rendah. Untuk pekerjaan halus seperti memeriksa warna, lebih tinggi agar tidak membungkuk. Karena tinggi badan karyawan berbeda, sediakan penyesuaian sederhana seperti alas meja atau pijakan yang stabil dan tidak licin. Ukur siku orang yang benar-benar bekerja di situ.

### Panci panas dan angkat beban

Menuang dari wadah berat sambil lengan terangkat adalah kombinasi berbahaya. Pertimbangkan wadah tuang yang lebih kecil dengan pegangan yang baik, atau alat bantu yang menopang beban. Mengisi lebih sering dengan beban ringan biasanya lebih aman daripada sekali dengan beban berat, walaupun terlihat kurang efisien. Uji perubahan apa pun bersama orang yang berpengalaman, karena suhu dan kekentalan saat menuang memengaruhi mutu.

### Barang punya alamat

Setiap alat punya tempat tetap yang diberi garis atau label. Ini prinsip Rapi dari 5S (C07 bab 9). Tambahan khusus untuk penerus: foto tiap stasiun dalam keadaan siap kerja, lalu tempel foto itu di stasiunnya. Foto adalah standar yang tidak bisa diperdebatkan.

## 7.7 Alur Kerja: Siapa Bergerak Kapan

Tata letak mengatur tempat. **Alur kerja** (workflow) mengatur urutan dan pembagian orang. Keduanya harus dibaca bersama.

Buat tabel waktu sederhana untuk satu siklus. Contoh dengan dua karyawan (angka ilustrasi terpisah):

| Menit | Karyawan 1 | Karyawan 2 | Alat yang terpakai |
| --- | --- | --- | --- |
| 0 sampai 20 | Siapkan dan timbang bahan | Pasang sumbu di cetakan set 1 | T-01, T-02, C-01 |
| 20 sampai 70 | Awasi pelelehan | Pasang sumbu set 2, siapkan kemasan | P-01, K-01, C-02 |
| 70 sampai 90 | Tuang set 1 | Bantu pegang dan periksa | P-01, C-01 |
| 90 sampai 150 | Bersihkan panci, siapkan warna berikut | Rapikan hasil batch sebelumnya | P-01, meja F |

Perhatikan prinsipnya. Waktu menunggu lilin memadat dipakai untuk pekerjaan lain yang tidak memerlukan pengawasan penuh. Tetapi satu hal tidak boleh dirangkap: **bahan yang sedang dipanaskan tidak boleh ditinggalkan**. Orang yang mengawasi panci hanya boleh mengerjakan hal lain yang tetap di dekatnya dan bisa dihentikan seketika.

### Kebiasaan yang tampak boros

Kadang ayahmu melakukan sesuatu yang di tabel tampak mubazir, misalnya berdiri memandangi panci atau mengetuk cetakan satu per satu. Jangan coret dulu. Tanyakan apa yang sedang ia cari. Bisa jadi itu adalah inspeksi yang belum pernah diberi nama. Kalau memang inspeksi, masukkan ke SOP (bab 6) sebagai langkah resmi dengan kriteria yang bisa diajarkan.

## 7.8 Perawatan Alat Dasar

Alat yang tidak dirawat akan memilih sendiri kapan berhenti, biasanya saat pesanan sedang menumpuk.

### Tiga pendekatan

- **Perawatan korektif** (corrective maintenance): perbaiki setelah rusak. Murah di depan, mahal saat terjadi. Cocok untuk alat kelas C.
- **Perawatan preventif** (preventive maintenance): periksa dan ganti berdasarkan jadwal, sebelum rusak. Cocok untuk alat kelas A.
- **Perawatan berbasis kondisi** (condition-based maintenance): bertindak ketika ada tanda, seperti bunyi, getaran, bocor, atau angka yang menyimpang. Ayahmu kemungkinan sudah melakukannya lewat intuisi.

Pendekatan ketiga adalah harta karun pengetahuan. Tulis tandanya: "nyala kompor berubah warna", "panci berbunyi tidak seperti biasa", "cetakan mulai susah dilepas pada lubang tertentu".

### Daftar periksa per frekuensi

| Frekuensi | Pemeriksaan | Contoh |
| --- | --- | --- |
| Setiap hari sebelum mulai | Kondisi kasat mata | Selang gas, regulator, kabel, termometer, kaki meja, lantai |
| Setiap minggu | Kebersihan dan keausan | Kerak di panci, goresan cetakan, baut rak |
| Setiap bulan | Akurasi dan fungsi | Cek timbangan dengan beban acuan, cek termometer |
| Berkala sesuai aturan atau pemasok | Oleh teknisi | Instalasi listrik, gas, APAR (cek aturan terbaru) |

Untuk kebocoran gas, jangan menguji dengan api. Larutan sabun pada sambungan lazim dipakai, tetapi ikuti petunjuk pemasok dan panggil teknisi kalau ragu.

### Cek timbangan

Timbangan pewarna yang meleset adalah penyebab warna berbeda yang sulit dilacak. Simpan satu beban acuan yang beratnya sudah diketahui. Setiap minggu atau bulan, timbang beban itu dan catat angkanya. Tetapkan batas toleransi, misalnya beban acuan 100 g harus terbaca antara 99 g dan 101 g (angka ilustrasi). Di luar itu, timbangan tidak dipakai untuk pewarna sampai diperiksa. Batas yang tepat tergantung ketelitian yang dibutuhkan resep (bab 5).

### Kartu riwayat alat

Satu lembar per alat kelas A dan B:

| Tanggal | Gejala | Tindakan | Siapa | Biaya | Waktu berhenti |
| --- | --- | --- | --- | --- | --- |
| 12 Januari | Kompor nyala tidak rata | Bersihkan lubang api | Pak Hasan | 0 | 20 menit |
| 3 Februari | Kaki meja goyang | Ganti baut dan penguat | Tukang | Rp 75.000 | 45 menit |

Setelah enam bulan, kartu ini menjawab pertanyaan yang sebelumnya hanya bisa dijawab dengan perasaan: alat mana yang paling sering bermasalah, berapa biayanya, dan apakah sudah waktunya diganti.

### Suku cadang dan kontak

Tulis suku cadang yang cepat habis (seal, selang, baut, sumbu cadangan untuk kompor bila ada) dan nomor teknisi yang biasa dipanggil. Suplier alat masuk ke master data di bab 9.

## 7.9 Mengukur Keandalan

Tiga ukuran sederhana membantu memutuskan.

```
MTBF (mean time between failures) = total waktu operasi / jumlah kerusakan
MTTR (mean time to repair) = total waktu perbaikan / jumlah perbaikan
Availability = MTBF / (MTBF + MTTR)
```

**MTBF** adalah rata-rata waktu operasi antar kerusakan. **MTTR** adalah rata-rata lama memperbaiki. **Availability** adalah porsi waktu alat siap dipakai.

Contoh (angka ilustrasi terpisah): kompor beroperasi 600 jam dalam enam bulan, rusak 4 kali, total waktu perbaikan 12 jam.

- MTBF = 600 / 4 = 150 jam
- MTTR = 12 / 4 = 3 jam
- Availability = 150 / 153 = 98,0%

Availability 98% terdengar bagus. Tetapi 2% itu terasa berbeda kalau tiga dari empat kerusakan terjadi saat minggu pesanan besar. Ukuran rata-rata tidak menggantikan catatan kejadian.

### Membandingkan biaya

Misalkan (angka ilustrasi terpisah) setiap kerusakan kompor memakan biaya perbaikan Rp 150.000 ditambah 3 jam produksi hilang senilai kontribusi Rp 100.000 per jam. Kontribusi adalah penjualan dikurangi biaya variabel (C02). Satu kejadian bernilai Rp 450.000. Empat kejadian per enam bulan berarti Rp 1.800.000.

Usulan perawatan preventif: pemeriksaan bulanan Rp 75.000 ditambah 0,5 jam produksi, yaitu Rp 125.000 per bulan atau Rp 750.000 per enam bulan. Kalau perawatan itu menurunkan kerusakan dari 4 menjadi 1 kali, total biaya menjadi Rp 750.000 + Rp 450.000 = Rp 1.200.000. Hemat Rp 600.000 per enam bulan.

Titik impasnya juga bisa dicari. Perawatan preventif layak kalau mencegah lebih dari 750.000 / 450.000 = 1,67 kejadian per enam bulan. Kalau kamu hanya yakin bisa mencegah satu kejadian, hitungannya rugi, walaupun alasan keselamatan mungkin tetap membuatnya wajib.

Catatan penting: produksi yang "hilang" hanya benar-benar hilang kalau tidak bisa dikejar. Kalau pabrik punya waktu longgar, kerugiannya lebih kecil. Kalau alatnya titik sempit dan pesanan penuh, kerugiannya nyata.

## 7.10 Memutuskan: Perbaiki, Ganti, atau Tambah

Ketika alat mulai bermasalah, godaannya adalah langsung beli baru. Urutan pertanyaan yang lebih sehat:

1. Apakah ini soal alat, cara pakai, atau perawatan?
2. Apakah alat ini titik sempit?
3. Berapa biaya memperbaiki dibandingkan sisa umurnya?
4. Kalau diganti, apakah alat baru butuh resep atau SOP baru?
5. Apa rencana selama masa peralihan?

Pertanyaan keempat sering dilupakan. Cetakan baru dari bahan berbeda bisa mendingin dengan kecepatan berbeda. Panci baru bisa memanas lebih cepat sehingga tanda "siap tuang" versi ayahmu harus dipelajari ulang. Uji satu batch kecil, bandingkan dengan contoh standar, lalu perbarui resep dengan nomor versi baru (bab 5).

## 7.11 Menghitung Kebutuhan Alat untuk Pesanan

Daftar alat dan kapasitas efektif baru berguna penuh kalau dipakai untuk menjawab pertanyaan "cukupkah alat kita untuk pesanan ini?" Hitungannya tidak sulit, asal dilakukan per alat.

Contoh (angka ilustrasi terpisah): Pelita Jaya ingin sanggup menghasilkan 500 batang baik per hari di musim ramai. Berat per batang 200 gram. Cacat sekitar 6%. Satu set cetakan berisi 100 lubang dan bisa dipakai 3 siklus per hari. Panci besar diisi efektif 16 kg dan butuh 50 menit per isi. Hari kerja 480 menit.

```
Batang dituang = 500 / (1 - 0,06) = 531,9, dibulatkan 532
Set cetakan = 532 / (100 x 3) = 1,77, dibulatkan ke atas 2 set
Bahan = 532 x 0,2 kg = 106,4 kg
Isi panci = 106,4 / 16 = 6,65, dibulatkan ke atas 7 kali
Waktu panci = 7 x 50 = 350 menit
```

Dua set cetakan memberi 600 lubang-siklus, jadi cukup. Panci terpakai 350 dari 480 menit, atau sekitar 73%. Di atas kertas keduanya aman.

Tiga hal membuat hitungan ini bisa meleset. Pertama, set kedua Pelita Jaya punya 6 lubang tergores, sehingga kapasitas efektifnya 582, bukan 600. Masih cukup, tetapi ruang cadangannya tinggal 50 batang. Kedua, tiap pergantian warna memakan waktu panci. Dua kali ganti warna dengan 30 menit pembersihan menambah 60 menit, sehingga panci terpakai 410 menit. Ketiga, angka 3 siklus per hari mengandaikan siklus pertama dimulai tepat waktu. Kalau bahan baru siap jam sepuluh, siklus ketiga mungkin tidak terjadi.

Jadi tanyakan selalu: alat mana yang cadangannya paling tipis, dan apa yang terjadi kalau alat itu berhenti dua jam?

### Rencana cadangan untuk alat kelas A

Untuk setiap alat kelas A, tulis satu jawaban yang bisa langsung dijalankan:

| Alat | Kalau berhenti | Cadangan | Siapa memutuskan |
| --- | --- | --- | --- |
| Kompor | Lelehan berhenti | Kompor cadangan yang sudah dicek, hanya di tempat yang aman | Pak Hasan atau Dina |
| Timbangan pewarna | Takaran tidak bisa dipercaya | Timbangan kedua yang lolos cek beban acuan | Dina |
| Meja tuang | Tidak ada tempat rata | Meja cadangan yang sudah diperiksa kerataannya | Karyawan 1 |

Cadangan yang tidak pernah dicek sama saja dengan tidak punya cadangan. Masukkan alat cadangan ke jadwal pemeriksaan bulanan.

## 7.12 Ruang Simpan, Barang Setengah Jadi, dan Utilitas

### Berapa ruang untuk barang setengah jadi

Barang yang sedang menunggu butuh tempat. Perkiraan cepatnya memakai hukum Little (C07 bab 3): jumlah barang dalam proses sama dengan laju aliran dikali waktu tunggu. Kalau 532 batang mengalir dalam 480 menit dan setiap batang menunggu 90 menit untuk memadat (angka ilustrasi), rata-rata ada sekitar 532 / 480 x 90 = 100 batang di rak atau cetakan.

Ini angka rata-rata. Puncaknya lebih tinggi karena lilin datang per set 100 batang. Rak untuk dua atau tiga set lebih masuk akal daripada rak pas 100. Sebaliknya, rak raksasa yang selalu penuh adalah tanda ada tahap setelahnya yang tertinggal.

### Aturan penyimpanan

- Bahan yang sering dipakai disimpan dekat titik pakai, dalam jumlah cukup untuk sekitar satu hari. Persediaan besar tetap di gudang.
- Barang berat di ketinggian antara lutut dan dada, barang ringan di atas.
- Pewarna dan pewangi dalam wadah tertutup, berlabel, dan terpisah dari sumber panas.
- Kardus, kertas, dan plastik kemasan jauh dari area leleh.
- Bahan lama dipakai lebih dulu (first in, first out atau FIFO), terutama kalau mutu berubah karena penyimpanan. Tulis tanggal datang di karung.
- Lilin jadi dijauhkan dari sinar matahari langsung dan sumber panas, karena bentuk dan warnanya bisa berubah.

### Utilitas yang menentukan tata letak

Posisi alat sering terkunci oleh hal yang tidak bergerak: stop kontak, keran, jendela, dan atap. Periksa empat hal ini sebelum menggambar usulan.

- **Listrik.** Hitung alat apa saja yang menyala bersamaan. Hindari sambungan kabel bertumpuk dan kabel melintang di lantai. Penambahan daya atau instalasi dikerjakan teknisi.
- **Air.** Titik air mengalir harus mudah dijangkau untuk pertolongan luka bakar. Tetapi air tidak boleh bisa memercik ke panci lilin.
- **Udara.** Area leleh dan tuang butuh pertukaran udara yang baik, tanpa angin langsung yang mengganggu nyala api atau permukaan lilin.
- **Cahaya.** Meja periksa butuh cahaya cukup dan konsisten. Kalau warna dinilai dengan mata, penilaian di bawah lampu kuning dan di dekat jendela bisa berbeda. Sepakati satu tempat untuk mencocokkan warna.

Poin terakhir sering menjadi pengetahuan tersembunyi. Orang berpengalaman mungkin selalu membawa lilin contoh ke pintu sebelum menyatakan warnanya pas, tanpa pernah menyebutnya sebagai langkah.

## 7.13 Kartu Alat Satu Halaman

SOP (bab 6) menjelaskan cara membuat produk. **Kartu alat** menjelaskan cara memperlakukan satu alat. Buat untuk alat kelas A dulu, satu halaman, ditempel di dekat alatnya.

| Bagian | Contoh isi untuk timbangan pewarna |
| --- | --- |
| Kode dan nama | T-01, timbangan digital kecil |
| Fungsi | Hanya untuk pewarna dan aditif |
| Sebelum dipakai | Letakkan di permukaan rata, jauh dari angin, nolkan dengan wadah |
| Cara pakai | Tambahkan sedikit demi sedikit, baca setelah angka diam |
| Jangan | Melebihi batas 2 kg, menimbang benda panas |
| Cek berkala | Beban acuan tiap Senin, catat di kartu riwayat |
| Tanda bermasalah | Angka berubah sendiri, tidak kembali ke nol |
| Kalau bermasalah | Berhenti pakai untuk pewarna, beri label, lapor Dina |

Uji kartu ini seperti menguji SOP: minta orang yang belum biasa memakai alatnya mengikuti kartu tanpa dibantu. Setiap pertanyaan yang ia ajukan menunjukkan baris yang perlu diperbaiki.

### Menangkap diagnosis dari ahlinya

Saat alat bermasalah, ayahmu mungkin langsung tahu penyebabnya. Momen itu singkat dan berharga. Setelah masalah selesai, tanyakan empat hal dan tulis jawabannya:

1. Apa yang pertama kali Bapak lihat, dengar, atau cium?
2. Kemungkinan apa saja yang Bapak pikirkan?
3. Apa yang Bapak periksa untuk memilih di antaranya?
4. Kapan Bapak akan berhenti mencoba sendiri dan memanggil teknisi?

Susun jawabannya menjadi tabel gejala, kemungkinan penyebab, pemeriksaan, dan tindakan. Setelah belasan kejadian, kamu punya panduan pemecahan masalah yang tidak bisa dibeli di mana pun. Pertanyaan keempat penting untuk keselamatan: orang baru harus tahu batas yang tidak boleh ia lewati, terutama pada gas dan listrik.

## 7.14 Membawa Perubahan ke Pabrik Keluarga

Tata letak yang ada sekarang mungkin disusun ayahmu bertahun-tahun lalu dengan alasan yang masuk akal saat itu. Datang dengan denah baru dan berkata "ini lebih efisien" bisa terdengar seperti "cara Bapak salah".

Cara yang lebih baik:

- Mulai dari keluhan yang sudah ia rasakan sendiri, misalnya pinggang pegal atau pernah hampir menumpahkan panci.
- Tunjukkan tabel jarak sebagai bahan diskusi, bukan vonis.
- Minta ia mencoret usulanmu dan jelaskan mengapa. Coretannya adalah pengetahuan.
- Ubah satu hal dulu, ukur, lalu putuskan bersama.
- Siapkan cara kembali: foto posisi lama, supaya mencoba terasa aman.

Kamu terbiasa membentuk tim. Pakai kemampuan itu: karyawan yang ikut merancang posisi kerjanya akan lebih mau menjaganya.

### Padanan di Studio Kanvas

Prinsip yang sama berlaku di Studio Kanvas, usaha software fiktif. "Peralatannya" adalah laptop, akun layanan, server, dan pipeline rilis. "Perawatannya" adalah pembaruan sistem, rotasi kata sandi, dan uji pemulihan cadangan. "Jarak gerak"-nya adalah jumlah aplikasi yang harus dibuka untuk menyelesaikan satu permintaan. Daftar induk peralatan dengan kolom penanggung jawab dan kondisi sama bergunanya di sana.

## Studi Kasus: Meja Tuang di Sisi yang Salah

Pelita Jaya, usaha fiktif. Dina mengamati tiga batch dan menghitung bahwa memindahkan meja tuang ke dekat area leleh memangkas jarak membawa cairan panas lebih dari setengah. Saat diusulkan, Pak Hasan menolak: "Di situ kena angin dari jendela."

Dina tidak berdebat. Ia bertanya, "Kalau kena angin, apa yang terjadi pada lilinnya?" Pak Hasan menjelaskan bahwa permukaan lilin pernah jadi tidak rata, dan menurutnya itu karena sisi yang kena angin mendingin lebih cepat. Penjelasan ini belum diuji, tetapi masuk akal sebagai dugaan.

Dina lalu menyusun tiga pilihan:

| Pilihan | Jarak C ke D | Risiko angin | Biaya (ilustrasi) | Catatan |
| --- | --- | --- | --- | --- |
| Tetap seperti sekarang | 5 m | Rendah | Rp 0 | Risiko membawa cairan panas tetap tinggi |
| Pindah dekat leleh, jendela dibiarkan | 2 m | Tinggi | Rp 0 | Mutu bisa terganggu |
| Pindah dekat leleh, pasang penahan angin tidak mudah terbakar | 2 m | Perlu diuji | Rp 250.000 | Ventilasi ruangan tidak boleh berkurang |

Mereka sepakat menguji pilihan ketiga: satu batch kecil di posisi baru, dibandingkan dengan satu batch di posisi lama pada hari yang sama. Yang dicatat adalah jumlah cacat permukaan dan komentar Pak Hasan. Kalau hasilnya buruk, meja kembali ke tempat semula berdasarkan foto.

Perhatikan apa yang didapat Dina selain jarak yang lebih pendek: satu pengetahuan baru tentang pengaruh angin, yang sebelumnya hanya ada di kepala Pak Hasan, sekarang tertulis di catatan stasiun tuang.

**Pertanyaan diskusi.** Data apa yang perlu dikumpulkan supaya uji itu meyakinkan? Siapa yang sebaiknya memutuskan hasilnya?

## Pertanyaan yang Sering Muncul

**Ruangannya sempit sekali, apa masih ada yang bisa diubah?** Ada. Mengeluarkan barang yang tidak dipakai dari ruang produksi sering memberi lebih banyak ruang daripada memindahkan meja. Setelah itu, perbaiki posisi barang di dalam stasiun.

**Perlu software untuk menggambar denah?** Tidak. Kertas berpetak cukup. Kalau mau memakai spreadsheet, jadikan satu sel sama dengan 0,5 meter. Yang penting skalanya konsisten.

**Kapan alat lama sebaiknya diganti?** Kalau biaya perbaikan dan gangguannya dalam setahun mendekati biaya alat baru, kalau suku cadangnya sulit didapat, atau kalau alat itu tidak bisa dibuat aman. Alasan terakhir tidak perlu menunggu hitungan.

**Ayah bilang alatnya tidak pernah rusak, jadi tidak perlu dicatat. Bagaimana?** Tanyakan kapan terakhir kali ada yang "disetel", "diakali", atau "dibersihkan supaya jalan lagi". Kerusakan kecil yang sudah biasa diatasi sering tidak dianggap kerusakan, padahal justru itu pengetahuan yang perlu diwariskan.

**Siapa yang mengisi daftar periksa?** Orang yang memakai alatnya. Kamu cukup memeriksa apakah terisi dan menindaklanjuti temuan. Daftar yang dilaporkan tetapi tidak pernah ditanggapi akan berhenti diisi.

**Berapa sering denah perlu diperbarui?** Setiap kali ada alat baru, alat dipindah, atau produk baru yang mengubah alur. Selain itu, tinjau sekali setahun sebelum musim ramai.

## Kesalahan Umum

- **Menata ulang dulu, mengukur belakangan.** Tanpa data awal, kamu tidak tahu apakah perubahan itu membaik.
- **Hanya mengejar jarak pendek.** Menaruh bahan mudah terbakar dekat api demi menghemat dua langkah.
- **Mengabaikan frekuensi.** Memendekkan rute yang dipakai sekali sehari sambil membiarkan rute yang dipakai puluhan kali.
- **Memakai kapasitas brosur.** Rencana produksi meleset karena cetakan rusak dan panci tidak pernah diisi penuh.
- **Membuat jadwal perawatan yang terlalu rumit.** Daftar 40 butir harian tidak akan diisi.
- **Tidak mencatat kerusakan kecil.** Pola baru terlihat dari kejadian yang berulang.
- **Membeli alat baru tanpa menguji pengaruhnya pada resep.**
- **Memperlakukan kebiasaan ayah sebagai pemborosan sebelum memahaminya.**

## Rangkuman

Alat menyimpan sebagian pengetahuan pabrik, jadi dokumentasikan alat bersama resep dan SOP. Daftar induk peralatan memuat fungsi, kapasitas efektif, kondisi, tingkat kekritisan, dan penanggung jawab. Sebelum mengubah tata letak, gambar denah apa adanya dan hitung jarak dengan tabel dari-ke. Penuhi syarat keselamatan dan hubungan "harus jauh" dulu, baru optimalkan jarak. Uji dengan selotip sebelum memindahkan. Di tiap stasiun, taruh barang sesuai zona jangkauan. Perawatan disesuaikan dengan kekritisan alat: preventif untuk yang kritis, korektif untuk yang sepele, dan tanda-tanda dari orang berpengalaman ditulis sebagai dasar perawatan berbasis kondisi. MTBF, MTTR, dan availability membantu memutuskan, tetapi tidak menggantikan catatan kejadian.

## Glosarium

- **Daftar induk peralatan (equipment register)**: tabel semua alat penting beserta datanya.
- **Kapasitas efektif**: jumlah yang benar-benar bisa dipakai di lapangan.
- **Utilisasi**: porsi waktu alat dipakai dari waktu tersedia.
- **Tabel dari-ke (from-to chart)**: tabel frekuensi dan jarak perpindahan antar stasiun.
- **Jarak siku-siku (rectilinear)**: jarak yang dihitung mengikuti sumbu ruangan.
- **Diagram hubungan**: penilaian seberapa dekat atau jauh dua stasiun sebaiknya berada.
- **Systematic Layout Planning**: metode perencanaan tata letak bertahap yang dipopulerkan Richard Muther.
- **Alur kerja**: urutan dan pembagian pekerjaan antar orang.
- **Perawatan preventif**: perawatan terjadwal sebelum rusak.
- **Perawatan korektif**: perbaikan setelah rusak.
- **Perawatan berbasis kondisi**: tindakan berdasarkan tanda keausan atau penyimpangan.
- **MTBF**: rata-rata waktu operasi antar kerusakan.
- **MTTR**: rata-rata waktu perbaikan.
- **FIFO**: bahan yang datang lebih dulu dipakai lebih dulu.
- **Kartu alat**: panduan satu halaman untuk satu alat.
- **Availability**: porsi waktu alat siap dipakai.

## Soal Latihan

### A. Konsep

1. Mengapa dokumentasi alat bagian dari dokumentasi pengetahuan? Beri satu contoh "kelakuan alat".
2. Apa dasar pembagian alat ke kelas A, B, dan C? Apa gunanya?
3. Mengapa kapasitas efektif lebih berguna daripada kapasitas brosur?
4. Jelaskan mengapa hubungan "harus jauh" diproses lebih dulu daripada jarak.
5. Bedakan perawatan korektif, preventif, dan berbasis kondisi. Beri contoh masing-masing.
6. Mengapa utilisasi 100% tidak selalu baik?
7. Mengapa mengganti alat bisa membuat resep harus diperbarui?

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah.

**B1.** Posisi stasiun sekarang: P (0,0), Q (6,0), R (6,4). Posisi usulan: P (0,0), Q (2,0), R (2,2). Frekuensi per batch: P ke Q 5 kali, Q ke R 12 kali, R ke P 3 kali. Hitung jarak siku-siku total sekarang, usulan, dan persentase penghematannya.

**B2.** Dengan hasil B1, pabrik menjalankan 4 batch sehari, 25 hari sebulan, kecepatan jalan 1 meter per detik. Berapa menit dihemat per bulan?

**B3.** Sebuah alat beroperasi 960 jam, rusak 6 kali, total perbaikan 24 jam. Hitung MTBF, MTTR, dan availability.

**B4.** Satu kerusakan panci merugikan Rp 600.000. Perawatan preventif Rp 100.000 per bulan. Dalam setahun saat ini terjadi 5 kerusakan, dan preventif diperkirakan menurunkannya menjadi 2. (a) Apakah layak? (b) Berapa kejadian minimum yang harus dicegah per tahun agar impas?

**B5.** Set cetakan 100 lubang, 8 lubang rusak, dipakai 3 siklus per hari. Berapa kapasitas efektif per hari, dan berapa persen di bawah kapasitas brosur?

**B6.** Target 700 batang baik per hari, cacat 5%, set cetakan 100 lubang dengan 3 siklus per hari, berat 150 g per batang, panci diisi efektif 20 kg selama 45 menit per isi. Hitung jumlah batang dituang, set cetakan yang dibutuhkan, jumlah isi panci, dan waktu panci. Cukupkah satu panci dalam hari kerja 480 menit?

**B7.** Buat diagram hubungan untuk enam stasiun: leleh, tuang, pendinginan, kemas, gudang kardus, dan pintu keluar. Beri nilai H, D, N, atau J untuk minimal enam pasangan beserta alasannya.

### C. Kasus

**C1.** Seorang penerus usaha lilin fiktif menata ulang pabrik pada hari Minggu tanpa memberi tahu siapa pun. Senin pagi karyawan bingung dan ayahnya marah. Jarak hitungan di kertas memang lebih pendek. Jelaskan apa yang salah dan susun cara yang lebih baik dalam lima langkah.

**C2.** Timbangan pewarna di sebuah usaha fiktif tidak pernah dicek. Pelanggan mengeluh warna merah berbeda antar pengiriman. Rancang pemeriksaan sederhana untuk mengetahui apakah timbangan penyebabnya, termasuk apa yang dicatat dan apa tindakannya.

## Tugas Lapangan: Denah, Daftar Alat, dan Satu Uji

Alokasikan satu sampai dua minggu.

1. Ukur ruang produksi dan gambar denah berskala, termasuk sumber panas, bahan mudah terbakar, air, stop kontak, dan pintu keluar.
2. Buat daftar induk peralatan dengan kode, kapasitas efektif, kondisi, kelas, dan penanggung jawab. Isi kolom "siapa yang bisa memperbaiki".
3. Amati minimal dua batch dan isi tabel dari-ke.
4. Wawancarai ayahmu tentang tanda-tanda alat rewel. Tulis minimal lima.
5. Susun satu usulan tata letak dan diskusikan dengan ayahmu dan karyawan. Catat keberatan mereka.
6. Kalau disepakati, uji dengan selotip, lalu satu perubahan nyata. Ukur sebelum dan sesudah.
7. Mulai kartu riwayat untuk alat kelas A.

> Jangan memindahkan kompor, instalasi gas, atau listrik sendiri. Minta orang yang kompeten, dan cek aturan terbaru bila diperlukan.

Kirim denah, tabel dari-ke, dan catatan diskusimu kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Richard Muther dan Lee Hales, *Systematic Layout Planning*.
- Jay Heizer, Barry Render, dan Chuck Munson, *Operations Management*. Bab tentang tata letak dan perawatan.
- Taiichi Ohno, *Toyota Production System*.

Di bab berikutnya kamu akan membahas hal yang sudah beberapa kali muncul di bab ini: keselamatan dan lingkungan kerja.
