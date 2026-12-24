# Bab 7. Organisasi Ramping dan AI: Pembagian Kerja Baru

> HRO3 Desain Organisasi, bab 7. Bab-bab sebelumnya menata struktur, hak keputusan, koordinasi, rentang kendali, dan serah terima. Bab ini bertanya apa yang terjadi pada semua itu ketika sebagian pekerjaan bisa dibantu alat, termasuk AI, dan ketika kamu ingin tetap kecil. Cara mendelegasikan sudah ada di C09 bab 4, kemampuan yang perlu dibangun ada di AIM4 bab 7, dan pemilihan alat otomasi ada di OPS4 serta TEC4. Di sini fokusnya pembagian kerja. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi. Kemampuan, harga, dan ketentuan alat AI berubah cepat, jadi cek yang terbaru sebelum memutuskan.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan organisasi yang ramping dari organisasi yang sekadar kekurangan orang.
2. Mengurai peran menjadi tugas, lalu memutuskan tugas mana yang dihentikan, dikerjakan orang, dibantu alat, atau dijalankan otomatis.
3. Menilai kelayakan sebuah tugas untuk dibantu AI berdasarkan risiko dan kemudahan memeriksa hasilnya.
4. Menghitung jam yang benar-benar bebas setelah waktu menyiapkan, memeriksa, dan memperbaiki diperhitungkan.
5. Menetapkan pemilik manusia untuk setiap hasil, termasuk hasil yang dibuat dengan bantuan alat.
6. Mengenali akibat pembagian kerja baru pada rentang kendali, lapisan, jalur belajar, dan ketahanan tim.
7. Merancang percobaan kecil sebelum mengubah peran secara tetap.

## Cara Belajar Bab Ini

Siapkan sembilan jam: empat jam membaca dan menghitung ulang contoh, dua jam soal latihan, tiga jam untuk tugas lapangan. Sebelum membaca, catat selama tiga hari apa saja yang kamu kerjakan, dalam potongan sekitar setengah jam. Catatan kasar ini akan jauh lebih berguna daripada ingatanmu, karena orang cenderung mengingat pekerjaan yang menarik dan melupakan pekerjaan yang berulang.

Kamu terbiasa mendelegasikan. Itu modal, tetapi juga jebakan di bab ini. Mendelegasikan kepada alat terasa gratis karena alat tidak mengeluh dan tidak bertanya balik. Padahal hasilnya tetap harus dipikirkan, diperiksa, dan dipertanggungjawabkan oleh seseorang. Orang itu sering kali kamu sendiri.

## 7.1 Ramping Bukan Berarti Kurus

Organisasi **ramping** menghasilkan nilai dengan sesedikit mungkin lapisan, antrean, dan pekerjaan ulang, sambil tetap mampu menyerap gangguan. Organisasi yang **kurus** juga punya sedikit orang, tetapi setiap gangguan kecil langsung membuatnya macet. Jumlah orang keduanya bisa sama persis. Bedanya ada pada rancangan.

Tanda organisasi ramping:

- Sebagian besar pekerjaan punya satu pemilik yang jelas.
- Keputusan rutin diambil di dekat tempat informasinya berada.
- Ada cadangan untuk peran yang tidak boleh berhenti.
- Ada sisa waktu untuk memperbaiki cara kerja.

Tanda organisasi yang hanya kurus:

- Satu orang sakit dan pesanan tertunda.
- Perbaikan selalu dijadwalkan "nanti kalau sepi".
- Pemimpin menjadi tempat semua pertanyaan.
- Kesalahan ditemukan oleh pelanggan, bukan oleh tim.

Dengan lapisan yang sedikit, Studio Kanvas tampak ramping. Raka memutuskan prioritas dan memegang rilis, Bayu mengembangkan, Sinta mendesain dan membuat konten. Tetapi kalau hanya Raka yang tahu cara merilis, satu minggu Raka tidak ada berarti tidak ada rilis. Itu kurus.

### Godaan "cukup pakai AI"

Ketika pekerjaan menumpuk, ada dua jawaban yang menggoda: tambah orang, atau tambah alat. Keduanya melompati pertanyaan yang lebih murah: apakah pekerjaan ini perlu ada? Laporan yang tidak dibaca tidak menjadi berguna karena dibuat dalam dua menit. Rapat yang tidak menghasilkan keputusan tidak membaik karena notulennya otomatis.

Urutan yang aman sama dengan urutan otomatisasi di lantai produksi pada OPS4 bab 3: sederhanakan, standarkan, baru otomatiskan. Bedanya, pada pekerjaan kantor alatnya sangat mudah dicoba, sehingga orang sering mulai dari ujung yang salah.

## 7.2 Mengurai Peran Menjadi Tugas

Desain organisasi biasanya berbicara tentang peran: admin, pengembang, desainer. Alat tidak menggantikan peran. Alat membantu atau menjalankan **tugas**, yaitu potongan kerja yang punya masukan, keluaran, dan ukuran selesai. Satu peran berisi puluhan tugas dengan sifat yang sangat berbeda.

Ambil peran Dina di Pelita Jaya, yang mengurus administrasi. Kalau ditanya "bisakah AI mengerjakan pekerjaan admin?", jawabannya kabur. Kalau diurai, pertanyaannya menjadi tajam (angka ilustrasi):

| Tugas | Jam per minggu | Masukan | Keluaran | Kalau salah |
| --- | --- | --- | --- | --- |
| Menyalin pesanan dari chat ke buku | 5 | Pesan pelanggan | Daftar pesanan | Barang atau jumlah keliru |
| Membuat faktur | 2 | Daftar pesanan | Faktur | Tagihan salah |
| Menjawab pertanyaan pelanggan | 7 | Chat masuk | Balasan | Janji yang tidak bisa dipenuhi |
| Merekap stok bahan | 2 | Hitungan gudang | Lembar stok | Bahan habis mendadak |
| Menagih yang terlambat | 2 | Daftar piutang | Pesan tagihan | Hubungan rusak |
| Laporan mingguan untuk Pak Hasan | 2 | Semua di atas | Satu halaman | Keputusan keliru |

Totalnya 20 jam. Perhatikan kolom terakhir. Kolom itu lebih menentukan pembagian kerja daripada kolom jam.

### Cara mengumpulkan daftar tugas

1. Minta tiap orang mencatat tiga sampai lima hari kerja, termasuk gangguan.
2. Gabungkan catatan yang mirip menjadi tugas dengan kata kerja di depan: menyalin, memeriksa, memutuskan.
3. Tandai frekuensi dan lama sekali kerja, bukan hanya total.
4. Tulis akibat kesalahan dengan kalimat biasa.
5. Tanyakan pelaku: bagian mana yang butuh pengetahuan yang tidak tertulis?

Langkah kelima penting. Di Pelita Jaya, takaran warna dipegang Pak Hasan. Tugas "mencampur warna" tampak seperti mengikuti resep, padahal mungkin ada penyesuaian dengan mata yang belum pernah dituliskan. Kamu tidak akan menemukan hal itu dari daftar tugas yang disusun di belakang meja.

Catatan ini dipakai untuk merancang pekerjaan, bukan mengawasi orang. Katakan itu di awal dan tepati. Kalau karyawan menduga catatan akan dipakai untuk memotong jam mereka, catatannya akan berisi apa yang aman untuk ditulis.

## 7.3 Empat Keranjang Pembagian Kerja

Setiap tugas masuk ke salah satu dari empat keranjang.

| Keranjang | Arti | Siapa memegang hasil |
| --- | --- | --- |
| Hentikan | Tugas tidak perlu ada | Tidak ada, setelah disepakati |
| Orang | Dikerjakan manusia sepenuhnya | Pelaku atau pemilik tugas |
| Orang dengan alat | Alat membuat draf atau saran, orang memeriksa dan memutuskan | Pemeriksa |
| Otomatis | Sistem menjalankan menurut aturan, orang menangani pengecualian | Pemilik aturan |

### Keranjang hentikan

Tanyakan: siapa yang memakai keluaran ini, dan apa yang terjadi kalau tidak dibuat selama dua minggu? Kalau tidak ada yang menjawab, hentikan sementara dan lihat. Untuk tugas yang menyangkut kewajiban hukum, pajak, atau keselamatan, jangan coba-coba berhenti dulu. Periksa kewajibannya, cek yang terbaru.

### Keranjang orang

Pekerjaan tetap di tangan orang bila salah satu hal ini berlaku: menyangkut hubungan yang sensitif, membutuhkan penilaian yang belum bisa dijelaskan, berakibat berat dan sulit dibatalkan, atau menyentuh benda fisik tanpa alat yang layak. Menyelesaikan keluhan pelanggan besar, memutuskan memberhentikan kerja sama pemasok, dan mengajari karyawan baru menuang lilin panas termasuk di sini.

### Keranjang orang dengan alat

Ini keranjang terbesar untuk pekerjaan berbasis teks, data, dan kode. Alat membuat draf balasan, ringkasan, kerangka konten, saran kode, atau daftar uji. Orang memeriksa terhadap sumber yang ia tahu benar, lalu memutuskan. Kata kuncinya "memeriksa", bukan "melihat sekilas".

### Keranjang otomatis

Cocok untuk tugas dengan aturan yang bisa ditulis lengkap: menyalin data dari formulir ke lembar, mengirim pengingat pada tanggal tertentu, menjalankan uji sebelum rilis. Sebagian besar kebutuhan ini tidak memerlukan AI sama sekali. Rumus spreadsheet, formulir, dan alur otomasi sederhana (TEC4 bab 5) sering lebih murah, lebih bisa ditebak, dan lebih mudah diperbaiki.

Pedoman praktisnya: kalau aturannya bisa ditulis, pakai aturan. Simpan alat AI untuk masukan yang bentuknya berubah-ubah, seperti pesan bebas dari pelanggan, lalu periksa hasilnya.

### Contoh pembagian untuk tugas Dina

| Tugas | Keranjang | Alasan |
| --- | --- | --- |
| Menyalin pesanan | Otomatis sebagian | Formulir pesanan menghapus penyalinan; pesan bebas tetap diperiksa orang |
| Membuat faktur | Otomatis | Aturan jelas, sumbernya daftar pesanan |
| Menjawab pelanggan | Orang dengan alat | Draf untuk pertanyaan umum; janji tanggal dan harga diputuskan orang |
| Rekap stok | Orang | Sumbernya hitungan fisik; lembar menjumlahkan |
| Menagih | Orang dengan alat | Pengingat bisa terjadwal; percakapan sulit oleh orang |
| Laporan mingguan | Hentikan sebagian | Ganti satu halaman panjang dengan lima angka yang dibaca |

Perhatikan bahwa satu tugas bisa pecah ke dua keranjang. Itu normal dan biasanya tanda bahwa uraiannya sudah cukup halus.

## 7.4 Menilai Kelayakan Tugas untuk Dibantu AI

Model AI generatif bisa menghasilkan teks yang meyakinkan tetapi salah, termasuk angka, nama, dan rujukan yang tidak ada. Jangan menilai kelayakan dari seberapa mengesankan demonya. Nilai dari dua pertanyaan.

1. Seberapa berat akibatnya bila keluaran salah dan lolos?
2. Seberapa mudah dan murah kesalahan itu ditemukan sebelum berdampak?

| | Mudah diperiksa | Sulit diperiksa |
| --- | --- | --- |
| Akibat ringan | Pakai, periksa cuplikan | Pakai hati-hati, batasi penggunaan |
| Akibat berat | Pakai dengan pemeriksaan penuh | Jangan serahkan; orang mengerjakan |

"Mudah diperiksa" artinya pemeriksa punya pembanding. Draf faktur bisa dibandingkan dengan daftar pesanan. Ringkasan rapat bisa dibandingkan dengan ingatan peserta dan keputusan yang dicatat. Sebaliknya, saran "harga jual optimal" dari alat sulit diperiksa karena tidak ada kunci jawabannya.

Perhatikan juga kemampuan pemeriksa. Kode yang disarankan alat mudah diperiksa oleh Bayu dan sangat sulit diperiksa oleh orang yang tidak bisa membaca kode. Tugas yang sama berpindah kotak tergantung siapa yang duduk di kursi pemeriksa.

### Daftar pertanyaan sebelum memakai

- Apakah masukan berisi data pribadi, rahasia klien, atau rahasia usaha?
- Apakah ketentuan alat mengizinkan pemakaian ini, dan bagaimana data disimpan? Cek yang terbaru.
- Apakah klien perlu tahu atau sudah membatasi pemakaian alat di kontrak?
- Siapa memeriksa, dengan pembanding apa?
- Apa yang dilakukan bila alat tidak tersedia seharian?

Kalau pertanyaan terakhir tidak punya jawaban, kamu baru saja membuat ketergantungan baru.

### Contoh penilaian

| Tugas di Studio Kanvas | Akibat | Pemeriksaan | Putusan |
| --- | --- | --- | --- |
| Draf catatan rilis | Ringan | Mudah, bandingkan daftar perubahan | Pakai, Raka periksa |
| Saran kasus uji | Ringan sampai berat | Sedang | Pakai sebagai tambahan, bukan pengganti daftar uji inti |
| Kode autentikasi dari alat | Berat | Sulit bila tak teliti | Orang menulis atau meninjau baris demi baris, tambah uji |
| Konten media berisi klaim fakta | Berat bagi reputasi | Bisa, tetapi perlu sumber | Setiap klaim diverifikasi ke sumber asli |
| Balasan klien soal lingkup dan biaya | Berat | Mudah dibaca, mudah lolos | Raka menulis keputusan; alat hanya merapikan bahasa |

## 7.5 Menghitung Jam yang Benar-benar Bebas

Kesalahan hitung paling umum: "dulu dua jam, sekarang alat membuatnya dalam satu menit, jadi hemat hampir dua jam". Yang benar:

```
Waktu baru per unit = menyiapkan + memeriksa + (peluang perlu perbaikan x waktu perbaikan)
Hemat per unit      = waktu lama - waktu baru
```

Studio Kanvas membuat lima draf konten per minggu. Cara lama butuh 2 jam per draf, jadi 10 jam. Dengan alat (angka ilustrasi): menyiapkan arahan 0,25 jam, memeriksa 0,5 jam, dan 30 persen draf perlu perbaikan 1 jam.

```
Waktu baru per draf = 0,25 + 0,50 + 0,30 x 1,00 = 1,05 jam
Per minggu          = 5 x 1,05 = 5,25 jam
Hemat kotor         = 10 - 5,25 = 4,75 jam
```

Lalu ada biaya yang tidak melekat pada satu draf. Menyusun contoh, pedoman gaya, dan alur kerja butuh 12 jam sekali. Merawatnya butuh 1 jam per minggu.

```
Hemat bersih per minggu = 4,75 - 1 = 3,75 jam
Balik modal jam         = 12 / 3,75 = 3,2 minggu
```

Masih menguntungkan, tetapi hematnya 3,75 jam, bukan 10. Kalau kamu merencanakan berdasarkan 10, kamu akan menjanjikan pekerjaan kepada klien dengan jam yang tidak pernah ada.

### Berapa tingkat perbaikan yang membuat alat tidak berguna

Misalkan yang gagal harus dikerjakan ulang penuh dengan cara lama, 2 jam. Titik impas terjadi saat waktu baru sama dengan waktu lama (biaya perawatan belum dihitung):

```
2 = 0,75 + p x 2
p = 0,625
```

Bila lebih dari 62,5 persen draf harus diulang, alat menambah pekerjaan. Dengan perawatan 1 jam per minggu, atau 0,2 jam per draf, batasnya turun menjadi (2 - 0,75 - 0,2) / 2 = 52,5 persen. Angka batas ini berguna sebagai tanda berhenti dalam percobaan.

### Jam bebas tidak sama dengan uang

3,75 jam yang tersebar dalam potongan 15 menit sulit menjadi apa-apa. Jam bebas baru bernilai bila diberi tujuan sebelum muncul: menambah proyek yang memang ada permintaannya, melatih cadangan peran, melunasi utang teknis (TEC3 bab 4), atau mengurangi lembur. Biaya gaji juga tidak turun hanya karena jam bebas. Jangan menulis penghematan jam sebagai penghematan rupiah kecuali memang ada pengeluaran yang hilang, misalnya pekerjaan lepas yang tidak jadi dibeli.

### Antrean yang pindah tempat

Alat mempercepat pembuatan. Pemeriksaan tetap secepat manusia. Akibatnya antrean berpindah ke pemeriksa. Misalkan Sinta kini membuat 12 draf per minggu, bukan 5, dan semuanya harus disetujui Raka, 0,5 jam per draf, sementara Raka hanya punya 4 jam untuk itu.

```
Kebutuhan periksa = 12 x 0,5 = 6 jam
Kapasitas periksa = 4 jam, yaitu 8 draf
Tambahan antrean  = 12 - 8 = 4 draf per minggu
```

Setelah sebulan ada sekitar 16 draf menunggu. Pilihannya: batasi jumlah draf sesuai kapasitas periksa, bagi hak setuju (bab 3) dengan kriteria tertulis, atau turunkan risiko sehingga cukup diperiksa cuplikan. Pilihan yang tidak boleh adalah diam-diam berhenti memeriksa.

Ini gagasan bottleneck yang kamu temui di OPS: mempercepat tahap yang bukan penyempit hanya menambah tumpukan di depan penyempit.

## 7.6 Pemilik Hasil Tetap Manusia

Alat tidak bisa menanggung akibat. Ia tidak meminta maaf kepada klien, tidak mengganti barang, dan tidak belajar dari rasa malu. Karena itu setiap keluaran yang dipakai keluar harus punya **pemilik hasil** berupa orang bernama.

Dalam matriks RACI dari bab 3, alat tidak pernah menjadi A (akuntabel). Banyak tim juga tidak menuliskannya sebagai R, melainkan mencatatnya di kolom keterangan sebagai cara kerja. Yang penting: A tetap satu orang.

Tiga peran manusia yang sering muncul setelah alat masuk:

| Peran | Tugas | Contoh |
| --- | --- | --- |
| Pemilik hasil | Memutuskan boleh dipakai atau tidak | Raka untuk rilis |
| Pemeriksa | Membandingkan keluaran dengan sumber dan kriteria | Bayu meninjau kode |
| Pemelihara alur | Menjaga arahan, contoh, akses, dan cadangan cara manual | Sinta untuk alur konten |

Di tim tiga orang, ketiganya adalah topi, bukan jabatan. Satu orang boleh memakai dua topi. Hati-hati bila pembuat dan pemeriksa adalah orang yang sama untuk hal berisiko tinggi: orang cenderung membaca apa yang ia maksudkan, bukan apa yang tertulis.

### Kriteria periksa tertulis

"Tolong dicek" tidak cukup. Tulis kriteria pendek per jenis keluaran. Contoh untuk balasan pelanggan Pelita Jaya:

- Nama produk, warna, dan jumlah sama dengan pesanan.
- Harga diambil dari daftar harga yang berlaku.
- Tanggal kirim sudah dikonfirmasi ke produksi.
- Tidak ada janji atau klaim yang tidak pernah diputuskan usaha.

Kriteria seperti ini juga membuat pemeriksaan bisa dipindahkan ke orang lain.

### Bias percaya otomatis

Setelah dua puluh keluaran benar berturut-turut, pemeriksa cenderung berhenti membaca. Gejala ini dikenal sebagai **bias otomasi**. Penangkalnya: kriteria centang untuk bagian berisiko, pemeriksaan cuplikan yang dijadwalkan dengan catatan temuan, dan budaya yang menghargai orang yang menemukan kesalahan. Jangan menghukum pemeriksa yang memperlambat karena teliti.

## 7.7 Akibat pada Bentuk Organisasi

### Rentang kendali dan lapisan

Bab 5 menjelaskan bahwa lapisan ditambah ketika seorang pemimpin tidak sanggup lagi mendukung dan memutuskan untuk orang-orangnya. Alat yang merapikan laporan dan status bisa mengurangi sebagian beban koordinasi. Namun coaching, konflik, dan keputusan sulit tidak berkurang. Jangan melebarkan rentang kendali hanya karena laporan kini otomatis. Ukur dari antrean keputusan dan mutu dukungan, bukan dari rapinya dasbor.

### Generalis dengan batas

Alat membantu orang bekerja di luar keahlian utamanya: desainer membuat skrip kecil, pengembang menulis draf konten. Ini memperlebar peran dan cocok untuk tim kecil. Batasnya adalah kemampuan memeriksa. Orang boleh membuat draf di luar bidangnya, tetapi persetujuan untuk hal berisiko tetap pada orang yang sanggup menilai.

Contoh aturan Studio Kanvas: Sinta boleh mengubah teks dan tata letak halaman dengan bantuan alat, tetapi perubahan yang menyentuh data pengguna atau pembayaran ditinjau Bayu sebelum Raka merilis.

### Jalur belajar pemula

Tugas sederhana yang dulu dikerjakan pemula, seperti draf pertama, pengecekan data, atau perbaikan bug kecil, adalah tugas yang paling mudah diberikan ke alat. Padahal dari sanalah orang belajar menilai. Kalau semua tugas itu hilang, lima tahun lagi kamu tidak punya pemeriksa yang berpengalaman.

Rancang jalurnya dengan sengaja:

- Sebagian tugas dasar tetap dikerjakan tangan sebagai latihan, dengan tujuan belajar yang disebut jelas.
- Pemula memeriksa keluaran alat lalu dibandingkan dengan pemeriksaan senior.
- Pemula diminta menjelaskan mengapa sebuah saran diterima atau ditolak.

Di Pelita Jaya, jalur yang sama berlaku tanpa AI: bila kelak takaran dibantu timbangan otomatis, karyawan tetap perlu tahu seperti apa warna yang benar.

### Antar tim dan serah terima

Alat bisa membuat serah terima (bab 6) lebih rapi, misalnya dengan mengubah catatan bebas menjadi formulir. Tetapi ia juga bisa menyembunyikan lubang: ringkasan yang mulus bisa menghilangkan satu syarat penting dari klien. Untuk serah terima berisiko, penerima membaca sumbernya, bukan hanya ringkasan.

## 7.8 Data, Privasi, dan Kejujuran

Pembagian kerja baru sering berarti data mengalir ke tempat baru. Ini keputusan desain, bukan urusan teknis belakangan.

Buat tiga golongan data:

| Golongan | Contoh | Aturan kerja |
| --- | --- | --- |
| Terbuka | Deskripsi produk yang sudah diumumkan | Boleh dipakai di alat yang disetujui |
| Terbatas | Data pelanggan, angka keuangan, kode klien | Hanya di alat yang ketentuannya sudah diperiksa, seperlunya |
| Rahasia | Takaran warna, kata sandi, kunci akses | Tidak dimasukkan ke alat luar |

Takaran warna Pelita Jaya adalah contoh jelas. Mendokumentasikannya penting agar usaha tidak bergantung pada satu kepala (HRO1 bab 8), tetapi dokumennya disimpan dengan akses terbatas, bukan ditempel ke obrolan dengan alat luar untuk "dirapikan".

Untuk data pribadi, ada peraturan perlindungan data yang perlu kamu periksa versi terbarunya, dan bila ragu tanyakan ahli (lihat juga C11). Untuk klien, baca kontrak: sebagian melarang atau mensyaratkan izin untuk memproses materi mereka dengan layanan pihak ketiga.

Kejujuran juga bagian rancangan. Jangan membuat pelanggan mengira mereka berbicara dengan orang padahal balasan dikirim otomatis. Sediakan jalan yang mudah untuk sampai ke manusia. Jangan menjual jam kerja manusia yang tidak pernah dikerjakan. Kalau kontrak klien menagih per jam, tagih jam yang nyata; kalau alat membuatmu lebih cepat, pertimbangkan model harga berbasis hasil dan bicarakan terbuka.

## 7.9 Ketahanan Tim Ramping

Tim kecil yang dibantu alat punya dua jenis titik tunggal: orang dan alat. Periksa keduanya dengan matriks cakupan.

| Tugas kritis | Raka | Bayu | Sinta | Cara manual bila alat mati |
| --- | --- | --- | --- | --- |
| Rilis | mandiri | bisa dibantu | belum | Daftar periksa rilis |
| Perbaikan produksi | belum | mandiri | belum | Tidak ada cadangan |
| Konten mingguan | belum | belum | mandiri | Draf manual, jumlah dikurangi |
| Tagihan klien | mandiri | belum | belum | Lembar faktur |

Tiga baris langsung terlihat rapuh. Perbaikan produksi hanya bisa dikerjakan Bayu, konten hanya Sinta, dan tagihan hanya Raka. Konten dan tagihan masih punya cara manual, tetapi tetap tidak ada orang kedua. Alat yang membantu Bayu menulis kode tidak menambah cadangan sama sekali. Cadangan baru ada ketika orang kedua pernah mengerjakannya sendiri.

### Sisakan kelonggaran

Misalkan kapasitas fokus tim 90 jam per minggu dan pekerjaan rutin 84 jam. Pemakaian kapasitasnya 93 persen. Alat memangkas 14 jam bersih, sehingga pekerjaan menjadi 70 jam atau 78 persen. Godaannya mengisi kembali sampai 93 persen. Padahal jika satu orang dengan 30 jam tidak ada, kapasitas tinggal 60 jam, masih kurang 10 jam bahkan sebelum ada gangguan lain.

Kelonggaran bukan kemalasan. Ia ruang untuk sakit, klien yang berubah pikiran, alat yang berubah perilaku setelah pembaruan, dan perbaikan cara kerja. Tentukan sejak awal berapa bagian jam bebas yang disisakan.

### Pemeriksaan ulang berkala

Alat berubah, harga berubah, ketentuan berubah. Setiap kuartal, pemelihara alur memeriksa: apakah hasilnya masih sebaik saat diuji, apakah ketentuan data masih sama, apakah biayanya masih layak, dan apakah cara manual masih bisa dijalankan. Simpan beberapa contoh masukan dengan jawaban yang benar sebagai soal ujian ulang.

## 7.10 Mencoba Dulu, Mengubah Peran Kemudian

Jangan menulis ulang deskripsi peran berdasarkan demo. Jalankan percobaan kecil. Cara merancang eksperimen ada di AIM4 bab 5; di sini yang diuji adalah pembagian kerja.

1. Pilih satu tugas berfrekuensi tinggi dan berakibat ringan.
2. Ukur dua minggu cara lama: waktu per unit, jumlah kesalahan, antrean.
3. Tulis pembagian baru: siapa menyiapkan, siapa memeriksa, siapa memiliki hasil, data apa yang boleh.
4. Tetapkan ambang berhasil dan ambang berhenti sebelum mulai.
5. Jalankan empat minggu, catat waktu periksa dan perbaikan dengan jujur.
6. Putuskan: teruskan, ubah, atau hentikan. Baru setelah itu perbarui peran.

Contoh kartu percobaan Pelita Jaya (angka ilustrasi):

| Butir | Isi |
| --- | --- |
| Tugas | Draf balasan pertanyaan umum pelanggan |
| Kondisi awal | 40 balasan per minggu, rata-rata 6 menit |
| Pembagian baru | Alat menyusun draf, Dina memeriksa dan mengirim |
| Berhasil bila | Total waktu turun setidaknya sepertiga tanpa kesalahan harga atau tanggal |
| Berhenti bila | Ada satu janji salah terkirim, atau draf yang ditulis ulang lebih dari separuh |
| Data | Tanpa alamat, nomor telepon, atau takaran |
| Lama | Empat minggu |

### Bicara dengan orangnya

Pekerja akan bertanya, walau diam: apakah jamku dipotong? Jawab dengan jujur, termasuk bila jawabannya belum pasti. Jelaskan apa yang diuji, apa tujuan jam yang bebas, dan bagaimana mereka ikut menilai. Orang yang mengerjakan tugas biasanya paling cepat melihat di mana alat keliru. Kalau perubahan menyangkut jam, upah, atau status kerja, periksa aturan ketenagakerjaan yang terbaru sebelum menjanjikan atau memutuskan apa pun.

## 7.11 Contoh Terpandu: Satu Minggu Studio Kanvas Dibagi Ulang

Sekarang semua langkah dipakai sekaligus. Studio Kanvas mencatat enam kelompok tugas selama dua minggu, lalu mengambil rata-ratanya (angka ilustrasi). Jam setelah perubahan sudah memuat menyiapkan, memeriksa, memperbaiki, dan merawat alur.

| Tugas | Sebelum (jam) | Sesudah (jam) | Keranjang | Pemilik hasil |
| --- | --- | --- | --- | --- |
| Draf konten | 10 | 6,25 | Orang dengan alat | Sinta |
| Dokumentasi dan catatan rilis | 4 | 2,5 | Orang dengan alat | Raka |
| Uji regresi | 8 | 3 | Otomatis, dengan pemeliharaan | Bayu |
| Membalas klien | 6 | 5 | Orang, dibantu merapikan bahasa | Raka |
| Laporan status | 3 | 1 | Otomatis dari papan kerja | Raka |
| Tinjauan kode | 9 | 11 | Orang | Bayu |
| Total | 40 | 28,75 | | |

Tiga hal layak diperhatikan.

Pertama, penghematan terbesar datang dari uji regresi, yaitu menjalankan ulang uji untuk memastikan hal lama tidak rusak. Itu otomatisasi biasa, bukan AI. Skrip uji menjalankan langkah yang sama setiap kali, dan hasilnya lulus atau gagal.

Kedua, tinjauan kode justru **naik** dua jam, karena lebih banyak kode dihasilkan. Kalau baris ini tidak dicatat, perkiraan hematnya terlalu besar dan Bayu diam-diam lembur.

Ketiga, membalas klien hanya turun sedikit. Sebagian besar waktunya habis untuk memahami permintaan dan memutuskan jawaban, bukan mengetik.

```
Hemat bersih = 40 - 28,75 = 11,25 jam per minggu
```

Jam itu langsung diberi tujuan sebelum terwujud:

| Tujuan | Jam per minggu |
| --- | --- |
| Melatih cadangan perbaikan produksi dan rilis | 4 |
| Melunasi utang teknis | 3 |
| Kelonggaran untuk gangguan | 4,25 |

Tidak ada baris "tambah proyek klien". Itu boleh menyusul setelah delapan minggu menunjukkan bahwa angka sesudahnya nyata dan tinjauan kode tidak menumpuk.

### Kartu peran yang diperbarui

Setelah percobaan, peran Sinta tidak lagi ditulis "membuat konten", melainkan:

- Hasil: konten terbit sesuai jadwal tanpa koreksi fakta.
- Memutuskan: topik dalam rencana yang disepakati, tata letak, kapan draf dibuang.
- Memeriksa: setiap kutipan, angka, dan nama terhadap sumber.
- Memelihara: pedoman gaya, contoh arahan, dan daftar sumber.
- Cadangan: Raka untuk persetujuan terbit; cara manual dengan jumlah artikel yang dikurangi.

Perhatikan pergeserannya. Waktu mengetik berkurang, waktu memilih dan memeriksa bertambah. Itu pekerjaan yang lebih menuntut perhatian, sehingga jangan menjadwalkan pemeriksaan beruntun sepanjang hari.

## 7.12 Menimbang Biaya Alat

Jam bebas bukan satu-satunya sisi. Ada biaya langganan, biaya pemakaian, waktu menyiapkan, waktu belajar, dan biaya pindah bila kelak berganti alat. Angka harga sebenarnya harus kamu cek yang terbaru. Di sini dipakai angka karangan: langganan Rp600 ribu per bulan untuk seluruh tim, dan satu jam kerja dinilai Rp75 ribu.

```
Jam minimal agar impas = 600.000 / 75.000 = 8 jam per bulan
Alur konten            = 3,75 jam x 4 minggu = 15 jam per bulan
```

Di atas kertas alur itu melewati titik impas. Namun ingat peringatan di bagian 7.5: 15 jam hanya bernilai bila dipakai. Kalau jamnya menguap, biaya Rp600 ribu nyata sedangkan manfaatnya tidak.

Pertanyaan tambahan sebelum berlangganan:

- Bisakah hasil kerja, arahan, dan contoh diambil keluar bila berhenti?
- Apa yang terjadi bila harga atau batas pemakaian berubah?
- Siapa yang memegang akun, dan apakah akun itu milik usaha, bukan milik pribadi?
- Apakah ada dua alat yang mengerjakan hal yang sama?

Untuk usaha kecil, daftar langganan yang ditinjau tiap kuartal sudah cukup sebagai pengendalian.

## 7.13 Aturan Pakai Satu Halaman

Tanpa aturan tertulis, tiap orang membuat aturannya sendiri. Satu halaman lebih baik daripada dokumen panjang yang tidak dibaca. Contoh Studio Kanvas (ilustrasi):

1. Alat yang boleh dipakai ada di daftar, dengan akun usaha. Menambah alat diputuskan Raka.
2. Data rahasia, kata sandi, dan kunci akses tidak pernah dimasukkan.
3. Materi klien dipakai di alat hanya bila kontraknya mengizinkan.
4. Siapa yang menyerahkan hasil bertanggung jawab atas isinya. "Alatnya yang menulis" bukan penjelasan.
5. Kutipan, angka, dan nama diperiksa ke sumber asli.
6. Perubahan kode yang menyentuh data pengguna atau pembayaran ditinjau orang kedua.
7. Kesalahan yang lolos dilaporkan segera dan dibahas tanpa mencari kambing hitam.
8. Aturan ini ditinjau tiap tiga bulan.

Untuk Pelita Jaya cukup lebih pendek: apa yang boleh dibantu (draf balasan, rapikan teks), apa yang tidak boleh dimasukkan (takaran, data pelanggan yang tidak perlu), dan siapa yang mengirim (Dina).

### Bila keluaran salah terlanjur keluar

Siapkan urutan tindakannya sebelum terjadi:

1. Hentikan alur yang menghasilkan kesalahan.
2. Cari tahu siapa saja yang menerima.
3. Beri tahu mereka dengan jujur apa yang salah dan apa yang dilakukan.
4. Bila menyangkut data pribadi, periksa kewajiban pelaporan yang berlaku, cek yang terbaru.
5. Perbaiki rancangannya: kriteria periksa, hak setuju, atau kapasitas. Jangan hanya berpesan "lebih teliti".

Langkah kelima membedakan organisasi yang belajar dari yang mengulang.

## 7.14 Lantai Produksi: Pembagian Baru Tanpa Layar

Pembahasan AI mudah membuat lupa bahwa sebagian besar pekerjaan Pelita Jaya adalah pekerjaan tangan. Empat keranjang tetap berlaku.

| Tugas | Keranjang | Catatan |
| --- | --- | --- |
| Menimbang pewarna | Orang dengan alat | Timbangan menunjukkan angka; orang memastikan bahan dan urutannya benar |
| Menjaga suhu leleh | Orang dengan alat, kelak mungkin otomatis | Pengaturan suhu otomatis tetap perlu dipantau |
| Menilai warna | Orang | Bisa dibantu contoh acuan dan pencahayaan yang sama |
| Memasang sumbu | Orang | Alat bantu sederhana bisa mempercepat |
| Mencatat hasil batch | Orang dengan formulir | Lembar satu baris per batch |

Di sini pertanyaan keselamatan mendahului pertanyaan hemat. Lilin panas, uap, dan sumber api tidak boleh ditinggalkan hanya karena ada sensor. Sebelum mengurangi orang yang mengawasi proses panas, tanyakan apa yang terjadi bila sensor keliru, listrik padam, atau tidak ada yang mendengar peringatan. Pilihan teknologinya dibahas di OPS4.

Pembagian baru di produksi juga memindahkan pengetahuan. Ketika timbangan dan lembar takaran menggantikan perkiraan dengan mata, Pak Hasan tidak kehilangan nilai. Perannya bergeser ke menetapkan acuan, menangani bahan yang berbeda dari biasanya, dan melatih orang menilai. Sebutkan pergeseran itu dengan jelas, supaya ia tidak merasa ilmunya sedang diambil lalu ditinggalkan.

## 7.15 Pertanyaan yang Sering Muncul

**Apakah usaha kecil perlu menunggu sampai alatnya matang?** Tidak perlu menunggu untuk mengurai tugas, menulis kriteria periksa, dan menggolongkan data. Ketiganya berguna walaupun akhirnya tidak ada alat yang dipakai. Yang perlu ditahan adalah perubahan yang sulit dibalik, misalnya meniadakan peran atau menjanjikan kapasitas baru kepada klien.

**Siapa yang sebaiknya mencoba alat pertama kali?** Orang yang mengerjakan tugasnya, karena ia mengenali keluaran yang keliru. Kalau pemilik yang mencoba sendirian lalu memutuskan, ia cenderung menilai dari contoh yang mudah.

**Bagaimana bila karyawan diam-diam sudah memakai alat?** Anggap itu informasi, bukan hanya pelanggaran. Tanyakan tugas apa yang dibantu dan data apa yang dimasukkan, tangani risiko data yang sudah terjadi, lalu buat aturan yang bisa diikuti. Larangan total tanpa penjelasan sering hanya membuat pemakaiannya tersembunyi.

**Apakah agen AI yang menjalankan banyak langkah mengubah prinsip ini?** Kemampuan dan batasnya berubah cepat, cek yang terbaru. Prinsipnya tetap: tentukan apa yang boleh ia lakukan, akses apa yang diberikan seminimal mungkin, tindakan mana yang butuh persetujuan orang sebelum dijalankan (mengirim, menghapus, membayar, merilis), bagaimana jejaknya dicatat, dan siapa pemilik hasilnya.

**Berapa sering peta tugas diperbarui?** Cukup tiap kuartal, atau ketika ada orang, produk, atau alat baru.

## 7.16 Studi Kasus

### Kasus 1: Studio Kanvas ingin menggandakan konten (fiktif)

Raka menerima permintaan dari dua klien media dan ingin menaikkan produksi dari 5 menjadi 15 artikel pendek per minggu tanpa menambah orang. Sinta mencoba alat dan membuat 15 draf dalam satu sore. Semua senang.

Tiga minggu kemudian, satu artikel memuat kutipan yang tidak pernah diucapkan siapa pun. Klien marah. Penelusuran menunjukkan Raka menyetujui draf sambil mengerjakan rilis, rata-rata beberapa menit per draf.

Analisisnya bukan "Sinta ceroboh" atau "alatnya buruk". Desainnya yang salah: volume pembuatan naik tiga kali, sementara kapasitas verifikasi tidak dirancang. Kalau verifikasi fakta yang layak butuh 40 menit per artikel, 15 artikel butuh 10 jam, dan tidak ada orang yang punya 10 jam itu.

Perbaikannya: koreksi kepada klien secara terbuka; aturan bahwa kutipan dan angka hanya boleh berasal dari sumber yang tercatat; kuota artikel mengikuti jam verifikasi; dan Sinta menjadi pemelihara alur sementara pemeriksaan fakta dibagi dengan orang lain yang dilatih. Kalau klien tetap menginginkan 15, jam verifikasi harus dibeli dan masuk dalam harga.

### Kasus 2: Pelita Jaya dan balasan otomatis (fiktif)

Dina memasang balasan otomatis untuk chat di luar jam kerja. Balasan itu menyanggupi "pesanan bisa dikirim dalam tiga hari". Saat musim ramai, antrean produksi sebenarnya dua minggu.

Tugas "menjawab pertanyaan" mengandung keputusan tersembunyi: janji tanggal. Keputusan itu butuh informasi dari produksi, yang tidak dimiliki sistem. Pembagian yang benar: otomatisasi hanya mengakui pesan, menyebut jam balas, dan memberi informasi yang tidak berubah. Tanggal kirim dijawab orang setelah melihat jadwal. Pelanggan yang sudah mendapat janji keliru dihubungi satu per satu, dengan pilihan yang jujur.

Pelajaran desainnya: petakan keputusan di dalam tugas sebelum mengotomatisasi tugas. Hak keputusan dari bab 3 tidak hilang karena yang mengetik adalah mesin.

### Kasus 3: Jam bebas yang menguap (fiktif)

Studio Kanvas menghitung bahwa alat menghemat sekitar 8 jam per minggu. Tiga bulan kemudian, tidak ada proyek tambahan, tidak ada pelatihan cadangan, dan lembur tetap. Catatan waktu menunjukkan jam bebas terpakai untuk menambah revisi desain, membalas pesan lebih sering, dan mencoba alat baru.

Tidak ada yang curang. Jam tanpa tujuan diisi oleh pekerjaan yang paling dekat. Perbaikannya: tetapkan alokasi, misalnya 3 jam untuk melatih Raka pada perbaikan produksi, 2 jam untuk utang teknis, 3 jam sebagai kelonggaran, lalu tinjau tiap bulan di rapat yang sudah ada (bab 4). Tambahkan batas revisi dalam kontrak desain agar jam tidak terserap tanpa disadari.

## 7.17 Kesalahan Umum

- **Menyebut peran "digantikan AI"** tanpa mengurai tugas. Yang berubah hampir selalu sebagian tugas.
- **Menghitung waktu pembuatan saja.** Waktu memeriksa, memperbaiki, dan merawat alur diabaikan.
- **Memakai AI untuk hal yang cukup diselesaikan dengan aturan.** Formulir dan rumus lebih bisa ditebak.
- **Tidak menunjuk pemilik hasil.** Saat salah, semua menunjuk alat.
- **Menambah volume tanpa menghitung kapasitas periksa.** Antrean atau kelalaian pasti muncul.
- **Menghapus semua tugas latihan pemula.** Kemampuan menilai tidak tumbuh.
- **Memasukkan data apa saja ke alat.** Periksa golongan data dan ketentuannya.
- **Mengisi seluruh jam bebas.** Tim menjadi kurus, bukan ramping.
- **Menjanjikan penghematan kepada orang lain sebelum mengukurnya.** Keyakinan dari demo bukan data.
- **Membiarkan cara manual hilang.** Saat alat berubah atau mati, pekerjaan berhenti.

## Rangkuman

Organisasi ramping punya sedikit lapisan dan antrean tetapi tetap sanggup menyerap gangguan. Pembagian kerja baru dimulai dari tugas, bukan peran: hentikan, kerjakan orang, bantu dengan alat, atau otomatiskan. Aturan yang bisa ditulis lebih baik dijalankan sebagai aturan. Bantuan AI dinilai dari beratnya akibat salah dan kemudahan menemukan kesalahan. Jam yang benar-benar bebas adalah waktu lama dikurangi waktu menyiapkan, memeriksa, memperbaiki, dan merawat. Percepatan di tahap pembuatan memindahkan antrean ke pemeriksa. Setiap hasil punya pemilik manusia dengan kriteria periksa tertulis. Rentang kendali, jalur belajar, privasi, kejujuran, dan cadangan ikut dirancang. Ubah peran setelah percobaan, bukan setelah demo.

## Glosarium

- **Organisasi ramping**: organisasi dengan lapisan dan pemborosan minimal yang tetap tahan gangguan.
- **Tugas**: potongan kerja dengan masukan, keluaran, dan ukuran selesai.
- **Otomatisasi**: sistem menjalankan tugas menurut aturan tanpa dikerjakan orang tiap kali.
- **AI generatif**: alat yang menghasilkan teks, gambar, atau kode dari arahan.
- **Pemilik hasil**: orang yang bertanggung jawab atas keluaran yang dipakai.
- **Pemelihara alur**: orang yang menjaga arahan, contoh, akses, dan cadangan cara kerja.
- **Bias otomasi**: kecenderungan menerima keluaran sistem tanpa memeriksa secukupnya.
- **Kelonggaran**: kapasitas yang sengaja tidak diisi agar bisa menyerap gangguan.
- **Matriks cakupan**: tabel siapa bisa mengerjakan tugas kritis apa.
- **Ambang berhenti**: kondisi yang disepakati di awal untuk menghentikan percobaan.

## Soal Latihan

### A. Konsep

1. Apa beda organisasi ramping dan organisasi yang hanya kurus? Beri satu contoh dari usahamu atau contoh fiktif.
2. Mengapa pembagian kerja dengan alat sebaiknya dimulai dari tugas, bukan dari peran?
3. Kapan otomatisasi berbasis aturan lebih tepat daripada AI generatif?
4. Mengapa "akibat ringan atau berat" saja tidak cukup untuk menilai kelayakan sebuah tugas?
5. Apa risiko jangka panjang bila semua tugas dasar pemula diserahkan ke alat, dan bagaimana menguranginya?

### B. Hitungan dan Penerapan

6. Sebuah tugas dikerjakan 40 kali sebulan, 15 menit per kali. Dengan alat, memeriksa butuh 4 menit, dan 10 persen hasil perlu perbaikan 20 menit. Waktu menyiapkan per kali diabaikan. Menyiapkan alur butuh 9 jam sekali. Hitung hemat jam per bulan dan lama balik modal jam.
7. Cara lama 30 menit per unit. Dengan alat, menyiapkan dan memeriksa 10 menit, dan hasil yang gagal butuh 40 menit tambahan. Pada tingkat gagal berapa alat tidak lagi menghemat?
8. Tim tiga orang, masing-masing 30 jam fokus per minggu, punya pekerjaan 84 jam. Alat menghemat 14 jam bersih. Hitung pemakaian kapasitas sebelum dan sesudah, lalu selisih kapasitas bila satu orang absen setelah perubahan.
9. Alat membuat Bayu menerima 20 usul perubahan kode per minggu, masing-masing butuh 30 menit tinjauan. Bayu punya 6 jam tinjauan. Berapa tambahan antrean per minggu dan setelah empat minggu? Sebutkan dua pilihan perbaikan.
10. Masukkan enam tugas berikut ke salah satu dari empat keranjang dan beri alasan singkat: (a) mengirim pengingat jatuh tempo pada tanggal tertentu; (b) menulis draf deskripsi produk; (c) memutuskan ganti rugi untuk pelanggan besar; (d) membuat laporan harian yang tidak pernah dibaca; (e) menjumlahkan stok dari lembar hitungan; (f) menuang lilin panas ke cetakan tanpa mesin.

### C. Kasus

11. Pak Hasan mendengar dari temannya bahwa AI bisa "mengurus kantor" dan mengusulkan Dina cukup bekerja setengah hari mulai bulan depan. Susun tanggapanmu: apa yang harus diukur dulu, percobaan apa yang dijalankan, dan apa yang tidak boleh dijanjikan atau diputuskan sekarang.
12. Studio Kanvas ingin menerima proyek baru dengan anggapan bahwa pengkodean dengan bantuan alat membuat Bayu dua kali lebih cepat. Bayu adalah satu-satunya yang bisa memperbaiki gangguan produksi. Nilai rencana ini dan usulkan pembagian kerja yang lebih aman.

## Tugas Lapangan: Peta Tugas dan Satu Percobaan

Kerjakan untuk satu peran di Pelita Jaya versimu (usaha keluargamu) atau usaha software-mu.

1. Catat kerja selama tiga sampai lima hari, dengan persetujuan orang yang dicatat.
2. Susun daftar minimal sepuluh tugas: jam, masukan, keluaran, akibat bila salah.
3. Masukkan tiap tugas ke empat keranjang dan tulis alasannya.
4. Golongkan data yang tersentuh: terbuka, terbatas, rahasia.
5. Pilih satu tugas untuk percobaan dan isi kartu percobaan lengkap dengan ambang berhasil dan berhenti.
6. Buat matriks cakupan untuk tiga tugas paling kritis.
7. Tulis dalam setengah halaman: untuk apa jam yang bebas akan dipakai.

Bila kamu sempat menjalankan percobaannya, bandingkan hasil empat minggu dengan perkiraanmu. Selisihnya adalah bahan belajar paling berharga.

## Bacaan Lanjutan

- Ethan Mollick, *Co-Intelligence: Living and Working with AI*. Cara bekerja bersama alat AI; detail kemampuan alat cepat usang.
- Ajay Agrawal, Joshua Gans, Avi Goldfarb, *Prediction Machines*. Memisahkan prediksi dari penilaian dan keputusan.
- Erik Brynjolfsson dan Andrew McAfee, *The Second Machine Age*. Latar pembagian kerja manusia dan mesin.
- Tom DeMarco, *Slack*. Mengapa tim tanpa kelonggaran menjadi lamban.
- James P. Womack dan Daniel T. Jones, *Lean Thinking*. Akar gagasan ramping.
