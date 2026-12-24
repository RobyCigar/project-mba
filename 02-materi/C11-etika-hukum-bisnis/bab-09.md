# Bab 9. Data, Privasi, dan Etika AI

Bab ini bersifat edukasi, bukan nasihat hukum. Aturan data pribadi, hak cipta, dan AI sedang bergerak cepat, baik di Indonesia maupun di negara lain. Setiap kali kamu membaca angka, tenggat, atau kewajiban di bab ini, anggap itu titik awal untuk dicek: **cek yang terbaru**.

## Tujuan Belajar

Setelah bab ini, kamu diharapkan bisa:

1. Membedakan data pribadi dari data lain, dan mengenali data yang lebih sensitif.
2. Menjelaskan peran subjek data, pengendali, dan prosesor, serta dasar yang membuat pemrosesan data boleh dilakukan.
3. Memetakan aliran data di usahamu, dari dikumpulkan sampai dihapus.
4. Menyusun langkah pengamanan dasar dan rencana saat terjadi kebocoran.
5. Mengenali sumber bias pada sistem otomatis dan memeriksanya dengan hitungan sederhana.
6. Menimbang risiko hak cipta, kerahasiaan, dan kejujuran saat memakai AI generatif.
7. Menulis aturan pakai AI yang ringkas dan benar-benar dijalankan.

## Cara Belajar Bab Ini

Sediakan sekitar satu minggu. Sambil membaca, buka daftar kontak di ponselmu, folder pesanan, dan akun layanan yang dipakai usahamu. Tanyakan satu hal berulang-ulang: "Ini data siapa, dan apa yang akan ia katakan kalau melihat cara saya menyimpannya?" Kerjakan tabel peta data di 9.4 langsung untuk usahamu, jangan menunggu selesai membaca. Untuk bagian AI, coba satu alat AI yang biasa kamu pakai dan baca halaman ketentuan data miliknya. Ketentuan itu sering berubah, jadi catat tanggal kamu membacanya.

## 9.1 Mengapa Usaha Kecil Pun Harus Peduli

Banyak pemilik usaha mengira urusan privasi hanya untuk bank, marketplace, atau perusahaan teknologi besar. Coba lihat apa yang dipegang pabrik lilin kecil: nama dan nomor telepon pembeli, alamat kirim, catatan utang piutang pelanggan, foto KTP karyawan, nomor rekening untuk upah, mungkin surat keterangan sakit. Software company memegang lebih banyak lagi: basis data milik klien, log pengguna aplikasi, rekaman rapat, daftar pelanggan newsletter, dan data yang diunggah ke layanan AI.

Ada tiga alasan untuk peduli.

Pertama, **orang di balik data bisa dirugikan**. Nomor telepon yang bocor dipakai untuk penipuan. Alamat rumah yang tersebar membuat orang tidak aman. Catatan kesehatan karyawan yang jadi bahan obrolan merusak martabatnya. Ini kerangka deontologi dari bab 1: orang tidak boleh diperlakukan hanya sebagai sumber data.

Kedua, **ada aturan hukum**. Indonesia memiliki Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi (sering disingkat UU PDP). Undang-undang ini memuat kewajiban, hak, dan sanksi. Aturan pelaksana, lembaga pengawas, dan cara penegakannya perlu dicek yang terbaru.

Ketiga, **kepercayaan adalah aset**. Klien software tidak akan menyerahkan datanya kepada tim yang menyimpan kata sandi di grup obrolan. Toko pelanggan tidak senang kalau nomornya tiba-tiba dipakai pihak lain untuk menawarkan barang.

## 9.2 Apa Itu Data Pribadi

**Data pribadi** (personal data) adalah data tentang orang perseorangan yang teridentifikasi atau dapat diidentifikasi, baik dari data itu sendiri maupun bila digabung dengan informasi lain. Kata kuncinya adalah "dapat diidentifikasi". Nama jelas data pribadi. Tetapi "pelanggan di blok C yang selalu pesan lilin ungu setiap bulan" juga bisa menunjuk satu orang.

UU PDP membedakan data yang **bersifat spesifik** dan yang **bersifat umum**. Secara garis besar:

| Jenis | Contoh | Di usaha kecil muncul sebagai |
|---|---|---|
| Spesifik | Data kesehatan, biometrik, genetika, catatan kejahatan, data anak, data keuangan pribadi | Surat sakit, sidik jari mesin absen, rekening upah |
| Umum | Nama lengkap, jenis kelamin, kewarganegaraan, agama, status perkawinan, data gabungan yang mengenali orang | Daftar kontak, alamat kirim, data karyawan |

Rincian kategorinya perlu dicek di teks undang-undang dan aturan pelaksananya. Yang penting untuk praktik: makin sensitif datanya dan makin besar kerugian bila bocor, makin ketat penanganannya.

### Data yang bukan data pribadi

Total penjualan per bulan, stok parafin, dan resep warna bukan data pribadi. Resep warna tetap rahasia, tetapi dilindungi lewat jalan lain, yaitu rahasia dagang (lihat bab 8). Jangan mencampur dua hal ini: "rahasia usaha" dan "data pribadi" punya pemilik kepentingan yang berbeda. Rahasia dagang melindungi usahamu. Pelindungan data pribadi melindungi orang yang datanya kamu pegang.

### Anonim dan pseudonim

Data **anonim** tidak bisa lagi dikaitkan ke orang tertentu dengan cara yang wajar. Data **pseudonim** mengganti identitas dengan kode, tetapi kuncinya masih ada. Menulis "Pelanggan P-07" lalu menyimpan daftar kode di file sebelah berarti pseudonim, bukan anonim. Pseudonim tetap berguna sebagai pengaman, tetapi jangan menganggap kewajiban selesai.

## 9.3 Pihak dan Prinsip Dasar

### Tiga peran

- **Subjek data**: orang yang datanya diproses.
- **Pengendali data** (data controller): pihak yang menentukan tujuan dan cara pemrosesan.
- **Prosesor data** (data processor): pihak yang memproses atas nama pengendali.

Pabrik lilin yang mengumpulkan alamat pembeli adalah pengendali. Kalau Studio Kanvas (fiktif) membuat dan mengoperasikan sistem pesanan untuk klien, klien biasanya pengendali dan Studio Kanvas prosesor. Tetapi kalau Studio Kanvas diam-diam memakai data klien untuk melatih modelnya sendiri, ia menentukan tujuan baru dan posisinya berubah. Karena itu kontrak proyek (bab 4) perlu menulis peran dengan jelas.

### Kata "pemrosesan" sangat luas

Mengumpulkan, menyimpan, mengolah, memperbaiki, menampilkan, mengirim, menyebarkan, dan menghapus semuanya termasuk pemrosesan. Menyimpan foto KTP di galeri ponsel adalah pemrosesan.

### Dasar pemrosesan

Pengendali perlu punya **dasar pemrosesan** yang sah. UU PDP mengenal beberapa, secara ringkas:

| Dasar | Contoh |
|---|---|
| Persetujuan yang sah untuk tujuan tertentu | Pelanggan setuju menerima promosi lewat pesan |
| Pelaksanaan perjanjian | Alamat dipakai untuk mengirim pesanan |
| Kewajiban hukum | Data karyawan untuk pajak dan jaminan sosial |
| Kepentingan vital | Menghubungi keluarga saat karyawan kecelakaan |
| Tugas kepentingan umum atau kewenangan | Umumnya untuk badan publik |
| Kepentingan yang sah, dengan menimbang hak subjek data | Mencatat akses sistem untuk mencegah penyalahgunaan |

Persetujuan sering dipakai sebagai jawaban untuk segalanya, padahal tidak selalu tepat. Karyawan yang "setuju" sidik jarinya direkam karena takut kehilangan pekerjaan tidak sepenuhnya bebas. Sediakan alternatif, misalnya absen manual, dan jelaskan alasannya.

### Prinsip yang mudah diingat

1. **Tujuan jelas.** Tahu untuk apa data dikumpulkan sebelum mengumpulkan.
2. **Seperlunya** (data minimization). Kalau kirim barang tidak butuh tanggal lahir, jangan minta.
3. **Transparan.** Orang tahu apa yang dikumpulkan dan untuk apa.
4. **Akurat.** Data salah bisa merugikan, misalnya catatan utang yang keliru.
5. **Aman.** Lindungi dari akses, perubahan, dan kehilangan.
6. **Ada batas waktu.** Hapus atau anonimkan ketika tujuannya selesai dan tidak ada kewajiban menyimpan.
7. **Bisa dipertanggungjawabkan.** Kamu dapat menunjukkan apa yang sudah dilakukan.

### Hak subjek data

Subjek data punya sejumlah hak, antara lain: mendapat informasi, mengakses dan meminta salinan, memperbaiki, meminta penghentian pemrosesan atau penghapusan, menarik persetujuan, keberatan atas keputusan yang semata-mata otomatis dan berdampak penting, serta menuntut ganti rugi. Hak-hak ini memiliki syarat dan pengecualian, jadi cek teksnya. Secara praktis, siapkan satu jalur: nomor atau email tempat orang bisa meminta datanya dilihat, dibetulkan, atau dihapus, dan satu orang yang bertanggung jawab menjawab.

## 9.4 Memetakan Aliran Data

Kamu tidak bisa melindungi data yang tidak kamu tahu keberadaannya. **Peta data** (data map) adalah tabel sederhana tentang data apa, dari siapa, untuk apa, disimpan di mana, siapa yang bisa melihat, dibagikan ke siapa, dan kapan dihapus.

Contoh untuk Pelita Jaya (fiktif):

| Data | Tujuan | Lokasi | Akses | Dibagikan ke | Simpan sampai |
|---|---|---|---|---|---|
| Kontak dan alamat pembeli | Kirim pesanan | Ponsel Pak Hasan, buku pesanan | Siapa pun yang pegang ponsel | Kurir | Belum ditentukan |
| Catatan piutang toko | Penagihan | Buku dan spreadsheet | Dina, Pak Hasan | Tidak ada | Sesuai kewajiban pencatatan |
| Fotokopi KTP karyawan | Administrasi | Laci meja | Keluarga dan tamu | Tidak ada | Selamanya |
| Rekening karyawan | Upah | Aplikasi bank | Dina | Bank | Selama bekerja |
| Foto karyawan di media sosial | Promosi | Akun usaha | Publik | Publik | Tidak jelas |

Tiga temuan langsung terlihat. Ponsel tanpa kunci memuat semua kontak. Fotokopi KTP tergeletak di tempat yang bisa dijangkau tamu. Foto karyawan dipakai promosi tanpa pernah ditanya.

Perbaikannya murah: kunci layar dan akun terpisah untuk usaha, laci berkunci, dan meminta izin tertulis sederhana sebelum memajang foto, dengan hak menolak tanpa akibat. Untuk urusan lama simpan atau hapus, tanyakan kewajiban penyimpanan dokumen pajak dan ketenagakerjaan (lihat bab 5 dan bab 7) sebelum membuang apa pun.

### Peta untuk software company

Untuk Studio Kanvas, tambahkan kolom **lingkungan** (produksi, pengujian, laptop developer) dan **vendor** (penyedia cloud, email, analitik, model AI). Kebocoran sering terjadi bukan di server utama, melainkan di salinan data pelanggan asli yang dipakai untuk pengujian di laptop. Aturan sederhananya: pakai data tiruan untuk pengujian, dan kalau terpaksa memakai data asli, minta izin tertulis, batasi, dan hapus setelahnya.

### Transfer ke luar negeri

Banyak layanan cloud dan AI menyimpan atau memproses data di luar Indonesia. UU PDP mengatur syarat transfer semacam itu. Catat di peta data negara atau wilayah tempat vendor memproses, lalu cek yang terbaru soal syaratnya.

## 9.5 Pengamanan Dasar

Keamanan bukan produk yang dibeli sekali. Ia kebiasaan. Langkah berikut murah dan menutup sebagian besar celah yang umum:

1. Kata sandi unik dan kuat, disimpan di pengelola kata sandi, bukan di grup obrolan.
2. **Verifikasi dua langkah** (two-factor authentication) pada email, bank, media sosial, dan cloud.
3. **Hak akses seperlunya** (least privilege). Tidak semua orang perlu melihat semua hal.
4. Cabut akses di hari seseorang berhenti atau proyek selesai.
5. Cadangan (backup) rutin, dan sesekali coba memulihkannya. Cadangan yang tidak pernah diuji belum tentu bisa dipakai.
6. Perbarui perangkat lunak.
7. Ajari tim mengenali pesan tipuan (phishing), termasuk suara atau pesan yang meniru atasan. AI membuat tiruan semacam ini makin meyakinkan.
8. Aturan konfirmasi: perubahan nomor rekening supplier atau permintaan transfer mendadak harus dicek lewat saluran kedua.

### Menimbang biaya pengaman

Pengaman bisa ditimbang dengan nilai harapan dari bab 1. Contoh **angka ilustrasi terpisah**: Studio Kanvas memperkirakan peluang kebocoran yang serius 8 persen per tahun dengan kerugian Rp 100.000.000. Nilai harapan kerugiannya Rp 8.000.000 per tahun. Paket pengaman seharga Rp 3.500.000 per tahun diperkirakan menurunkan peluang menjadi 2 persen, sehingga kerugian harapan tinggal Rp 2.000.000. Total beban harapan dengan pengaman Rp 5.500.000, lebih rendah Rp 2.500.000.

Dua peringatan. Angka peluang itu perkiraan kasar, jadi uji dengan beberapa nilai. Dan hitungan ini hanya melihat kerugian usaha, padahal orang yang datanya bocor juga menanggung kerugian. Kewajiban hukum dan moral tidak gugur hanya karena hitungan usaha terlihat tidak menguntungkan.

## 9.6 Saat Data Bocor

**Kegagalan pelindungan data** mencakup data yang diakses, diungkapkan, diubah, hilang, atau dimusnahkan tanpa hak. Ponsel usaha hilang, file terkirim ke orang salah, atau akun diambil alih semuanya termasuk yang perlu dinilai.

UU PDP mewajibkan pengendali memberi tahu secara tertulis kepada subjek data dan lembaga yang berwenang dalam waktu paling lambat 3 x 24 jam, dengan isi antara lain data yang terungkap, kapan dan bagaimana, serta upaya penanganan. Cek yang terbaru soal lembaga tujuan, format, dan cara penerapannya. Jangan menunggu insiden untuk mencari tahu.

Siapkan lembar tanggap insiden satu halaman:

1. **Hentikan.** Cabut akses, ganti kata sandi, matikan tautan yang terbuka.
2. **Simpan bukti.** Catat waktu, tangkapan layar, log. Jangan menghapus jejak karena panik.
3. **Nilai.** Data apa, berapa orang, seberapa sensitif, sudah disebar atau belum.
4. **Beritahu.** Orang yang terdampak, klien sesuai kontrak, lembaga sesuai aturan.
5. **Bantu.** Beri saran konkret, misalnya waspada telepon yang meminta kode.
6. **Perbaiki.** Cari akar masalah, bukan kambing hitam.

Contoh pesan yang jujur: "Kemarin sore daftar pesanan berisi nama dan nomor telepon Anda terkirim ke pihak yang tidak berhak. Kami sudah meminta file dihapus, tetapi belum bisa memastikan tidak disalin. Mohon waspada terhadap pesan yang mengatasnamakan kami. Kami tidak pernah meminta kode verifikasi." Tidak ada kalimat "demi kenyamanan Anda" yang mengaburkan fakta.

Orang yang melapor kesalahannya sendiri jangan dihukum karena melapor. Kalau dihukum, insiden berikutnya akan disembunyikan.

## 9.7 AI dan Keputusan Otomatis

**Kecerdasan buatan** (artificial intelligence, AI) di bab ini mencakup sistem yang belajar pola dari data untuk memberi prediksi, rekomendasi, atau konten. **AI generatif** menghasilkan teks, gambar, suara, atau kode. Kemampuan, harga, dan ketentuan produk AI berubah sangat cepat, jadi cek yang terbaru sebelum memutuskan apa pun yang bergantung pada alat tertentu.

Tiga sifat membuat AI perlu perhatian etika:

- **Skala.** Satu aturan yang keliru diterapkan ke ribuan orang sekaligus.
- **Kabur.** Sering sulit menjelaskan mengapa satu keputusan keluar.
- **Terlihat meyakinkan.** Jawaban salah ditulis dengan nada yang sama mantapnya dengan jawaban benar.

### Kasus: chatbot Air Canada

Pada 2024, sebuah tribunal di British Columbia, Kanada, memutus perkara Moffatt melawan Air Canada. Chatbot di situs maskapai memberi informasi keliru tentang tarif untuk penumpang yang berduka. Air Canada antara lain berargumen bahwa chatbot itu seperti entitas terpisah yang bertanggung jawab atas ucapannya sendiri. Tribunal menolak argumen itu dan menyatakan perusahaan bertanggung jawab atas informasi di situsnya. Pelajarannya: menyerahkan percakapan ke mesin tidak menyerahkan tanggung jawab. Hasil hukum di negara lain tidak otomatis berlaku di Indonesia, tetapi logika etikanya sama.

## 9.8 Bias: Dari Mana Datangnya

**Bias** pada sistem AI adalah kecenderungan yang sistematis merugikan kelompok tertentu secara tidak adil. Sumbernya beberapa:

| Sumber | Penjelasan | Contoh |
|---|---|---|
| Data historis | Data merekam keputusan lama yang timpang | Model rekrutmen belajar dari tim yang dulu hanya merekrut satu kampus |
| Representasi | Kelompok tertentu sedikit di data | Pengenalan suara buruk untuk logat daerah |
| Variabel pengganti (proxy) | Variabel tampak netral tetapi mewakili hal sensitif | Alamat mewakili tingkat ekonomi |
| Pilihan target | Yang diprediksi bukan yang sebenarnya diinginkan | "Lama bekerja" dipakai sebagai ukuran "pekerja bagus" |
| Cara pakai | Sistem dipakai di konteks yang berbeda dari saat dibuat | Skor kredit toko kota dipakai untuk warung desa |
| Umpan balik | Keputusan sistem membentuk data berikutnya | Yang tidak diberi tempo tidak pernah sempat membuktikan bisa bayar |

Reuters pada 2018 melaporkan bahwa Amazon menghentikan alat penyaring lamaran eksperimental karena alat itu cenderung merugikan pelamar perempuan, sebab belajar dari lamaran masa lalu yang didominasi laki-laki. Penelitian Gender Shades oleh Joy Buolamwini dan Timnit Gebru pada 2018 menemukan bahwa beberapa sistem komersial untuk mengklasifikasi gender dari foto jauh lebih sering salah pada perempuan berkulit gelap daripada pada laki-laki berkulit terang. Produk-produk itu sudah banyak berubah sejak itu, tetapi cara mengujinya tetap relevan: ukur kesalahan per kelompok, bukan hanya rata-rata.

### Menghapus kolom sensitif tidak cukup

Banyak orang menghapus kolom jenis kelamin lalu menganggap sistem sudah adil. Variabel pengganti tetap membawa informasi itu. Justru untuk memeriksa keadilan, kamu sering perlu data kelompok, yang harus dikumpulkan dengan dasar yang sah dan diamankan.

### Memeriksa dengan hitungan

Contoh **angka ilustrasi terpisah**. Studio Kanvas membuat alat penyaring lamaran. Dari 200 pelamar kelompok A, 60 diloloskan. Dari 100 pelamar kelompok B, 18 diloloskan.

```
Tingkat lolos A = 60 / 200 = 30%
Tingkat lolos B = 18 / 100 = 18%
Rasio B terhadap A = 18% / 30% = 0,60
```

Di Amerika Serikat ada patokan kasar bernama **aturan empat per lima** (four-fifths rule): rasio di bawah 0,80 menjadi tanda untuk diperiksa lebih jauh. Itu bukan aturan Indonesia dan bukan bukti diskriminasi, hanya alarm.

Lalu periksa di antara pelamar yang menurut penilaian manusia memang layak. Misalkan kelompok A punya 50 pelamar layak dan 40 diloloskan, kelompok B punya 25 pelamar layak dan 14 diloloskan.

```
Lolos di antara yang layak, A = 40 / 50 = 80%
Lolos di antara yang layak, B = 14 / 25 = 56%
```

Ini lebih mengkhawatirkan: pelamar layak dari kelompok B jauh lebih sering ditolak. Perlu diingat juga bahwa penilaian "layak" oleh manusia bisa mengandung bias sendiri.

Keadilan punya beberapa definisi: tingkat lolos sama, tingkat kesalahan sama, atau skor yang berarti sama bagi semua kelompok. Secara matematis, dalam banyak keadaan tidak semuanya bisa dipenuhi sekaligus. Perdebatan tentang COMPAS, alat penilai risiko residivisme di Amerika yang disorot ProPublica pada 2016, menggambarkan hal ini. Jadi memilih ukuran keadilan adalah keputusan etika, bukan urusan teknis semata. Tulis pilihanmu dan alasannya.

### Pengaman praktis

1. Tentukan dulu keputusan apa yang boleh dibantu AI dan apa yang harus diputuskan manusia.
2. Uji dengan kasus dari beberapa kelompok sebelum dipakai, ulangi berkala.
3. Beri orang jalan untuk meminta penjelasan dan peninjauan oleh manusia.
4. Pastikan **manusia yang meninjau** (human in the loop) punya waktu, informasi, dan wewenang untuk berbeda pendapat. Kalau ia hanya menekan "setuju" 300 kali sehari, ia bukan pengaman.
5. Catat versi sistem dan keputusan penting agar bisa ditelusuri.

## 9.9 AI Generatif: Kerahasiaan dan Kejujuran

### Apa yang boleh dimasukkan

Teks yang kamu tempel ke layanan AI dikirim ke server pihak lain. Tergantung paket dan pengaturan, teks itu bisa disimpan, ditinjau, atau dipakai untuk perbaikan model. Cek ketentuan yang terbaru. Pada 2023 diberitakan bahwa Samsung membatasi pemakaian alat AI publik setelah karyawan memasukkan informasi internal, termasuk kode.

Gunakan tiga warna:

| Warna | Contoh | Aturan |
|---|---|---|
| Hijau | Teks publik, ide umum, data tiruan | Boleh |
| Kuning | Draf internal tanpa nama, potongan kode umum | Boleh pada akun dan pengaturan yang disetujui |
| Merah | Data pribadi, rahasia klien, kata sandi dan kunci API, resep warna Pelita Jaya | Tidak boleh, kecuali ada perjanjian dan pengaman yang jelas |

Takaran pewarna yang susah payah dikumpulkan dari Pak Hasan tidak perlu ditempel ke layanan publik hanya untuk dirapikan jadi tabel. Ganti dengan angka tiruan dulu, lalu isi angka asli di komputer sendiri.

### Jawaban yang dikarang

Model bahasa bisa menghasilkan pernyataan yang salah dengan yakin, sering disebut **halusinasi** (hallucination): kutipan undang-undang yang tidak ada, referensi fiktif, takaran bahan yang berbahaya. Aturan praktis: makin besar akibat bila salah, makin wajib diverifikasi ke sumber asli. Untuk hukum, keselamatan, dan uang, AI adalah asisten pencari pertanyaan, bukan penentu jawaban.

Kode yang dibuat AI juga perlu ditinjau: celah keamanan, pustaka yang tidak ada atau berbahaya, dan lisensi yang tidak cocok.

### Keterbukaan

Kapan harus memberi tahu bahwa AI dipakai? Patokan yang berguna adalah uji keterbukaan dari bab 1: kalau orang akan merasa tertipu saat tahu, beri tahu. Chatbot layanan pelanggan harus jelas bahwa ia mesin, dengan jalan menuju manusia. Gambar buatan AI yang terlihat seperti foto produk asli menyesatkan pembeli. Meniru suara atau wajah orang nyata tanpa izin adalah pelanggaran serius, dan bisa melanggar hukum.

Bagi usaha media, konten sintetis yang menyerupai peristiwa nyata perlu label yang terlihat dan verifikasi sebelum terbit. Aturan platform soal label berubah-ubah, cek yang terbaru.

## 9.10 Hak Cipta dan Konten AI

Ada tiga pertanyaan yang sebaiknya dipisahkan.

**Pertama, apakah data latih dipakai secara sah?** Ini diperdebatkan di banyak negara. Misalnya, The New York Times menggugat OpenAI dan Microsoft pada akhir 2023. Status perkara dan hasil perkara lain: cek yang terbaru.

**Kedua, apakah hasil AI melanggar hak orang lain?** Bisa. Keluaran yang sangat mirip karya, karakter, atau logo tertentu tetap berisiko walaupun dibuat mesin. Jangan meminta "tiru gaya logo merek X" atau "lanjutkan lirik lagu Y". Periksa kemiripan sebelum dipakai komersial, terutama untuk nama dan logo yang akan didaftarkan sebagai merek (bab 8).

**Ketiga, siapa pemilik hasil AI?** Undang-Undang Nomor 28 Tahun 2014 tentang Hak Cipta berbicara tentang pencipta sebagai orang. Seberapa jauh karya dengan bantuan AI dilindungi belum jelas, cek yang terbaru. Di Amerika Serikat, kantor hak cipta menekankan perlunya kontribusi manusia. Secara praktis:

- Jangan menjanjikan kepada klien "hak cipta penuh" atas sesuatu yang sebagian besar dihasilkan AI tanpa menjelaskan ketidakpastiannya.
- Simpan catatan kontribusi manusia: draf, pilihan, suntingan.
- Baca ketentuan layanan tentang kepemilikan hasil dan pemakaian komersial.
- Tulis pemakaian AI di kontrak proyek.

### Etika terhadap kreator

Sah belum tentu adil (bab 1). Kalau bisnis media memakai AI untuk menyalin pola seorang kreator kecil lalu merebut pasarnya, ada pertanyaan etika walaupun belum ada aturan yang tegas. Beri atribusi bila terinspirasi, bayar bila memakai karya, dan jangan meniru nama atau suara orang.

## 9.11 Data Karyawan dan Pengawasan

Data karyawan sering luput karena terasa "urusan dalam". Padahal karyawan adalah subjek data dengan posisi tawar yang lemah. Mereka tidak mudah berkata tidak kepada orang yang membayar upahnya.

Dokumen yang umum dipegang meliputi identitas, alamat, kontak darurat, rekening, data jaminan sosial, catatan kehadiran, catatan sakit, dan penilaian kerja. Pisahkan berdasarkan siapa yang perlu tahu. Orang yang mengurus upah perlu nomor rekening. Ia tidak perlu tahu diagnosis penyakit seorang penuang. Kalau yang diperlukan hanya "tidak boleh mengangkat beban selama dua minggu", catat itu saja.

### CCTV, lokasi, dan pemantauan perangkat

Kamera di ruang produksi bisa punya alasan sah: keselamatan di dekat lilin panas, pencegahan pencurian, atau penelusuran kecelakaan. Alasan sah tidak berarti bebas tanpa batas. Tanyakan lima hal sebelum memasang:

1. Masalah apa yang mau diselesaikan, dan apakah ada cara yang lebih ringan?
2. Area mana yang direkam? Kamar mandi, ruang ganti, dan tempat ibadah tidak boleh.
3. Apakah orang sudah diberi tahu, dengan tanda yang terlihat?
4. Siapa yang bisa menonton, dan untuk keperluan apa?
5. Berapa lama rekaman disimpan sebelum tertimpa?

Perangkat lunak pemantau di software company, yang merekam ketikan atau layar developer, jauh lebih mengganggu daripada yang dibayangkan pemasangnya. Ia bisa merekam percakapan pribadi dan kata sandi. Seorang pemimpin yang sudah terbiasa mendelegasikan (kamu mungkin termasuk) biasanya lebih terbantu oleh hasil kerja yang disepakati daripada rekaman layar. Pengawasan berlebihan juga mengirim pesan bahwa orang tidak dipercaya, dan ini merusak budaya yang dibahas dalam etika kebajikan.

### Saat karyawan berhenti

Cabut semua akses pada hari terakhir, termasuk akses ke akun media sosial usaha, grup pesanan, dan repositori kode. Minta perangkat dan salinan data dikembalikan atau dihapus, dengan konfirmasi tertulis. Simpan data karyawan yang keluar hanya selama ada alasan, misalnya kewajiban pajak dan ketenagakerjaan. Lama simpannya cek yang terbaru.

## 9.12 Pemasaran, Vendor, dan Pihak Ketiga

### Pesan promosi

Nomor yang diberikan untuk mengantar pesanan tidak otomatis menjadi nomor untuk promosi. Tanyakan terpisah dan sederhana: "Boleh kami kirim info produk musiman sebulan sekali? Balas STOP kapan saja." Catat tanggal dan cara persetujuan. Hormati permintaan berhenti segera, termasuk di daftar yang disalin ke tempat lain.

Membeli daftar kontak dari pihak tak jelas adalah jalan pintas yang berisiko. Kamu tidak tahu apa yang disetujui orang di dalamnya.

### Data anak

Data anak termasuk kategori yang perlu perlakuan khusus, dan pemrosesannya pada umumnya membutuhkan persetujuan orang tua atau wali. Ini relevan untuk bisnis media atau aplikasi yang bisa dipakai pelajar. Cek aturan terbaru sebelum mengumpulkan apa pun dari pengguna di bawah umur, termasuk aturan khusus tentang perlindungan anak di ruang digital.

### Vendor adalah perpanjangan tanganmu

Kurir, penyedia cloud, layanan email, alat analitik, dan penyedia model AI memegang data yang kamu percayakan. Memindahkan data ke vendor tidak memindahkan tanggung jawab. Sebelum memakai, periksa dan tulis:

| Pertanyaan | Mengapa penting |
|---|---|
| Data apa yang dikirim? | Kirim seperlunya saja |
| Dipakai untuk apa oleh vendor? | Mencegah pemakaian untuk tujuan vendor sendiri |
| Disimpan di mana dan berapa lama? | Terkait transfer ke luar negeri dan penghapusan |
| Siapa subprosesornya? | Data bisa berpindah lebih jauh |
| Bagaimana dan kapan memberi tahu insiden? | Tenggatmu sendiri bergantung padanya |
| Apa yang terjadi saat berhenti? | Data harus bisa diambil dan dihapus |

Untuk usaha kecil, "kontrak" dengan vendor besar berupa ketentuan layanan yang tidak bisa dinegosiasikan. Kamu tetap bisa memilih: paket yang mana, pengaturan apa, data apa yang tidak dikirim, dan vendor mana yang ditinggalkan.

## 9.13 Menilai Dampak Sebelum Membangun

Cara paling murah memperbaiki masalah privasi adalah sebelum sistem dibuat. Pendekatan ini sering disebut **privasi sejak perancangan** (privacy by design). Untuk pemrosesan berisiko tinggi, UU PDP mengenal kewajiban **penilaian dampak pelindungan data** (data protection impact assessment). Kriteria wajibnya cek yang terbaru. Untuk fitur apa pun, versi ringannya tetap berguna.

Contoh penilaian satu halaman untuk fitur Studio Kanvas (fiktif): "rekomendasi tempo bayar untuk toko langganan klien".

| Pertanyaan | Jawaban |
|---|---|
| Keputusan apa yang dipengaruhi? | Toko boleh bayar belakangan atau harus tunai |
| Siapa yang terdampak? | Pemilik toko, sebagian perorangan |
| Data apa yang dipakai? | Riwayat bayar, nilai pesanan, lama berlangganan |
| Data apa yang sengaja tidak dipakai? | Agama, suku, alamat rinci |
| Apa yang bisa salah? | Toko baru atau kecil selalu ditolak; data lama keliru |
| Seberapa parah dan bisakah dipulihkan? | Arus kas toko terganggu; bisa dipulihkan bila cepat ditinjau |
| Pengaman | Rekomendasi saja, manusia memutuskan; alasan ditampilkan; jalur banding; tinjau per wilayah tiap tiga bulan |
| Kapan dimatikan? | Bila selisih persetujuan antar kelompok melebar tanpa penjelasan |

Perhatikan baris terakhir. Sistem yang baik punya kondisi berhenti yang disepakati di awal, sebelum ada orang yang punya kepentingan untuk mempertahankannya.

### Ketika AI bisa bertindak

Alat AI yang diberi akses untuk mengirim pesan, mengubah basis data, atau melakukan transaksi membawa risiko tambahan. Ia bisa dibelokkan oleh instruksi yang disisipkan di dalam dokumen, email, atau halaman web yang ia baca, yang sering disebut **prompt injection**. Ia juga bisa salah memahami maksud dan bertindak cepat. Pengamannya mirip dengan karyawan baru: akses seperlunya, tindakan yang tidak bisa dibatalkan butuh persetujuan manusia, semua tindakan tercatat, dan ada tombol berhenti. Teknik pertahanan berubah cepat, cek yang terbaru.

### Media: rekomendasi dan perhatian

Bila bisnis media mengatur konten dengan algoritma, target yang dipilih menentukan perilaku sistem. Mengejar klik saja cenderung menguntungkan judul yang memancing marah atau takut. Tambahkan ukuran lain, misalnya laporan pengguna, koreksi yang diterbitkan, dan apakah orang kembali karena merasa terbantu. Ini contoh "pilihan target" sebagai sumber bias dan sekaligus pertanyaan pemangku kepentingan dari bab 2.

## 9.14 Aturan Pakai AI Satu Halaman

Aturan panjang tidak dibaca. Contoh untuk Studio Kanvas (fiktif):

1. Data pribadi, rahasia klien, dan kunci akses tidak dimasukkan ke alat yang belum disetujui.
2. Daftar alat yang disetujui dan pengaturannya ditinjau tiap tiga bulan.
3. Semua keluaran yang dikirim ke klien atau publik ditinjau orang yang paham isinya.
4. Klien diberi tahu bila AI dipakai secara berarti dalam hasil kerjanya.
5. Tidak meniru orang, merek, atau karya tertentu tanpa izin.
6. Keputusan tentang orang (rekrutmen, upah, pemutusan, kredit) tidak diserahkan sepenuhnya ke AI.
7. Kesalahan dan insiden dilaporkan hari itu juga, tanpa dihukum karena melapor.

Untuk Pelita Jaya, cukup tiga: jangan tempel resep dan data pelanggan, cek ulang semua klaim keselamatan produk sebelum dicetak di label (bab 6), dan foto produk harus foto asli.

### Sekilas aturan global

Uni Eropa memiliki GDPR untuk data pribadi, berlaku sejak 2018, dan AI Act yang penerapannya bertahap. Kalau kamu melayani pengguna di sana, aturan itu bisa mengenaimu walaupun usahamu di Indonesia. Jadwal dan rinciannya: cek yang terbaru.

## 9.15 Contoh Lengkap: Tiga Puluh Hari Pertama di Pelita Jaya

Contoh ini memakai usaha fiktif. Dina, anak Pak Hasan, memutuskan merapikan data tanpa mengganggu produksi. Ia membagi pekerjaan per minggu.

**Minggu pertama: melihat.** Dina tidak membeli apa pun. Ia berkeliling dan mencatat di mana data berada: ponsel ayahnya, buku pesanan di meja depan, spreadsheet piutang, laci berisi fotokopi KTP, dan riwayat obrolan dengan toko. Temuan yang tidak ia duga: seorang keponakan yang dulu membantu promosi masih memegang kata sandi akun media sosial usaha.

**Minggu kedua: menutup celah termurah.** Kata sandi akun usaha diganti dan verifikasi dua langkah diaktifkan. Ponsel diberi kunci layar. Fotokopi KTP dipindah ke laci berkunci, dan salinan ganda yang tidak perlu dipisahkan untuk dimusnahkan setelah kewajiban simpannya dicek. Daftar pesanan dicadangkan.

**Minggu ketiga: bicara dengan orang.** Kepada karyawan, Dina menjelaskan data apa yang disimpan, untuk apa, dan siapa yang melihat. Seorang karyawan minta foto dirinya di media sosial diturunkan. Dina menurunkannya hari itu juga. Kepada Pak Hasan, ia tidak memulai dengan pasal. Ia bercerita: "Kalau ponsel Bapak hilang, semua nomor toko dan utangnya ikut hilang." Ayahnya paham risiko itu jauh lebih cepat daripada paham istilah pengendali data.

**Minggu keempat: menulis.** Hasilnya dua halaman: peta data, dan lembar aturan berisi siapa boleh mengakses apa, cara meminta izin promosi, apa yang dilakukan bila ponsel hilang, serta tiga aturan AI. Di bagian bawah ada daftar pertanyaan untuk pengacara: apakah usaha seukuran ini punya kewajiban tambahan, berapa lama dokumen karyawan harus disimpan, dan bagaimana bentuk persetujuan yang memadai.

Beberapa hal sengaja belum dikerjakan, misalnya sistem pesanan baru. Dina memilih memperbaiki kebiasaan dulu. Sistem baru yang dibangun di atas kebiasaan berantakan hanya memindahkan kekacauan ke layar. Ada pula manfaat sampingan: setelah data pesanan rapi, Dina bisa melihat pelanggan mana yang memesan rutin, informasi yang tadinya hanya ada di ingatan ayahnya.

### Ukuran keberhasilan sederhana

| Ukuran | Sebelum | Target 30 hari |
|---|---|---|
| Akun usaha dengan verifikasi dua langkah | 0 dari 3 | 3 dari 3 |
| Orang yang tahu siapa yang boleh mengakses data | 1 | semua |
| Lokasi data yang tercatat di peta | tidak ada | semua yang ditemukan |
| Latihan "ponsel hilang" | belum pernah | sekali |

Angka di tabel adalah ilustrasi. Latihan "ponsel hilang" cukup setengah jam: pura-pura ponsel hilang, lalu lihat apakah tim tahu harus menghubungi siapa, akun mana yang dikunci, dan apakah daftar pesanan bisa dipulihkan. Lubang yang muncul saat latihan jauh lebih murah daripada yang muncul saat kejadian nyata.

### Meninjau setelah tiga puluh hari

Aturan yang ditulis sekali lalu dilupakan akan kembali ke kebiasaan lama. Dina menjadwalkan tinjauan singkat tiap tiga bulan dengan empat pertanyaan: data baru apa yang mulai dikumpulkan, siapa yang baru masuk atau keluar, vendor atau alat apa yang baru dipakai, dan kejadian apa yang nyaris jadi masalah. Pertanyaan keempat paling berharga. Pesan yang hampir terkirim ke grup yang salah, atau permintaan transfer mencurigakan yang untung dicek dulu, adalah pelajaran gratis. Catat tanpa mencari siapa yang salah.

Untuk Studio Kanvas, tinjauan yang sama digabung dengan penutupan proyek: akses klien dicabut, salinan data di laptop dihapus, dan kunci API yang pernah dibagikan diganti. Masukkan tiga hal itu ke daftar periksa rilis dan serah terima, sehingga tidak bergantung pada ingatan siapa pun.

Satu hal terakhir: ukur kemajuan dari kebiasaan, bukan dari tebalnya dokumen. Kalau seorang karyawan bertanya lebih dulu sebelum mengirim daftar pelanggan ke orang lain, atau seorang developer menolak menyalin data asli ke laptopnya, aturanmu sudah hidup. Hargai pertanyaan semacam itu, walaupun membuat pekerjaan sedikit lebih lambat.

## Studi Kasus

### Kasus 1: Cambridge Analytica

Pada 2018 terungkap bahwa data puluhan juta pengguna Facebook diperoleh melalui sebuah aplikasi kuis dan kemudian dipakai oleh Cambridge Analytica, perusahaan konsultan politik. Banyak orang yang datanya terambil tidak pernah memakai aplikasi itu, mereka hanya berteman dengan yang memakai. Skandal ini memicu penyelidikan di beberapa negara dan denda besar terhadap Facebook.

Pertanyaan untuk dipikirkan:

1. Persetujuan siapa yang diambil, dan data siapa yang terambil?
2. Apa tanggung jawab pemilik platform atas pemakaian data oleh pihak ketiga?
3. Pelajaran apa untuk integrasi aplikasi atau API di Studio Kanvas?

### Kasus 2: Studio Kanvas dan data pelanggan klien (fiktif)

Studio Kanvas mengoperasikan sistem pesanan milik sebuah jaringan toko. Raka, pendiri, ingin memakai riwayat belanja pelanggan toko untuk melatih fitur rekomendasi yang akan dijual ke klien lain. "Datanya sudah di server kita, dan namanya dibuang," katanya. Bayu, developer, menunjukkan bahwa nomor pelanggan, lokasi, dan pola belanja masih tersimpan.

Analisis:

- **Fakta.** Data hanya berpseudonim, bukan anonim. Kontrak tidak menyebut pemakaian di luar layanan klien.
- **Peran.** Untuk layanan ini klien adalah pengendali. Tujuan baru ditentukan Studio Kanvas sendiri.
- **Kewajiban.** Pelanggan toko memberikan data untuk berbelanja, bukan untuk produk perusahaan lain.
- **Akibat.** Fitur bisa bermanfaat, tetapi bila terungkap, kontrak dan reputasi terancam.

Jalan yang layak: jangan pakai data itu sekarang. Ajukan usul tertulis kepada klien dengan tujuan jelas, anonimisasi atau agregasi yang diperiksa, pembagian manfaat, dan tinjauan hukum tentang dasar pemrosesan bagi pelanggan akhir. Sementara itu kembangkan purwarupa dengan data tiruan atau data publik yang lisensinya membolehkan.

## Kesalahan Umum

- **"Kami terlalu kecil untuk jadi sasaran."** Serangan otomatis tidak memilih ukuran.
- **Mengumpulkan data "siapa tahu berguna".** Setiap data tambahan adalah risiko tambahan.
- **Menganggap persetujuan centang menutup segalanya.**
- **Menganggap hapus nama berarti anonim.**
- **Menyalin data asli ke laptop untuk pengujian lalu lupa.**
- **Membagikan akun bersama** sehingga tidak tahu siapa melakukan apa.
- **Mempercayai jawaban AI karena tulisannya rapi.**
- **Menguji akurasi rata-rata saja** tanpa melihat per kelompok.
- **Menyalahkan mesin** ketika keputusannya merugikan orang.

## Rangkuman

Data pribadi adalah data yang bisa mengenali orang. Pengendali menentukan tujuan, prosesor bekerja atas namanya, dan setiap pemrosesan butuh dasar yang sah. Prinsipnya: tujuan jelas, seperlunya, transparan, akurat, aman, terbatas waktu, dan bisa dipertanggungjawabkan. Mulai dari peta data, lalu pengamanan dasar dan rencana insiden.

Data karyawan, pesan promosi, data anak, dan vendor butuh perhatian tersendiri. Untuk fitur berisiko, nilai dampaknya sebelum dibangun dan tetapkan kondisi berhenti.

AI memperbesar skala keputusan. Bias datang dari data, variabel pengganti, pilihan target, cara pakai, dan umpan balik. Periksa per kelompok, pilih ukuran keadilan secara sadar, dan pertahankan peninjauan manusia yang sungguhan. Untuk AI generatif, jaga kerahasiaan, verifikasi keluaran, terbuka kepada orang yang terdampak, dan waspadai hak cipta. Seluruh aturan hukumnya perlu dicek yang terbaru.

## Glosarium

- **Data pribadi**: data tentang orang yang teridentifikasi atau dapat diidentifikasi.
- **Data pribadi spesifik**: kategori yang bila disalahgunakan berdampak lebih besar, seperti kesehatan dan biometrik.
- **Subjek data**: orang yang datanya diproses.
- **Pengendali data**: penentu tujuan dan cara pemrosesan.
- **Prosesor data**: pemroses atas nama pengendali.
- **Dasar pemrosesan**: alasan sah untuk memproses data.
- **Minimalisasi data**: mengumpulkan seperlunya.
- **Pseudonimisasi**: mengganti identitas dengan kode yang masih bisa dibuka.
- **Anonimisasi**: menghilangkan kemungkinan pengenalan secara wajar.
- **Peta data**: daftar aliran data dari pengumpulan sampai penghapusan.
- **Bias**: kecenderungan sistematis yang merugikan kelompok secara tidak adil.
- **Variabel pengganti**: variabel yang diam-diam mewakili ciri lain.
- **Privasi sejak perancangan**: memasukkan pelindungan data saat sistem dirancang.
- **Penilaian dampak**: telaah risiko pemrosesan terhadap subjek data sebelum dijalankan.
- **Prompt injection**: instruksi sisipan yang membelokkan perilaku sistem AI.
- **Human in the loop**: peninjauan atau keputusan manusia dalam proses otomatis.
- **Halusinasi**: keluaran AI yang salah tetapi terdengar meyakinkan.

## Soal Latihan

### Bagian A: Konsep

1. Mengapa "pelanggan yang tinggal di rumah cat hijau sebelah masjid" bisa termasuk data pribadi?
2. Beda pengendali dan prosesor. Kapan prosesor berubah posisi?
3. Mengapa persetujuan karyawan tidak selalu dasar yang kuat?
4. Beda anonim dan pseudonim, dengan contoh.
5. Mengapa menghapus kolom jenis kelamin tidak menjamin sistem adil?
6. Sebutkan tiga pertanyaan hak cipta terkait konten AI.
7. Kapan peninjauan manusia hanya formalitas?
8. Mengapa nomor yang diberikan untuk pengiriman tidak otomatis boleh dipakai promosi?
9. Sebutkan empat pertanyaan yang perlu dijawab sebelum memasang CCTV di ruang produksi.

### Bagian B: Hitungan dan Penerapan

Angka di bagian ini ilustrasi terpisah.

**B1.** Sebuah alat menyaring permohonan tempo bayar dari toko. Toko kota: 80 pemohon, 48 disetujui. Toko desa: 40 pemohon, 16 disetujui. Hitung tingkat persetujuan dan rasionya, lalu sebutkan dua hal yang perlu diperiksa sebelum menyimpulkan.

**B2.** Dari toko yang kemudian terbukti mampu membayar: kota 40 toko dan 36 di antaranya disetujui; desa 20 toko dan 11 di antaranya disetujui. Hitung persentasenya. Mengapa data "terbukti mampu membayar" pada toko yang dulu ditolak sulit diperoleh?

**B3.** Peluang akun usaha diambil alih diperkirakan 10 persen per tahun dengan kerugian Rp 20.000.000. Verifikasi dua langkah dan pengelola kata sandi berbiaya Rp 600.000 per tahun dan menurunkan peluang menjadi 2 persen. Hitung beban harapan dengan dan tanpa pengaman.

### Bagian C: Kasus

**C1. "Grup pelanggan."** Seorang karyawan pabrik lilin fiktif membuat grup pesan berisi semua pelanggan untuk promo, sehingga setiap pelanggan bisa melihat nomor yang lain. Satu pelanggan marah. Apa yang dilakukan hari ini, minggu ini, dan aturan apa yang dibuat?

**C2. "Chatbot yang menjanjikan."** Chatbot klien buatan Studio Kanvas (fiktif) menjanjikan pengembalian uang penuh yang tidak ada dalam kebijakan. Klien menuntut Studio Kanvas. Analisis tanggung jawab etis, hal yang perlu dicek di kontrak, dan perbaikan teknis serta prosesnya.

## Tugas Lapangan: Peta Data dan Aturan AI

Alokasikan satu sampai dua minggu. Bicarakan dulu dengan keluarga atau mitra, dan jangan menyalin data pribadi asli ke jawabanmu.

1. Buat peta data untuk kedua usaha memakai kolom di 9.4.
2. Tandai lima risiko terbesar, beri skor kemungkinan dan keparahan 1 sampai 5.
3. Kerjakan tiga perbaikan yang bisa selesai minggu ini.
4. Tulis lembar tanggap insiden satu halaman dengan nama penanggung jawab.
5. Tulis aturan pakai AI maksimal tujuh butir.
6. Catat hal yang perlu ditanyakan ke pengacara, beserta sumber aturan dan tanggal cek.

Kirim peta (tanpa data asli), aturan, dan daftar pertanyaan kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Cathy O'Neil, *Weapons of Math Destruction*. Tentang model yang merugikan dalam skala besar.
- Brian Christian, *The Alignment Problem*. Tentang sulitnya membuat sistem belajar melakukan yang kita maksud.
- Shoshana Zuboff, *The Age of Surveillance Capitalism*. Kritik terhadap ekonomi pengumpulan data.
- Teks UU Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi dan aturan pelaksananya, versi terbaru.

Di bab berikutnya kamu akan menyatukan semuanya dalam tata kelola: siapa memutuskan apa, bagaimana mengelola konflik kepentingan, dan bagaimana masalah dilaporkan.
