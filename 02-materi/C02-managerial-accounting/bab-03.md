# Bab 3. Job Costing dan Process Costing

> C02 Managerial Accounting. Bab ini menjawab pertanyaan yang kelihatannya sederhana: berapa biaya membuat barang ini, atau mengerjakan pekerjaan ini? Siapkan spreadsheet. Semua angka di bab ini adalah **angka ilustrasi** dan **ilustrasi terpisah** dari data baku Pelita Jaya di C01, kecuali disebut lain.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan job costing (biaya per pesanan) dan process costing (biaya per proses), serta memilih yang cocok untuk suatu usaha.
2. Menelusuri aliran biaya dari bahan baku, barang dalam proses, barang jadi, sampai harga pokok penjualan.
3. Menghitung dan memakai tarif overhead yang ditetapkan di muka, lalu menangani selisih antara overhead yang dibebankan dan yang benar-benar terjadi.
4. Menyusun kartu biaya pesanan untuk pesanan lilin khusus dan untuk proyek software.
5. Menghitung unit ekuivalen dan biaya per unit dengan metode rata-rata tertimbang dan FIFO.
6. Merancang pencatatan sederhana di pabrik kecil supaya angka biaya bisa dipercaya.

Kalau setelah bab ini kamu bisa menjawab "pesanan 500 lilin suvenir itu menghabiskan biaya berapa, dan kita untung atau tidak", tujuannya tercapai.

## Cara Belajar Bab Ini

Alokasikan satu sampai dua minggu. Baca 3.1 sampai 3.4 untuk kerangkanya, lalu kerjakan sendiri kartu biaya di 3.5 sebelum melihat hasilnya. Bagian unit ekuivalen (3.8) biasanya paling membingungkan. Jangan dihafal. Gambar dulu arus unitnya di kertas: berapa yang sudah ada, berapa yang masuk, berapa yang selesai, berapa yang masih setengah jadi. Kalau jumlah unit sudah cocok, hitungan uangnya tinggal mengikuti.

Sebelum mulai, pastikan kamu masih ingat dua hal dari bab 1: perbedaan biaya **langsung** dan **tidak langsung**, dan perbedaan biaya **tetap** dan **variabel**. Keduanya dipakai terus di sini.

## 3.1 Dari Biaya ke Harga Pokok

Di C01 kamu melihat bahwa bahan yang dibeli tidak langsung menjadi beban. Ia menjadi persediaan, dan baru menjadi **harga pokok penjualan** (cost of goods sold, HPP) saat barangnya terjual. Sekarang kita membuka kotak di tengahnya: bagaimana nilai persediaan barang jadi itu dihitung untuk satu pesanan, satu batch, atau satu lusin lilin.

Biaya untuk membuat barang lazim dipecah menjadi tiga unsur:

| Unsur | Istilah Inggris | Contoh di pabrik lilin | Bisa ditelusuri ke produk? |
|---|---|---|---|
| Bahan langsung | Direct materials | Parafin, sumbu, pewarna, pewangi, kemasan | Ya |
| Tenaga kerja langsung | Direct labor | Upah jam orang yang menuang dan mencetak | Ya |
| Overhead pabrik | Manufacturing overhead | Gas, listrik produksi, penyusutan alat, sewa area produksi, sabun pembersih cetakan, upah pengawas | Tidak secara praktis |

Dua gabungan sering dipakai. **Prime cost** (biaya utama) adalah bahan langsung ditambah tenaga kerja langsung. **Conversion cost** (biaya konversi) adalah tenaga kerja langsung ditambah overhead, yaitu biaya untuk mengubah bahan menjadi produk. Istilah biaya konversi akan penting sekali di process costing.

Yang **tidak** masuk biaya produk adalah biaya penjualan dan administrasi, misalnya ongkos iklan, gaji admin, atau biaya pengiriman ke pelanggan. Untuk pelaporan keuangan, biaya itu menjadi beban periode. Namun saat menilai apakah sebuah pesanan menguntungkan, kamu tetap harus memperhitungkannya. Angka biaya produk bukan seluruh biaya.

### Mengapa tidak cukup dengan rata-rata saja

Cara paling malas adalah membagi seluruh biaya produksi sebulan dengan jumlah lilin yang dibuat. Cara itu memberi satu angka, misalnya Rp 3.750 per lilin. Masalahnya, angka itu benar hanya kalau semua lilin sama. Begitu ada pelanggan memesan 500 lilin suvenir dengan pewangi, pewarna khusus, kemasan bertali, dan cetakan yang harus dipasang ulang, rata-rata itu menipu. Pesanan khusus memakai lebih banyak bahan, waktu, dan perhatian, tetapi rata-rata membuatnya terlihat sama murahnya dengan lilin polos.

Sistem biaya adalah cara mengumpulkan biaya ke **objek biaya** (cost object), yaitu apa pun yang ingin kamu ketahui biayanya: sebuah pesanan, sebuah batch, sebuah proses, sebuah proyek, atau seorang pelanggan.

## 3.2 Dua Sistem Dasar: Job dan Process

### Job costing

**Job costing** (biaya per pesanan) mengumpulkan biaya untuk setiap pekerjaan yang bisa dibedakan. Setiap pekerjaan punya nomor, kartu biaya sendiri, dan biasanya pelanggan sendiri. Cocok kalau setiap pekerjaan berbeda bahan, waktu, atau spesifikasinya. Contoh: percetakan undangan, bengkel las, kontraktor renovasi, firma konsultan, studio software yang mengerjakan proyek, dan pabrik lilin ketika membuat suvenir pesanan.

### Process costing

**Process costing** (biaya per proses) mengumpulkan biaya per departemen atau tahap produksi selama suatu periode, lalu membaginya ke unit yang diproses. Cocok kalau produknya seragam dan mengalir terus. Contoh: semen, air minum kemasan, minyak goreng, dan lilin putih polos yang dibuat ribuan per minggu dengan cara yang sama.

### Perbandingan

| Aspek | Job costing | Process costing |
|---|---|---|
| Objek biaya | Tiap pesanan atau proyek | Tiap proses atau departemen per periode |
| Produk | Berbeda-beda | Seragam |
| Dokumen utama | Kartu biaya pesanan (job cost sheet) | Laporan biaya produksi per departemen |
| Biaya per unit | Total biaya pesanan dibagi unit pesanan | Total biaya proses dibagi unit ekuivalen |
| Pertanyaan khas | Pesanan ini untung atau tidak? | Berapa biaya per unit bulan ini, naik atau turun? |
| Beban pencatatan | Tinggi | Lebih ringan |

### Kebanyakan usaha campuran

Dalam kenyataan banyak usaha memakai keduanya. Pabrik lilin bisa melelehkan dan menuang parafin dengan cara yang sama untuk semua produk (proses), lalu memberi warna, wangi, dan kemasan yang berbeda untuk tiap pesanan (job). Gabungan ini disebut **operation costing** atau sistem hibrida. Kita bahas di 3.9.

Cara memilihnya praktis: tanyakan "kalau dua unit keluar dari pabrik hari ini, apakah biayanya cukup mirip?" Kalau ya, process costing sudah cukup. Kalau tidak, dan bedanya bisa mengubah keputusan harga, pakai job costing untuk bagian yang berbeda itu. Jangan membuat sistem yang lebih rumit daripada manfaatnya. Kartu biaya yang tidak pernah diisi lebih buruk daripada rata-rata yang jujur.

## 3.3 Aliran Biaya: dari Gudang sampai Laporan Laba Rugi

Biaya mengalir mengikuti barang. Ada empat "tempat" yang perlu kamu ingat:

1. **Bahan baku** (raw materials): masih di gudang.
2. **Barang dalam proses** (work in process, WIP): sudah dipakai, belum selesai.
3. **Barang jadi** (finished goods): selesai, belum terjual.
4. **HPP**: sudah terjual.

Overhead punya pintu tambahan. Biaya overhead yang terjadi (gas, listrik, penyusutan) ditampung dulu di akun sementara bernama **overhead pabrik**, lalu dibebankan ke WIP dengan tarif tertentu.

```
Bahan baku --> WIP --> Barang jadi --> HPP
Upah langsung --> WIP
Overhead aktual --> akun Overhead Pabrik --(dibebankan)--> WIP
```

### Jurnal dasar

Jurnal berikut memakai satu bulan contoh (ilustrasi terpisah). Bahan baku dipakai Rp 8.000.000, upah langsung Rp 3.000.000, overhead dibebankan Rp 5.200.000, pesanan selesai Rp 14.000.000, dan barang terjual dengan biaya Rp 12.000.000.

```
(1) Bahan dipakai
    Barang dalam proses          8.000.000
        Persediaan bahan baku                 8.000.000

(2) Upah langsung
    Barang dalam proses          3.000.000
        Kas atau utang upah                   3.000.000

(3) Overhead dibebankan
    Barang dalam proses          5.200.000
        Overhead pabrik                       5.200.000

(4) Pesanan selesai
    Persediaan barang jadi      14.000.000
        Barang dalam proses                  14.000.000

(5) Barang terjual
    Harga pokok penjualan       12.000.000
        Persediaan barang jadi               12.000.000
```

Kalau WIP awal nol, saldo WIP akhir bulan adalah 8 + 3 + 5,2 - 14 = Rp 2,2 juta. Itu nilai pekerjaan yang belum selesai, dan muncul sebagai aset di neraca.

Di C01 bab 1, penyusutan alat produksi sengaja dijadikan beban bulan berjalan supaya sederhana. Sekarang kamu bisa melihat perlakuan yang lebih tepat: penyusutan alat produksi masuk ke overhead, lalu lewat WIP menempel ke produk.

### Laporan harga pokok produksi

Jurnal di atas bisa dirangkum menjadi **laporan harga pokok produksi** (cost of goods manufactured). Laporan ini menjawab berapa nilai barang yang selesai dibuat bulan ini, dan ia menjadi jembatan ke laporan laba rugi. Dengan data yang sama, ditambah saldo persediaan (ilustrasi terpisah):

| Pos | Jumlah (Rp) |
|---|---|
| Persediaan bahan baku awal | 4.000.000 |
| Ditambah pembelian | 9.000.000 |
| Dikurangi persediaan bahan baku akhir | (5.000.000) |
| **Bahan baku dipakai** | **8.000.000** |
| Tenaga kerja langsung | 3.000.000 |
| Overhead dibebankan | 5.200.000 |
| **Total biaya produksi bulan ini** | **16.200.000** |
| Ditambah WIP awal | 0 |
| Dikurangi WIP akhir | (2.200.000) |
| **Harga pokok produksi** | **14.000.000** |
| Ditambah barang jadi awal | 3.000.000 |
| Dikurangi barang jadi akhir | (5.000.000) |
| **Harga pokok penjualan** | **12.000.000** |

Tiga angka ini sering tertukar. **Biaya produksi bulan ini** (16,2 juta) adalah semua yang dimasukkan ke proses bulan ini. **Harga pokok produksi** (14 juta) adalah nilai barang yang selesai. **HPP** (12 juta) adalah nilai barang yang terjual. Pabrik bisa sangat sibuk dan mengeluarkan biaya besar, sementara HPP kecil karena barangnya masih menumpuk di gudang. Kalau stok barang jadi naik terus dari bulan ke bulan, tanyakan apakah produksi mengikuti pesanan atau hanya mengikuti kebiasaan.

Laporan ini juga bisa dipakai sebagai alat periksa. Persediaan akhir di laporan harus cocok dengan hitungan fisik. Kalau catatan bilang bahan baku akhir Rp 5.000.000 tetapi timbangan hanya menunjukkan Rp 4.300.000, ada Rp 700.000 yang belum dijelaskan: pemakaian yang tidak dicatat, tumpahan, salah timbang, atau salah harga.

## 3.4 Membebankan Overhead: Tarif yang Ditetapkan di Muka

### Masalah waktu

Bahan dan upah bisa dicatat saat terjadi. Overhead tidak. Tagihan listrik datang bulan depan, penyusutan dihitung di akhir periode, dan biaya perbaikan alat muncul tak menentu. Kalau kamu menunggu semua angka aktual, pesanan yang selesai tanggal 5 baru punya biaya di bulan berikutnya. Padahal harga harus ditawarkan hari ini.

Ada juga masalah musim. Kalau sewa dan penyusutan tetap, bulan sepi membuat biaya per unit melonjak dan bulan ramai membuatnya turun. Harga yang berubah setiap bulan hanya karena pesanan sedikit tidak masuk akal.

Solusinya adalah **tarif overhead ditetapkan di muka** (predetermined overhead rate), dihitung sekali di awal tahun.

```
Tarif overhead = Anggaran overhead setahun / Anggaran jumlah pemicu setahun
Overhead dibebankan = Tarif x Jumlah pemicu yang benar-benar dipakai
```

**Pemicu biaya** (cost driver) adalah ukuran yang dipakai untuk membagikan biaya, misalnya jam kerja langsung, jam mesin, kilogram parafin, atau jumlah batch. Bab 4 membahas cara memilihnya dan apa yang terjadi kalau pilihannya salah. Di bab ini kita pakai satu pemicu saja: **jam kerja langsung**.

### Contoh

Anggaran Pelita Jaya untuk satu tahun (ilustrasi terpisah): overhead Rp 60.000.000 dan jam kerja langsung 3.000 jam.

```
Tarif overhead = Rp 60.000.000 / 3.000 jam = Rp 20.000 per jam kerja langsung
```

Pesanan yang memakai 30 jam kerja langsung menerima overhead 30 x Rp 20.000 = Rp 600.000, tidak peduli listrik bulan itu sudah ditagih atau belum.

Perhatikan bahwa angka tarif ini bergantung pada **dua** tebakan: biayanya dan jam kerjanya. Kalau kamu memperkirakan 3.000 jam padahal pesanan hanya cukup untuk 2.000 jam, tarifmu terlalu rendah dan harga yang kamu tawarkan tidak menutup biaya. Tinjau tarif paling tidak setiap kuartal dan bandingkan dengan kenyataan.

Sebagian perusahaan memakai jam kerja pada **kapasitas praktis** (kapasitas yang realistis bisa dicapai setelah libur, perawatan, dan jeda) sebagai pembagi. Dengan cara itu, biaya kapasitas menganggur tidak diam-diam dibebankan ke pelanggan, melainkan terlihat sebagai biaya yang tidak terserap.

## 3.5 Job Costing: Pesanan Lilin Suvenir

### Ceritanya

Seorang pelanggan memesan 500 lilin suvenir pernikahan dengan warna khusus, wangi melati, dan kemasan bertali. Dina diminta memberi harga hari ini. Pak Hasan, dari pengalaman, bilang "kira-kira lima ribuan saja". Dina ingin tahu apakah angka itu aman.

Dina membuka kartu biaya pesanan dengan nomor J-014.

**Kartu Biaya Pesanan J-014**: 500 lilin suvenir (angka ilustrasi)

| Komponen | Kuantitas | Harga satuan (Rp) | Jumlah (Rp) |
|---|---|---|---|
| Parafin | 40 kg | 22.000 | 880.000 |
| Sumbu | 500 buah | 150 | 75.000 |
| Pewarna khusus | 0,2 kg | 200.000 | 40.000 |
| Pewangi | 1 kg | 150.000 | 150.000 |
| Kemasan bertali | 500 buah | 1.200 | 600.000 |
| **Total bahan langsung** | | | **1.745.000** |
| Tenaga kerja langsung | 30 jam | 18.000 | 540.000 |
| Overhead dibebankan | 30 jam | 20.000 | 600.000 |
| **Total biaya pesanan** | | | **2.885.000** |
| **Biaya per lilin** | 500 lilin | | **5.770** |

Hasilnya jelas: biaya produksinya Rp 5.770 per lilin. Harga Rp 5.000 berarti rugi Rp 770 per lilin, atau Rp 385.000 untuk seluruh pesanan, **sebelum** menghitung ongkos kirim, waktu Dina berkomunikasi dengan pelanggan, dan risiko ada lilin retak.

Mengapa tebakan "lima ribuan" meleset? Karena tebakan itu kemungkinan berasal dari lilin biasa. Di pesanan ini, kemasan saja sudah Rp 1.200 per lilin, dan pekerjaan mengikat tali memakan jam tambahan.

### Membaca kartu biaya

Kartu biaya yang baik bisa dipakai untuk tiga keputusan:

- **Menawarkan harga.** Misalnya Dina menetapkan margin 30% dari harga jual: Rp 5.770 dibagi 0,7 sama dengan sekitar Rp 8.243 per lilin, dibulatkan Rp 8.250. Cara menetapkan harga dibahas lebih lengkap di bab 9, dan keputusan menerima pesanan dengan harga di bawah biaya penuh dibahas di bab 8.
- **Mencari penghematan.** Komponen terbesar adalah parafin dan kemasan. Menawarkan kemasan lebih sederhana kepada pelanggan bisa memangkas biaya tanpa mengurangi kualitas lilinnya.
- **Membandingkan perkiraan dengan kenyataan.** Setelah pesanan selesai, isi kolom aktual. Kalau jam kerja aktual 38 jam, bukan 30, kamu tahu cara membuat penawaran berikutnya harus diubah.

### Perkiraan versus aktual

Misalkan hasil akhir J-014: parafin terpakai 43 kg, jam kerja 36 jam, dan ada 25 lilin retak yang harus dibuat ulang (parafin tambahannya sudah termasuk dalam 43 kg).

| Komponen | Perkiraan (Rp) | Aktual (Rp) | Selisih (Rp) |
|---|---|---|---|
| Bahan | 1.745.000 | 1.811.000 | 66.000 |
| Tenaga kerja | 540.000 | 648.000 | 108.000 |
| Overhead | 600.000 | 720.000 | 120.000 |
| **Total** | **2.885.000** | **3.179.000** | **294.000** |

Selisih 294.000 adalah sekitar 10% dari perkiraan. Memilah selisih menjadi bagian karena harga dan bagian karena pemakaian adalah pekerjaan bab 5. Di sini cukup catat penyebabnya dalam satu kalimat di kartu: "warna melati dituang terlalu panas, 25 retak".

Catatan penting: overhead di kolom aktual tetap memakai tarif Rp 20.000, karena job costing dengan tarif di muka tidak menunggu tagihan listrik. Yang aktual adalah jumlah jamnya.

### Dua pesanan sekaligus

Di bulan yang sama ada pesanan J-015: 200 lilin aroma untuk sebuah kafe. Bahan Rp 960.000, tenaga kerja 14 jam, overhead 14 jam.

```
J-015 = 960.000 + (14 x 18.000) + (14 x 20.000)
      = 960.000 + 252.000 + 280.000
      = Rp 1.492.000, atau Rp 7.460 per lilin
```

J-015 lebih mahal per unit daripada J-014 walaupun lebih kecil. Penyebabnya adalah bahan per lilin yang lebih tinggi dan waktu pemasangan cetakan yang dibagi ke lebih sedikit unit. Pesanan kecil hampir selalu lebih mahal per unit. Aturan "minimal pesanan" muncul dari fakta ini.

### Dari kartu biaya ke penawaran

Kartu biaya perkiraan baru berguna kalau dipakai **sebelum** menjawab pelanggan. Urutan yang bisa dipakai Dina:

1. Tanyakan spesifikasi lengkap: jumlah, ukuran, warna, wangi, kemasan, tanggal kirim, dan apakah perlu contoh.
2. Ambil takaran bahan dari lembar batch produk yang paling mirip. Untuk warna baru, buat contoh kecil dulu dan catat biayanya.
3. Perkirakan jam kerja, termasuk persiapan cetakan, pendinginan yang membutuhkan orang, dan pengemasan.
4. Hitung overhead dengan tarif yang berlaku.
5. Tambahkan cadangan untuk sisa normal, misalnya 5% bahan kalau catatanmu memang menunjukkan angka itu.
6. Tulis masa berlaku penawaran, karena harga bahan bisa berubah. Cek harga terbaru dari supplier sebelum mengirim.
7. Minta uang muka. Uang muka adalah liabilitas sampai barang dikirim, seperti dibahas di C01.

Contoh cadangan sisa (ilustrasi terpisah): kalau bahan J-014 sebesar Rp 1.745.000 diberi cadangan 5%, tambahannya Rp 87.250. Total perkiraan menjadi Rp 2.972.250, atau sekitar Rp 5.945 per lilin. Cadangan yang ditulis terang jauh lebih sehat daripada angka jam yang diam-diam digelembungkan, karena bisa diuji dan dikoreksi.

Penawaran juga perlu menyebut apa yang **tidak** termasuk, misalnya ongkos kirim ke luar kota, perubahan desain setelah contoh disetujui, atau tambahan jumlah mendadak. Itu padanan change request di proyek software.

## 3.6 Job Costing untuk Usaha Jasa: Proyek Software

Job costing bukan hanya untuk barang. Di usaha jasa, "bahan" sering kecil, dan biaya terbesar adalah waktu orang. Tantangannya: waktu itu harus dicatat.

### Menyusun tarif biaya per jam

Studio Kanvas (fiktif) berisi tiga orang. Data satu bulan (ilustrasi terpisah):

| Orang | Gaji per bulan (Rp) | Jam yang bisa ditagihkan per bulan | Biaya per jam (Rp) |
|---|---|---|---|
| Arif (lead) | 12.000.000 | 120 | 100.000 |
| Bela (developer) | 10.000.000 | 120 | 83.333 |
| Citra (desainer) | 8.000.000 | 120 | 66.667 |

Setiap orang punya sekitar 160 jam kerja sebulan. Sisa 40 jam habis untuk rapat internal, belajar, administrasi, dan mencari klien. Karena itu gaji dibagi 120 jam, bukan 160. Kalau kamu membaginya dengan 160, setiap jam terlihat lebih murah 25% dari kenyataan dan seluruh penawaranmu ikut terlalu rendah.

Overhead studio (internet, listrik, sewa tempat kerja, perangkat lunak umum, penyusutan laptop) Rp 9.000.000 per bulan dan total jam yang bisa ditagihkan 360 jam.

```
Tarif overhead = 9.000.000 / 360 = Rp 25.000 per jam yang ditagihkan
```

### Kartu biaya proyek "Aplikasi Kasir"

Harga kontrak yang disepakati Rp 24.000.000.

| Komponen | Jam | Tarif (Rp) | Jumlah (Rp) |
|---|---|---|---|
| Arif | 40 | 100.000 | 4.000.000 |
| Bela | 80 | 83.333 | 6.666.667 |
| Citra | 30 | 66.667 | 2.000.000 |
| Overhead | 150 | 25.000 | 3.750.000 |
| Biaya langsung lain (server, lisensi) | | | 1.200.000 |
| **Total biaya proyek** | | | **17.616.667** |

Margin proyek: Rp 24.000.000 dikurangi Rp 17.616.667 sama dengan Rp 6.383.333, atau sekitar 26,6% dari harga.

### Scope creep

**Scope creep** adalah permintaan yang terus bertambah di luar lingkup yang disepakati tanpa perubahan harga. Misalkan Bela mengerjakan 30 jam tambahan untuk "sedikit revisi" laporan.

```
Tambahan biaya = 30 x (83.333 + 25.000) = Rp 3.250.000
Margin baru = 6.383.333 - 3.250.000 = Rp 3.133.333, atau sekitar 13,1%
```

Tiga puluh jam, kurang dari satu minggu kerja satu orang, menghapus separuh margin. Tanpa catatan jam per proyek, studio tidak akan pernah tahu. Ia hanya akan heran mengapa sibuk terus tetapi saldo rekening tipis.

### Yang harus dicatat

Minimal empat kolom di timesheet: tanggal, proyek, jam, dan jenis pekerjaan (misalnya pengembangan, rapat klien, revisi, perbaikan bug). Isi setiap hari, bukan setiap akhir bulan dari ingatan. Jangan menjadikannya alat memata-matai. Jelaskan ke tim bahwa tujuannya agar penawaran proyek tidak merugikan mereka sendiri.

## 3.7 Overhead Kurang atau Lebih Dibebankan

Tarif di muka hampir tidak pernah pas. Selisih antara overhead yang benar-benar terjadi dan yang dibebankan disebut:

- **Kurang dibebankan** (underapplied): overhead aktual lebih besar daripada yang dibebankan. Produk terlihat terlalu murah.
- **Lebih dibebankan** (overapplied): sebaliknya. Produk terlihat terlalu mahal.

### Contoh

Di satu bulan, overhead aktual Rp 5.600.000 dan jam kerja aktual 260 jam.

```
Overhead dibebankan = 260 x 20.000 = Rp 5.200.000
Kurang dibebankan = 5.600.000 - 5.200.000 = Rp 400.000
```

### Cara menyelesaikannya

**Cara 1, sederhana:** pindahkan seluruh selisih ke HPP. Cocok bila selisihnya kecil atau sebagian besar barang sudah terjual.

```
Harga pokok penjualan        400.000
    Overhead pabrik                      400.000
```

**Cara 2, proporsional:** bagikan ke WIP, barang jadi, dan HPP menurut bagian masing-masing. Dipakai bila selisihnya besar atau banyak barang belum terjual. Misalkan saldo akhir sebelum penyesuaian: WIP Rp 1.000.000, barang jadi Rp 2.000.000, HPP Rp 7.000.000.

| Akun | Saldo (Rp) | Porsi | Bagian selisih (Rp) |
|---|---|---|---|
| WIP | 1.000.000 | 10% | 40.000 |
| Barang jadi | 2.000.000 | 20% | 80.000 |
| HPP | 7.000.000 | 70% | 280.000 |
| **Total** | 10.000.000 | 100% | 400.000 |

### Membaca selisih sebagai sinyal

Selisih bukan sekadar urusan jurnal. Tanyakan dua hal. Pertama, apakah **biayanya** yang meleset (tarif gas naik, ada perbaikan mendadak)? Kedua, apakah **volumenya** yang meleset (jam kerja jauh di bawah anggaran karena pesanan sepi)? Penyebab pertama mengarah ke pengendalian biaya, penyebab kedua ke penjualan atau ke kapasitas yang berlebih. Harga yang naik karena pesanan turun bisa mendorong pesanan turun lagi, jadi jangan bereaksi otomatis.

## 3.8 Process Costing

### Dua departemen di lini lilin polos

Untuk lilin polos, Pelita Jaya membagi alur menjadi dua tahap:

1. **Departemen 1: Pelelehan dan Pencetakan.** Parafin dan sumbu masuk di awal proses. Tenaga kerja dan overhead terpakai sepanjang proses.
2. **Departemen 2: Finishing dan Kemasan.** Lilin dirapikan, lalu dikemas di akhir proses.

Di akhir bulan hampir selalu ada unit yang belum selesai. Membandingkan "1.000 lilin selesai" dengan "1.000 lilin setengah jadi" sebagai hal yang sama jelas keliru. Karena itu dipakai **unit ekuivalen** (equivalent units): jumlah unit setengah jadi yang diubah menjadi setara unit selesai.

```
Unit ekuivalen = Jumlah unit x Persentase penyelesaian
```

1.000 lilin yang 40% selesai dalam hal konversi setara dengan 400 unit ekuivalen konversi. Bahan yang dimasukkan di awal proses sudah 100% lengkap untuk semua unit yang sudah mulai, sehingga bahan dan konversi harus dihitung terpisah.

### Departemen 1, bulan Maret (angka ilustrasi)

Data fisik:

- WIP awal: 400 unit (bahan 100%, konversi 50%), biaya bahan Rp 1.000.000 dan biaya konversi Rp 200.000.
- Mulai diproses bulan ini: 9.600 unit.
- Selesai dan ditransfer ke Departemen 2: 9.000 unit.
- WIP akhir: 1.000 unit (bahan 100%, konversi 40%).
- Biaya yang ditambahkan bulan ini: bahan Rp 25.000.000, konversi Rp 9.670.000.

Periksa dulu unitnya: 400 + 9.600 = 10.000 = 9.000 + 1.000. Cocok. Kalau tidak cocok, berhenti dan cari unit yang hilang (rusak, dibuang, atau salah hitung) sebelum menghitung uang.

### Metode rata-rata tertimbang

Metode **rata-rata tertimbang** (weighted average) menggabungkan biaya WIP awal dengan biaya bulan ini.

Langkah 1, unit ekuivalen:

| Komponen | Selesai ditransfer | WIP akhir (setara) | Total unit ekuivalen |
|---|---|---|---|
| Bahan | 9.000 | 1.000 x 100% = 1.000 | 10.000 |
| Konversi | 9.000 | 1.000 x 40% = 400 | 9.400 |

Langkah 2, biaya per unit ekuivalen:

| Komponen | WIP awal (Rp) | Biaya bulan ini (Rp) | Total (Rp) | Unit ekuivalen | Per unit (Rp) |
|---|---|---|---|---|---|
| Bahan | 1.000.000 | 25.000.000 | 26.000.000 | 10.000 | 2.600 |
| Konversi | 200.000 | 9.670.000 | 9.870.000 | 9.400 | 1.050 |
| **Total** | 1.200.000 | 34.670.000 | 35.870.000 | | **3.650** |

Langkah 3, bagikan biaya:

```
Ditransfer ke Departemen 2 = 9.000 x 3.650            = Rp 32.850.000
WIP akhir: bahan           = 1.000 x 2.600            = Rp  2.600.000
WIP akhir: konversi        =   400 x 1.050            = Rp    420.000
Total WIP akhir                                       = Rp  3.020.000
Jumlah                                                = Rp 35.870.000
```

Jumlah yang dibagikan sama dengan total biaya yang masuk. Pemeriksaan ini wajib dilakukan setiap kali.

### Metode FIFO

Metode **FIFO** (first in, first out) memisahkan pekerjaan yang dilakukan bulan ini dari pekerjaan bulan lalu. Unit WIP awal dianggap diselesaikan lebih dulu.

Unit ekuivalen hanya untuk pekerjaan bulan ini:

| Komponen | Rumus | Unit ekuivalen |
|---|---|---|
| Bahan | 10.000 total dikurangi 400 yang sudah lengkap di awal | 9.600 |
| Konversi | 9.400 total dikurangi 400 x 50% = 200 | 9.200 |

```
Biaya bahan per unit    = 25.000.000 / 9.600 = Rp 2.604 (dibulatkan)
Biaya konversi per unit =  9.670.000 / 9.200 = Rp 1.051 (dibulatkan)
WIP akhir = 1.000 x 2.604,17 + 400 x 1.051,09 = sekitar Rp 3.024.601
Ditransfer = 35.870.000 - 3.024.601 = sekitar Rp 32.845.399
```

Bedanya kecil di sini karena harga bulan ini hampir sama dengan bulan lalu. Kalau harga parafin melonjak, FIFO menampilkan biaya bulan berjalan dengan lebih jelas, sehingga lebih berguna untuk mengawasi proses. Rata-rata tertimbang lebih mudah dan sudah cukup untuk usaha kecil. Pilih satu dan konsisten.

### Departemen 2 dan biaya pindahan

Departemen 2 menerima 9.000 unit dengan biaya pindahan Rp 32.850.000. Biaya dari departemen sebelumnya disebut **biaya pindahan** (transferred-in cost), dan diperlakukan seperti bahan yang masuk di awal proses.

Misalkan Departemen 2 tidak punya WIP awal. Selesai 8.500 unit, sisa 500 unit dalam proses, belum dikemas, dengan konversi 60%. Biaya kemasan Rp 2.550.000 (kemasan masuk di akhir), dan konversi Rp 4.400.000.

| Komponen | Unit ekuivalen | Per unit (Rp) |
|---|---|---|
| Biaya pindahan | 8.500 + 500 = 9.000 | 32.850.000 / 9.000 = 3.650 |
| Kemasan | 8.500 + 0 = 8.500 | 2.550.000 / 8.500 = 300 |
| Konversi | 8.500 + 300 = 8.800 | 4.400.000 / 8.800 = 500 |

```
Barang jadi = 8.500 x (3.650 + 300 + 500) = 8.500 x 4.450 = Rp 37.825.000
WIP akhir   = 500 x 3.650 + 300 x 500     = 1.825.000 + 150.000 = Rp 1.975.000
Jumlah      = Rp 39.800.000
```

Biaya lilin jadi Rp 4.450 per unit. Angka ini masuk ke persediaan barang jadi, lalu menjadi HPP saat terjual.

### Sisa dan unit rusak

Di C01 bab 7 kamu sudah mengenal **sisa normal** (ditanggung unit bagus) dan **kehilangan tidak wajar** (dibebankan sebagai beban). Prinsipnya sama di process costing: unit rusak yang wajar tidak diberi biaya tersendiri, sehingga biaya per unit bagus naik. Unit rusak di luar batas wajar dihitung tersendiri dan dicatat sebagai kerugian. Tetapkan batas wajar dari catatan beberapa bulan, bukan dari kebiasaan yang tidak pernah diukur.

### Membaca laporan biaya produksi per departemen

Laporan process costing bukan hanya untuk mengisi neraca. Bandingkan biaya per unit ekuivalen antar bulan. Contoh (ilustrasi terpisah) untuk Departemen 1:

| Bulan | Bahan per unit (Rp) | Konversi per unit (Rp) | Total (Rp) |
|---|---|---|---|
| Januari | 2.550 | 1.010 | 3.560 |
| Februari | 2.560 | 1.025 | 3.585 |
| Maret | 2.600 | 1.050 | 3.650 |

Angka naik pelan. Pertanyaannya berbeda untuk tiap kolom. Kalau bahan naik, apakah harga parafin naik atau pemakaian per lilin bertambah? Kalau konversi naik, apakah upah dan tagihan naik, atau unit yang diproses turun sehingga biaya tetap dibagi ke lebih sedikit lilin? Laporan ini memberi tahu **di mana** harus melihat. Memisahkan penyebabnya secara rapi adalah pekerjaan bab 5.

Hati-hati dengan persentase penyelesaian. Angka 40% di akhir bulan adalah perkiraan orang. Kalau dinaikkan menjadi 70% tanpa alasan, biaya per unit turun dan laba bulan itu terlihat lebih baik. Tetapkan patokan sederhana, misalnya sudah dituang dianggap 50% konversi, sudah dingin dan dilepas dari cetakan dianggap 80%, lalu pakai patokan yang sama setiap bulan.

## 3.9 Sistem Hibrida

Misalkan Pelita Jaya membuat lilin dasar yang sama untuk lilin polos dan suvenir. Tahap pelelehan dan pencetakan dihitung dengan process costing (biaya per unit dasar, misalnya Rp 3.650). Lalu setiap pesanan suvenir menambahkan bahan khusus dan jam finishing yang dicatat di kartu pesanan.

```
Biaya per unit suvenir = biaya dasar (proses)
                       + pewarna, wangi, kemasan pesanan
                       + jam finishing x (upah + tarif overhead)
```

Untuk 500 lilin suvenir dengan biaya dasar Rp 3.650, tambahan bahan khusus Rp 1.500 per unit, dan 20 jam finishing: biaya per unit = 3.650 + 1.500 + (20 x 38.000 / 500) = 3.650 + 1.500 + 1.520 = Rp 6.670. Perhatikan bahwa 38.000 adalah gabungan upah 18.000 dan overhead 20.000 per jam. Pastikan overhead yang sudah dibebankan di tahap proses tidak dibebankan lagi di tahap pesanan. Jam finishing di sini hanya jam **tambahan** setelah lilin dasar jadi.

## 3.10 Studi Kasus

### Kasus 1: Harga "rata-rata" yang membuat rugi (fiktif, angka ilustrasi)

Lilin Kencana, usaha fiktif, menghitung biaya rata-rata seluruh produksinya Rp 3.750 per lilin. Semua penawaran dibuat dari angka itu ditambah margin 25% atas biaya, yaitu sekitar Rp 4.700. Dalam enam bulan, pesanan suvenir melonjak. Pemiliknya senang, tetapi laba turun.

Setelah mencatat per pesanan, ternyata lilin polos menelan biaya Rp 3.200 dan suvenir Rp 6.200 per unit. Akibatnya lilin polos ditawarkan terlalu mahal (pelanggan grosir pindah), sedangkan suvenir ditawarkan jauh di bawah biaya (pelanggan berdatangan). Usaha itu memenangkan justru pesanan yang merugikannya.

Pertanyaan untuk dipikirkan:

1. Mengapa pesanan yang merugikan bertambah, bukan berkurang?
2. Data apa yang harus dikumpulkan selama dua minggu pertama?
3. Bagaimana menjelaskan kenaikan harga suvenir kepada pelanggan lama?

### Kasus 2: Studio yang sibuk tetapi tipis (fiktif)

Studio Kanvas menyelesaikan delapan proyek dalam satu kuartal. Saldo kas hampir tidak bertambah. Pemiliknya, yang dulu hanya mencatat uang masuk per proyek, mulai meminta timesheet. Hasilnya: dua proyek bernilai terbesar ternyata bermargin terkecil, karena rapat klien dan revisi tidak pernah masuk dalam penawaran.

Perbaikan yang mereka coba: penawaran memuat jumlah putaran revisi, setiap permintaan baru dicatat sebagai change request dengan estimasi jam, dan kartu proyek dibandingkan setiap dua minggu, bukan setelah proyek selesai. Hasilnya tidak instan, tetapi kali ini masalah terlihat selagi masih bisa dikoreksi.

### Kasus 3: Gambaran industri

Kontraktor, percetakan, dan bengkel perawatan pesawat lazimnya memakai pendekatan job costing karena setiap pekerjaan berbeda. Produsen semen atau minuman kemasan lazimnya memakai process costing. Pabrik otomotif sering memakai gabungan: proses perakitan yang seragam, dengan komponen dan opsi yang berbeda per unit. Ini pola umum, bukan klaim tentang perusahaan tertentu.

## 3.11 Menerapkannya di Pabrik Kecil

### Mulai dari dua lembar

Kamu tidak perlu software mahal. Cukup:

1. **Lembar batch** untuk produksi rutin: tanggal, produk, parafin keluar (kg), pewarna dan wangi, jam mulai dan selesai, orang yang mengerjakan, jumlah bagus, jumlah rusak, dan catatan.
2. **Kartu pesanan** untuk pesanan khusus: nomor, pelanggan, spesifikasi, perkiraan bahan dan jam, lalu kolom aktual.

Lembar batch adalah sumber paling berharga. Ia sekaligus mendokumentasikan resep dan proses yang sekarang mungkin hanya ada di kepala ayahmu. Dengan begitu kerja akuntansi biaya juga menjadi kerja suksesi.

### Siapa mengisi apa

| Data | Pengisi | Kapan | Pemeriksa |
|---|---|---|---|
| Bahan keluar gudang | Orang yang mengambil | Saat mengambil | Kamu, mingguan |
| Jam kerja per batch | Pekerja produksi | Saat batch selesai | Pak Hasan atau kepala produksi |
| Jumlah bagus dan rusak | Pekerja finishing | Saat pengemasan | Kamu, mingguan |
| Tagihan overhead | Admin | Saat tagihan datang | Kamu, bulanan |

### Hati-hati dengan reaksi orang

Pekerja bisa merasa dicurigai ketika tiba-tiba diminta menimbang dan mencatat. Jelaskan tujuannya: supaya harga tidak merugikan usaha yang menggaji mereka. Jangan langsung memakai catatan rusak untuk menghukum. Kalau catatan rusak dipakai untuk memarahi, angka rusak akan menghilang dari lembar, bukan dari lantai produksi.

### Berapa rinci?

Gunakan aturan manfaat lebih besar dari biaya. Kalau sumbu hanya Rp 150 per lilin, tidak perlu menimbang tiap sumbu. Parafin, kemasan, dan jam kerja adalah tiga hal yang biasanya paling layak dicatat teliti. Ukur dengan jujur, mulai sederhana, tambahkan rincian kalau sebuah keputusan memang membutuhkannya.

## 3.12 Kesalahan Umum

**1. Memakai satu rata-rata untuk semua produk.** Pesanan khusus tersubsidi oleh produk biasa.

**2. Menghitung bahan saja.** Biaya "Rp 3.000 per lilin" yang hanya berisi parafin dan sumbu melupakan jam kerja dan overhead.

**3. Membagi gaji dengan seluruh jam kerja.** Di usaha jasa, jam yang bisa ditagihkan selalu lebih kecil daripada jam hadir.

**4. Menunggu tagihan aktual untuk menghitung biaya pesanan.** Pakai tarif di muka, lalu koreksi selisihnya.

**5. Tidak pernah memperbarui tarif.** Tarif yang dibuat dua tahun lalu tidak mencerminkan harga gas atau jam kerja sekarang. Cek yang terbaru dari tagihanmu sendiri.

**6. Lupa unit setengah jadi.** Biaya bulan ini terlihat mahal hanya karena banyak unit belum selesai.

**7. Menambahkan persentase penyelesaian yang sama untuk bahan dan konversi.** Bahan yang masuk di awal sudah lengkap.

**8. Memasukkan biaya penjualan ke persediaan.** Ongkos kirim ke pelanggan bukan biaya produksi, tetapi tetap harus dihitung saat menilai untung pesanan.

**9. Tidak mengecek kecocokan unit dan uang.** Unit masuk harus sama dengan unit keluar plus sisa, dan biaya yang dibagikan harus sama dengan biaya yang masuk.

## Rangkuman

- Biaya produk terdiri dari bahan langsung, tenaga kerja langsung, dan overhead. Tenaga kerja dan overhead bersama disebut biaya konversi.
- Job costing mengumpulkan biaya per pesanan, process costing per proses dan periode. Banyak usaha memakai gabungan.
- Biaya mengalir dari bahan baku ke WIP, barang jadi, lalu HPP.
- Overhead dibebankan dengan tarif yang ditetapkan di muka. Selisihnya ditutup ke HPP atau dibagi proporsional, dan dibaca sebagai sinyal.
- Kartu biaya pesanan dipakai untuk menawarkan harga, mencari penghematan, dan membandingkan perkiraan dengan kenyataan.
- Di usaha jasa, jam yang bisa ditagihkan dan timesheet adalah inti biaya.
- Process costing memakai unit ekuivalen. Rata-rata tertimbang menggabungkan biaya lama dan baru, FIFO memisahkannya.
- Sistem yang dipakai sederhana dan jujur lebih baik daripada sistem rumit yang tidak diisi.

## Glosarium

| Istilah | Arti |
|---|---|
| Cost object | Objek yang ingin diketahui biayanya |
| Job costing | Penentuan biaya per pesanan atau proyek |
| Process costing | Penentuan biaya per proses per periode |
| Operation costing | Gabungan job dan process costing |
| Direct materials | Bahan langsung |
| Direct labor | Tenaga kerja langsung |
| Manufacturing overhead | Biaya produksi tidak langsung |
| Prime cost | Bahan langsung ditambah tenaga kerja langsung |
| Conversion cost | Tenaga kerja langsung ditambah overhead |
| Work in process (WIP) | Barang dalam proses |
| Predetermined overhead rate | Tarif overhead yang ditetapkan di muka |
| Cost driver | Pemicu biaya, dasar pembagian biaya |
| Underapplied, overapplied | Overhead kurang atau lebih dibebankan |
| Equivalent units | Unit ekuivalen, unit setengah jadi yang disetarakan |
| Transferred-in cost | Biaya yang dibawa dari departemen sebelumnya |
| Job cost sheet | Kartu biaya pesanan |
| Scope creep | Pertambahan lingkup tanpa penyesuaian harga |

## Soal Latihan

### Bagian A: Konsep

1. Sebutkan dua perbedaan job costing dan process costing, serta satu usaha yang cocok untuk masing-masing.
2. Mengapa overhead tidak dicatat ke produk berdasarkan tagihan aktual saja?
3. Apa beda prime cost dan conversion cost?
4. Sebuah usaha membagi gaji karyawan jasa dengan 160 jam, padahal yang bisa ditagihkan 110 jam. Apa dampaknya pada penawaran harga?
5. Apa arti overhead kurang dibebankan? Sebutkan dua kemungkinan penyebabnya.
6. Mengapa unit ekuivalen bahan dan konversi bisa berbeda untuk WIP yang sama?
7. Apa risiko memakai satu biaya rata-rata untuk pesanan yang sangat berbeda?
8. Kapan sistem hibrida lebih masuk akal daripada job costing murni?

### Bagian B: Hitungan

**B1.** Anggaran overhead setahun Rp 48.000.000 dan anggaran jam mesin 4.000 jam. Hitung tarifnya. Jika satu bulan memakai 320 jam mesin dan overhead aktual Rp 4.100.000, berapa overhead dibebankan, dan kurang atau lebih berapa?

**B2.** Pesanan J-020: 300 lilin. Bahan Rp 1.110.000, tenaga kerja 16 jam x Rp 18.000, overhead 16 jam x Rp 20.000. Hitung total dan biaya per lilin. Berapa harga per lilin agar margin 30% dari harga jual?

**B3.** Proyek software: Arif 20 jam, Bela 50 jam, Citra 25 jam (tarif seperti di 3.6), overhead Rp 25.000 per jam, biaya langsung lain Rp 800.000, harga kontrak Rp 14.000.000. Hitung biaya dan margin. Berapa margin jika ada 20 jam tambahan Bela?

**B4.** Departemen pencetakan: WIP awal 500 unit (bahan 100%, konversi 60%) dengan bahan Rp 1.200.000 dan konversi Rp 320.000. Mulai 7.500 unit, selesai 7.000 unit, WIP akhir 1.000 unit (bahan 100%, konversi 30%). Biaya bulan ini: bahan Rp 18.800.000, konversi Rp 6.980.000. Dengan rata-rata tertimbang, hitung unit ekuivalen, biaya per unit, biaya ditransfer, dan WIP akhir.

**B5.** Memakai data B4, hitung unit ekuivalen dan biaya per unit ekuivalen dengan FIFO.

### Bagian C: Kasus

**C1.** Seorang pelanggan lama meminta 1.000 lilin suvenir dengan harga Rp 5.500 per lilin. Kartu perkiraan menunjukkan biaya penuh Rp 5.770 per lilin, dengan overhead tetap sebagai bagian besar. Informasi apa yang kamu butuhkan sebelum menolak atau menerima? (Keputusan pesanan khusus dibahas lengkap di bab 8. Di sini fokus pada data biayanya.)

**C2.** Catatan menunjukkan overhead kurang dibebankan selama empat bulan berturut-turut, rata-rata Rp 500.000 per bulan. Pak Hasan bilang "anggap saja rugi kecil". Jawab dengan urutan penyelidikan dan tindakan.

## Tugas Lapangan: Kartu Biaya Pertama

Tujuan: menghasilkan satu kartu biaya yang berisi angka nyata, bukan tebakan.

1. Pilih satu pesanan atau batch lilin yang akan diproduksi dalam dua minggu ke depan. Kalau tidak ada, pilih satu batch rutin.
2. Buat lembar batch seperti di 3.11. Minta izin ayahmu, lalu timbang parafin sebelum dan sesudah, catat jam kerja, hitung unit bagus dan rusak.
3. Kumpulkan tagihan overhead tiga bulan terakhir (listrik, gas, sewa, perawatan) dan perkirakan jam kerja produksi per bulan. Hitung satu tarif overhead awal. Beri label "perkiraan".
4. Susun kartu biaya dan hitung biaya per unit bagus.
5. Bandingkan dengan harga jual sekarang. Tulis setengah halaman: apa temuanmu, apa yang belum yakin, dan data apa yang akan dikumpulkan bulan depan.

Untuk software company: minta timesheet dua minggu untuk satu proyek berjalan, hitung tarif biaya per jam tiap orang, lalu bandingkan margin perkiraan dengan harga kontrak. Kirim hasilnya (angka boleh disamarkan) kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Ray H. Garrison, Eric W. Noreen, dan Peter C. Brewer, *Managerial Accounting*. Bab tentang job-order costing dan process costing mudah diikuti.
- Charles T. Horngren dkk., *Cost Accounting: A Managerial Emphasis*. Lebih dalam, termasuk variasi process costing.
- Ikatan Akuntan Indonesia, standar tentang persediaan dalam SAK. Untuk ketentuan pelaporan dan pajak, cek aturan terbaru.

Di bab 4 kamu akan menguji pemicu jam kerja yang dipakai di sini: apakah adil untuk semua produk, atau diam-diam membuat satu produk mensubsidi produk lain.
