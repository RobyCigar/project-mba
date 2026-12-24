# Bab 8. Metrik Produk: Aktivasi, Retensi, dan North Star

> TEC1 Product Management, bab 8. Bab 7 membawa produk ke pengguna. Bab ini membahas cara mengetahui apakah produk itu benar-benar berguna bagi mereka, dan apa yang perlu dikerjakan berikutnya. Corong pemasaran dan biaya akuisisi sudah disinggung di C06 dan hanya dipakai seperlunya. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Memilih metrik berdasarkan keputusan yang hendak diambil.
2. Mendefinisikan pengguna aktif dan momen aktivasi secara tepat.
3. Membaca tabel kohort untuk menilai retensi.
4. Merumuskan north star beserta metrik masukan dan metrik pengaman.
5. Menyusun rencana pencatatan peristiwa yang hemat dan menghormati privasi.
6. Menafsirkan angka kecil dengan kehati-hatian dan mengenali jebakan umum.
7. Menjalankan tinjauan metrik yang menghasilkan keputusan.

## Cara Belajar Bab Ini

Siapkan sembilan sampai sepuluh jam: empat jam membaca dan menghitung ulang contoh, dua jam soal latihan, sisanya untuk tugas lapangan. Lembar kerja biasa cukup untuk semua hitungan di sini. Kalau kamu punya data dari tugas bab 7, pakai itu. Kalau belum punya, buat data contoh 20 pengguna dan latih cara menghitungnya.

Sebagai mahasiswa sistem informasi, kamu mungkin tergoda membangun dasbor lebih dulu. Tahan dulu. Dasbor yang bagus untuk pertanyaan yang salah hanya mempercepat kebingungan. Mulai dari pertanyaan di atas kertas.

## 8.1 Mengukur untuk Memutuskan

Metrik adalah angka yang dipakai untuk menilai keadaan dan mengambil tindakan. Kata "tindakan" penting. Bila sebuah angka naik atau turun dan tidak ada yang akan dilakukan secara berbeda, angka itu hanya hiasan.

Sebelum memilih metrik, tulis tiga hal:

1. Keputusan apa yang menunggu?
2. Angka apa yang akan membuat saya memilih A daripada B?
3. Kapan saya akan melihatnya?

Contoh: Studio Kanvas harus memutuskan apakah dua minggu berikutnya dipakai untuk memperbaiki onboarding atau menambah fitur cetak nota. Angka yang relevan adalah berapa persen pendaftar yang sampai pada pemakaian inti, dan berapa persen pengguna aktif yang meminta nota. Jumlah pengikut media sosial tidak membantu memilih.

### Metrik bukan target otomatis

Ada ungkapan yang sering dikaitkan dengan ekonom Charles Goodhart: ketika sebuah ukuran dijadikan target, ia cenderung berhenti menjadi ukuran yang baik. Bila tim dinilai dari jumlah pesanan yang tercatat, seseorang bisa memecah satu pesanan menjadi beberapa. Bila dinilai dari jumlah pendaftar, seseorang bisa mendaftarkan akun kosong. Ini tidak selalu niat buruk. Orang menyesuaikan diri dengan apa yang dihargai.

Karena itu, pasangkan setiap target dengan pengaman, dibahas di bagian 8.8.

### Angka mentah dan rasio

Angka mentah (40 pendaftar) menunjukkan skala. Rasio (60% sampai pemakaian inti) menunjukkan mutu. Kamu butuh keduanya. Rasio 100% dari dua orang tidak berarti produk sudah sempurna, dan 500 pendaftar tanpa rasio tidak berarti apa-apa.

## 8.2 Peta Metrik Perjalanan Pengguna

Salah satu kerangka yang banyak dipakai, dikenalkan oleh Dave McClure, membagi perjalanan menjadi akuisisi, aktivasi, retensi, referral, dan pendapatan.

| Tahap | Pertanyaan | Contoh untuk Kanvas Pesanan |
| --- | --- | --- |
| Akuisisi | Dari mana orang datang? | Pendaftar per saluran |
| Aktivasi | Apakah mereka merasakan manfaat pertama? | Mencatat 5 pesanan dalam 7 hari |
| Retensi | Apakah mereka kembali? | Masih mencatat pesanan pada minggu ke-4 |
| Referral | Apakah mereka mengajak orang lain? | Usaha baru yang datang dari rekomendasi |
| Pendapatan | Apakah mereka membayar? | Pelanggan berbayar dan pendapatan bulanan |

Urutannya bukan jaminan bahwa semua orang berjalan lurus. Orang bisa membayar lalu berhenti, atau tidak pernah membayar tetapi merekomendasikan. Peta ini membantu menemukan kebocoran, bukan memaksa setiap orang mengikuti garis.

Untuk tim kecil, jangan mengukur lima tahap dengan sama rinci. Pada masa awal, aktivasi dan retensi biasanya paling penting. Menambah pendaftar ke produk yang tidak dipakai lagi setelah seminggu sama dengan menuang air ke ember bocor.

## 8.3 Siapa yang Disebut Aktif

Kata "aktif" berarti berbeda di setiap tim. Ada yang menganggap membuka aplikasi sudah aktif. Ada yang mensyaratkan tindakan bermakna. Pilih definisi yang menunjukkan nilai diterima.

Untuk Kanvas Pesanan, membuka aplikasi bisa terjadi karena notifikasi atau salah sentuh. Definisi yang lebih baik: **usaha aktif minggu ini adalah usaha yang mencatat atau memperbarui status minimal satu pesanan dalam tujuh hari terakhir**.

Perhatikan satuannya: usaha, bukan orang. Di Pelita Jaya, Dina dan dua karyawan mungkin memakai akun yang sama atau terpisah. Bila kamu menghitung orang, satu pabrik terlihat seperti tiga pelanggan. Karena yang membayar adalah usaha, hitung usaha, dan catat pengguna di dalamnya sebagai informasi tambahan.

### Definisi ditulis, bukan diingat

Buat kamus metrik singkat. Setiap entri berisi nama, rumus, satuan, jendela waktu, sumber data, pengecualian, dan pemilik.

```
Nama        : Usaha aktif mingguan
Rumus       : jumlah usaha dengan >= 1 pesanan dicatat/diubah statusnya
Satuan      : usaha
Jendela     : 7 hari, Senin sampai Minggu, waktu setempat
Sumber      : peristiwa pesanan_dibuat, status_diubah
Dikecualikan: akun tim, akun uji, akun contoh
Pemilik     : Raka
```

Pengecualian akun uji terdengar sepele, tetapi pada produk dengan 30 pengguna, tiga akun tim menggelembungkan angka 10%.

## 8.4 Aktivasi

**Aktivasi** terjadi ketika pengguna baru pertama kali merasakan nilai yang dijanjikan. Untuk aplikasi pesanan, nilainya bukan membuat akun, melainkan melihat pesanan sendiri tersusun sehingga tidak terlewat.

### Menemukan momen aktivasi

Mulai dari dugaan, lalu uji dengan data. Kelompokkan pengguna lama menurut apa yang mereka lakukan di hari-hari pertama, lalu bandingkan berapa yang bertahan.

| Perilaku dalam 7 hari pertama | Usaha | Masih aktif minggu ke-4 | Retensi |
| --- | --- | --- | --- |
| 0 sampai 2 pesanan | 30 | 3 | 10% |
| 3 sampai 4 pesanan | 20 | 7 | 35% |
| 5 pesanan atau lebih | 50 | 30 | 60% |

Usaha yang mencatat lima pesanan atau lebih jauh lebih sering bertahan. Ini **korelasi**, bukan bukti bahwa memaksa orang mencatat lima pesanan akan membuat mereka bertahan. Mungkin usaha yang pesanannya memang banyak lebih membutuhkan aplikasi sejak awal. Pakai temuan ini sebagai petunjuk, lalu uji: apakah mempermudah pencatatan lima pesanan pertama menaikkan retensi pada kelompok yang sebanding?

### Menghitung tingkat aktivasi

```
Tingkat aktivasi = pendaftar yang memenuhi definisi aktivasi
                   dalam jendela waktu / seluruh pendaftar kohort itu
```

Jendela waktu harus sama untuk semua kohort. Pendaftar kemarin belum punya tujuh hari penuh, jadi jangan dimasukkan ke perhitungan. Menyertakan mereka menurunkan angka secara palsu.

Dari 100 pendaftar pada tabel, 50 mencapai lima pesanan, sehingga tingkat aktivasi 50%.

### Waktu menuju nilai

Ukur juga berapa lama dari mendaftar sampai aktivasi. Gunakan **median**, nilai tengah, karena satu orang yang butuh 30 hari tidak seharusnya mendominasi. Misalkan waktu aktivasi tujuh usaha dalam hari: 1, 1, 2, 2, 3, 4, 14. Median adalah 2 hari, sedangkan rata-rata 3,9 hari. Bila median turun setelah perbaikan onboarding, orang sampai ke manfaat lebih cepat.

Median hanya menghitung mereka yang sampai. Selalu tampilkan bersama tingkat aktivasi. Median bisa membaik karena pengguna lambat menyerah dan tidak masuk hitungan sama sekali.

### Memperbaiki aktivasi tanpa memaksa

Cara yang sehat: mengurangi isian, memberi contoh, membantu impor, memberi petunjuk pada saat dibutuhkan. Cara yang tidak sehat: menahan data sampai pengguna mengundang teman, mengirim pengingat bertubi-tubi, atau membuat tombol berhenti sulit ditemukan. Cara kedua bisa menaikkan angka sementara, tetapi merusak kepercayaan.

## 8.5 Retensi

**Retensi** adalah bagian pengguna yang tetap memakai setelah jangka tertentu. Ia menjawab pertanyaan paling penting: apakah produk ini masih berguna setelah rasa penasaran habis?

### Kohort

**Kohort** adalah kelompok yang mulai pada periode sama, misalnya mendaftar pada minggu yang sama. Dengan memisahkan kohort, pengguna lama dan baru tidak tercampur.

| Kohort | Pendaftar | Minggu 1 | Minggu 2 | Minggu 3 | Minggu 4 |
| --- | --- | --- | --- | --- | --- |
| A | 20 | 14 | 11 | 10 | 9 |
| B | 25 | 18 | 15 | 14 | belum ada |
| C | 30 | 24 | 20 | belum ada | belum ada |

Dalam persen:

| Kohort | Minggu 1 | Minggu 2 | Minggu 3 | Minggu 4 |
| --- | --- | --- | --- | --- |
| A | 70% | 55% | 50% | 45% |
| B | 72% | 60% | 56% | belum ada |
| C | 80% | 66,7% | belum ada | belum ada |

Cara membaca ada dua arah. Ke kanan: bagaimana sebuah kohort menyusut seiring waktu. Ke bawah: apakah kohort yang lebih baru lebih baik daripada yang lama pada umur yang sama. Di sini minggu 2 naik dari 55% ke 60% lalu 66,7%. Perbaikan onboarding mungkin membantu. Tetapi ukuran kohort hanya 20 sampai 30, jadi satu usaha setara 3 sampai 5 poin persen.

Sel "belum ada" tidak boleh diisi nol. Kohort C belum menjalani minggu ke-3.

### Bentuk kurva

Kalau kamu menggambar persen retensi dari minggu ke minggu, ada tiga bentuk yang sering terlihat:

- **Terus turun menuju nol.** Produk dicoba lalu ditinggalkan. Menambah pendaftar tidak menyelesaikan apa pun.
- **Turun lalu mendatar.** Sebagian orang menemukan nilai tetap. Ini tanda baik; pertanyaan berikutnya adalah siapa mereka.
- **Turun lalu naik lagi.** Orang kembali, mungkin karena musim atau fitur baru. Periksa sebabnya sebelum menyimpulkan.

Kohort A tampak melandai: 70, 55, 50, 45. Butuh beberapa minggu lagi untuk tahu apakah ia berhenti turun.

### Cara menghitung retensi harus konsisten

Ada dua definisi umum. **Retensi pada minggu ke-N** menghitung yang aktif tepat di minggu itu. **Retensi bertahan** menghitung yang aktif di minggu itu atau sesudahnya. Angkanya berbeda, dan yang kedua bisa berubah mundur saat orang kembali. Pilih satu, tulis di kamus metrik, dan jangan beralih diam-diam.

Penyebutnya juga harus jelas: seluruh pendaftar, atau hanya yang sudah teraktivasi. Retensi dari yang teraktivasi menunjukkan apakah produk tetap berguna setelah manfaat pertama. Retensi dari semua pendaftar menunjukkan gambaran penuh. Tampilkan keduanya bila perlu, dengan label.

### Churn

**Churn** adalah kebalikan retensi: bagian yang berhenti. Untuk pelanggan berbayar:

```
Churn bulanan = pelanggan yang berhenti selama bulan itu /
                pelanggan berbayar di awal bulan
```

Bila awal bulan ada 40 usaha berbayar dan 2 berhenti, churn 5%. Pelanggan yang baru masuk di tengah bulan tidak ikut penyebut.

## 8.6 Frekuensi Alami dan Stickiness

Tidak semua produk seharusnya dipakai setiap hari. Aplikasi pajak tahunan yang dibuka sekali setahun bisa sangat berhasil. Tentukan **frekuensi alami** masalahnya. Pesanan lilin datang hampir setiap hari di musim ramai dan beberapa kali seminggu di musim sepi. Jadi satuan mingguan masuk akal untuk Kanvas Pesanan.

Rasio pengguna aktif harian terhadap bulanan (**DAU/MAU**) sering dipakai sebagai ukuran kelekatan. WAU/MAU berguna bila ritmenya mingguan.

```
DAU rata-rata = 18, MAU = 60  ->  DAU/MAU = 30%
WAU = 42, MAU = 60            ->  WAU/MAU = 70%
```

Jangan menyalin angka patokan dari aplikasi media sosial. Bandingkan dengan dirimu sendiri dari waktu ke waktu, dan dengan frekuensi masalah yang nyata. Mendorong orang membuka aplikasi pencatatan pesanan setiap hari ketika pesanannya datang dua kali seminggu hanya menghasilkan gangguan.

## 8.7 North Star

**North star metric** adalah satu ukuran utama yang menunjukkan bahwa pengguna menerima nilai, dan yang bila tumbuh sehat akan mendukung usaha. Ia bukan satu-satunya angka yang kamu lihat. Ia alat untuk menyelaraskan orang.

Ciri north star yang berguna:

1. Mencerminkan nilai bagi pengguna, bukan sekadar pendapatan atau kesibukan.
2. Bisa dipengaruhi oleh pekerjaan tim.
3. Bisa diukur dengan definisi jelas.
4. Sulit dinaikkan dengan cara yang merugikan pengguna (ini tidak pernah sempurna, maka ada pengaman).

Untuk Kanvas Pesanan:

```
North star: jumlah usaha yang menandai minimal 5 pesanan
            sebagai "terkirim" dalam satu minggu
```

Mengapa bukan "jumlah pesanan dicatat"? Karena mencatat tanpa mengirim belum tentu berguna, dan satu pabrik besar bisa mendominasi total. Mengapa bukan pendapatan? Pendapatan penting, tetapi ia bisa naik karena harga naik sementara pemakaian turun. Ambang lima pesanan harus diperiksa: usaha dengan tiga pesanan besar per minggu mungkin mendapat nilai penuh tetapi tidak terhitung. Ambang adalah pilihan yang perlu ditinjau bersama data.

### Metrik masukan

North star sulit digerakkan secara langsung. Pecah menjadi **metrik masukan** yang bisa dikerjakan.

```
North star minggu ini =
  north star minggu lalu
  + usaha baru yang masuk
  + usaha lama yang kembali
  - usaha yang keluar
```

Contoh: minggu lalu 40, usaha baru 8, kembali 2, keluar 6.

```
North star = 40 + 8 + 2 - 6 = 44
Rasio masuk terhadap keluar = (8 + 2) / 6 = 1,67
```

Rasio di atas 1 berarti bertumbuh. Tetapi 44 bisa dicapai dengan cara berbeda: banyak masuk dan banyak keluar, atau sedikit masuk dan hampir tidak ada yang keluar. Cara kedua jauh lebih sehat, karena tidak bergantung pada pasokan pendaftar terus-menerus.

Masukan yang bisa dikerjakan tim: tingkat aktivasi (menambah usaha baru yang masuk), retensi (mengurangi yang keluar), dan kedalaman pemakaian (lebih banyak usaha melewati ambang).

### Pohon metrik

```
Usaha dengan >= 5 pesanan terkirim per minggu
  |-- Usaha baru yang masuk
  |     |-- pendaftar per saluran
  |     |-- tingkat aktivasi
  |-- Usaha yang bertahan
  |     |-- retensi minggu ke-4
  |     |-- galat saat menyimpan pesanan
  |-- Kedalaman pemakaian
        |-- pesanan dicatat per usaha aktif
        |-- persen pesanan yang statusnya diperbarui
```

Pohon ini membantu memilih pekerjaan. Bila retensi baik tetapi aktivasi rendah, onboarding lebih mendesak daripada fitur laporan.

### Hubungan dengan visi, strategi, dan roadmap

North star harus selaras dengan visi dan strategi produk dari bab 3, serta hasil yang ditulis di roadmap bab 5. Bila strategi memilih usaha produksi rumahan, ambang dan pohon metrik harus disusun untuk mereka. Jangan mengganti north star setiap bulan hanya karena angkanya mengecewakan.

### Menetapkan target dari garis dasar

Target tanpa garis dasar hanyalah harapan. **Garis dasar** adalah nilai metrik saat ini, diukur dengan definisi yang sama dengan yang akan dipakai nanti. Kumpulkan setidaknya empat minggu sebelum menetapkan angka, supaya kamu melihat naik turun yang biasa. Bila tingkat aktivasi bergerak antara 44% dan 56% tanpa ada perubahan apa pun, kenaikan ke 54% minggu depan bukan berita.

Tulis target dalam bentuk dari, ke, dan kapan, disertai cara yang akan dicoba:

```
Aktivasi 7 hari: dari 50% menjadi 65% pada akhir kuartal,
melalui impor daftar produk dan formulir pesanan multi-warna.
Pengaman: galat simpan tetap di bawah 1%.
```

Cara mencapai boleh berubah bila ternyata tidak bekerja, sedangkan definisi metrik sebaiknya tidak. Bila target meleset, tanyakan apa yang dipelajari sebelum menanyakan siapa yang salah. Tim yang takut pada angka akan memilih target yang mudah atau merapikan datanya.

### North star untuk jenis usaha lain

Cara berpikirnya tidak terbatas pada aplikasi pesanan. Untuk usaha media Studio Kanvas, jumlah tayangan mudah naik tetapi tidak selalu berarti berguna. Calon ukuran yang lebih dekat ke nilai adalah jumlah pembaca yang kembali membaca minimal dua tulisan dalam sebulan. Untuk fitur berbantuan AI, jumlah permintaan yang dikirim juga menipu, karena permintaan berulang bisa berarti hasil pertamanya buruk. Ukur hasil yang dipakai, misalnya draf yang disimpan atau dikirim setelah diperiksa pengguna, dengan pengaman berupa laporan hasil keliru.

Untuk pabrik lilin sebagai usaha fisik, pertanyaan yang setara bisa berupa jumlah pelanggan yang memesan ulang dalam sembilan puluh hari, dengan pengaman pesanan yang terlambat atau salah warna. Data semacam ini cukup diambil dari buku pesanan. Semua contoh ini dugaan awal yang perlu diuji, bukan ukuran baku.

## 8.8 Metrik Pengaman

**Metrik pengaman** (guardrail) adalah angka yang tidak boleh memburuk saat tim mengejar target. Contoh untuk Kanvas Pesanan:

| Target yang dikejar | Pengaman |
| --- | --- |
| Tingkat aktivasi | Galat simpan, keluhan, pembatalan akun |
| Usaha aktif mingguan | Jumlah notifikasi per usaha, persen yang mematikan notifikasi |
| Pendapatan bulanan | Churn, permintaan pengembalian uang |
| Kecepatan rilis fitur | Insiden data, waktu pemulihan |

Tulis batasnya sebelum eksperimen, misalnya "galat simpan tidak boleh melebihi 1% dari percobaan simpan". Bila pengaman terlanggar, hentikan, walaupun target naik.

## 8.9 Instrumentasi: Mencatat Peristiwa

Untuk mengukur, produk harus mencatat. **Peristiwa** adalah catatan bahwa sesuatu terjadi: akun dibuat, pesanan dibuat, status diubah. Susun rencana pencatatan sebelum menulis kode.

| Peristiwa | Kapan tercatat | Atribut | Dipakai untuk |
| --- | --- | --- | --- |
| akun_dibuat | Pendaftaran berhasil | saluran, tanggal | Kohort, akuisisi |
| pesanan_dibuat | Pesanan tersimpan | id usaha, tanggal kirim | Aktivasi, pemakaian |
| status_diubah | Status disimpan | id usaha, status baru | North star |
| simpan_gagal | Penyimpanan gagal | jenis galat | Pengaman |

Prinsip praktis:

- Catat hanya yang akan dipakai. Setiap data tambahan adalah biaya dan risiko.
- Jangan mencatat nama, nomor telepon, alamat, atau isi pesanan pelanggan dalam alat analisis. Cukup pengenal acak usaha.
- Catat peristiwa saat berhasil di server, bukan saat tombol ditekan, agar angka tidak menghitung kegagalan sebagai keberhasilan.
- Beri tahu pengguna apa yang dicatat dan untuk apa. Cek kewajiban privasi yang berlaku.
- Batasi siapa yang bisa melihat data dan tetapkan berapa lama disimpan.

### Menguji pencatatan

Lakukan satu alur lengkap dengan akun uji, lalu periksa satu per satu peristiwa yang muncul. Periksa zona waktu, pencatatan ganda saat koneksi lambat, dan pengecualian akun tim. Banyak keputusan salah berasal dari data yang tidak pernah diperiksa. Bila angka melonjak tiba-tiba, curigai pencatatan sebelum merayakan.

### Lembar kerja cukup di awal

Dengan 40 pengguna, sebuah kueri mingguan ke basis data yang disalin ke lembar kerja sudah cukup. Alat analitik pihak ketiga boleh dipakai, tetapi cek data apa yang dikirim ke luar dan syarat terbarunya.

### Ketika pengguna bekerja tanpa sinyal atau di luar aplikasi

Sebagian nilai tidak meninggalkan jejak. Dina bisa membuka daftar pesanan pagi hari, menyalinnya ke papan tulis di ruang produksi, lalu karyawan bekerja dari papan itu sepanjang hari. Menurut peristiwa, aplikasi hanya dipakai lima menit. Menurut pabrik, aplikasi mengatur seluruh pekerjaan hari itu. Karena itu jangan memakai lama pemakaian sebagai ukuran nilai, dan catat kebiasaan semacam ini dari kunjungan. Temuan itu juga bisa menjadi ide produk, misalnya halaman cetak daftar kirim harian, yang perlu diuji seperti ide lain sebelum dibangun. Bila penyimpanan dilakukan saat sinyal lemah, pastikan waktu kejadian dan waktu tersinkron dibedakan, agar pesanan hari Senin tidak terhitung sebagai pemakaian hari Rabu.

Uji aturan ini dengan mematikan koneksi ponsel, mencatat satu pesanan, lalu menyalakannya lagi dan memeriksa tanggal yang tersimpan di server.

## 8.10 Pendapatan dan Ekonomi Sederhana

Metrik produk harus terhubung ke uang tanpa menjadikannya satu-satunya ukuran. Tiga angka dasar:

- **MRR** (pendapatan berulang bulanan) = jumlah pelanggan berbayar kali harga bulanan.
- **ARPU** (pendapatan rata-rata per pelanggan) = MRR dibagi pelanggan berbayar.
- **Churn** = bagian pelanggan berbayar yang berhenti.

Dengan 30 usaha membayar Rp49.000, MRR Rp1.470.000. Sumbangan setelah biaya variabel Rp9.000 adalah Rp40.000 per usaha per bulan. Bila churn bulanan 5% dan bertahan tetap, perkiraan kasar lama berlangganan 1 / 0,05 = 20 bulan, sehingga nilai sumbangan sepanjang hubungan sekitar Rp800.000.

Perkiraan itu rapuh. Churn dari 30 pelanggan sangat berubah-ubah, dan produk berumur tiga bulan belum punya bukti hubungan 20 bulan. Jangan memakai angka ini untuk membenarkan biaya akuisisi besar. Perhitungan nilai pelanggan yang lebih teliti ada dalam mata kuliah pemasaran dan keuangan.

## 8.11 Membaca Angka Kecil

Kebanyakan produk awal bekerja dengan sampel kecil. Angka 60% dari 20 orang bukan "60%" yang pasti. Sebagai gambaran kasar, galat baku proporsi adalah akar dari p(1 - p)/n.

```
p = 0,6, n = 20
galat baku = akar(0,6 x 0,4 / 20) = 0,11
rentang kira-kira 95% = 0,6 +/- 1,96 x 0,11 = sekitar 38% sampai 82%

p = 0,6, n = 200
galat baku = 0,035
rentang = sekitar 53% sampai 67%
```

Pendekatan ini kurang tepat untuk sampel sangat kecil atau proporsi dekat 0 atau 100%. Pelajarannya tetap berlaku: perbedaan 60% dan 70% pada 20 orang tidak cukup untuk menyatakan ada perbaikan.

Yang bisa dilakukan saat data kecil:

- Gabungkan beberapa kohort bila kondisinya sama.
- Tunggu lebih lama sebelum menyimpulkan.
- Lengkapi dengan wawancara dan pengamatan.
- Utamakan perbaikan yang efeknya diharapkan besar.
- Sebut jumlah mentah di samping persen: "12 dari 20", bukan hanya "60%".

### Eksperimen

**Uji A/B** membagi pengguna secara acak ke dua versi dan membandingkan hasilnya. Ia bisa menunjukkan sebab-akibat, tetapi membutuhkan banyak pengguna untuk mendeteksi perbedaan kecil. Dengan 40 usaha, uji A/B warna tombol tidak akan memberi jawaban. Lebih berguna menguji perubahan besar, mendampingi lima orang, atau membandingkan kohort sebelum dan sesudah sambil mengakui bahwa hal lain (musim, saluran) juga berubah.

Bila melakukan eksperimen, tulis hipotesis, metrik utama, pengaman, ukuran sampel, dan lama uji sebelum mulai. Jangan berhenti begitu hasil terlihat bagus. Jangan menguji harga atau hal sensitif pada orang tanpa memikirkan keadilan bagi mereka.

## 8.12 Jebakan Umum dalam Membaca Data

### Metrik kebanggaan

**Vanity metric** terlihat mengesankan tetapi tidak membantu memutuskan: total unduhan sepanjang masa, total akun, jumlah tayangan. Angka kumulatif hampir selalu naik, bahkan ketika produk sekarat. Ganti dengan angka per periode dan per kohort.

### Perubahan campuran

Total bisa turun walau setiap bagian membaik.

| Saluran | Bulan 1 | Aktivasi | Bulan 2 | Aktivasi |
| --- | --- | --- | --- | --- |
| Komunitas | 24 dari 40 | 60% | 21 dari 30 | 70% |
| Iklan | 2 dari 10 | 20% | 21 dari 70 | 30% |
| Total | 26 dari 50 | 52% | 42 dari 100 | 42% |

Setiap saluran naik 10 poin, tetapi total turun 10 poin karena bagian pendaftar dari iklan, yang aktivasinya rendah, membesar. Fenomena seperti ini dikenal sebagai paradoks Simpson. Pecah angka menurut kelompok penting sebelum menyalahkan produk.

### Bias penyintas

Bertanya hanya kepada pengguna yang bertahan membuatmu mendengar orang yang sudah menyukai produk. Cari juga yang berhenti. Alasannya sering lebih berguna.

### Korelasi dan sebab

Pengguna yang memakai fitur ekspor mungkin bertahan lebih lama. Bisa jadi fitur ekspor membuat bertahan, bisa juga orang yang serius menemukan fitur itu. Jangan memaksa semua orang ke fitur tersebut tanpa uji.

### Musim

Pesanan lilin naik menjelang perayaan tertentu. Kenaikan pesanan tercatat di bulan itu tidak berarti fitur baru berhasil. Bandingkan dengan periode yang sama tahun sebelumnya bila ada, atau dengan kelompok yang tidak mendapat fitur.

### Definisi yang bergeser

Bila definisi "aktif" diubah di tengah tahun, grafik akan melompat. Catat tanggal perubahan dan hitung ulang data lama dengan definisi baru bila bisa.

## 8.13 Ritual Tinjauan Metrik

Angka yang tidak dibicarakan tidak mengubah apa pun. Untuk tim kecil, 30 menit seminggu cukup.

1. Lima menit: periksa apakah data masuk wajar (ada lonjakan aneh, pencatatan rusak?).
2. Sepuluh menit: north star, metrik masukan, pengaman, dibandingkan minggu lalu dan empat minggu lalu.
3. Sepuluh menit: satu pertanyaan mendalam, misalnya mengapa kohort terbaru aktivasinya turun.
4. Lima menit: keputusan, pemilik, tanggal.

Contoh lembar satu halaman:

| Ukuran | Minggu ini | Minggu lalu | Catatan |
| --- | --- | --- | --- |
| Usaha dengan 5+ pesanan terkirim | 44 | 40 | 8 masuk, 2 kembali, 6 keluar |
| Aktivasi 7 hari (kohort terakhir) | 14 dari 25 | 12 dari 24 | Sampel kecil |
| Retensi minggu ke-4 | 9 dari 20 | 8 dari 19 | Kohort berbeda |
| Galat simpan | 0,4% | 0,3% | Batas 1% |

Setiap bulan atau kuartal, tanyakan apakah metriknya masih mewakili nilai. Metrik bisa usang ketika strategi berubah. Setiap kali target diubah, pastikan ia tetap tidak berlawanan dengan pengaman, lalu catat tanggal serta alasan perubahannya.

### Kapan tidak perlu mengukur

Galat yang membuat pesanan hilang tidak butuh analisis, perbaiki. Permintaan hukum yang jelas tidak butuh uji A/B. Mengukur ada biayanya, dan sebagian keputusan jelas dari nilai dan akal sehat.

### Siapa melihat apa

Tidak semua orang butuh semua angka. Pemegang peran product manager melihat lembar mingguan penuh. Yang mengurus teknis perlu galat simpan, waktu muat, dan kegagalan pencatatan setiap hari, karena masalah semacam itu tidak boleh menunggu rapat. Yang mengurus desain dan dukungan perlu daftar langkah tempat pengguna berhenti serta pertanyaan yang berulang. Pemilik usaha yang membiayai cukup menerima ringkasan bulanan: nilai yang diterima pengguna, pendapatan, churn, dan satu keputusan yang butuh persetujuan.

Sediakan juga satu **peringatan otomatis** untuk hal yang berbahaya, misalnya galat simpan melewati batas pengaman atau tidak ada satu pun pesanan tercatat selama jam kerja. Tentukan siapa yang menerimanya dan apa tindakan pertamanya. Jangan memasang peringatan untuk setiap naik turun kecil, karena peringatan yang terlalu sering akan diabaikan, termasuk yang penting.

Saat membagikan lembar metrik, tampilkan angka gabungan saja. Daftar usaha mana yang pesanannya menurun adalah informasi sensitif tentang bisnis orang lain. Akses ke data per usaha dibatasi pada orang yang memang harus menolongnya, dan jangan pernah memakai data pesanan seorang pengguna untuk menawarkan sesuatu kepada pesaingnya.

## 8.14 Dari Catatan Mentah ke Angka

Kamu akan lebih percaya pada angka bila pernah menghitungnya dari data mentah. Ambil lima usaha yang mendaftar pada minggu yang sama. Minggu aktif dihitung sejak mendaftar.

| Usaha | Minggu 1 | Minggu 2 | Minggu 3 | Minggu 4 |
| --- | --- | --- | --- | --- |
| U1 | aktif | aktif | aktif | aktif |
| U2 | aktif | aktif | - | - |
| U3 | aktif | - | - | aktif |
| U4 | - | - | - | - |
| U5 | aktif | aktif | aktif | - |

Retensi pada minggu ke-N hanya menghitung tanda di kolom itu:

```
Minggu 1 = 4/5 = 80%
Minggu 2 = 3/5 = 60%
Minggu 3 = 2/5 = 40%
Minggu 4 = 2/5 = 40%
```

Retensi bertahan menghitung usaha yang aktif di minggu itu atau sesudahnya. Untuk minggu 2 hasilnya 4/5 (80%), dan untuk minggu 3 hasilnya 3/5 (60%), karena U3 kembali di minggu 4. Data sama, angka berbeda. Itulah sebabnya definisi harus ditulis.

### Kueri sederhana

Bila peristiwa disimpan dalam tabel, hitungan usaha aktif per minggu bisa ditulis seperti berikut. Nama tabel dan fungsi tanggal adalah contoh; sesuaikan dengan basis data yang kamu pakai.

```
SELECT minggu, COUNT(DISTINCT id_usaha) AS usaha_aktif
FROM peristiwa
WHERE nama IN ('pesanan_dibuat', 'status_diubah')
  AND akun_uji = 0
GROUP BY minggu
ORDER BY minggu;
```

Kata `DISTINCT` penting: tanpanya, satu usaha yang rajin terhitung berkali-kali. Cocokkan hasil kueri dengan hitungan tangan pada beberapa usaha sebelum mempercayainya.

## 8.15 Sinyal Kualitatif dan Referral

Angka perilaku memberi tahu apa yang terjadi, bukan apa yang dirasakan. Lengkapi dengan sumber berikut.

- **Alasan berhenti.** Tanyakan sekali, dengan pilihan singkat dan satu kolom bebas. Jangan menghalangi proses berhenti sampai dijawab.
- **Catatan dukungan.** Kelompokkan keluhan menurut jenis dan hitung per usaha aktif.
- **Pertanyaan kekecewaan.** Sean Ellis mempopulerkan pertanyaan seberapa kecewa pengguna bila tidak bisa lagi memakai produk. Dengan sedikit responden, baca alasannya, jangan hanya persentasenya. Patokan 40% yang sering dikutip adalah aturan praktis, bukan hukum.
- **Pengamatan.** Duduk di samping pengguna saat mereka memasukkan pesanan sering menunjukkan hambatan yang tidak tercatat di peristiwa mana pun.

Survei hanya didengar dari orang yang menjawab. Orang yang sangat puas dan sangat kesal cenderung lebih sering menjawab, sehingga sebutkan berapa orang ditanya dan berapa menjawab.

### Referral

Untuk mengukur ajakan, catat dari mana usaha baru datang. Misalkan dalam satu bulan ada 100 usaha aktif dan 9 usaha baru menyebut salah satu dari mereka sebagai sumber.

```
Usaha baru dari rekomendasi per usaha aktif = 9 / 100 = 0,09
```

Angka ini berguna untuk melihat arah. Imbalan ajakan bisa menaikkannya, tetapi syaratnya harus jelas dan pengguna tidak boleh didorong mengirim pesan ke kontak orang tanpa persetujuan.

## 8.16 Mendiagnosis Metrik yang Turun

Ketika north star turun dari 44 menjadi 37, jangan langsung menambah fitur. Periksa berurutan.

1. **Apakah datanya benar?** Cek perubahan pencatatan, galat pengiriman peristiwa, zona waktu, dan definisi.
2. **Apakah periodenya sebanding?** Libur, hari kerja lebih sedikit, atau musim sepi bisa menjelaskan.
3. **Bagian mana yang turun?** Pecah menjadi usaha baru, kembali, dan keluar.
4. **Kelompok mana?** Pecah menurut saluran, kohort, jenis usaha, atau jenis ponsel.
5. **Apa yang berubah?** Cocokkan tanggal turunnya dengan rilis, perubahan harga, atau gangguan.
6. **Apa kata pengguna?** Hubungi beberapa yang berhenti.

Misalkan pemecahan menunjukkan usaha baru tetap 8, usaha kembali 2, tetapi usaha keluar naik menjadi 17:

```
North star = 44 + 8 + 2 - 17 = 37
```

Masalahnya ada pada usaha yang keluar, bukan pada pendaftaran. Bila sebagian besar dari 17 usaha itu memakai ponsel tertentu dan keluar setelah rilis terakhir, dugaan pertama adalah galat. Bila tersebar merata dan bertepatan dengan akhir musim ramai, dugaan pertama adalah ritme pesanan. Tulis dugaan, bukti yang mendukung, dan bukti yang akan membantahnya. Cara ini mencegah tim berpegang pada penjelasan pertama yang terdengar masuk akal.

### Menyampaikan hasil

Laporkan dalam tiga kalimat: apa yang terjadi beserta jumlah mentahnya, seberapa yakin kamu akan sebabnya, dan apa yang akan dilakukan sampai kapan. Contoh: "Usaha aktif bermakna turun dari 44 ke 37, terutama karena 17 usaha berhenti. Penyebab belum pasti; sebagian menyebut pesanan sepi. Sinta menghubungi delapan di antaranya sampai Jumat." Kalimat "belum pasti" adalah bagian dari laporan yang baik.

## 8.17 Studi Kasus

### Kasus 1: Akun yang Banyak, Pemakai yang Sedikit

Setelah tiga bulan, Studio Kanvas melaporkan 310 akun terdaftar. Bayu merasa produk berhasil. Sinta memeriksa: hanya 34 usaha yang mencatat pesanan dalam tujuh hari terakhir, dan 120 akun tidak pernah membuat satu pesanan pun. Sebagian besar datang dari sebuah iklan hadiah yang meminta orang mendaftar.

Tim menghentikan iklan hadiah, mengganti laporan "total akun" dengan "usaha aktif mingguan" dan "aktivasi per saluran", dan menghubungi beberapa akun kosong untuk memahami alasannya. Sebagian ternyata tidak punya usaha.

Pelajaran: angka kumulatif menutupi masalah. Saluran yang membawa orang yang tidak punya masalah merusak data sekaligus membuang uang.

### Kasus 2: Aktivasi Naik, Kepercayaan Turun

Untuk menaikkan jumlah pesanan yang dicatat, seorang anggota tim menambah pengingat harian dan tampilan yang menyatakan "kamu tertinggal dari usaha lain". Aktivasi 7 hari naik dari 50% ke 58% pada satu kohort. Tetapi 9 dari 40 usaha mematikan notifikasi, dua pengguna mengeluh, dan kalimat perbandingan itu tidak didukung data apa pun.

Tim menghapus kalimat tersebut segera karena menyesatkan, mengganti pengingat harian dengan ringkasan mingguan yang bisa diatur, dan menuliskan batas pengaman: persen yang mematikan notifikasi tidak boleh lebih dari 10%. Kenaikan aktivasi satu kohort tidak cukup kuat untuk disimpulkan.

Pelajaran: metrik pengaman membuat kerugian terlihat. Angka yang naik lewat tekanan atau klaim palsu tidak layak dipertahankan.

### Kasus 3: Retensi Rendah yang Ternyata Musiman

Pelita Jaya memakai Kanvas Pesanan secara penuh selama dua bulan menjelang musim ramai, lalu hampir tidak memakainya pada bulan berikutnya. Dasbor menandainya sebagai berhenti. Dina menjelaskan bahwa pesanan sepi, hanya tiga pesanan dalam sebulan, dan ayahnya memilih mencatatnya di buku.

Tim tidak menambah notifikasi. Mereka menambahkan tampilan "tidak ada pesanan jatuh tempo" yang tetap berguna, memeriksa apakah mengisi tiga pesanan di aplikasi lebih repot daripada di buku, dan memisahkan kohort musiman saat membaca retensi. Mereka juga mencatat bahwa harga bulanan mungkin terasa tidak adil di bulan sepi, sehingga perlu diuji bentuk paket lain.

Pelajaran: sebelum memperbaiki angka, pahami ritme pekerjaan pengguna. Retensi mingguan bisa menyesatkan bila masalahnya datang musiman.

## 8.18 Kesalahan Umum

- **Membuat dasbor sebelum punya pertanyaan.** Banyak grafik, tidak ada keputusan.
- **Menghitung membuka aplikasi sebagai aktif.** Nilai belum tentu diterima.
- **Mencampur semua pengguna.** Kohort lama menutupi masalah kohort baru.
- **Mengisi sel kohort yang belum matang dengan nol.** Retensi terlihat jatuh padahal belum terjadi.
- **Melaporkan persen tanpa jumlah.** "50%" dari empat orang menipu pembaca.
- **Menyalin patokan industri lain.** Frekuensi masalahnya berbeda.
- **Mengejar satu angka tanpa pengaman.** Orang akan menemukan jalan pintas.
- **Menganggap korelasi sebagai sebab.** Lalu memaksa perilaku yang tidak membantu.
- **Mengumpulkan semua data "siapa tahu berguna".** Menambah risiko privasi.
- **Mengganti definisi diam-diam.** Perbandingan waktu menjadi tidak bermakna.

Satu catatan untuk ketiga kasus: tidak ada yang diselesaikan hanya dengan menatap dasbor. Setiap kali, angka menunjukkan tempat yang perlu diperiksa, lalu seseorang berbicara dengan pengguna atau membaca catatan mentahnya sebelum memutuskan. Biasakan urutan itu sejak produkmu masih kecil, ketika menghubungi pengguna satu per satu masih mudah dilakukan.

## Rangkuman

Metrik yang baik berawal dari keputusan. Definisikan pengguna aktif sebagai orang atau usaha yang menerima nilai, bukan sekadar hadir. Aktivasi menandai manfaat pertama; ukur tingkatnya pada kohort dengan jendela waktu sama, bersama waktu menuju nilai. Retensi menunjukkan apakah nilai itu bertahan; baca kohort ke kanan dan ke bawah, serta pahami frekuensi alami masalah.

North star menyelaraskan tim pada nilai bagi pengguna, dipecah menjadi metrik masukan yang bisa dikerjakan, dan dijaga metrik pengaman. Catat peristiwa seperlunya dengan menghormati privasi. Data kecil harus dibaca dengan rendah hati: sebut jumlah mentah, waspadai campuran saluran, musim, dan bias penyintas, dan lengkapi angka dengan percakapan. Akhiri setiap tinjauan dengan keputusan.

## Glosarium

- **Aktivasi**: saat pengguna baru pertama kali merasakan nilai utama produk.
- **ARPU**: pendapatan rata-rata per pelanggan.
- **Churn**: bagian pengguna atau pelanggan yang berhenti dalam suatu periode.
- **DAU, WAU, MAU**: pengguna aktif harian, mingguan, dan bulanan.
- **Frekuensi alami**: seberapa sering masalah yang diselesaikan produk benar-benar muncul.
- **Instrumentasi**: pemasangan pencatatan peristiwa di dalam produk.
- **Kohort**: kelompok pengguna yang mulai pada periode yang sama.
- **Median**: nilai tengah setelah data diurutkan.
- **Metrik masukan**: ukuran yang bisa digerakkan tim dan memengaruhi north star.
- **Metrik pengaman**: ukuran yang tidak boleh memburuk saat mengejar target.
- **MRR**: pendapatan berulang bulanan.
- **North star**: ukuran utama nilai yang diterima pengguna.
- **Paradoks Simpson**: arah perubahan per kelompok berlawanan dengan total karena komposisi berubah.
- **Retensi**: bagian pengguna yang tetap memakai setelah jangka tertentu.
- **Uji A/B**: perbandingan dua versi dengan pembagian acak.
- **Vanity metric**: angka yang terlihat baik tetapi tidak membantu memutuskan.

## Soal Latihan

### A. Konsep

1. Mengapa jumlah total akun terdaftar termasuk metrik yang lemah? Sebutkan pengganti yang lebih baik.
2. Jelaskan perbedaan aktivasi dan retensi, lalu mengapa keduanya lebih penting daripada akuisisi pada masa awal.
3. Apa gunanya metrik masukan dan metrik pengaman di samping north star?
4. Mengapa tabel kohort lebih informatif daripada satu angka retensi rata-rata?
5. Mengapa retensi harian bisa menjadi ukuran yang salah untuk aplikasi pencatatan pesanan? Apa yang lebih tepat?

### B. Hitungan dan Penerapan

6. Dari 60 pendaftar kohort, 36 memenuhi definisi aktivasi dalam 7 hari. Waktu aktivasi tujuh di antaranya (hari): 1, 1, 2, 2, 3, 4, 6. Hitung tingkat aktivasi, median, dan rata-rata waktu tujuh usaha itu. Apa keterbatasan median tersebut?
7. Kohort 40 pendaftar: aktif minggu 1 sebanyak 30, minggu 2 sebanyak 22, minggu 4 sebanyak 18. Hitung retensi masing-masing. Bila 32 orang teraktivasi dan semua 18 pengguna minggu 4 berasal dari mereka, hitung retensi minggu 4 dari yang teraktivasi.
8. DAU rata-rata 18, WAU 42, MAU 60. Hitung DAU/MAU dan WAU/MAU. Untuk usaha yang pesanannya datang dua sampai tiga kali seminggu, mana yang kamu pakai dan mengapa?
9. North star minggu lalu 52 usaha. Minggu ini 10 usaha baru masuk, 3 kembali, 9 keluar. Hitung north star minggu ini dan rasio masuk terhadap keluar. Apa yang perlu diperiksa?
10. Saluran P: bulan 1 sebanyak 40 aktif dari 80 pendaftar, bulan 2 sebanyak 22 dari 40. Saluran Q: bulan 1 sebanyak 4 dari 20, bulan 2 sebanyak 20 dari 80. Hitung tingkat aktivasi per saluran dan total untuk kedua bulan. Jelaskan hasilnya.

### C. Kasus

11. Seorang pemilik usaha ingin target tim tahun depan adalah "1.000 akun terdaftar". Susun usulan pengganti berisi north star, tiga metrik masukan, dua pengaman, dan cara menyampaikannya.
12. Untuk menaikkan pengguna aktif harian, rekanmu mengusulkan notifikasi tiga kali sehari dan menyembunyikan tombol berhenti berlangganan. Tanggapi usulan itu dan ajukan alternatif.

## Tugas Lapangan: Lembar Metrik Satu Halaman

Gunakan produk atau layanan nyata dari salah satu usahamu. Bila belum ada data digital, catatan pesanan di buku sudah cukup.

1. Tulis satu keputusan yang sedang menunggu.
2. Definisikan pengguna aktif dan aktivasi dalam format kamus metrik.
3. Pilih satu north star, tiga metrik masukan, dan dua pengaman beserta batasnya.
4. Susun rencana pencatatan maksimal lima peristiwa, tanpa data pribadi pelanggan.
5. Buat tabel kohort untuk data yang ada, biarkan kosong sel yang belum matang.
6. Jalankan satu tinjauan 30 menit dengan satu orang lain dan catat keputusan, pemilik, serta tanggal.

Setelah dua minggu, tinjau apakah metrik pilihanmu pernah mengubah sebuah keputusan. Bila tidak, ganti atau hapus.

## Bacaan Lanjutan

- Alistair Croll dan Benjamin Yoskovitz, *Lean Analytics*. Memilih metrik sesuai tahap usaha.
- Ron Kohavi, Diane Tang, dan Ya Xu, *Trustworthy Online Controlled Experiments*. Uji A/B dan metrik pengaman secara mendalam.
- John Doerr, *Measure What Matters*. Tentang menetapkan tujuan dan hasil kunci.
- Teresa Torres, *Continuous Discovery Habits*. Menghubungkan hasil yang diukur dengan discovery.
- Melissa Perri, *Escaping the Build Trap*. Beralih dari menghitung keluaran ke menilai hasil.
