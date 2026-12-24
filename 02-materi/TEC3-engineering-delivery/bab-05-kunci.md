# Kunci Bab 5

## Bagian A: Konsep

**1.** Perubahan kecil punya sedikit kemungkinan penyebab saat ada yang rusak, lebih mudah ditinjau dengan teliti, dan lebih mudah dimundurkan. Rilis besar membawa banyak perubahan yang bisa saling memengaruhi, sehingga pelacakan lambat dan mundur terasa menakutkan. Syaratnya, tiap potongan kecil itu sendiri aman.

**2.** SLI adalah ukuran nyata (persentase simpan pesanan yang berhasil), SLO target internal untuk ukuran itu (minimal 99,5% per 30 hari), SLA janji kepada pelanggan dengan konsekuensi (misalnya pengurangan biaya bila ketersediaan bulanan di bawah 99%). SLO sebaiknya lebih ketat daripada SLA.

**3.** Prosesor bisa normal sementara tombol simpan rusak, basis data menolak tulisan, atau layanan luar gagal. Prosesor juga bisa tinggi tanpa dampak bagi pengguna. Ukur keberhasilan dan latensi alur pengguna, pesanan masuk, serta cek sintetis.

**4.** Tujuannya memahami kondisi yang membuat kesalahan mungkin terjadi, dengan asumsi orang bertindak masuk akal berdasarkan informasi saat itu. Tanggung jawab tetap ada: tindak lanjut punya pemilik dan tanggal. Yang dihindari adalah mempermalukan, karena itu membuat informasi disembunyikan. Pelanggaran yang disengaja adalah urusan lain.

**5.** Kode lama tersimpan di repositori dan bisa dipasang ulang; data yang terhapus atau berubah format tidak otomatis kembali, dan data baru yang ditulis setelah rilis bisa tidak terbaca versi lama. Akibatnya perubahan struktur dilakukan bertahap (perluas lalu persempit), dengan cadangan dan penghapusan paling akhir.

## Bagian B: Hitungan

**6.**

```
Anggaran = 30 x 24 x 60 x 0,5% = 216 menit
Terpakai = 50 + 95 = 145 menit (67%)
Sisa     = 71 menit (33%)
```

Sisa sepertiga. Rilis fitur besar boleh bila berisiko rendah, bisa dimatikan lewat saklar, dan dipantau; bila tidak, tunda. Kerjakan dulu penyebab dua gangguan tersebut. Jawaban yang berargumen dengan alasan jelas diterima.

**7.**

```
SLI               = 1 - 260/80.000 = 99,675% (sekitar 99,68%)
Kegagalan diizinkan = 80.000 x 0,5% = 400
Anggaran terpakai = 260/400 = 65%
```

**8.**

```
Gabungan = 0,998 x 0,997 x 0,996 = 0,9910 (99,10%)
Menit gagal = (1 - 0,9910) x 43.200 = sekitar 388 menit
```

Contoh perbaikan: keluarkan layanan yang tidak wajib dari alur utama (antrekan dan kirim ulang), beri batas waktu dan coba ulang yang idempoten. Menambah cadangan layanan juga jawaban, asal biayanya disebut.

**9.**

```
Tiap 6 jam : 36 x 6 = 216 pesanan
Tiap 1 jam : 36 x 1 = 36 pesanan
```

Periksa juga: apakah cadangan benar-benar berhasil (peringatan gagal), bisa dipulihkan (uji pulih), berapa lama pemulihan (RTO), disimpan terpisah dari sistem utama, dan terlindungi aksesnya.

**10.**

```
Sebelum   = 4 x 45 = 180 menit = 3 jam per bulan
Sesudah   = 4 x 5 = 20 menit
Hemat     = 160 menit = 2,67 jam per bulan
Balik modal = 12 / 2,67 = 4,5 bulan (tercapai pada bulan ke-5)
```

Manfaat di luar hitungan: langkah konsisten, siapa pun bisa merilis, rilis lebih kecil dan sering, mundur lebih cepat. Biaya merawat pipeline juga perlu dipertimbangkan.

## Bagian C: Kasus

**11.** Urutan yang baik: (1) satu orang menyatakan memegang insiden, tingkat S1 atau S2; (2) tentukan pemimpin (Raka) dan pelaksana (Bayu, dibantu Sinta mencoba alur); (3) pesan pertama ke pengguna sekitar 09.45; (4) periksa rilis 09.00 sebagai tersangka utama lewat log galat; (5) redakan: matikan saklar atau mundurkan kode, setelah memastikan kolom baru tidak membuat versi lama gagal (kolom tidak wajib aman; bila wajib, longgarkan atau beri nilai bawaan lewat perubahan yang ditinjau); jangan menghapus kolom atau data; (6) cek asap; (7) periksa pesanan yang gagal atau ganda; (8) kabari pulih, jadwalkan tinjauan. Contoh pesan: "Sejak sekitar pukul 09.00 sebagian toko gagal menyimpan pesanan. Kami sedang menanganinya. Catat dulu di kertas. Kabar berikutnya paling lambat 10.10." Catat waktu sepanjang proses.

**12.** Tanggapan yang baik: akui ke Bayu secara langsung bahwa kalimatnya keliru, lalu di grup: "Rilis tadi menimbulkan gangguan. Kita cari apa di proses kita yang membiarkannya lolos. Bayu, tolong tulis garis waktunya; aku bantu." Contoh perubahan sistem: pipeline dengan uji alur simpan sebelum rilis; feature flag dan rollback sekali tekan; peringatan galat simpan; aturan perubahan basis data tidak wajib dulu; daftar periksa rilis; larangan rilis besar tanpa pemantau. Sertakan pemilik dan tanggal. Ajak Bayu menyebut kesalahan yang disembunyikan tanpa hukuman.

## Penjelasan Tambahan

- Perkalian ketersediaan hanya pendekatan. Bila layanan berbagi penyedia atau wilayah, kegagalannya berkaitan dan hasil nyata bisa berbeda.
- Ketersediaan berbasis waktu dan berbasis permintaan bisa memberi angka berbeda; gangguan di jam sepi hampir tak terasa pada ukuran berbasis permintaan.
- Pada lalu lintas rendah, ambang persentase mudah berbunyi karena satu-dua galat. Tambahkan jumlah minimum.
- Jumlah pesanan hilang pada soal 9 adalah batas atas selama jam ramai dengan cadangan yang berhasil; cadangan gagal membuatnya jauh lebih besar.

## Rambu Pemeriksaan Esai

Nilai baik bila jawaban soal 11 dan 12:

1. Meredakan dampak sebelum mencari penyebab mendalam.
2. Memisahkan peran dan menjaga satu orang tidak mengerjakan semuanya.
3. Memberi pesan yang faktual, tanpa tebakan dan dengan waktu kabar berikutnya.
4. Memeriksa keamanan data setelah pulih.
5. Mengarahkan perbaikan ke sistem, dengan pemilik dan tanggal.

Kurangi nilai bila jawaban menghapus kolom atau data dalam keadaan panik, menjanjikan jam pulih tanpa dasar, atau berhenti pada "harus lebih teliti".

## Catatan Penilaian

Total 100: Bagian A 25 (lima soal, masing-masing 5), Bagian B 45 (lima soal, masing-masing 9), Bagian C 30 (dua soal, masing-masing 15). Cara benar tetapi salah hitung mendapat separuh nilai soal itu. Pembulatan wajar diterima.
