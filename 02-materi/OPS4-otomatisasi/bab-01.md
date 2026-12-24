# Bab 1. Biaya Produksi per Batch

> OPS4 Otomatisasi, Biaya Pabrik, dan Skala Produksi. Bab pembuka. Fondasinya C02 Managerial Accounting, terutama perilaku biaya (bab 1), job dan process costing (bab 3), serta overhead (bab 4). Siapkan spreadsheet. Semua angka di bab ini adalah **angka ilustrasi**.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan mengapa batch adalah objek biaya yang wajar untuk pabrik lilin.
2. Menyusun lembar biaya batch yang memuat bahan, tenaga kerja, dan overhead.
3. Menghitung harga pokok produksi (HPP) per unit yang baik, bukan per unit yang dituang.
4. Menghitung tarif tenaga kerja dan tarif overhead yang masuk akal, termasuk biaya waktu menganggur.
5. Menguji bagaimana HPP berubah ketika harga bahan, yield, ukuran batch, atau warna berubah.
6. Membedakan biaya penuh (full cost) dengan biaya tambahan (incremental cost) saat memutuskan pesanan.
7. Membuat sistem pencatatan batch yang cukup ringan untuk dijalankan tim 3 sampai 4 orang.

Ukuran keberhasilannya sederhana: kalau ayahmu bertanya, "Batch merah kemarin biayanya berapa?", kamu bisa menjawab dengan angka, sumber angkanya, dan seberapa yakin kamu terhadapnya.

## Cara Belajar Bab Ini

Sediakan satu sampai dua minggu dengan beban 8 sampai 10 jam per minggu. Baca 1.1 sampai 1.3, lalu coba susun sendiri lembar biaya batch di 1.4 sebelum melihat hasilnya. Lanjutkan ke 1.5 dan seterusnya. Setiap kali melihat angka, tanyakan dua hal: angka ini datang dari timbangan, nota, atau dugaan? Dan apa yang terjadi pada keputusan kalau angka ini meleset 10%?

Bab ini tidak mengulang teori akuntansi biaya. Kalau istilah biaya variabel, biaya tetap, atau overhead terasa asing, buka kembali C02 bab 1 dan bab 4. Di sini fokusnya satu: menerapkannya pada satu panci, satu set cetakan, dan satu hari kerja.

## 1.1 Mengapa Batch

Pabrik lilin tidak membuat lilin satu per satu. Parafin dilelehkan dalam satu panci, diberi pewarna dan pewangi, dituang ke sekumpulan cetakan, didinginkan, dilepas, dirapikan, lalu dikemas. Sekumpulan produk yang melewati urutan itu bersama-sama disebut **batch**. Di OPS1 bab 1 pabrik lilin sudah diposisikan sebagai proses batch. Konsekuensinya untuk biaya cukup besar.

Ada biaya yang menempel pada **tiap batang**: parafin, sumbu, kemasan. Ada biaya yang muncul **sekali per batch**, tidak peduli isinya 50 atau 500 batang: membersihkan panci, menyiapkan cetakan, menimbang pewarna, mencampur sampai warnanya rata. Ada pula biaya yang muncul **per bulan**, tidak peduli jumlah batch: sewa, penyusutan peralatan, listrik dasar.

Tiga lapisan itu punya perilaku berbeda. Kalau kamu hanya menghitung "total pengeluaran bulan ini dibagi jumlah batang", tiga lapisan tersebut tercampur. Akibatnya, kamu tidak bisa menjawab pertanyaan yang paling sering muncul dalam praktik:

- Apakah pesanan kecil warna khusus masih layak diterima?
- Berapa selisih biaya lilin merah tua dibanding lilin putih?
- Kalau parafin naik, berapa harga jual minimum yang harus diubah?
- Apakah hari dengan banyak cacat itu mahal, atau hanya terasa menjengkelkan?

**Objek biaya** (cost object) adalah hal yang ingin kamu ketahui biayanya. Di bab ini objek biayanya dua: batch, lalu batang baik yang dihasilkan batch itu. Batch dipilih karena di situlah kamu bisa mengukur. Kamu bisa menimbang parafin yang masuk panci, menghitung batang yang keluar, dan mencatat jam mulai dan selesai. Mengukur biaya per batang secara langsung hampir mustahil.

Ada satu manfaat lain. Lembar biaya batch adalah jembatan antara pengetahuan produksi ayahmu dan angka keuangan. Resep versi terkontrol (OPS1 bab 5) menyebut berapa gram pewarna seharusnya dipakai. Lembar biaya mencatat berapa yang sebenarnya dipakai dan berapa rupiahnya.

## 1.2 Tiga Unsur Biaya Produksi

Biaya produksi (manufacturing cost) lazim dibagi tiga.

| Unsur | Isi di pabrik lilin | Cara mengukur per batch |
| --- | --- | --- |
| Bahan langsung (direct materials) | Parafin, sumbu, pewarna, pewangi, kemasan produk | Timbang, hitung, takar, kalikan harga |
| Tenaga kerja langsung (direct labor) | Waktu orang yang menyiapkan, menuang, melepas, merapikan, mengemas | Catat menit per langkah, kalikan tarif |
| Overhead pabrik (manufacturing overhead) | Gas pemanas, listrik, sewa area produksi, penyusutan alat, perawatan, kain lap, sabun pembersih | Variabel diukur atau diperkirakan; tetap dibagikan dengan tarif |

Yang **tidak** termasuk biaya produksi: gaji bagian penjualan dan administrasi, ongkos kirim ke pelanggan, biaya promosi, bunga pinjaman. Semuanya nyata dan harus ditutup oleh harga jual, tetapi tidak menempel pada persediaan barang jadi. Dalam bahasa C02, itu **biaya periode** (period cost), sedangkan biaya produksi adalah **biaya produk** (product cost).

Perbedaan ini berpengaruh pada laporan. Biaya produk masuk ke nilai persediaan lebih dulu dan baru menjadi beban, yaitu **harga pokok penjualan** (HPP atau cost of goods sold), ketika barangnya terjual. Biaya periode langsung menjadi beban pada bulan terjadinya.

Satu catatan istilah. Dalam percakapan sehari-hari di Indonesia, "HPP" sering dipakai untuk dua hal: biaya membuat satu unit, dan total biaya barang yang terjual dalam satu periode. Di bab ini kita pakai **HPP per unit** untuk yang pertama dan **HPP periode** untuk yang kedua. Saat berbicara dengan orang lain, pastikan dulu yang dimaksud yang mana.

### Bahan langsung: harga yang dipakai

Harga bahan yang mana? Ada tiga pilihan yang biasa:

- **Harga beli terakhir.** Paling dekat dengan biaya mengganti stok. Cocok untuk menentukan penawaran harga.
- **Rata-rata tertimbang** dari stok yang ada. Cocok untuk menilai persediaan dan menghitung laba.
- **Harga standar** yang ditetapkan di muka. Cocok untuk membandingkan rencana dan kenyataan (C02 bab 5).

Harga bahan sebaiknya sudah termasuk ongkos angkut dari supplier. Parafin yang murah tetapi mahal ongkos kirimnya tidak benar-benar murah. Untuk pajak atas pembelian dan apakah bisa dikreditkan, cek aturan terbaru atau tanyakan ke akuntan, karena bergantung pada status usaha.

### Tenaga kerja: tarif per jam produktif

Cara yang sering keliru adalah membagi upah bulanan dengan jam kerja yang dibayar. Padahal tidak semua jam yang dibayar dipakai membuat produk. Ada istirahat, menunggu parafin leleh, bersih-bersih umum, menerima kiriman, dan hari sepi.

Misalkan (angka ilustrasi) upah produksi Pelita Jaya Rp 7.500.000 per bulan, angka yang sama dengan komponen upah produksi di ilustrasi C02 bab 1. Tiga orang dibayar untuk kira-kira 480 jam, tetapi jam yang benar-benar bisa dipakai untuk pekerjaan produksi hanya sekitar 375 jam. Maka:

```
Tarif per jam dibayar   = 7.500.000 / 480 = Rp 15.625
Tarif per jam produktif = 7.500.000 / 375 = Rp 20.000
```

Kita pakai Rp 20.000. Tarif ini memasukkan biaya jam yang tidak terhindarkan, sehingga biaya batch tidak tampak lebih murah daripada kenyataan. Dalam praktik, tambahkan juga tunjangan, makan, iuran jaminan sosial, dan THR yang dibagi per bulan. Besaran kewajiban ketenagakerjaan bisa berubah, jadi cek aturan terbaru.

### Overhead: variabel diukur, tetap dibagikan

**Overhead variabel** naik seiring jumlah batch. Contoh paling jelas adalah gas pemanas. Kamu bisa memperkirakannya dengan menimbang tabung gas sebelum dan sesudah satu hari produksi, lalu membagi dengan jumlah batch hari itu.

**Overhead tetap** tidak berubah oleh jumlah batch dalam bulan itu. Ia dibagikan dengan **tarif overhead** (predetermined overhead rate): anggaran overhead tetap dibagi volume normal. **Volume normal** adalah tingkat produksi yang biasanya tercapai dalam bulan yang wajar, bukan bulan terbaik dan bukan bulan terburuk.

Untuk Pelita Jaya (angka ilustrasi):

| Komponen overhead tetap produksi | Rp per bulan |
| --- | --- |
| Sewa area produksi | 1.000.000 |
| Penyusutan peralatan | 1.000.000 |
| Listrik dasar dan air | 500.000 |
| Perawatan, kebersihan, lain-lain | 400.000 |
| **Total** | **2.900.000** |

Volume normal 40 batch per bulan, sehingga tarifnya Rp 72.500 per batch. Kalau batch di pabrikmu sangat berbeda ukuran atau lamanya, gunakan pemicu yang lebih tepat, misalnya jam panci atau jam cetakan. C02 bab 4 membahas pilihan pemicu biaya.

## 1.3 Lembar Biaya Batch

**Lembar biaya batch** (batch cost sheet) adalah satu halaman yang merekam apa yang masuk, apa yang keluar, dan berapa nilainya. Kerangkanya sebagai berikut.

| Bagian | Isian |
| --- | --- |
| Identitas | Nomor batch, tanggal, produk, warna, versi resep, penanggung jawab |
| Masukan | Parafin (kg), sumbu (buah), pewarna (gram), pewangi (gram), kemasan |
| Keluaran | Batang dituang, batang baik, batang cacat, bahan yang bisa dilelehkan ulang |
| Waktu | Jam mulai dan selesai tiap langkah, jumlah orang |
| Biaya | Bahan, tenaga kerja, overhead variabel, overhead tetap |
| Hasil | Total biaya batch, biaya per batang baik, catatan kejadian |

Nomor batch harus unik dan mudah diucapkan. Pola tanggal ditambah urutan sudah cukup, misalnya 2701-05-02 untuk batch kedua pada 5 Januari 2027. Tulis nomor yang sama pada kardus hasil. Kalau nanti ada keluhan warna atau retak, kamu bisa menelusuri batch asalnya. Penelusuran ini disebut **traceability**.

Pengisian lembar dibagi menurut siapa yang tahu. Orang yang menuang mengisi masukan, keluaran, dan waktu. Kamu mengisi harga dan menghitung biaya. Jangan minta karyawan produksi mengisi kolom rupiah. Itu memperlambat mereka dan membuat lembar terasa seperti pemeriksaan.

## 1.4 Contoh Terpandu: Batch Standar Pelita Jaya

> Pabrik Lilin Pelita Jaya adalah **usaha fiktif**. Angka berikut adalah **ilustrasi terpisah** dari data baku Januari 2027 di C01 bab 1.

Produk: lilin standar 100 gram, putih dengan sedikit pewarna krem. Satu batch menuang 200 batang. Hasilnya 190 batang baik dan 10 cacat.

### Langkah 1: Bahan

| Bahan | Kuantitas | Harga | Biaya (Rp) |
| --- | --- | --- | --- |
| Parafin | 20,5 kg | Rp 24.000 per kg | 492.000 |
| Sumbu | 200 buah | Rp 150 | 30.000 |
| Pewarna | 20 gram | Rp 400 per gram | 8.000 |
| Pewangi | 100 gram | Rp 120 per gram | 12.000 |
| Kemasan | 190 buah | Rp 350 | 66.500 |
| **Total bahan** | | | **608.500** |

Perhatikan dua hal. Parafin yang dipakai 20,5 kg, padahal 200 batang dikali 100 gram hanya 20 kg. Selisih 0,5 kg menempel di panci, menetes, atau terbuang saat merapikan. Kemasan hanya dihitung untuk 190 batang karena yang cacat tidak dikemas.

### Langkah 2: Tenaga kerja

| Langkah | Menit orang |
| --- | --- |
| Persiapan panci, cetakan, dan takaran | 45 |
| Menunggui pelelehan dan pencampuran | 30 |
| Menuang | 90 |
| Melepas dan merapikan | 135 |
| Mengemas | 150 |
| Membersihkan | 30 |
| **Total** | **480** |

**Menit orang** berarti menit dikali jumlah orang. Menuang 45 menit oleh dua orang dicatat 90 menit orang. Waktu pendinginan tidak dihitung kalau tidak ada orang yang menunggui.

```
Jam kerja = 480 / 60 = 8 jam
Biaya tenaga kerja = 8 x 20.000 = Rp 160.000
```

### Langkah 3: Overhead

```
Overhead variabel (gas) = 200 batang x Rp 200 = Rp 40.000
Overhead tetap dibebankan = 1 batch x Rp 72.500 = Rp 72.500
```

### Langkah 4: Total dan HPP per unit

| Unsur | Rp per batch | Rp per batang baik | Porsi |
| --- | --- | --- | --- |
| Bahan | 608.500 | 3.203 | 69% |
| Tenaga kerja | 160.000 | 842 | 18% |
| Overhead variabel | 40.000 | 211 | 5% |
| Overhead tetap | 72.500 | 382 | 8% |
| **Total** | **881.000** | **4.637** | **100%** |

```
HPP per unit = 881.000 / 190 = Rp 4.636,84
```

Pembaginya 190, bukan 200. Sepuluh batang cacat tetap menghabiskan bahan, waktu, dan gas. Biayanya ditanggung oleh batang yang bisa dijual. Kalau dibagi 200, HPP per unit tampak Rp 4.405, lebih murah Rp 232 daripada kenyataannya.

Kalau harga jual Rp 6.000 per batang (ilustrasi yang sama dengan C02 bab 1), margin kotornya:

```
Margin kotor = 6.000 - 4.636,84 = Rp 1.363 per batang (sekitar 22,7%)
```

Dari margin itu masih harus dibayar ongkos kirim, gaji administrasi dan penjualan, serta biaya periode lain.

### Membaca struktur biayanya

Bahan memegang sekitar dua pertiga biaya, dan parafin sendiri lebih dari separuh. Ini memberi arah. Upaya menghemat paling berpengaruh ada pada harga beli parafin, takaran per batang, susut, dan cacat. Menghemat 10 menit waktu kemas bernilai sekitar Rp 3.300 per batch. Menghemat 0,3 kg parafin bernilai Rp 7.200. Keduanya layak dikejar, tetapi urutannya sebaiknya mengikuti nilai dan kemudahan, bukan mengikuti apa yang paling terlihat.

## 1.5 Jam Menganggur dan Kapasitas yang Tidak Terpakai

Kalikan hasil satu batch dengan 40 batch. Tenaga kerja yang terpakai adalah 40 dikali 8 jam, yaitu 320 jam. Padahal jam produktif yang tersedia 375 jam. Ada 55 jam yang dibayar tetapi tidak muncul di lembar batch mana pun.

```
Biaya jam tidak terpakai = 55 x 20.000 = Rp 1.100.000 per bulan
```

Ke mana uang itu? Ia tetap dibayar, hanya tidak ditempelkan ke produk mana pun. Ada dua pilihan memperlakukannya:

1. **Dimasukkan ke tarif.** Upah dibagi 320 jam, tarif naik menjadi sekitar Rp 23.400, dan HPP per unit naik. Kelemahannya, saat bulan sepi HPP melonjak dan bisa mendorong kamu menaikkan harga tepat ketika pelanggan sedang berkurang.
2. **Dipisahkan sebagai biaya kapasitas menganggur** (unused capacity cost). HPP batch memakai tarif normal, lalu sisa Rp 1.100.000 dicatat tersendiri di laporan bulanan.

Untuk manajemen, pilihan kedua lebih jujur. HPP batch mencerminkan cara kerja normal, dan kapasitas kosong terlihat sebagai angka yang bisa ditindaklanjuti: mengisinya dengan pesanan, pelatihan, perawatan alat, atau dokumentasi resep. Untuk laporan keuangan resmi, perlakuan alokasi overhead mengikuti standar akuntansi yang berlaku, jadi konsultasikan dengan akuntan dan cek versi standar terbaru.

Hati-hati menafsirkan 55 jam itu. Ia bukan bukti karyawan malas. Sebagian bisa berupa waktu menunggu cetakan dingin, kekurangan bahan, atau tidak ada pesanan. Sebab-sebab itu dibedah dengan alat di bab 2.

## 1.6 Faktor yang Mengubah HPP per Batch

Satu angka HPP tidak cukup. Yang berguna adalah tahu angka itu bergerak ke mana bila kondisi berubah. Ini disebut **analisis sensitivitas** (sensitivity analysis). Ubah satu variabel, tahan yang lain.

### Harga parafin

Kalau parafin naik 10% menjadi Rp 26.400 per kg:

```
Tambahan biaya per batch = 20,5 x 2.400 = Rp 49.200
HPP per unit baru = (881.000 + 49.200) / 190 = Rp 4.896
```

Naiknya sekitar Rp 259 per batang, atau hampir seperlima dari margin kotor. Informasi ini berguna untuk menentukan masa berlaku penawaran harga. Kalau pelanggan meminta harga tetap selama enam bulan, kamu sedang menanggung risiko kenaikan bahan untuk mereka.

### Yield

**Yield** adalah bagian keluaran baik dari yang dituang. Batch standar punya yield 95%. Kalau turun menjadi 90%, batang baik tinggal 180. Kemasan berkurang 10 buah (Rp 3.500), tetapi biaya lain sudah terlanjur.

```
HPP per unit = (881.000 - 3.500) / 180 = Rp 4.875
```

Lima poin yield bernilai sekitar Rp 238 per batang, hampir sama beratnya dengan kenaikan parafin 10%. Bedanya, harga parafin sebagian besar di luar kendalimu, sedangkan yield ada di dalam pabrik. Cara menurunkan cacat dibahas di OPS2.

Sering ada keberatan: "Batang cacat kan bisa dilelehkan lagi, jadi tidak rugi." Yang kembali hanya sebagian nilai parafinnya. Waktu menuang, gas, sumbu, dan sering juga kualitas warnanya tidak kembali. Kalau kamu ingin mengkreditkan parafin yang dipakai ulang, catat beratnya, lalu kurangi biaya batch yang menghasilkan cacat atau batch yang memakai ulang. Pilih satu cara dan jangan keduanya, supaya tidak dihitung dua kali.

### Ukuran batch

Ambil batch kecil: 100 batang dituang, 95 baik. Parafin 10,5 kg karena sisa di panci tetap sekitar 0,5 kg. Persiapan dan bersih-bersih tetap 75 menit, sedangkan pekerjaan lain menjadi separuh.

| Unsur | Batch 200 | Batch 100 |
| --- | --- | --- |
| Bahan | 608.500 | 310.250 |
| Tenaga kerja | 160.000 | 92.500 |
| Overhead variabel | 40.000 | 25.000 |
| Overhead tetap | 72.500 | 72.500 |
| Total | 881.000 | 500.250 |
| Batang baik | 190 | 95 |
| HPP per unit | 4.637 | 5.266 |

Gas untuk batch kecil tidak turun separuh karena memanaskan panci butuh energi awal. Overhead tetap dibebankan per batch, sehingga batch kecil menanggung porsi yang sama. Hasilnya, batch kecil lebih mahal sekitar Rp 629 per batang.

Jangan buru-buru menyimpulkan bahwa batch besar selalu lebih baik. Batch besar berarti stok lebih banyak, uang tertahan lebih lama, dan risiko warna yang tidak laku. Pertukaran itu dibahas di OPS3, terutama soal ukuran pesanan dan persediaan.

### Warna

Lilin merah tua butuh pewarna 60 gram, bukan 20 gram, dan pembersihan panci sesudahnya lebih lama 30 menit orang.

```
Tambahan pewarna = 40 gram x 400 = Rp 16.000
Tambahan tenaga kerja = 0,5 jam x 20.000 = Rp 10.000
Biaya batch merah = 881.000 + 16.000 + 10.000 = Rp 907.000
HPP per unit = 907.000 / 190 = Rp 4.774
```

Selisih Rp 137 per batang mungkin tampak kecil. Untuk pesanan 10.000 batang, selisihnya Rp 1.370.000. Kalau daftar hargamu menyamakan semua warna, lilin putih sedang mensubsidi lilin merah. Itu boleh saja sebagai keputusan sadar, tetapi jangan terjadi tanpa diketahui.

### Tabel sensitivitas ringkas

| Perubahan | HPP per unit (Rp) | Selisih dari dasar |
| --- | --- | --- |
| Dasar | 4.637 | 0 |
| Parafin naik 10% | 4.896 | +259 |
| Yield 90% | 4.875 | +238 |
| Batch 100 batang | 5.266 | +629 |
| Warna merah tua | 4.774 | +137 |

Di spreadsheet, letakkan semua asumsi di satu blok sel dan buat rumus lembar batch merujuk ke sana. Jangan mengetik angka langsung di dalam rumus. PRE3 membahas cara menyusun model seperti ini.

## 1.7 Dari Batch ke HPP Periode

Lembar batch menghitung biaya barang yang dibuat. Laporan laba rugi membutuhkan biaya barang yang **terjual**. Keduanya berbeda selama ada persediaan.

Misalkan dalam satu bulan Pelita Jaya membuat 40 batch standar tanpa stok awal. Hasilnya 7.600 batang baik. Terjual 7.000 batang.

```
Biaya produksi dibebankan = 40 x 881.000 = Rp 35.240.000
HPP periode = 7.000 x 4.636,84 = Rp 32.457.895
Persediaan akhir = 600 x 4.636,84 = Rp 2.782.105
```

Selisih 600 batang tidak hilang. Nilainya ada di neraca sebagai persediaan barang jadi. Selain itu, masih ada biaya jam tidak terpakai Rp 1.100.000 yang kita pisahkan dan menjadi beban bulan itu.

Kalau ada persediaan awal dengan HPP berbeda, pilih metode aliran biaya, misalnya **FIFO** (first in, first out: yang masuk dulu dianggap keluar dulu) atau rata-rata tertimbang, lalu terapkan secara konsisten.

### Rekonsiliasi bulanan

Lembar batch adalah hitungan dari bawah. Nota dan buku kas adalah hitungan dari atas. Setiap akhir bulan, cocokkan keduanya.

| Pemeriksaan | Dari lembar batch | Dari pembelian dan stok |
| --- | --- | --- |
| Parafin terpakai | Jumlah kg semua batch | Stok awal + pembelian - stok akhir |
| Sumbu terpakai | Jumlah batang dituang | Stok awal + pembelian - stok akhir |
| Jam kerja | Jumlah jam semua batch | Jam hadir dikurangi istirahat |
| Batang baik | Jumlah semua batch | Terjual + perubahan stok barang jadi |

Misalkan lembar batch mencatat parafin 820 kg, tetapi hitungan stok menunjukkan 870 kg. Selisih 50 kg bernilai Rp 1.200.000. Kemungkinannya: ada batch yang tidak dicatat, timbangan tidak akurat, sisa leleh ulang tidak tercatat, tumpahan, atau kehilangan. Jangan mulai dari dugaan terburuk. Periksa dulu cara ukurnya.

## 1.8 Biaya Penuh dan Biaya Tambahan

HPP per unit di 1.4 adalah **biaya penuh** produksi (full cost atau absorption cost): semua biaya produksi, termasuk porsi overhead tetap. Angka ini tepat untuk menilai apakah harga jangka panjang cukup menutup seluruh pabrik.

Untuk keputusan satu kali, angka yang relevan sering berbeda: **biaya tambahan** (incremental cost), yaitu biaya yang benar-benar bertambah kalau keputusan itu diambil. Kalau karyawan digaji bulanan dan punya waktu kosong, tenaga mereka tidak menambah biaya untuk pesanan tambahan. Sewa dan penyusutan juga tidak bertambah. Yang bertambah adalah bahan, gas, kemasan, dan ongkos kirim. Konsep ini sudah dibahas di C02 bab 1.

Aturan praktisnya:

- Biaya tambahan adalah **batas bawah** untuk keputusan jangka pendek saat kapasitas longgar.
- Biaya penuh ditambah biaya periode dan laba yang diinginkan adalah **patokan** untuk harga normal.
- Kalau kapasitas penuh, biaya tambahan harus memasukkan lembur atau margin pesanan lain yang tergeser.

Bahaya terbesar ada pada kebiasaan memakai batas bawah sebagai harga normal. Setiap pesanan tampak menguntungkan, tetapi di akhir bulan uang tidak cukup untuk sewa dan gaji.

## 1.9 Studi Kasus: Tawaran Warna Khusus

> Fiktif, angka ilustrasi terpisah.

Sebuah hotel menawarkan pesanan 950 batang lilin merah tua untuk bulan depan dengan harga Rp 4.800 per batang, diantar ke lokasi (ongkos kirim Rp 400 per batang). Pak Hasan berkata, "Ambil saja. HPP merah 4.774, dijual 4.800, masih untung." Dina ragu.

### Pandangan biaya penuh

Pesanan itu setara lima batch merah (5 x 190 = 950 batang baik).

```
Pendapatan = 950 x 4.800 = Rp 4.560.000
Biaya produksi penuh = 5 x 907.000 = Rp 4.535.000
Ongkos kirim = 950 x 400 = Rp 380.000
Hasil = 4.560.000 - 4.535.000 - 380.000 = rugi Rp 355.000
```

Pak Hasan lupa ongkos kirim. Dalam pandangan biaya penuh, pesanan ini rugi.

### Pandangan biaya tambahan

Dina memeriksa jadwal. Bulan depan masih ada sekitar 55 jam kerja kosong. Lima batch merah butuh 5 x 8,5 = 42,5 jam. Cetakan dan panci juga cukup. Maka upah dan overhead tetap tidak bertambah.

```
Bahan per batch merah = 608.500 + 16.000 = Rp 624.500
Gas per batch = Rp 40.000
Biaya tambahan produksi = 5 x 664.500 = Rp 3.322.500
Ongkos kirim = Rp 380.000
Total biaya tambahan = Rp 3.702.500
Kontribusi = 4.560.000 - 3.702.500 = Rp 857.500
```

Pesanan menambah laba Rp 857.500 dibanding membiarkan kapasitas kosong.

### Keputusan

Kedua hitungan benar untuk pertanyaan yang berbeda. Dina merekomendasikan menerima dengan tiga syarat:

1. Harga berlaku hanya untuk pesanan ini, tertulis jelas, dengan masa berlaku.
2. Jadwal pengiriman tidak menggeser pelanggan tetap.
3. Untuk pesanan ulang, harga dinegosiasikan menuju biaya penuh ditambah ongkos kirim dan margin.

Syarat ketiga berangkat dari angka: biaya penuh plus kirim sekitar Rp 5.174 per batang, belum termasuk laba. Pertimbangkan juga risiko warna merah tua: apakah resepnya sudah teruji konsisten? Kalau satu batch ditolak, sebagian besar kontribusi hilang.

### Pertanyaan diskusi

1. Apa yang berubah kalau jam kosong hanya 20 jam dan sisanya harus lembur dengan tarif 1,5 kali?
2. Bagaimana menjelaskan kepada Pak Hasan bahwa "HPP 4.774" bukan satu-satunya angka, tanpa membuatnya merasa disalahkan?

## 1.10 Membangun Kebiasaan Pencatatan Batch

Sistem biaya yang terlalu rinci akan mati dalam dua minggu. Mulai dari yang kecil.

1. Minggu pertama: catat hanya nomor batch, warna, kg parafin, batang dituang, dan batang baik.
2. Minggu kedua: tambahkan jam mulai dan selesai serta jumlah orang.
3. Minggu ketiga: tambahkan pewarna dan pewangi dalam gram dengan timbangan digital kecil.
4. Minggu keempat: hitung biaya beberapa batch dan tunjukkan hasilnya kepada tim.

Sebelum mencatat, periksa alat ukurnya. Timbangan yang tidak dinolkan dengan wadah akan memberi angka rapi yang salah.

Jelaskan tujuannya: mencari tahu biaya dan mencegah pekerjaan sia-sia, bukan mengawasi orang. Kalau batch dengan banyak cacat membuat karyawan ditegur, lembar berikutnya akan menunjukkan nol cacat, dan kamu kehilangan data.

Untuk Studio Kanvas (fiktif), logika yang sama berlaku dengan "batch" berupa proyek atau sprint: bahan langsungnya biaya layanan komputasi atau lisensi untuk proyek itu, tenaga kerjanya jam tim, dan overheadnya alat bersama. Harga layanan AI dan cloud cepat berubah, jadi cek yang terbaru sebelum memasukkannya ke perhitungan.

## 1.11 Contoh Terpandu Kedua: Satu Hari dengan Tiga Batch

Lembar per batch menjadi lebih berguna ketika dibaca berurutan. Berikut satu hari di Pelita Jaya (angka ilustrasi terpisah). Semua batch menuang 200 batang, memakai harga dan tarif yang sama seperti di 1.4.

| Batch | Warna | Batang baik | Parafin (kg) | Menit orang | Catatan |
| --- | --- | --- | --- | --- | --- |
| 1 | Krem | 190 | 20,5 | 480 | Lancar |
| 2 | Merah | 184 | 20,9 | 540 | Cetakan lengket di akhir |
| 3 | Krem | 170 | 21,4 | 510 | Panci terlalu panas |

Untuk batch 2 dan 3, pewarna, pewangi, sumbu, dan gas dicatat seperti berikut: batch 2 memakai pewarna 60 gram, batch 3 memakai gas Rp 48.000. Pewangi tetap 100 gram.

### Menghitung batch 2

```
Parafin        20,9 x 24.000 = 501.600
Sumbu          200 x 150     =  30.000
Pewarna        60 x 400      =  24.000
Pewangi        100 x 120     =  12.000
Kemasan        184 x 350     =  64.400
Gas                          =  40.000
Tenaga kerja   9 jam x 20.000 = 180.000
Overhead tetap               =  72.500
Total                        = 924.500
HPP per unit   = 924.500 / 184 = 5.024
```

### Menghitung batch 3

```
Parafin        21,4 x 24.000 = 513.600
Sumbu                        =  30.000
Pewarna        20 x 400      =   8.000
Pewangi                      =  12.000
Kemasan        170 x 350     =  59.500
Gas                          =  48.000
Tenaga kerja   8,5 jam       = 170.000
Overhead tetap               =  72.500
Total                        = 913.600
HPP per unit   = 913.600 / 170 = 5.374
```

### Membaca hari itu

| Batch | Total biaya (Rp) | HPP per unit (Rp) | Selisih dari batch standar |
| --- | --- | --- | --- |
| 1 | 881.000 | 4.637 | 0 |
| 2 | 924.500 | 5.024 | +387 |
| 3 | 913.600 | 5.374 | +737 |

Total ketiganya Rp 2.719.100 untuk 544 batang baik, atau sekitar Rp 4.998 per batang. Kalau semua batch mencapai 190 batang dengan biaya standar (krem, merah, krem), totalnya Rp 2.669.000 untuk 570 batang.

Ada dua cara melihat kerugiannya. Pertama, biaya yang lebih besar Rp 50.100. Kedua, dan lebih besar, 26 batang yang tidak jadi. Pada harga Rp 6.000, batang yang hilang itu bernilai Rp 156.000 penjualan, seandainya memang ada pembelinya.

Batch 3 paling mahal walaupun resepnya paling sederhana. Catatan "panci terlalu panas" memberi petunjuk: gas naik, parafin yang terpakai lebih banyak, dan yield turun. Ini belum bukti sebab-akibat. Yang bisa dilakukan besok: ukur suhu dengan termometer pada setiap batch dan catat angkanya. Setelah beberapa minggu, kamu bisa melihat apakah cacat memang naik ketika suhu tinggi. Cara menguji dugaan seperti ini dibahas di OPS2.

### Memisahkan efek harga, pemakaian, dan yield

Kalau biaya bulan ini berbeda dari bulan lalu, jangan berhenti di "biaya naik". Pecah menjadi tiga pertanyaan:

- **Harga**: apakah harga beli per kg atau per buah berubah? Itu urusan supplier dan pasar.
- **Pemakaian**: apakah bahan per batang yang dituang berubah? Itu urusan takaran dan penanganan.
- **Yield**: apakah bagian batang baik berubah? Itu urusan mutu proses.

Untuk batch 3 dibanding batch 1: harga tidak berubah. Pemakaian parafin naik 0,9 kg, bernilai Rp 21.600. Yield turun dari 95% ke 85%. Analisis varians yang lebih lengkap ada di C02 bab 5. Di lantai produksi, tiga pertanyaan ini sudah cukup untuk menentukan siapa yang perlu diajak bicara.

## 1.12 Dari HPP ke Daftar Harga

Lembar batch belum menentukan harga. Harga ditentukan oleh nilai bagi pelanggan, pesaing, dan strategi, yang dibahas di C06. Tetapi lembar batch memberi lantai yang jujur.

Contoh cara menyusun patokan untuk produk standar (angka ilustrasi terpisah):

```
HPP per unit                         = 4.637
Biaya penjualan dan administrasi per unit = 600
Ongkos kirim per unit                = 400
Biaya penuh per unit                 = 5.637
```

Angka Rp 600 didapat dari, misalnya, Rp 4.560.000 biaya penjualan dan administrasi sebulan dibagi 7.600 batang. Seperti semua biaya tetap, ia bergantung pada volume.

Dengan harga Rp 6.000, sisanya Rp 363 per batang atau sekitar 6%. Tipis. Kalau yield turun ke 90% (tambahan Rp 238), sisanya tinggal Rp 125. Kalau parafin juga naik 10%, produk ini rugi. Kesimpulan seperti ini tidak terlihat dari rekening bank di bulan yang ramai.

Tiga kebiasaan membuat daftar harga tetap sehat:

1. Tulis asumsi di bawah daftar harga internal: harga parafin, yield, dan volume.
2. Tetapkan pemicu tinjauan, misalnya harga parafin bergerak lebih dari 5% atau yield dua minggu berturut-turut di bawah 92%.
3. Beri masa berlaku pada penawaran kepada pelanggan.

Untuk pajak atas penjualan dan cara mencantumkannya di harga, cek aturan terbaru, karena tarif dan ambang batas bisa berubah.

## 1.13 Siapa Mengerjakan Apa

Kamu terbiasa mendelegasikan, dan itu berguna di sini asalkan pembagiannya jelas.

| Tugas | Penanggung jawab | Frekuensi |
| --- | --- | --- |
| Mengisi masukan, keluaran, dan waktu | Orang di stasiun tuang | Setiap batch |
| Memeriksa kelengkapan lembar | Satu karyawan yang ditunjuk | Setiap sore |
| Memperbarui harga bahan | Orang yang membeli bahan | Setiap ada nota baru |
| Menghitung biaya dan membandingkan | Kamu | Mingguan |
| Mencocokkan dengan stok fisik | Kamu bersama satu karyawan | Bulanan |
| Menyetujui perubahan takaran | Ayahmu, lalu dicatat sebagai versi resep baru | Saat perlu |

Baris terakhir penting. Lembar biaya bisa menggoda kamu untuk mengurangi takaran pewangi atau memakai parafin lebih murah. Perubahan seperti itu memengaruhi produk, sehingga harus diuji dan disetujui, bukan diputuskan dari spreadsheet. Penghematan yang membuat pelanggan tetap pergi adalah kerugian yang tidak tampak di lembar mana pun.

## 1.14 Pertanyaan yang Sering Muncul

### Parafin di gudang dibeli dengan harga berbeda-beda. Pakai yang mana?

Untuk lembar batch bulanan, rata-rata tertimbang cukup praktis. Misalkan sisa stok 40 kg dibeli Rp 23.000 dan kiriman baru 60 kg dibeli Rp 25.000 (angka ilustrasi terpisah). Rata-ratanya:

```
(40 x 23.000 + 60 x 25.000) / 100 = Rp 24.200 per kg
```

Untuk penawaran harga kepada pelanggan, pakai harga yang akan kamu bayar saat membeli pengganti, yaitu yang terbaru, dan cek dulu ke supplier.

### Apakah waktu ayah saya mengawasi perlu dihitung?

Perlu. Tentukan upah wajar untuk pekerjaan yang benar-benar ia lakukan. Kalau ia mengawasi banyak batch sekaligus, masukkan ke overhead. Kalau ia sendiri yang mencampur warna, catat menitnya di batch. Pertanyaan pengujinya: kalau pekerjaan ini harus diisi orang lain, berapa biayanya?

### Bagaimana dengan cetakan yang rusak atau aus?

Cetakan yang dipakai bertahun-tahun masuk peralatan dan disusutkan, sehingga biayanya muncul lewat overhead. Cetakan murah yang cepat rusak bisa langsung diperlakukan sebagai biaya perlengkapan dalam overhead. Pilih satu perlakuan dan konsisten.

### Bagaimana kalau satu panci dipakai untuk dua ukuran sekaligus?

Bahan dibagi menurut berat yang dituang ke tiap ukuran. Sumbu dan kemasan dicatat langsung per ukuran. Waktu tuang dan lepas dicatat terpisah kalau bisa; kalau tidak, bagi menurut jumlah batang. Waktu persiapan bisa dibagi menurut berat. Tulis aturan pembagiannya, karena cara bagi yang berubah-ubah membuat perbandingan antarbulan tidak berarti.

### Seberapa teliti angkanya harus?

Cukup teliti untuk keputusan yang akan diambil. Parafin perlu ditimbang, karena porsinya besar. Kain lap tidak perlu dihitung per batch. Uji sederhananya: kalau angka ini meleset 20%, apakah HPP per unit berubah lebih dari Rp 50? Kalau tidak, perkiraan sudah cukup.

### Apakah perlu software?

Belum. Satu spreadsheet dengan tiga lembar (harga bahan, data batch, ringkasan) sudah memadai untuk skala ini. Satu baris per batch, satu kolom per data, tanpa sel digabung. Bentuk yang rapi ini juga memudahkan kalau kelak dipindahkan ke sistem yang lebih lengkap, yang dibahas di bab 6.

## 1.15 Membicarakan Angka Biaya dengan Ayahmu

Lembar biaya menyentuh hal yang sensitif: cara seseorang menjalankan usaha selama bertahun-tahun. Kalau hasil pertamamu menunjukkan satu produk rugi, menyampaikannya sebagai vonis hampir pasti ditolak, dan bisa jadi penolakan itu beralasan karena datamu baru tiga batch.

Urutan yang lebih aman: tunjukkan dulu cara menghitungnya, minta beliau mengoreksi asumsi, baru bicarakan kesimpulan. Pertanyaan seperti "Takaran pewarna merah yang saya catat ini sudah benar?" atau "Menurut Ayah, apa yang belum masuk hitungan?" membuat beliau ikut memiliki angkanya. Sering kali beliau tahu biaya yang tidak kamu lihat, misalnya pesanan yang selalu minta diganti, atau pelanggan yang kecil tetapi membayar tunai dan tepat waktu.

Sampaikan juga tingkat keyakinan. "Dari tiga batch, biaya merah sekitar lima ribu kurang sedikit, tetapi pewarnanya masih perkiraan" lebih jujur dan lebih mudah diterima daripada angka sampai dua desimal. Ketelitian tampilan tidak sama dengan ketelitian data.

## Kesalahan Umum

- **Membagi dengan batang dituang, bukan batang baik.** Biaya cacat jadi tersembunyi.
- **Memakai upah per jam dibayar.** Waktu tidak produktif hilang dari perhitungan.
- **Memasukkan ongkos kirim dan gaji penjualan ke persediaan.** Itu biaya periode.
- **Melupakan biaya periode saat menetapkan harga.** Tidak masuk HPP bukan berarti tidak perlu ditutup.
- **Menganggap satu HPP berlaku untuk semua warna dan ukuran.** Hitung setidaknya produk bervolume besar dan produk yang paling berbeda.
- **Tidak memberi upah wajar pada anggota keluarga yang ikut produksi.** HPP tampak murah karena tenaga gratis.
- **Menyamakan biaya tambahan dengan harga layak.** Itu batas bawah dalam kondisi tertentu.
- **Tidak pernah mencocokkan lembar batch dengan stok fisik.** Kesalahan menumpuk tanpa terlihat.

## Rangkuman

Batch adalah objek biaya yang wajar di pabrik lilin karena masukan, keluaran, dan waktunya bisa diukur. Biaya produksi terdiri dari bahan langsung, tenaga kerja langsung, dan overhead. HPP per unit dihitung dengan membagi biaya batch dengan batang baik. Tarif tenaga kerja memakai jam produktif, dan overhead tetap dibagikan memakai volume normal. Kapasitas yang tidak terpakai sebaiknya ditampilkan terpisah. HPP berubah oleh harga bahan, yield, ukuran batch, dan warna, sehingga tabel sensitivitas lebih berguna daripada satu angka. Untuk keputusan satu kali saat kapasitas longgar, lihat biaya tambahan. Untuk harga jangka panjang, lihat biaya penuh ditambah biaya periode dan laba. Cocokkan lembar batch dengan stok dan nota setiap bulan.

## Glosarium

- **Batch**: sekumpulan produk yang diproses bersama dalam satu urutan.
- **Lembar biaya batch** (batch cost sheet): catatan masukan, keluaran, waktu, dan biaya satu batch.
- **Bahan langsung** (direct materials): bahan yang menjadi bagian produk dan bisa dilacak.
- **Tenaga kerja langsung** (direct labor): waktu kerja yang bisa dilacak ke produk.
- **Overhead pabrik** (manufacturing overhead): biaya produksi selain bahan dan tenaga kerja langsung.
- **Tarif overhead**: overhead yang dianggarkan dibagi volume normal pemicunya.
- **Volume normal**: tingkat produksi yang wajar dalam kondisi biasa.
- **HPP per unit**: biaya produksi per unit baik.
- **HPP periode** (COGS): biaya barang yang terjual dalam satu periode.
- **Yield**: keluaran baik dibagi masukan.
- **Biaya tambahan** (incremental cost): biaya yang bertambah karena suatu keputusan.
- **Traceability**: kemampuan menelusuri produk ke batch asalnya.

## Soal Latihan

Kerjakan sebelum membuka kunci. Semua angka ilustrasi terpisah.

### Bagian A: Konsep

**A1.** Mengapa HPP per unit dibagi dengan batang baik, bukan batang dituang?

**A2.** Sebutkan dua biaya yang tidak masuk HPP per unit tetapi harus ditutup harga jual. Mengapa dipisahkan?

**A3.** Apa bedanya tarif upah per jam dibayar dan per jam produktif? Apa akibatnya jika salah pilih?

**A4.** Kapan biaya tambahan boleh menjadi dasar menerima pesanan, dan apa risikonya?

### Bagian B: Hitungan

Data batch B: 300 batang dituang, 282 baik. Parafin 30,6 kg pada Rp 24.000. Sumbu 300 pada Rp 150. Pewarna dan pewangi total Rp 30.000. Kemasan 282 pada Rp 350. Gas Rp 55.000. Tenaga kerja 11 jam pada Rp 20.000. Overhead tetap Rp 72.500.

**B1.** Hitung total biaya batch dan HPP per unit.

**B2.** Parafin naik menjadi Rp 27.000 per kg. Hitung HPP per unit baru.

**B3.** Dengan harga parafin Rp 24.000, hanya 270 batang yang baik. Hitung HPP per unit, dengan kemasan hanya untuk batang baik.

**B4.** Volume normal ternyata 25 batch per bulan, bukan 40, dengan overhead tetap Rp 2.900.000. Hitung HPP per unit batch B (282 baik).

**B5.** Stok awal 400 batang dengan HPP Rp 4.500. Diproduksi dua batch B (kondisi B1). Terjual 700 batang. Dengan FIFO, hitung HPP periode dan persediaan akhir.

### Bagian C: Kasus

**C1.** Seorang pelanggan tetap meminta 190 batang warna khusus, satu batch, dengan biaya bahan dan gas Rp 700.000, tenaga kerja 10 jam pada Rp 20.000, overhead tetap Rp 72.500, tanpa ongkos kirim. Harga yang ditawarkan Rp 4.600 per batang. Jam kosong bulan itu cukup. Hitung kontribusi dari sudut biaya tambahan dan hasil dari sudut biaya penuh. Apa rekomendasimu?

**C2.** Lembar batch bulan ini mencatat parafin 760 kg. Stok awal 120 kg, pembelian 800 kg, stok akhir 100 kg. Harga Rp 24.000 per kg. Berapa selisihnya dalam kg dan rupiah? Susun urutan pemeriksaanmu dan cara menyampaikannya kepada tim.

## Tugas Lapangan: Lembar Biaya Tiga Batch

Lakukan dalam dua minggu, setelah berbicara dengan ayahmu tentang tujuannya.

1. Pilih produk bervolume terbesar. Catat tiga batch dengan lembar di 1.3.
2. Kumpulkan harga bahan dari nota terakhir. Tandai sumber tiap angka: nota, timbang, atau perkiraan.
3. Hitung HPP per unit tiap batch dan jelaskan perbedaannya.
4. Buat tabel sensitivitas untuk harga bahan utama dan yield.
5. Tulis satu halaman: angka apa yang paling tidak pasti, apa satu keputusan yang bisa berubah karena hasil ini, dan bagaimana kamu akan memperbaiki pencatatannya.

Kirim lembar dan refleksimu kepada Claude sebagai dosen. Angka usaha keluarga sensitif, jadi boleh disamarkan.

## Bacaan Lanjutan

- Srikant M. Datar dan Madhav V. Rajan, *Horngren's Cost Accounting: A Managerial Emphasis*. Bagian job costing, process costing, dan alokasi overhead.
- Ray H. Garrison, Eric W. Noreen, dan Peter C. Brewer, *Managerial Accounting*. Penjelasan yang ramah pemula.

Di bab berikutnya kamu akan melihat mengapa ada jam yang hilang dan batang yang tidak jadi, lewat produktivitas dan OEE.
