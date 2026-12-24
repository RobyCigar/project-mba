# Bab 8. Roadmap dan ROI

> TEC4 Transformasi Digital dan Data, bab 8. Tahapan investasi. Bab ini menyatukan bab 1 sampai 7 menjadi urutan keputusan dengan uang, waktu, dan syarat berhenti. NPV, payback, dan biaya total untuk satu mesin sudah diajarkan di OPS4 bab 5, rencana modernisasi pabrik secara fisik di OPS4 bab 10, dan dasar penganggaran modal di C03. Di sini fokusnya investasi sistem dan data: biaya berulang, adopsi yang tidak penuh, ketergantungan antar inisiatif, dan keputusan bertahap. Semua usaha contoh fiktif dan semua angka, termasuk harga perangkat lunak, adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Mengubah daftar keinginan digital menjadi daftar inisiatif dengan masalah, nilai, usaha, dan ketergantungan.
2. Mengurutkan inisiatif menjadi tahapan yang masuk akal.
3. Menghitung biaya total kepemilikan sistem berlangganan.
4. Memisahkan manfaat yang menjadi uang dari manfaat yang hanya berupa waktu atau rasa aman.
5. Menghitung ROI, payback, dan NPV dengan adopsi yang naik bertahap.
6. Menghitung adopsi impas dan nilai pendekatan bertahap dengan gerbang keputusan.
7. Memilih kombinasi inisiatif di bawah batas anggaran dan jam kerja.
8. Menulis roadmap satu halaman dan meninjau realisasinya.

## Cara Belajar Bab Ini

Siapkan sembilan jam: empat jam membaca dan menghitung ulang contoh di spreadsheet, dua jam soal latihan, tiga jam tugas lapangan. Buka spreadsheet dan pisahkan sel asumsi dari sel hitungan seperti di PRE3 bab 1. Ubah satu asumsi setiap kali dan amati apa yang bergeser. Kebiasaan itu lebih berharga daripada hafalan rumus.

Sebagai orang yang terbiasa mendelegasikan, kamu mungkin akan meminta orang lain menyusun angka. Itu boleh, tetapi asumsi inti (berapa transaksi, berapa orang akan memakai, berapa jam benar-benar berkurang) harus kamu periksa sendiri. Angka manfaat yang dikarang untuk membenarkan keinginan membeli adalah cara paling umum uang usaha kecil habis.

## 8.1 Roadmap adalah Urutan Keputusan

Banyak "roadmap digital" sebenarnya daftar belanja bertanggal: Januari aplikasi kasir, Maret dashboard, Juni e-commerce, September AI. Daftar semacam itu tidak menjawab tiga pertanyaan yang menentukan: mengapa urutannya begitu, apa syarat untuk lanjut, dan apa yang dilakukan bila tahap pertama gagal.

Roadmap yang berguna berisi:

- Masalah bisnis yang ingin dikurangi, dengan angka garis dasar.
- Inisiatif yang menjawab masalah itu.
- Ketergantungan antar inisiatif.
- Biaya uang dan jam kerja tiap tahap.
- Gerbang: ukuran yang harus tercapai sebelum uang tahap berikutnya dikeluarkan.
- Pemilik tiap tahap dan tanggal tinjauan.

Untuk Pelita Jaya, masalah ilustrasi Dina bukan "kita belum digital". Masalahnya: rata-rata empat pesanan salah atau kurang kirim per bulan, rekap mingguan memakan sekitar enam jam, dan beberapa kali bahan kemasan dibeli padahal stok masih ada. Kalimat seperti ini bisa diukur, sehingga kelak bisa diperiksa apakah membaik.

### Prinsip urutan

1. **Proses dulu** (bab 1). Sistem mempercepat proses, termasuk proses yang salah.
2. **Data dasar sebelum analisis** (bab 4). Dashboard di atas data yang bolong menghasilkan keyakinan palsu.
3. **Kecil dan terbukti sebelum luas** (bab 7). Kebiasaan lebih mahal daripada lisensi.
4. **Perlindungan sejak awal** (bab 6). Cadangan dan akses bukan tahap terakhir.
5. **Berhenti itu pilihan yang sah.** Tahap yang tidak memenuhi gerbang tidak otomatis diteruskan.

## 8.2 Dari Keinginan ke Daftar Inisiatif

Kumpulkan semua usul, dari siapa pun, lalu paksa masing-masing menjawab empat hal.

| Pertanyaan | Contoh untuk "catat pesanan dan stok" |
| --- | --- |
| Masalah apa? | Salah kirim, stok tidak diketahui |
| Ukuran garis dasar? | Empat salah kirim sebulan, rekap enam jam seminggu |
| Nilai bila berhasil? | Salah kirim turun, pembelian ganda berkurang |
| Butuh apa? | Data produk dan pelanggan rapi, dua perangkat, latihan |

Usul yang tidak bisa menjawab pertanyaan pertama ditunda. Itu bukan penghinaan terhadap pengusulnya.

### Peta nilai dan usaha

Untuk penyaringan cepat, beri skor 1 sampai 5 pada nilai dan usaha. Usaha mencakup uang, jam, dan kesulitan adopsi.

| Inisiatif | Nilai | Usaha | Bergantung pada |
| --- | --- | --- | --- |
| Catat pesanan dan stok | 5 | 3 | Proses disepakati |
| Cadangan dan akses | 4 | 1 | Tidak ada |
| Dashboard piutang | 4 | 2 | Data pesanan atau penjualan |
| Pengingat tagihan otomatis | 3 | 1 | Pencatatan pesanan |
| Sinkronisasi marketplace | 3 | 4 | Pencatatan stok yang akurat |
| ERP penuh | 3 | 5 | Semua di atas |

Nilai tinggi dan usaha rendah dikerjakan dulu, kecuali ketergantungan melarang. Skor adalah alat bicara, bukan keputusan. Dua orang yang memberi skor berbeda sedang mengungkapkan asumsi berbeda, dan itu yang perlu dibahas.

## 8.3 Ketergantungan dan Jalur

Ketergantungan adalah hal yang harus ada sebelum hal lain bisa bekerja. Gambarkan sebagai panah.

```
Proses pesanan disepakati
        -> Catat pesanan dan stok
                -> Dashboard stok dan penjualan
                -> Pengingat tagihan
                -> Sinkronisasi marketplace
Cadangan dan akses (berjalan sejak tahap pertama)
```

Dua jenis ketergantungan sering tersembunyi.

**Data.** Daftar produk harus punya satu nama per barang, daftar pelanggan tidak ganda. Membersihkan data adalah pekerjaan nyata yang memakan jam, dan sering tidak ada di penawaran penjual.

**Orang.** Dashboard butuh orang yang membacanya dan bertindak. Bila tidak ada pemilik, inisiatif belum siap, berapa pun nilai teknisnya.

Catat juga ketergantungan luar: koneksi internet, ketersediaan perangkat, dan ketersediaan pembangun. Bila satu-satunya orang yang memahami sistem adalah anggota Studio Kanvas, itu ketergantungan yang harus punya dokumentasi dan pengganti.

## 8.4 Tahapan dan Gerbang

Bagi roadmap menjadi tahap yang masing-masing menghasilkan sesuatu yang bisa dipakai. Contoh untuk Pelita Jaya:

| Tahap | Isi | Lama | Gerbang untuk lanjut |
| --- | --- | --- | --- |
| 0 | Sepakati proses, ukur garis dasar, rapikan data produk dan pelanggan, atur akses dan cadangan | 3 minggu | Garis dasar tertulis |
| 1 | Pilot pencatatan untuk dua produk terlaris | 6 minggu | Cakupan 90%, kebenaran 95% |
| 2 | Semua produk dan stok, pemulihan cadangan diuji | 8 minggu | Cakupan 95% empat minggu berturut |
| 3 | Dashboard piutang dan pengingat tagihan | 6 minggu | Laporan dipakai dalam rapat mingguan |
| 4 | Kaji sinkronisasi saluran jual | Diputuskan nanti | Permintaan dan kapasitas mendukung |

Gerbang harus ditulis sebelum tahap dimulai. Kalau ditulis sesudah hasil terlihat, orang akan menyesuaikan gerbang dengan hasil. Ketentuan gerbang ada tiga: lanjut, perbaiki lalu uji ulang dengan batas waktu, atau berhenti dan tentukan cara menyelamatkan data.

### Mengapa tahap 4 sengaja kosong

Merinci tahun kedua secara detail adalah khayalan yang mahal. Rinci tahap yang dekat, sketsa tahap yang jauh, dan tetapkan tanggal untuk merinci. Ini sejalan dengan gagasan rilis bertahap di TEC1 bab 7.

## 8.5 Biaya Total Kepemilikan

Harga langganan bulanan adalah bagian yang terlihat. Buat daftar lengkap.

| Kelompok | Contoh | Sifat |
| --- | --- | --- |
| Perangkat | Tablet, ponsel, printer | Sekali, diganti berkala |
| Pemasangan | Konfigurasi, integrasi | Sekali |
| Data awal | Membersihkan dan memasukkan data | Sekali, jam kerja |
| Pelatihan dan peralihan | Sesi, masa paralel | Sekali, kadang berulang |
| Langganan | Per pengguna atau per bulan | Berulang, bisa naik |
| Operasi | Internet, listrik, perbaikan | Berulang |
| Waktu internal | Orang yang mengurus akun, memeriksa data | Berulang |
| Keluar | Ekspor data, pindah sistem, penghapusan | Sekali di akhir |

### Contoh tahap utama Pelita Jaya

Angka berikut ilustrasi dalam Rp juta.

```
Biaya awal
  Perangkat (dua tablet)          5,0
  Pemasangan dan konfigurasi      4,0
  Merapikan data awal             1,5
  Pelatihan dan peralihan         1,5
  Total awal                     12,0

Biaya berulang per tahun
  Langganan                       3,6
  Internet dan perawatan          0,9
  Waktu pemeriksaan data          1,5
  Total per tahun                 6,0

Biaya total tiga tahun = 12,0 + 3 x 6,0 = 30,0
```

Dalam tiga tahun, biaya berulang (18) lebih besar daripada biaya awal (12). Keputusan yang hanya melihat biaya pemasangan akan salah.

### Biaya keluar dan ketergantungan pada penjual

Sebelum memilih, tanyakan: bisakah semua data diekspor dalam format yang bisa dibaca alat lain? Apa yang terjadi bila penjual menaikkan harga atau berhenti? Berapa jam untuk pindah? Sebagian sistem membuat keluar begitu mahal sehingga kenaikan harga terpaksa diterima. Minta contoh ekspor saat uji coba, bukan setelah dua tahun. Harga dan syarat layanan berubah, jadi cek yang terbaru.

## 8.6 Manfaat: Bedakan Jenisnya

| Jenis manfaat | Contoh | Cara memperlakukan |
| --- | --- | --- |
| Kas langsung | Salah kirim berkurang, lembur berkurang | Masuk hitungan |
| Kas sekali | Stok berlebih turun sehingga uang dilepas | Masuk sekali, bukan tiap tahun |
| Kapasitas | Enam jam rekap hilang | Hanya uang bila dipakai untuk menghasilkan atau menghindari biaya |
| Pendapatan tambahan | Bisa menerima lebih banyak pesanan | Masuk hanya bila ada permintaan dan kapasitas |
| Pengurangan risiko | Data tidak hilang | Perkiraan kerugian, terpisah |
| Sulit diuangkan | Keluarga lebih tenang | Ditulis, tidak dipaksa menjadi angka |

### Jam yang dihemat belum tentu rupiah

Misalkan rekap turun dari enam menjadi 1,5 jam per minggu (hemat 4,5 jam) dan upah ilustrasi Rp25.000 per jam.

```
Nilai waktu = 4,5 x 48 minggu x 25.000 = Rp5,4 juta per tahun
```

Angka ini sering ditulis sebagai "penghematan". Padahal bila gaji tetap sama dan jam kosong tidak dipakai, tidak ada uang yang tidak keluar. Ia menjadi nilai nyata bila jam itu dipakai menerima pesanan lebih banyak, mengurangi lembur yang dibayar, atau menunda merekrut orang. Tulis jelas: "kapasitas 216 jam, dipakai untuk apa".

Untuk Pelita Jaya, manfaat kas per tahun pada adopsi penuh yang kita pakai:

```
Salah atau kurang kirim: 48 per tahun x Rp350 ribu = 16,8 juta, turun 60%  = 10,1
Biaya simpan stok yang turun 8 juta, 12% per tahun                          =  1,0
Lembur rekap yang benar-benar dibayar                                       =  2,4
Total manfaat kas pada adopsi penuh                                         = 13,5
```

Angka 60% adalah dugaan. Tulis sebagai dugaan dan rencanakan mengukurnya pada pilot. Uang 8 juta yang dilepas karena stok turun sengaja tidak dimasukkan sebagai manfaat tahunan. Ia hanya terjadi sekali, dan kita biarkan sebagai bonus agar hitungan tidak optimistis.

## 8.7 Adopsi Masuk ke Hitungan

Manfaat penuh jarang datang di tahun pertama. Orang masih belajar, data masih dirapikan, dan cara lama masih tersisa (bab 7). Pakai faktor adopsi: bagian manfaat penuh yang benar-benar diperoleh.

Asumsi: tahun 1 sebesar 60%, tahun 2 dan 3 sebesar 90%.

| Tahun | Adopsi | Manfaat | Biaya berulang | Arus bersih |
| --- | --- | --- | --- | --- |
| 0 | | | | -12,00 |
| 1 | 60% | 8,10 | 6,00 | 2,10 |
| 2 | 90% | 12,15 | 6,00 | 6,15 |
| 3 | 90% | 12,15 | 6,00 | 6,15 |

Biaya berulang dibayar penuh meskipun orang hanya memakai sebagian. Itulah mengapa adopsi rendah sangat mahal: kamu membayar penuh untuk hasil sebagian.

Perkalian manfaat dengan faktor adopsi adalah penyederhanaan. Pada kenyataannya, seperti dibahas di bab 7, data setengah lengkap bisa memberi manfaat jauh lebih kecil daripada setengah. Bila ragu, pakai faktor yang lebih rendah dan lihat apakah keputusannya berubah.

## 8.8 ROI, Payback, dan NPV

### ROI sederhana

```
Total manfaat 3 tahun = 8,10 + 12,15 + 12,15 = 32,40
Total biaya 3 tahun   = 30,00
ROI = (32,40 - 30,00) / 30,00 = 8%
```

ROI 8% dalam tiga tahun terdengar positif. Namun ia mengabaikan waktu: uang hari ini lebih bernilai daripada uang tahun ketiga.

### Payback

```
Kumulatif tahun 0 = -12,00
Kumulatif tahun 1 =  -9,90
Kumulatif tahun 2 =  -3,75
Kumulatif tahun 3 =   2,40
Payback = 2 + 3,75 / 6,15 = 2,6 tahun
```

### NPV

Dengan tingkat diskonto ilustrasi 15% per tahun:

```
NPV = -12 + 2,10/1,15 + 6,15/1,15^2 + 6,15/1,15^3
    = -12 + 1,83 + 4,65 + 4,04
    = -1,48
```

NPV negatif meskipun payback kurang dari tiga tahun dan ROI positif. Itu bukan kontradiksi. ROI dan payback tidak memperhitungkan biaya menunggu. Pelajaran: pada dugaan ini, pencatatan digital belum membayar biaya modalnya dalam tiga tahun. Keputusan masih bisa lanjut, misalnya karena pengurangan risiko atau karena ia fondasi tahap lain, tetapi katakan alasan itu terang-terangan, jangan menyulap angka manfaat.

Umur sistem bisa lebih panjang dari tiga tahun, dan memperpanjang horizon akan menaikkan NPV. Hati-hati: horizon panjang untuk perangkat lunak berarti asumsi bahwa harga, perangkat, dan penjualnya tetap. Pakai tiga tahun sebagai dasar, lalu tunjukkan lima tahun sebagai skenario terpisah.

### Melihat horizon lima tahun

Sebagai skenario terpisah, anggap arus tahun 4 dan 5 sama dengan tahun 3, yaitu 6,15, tanpa mengganti perangkat.

```
Tambahan = 6,15/1,15^4 + 6,15/1,15^5 = 3,52 + 3,06 = 6,57
NPV lima tahun = -1,48 + 6,57 = 5,09
```

Hasilnya berbalik menjadi positif. Kesimpulan yang jujur bukan memilih angka yang lebih enak, melainkan menulis keduanya: proyek ini baru menguntungkan bila sistem dipakai dengan baik lebih lama dari tiga tahun, dan perangkat serta harga langganan tidak banyak berubah. Bila tablet perlu diganti pada tahun ke-4, kurangi nilai sekarangnya dari angka tersebut.

## 8.9 Sensitivitas dan Adopsi Impas

Pertanyaan yang paling berguna: seberapa baik orang harus memakai sistem ini agar tidak rugi? Anggap adopsi sama setiap tahun, sebesar a.

```
NPV = -12 + (13,5 x a - 6) x (1/1,15 + 1/1,15^2 + 1/1,15^3)
Faktor tiga tahun = 2,2832

NPV = 0 bila 13,5 x a - 6 = 12 / 2,2832 = 5,256
a = (5,256 + 6) / 13,5 = 83%
```

Jadi adopsi rata-rata harus sekitar 83% hanya untuk impas. Angka ini lebih berguna daripada satu nilai NPV, karena bisa diukur setiap minggu. Bila setelah tiga bulan pilot cakupan hanya 60%, kamu tahu rencana sedang rugi, dan kamu tahu apa yang harus diperbaiki.

### Variabel lain

Ubah satu asumsi setiap kali, pertahankan yang lain (teknik di PRE3 bab 4):

- Bila pengurangan salah kirim hanya 30% dan bukan 60%, manfaat penuh turun sekitar 5 juta per tahun. Proyek menjadi jauh dari impas.
- Bila langganan naik 20%, biaya tahunan bertambah 0,72.
- Bila ada permintaan tambahan yang bisa dilayani dengan jam yang dilepas, manfaat naik, tetapi perlu bukti permintaan.

Tulis variabel yang paling berpengaruh di halaman roadmap, lalu jadikan itu fokus pengukuran pilot.

## 8.10 Manfaat Pengurangan Risiko

Cadangan data tidak menghasilkan pesanan, tetapi mengurangi kerugian. Cara sederhana memperkirakan adalah kerugian harapan: peluang kejadian dikali besar kerugian.

```
Tanpa cadangan: peluang 20% per tahun x kerugian 10 juta = 2,0
Dengan cadangan: peluang 2% per tahun x kerugian 10 juta = 0,2
Manfaat harapan per tahun = 1,8
NPV tiga tahun, biaya sekali 2: 1,8 x 2,2832 - 2 = 2,11
```

Peluang dan kerugian di atas adalah dugaan. Kejadian jarang tetapi parah sulit diperkirakan, jadi tampilkan rentang. Juga, rata-rata menyembunyikan bahwa kehilangan seluruh catatan bisa menghentikan usaha. Untuk risiko yang bisa mematikan, lindungi dahulu walau hitungan rata-ratanya kecil. Risiko kehilangan rahasia takaran atau data pelanggan termasuk yang tidak boleh ditawar demi NPV.

### Kartu skor untuk yang tidak bisa diuangkan

Untuk manfaat yang sungguh tidak bisa diuangkan, buat kartu skor terpisah dengan bukti: misalnya "Dina bisa libur sehari tanpa pertanyaan pesanan" atau "pelanggan mendapat konfirmasi hari yang sama". Kartu skor menemani NPV, tidak menggantikannya. Jangan mengonversi ketenangan menjadi rupiah hanya agar proposal tampak positif.

## 8.11 Bertahap Lebih Berharga karena Bisa Berhenti

Satu keunggulan pendekatan bertahap tidak tampak di hitungan NPV biasa: pilihan untuk berhenti setelah belajar.

Contoh ilustrasi. Peluang sistem diadopsi baik adalah 65%. Bila berhasil, arus bersih 6,15 per tahun selama tiga tahun, NPV = 2,04 untuk investasi 12. Bila gagal, adopsi hanya 30%: manfaat 4,05, biaya 6, arus -1,95 pada tahun pertama, lalu langganan dihentikan. NPV gagal = -12 - 1,95/1,15 = -13,70.

**Pendekatan sekaligus** (bayar 12 di awal):

```
Nilai harapan = 0,65 x 2,04 + 0,35 x (-13,70) = -3,47
```

**Pendekatan bertahap**: pilot seharga 3 dulu. Bila gagal, berhenti dan rugi 3. Bila berhasil, sisa 9 dikeluarkan dan total investasi tetap 12.

```
Nilai harapan = 0,65 x 2,04 + 0,35 x (-3) = +0,28
```

Perbedaan 3,75 juta adalah nilai informasi dan pilihan berhenti. Penyederhanaannya: penundaan akibat pilot diabaikan, dan hasil pilot dianggap meramalkan hasil penuh dengan tepat. Di dunia nyata pilot bisa salah meramal, misalnya karena pengguna pilot adalah orang paling bersemangat atau produk pilot paling sederhana. Pilih pilot yang mewakili kesulitan nyata.

Pendekatan bertahap juga punya biaya: peralihan lebih lama, sebagian pekerjaan dilakukan dua kali. Bila keberhasilan sudah hampir pasti dan murah dibalikkan, pilot panjang hanya menunda manfaat.

## 8.12 Memilih di Bawah Batas

Kas dan jam terbatas. Misalkan anggaran tahun ini Rp20 juta dan waktu internal yang tersedia 120 jam. Kolom syarat mencatat ketergantungan: inisiatif itu hanya boleh dipilih bersama syaratnya.

| Kode | Inisiatif | Biaya | Jam | NPV | Syarat |
| --- | --- | --- | --- | --- | --- |
| A | Catat pesanan dan stok | 12 | 60 | 2,0 | |
| B | Dashboard piutang | 3 | 20 | 3,5 | |
| C | Pengingat tagihan | 2 | 12 | 2,5 | A |
| D | Sinkronisasi marketplace | 10 | 50 | 4,0 | A |
| E | Cadangan dan akses | 2 | 10 | 2,1 | |
| F | ERP penuh | 45 | 250 | -10 | |

Angka NPV tabel ini adalah ilustrasi untuk latihan memilih; A dibulatkan dari skenario berhasil di 8.11 (adopsi 90% sejak awal), bukan dari skenario dasar bertahap di 8.8 yang NPV-nya -1,48; E dari contoh risiko. Bila A memakai skenario dasar, nilai setiap kombinasi yang memuat A turun sekitar 3,5, dan kamu perlu memeriksa apakah pilihannya masih sama.

Dahulukan yang menghormati batas:

```
A + B + C + E: biaya 19, jam 102, NPV 10,1
A + B + C    : biaya 17, jam  92, NPV  8,0
A + B + E    : biaya 17, jam  90, NPV  7,6
A + D        : biaya 22, melebihi anggaran
```

Pilihan terbaik adalah A + B + C + E. D menarik sendirian, tetapi bersama A melebihi anggaran. F tidak lolos dari segi apa pun. Perhatikan: jam bisa sama mengikatnya dengan uang. Enam puluh jam untuk satu inisiatif, dengan Dina yang juga mengurus produksi, bisa berarti dua bulan. Sisakan cadangan jam, karena perkiraan jam hampir selalu terlalu rendah.

Lakukan juga uji ulang dengan A pada skenario dasar (NPV -1,48). Paket A + B + C + E menjadi 6,6, masih tertinggi. Namun B + E saja sudah bernilai 5,6 dengan biaya 5 dan 30 jam, dengan anggapan B bisa memakai data penjualan yang sudah ada dan datanya cukup rapi. Selisih 1,0 untuk tambahan biaya 14 dan 72 jam adalah imbalan yang tipis. Pilihan yang masuk akal: kerjakan E dan B lebih dulu, lalu jalankan pilot A dengan gerbang, dan baru hitung C bila A terbukti dipakai. Peringkat di atas kertas berubah ketika satu asumsi berubah, dan itu alasan untuk menuliskan asumsinya.

Untuk pilihan banyak inisiatif, PRE3 bab 5 mengajarkan Solver. Untuk enam baris seperti ini, daftar kombinasi di kertas sudah cukup.

## 8.13 Meninjau Realisasi

Tanpa tinjauan, angka di proposal tidak pernah diuji dan kesalahan asumsi terulang. Buat daftar manfaat (benefit register) sebelum mulai.

| Manfaat | Garis dasar | Target | Cara ukur | Pemilik | Tinjauan |
| --- | --- | --- | --- | --- | --- |
| Salah atau kurang kirim | 4 per bulan | 1,6 per bulan | Catatan keluhan dan kirim ulang | Dina | Bulan ke-3 dan ke-6 |
| Jam rekap | 6 per minggu | 1,5 per minggu | Catatan waktu dua minggu | Dina | Bulan ke-3 |
| Nilai stok kemasan | 30 juta | 22 juta | Stock opname | Pak Hasan | Bulan ke-6 |
| Adopsi (cakupan) | 0% | 95% | Pemeriksaan mingguan (bab 7) | Penanggung jawab | Mingguan |

Tiga aturan menjaga tinjauan tetap jujur:

1. Ukur garis dasar **sebelum** sistem dipasang. Setelahnya, ingatan akan condong mendukung keputusan.
2. Pisahkan perubahan karena sistem dari perubahan karena hal lain, misalnya musim sepi membuat salah kirim turun tanpa jasa sistem. Cara menguji dengan lebih ketat ada di C05 bab 6.
3. Bila target meleset, tanyakan penyebabnya, bukan siapa yang salah. Lalu putuskan: perbaiki, turunkan harapan, atau hentikan.

## 8.14 Menulis Roadmap Satu Halaman

Urutan isi yang ringkas:

1. **Masalah dan garis dasar**, tiga angka paling penting.
2. **Tahapan** dengan isi, biaya, jam, dan gerbang.
3. **Angka utama**: biaya tiga tahun, manfaat, NPV dasar, adopsi impas.
4. **Asumsi terpenting** dan cara mengujinya.
5. **Risiko**: adopsi, penjual, data, orang kunci, serta rencana mundur.
6. **Yang sengaja tidak dilakukan**, dan kapan ditinjau.
7. **Pemilik dan tanggal tinjauan.**

Bagian keenam penting. Menulis "marketplace ditunda sampai stok akurat tiga bulan" mencegah usul yang sama kembali tiap minggu.

### Cara menyampaikan kepada pemilik

Untuk Pak Hasan, jangan memulai dari nama aplikasi. Mulai dari tiga kejadian yang beliau kenal, biaya yang diperkirakan, apa yang diminta darinya, dan kapan beliau boleh menghentikan. Tulis juga apa yang tidak diminta: takaran dan pemasok tidak dimasukkan ke sistem harian. Kejujuran tentang NPV yang masih negatif di tahap pertama lebih dipercaya daripada janji yang berlebihan. Teknik menyampaikan dan bernegosiasi dibahas di C09 dan C12.

## 8.15 Kas Menurut Waktu

Total tiga tahun tidak memberi tahu kapan uang harus tersedia. Untuk usaha kecil, proyek yang layak di kertas tetap bisa mengganggu kas gaji bila pembayaran menumpuk di bulan yang salah. Buat tabel kas bulanan untuk enam bulan pertama.

Untuk tahap utama Pelita Jaya, yang benar-benar keluar dari kas adalah perangkat 5,0, pemasangan 4,0 (dua termin masing-masing 2,0), pelatihan 1,5, serta langganan dan internet 0,375 per bulan (dari 3,6 + 0,9 setahun). Merapikan data (1,5) dan waktu pemeriksaan (1,5 per tahun) sebagian besar adalah jam orang yang sudah digaji, jadi bukan kas baru, tetapi tetap biaya yang dihitung di ROI.

| Bulan | Perangkat dan pemasangan | Pelatihan | Berulang tunai | Total kas |
| --- | --- | --- | --- | --- |
| 1 | 7,000 | | 0,375 | 7,375 |
| 2 | 2,000 | | 0,375 | 2,375 |
| 3 | | 1,500 | 0,375 | 1,875 |
| 4 sampai 6 | | | 1,125 | 1,125 |
| Enam bulan | 9,000 | 1,500 | 2,250 | 12,750 |

Bulan pertama menanggung lebih dari separuh. Bandingkan dengan proyeksi kas usaha (FIN2 bab 2), termasuk musim sepi. Pilihan yang wajar: memulai setelah pesanan musiman tertagih, meminta termin pembayaran, atau memulai dengan satu tablet dulu. Jangan membiayai langganan dengan utang jangka pendek tanpa tahu dari mana angsurannya.

Perhatikan juga perbedaan antara **biaya** dan **kas** agar tidak tertukar. ROI dan NPV dalam bab ini memasukkan waktu internal sebagai biaya, karena waktu itu diambil dari pekerjaan lain. Tabel kas hanya menunjukkan uang yang berpindah. Keduanya diperlukan dan menjawab pertanyaan yang berbeda: "layakkah?" dan "sanggupkah membayar tepat waktu?"

## 8.16 Menilai Tawaran Penjual

Setelah inisiatif dan tahapan jelas, barulah membandingkan alat. Tulis bobot **sebelum** melihat demonstrasi, agar penjual yang paling pandai presentasi tidak menggeser ukuranmu. Contoh bobot dan skor 1 sampai 5, dengan dua penjual fiktif:

| Kriteria | Bobot | Penjual X | Penjual Y |
| --- | --- | --- | --- |
| Cocok dengan proses yang disepakati | 30% | 4 | 4 |
| Ekspor data dan kemudahan pindah | 20% | 2 | 5 |
| Mudah dipakai karyawan | 25% | 4 | 4 |
| Biaya tiga tahun | 15% | 5 | 3 |
| Dukungan dan bahasa | 10% | 3 | 4 |

```
Skor X = 0,30x4 + 0,20x2 + 0,25x4 + 0,15x5 + 0,10x3 = 3,65
Skor Y = 0,30x4 + 0,20x5 + 0,25x4 + 0,15x3 + 0,10x4 = 4,05
```

Y unggul walau lebih mahal, terutama karena datanya bisa dibawa pindah. Periksa apakah kesimpulan berubah bila bobot digeser sedikit. Bila X sudah bisa menang dengan menaikkan sedikit bobot biaya, keputusan itu sensitif dan perlu dibahas terbuka; bila bobotnya harus dinaikkan jauh, kesimpulannya cukup kokoh. Skor tidak boleh menutupi syarat mutlak: bila sebuah alat tidak bisa membatasi akses ke data tertentu atau tidak bisa dicadangkan, ia gugur, berapa pun skornya.

Saat uji coba, pakai skenario milikmu sendiri: pesanan yang diubah dua kali, pembatalan, sinyal putus, dan ekspor seluruh data. Mintalah jawaban tertulis tentang lokasi penyimpanan data, siapa yang bisa mengaksesnya, apa yang terjadi saat langganan berhenti, dan perlindungan data pribadi pelanggan. Aturan yang berlaku harus dicek yang terbaru.

## 8.17 Contoh Terpandu: Rapat Gerbang Tahap 1

Enam minggu pilot Pelita Jaya selesai. Gerbang yang ditulis sebelumnya: cakupan 90% dan kebenaran 95%. Hasil pilot ilustrasi:

| Ukuran | Gerbang | Hasil minggu 5 dan 6 |
| --- | --- | --- |
| Cakupan | 90% | 92% |
| Kebenaran sampel | 95% | 91% |
| Waktu isian per pesanan (dipantau, bukan gerbang) | acuan 45 detik | 40 detik |
| Salah kirim pada produk pilot | Turun | Satu kasus, terlalu sedikit untuk disimpulkan |

Satu ukuran gerbang lolos dan satu tidak. Godaan yang umum adalah berkata "hampir lolos, lanjut saja". Dina memilih membaca penyebabnya: hampir semua kesalahan ada pada kolom tanggal kirim, karena layar mengisi otomatis tanggal hari ini dan orang tidak menggantinya. Perbaikannya kecil, yaitu kolom dikosongkan dan wajib dipilih. Keputusan: **perbaiki lalu uji ulang** dua minggu, dengan biaya tambahan yang dicatat, dan tahap 2 belum didanai.

Catat juga apa yang belum bisa dijawab pilot. Enam minggu dengan dua produk tidak membuktikan penurunan salah kirim, karena jumlah kejadiannya terlalu kecil. Jangan mengklaim manfaat dari angka semacam itu. Yang bisa dibuktikan pilot adalah apakah orang mau dan mampu memakai sistem. Manfaat bisnis ditinjau pada bulan ke-3 dan ke-6 dengan daftar manfaat.

Notulen rapat cukup lima baris: angka, keputusan, tindakan, pemilik, dan tanggal tinjauan berikut. Bila keputusan diambil di luar gerbang tertulis, tuliskan alasannya terang-terangan agar kelak bisa diperiksa.

### Risiko yang dipantau bersama roadmap

| Risiko | Tanda awal | Tindakan |
| --- | --- | --- |
| Adopsi turun | Cakupan di bawah gerbang dua minggu | Hentikan perluasan, amati pengguna |
| Penjual menaikkan harga | Pemberitahuan perpanjangan | Hitung ulang NPV, siapkan ekspor |
| Orang kunci tidak tersedia | Hanya satu orang bisa mengurus akun | Dokumentasi dan pengganti |
| Kehilangan atau kebocoran data | Cadangan gagal, akses tak dikenal | Uji pulih, tinjau akses (bab 6) |

## 8.18 Roadmap di Studio Kanvas

Usaha software dan media menghadapi godaan berbeda: membangun sendiri. Pertanyaannya bukan hanya "beli atau sewa", melainkan "apakah waktu pendiri lebih bernilai dipakai untuk produk yang dijual?"

Misalkan Raka ingin membangun alat internal untuk melacak proyek. Ia memperkirakan 80 jam. Bila satu jam kerja pendiri bisa ditagih atau bernilai setara Rp150 ribu (ilustrasi):

```
Biaya waktu = 80 x 150.000 = Rp12 juta, belum termasuk perawatan
```

Langganan alat jadi mungkin jauh lebih murah. Membangun masuk akal bila kebutuhan benar-benar khas, menjadi bagian dari produk yang akan dijual, atau tidak ada alat yang layak. Jika menambah fitur AI, masukkan biaya pemakaian yang berubah mengikuti volume, biaya pengecekan hasil oleh manusia, dan risiko data klien dikirim ke layanan pihak luar (lihat bab 6). Harga layanan AI cepat berubah, jadi cek yang terbaru.

Untuk tim tiga orang, roadmap cukup tiga baris: satu perbaikan sekarang, satu berikutnya, satu yang dipantau. Yang penting setiap baris punya pemilik dan syarat lanjut.

Contoh roadmap tiga baris Studio Kanvas, seluruhnya ilustrasi:

| Kapan | Inisiatif | Pemilik | Syarat lanjut atau berhenti |
| --- | --- | --- | --- |
| Sekarang | Satu daftar prospek dan proyek dengan alat jadi | Sinta | Empat rapat Senin berturut-turut memakai daftar itu; bila tidak, sederhanakan kolom |
| Berikutnya | Pengingat tagihan klien dari daftar yang sama | Bayu | Data tanggal tagih lengkap selama sebulan |
| Dipantau | Alat internal buatan sendiri atau fitur AI | Raka | Ada kebutuhan yang tidak bisa dipenuhi alat jadi, dengan jam dan biaya yang ditulis |

Studio Kanvas juga membantu Pelita Jaya, jadi jam pendukung untuk pabrik harus masuk ke roadmap studio. Bila tidak, dukungan minggu pertama akan bertabrakan dengan tenggat klien. Tuliskan berapa jam per bulan yang disediakan, apakah dibayar, dan apa yang terjadi bila studio berhenti mendukung: dokumentasi, akun atas nama usaha pemilik data, dan cara ekspor. Akun dan data milik Pelita Jaya sebaiknya tidak terikat pada akun pribadi anggota studio.

## 8.19 Pertanyaan yang Sering Muncul

**"Kalau NPV negatif, apakah berarti jangan?"** Tidak otomatis. Itu berarti manfaat yang sudah diuangkan belum cukup menutup biaya pada horizon dan tingkat diskonto yang dipakai. Periksa tiga hal: apakah biaya bisa diturunkan, apakah ada manfaat nyata yang belum dihitung dengan bukti, dan apakah ada alasan wajib seperti perlindungan data. Bila tetap dilanjutkan, tulis bahwa itu pilihan strategis, berapa yang rela dikeluarkan, dan kapan ditinjau.

**"Tingkat diskonto 15% dari mana?"** Itu ilustrasi. Untuk usahamu, ia mencerminkan biaya uang dan risiko: bunga pinjaman yang bisa kamu dapat, hasil dari pemakaian uang itu di tempat lain, ditambah kehati-hatian. C03 membahas dasarnya. Coba juga 10% dan 20% untuk melihat apakah keputusan berubah.

**"Bolehkah roadmap diubah?"** Harus boleh. Yang tidak boleh adalah mengubahnya diam-diam. Catat apa yang berubah, mengapa, dan angka mana yang ikut bergeser. Roadmap yang tidak pernah direvisi biasanya tidak pernah dibaca.

**"Bagaimana dengan AI?"** Perlakukan seperti inisiatif lain: masalah, garis dasar, biaya total, adopsi, dan gerbang. Tambahkan pemeriksaan kesalahan hasil oleh manusia dan aturan data apa yang boleh dikirim. Nama alatnya cepat berganti, urutan pertanyaannya tidak.

**"Siapa pemilik roadmap?"** Satu orang di usaha yang berwenang menunda atau menghentikan, bukan penjual dan bukan pembangun. Pembangun memberi perkiraan dan risiko, pemilik usaha memutuskan.

## 8.20 Studi Kasus

Kasus berikut fiktif.

### Kasus 1: Proposal ERP Seratus Juta

Sebuah usaha konveksi keluarga menerima tawaran ERP seharga Rp100 juta plus langganan, dengan janji "efisiensi 30%". Pemilik tertarik karena pesaing konon memakainya.

Masalahnya: tidak ada garis dasar, "30%" tidak jelas dari mana, dan proses pesanan belum disepakati. Langkah yang lebih baik: ukur tiga masalah utama selama sebulan, mulai dari inisiatif kecil, minta penjual menjelaskan sumber angka dan menyediakan uji coba dengan data sendiri, serta tanyakan biaya keluar. Pertanyaan diskusi: angka apa yang harus ada sebelum tawaran dipertimbangkan?

### Kasus 2: Dashboard yang Dibangun Dulu

Sebuah distributor membayar pembuatan dashboard penjualan yang cantik. Data sumbernya berasal dari tiga catatan yang tidak cocok. Rapat habis untuk memperdebatkan angka.

Masalahnya: urutan terbalik, ketergantungan data diabaikan. Perbaikannya: tetapkan satu sumber kebenaran (bab 4), bersihkan data, baru tampilkan. Pertanyaan diskusi: gerbang apa yang seharusnya ada sebelum dashboard dikerjakan?

### Kasus 3: Pilot yang Terlalu Mudah

Sebuah toko roti mencoba pencatatan digital pada satu kasir yang antusias dan produk yang paling sederhana. Pilot berhasil, lalu diluncurkan ke semua cabang dan gagal karena pesanan kue khusus punya banyak pilihan yang tidak muat.

Masalahnya: pilot tidak mewakili kesulitan. Perbaikannya: masukkan pesanan khusus dan pengguna yang ragu ke dalam pilot, dan tetapkan gerbang yang memeriksa hal itu. Pertanyaan diskusi: bagaimana kamu memilih pilot untuk Pelita Jaya?

## 8.21 Kesalahan Umum

**Roadmap berisi nama alat, tanpa masalah dan gerbang.** Itu daftar belanja.

**Hanya menghitung harga pemasangan.** Biaya berulang dan jam internal sering lebih besar.

**Menganggap jam hemat sama dengan uang.** Tulis untuk apa jam itu dipakai.

**Menganggap adopsi 100% sejak hari pertama.** Pakai faktor naik bertahap dan hitung adopsi impas.

**Menghitung dua kali.** Penurunan stok sekali jadi manfaat sekali, bukan setiap tahun.

**Tidak mengukur garis dasar.** Manfaat tidak bisa dibuktikan.

**Menulis gerbang setelah hasil terlihat.** Gerbang menjadi pembenaran.

**Meneruskan karena sudah terlanjur.** Uang yang sudah keluar tidak bisa ditarik kembali, jadi nilai hanya arus di depan (biaya hangus).

**Memaksa NPV positif.** Lebih baik menulis alasan strategis terang-terangan.

**Menunda perlindungan data.** Cadangan dan akses dipasang bersama tahap pertama.

## Rangkuman

Roadmap adalah urutan keputusan: masalah dan garis dasar, inisiatif, ketergantungan, biaya uang dan jam, gerbang, pemilik, dan tanggal tinjauan. Proses dan data mendahului analisis, dan perlindungan data berjalan sejak awal. Biaya total mencakup perangkat, pemasangan, data, pelatihan, langganan, operasi, waktu internal, dan biaya keluar. Manfaat dipisahkan menurut jenisnya, dan jam hemat hanya menjadi uang bila dipakai. Adopsi yang naik bertahap masuk ke arus kas; ROI dan payback bisa tampak baik padahal NPV negatif. Adopsi impas memberi ukuran yang bisa dipantau. Pendekatan bertahap bernilai karena memberi pilihan berhenti. Di bawah batas anggaran dan jam, pilih kombinasi yang menghormati ketergantungan. Terakhir, bandingkan realisasi dengan garis dasar dan berani mengubah rencana.

## Glosarium

- **Roadmap**: urutan inisiatif dengan syarat, biaya, dan pemilik.
- **Garis dasar**: angka kondisi sebelum perubahan.
- **Ketergantungan**: hal yang harus ada agar inisiatif lain berjalan.
- **Gerbang**: ukuran yang harus tercapai sebelum tahap berikutnya didanai.
- **Biaya total kepemilikan**: semua biaya selama memakai sistem, termasuk keluar.
- **ROI**: (manfaat dikurangi biaya) dibagi biaya.
- **Payback**: waktu sampai arus kumulatif menutup investasi.
- **NPV**: nilai sekarang semua arus kas setelah didiskonto.
- **Adopsi impas**: tingkat pemakaian yang membuat NPV nol.
- **Kerugian harapan**: peluang kejadian dikali besar kerugian.
- **Daftar manfaat**: tabel manfaat, garis dasar, target, pemilik, dan tinjauan.
- **Biaya hangus**: uang yang sudah keluar dan tidak bisa ditarik kembali.

## Soal Latihan

### A. Konsep

1. Apa yang membedakan roadmap dari daftar belanja alat? Sebutkan empat unsur.
2. Mengapa proses dan data didahulukan sebelum dashboard?
3. Kapan jam yang dihemat boleh dihitung sebagai uang?
4. Mengapa payback yang cukup singkat dan ROI positif bisa muncul bersama NPV negatif?
5. Mengapa pendekatan bertahap dengan gerbang bisa bernilai lebih tinggi? Sebutkan satu syarat agar pilot bermanfaat.

### B. Hitungan dan Penerapan

Gunakan diskonto 15% per tahun bila perlu. Faktor tiga tahun 2,2832.

6. Investasi awal 10 juta. Biaya berulang 7 juta per tahun. Manfaat pada adopsi penuh 14 juta per tahun. Adopsi 50% tahun 1, 80% tahun 2, 90% tahun 3. Hitung arus bersih, payback (bila ada), ROI tiga tahun, dan NPV.
7. Biaya awal 8 juta. Per tahun: langganan 3,0, internet 0,6, waktu admin 1,2. Biaya keluar di akhir tahun ketiga 2,5. Hitung biaya total tiga tahun tanpa diskonto. Berapa persen dari total yang merupakan biaya berulang?
8. Investasi 15 juta, biaya berulang 5 juta, manfaat penuh 12 juta per tahun, horizon tiga tahun. Hitung adopsi rata-rata impas. Apa artinya bagi keputusan?
9. Investasi 15 juta. Bila berhasil (peluang 60%), arus bersih 9 juta per tahun selama tiga tahun. Bila gagal, arus -2 juta pada tahun 1 lalu dihentikan. Pilot seharga 4 juta memberi tahu dengan pasti hasilnya, dan total investasi tetap 15 bila berhasil. Hitung nilai harapan sekaligus dan bertahap. Abaikan penundaan.
10. Dengan tabel di 8.12, anggaran menjadi 24 juta dan jam 130. Kombinasi mana yang terbaik? Tunjukkan dua atau tiga kandidat dan alasannya.

### C. Kasus

11. Pak Hasan ditawari paket "digital lengkap" seharga 40 juta plus langganan 12 juta setahun, janji hemat 25%. Susun tanggapan tertulis: apa yang diukur dulu, tahapan yang kamu usulkan, gerbang, dan keputusan sekarang.
12. Enam bulan setelah tahap pertama, cakupan 65%, salah kirim turun dari 4 menjadi 3 per bulan, dan biaya berulang sesuai rencana. Sudah keluar 15 juta. Dina ingin tetap melanjutkan ke tahap dashboard "karena sudah terlanjur". Beri rekomendasi dengan hitungan atau alasan yang jelas.

## Tugas Lapangan: Roadmap Satu Halaman

Pilih Pelita Jaya, Studio Kanvas, atau usaha lain yang mengizinkanmu.

1. Catat tiga masalah nyata dengan garis dasar yang diukur, bukan ditebak. Bila belum bisa diukur, tulis cara dan tanggal mengukurnya.
2. Susun lima atau enam inisiatif dengan skor nilai, usaha, dan ketergantungan.
3. Bagi menjadi tahap dan tulis gerbang tiap tahap.
4. Hitung biaya total tiga tahun tahap pertama dan adopsi impasnya. Tandai setiap asumsi sebagai terukur atau dugaan. Harga perangkat lunak harus dicek ke penjual saat mengerjakan; jangan memakai angka bab ini.
5. Buat daftar manfaat untuk tahap pertama.
6. Ringkas menjadi satu halaman dan minta satu orang yang akan terdampak memberi komentar.

Jangan memasukkan takaran, nama pemasok, atau data pelanggan ke dokumen yang dibagikan. Gunakan kode dan kisaran bila perlu.

Tiga bulan kemudian, buka lagi halaman itu dan isi kolom hasil di samping setiap dugaan. Catat mana yang meleset, seberapa jauh, dan keputusan apa yang berubah karenanya. Halaman yang sudah dicoret dan diperbarui lebih berharga daripada dokumen rapi yang tidak pernah diperiksa.

## Bacaan Lanjutan

- Douglas W. Hubbard, *How to Measure Anything*. Tentang cara memperkirakan manfaat yang tampak sulit diukur.
- Jeanne W. Ross, Peter Weill, dan David Robertson, *Enterprise Architecture as Strategy*. Tentang fondasi proses dan data sebelum inisiatif lanjutan.
- Aswath Damodaran, *Applied Corporate Finance*. Tentang evaluasi investasi dan pilihan.
- Eric Ries, *The Lean Startup*. Tentang menguji asumsi dengan langkah kecil sebelum berkomitmen besar.

Dengan bab ini, TEC4 selesai. Bawa roadmap satu halamanmu ke ujian dan ke pekerjaan sungguhan, dan tinjau ulang dalam tiga bulan.
