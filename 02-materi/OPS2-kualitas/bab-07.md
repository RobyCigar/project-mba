# Bab 7. Lean dan Tujuh Pemborosan

> OPS2 Manajemen Kualitas dan Perbaikan Proses. Bab ini melanjutkan pengenalan lean di C07 bab 9. Fokusnya: melihat seluruh aliran dari bahan sampai pelanggan, mengukurnya, lalu memperbaiki bagian yang paling banyak membuang waktu. Siapkan kertas A3, pensil, stopwatch, dan kesabaran.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan hubungan antara lean dan kualitas, serta mengapa pemborosan sering menyembunyikan cacat.
2. Menghitung takt time, lead time, dan rasio nilai tambah sebuah aliran.
3. Menggambar value stream map keadaan sekarang dan keadaan yang dituju untuk satu keluarga produk.
4. Menganalisis waktu tunggu dan gerak sia-sia sampai tingkat elemen kerja.
5. Merancang aliran yang lebih ramping dengan jalur FIFO, supermarket, dan kartu kanban sederhana.
6. Membuat 5S bertahan lewat standar visual, audit, dan kepemilikan area.
7. Membuktikan bahwa sebuah perbaikan benar-benar berhasil, bukan hanya terasa berhasil.

## Cara Belajar Bab Ini

Perkiraan waktu dua minggu. Baca 7.1 sampai 7.4, lalu hitung ulang peta Pelita Jaya di kertas sebelum melanjutkan. Setelah itu baru baca soal gerak, tunggu, dan 5S. Tugas lapangan butuh kamu berada di ruang produksi minimal dua kali, masing-masing sekitar setengah hari.

Semua angka tentang Pabrik Lilin Pelita Jaya di bab ini adalah **angka ilustrasi terpisah**. Pabriknya fiktif. Angka tersebut bukan standar industri, bukan resep, dan bukan gambaran pabrik keluargamu.

## 7.1 Pemborosan dan Kualitas Saling Menyembunyikan

Di C07 bab 9 kamu sudah mengenal **lean**, cara mengelola operasi dengan terus membuang hal yang memakai sumber daya tanpa menambah nilai bagi pelanggan, beserta tujuh pemborosan yang biasa disingkat TIMWOOD. Di OPS2 bab 1 sampai 6 kamu belajar memahami cacat dan memperbaikinya. Bab ini menghubungkan keduanya.

Hubungannya lebih erat dari yang terlihat. Bayangkan lilin dicetak hari Senin, lalu baru diperiksa dan dikemas hari Kamis. Kalau sumbunya miring karena dudukan longgar, kapan kamu tahu? Hari Kamis. Selama tiga hari itu mungkin sudah tiga batch lagi dibuat dengan dudukan yang sama. Antrean yang panjang menunda umpan balik, dan umpan balik yang tertunda melipatgandakan cacat. Penyebabnya pun makin sulit ditelusuri, karena ingatan tentang apa yang berbeda pada hari Senin sudah kabur.

Sebaliknya juga berlaku. Proses yang sering menghasilkan cacat memaksa orang menyimpan stok cadangan, membuat lebih banyak dari pesanan, dan menambah langkah pemeriksaan. Semua itu pemborosan. Jadi mengurangi stok antara bukan cuma soal uang, tetapi juga cara membuat masalah mutu muncul lebih cepat.

Pengibaratan yang sering dipakai dalam literatur lean: stok seperti air di sungai, masalah seperti batu di dasar. Air yang tinggi membuat kapal tetap lewat walaupun batunya banyak. Kalau air diturunkan sedikit demi sedikit, batu muncul satu per satu dan bisa disingkirkan. Kata kuncinya **sedikit demi sedikit**. Menguras semua stok sekaligus hanya membuat kapal kandas dan pelanggan kecewa.

### Ulang singkat tujuh pemborosan, lewat kacamata kualitas

Daftar lengkapnya ada di C07 bab 9. Yang baru di sini adalah pertanyaan kualitas untuk setiap jenis.

| Pemborosan | Pertanyaan kualitas yang perlu diajukan |
|---|---|
| Transportation | Di perpindahan mana lilin bisa tergores atau penyok? |
| Inventory | Berapa lama cacat bisa bersembunyi di tumpukan ini? |
| Motion | Gerakan mana yang membuat orang terburu-buru atau melewatkan langkah? |
| Waiting | Apa yang terjadi pada mutu selama barang menunggu (debu, panas, sentuhan)? |
| Overproduction | Kalau resep ternyata keliru, berapa banyak yang sudah terlanjur dibuat? |
| Overprocessing | Langkah apa yang dikerjakan untuk menutupi cacat dari langkah sebelumnya? |
| Defects | Di mana cacat dibuat, dan di mana baru ditemukan? |

Baris terakhir sangat penting. Jarak antara tempat cacat **dibuat** dan tempat cacat **ditemukan** adalah ukuran seberapa lambat pabrikmu belajar. Inspeksi di sumber akan dibahas di bab 9.

## 7.2 Takt, Lead Time, dan Rasio Nilai Tambah

Sebelum menggambar peta, kamu butuh tiga ukuran.

### Takt time

**Takt time** adalah irama yang diminta pelanggan: berapa lama waktu tersedia untuk menghasilkan satu unit agar permintaan terpenuhi. Kamu sudah bertemu istilah ini di C07 bab 2.

```
takt time = waktu kerja tersedia per hari / permintaan per hari
```

Pelita Jaya, untuk lilin pilar merah 80 gram (LP-80), punya angka ilustrasi terpisah berikut: permintaan 2.400 batang per bulan, 24 hari kerja, jam kerja 8 jam dengan 60 menit istirahat dan persiapan.

```
permintaan per hari = 2.400 / 24 = 100 batang
waktu tersedia      = 8 x 60 - 60 = 420 menit
takt time           = 420 x 60 / 100 = 252 detik per batang
```

Artinya, rata-rata satu batang LP-80 perlu "keluar" setiap 252 detik, atau 4,2 menit. Takt bukan target kecepatan tangan. Ia pembanding. Langkah yang waktu per unitnya lebih lama dari takt akan menjadi penghambat. Langkah yang jauh lebih cepat cenderung menumpuk hasil di depan langkah berikutnya.

Untuk proses batch, takt juga bisa dibaca per batch. Dengan batch 100 batang, permintaan setara satu batch LP-80 per hari.

### Process time, cycle time, dan lead time

- **Process time** (waktu proses) adalah lama barang benar-benar dikerjakan atau berubah di satu langkah.
- **Cycle time** adalah selang waktu antara dua hasil berturut-turut dari satu langkah.
- **Lead time** adalah waktu total dari titik awal sampai titik akhir yang kamu pilih, termasuk semua penantian.

Contoh sederhana: pendinginan satu batch butuh 240 menit (process time), tetapi kalau ada dua set cetakan yang bergantian, hasil bisa keluar lebih sering daripada setiap 240 menit (cycle time lebih pendek). Sementara itu satu batang lilin bisa butuh berminggu-minggu dari bahan datang sampai diterima toko (lead time).

### Rasio nilai tambah

**Process cycle efficiency**, sering disingkat PCE, membandingkan waktu yang bernilai dengan seluruh lead time.

```
PCE = waktu bernilai tambah / lead time x 100%
```

Angka ini hampir selalu mengejutkan, karena biasanya kecil sekali. Kecilnya bukan tanda orang malas. Sebagian besar waktu barang memang habis untuk menunggu, dan penantian itu tidak terlihat oleh orang yang sedang sibuk.

Jangan mengejar angka PCE tertentu dari buku atau internet. Yang berguna adalah membandingkan pabrikmu dengan dirinya sendiri, sebelum dan sesudah perbaikan.

### Kalau satu lini dipakai banyak produk

Pabrik lilin jarang hanya membuat satu produk. Takt per produk tetap berguna, tetapi bebannya harus dijumlahkan: panci, cetakan, dan orang yang sama dipakai bergantian. Caranya, kalikan permintaan harian tiap produk dengan waktu tangan per unitnya, jumlahkan, lalu bandingkan dengan waktu tersedia. Kalau LP-80 butuh 175 menit tangan sehari, sisa waktu tiga orang harus cukup untuk produk lain, waktu ganti warna, dan bersih-bersih. Perhitungan kapasitasnya mengikuti C07 bab 3. Peta aliran tetap dibuat per keluarga produk, sedangkan sumber daya yang dipakai bersama diberi tanda di peta.

## 7.3 Value Stream Mapping: Keadaan Sekarang

**Value stream** adalah seluruh rangkaian kegiatan, baik bernilai maupun tidak, yang membawa satu produk dari bahan sampai ke tangan pelanggan. **Value stream mapping** (VSM) adalah cara menggambarnya dalam satu lembar, termasuk aliran informasi.

Bedanya dengan flowchart yang kamu buat di OPS1 bab 4:

| Aspek | Flowchart | Value stream map |
|---|---|---|
| Cakupan | Langkah dalam satu proses | Dari bahan masuk sampai kirim |
| Stok antar langkah | Biasanya tidak digambar | Digambar dan dihitung |
| Waktu | Kadang ada | Wajib, dibuat garis waktu |
| Informasi (pesanan, jadwal) | Jarang | Digambar |
| Tujuan | Memahami urutan | Menemukan di mana waktu dan uang tertahan |

### Pilih satu keluarga produk

Jangan memetakan semua produk sekaligus. Pilih satu **keluarga produk**, yaitu produk yang melewati langkah yang sama. Pilih yang volumenya besar atau keluhannya paling sering, dan pakai data Pareto dari bab 3. Di contoh ini Dina, anak Pak Hasan, memilih LP-80 merah.

### Kumpulkan data dengan berjalan dari belakang

Cara yang sering dianjurkan: mulai dari rak kirim, lalu mundur ke bahan baku. Dengan mundur, kamu selalu bertanya "apa yang dibutuhkan pelanggan, dan dari mana datangnya?"

Di setiap titik, catat:

1. Siapa yang mengerjakan dan dengan alat apa.
2. Process time per batch.
3. Jumlah barang yang sedang menunggu sebelum langkah itu (hitung sendiri, jangan hanya bertanya).
4. Dari mana orang tahu apa yang harus dibuat (pesanan lisan, catatan, kebiasaan).
5. Frekuensi cacat atau kerja ulang di langkah itu, kalau ada datanya.

Hitung stok secara fisik. Orang sering meremehkan tumpukan yang sudah biasa dilihat.

### Data Pelita Jaya

Semua angka berikut ilustrasi terpisah, untuk satu batch 100 batang.

| Langkah | Pelaku | Process time per batch (menit) | Waktu tangan (menit) | Menunggu sebelum langkah |
|---|---|---|---|---|
| Timbang dan leleh | Pak Hasan | 60 | 25 | Parafin 96 kg |
| Warna dan aduk | Pak Hasan | 15 | 15 | Tidak ada |
| Tuang | Pak Hasan | 25 | 25 | Tidak ada |
| Dingin | Tanpa orang | 240 | 0 | Tidak ada |
| Lepas dan rapikan | Karyawan A | 50 | 50 | 200 batang |
| Periksa dan kemas | Karyawan B | 60 | 60 | 300 batang |
| Rak barang jadi (sebelum kirim) | - | - | - | 1.200 batang |

**Waktu tangan** (touch time) adalah bagian process time yang benar-benar menyita orang. Selama pendinginan tidak ada orang yang dibutuhkan, dan selama pelelehan Pak Hasan hanya sebagian waktu terlibat. Pelelehan tetap harus diawasi sesuai aturan keselamatan di OPS1 bab 8, jadi "tidak menyita tangan" bukan berarti boleh ditinggalkan.

### Mengubah stok menjadi hari

Di VSM, tumpukan diterjemahkan menjadi waktu:

```
hari persediaan = jumlah stok / pemakaian per hari
```

Untuk LP-80, pemakaian bahan per hari sekitar 100 batang x 80 gram = 8 kg parafin dan aditif. Di sini disederhanakan menjadi 8 kg parafin per hari.

| Titik stok | Jumlah | Pemakaian per hari | Hari persediaan |
|---|---|---|---|
| Parafin di gudang | 96 kg | 8 kg | 12 |
| Menunggu dirapikan | 200 batang | 100 batang | 2 |
| Menunggu dikemas | 300 batang | 100 batang | 3 |
| Barang jadi | 1.200 batang | 100 batang | 12 |
| Total | | | 29 |

Parafin di gudang mungkin juga dipakai produk lain. Kalau begitu, bagikan stok sesuai porsi pemakaian, dan tulis asumsinya di peta.

### Garis waktu dan PCE

Total process time satu batch adalah 60 + 15 + 25 + 240 + 50 + 60 = 450 menit. Satu hari kerja yang tersedia 420 menit.

```
lead time = (29 hari x 420 menit) + 450 menit
          = 12.180 + 450 = 12.630 menit, atau sekitar 30 hari kerja
PCE       = 450 / 12.630 = 3,6%
```

Pendinginan dihitung sebagai waktu bernilai karena lilin memang berubah selama itu. Kalau dihitung hanya waktu tangan (25 + 15 + 25 + 50 + 60 = 175 menit), rasionya lebih kecil lagi, sekitar 1,4%. Tidak ada pilihan yang "benar" secara mutlak. Tetapkan definisimu, tulis di peta, dan pakai definisi yang sama saat mengukur ulang.

Sederhananya: sebatang LP-80 menghabiskan sekitar sebulan di pabrik, padahal pekerjaan di atasnya kurang dari satu setengah hari kerja.

### Bentuk peta di kertas

Kamu tidak perlu perangkat lunak. Susunannya seperti ini:

```
[Supplier parafin] ---> (stok 12 hr) ---> [Leleh] -> [Warna] -> [Tuang] -> [Dingin]
                                                                              |
   [Toko pelanggan] <--- (stok 12 hr) <--- [Kemas] <- (3 hr) <- [Rapikan] <- (2 hr)

Informasi: pesanan toko -> WhatsApp ke Pak Hasan -> jadwal di kepala Pak Hasan -> lisan ke karyawan
Garis waktu: 12 hr | 450 mnt proses | 2 hr | 3 hr | 12 hr
```

Perhatikan baris informasi. Jadwal yang hanya ada di kepala satu orang adalah risiko yang dibahas di OPS1 bab 2, dan sekaligus sumber overproduction. Kalau tidak ada sinyal yang jelas, orang membuat lebih banyak "untuk jaga-jaga".

### Lembar pengumpulan data stok

Satu hitungan sehari bisa menipu, misalnya kalau kebetulan diambil sesudah pengiriman besar. Hitung pada jam yang sama di beberapa hari, lalu rata-ratakan. Contoh untuk rak sebelum pengemasan (ilustrasi terpisah):

| Hari | Jam hitung | Batang antre | Batch paling tua (hari) | Catatan |
|---|---|---|---|---|
| Senin | 16.00 | 350 | 4 | Akhir pekan tidak ada kemas |
| Rabu | 16.00 | 250 | 2 | |
| Jumat | 16.00 | 300 | 3 | Kardus habis setengah hari |

```
rata-rata = (350 + 250 + 300) / 3 = 300 batang
```

Kolom umur batch paling tua sering lebih jujur daripada jumlahnya. Ia menunjukkan apakah barang lama benar-benar diambil lebih dulu. Kolom catatan menangkap sebab yang akan kamu butuhkan saat menganalisis, seperti kardus habis.

Di spreadsheet, simpan satu baris per titik per hari, lalu ringkas dengan tabel pivot (PRE3). Jangan hanya menyimpan rata-ratanya, karena ayunan harian berguna saat menetapkan batas rak.

## 7.4 Membaca Peta: Di Mana Waktu Tertahan

Peta yang bagus langsung menunjukkan pertanyaan. Dari data Pelita Jaya:

- Barang jadi 12 hari. Apakah pelanggan memang butuh stok siap sebanyak itu? Warna apa saja isinya?
- Menunggu dikemas 3 hari. Mengapa, padahal kemas hanya 60 menit per batch?
- Parafin 12 hari. Berapa lama pemasok mengirim, dan seberapa sering terlambat? Perhitungannya ada di OPS3.
- Pendinginan 240 menit. Ini waktu proses, bukan antrean. Memotongnya tanpa uji berbahaya bagi mutu. Cara mengujinya ada di bab 8.

### Bukti dari Little's Law

**Little's Law** yang kamu pelajari di C07 bab 3 menghubungkan stok dalam proses (**WIP**, work in process), kecepatan keluaran, dan waktu di dalam sistem.

```
WIP rata-rata = keluaran rata-rata x waktu rata-rata di sistem
waktu         = WIP / keluaran
```

Stok setelah pencetakan di Pelita Jaya adalah 200 + 300 + 1.200 = 1.700 batang. Dengan keluaran 100 batang per hari, waktunya 17 hari, cocok dengan 2 + 3 + 12 di tabel. Rumus ini berlaku untuk rata-rata jangka panjang pada sistem yang relatif stabil. Kalau kamu menghitung sehari sebelum hari raya, hasilnya tidak mewakili.

Implikasinya praktis: kalau keluaran tidak berubah, **satu-satunya cara memendekkan lead time adalah mengurangi WIP**. Meminta orang bekerja lebih cepat tanpa mengurangi tumpukan tidak banyak mengubah apa pun.

### Bertanya "mengapa" pada setiap tumpukan

Gunakan 5 Why dari bab 5. Contoh untuk tumpukan menunggu dikemas:

1. Mengapa 300 batang menunggu dikemas? Karena pengemasan dilakukan dua atau tiga hari sekali.
2. Mengapa dua atau tiga hari sekali? Karena menunggu cukup banyak supaya "sekalian".
3. Mengapa harus sekalian? Karena menyiapkan meja dan mengambil kardus butuh waktu lama.
4. Mengapa lama? Karena kardus dan label disimpan di gudang belakang yang terkunci, dan kuncinya dibawa satu orang.

Akar masalahnya bukan kurang orang, melainkan bahan kemas yang jauh dan terkunci. Ini dugaan yang perlu diverifikasi: ukur berapa menit persiapan sebenarnya.

## 7.5 Waktu Tunggu

Ada dua jenis tunggu yang perlu dibedakan, karena obatnya berbeda.

| Jenis | Contoh | Obat yang biasa dipakai |
|---|---|---|
| Barang menunggu | Lilin menunggu dikemas | Kecilkan batch pindah, jadwalkan harian, batasi antrean |
| Orang menunggu | Karyawan menunggu cetakan kosong | Seimbangkan pekerjaan, siapkan tugas pengisi, atur urutan tuang |

Lean biasanya lebih mementingkan yang pertama. Orang yang sebentar menganggur sering lebih murah daripada barang yang menumpuk. Jangan menyelesaikan "orang menunggu" dengan cara menyuruh mereka membuat stok tambahan.

### Batch proses dan batch pindah

**Batch proses** adalah jumlah yang diolah sekali jalan, misalnya satu panci. **Batch pindah** (transfer batch) adalah jumlah yang dipindahkan ke langkah berikutnya. Keduanya tidak harus sama. Panci tetap 100 batang, tetapi lilin bisa dipindahkan ke meja kemas per 25 batang begitu selesai dirapikan.

Hitungan sederhananya, dengan angka ilustrasi terpisah: rapikan 30 detik per batang dan kemas 36 detik per batang.

| Cara | Kemas mulai setelah | Selesai seluruh 100 batang |
|---|---|---|
| Pindah per 100 batang | 50 menit | 50 + 60 = 110 menit |
| Pindah per 25 batang | 12,5 menit | 12,5 + 60 = 72,5 menit |

Selisihnya 37,5 menit, dan yang tak kalah penting, batang pertama diperiksa setelah belasan menit, bukan setelah 50 menit. Kalau pisau rapikan tumpul, ketahuan lebih cepat. Syaratnya, ada orang yang siap di meja kemas, dan jarak antarmeja pendek.

### Penjadwalan tuang

Kalau ada dua set cetakan, urutan tuang menentukan kapan orang menunggu. Contoh ilustrasi: set pertama dituang jam 08.30 dan dilepas jam 12.30. Set kedua dituang jam 13.00 dan baru dilepas jam 17.00, saat karyawan hampir pulang, sehingga dirapikan besok pagi dan menginap semalam di cetakan. Alternatifnya, set kedua dituang pagi setelah set pertama, misalnya jam 10.00, lalu dilepas jam 14.00. Kalau panci dan orang memungkinkan, antrean semalam hilang tanpa memotong pendinginan satu menit pun.

Sebelum mengubah jadwal, periksa apakah dua pelelehan berdekatan masih bisa diawasi dengan aman.

## 7.6 Gerak Sia-sia: Turun ke Tingkat Elemen

Di OPS1 bab 7 kamu sudah mengukur jarak antarstasiun. Gerak sia-sia juga terjadi **di dalam** satu stasiun: meraih, mencari, membalik, menaruh sementara lalu mengambil lagi. Untuk melihatnya, pecah satu siklus kerja menjadi **elemen kerja**, yaitu potongan terkecil yang masih bisa diukur.

Cara mengukurnya:

1. Jelaskan tujuannya kepada karyawan: mencari kesulitan di meja, bukan menilai orang.
2. Rekam video dengan izin, atau amati langsung.
3. Ukur minimal sepuluh siklus. Pakai median supaya satu gangguan tidak merusak angka.
4. Minta karyawan ikut menonton dan menunjukkan gerak yang menurutnya merepotkan.

Contoh di meja rapikan, per batang (ilustrasi terpisah):

| Elemen | Sekarang (detik) | Usulan (detik) | Perubahan |
|---|---|---|---|
| Meraih lilin dari keranjang di lantai | 5 | 3 | Keranjang dinaikkan setinggi meja |
| Mencari atau mengambil pisau | 4 | 0 | Pisau punya tempat di sisi tangan dominan |
| Merapikan dasar dan sumbu | 14 | 14 | Tidak diubah, ini yang bernilai |
| Membuang serpihan | 4 | 2 | Wadah serpihan di bawah lubang meja |
| Menaruh ke rak | 3 | 2 | Rak dipindah mendekat |
| Total | 30 | 21 | |

```
per batch 100 batang: sekarang = 3.000 detik = 50 menit
                      usulan   = 2.100 detik = 35 menit
hemat per bulan     = 15 menit x 24 hari = 360 menit = 6 jam
```

Enam jam sebulan tidak akan mengubah nasib perusahaan sendirian. Manfaat lainnya: punggung tidak membungkuk ratusan kali, pisau tidak tergeletak sembarangan, dan orang tidak terburu-buru. Keselamatan dan kenyamanan sering menjadi alasan yang lebih kuat daripada menit.

### Prinsip hemat gerak

- Barang yang dipakai setiap siklus berada dalam jangkauan lengan bawah.
- Hindari membungkuk dan meraih di atas bahu untuk gerakan berulang.
- Dua tangan bekerja bersama kalau bisa, jangan satu tangan hanya memegang. Jig penahan bisa menggantikan tangan itu.
- Bahan datang dari satu sisi dan keluar ke sisi lain.
- Alat kembali ke tempat yang sama tanpa perlu dicari.

### Pekerjaan standar

Setelah cara yang lebih baik ditemukan, tuliskan sebagai **standardized work** (pekerjaan standar): urutan elemen, waktu yang wajar, dan jumlah barang yang boleh ada di meja. Bentuk dokumennya sama seperti SOP satu halaman di OPS1 bab 6. Standar bukan alat memaksa. Ia titik pijak. Tanpa standar, kamu tidak tahu apakah hari ini lebih baik atau lebih buruk dari kemarin, dan perbaikan berikutnya tidak punya pembanding.

### Menyeimbangkan pekerjaan

Untuk melihat beban tiap orang, buat **grafik keseimbangan** (sering disebut yamazumi): satu batang per orang, tingginya total waktu tangan. Per batch LP-80 sekarang:

| Orang | Pekerjaan | Waktu tangan (menit) |
|---|---|---|
| Pak Hasan | Timbang, leleh, warna, tuang | 65 |
| Karyawan A | Lepas dan rapikan | 50 |
| Karyawan B | Periksa dan kemas | 60 |

Bebannya cukup merata dan jauh di bawah waktu tersedia 420 menit, karena orang yang sama juga mengerjakan produk lain. Ini temuan penting: **masalah lead time Pelita Jaya bukan kurang tenaga**. Menambah karyawan hanya menambah biaya, sedangkan tumpukan tetap ada.

## 7.7 Aliran, FIFO, dan Tarik

Setelah tahu di mana waktu tertahan, rancang cara mengalirkannya.

### Aliran kontinu di mana bisa

**Continuous flow** berarti barang berpindah ke langkah berikutnya segera, tanpa tumpukan. Di pabrik lilin, rapikan dan kemas adalah calon terbaik: keduanya kerja tangan, bisa diletakkan berdampingan, dan tidak dibatasi waktu fisika seperti pendinginan.

### Jalur FIFO berbatas

**FIFO** (first in, first out) berarti yang masuk duluan keluar duluan. Jalur FIFO berbatas adalah rak dengan kapasitas maksimum yang ditandai. Contoh: rak antara rapikan dan kemas hanya muat 100 batang. Kalau penuh, orang yang merapikan berhenti membuat dan membantu mengemas. Batas itulah yang membuat antrean tidak bisa tumbuh diam-diam.

FIFO juga membantu mutu dan penelusuran. Kalau batch lama selalu diproses lebih dulu, tidak ada lilin yang terlupakan di dasar tumpukan, dan kode batch dari OPS1 bab 5 tetap berguna.

### Sistem tarik dan supermarket

**Push** (dorong) berarti memproduksi berdasarkan perkiraan atau kebiasaan. **Pull** (tarik) berarti memproduksi ketika ada sinyal pemakaian. Di lean, **supermarket** adalah stok kecil yang jumlahnya ditetapkan, diisi ulang hanya sebanyak yang diambil.

Tidak semua produk cocok ditarik. Pembagian yang masuk akal:

| Jenis produk | Cara | Contoh fiktif |
|---|---|---|
| Laku rutin | Supermarket dengan batas | LP-80 putih dan merah |
| Musiman | Produksi berdasarkan ramalan dan pesanan | Warna khusus hari raya |
| Jarang atau kustom | Dibuat saat dipesan | Lilin untuk acara tertentu |

### Kartu kanban

**Kanban** adalah sinyal visual yang memberi izin untuk memproduksi atau memindahkan sejumlah barang. Di usaha kecil, kartu kertas atau dua wadah sudah cukup. Rumus jumlah kartu yang lazim:

```
jumlah kartu = (D x L x (1 + a)) / C
D = permintaan per hari
L = waktu pengisian ulang (hari)
a = cadangan pengaman (proporsi)
C = isi per wadah
```

Contoh ilustrasi terpisah untuk LP-80 jadi: D = 100, L = 2 hari, a = 0,25, C = 50.

```
jumlah kartu = (100 x 2 x 1,25) / 50 = 5 kartu
stok maksimum = 5 x 50 = 250 batang
```

Setiap kali satu keranjang 50 batang diambil untuk dikirim, kartunya pindah ke papan produksi. Kartu di papan adalah perintah kerja. Tidak ada kartu, tidak ada produksi.

Rumus ini titik awal, bukan hukum. Kalau pesanan datang bergerombol, 250 batang bisa habis sekali kirim. Periksa pola pesanan lebih dulu. Teori persediaan yang lebih lengkap ada di OPS3.

### Sistem dua wadah untuk bahan kecil

Untuk sumbu, label, dan kardus, **two-bin** sangat sederhana: dua wadah, pakai wadah pertama sampai habis, lalu pindah ke wadah kedua sambil memesan. Isi wadah kedua harus cukup selama menunggu kiriman. Contoh ilustrasi: pemakaian sumbu 100 per hari, pemasok mengirim dalam 6 hari, cadangan 2 hari.

```
isi wadah cadangan = 100 x 6 + 100 x 2 = 800 sumbu
```

Tulis di wadahnya: "Kalau kamu membuka wadah ini, pesan hari ini." Lengkapi dengan nama orang yang bertugas memesan.

## 7.8 Peta Keadaan yang Dituju

Peta **future state** menggambarkan aliran yang ingin kamu capai dalam tiga sampai enam bulan. Jangan menggambar pabrik impian lima tahun. Gambar langkah berikutnya yang bisa dicapai dengan orang dan uang yang ada.

Pertanyaan pemandunya:

1. Berapa takt, dan apakah tiap langkah sanggup?
2. Di mana aliran kontinu bisa dibuat?
3. Di mana masih perlu stok, dan berapa batas maksimumnya?
4. Di satu titik mana jadwal ditentukan?
5. Perbaikan apa yang harus terjadi lebih dulu (mutu, alat, gudang)?

Untuk Pelita Jaya, Dina mengusulkan angka berikut (ilustrasi terpisah).

| Titik stok | Sekarang | Dituju | Cara |
|---|---|---|---|
| Parafin | 96 kg (12 hari) | 48 kg (6 hari) | Pesan lebih sering, setelah dipastikan keandalan pemasok |
| Menunggu dirapikan | 200 batang (2 hari) | 50 batang (0,5 hari) | Jadwal tuang, rapikan di hari yang sama |
| Menunggu dikemas | 300 batang (3 hari) | 50 batang (0,5 hari) | Kardus di meja kemas, jalur FIFO |
| Barang jadi | 1.200 batang (12 hari) | 500 batang (5 hari) | Kanban, stop warna yang tidak laku |
| Total | 29 hari | 12 hari | |

```
lead time dituju = 12 x 420 + 450 = 5.490 menit, sekitar 13 hari kerja
PCE dituju       = 450 / 5.490 = 8,2%
```

Lead time turun lebih dari separuh tanpa mesin baru dan tanpa memotong pendinginan.

### Nilai uang yang dibebaskan

Stok adalah uang yang berhenti. Dengan angka biaya ilustrasi terpisah (barang jadi Rp 4.000 per batang, barang setengah jadi Rp 3.000 per batang, parafin Rp 30.000 per kg):

| Pengurangan stok | Jumlah | Nilai (Rp) |
|---|---|---|
| Barang jadi | 700 batang x 4.000 | 2.800.000 |
| Setengah jadi | 400 batang x 3.000 | 1.200.000 |
| Parafin | 48 kg x 30.000 | 1.440.000 |
| Total | | 5.440.000 |

Uang ini dibebaskan **sekali**, bukan setiap bulan, dan muncul bertahap saat stok benar-benar terpakai tanpa diganti. Jangan menyebutnya laba. Di laporan arus kas, ini penurunan persediaan seperti yang kamu pelajari di C01.

Selain kas, ada manfaat berulang: ruang lebih lega, lebih sedikit lilin berdebu, dan cacat ditemukan lebih cepat.

### Rencana tindakan bertahap

| Urutan | Tindakan | Penanggung jawab | Ukuran keberhasilan |
|---|---|---|---|
| 1 | Pindahkan kardus dan label ke dekat meja kemas | Karyawan B | Menit persiapan kemas |
| 2 | Batas 100 batang di rak rapikan ke kemas | Dina | Stok antre harian |
| 3 | Ubah urutan tuang | Pak Hasan | Batch menginap di cetakan |
| 4 | Kanban LP-80 jadi | Dina | Stok jadi dan pesanan terlambat |
| 5 | Tinjau pemesanan parafin | Dina dan Pak Hasan | Hari stok dan kehabisan bahan |

Perhatikan ukuran pada baris 4: dua sekaligus. Stok turun tetapi pesanan jadi terlambat bukanlah perbaikan. Selalu pasangkan ukuran utama dengan **ukuran penjaga** (counter-metric), yaitu ukuran yang akan memburuk kalau kamu memperbaiki dengan cara yang salah.

## 7.9 Membuat 5S Bertahan

Di C07 bab 9 kamu sudah mengenal 5S: Seiri (ringkas), Seiton (rapi), Seiso (resik), Seiketsu (rawat), Shitsuke (rajin), lengkap dengan cara memulainya. Pengalaman umum di banyak tempat: tiga S pertama terasa menyenangkan, lalu semuanya kembali berantakan dalam beberapa minggu. Bagian ini tentang dua S terakhir.

### Mengapa 5S luntur

| Gejala | Kemungkinan sebab | Tindakan |
|---|---|---|
| Alat kembali berserakan | Tempat yang ditentukan tidak enak dipakai | Pindahkan tempatnya, jangan salahkan orangnya |
| Audit hanya diisi asal | Skor tidak pernah ditindaklanjuti | Pilih satu temuan per minggu dan selesaikan |
| Hanya berjalan saat pemimpin hadir | Area tidak punya pemilik | Tunjuk pemilik area dengan nama |
| Waktu bersih tidak sempat | Tidak dijadwalkan | Masukkan 10 menit ke jam kerja |
| Barang baru tidak punya tempat | Tidak ada aturan untuk barang masuk | Barang baru diberi alamat sebelum disimpan |

Perhatikan baris pertama. Kalau orang terus menaruh pisau di tempat yang "salah", mungkin tempat itu sebenarnya yang benar. Dengarkan perilaku sebagai data.

### Standar visual yang bisa diperiksa siapa pun

Standar yang baik menjawab dalam lima detik: apakah area ini normal? Contoh:

- Foto "keadaan benar" di dinding stasiun, diambil setelah disepakati bersama.
- Bayangan alat di papan, sehingga alat yang hilang terlihat sebagai bayangan kosong.
- Garis batas pada rak antrean, sehingga kelebihan stok terlihat tanpa dihitung.
- Label wadah pewarna dengan kode yang sama dengan kartu resep.

### Audit yang ringan tetapi konkret

Ganti butir abstrak seperti "rapi" dengan pertanyaan ya atau tidak yang bisa diverifikasi.

| Butir pemeriksaan stasiun kemas | Ya/Tidak |
|---|---|
| Label dan kardus ada di rak yang ditandai | |
| Tidak ada barang tanpa label di meja | |
| Rak antrean tidak melewati garis batas | |
| Lantai bebas tetesan lilin dan serpihan | |
| Tidak ada barang mudah terbakar dekat sumber panas | |

Skornya persentase jawaban "ya". Catat butir yang paling sering "tidak", lalu buat Pareto seperti di bab 3. Butir teratas itu dicari sebabnya, bukan hanya dibersihkan lagi.

Butir keselamatan diperlakukan berbeda. Jawaban "tidak" pada butir kebakaran ditangani **saat itu juga**, tidak menunggu rekap mingguan, berapa pun skor totalnya.

### Peran pemilik area

Beri setiap area satu nama. Pemilik area bukan satu-satunya yang membersihkan. Tugasnya memastikan standar jelas, mengusulkan perubahan, dan melaporkan hambatan. Di tim 3 sampai 4 orang, satu orang bisa memegang dua area. Pemimpin ikut memegang satu, supaya 5S tidak terasa sebagai pekerjaan untuk bawahan saja.

### Rapat singkat di depan papan

5S dan aliran bertahan lebih baik kalau ada ritme pendek. Sepuluh menit seminggu di depan papan yang memuat tiga hal sudah cukup: skor audit, stok di rak antrean, dan satu masalah yang sedang dikerjakan beserta nama penanggung jawabnya. Mulai dengan pertanyaan "apa yang menyulitkanmu minggu ini?", bukan "siapa yang tidak membereskan?". Kalau sebuah usulan tidak bisa dijalankan, jelaskan alasannya, supaya orang tidak merasa idenya hilang begitu saja. Rapat harian dan peran karyawan dibahas lebih lengkap di bab 10.

## 7.10 Lean di Usaha Keluarga dan Usaha Jasa

### Bicara dengan ayah tanpa membuatnya merasa disalahkan

Kata "pemborosan" bisa terdengar seperti tuduhan, apalagi kalau yang menata pabrik selama puluhan tahun adalah ayahmu. Beberapa cara yang biasanya lebih diterima:

- Ganti "ini boros" dengan "barang ini menunggu berapa lama, ya, Pak?"
- Tunjukkan peta yang digambar bersama, bukan hasil jadi yang dipresentasikan.
- Akui alasan di balik stok. Stok besar sering lahir dari pengalaman pahit: pemasok terlambat, pesanan mendadak, harga naik. Tanyakan kejadiannya.
- Ajukan percobaan dengan jangka waktu dan jalan mundur: "Kita coba batas 500 selama sebulan. Kalau ada pesanan telat karena ini, kita kembali."

Alasan ayahmu sering benar untuk sebagian produk. Lean tidak berarti stok nol. Ia berarti stok yang jumlahnya **disengaja** dan alasannya diketahui.

### Peta aliran di Studio Kanvas

VSM juga berlaku untuk pekerjaan yang barangnya tidak terlihat. Studio Kanvas (fiktif) memetakan satu permintaan fitur kecil, dari klien bertanya sampai fitur dipakai (angka ilustrasi terpisah).

| Langkah | Waktu kerja (jam) | Menunggu sebelum langkah (hari kerja) |
|---|---|---|
| Menulis kebutuhan | 2 | 3 |
| Desain | 4 | 4 |
| Koding | 8 | 6 |
| Uji dan rilis | 2 | 5 |

```
waktu kerja = 16 jam
menunggu    = 18 hari x 8 jam = 144 jam
lead time   = 160 jam (20 hari kerja)
PCE         = 16 / 160 = 10%
```

Klien merasa timnya lambat, padahal yang lambat adalah antreannya. Obatnya sama: batasi jumlah pekerjaan yang berjalan sekaligus (**WIP limit**) seperti di C07 bab 10, dan selesaikan satu sebelum mulai yang lain.

### Batas penerapan lean

- **Permintaan sangat tidak menentu.** Stok cadangan yang lebih besar bisa masuk akal.
- **Pasokan rapuh.** Memangkas stok bahan tanpa pemasok cadangan meningkatkan risiko. Banyak perusahaan global memikirkan ulang stok cadangan setelah gangguan pasokan di masa pandemi.
- **Musiman kuat.** Produksi lebih awal untuk musim ramai bukan selalu overproduction, kalau dijadwalkan dengan sengaja dan punya batas.
- **Perbaikan tanpa pembagian manfaat.** Karyawan yang melihat hasilnya hanya beban tambahan akan berhenti memberi ide. Ini dibahas lebih jauh di bab 10.

## 7.11 Membuktikan Perbaikan

Perbaikan lean mudah terasa berhasil karena ruangan tampak rapi. Buktikan dengan data, memakai siklus PDCA dari bab 6.

| Tahap | Yang dilakukan di contoh Pelita Jaya |
|---|---|
| Plan | Hipotesis: kardus di meja kemas memangkas persiapan sehingga kemas bisa harian |
| Do | Coba dua minggu, catat menit persiapan dan stok antre tiap sore |
| Check | Bandingkan dengan dua minggu sebelumnya, periksa ukuran penjaga |
| Act | Jadikan standar, ubah, atau kembali ke cara lama |

Contoh catatan hasil (ilustrasi terpisah):

| Ukuran | Sebelum | Sesudah |
|---|---|---|
| Persiapan kemas per kali (menit) | 25 | 6 |
| Stok antre kemas rata-rata (batang) | 290 | 80 |
| Kardus kotor atau rusak (per minggu) | 2 | 3 |
| Lilin tergores (per 1.000) | 14 | 11 |

Ada baris yang memburuk: kardus rusak naik dari 2 ke 3. Dengan angka sekecil itu, bisa saja kebetulan. Jangan disembunyikan. Catat, amati dua minggu lagi, dan periksa apakah letak kardus baru terkena cipratan atau tertendang. Soal variasi wajar dibanding khusus, lihat bab 4.

Ingat juga bahwa orang cenderung bekerja lebih rapi saat tahu sedang diamati. Karena itu ukur lagi sebulan kemudian, ketika perhatian sudah berkurang.

## Studi Kasus: Gudang Penuh, Pesanan Tetap Telat

Pabrik Lilin Pelita Jaya dan semua detail berikut fiktif, dengan angka ilustrasi terpisah.

Sebuah toko menelepon: pesanan 400 batang LP-80 merah terlambat empat hari. Pak Hasan heran. "Gudang penuh lilin. Kok bisa telat?"

Dina menghitung isi rak barang jadi bersama Karyawan B. Hasilnya 1.200 batang, tetapi rinciannya mengejutkan:

| Isi rak | Jumlah (batang) | Umur stok |
|---|---|---|
| Ungu dan hijau (musiman lama) | 650 | Lebih dari 3 bulan |
| Putih | 450 | 1 sampai 3 minggu |
| Merah | 100 | Kurang dari 1 minggu |

Toko butuh 400 merah, tersedia 100. Stok besar tidak sama dengan stok yang tepat.

Ketika ditanya bagaimana warna ditentukan, Pak Hasan menjawab: "Kalau panci sudah kotor warna ungu, sekalian saja dihabiskan warnanya." Ia berniat menghemat waktu bersih panci. Akibatnya, 650 batang tertahan dan pewarna merah tertunda dipakai.

Dina tidak berdebat. Ia menghitung bersama ayahnya: 650 batang x Rp 4.000 = Rp 2.600.000 uang berhenti, sementara membersihkan panci sekitar 20 menit. Mereka sepakat pada tiga aturan percobaan selama enam minggu:

1. Warna diproduksi hanya kalau ada kartu kanban atau pesanan.
2. Urutan warna dalam sehari dari muda ke tua, sehingga bersih panci di antaranya lebih ringan.
3. Setiap Senin, Dina membaca stok per warna di papan.

Ukuran utama: hari stok barang jadi. Ukuran penjaga: pesanan terlambat dan cacat warna bercampur. Stok ungu dan hijau ditawarkan sebagai paket dengan harga khusus, setelah dipastikan harganya tidak di bawah biaya yang masih bisa dihindari (C02 membahas cara menghitungnya).

Pada minggu keempat, muncul dua batang putih bernoda merah muda. Penyebabnya bersih panci yang terburu-buru. Dina menambahkan satu butir pemeriksaan sebelum tuang warna muda, bukan menyalahkan orang.

Pertanyaan untuk dipikirkan:

1. Pemborosan apa saja yang terlihat di kasus ini, dan mana yang menjadi sumber bagi yang lain?
2. Niat Pak Hasan menghemat waktu bersih panci masuk akal. Dalam kondisi apa kebiasaannya benar?
3. Ukuran penjaga apa lagi yang akan kamu tambahkan?

## Pertanyaan yang Sering Muncul

**Apakah semua harus dipetakan sebelum boleh memperbaiki?** Tidak. Bahaya keselamatan dan perbaikan yang jelas serta murah (gantungan alat, memindahkan kardus) boleh langsung dilakukan. Peta dipakai untuk memilih perbaikan yang lebih besar.

**Seberapa akurat datanya harus?** Cukup untuk membedakan 2 hari dari 12 hari. Hitung stok pada tiga hari berbeda dan ambil rata-ratanya. Ketelitian dua desimal tidak perlu.

**Kalau produk banyak sekali, mulai dari mana?** Dari satu keluarga dengan volume atau keluhan tertinggi. Pelajarannya biasanya bisa ditiru ke produk lain.

**Apakah stok barang jadi selalu buruk?** Tidak. Ia melayani pelanggan yang ingin cepat. Masalahnya pada stok yang jumlah dan isinya tidak disengaja.

## Kesalahan Umum

- **Menggambar peta dari meja.** Peta yang dibuat dari ingatan biasanya menunjukkan proses yang seharusnya, bukan yang terjadi.
- **Hanya menghitung waktu kerja.** Sebagian besar lead time ada di tumpukan.
- **Memotong waktu proses yang menentukan mutu.** Pendinginan dipersingkat tanpa uji bisa menghasilkan retak.
- **Menjadikan lean alasan menekan orang.** Karyawan akan menyembunyikan masalah.
- **Menguras stok sekaligus.** Turunkan bertahap sambil memantau pesanan terlambat.
- **Menganggap menit yang dihemat sebagai uang.** Uang muncul hanya kalau waktu itu dipakai untuk hasil atau mengurangi biaya.
- **Berhenti setelah foto "sesudah".** Tanpa audit dan pemilik area, keadaan lama kembali.
- **Tanpa ukuran penjaga.** Satu angka membaik sambil angka lain diam-diam rusak.

## Rangkuman

Pemborosan dan kualitas saling menyembunyikan: antrean panjang menunda ditemukannya cacat, dan cacat memaksa stok cadangan. Takt time menunjukkan irama permintaan. Value stream map menampilkan proses, stok, dan informasi dalam satu lembar, lalu stok diubah menjadi hari persediaan untuk menghitung lead time dan rasio nilai tambah. Little's Law menegaskan bahwa lead time hanya turun kalau WIP turun atau keluaran naik. Waktu tunggu dikurangi dengan batch pindah kecil, jadwal yang lebih baik, jalur FIFO berbatas, dan sistem tarik. Gerak sia-sia ditemukan dengan memecah kerja menjadi elemen. 5S bertahan kalau standarnya terlihat, ditindaklanjuti, dan punya pemilik. Setiap perbaikan dibuktikan dengan data dan ukuran penjaga.

## Glosarium

| Istilah | Arti |
|---|---|
| Value stream | Seluruh kegiatan yang membawa produk dari bahan sampai pelanggan |
| Value stream mapping | Peta aliran barang, informasi, stok, dan waktu dalam satu lembar |
| Takt time | Waktu tersedia dibagi permintaan |
| Lead time | Total waktu dari awal sampai akhir, termasuk menunggu |
| Process time | Lama barang dikerjakan atau berubah pada satu langkah |
| Touch time | Waktu yang benar-benar menyita orang |
| PCE | Waktu bernilai tambah dibagi lead time |
| WIP | Barang yang sedang dalam proses |
| Batch pindah | Jumlah yang dipindahkan ke langkah berikutnya |
| FIFO | Yang masuk duluan keluar duluan |
| Pull | Produksi berdasarkan sinyal pemakaian |
| Supermarket | Stok terbatas yang diisi ulang sesuai yang diambil |
| Kanban | Kartu atau sinyal izin produksi atau pemindahan |
| Standardized work | Cara kerja terbaik saat ini yang ditulis |
| Counter-metric | Ukuran penjaga agar perbaikan tidak merusak hal lain |

## Soal Latihan

### A. Konsep

1. Jelaskan mengapa mengurangi stok antar langkah dapat membantu menemukan cacat lebih cepat.
2. Apa bedanya process time, cycle time, dan lead time? Beri contoh dari pabrik lilin.
3. Sebutkan tiga hal yang ada di value stream map tetapi biasanya tidak ada di flowchart.
4. Mengapa mengurangi "orang menunggu" dengan membuat stok tambahan merupakan kekeliruan?
5. Kapan produk lebih cocok dibuat saat dipesan daripada disimpan di supermarket?
6. Mengapa rasio nilai tambah sebaiknya dibandingkan dengan diri sendiri, bukan dengan angka dari tempat lain?
7. Apa fungsi ukuran penjaga? Beri satu pasangan ukuran utama dan penjaga.
8. Mengapa pisau yang terus diletakkan di luar tempatnya bisa menjadi informasi, bukan hanya pelanggaran?

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah.

**B1.** Permintaan 1.800 batang per bulan, 25 hari kerja, waktu tersedia 450 menit per hari. Hitung takt time dalam detik.

**B2.** Stok bahan 10 hari, barang setengah jadi 150 batang, barang jadi 600 batang. Pemakaian 75 batang per hari. Total process time 300 menit per batch, hari kerja 450 menit. Hitung total hari persediaan, lead time dalam menit, dan PCE.

**B3.** Barang dalam proses 360 batang, keluaran 90 batang per hari. (a) Berapa waktu rata-rata di sistem? (b) Kalau target waktunya 1,5 hari dengan keluaran sama, berapa WIP maksimum?

**B4.** Siklus kerja turun dari 40 detik menjadi 31 detik per batang. Volume 120 batang per hari, 24 hari kerja. Berapa jam dihemat per bulan? Sebutkan dua hal yang harus terjadi agar penghematan itu bernilai uang.

**B5.** Permintaan 80 unit per hari, waktu pengisian 3 hari, cadangan 20%, isi wadah 60. Berapa kartu kanban? Jelaskan arah pembulatannya.

**B6.** Audit stasiun dengan lima butir berskala 0 sampai 4 memperoleh 3, 2, 4, 1, dan 2. Berapa persentase skornya? Butir mana yang dikerjakan lebih dulu, dan informasi apa lagi yang kamu butuhkan sebelum memutuskan?

### C. Kasus

**C1. "Cetak sekalian."** Seorang pemilik usaha lilin fiktif selalu mencetak 500 batang tiap kali melelehkan warna apa pun, dengan alasan hemat gas dan waktu. Pemakaian warna itu 40 batang per minggu. Biaya per batang Rp 4.000. Hitung berapa minggu stok itu bertahan dan nilai stok rata-ratanya (anggap rata-rata setengah dari batch). Bandingkan dengan batch 120 batang. Data apa yang kamu perlukan sebelum menyarankan batch yang lebih kecil, dan bagaimana kamu menyampaikannya?

**C2. "Ruangan rapi, pesanan telat."** Sebuah bengkel fiktif menjalankan 5S dengan skor 95% selama dua bulan, tetapi pesanan terlambat naik dari 5% menjadi 12%. Sebutkan tiga kemungkinan penjelasan, data untuk menguji masing-masing, dan perubahan pada cara mereka mengukur perbaikan.

## Tugas Lapangan: Peta Aliran Satu Produk

> Minta izin ayahmu dan jelaskan bahwa yang dicari adalah barang yang menunggu, bukan orang yang salah. Jangan berdiri di jalur orang yang membawa bahan panas, dan pakai sepatu tertutup.

1. Pilih satu keluarga produk berdasarkan volume atau keluhan.
2. Berjalanlah dari rak kirim ke gudang bahan. Hitung sendiri stok di setiap titik pada tiga hari berbeda.
3. Catat process time dan waktu tangan minimal tiga batch.
4. Gambar peta keadaan sekarang, termasuk jalur informasi.
5. Hitung hari persediaan, lead time, dan PCE. Tulis definisimu.
6. Pilih satu stasiun, ukur sepuluh siklus elemen kerja, dan tanyakan kepada pelakunya apa yang merepotkan.
7. Gambar peta yang dituju untuk tiga bulan ke depan, lengkap dengan batas stok dan ukuran penjaga.
8. Jalankan satu perubahan kecil selama dua minggu, lalu ukur ulang.

Kirim kedua peta, tabel pengukuran, dan setengah halaman refleksi kepada Claude sebagai dosen. Tulis juga bagian mana yang tidak disetujui ayahmu dan alasannya, karena sering di situlah pengetahuan yang belum tercatat.

## Bacaan Lanjutan

- Mike Rother dan John Shook, *Learning to See*. Panduan praktis value stream mapping.
- Taiichi Ohno, *Toyota Production System*.
- James P. Womack dan Daniel T. Jones, *Lean Thinking*.
- Hiroyuki Hirano, *5 Pillars of the Visual Workplace*. Pembahasan rinci 5S.

Di bab berikutnya kamu akan menjawab pertanyaan yang sengaja ditunda di sini: bolehkah waktu pendinginan diubah, suhu tuang digeser, atau takaran disesuaikan? Jawabannya lewat eksperimen formulasi yang terkontrol.
