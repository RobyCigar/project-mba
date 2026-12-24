# Bab 6. Tata Kelola Data: Akses, Kualitas, dan Cadangan

> TEC4 Transformasi Digital dan Data, bab 6. Bab 4 membahas sumber kebenaran tunggal dan dashboard, bab 5 membahas otomasi yang mengalirkan data. Bab ini menjawab pertanyaan yang muncul begitu data mulai mengalir: siapa boleh melihat dan mengubahnya, seberapa bisa dipercaya, dan apa yang terjadi kalau hilang atau bocor. OPS1 bab 9 sudah membahas master data pemasok dan bahan, OPS1 bab 5 membahas penyimpanan resep, dan OPS4 bab 6 memberi dasar singkat akses dan cadangan di pabrik; bab ini memperluasnya menjadi aturan yang bisa dijalankan. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membuat inventaris data usaha dan mengelompokkannya menurut tingkat kerahasiaan.
2. Menetapkan pemilik, penjaga, dan pemakai untuk setiap kelompok data.
3. Menyusun matriks akses dengan prinsip hak minimum, termasuk saat orang masuk, pindah, dan keluar.
4. Menjaga takaran dan pengetahuan proses sebagai rahasia usaha tanpa membuatnya hilang.
5. Mengukur kualitas data dengan angka sederhana dan memperbaiki penyebabnya.
6. Merancang cadangan berdasarkan berapa data dan waktu yang boleh hilang, lalu menguji pemulihannya.
7. Menyiapkan tanggapan untuk kehilangan, kebocoran, dan pembajakan akun.

## Cara Belajar Bab Ini

Siapkan sembilan sampai sepuluh jam: empat jam membaca dan menghitung ulang contoh, dua jam soal latihan, sisanya untuk tugas lapangan. Buka daftar aplikasi dan file yang dipakai usahamu. Kamu akan terkejut berapa banyak tempat yang menyimpan data pelanggan atau harga.

Jangan memasukkan data sensitif asli ke dalam latihanmu. Cukup tulis jenisnya, misalnya "daftar harga beli", bukan isinya. Untuk takaran, tulis hanya "takaran warna" dan di mana ia disimpan, bukan angkanya.

## 6.1 Apa Itu Tata Kelola Data

**Tata kelola data** adalah seperangkat keputusan dan kebiasaan tentang data: apa yang disimpan, siapa bertanggung jawab, siapa boleh melihat dan mengubah, bagaimana dijaga benar, berapa lama disimpan, dan bagaimana dipulihkan. Kata "tata kelola" terdengar seperti urusan perusahaan besar dengan komite dan dokumen tebal. Untuk usaha berisi empat orang, isinya bisa muat di satu halaman.

Tanpa tata kelola, masalah muncul dengan pola yang dikenal:

- Dua daftar harga beredar dan sales memakai yang lama.
- Seorang bekas karyawan masih bisa membuka folder pesanan.
- Nomor telepon toko ada di ponsel pribadi satu orang.
- Laptop yang berisi pembukuan rusak, dan tidak ada salinan.
- Angka di dashboard diperdebatkan setiap rapat karena tidak ada yang tahu sumbernya.

Semua ini terlihat sebagai masalah teknologi, tetapi akarnya adalah keputusan yang tidak pernah dibuat. Komputer yang lebih mahal tidak memperbaikinya.

### Empat pertanyaan tata kelola

Untuk setiap jenis data, jawab:

1. Siapa yang bertanggung jawab?
2. Siapa yang boleh apa?
3. Bagaimana kita tahu datanya benar?
4. Apa yang terjadi kalau hilang atau bocor?

Sisa bab ini menjawab keempatnya.

### Tata kelola bukan penghalang

Aturan yang terlalu rumit akan dilangkahi. Kalau untuk melihat stok seseorang harus minta izin, ia akan membuat daftar stok sendiri di buku, dan kamu kembali punya dua kebenaran. Ukurannya sederhana: aturan harus membuat cara yang benar lebih mudah daripada cara yang salah.

## 6.2 Inventaris dan Klasifikasi Data

Kamu tidak bisa menjaga apa yang tidak kamu ketahui. Langkah pertama adalah daftar.

### Inventaris data

Buat tabel dengan kolom: jenis data, tempat disimpan, bentuk, pemakai, dan seberapa parah bila hilang atau bocor. Contoh ilustrasi Pelita Jaya:

| Jenis data | Tempat | Bentuk | Pemakai utama | Bila hilang | Bila bocor |
|---|---|---|---|---|---|
| Pesanan | Spreadsheet, chat | Digital | Dina, sales | Parah | Sedang |
| Daftar pelanggan | Spreadsheet, ponsel | Digital | Dina | Parah | Parah |
| Harga beli dan pemasok | Buku, file | Campuran | Pak Hasan, Dina | Parah | Parah |
| Takaran dan catatan proses | Buku Pak Hasan | Kertas | Pak Hasan | Sangat parah | Sangat parah |
| Data gaji | File | Digital | Pak Hasan | Sedang | Parah |
| Katalog produk | Situs, brosur | Publik | Siapa saja | Ringan | Tidak masalah |

Perhatikan baris takaran. Data itu bukan hanya berisiko bocor, tetapi juga hilang karena tinggal di satu buku atau satu kepala. OPS1 bab 10 membahas cara memindahkan pengetahuan dengan hati-hati. Di sini kita mengurus akses dan penyimpanannya.

### Empat tingkat kerahasiaan

Lebih dari empat tingkat membuat orang bingung.

| Tingkat | Arti | Contoh | Aturan ringkas |
|---|---|---|---|
| Publik | Boleh dilihat siapa saja | Katalog, jam buka | Bebas, tetapi hanya pemilik yang mengubah |
| Internal | Untuk tim | Jadwal kirim, stok jadi | Akun tim, tidak dibagikan ke luar |
| Rahasia | Hanya yang perlu | Harga beli, data pelanggan, gaji | Akses per orang, tercatat |
| Sangat rahasia | Sedikit sekali orang | Takaran, kata sandi induk | Disimpan terpisah, tidak masuk otomasi |

Kalau ragu memberi tingkat, pilih yang lebih ketat dulu dan longgarkan bila terbukti menghambat.

### Berapa lama disimpan

Data yang tidak perlu disimpan tidak perlu dijaga. Tentukan masa simpan untuk tiap jenis. Catatan keuangan dan pajak punya ketentuan penyimpanan tertentu; cek yang terbaru atau tanyakan akuntanmu. Data pelanggan yang sudah lama tidak aktif dan tidak ada alasan menyimpannya sebaiknya dihapus secara sadar, bukan dibiarkan menumpuk.

## 6.3 Peran: Pemilik, Penjaga, Pemakai

Aturan tanpa nama tidak jalan. Tiga peran cukup untuk usaha kecil.

- **Pemilik data**: orang yang memutuskan siapa boleh mengakses dan apa arti data itu. Biasanya pemimpin bagian yang bersangkutan.
- **Penjaga data** (sering disebut steward): orang yang merawat sehari-hari: memeriksa duplikat, melengkapi kolom, menjalankan cadangan.
- **Pemakai data**: orang yang membaca atau memasukkan sesuai haknya, dan melaporkan kalau ada yang janggal.

Satu orang boleh memegang lebih dari satu peran. Yang penting, setiap kelompok data punya tepat satu pemilik. "Milik bersama" berarti tidak ada yang bertanggung jawab.

### Contoh ilustrasi Pelita Jaya

| Kelompok data | Pemilik | Penjaga | Pemakai |
|---|---|---|---|
| Pesanan dan pelanggan | Dina | Dina | Sales, Pak Hasan |
| Harga dan pemasok | Pak Hasan | Dina | Pak Hasan, Dina |
| Stok | Dina | Penanggung jawab gudang | Produksi, sales |
| Takaran | Pak Hasan | Pak Hasan | Orang yang ia tunjuk |
| Infrastruktur dan cadangan | Dina | Studio Kanvas (Bayu) | Semua, tanpa mengubah |

Perhatikan baris terakhir. Studio Kanvas membantu teknis, tetapi pemilik tetap Dina. Pihak luar tidak pernah menjadi pemilik data usahamu.

### Definisi bersama

Banyak perdebatan data sebetulnya perbedaan definisi. Apakah "penjualan" dihitung saat pesanan dikonfirmasi, saat dikirim, atau saat dibayar? Apakah "pelanggan aktif" berarti memesan dalam 30 atau 90 hari? Pemilik data menulis definisinya sekali dan memakainya di semua laporan. Bab 4 membahas angka dashboard; definisi itulah fondasinya.

## 6.4 Akses: Hak Minimum dan Daur Hidup Akun

### Prinsip hak minimum

**Hak minimum** (least privilege) berarti setiap orang mendapat hak yang diperlukan untuk pekerjaannya, tidak lebih. Ini bukan soal curiga. Orang jujur pun bisa salah klik, ponselnya bisa hilang, dan akunnya bisa dibajak. Semakin sedikit yang bisa dilakukan sebuah akun, semakin kecil kerusakan bila sesuatu salah.

Hak bisa dibagi menjadi: tidak ada, lihat, tambah, ubah, hapus, dan kelola (mengatur hak orang lain). Jarang ada orang yang perlu "hapus". Hampir tidak ada yang perlu "kelola" selain satu atau dua orang.

### Matriks akses

Tulis dalam satu tabel. Ilustrasi:

| Data | Pak Hasan | Dina | Sales | Gudang | Studio Kanvas |
|---|---|---|---|---|---|
| Pesanan | Lihat | Ubah | Tambah | Lihat | Tidak |
| Daftar pelanggan | Lihat | Ubah | Lihat milik sendiri | Tidak | Tidak |
| Harga beli | Ubah | Lihat | Tidak | Tidak | Tidak |
| Stok | Lihat | Ubah | Lihat | Tambah | Tidak |
| Takaran | Ubah | Atas izin | Tidak | Tidak | Tidak |
| Pengaturan sistem | Tidak | Kelola | Tidak | Tidak | Atas permintaan |

"Atas permintaan" berarti hak diberikan untuk tugas tertentu dan dicabut sesudahnya, dengan catatan siapa memberi, kapan, dan untuk apa. Untuk otomasi (bab 5) buat akun atau token tersendiri yang hanya bisa membaca atau menulis lembar yang diperlukan, bukan akun Dina.

### Akun dan kata sandi

- Setiap orang punya akun sendiri. Akun bersama menghilangkan jejak siapa berbuat apa, dan mencabut aksesnya berarti mengganti kata sandi untuk semua.
- Pakai pengelola kata sandi (password manager). Kata sandi panjang dan berbeda untuk setiap layanan.
- Aktifkan verifikasi dua langkah, terutama untuk surel, penyimpanan awan, dan aplikasi keuangan. Surel adalah kunci induk: lewat surel, kata sandi lain bisa diatur ulang.
- Simpan kode pemulihan di tempat aman yang bisa dijangkau bila pemegangnya berhalangan.
- Kunci layar ponsel dan laptop, dan aktifkan penguncian atau penghapusan jarak jauh bila tersedia.

### Daur hidup akses: masuk, pindah, keluar

Kebanyakan kebocoran kecil bukan karena peretas hebat, melainkan akses yang lupa dicabut.

| Kejadian | Yang dilakukan | Batas waktu |
|---|---|---|
| Orang baru | Beri akun sesuai peran, jelaskan aturan data | Sebelum mulai bekerja |
| Pindah tugas | Tambah hak baru dan **cabut** yang lama | Hari itu |
| Keluar | Cabut semua akses, ganti kata sandi bersama bila masih ada, ambil perangkat | Hari itu |
| Vendor selesai | Cabut akun dan token vendor | Saat serah terima |

Buat daftar periksa keluar yang berisi semua layanan. Tanpa daftar, yang terlupa selalu layanan kecil: akun formulir, grup chat, folder lama.

### Tinjauan berkala

Setiap tiga bulan, pemilik data melihat daftar siapa punya hak apa dan menjawab: apakah masih perlu? Lima belas menit cukup. Catat tanggalnya.

### Takaran: rahasia yang harus tetap bisa hidup

Takaran warna dan pengetahuan proses ayahmu punya dua risiko yang berlawanan: bocor ke orang yang tidak berhak, dan hilang karena hanya ada di satu tempat. Menyembunyikannya terlalu rapat memperbesar risiko kedua. Beberapa prinsip:

- **Keputusan ada di Pak Hasan** sebagai pemilik. Tugasmu mengusulkan cara dan menjelaskan risiko, bukan menyalin diam-diam.
- Simpan terpisah dari data operasional. Daftar pesanan hanya memakai kode produk.
- Buat satu salinan cadangan yang tertutup, misalnya dalam amplop tersegel atau file terenkripsi di tempat yang disepakati, dengan aturan kapan boleh dibuka (misalnya bila Pak Hasan sakit berkepanjangan) dan oleh siapa.
- Jangan menaruhnya di chat, surel, layanan AI, atau layanan penghubung otomasi.
- Batasi jumlah orang yang tahu lengkap. Untuk produksi harian, lembar batch bisa memuat hanya yang perlu dikerjakan; OPS1 bab 5 membahas bentuk dokumennya.
- Catat kapan dan oleh siapa salinan tertutup dibuka.

Kalau Pak Hasan menolak salinan apa pun, jangan memaksa. Tanyakan: "Kalau Bapak tidak bisa ke pabrik selama sebulan, apa yang ingin Bapak terjadi?" Jawabannya sering membuka jalan yang ia sendiri bisa terima.

Kerahasiaan juga punya sisi hukum. Perlindungan rahasia dagang umumnya mensyaratkan pemiliknya menjaga kerahasiaan secara nyata; cek aturan terbaru atau tanyakan ahli hukum. C11 sudah membahas dasar hukum bisnis.

## 6.5 Data Pribadi dan Etika

Daftar pelanggan memuat nama, nomor telepon, alamat, dan riwayat beli. Data karyawan memuat identitas dan gaji. Indonesia memiliki undang-undang pelindungan data pribadi; rincian kewajiban dan pelaksanaannya bisa berubah, jadi cek yang terbaru atau tanyakan ahli. Sambil memeriksa aturannya, pegang prinsip yang baik di mana pun:

- Kumpulkan hanya yang perlu. Kalau tanggal lahir pemilik toko tidak dipakai, jangan diminta.
- Jelaskan untuk apa data dipakai.
- Pakai hanya untuk tujuan itu. Nomor yang diberikan untuk pengiriman tidak otomatis boleh dimasukkan ke daftar promosi.
- Hormati permintaan untuk memperbaiki atau menghapus, sejauh tidak bertentangan dengan kewajiban menyimpan.
- Jangan membagikan ke pihak lain tanpa dasar yang jelas.
- Jangan menyalin daftar pelanggan ke ponsel pribadi.

### Data dan layanan AI

Menempelkan daftar pelanggan ke chatbot untuk "tolong rapikan" berarti mengirim data itu ke pihak lain. Baca ketentuan penyimpanan dan pemakaian datanya lebih dulu, hapus atau samarkan identitas bila memungkinkan, dan jangan pernah mengirim takaran. Penyamaran sederhana: ganti nama toko dengan kode, buang nomor telepon.

### Pertanyaan uji etika

Sebelum memakai data untuk hal baru, tanyakan: kalau pelanggan itu tahu persis apa yang kita lakukan, apakah ia akan merasa wajar? Kalau ragu, jangan, atau minta izin. Ini lebih sederhana daripada membaca pasal, dan biasanya mengarah ke tempat yang sama.

## 6.6 Kualitas Data

Data yang rapi tidak sama dengan data yang benar. **Kualitas data** berarti data cukup baik untuk keputusan yang memakainya.

### Enam dimensi

| Dimensi | Pertanyaan | Contoh masalah |
|---|---|---|
| Kelengkapan | Apakah kolom penting terisi? | Toko tanpa nomor telepon |
| Akurasi | Apakah sesuai kenyataan? | Alamat lama |
| Konsistensi | Apakah sama di semua tempat? | Harga berbeda di dua daftar |
| Ketepatan waktu | Apakah cukup baru? | Stok terakhir diperbarui minggu lalu |
| Validitas | Apakah sesuai format dan aturan? | Jumlah diisi "dua lusin" di kolom angka |
| Keunikan | Apakah satu hal tercatat satu kali? | Toko yang sama dua baris |

### Mengukurnya

Misalkan daftar pelanggan Pelita Jaya (ilustrasi) berisi 400 baris. Ditemukan 36 baris tanpa nomor telepon dan 24 baris yang merupakan duplikat.

```
Kelengkapan nomor telepon = (400 - 36) / 400 = 91%
Keunikan                  = (400 - 24) / 400 = 94%
```

Akurasi tidak bisa dihitung dari file saja, karena perlu dibandingkan dengan kenyataan. Ambil sampel: hubungi 50 toko dan periksa apakah data kontaknya benar. Kalau 44 benar:

```
Akurasi (perkiraan dari sampel) = 44 / 50 = 88%
```

Angka sampel punya ketidakpastian; C05 membahas dasar menafsirkan sampel. Untuk usaha kecil, yang penting sampelnya diambil acak, bukan toko yang kamu kenal baik.

### Tetapkan ambang menurut pemakaian

Tidak semua kolom perlu 100%. Nomor telepon untuk pengingat tagihan perlu hampir lengkap, sedangkan kolom "catatan" boleh kosong. Tulis ambangnya:

| Data | Dimensi | Ambang | Diperiksa |
|---|---|---|---|
| Nomor telepon pelanggan | Kelengkapan | 98% | Bulanan |
| Kode pelanggan | Keunikan | 100% | Mingguan |
| Stok bahan | Ketepatan waktu | Diperbarui di hari yang sama | Harian |
| Harga jual | Konsistensi | Satu daftar saja | Saat berubah |

### Penyebab, bukan hanya pembersihan

Membersihkan data sekali terasa memuaskan, tetapi enam bulan kemudian kotor lagi bila penyebabnya tetap. Untuk setiap jenis kesalahan, tanyakan di mana ia lahir. Duplikat toko mungkin lahir karena sales tidak bisa mencari toko yang sudah ada saat di lapangan, sehingga membuat baru. Obatnya bukan penghapus duplikat bulanan, tetapi pencarian yang mudah di formulir.

## 6.7 Mencegah Lebih Murah daripada Membersihkan

### Kendali di pintu masuk

- **Daftar pilihan** untuk produk, warna, dan pelanggan, bukan ketik bebas.
- **Kolom wajib** untuk yang benar-benar perlu. Terlalu banyak kolom wajib membuat orang mengisi asal.
- **Batas wajar**: jumlah nol atau jauh di atas biasa minta konfirmasi.
- **Format tunggal** untuk tanggal dan satuan. OPS1 bab 9 membahas satuan dan kode.
- **Pencegah ganda**: peringatan bila nama atau nomor yang mirip sudah ada.

PRE3 bab 1 menunjukkan cara membangun pemeriksaan di spreadsheet.

### Pemeriksaan berkala

Jadwalkan pemeriksaan pendek: mingguan untuk duplikat dan pesanan tanpa status, bulanan untuk kelengkapan, triwulanan untuk akurasi sampel. Sepuluh menit yang rutin mengalahkan satu hari penuh setahun sekali.

### Menimbang biaya

Apakah perlu repot? Hitung secara kasar (ilustrasi). Misalkan 3% dari 200 pengiriman per bulan salah alamat karena data usang, dan setiap salah antar menghabiskan Rp40.000:

```
Biaya salah antar = 200 x 3% x 40.000 = 240.000 per bulan
```

Kalau pemeriksaan bulanan memakan 3 jam dengan nilai Rp25.000 per jam, biayanya Rp75.000. Jika pemeriksaan itu memangkas salah antar menjadi 1%:

```
Biaya salah antar baru = 200 x 1% x 40.000 = 80.000
Total                  = 80.000 + 75.000 = 155.000
Penghematan bersih     = 240.000 - 155.000 = 85.000 per bulan
```

Angkanya kecil tetapi positif, dan belum menghitung kepercayaan toko. Kalau penurunannya ternyata hanya menjadi 2%, totalnya 235.000 dan penghematan hampir hilang (5.000). Karena itu ukur hasil pemeriksaan, jangan mengandaikannya.

### Memperbaiki data lama dengan aman

Sebelum membersihkan massal, buat cadangan. Kerjakan di salinan, catat aturan yang dipakai, periksa beberapa contoh, baru terapkan. Menggabungkan dua toko yang ternyata berbeda lebih sulit diperbaiki daripada duplikat.

## 6.8 Cadangan

**Cadangan** (backup) adalah salinan data yang bisa dipakai memulihkan setelah kehilangan. Kehilangan datang dari banyak arah: perangkat rusak atau hilang, file terhapus, akun dibajak, program penyandera (ransomware), kebakaran, atau kesalahan sendiri. Untuk pabrik yang memakai api dan bahan mudah terbakar, salinan yang tinggal di gedung yang sama bukan cadangan yang cukup.

### Sinkronisasi bukan cadangan

Penyimpanan awan yang menyinkronkan folder menyalin perubahan, termasuk kesalahan. File yang terhapus atau terenkripsi penyandera ikut terhapus atau terenkripsi di salinan sinkron. Riwayat versi dan tempat sampah membantu, tetapi masanya terbatas; cek ketentuan layananmu. Cadangan adalah salinan yang terpisah dan tidak berubah hanya karena aslinya berubah.

### Aturan 3-2-1

OPS4 bab 6 sudah memperkenalkannya: tiga salinan, dua jenis media, satu di lokasi lain. Tambahan yang berguna: setidaknya satu salinan **terputus** atau tidak bisa diubah dari akun sehari-hari, sehingga penyerang atau kesalahan tidak bisa menghapusnya.

### Jenis cadangan

| Jenis | Isi | Ruang | Pemulihan |
|---|---|---|---|
| Penuh | Semua data | Besar | Paling sederhana |
| Inkremental | Perubahan sejak cadangan terakhir apa pun | Kecil | Butuh penuh dan semua inkremental sesudahnya |
| Diferensial | Perubahan sejak cadangan penuh terakhir | Sedang, membesar | Butuh penuh dan satu diferensial |

### Menghitung ruang

Misalkan data 4 GB (ilustrasi), dan setiap hari berubah 0,2 GB. Jadwal: penuh setiap Minggu, inkremental Senin sampai Sabtu.

```
Per minggu (inkremental) = 4 + 6 x 0,2 = 5,2 GB
Kalau penuh setiap hari  = 7 x 4       = 28 GB
Retensi 4 minggu         = 4 x 5,2     = 20,8 GB, dibandingkan 112 GB
```

Inkremental menghemat ruang banyak, tetapi memulihkan data hari Kamis butuh cadangan penuh ditambah empat inkremental (Senin, Selasa, Rabu, Kamis). Satu file rusak di tengah rantai bisa menggagalkan pemulihan sesudahnya. Banyak alat cadangan mengurus rantai ini otomatis; tetap uji.

### RPO dan RTO

Dua angka menentukan rancangan:

- **RPO** (recovery point objective): berapa banyak data, diukur dalam waktu, yang boleh hilang.
- **RTO** (recovery time objective): berapa lama boleh tidak bisa dipakai.

Pertanyaannya kepada pemilik: "Kalau sistem rusak sekarang, pekerjaan berapa lama yang sanggup kamu ketik ulang?" dan "Berapa lama kamu bisa melayani toko tanpa sistem?"

Contoh ilustrasi: cadangan otomatis setiap hari pukul 18.00, laptop rusak Selasa pukul 16.00. Cadangan terakhir Senin pukul 18.00, jadi data yang hilang adalah 22 jam. Kalau rata-rata ada 6 pesanan per hari kerja, sekitar 6 pesanan harus direkonstruksi dari chat dan nota. Kalau itu terlalu banyak, perpendek RPO dengan cadangan lebih sering, atau simpan salinan pesanan di dua tempat.

Untuk waktu unduh cadangan 5,2 GB pada sambungan 10 Mbps (10 megabit per detik):

```
5,2 GB x 8.000 = 41.600 megabit
41.600 / 10    = 4.160 detik, sekitar 69 menit
```

Itu baru mengunduh. Menyiapkan perangkat pengganti, memasang aplikasi, mengatur akun, dan memeriksa data bisa memakan beberapa jam lagi. Kalau RTO pemilik adalah dua jam, perlu perangkat cadangan yang sudah siap atau salinan lokal.

### Jadwal per jenis data

| Data | RPO (ilustrasi) | Cadangan | Penanggung jawab |
|---|---|---|---|
| Pesanan | 1 hari | Otomatis harian ke awan, mingguan ke drive terpisah | Dina |
| Pembukuan | 1 hari | Cadangan harian oleh aplikasi (cek jaminannya), ditambah ekspor mingguan | Dina |
| Takaran | Saat berubah | Salinan tertutup diperbarui | Pak Hasan |
| Foto katalog dan desain | 1 minggu | Mingguan | Studio Kanvas |

Ingat juga data di aplikasi layanan (SaaS). Pemasoknya menjaga sistemnya, tetapi belum tentu menjaga kamu dari menghapus data sendiri atau akunmu ditutup. Cek apa yang mereka jamin, dan ekspor berkala.

### Cadangan juga rahasia

Cadangan memuat semua data sekaligus. Enkripsi, batasi siapa yang bisa memulihkan, dan simpan kunci enkripsi di tempat yang tidak ikut hilang bersama cadangannya.

## 6.9 Uji Pemulihan

Cadangan yang belum pernah dipulihkan hanya harapan. Banyak orang baru tahu cadangannya kosong, rusak, atau terenkripsi dengan kunci yang hilang pada saat mereka paling membutuhkannya.

### Cara menguji

Setiap tiga bulan, atau setelah perubahan besar:

1. Pilih satu skenario, misalnya "laptop Dina hilang".
2. Pulihkan ke perangkat atau folder lain, jangan menimpa yang asli.
3. Buka file, periksa beberapa catatan dan totalnya cocok.
4. Catat waktu yang dibutuhkan dan hambatan.
5. Perbaiki, lalu jadwalkan uji berikutnya.

### Catatan uji

| Tanggal | Skenario | Waktu nyata | Data hilang | Masalah | Tindakan |
|---|---|---|---|---|---|
| (tanggal) | Laptop hilang | 3 jam | Setengah hari | Kata sandi layanan hanya ada di laptop itu | Pindahkan ke pengelola kata sandi |

Baris contoh ilustrasi itu menunjukkan hasil yang khas: datanya ada, tetapi ada sesuatu di jalan menuju data yang tidak pernah dipikirkan.

## 6.10 Saat Terjadi Insiden

Siapkan kartu satu halaman sebelum dibutuhkan. Dalam keadaan panik, orang tidak membaca dokumen panjang.

### Perangkat hilang atau dicuri

- Kunci atau hapus jarak jauh.
- Ganti kata sandi akun yang tersimpan di perangkat, mulai dari surel.
- Keluarkan sesi aktif dari pengaturan akun.
- Catat data apa yang ada di sana.

### Akun dibajak

- Ganti kata sandi dari perangkat yang aman, aktifkan verifikasi dua langkah.
- Periksa aturan penerusan surel, perangkat terhubung, dan izin aplikasi yang tidak dikenal.
- Beri tahu pelanggan bila ada pesan palsu dikirim atas namamu, terutama perubahan rekening. Pelanggan sebaiknya sudah tahu bahwa rekening usaha tidak pernah diubah lewat chat tanpa konfirmasi suara.

### File terhapus atau disandera

- Putuskan perangkat dari jaringan.
- Jangan menimpa cadangan dengan data yang sudah rusak; hentikan sinkronisasi dan cadangan otomatis sementara.
- Pulihkan dari salinan sebelum kejadian ke perangkat bersih.
- Minta bantuan ahli. Membayar penyandera tidak menjamin data kembali.

### Data bocor

- Hentikan sumber kebocoran dan cabut akses terkait.
- Catat apa yang bocor, kapan diketahui, siapa terdampak.
- Periksa kewajiban pemberitahuan menurut aturan terbaru dan minta nasihat hukum. Jangan menutupinya; pelanggan yang tahu lebih awal bisa melindungi diri.

### Setelah reda

Adakan tinjauan tanpa menyalahkan: apa yang terjadi, mengapa mungkin, apa yang diubah. Orang yang takut disalahkan akan menyembunyikan insiden berikutnya, dan itu lebih berbahaya daripada insidennya.

### Menimbang biaya perlindungan

Perlindungan juga punya biaya. Misalkan peluang kehilangan data besar dalam setahun 10% dan kerugiannya Rp15.000.000 (ilustrasi):

```
Kerugian yang diharapkan = 10% x 15.000.000 = 1.500.000 per tahun
```

Kalau cadangan otomatis dan drive eksternal berbiaya Rp600.000 setahun, ia layak selama mengurangi kerugian yang diharapkan lebih dari Rp600.000. Angka peluang itu tebakan, jadi jangan diperlakukan seperti hasil pengukuran. Untuk kejadian yang bisa mengakhiri usaha, perlindungan layak walau peluangnya kecil, karena rata-rata tidak berarti banyak kalau satu kejadian saja sudah cukup.

## 6.11 Contoh Terpandu: Merapikan Daftar Pelanggan

Cerita ilustrasi ini memperlihatkan urutan kerja ketika sebuah daftar sudah terlanjur berantakan. Dina menemukan tiga daftar pelanggan: spreadsheet miliknya, kontak di ponsel sales, dan tulisan tangan di buku pesanan.

### Langkah 1: tentukan sumbernya

Sebelum menggabungkan apa pun, Dina memutuskan bahwa spreadsheet akan menjadi daftar resmi. Dua sumber lain dipakai sebagai bahan pengisi, lalu tidak dipelihara lagi sebagai daftar tersendiri. Tanpa keputusan ini, hasil gabungan hanya menjadi daftar keempat.

### Langkah 2: cadangkan dan bekerja di salinan

Ketiga sumber disalin ke folder bertanggal yang hanya bisa dibuka Dina. Semua pekerjaan dilakukan di salinan. Kalau aturan gabung ternyata keliru, ia bisa mengulang dari awal.

### Langkah 3: tulis aturan sebelum menggabungkan

| Keadaan | Aturan |
|---|---|
| Nomor telepon sama, nama mirip | Kandidat gabung, diperiksa manusia |
| Nama sama, alamat berbeda | Jangan digabung sebelum dikonfirmasi |
| Data bertentangan | Pakai yang terbaru dikonfirmasi ke toko, catat tanggalnya |
| Kontak pribadi sales yang bukan pelanggan | Tidak dimasukkan |

Baris terakhir penting. Ponsel sales berisi keluarga dan teman, dan memindahkan semuanya ke daftar usaha adalah mengumpulkan data pribadi tanpa alasan. Minta sales memilih sendiri kontak toko.

### Langkah 4: periksa dan beri kode

Setiap toko yang sudah bersih mendapat kode pelanggan. Toko yang datanya meragukan diberi tanda "perlu konfirmasi" dan dikonfirmasi pada kunjungan antar berikutnya, sehingga tidak ada panggilan khusus yang menambah biaya.

### Langkah 5: tutup pintu lama

Ini langkah yang paling sering dilupakan. Formulir pesanan diubah agar sales memilih toko dari daftar resmi, dengan tombol "toko baru" yang masuk antrean periksa. Daftar lama di buku tidak dibuang, tetapi diberi catatan "arsip, tidak diperbarui". Setelah sebulan, Dina mengukur lagi: berapa duplikat baru muncul, dan lewat jalan mana.

### Mengukur sebelum dan sesudah

| Ukuran (ilustrasi) | Sebelum | Sesudah sebulan |
|---|---|---|
| Kelengkapan nomor telepon | 91% | 98% |
| Keunikan | 94% | 99,5% |
| Akurasi dari sampel 50 toko | 88% | 96% |

Angka sesudah hanya berarti bila sampelnya diambil acak lagi, bukan toko yang baru saja dikonfirmasi.

## 6.12 Akses untuk Otomasi, Dashboard, dan Perangkat Bersama

Aturan akses tidak hanya untuk manusia yang membuka spreadsheet. Tiga hal sering lolos.

### Otomasi dan sambungan

Sambungan dari bab 5 membawa hak akses sendiri. Catat di inventaris setiap sambungan: akun mana, data apa yang dibaca, data apa yang ditulis, dan siapa yang bisa mematikannya. Token dan kunci API diperlakukan seperti kata sandi: tidak ditempel di chat, tidak ditulis di dalam berkas yang dibagikan, diganti bila orang yang mengetahuinya keluar. Sambungan yang tidak dipakai lagi dihapus, bukan dibiarkan.

### Dashboard

Dashboard sering dianggap aman karena "cuma angka". Padahal tabel margin per pelanggan membocorkan hampir semua hal yang rahasia. Tentukan siapa melihat tingkat rinci dan siapa hanya ringkasan. Hindari tautan publik yang bisa dibuka siapa saja yang punya alamatnya. Perhatikan pula ekspor: orang yang hanya boleh melihat mungkin tetap bisa mengunduh seluruh isinya.

### Perangkat bersama di pabrik

Ponsel atau laptop yang dipakai bergantian menyulitkan akun pribadi. Pilihan yang masuk akal: perangkat bersama hanya untuk memasukkan catatan produksi dengan hak terbatas, tanpa akses ke harga, gaji, atau pelanggan, layar terkunci otomatis, dan setiap isian mencantumkan nama pengisi. Ini kompromi: jejaknya lebih lemah daripada akun pribadi, jadi haknya harus lebih kecil. Jauhkan perangkat dari panas dan bahan mudah terbakar mengikuti aturan keselamatan di OPS1 bab 8.

## 6.13 Data di Studio Kanvas

Studio Kanvas menyimpan data yang sebagian besar milik orang lain: akun dan materi klien, daftar pelanggan klien, rancangan yang belum terbit. Kewajibannya lebih besar, bukan lebih kecil, daripada data sendiri.

- **Pisahkan per klien.** Satu folder dan satu kelompok akses untuk tiap klien, sehingga orang yang mengerjakan klien A tidak otomatis melihat klien B.
- **Akun milik klien tetap milik klien.** Minta akses sebagai anggota atau mitra, bukan memegang kata sandi pemiliknya.
- **Sepakati di awal** apa yang boleh diakses, di mana disimpan, kapan dihapus, dan apa yang dilakukan saat insiden, termasuk batas waktu memberi tahu klien.
- **Saat proyek selesai,** serahkan, cabut akses, dan hapus salinan sesuai kesepakatan. Catat bahwa sudah dilakukan.
- **Model dan layanan AI.** Jangan memasukkan data klien ke layanan yang tidak mereka setujui. Tanyakan dulu, jangan berasumsi.

Kalau Studio Kanvas membantu Pelita Jaya, perlakuannya sama: keluarga tetap klien untuk urusan data. Raka tidak perlu melihat takaran untuk membangun formulir pesanan, dan sebaiknya memang tidak pernah melihatnya.

## 6.14 Kebijakan Satu Halaman dan Ritmenya

Semua keputusan di atas dikumpulkan menjadi satu lembar.

```
ATURAN DATA (ilustrasi)
1. Setiap kelompok data punya satu pemilik (lihat tabel peran).
2. Setiap orang memakai akun sendiri dengan verifikasi dua langkah.
3. Hak sesuai matriks. Perubahan hak disetujui pemilik data.
4. Takaran: disimpan terpisah, tidak dikirim lewat chat, surel, AI, atau otomasi.
5. Data pelanggan tidak disalin ke perangkat pribadi.
6. Cadangan pesanan harian; uji pulih tiap 3 bulan.
7. Orang keluar: akses dicabut hari itu juga.
8. Kejadian data dilaporkan segera kepada Dina. Pelapor tidak dihukum karena melapor.
```

### Ritme

| Kapan | Apa | Siapa | Lama |
|---|---|---|---|
| Mingguan | Duplikat, status pesanan, cadangan berjalan | Dina | 15 menit |
| Bulanan | Ambang kualitas | Dina | 45 menit |
| Triwulanan | Tinjauan akses dan uji pulih | Pemilik data | 2 jam |
| Tahunan | Perbarui aturan, inventaris, klasifikasi | Pak Hasan, Dina | 2 jam |

### Memperkenalkannya

Jelaskan alasan setiap aturan dengan cerita yang dikenal tim, bukan dengan istilah. "Supaya kalau ponsel hilang, pesanan tidak ikut hilang" lebih kuat daripada "kebijakan keamanan informasi". Pemimpin harus mengikuti aturan yang sama: kalau Pak Hasan meminta kata sandi Dina "sebentar saja", aturan akun pribadi selesai di hari itu. Bab 7 membahas adopsi dan resistensi.

### Pertanyaan yang sering muncul

**Kami cuma empat orang dan saling percaya. Perlu akun terpisah?** Perlu. Kepercayaan tidak menolong saat ponsel hilang atau ketika kamu ingin tahu siapa mengubah harga karena keliru, bukan karena niat buruk. Akun terpisah melindungi orang yang jujur dari tuduhan.

**Aplikasi kami berbayar. Bukankah datanya sudah dicadangkan?** Mungkin, untuk kerusakan di pihak pemasok. Cek apakah mereka bisa memulihkan data yang kamu hapus sendiri, berapa lama riwayat disimpan, dan apa yang terjadi bila pembayaran terlambat. Simpan juga ekspor berkala dalam format yang bisa dibuka tanpa aplikasi itu, misalnya CSV.

**Bagaimana membuang perangkat lama?** Menghapus file biasa belum tentu menghilangkan isinya. Pastikan cadangan sudah dipulihkan di perangkat baru, keluarkan akun, lalu gunakan reset pabrik atau penghapusan aman sesuai jenis perangkat. Lembar kertas berisi data rahasia dihancurkan, bukan dipakai sebagai alas cetakan.

**Siapa yang memegang kata sandi induk kalau Dina berhalangan?** Tunjuk satu orang pengganti, biasanya Pak Hasan. Pengelola kata sandi sering menyediakan akses darurat dengan masa tunggu; cek fitur yang tersedia. Alternatif sederhana adalah kode pemulihan dalam amplop tersegel, dengan catatan kapan dibuka. Uji sekali bahwa pengganti benar-benar bisa masuk.

**Harus mulai dari mana kalau semuanya belum ada?** Tiga hal dalam minggu pertama: verifikasi dua langkah pada surel utama, satu cadangan data pesanan yang sudah diuji pulih, dan pencabutan akses orang yang sudah tidak bekerja. Inventaris dan matriks menyusul.

## 6.15 Studi Kasus

### Kasus 1: Bekas Sales yang Masih Melihat Pesanan

Seorang sales Pelita Jaya (fiktif) berhenti pada bulan Maret. Pada Mei ia masih tercantum di folder pesanan bersama dan di grup chat. Tidak ada bukti ia menyalahgunakannya, tetapi Dina baru tahu setelah melihat daftar akses untuk pertama kali.

Penyebabnya: tidak ada daftar periksa keluar, dan folder dibagikan lewat tautan yang bisa dibuka siapa pun yang punya alamatnya. Perbaikan: akses per akun, bukan tautan terbuka; daftar periksa keluar; tinjauan triwulanan. Pelajaran: kamu tidak akan tahu ada kelebihan akses kalau tidak pernah melihat daftarnya.

### Kasus 2: Dua Daftar Harga

Harga lilin naik pada awal bulan. Pak Hasan memperbarui bukunya, Dina memperbarui spreadsheet, tetapi salinan daftar harga lama masih ada di ponsel sales. Tiga toko ditagih dengan harga lama dan dua dengan harga baru, dan toko yang membayar harga baru merasa diperlakukan tidak adil.

Penyebabnya bukan kecerobohan sales, melainkan salinan. Perbaikan: satu daftar harga sumber, sales membukanya dengan akses baca lewat akun masing-masing, tanggal berlaku tercetak di atasnya, dan kesalahan yang sudah terjadi diselesaikan secara terbuka dengan toko. Pelajaran: setiap salinan yang dibuat sendiri adalah sumber kebenaran baru.

### Kasus 3: Cadangan yang Tidak Ada Isinya

Studio Kanvas mengatur cadangan otomatis untuk folder proyek. Setahun kemudian sebuah proyek terhapus, dan cadangan ternyata hanya berisi folder lama: folder proyek baru dibuat di lokasi yang tidak termasuk dalam daftar cadangan. Proyek dipulihkan sebagian dari lampiran surel klien.

Perbaikan: semua proyek disimpan di bawah satu folder induk yang dicadangkan; laporan cadangan menampilkan jumlah file dan diperiksa; uji pulih triwulanan memakai proyek terbaru. Pelajaran: "cadangan berhasil" hanya berarti yang diminta disalin berhasil disalin.

## 6.16 Kesalahan Umum

- **Akun bersama.** Tidak ada jejak, dan pencabutan jadi repot.
- **Tidak mencabut akses lama.** Hak menumpuk seiring waktu.
- **Semua orang admin.** Praktis sampai seseorang menghapus sesuatu.
- **Menganggap sinkronisasi sebagai cadangan.** Kesalahan ikut tersinkron.
- **Tidak pernah menguji pemulihan.** Cadangan belum terbukti.
- **Cadangan di tempat yang sama.** Kebakaran atau pencurian mengambil keduanya.
- **Membersihkan tanpa memperbaiki penyebab.** Data kotor kembali.
- **Menyimpan semuanya selamanya.** Lebih banyak yang harus dijaga dan lebih banyak yang bisa bocor.
- **Mengamankan takaran sampai hilang.** Rahasia yang hanya di satu kepala adalah risiko usaha.
- **Menganggap alat sudah beres.** Tata kelola adalah kebiasaan, bukan pengaturan sekali.

## Rangkuman

Tata kelola data menjawab siapa bertanggung jawab, siapa boleh apa, bagaimana tahu data benar, dan apa yang terjadi bila hilang atau bocor. Mulai dari inventaris dan empat tingkat kerahasiaan. Tetapkan satu pemilik per kelompok data. Beri hak minimum lewat matriks akses, akun pribadi, verifikasi dua langkah, dan daur hidup akses yang tertib. Takaran dijaga terpisah, di bawah keputusan pemiliknya, dengan salinan darurat agar tidak hilang.

Kualitas diukur per dimensi dengan ambang sesuai pemakaian, dan diperbaiki di sumbernya. Cadangan dirancang dari RPO dan RTO, dipisahkan dari aslinya, dan baru dipercaya setelah diuji pulih. Siapkan kartu insiden, hargai pelapor, dan jalankan semuanya dengan ritme ringan yang bisa bertahan.

## Glosarium

- **Tata kelola data**: keputusan dan kebiasaan tentang tanggung jawab, akses, mutu, dan perlindungan data.
- **Klasifikasi data**: pengelompokan menurut tingkat kerahasiaan.
- **Pemilik data**: orang yang memutuskan akses dan arti data.
- **Penjaga data (steward)**: orang yang merawat data sehari-hari.
- **Hak minimum**: hak sebatas yang diperlukan pekerjaan.
- **Matriks akses**: tabel hak tiap orang atas tiap data.
- **Verifikasi dua langkah**: pemeriksaan tambahan selain kata sandi.
- **Kualitas data**: kecukupan data untuk keputusan yang memakainya.
- **Cadangan**: salinan terpisah untuk memulihkan data.
- **Inkremental**: cadangan perubahan sejak cadangan terakhir.
- **Diferensial**: cadangan perubahan sejak cadangan penuh terakhir.
- **RPO**: batas kehilangan data yang dapat diterima, dalam waktu.
- **RTO**: batas waktu pemulihan yang dapat diterima.
- **Ransomware**: program yang mengunci data lalu meminta tebusan.
- **Retensi**: lama data atau cadangan disimpan.

## Soal Latihan

### A. Konsep

1. Mengapa setiap kelompok data sebaiknya punya tepat satu pemilik? Apa bedanya dengan penjaga data?
2. Jelaskan prinsip hak minimum dengan contoh yang tidak menyiratkan bahwa karyawan tidak jujur.
3. Mengapa sinkronisasi ke awan bukan cadangan?
4. Bedakan RPO dan RTO, dengan contoh untuk daftar pesanan.
5. Apa dua risiko berlawanan pada takaran rahasia, dan bagaimana menyeimbangkannya?

### B. Hitungan dan Penerapan

6. Daftar 500 pelanggan memiliki 45 baris tanpa alamat dan 20 duplikat. Dari sampel 60 toko, 51 datanya benar. Hitung kelengkapan alamat, keunikan, dan perkiraan akurasi, lalu sebutkan satu keterbatasan angka akurasi itu.
7. Data 6 GB, berubah 0,3 GB per hari. Jadwal: penuh tiap Minggu, inkremental enam hari lain. Hitung ruang per minggu, ruang untuk retensi 4 minggu, dan banyak file yang diperlukan untuk memulihkan keadaan hari Jumat.
8. Cadangan harian pukul 20.00. Kerusakan terjadi Kamis pukul 11.00, pesanan rata-rata 8 per hari kerja (09.00 sampai 17.00, tersebar merata). Berapa jam data hilang dan kira-kira berapa pesanan harus direkonstruksi? Lalu hitung waktu unduh 6 GB pada 20 Mbps.
9. Susun matriks akses untuk usaha dengan pemilik, admin penjualan, dua sales, dan konsultan luar, untuk data: pesanan, pelanggan, harga beli, gaji. Beri alasan untuk tiga sel yang paling ketat.
10. Kesalahan alamat terjadi pada 4% dari 250 pengiriman per bulan, biaya Rp50.000 per kesalahan. Pemeriksaan bulanan memakan 4 jam bernilai Rp30.000 per jam dan diperkirakan menurunkan kesalahan menjadi 1,5%. Hitung penghematan bersih, dan pada tingkat kesalahan berapa pemeriksaan itu impas.

### C. Kasus

11. Pak Hasan berkata, "Takaran itu urusan saya, tidak perlu ditulis." Dina khawatir karena ayahnya pernah sakit seminggu dan produksi warna terhenti. Rancang percakapan dan usulan bertahap yang menghormati keputusan Pak Hasan, termasuk penyimpanan dan aturan membuka.
12. Studio Kanvas mengelola akun iklan dan data pelanggan seorang klien. Seorang desainer lepas keluar mendadak, dan ternyata kata sandi akun dibagi lewat grup chat. Susun tindakan hari itu, minggu itu, dan perbaikan tetapnya.

## Tugas Lapangan: Aturan Data Satu Halaman

Kerjakan pada satu usaha. Minta izin pemilik data sebelum memeriksa apa pun, dan jangan menyalin data sensitif ke dokumen tugasmu.

1. Buat inventaris minimal delapan jenis data dengan tingkat kerahasiaan.
2. Tentukan pemilik dan penjaga tiap kelompok.
3. Buat matriks akses, lalu periksa hak yang benar-benar ada di sistem. Catat selisihnya.
4. Ukur dua dimensi kualitas pada satu daftar, dan tetapkan ambang.
5. Tentukan RPO dan RTO untuk tiga data penting, periksa apakah cadangan sekarang memenuhinya.
6. Lakukan satu uji pemulihan ke folder terpisah dan catat hasilnya.
7. Tulis aturan data satu halaman dan kartu insiden.

Hasil: tiga sampai empat halaman. Tulis takaran hanya sebagai "takaran", tanpa isinya.

## Bacaan Lanjutan

- DAMA International, *DAMA-DMBOK: Data Management Body of Knowledge*. Rujukan luas tentang tata kelola dan manajemen data; pakai sebagai kamus, bukan dibaca habis.
- Thomas C. Redman, *Data Driven*. Mengapa mutu data adalah urusan manajemen.
- Bruce Schneier, *Secrets and Lies*. Cara berpikir tentang keamanan sebagai proses.
- Martin Kleppmann, *Designing Data-Intensive Applications*. Untuk Studio Kanvas yang ingin memahami replikasi dan ketahanan data.
