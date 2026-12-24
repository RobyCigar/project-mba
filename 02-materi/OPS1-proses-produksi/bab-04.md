# Bab 4. Peta Proses

> OPS1 Proses Produksi dan Dokumentasi Pengetahuan. Bab ini mengubah hasil magang menjadi gambar yang bisa dibaca orang lain: SIPOC, flowchart, dan swimlane, dari bahan baku sampai barang diterima pelanggan. Siapkan kertas besar, kertas tempel, dan catatan pengamatanmu dari bab 3.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Memilih jenis peta yang tepat sesuai pertanyaan yang ingin dijawab.
2. Menetapkan batas proses, lalu menyusun SIPOC satu halaman untuk seluruh rantai dari bahan sampai pengiriman.
3. Menggambar flowchart dengan simbol konsisten, termasuk keputusan, pemeriksaan, pengulangan, dan jalur gangguan.
4. Menyusun swimlane yang memperlihatkan serah terima antar orang dan aliran informasi.
5. Memecah proses menjadi tingkatan sehingga peta tetap terbaca.
6. Memverifikasi peta bersama pelaku, menandai titik rawan, dan merawat peta agar tetap benar.

Ukuran keberhasilan: seorang karyawan bisa menunjuk satu kotak di petamu dan berkata "aku di sini", dan ayahmu bisa menunjuk kotak lain dan berkata "di sini yang sering salah".

## Cara Belajar Bab Ini

Kira-kira dua minggu. Baca 4.1 sampai 4.5 sambil membuat SIPOC dan flowchart kasar untuk satu kegiatan yang kamu kenal baik. Lalu baca sisanya, ikuti contoh Pelita Jaya, kerjakan soal, dan buat peta pabrikmu.

C07 bab 2 sudah membahas dasar pemetaan serta pengukuran waktu (cycle time, takt time, value-added). Di bab ini kita tidak mengulang analisis waktu secara rinci. Fokus kita adalah **peta sebagai dokumen pengetahuan**: lengkap dari ujung ke ujung, bisa dibaca penerus, dan menjadi kerangka tempat menempelkan resep (bab 5), SOP (bab 6), tata letak (bab 7), keselamatan (bab 8), dan data supplier (bab 9).

## 4.1 Mengapa Menggambar

Cerita tentang proses disampaikan berurutan, satu kalimat demi satu kalimat. Proses sebenarnya bercabang, berulang, dikerjakan beberapa orang sekaligus, dan saling menunggu. Kalimat sulit menampung itu. Gambar bisa.

Frank dan Lillian Gilbreth, perintis studi gerak kerja, memperkenalkan **process chart** pada awal abad ke-20 supaya seluruh rangkaian pekerjaan bisa dilihat sekaligus sebelum diperbaiki. Gagasannya masih berlaku: sulit memperbaiki atau mengajarkan sesuatu yang tidak bisa dilihat utuh.

Untuk usaha keluarga, peta punya tiga guna:

- **Cermin**: orang melihat cara kerja mereka sendiri, sering kali untuk pertama kali.
- **Warisan**: penerus dan karyawan baru melihat gambaran besar sebelum belajar rinciannya.
- **Daftar lubang**: setiap panah yang tidak bisa dijelaskan menunjukkan pengetahuan yang belum tertangkap.

### Peta bukan tujuan

Peta yang indah tetapi tidak dipakai adalah pemborosan. Sebelum menggambar, tulis satu kalimat: "Peta ini dibuat agar ... bisa ...". Contoh: "Peta ini dibuat agar karyawan baru bisa memahami urutan dari pesanan masuk sampai barang terkirim, dan agar Dina bisa melihat langkah mana yang hanya bisa dilakukan Pak Hasan."

## 4.2 Batas, Tingkat, dan Jenis Peta

### Menetapkan batas

Setiap peta butuh **pemicu** (kejadian yang memulai) dan **akhir** (kondisi selesai). Tanpa batas, peta melebar tanpa henti.

| Contoh batas | Pemicu | Akhir |
|---|---|---|
| Sempit | Cetakan bersumbu siap | Lilin lepas dari cetakan |
| Sedang | Perintah produksi dibuat | Lilin terkemas di rak |
| Ujung ke ujung | Pesanan pelanggan masuk | Barang diterima dan pembayaran tercatat |

Silabus meminta alur dari bahan baku sampai pengiriman. Itu berarti peta utama kita mencakup pengadaan bahan, penerimaan, produksi, pemeriksaan, pengemasan, penyimpanan, dan pengiriman. Pencatatan pembayaran disebut singkat sebagai ujungnya, sedangkan akuntansinya dibahas di C01.

### Tingkatan peta

Satu lembar tidak bisa memuat segalanya. Gunakan tiga tingkat.

| Tingkat | Isi | Jumlah kotak yang wajar | Alat |
|---|---|---|---|
| 0 | Seluruh usaha produksi dalam satu pandang | 5 sampai 8 | SIPOC |
| 1 | Urutan kegiatan dan pembagian peran | 10 sampai 25 | Swimlane |
| 2 | Rincian satu kegiatan | 5 sampai 20 | Flowchart |

Angka jumlah kotak hanyalah patokan kepraktisan, bukan standar resmi. Intinya, kalau peta tidak muat di satu lembar yang bisa dibaca dari jarak lengan, pecah menjadi dua tingkat.

Beri nomor yang berjenjang. Kalau di tingkat 1 ada kegiatan 5 "Tuang dan dinginkan", rinciannya di tingkat 2 diberi nomor 5.1, 5.2, dan seterusnya. Nomor yang sama dipakai lagi di SOP, sehingga orang bisa berpindah dari peta ke dokumen rinci.

### Memilih jenis peta

| Pertanyaan yang ingin dijawab | Peta yang dipakai |
|---|---|
| Apa saja yang masuk, keluar, dan siapa yang terlibat? | SIPOC |
| Apa urutannya, dan apa yang dilakukan kalau kondisi tertentu? | Flowchart |
| Siapa mengerjakan apa, dan di mana serah terimanya? | Swimlane |
| Di mana waktu terbuang dalam aliran dari pesanan ke kirim? | Value stream mapping (OPS2) |
| Di mana orang bolak-balik secara fisik? | Diagram gerak di denah (bab 7) |

## 4.3 SIPOC: Gambaran Satu Halaman

**SIPOC** adalah singkatan dari Supplier, Input, Process, Output, Customer: pemasok, masukan, proses, keluaran, dan pelanggan. Alat ini populer dalam program perbaikan seperti Six Sigma. Ia menjawab pertanyaan "proses ini hidup dari apa dan untuk siapa?" sebelum masuk ke rincian. Kerangka input, proses, dan output sudah kamu kenal dari bab 1.

### Urutan mengisinya

Walaupun singkatannya mulai dari S, mengisinya lebih mudah dari tengah:

1. **Process**: tulis 5 sampai 7 kegiatan besar dengan kata kerja.
2. **Output**: apa yang dihasilkan, termasuk yang tidak diinginkan (cacat, sisa, asap).
3. **Customer**: siapa yang menerima setiap keluaran, termasuk penerima di dalam usaha.
4. **Input**: apa yang dibutuhkan supaya kegiatan jalan, termasuk informasi.
5. **Supplier**: dari mana setiap masukan datang.

Dua hal yang sering terlupa: **informasi** sebagai masukan (pesanan, contoh warna, jadwal kirim) dan **pemasok internal** (Pak Hasan sebagai pemasok keputusan takaran).

### SIPOC Pelita Jaya

Contoh ilustrasi. Pabrik fiktif, bukan gambaran usahamu.

| Supplier | Input | Process | Output | Customer |
|---|---|---|---|---|
| Pemasok parafin | Parafin | 1. Terima pesanan dan rencanakan | Perintah produksi | Karyawan produksi |
| Pemasok sumbu | Sumbu | 2. Adakan dan terima bahan | Bahan siap pakai | Stasiun leleh dan cetak |
| Pemasok pewarna | Pewarna, aditif | 3. Lelehkan, campur, cetak | Lilin cetak | Stasiun rapikan |
| Pemasok kemasan | Kotak, label, plastik | 4. Rapikan, periksa, kemas | Lilin terkemas, lilin cacat untuk dilelehkan ulang | Gudang, stasiun leleh |
| Pelanggan | Pesanan, contoh warna, alamat | 5. Kirim dan tagih | Barang terkirim, nota, tagihan | Toko, penyelenggara acara |
| Penyedia energi | Gas atau listrik | (semua langkah) | Panas buangan, sisa | Lingkungan kerja |

Baris tidak harus berpasangan lurus. Tabel SIPOC adalah lima daftar yang diletakkan berdampingan.

### Menambah kolom persyaratan

SIPOC menjadi jauh lebih berguna kalau setiap masukan dan keluaran utama diberi **persyaratan** (requirement): apa yang membuatnya dapat diterima.

| Hal | Persyaratan (ilustrasi) | Kalau tidak terpenuhi | Siapa yang tahu sekarang |
|---|---|---|---|
| Parafin masuk | Jenis sama seperti biasanya, kemasan utuh, tidak kotor | Hasil berubah, warna beda | Pak Hasan |
| Sumbu masuk | Ukuran sesuai diameter lilin | Nyala terlalu kecil atau besar | Pak Hasan |
| Pesanan | Jumlah, warna, ukuran, tanggal kirim tertulis | Salah produksi atau terlambat | Pak Hasan (diingat) |
| Lilin terkemas | Jumlah pas, warna seragam, tidak retak | Dikembalikan pelanggan | Karyawan kemas |

Kolom terakhir langsung memperlihatkan ketergantungan pada satu orang, yang sudah kamu petakan di bab 2. Ukuran persyaratan yang lebih tajam dibahas di OPS2 bab 2.

## 4.4 Flowchart: Urutan dan Keputusan

**Flowchart** (diagram alir) menunjukkan urutan kegiatan dan cabang keputusan.

### Simbol yang cukup

| Simbol | Dipakai untuk | Penulisan dalam teks |
|---|---|---|
| Oval | Mulai dan selesai | (Mulai) |
| Persegi | Kegiatan | [Tuang] |
| Belah ketupat | Keputusan atau pemeriksaan | <Lolos?> |
| Dokumen (persegi bergelombang) | Catatan atau formulir | {Buku batch} |
| Panah | Urutan | --> atau v |

Kamu tidak perlu standar resmi seperti **BPMN** (Business Process Model and Notation) untuk pabrik kecil. Latar Sistem Informasi mungkin membuatmu mengenalnya, tetapi peta ini harus terbaca oleh orang yang tidak pernah belajar notasi apa pun.

### Aturan menulis

- Kegiatan memakai kata kerja dan objek: "Timbang pewarna", bukan "Pewarna".
- Keputusan berupa pertanyaan dengan jawaban jelas: "Warna sama dengan contoh induk?"
- Setiap keluaran dari belah ketupat diberi label Ya atau Tidak.
- Setiap jalur harus berakhir di suatu tempat. Jalur "Tidak" yang menggantung adalah lubang pengetahuan.
- Satu arah baca utama, dari atas ke bawah.

### Contoh tingkat 2: menerima bahan

Ilustrasi:

```
(Mulai: kiriman parafin datang)
        |
        v
[Cocokkan jumlah dengan catatan pesan]
        |
        v
<Jumlah cocok?> --Tidak--> [Catat selisih, hubungi pemasok]
        |                             |
       Ya  <--------------------------+
        v
<Kemasan utuh dan bersih?> --Tidak--> [Pisahkan, tandai TAHAN]
        |                                     |
       Ya                                     v
        |                             <Pak Hasan setuju pakai?>
        v                               Ya: lanjut ke simpan
[Tulis tanggal terima di karung]        Tidak: kembalikan
        |
        v
[Simpan di rak bahan, yang lama dipakai dulu]
        |
        v
{Buku penerimaan}
        |
        v
(Selesai)
```

Perhatikan jalur "Tahan". Di banyak usaha kecil, barang meragukan dicampur dengan stok biasa sambil diingat-ingat. Peta membuatnya terlihat dan memaksa ada tempat serta penanda khusus.

### Jalur normal, pengecualian, dan gangguan

Gambar **jalur normal** (happy path) lebih dulu, yaitu yang terjadi kalau semua beres. Lalu tanyakan di setiap langkah: "Apa yang bisa salah di sini?" Tambahkan hanya gangguan yang cukup sering atau cukup berbahaya. Sisanya ditulis di tabel pengecualian agar peta tidak penuh.

| Di langkah | Gangguan | Tanda | Tindakan sementara | Siapa memutuskan |
|---|---|---|---|---|
| Lelehkan | Listrik atau gas terputus | Api mati, cairan mulai beku | Matikan sumber, jangan tinggalkan | Pelaku, lapor Pak Hasan |
| Campur warna | Warna tidak cocok dengan contoh | Beda saat diuji di kertas | Jangan tuang | Pak Hasan |
| Dinginkan | Permukaan berlubang | Terlihat saat dicek | Pisahkan cetakan, catat | Karyawan senior |
| Kemas | Kemasan habis | Stok rak kosong | Catat, simpan lilin tertutup | Dina |

Isi tabel ini karangan. Prosedur untuk kebakaran dan cedera tidak boleh disusun dari tebakan; bab 8 membahasnya, dan sumber resmi perlu dicek.

### Pengulangan (rework)

**Rework** adalah pekerjaan yang dikerjakan ulang. Gambar sebagai panah balik, jangan disembunyikan. Di Pelita Jaya, lilin cacat dilelehkan lagi. Tulis juga batasnya: apakah semua cacat boleh dilelehkan ulang? Lilin yang sudah kotor atau tercampur warna mungkin tidak. Siapa yang memutuskan?

Contoh angka ilustrasi terpisah: dari 1.000 batang dicetak, 8% cacat dan dilelehkan lagi, dan hasil cetak ulang juga 8% cacat.

```
Cetak pertama       : 1.000 batang, cacat 80, lolos 920
Cetak ulang pertama :    80 batang, cacat 6,4 (sekitar 6)
Cetak ulang kedua   :     6 batang, cacat sekitar 0
Total dicetak       : sekitar 1.086 batang untuk mendapat 1.000 lolos
```

Secara rumus, kalau tingkat cacat tetap p, rata-rata cetakan untuk satu batang lolos adalah 1 / (1 - p) = 1 / 0,92 = 1,087. Peta yang tidak menggambar panah balik akan membuat kamu meremehkan beban kerja sekitar 9%.

## 4.5 Swimlane: Siapa dan Serah Terima

**Swimlane** (jalur renang) membagi peta menjadi lajur per orang, peran, atau sistem. Geary Rummler dan Alan Brache mempopulerkan pendekatan ini lewat buku mereka tentang mengelola "ruang kosong" di bagan organisasi, yaitu tempat pekerjaan berpindah tangan.

### Mengapa serah terima penting

Banyak masalah muncul bukan di dalam kegiatan, melainkan **di antara** kegiatan: pesanan yang diterima lewat telepon tidak sampai ke produksi, lilin selesai dingin tetapi tidak ada yang tahu, barang dikirim tanpa nota. Setiap panah yang menyeberangi lajur adalah **serah terima** (handoff). Untuk tiap serah terima tanyakan:

1. Apa yang diserahkan: barang, informasi, atau keputusan?
2. Lewat apa: lisan, kertas, pesan, atau sistem?
3. Bagaimana penerima tahu sudah tiba?
4. Apa yang terjadi kalau penerima sedang tidak ada?

### Lajur memakai peran, bukan nama

Tulis "Pemilik", "Produksi", "Kemas", "Administrasi". Satu orang boleh memegang beberapa peran. Dengan cara ini peta tetap berlaku kalau orangnya berganti, dan kamu bisa melihat peran mana yang hanya punya satu pemegang.

### Bentuk tabel

Menggambar swimlane paling mudah dengan kertas tempel di dinding. Untuk dokumen, bentuk tabel cukup: satu baris per kegiatan, satu kolom per lajur.

## 4.6 Peta Pelita Jaya dari Bahan Baku sampai Pengiriman

Berikut contoh lengkap. Semua fiktif dan ilustrasi. Dina, anak Pak Hasan, menyusunnya setelah magang.

### Tingkat 1: swimlane

Lajur: Pelanggan, Administrasi (sementara dipegang Dina), Pemilik (Pak Hasan), Produksi, Kemas dan kirim.

| No | Pelanggan | Administrasi | Pemilik | Produksi | Kemas dan kirim |
|---|---|---|---|---|---|
| 1 | Kirim pesanan | | | | |
| 2 | | Catat di buku pesanan | | | |
| 3 | | | Cek bisa dipenuhi, tetapkan tanggal | | |
| 4 | Terima konfirmasi | Kirim konfirmasi | | | |
| 5 | | | Putuskan perlu beli bahan, pesan ke pemasok | | |
| 6 | | | | Terima dan periksa bahan | |
| 7 | | | Tetapkan takaran dan contoh warna | | |
| 8 | | | | Leleh, campur, pasang sumbu, tuang, dinginkan | |
| 9 | | | | Lepas dan rapikan | |
| 10 | | | | | Periksa, kemas, beri label |
| 11 | | | | | Simpan di rak kirim |
| 12 | | Siapkan nota | | | Kirim |
| 13 | Terima dan periksa | Catat terkirim dan tagihan | | | |

### Membaca serah terima

Hitung panah yang berpindah lajur dari tabel di atas: 1 ke 2, 2 ke 3, 3 ke 4, 4 ke 5, 5 ke 6, 6 ke 7, 7 ke 8, 9 ke 10, 11 ke 12, dan 12 ke 13. Ada **10 serah terima**. Pada baris 4 dan 12, dua lajur terisi dalam satu kegiatan, sehingga perpindahan di dalam baris itu juga layak diperiksa.

Pemilik muncul di baris 3, 5, dan 7: tiga keputusan yang menghentikan aliran kalau ia tidak ada. Ini lebih tajam daripada kalimat "Bapak pegang semuanya".

### Tabel serah terima

| Serah terima | Yang berpindah | Cara sekarang | Risiko | Usulan yang akan diuji |
|---|---|---|---|---|
| Pelanggan ke Administrasi | Pesanan | Telepon atau pesan pribadi ke Pak Hasan | Hilang atau beda ingatan | Satu buku pesanan |
| Administrasi ke Pemilik | Rincian pesanan | Lisan | Warna atau jumlah salah | Kartu pesanan |
| Pemilik ke Produksi | Takaran, warna | Lisan, diperagakan | Berubah antar batch | Kartu resep (bab 5) |
| Produksi ke Kemas | Lilin siap | Terlihat di meja | Menumpuk, tercampur | Rak bertanda "siap periksa" |
| Kemas ke Administrasi | Status terkirim | Diingat | Tagihan terlewat | Centang di kartu pesanan |

Kolom usulan diberi judul "akan diuji" dengan sengaja. Peta dibuat dulu sebagaimana adanya. Perubahan dibicarakan sesudahnya, bersama pelaku.

### Tingkat 2: rincian produksi

Rincian kegiatan 8 sampai 10 memakai 14 langkah yang sama dengan C07 bab 2, dengan waktu ilustrasi per batch 100 batang: ambil dan timbang parafin (10), lelehkan (40), timbang dan campur pewarna (8), menunggu cetakan (30), pasang sumbu (25), tuang (15), dinginkan (180), lepas (20), pindah ke meja rapikan (5), rapikan (30), periksa (10), menunggu dikemas (240), kemas (35), bawa ke rak kirim (5). Totalnya 653 menit. Angka ini bukan panduan suhu atau cara kerja.

Untuk peta pengetahuan, setiap langkah diberi tiga penanda tambahan.

| No | Langkah | Titik keputusan | Siapa boleh | Dokumen yang perlu |
|---|---|---|---|---|
| 1 | Ambil dan timbang parafin | Cukup untuk pesanan? | Semua karyawan | Kartu resep |
| 2 | Lelehkan | Sudah siap? | Yang sudah diizinkan | SOP, lembar keselamatan |
| 3 | Campur pewarna | Warna sesuai contoh? | Saat ini hanya Pak Hasan | Kartu resep, contoh induk |
| 5 | Pasang sumbu | Tegak dan di tengah? | Semua karyawan | Instruksi bergambar |
| 6 | Tuang | Saat yang tepat? | Yang sudah diizinkan | SOP |
| 7 | Dinginkan | Sudah boleh dilepas? | Semua karyawan | Tanda visual |
| 11 | Periksa | Lolos atau cacat? | Belum ditetapkan | Contoh cacat |

Kalimat "saat ini hanya Pak Hasan" dan "belum ditetapkan" adalah temuan penting. Keduanya menjadi daftar kerja untuk bab 5, 6, dan 10.

### Aliran informasi

Barang hanya bergerak kalau informasinya bergerak. Gambar aliran informasi dengan garis putus-putus, atau cantumkan sebagai tabel.

| Informasi | Dibuat oleh | Dipakai oleh | Disimpan di | Kalau hilang |
|---|---|---|---|---|
| Pesanan | Administrasi | Pemilik, Produksi, Kirim | Buku pesanan | Pesanan terlewat |
| Resep | Pemilik | Produksi | Belum tertulis | Warna berubah |
| Catatan batch | Produksi | Pemilik | Buku batch | Cacat tidak bisa ditelusuri |
| Harga dan kontak pemasok | Pemilik | Pemilik | Ponsel pribadi | Pembelian terhenti |
| Nota kirim | Administrasi | Pelanggan, pembukuan | Arsip nota | Tagihan diperdebatkan |

Baris "Belum tertulis" dan "Ponsel pribadi" adalah dua risiko terbesar. Master data supplier dibahas di bab 9.

### Garis depan dan garis belakang

Kalau kamu ingin melihat dari sisi pelanggan, Lynn Shostack memperkenalkan **service blueprint**, yang memisahkan apa yang dilihat pelanggan (garis depan) dari apa yang terjadi di belakang layar. Untuk Pelita Jaya, pelanggan hanya melihat baris 1, 4, dan 13. Semua di antaranya tidak terlihat, tetapi menentukan apakah janji di baris 4 ditepati.

## 4.7 Lead Time: Memeriksa Apakah Peta Masuk Akal

Waktu tidak dianalisis mendalam di bab ini, tetapi satu penjumlahan kasar berguna untuk memeriksa peta dan janji kirim. **Lead time pesanan** adalah waktu dari pesanan masuk sampai barang diterima.

Contoh angka ilustrasi terpisah, dalam hari kerja:

| Bagian | Kalau bahan tersedia | Kalau bahan harus dibeli |
|---|---|---|
| Catat, cek, konfirmasi | 0,5 | 0,5 |
| Menunggu kiriman bahan | 0 | 3 |
| Antre produksi | 2 | 2 |
| Produksi dan kemas | 1,5 | 1,5 |
| Pengiriman | 1 | 1 |
| Total | 5 | 8 |

Dari 5 hari pada kolom pertama, kegiatan yang mengubah produk hanya sebagian kecil. Kalau Pak Hasan biasa menjanjikan "tiga hari" tanpa mengecek stok, peta menunjukkan mengapa janji itu sering meleset. Aturan yang bisa diusulkan: janji tanggal kirim baru diberikan setelah cek bahan (baris 3 dan 5 swimlane).

Perhatikan bahwa menunggu bahan hanya memakan 3 dari 8 hari (37,5%). Perbaikannya ada di perencanaan persediaan (OPS3 dan C07 bab 6), bukan di kecepatan tangan karyawan.

## 4.8 Cara Memetakan Bersama

### Urutan sesi

1. Siapkan dinding atau meja besar, kertas tempel, dan spidol. Satu kertas satu kegiatan.
2. Jelaskan tujuan dan batas proses dalam dua menit. Tegaskan bahwa yang digambar adalah cara kerja **sekarang**, bukan yang seharusnya, dan tidak ada yang dinilai.
3. Minta pelaku menyebut kegiatan, boleh tidak urut. Kamu yang menulis.
4. Susun urutan bersama. Geser kertas sampai semua setuju.
5. Tambahkan lajur, lalu panah.
6. Tandai tiga hal dengan warna berbeda: keputusan, masalah, dan pertanyaan terbuka.
7. Foto hasilnya, lalu rapikan di malam hari.

Batasi 60 sampai 90 menit. Di pabrik kecil, lakukan di luar jam ketika bahan sedang dipanaskan.

### As-is dan to-be

**As-is** adalah keadaan sekarang. **To-be** adalah rancangan sesudah diperbaiki. Jangan mencampur keduanya dalam satu gambar. Kalau saat memetakan muncul ide, tulis di kertas "parkir" dan lanjutkan. Kalau to-be digambar terlalu cepat, pelaku merasa cara mereka sedang dihapus, dan peta as-is menjadi versi ideal yang tidak pernah terjadi.

### Kalau versi berbeda

Sering kali pemilik berkata urutannya begini, sedangkan karyawan melakukan lain. Jangan memilih pemenang di tempat. Gambar kedua versi, beri label "menurut Pemilik" dan "diamati", lalu cek dengan mengamati batch berikutnya. Perbedaan itu bahan diskusi yang berharga, seperti kode status L dan K di bab 3.

### Walkthrough

**Walkthrough** artinya menelusuri peta di lapangan dengan satu pesanan atau satu batch nyata. Bawa cetakan peta, ikuti barang dari kedatangan bahan sampai keluar pintu, dan centang tiap kotak. Uji juga dengan skenario:

- "Pesanan mendadak 200 batang warna merah. Kita lewat jalur mana?"
- "Pak Hasan sedang pergi dua hari. Kotak mana yang berhenti?"
- "Kiriman sumbu salah ukuran. Siapa yang tahu, dan kapan?"

Skenario kedua sangat efektif. Jawabannya adalah daftar risiko orang kunci dalam bentuk yang konkret.

## 4.9 Menandai Titik Rawan

Sesudah peta disetujui, beri tanda pada kotak yang bermasalah atau berisiko.

| Tanda | Arti | Contoh |
|---|---|---|
| K | Hanya satu orang yang bisa | Campur pewarna |
| B | Bahaya keselamatan | Lelehkan, tuang |
| M | Titik penentu mutu | Campur, tuang, periksa |
| T | Sering menunggu atau menumpuk | Menunggu dikemas |
| I | Informasi tidak tercatat | Pesanan lisan |

### Menentukan prioritas

Beri skor sederhana untuk memilih mana yang didahulukan. Dua angka 1 sampai 5: **dampak** (seberapa parah kalau gagal) dan **kemungkinan** (seberapa sering). Kalikan.

| Titik rawan | Dampak | Kemungkinan | Skor |
|---|---|---|---|
| Takaran warna hanya di kepala Pak Hasan | 5 | 3 | 15 |
| Pesanan lisan | 4 | 4 | 16 |
| Menuang lilin panas | 5 | 2 | 10 |
| Menunggu dikemas | 2 | 5 | 10 |

Skor adalah alat bantu diskusi, bukan kebenaran. Untuk bahaya keselamatan, jangan menunda hanya karena skornya sedang: cedera berat tidak boleh ditukar dengan frekuensi rendah. Tangani lewat penilaian bahaya di bab 8.

Perhatikan bahwa "pesanan lisan" mendapat skor tertinggi, padahal perbaikannya paling murah: sebuah buku. Itu contoh mengapa peta berguna. Orang cenderung mengira masalah terbesar ada di resep yang rahasia.

## 4.10 Merawat Peta

Peta yang salah lebih berbahaya daripada tidak punya peta, karena orang baru percaya padanya.

### Identitas peta

Setiap lembar memuat: judul, nomor tingkat, versi, tanggal, pembuat, penyetuju, pemicu, akhir, dan keterangan "as-is" atau "to-be".

```
Peta   : OPS-PJ-1, Pesanan sampai terkirim (as-is)
Versi  : 1.2    Tanggal: 2027-04-10
Dibuat : Dina   Disetujui: Pak Hasan
Pemicu : pesanan masuk    Akhir: barang diterima, tagihan tercatat
```

Kode di atas ilustrasi.

### Kapan diperbarui

- Bahan, pemasok, alat, atau produk berubah.
- Ada orang baru atau peran berpindah.
- Ada kejadian: cedera, keluhan besar, pesanan terlewat.
- Peninjauan berkala, misalnya setiap enam bulan (contoh, sesuaikan).

### Akses

Simpan versi ringkas di dinding ruang kerja. Versi yang memuat takaran, harga, atau kontak pemasok disimpan terbatas. Peta umum cukup menulis "lihat kartu resep R-01", bukan isinya.

### Alat

Kertas tempel dan foto cukup untuk versi pertama. Spreadsheet cukup untuk swimlane. Aplikasi diagram boleh dipakai kalau memang membantu, tetapi pilih yang bisa diubah orang lain di usaha, bukan hanya kamu. Kalau peta hanya bisa diperbarui oleh Dina, kamu memindahkan risiko orang kunci dari ayah ke anak. Harga dan fitur aplikasi berubah, cek yang terbaru.

## 4.11 Peta untuk Software dan Media

Di Studio Kanvas (fiktif), alurnya dari permintaan klien sampai rilis. Bentuk petanya sama.

| SIPOC | Isi (ilustrasi) |
|---|---|
| Supplier | Klien, desainer, penyedia hosting |
| Input | Kebutuhan, aset desain, akses server |
| Process | Catat permintaan, rancang, bangun, uji, rilis |
| Output | Fitur terpasang, catatan rilis, tagihan |
| Customer | Klien, pengguna akhir, tim pendukung |

Titik rawannya juga mirip: persetujuan klien disampaikan lewat obrolan pribadi, hanya satu orang yang tahu cara rilis, dan uji dilewati saat tenggat mepet. Ketika ekspansi ke media dan AI, peta membantu melihat serah terima baru, misalnya siapa yang memeriksa konten hasil AI sebelum tayang. Ketentuan hukum dan kebijakan platform untuk konten AI cepat berubah, cek yang terbaru.

## 4.12 Contoh Terpandu: Dari Catatan Pengamatan Menjadi Peta

> Semua isi bagian ini karangan untuk menunjukkan cara mengubah catatan menjadi gambar.

Catatan magang jarang datang dalam urutan rapi. Dina punya coretan seperti ini dari satu pagi:

- "Bapak telepon pemasok, pewarna merah tinggal sedikit."
- "Karyawan 1 pasang sumbu sambil menunggu parafin leleh."
- "Warna dicoba diteteskan ke kertas, dibandingkan dengan lilin contoh. Ditambah sedikit, dicoba lagi."
- "Kalau cetakan belum kosong, parafin dibiarkan di panci."
- "Karyawan 2 tanya: ini dikemas isi berapa? Tidak ada yang tahu sampai Bapak datang."

### Langkah 1: kelompokkan tiap coretan

Tentukan apa jenis tiap butir: kegiatan, keputusan, informasi, menunggu, atau masalah. Satu coretan bisa memuat lebih dari satu.

| Coretan | Jenis | Masuk ke peta sebagai |
|---|---|---|
| Telepon pemasok | Kegiatan dan pemicu | Kegiatan "pesan bahan", dengan pertanyaan: siapa yang memantau stok? |
| Pasang sumbu saat menunggu leleh | Kegiatan paralel | Dua jalur yang berjalan bersamaan |
| Tetes warna, tambah, coba lagi | Keputusan dan pengulangan | Belah ketupat "cocok dengan contoh?" dengan panah balik |
| Parafin menunggu di panci | Menunggu | Titik menunggu, ditandai juga sebagai bahaya untuk dicek di bab 8 |
| Isi kemasan tidak diketahui | Informasi hilang | Titik rawan I di kegiatan kemas |

### Langkah 2: gambar flowchart campur warna

```
(Mulai: parafin sudah leleh)
        |
        v
[Ambil pewarna sesuai kartu resep]
        |
        v
[Masukkan sebagian, aduk]
        |
        v
[Teteskan contoh ke kertas, tunggu mengeras]
        |
        v
<Cocok dengan contoh induk?> --Tidak, terlalu muda--> [Tambah sedikit, aduk] --+
        |                    |                                                |
       Ya                    |          (kembali ke "Teteskan contoh") <------+
        |                    +--Tidak, terlalu tua--> [Panggil Pemilik]
        v
[Catat jumlah pewarna yang benar-benar dipakai]
        |
        v
{Buku batch}
        |
        v
(Selesai: siap tuang)
```

Flowchart ini memunculkan pertanyaan yang tidak ada di coretan: kalau terlalu tua, apa yang dilakukan? Berapa kali boleh menambah sebelum batch dianggap bermasalah? Contoh induk disimpan di mana, dan apakah warnanya berubah seiring waktu? Itulah guna menggambar: kotak yang kosong berteriak.

### Langkah 3: bawa kembali ke pelaku

Dina menunjukkan gambar itu kepada ayahnya dan menelusurinya dengan jari sambil bercerita. Pak Hasan menambahkan satu hal: kalau terlalu tua, ditambah parafin leleh sedikit, bukan dibuang. Itu berarti ada kotak baru, dan juga pertanyaan baru untuk bab 5: bagaimana takaran per batch berubah kalau parafin ditambah?

## 4.13 Daftar Periksa Kelengkapan Peta

Sebelum menyatakan peta selesai, jawab pertanyaan berikut. Satu jawaban "tidak" berarti ada pekerjaan yang tersisa.

| No | Pertanyaan | Ya atau Tidak |
|---|---|---|
| 1 | Pemicu dan akhir tertulis? | |
| 2 | Setiap kegiatan memakai kata kerja? | |
| 3 | Setiap keputusan punya jalur Ya dan Tidak yang berujung? | |
| 4 | Setiap kegiatan punya lajur peran? | |
| 5 | Informasi pesanan, resep, dan catatan batch tergambar? | |
| 6 | Pengulangan dan cetak ulang tergambar? | |
| 7 | Gangguan yang paling berbahaya punya tindakan dan penanggung jawab? | |
| 8 | Sudah ditelusuri di lapangan dengan satu batch nyata? | |
| 9 | Karyawan sudah mengoreksi, bukan hanya pemilik? | |
| 10 | Versi, tanggal, dan penyetuju tertulis? | |
| 11 | Tidak ada takaran atau kontak rahasia di lembar yang dipajang? | |

### Uji orang asing

Ujian terakhir yang murah: minta seseorang yang tidak bekerja di pabrik menceritakan ulang proses hanya dari peta. Kalau ia tersesat di satu tempat, di situ petamu masih mengandalkan sesuatu yang hanya kamu ketahui. Jangan lakukan ini dengan orang luar kalau peta memuat informasi yang sensitif.

### Menyambung ke bab berikutnya

Setiap kotak peta bisa menjadi "laci" dokumen. Buat satu tabel indeks yang menghubungkan nomor kegiatan dengan dokumen turunannya.

| Kegiatan | Dokumen turunan | Dibahas di |
|---|---|---|
| Tetapkan takaran dan warna | Kartu resep dan versi | Bab 5 |
| Leleh, tuang | SOP satu halaman | Bab 6 |
| Susunan meja dan rak | Denah dan jarak gerak | Bab 7 |
| Bahaya panas | Penilaian bahaya dan prosedur darurat | Bab 8 |
| Pesan bahan | Master data pemasok | Bab 9 |
| Semua peran | Matriks keterampilan | Bab 10 |

Tabel ini membuat kemajuan dokumentasi terlihat. Contoh angka ilustrasi terpisah: dari 14 langkah produksi, 5 sudah punya instruksi tertulis. Cakupannya 5 / 14, sekitar 36%. Jangan hanya mengejar angkanya. Lima instruksi pada langkah paling berbahaya dan paling bergantung pada satu orang lebih berharga daripada sepuluh instruksi pada langkah yang mudah.

## 4.14 Mengikuti Bahan: Peta yang Bisa Dihitung

Peta urutan menunjukkan apa yang dilakukan. Kalau di tiap kotak kamu juga mencatat berapa bahan masuk dan keluar, peta menjadi alat pemeriksaan: bahan tidak bisa lenyap begitu saja. Prinsip ini disebut **neraca bahan** (material balance): yang masuk sama dengan yang keluar sebagai produk, sisa yang dipakai lagi, sisa yang terbuang, dan yang tertinggal di alat atau stok.

Contoh angka ilustrasi terpisah untuk satu hari produksi. Masuk ke panci 26,0 kg bahan lilin, terdiri dari 24,0 kg parafin baru dan 2,0 kg lilin cacat hari sebelumnya.

| Keluar dari proses | Berat (kg) | Masuk ke mana |
|---|---|---|
| 300 batang lolos, 80 gram per batang | 24,0 | Rak kirim |
| Batang cacat | 1,2 | Dilelehkan ulang |
| Potongan dan tetesan yang dikumpulkan | 0,4 | Dilelehkan ulang |
| Menempel di panci dan alat, belum diambil | 0,3 | Tertinggal |
| Selisih yang tidak diketahui | 0,1 | Tanyakan |

```
Masuk   = 24,0 + 2,0                   = 26,0 kg
Keluar  = 24,0 + 1,2 + 0,4 + 0,3       = 25,9 kg
Selisih = 26,0 - 25,9                  =  0,1 kg
Hasil baik terhadap masukan = 24,0 / 26,0 = 92,3%
```

Selisih kecil bisa berasal dari ketelitian timbangan. Selisih besar yang berulang berarti ada kotak atau panah yang belum ada di peta: tumpahan, contoh yang diberikan ke pelanggan, batang yang dipakai sendiri, atau salah catat. Jangan langsung menuduh siapa pun. Selisih adalah pertanyaan tentang proses.

Latihan ini juga memberi dua hal yang dibutuhkan bab lain. Bab 5 memakai faktor susut untuk menghitung berapa bahan yang harus disiapkan per batch. C02 memakai angka yang sama untuk menghitung biaya per batang. Kamu cukup menimbang beberapa hari, tidak perlu selamanya.

## 4.15 Membaca Peta untuk Mencari Perbaikan

Sesudah peta as-is disetujui, barulah kamu boleh bertanya apa yang sebaiknya diubah. Empat pertanyaan yang sering disingkat **ECRS** membantu:

| Huruf | Arti | Pertanyaan pada tiap kotak | Contoh ide (ilustrasi) |
|---|---|---|---|
| E | Eliminate | Bisa dihilangkan? | Menyalin pesanan dua kali |
| C | Combine | Bisa digabung? | Periksa sekaligus saat merapikan |
| R | Rearrange | Bisa diubah urutannya? | Pasang sumbu saat parafin meleleh |
| S | Simplify | Bisa dibuat lebih mudah? | Kartu pesanan dengan kotak centang |

Urutannya disengaja. Menghilangkan langkah lebih murah daripada mempercepatnya. Tetapi hati-hati: langkah yang tampak tidak berguna kadang menjaga mutu atau keselamatan. Sebelum menghapus, tanyakan kepada pelaku untuk apa langkah itu ada. Kalau tidak ada yang tahu, coba hilangkan dalam skala kecil sambil diawasi, jangan langsung.

### Menulis peta to-be

Peta to-be digambar terpisah, dengan perubahan diberi warna atau tanda bintang. Untuk tiap perubahan, tulis tiga hal: masalah yang dijawab, cara mengetahui berhasil, dan siapa yang mencoba. Contoh ilustrasi:

| Perubahan | Masalah yang dijawab | Ukuran berhasil | Penanggung jawab |
|---|---|---|---|
| Buku pesanan sebelum konfirmasi | Pesanan terlupa | Tidak ada pesanan tanpa catatan selama 4 minggu | Dina |
| Rak "siap periksa" | Lilin tercampur | Tidak ada batch tanpa label | Karyawan kemas |

Batasi percobaan pada satu atau dua perubahan sekaligus. Kalau lima hal diubah bersamaan dan hasilnya membaik atau memburuk, kamu tidak tahu penyebabnya. Cara menguji perbaikan secara teratur dibahas di OPS2.

### Perubahan adalah urusan orang

Peta to-be yang bagus di kertas bisa gagal karena orang merasa tidak diajak. Minta karyawan memilih perubahan pertama dari daftar. Perubahan yang meringankan pekerjaan mereka sendiri punya peluang lebih besar untuk bertahan, dan keberhasilan kecil itu memudahkan percakapan berikutnya dengan ayahmu.

## Pertanyaan yang Sering Muncul

**Prosesnya berbeda tiap hari. Peta mana yang benar?** Gambar pola yang paling sering, lalu catat variasinya di tabel pengecualian. Kalau dua pola sama seringnya, mungkin itu dua proses, misalnya pesanan khusus dan produksi stok.

**Harus lengkap dulu baru dipakai?** Tidak. Versi 0.1 dengan banyak tanda tanya sudah berguna, asalkan diberi label draf.

**Apakah kegiatan kecil seperti menyapu perlu digambar?** Hanya kalau memengaruhi mutu, keselamatan, atau aliran. Membersihkan cetakan termasuk, menyapu halaman tidak.

**Bagaimana kalau ayahku tidak mau ikut sesi kertas tempel?** Gambar dari pengamatan, lalu tunjukkan satu bagian kecil dan minta dikoreksi. Banyak orang enggan diminta menyusun, tetapi cepat menunjuk yang salah.

**Perlukah membuat peta untuk setiap produk?** Tidak. Buat satu peta per **keluarga produk** yang urutannya sama, lalu catat perbedaan (warna, ukuran, kemasan) di kartu resep.

## 4.16 Menilai Mutu Sebuah Peta

### Contoh membaca peta dalam lima menit

Kalau kamu menerima peta buatan orang lain, baca dengan urutan yang tetap. Pertama, baca judul, versi, pemicu, dan akhir, supaya tahu apa yang dicakup dan apa yang tidak. Kedua, telusuri jalur normal dari atas ke bawah tanpa berhenti di cabang. Ketiga, kembali ke setiap belah ketupat dan ikuti jalur "Tidak" sampai ujungnya. Keempat, hitung perpindahan antar lajur dan tanyakan media serah terimanya. Kelima, cari lajur atau nama peran yang muncul di hampir semua keputusan.

Coba urutan itu pada swimlane Pelita Jaya di 4.6. Jalur normalnya jelas, tetapi tabel itu belum menunjukkan apa yang terjadi kalau bahan tidak lolos di baris 6, atau kalau lilin gagal diperiksa di baris 10. Itu bukan kesalahan, karena rinciannya memang disimpan di tingkat 2. Namun peta tingkat 1 sebaiknya memberi penunjuk, misalnya "lihat 6.1" atau "lihat 10.1", supaya pembaca tahu jalur itu tidak terlupa.

### Kalau peta terasa terlalu sederhana

Peta pertama yang hanya berisi enam kotak lurus biasanya menandakan bahwa yang digambar adalah cerita ringkas, bukan kenyataan. Ambil catatan pengamatanmu dan cari setiap kata "kalau", "tunggu", "cek", "ulang", dan "tanya Bapak". Tiap kata itu hampir selalu menunjuk pada keputusan, titik tunggu, pemeriksaan, pengulangan, atau ketergantungan yang belum tergambar. Sebaliknya, kalau peta terasa seperti benang kusut, jangan hapus rinciannya. Pindahkan ke tingkat 2 atau ke tabel pengecualian.

## 4.17 Studi Kasus: Pesanan Merah yang Hilang

> Kasus fiktif. Semua angka ilustrasi.

Sebuah toko memesan 300 batang lilin merah untuk acara, lewat telepon kepada Pak Hasan yang sedang menuang. Pak Hasan menjawab "bisa". Tiga hari sebelum tanggal kirim, toko menanyakan kabar. Tidak ada yang tahu pesanan itu selain Pak Hasan, yang mengira acaranya minggu depan. Pewarna merah tinggal sedikit dan pemasoknya butuh dua hari.

Akhirnya 300 batang terkirim terlambat satu hari, setelah karyawan lembur dua malam. Toko meminta potongan 10% dari nilai pesanan. Dengan harga ilustrasi Rp 4.000 per batang, nilai pesanan Rp 1.200.000 dan potongan Rp 120.000. Lembur dua orang, masing-masing 6 jam dengan upah tambahan Rp 20.000 per jam, menambah Rp 240.000. Total biaya langsung Rp 360.000, atau 30% dari nilai pesanan, belum termasuk kepercayaan pelanggan.

Dina memetakan kejadiannya. Ia menemukan empat hal:

1. Serah terima 1 ke 2 tidak pernah terjadi: pesanan berhenti di ingatan Pemilik.
2. Tidak ada kotak "cek stok bahan" sebelum konfirmasi.
3. Tanggal tidak diulang kepada pelanggan.
4. Tidak ada tempat bagi siapa pun selain Pemilik untuk melihat pesanan yang berjalan.

Usulannya kecil: satu buku pesanan dengan lima kolom (nama, jumlah dan warna, tanggal kirim, bahan cukup atau tidak, status), konfirmasi tertulis lewat pesan kepada pelanggan, dan papan sederhana di dinding. Pak Hasan setuju mencoba, dengan syarat ia boleh tetap menerima telepon, asalkan sesudah titik aman ia menyebutkannya kepada Dina untuk dicatat.

Pertanyaan diskusi: perbaikan mana yang menambah paling sedikit pekerjaan tetapi menutup paling banyak risiko? Apa yang akan membuat buku pesanan itu berhenti dipakai sesudah dua minggu, dan bagaimana mencegahnya?

## Kesalahan Umum

- **Menggambar cara yang seharusnya, bukan yang terjadi.** Selalu mulai dari as-is.
- **Tidak menetapkan batas.** Peta membengkak dan tidak selesai.
- **Terlalu rinci di tingkat 1.** Pecah ke tingkat 2.
- **Belah ketupat tanpa jalur "Tidak".** Pengetahuan paling berharga sering ada di jalur itu.
- **Lupa informasi.** Barang digambar, pesanan dan keputusan tidak.
- **Menyembunyikan pengulangan dan pekerjaan tambal sulam.** Beban kerja jadi diremehkan.
- **Memakai nama orang sebagai lajur.** Peta usang saat orang berganti.
- **Membuat sendirian di laptop.** Pelaku tidak merasa memiliki dan tidak mengoreksi.
- **Menyebar takaran rahasia di peta umum.** Rujuk kartu resep saja.
- **Tidak pernah diperbarui.** Tulis versi dan jadwal tinjau sejak awal.

## Rangkuman

Peta proses membuat cara kerja terlihat utuh. Mulailah dari batas yang jelas, lalu gunakan SIPOC untuk gambaran satu halaman, swimlane untuk urutan beserta peran dan serah terima, dan flowchart untuk rincian satu kegiatan dengan keputusan serta pengecualiannya. Sertakan aliran informasi dan pengulangan. Gambar keadaan sekarang bersama pelakunya, verifikasi dengan walkthrough dan skenario, tandai titik rawan (orang kunci, bahaya, mutu, menunggu, informasi tidak tercatat), lalu rawat dengan versi dan jadwal tinjau. Peta menjadi kerangka untuk resep, SOP, tata letak, keselamatan, dan data supplier di bab-bab berikutnya.

## Glosarium

| Istilah | Arti |
|---|---|
| Process chart | Gambar rangkaian kegiatan suatu pekerjaan |
| SIPOC | Supplier, Input, Process, Output, Customer |
| Persyaratan (requirement) | Ciri yang membuat masukan atau keluaran dapat diterima |
| Flowchart | Diagram urutan kegiatan dan keputusan |
| Swimlane | Diagram dengan lajur per peran |
| Serah terima (handoff) | Perpindahan barang, informasi, atau keputusan antar peran |
| Happy path | Jalur normal ketika semua berjalan baik |
| Rework | Pekerjaan yang dikerjakan ulang |
| As-is dan to-be | Keadaan sekarang dan rancangan perbaikan |
| Walkthrough | Menelusuri peta di lapangan dengan kasus nyata |
| Lead time pesanan | Waktu dari pesanan masuk sampai barang diterima |
| Service blueprint | Peta yang memisahkan yang dilihat pelanggan dan yang tidak |

## Soal Latihan

### Bagian A: Konsep

1. Apa pertanyaan yang dijawab SIPOC, flowchart, dan swimlane?
2. Mengapa SIPOC lebih mudah diisi mulai dari kolom Process?
3. Mengapa lajur sebaiknya memakai peran, bukan nama orang?
4. Apa bahaya mencampur as-is dan to-be dalam satu peta?
5. Sebutkan empat pertanyaan yang diajukan pada setiap serah terima.
6. Mengapa jalur "Tidak" pada keputusan sering berisi pengetahuan tacit?

### Bagian B: Hitungan dan Penerapan

Semua angka ilustrasi terpisah.

7. Dari 2.000 batang yang dicetak, tingkat cacat tetap 5% dan semua cacat dicetak ulang sampai lolos. Dengan rumus 1 / (1 - p), berapa total cetakan yang diperlukan untuk memperoleh 2.000 batang lolos?
8. Lead time sebuah pesanan: konfirmasi 0,5 hari, menunggu bahan 4 hari, antre 1,5 hari, produksi 2 hari, kirim 2 hari. Hitung totalnya, porsi menunggu bahan, dan total baru kalau stok bahan tersedia.
9. Hitung skor (dampak x kemungkinan) dan urutkan: A (4, 2), B (3, 5), C (5, 1), D (2, 3). D melibatkan api terbuka dekat kertas kemasan. Apakah urutan skor cukup untuk memutuskan? Jelaskan.
10. Gambar flowchart (dengan teks) untuk kegiatan "memeriksa dan mengemas lilin", termasuk minimal dua keputusan dan satu jalur pengulangan.

### Bagian C: Kasus

11. Buat SIPOC untuk usaha katering rumahan yang menerima pesanan nasi kotak. Sertakan minimal satu masukan berupa informasi dan satu keluaran yang tidak diinginkan.
12. Susun swimlane (bentuk tabel) untuk alur Studio Kanvas dari permintaan perubahan klien sampai rilis, dengan lajur Klien, Koordinator, Pengembang, dan Penguji. Tandai serah terima yang paling berisiko.
13. Saat memetakan, ayahmu berkata warna selalu dicek sebelum tuang, tetapi dari tiga batch yang kamu amati, dua tidak dicek. Apa yang kamu tulis di peta, dan bagaimana kamu membicarakannya?

## Tugas Lapangan: Peta Pabrik Versi 1

Kira-kira dua minggu, memakai hasil magang dari bab 3.

1. Tulis satu kalimat tujuan peta dan tetapkan pemicu serta akhirnya.
2. Susun SIPOC satu halaman, lengkap dengan persyaratan untuk minimal empat masukan atau keluaran.
3. Adakan sesi kertas tempel bersama pelaku, lalu buat swimlane tingkat 1 dari bahan baku sampai pengiriman.
4. Pilih satu kegiatan paling rawan dan buat flowchart tingkat 2 beserta tabel pengecualian.
5. Buat tabel serah terima dan tabel aliran informasi.
6. Lakukan walkthrough dengan satu pesanan nyata dan skenario "ahli tidak ada dua hari".
7. Tandai titik rawan, beri skor, dan pilih satu perbaikan kecil untuk dibicarakan, belum untuk langsung dijalankan.

Kirim peta (takaran dan nama pemasok disamarkan) beserta daftar pertanyaan terbuka kepada Claude sebagai dosen. Simpan foto dinding aslinya: kamu akan memakainya lagi saat menyusun resep di bab 5 dan SOP di bab 6.

## Bacaan Lanjutan

- Geary A. Rummler dan Alan P. Brache, *Improving Performance: How to Manage the White Space on the Organization Chart*.
- Michael L. George dan rekan, *The Lean Six Sigma Pocket Toolbook*.
- Karen Martin dan Mike Osterling, *Value Stream Mapping*. Untuk pendalaman di OPS2.
- G. Lynn Shostack, "Designing Services That Deliver", *Harvard Business Review*, 1984.

Di bab 5 kamu akan mengisi kotak yang paling sensitif di peta ini: formulasi dan resep produk, takaran per batch, toleransi, dan pengendalian versi.
