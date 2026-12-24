# Bab 7. Aksesibilitas

> TEC2 Desain Produk dan Pengalaman Pengguna, bab 7. Bab-bab sebelumnya membahas cara memahami pengguna, menyusun persona dan journey, merancang struktur, membuat prototipe, dan menguji dengan beberapa orang. Bab ini menambah satu pertanyaan pada semua itu: siapa yang masih tersingkir oleh rancanganmu, dan apa yang bisa kamu lakukan. Studio Kanvas, Pabrik Lilin Pelita Jaya, dan produk "Kanvas Pesanan" adalah contoh fiktif. Semua angka adalah angka ilustrasi. Standar dan peraturan bisa berubah, jadi cek versi terbaru sebelum menjadikannya janji kepada pelanggan.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan aksesibilitas sebagai mutu rancangan, bukan fitur tambahan untuk kelompok kecil.
2. Membedakan hambatan permanen, sementara, dan situasional.
3. Memakai empat prinsip dasar (terlihat atau terindra, bisa dioperasikan, bisa dipahami, kokoh) untuk menilai sebuah layar, dokumen, atau kemasan.
4. Menghitung rasio kontras warna dan menilai apakah cukup.
5. Melakukan pemeriksaan cepat memakai keyboard, pembesaran, pembaca layar, dan alat otomatis.
6. Memprioritaskan temuan berdasarkan dampak, jangkauan, dan usaha perbaikan.
7. Memasukkan aksesibilitas ke cara kerja tim kecil tanpa membuat proses yang berat.

## Cara Belajar Bab Ini

Sediakan sekitar sembilan jam: empat jam membaca sambil mencoba, dua jam soal latihan, dan tiga jam tugas lapangan. Siapkan satu layar atau dokumen yang benar-benar dipakai: form pesanan, halaman produk, daftar harga dalam PDF, atau label lilin. Bab ini paling berguna bila kamu mencoba setiap pemeriksaan pada benda nyata, bukan hanya membacanya.

Kamu terbiasa mendelegasikan. Bab ini tidak meminta kamu menulis kode. Ia meminta kamu tahu apa yang harus diminta, bagaimana memeriksanya, dan kapan sebuah hasil belum boleh dianggap selesai. Itu peran pemimpin desain.

## 7.1 Apa Itu Aksesibilitas

Aksesibilitas adalah sejauh mana sebuah produk, layanan, atau informasi bisa dipakai oleh orang dengan kemampuan yang beragam. "Beragam" mencakup penglihatan, pendengaran, gerak, daya ingat, perhatian, bahasa, dan cara belajar. Ia juga mencakup keadaan: layar retak, sinyal lemah, tangan kotor, atau cahaya matahari yang menyilaukan.

Cara berpikir yang keliru adalah "pengguna kami normal, penyandang disabilitas sangat sedikit, nanti saja". Ada tiga alasan itu keliru.

Pertama, kamu biasanya tidak tahu siapa penggunamu. Orang jarang memberi tahu bahwa mereka buta warna, rabun, atau kesulitan membaca. Mereka hanya berhenti memakai produkmu, atau meminta orang lain mengisikan.

Kedua, kemampuan berubah sepanjang hidup. Pak Hasan, yang dulu membaca nota tanpa kacamata, mungkin sekarang menjauhkan ponsel untuk membaca tulisan kecil. Itu bukan kasus langka.

Ketiga, banyak perbaikan menolong semua orang. Teks dengan kontras baik lebih mudah dibaca di bawah terik. Tombol besar lebih mudah ditekan sambil berjalan. Takarir video dipakai orang yang menonton di ruang ramai.

### Tiga jenis hambatan

Gagasan dari bidang desain inklusif membantu memperluas sudut pandang: hambatan bisa permanen, sementara, atau situasional.

| Kemampuan | Permanen | Sementara | Situasional |
| --- | --- | --- | --- |
| Melihat | Buta atau penglihatan rendah | Mata baru dioperasi | Layar kena sinar matahari |
| Mendengar | Tuli | Infeksi telinga | Berada di pabrik yang bising |
| Gerak tangan | Kehilangan satu tangan | Tangan diperban | Menggendong anak |
| Bicara | Tidak bisa bicara | Radang tenggorokan | Di tempat yang harus sunyi |
| Memahami | Kesulitan belajar | Kurang tidur | Dikejar waktu dan banyak gangguan |

Tabel ini bukan untuk menyamakan pengalaman. Orang yang buta sejak lahir menghadapi hal yang jauh berbeda dari orang yang silau sesaat. Gunanya adalah membuatmu menyadari bahwa rancangan untuk yang paling terbatas sering juga melayani banyak orang lain. Bedanya, bagi orang dengan hambatan permanen, rancangan yang buruk berarti tidak bisa sama sekali, bukan sekadar kurang nyaman.

### Alasan memimpin desain yang aksesibel

Ada alasan moral: layanan yang diumumkan untuk semua pelanggan seharusnya bisa dipakai mereka. Ada alasan usaha: pelanggan yang tidak bisa mengisi form pesanan akan memesan di tempat lain, dan kamu tidak akan tahu alasannya. Ada alasan mutu: antarmuka yang punya struktur jelas, label yang benar, dan bisa dipakai dengan keyboard biasanya juga lebih mudah diuji dan dirawat.

Ada pula alasan hukum. Indonesia memiliki undang-undang tentang penyandang disabilitas (UU Nomor 8 Tahun 2016), dan beberapa negara serta klien institusi mensyaratkan standar aksesibilitas dalam pengadaan. Rincian kewajiban bergantung pada jenis usaha dan pelanggan. Cek ketentuan terbaru dan minta nasihat hukum bila sebuah kontrak menyebutnya.

### Memulai dari orang, bukan dari daftar periksa

Daftar periksa penting, tetapi ia hanya menangkap sebagian masalah. Sebuah halaman bisa lulus semua pemeriksaan otomatis dan tetap membingungkan bagi orang yang memakai pembaca layar. Karena itu bab ini menggabungkan dua hal: standar (agar tidak lupa hal yang sudah diketahui) dan pengujian dengan orang (agar menemukan hal yang tidak terpikirkan).

## 7.2 Empat Prinsip dan Tingkat Kepatuhan

Standar yang paling banyak dirujuk untuk web adalah Web Content Accessibility Guidelines, disingkat WCAG, diterbitkan oleh konsorsium web W3C. Versi 2.2 diterbitkan sebagai rekomendasi resmi pada Oktober 2023 (dengan penerbitan ulang berisi perbaikan pada Desember 2024). Cek apakah ada versi lebih baru saat kamu membaca. Prinsipnya juga berguna untuk aplikasi, dokumen, dan media.

WCAG disusun dalam empat prinsip, dalam bahasa Inggris disingkat POUR:

| Prinsip | Pertanyaan | Contoh pelanggaran |
| --- | --- | --- |
| Perceivable (bisa diindra) | Apakah informasi bisa ditangkap lewat indra yang tersedia? | Foto warna lilin tanpa keterangan teks |
| Operable (bisa dioperasikan) | Apakah semua tindakan bisa dilakukan dengan cara masukan yang tersedia? | Menu yang hanya bisa dibuka dengan mengarahkan tetikus |
| Understandable (bisa dipahami) | Apakah isi dan perilakunya bisa dimengerti? | Pesan "Error 417" tanpa penjelasan |
| Robust (kokoh) | Apakah bisa dibaca andal oleh berbagai peramban dan alat bantu? | Tombol palsu yang tidak dikenali pembaca layar |

### Tingkat A, AA, dan AAA

Setiap kriteria WCAG diberi tingkat. Tingkat A adalah kebutuhan paling dasar; tanpanya sebagian orang tidak bisa memakai sama sekali. Tingkat AA menambah kriteria yang menghilangkan hambatan besar yang umum, dan sering menjadi sasaran resmi dalam kontrak atau peraturan. Tingkat AAA lebih ketat, dan tidak selalu mungkin dipenuhi untuk seluruh isi.

Sasaran praktis untuk usaha kecil: jadikan AA sebagai target untuk alur terpenting (memesan, membayar, menghubungi, masuk akun), lalu perluas. Target "seluruh produk langsung AA" sering berakhir tanpa perbaikan apa pun karena terasa terlalu besar. Jangan juga menulis "sesuai WCAG AA" di situs sebelum ada pemeriksaan yang mendukungnya. Klaim yang tidak benar menyesatkan pelanggan yang bergantung padanya.

### Standar bukan tujuan akhir

Kriteria bisa dipenuhi secara harfiah tanpa menolong. Teks alternatif berbunyi "gambar" memenuhi "ada teks alternatif" tetapi tidak berguna. Karena itu baca tiap kriteria bersama pertanyaan: apakah orang yang tidak bisa melihat, mendengar, atau memakai tetikus bisa menyelesaikan tugasnya?

## 7.3 Bisa Diindra: Kontras, Warna, Teks, dan Media

### Kontras warna

Kontras adalah perbedaan terang antara teks dan latar. WCAG mengukurnya dengan rasio dari 1:1 (tidak terbedakan) sampai 21:1 (hitam di atas putih). Rasio dihitung dari luminansi relatif, yaitu ukuran terang yang memperhitungkan kepekaan mata terhadap warna.

```
Rasio = (L terang + 0,05) / (L gelap + 0,05)
```

L adalah luminansi antara 0 (hitam) dan 1 (putih). Kamu tidak perlu menghitung L dari kode warna dengan tangan; alat pemeriksa kontras di peramban atau situs pemeriksa kontras melakukannya. Yang perlu kamu pahami adalah ambang untuk tingkat AA:

- Teks ukuran biasa: minimal 4,5:1.
- Teks besar (kira-kira 24 piksel CSS ke atas, atau sekitar 18,7 piksel ke atas bila tebal): minimal 3:1.
- Komponen antarmuka dan grafik yang penting untuk memahami (garis batas kolom isian, ikon yang membawa arti, penanda fokus): minimal 3:1 terhadap warna di sekitarnya.

Untuk tingkat AAA, ambang teks biasa 7:1 dan teks besar 4,5:1.

Contoh. Sinta, desainer Studio Kanvas, membuat teks keterangan abu-abu muda di atas latar putih karena "terlihat bersih". Luminansi abu-abunya 0,3185, putih 1.

```
Rasio = (1 + 0,05) / (0,3185 + 0,05) = 1,05 / 0,3685 = 2,85
```

Hasilnya di bawah 4,5 dan bahkan di bawah 3. Teks itu gagal. Bila abu-abunya digelapkan sampai luminansi 0,1812:

```
Rasio = 1,05 / (0,1812 + 0,05) = 1,05 / 0,2312 = 4,54
```

Sekarang lulus untuk teks biasa. Perbedaan tampilannya tidak besar, tetapi bagi orang berpenglihatan rendah atau yang membaca di bawah matahari, dampaknya besar.

Ada jebakan pada warna merek. Jingga khas sebuah merek dengan luminansi 0,299 hanya memberi rasio sekitar 3,01 terhadap putih. Teks putih kecil di tombol jingga itu gagal. Tiga jalan keluar: gelapkan jingga untuk tombol, ubah teks tombol menjadi hitam (rasio sekitar 6,98), atau pakai jingga hanya sebagai aksen yang tidak membawa teks. Warna merek tidak harus ditinggalkan; cara pakainya yang diatur.

Perhatikan bahwa angka pembulatan tidak boleh dipakai untuk "meluluskan". Rasio 4,48 tidak sama dengan 4,5.

### Jangan mengandalkan warna saja

Sebagian orang, terutama laki-laki, mengalami buta warna merah-hijau. Bila status pesanan "Lunas" hijau dan "Belum" merah tanpa teks, mereka bisa melihat dua titik yang hampir sama. Dua warna itu juga bisa punya terang yang mirip sehingga hilang saat dicetak hitam-putih. Merah dan hijau pekat bisa memiliki rasio di antara keduanya hanya sekitar 1,1:1.

Aturannya: warna boleh membantu, tetapi arti harus juga disampaikan lewat teks, ikon berbentuk berbeda, pola, atau posisi.

| Kurang | Lebih baik |
| --- | --- |
| Titik hijau atau merah | Ikon centang dan kata "Lunas"; ikon jam dan kata "Belum dibayar" |
| Kolom isian salah hanya bergaris merah | Garis merah, ikon, dan kalimat "Nomor telepon harus diisi" |
| Grafik dua garis beda warna | Beda warna, beda jenis garis, dan label langsung pada garis |

Uji cepat: ubah layar menjadi hitam-putih (banyak ponsel dan komputer punya pengaturan ini) dan lihat apakah semua arti masih terbaca.

### Teks alternatif

Pembaca layar membacakan teks yang dilekatkan pada gambar. Tulisan itu disebut teks alternatif. Ia harus menjelaskan fungsi atau informasi, bukan mendeskripsikan semua yang tampak.

| Gambar | Teks alternatif yang buruk | Yang lebih baik |
| --- | --- | --- |
| Foto lilin di halaman produk | "IMG_2031" | "Lilin aromaterapi warna krem dalam gelas kaca, tinggi sekitar 8 cm" |
| Ikon keranjang sebagai tombol | "ikon" | "Buka keranjang, 2 barang" |
| Hiasan garis pemisah | "garis bunga cantik" | Dikosongkan agar diabaikan |
| Grafik penjualan | "grafik" | Ringkasan temuan, dengan data lengkap dalam tabel di dekatnya |

Untuk warna produk, nama warna harus tertulis. Pelanggan yang tidak melihat foto, atau melihatnya di layar dengan warna yang melenceng, tetap perlu tahu bahwa ini "krem", bukan "putih".

### Ukuran teks dan pembesaran

Teks harus bisa diperbesar sampai 200 persen tanpa hilang atau tumpang tindih. Tingkat AA juga meminta halaman web bisa dibaca di lebar sempit (setara 320 piksel CSS) tanpa harus menggeser ke kiri dan kanan, kecuali untuk isi yang memang butuh dua arah seperti tabel besar atau peta.

Jangan mematikan pembesaran cubit di ponsel. Jangan menaruh informasi penting dalam gambar berisi teks; teks dalam gambar tidak bisa diperbesar dengan rapi dan tidak terbaca pembaca layar. Daftar harga yang dikirim sebagai foto tulisan tangan adalah contoh yang sering terjadi.

### Video dan audio

Studio Kanvas merambah media, jadi ini penting. Kebutuhan dasarnya:

- Takarir (subtitle yang juga menyebut bunyi penting) untuk video bersuara.
- Transkrip untuk siniar atau audio.
- Deskripsi audio, atau narasi yang sudah menyebut hal penting di layar, untuk informasi yang hanya tampak secara visual.
- Tidak ada putar otomatis dengan suara; bila ada, harus mudah dihentikan.

Takarir otomatis bisa menjadi draf awal, tetapi periksa. Nama orang, istilah, dan angka sering salah. Takarir yang menulis "50 ribu" menjadi "15 ribu" bukan gangguan kecil.

## 7.4 Bisa Dioperasikan: Keyboard, Fokus, Sentuhan, dan Waktu

### Semua hal bisa dilakukan dengan keyboard

Banyak orang tidak memakai tetikus: pengguna pembaca layar, orang dengan tremor, orang yang memakai alat masukan khusus yang meniru keyboard, dan orang yang hanya lebih cepat dengan keyboard. Aturannya: apa pun yang bisa dilakukan dengan tetikus harus bisa dilakukan dengan keyboard.

Cara menguji paling murah di dunia: singkirkan tetikus. Tekan Tab untuk maju, Shift+Tab untuk mundur, Enter atau Spasi untuk mengaktifkan, panah untuk pilihan, Escape untuk menutup. Coba selesaikan satu pesanan dari awal sampai akhir. Catat di mana kamu tersesat, terjebak, atau tidak bisa memilih.

Jebakan yang sering:

- Fokus masuk ke jendela kecil dan tidak bisa keluar.
- Menu hanya muncul saat diarahkan tetikus.
- Komponen buatan sendiri (pemilih tanggal, daftar pilihan) tidak menerima keyboard.
- Urutan Tab melompat tidak masuk akal.

### Penanda fokus

Fokus adalah tanda elemen mana yang sedang aktif. Tanpa garis atau sorotan yang terlihat, pengguna keyboard seperti menulis dengan mata tertutup. Desainer kadang menghapus garis fokus bawaan karena dianggap mengganggu tampilan. Jangan dihapus tanpa pengganti yang jelas dan cukup kontras. Pastikan juga elemen yang sedang fokus tidak tertutup oleh bilah menempel di atas atau bawah layar.

### Ukuran target sentuh

Tombol kecil yang berdempetan menyulitkan orang dengan tremor, jari besar, atau yang sedang berjalan. WCAG 2.2 tingkat AA meminta target minimal 24 x 24 piksel CSS, dengan pengecualian, antara lain bila target lebih kecil tetapi berjarak cukup jauh: bayangkan lingkaran berdiameter 24 piksel di tengah target, yang tidak boleh menimpa target lain atau lingkaran tetangganya. Tingkat AAA meminta 44 x 44 piksel. Panduan platform ponsel umumnya menyarankan ukuran sekitar 44 sampai 48 satuan.

Ikuti angka yang lebih lega untuk tindakan utama. Terutama beri jarak antara tombol yang berakibat berlawanan: "Simpan" dan "Hapus pesanan" tidak boleh bersebelahan rapat.

### Gerakan rumit dan seret

Menggeser kartu untuk mengubah status terasa keren, tetapi sulit bagi sebagian orang. Sediakan cara lain yang cukup dengan satu ketukan, misalnya menu "Pindahkan ke" di samping kartu. Hal yang sama berlaku untuk cubit, goyang ponsel, atau tekan lama.

### Waktu dan gerak

Batas waktu menyulitkan orang yang membaca atau mengetik lambat. Bila sesi harus berakhir demi keamanan, beri peringatan dan kesempatan memperpanjang, dan jangan sampai isian yang sudah diketik hilang.

Animasi besar dan gerak otomatis bisa mengganggu konsentrasi atau menimbulkan pusing. Sediakan cara menghentikan, dan hormati pengaturan "kurangi gerakan" di perangkat. Jangan membuat sesuatu berkedip lebih dari tiga kali dalam satu detik karena dapat memicu kejang pada sebagian orang.

## 7.5 Bisa Dipahami: Bahasa, Label, Kesalahan, dan Ingatan

### Bahasa yang jelas

Tulis seperti bicara kepada orang yang sibuk. Kalimat pendek, satu gagasan per kalimat, kata sehari-hari, dan istilah yang konsisten. Jangan menyebut "pesanan" di satu layar, "order" di layar lain, dan "transaksi" di layar ketiga bila artinya sama.

| Sulit | Lebih jelas |
| --- | --- |
| "Silakan melakukan penginputan data kuantitas" | "Isi jumlah" |
| "Otorisasi ditolak" | "Kata sandi salah. Coba lagi atau atur ulang." |
| "Submit" | "Kirim pesanan" |

Bahasa jelas menolong pembaca pemula, orang dengan kesulitan kognitif, dan semua orang yang sedang lelah.

### Label pada kolom isian

Setiap kolom isian harus punya label yang tetap terlihat. Teks bayangan di dalam kotak (placeholder) bukan label: ia hilang begitu orang mengetik, sering berkontras rendah, dan tidak selalu dibaca pembaca layar.

Jelaskan format sebelum orang salah, misalnya "Tanggal ambil (contoh: 24-12-2026)". Tandai kolom wajib dengan kata, bukan hanya bintang merah.

### Pesan kesalahan

Pesan kesalahan yang baik menyebut tiga hal: kolom mana, apa masalahnya, dan cara memperbaiki. Letakkan dekat kolomnya, dan bila form panjang, tampilkan ringkasan di atas dengan tautan ke tiap kolom.

```
Buruk : Data tidak valid.
Baik  : Jumlah lilin harus angka, minimal 1. Kamu mengisi "dua lusin". Isi 24.
```

Jangan mengosongkan seluruh form saat ada satu kesalahan. Untuk tindakan yang berakibat uang atau sulit dibatalkan, beri halaman periksa ulang atau tombol batalkan.

### Konsistensi

Letakkan menu, tombol bantuan, dan pencarian di tempat yang sama di setiap halaman. Ikon yang sama harus berarti sama. Konsistensi mengurangi beban belajar dan sangat penting bagi orang yang mengandalkan pembesar layar karena hanya melihat sebagian layar.

### Jangan membebani ingatan

Jangan memaksa orang mengingat kode dari layar sebelumnya. Bila data sudah pernah diisi dalam proses yang sama, isikan otomatis atau tawarkan pilihan. Untuk masuk akun, izinkan pengelola kata sandi dan tempel; jangan mewajibkan menyalin huruf-huruf secara manual atau memecahkan teka-teki sebagai satu-satunya jalan.

### Contoh terpandu: merapikan instruksi

Bacalah instruksi ambil pesanan versi awal milik Pelita Jaya contoh:

```
Diberitahukan kepada seluruh konsumen bahwa pengambilan barang
pesanan dapat dilakukan setelah dilakukannya pelunasan, dengan
membawa bukti transaksi, pada jam operasional yang berlaku,
kecuali hari tertentu.
```

Masalahnya: satu kalimat panjang, kata pasif, "jam operasional" tidak disebut, dan "hari tertentu" tidak bisa ditindaklanjuti. Versi yang lebih jelas:

```
Cara mengambil pesanan:
1. Lunasi sisa pembayaran.
2. Bawa nota atau tunjukkan pesan konfirmasi.
3. Datang Senin sampai Sabtu, pukul 08.00 sampai 16.00.
Kami tutup pada hari libur nasional.
```

Jam dan hari di atas ilustrasi; isi dengan jam usahamu yang sebenarnya. Daftar bernomor menolong orang yang membaca sambil berjalan, pengguna pembaca layar, dan pembaca pemula. Uji dengan cara sederhana: minta seseorang yang belum pernah mengambil pesanan membaca sekali, lalu menjelaskan kembali dengan kata-katanya sendiri. Bila penjelasannya berbeda dari maksudmu, perbaiki teksnya, bukan orangnya.

### Halaman yang tenang

Gangguan juga hambatan. Jendela yang muncul tiba-tiba, hitung mundur yang menekan, dan spanduk yang bergerak menyulitkan orang dengan gangguan perhatian dan membuat semua orang lebih mudah salah. Satu tujuan utama per layar, tombol utama yang menonjol, dan langkah yang terlihat ("langkah 2 dari 3") menurunkan beban itu. Menekan pelanggan dengan tenggat palsu bukan hanya buruk bagi aksesibilitas tetapi juga menipu.

## 7.6 Kokoh: Struktur, Pembaca Layar, dan Komponen

### Struktur yang bisa dibaca mesin

Pembaca layar tidak melihat ukuran huruf tebal sebagai judul. Ia membaca struktur yang dinyatakan di kode: judul, daftar, tabel, tautan, tombol. Bila "judul" hanya teks biasa yang dibesarkan, pengguna pembaca layar kehilangan kemampuan melompat antarbagian.

Permintaan yang bisa kamu ajukan ke Bayu, pengembang Studio Kanvas:

- Pakai elemen bawaan untuk judul, tombol, tautan, daftar, tabel, dan form.
- Tingkatan judul berurutan, tidak melompat demi tampilan.
- Setiap kolom isian terhubung dengan labelnya.
- Tabel data punya baris kepala yang dinyatakan.
- Bahasa halaman dinyatakan (Indonesia), agar pembaca layar mengucapkannya dengan benar.
- Perubahan penting yang muncul tanpa memuat ulang, seperti "Pesanan tersimpan", diumumkan ke pembaca layar.

### Komponen buatan sendiri

Elemen bawaan sudah punya perilaku keyboard dan dikenali alat bantu. Kotak biasa yang diberi tampilan tombol tidak punya. Ada teknik tambahan bernama ARIA (Accessible Rich Internet Applications) untuk memberi keterangan peran dan keadaan. Aturan yang sering dikutip: lebih baik tidak memakai ARIA daripada memakainya dengan salah. Pakai elemen bawaan dulu; gunakan ARIA hanya bila tidak ada pilihan bawaan, lalu uji.

### Mengenal pembaca layar

Coba sendiri selama lima belas menit, karena pengalaman ini mengubah cara kamu menilai desain.

| Perangkat | Pembaca layar |
| --- | --- |
| Windows | Narator (bawaan), NVDA (gratis, dipasang terpisah dari sumber resminya) |
| Android | TalkBack |
| iPhone dan Mac | VoiceOver |

Pelajari dulu cara mematikannya sebelum menyalakan. Tutup mata atau jauhkan pandangan, lalu coba menemukan tombol pesan. Kamu tidak akan menjadi pengguna mahir dalam sehari, jadi jangan menyimpulkan "alat ini sulit, jadi penggunanya pasti kesulitan". Gunakan percobaan itu untuk menemukan kegagalan jelas: tombol yang hanya dibaca "tombol", gambar yang dibaca nama berkas, atau urutan bacaan kacau.

## 7.7 Di Luar Layar Aplikasi: Dokumen, Pesan, dan Kemasan

Aksesibilitas tidak berhenti di perangkat lunak. Usaha lilin berhubungan dengan pelanggan lewat nota, daftar harga, pesan singkat, dan kemasan.

### Dokumen

- Buat dari teks, bukan foto atau pindaian. PDF hasil pindaian adalah gambar.
- Gunakan gaya judul bawaan pengolah kata.
- Buat tabel sederhana dengan baris kepala; hindari sel gabungan yang rumit.
- Ukuran huruf badan teks yang lega, rata kiri, jarak baris cukup.
- Saat mengekspor ke PDF, pilih opsi yang mempertahankan struktur bila tersedia, lalu coba salin teksnya. Bila tidak bisa disalin, hampir pasti tidak terbaca.

### Pesan singkat

Banyak pesanan usaha kecil berlangsung di aplikasi pesan. Kirim daftar harga juga sebagai teks, bukan hanya gambar. Jangan memenuhi pesan dengan deretan emoji atau huruf hiasan: pembaca layar membacakan nama setiap simbol. Terima pesan suara atau teks, sesuai yang lebih mudah bagi pelanggan, dan balas dalam bentuk yang mereka pilih.

### Kemasan dan label

Untuk lilin, informasi keselamatan harus terbaca oleh orang yang membutuhkannya. Gunakan huruf yang cukup besar, kontras tinggi, dan permukaan yang tidak memantulkan silau. Ikon peringatan disertai kata. Jangan menaruh peringatan hanya di bagian bawah wadah yang tidak terlihat saat dipakai. Bila ada kode yang dipindai untuk petunjuk lengkap, petunjuk inti tetap tertulis di label karena tidak semua orang bisa atau mau memindai. Isi peringatan keselamatan dan kewajiban label harus mengikuti ketentuan yang berlaku; cek yang terbaru, dan jangan menyalin teks dari produk orang lain.

Aroma juga bagian akses: sebagian orang peka terhadap wangi kuat. Menyebut nama aroma dan menyediakan pilihan tanpa pewangi, bila bisa diproduksi dengan aman, adalah keputusan yang layak dibicarakan dengan ayah atau pemegang formulasi.

## 7.8 Menguji Aksesibilitas

Tidak ada satu cara yang cukup. Pakai lapisan dari yang termurah.

### Lapisan 1: pemeriksaan otomatis

Alat pemeriksa di peramban (misalnya fitur audit bawaan atau ekstensi pemeriksa aksesibilitas) menemukan kontras rendah, gambar tanpa teks alternatif, kolom tanpa label, dan kesalahan struktur. Ia cepat dan murah, tetapi hanya menangkap sebagian masalah. Ia tidak tahu apakah teks alternatifmu masuk akal, apakah urutan bacaan benar, atau apakah pesan kesalahan bisa dipahami. Skor tinggi bukan bukti aksesibel.

### Lapisan 2: pemeriksaan manual 20 menit

```
1. Keyboard saja: selesaikan tugas utama dari awal sampai akhir.
2. Fokus: selalu terlihat, urutannya masuk akal, tidak terjebak.
3. Perbesar 200 persen dan sempitkan jendela: tidak ada yang hilang.
4. Hitam-putih: semua status dan kesalahan masih dimengerti.
5. Kontras: periksa teks kecil, tombol, dan garis kolom.
6. Form: sengaja salah isi, baca pesan kesalahannya.
7. Gambar dan ikon: baca teks alternatifnya, apakah berguna.
8. Pembaca layar: cari judul, tombol utama, dan kirim form.
```

### Lapisan 3: uji dengan orang

Bab 6 membahas uji kegunaan dengan sedikit orang. Untuk aksesibilitas, libatkan orang yang memakai alat bantu atau memiliki hambatan relevan. Perhatikan hal berikut.

- Rekrut lewat organisasi atau komunitas dengan permintaan yang terbuka, bukan dengan menebak-nebak siapa di sekitarmu yang "punya kekurangan".
- Beri penghargaan yang pantas atas waktu dan keahlian mereka.
- Minta persetujuan sebelum merekam, jelaskan penggunaan data, dan izinkan berhenti kapan saja.
- Informasi tentang kondisi kesehatan adalah data sensitif. Catat hanya yang perlu, simpan terbatas, dan hapus sesuai janji.
- Biarkan mereka memakai perangkat dan pengaturan sendiri. Kendala sering muncul dari kombinasi itu.
- Siapkan ruang, format persetujuan, dan instruksi yang juga aksesibel.

Satu orang pengguna pembaca layar tidak mewakili semua tunanetra. Anggap temuannya sebagai bukti nyata adanya hambatan, bukan bukti bahwa sisanya aman.

### Mencatat temuan

Tulis temuan agar pengembang bisa bertindak tanpa bertanya ulang.

```
Lokasi   : Form pesanan, tombol kirim
Masalah  : Tombol tidak bisa dicapai dengan Tab
Dampak   : Pengguna keyboard tidak bisa mengirim pesanan
Cara uji : Tekan Tab dari kolom "Catatan"; fokus melompat ke footer
Saran    : Pakai elemen tombol bawaan
Selesai bila: Tombol tercapai dengan Tab dan aktif dengan Enter dan Spasi
```

### Contoh terpandu: form pesanan Kanvas Pesanan

Sinta memeriksa form "Pesanan baru" dengan delapan langkah. Berikut catatannya, yang bisa kamu tiru.

| Langkah | Yang terjadi | Penilaian |
| --- | --- | --- |
| Keyboard | Kolom nama dan jumlah tercapai; pemilih tanggal tidak bisa dibuka dengan Enter | Gagal, menghalangi |
| Fokus | Garis fokus tidak terlihat pada tombol | Gagal |
| Perbesar 200 persen | Tombol "Kirim" turun ke bawah, masih terlihat | Lulus |
| Hitam-putih | Kolom wajib hanya ditandai bintang merah | Perlu diperbaiki |
| Kontras | Teks bantuan abu-abu muda | Gagal |
| Salah isi | Pesan "tidak valid" tanpa menyebut kolom | Gagal |
| Gambar | Ikon kalender dibaca "gambar" | Perlu diperbaiki |
| Pembaca layar | Kolom "Catatan" dibaca tanpa nama | Gagal |

Ringkasan untuk tim: form belum bisa diselesaikan tanpa tetikus karena tanggal. Itu temuan pertama. Solusi yang paling murah mungkin bukan memperbaiki pemilih tanggal buatan sendiri, melainkan menggantinya dengan kolom tanggal bawaan peramban, yang sudah menerima keyboard, lalu menambah contoh format dan nama hari di bawahnya. Komponen bawaan juga tidak sempurna di semua perangkat, jadi uji di ponsel yang dipakai karyawan.

Perhatikan bahwa satu form menghasilkan delapan catatan dalam kurang dari satu jam. Daftar seperti ini biasanya panjang pada pemeriksaan pertama. Jangan berkecil hati; pada siklus berikutnya temuan berkurang bila komponen bersama sudah benar.

### Menguji ulang

Perbaikan belum selesai sampai diuji ulang dengan langkah yang sama yang menemukan masalah. Simpan catatan cara uji di setiap temuan agar siapa pun bisa mengulangnya. Periksa juga bahwa perbaikan tidak merusak hal lain, misalnya fokus yang sekarang dipindah ke pesan kesalahan tetapi membuat pengguna kehilangan posisi di form.

## 7.9 Memprioritaskan dan Memimpin

### Menilai keparahan

Kamu tidak akan memperbaiki semuanya sekaligus. Beri setiap temuan tiga angka:

- Dampak (1 sampai 3): 1 mengganggu, 2 sulit sekali, 3 menghalangi total.
- Jangkauan (1 sampai 3): 1 halaman jarang dipakai, 2 sebagian alur, 3 alur utama.
- Usaha (perkiraan jam).

Skor sederhana:

```
Prioritas = Dampak x Jangkauan / Usaha
```

Skor ini alat diskusi, bukan hakim. Satu aturan mendahului skor: temuan yang menghalangi total (dampak 3) pada alur utama diperbaiki dulu, walaupun usahanya besar. Kalau hanya mengejar skor, kamu akan mengisi minggu dengan perbaikan murah yang tidak membuka jalan bagi siapa pun.

Contoh. Audit Kanvas Pesanan menemukan:

| Temuan | Dampak | Jangkauan | Jam | Skor |
| --- | --- | --- | --- | --- |
| Tombol kirim tidak bisa dengan keyboard | 3 | 3 | 3 | 3,00 |
| Teks keterangan kontras rendah | 2 | 3 | 1 | 6,00 |
| Gambar hiasan punya teks alternatif panjang | 1 | 2 | 0,5 | 4,00 |
| Halaman arsip tidak punya judul | 1 | 1 | 1 | 1,00 |

Skor tertinggi adalah kontras, tetapi tombol kirim dikerjakan pertama karena menghalangi total. Urutan yang masuk akal: tombol kirim, kontras, gambar hiasan, lalu halaman arsip.

### Lebih awal lebih murah

Kontras yang salah pada satu token warna di berkas desain bisa dibetulkan dalam satu jam. Bila warna itu sudah disalin ke 12 layar, mungkin perlu enam jam membetulkan dan dua jam menguji ulang. Angkanya ilustrasi, tetapi polanya umum: keputusan awal menyebar ke mana-mana. Karena itu minta aksesibilitas diperiksa di tahap sketsa dan prototipe, bukan hanya sebelum rilis.

### Masukkan ke cara kerja

Usaha kecil tidak butuh komite. Cukup kebiasaan:

- Pustaka komponen kecil (tombol, kolom isian, pesan kesalahan, jendela) yang sudah diperiksa. Pakai ulang.
- Kriteria selesai untuk setiap fitur baru: bisa dengan keyboard, kontras lulus, label ada, pesan kesalahan jelas.
- Kriteria penerimaan pada kebutuhan yang relevan (cara menulisnya dibahas di TEC1).
- Sekali sebulan, satu orang menjalankan pemeriksaan manual 20 menit pada alur utama.
- Satu cara mudah bagi pelanggan melaporkan hambatan, dan orang yang bertanggung jawab menjawab.

### Saat memakai pustaka, layanan, atau AI

Komponen siap pakai tidak otomatis aksesibel; uji dengan lapisan yang sama. Alat AI bisa membantu menulis draf teks alternatif atau takarir, tetapi orang harus memeriksa. Jangan unggah foto atau rekaman berisi data pribadi pelanggan ke layanan pihak ketiga tanpa izin dan tanpa memahami cara data diproses.

Hati-hati juga dengan alat tambahan yang mengklaim membuat situs otomatis aksesibel hanya dengan satu baris kode. Klaim seperti itu tidak menggantikan perbaikan struktur, label, dan alur.

### Pernyataan aksesibilitas yang jujur

Bila kamu menulis pernyataan aksesibilitas, sebut apa yang sudah diperiksa, kapan, kekurangan yang diketahui, dan cara menghubungi untuk bantuan. Contoh: "Alur pemesanan sudah diuji dengan keyboard pada November 2026. Ekspor laporan PDF belum terbaca baik oleh pembaca layar; hubungi kami dan kami kirim dalam bentuk tabel." Kejujuran ini lebih berguna daripada lencana tanpa dasar.

### Mendelegasikan tanpa melepas tanggung jawab

Kamu bisa meminta desainer memeriksa kontras, pengembang memperbaiki struktur, dan anggota lain menulis takarir. Yang tidak bisa didelegasikan adalah keputusan bahwa alur utama harus bisa dipakai semua orang sebelum dirilis, dan menyediakan waktu untuk itu. Tanyakan setiap akhir siklus: "Tugas apa yang masih tidak bisa diselesaikan tanpa tetikus, tanpa melihat warna, atau tanpa mendengar?"

## 7.10 Studi Kasus

### Kasus 1: Tombol jingga Kanvas Pesanan

Sinta memakai jingga merek untuk tombol "Simpan pesanan" dengan teks putih kecil. Di layar monitor desain terlihat menarik. Saat Dina mencoba di halaman pabrik pada siang hari, ia bertanya, "Tombol simpannya yang mana?" Rasio kontras teks putih di atas jingga itu sekitar 3,01, di bawah ambang 4,5 untuk teks ukuran biasa.

Sinta menawarkan memperbesar teks supaya masuk kategori teks besar, sehingga 3:1 cukup. Secara teknis mungkin, tetapi nilainya pas-pasan dan tombol itu dipakai di bawah cahaya keras. Tim memilih menggelapkan jingga khusus untuk tombol (rasio sekitar 5,71) dan tetap memakai jingga terang untuk hiasan tanpa teks. Mereka juga mencatat keputusan itu di pustaka komponen agar tidak diulang.

Pelajaran: ambang minimum adalah lantai, bukan sasaran nyaman. Konteks pemakaian ikut menentukan.

### Kasus 2: Pelanggan yang tidak bisa memesan

Sebuah toko suvenir, pelanggan Pelita Jaya, mempekerjakan Ibu Ratna (fiktif) yang berpenglihatan rendah dan memakai pembesar layar. Ia berhenti memakai form daring dan menelepon Dina untuk setiap pesanan. Dina mengira Ibu Ratna "tidak suka teknologi".

Saat diminta izin dan mencoba bersama, terlihat tiga hal. Pesan kesalahan muncul di paling atas halaman, sementara ia sedang memperbesar bagian bawah, sehingga tidak pernah melihatnya. Kolom warna hanya menampilkan kotak warna tanpa nama. Daftar harga adalah gambar.

Perbaikan: pesan kesalahan muncul di dekat kolom dan fokus dipindah ke sana; nama warna ditulis di samping kotak; daftar harga dibuat teks. Sementara perbaikan dikerjakan, jalur telepon tetap dilayani tanpa membuat Ibu Ratna merasa merepotkan.

Pelajaran: orang yang "memilih cara lama" mungkin sedang menghindari hambatan. Tanyakan dengan hormat, jangan menebak.

### Kasus 3: Video promosi tanpa takarir

Studio Kanvas membuat video pendek cara merawat lilin untuk Pelita Jaya. Narasi menyebut "potong sumbu sebelum dinyalakan" sambil menampilkan contoh, tanpa teks. Raka berpendapat takarir membuat tampilan ramai dan menambah dua jam kerja.

Banyak orang menonton tanpa suara, dan penonton tuli tidak mendapat informasi keselamatan sama sekali. Tim memutuskan takarir wajib pada semua video berisi petunjuk, diperiksa orang, bukan hanya hasil otomatis. Instruksi keselamatan juga ditulis di deskripsi video dan di kartu dalam kemasan. Panjang sumbu yang disarankan harus diambil dari pemegang proses produksi, bukan dikarang tim media.

Pelajaran: untuk informasi keselamatan, jalur tunggal (hanya suara, hanya gambar, hanya warna) berisiko.

## 7.11 Kesalahan Umum

**Menganggapnya pekerjaan akhir.** Memeriksa sehari sebelum rilis membuat perbaikan mahal dan sering ditunda. Periksa sejak sketsa.

**Percaya pada skor alat otomatis.** Alat menemukan sebagian masalah saja. Keyboard dan orang tetap diperlukan.

**Menghapus penanda fokus demi estetika.** Ganti dengan penanda yang lebih indah, jangan dihilangkan.

**Teks bayangan sebagai label.** Label harus tetap terlihat.

**Warna sebagai satu-satunya tanda.** Tambahkan teks atau bentuk.

**Membuat versi "khusus" yang terpisah.** Halaman khusus biasanya tertinggal pembaruan. Perbaiki produk utamanya.

**Menebak kondisi pengguna atau mengumpulkan data kesehatan tanpa perlu.** Tanyakan kebutuhan ("cara apa yang memudahkan kamu?"), bukan diagnosis.

**Mengklaim patuh tanpa bukti.** Pernyataan harus sesuai dengan apa yang diuji.

**Menunggu sempurna.** Memperbaiki satu penghalang di alur utama hari ini lebih berarti daripada rencana besar yang tidak pernah dimulai.

## Rangkuman

Aksesibilitas adalah mutu rancangan bagi orang dengan kemampuan dan keadaan yang beragam. Hambatan bisa permanen, sementara, atau situasional, dan perbaikan untuk yang satu sering menolong banyak orang.

WCAG memberi empat prinsip: bisa diindra, bisa dioperasikan, bisa dipahami, dan kokoh, dengan tingkat A, AA, dan AAA. AA untuk alur utama adalah sasaran praktis. Kontras teks biasa minimal 4,5:1, teks besar dan komponen penting 3:1. Arti tidak boleh bergantung pada warna saja. Semua fungsi harus bisa dengan keyboard, fokus harus terlihat, target sentuh cukup besar, label tetap terlihat, dan pesan kesalahan menunjukkan cara memperbaiki.

Uji berlapis: alat otomatis, pemeriksaan manual, dan orang yang memakai alat bantu dengan persetujuan dan perlindungan data. Prioritaskan dengan dampak, jangkauan, dan usaha, tetapi dahulukan penghalang total di alur utama. Masukkan ke kebiasaan tim dan nyatakan kekurangan dengan jujur.

## Glosarium

- **Aksesibilitas:** sejauh mana produk, layanan, atau informasi bisa dipakai orang dengan kemampuan beragam.
- **Alat bantu:** perangkat atau perangkat lunak yang membantu memakai teknologi, misalnya pembaca layar atau pembesar layar.
- **ARIA:** tambahan pada kode web untuk memberi tahu alat bantu peran dan keadaan sebuah komponen.
- **Fokus:** elemen yang sedang menerima masukan keyboard.
- **Kontras:** perbandingan terang antara dua warna, dinyatakan sebagai rasio.
- **Luminansi relatif:** ukuran terang warna dari 0 sampai 1.
- **Pembaca layar:** perangkat lunak yang membacakan isi layar atau meneruskannya ke perangkat braille.
- **Takarir:** teks pada video yang menuliskan ucapan dan bunyi penting.
- **Target sentuh:** area yang menerima ketukan atau klik.
- **Teks alternatif:** teks pengganti untuk gambar yang menyampaikan informasi atau fungsinya.
- **WCAG:** panduan aksesibilitas konten web dari W3C.

## Soal Latihan

### A. Konsep

1. Jelaskan perbedaan hambatan permanen, sementara, dan situasional, dengan satu contoh masing-masing dari usahamu atau contoh di bab. Mengapa ketiganya tidak boleh dianggap sama?
2. Sebutkan empat prinsip WCAG dan beri satu pelanggaran untuk tiap prinsip pada sebuah form pesanan.
3. Mengapa skor tinggi dari alat pemeriksa otomatis belum cukup untuk menyatakan sebuah halaman aksesibel? Beri dua contoh masalah yang bisa lolos.
4. Mengapa teks bayangan di dalam kolom isian bukan pengganti label?
5. Apa yang harus dijaga terkait persetujuan dan privasi saat menguji dengan orang yang memakai alat bantu?

### B. Hitungan dan Penerapan

6. Teks abu-abu dengan luminansi 0,1812 dan teks abu-abu lain dengan luminansi 0,3185 sama-sama di atas latar putih (luminansi 1). Hitung rasio keduanya. Mana yang lulus AA untuk teks ukuran biasa?
7. Sebuah tombol memakai jingga berluminansi 0,299. Hitung rasio bila teksnya putih (1) dan bila teksnya hitam (0). Teks tombol berukuran biasa. Pilihan mana yang lulus, dan apa yang akan kamu sarankan?
8. Bilah alat berisi empat ikon berukuran 20 x 20 piksel CSS dengan jarak antarikon 2 piksel dalam satu baris. Apakah memenuhi ukuran target minimum 24 piksel atau pengecualian jaraknya? Tunjukkan hitungannya dan usulkan perbaikan.
9. Hitung skor prioritas (dampak x jangkauan / jam) dan tentukan urutan pengerjaan: (P) form pembayaran tidak bisa dengan keyboard, dampak 3, jangkauan 3, 6 jam; (Q) status hanya dibedakan warna di daftar pesanan, dampak 2, jangkauan 3, 2 jam; (R) gambar produk tanpa teks alternatif, dampak 2, jangkauan 2, 1 jam; (S) animasi di halaman "Tentang kami" tidak bisa dihentikan, dampak 1, jangkauan 1, 0,5 jam. Jelaskan bila urutanmu berbeda dari urutan skor.
10. Membetulkan warna pada token desain memerlukan 1 jam. Membetulkannya setelah tersebar memerlukan 0,5 jam untuk tiap dari 12 layar ditambah 2 jam uji ulang. Dengan biaya kerja Rp100.000 per jam (ilustrasi), hitung biaya kedua skenario, selisih, dan perbandingannya. Apa batasan kesimpulan dari hitungan ini?

### C. Kasus

11. Raka ingin meluncurkan Kanvas Pesanan minggu depan. Temuan: tombol "Kirim" tidak bisa dipakai dengan keyboard, teks bantuan kontrasnya 2,85, dan laporan bulanan hanya tersedia sebagai gambar. Waktu perbaikan tersisa 8 jam; perkiraannya 3 jam, 1 jam, dan 10 jam. Apa keputusanmu, apa yang diberitahukan kepada pengguna, dan apa rencana sesudahnya?
12. Seorang pelanggan institusi meminta Studio Kanvas menulis "produk kami 100 persen sesuai WCAG AA" di proposal. Studio baru menjalankan alat otomatis pada halaman utama. Raka mengusulkan setuju saja dan memasang alat tambahan "otomatis aksesibel". Tanggapi usul itu dan rancang langkahmu.

## Tugas Lapangan: Audit Satu Alur dalam Tiga Jam

Pilih satu alur yang benar-benar dipakai: memesan lilin, melihat daftar harga, atau mendaftar di produk software-mu.

1. Tulis tugas pengguna dalam satu kalimat, misalnya "memesan 24 lilin warna krem untuk diambil hari Jumat".
2. Jalankan delapan langkah pemeriksaan manual pada 7.8. Untuk nota, daftar harga, atau label, ganti langkah yang tidak berlaku dengan: baca dalam hitam-putih, baca dari jarak lengan, coba salin teksnya.
3. Catat minimal lima temuan dengan format lokasi, masalah, dampak, cara uji, saran, dan syarat selesai.
4. Beri skor dampak, jangkauan, dan usaha, lalu urutkan.
5. Perbaiki atau delegasikan satu penghalang terpenting, dan uji ulang.
6. Bila bisa, minta satu orang yang berbeda kemampuannya (misalnya lansia di keluarga yang bersedia) mencoba. Minta izin, jangan merekam wajah atau data pribadi tanpa persetujuan, dan tanyakan apa yang membuatnya ragu.

Hasil akhir: satu halaman temuan, satu perbaikan yang sudah diuji, dan tiga kriteria selesai yang akan kamu terapkan pada fitur berikutnya.

## Bacaan Lanjutan

- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*. Dokumen resmi; baca bersama halaman penjelasan "Understanding" untuk tiap kriteria.
- Sarah Horton dan Whitney Quesenbery, *A Web for Everyone: Designing Accessible User Experiences* (Rosenfeld Media, 2014).
- Kat Holmes, *Mismatch: How Inclusion Shapes Design* (MIT Press, 2018).
- Heydon Pickering, *Inclusive Design Patterns* (Smashing Magazine, 2016). Lebih teknis, cocok diteruskan ke pengembang.
- Steve Krug, *Don't Make Me Think*, edisi revisi. Ada bab tentang aksesibilitas dan banyak tentang kejelasan.
