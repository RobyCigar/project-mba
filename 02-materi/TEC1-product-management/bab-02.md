# Bab 2. Discovery: Masalah Sebelum Solusi

> TEC1 Product Management, bab 2. ENT1 sudah mengajarkan cara menemukan peluang, mewawancarai pelanggan, mengukur pasar, dan merumuskan value proposition. Bab ini tidak mengulanginya. Di sini kamu belajar discovery di dalam sebuah produk yang sedang dikerjakan: bagaimana berangkat dari hasil yang dikejar, memetakan peluang di bawahnya, memilih satu, lalu menguji dugaan paling berbahaya sebelum membangun. Studio Kanvas, Kanvas Pesanan, Pelita Jaya, dan semua tokoh fiktif. Semua angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan discovery dari delivery dan menjalankan keduanya berdampingan.
2. Mengubah permintaan solusi menjadi pernyataan masalah yang bisa diperiksa.
3. Mengumpulkan bukti dari pengamatan, percakapan, catatan dukungan, dan data pemakaian, serta menilai kekuatannya.
4. Menyusun pohon peluang dari satu outcome sampai gagasan solusi dan percobaan.
5. Menemukan dugaan paling berbahaya di balik sebuah gagasan.
6. Merancang percobaan murah dengan ukuran berhasil yang ditulis sebelum dijalankan.
7. Memutuskan lanjut, ubah, atau hentikan berdasarkan hasil.

## Cara Belajar Bab Ini

Siapkan sembilan jam: empat jam membaca, dua jam latihan, tiga jam tugas lapangan. Pilih satu permintaan fitur atau perubahan yang sungguh pernah kamu dengar, misalnya "pabrik butuh aplikasi stok" atau "klien minta halaman laporan". Kita akan membongkarnya sepanjang bab.

Sebagian isi bab ini akan terasa memperlambat. Kalau kamu biasa memberi perintah dan melihat hasil, menunggu seminggu sebelum membangun terasa seperti tidak bergerak. Ukurlah dengan cara lain: berapa banyak pekerjaan yang dibatalkan sebelum sempat menjadi biaya.

## 2.1 Dua Jalur: Discovery dan Delivery

**Delivery** adalah membangun, menguji, dan merilis sesuatu dengan benar. **Discovery** adalah mencari tahu apa yang layak dibangun. Keduanya sering dianggap berurutan: cari tahu dulu sampai selesai, lalu bangun. Dalam praktik, keduanya berjalan berdampingan. Saat Bayu membangun satu hal, Raka dan Sinta memeriksa hal berikutnya, dan Bayu ikut sebagian supaya pertimbangan teknis masuk sejak awal.

| Aspek | Discovery | Delivery |
|---|---|---|
| Pertanyaan | Apa yang layak dan mengapa? | Bagaimana membuatnya dengan baik? |
| Hasil | Keputusan dan pelajaran | Produk yang berjalan |
| Waktu yang disukai | Cepat, murah, boleh kasar | Rapi, teruji, terawat |
| Kegagalan | Murah dan berharga | Mahal |

Kesalahan lazim adalah memakai standar delivery untuk discovery, misalnya membuat prototipe rapi dengan basis data sungguhan hanya untuk mengetahui apakah orang mau. Kesalahan sebaliknya adalah memakai standar discovery untuk delivery: merilis percobaan kasar kepada pengguna yang menyimpan data penting di dalamnya.

### Discovery bukan riset sekali jalan

Di ENT1 kamu memvalidasi sebuah peluang sebelum memulai. Discovery produk melanjutkan kebiasaan itu setelah produk ada. Pengguna berubah, alternatif berubah, dan pemahamanmu sendiri tadinya kurang. Teresa Torres menyarankan sentuhan teratur dengan pengguna, idealnya setiap minggu, oleh tim yang membangun. Untuk Studio Kanvas, satu percakapan singkat seminggu sudah jauh lebih baik daripada satu studi besar setahun sekali.

```
1 percakapan per minggu x 48 minggu = 48 percakapan per tahun
1 studi besar 10 orang per tahun    = 10 percakapan per tahun
```

Selain jumlahnya, percakapan yang tersebar membuat dugaan bisa dikoreksi berkali-kali.

## 2.2 Mulai dari Outcome

Discovery tanpa batas tidak selesai. Setiap percakapan memunculkan puluhan hal. Karena itu mulailah dari satu outcome yang dikejar. Outcome menjadi saringan: masalah yang tidak berkaitan dicatat tetapi tidak dikejar sekarang.

Untuk Kanvas Pesanan, yang pengguna percobaannya kini bertambah menjadi delapan, Raka menulis:

> Dalam delapan minggu, lima dari delapan usaha percobaan mencatat hampir semua pesanan barunya di aplikasi, setiap minggu.

Kalimat itu punya siapa (delapan usaha percobaan), perilaku (mencatat hampir semua pesanan baru), jangka waktu, dan ambang. "Hampir semua" harus diberi arti sebelum diukur, misalnya minimal 80% menurut perbandingan dengan catatan mereka sendiri.

### Outcome usaha dan outcome produk

Pemilik peduli pada pendapatan. Tim produk tidak bisa langsung mengubah pendapatan. Ia bisa mengubah perilaku pengguna yang, menurut dugaan, menuju pendapatan.

```
Outcome usaha  : pendapatan langganan naik
      |
Outcome produk : pengguna mencatat pesanan setiap minggu
      |
Dugaan penghubung: yang rutin mencatat lebih mungkin mau membayar
```

Garis penghubung itu sendiri adalah dugaan. Tulis sebagai dugaan dan periksa kelak dengan data. Metrik produk dibahas mendalam di bab 8.

## 2.3 Permintaan Solusi Bukan Pernyataan Masalah

Orang berbicara dalam solusi. "Saya butuh grafik." "Tambahkan tombol ekspor." "Bikin aplikasi stok." Permintaan ini tulus, tetapi ia membawa diagnosis yang dibuat si peminta tanpa tahu semua pilihan.

Tugasmu bukan mengabaikan permintaan, melainkan menggali apa yang membuatnya muncul. Pertanyaan yang membantu:

- Ceritakan terakhir kali kamu membutuhkan ini. Kapan dan apa yang terjadi?
- Apa yang kamu lakukan waktu itu?
- Apa yang terjadi kalau tidak dilakukan?
- Seberapa sering terjadi?
- Sudah pernah mencoba cara apa?

Pertanyaan itu meminta kejadian nyata, bukan pendapat tentang masa depan, sejalan dengan teknik wawancara di ENT1 bab 3.

### Menulis pernyataan masalah

Pola yang cukup:

> Ketika [situasi], [siapa] kesulitan [melakukan apa] karena [penyebab yang diketahui atau diduga], sehingga [akibat]. Sekarang mereka [cara mengatasi saat ini].

Contoh buruk: "Pelita Jaya butuh aplikasi stok."

Contoh yang lebih baik:

> Ketika pesanan suvenir masuk lewat obrolan menjelang musim hajatan, Dina kesulitan mengetahui apakah sumbu dan wadah cukup karena catatan stok baru diperbarui saat ada yang sempat, sehingga kadang pesanan diterima lalu pengirimannya mundur. Sekarang ia menghitung ulang di rak sebelum menjawab.

Kalimat kedua bisa diperiksa: seberapa sering pengiriman mundur? Penyebabnya benar catatan stok, atau antrean produksi? Kalimat itu juga tidak menyebut aplikasi, sehingga solusi bisa berupa kartu stok, kebiasaan hitung mingguan, atau fitur.

### Uji cepat pernyataan masalah

1. Apakah masih masuk akal kalau kata aplikasi dan nama fitur dihapus?
2. Apakah menyebut orang tertentu dalam situasi tertentu?
3. Apakah ada akibat yang bisa dirasakan atau dihitung?
4. Apakah bagian yang masih dugaan ditandai sebagai dugaan?
5. Apakah ada cara mengatasi saat ini?

Kalau tidak ada cara mengatasi sama sekali, curigai bahwa masalahnya tidak terlalu mengganggu.

### Menggali sebab, bukan gejala

Teknik bertanya "mengapa" berulang sudah dikenal dari perbaikan mutu (lihat OPS2). Pakai dengan hati-hati pada orang: deretan "mengapa" terdengar seperti interogasi. Ganti dengan "apa yang membuat begitu?" atau "apa yang terjadi sebelumnya?". Sadari juga bahwa sebab sering lebih dari satu.

## 2.4 Sumber Bukti dan Kekuatannya

Percakapan bukan satu-satunya sumber.

### Pengamatan

Duduk di samping pengguna saat ia bekerja. Kamu akan melihat hal yang tidak diceritakan karena dianggap biasa: kertas kecil ditempel di dinding, foto layar obrolan sebagai pengingat, satu orang yang menjadi "basis data" karena hafal semua pelanggan. Cara-cara mengakali seperti itu menandakan masalah yang cukup nyata sampai orang repot membuat jalan sendiri.

Contoh lembar pengamatan:

| Waktu | Kejadian | Alat yang dipakai | Hambatan | Dugaanku |
|---|---|---|---|---|
| 09.10 | Pesanan masuk lewat obrolan | Ponsel | Tidak langsung dicatat | Tangan sedang kotor |
| 09.45 | Pembeli tanya status | Obrolan, teriak ke produksi | Harus mencari orang | Tidak ada status tertulis |

Pisahkan kolom kejadian dari kolom dugaan.

Minta izin sebelum mengamati, jelaskan untuk apa, dan jangan memotret data pelanggan orang lain.

### Catatan dukungan dan keluhan

Kalau produk sudah dipakai, pesan minta tolong adalah tambang. Kelompokkan menurut masalah, bukan menurut fitur. Ingat bias: yang mengeluh adalah yang masih peduli. Yang menyerah pergi tanpa suara.

### Data pemakaian

Data memberi tahu apa yang terjadi, jarang memberi tahu mengapa. Kalau sepuluh orang membuka layar tambah pesanan dan hanya enam menyimpan, kamu tahu ada yang lepas 40%. Penyebabnya harus dicari dengan mengamati atau bertanya.

```
Penyelesaian = 6 / 10 = 60%
Lepas        = 4 / 10 = 40%
```

Dengan sepuluh orang, angka ini kasar. Satu orang mengubahnya sepuluh poin.

### Tenaga penjual dan orang lapangan

Mereka mendengar keberatan setiap hari. Minta mereka mencatat kalimat asli dan konteksnya, bukan kesimpulan.

### Tangga kekuatan bukti

Dari lemah ke kuat:

1. Pendapat tim sendiri.
2. Pendapat orang lain tentang apa yang pengguna mau.
3. Pengguna berkata akan memakai atau membayar.
4. Pengguna menceritakan kejadian nyata yang sudah lewat.
5. Pengamatan langsung atas perilaku dan cara mengakali.
6. Pengguna mengorbankan sesuatu: waktu menyiapkan data, uang muka, mengajak rekan.
7. Pemakaian berulang dalam keadaan nyata tanpa diingatkan.

Gagasan besar pantas menuntut anak tangga yang tinggi. Perubahan kecil cukup dengan yang rendah. Jangan mencampur jumlah dengan kekuatan: dua puluh orang berkata "menarik" tidak setara satu orang yang rutin memakai prototipe kasar.

## 2.5 Pohon Peluang

Teresa Torres menawarkan alat bernama **opportunity solution tree**, pohon peluang dan solusi. Susunannya:

```
Outcome
 |-- Peluang A (kebutuhan, kesulitan, atau keinginan pengguna)
 |     |-- Solusi A1
 |     |     |-- Percobaan untuk menguji dugaan A1
 |     |-- Solusi A2
 |-- Peluang B
       |-- Peluang B1 (lebih sempit)
       |-- Peluang B2
```

"Peluang" di sini berarti sisi pengguna: kesulitan atau kebutuhan, ditulis dari sudut pandang mereka. Ini lebih sempit daripada "peluang usaha" di ENT1.

### Pohon untuk Kanvas Pesanan

Setelah dua minggu percakapan dan pengamatan, Raka, Sinta, dan Bayu menyusun:

```
Outcome: 5 dari 8 usaha mencatat >= 80% pesanan baru tiap minggu
 |-- P1. "Mencatat terlalu lama saat sedang kerja"
 |     |-- P1a. Harus mengetik ulang isi obrolan
 |     |-- P1b. Tangan sibuk atau kotor saat pesanan masuk
 |-- P2. "Saya tidak yakin catatan ini lengkap"
 |     |-- P2a. Anggota keluarga lain mencatat di tempat lain
 |     |-- P2b. Perubahan pesanan tidak ikut dicatat
 |-- P3. "Catatan tidak memberi saya apa-apa"
       |-- P3a. Tidak tahu apa yang harus dikirim besok
       |-- P3b. Tidak tahu siapa belum lunas
```

Perhatikan bahwa tidak ada cabang berbunyi "butuh tombol ekspor". Itu solusi, bukan peluang. Perhatikan juga P3: orang mau mencatat kalau catatan itu membalas sesuatu.

### Memeriksa pohon

- Setiap peluang harus berasal dari cerita atau pengamatan. Beri tanda berapa usaha yang menunjukkannya.
- Cabang tidak boleh tumpang tindih terlalu banyak.
- Kalau satu peluang hanya punya satu solusi, mungkin kamu memulai dari solusi.
- Peluang terlalu besar ("usaha ingin lebih untung") perlu dipecah.

### Memilih satu peluang

Jangan menyerang semuanya. Bandingkan dengan beberapa pertimbangan sederhana: berapa banyak pengguna mengalaminya, seberapa sering, seberapa berat akibatnya, seberapa buruk cara mengatasi sekarang, dan seberapa dekat dengan outcome. Kerangka skor seperti RICE dibahas di bab 4; di tahap ini diskusi dengan bukti di meja sudah cukup.

| Peluang | Usaha yang mengalami (dari 8) | Frekuensi | Kaitan dengan outcome |
|---|---|---|---|
| P1a mengetik ulang | 6 | Harian | Langsung |
| P2a catatan terpencar | 3 | Mingguan | Langsung |
| P3a kirim besok | 5 | Harian | Tidak langsung, memberi alasan kembali |

Tim memilih P1a sebagai sasaran utama karena paling banyak dan paling langsung, dengan catatan bahwa P3a perlu diperhatikan sebagai alasan pengguna tetap datang.

### Menimbang beberapa solusi

Untuk peluang terpilih, buat minimal tiga solusi yang sungguh berbeda. Kalau hanya satu, kamu akan membelanya. Untuk P1a:

- S1: tempel teks obrolan, aplikasi mencoba mengisi formulir, pengguna mengoreksi.
- S2: formulir sangat pendek: nama, barang, jumlah, tanggal kirim; sisanya opsional.
- S3: pengguna memotret layar obrolan, disimpan sebagai pesanan, dirapikan malam hari.

Sinta, Bayu, dan Raka menulis gagasan sendiri dulu, baru digabung, supaya suara pertama tidak mendominasi.

## 2.6 Menemukan Dugaan yang Berbahaya

Setiap solusi berdiri di atas dugaan. Kalau dugaan yang salah adalah dugaan penopang, seluruh pekerjaan runtuh.

### Cerita langkah demi langkah

Tulis urutan tindakan pengguna, lalu tanyakan pada setiap langkah apa yang harus benar. Untuk S1:

1. Pesanan masuk di obrolan. Dugaan: sebagian besar pesanan memang lewat teks, bukan telepon atau tatap muka.
2. Pengguna menyalin teks. Dugaan: mereka tahu cara menyalin beberapa pesan sekaligus.
3. Pengguna menempel di aplikasi. Dugaan: mereka mau pindah aplikasi saat itu juga.
4. Aplikasi mengisi formulir. Dugaan: teks obrolan yang berantakan bisa dibaca cukup benar.
5. Pengguna memeriksa dan menyimpan. Dugaan: memeriksa lebih cepat daripada mengetik sendiri.

### Mengelompokkan dugaan

Pakai empat risiko dari bab 1, ditambah etika bila perlu:

| Jenis | Contoh dugaan S1 |
|---|---|
| Nilai | Pengguna menganggap mengetik ulang cukup mengganggu untuk mengubah kebiasaan |
| Kemudahan pakai | Menyalin dan menempel dikuasai pengguna |
| Teknis | Pengisian otomatis benar pada sebagian besar kasus |
| Usaha | Biaya pemrosesan per pesanan masih jauh di bawah harga langganan |
| Etika dan privasi | Pengguna boleh mengirim isi obrolan pembelinya ke layanan yang kita pakai |

Baris terakhir penting. Teks obrolan memuat nama, alamat, dan nomor pembeli. Cek aturan perlindungan data yang berlaku dan syarat layanan pihak lain yang akan memproses teks.

### Memilih yang diuji dulu

Nilai setiap dugaan pada dua sumbu: seberapa fatal bila salah, dan seberapa lemah bukti saat ini.

```
                 bukti lemah          bukti kuat
fatal bila salah UJI SEKARANG         pantau
tidak fatal      uji bila murah       abaikan
```

Untuk S1, tiga dugaan masuk kotak pertama: sebagian besar pesanan lewat teks, pengisian otomatis cukup benar, dan memeriksa lebih cepat daripada mengetik.

### Perkiraan kasar sebelum menguji

Kadang hitungan lima menit sudah membunuh gagasan. Misalkan sebuah usaha menerima 120 pesanan per bulan (ilustrasi). Mengetik manual 90 detik, memakai S1 termasuk memeriksa 45 detik.

```
Manual       = 120 x 90 detik = 10.800 detik = 180 menit
Dengan S1    = 120 x 45 detik =  5.400 detik =  90 menit
Hemat        = 90 menit per bulan = sekitar 3 menit per hari
```

Tiga menit sehari tidak terdengar besar. Ini tidak otomatis membatalkan S1, karena gangguan bisa terletak pada waktu mengetik yang jatuh tepat saat sibuk. Namun ia menunjukkan bahwa dugaan nilai harus diperiksa sungguh-sungguh, bukan diandaikan.

Bandingkan dengan kesalahan. Kalau pengisian otomatis salah pada 1 dari 10 pesanan dan membetulkan satu kesalahan butuh 120 detik tambahan:

```
Kesalahan    = 10% x 120 = 12 pesanan
Tambahan     = 12 x 120 detik = 1.440 detik = 24 menit
Hemat bersih = 90 - 24 = 66 menit
```

Ini belum menghitung kesalahan yang lolos tidak disadari, yang jauh lebih mahal karena barang salah dikirim.

## 2.7 Percobaan yang Murah dan Jujur

Percobaan yang baik menjawab satu dugaan dengan biaya sekecil mungkin.

### Jenis percobaan

| Jenis | Cara | Cocok untuk menguji | Biaya |
|---|---|---|---|
| Hitung data yang ada | Lihat 50 pesanan terakhir, berapa lewat teks | Dugaan tentang kebiasaan | Sangat rendah |
| Uji kertas atau tiruan | Pengguna menunjuk di gambar layar | Alur dan pemahaman | Rendah |
| Prototipe yang bisa diklik | Layar tanpa mesin di belakang | Kemudahan pakai | Rendah sampai sedang |
| Layanan manual di balik layar | Pengguna mengirim teks, orang tim yang mengisi | Nilai, tanpa membangun mesin | Sedang, pakai jam orang |
| Uji ketepatan luring | Jalankan pengisian otomatis pada contoh yang sudah diizinkan, cocokkan | Kelayakan teknis | Rendah sampai sedang |
| Percobaan kode sempit | Pengembang membuat potongan kecil untuk menjawab satu pertanyaan teknis | Kelayakan teknis | Sedang |

Dalam layanan manual di balik layar, pengguna harus tahu bahwa ini percobaan dan bahwa orang tim akan melihat datanya. Menyamarkan manusia sebagai mesin otomatis tanpa memberi tahu adalah penipuan dan menyentuh privasi mereka. Katakan: "Selama percobaan, sebagian pengisian kami kerjakan dengan tangan."

Uji tombol ke fitur yang belum ada, sering disebut uji pintu palsu, bisa mengukur minat. Kalau dipakai, halaman sesudah klik harus langsung jujur bahwa fitur belum tersedia, jangan meminta pembayaran, dan jangan memakainya untuk hal yang membuat pengguna menggantungkan urusan penting.

Uji kemudahan pakai secara rinci dibahas di TEC2.

### Kartu percobaan

Tulis sebelum menjalankan:

```
Dugaan       : Sebagian besar pesanan masuk lewat teks
Cara         : Periksa 30 pesanan terakhir di 6 usaha (180 pesanan)
Ukuran       : Persentase yang berasal dari teks
Lanjut bila  : >= 70% pada minimal 4 dari 6 usaha
Ubah bila    : 40-69%: S1 hanya pelengkap
Hentikan bila: < 40%
Waktu        : 1 minggu
Biaya        : 6 kunjungan x 1 jam
```

Ambang ditulis lebih dulu agar hasil tidak ditafsirkan sesuka hati. Angka ambang adalah pertimbangan tim, bukan hukum alam; yang penting alasannya disepakati sebelum melihat data.

### Contoh hasil

```
Total pesanan diperiksa = 180
Berasal dari teks       = 126
Persentase              = 126 / 180 = 70%
Usaha dengan >= 70%     = 4 dari 6
```

Memenuhi syarat lanjut, tetapi tipis. Dua usaha lain, yang banyak menerima pesanan lewat telepon dan tatap muka, tidak terbantu S1. Ini petunjuk bahwa S2, formulir pendek, tetap diperlukan untuk semua.

### Berapa orang cukup

Tidak ada angka tunggal. Untuk menemukan masalah kemudahan pakai yang mencolok, beberapa orang sudah sering cukup. Untuk memperkirakan persentase dengan teliti, butuh jauh lebih banyak (lihat C05 tentang ketidakpastian sampel). Jujurlah: "4 dari 6 usaha" adalah petunjuk, bukan "67% pasar".

### Biaya percobaan terhadap biaya salah

Percobaan layak bila biayanya kecil dibanding kerugian yang bisa dicegah. Misalkan S1 butuh 80 jam dengan nilai jam Rp150.000 (biaya kesempatan, dasar yang sama dengan bab 1), dan sebelum diuji tim menilai peluang gagalnya 40%.

```
Biaya membangun               = 80 x 150.000       = 12.000.000
Kerugian harapan tanpa uji    = 40% x 12.000.000   =  4.800.000
Biaya percobaan 10 jam        = 10 x 150.000       =  1.500.000
```

Kalau percobaan itu mampu mengungkap kegagalan hampir pasti, menghindari kerugian harapan Rp4,8 juta dengan Rp1,5 juta masuk akal. Kalau percobaan hanya mengungkap separuh kemungkinan gagal, manfaat harapannya Rp2,4 juta, masih di atas biayanya. Hitungan ini menyederhanakan; angka peluang adalah penilaian, bukan pengukuran.

## 2.8 Membaca Hasil dan Memutuskan

Setelah percobaan, ada tiga keputusan: **lanjut**, **ubah**, **hentikan**. Menunda tanpa batas bukan salah satunya.

Waspadai cara kita menipu diri:

- **Menggeser garis.** Ambang 70% menjadi 55% setelah hasilnya 58%.
- **Memilih bukti.** Mengingat pengguna yang antusias, melupakan yang berhenti.
- **Biaya tenggelam.** Melanjutkan karena sudah banyak jam terpakai.
- **Menyalahkan pengguna.** "Mereka belum paham." Mungkin, tetapi produk yang butuh penjelasan panjang punya masalah.
- **Mengira sopan santun sebagai minat.** Kenalan memuji karena tidak enak.

Penangkalnya: kartu percobaan ditulis lebih dulu, satu orang bertugas membaca hasil secara kritis, dan keputusan dicatat beserta alasannya.

### Menghentikan adalah hasil

Gagasan yang dihentikan dengan biaya Rp1,5 juta adalah keberhasilan proses, bukan kegagalan orang yang mengusulkan. Kalau pemimpin memperlakukan penghentian sebagai aib, orang akan berhenti menguji dan mulai membela.

### Menyimpan pelajaran

Catat di satu tempat: dugaan, cara uji, hasil, keputusan. Enam bulan lagi seseorang akan mengusulkan hal yang sama. Catatan itu membuat kamu bisa berkata apa yang dulu ditemukan dan apa yang mungkin sudah berubah.

## 2.9 Discovery di Tim Kecil dan Usaha Keluarga

Tim kecil punya keterbatasan jam tetapi keuntungan jarak. Beberapa kebiasaan yang hemat:

- Gabungkan discovery dengan kegiatan yang sudah ada. Saat mengantar barang, amati lima menit.
- Jadwalkan satu slot tetap seminggu.
- Bergantian hadir: minggu ini Sinta, minggu depan Bayu, supaya pengembang juga melihat pengguna.
- Gunakan kelompok kecil pengguna percobaan yang tahu perannya dan boleh berhenti kapan saja.

Di usaha keluarga ada kesulitan tambahan: pengguna adalah orang tuamu atau karyawan yang sungkan. Mereka bisa berkata setuju demi menghindari konflik. Amati perilaku, bukan jawaban. Jelaskan bahwa yang diuji adalah gagasan, bukan cara kerja mereka. Hati-hati pula bahwa mengamati proses bisa terasa seperti mengawasi. Sepakati apa yang dicatat dan untuk apa. Pengetahuan proses Pak Hasan, takaran dan pemasok, bukan bahan yang perlu kamu salin ke dokumen bersama tanpa persetujuannya.

### Memakai AI dalam discovery

Alat AI bisa membantu menyusun pertanyaan, mengelompokkan catatan, atau membuat variasi gagasan. Ia tidak bisa menjadi pengguna. Jawaban yang dihasilkan model tentang "apa yang diinginkan pemilik toko" adalah dugaan yang terdengar lancar, setara anak tangga paling bawah. Jangan memasukkan data pribadi tanpa dasar yang sah, dan selalu cocokkan ringkasan dengan catatan asli.

## 2.10 Pertanyaan Lanjutan yang Sering Muncul

**"Pelanggan sudah jelas meminta. Untuk apa discovery?"** Permintaan yang jelas mempersingkat discovery, tidak menghapusnya. Cukup pastikan masalah di baliknya, seberapa sering, dan apakah ada jalan lebih murah. Kadang lima belas menit selesai.

**"Kami tidak punya pengguna."** Kalau begitu amati orang yang melakukan pekerjaan itu dengan alat lain. Cara mereka sekarang adalah pesaingmu yang sesungguhnya.

**"Pengembang tidak sabar menunggu."** Pisahkan pekerjaan yang sudah cukup jelas, misalnya perbaikan galat dan hal dasar, untuk delivery, sementara dugaan besar diuji. Libatkan pengembang dalam pengujian supaya ia melihat alasannya.

**"Hasilnya abu-abu."** Tanyakan apakah satu percobaan tambahan yang berbeda bisa mengubah keputusan. Kalau tidak, putuskan sekarang dengan pilihan yang paling mudah dibatalkan.

**"Pemilik sudah memutuskan."** Kerjakan discovery yang masih berguna di dalam keputusan itu: versi terkecil, risiko terbesar, dan ukuran yang akan ditinjau. Sampaikan keberatanmu sekali dengan bukti, lalu hormati keputusannya, selama tidak melanggar hukum atau merugikan pengguna.

## 2.11 Dari Percakapan ke Pohon: Contoh Utuh

Bagian yang paling sering macet adalah mengubah obrolan menjadi peluang. Berikut potongan percakapan Sinta dengan seorang pemilik usaha katering rumahan yang ikut percobaan (fiktif, diringkas, dicatat dengan izin).

```
Sinta   : Boleh ceritakan pesanan terakhir yang hampir kelewat?
Pemilik : Sabtu kemarin. Ada yang ubah jumlah dari 30 ke 50 kotak.
Sinta   : Ubahnya lewat apa?
Pemilik : Telepon ke suami saya. Suami bilang ke saya malamnya.
Sinta   : Lalu catatannya?
Pemilik : Di buku masih 30. Pagi itu untung saya ingat.
Sinta   : Biasanya perubahan seperti itu dicatat di mana?
Pemilik : Ya di kepala. Kalau sempat, di buku.
```

### Memisahkan tiga hal

Dari potongan ini, pisahkan fakta, tafsiran, dan gagasan.

| Jenis | Isi |
|---|---|
| Fakta yang diucapkan | Perubahan jumlah datang lewat telepon ke orang lain; buku belum diubah; diselamatkan ingatan |
| Tafsiranku | Perubahan pesanan lebih rawan daripada pesanan baru |
| Gagasan yang muncul | Riwayat perubahan; tombol ubah cepat |

Gagasan boleh dicatat, tetapi disimpan di kolom sendiri. Fakta masuk ke pohon sebagai bukti untuk peluang P2b, "perubahan pesanan tidak ikut dicatat". Satu cerita belum membuat P2b besar. Sinta lalu bertanya hal serupa kepada usaha lain.

### Mengodekan catatan

Beri setiap potongan fakta satu label pendek, nama usaha samaran, dan tanggal.

```
U3 | 12 Mei | ubah-jumlah lewat telepon, tidak dicatat
U1 | 14 Mei | tanggal kirim diganti di obrolan, catatan lama
U6 | 15 Mei | dua anggota keluarga mencatat di buku berbeda
U5 | 17 Mei | ubah-alamat ditulis di kertas tempel, buku tidak diubah
```

Lalu kelompokkan label yang serupa. Hitung berdasarkan usaha, bukan berdasarkan jumlah cerita, supaya satu pengguna yang banyak bicara tidak mendominasi.

```
Perubahan tidak tercatat : U3, U1, U5 = 3 dari 8 usaha
Catatan terpencar        : U6         = 1 dari 8 usaha
```

Hitungan ini baru dari potongan catatan di atas, sehingga bisa lebih kecil daripada angka di tabel 2.5 yang merangkum seluruh percakapan dan pengamatan. Tiga dari delapan juga tidak berarti lima sisanya tidak mengalami. Mungkin mereka belum ditanya. Tandai "belum ditanya" berbeda dengan "tidak mengalami".

### Kalau cerita saling bertentangan

Satu usaha mengatakan perubahan pesanan jarang terjadi, usaha lain setiap hari. Jangan dirata-rata. Cari apa yang membedakan: jenis barang, jarak antara pesan dan kirim, jumlah orang yang menerima pesanan. Perbedaan itu sering menunjukkan bahwa ada dua segmen dengan kebutuhan berlainan, dan produk yang mencoba melayani keduanya sekaligus akan setengah-setengah.

## 2.12 Menguji Fitur yang Bergantung pada AI

S1 bergantung pada kemampuan membaca teks obrolan yang berantakan. Dugaan semacam ini perlu cara uji sendiri, karena demo yang mulus hampir tidak membuktikan apa-apa.

**Kumpulkan contoh yang mewakili.** Sertakan yang sulit: singkatan, dua pesanan dalam satu pesan, perubahan di pesan susulan, bahasa daerah, salah ketik. Pakai hanya contoh yang diizinkan, dan hapus atau samarkan nama, alamat, serta nomor.

**Tulis jawaban benar lebih dulu.** Seseorang mengisi formulir dari tiap contoh secara manual sebelum melihat keluaran model.

**Bedakan jenis kesalahan.** Isian kosong yang membuat pengguna mengetik sendiri jauh lebih ringan daripada isian salah yang terlihat wajar, misalnya 50 menjadi 30.

| Jenis hasil | Akibat bagi pengguna | Sikap |
|---|---|---|
| Benar | Hemat waktu | Sasaran |
| Kosong atau ditandai ragu | Mengetik sebagian | Masih bisa diterima |
| Salah tetapi terlihat mencurigakan | Dikoreksi saat memeriksa | Kurangi |
| Salah dan terlihat wajar | Barang salah dibuat atau dikirim | Paling berbahaya, beri ambang sendiri |

Karena itu ambang sebaiknya dua: minimal sekian persen benar seluruhnya, dan maksimal sekian persen salah yang terlihat wajar. Contoh: dari 50 contoh, 3 salah dan terlihat wajar.

```
Salah terlihat wajar = 3 / 50 = 6%
```

Pada 120 pesanan per bulan, angka itu berarti sekitar 7 pesanan bermasalah bila tidak tertangkap saat diperiksa. Pertanyaan lanjutannya: apakah pengguna benar-benar memeriksa, atau langsung menekan simpan? Itu dugaan kemudahan pakai yang harus diamati, tidak bisa dijawab dengan uji di komputer.

**Hitung biaya per pemakaian.** Tarif layanan model berubah; cek yang terbaru sebelum menilai kelayakan usaha.

## 2.13 Membawa Temuan kepada Orang yang Memutuskan

Discovery yang hanya tinggal di kepala PM tidak mengubah apa pun. Orang yang memegang anggaran perlu cukup informasi untuk memutuskan tanpa membaca semua catatan. Susunan setengah halaman:

1. Outcome yang sedang dikejar.
2. Apa yang ditemukan, dengan jumlah usaha dan satu kutipan atau kejadian yang mewakili (tanpa identitas).
3. Apa yang belum diketahui.
4. Pilihan yang tersedia, termasuk tidak melakukan apa-apa.
5. Rekomendasi, biaya, dan kapan ditinjau.

Contoh untuk Kasus 2 di bawah: "Pengisian otomatis mencapai 62% benar seluruhnya pada 50 contoh, di bawah ambang 80%. Pilihan: perbaikan 8 jam dengan uji pada contoh baru, atau beralih ke formulir pendek. Saya sarankan memberi 8 jam, lalu beralih bila masih di bawah. Yang belum kami tahu: apakah pengguna memeriksa isian sebelum menyimpan."

Perhatikan urutannya: temuan sebelum rekomendasi, dan ketidaktahuan disebut terang. Kalau kamu mendelegasikan discovery kepada orang lain, mintalah laporan dalam bentuk yang sama, ditambah akses ke catatan aslinya.

## 2.14 Memilih Siapa yang Diajak

Kualitas temuan ditentukan oleh siapa yang kamu temui. Kalau hanya bertemu kenalan yang ramah, pohon peluangmu menggambarkan kenalanmu.

Untuk Kanvas Pesanan, Raka membagi calon peserta menurut hal yang diduga mengubah kebutuhan:

| Pembeda | Variasi yang dicari | Alasan |
|---|---|---|
| Jalur pesanan | Sebagian besar teks; sebagian besar telepon atau tatap muka | S1 bergantung pada teks |
| Jumlah pencatat | Satu orang; lebih dari satu | Catatan terpencar |
| Jenis pesanan | Stok jadi; dibuat setelah dipesan | Tanggal kirim lebih penting pada yang kedua |
| Kebiasaan sekarang | Buku; spreadsheet; tanpa catatan | Biaya pindah berbeda |

Tidak perlu semua kombinasi. Cukup pastikan tiap variasi terwakili, lalu lihat apakah kebutuhannya memang berbeda.

Jangan lupakan dua kelompok yang sering luput. Pertama, orang yang pernah mencoba lalu berhenti; mereka bisa menjelaskan hambatan yang tidak dirasakan pengguna setia. Kedua, orang yang menolak mencoba; alasan mereka menguji dugaan nilai. Hubungi dengan sopan, terima bila mereka tidak mau, dan jangan mendesak.

### Kesepakatan dengan peserta percobaan

Sampaikan sejak awal, dengan bahasa biasa:

- Apa yang sedang diuji dan berapa lama.
- Bahwa produk bisa bermasalah, sehingga catatan lama jangan dibuang dulu.
- Data apa yang disimpan, siapa yang bisa melihat, dan cara memintanya dihapus.
- Bahwa mereka boleh berhenti kapan saja tanpa perlu alasan.
- Apa yang mereka dapat, misalnya bantuan menyiapkan data. Jangan menjanjikan fitur.

Bayangkan peserta mengandalkan percobaanmu untuk pesanan musim ramai lalu datanya hilang. Permintaan agar catatan lama tetap berjalan selama percobaan bukan tanda kurang percaya diri, melainkan tanggung jawab.

### Menghitung beban percobaan

Jam tim untuk mendampingi peserta juga biaya. Misalkan 8 usaha, tiap usaha 45 menit per minggu selama 4 minggu.

```
Jam pendampingan = 8 x 0,75 x 4 = 24 jam
Porsi dari 84 jam per bulan = 24 / 84 = 29%
```

Hampir sepertiga kapasitas produk bulan itu habis untuk mendampingi. Kalau tidak direncanakan, delivery akan mundur dan discovery yang disalahkan. Kurangi peserta atau frekuensinya bila perlu, dengan sadar bahwa buktinya ikut berkurang.

## 2.15 Menyusun Siklus Discovery Dua Minggu

Gabungan semuanya, untuk Studio Kanvas:

| Hari | Kegiatan | Keluaran |
|---|---|---|
| 1 | Tegaskan outcome dan pertanyaan | Satu kalimat outcome |
| 2-4 | Percakapan dan pengamatan 3 usaha | Catatan kejadian |
| 5 | Perbarui pohon peluang | Pohon dengan hitungan bukti |
| 6 | Pilih satu peluang, buat 3 solusi | Daftar solusi |
| 7 | Petakan dugaan | Tiga dugaan teratas |
| 8 | Tulis kartu percobaan | Ambang disepakati |
| 9-13 | Jalankan percobaan | Data |
| 14 | Putuskan dan catat | Lanjut, ubah, hentikan |

"Hari" di sini hari kerja paruh waktu, sehingga siklus ini bisa memakan tiga sampai empat minggu kalender. Tidak apa-apa. Yang dijaga adalah urutannya.

### Hasil satu siklus Studio Kanvas

Sebagai penutup cerita yang berjalan, berikut catatan siklus pertama (ilustrasi). Outcome: lima dari delapan usaha mencatat hampir semua pesanan tiap minggu. Peluang terpilih: mengetik ulang isi obrolan terlalu lama. Tiga solusi: tempel teks, formulir pendek, foto layar.

Tiga dugaan teratas diuji. Sebagian besar pesanan lewat teks: lolos tipis, 70% dari 180 pesanan. Pengisian otomatis cukup benar: tidak lolos, 62% dari 50 contoh. Memeriksa lebih cepat daripada mengetik: belum diuji, karena percuma diukur selama ketepatannya rendah.

Keputusannya "ubah". Formulir pendek dibangun lebih dulu karena berguna bagi semua usaha, termasuk yang menerima pesanan lewat telepon. Pengisian otomatis diberi jatah 8 jam terpisah dengan ukuran yang sama, pada contoh baru. Foto layar disimpan sebagai cadangan.

Catatan keputusan mereka juga memuat hal yang belum diketahui: apakah formulir pendek cukup cepat saat pemilik benar-benar sibuk, dan apakah daftar kirim besok membuat mereka kembali. Dua pertanyaan itu menjadi bahan siklus berikutnya. Discovery tidak menghasilkan kepastian; ia menghasilkan langkah berikutnya yang lebih beralasan daripada sebelumnya.

### Daftar periksa sebelum menyerahkan ke delivery

Sebelum sebuah solusi masuk antrean bangun, periksa bahwa:

- Masalahnya tertulis tanpa nama fitur dan punya bukti dari pengguna.
- Dugaan yang fatal sudah diuji, atau risikonya diterima secara sadar oleh pemegang keputusan.
- Pengembang sudah melihat contoh nyata, termasuk yang sulit.
- Ukuran keberhasilan setelah rilis sudah disepakati.
- Batas yang tidak dikerjakan sudah disebut.
- Data yang dipakai selama percobaan sudah dihapus atau disimpan sesuai kesepakatan dengan peserta.

Kalau satu butir belum terpenuhi, itu tidak selalu berarti berhenti. Tulis alasannya, siapa yang menerima risikonya, dan kapan akan diperiksa. Cara mengubah temuan menjadi user story dan kriteria terima dibahas di bab 6.

## 2.16 Studi Kasus

### Kasus 1: Grafik yang diminta

Pemilik salah satu usaha percobaan meminta grafik penjualan. Sinta bertanya kapan terakhir kali ia membutuhkannya. Jawabannya: saat memutuskan berapa wadah kaca dipesan untuk bulan depan. Ia menebak, lalu kelebihan.

Pernyataan masalahnya: ketika akan memesan wadah, pemilik tidak tahu berapa yang akan terpakai karena pesanan mendatang tersebar, sehingga memesan berlebih atau kurang. Solusi yang lebih tepat mungkin daftar kebutuhan wadah dari pesanan yang belum dikirim. Grafik penjualan bulan lalu justru tidak menjawab pertanyaan tentang bulan depan.

Percobaan: Bayu menghitung daftar itu dengan tangan dari catatan yang ada dan memberikannya dua kali. Kalau pemilik memakainya saat memesan dan memintanya lagi tanpa ditawari, lanjut.

### Kasus 2: Dugaan yang runtuh

Tim yakin pengisian otomatis dari teks obrolan akan menjadi andalan. Uji ketepatan luring pada 50 contoh yang sudah diizinkan dan disamarkan identitasnya menghasilkan: 31 terisi benar seluruhnya, 12 salah satu isian, 7 salah lebih dari satu.

```
Benar seluruhnya = 31 / 50 = 62%
Ada kesalahan    = 19 / 50 = 38%
```

Ambang yang disepakati adalah 80% benar seluruhnya. Hasilnya jauh di bawah. Bayu berargumen ketepatan bisa naik dengan lebih banyak kerja. Raka bertanya: berapa jam, dan apa buktinya akan naik? Mereka memberi batas 8 jam untuk satu perbaikan yang spesifik, dengan uji pada contoh baru, bukan 50 contoh yang sama. Kalau tetap di bawah ambang, mereka beralih ke formulir pendek.

Pelajaran: memberi kesempatan kedua boleh, asalkan dibatasi jam dan ukurannya tetap. Menguji ulang pada contoh yang dipakai untuk memperbaiki akan menghasilkan angka yang terlalu bagus. Selama perbaikan berjalan, formulir pendek tetap dibangun sehingga pengguna percobaan tidak menunggu hasil eksperimen. Catat juga jenis kesalahan yang paling sering, karena itu menentukan apakah 8 jam diarahkan ke tempat yang tepat atau hanya ke contoh yang kebetulan menonjol.

### Kasus 3: Masalahnya bukan di aplikasi

Dina yakin pesanan terlambat karena tidak ada aplikasi pencatatan. Ia menelusuri sepuluh keterlambatan terakhir bersama Pak Hasan. Hasilnya: enam karena wadah datang terlambat dari pemasok, tiga karena antrean produksi menumpuk, satu karena pesanan lupa dicatat.

```
Terkait pencatatan = 1 / 10 = 10%
Terkait pasokan    = 6 / 10 = 60%
Terkait kapasitas  = 3 / 10 = 30%
```

Aplikasi pencatatan hanya menyentuh sebagian kecil. Langkah yang lebih berguna adalah membicarakan waktu pemesanan wadah dan batas pesanan per minggu (lihat OPS3 dan C07). Discovery yang jujur kadang berkesimpulan bahwa produkmu bukan jawabannya.

## 2.17 Kesalahan Umum

**Memulai dari solusi lalu mencari pembenaran.** Perbaikan: tulis masalah tanpa nama fitur.

**Bertanya "maukah kamu memakai ini?"** Perbaikan: tanyakan kejadian lalu dan amati.

**Tidak punya outcome.** Catatan menumpuk tanpa arah. Perbaikan: satu outcome per siklus.

**Hanya PM yang bertemu pengguna.** Perbaikan: desainer dan pengembang bergantian hadir.

**Ambang ditentukan setelah hasil terlihat.** Perbaikan: kartu percobaan.

**Menguji hal mudah, bukan hal berbahaya.** Menguji warna tombol ketika belum tahu apakah ada yang mau mencatat. Perbaikan: petakan dugaan.

**Membangun untuk menguji.** Perbaikan: cari cara manual atau kertas.

**Mengelabui pengguna demi data.** Perbaikan: jujur tentang status percobaan.

**Discovery tanpa akhir.** Perbaikan: batasi waktu; keputusan diambil dengan bukti yang ada.

## Rangkuman

- Discovery mencari apa yang layak dibangun; delivery membangunnya. Keduanya berjalan berdampingan.
- Mulai dari outcome sebagai saringan.
- Permintaan solusi digali menjadi pernyataan masalah yang menyebut siapa, situasi, sebab, akibat, dan cara mengatasi saat ini.
- Bukti punya tingkat kekuatan. Perilaku lebih kuat daripada pendapat.
- Pohon peluang menghubungkan outcome, peluang, solusi, dan percobaan.
- Uji dugaan yang fatal bila salah dan lemah buktinya.
- Percobaan punya ambang yang ditulis lebih dulu, biaya kecil, dan jujur kepada pengguna.
- Akhiri dengan lanjut, ubah, atau hentikan, dan catat pelajarannya.

## Glosarium

| Istilah | Arti |
|---|---|
| Discovery | Kegiatan mencari tahu apa yang layak dibangun |
| Delivery | Kegiatan membangun dan merilis |
| Pernyataan masalah | Rumusan siapa, situasi, sebab, akibat, cara saat ini |
| Peluang (dalam pohon) | Kebutuhan atau kesulitan dari sudut pengguna |
| Opportunity solution tree | Pohon outcome, peluang, solusi, percobaan |
| Dugaan penopang | Dugaan yang bila salah meruntuhkan gagasan |
| Kartu percobaan | Catatan dugaan, cara, ukuran, ambang, waktu, biaya |
| Cara mengakali | Jalan buatan pengguna untuk mengatasi masalah |
| Layanan manual di balik layar | Fungsi yang dijalankan orang selama percobaan, dengan pemberitahuan |
| Uji pintu palsu | Mengukur minat lewat tautan ke fitur yang belum ada, dengan penjelasan jujur |
| Biaya tenggelam | Biaya sudah keluar yang tidak boleh menentukan keputusan berikutnya |

## Soal Latihan

### A. Konsep

1. Apa beda discovery dan delivery, dan apa akibatnya bila standar salah satunya dipakai untuk yang lain?
2. Mengapa permintaan solusi dari pengguna tidak boleh diabaikan tetapi juga tidak boleh langsung dikerjakan?
3. Urutkan dari terlemah: pengguna berkata akan membayar; pengguna membayar uang muka; rekan setim yakin; pengguna bercerita tentang kejadian minggu lalu. Jelaskan.
4. Apa yang dimaksud "peluang" dalam pohon peluang, dan bagaimana bedanya dengan solusi?
5. Mengapa ambang berhasil harus ditulis sebelum percobaan?

### B. Hitungan dan Penerapan

6. Ubah "Kami butuh fitur pengingat pelunasan" menjadi pernyataan masalah memakai pola di 2.3. Tandai bagian yang masih dugaan.
7. Sebuah usaha mencatat 200 pesanan per bulan. Cara lama 75 detik per pesanan, cara baru 30 detik. Cara baru menimbulkan kesalahan pada 8% pesanan, tiap pembetulan 150 detik. Hitung hemat bersih per bulan dalam menit.
8. Dalam uji dengan 40 usaha, 25 membuka fitur, 10 menyelesaikan satu kali, 4 memakainya lagi minggu berikutnya. Hitung persentase tiap tahap terhadap 40 dan terhadap tahap sebelumnya. Tahap mana yang paling perlu diselidiki?
9. Membangun sebuah fitur butuh 120 jam pada Rp150.000 per jam. Peluang gagal dinilai 30%. Percobaan 12 jam diperkirakan mampu mengungkap dua pertiga kasus gagal. Hitung biaya membangun, kerugian harapan, manfaat harapan percobaan, dan selisihnya dengan biaya percobaan.
10. Tulis kartu percobaan untuk dugaan "pemilik usaha mau memperbarui status pesanan sendiri".

### C. Kasus

11. Tiga dari delapan usaha percobaan meminta "aplikasi di komputer, bukan hanya ponsel". Susun rencana discovery: apa yang ditanyakan, bukti apa yang dicari, dua penjelasan yang mungkin, minimal tiga solusi berbeda, dan percobaan untuk dugaan paling berbahaya.
12. Sebuah percobaan formulir pendek menghasilkan 3 dari 8 usaha mencatat setidaknya 80% pesanan, padahal ambang lanjut 5 dari 8. Sinta ingin melanjutkan karena dua usaha sangat antusias. Apa yang kamu lakukan? Sertakan apa yang perlu diperiksa sebelum memutuskan dan apa yang tidak boleh diubah.

## Tugas Lapangan: Satu Siklus Discovery Kecil

Kerjakan dalam satu sampai dua minggu.

1. Tulis satu outcome untuk produk atau lini pilihanmu.
2. Lakukan minimal tiga percakapan atau pengamatan, dengan izin, tanpa menyalin data yang tidak perlu. Catat kejadian terpisah dari dugaan.
3. Buat pohon peluang satu halaman, beri tanda jumlah bukti pada tiap peluang.
4. Pilih satu peluang, tulis tiga solusi berbeda, dan petakan minimal lima dugaan.
5. Buat satu kartu percobaan, jalankan, lalu tulis keputusan lanjut, ubah, atau hentikan.
6. Refleksi setengah halaman: apa yang mengejutkan, dan dugaan mana yang dulu kamu anggap pasti?

## Bacaan Lanjutan

- Teresa Torres, *Continuous Discovery Habits*.
- Rob Fitzpatrick, *The Mom Test*.
- Erika Hall, *Just Enough Research*.
- Steve Portigal, *Interviewing Users*.
- David J. Bland dan Alexander Osterwalder, *Testing Business Ideas*.
