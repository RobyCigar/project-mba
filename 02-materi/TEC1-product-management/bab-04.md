# Bab 4. Prioritas: RICE, Kano, dan Trade-off

> TEC1 Product Management, bab 4. Bab 3 menetapkan arah: untuk siapa produk ini, hambatan apa yang dilawan, dan apa yang tidak dikerjakan. Bab ini menjawab pertanyaan sesudahnya: dari pekerjaan yang lolos saringan arah, mana yang dikerjakan lebih dulu. Discovery sudah dibahas di bab 2. Menyusun hasil prioritas menjadi roadmap dibahas di bab 5, menuliskan kebutuhan rinci di bab 6, dan metrik produk di bab 8. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan mengapa prioritas berarti memilih apa yang ditunda.
2. Membersihkan dan menyusun daftar kandidat sebelum menilainya.
3. Menghitung dan menafsirkan skor RICE, termasuk menguji kepekaannya.
4. Menggolongkan fitur dengan model Kano dari jawaban pengguna.
5. Menimbang biaya penundaan dan urutan pengerjaan.
6. Memasukkan kapasitas, ketergantungan, risiko, dan etika ke dalam keputusan.
7. Menjalankan rapat prioritas yang menghasilkan keputusan yang bisa dipertanggungjawabkan.

## Cara Belajar Bab Ini

Siapkan sembilan jam: empat jam membaca dan menghitung ulang, dua jam soal, tiga jam tugas lapangan. Siapkan daftar pekerjaan atau permintaan yang benar-benar sedang menunggu di usahamu. Kalau kamu tidak punya, pakai daftar Kanvas Pesanan di bab ini.

Kerjakan hitungan dengan tangan dulu, baru pindahkan ke lembar kerja. Tujuannya bukan hafal rumus, melainkan merasakan betapa mudah sebuah angka diubah oleh satu asumsi kecil.

## 4.1 Prioritas adalah Pilihan tentang yang Ditunda

Tim kecil selalu punya lebih banyak ide daripada jam. Studio Kanvas, dengan Raka, Sinta, dan Bayu, punya kira-kira 84 jam per bulan untuk Kanvas Pesanan (bab 3). Daftar permintaan mereka, bila semua dikerjakan, butuh berbulan-bulan. Jadi pertanyaannya bukan "apakah fitur ini bagus", karena banyak fitur bagus. Pertanyaannya "apakah fitur ini lebih bernilai daripada hal lain yang bisa dikerjakan dengan jam yang sama".

### Biaya peluang

Setiap "ya" adalah "tidak" bagi sesuatu yang lain. Bila Bayu menghabiskan enam minggu untuk mengimpor pesanan dari chat, selama enam minggu pengingat tanggal kirim tidak dibangun. Nilai pengingat yang hilang itu adalah biaya sebenarnya dari impor chat, walaupun tidak muncul di tagihan mana pun. C04 membahas biaya peluang sebagai konsep ekonomi; di sini ia menjadi alat harian.

### Gejala prioritas yang buruk

- Semua pekerjaan diberi label "penting".
- Banyak pekerjaan dimulai, sedikit yang selesai.
- Urutan berubah setiap ada orang yang mendesak.
- Tidak ada yang bisa menjelaskan mengapa sesuatu berada di urutan atas.
- Pekerjaan pemeliharaan selalu kalah sampai meledak sebagai gangguan.

Bila prioritasmu tidak membuat seseorang kecewa, kemungkinan itu belum prioritas.

### Siapa yang memutuskan

Alat di bab ini membantu diskusi, bukan menggantikan penanggung jawab. Seorang pemegang keputusan produk (bab 1) mengumpulkan masukan, menghitung, mendengar keberatan, lalu memutuskan dan mencatat alasannya. Bila keputusan dibuat dengan voting tanpa alasan, tidak ada yang bisa dipelajari dari hasilnya.

## 4.2 Menyiapkan Daftar Kandidat

Penilaian yang baik tidak bisa memperbaiki daftar yang berantakan. Sebelum menghitung, rapikan.

### Tulis sebagai masalah, bukan hanya solusi

"Tambah tombol kalender" lebih baik ditulis sebagai "admin tidak melihat pesanan yang jatuh tempo minggu ini". Rumusan masalah membuka lebih dari satu solusi: kalender, daftar harian, atau pengingat pagi. Bisa jadi solusi termurah bukan yang diminta.

### Saring dengan strategi

Terapkan daftar tidak dari bab 3 lebih dulu. Permintaan stok toko ritel tidak perlu diberi skor; ia sudah dijawab. Menilai hal yang sudah ditolak hanya membuka peluang ia menyelinap masuk karena angkanya tinggi.

### Gabungkan dan pecah

Gabungkan permintaan yang sebenarnya satu masalah. Pecah pekerjaan yang terlalu besar, sebab "modul pembayaran" mengandung beberapa keputusan terpisah: mencatat uang muka, menandai lunas, menagih, dan menerima pembayaran online. Dua yang pertama mungkin kecil dan bernilai, sedangkan yang terakhir besar dan penuh risiko.

### Kelompokkan jenis pekerjaan

Tidak semua pekerjaan bisa dibandingkan langsung. Pisahkan setidaknya tiga keranjang:

| Keranjang | Contoh | Cara memutuskan |
| --- | --- | --- |
| Kewajiban | Perbaikan celah keamanan, data hilang, aturan yang wajib dipatuhi | Dikerjakan, lalu diukur beratnya |
| Pertumbuhan nilai | Fitur yang menambah manfaat bagi pengguna | Diberi skor dan dibandingkan |
| Pemeliharaan | Pembaruan, pembersihan kode, pemantauan | Diberi jatah waktu tetap |

Jatah tetap untuk pemeliharaan, misalnya sebagian dari setiap periode (besarnya kamu tentukan dari pengalaman), mencegah pemeliharaan diadu dengan fitur baru dan selalu kalah. TEC3 membahas technical debt lebih lanjut.

Contoh daftar Kanvas Pesanan setelah dirapikan:

| Kode | Kandidat | Masalah yang dijawab |
| --- | --- | --- |
| A | Pengingat tanggal kirim | Pesanan terlewat |
| B | Impor pesanan dari chat dengan AI | Kerja ganda menyalin |
| C | Status pembayaran dan uang muka | Sisa bayar tidak jelas |
| D | Pilihan warna tema | Tampilan |
| E | Laporan bulanan | Pemilik ingin ringkasan |
| F | Multi-pengguna | Admin dan produksi berbagi daftar |

## 4.3 RICE

RICE adalah kerangka skor yang dipopulerkan tim produk Intercom. Huruf-hurufnya:

- **Reach (jangkauan):** berapa banyak orang atau usaha yang terdampak dalam satu periode.
- **Impact (dampak):** seberapa besar perubahan bagi tiap yang terdampak.
- **Confidence (keyakinan):** seberapa yakin kamu pada perkiraan di atas.
- **Effort (usaha):** berapa banyak kerja tim yang diperlukan.

Rumusnya:

```
Skor RICE = (Reach x Impact x Confidence) / Effort
```

### Menetapkan skala

Sepakati skala sebelum menilai, dan tulis. Contoh yang dipakai Studio Kanvas:

| Unsur | Satuan atau skala |
| --- | --- |
| Reach | Usaha aktif yang memakai fitur dalam satu kuartal |
| Impact | 3 sangat besar, 2 besar, 1 sedang, 0,5 kecil, 0,25 sangat kecil |
| Confidence | 100% ada data, 80% ada bukti kuat, 50% masih dugaan |
| Effort | Orang-minggu (satu orang bekerja 35 jam) |

Intercom memakai orang-bulan; satuan boleh diganti asal konsisten di seluruh daftar.

### Menghitung daftar Kanvas Pesanan

Reach berbasis perkiraan bahwa produk akan dipakai oleh sekitar 150 usaha pada kuartal tersebut (ilustrasi). Angka ini jauh di atas sasaran 30 usaha di bab 3, jadi anggap daftar ini disusun pada kuartal yang lebih kemudian, saat basis pengguna sudah tumbuh.

| Kode | Reach | Impact | Confidence | Effort | Skor |
| --- | --- | --- | --- | --- | --- |
| A | 120 | 2 | 80% | 3 | 64,0 |
| B | 60 | 2 | 50% | 8 | 7,5 |
| C | 100 | 2 | 80% | 4 | 40,0 |
| D | 150 | 0,25 | 100% | 1 | 37,5 |
| E | 90 | 1 | 80% | 5 | 14,4 |
| F | 40 | 3 | 50% | 6 | 10,0 |

Contoh perhitungan A:

```
(120 x 2 x 0,80) / 3 = 192 / 3 = 64,0
```

Urutan menurut skor: A (64,0), C (40,0), D (37,5), E (14,4), F (10,0), B (7,5).

### Membaca hasil dengan curiga

Pilihan warna tema (D) berada di urutan ketiga, hampir sama dengan status pembayaran. Bukan karena warna tema bernilai, melainkan karena murah dan menyentuh semua orang. RICE memberi hadiah besar kepada pekerjaan kecil. Pekerjaan kecil yang dampaknya sangat kecil bisa menumpuk dan menghabiskan kuartal tanpa mengubah apa pun bagi pengguna.

Cara menghadapinya:

- Tetapkan ambang dampak: pekerjaan berdampak 0,25 hanya dikerjakan sebagai pengisi, bukan inti.
- Tanyakan, "Apakah ini memajukan diagnosis di bab 3?" Warna tema tidak.
- Jangan menambah pekerjaan kecil hanya karena sisa jam ada, sebelum memastikan pekerjaan inti tidak molor.

### Menguji kepekaan

Skor hanya sekuat angka masukannya. Ubah satu asumsi dan lihat urutannya. Misalkan keyakinan atas pengingat (A) sebenarnya hanya 50% karena belum pernah diamati pemakaiannya:

```
A = (120 x 2 x 0,50) / 3 = 40,0
```

Kini A sama dengan C. Satu asumsi menghapus keunggulan 24 angka. Tindakan yang masuk akal bukan memperdebatkan angka, melainkan mencari bukti: amati lima usaha selama seminggu, atau kirim pengingat manual lewat pesan dan lihat apakah berguna.

Uji lain: bila usaha mengerjakan A sebenarnya 5 orang-minggu, bukan 3:

```
A = (120 x 2 x 0,80) / 5 = 38,4
```

A turun di bawah C. Perkiraan usaha biasanya terlalu optimis, terutama untuk hal yang belum pernah dikerjakan. TEC3 bab 2 membahas estimasi.

### Kesalahan khas pada tiap unsur

- **Reach** dihitung dari semua orang yang bisa, bukan yang benar-benar akan memakai.
- **Impact** diberi 3 pada semua ide milik sendiri. Paksa distribusi: tidak boleh semua 3.
- **Confidence** diberi 80% tanpa bukti. Buat aturan: 80% perlu menyebut bukti tertulis.
- **Effort** hanya menghitung koding, lupa desain, uji, dukungan, dan penulisan panduan.

### Tangga keyakinan

Keyakinan adalah unsur yang paling sering diisi asal. Ikat tiap tingkat pada jenis bukti yang bisa ditunjukkan:

| Bukti yang tersedia | Keyakinan |
| --- | --- |
| Pendapat tim saja | 50% |
| Cerita beberapa pengguna tentang kejadian nyata | 50% sampai 80% |
| Pengamatan pemakaian atau percobaan manual yang berhasil | 80% |
| Data pemakaian dari versi nyata atau pembayaran nyata | 100% |

Angka persen ini konvensi, bukan peluang yang terukur. Gunanya memaksa pertanyaan "tahu dari mana". Ucapan "saya akan pakai itu" berada jauh lebih rendah daripada perbuatan nyata, sebagaimana dibahas pada wawancara pelanggan di ENT1 bab 3.

### Menyusunnya di lembar kerja

Buat satu baris per kandidat dengan kolom: kode, masalah, reach, sumber reach, impact, confidence, bukti, effort, penilai, dan skor. Rumus skor hanya perkalian tiga kolom dibagi kolom effort; impact dan confidence diisi dari daftar pilihan supaya tidak ada nilai di luar skala. PRE3 sudah mengajarkan dasar lembar kerja. Dua kolom yang sering dilupakan justru paling berharga, yaitu sumber reach dan bukti. Tanpa keduanya, tiga bulan lagi tidak ada yang ingat mengapa sebuah angka berbunyi 120.

Jangan mengurutkan otomatis sebagai keputusan. Tambahkan kolom "keputusan" yang diisi tangan, beserta alasannya bila berbeda dari urutan skor.

### Perkiraan sebagai rentang

Bila ragu, tulis rentang dan hitung dua kali. Misalnya effort B antara 6 dan 12 orang-minggu:

```
B = (60 x 2 x 0,50) / 6  = 10,0
B = (60 x 2 x 0,50) / 12 = 5,0
```

Di kedua ujung B tetap di bawah, sehingga keputusan menundanya tidak bergantung pada ketepatan perkiraan. Itu kesimpulan yang kokoh. Bila kesimpulan berbalik di antara dua ujung rentang, kamu tahu di mana harus mencari informasi.

## 4.4 Model Kano

RICE menanyakan seberapa besar manfaatnya. Model Kano menanyakan jenis manfaatnya. Model ini dikembangkan Noriaki Kano dan rekan-rekannya pada 1980-an. Intinya: hubungan antara tingkat pemenuhan fitur dan kepuasan pengguna tidak selalu lurus.

### Kategori Kano

| Kategori | Bila ada | Bila tidak ada | Contoh pada Kanvas Pesanan |
| --- | --- | --- | --- |
| Wajib (must-be) | Dianggap biasa | Sangat kecewa | Data pesanan tidak hilang |
| Satu dimensi (one-dimensional) | Makin baik makin puas | Makin buruk makin kecewa | Kecepatan mencatat pesanan |
| Penarik (attractive) | Gembira, di luar harapan | Tidak kecewa | Ringkasan suara daftar kiriman |
| Tak peduli (indifferent) | Tidak berpengaruh | Tidak berpengaruh | Animasi saat menyimpan |
| Terbalik (reverse) | Justru tidak disukai | Disukai | Notifikasi iklan |

Ada juga kategori **dipertanyakan** (questionable), yaitu jawaban yang saling bertentangan, biasanya karena pertanyaan tidak dipahami.

Implikasi praktisnya:

- Fitur wajib tidak akan mendapat pujian, tetapi kekurangannya mematikan produk. Penuhi sampai cukup, lalu berhenti menyempurnakannya.
- Fitur satu dimensi layak disempurnakan bertahap.
- Fitur penarik bisa membedakan produk, asal dasar sudah kokoh.
- Fitur tak peduli sebaiknya tidak dibangun.

Kategori bisa bergeser seiring waktu: yang dulu penarik lama-lama menjadi wajib karena semua orang terbiasa.

### Pertanyaan berpasangan

Kano menanyakan dua hal untuk tiap fitur:

```
Fungsional   : Bagaimana perasaanmu kalau aplikasi BISA mengingatkan
               tanggal kirim?
Disfungsional: Bagaimana perasaanmu kalau aplikasi TIDAK BISA
               mengingatkan tanggal kirim?
```

Pilihan jawaban untuk keduanya: suka, memang seharusnya begitu (harap), netral, bisa menerima, tidak suka.

### Tabel penilaian

Jawaban fungsional di baris, disfungsional di kolom. Huruf: M wajib, O satu dimensi, A penarik, I tak peduli, R terbalik, Q dipertanyakan.

| Fungsional / Disfungsional | Suka | Harap | Netral | Terima | Tidak suka |
| --- | --- | --- | --- | --- | --- |
| Suka | Q | A | A | A | O |
| Harap | R | I | I | I | M |
| Netral | R | I | I | I | M |
| Terima | R | I | I | I | M |
| Tidak suka | R | R | R | R | Q |

Contoh membaca: pengguna menjawab "harap" untuk fitur yang ada dan "tidak suka" bila tidak ada. Perpotongan baris Harap dan kolom Tidak suka adalah M: fitur wajib.

### Menghitung dari banyak responden

Studio Kanvas menanyai 30 pengguna sasaran tentang dua fitur (ilustrasi):

| Fitur | M | O | A | I | R | Q |
| --- | --- | --- | --- | --- | --- | --- |
| Pengingat tanggal kirim | 14 | 9 | 3 | 3 | 0 | 1 |
| Saran harga dari AI | 1 | 3 | 11 | 12 | 2 | 1 |

Kategori terbanyak: pengingat adalah wajib (M), saran harga AI adalah tak peduli (I), disusul ketat oleh penarik (A).

Kategori terbanyak saja bisa menyesatkan bila suaranya terbagi. Cara tambahan, dikenal dari tulisan Berger dan rekan-rekan (1993), menghitung dua koefisien:

```
Koefisien puas    = (A + O) / (A + O + M + I)
Koefisien kecewa  = -(O + M) / (A + O + M + I)
```

R dan Q tidak dimasukkan.

```
Pengingat  : penyebut = 3 + 9 + 14 + 3 = 29
             puas   = 12 / 29 = 0,41
             kecewa = -23 / 29 = -0,79
Saran harga: penyebut = 11 + 3 + 1 + 12 = 27
             puas   = 14 / 27 = 0,52
             kecewa = -4 / 27 = -0,15
```

Pengingat: ketiadaannya sangat mengecewakan (-0,79). Saran harga bisa menyenangkan sebagian orang (0,52), tetapi hampir tidak ada yang kecewa bila tidak ada. Urutan yang masuk akal: pengingat dahulu. Saran harga adalah kandidat eksperimen kemudian, apalagi mengingat risiko memberi saran harga yang keliru.

### Batas model Kano

- Orang sering tidak tahu perasaannya terhadap hal yang belum pernah dipakai. Tunjukkan gambar atau tiruan sederhana.
- Pertanyaan ganda terasa aneh bagi sebagian orang; uji coba ke dua orang dulu.
- Sampel kecil memberi arah, bukan kepastian. Lima belas sampai tiga puluh orang sudah membantu, tetapi jangan menyimpulkan perbedaan tipis.
- Segmen berbeda bisa memberi jawaban berbeda. Jangan mencampur pemilik pabrik dengan penjual daring lalu merata-ratakan.
- Kano tidak memperhitungkan biaya. Pakai bersama perkiraan usaha.

Kalau mengumpulkan jawaban, jelaskan untuk apa dipakai dan jangan mengumpulkan data pribadi yang tidak diperlukan.

## 4.5 Biaya Penundaan dan Urutan Pengerjaan

RICE menilai mana yang bernilai. Ada pertanyaan lain: kerugian apa yang terus berjalan selama sesuatu belum selesai? Donald Reinertsen, dalam *The Principles of Product Development Flow*, mendorong tim memperkirakan **biaya penundaan** (cost of delay), yaitu nilai yang hilang per satuan waktu karena sesuatu belum tersedia.

### Contoh sederhana

Tiga pekerjaan menunggu, hanya bisa dikerjakan satu per satu (ilustrasi). Biaya penundaan dalam juta rupiah per minggu.

| Pekerjaan | Biaya penundaan per minggu | Lama | Biaya penundaan dibagi lama |
| --- | --- | --- | --- |
| X | 4 | 4 minggu | 1,0 |
| Y | 3 | 1 minggu | 3,0 |
| Z | 6 | 3 minggu | 2,0 |

Aturan praktisnya, sering disebut CD3 (cost of delay divided by duration), mengerjakan dari angka terbesar: Y, Z, X. Buktikan dengan menjumlahkan kerugian selama menunggu.

```
Urutan Y, Z, X
  Y selesai minggu 1 : 3 x 1 = 3
  Z selesai minggu 4 : 6 x 4 = 24
  X selesai minggu 8 : 4 x 8 = 32
  Total              = 59

Urutan Z, X, Y (yang nilainya terbesar dulu)
  Z selesai minggu 3 : 6 x 3 = 18
  X selesai minggu 7 : 4 x 7 = 28
  Y selesai minggu 8 : 3 x 8 = 24
  Total              = 70
```

Urutan CD3 mengurangi kerugian sebesar 11 juta. Pelajaran yang berlaku luas: pekerjaan pendek yang bernilai sebaiknya tidak mengantre di belakang pekerjaan panjang.

### Bentuk biaya penundaan

Tidak semua biaya penundaan rata. Sebagian bertenggat: fitur untuk musim pesanan hari raya hampir tak bernilai bila selesai sesudah musim. Sebagian meningkat: celah keamanan makin berbahaya selama dibiarkan. Untuk yang bertenggat, tanyakan "kapan paling lambat ini harus mulai agar selesai tepat waktu?" dan mundurkan dari tanggal itu.

Angka biaya penundaan hampir selalu perkiraan kasar. Gunakan untuk membandingkan besaran, bukan untuk laporan akuntansi.

## 4.6 Matriks Nilai dan Usaha, serta MoSCoW

Kadang data belum cukup untuk RICE. Ada alat yang lebih ringan.

### Matriks dua sumbu

Taruh kandidat pada dua sumbu, nilai dan usaha.

| | Usaha kecil | Usaha besar |
| --- | --- | --- |
| Nilai tinggi | Kerjakan segera | Rencanakan, pecah jadi bagian kecil |
| Nilai rendah | Pengisi bila ada sisa | Jangan |

Matriks cepat dan mudah dipahami, tetapi mudah diwarnai selera. Gunakan sebagai saringan awal.

### MoSCoW

MoSCoW membagi pekerjaan untuk satu periode atau rilis menjadi: harus (must), sebaiknya (should), boleh (could), dan tidak kali ini (won't). Manfaatnya terletak pada kelompok terakhir yang ditulis terang. Bahayanya: hampir semua orang memindahkan miliknya ke "harus". Aturan yang menolong: kelompok harus tidak boleh melebihi sebagian besar kapasitas, misalnya sekitar 60%, agar ada ruang bagi kejutan (ilustrasi; sesuaikan dengan pengalaman timmu).

### Memilih alat

| Situasi | Alat yang cocok |
| --- | --- |
| Banyak ide, sedikit data | Matriks nilai dan usaha |
| Kandidat sejenis, ada perkiraan | RICE |
| Ingin tahu jenis kepuasan | Kano |
| Ada tenggat atau kerugian berjalan | Biaya penundaan |
| Membagi isi satu rilis | MoSCoW |

Jangan memakai lima alat untuk satu keputusan kecil. Cukup satu atau dua.

## 4.7 Trade-off: Kapasitas, Ketergantungan, Risiko, dan Etika

Skor tertinggi belum tentu dikerjakan pertama. Ada kendala yang tidak tertangkap rumus.

### Kapasitas

Kapasitas produk Studio Kanvas per kuartal:

```
Jam produk per kuartal = 84 x 3 = 252
Orang-minggu           = 252 / 35 = 7,2
```

Menurut skor RICE, A (3 orang-minggu) dan C (4) berjumlah 7, masih muat dalam 7,2. Menambah D (1) membuat total 8, melebihi kapasitas. Jadi kuartal ini: A dan C. Sisa 0,2 orang-minggu bukan undangan menambah fitur; paling jauh untuk percobaan pendek yang boleh dibatalkan.

Perhatikan bahwa kapasitas 7,2 orang-minggu dengan estimasi yang kerap meleset sebaiknya tidak diisi penuh. Rencana yang mengisi 100% kapasitas gagal begitu ada satu gangguan. A dan C sendiri sudah memakai 7 dari 7,2, sekitar 97%. Jadi tulis risikonya: kalau ada gangguan, A diselesaikan dulu dan lingkup C dipersempit atau sebagian digeser ke kuartal berikutnya.

### Mengemas, bukan hanya mengurutkan

Mengisi kapasitas secara berurutan dari skor tertinggi tidak selalu memberi nilai terbesar, karena ukuran pekerjaan tidak bisa dipotong. Contoh: bila kapasitas 7 dan ada pekerjaan berskor tertinggi berukuran 5, sedangkan dua pekerjaan berikutnya berukuran 3 dan 4, mengambil yang 5 menyisakan 2 yang tidak terpakai. Mengambil 3 dan 4 bisa menghasilkan nilai total lebih besar. Bandingkan beberapa kombinasi memakai pembilang RICE (Reach x Impact x Confidence).

### Ketergantungan

Status pembayaran mungkin memerlukan perubahan susunan data pesanan yang juga dipakai pengingat. Mengerjakan keduanya berdekatan bisa menghemat. Multi-pengguna (F) butuh sistem akun yang belum ada; bila F akan dikerjakan nanti, keputusan susunan data hari ini sebaiknya tidak menghalanginya.

### Risiko dan pembelajaran

Sebagian pekerjaan bernilai karena menjawab ketidakpastian terbesar, bukan karena manfaatnya langsung. Versi kasar impor chat, misalnya satu minggu percobaan membaca sepuluh contoh pesanan yang sudah disamarkan, bisa menentukan apakah proyek delapan minggu itu layak. Pisahkan "percobaan untuk belajar" dari "membangun fitur"; percobaan punya batas waktu dan pertanyaan yang jelas.

Pakai hanya contoh chat yang pemiliknya mengizinkan, dan hapus nama serta nomor yang tidak perlu.

### Keputusan yang sulit dibalik

Bedakan keputusan yang mudah dibatalkan (warna tema, urutan menu) dari yang sulit dibatalkan (cara menyimpan data, janji harga seumur hidup, mengintegrasikan layanan pihak ketiga yang mengunci). Yang pertama boleh diputuskan cepat. Yang kedua layak dipikirkan lebih lama.

### Etika sebagai batas

Beberapa hal tidak boleh diberi skor sama sekali: pola yang menipu pengguna, langganan yang sengaja dibuat sulit dibatalkan, pengumpulan data di luar kebutuhan, atau notifikasi yang dirancang untuk mengecoh. Angka bisa membuatnya tampak menguntungkan, tetapi ia merusak kepercayaan dan bisa melanggar aturan (cek yang terbaru). C11 membahas etika dan hukum bisnis.

### Daftar periksa sebelum mengunci keputusan

Sebelum menutup rapat, jawab pertanyaan berikut dengan ya atau tidak:

- Apakah tiap pekerjaan terpilih bisa ditelusuri ke diagnosis atau sasaran periode ini?
- Apakah total usaha, termasuk desain, uji, dan dukungan, masih menyisakan ruang untuk gangguan?
- Apakah kewajiban keamanan dan data sudah mendapat tempat?
- Apakah ada pekerjaan yang menunggu pihak luar, misalnya persetujuan penyedia layanan, sehingga perlu dimulai lebih awal?
- Apakah ada satu orang yang menjadi satu-satunya yang bisa mengerjakan beberapa pekerjaan sekaligus?
- Apakah kita tahu bukti apa yang akan membuat keputusan ini diubah?

Pertanyaan kelima penting bagi tim tiga orang. Bila A, B, dan C semuanya hanya bisa dikerjakan Bayu, kapasitas 7,2 orang-minggu milik tim tidak berarti apa-apa, sebab antreannya ada pada satu orang. Hitung kapasitas per orang untuk keahlian yang tidak bisa dipertukarkan, lalu susun ulang pilihan bila perlu. Jawaban "tidak" pada salah satu pertanyaan tidak selalu membatalkan keputusan, tetapi harus ditulis sebagai risiko yang disadari beserta siapa yang memantaunya.

## 4.8 Mengurus Pemangku Kepentingan dan Rapat Prioritas

Prioritas sering gagal bukan karena hitungannya, tetapi karena orangnya.

### Sumber tekanan

| Tekanan | Cara menanggapi |
| --- | --- |
| Klien besar meminta fitur | Tanyakan apakah masuk strategi; bila tidak, perlakukan sebagai proyek klien |
| Pendiri punya ide favorit | Minta ide melewati skor dan bukti yang sama |
| Keluarga sebagai pengguna | Dengarkan, tetapi bandingkan dengan pengguna lain |
| Keluhan yang paling baru | Catat, tunggu pola sebelum mengubah urutan |
| Pesaing meluncurkan sesuatu | Periksa apakah penggunamu peduli |

Sering disebut "keputusan orang bergaji tertinggi": pendapat atasan menang tanpa bukti. Pencegahnya sederhana, minta setiap usul, termasuk dari pemilik, datang dengan masalah, pengguna, dan bukti.

### Rapat 60 menit

```
10 menit : ulangi sasaran periode ini dan kapasitas
10 menit : tinjau hasil periode lalu
25 menit : bahas kandidat teratas; setiap orang menyebut bukti
10 menit : pilih, cek kapasitas dan ketergantungan
 5 menit : catat keputusan, alasan, dan yang ditunda
```

Nilai sebaiknya diberikan sendiri-sendiri sebelum rapat, lalu dibandingkan. Perbedaan besar di satu unsur adalah topik rapat.

### Catatan keputusan

```
Tanggal   : (isi)
Diputuskan: A dan C dikerjakan kuartal ini.
Alasan    : skor tertinggi, sesuai diagnosis, muat 7,2 orang-minggu.
Ditunda   : B (keyakinan 50%), E, F; D sebagai pengisi.
Asumsi    : A memang mengurangi pesanan terlewat.
Tinjau    : akhir bulan kedua, atau bila asumsi gugur.
```

### Mengatakan "belum"

Kepada peminta yang ditunda, sampaikan apa yang dikerjakan lebih dulu dan mengapa, serta kapan ditinjau. Kejujuran "belum tahu kapan" lebih baik daripada tanggal yang akan dilanggar.

### Mendelegasikan prioritas

Kalau kamu mendelegasikan, delegasikan beserta pagar: kriteria, batas kapasitas, dan hal yang harus dikembalikan kepadamu. Contoh: Sinta bebas mengubah urutan pekerjaan di bawah satu orang-minggu; perubahan yang menggeser A atau C harus dibicarakan.

## 4.9 Ketika Data Hampir Tidak Ada

Produk yang baru lahir sering tidak punya angka sama sekali: belum ada pengguna aktif, belum ada riwayat pemakaian. RICE yang diisi angka karangan hanya memberi rasa aman palsu. Ada cara yang lebih jujur.

### Urutkan menurut asumsi, bukan fitur

Pada tahap ini tujuanmu adalah belajar secepat dan semurah mungkin. Ambil daftar asumsi dari bab 3, lalu dahulukan pekerjaan yang menguji asumsi paling berbahaya. Untuk Kanvas Pesanan, asumsi "admin mau mencatat di ponsel setiap hari" lebih menentukan daripada fitur mana pun. Maka pekerjaan pertama adalah versi paling sederhana dari pencatatan, diamati di dua atau tiga usaha, bukan laporan atau tema.

### Perbandingan berpasangan

Bila kandidatnya sedikit, bandingkan dua-dua: "Jika hanya boleh satu, A atau C?" Ulangi untuk semua pasangan dan hitung kemenangannya. Dengan empat kandidat ada enam perbandingan. Cara ini memaksa memilih dan sering mengungkap alasan yang tidak muncul ketika semua diberi nilai tinggi. Kelemahannya, jumlah pasangan cepat membengkak: sepuluh kandidat berarti 45 perbandingan.

### Versi manual lebih dulu

Banyak fitur bisa diuji tanpa dibangun. Pengingat tanggal kirim bisa dicoba dengan Sinta mengirim daftar kiriman tiap pagi kepada dua usaha yang setuju. Bila daftar itu diabaikan, kamu baru saja menghemat tiga orang-minggu. Katakan terus terang kepada pengguna bahwa ini dikirim manual oleh tim; jangan berpura-pura sistem sudah otomatis, dan jangan memakai data mereka di luar yang disepakati. ENT1 bab 7 membahas jenis eksperimen semacam ini.

### Tandai keputusan sebagai sementara

Ketika data tipis, tuliskan bahwa keputusan berlaku dua atau empat minggu, bukan satu kuartal. Makin sedikit bukti, makin pendek komitmennya.

## 4.10 Meninjau Hasil Prioritas

Prioritas yang tidak pernah diperiksa akan mengulang kesalahan yang sama. Setelah pekerjaan selesai, bandingkan perkiraan dengan kenyataan.

### Catatan perkiraan melawan kenyataan

Misalkan setelah satu kuartal Studio Kanvas mencatat (ilustrasi):

| Unsur pengingat (A) | Perkiraan | Kenyataan | Selisih |
| --- | --- | --- | --- |
| Reach (usaha) | 120 | 70 | jauh lebih kecil |
| Effort (orang-minggu) | 3 | 4,5 | 50% lebih besar |
| Pemakaian setelah sebulan | diharapkan rutin | rutin pada 45 dari 70 usaha | perlu dicari sebabnya |

Bila angka nyata dimasukkan kembali, dengan impact dan keyakinan tetap:

```
Skor A nyata = (70 x 2 x 0,80) / 4,5 = 24,9
```

Skor yang semula 64,0 menjadi 24,9. Ini bukan berarti A salah dikerjakan. Ia berarti tim cenderung melebihkan jangkauan dan mengecilkan usaha, sehingga perkiraan berikutnya perlu dikoreksi. Gunakan perbandingan ini untuk memperbaiki cara menilai, bukan untuk mencari orang yang disalahkan. Bila tim takut pada catatan selisih, mereka akan mengisi angka yang aman dan tidak berguna.

### Tiga pertanyaan tinjauan

1. Apakah masalah yang dituju benar-benar berkurang? Definisi dan cara ukurnya dibahas di bab 8.
2. Unsur mana yang paling meleset, dan apakah polanya berulang?
3. Apa yang akan kita putuskan berbeda bila saat itu sudah tahu?

Ada juga keputusan untuk mencabut. Fitur yang jarang dipakai tetap memakan biaya pemeliharaan dan membuat layar makin ramai. Sebelum mencabut, periksa siapa yang masih memakai, beri tahu mereka jauh hari, dan sediakan cara mengambil datanya. Mencabut juga pekerjaan yang layak masuk daftar prioritas.

## 4.11 Contoh Lengkap: Dari Daftar Mentah ke Keputusan Satu Kuartal

Bagian ini merangkai alat-alat bab ini dalam urutan yang dipakai sehari-hari. Semua rincian ilustrasi.

### Langkah 1: kumpulkan dan rapikan

Sinta mengumpulkan dua belas permintaan dari catatan wawancara, pesan pengguna, dan ide tim. Ia menulis ulang masing-masing sebagai masalah. Hasil penyaringan:

| Nasib | Jumlah | Contoh |
| --- | --- | --- |
| Ditolak oleh daftar tidak | 3 | stok ritel, marketplace, laporan pajak |
| Digabung dengan yang lain | 2 | "kalender" dan "daftar hari ini" menjadi A |
| Kewajiban, dikerjakan di luar skor | 1 | cadangan data belum pernah diuji pulih |
| Diberi skor | 6 | A sampai F |

Jumlahnya 3 + 2 + 1 + 6 = 12. Sekadar merapikan sudah memotong separuh perdebatan.

### Langkah 2: tangani kewajiban dan pemeliharaan

Uji pemulihan cadangan data tidak diadu dengan fitur, karena kehilangan pesanan pengguna akan meruntuhkan kepercayaan. Raka mengerjakannya dalam jatah pemeliharaan, yaitu 15% kapasitas tim yang sudah dipisahkan sejak perhitungan di bab 3. Karena itu ia tidak mengurangi 84 jam produk. Bila pekerjaan kewajiban lebih besar daripada jatah, ia memang harus mengurangi jam fitur, dan itu dikatakan terang di rapat.

### Langkah 3: nilai sendiri-sendiri

Raka, Sinta, dan Bayu mengisi reach, impact, keyakinan, dan usaha secara terpisah. Perbedaan terbesar ada pada dua hal. Untuk usaha A, Sinta memperkirakan 3 orang-minggu dan Raka 5; setelah dibedah, Raka memasukkan pengaturan jam pengingat dan uji di beberapa ponsel, sedangkan Sinta tidak. Mereka sepakat memakai 3 dengan lingkup dipersempit: satu pengingat pagi tanpa pengaturan jam. Lingkup itu ditulis di catatan keputusan, sebab angka 3 hanya berlaku untuk lingkup tersebut. Untuk impact B, Bayu memberi 3 dan dua lainnya 2, dan tidak ada bukti yang mendukung 3.

### Langkah 4: hitung, uji, dan cocokkan

Skor menghasilkan urutan A, C, D, E, F, B. Uji kepekaan menunjukkan A bisa turun setara atau di bawah C bila keyakinan atau usaha berubah, tetapi keduanya tetap di dua teratas selama hanya satu asumsi yang meleset (bila keduanya sekaligus, A turun menjadi 24 dan perlu dibahas ulang). Itu cukup: keputusan "A dan C" tidak bergantung pada mana yang nomor satu, sehingga tim tidak perlu berdebat lebih lama tentang hal tersebut.

Hasil Kano menguatkan A sebagai fitur wajib. D ditandai berdampak sangat kecil dan dijadikan pengisi. Kapasitas 7,2 orang-minggu menampung A dan C (7).

### Langkah 5: tentukan urutan di dalam kuartal

A dikerjakan lebih dulu karena masalah yang dijawab paling terbukti dan pekerjaannya lebih pendek, sehingga pengguna merasakan hasil lebih awal. C menyusul. Bila musim pesanan ramai jatuh di tengah kuartal, tim memeriksa apakah A sudah harus tersedia sebelum itu dan memundurkan tanggal mulai dari sana.

### Langkah 6: catat dan sampaikan

Catatan keputusan dibagikan kepada tim. Peminta yang pekerjaannya ditunda diberi kabar singkat: apa yang dikerjakan dulu, mengapa, dan kapan daftar ditinjau. Tanggal tinjauan ditaruh di kalender pada hari itu juga, agar "nanti kita lihat lagi" benar-benar terjadi.

Seluruh proses memakan satu rapat ditambah beberapa jam persiapan. Bila prosesmu memakan seminggu setiap kali, ia terlalu berat untuk tim tiga orang. Sederhanakan: kurangi jumlah kandidat, pakai matriks nilai dan usaha sebagai saringan awal, dan simpan RICE untuk yang benar-benar berebut tempat.

## 4.12 Studi Kasus

### Kasus 1: Fitur AI yang skornya rendah

Bayu yakin impor chat (B) adalah masa depan produk dan keberatan ia berada di urutan terakhir. Skornya 7,5 memang rendah, tetapi penyebab utamanya keyakinan 50% dan usaha 8 orang-minggu. Keduanya bisa diubah oleh informasi. Tim sepakat memberi Bayu jatah 0,2 orang-minggu (sekitar 7 jam, seluruh sisa kapasitas) untuk percobaan dengan pertanyaan jelas: dari 30 contoh chat yang disamarkan dan diizinkan, berapa yang tanggal, jumlah, dan barangnya terbaca benar? Percobaan ditunda bila A atau C molor.

Hasil ilustrasi: tanggal terbaca benar pada 21 dari 30 contoh (70%). Untuk fitur yang salah tanggalnya berakibat mahal, 70% tidak cukup tanpa tahap periksa yang baik. Impor chat tetap ditunda, tetapi kini dengan alasan yang terukur, dan Bayu tahu apa yang harus membaik.

### Kasus 2: Semua ingin "harus"

Sebuah tim fiktif, Ruang Karya, menyusun rilis dengan MoSCoW. Dari 14 pekerjaan, 11 ditandai "harus" dengan total 26 orang-minggu, padahal kapasitas rilis 15. Pemimpin tim meminta setiap "harus" menjawab: "Apa yang terjadi bila dirilis tanpa ini?" Untuk enam pekerjaan, jawabannya hanya "kurang bagus". Yang tersisa sebagai harus adalah lima pekerjaan berukuran 9 orang-minggu, sekitar 60% kapasitas. Sisanya menjadi sebaiknya dan boleh, dikerjakan bila waktu cukup. Rilis selesai tepat waktu, sesuatu yang sebelumnya jarang terjadi di tim itu.

### Kasus 3: Permintaan keluarga

Pak Hasan meminta laporan bulanan (E) didahulukan karena ingin melihat pesanan per pembeli. Skor E 14,4, jauh di bawah A dan C. Namun Pak Hasan adalah pengguna yang juga keluarga Dina, dan menolaknya terasa canggung. Sinta tidak berdebat tentang skor. Ia bertanya apa keputusan yang akan diambil dari laporan itu. Jawabannya: menentukan pelanggan yang layak diberi prioritas saat pesanan menumpuk. Ternyata daftar pesanan yang bisa diurutkan menurut pembeli, pekerjaan kecil berukuran setengah orang-minggu, menjawab sebagian besar kebutuhan. Karena kapasitas kuartal ini sudah terisi, pekerjaan kecil itu diantrekan sebagai yang pertama di kuartal berikutnya, dan laporan lengkap tetap ditunda. Pelajaran: permintaan solusi sering menyembunyikan masalah yang lebih murah dijawab.

## 4.13 Kesalahan Umum

- **Memperlakukan skor sebagai kebenaran.** Skor adalah pendapat yang dirapikan.
- **Menyetel angka setelah tahu hasil yang diinginkan.** Nilai dulu, lihat urutan kemudian.
- **Mengisi kapasitas 100%.** Tidak ada ruang untuk gangguan.
- **Membiarkan pekerjaan kecil berdampak sangat kecil menumpuk.** Tetapkan ambang.
- **Mengabaikan fitur wajib karena tidak menarik.** Data hilang lebih merusak daripada fitur yang belum ada.
- **Menambah kemewahan sebelum dasar kokoh.** Penarik di atas dasar yang rusak tidak berguna.
- **Mengadu pemeliharaan dengan fitur.** Beri jatah tetap.
- **Menghitung usaha hanya koding.** Sertakan desain, uji, dan dukungan.
- **Mengabaikan urutan.** Pekerjaan pendek bernilai jangan mengantre di belakang raksasa.
- **Tidak mencatat alasan.** Perdebatan akan diulang.
- **Memberi skor pada hal yang tidak etis.** Batas etika berada di luar perhitungan.

## Rangkuman

Prioritas adalah memilih apa yang ditunda, karena setiap pekerjaan memakai jam yang bisa dipakai untuk hal lain. Rapikan daftar lebih dulu: tulis sebagai masalah, saring dengan strategi, gabungkan atau pecah, dan pisahkan kewajiban serta pemeliharaan.

RICE membagi perkalian jangkauan, dampak, dan keyakinan dengan usaha. Ia berguna bila skalanya disepakati dan kepekaannya diuji, tetapi cenderung memanjakan pekerjaan kecil. Model Kano memisahkan fitur wajib, satu dimensi, penarik, tak peduli, dan terbalik lewat pertanyaan berpasangan; koefisien puas dan kecewa membantu membaca suara yang terbagi. Biaya penundaan mengurutkan pekerjaan menurut kerugian yang terus berjalan, dan CD3 mendahulukan yang bernilai besar per satuan waktu. Matriks nilai-usaha dan MoSCoW adalah alat ringan.

Keputusan akhir mempertimbangkan kapasitas, cara mengemas, ketergantungan, risiko, keputusan yang sulit dibalik, dan etika. Rapat singkat dengan penilaian mandiri, bukti, dan catatan keputusan membuat prioritas bertahan menghadapi tekanan.

## Glosarium

- **Biaya peluang:** nilai dari pilihan terbaik yang tidak diambil.
- **RICE:** skor dari Reach, Impact, Confidence, dibagi Effort.
- **Orang-minggu:** kerja satu orang selama satu minggu.
- **Uji kepekaan:** mengubah satu asumsi untuk melihat apakah kesimpulan berubah.
- **Model Kano:** pengelompokan fitur menurut pengaruhnya pada kepuasan.
- **Fitur wajib:** fitur yang ketiadaannya mengecewakan, kehadirannya dianggap biasa.
- **Fitur penarik:** fitur yang menyenangkan bila ada dan tidak mengecewakan bila tidak.
- **Koefisien puas dan kecewa:** ukuran pengaruh fitur dari sebaran jawaban Kano.
- **Biaya penundaan:** nilai yang hilang per satuan waktu karena pekerjaan belum selesai.
- **CD3:** biaya penundaan dibagi lama pengerjaan.
- **MoSCoW:** pembagian harus, sebaiknya, boleh, dan tidak kali ini.
- **Ketergantungan:** pekerjaan yang memerlukan pekerjaan lain lebih dulu.

## Soal Latihan

### A. Konsep

1. Mengapa prioritas lebih tepat dipahami sebagai pilihan tentang apa yang ditunda? Beri contoh.
2. Sebutkan empat unsur RICE dan satu kesalahan yang khas untuk masing-masing.
3. Jelaskan perbedaan fitur wajib, satu dimensi, dan penarik menurut Kano.
4. Mengapa RICE cenderung memanjakan pekerjaan kecil, dan apa yang bisa dilakukan?
5. Mengapa pekerjaan pemeliharaan sebaiknya diberi jatah tetap dan tidak diadu dengan fitur baru?

### B. Hitungan dan Penerapan

6. Hitung skor RICE dan urutkan. P: Reach 200, Impact 1, Confidence 80%, Effort 4. Q: Reach 50, Impact 3, Confidence 80%, Effort 3. R: Reach 300, Impact 0,5, Confidence 100%, Effort 2.
7. Dengan data soal 6 (usaha dalam orang-minggu: P = 4, Q = 3, R = 2), kapasitas kuartal 8 orang-minggu. (a) Apakah ketiganya muat? (b) Bandingkan semua pasangan yang muat menurut jumlah Reach x Impact x Confidence dan pilih.
8. Dari 40 responden untuk satu fitur: M 6, O 10, A 16, I 6, R 1, Q 1. Tentukan kategori terbanyak serta hitung koefisien puas dan kecewa. Apa maknanya?
9. Tiga pekerjaan dikerjakan berurutan. K: biaya penundaan 2 juta per minggu, lama 2 minggu. L: 5 juta, 2 minggu. M: 9 juta, 6 minggu. Urutkan menurut CD3 dan hitung total biaya penundaan untuk urutan itu serta urutan K, L, M.
10. Tentukan kategori Kano untuk lima pasangan jawaban (fungsional, disfungsional): (suka, tidak suka), (harap, tidak suka), (suka, netral), (netral, netral), (tidak suka, suka).

### C. Kasus

11. Seorang klien besar yang juga menjadi sumber kas utama meminta fitur ekspor data khusus, sementara pengingat tanggal kirim belum selesai. Susun cara memutuskannya, pertanyaan yang kamu ajukan, dan apa yang disampaikan kepada klien serta tim.
12. Bayu mengusulkan notifikasi harian yang menampilkan "stok hampir habis" palsu untuk mendorong pengguna membuka aplikasi. Menurut hitungannya, skor RICE usul ini tinggi. Bagaimana kamu menanggapi, dan apa alternatif yang jujur untuk tujuan yang sama?

## Tugas Lapangan: Memprioritaskan Daftar Sungguhan

1. Kumpulkan minimal enam kandidat dari usahamu atau produkmu. Tulis tiap kandidat sebagai masalah.
2. Saring dengan strategi bab 3 dan tandai yang masuk kewajiban atau pemeliharaan.
3. Sepakati skala RICE, lalu minta satu orang lain menilai terpisah. Bandingkan dua penilaian.
4. Uji kepekaan pada dua kandidat teratas.
5. Tanyai minimal lima pengguna dengan pertanyaan Kano berpasangan untuk dua fitur. Jelaskan tujuannya dan jangan mengumpulkan data yang tidak perlu.
6. Hitung kapasitas, pilih, dan tulis catatan keputusan termasuk daftar yang ditunda.

Serahkan tabel skor, hasil Kano, catatan keputusan, dan setengah halaman tentang perbedaan terbesar antara penilaianmu dan penilaian orang lain.

## Bacaan Lanjutan

- Donald G. Reinertsen, *The Principles of Product Development Flow*.
- Marty Cagan, *Inspired: How to Create Tech Products Customers Love*.
- Mike Cohn, *Agile Estimating and Planning*.
- Noriaki Kano dan rekan, "Attractive Quality and Must-Be Quality" (artikel, 1984).
- Charles Berger dan rekan, "Kano's Methods for Understanding Customer-Defined Quality" (artikel, 1993).
