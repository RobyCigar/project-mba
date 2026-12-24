# Bab 6. Keuangan Masa Transisi

> AIM4 Transisi Perusahaan. Bab ini membahas cara menjaga kas selama perusahaan berpindah arah: proyeksi bulanan dan mingguan, skenario, titik pemicu, dan sumber dana. Semua angka adalah **ilustrasi terpisah**, dan Studio Kanvas adalah usaha fiktif. Hal yang menyangkut pajak, pinjaman, atau investasi bisa berubah: cek aturan dan syarat terbaru.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan mengapa kas biasanya turun dulu dalam sebuah transisi walaupun rencananya bagus.
2. Menghitung burn rate, runway, dan lantai kas.
3. Menyusun proyeksi kas 12 bulan yang memisahkan bisnis inti, biaya transisi, dan pendapatan baru.
4. Menyusun proyeksi kas 13 minggu untuk pengawasan jangka pendek.
5. Membangun skenario dasar, buruk, dan baik dari pendorong yang jelas, bukan dari persentase asal.
6. Menulis titik pemicu dan tindakan cadangan sebelum dibutuhkan.
7. Membandingkan sumber dana dari sisi biaya, risiko, dan kendali.

## Cara Belajar Bab Ini

Siapkan spreadsheet. Bangun ulang tabel di 6.4 dan 6.5 dengan rumus, jangan diketik angkanya saja. Setelah itu ubah satu asumsi dan lihat apa yang bergerak. Dasar laporan arus kas ada di C01, dan teknik spreadsheet ada di PRE3. Kalau bagian akrual dan kas masih kabur, ulangi dulu C01 Bab 1.

Bab 5 sudah menetapkan bagaimana eksperimen dibuka bertahap dan berapa batas ruginya. Bab ini menjawab pertanyaan berikutnya: apa yang terjadi pada kas **seluruh perusahaan** selama eksperimen itu berjalan.

## 6.1 Bentuk Kas dalam Transisi

Perusahaan yang stabil punya pola kas yang relatif dikenal. Transisi mengganggu pola itu dari tiga arah sekaligus.

1. **Pendapatan lama turun.** Jam tim dipakai membangun hal baru, sebagian klien pergi, atau layanan lama dihentikan.
2. **Pengeluaran naik.** Alat, biaya pemakaian model, freelancer, pelatihan, pemasaran produk baru.
3. **Pendapatan baru terlambat.** Produk berlangganan tumbuh pelan. Sepuluh pelanggan dengan biaya bulanan kecil belum sebanding dengan satu proyek besar.

Gabungan ketiganya membuat saldo kas turun dulu baru naik, sering disebut **kurva J** (J-curve). Masalahnya, tidak ada jaminan bagian naik dari huruf J itu muncul. Proyeksi yang jujur menunjukkan seberapa dalam lekukannya dan apa yang terjadi kalau lekukan itu lebih dalam daripada dugaan.

### Laba bukan kas

Studio Kanvas menagih proyek Rp 60.000.000 bulan ini, dibayar klien bulan depan. Di laporan laba rugi basis akrual, pendapatan bulan ini sudah ada. Di rekening, uangnya belum. Gaji tetap harus dibayar tanggal 25. Dalam transisi, kesenjangan waktu ini berbahaya karena perubahan pada penagihan baru terasa di kas satu atau dua bulan kemudian. Ketika kamu **melihat** masalah di rekening, sebabnya sudah terjadi beberapa minggu lalu.

### Mengapa tim sering terlambat sadar

- Bulan pertama transisi terasa baik, karena piutang proyek lama masih masuk.
- Biaya baru masuk bertahap, sehingga tidak ada satu momen mengejutkan.
- Pendapatan produk baru tumbuh, sehingga grafiknya "naik" walaupun totalnya turun.

Penangkalnya: lihat saldo kas **ke depan**, bukan hanya saldo hari ini.

## 6.2 Burn, Runway, dan Lantai Kas

Tiga istilah dasar:

- **Gross burn**: total uang keluar per bulan.
- **Net burn**: uang keluar dikurangi uang masuk, kalau hasilnya positif berarti kas berkurang.
- **Runway**: berapa bulan kas bertahan dengan net burn tertentu.

```
Runway = kas yang bisa dipakai / net burn per bulan
```

"Kas yang bisa dipakai" sebaiknya kas di atas lantai, bukan seluruh saldo. **Lantai kas** (cash floor) adalah saldo minimum yang tidak boleh ditembus, karena di bawahnya kamu tidak bisa membayar gaji atau menutup usaha dengan tertib.

Ilustrasi: kas Rp 150.000.000, lantai Rp 90.000.000, net burn rata-rata Rp 10.000.000 per bulan.

| Cara hitung | Kas dipakai | Runway |
|---|---|---|
| Sampai nol | Rp 150.000.000 | 15 bulan |
| Sampai lantai | Rp 60.000.000 | 6 bulan |

Dua angka yang sangat berbeda. Orang yang berkata "kita punya 15 bulan" sedang menghitung sampai titik di mana tidak ada uang untuk gaji terakhir, utang ke supplier, atau kewajiban lain.

### Menentukan tinggi lantai

Pertimbangkan:

- Pengeluaran wajib per bulan (gaji, sewa, langganan penting, cicilan).
- Konsentrasi klien: kalau satu klien menyumbang porsi besar, lantai lebih tinggi.
- Lamanya mendapat klien pengganti.
- Kewajiban yang jatuh tempo tidak bulanan: tunjangan hari raya, pajak, perpanjangan lisensi. Cek aturan terbaru untuk kewajiban terhadap karyawan dan pajak.
- Uang muka klien yang belum dikerjakan. Itu uang di rekening, tetapi masih utang pekerjaan.

Untuk contoh bab ini lantainya Rp 90.000.000, sama dengan Bab 5.

### Net burn tidak tetap

Rata-rata net burn menyembunyikan bentuk. Dalam transisi, bulan 1 bisa masih untung, bulan 6 rugi besar, bulan 11 hampir impas. Karena itu runway satu angka hanya perkiraan kasar. Yang dibutuhkan adalah proyeksi bulan demi bulan.

## 6.3 Tiga Lapis Proyeksi

Buat tiga lapis yang dipisah, baru dijumlahkan.

| Lapis | Isi | Mengapa dipisah |
|---|---|---|
| Inti | Pendapatan jasa lama, biaya tetap, gaji | Menunjukkan apakah mesin kas masih sehat |
| Transisi | Biaya eksperimen, alat, freelancer, pelatihan | Menunjukkan taruhan tambahan dan bisa dihentikan |
| Baru | Pendapatan dan biaya produk baru | Bagian paling tidak pasti, harus bisa diubah sendiri |

Kalau ketiganya dicampur, kamu tidak bisa menjawab pertanyaan penting: "Kalau produk baru nol, apakah kita masih selamat?" atau "Kalau eksperimen dihentikan hari ini, seberapa cepat kas pulih?"

### Pendorong, bukan angka tebakan

**Pendorong** (driver) adalah angka operasional yang menghasilkan angka uang. Tulis pendorongnya, lalu hitung uangnya dengan rumus.

```
Penagihan jasa   = jam tertagih x tarif rata-rata
Pendapatan produk = jumlah pelanggan aktif x harga per bulan
Pelanggan bulan ini = pelanggan bulan lalu + baru - berhenti
Biaya pemakaian  = percakapan x biaya per percakapan
```

Biaya per percakapan untuk model AI sangat tergantung penyedia, model, dan panjang teks. Harganya bisa berubah cepat: **cek yang terbaru**, dan sediakan bantalan.

Keuntungan memakai pendorong: ketika kenyataan berbeda, kamu tahu **mana** yang meleset. "Pendapatan produk kurang Rp 5.000.000" tidak membantu. "Pelanggan baru 1, bukan 3, dan yang berhenti 1" membantu.

### Asumsi dengan sumber

Buat satu lembar asumsi:

| Asumsi | Nilai | Sumber | Keyakinan |
|---|---|---|---|
| Waktu bayar klien | 1 bulan setelah tagih | Catatan 12 bulan terakhir | Tinggi |
| Penagihan jasa bulan 4 sampai 6 | Rp 45.000.000 | Jam yang tersisa setelah eksperimen | Sedang |
| Pendapatan produk bulan 12 | Rp 28.000.000 | Hasil uji coba dan target penjualan | Rendah |

Kolom keyakinan menunjukkan di mana skenario harus menekan.

### Menata spreadsheet

Susunan yang tahan diubah memakai tiga lembar terpisah:

1. **Asumsi**: semua angka yang bisa berubah, satu sel untuk satu angka, dengan sumber dan tanggal.
2. **Perhitungan**: satu kolom per bulan, semua rumus merujuk ke lembar Asumsi.
3. **Ringkasan**: saldo akhir per bulan, saldo terendah, bulan terjadinya, dan jarak ke lantai.

Rumus kas per kolom:

```
Kas akhir bulan t = Kas akhir bulan t-1 + Penerimaan t - Pengeluaran t
Penerimaan jasa t = Penagihan t-1 x porsi dibayar sebulan
Jarak ke lantai t = Kas akhir t - Lantai kas
```

Dua pemeriksaan yang wajib ada. Pertama, kas awal ditambah total penerimaan dikurangi total pengeluaran harus sama dengan kas akhir tahun. Kedua, saldo bulan yang sudah lewat harus sama dengan mutasi rekening. Kalau tidak sama, cari sebabnya sebelum memakai angka ke depan.

Simpan salinan bertanggal setiap kali asumsi diubah. Tiga bulan kemudian kamu akan ingin tahu apa yang dulu kamu percayai.

## 6.4 Proyeksi Dasar: Tanpa Transisi

Mulai dari garis pembanding. Studio Kanvas: kas awal Rp 150.000.000, piutang awal Rp 60.000.000 (diterima bulan 1), penagihan Rp 60.000.000 per bulan, dibayar sebulan kemudian, dan pengeluaran rutin Rp 50.000.000 per bulan (gaji, operasional, dan biaya langsung proyek). Angka pengeluaran di sini memasukkan biaya langsung proyek, sehingga berbeda dari angka pengeluaran rutin di Bab 5 yang hanya dipakai untuk menentukan lantai.

```
Kas akhir = kas awal + penerimaan - pengeluaran
```

Setiap bulan: Rp 60.000.000 masuk, Rp 50.000.000 keluar, selisih Rp 10.000.000. Dalam 12 bulan kas naik dari Rp 150.000.000 menjadi Rp 270.000.000.

Garis ini penting karena biaya sebenarnya dari transisi adalah **selisih antara proyeksi transisi dan proyeksi tanpa transisi**, bukan hanya pengeluaran yang berlabel "eksperimen".

Tentu garis dasar juga sebuah asumsi. Kalau alasanmu berubah adalah pasar jasa yang menyusut (Bab 1), garis dasar yang datar terlalu optimis. Buat garis dasar yang menurun, dan bandingkan dengan itu.

## 6.5 Proyeksi Transisi 12 Bulan

Rencana Studio Kanvas:

- Penagihan jasa turun karena jam dialihkan: Rp 54.000.000 (bulan 1 sampai 3), Rp 45.000.000 (bulan 4 sampai 6), Rp 40.000.000 (bulan 7 sampai 12). Dibayar sebulan kemudian.
- Biaya transisi tunai: Rp 5.000.000 per bulan (bulan 1 sampai 3), Rp 12.000.000 per bulan (bulan 4 sampai 12).
- Pendapatan produk, diterima di bulan yang sama: mulai bulan 5 dan tumbuh.
- Pengeluaran rutin tetap Rp 50.000.000.

Angka dalam juta rupiah:

| Bulan | Kas awal | Terima jasa | Terima produk | Rutin | Transisi | Arus bersih | Kas akhir |
|---|---|---|---|---|---|---|---|
| 1 | 150 | 60 | 0 | 50 | 5 | 5 | 155 |
| 2 | 155 | 54 | 0 | 50 | 5 | -1 | 154 |
| 3 | 154 | 54 | 0 | 50 | 5 | -1 | 153 |
| 4 | 153 | 54 | 0 | 50 | 12 | -8 | 145 |
| 5 | 145 | 45 | 3 | 50 | 12 | -14 | 131 |
| 6 | 131 | 45 | 6 | 50 | 12 | -11 | 120 |
| 7 | 120 | 45 | 9 | 50 | 12 | -8 | 112 |
| 8 | 112 | 40 | 12 | 50 | 12 | -10 | 102 |
| 9 | 102 | 40 | 16 | 50 | 12 | -6 | 96 |
| 10 | 96 | 40 | 20 | 50 | 12 | -2 | 94 |
| 11 | 94 | 40 | 24 | 50 | 12 | 2 | 96 |
| 12 | 96 | 40 | 28 | 50 | 12 | 6 | 102 |

### Cara membacanya

- **Titik terendah** (trough) ada di akhir bulan 10: Rp 94.000.000, hanya Rp 4.000.000 di atas lantai.
- **Arus bersih baru positif** di bulan 11.
- **Kas akhir tahun** Rp 102.000.000, dibandingkan Rp 270.000.000 tanpa transisi. Selisih Rp 168.000.000 adalah harga transisi tahun pertama dalam bentuk kas.
- Bulan 1 terlihat baik (+5) karena piutang lama. Penurunan penagihan baru terasa di bulan 2.

Selisih Rp 168.000.000 jauh lebih besar daripada biaya berlabel transisi (Rp 123.000.000). Sisanya berasal dari pendapatan jasa yang dikorbankan, dikurangi pendapatan produk. Inilah yang terlewat kalau hanya menghitung "anggaran proyek baru".

Perhatikan juga bahwa biaya transisi di sini lebih besar daripada batas rugi eksperimen Rp 50.000.000 di Bab 5. Keduanya berbeda hal. Batas rugi Bab 5 berlaku untuk tahap pembuktian satu produk. Proyeksi 12 bulan ini memasukkan pembangunan setelah gerbang dilewati. Karena itu, angka Rp 12.000.000 per bulan **hanya boleh dibuka kalau gerbang yang relevan lolos**. Proyeksi adalah rencana bersyarat, bukan izin belanja.

### Apakah rencana ini aman?

Di atas kertas, lantai tidak tertembus. Tetapi bantalan Rp 4.000.000 lebih kecil daripada satu klien yang telat bayar. Rencana yang hanya aman kalau semua asumsi tepat bukan rencana yang aman. Kita perlu skenario.

### Ekonomi produk baru: berapa pelanggan yang dibutuhkan

Baris pendapatan produk di tabel tadi harus bisa dijelaskan dengan jumlah pelanggan. Ilustrasi: harga Rp 500.000 per toko per bulan, biaya yang naik mengikuti pelanggan (pemakaian model, kanal pesan, dan dukungan) Rp 200.000 per toko per bulan. Selisihnya disebut **margin kontribusi** (contribution margin), sudah kamu temui di C02.

```
Margin kontribusi = 500.000 - 200.000 = Rp 300.000 per toko per bulan
```

Pendapatan Rp 28.000.000 di bulan 12 berarti 56 toko aktif. Bandingkan dengan rencana perolehan: dari bulan 5 sampai 12 ada delapan bulan, sehingga rata-rata harus bertambah bersih 7 toko per bulan. Kalau ada yang berhenti, perolehan kotor harus lebih tinggi. Untuk tim tiga orang, tanyakan siapa yang menjual dan memasang 7 toko lebih setiap bulan.

Hitungan ini juga membongkar hal yang tersembunyi di tabel 6.5. Biaya Rp 200.000 per toko tidak ditulis sebagai baris sendiri. Untuk 56 toko, nilainya Rp 11.200.000 per bulan. Di tabel, ia dianggap sudah tercakup dalam biaya transisi Rp 12.000.000, sehingga sisa untuk hal lain hampir tidak ada. Ini tanda bahwa proyeksi perlu baris biaya pelayanan tersendiri. Kalau biaya itu ternyata tambahan penuh, totalnya 40 persen dari pendapatan produk Rp 118.000.000, yaitu Rp 47.200.000. Kas akhir tahun menjadi sekitar Rp 54.800.000, jauh di bawah lantai. Satu baris yang terlewat mengubah kesimpulan seluruh rencana.

Total margin yang dibutuhkan untuk mengganti pendapatan jasa yang hilang juga layak dihitung. Penagihan jasa turun Rp 20.000.000 per bulan, dari 60 menjadi 40. Dengan margin Rp 300.000 per toko, dibutuhkan sekitar 67 toko hanya untuk menggantinya, dengan anggapan biaya jasa tidak ikut turun.

Kebiasaan yang baik: setiap kali menulis pendapatan di proyeksi, tulis juga biaya yang ikut lahir bersamanya.

## 6.6 Proyeksi 13 Minggu

Proyeksi bulanan bisa menyembunyikan lubang di tengah bulan. **Proyeksi kas 13 minggu** (13-week cash flow) mencakup satu kuartal dengan rincian mingguan. Ia dibuat dengan **metode langsung**: mencatat penerimaan dan pembayaran nyata, per nama dan tanggal, bukan menurunkannya dari laba.

Contoh empat minggu pertama sebuah bulan (juta rupiah), saat penagihan mulai turun:

| Pos | M1 | M2 | M3 | M4 |
|---|---|---|---|---|
| Kas awal | 112 | 109 | 119 | 140 |
| Terima klien A | 0 | 15 | 0 | 0 |
| Terima klien B | 0 | 0 | 25 | 0 |
| Terima produk | 2 | 3 | 4 | 3 |
| Gaji | 0 | 0 | 0 | 36 |
| Operasional dan biaya proyek | 3 | 4 | 4 | 3 |
| Transisi | 2 | 4 | 4 | 2 |
| Kas akhir | 109 | 119 | 140 | 102 |

Total sebulan cocok dengan bulan 8 pada tabel 6.5: kas awal 112, penerimaan jasa 40, produk 12, pengeluaran rutin 50, transisi 12, kas akhir 102. Angka bulanan terlihat aman, tetapi hari gaji adalah titik paling rawan. Kalau klien B telat dua minggu, saldo minggu keempat menjadi Rp 77.000.000, jauh di bawah lantai. Pembagian per minggu dan per klien adalah ilustrasi.

### Cara mengisinya

1. Daftar semua piutang dengan nama, jumlah, dan tanggal perkiraan bayar yang realistis, bukan tanggal jatuh tempo.
2. Daftar semua pembayaran pasti: gaji, sewa, langganan, cicilan, pajak (cek tanggal dan aturan terbaru).
3. Tambahkan perkiraan yang belum pasti, tandai.
4. Setiap minggu, ganti angka minggu lalu dengan realisasi, geser satu minggu ke depan.
5. Catat selisih terbesar dan sebabnya.

Latihan ini hanya butuh sekitar 30 menit seminggu untuk tim kecil, dan sering menjadi alat pertama yang menunjukkan masalah.

## 6.7 Skenario

**Skenario** adalah cerita yang konsisten tentang apa yang terjadi, lalu diterjemahkan ke pendorong. "Pendapatan turun 20 persen" bukan skenario. "Klien terbesar berhenti di bulan 6 dan peluncuran produk mundur tiga bulan" adalah skenario.

### Tiga skenario Studio Kanvas

| Pendorong | Dasar | Buruk | Baik |
|---|---|---|---|
| Penagihan jasa | Sesuai 6.5 | Turun Rp 15.000.000 per bulan mulai bulan 6 (klien besar berhenti) | Sesuai 6.5 |
| Pendapatan produk | Mulai bulan 5 | Mulai bulan 8, jauh lebih kecil (1,5; 3; 4,5; 6; 8 juta) | 30 persen lebih tinggi |
| Biaya transisi | Sesuai 6.5 | Tetap (belum ada tindakan) | Sesuai 6.5 |

Hasilnya:

| Skenario | Kas terendah | Kas akhir bulan 12 | Lantai tertembus |
|---|---|---|---|
| Dasar | Rp 94.000.000 (bulan 10) | Rp 102.000.000 | Tidak |
| Baik | sekitar Rp 109.800.000 (bulan 9) | sekitar Rp 137.400.000 | Tidak |
| Buruk tanpa tindakan | minus Rp 83.000.000 (bulan 12) | minus Rp 83.000.000 | Ya, sejak bulan 7 |

Skenario buruk bukan sekadar "agak kurang baik". Kas habis pada bulan 10. Kejadian yang dipakai (satu klien pergi dan peluncuran mundur) sama sekali tidak aneh.

### Mengapa skenario buruk harus sengaja tidak nyaman

Orang cenderung membuat skenario buruk yang sopan: semuanya turun 10 persen. Skenario yang berguna menjawab "apa yang paling mungkin membunuh rencana ini?" Untuk perusahaan jasa kecil, jawabannya biasanya gabungan: kehilangan klien, keterlambatan produk, dan keterlambatan pembayaran.

### Skenario baik juga perlu

Pertumbuhan cepat bisa menguras kas: perlu dukungan tambahan, biaya pemakaian naik, pelanggan minta disesuaikan. Di skenario baik, periksa apakah kapasitas jam cukup, bukan hanya apakah uang cukup.

### Uji satu pendorong

Selain skenario, gerakkan satu pendorong sendirian untuk melihat mana yang paling berpengaruh (sensitivity). Contoh: kalau klien membayar dua bulan, bukan satu, kas turun sebesar satu bulan penagihan tambahan, sekitar Rp 40.000.000 sampai Rp 60.000.000, dan lantai langsung tertembus. Satu perubahan kebiasaan bayar klien bisa lebih berbahaya daripada produk yang terlambat.

### Memberi bobot, dengan hati-hati

Kadang orang mengalikan tiap skenario dengan peluang lalu menjumlahkan. Misalnya 50 persen dasar, 30 persen buruk, 20 persen baik. Angka rata-rata itu bisa berguna untuk membandingkan rencana, tetapi berbahaya untuk urusan kas. Perusahaan tidak mengalami rata-rata. Ia mengalami satu jalur, dan kalau jalur buruk yang terjadi, rata-rata yang positif tidak membayar gaji. Untuk kelangsungan hidup, pakai pertanyaan "apakah kami selamat di skenario buruk dengan tindakan yang sudah disiapkan?"

### Mencari batas patah

Cara lain yang tajam: cari nilai pendorong yang membuat rencana tepat menyentuh lantai. Dalam rencana dasar, bantalan pada titik terendah hanya Rp 4.000.000. Artinya total kekurangan penerimaan lebih dari Rp 4.000.000 sampai bulan 10 sudah cukup untuk menembus lantai. Pendapatan produk kumulatif sampai bulan 10 adalah Rp 66.000.000, sehingga meleset sekitar 6 persen saja sudah terlalu banyak. Kalimat seperti ini jauh lebih mudah dipahami tim daripada tabel skenario.

## 6.8 Titik Pemicu

**Titik pemicu** (trigger) adalah kondisi terukur yang, kalau terjadi, otomatis menjalankan tindakan yang sudah disepakati. Tanpanya, setiap kabar buruk memicu perdebatan baru, dan minggu-minggu terbuang.

| Pemicu | Tindakan | Penanggung jawab |
|---|---|---|
| Proyeksi 13 minggu menunjukkan saldo di bawah Rp 100.000.000 | Rapat dalam 3 hari, tunda belanja transisi yang belum mengikat | Raka |
| Klien dengan porsi lebih dari seperlima penagihan memberi tanda berhenti | Jalankan paket tindakan A hari itu juga | Raka |
| Pendapatan produk di bawah separuh rencana dua bulan berturut-turut | Tahan tahap berikutnya, kembali ke gerbang | Sinta |
| Piutang lewat jatuh tempo lebih dari 30 hari melewati Rp 20.000.000 | Tagih, hentikan pekerjaan sesuai kontrak | Sinta |

Pemicu dipasang **di atas** lantai. Pemicu yang sama dengan lantai terlambat, karena tindakan butuh waktu untuk terasa di kas. Jarak Rp 10.000.000 dalam contoh bisa jadi masih terlalu dekat untuk guncangan besar. Pemicu berbasis kejadian (klien memberi tanda) lebih cepat daripada pemicu berbasis saldo.

## 6.9 Tindakan Cadangan

Setiap tindakan cadangan punya tiga sifat: besarnya, kapan terasa di kas, dan kerusakan yang ditimbulkan.

| Tindakan | Besar (ilustrasi) | Terasa dalam | Kerusakan |
|---|---|---|---|
| Hentikan belanja transisi yang tidak mengikat | Sampai Rp 10.000.000 per bulan | 0 sampai 1 bulan | Produk melambat |
| Kembalikan jam ke proyek klien | Penagihan naik sampai Rp 18.000.000 per bulan | 1 sampai 2 bulan | Perlu ada proyek |
| Minta uang muka 30 persen pada proyek baru | Mempercepat penerimaan sekali | 0 sampai 1 bulan | Sebagian calon keberatan |
| Tagih piutang lama | Tergantung saldo | 0 sampai 1 bulan | Perlu cara yang sopan |
| Negosiasi biaya tetap | Sampai Rp 6.000.000 per bulan | 1 sampai 3 bulan | Kenyamanan kerja |
| Kurangi jam atau gaji sementara | Besar | 1 bulan atau lebih | Moral dan kepercayaan; ada aturan ketenagakerjaan, cek aturan terbaru |

Urutkan dari yang paling ringan kerusakannya dan paling cepat terasa. Jangan menunggu bisa memakai semua sekaligus.

### Menerapkan pada skenario buruk

Studio Kanvas mengetahui klien besar berhenti, dan pada akhir bulan 6 kasnya Rp 111.000.000. Paket tindakan A, mulai bulan 7:

- Biaya transisi turun dari Rp 12.000.000 menjadi Rp 2.000.000 (produk dipelihara, tidak diperluas).
- Jam dialihkan ke proyek klien, sehingga penagihan naik ke Rp 48.000.000 mulai bulan 8.
- Biaya tetap dinegosiasi menjadi Rp 44.000.000 mulai bulan 8.
- Uang muka 30 persen diminta pada penagihan mulai bulan 8.
- Pendapatan produk tertahan di Rp 3.000.000 per bulan dari bulan 9.

| Bulan | Kas awal | Terima jasa | Terima produk | Tetap | Transisi | Kas akhir |
|---|---|---|---|---|---|---|
| 7 | 111,0 | 30,0 | 0,0 | 50 | 2 | 89,0 |
| 8 | 89,0 | 44,4 | 1,5 | 44 | 2 | 88,9 |
| 9 | 88,9 | 48,0 | 3,0 | 44 | 2 | 93,9 |
| 10 | 93,9 | 48,0 | 3,0 | 44 | 2 | 98,9 |
| 11 | 98,9 | 48,0 | 3,0 | 44 | 2 | 103,9 |
| 12 | 103,9 | 48,0 | 3,0 | 44 | 2 | 108,9 |

Penerimaan jasa bulan 8 sebesar Rp 44.400.000 adalah pelunasan tagihan bulan 7 (Rp 30.000.000) ditambah uang muka 30 persen dari Rp 48.000.000 (Rp 14.400.000).

Hasilnya jauh lebih baik daripada minus Rp 83.000.000, tetapi **lantai tetap tertembus sedikit** pada bulan 7 dan 8 (Rp 89.000.000 dan Rp 88.900.000). Ada tiga pelajaran:

1. Penurunan penagihan di bulan 6 sudah tidak bisa dicegah saat tindakan dimulai. Tindakan butuh waktu.
2. Jam tim harus bisa benar-benar terjual. Mengembalikan jam ke jasa tidak menciptakan proyek. Pipa penjualan jasa jangan dimatikan selama transisi.
3. Untuk menutup celah, siapkan fasilitas dana cadangan **sebelum** dibutuhkan, atau pasang pemicu lebih awal.

Tanpa uang muka, kas terendah paket yang sama turun ke Rp 74.500.000 pada bulan 8. Uang muka terlihat kecil, tetapi waktunya sangat berharga. Ingat bahwa uang muka adalah kewajiban mengerjakan, bukan laba.

## 6.10 Sumber Dana

Kalau proyeksi menunjukkan kekurangan, cari dana **saat masih sehat**. Pemberi dana menilai lebih longgar ketika kamu belum terdesak.

| Sumber | Biaya | Risiko utama | Kendali | Catatan |
|---|---|---|---|---|
| Kas hasil usaha | Biaya peluang | Mengikis cadangan | Penuh | Paling sederhana |
| Uang muka dan retainer klien | Diskon bila ada | Kewajiban kerja | Penuh | Sumber paling dekat bagi jasa |
| Pra-penjualan produk | Diskon | Janji tidak terpenuhi | Penuh | Siapkan pengembalian |
| Pinjaman pemilik atau keluarga | Kesepakatan | Hubungan rusak | Penuh bila berupa pinjaman | Tulis perjanjian |
| Pinjaman lembaga keuangan | Bunga dan biaya | Cicilan tetap | Penuh, ada syarat | Cek syarat terbaru |
| Investor ekuitas | Sebagian kepemilikan | Target dan hak investor | Berkurang | Lama didapat |
| Hibah atau program | Waktu pengajuan | Syarat penggunaan | Sebagian | Cek yang terbaru |

### Menghitung biaya pinjaman

Ilustrasi: pinjaman Rp 60.000.000, bunga 1,5 persen per bulan atas sisa pokok, cicilan tetap 12 bulan. Ini angka latihan, bukan tawaran pasar mana pun.

```
Cicilan = P x i / (1 - (1 + i)^-n)
P = 60.000.000, i = 1,5%, n = 12
Cicilan = sekitar Rp 5.501.000 per bulan
Total bunga = sekitar Rp 6.010.000
```

Bunganya terlihat terjangkau, tetapi cicilannya menambah pengeluaran tetap Rp 5.500.000 per bulan tepat saat pendapatan belum stabil. Pinjaman memindahkan masalah ke depan, dan hanya masuk akal kalau kamu punya alasan kuat bahwa arus kas akan membaik sebelum cicilan menekan. Perhatikan juga apakah bunga dihitung atas sisa pokok atau pokok awal (flat), karena biaya efektifnya sangat berbeda. Konsep nilai waktu uang ada di C03.

Fasilitas kredit yang disiapkan tetapi belum ditarik bisa menutup celah kecil seperti di 6.9, walaupun ketersediaan dan biayanya bergantung pada lembaga. **Cek syarat terbaru**.

### Investor ekuitas

Ekuitas tidak punya cicilan, tetapi mahal dalam bentuk lain. Ilustrasi: investor memberi Rp 300.000.000 untuk 20 persen. Ini berarti nilai perusahaan setelah investasi Rp 1.500.000.000 (300 dibagi 20 persen). Kalau perusahaan kelak bernilai Rp 5.000.000.000, bagian itu bernilai Rp 1.000.000.000 dari sisi pendiri. Selain itu ada hak suara, laporan, dan harapan pertumbuhan yang mungkin tidak cocok untuk studio kecil. Pendanaan usaha rintisan dibahas di ENT2. Perjanjian investasi perlu ahli hukum: cek aturan terbaru.

### Uang keluarga dan kas pabrik

Kalau sumber dana yang terbayang adalah kas Pabrik Lilin Pelita Jaya (fiktif) untuk Studio Kanvas, perlakukan seperti pinjaman antar dua usaha yang berbeda: ada persetujuan pemilik, jumlah, jadwal pengembalian, dan apa yang terjadi kalau tidak kembali. Cek dulu apakah kas pabrik sendiri aman, termasuk musim sepi dan pembelian bahan. Aspek hubungan dan tata kelola keluarga dibahas di FAM1. Perlakuan pajaknya: cek aturan terbaru.

### Urutan yang masuk akal untuk tim kecil

1. Perbaiki waktu kas: uang muka, penagihan, termin pembayaran.
2. Perkecil kebutuhan: tahapkan belanja, pakai gerbang.
3. Dana tanpa cicilan dan tanpa melepas kepemilikan: retainer, pra-penjualan, program.
4. Pinjaman, kalau arus kas pengembalian jelas.
5. Ekuitas, kalau peluangnya memang butuh skala dan kamu siap berbagi kendali.

### Memperbaiki waktu kas dari klien

Langkah termurah sering bukan mencari dana baru, melainkan menerima uang yang memang hakmu lebih cepat.

- **Termin per tahap**: tagih 30 persen di awal, 40 persen saat versi uji diserahkan, dan 30 persen saat selesai (angka contoh). Tiap tahap punya kriteria terima tertulis.
- **Tagih di hari yang sama** dengan penyerahan, jangan menunggu akhir bulan.
- **Ingatkan sebelum jatuh tempo**, bukan hanya sesudahnya.
- **Daftar umur piutang** (aging): kelompokkan tagihan yang belum jatuh tempo, lewat 1 sampai 30 hari, dan lebih dari 30 hari.

Aturan yang sama berlaku ke arah sebaliknya. Membayar pemasok atau freelancer lebih lambat memang menolong kas, tetapi menunda diam-diam merusak kepercayaan. Negosiasikan termin di awal, dan penuhi yang sudah disepakati. Ketentuan kontrak, denda, dan pajak atas tagihan berbeda-beda: cek aturan terbaru.

## 6.11 Ritme dan Laporan Kas

Proyeksi yang dibuat sekali lalu disimpan tidak melindungi siapa pun.

| Frekuensi | Kegiatan | Durasi |
|---|---|---|
| Mingguan | Perbarui proyeksi 13 minggu, cek piutang | 30 menit |
| Bulanan | Bandingkan rencana dengan realisasi per pendorong, perbarui skenario | 60 sampai 90 menit |
| Per gerbang | Putuskan pembukaan atau penahanan belanja transisi | Sesuai Bab 5 |

Satu halaman laporan bulanan cukup:

1. Saldo kas, saldo terendah 13 minggu ke depan, dan tanggalnya.
2. Jarak ke lantai.
3. Penagihan jasa: rencana, nyata, sebab selisih.
4. Pelanggan produk: baru, berhenti, aktif.
5. Belanja transisi terhadap anggaran.
6. Pemicu yang menyala.
7. Keputusan yang diminta.

Bagikan kepada tim secara jujur dengan tingkat rincian yang sesuai. Orang yang tahu bahwa kas menipis akan bertindak lebih berguna daripada orang yang menebak-nebak dari raut muka pemimpinnya.

### Pajak dan kewajiban

Pengalihan jenis usaha bisa mengubah perlakuan pajak, perizinan, dan kewajiban terhadap data atau karyawan. Jangan mengandalkan ingatan atau contoh dari bab ini. **Cek aturan terbaru** dan tanyakan konsultan pajak, lalu masukkan perkiraan jatuh temponya ke proyeksi 13 minggu.

## 6.12 Contoh Membaca Selisih Bulanan

Misalkan akhir bulan 5 sudah lewat. Sinta menyusun perbandingan (juta rupiah):

| Pos | Rencana | Nyata | Selisih |
|---|---|---|---|
| Terima jasa | 45 | 37 | -8 |
| Terima produk | 3 | 1 | -2 |
| Rutin | 50 | 52 | -2 |
| Transisi | 12 | 10 | +2 |
| Arus bersih | -14 | -24 | -10 |
| Kas akhir | 131 | 121 | -10 |

Di kolom selisih, tanda minus berarti memperburuk kas. Sekarang cari sebab per pendorong, bukan hanya jumlahnya.

- **Jasa -8**: satu klien menunda pembayaran. Ini soal waktu atau soal kemampuan bayar? Kalau uangnya masuk bulan depan, dampaknya sementara. Tetap saja, saldo terendah ke depan ikut turun selama uang belum masuk.
- **Produk -2**: hanya 2 toko aktif, rencana 6. Ini bukan soal waktu. Perolehan pelanggan lebih lambat daripada asumsi, dan semua bulan sesudahnya ikut terdampak.
- **Rutin -2**: biaya perpanjangan alat yang lupa dicatat. Tambahkan ke kalender kewajiban.
- **Transisi +2**: kelihatannya hemat. Periksa apakah karena pekerjaan tertunda, bukan karena efisien.

Kalau selisih produk diteruskan ke depan, bantalan Rp 4.000.000 pada bulan 10 sudah hilang, ditambah selisih lain. Saldo bulan 5 masih Rp 121.000.000, di atas pemicu Rp 100.000.000, sehingga pemicu saldo belum menyala. Tetapi proyeksi ke depan sudah menunjukkan lantai akan tertembus. Karena itu pemicu ditulis terhadap **saldo terendah yang diproyeksikan**, bukan saldo hari ini. Keputusan yang wajar di rapat ini: tahan kenaikan belanja transisi yang belum mengikat, tagih klien yang menunda, dan perbarui asumsi produk dengan angka nyata.

Jangan memperbaiki proyeksi dengan menaikkan angka bulan-bulan berikutnya supaya total tahunan tetap sama. "Nanti terkejar" hanya boleh ditulis kalau ada pendorong yang menjelaskannya.

## 6.13 Kalau Proyeksinya Menunjukkan Jalan Buntu

Kadang, setelah semua tindakan cadangan dimasukkan, skenario buruk tetap habis. Itu bukan kegagalan spreadsheet. Itu informasi, dan lebih baik datang sekarang. Pilihannya:

1. **Perlambat transisi.** Pakai porsi jam lebih kecil dan terima bahwa produk selesai lebih lama.
2. **Persempit.** Satu segmen pelanggan, satu fitur, satu kanal. Biaya dan jam turun.
3. **Biayai lebih dulu.** Cari proyek jasa atau retainer yang menutup celah sebelum belanja transisi dibuka.
4. **Cari mitra.** Pihak lain menanggung sebagian biaya atau penjualan, dengan pembagian hasil yang tertulis.
5. **Tunda atau batalkan.** Sah, asalkan biaya menunggu dari Bab 1 juga dihitung dan ditulis.

Ada satu situasi yang perlu disiapkan walaupun tidak enak: usaha tidak sanggup membayar kewajibannya. Tentukan titik ketika kamu berhenti menerima uang muka baru untuk pekerjaan yang mungkin tidak bisa diselesaikan, dan cari nasihat ahli sebelum titik itu. Menutup atau mengecilkan usaha punya aturan terhadap karyawan, klien, dan kreditor. **Cek aturan terbaru**.

Keputusan memperlambat bukan tanda pemimpin ragu. Perusahaan yang masih punya kas enam bulan lagi masih bisa belajar dan memilih. Perusahaan yang kasnya habis tidak punya pilihan apa pun, sebagus apa pun arah barunya.

## Studi Kasus: Dua Rencana, Satu Kas

Semua angka ilustrasi terpisah.

Raka mengajukan versi agresif: rekrut satu pengembang tetap mulai bulan 4 dengan biaya Rp 10.000.000 per bulan, di atas rencana 6.5. Alasannya, produk akan lebih cepat selesai dan pendapatan produk bisa lebih tinggi.

Sinta menghitung dampaknya pada proyeksi dasar. Tambahan sembilan bulan (bulan 4 sampai 12) adalah Rp 90.000.000. Kas akhir bulan 10 menjadi Rp 94.000.000 dikurangi 7 bulan x Rp 10.000.000, yaitu Rp 24.000.000. Kas akhir bulan 12 menjadi Rp 102.000.000 dikurangi Rp 90.000.000, yaitu Rp 12.000.000. Semua itu jauh di bawah lantai, bahkan sebelum skenario buruk.

Raka membalas: "Kalau ada pengembang, produk tumbuh dua kali lebih cepat." Sinta menguji klaim itu: pendapatan produk bulan 5 sampai 12 di rencana adalah 118 juta. Seandainya benar berlipat dua sejak bulan 5, tambahannya Rp 118.000.000 sepanjang tahun, tetapi datang terutama di akhir, sedangkan gaji dibayar sejak bulan 4. Saldo di tengah jalan tetap menembus lantai.

Tabel kumulatif tambahan (juta rupiah), dengan asumsi Raka:

| Bulan | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|
| Kas rencana dasar | 145 | 131 | 120 | 112 | 102 | 96 | 94 | 96 | 102 |
| Biaya kumulatif pengembang | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 |
| Tambahan produk kumulatif | 0 | 3 | 9 | 18 | 30 | 46 | 66 | 90 | 118 |
| Kas dengan pengembang | 135 | 114 | 99 | 90 | 82 | 82 | 90 | 106 | 130 |

Menurut asumsi optimis Raka, akhir tahun memang lebih tinggi, Rp 130.000.000. Namun bulan 8 dan 9 turun ke Rp 82.000.000, di bawah lantai, dan itu hanya kalau asumsi pendapatan berlipat dua tepat.

Bayu mengusulkan jalan tengah: freelancer Rp 6.000.000 per bulan selama 3 bulan untuk bagian yang jelas (format stok), dibuka hanya setelah gerbang T2 lolos. Total tambahan Rp 18.000.000 dan bisa dihentikan.

### Pertanyaan studi kasus

1. Mengapa kas akhir tahun yang lebih tinggi tidak cukup untuk menyetujui rencana Raka?
2. Apa perbedaan risiko antara karyawan tetap dan freelancer dalam keadaan ini?
3. Informasi apa yang harus ada sebelum keputusan rekrut boleh diambil? (Cara menutup skill gap dibahas lebih jauh di Bab 7.)

## Kesalahan Umum

1. Menghitung runway sampai saldo nol.
2. Menyamakan penagihan dengan penerimaan.
3. Mencampur inti, transisi, dan produk baru dalam satu baris.
4. Menulis pendapatan produk baru tanpa pendorong.
5. Skenario buruk yang hanya sedikit lebih buruk daripada dasar.
6. Menunggu saldo mendekati lantai baru bertindak.
7. Mengandalkan tindakan yang butuh tiga bulan untuk menutup masalah bulan depan.
8. Mengambil pinjaman untuk menutup rugi tanpa jalur pengembalian.
9. Memakai uang muka klien seolah laba.
10. Memakai kas usaha keluarga tanpa kesepakatan tertulis.

## Rangkuman

- Transisi menurunkan kas dari tiga arah: pendapatan lama turun, biaya naik, pendapatan baru terlambat.
- Runway dihitung sampai lantai kas, bukan sampai nol.
- Proyeksi memisahkan inti, transisi, dan baru, memakai pendorong dan lembar asumsi.
- Biaya transisi sesungguhnya adalah selisih dengan proyeksi tanpa transisi.
- Proyeksi 13 minggu menangkap lubang yang tersembunyi di angka bulanan.
- Skenario dibangun dari cerita yang konsisten, termasuk yang tidak nyaman.
- Pemicu dan tindakan cadangan ditulis sebelum dibutuhkan, dengan memperhitungkan waktu sampai terasa di kas.
- Cari sumber dana saat masih sehat, dan hitung biayanya dalam uang, risiko, dan kendali.

## Glosarium

| Istilah | Arti |
|---|---|
| Kurva J | Pola kas turun dulu baru naik |
| Gross burn | Total pengeluaran per bulan |
| Net burn | Pengeluaran dikurangi penerimaan |
| Runway | Lama kas bertahan |
| Lantai kas | Saldo minimum yang tidak boleh ditembus |
| Trough | Titik kas terendah dalam proyeksi |
| Pendorong | Angka operasional yang menghasilkan angka uang |
| Metode langsung | Menyusun arus kas dari penerimaan dan pembayaran nyata |
| Skenario | Cerita konsisten tentang masa depan yang diterjemahkan ke angka |
| Sensitivity | Uji pengaruh satu pendorong |
| Trigger | Kondisi terukur yang memicu tindakan |
| Retainer | Pembayaran rutin untuk kapasitas atau layanan |
| Dilusi | Berkurangnya porsi kepemilikan karena saham baru |

## Soal Latihan

### Bagian A: Konsep

1. Mengapa pertumbuhan pendapatan produk bisa bersamaan dengan memburuknya kas?
2. Mengapa biaya transisi tidak sama dengan anggaran eksperimen?
3. Apa beda skenario dan uji sensitivity?
4. Mengapa pemicu harus dipasang di atas lantai kas?
5. Sebutkan dua risiko memakai uang muka klien sebagai sumber dana transisi.

### Bagian B: Hitungan dan penerapan

1. Kas Rp 240.000.000, lantai Rp 120.000.000, net burn Rp 15.000.000 per bulan. Hitung runway sampai nol dan sampai lantai.
2. Kas awal Rp 100.000.000. Penagihan Rp 30.000.000 per bulan, diterima sebulan kemudian, piutang awal Rp 40.000.000. Pengeluaran Rp 45.000.000 per bulan. Susun kas akhir bulan 1 sampai 4. Di bulan berapa lantai Rp 60.000.000 tertembus?
3. Pada tabel 6.5, pendapatan produk bulan 5 sampai 12 ternyata hanya separuh. Berapa kas akhir bulan 12 dan kas terendahnya? Apakah lantai tertembus?
4. Pinjaman Rp 24.000.000 dengan bunga flat 1 persen per bulan dari pokok awal selama 12 bulan. Berapa cicilan bulanan dan total bunga?
5. Buat rumus pendorong untuk pendapatan produk: pelanggan awal 10, tambah 4 dan berhenti 1 tiap bulan, harga Rp 500.000. Berapa pendapatan bulan ke-3?

### Bagian C: Kasus

**C1.** Kas Studio Kanvas (fiktif) Rp 120.000.000 pada awal bulan, lantai Rp 90.000.000. Klien terbesar meminta termin pembayaran diubah dari satu bulan menjadi tiga bulan, dengan janji proyek lebih besar. Penagihan mereka Rp 25.000.000 per bulan. Apa dampak kas, dan apa yang kamu tawarkan balik?

**C2.** Seorang kenalan menawarkan Rp 100.000.000 untuk 25 persen Studio Kanvas. Proyeksi buruk menunjukkan kekurangan sekitar Rp 30.000.000. Susun pertimbanganmu, termasuk alternatif.

## Tugas Lapangan: Proyeksi Kas Bisnismu

1. Kumpulkan saldo kas, piutang (dengan tanggal bayar realistis), dan semua kewajiban 3 bulan ke depan untuk bisnis yang kamu pilih.
2. Buat proyeksi 13 minggu. Tandai angka yang pasti dan yang perkiraan.
3. Buat proyeksi 12 bulan tiga lapis, garis tanpa transisi, lalu rencana transisi.
4. Susun satu skenario buruk yang benar-benar mengganggu, dan tiga pemicu dengan tindakannya.
5. Tentukan lantai kas dan jelaskan alasannya.
6. Jalankan pembaruan mingguan selama empat minggu dan catat selisih terbesar.

Data keuangan usaha keluarga sensitif. Minta izin ayahmu, simpan dengan aman, dan samarkan sebelum mengirim kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Karen Berman dan Joe Knight, *Financial Intelligence*.
- Richard A. Brealey, Stewart C. Myers, dan Franklin Allen, *Principles of Corporate Finance*.
- Brad Feld dan Jason Mendelson, *Venture Deals*, kalau kamu mempertimbangkan investor ekuitas. Praktiknya berbeda antar negara, cek aturan terbaru.

Di bab berikutnya, kita membahas orang: kemampuan apa yang kurang, dan apakah menutupnya dengan rekrut, melatih, atau freelance.
