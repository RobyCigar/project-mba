# Bab 8. Platform dan Strategi di Era AI

> C10 Strategy. Bab ini membahas usaha yang hidup dari mempertemukan pihak-pihak, sumber pertahanan yang berubah ketika kemampuan teknis menjadi murah, dan kapan data benar-benar menjadi keunggulan. Teknologi, harga, dan aturan di bidang ini berubah cepat. Setiap fakta semacam itu harus dicek yang terbaru. Angka contoh Pelita Jaya dan Studio Kanvas adalah usaha fiktif dan angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan usaha model pipa (pipeline) dan platform, serta mengenali jenis efek jaringan.
2. Menjelaskan masalah ayam dan telur, multi-homing, dan cara platform mengambil bagian nilai.
3. Menilai untung rugi menjual lewat platform milik orang lain.
4. Mengenali komoditisasi dan memperkirakan ke mana nilai berpindah.
5. Menguji apakah sebuah data benar-benar menjadi keunggulan.
6. Menilai pertahanan sebuah produk berbasis AI dan menghitung kepekaan ekonominya.

Kalau di akhir bab kamu bisa menjawab "kalau kemampuan ini bisa dipakai semua orang besok, apa yang masih membuat pelanggan memilih kami", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Sediakan sekitar satu minggu. Sebelum membaca, pilih satu produk software atau layanan yang sedang kamu bangun atau rencanakan, lalu tulis satu paragraf: mengapa pesaing tidak bisa menirunya. Simpan. Setelah selesai, uji paragraf itu dengan lembar periksa di 8.8.

Sisihkan juga satu atau dua jam untuk mencoba sendiri alat AI yang tersedia untuk pekerjaan yang kamu jual. Cek yang terbaru, karena kesanmu dari beberapa bulan lalu bisa sudah usang.

Bab ini membahas strateginya. Ekonomi dan model bisnis AI secara rinci, termasuk biaya pemakaian model, evaluasi mutu, dan risiko platform, dipelajari di AIM2. Ekonomi media ada di AIM3.

## 8.1 Pipa dan Platform

Sebagian besar usaha berbentuk **pipa** (pipeline): membeli masukan, mengolahnya, lalu menjual hasil kepada pembeli. Pabrik lilin begitu. Studio software yang mengerjakan proyek pesanan juga begitu. Nilai mengalir satu arah, dan usaha mengendalikan setiap tahap.

**Platform** bekerja lain. Ia menyediakan tempat, aturan, dan alat agar dua kelompok atau lebih bisa saling bertemu dan bertransaksi atau berkreasi. Nilai diciptakan terutama oleh para penggunanya. Marketplace mempertemukan penjual dan pembeli. Layanan transportasi daring mempertemukan pengemudi dan penumpang. Sistem operasi mempertemukan pembuat aplikasi dan pemakai.

| Aspek | Pipa | Platform |
|---|---|---|
| Sumber nilai | Produk yang dibuat sendiri | Interaksi antar pengguna |
| Aset penting | Alat, proses, persediaan | Jaringan pengguna, aturan, kepercayaan |
| Tumbuh dengan | Menambah kapasitas | Menambah dan mengaktifkan pengguna |
| Tantangan awal | Membuat produk yang laku | Menarik kedua sisi sekaligus |
| Kendali mutu | Langsung | Lewat aturan, ulasan, dan sanksi |

Kata "platform" sering dipakai sembarangan. Sebuah software yang dipakai banyak klien belum tentu platform. Kalau klien yang satu tidak mendapat manfaat dari kehadiran klien lain atau pihak ketiga, itu produk, biasanya berbentuk **SaaS** (software as a service, software berlangganan lewat internet). Produk seperti itu bisa menjadi usaha yang sangat baik. Ia hanya tidak punya efek jaringan.

## 8.2 Efek Jaringan

**Efek jaringan** (network effects) terjadi ketika nilai sebuah layanan bagi seorang pengguna bertambah karena pengguna lain bertambah.

### Langsung dan tidak langsung

Pada efek **langsung**, pengguna sejenis saling menambah nilai. Aplikasi pesan berguna karena orang yang ingin kamu hubungi juga memakainya.

Pada efek **tidak langsung** atau dua sisi, pertambahan di satu sisi menaikkan nilai bagi sisi lain. Lebih banyak penjual membuat pembeli punya lebih banyak pilihan, dan lebih banyak pembeli membuat penjual tertarik bergabung.

### Jumlah hubungan

Pada jaringan langsung, jumlah pasangan yang mungkin terhubung adalah:

```
Jumlah pasangan = n x (n - 1) / 2
```

Dengan 10 pengguna ada 45 pasangan. Dengan 100 pengguna ada 4.950. Pengguna naik 10 kali, kemungkinan hubungan naik 110 kali. Ini sebabnya jaringan bisa tumbuh cepat. Tetapi jangan membacanya sebagai nilai uang. Sebagian besar pasangan tidak pernah saling berurusan. Yang penting adalah hubungan yang benar-benar berguna.

### Efek jaringan sering bersifat lokal

Penumpang di satu kota tidak terbantu oleh pengemudi di kota lain. Pengurus acara di daerahmu tidak terbantu oleh perajin di pulau lain kalau ongkos kirimnya tidak masuk akal. Platform bisa sangat besar secara nasional tetapi lemah di satu wilayah atau satu kategori. Celah inilah yang kadang bisa dimasuki pemain kecil.

### Efek negatif

Pengguna tambahan bisa mengurangi nilai: terlalu banyak penjual membuat pembeli sulit memilih, penjual curang merusak kepercayaan, dan persaingan antar penjual menekan margin. Platform perlu mengatur siapa yang boleh masuk dan bagaimana berperilaku.

### Yang bukan efek jaringan

- **Skala ekonomi.** Biaya per unit turun karena volume besar. Pabrik besar menikmatinya tanpa jaringan.
- **Merek terkenal.** Orang percaya karena reputasi, bukan karena pengguna lain menambah nilai secara langsung.
- **Sekadar banyak pengguna.** Sejuta pembaca berita tidak otomatis membuat berita lebih berguna bagi tiap pembaca.

## 8.3 Membangun Platform: Ayam dan Telur

Penjual tidak mau datang kalau tidak ada pembeli, dan pembeli tidak datang kalau tidak ada penjual. Ini **masalah ayam dan telur** (chicken and egg), alasan utama banyak platform mati sebelum hidup.

### Cara yang lazim dicoba

- **Mulai sangat sempit.** Satu kota, satu kategori, satu jenis transaksi, sampai terasa ramai bagi penggunanya.
- **Subsidi satu sisi.** Sisi yang lebih sulit ditarik atau lebih peka harga digratiskan.
- **Menjadi satu sisi sendiri dulu.** Platform menyediakan pasokan atau konten sendiri pada awalnya.
- **Memberi manfaat tanpa jaringan.** Tawarkan alat yang berguna bagi satu pihak meskipun belum ada pihak lain, misalnya sistem pencatatan pesanan, lalu hubungkan mereka kemudian. Pola ini sering disebut "datang untuk alatnya, tinggal karena jaringannya".
- **Mengerjakan manual.** Sebelum membangun aplikasi, pertemukan sepuluh pembeli dan penjual lewat pesan dan catatan.

Cara terakhir adalah yang paling cocok untuk tim kecil. Kalau mempertemukan secara manual saja tidak menghasilkan transaksi berulang, aplikasi tidak akan memperbaikinya.

### Multi-homing dan kebocoran

**Multi-homing** berarti pengguna memakai beberapa platform sekaligus. Pengemudi bisa mendaftar di dua aplikasi, penjual bisa membuka toko di tiga marketplace. Semakin mudah multi-homing, semakin lemah cengkeraman platform.

**Disintermediasi** atau kebocoran terjadi ketika dua pihak, setelah dipertemukan, bertransaksi langsung di luar platform untuk menghindari biaya. Platform yang hanya mempertemukan satu kali rentan. Platform bertahan kalau memberi sesuatu yang tetap dibutuhkan setelah perkenalan: pembayaran aman, jaminan, pencatatan, pengiriman, atau penyelesaian sengketa.

### Pemenang mengambil semua?

Pasar cenderung dikuasai satu pemain bila efek jaringannya kuat dan luas, multi-homing mahal, dan kebutuhan pengguna seragam. Kalau efeknya lokal, multi-homing mudah, dan kebutuhan beragam, beberapa platform bisa hidup berdampingan. Jadi jangan menerima klaim "yang pertama besar pasti menang" tanpa memeriksa ketiganya. Ingat juga pembahasan first mover di Bab 6.

### Contoh uji manual

Semua angka ilustrasi terpisah untuk ide tempat bertemunya pengurus acara dan perajin. Sebelum menulis satu baris kode, tim menjalankan uji delapan minggu:

1. Mengumpulkan 8 perajin yang bersedia mengirim contoh dan harga.
2. Menghubungi 20 pengurus acara dan menawarkan bantuan mencarikan souvenir.
3. Meneruskan permintaan lewat pesan, dan mencatat tiap langkah di spreadsheet.
4. Memungut biaya jasa sejak pesanan pertama, supaya kesediaan membayar teruji.

Hasil yang dicatat: berapa permintaan masuk, berapa menjadi pesanan, berapa lama tiap pesanan diurus, berapa keluhan, dan berapa pemesan yang kembali. Misalkan hasilnya 14 permintaan, 6 pesanan, dan 3 jam kerja per pesanan. Dengan CM Rp 80.000 per pesanan, nilai per jam hanya sekitar Rp 26.667. Itu jauh di bawah pendapatan proyek. Kesimpulannya bukan "platform itu buruk", tetapi model ini baru masuk akal kalau jam per pesanan turun tajam atau nilai per pesanan naik. Tim tahu itu dengan biaya beberapa puluh jam, bukan setahun pengembangan.

Uji manual juga menunjukkan di mana gesekan sebenarnya. Mungkin pencarian perajin mudah, tetapi memastikan mutu dan jadwal yang sulit. Kalau begitu, nilai yang dibayar orang adalah jaminan, bukan daftar nama.

## 8.4 Ekonomi Platform

Platform bisa memungut biaya dari komisi transaksi, langganan, iklan, layanan tambahan, atau kombinasinya. Persentase komisi terhadap nilai transaksi disebut **take rate**, dan total nilai transaksi disebut **GMV** (gross merchandise value). GMV bukan pendapatan platform.

### Contoh platform kecil

Studio Kanvas (fiktif) membayangkan tempat bertemunya pengurus acara dengan perajin souvenir lokal. Semua angka ilustrasi terpisah: rata-rata pesanan Rp 1.500.000, take rate 8%, biaya variabel per transaksi (pembayaran dan dukungan) Rp 40.000, biaya tetap Rp 12.000.000 per bulan.

```
Pendapatan per transaksi = 8% x 1.500.000 = 120.000
CM per transaksi         = 120.000 - 40.000 = 80.000
Titik impas              = 12.000.000 / 80.000 = 150 transaksi per bulan
GMV pada titik impas     = 150 x 1.500.000 = 225.000.000
```

Sekarang pertanyaannya konkret: apakah di wilayah sasaran ada 150 pesanan souvenir sebulan yang mau lewat platform baru, di luar yang bocor? Kalau sebulan realistisnya 40 transaksi, CM Rp 3.200.000 dan rugi Rp 8.800.000 per bulan.

Menaikkan take rate menjadi 15% memberi CM Rp 185.000 dan titik impas 65 transaksi. Tetapi perajin akan menghitung juga, dan alasan untuk bertransaksi di luar makin besar. Harga platform adalah soal berapa nilai yang dirasakan pengguna, bukan berapa yang ingin kamu ambil.

### Menjual lewat platform orang lain

Bagi pabrik lilin, pertanyaan yang lebih relevan bukan membangun platform, tetapi memakainya. Contoh ilustrasi terpisah: souvenir dijual Rp 150.000 per lusin, biaya variabel Rp 75.000.

| Jalur | Potongan | CM per lusin (Rp) |
|---|---|---|
| Langsung | 0 | 75.000 |
| Lewat platform, potongan 10% | 15.000 | 60.000 |
| Lewat platform, potongan 20% | 30.000 | 45.000 |

Dengan potongan 10%, kamu perlu 25% lebih banyak lusin agar CM total sama. Dengan potongan 20%, perlu 67% lebih banyak. Potongan yang sebenarnya, termasuk biaya iklan dan program promosi, berbeda antar platform dan berubah, jadi cek yang terbaru.

Platform layak dipakai kalau ia mendatangkan penjualan yang tidak akan kamu dapat sendiri. Kalau pelanggan lama dipindahkan ke sana, kamu hanya membayar untuk hal yang sudah kamu punya.

### Risiko ketergantungan

Pemilik platform bisa mengubah komisi, urutan tampilan, aturan, atau menjual produk serupa. Lindungi dirimu:

- Jangan biarkan satu platform memegang sebagian besar penjualan tanpa rencana cadangan.
- Bangun hubungan langsung sejauh diizinkan aturannya. Jangan melanggar syarat layanan.
- Simpan sendiri catatan produk, pesanan, dan biaya.
- Tetapkan ambang: misalnya kalau satu platform melewati 30% penjualan (ilustrasi), bahas di rapat bulanan.

### Pertanyaan sebelum bergabung dengan platform

Sebelum membuka toko di platform mana pun, jawab pertanyaan ini secara tertulis. Syarat tiap platform berbeda dan berubah, jadi baca yang terbaru.

1. Siapa pembeli yang ingin dijangkau, dan apakah mereka memang mencari di sana?
2. Berapa seluruh potongan: komisi, biaya pembayaran, promosi, iklan, dan pengembalian barang?
3. Kapan uang dicairkan? Ini memengaruhi modal kerja.
4. Siapa yang menanggung barang rusak di jalan? Untuk lilin, panas dan benturan perlu dipikirkan.
5. Siapa memegang data pembeli, dan apa yang boleh dilakukan dengannya?
6. Berapa jam per minggu untuk membalas pesan dan mengemas, dan siapa yang mengerjakan?
7. Berapa lama uji dilakukan, dan angka apa yang membuat toko itu dipertahankan atau ditutup?

Contoh ambang (ilustrasi): setelah tiga bulan, CM bersih setelah semua potongan dan iklan minimal Rp 2.000.000 per bulan, dengan jam pengerjaan tidak lebih dari 20 jam. Kalau 200 lusin terjual dengan CM setelah potongan Rp 60.000, hasil kotornya Rp 12.000.000. Kalau iklan menghabiskan Rp 9.000.000 dan pengembalian Rp 1.500.000, sisanya Rp 1.500.000, di bawah ambang. Omzet yang terlihat ramai bisa menutupi hasil yang tipis.

## 8.5 Komoditisasi: Ketika Kemampuan Menjadi Murah

**Komoditisasi** (commoditization) adalah proses ketika sesuatu yang dulu membedakan menjadi tersedia dari banyak pihak dengan mutu serupa, sehingga pembeli memilih terutama lewat harga. Lilin putih polos cenderung komoditas. Situs profil usaha sederhana, yang dulu pekerjaan bernilai bagi studio kecil, mengarah ke sana karena pembangun situs dan alat berbasis AI.

### Nilai berpindah, tidak hilang

Kalau satu lapisan menjadi murah, lapisan di sebelahnya sering menjadi lebih berharga. Joel Spolsky menulis tentang pola perusahaan yang berusaha membuat **pelengkap** (complement) produknya menjadi murah, supaya permintaan atas produknya sendiri naik. Pelengkap adalah barang yang dipakai bersama: kalau harga pelengkap turun, produkmu lebih banyak dicari.

Terapkan pada usahamu. Kalau membuat kode menjadi lebih murah, apa yang menjadi penghambat baru? Kemungkinannya:

- Memahami masalah klien dengan benar.
- Memastikan hasilnya andal dan aman.
- Menyambungkan dengan cara kerja yang sudah ada.
- Membuat orang benar-benar memakainya.
- Bertanggung jawab saat terjadi kesalahan.
- Kepercayaan dan akses kepada pelanggan.

Ini dugaan yang masuk akal, bukan kepastian. Kemampuan alat terus bergeser, jadi cek yang terbaru.

### Bedakan tiga jenis dampak

| Dampak AI pada pekerjaan | Contoh | Respons strategis |
|---|---|---|
| Mengganti | Pembeli bisa melakukan sendiri | Keluar dari sana atau naik ke masalah yang lebih sulit |
| Mempercepat | Kamu dan pesaing sama-sama lebih cepat | Ubah cara menagih, jangan bertumpu pada jam |
| Memperluas | Layanan yang dulu terlalu mahal jadi mungkin | Uji permintaan barunya |

Jebakan bagi usaha jasa: kalau kamu menagih per jam dan AI membuat pekerjaan selesai dalam separuh waktu, pendapatan per proyek turun. Contoh ilustrasi terpisah: proyek 100 jam bertarif Rp 200.000 per jam bernilai Rp 20.000.000. Kalau menjadi 60 jam dengan tarif sama, nilainya Rp 12.000.000. Kalau kamu menagih per hasil Rp 18.000.000, klien membayar lebih murah dan pendapatanmu per jam naik menjadi Rp 300.000. Tetapi pesaing juga lebih cepat, sehingga harga bisa terus turun. Kecepatan yang dimiliki semua orang akhirnya diteruskan kepada pembeli.

### Untuk produk fisik

AI tidak membakar lilin atau mengaduk parafin. Tetapi ia bisa memengaruhi cara pembeli mencari, cara pesaing membuat desain dan materi promosi, serta cara usaha mencatat dan merencanakan. Foto produk yang bagus dan teks promosi rapi bisa dibuat siapa saja. Yang tetap sulit: warna yang konsisten dari batch ke batch, kiriman tepat waktu, dan orang yang menjawab saat ada masalah.

## 8.6 Sumber Pertahanan: Lama dan Baru

**Pertahanan** (moat) adalah sesuatu yang membuat keuntungan sulit direbut peniru. Hamilton Helmer dalam *7 Powers* menyusun tujuh sumber kekuatan. Ringkasnya, dengan contoh kecil:

| Sumber | Arti sederhana | Peluang bagi usaha kecil |
|---|---|---|
| Scale economies | Makin besar, makin murah per unit | Terbatas, mungkin di satu wilayah |
| Network economies | Pengguna menambah nilai bagi pengguna lain | Sulit, kecuali sangat sempit |
| Counter-positioning | Model baru yang merugikan pemain lama bila mereka meniru | Mungkin |
| Switching costs | Pindah itu mahal atau merepotkan | Mungkin, lewat integrasi |
| Branding | Kesediaan membayar karena reputasi panjang | Lambat dibangun |
| Cornered resource | Akses khusus ke aset bernilai | Jarang, misalnya keahlian atau data unik |
| Process power | Proses yang tertanam dan sulit ditiru | Mungkin, butuh waktu |

Helmer menekankan dua sisi: ada **manfaat** (uang tambahan) dan ada **penghalang** (mengapa pesaing tidak bisa mengambilnya). Fitur yang bermanfaat tetapi mudah ditiru hanya punya sisi pertama.

### Yang melemah dan yang menguat

AI tidak menghapus sumber pertahanan itu, tetapi mengubah bobot sebagian hal yang dulu dianggap pertahanan. Ini penilaian yang perlu diuji seiring waktu.

| Cenderung melemah | Cenderung tetap atau menguat |
|---|---|
| Sekadar punya banyak fitur | Tertanam di alur kerja harian pelanggan |
| Kemampuan menulis kode standar | Pemahaman mendalam satu bidang |
| Konten umum dalam jumlah banyak | Reputasi dan hubungan yang dipercaya |
| Antarmuka yang rumit dipelajari | Data khusus yang boleh dipakai dan terus diperbarui |
| Selisih waktu beberapa bulan | Distribusi: akses langsung ke pembeli |

**Distribusi** pantas digarisbawahi. Kalau dua produk setara, yang menang sering yang sudah berada di depan pelanggan: sudah dipakai, sudah dipercaya, sudah ada di tagihan bulanan. Bagi studio kecil, hubungan dengan satu kelompok klien yang sejenis bisa lebih berharga daripada teknologi yang sedikit lebih canggih.

### Keunggulan sementara

Sebagian keunggulan hanya bertahan beberapa bulan. Itu tidak percuma, asal kamu tahu bahwa waktunya terbatas dan memakainya untuk membangun yang lebih tahan: pelanggan tetap, integrasi, catatan kasus, dan reputasi.

### Menguji klaim pertahanan

Kalimat seperti "kami unggul karena data", "karena komunitas", atau "karena sudah lebih dulu" mudah diucapkan. Uji dengan **tes peniru**: bayangkan sebuah tim yang cakap, punya uang cukup untuk setahun, dan memakai alat terbaik yang ada. Apa yang tidak bisa mereka dapatkan dalam setahun itu?

Contoh fiktif untuk layanan pencatatan produsen kecil milik Studio Kanvas. Fitur pencatatan: bisa ditiru dalam hitungan minggu atau bulan, ini perkiraan yang perlu diuji. Tampilan: bisa ditiru. Pemahaman istilah dan alur kerja produsen: bisa dipelajari, tetapi perlu waktu di lapangan. Dua puluh pelanggan yang datanya, kebiasaan timnya, dan laporannya sudah tertanam di sistem: sulit direbut, selama layanannya baik. Rekomendasi dari pemilik usaha yang saling kenal: sulit dibeli.

Dari tes itu kelihatan bahwa pekerjaan membangun pertahanan lebih banyak berada di lapangan daripada di kode. Waktu untuk mendampingi klien, mencatat masalah mereka, dan menepati janji bukan gangguan dari pengembangan produk. Itu bagian dari produknya.

Lakukan tes yang sama pada pabrik lilin. Mesin dan bahan bisa dibeli peniru. Yang lebih sulit adalah konsistensi warna, jadwal yang ditepati bertahun-tahun, dan toko yang percaya sehingga mau memesan tanpa melihat contoh. Ketiganya rapuh bila hanya melekat pada satu orang, sehingga pencatatan dan pelatihan penerus juga merupakan cara mempertahankan posisi.

## 8.7 Keunggulan Data

"Data adalah minyak baru" sering diulang. Untuk strategi, pernyataan itu terlalu longgar. Data hanya menjadi keunggulan bila memenuhi beberapa syarat sekaligus.

### Lima uji

1. **Berguna.** Apakah data itu memperbaiki keputusan atau produk yang dibayar pelanggan?
2. **Unik.** Apakah pesaing tidak bisa memperoleh atau membeli yang setara?
3. **Boleh dipakai.** Apakah kamu punya dasar yang sah dan persetujuan yang diperlukan?
4. **Berkualitas.** Apakah lengkap, konsisten, dan terbarui?
5. **Berputar.** Apakah pemakaian produk menghasilkan data baru yang membuat produk makin baik?

Uji kelima disebut **data flywheel**: lebih banyak pengguna, lebih banyak data, produk lebih baik, lebih banyak pengguna. Putaran itu tidak otomatis. Banyak data hanya tersimpan dan tidak pernah dipakai untuk memperbaiki apa pun.

### Hasil yang makin berkurang

Tambahan data sering memberi perbaikan yang makin kecil. Contoh ilustrasi terpisah untuk pembacaan otomatis formulir:

| Contoh yang dikumpulkan | Ketepatan (%) |
|---|---|
| 500 | 80 |
| 2.000 | 90 |
| 8.000 | 93 |
| 32.000 | 94 |

Dari 500 ke 2.000 naik 10 poin. Dari 8.000 ke 32.000, dengan tambahan 24.000 contoh, hanya naik 1 poin. Kalau pelanggan puas pada 90%, pesaing yang punya 2.000 contoh sudah cukup menyaingimu, dan tumpukan datamu yang lebih besar tidak banyak artinya.

Sebaliknya, kalau kasus langka sangat penting, misalnya kesalahan yang mahal, data tambahan tentang kasus langka bisa tetap bernilai. Ukur di bagian yang penting bagi pelanggan, bukan hanya rata-rata.

### Data milik siapa

Data klien bukan otomatis datamu. Kalau studio membangun sistem untuk klinik, data pasien bukan aset studio untuk dipakai sesuka hati. Indonesia punya Undang-Undang Pelindungan Data Pribadi (UU Nomor 27 Tahun 2022). Aturan pelaksana, penegakan, dan ketentuan sektor seperti kesehatan bisa berubah, jadi cek aturan terbaru dan minta nasihat hukum bila menyangkut data sensitif. Tulis di kontrak: data apa yang diproses, untuk apa, di mana disimpan, apakah dikirim ke penyedia model pihak ketiga, kapan dihapus, dan siapa bertanggung jawab. Dasarnya dibahas di C11, kewajiban khusus AI di AIM2.

Keunggulan yang dibangun dengan memakai data tanpa hak adalah kewajiban yang menunggu jatuh tempo.

### Data di pabrik lilin

Pabrik kecil juga punya data yang berharga, meskipun tidak besar:

- Resep warna dengan takaran, bahan, suhu, dan hasil.
- Catatan batch yang gagal beserta sebabnya.
- Riwayat pesanan per pelanggan dan musim.
- Harga dan keandalan supplier.

Data ini lolos uji berguna dan unik. Sekarang sebagian besar mungkin hanya ada di kepala ayahmu. Memindahkannya ke catatan yang konsisten lebih bernilai daripada membeli alat AI. Setelah ada catatan beberapa bulan, kamu bisa mencoba alat bantu untuk memperkirakan kebutuhan bahan atau mencari resep lama. Spreadsheet yang diisi disiplin sering sudah cukup. Jaga aksesnya, karena resep adalah aset usaha: jangan mengunggahnya ke layanan yang syarat penggunaan datanya belum kamu baca, dan cek yang terbaru.

## 8.8 Produk di Atas Model Orang Lain

Banyak produk AI sekarang dibangun di atas **foundation model**, yaitu model besar serbaguna yang disediakan pihak lain dan diakses lewat layanan. Ini membuat tim kecil bisa membangun hal yang dulu mustahil. Akibatnya, pesaing juga bisa.

Produk yang hanya meneruskan permintaan ke model dan menampilkan jawabannya sering disebut *thin wrapper*, pembungkus tipis. Ia bisa laku sebentar, tetapi rapuh: pesaing menirunya cepat, penyedia model bisa memasukkan fitur serupa, dan pelanggan bisa memakai model langsung.

### Lembar periksa pertahanan

| Pertanyaan | Jawaban lemah | Jawaban kuat |
|---|---|---|
| Apa yang hilang bila pelanggan memakai alat umum? | Hanya kemudahan sedikit | Alur, pemeriksaan, dan integrasi yang penting |
| Data apa yang hanya kamu punya? | Tidak ada | Data khusus yang sah dan terus bertambah |
| Seberapa susah pelanggan pindah? | Tutup akun saja | Harus memindahkan data dan kebiasaan tim |
| Dari mana pelanggan datang? | Iklan yang bisa dibeli siapa pun | Hubungan dan rekomendasi di satu bidang |
| Bila penyedia model mengubah harga? | Langsung rugi | Margin cukup, bisa ganti model setelah diuji |
| Siapa bertanggung jawab atas kesalahan? | Tidak jelas | Pemeriksaan manusia dan batas yang tertulis |

Biaya berpindah yang sehat datang dari manfaat, bukan dari menyandera data. Beri pelanggan cara mengambil datanya. Kepercayaan lebih tahan lama daripada kunci.

### Ekonomi per unit dan kepekaannya

Studio Kanvas (fiktif) menimbang layanan pembacaan dokumen untuk klinik. Semua angka ilustrasi terpisah. Langganan Rp 500.000 per klien per bulan. Klien memproses 400 dokumen. Biaya model Rp 200 per dokumen. Sebanyak 5% dokumen diperiksa manusia, 2 menit tiap dokumen, dengan biaya Rp 1.000 per menit. Biaya lain (server dan dukungan) Rp 60.000 per klien.

| Skenario | Biaya model (Rp) | Pemeriksaan (Rp) | Biaya lain (Rp) | CM (Rp) | Rasio CM |
|---|---|---|---|---|---|
| Dasar | 80.000 | 40.000 | 60.000 | 320.000 | 64% |
| Harga model dua kali lipat | 160.000 | 40.000 | 60.000 | 240.000 | 48% |
| Pemakaian tiga kali lipat | 240.000 | 120.000 | 60.000 | 80.000 | 16% |

Paket tetap tanpa batas membuat pelanggan yang paling rajin menjadi yang paling tidak menguntungkan. Pada pemakaian tiga kali lipat dan harga model dua kali lipat sekaligus, biaya menjadi 480.000 + 120.000 + 60.000 = Rp 660.000, sehingga rugi Rp 160.000 per klien. Karena itu tulis batas pemakaian dan biaya kelebihannya. Harga model sungguhan bisa turun maupun naik, jadi cek yang terbaru.

### Ketergantungan pada pemasok

Dari sudut lima kekuatan di Bab 2, penyedia model adalah pemasok dengan daya tawar. Kurangi kerapuhan dengan: memisahkan bagian kode yang memanggil model agar bisa diganti, menyimpan kumpulan contoh uji untuk membandingkan model, dan mengetahui apa yang terjadi bila layanan mati sehari. Berganti model bukan sekadar mengganti alamat. Hasilnya harus diuji ulang.

## 8.9 Posisi Pemain Lama dan Pemain Kecil

### Incumbent punya senjata

Perusahaan software besar bisa menambahkan fitur AI ke produk yang sudah dipakai jutaan orang. Bila fiturmu adalah sesuatu yang wajar ada di dalam produk mereka, anggap suatu hari ia akan ada. Cari tempat yang kurang menarik bagi mereka: bidang sempit, bahasa dan kebiasaan lokal, proses yang berantakan, atau layanan yang perlu didampingi manusia.

Ini bukan jaminan. Celah yang kecil bagi mereka juga bisa kecil bagimu. Hitung apakah jumlah calon pelanggan cukup untuk hidup.

### Counter-positioning kecil

Pemain lama yang menjual jam konsultasi enggan menjual paket hasil berharga tetap, karena memakan pendapatan sendiri. Studio kecil yang tidak punya pendapatan lama untuk dilindungi bisa menawarkannya. Keunggulan ini nyata hanya kalau biaya pelaksanaanmu sungguh rendah dan lingkupnya bisa dibatasi.

### Media ketika konten murah

Kalau membuat konten menjadi jauh lebih mudah, jumlah konten membanjir dan perhatian tetap terbatas. Yang langka: liputan dari lapangan, data yang dikumpulkan sendiri, sudut pandang yang bisa dipercaya, dan komunitas. Untuk media kecil yang berfokus pada usaha produsen, pengalaman langsung dari pabrik lilin bisa menjadi bahan yang tidak dimiliki pembuat konten umum. Bagikan ceritanya, jangan resepnya.

Platform distribusi konten mengatur jangkauan lewat algoritma dan aturan monetisasi yang berubah, jadi cek yang terbaru. Usahakan punya jalur langsung ke audiens, misalnya daftar surel atau grup dengan persetujuan anggota.

### Menagih nilai, bukan teknologi

Cara menagih ikut menentukan posisi. Paket tetap memudahkan klien menganggarkan, tetapi membebankan risiko pemakaian kepadamu. Tagihan per pemakaian melindungi margin, tetapi klien sulit memperkirakan biaya. Tagihan per hasil selaras dengan nilai, tetapi "hasil" harus bisa diukur dan disepakati, dan sering dipengaruhi hal di luar kendalimu. Untuk usaha kecil, gabungan yang sederhana sering paling aman: biaya pemasangan sekali, langganan dengan batas pemakaian yang tertulis, dan harga kelebihan yang jelas.

Sebelum menetapkan harga, tanyakan kepada klien apa yang sekarang mereka keluarkan untuk masalah itu: jam staf, kesalahan, atau penjualan yang lolos. Harga yang jauh di bawah penghematan yang terbukti lebih mudah diterima, asal CM-mu tetap sehat pada skenario pemakaian tinggi. Jangan menjanjikan angka penghematan yang belum diukur di tempat klien itu sendiri.

## 8.10 Menyusun Strategi AI yang Waras

Pakai kerangka dari Bab 1.

**Diagnosis.** Pekerjaan mana yang terancam, dipercepat, atau menjadi mungkin? Apa bukti yang kamu punya dari klien, bukan dari berita?

**Kebijakan pemandu.** Contoh untuk Studio Kanvas (fiktif): "Kami memakai AI untuk menyelesaikan masalah berulang pada satu jenis klien, dengan pemeriksaan manusia, dan tidak menjual kemampuan umum."

**Tindakan koheren.**

1. Daftar pekerjaan klien yang berulang, memakan waktu, dan kesalahannya bisa diperiksa.
2. Uji satu pekerjaan dengan data contoh yang sah. Tetapkan ukuran mutu sebelum menguji.
3. Jual sebagai uji coba berbayar kepada dua atau tiga klien.
4. Hitung CM dengan skenario pemakaian tinggi.
5. Catat setiap kesalahan sebagai bahan perbaikan.
6. Tinjau ulang asumsi teknologi tiap kuartal.

**Tidak dikerjakan.** Melatih model besar sendiri, produk untuk konsumen umum, dan otomatisasi keputusan berisiko tinggi tanpa manusia.

### Tiga horizon untuk AI

Di dalam usaha: pakai AI untuk mempercepat pekerjaan sendiri, risikonya kecil asalkan data dijaga. Di layanan klien: tambahkan pada masalah yang sudah kamu pahami. Di produk baru: taruhan terbatas dengan gerbang seperti di Bab 7. Kerjakan dalam urutan itu. Cara menyiapkan diri terhadap beberapa kemungkinan masa depan dibahas di Bab 9.

### Peran pemimpin

Tugasmu bukan menjadi orang paling tahu soal model. Tugasmu memastikan tim menguji dengan jujur, data diperlakukan dengan benar, ada orang yang bertanggung jawab atas hasil, dan anggota tim punya kesempatan belajar. Kalau sebagian pekerjaan akan hilang, bicarakan lebih awal, dengan jalur peran baru yang nyata.

## 8.11 Menilai Tiap Kegiatan: Latihan Terbimbing

Strategi AI yang berguna turun sampai ke tingkat kegiatan. Ambil value chain dari Bab 3, lalu untuk tiap kegiatan tanyakan tiga hal: seberapa banyak bisa dibantu alat, seberapa mahal kalau salahnya lolos, dan apakah kegiatan itu sumber pembeda. Contoh fiktif Studio Kanvas. Penilaian ini dugaan tim yang harus diuji dengan alat terbaru.

| Kegiatan | Bisa dibantu alat | Akibat bila salah | Sumber pembeda | Sikap |
|---|---|---|---|---|
| Menulis kode rutin | Tinggi | Sedang | Tidak | Percepat, tetap ditinjau manusia |
| Menggali kebutuhan klien | Rendah sampai sedang | Tinggi | Ya | Perkuat dan latih |
| Menguji hasil | Sedang | Tinggi | Sebagian | Bantu dengan alat, tanggung jawab tetap manusia |
| Membuat draf konten | Tinggi | Sedang | Hanya bila bahannya asli | Percepat, fakta diperiksa |
| Mendampingi pengguna klien | Rendah | Sedang | Ya | Jadikan bagian paket |
| Menagih dan administrasi | Sedang sampai tinggi | Sedang | Tidak | Otomatiskan bertahap |

Aturan praktisnya:

- Bisa dibantu tinggi, akibat salah rendah, bukan pembeda: otomatiskan atau beli alatnya.
- Akibat salah tinggi: manusia memeriksa, dan ada orang yang bertanggung jawab.
- Sumber pembeda: jangan diserahkan penuh, karena di situlah tim harus terus belajar.

Hati-hati dengan satu efek samping. Kalau anggota baru tidak pernah lagi mengerjakan tugas dasar, dari mana mereka belajar menilai hasil alat? Sisakan latihan yang disengaja, misalnya tinjauan bersama atas kesalahan minggu itu.

### Mengukur sebelum percaya

Kesan "jadi jauh lebih cepat" sering keliru karena waktu memeriksa dan memperbaiki tidak dihitung. Catat dua sampai empat minggu. Contoh ilustrasi terpisah:

| Tahap per tugas | Tanpa alat (menit) | Dengan alat (menit) |
|---|---|---|
| Menyiapkan | 10 | 15 |
| Mengerjakan | 90 | 30 |
| Memeriksa | 15 | 35 |
| Memperbaiki setelah dikirim | 5 | 10 |
| **Total** | **120** | **90** |

Penghematan nyata 25%, bukan 67% seperti yang terlihat kalau hanya tahap mengerjakan yang diukur. Ukur juga mutu dan keluhan, bukan hanya menit.

### Sinyal untuk meninjau ulang

Karena bidang ini cepat berubah, tulis sinyal yang memicu tinjauan: klien menyebut mereka sudah bisa melakukannya sendiri, pesaing menurunkan harga secara mencolok, penyedia model mengubah harga atau syarat (cek yang terbaru), pemasok software besar mengumumkan fitur serupa, atau biaya per pelanggan naik dua bulan berturut-turut. Untuk tiap sinyal, tentukan satu orang yang memantau dan tanggal tinjau, seperti rencana respons di Bab 6.

## 8.12 Studi Kasus: Asisten Klinik Studio Kanvas (fiktif)

Studio Kanvas punya tiga klien klinik kecil yang memakai sistem pendaftaran buatan mereka. Raka mengusulkan "asisten AI" yang menjawab semua pertanyaan pasien lewat pesan, termasuk keluhan kesehatan, dijual Rp 750.000 per klinik per bulan (ilustrasi). Targetnya 100 klinik dalam setahun.

Sinta bertanya apa bedanya dengan chatbot umum. Bayu khawatir soal data pasien dan jawaban yang salah.

Mereka menguji usulan itu:

- **Berguna?** Wawancara menunjukkan keluhan terbesar staf adalah mengatur ulang jadwal dan mengingatkan pasien, bukan menjawab pertanyaan medis.
- **Boleh?** Keluhan kesehatan adalah data sensitif, dan saran medis otomatis berisiko serius. Ketentuan yang berlaku perlu diperiksa, cek aturan terbaru.
- **Bertahan?** Chatbot serba bisa mudah ditiru. Penjadwalan yang tersambung dengan sistem pendaftaran mereka lebih sulit diganti.
- **Ekonomi?** 100 klinik dengan tiga orang berarti dukungan yang tidak sanggup mereka layani.

Versi revisi: asisten hanya mengatur jadwal dan pengingat, terhubung ke sistem pendaftaran, dengan persetujuan pasien. Pertanyaan medis dialihkan ke petugas. Uji di tiga klinik selama tiga bulan, harga Rp 300.000 per bulan. Ukuran: berkurangnya pasien tidak datang, jam staf yang dihemat, jumlah salah jadwal, dan kesediaan lanjut membayar. Syarat berhenti: kurang dari dua klinik mau lanjut, atau terjadi kebocoran data.

Misalkan sebuah klinik punya 600 janji per bulan dengan 15% tidak datang, atau 90 janji. Kalau pengingat menurunkannya ke 10%, menjadi 60 janji, ada 30 janji terselamatkan. Jika tiap janji memberi CM Rp 50.000 bagi klinik, manfaatnya Rp 1.500.000 per bulan, lima kali harga langganan. Semua angka ini dugaan, dan uji tiga bulan dibuat justru untuk memeriksanya. Pembanding juga penting: sebagian penurunan mungkin bisa dicapai dengan pengingat biasa tanpa AI. Kalau begitu, jual pengingat biasa. Pelanggan membayar hasil, bukan label.

Pertanyaan diskusi: Di mana pertahanan versi revisi, dan seberapa kuat? Apa yang terjadi bila pemasok software klinik besar menambah fitur serupa? Mengapa mereka tidak mengejar 100 klinik dulu?

### Menulis hasil uji dengan jujur

Sebelum uji dimulai, tulis angka dasar dari tiap klinik: jumlah janji, persentase tidak datang, dan jam staf untuk mengatur jadwal. Tanpa angka dasar, penurunan apa pun bisa diklaim sebagai keberhasilan. Kalau memungkinkan, bandingkan sebagian pasien yang mendapat pengingat cara lama dengan yang mendapat pengingat baru pada periode yang sama, dengan persetujuan klinik dan sesuai aturan yang berlaku.

Ingat juga bahwa tiga klinik adalah sampel kecil. Hasilnya cukup untuk memutuskan apakah uji diteruskan, tetapi belum cukup untuk menjanjikan angka yang sama kepada klinik lain. Catat kejadian yang tidak diharapkan, seperti pesan terkirim ke nomor yang salah atau pasien yang merasa terganggu, lalu tentukan siapa yang menanganinya. Laporan yang memuat kegagalan lebih berguna bagi tim, dan lebih dipercaya klien, daripada laporan yang semuanya hijau.

## 8.13 Kesalahan Umum

- **Menyebut produk sebagai platform** padahal tidak ada efek jaringan.
- **Menghitung GMV sebagai pendapatan.**
- **Membangun aplikasi sebelum membuktikan transaksi secara manual.**
- **Mengabaikan multi-homing dan kebocoran.**
- **Menganggap data banyak berarti unggul.** Periksa keunikan, hak, mutu, dan putarannya.
- **Memakai data klien tanpa dasar yang jelas.**
- **Menjadikan "pakai AI" sebagai pembeda.** Kalau semua bisa memakainya, itu syarat ikut bermain.
- **Paket tanpa batas** dengan biaya yang mengikuti pemakaian.
- **Menganggap kemampuan teknologi hari ini tetap.** Tinjau berkala.

Satu kebiasaan menutup daftar ini: beri tanggal pada setiap penilaian tentang teknologi. Kalimat "alat belum sanggup melakukan ini" tanpa tanggal akan terus dipercaya lama setelah tidak benar. Dengan tanggal, siapa pun di tim tahu kapan klaim itu perlu diuji ulang, dan keputusan lama bisa ditinjau tanpa mencari siapa yang salah. Kebiasaan yang sama berlaku untuk harga layanan, syarat platform, dan aturan data: catat sumbernya, catat tanggalnya, lalu cek yang terbaru sebelum mengambil keputusan yang mahal atau menjanjikan sesuatu kepada klien.

## Rangkuman

- Platform menciptakan nilai lewat interaksi pengguna. Banyak pengguna saja belum berarti efek jaringan.
- Masalah ayam dan telur diatasi dengan mulai sempit, memberi manfaat tanpa jaringan, dan mencoba manual.
- Komisi platform harus dibayar oleh tambahan penjualan yang nyata.
- Saat kemampuan menjadi murah, nilai cenderung berpindah ke pemahaman masalah, keandalan, integrasi, distribusi, dan kepercayaan.
- Data menjadi keunggulan bila berguna, unik, boleh dipakai, berkualitas, dan terus memperbaiki produk.
- Produk di atas model pihak lain perlu pertahanan di luar model, margin yang tahan skenario, dan batas pemakaian.
- Untuk pabrik, mencatat pengetahuan ayahmu adalah langkah data yang paling bernilai.

## Glosarium

| Istilah | Arti |
|---|---|
| Pipeline | Usaha yang mengolah masukan lalu menjual hasil |
| Platform | Tempat dan aturan yang mempertemukan kelompok pengguna |
| Network effects | Nilai naik karena pengguna bertambah |
| Multi-homing | Memakai beberapa platform sekaligus |
| Disintermediation | Pengguna bertransaksi di luar perantara |
| Take rate | Bagian platform dari nilai transaksi |
| GMV | Total nilai transaksi di platform |
| SaaS | Software berlangganan lewat internet |
| Commoditization | Pembeda hilang sehingga harga dominan |
| Complement | Barang atau layanan yang dipakai bersama |
| Moat | Penghalang yang melindungi keuntungan |
| Data flywheel | Pemakaian menghasilkan data yang memperbaiki produk |
| Foundation model | Model besar serbaguna sebagai dasar banyak aplikasi |

## Soal Latihan

### Bagian A: Konsep

**A1.** Apa beda platform dengan SaaS biasa?

**A2.** Mengapa skala ekonomi bukan efek jaringan?

**A3.** Apa itu disintermediasi, dan bagaimana platform mengurangi alasannya tanpa memaksa?

**A4.** Sebutkan lima uji keunggulan data.

**A5.** Mengapa kecepatan dari AI yang dimiliki semua pesaing sulit menjadi laba tambahan yang bertahan?

**A6.** Apa beda manfaat dan penghalang dalam menilai pertahanan?

### Bagian B: Hitungan dan Penerapan

Semua angka ilustrasi terpisah.

**B1.** Platform: nilai transaksi rata-rata Rp 800.000, take rate 10%, biaya variabel per transaksi Rp 30.000, biaya tetap Rp 10.000.000 per bulan. Hitung CM per transaksi, titik impas, dan GMV pada titik impas.

**B2.** Produk dijual Rp 200.000 dengan biaya variabel Rp 120.000. Platform memotong 15%. Hitung CM langsung, CM lewat platform, dan tambahan volume yang diperlukan agar CM total sama.

**B3.** Layanan AI: langganan Rp 600.000, 500 dokumen, biaya model Rp 300 per dokumen, 4% diperiksa selama 3 menit dengan biaya Rp 1.000 per menit, biaya lain Rp 90.000. Hitung CM dan rasio CM. Ulangi untuk 1.000 dokumen.

**B4.** Berapa jumlah pasangan yang mungkin pada jaringan 20 dan 200 pengguna? Jelaskan mengapa angka itu bukan ukuran nilai.

**B5.** Pilih satu jenis data di usahamu (atau Pelita Jaya fiktif) dan jalankan lima uji. Sebutkan tindakan dari hasilnya.

### Bagian C: Kasus

**C1.** Jawab ketiga pertanyaan diskusi pada studi kasus "Asisten Klinik".

**C2. "Marketplace lilin."** Dina diajak temannya membuat marketplace khusus lilin se-Indonesia dengan komisi 12%. Modal dari laba pabrik. Analisis masalah ayam dan telur, multi-homing, kebocoran, ukuran pasar yang perlu diperiksa, dan konflik dengan usaha pabrik. Usulkan uji manual atau penolakan beralasan.

## Tugas Lapangan: Audit Pertahanan

Alokasikan dua minggu.

1. Untuk software company, daftar pekerjaan yang dijual setahun terakhir. Tandai: diganti, dipercepat, atau diperluas oleh AI. Coba sendiri tiga pekerjaan dengan alat terbaru, tanpa memakai data rahasia klien, dan catat tanggalnya.
2. Tanyai tiga klien: apa yang mereka coba lakukan sendiri, dan apa yang tetap ingin mereka serahkan kepadamu.
3. Isi lembar periksa pertahanan untuk satu produk atau layanan.
4. Untuk pabrik, buat daftar data: resep, batch, pesanan, supplier. Tandai mana yang sudah tertulis. Mulai catatan batch untuk satu produk selama dua minggu, bersama ayahmu.
5. Hitung porsi penjualan tiap platform atau saluran pihak ketiga, dan tulis rencana bila salah satunya berubah.
6. Tulis satu halaman: diagnosis, kebijakan, tiga tindakan, daftar tidak dikerjakan, dan tanggal tinjau ulang. Kirim kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Geoffrey G. Parker, Marshall W. Van Alstyne, dan Sangeet Paul Choudary, *Platform Revolution*. Dasar platform dan efek jaringan.
- Hamilton Helmer, *7 Powers*. Sumber pertahanan.
- Carl Shapiro dan Hal R. Varian, *Information Rules*. Ekonomi informasi, standar, dan biaya berpindah.
- Ajay Agrawal, Joshua Gans, dan Avi Goldfarb, *Prediction Machines*. AI sebagai turunnya biaya prediksi.
- Joel Spolsky, esai "Strategy Letter V" di blog *Joel on Software*. Tentang pelengkap yang menjadi komoditas.

Di bab berikutnya kita membahas cara mengambil keputusan ketika masa depan tidak bisa diperkirakan: skenario, real options, dan taruhan kecil.
