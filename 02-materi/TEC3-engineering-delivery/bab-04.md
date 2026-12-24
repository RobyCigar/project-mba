# Bab 4. Technical Debt: Kapan Harus Dibayar

> TEC3 Kepemimpinan Engineering dan Delivery, bab 4. Bab 3 membahas keputusan susunan sistem. Bab ini membahas biaya yang menumpuk dari jalan pintas, kode yang menua, dan pengetahuan yang tercecer, serta cara memutuskan kapan membayarnya. Rilis dan insiden dibahas di bab 5, keamanan di bab 6, metrik delivery di bab 8. Studio Kanvas, produk Kanvas Pesanan, dan semua tokoh di dalamnya fiktif. Semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan technical debt dengan bahasa yang dipahami pemilik usaha.
2. Membedakan utang teknis dari bug, fitur yang belum ada, dan selera pengembang.
3. Membuat daftar utang yang memuat bunga, pokok, dan risiko.
4. Menghitung waktu balik modal sebuah perbaikan.
5. Memutuskan mana yang dibayar sekarang, dijadwalkan, dibiarkan, atau dihapus.
6. Menyediakan kapasitas untuk perbaikan tanpa menghentikan produk.
7. Mengambil utang dengan sengaja disertai catatan dan syarat pelunasan.

## Cara Belajar Bab Ini

Sediakan sembilan jam: empat jam membaca, dua jam soal, tiga jam tugas lapangan. Kalau kamu tidak memprogram, fokuskan pada pertanyaan "berapa waktu yang hilang setiap kali kita mengubah sesuatu, dan di mana". Pertanyaan itu bisa dijawab dengan mendengarkan dan mencatat, tanpa membaca satu baris kode pun.

Siapkan contoh dari usahamu sendiri, termasuk yang bukan software: lembar kerja yang rumusnya hanya dipahami satu orang, atau cara menghitung pesanan yang harus diulang tiga kali. Konsep yang sama berlaku.

## 4.1 Metafora Utang dan Batasnya

Gagasan **technical debt** diperkenalkan oleh Ward Cunningham, pengembang perangkat lunak, untuk menjelaskan kepada orang nonteknis mengapa merapikan kode itu perlu. Gagasannya: merilis sesuatu yang dipahami belum sempurna bisa wajar, seperti meminjam uang untuk bergerak lebih cepat. Asalkan dibayar. Kalau tidak, bunganya menumpuk dan akhirnya seluruh tenaga habis untuk membayar bunga.

Terjemahan ke bahasa usaha:

- **Pokok** adalah pekerjaan untuk membereskannya.
- **Bunga** adalah waktu dan risiko tambahan yang dibayar terus selama belum dibereskan.
- **Gagal bayar** adalah keadaan saat sistem begitu rapuh sehingga perubahan kecil pun menakutkan.

Contoh: di Kanvas Pesanan, cara menghitung total pesanan ditulis ulang di empat tempat. Setiap aturan diskon berubah, Bayu harus mengubah empat tempat dan mencari apakah ada yang kelima. Pokoknya waktu untuk menyatukan hitungan itu. Bunganya waktu tambahan setiap perubahan, ditambah risiko pelanggan melihat total yang berbeda di layar dan di laporan.

### Batas metafora

Metafora ini berguna tetapi tidak sempurna. Utang uang punya angka pasti, tanggal jatuh tempo, dan pemberi pinjaman yang menagih. Utang teknis tidak. Bunganya perkiraan, tidak ada yang mengirim tagihan, dan sebagian utang tidak pernah berbunga karena bagiannya tidak disentuh lagi. Itu sebabnya metafora ini tidak boleh dipakai untuk menakut-nakuti ("kalau tidak dibayar, semuanya runtuh"). Pakai untuk memulai percakapan tentang biaya, lalu buktikan biayanya dengan catatan.

## 4.2 Empat Jalan Menuju Utang

Martin Fowler menawarkan pembagian dua sumbu yang memudahkan percakapan: utang bisa **sengaja** atau **tidak sengaja**, dan **hati-hati** atau **ceroboh**.

| | Sengaja | Tidak sengaja |
| --- | --- | --- |
| Hati-hati | "Kita pakai cara sederhana dulu, rapikan setelah rilis." | "Sekarang baru kita paham cara yang lebih baik." |
| Ceroboh | "Tidak ada waktu untuk memikirkan rancangan." | "Kami tidak tahu ada cara lain." |

Keempatnya butuh tanggapan berbeda. Utang sengaja yang hati-hati perlu catatan dan jadwal pelunasan. Utang yang muncul karena pemahaman bertambah adalah hal normal: tim yang tidak pernah menemukannya mungkin tidak belajar apa-apa. Utang ceroboh yang sengaja menunjukkan masalah pada tekanan jadwal, sering dari sisi pemimpin. Utang ceroboh yang tidak sengaja menunjukkan kebutuhan belajar atau pendampingan.

Perhatikan bahwa kategori ini bukan untuk mencari siapa yang bersalah. Kode yang ditulis dua tahun lalu untuk dua puluh pengguna mungkin tepat saat itu. Keadaan yang berubah, bukan orangnya.

## 4.3 Apa yang Bukan Technical Debt

Kalau semua keluhan disebut utang, kata itu kehilangan arti, dan permintaan "waktu untuk utang teknis" menjadi kotak kosong yang sulit disetujui.

| Hal | Utang teknis? | Penjelasan |
| --- | --- | --- |
| Pesanan tercatat ganda saat sinyal lemah | Tidak, itu bug | Perilakunya salah sekarang dan pengguna terdampak |
| Belum ada laporan per pelanggan | Tidak, itu fitur | Belum dibangun, bukan dibangun dengan jalan pintas |
| Bayu lebih suka kerangka yang baru | Belum tentu | Selera baru menjadi utang bila ada biaya nyata |
| Hitungan total tersebar di empat tempat | Ya | Setiap perubahan lebih lambat dan lebih berisiko |
| Tidak ada uji untuk status pembayaran | Ya | Perubahan harus diperiksa manual |
| Versi pustaka yang sudah tidak didukung | Ya, dan bisa menjadi risiko keamanan | Perbaikan makin mahal dan celah tidak ditambal |

Bug dengan dampak pengguna ditangani menurut dampaknya, tidak menunggu jatah utang. Banyak bug berakar pada utang, jadi catat hubungan itu: tiga bug di area yang sama adalah bukti bahwa area itu layak diperbaiki.

## 4.4 Tanda bahwa Bunga Sedang Dibayar

Utang tidak terlihat di layar. Yang terlihat gejalanya:

- Perkiraan waktu untuk perubahan kecil semakin besar.
- Perubahan di satu tempat merusak tempat yang tampaknya tidak berhubungan.
- Ada bagian yang hanya mau disentuh satu orang.
- Rilis selalu diikuti perbaikan susulan.
- Pekerjaan manual rutin yang sebenarnya bisa dikerjakan komputer.
- Orang baru butuh waktu lama untuk bisa menyumbang.
- Pengembang berkata "jangan sentuh yang itu".

Satu gejala belum bukti. Perkiraan bisa membesar karena fitur memang lebih rumit. Karena itu kumpulkan contoh. Minta Bayu mencatat selama dua minggu: tugas apa, perkiraan jam, jam sebenarnya, dan penyebab selisih dalam satu kalimat. Catatan seperti ini tidak dipakai untuk menilai kinerja orang; kalau dipakai begitu, angkanya akan disesuaikan agar aman dan kehilangan gunanya. Sampaikan tujuan itu dengan jelas sebelum mulai.

## 4.5 Bunga Majemuk yang Tidak Terasa

Bunga yang tidak dibayar cenderung tumbuh. Kode yang berantakan mengundang tambahan yang sama berantakannya. Misalkan (ilustrasi) sebuah jenis perubahan biasanya 10 jam, dan karena area itu makin rumit, waktunya naik 5% per bulan:

```
Setelah 12 bulan = 10 x 1,05^12 = sekitar 18 jam
```

Hampir dua kali lipat, tanpa ada satu hari pun yang terasa berat. Angka 5% hanya ilustrasi, tetapi polanya sering terjadi: tidak ada kejadian tunggal, hanya perlambatan yang dianggap wajar. Itulah alasan mencatat perkiraan dan kenyataan dari waktu ke waktu.

## 4.6 Daftar Utang

Keputusan yang baik butuh daftar. Cukup satu lembar, disimpan di tempat yang sama dengan daftar pekerjaan lain. Kolom minimal:

- Nama singkat dan lokasi.
- Gejala yang terlihat, dengan contoh.
- Bunga: jam tambahan per bulan.
- Risiko: apa yang bisa terjadi dan seberapa parah.
- Pokok: perkiraan jam untuk membereskan.
- Keputusan dan tanggal tinjau.

Daftar Kanvas Pesanan (ilustrasi):

| Kode | Utang | Bunga (jam/bulan) | Pokok (jam) | Risiko |
| --- | --- | --- | --- | --- |
| U1 | Hitungan total tersebar di empat tempat | 12 | 30 | Total berbeda antarlayar |
| U2 | Status pembayaran tanpa uji otomatis | 6 | 40 | Tagihan salah |
| U3 | Laporan bulanan dijalankan manual | 4 | 16 | Terlambat bila Bayu sakit |
| U4 | Pustaka tampilan versi lama | 1 | 60 | Makin sulit diperbarui |
| U5 | Sisa kode fitur percobaan yang sudah ditutup | 0,5 | 4 | Membingungkan |

Total bunga 23,5 jam per bulan. Kalau Bayu punya sekitar 100 jam efektif per bulan untuk produk, hampir seperempat waktunya sudah habis sebelum membuat apa pun. Kalimat itu dipahami siapa saja, jauh lebih kuat daripada "kodenya perlu dirapikan".

### Cara memperkirakan bunga

Kalikan frekuensi dengan waktu tambahan. U1: rata-rata enam perubahan aturan harga per bulan, masing-masing dua jam lebih lama karena harus mengubah dan memeriksa empat tempat, jadi 12 jam. U3: skrip laporan gagal sekitar empat kali sebulan dan tiap kali menambah satu jam untuk diulang manual, jadi 4 jam. Angka kasar sudah cukup. Tujuannya membandingkan, bukan menagih sampai menit.

## 4.7 Balik Modal

Ukuran paling sederhana untuk sebuah perbaikan adalah **waktu balik modal**:

```
Bulan balik modal = pokok / bunga per bulan
```

| Kode | Pokok | Bunga | Balik modal |
| --- | --- | --- | --- |
| U1 | 30 | 12 | 2,5 bulan |
| U2 | 40 | 6 | 6,7 bulan |
| U3 | 16 | 4 | 4 bulan |
| U4 | 60 | 1 | 60 bulan |
| U5 | 4 | 0,5 | 8 bulan |

U1 jelas. Dalam setahun, ia menghemat 12 x 12 = 144 jam dengan biaya 30, keuntungan bersih 114 jam. U4 jelas tidak, kalau hanya bunga yang dihitung: enam puluh bulan adalah lima tahun, dan produk mungkin sudah berubah.

Tiga catatan penting. Pertama, hitungan ini menganggap perbaikan menghapus seluruh bunga. Sering hanya sebagian, jadi pakai perkiraan yang jujur. Kedua, hitungan mengabaikan bahwa jam hari ini lebih berharga daripada jam tahun depan, terutama bila ada rilis penting dalam waktu dekat. Ketiga, ia tidak menangkap risiko, dan risiko bisa membalik urutan.

## 4.8 Memasukkan Risiko

Sebagian utang bunganya kecil tetapi risikonya besar. Gunakan nilai harapan seperti di bab 3. Untuk U4, misalkan (ilustrasi) dalam dua belas bulan ada peluang 30% pustaka itu memaksa pembaruan mendadak, dengan biaya 80 jam termasuk gangguan. Nilai harapannya:

```
0,3 x 80 = 24 jam
```

Pembaruan terencana butuh 60 jam, yaitu pokok U4 di daftar. Menurut nilai harapan, menunggu lebih murah. Tetapi kalau pustaka itu punya celah keamanan yang sudah diumumkan, pertimbangannya lain sama sekali, karena kerugiannya bukan lagi jam, melainkan data pelanggan dan kepercayaan. Perbaikan semacam itu tidak menunggu hitungan balik modal. Cek pemberitahuan resmi dari pemelihara pustaka; cara mengelola risiko keamanan dibahas di bab 6.

Aturan yang wajar: **utang yang mengancam data, uang, atau kewajiban hukum naik ke depan antrean**, apa pun waktu balik modalnya. Utang yang hanya membuat pekerjaan lebih lambat dinilai dengan balik modal.

## 4.9 Empat Keputusan untuk Setiap Utang

Setiap baris daftar mendapat salah satu dari empat keputusan:

1. **Bayar sekarang**: bunga tinggi atau risiko besar.
2. **Bayar saat menyentuh**: perbaiki ketika area itu memang akan diubah.
3. **Biarkan**: bunga rendah, area stabil, atau akan segera diganti. Tulis alasannya.
4. **Hapus**: buang fitur atau kode yang tidak dipakai, sehingga utangnya hilang bersama.

Keputusan kedua sering paling ekonomis. Membereskan area yang sedang dikerjakan lebih murah karena orang sudah memahaminya, dan hasilnya langsung terpakai. Keputusan keempat sering terlupakan. Fitur yang dipakai dua orang dari dua ratus usaha, tetapi membuat setiap perubahan lebih rumit, layak dibicarakan untuk ditutup, dengan pemberitahuan yang cukup kepada pemakainya (TEC1 bab 7 membahas perubahan bagi pengguna lama).

Untuk daftar di atas: U1 bayar sekarang. U3 dan U5 kerjakan ketika ada sela atau saat area disentuh; U5 sebenarnya cukup dihapus. U2 bayar saat menyentuh pembayaran, dan karena risikonya uang, tidak boleh ada perubahan pembayaran tanpa uji yang menyertainya. Jadi aturan di 4.8 tetap berlaku: penjagaan risikonya didahulukan, walaupun seluruh pokoknya dicicil. U4 biarkan, dengan tanggal tinjau enam bulan dan pemantauan pemberitahuan keamanan.

### Di mana mencari utang yang penting

Utang paling mahal berada di bagian yang **sering berubah dan rumit**. Area rumit yang tidak pernah disentuh tidak berbunga. Kalau kamu hanya punya waktu untuk satu pertanyaan, tanyakan: "Bagian mana yang paling sering kita ubah dalam tiga bulan terakhir, dan mana yang paling menyakitkan?" Irisan keduanya, sering disebut **hotspot**, adalah tempat mulai.

## 4.10 Menyediakan Kapasitas

Daftar tanpa jam tidak berarti apa-apa. Ada tiga pola umum.

| Pola | Cara | Kelebihan | Kelemahan |
| --- | --- | --- | --- |
| Jatah tetap | Misalnya 20% kapasitas setiap siklus | Terus berjalan, mudah dijelaskan | Bisa dipakai untuk hal yang tidak penting |
| Menempel pada fitur | Perbaikan menjadi bagian dari pekerjaan fitur | Hasil langsung terpakai | Utang di area sepi tidak pernah tersentuh |
| Siklus khusus | Satu periode penuh untuk perbaikan | Bisa menangani yang besar | Produk berhenti bergerak, sering ditunda terus |

Tim kecil sering cocok dengan gabungan: jatah kecil tetap, ditambah perbaikan yang menempel pada fitur. Angka 20% bukan hukum, hanya titik awal yang umum dibicarakan. Sesuaikan dengan daftar dan data.

Untuk Kanvas Pesanan, 20% dari 100 jam adalah 20 jam per bulan. U1 (30 jam) selesai dalam satu setengah bulan. Lalu U3 (16 jam) dan U5 (4 jam) pada bulan ketiga. Selama itu bunga turun dari 23,5 menjadi 7 jam per bulan:

```
23,5 - 12 (U1) - 4 (U3) - 0,5 (U5) = 7
```

Itu 16,5 jam yang kembali ke pekerjaan produk setiap bulan, hampir setara jatah perbaikan itu sendiri. Setelah tiga bulan, jatah bisa dikurangi atau dialihkan ke U2.

Catat realisasinya. Jatah yang selalu "dipinjam" untuk fitur mendesak adalah jatah yang tidak ada. Kalau memang harus dipinjam, catat, sebutkan kapan diganti, dan jadikan itu keputusan Raka, bukan sesuatu yang hilang diam-diam.

## 4.11 Jaring Pengaman Sebelum Membereskan

Merapikan kode yang dipakai pelanggan tanpa jaring pengaman berisiko merusak yang tadinya jalan. **Refactoring** berarti mengubah susunan dalam tanpa mengubah perilaku luar. Kata kuncinya "tanpa mengubah perilaku", dan itu harus bisa diperiksa.

Jaring yang wajar untuk tim kecil:

- Beberapa uji otomatis pada perilaku penting: total pesanan, status bayar, pemisahan data antarusaha.
- Contoh data nyata yang disamarkan, dengan hasil yang diharapkan, sehingga angka lama dan baru bisa dibandingkan.
- Perubahan kecil, dirilis satu per satu, sehingga sumber masalah mudah ditemukan.
- Cara mundur yang jelas (bab 5).

Michael Feathers, dalam bukunya tentang bekerja dengan kode lama, menggambarkan kode tanpa uji sebagai kode yang sulit diubah dengan aman, dan menyarankan menambahkan uji di sekitar bagian yang akan disentuh, bukan menunggu uji untuk seluruh sistem. Itu praktis untuk Bayu: sebelum menyatukan hitungan total, tulis lebih dulu uji dengan sepuluh pesanan contoh, termasuk diskon, ongkos kirim, dan pembatalan, lalu pastikan hasil sebelum dan sesudah sama.

Kalau hasil lama ternyata salah, jangan diperbaiki diam-diam dalam perubahan yang sama. Pisahkan: rapikan dulu tanpa mengubah hasil, lalu perbaiki bug dengan sengaja, umumkan bila angka pelanggan berubah.

## 4.12 Ketergantungan yang Menua

Aplikasi memakai banyak komponen buatan orang lain: pustaka, kerangka, sistem operasi, layanan luar. Masing-masing bergerak. Menunda pembaruan bertahun-tahun membuat lompatan yang besar dan menakutkan.

Kebiasaan yang lebih murah: sediakan sedikit waktu rutin, misalnya sebulan sekali, untuk memeriksa pembaruan. Pisahkan pembaruan keamanan, yang didahulukan, dari pembaruan fitur, yang bisa dijadwalkan. Catat komponen penting beserta versi dan tanggal akhir dukungan bila diumumkan; cek informasi terbaru dari pemeliharanya. Hindari memperbarui banyak hal sekaligus menjelang rilis.

## 4.13 Utang di Luar Kode

Utang serupa ada di proses dan pengetahuan.

- **Pekerjaan manual**: menyalin pesanan dari pesan ke lembar kerja setiap sore.
- **Pengetahuan**: hanya Bayu yang tahu cara memulihkan cadangan.
- **Data**: nama pelanggan ditulis dengan tiga cara berbeda.
- **Dokumentasi**: tidak ada catatan mengapa sesuatu dibuat.

Pabrik keluarga mengenal hal yang sama. Takaran warna yang hanya ada di ingatan ayah adalah utang pengetahuan: setiap hari tidak terjadi apa-apa, tetapi satu minggu sakit bisa menghentikan produksi. Membayarnya berarti duduk bersama, menimbang, mencatat, dan menguji catatan itu lewat orang lain. Bagaimana menimbang dan menguji itu dilakukan hanya Pak Hasan yang bisa menentukan. Bab OPS4 membahas cara memilih proses manual yang layak diotomatisasi; di sana berlaku pegangan bahwa mengotomatisasi proses yang berantakan hanya mempercepat kekacauannya.

Untuk utang pengetahuan, ukuran bunganya lain: bukan jam per bulan, melainkan "berapa hari usaha berhenti bila orang ini tidak ada, dan seberapa mungkin itu terjadi". Di tim software, ukuran terkait disebut **bus factor**: berapa orang yang harus absen sebelum pengetahuan penting ikut hilang. Angka satu berarti rapuh.

## 4.14 Menulis Ulang atau Memperbaiki Bertahap

Godaan yang kuat saat utang terasa berat adalah "tulis ulang dari nol". Kadang benar, lebih sering mahal. Kode lama menyimpan banyak aturan yang ditemukan lewat keluhan nyata dan tidak tertulis di mana pun. Menulis ulang sering berarti menemukan semua aturan itu sekali lagi.

Bandingkan (ilustrasi): menulis ulang diperkirakan 500 jam. Dengan 100 jam per bulan, itu lima bulan tanpa fitur baru, dengan asumsi perkiraan tepat, yang jarang terjadi. Perbaikan bertahap mungkin total 650 jam, tetapi produk tetap bergerak dan setiap langkah bisa dihentikan atau diubah. Pola bertahap di bab 3 berlaku di sini.

Menulis ulang layak dipertimbangkan bila: teknologinya tidak lagi bisa dijalankan atau didukung, ukurannya kecil sehingga bisa dirampungkan dalam hitungan minggu, atau kebutuhannya sudah berubah begitu jauh sehingga bentuk lama salah di dasarnya. Bahkan begitu, sebutkan siapa yang memelihara versi lama selama pengerjaan.

## 4.15 Mengambil Utang dengan Sengaja

Utang bukan selalu buruk. Menjelang musim pesanan, Raka mungkin memutuskan format nota dibuat satu bentuk yang ditanam langsung di kode, bukan bisa diatur pengguna. Jalan cepat butuh 16 jam, jalan rapi 40 jam. Penghematannya 24 jam dan rilis beberapa minggu lebih cepat.

Perhatikan harganya. Kalau kemudian perlu dibuat bisa diatur, pelunasannya mungkin 32 jam, lebih mahal dari selisih 24, plus bunga 3 jam per bulan selama menunggu. Jalan cepat total memakan 48 jam ditambah 3 jam per bulan, dibanding 40 jam. Ia tetap bisa benar, karena yang dibeli adalah waktu rilis dan informasi: mungkin tidak seorang pun meminta format lain, dan 40 jam itu tidak pernah perlu dikeluarkan.

Syarat utang yang sehat ditulis di satu kartu:

```
Jalan pintas : format nota tetap, tidak bisa diatur
Manfaat      : rilis sebelum musim pesanan
Bunga        : sekitar 3 jam per bulan
Pokok        : sekitar 32 jam
Pemicu lunas : tiga usaha berbeda meminta format lain, atau
               bunga melebihi 6 jam per bulan
Pemilik      : Bayu; ditinjau Raka tiga bulan lagi
```

Ada batas yang tidak bisa dijadikan utang: keamanan data pengguna, kebenaran perhitungan uang, kewajiban hukum, dan kejujuran kepada pengguna. Itu bukan barang yang dipinjam.

## 4.16 Kode Buatan Alat AI

Alat bantu AI membuat menulis kode jauh lebih cepat. Ia juga bisa mempercepat penumpukan utang: potongan yang berulang, cara yang tidak konsisten, dan bagian yang tidak sungguh dipahami siapa pun. Aturan sehat untuk tim kecil: kode yang dirilis harus dipahami dan bisa dijelaskan orang yang mengirimnya, diuji sesuai perilaku yang diinginkan, dan ditinjau dengan standar yang sama dengan kode buatan tangan. Perhatikan juga data apa yang dikirim ke alat tersebut; jangan menempelkan kunci rahasia atau data pelanggan, dan cek ketentuan layanan yang terbaru.

## 4.17 Membicarakan Utang dengan Pemilik Keputusan

Pengembang sering kalah bukan karena salah, tetapi karena berbicara dengan bahasa yang tidak bisa ditimbang. "Arsitekturnya kotor" tidak bisa dibandingkan dengan permintaan pelanggan. Ubah menjadi kalimat keputusan:

- "Setiap perubahan harga butuh dua jam tambahan. Bulan depan ada enam perubahan."
- "Dua bulan lalu total di laporan berbeda dari total di layar, dan kita menghabiskan sehari memperbaikinya."
- "Dengan 30 jam sekarang, kita mendapat kembali sekitar 12 jam setiap bulan."
- "Kalau ditunda, risikonya tagihan salah pada pelanggan yang membayar."

Sebagai pemimpin, jangan hanya menunggu pengembang meyakinkan. Tanyakan rutin, beri tempat untuk kabar buruk, dan jangan menghukum orang yang jujur mengatakan sesuatu dibuat terburu-buru. Sebaliknya, pengembang perlu menerima bahwa sebagian utang akan dibiarkan dengan sadar, dan itu keputusan yang sah.

Sertakan juga pertanyaan yang sulit untuk diri sendiri: seberapa banyak utang ini lahir dari janji tanggalku? Raka yang berkali-kali menjanjikan fitur sebelum memperkirakannya (bab 2) sebenarnya sedang meminjam atas nama Bayu.

## 4.18 Ritme Tinjauan

Cukup satu pertemuan 45 menit per bulan:

1. Sepuluh menit: perbarui bunga dengan catatan perkiraan lawan kenyataan.
2. Sepuluh menit: utang baru, termasuk yang sengaja diambil.
3. Lima belas menit: pilih yang dibayar siklus ini dan cek pemicu.
4. Sepuluh menit: hapus yang tidak relevan lagi.

Ukur hasilnya dengan sederhana: apakah waktu untuk jenis perubahan yang sama turun, dan apakah perbaikan susulan setelah rilis berkurang. Kalau tidak ada yang berubah setelah membayar, mungkin yang dibayar bukan yang berbunga. Metrik delivery yang lebih lengkap ada di bab 8.

## 4.19 Contoh Utuh: Dari Catatan Dua Minggu ke Daftar Utang

Angka bunga di daftar tidak turun dari langit. Berikut cara Studio Kanvas memperolehnya. Raka meminta Bayu mencatat setiap tugas perubahan selama dua minggu, dengan kesepakatan bahwa catatan ini untuk menilai sistem, bukan menilai Bayu.

| No | Tugas | Perkiraan (jam) | Nyata (jam) | Penyebab selisih |
| --- | --- | --- | --- | --- |
| 1 | Ubah aturan diskon | 3 | 5 | Hitungan di beberapa tempat |
| 2 | Tambah kolom laporan | 4 | 4,5 | Perkiraan biasa |
| 3 | Ubah ongkos kirim | 2 | 4 | Hitungan di beberapa tempat |
| 4 | Perbaiki tampilan daftar | 3 | 3 | Tidak ada |
| 5 | Tambah status "bayar sebagian" | 4 | 7 | Periksa manual semua alur bayar |
| 6 | Jalankan laporan bulanan | 1 | 2 | Skrip gagal, diulang manual |
| 7 | Diskon paket | 5 | 7 | Hitungan di beberapa tempat |
| 8 | Ubah teks tombol | 1 | 1 | Tidak ada |
| 9 | Kirim ulang laporan | 1 | 2 | Skrip gagal |

```
Perkiraan total = 24 jam
Nyata total     = 35,5 jam
Selisih         = 11,5 jam dalam dua minggu

Hitungan tersebar (1, 3, 7) = 2 + 2 + 2 = 6 jam
Tanpa uji pembayaran (5)    = 3 jam
Laporan manual (6, 9)       = 1 + 1 = 2 jam
Lain-lain (2)               = 0,5 jam
```

Dikalikan dua untuk memperkirakan sebulan: hitungan tersebar 12 jam, pembayaran 6 jam, laporan 4 jam. Angka inilah yang masuk kolom bunga untuk U1 sampai U3.

Baca dengan hati-hati. Dua minggu adalah sampel kecil, dan mengalikan dua menganggap bulan itu rata. Kalau diskon sedang sering diubah karena promosi sekali setahun, U1 terlihat lebih mahal daripada biasanya. Tanyakan: apakah dua minggu ini mewakili? Kalau ragu, catat dua minggu lagi, atau pakai rentang, misalnya 8 sampai 12 jam, lalu periksa apakah keputusannya sama di kedua ujung. Untuk U1 balik modalnya antara 2,5 dan 3,75 bulan, keputusan tetap "bayar".

Perhatikan juga tugas nomor 2. Selisih kecil tanpa sebab khusus adalah ketidakpastian biasa (bab 2). Tidak semua selisih adalah utang, dan memaksakan setiap selisih ke dalam daftar merusak kepercayaan pada daftar itu.

## 4.20 Mencegah Utang yang Tidak Perlu

Membayar utang tanpa mengurangi laju terbentuknya seperti mengepel dengan keran terbuka. Beberapa kebiasaan murah membantu.

**Kesepakatan selesai.** TEC1 bab 6 membahas Definition of Done. Untuk urusan utang, tambahkan butir yang bisa diperiksa: perilaku penting punya uji, rahasia tidak ada di kode, perubahan struktur data punya langkah kembali, jalan pintas yang disengaja sudah punya kartu. Daftar pendek yang benar-benar dipakai lebih baik daripada daftar panjang yang diabaikan.

**Mata kedua.** Dengan satu pengembang, tinjauan tidak harus dari pengembang lain. Bayu bisa menjelaskan perubahan berisiko kepada Sinta selama sepuluh menit. Menjelaskan sering sudah menemukan lubang. Untuk bagian yang menyangkut uang atau data, pertimbangkan sesekali meminta tinjauan pihak luar yang dipercaya, dengan akses terbatas.

**Aturan satu langkah lebih rapi.** Saat menyentuh sebuah bagian, tinggalkan sedikit lebih baik: nama diperjelas, potongan berulang disatukan, satu uji ditambah. Batasi waktunya, misalnya paling banyak satu jam tambahan, supaya tidak berubah menjadi perombakan diam-diam.

**Perkiraan yang memuat mutu.** Jangan minta perkiraan "kalau dikerjakan cepat". Perkiraan yang benar sudah termasuk uji dan perapian yang wajar. Kalau waktunya tidak cukup, kurangi cakupan, bukan mutu diam-diam. Kalau mutu memang dikorbankan, itu keputusan yang diucapkan, dengan kartu seperti di 4.15.

**Catat alasan.** Komentar singkat atau catatan keputusan (bab 3) yang menjelaskan mengapa sesuatu dibuat aneh mencegah orang berikutnya "merapikan" hal yang sebenarnya disengaja.

## 4.21 Utang Data

Utang data sering paling mahal karena terus bertambah setiap hari pemakaian. Contoh: nama pelanggan diketik bebas, sehingga "Bu Ani", "Ani Toko", dan "ANI" menjadi tiga pelanggan. Laporan per pelanggan salah, dan setiap pesanan baru menambah kekacauan.

Membayarnya ada dua bagian, dan urutannya penting:

1. **Hentikan sumbernya.** Saat mengetik, tawarkan pelanggan yang sudah ada, dan periksa nomor telepon yang sama.
2. **Bersihkan yang lama.** Gabungkan duplikat dengan hati-hati.

Kalau dibalik, data bersih kembali kotor dalam beberapa minggu. Saat membersihkan, buat cadangan dan coba dulu pemulihannya. Jangan menggabungkan otomatis hanya karena nama mirip: dua orang berbeda bisa bernama sama, dan menggabungkan tagihan mereka adalah kesalahan yang serius. Tampilkan usulan, biarkan pemilik usaha yang memutuskan, dan sediakan cara membatalkan. Data itu milik mereka.

Perubahan struktur data sebaiknya dilakukan dalam langkah kecil: tambahkan bentuk baru, isi dari yang lama, periksa jumlah dan totalnya sama, alihkan pemakaian, baru hapus yang lama. Setiap langkah bisa dihentikan tanpa merusak apa yang sudah jalan.

## 4.22 Uji Mana yang Ditulis Lebih Dulu

Ketika tidak ada uji sama sekali, menulis uji untuk semuanya terasa mustahil, lalu tidak ditulis satu pun. Urutkan berdasarkan kerugian kalau salah:

1. Perhitungan uang: total, diskon, sisa tagihan.
2. Pemisahan data antarusaha dan hak akses.
3. Penyimpanan yang tidak boleh hilang atau ganda.
4. Alur yang paling sering dipakai.
5. Sisanya, saat disentuh.

Sebuah uji yang baik menyebut contoh nyata: "Pesanan 3 barang dengan harga 20.000, 15.000, dan 5.000, diskon 10%, ongkos kirim 8.000, menghasilkan total 44.000" (diskon berlaku pada barang, bukan ongkos kirim, menurut aturan contoh ini). Perhatikan bahwa kalimat dalam kurung itu adalah keputusan bisnis. Raka harus menyatakan apakah diskon memotong ongkos kirim, bukan membiarkan pengembang menebak. Menulis uji sering memunculkan pertanyaan aturan yang selama ini tidak pernah dijawab.

```
Barang  = 20.000 + 15.000 + 5.000 = 40.000
Diskon  = 10% x 40.000            = 4.000
Total   = 40.000 - 4.000 + 8.000  = 44.000
```

## 4.23 Menghapus Fitur sebagai Pelunasan

Menghapus adalah pelunasan yang menghilangkan pokok sekaligus bunga. Tetapi fitur punya pemakai, jadi lakukan dengan hormat.

1. Cari tahu siapa memakainya dan untuk apa, lewat data pemakaian dan percakapan.
2. Bandingkan biaya mempertahankan dengan nilai bagi pemakai dan pendapatan.
3. Sediakan pengganti atau cara mengambil data mereka.
4. Beri tahu jauh-jauh hari dengan tanggal yang jelas, dan hormati janji atau kontrak yang berlaku.
5. Matikan bertahap, pantau keluhan, lalu baru buang kodenya.

Contoh: fitur cetak label dipakai 4 dari 200 usaha, menambah sekitar 3 jam per bulan pada perubahan lain. Menghapus butuh 8 jam, ditambah 4 jam menghubungi keempat usaha. Balik modalnya 12 / 3 = 4 bulan. Sebelum memutuskan, Raka menelepon keempatnya dan menemukan satu mengandalkannya untuk pengiriman harian. Keputusan bisa berubah menjadi menyederhanakan fitur, atau mempertahankannya dengan sadar dan mencatat biayanya. Angka saja tidak cukup tanpa mengetahui siapa yang terdampak.

## 4.24 Percakapan Contoh

Berikut percakapan yang sehat antara Raka dan Bayu (fiktif).

Bayu: "Pembayaran harus dirombak. Kodenya berantakan."

Raka: "Aku mau mengerti. Apa yang terjadi kalau kita ubah sesuatu di sana?"

Bayu: "Waktu menambah bayar sebagian, aku harus periksa semua layar satu-satu. Perkiraanku empat jam, jadinya tujuh."

Raka: "Seberapa sering pembayaran diubah dalam enam bulan ke depan?"

Bayu: "Kalau integrasi pembayaran jadi, sering. Kalau tidak, mungkin dua kali."

Raka: "Kalau salah, siapa yang rugi?"

Bayu: "Pemilik usaha. Tagihan bisa tercatat lunas padahal belum."

Raka: "Itu cukup alasan untuk tidak menyentuhnya tanpa uji, apa pun hitungan balik modalnya. Perombakan penuh belum kuyakini. Bagaimana kalau uji dulu untuk status bayar, sekitar berapa jam?"

Bayu: "Dua belas sampai lima belas."

Raka: "Kita lakukan sebelum integrasi. Perombakan kita tinjau setelah tahu integrasi jadi atau tidak."

Perhatikan polanya. Raka tidak menolak dan tidak langsung menyetujui. Ia meminta gejala, frekuensi, dan korban kesalahan, lalu memilih langkah terkecil yang mengurangi risiko dan menetapkan kapan sisanya ditinjau.

## 4.25 Ketika Kamu Mewarisi Sistem

Tidak semua utang kamu buat sendiri. Mungkin kamu mengambil alih lembar kerja dari orang yang sudah pindah, atau aplikasi yang dibuat pengembang lepas. Godaan pertamanya adalah menilai pendahulu ceroboh lalu merombak. Tahan dulu. Kamu belum tahu kendala yang mereka hadapi dan aturan apa yang tersembunyi di dalamnya.

Urutan yang aman untuk tiga minggu pertama:

1. **Amankan akses.** Pastikan usaha, bukan perorangan, memegang akun, kode sumber, domain, dan kunci. Ganti akses orang yang sudah tidak bekerja.
2. **Pastikan bisa dipulihkan.** Cek ada cadangan dan coba pemulihannya di tempat terpisah. Cadangan yang belum pernah dicoba hanyalah harapan.
3. **Pastikan bisa dirilis.** Lakukan satu perubahan sangat kecil sampai tayang, dan catat langkahnya.
4. **Telusuri satu kejadian** dari ujung ke ujung, seperti di bab 3, dan tanyakan kepada pemakai lama bagian mana yang sering salah.
5. **Baru buat daftar utang**, dengan kolom "belum kami pahami".

Kolom terakhir itu penting. Menuliskan bahwa ada bagian yang belum dipahami lebih jujur daripada memberi angka bunga karangan. Selama belum dipahami, ubah dengan hati-hati dan tambahkan uji di sekitarnya. Setelah satu atau dua bulan, kamu akan tahu mana yang sebenarnya utang dan mana yang hanya terlihat asing.

## 4.26 Satu Halaman untuk Pemilik Usaha

Pemilik usaha tidak perlu daftar teknis lengkap. Ia perlu tahu apa yang mengganggu usahanya, apa yang diminta, dan apa yang akan ia lihat berbeda. Bentuk ringkas (ilustrasi):

```
Kondisi Sistem Kanvas Pesanan, bulan ini

Waktu hilang      : sekitar 23,5 jam per bulan (perkiraan, sampel 2 minggu)
Risiko utama      : total tagihan bisa berbeda antarlayar;
                    perubahan pembayaran belum diperiksa otomatis
Diminta           : 20 jam per bulan selama 3 bulan
Yang dikerjakan   : satukan hitungan total, otomatiskan laporan
Yang dibiarkan    : pembaruan pustaka tampilan (ditinjau 6 bulan lagi)
Harga bagi produk : satu fitur kecil mundur sekitar dua minggu
Cara memeriksa    : waktu perubahan aturan harga turun; laporan
                    berjalan tanpa campur tangan
```

Baris "harga bagi produk" sering dihilangkan supaya permintaan tampak gratis. Jangan. Pemilik keputusan yang baru tahu harganya setelah fitur terlambat akan menolak permintaan berikutnya, sebaik apa pun alasannya. Baris "cara memeriksa" membuat permintaan bisa dipertanggungjawabkan: tiga bulan kemudian kalian membuka halaman yang sama dan membandingkan.

Halaman ini juga berguna ketika jawabannya "tidak". Kalau pemilik memutuskan menunda, tulis keputusan itu, risikonya, dan tanggal tinjau. Itu bukan untuk menyalahkan kelak, melainkan supaya risiko diterima dengan sadar dan tidak terlupakan.

## 4.27 Pertanyaan yang Sering Muncul

**Bolehkah tim tidak punya utang sama sekali?** Praktis tidak, dan mengejarnya tidak sepadan. Sistem yang dipakai terus berubah, pemahaman bertambah, dan komponen menua. Sasarannya adalah utang yang diketahui, bunganya masih ringan, dan tidak ada yang mengancam data atau uang.

**Kalau tidak ada waktu sama sekali, mulai dari mana?** Mulai dari mencatat, bukan membereskan. Satu baris per kejadian, kurang dari satu menit: tugas, jam lebih, penyebab. Setelah dua minggu kamu punya dasar untuk meminta atau menyediakan waktu. Kalau bahkan itu tidak bisa, masalahnya adalah kelebihan pekerjaan, dan perlu dibicarakan sebagai masalah kapasitas, bukan masalah kode.

**Apakah waktu untuk utang perlu dijelaskan kepada klien?** Untuk proyek klien, mutu dasar sudah termasuk dalam pekerjaan dan diperhitungkan dalam perkiraan. Perbaikan besar pada sistem milik klien dibicarakan terbuka dengan gejala, biaya, dan pilihan. Jangan menyisipkan pekerjaan yang tidak disepakati ke dalam tagihan, dan jangan menyembunyikan jalan pintas yang risikonya ditanggung klien.

**Pengembang dan pemimpin tidak sepakat soal besarnya bunga. Bagaimana?** Jangan berdebat soal angka. Sepakati cara mengukurnya, ukur dua atau tiga minggu, lalu lihat bersama. Sementara itu, pasang uji pada bagian yang berisiko, karena langkah itu berguna apa pun hasil pengukurannya.

**Kapan utang sebaiknya dibawa ke pemilik usaha?** Saat keputusannya menyentuh uang, tanggal yang sudah dijanjikan, data pelanggan, atau kelangsungan usaha. Selebihnya cukup diputuskan di dalam jatah yang sudah disetujui. Membawa setiap kerapian kecil ke pemilik hanya membuat hal yang penting tenggelam.

## 4.28 Studi Kasus

### Kasus 1: Perombakan yang tidak pernah selesai (fiktif)

Sebuah usaha software kecil menyetujui "dua bulan menulis ulang" aplikasi absensi. Bulan kedua baru separuh selesai. Pelanggan lama meminta perbaikan pada versi lama, sehingga pengembang membagi waktu. Bulan keempat ditemukan aturan lembur di kode lama yang tidak diingat siapa pun.

Akhirnya mereka menghentikan penulisan ulang, menambahkan uji pada aturan lembur di versi lama, dan memperbaiki modul demi modul. Pelajaran: perkiraan penulisan ulang cenderung terlalu optimis, dan aturan yang tidak tertulis adalah aset yang mudah hilang.

### Kasus 2: Lembar kerja pesanan (fiktif)

Sebuah usaha kerajinan mencatat pesanan di lembar kerja dengan rumus berlapis buatan seorang keponakan yang kini bekerja di kota lain. Tiap ada produk baru, seseorang menyalin baris dan berharap rumusnya ikut benar. Dua kali total tagihan salah.

Mereka mendaftar gejalanya: sekitar 30 menit pemeriksaan manual tiap hari dan dua kesalahan tagihan dalam setahun. Perbaikan yang dipilih bukan aplikasi baru, melainkan menyederhanakan lembar, memisahkan daftar harga, mengunci sel rumus, dan menulis satu halaman cara menambah produk. Pokoknya satu akhir pekan. Pelajaran: utang tidak selalu butuh teknologi baru.

### Kasus 3: Kanvas Pesanan menjelang musim ramai

Tiga minggu sebelum musim pesanan, Raka ingin fitur pengingat tagihan. Bayu meminta dua minggu untuk U1 lebih dulu. Raka semula menolak, lalu meminta angka: aturan diskon akan berubah dua kali pada musim itu, dan pengingat tagihan memakai total pesanan, jadi fitur baru akan menjadi tempat kelima hitungan yang sama.

Keputusan: satukan hitungan total dulu dengan uji sepuluh pesanan contoh (sekitar 30 jam), baru pengingat yang memakainya. U2 tidak dikerjakan sekarang, tetapi pengingat tidak mengubah status pembayaran sehingga risikonya tidak bertambah. Versi pengingat dipersempit menjadi satu jenis pesan. Raka mencatat yang ditunda: pengaturan jadwal pengingat oleh pengguna.

## 4.29 Kesalahan Umum

- Menyebut semua hal yang tidak disukai sebagai utang teknis.
- Meminta atau memberi "waktu untuk utang" tanpa daftar dan tanpa ukuran hasil.
- Membereskan bagian yang rumit tetapi tidak pernah berubah.
- Merapikan sambil mengubah perilaku, sehingga bug baru tidak bisa dilacak.
- Merombak kode tanpa uji.
- Berjanji "nanti dirapikan" tanpa pemicu dan pemilik.
- Menulis ulang seluruh sistem karena lelah.
- Menjadikan keamanan atau kebenaran uang sebagai bahan tawar-menawar.
- Memakai catatan waktu untuk menghukum orang, sehingga kejujuran hilang.
- Menganggap utang hanya urusan pengembang.

## Rangkuman

Technical debt adalah biaya tambahan yang dibayar terus karena cara sesuatu dibuat atau menua. Pokoknya pekerjaan perbaikan, bunganya waktu dan risiko. Utang bisa sengaja atau tidak, hati-hati atau ceroboh, dan masing-masing butuh tanggapan berbeda. Buat daftar dengan bunga, pokok, dan risiko. Balik modal membantu mengurutkan, tetapi risiko data, uang, dan hukum mendahului. Pilih satu dari empat keputusan: bayar sekarang, bayar saat menyentuh, biarkan, atau hapus. Sediakan kapasitas yang tercatat, pasang jaring pengaman sebelum merapikan, hindari penulisan ulang yang tidak perlu, dan bila berutang dengan sengaja, tulis pemicu pelunasannya.

## Glosarium

- **Technical debt**: biaya tambahan berkelanjutan akibat jalan pintas atau komponen yang menua.
- **Pokok**: pekerjaan untuk membereskan utang.
- **Bunga**: waktu atau risiko tambahan selama utang belum dibereskan.
- **Balik modal**: lama sampai penghematan menutup pokok.
- **Refactoring**: mengubah susunan dalam tanpa mengubah perilaku luar.
- **Uji otomatis**: program yang memeriksa perilaku secara berulang.
- **Hotspot**: bagian yang sering berubah sekaligus rumit.
- **Bus factor**: jumlah orang yang harus hilang agar pengetahuan penting ikut hilang.
- **Penulisan ulang**: membangun kembali dari awal menggantikan yang lama.

## Soal Latihan

### A. Konsep

1. Jelaskan pokok dan bunga technical debt kepada pemilik usaha yang tidak teknis, dengan satu contoh.
2. Mengapa bug dan fitur yang belum ada sebaiknya tidak disebut utang teknis?
3. Sebutkan empat jenis utang menurut sumbu sengaja dan hati-hati, serta tanggapan yang cocok untuk satu di antaranya.
4. Mengapa bagian yang rumit tetapi jarang diubah sering boleh dibiarkan? Kapan alasan itu gugur?
5. Mengapa merapikan kode dan memperbaiki bug sebaiknya tidak digabung dalam satu perubahan?

### B. Hitungan dan Penerapan

6. Sebuah utang menambah 1,5 jam pada tiap perubahan, ada 8 perubahan per bulan, dan pokoknya 36 jam. Hitung bunga bulanan, waktu balik modal, dan penghematan bersih dalam 12 bulan.
7. Utang A: pokok 20, bunga 5. Utang B: pokok 50, bunga 20. Utang C: pokok 8, bunga 1. Hitung balik modal dan urutkan. Apa yang mengubah urutan itu?
8. Kapasitas 120 jam per bulan, jatah perbaikan 15%. Total pokok yang disetujui 90 jam. Berapa bulan selesai, dan berapa jam per bulan sisa untuk pekerjaan lain?
9. Ada peluang 20% dalam setahun sebuah utang menyebabkan gangguan yang memakan 150 jam. Pencegahannya 24 jam. Hitung nilai harapan dan beri keputusan beserta satu pertimbangan lain.
10. Sebuah perubahan memakan 8 jam dan waktunya naik 4% per bulan. Berapa setelah 6 bulan? Jelaskan mengapa perlambatan ini sulit disadari.

### C. Kasus

11. Bayu meminta berhenti membuat fitur selama dua bulan untuk "membereskan semua utang". Pelanggan menunggu dua fitur yang dijanjikan. Bagaimana kamu memimpin dan memutuskan?
12. Di pabrik lilin, Dina ingin mengotomatisasi lembar pesanan, tetapi aturan diskon dan pengecualian hanya diketahui Pak Hasan. Perlakukan ini sebagai utang: apa bunga, pokok, risiko, dan urutan langkahnya?

## Tugas Lapangan: Daftar Utang dan Satu Pelunasan

1. Kumpulkan lima utang dari sistem, lembar kerja, atau proses di usahamu, dengan bantuan orang yang mengerjakannya.
2. Catat selama dua minggu waktu tambahan yang benar-benar terjadi untuk setidaknya dua di antaranya.
3. Isi daftar: gejala, bunga, pokok, risiko.
4. Hitung balik modal, lalu beri salah satu dari empat keputusan untuk tiap baris.
5. Lunasi satu utang kecil: tulis dulu cara memeriksa bahwa perilakunya tidak berubah.
6. Ukur ulang setelah satu siklus, dan tulis satu paragraf tentang apakah perkiraanmu tepat.

## Bacaan Lanjutan

- Martin Fowler, *Refactoring: Improving the Design of Existing Code*.
- Michael Feathers, *Working Effectively with Legacy Code*.
- Philippe Kruchten, Robert Nord, dan Ipek Ozkaya, *Managing Technical Debt: Reducing Friction in Software Development*.
- Titus Winters, Tom Manshreck, dan Hyrum Wright, *Software Engineering at Google*, bagian tentang pemeliharaan dan penghentian sistem lama.
