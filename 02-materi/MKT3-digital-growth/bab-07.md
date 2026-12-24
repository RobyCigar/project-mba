# Bab 7. Analitik dan Atribusi: Batas Pengukuran

> MKT3 Digital Marketing dan Growth, bab 7. C06 bab 9 sudah mengajarkan dasar metrik digital, parameter UTM, model atribusi, dan holdout sederhana. TEC1 bab 8 mengajarkan definisi metrik dan pencatatan peristiwa. Bab ini tidak mengulangnya. Di sini kamu belajar membaca angka yang saling bertentangan, mengetahui apa yang tidak bisa dilihat alat ukur, menguji apa yang benar-benar disebabkan pemasaran, dan tetap mengambil keputusan walau jawabannya tidak pasti. Uji A/B di halaman dibahas di bab 6, persetujuan dan privasi di bab 8. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan tiga pertanyaan: apa yang terjadi, dari mana datangnya, dan apa yang disebabkan.
2. Menjelaskan mengapa angka platform, alat analitik, dan buku pesanan berbeda, lalu merekonsiliasinya.
3. Menyusun aturan penandaan sumber yang bisa dijalankan orang lain.
4. Menunjukkan bagaimana aturan dan jendela atribusi mengubah cerita tanpa mengubah penjualan.
5. Merancang perbandingan sederhana untuk memperkirakan tambahan penjualan, beserta rentang ketidakpastiannya.
6. Membedakan hasil rata-rata dari hasil tambahan ketika menaikkan anggaran.
7. Menggabungkan beberapa bukti yang lemah menjadi keputusan yang jujur.
8. Menulis lembar pengukuran satu halaman dan mendelegasikannya.

## Cara Belajar Bab Ini

Siapkan sembilan sampai sepuluh jam: empat jam membaca dan menghitung ulang contoh, dua jam soal latihan, sisanya untuk tugas lapangan. Buka buku pesananmu, dashboard toko atau iklan, dan catatan chat selama satu minggu. Kalau belum menjalankan iklan, pakai data pesanan saja. Banyak pelajaran bab ini muncul justru ketika kamu mencoba mencocokkan dua sumber yang seharusnya sama.

Pegang satu kalimat selama membaca: angka di layar adalah hasil pengukuran, bukan kenyataan itu sendiri. Alat ukur punya sudut pandang, titik buta, dan pemilik yang punya kepentingan.

## 7.1 Tiga Pertanyaan yang Sering Tercampur

Percakapan tentang analitik sering kacau karena tiga pertanyaan berbeda dijawab dengan angka yang sama.

| Pertanyaan | Contoh | Alat yang cocok | Kesulitan utama |
| --- | --- | --- | --- |
| Apa yang terjadi? | Berapa pesanan dibayar minggu ini? | Buku pesanan, mutasi rekening | Definisi dan kelengkapan catatan |
| Dari mana datangnya? | Pembeli ini lewat tautan, kode, atau cerita teman? | Penandaan sumber, pertanyaan langsung | Jejak terputus |
| Apa yang disebabkan? | Berapa pesanan yang tidak akan ada tanpa iklan? | Perbandingan dengan kelompok pembanding | Butuh rancangan dan sampel |

Pertanyaan pertama bisa dijawab hampir pasti. Pertanyaan kedua hanya sebagian. Pertanyaan ketiga selalu berupa perkiraan. Kesalahan termahal terjadi ketika jawaban pertanyaan kedua dipakai untuk menjawab pertanyaan ketiga: "platform mencatat 90 pembelian dari iklan, jadi iklan menghasilkan 90 pembelian". Platform mencatat bahwa 90 pembeli pernah bersentuhan dengan iklan menurut aturannya. Ia tidak mencatat apa yang akan dilakukan orang itu seandainya iklan tidak ada.

### Contoh yang membedakan ketiganya

Dina menempelkan kartu kecil berisi kode diskon di setiap paket lilin. Bulan itu 30 pesanan memakai kode tersebut.

- Apa yang terjadi: 30 pesanan dibayar dengan kode.
- Dari mana datangnya: dari orang yang pernah menerima paket atau mendapat kartunya.
- Apa yang disebabkan: tidak diketahui. Sebagian dari 30 orang itu pasti akan membeli lagi tanpa kartu, hanya dengan harga penuh. Untuk mereka, kartu justru mengurangi margin.

Kalau Pak Hasan bertanya "apakah kartu ini berguna?", jumlah 30 belum menjawabnya.

### Pengukuran harus melayani keputusan

Sebelum mencari angka, tulis keputusan yang akan diambil: menaikkan anggaran, menghentikan satu kanal, mengubah pesan, atau tidak melakukan apa-apa. Kalau tidak ada hasil yang akan mengubah tindakanmu, pengukuran itu hiburan. Kalau keputusannya kecil dan mudah dibatalkan, bukti kasar sudah cukup. Kalau keputusannya mengikat uang besar berbulan-bulan, bukti yang lebih kuat layak dibayar.

## 7.2 Apa yang Dilihat Setiap Sumber Data

Setiap sumber melihat sebagian jalan pembeli. Mengetahui batas pandangnya lebih berguna daripada mencari satu alat yang "paling akurat".

| Sumber | Yang terlihat | Yang tidak terlihat |
| --- | --- | --- |
| Dashboard platform iklan | Tayangan, klik, dan konversi yang berhasil dikaitkan ke iklannya | Kegiatan di kanal lain, pembeli tanpa jejak, apa yang terjadi tanpa iklan |
| Dashboard marketplace | Kunjungan dan pesanan di dalam toko itu | Cerita sebelum orang masuk marketplace, pembelian di WhatsApp |
| Alat analitik situs | Kunjungan dan peristiwa di situsmu dari perangkat yang mengizinkan | Percakapan luar situs, perangkat lain, pengunjung yang memblokir pelacak |
| Chat WhatsApp | Pertanyaan, keberatan, cerita pembeli | Angka rapi, kecuali dicatat |
| Buku pesanan dan rekening | Pesanan dan uang yang sungguh ada | Alasan orang membeli |
| Pertanyaan ke pembeli | Ingatan pembeli tentang pemicunya | Hal yang lupa, malu, atau tidak disadari |

Dua hal perlu kamu ingat. Pertama, platform iklan adalah penjual yang juga menjadi penilai hasil jualannya sendiri. Itu tidak berarti angkanya bohong, tetapi definisinya dipilih olehnya dan bisa berubah. Cek yang terbaru di dokumentasi platform sebelum membandingkan bulan ke bulan. Kedua, buku pesanan dan rekening adalah patokan jumlah. Semua sumber lain boleh menjelaskan, tetapi tidak boleh melebihi.

## 7.3 Mengapa Angka Tidak Pernah Cocok

Ketika dashboard menunjukkan 230 pesanan dan buku menunjukkan 200, reaksi umum adalah memilih angka yang lebih enak. Reaksi yang benar adalah mencari sebab selisihnya. Sebabnya hampir selalu masuk salah satu kelompok berikut.

### Definisi berbeda

Satu sistem menghitung pesanan dibuat, sistem lain pesanan dibayar, yang lain pesanan selesai. Pesanan yang batal, dikembalikan, atau dibayar di tempat lalu ditolak bisa tetap tercatat sebagai konversi di satu tempat.

### Waktu berbeda

Platform bisa mencatat konversi pada tanggal klik iklan, bukan tanggal pembayaran. Akibatnya angka bulan lalu masih bisa bertambah minggu ini. Zona waktu akun yang berbeda menggeser transaksi tengah malam ke hari lain.

### Hitungan ganda

Halaman "terima kasih" yang dimuat ulang bisa mencatat pembelian dua kali. Satu orang yang menekan tombol kirim dua kali bisa menjadi dua prospek. Cara mencegahnya adalah memberi setiap transaksi nomor unik dan menghitung nomor, bukan kejadian.

### Jejak hilang

Pengunjung menolak pelacakan, memakai pemblokir, berpindah dari ponsel ke laptop, menyalin tautan lalu membukanya besok, atau melihat iklan lalu mengetik nama tokomu sendiri. Sistem operasi dan browser juga membatasi pelacakan, dan batasannya berubah. Cek yang terbaru.

### Perkiraan yang diisi mesin

Sebagian alat mengisi data yang hilang dengan **pemodelan**, yaitu perkiraan statistik tentang konversi yang tidak teramati. Itu berguna, tetapi kamu perlu tahu bahwa angkanya campuran antara yang diamati dan yang diduga. Kalau alat memberi penanda, catat.

### Data yang tidak bersih

Pesanan uji coba oleh tim, kunjungan kamu sendiri, lalu lintas otomatis (bot), dan klik tidak sah ikut menambah angka. Sebagian disaring platform, sebagian tidak.

## 7.4 Rekonsiliasi: Menjembatani Dua Angka

**Rekonsiliasi** adalah menjelaskan selisih antara dua angka baris demi baris, seperti mencocokkan catatan kas dengan rekening koran di C01. Lakukan setiap bulan untuk pesanan.

Contoh satu bulan toko Pelita Jaya (angka ilustrasi). Alat analitik mencatat 230 pembelian. Buku pesanan mencatat 200 pesanan dibayar dan tidak dikembalikan.

| Langkah | Jumlah |
| --- | --- |
| Pembelian menurut alat analitik | 230 |
| Dikurangi catatan ganda (nomor pesanan sama) | 8 |
| Dikurangi pesanan dibatalkan sebelum dibayar | 14 |
| Dikurangi pesanan dikembalikan | 6 |
| Dikurangi pesanan uji coba | 2 |
| Pesanan bersih | 200 |

Selisih 30 terjelaskan seluruhnya. Ini contoh yang rapi. Di dunia nyata biasanya tersisa selisih yang belum terjelaskan. Tulis baris "belum terjelaskan" apa adanya, dan jangan memaksanya menjadi nol dengan menambah kategori karangan.

### Arah selisih juga bercerita

Kalau alat mencatat lebih banyak daripada buku, curigai catatan ganda, pembatalan, atau uji coba. Kalau alat mencatat lebih sedikit, curigai jejak hilang, pembayaran di luar situs, atau kode pelacak yang rusak setelah halaman diubah. Perubahan mendadak pada rasio antara keduanya adalah tanda peringatan: bulan lalu alat menangkap 80 persen pesanan, bulan ini 45 persen, padahal penjualan tidak berubah. Yang rusak mungkin pengukurnya.

### Rasio tangkapan

```
Rasio tangkapan = pesanan yang tercatat alat (setelah dibersihkan) / pesanan bersih di buku
```

Bila alat situs Studio Kanvas mencatat 34 pendaftaran sementara basis data akun mencatat 50, rasio tangkapannya 68 persen. Jangan lalu mengalikan setiap angka per kanal dengan 50/34. Pendaftar yang tidak tertangkap mungkin tidak tersebar merata. Pengguna teknis yang memakai pemblokir bisa lebih banyak datang dari forum daripada dari media sosial.

## 7.5 Penandaan Sumber yang Bisa Diwariskan

Penandaan yang baik bukan soal alat, melainkan disiplin penamaan. C06 sudah mengenalkan parameter UTM, kode unik, dan pertanyaan langsung. Di sini masalahnya: bagaimana supaya tiga bulan kemudian datanya masih terbaca.

### Aturan penamaan

Tanpa aturan, satu kanal akan muncul sebagai "Instagram", "instagram", "IG", dan "ig-bio", lalu terhitung empat sumber. Tetapkan satu tabel dan larang penamaan di luar tabel.

| Unsur | Aturan | Contoh |
| --- | --- | --- |
| Sumber | Nama platform, huruf kecil, ejaan tetap | instagram |
| Media | Jenis penempatan dari daftar pendek | bayar, organik, pesan, kartu |
| Kampanye | Bulan dan tema, dipisah tanda hubung | 2027-03-ramadan |
| Konten | Versi kreatif | video-nyala-a |

Tiga aturan tambahan:

1. Jangan menandai tautan antarhalaman di situs sendiri. Itu bisa menimpa sumber asli kunjungan.
2. Jangan menaruh data pribadi, seperti nama atau nomor telepon, di tautan. Tautan tersimpan di riwayat browser dan log server, dan bisa diteruskan.
3. Simpan daftar semua tautan bertanda dalam satu lembar, dengan siapa pembuatnya dan kapan.

### Sumber yang tidak diketahui adalah kategori sah

Selalu akan ada pesanan tanpa sumber. Beri nama "tidak diketahui" dan laporkan porsinya. Menyebar pesanan itu secara proporsional ke kanal lain membuat laporan terlihat lengkap tetapi menyembunyikan ketidaktahuan. Kalau porsi tidak diketahui 55 persen, keputusan yang bertumpu pada 45 persen sisanya harus diperlakukan hati-hati.

### Satu pertanyaan yang konsisten

Tanyakan pada pembeli pertama kali: "Boleh tahu, pertama kali dengar tentang kami dari mana?" Sediakan pilihan singkat ditambah jawaban bebas, izinkan "tidak ingat", dan jangan menjadikannya syarat membeli. Catat jawaban apa adanya, baru kelompokkan.

## 7.6 Atribusi: Aturan yang Mengubah Cerita

Atribusi adalah aturan membagi jasa satu penjualan ke titik kontak. C06 bab 9 sudah memperlihatkan lima model menghasilkan lima pembagian dari data yang sama. Ada dua pengaturan lain yang sama berpengaruhnya dan sering tidak disadari.

### Jendela atribusi

**Jendela atribusi** (attribution window) adalah batas waktu antara sentuhan dan pembelian agar sentuhan itu dianggap berjasa. Perhatikan satu kampanye yang sama dibaca dengan tiga pengaturan (angka ilustrasi).

| Pengaturan | Pembelian diklaim | Biaya iklan | Biaya per pembelian |
| --- | --- | --- | --- |
| Klik, 1 hari | 40 | Rp 2.000.000 | Rp 50.000 |
| Klik, 7 hari | 65 | Rp 2.000.000 | Rp 30.769 |
| Klik 7 hari ditambah tayang 1 hari | 90 | Rp 2.000.000 | Rp 22.222 |

Tidak ada satu pun pesanan baru. Yang berubah hanya aturan. Kalau margin per pesanan Rp 40.000, kampanye ini tampak rugi pada baris pertama dan sangat untung pada baris ketiga. Karena itu setiap laporan wajib menyebut jendela yang dipakai, dan perbandingan antarkampanye harus memakai jendela yang sama. Pilihan yang tersedia di platform berubah, jadi cek yang terbaru.

**Atribusi tayang** (view-through) memberi jasa kepada iklan yang hanya terlihat atau dianggap terlihat, tanpa klik. Ada kalanya tayangan memang berpengaruh. Tetapi iklan yang ditayangkan kepada orang yang sudah hampir membeli akan mengumpulkan banyak klaim tayang tanpa mengubah apa pun.

### Klaim ganda antarplatform

Setiap platform hanya melihat sentuhannya sendiri, jadi satu pembeli bisa diklaim tiga kali. Di Pelita Jaya pada bulan dengan 200 pesanan bersih (angka ilustrasi):

| Kanal | Pesanan diklaim |
| --- | --- |
| Iklan di marketplace | 90 |
| Iklan media sosial | 70 |
| Siaran WhatsApp | 80 |
| Jumlah klaim | 240 |

Jumlah klaim 240 melebihi 200 pesanan. Paling sedikit 40 klaim adalah tumpang tindih. Tumpang tindih sebenarnya bisa jauh lebih besar, karena sebagian dari 200 pesanan datang dari teman atau pembeli lama yang tidak diklaim siapa pun. Menjumlahkan klaim untuk menghitung hasil pemasaran adalah kesalahan hitung, bukan sekadar optimisme.

### Kanal di ujung jalan

Iklan pada pencarian nama tokomu dan iklan ke orang yang sudah mengisi keranjang hampir selalu tampak paling efisien. Sebagian orang itu memang akan membeli. Seperti memberi jasa penjualan kepada pintu toko karena semua pembeli melewatinya.

### Alur panjang di penjualan B2B

Studio Kanvas menjual ke usaha lain, dan satu kesepakatan bisa melibatkan tulisan yang dibaca pemilik, rekomendasi kenalan, demo oleh Raka, lalu pesan lanjutan dari Sinta selama dua bulan. Alat melihat sebagian kecil saja. Untuk penjualan yang jumlahnya belasan per kuartal, catatan per kesepakatan lebih berguna daripada model atribusi: apa yang pertama memicu, apa yang meyakinkan, apa yang hampir membatalkan, ditanyakan langsung dan ditulis. Dua belas catatan yang jujur mengalahkan grafik dengan dua belas titik.

### Memakai atribusi secara sehat

Atribusi tetap berguna untuk hal yang sempit: membandingkan dua kreatif di kanal yang sama, mendeteksi kampanye yang rusak, atau melihat perubahan dari minggu ke minggu dengan aturan tetap. Ia tidak cocok untuk memutuskan apakah satu kanal layak ada.

## 7.7 Mendengar Pembeli, dengan Hati-hati

Jawaban pembeli menangkap hal yang tidak dilihat pelacak: cerita teman, hadiah yang diterima, spanduk, grup warga. Tetapi ia punya bias. Orang mengingat yang terakhir atau yang paling berkesan, dan yang mau menjawab belum tentu sama dengan yang diam.

Contoh (angka ilustrasi). Dari 200 pembeli, 120 menjawab.

| Jawaban | Jumlah | Persen dari penjawab |
| --- | --- | --- |
| Teman atau keluarga | 48 | 40% |
| Iklan | 30 | 25% |
| Mencari di marketplace | 30 | 25% |
| Lainnya | 12 | 10% |

Tingkat respons 60 persen. Untuk mengetahui seberapa jauh angka bisa meleset, hitung dua keadaan ekstrem. Seandainya 80 orang yang diam semuanya bukan dari teman, porsi teman di seluruh pembeli hanya 48/200 = 24 persen. Seandainya semuanya dari teman, porsinya (48+80)/200 = 64 persen. Kenyataan hampir pasti di antara keduanya, tetapi rentangnya mengingatkan bahwa "40 persen dari teman" hanya berlaku untuk penjawab.

Cara mempersempit rentang adalah menaikkan tingkat respons: bertanya saat percakapan masih berlangsung, membuat jawaban cukup satu ketukan, dan tidak menanyakan lebih dari satu hal. Jangan memberi hadiah besar untuk menjawab, karena orang akan menjawab asal demi hadiah.

Ketika jawaban pembeli dan atribusi platform bertentangan, jangan buru-buru memilih. Keduanya bisa benar: orang pertama kali dengar dari teman, lalu melihat iklan, lalu membeli. Pertanyaan "mana yang menyebabkan" tetap belum terjawab.

## 7.8 Incrementality: Memperkirakan Tambahan yang Nyata

**Incrementality** adalah penjualan yang tidak akan terjadi tanpa kegiatan tersebut. Untuk memperkirakannya kamu perlu gambaran tentang dunia tanpa kegiatan itu, yang disebut **kontrafaktual**. Dunia itu tidak bisa diamati, jadi kamu mencari pengganti: kelompok pembanding.

### Holdout acak

Cara terkuat adalah mengacak siapa yang menerima. Misalkan Dina punya 2.000 kontak yang sudah memberi izin promosi. Ia mengacak 1.500 untuk dikirimi penawaran musim dan 500 tidak (angka ilustrasi). Dalam dua minggu, yang dikirimi membeli 135 orang dan yang ditahan 35 orang.

```
Tingkat beli dikirimi = 135 / 1.500 = 9,0%
Tingkat beli ditahan  = 35 / 500    = 7,0%
Selisih               = 2,0 poin
Tambahan pesanan      = 135 - 1.500 x 7% = 135 - 105 = 30
```

Atribusi akan menulis 135. Perkiraan tambahan hanya 30.

### Seberapa pasti

Selisih dua kelompok selalu mengandung kebetulan. Rentang kasar 95 persen untuk selisih proporsi, dengan cara yang kamu pelajari di C05:

```
Galat baku = akar( 0,09 x 0,91 / 1.500 + 0,07 x 0,93 / 500 )
           = akar( 0,0000546 + 0,0001302 )
           = 0,0136
Rentang    = 2,0 poin +/- 1,96 x 1,36 poin
           = kira-kira -0,7 sampai 4,7 poin
```

Dikalikan 1.500 kontak, tambahan pesanan bisa berkisar dari sekitar minus 10 sampai 70. Rentang itu mencakup nol. Artinya data belum cukup untuk menyatakan siaran berpengaruh, dan juga tidak membuktikan ia tidak berpengaruh. Kesimpulan yang jujur: kemungkinan ada tambahan, besarnya belum jelas. Ulangi di musim berikutnya dengan rancangan sama dan gabungkan hasilnya.

Perhatikan juga kelompok penahan yang kecil. Ketidakpastian terbesar di contoh itu datang dari 500 orang, bukan 1.500. Membagi 1.000 banding 1.000 akan lebih tajam, dengan harga lebih banyak orang tidak menerima penawaran.

### Jaga rancangannya

- Acak dengan mesin, misalnya kolom angka acak di lembar kerja, bukan memilih "pelanggan yang biasanya membeli".
- Tentukan lama pengamatan sebelum mulai.
- Hitung semua pembelian dari kedua kelompok lewat kanal apa pun, bukan hanya yang membalas pesan.
- Jaga agar kelompok penahan tidak menerima penawaran dari jalur lain yang bisa kamu kendalikan.
- Jangan membuang orang dari analisis karena tidak membuka pesan. Yang dibandingkan adalah kelompok yang diacak.

### Perbandingan wilayah

Kalau orang tidak bisa diacak satu per satu, bandingkan wilayah. Iklan dijalankan di Kota A dan tidak di Kota B yang mirip (angka ilustrasi).

| Wilayah | Sebulan sebelum | Sebulan selama iklan | Perubahan |
| --- | --- | --- | --- |
| Kota A, beriklan | 100 | 140 | +40 |
| Kota B, tidak | 80 | 92 | +12 |

Cara ini disebut **selisih dalam selisih** (difference in differences). Ada dua cara menghitung perkiraan yang akan terjadi di A tanpa iklan:

```
Cara selisih jumlah : A tanpa iklan = 100 + 12 = 112, tambahan = 140 - 112 = 28
Cara selisih persen : B naik 15%, A tanpa iklan = 100 x 1,15 = 115, tambahan = 25
```

Hasilnya 25 sampai 28, jauh di bawah 40 yang akan tampak bila hanya membandingkan sebelum dan sesudah. Asumsinya: tanpa iklan, kedua kota akan bergerak serupa. Periksa beberapa bulan sebelumnya. Kalau A dan B memang jarang bergerak bersama, hasilnya tidak bisa dipercaya. Acara lokal, pesaing baru, atau ongkos kirim yang berubah di salah satu kota juga merusaknya.

### Hidup-mati bergiliran

Untuk usaha dengan satu pasar, nyalakan dan matikan iklan bergantian beberapa periode, misalnya dua minggu nyala, dua minggu mati, diulang tiga kali, dengan urutan yang ditetapkan di muka. Ini lebih baik daripada sekali mati, karena musim dan kebetulan tersebar. Kelemahannya: efek iklan bisa terbawa ke periode mati, sehingga perbedaannya tampak lebih kecil daripada sebenarnya.

### Sebelum dan sesudah

Perbandingan sebelum dan sesudah tanpa pembanding adalah bukti terlemah. Kalau penjualan lilin naik setelah iklan menjelang musim perayaan, musim bisa menjelaskan semuanya. Pakai hanya bila tidak ada pilihan, sebutkan kelemahannya, dan bandingkan dengan periode yang sama tahun lalu bila datanya ada.

## 7.9 Rata-rata Tidak Sama dengan Tambahan

Keputusan anggaran hampir selalu soal tambahan: apa yang didapat dari satu juta berikutnya? Laporan biasanya menyajikan rata-rata. Contoh (angka ilustrasi), margin kontribusi sebelum iklan Rp 50.000 per pesanan, dan pesanan yang dihitung sudah diperkirakan sebagai tambahan.

| Anggaran sebulan | Pesanan tambahan | Biaya rata-rata per pesanan | Biaya per pesanan dari juta terakhir |
| --- | --- | --- | --- |
| Rp 1.000.000 | 40 | Rp 25.000 | Rp 25.000 |
| Rp 2.000.000 | 62 | Rp 32.258 | Rp 45.455 |
| Rp 3.000.000 | 74 | Rp 40.541 | Rp 83.333 |

Pada anggaran Rp 3.000.000, rata-rata Rp 40.541 masih di bawah margin Rp 50.000, sehingga laporan tampak sehat. Tetapi juta ketiga hanya menambah 12 pesanan:

```
Margin dari juta ketiga = 12 x 50.000 = Rp 600.000
Biayanya                                Rp 1.000.000
Hasil                                  -Rp 400.000
```

Juta ketiga merugi. Pola ini umum: orang yang paling mudah diyakinkan dijangkau lebih dulu. Tetapi bentuk kurvanya tidak bisa ditebak. Kamu menemukannya dengan menaikkan anggaran bertahap, menahan tiap tingkat cukup lama, dan mencatat hasilnya, sambil ingat bahwa musim ikut mengubah angka.

### Model bauran pemasaran

**Marketing mix modeling** memakai regresi (C05 bab 7) atas data berbulan-bulan untuk memperkirakan sumbangan tiap kanal tanpa melacak orang per orang. Ia berguna bagi usaha dengan banyak kanal, belanja besar yang bervariasi, dan data panjang. Untuk Pelita Jaya atau Studio Kanvas, data belasan titik bulanan hampir pasti tidak cukup: musim, harga, dan iklan bergerak bersamaan sehingga model tidak bisa memisahkannya. Kalau suatu saat vendor menawarkan model semacam ini, tanyakan berapa banyak data dipakai, bagaimana musim ditangani, dan apakah hasilnya pernah diuji dengan percobaan.

## 7.10 Menggabungkan Bukti yang Lemah

Usaha kecil jarang punya satu bukti yang menentukan. Yang tersedia beberapa bukti setengah kuat. Menggabungkannya disebut **triangulasi**: kalau beberapa cara dengan kelemahan berbeda menunjuk arah yang sama, keyakinan naik.

| Tingkat bukti | Contoh | Perlakuan |
| --- | --- | --- |
| Kuat | Pembagian acak dengan sampel cukup, diulang | Boleh jadi dasar keputusan besar |
| Sedang | Perbandingan wilayah, hidup-mati bergiliran | Dasar keputusan bertahap |
| Lemah | Atribusi platform, sebelum-sesudah, cerita pembeli | Petunjuk untuk diuji |
| Sangat lemah | Suka, komentar, "rasanya ramai" | Jangan dipakai memutuskan |

Tulis tiap kesimpulan dengan bentuk: apa yang diperkirakan, seberapa yakin, apa yang membuatnya bisa salah, dan apa yang akan mengubah pendapatmu. Contoh: "Iklan video kemungkinan menambah pesanan (keyakinan sedang). Perbandingan dua kota menunjukkan tambahan sekitar 25 pesanan, tetapi hanya satu bulan. Kalau pengulangan bulan depan menunjukkan tambahan di bawah 15, kami turunkan anggarannya."

## 7.11 Memutuskan Ketika Tidak Pasti

Ketidakpastian tidak berarti diam. Balik pertanyaannya: bukan "berapa tepatnya hasilnya", tetapi "seberapa besar hasil yang dibutuhkan agar layak, dan apakah itu masuk akal?"

### Titik impas incrementality

Pelita Jaya membelanjakan Rp 3.000.000 untuk kampanye yang mengklaim 100 pesanan, dengan margin kontribusi Rp 50.000 sebelum iklan.

```
Pesanan tambahan minimal = 3.000.000 / 50.000 = 60
Porsi klaim yang harus benar-benar tambahan = 60 / 100 = 60%
```

Sekarang pertanyaannya lebih mudah dibahas. Kalau kampanye itu sebagian besar menjangkau pembeli lama, sulit percaya 60 persen klaimnya pesanan baru, sehingga layak diuji dengan holdout atau dikurangi. Kalau menjangkau orang yang belum pernah mendengar toko itu, angka itu lebih mungkin, tetapi tetap perlu diuji. Perhitungan ini belum memasukkan nilai pembelian ulang (lihat C06 bab 9 tentang LTV), yang bisa menurunkan ambang bila kamu punya datanya.

### Biaya pengukuran

Pengukuran juga mengeluarkan uang: waktu mengolah data, penjualan yang hilang dari kelompok penahan, alat berbayar. Bila anggaran iklan Rp 500.000 sebulan, menghabiskan dua hari untuk mengukurnya tidak masuk akal. Jalankan aturan sederhana: batasi belanja pada jumlah yang rela hilang, periksa apakah pesanan total bergerak, dan tanyakan pembeli. Naikkan ketelitian seiring naiknya uang yang dipertaruhkan.

### Ukuran yang tidak bisa dipalsukan platform

Pantau beberapa angka dari bukumu sendiri sebagai jangkar: pesanan bersih, pembeli baru, margin kontribusi setelah biaya iklan, dan rasio biaya pemasaran terhadap margin. Kalau dashboard iklan membaik terus selama tiga bulan sementara pembeli baru di buku tidak bergerak, percayai buku.

```
Margin setelah iklan = margin kontribusi total - biaya iklan total
```

Angka ini tidak peduli model atribusi mana yang kamu pilih.

## 7.12 Lembar Pengukuran dan Delegasi

Kamu terbiasa mendelegasikan, jadi pengukuran harus bisa dikerjakan orang lain tanpa penafsiran. Satu halaman cukup.

| Butir | Isi contoh |
| --- | --- |
| Keputusan yang dilayani | Lanjut atau kurangi iklan bulan depan |
| Angka utama | Pembeli baru bersih dan margin setelah iklan |
| Sumber kebenaran | Buku pesanan, dicocokkan dengan rekening |
| Jendela atribusi | Klik 7 hari, tidak diubah selama kuartal |
| Aturan sumber | Tabel penamaan di lembar "tautan" |
| Rekonsiliasi | Tanggal 3 tiap bulan oleh admin |
| Uji yang berjalan | Holdout siaran musim, selesai tanggal yang disepakati |
| Batas tindakan | Rasio tangkapan turun di bawah 60%: periksa pelacak |
| Penanggung jawab | Satu nama |

Beri delegasi wewenang yang jelas: ia boleh mencatat, mencocokkan, dan memberi peringatan. Mengubah definisi, jendela, atau anggaran butuh persetujuanmu. Minta setiap laporan mencantumkan satu baris "yang tidak kami ketahui". Orang yang boleh menulis ketidaktahuan tidak perlu mengarang kepastian.

Kalau kamu memakai asisten AI untuk merangkum angka, jangan memberinya data pribadi pembeli (bab 8), minta ia menunjukkan rumus, dan hitung ulang satu dua baris sendiri.

## 7.13 Garis Dasar, Musim, dan Ukuran Sampel

Sebagian besar salah baca angka berasal dari garis dasar yang keliru. **Garis dasar** (baseline) adalah perkiraan apa yang terjadi tanpa perubahan. Usaha lilin yang penjualannya bergantung pada musim perayaan tidak boleh memakai bulan lalu sebagai garis dasar begitu saja.

### Membandingkan dengan musim yang sama

Kalau datamu tahun lalu ada, pakai pola antarbulannya. Contoh (angka ilustrasi): tahun lalu, pesanan Februari 150 dan Maret 240, sehingga Maret 1,6 kali Februari. Tahun ini Februari 180, dan di bulan Maret kamu menjalankan kampanye baru lalu mendapat 300 pesanan.

```
Rasio musim tahun lalu     = 240 / 150 = 1,6
Perkiraan tanpa kampanye   = 180 x 1,6 = 288
Selisih                    = 300 - 288 = 12
Selisih terhadap bulan lalu = 300 - 180 = 120
```

Perbandingan dengan bulan lalu memberi kesan tambahan 120. Perbandingan musim memberi 12. Angka 12 pun rapuh: tanggal perayaan bergeser dari tahun ke tahun, harga mungkin berubah, dan satu tahun data hanya satu contoh. Gunanya bukan memberi jawaban pasti, melainkan mencegah kamu memberi kampanye jasa atas sesuatu yang dikerjakan kalender.

Catat di lembar kerja kejadian yang mengubah angka: libur, kenaikan harga, stok habis, gangguan platform, perubahan cara mencatat. Enam bulan kemudian tidak ada yang ingat mengapa satu minggu anjlok. Stok habis khususnya sering disalahartikan sebagai iklan yang melemah.

### Apakah ujimu cukup besar

Sebelum menjalankan holdout, perkirakan apakah sampelnya sanggup melihat efek yang kamu pedulikan. C05 bab 6 sudah menjelaskan cara menghitungnya. Untuk tingkat beli dasar 7 persen dan efek yang ingin dideteksi 2 poin (menjadi 9 persen), dengan kepercayaan 95 persen dua arah dan daya uji 80 persen, dibutuhkan kira-kira 2.900 orang per kelompok menurut rumus lengkap (pendekatan cepat di bab 6 memberi sekitar 2.600). Contoh 1.500 lawan 500 di bagian 7.8 jauh di bawah itu, sehingga tidak mengherankan rentangnya mencakup nol.

Kalau kontakmu hanya ratusan, ada empat pilihan jujur:

- Uji perbedaan yang besar, misalnya ada penawaran lawan tidak ada sama sekali, bukan dua judul yang mirip.
- Ulangi rancangan yang sama pada beberapa musim dan gabungkan hasilnya.
- Pakai ukuran yang lebih sering terjadi, seperti balasan pesan, sambil ingat bahwa balasan bukan pembelian.
- Akui bahwa efeknya tidak bisa diukur, lalu putuskan dengan ambang impas dan batasi uang yang dipertaruhkan.

Pilihan terakhir bukan kegagalan. Yang gagal adalah menjalankan uji terlalu kecil lalu mengumumkan hasilnya sebagai kepastian.

## 7.14 Contoh Utuh: Laporan Bulanan yang Jujur

Berikut gabungan alat bab ini untuk satu bulan Studio Kanvas (angka ilustrasi). Keputusan yang dilayani: apakah belanja iklan Rp 4.000.000 sebulan diteruskan.

Data mentah: platform iklan mengklaim 40 pendaftaran uji coba. Basis data akun mencatat 70 akun baru, termasuk 4 akun uji tim dan 2 akun ganda. Dari akun bersih, 8 menjadi pelanggan berbayar. Margin kontribusi per pelanggan diperkirakan Rp 900.000 selama enam bulan pertama.

```
Akun bersih = 70 - 4 - 2 = 64
```

Penandaan sumber atas 64 akun: 22 dari tautan iklan, 14 dari tulisan dan pencarian, 9 dari rujukan, 19 tidak diketahui. Klaim platform 40 dibanding tautan bertanda 22 menunjukkan perbedaan aturan (jendela dan tayangan) atau jejak yang hilang. Keduanya tidak bisa dibedakan dari angka ini saja.

Ambang impas:

```
Pelanggan tambahan yang dibutuhkan = 4.000.000 / 900.000 = 4,4, dibulatkan 5
```

Jadi iklan layak bila menyebabkan minimal 5 dari 8 pelanggan berbayar. Catatan per pelanggan menunjukkan hanya 3 dari 8 yang pernah menyentuh iklan. Kalau catatan itu lengkap, iklan paling banyak menyebabkan 3, di bawah ambang. Tetapi catatan bisa tidak lengkap, dan margin enam bulan bisa terlalu hati-hati bila pelanggan bertahan lebih lama.

Laporan yang ditulis:

| Butir | Isi |
| --- | --- |
| Yang diketahui | 64 akun bersih, 8 pelanggan berbayar, belanja Rp 4.000.000 |
| Yang diperkirakan | Iklan menyentuh 3 dari 8 pelanggan |
| Yang tidak diketahui | Sumber 19 akun; berapa yang akan datang tanpa iklan; umur pelanggan |
| Keyakinan | Lemah sampai sedang |
| Keputusan | Turunkan menjadi Rp 2.000.000, jalankan dua minggu nyala dan dua minggu mati selama dua bulan |
| Yang mengubah keputusan | Akun dari periode nyala jelas lebih banyak daripada periode mati, atau data retensi menaikkan margin |

Perhatikan bahwa laporan ini tidak memuat kalimat "iklan gagal". Ia memuat apa yang cukup untuk bertindak dan apa yang akan diperiksa. Siklus penjualan yang panjang juga perlu diingat: akun yang mendaftar di periode mati bisa berasal dari iklan periode nyala. Catat tanggal kontak pertama agar pergeseran itu terlihat.

### Membawa laporan ke rapat

Angka yang jujur masih bisa disalahpahami bila disampaikan buruk. Mulai dari keputusan yang diminta, bukan dari grafik. Sebutkan angka dari buku lebih dulu, baru klaim alat. Ucapkan keyakinannya dengan kata biasa: "cukup yakin", "dugaan", "belum tahu". Lalu sebutkan apa yang akan diperiksa dan kapan.

Untuk Pak Hasan, yang tidak peduli istilah atribusi, Dina bisa berkata: "Bulan ini ada 200 pesanan yang uangnya masuk. Aplikasi iklan bilang 90 lewat iklan, tetapi sebagian dari mereka pelanggan lama yang mungkin tetap membeli. Kita belum tahu berapa. Saya mau menahan iklan untuk sebagian orang selama tiga minggu supaya tahu." Kalimat seperti itu lebih berguna daripada lima persentase.

Kalau ada anggota tim yang kanalnya terancam oleh hasil uji, sepakati cara mengukur sebelum hasil keluar, dan nyatakan bahwa uji menilai kegiatan, bukan orangnya. Tanpa itu, orang akan punya alasan kuat untuk memilih jendela atau periode yang membuat hasilnya terlihat baik.

Simpan laporan lama apa adanya. Kalau definisi diubah, tulis tanggal dan alasannya, dan jangan diam-diam menghitung ulang bulan lalu. Catatan keputusan beserta keyakinannya juga memberi pelajaran: enam bulan kemudian kamu bisa memeriksa dugaan mana yang sering meleset, dan ke arah mana.

## 7.15 Studi Kasus

### Kasus 1: Iklan hebat yang tidak menambah apa-apa

Pelita Jaya menayangkan iklan kepada orang yang sudah memasukkan lilin ke keranjang. Platform melaporkan biaya per pesanan paling murah dari semua kampanye. Pak Hasan ingin melipatgandakan anggarannya. Dina mengacak pengunjung keranjang: sebagian dikecualikan dari iklan selama tiga minggu (angka ilustrasi: 600 menerima, 72 membeli; 300 tidak, 34 membeli). Tingkat beli 12,0 persen dan 11,3 persen. Selisih kurang dari satu poin, dengan sampel kecil sehingga tidak bisa dibedakan dari nol.

Pelajaran: murah menurut atribusi belum berarti menambah penjualan. Keputusan Dina bukan mematikan selamanya, melainkan tidak menaikkan anggaran, mempertahankan sebagian kecil sebagai uji lanjutan, dan memindahkan tambahan uang ke percobaan menjangkau orang baru. Ia juga mencatat bahwa rentang ketidakpastiannya lebar, jadi efek kecil masih mungkin ada.

### Kasus 2: Dashboard naik setelah situs diubah

Studio Kanvas memperbarui halaman pendaftaran. Minggu berikutnya alat analitik melaporkan pendaftaran dua kali lipat. Bayu sudah menulis pengumuman keberhasilan. Sinta membandingkan dengan basis data akun: jumlah akun baru sama seperti biasa. Ternyata peristiwa "daftar" terpicu saat tombol ditekan, sebelum formulir lolos pemeriksaan, sehingga setiap percobaan gagal ikut terhitung.

Pelajaran: perubahan besar yang tiba-tiba lebih sering berasal dari pengukur daripada dari pasar. Tim menambahkan dua aturan: peristiwa konversi dicatat hanya setelah server memastikan akun terbentuk, dan setiap perubahan halaman diikuti uji pendaftaran dengan akun percobaan yang ditandai agar bisa dikeluarkan dari laporan.

### Kasus 3: Kanal tanpa jejak

Sebagian besar pesanan besar Pelita Jaya datang dari pengelola acara yang mendengar dari sesama pengelola. Di dashboard, pesanan itu muncul sebagai "langsung" atau sama sekali tidak muncul. Seorang kerabat menyarankan memindahkan seluruh perhatian ke iklan karena "hanya iklan yang ada angkanya". Dina membuat catatan rujukan sederhana di buku pesanan selama dua bulan, dan menemukan sebagian besar nilai pesanan besar berasal dari rujukan.

Pelajaran: yang tidak terlacak bukan berarti tidak ada. Kalau anggaran mengikuti apa yang mudah diukur, kanal yang paling berharga bisa kelaparan. Tindakan Dina: merawat pelanggan perujuk dengan layanan tepat waktu dan contoh produk, dicatat, tanpa imbalan tersembunyi yang membuat rekomendasi tampak tulus padahal dibayar.

## 7.16 Kesalahan Umum

- Menjumlahkan klaim dari beberapa platform.
- Membandingkan kampanye dengan jendela atribusi berbeda.
- Menganggap konversi teratribusi sama dengan penjualan tambahan.
- Mengganti model atribusi setelah melihat hasil, sampai kanal favorit menang.
- Membandingkan sebelum dan sesudah pada musim yang berbeda tanpa pembanding.
- Menghentikan holdout begitu selisih terlihat menguntungkan.
- Menilai tambahan anggaran dari biaya rata-rata.
- Menyebar pesanan "tidak diketahui" ke kanal yang ada.
- Menganggap hasil yang tidak signifikan sebagai bukti tidak ada efek.
- Menambah pelacakan demi angka lebih lengkap tanpa memikirkan izin pembeli.
- Memberi bonus tim berdasarkan konversi yang dihitung platform, sehingga mereka terdorong membidik orang yang sudah pasti membeli.

## Rangkuman

Pengukuran menjawab tiga pertanyaan yang berbeda: apa yang terjadi, dari mana datangnya, dan apa yang disebabkan. Buku pesanan menjawab yang pertama, penandaan sumber dan pembeli menjawab sebagian yang kedua, dan hanya perbandingan dengan pembanding yang mendekati yang ketiga. Angka antarsistem berbeda karena definisi, waktu, hitungan ganda, jejak hilang, pemodelan, dan data kotor, sehingga perlu direkonsiliasi. Jendela dan model atribusi mengubah cerita tanpa mengubah penjualan, dan klaim antarplatform bisa melebihi kenyataan. Incrementality diperkirakan dengan holdout acak, perbandingan wilayah, atau hidup-mati bergiliran, selalu dengan rentang ketidakpastian. Anggaran diputuskan dari hasil tambahan, bukan rata-rata. Ketika bukti lemah, gabungkan beberapa cara, hitung ambang impas, sesuaikan ketelitian dengan besarnya taruhan, dan tulis terus terang apa yang belum diketahui.

## Glosarium

- **Atribusi**: aturan membagi jasa penjualan ke titik kontak.
- **Jendela atribusi**: batas waktu sentuhan masih dianggap berjasa.
- **Atribusi tayang**: jasa diberikan untuk iklan yang dilihat tanpa diklik.
- **Rekonsiliasi**: penjelasan selisih antara dua sumber angka.
- **Rasio tangkapan**: porsi transaksi nyata yang tercatat alat.
- **Incrementality**: hasil yang tidak akan ada tanpa suatu kegiatan.
- **Garis dasar**: perkiraan hasil tanpa perubahan.
- **Kontrafaktual**: keadaan seandainya kegiatan itu tidak dilakukan.
- **Holdout**: kelompok yang sengaja tidak diberi perlakuan sebagai pembanding.
- **Selisih dalam selisih**: membandingkan perubahan kelompok perlakuan dengan perubahan pembanding.
- **Hasil tambahan (marjinal)**: hasil dari unit anggaran berikutnya.
- **Marketing mix modeling**: perkiraan sumbangan kanal dari data gabungan dari waktu ke waktu.
- **Triangulasi**: memeriksa satu kesimpulan dengan beberapa cara yang berbeda.
- **Pemodelan konversi**: perkiraan statistik untuk konversi yang tidak teramati.

## Soal Latihan

### A. Konsep

1. Jelaskan beda "dari mana pembeli datang" dengan "apa yang menyebabkan pembelian", dengan satu contoh dari usahamu atau contoh bab ini.
2. Sebutkan empat sebab angka dashboard bisa berbeda dari buku pesanan, dan cara memeriksa masing-masing.
3. Mengapa jumlah klaim dari beberapa platform bisa melebihi jumlah pesanan?
4. Mengapa biaya per pesanan rata-rata bisa menyesatkan saat menaikkan anggaran?
5. Mengapa hasil holdout yang rentangnya mencakup nol tidak membuktikan iklan tidak berguna?

### B. Hitungan dan Penerapan

6. Alat analitik mencatat 345 pembelian. Ada 15 catatan ganda, 24 pesanan batal, dan 6 pesanan uji coba. Buku mencatat 300 pesanan bersih. Tiga platform mengklaim 130, 110, dan 150 pesanan. (a) Rekonsiliasikan. (b) Berapa paling sedikit klaim yang tumpang tindih?
7. Dari 1.600 kontak berizin, 1.200 diacak menerima penawaran dan 400 tidak. Pembeli: 150 dan 36. Margin Rp 40.000 per pesanan, biaya kirim pesan Rp 800 per penerima. Hitung tambahan pesanan, margin tambahan, dan hasil bersih. Sebutkan satu alasan kamu belum boleh yakin.
8. Kota A beriklan: 200 pesanan menjadi 260. Kota B tidak: 150 menjadi 165. Perkirakan tambahan dengan cara selisih jumlah dan cara selisih persen. Apa asumsinya?
9. Anggaran Rp 2 juta, 4 juta, dan 6 juta menghasilkan tambahan 100, 160, dan 190 pesanan. Margin Rp 45.000 per pesanan. Hitung biaya rata-rata dan biaya tambahan per pesanan di tiap tingkat, lalu putuskan tingkat anggarannya.
10. Dari 500 pembeli, 200 menjawab pertanyaan sumber, 90 di antaranya "teman". Berapa porsi "teman" di antara penjawab, dan berapa batas bawah dan atasnya di seluruh pembeli? Apa yang akan kamu lakukan untuk mempersempit rentang?

### C. Kasus

11. Vendor iklan melaporkan Pelita Jaya mendapat 180 pesanan dari kampanye senilai Rp 6.000.000 dan mengusulkan anggaran dua kali lipat. Buku pesanan menunjukkan total pesanan naik dari 190 ke 215 dibanding bulan lalu, bulan ketika musim perayaan mulai. Margin kontribusi sebelum iklan Rp 50.000. Susun tanggapanmu: apa yang bisa dan tidak bisa disimpulkan, hitungan ambang, rancangan uji, dan keputusan sementara.
12. Studio Kanvas ingin memasang alat yang merekam seluruh gerak layar pengunjung, termasuk isian formulir, "agar atribusi lengkap". Nilailah usul itu dari sisi manfaat pengukuran, privasi, dan alternatifnya.

## Tugas Lapangan: Rekonsiliasi dan Satu Uji Pembanding

Alokasikan dua sampai tiga minggu.

1. Ambil satu bulan pesanan. Cocokkan buku, rekening, dan dashboard yang kamu punya dalam tabel rekonsiliasi, termasuk baris "belum terjelaskan".
2. Buat tabel aturan penamaan sumber dan daftar tautan bertanda.
3. Tanyakan sumber kepada minimal 20 pembeli atau calon pembeli, dan hitung tingkat responsnya.
4. Rancang satu uji pembanding (holdout, wilayah, atau giliran) untuk satu kegiatan nyata. Tulis keputusan yang dilayani, lama, ukuran utama, dan aturan keputusan sebelum mulai.
5. Hitung ambang impas untuk kegiatan itu.
6. Tulis lembar pengukuran satu halaman, lalu minta satu orang lain menjalankan rekonsiliasi dari lembar itu. Catat bagian yang membuatnya bertanya.

Kirim hasilnya kepada Claude sebagai dosen, dengan nama dan nomor pembeli dihapus.

## Bacaan Lanjutan

- Avinash Kaushik, *Web Analytics 2.0*. Cara berpikir tentang analitik; nama alat dan fiturnya sudah banyak berubah.
- Ron Kohavi, Diane Tang, dan Ya Xu, *Trustworthy Online Controlled Experiments*. Rujukan tentang percobaan dan jebakannya.
- Alistair Croll dan Benjamin Yoskovitz, *Lean Analytics*. Memilih metrik sesuai tahap usaha.
- Judea Pearl dan Dana Mackenzie, *The Book of Why*. Pengantar populer tentang sebab-akibat.
- Darrell Huff, *How to Lie with Statistics*. Ringkas, untuk mengenali angka yang menyesatkan.
