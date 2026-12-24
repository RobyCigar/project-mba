# Bab 3. Dasar Persediaan

> OPS3 Supply Chain, Persediaan, dan Perencanaan. Bab ini memperdalam dasar yang sudah kamu kenal di C07 Operations Management bab 6. Siapkan spreadsheet, catatan pembelian beberapa bulan terakhir kalau ada, dan satu sore untuk berjalan di gudang. Angka contoh adalah angka ilustrasi terpisah, kecuali yang disebut berasal dari data baku Januari 2027 Pelita Jaya.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan jenis persediaan menurut tahap, fungsi, dan kepemilikan, serta menjelaskan untuk apa masing-masing ada.
2. Menentukan di titik mana sebuah usaha menyimpan stok, dan apa akibatnya bagi lead time ke pelanggan.
3. Menghitung biaya simpan dari komponennya, hanya dengan biaya yang benar-benar berubah.
4. Menghitung biaya pesan dan biaya setup dari kegiatan nyata.
5. Memperkirakan biaya kehabisan, termasuk bagian yang sulit dilihat.
6. Membandingkan beberapa kebiasaan beli memakai total biaya, lalu melihat pengaruhnya pada kas.
7. Mengumpulkan data biaya dari orang yang menjalankan pabrik tanpa membuatnya merasa diaudit.

Kalau di akhir bab kamu bisa menjawab "berapa sebenarnya biaya menyimpan, memesan, dan kehabisan di usaha kami, dan dari mana angkanya", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Alokasikan satu sampai dua minggu. Baca 3.1 sampai 3.3 lalu jalan ke gudang dan lihat barang apa yang kamu temui. Setelah itu baca 3.4 sampai 3.8 sambil mengisi spreadsheet dengan angka usahamu, walaupun masih perkiraan.

C07 bab 6 sudah memperkenalkan tiga kelompok biaya dan rumus dasarnya. Di sini fokusnya berbeda: dari mana angka biaya itu datang, mana yang boleh dipakai untuk mengambil keputusan, dan kapan angka itu menyesatkan. Rumus kapan dan berapa memesan diperdalam di bab 4. Pengelompokan ABC, pencatatan stok, dan hitung siklus ada di bab 5, sehingga di bab ini cukup diasumsikan kamu sudah tahu kira-kira berapa stokmu.

## 3.1 Persediaan adalah Uang yang Berbentuk Barang

Buka neraca Pelita Jaya pada 1 Januari 2027 (angka ilustrasi). Total aset Rp 148.000.000. Di dalamnya ada persediaan bahan baku Rp 25.000.000 dan barang jadi Rp 20.000.000, total Rp 45.000.000. Kira-kira 30% dari seluruh aset berbentuk barang di rak, lebih besar daripada kas Rp 40.000.000.

Di akhir Januari, bahan baku menjadi Rp 23.000.000 (25 + 30 pembelian - 32 dipakai) dan barang jadi Rp 18.000.000 (20 + 41 diproduksi - 43 terjual). Totalnya Rp 41.000.000.

Angka ini memberi dua pesan. Pertama, persediaan adalah salah satu pos terbesar yang bisa dipengaruhi keputusan sehari-hari. Membeli peralatan terjadi sesekali, tetapi membeli bahan terjadi berkali-kali, sering tanpa dipikirkan panjang. Kedua, persediaan tidak muncul sebagai beban saat dibeli. Seperti yang kamu pelajari di C01, bahan yang masih di rak adalah aset. Akibatnya, keputusan beli yang boros tidak langsung terlihat di laba rugi. Ia terlihat di kas.

Itu sebabnya pemilik bisa berkata "bulan ini untung, tetapi uang tidak ada". Sebagian uangnya sedang duduk di gudang sebagai parafin, kardus, dan lilin yang belum laku.

### Tiga pertanyaan untuk setiap barang di rak

Sebelum masuk ke jenis dan biaya, biasakan tiga pertanyaan ini.

1. Mengapa barang ini ada di sini, bukan di rak pemasok?
2. Kapan barang ini akan keluar?
3. Apa yang terjadi kalau barang ini tidak ada besok pagi?

Kalau jawaban pertama "karena sudah biasa begitu", jawaban kedua "tidak tahu", dan jawaban ketiga "tidak apa-apa", kamu menemukan kandidat uang yang bisa dibebaskan. Kalau jawaban ketiga "produksi berhenti", kamu menemukan barang yang perlu dijaga.

## 3.2 Jenis Persediaan

Satu barang bisa dilihat dari tiga sudut: tahapnya, fungsinya, dan siapa pemiliknya. Tiga sudut ini dipakai untuk pertanyaan yang berbeda.

### Menurut tahap

| Tahap | Contoh di pabrik lilin | Masalah yang khas |
|---|---|---|
| Bahan baku | Parafin, stearin, sumbu, pewarna, pewangi | Pasokan tidak pasti, mutu berbeda antar kiriman |
| Bahan kemas | Kardus, plastik, label | Sering dianggap sepele, habis saat mau kirim |
| Barang dalam proses (WIP) | Lilin di cetakan, lilin menunggu dirapikan | Menumpuk di depan langkah yang lambat |
| Barang jadi | Lilin terkemas siap kirim | Salah warna atau ukuran, permintaan bergeser |
| MRO | Sarung tangan, lakban, suku cadang panci, tabung gas | Tidak dicatat, baru dicari saat rusak |
| Sisa dan produk gagal | Potongan, lilin retak untuk dilelehkan ulang | Dianggap bukan persediaan, padahal bernilai |

Baris terakhir patut diperhatikan. Lilin retak yang ditumpuk di pojok masih berisi parafin yang sudah kamu bayar. Kalau tidak dicatat, pemakaian bahan menurut resep tidak akan cocok dengan kartu stok. Kalau dibiarkan bercampur warna, nilainya turun karena hanya bisa dipakai untuk warna gelap. Catat beratnya, pisahkan menurut warna, dan tetapkan kapan dilelehkan lagi.

### Menurut fungsi

Fungsi menjelaskan mengapa stok itu dibutuhkan. Lima yang paling umum:

- **Cycle stock**: stok yang muncul karena kamu membeli atau membuat sekali banyak. Kalau membeli 600 kg parafin sekaligus, rata-rata kamu menyimpan sekitar 300 kg hanya karena cara membelimu.
- **Safety stock**: cadangan terhadap kejutan, misalnya kiriman telat atau pesanan mendadak.
- **Anticipation stock**: dibuat atau dibeli sebelum lonjakan yang sudah diperkirakan, misalnya menjelang hari raya.
- **Pipeline stock**: barang yang sedang dalam perjalanan atau menunggu pemasok menyiapkan.
- **Decoupling stock**: penyangga di antara dua langkah supaya yang satu tidak menunggu yang lain.

Memisahkan fungsi penting karena tiap fungsi dikecilkan dengan cara yang berbeda. Cycle stock turun kalau kamu memesan lebih sering atau membuat batch lebih kecil. Safety stock turun kalau pemasok lebih tepat waktu dan peramalan lebih baik (lihat bab 2). Anticipation stock turun kalau permintaan bisa diratakan, misalnya dengan menerima pesanan musiman lebih awal. Kalau kamu hanya berkata "stok terlalu banyak", kamu tidak tahu tuas mana yang harus ditarik.

Untuk pipeline stock ada hitungan yang berguna:

```
Pipeline stock rata-rata = pemakaian per hari x lead time (hari)
```

Contoh ilustrasi terpisah: pemakaian parafin 20 kg per hari dan lead time 6 hari, sehingga rata-rata ada 120 kg "di jalan". Apakah itu uangmu? Tergantung syarat beli. Kalau kamu membayar saat memesan, ya. Kalau membayar saat barang diterima atau tempo, belum.

### Menurut kepemilikan

Barang di gudangmu belum tentu milikmu, dan barang milikmu belum tentu ada di gudang.

| Situasi | Ada di gudang? | Milik usaha? |
|---|---|---|
| Sudah dibayar, masih di ekspedisi | Tidak | Biasanya ya, tergantung kesepakatan |
| Titipan pelanggan, misalnya cetakan khusus atau kemasan bermerek miliknya | Ya | Tidak |
| Lilin yang dititipkan di toko (konsinyasi) | Tidak | Ya, sampai terjual |
| Stok pemasok yang disimpan di tempatmu dan dibayar saat dipakai | Ya | Belum |
| Lilin sudah dibayar pelanggan tetapi belum diambil | Ya | Perlu dicek kesepakatannya |

Tandai barang yang bukan milikmu dengan label jelas. Saat menghitung stok, keluarkan dari nilai persediaan dan jangan sampai terpakai. Lilin konsinyasi justru harus dimasukkan, meskipun tidak terlihat. Aspek hukum dan pajak konsinyasi bisa berbeda menurut perjanjian, jadi cek aturan terbaru dan tuliskan kesepakatannya.

## 3.3 Di Mana Stok Disimpan: Titik Pemisah

Setiap usaha harus memilih sampai langkah mana ia bekerja berdasarkan perkiraan, dan dari langkah mana ia menunggu pesanan. Titik itu disebut **decoupling point** (titik pemisah). Di depan titik itu kamu bekerja untuk stok, di belakangnya kamu bekerja untuk pesanan yang sudah ada.

| Strategi | Stok disimpan sebagai | Lead time ke pelanggan | Risiko utama |
|---|---|---|---|
| Make to stock (buat untuk stok) | Barang jadi terkemas | Paling pendek | Salah ramal, stok tidak laku |
| Finish to order (selesaikan saat dipesan) | Lilin jadi tanpa kemasan atau label | Sedang | Kapasitas kemas menumpuk di hari ramai |
| Make to order (buat saat dipesan) | Bahan baku | Paling panjang | Pelanggan tidak mau menunggu |

Untuk lilin, warna dan pewangi masuk saat bahan cair, sehingga keduanya tidak bisa ditunda sampai pesanan datang kecuali lilinnya dibuat ulang. Yang bisa ditunda adalah kemasan dan label. Ini memberi pilihan yang menarik.

Contoh ilustrasi terpisah. Ada satu jenis lilin putih polos yang dijual ke tiga pelanggan dengan label berbeda. Kalau kamu menyimpan stok terkemas per pelanggan, setiap label perlu cadangannya sendiri, dan cadangan pelanggan A tidak bisa dipakai untuk pelanggan B tanpa membongkar kemasan. Kalau kamu menyimpan lilin polos tanpa label, satu cadangan bisa melayani ketiganya. Lonjakan pelanggan A sering diimbangi pelanggan B yang sedang sepi, sehingga total cadangan yang dibutuhkan lebih kecil. Gagasan menggabungkan ketidakpastian ini disebut **risk pooling**, dan hitungannya ada di bab 4.

Pertanyaan yang perlu dijawab untuk tiap kelompok produk:

1. Berapa lama pelanggan mau menunggu?
2. Berapa lama kita butuh dari bahan sampai barang siap?
3. Seberapa bisa permintaan produk ini diramalkan?
4. Kalau tidak laku, apa bisa diolah lagi?

Kalau pelanggan mau menunggu lebih lama daripada waktu produksimu, kamu bisa make to order. Kalau tidak, kamu harus menyimpan sesuatu. Produk standar yang laku rutin cocok make to stock. Lilin warna khusus untuk satu acara cocok make to order dengan uang muka, seperti transaksi T6 Pelita Jaya yang menerima uang muka Rp 5.000.000 untuk pesanan Februari.

### Berapa bulan stok barang jadimu

Ukuran cepat untuk barang jadi adalah **months of cover** (berapa bulan penjualan yang tertutup stok sekarang):

```
Months of cover = stok sekarang / penjualan rata-rata per bulan
```

Contoh ilustrasi terpisah:

| Produk | Stok (batang) | Jual rata-rata per bulan | Months of cover |
|---|---|---|---|
| Putih 50 gram | 3.000 | 4.000 | 0,75 |
| Merah 50 gram | 2.400 | 1.200 | 2,0 |
| Hias aroma | 900 | 150 | 6,0 |
| Warna khusus sisa acara | 400 | 0 | tak terhingga |

Total stoknya 6.700 batang dan penjualan 5.350 per bulan, jadi rata-rata sekitar 1,25 bulan. Angka rata-rata itu terlihat wajar, padahal produk terlaris justru tipis dan produk lambat menumpuk. Selalu lihat per produk. Baris terakhir adalah **dead stock** (stok mati), yang perlu keputusan: dilelehkan, dijual dengan potongan, atau disimpan dengan alasan yang jelas dan tanggal tinjau.

## 3.4 Biaya Simpan

**Biaya simpan** (holding cost atau carrying cost) adalah semua biaya yang membesar karena barang disimpan lebih banyak atau lebih lama. Biasanya dinyatakan sebagai persen dari nilai barang per tahun.

```
Biaya simpan per tahun = nilai persediaan rata-rata x tingkat biaya simpan
H (per satuan per tahun) = harga beli per satuan x tingkat biaya simpan
```

Kalau parafin Rp 25.000 per kg dan tingkat biaya simpan 20%, maka H = Rp 5.000 per kg per tahun.

### Komponen 1: biaya modal

Uang yang dipakai membeli stok tidak bisa dipakai untuk hal lain. Kalau uang itu berasal dari pinjaman, biayanya terlihat sebagai bunga. Kalau dari kantong sendiri, biayanya adalah hasil yang kamu korbankan. Cara menilai biaya modal dibahas lebih dalam di C03 Corporate Finance.

Data baku Januari 2027 memberi satu petunjuk: bunga bank Rp 300.000 atas saldo utang awal Rp 30.000.000, yaitu 1% sebulan atau sekitar 12% setahun (angka ilustrasi). Kalau pilihanmu yang nyata adalah melunasi pinjaman atau menambah stok, 12% adalah titik awal yang masuk akal. Kalau usaha sedang punya peluang lain yang hasilnya lebih tinggi, misalnya membeli cetakan yang menghapus bottleneck, biaya modalnya sebenarnya lebih tinggi.

### Komponen 2: ruang dan penanganan

Di sini banyak orang keliru. Pelita Jaya membayar sewa Rp 1.000.000 per bulan, atau Rp 12.000.000 per tahun. Misalkan 15% lantai dipakai menyimpan. Bagian sewa untuk gudang adalah Rp 1.800.000 per tahun. Apakah itu biaya simpan?

Jawabannya tergantung keputusan yang kamu ambil. Kalau stok dikurangi 20% dan sewa tetap sama persis, kamu tidak menghemat satu rupiah pun. Sewa itu **biaya tetap** untuk keputusan tersebut. Ia menjadi biaya yang berubah kalau:

- ruang yang bebas bisa dipakai menambah produksi atau disewakan;
- stok yang lebih besar memaksa kamu menyewa tempat tambahan;
- stok yang menumpuk membuat orang butuh waktu lebih lama mencari dan memindahkan.

Prinsipnya disebut **biaya relevan** (relevant cost): untuk mengambil keputusan, hitung hanya biaya yang berbeda antara satu pilihan dan pilihan lain. Gagasan ini dibahas di C02 Managerial Accounting.

### Komponen 3: kerusakan, susut, dan usang

Parafin bisa kotor, sumbu lembap, pewarna menggumpal, pewangi menguap, kardus digigit tikus, lilin jadi melengkung kalau kepanasan. Ukur dari catatan: nilai barang yang dibuang atau diturunkan mutunya dalam setahun, dibagi nilai stok rata-rata. Kalau belum ada catatan, mulai sekarang dan sementara pakai perkiraan bersama orang gudang.

Tingkat kerusakan berbeda antar bahan. Parafin yang tertutup rapat tahan lama, sedangkan pewangi dan lilin hias lebih rentan. Cek lembar data dan anjuran penyimpanan dari pemasok.

### Komponen 4: asuransi, keamanan, dan risiko kebakaran

Kalau ada asuransi yang preminya mengikuti nilai stok, masukkan. Alat pemadam dan pengamanan tambahan yang dibutuhkan karena stok besar juga dihitung. Parafin mudah terbakar, sehingga stok besar membawa risiko yang tidak bisa diringkas menjadi persen. Perlakukan itu sebagai batas: ada jumlah maksimum yang boleh disimpan di tempatmu, apa pun hasil hitungan biaya. Tanyakan pihak berwenang dan cek aturan terbaru tentang penyimpanan bahan mudah terbakar.

### Menjumlahkannya

Contoh ilustrasi terpisah untuk Pelita Jaya dengan stok rata-rata Rp 43.000.000 (nilai rata-rata Januari):

| Komponen | Cara menghitung | Rp per tahun | Persen dari stok |
|---|---|---|---|
| Modal | 12% x 43.000.000 | 5.160.000 | 12,0% |
| Ruang yang benar-benar bisa dibebaskan | Sewa bagian gudang 1.800.000 | 1.800.000 | 4,2% |
| Kerusakan dan susut | Dari catatan buang | 600.000 | 1,4% |
| Asuransi dan pengamanan | Perkiraan | 430.000 | 1,0% |
| Total | | 7.990.000 | 18,6% |

Untuk keperluan keputusan, 18,6% boleh dibulatkan menjadi 20%. Jangan menghabiskan waktu seminggu untuk membedakan 18% dan 20%. Yang penting kamu tahu komponen terbesarnya, dan di contoh ini adalah modal. Kalau ruang gudang ternyata tidak bisa dipakai untuk apa pun, angka relevannya turun menjadi sekitar 14,4%.

Ada satu pemeriksaan sederhana. Kalau tingkat biaya simpan 20%, menyimpan stok senilai Rp 10.000.000 selama setahun menelan sekitar Rp 2.000.000, atau Rp 167.000 per bulan. Apakah itu terasa masuk akal bagi usahamu? Kalau terasa terlalu kecil, mungkin ada risiko yang belum kamu hitung, misalnya usang.

## 3.5 Biaya Pesan dan Biaya Setup

**Biaya pesan** (ordering cost) timbul setiap kali memesan, berapa pun jumlahnya. **Biaya setup** adalah padanannya untuk produksi sendiri: biaya yang timbul setiap kali memulai satu batch, berapa pun ukuran batchnya.

### Hitung dari kegiatan

Cara paling jujur adalah menulis kegiatan yang terjadi untuk satu pesanan, lalu memberi nilai pada masing-masing. Contoh ilustrasi terpisah untuk satu pembelian parafin:

| Kegiatan | Waktu | Biaya tambahan (Rp) |
|---|---|---|
| Cek stok dan menelepon pemasok | 20 menit | |
| Menyiapkan pembayaran | 10 menit | |
| Menjemput atau menunggu kiriman | 60 menit | |
| Menerima, menimbang, memeriksa, menyusun | 30 menit | |
| Total waktu 2 jam x Rp 25.000 | | 50.000 |
| Kendaraan atau ongkos kirim per perjalanan | | 100.000 |
| Total biaya per pesanan (S) | | 150.000 |

Perhatikan tiga hal. Pertama, ongkos kirim yang dihitung per kg bukan biaya pesan, karena ia membesar mengikuti jumlah. Masukkan ke harga per kg. Kedua, waktu orang hanya relevan kalau waktu itu punya kegunaan lain. Kalau Dina yang mengurus pembelian dan waktunya seharusnya dipakai mencari pelanggan, nilainya nyata. Ketiga, jangan membagi seluruh gaji bagian administrasi dengan jumlah pesanan. Itu biaya rata-rata, bukan biaya tambahan. Kalau jumlah pesanan naik dari 10 menjadi 12 setahun, gaji tidak berubah.

### Biaya setup: ganti warna

Untuk produksi lilin, setup yang paling kentara adalah ganti warna. Contoh ilustrasi terpisah, ganti dari merah ke putih:

| Unsur | Rp |
|---|---|
| Waktu membersihkan panci dan cetakan, 45 menit untuk dua orang | 37.500 |
| Lilin terbuang untuk membilas, 0,6 kg x Rp 25.000 | 15.000 |
| Lap dan bahan pembersih | 7.500 |
| Total biaya setup | 60.000 |

Kalau bottleneck pabrik adalah panci atau cetakan, ada biaya lain yang lebih besar: lilin yang tidak bisa dibuat selama 45 menit itu (lihat C07 tentang bottleneck). Di musim ramai, biaya setup sebenarnya bisa jauh di atas Rp 60.000. Di musim sepi, saat mesin banyak menganggur, biayanya mendekati nilai bahan terbuang saja.

Setup bisa diperkecil, misalnya dengan mengurutkan produksi dari warna muda ke warna tua sehingga bilasan lebih sedikit. Setiap penurunan biaya setup membuat batch kecil menjadi lebih masuk akal.

## 3.6 Biaya Kehabisan

**Biaya kehabisan** (stockout cost) adalah kerugian karena barang tidak ada saat dibutuhkan. Ini biaya yang paling sulit diukur dan paling sering dianggap nol karena tidak muncul di nota mana pun.

### Dua jenis kehabisan

- **Kehabisan bahan**: produksi terhenti atau berubah urutan.
- **Kehabisan barang jadi**: pelanggan tidak terlayani.

Untuk barang jadi, akibatnya bergantung pada reaksi pelanggan. Kalau ia mau menunggu, itu **backorder**: penjualan tertunda, ada biaya kirim susulan dan rasa kecewa. Kalau ia pergi membeli di tempat lain, itu **lost sale**: penjualan hilang, dan kadang pelanggannya ikut hilang.

### Menyusun perkiraan

Tulis urutan kejadian yang nyata kalau parafin habis dua hari. Contoh ilustrasi terpisah:

| Akibat | Perhitungan | Rp |
|---|---|---|
| Upah tiga orang menunggu | 3 orang x 2 hari x 100.000 | 600.000 |
| Penjualan hilang | 400 batang x margin 2.500 | 1.000.000 |
| Selisih harga beli darurat | 100 kg x 3.000 | 300.000 |
| Perjalanan darurat | Sekali | 150.000 |
| Total satu kejadian | | 2.050.000 |

Beberapa catatan penting tentang hitungan ini.

Yang hilang dari penjualan adalah **margin**, bukan harga jual. Kalau lilin dijual Rp 6.000 dengan biaya variabel Rp 3.500, yang hilang Rp 2.500, karena biaya bahan tidak jadi keluar.

Upah menunggu hanya boleh dihitung kalau upah itu terbuang. Kalau karyawan dibayar harian dan mengerjakan hal berguna selama menunggu, angkanya turun. Sebaliknya, kalau harus lembur untuk mengejar, tambahkan upah lembur. Jangan menghitung upah menunggu dan upah lembur dan penjualan hilang sekaligus kalau lemburnya berhasil menyelamatkan penjualan itu. Itu menghitung dua kali.

Ada akibat yang tidak masuk tabel: pelanggan yang kecewa dua kali bisa pindah pemasok, karyawan bekerja terburu-buru dan cacat naik, dan kamu kehilangan posisi tawar saat membeli darurat. Tulis sebagai catatan di samping angka, jangan dipaksakan menjadi rupiah yang pura-pura presisi.

### Biaya kehabisan yang diharapkan

Satu kejadian Rp 2.050.000 belum berarti apa-apa tanpa frekuensi.

```
Biaya kehabisan per tahun = jumlah kejadian per tahun x biaya per kejadian
```

Kalau terjadi 4 kali setahun, nilainya Rp 8.200.000. Kalau 0,5 kali (sekali dalam dua tahun), nilainya Rp 1.025.000. Frekuensi ini lebih penting daripada ketelitian biaya per kejadian. Mulai catat setiap kejadian kehabisan atau hampir kehabisan: tanggal, bahan, lamanya, sebab, dan apa yang dilakukan.

### Biaya kehabisan berbeda antar bahan

Kehabisan label masih bisa diakali, misalnya dengan stempel sementara kalau pelanggan setuju. Kehabisan sumbu ukuran khusus yang hanya ada di satu pemasok bisa menghentikan satu lini selama seminggu. Karena itu, biaya kehabisan menjadi alasan utama memberi cadangan berbeda pada tiap bahan, yang dihitung di bab 4.

## 3.7 Harga Beli dan Biaya Sampai di Gudang

Harga di daftar pemasok jarang sama dengan biaya sebenarnya. **Landed cost** adalah biaya per satuan barang yang benar-benar bisa dipakai, sampai di gudangmu.

```
Landed cost per satuan = (harga + ongkos kirim + biaya terima per satuan) / (1 - porsi tidak terpakai)
```

Contoh ilustrasi terpisah, dua pemasok parafin untuk 1.000 kg:

| Unsur | Pemasok A | Pemasok B |
|---|---|---|
| Harga per kg | 25.000 | 23.800 |
| Ongkos kirim per 1.000 kg | sudah termasuk | 1.200.000 |
| Ongkos kirim per kg | 0 | 1.200 |
| Porsi tidak terpakai | 0% | 2% |
| Landed cost per kg | 25.000 | 25.510 |

Pemasok B terlihat lebih murah Rp 1.200 per kg, tetapi sesudah ongkos dan bagian yang terbuang, ia lebih mahal sekitar Rp 510. Selain harga, bandingkan lead time, keandalan, syarat bayar, dan jumlah minimum (MOQ, minimum order quantity). Pemilihan pemasok secara utuh ada di bab 7, dan negosiasi termin serta MOQ di bab 8.

## 3.8 Total Biaya: Membandingkan Kebiasaan Beli

Sekarang semua biaya bisa disatukan.

```
Total biaya persediaan per tahun =
    biaya pesan  (D / Q x S)
  + biaya simpan ((Q / 2 + safety stock) x H)
  + biaya kehabisan yang diharapkan
```

D adalah pemakaian setahun dan Q jumlah sekali pesan. Kalau harga berbeda antar pilihan, tambahkan juga D x harga.

Contoh ilustrasi terpisah: D = 6.000 kg, S = Rp 150.000, tingkat biaya simpan 20%, biaya per kejadian kehabisan Rp 2.050.000. Tiga kebiasaan:

- **Eceran**: beli 200 kg tanpa cadangan. Perkiraan kehabisan 4 kali setahun. Harga Rp 25.000.
- **Terencana**: beli 600 kg dengan cadangan 100 kg. Kehabisan 0,5 kali setahun. Harga Rp 25.000.
- **Borongan**: beli 2.000 kg dengan cadangan 100 kg. Kehabisan 0,15 kali setahun. Harga Rp 23.750.

| Biaya per tahun (Rp) | Eceran | Terencana | Borongan |
|---|---|---|---|
| Pesan | 4.500.000 | 1.500.000 | 450.000 |
| Simpan | 500.000 | 2.000.000 | 5.225.000 |
| Kehabisan | 8.200.000 | 1.025.000 | 307.500 |
| Subtotal | 13.200.000 | 4.525.000 | 5.982.500 |
| Harga beli | 150.000.000 | 150.000.000 | 142.500.000 |
| Total | 163.200.000 | 154.525.000 | 148.482.500 |

Di atas kertas, borongan menang karena potongan harga. Eceran paling mahal, terutama karena sering kehabisan. Namun sebelum memutuskan borongan, lihat yang tidak ada di tabel: sekali beli membutuhkan 2.000 x 23.750 = Rp 47.500.000, lebih besar daripada kas Pelita Jaya di awal Januari (Rp 40.000.000). Ruang dan risiko api juga naik. Harga bisa turun sesudah kamu membeli, atau mutu kiriman besar ternyata buruk.

Jadi total biaya menjawab "mana yang lebih murah", sedangkan kas, ruang, dan keamanan menjawab "mana yang bisa dijalankan". Keduanya harus lolos. Mungkin jawaban terbaik adalah menegosiasikan harga borongan dengan pengiriman bertahap: kontrak 2.000 kg, dikirim dan dibayar per 500 kg. Apakah pemasok bersedia, hanya bisa diketahui dengan bertanya.

Lihat juga bahwa angka kehabisan 4, 0,5, dan 0,15 kali adalah dugaan. Uji kepekaannya: kalau eceran ternyata hanya kehabisan sekali setahun, total biaya non-harganya menjadi Rp 7.050.000, masih lebih mahal daripada terencana. Keputusan untuk meninggalkan eceran tidak bergantung pada ketelitian dugaan itu.

## 3.9 Persediaan dan Siklus Kas

Persediaan adalah satu bagian dari perjalanan uang: keluar ke pemasok, menjadi barang, menjadi penjualan, lalu kembali sebagai kas. Lamanya perjalanan itu disebut **cash conversion cycle** (siklus konversi kas).

```
Hari persediaan (DIO) = persediaan rata-rata / HPP x jumlah hari
Hari piutang (DSO)    = piutang rata-rata / penjualan x jumlah hari
Hari utang (DPO)      = utang usaha rata-rata / pembelian x jumlah hari
Siklus kas            = DIO + DSO - DPO
```

Pakai data baku Januari 2027 (angka ilustrasi). Persediaan awal 45 juta dan akhir 41 juta, HPP 43 juta. Piutang awal 15 juta, akhir 20 juta (15 + 30 - 25), penjualan 75 juta. Utang usaha awal 18 juta, akhir 26 juta (18 + 30 - 22), pembelian bahan tempo 30 juta.

```
DIO        = 43,0 / 43 x 31 = 31,0 hari
DSO        = 17,5 / 75 x 31 =  7,2 hari
DPO        = 22,0 / 30 x 31 = 22,7 hari
Siklus kas = 31,0 + 7,2 - 22,7 = 15,5 hari
```

Artinya, secara rata-rata uang usaha tertahan sekitar dua minggu dari saat membayar pemasok sampai menerima uang pelanggan. Ini gambaran kasar dari satu bulan data, dan uang muka pelanggan belum diperhitungkan. Tiga tuas untuk memperpendeknya: kurangi hari persediaan, tagih lebih cepat, atau minta tempo lebih panjang dari pemasok. Tuas pertama ada sepenuhnya di tanganmu. Dua lainnya menyangkut hubungan dengan orang lain.

Hati-hati dengan DPO. Menunda bayar di luar kesepakatan memang memperpanjang angka ini, tetapi merusak kepercayaan pemasok, yang di usaha keluarga sering dibangun bertahun-tahun.

## 3.10 Persediaan di Usaha Software dan Media

Studio Kanvas (fiktif) tidak menyimpan parafin, tetapi punya hal yang berperilaku seperti persediaan:

- **Pekerjaan setengah jadi**: fitur yang dikerjakan separuh, video yang sudah direkam tetapi belum diedit. Sudah menyerap biaya, belum menghasilkan, dan bisa basi.
- **Stok konten**: artikel atau video yang disiapkan sebelum jadwal tayang. Ini anticipation stock. Berguna saat tim sakit, tetapi konten tentang topik yang cepat berubah cepat usang.
- **Lisensi dan kredit layanan**: langganan yang tidak dipakai atau kredit yang hangus. Harga dan syarat layanan berubah cepat, jadi cek yang terbaru sebelum membeli paket besar.

Cara berpikirnya sama. Biaya simpan berupa modal dan keusangan, biaya pesan berupa setup, misalnya waktu menyiapkan studio untuk satu sesi rekaman, dan biaya kehabisan berupa jadwal tayang yang bolong. Merekam empat video dalam satu sesi mengurangi setup, tetapi menambah stok konten yang bisa basi. Itu tarik-menarik yang sama dengan membeli parafin banyak.

Yang tidak bisa disimpan adalah waktu tim. Jam kosong hari ini hilang. Usaha jasa karena itu lebih mengandalkan pengaturan kapasitas daripada stok.

## 3.11 Contoh Perusahaan

### Dell dan perakitan sesuai pesanan

Dell dikenal pada 1990-an karena menjual komputer langsung ke pelanggan dan merakitnya setelah pesanan masuk. Stoknya berupa komponen, bukan komputer jadi. Ini contoh titik pemisah yang digeser ke belakang. Komponen elektronik cepat turun harga dan usang, sehingga menyimpan sedikit memberi keuntungan besar. Pelajarannya untuk usaha kecil: makin cepat barang kehilangan nilai, makin mahal biaya simpannya. Kemudian Dell juga menjual lewat toko, yang menunjukkan bahwa strategi titik pemisah mengikuti cara pelanggan ingin membeli.

### Zara dan batch kecil

Zara, merek milik Inditex, dikenal memproduksi mode dalam jumlah relatif kecil dengan pengisian yang sering, dan sebagian produksinya ditempatkan dekat pasar utamanya. Biaya produksi per potong bisa lebih tinggi, tetapi risiko menumpuk model yang tidak laku lebih rendah. Pelajarannya: membandingkan hanya harga per unit bisa menyesatkan kalau sisa yang tidak laku tidak ikut dihitung.

### Toko hias Cahaya (fiktif)

Toko Cahaya (fiktif) menjual lilin dekoratif. Pemiliknya bangga stok selalu lengkap dengan 40 variasi. Setelah menghitung months of cover per produk, ternyata 8 variasi menyumbang sebagian besar penjualan, sedangkan 20 variasi punya cakupan lebih dari enam bulan. Ia menghentikan pembuatan variasi lambat kecuali ada pesanan dengan uang muka, dan menambah cadangan produk laris. Nilai stok turun dan keluhan "barang kosong" berkurang.

## 3.12 Mengumpulkan Data Biaya di Usaha Keluarga

Semua hitungan bergantung pada angka yang sebagian besar ada di kepala orang. Di Pelita Jaya, orang itu Pak Hasan. Cara bertanya menentukan kualitas jawaban.

Pertanyaan yang cenderung membuat orang bertahan: "Kenapa beli sebanyak itu? Itu kan buang-buang uang." Pertanyaan yang lebih membantu:

- "Terakhir kali parafin habis, apa yang terjadi?"
- "Kalau pesan hari Senin, biasanya barang datang hari apa? Pernah paling lama berapa?"
- "Waktu harganya ditawari murah, apa yang membuat Bapak memutuskan ambil?"
- "Bahan apa yang paling bikin Bapak khawatir kalau tinggal sedikit?"
- "Pernah ada bahan yang terpaksa dibuang? Karena apa?"

Jawaban cerita seperti ini berisi data lead time, frekuensi kehabisan, biaya kehabisan, dan kerusakan. Catat, beri label "perkiraan", lalu cocokkan dengan nota dan kartu stok. Kalau nota dan ingatan berbeda, tanyakan dengan nada ingin tahu. Sering ada alasan yang tidak tertulis, misalnya pembayaran sebagian dengan barang atau kiriman yang digabung dengan tetangga.

Buat satu halaman "lembar biaya persediaan" dengan empat bagian: tingkat biaya simpan beserta komponennya, biaya per pesanan untuk tiap pemasok utama, biaya setup ganti warna, dan biaya per kejadian kehabisan untuk bahan kritis. Cantumkan sumber dan tingkat keyakinan tiap angka serta tanggal tinjau berikutnya.

## 3.13 Contoh Terpandu: Lembar Biaya untuk Pewarna Merah

Supaya semua bagian bab ini tersambung, ikuti satu bahan dari awal sampai menjadi keputusan. Semua angka ilustrasi terpisah.

### Langkah 1: kenali barangnya

Pewarna merah adalah bahan baku. Fungsinya sebagian besar cycle stock, karena dibeli sekali banyak, ditambah sedikit cadangan yang selama ini tidak pernah ditetapkan. Pemakaian 96 kg setahun, harga Rp 150.000 per kg, sehingga belanja setahun Rp 14.400.000. Nilainya kecil dibanding parafin, tetapi tanpanya lilin merah tidak bisa dibuat.

### Langkah 2: susun biaya simpan

Tingkat biaya simpan usaha 20%, sehingga H = Rp 30.000 per kg per tahun. Lalu periksa apakah pewarna punya risiko khusus. Misalkan botol yang sering dibuka cenderung menggumpal dan pemasok menyarankan masa pakai tertentu setelah dibuka. Risiko itu tidak seragam dengan parafin. Ada dua cara menanganinya: naikkan tingkat biaya simpan khusus pewarna, atau tetapkan batas atas lama simpan. Cara kedua lebih mudah dijelaskan, misalnya "tidak membeli lebih dari kebutuhan dua bulan".

### Langkah 3: hitung biaya pesan

Pewarna diambil sendiri dari toko bahan: perjalanan dan waktu Rp 80.000, ditambah pencatatan dan pemeriksaan Rp 20.000. S = Rp 100.000. Kalau pengambilan bisa dititipkan pada perjalanan lain, biaya tambahannya jauh lebih kecil. Catat kondisi itu di lembar biaya.

### Langkah 4: perkirakan biaya kehabisan

Kalau merah habis, produksi masih bisa pindah ke putih. Jadi kerugiannya bukan seluruh upah, melainkan ganti warna tambahan (Rp 60.000, dua kali karena bolak-balik), perjalanan darurat Rp 80.000, dan sebagian pesanan merah yang tertunda, misalnya margin hilang Rp 500.000. Total sekitar Rp 700.000 per kejadian. Pada musim ramai, ketika sebagian besar pesanan berwarna merah, angka ini bisa beberapa kali lipat. Karena itu tulis dua angka, satu untuk musim biasa dan satu untuk musim ramai.

### Langkah 5: ubah angka menjadi keputusan

| Pertanyaan | Jawaban dari lembar |
|---|---|
| Apakah membeli setahun sekali masuk akal? | Tidak. Stok rata-rata 48 kg bernilai Rp 7.200.000, biaya simpan Rp 1.440.000, dan melampaui batas dua bulan |
| Apakah membeli tiap minggu masuk akal? | Tidak juga. Sekitar 50 perjalanan x Rp 100.000 = Rp 5.000.000 |
| Kisaran yang wajar | Pesan tiap satu sampai tiga bulan, dengan cadangan yang ditetapkan |
| Yang perlu dicari tahu | Masa simpan dari pemasok dan lead time terlama |

Jumlah persisnya dan titik pesan dihitung di bab 4. Yang sudah kamu peroleh di sini adalah batas masuk akal dan daftar data yang masih kurang. Itu sudah jauh lebih baik daripada "beli kalau kelihatan habis".

## Pertanyaan yang Sering Muncul

**Data saya hanya ingatan ayah. Apakah hitungannya masih berguna?** Berguna, asal diberi label perkiraan dan diuji. Hitung dengan angka rendah dan angka tinggi. Kalau keputusan yang sama muncul dari keduanya, kamu tidak perlu menunggu data sempurna.

**Apakah biaya simpan 20% berlaku untuk semua bahan?** Sebagai titik awal ya. Bedakan untuk bahan yang cepat rusak, cepat usang, atau butuh tempat khusus.

**Apakah waktu saya sendiri perlu dihitung sebagai biaya pesan?** Kalau waktu itu bisa dipakai untuk hal yang bernilai, ya. Untuk penerus yang sedang belajar, sebagian waktu belanja juga merupakan investasi belajar tentang pemasok. Sebut itu secara terpisah supaya tidak tercampur.

**Kalau pemasok memberi tempo bayar, apakah biaya modal menjadi nol?** Selama stok habis sebelum jatuh tempo, uangmu sendiri hampir tidak tertahan. Sisa stok yang masih ada sesudah jatuh tempo tetap menahan modal. Risiko rusak dan ruang tidak hilang karena tempo. Periksa juga apakah harga tempo lebih mahal daripada harga tunai, karena selisih itu adalah biaya pendanaan.

**Haruskah stok ditekan serendah mungkin?** Tidak. Tujuannya barang tersedia dengan uang tertahan yang wajar. Stok yang terlalu tipis hanya memindahkan biaya dari gudang ke produksi yang berhenti.

## Studi Kasus: Tawaran Akhir Tahun

> Kasus fiktif, angka ilustrasi terpisah.

Pemasok langganan Pak Hasan menawarkan stearin Rp 28.000 per kg untuk pembelian minimal 800 kg. Harga biasa Rp 30.000. Pemakaian stearin 1.200 kg setahun, biasanya dibeli 100 kg per pesanan. Biaya per pesanan Rp 150.000. Tingkat biaya simpan 20%. Gudang bisa menampung tambahan paling banyak 600 kg dengan aman. Kas tersedia yang tidak dipakai untuk upah dan utang sekitar Rp 12.000.000.

Pak Hasan ingin mengambil tawaran karena "hemat dua ribu per kilo itu lumayan". Dina diminta memberi pendapat.

Dina menghitung. Membeli 100 kg: 12 pesanan, biaya pesan Rp 1.800.000, stok rata-rata 50 kg x Rp 6.000 = Rp 300.000, harga beli Rp 36.000.000, total Rp 38.100.000. Membeli 800 kg: 1,5 pesanan, biaya pesan Rp 225.000, stok rata-rata 400 kg x Rp 5.600 = Rp 2.240.000, harga beli Rp 33.600.000, total Rp 36.065.000. Selisihnya sekitar Rp 2.035.000 setahun.

Namun 800 kg melebihi kapasitas aman 600 kg dan memerlukan Rp 22.400.000 sekali bayar, hampir dua kali kas yang tersedia.

Pertanyaan diskusi:

1. Biaya apa yang belum masuk hitungan Dina?
2. Bentuk kesepakatan apa yang bisa diusulkan kepada pemasok agar harga potongan tetap didapat tanpa melanggar batas ruang dan kas?
3. Perhatikan bahwa 100 kg per pesanan mungkin juga bukan jumlah yang baik. Hitung total biaya untuk 300 kg dengan harga biasa. Apa kesimpulanmu?
4. Bagaimana Dina menyampaikan pendapat tanpa membuat ayahnya merasa pengalamannya diabaikan?

### Cara membaca kasus ini

Ada tiga lapis jawaban yang sebaiknya kamu pisahkan. Lapis pertama adalah hitungan biaya: mana yang termurah. Lapis kedua adalah kelayakan: apakah kas, ruang, dan keamanan mengizinkan. Lapis ketiga adalah hubungan: siapa yang harus setuju dan apa yang dipertaruhkan olehnya. Banyak usulan yang benar di lapis pertama gagal karena lapis ketiga tidak dipikirkan. Perhatikan juga bahwa Dina tidak perlu memilih antara "ikut ayah" dan "ikut hitungan". Hitungan yang baik justru membuka pilihan ketiga yang belum terpikir oleh keduanya.

## Kesalahan Umum

- Menyamakan biaya simpan dengan sewa gudang saja dan lupa biaya modal.
- Memasukkan seluruh biaya tetap ke H atau S, padahal biaya itu tidak berubah oleh keputusan.
- Menganggap biaya kehabisan nol karena tidak ada notanya.
- Menghitung penjualan hilang sebesar harga jual, bukan margin.
- Membandingkan pemasok hanya dari harga daftar.
- Melihat nilai stok total tanpa memeriksa per produk.
- Menghitung barang titipan orang lain sebagai stok sendiri, atau melupakan barang konsinyasi di toko.
- Memilih pilihan termurah di hitungan tanpa memeriksa kas, ruang, dan risiko api.
- Menghabiskan banyak waktu mempertajam angka yang tidak mengubah keputusan.

## Rangkuman

- Persediaan adalah uang berbentuk barang. Pembelian berlebih terlihat di kas sebelum terlihat di laba.
- Jenis persediaan dilihat dari tahap, fungsi, dan kepemilikan. Fungsi menentukan cara menurunkannya.
- Titik pemisah menentukan stok disimpan sebagai apa dan berapa lama pelanggan menunggu.
- Biaya simpan mencakup modal, ruang, kerusakan, serta asuransi. Pakai biaya yang benar-benar berubah.
- Biaya pesan dan setup dihitung dari kegiatan nyata per kejadian.
- Biaya kehabisan diperkirakan dari akibat nyata dikali frekuensi.
- Total biaya membandingkan kebiasaan beli, sementara kas, ruang, dan keamanan menjadi batas.
- Siklus kas menghubungkan persediaan dengan piutang dan utang usaha.

## Glosarium

| Istilah | Arti |
|---|---|
| Anticipation stock | Stok yang disiapkan untuk lonjakan yang diperkirakan |
| Backorder | Pesanan yang ditunda karena barang kosong dan pelanggan mau menunggu |
| Biaya relevan | Biaya yang berbeda antar pilihan keputusan |
| Cash conversion cycle | Lama uang tertahan dari bayar pemasok sampai terima dari pelanggan |
| Cycle stock | Stok akibat membeli atau membuat sekali banyak |
| Dead stock | Barang yang tidak bergerak dalam waktu lama |
| Decoupling point | Titik tempat stok memisahkan kerja berdasarkan ramalan dari kerja berdasarkan pesanan |
| Holding cost | Biaya menyimpan persediaan |
| Landed cost | Biaya per satuan yang bisa dipakai, sampai di gudang |
| Lost sale | Penjualan hilang karena pelanggan pergi |
| Months of cover | Jumlah bulan penjualan yang tertutup stok sekarang |
| MRO | Barang pendukung operasi dan perawatan |
| Ordering cost | Biaya per pemesanan |
| Pipeline stock | Stok yang sedang dalam perjalanan |
| Risk pooling | Menggabungkan ketidakpastian supaya cadangan total lebih kecil |
| Setup cost | Biaya memulai satu batch produksi |

## Soal Latihan

### A. Konsep

1. Mengapa sewa gudang belum tentu biaya simpan yang relevan? Beri satu keadaan saat ia relevan.
2. Apa beda cycle stock dan safety stock, dan bagaimana cara menurunkan masing-masing?
3. Mengapa menyimpan lilin polos tanpa label bisa mengurangi total cadangan?
4. Mengapa penjualan yang hilang dinilai dari margin?
5. Sebutkan satu keadaan ketika barang di gudangmu bukan milikmu, dan satu ketika barang milikmu tidak ada di gudang.

### B. Hitungan dan Penerapan

**B1.** Persediaan rata-rata sebuah usaha Rp 60.000.000. Biaya modal 12% setahun. Bagian sewa gudang yang bisa dibebaskan Rp 3.000.000 setahun, barang rusak Rp 900.000 setahun, asuransi Rp 300.000 setahun. Hitung tingkat biaya simpan dan biaya simpan setahun.

**B2.** Pemasok A menawarkan Rp 40.000 per kg sudah diantar, dengan bagian tidak terpakai 1%. Pemasok B menawarkan Rp 38.000 per kg, ongkos kirim Rp 600.000 per 500 kg, bagian tidak terpakai 4%. Hitung landed cost keduanya.

**B3.** Kehabisan sumbu menghentikan produksi 2 hari. Tiga karyawan berupah Rp 90.000 per hari menganggur, 300 batang penjualan hilang dengan margin Rp 2.000, pembelian darurat 80 kg lebih mahal Rp 4.000 per kg, dan perjalanan darurat Rp 120.000. Hitung biaya satu kejadian dan biaya setahun kalau terjadi 3 kali.

**B4.** Selama 360 hari: HPP Rp 360.000.000, persediaan rata-rata Rp 90.000.000, penjualan Rp 720.000.000, piutang rata-rata Rp 40.000.000, pembelian Rp 360.000.000, utang usaha rata-rata Rp 30.000.000. Hitung DIO, DSO, DPO, dan siklus kas. Kalau DIO turun menjadi 60 hari, berapa kas yang terbebas?

**B5.** D = 2.400 unit setahun, S = Rp 100.000, H = Rp 6.000. Bandingkan biaya pesan ditambah biaya simpan untuk Q = 200 dan Q = 600, tanpa safety stock.

### C. Kasus

**C1.** Jawab empat pertanyaan studi kasus tawaran stearin.

**C2.** Sebuah usaha lilin menyimpan 6 bulan stok lilin hias, sementara lilin putih polos sering kosong. Susun rencana 30 hari: data apa yang dikumpulkan, keputusan apa yang diambil lebih dulu, dan siapa yang perlu diajak bicara.

## Tugas Lapangan: Lembar Biaya Persediaan

1. Pilih tiga bahan terpenting dan dua produk jadi. Tulis fungsi stok masing-masing.
2. Hitung months of cover untuk dua produk jadi.
3. Susun komponen biaya simpan usahamu. Beri tanda komponen mana yang benar-benar berubah kalau stok turun.
4. Amati satu kali pemesanan dan satu kali ganti warna, catat waktunya, lalu hitung S dan biaya setup.
5. Wawancarai ayahmu tentang satu kejadian kehabisan, lalu hitung biayanya.
6. Rangkum dalam satu halaman, lengkap dengan sumber dan tingkat keyakinan tiap angka.

Kirim hasilnya kepada Claude sebagai dosen. Samarkan harga dan nama pemasok kalau perlu.

## Bacaan Lanjutan

- Sunil Chopra dan Peter Meindl, *Supply Chain Management: Strategy, Planning, and Operation*. Bab tentang persediaan dan biaya.
- Edward A. Silver, David F. Pyke, dan Douglas J. Thomas, *Inventory and Production Management in Supply Chains*. Rujukan teknis yang mendalam.
- Eliyahu M. Goldratt, *The Goal*. Cerita tentang persediaan, arus, dan bottleneck.

Di bab 4 kamu akan memakai biaya-biaya ini untuk menentukan kapan memesan, berapa banyak, dan seberapa tebal cadangannya.
