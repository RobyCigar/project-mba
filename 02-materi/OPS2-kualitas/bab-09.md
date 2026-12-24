# Bab 9. Pencegahan Kesalahan

> OPS2 Manajemen Kualitas dan Perbaikan Proses. Bab ini membahas cara merancang pekerjaan supaya kesalahan sulit terjadi, cara memeriksa di tempat kesalahan lahir, dan cara memperlakukan produk yang sudah telanjur gagal. Siapkan catatan cacatmu, penggaris, timbangan, dan satu jam untuk mengamati proses dari dekat.

## Tujuan Belajar

Setelah bab ini, kamu diharapkan mampu:

1. Membedakan kesalahan (error) dari cacat (defect), dan menjelaskan mengapa jarak di antara keduanya adalah kesempatan.
2. Mengenali jenis kesalahan manusia: slip, lapse, mistake, dan pelanggaran, serta memilih penangkal yang sesuai.
3. Merancang poka-yoke sederhana dan menilai apakah ia bersifat mencegah, menghentikan, atau sekadar memperingatkan.
4. Membedakan inspeksi penyaringan, inspeksi informatif, dan inspeksi di sumber.
5. Menyusun FMEA ringan untuk memilih risiko yang ditangani lebih dulu.
6. Membuat alur penanganan produk gagal: pisahkan, beri label, putuskan, catat.
7. Menghitung apakah sebuah alat pencegah, kerja ulang, atau pembuangan lebih masuk akal.

## Cara Belajar Bab Ini

Alokasikan sekitar satu sampai dua minggu. Baca 9.1 sampai 9.3, lalu berdiri di samping orang yang sedang bekerja selama satu jam dan catat setiap titik di mana sesuatu bisa salah. Jangan mengoreksi, hanya mengamati. Setelah itu lanjutkan ke 9.4 sampai 9.9. Bagian hitungan sebaiknya kamu kerjakan ulang dengan angkamu sendiri.

C07 bab 5 sudah mengenalkan poka-yoke, inspeksi, dan jidoka secara singkat, dan bab 5 OPS2 mengajarkan cara menemukan akar masalah. Bab ini berangkat dari sana: kalau sebab sudah diketahui, bagaimana memastikan ia tidak bisa terulang dengan mudah.

Semua angka untuk Pelita Jaya (usaha fiktif) adalah **angka ilustrasi terpisah** dari data keuangan Januari 2027 di C01.

## 9.1 Kesalahan, Cacat, dan Jarak di Antaranya

Bayangkan karyawan lupa memasukkan sumbu ke penahan sebelum menuang. Lupa itu adalah **kesalahan** (error): tindakan yang menyimpang dari yang seharusnya. Lilin dengan sumbu miring yang keluar dari cetakan beberapa jam kemudian adalah **cacat** (defect): hasil yang tidak memenuhi spesifikasi. Di antara keduanya ada waktu. Di waktu itulah kesalahan masih bisa dibatalkan dengan murah.

Urutannya kira-kira begini:

```
Kondisi -> Kesalahan -> Cacat -> Lolos ke pelanggan -> Kerugian
```

Setiap panah adalah tempat untuk memutus rantai. Semakin ke kiri kamu memutusnya, semakin murah:

- Mengubah **kondisi**: menata meja supaya pewarna merah dan marun tidak bersebelahan.
- Menangkap **kesalahan**: penahan sumbu yang tidak bisa dipasang miring.
- Menangkap **cacat**: memeriksa lilin setelah dilepas dari cetakan.
- Menangkap sebelum **lolos**: memeriksa sebelum dikemas.
- Membatasi **kerugian**: menerima retur dengan cepat dan baik.

Sering kali usaha kecil menaruh hampir semua tenaganya di dua titik paling kanan. Itu wajar, karena di situ rasa sakitnya terasa. Tetapi setiap cacat yang baru ketahuan di ujung sudah menghabiskan bahan, waktu cetak, tenaga, dan tempat rak.

### Mengapa "lebih hati-hati" tidak cukup

Respons paling umum setelah cacat adalah: "Lain kali hati-hati." Masalahnya, orang yang berbuat salah hampir selalu sudah merasa hati-hati. Perhatian manusia terbatas, turun saat lelah, panas, terburu-buru, atau diselingi telepon pelanggan. Meminta kewaspadaan terus-menerus sama dengan meminta sesuatu yang tidak bisa diberikan siapa pun sepanjang hari.

Pencegahan kesalahan memindahkan beban dari ingatan orang ke rancangan pekerjaan. Kamu tidak menuduh karyawan ceroboh. Kamu mengakui bahwa semua orang, termasuk kamu dan ayahmu, akan salah sekali-sekali, lalu merancang supaya salah itu tidak menjadi cacat.

## 9.2 Jenis Kesalahan Manusia

Penangkal yang tepat bergantung pada jenis kesalahannya. Psikolog James Reason mempopulerkan pembagian berikut.

**Slip** adalah niat yang benar tetapi tindakan yang meleset. Tangan mengambil botol pewarna yang salah karena bentuknya sama.

**Lapse** adalah kegagalan ingatan. Langkah terlewat, misalnya lupa menyalakan timer pendinginan setelah dipanggil ke depan.

**Mistake** adalah tindakan sesuai rencana, tetapi rencananya keliru. Karyawan mengira suhu tuang yang lama masih berlaku, padahal jenis parafinnya sudah diganti.

**Pelanggaran** (violation) adalah sengaja menyimpang dari aturan, biasanya bukan karena niat buruk, melainkan karena aturannya merepotkan, alatnya rusak, atau target produksi mendesak.

| Jenis | Contoh di pabrik lilin | Penangkal yang cocok | Penangkal yang biasanya sia-sia |
|---|---|---|---|
| Slip | Salah ambil botol pewarna | Wadah berbeda bentuk, takaran sudah dibungkus per batch | Pelatihan ulang |
| Lapse | Lupa pasang penahan sumbu | Checklist di titik kerja, alat yang menolak lanjut | Teguran |
| Mistake | Pakai suhu lama untuk bahan baru | Pelatihan, lembar instruksi terbaru, tanya sebelum ubah | Checklist langkah saja |
| Pelanggaran | Melewati penimbangan saat ramai | Permudah cara yang benar, sesuaikan target | Ancaman tanpa mengubah kondisi |

Pertanyaan diagnosis yang berguna: "Kalau orang terbaik kita mengerjakan ini pada hari terburuknya, apakah ia masih bisa salah?" Kalau jawabannya ya, masalahnya ada di rancangan.

### Kondisi yang memancing kesalahan

Selain jenis kesalahan, perhatikan kondisi yang membuatnya lebih mungkin:

- Dua barang yang mirip ditaruh berdekatan.
- Langkah yang jarang dilakukan, misalnya warna pesanan khusus.
- Pekerjaan diselingi gangguan.
- Instruksi hanya lisan, atau ada di kepala satu orang.
- Alat ukur yang sulit dibaca.
- Pergantian orang di tengah proses tanpa serah terima.
- Terburu-buru menjelang pengiriman.

Di Pelita Jaya, takaran pewarna masih dipegang Pak Hasan. Itu kondisi yang memancing kesalahan setiap kali beliau tidak di tempat. Sebelum membuat alat apa pun, takaran itu harus ditulis dan diuji. Cara menguji formulasi dibahas di bab 8.

## 9.3 Poka-Yoke: Rancangan yang Menolak Kesalahan

**Poka-yoke** adalah istilah Jepang yang kurang lebih berarti menghindari kekeliruan tak sengaja. Shigeo Shingo, insinyur industri yang banyak bekerja dengan Toyota, mempopulerkannya. Ia sengaja meninggalkan istilah lama yang bermakna "anti bodoh" karena menghina pekerja. Perubahan nama itu penting: poka-yoke adalah bantuan untuk orang pintar yang sedang lelah, bukan pagar untuk orang yang dianggap bodoh.

### Tiga tingkat kekuatan

| Tingkat | Cara kerja | Contoh pabrik lilin | Kekuatan |
|---|---|---|---|
| Mencegah | Kesalahan tidak bisa dilakukan | Penahan sumbu yang hanya bisa dipasang di tengah | Paling kuat |
| Menghentikan | Kesalahan membuat proses tidak bisa lanjut | Cetakan tidak muat di rak pengisian bila sumbu belum terpasang | Kuat |
| Memperingatkan | Memberi tanda, orang masih bisa mengabaikan | Termometer berbunyi saat suhu di luar rentang | Sedang |

Di bawah ketiganya masih ada kontrol yang bergantung pada orang: kartu instruksi, garis warna, poster. Alat-alat ini berguna, tetapi jangan disebut poka-yoke kalau orang tetap bisa melewatinya tanpa sadar.

### Tiga cara mendeteksi

Shingo dan penerusnya membagi mekanisme deteksi menjadi tiga. Ini daftar pertanyaan yang berguna saat mencari ide.

1. **Metode kontak** (contact): bentuk atau ukuran menentukan apakah sesuatu cocok. Gauge lolos dan tidak lolos untuk diameter lilin: batang harus masuk lubang besar dan tidak boleh masuk lubang kecil.
2. **Metode jumlah tetap** (fixed value): memastikan jumlah yang benar. Baki berisi 40 sumbu untuk 40 cetakan: kalau tersisa satu sumbu, ada satu cetakan yang belum dipasangi.
3. **Metode urutan gerak** (motion step): memastikan langkah dilakukan sesuai urutan. Kartu batch yang harus dipindah dari kolom "ditimbang" ke "dicampur" sebelum panci boleh dipanaskan.

Metode jumlah tetap sering paling murah. Kamu tidak perlu sensor. Cukup siapkan komponen dalam jumlah persis, sehingga sisa atau kekurangan berbicara sendiri.

### Dari dunia nyata

Sakichi Toyoda, pendiri kelompok usaha yang kemudian melahirkan Toyota, mengembangkan mesin tenun yang berhenti sendiri ketika benang putus. Gagasannya sederhana dan jauh jangkauannya: mesin tidak terus memproduksi kain cacat sambil menunggu seseorang menyadari. Prinsip ini menjadi salah satu akar **jidoka**.

Contoh sehari-hari juga banyak. Kartu SIM punya satu sudut terpotong sehingga sulit dipasang terbalik. Banyak mobil matic tidak bisa distarter kalau tuas tidak di posisi parkir atau netral. Formulir daring menolak dikirim kalau kolom wajib kosong.

### Ciri poka-yoke yang baik

- Murah dan sederhana, bisa dibuat atau diperbaiki sendiri.
- Bekerja di tempat dan saat kesalahan terjadi.
- Memeriksa setiap unit tanpa tambahan tenaga yang berarti.
- Tidak memperlambat pekerjaan. Kalau memperlambat, orang akan melepasnya.
- Kegagalannya terlihat. Alat yang rusak diam-diam lebih berbahaya daripada tidak ada alat, karena semua orang mengira sudah aman.

## 9.4 Merancang Poka-Yoke Langkah demi Langkah

Jangan mulai dari alat. Mulai dari kesalahan.

1. **Pilih satu cacat** berdasarkan data (Pareto, bab 3) dan tingkat keparahannya.
2. **Temukan kesalahan yang melahirkannya.** Gunakan hasil analisis akar masalah (bab 5). Kalau belum terverifikasi, verifikasi dulu.
3. **Amati langkahnya.** Kapan tepatnya kesalahan bisa terjadi? Apa yang dilihat orang saat itu?
4. **Cari ide di setiap tingkat.** Bisakah dihilangkan sama sekali? Kalau tidak, bisakah dicegah? Kalau tidak, bisakah dideteksi seketika?
5. **Buat prototipe murah.** Karton, kayu sisa, kawat. Uji beberapa puluh unit.
6. **Minta pendapat pemakainya.** Orang yang mengerjakan tahu di mana alat itu akan mengganggu.
7. **Ukur sebelum dan sesudah** dengan definisi cacat yang sama.
8. **Jadikan standar.** Tulis di SOP, tentukan siapa memeriksa alatnya, dan kapan.

### Hilangkan dulu kalau bisa

Sebelum membuat alat penjaga, tanyakan apakah langkah berisiko itu memang perlu. Kalau pewarna ditakar dari botol besar setiap batch, mungkin langkah itu bisa dipindahkan: satu orang menimbang semua bungkus pewarna untuk seminggu pada waktu tenang, diberi label warna dan ukuran batch, lalu diperiksa orang kedua. Saat produksi ramai, tidak ada lagi penimbangan pewarna. Risiko salah tidak hilang, tetapi pindah ke kondisi yang jauh lebih aman.

Hati-hati: memindahkan langkah bisa melahirkan kesalahan baru, misalnya bungkus tertukar. Karena itu label harus mencolok dan wadahnya dipisah per warna.

### Contoh: penahan sumbu

Data Pelita Jaya dari satu bulan (angka ilustrasi terpisah): 3.000 batang LP-80 dicetak, 120 batang (4%) cacat D4, sumbu tidak di tengah (kamus cacat bab 3). Hasil penyelidikan: sumbu dipasang dengan cara ditahan tusuk gigi yang mudah bergeser saat cetakan dipindah.

Ide yang dikumpulkan:

| Ide | Tingkat | Perkiraan biaya | Catatan |
|---|---|---|---|
| Ingatkan karyawan agar teliti | Bukan poka-yoke | Rp 0 | Sudah dicoba, tidak bertahan |
| Garis tanda di bibir cetakan | Petunjuk visual | Rp 20.000 | Bergantung pada mata |
| Palang berlubang tepat di tengah, pas di bibir cetakan | Mencegah | Rp 400.000 untuk satu set | Perlu dibuat sesuai cetakan |
| Ganti semua cetakan dengan yang punya dudukan sumbu | Mencegah | Mahal | Simpan untuk keputusan investasi (OPS4) |

Tim memilih palang berlubang. Prototipe tiga buah diuji dulu. Ternyata palang sulit dilepas setelah lilin mengeras di sekitarnya, jadi bagian bawah palang dibuat lebih tipis. Setelah diperbaiki, seluruh set dibuat.

Perkiraan manfaatnya (angka ilustrasi). Biaya satu batang cacat D4 yang dikerjakan ulang Rp 1.500. Cacat diharapkan turun dari 4% menjadi 0,5%.

```
Biaya sebelum   = 3.000 x 4%   x Rp 1.500 = 120 x Rp 1.500 = Rp 180.000 per bulan
Biaya sesudah   = 3.000 x 0,5% x Rp 1.500 =  15 x Rp 1.500 = Rp  22.500 per bulan
Penghematan     = Rp 157.500 per bulan
Balik modal     = Rp 400.000 / Rp 157.500 = 2,5 bulan
```

Angka 0,5% adalah harapan, bukan hasil. Keputusan baru bisa dinilai setelah diukur. Kalau ternyata hasilnya 2%, penghematan menjadi Rp 90.000 per bulan dan balik modal sekitar 4,4 bulan. Masih layak, tetapi penting untuk tahu bedanya.

### Alat juga bisa gagal

Palang bisa bengkok, lubangnya membesar, atau satu palang hilang lalu diganti tusuk gigi "sementara". Karena itu tambahkan tiga hal: tempat simpan dengan bayangan bentuk untuk setiap palang, pemeriksaan singkat sebelum mulai produksi, dan aturan bahwa palang rusak disingkirkan dengan label, bukan ditaruh kembali.

## 9.5 Inspeksi di Sumber

Shingo membedakan beberapa jenis inspeksi. Perbedaannya terletak pada **kapan informasi sampai** dan **kepada siapa**.

**Inspeksi penyaringan** (judgment inspection) memisahkan yang baik dari yang buruk di ujung proses. Ia melindungi pelanggan, tetapi tidak mengurangi cacat yang dibuat.

**Inspeksi informatif** memberi umpan balik ke proses supaya penyebab diperbaiki. Ada beberapa bentuk: pemeriksaan oleh orang berikutnya (successive check), pemeriksaan oleh pekerja sendiri (self check), dan pemeriksaan statistik seperti control chart (bab 4).

**Inspeksi di sumber** (source inspection) memeriksa **kondisi** yang menyebabkan cacat, sebelum cacat terbentuk. Yang diperiksa bukan lilinnya, melainkan apakah syarat untuk lilin yang baik sudah terpenuhi.

| Penyaringan | Di sumber |
|---|---|
| Apakah warna lilin ini cocok dengan sampel? | Apakah bungkus pewarna sesuai kartu batch sebelum dituang ke panci? |
| Apakah sumbu lilin ini di tengah? | Apakah semua palang terpasang sebelum menuang? |
| Apakah lilin ini retak? | Apakah cetakan kering, bersih, dan suhu ruang dalam rentang yang disepakati? |
| Apakah beratnya 78 sampai 82 g? | Apakah takaran isi cetakan sudah dicek dengan timbangan pada cetakan pertama? |

Inspeksi di sumber hanya mungkin kalau kamu tahu hubungan antara kondisi dan cacat. Itu sebabnya bab 5 dan bab 8 datang lebih dulu. Tanpa bukti, daftar "kondisi yang diperiksa" hanya ritual.

### Pemeriksaan cetakan pertama

Satu praktik murah yang kuat: sebelum menuang seluruh batch, tuang atau ukur satu unit pertama, lalu periksa. Di industri disebut **first article inspection**. Untuk lilin, hasil akhirnya baru terlihat setelah dingin, jadi yang bisa dicek cepat adalah warna tetesan di kertas putih setelah mengeras, berat isi, dan suhu. Bila satu tetesan warnanya jelas berbeda dari kartu contoh, batch belum dituang dan masih bisa dikoreksi. Uji dulu apakah warna tetesan memang mewakili warna batang jadi. Jangan menganggapnya sama tanpa bukti.

### Mengapa memeriksa dua kali tidak otomatis lebih aman

Misalkan 1.000 batang, 5% cacat, berarti 50 batang cacat. Seorang pemeriksa menangkap 80% (angka ilustrasi).

```
Lolos satu pemeriksa  = 50 x (1 - 80%) = 10 batang
Lolos dua pemeriksa   = 50 x 20% x 20% =  2 batang (jika benar-benar independen)
```

Kenyataannya pemeriksaan kedua jarang independen. Pemeriksa kedua berpikir "sudah diperiksa yang pertama", pemeriksa pertama berpikir "nanti ada yang memeriksa lagi". Keduanya memakai cahaya dan definisi yang sama, sehingga cacat yang sulit dilihat oleh yang satu juga sulit dilihat oleh yang lain. Kalau tingkat tangkap masing-masing turun menjadi 65% karena saling mengandalkan, sisa lolosnya sekitar 6 batang, tidak jauh lebih baik dari satu pemeriksa yang fokus, dengan biaya dua kali.

Kalau butuh pemeriksaan ganda untuk risiko serius, beri tugas yang berbeda: orang pertama memeriksa warna, orang kedua memeriksa sumbu, atau yang kedua memeriksa sampel secara acak dengan alat berbeda.

### Berhenti ketika ada tanda

Inspeksi di sumber tidak berguna kalau tidak ada wewenang untuk berhenti. Sepakati aturan sederhana: siapa pun boleh berkata "tahan dulu". Tentukan juga apa yang terjadi setelah itu: siapa yang dipanggil, berapa lama keputusan boleh ditunda, dan siapa yang memutuskan lanjut. Tanpa jawaban ini, orang akan memilih diam. Budaya di balik wewenang ini dibahas di bab 10.

## 9.6 Memilih Risiko dengan FMEA Ringan

Kamu tidak bisa membuat poka-yoke untuk semua hal. **FMEA** (failure mode and effects analysis, analisis mode kegagalan dan dampaknya) membantu memilih. Intinya: daftar cara proses bisa gagal, apa akibatnya, apa sebabnya, dan bagaimana sekarang kita mendeteksinya.

Setiap kegagalan diberi tiga skor 1 sampai 10:

- **Severity** (keparahan): seberapa serius akibatnya. 10 berarti membahayakan keselamatan.
- **Occurrence** (kemunculan): seberapa sering terjadi.
- **Detection** (deteksi): seberapa sulit tertangkap sebelum sampai pelanggan. Perhatikan arahnya: 1 berarti hampir pasti tertangkap, 10 berarti hampir pasti lolos.

Perkalian ketiganya disebut **RPN** (risk priority number).

```
RPN = Severity x Occurrence x Detection
```

Contoh FMEA Pelita Jaya (semua skor ilustrasi):

| Mode kegagalan | Akibat | Sebab | S | O | D | RPN |
|---|---|---|---:|---:|---:|---:|
| Sumbu tidak di tengah | Nyala miring, dinding bolong, risiko meluber | Penahan bergeser | 8 | 5 | 3 | 120 |
| Warna beda antar batch | Retur dari toko | Takaran dari ingatan | 4 | 6 | 4 | 96 |
| Sumbu ukuran salah | Nyala terlalu besar atau padam | Rak sumbu tidak berlabel | 9 | 2 | 8 | 144 |
| Label salah varian | Pelanggan menerima barang keliru | Label mirip | 3 | 3 | 3 | 27 |
| Berat kurang | Pelanggan merasa dirugikan | Isi cetakan tidak dicek | 5 | 4 | 2 | 40 |

Yang menarik: "sumbu ukuran salah" jarang terjadi (O = 2), tetapi RPN-nya tertinggi karena parah dan hampir tidak terlihat dari luar. Data Pareto saja tidak akan menonjolkannya.

### Jangan terpaku pada RPN

RPN punya kelemahan. Skornya adalah penilaian, bukan pengukuran. Perkalian angka urutan juga bisa menipu: S=9, O=2, D=8 (144) dan S=4, O=6, D=6 (144) mendapat angka sama padahal yang pertama menyangkut keselamatan. Karena itu pakai aturan tambahan: **setiap kegagalan dengan severity 9 atau 10 ditangani, berapa pun RPN-nya.** Standar industri otomotif yang lebih baru juga sudah beralih dari RPN ke tabel prioritas tindakan; untuk usaha kecil, aturan tambahan di atas sudah memadai.

Cara mengisi yang sehat: isi bersama orang yang mengerjakan, tulis alasan singkat untuk setiap skor, dan jangan berdebat lama soal 6 atau 7. Yang penting urutannya masuk akal. Perbarui setelah ada perubahan bahan, alat, atau keluhan baru.

### Keselamatan kebakaran

Lilin adalah produk yang dinyalakan, dan parafin panas bisa terbakar. Kegagalan yang menyangkut keselamatan orang, di lantai produksi maupun di rumah pelanggan, tidak boleh ditimbang dengan balik modal. Contoh pencegahan: pemanasan tidak langsung dengan penangas air atau pemanas bertermostat, panci tidak ditinggalkan, tutup logam dan alat pemadam yang sesuai berada dalam jangkauan, dan semua orang tahu bahwa api dari lilin cair atau minyak **tidak boleh disiram air**. Untuk persyaratan resmi keselamatan kerja dan label peringatan produk, cek aturan terbaru dan tanyakan pihak yang berwenang.

## 9.7 Menangani Produk Gagal

Produk yang tidak memenuhi spesifikasi disebut **produk tidak sesuai** (nonconforming product). Sebaik apa pun pencegahan, produk seperti ini akan tetap ada. Risiko terbesarnya bukan kerugian bahan, melainkan tercampur kembali dengan produk baik dan sampai ke pelanggan.

### Empat langkah

1. **Pisahkan** saat itu juga, ke wadah berwarna mencolok di tempat yang jelas berbeda dari rak jadi.
2. **Beri label**: tanggal, batch, jenis cacat, jumlah, dan siapa yang menemukan.
3. **Putuskan** nasibnya pada waktu yang ditentukan, oleh orang yang ditunjuk.
4. **Catat** hasil keputusan, lalu masukkan ke data cacat.

Tanpa langkah 3, wadah cacat berubah menjadi gudang kedua. Sepakati misalnya bahwa wadah dikosongkan setiap sore.

### Lima pilihan keputusan

| Pilihan | Arti | Syarat |
|---|---|---|
| Kerja ulang (rework) | Diperbaiki sampai memenuhi spesifikasi | Caranya teruji, diperiksa ulang setelahnya |
| Lelehkan ulang | Bahan dipakai kembali | Kompatibel dengan resep, tidak tercemar |
| Jual sebagai mutu kedua | Dijual lebih murah dengan penjelasan jujur | Cacat hanya kosmetik, tidak memengaruhi keselamatan |
| Terima dengan persetujuan | Pelanggan diberi tahu dan setuju | Persetujuan tercatat sebelum dikirim |
| Buang | Tidak dipakai lagi | Untuk cacat berbahaya atau bahan tercemar |

Dua larangan. Pertama, cacat yang menyangkut keselamatan, seperti sumbu di dekat dinding atau sumbu salah ukuran, **tidak boleh** dijual sebagai mutu kedua. Kedua, produk mutu kedua tidak boleh dicampur ke kardus produk biasa dengan harapan tidak ketahuan.

### Hati-hati dengan lelehan ulang

Lilin terasa mudah diselamatkan karena bisa dilelehkan lagi. Ada biaya yang tersembunyi:

- Warna sisa memengaruhi warna batch baru.
- Sisa sumbu, debu, dan label harus disaring.
- Pemanasan berulang bisa mengubah sifat bahan dan aroma.
- Tenaga, energi, dan waktu cetakan terpakai dua kali.

Kumpulkan sisa per warna, batasi porsi bahan ulang dalam satu batch sesuai hasil uji, dan catat batch mana yang memakainya (ketertelusuran). Karena lelehan ulang terasa "tidak rugi", ia bisa membuat cacat tampak murah dan mematikan dorongan memperbaiki. Tetap hitung dan laporkan.

### Menghitung pilihan

Contoh (semua angka ilustrasi terpisah). Ada 100 batang cacat kosmetik D6 (gores atau cuil). Harga jual normal Rp 5.000 per batang. Biaya bahan per batang Rp 2.600. Pilihan:

- **A. Lelehkan ulang.** Bahan yang terselamatkan 90%, biaya tambahan tenaga dan energi Rp 700 per batang, hasil cetak ulangnya dijual normal (biaya bahan tambahan 10% dibeli baru).
- **B. Jual mutu kedua** seharga Rp 3.500, biaya pilah dan kemas Rp 200.
- **C. Buang.**

Bandingkan nilai bersih dari titik sekarang. Biaya yang sudah terlanjur keluar tidak bisa diubah (biaya hangus, lihat C02), jadi yang dibandingkan hanya uang masuk dan keluar mulai dari keputusan ini.

```
A: pendapatan         100 x Rp 5.000              = Rp 500.000
   bahan tambahan     100 x Rp 2.600 x 10%        = Rp  26.000
   tenaga dan energi  100 x Rp 700                = Rp  70.000
   nilai bersih                                   = Rp 404.000

B: 100 x (Rp 3.500 - Rp 200)                      = Rp 330.000

C:                                                = Rp 0
```

Sekilas A menang. Tetapi ada dua hal yang belum masuk. Pertama, A memakai waktu cetakan. Kalau cetakan sedang penuh pesanan, mencetak ulang 100 batang menggusur 100 batang baru. Kedua, B bisa menggerus penjualan produk normal kalau pembelinya sama. Kalau pabrik sedang sepi dan ada kapasitas, A masuk akal. Kalau pabrik sedang penuh, B bisa lebih baik, atau tunda A sampai sepi.

Perhatikan juga bahwa keputusan ini tidak pernah mengembalikan semua kerugian. Jalur terbaik tetap tidak membuat gorengan 100 batang itu sejak awal.

## 9.8 Ketika Cacat Sudah Sampai Pelanggan

Penanganan keluhan dasar sudah dibahas di C07 bab 5. Di sini tambahkan satu pertanyaan yang spesifik untuk pencegahan: **lapisan mana yang gagal?** Sebuah cacat yang sampai ke pelanggan telah menembus semua lapisan: kondisi kerja, poka-yoke, pemeriksaan sumber, dan pemeriksaan akhir. Untuk setiap lapisan, tanyakan mengapa ia tidak menangkapnya. Sering muncul jawaban seperti "lapisan itu memang tidak pernah ada untuk jenis cacat ini".

James Reason menggambarkannya sebagai **model keju Swiss**: setiap lapisan pertahanan punya lubang, dan kecelakaan terjadi ketika lubang-lubangnya kebetulan sejajar. Tujuan kita bukan satu lapisan sempurna, melainkan beberapa lapisan dengan lubang di tempat yang berbeda.

### Penarikan produk

Kalau cacatnya bisa membahayakan, keluhan satu orang bukan urusan satu orang. Kamu perlu tahu batch mana, dikirim ke siapa, dan berapa yang masih belum terpakai. Ini hanya mungkin kalau nomor batch ditulis di kemasan atau catatan pengiriman. Sepakati sebelum dibutuhkan: siapa yang memutuskan penarikan, bagaimana menghubungi toko, dan bagaimana barang dikumpulkan. Untuk kewajiban hukum kepada konsumen, cek aturan terbaru.

Kasus yang sering dikutip: pada 1982 beberapa orang di wilayah Chicago meninggal setelah mengonsumsi kapsul Tylenol yang telah dicampuri sianida oleh pihak yang tidak bertanggung jawab. Johnson & Johnson menarik produk dalam skala nasional, berkomunikasi terbuka, lalu memperkenalkan kemasan yang lebih sulit diusik tanpa ketahuan. Cacat itu bukan berasal dari pabrik, tetapi responsnya menunjukkan dua hal: pelindungan pelanggan didahulukan, dan perbaikan dibuat pada rancangan, bukan hanya pada peringatan.

## 9.9 Pencegahan di Studio Kanvas

Studio Kanvas (fiktif) adalah perusahaan software kecil yang sedang melebar ke media dan AI. Prinsip bab ini berlaku utuh, hanya bentuknya lain.

| Kesalahan | Poka-yoke atau inspeksi di sumber | Tingkat |
|---|---|---|
| Kode dengan bug masuk ke produksi | Uji otomatis wajib lulus sebelum bisa digabung | Menghentikan |
| Data pelanggan terhapus tidak sengaja | Penghapusan bisa dipulihkan selama beberapa hari | Membatasi kerugian |
| Kunci rahasia tersimpan di repositori | Pemindai rahasia menolak commit | Mencegah |
| Video terbit dengan nama klien salah | Nama diambil dari satu sumber data, bukan diketik ulang | Mencegah |
| Keluaran AI berisi klaim tanpa dasar | Daftar periksa fakta sebelum terbit, dengan sumber untuk setiap angka | Memperingatkan |

Perhatikan baris terakhir. Pemeriksaan fakta oleh manusia masih bergantung pada perhatian, jadi jangan menganggapnya aman hanya karena ada di daftar. Untuk keluaran model AI, kemampuan dan batasnya berubah cepat; cek yang terbaru sebelum memutuskan bagian mana yang boleh tanpa pemeriksaan manusia.

Di software, **environment** uji yang mirip produksi dan kemampuan mengembalikan versi sebelumnya (rollback) juga lapisan pertahanan. Keduanya tidak mencegah kesalahan, tetapi membuat kesalahan murah.

## 9.10 Membuat Pencegahan Bertahan

Banyak alat pencegah dipasang dengan semangat, lalu hilang dalam tiga bulan. Penyebab umum:

- Alat memperlambat kerja dan tidak pernah disesuaikan.
- Tidak ada yang bertanggung jawab merawatnya.
- Orang baru tidak tahu fungsinya.
- Produk berubah, alat tidak diperbarui.

Penangkalnya adalah membuat lembar standar satu halaman untuk setiap alat:

| Isian | Contoh untuk palang sumbu |
|---|---|
| Mencegah apa | Cacat D4 |
| Cara pakai | Pasang sebelum menuang, sumbu ditarik lewat lubang tengah |
| Cara tahu alat masih baik | Palang rata, lubang tidak melebar |
| Kapan diperiksa | Sebelum produksi pertama setiap hari |
| Siapa | Karyawan yang menyiapkan cetakan |
| Kalau rusak | Beri tanda, simpan terpisah, jangan diganti tusuk gigi |
| Ditinjau lagi | Saat cetakan atau ukuran produk berubah |

Setiap beberapa bulan, tanyakan: apakah alat ini masih dipakai? Kalau tidak, mengapa? Jawaban "karena merepotkan" adalah informasi perancangan, bukan bukti karyawan malas.

### Kebersihan dan tata letak sebagai pencegah

Sebagian kesalahan lahir dari meja yang penuh. Kalau bungkus pewarna untuk tiga batch tergeletak bersama, atau sumbu berbagai ukuran bercampur dalam satu kotak, tidak ada poka-yoke yang bisa sepenuhnya menyelamatkan. Menata tempat kerja (5S, bab 7) adalah dasar pencegahan: satu tempat untuk satu barang, label yang terbaca dari jarak kerja, dan hanya bahan batch yang sedang dikerjakan yang ada di meja.

Satu aturan sederhana yang patut dicoba disebut pembersihan lini (line clearance) di industri yang lebih ketat: sebelum berganti warna atau varian, singkirkan semua bahan, label, dan sisa dari batch sebelumnya, lalu cek dengan satu daftar pendek. Di pabrik lilin ini berarti panci dan alat tuang bersih dari warna sebelumnya, label lama tidak tertinggal, dan cetakan sudah diperiksa. Urutkan jadwal dari warna terang ke gelap bila memungkinkan, karena sisa warna gelap mengotori batch terang jauh lebih parah daripada sebaliknya.

### Mendesain produk yang lebih tahan salah

Pencegahan paling hulu terjadi saat merancang produk. Setiap varian tambahan adalah peluang tertukar. Tanyakan: apakah dua warna yang hampir sama benar-benar diminta pelanggan? Apakah tiga ukuran sumbu bisa menjadi dua tanpa menurunkan mutu nyala (harus diuji)? Apakah label bisa sama untuk beberapa varian dengan satu kode yang dicentang, atau justru itu membuat salah centang lebih mudah?

Mengurangi variasi yang tidak bernilai sering lebih murah daripada menjaga variasi tersebut dengan alat. Keputusan mengurangi varian menyangkut penjualan, jadi bahas dengan data pelanggan (bab 1), bukan hanya dari sisi kemudahan produksi.

## 9.11 Kesalahan di Luar Lantai Produksi

Banyak cacat yang dirasakan pelanggan tidak lahir di panci atau cetakan. Ia lahir saat pesanan diterima, dikemas, atau dikirim. Lilinnya sempurna, tetapi warnanya bukan yang dipesan, jumlahnya kurang, atau datang terlambat. Bagi pelanggan, itu tetap cacat.

### Menerima pesanan

Pesanan lewat telepon dan pesan singkat rawan salah dengar, salah ingat, dan salah salin. Penangkal yang murah:

1. Satu tempat pencatatan untuk semua pesanan, bukan tersebar di ponsel beberapa orang.
2. Formulir dengan kolom wajib: pelanggan, varian, warna memakai kode, jumlah dalam satuan yang disebut jelas, tanggal kirim, dan alamat.
3. Konfirmasi balik: kirim ringkasan ke pelanggan dan tunggu persetujuan sebelum masuk jadwal produksi.
4. Pesanan khusus ditandai berbeda agar tidak diperlakukan seperti pesanan rutin.

Satuan adalah jebakan klasik. "Sepuluh" bisa berarti sepuluh batang, sepuluh kotak, atau sepuluh lusin. Formulir yang memaksa memilih satuan adalah poka-yoke tingkat menghentikan, asalkan kolomnya memang tidak bisa dikosongkan. Di spreadsheet, daftar pilihan (data validation, dibahas di PRE3) bisa mencegah warna atau varian yang tidak ada diketik.

### Mengemas dan mengirim

Untuk pengemasan, metode jumlah tetap sangat berguna: baki bersekat, kardus yang hanya muat dengan jumlah benar, atau timbang kardus penuh dan bandingkan dengan rentang berat yang disepakati. Timbangan kardus akan menangkap satu batang yang hilang bila berat satu batang jauh lebih besar daripada variasi berat kardus. Untuk LP-80 isi 24 (angka ilustrasi terpisah), selisih satu batang sekitar 80 gram, sedangkan variasi total berat batang dan kardus jauh lebih kecil. Untuk barang yang sangat ringan, metode ini bisa tidak cukup peka, jadi uji dulu dengan sengaja mengurangi satu unit.

Untuk mencegah kardus tertukar, tempel label tujuan pada saat pengisian, bukan setelah semua kardus selesai dan tampak sama. Kerjakan satu pesanan sampai tertutup sebelum membuka yang lain.

### Serah terima antar orang

Informasi sering hilang di titik pergantian: karyawan pulang sebelum batch selesai dingin, atau Pak Hasan memberi perubahan secara lisan kepada satu orang saja. Kartu batch yang ikut barangnya menyelesaikan sebagian besar masalah ini. Isinya cukup: nomor batch, produk, warna, jumlah, jam tuang, lot bahan, langkah terakhir yang selesai, dan hal yang belum beres. Orang yang mengambil alih tidak perlu mengingat apa pun, cukup membaca.

## 9.12 Menguji Apakah Pencegahan Benar-Benar Bekerja

Alat baru terasa meyakinkan, dan perasaan itu bisa menipu. Ada tiga ujian.

**Ujian tantang** (challenge test). Sengaja lakukan kesalahannya dalam kondisi aman, lalu lihat apakah alat menolak atau memperingatkan. Coba pasang palang secara miring. Coba taruh lima batang di kemasan isi enam. Kalau alat meloloskan, rancangannya belum selesai. Jangan menguji dengan cara yang membahayakan, misalnya meninggalkan pemanas tanpa pengawasan.

**Ujian lapangan.** Bandingkan persentase cacat sebelum dan sesudah dengan definisi dan pemeriksa yang sama. Ingat bahwa cacat naik turun dengan sendirinya. Untuk contoh palang sumbu, empat minggu baseline 4% dan satu minggu sesudah 1% belum membuktikan apa pun. Kumpulkan beberapa minggu dan baca dengan control chart (bab 4).

**Ujian pemakaian.** Datang tanpa pemberitahuan pada hari ramai. Apakah alatnya dipakai? Kalau palang ditumpuk di sudut sementara tusuk gigi kembali, percobaanmu memberi jawaban: ada yang membuatnya tidak praktis. Tanyakan tanpa menyalahkan.

### Contoh pencatatan hasil

| Minggu | Batang dicetak | Cacat D4 | Persentase | Catatan |
|---|---:|---:|---:|---|
| Sebelum (rata-rata 4 minggu) | 750 per minggu | 30 | 4,0% | Tusuk gigi |
| Sesudah 1 | 750 | 14 | 1,9% | Dua palang longgar |
| Sesudah 2 | 750 | 7 | 0,9% | Palang diperbaiki |
| Sesudah 3 | 750 | 5 | 0,7% | Hari ramai, dipakai penuh |

Angka ilustrasi terpisah. Kolom catatan sama pentingnya dengan angka. Di sini kenaikan penghematan bukan hanya karena alat, melainkan karena perbaikan alat setelah dipakai. Poka-yoke jarang sempurna di versi pertama.

### Efek samping

Periksa juga akibat yang tidak diinginkan. Apakah palang menambah waktu pasang? Apakah meninggalkan bekas di permukaan atas lilin? Apakah membuat tuang kedua lebih sulit? Perbaikan yang menyelesaikan satu cacat sambil melahirkan cacat lain belum selesai. Ukuran penjaga seperti ini dibahas lagi di bab 10.

## 9.13 Menentukan Berapa Banyak yang Pantas Dibelanjakan

Tidak semua pencegahan layak dibeli. Cara berpikir sederhananya: bandingkan biaya pencegahan dengan kerugian yang diharapkan hilang, lalu pertimbangkan hal yang tidak masuk angka.

```
Kerugian diharapkan per bulan = volume x peluang cacat x biaya per cacat
Manfaat alat                  = kerugian sebelum - kerugian sesudah
Balik modal                   = biaya alat / manfaat bersih per bulan
```

Biaya per cacat harus jujur. Kalau cacat dilelehkan ulang, biayanya tenaga, energi, dan bahan yang hilang. Kalau lolos ke toko, tambahkan ongkos kirim pengganti dan waktu menangani. Kehilangan pelanggan sulit diberi angka; sebut secara terpisah daripada memaksakan angka karangan.

Lakukan analisis kepekaan: bagaimana kalau cacat ternyata hanya separuh dari yang kamu duga, atau alatnya hanya bertahan enam bulan? Kalau keputusan tetap sama di berbagai asumsi, kamu bisa bertindak dengan tenang. Kalau berubah total, ukur dulu baseline lebih lama. Untuk investasi mesin yang lebih besar, gunakan alat di OPS4 dan C03.

## Studi Kasus: Warna Marun yang Tertukar

Semua angka dalam kasus ini adalah **angka ilustrasi terpisah**.

Pelita Jaya membuat lilin merah dan marun. Kedua pewarna disimpan dalam botol plastik bening yang sama, dengan label tulisan tangan yang mulai pudar, di rak yang sama dekat panci. Pada suatu minggu menjelang pesanan besar, satu batch 200 batang yang seharusnya merah dicampur dengan pewarna marun. Kesalahan baru diketahui ketika lilin dikeluarkan dari cetakan keesokan harinya.

Pak Hasan menegur karyawan yang bertugas, Andi (nama fiktif), dan menambahkan aturan: "Baca label dua kali." Dina merasa itu belum cukup, tetapi tidak ingin membantah ayahnya di depan karyawan. Malamnya ia mengajak Pak Hasan melihat rak itu bersama, dan bertanya, "Kalau Ayah yang ambil botol ini sambil dipanggil orang di depan, apakah bisa tertukar?" Pak Hasan diam sebentar, lalu mengakui pernah tertukar juga, hanya tidak sampai dituang.

Dina menyiapkan hitungan. Dari 200 batang, 200 dilelehkan ulang. Batch itu tidak bisa dijual sebagai merah, tetapi bisa dilebur ke produksi marun berikutnya dengan porsi terbatas. Biaya tenaga dan energi mencetak ulang Rp 700 per batang, ditambah bahan tambahan 10% dari Rp 2.600 per batang.

```
Biaya lelehkan ulang = 200 x (Rp 700 + Rp 260) = Rp 192.000
```

Angka itu belum termasuk waktu cetakan yang terbuang pada minggu tersibuk dan risiko terlambat kirim.

Usulan perbaikan bertahap:

1. Wadah pewarna diganti dengan warna wadah dan bentuk berbeda untuk warna yang mirip.
2. Takaran pewarna ditimbang dan dibungkus per batch pada hari tenang, dicek orang kedua.
3. Kartu batch berwarna ditempel di panci. Bungkus hanya boleh dibuka bila warna kartunya sama.
4. Tetesan uji di kertas putih sebelum menuang, dibandingkan dengan kartu contoh.

**Pertanyaan diskusi:** Jenis kesalahan apa yang terjadi? Mana dari empat usulan yang bersifat mencegah, menghentikan, atau memperingatkan? Usulan mana yang harus dikerjakan dulu dan mengapa? Bagaimana menjaga supaya Andi tidak menjadi satu-satunya yang disalahkan? Bagaimana kamu meminta persetujuan Pak Hasan tanpa membuatnya merasa dikoreksi?

## Kesalahan Umum

- **Menyebut poster atau teguran sebagai poka-yoke.** Kalau orang masih bisa salah tanpa sadar, itu bukan poka-yoke.
- **Membuat alat sebelum tahu sebabnya.** Alatnya bisa rapi tetapi menjaga pintu yang salah.
- **Menambah pemeriksa sebagai jawaban pertama.** Biaya naik, cacat yang dibuat tetap.
- **Alat yang memperlambat.** Akan dilepas saat ramai, tepat ketika paling dibutuhkan.
- **Menganggap alat tidak bisa rusak.** Periksa alatnya juga.
- **Wadah cacat yang tidak pernah diputuskan.** Lama-lama tercampur dengan barang baik.
- **Menjual cacat keselamatan sebagai mutu kedua.** Tidak boleh, berapa pun penghematannya.
- **Menganggap lelehan ulang gratis.** Tenaga, energi, waktu cetakan, dan risiko mutu tetap ada.
- **Memakai RPN tanpa melihat severity.** Risiko parah yang jarang bisa tenggelam.
- **Menghukum orang yang melaporkan salah.** Besok kesalahan yang sama akan disembunyikan.

## Rangkuman

Kesalahan dan cacat tidak sama. Jarak di antara keduanya adalah kesempatan untuk memutus rantai dengan murah. Jenis kesalahan (slip, lapse, mistake, pelanggaran) menentukan penangkalnya, dan "lebih hati-hati" jarang menjadi penangkal.

Poka-yoke adalah rancangan yang mencegah, menghentikan, atau memperingatkan. Ide bisa dicari lewat metode kontak, jumlah tetap, dan urutan gerak. Alat terbaik murah, cepat, diuji pemakainya, dan gagalnya terlihat. Sebelum membuat alat, coba hilangkan langkah berisikonya.

Inspeksi di sumber memeriksa kondisi sebelum cacat terbentuk, dan hanya berguna kalau hubungan sebab-akibatnya terbukti. Pemeriksaan ganda tidak otomatis menggandakan perlindungan. FMEA membantu memilih risiko, dengan aturan bahwa severity tertinggi selalu ditangani.

Produk gagal harus dipisahkan, dilabeli, diputuskan, dan dicatat. Keputusan antara kerja ulang, mutu kedua, atau buang dibuat dari arus uang ke depan, kapasitas, dan risiko keselamatan.

## Glosarium

| Istilah | Arti |
|---|---|
| Error | Tindakan yang menyimpang dari yang seharusnya |
| Defect | Hasil yang tidak memenuhi spesifikasi |
| Slip | Niat benar, tindakan meleset |
| Lapse | Kegagalan ingatan, langkah terlewat |
| Mistake | Rencana yang keliru dijalankan dengan benar |
| Violation | Sengaja menyimpang dari aturan |
| Poka-yoke | Rancangan yang mencegah atau segera menampakkan kesalahan |
| Source inspection | Memeriksa kondisi penyebab sebelum cacat terbentuk |
| Jidoka | Berhenti otomatis atau manual saat muncul masalah |
| FMEA | Analisis mode kegagalan dan dampaknya |
| RPN | Severity x Occurrence x Detection |
| Nonconforming product | Produk yang tidak memenuhi spesifikasi |
| Rework | Kerja ulang sampai memenuhi spesifikasi |
| Traceability | Kemampuan menelusuri batch, bahan, dan tujuan kirim |

## Soal Latihan

### Bagian A: Konsep

**A1.** Jelaskan perbedaan kesalahan dan cacat dengan satu contoh dari usaha yang kamu kenal, lalu sebutkan satu cara menangkap kesalahannya sebelum menjadi cacat.

**A2.** Golongkan kejadian berikut sebagai slip, lapse, mistake, atau pelanggaran: (a) lupa menyalakan timer karena menerima telepon; (b) sengaja melewati penimbangan karena pesanan mendesak; (c) memakai resep lama karena tidak tahu resep sudah diganti; (d) menekan tombol varian yang salah padahal tahu varian yang benar.

**A3.** Mengapa label peringatan besar di rak pewarna belum tentu disebut poka-yoke?

**A4.** Jelaskan perbedaan inspeksi penyaringan dan inspeksi di sumber. Beri satu contoh masing-masing untuk usaha software.

**A5.** Mengapa dua pemeriksa berurutan tidak selalu dua kali lebih aman?

**A6.** Apa kelemahan RPN, dan aturan tambahan apa yang disarankan?

### Bagian B: Hitungan dan Penerapan

Semua angka **ilustrasi terpisah**.

**B1.** Sebuah usaha mencetak 2.500 batang per bulan. Cacat sumbu miring 6% dan biaya per cacat Rp 1.800. Sebuah jig seharga Rp 750.000 diharapkan menurunkan cacat ke 1%. Hitung penghematan per bulan dan lama balik modal. Berapa balik modalnya kalau cacat hanya turun ke 3%?

**B2.** Dari 1.500 batang, 4% cacat. Pemeriksa akhir menangkap 75%. Berapa batang cacat yang lolos? Kalau ditambah pemeriksa kedua yang independen dengan tingkat tangkap 75%, berapa yang lolos? Kalau karena saling mengandalkan tingkat tangkap keduanya turun menjadi 60%, berapa yang lolos?

**B3.** Hitung RPN dan tentukan urutan penanganan untuk: (a) sumbu salah ukuran S=9, O=2, D=7; (b) warna tidak seragam S=4, O=7, D=4; (c) kardus penyok S=2, O=6, D=2; (d) lubang atas S=6, O=4, D=3.

**B4.** Ada 60 batang cacat kosmetik. Pilihan A: lelehkan ulang, bahan terselamatkan 90%, tambahan tenaga dan energi Rp 800 per batang, bahan per batang Rp 2.600, hasilnya dijual Rp 5.000. Pilihan B: jual mutu kedua Rp 3.000 dengan biaya pilah Rp 250. Hitung nilai bersih keduanya, lalu sebutkan dua hal di luar angka yang bisa membalik keputusan.

**B5.** Rancang satu poka-yoke untuk kesalahan "kemasan isi 6 terisi hanya 5 batang". Sebutkan tingkatnya (mencegah, menghentikan, memperingatkan), metode deteksinya, dan cara mengetahui alatnya gagal.

### Bagian C: Kasus

**C1.** Sebuah usaha lilin aroma fiktif menerima dua keluhan bahwa nyala lilin terlalu besar dan wadah menjadi sangat panas. Pemilik ingin menambahkan stiker "jangan tinggalkan lilin menyala" dan menganggap masalah selesai. Stok dari batch yang sama masih ada di tiga toko. Susun langkah yang kamu usulkan, dari yang paling mendesak sampai pencegahan jangka panjang.

## Tugas Lapangan: Satu Poka-Yoke yang Benar-Benar Dipakai

Lakukan selama dua sampai tiga minggu.

1. Amati satu proses selama satu jam. Tulis minimal lima titik di mana kesalahan bisa terjadi.
2. Buat FMEA ringan untuk lima titik itu bersama orang yang mengerjakan.
3. Pilih satu risiko. Tulis kesalahan yang melahirkannya dan jenisnya.
4. Kumpulkan minimal tiga ide pada tingkat berbeda.
5. Buat prototipe termurah dan uji di sedikit unit dulu, tanpa mengorbankan keselamatan.
6. Catat jumlah cacat sebelum dan sesudah dengan definisi yang sama.
7. Buat lembar standar satu halaman untuk alatnya.

Sebelum mengubah apa pun di pabrik, bicarakan dengan ayahmu. Ilmu prosesnya ada pada beliau, dan beliau sering tahu mengapa sebuah langkah dilakukan dengan cara tertentu. Serahkan hasil berupa foto atau sketsa alat, angka sebelum dan sesudah, dan satu paragraf tentang apa yang tidak sesuai harapan.

## Bacaan Lanjutan

- Shigeo Shingo, *Zero Quality Control: Source Inspection and the Poka-Yoke System*.
- Don Norman, *The Design of Everyday Things*.
- James Reason, *Human Error*.
- Atul Gawande, *The Checklist Manifesto*.
- Taiichi Ohno, *Toyota Production System: Beyond Large-Scale Production*.
