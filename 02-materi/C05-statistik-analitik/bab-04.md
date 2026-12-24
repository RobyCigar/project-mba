# Bab 4. Sampling dan Estimasi

> C05 Statistik & Analitik Bisnis. Melanjutkan bab 3 (distribusi), terutama gagasan bahwa SD dari rata-rata mengecil sebesar akar n. Siapkan spreadsheet.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan populasi dan sampel, parameter dan statistik.
2. Memilih cara pengambilan sampel yang sesuai, dan mengenali sampel yang menipu.
3. Mengenali bias utama: seleksi, nonrespons, survivorship, dan pengukuran.
4. Menjelaskan sampling distribution, standard error, dan central limit theorem dengan bahasa sendiri.
5. Menghitung dan menafsirkan confidence interval untuk rata-rata dan proporsi.
6. Menentukan ukuran sampel sebelum mengumpulkan data, dan menimbang biayanya.
7. Melaporkan perkiraan beserta ketidakpastiannya kepada orang yang akan mengambil keputusan.

Kalau di akhir bab kamu terbiasa bertanya "angka ini dari siapa, dan bisa meleset berapa?", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Sediakan sekitar dua minggu. Bagian 4.2 dan 4.3 tentang cara mengambil data tidak banyak rumus, tetapi paling menentukan dalam praktik. Jangan dilompati. Setelah 4.4, lakukan simulasi kecil di spreadsheet supaya gagasan sampling distribution terasa nyata. Baru kerjakan interval dan ukuran sampel. Soal latihan bagian C sebaiknya didiskusikan, karena jawabannya lebih soal pertimbangan daripada hitungan.

## 4.1 Populasi, Sampel, Parameter, Statistik

Kamu jarang bisa memeriksa semuanya. Kamu tidak akan menyalakan semua lilin untuk tahu lama bakarnya, karena tidak ada lagi yang bisa dijual. Kamu tidak bisa bertanya kepada semua calon pembaca media. Jadi kamu memeriksa sebagian lalu menyimpulkan tentang keseluruhan.

| Istilah | Arti | Contoh |
|---|---|---|
| Populasi (population) | Seluruh hal yang ingin kamu simpulkan | Semua batang lilin yang diproduksi bulan ini |
| Sampel (sample) | Bagian yang benar-benar diamati | 36 batang yang ditimbang |
| Parameter | Angka sebenarnya di populasi, biasanya tidak diketahui | Berat rata-rata semua batang |
| Statistik (statistic) | Angka yang dihitung dari sampel | Berat rata-rata 36 batang |

Konvensi simbol: µ dan σ untuk rata-rata dan SD populasi, x̄ (dibaca "x bar") dan s untuk rata-rata dan SD sampel. Untuk proporsi, p di populasi dan p̂ (dibaca "p hat") di sampel.

Proses memperkirakan parameter dari statistik disebut **estimasi** (estimation). Perkiraan berupa satu angka disebut **point estimate**, misalnya "tingkat cacat sekitar 5,5%". Perkiraan berupa rentang disebut **interval estimate**, misalnya "sekitar 2,3% sampai 8,7%". Yang kedua jauh lebih berguna untuk keputusan.

### Definisikan populasi dengan teliti

"Pelanggan kita" bisa berarti semua yang pernah membeli, yang membeli dalam 12 bulan terakhir, atau calon pembeli yang belum pernah membeli. Jawaban survei akan berbeda sama sekali. Sebelum mengambil data, tulis satu kalimat: "Saya ingin menyimpulkan tentang ... pada periode ...".

Daftar tempat sampel diambil disebut **sampling frame**. Kalau frame tidak sama dengan populasi, kesimpulanmu hanya berlaku untuk frame. Kalau daftar kontak WhatsApp berisi pelanggan grosir lama, kamu tidak sedang mempelajari pembeli eceran.

## 4.2 Cara Mengambil Sampel

### Sampel acak sederhana

**Simple random sample**: setiap anggota populasi punya peluang yang sama untuk terpilih. Di spreadsheet, beri setiap baris angka =RAND(), urutkan, ambil n teratas. Salin dulu sebagai nilai supaya urutan tidak berubah saat dihitung ulang.

"Acak" tidak sama dengan "asal ambil". Orang yang asal ambil lilin dari tumpukan cenderung mengambil yang di atas, yang mudah dijangkau, atau tanpa sadar yang terlihat bagus. Acak yang benar memakai mekanisme yang tidak bisa dipengaruhi seleranya.

### Sampel berstrata

**Stratified sampling**: bagi populasi menjadi kelompok yang berbeda sifatnya (strata), lalu ambil acak dari tiap kelompok. Cocok kalau kelompoknya sangat berbeda.

Contoh (angka ilustrasi): pelanggan terdiri dari 60% eceran dengan rata-rata belanja Rp 180.000, 30% toko dengan Rp 950.000, dan 10% grosir dengan Rp 4.200.000. Rata-rata tertimbang dari rata-rata tiap strata:

```
0,6 x 180.000 + 0,3 x 950.000 + 0,1 x 4.200.000 = 813.000
```

Kalau 50 pelanggan diambil acak biasa, bisa saja hanya 2 grosir yang terpilih, atau 9, dan hasilnya berayun jauh. Stratifikasi menjamin tiap kelompok terwakili. Kalau kamu sengaja mengambil grosir lebih banyak dari porsinya, hasilnya harus dibobot kembali dengan porsi populasi, seperti rumus di atas.

### Sampel klaster

**Cluster sampling**: populasi terbagi dalam gerombol alami (dus, batch, kota), lalu kamu memilih beberapa gerombol secara acak dan memeriksa isinya. Lebih murah dan praktis, tetapi isi satu gerombol cenderung mirip, sehingga informasinya lebih sedikit daripada jumlah item yang diperiksa. Memeriksa 96 batang dari 4 dus yang sama harinya tidak setara dengan 96 batang dari seluruh bulan.

### Sampel sistematis

**Systematic sampling**: ambil setiap ke-k, misalnya setiap batang ke-50 dari jalur. Mudah dijalankan karyawan. Hati-hati kalau proses punya siklus yang sama dengan interval. Kalau cetakan berisi 50 lubang dan kamu mengambil setiap ke-50, kamu selalu memeriksa lubang yang sama.

### Sampel kemudahan

**Convenience sample**: siapa saja yang mudah dijangkau, misalnya teman, pengikut media sosial, pelanggan yang sedang mampir. Murah dan berguna untuk mencari ide atau menguji apakah pertanyaan bisa dipahami. Tidak layak untuk menyimpulkan berapa persen populasi berpendapat sesuatu. Rumus interval di bab ini tidak memperbaiki sampel seperti ini.

| Cara | Kelebihan | Risiko utama |
|---|---|---|
| Acak sederhana | Adil, dasar rumus | Butuh daftar lengkap |
| Berstrata | Tiap kelompok terwakili | Perlu tahu porsi strata |
| Klaster | Murah, praktis | Isi gerombol mirip |
| Sistematis | Mudah dijalankan | Pola berkala |
| Kemudahan | Cepat | Bias tidak diketahui besarnya |

## 4.3 Bias: Kesalahan yang Tidak Hilang dengan Menambah Data

Ada dua jenis kesalahan yang sangat berbeda.

- **Sampling error**: selisih karena kebetulan siapa yang terpilih. Mengecil kalau sampel diperbesar.
- **Bias**: penyimpangan sistematis ke satu arah karena cara mengambil atau mengukur. **Tidak** mengecil kalau sampel diperbesar.

Bayangkan timbangan yang selalu membaca 1 gram lebih berat. Menimbang 10.000 batang akan memberi angka yang sangat presisi dan tetap salah 1 gram. **Presisi bukan akurasi.**

### Bias seleksi

**Selection bias** muncul kalau peluang terpilih berhubungan dengan hal yang diukur. Contoh: mengukur kepuasan hanya dari pelanggan yang masih membeli. Yang kecewa sudah pergi.

Contoh sejarah yang terkenal: pada 1936 majalah *Literary Digest* di Amerika Serikat mengumpulkan jutaan jawaban jajak pendapat pemilihan presiden dan meramalkan Alf Landon menang. Franklin Roosevelt justru menang telak. Daftar kirim yang banyak bersumber dari buku telepon dan registrasi mobil condong ke kalangan lebih mampu, dan hanya sebagian kecil penerima yang menjawab. Jumlah jawaban yang sangat besar tidak menyelamatkan apa pun.

### Bias nonrespons

**Nonresponse bias**: yang menjawab berbeda dari yang tidak. Survei kepuasan biasanya dijawab orang yang sangat senang atau sangat kesal. Kalau dari 400 email hanya 30 yang dijawab, pertanyaan utamanya bukan "apakah 30 cukup?", melainkan "apa bedanya 30 orang itu dengan 370 lainnya?". Cara meredam: survei pendek, tindak lanjut ke yang belum menjawab, dan membandingkan profil penjawab dengan profil populasi.

### Survivorship bias

**Survivorship bias**: hanya melihat yang lolos seleksi. Pada Perang Dunia II, ahli statistik Abraham Wald menganalisis kerusakan pesawat yang kembali dan mengingatkan bahwa pesawat yang tertembak di bagian vital tidak kembali, sehingga tidak muncul dalam data. Di bisnis, meniru kebiasaan perusahaan sukses tanpa melihat perusahaan gagal yang punya kebiasaan sama adalah bentuk yang sama. Melihat konten viral lalu menyimpulkan resepnya, tanpa melihat ribuan konten serupa yang sepi, juga.

### Bias pengukuran dan pertanyaan

**Measurement bias**: alat atau cara ukur menyimpang. Timbangan tidak dinolkan, atau dua karyawan punya standar "cacat" berbeda.

**Response bias**: orang menjawab tidak sesuai kenyataan. "Lilin kami bagus, kan?" mengundang jawaban setuju. "Maukah Anda membayar lebih untuk lilin wangi?" sering dijawab ya oleh orang yang tidak akan membeli. Lebih baik bertanya tentang perilaku yang sudah terjadi ("kapan terakhir membeli lilin wangi, berapa?") atau menguji dengan penawaran nyata. Desain eksperimen untuk itu dibahas di bab 6.

### Bias waktu

Data dari satu periode khusus, misalnya menjelang hari raya, tidak mewakili sepanjang tahun. Data aplikasi dari minggu peluncuran tidak mewakili pemakaian biasa.

### Daftar periksa sebelum percaya pada angka

1. Siapa atau apa populasinya?
2. Bagaimana sampel dipilih, dan siapa yang tidak mungkin terpilih?
3. Berapa yang diminta dan berapa yang menjawab?
4. Bagaimana diukur, oleh siapa, dengan alat apa?
5. Kapan datanya diambil?
6. Siapa yang diuntungkan kalau angkanya tampak bagus?

Pertanyaan keenam penting saat membaca klaim vendor, termasuk klaim tentang produk AI.

## 4.4 Sampling Distribution dan Standard Error

### Rata-rata sampel juga variabel acak

Ambil 36 batang, hitung rata-ratanya: 50,4 gram. Ambil 36 batang lain: mungkin 50,1. Lain lagi: 50,6. Rata-rata sampel berubah-ubah dari sampel ke sampel. Distribusi semua rata-rata yang mungkin itu disebut **sampling distribution**.

Kamu hanya mengambil satu sampel, tetapi memahami perilaku semua sampel yang mungkin memungkinkanmu menilai seberapa jauh sampelmu biasanya meleset.

### Standard error

SD dari sampling distribution disebut **standard error** (SE). Dari bab 3:

```
SE rata-rata = σ / akar n        diperkirakan dengan s / akar n
SE proporsi  = akar (p̂ x (1 - p̂) / n)
```

Bedakan dua hal yang sering tertukar. SD menggambarkan sebaran **batang lilin**. SE menggambarkan sebaran **perkiraan rata-rata**. Menimbang lebih banyak tidak membuat batang lebih seragam (SD tidak mengecil secara sistematis), tetapi membuatmu lebih tahu letak rata-ratanya (SE mengecil).

Karena ada akar, untuk memotong SE menjadi setengah kamu butuh sampel empat kali lipat. Data ke-1.000 jauh kurang berharga daripada data ke-10.

### Central limit theorem

**Central limit theorem** (teorema limit pusat): kalau sampel acak dan independen dan cukup besar, sampling distribution dari rata-rata mendekati normal, apa pun bentuk distribusi data aslinya, selama variansinya terbatas.

Ini alasan distribusi normal muncul di mana-mana dalam estimasi. Nilai pesanan bisa sangat miring, tetapi rata-rata dari 100 pesanan acak akan jauh lebih simetris. Patokan "n minimal 30" sering disebut, tetapi itu hanya pegangan kasar. Data yang hampir simetris sudah cukup dengan n kecil. Data yang sangat miring atau punya pencilan ekstrem bisa butuh ratusan.

### Coba sendiri

1. Buat kolom 5.000 angka miring, misalnya =-LN(RAND())*100.
2. Buat histogramnya. Bentuknya turun dari kiri ke kanan.
3. Di kolom lain, hitung rata-rata dari 30 angka yang diambil acak, ulangi 500 kali. Rumus: =AVERAGE dari 30 sel berisi =-LN(RAND())*100 dalam satu baris, disalin 500 baris.
4. Buat histogram rata-rata itu.

Bentuknya sudah mendekati lonceng, berpusat dekat 100, dengan SD sekitar 100 / akar 30, yaitu 18. Lima menit percobaan ini lebih melekat daripada membaca definisinya berkali-kali.

## 4.5 Confidence Interval untuk Rata-rata

### Bentuk umum

```
Interval = perkiraan ± margin of error
Margin of error = angka kritis x standard error
```

Untuk rata-rata dengan σ tidak diketahui (hampir selalu), angka kritisnya berasal dari **distribusi t**. Bentuknya mirip normal tetapi ekornya lebih tebal, karena kita juga tidak pasti tentang SD. Ketebalannya ditentukan **degrees of freedom** (derajat bebas), di sini n - 1. Makin besar n, makin mirip normal.

```
x̄ ± t x s / akar n

t di Excel: =T.INV.2T(1 - tingkat keyakinan; n - 1)
Margin langsung: =CONFIDENCE.T(1 - tingkat keyakinan; s; n)
```

### Contoh: berat batang

Dina menimbang 36 batang yang dipilih acak dari produksi sebulan (angka ilustrasi). Rata-rata 50,4 gram, s = 1,5 gram.

```
SE     = 1,5 / akar 36 = 0,25 gram
t      = T.INV.2T(0,05; 35) = 2,030
Margin = 2,030 x 0,25 = 0,51 gram
Interval 95% = 49,89 sampai 50,91 gram
```

Cara melaporkannya: "Berat rata-rata diperkirakan 50,4 gram, dengan interval keyakinan 95% sekitar 49,9 sampai 50,9 gram, dari 36 batang acak."

### Apa arti 95%

Arti yang tepat: kalau prosedur pengambilan sampel dan perhitungan ini diulang sangat banyak kali, sekitar 95% interval yang dihasilkan akan memuat rata-rata sebenarnya. Angka 95% adalah keandalan **metodenya**.

Yang keliru:

- "95% batang lilin beratnya antara 49,9 dan 50,9 gram." Salah. Interval ini tentang rata-rata, bukan batang individual. Dengan s = 1,5, batang individual tersebar jauh lebih lebar, kira-kira 47,4 sampai 53,4 gram kalau normal.
- "Ada 95% peluang rata-rata sampel berikutnya jatuh di interval ini." Salah juga.
- "Dalam praktik, rata-rata sebenarnya pasti di dalam interval." Tidak. Sesekali metodenya meleset, dan kamu tidak tahu kapan.

### Pengaruh tingkat keyakinan dan ukuran sampel

| Keyakinan | n | t | Interval (gram) |
|---|---|---|---|
| 90% | 36 | 1,690 | 49,98 - 50,82 |
| 95% | 36 | 2,030 | 49,89 - 50,91 |
| 99% | 36 | 2,724 | 49,72 - 51,08 |
| 95% | 144 | 1,977 | 50,15 - 50,65 |

Keyakinan lebih tinggi berarti interval lebih lebar. Ingin lebih sempit tanpa menurunkan keyakinan, perbesar sampel: n empat kali lipat membuat margin kira-kira setengah.

### Contoh sampel kecil, dihitung tangan

Delapan batang: 49,2; 50,8; 50,1; 51,3; 49,7; 50,5; 48,9; 51,1 (angka ilustrasi).

```
x̄  = 50,20
s  = 0,880        (=STDEV.S)
SE = 0,880 / akar 8 = 0,311
t  = 2,365        (df = 7)
Interval 95% = 50,20 ± 0,74 = 49,46 sampai 50,94
```

Dengan n sekecil ini, metode t mengandaikan data asli tidak jauh dari normal. Satu pencilan bisa mengubah hasilnya banyak. Lihat datanya sebelum percaya.

### Membaca interval untuk keputusan

Misalkan target rata-rata minimal 50 gram. Interval 49,89 sampai 50,91 memuat nilai di bawah 50. Artinya data belum cukup untuk memastikan rata-rata di atas target, meski perkiraan titiknya 50,4. Interval dari 144 batang, 50,15 sampai 50,65, seluruhnya di atas 50. Cara formal untuk menjawab pertanyaan seperti ini adalah pengujian hipotesis di bab 5.

## 4.6 Confidence Interval untuk Proporsi

```
p̂ ± z x akar (p̂ x (1 - p̂) / n)

z = 1,645 untuk 90%, 1,96 untuk 95%, 2,576 untuk 99%
```

### Contoh: tingkat cacat

Dari 200 batang acak, 11 cacat.

```
p̂     = 11 / 200 = 5,5%
SE    = akar (0,055 x 0,945 / 200) = 1,61%
Margin = 1,96 x 1,61% = 3,16%
Interval 95% = 2,3% sampai 8,7%
```

Ini sering mengejutkan. Memeriksa 200 batang terasa banyak, tetapi tingkat cacat sebenarnya masih mungkin di mana saja antara 2% dan hampir 9%. Kalau bulan depan hasilnya 4%, jangan buru-buru merayakan perbaikan.

### Contoh: konversi halaman

Halaman pendaftaran Studio Kanvas dikunjungi 1.000 orang dan 32 mendaftar (angka ilustrasi). p̂ = 3,2%, margin sekitar 1,1%, interval 2,1% sampai 4,3%. Kalau rencana bisnis butuh konversi minimal 4%, data ini belum menutup kemungkinan itu, tetapi juga tidak mendukungnya dengan kuat.

### Kalau kejadiannya sedikit

Rumus di atas (disebut interval Wald) buruk kalau jumlah "ya" atau "tidak" sangat kecil. Contoh: 3 dari 40 menghasilkan 7,5% ± 8,2%, sehingga batas bawahnya negatif. Itu tidak masuk akal. Pegangan kasar, pakai rumus sederhana hanya kalau ada minimal sekitar 10 "ya" dan 10 "tidak".

Alternatif yang lebih baik adalah **interval Wilson**, tersedia di banyak library statistik. Untuk 3 dari 40 hasilnya sekitar 2,6% sampai 19,9%. Perhatikan bentuknya tidak simetris.

Kalau kejadiannya **nol**, misalnya 0 cacat dari 60, jangan menulis "tingkat cacat 0%". Ada pegangan yang disebut **rule of three**: batas atas 95% kira-kira 3 / n, di sini 5%. Nol temuan dari sampel kecil tidak membuktikan nol masalah.

## 4.7 Menentukan Ukuran Sampel

Tentukan ukuran sampel **sebelum** mengambil data. Pertanyaannya: seberapa sempit interval yang dibutuhkan supaya keputusan bisa diambil?

### Untuk rata-rata

```
n = (z x σ / E)^2

E = margin of error yang diinginkan
σ = perkiraan SD, dari data lama atau uji coba kecil
```

Selalu bulatkan ke atas. Contoh: σ diperkirakan 1,5 gram, ingin margin ± 0,3 gram pada 95%.

```
n = (1,96 x 1,5 / 0,3)^2 = 96,04, dibulatkan menjadi 97
```

| Margin yang diinginkan (gram) | n |
|---|---|
| ± 0,50 | 35 |
| ± 0,30 | 97 |
| ± 0,15 | 385 |

Setengah margin berarti empat kali sampel.

### Untuk proporsi

```
n = z^2 x p x (1 - p) / E^2
```

Kalau belum punya perkiraan p, pakai 0,5, karena itu memberi n terbesar (paling aman).

| p perkiraan | Margin | n (95%) |
|---|---|---|
| 0,5 | ± 10% | 97 |
| 0,5 | ± 5% | 385 |
| 0,5 | ± 3% | 1.068 |
| 0,05 | ± 3% | 203 |
| 0,05 | ± 1,5% | 812 |

Hati-hati dengan proporsi kecil. Margin ± 3% terdengar ketat, tetapi untuk cacat 5% itu berarti rentang 2% sampai 8%, yang mungkin terlalu lebar untuk berguna. Pikirkan margin relatif terhadap angkanya.

### Populasi kecil

Ukuran populasi hampir tidak berpengaruh selama sampel hanya sebagian kecil. Sampel 385 memberi presisi yang hampir sama untuk populasi 100.000 atau 100 juta. Ini berlawanan dengan intuisi: yang menentukan presisi adalah jumlah yang diamati, bukan persentasenya.

Pengecualian: kalau sampel lebih dari sekitar 5% populasi, pakai **finite population correction** (koreksi populasi terbatas).

```
SE terkoreksi = SE x akar ((N - n) / (N - 1))
n disesuaikan = n0 / (1 + (n0 - 1) / N)

N = ukuran populasi, n0 = ukuran sampel tanpa koreksi
```

Contoh: hanya ada 120 pelanggan tetap dan kamu ingin margin ± 5%. n0 = 385 disesuaikan menjadi 385 / (1 + 384/120), sekitar 92. Untuk usaha kecil dengan pelanggan segini, sering kali lebih masuk akal menghubungi semuanya.

### Biaya dan manfaat

Ukuran sampel adalah keputusan bisnis. Pertimbangkan:

- Biaya per pengamatan. Uji nyala lilin menghabiskan produknya dan butuh berjam-jam.
- Harga keputusan yang salah. Mengganti supplier utama layak dapat data lebih banyak daripada memilih warna kemasan.
- Kemungkinan nonrespons. Kalau butuh 100 jawaban dan tingkat jawab 25%, hubungi 400. Ingat bahwa ini tidak menghapus bias nonrespons.
- Apakah jawabannya akan mengubah tindakan. Kalau semua hasil yang mungkin berujung pada keputusan sama, tidak perlu mengumpulkan data.

## 4.8 Melaporkan Perkiraan

Format laporan yang sehat berisi lima hal: perkiraan, interval, ukuran sampel, cara pengambilan, dan keterbatasan.

Contoh buruk:

> Pelanggan puas 65%.

Contoh baik:

> Dari 80 pelanggan yang menjawab (diambil acak dari 120 pelanggan tetap, 100 dihubungi), 65% menyatakan puas, interval 95% sekitar 59% sampai 71% setelah koreksi populasi terbatas. Pelanggan eceran tidak termasuk. Dua puluh orang tidak menjawab dan mungkin berbeda pendapat.

Hitungannya: SE = akar (0,65 x 0,35 / 80) x akar (40 / 119) = 3,1%, margin sekitar 6 poin. Interval itu hanya mencakup sampling error. Nonrespons 20% tidak tercermin di dalamnya sama sekali. Kalau ke-20 orang itu semuanya tidak puas, angka sebenarnya di antara 100 yang dihubungi hanya 52%.

Kepada tim atau ayahmu, kamu tidak perlu menyebut rumus. Cukup: "Kira-kira dua pertiga puas, bisa meleset beberapa poin, dan kita belum tahu yang tidak menjawab."

### Perkiraan sebagai bahan keputusan

Coba hitung keputusan pada ujung bawah dan ujung atas interval. Kalau keputusannya sama di kedua ujung, kamu bisa bertindak sekarang. Kalau berbeda, kamu butuh data lagi atau pilihan yang bisa dibatalkan. Cara menimbang nilai dan risiko tiap pilihan dibahas di bab 9.

## 4.9 Beberapa Pemakaian Lanjutan

### Dari proporsi ke jumlah total

Sering kali yang dibutuhkan bukan persentase, melainkan jumlah. Kalau produksi sebulan 20.000 batang dan sampel acak menunjukkan 5,5% cacat dengan interval 2,3% sampai 8,7% (angka ilustrasi), kalikan perkiraan dan kedua ujungnya dengan 20.000:

```
Perkiraan = 1.100 batang cacat
Interval  = sekitar 470 sampai 1.730 batang
```

Sekarang ayahmu bisa membayangkannya. Kalikan lagi dengan biaya per batang dari catatanmu, dan kamu punya rentang kerugian dalam rupiah, yang bisa dibandingkan dengan biaya perbaikan. Syaratnya, sampel memang mewakili seluruh bulan.

Cara yang sama dipakai auditor. Misalkan ada 300 nota penjualan dalam setahun. Sebanyak 50 nota diambil acak dan dicocokkan dengan catatan, lalu ditemukan rata-rata kurang catat Rp 12.000 per nota dengan SD Rp 40.000. Perkiraan total kurang catat adalah 300 x 12.000 = Rp 3,6 juta, dengan interval 95% (setelah koreksi populasi terbatas) kira-kira Rp 0,5 juta sampai Rp 6,7 juta. Lebarnya interval ini memberi tahu bahwa selisihnya hampir pasti ada, tetapi besarnya belum jelas. Kalau ketepatan penting, periksa lebih banyak nota.

### Interval prediksi: untuk satu pengamatan berikutnya

Confidence interval menjawab "di mana rata-ratanya?". Kadang yang kamu butuhkan adalah "di mana **satu batang berikutnya**?". Itu **prediction interval** (interval prediksi). Untuk data yang kira-kira normal:

```
x̄ ± t x s x akar (1 + 1/n)
```

Untuk contoh 36 batang: 50,4 ± 2,030 x 1,5 x akar (1 + 1/36), yaitu sekitar 47,3 sampai 53,5 gram. Bandingkan dengan confidence interval 49,9 sampai 50,9. Jauh lebih lebar. Kalau n diperbesar, confidence interval terus menyempit mendekati satu titik, sedangkan interval prediksi tidak pernah lebih sempit daripada variasi antar batang itu sendiri. Untuk janji kepada pelanggan tentang satu barang, pakai interval prediksi atau toleransi, bukan interval rata-rata. Interval prediksi juga lebih peka terhadap asumsi normal.

### Membagi sampel antar strata

Ada dua cara membagi 100 pengamatan ke tiga kelompok pelanggan di 4.2. **Alokasi proporsional** mengikuti porsi: 60 eceran, 30 toko, 10 grosir. Tetapi kalau belanja grosir jauh lebih bervariasi (misalnya SD Rp 60 ribu, Rp 300 ribu, dan Rp 1,5 juta untuk eceran, toko, grosir), lebih efisien memberi porsi lebih besar kepada yang bervariasi:

```
Porsi strata sebanding dengan (porsi populasi x SD strata)
```

Hasilnya kira-kira 13 eceran, 33 toko, dan 54 grosir. Dengan data ilustrasi ini, SE rata-rata turun dari sekitar Rp 50 ribu menjadi Rp 28 ribu tanpa menambah satu pun pengamatan. Cara ini disebut **alokasi Neyman**. Ingat bahwa hasilnya tetap harus dibobot dengan porsi populasi, dan kalau jumlah grosir yang ada lebih sedikit dari alokasinya, ambil semua.

### Bootstrap: ketika tidak ada rumus siap pakai

Bagaimana interval untuk median, atau untuk data yang sangat miring dan sedikit? Salah satu cara adalah **bootstrap**: ambil sampel ulang dari datamu sendiri, dengan pengembalian, sebanyak ukuran data asli, hitung statistiknya, ulangi ribuan kali, lalu ambil persentil 2,5 dan 97,5 sebagai batas interval. Dengan latar Sistem Informasi, kamu bisa menulisnya dalam belasan baris Python.

```
ulangi 10.000 kali:
    sampel_baru = ambil n nilai acak dari data, boleh berulang
    simpan median(sampel_baru)
interval 95% = persentil 2,5 dan persentil 97,5 dari yang disimpan
```

Bootstrap bukan sulap. Ia hanya memakai informasi yang ada di sampel. Sampel yang bias menghasilkan bootstrap yang bias, dan sampel yang sangat kecil tetap tidak bisa diandalkan.

## 4.10 Data dari Sistem: Terasa Lengkap, Belum Tentu

Kamu mungkin tergoda berpikir bahwa sampling tidak relevan lagi karena aplikasi mencatat semuanya. Ada beberapa jebakan.

- **Yang dicatat hanya yang lewat sistem.** Penjualan tunai di bengkel yang tidak diinput tidak ada di database.
- **Kejadian yang hilang tidak acak.** Pengguna dengan pemblokir pelacak, koneksi buruk, atau aplikasi yang macet bisa tidak terekam, dan merekalah yang mungkin punya pengalaman terburuk.
- **Baris bukan unit analisis.** Satu pengguna aktif bisa menyumbang ribuan event. Menghitung 100.000 event sebagai 100.000 pengamatan independen membuat SE tampak sangat kecil, padahal yang independen mungkin hanya 200 pengguna. Ini masalah yang sama dengan sampel klaster.
- **Definisi berubah.** Versi baru aplikasi bisa mengubah arti "aktif" atau "selesai", sehingga tren tampak melonjak.
- **Data lengkap tentang masa lalu tetap sampel tentang masa depan.** Kalau tujuanmu memprediksi bulan depan, bulan lalu hanyalah satu pengamatan dari proses yang terus berjalan.

Sebelum menganalisis, hitung jumlah unit (pengguna, pelanggan, batch), bukan hanya jumlah baris. Cek baris ganda, akun uji coba tim sendiri, dan lalu lintas bot. Cocokkan satu angka penting dengan sumber lain, misalnya total transaksi aplikasi dengan mutasi rekening. Untuk data pribadi pelanggan, ambil hanya yang diperlukan, batasi aksesnya, dan cek aturan perlindungan data pribadi yang terbaru. Tata kelola data dibahas di bab 10.

## 4.11 Kapan Tidak Perlu Sampling, dan Kapan Sampel Tidak Cukup

Sampling adalah cara menghemat biaya pengamatan. Kalau pengamatannya murah dan populasinya kecil, periksa semuanya. Itu disebut **sensus** (census). Piutang dari 20 toko tidak perlu disampel: buka dan jumlahkan semuanya. Stok bahan yang hanya puluhan karung sebaiknya dihitung penuh.

Sebaliknya, ada situasi di mana sampel acak kecil hampir pasti melewatkan yang penting. Kalau satu dari seribu batang punya cacat berbahaya, misalnya sumbu yang membuat api membesar, peluang menemukannya dalam 50 batang sangat kecil. Untuk risiko keselamatan, jangan mengandalkan pemeriksaan produk akhir. Kendalikan prosesnya: spesifikasi bahan, takaran, dan langkah kerja yang diperiksa setiap batch.

| Situasi | Pendekatan yang masuk akal |
|---|---|
| Populasi kecil, pengamatan murah | Sensus |
| Populasi besar, ingin rata-rata atau proporsi | Sampel acak atau berstrata |
| Pengujian menghabiskan produk | Sampel, ukuran dari margin yang dibutuhkan |
| Cacat jarang tetapi berbahaya | Kendali proses, ditambah pemeriksaan penuh bila bisa |
| Mencari ide atau keluhan yang belum terpikir | Wawancara beberapa orang, tanpa klaim persentase |

Baris terakhir sering disalahpahami. Mengobrol dengan lima pelanggan sangat berguna untuk menemukan masalah yang belum kamu bayangkan. Yang tidak boleh adalah mengubahnya menjadi "80% pelanggan ingin kemasan baru". Pakai percakapan untuk menyusun pertanyaan, lalu pakai sampel yang dirancang baik untuk mengukur seberapa umum jawabannya.

Terakhir, ada pertanyaan yang tidak bisa dijawab dengan sampel dari masa kini, misalnya apakah produk yang belum ada akan laku tahun depan. Estimasi hanya berbicara tentang populasi yang bisa diamati. Di luar itu kamu membutuhkan uji coba, eksperimen (bab 6), peramalan (bab 8), dan keberanian mengambil keputusan yang bisa dikoreksi.

## 4.12 Latihan Terbimbing

### Rencana pemeriksaan cacat selama sebulan

Berikut satu contoh utuh dari pertanyaan sampai keputusan (fiktif, angka ilustrasi terpisah).

**Pertanyaan.** Dina ingin tahu tingkat cacat bulan ini untuk memutuskan apakah perlu memperbaiki cara tuang. Ia dan Pak Hasan sepakat lebih dulu: kalau cacat di atas sekitar 3%, perbaikan layak dicoba.

**Definisi.** Cacat berarti retak, berlubang di permukaan, sumbu tidak di tengah, atau warna belang yang terlihat dari jarak satu lengan. Disiapkan satu contoh fisik untuk tiap jenis, supaya pemeriksa tidak menilai dengan perasaan masing-masing.

**Ukuran sampel.** Perkiraan awal p sekitar 5%, margin yang diinginkan ± 2,5%:

```
n = 1,96^2 x 0,05 x 0,95 / 0,025^2 = 292
```

Ada 24 hari produksi, jadi diperiksa 13 batang per hari, total 312. Pembulatan ke atas memberi sedikit cadangan.

**Cara memilih.** Setiap hari, nomor rak dan posisi batang diundi dengan angka acak sebelum produksi selesai. Pemeriksa tidak memilih sendiri. Dengan mengambil tiap hari, semua minggu dan kondisi cuaca ikut terwakili.

**Hasil.** Ditemukan 19 cacat dari 312.

```
p̂ = 19 / 312 = 6,1%
SE = 1,35%
Interval 95% = sekitar 3,4% sampai 8,7%
```

**Keputusan.** Seluruh interval berada di atas 3%, jadi perbaikan layak dicoba. Perhatikan bahwa Dina tidak perlu tahu apakah angkanya 4% atau 8% untuk memutuskan itu. Data cukup untuk keputusan ini walaupun belum presisi.

**Keterbatasan yang ditulis.** Hanya satu bulan, satu musim. Batang yang pecah saat dilepas dari cetakan dan langsung dilebur ulang tidak masuk rak, sehingga tidak ikut diundi. Ini survivorship bias di bengkel sendiri, dan tingkat cacat sebenarnya kemungkinan lebih tinggi. Bulan berikutnya, lebur ulang dicatat terpisah.

**Yang tidak boleh disimpulkan.** Dari rencana ini belum bisa ditetapkan bahwa hari tertentu lebih buruk. Tiap hari hanya 13 batang, sehingga beda 0 cacat dan 2 cacat antarhari sangat mungkin kebetulan. Menilai karyawan berdasarkan angka harian seperti itu tidak adil dan akan membuat pencatatan berikutnya tidak jujur.

## 4.13 Studi Kasus

### Kasus 1: Survei lilin aromaterapi (fiktif, angka ilustrasi)

Dina ingin menambah lini lilin aromaterapi. Ia membuat survei di akun media sosial pribadinya. Ada 150 jawaban, dan 45 orang (30%) berkata "pasti beli". Interval 95% hitungan sederhana: 22,7% sampai 37,3%. Dina senang: pasar terlihat besar.

Claude sebagai dosen akan mengajukan pertanyaan berikut.

1. **Siapa populasinya?** Pembeli lilin yang dilayani Pelita Jaya, atau calon pembeli aromaterapi di kota besar?
2. **Siapa sampelnya?** Teman dan pengikut Dina, kemungkinan besar seusianya, dan cenderung ingin mendukung.
3. **Apa yang diukur?** Niat yang diucapkan, bukan pembelian.
4. **Apa arti intervalnya?** Hanya variasi acak seandainya sampel ini acak. Ternyata tidak, jadi interval itu memberi rasa presisi palsu.

Dina mengubah rencana. Ia membuat 100 batang percobaan, menawarkannya di tiga jenis tempat (dua toko langganan, satu bazar, dan pesanan daring) dengan harga sungguhan, lalu mencatat berapa yang melihat, membeli, dan membeli ulang. Sampelnya lebih kecil daripada survei dan tetap bukan acak sempurna, tetapi mengukur perilaku dengan uang sungguhan pada pembeli yang lebih relevan. Data 100 pembeli nyata bisa lebih berharga daripada 1.000 jawaban "mungkin".

### Kasus 2: Jajak pendapat yang besar dan salah

Kembali ke *Literary Digest* 1936. Pada pemilihan yang sama, George Gallup memakai sampel yang jauh lebih kecil dengan cara pengambilan yang berusaha mewakili berbagai kelompok pemilih, dan meramalkan Roosevelt menang dengan benar. Metode kuota Gallup sendiri kemudian juga terbukti punya kelemahan, terlihat pada pemilihan 1948. Dua pelajaran sekaligus: cara memilih sampel mengalahkan besarnya, dan metode yang berhasil sekali tidak otomatis selalu benar.

Pelajaran ini berlaku pada data besar masa kini. Jutaan baris log dari pengguna aplikasimu tetap hanya berbicara tentang pengguna aplikasimu, pada versi dan periode itu. Orang yang tidak pernah mengunduh atau berhenti di halaman pertama tidak bersuara, kecuali kamu sengaja mencatatnya.

### Kasus 3: Dasbor yang terlalu meyakinkan (fiktif, angka ilustrasi)

Dasbor Studio Kanvas menunjukkan "rata-rata waktu pakai 38 menit, dari 52.000 sesi". Tim menyimpulkan produk sangat lengket. Seorang anggota tim memeriksa data mentahnya. Dari 52.000 sesi, sebagian besar berasal dari 40 akun, termasuk akun uji coba tim sendiri. Sesi yang ditinggal terbuka semalaman ikut dihitung berjam-jam.

Setelah akun internal dibuang dan unit analisis diganti menjadi pengguna, gambarnya berubah: ada 310 pengguna, dan median waktu pakai per pengguna jauh di bawah rata-rata lama. Angka 52.000 memberi rasa pasti yang tidak pantas. Tim lalu menulis definisi "sesi aktif", mengecualikan akun internal secara otomatis, dan melaporkan median beserta jumlah pengguna. Tidak ada rumus statistik canggih di sini. Yang memperbaiki keadaan adalah pertanyaan "satu baris ini mewakili apa?".

### Kasus 4: Menanyai pelanggan yang sudah berhenti (fiktif, angka ilustrasi)

Sebuah usaha lilin punya 90 toko pelanggan. Dalam setahun, 25 di antaranya berhenti memesan. Pemilik mensurvei 65 toko yang masih aktif, dan hampir semuanya menyebut harga "wajar" serta pengiriman "baik". Kesimpulannya: tidak ada masalah.

Padahal jawaban tentang mengapa pelanggan pergi hanya ada pada 25 toko yang pergi. Karena jumlahnya kecil, tidak perlu sampel sama sekali: hubungi semuanya. Yang menghubungi sebaiknya bukan orang yang dulu melayani toko tersebut, supaya jawabannya lebih terus terang. Tanyakan kejadian, bukan penilaian: "pesanan terakhir ke mana, dan apa yang terjadi sebelum itu?".

Misalkan hanya 10 yang bersedia menjawab dan 6 menyebut keterlambatan menjelang hari raya. Jangan menulis "60% pelanggan hilang karena terlambat". Tulis "6 dari 10 yang menjawab, dari 25 yang berhenti". Angka itu cukup kuat untuk memicu perbaikan jadwal produksi, tetapi belum cukup untuk memastikan porsinya. Pada sampel sekecil ini, isi ceritanya sering lebih berguna daripada persentasenya.

## 4.14 Mendelegasikan Pengambilan Data

Di usaha kecil, yang mencatat biasanya bukan yang menganalisis. Kualitas perkiraanmu ditentukan di meja kerja orang lain, pada pukul empat sore, saat pesanan sedang menumpuk. Rancang pencatatan untuk keadaan itu.

**Jelaskan tujuannya.** Orang yang mengira data dipakai untuk mencari kesalahannya punya alasan kuat untuk memilih sampel yang bagus. Katakan dengan terang bahwa yang dinilai adalah prosesnya, lalu buktikan dengan tindakanmu saat angka buruk muncul pertama kali.

**Buat pilihan acaknya untuk mereka.** Jangan hanya meminta "ambil acak". Berikan daftar jadwal yang sudah diundi, misalnya "Senin: rak 3, baris 2; Selasa: rak 1, baris 5". Mengikuti daftar lebih mudah daripada menjadi acak.

**Kurangi isian.** Lima kolom yang selalu terisi lebih berharga daripada lima belas kolom yang bolong. Sediakan kolom "tidak diperiksa" beserta alasannya. Sel kosong yang tidak bisa dibedakan dari nol adalah sumber kesalahan yang sangat umum, dan nol yang sebenarnya berarti "lupa" akan membuat tingkat cacat tampak turun.

**Uji definisinya.** Minta dua orang memeriksa 20 batang yang sama secara terpisah. Kalau yang satu menemukan 1 cacat dan yang lain 5, masalahnya ada pada definisi dan contoh, belum pada lilinnya. Perbaiki dulu sebelum mengumpulkan data sebulan penuh.

**Periksa sesekali.** Lihat lembar catatan pada minggu pertama, bukan di akhir bulan. Angka yang terlalu rapi, misalnya berat yang selalu tepat 50,0 gram, sering berarti ditulis tanpa ditimbang. Tanyakan dengan baik: mungkin timbangannya terlalu kasar, atau tidak ada waktu untuk menimbang. Keduanya bisa diperbaiki.

Ketika laporan selesai, tunjukkan kepada orang yang mengumpulkan datanya apa yang diputuskan darinya. Catatan yang terlihat dipakai akan terus diisi. Catatan yang hilang ke laptop atasan biasanya berhenti pada bulan kedua.

## 4.15 Kesalahan Umum

- **Sampel besar dianggap pasti benar.** Ukuran tidak menghapus bias.
- **Mengambil yang mudah lalu menyebutnya acak.** Acak butuh mekanisme.
- **Menukar SD dan SE.** Yang satu tentang individu, yang lain tentang perkiraan.
- **Membaca interval rata-rata sebagai rentang individu.**
- **Melaporkan satu angka tanpa rentang dan tanpa n.**
- **Membandingkan dua angka yang intervalnya lebar seolah pasti berbeda.** Cara membandingkan yang benar ada di bab 5 dan 6. Dua interval yang tumpang tindih pun belum tentu berarti tidak ada beda.
- **Berhenti mengumpulkan data saat hasilnya sudah enak dilihat.** Tentukan n lebih dulu.
- **Membuang pencilan karena mengganggu.** Buang hanya kalau terbukti salah catat atau salah ukur, dan tulis alasannya.
- **Menganggap margin of error mencakup semua kesalahan.** Ia hanya mencakup kebetulan pengambilan sampel.
- **Mengubah definisi di tengah jalan.** Kalau arti "cacat" berubah minggu ketiga, data minggu pertama dan keempat tidak bisa dibandingkan.

## Rangkuman

- Kita memakai sampel untuk memperkirakan parameter populasi. Definisikan populasi lebih dulu.
- Sampel acak, berstrata, klaster, dan sistematis punya kekuatan dan risiko masing-masing. Sampel kemudahan tidak bisa digeneralisasi dengan aman.
- Sampling error mengecil dengan n lebih besar. Bias tidak.
- Standard error mengukur seberapa berayun perkiraanmu. Turun sebesar akar n.
- Central limit theorem membuat rata-rata sampel mendekati normal bila sampel cukup besar.
- Confidence interval = perkiraan ± angka kritis x SE. Rata-rata memakai t, proporsi besar memakai z, kejadian sedikit butuh cara lain.
- 95% menggambarkan keandalan metode, bukan sebaran individu.
- Tentukan ukuran sampel dari margin yang dibutuhkan keputusan.
- Populasi besar tidak menuntut sampel besar. Populasi kecil boleh dikoreksi.
- Interval prediksi (untuk satu pengamatan) jauh lebih lebar daripada confidence interval (untuk rata-rata).
- Pada data sistem, hitung unit independen, bukan baris.
- Laporkan perkiraan, interval, n, cara pengambilan, dan keterbatasan.

## Glosarium

| Istilah | Arti singkat |
|---|---|
| Population / sample | Seluruh sasaran kesimpulan / bagian yang diamati |
| Parameter / statistic | Angka di populasi / angka dari sampel |
| Point / interval estimate | Perkiraan satu angka / rentang |
| Sampling frame | Daftar tempat sampel diambil |
| Stratified sampling | Sampel acak per kelompok |
| Cluster sampling | Memilih gerombol alami secara acak |
| Bias | Penyimpangan sistematis |
| Sampling error | Selisih akibat kebetulan pemilihan |
| Survivorship bias | Hanya melihat yang lolos |
| Sampling distribution | Distribusi statistik dari semua sampel yang mungkin |
| Standard error | SD dari sampling distribution |
| Central limit theorem | Rata-rata sampel cenderung normal saat n besar |
| Confidence interval | Rentang perkiraan dengan tingkat keyakinan tertentu |
| Margin of error | Setengah lebar interval |
| Degrees of freedom | Banyaknya informasi bebas untuk memperkirakan sebaran |
| Finite population correction | Penyesuaian bila sampel porsi besar dari populasi |
| Prediction interval | Rentang untuk satu pengamatan berikutnya |
| Neyman allocation | Membagi sampel menurut porsi dan sebaran strata |
| Bootstrap | Sampling ulang dari data sendiri untuk menaksir ketidakpastian |
| Acak dengan pengembalian | Nilai yang sudah terambil bisa terambil lagi |

## Soal Latihan

### Bagian A: Konsep

1. Bedakan parameter dan statistik dengan contoh dari Studio Kanvas.
2. Mengapa menambah sampel tidak memperbaiki timbangan yang tidak dinolkan?
3. Beri contoh kapan sampel berstrata lebih baik daripada acak sederhana.
4. Jelaskan beda SD dan SE.
5. Apa arti yang tepat dari "interval keyakinan 95%"? Tulis satu tafsir yang salah dan perbaiki.
6. Sebuah vendor menyatakan "pelanggan kami rata-rata naik penjualan 40%". Sebutkan tiga bias yang mungkin.

### Bagian B: Hitungan

Semua angka ilustrasi.

1. Waktu produksi 25 batch: rata-rata 42 menit, s = 10 menit. Hitung SE dan interval 95% (t = 2,064).
2. Nilai 64 pesanan: rata-rata Rp 1.250 ribu, s = Rp 160 ribu. Hitung interval 95% (t = 1,998). Apa yang tidak dinyatakan interval ini?
3. Dari 150 invoice acak, 45 dibayar terlambat. Hitung interval 95% untuk proporsinya.
4. Berapa sampel untuk memperkirakan rata-rata dengan margin ± 0,2 bila σ = 1,2? Berapa untuk proporsi sekitar 10% dengan margin ± 5%?
5. Lima pengukuran lama nyala (jam): 8, 10, 9, 13, 10. Hitung rata-rata, s, SE, dan interval 95% (t = 2,776).

### Bagian C: Kasus

**C1. "Supplier baru."** Sebuah usaha lilin fiktif menerima 20 dus parafin dari supplier baru. Karyawan memeriksa dua dus teratas dan menemukan semuanya baik. Pemilik ingin menyimpulkan supplier ini bagus. Apa masalahnya, dan rancang pemeriksaan yang lebih baik.

**C2. "Rating aplikasi."** Studio Kanvas (fiktif) punya 600 pengguna. Pop-up rating muncul setelah pengguna berhasil menyelesaikan proyek, dan rata-ratanya 4,7 dari 5 dari 90 jawaban. Tim ingin memasang angka itu di halaman depan dan menyimpulkan produk sudah matang. Analisis biasnya, lalu rancang pengukuran yang lebih jujur.

## Tugas Lapangan: Satu Perkiraan yang Bisa Dipertanggungjawabkan

Alokasikan dua minggu.

### Langkah 1: Pilih satu pertanyaan yang memengaruhi keputusan

Contoh: berapa tingkat cacat lilin, berapa rata-rata nilai pesanan, atau berapa persen pengunjung halaman yang mendaftar. Tulis keputusan apa yang akan berubah.

### Langkah 2: Rancang sebelum mengambil data

| Butir | Isi |
|---|---|
| Populasi dan periode | |
| Sampling frame | |
| Cara memilih | |
| Definisi ukuran | |
| Margin yang dibutuhkan | |
| Ukuran sampel hasil hitungan | |
| Siapa mencatat | |
| Bias yang mungkin | |

Kalau belum ada data untuk memperkirakan σ atau p, lakukan uji coba kecil sekitar 20 pengamatan.

### Langkah 3: Kumpulkan

Ikuti rancangan. Catat setiap penyimpangan, misalnya batch terlewat atau pelanggan yang tidak menjawab.

### Langkah 4: Hitung dan laporkan

Satu halaman berisi perkiraan, interval, n, cara pengambilan, keterbatasan, dan keputusan pada ujung bawah serta atas interval.

### Langkah 5: Tanyakan yang tidak ada di data

Ceritakan hasilnya kepada orang yang paling dekat dengan proses, misalnya ayahmu. Apakah angkanya sesuai pengalaman mereka? Kalau tidak, salah satu dari keduanya perlu diperiksa, dan keduanya mungkin mengajarkan sesuatu. Kirim laporanmu kepada Claude sebagai dosen untuk didiskusikan. Samarkan data pelanggan.

## Bacaan Lanjutan

- David R. Anderson dkk., *Statistics for Business and Economics*. Bab tentang sampling dan estimasi interval.
- Charles Wheelan, *Naked Statistics*. Bab tentang central limit theorem, inferensi, dan polling.
- Darrell Huff, *How to Lie with Statistics*. Tipis dan tajam, tentang cara angka menyesatkan.

Di bab 5 kamu akan memakai standard error untuk menjawab pertanyaan lain: apakah perbedaan yang terlihat memang nyata, atau sekadar kebetulan?
