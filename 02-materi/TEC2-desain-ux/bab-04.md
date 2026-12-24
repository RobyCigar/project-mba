# Bab 4. Arsitektur Informasi: Struktur dan Alur

> TEC2 Desain Produk dan Pengalaman Pengguna, bab 4. Persona dan journey di bab 3 menunjukkan siapa yang dilayani dan di mana mereka tersandung. Bab ini menyusun isi dan langkah produk agar mereka bisa menemukan, memahami, dan menyelesaikan pekerjaannya. Sketsa dan prototipe dibahas di bab 5, uji kegunaan di bab 6, aksesibilitas di bab 7. Requirement dibahas di TEC1. Semua usaha, produk, dan angka di bab ini fiktif dan hanya ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Mengenali masalah struktur yang tampak seperti masalah tampilan.
2. Menyusun inventaris isi dan model objek dari sebuah produk kecil.
3. Memilih cara mengelompokkan, memberi nama, dan menavigasi yang sesuai dengan cara pengguna berpikir.
4. Menjalankan card sorting dan tree testing sederhana serta membaca hasilnya dengan hati-hati.
5. Menggambar alur tugas dan diagram status, termasuk jalan gagal.
6. Meninjau rancangan struktur yang dibuat orang lain dengan pertanyaan yang tepat.

## Cara Belajar Bab Ini

Siapkan sembilan sampai sepuluh jam: empat jam membaca, dua jam soal, tiga sampai empat jam tugas lapangan. Sediakan kertas tempel atau kartu kecil dan pena. Sebagian besar isi bab ini lebih baik dikerjakan dengan tangan daripada dengan perangkat desain, karena yang diuji adalah susunan, bukan rupa.

Bila kamu memimpin desainer, kamu tidak harus menggambar setiap layar. Kamu harus bisa bertanya: objek apa yang dikelola, apa nama-nama ini berarti bagi pengguna, apa yang terjadi kalau gagal. Itu pekerjaan yang tidak bisa diserahkan seluruhnya.

## 4.1 Apa Itu Arsitektur Informasi

Arsitektur informasi (disingkat IA di bab ini, jangan tertukar dengan AI) adalah cara isi, objek, dan fungsi disusun, diberi nama, dan dihubungkan supaya orang bisa menemukan dan memakainya. Ada empat komponen yang sering disebut: pengorganisasian, penamaan, navigasi, dan pencarian. Ditambah, untuk aplikasi kerja, alur tugas.

Contoh dari Kanvas Pesanan, aplikasi pencatatan pesanan yang sedang dirancang Studio Kanvas. Versi pertama yang dibuat Bayu punya menu: Dashboard, Transaksi, Master Data, Laporan, Pengaturan. Di dalam Transaksi ada Sales Order dan Payment. Di Master Data ada Customer dan Item.

Bagi Bayu susunan itu wajar, karena mengikuti tabel database. Bagi Dina dari Pelita Jaya, yang ingin tahu pesanan mana yang harus dikerjakan besok, tidak satu pun judul itu menjawab. Ini masalah struktur. Mengganti warna atau ikon tidak menolongnya.

### Gejala struktur yang buruk

- Pengguna bertanya "di mana ya..." untuk hal yang sering dipakai.
- Satu informasi ada di dua tempat dengan isi berbeda.
- Nama menu memakai istilah internal tim.
- Pengguna menyalin data dari satu layar ke layar lain.
- Untuk satu tugas rutin harus bolak-balik beberapa menu.
- Ada menu "Lainnya" yang terus membesar.

### Struktur mengikuti pengguna, bukan bagan organisasi

Produk sering meniru susunan pembuatnya: tabel database, pembagian tim, atau urutan fitur dibangun. Pengguna tidak peduli pada itu. Titik awal yang benar adalah persona, journey, dan kosakata yang mereka pakai. Database boleh berbeda dari menu.

### Kapan mengerjakannya

Susun struktur sebelum layar digambar rinci dan sebelum tabel database dibekukan. Pada tahap itu perubahan hanya berarti memindahkan kartu dan menghapus baris. Untuk produk kecil, satu atau dua hari kerja sudah menghasilkan inventaris, model objek, pohon menu, dan diagram status yang cukup untuk mulai membuat sketsa. Ia tidak harus sempurna; ia harus bisa dibaca orang lain dan diperdebatkan.

Kalau produk sudah berjalan, jangan merombak semuanya. Pilih satu tugas yang paling sering dikeluhkan, petakan objek dan langkahnya, lalu perbaiki bagian itu. Kumpulkan dulu pertanyaan yang sering diajukan pengguna: tiap "di mana" menunjuk masalah letak atau nama, dan tiap "maksudnya apa" menunjuk masalah istilah atau status.

## 4.2 Inventaris dan Model Objek

Sebelum menyusun menu, tahu dulu apa yang akan disusun.

### Inventaris isi

Daftar semua hal yang harus bisa dilihat atau dilakukan. Sumbernya: journey map, requirement, cara kerja sekarang, dan pertanyaan yang sering ditanyakan pelanggan. Untuk Kanvas Pesanan:

| Isi atau fungsi | Sumber kebutuhan | Persona | Frekuensi |
| --- | --- | --- | --- |
| Catat pesanan baru | Tahap menerima | Penerus, Mandiri | Harian |
| Ubah jumlah atau tanggal | Tahap perubahan | Penerus | Mingguan |
| Daftar yang harus dikerjakan | Tahap produksi | Penerus | Harian |
| Tandai sudah dibayar | Tahap tagih | Keduanya | Harian |
| Data pelanggan | Tahap menerima | Keduanya | Mingguan |
| Rekap penjualan | Pemilik | Pemilik | Bulanan |
| Atur pengguna | Pemilik | Pemilik | Jarang |

Kolom frekuensi penting: yang harian berhak tempat terdekat, yang jarang boleh tersimpan lebih dalam. Tetapi ada pengecualian. Tindakan jarang yang mendesak atau berisiko, misalnya membatalkan pesanan atau memulihkan data, harus tetap mudah ditemukan saat dibutuhkan.

### Objek

Cara yang membantu adalah berpikir dalam objek: benda yang dikenal pengguna, punya atribut, punya tindakan, dan berhubungan dengan objek lain. Cari kata benda yang muncul di catatan riset. Di Kanvas Pesanan: Pesanan, Baris pesanan, Pelanggan, Barang, Pembayaran.

| Objek | Atribut inti | Tindakan | Hubungan |
| --- | --- | --- | --- |
| Pesanan | Nomor, tanggal kirim, status produksi, status bayar | Buat, ubah, batalkan | Milik satu pelanggan; punya baris |
| Baris pesanan | Barang, warna, jumlah, harga | Tambah, ubah, hapus | Bagian dari satu pesanan |
| Pelanggan | Nama, kontak, catatan | Tambah, ubah | Punya banyak pesanan |
| Barang | Nama, ukuran, harga dasar | Tambah, nonaktifkan | Dipakai di banyak baris |
| Pembayaran | Jumlah, tanggal, cara | Catat, batalkan | Milik satu pesanan |

Hubungan menentukan jalan pindah. Karena pesanan milik pelanggan, dari halaman pelanggan harus bisa melihat pesanannya, dan dari pesanan bisa membuka pelanggannya. Kalau hubungan itu ada di data tetapi tidak di layar, pengguna harus mencari ulang secara manual.

### Keputusan kecil dengan akibat besar

Beberapa pertanyaan model objek harus dijawab bersama pengguna, bukan ditebak pengembang.

- Apakah satu pesanan boleh dikirim bertahap? Bila ya, "status produksi" per pesanan tidak cukup.
- Apakah harga barang berubah? Bila ya, baris pesanan harus menyimpan harga saat dipesan, bukan merujuk harga sekarang.
- Apakah pembayaran bisa sebagian? Bila ya, "sudah dibayar: ya atau tidak" keliru; yang dibutuhkan jumlah terbayar dan sisa.

Contoh pembayaran sebagian:

```
Nilai pesanan = 200 lilin x Rp7.500 = Rp1.500.000
Uang muka     = Rp600.000
Sisa          = Rp900.000
```

Status "belum lunas" dengan sisa Rp900.000 memberi tahu jauh lebih banyak daripada tanda centang.

### Memindahkan catatan lama

Produk baru hampir selalu menggantikan sesuatu: buku tulis, obrolan, lembar kerja. Sebelum menetapkan model, ambil dua puluh catatan contoh (dengan izin, data pelanggan disamarkan) dan coba masukkan satu per satu ke dalam tabel objek. Yang tidak muat menunjukkan lubang.

Studio Kanvas menemukan catatan seperti "yang biasa, tambah 20", "warna kayak kemarin", dan "bayar sekalian bulan depan". Masing-masing menunjuk kebutuhan struktur:

- "Yang biasa" berarti pesanan sering berulang. Mungkin perlu tindakan "salin pesanan sebelumnya".
- "Warna kayak kemarin" berarti warna perlu nama atau kode tetap, bukan teks bebas.
- "Bayar sekalian" berarti satu pembayaran bisa melunasi beberapa pesanan.

Temuan ketiga mengubah model: hubungan Pembayaran ke Pesanan bukan lagi "milik satu pesanan", melainkan satu pembayaran dibagi ke beberapa pesanan. Contoh:

```
Diterima            = Rp2.000.000
Pesanan 1, sisa     = Rp900.000   -> lunas, tersisa Rp1.100.000
Pesanan 2, sisa     = Rp750.000   -> lunas, tersisa Rp350.000
Pesanan 3, sisa     = Rp600.000   -> terbayar Rp350.000, sisa Rp250.000
```

Aturan pembagiannya (misalnya tagihan terlama lebih dulu) adalah keputusan usaha yang harus disepakati dengan pelanggan, bukan diputuskan diam-diam oleh pengembang. Studio Kanvas boleh memilih menunda fitur ini di rilis pertama, tetapi memilihnya dengan sadar dan menyediakan cara manual yang tidak merusak catatan.

### Teks bebas atau pilihan

Setiap atribut harus diputuskan: diketik bebas atau dipilih dari daftar. Teks bebas cepat dan luwes, tetapi "merah marun", "marun", dan "merah tua" akan terhitung sebagai tiga warna. Daftar pilihan rapi, tetapi menghambat saat ada yang belum terdaftar. Jalan tengah yang sering bekerja: daftar dengan saran saat mengetik, tambah cepat bila belum ada, dan kolom catatan bebas untuk keterangan yang tidak perlu dihitung.

## 4.3 Mengelompokkan

Setelah objek dan isi jelas, pilih cara mengelompokkan. Ada dua jenis skema.

### Skema pasti dan skema tafsir

Skema pasti: abjad, waktu, nomor, lokasi. Orang tahu letak sesuatu bila tahu kuncinya. Nama pelanggan menurut abjad mudah dicari kalau pengguna ingat namanya.

Skema tafsir: topik, tugas, peran, status. Orang harus sepakat dengan penafsiranmu. Lebih kuat untuk menjelajah, tetapi lebih mudah salah. Untuk pekerjaan harian, pengelompokan menurut status sering paling berguna: "Perlu dikerjakan", "Menunggu bayar", "Selesai".

Sebuah daftar boleh punya beberapa skema sekaligus: tampilan utama menurut tanggal kirim, dengan penyaring status dan pencarian pelanggan. Yang penting satu skema menjadi bawaan yang jelas.

### Kategori yang tumpang tindih

"Pesanan baru" dan "Pesanan belum dibayar" bukan dua kotak terpisah; sebuah pesanan bisa keduanya. Bila kategori tumpang tindih, jadikan penyaring yang bisa digabung, bukan menu terpisah. Kalau tetap dibuat menu, pengguna menghabiskan waktu menebak menu mana yang berisi.

### Struktur

- Hierarki (pohon): induk dan anak. Cocok untuk pusat bantuan atau katalog.
- Urut (langkah demi langkah): cocok untuk tugas yang jarang dan perlu panduan.
- Hub dan cabang: satu layar pusat, kembali ke sana setelah tiap tugas. Sering cocok untuk aplikasi ponsel.
- Jaringan: objek saling tertaut, seperti pelanggan ke pesanan ke pembayaran.

Produk nyata biasanya gabungan.

### Lebar atau dalam

Menu yang lebar punya banyak pilihan di satu tingkat; menu yang dalam punya sedikit pilihan tetapi banyak tingkat. Keduanya punya biaya: lebar membebani mata, dalam membebani ingatan dan memperbanyak ketukan. Untuk 64 halaman bantuan yang dibagi rata:

```
2 tingkat, 8 pilihan per tingkat: 8 x 8 = 64
3 tingkat, 4 pilihan per tingkat: 4 x 4 x 4 = 64
```

Susunan pertama meminta dua keputusan, yang kedua tiga keputusan. Tidak ada angka ajaib tentang jumlah menu yang boleh. Klaim "maksimal tujuh" sering disalahartikan dari penelitian memori, padahal pengguna melihat menu di layar, bukan menghafalnya. Lebih berguna: apakah pilihan dibedakan jelas oleh namanya? Delapan nama yang tegas lebih baik daripada tiga nama yang kabur.

### Dari inventaris ke pohon menu

Setelah objek, frekuensi, dan skema ada, tulis pohonnya dalam teks. Versi kedua Kanvas Pesanan:

```
Hari Ini
  Daftar kerja (hari ini, besok)
  Ubahan belum dibaca
  Tagihan jatuh tempo
Pesanan
  Semua (saring: status produksi, status bayar, tanggal)
  Detail pesanan
    Baris barang
    Pembayaran
    Riwayat ubahan
Pelanggan
  Daftar
  Detail pelanggan (pesanan dan sisa tagihan)
Lainnya
  Barang dan harga
  Rekap
  Pengguna
  Data Saya (ekspor)
```

Periksa pohon ini dengan inventaris: setiap baris inventaris harus punya tempat, dan setiap tempat harus punya alasan. Lalu telusuri tiga tugas tersering dari layar awal dan hitung keputusannya. "Tandai sudah dibayar" bisa ditempuh lewat Hari Ini, lewat Pesanan, atau lewat Pelanggan. Lebih dari satu jalan ke objek yang sama itu baik; dua salinan objek yang bisa berbeda isinya yang buruk.

### Apa yang tampil di daftar

Struktur juga ada di dalam satu layar. Untuk setiap baris daftar, pilih sedikit informasi yang dipakai untuk memutuskan "yang mana" dan "perlu apa sekarang". Untuk "Daftar kerja", yang memuat pesanan berstatus "Perlu dikerjakan" dan "Dikerjakan":

| Informasi | Tampil di daftar | Alasan |
| --- | --- | --- |
| Tanggal kirim | Ya, paling menonjol | Menentukan urutan |
| Barang, warna, jumlah | Ya | Yang akan dikerjakan |
| Nama pelanggan | Ya | Pembeda antarpesanan |
| Tanda ubahan | Ya, bila ada | Risiko salah produksi |
| Harga dan sisa tagihan | Tidak untuk pengerja | Tidak diperlukan |
| Nomor pesanan | Kecil | Untuk rujukan |
| Alamat lengkap | Tidak, ada di detail | Dibutuhkan saat kirim |

Jangan mengandalkan warna saja untuk menandai status; sertakan kata atau bentuk. Alasannya dibahas di bab 7.

## 4.4 Penamaan

Nama adalah antarmuka. Pengguna memilih berdasarkan kata yang mereka baca.

### Prinsip

- Pakai kata yang dipakai pengguna. Kalau mereka berkata "pesanan", jangan menulis "sales order".
- Satu hal, satu nama. Jangan memakai "pembeli", "pelanggan", dan "klien" bergantian.
- Kata kerja untuk tindakan ("Catat pesanan"), kata benda untuk tempat ("Pesanan").
- Hindari nama pintar yang tidak menjelaskan.
- Buat nama bisa dibedakan. "Laporan" dan "Ringkasan" tanpa penjelas akan tertukar.

### Kamus istilah

Buat tabel kecil dan sepakati dengan tim serta pengguna.

| Istilah dipakai | Arti | Jangan dipakai |
| --- | --- | --- |
| Pesanan | Permintaan pelanggan yang sudah disepakati | Order, transaksi |
| Perlu dikerjakan | Pesanan tersimpan yang belum mulai diproduksi | Pending |
| Dikerjakan | Pesanan yang sudah mulai diproduksi, belum selesai | Proses, on progress |
| Menunggu bayar | Ada sisa tagihan | Outstanding |
| Batal | Pesanan tidak diteruskan, riwayat disimpan | Hapus |

Perhatikan "Batal" dan "Hapus". Keduanya berbeda: membatalkan menjaga jejak; menghapus menghilangkannya. Menyamakan keduanya membuat orang menghilangkan data yang seharusnya disimpan, atau takut menekan tombol yang sebenarnya aman.

Kamus istilah juga menjadi bahan untuk penulisan teks tombol, pesan kesalahan, dan bantuan. Pesan yang baik menyebut apa yang terjadi dan apa yang bisa dilakukan, dalam kata yang sama dengan menu.

### Menguji nama dengan cepat

Sebelum memakai sebuah nama, tanyakan kepada tiga sampai lima orang yang mirip persona: "Menurutmu apa isi menu bernama ini?" Catat jawabannya sebelum menjelaskan apa pun. Bila "Rekap" dijawab "daftar yang belum bayar" oleh sebagian orang, namanya kabur atau isinya memang perlu diperluas.

Cara sebaliknya juga berguna: jelaskan isinya, lalu minta mereka memberi nama. Nama yang muncul berulang adalah calon kuat. Jangan memaksakan kata baku bila pengguna sehari-hari memakai kata lain, tetapi hindari juga singkatan yang hanya dipahami satu keluarga bila produk akan dipakai banyak usaha. Untuk perbedaan antarusaha, pertimbangkan mengizinkan sebagian label disesuaikan, dengan sadar bahwa itu menambah biaya bantuan dan pengujian.

### Pesan yang menuntun

| Kurang membantu | Lebih membantu |
| --- | --- |
| Input tidak valid | Jumlah harus angka lebih dari 0 |
| Gagal | Belum tersimpan karena tidak ada koneksi. Isianmu masih ada; coba simpan lagi |
| Data kosong | Belum ada pesanan untuk besok. Lihat semua pesanan |
| Yakin? | Batalkan pesanan Toko A, 200 lilin? Uang muka Rp600.000 perlu dikembalikan atau dipindahkan |

Pesan yang baik tidak menyalahkan pengguna, tidak memakai kode internal, dan hanya menjanjikan yang benar. Jangan menulis "isianmu masih ada" bila sistem sebenarnya membuangnya.

## 4.5 Navigasi dan Pencarian

### Navigasi

Navigasi menjawab tiga pertanyaan di setiap layar: di mana saya, bisa ke mana, dan bagaimana kembali. Unsurnya: menu utama, judul halaman, tanda posisi, tautan antarobjek, dan jalan kembali.

Untuk Kanvas Pesanan di ponsel, Studio Kanvas mengusulkan empat tujuan: Hari Ini, Pesanan, Pelanggan, Lainnya. Tombol "Catat pesanan" berada di tempat yang sama di semua layar utama. "Lainnya" hanya untuk yang jarang: rekap, pengguna, pengaturan. Kalau "Lainnya" mulai berisi hal harian, itu tanda untuk merombak.

"Hari Ini" adalah halaman berbasis tugas: daftar yang perlu dikerjakan hari ini dan besok, perubahan yang belum dibaca pengerja, dan tagihan yang jatuh tempo. Ia diturunkan langsung dari journey, bukan dari tabel.

### Pencarian

Pencarian tidak menggantikan struktur, tetapi menolong orang yang tahu apa yang dicari. Tentukan:

- Apa yang dicari: nama pelanggan, nomor pesanan, nama barang, nomor telepon.
- Bagaimana menangani salah eja dan singkatan.
- Urutan hasil: terbaru dulu, atau yang belum selesai dulu.
- Apa yang tampil bila kosong: tawarkan langkah berikutnya, misalnya "Tambah pelanggan baru".

Kolom pencarian yang hanya cocok bila ejaannya persis sering dianggap "tidak berfungsi".

### Akses menurut peran

Struktur juga mengatur siapa melihat apa. Pengerja perlu jumlah, warna, dan tanggal, tidak perlu harga atau nomor telepon pelanggan. Menampilkan lebih sedikit adalah perlindungan data dan sekaligus mengurangi gangguan.

| Peran | Lihat pesanan | Lihat harga | Ubah pesanan | Atur pengguna |
| --- | --- | --- | --- | --- |
| Pemilik | Ya | Ya | Ya | Ya |
| Pencatat | Ya | Ya | Ya | Tidak |
| Pengerja | Ya | Tidak | Status produksi saja | Tidak |

Menyembunyikan menu tidak sama dengan mengamankan data. Pembatasan harus juga diterapkan di sisi server; sebutkan itu sebagai requirement (TEC1) dan uji.

### Pemberitahuan sebagai bagian struktur

Pemberitahuan adalah jalan masuk ke isi. Tentukan untuk setiap jenis: siapa penerimanya, apa yang memicunya, apa yang terjadi bila diketuk, dan bagaimana dimatikan.

| Pemicu | Penerima | Menuju | Mendesak |
| --- | --- | --- | --- |
| Jumlah atau tanggal diubah | Pengerja | Detail pesanan, bagian ubahan | Ya |
| Kirim besok, belum selesai | Pengerja, pencatat | Daftar Hari Ini | Ya |
| Tagihan jatuh tempo | Pencatat | Detail pesanan | Tidak |
| Rekap bulanan siap | Pemilik | Rekap | Tidak |

Terlalu banyak pemberitahuan membuat semuanya diabaikan, termasuk yang penting. Mulai dari yang mendesak saja. Isi pemberitahuan tampil di layar terkunci, jadi jangan memuat nama pelanggan, nomor telepon, atau nilai uang bila tidak perlu.

## 4.6 Card Sorting

Card sorting adalah cara melihat bagaimana orang mengelompokkan isi. Peserta diberi kartu, masing-masing satu isi atau fungsi, lalu diminta mengelompokkan.

- Terbuka: peserta membuat kelompok sendiri dan memberi nama. Berguna untuk menemukan struktur dan kosakata.
- Tertutup: kategori sudah ditentukan; peserta memasukkan kartu. Berguna untuk menguji apakah kategorimu dipahami.

### Cara menjalankan

1. Tulis 20 sampai 40 kartu dengan bahasa pengguna. Hindari kata yang sama di dua kartu yang memancing pengelompokan karena katanya, bukan isinya.
2. Ajak peserta yang mirip persona, dengan persetujuan.
3. Minta mereka berpikir keras sambil mengelompokkan. Alasan sering lebih berharga daripada hasil.
4. Biarkan kartu "tidak tahu" tetap terpisah.

Untuk struktur yang rumit, buku-buku rujukan umumnya menyarankan belasan peserta untuk analisis pola. Dengan tiga sampai lima orang kamu tetap belajar, tetapi perlakukan sebagai petunjuk.

### Membaca hasil

Hitung untuk setiap pasang kartu: berapa peserta yang menaruhnya di kelompok yang sama. Misalnya 8 peserta.

| Pasangan kartu | Bersama | Persentase |
| --- | --- | --- |
| Catat bayar, Tagihan jatuh tempo | 7 | 87,5% |
| Catat bayar, Rekap penjualan | 3 | 37,5% |
| Ubah pesanan, Batalkan pesanan | 8 | 100% |
| Data pelanggan, Catat pesanan | 2 | 25% |

Pasangan tinggi layak berdekatan. Pasangan rendah tidak perlu. Yang di tengah, sekitar setengah, menandakan dua cara berpikir: mungkin butuh tautan silang, bukan memaksa satu tempat.

Card sorting tidak menentukan menu. Ia memberi masukan. Peserta mengelompokkan berdasarkan arti kartu di meja, bukan urutan kerja. "Data pelanggan" dan "Catat pesanan" jarang disatukan, tetapi saat mencatat pesanan kamu tetap perlu memilih pelanggan. Alur tugas (4.8) melengkapinya.

### Contoh satu sesi

Dengan izin, Sinta menjalankan card sorting terbuka bersama seorang pencatat pesanan, memakai 24 kartu. Peserta membuat lima kelompok dan menamainya "Yang harus dibuat", "Urusan uang", "Orang", "Barang kita", dan "Jarang dipakai". Kartu "Ubah pesanan" sempat berpindah dua kali. Alasannya: "Kalau diubah sebelum dibuat, itu urusan catat. Kalau sudah dibuat, itu urusan yang bikin."

Komentar itu lebih berguna daripada tempat akhir kartunya. Ia menunjukkan bahwa perubahan punya dua wajah, dan rancangan status harus membedakannya. Catat juga nama kelompok: "Urusan uang" mungkin lebih hidup daripada "Keuangan", dan perlu dicek pada peserta lain.

Saat memandu, jangan mengoreksi peserta, jangan memberi contoh kelompok dalam sorting terbuka, dan jangan mengangguk hanya ketika jawabannya sesuai rancanganmu. Teman dan keluarga cenderung ingin menyenangkanmu; katakan bahwa tidak ada jawaban salah dan yang diuji adalah susunannya.

## 4.7 Tree Testing

Tree testing menguji apakah orang bisa menemukan sesuatu di struktur menu, tanpa tampilan. Peserta diberi daftar menu bertingkat dalam teks dan sebuah tugas, misalnya: "Kamu ingin tahu pesanan mana yang belum dibayar. Di mana kamu mencarinya?"

### Ukuran

- Keberhasilan: peserta sampai di tempat yang benar.
- Kelangsungan: sampai tanpa mundur.
- Waktu: berapa lama, sebagai pembanding antarversi, bukan ukuran mutlak.
- Langkah pertama: pilihan pertama yang diambil. Bila keliru di awal, sisanya sulit.

### Contoh

Studio Kanvas menguji dua struktur dengan 10 peserta yang berbeda untuk masing-masing. Tugas yang sama.

| Ukuran | Struktur A (menu dari database) | Struktur B (berbasis tugas) |
| --- | --- | --- |
| Berhasil | 4 dari 10 | 8 dari 10 |
| Berhasil tanpa mundur | 2 dari 10 | 7 dari 10 |

```
Keberhasilan A = 4 / 10 = 40%
Keberhasilan B = 8 / 10 = 80%
Selisih        = 40 poin persentase
```

Dengan 10 orang per kelompok, selisih sebesar ini mengisyaratkan arah, bukan bukti pasti; ketidakpastiannya lebar (rujuk C05 tentang sampel kecil). Tetapi bila pengguna keliru pada titik yang sama dan alasannya serupa, itu sudah cukup untuk memperbaiki. Perhatikan jalur yang salah: kalau banyak peserta mencari tagihan di "Pelanggan", pertimbangkan tautan dari sana.

Tulis tugas tanpa memakai kata yang sama dengan nama menu. "Buka menu Pembayaran" menguji kemampuan membaca, bukan struktur.

### Baca per tugas, bukan hanya rata-rata

Satu angka keberhasilan menyembunyikan tugas yang gagal. Misalkan struktur B diuji dengan tiga tugas pada 10 orang:

| Tugas | Berhasil | Langkah pertama yang sering keliru |
| --- | --- | --- |
| Cari pesanan belum dibayar | 8 | Pelanggan |
| Ubah jumlah sebuah pesanan | 9 | Hari Ini |
| Ubah harga sebuah barang | 4 | Pesanan |

```
Rata-rata = (8 + 9 + 4) / 30 = 70%
```

Angka 70% terdengar lumayan, padahal satu tugas hanya berhasil 40%. Peserta membuka "Pesanan" untuk mengubah harga karena di sanalah mereka melihat harga. Pilihannya: pindahkan "Barang dan harga" keluar dari "Lainnya", atau beri tautan dari baris pesanan ke halaman barang dengan penjelasan bahwa perubahan harga tidak mengubah pesanan lama. Uji ulang sesudahnya.

Tentukan ambang sebelum menguji, misalnya "tugas harian minimal 8 dari 10, kalau tidak, diperbaiki". Ambang yang dibuat sesudah melihat hasil cenderung mengikuti keinginan.

## 4.8 Alur Tugas dan Status

Struktur menunjukkan di mana. Alur menunjukkan urutan apa yang terjadi.

### Alur tugas

Alur tugas adalah langkah dari niat sampai hasil. Gambar dengan kotak dan panah, atau tulis bernomor. Untuk "catat pesanan baru":

1. Tekan "Catat pesanan".
2. Pilih pelanggan, atau tambah baru (nama cukup; lainnya boleh menyusul).
3. Tambah baris: barang, warna, jumlah.
4. Isi tanggal kirim.
5. Tinjau ringkasan.
6. Simpan. Pengerja melihat pesanan di "Daftar kerja" dengan status "Perlu dikerjakan".

Setiap langkah ditanya: apakah perlu sekarang? Kolom yang boleh kosong jangan diwajibkan. Nomor telepon saat pesanan masuk lewat telepon sudah diketahui; alamat baru dibutuhkan saat kirim.

### Jalan gagal dan pengecualian

Jalan mulus hanya sebagian cerita. Tulis juga:

- Pelanggan sudah ada dengan ejaan lain.
- Barang belum terdaftar.
- Jumlah melebihi kemampuan produksi sebelum tanggal kirim.
- Koneksi putus saat menyimpan.
- Dua orang mengubah pesanan yang sama.
- Pengguna menutup layar di tengah pengisian.

Untuk setiap kejadian, tentukan: apa yang dilihat pengguna, apa yang disimpan, dan cara kembali. Rancangan yang baik mencegah kesalahan lebih dulu (pilihan yang dibatasi, nilai bawaan), lalu memberi cara memperbaiki (batalkan, riwayat), lalu baru memberi pesan.

Konfirmasi "Yakin?" untuk semua hal akan diklik tanpa dibaca. Simpan konfirmasi untuk yang sulit dipulihkan, dan sebutkan akibatnya.

### Diagram status

Objek seperti pesanan berpindah keadaan. Tulis keadaan dan perpindahan yang sah.

| Dari | Peristiwa | Ke | Siapa boleh |
| --- | --- | --- | --- |
| Draf | Simpan | Perlu dikerjakan | Pencatat |
| Perlu dikerjakan | Mulai | Dikerjakan | Pengerja |
| Dikerjakan | Selesai | Siap kirim | Pengerja |
| Siap kirim | Kirim | Terkirim | Pencatat |
| Perlu dikerjakan | Batalkan | Batal | Pencatat, Pemilik |
| Dikerjakan | Batalkan | Batal | Pemilik |

Tahap bengkel "dicetak" dan "dirapikan" (bab 1, kasus 3) tidak dijadikan status tersendiri. Keduanya tampil sebagai dua tanda centang di dalam "Dikerjakan", dan "Siap kirim" hanya bisa dipilih bila keduanya sudah dicentang.

Pembayaran punya status terpisah: belum dibayar, sebagian, lunas. Menggabungkan keduanya menimbulkan kombinasi yang membingungkan. Kalau ada 4 status produksi aktif dan 3 status bayar, satu daftar gabungan berisi 12 kombinasi, sedangkan dua kolom terpisah cukup menampilkan 7 label.

```
Gabungan = 4 x 3 = 12 label
Terpisah = 4 + 3 = 7 label
```

Pertanyaan yang wajib dijawab: bila pesanan berubah setelah status "Dikerjakan", apa yang terjadi? Inilah rintangan terbesar di bab 3. Pilihan: ubahan ditandai mencolok dan pengerja harus menekan "Sudah dibaca"; atau status kembali ke "Perlu dikerjakan". Masing-masing punya biaya. Studio Kanvas memilih tanda ubahan yang menampilkan nilai lama dan baru ("100 menjadi 150"), karena pekerjaan yang sudah jalan tidak perlu dimulai ulang.

### Kosong, memuat, dan bertabrakan

Setiap layar punya lebih dari satu keadaan. Rancang semuanya:

- Pertama kali: belum ada data. Tunjukkan satu tindakan awal, bukan layar putih.
- Sedang memuat: beri tanda bahwa sistem bekerja.
- Tidak ada hasil: bedakan "belum ada pesanan" dari "penyaring terlalu sempit".
- Gagal: jelaskan apa yang tersimpan dan apa yang tidak.
- Tidak berwenang: katakan siapa yang bisa melakukannya.

Koneksi di ruang produksi belum tentu baik. Tanyakan: apakah daftar hari ini masih bisa dibaca tanpa koneksi, dan bagaimana pengguna tahu seberapa baru datanya? Tulisan "diperbarui pukul 07.10" mencegah orang mengira daftar lama adalah yang terbaru.

Bila dua orang mengubah pesanan yang sama, jangan diam-diam memakai yang disimpan terakhir. Contoh: pencatat membuka pesanan berjumlah 200, lalu pemilik mengubahnya menjadi 250, lalu pencatat menyimpan 220 dari layar lama. Tampilkan bahwa nilai sudah berubah sejak layar dibuka, perlihatkan keduanya, dan minta keputusan. Riwayat menyimpan siapa mengubah apa.

### Alur untuk tugas jarang

Tugas harian boleh ringkas karena pengguna hafal. Tugas jarang, seperti menambah pengguna atau mengekspor data, lebih baik dituntun langkah demi langkah dengan penjelasan akibat. Saat akses karyawan yang berhenti dicabut, alurnya harus menjawab: apakah ia masih bisa masuk dari ponselnya, dan apa yang terjadi dengan riwayat yang ia buat? Akses dicabut, riwayat tetap ada.

### Menghitung langkah

Jumlah ketukan bukan satu-satunya ukuran, tetapi berguna untuk membandingkan. Menyimpan satu pesanan versi A: 14 interaksi; versi B: 9. Untuk 15 pesanan sehari:

```
Selisih per hari = (14 - 9) x 15 = 75 interaksi
```

Kalau tiap interaksi sekitar 3 detik, selisihnya 225 detik, atau 3,75 menit per hari. Kecil sebagai waktu. Yang lebih penting mungkin peluang salah dan beban pikiran di tengah kesibukan. Jangan mengejar sedikit ketukan dengan menyembunyikan informasi yang dibutuhkan untuk memeriksa.

## 4.9 Meninjau Struktur sebagai Pemimpin

Saat desainer atau rekan menunjukkan rancangan, tinjau dengan urutan ini, bukan dari warna.

1. Tugas apa yang paling sering, dan berapa jauh dari layar awal?
2. Objek apa saja, dan apakah hubungannya bisa ditelusuri?
3. Apakah setiap nama dipakai pengguna?
4. Apa yang terjadi bila gagal, kosong, atau dua orang bersamaan?
5. Siapa melihat apa, dan apakah data yang ditampilkan memang diperlukan?
6. Bukti apa yang mendukung pilihan ini? Card sorting, tree testing, pengamatan, atau dugaan?
7. Apa yang akan diuji sebelum dibangun?

Minta juga peta situs atau pohon menu satu halaman dan diagram status. Keduanya murah diubah sebelum kode ditulis, mahal sesudahnya.

Tentang pola yang menyesatkan: struktur tidak boleh dirancang untuk menjebak, misalnya membuat cara berhenti berlangganan atau mengekspor data sengaja tersembunyi, atau membuat pilihan yang menguntungkan pembuat terpilih diam-diam. Pengguna berhak menemukan jalan keluar. Ini soal etika (C11) dan kepercayaan jangka panjang, serta bisa terkait aturan perlindungan konsumen dan data; cek yang terbaru.

### Contoh catatan tinjauan

Catatan tinjauan yang berguna menyebut tugas, masalah, bukti, dan tindakan. Contoh dari Raka kepada Bayu:

| Masalah | Bukti | Tindakan | Penanggung jawab |
| --- | --- | --- | --- |
| Mengubah harga sulit ditemukan | Tree testing 4 dari 10 | Tambah tautan dari baris pesanan, uji ulang | Bayu |
| Sisa tagihan tidak tampak di pelanggan | Dua pengamatan | Tampilkan total sisa di detail pelanggan | Sinta |
| Belum ada alur koneksi putus | Tinjauan | Gambar tiga keadaan | Bayu |

Bandingkan dengan "menunya kurang enak". Catatan seperti itu tidak bisa dikerjakan dan mengundang perdebatan selera. Sebagai pemimpin, nilai rancangan terhadap tugas pengguna, dan beri desainer ruang memilih bentuk penyelesaiannya.

### Alat AI

Alat AI bisa mengusulkan pengelompokan atau daftar pengecualian yang terlupa. Anggap itu daftar periksa tambahan, bukan bukti tentang penggunamu. Jangan memasukkan data pelanggan asli ke dalamnya.

### Struktur yang tumbuh

Struktur yang baik hari ini bisa sesak setahun lagi. Sebelum menambah menu, tanyakan secara berurutan: apakah ini atribut dari objek yang sudah ada, tindakan pada objek yang sudah ada, atau benar-benar objek baru? "Foto pesanan" adalah atribut. "Cetak daftar kerja" adalah tindakan pada daftar. "Stok bahan" adalah objek baru dengan atribut, tindakan, dan aturan sendiri, sehingga biayanya jauh lebih besar daripada satu tombol.

Ketika harus memindahkan sesuatu yang sudah dipakai, ingat bahwa pengguna lama sudah hafal letaknya. Beri tahu sebelumnya, sediakan penunjuk di tempat lama untuk sementara, dan jangan memindahkan banyak hal sekaligus menjelang musim ramai. Perbaikan struktur yang benar tetap terasa sebagai gangguan bila datang mendadak.

Catat keputusan struktur secara singkat: apa yang dipilih, pilihan lain yang dipertimbangkan, bukti, dan tanggal. Enam bulan kemudian, ketika ada yang bertanya mengapa rekap ada di "Lainnya", jawabannya tidak bergantung pada ingatan. Catatan yang sama memudahkanmu mengakui bila keputusan itu ternyata keliru: yang diperiksa adalah alasan dan buktinya, bukan siapa yang mengusulkan.

### Bila produknya lembar kerja

Semua prinsip di atas berlaku tanpa aplikasi. Di lembar kerja, objek menjadi tab (Pesanan, Pelanggan, Barang), atribut menjadi kolom, hubungan menjadi kode yang dirujuk antartab, dan status menjadi daftar pilihan. Satu baris untuk satu pesanan atau satu baris barang, satu kolom untuk satu hal, tanpa sel gabungan di tengah data, dan harga hanya diubah di satu tempat (lihat PRE3 untuk tekniknya).

Untuk usaha keluarga, ini sering merupakan langkah pertama yang paling masuk akal. Struktur yang diuji selama sebulan di lembar kerja memberi bahan yang jauh lebih baik untuk aplikasi daripada rapat tentang menu. Perhatikan kolom mana yang selalu kosong, catatan apa yang ditulis di pinggir, dan siapa yang berhenti mengisinya serta mengapa. Ketiganya adalah temuan tentang struktur.

## 4.10 Studi Kasus

### Kasus 1: Menu yang mengikuti database

Struktur A Kanvas Pesanan (Dashboard, Transaksi, Master Data, Laporan, Pengaturan) hanya berhasil 4 dari 10 pada tugas mencari pesanan belum dibayar. Banyak peserta membuka "Laporan" lebih dulu.

Alasannya masuk akal dari sudut pengguna: "daftar siapa belum bayar" terdengar seperti laporan. Bukan pengguna yang keliru. Perbaikan: tampilkan tagihan jatuh tempo di "Hari Ini", sediakan penyaring "Menunggu bayar" di "Pesanan", dan tautkan dari rekap. Master Data diganti dengan "Pelanggan" dan "Barang". Lalu uji ulang dengan peserta baru, karena peserta lama sudah belajar.

### Kasus 2: Satu objek, dua tempat

Pelita Jaya punya daftar harga di buku Pak Hasan dan di lembar kerja Dina, dengan angka berbeda untuk lilin ukuran sedang. Pesanan minggu lalu dihitung dengan harga lama.

Masalahnya bukan tampilan. Objek "harga" tidak punya satu sumber. Keputusan: tentukan siapa yang berwenang mengubah harga, satu tempat sebagai sumber, dan baris pesanan menyimpan harga saat dipesan sehingga perubahan tidak mengubah tagihan lama. Riwayat perubahan dicatat. Sebagian dari ini aturan kerja, dan bisa diterapkan bahkan tanpa aplikasi.

### Kasus 3: Fitur yang membengkakkan struktur

Raka ingin menambah "resep warna", "stok bahan", "jadwal karyawan", dan "chat pelanggan" ke menu utama sebelum rilis pertama. Menu akan menjadi delapan.

Periksa terhadap persona dan journey. Tidak satu pun menjawab rintangan teratas, yaitu perubahan pesanan dan status bayar. Resep dan jadwal juga membawa data sensitif. Pilihan wajar: tunda, catat sebagai daftar peluang dengan syarat kapan dipertimbangkan, dan jaga menu utama tetap kecil. Menu yang lebar karena kemungkinan masa depan membuat pengguna sekarang membayar untuk hal yang belum mereka butuhkan.

### Kasus tambahan untuk direnungkan

Sebelum melanjutkan, coba jawab sendiri: bila Pelita Jaya suatu saat menerima pesanan lewat dua orang di dua ponsel, objek dan status mana yang perlu ditambah? Siapa yang harus tahu bila keduanya mencatat pesanan yang sama? Tuliskan dugaanmu, lalu tandai bagian mana yang baru bisa dijawab sesudah mengamati mereka bekerja. Pertanyaan yang belum bisa dijawab adalah agenda riset, bukan celah untuk diisi karangan.

## 4.11 Kesalahan Umum

- Menyusun menu dari tabel database atau struktur tim.
- Menghias layar sebelum objek dan alurnya jelas.
- Memakai dua nama untuk satu hal atau satu nama untuk dua hal.
- Membiarkan menu "Lainnya" menampung hal penting.
- Menganggap card sorting menentukan menu secara otomatis.
- Menulis tugas tree testing yang memakai kata dari nama menu.
- Hanya merancang jalan mulus.
- Menggabungkan status produksi dan status bayar.
- Meminta semua data di awal.
- Menyamakan menyembunyikan menu dengan membatasi akses.
- Mengonfirmasi semua hal sampai konfirmasi tidak dibaca lagi.
- Menyimpulkan persentase dari sampel kecil seolah pasti.

## Rangkuman

Arsitektur informasi adalah susunan, nama, navigasi, pencarian, dan alur yang membuat produk bisa dipakai. Mulai dari inventaris dan model objek: apa bendanya, atribut, tindakan, dan hubungannya. Kelompokkan dengan skema yang sesuai cara pengguna bekerja, beri nama dengan kosakata mereka, satu hal satu nama. Navigasi menjawab di mana saya, bisa ke mana, dan bagaimana kembali. Akses menurut peran membatasi data yang tampil, dan pembatasannya diterapkan di server.

Card sorting memberi petunjuk pengelompokan, tree testing menguji keterjangkauan, keduanya dengan hati-hati terhadap ukuran sampel. Alur tugas mencakup jalan gagal. Diagram status menulis perpindahan yang sah dan siapa boleh melakukannya. Sebagai pemimpin, tinjau tugas, objek, nama, kegagalan, akses, dan bukti sebelum tampilan.

Bila ragu, pilih susunan yang lebih sederhana, uji dengan tugas nyata pengguna, lalu tambahkan bagian baru hanya ketika ada bukti bahwa orang membutuhkannya. Menambah kemudian jauh lebih mudah daripada mencabut menu yang sudah terlanjur dihafal.

## Glosarium

- **Arsitektur informasi**: cara isi dan fungsi disusun, dinamai, dan dihubungkan agar bisa ditemukan dan dipakai.
- **Inventaris isi**: daftar seluruh isi dan fungsi beserta kebutuhannya.
- **Model objek**: daftar benda yang dikelola pengguna beserta atribut, tindakan, dan hubungannya.
- **Skema pengorganisasian**: dasar pengelompokan, misalnya abjad, waktu, atau status.
- **Navigasi**: sarana untuk mengetahui posisi, berpindah, dan kembali.
- **Card sorting**: metode meminta orang mengelompokkan kartu isi.
- **Tree testing**: uji menemukan sesuatu pada pohon menu berbentuk teks.
- **Alur tugas**: urutan langkah dari niat sampai hasil.
- **Diagram status**: keadaan suatu objek dan perpindahan yang sah di antaranya.
- **Jalan gagal**: apa yang terjadi ketika langkah tidak berjalan seperti diharapkan.

## Soal Latihan

### A. Konsep

1. Mengapa menu yang mengikuti tabel database sering menyulitkan pengguna?
2. Apa perbedaan skema pasti dan skema tafsir? Beri contoh masing-masing untuk Kanvas Pesanan.
3. Mengapa status produksi dan status bayar sebaiknya dipisah?
4. Apa bedanya card sorting dan tree testing, dan kapan masing-masing dipakai?
5. Mengapa menyembunyikan menu tidak cukup sebagai pembatasan akses?

### B. Hitungan dan Penerapan

6. Pesanan 120 lilin dengan harga Rp8.000 per lilin, uang muka Rp300.000, lalu dibayar lagi Rp400.000. Hitung nilai, total terbayar, dan sisa. Status bayar apa yang tampil?
7. Card sorting dengan 12 peserta: pasangan "Tambah barang" dan "Ubah harga" disatukan oleh 9, pasangan "Ubah harga" dan "Rekap penjualan" oleh 5, "Atur pengguna" dan "Catat pesanan" oleh 1. Hitung persentasenya dan jelaskan arti rancangan masing-masing.
8. Tree testing 15 peserta: 11 berhasil, 8 di antaranya tanpa mundur. Hitung tingkat keberhasilan, kelangsungan terhadap seluruh peserta, dan kelangsungan di antara yang berhasil. Apa yang akan kamu periksa?
9. Sebuah pusat bantuan memiliki 125 artikel yang dibagi rata. Berapa tingkat yang diperlukan bila setiap tingkat punya 5 pilihan? Bila 12 artikel baru ditambah, apa masalahnya dan apa pilihanmu?
10. Alur lama 16 interaksi, alur baru 10 interaksi, 20 pesanan per hari, 26 hari kerja, 3 detik per interaksi. Hitung penghematan per bulan dalam menit. Mengapa angka ini tidak boleh dijanjikan begitu saja?

### C. Kasus

11. Pelanggan menambah pesanan dari 200 menjadi 300 lilin ketika pengerja sudah menyelesaikan 120. Rancang alur dan status untuk kejadian ini: siapa melihat apa, apa yang dicatat, dan apa yang terjadi bila tanggal kirim tidak bisa dipenuhi.
12. Rekanmu mengusulkan agar tombol ekspor data disembunyikan di tingkat keempat menu "supaya pelanggan tidak mudah pindah". Tanggapi, dan usulkan struktur yang adil.

## Tugas Lapangan: Pohon Menu dan Satu Alur

Pilih satu produk atau proses di usahamu: aplikasi, lembar kerja, atau cara mencatat.

1. Buat inventaris minimal 15 isi atau fungsi dengan frekuensi dan persona (dari bab 3).
2. Buat tabel model objek minimal tiga objek dengan hubungan.
3. Jalankan card sorting terbuka dengan tiga sampai lima orang, dengan persetujuan. Tulis pasangan yang sering bersama.
4. Susun pohon menu satu halaman dan kamus istilah minimal delapan nama.
5. Jalankan tree testing dengan tiga tugas pada tiga sampai lima orang yang tidak ikut card sorting bila mungkin. Catat keberhasilan dan langkah pertama.
6. Gambar satu alur tugas termasuk tiga jalan gagal, dan satu diagram status.
7. Tulis dua perubahan yang kamu lakukan akibat hasil uji.

Gunakan data contoh, bukan data pelanggan asli.

## Bacaan Lanjutan

- Louis Rosenfeld, Peter Morville, dan Jorge Arango, Information Architecture: For the Web and Beyond. Rujukan utama tentang organisasi, label, navigasi, dan pencarian.
- Donna Spencer, Card Sorting: Designing Usable Categories. Panduan praktis merancang dan menganalisis card sorting.
- Abby Covert, How to Make Sense of Any Mess. Pengantar ringkas menata informasi.
- Steve Krug, Don't Make Me Think. Prinsip dasar navigasi dan kejelasan.
- Don Norman, The Design of Everyday Things. Tentang kesalahan, umpan balik, dan pencegahan.
