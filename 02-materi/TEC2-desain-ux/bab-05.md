# Bab 5. Prototipe: dari Sketsa ke Interaktif

> TEC2 Desain Produk dan Pengalaman Pengguna, bab 5. Bab 1 sampai 4 membantumu memahami masalah, mengenal pengguna, dan menata struktur serta alur. Bab ini tentang membuat rancangan yang bisa disentuh sebelum dibangun sungguhan. Menguji rancangan itu pada orang dibahas di bab 6, aksesibilitas di bab 7, dan pengalaman di luar layar di bab 8. Eksperimen untuk menguji apakah orang mau membayar sudah dibahas di ENT1 bab 7, sehingga tidak diulang di sini. Studio Kanvas, Pabrik Lilin Pelita Jaya, produk "Kanvas Pesanan", dan semua angka adalah contoh fiktif dan ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Merumuskan pertanyaan yang harus dijawab sebuah prototipe sebelum membuatnya.
2. Memilih tingkat ketelitian prototipe sesuai pertanyaan, risiko, dan waktu.
3. Membuat sketsa layar dan alur, termasuk beberapa alternatif, tanpa keahlian menggambar.
4. Menyusun prototipe kertas, wireframe, dan prototipe yang dapat diklik.
5. Mengisi prototipe dengan konten dan data yang realistis tanpa memakai data pribadi asli.
6. Menulis brief yang jelas ketika pembuatan prototipe didelegasikan.
7. Menilai prototipe orang lain dan memutuskan kapan berhenti memolesnya.

## Cara Belajar Bab Ini

Sediakan sekitar sembilan jam: tiga jam membaca, satu setengah jam soal latihan, dan sisanya untuk tugas lapangan. Siapkan kertas, pensil, spidol hitam tebal, kertas tempel kecil, dan gunting. Tidak diperlukan perangkat lunak desain untuk memahami bab ini. Bila kamu sudah terbiasa dengan salah satu alat desain, pakai saja, tetapi selesaikan versi kertasnya lebih dulu.

Kamu terbiasa mendelegasikan, dan bab ini memperhitungkan itu. Kamu tidak perlu menjadi perancang layar. Kamu perlu tahu apa yang diminta, apa yang harus ditolak, dan bagaimana menilai hasilnya. Meski begitu, gambar setidaknya sepuluh layar dengan tanganmu sendiri. Orang yang pernah mencoba merancang layar akan memberi arahan jauh lebih tajam daripada orang yang hanya memberi komentar.

## 5.1 Prototipe Menjawab Pertanyaan

Prototipe adalah tiruan sebagian dari rancangan, dibuat untuk dipelajari sebelum keputusan yang lebih mahal diambil. Kata "sebagian" penting. Prototipe tidak perlu lengkap, tidak perlu rapi, dan sering tidak perlu berfungsi. Ia cukup meniru bagian yang ingin kamu pelajari.

Di Studio Kanvas, Raka, Sinta, dan Bayu ingin membuat Kanvas Pesanan: aplikasi pencatatan pesanan untuk usaha kecil. Calon pengguna pertamanya Pabrik Lilin Pelita Jaya. Dina menerima pesanan lewat pesan singkat dan telepon, lalu mencatat di buku. Godaan bagi tim software adalah langsung menulis kode: basis data, halaman masuk, daftar pesanan, laporan. Tiga minggu kemudian mereka punya aplikasi yang berjalan, tetapi belum tahu apakah Dina bisa mencatat pesanan sambil memegang telepon di satu tangan.

### Tiga jenis pertanyaan

Sebelum membuat apa pun, tulis pertanyaannya. Umumnya pertanyaan prototipe jatuh ke salah satu dari tiga kelompok:

- **Konsep.** Apakah cara kerja yang diusulkan masuk akal bagi pengguna? Contoh: apakah Dina mau mencatat pesanan di ponsel saat menerima telepon, atau sesudahnya?
- **Alur dan pemahaman.** Apakah pengguna bisa menemukan jalan dan memahami istilah? Contoh: apakah ia tahu bedanya "Simpan sebagai draf" dan "Konfirmasi pesanan"?
- **Rasa dan kinerja.** Apakah bentuk, kecepatan, dan tampilan cukup baik? Contoh: apakah tombol warna lilin cukup besar untuk ditekan dengan jari yang kotor lilin?

Ada juga pertanyaan teknis, misalnya apakah aplikasi bisa bekerja tanpa sinyal. Itu dijawab dengan percobaan teknis oleh pengembang, bukan dengan prototipe tampilan. Jangan biarkan prototipe tampilan yang meyakinkan menutupi pertanyaan teknis yang belum dijawab.

### Menulis pertanyaan yang bisa dijawab

Pertanyaan "apakah desainnya bagus?" tidak bisa dijawab. Ubah menjadi pertanyaan yang menunjuk perilaku:

```
Buruk : Apakah layar pesanan sudah bagus?
Baik  : Bisakah Dina mencatat pesanan berisi dua jenis lilin
        dalam waktu kurang dari 90 detik tanpa bantuan?

Buruk : Apakah menunya jelas?
Baik  : Ke mana Pak Hasan menekan untuk melihat pesanan yang
        harus selesai minggu ini?
```

Angka 90 detik adalah ilustrasi. Di usahamu, ambil patokan dari cara lama: ukur berapa lama mencatat di buku, lalu tentukan apa yang harus diimbangi.

### Satu prototipe, sedikit pertanyaan

Prototipe yang mencoba menjawab sepuluh pertanyaan biasanya terlalu besar, terlalu lama, dan tidak menjawab satu pun dengan jelas. Batasi satu sampai tiga pertanyaan per putaran. Sisanya disimpan dalam daftar untuk putaran berikutnya.

## 5.2 Tingkat Ketelitian

Ketelitian (fidelity) adalah seberapa mirip prototipe dengan produk akhir. Orang sering membagi menjadi rendah, menengah, dan tinggi. Pembagian itu berguna, tetapi terlalu kasar, karena sebuah prototipe bisa teliti di satu hal dan kasar di hal lain.

### Empat dimensi

| Dimensi | Rendah | Tinggi |
| --- | --- | --- |
| Tampilan | Kotak dan tulisan tangan | Warna, huruf, ikon seperti produk |
| Interaksi | Kamu memindahkan kertas | Tombol benar-benar merespons |
| Konten | "Nama produk", "000" | Nama warna lilin, jumlah, tanggal masuk akal |
| Data | Satu contoh tetap | Berubah sesuai masukan pengguna |

Untuk menguji alur, tampilan boleh sangat kasar asalkan kontennya realistis. Untuk menguji apakah orang percaya pada halaman pembayaran, tampilan mungkin perlu lebih rapi. Untuk menguji apakah pencarian berguna, datanya harus cukup banyak dan beragam.

### Efek samping ketelitian tinggi

Semakin mirip produk jadi, semakin besar beberapa risiko:

- **Komentar bergeser.** Orang membahas warna tombol, bukan apakah tombol itu perlu ada.
- **Orang segan mengkritik.** Sesuatu yang tampak selesai terasa sudah diputuskan, dan penguji tidak ingin mengecewakan pembuatnya.
- **Pembuat terikat.** Setelah dua hari memoles, sulit membuang layar yang salah arah.
- **Pihak lain salah paham.** Keluarga atau klien menyangka aplikasinya sudah jadi dan bertanya kapan bisa dipakai besok.

Sebaliknya, ketelitian terlalu rendah juga bisa menyesatkan. Penguji mungkin tidak paham bahwa kotak bergaris adalah tombol, atau tidak bisa membayangkan bagaimana daftar panjang terasa saat digulir.

### Memilih dengan tiga pertanyaan

Untuk menentukan tingkat ketelitian, tanyakan:

1. Keputusan apa yang menunggu hasil prototipe ini?
2. Seberapa mahal bila keputusan itu salah?
3. Ketelitian terendah apa yang masih membuat pengguna bisa bereaksi jujur?

Gunakan tabel berikut sebagai titik awal, bukan aturan tetap.

| Situasi | Bentuk yang masuk akal | Alasan |
| --- | --- | --- |
| Belum yakin alurnya | Sketsa dan prototipe kertas | Cepat diubah, murah dibuang |
| Alur jelas, perlu uji pemahaman istilah | Wireframe yang bisa diklik | Teks dan urutan teruji |
| Uji kecepatan dan ketepatan ketuk di ponsel | Prototipe interaktif di ponsel asli | Ukuran dan jarak nyata |
| Uji kepercayaan atau minat membeli | Halaman rapi dengan isi nyata dan jujur | Tampilan memengaruhi kepercayaan |
| Uji kelayakan teknis | Potongan kode percobaan | Hanya kode yang bisa menjawab |

## 5.3 Sketsa: Berpikir dengan Tangan

Sketsa adalah cara tercepat melihat ide. Tujuannya bukan gambar yang indah. Tujuannya membuat pilihan terlihat sehingga bisa dibandingkan.

### Kosakata gambar yang cukup

Kamu hanya butuh beberapa bentuk:

```
+----------------+     [  Simpan  ]    = tombol
| judul layar    |     [__________]    = kolom isian
+----------------+     ( ) Ya ( ) Tidak = pilihan tunggal
| ~~~~~~~~~~~~   |     [x] Sudah bayar  = centang
| ~~~~~~~~       |     ▢ gambar/foto
| [  Simpan  ]   |     > = baris yang bisa dibuka
+----------------+
```

Garis bergelombang berarti teks yang belum penting. Tetapi teks yang penting, seperti label tombol dan judul, harus ditulis sungguhan.

### Banyak ide sebelum satu ide

Kesalahan yang paling sering adalah menggambar gagasan pertama, lalu memperbaikinya terus. Gagasan pertama biasanya meniru aplikasi yang sudah kamu kenal. Paksa dirimu membuat beberapa alternatif.

Satu latihan yang banyak dipakai dalam lokakarya desain: lipat kertas menjadi delapan kotak, lalu isi satu sketsa per kotak dalam delapan menit. Untuk layar "catat pesanan baru", alternatifnya bisa seperti ini:

1. Formulir satu halaman dengan semua kolom.
2. Langkah demi langkah: pelanggan, barang, tanggal.
3. Kisi tombol warna lilin yang ditekan untuk menambah jumlah.
4. Daftar "pesanan seperti minggu lalu" untuk pelanggan berulang.
5. Kolom teks bebas, lalu aplikasi mengusulkan rincian.
6. Rekaman suara yang disimpan untuk diketik nanti.
7. Foto halaman buku sebagai catatan, disertai tanggal jatuh tempo saja.
8. Lembar bersama sederhana tanpa aplikasi baru.

Beberapa ide buruk, dan itu wajar. Ide ketujuh dan kedelapan berguna karena mengingatkan tim bahwa solusi paling murah mungkin bukan aplikasi penuh. Ide kelima melibatkan AI dan menambah risiko salah baca yang perlu dipertimbangkan.

### Memilih dari alternatif

Jangan memilih berdasarkan siapa yang paling keras bicara. Tulis dua atau tiga kriteria dari riset, misalnya "bisa dipakai satu tangan", "kesalahan mudah dilihat sebelum disimpan", dan "tidak butuh sinyal". Beri tanda pada tiap sketsa. Sering hasilnya gabungan: kisi tombol warna dari ide ketiga dengan pilihan "ulangi pesanan lalu" dari ide keempat.

### Storyboard: layar di dalam kehidupan

Layar tidak dipakai di ruang hampa. Storyboard adalah rangkaian empat sampai enam gambar yang menunjukkan konteks pemakaian:

1. Telepon berbunyi saat Dina sedang menuang lilin.
2. Ia mengelap tangan dan mengangkat telepon.
3. Penelepon memesan "yang merah seperti biasa, tambah yang putih".
4. Dina membuka Kanvas Pesanan.
5. Ia menekan nama pelanggan, lalu "ulangi pesanan", lalu menambah putih.
6. Ia membacakan ulang pesanan sebelum menutup telepon.

Gambar kedua dan ketiga memunculkan hal yang tidak terlihat di wireframe: tangan kotor, suara bising, dan penelepon yang tidak sabar. Storyboard sederhana dengan orang berbentuk lidi sudah cukup.

## 5.4 Prototipe Kertas

Prototipe kertas adalah rangkaian layar di atas kertas yang "dijalankan" oleh manusia. Pengguna mengetuk kertas dengan jari, dan satu orang tim yang berperan sebagai "komputer" mengganti lembar atau menempelkan potongan.

### Bahan dan cara membuat

- Kertas seukuran layar ponsel, atau sedikit lebih besar agar mudah dibaca. Perbesaran dua kali wajar.
- Satu lembar per layar utama.
- Kertas tempel kecil untuk bagian yang berubah: pesan galat, menu turun, isi daftar.
- Potongan transparan atau kertas kosong untuk "kolom isian" yang boleh ditulisi pengguna.
- Nomor kecil di sudut tiap lembar agar "komputer" tidak tersesat.

Mulailah dari satu tugas, bukan seluruh aplikasi. Untuk tugas "catat pesanan dua warna dari pelanggan lama", Kanvas Pesanan cukup memerlukan: beranda, daftar pelanggan, layar pelanggan, layar pilih barang, ringkasan, dan layar "tersimpan". Enam lembar.

### Menjalankan

Bagi peran: satu orang memandu (memberi tugas dan mengajukan pertanyaan), satu menjadi komputer (hanya mengganti kertas, tidak menjelaskan), satu mencatat. Bila hanya berdua, pemandu merangkap pencatat.

Aturan terpenting untuk "komputer": diam. Bila pengguna mengetuk tempat yang tidak ada lembarnya, katakan "bagian itu belum dibuat, apa yang kamu harapkan muncul?" Jawaban itu sering lebih berharga daripada lembar yang sudah disiapkan.

### Kapan kertas tidak cukup

Kertas lemah untuk menguji ketepatan ketuk, kecepatan mengetik, animasi, notifikasi, dan perilaku saat sinyal putus. Ia juga sulit dipakai jarak jauh. Kalau pertanyaanmu menyangkut hal-hal itu, naikkan ketelitian.

## 5.5 Wireframe

Wireframe adalah gambar layar yang menunjukkan susunan dan isi tanpa gaya visual. Biasanya hitam, putih, dan abu-abu. Fungsinya membuat keputusan tentang apa yang ada di layar, urutannya, dan mana yang paling penting.

### Contoh layar ringkasan pesanan

```
+---------------------------------+
| < Kembali     Ringkasan         |
+---------------------------------+
| Toko Sumber Terang        Ubah  |
| Antar: Jumat, 14 Maret    Ubah  |
+---------------------------------+
| Lilin merah 20 cm      x 40     |
| Lilin putih 20 cm      x 24     |
|                        [+ Barang]|
+---------------------------------+
| Catatan: dus dipisah per warna  |
+---------------------------------+
| Total barang: 64 batang         |
|                                 |
| [     SIMPAN PESANAN         ]  |
|   Simpan sebagai draf           |
+---------------------------------+
```

Perhatikan keputusan yang tersembunyi di gambar itu. Tombol simpan paling menonjol, "draf" hanya teks. Tiap bagian bisa diubah dari ringkasan tanpa mundur beberapa langkah. Jumlah total ditampilkan agar bisa dibacakan ke penelepon. Harga tidak ada, karena dalam contoh ini daftar harga belum disepakati. Semua itu bisa ditantang sebelum satu baris kode ditulis.

### Prinsip susunan yang berguna

- **Satu tindakan utama per layar.** Bila semua tombol menonjol, tidak ada yang menonjol.
- **Urutan mengikuti percakapan atau pekerjaan nyata.** Kalau penelepon menyebut nama dulu, lalu barang, lalu tanggal, layar mengikuti urutan itu.
- **Yang sering dipakai paling mudah dijangkau.** Di ponsel, bagian bawah layar lebih mudah diraih ibu jari daripada sudut atas.
- **Kelompokkan yang berhubungan.** Jarak dan garis pemisah memberi tahu mana yang satu kesatuan.
- **Cegah kesalahan lebih dulu.** Pilihan warna berupa daftar lebih aman daripada ketik bebas.
- **Sediakan jalan keluar.** Pengguna harus bisa membatalkan atau memperbaiki tanpa hukuman.

### Keadaan layar yang sering dilupakan

Rancangan biasanya hanya menggambar keadaan ideal: daftar berisi lima pesanan rapi. Produk nyata punya keadaan lain:

| Keadaan | Contoh di Kanvas Pesanan | Yang perlu dirancang |
| --- | --- | --- |
| Kosong | Belum ada pesanan | Penjelasan dan tombol membuat yang pertama |
| Sedang memuat | Sinyal lambat | Tanda proses, bukan layar beku |
| Galat | Gagal menyimpan | Apa yang terjadi, apakah data aman, apa yang harus dilakukan |
| Penuh | 300 pelanggan | Pencarian dan urutan |
| Panjang | Nama toko sangat panjang | Pemotongan yang masih bisa dikenali |
| Tanpa izin | Karyawan tidak boleh melihat harga | Tampilan yang tidak membingungkan |

Minta keadaan-keadaan ini saat meninjau wireframe. Banyak pekerjaan ulang di tahap pembangunan berasal dari keadaan yang tidak pernah digambar.

### Teks adalah bagian desain

Label tombol, judul, pesan galat, dan petunjuk bukan isian belakangan. Tulis dengan bahasa yang dipakai pengguna. Bila di pabrik orang menyebut "kiriman", jangan memakai "pengiriman order". Bandingkan:

```
Buruk : Error 409: conflict
Baik  : Pesanan ini sudah diubah di ponsel lain.
        Lihat versi terbaru sebelum menyimpan.
```

## 5.6 Konten dan Data yang Realistis

Prototipe dengan "Lorem ipsum" dan "Pelanggan 1" menyembunyikan masalah. Nama asli bisa panjang, jumlah bisa ribuan, dan dua pelanggan bisa bernama mirip. Gunakan data tiruan yang menyerupai kenyataan:

| Jenis | Data tiruan yang baik | Yang dihindari |
| --- | --- | --- |
| Pelanggan | "Toko Sumber Terang", "Toko Sumber Jaya" | Nama pelanggan asli dan nomor teleponnya |
| Barang | Merah, putih, gading, dalam tiga ukuran | "Produk A" |
| Jumlah | 12, 40, 1.250 | Selalu 1 |
| Tanggal | Hari ini, lewat tempo, bulan depan | Semua tanggal sama |
| Catatan | "Dus jangan ditumpuk lebih dari tiga" | Kosong |

Sengaja sisipkan kasus sulit: dua toko bernama mirip, pesanan lewat tanggal, dan jumlah yang tidak bulat.

### Privasi

Jangan memasukkan data pelanggan asli ke prototipe, apalagi ke alat daring milik pihak lain. Nama, nomor telepon, alamat, dan riwayat beli adalah data pribadi. Meskipun usahamu kecil, pelanggan tidak pernah setuju datanya dipakai sebagai bahan contoh. Buat data tiruan. Bila perlu contoh pola nyata, ambil bentuknya (berapa barang per pesanan, seberapa sering berulang), bukan identitasnya. Aturan perlindungan data berubah, jadi cek ketentuan yang terbaru sebelum produk menyimpan data orang.

Resep takaran warna di pabrik juga tidak boleh ikut masuk prototipe yang dibagikan. Bila layar membutuhkan contoh, tulis "takaran contoh" dengan angka karangan yang jelas bukan resep.

## 5.7 Prototipe Interaktif

Prototipe interaktif (sering disebut prototipe yang dapat diklik) adalah rangkaian layar digital yang berpindah saat disentuh. Alat desain yang umum menyediakan cara menghubungkan tombol di satu layar ke layar lain. Sebagian besar juga bisa dibuka di ponsel. Pilih alat yang dikenal timmu, dan cek harga serta ketentuan penyimpanan datanya yang terbaru.

### Urutan membuat

1. Ambil alur dari bab 4 dan tandai jalur utama untuk tugas yang diuji.
2. Buat layar wireframe untuk jalur itu.
3. Hubungkan tombol-tombol.
4. Tambahkan satu atau dua jalan salah yang paling mungkin, dengan layar yang membolehkan kembali.
5. Tambahkan keadaan galat yang relevan dengan pertanyaan.
6. Buka di perangkat sasaran dan jalankan sendiri dari awal sampai akhir.
7. Minta seseorang di tim yang tidak ikut membuat mencoba selama lima menit untuk menemukan jalan buntu.

### Jalur bahagia dan jalur lain

Jalur bahagia (happy path) adalah urutan ketika semua berjalan lancar. Prototipe yang hanya punya jalur ini membuat penguji terpaksa benar: setiap ketukan yang salah tidak menghasilkan apa-apa, lalu mereka mencoba tempat lain sampai ketemu. Kamu tidak belajar apa pun tentang pemulihan dari kesalahan. Tidak perlu semua cabang dibuat. Cukup cabang yang paling mungkin dan paling merugikan.

### Jumlah layar dan sambungan

Perkirakan pekerjaan sebelum mulai. Contoh ilustrasi:

```
Jalur utama              6 layar x 40 menit   = 240 menit
Layar salah dan galat    4 layar x 20 menit   =  80 menit
Menyambung dan mencoba                          90 menit
Total                                          410 menit, sekitar 6,8 jam
```

Kalau hasil perkiraan jauh di atas waktu yang tersedia, kurangi tugas yang diuji, bukan kurangi mutu teks atau keadaan galat yang menjadi inti pertanyaan.

## 5.8 Teknik Lain: Manusia di Balik Layar

Ada saat ketika membuat fungsi sungguhan terlalu mahal, padahal reaksinya perlu dipelajari.

### Wizard of Oz

Pengguna melihat antarmuka yang tampak bekerja, tetapi di belakangnya manusia yang mengerjakan. Contoh: Kanvas Pesanan menawarkan "tempel pesan pelanggan, aplikasi membuat rincian pesanan". Sebelum membangun pemrosesan otomatisnya, Bayu membaca pesan yang ditempel dan mengetik rinciannya, yang muncul di ponsel Dina beberapa detik kemudian.

Dari sini tim belajar apakah Dina memeriksa hasil sebelum menyimpan, jenis pesan apa yang sering masuk, dan berapa lama jeda yang masih diterima. Semua itu tanpa membangun apa pun yang rumit.

### Etika teknik ini

Teknik ini menyembunyikan cara kerja untuk sementara, jadi batasnya harus jelas:

- Jangan mengumpulkan data pribadi dengan dalih diproses mesin padahal dibaca orang, tanpa persetujuan.
- Beri tahu peserta sebelumnya bahwa ini versi percobaan dan sebagian prosesnya mungkin dibantu orang.
- Sesudah sesi, jelaskan apa yang sebenarnya terjadi.
- Jangan pakai untuk menjual atau menarik uang atas kemampuan yang belum ada.

### Concierge dan video

Pada pendekatan concierge, kamu mengerjakan layanannya secara terang-terangan dengan tangan untuk satu pelanggan, misalnya Raka merapikan daftar pesanan Dina setiap sore. Video atau animasi pendek yang menunjukkan cara kerja yang diusulkan juga bisa menjadi prototipe konsep. Keduanya berkaitan erat dengan eksperimen di ENT1 bab 7. Bedanya di sini fokusnya pengalaman dan cara kerja, bukan bukti kemauan membayar.

### Prototipe berbasis kode

Kadang pengembang lebih cepat membuat halaman sederhana daripada menggambar di alat desain. Itu boleh, asalkan disepakati sejak awal bahwa kodenya akan dibuang atau ditinjau ulang. Kode percobaan yang diam-diam menjadi produk membawa jalan pintas soal keamanan, pencadangan, dan penanganan galat.

### Prototipe untuk fitur AI

Fitur AI punya ciri yang tidak muncul di layar statis: hasilnya tidak selalu sama dan kadang salah dengan nada yakin. Prototipe harus menunjukkan itu. Siapkan beberapa contoh hasil, termasuk yang keliru secara halus, misalnya "merah 40" terbaca "merah 4". Pelajari apakah pengguna menyadarinya. Rancang tindakan pemeriksaan, seperti menampilkan pesan asli di samping hasil, menandai bagian yang ragu, dan meminta konfirmasi sebelum pesanan disimpan.

## 5.9 Mendelegasikan Prototipe

Delegasi yang buruk berbunyi: "Tolong buatkan desain aplikasi pesanan, yang modern." Hasilnya tampilan indah yang menjawab pertanyaan entah apa. Tulis brief satu halaman.

### Isi brief prototipe

| Bagian | Contoh Kanvas Pesanan |
| --- | --- |
| Pertanyaan | Bisakah pencatat pesanan mengulang pesanan pelanggan lama dan menambah satu barang tanpa bantuan? |
| Pengguna | Pencatat pesanan di usaha kecil, ponsel, sering terganggu; lihat persona bab 3 |
| Tugas yang harus bisa dijalankan | Ulangi pesanan Toko Sumber Terang, tambah 24 putih, antar Jumat |
| Ketelitian | Abu-abu, teks sungguhan, bisa diklik |
| Keadaan wajib | Daftar pelanggan kosong, gagal menyimpan |
| Di luar lingkup | Laporan, pembayaran, stok |
| Data | Tiruan saja, tanpa data asli |
| Batas waktu | Delapan jam kerja |
| Hasil | Tautan atau berkas, plus daftar asumsi yang diambil pembuat |

Bagian "di luar lingkup" dan "daftar asumsi" sering yang paling berguna. Yang pertama mencegah pekerjaan melebar. Yang kedua membuat keputusan diam-diam menjadi terlihat.

### Titik periksa

Minta tiga titik periksa: sketsa (setelah sekitar seperlima waktu), wireframe jalur utama (sekitar setengah), dan prototipe tersambung (menjelang selesai). Memeriksa sejak sketsa mencegah seluruh waktu habis pada arah yang salah.

### Menerima hasil

Hasil delegasi diperiksa terhadap brief, bukan terhadap kesan pertama. Lakukan dalam urutan ini:

1. **Jalankan tugasnya sendiri** di perangkat sasaran, dari awal sampai akhir, tanpa dipandu pembuatnya. Kalau kamu perlu bertanya, pengguna juga akan perlu.
2. **Coba salah dengan sengaja.** Kosongkan kolom wajib, ketik jumlah nol atau sangat besar, tekan kembali di tengah jalan.
3. **Cocokkan keadaan wajib** yang diminta. Bila keadaan galat hanya disebut di catatan tetapi tidak digambar, itu belum selesai.
4. **Baca daftar asumsi.** Tandai mana yang kamu setujui, mana yang salah, dan mana yang harus ditanyakan kepada pengguna.
5. **Periksa data contoh.** Pastikan tidak ada nama, nomor, atau takaran asli.

Sampaikan hasil pemeriksaan sebagai daftar yang dipisah dua: "belum sesuai brief" (harus dikerjakan) dan "ide baru" (perlu diputuskan, karena mengubah lingkup). Memisahkannya adil bagi pembuat dan mencegah pekerjaan yang tidak pernah selesai.

Bila hasilnya meleset jauh, periksa brief-mu sebelum menyalahkan pelaksana. Brief yang tidak menyebut pengguna atau tugas membuat pembuat mengisi sendiri kekosongan itu. Alat pembuat desain berbasis AI juga bisa diberi brief yang sama. Perlakukan hasilnya sebagai draf yang harus diperiksa dengan daftar di atas: tampilannya bisa meyakinkan sementara alurnya buntu, istilahnya generik, atau keadaan galatnya tidak ada.

## 5.10 Menilai Prototipe

Kritik desain yang berguna menunjuk tujuan, bukan selera. Format yang bisa dipakai:

```
Yang saya lihat  : ...
Dampaknya pada tugas pengguna : ...
Dasarnya        : (temuan riset, persona, prinsip)
Usul atau pertanyaan : ...
```

Contoh: "Tombol Simpan dan Hapus bersebelahan dengan ukuran sama. Pencatat yang terburu-buru bisa menghapus pesanan. Riset menunjukkan pencatatan sering terputus. Usul: pindahkan Hapus ke menu dan minta konfirmasi."

Bandingkan dengan "Saya kurang suka warnanya", yang tidak memberi arah.

### Daftar periksa singkat

- Apakah tindakan utama tiap layar jelas dalam beberapa detik?
- Apakah pengguna tahu di mana ia berada dan bisa kembali?
- Apakah istilahnya milik pengguna, bukan istilah tim?
- Apakah akibat sebuah tindakan bisa diketahui sebelum dilakukan?
- Apakah kesalahan bisa diperbaiki?
- Apakah keadaan kosong, galat, dan lambat ada?
- Apakah teks cukup besar dan kontras? (Rinciannya di bab 7.)

Penilaian oleh tim bukan pengganti pengujian dengan pengguna. Ia menyaring masalah yang jelas agar waktu pengguna tidak terbuang untuk hal yang bisa kamu temukan sendiri.

## 5.11 Iterasi, Versi, dan Kapan Berhenti

Prototipe hidup dalam putaran: buat, coba, catat, ubah. Simpan catatan singkat tiap putaran:

| Versi | Perubahan | Alasan | Masih ragu |
| --- | --- | --- | --- |
| 1 | Dua versi kertas: formulir panjang dan langkah demi langkah | Membandingkan urutan mencatat | Belum ada yang pas |
| 2 | Satu layar ringkasan yang bisa diisi dalam urutan apa pun | Formulir membuat hilang posisi, langkah membuat macet | Apakah istilah dan tombol dipahami |
| 3 | Tombol draf dihapus, isian tersimpan otomatis | Draf disangka sudah tersimpan | Apakah bisa dipakai satu tangan |

Catatan ini mencegah tim memutar balik ke ide yang sudah ditolak karena lupa alasannya.

### Tanda boleh berhenti

- Pertanyaan yang ditulis di awal sudah terjawab cukup untuk mengambil keputusan.
- Putaran terakhir hanya menghasilkan komentar kosmetik.
- Pertanyaan berikutnya tidak bisa dijawab prototipe, misalnya perilaku selama sebulan.
- Anggaran waktu habis. Tulis yang belum terjawab, lalu putuskan dengan sadar.

### Memperkirakan nilai prototipe

Prototipe ada biayanya, dan manfaatnya berupa pekerjaan ulang yang dihindari. Hitungan kasar ilustrasi:

```
Biaya prototipe dan uji        = 24 jam
Peluang rancangan punya cacat besar bila tanpa uji = 50%
Peluang cacat itu ditemukan oleh prototipe          = 80%
Pekerjaan ulang bila cacat ditemukan setelah dibangun = 80 jam
Perbaikan bila ditemukan di prototipe                 =  6 jam

Penghematan yang diharapkan = 50% x 80% x (80 - 6) = 29,6 jam
Manfaat bersih              = 29,6 - 24           =  5,6 jam
```

Semua angka peluang di sini tebakan, jadi hasilnya hanya alat berpikir. Cobalah mengubah peluang cacat menjadi 30%: penghematan menjadi 17,8 jam, lebih kecil daripada biaya. Untuk fitur yang sangat sederhana dan mudah diubah, membangun langsung bisa lebih murah. Untuk fitur yang menyentuh data, uang, atau kebiasaan kerja banyak orang, prototipe hampir selalu lebih layak. Titik impas peluang cacat dalam contoh:

```
24 = p x 80% x 74
p  = 24 / 59,2 = 40,5%
```

## 5.12 Dari Prototipe ke Pembangunan

Prototipe yang disetujui belum menjadi spesifikasi. Sebelum diserahkan ke pembangunan, lengkapi:

- Alur utama dan cabang penting, dengan gambar layar.
- Aturan yang tidak terlihat: batas jumlah, siapa boleh mengubah apa, apa yang terjadi bila dua orang mengedit sekaligus.
- Keadaan kosong, memuat, galat, dan berhasil.
- Teks final untuk label dan pesan.
- Kriteria terima yang bisa diperiksa. Penyusunan requirement dibahas di TEC1.
- Daftar asumsi yang belum diuji.

Pengembang harus ikut sejak tahap wireframe. Mereka sering tahu bahwa satu perubahan kecil pada alur membuat pekerjaan jauh lebih ringan.

## 5.13 Contoh Utuh: Tiga Putaran Kanvas Pesanan

Bagian ini merangkai teknik di atas menjadi satu cerita. Semua kejadian fiktif.

### Putaran 1: kertas, satu sore

Pertanyaan: apakah pencatat pesanan mau mencatat saat menerima telepon, dan urutan apa yang cocok? Tim membuat dua versi kertas dari alur yang sama. Versi A berupa satu formulir panjang: nama pelanggan, barang, jumlah, tanggal, catatan. Versi B berupa langkah: pilih pelanggan, pilih barang, tanggal, ringkasan.

Raka berperan sebagai penelepon dan sengaja berbicara tidak berurutan: tanggal disebut di awal, warna kedua disebut terakhir, lalu ia mengubah jumlah. Dina memakai kedua versi bergantian.

Yang terlihat: pada versi A, Dina bisa mengisi bagian mana saja sesuai urutan bicara penelepon, tetapi sering kehilangan posisi ketika lembarnya digulir (dalam simulasi, lembar digeser ke atas). Pada versi B ia tertib, tetapi macet ketika tanggal disebut lebih dulu dan langkahnya belum sampai ke sana. Keputusan: satu layar ringkasan yang bagian-bagiannya bisa diketuk dalam urutan apa pun. Ini bentuk ketiga yang tidak ada di sketsa awal.

Perhatikan bahwa tim tidak memilih "pemenang". Mereka mengambil hal yang bekerja dari tiap versi dan memahami mengapa. Membandingkan dua versi membuat pengguna lebih mudah mengkritik, karena menolak satu versi tidak terasa menolak seluruh pekerjaan tim.

### Putaran 2: wireframe yang bisa diklik

Pertanyaan: apakah istilah dan tombol dipahami? Tim menyambung tujuh layar dan memakai data tiruan yang sengaja sulit: dua toko bernama mirip, satu pesanan lewat tanggal, dan jumlah 1.250.

Bayu mencoba dulu dan menemukan jalan buntu: dari layar pilih barang tidak ada cara kembali tanpa kehilangan isian. Itu diperbaiki sebelum pengguna mana pun melihatnya. Ketika Dina mencoba, ia menyangka "Simpan sebagai draf" sama dengan menyimpan pesanan. Tim tidak langsung mengganti warna. Mereka bertanya lebih dulu apakah draf diperlukan sama sekali. Jawabannya: hanya bila telepon terputus. Keputusan: isian disimpan otomatis bila terputus, tombol draf dihapus. Menghapus fitur sering merupakan perbaikan terbaik yang dihasilkan prototipe.

### Putaran 3: di ponsel, di pabrik

Pertanyaan: apakah bisa dipakai dengan satu tangan di tempat kerja? Prototipe dibuka di ponsel yang biasa dipakai Dina. Di meja kerja, dengan cahaya seadanya dan tangan yang baru dilap, tombol tambah jumlah yang kecil terlalu sering meleset. Teks abu-abu muda sulit dibaca dekat jendela. Keputusan: tombol diperbesar dan diberi jarak, teks digelapkan, jumlah bisa diketik langsung.

Catatan putaran ketiga tidak bisa didapat dari meja kantor tim. Konteks adalah bagian dari prototipe.

### Yang sengaja tidak dijawab

Setelah tiga putaran, tim menulis daftar pertanyaan terbuka: apakah pencatatan ini akan bertahan setelah minggu kedua, apa yang terjadi bila dua ponsel dipakai bersamaan, dan apakah ada yang mau membayar. Tidak satu pun bisa dijawab prototipe. Yang pertama butuh pemakaian nyata, yang kedua percobaan teknis, yang ketiga eksperimen ala ENT1.

## 5.14 Prototipe di Luar Aplikasi

Cara berpikir yang sama berlaku untuk hal yang bukan layar.

### Lembar kerja dan formulir kertas

Bila masalahnya pesanan sering salah di tahap produksi, prototipe paling murah mungkin lembar pesanan kertas baru yang dipakai tiga hari. Pertanyaannya: apakah karyawan produksi bisa membaca warna, jumlah, dan tanggal tanpa bertanya? Cetak beberapa versi, pakai di satu hari kerja, lalu kumpulkan coretan. Jangan menguji perubahan pada takaran atau proses lilin dengan cara ini tanpa persetujuan orang yang memegang proses; itu menyangkut mutu dan keselamatan.

### Pesan dan notifikasi

Sebelum membangun notifikasi otomatis, tulis teksnya dan kirim secara manual kepada satu orang yang sudah setuju. Apakah ia paham apa yang harus dilakukan? Apakah jumlah pesan terasa mengganggu? Ini murah dan sering mengubah rancangan.

### Konten dan media

Untuk usaha media, prototipe bisa berupa draf satu edisi buletin, kerangka video berupa storyboard, atau halaman depan dengan judul dan cuplikan nyata. Pertanyaannya sama: apakah orang tahu apa yang ditawarkan, dan apa yang mereka lakukan berikutnya? Tandai konten buatan AI sesuai kebijakanmu dan periksa faktanya sebelum dilihat orang di luar tim. Draf yang berisi klaim keliru tetap bisa tersebar.

### Kemasan dan alur serah terima

Dus lilin suvenir bisa diprototipe dengan karton bekas: apakah warna mudah dikenali tanpa membuka, apakah dus bisa ditumpuk, apakah label terbaca saat bongkar muat. Pengalaman di luar layar dibahas lebih jauh di bab 8.

## 5.15 Menunjukkan Prototipe kepada Keluarga, Tim, dan Klien

Prototipe juga alat percakapan dengan orang yang memutuskan anggaran atau akan terdampak. Cara menunjukkannya menentukan komentar yang kamu dapat.

### Sebutkan statusnya

Buka dengan tiga kalimat: ini apa, apa yang belum ada, dan komentar apa yang dicari. Misalnya: "Ini gambar percobaan, belum bisa menyimpan data. Belum ada laporan dan pembayaran. Saya butuh pendapat tentang urutan mencatat, bukan warnanya." Tulis tanda "percobaan" di layar agar tangkapan layar tidak disangka produk jadi.

### Pisahkan dua jenis sesi

Sesi **mengamati** (pengguna mengerjakan tugas, kamu diam) berbeda dari sesi **meninjau** (pemangku kepentingan memberi masukan soal arah, anggaran, atau risiko). Jangan digabung. Orang yang merasa berwenang cenderung mengambil alih ponsel dan menjelaskan kepada pengguna bagaimana seharusnya.

### Menampung masukan tanpa menuruti semuanya

Tulis tiap masukan, lalu golongkan: temuan dari tugas, batasan nyata (misalnya cara penagihan yang sudah berlaku), pendapat, atau ide untuk nanti. Jawab dengan jujur apa yang diubah dan apa yang tidak, disertai alasan. Pak Hasan meminta layar "stok semua warna" di beranda. Alih-alih menolak atau langsung menambah, Dina bertanya keputusan apa yang ingin diambil ayahnya dari layar itu. Jawabannya, ayahnya ingin tahu pesanan mana yang bahannya kurang. Kebutuhan itu berbeda dari daftar stok, dan masuk daftar riset berikutnya.

### Saat pendapat bertabrakan

Kalau dua orang berbeda pendapat tentang hal yang bisa diamati, jangan berdebat lebih lama. Buat dua versi sederhana dan lihat apa yang dilakukan pengguna. Kalau yang diperdebatkan adalah nilai atau prioritas usaha, prototipe tidak akan memutuskannya; itu keputusan pemilik.

## 5.16 Studi Kasus

### Kasus 1: Prototipe cantik yang menjawab pertanyaan salah

Sinta menghabiskan empat hari membuat prototipe Kanvas Pesanan dengan warna, ikon, dan animasi. Ketika ditunjukkan kepada Pak Hasan, komentarnya: "Bagus. Kapan jadi?" Dina memuji ikon lilinnya. Tidak ada yang mencoba mencatat pesanan, karena sesinya berupa presentasi.

Masalahnya tiga. Pertanyaan tidak pernah ditulis. Ketelitian visual jauh di atas kebutuhan tahap itu. Sesi dirancang untuk memamerkan, bukan untuk mengamati. Perbaikannya: kembali ke abu-abu, tulis tugas "catat pesanan dari telepon ini", bacakan pesanan seperti penelepon, lalu diam dan amati Dina. Tim menyampaikan terang-terangan kepada Pak Hasan bahwa ini gambar percobaan, belum aplikasi, sehingga tidak muncul janji tanggal yang tidak pernah mereka buat.

### Kasus 2: Kertas yang menyelamatkan dua minggu

Bayu yakin Kanvas Pesanan perlu modul stok bahan sejak awal. Raka meminta ia membuat enam lembar kertas dulu. Saat "menjalankan" lembar-lembar itu, Dina mengatakan bahan warna tidak ditakar olehnya, melainkan oleh ayahnya, dan ia tidak akan mengisi stok yang tidak ia pegang.

Temuan itu tidak membuktikan stok tidak berguna bagi usaha mana pun. Ia menunjukkan bahwa di usaha ini pencatat pesanan bukan orang yang mengelola stok, sehingga modulnya butuh pengguna, waktu, dan alur lain. Tim menundanya dan menambah pertanyaan ke daftar riset: siapa yang mengetahui stok, kapan, dan bagaimana. Biaya yang dikeluarkan: satu sore.

### Kasus 3: Wizard of Oz yang hampir kebablasan

Untuk menguji "tempel pesan, jadi pesanan", tim menawarkan fitur itu ke tiga usaha kecil. Bayu membaca pesan di belakang layar. Hasilnya cepat dan akurat, dan salah satu pemilik usaha bertanya apakah bisa berlangganan bulan ini.

Ada dua hal yang harus diluruskan. Pertama, pemilik itu belum tahu bahwa seorang manusia membaca pesan pelanggannya. Itu harus diberitahukan sekarang, dengan penjelasan data apa yang dilihat, disimpan, dan dihapus. Kedua, menerima langganan berarti menjual kemampuan yang belum ada. Pilihan yang jujur: menyatakan bahwa fitur otomatis belum dibuat, menawarkan layanan yang memang dikerjakan orang dengan harga dan batas yang terbuka bila sanggup, atau mencatat minatnya saja.

## 5.17 Kesalahan Umum

1. **Membuat prototipe tanpa pertanyaan.** Hasilnya pameran, bukan pembelajaran.
2. **Langsung ke ketelitian tinggi.** Waktu habis untuk hal yang akan berubah.
3. **Hanya satu alternatif.** Kamu memoles gagasan pertama, bukan gagasan terbaik.
4. **Hanya jalur bahagia.** Kesalahan dan pemulihan tidak pernah teruji.
5. **Konten palsu yang rapi.** Nama panjang, jumlah besar, dan daftar kosong baru muncul setelah dibangun.
6. **Menjelaskan saat pengguna mencoba.** Kamu menguji penjelasanmu, bukan rancangannya.
7. **Menganggap pujian sebagai bukti.** Orang sopan memuji apa saja.
8. **Memakai data pelanggan asli.** Kebocoran dan pelanggaran kepercayaan tidak sebanding dengan realisme.
9. **Kode percobaan menjadi produk.** Jalan pintas ikut terbawa.
10. **Terikat pada prototipe sendiri.** Kalau sulit dibuang, ketelitiannya mungkin terlalu tinggi.

## Rangkuman

Prototipe adalah tiruan sebagian dari rancangan untuk menjawab pertanyaan sebelum keputusan mahal diambil. Mulai dari pertanyaan yang menunjuk perilaku, lalu pilih ketelitian terendah yang masih memancing reaksi jujur. Ketelitian punya empat dimensi: tampilan, interaksi, konten, dan data. Sketsa dan storyboard membuat alternatif terlihat; prototipe kertas menguji alur dengan sangat murah; wireframe memaksa keputusan tentang isi, urutan, teks, dan keadaan layar; prototipe interaktif menguji ketukan dan navigasi di perangkat nyata. Teknik Wizard of Oz dan concierge meniru fungsi dengan tenaga manusia, dengan syarat jujur dan menjaga privasi. Delegasi yang baik memakai brief satu halaman dengan pertanyaan, tugas, batas lingkup, dan titik periksa. Kritik yang berguna menghubungkan pengamatan dengan dampak pada tugas. Berhenti ketika pertanyaan sudah terjawab atau prototipe tidak lagi bisa menjawab pertanyaan berikutnya.

## Glosarium

- **Prototipe:** tiruan sebagian rancangan untuk dipelajari.
- **Ketelitian (fidelity):** tingkat kemiripan prototipe dengan produk akhir.
- **Sketsa:** gambar cepat untuk membandingkan gagasan.
- **Storyboard:** rangkaian gambar yang menunjukkan konteks pemakaian.
- **Prototipe kertas:** layar di kertas yang dijalankan oleh manusia.
- **Wireframe:** gambar susunan dan isi layar tanpa gaya visual.
- **Prototipe interaktif:** layar digital yang berpindah saat disentuh.
- **Jalur bahagia:** urutan langkah ketika semua berjalan lancar.
- **Keadaan layar:** kondisi seperti kosong, memuat, galat, dan penuh.
- **Wizard of Oz:** antarmuka tampak otomatis tetapi dikerjakan manusia di belakangnya.
- **Concierge:** layanan dikerjakan tangan secara terang-terangan untuk sedikit pelanggan.
- **Kritik desain:** penilaian terstruktur terhadap rancangan berdasarkan tujuan pengguna.
- **Brief:** dokumen ringkas berisi tujuan, batas, dan hasil yang diminta.

## Soal Latihan

### A. Konsep

1. Mengapa pertanyaan harus ditulis sebelum prototipe dibuat? Beri satu contoh pertanyaan buruk dan perbaikannya.
2. Jelaskan empat dimensi ketelitian. Beri contoh prototipe yang teliti di satu dimensi tetapi kasar di dimensi lain, dan jelaskan mengapa itu tepat.
3. Apa risiko memakai prototipe dengan tampilan sangat rapi pada tahap awal?
4. Mengapa prototipe yang hanya memiliki jalur bahagia memberi gambaran yang keliru?
5. Sebutkan batas etika yang harus dijaga pada teknik Wizard of Oz.

### B. Hitungan dan Penerapan

6. Sebuah prototipe interaktif terdiri dari 8 layar jalur utama (masing-masing 35 menit), 5 layar galat dan salah jalan (masing-masing 18 menit), dan 100 menit untuk menyambung dan mencoba. Hitung total dalam jam. Bila tersedia 6 jam, apa yang kamu pangkas dan mengapa?
7. Biaya prototipe dan uji 30 jam. Peluang rancangan punya cacat besar 40%, peluang cacat ditemukan 75%, pekerjaan ulang setelah dibangun 100 jam, perbaikan pada tahap prototipe 8 jam. Hitung penghematan yang diharapkan, manfaat bersih, dan peluang cacat impas.
8. Pada uji Wizard of Oz, satu orang perlu rata-rata 45 detik untuk mengetik rincian dari satu pesan. Sesi berlangsung 2 jam dengan 90 pesan masuk merata. Berapa persen waktu orang itu terpakai? Apa yang terjadi pada jeda tunggu bila pesan datang bergerombol, dan apa tindakanmu?
9. Buat wireframe teks (seperti contoh di 5.5) untuk layar "daftar pesanan minggu ini". Sertakan paling sedikit satu keadaan kosong dan satu keadaan galat, masing-masing dengan teksnya.
10. Tulis brief prototipe satu halaman untuk tugas "menandai pesanan sudah dikirim", mengikuti bagian-bagian pada 5.9.

### C. Kasus

11. Raka ingin menunjukkan prototipe berwarna penuh kepada calon pelanggan minggu depan untuk "meyakinkan mereka membeli". Aplikasinya belum dibangun. Apa saranmu tentang bentuk, penyampaian, dan batas janji?
12. Seorang pengembang menulis halaman percobaan dalam dua hari. Dina menyukainya dan mulai memasukkan nomor telepon serta alamat pelanggan asli. Halaman itu belum punya kata sandi maupun cadangan. Apa yang harus dilakukan hari ini dan minggu ini?

## Tugas Lapangan: Dari Delapan Sketsa ke Prototipe yang Diklik

Pilih satu tugas nyata di usahamu, misalnya mencatat pesanan, mencatat pembelian bahan, atau menjadwalkan unggahan konten. Kerjakan selama empat sampai lima jam:

1. Tulis maksimal dua pertanyaan yang akan dijawab prototipe.
2. Amati atau minta orang yang mengerjakannya menceritakan cara lama. Minta izinnya, dan jangan menyalin data pribadi pelanggan.
3. Buat delapan sketsa alternatif dalam delapan menit, lalu pilih dengan tiga kriteria tertulis.
4. Buat storyboard empat sampai enam gambar.
5. Buat prototipe kertas atau wireframe jalur utama beserta dua keadaan lain.
6. Jalankan sendiri dan minta satu orang lain mencoba lima menit. Catat titik bingungnya tanpa menjelaskan.
7. Ubah satu hal, lalu tulis catatan versi.

Simpan hasilnya. Prototipe ini akan diuji dengan cara yang lebih teratur pada tugas bab 6.

## Bacaan Lanjutan

- Bill Buxton, *Sketching User Experiences*. Mengapa sketsa adalah cara berpikir, bukan hiasan.
- Carolyn Snyder, *Paper Prototyping*. Panduan rinci membuat dan menjalankan prototipe kertas.
- Todd Zaki Warfel, *Prototyping: A Practitioner's Guide*. Perbandingan metode dan alat.
- Jake Knapp bersama John Zeratsky dan Braden Kowitz, *Sprint*. Cara membuat dan menguji prototipe dalam lima hari.
- Don Norman, *The Design of Everyday Things*. Dasar mengapa orang salah memakai rancangan.
