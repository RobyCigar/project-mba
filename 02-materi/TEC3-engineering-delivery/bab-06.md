# Bab 6. Keamanan: Risiko dan Kontrol Dasar

> TEC3 Kepemimpinan Engineering dan Delivery, bab 6. Bab 5 membahas cara menjaga layanan tetap berjalan. Bab ini membahas cara melindunginya dari penyalahgunaan, kebocoran, dan kehilangan. Sifatnya defensif: kontrol dasar yang sanggup dijalankan tim kecil, bukan cara menyerang. Data pribadi dan etika AI sudah dibahas di C11 bab 9, kontrak dengan pihak luar di C11 bab 4 dan bab 7 mata kuliah ini. Studio Kanvas dan Kanvas Pesanan adalah contoh fiktif, semua angka adalah angka ilustrasi, dan tidak ada bagian bab ini yang menjadi nasihat hukum.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membicarakan keamanan sebagai risiko usaha yang bisa diurutkan, bukan daftar ketakutan.
2. Mendata aset, akun, dan data yang perlu dilindungi.
3. Menilai dan memprioritaskan risiko dengan register sederhana.
4. Menerapkan kontrol dasar atas akses, perangkat, rahasia, pembaruan, dan data.
5. Menyusun persyaratan keamanan untuk fitur sehingga bisa diminta dan diperiksa, juga bila kamu tidak menulis kodenya sendiri.
6. Mengenali pesan penipuan dan memasang cara verifikasi yang tidak bergantung pada kewaspadaan semata.
7. Menyiapkan langkah saat terjadi dugaan insiden keamanan.

## Cara Belajar Bab Ini

Siapkan sembilan sampai sepuluh jam. Separuhnya membaca dan latihan, separuhnya lagi mengerjakan: memeriksa akun, menyalakan verifikasi dua langkah, menghapus akses lama. Berbeda dengan banyak bab, di sini hasilnya langsung mengurangi risiko nyata. Buat satu dokumen catatan, tetapi jangan pernah menulis kata sandi atau kunci di dalamnya.

Pertanyaan yang menuntun bab ini: kalau satu akun, satu laptop, atau satu orang tiba-tiba jatuh ke tangan yang salah, apa yang bisa dilakukan orang itu, dan seberapa cepat kamu tahu?

## 6.1 Keamanan sebagai Urusan Risiko

Keamanan sempurna tidak ada. Yang ada adalah risiko yang diketahui, dikurangi sampai tingkat yang masuk akal, dan sisanya diterima dengan sadar. Ini sama dengan cara memikirkan kebakaran di pabrik lilin: kamu tidak bisa menjamin tidak pernah terbakar, tetapi kamu bisa memisahkan bahan, menyediakan alat pemadam, dan tahu siapa yang dihubungi.

### Tiga hal yang dilindungi

Keamanan informasi biasa diringkas dalam tiga sifat:

- **Kerahasiaan**: hanya orang berhak yang bisa melihat. Daftar pembeli toko tidak boleh terlihat toko lain.
- **Integritas**: data tidak diubah tanpa hak. Total pesanan tidak boleh bisa diganti diam-diam.
- **Ketersediaan**: data dan layanan ada saat dibutuhkan. Ini bertemu dengan bab 5.

Ketika membahas satu fitur, tanyakan ketiganya. "Ekspor laporan" menyentuh kerahasiaan (siapa boleh mengunduh), integritas (apakah angkanya cocok), dan ketersediaan (apakah ekspor besar membuat aplikasi lambat).

### Siapa yang mungkin merugikan, dan bagaimana

Tim kecil sering membayangkan peretas yang membidik mereka secara khusus. Kejadian yang lebih sering jauh lebih biasa:

- Program otomatis yang mencoba kata sandi bocoran dari layanan lain ke banyak situs.
- Pesan palsu yang meminta orang memberikan kode atau mengganti rekening.
- Orang dalam atau mantan orang dalam yang aksesnya tidak dicabut.
- Kesalahan sendiri: file terbuka untuk umum, kunci terunggah, data dikirim ke orang yang salah.

Artinya, sebagian besar perlindungan yang berharga juga biasa: sandi unik, verifikasi dua langkah, akses yang dirapikan, dan kebiasaan memeriksa ulang.

### Keamanan bukan tugas satu orang

Kalau hanya Bayu yang memikirkan keamanan, ia akan kalah oleh tenggat. Jadikan keamanan bagian dari cara kerja: ada di acceptance criteria, ada di tinjauan kode, ada di daftar periksa rilis, dan ada di anggaran waktu. Sebagai pemilik atau pemimpin, kamu menetapkan seberapa besar risiko yang bersedia diterima.

Satu kerangka yang banyak dipakai untuk memetakan pekerjaan ini adalah NIST Cybersecurity Framework 2.0, dengan enam fungsi: tata kelola, identifikasi, perlindungan, deteksi, tanggapan, dan pemulihan. Bab ini mengikuti urutan yang mirip, dalam ukuran usaha dua atau tiga orang.

## 6.2 Mengenali Aset, Akun, dan Data

Kamu tidak bisa melindungi yang tidak kamu tahu ada. Mulailah dengan inventaris satu halaman.

### Daftar akun

| Layanan | Untuk apa | Pemilik | Siapa punya akses | Dua langkah? |
|---|---|---|---|---|
| Penyedia domain | Alamat situs | Raka | Raka | Ya |
| Hosting aplikasi | Menjalankan Kanvas Pesanan | Bayu | Bayu, Raka | Ya |
| Repositori kode | Menyimpan kode | Bayu | Bayu, Raka, kontraktor lama | Sebagian |
| Email usaha | Komunikasi dan reset sandi | Raka | Raka, Sinta, Bayu | Belum |
| Layanan pesan | Notifikasi ke toko | Bayu | Bayu | Tidak |
| Pembayaran | Menerima langganan | Raka | Raka | Ya |

Tabel contoh ini sudah memperlihatkan dua masalah: akun email tanpa verifikasi dua langkah, padahal email menjadi pintu untuk mengatur ulang sandi layanan lain, dan akses kontraktor lama yang masih ada.

Daftar akun lama, percobaan gratis yang terlupakan, dan server uji sering luput. Cari di tagihan kartu dan di email pendaftaran.

### Peta data

Tuliskan data apa yang disimpan, dari mana, di mana, dan untuk apa.

| Data | Contoh | Tingkat | Disimpan di |
|---|---|---|---|
| Data pembeli toko | Nama, nomor telepon, alamat | Pribadi | Basis data produksi, cadangan |
| Data pesanan | Barang, jumlah, harga | Rahasia usaha toko | Basis data produksi |
| Akun pengguna | Email, hash sandi | Sensitif | Basis data produksi |
| Kunci layanan | Token pesan, kata sandi basis data | Sangat sensitif | Konfigurasi server |
| Materi pemasaran | Gambar, artikel | Umum | Situs publik |

Tiga tingkat sudah cukup: umum, internal/pribadi, dan sangat sensitif. Tingkat menentukan siapa boleh melihat, di mana boleh disimpan, dan bagaimana dibuang. Jangan lupakan salinan di luar aplikasi: file ekspor di laptop, tangkapan layar di grup pesan, dan data di lingkungan uji. Salinan inilah yang sering bocor karena tak ada yang menganggapnya sebagai "sistem".

## 6.3 Menilai dan Memprioritaskan Risiko

Empat istilah sering tertukar:

- **Aset**: yang bernilai.
- **Ancaman**: kejadian atau pelaku yang bisa merugikan.
- **Kelemahan** (vulnerability): celah yang memungkinkan ancaman berhasil.
- **Kontrol**: tindakan yang mengurangi kemungkinan atau dampak.

Risiko adalah gabungan antara seberapa mungkin kejadian itu dan seberapa besar akibatnya.

### Register risiko

Beri nilai 1 sampai 5 untuk kemungkinan (K) dan dampak (D), lalu kalikan.

| Risiko | K | D | Skor | Kontrol utama |
|---|---|---|---|---|
| Akun admin diambil alih karena sandi dipakai ulang | 4 | 5 | 20 | Pengelola sandi, verifikasi dua langkah |
| Toko melihat data toko lain | 3 | 5 | 15 | Pemeriksaan hak akses di server, uji |
| Kunci rahasia terunggah ke repositori | 3 | 4 | 12 | Pemindaian rahasia, konfigurasi terpisah |
| Akun kontraktor lama masih aktif | 3 | 4 | 12 | Daftar offboarding, tinjauan akses |
| Pustaka pihak ketiga bercelah | 3 | 3 | 9 | Pembaruan rutin |
| Laptop hilang | 2 | 4 | 8 | Enkripsi disk, kunci layar |

Angka ini perkiraan, bukan pengukuran. Nilainya ada pada percakapan dan urutan yang dihasilkan. Sepakati arti tiap angka, misalnya dampak 5 berarti data pelanggan bocor atau layanan hilang berhari-hari. Waspadai dua hal: skor 8 dengan dampak sangat besar tidak boleh diabaikan hanya karena skornya lebih kecil daripada skor 9, dan penilai yang sama cenderung mengecilkan risiko yang merepotkan untuk diperbaiki.

### Menulis risiko agar bisa ditindak

"Keamanan server" bukan risiko; itu topik. Risiko yang baik menyebut kejadian, sebab, dan akibat: "Karena sandi admin dipakai juga di layanan lain, orang luar bisa masuk ke hosting dan menghapus data pesanan." Dari kalimat itu kontrolnya langsung terlihat, dan kamu tahu kapan risikonya sudah turun. Beri tiap baris satu pemilik dan satu tanggal tinjauan. Pemilik bukan berarti ia yang mengerjakan semuanya; ia yang memastikan baris itu tidak dilupakan.

Contoh satu baris lengkap:

| Kolom | Isi |
|---|---|
| Risiko | Toko melihat pesanan toko lain karena pemeriksaan hak tidak ada di satu halaman |
| K x D | 3 x 5 = 15 |
| Kontrol sekarang | Masuk wajib; belum ada uji antar toko |
| Tindakan | Saring di server, tambah uji otomatis |
| Pemilik dan tanggal | Bayu, akhir bulan depan |
| Skor sesudahnya | 1 x 5 = 5 |

Perhatikan bahwa dampaknya tidak berubah; yang turun adalah kemungkinan. Untuk menurunkan dampak, kamu butuh tindakan lain, misalnya menyimpan lebih sedikit data.

### Perkiraan kerugian tahunan

Untuk membandingkan biaya kontrol, gunakan perkiraan kasar:

```
Kerugian tahunan diharapkan = peluang setahun x kerugian bila terjadi
Contoh: 20% x Rp30 juta = Rp6 juta per tahun
Dengan verifikasi dua langkah, peluang turun menjadi 4%:
4% x Rp30 juta = Rp1,2 juta
Pengurangan = Rp4,8 juta per tahun
```

Bila kontrol itu memakan Rp500 ribu setahun (waktu dan alat, ilustrasi), manfaatnya jelas. Ingat bahwa peluang dan kerugian di sini tebakan yang terdidik. Lakukan juga hitung ulang dengan tebakan yang pesimis dan optimis; bila keputusannya sama, kamu boleh yakin.

### Empat pilihan terhadap risiko

- **Kurangi**: pasang kontrol.
- **Hindari**: tidak melakukan kegiatan itu, misalnya tidak menyimpan nomor identitas sama sekali.
- **Alihkan**: serahkan sebagian ke pihak lain, misalnya pembayaran lewat penyedia resmi sehingga data kartu tidak pernah menyentuh sistemmu, atau asuransi bila tersedia.
- **Terima**: tulis alasannya, siapa yang menyetujui, dan kapan ditinjau lagi.

Menerima risiko tanpa menuliskannya sama dengan tidak tahu.

## 6.4 Identitas dan Akses

Banyak kebocoran yang sebenarnya bisa dicegah tim kecil berawal dari akses.

### Sandi dan pengelola sandi

- Satu sandi unik untuk tiap layanan. Sandi yang dipakai ulang membuat kebocoran di satu situs membuka yang lain.
- Panjang lebih berguna daripada aturan rumit. Frasa sandi panjang atau sandi acak dari pengelola sandi.
- Gunakan **pengelola sandi** tim sehingga sandi bersama tidak beredar di grup pesan.
- Ganti sandi ketika ada tanda bocor atau seseorang keluar. Penggantian berkala yang dipaksakan tanpa alasan justru mendorong sandi lemah; pedoman NIST SP 800-63B mendukung pandangan ini.

### Verifikasi dua langkah

**Verifikasi dua langkah** (MFA) meminta bukti kedua selain sandi. Pasang di email, hosting, repositori, domain, pembayaran, dan pengelola sandi, dengan prioritas pada email dan domain. Aplikasi autentikator atau kunci keamanan fisik umumnya lebih kuat daripada SMS. SMS tetap lebih baik daripada tidak ada. Simpan kode pemulihan di tempat aman yang terpisah, dan pastikan akses darurat tidak tergantung pada satu ponsel.

### Email dan pemulihan akun

Sebagian besar layanan mengizinkan sandi diatur ulang lewat email. Siapa menguasai kotak surat usaha, menguasai hampir semuanya. Karena itu:

- Email yang menjadi pemulihan akun penting diberi perlindungan terkuat, dengan verifikasi dua langkah dan sandi yang tidak dipakai di mana pun.
- Periksa sesekali aturan penerusan dan filter; penyusup sering meneruskan surat diam-diam atau menyembunyikan peringatan.
- Periksa nomor telepon dan email cadangan yang terdaftar; pastikan masih milik usaha.
- Jangan memakai email pribadi karyawan sebagai pemilik akun usaha. Saat ia pergi, pintunya ikut pergi.

Domain patut perhatian khusus. Bila domain dikuasai orang lain, situs dan email usaha bisa dialihkan. Daftarkan atas nama usaha, nyalakan perpanjangan otomatis, pastikan kartu pembayarannya berlaku, dan catat tanggal habisnya.

### Akses darurat

Terlalu ketat pun berbahaya: bila satu-satunya orang dengan kode dua langkah kehilangan ponsel, usaha terkunci dari sistemnya sendiri. Siapkan dua pemegang hak admin untuk layanan inti, kode pemulihan yang disimpan luring di tempat aman, dan catatan cara memakainya. Akses darurat yang dipakai dicatat dan diberi tahu ke yang lain.

### Hak akses paling kecil

**Least privilege** berarti setiap orang dan program hanya punya akses yang dibutuhkan untuk tugasnya. Praktiknya:

- Tiap orang punya akun sendiri, sehingga tindakan bisa ditelusuri.
- Hak admin hanya pada yang memang mengelola, dan sebaiknya terpisah dari pemakaian harian.
- Akun untuk program (misalnya skrip cadangan) hanya boleh melakukan tugas itu.
- Akses sementara diberi tanggal berakhir.

Ini mengingatkan pada pemisahan tugas di usaha: orang yang menerima uang tidak sekaligus menyetujui penghapusan piutang (lihat FIN2 bab 7).

### Orang masuk dan keluar

Buat daftar periksa dua arah. Saat orang bergabung: akun apa yang diberikan, oleh siapa, dengan hak apa. Saat keluar, pada hari yang sama: cabut akses di semua daftar akun, ganti sandi bersama yang diketahuinya, ambil kembali perangkat atau pastikan data usaha dihapus, alihkan kepemilikan file dan langganan. Tanpa daftar akun di 6.2, langkah ini selalu ada yang terlewat.

### Tinjauan akses berkala

Tiap tiga bulan, buka daftar akses dan tanyakan tiap baris: masih perlu? Lima belas menit ini sering menemukan akses mantan kontraktor, akun uji, dan token yang tidak dipakai.

### Contoh tinjauan akses

Tinjauan paling mudah dilakukan dengan satu tabel keputusan. Ilustrasi dari Studio Kanvas:

| Akses | Terakhir dipakai | Keputusan | Alasan |
|---|---|---|---|
| Kontraktor lama di repositori | 7 bulan lalu | Cabut | Proyek selesai |
| Sinta sebagai admin hosting | Belum pernah | Turunkan ke baca saja | Tidak mengelola server |
| Token skrip laporan lama | 4 bulan lalu | Matikan | Laporan sudah diganti |
| Bayu di layanan pesan | Minggu ini | Pertahankan | Bagian tugasnya |
| Akun uji dengan hak admin | Kemarin | Kurangi hak | Uji tidak perlu admin |

"Terakhir dipakai" membantu, tetapi bukan satu-satunya dasar: akses darurat memang jarang dipakai dan tetap diperlukan. Catat keputusan dan tanggalnya, sehingga tinjauan berikutnya mulai dari daftar yang sudah bersih. Sesudah mencabut, pastikan tidak ada pekerjaan otomatis yang diam-diam memakai akses itu.

## 6.5 Perangkat dan Jaringan Kerja

Laptop dan ponsel adalah pintu ke semua akun. Kontrol dasarnya murah:

- Enkripsi disk dinyalakan, sehingga laptop hilang tidak sama dengan data hilang ke tangan orang lain.
- Kunci layar otomatis, dan sandi atau PIN yang kuat.
- Sistem operasi, peramban, dan aplikasi diperbarui otomatis.
- Perlindungan bawaan sistem operasi dibiarkan aktif.
- Kemampuan melacak atau menghapus jarak jauh untuk perangkat yang membawa data.
- Akun pengguna sehari-hari bukan akun administrator bila memungkinkan.
- Pisahkan profil peramban kerja dari pribadi; jangan memasang ekstensi peramban sembarangan, karena ekstensi bisa membaca halaman yang kamu buka.

Di jaringan umum, pastikan situs memakai sambungan terenkripsi, dan ganti sandi bawaan perangkat jaringan kantor. Jangan meminjamkan laptop kerja untuk dipakai orang rumah.

Kalau bekerja dengan perangkat pribadi, sepakati aturannya: enkripsi dan kunci layar wajib, data pelanggan tidak disimpan lokal tanpa alasan, dan ada cara menghapus data usaha saat orangnya pergi.

### Ponsel karyawan dan perangkat bersama

Di pabrik atau toko, perangkat sering dipakai bergantian. Buat akun terpisah per orang bila sistem mengizinkan, aktifkan kunci otomatis, dan jangan menyimpan sandi pemilik di peramban perangkat bersama. Bila karyawan mencatat pesanan dari ponsel pribadi lewat grup pesan, sadari bahwa nama dan nomor pembeli ikut tersimpan di sana, juga setelah ia berhenti bekerja. Sepakati apa yang boleh dikirim lewat grup, siapa admin grupnya, dan siapa mengeluarkan anggota saat ia keluar. Aturan yang sederhana dan dijalankan lebih berguna daripada kebijakan panjang yang tidak dibaca.

## 6.6 Keamanan di Dalam Aplikasi

Kamu tidak perlu menulis kode untuk memimpin bagian ini, tetapi kamu perlu meminta hal yang tepat. Daftar **OWASP Top 10** merangkum jenis kelemahan aplikasi web yang paling sering; cek edisi terbarunya. Kelemahan pembatasan akses termasuk yang paling sering menonjol.

### Autentikasi dan otorisasi

**Autentikasi** menjawab "siapa kamu". **Otorisasi** menjawab "boleh melakukan apa". Kesalahan yang mahal biasanya di bagian kedua: pengguna sudah masuk dengan benar, tetapi sistem tidak memeriksa apakah pesanan yang diminta benar miliknya.

Aturan yang diminta:

- Setiap permintaan diperiksa di server, bukan hanya disembunyikan di tampilan. Tombol yang tidak terlihat bukan pengaman.
- Setiap pengambilan data disaring menurut toko pemilik.
- Tidak percaya pada identitas toko yang dikirim begitu saja oleh tampilan.
- Ada uji otomatis: pengguna toko A mencoba membaca pesanan toko B harus ditolak. Uji ini ditulis sekali dan menjaga selamanya.

### Masukan dan keluaran

Semua yang datang dari luar, termasuk dari tampilan sendiri, diperlakukan sebagai belum tentu benar:

- Periksa bentuk, panjang, dan rentang di server. Jumlah pesanan tidak boleh negatif.
- Gunakan cara bawaan pustaka untuk menyusun kueri basis data dengan parameter terpisah, jangan menggabung teks masukan ke dalam perintah.
- Gunakan mekanisme kerangka kerja yang menampilkan teks masukan sebagai teks biasa.
- Batasi jenis dan ukuran file unggahan, dan simpan terpisah dari kode.

### Sesi, sandi pengguna, dan pembatasan

- Jangan membuat sendiri sistem masuk atau enkripsi. Pakai pustaka atau layanan yang mapan.
- Sandi pengguna disimpan sebagai **hash** (hasil fungsi satu arah yang dirancang untuk sandi), bukan teks asli.
- Sesi berakhir setelah waktu wajar, dan keluar benar-benar mengakhirinya.
- Batasi percobaan masuk yang berulang.
- Pesan galat tidak membocorkan rincian dalam sistem, tetapi log internal mencatatnya.

### Menulis persyaratan keamanan

Gunakan bentuk acceptance criteria (TEC1 bab 6). Untuk fitur "ekspor pesanan ke file":

1. Hanya pemilik akun toko yang bisa mengekspor, dan hanya pesanan tokonya.
2. Permintaan ekspor dicatat: siapa, kapan, rentang tanggal.
3. File tidak bisa diunduh lewat tautan yang berlaku selamanya.
4. Kolom nomor telepon pembeli hanya disertakan bila diperlukan.
5. Ekspor sangat besar diproses di belakang layar agar aplikasi tetap responsif.

Kriteria seperti ini bisa diuji orang yang tidak menulis kodenya.

### Memikirkan penyalahgunaan sebelum membangun

Saat merancang, ambil lima belas menit untuk bertanya: apa yang dilakukan pengguna yang iseng atau berniat buruk dengan fitur ini? Data apa yang bisa ia lihat? Apa yang terjadi bila ia mengulang aksi ribuan kali? Siapa yang menanggung bila terjadi? Ini bentuk sederhana dari **pemodelan ancaman** (threat modeling). Gambar alur data, tandai titik di mana data berpindah antara pihak yang berbeda tingkat kepercayaannya, lalu pasang kontrol di titik itu.

## 6.7 Rahasia, Dependensi, dan Pembaruan

### Rahasia

Kata sandi basis data, token layanan, dan kunci penandatanganan adalah rahasia.

- Simpan di konfigurasi rahasia milik penyedia hosting atau pengelola rahasia, bukan di kode atau di file yang ikut diunggah.
- Aktifkan pemindaian rahasia di repositori bila tersedia.
- Beda lingkungan, beda rahasia. Rahasia staging tidak boleh membuka produksi.
- Catat di mana tiap rahasia dipakai agar bisa diganti dengan cepat.

Bila sebuah rahasia pernah terunggah ke repositori atau terkirim ke grup, anggap sudah bocor. **Ganti** (rotasi) kuncinya; menghapus baris dari file saja tidak cukup karena riwayat versi masih menyimpannya. Lalu periksa log pemakaian kunci itu.

### Dependensi

Aplikasimu memakai banyak pustaka buatan orang lain. Sebagian akan ditemukan bercelah.

- Catat daftar dependensi (file kunci versi sudah melakukannya).
- Nyalakan peringatan otomatis untuk pustaka bercelah.
- Jadwalkan pembaruan rutin, misalnya sekali sebulan, dan lebih cepat bila celahnya serius dan memang terpakai.
- Tambah dependensi baru hanya setelah memeriksa: masih dirawat? Banyak dipakai? Benar-benar perlu?

Menunda pembaruan bertahun-tahun mengubahnya menjadi technical debt yang berbahaya (bab 4). Uji otomatis dari bab 5 membuat pembaruan jauh lebih tidak menakutkan.

### Keamanan di jalur rilis

Jalur rilis dari bab 5 adalah tempat paling murah memasang pemeriksaan, karena ia berjalan setiap kali tanpa mengandalkan ingatan:

| Tahap | Pemeriksaan | Bila gagal |
|---|---|---|
| Saat mengunggah | Pemindaian rahasia | Tolak, rotasi bila sudah terlanjur |
| Saat diuji | Uji hak akses antar toko, uji validasi masukan | Tidak boleh digabung |
| Saat ditinjau | Pertanyaan: data apa baru disimpan, siapa bisa melihat | Perbaiki sebelum gabung |
| Saat dibangun | Peringatan dependensi bercelah | Nilai seriusnya, beri tenggat |
| Setelah rilis | Pantau lonjakan galat dan masuk gagal | Selidiki |

Akun yang dipakai pipeline untuk memasang ke produksi juga rahasia berharga. Beri hak sekecil mungkin, dan batasi siapa bisa mengubah pipeline, sebab yang bisa mengubahnya bisa mengubah apa pun yang dirilis. Alat pemindaian memberi peringatan palsu; tentukan siapa yang memilahnya, kalau tidak semua akan diabaikan seperti peringatan berlebihan di bab 5.

### Cadangan yang tahan penyusup

Salah satu kejadian terburuk adalah data dikunci atau dihapus oleh pihak yang menguasai akun admin, lalu cadangannya ikut terhapus karena disimpan di akun yang sama. Simpan setidaknya satu salinan di akun terpisah dengan hak hapus yang dibatasi, atau yang tidak bisa diubah selama jangka tertentu bila penyedia menyediakannya. Uji pulih, seperti di bab 5, adalah bagian dari keamanan: ia menentukan apakah usaha bisa bangkit tanpa bergantung pada niat baik siapa pun.

### Layanan dan integrasi pihak ketiga

Tiap layanan yang tersambung ke sistemmu memperluas permukaan yang harus dijaga. Sebelum menyambungkan, tanyakan: data apa yang ia terima, hak apa yang ia minta, di mana data disimpan, bagaimana memutus sambungan, dan apa yang terjadi pada data setelah berhenti. Berikan hanya hak yang perlu; integrasi yang hanya mengirim notifikasi tidak perlu membaca seluruh pesanan. Masukkan layanan itu ke inventaris akun. Cara menilai vendor dan mengaturnya dalam kesepakatan dibahas di bab 7.

## 6.8 Data dan Privasi

### Simpan sesedikit mungkin

Data yang tidak kamu simpan tidak bisa bocor. Sebelum menambah kolom, tanyakan: untuk apa, siapa melihat, sampai kapan disimpan? Kanvas Pesanan tidak perlu tanggal lahir pembeli. Tentukan **retensi**: misalnya pesanan disimpan sesuai kebutuhan pembukuan toko, data pembeli yang tidak aktif lama dihapus atau dianonimkan, dan cadangan lama ikut kedaluwarsa. Kewajiban menyimpan dokumen tertentu ada di ketentuan pajak dan pembukuan, jadi cek yang terbaru sebelum menghapus.

### Enkripsi

- **Saat berpindah**: seluruh akses memakai sambungan terenkripsi (HTTPS).
- **Saat tersimpan**: nyalakan enkripsi pada basis data, cadangan, dan disk perangkat.

Enkripsi tidak menolong bila orang yang berhak mengambil data lalu membocorkannya, atau bila akunnya diambil alih. Ia pelengkap kontrol akses, bukan penggantinya.

### Melayani permintaan atas data

Orang bisa meminta melihat, memperbaiki, atau menghapus datanya, atau toko meminta ekspor saat berhenti berlangganan. Siapkan jalurnya sebelum ada permintaan: siapa menerima, bagaimana memastikan peminta memang berhak (jangan mengirim data hanya karena seseorang mengaku), data apa yang dicari di aplikasi, ekspor, dan cadangan, serta kapan dijawab. Catat permintaan dan tindakannya. Bila kamu memproses data atas nama toko, teruskan kepada toko sesuai kesepakatan. Tenggat dan hak yang berlaku ditentukan aturan, jadi cek yang terbaru.

### Data di luar produksi

Jangan menyalin data asli pembeli ke laptop, staging, atau layanan pihak ketiga hanya demi kemudahan uji. Pakai data buatan. Bila terpaksa untuk menyelidiki bug, ambil sesedikit mungkin, samarkan, batasi siapa yang melihat, dan hapus setelahnya.

### Aturan

Indonesia memiliki Undang-Undang Pelindungan Data Pribadi (UU Nomor 27 Tahun 2022), termasuk kewajiban terkait pemberitahuan bila terjadi kegagalan pelindungan data. Aturan pelaksana dan penerapannya berkembang, jadi cek teks dan ketentuan terbaru, dan minta nasihat hukum bila perlu. Posisi usahamu (pengendali atau pemroses data milik toko) memengaruhi kewajiban. Pembahasan konsep privasi ada di C11 bab 9. Secara praktis: tulis pemberitahuan privasi yang jujur, sepakati dengan toko siapa bertanggung jawab atas apa, dan siapkan cara melayani permintaan orang atas datanya.

### Rahasia dagang di usaha keluarga

Tidak semua yang perlu dilindungi adalah data pribadi. Takaran warna, daftar pemasok, harga beli, dan daftar pelanggan Pelita Jaya adalah pengetahuan yang menjadi keunggulan usaha. Bila kelak dicatat di komputer, perlakukan seperti data rahasia: hanya Pak Hasan dan orang yang ia tunjuk bisa melihat takaran lengkap; karyawan melihat bagian yang ia perlukan; salinannya tidak beredar di grup pesan. Perlindungan hukum atas rahasia dagang menuntut upaya menjaga kerahasiaan yang nyata (lihat C11 bab 8; cek ketentuan terbaru).

Sisi lain sama pentingnya. Pengetahuan yang hanya ada di kepala satu orang adalah risiko ketersediaan. Jadi tujuannya bukan menyembunyikan sebanyak mungkin, melainkan menuliskan dengan akses yang diatur, dan menyimpan salinan yang aman. Bicarakan ini dengan hormat: meminta ayahmu menuliskan takaran adalah soal kepercayaan, bukan sekadar teknis.

### Menjawab pertanyaan pelanggan

Cepat atau lambat sebuah toko bertanya, "Data saya aman tidak?" Jangan menjawab "pasti aman". Jawaban yang jujur dan menenangkan menyebut hal yang benar-benar dilakukan:

```
Data tokomu hanya bisa dibuka lewat akun tokomu. Akses tim kami
dibatasi dan memakai verifikasi dua langkah. Cadangan dibuat
berkala dan diuji. Bila terjadi masalah yang menyangkut datamu,
kami beri tahu. Kalau kamu ingin datamu dihapus atau diekspor,
kirim permintaan ke alamat (isi).
```

Tulis hanya yang benar. Bila cadangan belum pernah diuji, jangan menyebut diuji. Klaim keamanan yang tidak sesuai kenyataan adalah penyesatan, dan bila insiden terjadi, ia memperburuk segalanya.

## 6.9 Manusia: Pesan Palsu, Pengalihan Rekening, dan Alat AI

### Penipuan lewat pesan

Pesan penipuan sering berbagi ciri: mendesak, mengaku dari pihak berwenang atau kenalan, meminta kode, sandi, uang, atau mengganti rekening, dan mendorong agar kamu tidak memeriksa. Kemampuan menulis pesan yang meyakinkan makin murah, bahkan suara bisa ditiru, sehingga "kelihatannya asli" bukan lagi ukuran.

Jangan bergantung pada ketajaman orang. Pasang aturan:

- Permintaan ganti rekening pemasok atau transfer besar diverifikasi lewat saluran lain yang sudah dikenal sebelumnya, misalnya menelepon nomor lama di catatan, bukan nomor di pesan itu.
- Kode verifikasi tidak pernah diberikan kepada siapa pun, termasuk yang mengaku petugas.
- Di atas jumlah tertentu, dua orang menyetujui.
- Orang boleh berhenti dan bertanya tanpa dimarahi, meskipun ternyata permintaan itu sah.

Ini berlaku di Pelita Jaya juga. Bila "pemasok sumbu" mengirim nomor rekening baru, Pak Hasan atau Dina menelepon nomor pemasok yang sudah lama dipakai sebelum membayar.

### Latihan mengenali permintaan

Bahas contoh bersama tim atau keluarga, bukan untuk menjebak melainkan untuk menyepakati reaksi:

| Permintaan | Tanda yang perlu dicermati | Reaksi yang disepakati |
|---|---|---|
| "Kirim kode yang baru masuk, ini dari layanan resmi" | Meminta kode | Tidak pernah diberikan |
| "Rekening kami berubah, bayar hari ini" | Ganti rekening dan mendesak | Telepon nomor lama |
| "Ini Raka, sedang rapat, tolong beli voucher dulu" | Mengaku atasan, saluran tak biasa | Hubungi Raka lewat nomor yang dikenal |
| Lampiran tagihan dari pengirim tak dikenal | Tidak ditunggu | Jangan dibuka, tanyakan dulu |

Tidak semua permintaan mendesak itu palsu. Yang disepakati adalah bahwa urgensi tidak menghapus langkah verifikasi.

### Budaya melapor

Orang yang salah klik harus segera memberi tahu. Satu jam pertama sangat berharga: ganti sandi, keluarkan sesi, periksa aturan penerusan email. Bila pelapor disalahkan, ia menunda, dan kerugian membesar. Prinsip tanpa menyalahkan dari bab 5 berlaku.

### Alat AI

Studio Kanvas merambah AI, sehingga perlu aturan:

- Jangan memasukkan data pribadi, rahasia, atau kode milik pelanggan ke layanan AI tanpa memeriksa syarat pemakaian dan izin. Cek syarat terbaru tiap layanan.
- Kode hasil AI ditinjau sama ketatnya, termasuk pemeriksaan hak akses dan dependensi baru yang disarankannya, karena saran nama pustaka bisa salah.
- Fitur yang memberi AI akses ke data atau tindakan diberi hak sekecil mungkin, dan tindakan berdampak besar meminta persetujuan manusia.
- Perlakukan teks dari luar yang dibaca AI sebagai data, bukan perintah, karena isinya bisa dibuat untuk menyesatkan.

## 6.10 Deteksi dan Tanggapan Insiden Keamanan

### Yang perlu dicatat dan diperhatikan

- Masuk berhasil dan gagal, terutama akun admin.
- Perubahan hak akses dan pengaturan penting.
- Ekspor dan penghapusan data dalam jumlah besar.
- Pemakaian layanan atau tagihan yang melonjak.
- Peringatan dari penyedia tentang masuk dari tempat tidak biasa.

Simpan log cukup lama untuk ditelusuri, batasi siapa bisa menghapusnya, dan jangan mencatat rahasia di dalamnya.

### Langkah saat dugaan insiden

1. **Tenang dan catat** waktu serta apa yang terlihat. Jangan menghapus bukti.
2. **Batasi**: cabut sesi, ganti sandi dan kunci terkait, matikan akun atau fitur yang terdampak.
3. **Nilai**: data apa, milik siapa, berapa banyak, sejak kapan.
4. **Minta bantuan** bila di luar kemampuan: penyedia hosting, ahli keamanan, penasihat hukum.
5. **Pulihkan** dari keadaan yang diketahui bersih, lalu pantau lebih ketat.
6. **Beri tahu** pihak yang berhak tahu: pelanggan, dan otoritas bila diwajibkan. Sampaikan fakta, apa yang belum diketahui, dan apa yang sebaiknya mereka lakukan.
7. **Tinjau** tanpa menyalahkan dan tambahkan kontrol.

Tentukan sebelumnya siapa pemimpin, di mana saluran komunikasi cadangan bila email utama yang bermasalah, dan daftar kontak penting yang tersimpan di luar sistem itu.

Bila peneliti atau pengguna melaporkan celah dengan itikad baik, berterima kasihlah, verifikasi, perbaiki, dan beri kabar. Sediakan satu alamat khusus untuk laporan itu.

### Rencana insiden satu halaman

Tulis sebelum dibutuhkan, lalu cetak atau simpan di tempat yang tidak bergantung pada sistem yang mungkin bermasalah:

| Bagian | Isi |
|---|---|
| Pemimpin dan pengganti | Raka; bila tidak bisa dihubungi, Sinta |
| Saluran cadangan | Grup pesan atau telepon di luar email usaha |
| Tombol darurat | Cara mengeluarkan semua sesi, mematikan fitur, memutus akses kunci |
| Kontak | Penyedia hosting, bank, penasihat hukum, toko pelanggan utama |
| Bukti | Siapa menyimpan log dan tangkapan layar, di mana |
| Pesan | Templat awal kepada pelanggan |

Latih sekali setahun dengan skenario di atas meja: "Email usaha diambil alih pukul 20.00. Apa yang kita lakukan?" Setengah jam latihan sering menemukan bahwa kode pemulihan tidak ada yang tahu letaknya, atau nomor penyedia hanya tersimpan di email yang sedang bermasalah.

## 6.11 Rencana 90 Hari untuk Tim Kecil

Jangan mengerjakan semuanya sekaligus. Urutkan menurut risiko dan usaha.

| Waktu | Tindakan | Perkiraan jam |
|---|---|---|
| Minggu 1 | Inventaris akun; dua langkah pada email, domain, hosting, repositori | 4 |
| Minggu 2 | Pengelola sandi tim; cabut akses lama; kunci layar dan enkripsi laptop | 4 |
| Minggu 3-4 | Pindahkan rahasia dari kode; rotasi yang pernah bocor | 6 |
| Bulan 2 | Uji hak akses antar toko; peringatan dependensi; uji pulih cadangan | 14 |
| Bulan 3 | Daftar onboarding/offboarding; rencana insiden satu halaman; aturan verifikasi pembayaran; tinjauan akses | 8 |

Total sekitar 36 jam dalam tiga bulan (ilustrasi). Sesudahnya: tinjauan akses dan pembaruan tiap bulan atau tiga bulan, dan register risiko ditinjau saat ada fitur atau layanan baru.

### Apa yang boleh ditunda

Sama pentingnya adalah memutuskan apa yang belum dikerjakan. Usaha tiga orang biasanya belum memerlukan tim keamanan, sertifikasi formal, atau alat pemantauan ancaman yang mahal. Kalau pelanggan besar memintanya, itu keputusan usaha tersendiri: hitung biaya dan manfaatnya, seperti perkiraan kerugian di 6.3. Tuliskan hal yang ditunda di register dengan status "diterima sementara", alasannya, dan pemicu untuk meninjau, misalnya saat menyimpan jenis data baru, saat jumlah toko berlipat, saat menambah orang di tim, atau sesudah insiden. Dengan begitu penundaan adalah keputusan sadar yang bisa diperiksa, bukan kelalaian.

### Mengukur apakah kontrol benar-benar jalan

Menulis aturan tidak sama dengan menjalankannya. Sekali per tiga bulan, periksa beberapa bukti sederhana:

- Berapa akun penting yang sudah memakai verifikasi dua langkah, dari seluruh akun penting?
- Adakah akses milik orang yang sudah tidak bekerja?
- Kapan terakhir cadangan dipulihkan, dan berapa lama?
- Berapa peringatan dependensi serius yang lewat tenggat?
- Apakah permintaan ganti rekening terakhir diverifikasi sesuai aturan?

Jawab dengan bukti, misalnya layar pengaturan atau catatan, bukan dengan ingatan. Bila sebuah aturan berulang kali dilanggar, periksa dulu apakah aturannya terlalu merepotkan. Kontrol yang dipakai setengah hati perlu dibuat lebih mudah, misalnya dengan pengelola sandi yang mengisi otomatis, sebelum orangnya ditegur.

## 6.12 Studi Kasus

### Kasus 1: Laptop tertinggal

Bayu meninggalkan laptop di kereta. Di dalamnya ada salinan file ekspor pesanan untuk menyelidiki bug minggu lalu, dan peramban masih masuk ke akun hosting.

Tindakan: segera laporkan ke tim; keluarkan sesi aktif dari akun hosting, repositori, email, dan pengelola sandi; ganti sandi serta kunci yang tersimpan; bila ada fitur hapus jarak jauh, gunakan; periksa log masuk. Apakah disk terenkripsi menentukan seberapa parah. Tanpa enkripsi, anggap file ekspor terbaca dan nilai kewajiban memberi tahu toko.

Pelajaran: file ekspor seharusnya dihapus setelah selesai, dan enkripsi mengubah insiden besar menjadi kehilangan barang.

### Kasus 2: Rekening pemasok "berubah"

Dina menerima pesan yang tampak dari pemasok parafin, lengkap dengan logo, bahwa rekening berubah dan tagihan Rp18 juta (ilustrasi) harus dibayar hari ini. Dina menelepon nomor pemasok yang tercatat di buku lama. Pemasok tidak pernah mengirim pesan itu.

Tindakan: tidak membayar, simpan pesan sebagai bukti, beri tahu pemasok dan bank bila perlu, ingatkan karyawan. Pastikan aturan verifikasi ditulis, bukan bergantung pada keberuntungan bahwa Dina yang menerima.

Pelajaran: verifikasi lewat saluran lain adalah kontrol yang murah dan kuat.

### Kasus 3: Kunci di repositori

Bayu menemukan token layanan pesan tertulis di kode sejak empat bulan lalu; repositori pernah dibagikan kepada kontraktor yang sudah selesai.

Tindakan: rotasi token sekarang; pindahkan ke konfigurasi rahasia; periksa log pemakaian untuk pengiriman tak dikenal dan lonjakan tagihan; cabut akses kontraktor; periksa rahasia lain; nyalakan pemindaian rahasia. Tulis tinjauan singkat. Jangan menuduh kontraktor tanpa bukti.

Pelajaran: anggap rahasia yang pernah terbuka sudah bocor, dan rapikan akses saat proyek selesai.

## 6.13 Kesalahan Umum

- **Menganggap usaha kecil bukan sasaran.** Serangan otomatis tidak memilih ukuran.
- **Membeli alat sebelum merapikan akses.** Dua langkah dan pencabutan akses lama lebih berharga daripada alat mahal yang tak dikelola.
- **Akun bersama.** Tidak bisa ditelusuri dan sulit dicabut.
- **Menyembunyikan tombol dan menyebutnya pengaman.** Otorisasi harus di server.
- **Menghapus rahasia dari file tanpa mengganti kuncinya.**
- **Menyalin data asli untuk uji.**
- **Mengandalkan pelatihan saja** untuk menahan penipuan pembayaran, tanpa prosedur verifikasi.
- **Menyimpan data "siapa tahu berguna".**
- **Menunda pembaruan terus-menerus.**
- **Menyalahkan pelapor**, sehingga laporan berikutnya terlambat.
- **Menganggap sertifikasi atau daftar periksa sama dengan aman.** Daftar periksa membantu, tetapi risiko berubah saat fitur dan orang berubah.

## Rangkuman

Keamanan adalah pengelolaan risiko atas kerahasiaan, integritas, dan ketersediaan. Mulailah dengan mengetahui akun dan data, lalu urutkan risiko dengan kemungkinan dan dampak, serta putuskan mengurangi, menghindari, mengalihkan, atau menerima. Fondasinya adalah akses: sandi unik, verifikasi dua langkah, hak paling kecil, dan pencabutan yang disiplin. Perangkat dienkripsi dan diperbarui. Di aplikasi, otorisasi diperiksa di server, masukan tidak dipercaya, dan persyaratan keamanan ditulis agar bisa diuji. Rahasia tidak masuk kode, dependensi dirawat, data disimpan sesedikit mungkin. Penipuan ditahan dengan prosedur verifikasi, dan insiden ditangani dengan batasi, nilai, pulihkan, beri tahu, dan belajar.

## Glosarium

- **Aset**: hal bernilai yang dilindungi.
- **Autentikasi**: memastikan siapa pengguna.
- **Enkripsi**: mengubah data agar hanya bisa dibaca dengan kunci.
- **Hash**: hasil fungsi satu arah, dipakai menyimpan sandi.
- **Hak akses paling kecil**: hanya akses yang perlu untuk tugas.
- **Integritas**: data tidak diubah tanpa hak.
- **Kelemahan**: celah yang bisa dimanfaatkan.
- **Kontrol**: tindakan yang mengurangi risiko.
- **MFA**: verifikasi dua langkah atau lebih.
- **Otorisasi**: menentukan apa yang boleh dilakukan pengguna.
- **Pemodelan ancaman**: memikirkan cara penyalahgunaan saat merancang.
- **Pengelola sandi**: aplikasi penyimpan sandi terenkripsi.
- **Register risiko**: daftar risiko, penilaian, pemilik, dan tindakan.
- **Retensi**: lama data disimpan sebelum dihapus atau dianonimkan.
- **Rotasi kunci**: mengganti rahasia dengan yang baru.

## Soal Latihan

### A. Konsep

1. Beri satu contoh pelanggaran kerahasiaan, integritas, dan ketersediaan pada aplikasi pesanan.
2. Apa beda autentikasi dan otorisasi, dan mengapa menyembunyikan tombol bukan pengaman?
3. Mengapa rahasia yang pernah masuk repositori harus diganti, bukan cukup dihapus?
4. Mengapa data minimal dianggap kontrol keamanan?
5. Mengapa prosedur verifikasi pembayaran lebih diandalkan daripada meminta orang "lebih waspada"?

### B. Hitungan dan Penerapan

6. Peluang akun admin diambil alih setahun 20% dengan kerugian Rp30 juta. Dengan verifikasi dua langkah peluang menjadi 4%, biayanya Rp500 ribu setahun. Hitung kerugian diharapkan sebelum dan sesudah, serta manfaat bersih. Apa yang terjadi bila peluang awal sebenarnya 5% dan sesudahnya 1%?
7. Nilai dan urutkan risiko berikut (K, D): A (2,5), B (4,3), C (3,5), D (5,2). Urutkan menurut skor, lalu jelaskan satu alasan mengubah urutan.
8. Kamu punya 17 jam. Pilihan: A verifikasi dua langkah (3 jam, mengurangi kerugian diharapkan Rp4,8 juta), B perbaikan pemeriksaan hak akses (12 jam, Rp6 juta), C enkripsi laptop (2 jam, Rp1,2 juta), D pelatihan penipuan (6 jam, Rp2 juta), E pembaruan dependensi (5 jam, Rp1,5 juta). Pilih kombinasi terbaik dan sebutkan apa yang ditunda. Anggap manfaat bisa dijumlahkan.
9. Tinjauan akses menemukan 14 pasangan orang-layanan. Lima tidak lagi perlu. Berapa persen yang dicabut? Sebutkan langkah lanjutan selain mencabut.
10. Kanvas Pesanan menyimpan 6.000 data pembeli. 35% tidak aktif lebih dari dua tahun. Berapa data tersisa bila yang tidak aktif dihapus atau dianonimkan, dan sebutkan dua hal yang harus diperiksa sebelum menghapus.

### C. Kasus

11. Seorang pemilik toko melapor bahwa ia melihat satu pesanan milik toko lain setelah mengubah alamat halaman di peramban. Tuliskan tindakanmu dalam jam pertama, hari pertama, dan minggu pertama, serta pesan kepada toko yang terdampak.
12. Raka ingin memakai asisten AI untuk membalas keluhan toko dengan memberinya akses ke seluruh basis data dan hak mengubah pesanan. Nilai risikonya dan rancang kontrol sebelum fitur boleh dipakai.

## Tugas Lapangan: Audit Akses dan Register Risiko

Kerjakan pada usaha software atau usaha keluarga (dengan izin pemilik):

1. Buat daftar akun dan akses seperti di 6.2, tanpa menulis sandi.
2. Buat peta data singkat: apa, di mana, siapa melihat.
3. Susun register lima risiko dengan skor, pemilik, kontrol, dan tanggal.
4. Lakukan tiga perbaikan nyata, misalnya verifikasi dua langkah, mencabut akses lama, dan enkripsi perangkat.
5. Tulis aturan verifikasi pembayaran satu paragraf dan sepakati dengan orang yang memegang uang.

Lakukan hanya pada sistem milikmu atau yang secara tertulis diizinkan untuk kamu periksa. Jangan mencoba menembus sistem orang lain, walau dengan niat baik. Serahkan ringkasan temuan kepada pemilik usaha, dengan hal yang belum selesai disebut apa adanya.

## Bacaan Lanjutan

- Ross Anderson, Security Engineering (Wiley). Luas dan mendalam; baca bab yang relevan saja.
- Adam Shostack, Threat Modeling: Designing for Security (Wiley). Panduan pemodelan ancaman.
- Tanya Janca, Alice and Bob Learn Application Security (Wiley). Pengantar ramah pemula.
- NIST Cybersecurity Framework 2.0 dan NIST SP 800-63B (pedoman identitas digital), tersedia dari NIST; cek edisi terbaru.
- OWASP Top 10 dan OWASP Cheat Sheet Series; cek edisi terbaru.
