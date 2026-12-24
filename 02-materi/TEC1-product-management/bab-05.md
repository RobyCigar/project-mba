# Bab 5. Roadmap Berbasis Outcome

> TEC1 Product Management, bab 5. Visi dan strategi produk dibahas di bab 3, cara memilih di antara banyak kandidat (RICE, Kano, trade-off) di bab 4. Bab ini menjawab pertanyaan berikutnya: setelah tahu apa yang penting, bagaimana menyusunnya sepanjang waktu tanpa menjanjikan hal yang belum bisa dipastikan. Penulisan requirement ada di bab 6, peluncuran di bab 7, dan metrik produk secara mendalam di bab 8. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan roadmap dari daftar fitur, rencana proyek, dan backlog.
2. Membedakan output, outcome, dan dampak, lalu menulis outcome yang bisa diperiksa.
3. Menyusun roadmap dengan format sekarang, berikutnya, dan nanti.
4. Menghubungkan outcome dengan masalah pengguna dan taruhan solusi.
5. Menghitung kapasitas nyata tim kecil sebelum menjanjikan apa pun.
6. Memutuskan kapan sebuah tanggal layak dijanjikan dan bagaimana menyampaikannya.
7. Menyesuaikan penyampaian roadmap untuk audiens yang berbeda tanpa mengubah isinya.
8. Meninjau dan mengubah roadmap secara teratur dengan alasan yang tercatat.

## Cara Belajar Bab Ini

Siapkan delapan sampai sepuluh jam: sekitar empat jam membaca dan menghitung ulang contoh, dua jam soal latihan, dan sisanya untuk tugas lapangan. Ambil satu produk atau layanan yang benar-benar kamu urus. Kalau belum punya produk software, pakai proses di pabrik lilin, misalnya cara pesanan dicatat, sebagai "produk" yang penggunanya adalah orang di pabrik.

Sebelum membaca, tulis di selembar kertas semua hal yang sedang kamu rencanakan untuk produk itu selama tiga bulan ke depan. Jangan dirapikan. Di akhir bab kamu akan menulis ulang daftar tersebut dan membandingkannya.

Karena kamu terbiasa mendelegasikan, perhatikan satu hal khusus. Roadmap adalah alat delegasi: ia memberi tahu orang lain apa yang ingin dicapai dan mengapa, sehingga mereka bisa membuat keputusan kecil tanpa bertanya kepadamu. Roadmap yang hanya berisi nama fitur membuat setiap pertanyaan kembali ke mejamu.

## 5.1 Apa Itu Roadmap dan Apa Bukan

Roadmap produk adalah pernyataan tentang arah: masalah atau hasil apa yang akan dikejar produk, kira-kira dalam urutan apa, dan mengapa. Ia dibaca oleh tim yang mengerjakan, orang yang membiayai, dan kadang pelanggan. Ia menjawab "ke mana kita menuju dan apa yang didahulukan", bukan "siapa mengerjakan apa pada hari Selasa".

Tiga dokumen sering tertukar dengannya.

| Dokumen | Menjawab | Rentang | Isi khas |
| --- | --- | --- | --- |
| Roadmap | Arah dan urutan hasil yang dikejar | Beberapa bulan | Outcome, masalah, taruhan |
| Backlog | Pekerjaan apa saja yang menunggu | Terus berubah | Story, bug, tugas teknis |
| Rencana proyek | Cara menyelesaikan satu pekerjaan | Minggu | Tugas, penanggung jawab, tanggal |

Kalau ketiganya dicampur dalam satu lembar kerja, hasilnya panjang, cepat usang, dan tidak ada yang membacanya. Orang yang ingin tahu arah harus menggali puluhan baris tugas. Orang yang mau bekerja tidak tahu mana tugas yang serius.

### Mengapa daftar fitur bertanggal begitu menggoda

Bentuk roadmap yang paling sering dijumpai adalah garis waktu: Januari ekspor laporan, Februari pengingat tagihan, Maret aplikasi ponsel. Ia disukai karena terlihat pasti, mudah dipresentasikan, dan memberi rasa bahwa semuanya terkendali.

Masalahnya, kepastian itu biasanya palsu. Tanggal ditulis sebelum siapa pun tahu seberapa sulit pekerjaannya, sebelum ada bukti bahwa fitur itu menyelesaikan masalah, dan sebelum gangguan yang pasti datang. Ketika satu fitur terlambat, semua di belakangnya bergeser. Tim lalu memilih antara dua hal buruk: mengurangi mutu demi tanggal, atau terus meminta maaf. Lebih parah lagi, begitu fitur selesai, pekerjaan dianggap selesai, padahal belum ada yang memeriksa apakah masalah pengguna berkurang.

Ambil contoh yang berjalan sepanjang bab ini. Studio Kanvas, usaha software kecil berisi Raka, Sinta, dan Bayu, sedang membangun **Kanvas Pesanan**, aplikasi pencatatan pesanan untuk usaha kecil. Salah satu calon penggunanya adalah Pabrik Lilin Pelita Jaya. Seperti di bab 1, Raka memegang peran product manager, Sinta mengurus desain dan konten, dan Bayu mengembangkan aplikasi. Ketiganya juga mengerjakan pekerjaan klien dan percobaan di bidang media serta AI.

Rencana pertama mereka tertulis begini.

```
Januari : formulir pesanan, daftar pesanan
Februari: cetak nota, pengingat pembayaran
Maret   : laporan penjualan, stok bahan
April   : aplikasi ponsel, asisten AI
```

Tidak satu pun baris itu mengatakan siapa yang kesulitan apa. Kalau pada bulan Februari ternyata pemilik usaha berhenti memakai aplikasi karena memasukkan pesanan terlalu lambat, rencana tersebut tidak memberi ruang untuk memperbaikinya.

### Roadmap sebagai hipotesis

Cara pandang yang lebih sehat: roadmap adalah rangkaian dugaan yang diurutkan. "Kami menduga bahwa kalau pencatatan pesanan lebih cepat daripada menulis di buku, pemilik usaha akan terus memakainya." Dugaan bisa salah. Roadmap yang baik menunjukkan apa yang akan diperiksa dan kapan keputusan ditinjau.

Pandangan ini bukan izin untuk tidak berkomitmen. Kamu tetap berkomitmen, hanya saja komitmenmu adalah mengejar hasil tertentu dengan sumber daya tertentu, lalu jujur tentang apa yang dipelajari.

## 5.2 Output, Outcome, dan Dampak

Tiga istilah ini adalah inti bab.

- **Output** adalah barang yang dihasilkan tim: fitur, halaman, laporan, perbaikan.
- **Outcome** adalah perubahan perilaku atau keadaan pengguna yang terjadi karena output itu.
- **Dampak** adalah hasil bisnis yang lebih jauh: pendapatan, biaya, kelangsungan usaha.

Contoh pada Kanvas Pesanan:

| Lapisan | Contoh |
| --- | --- |
| Output | Fitur pengingat pembayaran |
| Outcome | Lebih banyak pesanan dilunasi sebelum jatuh tempo oleh pelanggan usaha pengguna |
| Dampak | Pengguna mau tetap berlangganan sehingga pendapatan Studio Kanvas bertahan |

Output sepenuhnya di tangan tim. Dampak dipengaruhi banyak hal di luar tim: ekonomi, pesaing, musim, harga. Outcome berada di tengah: cukup dekat sehingga kerja tim bisa memengaruhinya, cukup jauh sehingga memaksa tim memeriksa apakah kerja itu berguna.

### Rantai logika

Sebelum menaruh sesuatu di roadmap, tuliskan rantainya.

```
Kalau kami membuat [output],
maka [pengguna] akan [perubahan perilaku],
sehingga [dampak bagi usaha].
Kami tahu benar bila [ukuran] bergerak dari [awal] ke [sasaran].
```

Untuk pengingat pembayaran: kalau kami membuat pengingat, maka pemilik usaha akan menagih pada hari yang tepat, sehingga lebih sedikit tagihan lewat tempo dan mereka merasakan manfaat yang layak dibayar. Ketika kalimat itu ditulis, celahnya langsung tampak. Apakah pemilik usaha memang lupa menagih? Atau mereka ingat tetapi sungkan? Kalau penyebabnya sungkan, pengingat tidak mengubah apa-apa. Menulis rantai sering kali menghemat berminggu-minggu kerja.

### Tanda bahwa sesuatu masih output

Kalimat berikut terdengar seperti tujuan padahal bukan:

- "Meluncurkan versi ponsel pada kuartal depan."
- "Menambahkan asisten AI."
- "Memodernkan tampilan."

Ketiganya bisa tercapai seratus persen tanpa satu pun pengguna terbantu. Ujinya sederhana: tanyakan "lalu apa yang berubah bagi siapa?" berulang kali sampai jawabannya menyebut orang dan perilaku.

```
Menambahkan asisten AI.
Lalu apa yang berubah? Pengguna bisa mengetik pesanan dengan bahasa biasa.
Lalu apa yang berubah? Memasukkan pesanan dari chat lebih cepat.
Lalu apa yang berubah? Pesanan dari chat tidak lagi menumpuk sampai malam
dan lebih jarang terlewat.
```

Baris terakhir adalah outcome. Setelah ditemukan, asisten AI turun status menjadi salah satu cara, dan mungkin bukan yang paling murah. Tombol salin-tempel yang mengisi formulir bisa saja cukup.

### Output tetap penting

Berbasis outcome tidak berarti tim tidak membuat daftar pekerjaan. Fitur tetap dibangun, bug tetap diperbaiki. Yang berubah adalah urutan pertanyaannya: hasil dulu, baru cara. Ada pula pekerjaan yang memang output dan wajib, misalnya memenuhi ketentuan hukum (cek aturan terbaru), memperbarui komponen yang tidak lagi didukung, atau menutup celah keamanan. Jangan memaksakan outcome yang dibuat-buat untuk pekerjaan semacam itu. Tulis saja alasannya dengan jujur: "wajib, karena bila tidak dilakukan, ini risikonya".

## 5.3 Menulis Outcome yang Bisa Diperiksa

Outcome yang baik punya enam bagian.

1. **Siapa**: kelompok pengguna yang jelas.
2. **Perilaku**: tindakan yang bisa diamati.
3. **Ukuran**: cara menghitungnya, termasuk pembilang dan penyebut.
4. **Titik awal**: angka sekarang.
5. **Sasaran dan batas waktu**: angka yang ingin dicapai dan kapan ditinjau.
6. **Pagar**: hal yang tidak boleh memburuk.

### Contoh yang dirapikan

Versi awal Sinta: "Pengguna lebih aktif." Siapa? Aktif artinya apa? Membuka aplikasi bisa berarti mereka bingung.

Versi kedua: "Usaha yang baru mendaftar mulai mencatat pesanan."

Versi ketiga:

```
Siapa     : usaha kecil yang baru mendaftar
Perilaku  : mencatat paling sedikit 5 pesanan dalam 7 hari pertama
Ukuran    : usaha yang mencapai 5 pesanan / usaha yang mendaftar
Titik awal: 12 dari 40 pendaftar = 30%
Sasaran   : 50% pada pendaftar selama siklus berikutnya
Pagar     : pesanan yang salah catat tidak bertambah
```

Lima pesanan dipilih karena tim menduga, dari pengamatan terhadap pengguna percobaan, bahwa usaha yang sampai ke angka itu sudah menaruh pekerjaan nyatanya di aplikasi. Dugaan itu harus diperiksa kemudian, dan cara memilih ukuran aktivasi serta retensi dibahas di bab 8.

### Kalau belum ada titik awal

Usaha kecil sering belum punya data. Jangan mengarang angka. Ada tiga jalan yang jujur:

- Jadikan pekerjaan pertama "mengukur": catat dua minggu, baru tetapkan sasaran.
- Hitung manual. Untuk lima pengguna percobaan, lembar catatan sudah cukup.
- Pakai sasaran kualitatif yang bisa diperiksa: "tiga dari lima usaha percobaan mencatat semua pesanan seminggu penuh tanpa kembali ke buku."

Angka kecil harus dibaca hati-hati. Dari 40 pendaftar, satu orang setara 2,5 poin persentase. Perubahan dari 30% ke 35% hanya berarti dua orang, dan bisa terjadi karena kebetulan. Dasar statistiknya sudah dibahas di mata kuliah statistik (C05); di sini cukup ingat untuk selalu menulis jumlahnya, bukan hanya persentasenya.

### Sasaran yang menantang tetapi tidak asal

Sasaran terlalu rendah tidak memaksa tim berpikir. Sasaran terlalu tinggi membuat orang berhenti mempercayainya. Untuk menilai, pecah sasaran menjadi orang: dari 40 pendaftar, 30% berarti 12 usaha dan 50% berarti 20 usaha. Tambahan 8 usaha. Lalu tanyakan: apa yang menghalangi 28 usaha lainnya, dan berapa di antaranya terhalang oleh hal yang bisa kita ubah? Kalau sebagian besar mendaftar hanya untuk melihat-lihat, sasaran 50% tidak masuk akal.

Sebagian tim memisahkan sasaran "komitmen" (diusahakan sungguh dan diharapkan tercapai) dari sasaran "ambisi" (boleh tidak tercapai). Pemisahan itu berguna asalkan disebut terang sejak awal.

### Pagar

Ukuran yang dikejar sendirian mudah dimanipulasi, sering tanpa sengaja. Kalau yang dikejar hanya "5 pesanan dalam 7 hari", tim bisa tergoda mengisi contoh pesanan otomatis atau mendorong pengguna memasukkan data asal. Pagar mencegahnya: tingkat pesanan yang dihapus atau dikoreksi, keluhan, atau waktu yang dibutuhkan per pesanan. Jangan pula mengejar angka dengan cara yang merugikan pengguna, seperti notifikasi beruntun atau tombol keluar yang disembunyikan.

## 5.4 Format Sekarang, Berikutnya, Nanti

Cara praktis untuk menghindari kepastian palsu adalah membagi roadmap menjadi tiga horizon, bukan menurut bulan.

| Horizon | Artinya | Tingkat rinci | Tingkat keyakinan |
| --- | --- | --- | --- |
| Sekarang | Sedang dikerjakan | Outcome, masalah, taruhan, ukuran | Tinggi pada masalah |
| Berikutnya | Akan dipertimbangkan setelah ini | Outcome dan masalah | Sedang |
| Nanti | Arah yang dianggap penting | Tema masalah | Rendah |

Makin jauh, makin kasar. Ini bukan kemalasan, melainkan kejujuran: rincian tentang pekerjaan enam bulan lagi akan dibuang.

Versi Kanvas Pesanan setelah dirapikan:

| Sekarang (6 minggu) | Berikutnya | Nanti |
| --- | --- | --- |
| Usaha baru berhasil menaruh pesanan nyatanya di aplikasi (30% ke 50%) | Pesanan yang sudah dicatat tidak terlewat saat produksi dan antar | Pemilik tahu pesanan mana yang menguntungkan |
| Masalah: memasukkan pesanan lebih lambat daripada menulis di buku | Masalah: status pesanan hanya ada di kepala satu orang | Masalah: biaya per pesanan tidak diketahui |
| Taruhan: formulir singkat, pelanggan berulang terisi otomatis | Belum diputuskan | Belum diputuskan |

Perhatikan kolom "Berikutnya" dan "Nanti". Di sana tidak ada nama fitur. Orang yang membaca tetap tahu arah, dan tim bebas memilih cara ketika waktunya tiba dengan informasi yang lebih baik.

### Aturan perpindahan

Tanpa aturan, kolom "Nanti" menjadi tempat sampah ide. Tetapkan syarat:

- Masuk "Sekarang" bila masalahnya sudah punya bukti (bab 2), ukuran dan pagarnya tertulis, dan kapasitasnya tersedia.
- Masuk "Berikutnya" bila sejalan dengan strategi (bab 3) dan sudah lolos penilaian prioritas (bab 4).
- Butir "Nanti" yang tidak disentuh selama dua atau tiga tinjauan dihapus. Kalau memang penting, ia akan muncul lagi.

Batasi juga jumlahnya. Untuk tim tiga orang yang juga mengerjakan hal lain, satu outcome di "Sekarang" sudah cukup. Dua mungkin, bila sangat berkaitan. Tiga hampir pasti berarti semuanya berjalan setengah.

### Kapan format lain lebih cocok

Format tiga horizon bukan satu-satunya. Roadmap bertema menurut kuartal cocok bila organisasi membuat anggaran per kuartal. Garis waktu dengan tanggal cocok bila pekerjaan memang terikat tanggal, misalnya pindah sistem sebelum kontrak penyedia berakhir. Pilih bentuk yang paling jujur terhadap apa yang kamu ketahui.

## 5.5 Dari Outcome ke Masalah dan Taruhan

Outcome terlalu besar untuk dikerjakan langsung. Perlu lapisan antara: masalah atau peluang yang bila diselesaikan akan menggerakkan outcome, lalu beberapa solusi kandidat, lalu percobaan untuk memeriksa solusi. Teresa Torres menyebut susunan ini pohon peluang dan solusi (opportunity solution tree).

```
Outcome: usaha baru mencapai 5 pesanan dalam 7 hari (30% -> 50%)
|
+-- Masalah A: mengetik pesanan lebih lama daripada menulis di buku
|     +-- Solusi A1: formulir hanya 4 isian wajib
|     +-- Solusi A2: pelanggan berulang terisi otomatis
|     +-- Solusi A3: tempel teks chat, isian terbaca otomatis
|
+-- Masalah B: daftar produk harus diisi dulu sebelum bisa mencatat
|     +-- Solusi B1: produk boleh ditambahkan saat mencatat
|
+-- Masalah C: pegawai yang menerima pesanan tidak punya akses
      +-- Solusi C1: undang pegawai lewat tautan
```

Struktur ini punya tiga keuntungan. Pertama, setiap solusi punya alasan: kalau seseorang mengusulkan fitur baru, tanyakan ia menempel pada masalah yang mana. Kedua, ia memperlihatkan bahwa selalu ada lebih dari satu cara. Ketiga, ia memisahkan keputusan besar (outcome mana) dari keputusan kecil (solusi mana), sehingga yang kecil bisa didelegasikan.

### Taruhan dengan batas waktu

Alih-alih bertanya "berapa lama fitur ini?", sebagian tim bertanya "berapa banyak waktu yang layak kita pertaruhkan untuk masalah ini?". Ryan Singer, dalam buku Shape Up dari Basecamp, menyebutnya *appetite*. Waktu ditetapkan, ruang lingkup yang disesuaikan.

```
Masalah A: layak dipertaruhkan 80 jam
Masalah B: layak dipertaruhkan 30 jam
Masalah C: belum ada bukti cukup, 8 jam untuk mengecek
```

Kalau di tengah jalan ternyata Solusi A3 (membaca teks chat) butuh jauh lebih dari 80 jam, tim tidak otomatis menambah waktu. Ia mundur ke A1 dan A2, atau berhenti dan meninjau. Batas seperti ini melindungi tim kecil dari pekerjaan yang membengkak diam-diam.

### Memeriksa dugaan sebelum membangun penuh

Untuk setiap taruhan, tulis dugaan paling berisiko dan cara termurah memeriksanya. Untuk A3: apakah pesanan lewat chat cukup seragam untuk dibaca otomatis? Periksa dengan mengumpulkan tiga puluh contoh pesan, tentunya dengan izin pemiliknya dan dengan nama serta nomor telepon disamarkan, lalu lihat berapa yang bisa dipahami. Itu pekerjaan beberapa jam, jauh lebih murah daripada membangun lalu kecewa. Teknik validasi lebih lengkap sudah ada di ENT1.

## 5.6 Kapasitas: Berapa yang Benar-benar Bisa Dikerjakan

Roadmap yang tidak cocok dengan kapasitas hanyalah daftar keinginan. Tim kecil biasanya menghitung terlalu besar karena lupa bahwa orang yang sama juga menjawab pelanggan, memperbaiki gangguan, mengurus tagihan, dan mengerjakan proyek lain.

### Langkah hitung

Studio Kanvas merencanakan siklus enam minggu. Jam per minggu yang disisihkan untuk Kanvas Pesanan: Sinta 20, Raka 20, Bayu 15. Angka ini jauh di atas jatah rutin 84 jam per bulan di bab 3: untuk siklus ini diandaikan proyek klien sedang sepi dan tim sengaja menambah porsi produk sementara. Kalau jatahnya tetap 84 jam per bulan, enam minggu hanya memberi sekitar 116 jam, sehingga taruhan di bawah harus dipangkas.

```
Jam kotor = (20 + 20 + 15) x 6 = 330 jam
```

Lalu kurangi hal yang pasti memakan waktu. Berdasarkan catatan dua bulan terakhir (ilustrasi), dukungan pengguna dan bug mengambil 20% dan koordinasi 10%.

```
Dukungan dan bug = 20% x 330 = 66
Koordinasi       = 10% x 330 = 33
Sisa             = 330 - 66 - 33 = 231 jam
```

Dari sisa itu sisihkan cadangan 20% untuk hal yang tidak terduga: sakit, pekerjaan klien mendadak, pekerjaan yang ternyata lebih sulit.

```
Cadangan        = 20% x 231 = 46,2
Bisa direncanakan = 231 - 46,2 = 184,8 jam
```

Dari 330 jam yang terasa tersedia, hanya sekitar 185 jam yang layak dijadikan rencana. Itu 56%.

Sekarang cocokkan dengan taruhan:

```
Masalah A  : 80 jam
Masalah B  : 30 jam
Masalah C  : 8 jam (mengecek)
Instrumen ukur aktivasi: 16 jam
Total      : 134 jam
Sisa       : 184,8 - 134 = 50,8 jam
```

Sisa 50,8 jam bukan undangan menambah fitur. Ia bisa dipakai untuk memperbaiki hasil percobaan pertama, sebab solusi pertama jarang langsung tepat.

Perhatikan butir "instrumen ukur". Tim sering lupa menganggarkan pekerjaan untuk mengukur outcome, lalu di akhir siklus tidak tahu apakah berhasil.

### Jam orang tidak bisa saling ganti sepenuhnya

Total jam menyembunyikan sumbatan. Kalau hanya Bayu yang mengerti bagian penyimpanan data, dan hampir semua taruhan menyentuh bagian itu, kapasitas nyata dibatasi oleh 15 jam Bayu per minggu, bukan 55 jam bertiga. Konsep sumbatan yang dibahas di C07 berlaku di sini. Buat hitungan kedua per keahlian untuk pekerjaan yang paling bergantung pada satu orang.

```
Kebutuhan bagian data: 70 jam
Jam Bayu bersih      : 15 x 6 x (1 - 0,30) x (1 - 0,20) = 50,4 jam
```

Kebutuhan 70 melebihi 50,4 walaupun total tim masih longgar. Pilihannya: kurangi lingkup, pindahkan sebagian ke orang lain dengan waktu belajar yang dianggarkan, atau geser satu taruhan.

### Memperkirakan dari riwayat

Kalau tim sudah mencatat berapa butir pekerjaan kecil yang selesai tiap minggu, riwayat itu lebih jujur daripada perasaan. Misalkan delapan minggu terakhir: 4, 6, 3, 5, 4, 2, 5, 3. Totalnya 32, rata-rata 4 per minggu. Tersisa 24 butir.

```
Perkiraan tengah    = 24 / 4 = 6 minggu
Perkiraan hati-hati = 24 / 2 = 12 minggu (laju terburuk)
Perkiraan optimis   = 24 / 6 = 4 minggu (laju terbaik)
```

Laju terburuk yang bertahan dua belas minggu memang kecil kemungkinannya, begitu pula laju terbaik. Yang penting: sampaikan rentang, bukan satu angka. Cara ini mengandaikan butir-butirnya berukuran kira-kira sama dan susunan tim tidak berubah. Teknik estimasi lebih jauh dibahas di TEC3.

## 5.7 Tanggal dan Komitmen

Berbasis outcome tidak berarti menolak semua tanggal. Sebagian tanggal nyata dan penting.

### Jenis tanggal

| Jenis | Contoh | Cara memperlakukan |
| --- | --- | --- |
| Tanggal keras dari luar | Aturan mulai berlaku, kontrak berakhir, pameran | Tulis di roadmap, tentukan lingkup minimum |
| Janji kepada pelanggan | Fitur disepakati dalam penawaran | Tulis, pantau risikonya, beri kabar dini |
| Tanggal pilihan sendiri | "Selesai sebelum akhir bulan" | Sebut sebagai sasaran, bukan janji |

Untuk tanggal keras, yang boleh berubah adalah lingkup. Tentukan sejak awal tiga lapisan: yang harus ada, yang sebaiknya ada, yang boleh ditinggalkan. Kerjakan lapisan pertama lebih dulu sampai benar-benar jalan.

Misalkan Pelita Jaya ingin memakai Kanvas Pesanan saat musim pesanan ramai yang mulai delapan minggu lagi (ilustrasi). Perkiraan pekerjaan 100 sampai 160 jam, kapasitas yang bisa direncanakan untuk ini 18 jam per minggu.

```
Kebutuhan optimis = 100 / 18 = 5,6 minggu
Kebutuhan pesimis = 160 / 18 = 8,9 minggu
Tersedia          = 8 minggu
```

Di ujung pesimis, pekerjaan tidak muat. Keputusan yang bertanggung jawab diambil sekarang, bukan di minggu ketujuh: tentukan lingkup inti yang muat dalam 8 x 18 = 144 jam dengan masih menyisakan waktu untuk percobaan bersama pengguna, dan sampaikan kepada Pak Hasan apa yang pasti ada dan apa yang belum.

### Tingkat keyakinan dalam kalimat

Saat menyampaikan, gunakan bahasa yang membedakan keyakinan:

- "Kami berkomitmen": pekerjaan sudah dipahami, kapasitas dicadangkan.
- "Kami merencanakan": arah jelas, ukuran pekerjaan belum pasti.
- "Kami mempertimbangkan": belum diputuskan, jangan dijadikan dasar rencanamu.

Jangan menjual fitur yang masih "dipertimbangkan" sebagai hampir jadi. Itu menyesatkan pelanggan yang bisa saja membuat keputusan usaha berdasarkan ucapanmu. Kalau pelanggan membayar di muka untuk sesuatu yang belum ada, tulis dengan terang apa yang terjadi bila tidak jadi.

## 5.8 Ketergantungan, Pekerjaan Teknis, dan Urutan

Prioritas memberi tahu apa yang bernilai (bab 4). Urutan di roadmap juga harus memperhitungkan hal lain.

**Ketergantungan.** Pengingat pembayaran butuh tanggal jatuh tempo tersimpan, yang butuh pesanan tercatat lengkap. Gambarkan panahnya. Butir bernilai tinggi yang bergantung pada butir lain tidak bisa didahulukan tanpa membawa prasyaratnya.

**Ketergantungan luar.** Layanan pihak ketiga, persetujuan toko aplikasi, atau data dari pelanggan punya waktu sendiri. Mulai yang bermasa tunggu panjang lebih awal dan sebut risikonya.

**Ketidakpastian.** Pekerjaan yang paling tidak dipahami sebaiknya diperiksa lebih dulu, dalam porsi kecil. Menemukan bahwa sesuatu tidak mungkin di minggu pertama jauh lebih murah daripada di minggu kelima.

**Pekerjaan teknis.** Utang teknis, keamanan, cadangan data, dan pembaruan komponen tidak terlihat pengguna tetapi menentukan apakah produk tetap hidup. Dua cara wajar memasukkannya: menyisihkan porsi tetap dari kapasitas (misalnya 15%), atau menuliskannya sebagai butir roadmap dengan akibat yang jelas bila ditunda. Jangan menyembunyikannya di dalam estimasi fitur. Pembahasan kapan utang teknis dibayar ada di TEC3.

Untuk Kanvas Pesanan, satu butir teknis layak masuk "Sekarang" walaupun tidak menggerakkan aktivasi: cadangan data harian yang pernah diuji pemulihannya. Begitu usaha menaruh pesanan nyata, kehilangan data berarti kehilangan pesanan pelanggan mereka. Ditaksir 12 jam, sisa kapasitas 50,8 jam menjadi 38,8 jam.

## 5.9 Menyampaikan Roadmap

Isi roadmap satu, penyajiannya bisa beberapa. Yang tidak boleh berbeda adalah faktanya.

| Audiens | Yang ingin diketahui | Penekanan | Yang tidak perlu |
| --- | --- | --- | --- |
| Tim | Apa yang dikejar dan mengapa | Masalah, ukuran, batas waktu | Kalimat pemasaran |
| Pemberi dana atau pemilik | Ke mana uang pergi | Outcome, biaya, risiko, titik keputusan | Rincian teknis |
| Calon pengguna | Apakah masalah mereka ditangani | Masalah yang dikerjakan, tingkat keyakinan | Ide yang belum diputuskan |
| Penjualan atau layanan | Apa yang boleh dijanjikan | Daftar tegas boleh dan tidak | Spekulasi |

### Satu halaman untuk dibaca lima menit

Susunan yang cukup untuk tim kecil:

```
1. Visi produk, satu kalimat (dari bab 3)
2. Outcome siklus ini: ukuran, titik awal, sasaran, pagar
3. Tabel Sekarang - Berikutnya - Nanti
4. Yang sengaja tidak dikerjakan, dan alasannya
5. Risiko utama dan kapan ditinjau
6. Tanggal pembaruan terakhir dan siapa pemegangnya
```

Bagian keempat sering dilewatkan padahal paling berguna. Bagi Studio Kanvas: "Siklus ini tidak membuat aplikasi ponsel terpisah; versi web dibuat nyaman di ponsel. Tidak membuat modul stok bahan; kebutuhan tiap usaha masih sangat berbeda dan belum kami pahami." Dengan menulisnya, percakapan yang sama tidak diulang setiap minggu.

### Menghadapi permintaan mendadak

Pelanggan, teman, atau pemilik akan berkata, "Bisa tambahkan ini?" Jangan jawab ya atau tidak di tempat. Tanyakan tiga hal:

1. Masalah apa yang ingin diselesaikan, dan kapan terakhir terjadi?
2. Apa yang dilakukan sekarang untuk mengatasinya?
3. Apa akibatnya bila menunggu satu siklus?

Catat jawabannya. Kalau memang mendesak, tunjukkan apa yang harus digeser: "Bisa, dengan menunda pelanggan berulang otomatis. Mana yang lebih penting?" Menambah tanpa mengurangi adalah cara roadmap runtuh.

Misalnya Pak Hasan minta laporan penjualan bulanan. Setelah ditanya, ternyata ia perlu angkanya sekali sebulan untuk menghitung upah tambahan. Ekspor daftar pesanan ke lembar kerja, yang butuh beberapa jam, mungkin sudah cukup. Laporan lengkap tetap di kolom "Nanti".

## 5.10 Meninjau dan Mengubah Roadmap

Roadmap yang tidak pernah berubah berarti tidak ada yang dipelajari. Roadmap yang berubah setiap minggu bukan roadmap. Atur iramanya.

| Irama | Pertanyaan | Lama |
| --- | --- | --- |
| Mingguan | Apakah taruhan berjalan? Ada penghalang? | 20 menit |
| Akhir siklus | Apakah outcome bergerak? Lanjut, ubah, berhenti? | 1-2 jam |
| Beberapa bulan sekali | Apakah arah masih sejalan dengan strategi? | Setengah hari |

### Tinjauan akhir siklus

Empat hasil mungkin, masing-masing punya tindakan.

- **Output selesai, outcome tercapai.** Catat apa yang berhasil, pindah ke outcome berikutnya.
- **Output selesai, outcome tidak bergerak.** Periksa rantai logika. Apakah solusi tidak dipakai, atau dipakai tetapi tidak mengubah apa-apa, atau masalahnya salah?
- **Output tidak selesai.** Periksa estimasi, gangguan, dan lingkup. Jangan otomatis memperpanjang.
- **Outcome bergerak tanpa output kita.** Cari penyebab lain, misalnya musim atau promosi, sebelum mengklaim keberhasilan.

Contoh hasil siklus pertama (ilustrasi): formulir singkat dan pelanggan berulang selesai. Dari 36 pendaftar baru, 15 mencapai 5 pesanan.

```
Aktivasi = 15 / 36 = 41,7%
Sasaran  = 50% x 36 = 18 usaha
Kurang   = 3 usaha
```

Naik dari 30%, belum sampai sasaran. Dari percakapan dengan beberapa yang berhenti, tim menemukan bahwa pesanan sering diterima pegawai yang tidak punya akses. Masalah C, yang semula hanya "dicek", naik menjadi pekerjaan berikutnya. Itulah roadmap yang bekerja: ia berubah karena bukti.

### Catatan keputusan

Setiap perubahan dicatat tiga baris.

```
Tanggal : (tanggal tinjauan)
Berubah : akses pegawai masuk Sekarang; tempel teks chat dikeluarkan
Alasan  : hambatan akses muncul berulang; bukti untuk tempel chat lemah
```

Catatan ini melindungi dari dua penyakit: mengulang perdebatan lama, dan lupa mengapa sesuatu ditolak.

### Siapa boleh mengubah apa

Tulis batas wewenang. Misalnya: pemegang produk boleh menukar solusi di dalam taruhan yang sama; pergantian outcome diputuskan bertiga; janji tanggal kepada pelanggan hanya boleh diberikan setelah kapasitas diperiksa. Dengan batas seperti ini kamu bisa mendelegasikan tanpa kehilangan kendali.

### Membayangkan kegagalan sebelum mulai

Sebelum siklus berjalan, luangkan tiga puluh menit untuk latihan yang disebut *pre-mortem*, dipopulerkan oleh psikolog Gary Klein. Katakan kepada tim: "Anggap enam minggu sudah lewat dan outcome sama sekali tidak bergerak. Tulis penyebabnya." Tiap orang menulis sendiri lebih dulu agar pendapat yang paling keras tidak menguasai ruangan.

Jawaban yang mungkin muncul: undangan pegawai tidak pernah sampai karena nomor salah; Raka terserap pekerjaan klien pada minggu ketiga; hanya sedikit usaha baru yang mendaftar sehingga angkanya tidak bisa dibaca. Pilih dua atau tiga yang paling mungkin dan paling merusak, lalu untuk masing-masing tulis tanda awalnya, tindakan pencegahan, dan siapa yang memantau. Penyebab ketiga, misalnya, bisa dicegah dengan menghubungi beberapa usaha calon pengguna sebelum siklus dimulai, atau dengan menyepakati sejak awal bahwa di bawah dua puluh pendaftar hasilnya akan dibaca lewat percakapan satu per satu, bukan persentase.

Latihan ini juga memberi orang yang ragu cara yang aman untuk berbicara. Keraguan yang baru diucapkan di akhir siklus sudah terlambat untuk dipakai.

## 5.11 Contoh Utuh: Satu Halaman Roadmap Kanvas Pesanan

Bagian ini menggabungkan potongan-potongan sebelumnya menjadi satu dokumen, lalu memperlihatkan keputusan di baliknya.

```
KANVAS PESANAN - diperbarui: awal siklus 2. Pemegang: Raka

Visi (dari bab 3)
  Usaha kecil berbasis pesanan tidak lagi kehilangan uang atau
  kepercayaan karena pesanan lupa, tertukar, atau salah catat.

Outcome siklus ini (6 minggu)
  Usaha baru mencatat 5 pesanan dalam 7 hari.
  Titik awal siklus ini 41,7% (15 dari 36). Sasaran 50%.
  Pagar: porsi pesanan yang dikoreksi tidak naik.

Sekarang
  Masalah: pegawai penerima pesanan tidak punya akses.
  Taruhan: undang pegawai lewat tautan, peran terbatas (50 jam).
  Wajib: uji pemulihan cadangan data (12 jam).

Berikutnya
  Pesanan tercatat tidak terlewat saat produksi dan antar.

Nanti
  Pemilik tahu pesanan mana yang menguntungkan.

Sengaja tidak dikerjakan
  Aplikasi ponsel terpisah, modul stok, baca pesan suara.

Risiko dan tinjauan
  Pegawai berbagi satu akun sehingga peran tidak berarti.
  Tinjau minggu ke-3 (apakah undangan dipakai) dan ke-6.
```

Beberapa keputusan layak dilihat.

**Mengapa outcome tidak diganti.** Sasaran siklus pertama belum tercapai dan penghambat berikutnya sudah diketahui. Berpindah ke outcome baru berarti membiarkan pintu masuk produk bocor. Fitur pengingat atau laporan tidak berguna bagi usaha yang berhenti di hari kedua.

**Mengapa taruhannya hanya satu.** Dengan kapasitas sekitar 185 jam, taruhan akses (50 jam) dan cadangan data (12 jam) masih menyisakan ruang. Sisa itu disediakan untuk memperbaiki alur undangan setelah dicoba, dan untuk hambatan berikutnya yang muncul dari percakapan dengan pengguna. Mengisinya sejak awal dengan fitur lain akan menghilangkan kemampuan bereaksi.

**Mengapa risiko ditulis spesifik.** "Ada risiko pengguna tidak mau" tidak membantu. "Pegawai berbagi satu akun" bisa diamati pada minggu ketiga, dan bila terjadi, tim tahu harus memeriksa apakah proses undangannya terlalu merepotkan.

**Apa yang tidak ada.** Tidak ada nama tugas, tidak ada jam per orang, tidak ada daftar bug. Semua itu hidup di backlog. Halaman roadmap tetap bisa dibaca Pak Hasan dalam lima menit.

### Roadmap untuk pekerjaan di luar software

Cara berpikir yang sama berlaku di pabrik lilin. Misalkan rencana keluarga semula: beli rak pengering, buat katalog, pakai aplikasi pesanan. Diubah menjadi outcome, pertanyaannya: apa yang ingin berubah? Misalnya "pesanan musim ramai terkirim pada tanggal yang dijanjikan". Titik awalnya dihitung dari buku: dari 25 pesanan terakhir, berapa yang tepat waktu. Kalau 18, maka 18 / 25 = 72%.

Sekarang rak, katalog, dan aplikasi menjadi kandidat yang harus membuktikan hubungannya dengan angka itu. Katalog barangkali tidak berkaitan sama sekali. Rak pengering berkaitan bila keterlambatan memang berasal dari tempat pengeringan yang penuh, dan itu harus diamati, bukan diduga. Aplikasi berkaitan bila pesanan terlambat karena lupa. Proses produksinya sendiri tetap wewenang Pak Hasan. Roadmap tidak mengambil alih keahlian; ia membuat alasan setiap pengeluaran bisa dibicarakan bersama.

## 5.12 Studi Kasus

### Kasus 1: Janji di ruang tamu

Raka bertemu pemilik sebuah usaha katering fiktif, Dapur Sekar, yang tertarik pada Kanvas Pesanan. Di akhir obrolan Raka berkata, "Fitur jadwal antar bulan depan sudah ada." Jadwal antar berada di kolom "Berikutnya" dan belum ditaksir.

Masalahnya bukan niat Raka. Ia ingin mendapatkan pelanggan. Tetapi Dapur Sekar mungkin akan mengubah cara kerja atau menunda memakai alat lain karena percaya janji itu. Tindakan yang layak: segera hubungi, luruskan bahwa fitur itu direncanakan tanpa tanggal, tanyakan kebutuhan antar mereka yang sebenarnya, dan tawarkan jalan sementara seperti kolom catatan tanggal antar bila sudah ada. Lalu buat aturan internal: tanggal hanya diucapkan untuk butir berstatus "berkomitmen", dan daftarnya ada di satu halaman yang bisa dibuka dari ponsel.

Pelajaran: roadmap juga alat menjaga kejujuran dalam penjualan.

### Kasus 2: Semua selesai, tidak ada yang berubah

Sebuah tim fiktif pembuat aplikasi presensi menyelesaikan sebelas fitur dalam satu kuartal, tepat jadwal. Jumlah sekolah yang memakai aplikasinya setiap hari tetap 9 dari 30.

```
Pemakaian harian = 9 / 30 = 30%
```

Ketika akhirnya mereka mengunjungi sekolah, ternyata guru harus masuk ulang setiap pagi dan sinyal di ruang kelas lemah. Tidak ada satu pun dari sebelas fitur yang menyentuh hal itu. Roadmap mereka tidak punya outcome, sehingga tidak ada alasan formal untuk bertanya mengapa pemakaian rendah.

Kalau outcome "sekolah mengisi presensi setiap hari sekolah" ditulis di awal, pertanyaan pertamanya adalah apa yang menghalangi, dan jawabannya bisa ditemukan sebelum sebelas fitur dibangun.

### Kasus 3: Arah baru karena AI

Di tengah siklus, Bayu melihat sebuah layanan AI yang bisa membaca pesan suara menjadi teks dan mengusulkan menghentikan semua pekerjaan untuk membuat "pesanan lewat suara". Kapasitas tersisa 90 jam, taksiran kasar pekerjaan baru 60 sampai 200 jam.

Keputusan yang masuk akal bukan menolak mentah dan bukan berbelok. Raka memberi batas 8 jam untuk memeriksa dua dugaan: apakah pengguna memang menerima pesanan lewat suara, dan apakah hasil bacanya cukup akurat untuk nama produk dan jumlah. Ia juga mencatat hal yang harus dijawab sebelum membangun: rekaman suara pelanggan adalah data pribadi, sehingga perlu izin, kejelasan disimpan di mana, dan cek ketentuan yang berlaku. Hasil pemeriksaan dibawa ke tinjauan akhir siklus, sementara outcome yang berjalan tidak diganggu.

Pelajaran: teknologi baru masuk sebagai kandidat solusi untuk sebuah masalah, bukan sebagai tujuan.

## 5.13 Kesalahan Umum

**Menyebut daftar fitur sebagai outcome.** "Meningkatkan fitur laporan" tetap output. Sebut orang dan perilakunya.

**Menaruh tanggal pada semua butir.** Tanggal pada pekerjaan yang belum dipahami menjadi janji yang tidak pernah diperiksa. Tanggal secukupnya saja.

**Tidak menghitung kapasitas.** Menjumlahkan jam kotor lalu mengisi penuh menjamin keterlambatan.

**Outcome tanpa pengukuran.** Kalau tidak ada yang menganggarkan cara mengukur, tinjauan akhir siklus berubah menjadi adu kesan.

**Terlalu banyak yang berjalan.** Lima outcome untuk tiga orang berarti tidak ada prioritas.

**Mengabaikan pekerjaan yang tidak terlihat.** Cadangan data, keamanan, dan perbaikan dasar tidak bisa ditunda selamanya.

**Roadmap sebagai dokumen rahasia atau dokumen mati.** Kalau tim tidak membacanya, ia tidak memandu keputusan.

**Berubah tanpa catatan.** Tim kehilangan kepercayaan ketika arah berganti tanpa penjelasan.

**Mengejar angka dengan cara yang merugikan pengguna.** Aktivasi yang dinaikkan lewat paksaan atau tipuan tidak bertahan dan merusak nama baik.

## Rangkuman

Roadmap adalah pernyataan arah dan urutan, berbeda dari backlog dan rencana proyek. Daftar fitur bertanggal memberi kepastian palsu dan membuat tim lupa memeriksa apakah masalah selesai. Output adalah yang dibuat, outcome adalah perubahan perilaku pengguna, dampak adalah hasil bisnis. Outcome yang baik menyebut siapa, perilaku, ukuran, titik awal, sasaran beserta waktu, dan pagar. Format sekarang, berikutnya, nanti membuat rincian menurun seiring jarak. Di antara outcome dan pekerjaan ada lapisan masalah dan solusi, dengan batas waktu yang dipertaruhkan. Kapasitas nyata jauh di bawah jam kotor, dan sumbatan pada satu orang harus dihitung terpisah. Tanggal boleh ada bila sumbernya nyata, dengan lingkup yang lentur dan tingkat keyakinan yang diucapkan jujur. Roadmap ditinjau dengan irama tetap, diubah berdasarkan bukti, dan perubahannya dicatat.

## Glosarium

| Istilah | Arti |
| --- | --- |
| Roadmap | Pernyataan arah produk dan urutan hasil yang dikejar |
| Backlog | Daftar pekerjaan yang menunggu dikerjakan |
| Output | Barang yang dihasilkan tim, misalnya fitur |
| Outcome | Perubahan perilaku atau keadaan pengguna |
| Dampak | Hasil bisnis yang lebih jauh, misalnya pendapatan |
| Ukuran pagar | Ukuran yang tidak boleh memburuk saat mengejar sasaran |
| Titik awal (baseline) | Nilai ukuran sebelum perubahan |
| Sekarang, berikutnya, nanti | Format roadmap tiga horizon |
| Pohon peluang dan solusi | Susunan outcome, masalah, solusi, dan percobaan |
| Appetite | Banyaknya waktu yang layak dipertaruhkan untuk sebuah masalah |
| Kapasitas | Jam yang benar-benar bisa direncanakan |
| Cadangan | Porsi kapasitas untuk hal tak terduga |
| Sumbatan | Sumber daya yang membatasi laju seluruh pekerjaan |
| Ketergantungan | Pekerjaan yang harus menunggu pekerjaan lain |
| Aktivasi | Saat pengguna baru pertama kali merasakan manfaat inti |

## Soal Latihan

### A. Konsep

1. Jelaskan perbedaan roadmap, backlog, dan rencana proyek. Mengapa mencampurnya merugikan?
2. Tentukan apakah tiap kalimat ini output, outcome, atau dampak, lalu jelaskan: (a) "membuat halaman cetak nota", (b) "pegawai gudang tidak lagi menelepon pemilik untuk menanyakan isi pesanan", (c) "pendapatan langganan naik".
3. Mengapa ukuran pagar diperlukan? Beri satu contoh sasaran yang bisa dicapai dengan cara yang merugikan, beserta pagarnya.
4. Mengapa butir di kolom "Nanti" sengaja ditulis kasar?
5. Kapan tanggal pantas ada di roadmap, dan apa yang lentur ketika tanggalnya keras?

### B. Hitungan dan Penerapan

6. Dua orang masing-masing menyediakan 18 jam per minggu untuk sebuah produk selama 4 minggu. Dukungan dan koordinasi bersama-sama memakan 25%, lalu cadangan 20% diambil dari sisanya. Berapa jam yang bisa direncanakan, dan berapa persen dari jam kotor?
7. Sebanyak 9 dari 30 usaha baru masih mencatat pesanan pada minggu keempat. Sasaran 40%. Kalau siklus berikutnya ada 50 usaha baru, berapa usaha yang harus bertahan? Tulis outcome lengkap dengan enam bagiannya.
8. Kapasitas yang bisa direncanakan 150 jam. Ada tiga taruhan: P butuh 60 jam, Q butuh 90 jam dan bergantung pada P, R butuh 50 jam dan berdiri sendiri. Kombinasi apa yang mungkin? Pertimbangan apa yang kamu pakai untuk memilih?
9. Jumlah butir selesai delapan minggu terakhir: 3, 5, 2, 4, 4, 3, 5, 2. Tersisa 21 butir. Hitung perkiraan tengah, hati-hati, dan optimis, lalu tulis satu kalimat untuk disampaikan kepada pelanggan.
10. Sebuah pekerjaan ditaksir 90 sampai 180 jam. Kapasitas 22 jam per minggu, tanggal keras 6 minggu lagi. Apakah muat? Apa yang kamu putuskan sekarang?

### C. Kasus

11. Pak Hasan meminta Studio Kanvas menambahkan modul stok bahan lilin "secepatnya", dan menyebut akan memakai aplikasi lain bila tidak ada. Saat ini outcome yang berjalan adalah aktivasi. Susun tanggapanmu: pertanyaan yang diajukan, pilihan yang ditawarkan, dan apa yang tidak akan kamu janjikan.
12. Di akhir siklus, fitur pengingat pembayaran selesai. Porsi pesanan yang dilunasi sebelum jatuh tempo pada 6 usaha percobaan naik dari 55% menjadi 70%. Bayu ingin mengumumkan "pengingat kami menaikkan pelunasan 15 poin". Siklus itu bertepatan dengan bulan ketika banyak pelanggan biasanya punya uang lebih. Bagaimana kamu menyikapi usul itu dan apa yang kamu lakukan untuk mengetahui yang sebenarnya?

## Tugas Lapangan: Satu Halaman Roadmap

Kerjakan untuk produk atau proses yang benar-benar kamu urus. Waktu sekitar tiga sampai empat jam, dibagi dalam beberapa hari.

1. Ambil daftar rencana yang kamu tulis sebelum membaca. Untuk tiap butir, tanyakan "lalu apa yang berubah bagi siapa?" dan tandai yang tidak punya jawaban.
2. Pilih satu outcome. Tulis enam bagiannya. Kalau belum punya titik awal, tulis cara mengukurnya selama dua minggu.
3. Tanyakan kepada dua orang pengguna apa yang paling menghalangi perilaku itu. Di pabrik, ini bisa Pak Hasan atau karyawan yang menerima pesanan. Catat kata-kata mereka, minta izin bila kamu mencatat hal pribadi.
4. Susun tabel sekarang, berikutnya, nanti. Tulis pula daftar yang sengaja tidak dikerjakan.
5. Hitung kapasitas empat minggu ke depan dengan jujur, termasuk dukungan dan cadangan. Cocokkan dengan taruhanmu.
6. Tunjukkan halaman itu kepada satu orang yang tidak ikut menyusun. Minta ia menjelaskan ulang apa yang sedang dikejar. Perbaiki bagian yang ia salah pahami.
7. Tetapkan tanggal tinjauan di kalender.

Hasil yang dikumpulkan: satu halaman roadmap, hitungan kapasitas, dan lima kalimat tentang apa yang berubah dibanding daftar awalmu.

## Bacaan Lanjutan

- C. Todd Lombardo, Bruce McCarthy, Evan Ryan, dan Michael Connors, *Product Roadmaps Relaunched*.
- Melissa Perri, *Escaping the Build Trap*.
- Josh Seiden, *Outcomes Over Output*.
- Teresa Torres, *Continuous Discovery Habits*.
- Ryan Singer, *Shape Up* (diterbitkan Basecamp).
- Marty Cagan, *Inspired*.
