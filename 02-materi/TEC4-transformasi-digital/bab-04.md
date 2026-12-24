# Bab 4. Data dan Dashboard: Sumber Kebenaran Tunggal

> TEC4 Transformasi Digital dan Data, bab 4. Bab ini mengajarkan cara membuat angka usaha bisa dipercaya: satu definisi, satu sumber untuk setiap fakta, dan tampilan yang mendorong keputusan. Dashboard lantai pabrik dengan irama rapatnya sudah dibahas di OPS4 bab 6, teknik PivotTable dan dashboard spreadsheet di PRE3 bab 3 dan 5, serta statistik di C05. Bab ini tidak mengulangnya. Akses, mutu data, dan cadangan secara mendalam ada di bab 6. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan mengapa satu pertanyaan bisa punya tiga jawaban benar yang berbeda.
2. Membuat peta data: apa sumbernya, siapa pemiliknya, dan seberapa segar.
3. Menulis definisi metrik yang tidak bisa ditafsirkan dua cara.
4. Menentukan butiran data dan menggabungkan tabel tanpa menghitung ganda.
5. Merekonsiliasi angka antar sumber dengan total kontrol.
6. Merancang dashboard berdasarkan keputusan, lalu membacanya tanpa tertipu rata-rata dan persentase.
7. Menjaga kepercayaan pada angka dari waktu ke waktu.

## Cara Belajar Bab Ini

Siapkan sembilan sampai sepuluh jam: empat jam membaca dan menghitung ulang, dua jam soal, tiga sampai empat jam tugas lapangan. Siapkan spreadsheet kosong. Contoh gabungan tabel di bab ini lebih mudah dipahami kalau kamu mengetiknya sendiri.

## 4.1 Dua Angka untuk Satu Pertanyaan

Pak Hasan bertanya kepada Dina, "Bulan ini penjualan kita berapa?" Dina melihat buku pesanan dan menjawab Rp48 juta. Sinta, yang membantu merapikan data, menghitung surat jalan dan mendapat Rp41 juta. Buku kas mencatat uang masuk Rp37 juta. Siapa yang salah?

Mungkin tidak ada. Ketiganya mengukur hal berbeda:

| Angka | Yang diukur | Pertanyaan yang cocok |
|---|---|---|
| Rp48 juta | Nilai pesanan dikonfirmasi bulan ini | Seberapa ramai permintaan? |
| Rp41 juta | Nilai barang dikirim bulan ini | Berapa hasil kerja yang sudah diserahkan? |
| Rp37 juta | Uang diterima bulan ini | Berapa kas yang tersedia? |

Masalah muncul ketika ketiganya disebut "penjualan" tanpa keterangan. Orang lalu mengambil keputusan dengan angka yang berbeda: Pak Hasan memesan bahan berdasarkan 48 juta, padahal kas hanya bertambah 37 juta.

Selisihnya bisa dijelaskan. Contoh jembatan angka (ilustrasi):

```
Pesanan dikonfirmasi bulan ini                 48
  dikurangi pesanan yang belum dikirim        -10
  ditambah pesanan bulan lalu dikirim bulan ini  3
Nilai dikirim bulan ini                        41

Nilai dikirim bulan ini                        41
  dikurangi kiriman yang belum dibayar        -12
  ditambah pembayaran tagihan bulan lalu        8
Uang diterima bulan ini                        37
```

Periksa: 48 - 10 + 3 = 41 dan 41 - 12 + 8 = 37. Jembatan seperti ini adalah alat paling sederhana untuk mengakhiri perdebatan. Ketiga angka tetap dipakai, tetapi masing-masing punya nama.

Penting: "penjualan" dalam laporan keuangan mengikuti kebijakan akuntansi (lihat C01). Dashboard operasional boleh memakai definisi lain, asalkan namanya berbeda, misalnya "nilai dikirim".

## 4.2 Apa Arti Sumber Kebenaran Tunggal

**Sumber kebenaran tunggal** (single source of truth) sering disalahpahami sebagai "semua data dalam satu berkas" atau "semua sistem dibeli dari satu penyedia". Keduanya bukan intinya. Intinya:

1. **Setiap fakta punya satu sumber resmi.** Tanggal kirim berasal dari surat jalan, bukan dari ingatan. Bab 3 menyebutnya sistem acuan.
2. **Setiap angka punya satu definisi.** "Ketepatan kirim" berarti hal yang sama bagi semua orang.
3. **Laporan dibuat dari sumber, bukan disalin dan diedit.** Kalau ada angka yang perlu diperbaiki, perbaiki di sumbernya, lalu laporan dihitung ulang.

Butir ketiga paling sering dilanggar. Menjelang rapat, seseorang mengetik ulang angka di ringkasan "supaya pas". Sejak itu ringkasan dan sumbernya berbeda, dan tidak ada yang tahu mana yang benar.

### Tanda usaha belum punya

- Rapat dimulai dengan memperdebatkan angka, bukan tindakan.
- Ada berkas bernama "laporan final", "final revisi", "final revisi beneran".
- Hanya satu orang yang tahu cara membuat laporan.
- Jawaban berubah setelah dicek ulang dan tidak ada catatan mengapa.

Untuk usaha kecil, solusinya jarang berupa gudang data canggih. Sering cukup aturan, satu folder sumber, dan satu berkas laporan yang hanya membaca sumber.

## 4.3 Peta Data

Sebelum membuat grafik, petakan data yang ada. Satu tabel cukup:

| Data | Sumber resmi | Pemilik | Diperbarui | Dipakai untuk |
|---|---|---|---|---|
| Pesanan dan status | Daftar pesanan | Dina | Saat pesanan masuk | Ketepatan kirim, rencana |
| Hasil batch | Lembar batch | Operator, diperiksa Pak Hasan | Akhir hari | Tingkat gagal |
| Stok bahan | Kartu stok | Pencatat gudang | Setiap mutasi | Pembelian |
| Uang masuk | Rekening dan buku kas | Dina | Harian | Kas, piutang |
| Proyek dan jam kerja | Daftar proyek | Raka (Studio Kanvas) | Mingguan | Margin proyek |

Kolom **pemilik** berarti orang yang bertanggung jawab atas kebenarannya, bukan yang boleh membaca. Kolom **diperbarui** menentukan seberapa segar angka yang bisa kamu janjikan. Dashboard tidak bisa lebih segar daripada sumber paling lambat yang ia gunakan.

Perhatikan pula data yang tidak perlu atau tidak boleh masuk. Takaran dan pengetahuan proses Pak Hasan adalah rahasia; dashboard tidak memerlukannya. Pemakaian bahan per batch bisa mengungkap takaran bila ditampilkan rinci, jadi batasi siapa yang melihat rincian itu. Jam kerja per orang dan gaji juga sensitif.

### Menilai mutu awal

Ambil 20 baris acak dari tiap sumber dan cocokkan dengan bukti. Ilustrasi: dari 20 baris pesanan, 3 tidak punya tanggal kirim dan 1 salah jumlah.

```
Baris bermasalah = 3 + 1 = 4 dari 20 = 20%
```

Sampel 20 baris terlalu kecil untuk memastikan angka 20%, tetapi cukup untuk memberi tanda: dashboard ketepatan kirim yang dibuat sekarang akan goyah. Perbaiki pencatatannya dulu. Pengukuran mutu data yang lebih sistematis dibahas di bab 6.

## 4.4 Kamus Metrik

**Metrik** adalah angka yang dihitung dengan aturan tetap. **Kamus metrik** adalah daftar aturan itu. Satu entri mencakup:

- Nama.
- Pertanyaan yang dijawab.
- Rumus.
- Yang dihitung dan yang dikecualikan.
- Sumber dan tanggal acuan.
- Frekuensi pembaruan.
- Pemilik.

### Contoh: ketepatan kirim

```
Nama      : Ketepatan kirim mingguan
Pertanyaan: Apakah kita memenuhi janji tanggal?
Rumus     : pesanan jatuh tempo minggu ini yang dikirim lengkap
            paling lambat tanggal janji, dibagi semua pesanan
            yang jatuh tempo minggu ini
Termasuk  : pesanan dikonfirmasi
Tidak     : pesanan yang dibatalkan pelanggan sebelum tanggal janji
Catatan   : kirim sebagian dihitung tidak tepat; tanggal janji
            adalah tanggal terakhir yang disepakati dengan pelanggan
Pemilik   : Dina
```

Perhatikan betapa banyak keputusan tersembunyi: kirim sebagian, pesanan batal, dan perubahan tanggal. Coba hitung dua aturan pada data yang sama. Minggu itu 20 pesanan jatuh tempo; 15 lengkap tepat waktu, 3 tepat waktu tetapi sebagian, 2 terlambat.

```
Aturan ketat (lengkap dan tepat)  = 15 / 20 = 75%
Aturan longgar (sebagian dihitung) = 18 / 20 = 90%
```

Angka yang sama-sama bisa dibela, selisih 15 poin persentase. Kalau tanggal janji boleh digeser kapan saja, ketepatan kirim bisa dibuat 100% tanpa pelanggan merasakan perbaikan. Karena itu catat tanggal janji pertama juga, dan perubahan harus disetujui pelanggan.

### Contoh: margin kontribusi proyek

Di Studio Kanvas, margin kontribusi proyek adalah pendapatan dikurangi biaya yang langsung berubah karena proyek itu (lihat C02). Ilustrasi:

```
Nilai proyek                        = 24.000.000
Jam anggota 120 jam x 80.000        =  9.600.000
Layanan cloud dan alat khusus proyek =  1.400.000
Margin kontribusi = 24.000.000 - 9.600.000 - 1.400.000 = 13.000.000
Rasio             = 13.000.000 / 24.000.000 = 54,2%
```

Definisi harus menyebut apakah jam pendiri diberi tarif. Kalau jam itu dianggap gratis, margin tampak 22.600.000 atau 94,2% dan proyek yang sebenarnya lemah terlihat hebat.

### Kendalikan perubahan definisi

Definisi boleh berubah, tetapi dengan tanggal dan alasan, dan angka lama diberi tanda atau dihitung ulang. Kalau tidak, grafik akan menunjukkan lompatan yang dikira perubahan kinerja padahal perubahan aturan.

## 4.5 Butiran Data dan Penggabungan Tabel

**Butiran** (grain) adalah arti satu baris. Tabel pesanan bisa berbutir "satu pesanan" atau "satu baris produk di dalam pesanan". Tabel pembayaran berbutir "satu pembayaran". Kesalahan paling berbahaya muncul ketika dua tabel berbutir berbeda digabung tanpa sadar.

### Contoh penghitungan ganda

Pesanan S-101 berisi dua produk, dan dibayar dua kali.

Tabel baris pesanan:

| Pesanan | Produk | Nilai |
|---|---|---|
| S-101 | LP-80 | 600.000 |
| S-101 | LP-120 | 400.000 |

Tabel pembayaran:

| Pesanan | Tanggal | Jumlah |
|---|---|---|
| S-101 | 3 Mei | 500.000 |
| S-101 | 12 Mei | 300.000 |

Kalau keduanya digabung langsung berdasarkan nomor pesanan, setiap baris produk dipasangkan dengan setiap pembayaran, menghasilkan 2 x 2 = 4 baris:

| Produk | Nilai | Bayar |
|---|---|---|
| LP-80 | 600.000 | 500.000 |
| LP-80 | 600.000 | 300.000 |
| LP-120 | 400.000 | 500.000 |
| LP-120 | 400.000 | 300.000 |

```
Jumlah kolom Nilai = 600.000 x 2 + 400.000 x 2 = 2.000.000   (seharusnya 1.000.000)
Jumlah kolom Bayar = (500.000 + 300.000) x 2 = 1.600.000     (seharusnya 800.000)
```

Semua angka menjadi dua kali lipat tanpa pesan kesalahan apa pun. Cara yang benar: **ringkas dulu** tiap tabel ke butiran yang sama, baru gabungkan.

```
Nilai per pesanan S-101 = 1.000.000
Bayar per pesanan S-101 =   800.000
Sisa piutang            =   200.000
```

Aturan praktis: sebelum menggabungkan, tulis "satu baris berarti ..." untuk tiap tabel, lalu pastikan jumlah total setelah penggabungan sama dengan total sebelumnya.

### Fakta dan dimensi

Untuk analisis, pisahkan dua jenis tabel. **Fakta** berisi kejadian dengan angka, misalnya pengiriman (tanggal, kode pelanggan, kode produk, jumlah, nilai). **Dimensi** berisi keterangan yang jarang berubah, misalnya pelanggan (kode, nama, wilayah) dan produk (kode, ukuran). Fakta mengacu ke dimensi lewat kode. Pola ini membuat kamu bisa bertanya "nilai dikirim per wilayah per bulan" tanpa mengetik nama wilayah di setiap baris pengiriman.

Kalau harga produk berubah, simpan harga yang berlaku saat transaksi di tabel fakta, bukan membacanya dari daftar produk. Kalau tidak, laporan bulan lalu ikut berubah saat harga naik.

## 4.6 Dari Sumber ke Laporan

Alur laporan yang sehat punya empat tahap yang dipisah:

1. **Ambil**: salin data mentah dari sumber. Jangan diedit.
2. **Bersihkan**: rapikan format tanggal, kode, dan duplikat dengan aturan tertulis.
3. **Gabung dan hitung**: ringkas ke butiran yang tepat, hitung metrik sesuai kamus.
4. **Tampilkan**: dashboard atau tabel yang hanya membaca hasil tahap 3.

Di spreadsheet, ini berarti lembar terpisah: "Mentah", "Bersih", "Hitung", "Dashboard". Aturan pemisahan ini juga diajarkan di PRE3 bab 1. Kalau ada angka aneh di dashboard, kamu bisa menelusurinya mundur sampai baris mentah.

### Daftar pemetaan kode

Sumber sering memakai nama berbeda. Buat tabel pemetaan:

| Nama di sumber | Kode resmi |
|---|---|
| Toko Makmur | P-017 |
| Tk. Makmur | P-017 |
| Makmur Jaya (cabang) | P-031 |

Jangan menggabungkan karena namanya mirip. Konfirmasi ke orang yang mengenal pelanggan. Baris yang tidak bisa dipetakan jangan dibuang diam-diam; masukkan ke daftar "belum terpetakan" dan tampilkan jumlah serta nilainya. Kalau tidak, total dashboard mengecil dan tidak ada yang sadar.

### Total kontrol

**Total kontrol** adalah jumlah yang harus sama di awal dan akhir proses: jumlah baris, jumlah nilai, jumlah pesanan. Ilustrasi:

```
Baris mentah                    = 126
Baris duplikat dibuang          =   4
Baris batal dikeluarkan         =   5
Baris di hasil                  = 126 - 4 - 5 = 117

Nilai mentah (Rp juta)          = 52,6
Nilai duplikat                  =  1,9
Nilai batal                     =  2,7
Nilai hasil                     = 52,6 - 1,9 - 2,7 = 48,0
```

Kalau laporan menampilkan 46,2 alih-alih 48,0, ada 1,8 juta yang hilang dan kamu tahu harus mencarinya. Tanpa total kontrol, selisih itu tidak akan pernah terlihat.

## 4.7 Membersihkan Data dengan Aturan Tertulis

Data mentah hampir selalu berantakan. Yang membedakan pekerjaan yang bisa dipercaya adalah aturan pembersihan ditulis sehingga orang lain menghasilkan hasil yang sama.

| Masalah | Contoh | Aturan |
|---|---|---|
| Format tanggal campur | 3/5, 5 Mei, 2027-05-03 | Ubah ke tahun-bulan-hari; yang ambigu ditanyakan |
| Satuan campur | 16 kg dan 16.180 g | Satu satuan per kolom, ditulis di judul |
| Kosong | Tanggal kirim tidak diisi | Biarkan kosong dan beri tanda, jangan diisi tebakan |
| Duplikat | Pesanan yang sama diketik dua kali | Cocokkan nomor, pelanggan, tanggal, nilai |
| Angka berupa teks | "Rp 1.500.000" | Ubah ke angka, periksa total |
| Status beragam | "kirim", "Terkirim", "OK" | Daftar status resmi |

Perhatikan format tanggal. Tulisan "3/5" bisa berarti 3 Mei atau 5 Maret. Jangan biarkan komputer menebak. Periksa dengan sumber asli.

Kosong punya arti. Kolom tanggal kirim kosong bisa berarti belum dikirim, atau sudah dikirim tetapi lupa dicatat. Kalau kamu mengisinya dengan tanggal janji, ketepatan kirim naik secara palsu. Tandai "belum tahu" dan selesaikan dengan bertanya.

Duplikat perlu kehati-hatian. Dua pesanan dengan pelanggan, nilai, dan tanggal yang sama bisa saja dua pesanan sungguhan. Hapus hanya setelah dicek, dan simpan daftar baris yang dibuang beserta alasannya. Daftar ini bagian dari total kontrol.

Terbaik dari semuanya: cegah di hulu. Kalau satu kesalahan muncul berulang, ubah formulirnya: daftar pilihan untuk status, kode pelanggan yang dipilih alih-alih diketik, tanggal dari pemilih tanggal. Membersihkan setiap minggu adalah tanda bahwa sumbernya belum diperbaiki.

## 4.8 Waktu: Tanggal Acuan dan Tutup Periode

Sebagian besar perbedaan angka berasal dari waktu. Untuk tiap metrik, tentukan **tanggal acuan**: tanggal mana yang memutuskan sebuah kejadian masuk periode mana.

| Metrik | Tanggal acuan yang masuk akal |
|---|---|
| Nilai pesanan | Tanggal dikonfirmasi |
| Nilai dikirim | Tanggal surat jalan diterima |
| Uang diterima | Tanggal uang masuk rekening atau laci |
| Tingkat gagal | Tanggal batch diproduksi |
| Keluhan | Tanggal diterima (dan catat tanggal batch) |

Ilustrasi: kiriman dibawa 31 Mei sore dan diterima toko 1 Juni. Kalau acuannya tanggal dibawa, masuk Mei; kalau tanggal diterima, masuk Juni. Keduanya bisa dipilih, tetapi harus satu dan konsisten.

**Tutup periode** adalah batas setelah angka bulan itu dianggap final. Contoh aturan: tanggal 3 bulan berikutnya, semua surat jalan dan pembayaran bulan lalu sudah dimasukkan, dicocokkan, lalu dikunci. Sesudahnya, koreksi masuk sebagai catatan dengan tanggal, bukan mengubah diam-diam. Tanpa tutup periode, angka bulan lalu yang kamu presentasikan minggu depan bisa berbeda dari yang kemarin.

Simpan juga salinan ringkasan yang sudah ditutup. Ketika ada yang bertanya "bukankah bulan lalu 41?", kamu bisa menunjukkan versi dan koreksinya.

## 4.9 Membangun Versi Spreadsheet

Contoh susunan untuk ketepatan kirim. Lembar "Bersih" punya kolom: nomor pesanan, kode pelanggan, tanggal janji, tanggal kirim lengkap, status, nilai.

Tambahkan kolom bantu di lembar "Hitung":

```
Jatuh tempo minggu ini : =AND(TanggalJanji>=Awal; TanggalJanji<=Akhir; Status<>"Batal")
Tepat                  : =AND(JatuhTempo; TanggalKirim<>""; TanggalKirim<=TanggalJanji)
Ketepatan kirim        : =COUNTIF(KolomTepat;TRUE) / COUNTIF(KolomJatuhTempo;TRUE)
```

Nama fungsi dan pemisah argumen bergantung pada bahasa dan pengaturan aplikasimu, jadi sesuaikan. Intinya tetap: logika terlihat di kolom bantu, bukan tersembunyi dalam satu rumus panjang. Tangani juga penyebut nol: kalau minggu itu tidak ada pesanan jatuh tempo, tampilkan "tidak ada" dan jangan 0% atau 100%.

Sebelum dipakai, uji dengan data buatan yang jawabannya kamu tahu: lima pesanan, satu batal, satu terlambat, satu kosong tanggal kirimnya. Hitung dengan tangan dulu:

```
Jatuh tempo (tanpa yang batal) = 4
Tepat                          = 4 - 1 terlambat - 1 belum dikirim = 2
Ketepatan                      = 2 / 4 = 50%
```

Kalau rumus menghasilkan angka lain, rumusnya yang diperbaiki. Uji ini diulang setiap kali struktur lembar berubah.

## 4.10 Rekonsiliasi Antar Sumber

Rekonsiliasi membandingkan dua sumber yang seharusnya sepakat, lalu menjelaskan selisihnya. Contoh penting: daftar pembayaran dengan mutasi rekening dan buku kas.

Ilustrasi bulan itu: daftar pembayaran menyebut Rp37,0 juta. Rekening dan kas menunjukkan Rp36,2 juta.

| Penjelasan selisih | Rp juta |
|---|---|
| Biaya layanan pembayaran dipotong otomatis | 0,2 |
| Transfer pelanggan belum dicatat pembayarannya | -0,4 |
| Pembayaran dicatat ganda | 1,0 |
| Selisih bersih | 0,8 |

```
Selisih = 37,0 - 36,2 = 0,8 juta
Penjelasan = 0,2 - 0,4 + 1,0 = 0,8 juta
```

Tanda positif berarti daftar lebih besar daripada rekening. Perbaikan yang dilakukan berbeda: biaya layanan dicatat sebagai biaya, transfer yang belum tercatat dimasukkan, pembayaran ganda dibatalkan dengan catatan. Selisih yang belum bisa dijelaskan ditampilkan apa adanya, jangan disamarkan sebagai "lain-lain". Kebiasaan rekonsiliasi juga melindungi dari kecurangan (FIN2 bab 7).

Tentukan jadwal: kas harian, piutang mingguan, stok saat opname.

## 4.11 Jembatan Stok: Memeriksa Angka dengan Logika Saldo

Banyak data punya bentuk saldo: awal ditambah masuk dikurangi keluar sama dengan akhir. Persamaan ini gratis dan kuat untuk memeriksa. Ilustrasi barang jadi dalam paket:

```
Saldo awal                        =  120
Ditambah hasil produksi lolos     =  480
Dikurangi dikirim                 = -450
Dikurangi cacat ditemukan di rak  =  -10
Saldo akhir menurut catatan       = 120 + 480 - 450 - 10 = 140
Hitung fisik                      =  132
Selisih                           = 132 - 140 = -8
```

Selisih -8 paket setara sekitar 1,7% dari hasil produksi periode itu (8 dari 480). Yang lebih penting dari persentasenya adalah penjelasannya. Kemungkinan: kiriman tanpa surat jalan, contoh yang diberikan ke calon pelanggan tanpa dicatat, hasil produksi dicatat sebelum diperiksa, atau salah hitung. Tiap kemungkinan punya bukti yang bisa dicari.

Catat selisih sebagai koreksi dengan alasan "belum diketahui" bila memang belum diketahui, lalu lihat apakah berulang. Selisih yang selalu negatif pada barang tertentu jauh lebih informatif daripada satu kejadian.

Pola yang sama dipakai untuk piutang (saldo awal + tagihan - pembayaran - koreksi = saldo akhir) dan kas. Kalau sebuah dashboard menampilkan saldo, sebaiknya kamu bisa menampilkan juga jembatannya saat ditanya.

## 4.12 Data yang Belum Ada

Kadang pertanyaan penting tidak bisa dijawab karena datanya tidak pernah dicatat. "Mengapa pesanan terlambat?" membutuhkan kolom sebab keterlambatan. Jangan menambah dua puluh kolom; tambahkan satu dengan pilihan pendek: bahan telat, kapasitas penuh, gagal mutu, pengantaran, perubahan pelanggan, lain-lain. Kalau "lain-lain" sering dipilih, perbaiki daftarnya.

Sebelum menambah kolom, jawab tiga hal: keputusan apa yang akan berubah, siapa mengisi dan pada saat apa, serta kapan kolom dihapus kalau tidak pernah dipakai. Setiap kolom punya biaya pengisian, dan orang yang lelah mengisinya akan asal memilih.

Untuk pertanyaan yang jarang, tidak perlu pencatatan permanen. Lakukan pengamatan selama dua minggu, ambil keputusan, lalu hentikan. Ilustrasi: dari 24 pesanan yang terlambat dalam pengamatan, 14 karena bahan, 6 karena kapasitas, 4 lainnya.

```
Bagian karena bahan = 14 / 24 = 58,3%
```

Dengan 24 kejadian, angka itu kasar, tetapi sudah cukup untuk memulai pemeriksaan pada pembelian bahan (OPS3 bab 4) sebelum mempertimbangkan menambah kapasitas.

## 4.13 Merancang Dashboard dari Keputusan

Banyak dashboard gagal karena dibuat dari data yang tersedia, bukan dari keputusan yang dibutuhkan. Urutan yang benar:

1. Siapa yang akan melihat?
2. Keputusan apa yang ia ambil, dan seberapa sering?
3. Angka apa yang akan mengubah keputusan itu?
4. Dari sumber mana angkanya?

Tulis sebagai kalimat: "Setiap Senin, Pak Hasan memutuskan batch mana yang didahulukan, berdasarkan pesanan jatuh tempo, stok jadi tersedia, dan bahan yang menipis." Angka yang tidak muncul di kalimat seperti ini layak dicoret.

### Tiga tingkat tampilan

| Tingkat | Pembaca | Irama | Contoh isi |
|---|---|---|---|
| Operasional | Operator, Dina | Harian | Pesanan hari ini, bahan kurang |
| Taktis | Dina, Pak Hasan | Mingguan | Ketepatan kirim, tingkat gagal, piutang lewat tempo |
| Pemilik | Pak Hasan | Bulanan | Nilai dikirim, margin, kas, rencana |

Dashboard lantai produksi dan contoh pembacaan mingguannya ada di OPS4 bab 6. Yang ditambahkan di sini adalah hubungan antar tingkat: angka bulanan harus bisa ditelusuri ke angka mingguan, lalu ke baris sumber. Kalau margin turun, pemilik harus bisa bertanya "di produk mana" dan "di pesanan mana".

### Susunan satu layar

Taruh yang paling membutuhkan tindakan di kiri atas. Setiap angka dilengkapi: nilai, pembanding (target atau periode lalu), arah yang baik, dan tanggal data. Contoh kartu:

```
Ketepatan kirim: 75%   (target 90%, minggu lalu 90%)
Penyebut: 16 pesanan. Data sampai Jumat 17.00
Tindakan: Dina, telusuri 4 pesanan terlambat, Senin
```

Penyebut ditampilkan karena "75%" dari 4 pesanan sangat berbeda dari 75% dari 400 pesanan.

## 4.14 Membaca Tampilan Tanpa Tertipu

### Persentase tanpa penyebut

Minggu lalu 1 dari 2 batch gagal (50%), minggu ini 2 dari 10 (20%). Judul "tingkat gagal turun 30 poin" terdengar hebat, padahal jumlah batch gagal naik dari 1 ke 2. Selalu tampilkan pembilang dan penyebut.

### Rata-rata sederhana lawan tertimbang

Margin dua produk (ilustrasi):

| Produk | Nilai dikirim (Rp juta) | Margin |
|---|---|---|
| LP-80 | 30 | 40% |
| LP-120 | 10 | 20% |

```
Rata-rata sederhana   = (40% + 20%) / 2 = 30%
Rata-rata tertimbang  = (30 x 40% + 10 x 20%) / 40 = (12 + 2) / 40 = 35%
```

Margin gabungan yang benar 35%, karena sebagian besar penjualan datang dari produk bermargin tinggi.

### Campuran yang berubah

Margin gabungan bisa turun meski margin tiap produk tetap. Bulan berikutnya LP-80 dikirim 10 juta dan LP-120 30 juta, margin masing-masing masih 40% dan 20%:

```
Margin gabungan = (10 x 40% + 30 x 20%) / 40 = (4 + 6) / 40 = 25%
```

Gabungan turun dari 35% ke 25% tanpa ada produk yang memburuk. Tindakannya bukan memperbaiki proses, melainkan memahami mengapa campuran berubah: musim, pelanggan baru, atau harga.

### Sumbu dan pilihan grafik

Pakai batang untuk membandingkan kategori, garis untuk perubahan waktu, tabel untuk nilai persis. Batang harus mulai dari nol; memotong sumbu membesar-besarkan perbedaan kecil. Hindari grafik lingkaran dengan banyak potongan. Warna hanya untuk menandai yang perlu perhatian, dan jangan mengandalkan warna saja: tambahkan teks atau tanda.

### Pembanding yang adil

Membandingkan bulan musim ramai dengan bulan sepi menyesatkan. Bandingkan dengan periode setara bila datanya ada, atau tandai musimnya. Untuk hari kerja berbeda, hitung per hari: 42 batch dalam 21 hari adalah 2,0 per hari; 40 batch dalam 16 hari adalah 2,5 per hari. Total turun, laju naik.

## 4.15 Dari Angka ke Keputusan

### Variasi biasa dan sinyal

Angka selalu naik turun. Kalau setiap goyangan memicu tindakan, tim lelah dan kebijakan berubah-ubah. Ilustrasi tingkat gagal delapan minggu (persen): 4,8; 5,3; 4,6; 5,1; 4,9; 5,2; 4,7; 5,0.

```
Jumlah    = 39,6
Rata-rata = 39,6 / 8 = 4,95%
Rentang   = 4,6% sampai 5,3%
```

Minggu kesembilan 5,4% sedikit di atas rentang: perhatikan, jangan panik. Minggu kesembilan 7,5% jauh di luar rentang: cari sebabnya, batch mana, bahan mana, suhu berapa. Ini saringan kasar; C05 membahas variasi dan pengujian lebih teliti. Perhatikan juga pola: enam minggu berturut-turut naik layak diperiksa walaupun tiap angka masih dalam rentang.

### Catatan tindakan

Dashboard tanpa catatan tindakan hanya dipandang. Simpan tabel kecil:

| Tanggal | Angka | Dugaan sebab | Tindakan | Pemilik | Cek ulang |
|---|---|---|---|---|---|
| 8 Mei | Ketepatan 75% | Bahan telat datang | Pesan lebih awal | Dina | 22 Mei |

Kolom "dugaan" penting: tulis sebagai dugaan sampai ada bukti. Pada tanggal cek ulang, lihat apakah angkanya berubah. Kalau tidak, dugaan salah atau tindakannya tidak dikerjakan.

### Hati-hati dengan angka yang dijadikan target

Angka yang dipakai menilai orang cenderung dipermainkan. Kalau Dina dinilai dari ketepatan kirim, ada godaan memberi tanggal janji yang jauh. Kalau operator dinilai dari tingkat gagal, batang cacat bisa diloloskan. Pasangkan dengan angka penyeimbang (lama janji, keluhan pelanggan) dan jangan jadikan dashboard alat mempermalukan.

## 4.16 Dashboard Studio Kanvas

Data dashboard tidak hanya untuk pabrik. Studio Kanvas, dengan 2-3 orang, butuh angka yang berbeda. Contoh ilustrasi:

| Pertanyaan | Metrik | Irama |
|---|---|---|
| Cukupkah pekerjaan? | Nilai pipeline tertimbang (bab 3) | Mingguan |
| Sanggupkah tim? | Jam terjadwal dibanding jam tersedia | Mingguan |
| Sehatkah proyek? | Margin kontribusi per proyek | Per proyek |
| Amankah kas? | Perkiraan kas 13 minggu (FIN2 bab 2) | Mingguan |

Contoh beban: tiga orang masing-masing 30 jam kerja proyek per minggu (sisanya untuk penjualan dan administrasi), jadi tersedia 90 jam. Jadwal minggu depan meminta 108 jam.

```
Beban = 108 / 90 = 120%
Kelebihan = 108 - 90 = 18 jam
```

Beban 120% bukan prestasi. Itu tanda bahwa sesuatu akan terlambat atau dikerjakan lembur. Keputusannya: geser jadwal, kurangi lingkup, atau tambah bantuan, dan lakukan sebelum klien dijanjikan tanggal.

Untuk produk media atau AI yang baru dirintis, waspadai angka yang terasa menyenangkan tetapi tidak mengubah keputusan, seperti jumlah tayangan. Pasangkan dengan angka yang dekat dengan tujuan: pengguna yang kembali, pelanggan yang membayar, biaya per pengguna.

## 4.17 Rapat yang Memakai Angka

Dashboard paling berguna dalam rapat pendek dengan aturan. Susunan 30 menit:

| Menit | Kegiatan |
|---|---|
| 0-5 | Cek tanggal data dan koreksi yang ada |
| 5-10 | Tindakan minggu lalu: selesai atau belum |
| 10-20 | Hanya angka yang di luar batas |
| 20-28 | Putuskan tindakan, pemilik, tanggal |
| 28-30 | Catat |

Aturan yang menjaga kejujuran: angka buruk dibahas sebagai masalah proses, bukan untuk mencari orang yang disalahkan. Kalau orang dihukum karena melapor angka jelek, mereka akan berhenti mencatat atau mulai memperindahnya, dan dashboard jadi tidak berguna. Ucapkan terima kasih kepada orang yang menemukan salah hitung.

Kalau keputusan yang diambil tidak memerlukan angka, jangan paksakan. Ada hal yang lebih baik dibicarakan langsung, misalnya hubungan dengan pelanggan lama atau keluhan karyawan.

## 4.18 Menyampaikan Angka kepada Pemilik

Pak Hasan tidak perlu membaca tabel 200 baris. Susun ringkasan lima baris dengan urutan tetap:

1. Apa yang terjadi (angka dan pembandingnya).
2. Seberapa yakin (penyebut, data sementara atau final).
3. Apa kemungkinan sebabnya, ditandai sebagai dugaan.
4. Apa yang kamu usulkan.
5. Keputusan apa yang kamu minta darinya.

Contoh ilustrasi: "Ketepatan kirim minggu ini 3 dari 5 pesanan, target 9 dari 10. Data sampai Jumat sore, satu pesanan belum pasti. Dugaan sebab: bahan warna terlambat. Usul: cek pesanan bahan tiap Senin. Saya perlu persetujuan menambah batas minimum bahan."

Pakai bahasa yang dipakai di pabrik, bukan istilah dashboard. Orang yang ilmunya lahir dari pengalaman sering membaca tanda yang tidak ada di data, misalnya warna lilin saat dicetak. Tanyakan pendapatnya dulu, lalu bandingkan dengan angka. Kalau keduanya berbeda, itu kesempatan memeriksa datanya, bukan membuktikan siapa yang benar.

## 4.19 Menjaga Kepercayaan

Sekali orang menemukan angka salah, mereka kembali ke catatan pribadi. Cara menjaga:

- **Tanda kesegaran**: "data sampai tanggal ..., diperbarui oleh ...".
- **Status**: sementara atau sudah ditutup. Angka bulan berjalan boleh berubah; angka bulan yang sudah ditutup berubah hanya dengan catatan.
- **Catatan perubahan**: kalau angka lama diperbaiki, tulis apa, kapan, mengapa, dan berapa.
- **Satu pintu koreksi**: orang yang menemukan salah melapor ke pemilik data, bukan mengubah dashboard.
- **Uji berkala**: sekali sebulan ambil satu angka dashboard, telusuri sampai bukti asli.

Ilustrasi catatan perubahan:

```
12 Juni: nilai dikirim Mei dikoreksi 41,0 -> 40,2 juta.
Sebab: retur S-118 (0,8 juta) belum dicatat saat penutupan.
```

### Bila satu orang pegang semuanya

Kalau hanya Dina yang tahu cara membuat laporan, laporan hilang saat Dina cuti. Tulis satu halaman: urutan langkah, lokasi berkas, aturan pembersihan, dan total kontrol yang harus cocok. Minta orang lain mencobanya sekali.

## 4.20 Alat: Mulai Sekecil Mungkin

Untuk tim 3-4 orang, urutan yang wajar: spreadsheet dengan lembar terpisah, lalu alat visualisasi yang membaca spreadsheet atau basis data bila spreadsheet terasa berat, lalu gudang data hanya bila ada banyak sumber dan orang yang merawatnya. Studio Kanvas mungkin tergoda membangun pipa data canggih. Tanyakan: siapa yang memperbaikinya ketika sumber berubah bentuk pada hari sibuk?

Saat memakai layanan daring atau alat berbasis AI untuk meringkas data, periksa apa yang dikirim keluar. Jangan menyalin data pelanggan, gaji, atau takaran ke layanan yang syaratnya belum kamu baca. Cek kebijakan terbaru penyedia. Ringkasan buatan AI juga bisa salah menghitung atau mengarang sebab, jadi cocokkan setiap angka dengan hasil hitunganmu sendiri.

## 4.21 Contoh Terpandu: Laporan Mingguan Pelita Jaya

Semua ilustrasi. Sumber: daftar pesanan, lembar batch, daftar pembayaran.

**Pertanyaan**: apakah janji kirim terpenuhi, apa sebabnya bila tidak, dan siapa yang harus ditagih?

Data minggu itu:

| Pesanan | Janji | Kirim lengkap | Nilai (Rp juta) | Dibayar | Jatuh tempo bayar |
|---|---|---|---|---|---|
| S-201 | Senin | Senin | 1,5 | 1,5 | Lunas |
| S-202 | Selasa | Rabu | 3,0 | 0 | Belum |
| S-203 | Rabu | Rabu | 2,4 | 0 | Sudah lewat |
| S-204 | Kamis | Kamis | 0,9 | 0,9 | Lunas |
| S-205 | Jumat | Belum (stok kurang) | 2,2 | 0 | Belum ditagih |

Hitungan:

```
Jatuh tempo kirim minggu ini = 5 pesanan
Tepat lengkap                = S-201, S-203, S-204 = 3
Ketepatan kirim              = 3 / 5 = 60%

Nilai dikirim  = 1,5 + 3,0 + 2,4 + 0,9 = 7,8
Dibayar        = 1,5 + 0,9 = 2,4
Belum dibayar  = 7,8 - 2,4 = 5,4   (S-202 3,0 dan S-203 2,4)
Lewat tempo    = 2,4 (S-203)
```

Pembacaan: ketepatan 60% dengan penyebut hanya 5 pesanan, jadi satu pesanan sama dengan 20 poin. Penyebab S-205 sudah diketahui (stok kurang); S-202 perlu ditanyakan. Tagihan lewat tempo hanya S-203, sedangkan S-202 belum jatuh tempo. Tindakan: Pak Hasan menjadwalkan produksi untuk S-205, Dina memberi tahu pelanggannya hari ini dan menagih S-203 dengan sopan.

Perhatikan bahwa S-205 bernilai 2,2 juta tidak masuk "nilai dikirim" walaupun sudah dipesan. Orang yang menyebutnya "penjualan minggu ini 10 juta" sedang memakai angka pesanan (1,5 + 3,0 + 2,4 + 0,9 + 2,2 = 10,0).

## 4.22 Tiga Puluh Hari Pertama

Jangan mulai dengan dashboard lengkap. Susunan empat minggu yang realistis untuk 8-10 jam belajar dan kerja per minggu:

**Minggu 1: satu keputusan dan peta data.** Pilih keputusan yang paling sering diperdebatkan. Petakan sumbernya dan tulis satu entri kamus metrik. Periksa 20 baris acak. Belum ada grafik.

**Minggu 2: rapikan sumber.** Sepakati kode pelanggan, daftar status, format tanggal, dan siapa mengisi kapan. Tanda keberhasilannya bukan berkas yang cantik, melainkan baris baru yang masuk dalam keadaan bersih.

**Minggu 3: hitung dengan dua cara.** Hitung metrik di spreadsheet, lalu hitung sekali dengan tangan dari bukti. Cocokkan total kontrol. Selisih dicatat beserta sebabnya.

**Minggu 4: tampilkan dan pakai.** Satu layar, satu rapat pendek, satu tindakan dengan pemilik dan tanggal. Tanyakan kepada pemakai angka apa yang membingungkan.

Di akhir bulan, putuskan: lanjutkan, ubah, atau hentikan. Berhenti adalah hasil yang sah bila angka itu tidak mengubah keputusan siapa pun. Baru kalau metrik pertama sudah dipercaya, tambahkan yang kedua.

Pembagian kerja antara kamu dan Studio Kanvas juga perlu jelas sejak awal. Orang pabrik memegang definisi dan kebenaran data karena merekalah yang tahu apa yang terjadi di lantai kerja. Studio Kanvas membantu merapikan alur, rumus, dan tampilan. Kalau definisi ditulis oleh orang yang tidak pernah melihat pengiriman berlangsung, pengecualian akan terlewat: kiriman yang diambil sendiri oleh pelanggan, pesanan sampel, atau barang titip jual yang belum menjadi penjualan.

## 4.23 Studi Kasus

### Kasus 1: Dua margin di Studio Kanvas

Raka menghitung margin proyek 62% dan Bayu 38%. Raka tidak memasukkan jam pendiri; Bayu memasukkan jam semua orang termasuk revisi gratis. Perdebatan berhenti setelah kamus metrik ditulis: jam semua orang dicatat dengan tarif internal yang disepakati, revisi di luar lingkup dicatat terpisah. Margin baru dipakai untuk memutuskan harga penawaran berikutnya. Angka lama ditandai "definisi lama" dan tidak dibandingkan langsung.

### Kasus 2: Dashboard yang menipu

Studio Kanvas membuat dashboard pabrik dengan 18 grafik warna-warni. Dua minggu pertama ramai dilihat, lalu dilupakan. Setelah ditanya, Pak Hasan hanya memerlukan tiga hal pada Senin pagi: pesanan yang jatuh tempo, bahan yang kurang, dan batch kemarin yang gagal. Dashboard dipangkas menjadi satu layar tiga bagian dan dicetak di kertas. Keputusan yang dihasilkan lebih banyak daripada versi 18 grafik. Ukuran keberhasilan dashboard adalah tindakan yang lahir darinya.

### Kasus 3: Angka yang "dirapikan"

Menjelang rapat keluarga, seorang anggota tim diminta membuat ketepatan kirim terlihat lebih baik karena ada tamu calon pemodal. Usulnya: hilangkan dua pesanan terlambat karena "kasus khusus". Ini manipulasi. Yang benar: tampilkan angka menurut definisi yang tertulis, lalu jelaskan kasus khusus dalam catatan terpisah beserta tindakannya. Mengubah definisi hanya boleh lewat keputusan yang dicatat, berlaku ke depan, dan diberi tahu kepada pembaca. Angka yang direkayasa untuk pemodal bisa berujung pada keputusan keliru dan masalah hukum.

## 4.24 Kesalahan Umum

1. **Membuat grafik sebelum definisi.** Orang berdebat tentang gambar, bukan tentang pekerjaan.
2. **Mengedit angka di lapisan tampilan.** Sumber dan laporan berpisah.
3. **Menggabungkan tabel berbutir berbeda** sehingga terhitung ganda.
4. **Membuang baris yang tidak cocok tanpa memberi tahu.**
5. **Persentase tanpa penyebut** dan rata-rata dari rata-rata.
6. **Terlalu banyak angka.** Semua terasa penting, tidak ada yang ditindaklanjuti.
7. **Tidak ada tanggal data**, sehingga angka lama dikira hari ini.
8. **Menampilkan data sensitif** (gaji, takaran, data pelanggan) kepada yang tidak perlu.

### Pertanyaan yang sering muncul

**Haruskah semua angka otomatis?** Tidak. Angka yang dipakai seminggu sekali dan diisi dalam sepuluh menit boleh tetap manual, asalkan sumber dan aturannya tertulis. Otomatiskan ketika pengisian sering salah atau memakan waktu yang terasa.

**Bagaimana kalau pemilik lebih percaya buku tulisnya?** Jangan memaksa. Jalankan keduanya sebentar, bandingkan, dan selidiki selisihnya bersama. Kadang buku tulis benar dan dashboard salah. Kepercayaan tumbuh dari selisih yang dijelaskan, bukan dari perdebatan tentang alat.

**Berapa banyak angka yang cukup?** Sebanyak yang bisa ditindaklanjuti oleh orang yang membacanya. Kalau satu angka tidak pernah mengubah apa pun selama dua bulan, pindahkan ke lampiran.

## Rangkuman

Angka yang berbeda sering mengukur hal berbeda, jadi beri nama dan jembatani. Sumber kebenaran tunggal berarti satu sumber per fakta, satu definisi per angka, dan laporan yang dihitung dari sumber. Buat peta data dan kamus metrik sebelum grafik. Pahami butiran sebelum menggabungkan tabel, periksa dengan total kontrol, dan rekonsiliasikan antar sumber. Rancang dashboard dari keputusan, tampilkan penyebut dan pembanding, waspadai rata-rata dan perubahan campuran, bedakan variasi biasa dari sinyal, dan catat tindakan. Kepercayaan dijaga dengan tanggal data, catatan koreksi, dan uji telusur.

## Glosarium

- **Sumber kebenaran tunggal**: kesepakatan satu sumber resmi per fakta dan satu definisi per angka.
- **Metrik**: angka yang dihitung dengan aturan tetap.
- **Kamus metrik**: daftar definisi metrik.
- **Butiran (grain)**: arti satu baris di sebuah tabel.
- **Fakta**: tabel kejadian berisi angka.
- **Dimensi**: tabel keterangan yang menjelaskan fakta.
- **Total kontrol**: jumlah pembanding untuk memastikan tidak ada data hilang atau ganda.
- **Rekonsiliasi**: penjelasan selisih antara dua sumber.
- **Rata-rata tertimbang**: rata-rata yang memperhitungkan besar tiap bagian.
- **Kesegaran data**: seberapa baru data yang ditampilkan.
- **Angka penyeimbang**: metrik pendamping agar target tidak dikejar dengan cara merusak.

## Soal Latihan

### A. Konsep

1. Mengapa nilai pesanan, nilai kirim, dan uang diterima bisa berbeda, dan kapan masing-masing dipakai?
2. Sebutkan tiga syarat sumber kebenaran tunggal. Mengapa "semua dalam satu berkas" tidak cukup?
3. Apa itu butiran, dan mengapa penggabungan butiran berbeda berbahaya?
4. Mengapa persentase harus ditampilkan bersama penyebutnya?
5. Apa risiko menjadikan satu metrik sebagai target penilaian orang, dan bagaimana menguranginya?

### B. Hitungan dan Penerapan

6. Pesanan dikonfirmasi bulan ini 60; yang belum dikirim 15; kiriman pesanan bulan lalu 5; kiriman belum dibayar 18; pembayaran tagihan lama 11 (Rp juta). Hitung nilai dikirim dan uang diterima.
7. Sebuah pesanan punya 3 baris produk senilai 500.000, 300.000, 200.000, dan 2 pembayaran senilai 400.000 dan 100.000. Berapa jumlah baris hasil gabungan langsung, berapa total nilai dan bayar yang keliru, dan berapa sisa piutang yang benar?
8. Tiga produk: A nilai 50 margin 30%, B nilai 30 margin 40%, C nilai 20 margin 10%. Hitung rata-rata sederhana dan tertimbang.
9. Baris mentah 240 dengan nilai 96,0; duplikat 6 baris senilai 2,4; batal 9 baris senilai 3,6. Hitung baris dan nilai hasil. Laporan menampilkan 88,5: berapa yang hilang?
10. Tingkat gagal enam minggu: 3,9; 4,2; 4,0; 4,4; 3,8; 4,1 (persen). Hitung rata-rata dan rentang, lalu nilai minggu ketujuh yang 6,0%.

### C. Kasus

11. Studio Kanvas diminta membuat dashboard untuk Pelita Jaya. Pak Hasan ingin "semua angka". Susun rencana: tiga keputusan, maksimal tujuh metrik, satu entri kamus metrik lengkap, dan data yang tidak boleh ditampilkan.
12. Laporan bulan lalu menyebut nilai dikirim 45 juta, tetapi daftar surat jalan menjumlah 41 juta, dan rapat besok. Jelaskan langkah pemeriksaanmu, apa yang kamu sampaikan bila selisih belum ketemu, dan apa yang tidak akan kamu lakukan.

## Tugas Lapangan: Satu Metrik yang Dipercaya

Kerjakan tiga sampai empat jam.

1. Pilih satu keputusan yang rutin diambil di pabrik atau Studio Kanvas.
2. Buat peta data untuk sumbernya, termasuk pemilik dan kesegaran.
3. Tulis entri kamus metrik lengkap, lalu minta dua orang menghitung dari data yang sama. Kalau hasilnya berbeda, perbaiki definisi.
4. Buat lembar terpisah Mentah, Bersih, Hitung, Tampil. Tulis dua total kontrol.
5. Telusuri satu angka sampai bukti asli dan catat apa yang kamu temukan.

Gunakan data samaran. Jangan menyalin takaran atau data pribadi.

## Bacaan Lanjutan

- Stephen Few, *Information Dashboard Design*. Prinsip tampilan ringkas yang jujur.
- Ralph Kimball dan Margy Ross, *The Data Warehouse Toolkit*. Butiran, fakta, dan dimensi.
- Darrell Huff, *How to Lie with Statistics*. Cara angka dan grafik menyesatkan.
- Douglas W. Hubbard, *How to Measure Anything*. Mengukur hal yang tampak sulit diukur.
