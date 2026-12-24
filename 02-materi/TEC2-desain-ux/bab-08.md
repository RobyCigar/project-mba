# Bab 8. Desain Layanan

> TEC2 Desain Produk dan Pengalaman Pengguna, bab 8. Bab sebelumnya banyak membahas layar. Bab ini melihat seluruh pengalaman, termasuk yang terjadi di telepon, di gudang, di meja produksi, dan di antara dua orang yang saling menunggu. Persona dan journey sudah dibahas di bab 3, antrean dan kapasitas di C07, proses dan SOP di OPS1. Semua itu dipakai di sini, tidak diulang. Studio Kanvas, Pabrik Lilin Pelita Jaya, dan produk "Kanvas Pesanan" adalah contoh fiktif. Semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan produk, antarmuka, dan layanan, serta melihat ketiganya sebagai satu pengalaman.
2. Menyusun cetak biru layanan (service blueprint) dari kegiatan pelanggan sampai proses pendukung.
3. Menemukan titik gagal, waktu tunggu, dan serah terima yang rapuh.
4. Menulis janji layanan yang bisa ditepati dan merancang pemulihan saat gagal.
5. Menguji rancangan layanan dengan murah sebelum membangun perangkat lunak.
6. Mengukur pengalaman layanan tanpa membebani karyawan atau melanggar privasi.
7. Memimpin perubahan layanan bersama orang yang menjalankannya.

## Cara Belajar Bab Ini

Sediakan sekitar sembilan sampai sepuluh jam: tiga setengah jam membaca, dua jam soal latihan, dan sisanya untuk tugas lapangan. Siapkan satu kejadian nyata, misalnya pesanan terakhir dari pertanyaan pertama sampai barang diterima. Siapkan juga kertas besar atau papan tulis. Cetak biru layanan paling jujur bila dibuat bersama orang yang mengerjakannya, bukan sendirian dari ingatan.

## 8.1 Layanan sebagai Pengalaman

Pelanggan tidak membeli layar. Ia membeli hasil: lilin yang warnanya sesuai untuk acara hari Sabtu, atau pesanan tokonya yang tercatat tanpa tercecer. Untuk sampai ke sana ia melewati pesan, menunggu jawaban, mengirim uang muka, bertanya ulang, menerima paket, dan mungkin mengeluh. Kumpulan kejadian itulah layanan.

Tiga hal sering tercampur:

| Istilah | Contoh | Yang dirancang |
| --- | --- | --- |
| Produk | Lilin, atau aplikasi Kanvas Pesanan | Benda atau fitur yang diserahkan |
| Antarmuka | Form pesanan, halaman status | Titik tempat orang berinteraksi dengan sistem |
| Layanan | Seluruh pemesanan sampai selesai, termasuk bantuan | Urutan kegiatan, orang, alat, dan aturan yang menghasilkan pengalaman |

Antarmuka yang indah tidak menolong bila setelah tombol "Pesan" tidak ada yang membaca pesanan sampai besok. Sebaliknya, layanan yang baik bisa berjalan dengan alat sederhana: buku tulis, telepon, dan janji yang ditepati.

### Dua sisi layanan

Setiap layanan punya sisi depan yang dilihat pelanggan dan sisi belakang yang tidak. Pelanggan melihat balasan "warna krem tersedia". Ia tidak melihat bahwa untuk menulis balasan itu Dina harus berjalan ke gudang, menanyakan campuran warna kepada Pak Hasan yang sedang menuang, lalu menghitung bahan. Banyak masalah pengalaman berakar di belakang.

### Momen yang menentukan

Jan Carlzon, pemimpin maskapai SAS pada 1980-an, mempopulerkan istilah momen kebenaran (moment of truth): saat singkat ketika pelanggan berhadapan dengan sebagian organisasi dan membentuk penilaian. Tidak semua momen sama bobotnya. Untuk pesanan lilin, momen yang berat biasanya: balasan pertama, konfirmasi harga dan tanggal, saat barang diterima, dan saat ada masalah. Cari momen berat itu, lalu pastikan ia tidak bergantung pada keberuntungan.

### Mengapa pemimpin produk perlu memahami ini

Studio Kanvas membangun aplikasi pencatatan pesanan. Kalau timnya hanya merancang layar, mereka bisa membuat form bagus yang menambah kerja Dina: pesanan datang dari form, tetapi pelanggan tetap menelepon untuk memastikan, dan Pak Hasan tetap mencatat di buku. Tiga sumber catatan lebih buruk daripada satu. Menilai desain berarti menilai dampaknya pada seluruh layanan.

### Ciri yang membuat layanan sulit dirancang

Barang bisa diperiksa sebelum dijual. Sebagian layanan baru ada saat dijalankan: balasan Dina, cara karyawan menyerahkan paket, penjelasan saat terjadi keterlambatan. Hasilnya berbeda menurut siapa yang bertugas, jam berapa, dan seberapa sibuk. Pelanggan juga ikut mengerjakan sebagian layanan, misalnya mengisi data atau memilih warna, sehingga instruksi yang buruk kepada pelanggan menjadi kerja ulang bagi usaha. Dan waktu yang terlewat tidak bisa disimpan: jam Pak Hasan yang habis menjawab pertanyaan berulang tidak bisa dipakai lagi untuk menuang.

Karena itu desain layanan tidak mencoba membuat setiap kejadian sama persis. Ia menentukan apa yang harus selalu benar (jumlah, warna, tanggal, uang), apa yang boleh disesuaikan orang di depan (nada bicara, bantuan tambahan kecil), dan apa yang terjadi bila sesuatu di luar rencana. Naskah yang terlalu kaku membuat karyawan tidak bisa menolong. Tanpa standar sama sekali, mutu bergantung pada suasana hati.

## 8.2 Dari Journey ke Cetak Biru

Journey map (bab 3) menggambarkan pengalaman dari sudut pengguna: tahap, tindakan, pikiran, perasaan, hambatan. Cetak biru layanan melanjutkannya ke bawah: apa yang harus dilakukan organisasi agar tiap tahap berjalan. Teknik ini diperkenalkan G. Lynn Shostack pada 1984 dalam tulisan tentang merancang jasa, dan dikembangkan peneliti lain, antara lain Mary Jo Bitner dan rekan.

### Lapisan cetak biru

| Lapisan | Isi |
| --- | --- |
| Bukti fisik atau digital | Hal yang dilihat atau dipegang pelanggan: pesan, nota, paket, label |
| Tindakan pelanggan | Apa yang dilakukan pelanggan, berurutan |
| Sisi depan | Tindakan orang atau sistem yang terlihat pelanggan |
| Sisi belakang | Tindakan yang tidak terlihat tetapi untuk pelanggan itu |
| Proses pendukung | Hal yang mendukung semua pesanan: stok bahan, pencatatan, pemasok, sistem |

Tiga garis memisahkan lapisan: garis interaksi (antara pelanggan dan sisi depan), garis keterlihatan (antara sisi depan dan belakang), dan garis interaksi internal (antara sisi belakang dan proses pendukung). Di tiap persilangan garis ada serah terima, dan serah terima adalah tempat informasi paling sering hilang.

### Kapan dibuat

Cetak biru berguna saat:

- Keluhan berulang tetapi tidak jelas siapa yang salah.
- Kamu akan mengganti cara kerja atau memasang perangkat lunak.
- Orang baru akan mengambil alih sebagian layanan.
- Ada layanan baru, misalnya pesanan khusus untuk acara.

Tidak perlu cetak biru untuk setiap urusan. Perubahan kecil pada satu teks tidak butuh papan besar.

### Keadaan sekarang dan keadaan yang diinginkan

Buat dulu cetak biru keadaan sekarang, apa adanya, termasuk jalan pintas dan hal yang "sebenarnya tidak boleh" tetapi terjadi. Bila orang hanya menggambar SOP ideal, cetak biru tidak akan menunjukkan di mana masalahnya. Baru sesudah itu buat cetak biru yang diinginkan dan bandingkan.

## 8.3 Membuat Cetak Biru Langkah demi Langkah

### Langkah 1: pilih satu skenario sempit

"Seluruh bisnis lilin" terlalu luas. Pilih misalnya: "Toko suvenir lama memesan 100 lilin warna khusus untuk diambil dua minggu lagi." Skenario sempit memaksa kejelasan. Skenario lain dibuat terpisah.

### Langkah 2: kumpulkan fakta

Ikuti satu atau dua pesanan nyata. Tanyakan kepada tiap orang: apa yang kamu terima, apa yang kamu lakukan, apa yang kamu teruskan, dan kapan kamu harus menunggu. Lihat percakapan atau catatan, dengan izin. Ambil hanya yang perlu dan jangan menyalin nama, nomor telepon, atau isi pesan pribadi ke papan yang akan difoto.

### Langkah 3: tulis tindakan pelanggan

```
1. Bertanya lewat pesan: warna, jumlah, tanggal
2. Menunggu balasan
3. Menyetujui harga dan tanggal
4. Membayar uang muka
5. Menunggu produksi
6. Mengambil dan memeriksa barang
7. Melunasi
8. Menghubungi bila ada masalah
```

### Langkah 4: tambahkan sisi depan, belakang, dan pendukung

| Tindakan pelanggan | Sisi depan | Sisi belakang | Pendukung |
| --- | --- | --- | --- |
| Bertanya lewat pesan | Dina membalas "kami cek dulu" | Dina mencatat di buku | Daftar harga |
| Menyetujui harga | Dina mengirim harga dan tanggal | Dina bertanya ke Pak Hasan soal warna dan jadwal | Stok bahan, pemasok |
| Membayar uang muka | Dina mengonfirmasi penerimaan | Dina memberi tahu Pak Hasan | Rekening, buku kas |
| Menunggu produksi | Tidak ada komunikasi | Pak Hasan dan karyawan memproduksi | Jadwal, cetakan, bahan |
| Mengambil barang | Karyawan menyerahkan, Dina menagih | Pengemasan dan penghitungan | Kemasan |

Perhatikan baris "menunggu produksi": sisi depan kosong. Pelanggan tidak mendengar apa-apa selama dua minggu, lalu bertanya, lalu Dina harus memotong pekerjaan Pak Hasan untuk mencari jawaban.

### Langkah 5: tandai masalah

Gunakan tiga tanda sederhana:

- G untuk titik gagal (informasi bisa salah atau hilang).
- T untuk menunggu (tidak ada yang mengerjakan).
- P untuk pengetahuan yang hanya ada di satu kepala.

Di contoh di atas, warna khusus adalah P: takaran hanya dikuasai Pak Hasan. Cetak biru tidak bermaksud menyalin takaran ke papan; rahasia produksi punya tempat tersendiri dengan akses terbatas (lihat OPS1 soal pengetahuan tacit). Yang dicatat hanya bahwa layanan bergantung pada satu orang.

### Langkah 6: rancang perbaikan dan uji

Jangan langsung mendesain ulang semuanya. Pilih dua atau tiga masalah yang paling mahal, rancang perubahan kecil, coba, lalu lihat.

### Contoh terpandu: pertanyaan untuk tiap kotak

Saat duduk bersama Dina, Raka tidak bertanya "bagaimana prosesnya?", karena jawabannya cenderung versi ideal. Ia bertanya tentang satu pesanan tertentu:

| Pertanyaan | Jawaban Dina (fiktif) | Yang dicatat |
| --- | --- | --- |
| Pesan itu masuk lewat apa? | "Ke ponsel saya, malam" | Masuk di luar jam kerja |
| Apa yang kamu lakukan pertama? | "Balas, nanti dicek" | Tidak ada waktu yang dijanjikan |
| Kapan kamu tahu warnanya bisa? | "Waktu Ayah istirahat" | T dan P: menunggu satu orang |
| Di mana catatannya? | "Buku, dan sebagian di pesan" | G: dua sumber |
| Kalau kamu sakit hari itu? | "Ya tertunda" | Tidak ada pengganti |
| Kapan pelanggan tahu pesanannya jalan? | "Kalau dia tanya" | Sisi depan kosong |

Perhatikan bahwa pertanyaan "kalau kamu sakit?" mengungkap hal yang tidak muncul di proses normal. Tambahkan juga "apa yang paling sering membuatmu mengulang pekerjaan?" dan "apa yang kamu lakukan tetapi tidak diminta siapa pun?". Jawaban terakhir sering memperlihatkan pemeriksaan diam-diam yang menyelamatkan pesanan, dan yang akan hilang bila prosesnya diganti tanpa disadari.

### Cetak biru yang diinginkan

Setelah keadaan sekarang jelas, gambar versi yang diinginkan hanya untuk bagian yang bermasalah.

| Tindakan pelanggan | Sisi depan | Sisi belakang | Pendukung |
| --- | --- | --- | --- |
| Bertanya | Balasan pengakuan dengan batas waktu jawab | Pesanan masuk satu catatan dengan kolom wajib | Daftar warna standar dan harga |
| Menyetujui | Ringkasan dan tanggal dikirim untuk dikonfirmasi | Cek stok sebelum tanggal dijanjikan | Catatan stok bahan |
| Membayar | Bukti terima uang muka | Status menjadi "uang muka masuk" | Buku kas |
| Menunggu | Kabar saat status berubah | Status ditandai sekali sehari | Penanggung jawab status |
| Mengambil | Periksa bersama terhadap ringkasan | Kemas sesuai catatan | Sampel acuan warna |

Bandingkan dua tabel. Perubahan pentingnya bukan teknologi: ada satu catatan, ada batas waktu, ada orang yang menandai status, dan ada pemeriksaan stok sebelum janji. Perangkat lunak baru berguna setelah hal-hal itu disepakati.

## 8.4 Serah Terima dan Titik Gagal

### Serah terima

Setiap kali informasi pindah dari satu orang atau alat ke yang lain, sesuatu bisa berubah: "krem muda" menjadi "krem", "Sabtu" menjadi "Sabtu minggu depan". Cara mengurangi:

- Satu catatan pesanan yang dipercaya bersama, bukan salinan di tiga tempat.
- Kolom wajib yang jelas: jumlah, warna dengan kode atau contoh, tanggal ambil, uang muka, penanggung jawab.
- Konfirmasi balik: ringkasan dikirim ke pelanggan untuk disetujui.
- Status yang jelas: ditanyakan, disetujui, uang muka masuk, diproduksi, siap, selesai.

Satu catatan yang dipercaya lebih penting daripada alatnya. Kanvas Pesanan bisa menjadi catatan itu hanya bila semua orang sepakat memakainya dan ia lebih mudah daripada buku.

### Menemukan titik gagal

Untuk tiap langkah, tanyakan empat hal: apa yang bisa salah, seberapa sering, seberapa parah akibatnya, dan seberapa cepat ketahuan. Kesalahan yang baru ketahuan saat barang diserahkan adalah yang paling mahal.

| Titik gagal | Akibat | Ketahuan kapan | Pencegahan |
| --- | --- | --- | --- |
| Warna salah dipahami | 100 lilin ditolak | Saat diambil | Contoh warna fisik atau sampel disetujui sebelum produksi |
| Tanggal salah catat | Acara pelanggan gagal | Saat ditanyakan | Ringkasan dikirim dan dikonfirmasi |
| Uang muka tidak tercatat | Sengketa pembayaran | Saat pelunasan | Catat saat diterima, kirim bukti |
| Bahan kurang | Terlambat | Saat mulai produksi | Cek stok sebelum menjanjikan tanggal |

Pencegahan yang membuat kesalahan sulit terjadi, misalnya tanggal dipilih dari kalender dan ditampilkan dengan nama hari, lebih andal daripada mengingatkan orang agar teliti. OPS2 membahas pencegahan kesalahan lebih jauh.

### Jalur yang tidak rapi

Layanan nyata penuh pengecualian: pelanggan mengubah jumlah, listrik padam, karyawan sakit, pemasok terlambat. Rancang minimal untuk tiga pengecualian yang paling sering: perubahan pesanan, keterlambatan, dan pembatalan. Untuk masing-masing tentukan siapa memutuskan, apa yang dikatakan kepada pelanggan, dan apa yang terjadi pada uang muka. Aturan uang muka harus diberitahukan sebelum pelanggan membayar, dan sebaiknya diperiksa kesesuaiannya dengan ketentuan perlindungan konsumen yang berlaku.

### Memilih masalah yang dikerjakan

Cetak biru biasanya menghasilkan lebih banyak masalah daripada yang bisa ditangani. Pilih dengan tiga pertanyaan: seberapa sering terjadi, seberapa berat akibatnya bagi pelanggan atau usaha, dan seberapa mudah diubah oleh orang yang ada. Masalah yang sering dan ringan bisa diperbaiki sambil jalan. Masalah yang jarang tetapi berat, misalnya salah warna pada pesanan acara, butuh pencegahan walau frekuensinya rendah. Hindari memilih hanya yang paling mudah atau yang paling menarik secara teknis.

Tulis tiap pilihan sebagai satu kalimat: "Kami akan mengubah [apa] agar [siapa] tidak lagi [mengalami apa], dan kami tahu berhasil bila [ukuran]." Contoh: "Kami akan mengirim ringkasan pesanan untuk dikonfirmasi agar toko tidak lagi menerima jumlah yang salah, dan kami tahu berhasil bila tidak ada sengketa jumlah selama sebulan."

## 8.5 Waktu Tunggu

Pelanggan merasakan total waktu, bukan hanya waktu kerja. Pisahkan keduanya.

| Langkah | Waktu kerja (menit) | Waktu tunggu sebelumnya (menit) |
| --- | --- | --- |
| Membaca dan mencatat pertanyaan | 6 | 180 |
| Mengecek stok dan bertanya soal warna | 10 | 240 |
| Menghitung dan mengirim harga | 5 | 120 |
| Menerima persetujuan dan uang muka | 5 | 600 |
| Menjadwalkan produksi | 5 | 1.440 |
| Jumlah | 31 | 2.580 |

```
Total waktu      = 31 + 2.580 = 2.611 menit
Efisiensi aliran = 31 / 2.611 = 1,2%
```

Efisiensi aliran adalah bagian waktu total yang benar-benar dipakai mengerjakan. Di sini hampir seluruh waktu adalah menunggu. Mempercepat Dina mengetik harga dari 5 menjadi 2 menit hampir tidak terasa. Mengurangi tunggu 240 menit saat bertanya soal warna, misalnya dengan daftar warna standar yang boleh dijawab Dina sendiri, jauh lebih berarti.

Hati-hati dengan dua hal. Pertama, sebagian tunggu milik pelanggan (menimbang harga) dan tidak selalu bisa atau perlu dipangkas. Kedua, menit ini dihitung dalam waktu jam kalender atau jam kerja; pilih satu dan konsisten.

### Persediaan pekerjaan yang menunggu

Antrean pesanan yang belum selesai punya hubungan sederhana dengan laju penyelesaian, yang dikenal sebagai hukum Little (dibahas di C07):

```
Waktu rata-rata dalam sistem = Pesanan yang sedang berjalan / Laju selesai
```

Bila ada 12 pesanan berjalan dan rata-rata selesai 4 per hari, rata-rata waktu sebuah pesanan sekitar 3 hari. Hubungan ini berlaku untuk rata-rata pada keadaan yang cukup stabil. Gunanya bagi desain layanan: untuk memendekkan waktu, selesaikan yang sedang berjalan sebelum menerima lebih banyak, atau naikkan laju selesai.

### Membuat tunggu terasa jelas

Kalau tunggu tidak bisa dihilangkan, kurangi ketidakpastiannya. "Harga dan tanggal kami kirim paling lambat besok pukul 12" lebih baik daripada diam. Beri kabar di titik yang berarti: uang muka diterima, produksi dimulai, siap diambil. Jangan mengirim kabar yang tidak benar, misalnya "sedang diproduksi" padahal bahan belum ada, hanya agar pelanggan tenang. Begitu ketahuan, kepercayaan hilang.

### Jalur dan bentuk komunikasi

Pelanggan datang lewat beberapa jalur: pesan singkat, telepon, datang langsung, atau form daring. Layanan yang baik tidak memaksa semua lewat satu jalur, tetapi mengalirkan semuanya ke satu catatan. Tentukan untuk tiap jalur siapa menerima, bagaimana dicatat, dan bentuk konfirmasi yang dikirim balik. Pesanan telepon, misalnya, tetap mendapat ringkasan tertulis. Ini melindungi kedua pihak dan membantu pelanggan yang sulit mengingat atau mendengar.

Jalur berlebihan juga biaya. Bila pesanan datang dari lima tempat dan tidak ada yang memeriksa dua di antaranya, lebih baik menutup dua jalur itu dengan pemberitahuan yang jelas daripada membiarkan pesan tidak terjawab. Keputusan menutup jalur perlu melihat siapa yang bergantung padanya, terutama pelanggan lama.

## 8.6 Janji Layanan

Janji layanan adalah pernyataan tentang apa yang akan pelanggan dapatkan dan kapan. Janji yang baik spesifik, bisa diperiksa, dan bisa ditepati pada minggu yang sibuk, bukan hanya minggu yang santai.

| Janji kabur | Janji yang bisa diperiksa |
| --- | --- |
| "Fast response" | "Pesan di hari kerja dibalas dalam 2 jam pada pukul 08.00-16.00" |
| "Pesanan cepat selesai" | "Tanggal ambil kami tetapkan setelah stok dicek; bila berubah, kami kabari minimal 3 hari sebelumnya" |
| "Garansi puas" | "Lilin cacat produksi diganti bila dilaporkan dalam 7 hari dengan foto" |

Angka di tabel hanya contoh. Tetapkan angkamu dari data: berapa lama sebenarnya balasan sekarang, lalu perbaiki sedikit demi sedikit. Menulis "2 jam" ketika rata-rata sekarang enam jam hanya menciptakan kegagalan baru.

### Mengukur pemenuhan

```
Pemenuhan janji = Jumlah yang dipenuhi / Jumlah yang dijanjikan
```

Kalau 46 dari 50 pesan dibalas dalam batas, pemenuhan 92%. Lihat juga sisanya: empat pesan yang terlambat, seberapa lama, dan polanya. Rata-rata yang bagus bisa menyembunyikan satu pelanggan yang dibalas dua hari kemudian.

### Standar di belakang janji

Janji di depan butuh standar di belakang: siapa membaca pesan pada jam berapa, siapa pengganti bila ia tidak ada, apa yang boleh dijawab tanpa bertanya. Daftar "boleh dijawab sendiri" (harga standar, warna yang tersedia, jam ambil) mengurangi interupsi kepada pemilik dan mempercepat balasan. Ini sekaligus delegasi yang jelas: batasnya tertulis.

### Kapan menolak

Layanan yang baik juga tahu kapan berkata tidak. Bila kapasitas penuh, lebih baik menawarkan tanggal yang lebih jauh daripada menerima lalu mengecewakan. Siapkan kalimatnya: jujur, menawarkan pilihan, tanpa menyalahkan pelanggan.

## 8.7 Pemulihan Layanan

Kegagalan akan terjadi. Rancangan yang baik menyiapkannya lebih dulu, sehingga orang di depan tidak harus berimprovisasi sambil dimarahi.

### Empat langkah pemulihan

1. **Akui.** Sebut kejadiannya tanpa berputar-putar. "Kami salah mencatat warna."
2. **Perbaiki keadaan pelanggan.** Apa yang ia butuhkan sekarang: pengganti, pengiriman sebagian, pengembalian uang, atau waktu tambahan.
3. **Beri kabar sampai tuntas.** Sebut kapan kabar berikutnya, dan penuhi.
4. **Perbaiki sebabnya.** Catat, cari akar masalah (OPS2 bab 5), ubah proses, dan beri tahu karyawan bahwa tujuannya memperbaiki, bukan menghukum.

### Wewenang di depan

Pemulihan gagal bila setiap keputusan kecil harus menunggu pemilik. Tetapkan batas yang boleh diputuskan orang depan, misalnya mengganti barang cacat sampai nilai tertentu atau memberi ongkos kirim gratis. Di atas batas, naikkan ke pemilik dengan tenggat jawaban. Batas itu juga melindungi usaha dari janji berlebihan.

### Yang tidak boleh

Jangan menyuruh karyawan berpura-pura kesalahan ada pada pelanggan. Jangan menghapus ulasan jujur atau membayar ulasan baik palsu untuk menutupi kegagalan. Jangan membuat pembatalan atau pengembalian sengaja rumit agar orang menyerah. Semua itu merusak kepercayaan dan bisa melanggar aturan.

### Belajar dari keluhan

Keluhan adalah data gratis. Catat jenisnya, tanpa menyimpan lebih banyak data pribadi dari yang perlu. Sebulan sekali, lihat tiga jenis terbanyak. Sebagian kontak bukan keluhan tetapi tanda layanan gagal memberi informasi: "pesanan saya sudah sampai mana?" Kontak semacam ini sering disebut permintaan akibat kegagalan (failure demand, istilah yang dipopulerkan John Seddon): pekerjaan yang muncul karena sesuatu tidak dilakukan dengan benar sebelumnya. Menghilangkan sebabnya lebih baik daripada menjawabnya lebih cepat.

### Menyiapkan kalimat sebelum dibutuhkan

Orang yang panik menulis kalimat yang buruk. Siapkan kerangka untuk tiga keadaan yang paling sering, lalu biarkan orang depan menyesuaikan.

```
Terlambat
"Pak/Bu, pesanan [nomor] tidak bisa selesai [tanggal lama] karena
[sebab singkat dan benar]. Yang bisa kami siapkan: [sebagian] pada
[tanggal], sisanya [tanggal]. Bila tidak cocok, kami bisa [pilihan].
Kami kabari lagi [waktu]."

Barang tidak sesuai
"Maaf, hasilnya tidak sesuai. Boleh kami minta foto dan jumlah yang
bermasalah? Hari ini kami periksa, dan paling lambat [waktu] kami
sampaikan penggantiannya."

Tidak bisa menerima pesanan
"Untuk tanggal itu kapasitas kami sudah penuh. Yang bisa kami janjikan
[tanggal]. Kalau mendesak, kami tidak ingin menjanjikan yang tidak
bisa kami penuhi."
```

Kerangka ini bukan tameng. Bagian dalam kurung harus diisi fakta; "karena kendala teknis" untuk semua hal terdengar mengelak. Jangan meminta foto atau data yang tidak akan dipakai. Setelah dipakai beberapa kali, perbaiki kalimatnya berdasarkan pertanyaan lanjutan yang muncul.

### Memeriksa apakah pemulihan selesai

Kasus belum tutup ketika balasan terkirim. Catat tanggal tutup, apa yang diberikan, biayanya, dan apakah pelanggan mengatakan sudah selesai. Lihat juga sebabnya: bila kejadian yang sama muncul dua kali, perbaikan sebelumnya belum menyentuh akar. Biaya pemulihan yang dicatat memberi alasan konkret untuk berinvestasi dalam pencegahan, misalnya sampel warna atau catatan pesanan tunggal.

## 8.8 Layanan di Sekitar Software

Produk software juga punya layanan di luar layar: pendaftaran, pemindahan data, pelatihan, dukungan, penagihan, dan berhenti berlangganan. Pembeli kecil sering menilai justru dari bagian ini.

### Orientasi awal

Dina mencoba Kanvas Pesanan. Masalahnya bukan menekan tombol, melainkan: dari mana memasukkan 40 pelanggan yang ada di ponsel dan buku? Siapa mengajari karyawan? Apa yang terjadi bila besok sibuk dan orang kembali ke buku?

Rancangan layanan orientasi bisa mencakup:

- Daftar periksa mulai yang singkat, dengan contoh pesanan.
- Bantuan mengimpor data, dengan persetujuan pemilik data, hanya kolom yang perlu.
- Masa berjalan ganda pendek (buku dan aplikasi) dengan tanggal berakhir, agar tidak selamanya dua catatan.
- Kontak bantuan yang jelas dan jam layanannya.
- Cek setelah seminggu: tugas mana yang masih dikerjakan di luar aplikasi, dan mengapa.

### Dukungan

Tim dua sampai tiga orang tidak bisa berjaga 24 jam. Nyatakan jam dukungan dengan jujur, sediakan jawaban tertulis untuk pertanyaan umum, dan buat jalur darurat untuk masalah yang menghentikan usaha pelanggan. Setiap pertanyaan berulang adalah petunjuk untuk memperbaiki layar, teks, atau orientasi.

Catatan akses data: bila tim perlu melihat akun pelanggan untuk membantu, minta izin, batasi waktu dan cakupan, dan catat siapa mengakses. Jangan meminta kata sandi pelanggan.

### Berhenti dan membawa data

Rancang juga jalan keluar. Pelanggan harus bisa mengekspor pesanannya dalam bentuk yang bisa dibuka, membatalkan dengan langkah yang jelas, dan tahu kapan datanya dihapus. Layanan yang mempersulit keluar tampak menguntungkan sebentar, lalu merusak reputasi.

### Otomasi dan AI

Bot atau asisten AI bisa menjawab pertanyaan rutin, tetapi rancang tiga hal: pelanggan tahu bahwa ia berbicara dengan mesin, ada jalan mudah ke manusia, dan mesin tidak menjanjikan hal yang belum dipastikan seperti tanggal atau harga khusus. Periksa sampel percakapan secara berkala, dan jangan kirim data pribadi ke layanan luar tanpa dasar dan pemberitahuan. Keputusan yang berdampak uang atau kepercayaan sebaiknya tetap disetujui orang.

### Privasi di sepanjang layanan

Data pelanggan mengalir lewat layanan: nama, nomor telepon, alamat, riwayat pesanan, dan kadang acara pribadi seperti pernikahan. Untuk tiap titik di cetak biru, tanyakan: data apa yang dibutuhkan untuk langkah ini, siapa yang perlu melihatnya, di mana disimpan, dan kapan dihapus. Karyawan yang mengemas hanya perlu nomor pesanan, warna, jumlah, dan tanggal, bukan seluruh percakapan.

Jangan memakai nomor dari pesanan untuk promosi tanpa persetujuan. Indonesia memiliki UU Pelindungan Data Pribadi (UU Nomor 27 Tahun 2022); cek kewajiban dan aturan turunan terbaru yang berlaku untuk usahamu. Kepercayaan adalah bagian dari layanan, dan satu daftar pelanggan yang tersebar bisa merusaknya.

### Orang yang menjalankan juga pengguna

Sisi belakang punya pengguna: Dina, karyawan, dan Pak Hasan. Alat yang menyulitkan mereka akan menghasilkan layanan yang buruk, walaupun tampilan pelanggannya cantik. Periksa: apakah bisa dipakai dengan tangan kotor atau sambil berdiri, apakah teksnya terbaca, apakah butuh berapa ketukan untuk menandai status, dan apa yang terjadi saat sinyal hilang. Prinsip aksesibilitas pada bab 7 berlaku bagi mereka juga.

Perhatikan beban emosional. Orang di depan yang harus menyampaikan kabar buruk perlu kalimat yang disiapkan, wewenang yang jelas, dan dukungan pemilik ketika pelanggan bersikap kasar. Pemulihan layanan yang hanya mengandalkan kesabaran karyawan tidak bertahan lama.

## 8.9 Menguji Rancangan Layanan

Layanan bisa diuji sebelum ada perangkat lunak. Caranya lebih murah dan sering lebih jujur.

### Permainan peran

Satu orang menjadi pelanggan, lainnya menjalankan peran dengan kertas dan ponsel. Mainkan skenario normal dan satu skenario sulit (pelanggan mengubah jumlah dua hari sebelum ambil). Catat di mana orang berhenti dan bertanya "lalu siapa?".

### Simulasi manual di balik layar

Sebelum membangun sistem status otomatis, Dina bisa mengirim pesan status secara manual selama dua minggu. Kalau pelanggan tidak peduli, kamu menghemat pekerjaan. Kalau pertanyaan "sudah sampai mana?" turun, kamu punya alasan membangunnya. Jujurlah bila pelanggan bertanya siapa yang mengirim; simulasi tidak boleh menipu orang tentang apa yang mereka alami atau bagaimana data mereka dipakai.

### Uji coba terbatas

Jalankan rancangan baru pada sebagian kecil pesanan, misalnya dua pelanggan lama yang bersedia, selama dua minggu. Sepakati lebih dulu apa yang dianggap berhasil, apa yang membuat uji coba dihentikan, dan bagaimana pesanan tetap aman bila cara baru gagal.

| Pertanyaan | Contoh ukuran | Ambang yang disepakati di awal |
| --- | --- | --- |
| Apakah pesanan lengkap sejak awal? | Persen tanpa tanya ulang | Minimal 80% |
| Apakah pelanggan masih bertanya status? | Jumlah pertanyaan status per 10 pesanan | Turun dari 7 menjadi paling banyak 3 |
| Apakah beban Dina bertambah? | Menit administrasi per pesanan | Tidak naik lebih dari 3 menit |

Uji coba kecil tidak membuktikan dengan kepastian statistik. Ia memberi sinyal awal dan menemukan hal yang tidak terpikir.

### Libatkan yang menjalankan

Karyawan dan Pak Hasan tahu hal yang tidak ada di cetak biru. Ajak mereka menggambar, bukan hanya diberi tahu hasil. Jelaskan bahwa cetak biru tentang cara kerja, bukan menilai orang. Bila perubahan menambah kerja di satu titik agar menghemat di titik lain, katakan terus terang dan sepakati bagaimana bebannya dibagi.

### Memimpin perubahannya

Cetak biru dan uji coba tidak mengubah apa pun tanpa orang yang bertanggung jawab. Untuk tiap perubahan tulis satu nama pemilik, apa yang berhenti dilakukan (bukan hanya yang ditambah), tanggal mulai, dan tanggal tinjau. Bagian "berhenti dilakukan" sering terlupa: bila catatan baru dipakai tetapi buku lama tetap diisi, beban naik dan orang akan memilih salah satu secara diam-diam.

Bagi kamu yang terbiasa mendelegasikan, delegasikan pekerjaan menjalankan uji, tetapi hadirlah saat tinjauan dan saat keluhan pertama dibahas. Keputusan yang menyentuh cara kerja ayah atau karyawan senior perlu dibicarakan sebagai usul yang bisa dibatalkan, dengan menunjukkan masalah dari pesanan nyata, bukan sebagai vonis bahwa cara lama salah. Cara lama biasanya menyimpan alasan yang belum kamu ketahui; tanyakan dulu. Konteks hubungan keluarga dalam usaha dibahas di FAM1.

## 8.10 Mengukur Pengalaman Layanan

Metrik produk seperti aktivasi dan retensi dibahas di TEC1. Untuk layanan, ukur beberapa hal yang dekat dengan pengalaman:

| Ukuran | Arti | Cara mengumpulkan |
| --- | --- | --- |
| Waktu dari tanya sampai harga | Kecepatan momen awal | Cap waktu pesan |
| Pesanan lengkap sejak awal | Mutu pengumpulan informasi | Kolom wajib terisi tanpa tanya ulang |
| Kontak ulang per pesanan | Kejelasan komunikasi | Hitung pertanyaan status |
| Pesanan tepat tanggal | Keandalan | Tanggal janji dibanding tanggal selesai |
| Komplain per 100 pesanan | Mutu hasil | Catatan keluhan |
| Menit administrasi per pesanan | Beban sisi belakang | Sampel pengukuran beberapa hari |

Kumpulkan sedikit ukuran dengan konsisten. Ukuran waktu karyawan dipakai untuk memperbaiki proses, bukan mengawasi diam-diam. Beri tahu apa yang diukur dan mengapa.

### Menanyakan pelanggan

Satu pertanyaan setelah pesanan selesai cukup: "Adakah bagian dari pemesanan ini yang merepotkan?" Terima jawaban "tidak ada" tanpa mendesak. Jangan hanya mengundang pelanggan yang senang, dan jangan memberi imbalan untuk nilai tinggi.

### Membaca angka dengan hati-hati

Bulan ramai seperti menjelang hari raya atau musim pernikahan punya pola berbeda. Bandingkan dengan periode yang setara, dan catat hal lain yang berubah bersamaan. Dengan puluhan pesanan, selisih beberapa persen bisa kebetulan.

### Contoh terpandu: apakah perubahan berhasil?

Pelita Jaya contoh menjalankan uji coba kabar status selama dua minggu. Angka ilustrasi:

| Ukuran | Sebelum | Selama uji |
| --- | --- | --- |
| Pesanan | 20 | 22 |
| Pertanyaan status | 14 | 6 |
| Pertanyaan status per 10 pesanan | 7,0 | 2,7 |
| Menit admin per pesanan | 18 | 20 |
| Pesanan tepat tanggal | 16 dari 20 (80%) | 18 dari 22 (82%) |

```
Sebelum : 14 / 20 x 10 = 7,0
Selama  :  6 / 22 x 10 = 2,7
```

Pertanyaan status turun tajam. Beban admin naik 2 menit per pesanan, masih di bawah ambang 3 menit yang disepakati. Tambahan totalnya 22 x 2 = 44 menit. Ketepatan tanggal hampir sama, dan memang tidak diharapkan berubah karena yang diubah adalah kabar, bukan produksi. Keputusan yang wajar: teruskan, minta karyawan menandai status dengan cara lebih cepat, dan tinjau lagi sebulan kemudian. Jangan menulis "pelanggan lebih puas" kalau yang diukur hanya jumlah pertanyaan; itu penafsiran yang belum diuji.

## 8.11 Studi Kasus

### Kasus 1: Pertanyaan status yang tidak habis

Pelita Jaya menerima sekitar 40 pesanan bulan ramai, dan Dina menghitung 30 pesan "sudah sampai mana?". Raka mengusulkan bot AI yang menjawab otomatis. Cetak biru menunjukkan sisi depan kosong sejak uang muka sampai barang siap, dan jawaban status sebenarnya tidak tercatat di mana pun; Pak Hasan yang tahu.

Bot tanpa data hanya akan menebak. Tim memilih perubahan lebih dulu: tiga status sederhana yang ditandai sekali sehari oleh karyawan senior (bahan siap, dicetak, dikemas) dan pesan singkat saat status berubah. Selama dua minggu pesan dikirim manual.

Pelajaran: perbaiki informasi di belakang sebelum mengotomasi jawaban di depan.

### Kasus 2: Warna yang "sama" tetapi ditolak

Sebuah toko memesan lilin "hijau sage" dan menolak hasil karena lebih gelap dari bayangan mereka. Dina yakin sudah sesuai. Cetak biru menunjukkan persetujuan warna hanya lewat foto di ponsel, dan layar tiap orang berbeda.

Pemulihan: akui bahwa cara persetujuan kurang baik, tanpa menyalahkan pelanggan, lalu tawarkan produksi ulang sebagian dan diskusi soal biaya. Perbaikan sistem: sampel fisik untuk warna baru di atas jumlah tertentu, disetujui dengan nama dan tanggal; contoh disimpan sebagai acuan. Takaran tetap rahasia di catatan produksi dengan akses terbatas; yang dibagikan hanya kode warna. Waktu sampel dimasukkan ke janji tanggal.

Pelajaran: bukti fisik adalah bagian layanan. Titik persetujuan yang lemah membuat kesalahan mahal muncul di akhir.

### Kasus 3: Aplikasi dipasang, buku tetap dipakai

Studio Kanvas memasang Kanvas Pesanan di Pelita Jaya. Sebulan kemudian setengah pesanan hanya ada di buku. Bayu menduga form kurang cantik. Cetak biru dan obrolan menunjukkan sebab lain: karyawan yang menerima pesanan telepon sedang memegang bahan panas dan tidak bisa mengetik; tidak ada kesepakatan siapa memindahkan catatan.

Perbaikan: catatan singkat di kartu tempel dekat telepon dengan lima kolom, lalu satu orang memindahkannya pada jam tetap dua kali sehari; aplikasi diberi form cepat lima kolom; setelah dua minggu buku lama berhenti dipakai untuk pesanan baru. Bila karyawan ragu atau kewalahan, masalah diangkat tanpa menyalahkan.

Pelajaran: adopsi adalah masalah layanan, mencakup tubuh, tempat, dan waktu orang, bukan hanya layar.

## 8.12 Kesalahan Umum

**Hanya merancang layar.** Sisi belakang dan waktu tunggu dibiarkan, padahal di situ pengalaman rusak.

**Menggambar proses ideal.** Cetak biru keadaan sekarang harus memuat jalan pintas dan kenyataan.

**Cetak biru sebagai hiasan.** Bila tidak menghasilkan keputusan, perubahan, dan penanggung jawab, ia hanya gambar.

**Terlalu rinci.** Ratusan kotak membuat tidak ada yang membaca. Cukup untuk menemukan masalah.

**Menjanjikan yang belum bisa ditepati.** Ukur dulu, baru janjikan.

**Mengotomasi kekacauan.** Proses yang tidak jelas akan menjadi kacau lebih cepat.

**Menyembunyikan jalan ke manusia atau jalan keluar.** Pelanggan yang terjebak menyebarkan kekecewaan.

**Mengabaikan karyawan.** Rancangan yang menambah beban tanpa dibicarakan akan dihindari diam-diam.

**Lupa bahwa aksesibilitas berlaku di layanan.** Telepon-saja menyulitkan orang tuli, formulir-saja menyulitkan sebagian lain. Sediakan lebih dari satu jalur (bab 7).

## Rangkuman

Layanan adalah seluruh rangkaian yang membuat pelanggan mendapat hasil, termasuk hal di luar layar. Cetak biru layanan menambahkan sisi depan, sisi belakang, dan proses pendukung pada tindakan pelanggan, sehingga serah terima, titik gagal, waktu tunggu, dan ketergantungan pada satu orang terlihat.

Sebagian besar waktu sering berupa menunggu, bukan bekerja; efisiensi aliran dan hukum Little membantu melihatnya. Janji layanan harus spesifik, berasal dari data, dan didukung standar serta wewenang. Pemulihan dirancang sebelum dibutuhkan: akui, perbaiki keadaan pelanggan, beri kabar, hilangkan sebab. Software juga butuh layanan untuk orientasi, dukungan, otomasi, dan keluar. Uji dengan permainan peran, simulasi manual, dan uji coba terbatas, dengan ambang yang disepakati lebih dulu. Ukur sedikit hal yang dekat dengan pengalaman, dan libatkan orang yang menjalankannya.

## Glosarium

- **Bukti fisik atau digital:** benda atau pesan yang dilihat pelanggan selama layanan.
- **Cetak biru layanan:** diagram yang menghubungkan tindakan pelanggan dengan kegiatan depan, belakang, dan pendukung.
- **Efisiensi aliran:** waktu kerja dibagi total waktu (kerja dan tunggu).
- **Garis keterlihatan:** batas antara yang terlihat dan tidak terlihat oleh pelanggan.
- **Janji layanan:** pernyataan terukur tentang apa yang pelanggan dapatkan dan kapan.
- **Momen kebenaran:** saat singkat yang membentuk penilaian pelanggan.
- **Pemulihan layanan:** tindakan setelah kegagalan untuk menolong pelanggan dan mencegah pengulangan.
- **Permintaan akibat kegagalan:** kontak atau pekerjaan yang timbul karena sesuatu tidak dilakukan dengan benar sebelumnya.
- **Serah terima:** perpindahan informasi atau tanggung jawab dari satu pihak ke pihak lain.
- **Titik gagal:** langkah yang rawan salah dan berakibat pada pelanggan.

## Soal Latihan

### A. Konsep

1. Apa bedanya journey map dan cetak biru layanan? Kapan kamu memerlukan yang kedua?
2. Sebutkan lima lapisan cetak biru dengan satu contoh dari pesanan lilin untuk tiap lapisan.
3. Mengapa serah terima rawan gagal? Sebutkan tiga cara mengurangi risikonya.
4. Apa itu permintaan akibat kegagalan? Beri contoh dan jelaskan mengapa menjawab lebih cepat bukan solusi utama.
5. Sebutkan tiga hal yang harus dirancang bila asisten AI menjawab pelanggan.

### B. Hitungan dan Penerapan

6. Sebuah pesanan memerlukan total waktu kerja 45 menit dan selesai dikonfirmasi dalam 3 hari kerja (1 hari kerja = 8 jam). Hitung efisiensi aliran dalam jam kerja. Apa arti angkanya?
7. Ada 18 pesanan berjalan dan rata-rata 6 pesanan selesai per hari. Berapa rata-rata waktu pesanan dalam sistem? Bila laju tetap dan targetmu 1,5 hari, berapa pesanan berjalan yang boleh ada?
8. Janji: balas dalam 2 jam. Dari 80 pesan, 62 dibalas dalam batas. Hitung pemenuhan. Berapa pesan tambahan yang harus tepat waktu agar mencapai 90% dengan jumlah pesan sama? Apa lagi yang akan kamu periksa?
9. Dalam sebulan ada 120 kontak; 45 di antaranya pertanyaan status, masing-masing memakan 4 menit. Notifikasi status diperkirakan mengurangi 60% pertanyaan status. Membuatnya butuh 6 jam. Hitung kontak dan menit yang dihemat per bulan, serta lama balik modal waktu. Sebutkan dua hal yang tidak tercakup hitungan ini.
10. Susun cetak biru mini (bentuk tabel) untuk "pelanggan mengubah jumlah pesanan dua hari sebelum ambil": minimal empat tindakan pelanggan dengan sisi depan, sisi belakang, proses pendukung, dan satu tanda G, T, atau P.

### C. Kasus

11. Menjelang hari raya, pesanan naik dua kali lipat. Raka menjanjikan balasan "maksimal 30 menit" di halaman toko Pelita Jaya agar terlihat unggul. Dina kini rata-rata membalas dalam 3 jam dan juga membantu produksi. Tanggapi, rancang janji yang layak, dan apa yang kamu ubah di belakang.
12. Studio Kanvas menambahkan pembatalan langganan hanya lewat telepon pada jam kerja, dengan alasan "supaya bisa menawarkan diskon dulu". Pelanggan mengeluh tidak bisa menelepon pada jam itu. Nilai rancangan ini dari sisi pengalaman, etika, dan usaha, lalu rancang alur pengganti.

## Tugas Lapangan: Cetak Biru Satu Pesanan

1. Pilih satu pesanan nyata yang sudah selesai, dari pertanyaan pertama sampai pelunasan. Minta izin orang yang terlibat dan sembunyikan nama serta kontak pelanggan.
2. Bersama orang yang mengerjakannya, buat cetak biru keadaan sekarang dengan lima lapisan.
3. Catat cap waktu yang tersedia, lalu hitung total waktu, waktu kerja perkiraan, dan efisiensi aliran. Tandai bila angka hanya perkiraan.
4. Beri tanda G, T, dan P. Pilih dua masalah terpenting.
5. Rancang satu perubahan kecil, ambang keberhasilan, ambang berhenti, penanggung jawab, dan tanggal tinjau.
6. Coba pada dua atau tiga pesanan berikutnya, atau lewat permainan peran bila belum ada pesanan. Tulis apa yang terjadi, termasuk yang tidak sesuai harapan.

Hasil akhir: satu cetak biru, satu halaman rencana perubahan, dan catatan hasil uji. Jangan memasukkan takaran atau rahasia produksi ke dokumen yang dibagikan.

## Bacaan Lanjutan

- Marc Stickdorn, Markus Edgar Hormess, Adam Lawrence, dan Jakob Schneider, *This Is Service Design Doing* (O'Reilly, 2018).
- Andy Polaine, Lavrans Løvlie, dan Ben Reason, *Service Design: From Insight to Implementation* (Rosenfeld Media, 2013).
- Lou Downe, *Good Services: How to Design Services that Work* (BIS Publishers, 2020).
- G. Lynn Shostack, "Designing Services That Deliver", *Harvard Business Review*, 1984.
- Mary Jo Bitner, Amy L. Ostrom, dan Felicia N. Morgan, "Service Blueprinting: A Practical Technique for Service Innovation", *California Management Review*, 2008.
- Jan Carlzon, *Moments of Truth* (Ballinger, 1987).
