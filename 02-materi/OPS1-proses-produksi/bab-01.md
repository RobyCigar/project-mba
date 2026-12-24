# Bab 1. Anatomi Sistem Produksi

> OPS1 Proses Produksi dan Dokumentasi Pengetahuan. Bab pembuka. Berguna kalau kamu sudah membaca C07 Operations Management bab 1 dan 2, tetapi tidak wajib. Semua angka tentang pabrik lilin di bab ini adalah **angka ilustrasi**.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menggambarkan sebuah usaha produksi sebagai sistem dengan input, proses, output, umpan balik, dan lingkungan.
2. Membedakan sumber daya yang diubah dari sumber daya yang mengubah.
3. Membuat neraca bahan sederhana untuk satu batch dan menghitung rendemennya.
4. Membedakan proses proyek, job shop, batch, lini, dan kontinu berdasarkan volume, variasi, dan cara kerja.
5. Menjelaskan mengapa pabrik lilin kecil pada dasarnya adalah proses batch, dan bagian mana yang menyimpang dari pola itu.
6. Membaca pengaruh waktu persiapan (setup), ukuran batch, dan peralatan bersama terhadap hasil produksi.

Kalau di akhir bab kamu bisa berdiri di tengah ruang produksi lalu menjelaskan apa yang masuk, apa yang terjadi, apa yang keluar, dan di mana kerja biasanya tersendat, tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Siapkan waktu sekitar satu minggu, 8 sampai 10 jam. Baca 1.1 sampai 1.5 dalam satu duduk, lalu berhenti dan gambar sistem produksi pabrikmu di selembar kertas, sekasar apa pun. Setelah itu baca sisanya dan perbaiki gambarmu. Kerjakan soal tanpa melihat kunci.

Ada satu hal yang perlu kamu ingat sejak awal. Kamu datang ke pabrik sebagai penerus yang sedang belajar, bukan sebagai auditor. Ayahmu sudah menjalankan sistem ini, mungkin bertahun-tahun, tanpa pernah menyebutnya "sistem". Istilah di bab ini adalah alat bantu untukmu melihat, bukan bahan untuk menceramahi siapa pun.

## 1.1 Mengapa Mulai dari Anatomi

Orang yang baru masuk ke pabrik biasanya melihat benda: panci, kompor, cetakan, karung parafin, botol pewarna, tumpukan kardus. Orang yang sudah lama di sana melihat urutan: "kalau yang ini sudah cair, yang itu harus sudah siap". Kamu perlu melihat keduanya sekaligus, ditambah satu lapisan lagi, yaitu hubungan antar bagian.

Misalkan ada keluhan, "Pesanan minggu ini terlambat." Kalau yang kamu lihat hanya benda dan orang, kesimpulan yang mudah muncul adalah karyawan kurang cepat atau peralatan kurang banyak. Kalau kamu melihat sistem, pertanyaannya menjadi lain. Apakah bahan datang terlambat? Apakah cetakan masih terisi lilin dari pesanan sebelumnya? Apakah ada pergantian warna yang tidak direncanakan? Apakah pesanan diterima tanpa memeriksa beban kerja? Setiap pertanyaan menunjuk ke bagian sistem yang berbeda, dan jawabannya menghasilkan tindakan yang berbeda pula.

**Sistem** adalah sekumpulan bagian yang saling bergantung dan bekerja untuk satu tujuan. Kata kuncinya adalah saling bergantung. Memperbaiki satu bagian tanpa memperhatikan bagian lain bisa tidak menghasilkan apa-apa, bahkan memperburuk keadaan. Membeli panci yang lebih besar, misalnya, tidak menambah jumlah lilin jadi kalau cetakannya tetap sama. Yang bertambah hanyalah lilin cair yang menunggu.

**Sistem produksi** (production system) adalah sistem yang mengubah sumber daya menjadi barang atau jasa yang bernilai bagi pelanggan. Pabrik lilin, dapur katering, bengkel, klinik, dan tim software semuanya sistem produksi. Bedanya ada pada apa yang diubah dan bagaimana cara mengubahnya.

## 1.2 Input, Proses, Output

Model paling dasar untuk membaca sistem produksi adalah tiga kotak berurutan, ditambah panah balik.

```
Lingkungan (pelanggan, supplier, cuaca, aturan, keluarga)

   INPUT  ->  PROSES TRANSFORMASI  ->  OUTPUT
     ^                                    |
     |-------- UMPAN BALIK ---------------|
```

### Dua jenis input

Tidak semua input diperlakukan sama. Ada gunanya membedakan dua kelompok.

**Sumber daya yang diubah** (transformed resources) adalah hal yang bentuk, sifat, tempat, atau keadaannya berubah selama proses. Di pabrik lilin ini berarti parafin atau lilin dasar lain, sumbu, pewarna, pewangi bila ada, dan kemasan. Informasi pesanan juga diubah: dari permintaan pelanggan menjadi jadwal kerja dan nota kirim.

**Sumber daya yang mengubah** (transforming resources) adalah hal yang melakukan atau memungkinkan perubahan tetapi tidak menjadi bagian dari produk. Contohnya karyawan, panci, sumber panas, cetakan, rak pendingin, ruangan, listrik, gas, dan pengetahuan.

Perbedaan ini berguna karena cara mengelolanya berbeda. Bahan dikelola dengan persediaan: berapa stoknya, kapan dipesan lagi. Peralatan dan orang dikelola dengan kapasitas dan keterampilan: berapa jam tersedia, siapa bisa apa. Kalau keduanya dicampur, kamu mudah salah obat.

Perhatikan bahwa pengetahuan masuk daftar. Takaran pewarna, tanda bahwa lilin sudah siap tuang, cara menangani cetakan yang lengket, dan nomor supplier yang bisa dimintai tolong saat stok habis adalah sumber daya produksi yang sama nyatanya dengan panci. Bedanya, panci bisa kamu hitung saat stok opname, sedangkan pengetahuan tidak terlihat sampai orang yang menyimpannya tidak ada. Bab 2 membahas ini khusus.

### Proses transformasi

**Proses** adalah rangkaian kegiatan yang mengubah input menjadi output. Transformasi bisa berupa:

- Perubahan bentuk atau sifat fisik, misalnya padatan dilelehkan, dicampur, lalu dipadatkan lagi dalam bentuk baru.
- Perubahan tempat, misalnya pengiriman.
- Penyimpanan, misalnya gudang.
- Perubahan informasi, misalnya pesanan lisan menjadi catatan tertulis.

Di dalam proses ada kegiatan yang benar-benar menambah nilai dan ada yang sekadar terjadi karena cara kerja saat ini. Menuang lilin ke cetakan menambah nilai. Berjalan bolak-balik mencari sumbu tidak. Membedakan keduanya adalah urusan peta proses (bab 4) dan lean (OPS2 bab 7). Di bab ini cukup kamu sadari bahwa proses tidak sama dengan daftar kesibukan.

### Output yang diinginkan dan tidak diinginkan

Output yang diinginkan adalah lilin yang sesuai pesanan, dalam kemasan yang benar, di waktu yang dijanjikan. Ada tiga hal dalam kalimat itu: barangnya, kemasannya, waktunya. Lilin bagus yang datang setelah acara pelanggan selesai bukan output yang berhasil.

Output yang tidak diinginkan juga lahir dari proses yang sama: lilin retak, warna belang, sumbu miring, bahan tumpah, sisa potongan, asap, panas, limbah kemasan, kelelahan, dan kadang cedera. Jangan menganggapnya kecelakaan yang datang dari luar. Selama prosesnya sama, output sampingannya akan terus muncul dengan pola yang kurang lebih sama.

### Umpan balik

**Umpan balik** (feedback) adalah informasi tentang output yang dikembalikan untuk menyesuaikan input atau proses. Contohnya pelanggan mengeluh warna kiriman kedua lebih muda daripada kiriman pertama, lalu takaran pewarna diperiksa dan dicatat.

Umpan balik punya dua sifat yang menentukan mutunya: cepat atau lambat, dan spesifik atau kabur. Karyawan yang melihat sumbu miring saat lilin masih lunak bisa langsung membetulkannya. Kalau baru diketahui saat dikemas, lilin itu harus dilelehkan ulang. Kalau baru diketahui dari pelanggan, kamu kehilangan barang, ongkos kirim, dan sebagian kepercayaan. Keluhan "lilinnya jelek" hampir tidak bisa ditindaklanjuti. Keluhan "12 dari 100 batang patah di kardus baris bawah" bisa.

Di usaha keluarga, umpan balik sering berhenti di satu orang. Pelanggan bicara ke pemilik, pemilik menyesuaikan sesuatu di kepalanya, dan karyawan tidak pernah tahu kenapa cara kerjanya berubah. Sistemnya belajar, tetapi hanya lewat satu pintu.

### Lingkungan

Sistem produksi tidak hidup sendiri. Supplier menentukan kapan bahan ada dan seberapa seragam mutunya. Pelanggan menentukan pola permintaan. Cuaca dapat memengaruhi pendinginan dan penyimpanan, seberapa besar pengaruhnya di tempatmu perlu kamu amati sendiri. Aturan soal izin, keselamatan, pajak, dan limbah membatasi apa yang boleh dilakukan (cek yang terbaru). Keluarga juga bagian lingkungan: acara keluarga, kondisi kesehatan orang tua, dan kebutuhan kas rumah tangga bisa mengubah jadwal produksi.

Kamu tidak bisa mengendalikan lingkungan, tetapi bisa memutuskan seberapa banyak bantalan yang disiapkan terhadapnya, berupa stok cadangan, waktu longgar, atau supplier kedua.

## 1.3 Batas Sistem dan Tingkatannya

Sebelum menganalisis, tentukan batasnya. **Batas sistem** (system boundary) adalah garis yang memisahkan apa yang kamu anggap bagian dari sistem dan apa yang dianggap lingkungan. Batas bukan fakta alam. Kamu yang memilihnya sesuai pertanyaan yang ingin dijawab.

Kalau pertanyaannya "mengapa banyak lilin retak", batas yang masuk akal mungkin mulai dari bahan disiapkan sampai lilin dilepas dari cetakan. Kalau pertanyaannya "mengapa pelanggan menunggu lama", batasnya harus lebih lebar, mulai dari pesanan diterima sampai barang sampai. Batas yang terlalu sempit membuat penyebab berada di luar pandanganmu. Batas yang terlalu lebar membuat analisis tidak selesai-selesai.

Sistem juga bertingkat. Contoh tiga tingkat:

| Tingkat | Contoh di pabrik lilin | Pertanyaan khas |
| --- | --- | --- |
| Usaha | Dari pesanan masuk sampai uang diterima | Pesanan apa yang layak diterima? |
| Proses | Membuat satu batch lilin | Di mana batch paling lama menunggu? |
| Operasi | Menuang ke satu set cetakan | Bagaimana supaya tumpahan berkurang? |

Orang yang terbiasa memimpin sering nyaman di tingkat usaha. Pengetahuan ayahmu kemungkinan besar paling kaya di tingkat operasi. Tugasmu selama matkul ini adalah menghubungkan ketiganya.

## 1.4 Neraca Bahan: Apa yang Masuk Harus Ada Jejaknya

Satu alat sederhana yang sangat membuka mata adalah **neraca bahan** (material balance). Prinsipnya: berat yang masuk sama dengan berat yang keluar dalam segala bentuk, ditambah yang masih tertinggal di dalam proses. Bahan tidak lenyap begitu saja. Kalau ada selisih yang tidak bisa dijelaskan, itu tanda ada yang belum kamu lihat atau timbanganmu yang keliru.

Ini mirip dengan neraca di akuntansi dalam satu hal, yaitu keduanya memaksa catatanmu konsisten. Bedanya, satuannya kilogram, bukan rupiah.

### Contoh satu batch (angka ilustrasi terpisah)

Pelita Jaya, usaha fiktif milik Pak Hasan, membuat satu batch lilin merah. Dina, anaknya, menimbang semua yang bisa ditimbang. Target per batang 200 gram. Berat sumbu diabaikan supaya hitungan sederhana.

| Masuk | Berat (kg) | Keluar | Berat (kg) |
| --- | --- | --- | --- |
| Parafin baru | 20,8 | Lilin baik, 94 batang | 18,8 |
| Pewarna dan aditif | 0,2 | Lilin cacat, 6 batang | 1,2 |
| | | Potongan perapian | 0,6 |
| | | Tumpahan, kerak panci, tak terukur | 0,4 |
| **Total** | **21,0** | **Total** | **21,0** |

**Rendemen** (yield) adalah bagian dari bahan masuk yang menjadi produk baik.

```
Rendemen sekali jalan = berat lilin baik / berat bahan masuk
                      = 18,8 / 21,0 = 89,5%
```

Lilin cacat dan potongan bisa dilelehkan ulang. Kalau seluruh 1,8 kg itu benar-benar dipakai lagi pada batch berikutnya, bahan yang benar-benar habis hanya 19,2 kg.

```
Rendemen bahan bersih = 18,8 / (21,0 - 1,8) = 97,9%
```

Kedua angka benar, tetapi menjawab pertanyaan berbeda. Angka bersih menunjukkan seberapa banyak bahan yang hilang permanen. Angka sekali jalan menunjukkan seberapa banyak kerja yang harus diulang. Kalau kamu hanya melihat 97,9%, kamu akan menyimpulkan pabrik ini sangat efisien, padahal hampir sepersepuluh bahan dilelehkan, ditunggu, dan ditangani dua kali. Panas, waktu, dan tempat di cetakan yang dipakai untuk 1,8 kg itu tidak kembali.

Ada catatan lain. Bahan leleh ulang tidak selalu setara dengan bahan baru, apalagi kalau berwarna. Potongan merah tidak bisa begitu saja masuk ke batch putih. Jadi tanyakan pada orang yang mengerjakan: sisa ini sebenarnya dipakai untuk apa, dan berapa yang akhirnya menumpuk di pojok?

### Cara melakukannya tanpa mengganggu

Kamu tidak perlu menimbang dengan ketelitian laboratorium. Cukup timbangan yang sama, wadah yang beratnya sudah diketahui, dan satu lembar catatan. Lakukan pada dua atau tiga batch. Jelaskan kepada karyawan bahwa yang diukur adalah prosesnya, bukan orangnya. Kalau mereka merasa diawasi, cara kerja hari itu akan berbeda dari biasanya dan datamu tidak berguna.

## 1.5 Volume dan Variasi

Sebelum menamai jenis proses, pahami dua sumbu yang menentukannya.

**Volume** adalah jumlah unit sejenis yang dibuat dalam satu periode. **Variasi** adalah banyaknya jenis yang berbeda, dari sisi bentuk, ukuran, warna, bahan, kemasan, atau cara kerja.

Keduanya cenderung berlawanan. Volume tinggi memberi alasan untuk membangun peralatan khusus dan urutan kerja tetap, karena ongkosnya terbagi ke banyak unit. Variasi tinggi menuntut peralatan serbaguna dan orang yang terampil memutuskan, karena pekerjaan berubah-ubah.

Variasi perlu dihitung dengan jujur. Pabrik yang berkata "kami cuma buat lilin" bisa saja punya 3 ukuran, 5 warna, dan 2 jenis kemasan. Secara teori itu 30 kombinasi. Tidak semua kombinasi itu memengaruhi produksi dengan cara yang sama. Ganti kemasan hampir tidak mengganggu panci. Ganti warna bisa memaksa panci dibersihkan. Ganti ukuran memaksa ganti cetakan. Jadi pertanyaan yang lebih berguna adalah: variasi mana yang membuat proses harus berhenti dan diatur ulang?

| Jenis variasi | Contoh | Titik terdampak | Ongkos ganti |
| --- | --- | --- | --- |
| Kemasan | Plastik polos atau label pembeli | Pengemasan | Kecil |
| Warna | Putih, merah, kuning | Pelelehan dan penuangan | Sedang sampai besar |
| Ukuran | Kecil, sedang, besar | Cetakan dan sumbu | Sedang |
| Bentuk khusus | Lilin hias pesanan | Hampir seluruh proses | Besar |

Isi tabel ini adalah dugaan umum. Verifikasi di pabrikmu sendiri.

## 1.6 Jenis-Jenis Proses

Berdasarkan volume, variasi, dan cara aliran kerja, proses produksi biasanya dikelompokkan menjadi lima. Batasnya tidak tajam. Anggap ini sebagai titik-titik pada satu garis.

### Proyek

**Proses proyek** menghasilkan sesuatu yang unik, biasanya besar, dengan awal dan akhir yang jelas. Contoh: membangun rumah, menyelenggarakan konferensi, membuat aplikasi khusus untuk satu klien. Sumber daya berkumpul untuk pekerjaan itu lalu bubar. Kunci pengelolaannya adalah urutan tugas, tenggat, dan perubahan permintaan.

### Job shop

**Job shop** membuat banyak jenis barang dalam jumlah kecil, sering sesuai pesanan. Peralatan dikelompokkan menurut fungsi, dan tiap pesanan bisa menempuh jalur berbeda. Contoh: bengkel bubut, penjahit pesanan, percetakan kecil untuk pekerjaan khusus. Kekuatannya fleksibilitas. Kelemahannya jadwal yang rumit, antrean di alat tertentu, dan ketergantungan pada orang terampil.

### Batch

**Proses batch** membuat barang per kelompok. Satu kelompok diproses bersama melalui suatu tahap, lalu alat disiapkan untuk kelompok berikutnya yang mungkin berbeda. Contoh: roti, sablon kaus, sambal botolan, banyak produk kosmetik rumahan, dan sebagian besar pembuatan lilin cetak. Produknya berulang tetapi tidak cukup banyak atau seragam untuk dibuat tanpa henti.

### Lini

**Proses lini** (line process atau mass production) menyusun stasiun kerja berurutan mengikuti langkah produk. Unit mengalir satu per satu atau dalam jumlah sangat kecil dari stasiun ke stasiun dengan ritme yang diseimbangkan. Contoh yang paling dikenal adalah perakitan kendaraan, termasuk yang dikembangkan Toyota menjadi sistem produksinya. Kekuatannya keluaran tinggi dan biaya per unit rendah. Kelemahannya kaku, mahal diubah, dan satu stasiun berhenti bisa menghentikan semuanya.

### Kontinu

**Proses kontinu** mengalirkan bahan terus-menerus tanpa unit yang terpisah sampai tahap akhir. Contoh: kilang minyak, pembangkit listrik, pengolahan air. Investasinya besar dan produknya sangat seragam.

### Perbandingan

| Jenis | Volume | Variasi | Peralatan | Peran orang | Masalah khas |
| --- | --- | --- | --- | --- | --- |
| Proyek | Satu per satu | Sangat tinggi | Dirakit sesuai kebutuhan | Ahli, banyak koordinasi | Tenggat dan lingkup bergeser |
| Job shop | Rendah | Tinggi | Serbaguna | Terampil, banyak memutuskan | Antrean dan jadwal |
| Batch | Sedang | Sedang | Serbaguna sampai semi khusus | Menjalankan resep dan mengganti setelan | Setup dan barang menunggu |
| Lini | Tinggi | Rendah | Khusus | Tugas berulang | Keseimbangan stasiun dan henti mesin |
| Kontinu | Sangat tinggi | Sangat rendah | Sangat khusus | Memantau dan merawat | Gangguan yang menghentikan seluruh aliran |

### Matriks produk dan proses

Robert Hayes dan Steven Wheelwright mempopulerkan cara berpikir yang dikenal sebagai **product-process matrix**: susunan produk (dari sangat beragam bervolume kecil sampai seragam bervolume besar) sebaiknya cocok dengan jenis proses (dari job shop sampai kontinu). Perusahaan yang berada jauh dari garis kecocokan itu membayar harganya. Memakai lini untuk produk yang berubah tiap hari berarti sering berhenti untuk mengatur ulang. Memakai cara job shop untuk ratusan ribu barang seragam berarti membayar tenaga terampil untuk pekerjaan yang bisa dibakukan.

Matriks ini alat bantu berpikir, bukan hukum. Teknologi yang membuat pergantian cepat bisa memungkinkan variasi tinggi dengan biaya lebih rendah. Meski begitu, pertanyaannya tetap berguna: apakah cara kerja kita cocok dengan campuran pesanan kita sekarang, dan dengan campuran yang kita inginkan dua tahun lagi?

## 1.7 Anatomi Sebuah Batch

Karena batch adalah inti pabrik lilin, kita bedah lebih dalam.

### Setup dan run

Setiap batch punya dua macam waktu. **Waktu persiapan** (setup time) dikeluarkan sekali per batch, berapa pun isinya: membersihkan panci, menyiapkan cetakan, menimbang pewarna, mencocokkan contoh warna. **Waktu proses per unit** (run time) dikeluarkan untuk tiap batang: memasang sumbu, menuang, melepas, merapikan.

```
Waktu kerja per batang = (waktu setup / ukuran batch) + waktu proses per batang
```

Angka ilustrasi terpisah: setup 30 menit kerja dan proses 1,5 menit per batang.

| Ukuran batch | Bagian setup per batang | Waktu kerja per batang |
| --- | --- | --- |
| 25 | 1,2 menit | 2,7 menit |
| 100 | 0,3 menit | 1,8 menit |
| 400 | 0,075 menit | 1,575 menit |

Batch besar menyebar setup ke lebih banyak batang. Tetapi batch besar juga berarti lebih banyak stok, uang tertahan, ruang terpakai, dan jika ada kesalahan takaran, lebih banyak barang yang salah sekaligus. Menaikkan batch dari 25 ke 100 menghemat 0,9 menit per batang. Menaikkannya lagi ke 400 hanya menghemat 0,225 menit. Jalan lain yang sering lebih baik adalah memperpendek setup itu sendiri, misalnya dengan menyiapkan timbangan pewarna sebelum panci kosong, atau menyusun urutan warna dari muda ke tua supaya pembersihan lebih ringan. Uji dulu apakah urutan itu benar-benar aman untuk mutu warnamu.

### Barang menunggu

**Work in process** (WIP) adalah barang yang sudah mulai dikerjakan tetapi belum selesai: lilin di cetakan, lilin yang menunggu dirapikan, lilin yang menunggu dikemas. Proses batch cenderung menumpuk WIP, karena satu kelompok harus selesai di satu tahap sebelum pindah.

Perhatikan bahwa sebagian menunggu memang perlu. Lilin harus memadat. Itu bagian dari transformasi. Yang perlu dicermati adalah menunggu yang terjadi karena orangnya sedang mengerjakan hal lain atau alat berikutnya penuh. Di lantai pabrik keduanya tampak sama: lilin diam.

Waktu yang dilalui satu batch dari awal sampai selesai disebut **lead time** atau flow time produksi. Jangan menyamakannya dengan jumlah jam kerja. Satu batch bisa hanya butuh beberapa jam kerja tetapi baru selesai besok. C07 bab 2 dan 3 membahas pengukurannya lebih rinci.

### Identitas batch

Keuntungan batch yang sering terlewat adalah **ketertelusuran** (traceability). Karena barang dibuat per kelompok, tiap kelompok bisa diberi nomor. Kalau ada keluhan, kamu bisa mencari tahu lilin itu dibuat kapan, memakai bahan dari kiriman mana, dengan takaran berapa, dan oleh siapa.

Ini tidak butuh software. Cukup **kartu batch**, selembar kertas yang berjalan bersama barangnya.

| Isian | Contoh (ilustrasi) |
| --- | --- |
| Nomor batch | 270115-01 (tahun, bulan, tanggal, urutan) |
| Produk dan warna | Lilin batang 200 g, merah |
| Jumlah cetakan diisi | 100 |
| Bahan dan berat | Parafin kiriman tanggal 8, 20,8 kg; pewarna dan aditif 0,2 kg |
| Dikerjakan oleh | Nama karyawan |
| Hasil baik dan cacat | 94 baik, 6 cacat (4 retak, 2 belang) |
| Catatan | Cetakan nomor 17 lengket |

Kartu seperti ini adalah benih dari hampir semua yang akan kamu bangun nanti: resep (bab 5), SOP (bab 6), data supplier (bab 9), dan data cacat di OPS2.

## 1.8 Posisi Pabrik Lilin: Proses Batch

Sekarang terapkan ke pabrik lilin kecil.

### Mengapa batch

Alasannya ada pada sifat prosesnya. Bahan dilelehkan dalam satu wadah, sehingga satu lelehan secara alami menjadi satu kelompok. Satu lelehan umumnya satu warna. Cetakan diisi berurutan lalu harus ditunggu bersama. Peralatan yang sama dipakai bergantian untuk produk berbeda. Permintaan berulang tetapi tidak cukup besar dan seragam untuk membenarkan mesin yang berjalan tanpa henti.

### Aliran satu batch

Berikut gambaran umum, bukan petunjuk pembuatan lilin:

1. Terima pesanan atau putuskan membuat stok.
2. Siapkan bahan, sumbu, dan cetakan.
3. Lelehkan bahan.
4. Campur pewarna dan aditif sesuai takaran.
5. Tuang ke cetakan.
6. Dinginkan sampai cukup padat.
7. Lepas, rapikan, periksa.
8. Leleh ulang yang cacat bila memungkinkan.
9. Kemas, simpan, atau kirim.

Lilin cair panas dan uapnya berisiko menimbulkan luka bakar dan kebakaran. Jangan mencoba menentukan suhu atau cara pemanasan dari bab ini. Keselamatan dibahas di bab 8, dan sebelum itu ikuti orang yang berpengalaman serta petunjuk dari pemasok bahan.

### Tidak seluruhnya batch

Pabrik nyata sering campuran:

- Lilin standar putih yang laku sepanjang tahun bisa dibuat berulang dalam batch besar, mendekati ritme lini pada tahap pengemasan.
- Lilin hias bentuk khusus untuk satu pelanggan lebih mirip job shop.
- Menyiapkan acara besar dengan ribuan suvenir sekali jadi bisa terasa seperti proyek kecil.

Ini bukan masalah. Yang jadi masalah adalah kalau semua diperlakukan sama. Pesanan hias yang rumit diselipkan di tengah produksi standar tanpa dijadwalkan akan merusak keduanya. Metode produksi tidak perlu tunggal, tetapi harus disadari.

### Stok atau pesanan

Jenis proses terkait dengan kapan produksi dipicu. Membuat untuk stok cocok untuk produk standar, membuat sesuai pesanan cocok untuk produk khusus. Pembahasan lengkapnya ada di C07 bab 1. Untuk anatomi, cukup catat bahwa pemicu produksi adalah input informasi, dan perlu jelas siapa yang memutuskan.

## 1.9 Sumber Daya Bersama dan Titik Sempit

Dalam proses batch, beberapa tahap memakai orang dan alat yang sama. Keluaran seluruh sistem dibatasi oleh tahap yang kapasitasnya paling kecil, yang disebut **bottleneck** atau titik sempit.

Contoh angka ilustrasi terpisah untuk satu hari kerja 480 menit, dengan batch 100 batang:

| Tahap | Dasar hitungan | Kapasitas per hari (batang) |
| --- | --- | --- |
| Pelelehan | 1 panci, 60 menit per 100 batang | 800 |
| Cetakan | 1 set isi 100, terpakai 290 menit per siklus | sekitar 165 |
| Perapian | 2 orang, 1,5 menit per batang | 640 |
| Pengemasan | 1 orang, 1 menit per batang | 480 |

Kapasitas cetakan dihitung dari 480 dibagi 290, dikali 100. Angka 165 adalah rata-rata teoretis. Dalam satu hari kamu tidak bisa menjalankan 1,65 siklus secara utuh, tetapi siklus bisa menyeberang ke hari berikutnya kalau cara kerja dan keselamatannya memungkinkan.

Cetakan adalah titik sempit. Panci yang lebih besar tidak menambah satu batang pun. Menambah satu set cetakan menaikkan kapasitas tahap itu menjadi sekitar 331 batang, dan cetakan tetap titik sempit. Set ketiga menaikkannya ke sekitar 497, lalu titik sempit pindah ke pengemasan di 480.

Pelajarannya ada dua. Pertama, tanyakan "apa yang membatasi" sebelum membeli alat. Kedua, titik sempit bisa berpindah, jadi hitungan perlu diulang setelah ada perubahan. Perlu diingat bahwa tabel ini menyederhanakan banyak hal: orang yang sama bisa merangkap tahap, dan jeda serta gangguan tidak dihitung. Teori lengkapnya ada di C07 bab 3.

## 1.10 Aliran Informasi yang Menggerakkan Sistem

Bahan tidak bergerak sendiri. Ada keputusan di baliknya: apa yang dibuat, berapa, kapan, dengan resep mana. Gambar anatomimu belum lengkap tanpa **aliran informasi**.

Untuk pabrik kecil, lacak pertanyaan berikut:

| Keputusan | Siapa memutuskan sekarang | Informasinya disimpan di mana |
| --- | --- | --- |
| Terima atau tolak pesanan | | |
| Apa yang dibuat hari ini | | |
| Takaran warna | | |
| Kapan memesan bahan | | |
| Lilin mana yang dianggap layak jual | | |

Kalau kolom kedua selalu berisi nama yang sama dan kolom ketiga berisi "di kepala", kamu baru saja menemukan alasan utama mengapa matkul ini ada.

## 1.11 Sistem Produksi di Usaha Software dan Media

Anatomi ini tidak hanya untuk barang fisik. Studio Kanvas, usaha software fiktif beranggotakan tiga orang, juga punya input (permintaan klien, desain, waktu tim, server), proses (analisis, coding, pengujian, rilis), output (fitur yang berjalan, juga bug dan dokumentasi yang tertinggal), dan umpan balik (laporan pengguna).

Jenis prosesnya bisa dibaca serupa. Aplikasi khusus untuk satu klien adalah proyek. Antrean permintaan perbaikan kecil dari banyak klien menyerupai job shop. Produksi konten media mingguan dengan format tetap, yang dikerjakan per kelompok (menulis empat naskah sekaligus, lalu merekam sekaligus), adalah batch. Pipeline otomatis dari kode ke rilis menyerupai lini.

Perbedaan penting: WIP di software tidak terlihat di lantai. Pekerjaan setengah jadi bersembunyi di cabang kode, draf, dan daftar tugas. Itu membuatnya lebih mudah menumpuk tanpa disadari.

## 1.12 Membaca Gejala Lewat Anatomi

Anatomi paling berguna ketika ada masalah. Daripada langsung menebak penyebab, telusuri bagian sistem satu per satu: input, proses, sumber daya yang mengubah, informasi, lingkungan. Urutan ini tidak menjamin jawaban, tetapi mencegahmu berhenti di dugaan pertama.

| Gejala | Pertanyaan tentang input | Pertanyaan tentang proses | Pertanyaan tentang informasi | Pertanyaan tentang lingkungan |
| --- | --- | --- | --- | --- |
| Warna tidak seragam | Apakah pewarna dari kiriman atau merek berbeda? | Apakah takaran ditimbang atau dikira-kira? | Adakah contoh warna acuan? | Apakah penilaian dilakukan di cahaya yang sama? |
| Pesanan terlambat | Apakah bahan atau sumbu pernah habis? | Di tahap mana batch paling lama diam? | Siapa menjanjikan tanggal, dan melihat apa? | Apakah ada lonjakan musiman? |
| Banyak retak | Apakah komposisi bahan berubah? | Apakah waktu dan tempat pendinginan berubah? | Apakah cacat dicatat per batch? | Apakah udara ruang berbeda dari biasanya? |
| Kas menipis padahal ramai | Apakah bahan dibeli jauh lebih banyak dari kebutuhan? | Apakah WIP dan stok jadi menumpuk? | Apakah pesanan tempo dicatat? | Apakah pelanggan membayar lebih lambat? |

Baris terakhir sengaja dimasukkan. Masalah produksi sering muncul sebagai masalah uang, dan sebaliknya. Stok yang menumpuk di rak adalah kas yang berubah bentuk, seperti yang kamu pelajari di akuntansi.

### Contoh penelusuran singkat

Misalkan Dina menemukan bahwa lilin merah minggu ini lebih muda daripada minggu lalu (ilustrasi). Ia tidak langsung menyimpulkan karyawan salah menimbang. Kartu batch menunjukkan takarannya sama. Bahan dasarnya juga sama. Tetapi catatan supplier menunjukkan pewarna datang dalam kemasan baru. Ini belum membuktikan apa pun. Dina lalu meminta uji kecil: satu contoh dengan pewarna sisa kiriman lama dan satu dengan kiriman baru, dikerjakan oleh orang yang sama, dibandingkan di tempat yang sama. Hasil uji, bukan jabatan atau tebakan siapa pun, yang menentukan langkah berikutnya. Cara merancang uji semacam ini dengan lebih rapi ada di OPS2 bab 8.

## 1.13 Variasi di Dalam Proses

Sampai sini "variasi" berarti banyaknya jenis produk. Ada makna kedua yang sama penting: **variabilitas**, yaitu naik turunnya hal yang sama dari waktu ke waktu. Dua batch produk yang sama bisa berbeda lama dinginnya, jumlah cacatnya, atau beratnya. Pesanan bisa datang sepi lalu menumpuk.

Variabilitas penting karena rencana yang dibuat dari angka rata-rata sering meleset. Kalau rata-rata satu tahap makan 60 menit tetapi kadang 40 dan kadang 100, tahap sesudahnya akan bergantian menganggur dan kebanjiran. Ada tiga cara umum menghadapinya:

- Mengurangi sumbernya, misalnya takaran ditimbang dan urutan kerja disepakati.
- Menyediakan bantalan berupa waktu longgar, stok, atau cetakan cadangan.
- Mengatur janji kepada pelanggan sesuai kemampuan yang sebenarnya, bukan kemampuan di hari terbaik.

Untuk tugas anatomi, cukup catat tiga hal yang menurutmu paling tidak bisa ditebak. Mengukurnya secara statistik adalah urusan OPS2 bab 4.

## 1.14 Dua Contoh Pembanding

**Toyota** sering dipakai sebagai contoh proses lini yang dikelola untuk mengurangi stok antar tahap, lewat cara yang dikenal sebagai Toyota Production System. Pelajaran untuk pabrik kecil bukan meniru lininya. Yang bisa ditiru adalah kebiasaan membuat masalah terlihat: kalau barang menumpuk di antara dua tahap, tumpukan itu dibaca sebagai informasi.

**Toko roti** (contoh umum, bukan perusahaan tertentu) sangat mirip pabrik lilin dari sisi anatomi. Adonan dibuat per kelompok, oven adalah sumber daya bersama, ada waktu tunggu yang tidak bisa dipaksa, dan resep menentukan keseragaman. Toko roti yang rapi punya resep tertulis per adonan dan jadwal oven. Keduanya punya padanan langsung di pabrikmu: resep per lelehan dan jadwal cetakan.

Kalau kamu ingin berlatih melihat sistem, amati dapur rumah makan selama 20 menit. Catat apa yang dibuat per kelompok, apa yang dibuat satuan, dan di mana antrean terbentuk.

## 1.15 Dari Gambar ke Percakapan

Gambar anatomi baru berguna kalau dipakai untuk bicara. Cara yang biasanya lebih diterima adalah menunjukkan gambar sebagai draf yang pasti salah di beberapa tempat, lalu meminta orang yang mengerjakan membetulkannya. Karyawan yang merapikan lilin mungkin tahu bahwa antrean sebenarnya terjadi bukan di tempat yang kamu duga. Ayahmu mungkin menunjukkan bahwa satu tahap yang kamu gambar sebagai satu kotak sebenarnya berisi tiga keputusan.

Ada tiga pertanyaan yang hampir selalu menghasilkan informasi baru:

- "Di bagian mana kita paling sering harus mengulang?"
- "Apa yang paling sering membuat kita berhenti menunggu?"
- "Hari seperti apa yang menurutmu paling repot, dan apa yang berbeda di hari itu?"

Catat jawabannya apa adanya, dengan nama orang yang menyampaikan dan tanggalnya. Jangan langsung menawarkan solusi. Pada tahap ini tujuanmu adalah membangun gambaran yang disepakati, dan gambaran yang disepakati jauh lebih mudah diperbaiki bersama daripada gambaran yang kamu susun sendiri di meja.

Kamu sudah terbiasa membentuk tim, jadi godaan terbesarmu mungkin membagi tugas perbaikan sejak minggu pertama. Tahan sebentar. Di pabrik, kamu masih murid.

## Pertanyaan yang Sering Muncul

**Apakah perlu pindah ke proses lini supaya maju?** Tidak otomatis. Lini masuk akal kalau volume produk yang seragam cukup besar dan stabil. Kalau pesananmu beragam dan musiman, batch yang dikelola rapi biasanya lebih cocok.

**Bagaimana kalau ayahku bilang semua ini sudah ia tahu?** Kemungkinan besar benar. Kerangka ini memberi bahasa bersama supaya pengetahuannya bisa dicatat dan diajarkan. Mintalah ia mengoreksi gambarmu.

**Haruskah semuanya diukur?** Tidak. Ukur yang membantu menjawab pertanyaan yang sedang kamu hadapi. Satu timbangan dan satu lembar catatan yang dipakai terus lebih berharga daripada sepuluh formulir yang berhenti diisi di hari ketiga.

**Kapan software dibutuhkan?** Setelah catatan kertas terisi teratur dan terasa kewalahan. Software tidak memperbaiki informasi yang tidak pernah dicatat.

## Studi Kasus: Tiga Pesanan dalam Satu Minggu

Pelita Jaya, usaha fiktif, menerima tiga pesanan untuk minggu yang sama. Semua angka ilustrasi terpisah.

- Pesanan A: 600 batang lilin putih standar untuk toko langganan.
- Pesanan B: 150 batang merah ukuran sama untuk sebuah acara.
- Pesanan C: 40 lilin hias dua warna untuk suvenir.

Pak Hasan biasanya "mengatur sambil jalan". Dina mencoba membaca situasinya dengan kerangka bab ini.

**Jenis proses.** A adalah batch berulang. B adalah batch dengan pergantian warna. C lebih mirip job shop: cetakan berbeda, penuangan dua tahap, dan banyak penilaian mata.

**Sumber daya bersama.** Ketiganya memakai panci dan orang yang sama. A dan B memakai cetakan yang sama. C memakai cetakan hias sendiri, tetapi butuh perhatian orang paling berpengalaman.

**Titik sempit.** Dengan dua set cetakan isi 100, A dan B butuh 750 batang, atau 7,5 set pengisian. Kalau tiap set realistisnya bisa diisi dua kali sehari, kapasitasnya 400 batang per hari, sehingga A dan B butuh hampir dua hari penuh cetakan, belum termasuk cadangan untuk cacat. Dengan cadangan 6%, A dan B menjadi 639 dan 160 batang, total 799, tepat di batas dua hari tanpa ruang untuk gangguan.

**Urutan.** Dina mengusulkan putih dulu, baru merah, supaya tidak ada sisa warna merah yang masuk ke lilin putih. Pesanan C dikerjakan saat cetakan A dan B sedang menunggu dingin.

**Cadangan cacat.** Kalau dari pengalaman sekitar 6% lilin cacat (angka ilustrasi), membuat tepat 600 batang tidak cukup. Jumlah yang perlu dituang adalah 600 dibagi 0,94, yaitu 639 batang setelah dibulatkan ke atas.

Saat Dina menyampaikan rencana, Pak Hasan menambahkan sesuatu yang tidak ada di hitungan: pesanan C harus dikerjakan pagi, karena menurut pengalamannya warna lapisan kedua lebih mudah ia nilai dengan cahaya siang. Dina tidak membantah dan tidak langsung menerimanya sebagai hukum. Ia mencatatnya sebagai pengetahuan yang perlu dipahami lebih jauh.

**Pertanyaan diskusi.** Informasi apa yang harus Dina kumpulkan supaya rencana minggu depan tidak bergantung pada tebakan? Keputusan mana yang sebaiknya tetap di tangan Pak Hasan untuk sementara, dan mengapa?

## Kesalahan Umum

- **Melihat alat, bukan sistem.** Membeli panci besar untuk mengejar pesanan padahal cetakan yang membatasi.
- **Lupa output sampingan.** Menghitung lilin jadi tetapi tidak pernah menghitung cacat, sisa, dan waktu mengulang.
- **Menyamakan rendemen bersih dengan efisiensi.** Bahan bisa dilelehkan ulang, waktu dan panas tidak.
- **Menganggap "batch" berarti semakin besar semakin baik.** Batch besar menambah stok dan memperbesar kerugian saat salah.
- **Memaksakan satu cara untuk semua pesanan.** Pesanan khusus diperlakukan seperti produk standar.
- **Mengabaikan informasi.** Menggambar aliran bahan tetapi tidak tahu siapa memutuskan apa.
- **Terlalu cepat memperbaiki.** Mengubah cara kerja ayah sebelum memahami alasannya. Banyak kebiasaan yang tampak aneh punya alasan yang belum diucapkan.

## Rangkuman

Sistem produksi mengubah input menjadi output lewat proses, dipandu umpan balik, di dalam sebuah lingkungan. Input terdiri dari sumber daya yang diubah dan sumber daya yang mengubah, termasuk pengetahuan. Output mencakup yang diinginkan dan yang tidak. Batas sistem dipilih sesuai pertanyaan. Neraca bahan menunjukkan ke mana setiap kilogram pergi.

Jenis proses, yaitu proyek, job shop, batch, lini, dan kontinu, ditentukan terutama oleh volume dan variasi. Pabrik lilin kecil pada dasarnya proses batch karena satu lelehan membentuk satu kelompok, cetakan diisi dan ditunggu bersama, dan alat dipakai bergantian. Sebagian pekerjaannya bisa menyerupai job shop atau proyek. Di dalam batch, setup, ukuran batch, barang menunggu, dan titik sempit menentukan berapa banyak yang benar-benar selesai.

## Glosarium

- **Sistem produksi**: sistem yang mengubah sumber daya menjadi barang atau jasa.
- **Transformed resources**: sumber daya yang diubah dalam proses.
- **Transforming resources**: sumber daya yang melakukan atau memungkinkan perubahan.
- **Umpan balik**: informasi tentang output untuk menyesuaikan input atau proses.
- **Batas sistem**: garis pemisah antara sistem yang dianalisis dan lingkungannya.
- **Neraca bahan**: pencocokan berat bahan masuk dengan semua bentuk keluarannya.
- **Rendemen (yield)**: porsi input yang menjadi produk baik.
- **Proses proyek**: menghasilkan sesuatu yang unik dengan awal dan akhir jelas.
- **Job shop**: variasi tinggi, volume rendah, jalur kerja berbeda-beda.
- **Proses batch**: barang diproses per kelompok.
- **Proses lini**: stasiun berurutan mengikuti langkah produk.
- **Proses kontinu**: aliran tanpa henti.
- **Setup time**: waktu persiapan yang dikeluarkan sekali per batch.
- **WIP**: barang yang sedang dalam proses.
- **Lead time**: waktu dari mulai sampai selesai.
- **Bottleneck**: tahap dengan kapasitas paling kecil yang membatasi keluaran.
- **Traceability**: kemampuan menelusuri asal dan riwayat sebuah barang.

## Soal Latihan

### A. Konsep

1. Sebutkan perbedaan sumber daya yang diubah dan yang mengubah. Beri dua contoh masing-masing dari pabrik lilin.
2. Mengapa lilin cacat disebut output proses dan bukan gangguan dari luar?
3. Apa dua sifat umpan balik yang menentukan kegunaannya? Beri contoh umpan balik yang buruk lalu perbaiki.
4. Jelaskan mengapa batas sistem harus dipilih sesuai pertanyaan.
5. Bedakan job shop dan proses batch.
6. Mengapa pabrik lilin kecil digolongkan proses batch? Sebutkan minimal tiga ciri.
7. Apa risiko memperbesar ukuran batch?
8. Mengapa pengetahuan dapat dianggap sumber daya produksi?

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah.

**B1.** Satu batch memakai 31,5 kg bahan. Hasilnya 140 batang baik seberat 200 g, 8 batang cacat seberat 200 g, potongan 1,3 kg, dan sisanya hilang. Hitung (a) berat yang hilang, (b) rendemen sekali jalan, (c) rendemen bahan bersih bila cacat dan potongan seluruhnya dipakai ulang.

**B2.** Setup satu warna 45 menit dan proses 1,2 menit per batang. (a) Hitung waktu kerja per batang untuk batch 30, 150, dan 600. (b) Berapa batch minimum agar waktu per batang tidak lebih dari 1,6 menit? (c) Kalau setup dipangkas menjadi 20 menit, berapa waktu per batang untuk batch 150?

**B3.** Kapasitas per hari: pelelehan 400 batang, cetakan 240, perapian 300, pengemasan 360. (a) Mana titik sempitnya dan berapa keluaran maksimum sistem? (b) Kalau cetakan ditambah 50%, berapa keluaran maksimum dan di mana titik sempit baru?

**B4.** Pelanggan memesan 500 batang. Tingkat cacat ilustrasi 8% dan lilin cacat tidak sempat diulang sebelum tenggat. Berapa batang minimal yang harus dituang?

**B5.** Klasifikasikan jenis prosesnya dan beri alasan: (a) membangun gudang; (b) bengkel las menerima pagar dengan ukuran berbeda-beda; (c) membuat kue kering empat rasa, tiap rasa satu adonan; (d) pengolahan air bersih kota; (e) perakitan sepeda motor.

### C. Kasus

**C1. "Panci baru."** Usaha lilin fiktif Cahaya Timur sering terlambat. Pemiliknya ingin membeli panci dua kali lebih besar. Data kasar: panci sekarang bisa melelehkan untuk 600 batang sehari, cetakan hanya 200 batang sehari, dan pesanan rata-rata 260 batang sehari. Apa saranmu, data apa yang masih perlu dicek, dan pilihan apa selain membeli alat?

**C2. "Pesanan hias."** Usaha yang sama mendapat tawaran rutin lilin hias 100 buah per bulan dengan margin per buah tinggi. Pengerjaannya butuh orang paling berpengalaman dan mengganggu produksi standar. Susun cara menilai tawaran ini memakai konsep jenis proses dan titik sempit.

## Tugas Lapangan: Gambar Anatomi Pabrik

Alokasikan 3 sampai 4 jam, tersebar dalam satu minggu. Minta izin ayahmu dan jelaskan tujuanmu: ingin paham, supaya kelak bisa membantu.

**Langkah 1.** Gambar satu halaman berisi input, proses, output, umpan balik, dan lingkungan. Tandai sumber daya yang diubah dan yang mengubah.

**Langkah 2.** Daftar variasi produk. Untuk tiap jenis, tulis apakah pergantiannya memaksa proses berhenti.

**Langkah 3.** Ikuti satu batch dari awal sampai selesai tanpa mengatur apa pun. Isi kartu batch. Timbang bahan masuk dan hasil keluar bila memungkinkan dan aman.

**Langkah 4.** Buat tabel keputusan dan tempat informasinya seperti di 1.10.

**Langkah 5.** Tulis setengah halaman: menurutmu apa titik sempitnya, bukti apa yang kamu punya, dan apa yang masih dugaan. Tunjukkan gambarmu kepada ayahmu dan tanyakan, "Bagian mana yang salah?" Pertanyaan itu biasanya lebih membuka percakapan daripada "Sudah benar, kan?"

Kirim gambar, kartu batch, dan catatanmu (resep boleh disamarkan) kepada Claude sebagai dosen untuk dibahas.

## Bacaan Lanjutan

- Nigel Slack dan Alistair Brandon-Jones, *Operations Management*. Penjelasan model transformasi dan volume-variasi yang jelas.
- Jay Heizer, Barry Render, dan Chuck Munson, *Operations Management*. Banyak contoh strategi proses.
- Robert H. Hayes dan Steven C. Wheelwright, "Link Manufacturing Process and Product Life Cycles", *Harvard Business Review*, 1979.
- Eliyahu M. Goldratt dan Jeff Cox, *The Goal*. Cerita tentang titik sempit di pabrik.

Di bab berikutnya kamu akan melihat sumber daya yang paling sulit dihitung, yaitu pengetahuan di kepala orang, dan apa yang terjadi kalau hanya satu orang yang memilikinya.
