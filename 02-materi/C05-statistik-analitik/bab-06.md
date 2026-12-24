# Bab 6. A/B Testing dan Eksperimen

> C05 Statistik & Analitik Bisnis. Bab 5 memberimu alat untuk membandingkan. Bab ini tentang merancang perbandingan yang layak dipercaya: untuk produk, konten, harga, dan proses di lantai produksi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan mengapa pengacakan memungkinkan kesimpulan sebab-akibat.
2. Menyusun rencana eksperimen: hipotesis, unit, varian, metrik, ukuran sampel, dan aturan berhenti.
3. Memilih metrik utama dan metrik pengaman.
4. Menghitung kebutuhan sampel dan lama eksperimen.
5. Mengenali kerusakan eksperimen: sample ratio mismatch, mengintip hasil, efek kebaruan, dan kontaminasi antar kelompok.
6. Merancang eksperimen konten, produk, harga, dan proses produksi, termasuk batas etikanya.
7. Menentukan pendekatan lain saat A/B test tidak mungkin.
8. Mengubah hasil menjadi keputusan yang tercatat.

## Cara Belajar Bab Ini

Sediakan sekitar dua minggu. Bagian 6.1 sampai 6.5 adalah kerangka yang berlaku untuk semua eksperimen. Bagian 6.6 dan 6.7 adalah tempat eksperimen paling sering rusak. Bagian 6.8 sampai 6.11 adalah penerapan, dan kamu boleh mendahulukan yang paling dekat dengan proyekmu. Proyek mata kuliah ini menawarkan jalur analisis funnel dan A/B test produk media atau AI, jadi catat ide sejak sekarang.

## 6.1 Mengapa Eksperimen

Studio Kanvas (usaha fiktif) melihat bahwa pengguna yang memakai fitur template lebih sering berlangganan. Seorang anggota tim menyimpulkan: "Dorong semua orang memakai template, pendapatan naik."

Mungkin. Tetapi bisa juga orang yang sejak awal serius lebih rajin mencoba fitur *dan* lebih mungkin membayar. Keseriusan itu menyebabkan keduanya. Faktor tersembunyi yang memengaruhi "sebab" dan "akibat" sekaligus disebut **confounder** (pengacau). Memaksa orang yang tidak serius memakai template tidak akan mengubah keseriusan mereka. Pembahasan korelasi dan kausalitas yang lebih luas ada di bab 10.

**Eksperimen** memotong masalah ini. Kamu yang menentukan siapa mendapat perlakuan, dan penentuannya lewat undian. Karena undian tidak tahu siapa yang serius, orang serius dan tidak serius tersebar kira-kira seimbang di kedua kelompok. Begitu juga faktor yang tidak terpikirkan olehmu. Kalau kemudian hasil kedua kelompok berbeda melebihi ayunan kebetulan, perlakuan adalah penjelasan yang paling masuk akal.

**A/B test** adalah eksperimen acak dengan dua varian: A (biasanya yang sekarang, disebut **control**) dan B (yang baru, disebut **treatment** atau variant). Nama teknisnya **randomized controlled experiment**.

| Cara membandingkan | Contoh | Kelemahan |
|---|---|---|
| Sebelum dan sesudah | Konversi minggu lalu lawan minggu ini | Musim, promosi, dan hal lain ikut berubah |
| Kelompok yang memilih sendiri | Pemakai fitur lawan bukan pemakai | Kedua kelompok sudah berbeda sejak awal |
| Antar tempat tanpa undian | Toko kota lawan toko desa | Tempatnya memang berbeda |
| Acak berdampingan | Undian per pengguna, waktu yang sama | Butuh lalu lintas dan disiplin |

Perusahaan internet besar menjalankan eksperimen semacam ini dalam jumlah sangat banyak. Ron Kohavi dan Stefan Thomke, dalam artikel Harvard Business Review tahun 2017, menceritakan sebuah perubahan kecil pada cara Bing menampilkan judul iklan yang lama dianggap tidak mendesak. Ketika akhirnya diuji, pendapatan naik sekitar 12%. Pelajarannya bukan bahwa setiap perubahan kecil bernilai besar. Sebagian besar ide tidak menghasilkan apa-apa, dan intuisi orang berpengalaman pun sering salah menebak mana yang berhasil.

## 6.2 Anatomi Eksperimen

### Hipotesis yang punya alasan

Hipotesis eksperimen yang baik menyebut perubahan, kelompok, akibat yang diharapkan, dan alasannya:

> Kalau halaman pendaftaran hanya meminta email (bukan lima isian) untuk pengunjung baru, proporsi yang menyelesaikan pendaftaran naik, karena hambatan mengisinya berkurang.

Alasan itu penting. Kalau hasilnya negatif, kamu belajar bahwa asumsi tentang hambatan mungkin salah. Tanpa alasan, kamu hanya belajar bahwa versi B kalah.

### Unit pengacakan

**Unit pengacakan** (randomization unit) adalah apa yang diundi: pengguna, pelanggan, toko, hari, batch, atau cetakan. Pilih unit yang membuat satu orang mengalami satu versi secara konsisten. Kalau diundi per kunjungan, orang yang sama bisa melihat harga A pagi ini dan harga B sore nanti. Untuk produk yang dipakai satu tim, unitnya sebaiknya tim atau akun, bukan orang.

Unit analisis harus sejalan dengan unit pengacakan. Kalau yang diundi pengguna tetapi yang dihitung tiap klik, klik dari satu pengguna yang rajin tidak independen (bab 5), dan p-value akan tampak terlalu kecil. Cara aman: ringkas dulu menjadi satu angka per pengguna.

### Perlakuan dan kontrol

Kedua kelompok harus berjalan **bersamaan** dan hanya berbeda pada hal yang diuji. Kalau versi B sekaligus punya judul baru, harga baru, dan gambar baru, kamu bisa tahu paketnya menang, tetapi tidak tahu unsur mana. Menguji paket tidak salah kalau keputusanmu memang "ganti paket atau tidak".

## 6.3 Memilih Metrik

### Satu metrik utama

Tetapkan **satu metrik utama** (primary metric, sering disebut overall evaluation criterion) sebelum mulai. Dengan lima metrik utama, peluang menemukan satu yang "membaik" karena kebetulan jadi besar.

Metrik yang baik dekat dengan nilai yang benar-benar kamu cari, cukup cepat terukur, dan sulit dimanipulasi. Ada tarik-menarik di sini: pendapatan per pengunjung sangat bermakna tetapi berayun besar dan butuh banyak data. Klik cepat terkumpul tetapi belum tentu berarti uang.

| Tujuan | Metrik yang menggoda | Metrik yang lebih jujur |
|---|---|---|
| Judul artikel | Rasio klik | Proporsi yang membaca sampai habis atau kembali |
| Onboarding aplikasi | Menyelesaikan tur | Membuat proyek pertama dalam 7 hari |
| Penawaran diskon | Jumlah pesanan | Laba kontribusi per pelanggan |
| Email | Dibuka | Membalas atau membeli |

Angka "email dibuka" sendiri makin tidak andal karena sebagian aplikasi email memuat gambar pelacak secara otomatis. Cek yang terbaru pada alat yang kamu pakai.

### Metrik pengaman

**Guardrail metrics** (metrik pengaman) adalah hal yang tidak boleh memburuk: tingkat keluhan, pembatalan langganan, waktu muat halaman, pengembalian barang, cacat produk. Versi yang menaikkan pendaftaran dengan menyembunyikan syarat langganan bisa menang di metrik utama dan kalah di pembatalan sebulan kemudian.

Tentukan juga batasnya di awal, misalnya "tidak diluncurkan kalau pembatalan naik lebih dari 1 poin persentase".

### Funnel

**Funnel** (corong) adalah urutan langkah menuju tujuan. Hitung proporsi yang lolos tiap langkah (angka ilustrasi terpisah).

| Langkah | Jumlah | Lolos dari langkah sebelumnya |
|---|---|---|
| Mengunjungi halaman | 10.000 | - |
| Mendaftar | 400 | 4,0% |
| Membuat proyek pertama | 180 | 45% |
| Berlangganan | 27 | 15% |

Funnel membantu memilih *di mana* bereksperimen. Perbaikan relatif yang sama di langkah mana pun menaikkan hasil akhir dengan persentase sama, kalau langkah lain tidak terpengaruh. Jadi pilih langkah yang punya ruang perbaikan paling realistis dan datanya cukup banyak. Hati-hati dengan anggapan "tidak terpengaruh": pendaftar tambahan yang datang karena formulir dipermudah bisa lebih jarang membayar. Karena itu ukur sampai ujung funnel.

## 6.4 Ukuran Sampel dan Lama Eksperimen

### Minimum detectable effect

**Minimum detectable effect** (MDE) adalah efek terkecil yang ingin kamu tangkap dengan power yang direncanakan. MDE bukan ramalan seberapa besar efeknya. Ia keputusan bisnis: di bawah angka ini, perubahan tidak sepadan.

Perhatikan beda **relatif** dan **absolut**. Konversi 4% yang naik menjadi 4,8% berarti naik 0,8 poin persentase (absolut) atau 20% (relatif). Tulis keduanya supaya tidak ada salah paham.

### Menghitung n

Pakai rumus dua proporsi dari bab 5. Untuk α 5% dua arah dan power 80%, ada pendekatan cepat:

```
n per varian ≈ 16 x p x (1 - p) / δ^2

p = tingkat dasar, δ = selisih absolut yang ingin dideteksi
```

Contoh: p = 4%, ingin mendeteksi kenaikan ke 4,8% (δ = 0,008).

```
pendekatan cepat: 16 x 0,04 x 0,96 / 0,008^2 = 9.600
rumus lengkap bab 5:                        ≈ 10.316 per varian
```

Pendekatan cepat sedikit lebih kecil karena memakai variasi pada tingkat dasar saja. Untuk perencanaan, pakai rumus lengkap. Tabel berikut memperlihatkan betapa mahalnya efek kecil.

| Tingkat dasar | Target | Kenaikan relatif | n per varian (sekitar) |
|---|---|---|---|
| 30% | 36% | 20% | 963 |
| 20% | 25% | 25% | 1.094 |
| 4% | 5% | 25% | 6.745 |
| 3,2% | 4,0% | 25% | 8.511 |
| 4% | 4,8% | 20% | 10.316 |

Dua hal terlihat. Metrik dengan tingkat dasar rendah butuh jauh lebih banyak orang untuk kenaikan relatif yang serupa. Dan efek yang lebih kecil melambungkan kebutuhan.

### Dari n ke lama

```
lama (hari) = n per varian x jumlah varian / peserta layak per hari
```

Kalau butuh 10.316 per varian, ada dua varian, dan halaman dikunjungi 500 orang baru per hari: sekitar 41 hari. Bulatkan ke kelipatan minggu penuh, di sini 6 minggu atau 42 hari, karena perilaku hari kerja dan akhir pekan berbeda.

Kalau pengunjungnya hanya 30 per hari, butuh hampir dua tahun. Itu bukan eksperimen yang realistis. Pilihanmu:

- Uji perubahan yang lebih berani, sehingga MDE boleh lebih besar.
- Pindah ke metrik yang lebih sering terjadi, dengan sadar bahwa itu proksi.
- Kurangi jumlah varian menjadi dua.
- Kenai hanya orang yang benar-benar melihat perubahan. Kalau perubahan ada di halaman bayar, jangan hitung semua pengunjung beranda, karena mereka hanya mengencerkan efek.
- Tidak bereksperimen, dan memakai wawancara atau uji kegunaan (usability test) dengan beberapa orang.

Pilihan terakhir sering paling tepat untuk usaha kecil. Lima orang yang kamu tonton kebingungan di formulir bisa mengajarkan lebih banyak daripada A/B test berpeserta 200.

### Alokasi 50 banding 50

Untuk jumlah peserta tertentu, pembagian sama rata memberi power tertinggi. Pembagian 90/10 dipakai untuk membatasi risiko saat rilis bertahap, tetapi butuh waktu lebih lama untuk ketelitian yang sama.

## 6.5 Menjalankan Pengacakan

### Di produk digital

Cara lazim: gabungkan ID pengguna dengan nama eksperimen, hitung nilai hash, lalu tentukan varian dari hasilnya.

```
ember   = hash(id_pengguna + nama_eksperimen) mod 100
varian  = A bila ember < 50, selain itu B
```

Pengguna yang sama selalu mendapat varian yang sama tanpa perlu menyimpan undiannya, dan nama eksperimen yang berbeda menghasilkan pembagian yang berbeda. Catat **exposure** (kejadian seseorang benar-benar terpapar varian), bukan hanya penugasan.

### Di toko atau pabrik

Gunakan =RAND() di spreadsheet. Buat daftar unit (pesanan, hari, cetakan), beri angka acak, salin sebagai nilai, urutkan, separuh teratas mendapat B. Undi **sebelum** pekerjaan dimulai, dan jangan biarkan pelaksana menukar karena "yang ini lebih cocok pakai cara lama".

Kalau unitnya sedikit, pakai **blocking**: kelompokkan unit yang mirip (hari yang sama, cetakan yang sama), lalu undi di dalam tiap kelompok. Ini saudara rancangan berpasangan di bab 5. Semboyannya: kelompokkan yang bisa kamu kendalikan, acak sisanya.

### A/A test

**A/A test** memberi kedua kelompok versi yang sama. Hasilnya seharusnya tidak berbeda, kecuali sesekali karena kebetulan (sekitar 5 dari 100 kali pada α 5%). Kalau sering "signifikan", ada yang rusak: pengacakan, pencatatan, atau cara menghitung. Lakukan sekali saat pertama memasang alat eksperimen.

### Sample ratio mismatch

**Sample ratio mismatch** (SRM) adalah keadaan ketika jumlah peserta tiap kelompok menyimpang dari pembagian yang direncanakan melebihi kewajaran. Ini alarm paling murah dan paling berguna.

Periksa dengan chi-square terhadap pembagian yang diharapkan:

| Jumlah A / B (rencana 50/50) | chi-square | p | Kesimpulan |
|---|---|---|---|
| 5.060 / 4.940 | 1,44 | sekitar 0,23 | Wajar |
| 5.210 / 4.790 | 17,64 | sekitar 0,00003 | Ada yang rusak |

```
chi-square = (5.210 - 5.000)^2 / 5.000 + (4.790 - 5.000)^2 / 5.000 = 17,64
=CHISQ.TEST(amatan; harapan)
```

52% lawan 48% tampak sepele, tetapi pada 10.000 peserta hampir mustahil terjadi karena undian. Penyebab yang umum: versi B lebih lambat sehingga sebagian orang pergi sebelum tercatat, robot yang hanya masuk ke satu versi, atau kesalahan pengalihan halaman. Orang yang hilang biasanya tidak acak, jadi **jangan analisis hasilnya** sebelum penyebabnya ditemukan. Karena SRM diperiksa di setiap eksperimen, banyak tim memakai ambang ketat, misalnya p di bawah 0,001.

## 6.6 Saat Eksperimen Berjalan

### Mengintip dan berhenti terlalu cepat

Godaan terbesar: membuka dasbor tiap pagi, lalu menghentikan eksperimen begitu p turun di bawah 0,05.

Masalahnya, p-value berayun selama data masuk. Setiap kali melihat dengan niat berhenti, kamu memberi kebetulan satu kesempatan lagi untuk lolos. Dengan banyak intipan, peluang alarm palsu bisa jauh di atas 5%, padahal tiap angka yang kamu lihat tertulis "p < 0,05". Kamu bisa membuktikannya sendiri dengan simulasi A/A: bangkitkan dua kelompok dengan tingkat yang sama, hitung p tiap tambahan 200 peserta sampai 10.000, ulangi 1.000 kali, lalu hitung berapa kali p *pernah* di bawah 0,05.

Aturan praktisnya:

- Tentukan n dan tanggal selesai di awal, dan baca hasil utama hanya sekali di akhir.
- Boleh memantau kesehatan eksperimen (SRM, error, metrik pengaman) kapan saja.
- Boleh menghentikan darurat bila ada kerusakan nyata, misalnya pembayaran gagal.
- Kalau memang ingin boleh berhenti lebih awal, pakai metode yang dirancang untuk itu, misalnya **sequential testing**, yang ambangnya disesuaikan untuk banyak intipan.

### Efek kebaruan dan efek pertama

**Novelty effect** (efek kebaruan): pengguna lama mengklik sesuatu karena baru, lalu kembali ke kebiasaan. **Primacy effect**: kebalikannya, pengguna lama terganggu oleh perubahan dan butuh waktu menyesuaikan diri. Periksa dengan melihat selisih per minggu, dan bandingkan pengguna baru dengan pengguna lama, sebagai bagian rencana.

### Kontaminasi antar kelompok

A/B test mengandaikan perlakuan pada satu unit tidak mengubah hasil unit lain. Anggapan ini gagal bila:

- Pengguna saling berbagi layar atau bercerita tentang harga.
- Dua varian berebut sumber daya yang sama, misalnya stok, kapasitas produksi, atau antrean dukungan.
- Anggaran iklan bersama dialihkan sistem ke varian yang lebih laku.
- Orang yang sama memakai dua perangkat dan masuk ke dua kelompok.

Gejala ini disebut **interference** atau spillover. Penangkalnya: acak pada unit yang lebih besar (tim, toko, wilayah, hari).

### Jangan mengubah di tengah jalan

Mengubah desain varian, pembagian lalu lintas, atau definisi metrik di tengah eksperimen berarti memulai eksperimen baru. Catat tanggalnya dan mulai hitung dari nol.

## 6.7 Menganalisis dan Memutuskan

### Urutan analisis

1. Periksa SRM dan kelengkapan data.
2. Hitung metrik utama, selisih, dan confidence interval.
3. Periksa metrik pengaman.
4. Baru lihat segmen yang sudah direncanakan.
5. Temuan lain diberi label "eksplorasi".

### Contoh lengkap

Studio Kanvas menguji halaman pendaftaran baru (angka ilustrasi terpisah). Tiap varian mendapat 4.000 pengunjung.

| Varian | Pengunjung | Mendaftar | Konversi |
|---|---|---|---|
| A (lima isian) | 4.000 | 160 | 4,0% |
| B (email saja) | 4.000 | 200 | 5,0% |

```
gabungan = 360 / 8.000 = 4,5%
z ≈ 2,16       p ≈ 0,031
selisih = +1,0 poin, interval 95% sekitar +0,1 sampai +1,9 poin
kenaikan relatif = 25%
```

Metrik utamanya naik. Sekarang langkah berikutnya, yaitu pendaftar yang membuat proyek pertama:

| Varian | Mendaftar | Membuat proyek | Per pendaftar | Per pengunjung |
|---|---|---|---|---|
| A | 160 | 88 | 55% | 2,2% |
| B | 200 | 92 | 46% | 2,3% |

Pendaftar B lebih banyak, tetapi yang benar-benar mulai hampir sama. Tambahan pendaftar mungkin sebagian besar orang yang sekadar melihat-lihat. Kalau yang kamu cari pengguna aktif, B belum terbukti lebih baik. Inilah guna melihat ujung funnel. Keputusan yang masuk akal: pakai B kalau tidak ada biaya tambahan per pendaftar, lalu buat eksperimen berikutnya untuk membantu pendaftar baru membuat proyek pertama.

Catatan: "55% lawan 46% per pendaftar" jangan diuji seolah eksperimen biasa. Kelompok "pendaftar" terbentuk *setelah* perlakuan, sehingga komposisinya sudah berbeda. Perbandingan yang sah adalah per pengunjung, yaitu unit yang diundi.

### Kalau metriknya rupiah

Belanja per pengunjung biasanya berbentuk aneh: sebagian besar nol, sebagian kecil membeli, dan segelintir membeli sangat banyak. Satu pesanan grosir yang kebetulan jatuh di B bisa membuat B "menang".

Beberapa cara menjaganya:

- Tampilkan dua komponennya terpisah: proporsi yang membeli dan nilai rata-rata per pembeli. Ingat bahwa nilai per pembeli dihitung pada kelompok yang terbentuk setelah perlakuan, jadi pakai untuk memahami, bukan memutuskan.
- Lihat sebaran dan pesanan terbesar di tiap kelompok. Kalau hasil berbalik saat satu pesanan dikeluarkan, buktinya rapuh. Laporkan keduanya.
- Tetapkan sebelum mulai bagaimana pesanan ekstrem diperlakukan, misalnya dibatasi pada nilai tertentu (**capping** atau winsorization). Menentukannya setelah melihat hasil adalah p-hacking.
- Pisahkan pelanggan grosir dari eceran sejak rancangan, karena perilaku dan jumlahnya berbeda jauh.
- Siapkan sampel jauh lebih besar daripada untuk metrik ya/tidak, karena SD belanja sering beberapa kali lipat rata-ratanya.

Contoh (angka ilustrasi terpisah): B menghasilkan Rp 9.400 per pengunjung lawan Rp 8.000 pada A, dari 1.000 pengunjung masing-masing. Total selisihnya Rp 1.400.000. Ternyata satu pesanan di B bernilai Rp 1.500.000. Tanpa pesanan itu, B praktis sama dengan A. Sebelum merayakan kenaikan 17,5%, kamu sebaiknya melihat daftar pesanannya.

### Lebih dari dua varian

A/B/n test menguji beberapa varian sekaligus. Tiap varian tambahan memakan lalu lintas dan menambah perbandingan, jadi gunakan koreksi seperti Bonferroni (bab 5). Untuk lalu lintas kecil, dua varian hampir selalu pilihan terbaik.

Ada juga **multi-armed bandit**, algoritma yang pelan-pelan mengalirkan lebih banyak peserta ke varian yang sedang unggul. Ia berguna bila tujuanmu memaksimalkan hasil selama periode pendek, misalnya judul untuk promosi tiga hari. Ia kurang cocok bila tujuanmu mengukur besar efek dengan teliti.

### Aturan keputusan sebelum hasil

| Hasil | Keputusan yang disepakati di awal (contoh) |
|---|---|
| Metrik utama naik, pengaman aman, besar efek sepadan | Luncurkan |
| Naik tetapi pengaman memburuk melewati batas | Jangan luncurkan, perbaiki |
| Interval sempit di sekitar nol | Pilih yang lebih murah dipelihara |
| Interval lebar | Belum tahu; perpanjang hanya bila rencana mengizinkan, atau rancang ulang |
| Metrik utama turun | Kembali ke A, catat pelajaran |

### Ramalan setelah peluncuran

Jangan memasukkan angka eksperimen mentah-mentah ke proyeksi setahun. Pertama, hasil yang lolos ambang cenderung melebih-lebihkan efek, terutama bila sampelnya kecil (disebut **winner's curse**). Kedua, efek kebaruan bisa memudar. Ketiga, sepuluh eksperimen "menang 5%" jarang menjumlah menjadi naik 50%. Untuk perubahan besar, sebagian tim menyisakan kelompok kecil yang tetap memakai versi lama beberapa minggu (**holdback**) untuk memeriksa apakah efeknya bertahan.

## 6.8 Eksperimen Produk

Produk digital adalah tempat A/B test paling mudah, karena pengacakan dan pencatatan bisa otomatis. Beberapa praktik yang menghemat masalah:

- **Feature flag**: saklar di kode yang menyalakan fitur untuk sebagian pengguna, sehingga bisa dimatikan tanpa rilis ulang.
- **Rilis bertahap**: 1%, lalu 10%, lalu 50%. Tahap awal untuk mencari kerusakan, bukan mengukur efek.
- **Catat kejadian dengan definisi tertulis**: nama event, kapan dipicu, properti apa. Metrik yang definisinya berubah diam-diam merusak perbandingan.

### Contoh rencana eksperimen

| Butir | Isi (Studio Kanvas, fiktif) |
|---|---|
| Hipotesis | Contoh proyek siap pakai membuat pengguna baru lebih cepat melihat manfaat |
| Unit | Akun baru |
| Varian | A: halaman kosong. B: satu contoh proyek terisi |
| Metrik utama | Akun yang menyimpan proyek buatan sendiri dalam 7 hari |
| Pengaman | Tiket bantuan per akun, waktu muat |
| Tingkat dasar, MDE | 30%, naik ke 36% |
| n dan lama | sekitar 963 per varian; lamanya dari jumlah akun baru per hari, plus 7 hari menunggu akun terakhir |
| Keputusan | Luncurkan bila naik dan pengaman aman |

Perhatikan tambahan 7 hari itu. Kalau metriknya "dalam 7 hari", peserta yang masuk kemarin belum punya kesempatan penuh. Menghitung mereka menurunkan angka secara semu.

### Menguji fitur AI

Fitur berbasis model AI punya ciri tambahan. Keluarannya bervariasi untuk masukan yang sama, penyedia model bisa memperbarui model di tengah eksperimen, dan ada biaya per pemakaian. Catat versi model yang dipakai, masukkan biaya per pengguna dan waktu respons sebagai metrik pengaman, dan pisahkan evaluasi mutu keluaran (diperiksa manusia dengan rubrik) dari uji perilaku pengguna. Model, harga, dan syarat layanan berubah cepat, jadi cek yang terbaru.

## 6.9 Eksperimen Konten

Media hidup dari judul, gambar sampul (thumbnail), format, dan waktu tayang. Semuanya menggoda untuk diuji.

### Hal yang membuat konten sulit

- **Sebaran hasilnya sangat miring.** Satu artikel viral bisa menyamai puluhan lainnya (bab 1). Membandingkan rata-rata dua format dari beberapa unggahan hampir tidak berarti.
- **Kamu sering tidak mengendalikan pengacakan.** Algoritma platform menentukan siapa melihat apa. Mengunggah dua video berbeda pada dua hari bukan A/B test.
- **Unitnya sedikit.** Sepuluh video format A lawan sepuluh format B adalah 10 lawan 10, walau masing-masing ditonton ribuan orang, kalau yang kamu uji adalah formatnya.

### Cara yang lebih sehat

1. Untuk judul dan sampul di situs sendiri atau buletin, acak per pembaca. Ini A/B test sungguhan.
2. Untuk platform pihak ketiga, pakai alat uji bawaannya kalau ada. Fitur, cara pembagian, dan aturan pemenangnya berbeda-beda dan berubah, jadi cek yang terbaru.
3. Untuk membandingkan format, rencanakan selang-seling acak: tentukan lewat undian format mana tayang di tiap jadwal selama beberapa minggu, lalu bandingkan median, bukan hanya rata-rata.

### Contoh: judul buletin

Dua judul dikirim acak, masing-masing ke 12.000 pembaca (angka ilustrasi terpisah). Klik ke artikel: 540 (4,5%) lawan 636 (5,3%).

```
z ≈ 2,87     p ≈ 0,004
selisih = 0,8 poin, interval 95% sekitar 0,25 sampai 1,35 poin
```

Judul kedua menang untuk klik. Sebelum menjadikannya gaya rumah, periksa proporsi yang membaca sampai habis dan yang berhenti berlangganan. Judul yang menjanjikan lebih dari isinya bisa menang hari ini dan mengikis kepercayaan selama setahun. Satu eksperimen pada satu artikel juga hanya bicara tentang dua judul itu. Untuk menyimpulkan "judul bertanya lebih baik", kamu butuh pola yang berulang di banyak artikel.

## 6.10 Eksperimen Harga

Harga punya pengaruh langsung pada laba, sehingga sangat layak diuji. Ia juga paling mudah menimbulkan rasa tidak adil.

### Ukur laba, bukan konversi

Harga lebih rendah hampir selalu menaikkan jumlah pembeli. Pertanyaannya apakah laba naik. Contoh (angka ilustrasi terpisah): biaya variabel Rp 25.000 per set lilin hias, dua harga ditawarkan acak kepada 2.000 calon pembeli masing-masing.

| Harga | Pembeli | Konversi | Kontribusi per unit | Total kontribusi |
|---|---|---|---|---|
| Rp 45.000 | 120 | 6,0% | Rp 20.000 | Rp 2.400.000 |
| Rp 55.000 | 90 | 4,5% | Rp 30.000 | Rp 2.700.000 |

Harga rendah menang telak di konversi (p sekitar 0,03), tetapi harga tinggi menghasilkan kontribusi lebih besar. Konsep kontribusi per unit dibahas di C02, dan elastisitas harga di C04.

Hati-hati: beda kontribusi Rp 300.000 itu jauh kurang pasti daripada beda konversinya. Seandainya harga Rp 45.000 mendapat 160 pembeli, bukan 120, kontribusinya Rp 3.200.000 dan urutannya terbalik. Uji juga dampak jangka panjang: pembelian ulang, ulasan, dan reaksi toko langganan.

### Etika dan aturan

- Menampilkan harga berbeda untuk barang identik kepada orang berbeda pada saat yang sama bisa dirasa curang kalau ketahuan. Pernah ada kasus Amazon pada tahun 2000: pelanggan menyadari harga DVD berbeda-beda, perusahaan menjelaskan bahwa itu uji harga acak, meminta maaf, dan mengembalikan selisihnya.
- Jangan pernah membedakan harga berdasarkan ciri pribadi yang sensitif.
- Aturan tentang perlindungan konsumen, pencantuman harga, promosi, dan penggunaan data pribadi bisa berlaku. Cek aturan terbaru dan tanyakan kepada yang paham sebelum menjalankan.

Alternatif yang biasanya lebih aman:

- Uji **penawaran**, misalnya paket, bonus, atau ongkos kirim, dengan syarat yang terbuka.
- Uji harga pada produk atau varian **baru** yang belum punya harga acuan.
- Uji antar periode yang diundi per minggu, atau antar wilayah atau toko yang dipasangkan menurut kemiripannya. Unitnya sedikit, jadi buktinya lebih lemah.
- Uji voucher dengan kode berbeda ke daftar yang diacak.
- Pre-order pada harga sungguhan untuk melihat minat sebelum produksi. Janji kepada pemesan harus ditepati atau uangnya dikembalikan.

Untuk hubungan dengan pelanggan grosir Pelita Jaya yang jumlahnya sedikit dan saling kenal, eksperimen harga acak hampir pasti ide buruk. Percakapan langsung lebih tepat. Teknik negosiasi ada di C12.

## 6.11 Eksperimen di Lantai Produksi

Metode yang sama berlaku untuk proses, dan di sinilah Dina bisa mengubah ilmu yang ada di kepala ayahnya menjadi catatan yang bisa diwariskan.

### Satu faktor atau beberapa sekaligus

Kebiasaan umum: ubah satu hal, lihat hasilnya, lalu ubah hal lain. Cara ini melewatkan **interaction** (interaksi), yaitu ketika pengaruh satu faktor bergantung pada faktor lain.

**Factorial design** menguji semua kombinasi. Dua faktor dengan dua tingkat menghasilkan empat kombinasi. Contoh: sumbu (lama, baru) dan suhu tuang (60 atau 70 derajat Celsius). Angka suhu di sini hanya ilustrasi, bukan anjuran proses. Tiap kombinasi dibuat tiga batch berisi 100 lilin, urutan 12 batch diacak. Jumlah cacat per batch (angka ilustrasi terpisah):

| Sumbu | 60 derajat | 70 derajat | Rata-rata |
|---|---|---|---|
| Lama | 9, 11, 10 (rata-rata 10) | 8, 7, 9 (rata-rata 8) | 9 |
| Baru | 7, 8, 6 (rata-rata 7) | 2, 3, 1 (rata-rata 2) | 4,5 |
| Rata-rata | 8,5 | 5 | |

Cara membacanya:

```
efek sumbu baru pada 60 derajat = 7 - 10 = -3 cacat
efek sumbu baru pada 70 derajat = 2 -  8 = -6 cacat
interaksi = selisih kedua efek itu = -3 cacat
```

Sumbu baru jauh lebih berguna pada suhu tinggi. Orang yang menguji sumbu hanya pada 60 derajat, lalu menguji suhu hanya dengan sumbu lama, tidak akan menemukan kombinasi terbaik sejelas ini. Dengan data yang sama, 12 batch menjawab tiga pertanyaan: pengaruh sumbu, pengaruh suhu, dan interaksinya. Untuk menguji signifikansinya dipakai ANOVA dua arah, yang tersedia di add-in Analysis ToolPak Excel, dengan batch (bukan lilin) sebagai unit.

### Aturan lapangan

- Unitnya batch kalau perlakuan diterapkan per batch. 100 lilin dari satu lelehan bukan 100 pengulangan.
- **Replikasi**: ulangi tiap kombinasi, supaya ayunan antar batch terukur.
- Acak urutan, supaya suhu ruangan dan kelelahan tidak menempel pada satu kombinasi.
- Kalau memungkinkan, pemeriksa cacat tidak tahu batch itu dari kombinasi mana (**blinding**).
- Keselamatan dulu. Rentang suhu dan bahan yang boleh dicoba ditentukan bersama orang yang paham proses dan lembar data bahan dari pemasok.

Libatkan Pak Hasan sebagai perancang, bukan objek yang diuji. Dugaannya tentang faktor mana yang penting adalah titik awal terbaik, dan eksperimen menjadi cara mencatat pengetahuannya, bukan menggugatnya.

## 6.12 Saat A/B Test Tidak Mungkin

Banyak keputusan tidak bisa diundi: pelanggannya lima, perubahannya satu kali, atau mengundinya tidak etis. Pilih alat yang sesuai, dan akui kekuatan buktinya.

| Pendekatan | Cara kerja | Kekuatan bukti |
|---|---|---|
| Switchback | Satu sistem berganti varian per periode yang diundi | Cukup baik bila efek tidak terbawa ke periode berikutnya |
| Difference-in-differences | Bandingkan perubahan di kelompok yang diubah dengan perubahan di kelompok serupa yang tidak | Sedang, bergantung pada kemiripan tren |
| Deret waktu sebelum dan sesudah | Lihat apakah pola berubah tajam saat perubahan dilakukan | Lemah sampai sedang |
| Painted door | Tawarkan tombol atau halaman fitur yang belum ada, ukur minat | Mengukur minat, bukan pemakaian |
| Wawancara dan uji kegunaan | Amati beberapa orang dari dekat | Menjelaskan mengapa, bukan seberapa banyak |
| Uji coba terbatas | Jalankan di satu lini atau satu pelanggan | Mengecek bisa dijalankan atau tidak |

Contoh difference-in-differences (angka ilustrasi terpisah): toko yang diberi rak pajangan naik dari 100 menjadi 130 set per bulan. Toko serupa tanpa rak naik dari 90 menjadi 108. Perkiraan efek rak adalah 30 - 18 = 12 set, bukan 30. Anggapannya: tanpa rak, kedua toko akan naik sama banyak. Anggapan itu tidak bisa dibuktikan, hanya bisa diperkuat dengan melihat apakah tren keduanya sejalan sebelumnya.

Untuk painted door, jujurlah kepada pengunjung begitu mereka mengklik ("fitur ini sedang disiapkan"), dan jangan menarik uang untuk sesuatu yang belum ada tanpa kejelasan.

### Etika eksperimen pada manusia

Pada 2014, peneliti bersama Facebook menerbitkan studi yang mengubah porsi unggahan bernada positif atau negatif di linimasa ratusan ribu pengguna untuk melihat pengaruhnya pada emosi. Kritik keras muncul karena pengguna tidak tahu dan tidak secara khusus menyetujui.

Sebelum eksperimen, tanyakan:

1. Apakah ada varian yang bisa merugikan uang, kesehatan, atau keselamatan peserta?
2. Apakah peserta akan keberatan kalau tahu? Bisakah kamu menjelaskannya dengan terbuka?
3. Apakah data pribadi yang dipakai memang diperlukan, dan sesuai aturan perlindungan data? Cek aturan terbaru.
4. Apakah kelompok yang rentan, misalnya anak-anak, terlibat?
5. Siapa yang boleh menghentikan eksperimen?

Menguji dua warna tombol jelas berbeda dengan menguji pesan yang memanfaatkan rasa takut. Etika bisnis yang lebih luas ada di C11.

## 6.13 Membangun Kebiasaan Bereksperimen

### Catatan eksperimen

Simpan satu tabel untuk semua eksperimen, termasuk yang gagal dan yang rusak.

| Kolom | Isi |
|---|---|
| Nama dan tanggal | |
| Hipotesis dan alasan | |
| Unit, varian, pembagian | |
| Metrik utama dan pengaman | |
| n rencana dan n nyata | |
| Hasil cek SRM | |
| Selisih dan interval | |
| Keputusan dan pelajaran | |

Dalam setahun, catatan ini menjadi aset: tim tidak menguji ulang ide yang sama, dan orang baru bisa memahami mengapa produk berbentuk seperti sekarang.

### Peran pemimpin

Di tim kecil, tugasmu bukan menghitung p-value. Tugasmu:

- Memastikan rencana ditulis sebelum eksperimen.
- Menjaga aturan berhenti saat semua orang (termasuk kamu) ingin mengintip.
- Menerima hasil yang membantah idemu sendiri.
- Memilih apa yang layak diuji. Eksperimen memakan waktu, dan tidak semua keputusan butuh.

Untuk hal yang murah, mudah dibatalkan, dan jelas lebih baik, misalnya memperbaiki tombol yang rusak, langsung saja kerjakan.

## 6.14 Studi Kasus

### Kasus 1: Eksperimen yang menang terlalu cepat (fiktif, angka ilustrasi terpisah)

Studio Kanvas menguji tombol "Mulai gratis". Rencananya 8.500 pengunjung per varian. Pada hari keempat, dengan sekitar 1.200 per varian, B unggul 5,8% lawan 3,8% dan p di bawah 0,05. Tim meluncurkannya dan menulis "konversi naik lebih dari 50%" di laporan investor internal.

Sebulan kemudian konversi kembali ke sekitar angka lama.

Yang terjadi bisa gabungan beberapa hal: eksperimen dihentikan saat ayunan kebetulan sedang berpihak pada B; empat hari itu tidak mencakup satu siklus minggu; dan sebagian pengguna lama mengklik karena tampilannya baru. Perbaikannya bukan rumus yang lebih canggih, melainkan disiplin: ikuti n dan lama yang direncanakan, laporkan interval bukan hanya angka titik, dan curigai hasil yang terlalu bagus. Ada pegangan yang dikenal sebagai **Twyman's law**: angka yang terlihat sangat menarik atau sangat aneh biasanya keliru. Periksa pencatatannya lebih dulu.

### Kasus 2: Versi B yang kehilangan peserta (fiktif, angka ilustrasi terpisah)

Halaman B memuat video. Jumlah tercatat: A 10.250, B 9.750, rencana 50/50. Chi-square 12,5 dan p sekitar 0,0004: SRM. Konversi B terlihat lebih tinggi.

Penyelidikan menunjukkan pencatat kejadian baru aktif setelah halaman selesai dimuat. Di B, sebagian orang dengan koneksi lambat pergi sebelum tercatat. Mereka hampir pasti tidak akan mendaftar, sehingga hilangnya mereka dari penyebut membuat konversi B tampak naik. Setelah pencatatan dipindahkan ke server saat penugasan, eksperimen diulang dari awal.

### Kasus 3: Ilmu takaran yang belum tertulis (fiktif, angka ilustrasi terpisah)

Pak Hasan selalu menakar pewarna "secukupnya, lihat warnanya". Dina ingin menuliskannya. Ia tidak memulai dengan eksperimen. Selama dua minggu ia menimbang apa yang benar-benar ditakar ayahnya untuk tiap batch merah, mencatat jenis parafin, dan memotret sampel kering di tempat bercahaya sama. Hasilnya, takaran berkisar 8 sampai 11 gram per 10 kilogram lilin, lebih sempit daripada dugaan Dina.

Baru sesudah itu ia merancang percobaan: tiga takaran (8, 9,5, dan 11 gram), tiap takaran empat batch kecil, urutan diacak. Penilainya tiga orang, termasuk satu pelanggan toko, yang melihat sampel tanpa label dan memilih mana yang cocok dengan warna acuan. Pak Hasan ikut menentukan rentang yang masuk akal dan menjelaskan mengapa warna saat cair menipu.

Hasil percobaan sekecil ini tidak perlu p-value untuk berguna. Yang diperoleh adalah takaran tertulis, foto acuan, catatan kondisi, dan daftar pertanyaan lanjutan, misalnya apakah parafin dari supplier lain butuh takaran berbeda. Pengetahuan yang tadinya hanya ada di satu kepala kini bisa dilatih kepada karyawan, dan Pak Hasan melihat bahwa pencatatan itu menghargai keahliannya.

## 6.15 Kesalahan Umum

- **Menyebut perbandingan sebelum dan sesudah sebagai A/B test.**
- **Menentukan metrik setelah melihat hasil.**
- **Berhenti begitu signifikan.**
- **Mengabaikan SRM** karena selisih jumlahnya "cuma sedikit".
- **Unit analisis berbeda dari unit pengacakan.**
- **Menguji perubahan mungil dengan lalu lintas mungil.**
- **Menang di klik, kalah di hal yang penting**, karena tanpa metrik pengaman.
- **Mengubah banyak hal lalu mengklaim tahu unsur mana penyebabnya.**
- **Menganggap hasil berlaku selamanya dan di mana saja.** Hasil berlaku untuk orang, waktu, dan konteks yang diuji.
- **Menguji segala hal**, sehingga keputusan yang jelas pun tertunda.

## Rangkuman

- Pengacakan menyeimbangkan confounder, sehingga selisih bisa dibaca sebagai akibat perlakuan.
- Rencana eksperimen ditulis lebih dulu: hipotesis, unit, varian, metrik, MDE, n, lama, dan aturan keputusan.
- Satu metrik utama, beberapa metrik pengaman, dan lihat sampai ujung funnel.
- Efek kecil dan tingkat dasar rendah membutuhkan sampel besar.
- Periksa SRM sebelum membaca hasil. Jangan berhenti karena mengintip.
- Waspadai efek kebaruan, interference, dan winner's curse.
- Untuk harga, ukur laba dan jaga keadilan serta aturan.
- Di produksi, factorial design dengan replikasi mengungkap interaksi.
- Kalau tidak bisa mengacak, pakai pendekatan lain dan akui lemahnya bukti.
- Catat semua eksperimen.

## Glosarium

| Istilah | Arti singkat |
|---|---|
| A/B test | Eksperimen acak dua varian |
| Control / treatment | Kelompok pembanding / kelompok yang diubah |
| Confounder | Faktor tersembunyi yang memengaruhi sebab dan akibat |
| Randomization unit | Hal yang diundi ke varian |
| Primary metric | Satu ukuran penentu keputusan |
| Guardrail metric | Ukuran yang tidak boleh memburuk |
| Funnel | Urutan langkah menuju tujuan |
| MDE | Efek terkecil yang ingin dideteksi |
| Exposure | Peserta benar-benar terpapar varian |
| Blocking | Mengelompokkan unit mirip sebelum diundi |
| A/A test | Uji dua kelompok dengan perlakuan sama |
| SRM | Pembagian peserta menyimpang dari rencana |
| Sequential testing | Metode yang sah untuk melihat hasil berkali-kali |
| Novelty effect | Lonjakan sementara karena baru |
| Interference | Perlakuan satu unit memengaruhi unit lain |
| Winner's curse | Efek pemenang cenderung terlalu besar |
| Holdback | Kelompok kecil yang tetap di versi lama |
| Feature flag | Saklar fitur di kode |
| Factorial design | Menguji semua kombinasi beberapa faktor |
| Interaction | Pengaruh satu faktor bergantung pada faktor lain |

## Soal Latihan

Semua angka ilustrasi terpisah.

### Bagian A: Konsep

**A1.** Jelaskan kepada orang yang belum belajar statistik mengapa undian membuat eksperimen lebih bisa dipercaya daripada membiarkan pengguna memilih sendiri.

**A2.** Untuk aplikasi yang dipakai bersama dalam satu tim, apa unit pengacakanmu dan mengapa?

**A3.** Sebutkan metrik utama dan dua metrik pengaman untuk eksperimen "diskon 20% bagi pelanggan baru".

**A4.** Mengapa mengintip hasil tiap hari dan berhenti saat signifikan berbahaya?

**A5.** Kapan menurutmu tidak perlu menjalankan A/B test sama sekali? Beri dua situasi.

### Bagian B: Hitungan dan penerapan

**B1.** Tingkat dasar 10%, ingin mendeteksi 13% dengan α 5% dan power 80%. Dengan pendekatan cepat 16p(1-p)/δ^2, berapa n per varian? Bandingkan dengan hasil rumus lengkap, sekitar 1.774. Jika ada 200 pengunjung baru per hari dan dua varian, berapa hari, dibulatkan ke minggu penuh?

**B2.** Rencana 50/50, tercatat A 4.200 dan B 3.900. Uji SRM dengan chi-square (p di bawah 0,001 untuk df 1 bila chi-square lebih dari 10,83). Apa tindakanmu?

**B3.** A: 250 pembelian dari 5.000 pengunjung. B: 300 dari 5.000. Hitung selisih, z, dan interval 95%. Ambang peluncuran yang disepakati: kenaikan minimal 0,5 poin. Apa keputusanmu?

**B4.** Dua harga diundi ke 3.000 calon pembeli masing-masing. Biaya variabel Rp 18.000. Harga Rp 30.000 menghasilkan 210 pembeli, harga Rp 36.000 menghasilkan 165 pembeli. Hitung konversi dan total kontribusi masing-masing. Sebutkan dua hal yang belum dijawab angka itu.

**B5.** Percobaan faktorial (rata-rata cacat per batch): wadah lama dan suhu rendah 12, wadah lama dan suhu tinggi 10, wadah baru dan suhu rendah 9, wadah baru dan suhu tinggi 9. Hitung efek wadah pada tiap suhu dan interaksinya, lalu jelaskan.

### Bagian C: Kasus

**C1. "Dua minggu, dua judul."** Tim media Studio Kanvas mengunggah video dengan judul gaya A pada minggu pertama dan gaya B pada minggu kedua. Gaya B ditonton tiga kali lebih banyak, dan tim ingin menjadikannya standar. Kritik rancangannya dan susun ulang.

**C2. "Harga untuk toko."** Dina ingin menaikkan harga lilin meja dan mengusulkan mengirim daftar harga berbeda secara acak ke 14 toko langganan untuk melihat reaksi mereka. Toko-toko itu berdekatan. Apa saranmu?

## Tugas Lapangan: Rancang dan Jalankan Satu Eksperimen

Alokasikan tiga sampai empat minggu. Ini bisa menjadi bagian awal proyek mata kuliah.

### Langkah 1: Petakan funnel atau proses

Untuk produk media atau AI, tulis langkah dari pengunjung sampai pembayar beserta angkanya. Untuk pabrik, tulis tahap dari lelehan sampai kemasan beserta titik cacatnya. Kalau angkanya belum ada, mulai pencatatan. Itu sendiri hasil yang berharga.

### Langkah 2: Tulis rencana satu halaman

| Butir | Isi |
|---|---|
| Hipotesis dan alasan | |
| Unit pengacakan dan cara mengundi | |
| Varian A dan B | |
| Metrik utama dan definisinya | |
| Metrik pengaman dan batasnya | |
| Tingkat dasar, MDE, n, lama | |
| Aturan berhenti | |
| Aturan keputusan | |
| Risiko etika dan keselamatan | |

### Langkah 3: Cek kelayakan

Kalau n yang dibutuhkan tidak mungkin tercapai, tulis itu, lalu pilih alternatif dari 6.12 atau perubahan yang lebih berani.

### Langkah 4: Jalankan

Untuk alat digital, lakukan uji pencatatan dulu dengan akun percobaan. Periksa SRM secara berkala tanpa menilai hasil.

### Langkah 5: Laporkan

Satu halaman: SRM, selisih dan interval, metrik pengaman, keputusan, dan apa yang akan diuji berikutnya. Kirim kepada Claude sebagai dosen untuk dinilai, dengan data pelanggan disamarkan.

## Bacaan Lanjutan

- Ron Kohavi, Diane Tang, dan Ya Xu, *Trustworthy Online Controlled Experiments*. Rujukan praktis utama untuk A/B test.
- Stefan Thomke, *Experimentation Works*. Sisi organisasi dan kepemimpinan.
- Ronald A. Fisher, *The Design of Experiments*. Klasik tentang pengacakan dan rancangan faktorial.
- Foster Provost dan Tom Fawcett, *Data Science for Business*. Cara berpikir analitik yang menghubungkan data dengan keputusan.

Di bab 7 kamu akan mempelajari regresi: cara melihat hubungan beberapa variabel sekaligus, termasuk ketika eksperimen tidak tersedia.
