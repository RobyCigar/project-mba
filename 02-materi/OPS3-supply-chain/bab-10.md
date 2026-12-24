# Bab 10. Risiko Rantai Pasok

> OPS3 Supply Chain, Persediaan, dan Perencanaan. Bab penutup. Di sini semua bab sebelumnya bertemu: peta rantai (bab 1), ramalan (bab 2), persediaan (bab 3 sampai 5), rencana produksi (bab 6), pemasok (bab 7 dan 8), dan distribusi (bab 9). Siapkan peta rantai pasokmu, daftar stok, dan waktu untuk mengobrol dengan ayahmu. Semua angka contoh adalah angka ilustrasi terpisah, kecuali disebut lain.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Mengenali jenis risiko rantai pasok dan menemukan titik kegagalan tunggal.
2. Menilai dan mengurutkan risiko dengan peluang, dampak, dan kemudahan deteksi.
3. Menjelaskan bullwhip effect, penyebabnya, dan menghitung seberapa besar gejolaknya.
4. Memilih tindakan mitigasi dan menghitung apakah biayanya sepadan.
5. Menulis rencana cadangan dengan pemicu, penanggung jawab, dan langkah yang bisa diuji.
6. Menyusun kebijakan stok yang utuh untuk beberapa barang penting sebagai proyek akhir.

## Cara Belajar Bab Ini

Alokasikan dua sampai tiga minggu, karena proyek di akhir bab butuh data nyata. Baca 10.1 sampai 10.5 dulu, kerjakan simulasi bullwhip dengan kertas. Lalu baca 10.6 sampai 10.10 sambil mengisi daftar risikomu. Bagian 10.13 adalah contoh proyek lengkap; pelajari alurnya, lalu buat versimu di tugas lapangan.

## 10.1 Apa yang Disebut Risiko

**Risiko** (risk) adalah kemungkinan suatu kejadian membuat hasil berbeda dari yang direncanakan, terutama ke arah yang merugikan. Dalam rantai pasok, hasil yang dipertaruhkan biasanya tiga: pesanan yang terlayani, uang yang tertahan atau hilang, dan nama baik.

Bedakan risiko dari ketidakpastian sehari-hari. Permintaan yang naik turun 10% adalah hal biasa yang sudah ditangani oleh safety stock. Pemasok utama yang berhenti beroperasi adalah kejadian yang jarang, tetapi dampaknya besar dan safety stock biasa tidak cukup. Bab ini terutama membahas yang kedua, sambil tetap mengurus yang pertama.

### Lima kelompok risiko

| Kelompok | Contoh di pabrik lilin (perlu diperiksa) | Contoh di Studio Kanvas |
| --- | --- | --- |
| Pasokan | Pemasok parafin berhenti, sumbu terlambat, mutu bahan turun | Penyedia cloud atau model AI mengubah layanan |
| Permintaan | Pesanan hari besar jauh di atas ramalan, pelanggan besar pindah | Klien utama membatalkan proyek |
| Proses | Panci rusak, kebakaran, orang kunci sakit | Data terhapus, developer utama keluar |
| Lingkungan | Banjir, jalan putus, listrik padam, aturan berubah | Gangguan internet, aturan data berubah |
| Keuangan | Harga bahan melonjak, pelanggan gagal bayar | Kurs naik untuk biaya berbayar dalam dolar |

Aturan, tarif, dan harga layanan teknologi berubah cepat; cek yang terbaru sebelum mengandalkannya.

### Risiko tersembunyi di dalam kebiasaan

Banyak risiko tidak datang dari luar. Contohnya: satu-satunya orang yang tahu takaran pewarna, nomor pemasok yang hanya ada di ponsel ayah, stok yang hanya dilihat dengan mata. C07 bab 4 sudah membahas pemindahan pengetahuan ke SOP. Dari kacamata bab ini, SOP adalah alat mitigasi risiko sekaligus alat mutu.

## 10.2 Menemukan Titik Kegagalan Tunggal

**Single point of failure** adalah satu hal yang kalau gagal, seluruh aliran berhenti. Kembali ke peta bab 1. Untuk setiap kotak dan panah, tanyakan: "Kalau yang ini hilang besok pagi, apa yang terjadi dalam tiga hari, tiga minggu, tiga bulan?"

Contoh ilustrasi terpisah untuk Pelita Jaya (fiktif):

| Titik | Hanya satu? | Akibat kalau hilang |
| --- | --- | --- |
| Pemasok parafin | Ya | Produksi berhenti setelah stok habis |
| Sumbu ukuran kecil | Ya, satu toko | Produk kecil berhenti |
| Pewarna merah | Ya | Pesanan hari besar terancam |
| Panci peleleh | Ya | Semua produksi berhenti |
| Pengetahuan takaran warna | Ya, Pak Hasan | Warna tidak konsisten |
| Kendaraan antar | Ya | Bisa diganti jasa kurir |
| Catatan pesanan | Satu buku | Pesanan hilang kalau buku rusak |

Perhatikan baris kendaraan: ada satu, tetapi mudah diganti. Titik tunggal baru berbahaya kalau penggantinya lama atau tidak ada. Karena itu gabungkan dengan dua pertanyaan lain: berapa lama sebelum dampak terasa, dan berapa lama untuk pulih.

### Time to survive dan time to recover

Di C07 bab 7 kamu mengenal dua ukuran. **Time to survive** (TTS) adalah berapa lama usaha masih bisa berjalan setelah sumber terhenti, biasanya karena stok yang ada. **Time to recover** (TTR) adalah berapa lama sampai pasokan pulih atau pengganti berjalan. Kalau TTS lebih kecil dari TTR, ada **celah** yang harus ditutup.

```
TTS  = stok tersedia / pemakaian per hari
Celah = TTR - TTS   (kalau positif)
```

Contoh ilustrasi terpisah untuk tiga bahan:

| Bahan | Stok | Pakai per hari kerja | TTS | TTR | Celah |
| --- | --- | --- | --- | --- | --- |
| Parafin | 300 kg | 20 kg | 15 hari | 35 hari | 20 hari |
| Sumbu kecil | 40 gulung | 2 gulung | 20 hari | 14 hari | tidak ada |
| Pewarna merah | 1,2 kg | 0,1 kg | 12 hari | 21 hari | 9 hari |

Dua temuan: parafin dan pewarna merah punya celah. Perhatikan bahwa pewarna bernilai kecil tetapi celahnya nyata, dan menutupnya murah. Ini alasan klasifikasi ABC di bab 5 perlu digabungkan dengan kekritisan.

TTS juga berubah sepanjang tahun. Di musim ramai, pemakaian naik, sehingga TTS dari stok yang sama turun. Hitung TTS dengan pemakaian musim yang akan datang, bukan rata-rata tahunan.

## 10.3 Menilai dan Mengurutkan Risiko

Daftar risiko yang panjang tidak berguna tanpa urutan. Cara paling sederhana adalah memberi skor **peluang** dan **dampak** dari 1 sampai 5, lalu mengalikannya.

| Skor | Peluang (dalam setahun) | Dampak |
| --- | --- | --- |
| 1 | Hampir tidak pernah | Gangguan kecil, selesai sehari |
| 2 | Jarang | Beberapa pesanan tertunda |
| 3 | Mungkin | Produksi terganggu seminggu |
| 4 | Cukup sering | Pelanggan penting terdampak |
| 5 | Hampir pasti | Usaha terancam atau ada bahaya keselamatan |

Definisi di tabel itu ilustrasi terpisah. Yang penting, kalian sepakat arti tiap angka sebelum menilai.

### Menambahkan kemudahan deteksi

Di bab 1 kamu sudah meminjam gaya FMEA. Versi yang sedikit lebih lengkap memakai tiga angka: **severity** (seberapa parah), **occurrence** (seberapa sering), dan **detection** (seberapa sulit diketahui sebelum berdampak; 1 mudah diketahui, 5 sulit). Hasil kalinya disebut **risk priority number** (RPN).

```
RPN = severity x occurrence x detection
```

Contoh ilustrasi terpisah:

| Risiko | S | O | D | RPN |
| --- | --- | --- | --- | --- |
| Pemasok parafin berhenti | 5 | 2 | 3 | 30 |
| Sumbu habis karena tidak dicek | 4 | 3 | 4 | 48 |
| Pewarna merah habis sebelum hari besar | 4 | 3 | 3 | 36 |
| Kebakaran bahan | 5 | 1 | 4 | 20 |
| Orang kunci sakit panjang | 4 | 2 | 4 | 32 |

Sumbu habis mendapat RPN tertinggi karena sering terjadi dan tidak terlihat sampai terlambat. Obatnya murah: dua wadah (two-bin) dari C07 bab 6 membuatnya mudah dideteksi, sehingga D turun.

### Hati-hati membaca skor

Perkalian skor adalah alat bantu, bukan ilmu pasti. Kebakaran hanya mendapat RPN 20, padahal akibatnya bisa menghilangkan seluruh usaha dan membahayakan orang. Untuk risiko dengan severity 5, tangani meskipun skornya rendah. Aturan praktis: urutkan menurut RPN, lalu naikkan semua yang menyangkut keselamatan atau kelangsungan usaha ke atas daftar.

### Daftar risiko

**Risk register** adalah satu tabel yang memuat risiko, penyebab, skor, tindakan, penanggung jawab, tanda peringatan, dan tanggal tinjauan. Ukurannya cukup satu halaman. Sepuluh baris yang dibaca tiap bulan lebih berguna daripada seratus baris yang tidak pernah dibuka.

## 10.4 Bullwhip Effect

Di C07 bab 7 kamu sudah melihat **bullwhip effect**: gejolak pesanan membesar saat informasi naik ke hulu. Sekarang kita membongkarnya.

### Simulasi sederhana

Bayangkan tiga lapis: toko, distributor, dan pabrik. Setiap lapis memakai aturan yang tampak masuk akal: "Jaga stok setara dua kali permintaan terakhir." Barang yang dipesan datang seketika, sehingga tidak ada lead time. Pelanggan akhir membeli 100 lusin tiap minggu, kecuali minggu ke-3 ketika membeli 120. Stok awal tiap lapis 200.

Untuk setiap lapis:

```
Stok setelah menjual    = stok sebelumnya - permintaan
Pesanan = (2 x permintaan) - stok setelah menjual, minimal 0
Stok baru = stok setelah menjual + pesanan
```

Stok negatif berarti ada pesanan yang belum terpenuhi (backorder) dan ikut dipesan. Hasilnya:

| Minggu | Pembeli akhir | Pesanan toko | Pesanan distributor | Pesanan pabrik ke bahan |
| --- | --- | --- | --- | --- |
| 1 | 100 | 100 | 100 | 100 |
| 2 | 100 | 100 | 100 | 100 |
| 3 | 120 | 160 | 280 | 640 |
| 4 | 100 | 60 | 0 | 0 |
| 5 | 100 | 100 | 40 | 0 |
| 6 | 100 | 100 | 100 | 0 |
| 7 | 100 | 100 | 100 | 0 |
| 8 | 100 | 100 | 100 | 0 |

Ikuti kolom toko pada minggu 3. Toko punya 200, menjual 120, sisa 80. Targetnya 240 (2 x 120), jadi memesan 160. Minggu berikutnya pembeli kembali 100: stok 240 - 100 = 140, target 200, pesanan hanya 60.

Sekarang distributor melihat 160 sebagai "permintaan". Targetnya 320, sisa stok 200 - 160 = 40, pesanannya 280. Minggu berikutnya ia menerima 60, stoknya 260, targetnya 120, jadi tidak memesan sama sekali.

Pabrik melihat 280 dan memesan 640 ke pemasok bahan, lalu berminggu-minggu tidak memesan apa pun.

**Perubahan pembeli akhir hanya 20 lusin, satu minggu. Di ujung hulu, pesanan melonjak menjadi 640 lalu nol.** Padahal tidak ada seorang pun yang berbuat bodoh. Setiap orang hanya melihat pesanan dari bawahnya.

### Mengukur besarnya

Ukuran yang lazim adalah perbandingan variasi pesanan dengan variasi permintaan, sering dihitung sebagai rasio varians:

```
Rasio bullwhip = varians pesanan / varians permintaan
```

Dengan data delapan minggu di atas, varians pembeli akhir 43,75. Varians pesanan toko 643,75, distributor 5.743,75, dan pabrik 42.675. Rasio terhadap pembeli akhir kira-kira 14,7 kali di toko, 131 kali di distributor, dan 975 kali di pabrik. Angka persisnya bergantung pada aturan yang dipakai, lead time, dan panjang data, jadi yang penting polanya: setiap lapis memperbesar gejolak lapis sebelumnya. Kalau ada lead time, biasanya lebih parah lagi, karena orang memesan untuk menutup masa tunggu yang panjang.

### Empat penyebab klasik

Hau Lee, V. Padmanabhan, dan Seungjin Whang pada 1997 menjelaskan empat penyebab utama:

1. **Pemrosesan sinyal permintaan**: tiap lapis mengubah ramalan berdasarkan pesanan dari bawah, lalu menambah atau mengurangi cadangan. Simulasi di atas adalah contohnya.
2. **Pemesanan bergerombol** (order batching): memesan sekali sebulan atau saat truk penuh, sehingga hulu melihat lonjakan lalu sunyi. Ini berhubungan dengan biaya pesan dan EOQ.
3. **Fluktuasi harga**: diskon membuat pembeli menimbun (forward buying), lalu berhenti membeli.
4. **Permainan jatah** (rationing and shortage gaming): ketika barang langka dan dijatah, pembeli memesan lebih banyak dari yang dibutuhkan, lalu membatalkan saat pasokan pulih.

### Meredam bullwhip

| Penyebab | Cara meredam |
| --- | --- |
| Sinyal permintaan | Bagikan data sell-out, ramalkan dari permintaan akhir, jangan bereaksi penuh terhadap satu lonjakan |
| Pemesanan bergerombol | Pesan lebih sering dalam jumlah kecil; turunkan biaya pesan; gabung pengiriman |
| Fluktuasi harga | Kurangi promo mendadak; beri harga stabil |
| Permainan jatah | Jatah berdasarkan riwayat pembelian, bukan ukuran pesanan; komunikasikan jadwal pasokan |

Di usaha kecil, langkah yang paling praktis: tanya distributor "berapa yang benar-benar terjual?", jangan hanya "berapa mau dipesan?". Sebelum membeli cetakan baru karena pesanan melonjak, tanyakan apakah lonjakan itu di pembeli akhir atau hanya penimbunan.

Reaksi setengah hati juga membantu. Misalnya, kalau ramalanmu memakai exponential smoothing dari bab 2 dengan alpha kecil, satu minggu aneh tidak mengguncang rencana. Kalau lonjakan memang bertahan, ramalan akan naik perlahan.

## 10.5 Gangguan Besar dari Dunia Nyata

Tiga contoh yang sering dibahas:

- **Aisin dan Toyota, 1997.** Kebakaran di pabrik pemasok Aisin Seiki mengganggu pasokan komponen rem yang sangat bergantung pada satu sumber. Produksi Toyota sempat berhenti, lalu pulih dalam hitungan hari berkat jaringan pemasok yang membantu memproduksi pengganti. Pelajarannya: sumber tunggal berisiko, dan hubungan yang baik bisa mempercepat pemulihan.
- **Kebakaran pabrik chip Philips, 2000.** Kebakaran di fasilitas Philips di Amerika Serikat mengganggu pasokan chip untuk Nokia dan Ericsson. Nokia dikenal bergerak cepat mencari alternatif, sedangkan Ericsson lebih lambat menyadari dampaknya dan menanggung kerugian lebih besar. Pelajarannya: deteksi dini dan tindakan cepat.
- **Banjir Thailand, 2011.** Banjir mengganggu pabrik komponen, termasuk bagian untuk hard disk, sehingga pasokan global terdampak. Pelajarannya: banyak pemasok di satu wilayah tetap merupakan satu titik risiko.

Pelajaran untuk usaha kecil bukan menyalin strategi perusahaan besar, tetapi mengajukan pertanyaan yang sama: siapa sumber tunggalku, di mana mereka berada, dan seberapa cepat aku tahu kalau mereka bermasalah?

## 10.6 Strategi Mitigasi

Empat pilihan dasar menghadapi risiko:

| Pilihan | Arti | Contoh |
| --- | --- | --- |
| Hindari | Menghilangkan sumber risiko | Tidak menerima pesanan custom dengan bahan yang hanya ada di satu pemasok jauh |
| Kurangi | Menurunkan peluang atau dampak | Dua wadah, SOP, pemasok kedua, alat pemadam |
| Pindahkan | Membagi akibat ke pihak lain | Asuransi, klausul kontrak |
| Terima | Menanggung dengan sadar | Kendaraan antar rusak; pakai kurir |

Untuk asuransi dan klausul kontrak, cakupan serta syaratnya berbeda-beda; cek polis dan aturan terbaru, dan minta bantuan orang yang paham.

### Alat mitigasi untuk rantai pasok

- **Stok cadangan strategis**: tambahan di atas safety stock biasa, khusus untuk gangguan pasokan.
- **Pemasok kedua**: sebagian kecil pembelian rutin ke pemasok kedua supaya hubungan dan mutu teruji. Lihat bab 7.
- **Bahan pengganti** yang sudah diuji. Untuk lilin, penggantian bahan, sumbu, atau wadah harus diuji dulu karena menyangkut keselamatan.
- **Kapasitas cadangan**: alat kedua, kesepakatan dengan bengkel lain.
- **Postponement** dari bab 9, sehingga stok setengah jadi bisa dipakai untuk berbagai produk.
- **Visibilitas**: tahu lebih awal dari kartu stok, data pemasok, dan komunikasi rutin.
- **Cadangan kas**: agar bisa membeli ketika harga naik atau membayar pemasok baru yang belum memberi tempo.

Setiap alat punya biaya. Itu sebabnya kamu menghitung.

## 10.7 Menghitung Apakah Mitigasi Sepadan

Pakai **kerugian harapan** (expected loss):

```
Kerugian harapan = peluang kejadian per tahun x kerugian kalau terjadi
```

Contoh ilustrasi terpisah, parafin. Celah 20 hari. Kalau pemasok berhenti, margin hilang Rp 1.000.000 per hari selama celah (Rp 20.000.000), ditambah perkiraan kehilangan pelanggan Rp 10.000.000. Total Rp 30.000.000. Peluang kejadian diperkirakan 10% per tahun.

```
Kerugian harapan = 10% x 30.000.000 = 3.000.000 per tahun
```

**Pilihan A: stok strategis.** Tambah 20 hari pemakaian, yaitu 400 kg. Dengan harga bahan ilustrasi Rp 25.000 per kg, modal tertahan Rp 10.000.000. Biaya simpan 2% per bulan berarti Rp 200.000 per bulan atau Rp 2.400.000 per tahun. Ditambah soal ruang dan risiko api.

**Pilihan B: pemasok kedua.** Biaya sekali untuk mencari dan menguji Rp 1.500.000, ditambah Rp 300.000 per tahun untuk menjaga hubungan (misalnya sebagian pembelian dengan harga sedikit lebih tinggi). TTR diperkirakan turun dari 35 hari menjadi 10 hari, lebih kecil dari TTS 15 hari, sehingga celah tertutup.

| Pilihan | Biaya tahun pertama | Biaya tahun berikutnya | Sisa celah |
| --- | --- | --- | --- |
| Tidak melakukan apa-apa | 3.000.000 (harapan) | 3.000.000 | 20 hari |
| Stok strategis | 2.400.000 | 2.400.000 | 0 |
| Pemasok kedua | 1.800.000 | 300.000 | 0 |

Pemasok kedua lebih murah. Tetapi periksa asumsinya: apakah pengganti sudah benar-benar diuji, dan apakah pemasok kedua tidak mengambil bahan dari sumber yang sama dengan pemasok pertama? Kalau ya, keduanya gagal bersamaan.

### Peluang impas

Peluang sering hanya tebakan. Cara yang lebih jujur: hitung pada peluang berapa tindakan itu sepadan.

```
Peluang impas = biaya tindakan per tahun / kerugian yang dicegah
              = 2.400.000 / 30.000.000 = 8%
```

Kalau kalian percaya peluang pemasok berhenti lebih besar dari 8% per tahun, stok strategis sepadan secara harapan. Percakapan "apakah lebih dari 8%?" jauh lebih produktif daripada berdebat angka persisnya.

Ingat juga bahwa kerugian harapan menyembunyikan ukuran pukulan. Kalau kejadiannya bisa menutup usaha, wajar membayar lebih dari nilai harapannya.

### Pewarna merah

Celah 9 hari, pemakaian 0,1 kg per hari, tambahan stok 0,9 kg, dibulatkan 1 kg. Dengan harga ilustrasi Rp 200.000 per kg, modal tertahan Rp 200.000, biaya simpan sekitar Rp 48.000 per tahun. Tidak perlu analisis panjang: lakukan. Tetapi periksa umur simpan dan kondisi penyimpanannya dengan pemasok.

## 10.8 Skenario dan Rencana Cadangan

Skor risiko memberi urutan. **Skenario** memberi gambaran: apa yang terjadi, hari demi hari, kalau risiko itu benar-benar muncul.

### Menulis skenario

Pilih dua atau tiga kejadian yang paling berbahaya atau paling membingungkan. Tulis dalam beberapa kalimat, misalnya: "Dua minggu sebelum musim ramai, pemasok parafin mengabari tidak bisa mengirim selama satu bulan." Lalu jawab: apa yang kita lakukan hari ini, minggu ini, dan bulan ini; siapa yang memutuskan; berapa uang yang dibutuhkan; pelanggan mana yang diberi tahu lebih dulu.

### Rencana cadangan

**Contingency plan** adalah rencana yang disiapkan sebelum kejadian. Isinya:

1. **Pemicu** (trigger): tanda yang jelas bahwa rencana dijalankan, misalnya "pemasok belum mengirim dua hari setelah jadwal" atau "stok parafin di bawah 150 kg tanpa kepastian kiriman".
2. **Penanggung jawab**: satu nama, plus pengganti.
3. **Langkah berurutan**: hubungi siapa, pesan apa, batas biaya.
4. **Prioritas pelanggan**: siapa yang dilayani lebih dulu bila pasokan terbatas, dan atas dasar apa.
5. **Komunikasi**: kalimat awal untuk pelanggan, supaya tidak menunggu sempurna.
6. **Kapan kembali normal** dan apa yang dicatat.

Contoh ringkas, fiktif:

| Unsur | Isi |
| --- | --- |
| Risiko | Parafin tidak datang |
| Pemicu | Kiriman terlambat 2 hari, atau stok tinggal 10 hari tanpa konfirmasi |
| Penanggung jawab | Dina; pengganti Pak Hasan |
| Hari 1 | Konfirmasi ke pemasok utama, hubungi pemasok kedua, hitung TTS |
| Hari 2 sampai 3 | Pesan darurat dalam batas Rp 10.000.000; susun prioritas pesanan |
| Hari 4 | Beri tahu pelanggan yang terdampak beserta pilihan tanggal |
| Pemulihan | Catat penyebab, perbarui daftar risiko |

### Latihan meja

Rencana yang tidak pernah dicoba sering gagal pada detail: nomor telepon lama, batas uang yang tidak diketahui, orang yang tidak tahu perannya. **Tabletop exercise** adalah latihan tanpa alat: kumpulkan orang, bacakan skenario, minta masing-masing menyebut tindakannya. Satu jam dua kali setahun sudah cukup untuk menemukan celah.

## 10.9 Kelangsungan Usaha

**Business continuity** adalah kemampuan usaha melanjutkan kegiatan penting saat terjadi gangguan. Untuk usaha kecil, empat hal paling penting.

**Orang.** Kalau Pak Hasan sakit dua minggu, siapa yang menakar warna, menghubungi pemasok, memutuskan kredit pelanggan? Siapkan cadangan untuk tiap peran kunci, mulai dari yang paling sering dibutuhkan.

**Data.** Catatan pesanan, resep, daftar pemasok, dan saldo piutang harus punya salinan di tempat lain. Aturan sederhana: tiga salinan, di dua jenis media, satu di lokasi berbeda. Pastikan salinannya bisa dibuka, bukan hanya ada.

**Tempat dan alat.** Parafin mudah terbakar. Simpan jauh dari sumber panas, sediakan alat pemadam yang sesuai, dan jangan menyiram lelehan lilin yang terbakar dengan air. Tanyakan pihak berwenang (misalnya dinas pemadam setempat) tentang penyimpanan dan penanganan yang aman, serta cek aturan terbaru.

**Uang.** Cadangan kas untuk menutup beberapa minggu biaya tetap membuatmu punya waktu memilih. Hitungan arus kas dari C01 dan C03 membantumu menentukan jumlahnya.

## 10.10 Risiko di Studio Kanvas

Studio Kanvas (fiktif) punya rantai berupa layanan digital. Contoh daftar risiko ringkas, ilustrasi terpisah:

| Risiko | S | O | D | Tindakan |
| --- | --- | --- | --- | --- |
| Penyedia model AI mengubah harga atau membatasi akses | 4 | 3 | 2 | Lapisan pemisah di kode, uji satu alternatif tiap kuartal, batas biaya |
| Developer utama keluar | 4 | 2 | 3 | Dokumentasi, dua orang paham tiap sistem |
| Data klien hilang | 5 | 1 | 4 | Cadangan otomatis dan uji pemulihan |
| Klien terbesar berhenti | 5 | 2 | 3 | Pantau porsi pendapatan, cari sumber lain |

Harga, batas penggunaan, dan ketersediaan model AI berubah cepat, jadi cek yang terbaru. Perhatikan uji pemulihan data: cadangan yang belum pernah dipulihkan hanyalah harapan.

Di Studio Kanvas ada juga versi bullwhip: satu klien mendadak meminta banyak fitur, tim merekrut kontraktor, lalu permintaan turun. Pertanyaannya sama: apakah permintaan ini bertahan di pemakai akhir, atau sekadar lonjakan sementara?

## 10.11 Risiko Permintaan dan Harga Bahan

Sebagian besar contoh tadi soal pasokan. Padahal permintaan dan harga juga sumber risiko, dan keduanya sering terkait dengan keputusan persediaan.

### Permintaan jauh di atas atau di bawah ramalan

Ramalan selalu salah, yang bisa diatur adalah akibat salahnya. Bab 2 memberi ukuran error. Dari sisi risiko, tanyakan: kalau permintaan musim ramai ternyata 30% di atas ramalan, apa yang terjadi? Kalau 30% di bawah, apa yang tersisa di gudang?

Contoh ilustrasi terpisah: ramalan lilin hias merah untuk musim 3.000 batang. Biaya per batang Rp 3.500, harga jual Rp 4.800, sisa yang tidak laku diperkirakan hanya bisa dijual Rp 2.500 (diobral atau dilebur).

| Produksi | Permintaan nyata 2.100 (30% di bawah) | Permintaan nyata 3.900 (30% di atas) |
| --- | --- | --- |
| 3.000 batang | Untung 2.100 x 1.300 = 2.730.000, rugi sisa 900 x 1.000 = 900.000, bersih 1.830.000 | Untung 3.000 x 1.300 = 3.900.000, pesanan hilang 900 batang |
| 3.600 batang | Untung 2.730.000, rugi sisa 1.500 x 1.000 = 1.500.000, bersih 1.230.000 | Untung 3.600 x 1.300 = 4.680.000, pesanan hilang 300 batang |

Memproduksi lebih banyak menambah untung kalau ramai, tetapi mengurangi untung kalau sepi. Kalau rugi per batang sisa (Rp 1.000) lebih kecil daripada untung per batang terjual (Rp 1.300), cenderung masuk akal memproduksi sedikit di atas ramalan tengah. Kalau sisanya tidak bisa dijual sama sekali (rugi Rp 3.500), arahnya berbalik. Ini logika "newsvendor" yang dipakai untuk barang musiman, seperti contoh di C07 bab 6.

Cara mengurangi risiko tanpa menebak lebih pintar:

- Terima pesanan awal dengan uang muka, sehingga sebagian permintaan sudah pasti.
- Produksi dalam dua gelombang: gelombang pertama lebih awal, gelombang kedua setelah melihat tanda permintaan.
- Simpan produk dasar putih, warnai atau kemas belakangan (postponement), kalau proses dan mutunya memungkinkan.
- Utamakan warna yang bisa dijual di luar musim.

### Harga bahan naik

Harga bahan seperti parafin berubah mengikuti pasar; cek yang terbaru dan jangan menebak arahnya. Yang bisa kamu lakukan adalah mengukur kepekaan margin. Contoh ilustrasi terpisah: satu batang memakai 80 gram bahan, sehingga setiap kenaikan Rp 1.000 per kg menambah biaya Rp 80 per batang. Kalau margin per batang Rp 1.300, kenaikan Rp 5.000 per kg memakan Rp 400, atau sekitar 31% margin.

Tindakan yang tersedia:

- Beri masa berlaku pada penawaran harga ke pelanggan, misalnya 14 hari.
- Untuk pesanan besar dengan kirim jauh ke depan, minta klausul penyesuaian harga atau beli bahannya saat pesanan dikonfirmasi.
- Sepakati dengan pemasok pemberitahuan sebelum harga berubah.
- Pantau biaya per batang secara bulanan (C02) dan tinjau harga jual dengan jadwal, bukan saat terdesak.

Membeli banyak "sebelum naik" adalah spekulasi. Kalau tetap dilakukan, tetapkan batas rupiah dan batas stok sebelumnya, supaya kerugian kalau tebakan salah sudah diketahui.

### Pelanggan yang terlalu besar

Kalau satu pelanggan menyumbang, misalnya, 40% penjualan, kehilangannya akan terasa sebagai gangguan pasokan terbalik: kapasitas menganggur, stok khusus tidak terpakai, piutang mungkin macet. Hitung porsi pelanggan terbesar secara berkala, batasi kredit, dan hindari menyimpan banyak stok yang hanya cocok untuknya tanpa komitmen tertulis. Menambah pelanggan baru adalah mitigasi, sama seperti menambah pemasok kedua.

## 10.12 Menjalankan Sesi Risiko Pertama Bersama Keluarga

Daftar risiko paling baik dibuat bersama orang yang tahu lantai produksi. Alokasikan sekitar 90 menit.

| Waktu | Kegiatan | Hasil |
| --- | --- | --- |
| 10 menit | Jelaskan tujuan: melindungi usaha, bukan mencari kesalahan | Semua tahu arah obrolan |
| 25 menit | Tanya cerita: "Kapan produksi pernah berhenti? Kenapa?" | Daftar kejadian nyata |
| 20 menit | Telusuri peta, cari titik tunggal | Daftar risiko tambahan |
| 20 menit | Beri skor bersama | Urutan awal |
| 15 menit | Pilih tiga tindakan, tunjuk pemilik dan tanggal | Rencana aksi |

Mulai dari cerita, bukan dari formulir. Ayahmu mungkin tidak akan menjawab "apa risiko pasokanmu?", tetapi bisa bercerita panjang tentang tahun ketika kiriman parafin terlambat tiga minggu. Di dalam cerita itu ada pemicu, TTR nyata, dan cara lama yang berhasil. Catat semuanya.

Beberapa hal yang membuat sesi berjalan baik:

- Jangan membantah pendapat di awal. Catat dulu, uji dengan data belakangan.
- Kalau ada perbedaan skor, tanyakan alasannya. Perbedaan itu sering menunjukkan informasi yang tidak dimiliki semua orang.
- Tutup dengan tindakan kecil yang selesai dalam seminggu, misalnya menulis nomor pemasok di lembar yang ditempel di dinding atau menyiapkan wadah cadangan sumbu.
- Jadwalkan tinjauan berikutnya sebelum bubar.

Ingat juga etika di usaha keluarga. Membicarakan "kalau Bapak sakit" bisa terasa tidak nyaman. Arahkan ke keinginan bersama agar usaha tetap jalan dan karyawan tetap digaji. Urusan suksesi yang lebih luas dibahas di FAM1.

## 10.13 Proyek: Kebijakan Stok Pelita Jaya

Silabus OPS3 menutup dengan **kebijakan stok**: aturan tertulis tentang apa yang disimpan, berapa, kapan memesan, siapa bertindak, dan apa yang dilakukan saat terganggu. Berikut contoh lengkap. Semua angka ilustrasi terpisah, dan Pelita Jaya fiktif.

### Langkah 1: Ramalan permintaan

Bab 2 memberi cara meramal. Misalkan setelah membandingkan beberapa metode dan ukuran error, Dina memakai rata-rata untuk bulan biasa dan penyesuaian indeks musiman untuk hari besar. Kebutuhan parafin yang diturunkan dari ramalan: sekitar 500 kg per bulan biasa, atau 20 kg per hari kerja (300 hari kerja setahun, total 6.000 kg). Musim ramai diperkirakan 1,4 kali, yaitu 28 kg per hari.

### Langkah 2: Klasifikasi

| Barang | Nilai pemakaian | Kekritisan | Perlakuan |
| --- | --- | --- | --- |
| Parafin | Tinggi (A) | Tinggi | EOQ, ROP, safety stock statistik, tinjau tiap hari |
| Sumbu kecil | Rendah (B/C) | Tinggi | Two-bin, cadangan tebal |
| Pewarna merah | Rendah (C) | Tinggi saat hari besar | Cadangan tambahan menjelang musim |
| Kardus | Sedang (B) | Sedang | Periodic review mingguan |
| Lilin putih jadi | Tinggi | Tinggi | Order-up-to, tinjau mingguan |

### Langkah 3: Jumlah pesan parafin

Biaya pesan Rp 150.000 sekali, biaya simpan 2% per bulan dari harga Rp 25.000, yaitu Rp 6.000 per kg per tahun. EOQ dari bab 4:

```
EOQ = akar(2 x D x S / H)
    = akar(2 x 6.000 x 150.000 / 6.000)
    = akar(300.000)
    = 547,7 kg, dibulatkan 550 kg (kelipatan karung 25 kg)
```

Cek ruang: stok maksimum sekitar cadangan 68 kg ditambah 550 kg, yaitu 618 kg. Pastikan ruang aman muat.

### Langkah 4: Safety stock dan ROP parafin

Pemakaian harian 20 kg, standar deviasi 4 kg. Lead time 6 hari, standar deviasi 2 hari. Service level 95% (z = 1,65).

```
sigma_total = akar(L x sd_d^2 + d^2 x sd_L^2)
            = akar(6 x 16 + 400 x 4)
            = akar(1.696) = 41,2 kg
Safety stock = 1,65 x 41,2 = 68 kg
ROP          = 20 x 6 + 68 = 188 kg
```

Perhatikan bahwa ketidakpastian lead time (bagian 1.600) jauh lebih besar daripada ketidakpastian pemakaian (bagian 96). Memperbaiki keandalan kiriman lewat bab 8 akan menurunkan cadangan lebih banyak daripada memperhalus ramalan.

Untuk musim ramai (28 kg per hari), dengan asumsi standar deviasi harian naik menjadi 6 kg:

```
sigma_total = akar(6 x 36 + 784 x 4) = akar(3.352) = 57,9 kg
Safety stock = 1,65 x 57,9 = 96 kg
ROP          = 28 x 6 + 96 = 264 kg
```

ROP musim ramai dipakai paling lambat satu lead time sebelum musim dimulai.

### Langkah 5: Sumbu dan pewarna

Sumbu kecil: pemakaian 2 gulung per hari, standar deviasi 0,6, lead time 10 hari tetap.

```
Safety stock = 1,65 x 0,6 x akar(10) = 3,1, dibulatkan 4 gulung
ROP          = 2 x 10 + 4 = 24 gulung
```

Dengan two-bin: wadah cadangan berisi 24 gulung. Ketika wadah utama habis, pesan.

Pewarna merah: pemakaian 0,1 kg per hari, standar deviasi 0,05, lead time 14 hari.

```
Safety stock = 1,65 x 0,05 x akar(14) = 0,31 kg
ROP          = 0,1 x 14 + 0,31 = 1,71 kg
```

Menjelang hari besar, tambahkan 1 kg cadangan strategis untuk menutup celah pemulihan yang dihitung di 10.2.

### Langkah 6: Barang jadi

Lilin putih standar: permintaan 1.000 batang per minggu, standar deviasi 150. Ditinjau tiap minggu (R = 1), lead time produksi 1 minggu (L = 1).

```
Order-up-to = d x (R + L) + z x sd x akar(R + L)
            = 1.000 x 2 + 1,65 x 150 x 1,414
            = 2.350 batang
```

Setiap Senin, produksi sebanyak 2.350 dikurangi posisi stok (stok ada + sedang diproduksi - pesanan belum dikirim). Pastikan jumlah itu tidak melampaui kapasitas cetakan (bab 6).

### Langkah 7: Biaya dan uang

Rata-rata persediaan parafin sekitar setengah jumlah pesan ditambah cadangan: 550/2 + 68 = 343 kg, atau sekitar Rp 8.575.000 pada harga ilustrasi. Biaya simpan tahunan: 343 x 6.000 = Rp 2.058.000. Biaya pesan: 6.000/550 = 10,9 kali x Rp 150.000 = Rp 1.636.000.

Bandingkan dengan kebiasaan lama membeli 1.500 kg sekaligus: rata-rata persediaan 750 + 68 = 818 kg atau Rp 20.450.000, biaya simpan Rp 4.908.000, biaya pesan 4 kali x Rp 150.000 = Rp 600.000. Total kebiasaan lama Rp 5.508.000, total kebijakan baru Rp 3.694.000. Penghematan sekitar Rp 1,8 juta per tahun dan kas tertahan turun sekitar Rp 11,9 juta. Kalau pemasok memberi potongan untuk pembelian besar, hitung apakah potongannya melebihi selisih ini, dengan cara di C07 bab 6.

### Langkah 8: Risiko dan pemicu

Dari 10.7, jalankan pemasok kedua untuk parafin. Sampai pemasok kedua teruji, naikkan stok cadangan sementara. Jalankan two-bin untuk sumbu. Tambahkan cadangan pewarna menjelang musim.

### Langkah 9: Dokumen kebijakan satu halaman

| Barang | Kapan pesan | Berapa | Siapa | Cek |
| --- | --- | --- | --- | --- |
| Parafin | Posisi stok 188 kg (musim ramai 264 kg) | 550 kg | Dina | Setiap hari produksi |
| Sumbu kecil | Wadah utama habis (sisa 24 gulung) | Sesuai jumlah pesan yang disepakati | Karyawan gudang lapor, Dina pesan | Setiap hari |
| Pewarna merah | 1,7 kg | Sesuai jumlah pesan | Dina | Mingguan; harian saat musim |
| Lilin putih jadi | Tiap Senin | Sampai 2.350 batang | Kepala produksi | Mingguan |

Aturan tambahan:

- Pemakaian dicatat setiap batch. Hitung siklus parafin tiap minggu, barang lain tiap bulan (bab 5).
- Pembelian di atas jumlah normal dibicarakan dulu dengan Pak Hasan.
- Stok cadangan boleh dipakai saat gangguan, lalu diisi kembali.
- Tinjau kebijakan tiap tiga bulan dan sebelum musim ramai.
- Ukur: jumlah hari kehabisan stok, nilai persediaan, OTIF.

### Langkah 10: Uji coba

Jangan menerapkan semua sekaligus. Mulai dengan parafin dan sumbu selama satu bulan. Catat kapan aturan dilanggar dan mengapa. Perbaiki angka berdasarkan data nyata. Kebijakan yang baik berubah seiring data, tetapi perubahannya disengaja, bukan diam-diam.

## Studi Kasus: Kabar Kelangkaan

> Kasus fiktif, angka ilustrasi terpisah.

Suatu pagi Pak Hasan mendengar dari sesama pengusaha bahwa parafin akan langka. Ia ingin membeli enam bulan sekaligus, sekitar 3.000 kg, dengan uang Rp 75.000.000. Kas usaha Rp 90.000.000, dan bulan depan ada pembayaran gaji, sewa, dan cicilan sekitar Rp 30.000.000. Pemasok juga bilang pesanan sekarang dijatah 60% dari permintaan.

Pertanyaan:

1. Apa tanda bahwa ini mungkin bullwhip atau permainan jatah?
2. Apa yang perlu diperiksa sebelum membeli?
3. Apa risiko dari membeli dan dari tidak membeli?
4. Usul apa yang bisa kalian sepakati?

**Pembahasan.** Informasinya berupa kabar, bukan data. Penjatahan membuat orang memesan lebih banyak, yang membuat kelangkaan tampak lebih parah. Periksa: konfirmasi tertulis dari pemasok, pendapat pemasok lain, alasan kelangkaan, ruang dan keamanan api, serta arus kas. Membeli penuh menyisakan kas Rp 15.000.000, di bawah kewajiban bulan depan Rp 30.000.000. Itu risiko yang jauh lebih pasti daripada kelangkaan. Usulan: tambah cadangan secara bertahap, misalnya setara satu bulan (500 kg, sekitar Rp 12.500.000), mulai mencari pemasok kedua, tetapkan pemicu untuk pembelian berikutnya, dan tinjau tiap minggu. Kalau kabar itu benar, kamu sudah lebih siap; kalau tidak, kas tetap aman.

## Pertanyaan yang Sering Muncul

**Apakah usaha sekecil ini butuh daftar risiko?** Ya, satu halaman. Semakin kecil usahanya, semakin sedikit cadangan untuk menanggung kejutan.

**Berapa stok cadangan yang "aman"?** Tidak ada angka tunggal. Hitung dari celah TTR dikurangi TTS dan dari variasi harian, lalu bandingkan biayanya dengan kerugian kalau habis.

**Kalau pemasok utama tersinggung saat kami mencari pemasok kedua?** Sampaikan jujur bahwa ini untuk kelangsungan usaha, pertahankan porsi terbesar pada pemasok utama, dan jaga pembayaran tepat waktu.

**Perlukah membeli asuransi?** Tergantung risiko dan harga premi. Tanyakan beberapa penyedia, baca pengecualiannya, dan cek aturan terbaru.

**Seberapa sering daftar risiko ditinjau?** Setiap tiga bulan, sebelum musim ramai, dan setelah setiap kejadian nyata.

## Kesalahan Umum

- Menimbun besar-besaran karena kabar, sehingga memperbesar bullwhip dan menghabiskan kas.
- Menganggap dua pemasok berarti aman, padahal sumbernya sama.
- Menilai risiko sekali lalu tidak pernah ditinjau.
- Mengandalkan skor tanpa memberi perhatian khusus pada keselamatan.
- Membuat rencana cadangan tanpa pemicu, sehingga tidak ada yang tahu kapan mulai.
- Memiliki cadangan data yang tidak pernah diuji.
- Membiarkan kebijakan stok hanya di kepala satu orang.

## Rangkuman

Risiko rantai pasok mencakup pasokan, permintaan, proses, lingkungan, dan keuangan. Titik kegagalan tunggal dicari di peta, lalu dibandingkan TTS dan TTR. Peluang, dampak, dan deteksi membantu mengurutkan, dengan perhatian khusus pada keselamatan. Bullwhip muncul dari sinyal permintaan, pesanan bergerombol, harga, dan penjatahan, dan diredam dengan berbagi data, pesanan lebih sering, dan harga stabil. Mitigasi dipilih dengan membandingkan biaya dengan kerugian harapan atau peluang impas. Rencana cadangan punya pemicu, penanggung jawab, dan diuji. Kebijakan stok satu halaman menyatukan ramalan, klasifikasi, jumlah pesan, titik pesan, cadangan, dan risiko menjadi aturan yang bisa dijalankan orang lain.

## Glosarium

| Istilah | Arti |
| --- | --- |
| Single point of failure | Satu hal yang kegagalannya menghentikan aliran |
| TTS | Lama usaha bertahan setelah sumber terhenti |
| TTR | Lama sampai pasokan pulih |
| FMEA | Analisis mode kegagalan dan dampaknya |
| RPN | Severity x occurrence x detection |
| Risk register | Daftar risiko beserta tindakan dan pemiliknya |
| Bullwhip effect | Pembesaran gejolak pesanan ke arah hulu |
| Forward buying | Membeli lebih awal karena harga atau kekhawatiran |
| Kerugian harapan | Peluang dikali dampak |
| Contingency plan | Rencana cadangan yang disiapkan sebelum kejadian |
| Trigger | Tanda untuk menjalankan rencana |
| Tabletop exercise | Latihan rencana lewat diskusi skenario |
| Business continuity | Kemampuan melanjutkan kegiatan penting saat gangguan |

## Soal Latihan

### A. Konsep

1. Apa beda variasi permintaan sehari-hari dan risiko gangguan, serta alat yang cocok untuk masing-masing?
2. Mengapa RPN tidak boleh menjadi satu-satunya penentu prioritas?
3. Sebutkan empat penyebab bullwhip dan satu cara meredam masing-masing.
4. Mengapa dua pemasok belum tentu berarti aman?
5. Apa unsur yang membuat rencana cadangan bisa dijalankan?

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah.

1. Stok bahan 180 kg, pemakaian 12 kg per hari, pengganti butuh 24 hari. Hitung TTS, celah, dan tambahan stok yang diperlukan.
2. Kerugian kalau bahan terputus Rp 45.000.000, peluang 8% per tahun. Stok tambahan berbiaya Rp 4.500.000 per tahun. Hitung kerugian harapan, peluang impas, dan keputusanmu.
3. Permintaan pembeli akhir: 50, 50, 70, 50, 50. Satu toko memakai aturan "stok = 2 x permintaan terakhir", stok awal 100, barang datang seketika. Hitung pesanan toko tiap minggu dan rasio puncak pesanan terhadap puncak permintaan.
4. Pemakaian 30 kg per hari, sd 5 kg, lead time 8 hari, sd 2 hari, z = 1,65. Hitung safety stock dan ROP. Bagian mana yang lebih menentukan?
5. Dua risiko: A (S=5, O=1, D=2) dan B (S=3, O=4, D=3). Hitung RPN dan jelaskan urutan tindakanmu.

### C. Kasus

1. Distributor terbesar Pelita Jaya menggandakan pesanan bulan ini. Pemasok parafin juga mengabari akan ada penjatahan. Susun langkah dua minggu ke depan.
2. Studio Kanvas memakai satu penyedia AI untuk produk utamanya. Tulis satu skenario gangguan dan rencana cadangan lengkap dengan pemicu.

## Tugas Lapangan: Proyek Kebijakan Stok

Ini proyek penutup OPS3. Jalankan tiga sampai empat minggu.

1. Pilih lima barang: tiga bahan penting, satu kemasan, satu produk jadi.
2. Kumpulkan data pemakaian dan lead time nyata. Kalau belum ada, mulai catat dan beri label perkiraan.
3. Buat peta risiko dengan TTS, TTR, dan RPN untuk minimal lima risiko.
4. Tentukan jumlah pesan, ROP, safety stock, atau order-up-to untuk kelima barang, dengan asumsi ditulis.
5. Hitung perkiraan kas tertahan sebelum dan sesudah.
6. Tulis kebijakan satu halaman dan satu rencana cadangan dengan pemicu.
7. Bicarakan dengan Pak Hasan. Catat keberatannya; itu sering berisi pengetahuan yang belum masuk hitungan.
8. Uji coba satu bulan untuk dua barang, lalu tulis apa yang berubah.

Kirim kebijakan, tabel hitungan (angka boleh disamarkan), dan refleksi satu halaman kepada Claude sebagai dosen untuk dinilai.

## Bacaan Lanjutan

- Sunil Chopra dan Peter Meindl, *Supply Chain Management: Strategy, Planning, and Operation*. Bab tentang bullwhip dan risiko.
- Yossi Sheffi, *The Resilient Enterprise*. Membahas bagaimana perusahaan menghadapi gangguan.
- Hau L. Lee, V. Padmanabhan, dan Seungjin Whang, "The Bullwhip Effect in Supply Chains", *Sloan Management Review*, 1997.
- Eliyahu M. Goldratt dan Jeff Cox, *The Goal*. Novel tentang aliran dan kendala.

Dengan bab ini OPS3 selesai. Kamu sekarang punya alat untuk menjaga bahan dan barang tersedia tanpa mengunci terlalu banyak uang. Mata kuliah berikutnya di konsentrasi operasi, OPS4, membahas otomatisasi, biaya pabrik, dan skala.
