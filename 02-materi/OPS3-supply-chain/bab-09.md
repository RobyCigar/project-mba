# Bab 9. Distribusi dan Layanan Pelanggan

> OPS3 Supply Chain, Persediaan, dan Perencanaan. Bab ini melanjutkan bab 8 (hubungan dengan supplier) dari sisi sebaliknya: sekarang kamu yang menjadi pemasok, dan pelangganmu yang menunggu. Siapkan catatan pesanan beberapa bulan terakhir, daftar pelanggan, dan kalkulator. Semua angka contoh di bab ini adalah angka ilustrasi terpisah, kecuali disebut berasal dari C01 bab 1.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan unsur layanan pelanggan dalam distribusi dan menerjemahkannya menjadi ukuran yang bisa dihitung.
2. Membandingkan saluran distribusi berdasarkan margin, volume, risiko, dan beban kerja.
3. Menilai dan mengelola distributor atau grosir dengan kesepakatan yang jelas.
4. Menghitung lead time janji dari data dan memakai available-to-promise (ATP) sebelum menyanggupi pesanan.
5. Memilih cara pengiriman dengan perhitungan biaya dan titik impas.
6. Mengukur kinerja layanan dengan OTIF, fill rate, dan perfect order rate.
7. Menghitung cost to serve, sehingga tahu pelanggan mana yang sebenarnya menguntungkan.
8. Merancang alur retur yang adil bagi pelanggan dan berguna sebagai sumber belajar.

## Cara Belajar Bab Ini

Alokasikan satu sampai dua minggu. Baca bagian 9.1 sampai 9.4 sambil mencatat: siapa saja pelangganmu, lewat jalur apa mereka menerima barang, dan apa yang kamu janjikan kepada mereka. Bagian 9.6 sampai 9.10 penuh hitungan; kerjakan contohnya sendiri di spreadsheet sebelum melihat hasilnya. Kalau kamu belum punya data pesanan, tidak masalah. Tugas lapangan di akhir bab mengajarkan cara mulai mencatatnya.

## 9.1 Barang Selesai Belum Berarti Pekerjaan Selesai

Di bab-bab sebelumnya kamu meramal permintaan, menentukan persediaan, menyusun rencana produksi, dan memilih pemasok. Semua itu baru menghasilkan uang ketika barang sampai di tangan pelanggan dalam keadaan baik, pada waktu yang dijanjikan, dan pelanggan mau memesan lagi. **Distribusi** (distribution) adalah seluruh kegiatan memindahkan barang jadi dari tempat produksi ke pembeli: menyimpan, mengambil, mengemas, mengirim, menagih, dan menangani masalah sesudahnya.

Coba bayangkan tiga kejadian di Pelita Jaya (fiktif):

- Lilin sudah jadi, tetapi menunggu dua hari di rak karena tidak ada yang sempat mengantar.
- Lilin dikirim tepat waktu, tetapi 30 batang patah karena disusun tanpa sekat.
- Toko memesan lilin merah, yang sampai lilin putih, dan baru ketahuan setelah dibuka pembeli akhir.

Dari sisi produksi, ketiganya "sudah selesai". Dari sisi pelanggan, ketiganya gagal. Pelanggan tidak membeli proses produksimu. Mereka membeli barang yang ada ketika dibutuhkan.

Ada satu istilah yang sering dipakai untuk tahap terakhir ini, yaitu **last mile**: perjalanan dari gudang atau titik antar terakhir ke tangan pembeli. Tahap ini biasanya paling mahal per unit dan paling sulit dikendalikan, karena jumlahnya kecil, tujuannya banyak, dan penerima belum tentu ada di tempat.

Bagi usaha kecil, distribusi punya satu ciri khas: sering kali tidak ada yang secara resmi memegangnya. Ayah mengantar kalau sempat, karyawan produksi mengemas di sela-sela mencetak, pesanan dicatat di chat. Selama pesanan sedikit, cara ini jalan. Ketika pesanan naik, yang pertama rusak bukan produksi, melainkan janji.

## 9.2 Unsur Layanan Pelanggan

**Layanan pelanggan** (customer service) dalam supply chain bukan sekadar ramah di telepon. Ia adalah serangkaian hal yang bisa dijanjikan dan diukur.

| Unsur | Pertanyaan pelanggan | Ukuran yang bisa dipakai |
| --- | --- | --- |
| Ketersediaan | Barang yang saya mau ada atau tidak? | Persentase pesanan yang bisa dipenuhi dari stok |
| Waktu tunggu | Berapa lama sampai? | Order cycle time, dari pesan sampai terima |
| Ketepatan waktu | Datang sesuai janji? | Persentase tepat janji |
| Kelengkapan | Jumlah dan jenisnya pas? | Fill rate |
| Kondisi | Utuh dan bermutu? | Persentase rusak saat diterima |
| Dokumen dan tagihan | Nota benar? | Persentase nota tanpa koreksi |
| Komunikasi | Kalau ada masalah, saya diberi tahu? | Waktu respons, pemberitahuan proaktif |
| Penyelesaian masalah | Kalau salah, bagaimana diperbaiki? | Waktu penyelesaian keluhan |

Perhatikan bahwa ketepatan waktu dan waktu tunggu adalah dua hal berbeda. Pemasok yang menjanjikan 10 hari dan selalu menepati 10 hari sering lebih disukai daripada pemasok yang menjanjikan 3 hari tetapi kadang 3 dan kadang 12. Toko bisa mengatur stok menurut janji yang stabil. Mereka tidak bisa mengatur menurut janji yang berubah-ubah. Ini hal yang sama dengan yang kamu pelajari di bab 4: variasi lead time memaksa orang menambah safety stock. Kalau janjimu tidak stabil, pelangganmu harus menimbun, atau mereka pindah.

### Layanan bukan "semakin tinggi semakin baik"

Janji kirim hari itu juga untuk semua pesanan terdengar hebat, tetapi butuh stok besar, kendaraan siaga, dan orang yang menganggur menunggu. Biaya layanan naik tidak sebanding saat mendekati 100%. Untuk naik dari 90% ke 95% tepat janji, kamu mungkin cukup memperbaiki pencatatan. Untuk naik dari 98% ke 99,9%, kamu mungkin perlu stok dan kendaraan cadangan yang hampir selalu diam.

Pertanyaan yang tepat bukan "bagaimana layanan terbaik?" melainkan "layanan seperti apa yang pelanggan kita hargai dan mau bayar, dengan biaya yang masih sehat?"

### Order winner dan order qualifier

Terry Hill, penulis manajemen operasi, memberi dua istilah yang berguna. **Order qualifier** adalah syarat minimum supaya kamu dipertimbangkan sama sekali. **Order winner** adalah hal yang membuat pelanggan memilihmu dibanding yang lain. Bagi toko grosir, lilin yang tidak patah mungkin qualifier: kalau sering patah, kamu dicoret, tetapi tidak patah saja tidak membuatmu dipilih. Winner bisa berupa harga, warna yang konsisten, atau bisa kirim menjelang hari besar ketika pemasok lain kehabisan. Kamu hanya tahu dengan bertanya, dan jawabannya bisa berbeda antar pelanggan.

## 9.3 Tidak Semua Pelanggan Butuh Janji yang Sama

Perlakukan pelanggan dalam kelompok, bukan satu per satu atau semuanya sama. Ini disebut **segmentasi layanan**. Contoh ilustrasi terpisah untuk Pelita Jaya:

| Segmen | Ciri | Yang dipentingkan | Janji layanan yang masuk akal |
| --- | --- | --- | --- |
| Toko grosir rutin | Pesan tiap minggu, jumlah besar, warna standar | Selalu tersedia, harga, tempo | Stok produk standar, kirim maksimal 2 hari, tempo 14 hari |
| Distributor | Volume besar, jarang, butuh margin | Ketersediaan menjelang musim | Pesan 3 minggu sebelumnya, harga khusus, jadwal kirim tetap |
| Pesanan acara (custom) | Warna atau kemasan khusus, sekali-sekali | Tanggal acara tidak boleh lewat | Lead time 10 hari, uang muka 50%, tanggal dikonfirmasi tertulis |
| Pembeli eceran atau online | Jumlah kecil | Kemasan aman, informasi resi | Kirim 2 hari kerja, ongkir dibayar pembeli |

Lihat baris pesanan acara. Lead time panjang bukan kekurangan selama dinyatakan di depan dan selalu ditepati. Uang muka bukan hanya soal kas; ia juga menyaring pesanan yang belum serius.

Kamu juga bisa memakai analisis ABC dari bab 5 untuk pelanggan. Urutkan pelanggan berdasarkan margin (bukan sekadar omzet), lalu beri perhatian lebih pada kelompok A. Hati-hati dengan satu hal: pelanggan C yang sedang tumbuh bisa menjadi A tahun depan, jadi tinjau pengelompokan secara berkala.

## 9.4 Saluran Distribusi

**Saluran distribusi** (distribution channel) adalah jalur yang dilalui barang dari produsen ke pemakai akhir. Semakin banyak perantara, semakin jauh kamu dari pembeli akhir, tetapi semakin sedikit pekerjaan yang kamu tanggung sendiri.

```
Langsung:       Pelita Jaya --> pembeli
Satu perantara: Pelita Jaya --> toko --> pembeli
Dua perantara:  Pelita Jaya --> distributor --> toko --> pembeli
```

| Saluran | Kelebihan | Kekurangan | Yang perlu diawasi |
| --- | --- | --- | --- |
| Jual langsung (bengkel, online) | Margin penuh, tahu pelanggan | Banyak pesanan kecil, repot dikemas dan dikirim | Biaya layanan per pesanan |
| Toko grosir | Volume stabil, hubungan dekat | Minta tempo, harga ditekan | Piutang dan ketergantungan |
| Distributor | Jangkauan luas, volume besar | Margin lebih tipis, jauh dari pasar | Stok di distributor, eksklusivitas |
| Reseller atau agen | Perluasan tanpa gaji tetap | Kontrol harga dan mutu pelayanan sulit | Konflik harga antar reseller |
| Marketplace | Akses pembeli baru | Potongan platform, bersaing harga, aturan platform bisa berubah (cek yang terbaru) | Biaya total per transaksi |
| Maklon (produksi merek lain) | Volume pasti, tidak perlu pemasaran | Ketergantungan, margin ditentukan pembeli | Porsi omzet dari satu klien |

Maklon dibahas lebih dalam di OPS4 bab 7. Di sini cukup diingat bahwa maklon juga sebuah saluran.

### Menghitung margin sepanjang saluran

Perantara hidup dari selisih harga beli dan jual. Untuk memahami berapa yang tersisa bagi kamu, hitung mundur dari harga eceran. Contoh angka ilustrasi terpisah, satuan per lusin lilin:

- Harga eceran yang diterima pasar: Rp 72.000.
- Toko butuh margin 20% dari harga jualnya.
- Distributor butuh margin 10% dari harga jualnya.
- Biaya produksi Pelita Jaya: Rp 42.000 per lusin.

```
Harga beli toko         = 72.000 x (1 - 0,20) = 57.600
Harga beli distributor  = 57.600 x (1 - 0,10) = 51.840
```

| Jalur | Harga yang diterima Pelita | Biaya produksi | Margin per lusin | Margin terhadap harga jual |
| --- | --- | --- | --- | --- |
| Langsung ke toko | 57.600 | 42.000 | 15.600 | 27,1% |
| Lewat distributor | 51.840 | 42.000 | 9.840 | 19,0% |

Lewat distributor, margin per lusin turun 36,9%. Supaya total margin sama, volume lewat distributor harus 15.600 / 9.840 = 1,59 kali volume jual langsung ke toko.

Tetapi hitungan itu belum adil. Menjual langsung ke toko berarti kamu yang mengantar, menagih, dan melayani. Kalau biaya melayani toko langsung Rp 3.000 per lusin (ongkos antar, waktu, risiko piutang), margin bersihnya Rp 12.600, dan volume distributor cukup 12.600 / 9.840 = 1,28 kali. Keputusan yang tadinya tampak jelas jadi lebih seimbang. Pelajarannya: bandingkan margin **setelah biaya melayani**, bukan margin kotor.

Perhatikan juga perbedaan antara margin dan markup, yang sudah kamu temui di PRE1. "Margin 20% dari harga jual" berarti harga beli = harga jual x 80%. Kalau distributor menyebut "saya minta 20%", pastikan 20% dari angka yang mana, karena hasilnya berbeda.

### Konflik antar saluran

Kalau kamu menjual lewat toko sekaligus menjual online lebih murah daripada toko, toko akan merasa disaingi oleh pemasoknya sendiri. Ini disebut **channel conflict**. Cara meredakannya antara lain: varian berbeda untuk saluran berbeda, harga eceran minimum yang disepakati (cek aturan terbaru tentang persaingan usaha sebelum menetapkan kewajiban harga), atau wilayah yang dibagi. Yang terpenting, jangan membiarkan pelanggan lama mengetahui harga onlinemu dari orang lain.

## 9.5 Memilih dan Mengelola Distributor

Distributor bukan hanya pembeli besar. Ia bagian dari rantaimu yang berdiri di antara kamu dan pasar. Di bab 7 kamu menilai pemasok dengan scorecard. Cara yang sama bisa dipakai untuk distributor, dengan kriteria berbeda.

| Kriteria | Bobot | Pertanyaan |
| --- | --- | --- |
| Jangkauan | 25% | Toko mana saja yang benar-benar mereka layani? |
| Kemampuan bayar | 25% | Apakah membayar sesuai tempo? Ada referensi? |
| Kapasitas simpan dan penanganan | 15% | Lilin disimpan jauh dari panas dan tidak ditumpuk berlebihan? |
| Komitmen volume | 15% | Ada perkiraan pesanan, bukan hanya harapan? |
| Kesediaan berbagi data | 20% | Mau memberi data penjualan dan stok? |

Bobot di tabel itu ilustrasi terpisah. Tentukan bobot sebelum menilai calon, supaya kamu tidak mengubah bobot demi calon yang sudah kamu sukai.

### Sell-in dan sell-out

**Sell-in** adalah penjualanmu ke distributor. **Sell-out** adalah penjualan distributor ke toko, atau toko ke pembeli akhir. Keduanya bisa sangat berbeda. Kalau sell-in 1.000 lusin tetapi sell-out hanya 600 lusin, 400 lusin sedang menumpuk di gudang distributor. Bulan depan pesanan distributor akan anjlok, dan kamu mungkin mengira pasarnya melemah. Inilah salah satu bahan bakar bullwhip effect yang akan kamu bedah di bab 10. Karena itu, mintalah data sell-out atau minimal stok distributor, meskipun kasar.

### Isi kesepakatan distributor

Kesepakatan tidak harus kontrak tebal, tetapi harus tertulis. Minimal berisi:

1. Harga, masa berlaku harga, dan cara pemberitahuan perubahan.
2. Jumlah pesanan minimum dan jadwal pesan.
3. Lead time yang kamu janjikan dan konsekuensi kalau meleset.
4. Termin pembayaran dan batas kredit (credit limit).
5. Wilayah dan apakah eksklusif. Hati-hati memberi eksklusivitas tanpa komitmen volume.
6. Aturan retur: apa yang boleh, batas waktu, siapa menanggung ongkos.
7. Pembagian data: penjualan dan stok yang dilaporkan.
8. Cara mengakhiri kerja sama.

Untuk hal yang menyangkut hukum perjanjian, mintalah bantuan orang yang paham dan cek aturan terbaru. C11 membahas dasar hukum kontrak.

### Konsinyasi

Dalam **konsinyasi** (consignment), barang dititipkan di toko atau distributor, tetapi tetap milikmu sampai terjual. Pembeli mudah diyakinkan karena tidak perlu modal. Bagimu, risikonya besar: uangmu tertahan di rak orang lain, barang bisa rusak, dan kamu harus menghitungnya secara berkala. Secara akuntansi, barang konsinyasi masih persediaanmu, bukan penjualan. Jangan mencatatnya sebagai penjualan hanya karena sudah keluar dari gudang.

### Piutang adalah bagian dari distribusi

Di C01 bab 1, Pelita Jaya menjual Rp 30.000.000 secara tempo pada Januari. Barang sudah keluar, uang belum masuk. Kalau distributor meminta tempo 45 hari sementara pemasok parafin memberi 14 hari, kamu yang membiayai selisihnya. Tetapkan batas kredit per pelanggan dan tahan pengiriman kalau ada tagihan yang lewat jauh. Percakapan ini tidak enak, tetapi lebih enak daripada piutang yang tidak tertagih.

```
Rata-rata piutang = penjualan tempo per hari x hari tempo
```

Contoh ilustrasi terpisah: penjualan tempo Rp 1.000.000 per hari. Tempo 30 hari menahan sekitar Rp 30.000.000. Tempo 45 hari menahan Rp 45.000.000. Tambahan 15 hari berarti Rp 15.000.000 modal kerja yang harus kamu sediakan.

## 9.6 Lead Time Janji

**Lead time janji** (quoted lead time atau promised lead time) adalah waktu yang kamu sebut kepada pelanggan. Ia berbeda dari waktu pengerjaan sebenarnya. Waktu kerja membuat satu pesanan mungkin hanya beberapa jam, tetapi pesanan harus antre, menunggu dingin, dikemas, dan dikirim.

### Menyusun komponen waktu

Contoh ilustrasi terpisah untuk pesanan custom:

| Komponen | Hari kerja |
| --- | --- |
| Konfirmasi pesanan dan uang muka | 1 |
| Antre produksi | 2 |
| Produksi | 1 |
| Pendinginan dan pengerasan | 1 |
| Pemeriksaan dan pengemasan | 0,5 |
| Pengiriman | 1,5 |
| **Total** | **7** |

Waktu produksi hanya 1 dari 7 hari. Menambah mesin tidak memotong antre, konfirmasi, atau pengiriman. Kalau kamu ingin memendekkan janji, cari komponen yang besar dan bisa dikendalikan.

### Janji dari data, bukan dari perasaan

Kalau kamu menjanjikan rata-rata, separuh pelangganmu akan kecewa. Kumpulkan lead time aktual. Contoh ilustrasi terpisah, 20 pesanan terakhir (hari kerja):

```
4 5 5 5 6 6 6 6 7 7 7 7 7 8 8 8 9 9 11 14
```

Rata-ratanya 145 / 20 = 7,25 hari. Sekarang hitung berapa persen pesanan selesai dalam batas tertentu.

| Janji | Pesanan yang selesai dalam batas | Persentase |
| --- | --- | --- |
| 7 hari | 13 dari 20 | 65% |
| 9 hari | 18 dari 20 | 90% |
| 11 hari | 19 dari 20 | 95% |

Kalau kamu menjanjikan 7 hari karena "biasanya segitu", sekitar satu dari tiga pesanan telat. Kalau menjanjikan 9 hari, sembilan dari sepuluh tepat. Ada dua jalan: menjanjikan 9 hari sekarang, lalu memperbaiki proses sampai 9 bisa diturunkan; atau tetap 7 hari dan menerima 35% terlambat. Jalan pertama lebih sehat.

Perhatikan juga dua pesanan paling lambat (11 dan 14 hari). Cari tahu penyebabnya. Sering kali ekor panjang datang dari satu atau dua sebab yang bisa dicegah, misalnya warna khusus yang bahannya belum ada, atau konfirmasi desain yang bolak-balik.

### Titik pisah pesanan menentukan janji

Di bab 1 kamu mengenal titik pisah pesanan. Untuk produk standar yang dibuat ke stok (make to stock), janji bergantung pada stok dan pengiriman, bisa sangat pendek. Untuk produk custom yang dibuat setelah dipesan (make to order), janji mencakup produksi. Jalan tengahnya: menyimpan komponen setengah jadi, misalnya lilin putih polos yang tinggal diberi kemasan khusus. Menunda keputusan yang membuat produk berbeda disebut **postponement**. Teknik ini memendekkan janji tanpa menimbun banyak varian.

### Available-to-Promise

Sebelum menjawab "bisa, Pak", kamu perlu tahu berapa barang yang belum dijanjikan ke orang lain. **Available-to-promise** (ATP) adalah jumlah stok dan produksi terencana yang belum terikat pesanan.

Contoh ilustrasi terpisah, lilin putih standar dalam batang. Stok awal 600. Rencana produksi (master schedule) 1.000 batang di awal setiap minggu. Pesanan yang sudah dicatat:

| | Minggu 1 | Minggu 2 | Minggu 3 | Minggu 4 |
| --- | --- | --- | --- | --- |
| Produksi terencana | 1.000 | 1.000 | 1.000 | 1.000 |
| Pesanan tercatat | 900 | 700 | 1.200 | 300 |

Cara menghitung ATP tiap periode: untuk minggu pertama, stok awal ditambah produksi, dikurangi pesanan sampai produksi berikutnya. Untuk minggu selanjutnya, produksi dikurangi pesanan minggu itu. Kalau hasilnya negatif, kekurangannya diambil dari ATP minggu sebelumnya.

```
Minggu 1 = 600 + 1.000 - 900     =  700
Minggu 2 = 1.000 - 700           =  300
Minggu 3 = 1.000 - 1.200         = -200  (ambil dari minggu 2)
Minggu 4 = 1.000 - 300           =  700
```

Setelah kekurangan minggu 3 ditutup: minggu 1 = 700, minggu 2 = 300 - 200 = 100, minggu 3 = 0, minggu 4 = 700.

| | Minggu 1 | Minggu 2 | Minggu 3 | Minggu 4 |
| --- | --- | --- | --- | --- |
| ATP | 700 | 100 | 0 | 700 |
| ATP kumulatif | 700 | 800 | 800 | 1.500 |

Seorang pelanggan menelepon minta 900 batang pada minggu 2. Yang bisa dijanjikan sampai minggu 2 hanya 800. Jawaban jujur: "800 bisa minggu 2, 100 sisanya minggu 4" atau "900 semuanya minggu 4". Tanpa ATP, kamu mungkin melihat ada produksi 1.000 di minggu 2 dan langsung menyanggupi, padahal sebagian sudah milik orang lain dan minggu 3 sedang defisit.

Untuk pesanan custom yang perlu dijadwalkan khusus, pertanyaannya diperluas menjadi **capable-to-promise** (CTP): apakah bahan, cetakan, dan tenaga tersedia untuk membuatnya pada tanggal itu? Ini gabungan ATP dengan kapasitas dari bab 6.

### Aturan menjanjikan

Buat aturan sederhana yang tertulis, misalnya:

1. Semua pesanan dicatat di satu tabel sebelum dijanjikan.
2. Janji tanggal hanya diberikan setelah cek ATP.
3. Untuk custom, janji baru berlaku setelah desain disetujui dan uang muka diterima.
4. Siapa yang boleh menyanggupi di luar aturan, dan dalam batas apa. Misalnya hanya Pak Hasan atau Dina.
5. Kalau janji akan meleset, pelanggan diberi tahu minimal tiga hari sebelumnya, beserta pilihannya.

Aturan nomor 5 sering paling berharga. Pelanggan lebih memaafkan keterlambatan yang diberitahukan lebih awal daripada keterlambatan yang baru ketahuan saat barang ditunggu.

## 9.7 Pengiriman

### Pilihan cara kirim

| Cara | Cocok untuk | Catatan |
| --- | --- | --- |
| Diambil pelanggan | Grosir dekat | Murah, tetapi waktu ambil tidak pasti |
| Antar sendiri | Rute rutin di sekitar | Kontrol tinggi, ada biaya tetap dan waktu orang |
| Kurir instan atau sehari | Jumlah kecil dan mendesak | Mahal per unit |
| Ekspedisi atau kargo | Luar kota, jumlah besar | Perlu kemasan lebih kuat, waktu lebih lama |

Tarif kurir dan kargo, serta aturan barang yang boleh dikirim, berubah dari waktu ke waktu dan berbeda antar penyedia; cek yang terbaru. Lilin juga bisa melunak di kendaraan yang panas, jadi tanyakan cara penanganannya.

### Antar sendiri atau pakai jasa

Contoh ilustrasi terpisah. Antar sendiri dengan kendaraan bak kecil yang sudah ada: biaya tetap yang dialokasikan Rp 900.000 per bulan (perawatan, sebagian pajak kendaraan, asuransi), dan biaya variabel Rp 8.000 per kiriman (bahan bakar, parkir). Jasa kurir lokal Rp 22.000 per kiriman.

```
Titik impas = biaya tetap / (tarif jasa - biaya variabel sendiri)
            = 900.000 / (22.000 - 8.000)
            = 64,3 kiriman per bulan
```

Di bawah 65 kiriman sebulan, jasa luar lebih murah. Di atasnya, antar sendiri lebih murah. Namun ada biaya yang sering dilupakan: waktu orang yang mengantar. Kalau yang mengantar adalah karyawan produksi, setiap jam di jalan adalah jam cetakan yang tidak diisi. Masukkan biaya itu ke biaya variabel, dan titik impasnya akan naik. Kalau waktu per kiriman bernilai Rp 6.000, biaya variabel menjadi Rp 14.000 dan titik impas 900.000 / 8.000 = 113 kiriman.

### Konsolidasi dan rute

**Konsolidasi** berarti menggabungkan beberapa kiriman menjadi satu perjalanan. Cara paling sederhana: hari kirim tetap untuk wilayah tertentu, misalnya Selasa untuk wilayah utara dan Jumat untuk selatan. Toko tahu kapan memesan, kamu tidak bolak-balik. Imbalannya, sebagian pelanggan menunggu sedikit lebih lama. Sampaikan jadwal itu sebagai layanan yang pasti, bukan sebagai pembatasan.

Untuk rute, aturan praktis yang cukup: kelompokkan tujuan yang berdekatan, urutkan membentuk lingkaran yang tidak saling memotong, dahulukan pelanggan dengan jam terima sempit. Tidak perlu perangkat lunak optimasi untuk belasan tujuan.

### Kemasan sebagai bagian dari mutu

Untuk lilin, kemasan bukan hiasan. Ia menentukan apakah barang sampai utuh. Uji kemasan secara sederhana: kemas seperti biasa, angkut lewat rute yang biasa, hitung yang rusak. Ubah satu hal (sekat, susunan tegak, lapisan) lalu uji lagi. Cara berpikir ini sama dengan PDCA di OPS2 bab 6.

Contoh angka ilustrasi terpisah. Sebulan dikirim 5.000 batang, 90 batang patah saat sampai. Sekat karton menambah Rp 60 per batang dan diperkirakan menurunkan patah menjadi 20 batang. Biaya bahan bersih batang patah setelah bisa dilebur ulang Rp 1.700.

```
Tambahan biaya sekat   = 5.000 x 60          = 300.000
Penghematan bahan      = (90 - 20) x 1.700   = 119.000
Penghematan antar ulang (dari 4 menjadi 2 kali, @60.000) = 120.000
Total penghematan                            = 239.000
```

Secara hitungan langsung, sekat untuk semua kiriman belum menutup biayanya. Belum dihitung nama baik dan waktu keluhan, tetapi jangan menutupi angka dengan alasan yang tidak diukur. Jalan yang lebih cerdas: pasang sekat hanya untuk kiriman jauh, tempat patah paling banyak terjadi. Misalnya 1.500 batang kiriman jauh menyumbang 60 dari 90 patah, dan sekat menurunkannya menjadi 10. Biaya sekat 1.500 x 60 = Rp 90.000, penghematan bahan 50 x 1.700 = Rp 85.000, ditambah penghematan antar ulang Rp 120.000, total Rp 205.000. Untung bersih Rp 115.000 per bulan. Solusi bertarget mengalahkan solusi seragam.

## 9.8 Mengukur Kinerja Layanan

Tiga ukuran paling berguna:

**Fill rate** adalah persentase jumlah yang dipesan yang benar-benar dikirim sesuai jadwal.

```
Fill rate = jumlah dikirim tepat jadwal / jumlah dipesan
```

Contoh ilustrasi terpisah: dipesan 12.000 batang, dikirim 11.400, fill rate 95%.

**OTIF** (on time in full) adalah persentase pesanan yang tiba tepat waktu **dan** lengkap. Pesanan yang tepat waktu tetapi kurang dua lusin dihitung gagal.

Contoh: 40 pesanan, 34 tepat waktu, 36 lengkap, 32 memenuhi keduanya. OTIF = 32 / 40 = 80%. Jangan mengalikan 85% dengan 90% lalu menyebutnya OTIF; hitung pesanan yang lolos keduanya, karena dua kegagalan bisa menimpa pesanan yang sama.

**Perfect order rate** memperluas OTIF dengan kondisi dan dokumen: tepat waktu, lengkap, tidak rusak, dan nota benar. Kalau keempatnya terpisah dan diasumsikan saling bebas:

```
Perfect order = 0,85 x 0,90 x 0,975 x 0,95 = 0,709
```

Empat angka yang masing-masing tampak baik menghasilkan hanya sekitar 71% pesanan sempurna. Asumsi saling bebas itu penyederhanaan; kalau punya data per pesanan, hitung langsung.

### Menulis definisi sebelum mengukur

"Tepat waktu" menurut siapa? Saat barang meninggalkan bengkel, atau saat diterima? Apakah mengubah tanggal janji di hari terakhir boleh? Tulis definisinya. Aturan yang baik: ukur terhadap **tanggal janji pertama** yang disepakati pelanggan, di titik penerimaan. Kalau tanggal boleh diubah sepihak, angka OTIF bisa terlihat indah sementara pelanggan marah.

### Papan ukur sederhana

| Ukuran | Sumber data | Frekuensi | Target awal |
| --- | --- | --- | --- |
| OTIF | Catatan pesanan | Mingguan | 85% |
| Fill rate | Nota kirim | Mingguan | 95% |
| Rusak saat diterima | Catatan retur | Bulanan | Di bawah 1% |
| Lead time persentil ke-90 | Catatan pesanan | Bulanan | 9 hari |
| Keluhan selesai dalam 3 hari | Catatan keluhan | Bulanan | 90% |

Target di atas ilustrasi terpisah. Mulailah dari angka sekarang, lalu pasang target yang sedikit lebih tinggi.

## 9.9 Cost to Serve: Siapa yang Sebenarnya Menguntungkan

**Cost to serve** adalah semua biaya untuk melayani seorang pelanggan, di luar biaya produksi barangnya: pengiriman, pengemasan khusus, waktu administrasi, retur, komplain, dan biaya dana selama tempo. Dua pelanggan dengan margin kotor sama bisa berbeda jauh keuntungan bersihnya.

Contoh angka ilustrasi terpisah, satu bulan:

| Pos | Toko Grosir A | Pesanan acara kecil-kecil B |
| --- | --- | --- |
| Penjualan | 6.000.000 | 2.000.000 |
| Harga pokok | 4.200.000 | 1.300.000 |
| Margin kotor | 1.800.000 | 700.000 |
| Margin kotor (%) | 30% | 35% |
| Pengiriman | 80.000 (1 kiriman) | 300.000 (10 kiriman) |
| Retur dan komplain | 30.000 | 120.000 |
| Administrasi | 40.000 | 200.000 |
| Biaya dana tempo (1,5% x 6 juta) | 90.000 | 0 |
| Margin setelah melayani | 1.560.000 | 80.000 |
| Margin setelah melayani (%) | 26% | 4% |

B terlihat lebih menguntungkan dari margin kotor (35% lawan 30%), tetapi setelah biaya melayani, B hampir tidak menghasilkan apa-apa. Ini bukan alasan mengusir pelanggan B. Pilihannya antara lain:

- Naikkan harga untuk pesanan kecil atau tambahkan biaya kirim yang jelas.
- Tetapkan jumlah pesanan minimum.
- Jadwalkan pengiriman gabungan.
- Buat paket standar supaya administrasi lebih ringan.
- Pertahankan apa adanya kalau B membawa pelanggan baru, tetapi lakukan dengan sadar.

Untuk menghitung biaya administrasi, kamu bisa memakai pendekatan **activity-based costing** dari C02: hitung biaya per pesanan, per kiriman, per retur, lalu kalikan dengan jumlah kejadiannya.

## 9.10 Retur dan Aliran Balik

Di bab 1 aliran balik disebut sebagai bagian peta yang sering terlupakan. **Retur** (return) adalah barang yang kembali dari pelanggan. Aliran ini disebut **reverse logistics** kalau mencakup pengangkutan, pemeriksaan, dan pemrosesan kembali.

### Kebijakan retur yang jelas

Kebijakan retur menjawab lima hal: apa yang boleh diretur, batas waktu lapor, bukti yang diminta (foto cukup untuk kerusakan kecil), bentuk penggantian (ganti barang, potong tagihan, uang kembali), dan siapa menanggung ongkos. Untuk hak konsumen dan kewajiban penjual, cek aturan terbaru; C11 memberi dasarnya.

Jangan membuat kebijakan yang sangat ketat hanya untuk menghindari biaya. Toko yang takut tidak bisa meretur akan memesan lebih sedikit. Sebaliknya, retur tanpa syarat mengundang penyalahgunaan. Seimbangkan.

### Alur retur

```
Keluhan masuk --> dicatat dengan nomor --> disetujui/tidak --> barang diterima
--> diperiksa --> diputuskan: jual ulang / lebur ulang / buang
--> pelanggan diganti --> penyebab dicatat
```

Nomor pada setiap retur (sering disebut **RMA**, return merchandise authorization) memastikan tidak ada barang kembali yang "tidak tahu asalnya".

### Keputusan atas barang kembali

| Kondisi | Keputusan yang mungkin | Perhatian |
| --- | --- | --- |
| Salah kirim, masih utuh | Jual ulang | Periksa dulu |
| Patah, bahan bersih | Lebur ulang | Jangan campur warna sembarangan |
| Kena kotoran atau bahan asing | Buang atau pakai untuk produk kelas lain | Jangan turunkan mutu diam-diam |
| Cacat sumbu atau masalah keselamatan | Tahan, telusuri batch | Jangan dijual ulang sebelum diperiksa |

### Menghitung biaya retur

Contoh angka ilustrasi terpisah. Dari 5.000 batang terkirim, 150 kembali (3%). Biaya produksi per batang Rp 3.500; nilai bahan yang bisa diselamatkan dengan dilebur Rp 1.800.

| Penyebab | Jumlah | Rugi per batang | Total |
| --- | --- | --- | --- |
| Patah saat kirim | 90 | 1.700 | 153.000 |
| Warna berbeda | 30 | 1.700 | 51.000 |
| Sumbu bermasalah | 20 | 1.700 | 34.000 |
| Salah kirim (dijual ulang) | 10 | 0 | 0 |
| Ongkos ambil retur (4 kali @40.000) | | | 160.000 |
| Administrasi (4 kali @20.000) | | | 80.000 |
| **Total** | 150 | | **478.000** |

Perhatikan bahwa ongkos dan administrasi (Rp 240.000) sama besarnya dengan kerugian barang (Rp 238.000). Menurunkan jumlah kejadian retur sering lebih bernilai daripada menyelamatkan bahannya. Buat Pareto penyebab (OPS2 bab 3): patah saat kirim menyumbang 60% dari batang retur, jadi itu sasaran pertama.

### Retur dalam catatan keuangan

Retur mengurangi penjualan dan tagihan. Barang yang masih layak kembali menjadi persediaan, barang yang rusak menjadi beban. Jangan hanya "mengurangi nota diam-diam"; kalau tidak dicatat, kamu tidak akan pernah melihat total kerugiannya. Cara jurnalnya mengikuti dasar yang kamu pelajari di C01.

### Recall

Kalau ada masalah keselamatan, misalnya sumbu yang membakar tidak terkendali, kamu mungkin perlu menarik barang yang sudah dijual. Kamu hanya bisa melakukannya kalau bisa menjawab: batch mana, bahan dari kiriman mana, dan dijual kepada siapa. Catatan batch di nota kirim sangat murah dibanding tidak punya sama sekali.

## 9.11 Layanan di Studio Kanvas

Studio Kanvas (fiktif) tidak mengirim kardus, tetapi punya janji yang sama bentuknya.

| Konsep fisik | Padanan di software dan media |
| --- | --- |
| Lead time janji | Estimasi selesai fitur atau konten |
| ATP | Jam tim yang belum terikat proyek lain |
| OTIF | Deliverable tepat waktu dan sesuai lingkup |
| Retur | Revisi, bug, permintaan refund |
| Cost to serve | Jam dukungan per klien |

Contoh ilustrasi terpisah: klien C membayar Rp 15.000.000 per bulan dan meminta 40 jam dukungan. Klien D membayar Rp 10.000.000 dan meminta 8 jam. Kalau biaya per jam tim Rp 150.000, biaya dukungan C Rp 6.000.000 (40% dari pendapatan), D Rp 1.200.000 (12%). Studio Kanvas mungkin perlu membatasi jam dukungan dalam kontrak, menetapkan tarif tambahan, atau memperbaiki dokumentasi sehingga pertanyaan berulang berkurang.

Untuk layanan yang harus terus menyala, janji biasanya dituliskan sebagai **SLA** (service level agreement), misalnya ketersediaan minimal dan waktu respons. Jangan menjanjikan ketersediaan lebih tinggi daripada yang dijanjikan penyedia layanan yang kamu pakai tanpa rencana cadangan.

## 9.12 Contoh Perusahaan

**Amazon.** Program Amazon Prime, diluncurkan pada 2005, menawarkan pengiriman cepat dengan biaya langganan. Pelajaran yang relevan: janji pengiriman yang jelas menjadi bagian produk, dan untuk memenuhinya perusahaan membangun gudang dan jaringan sendiri. Usaha kecil tidak perlu meniru kecepatannya, tetapi bisa meniru kejelasan janjinya.

**Zappos.** Toko sepatu daring ini dikenal dengan retur yang mudah. Tujuannya mengurangi keraguan membeli sepatu yang belum dicoba. Pelajarannya: kebijakan retur bisa menjadi alat penjualan, tetapi harus dihitung biayanya.

**Toko Terang (fiktif).** Sebuah grosir memesan lilin dari dua pemasok. Pemasok pertama sedikit lebih mahal tetapi selalu mengirim sesuai janji dan memberi kabar kalau ada kendala. Pemasok kedua murah tetapi sering kurang jumlah. Menjelang hari besar, Toko Terang mengalihkan seluruh pesanan ke pemasok pertama. Harga tidak selalu menang ketika pelanggan menanggung sendiri akibat keterlambatan.

## Studi Kasus: Pesanan Besar Sebelum Hari Raya

> Kasus fiktif, angka ilustrasi terpisah.

Tiga minggu sebelum musim ramai, sebuah distributor baru menawarkan pesanan 4.000 batang dengan harga Rp 4.000 per batang, pembayaran 45 hari, dikirim dalam 10 hari kerja. Biaya produksi Rp 3.500 per batang. Harga normal ke toko langsung Rp 4.800.

Kondisi Pelita Jaya:

- Kapasitas 350 batang per hari (sesuai contoh C07 bab 3), 10 hari kerja = 3.500 batang.
- Pesanan tercatat dari pelanggan lama untuk periode itu 2.800 batang.
- Stok barang jadi standar 1.200 batang.
- Pelanggan lama membayar tunai atau 14 hari.

Pak Hasan senang karena pesanannya besar. Dina ragu.

Pertanyaan untuk kamu jawab sebelum membaca pembahasan:

1. Berapa batang yang benar-benar bisa dijanjikan?
2. Berapa margin pesanan ini, dan berapa biaya dana karena tempo panjang?
3. Apa risiko bagi pelanggan lama?
4. Apa usul balasan kepada distributor?

**Pembahasan.** ATP kira-kira stok 1.200 ditambah produksi 3.500 dikurangi pesanan lama 2.800 = 1.900 batang, itu pun bila semua berjalan tanpa gangguan. Menyanggupi 4.000 berarti memotong pelanggan lama atau gagal janji. Margin per batang Rp 500, atau Rp 2.000.000 untuk 4.000 batang. Dengan biaya dana 1,5% per bulan atas Rp 16.000.000 selama 1,5 bulan sekitar Rp 360.000, belum termasuk ongkos kirim dan risiko gagal bayar dari pembeli yang belum dikenal. Usul yang masuk akal: sanggupi 1.900 batang atau kurang dalam 10 hari, sisanya pada tanggal setelah musim ramai; minta uang muka, misalnya 50%, karena ini pelanggan baru; dan pertimbangkan harga yang tidak merusak harga toko lama. Kalau distributor menolak, kamu kehilangan pesanan yang margin tipisnya disertai risiko besar.

## Pertanyaan yang Sering Muncul

**Apakah usaha kecil perlu ukuran layanan resmi?** Perlu, tetapi sederhana. Satu lembar catatan pesanan dengan tanggal janji dan tanggal terima sudah cukup untuk menghitung OTIF.

**Bagaimana kalau pelanggan selalu minta mendadak?** Tawarkan dua pilihan dengan harga berbeda: kirim cepat dengan biaya tambahan, atau sesuai jadwal. Permintaan mendadak sering berkurang ketika ada harganya.

**Bolehkah menjanjikan lebih lama supaya selalu tepat?** Boleh sebagai langkah awal, tetapi janji yang terlalu panjang membuat pelanggan mencari yang lain. Turunkan perlahan ketika data membaik.

**Siapa yang harus memegang distribusi?** Satu orang dengan nama jelas, meskipun merangkap. Tanpa pemilik, setiap masalah menjadi "bukan urusan saya".

## Kesalahan Umum

- Menjanjikan rata-rata lead time, lalu kecewa karena sering telat.
- Menyanggupi pesanan hanya dengan melihat stok, padahal stok itu sudah dijanjikan.
- Membandingkan saluran dari margin kotor tanpa biaya melayani.
- Mengira penjualan ke distributor sama dengan penjualan ke pasar.
- Mencatat barang konsinyasi sebagai penjualan.
- Memberi tempo panjang tanpa batas kredit.
- Mengukur "tepat waktu" terhadap tanggal yang diubah-ubah.
- Menangani retur tanpa mencatat penyebab, sehingga masalah yang sama berulang.

## Rangkuman

Distribusi adalah tempat janji kepada pelanggan diuji. Layanan pelanggan terdiri dari ketersediaan, waktu, kelengkapan, kondisi, dokumen, komunikasi, dan penyelesaian masalah. Janji dibuat per segmen dan sebanding dengan biayanya. Setiap saluran punya margin dan beban yang berbeda; bandingkan setelah biaya melayani. Distributor perlu kesepakatan tertulis, batas kredit, dan data sell-out. Lead time janji disusun dari komponen dan data aktual, lalu ATP dicek sebelum menyanggupi. Pengiriman dipilih dengan titik impas yang memasukkan waktu orang. OTIF, fill rate, dan perfect order rate mengubah layanan menjadi angka. Cost to serve mengungkap pelanggan yang terlihat untung tetapi tidak. Retur dicatat, diperiksa, dan dipakai untuk memperbaiki proses.

## Glosarium

| Istilah | Arti |
| --- | --- |
| Distribusi | Kegiatan memindahkan barang jadi ke pembeli |
| Last mile | Tahap pengiriman terakhir ke tangan pembeli |
| Saluran distribusi | Jalur barang dari produsen ke pemakai akhir |
| Channel conflict | Persaingan antar saluran yang merugikan hubungan |
| Sell-in | Penjualan ke perantara |
| Sell-out | Penjualan perantara ke pembeli berikutnya |
| Konsinyasi | Barang dititipkan, masih milik pengirim sampai terjual |
| Lead time janji | Waktu yang dijanjikan kepada pelanggan |
| ATP | Jumlah yang belum dijanjikan dan bisa disanggupi |
| CTP | Pengecekan apakah kapasitas dan bahan sanggup memenuhi |
| Postponement | Menunda pembedaan produk sampai pesanan jelas |
| Fill rate | Persentase jumlah pesanan yang dipenuhi tepat jadwal |
| OTIF | Persentase pesanan tepat waktu dan lengkap |
| Perfect order | Pesanan tanpa cacat di semua unsur |
| Cost to serve | Biaya melayani pelanggan di luar produksi |
| Reverse logistics | Aliran balik barang dari pelanggan |
| RMA | Nomor izin retur |
| SLA | Kesepakatan tingkat layanan |

## Soal Latihan

### A. Konsep

1. Mengapa lead time yang stabil sering lebih bernilai bagi pelanggan daripada lead time yang pendek tetapi berubah-ubah?
2. Jelaskan perbedaan sell-in dan sell-out, serta akibat bila hanya memantau sell-in.
3. Mengapa OTIF tidak bisa dihitung dengan mengalikan persentase tepat waktu dan persentase lengkap?
4. Sebutkan dua risiko konsinyasi dan satu cara mengendalikannya.
5. Apa bedanya ATP dengan stok yang terlihat di gudang?

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah.

1. Harga eceran Rp 90.000 per lusin. Toko minta margin 25% dari harga jualnya, distributor 12% dari harga jualnya. Biaya produksi Rp 45.000. Hitung harga jual Pelita ke distributor dan marginnya, lalu bandingkan dengan menjual langsung ke toko. Berapa kali volume yang diperlukan agar total margin sama?
2. Antar sendiri: biaya tetap Rp 1.200.000 per bulan, biaya variabel Rp 10.000 per kiriman. Kurir: Rp 25.000 per kiriman. Hitung titik impas. Bagaimana kalau waktu orang dinilai Rp 5.000 per kiriman?
3. Lead time 15 pesanan (hari): 3, 4, 4, 5, 5, 5, 6, 6, 6, 7, 7, 8, 8, 10, 13. Hitung rata-rata dan persentase yang selesai dalam 6, 8, dan 10 hari. Berapa janji yang kamu sarankan untuk target sekitar 90%?
4. Stok awal 500. Produksi 800 di tiap minggu 1 sampai 3. Pesanan: minggu 1 = 600, minggu 2 = 1.000, minggu 3 = 500. Hitung ATP tiap minggu.
5. Dari 50 pesanan, 44 tepat waktu, 45 lengkap, dan 41 keduanya. Hitung OTIF. Dari 20.000 batang dipesan, 18.800 terkirim tepat jadwal. Hitung fill rate.

### C. Kasus

1. Seorang pelanggan grosir lama meminta tempo naik dari 14 menjadi 45 hari dengan janji menambah pesanan 20%. Informasi apa yang kamu butuhkan, dan syarat apa yang kamu tawarkan?
2. Studio Kanvas memiliki klien yang membayar rutin tetapi sering meminta perbaikan di luar lingkup. Rancang cara mengukur cost to serve dan tiga tindakan yang bisa diambil.

## Tugas Lapangan: Janji yang Terukur

Jalankan selama dua sampai empat minggu.

1. Buat satu lembar catatan pesanan dengan kolom: nomor, pelanggan, produk, jumlah, tanggal pesan, tanggal janji, tanggal terima, lengkap (ya/tidak), kondisi, catatan.
2. Catat setiap pesanan, termasuk yang lewat chat. Minta persetujuan Pak Hasan agar pencatatan ini menjadi kebiasaan, bukan pemeriksaan.
3. Di akhir periode, hitung OTIF, lead time rata-rata dan persentil ke-90, serta persentase retur.
4. Pilih tiga pelanggan dan taksir cost to serve masing-masing. Beri label perkiraan untuk yang belum terukur.
5. Tulis satu halaman: janji apa yang sekarang diberikan, apa yang sebenarnya dipenuhi, dan satu perubahan untuk bulan depan.

Kirim lembar (boleh disamarkan) dan satu halaman itu kepada Claude sebagai dosen untuk dinilai.

## Bacaan Lanjutan

- Sunil Chopra dan Peter Meindl, *Supply Chain Management: Strategy, Planning, and Operation*. Bagian distribusi dan layanan sangat lengkap.
- Martin Christopher, *Logistics and Supply Chain Management*. Cocok untuk memahami layanan pelanggan sebagai keunggulan.
- Terry Hill, *Manufacturing Strategy*. Sumber istilah order qualifier dan order winner.

Di bab berikutnya kamu akan melihat apa yang terjadi ketika rantai itu terganggu: risiko pasokan, bullwhip effect, rencana cadangan, dan proyek menyusun kebijakan stok yang utuh.
