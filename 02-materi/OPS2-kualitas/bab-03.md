# Bab 3. Pengumpulan Data Cacat

> OPS2 Manajemen Kualitas dan Perbaikan Proses. Bab ini membangun cara mengumpulkan data cacat yang bisa dipercaya: definisi, contoh foto, check sheet, pemeriksaan penilai, dan Pareto chart. Siapkan kertas, spidol, ponsel berkamera, spreadsheet, dan kalau bisa 30 batang lilin campuran yang baik dan yang gagal.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menyusun definisi cacat yang membuat dua orang memberi keputusan yang sama pada benda yang sama.
2. Membangun pustaka sampel dan foto, termasuk contoh batas, serta merawatnya.
3. Merancang check sheet yang sesuai dengan pertanyaan yang ingin dijawab, dan memilih jenis yang tepat.
4. Menentukan apa, kapan, dan berapa banyak yang diperiksa tanpa membuat data bias.
5. Menguji apakah penilai konsisten, termasuk menghitung persentase kesepakatan dan kappa.
6. Membuat Pareto chart menurut jumlah, biaya, dan keparahan, lalu memecahnya dengan stratifikasi.
7. Menjalankan pencatatan di tim kecil tanpa membuat karyawan merasa diawasi untuk disalahkan.

Kalau di akhir bab kamu bisa berkata, "Dalam dua minggu terakhir ada sekian cacat, paling banyak jenis ini, terutama dari sumber ini, dan saya percaya angkanya karena sudah diuji," tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Alokasikan dua sampai tiga minggu. Baca 3.1 sampai 3.3 dulu, lalu buat definisi cacat versi pertama bersama orang yang mengerjakan. Jangan menunggu definisinya sempurna. Setelah itu baca 3.4 sampai 3.6, jalankan check sheet selama minimal dua minggu produksi, dan sambil data berjalan, pelajari 3.7 sampai 3.9.

Kamu sudah mengenal check sheet dan diagram Pareto secara ringkas di C07 bab 5. Bab ini tidak mengulang dari nol. Fokusnya adalah bagian yang biasanya gagal di lapangan: kategori yang tumpang tindih, penilai yang tidak sepakat, lembar yang tidak diisi, dan Pareto yang menyesatkan karena datanya salah dibaca.

Keluhan pelanggan yang sudah kamu ubah menjadi ukuran di bab 2 (berat, warna, bentuk, waktu nyala) adalah bahan baku bab ini. Kalau spesifikasinya belum ada, pakai versi kasar dulu dan beri tanda "draf".

## 3.1 Mengapa Data Cacat Perlu Dirancang

Tanyakan kepada siapa pun di pabrik kecil, "Cacat apa yang paling sering?" Kamu akan mendapat jawaban cepat dan yakin. Masalahnya, ingatan manusia condong pada tiga hal: yang baru terjadi, yang paling menjengkelkan, dan yang paling dramatis. Satu wadah lilin yang tumpah minggu lalu akan diingat lebih kuat daripada lubang kecil yang muncul sepuluh kali sehari dan selalu diam-diam diperbaiki.

Data yang dirancang menjawab tiga pertanyaan yang tidak bisa dijawab ingatan:

- **Seberapa sering?** Angka per periode, dengan pembagi yang jelas.
- **Di mana dan kapan?** Cetakan, warna, shift, atau hari mana.
- **Apakah berubah?** Sebelum dan sesudah suatu tindakan.

### Data atribut dan data variabel

**Data atribut** (attribute data) adalah data yang berupa hitungan kategori: cacat atau tidak, jenis cacat apa, berapa buah. **Data variabel** (variable data) adalah hasil pengukuran di skala kontinu: berat dalam gram, waktu nyala dalam menit, suhu dalam derajat.

| Aspek | Atribut | Variabel |
|---|---|---|
| Contoh | Retak, warna belang | Berat 79,4 gram |
| Alat | Mata, contoh batas | Timbangan, termometer, penggaris |
| Biaya mengumpulkan | Murah dan cepat | Lebih lambat |
| Informasi per unit | Sedikit | Banyak |
| Kapan dipakai | Melihat jenis dan frekuensi masalah | Melihat pergeseran sebelum jadi cacat |

Keduanya saling melengkapi. Bab ini terutama mengurus data atribut. Bab 4 memakai keduanya untuk membuat control chart. Aturan praktisnya: kalau sesuatu bisa diukur dengan angka, catat angkanya, bukan hanya "lolos" atau "tidak". Berat 81,9 gram dan 80,0 gram sama-sama lolos, tetapi yang pertama sudah dekat batas.

### Cacat, unit cacat, dan peluang cacat

Tiga istilah ini sering tercampur.

- **Unit** adalah satu benda yang diperiksa, misalnya satu batang.
- **Cacat** (defect) adalah satu kekurangan yang melanggar definisi.
- **Unit cacat** (defective) adalah unit yang punya minimal satu cacat.
- **Peluang cacat** (defect opportunity) adalah jumlah jenis kekurangan yang diperiksa pada satu unit.

Tiga ukuran turunannya:

```
Proporsi unit cacat (p) = unit cacat / unit diperiksa
DPU (defects per unit)  = jumlah cacat / unit diperiksa
DPMO                    = jumlah cacat / (unit x peluang per unit) x 1.000.000
```

DPMO berarti defects per million opportunities, cacat per sejuta peluang. Ukuran ini populer lewat program Six Sigma. Untuk pabrik lilin kecil, p dan DPU sudah cukup. DPMO mudah dimanipulasi: dengan menambah "peluang" yang jarang gagal, angkanya terlihat membaik tanpa perubahan apa pun di lantai produksi. Kalau dipakai, tetapkan daftar peluangnya dan jangan diubah.

Contoh angka ilustrasi terpisah: dari 2.400 batang, ada 246 cacat pada 221 batang.

```
p    = 221 / 2.400 = 9,2%
DPU  = 246 / 2.400 = 0,103 cacat per batang
```

Selisih 246 dan 221 berarti sebagian batang punya lebih dari satu cacat. Kalau kamu melaporkan "tingkat cacat 10,3%", orang akan mengira 10,3% batang gagal, padahal 9,2%.

## 3.2 Definisi Cacat yang Operasional

**Definisi operasional** adalah definisi yang menyebut apa yang dilihat, bagaimana cara melihatnya, dan di mana batasnya, sehingga orang baru bisa menerapkannya. Deming banyak menekankan hal ini: tanpa cara ukur yang disepakati, sebuah kata seperti "bagus" tidak punya arti yang bisa diuji.

### Lima unsur definisi

1. **Nama**, pendek dan tidak bisa disalahartikan.
2. **Gejala yang terlihat**, bukan dugaan penyebab.
3. **Cara memeriksa**: jarak, cahaya, posisi, alat.
4. **Batas lolos**: angka atau contoh batas.
5. **Tindakan** saat ditemukan: pisahkan, kerjakan ulang, buang, atau tahan batch.

Perhatikan unsur kedua. "Cacat karena tuang terlalu panas" bukan definisi, karena mencampur gejala dengan tebakan sebab. Begitu sebab ditulis di kategori, data akan "membuktikan" tebakanmu dengan sendirinya. Catat gejalanya, cari sebabnya di bab 5.

### Contoh kamus cacat Pelita Jaya

Berikut kamus untuk LP-80 (angka dan batas ilustrasi terpisah). Berat mengikuti batas 78 sampai 82 gram yang dipakai sebagai contoh di OPS1.

| Kode | Nama | Gejala dan batas | Cara periksa | Tingkat |
|---|---|---|---|---|
| D1 | Retak | Garis retak terlihat dari 40 cm atau terasa oleh kuku, di bagian selain dasar | Putar batang di bawah lampu meja | Mayor |
| D2 | Lubang atau cekung atas | Lubang lebih lebar dari 3 mm atau cekung lebih dalam dari 2 mm | Lihat permukaan atas, pakai pengukur sederhana | Mayor |
| D3 | Warna beda | Lebih terang dari contoh batas terang, lebih gelap dari contoh batas gelap, atau belang | Bandingkan berdampingan di meja periksa | Mayor |
| D4 | Sumbu tidak di tengah | Jarak sumbu dari pusat lebih dari 3 mm | Templat lingkaran | Kritis bila sumbu dekat sisi |
| D5 | Berat di luar batas | Kurang dari 78 atau lebih dari 82 gram | Timbangan 0,1 gram | Mayor |
| D6 | Gores atau cuil | Gores lebih panjang dari 1 cm atau cuil di tepi | Lihat dari 40 cm | Minor |
| D7 | Label atau kemasan | Label miring lebih dari 3 mm, salah varian, atau kemasan sobek | Lihat | Minor |
| D8 | Lain-lain | Tidak masuk D1 sampai D7, tulis uraiannya | Sesuai uraian | Ditentukan |

Angka 3 mm dan 2 mm di atas hanya contoh cara menulis batas. Batas nyata harus datang dari kebutuhan pelanggan, keselamatan, dan kemampuan proses, serta disepakati dengan ayahmu.

### Aturan untuk kasus campur

Tentukan sejak awal apa yang terjadi kalau satu batang punya beberapa cacat. Dua pilihan yang sah:

- **Catat semua cacat.** Cocok untuk melihat jenis masalah. Jumlah cacat bisa lebih besar daripada jumlah unit cacat.
- **Catat cacat terberat saja.** Cocok kalau ingin satu unit dihitung sekali. Urutan keparahan harus ditulis.

Pilih satu dan tulis di lembar. Berganti aturan di tengah periode akan membuat angka naik atau turun tanpa perubahan nyata. Untuk tugas bab ini, saran: catat semua cacat, lalu catat jumlah unit cacat di kolom terpisah.

### Kategori harus saling terpisah dan cukup lengkap

Kategori yang baik **tidak tumpang tindih** (satu gejala masuk satu tempat) dan **lengkap** (hampir semua gejala punya tempat). "Permukaan jelek" dan "lubang" tumpang tindih. "Gagal cetak" terlalu luas karena bisa berarti retak, lubang, atau patah. Kalau D8 mencapai lebih dari sekitar 5 sampai 10% dari total selama dua minggu, buka catatannya dan buat kategori baru.

## 3.3 Sampel dan Foto Cacat

Kata-kata punya batas. Untuk warna, tekstur permukaan, dan gores, benda nyata jauh lebih jelas. Di pabrik kecil, pustaka sampel adalah cara menangkap penilaian yang sekarang hanya ada di mata ayahmu.

### Contoh batas

Untuk setiap cacat yang sulit dijelaskan, simpan pasangan:

- **Masih lolos**: cacatnya ada, tetapi pelanggan masih menerima.
- **Sudah gagal**: tepat di seberang batas.

Sampel "sempurna" dan sampel "rusak parah" tidak banyak membantu, karena tidak ada yang bingung soal keduanya. Yang dibutuhkan adalah sampel di daerah abu-abu.

Beri setiap sampel label: kode cacat, lolos atau gagal, tanggal, nama yang menyetujui, dan tanggal tinjau ulang. Simpan di kotak tertutup, jauh dari panas dan sinar matahari. Lilin bisa memudar, melunak, atau tergores, jadi sampel warna perlu diganti berkala. Tentukan interval dengan membandingkan sampel lama dengan batang baru dari resep yang sama.

### Membuat foto yang berguna

Foto membantu pelatihan dan komunikasi dengan supplier, tetapi tidak menggantikan sampel fisik untuk warna. Kamera dan layar mengubah warna. Aturan foto yang membuat gambar bisa dibandingkan:

1. Latar polos, warna netral, sama setiap kali.
2. Sumber cahaya sama, posisi sama, tanpa lampu kilat langsung.
3. Jarak dan sudut tetap. Tandai posisi ponsel dan benda dengan selotip di meja.
4. Sertakan penggaris di bingkai untuk skala.
5. Ambil dua foto: keseluruhan dan dekat.
6. Beri nama berkas berpola, misalnya `D2-gagal-2027-02-10.jpg`.

### Lembar cacat bergambar

Gabungkan foto menjadi satu halaman yang ditempel di meja periksa. Tiap baris berisi kode, nama, foto lolos, foto gagal, dan tindakan. Satu halaman saja. Kalau butuh tiga halaman, kategorinya mungkin terlalu banyak.

| Kode | Foto lolos | Foto gagal | Tindakan |
|---|---|---|---|
| D1 Retak | (tempel) | (tempel) | Pisahkan, kotak merah |
| D2 Lubang | (tempel) | (tempel) | Pisahkan, boleh tuang ulang sesuai SOP |
| D3 Warna | Lihat contoh fisik | Lihat contoh fisik | Tahan, panggil penanggung jawab |

### Melibatkan ahli

Ajak ayahmu memilah 30 batang menjadi "lolos", "gagal", dan "ragu". Minta ia menjelaskan alasannya sambil memegang batang, dan rekam suaranya kalau diizinkan. Batang di kelompok "ragu" adalah harta karun: di situ aturan yang selama ini tersirat muncul ke permukaan. Teknik menggali pengetahuan ini sudah kamu pelajari di OPS1.

Jangan datang membawa definisi jadi lalu memintanya setuju. Mulai dari bendanya. Orang yang ahli sering lebih mudah mengatakan "ini tidak boleh" daripada menulis aturan.

## 3.4 Merancang Check Sheet

**Check sheet** adalah formulir untuk mengumpulkan data di tempat kejadian dengan tanda hitung. Rancang dari pertanyaan, bukan dari contoh formulir orang lain.

### Mulai dari pertanyaan

| Pertanyaan | Kolom yang dibutuhkan |
|---|---|
| Jenis cacat apa yang paling banyak? | Jenis cacat, jumlah |
| Apakah berbeda menurut cetakan? | Set cetakan |
| Apakah berbeda pagi dan siang? | Waktu |
| Apakah warna tertentu lebih sering gagal? | Warna |
| Berapa proporsinya? | Jumlah unit dibuat atau diperiksa |

Kolom terakhir paling sering terlupa. Tanpa pembagi, 30 cacat minggu ini dan 20 cacat minggu lalu tidak bisa dibandingkan: mungkin minggu ini produksinya dua kali lipat.

### Empat jenis check sheet

**1. Lembar jenis cacat.** Baris berisi jenis, kolom berisi hari. Ini yang paling umum.

**2. Lembar lokasi cacat.** Gambar produk dari samping dan atas, lalu tandai titik tempat cacat muncul. Kalau tanda retak berkumpul di satu sisi, mungkin ada hubungannya dengan sisi cetakan atau arah aliran udara.

```
        Tampak atas              Tampak samping
          .  x                     +-----+
        x  (o)  .                  |  x  |
          .  .                     | xx  |
                                   |     |
        o = sumbu                  +-----+
        x = tanda cacat            dasar
```

**3. Lembar distribusi ukuran.** Untuk berat, buat kolom rentang dan beri tanda silang setiap kali menimbang. Bentuk tumpukan tanda adalah histogram sederhana.

| Berat (gram) | Tanda | Jumlah (ilustrasi) |
|---|---|---|
| di bawah 78 | | 1 |
| 78,0 sampai 78,9 | //// | 4 |
| 79,0 sampai 79,9 | //// //// //// / | 16 |
| 80,0 sampai 80,9 | //// //// //// //// / | 21 |
| 81,0 sampai 81,9 | //// /// | 8 |
| 82,0 ke atas | | 0 |

**4. Lembar ya atau tidak (checklist).** Daftar langkah yang harus dilakukan, misalnya timbangan diperiksa pagi hari. Ini mencatat kepatuhan proses, bukan cacat, tetapi berguna untuk dibaca berdampingan.

### Contoh lembar harian Pelita Jaya

```
CHECK SHEET CACAT LP-80         Tanggal: ______   Warna: ______
Set cetakan: A / B / C          Waktu tuang: Pagi / Siang
Nama pengisi: ______            Batang dibuat: ______   Diperiksa: ______

Jenis                       Tanda                       Jumlah
D1 Retak                    ______________________      ____
D2 Lubang/cekung            ______________________      ____
D3 Warna beda               ______________________      ____
D4 Sumbu tidak di tengah    ______________________      ____
D5 Berat di luar 78-82 g    ______________________      ____
D6 Gores/cuil               ______________________      ____
D7 Label/kemasan            ______________________      ____
D8 Lain-lain: ______        ______________________      ____

Unit cacat (batang dengan minimal satu cacat): ____
Catatan kejadian tidak biasa: ______________________________
```

Baris "kejadian tidak biasa" tampak sepele, tetapi akan sangat berharga di bab 4 dan 5. Ketika angka melonjak, catatan "parafin dari drum baru" atau "listrik mati 20 menit" menghemat berhari-hari tebakan.

### Aturan desain yang membuat lembar diisi

- Satu halaman, satu pena, bisa diisi dalam beberapa detik.
- Huruf besar, kotak lebar untuk tangan yang kena lilin atau sarung tangan.
- Ditaruh di tempat cacat ditemukan, pakai papan jepit dan pelindung plastik.
- Diisi **saat kejadian**, bukan direkap sore hari dari ingatan.
- Ada contoh gambar kode di bagian belakang.

Uji lembarnya selama satu hari, lalu tanyakan kepada pengisi: bagian mana yang membingungkan, kategori mana yang tidak pernah dipakai, dan apa yang tidak ada tempatnya. Perbaiki, beri nomor versi, lalu bekukan selama periode pengumpulan.

## 3.5 Apa yang Diperiksa dan Kapan

### Periksa semua atau sampel

**Inspeksi 100%** memeriksa setiap unit. **Sampling** memeriksa sebagian. Untuk usaha dengan ratusan batang per hari dan cacat yang terlihat mata, memeriksa semua saat pelepasan dari cetakan sering masuk akal, karena batang memang dipegang satu per satu. Untuk pengukuran yang lambat atau merusak, misalnya uji nyala sampai habis, hanya sampel yang mungkin. Uji nyala juga harus mengikuti aturan keselamatan: diawasi, di permukaan tahan api, dan jauh dari bahan yang mudah terbakar.

Ingat bahwa inspeksi 100% oleh manusia tidak sempurna. Orang lelah, pencahayaan berubah, dan perhatian turun setelah ratusan benda yang tampak sama. Mutu dibangun di proses, pemeriksaan hanya menyaring.

### Cara mengambil sampel tanpa bias

| Cara | Langkah | Risiko |
|---|---|---|
| Acak | Nomori posisi rak, pilih nomor dengan angka acak | Perlu sedikit persiapan |
| Sistematis | Ambil setiap batang ke-10 | Bermasalah kalau polanya berulang setiap 10, misalnya cetakan isi 10 |
| Berstrata | Ambil jumlah tertentu dari tiap cetakan atau warna | Perlu tahu kelompoknya |
| Asal ambil | Ambil yang paling dekat atau paling mudah | Hampir selalu bias |

"Asal ambil" adalah cara yang paling sering dipakai dan paling menipu. Tangan cenderung mengambil batang yang tampak rapi, atau yang berada di rak paling atas.

Jebakan sistematis layak diperhatikan. Kalau satu cetakan berisi 10 lubang dan kamu selalu mengambil batang ke-10, kamu selalu memeriksa lubang cetakan yang sama.

### Data yang tidak masuk

Cacat yang diperbaiki diam-diam tidak pernah tercatat. Batang yang pecah saat dilepas lalu langsung dilempar ke panci leleh ulang hilang dari data. Padahal itu kerugian nyata. Buat satu wadah "gagal" dan sepakati bahwa semua batang gagal masuk ke sana dulu, dihitung, baru dilelehkan.

Cerita terkenal tentang bias semacam ini datang dari Perang Dunia II. Ahli statistik Abraham Wald menganalisis letak kerusakan pada pesawat yang pulang dan mengingatkan bahwa pesawat yang tertembak di bagian lain mungkin tidak pernah pulang. Data yang ada di tangan sering hanya data yang lolos sampai ke tanganmu. Di pabrik, pertanyaannya: cacat apa yang tidak pernah sampai ke lembar, karena keburu dilelehkan, dikirim ke pelanggan, atau disembunyikan?

### Sumber data di luar pabrik

Cacat yang lolos muncul sebagai retur dan keluhan. Catat terpisah: tanggal, pelanggan, jenis cacat dengan kode yang sama, jumlah, nomor batch kalau ada. Jangan mencampurnya dengan data internal, karena penyebutnya berbeda. Bandingkan keduanya: kalau pelanggan sering mengeluh soal jenis yang jarang kamu temukan di dalam, pemeriksaanmu punya lubang.

## 3.6 Memastikan Penilaian Konsisten

Sebelum menganalisis, buktikan bahwa alat ukurnya, yaitu timbangan dan mata penilai, bisa dipercaya. Dalam industri, kegiatan ini disebut **analisis sistem pengukuran** (measurement system analysis).

### Memeriksa timbangan

Simpan benda acuan yang beratnya sudah dipastikan. Setiap pagi timbang, catat hasilnya, dan tetapkan batas. Contoh ilustrasi: acuan 100,0 gram, toleransi baca 99,8 sampai 100,2. Di luar itu, jangan menimbang produksi sebelum diperiksa. Periksa juga apakah timbangan rata, bebas getaran, dan tidak kena angin kipas.

### Uji kesepakatan penilai

Siapkan 40 sampai 50 batang, termasuk cukup banyak yang meragukan, beri nomor tersembunyi, dan minta dua orang menilai terpisah. Sertakan juga keputusan acuan dari ahli, yang tidak boleh dilihat penilai.

Contoh ilustrasi terpisah: 40 batang dinilai Penilai A dan Penilai B.

| | B: lolos | B: gagal | Total A |
|---|---|---|---|
| A: lolos | 22 | 2 | 24 |
| A: gagal | 4 | 12 | 16 |
| Total B | 26 | 14 | 40 |

**Persentase kesepakatan** adalah bagian batang yang mendapat keputusan sama.

```
Po = (22 + 12) / 40 = 0,85 atau 85%
```

Delapan puluh lima persen terdengar bagus. Tetapi dua orang yang menebak pun akan sering sepakat, apalagi kalau sebagian besar batang lolos. **Cohen's kappa** mengoreksi kesepakatan yang terjadi karena kebetulan.

```
Pe (kesepakatan kebetulan) = (24 x 26 + 16 x 14) / (40 x 40)
                           = (624 + 224) / 1.600 = 0,53
kappa = (Po - Pe) / (1 - Pe) = (0,85 - 0,53) / (1 - 0,53) = 0,68
```

Kappa 1 berarti sepakat sempurna, 0 berarti tidak lebih baik daripada kebetulan. Ambang "cukup baik" berbeda antar sumber. Sebagai pegangan kerja, banyak praktisi menginginkan di atas sekitar 0,7 sampai 0,75 sebelum mengandalkan data penilaian visual. Dengan 0,68, hasil di atas masih perlu perbaikan definisi.

### Bandingkan dengan acuan

Sepakat tidak sama dengan benar. Dua orang bisa sama-sama melewatkan cacat yang sama. Misalkan acuan Pak Hasan pada 40 batang tadi: 26 lolos dan 14 gagal. Penilai A menyebut gagal 16 batang: 12 memang gagal dan 4 sebenarnya lolos. Artinya A meloloskan 2 dari 14 batang gagal.

```
Lolos palsu (miss)        = 2 / 14 = 14%
Tolak palsu (false alarm) = 4 / 26 = 15%
```

**Miss** berarti cacat lolos ke pelanggan. **False alarm** berarti barang baik terbuang. Keduanya mahal, tetapi miss pada cacat kritis seperti sumbu dekat sisi jauh lebih berbahaya.

### Apa yang dilakukan dengan hasilnya

1. Lihat batang yang diperdebatkan bersama-sama.
2. Tentukan jawabannya, lalu jadikan sampel batas.
3. Perbaiki kata-kata di kamus cacat.
4. Periksa lingkungan: apakah lampu cukup, apakah latar membantu.
5. Ulangi uji dengan batang dan urutan baru, beberapa hari kemudian.

Bicarakan hasil sebagai masalah definisi, bukan sebagai nilai rapor orang. Kalau penilai merasa sedang diuji untuk dihukum, ia akan menebak apa yang diinginkan atasan.

## 3.7 Menyusun Pareto Chart

**Pareto chart** adalah diagram batang yang diurutkan dari terbesar ke terkecil, dilengkapi garis persentase kumulatif. Joseph Juran memakai nama ekonom Vilfredo Pareto untuk gagasan bahwa sebagian kecil sebab sering menanggung sebagian besar akibat. "80/20" hanya cara menyebut, bukan hukum yang harus muncul di datamu.

### Data dua minggu

Angka ilustrasi terpisah: 12 hari produksi, 200 batang per hari, total 2.400 batang, semua diperiksa saat dilepas dari cetakan. Terdapat 246 cacat pada 221 batang.

| Jenis | Jumlah | Persen | Kumulatif |
|---|---|---|---|
| D2 Lubang atau cekung | 74 | 30,1% | 30,1% |
| D1 Retak | 52 | 21,1% | 51,2% |
| D3 Warna beda | 38 | 15,4% | 66,7% |
| D4 Sumbu tidak di tengah | 31 | 12,6% | 79,3% |
| D6 Gores atau cuil | 22 | 8,9% | 88,2% |
| D5 Berat di luar batas | 14 | 5,7% | 93,9% |
| D7 Label atau kemasan | 9 | 3,7% | 97,6% |
| D8 Lain-lain | 6 | 2,4% | 100,0% |
| Total | 246 | 100% | |

Persen kumulatif dihitung dari jumlah yang belum dibulatkan, sehingga bisa berbeda 0,1 dari penjumlahan persen yang sudah dibulatkan.

```
D2  ############################## 74   30%
D1  #####################          52   51%
D3  ###############                38   67%
D4  ############                   31   79%
D6  #########                      22   88%
D5  ######                         14   94%
D7  ####                            9   98%
D8  ##                              6  100%
```

Empat jenis pertama mencakup hampir 80% cacat. Lubang dan retak saja sudah lebih dari separuh.

### Cara membuatnya di spreadsheet

1. Masukkan jenis dan jumlah dalam dua kolom.
2. Urutkan dari besar ke kecil, tetapi letakkan "lain-lain" paling bawah.
3. Kolom persen: jumlah dibagi total.
4. Kolom kumulatif: jumlah persen dari atas.
5. Sisipkan grafik kombinasi: batang untuk jumlah, garis pada sumbu kedua untuk kumulatif, dengan sumbu kedua berhenti di 100%.

Selalu tulis pada grafik: periode, jumlah unit yang diperiksa, aturan penghitungan (semua cacat atau cacat terberat), dan versi kamus cacat. Grafik tanpa keterangan itu tidak bisa dibandingkan dengan grafik bulan depan.

### Pareto menurut biaya

Jumlah bukan satu-satunya ukuran. Kerugian per cacat berbeda: batang berlubang bisa dituang ulang, sedangkan warna belang mungkin tidak bisa dipakai untuk warna yang sama. Perkiraan kerugian per cacat (ilustrasi terpisah, sudah termasuk bahan dan tenaga ulang):

| Jenis | Jumlah | Rp per cacat | Total Rp | Persen | Kumulatif |
|---|---|---|---|---|---|
| D3 Warna | 38 | 2.600 | 98.800 | 26,7% | 26,7% |
| D1 Retak | 52 | 1.800 | 93.600 | 25,3% | 51,9% |
| D4 Sumbu | 31 | 2.900 | 89.900 | 24,3% | 76,2% |
| D2 Lubang | 74 | 700 | 51.800 | 14,0% | 90,2% |
| D5 Berat | 14 | 1.200 | 16.800 | 4,5% | 94,7% |
| D6 Gores | 22 | 500 | 11.000 | 3,0% | 97,7% |
| D7 Label | 9 | 300 | 2.700 | 0,7% | 98,4% |
| D8 Lain | 6 | 1.000 | 6.000 | 1,6% | 100,0% |
| Total | 246 | | 370.600 | 100% | |

Urutannya berubah total. Lubang yang paling sering ternyata hanya peringkat keempat secara uang, karena mudah diperbaiki. Perhitungan biaya per unit ada di C02, dan konsep biaya mutu kamu pelajari di bab 1 matkul ini.

Hati-hati menghitung biaya per cacat kalau satu batang punya dua cacat: bahan batang itu jangan dihitung rugi dua kali. Cara sederhana: untuk Pareto biaya, bebankan kerugian batang pada cacat terberatnya.

### Pareto menurut keparahan

Beri bobot keparahan. Contoh bobot: kritis 9, tinggi 5, sedang 3, ringan 1. Skor adalah jumlah dikali bobot.

| Jenis | Jumlah | Bobot | Skor | Persen |
|---|---|---|---|---|
| D4 Sumbu | 31 | 9 | 279 | 27,1% |
| D1 Retak | 52 | 5 | 260 | 25,2% |
| D2 Lubang | 74 | 3 | 222 | 21,6% |
| D3 Warna | 38 | 5 | 190 | 18,4% |
| D5 Berat | 14 | 3 | 42 | 4,1% |
| D6 Gores | 22 | 1 | 22 | 2,1% |
| D7 Label | 9 | 1 | 9 | 0,9% |
| D8 Lain | 6 | 1 | 6 | 0,6% |

Skor total 1.030. Bobot adalah keputusan penilaian, bukan fakta, jadi tulis alasannya dan sepakati sebelum melihat hasil. Kalau bobot diubah sampai jenis favoritmu naik ke atas, Pareto hanya menjadi pembenaran.

### Memutuskan sasaran

Tiga Pareto memberi tiga jawaban: lubang (jumlah), warna (uang), sumbu (keparahan). Itu bukan kekacauan, itu informasi. Urutan keputusan yang masuk akal:

1. Cacat kritis yang menyangkut keselamatan ditangani dulu, berapa pun jumlahnya. Sumbu yang dekat sisi masuk di sini.
2. Dari sisanya, pilih yang gabungan uang dan frekuensinya besar.
3. Pertimbangkan kemudahan: masalah yang bisa diuji minggu ini sering layak didahulukan supaya tim merasakan hasil.

Untuk contoh ini, tim bisa mengerjakan dua hal: pemeriksaan posisi sumbu sebelum tuang (cepat, menyangkut keselamatan) dan penyelidikan retak (besar di uang dan jumlah).

## 3.8 Stratifikasi

**Stratifikasi** berarti memecah data menurut sumber yang mungkin, misalnya cetakan, waktu, warna, orang, atau lot bahan. Pareto memberi tahu jenis apa. Stratifikasi memberi tahu di mana.

Lubang 74 batang, dipecah menurut set cetakan. Tiap set mencetak 800 batang (ilustrasi terpisah):

| Set cetakan | Batang dicetak | Lubang | Proporsi |
|---|---|---|---|
| A | 800 | 12 | 1,5% |
| B | 800 | 49 | 6,1% |
| C | 800 | 13 | 1,6% |
| Total | 2.400 | 74 | 3,1% |

Set B menyumbang dua pertiga lubang. Ini jauh lebih berguna daripada "lubang 74". Pertanyaan berikutnya spesifik: apa yang berbeda pada set B? Ukurannya, posisinya di rak, urutan tuangnya, atau orang yang menanganinya?

Bandingkan dengan retak: set A 18, set B 17, set C 17. Retak merata, jadi set cetakan kemungkinan bukan sumber utamanya. Pecah lagi dengan cara lain, misalnya waktu tuang atau suhu ruang.

### Jebakan stratifikasi

- **Sel terlalu kecil.** Kalau data dipecah menurut cetakan, warna, waktu, dan orang sekaligus, tiap sel hanya berisi dua atau tiga cacat. Perbedaannya bisa kebetulan.
- **Faktor tercampur.** Kalau set B selalu dipakai oleh Pak Budi pada sore hari, kamu tidak bisa tahu apakah sebabnya cetakan, orang, atau sore. Untuk memisahkannya, atur giliran: dalam uji singkat, tiap orang memakai tiap set.
- **Menyalahkan orang.** Perbedaan antar orang sering berasal dari perbedaan alat, posisi kerja, atau latihan.

Stratifikasi menghasilkan dugaan. Pembuktiannya ada di bab 5 (akar masalah) dan bab 8 (eksperimen formulasi).

## 3.9 Menjalankan Pencatatan di Tim Kecil

### Rencana pengumpulan data

Sebelum mulai, isi satu halaman ini.

| Unsur | Isi contoh |
|---|---|
| Pertanyaan | Cacat apa yang paling sering pada LP-80 dan dari mana? |
| Data | Jenis cacat (atribut), batang dibuat, set cetakan, waktu |
| Definisi | Kamus cacat versi 1 |
| Siapa | Pengisi: petugas lepas cetak; peninjau: Dina |
| Kapan | Setiap batch, 2 minggu |
| Di mana | Meja lepas cetak |
| Cek keandalan | Uji 40 batang sebelum mulai, timbangan tiap pagi |
| Keputusan setelahnya | Pilih satu cacat untuk diselidiki |

Baris terakhir penting. Kalau tidak ada keputusan yang menunggu, data akan dikumpulkan lalu dilupakan, dan tim belajar bahwa mengisi lembar tidak ada gunanya.

### Membuat orang mau mencatat

- Jelaskan tujuannya: mencari masalah di proses, bukan mencari orang.
- Isi lembar bersama pada hari pertama.
- Tampilkan hasil tiap minggu di papan dan bicarakan lima menit.
- Ucapkan terima kasih saat ada yang melaporkan cacat.
- Jangan mengaitkan upah dengan jumlah cacat yang dilaporkan. Insentif seperti itu akan menurunkan angka di kertas, bukan di produk. Soal insentif dibahas di bab 10.

Kalau angka cacat naik di minggu pertama pencatatan, jangan panik. Sering kali bukan mutunya yang memburuk, tetapi orang mulai mencatat apa yang dulu dibiarkan.

### Memindahkan ke spreadsheet

Gunakan format **satu baris per batch per jenis cacat**, bukan tabel lebar penuh warna.

| Tanggal | Batch | Set | Waktu | Warna | Jenis | Jumlah | Batang dibuat |
|---|---|---|---|---|---|---|---|
| 2027-02-08 | 0208-1 | B | Pagi | Merah | D2 | 4 | 100 |
| 2027-02-08 | 0208-1 | B | Pagi | Merah | D1 | 2 | 100 |

Dengan format ini, pivot table bisa memecah data menurut apa saja. Perhatikan bahwa "batang dibuat" berulang pada tiap baris batch, jadi jangan dijumlahkan langsung. Simpan daftar batch dan jumlah produksinya di tab terpisah. Teknik pivot kamu pelajari di PRE3 bila perlu.

### Data di usaha software dan media

Studio Kanvas (fiktif) memakai logika yang sama. Kamus cacatnya: bug yang menghentikan fungsi utama, bug tampilan, salah ketik pada konten, dan revisi klien karena salah paham brief. Check sheet-nya adalah label pada alat pelacak tugas, contoh batasnya adalah tangkapan layar "boleh tayang" dan "tidak boleh tayang". Stratifikasinya menurut modul, jenis klien, atau tahap ditemukan. Jebakannya sama: bug yang diperbaiki diam-diam tidak pernah masuk data.

## 3.10 Contoh Terpandu: Dua Minggu Pertama

Cerita ini fiktif dan angkanya ilustrasi terpisah.

**Hari 1.** Dina mengajak Pak Hasan dan dua karyawan memilah 40 batang. Pak Hasan menunjukkan bahwa cekung kecil di atas masih boleh, tetapi lubang di dekat sumbu tidak boleh, karena api akan terganggu. Aturan itu tidak pernah tertulis. Dina menambahkan syarat "lubang dalam radius 1 cm dari sumbu selalu gagal" ke D2.

**Hari 2.** Uji kesepakatan memberi Po 85% dan kappa 0,68. Perdebatan terbanyak ada di warna. Dina membuat pasangan contoh batas fisik dan memindahkan meja periksa ke bawah lampu yang sama sepanjang hari.

**Hari 4.** Uji ulang dengan batang baru memberi kappa 0,79. Data resmi mulai dikumpulkan.

**Hari 6.** Lembar kosong di bagian "batang dibuat". Penyebabnya: pengisi tidak tahu angkanya sampai selesai. Dina memindahkan kolom itu ke bagian bawah dan menambahkan pengingat.

**Hari 10.** Karyawan melaporkan bahwa sebagian batang patah saat dilepas langsung masuk panci. Ditambahkan wadah merah di samping meja.

**Minggu 3.** Pareto dan stratifikasi menunjukkan lubang terkumpul di set B. Dina tidak langsung mengganti cetakan. Ia mencatat dugaan, memotret set B, dan menjadwalkan pemeriksaan untuk bab 5.

Perhatikan bahwa setengah waktu dipakai untuk membuat data bisa dipercaya. Itu bukan pemborosan. Itu syarat agar angka berikutnya layak dipakai mengambil keputusan.

## Membaca Hasil Bersama Tim

Data baru berguna kalau dibicarakan. Sediakan sepuluh menit setiap akhir minggu di meja periksa, dengan lembar asli dan satu grafik. Urutan yang bisa dipakai:

1. Sebutkan berapa batang dibuat dan berapa yang cacat.
2. Tunjukkan dua jenis teratas, dengan benda nyata di tangan, bukan hanya angka.
3. Tanyakan kepada yang mengerjakan: ada kejadian apa minggu ini yang mungkin terkait?
4. Tulis dugaan di papan dengan tanda "belum dibuktikan".
5. Sepakati satu hal yang akan dicek minggu depan dan siapa orangnya.

Perhatikan bahasanya. "Set B menghasilkan lubang lebih banyak, apa yang berbeda?" membuka pembicaraan. "Siapa yang pakai set B?" menutupnya. Kalau ayahmu punya penjelasan dari pengalaman, catat sebagai dugaan yang layak diuji lebih dulu. Pengalaman puluhan tahun sering menunjuk arah yang benar, dan data membantu memastikannya.

Kalau hasil minggu ini berbeda jauh dari minggu lalu, tahan dulu kesimpulannya. Naik turun kecil adalah hal biasa dalam proses apa pun. Cara menentukan mana yang perlu ditindak adalah isi bab 4. Sampai saat itu, simpan semua angka mingguan berurutan menurut tanggal, karena urutan waktu adalah informasi yang hilang kalau kamu hanya menyimpan total bulanan.

## Pertanyaan yang Sering Muncul

**Berapa lama data harus dikumpulkan sebelum membuat Pareto?** Tidak ada angka sakral. Dua minggu biasanya cukup untuk melihat jenis yang dominan kalau cacatnya sudah puluhan. Kalau total cacat baru sepuluh, urutannya masih bisa berubah oleh satu kejadian. Teruskan mengumpulkan.

**Bagaimana kalau karyawan tidak bisa atau tidak suka menulis?** Gunakan wadah terpisah per jenis cacat dengan foto di depannya. Karyawan cukup menaruh batang di wadah yang tepat, lalu satu orang menghitung saat batch selesai. Catat jumlah batch yang sama agar pembaginya tidak hilang.

**Perlukah aplikasi khusus?** Belum. Kertas di meja dan spreadsheet di akhir hari cukup untuk usaha kecil. Pindah ke formulir di ponsel setelah kategorinya stabil, karena mengubah aplikasi lebih merepotkan daripada mengubah kertas.

**Apakah foto boleh dikirim ke supplier atau pelanggan?** Boleh kalau berguna, tetapi periksa dulu bahwa foto tidak memperlihatkan resep, takaran, atau orang yang tidak ingin difoto. Untuk warna, kirim sampel fisik.

## Studi Kasus

### Kasus 1: Angka bagus yang menipu (fiktif, ilustrasi)

Pak Hasan senang: cacat turun dari 9% menjadi 3% dalam sebulan. Dina memeriksa lembar dan menemukan tiga hal. Pengisi lembar berganti dari Sari ke Budi di minggu ketiga. Sejak minggu itu, batang dengan lubang kecil "diratakan dengan setrika" sebelum dihitung. Kategori D6 Gores juga hilang dari lembar versi baru.

Pertanyaan: apa yang sebenarnya terjadi? Kemungkinan besar pengukurannya yang berubah, bukan prosesnya. Tindakan: uji kesepakatan ulang, sepakati apakah pengerjaan ulang dihitung sebagai cacat (sebaiknya ya, karena memakan waktu dan bahan), kembalikan D6, dan tandai titik pergantian versi pada grafik.

### Kasus 2: Retur yang tidak muncul di data (fiktif, ilustrasi)

Toko pelanggan mengembalikan 20 batang karena api cepat mati. Data internal tidak punya kategori untuk ini, karena waktu nyala tidak diperiksa di lantai produksi. Pelajaran: kamus cacat internal hanya menangkap yang bisa dilihat. Sifat fungsional seperti waktu nyala memerlukan uji sampel terjadwal dengan hasil berupa angka, bukan hanya lolos atau gagal.

## Kesalahan Umum

- Menulis sebab di nama kategori, misalnya "retak karena dingin".
- Tidak mencatat jumlah yang diproduksi, sehingga angka tidak bisa dibandingkan.
- Mencampur jumlah cacat dengan jumlah unit cacat.
- Mengisi lembar dari ingatan di akhir hari.
- Mengganti definisi di tengah periode tanpa menandainya.
- Membiarkan "lain-lain" membesar.
- Menganggap kesepakatan tinggi sebagai bukti benar, tanpa acuan.
- Membuat Pareto hanya berdasarkan jumlah, lalu mengabaikan cacat kritis.
- Menyimpulkan sebab dari Pareto atau stratifikasi.
- Memakai data untuk menghukum, lalu heran angkanya "membaik".

## Rangkuman

- Data cacat menjawab seberapa sering, di mana, dan apakah berubah. Ingatan tidak bisa.
- Definisi operasional menyebut gejala, cara periksa, batas, dan tindakan.
- Contoh batas fisik menangkap penilaian yang sulit ditulis. Foto membantu, tetapi tidak menggantikan untuk warna.
- Check sheet dirancang dari pertanyaan, selalu memuat pembagi dan konteks.
- Sampel harus bebas bias, dan cacat yang dilelehkan diam-diam harus ikut terhitung.
- Uji penilai dengan persentase kesepakatan, kappa, dan perbandingan dengan acuan.
- Buat Pareto menurut jumlah, biaya, dan keparahan.
- Stratifikasi menyempitkan tempat mencari, bukan membuktikan sebab.

## Glosarium

| Istilah | Arti |
|---|---|
| Check sheet | Formulir tanda hitung di tempat kejadian |
| Definisi operasional | Definisi yang bisa diterapkan konsisten oleh siapa saja |
| Defect | Satu kekurangan pada unit |
| Defective | Unit dengan minimal satu cacat |
| DPU | Jumlah cacat dibagi jumlah unit |
| DPMO | Cacat per sejuta peluang |
| Limit sample | Contoh fisik di batas lolos dan gagal |
| Kappa | Kesepakatan penilai setelah dikoreksi kebetulan |
| Miss | Barang cacat dinyatakan lolos |
| False alarm | Barang baik dinyatakan gagal |
| Pareto chart | Batang terurut dengan garis kumulatif |
| Stratifikasi | Memecah data menurut sumber |

## Soal Latihan

### A. Konsep

1. Mengapa "lilin jelek karena terlalu panas" bukan definisi cacat yang baik?
2. Apa bedanya defect dan defective? Kapan jumlah keduanya berbeda?
3. Mengapa sampel batas lebih berguna daripada contoh yang rusak parah?
4. Jelaskan mengapa kesepakatan 90% belum tentu berarti penilaian baik.
5. Sebutkan dua hal yang bisa membuat angka cacat turun tanpa perbaikan proses.
6. Mengapa lembar harus memuat jumlah batang yang dibuat?

### B. Hitungan dan Penerapan

**B1.** Satu minggu (ilustrasi terpisah): lubang 45, warna 30, sumbu 18, label 12, patah 9, lain-lain 6. Kerugian per cacat (Rp): lubang 700, warna 2.600, sumbu 2.900, label 300, patah 1.800, lain 1.000. Buat Pareto menurut jumlah dan menurut biaya. Apa sasaran pertama menurut masing-masing?

**B2.** Dua penilai memeriksa 50 batang: keduanya lolos 30, keduanya gagal 12, A lolos tetapi B gagal 5, A gagal tetapi B lolos 3. Hitung persentase kesepakatan dan kappa, lalu nilai hasilnya.

**B3.** Dari 500 batang, 41 batang cacat dengan total 53 cacat. Tiap batang diperiksa pada 4 peluang cacat. Hitung p, DPU, dan DPMO.

**B4.** Cetakan A, B, dan C masing-masing mencetak 800 batang dengan retak 20, 52, dan 24. Hitung proporsi tiap set dan total, lalu tulis dua penjelasan yang mungkin selain "cetakan B rusak".

**B5.** Rancang check sheet untuk mencatat cacat kemasan (label miring, salah varian, kotak penyok, segel lepas) di meja pengemasan. Tentukan kolom konteks dan pembaginya.

### C. Kasus

**C1.** Kamu menerima Pareto dari karyawan: "lain-lain 38%, lubang 25%, retak 20%, warna 17%". Apa yang kamu lakukan sebelum mengambil keputusan?

**C2.** Ayahmu berkata, "Saya sudah tahu lilin mana yang jelek, tidak perlu ditulis." Susun cara kamu menanggapinya dan langkah pertama yang tidak membuatnya merasa digantikan.

## Tugas Lapangan: Dua Minggu Data yang Bisa Dipercaya

Lakukan dengan izin ayahmu. Kalau belum bisa di pabrik, gunakan proses lain yang berulang, misalnya pengemasan pesanan atau pekerjaan Studio Kanvas.

1. Kumpulkan 30 sampai 50 benda campuran dan susun kamus cacat bersama ahli. Buat minimal tiga pasang contoh batas.
2. Jalankan uji kesepakatan dua penilai dengan acuan. Hitung Po, kappa, miss, dan false alarm. Perbaiki definisi bila perlu.
3. Rancang check sheet, uji satu hari, perbaiki, lalu bekukan.
4. Kumpulkan data minimal dua minggu produksi, termasuk jumlah yang dibuat.
5. Buat Pareto menurut jumlah dan menurut perkiraan biaya, lalu satu stratifikasi.
6. Tulis satu halaman: satu cacat yang akan diselidiki, alasannya, dan apa yang belum bisa dipercaya dari data ini.

Kirim kamus cacat, lembar, hasil uji, grafik, dan catatanmu kepada Claude sebagai dosen. Samarkan nama karyawan.

## Bacaan Lanjutan

- Kaoru Ishikawa, *Guide to Quality Control*. Pengantar klasik alat mutu termasuk check sheet dan Pareto.
- Joseph M. Juran dan kawan-kawan, *Juran's Quality Handbook*. Rujukan luas, baca bagian yang relevan saja.
- Douglas C. Montgomery, *Introduction to Statistical Quality Control*. Lebih teknis, berguna untuk bab 4.

Di bab berikutnya, data yang kamu kumpulkan dibaca menurut urutan waktu: mana naik turun yang wajar, mana tanda bahwa ada sesuatu yang berubah, dan apakah prosesmu mampu memenuhi spesifikasi.
