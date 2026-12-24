# Bab 4. Pilihan Teknologi

> OPS4 Otomatisasi, Biaya Pabrik, dan Skala Produksi. Bab ini membahas alat: apa yang dikerjakannya, di mana batasnya, dan bagaimana memilihnya. Siapkan kalkulator, timbangan, termometer, dan catatan proses dari bab 3.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan empat kelompok teknologi untuk pabrik kecil: alat bantu mekanis, pemanas terkontrol, alat takar, dan sensor sederhana.
2. Merancang atau memilih alat bantu yang membuat kesalahan sulit terjadi.
3. Memperkirakan energi dan waktu pemanasan satu batch secara kasar.
4. Menjelaskan cara kerja kendali suhu dan mengapa pengaman harus terpisah darinya.
5. Membedakan takar berdasarkan berat dan volume, serta memilih timbangan sesuai toleransi.
6. Membaca spesifikasi sensor dan alat tanpa tertipu angka yang terlihat teliti.
7. Menulis lembar kebutuhan dan uji terima sebelum membeli atau merakit.

Kalau di akhir bab kamu bisa memberi selembar kebutuhan kepada teknisi atau penjual dan berkata, "Ini yang harus bisa dilakukan alatnya, ini cara kami mengujinya, dan ini yang harus terjadi kalau ia rusak," tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Siapkan satu sampai dua minggu. Baca 4.1 sampai 4.3, lalu lihat pabrik (atau foto dan catatannya) dan tandai tempat yang cocok untuk alat bantu. Bagian 4.4 sampai 4.7 lebih teknis. Sebagai orang sistem informasi, bagian sensor mungkin terasa akrab, tetapi jangan biarkan itu membuatmu meremehkan sisi listrik dan panas.

> **Peringatan keselamatan.** Bab ini untuk memahami dan memilih, bukan panduan instalasi. Pemanas, kabel daya, dan apa pun yang berdekatan dengan lilin panas harus dikerjakan oleh teknisi yang kompeten. Lilin yang terlalu panas bisa mengeluarkan uap yang mudah terbakar. Api dari lilin cair **tidak boleh disiram air**. Baca lagi OPS1 bab 8 sebelum mengubah apa pun di area leleh.

Model, merek, dan harga alat berubah cepat. Bab ini sengaja tidak menyebutnya sebagai kepastian. Untuk setiap rencana beli, **cek yang terbaru** ke pemasok, dan cek aturan terbaru untuk listrik serta keselamatan kerja.

## 4.1 Peta Pilihan Teknologi

Di bab 3 kamu sudah punya tingkat otomatisasi. Sekarang petakan alat ke tingkat itu.

| Kelompok | Tingkat umum | Menjawab masalah | Contoh |
|---|---|---|---|
| Alat bantu mekanis | 1 sampai 2 | Gerakan sulit, posisi tidak tepat, tumpah | Jig sumbu, keran tuang, troli |
| Pemanas terkontrol | 3 | Suhu tidak stabil, operator terikat di panci | Panci berlapis air dengan termostat |
| Takar otomatis atau semi | 1 sampai 4 | Takaran tidak konsisten, kelebihan isi | Timbangan, pengisi piston |
| Sensor sederhana | Informasi dan peringatan | Tidak tahu apa yang terjadi | Termometer, penghitung, alarm |

Prinsip memilih di bab ini ada tiga.

1. **Mulai dari yang paling sederhana yang menyelesaikan masalah.** Alat tanpa listrik tidak bisa korsleting.
2. **Pilih yang bisa dipahami orang yang memakainya.** Kalau hanya kamu yang mengerti, alat itu menjadi ketergantungan orang kunci yang baru.
3. **Rancang untuk saat rusak.** Tanyakan apa yang terjadi kalau listrik mati, sensor lepas, atau komponen macet.

## 4.2 Alat Bantu Mekanis

Alat bantu mekanis adalah perkakas yang menahan, memandu, atau mempermudah gerakan. Ia biasanya murah, tidak perlu listrik, mudah diperbaiki, dan sering memberi hasil paling cepat.

### Jig dan fixture

**Jig** dan **fixture** adalah perkakas yang menjaga posisi benda kerja atau alat supaya hasilnya sama. Contoh di pabrik lilin:

- **Bilah penahan sumbu**: batang berlubang atau berceruk yang menahan beberapa sumbu tepat di tengah cetakan sekaligus.
- **Rak cetakan**: beberapa cetakan tersusun dalam satu rak sehingga bisa dipindahkan dan dituang berurutan.
- **Pembatas potong**: penghalang pada jarak tetap sehingga panjang sisa sumbu selalu sama.
- **Pelat centang berat**: tanda batas di timbangan untuk berat minimum dan maksimum, sehingga tidak perlu membaca angka satu per satu.
- **Cetakan label**: penahan supaya label menempel pada posisi yang sama.

### Poka-yoke: membuat salah jadi sulit

Shigeo Shingo mempopulerkan istilah **poka-yoke**, yaitu rancangan yang mencegah kesalahan atau membuatnya langsung terlihat. Bandingkan dua pendekatan:

| Mengandalkan ingatan | Poka-yoke |
|---|---|
| "Ingat, pewarna merah jangan tertukar dengan marun" | Wadah, sendok, dan kartu resep tiap warna diberi kode dan bentuk berbeda |
| "Periksa apakah semua cetakan sudah ada sumbunya" | Bilah hanya bisa turun kalau tiap posisi terisi |
| "Jangan lupa timbang wadah kosong" | Timbangan selalu ditara dengan wadah standar yang beratnya tertulis |

Instruksi "harus teliti" tidak mengubah apa pun. Rancangan mengubah perilaku tanpa menuntut perhatian terus-menerus.

### Memindahkan dan menuang

Banyak kerja fisik dan risiko ada pada pemindahan cairan panas dengan gayung. Pilihannya:

- **Panci dengan keran bawah**: cairan mengalir karena gravitasi, tidak perlu diangkat. Keran harus tahan suhu, mudah dibersihkan, tidak mudah terbuka tak sengaja, dan tidak membeku tersumbat.
- **Panci jungkit**: panci bertumpu pada poros sehingga bisa dituang dengan terkendali.
- **Troli dengan permukaan bertepi**: memindahkan rak cetakan tanpa mengangkatnya, dengan tepi penahan tumpahan.
- **Meja setinggi yang pas**: mengurangi membungkuk. Tinggi ideal disesuaikan dengan orang yang memakai.

Perhatikan bahwa keran dan panci jungkit mengubah risiko, bukan menghapusnya. Keran yang bocor atau panci yang tidak terkunci adalah bahaya baru. Uji dengan air dingin lebih dulu.

### Berapa nilai keran tuang?

Contoh angka ilustrasi terpisah. Dengan gayung, rata-rata tiap lilin terisi 2 gram lebih banyak dari target. Dengan keran dan pelat berat, rata-rata kelebihan 0,5 gram. Volume 76.800 batang per tahun, nilai campuran Rp 25.000 per kg.

```
Kelebihan dengan gayung = 76.800 x 2 g     = 153,6 kg
Kelebihan dengan keran  = 76.800 x 0,5 g   = 38,4 kg
Selisih                 = 115,2 kg per tahun
Nilai                   = 115,2 x Rp 25.000 = Rp 2.880.000 per tahun
```

Kelebihan isi (giveaway) sering luput karena tidak terlihat sebagai biaya. Tetapi ukur dulu. Kalau cetakan yang menentukan volume (cetakan padat penuh), kelebihan isi mungkin tidak terjadi seperti ini. Hitungan ini paling relevan untuk lilin yang dituang ke dalam wadah dan dijual berdasarkan berat isi.

### Mengutamakan buatan lokal

Jig sederhana bisa dibuat tukang kayu atau bengkel las setempat. Buat prototipe dari bahan murah lebih dulu, uji dengan operator, baru buat versi yang awet. Pastikan bahan yang dekat panas tidak mudah terbakar dan tidak bereaksi dengan lilin.

## 4.3 Dasar Panas: Berapa Energi untuk Satu Batch

Sebelum memilih pemanas, perkirakan kebutuhan panasnya. Ada dua bagian:

- **Panas sensibel**: menaikkan suhu bahan.
- **Panas laten**: mengubah padat menjadi cair pada suhu leleh.

```
Q = m x c x (T akhir - T awal) + m x L
```

m adalah massa, c adalah kalor jenis, dan L adalah kalor laten leleh. Nilai c dan L bergantung pada jenis lilin, jadi ambil dari lembar data bahan. Untuk ilustrasi, pakai c = 2,5 kJ per kg per derajat dan L = 200 kJ per kg. Nilai ini hanya pendekatan.

Contoh angka ilustrasi terpisah: 20 kg campuran, suhu awal 30 derajat, suhu akhir 80 derajat.

```
Panas sensibel = 20 x 2,5 x 50 = 2.500 kJ
Panas laten    = 20 x 200      = 4.000 kJ
Q total        = 6.500 kJ      = sekitar 1,81 kWh
```

Pemanas 3 kW dengan efisiensi 60% (sisanya hilang ke udara dan panci):

```
Daya efektif = 3 x 0,60 = 1,8 kW
Waktu        = 1,81 kWh / 1,8 kW = sekitar 60 menit
Listrik dipakai = 1,81 / 0,60 = sekitar 3,01 kWh
```

Dengan tarif ilustrasi Rp 1.500 per kWh, energi per batch sekitar Rp 4.500. Cek tarif yang berlaku.

Apa gunanya hitungan ini?

- Kalau penjual mengklaim pemanas 1 kW bisa melelehkan 20 kg dalam 15 menit, kamu tahu klaim itu tidak masuk akal.
- Kamu bisa menilai apakah daya listrik bangunan cukup (minta teknisi memeriksa).
- Kamu melihat bahwa sebagian besar panas di sini untuk melelehkan, dan bahwa menutup panci serta mengisolasi dinding mengurangi panas yang hilang.

Ukur waktu pemanasan nyata di pabrik. Selisih antara hitungan dan kenyataan memberi petunjuk efisiensi.

## 4.4 Pemanas Terkontrol

### Cara memanaskan

| Cara | Kelebihan | Kekurangan atau risiko |
|---|---|---|
| Api langsung di bawah panci | Murah, cepat | Panas tidak merata, titik sangat panas, api terbuka dekat uap |
| Penangas air (panci ganda) | Suhu lilin dibatasi sekitar titik didih air selama air masih ada | Lambat, air bisa habis, suhu maksimum terbatas |
| Jaket minyak atau pemanas berjaket | Merata, bisa suhu lebih tinggi | Lebih mahal, minyak perlu dirawat |
| Elemen listrik dengan termostat | Mudah dikendalikan, tanpa api terbuka | Perlu instalasi benar, elemen tidak boleh kering atau tertutup sembarangan |

Untuk pabrik kecil, penangas air atau pemanas berjaket sering menjadi titik awal yang masuk akal karena tidak ada kontak api langsung. Tetapi pilihan bergantung pada jenis lilin dan suhu kerja yang dibutuhkan, jadi cek lembar data bahan. Penangas air yang kering kehilangan sifat pembatasnya, sehingga level air perlu dicek.

### Kendali nyala-mati dan histeresis

Termostat paling sederhana bekerja nyala-mati. Misalnya titik setel 85 derajat dengan **histeresis** (jarak antara mati dan nyala kembali) 2 derajat:

```
Pemanas mati saat suhu mencapai 85 derajat
Pemanas nyala lagi saat suhu turun ke 83 derajat
```

Suhu akan naik turun di sekitar titik setel. Sering kali suhu masih naik sedikit setelah pemanas mati, karena elemen dan dinding panci menyimpan panas. Ini disebut **overshoot**.

Histeresis yang terlalu kecil membuat pemanas sering nyala-mati dan komponen cepat aus. Terlalu besar membuat suhu bergelombang lebar.

### Kendali PID

Kendali **PID** (proportional, integral, derivative) mengatur daya secara bertahap berdasarkan selisih suhu, akumulasi selisih, dan laju perubahannya. Hasilnya lebih stabil, tetapi perlu penyetelan. Banyak pengendali siap pakai punya fitur penyetelan otomatis. Tanyakan apakah prosesmu benar-benar membutuhkan kestabilan setinggi itu. Kalau toleransi suhu tuang cukup lebar, nyala-mati yang dirancang baik bisa memadai.

### Letak sensor menentukan segalanya

Sensor hanya mengukur suhu di tempatnya berada. Di dekat dinding panas, angkanya lebih tinggi daripada tengah panci. Di permukaan yang belum meleleh, angkanya lebih rendah. Saran:

1. Letakkan sensor di dalam cairan, pada posisi tetap, tidak menempel dinding atau elemen.
2. Bandingkan dengan termometer acuan di beberapa titik saat pengujian.
3. Aduk sesuai SOP supaya suhu merata.
4. Catat posisi sensor dalam kartu alat, supaya setelah dibersihkan dipasang kembali di tempat yang sama.

### Pengaman harus terpisah

Ini bagian terpenting di bab ini. Kendali suhu biasa bisa gagal: sensor lepas dan membaca suhu rendah sehingga pemanas terus menyala, atau sakelar elektronik (misalnya solid state relay) rusak dalam keadaan tersambung. Kalau satu kegagalan bisa membuat panas terus naik, sistemnya belum aman.

Karena itu dibutuhkan lapisan terpisah:

| Lapisan | Fungsi |
|---|---|
| Kendali suhu | Menjaga suhu kerja |
| Alarm suhu tinggi | Memanggil orang saat melewati batas pertama |
| Pemutus panas berlebih yang berdiri sendiri | Memutus daya pada batas kedua, dengan sensor dan sakelar sendiri, reset manual |
| Proteksi listrik | Pengaman arus lebih, arus bocor, dan grounding (cek aturan terbaru, dikerjakan teknisi) |
| Orang dan peralatan darurat | Pengawasan, tutup panci, alat pemadam yang sesuai |

**Berdiri sendiri** berarti pengaman tidak bergantung pada pengendali, perangkat lunak, atau sensor yang sama. Batas suhunya ditetapkan berdasarkan lembar data bahan dengan jarak aman yang cukup di bawah titik nyala (flash point), bersama orang yang kompeten.

Untuk orang sistem informasi: jangan menaruh fungsi pengaman hanya di kode mikrokontroler. Program bisa macet, dan pengujian di meja tidak sama dengan lantai produksi yang panas dan berdebu.

## 4.5 Takar: Berat, Volume, dan Ketelitian

### Berat atau volume

| Aspek | Takar berat (gravimetrik) | Takar volume (volumetrik) |
|---|---|---|
| Cara | Menimbang | Mengisi sampai volume tertentu |
| Pengaruh suhu | Hampir tidak ada | Volume cairan berubah bila suhu berubah |
| Kecepatan | Lebih lambat per unit | Cepat dan berulang |
| Cocok untuk | Pewarna, aditif, resep batch | Pengisian wadah setelah suhu terkendali |

Untuk resep, gunakan **berat**. Untuk pengisian banyak wadah, pengisi volume bisa dipakai kalau hasilnya diperiksa dengan timbang sampel.

Contoh konversi (angka ilustrasi terpisah). Lilin 80 gram, massa jenis cairan 0,775 kg per liter (cek lembar data):

```
Volume = 80 g / 0,775 g per mL = sekitar 103 mL
```

Kalau suhu tuang berubah, massa jenis ikut berubah, jadi volume yang sama memberi berat yang sedikit berbeda. Itu satu alasan mengapa suhu harus dikendalikan **sebelum** takar volume diandalkan.

### Memilih timbangan

Dua istilah sering tertukar:

- **Daya baca** (readability): perubahan terkecil yang ditampilkan layar.
- **Akurasi**: seberapa dekat angka dengan nilai sebenarnya.

Layar yang menampilkan dua angka desimal belum tentu akurat sampai dua desimal. Aturan praktis yang dipakai di bab ini: daya baca sebaiknya tidak lebih besar dari sepersepuluh sampai seperlima toleransi. Untuk resep MR-01 di OPS1 bab 5, pewarna 17,6 gram dengan toleransi plus minus 0,5 gram, daya baca 0,1 gram memadai, tetapi akurasinya tetap harus dibuktikan dengan anak timbangan.

Timbangan besar untuk parafin tidak cocok untuk pewarna. Misalkan **load cell** (sensor gaya) berkapasitas 30 kg dengan ketidakpastian 0,05% dari kapasitas (ilustrasi):

```
Ketidakpastian = 0,05% x 30.000 g = 15 g
```

Ketidakpastian 15 gram hampir sebesar seluruh takaran pewarna. Karena itu pakai dua timbangan: besar untuk bahan utama, kecil untuk pewarna. Cara bibit warna di OPS1 bab 5 juga memperbesar jumlah yang ditimbang.

### Pilihan alat takar

- **Sendok dan gelas ukur**: murah, hasil bergantung pada cara mengisi.
- **Timbangan digital dengan tara**: fondasi untuk hampir semua pabrik kecil.
- **Timbangan dengan lampu batas**: menampilkan kurang, pas, atau lebih. Cepat untuk pemeriksaan berat.
- **Pengisi piston**: mengisi volume tetap, manual atau bertenaga. Perlu dijaga tetap hangat supaya tidak membeku.
- **Pengisi berdasarkan berat**: katup menutup saat target tercapai. Lebih kompleks, perlu memperhitungkan cairan yang masih mengalir setelah katup ditutup.
- **Pompa dosis untuk pewarna cair**: perlu kalibrasi berkala dan dipengaruhi kekentalan.

Untuk setiap alat takar, sebelum dipercaya, lakukan uji pengisian 30 kali (ilustrasi jumlah sampel). Timbang semuanya, hitung rata-rata, nilai terkecil, dan terbesar. Rata-rata yang tepat dengan sebaran lebar tetap masalah. Cara menilai variasi ada di OPS2 bab 4.

### Kalibrasi

**Kalibrasi** adalah membandingkan alat dengan acuan yang diketahui, lalu mencatat selisihnya. Untuk timbangan, gunakan anak timbangan pada beberapa titik di rentang pakai. Untuk termometer, pemeriksaan sederhana dengan campuran es dan air (sekitar 0 derajat) bisa menunjukkan penyimpangan besar, tetapi tidak menggantikan kalibrasi pada rentang suhu kerja. Buat jadwal, dan tempel label tanggal cek berikutnya pada alat.

## 4.6 Sensor Sederhana

**Sensor** mengubah keadaan fisik menjadi sinyal yang bisa dibaca. Untuk pabrik kecil, manfaat pertamanya adalah **melihat**, bukan mengendalikan.

| Sensor | Mengukur | Pemakaian | Catatan |
|---|---|---|---|
| Termokopel | Suhu, rentang lebar | Suhu lilin dan elemen | Perlu pembaca yang sesuai jenisnya |
| RTD (misalnya PT100) | Suhu, stabil dan teliti | Kendali suhu | Perlu rangkaian pembaca |
| Sensor suhu digital kecil | Suhu, rentang terbatas | Prototipe, suhu ruang | Cek batas suhu dan ketahanan kabel |
| Termometer inframerah | Suhu permukaan tanpa sentuh | Cek cepat cetakan | Tidak mengukur bagian dalam, dipengaruhi jenis permukaan |
| Load cell | Gaya atau berat | Timbangan | Peka getaran dan beban miring |
| Sakelar batas | Posisi ada atau tidak | Tutup panci, posisi rak | Sederhana dan andal |
| Sensor cahaya atau jarak | Benda lewat | Menghitung unit | Terganggu debu dan uap |
| Sensor level air | Air masih ada atau tidak | Penangas air | Cegah pemanasan kering |

### Membaca spesifikasi

Untuk tiap sensor atau alat ukur, tanyakan:

1. **Rentang**: apakah suhu atau berat kerja ada di tengah rentang, bukan di ujung?
2. **Akurasi**: dinyatakan bagaimana, dan pada kondisi apa?
3. **Waktu respons**: berapa lama sampai angka mengikuti perubahan? Sensor dalam tabung tebal merespons lambat.
4. **Lingkungan**: tahan panas, uap, dan sisa lilin?
5. **Kegagalan**: apa yang terbaca kalau kabel putus? Sistem harus menganggapnya **bahaya** dan mematikan pemanas, bukan menganggap suhu rendah.

Butir terakhir disebut **gagal-aman** (fail-safe): saat ada kerusakan, sistem jatuh ke keadaan yang aman.

### Dari sensor ke data

Sebagai orang sistem informasi, kamu akan tergoda membuat dasbor. Mulai dari kebutuhan:

| Keputusan | Data yang cukup | Bentuk paling sederhana |
|---|---|---|
| Apakah suhu tuang dalam rentang? | Satu angka per batch saat tuang | Kolom di kartu batch |
| Apakah panci pernah kepanasan? | Suhu maksimum atau alarm | Catatan kejadian |
| Berapa unit hari ini? | Hitungan per batch | Kartu batch |
| Mengapa batch tertentu cacat? | Riwayat suhu per menit | Perekam data |

Baris terakhir baru perlu perekam otomatis. Data yang tidak dipakai untuk keputusan apa pun hanya menambah beban. Sistem pencatatan yang lebih lengkap dibahas di bab 6.

Kalau membuat prototipe dengan mikrokontroler, batasi perannya pada **mengamati dan memperingatkan**. Jangan menyambungkan rakitan percobaan ke daya besar. Untuk kendali yang benar-benar menjalankan pemanas, lebih aman memakai pengendali industri siap pakai yang dipasang teknisi, dengan dokumentasi. Ini juga menghindari ketergantungan pada kamu sebagai satu-satunya yang bisa memperbaiki.

## 4.7 Memilih: Lembar Kebutuhan dan Perbandingan

### Lembar kebutuhan

Tulis **kebutuhan**, bukan merek. Dalam dunia sistem informasi, ini mirip dokumen kebutuhan pengguna. Contoh untuk pemanas (angka ilustrasi):

| Bagian | Isi |
|---|---|
| Fungsi | Melelehkan dan menjaga suhu campuran |
| Kapasitas | 20 kg per batch, tidak terisi melebihi batas aman |
| Waktu pemanasan | Paling lama 75 menit dari 30 ke 80 derajat |
| Ketelitian | Suhu cairan di rentang setel plus minus 3 derajat saat dijaga |
| Pengaman | Pemutus panas berlebih terpisah, reset manual, alarm |
| Kebersihan | Bisa dibersihkan saat ganti warna dalam 20 menit |
| Listrik | Sesuai daya tersedia, dipasang teknisi |
| Kegagalan | Sensor putus membuat pemanas mati |
| Dukungan | Suku cadang tersedia, petunjuk berbahasa yang dipahami |

Setiap baris harus bisa diuji. "Aman" tidak bisa diuji. "Pemanas mati saat kabel sensor dicabut" bisa diuji.

### Matriks perbandingan

Misalkan ada tiga pilihan pemanas (semua ilustrasi). P adalah penangas air sederhana buatan bengkel, Q adalah panci berjaket dengan pengendali siap pakai, R adalah rakitan sendiri dengan mikrokontroler.

| Kriteria | Bobot | P | Q | R |
|---|---|---|---|---|
| Pengaman | 35% | 3 | 5 | 2 |
| Memenuhi ketelitian | 20% | 2 | 4 | 4 |
| Kemudahan dirawat | 20% | 5 | 3 | 2 |
| Kebersihan dan ganti warna | 10% | 4 | 3 | 3 |
| Biaya awal | 15% | 5 | 2 | 4 |
| **Skor** | | **3,60** | **3,75** | **2,80** |

Contoh hitungan Q:

```
0,35 x 5 + 0,20 x 4 + 0,20 x 3 + 0,10 x 3 + 0,15 x 2
= 1,75 + 0,80 + 0,60 + 0,30 + 0,30 = 3,75
```

Dengan cara yang sama, P = 1,05 + 0,40 + 1,00 + 0,40 + 0,75 = 3,60 dan R = 0,70 + 0,80 + 0,40 + 0,30 + 0,60 = 2,80. Q unggul tipis atas P. Selisih setipis itu berarti kamu perlu uji nyata, bukan sekadar tabel. Dan sesuai bab 3, pilihan yang tidak memenuhi syarat pengaman dicoret, berapa pun skornya. Biasakan menghitung ulang tabel skor dari siapa pun.

### Beli, sewa, atau rakit

| Pilihan | Cocok bila | Waspadai |
|---|---|---|
| Beli siap pakai | Fungsi umum, butuh dukungan | Spesifikasi tidak pas, suku cadang sulit |
| Sewa atau pinjam | Ingin mencoba, kebutuhan musiman | Biaya jangka panjang, ketersediaan |
| Rakit di bengkel | Alat mekanis khusus, sederhana | Dokumentasi dan tanggung jawab keselamatan |
| Rakit sendiri | Prototipe pengamatan | Waktu, keselamatan, ketergantungan padamu |

Perhitungan keuangannya ada di bab 5.

## 4.8 Uji Terima Sebelum Dipakai Produksi

**Uji terima** (acceptance test) adalah pengujian sebelum alat dinyatakan layak. Tulis sebelum membeli, dan kalau bisa, sepakati dengan penjual bahwa pelunasan mengikuti hasil uji.

Urutan uji untuk alat yang menyentuh panas:

1. **Uji tanpa daya**: kekokohan, bagian tajam, stabilitas, akses bersih-bersih.
2. **Uji listrik** oleh teknisi.
3. **Uji dengan air**: kebocoran, keran, pemanasan, kendali suhu.
4. **Uji pengaman**: lepas sensor, lihat apakah pemanas mati; uji pemutus dan alarm sesuai prosedur yang aman.
5. **Uji bahan sedikit**, dengan pendampingan.
6. **Uji batch penuh** beberapa kali, dengan operator sebenarnya.
7. **Uji ganti warna** dan pembersihan.
8. **Uji mati listrik**: apa yang terjadi saat daya hilang dan kembali? Alat tidak boleh langsung menyala sendiri tanpa orang tahu.

Catat hasil tiap langkah dengan tanggal, nama penguji, dan keputusan lolos atau gagal.

Setelah lolos, masukkan alat ke kartu alat (OPS1 bab 7), buat SOP singkat (OPS1 bab 6), dan tetapkan jadwal cek pengaman. Pengaman yang tidak pernah diuji tidak bisa dipercaya.

## 4.9 Contoh Lain: Teknologi di Studio Kanvas

Cara berpikir yang sama berlaku untuk perangkat lunak. Studio Kanvas (fiktif) ingin mempercepat pembuatan subtitle video.

| Lantai pabrik | Padanan di Studio Kanvas |
|---|---|
| Jig sumbu | Templat proyek dengan folder dan nama file baku |
| Poka-yoke | Ekspor gagal bila kolom wajib kosong |
| Pengendali suhu | Pemeriksaan otomatis panjang baris subtitle |
| Sensor dan alarm | Notifikasi bila pekerjaan lewat tenggat |
| Pemutus panas terpisah | Persetujuan manusia sebelum tayang |

Untuk layanan transkripsi atau model AI, kemampuan dan harganya berubah cepat, jadi cek yang terbaru dan uji dengan bahan sendiri, termasuk istilah lokal dan suara bising. Periksa juga aturan data klien sebelum mengunggah berkas ke layanan pihak ketiga.

## 4.10 Teknologi di Titik Sempit: Cetakan dan Pendinginan

Di bab 3, bottleneck Pelita Jaya ternyata bukan tangan orang, melainkan cetakan yang terisi selama pendinginan. Teknologi untuk titik ini sering sangat sederhana.

| Pilihan | Cara kerjanya | Yang perlu diuji |
|---|---|---|
| Tambah set cetakan | Satu set dingin, set lain diisi | Tempat, tenaga lepas cetak, biaya cetakan |
| Rak pendingin berjarak | Udara mengalir di sekitar cetakan | Apakah pendinginan jadi tidak merata |
| Kipas angin di area dingin | Mempercepat pelepasan panas | Permukaan retak atau cekung, debu, jarak dari area leleh |
| Cetakan mudah lepas | Mengurangi waktu dan kerusakan saat melepas | Bentuk hasil dan umur cetakan |
| Cetakan berderet dengan pelepas serempak | Banyak lilin lepas sekaligus | Biaya dan keluwesan ukuran |

Contoh angka ilustrasi terpisah, memakai siklus dari bab 3: tuang 30, dingin 120, lepas 24 menit, total 174 menit untuk 200 cetakan. Dalam hari kerja 480 menit:

```
Satu set cetakan  : 480 / 174 = 2,76 siklus, praktis 2 siklus penuh = 400 batang
Siklus jika dingin 90 menit : 144 menit, 480 / 144 = 3,33, praktis 3 siklus = 600 batang
```

Perhatikan sifat bertahap ini. Memperpendek siklus dari 174 ke 165 menit tidak menambah satu siklus pun dalam sehari, karena 480 / 165 masih di bawah 3. Perbaikan baru terasa ketika melewati ambang, atau ketika siklus bisa dimulai sore dan dilepas pagi berikutnya. Menuang set terakhir menjelang pulang adalah "teknologi" berupa jadwal yang tidak memakai biaya alat, asalkan aman ditinggal mendingin di tempat yang jauh dari sumber panas.

Pilihan menambah set cetakan juga mengubah beban di langkah lain. Lebih banyak cetakan berarti lebih banyak sumbu dipasang, lebih banyak lilin dilepas, dan lebih banyak campuran dilelehkan. Periksa lagi apakah panci dan orang sanggup, karena bottleneck bisa berpindah.

Pendinginan yang dipercepat bisa memengaruhi mutu, misalnya permukaan cekung atau retak. Uji satu rak dengan kipas dan satu rak tanpa kipas dari batch yang sama, lalu bandingkan dengan contoh induk.

## 4.11 Berbicara dengan Pemasok Alat

Pemasok yang baik membantumu, tetapi ia menjual apa yang ia punya. Datanglah dengan lembar kebutuhan dan daftar pertanyaan.

| Topik | Pertanyaan |
|---|---|
| Kecocokan | Sudah pernah dipakai untuk lilin jenis apa? Boleh lihat atau bicara dengan penggunanya? |
| Angka klaim | Kapasitas dan ketelitian diukur pada kondisi apa? |
| Pengaman | Apa yang terjadi bila sensor putus, listrik mati, atau sakelar macet? |
| Listrik | Butuh daya berapa dan jenis instalasi apa? |
| Kebersihan | Bagian mana yang dibongkar saat ganti warna? Berapa lama? |
| Dukungan | Suku cadang apa yang aus? Siapa memperbaiki, di mana, berapa lama? |
| Uji | Bisakah diuji dengan bahan kami sebelum pelunasan? |
| Dokumen | Ada petunjuk, diagram kabel, dan daftar komponen? |

Jawaban "pasti aman" atau "tidak pernah rusak" tanpa penjelasan adalah alasan untuk bertanya lebih jauh. Minta hal penting ditulis di penawaran. Untuk uang muka besar, sepakati tahap pembayaran yang mengikuti uji terima, dan cek aturan terbaru atau minta bantuan ahli untuk perjanjiannya.

Demonstrasi terbaik memakai bahan, pewarna, dan cetakanmu. Bawa operator ikut melihat. Ia akan melihat hal yang tidak kamu lihat, misalnya posisi tangan saat membersihkan atau sudut yang sulit dijangkau.

## 4.12 Merawat dan Bersiap Saat Rusak

Alat yang tidak dirawat perlahan kembali menjadi masalah. Buat rencana perawatan sederhana sejak hari pertama.

| Kapan | Contoh pekerjaan | Siapa |
|---|---|---|
| Tiap hari | Bersihkan sisa lilin, periksa kabel tampak utuh, cek level air | Operator |
| Tiap minggu | Cek timbangan dengan anak timbangan, periksa keran dan segel | Penanggung jawab alat |
| Tiap bulan | Uji alarm dan sensor sesuai prosedur aman | Penanggung jawab alat |
| Berkala | Pemeriksaan listrik dan pemutus panas berlebih | Teknisi |

Jadwal di tabel hanya ilustrasi. Ikuti petunjuk pembuat alat dan saran teknisi.

Siapkan juga **kartu gangguan** yang ditempel dekat alat: gejala, tindakan aman pertama, siapa dihubungi, dan cara kembali ke manual. Contoh:

- Suhu melewati batas atau tercium bau tajam: matikan daya dari sakelar yang mudah dijangkau bila aman, jauhi uap, ikuti prosedur darurat.
- Keran tersumbat: jangan dicongkel saat panci penuh dan panas; ikuti SOP pembersihan.
- Timbangan menunjukkan angka aneh: hentikan penakaran, cek dengan anak timbangan.
- Listrik padam: matikan sakelar alat supaya tidak menyala sendiri saat daya kembali.

Simpan suku cadang kecil yang murah tetapi kritis, seperti segel atau sensor cadangan, kalau alat memang membutuhkannya. Catat tiap kerusakan: tanggal, gejala, sebab, lama berhenti, dan biaya. Catatan ini menjadi bahan hitungan waktu henti di bab 2 dan analisis investasi di bab 5.

## 4.13 Menyusun Urutan Pembelian

Setelah tahu pilihannya, jangan membeli semuanya sekaligus. Susun urutan sehingga tiap langkah menjadi fondasi langkah berikutnya. Contoh urutan untuk pabrik kecil (ilustrasi, sesuaikan dengan temuanmu):

1. Termometer, timbangan yang sesuai, anak timbangan, dan kartu batch. Tujuannya mengetahui kondisi nyata.
2. Perlengkapan darurat dan pemeriksaan instalasi oleh teknisi. Ini tidak menunggu analisis keuntungan.
3. Alat bantu mekanis: bilah sumbu, pembatas potong, troli, pelat batas berat.
4. Pemanas terkendali dengan pengaman terpisah.
5. Perbaikan di titik sempit, misalnya tambahan cetakan.
6. Alat takar atau siklus otomatis, hanya kalau data dari langkah sebelumnya menunjukkan perlu.

Urutan ini punya logika. Langkah pertama menghasilkan data untuk memutuskan langkah-langkah sesudahnya. Langkah kedua menutup risiko yang tidak boleh dibiarkan. Langkah ketiga murah dan membiasakan tim dengan perubahan, sehingga saat alat yang lebih besar datang, mereka sudah pernah mengalami perubahan yang berhasil.

Di antara tiap langkah, beri jeda untuk mengukur. Kalau dua perubahan dipasang bersamaan lalu cacat naik, kamu tidak tahu yang mana penyebabnya. Urutan ini nanti menjadi bahan peta jalan modernisasi di bab 10.

## Contoh Terpandu: Merancang Stasiun Tuang

Semua angka ilustrasi terpisah. Masalah: tuang memakan 30 menit per batch 200 batang, ada tumpahan, dan isi tidak merata.

**Langkah 1. Rinci masalahnya.** Dina menimbang 30 lilin wadah berukuran 80 gram. Rata-rata 82 gram, terkecil 76, terbesar 88. Rata-rata kelebihan 2 gram, sebaran 12 gram. Ia juga mencatat bahwa operator mengisi gayung berkali-kali dan sebagian cairan membeku di tepi gayung.

**Langkah 2. Tentukan kebutuhan.** Berat isi 80 gram dengan batas 78 sampai 82, tidak mengangkat cairan panas, bisa dibersihkan saat ganti warna, dan bisa kembali ke cara lama bila tersumbat.

**Langkah 3. Susun pilihan bertingkat.**

| Pilihan | Isi | Tingkat |
|---|---|---|
| 1 | Gayung dengan garis takar dan pelat batas berat | 1 |
| 2 | Panci berkeran dengan rak cetakan yang digeser | 2 |
| 3 | Pengisi piston dengan penghangat | 2 sampai 4 |

**Langkah 4. Uji yang termurah dulu.** Garis takar dan pelat batas dicoba satu minggu. Sebaran turun tetapi tumpahan dan pengangkatan cairan masih ada, karena masalah itu tidak disentuh.

**Langkah 5. Uji pilihan 2 dengan air.** Keran diuji kebocoran, kemudahan buka-tutup, dan apakah operator bisa menutupnya dengan cepat. Rak cetakan diuji supaya tidak goyang saat digeser.

**Langkah 6. Putuskan.** Pilihan 2 dipilih untuk percobaan karena menghapus pengangkatan cairan, yang merupakan bahaya terbesar. Pengisi piston ditunda sampai ada data bahwa pilihan 2 tidak cukup.

**Langkah 7. Tetapkan ukuran berhasil.** Setelah empat minggu: minimal 95% sampel di rentang 78 sampai 82 gram, tidak ada tumpahan yang perlu dibersihkan saat proses berjalan, dan waktu tuang tidak lebih dari 30 menit.

Perhatikan bahwa waktu bukan target utama di sini. Kalau tujuannya ditulis "lebih cepat", pilihan yang menang mungkin berbeda.

Satu catatan penutup dari contoh ini. Keputusan yang dipilih bukan yang paling canggih, dan itu disengaja. Kalau nanti data menunjukkan pilihan 2 tidak cukup, pekerjaan pada tahap ini tidak terbuang: kebutuhan sudah tertulis, cara mengukur sudah ada, dan operator sudah terbiasa mencatat berat isi.

## Studi Kasus: Pengendali Rakitan Sendiri

Semua nama dan kejadian fiktif.

Raka, anak pemilik sebuah usaha lilin kecil yang mengerti pemrograman, merakit pengendali suhu dari papan mikrokontroler, sensor suhu digital kecil, dan sebuah relay elektronik. Di meja kerja hasilnya bagus. Layarnya menampilkan grafik, dan ada notifikasi ke ponsel. Ia memasangnya di panci leleh, lalu merasa panci tidak perlu dijaga lagi.

Dua minggu kemudian, kabel sensor yang menggantung tersenggol dan sebagian keluar dari cairan. Sensor membaca udara di atas panci yang lebih dingin, sehingga pengendali terus memanaskan. Karyawan mencium bau tajam dan melihat asap, lalu memutus listrik di stopkontak. Tidak ada kebakaran.

Apa yang salah? Raka awalnya berkata, "Sensornya geser." Itu pemicunya, bukan seluruh sebabnya:

- Sensor tidak dipasang tetap.
- Tidak ada pemutus panas berlebih yang berdiri sendiri.
- Satu sensor yang salah baca cukup untuk membuat panas terus naik.
- Relay dan rangkaian belum diperiksa teknisi.
- Perubahan cara kerja (panci ditinggal) tidak disepakati dan tidak diuji.
- Tidak ada uji kegagalan sebelum dipakai.

Perbaikan yang masuk akal: kembali ke pengawasan penuh saat itu juga, ganti dengan pemanas dan pengendali siap pakai yang dipasang teknisi, tambahkan pemutus independen dan alarm, pasang sensor pada dudukan tetap, lalu lakukan uji terima. Rakitan Raka tetap berguna sebagai **pencatat suhu** terpisah yang tidak mengendalikan apa pun.

Yang juga penting adalah cara membicarakannya. Kalau keluarga mencemooh Raka, ia mungkin menyembunyikan kejadian berikutnya. Catat sebagai kejadian nyaris celaka, bahas sebabnya, dan hargai karyawan yang cepat bertindak.

Pertanyaan untuk kamu: lapisan mana yang akan menghentikan kejadian ini paling awal, dan bagaimana kamu mengujinya secara berkala?

## Pertanyaan yang Sering Muncul

**"Apakah perlu sensor terhubung internet?"** Biasanya tidak di awal. Koneksi menambah titik gagal dan urusan keamanan. Alarm bunyi di tempat lebih berguna daripada notifikasi ke orang yang jauh.

**"Alat bekas boleh?"** Boleh dipertimbangkan, terutama alat mekanis. Untuk alat listrik dan pemanas, minta teknisi memeriksa kabel, elemen, dan pengaman, dan jalankan uji terima yang sama.

**"Apakah pengadukan perlu dibuat otomatis?"** Kalau pengadukan terbukti memengaruhi mutu dan memakan waktu, mungkin. Perhatikan bahwa motor dekat cairan panas menambah risiko dan pembersihan. Ukur dulu.

**"Bolehkah operator mengubah setelan suhu?"** Tentukan siapa yang boleh, dalam rentang berapa, dan catat perubahannya. Setelan yang bisa diubah siapa saja tanpa jejak akan bergeser pelan-pelan, mirip resep tanpa kontrol versi di OPS1 bab 5.

**"Bagaimana kalau alat baru ternyata lebih lambat?"** Periksa dulu apakah timnya sudah cukup berlatih dan apakah tujuan alat itu memang kecepatan. Alat yang sedikit lebih lambat tetapi menghapus pengangkatan cairan panas bisa tetap layak. Kalau tujuannya kecepatan dan setelah masa percobaan tidak tercapai, evaluasi ulang dengan jujur.

**"Berapa harga alat-alat ini?"** Sangat bergantung pada kapasitas, bahan, dan pemasok, serta berubah. Minta minimal dua atau tiga penawaran berdasarkan lembar kebutuhan yang sama, dan cek yang terbaru.

## Kesalahan Umum

- **Membeli merek sebelum menulis kebutuhan.** Spesifikasi alat lalu menjadi kebutuhanmu.
- **Menganggap termostat sama dengan pengaman.** Satu kegagalan bisa melewati keduanya.
- **Meletakkan sensor di tempat yang mudah, bukan di tempat yang mewakili.**
- **Percaya angka desimal di layar.** Daya baca bukan akurasi.
- **Satu timbangan untuk semua.** Pewarna butuh alat berbeda dari parafin.
- **Menguji langsung dengan lilin panas.** Mulai dari tanpa daya, lalu air.
- **Membangun dasbor sebelum tahu keputusannya.**
- **Menjadi satu-satunya orang yang bisa memperbaiki.** Kamu menciptakan orang kunci baru.
- **Tidak menguji pengaman secara berkala.**

## Rangkuman

- Alat bantu mekanis dan poka-yoke sering memberi manfaat terbesar dengan risiko terkecil.
- Perkirakan kebutuhan panas untuk menguji klaim dan kebutuhan daya.
- Kendali suhu menjaga proses. Pengaman yang berdiri sendiri melindungi orang dan bangunan.
- Sensor harus diletakkan di tempat yang mewakili, dan kegagalannya harus membawa ke keadaan aman.
- Takar resep dengan berat. Takar volume perlu suhu terkendali dan cek sampel.
- Pilih timbangan sesuai toleransi, lalu buktikan dengan kalibrasi.
- Sensor pertama-tama untuk melihat dan memperingatkan.
- Tulis lembar kebutuhan yang bisa diuji, lalu jalankan uji terima bertahap.

## Glosarium

- **Jig dan fixture**: perkakas untuk menjaga posisi agar hasil seragam.
- **Poka-yoke**: rancangan yang mencegah atau langsung menampakkan kesalahan.
- **Panas sensibel dan laten**: panas untuk menaikkan suhu dan untuk mengubah wujud.
- **Titik setel** (set point): nilai yang ingin dijaga.
- **Histeresis**: jarak antara titik mati dan titik nyala kembali.
- **Overshoot**: suhu yang terus naik melewati titik setel.
- **PID**: kendali yang mengatur daya berdasarkan selisih, akumulasinya, dan lajunya.
- **Daya baca dan akurasi**: ketelitian tampilan dan kedekatan dengan nilai benar.
- **Load cell**: sensor gaya yang dipakai dalam timbangan.
- **Gagal-aman** (fail-safe): kerusakan membawa sistem ke keadaan aman.
- **Kalibrasi**: membandingkan alat dengan acuan dan mencatat selisihnya.
- **Uji terima**: pengujian sebelum alat dinyatakan layak pakai.

## Soal Latihan

### Bagian A: Konsep

**A1.** Jelaskan dua contoh poka-yoke untuk mencegah pewarna tertukar.

**A2.** Mengapa pemutus panas berlebih harus berdiri sendiri?

**A3.** Apa bedanya daya baca dan akurasi?

**A4.** Kapan takar volume bisa dipakai, dan apa syaratnya?

**A5.** Sensor suhu yang kabelnya putus sebaiknya membuat sistem berbuat apa? Jelaskan.

**A6.** Mengapa rakitan mikrokontroler lebih cocok sebagai pengamat daripada pengendali pemanas?

### Bagian B: Hitungan

**B1.** Sebanyak 15 kg campuran dipanaskan dari 25 ke 75 derajat. Pakai c = 2,5 kJ per kg per derajat dan L = 200 kJ per kg (ilustrasi). Pemanas 2 kW, efisiensi 65%. Hitung Q dalam kJ dan kWh, lalu perkiraan waktunya.

**B2.** Hitung volume untuk mengisi 120 gram lilin cair dengan massa jenis 0,78 g per mL (ilustrasi).

**B3.** Kelebihan isi turun dari 3 gram menjadi 1 gram per wadah. Volume 50.000 wadah per tahun, nilai campuran Rp 24.000 per kg (ilustrasi). Berapa bahan dan uang yang dihemat?

**B4.** Toleransi pewarna plus minus 0,3 gram. (a) Dengan aturan praktis seperlima, berapa daya baca maksimum? (b) Load cell 50 kg dengan ketidakpastian 0,05% dari kapasitas (ilustrasi): berapa gramnya, dan cocok atau tidak untuk pewarna?

**B5.** Sebuah termostat disetel 90 derajat dengan histeresis 3 derajat, dan suhu masih naik 2 derajat setelah pemanas mati. Kira-kira di rentang berapa suhu bergerak, dengan anggapan suhu turun tidak melewati titik nyala kembali?

### Bagian C: Kasus

**C1. "Mesin takar murah dari internet."** Kamu menemukan pengisi otomatis dengan harga menarik dan klaim "akurasi 99,9%". Tulis lima pertanyaan kepada penjual dan rancang uji terima singkat.

**C2. "Bapak tidak mau pakai termometer."** Pemilik (fiktif) berkata ia sudah puluhan tahun tahu suhu dari tampilan. Karyawan baru belum bisa. Bagaimana kamu memperkenalkan termometer tanpa merendahkan keahliannya?

## Tugas Lapangan: Lembar Kebutuhan dan Satu Percobaan

> Jangan mengubah instalasi listrik atau pemanas sendiri. Percobaan yang menyentuh area panas hanya dilakukan dengan persetujuan dan pendampingan ayahmu. Bila perlu listrik, panggil teknisi.

1. Pilih satu masalah dari lembar keputusan bab 3.
2. Ukur kondisi sekarang: misalnya timbang 30 unit, atau catat suhu tuang 5 batch.
3. Tulis lembar kebutuhan minimal delapan baris yang semuanya bisa diuji.
4. Bandingkan tiga pilihan, termasuk satu tanpa listrik.
5. Coba satu alat bantu murah, misalnya pembatas potong atau pelat batas berat, lalu ukur lagi.
6. Untuk pemanas yang ada sekarang, buat daftar lapisan pengaman yang sudah ada dan yang belum. Bagikan ke ayahmu, dan konsultasikan ke teknisi.
7. Tulis uji terima untuk pilihan yang kamu usulkan.

Kirim data sebelum dan sesudah, lembar kebutuhan, perbandingan, dan daftar pengaman kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Shigeo Shingo, *Zero Quality Control: Source Inspection and the Poka-Yoke System*.
- Mikell P. Groover, *Automation, Production Systems, and Computer-Integrated Manufacturing*.
- Lembar data keselamatan (SDS) bahanmu dari pemasok. Cek versi terbaru.

Di bab berikutnya kamu akan menguji pilihan-pilihan ini secara finansial: payback, NPV, sensitivitas, serta keputusan beli, sewa, atau rakit.
