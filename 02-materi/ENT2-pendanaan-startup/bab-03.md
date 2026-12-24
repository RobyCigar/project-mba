# Bab 3. Kas dan Runway

> ENT2 Pendanaan dan Keuangan Usaha Rintisan, bab 3. Bab ini memakai dasar arus kas dari C01, proyeksi 13 minggu dari C03 bab 7, dan unit economics dari bab 2. Siapkan spreadsheet, karena kamu akan membangun proyeksimu sendiri.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan mengapa umur usaha rintisan ditentukan oleh kas, bukan oleh laba di atas kertas atau banyaknya pengguna.
2. Membedakan kas di rekening dengan kas yang benar-benar bebas dipakai.
3. Menghitung gross burn, net burn, runway, dan perkiraan tanggal kas habis.
4. Menguji apakah usaha bisa mencapai titik impas sebelum uangnya habis.
5. Menyusun proyeksi kas mingguan untuk usaha yang pemasukannya tidak teratur, lengkap dengan tingkat keyakinan.
6. Membuat skenario, pemicu keputusan, dan tenggat mencari dana sebelum keadaan mendesak.
7. Menjalankan ritual kas mingguan yang bisa didelegasikan tanpa kehilangan kendali.

Ukuran keberhasilan bab ini sederhana: kalau ada yang bertanya "kapan uangmu habis, apa yang membuat tanggal itu maju, dan apa yang akan kamu lakukan", kamu bisa menjawab dengan angka.

## Cara Belajar Bab Ini

Sediakan sekitar delapan sampai sepuluh jam. Baca 3.1 sampai 3.5 lalu hitung ulang contohnya sendiri. Bagian 3.6 dan 3.7 paling baik dibaca sambil membangun spreadsheet. Sisanya tentang keputusan, jadi bacalah sambil membayangkan usahamu sendiri. Kalau kamu belum lancar dengan rumus spreadsheet, buka lagi PRE3.

Satu peringatan soal angka: semua contoh di bab ini **angka ilustrasi**. Pelita Jaya dan Studio Kanvas adalah usaha fiktif. Angka di luar data baku Januari 2027 diberi label "ilustrasi terpisah".

## 3.1 Kas adalah Waktu

Usaha yang sudah mapan bisa bertahan lewat satu bulan buruk. Ia punya pelanggan tetap, riwayat di bank, aset, dan supplier yang percaya. Usaha rintisan, termasuk lini produk baru di dalam usaha lama, belum punya semua itu. Yang dimilikinya adalah sejumlah uang dan sejumlah waktu untuk membuktikan bahwa idenya bisa menghasilkan lebih banyak uang daripada yang dihabiskannya.

Karena itu, di usaha rintisan, kas sebaiknya dibaca sebagai **waktu**. Saldo Rp 180 juta tidak berarti apa-apa sampai kamu tahu seberapa cepat ia berkurang. Kalau berkurang Rp 15 juta per bulan, kamu punya sekitar setahun untuk belajar. Kalau Rp 45 juta per bulan, kamu punya empat bulan, dan sebagian besar keputusanmu akan dibuat dalam keadaan terburu-buru.

### Untung tetapi mati

Di C01 kamu sudah melihat bahwa laba dan kas berbeda. Di usaha rintisan perbedaan itu lebih tajam karena tiga hal:

- **Biaya mendahului pendapatan.** Kamu menggaji developer, membeli cetakan, atau membayar iklan berbulan-bulan sebelum pelanggan membayar.
- **Pertumbuhan menyerap kas.** Pesanan yang naik berarti bahan, upah, dan piutang yang naik lebih dulu.
- **Pemasukan menggumpal.** Proyek software dibayar per termin, distributor lilin membayar setelah tempo. Sementara gaji dan sewa datang dengan jadwal yang tidak peduli.

Sebuah studio bisa menunjukkan laba di laporan bulan Maret karena proyek besar selesai, lalu tidak sanggup membayar gaji April karena klien baru membayar di bulan Juni.

### Mengapa pendiri sering salah membaca

Ada beberapa ilusi yang umum:

- **Ilusi saldo besar.** Sesudah termin pertama atau suntikan modal masuk, saldo tampak gemuk, dan keputusan belanja ikut gemuk.
- **Ilusi pipeline.** Daftar calon klien diperlakukan seperti uang yang sudah pasti.
- **Ilusi rata-rata.** "Rata-rata kita masuk 50 juta per bulan" menutupi bahwa dua bulan bisa kosong sama sekali.
- **Ilusi aktivitas.** Tim sibuk, pengguna bertambah, media meliput. Semua itu baik, tetapi tidak membayar gaji.

Tugas pemimpin adalah membuat ilusi ini sulit bertahan, dengan cara menaruh angka kas di meja secara rutin.

## 3.2 Kas yang Bebas dan Kas yang Sudah Punya Tuan

Saldo rekening adalah titik awal, bukan jawaban. Sebagian uang di rekening sudah punya tujuan.

| Jenis kas | Contoh | Boleh dipakai untuk biaya baru? |
|---|---|---|
| Kas bebas | Laba yang tidak diambil, modal yang belum dialokasikan | Ya |
| Uang muka pelanggan | DP proyek atau pesanan yang belum dikerjakan | Dengan sangat hati-hati, ada janji di baliknya |
| Kewajiban dekat | Gaji terutang, pajak yang harus disetor, tagihan jatuh tempo | Tidak |
| Bantalan minimum | Saldo yang disepakati tidak boleh ditembus | Tidak, kecuali keadaan darurat yang didefinisikan |
| Dana terikat | Uang jaminan, dana hibah dengan peruntukan tertentu | Tidak |

Rumus kerjanya:

```
Kas bebas = Saldo bank dan tunai - Uang muka yang belum dikerjakan - Kewajiban jatuh tempo dekat - Dana terikat
```

Ini bukan istilah baku akuntansi. Ini alat manajemen. Yang penting, definisinya ditulis sekali dan dipakai konsisten.

### Contoh Studio Kanvas

Studio Kanvas adalah studio software **fiktif** beranggota tiga orang yang sekarang juga membangun produk AI berlangganan untuk membantu tim pemasaran membuat konten. Posisi 1 Maret 2027 (ilustrasi terpisah):

| Pos | Rp juta |
|---|---|
| Saldo bank | 180 |
| Uang muka klien untuk pekerjaan yang belum dikerjakan | (40) |
| Gaji dan pajak terutang | (10) |
| Kas bebas | 130 |

Selisih antara 180 dan 130 adalah Rp 50 juta. Di akhir bab ini kamu akan melihat bahwa selisih sebesar itu bisa menjadi pembeda antara "masih sempat berubah arah" dan "terlambat".

### Uang muka bukan musuh

Uang muka adalah sumber dana yang bagus, sering kali yang termurah (ini inti bab 1 tentang bootstrapping). Masalahnya hanya muncul kalau uang muka proyek A dipakai untuk membayar biaya yang tidak ada hubungannya dengan proyek A, lalu penyelesaian proyek A harus dibiayai dari uang muka proyek B. Selama proyek baru terus datang, rantai ini tidak terlihat. Begitu satu mata rantai putus, semuanya terlihat sekaligus.

## 3.3 Burn Rate

**Burn rate** adalah kecepatan usaha menghabiskan kas, biasanya per bulan. C01 bab 4 sudah memperkenalkannya. Di sini kita pakai dua ukuran yang harus selalu dibaca berpasangan.

```
Gross burn = seluruh kas keluar operasi per bulan
Net burn   = kas keluar operasi - kas masuk dari pelanggan
```

**Gross burn** menjawab "kalau semua pemasukan berhenti, seberapa cepat uang habis?". **Net burn** menjawab "dengan pemasukan seperti sekarang, seberapa cepat saldo turun?".

Biaya bulanan Studio Kanvas (ilustrasi terpisah):

| Pos keluar | Rp juta per bulan | Sifat |
|---|---|---|
| Gaji tiga orang | 45 | Tetap |
| Kontraktor | 10 | Bisa diatur |
| Server dan API model AI | 8 | Variabel |
| Sewa (dirata-ratakan) | 4 | Tetap |
| Pemasaran | 6 | Bisa diatur |
| Lain-lain | 5 | Campuran |
| **Gross burn** | **78** | |

Pemasukan rata-rata: proyek klien Rp 45 juta dan langganan produk Rp 6 juta, total Rp 51 juta.

```
Net burn = 78 - 51 = Rp 27 juta per bulan
```

Harga API model AI dan server cepat berubah. Angka 8 di atas hanya ilustrasi. Untuk usahamu, cek daftar harga yang terbaru dan hitung dari pemakaian nyata.

### Aturan menghitung burn

- Pakai kas yang benar-benar bergerak, bukan beban akuntansi. Penyusutan tidak masuk. Pembelian laptop masuk.
- Jangan masukkan pinjaman atau suntikan modal sebagai pemasukan operasi. Keduanya menambah saldo, tidak mengurangi burn.
- Cicilan pinjaman tetap uang keluar. Catat terpisah, tetapi ikut hitung saat menentukan runway.
- Ratakan biaya tahunan (sewa, lisensi) untuk melihat burn struktural, tetapi di proyeksi mingguan tulis pada tanggal bayar yang sebenarnya.
- Keluarkan kejadian sekali seumur hidup dari rata-rata, lalu tulis terpisah. Jangan sampai "kejadian sekali" muncul setiap bulan dengan nama berbeda.
- Kalau pendiri tidak mengambil gaji, hitung juga versi dengan gaji wajar. Runway yang hanya bertahan karena pendiri tidak makan adalah runway yang rapuh.

### Rata-rata berapa bulan

Burn satu bulan mudah menipu. Pakai rata-rata tiga bulan terakhir, lalu bandingkan dengan bulan terakhir saja. Kalau bulan terakhir jauh lebih tinggi karena ada rekrutmen baru, pakai angka baru. Rata-rata lama sudah tidak menggambarkan masa depan.

### Burn tetap dan burn yang bisa dimatikan

Pisahkan biaya menurut seberapa cepat bisa dihentikan:

| Kelompok | Contoh | Waktu untuk berhenti |
|---|---|---|
| Cepat | Iklan, langganan tool, kontraktor per tugas | Hari sampai minggu |
| Sedang | Kontrak layanan, sewa bulanan | Satu sampai tiga bulan |
| Lambat | Karyawan tetap, sewa tahunan, pinjaman | Berbulan-bulan dan ada biaya keluar |

Dua usaha dengan burn Rp 70 juta bisa sangat berbeda. Yang satu 60% biayanya bisa dimatikan dalam dua minggu. Yang lain 90% terikat. Yang pertama punya ruang gerak, yang kedua tidak.

## 3.4 Runway dan Tanggal Nol

**Runway** adalah perkiraan berapa bulan usaha masih bisa berjalan sebelum kas habis.

```
Runway (bulan) = Kas bebas / Net burn bulanan
```

Untuk Studio Kanvas:

| Dasar hitung | Kas (juta) | Net burn (juta) | Runway |
|---|---|---|---|
| Saldo bank | 180 | 27 | 6,7 bulan |
| Kas bebas | 130 | 27 | 4,8 bulan |
| Kas bebas, semua pemasukan berhenti | 130 | 78 | 1,7 bulan |

Tiga angka, tiga cerita. Yang pertama paling enak didengar. Yang kedua paling berguna untuk rencana. Yang ketiga menunjukkan seberapa besar ketergantungan pada pemasukan yang terus mengalir.

### Tanggal nol

Angka "4,8 bulan" mudah diabaikan. Tanggal tidak. **Zero cash date** adalah perkiraan tanggal kas bebas habis. Dari 1 Maret 2027, 4,8 bulan jatuh sekitar akhir Juli 2027. Tulis tanggal itu di papan atau di baris pertama laporan mingguan.

Kalau ada bantalan minimum, hitung juga **tanggal batas**, yaitu saat saldo menyentuh bantalan. Itu tanggal yang lebih relevan, karena setelahnya kamu sudah berada di zona darurat.

```
Runway sampai bantalan = (Kas bebas - Bantalan) / Net burn
```

Dengan bantalan Rp 39 juta (sekitar setengah bulan gross burn, contoh saja), runway Studio Kanvas menjadi (130 - 39) / 27 = 3,4 bulan.

### Mengapa rumus sederhana menyesatkan

Rumus di atas menganggap net burn tetap. Kenyataannya:

- Pemasukan tumbuh atau menyusut.
- Biaya cenderung naik, terutama setelah rekrutmen.
- Menutup usaha juga butuh uang: pesangon, sisa sewa, kewajiban kepada pelanggan yang sudah membayar. Ketentuan ketenagakerjaan dan pajaknya bergantung aturan yang berlaku, cek aturan terbaru.
- Pemasukan menggumpal, sehingga saldo bisa menyentuh nol jauh sebelum "rata-rata" mengatakan demikian.

Jadi pakai rumus sederhana sebagai termometer cepat, dan proyeksi mingguan sebagai alat keputusan.

## 3.5 Default Alive atau Default Dead

Paul Graham, salah satu pendiri Y Combinator, menulis esai pada 2015 berjudul "Default Alive or Default Dead?". Pertanyaannya: dengan biaya seperti sekarang dan pertumbuhan pendapatan seperti sekarang, apakah usaha akan mencapai titik impas **sebelum** uangnya habis, tanpa dana baru? Kalau ya, usaha itu **default alive**. Kalau tidak, **default dead**, dan ia hidup hanya jika ada perubahan atau ada yang menyelamatkan.

Ini pertanyaan yang lebih tajam daripada runway, karena memasukkan arah perjalanan, bukan hanya posisi sekarang.

### Menghitung untuk Studio Kanvas

Anggap biaya tetap Rp 78 juta, pendapatan proyek tetap Rp 45 juta, dan langganan mulai dari Rp 6 juta lalu **bertambah Rp 2 juta setiap bulan** (ilustrasi terpisah). Net burn pada bulan ke-n:

```
Net burn bulan n = 78 - 45 - (6 + 2n) = 27 - 2n   (juta rupiah)
```

| Bulan ke | Langganan | Net burn | Sisa kas bebas |
|---|---|---|---|
| 1 | 8 | 25 | 105 |
| 2 | 10 | 23 | 82 |
| 3 | 12 | 21 | 61 |
| 4 | 14 | 19 | 42 |
| 5 | 16 | 17 | 25 |
| 6 | 18 | 15 | 10 |
| 7 | 20 | 13 | (3) |

Kas habis di bulan ketujuh. Titik impas baru tercapai di bulan ke-14, dan total kas yang dibakar sampai saat itu Rp 169 juta, sedangkan yang tersedia Rp 130 juta. Kekurangannya Rp 39 juta, belum termasuk bantalan. Studio Kanvas **default dead**, walaupun produknya tumbuh setiap bulan.

Sekarang ubah satu hal: langganan bertambah Rp 3 juta per bulan.

| Bulan ke | Langganan | Net burn | Sisa kas bebas |
|---|---|---|---|
| 1 | 9 | 24 | 106 |
| 2 | 12 | 21 | 85 |
| 3 | 15 | 18 | 67 |
| 4 | 18 | 15 | 52 |
| 5 | 21 | 12 | 40 |
| 6 | 24 | 9 | 31 |
| 7 | 27 | 6 | 25 |
| 8 | 30 | 3 | 22 |
| 9 | 33 | 0 | 22 |

Impas di bulan ke-9 dengan sisa terendah Rp 22 juta. **Default alive**, dengan margin yang tipis.

Selisih Rp 1 juta per bulan dalam laju pertumbuhan membalikkan nasib. Itu sebabnya asumsi pertumbuhan harus diambil dari data aktual, bukan harapan.

### Pertumbuhan persentase

Ada yang memodelkan pertumbuhan dalam persen. Kalau langganan tumbuh 15% per bulan dari Rp 6 juta, kas habis di bulan keenam (sisa minus Rp 7,6 juta), padahal secara teori impas baru tercapai sekitar bulan ke-13 dengan kebutuhan dana kumulatif sekitar Rp 196 juta. Pertumbuhan persentase terlihat mengesankan di ujung grafik, tetapi bagian awalnya lambat, dan bagian awal itulah yang harus kamu bayar. Berhati-hatilah dengan kurva yang baru menjadi bagus setelah uangmu habis.

### Tuas untuk berpindah dari dead ke alive

| Tuas | Contoh | Kecepatan efek |
|---|---|---|
| Kurangi biaya | Hentikan kontraktor dan iklan yang tidak terbukti | Cepat |
| Naikkan pendapatan proyek | Tambah satu klien retainer | Sedang |
| Percepat kas | Minta DP lebih besar, tagih lebih cepat | Cepat |
| Naikkan harga langganan | Uji pada pelanggan baru | Sedang |
| Percepat pertumbuhan produk | Perbaiki retensi dan penjualan (lihat bab 2) | Lambat dan tidak pasti |
| Tambah dana | Utang (bab 4) atau ekuitas (bab 5) | Lambat dan tidak dijamin |

Perhatikan bahwa dua tuas yang paling sering dibicarakan pendiri (pertumbuhan dan dana baru) adalah dua yang paling tidak bisa dikendalikan.

## 3.6 Proyeksi Kas Mingguan untuk Usaha Rintisan

C03 bab 7 sudah mengajarkan proyeksi 13 minggu dengan metode langsung: satu kolom per minggu, saldo awal dari rekening, pemasukan dicatat saat diperkirakan diterima, lalu diperbarui bergulir setiap minggu. Kita tidak mengulang dasarnya. Yang berbeda pada usaha rintisan:

- Pemasukan sedikit sumbernya, sehingga satu klien bisa mengubah seluruh gambar.
- Riwayat data pendek, sehingga asumsi harus lebih eksplisit dan lebih sering diuji.
- Tujuannya bukan hanya menghindari saldo negatif, tetapi menentukan kapan keputusan besar harus diambil.

### Proyeksi Studio Kanvas

Asumsi (ilustrasi terpisah), saldo awal Rp 180 juta per 1 Maret 2027:

| Pos | Asumsi |
|---|---|
| Termin proyek diterima | Minggu 2: 22; minggu 5: 18; minggu 7: 25; minggu 10: 20; minggu 13: 15 (juta) |
| Langganan | Rp 1,5 juta per minggu, naik bertahap sampai 1,9 |
| Gaji | Rp 45 juta di minggu 4, 8, dan 13 |
| Kontraktor | Rp 5 juta di minggu 2, 6, dan 10 |
| Server dan API | Rp 2 juta per minggu |
| Sewa | Rp 12 juta di minggu 1, untuk tiga bulan |
| Gaji dan pajak terutang | Rp 10 juta di minggu 1 |
| Pemasaran dan lain-lain | Rp 2,7 juta per minggu |

| Minggu | Proyek | Langganan | Total masuk | Total keluar | Saldo akhir |
|---|---|---|---|---|---|
| 1 | 0 | 1,5 | 1,5 | 26,7 | 154,8 |
| 2 | 22 | 1,5 | 23,5 | 9,7 | 168,6 |
| 3 | 0 | 1,5 | 1,5 | 4,7 | 165,4 |
| 4 | 0 | 1,5 | 1,5 | 49,7 | 117,2 |
| 5 | 18 | 1,6 | 19,6 | 4,7 | 132,1 |
| 6 | 0 | 1,6 | 1,6 | 9,7 | 124,0 |
| 7 | 25 | 1,7 | 26,7 | 4,7 | 146,0 |
| 8 | 0 | 1,7 | 1,7 | 49,7 | 98,0 |
| 9 | 0 | 1,7 | 1,7 | 4,7 | 95,0 |
| 10 | 20 | 1,8 | 21,8 | 9,7 | 107,1 |
| 11 | 0 | 1,8 | 1,8 | 4,7 | 104,2 |
| 12 | 0 | 1,8 | 1,8 | 4,7 | 101,3 |
| 13 | 15 | 1,9 | 16,9 | 49,7 | 68,5 |

Total masuk Rp 121,6 juta, total keluar Rp 233,1 juta, saldo turun Rp 111,5 juta dalam satu kuartal.

### Membaca hasilnya

Rata-rata penurunan sekitar Rp 37 juta per bulan, jauh di atas net burn "struktural" Rp 27 juta. Mengapa? Termin proyek yang benar-benar dijadwalkan hanya Rp 100 juta dalam tiga bulan, atau sekitar Rp 33 juta per bulan, bukan Rp 45 juta. Ada juga pembayaran utang gaji dan pajak di minggu pertama. Angka rata-rata yang dipakai di 3.4 ternyata terlalu optimistis.

Inilah nilai proyeksi mingguan: ia memaksa setiap rupiah pemasukan punya nama klien dan tanggal. Rata-rata tidak pernah dipaksa begitu.

Perhatikan juga bahwa saldo Rp 68,5 juta di akhir minggu 13 masih mengandung uang muka yang pekerjaannya mungkin belum selesai. Lacak kas bebas sebagai baris tambahan, bukan hanya saldo bank.

### Susunan spreadsheet yang disarankan

Buat empat lembar:

1. **Asumsi**: semua angka yang bisa berubah, masing-masing dengan sumber dan tanggal diperbarui.
2. **Pemasukan**: satu baris per klien atau sumber, dengan tanggal perkiraan dan tingkat keyakinan.
3. **Pengeluaran**: satu baris per pos, dengan tanggal bayar.
4. **Ringkasan**: saldo awal, masuk, keluar, saldo akhir, kas bebas, dan bantalan per minggu.

Jangan menulis angka langsung di dalam rumus. Kalau harga API berubah, kamu cukup mengubah satu sel. Sebagai orang sistem informasi, anggap spreadsheet ini kode: pisahkan data dari logika, beri nama yang jelas, dan sediakan pemeriksaan otomatis, misalnya saldo awal ditambah total masuk dikurangi total keluar harus sama dengan saldo akhir.

## 3.7 Pemasukan dengan Tingkat Keyakinan

Kesalahan paling mahal dalam proyeksi adalah mencampur uang pasti dan uang harapan dalam satu angka. Pisahkan.

| Tingkat | Arti | Contoh | Perlakuan di proyeksi dasar |
|---|---|---|---|
| Pasti | Kontrak ditandatangani, pekerjaan sudah diterima, tagihan terbit | Termin yang jatuh tempo | Masuk penuh, pada tanggal realistis |
| Kemungkinan besar | Kontrak ada, termin bergantung pada serah terima | Termin proyek berjalan | Masuk, dengan cadangan terlambat |
| Mungkin | Negosiasi lanjut, belum tanda tangan | Proposal yang diterima baik | Hanya di skenario optimistis |
| Harapan | Percakapan awal | "Nanti kita kabari" | Tidak masuk sama sekali |

Sebagian tim memakai cara berbobot: nilai proyek dikalikan peluang menang. Proposal Rp 40 juta berpeluang 30% dihitung Rp 12 juta. Cara ini berguna untuk melihat pipeline besar secara statistik, tetapi berbahaya untuk usaha dengan sedikit proyek. Kenyataannya kamu akan menerima Rp 40 juta atau nol, tidak pernah Rp 12 juta. Untuk proyeksi kas usaha kecil, lebih aman memakai aturan tingkat di atas.

### Tanggal bayar, bukan tanggal tagih

Ambil data riwayat: untuk tiap klien, berapa hari rata-rata dari tagihan terbit sampai uang masuk. Klien korporasi dengan proses persetujuan berlapis sering membayar lebih lama daripada yang tertulis. Kalau tidak punya data, anggap terlambat beberapa minggu dan lihat apa yang terjadi. Soal penagihan dan kebijakan kredit sudah dibahas di C03 bab 7.

### Konsentrasi

Hitung porsi pemasukan dari klien terbesar. Kalau satu klien menyumbang separuh, maka runway-mu sebenarnya adalah dua angka: dengan klien itu dan tanpa klien itu. Laporkan keduanya.

## 3.8 Skenario dan Pemicu

### Empat ujian untuk Studio Kanvas

| Skenario | Saldo minggu 13 (juta) |
|---|---|
| Dasar | 68,5 |
| Semua termin proyek terlambat 3 minggu | 53,5 |
| Langganan hanya 70% dari rencana | 62,0 |
| Biaya server dan API dua kali lipat | 42,5 |
| Ketiganya bersamaan | 21,0 |

Pada skenario terlambat, termin minggu 13 bergeser keluar dari horizon proyeksi. Di semua skenario saldo terendah jatuh di minggu 13, artinya penurunan belum berhenti saat proyeksi berakhir. Proyeksi yang paling rendah di ujung adalah tanda bahwa kamu harus melihat lebih jauh.

Biaya API dua kali lipat berdampak lebih besar daripada penjualan langganan yang meleset. Untuk produk AI, biaya variabel per pemakaian bisa naik justru ketika pengguna makin aktif. Kaitkan ini dengan contribution margin di bab 2, dan dengan pembahasan ekonomi AI di AIM2. Harga dan model AI berubah cepat, jadi cek yang terbaru setiap kali memperbarui asumsi.

### Pemicu keputusan

Skenario tanpa tindakan hanya membuat cemas. **Pemicu** (trigger) adalah kondisi terukur yang sudah disepakati akan memulai tindakan tertentu. Kesepakatan dibuat saat kepala dingin.

| Pemicu | Tindakan | Penanggung jawab | Tenggat |
|---|---|---|---|
| Runway kas bebas di bawah 6 bulan | Bekukan rekrutmen, mulai opsi pendanaan | Pendiri | 1 minggu |
| Runway di bawah 4 bulan | Hentikan pengeluaran cepat: iklan, kontraktor, tool tidak terpakai | Pendiri dan keuangan | 3 hari |
| Runway di bawah 3 bulan | Putuskan struktur tim dan fokus produk | Seluruh pendiri | 2 minggu |
| Termin besar terlambat lebih dari 14 hari | Eskalasi ke klien, tahan pekerjaan sesuai kontrak | Penanggung jawab klien | Segera |
| Biaya API per pelanggan melebihi batas | Atur batas pemakaian atau ubah harga | Pemimpin produk | 1 minggu |

Angka 6, 4, dan 3 bulan hanya contoh. Tentukan sendiri menurut seberapa cepat kamu bisa bertindak dan seberapa lama dana baru bisa diperoleh.

Tulis juga **pemicu positif**. Misalnya, "kalau retensi pelanggan bulan ketiga di atas angka tertentu dan runway di atas 9 bulan, baru rekrut satu orang penjualan". Ini mencegah kabar baik sesaat langsung menjadi biaya tetap.

## 3.9 Menghitung Mundur Tenggat

Dana baru tidak datang pada hari kamu memintanya. Prosesnya bisa berbulan-bulan, baik untuk pinjaman bank maupun investor, dan lamanya sangat bervariasi (cek yang terbaru dengan bertanya kepada orang yang baru menjalaninya). Proses juga bisa gagal. Jadi tenggatnya dihitung mundur dari tanggal nol.

```
Tenggat mulai = Tanggal nol - Lama proses dana - Waktu cadangan - Waktu untuk rencana B
```

Contoh Studio Kanvas. Tanggal nol akhir Juli 2027. Asumsikan proses dana empat bulan, cadangan satu bulan, dan rencana B (memangkas biaya sampai impas) butuh dua bulan supaya efeknya terasa. Totalnya tujuh bulan. Dihitung mundur dari akhir Juli, tenggat mulainya jatuh di sekitar akhir Desember 2026, sebelum 1 Maret 2027.

Artinya Studio Kanvas **sudah terlambat** untuk mengandalkan dana baru. Rencana B harus berjalan sekarang, dan pencarian dana menjadi usaha sampingan, bukan sandaran.

### Posisi tawar

Waktu juga menentukan syarat yang kamu dapat. Pendiri dengan 12 bulan runway bisa menolak tawaran buruk. Pendiri dengan 6 minggu akan menandatangani hampir apa saja. Ini berlaku untuk bunga dan jaminan pinjaman (bab 4) maupun klausul investor (bab 7).

### Berapa banyak dana yang dicari

```
Dana dibutuhkan = Total burn sampai tonggak berikutnya + Bantalan - Kas bebas
```

**Tonggak** (milestone) adalah pencapaian yang mengubah posisi usaha, misalnya impas, atau bukti retensi yang cukup untuk membuat pendanaan berikutnya masuk akal. Pada skenario pertumbuhan Rp 2 juta, total burn sampai impas Rp 169 juta. Dengan bantalan Rp 39 juta dan kas bebas Rp 130 juta:

```
169 + 39 - 130 = Rp 78 juta
```

Lalu tambahkan cadangan karena asumsi bisa meleset. Berapa besarnya bergantung pada ketidakpastianmu, bukan pada rumus.

## 3.10 Menurunkan Burn dengan Benar

Ketika pemicu menyala, urutan tindakan penting.

1. **Kumpulkan uang yang sudah menjadi hakmu.** Tagih piutang, kirim tagihan yang tertunda, selesaikan serah terima yang menahan termin.
2. **Hentikan kebocoran.** Langganan tool yang tidak dipakai, server yang menganggur, iklan tanpa hasil terukur.
3. **Ubah waktu pembayaran.** Bicarakan termin dengan supplier sebelum jatuh tempo, bukan sesudahnya.
4. **Ubah syarat penjualan.** DP lebih besar, pembayaran tahunan di muka dengan potongan yang dihitung dengan cermat.
5. **Kurangi lingkup.** Matikan produk atau fitur yang menyerap biaya tanpa bukti permintaan.
6. **Sesuaikan biaya orang.** Paling berat, paling berdampak, dan paling butuh kejelasan serta kepatuhan hukum. Cek aturan ketenagakerjaan terbaru.

### Satu pemotongan yang cukup

Banyak pemimpin memotong sedikit, berharap, lalu memotong lagi. Tim menjadi tidak percaya dan yang terbaik pergi lebih dulu. Kalau perhitungan menunjukkan perlu pemotongan besar, lakukan sekali dengan ukuran yang memadai, jelaskan alasannya dengan jujur, dan hormati orang yang terdampak. Ini soal kepemimpinan sebanyak soal angka (lihat C09).

### Yang jangan dipotong sembarangan

Biaya yang menjaga pemasukan: orang yang melayani klien utama, keamanan data, dan pemeliharaan produk yang dipakai pelanggan berbayar. Memotong di sini menurunkan burn bulan ini dan pendapatan bulan depan.

### Biaya sebenarnya satu rekrutan

Sebelum menambah orang, hitung dampak penuhnya. Anggap gaji Rp 12 juta per bulan (ilustrasi terpisah). Tambahkan tunjangan hari raya, iuran jaminan sosial (cek aturan terbaru), perangkat, lisensi, dan waktu pelatihan. Misalkan biaya penuhnya sekitar Rp 15 juta per bulan. Pada Studio Kanvas, net burn naik dari 27 menjadi 42 dan runway kas bebas turun dari 4,8 menjadi 3,1 bulan. Satu keputusan menghilangkan sekitar 1,7 bulan hidup. Pertanyaannya bukan "apakah kita butuh orang ini", melainkan "apakah orang ini menghasilkan cukup sebelum 1,7 bulan itu dibutuhkan".

### Memperbaiki model pendapatan

Menurunkan burn bukan hanya soal memotong. Cara kamu ditagih dan menagih juga menentukan kapan uang datang.

| Perubahan | Pengaruh pada kas | Yang harus diwaspadai |
|---|---|---|
| DP proyek dari 30% menjadi 50% | Uang datang sebelum biaya keluar | Sebagian klien menolak, dan DP membawa janji |
| Termin per tahap kecil, bukan satu di akhir | Jeda antar pemasukan lebih pendek | Serah terima tiap tahap harus jelas |
| Retainer bulanan | Pemasukan lebih teratur | Lingkup kerja mudah melebar |
| Langganan tahunan dibayar di muka | Kas besar di awal | Kewajiban layanan setahun penuh |
| Pesanan lilin musiman dengan DP | Bahan dibiayai pembeli | Kapasitas produksi harus cukup |

Uji perubahan ini pada pelanggan baru lebih dulu. Mengubah syarat pelanggan lama secara mendadak bisa memperburuk pemasukan yang sedang ingin kamu amankan.

## 3.11 Ritual Kas Mingguan dan Delegasi

Proyeksi yang tidak diperbarui lebih berbahaya daripada tidak ada proyeksi, karena memberi rasa aman palsu.

### Agenda 30 menit

1. Saldo rekening dan kas fisik hari ini, dicocokkan dengan catatan.
2. Minggu lalu: rencana lawan aktual, selisih di atas batas tertentu dijelaskan.
3. Pemasukan 4 minggu ke depan: apa yang bergeser tingkat keyakinannya.
4. Pengeluaran besar 4 minggu ke depan.
5. Runway kas bebas, tanggal nol, dan status pemicu.
6. Satu sampai tiga tindakan dengan nama penanggung jawab.

### Laporan satu halaman

| Ukuran | Minggu ini | Minggu lalu |
|---|---|---|
| Saldo bank | | |
| Kas bebas | | |
| Net burn rata-rata 3 bulan | | |
| Runway kas bebas (bulan) | | |
| Tanggal nol | | |
| Piutang lewat jatuh tempo | | |
| Porsi pemasukan klien terbesar | | |

### Apa yang didelegasikan

Pencatatan, rekonsiliasi, pembaruan spreadsheet, dan penagihan rutin bisa didelegasikan. Yang tidak: menyetujui asumsi pemasukan, memutuskan saat pemicu menyala, dan menyampaikan kabar buruk kepada tim atau investor.

Tetapkan juga pengendalian sederhana: orang yang mencatat pembayaran sebaiknya bukan satu-satunya orang yang bisa mengirim uang, dan mutasi bank dilihat langsung oleh pemimpin secara berkala.

### Burn multiple

Untuk produk berlangganan, ada ukuran tambahan yang dipopulerkan investor David Sacks, **burn multiple**:

```
Burn multiple = Net burn periode / Tambahan pendapatan berulang tahunan (net new ARR) periode yang sama
```

**ARR** (annual recurring revenue) adalah pendapatan berulang yang disetahunkan. Makin kecil burn multiple, makin sedikit uang dibakar untuk tiap rupiah pendapatan berulang baru. Contoh ilustrasi terpisah: dalam satu kuartal net burn Rp 81 juta dan langganan bulanan naik dari Rp 6 juta menjadi Rp 12 juta, sehingga ARR naik Rp 72 juta. Burn multiple 81 / 72 = 1,1. Hati-hati, ukuran ini tidak cocok bila sebagian besar pemasukan berasal dari proyek, karena net burn-nya sudah dibantu uang proyek. Patokan "bagus" atau "buruk" yang beredar berubah mengikuti iklim pendanaan, jadi cek yang terbaru dan jangan jadikan satu angka sebagai vonis.

### Runway di usaha keluarga

Lini baru di dalam usaha lama, misalnya lilin aromaterapi di Pelita Jaya, juga perlu runway, walaupun namanya tidak disebut begitu. Tetapkan **anggaran percobaan**: berapa kas yang boleh dibakar lini baru, sampai kapan, dan tanda apa yang menghentikannya. Contoh ilustrasi terpisah: maksimum Rp 18 juta selama enam bulan, dengan net burn rencana Rp 3 juta per bulan, dan dihentikan bila di bulan keempat belum ada pesanan ulang dari minimal lima pembeli. Kas usaha inti Pelita Jaya per 31 Januari 2027 adalah Rp 52,7 juta, dan proyeksi di C03 menunjukkan saldo bisa turun tajam di masa ramai. Anggaran percobaan harus diuji terhadap minggu terburuk, bukan terhadap saldo hari ini.

Manfaatnya dua. Usaha inti terlindungi, dan percakapan antara Dina dan Pak Hasan berpindah dari "setuju atau tidak" menjadi "berapa dan sampai kapan".

### Dari nol: proyeksi pertamamu dalam satu akhir pekan

Kalau belum pernah membuat proyeksi, jangan menunggu pembukuan sempurna. Kerjakan dalam urutan ini:

1. Unduh mutasi rekening tiga bulan terakhir dan hitung kas tunai.
2. Beri setiap transaksi satu kategori. Delapan sampai sepuluh kategori cukup.
3. Tandai transaksi pribadi dan keluarkan dari burn usaha, tetapi tetap tulis sebagai prive bila memang rutin terjadi.
4. Tulis semua yang sudah pasti akan dibayar dalam 13 minggu ke depan: gaji, sewa, cicilan, tagihan supplier, pajak.
5. Tulis pemasukan per nama, dengan tingkat keyakinan.
6. Hitung saldo per minggu dan lingkari minggu terendah.
7. Catat tiga hal yang tidak kamu ketahui, lalu cari tahu minggu itu juga.

Versi pertama pasti salah di banyak tempat. Itu tidak apa-apa. Setiap minggu selisih antara rencana dan aktual memberi tahu asumsi mana yang perlu diperbaiki. Ukur ketelitianmu secara sederhana: selisih saldo akhir rencana dan aktual untuk empat minggu ke depan. Kalau selisih itu mengecil dari bulan ke bulan, proyeksimu mulai bisa dipakai untuk memutuskan.

Untuk usaha yang pencatatannya masih di kepala orang tua atau di nota yang tercecer, mulai dari buku kas harian seperti di C01 bab 1. Cara bertanya juga penting. "Ayah biasanya beli bahan kapan dan berapa?" jauh lebih mudah dijawab daripada "berapa arus kas kita?".

## 3.12 Contoh Terpadu: Rencana B Studio Kanvas

Kita gabungkan alat bab ini menjadi satu keputusan. Semua angka tetap ilustrasi terpisah.

### Keadaan awal

Kas bebas Rp 130 juta, gross burn Rp 78 juta, pendapatan proyek Rp 45 juta, langganan Rp 6 juta yang bertambah Rp 2 juta per bulan. Hasil uji di 3.5: default dead, kas habis di bulan ketujuh. Proyeksi mingguan di 3.6 bahkan menunjukkan pemasukan proyek kuartal ini lebih rendah daripada rata-rata. Tenggat mencari dana sudah lewat.

### Pilihan

Sinta, pendiri yang memegang keuangan, menyusun tiga pilihan dan tidak langsung mengusulkan satu.

| Pilihan | Isi | Yang dipertaruhkan |
|---|---|---|
| A. Teruskan | Biaya tetap, berharap pertumbuhan naik atau dana datang | Seluruh usaha |
| B. Potong biaya cepat | Hentikan kontraktor (10) dan iklan (6), biaya menjadi 62 | Pertumbuhan produk mungkin melambat |
| C. Hentikan produk | Kembali menjadi studio jasa penuh | Peluang produk hilang |

### Menguji pilihan B

Kalau pertumbuhan langganan tetap Rp 2 juta per bulan, net burn pada bulan ke-n menjadi 62 - 45 - (6 + 2n), yaitu 11 - 2n. Burn lima bulan pertama 9, 7, 5, 3, dan 1. Totalnya Rp 25 juta, kas terendah Rp 105 juta, dan impas tercapai di bulan ke-6.

Tetapi menghentikan iklan bisa memperlambat pertumbuhan. Kalau tambahan langganan tinggal Rp 1 juta per bulan, net burn menjadi 11 - n. Impas tercapai di bulan ke-11, total yang dibakar Rp 55 juta, dan kas terendah Rp 75 juta. **Masih default alive**, bahkan dengan pertumbuhan separuh.

### Keputusan

Tim memilih B, dengan dua syarat yang ditulis:

1. Pendapatan proyek minimal Rp 40 juta per bulan dihitung rata-rata tiga bulan. Kalau di bawah itu, hitungan diulang.
2. Iklan boleh dihidupkan lagi dalam porsi kecil hanya bila biaya memperoleh pelanggan dan payback-nya memenuhi batas yang disepakati (bab 2), dan runway kas bebas di atas 9 bulan.

Perhatikan syarat pertama. Seluruh hitungan bertumpu pada proyek Rp 45 juta. Kalau proyek turun ke Rp 33 juta seperti yang terlihat di proyeksi mingguan, net burn pilihan B naik Rp 12 juta di setiap bulan. Dengan pertumbuhan Rp 2 juta, burn menjadi 23 - 2n, total sampai impas Rp 121 juta, dan kas tinggal Rp 9 juta di titik terendah. Secara teknis masih hidup, secara praktis tanpa bantalan. Karena itu tugas paling mendesak setelah memotong biaya adalah mengamankan proyek.

### Pelajaran

Keputusan yang baik di sini bukan hasil ramalan yang tepat. Ia hasil dari mengetahui asumsi mana yang menentukan, lalu menjaganya.

## 3.13 Membicarakan Kas dengan Jujur

Angka kas memengaruhi hidup orang. Cara menyampaikannya bagian dari kepemimpinan.

### Dengan rekan pendiri

Sepakati sejak awal satu sumber angka. Dua pendiri dengan dua spreadsheet akan berdebat soal data, bukan soal keputusan. Tulis juga apa yang terjadi kalau salah satu tidak sanggup lagi bekerja tanpa gaji.

### Dengan tim

Tim tidak perlu setiap angka, tetapi mereka berhak tidak disesatkan tentang pekerjaannya. Sampaikan apa yang diketahui, apa yang belum, apa yang sedang dikerjakan, dan kapan kabar berikutnya. Jangan menjanjikan "semua aman" kalau proyeksimu berkata lain. Kepercayaan yang rusak di masa sulit lama pulihnya.

### Dengan keluarga

Di usaha keluarga, kas usaha dan kebutuhan rumah saling bersentuhan. Sampaikan dalam bahasa sehari-hari: "Kalau pembeli besar telat sebulan, uang bahan kurang sekian, dan ini yang akan kita tunda." Kalimat itu lebih berguna daripada lembar rasio.

### Dengan investor atau pemberi pinjaman

Kirim kabar rutin, termasuk yang buruk, disertai rencana. Kabar yang datang dua bulan sebelum kas habis masih bisa ditindaklanjuti. Kabar yang datang dua minggu sebelumnya hanya bisa disesali. Data room dan cerita angkanya dibahas di bab 8.

### Batas yang tidak boleh dilewati

Ketika kas menipis, godaan untuk menerima uang muka pelanggan yang kemungkinan tidak akan bisa dilayani menjadi besar. Jangan. Menerima pembayaran untuk janji yang kamu tahu sulit dipenuhi memindahkan kerugianmu kepada orang lain, dan bisa punya akibat hukum (lihat C11, cek aturan terbaru). Hal serupa berlaku untuk pesanan kepada supplier yang kamu tahu tidak akan bisa dibayar.

## 3.14 Studi Kasus

### Kasus 1: Airbnb pada 2020

Saat pandemi COVID-19 membuat perjalanan anjlok pada awal 2020, pemesanan Airbnb turun drastis. Perusahaan menghimpun sekitar US$2 miliar dalam bentuk utang dan ekuitas pada April 2020, lalu pada Mei 2020 memberhentikan sekitar seperempat karyawannya, serta memangkas pemasaran dan menghentikan sejumlah proyek di luar inti. Akhir tahun itu juga perusahaan melantai di bursa.

Pertanyaan diskusi:

- Tindakan mana yang mengurangi burn, dan mana yang menambah kas?
- Mengapa dilakukan keduanya, bukan salah satu?
- Perusahaan besar punya akses dana yang tidak dimiliki usahamu. Apa padanan realistisnya untuk usaha tiga orang?

Jangan menyimpulkan bahwa setiap krisis bisa diatasi dengan cara ini. Kamu melihat yang selamat.

### Kasus 2: Quibi

Quibi, layanan video pendek untuk ponsel, menghimpun sekitar US$1,75 miliar sebelum diluncurkan pada April 2020. Sekitar enam bulan kemudian perusahaan mengumumkan penutupan. Penyebabnya diperdebatkan: waktu peluncuran saat pandemi, permintaan yang lemah, dan pilihan produk. Untuk bab ini pelajarannya satu: kas yang sangat besar tidak menggantikan bukti permintaan. Dengan biaya konten yang tinggi, dana besar pun punya tanggal nol.

Pertanyaan diskusi: eksperimen murah apa yang seharusnya bisa dilakukan sebelum biaya besar dikeluarkan? Hubungkan dengan ENT1 tentang MVP.

### Kasus 3: Studio Kanvas dan klien yang menunda (fiktif)

Di minggu ke-4, klien terbesar Studio Kanvas memberi tahu bahwa termin Rp 25 juta (dijadwalkan minggu 7) mundur ke minggu 12 karena pergantian pejabat di pihak mereka. Termin minggu 10 sebesar Rp 20 juta juga menunggu serah terima yang bergantung pada orang yang sama. Sementara itu, produk AI sedang mendapat liputan dan salah satu pendiri, Raka, ingin merekrut satu developer.

Tim berdebat. Raka berkata momentum tidak boleh disia-siakan. Sinta, pendiri yang memegang keuangan, menunjukkan proyeksi: saldo akan turun jauh di bawah rencana, dan dengan rekrutan baru tanggal nol maju lebih dari satu bulan. Mereka sepakat memakai pemicu yang sudah ditulis: runway di bawah 4 bulan berarti rekrutmen beku. Liputan media diperlakukan sebagai kesempatan menjual paket tahunan dengan pembayaran di muka kepada pelanggan yang antusias, bukan sebagai alasan menambah biaya tetap.

Pertanyaan diskusi:

- Apa nilai pemicu yang ditulis sebelum perdebatan terjadi?
- Risiko apa yang dibawa pembayaran tahunan di muka, mengingat 3.2?
- Informasi apa yang perlu diminta dari klien yang menunda?

## 3.15 Kesalahan Umum

- **Menghitung runway dari saldo bank mentah.** Kurangi dulu uang muka dan kewajiban dekat.
- **Memakai pemasukan harapan di proyeksi dasar.** Harapan hanya boleh ada di skenario optimistis.
- **Menganggap net burn tetap.** Rekrutmen, sewa, dan biaya pemakaian mengubahnya.
- **Memakai rata-rata bulanan untuk keputusan mingguan.** Saldo bisa nol di tengah bulan.
- **Menunggu runway pendek baru mencari dana.** Proses dana lebih lama daripada dugaan dan bisa gagal.
- **Memperlakukan pinjaman atau modal baru sebagai pendapatan.** Ia menunda masalah burn, tidak menyelesaikannya.
- **Memotong bertahap tanpa akhir.** Merusak kepercayaan dan tidak menghemat cukup.
- **Mengabaikan biaya menutup atau mengecil.** Menurunkan biaya juga butuh kas.
- **Tidak memisahkan lini baru dari usaha inti.** Kerugian percobaan tersembunyi di angka gabungan.
- **Proyeksi dibuat sekali.** Proyeksi adalah proses, bukan dokumen.

## Rangkuman

- Di usaha rintisan, kas adalah waktu untuk belajar.
- Kas bebas adalah saldo dikurangi uang muka yang belum dikerjakan, kewajiban dekat, dan dana terikat.
- Gross burn menunjukkan ketergantungan pada pemasukan. Net burn menunjukkan kecepatan turun saat ini.
- Runway = kas bebas dibagi net burn. Ubah menjadi tanggal.
- Uji default alive: apakah impas tercapai sebelum kas habis, tanpa dana baru.
- Proyeksi mingguan memaksa setiap pemasukan punya nama, tanggal, dan tingkat keyakinan.
- Pemicu yang disepakati sebelumnya mengubah kecemasan menjadi tindakan.
- Tenggat mencari dana dihitung mundur dari tanggal nol, termasuk waktu untuk rencana B.
- Ritual mingguan bisa dibantu tim, keputusan tetap di tangan pemimpin.

## Glosarium

- **ARR (annual recurring revenue)**: pendapatan berulang yang disetahunkan.
- **Bantalan minimum**: saldo terendah yang disepakati tidak boleh ditembus.
- **Burn multiple**: net burn dibagi tambahan ARR pada periode yang sama.
- **Default alive / default dead**: apakah usaha mencapai impas sebelum kas habis dengan lintasan sekarang.
- **Gross burn**: seluruh kas keluar operasi per bulan.
- **Kas bebas**: kas setelah dikurangi bagian yang sudah punya kewajiban.
- **Net burn**: kas keluar operasi dikurangi kas masuk dari pelanggan.
- **Pemicu (trigger)**: kondisi terukur yang memulai tindakan yang sudah disepakati.
- **Runway**: perkiraan lama kas bertahan.
- **Tonggak (milestone)**: pencapaian yang mengubah posisi atau peluang pendanaan usaha.
- **Zero cash date**: perkiraan tanggal kas habis.

## Soal Latihan

### A. Konsep

1. Mengapa usaha yang laba rugi-nya positif masih bisa gagal membayar gaji? Beri dua mekanisme.
2. Apa beda gross burn dan net burn, dan pertanyaan apa yang dijawab masing-masing?
3. Mengapa uang muka pelanggan dikurangkan saat menghitung kas bebas, padahal uangnya sudah ada di rekening?
4. Jelaskan default alive dengan kata-katamu sendiri, dan mengapa ia lebih informatif daripada runway.
5. Mengapa pemasukan berbobot peluang berbahaya untuk usaha dengan sedikit proyek?

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah.

6. Usaha Rimbun punya saldo Rp 240 juta. Di dalamnya ada uang muka belum dikerjakan Rp 50 juta dan pajak terutang Rp 10 juta. Kas keluar Rp 90 juta per bulan, kas masuk pelanggan Rp 60 juta. Hitung kas bebas, gross burn, net burn, runway kas bebas, dan runway bila seluruh pemasukan berhenti.
7. Dengan data soal 6, usaha merekrut satu orang berbiaya penuh Rp 15 juta per bulan. Berapa runway baru, dan berapa bulan hidup yang "dibeli" oleh keputusan itu?
8. Sebuah produk punya biaya tetap Rp 50 juta per bulan, pendapatan proyek Rp 20 juta, dan langganan Rp 10 juta yang bertambah Rp 4 juta setiap bulan mulai bulan pertama. Kas bebas Rp 60 juta. Susun tabel bulanan sampai impas. Default alive atau dead? Berapa dana minimum, di luar bantalan, supaya kas tidak negatif?
9. Saldo awal Rp 80 juta. Masuk per minggu (juta) selama enam minggu: 5, 30, 4, 4, 4, 25. Keluar: 10, 8, 8, 55, 8, 45. Hitung saldo akhir tiap minggu dan sebutkan minggu terendah. Lalu geser pemasukan Rp 30 juta di minggu 2 ke minggu 5 dan hitung ulang.
10. Tanggal nol sebuah usaha 31 Oktober. Proses dana 5 bulan, cadangan 1 bulan, rencana B butuh 2 bulan. Kapan paling lambat mulai? Apa yang kamu lakukan bila hari ini 1 Mei?

### C. Kasus

11. Kamu pendiri Studio Kanvas pada akhir minggu ke-4 (Kasus 3). Tulis memo maksimum 300 kata untuk rekan pendiri: keadaan kas, tiga tindakan dengan urutan, penanggung jawab, dan pemicu berikutnya.
12. Dina ingin mencoba lini lilin aromaterapi. Pak Hasan berkata, "Pakai saja uang kas, kan masih ada." Rancang anggaran percobaan satu halaman: batas kas, jangka waktu, tanda lanjut, tanda berhenti, dan cara melaporkannya kepada Pak Hasan.

## Tugas Lapangan: Proyeksi dan Pemicu

1. Pilih satu: Pelita Jaya versi usahamu (usaha keluarga) atau software company-mu.
2. Hitung kas bebas hari ini. Catat sumber setiap angka. Data yang sensitif boleh disamarkan atau dikalikan faktor tetap.
3. Hitung gross burn dan net burn dari tiga bulan terakhir mutasi rekening.
4. Susun proyeksi 13 minggu dengan tingkat keyakinan untuk setiap pemasukan.
5. Buat tiga skenario buruk, termasuk hilangnya klien atau pembeli terbesar.
6. Tulis tiga pemicu dengan tindakan, penanggung jawab, dan tenggat. Sepakati dengan rekan atau keluarga yang terdampak.
7. Jalankan ritual mingguan empat kali, lalu tulis refleksi satu halaman: seberapa jauh aktual dari rencana dan mengapa.

Kirim proyeksi, pemicu, dan refleksimu kepada Claude sebagai dosen untuk dinilai.

## Bacaan Lanjutan

- Paul Graham, "Default Alive or Default Dead?" (esai di situs pribadinya).
- Karen Berman dan Joe Knight, *Financial Intelligence for Entrepreneurs*.
- Eric Ries, *The Lean Startup*. Tentang belajar cepat sebelum uang habis.
- Ben Horowitz, *The Hard Thing About Hard Things*. Tentang keputusan sulit saat keadaan genting.

Bab berikutnya membahas salah satu cara memperpanjang waktu yang paling sering disalahpahami: utang usaha.
