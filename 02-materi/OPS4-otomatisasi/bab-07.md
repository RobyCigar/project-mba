# Bab 7. Make or Buy dan Maklon

> OPS4 Otomatisasi, Biaya Pabrik, dan Skala Produksi. Bab tentang memutuskan apa yang dikerjakan sendiri, apa yang diserahkan ke pihak lain, dan kapan pabrikmu yang justru menjadi pihak lain itu.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan keputusan make or buy, outsourcing, dan maklon, baik sebagai pemberi order maupun penerima order.
2. Memilah biaya yang relevan dari biaya yang tidak berubah oleh keputusan, termasuk biaya peluang.
3. Menghitung titik impas antara membuat sendiri dan membeli dari luar.
4. Menghitung total cost of ownership dari pasokan luar, bukan hanya harga per unit.
5. Menilai order maklon: kontribusi, kapasitas yang tergusur, modal kerja yang terkunci, dan risiko margin.
6. Menyusun poin-poin yang harus ada dalam kesepakatan maklon dan cara mengujinya lewat uji coba kecil.

Kalau di akhir bab kamu bisa menjawab "order maklon ini menambah berapa rupiah per bulan, mengunci berapa uang, dan apa yang terjadi kalau asumsinya meleset", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Alokasikan satu sampai dua minggu. Baca 7.1 sampai 7.4 sambil menghitung ulang setiap contoh di kertas atau spreadsheet. Bagian 7.5 sampai 7.8 membahas maklon, yang paling relevan untuk pabrik kecil, jadi jangan dilompati. Dasar biaya relevan sudah pernah kamu temui di C02, dan make or buy dari sisi pengadaan ada di C07. Bab ini menyatukannya dengan sudut pandang pemilik pabrik: keputusan yang menyangkut kapasitas, uang, resep, dan hubungan.

## 7.1 Pertanyaan yang Selalu Ada di Pabrik Kecil

Setiap pabrik, sadar atau tidak, sudah membuat keputusan make or buy. Pabrik lilin yang membeli sumbu jadi sudah memutuskan untuk tidak memintal sumbu sendiri. Pabrik yang mengantar pesanan dengan motor sendiri sudah memutuskan untuk tidak memakai ekspedisi. Banyak keputusan ini dibuat bertahun-tahun lalu, karena alasan yang mungkin sudah tidak berlaku.

**Make or buy** adalah keputusan apakah suatu komponen, proses, atau jasa dikerjakan sendiri atau didapat dari pihak luar. **Outsourcing** (alih daya) adalah menyerahkan pekerjaan yang sebelumnya atau bisa saja dikerjakan sendiri kepada pihak luar. **Maklon** adalah istilah yang lazim di Indonesia untuk pengerjaan produksi oleh satu pihak atas pesanan pihak lain, dengan merek dan spesifikasi milik pemesan. Padanan Inggrisnya yang dekat adalah *contract manufacturing* atau *toll manufacturing*.

Posisimu dalam maklon bisa dua macam:

| Posisi | Yang terjadi | Pertanyaan utamamu |
|---|---|---|
| Kamu pemberi order | Pihak lain memproduksi sebagian atau seluruh produkmu | Apakah lebih murah, cukup bermutu, dan aman bagi resep serta pelanggan? |
| Kamu penerima order | Pabrikmu memproduksi untuk merek orang lain | Apakah menambah laba setelah kapasitas, modal kerja, dan risiko diperhitungkan? |

### Contoh pekerjaan yang bisa dipertimbangkan

Untuk pabrik lilin, daftarnya lebih panjang daripada dugaan awal: memasang sumbu ke tatakan logam, memotong sumbu, menempel label, mengemas dalam kotak, membuat cetakan silikon, mencampur konsentrat warna, pengiriman, pembukuan, desain kemasan, dan pemasaran. Masing-masing punya jawaban sendiri. Tidak ada aturan bahwa semuanya harus dibuat sendiri atau semuanya harus diserahkan.

### Dua keputusan yang berbeda bobotnya

Menyerahkan pencetakan stiker ke percetakan itu ringan. Kalau hasilnya jelek, kamu ganti percetakan minggu depan. Menyerahkan pencampuran warna dan wewangian ke pihak lain itu berat, karena yang ikut keluar adalah pengetahuan resep yang barangkali menjadi alasan pelanggan membeli darimu. Sebelum menghitung, tanyakan dulu: kalau keputusan ini ternyata salah, seberapa mudah dibatalkan?

## 7.2 Kerangka Strategis Sebelum Menghitung

Angka penting, tetapi angka tidak bisa menjawab apakah sebuah pekerjaan adalah bagian dari keunggulanmu. Jawab dulu tiga pertanyaan.

1. Apakah pekerjaan ini membedakan produkmu di mata pelanggan? Kalau pelanggan membeli karena warna yang konsisten dan aroma yang khas, pencampuran adalah inti usaha.
2. Apakah pasar pemasok cukup sehat? Kalau hanya ada satu pihak yang sanggup mengerjakan, kamu akan lemah saat negosiasi.
3. Apakah kamu sanggup mengerjakannya dengan baik secara konsisten? Menganggap "kami bisa" tidak sama dengan "kami bisa dengan tingkat cacat dan biaya yang kompetitif".

Gabungan dua pertanyaan pertama bisa diringkas menjadi matriks sederhana.

| Pekerjaan | Pemasok banyak | Pemasok sedikit |
|---|---|---|
| Pembeda bagi pelanggan | Kerjakan sendiri; cadangan luar boleh | Kerjakan sendiri dan jaga pengetahuannya |
| Bukan pembeda | Beli, pilih yang paling baik nilainya | Beli dengan kemitraan dan pemasok cadangan, atau pelajari membuatnya |

Matriks ini alat berpikir, bukan hukum. Gunakan untuk menyaring, lalu hitung pilihan yang lolos.

### Kompetensi inti tidak sama dengan yang paling lama dikerjakan

Di usaha keluarga, sering ada pekerjaan yang dipertahankan karena "dari dulu begitu". Memotong sumbu satu per satu dengan gunting bisa terasa sebagai bagian dari keterampilan pabrik, padahal pelanggan tidak peduli siapa yang memotongnya. Sebaliknya, cara ayahmu menilai suhu tuang dari tampilan lilin cair mungkin terlihat sepele, tetapi sangat menentukan mutu. Peta keterampilan dari OPS1 membantumu membedakan keduanya.

## 7.3 Biaya Relevan: Hanya yang Berubah Karena Keputusan

Kesalahan paling mahal dalam make or buy adalah membandingkan harga beli dengan HPP penuh. HPP penuh berisi alokasi sewa, gaji tetap, dan penyusutan yang tetap dibayar walaupun pekerjaannya dipindahkan ke luar. **Biaya relevan** adalah biaya yang berbeda antara satu pilihan dan pilihan lain, dan terjadi di masa depan.

Ada tiga istilah yang perlu kamu pegang:

- **Biaya terhindarkan** (avoidable cost): hilang kalau pekerjaan dipindahkan ke luar, misalnya bahan, upah lembur, sewa alat khusus.
- **Biaya tidak terhindarkan** (unavoidable cost): tetap ada, misalnya sewa bangunan atau gaji karyawan tetap yang tidak akan dikurangi.
- **Biaya peluang** (opportunity cost): manfaat terbaik yang dikorbankan karena sumber daya dipakai untuk pilihan ini.

### Contoh: sumbu dengan tatakan

Pelita Jaya memasang sumbu ke tatakan logam sendiri. Dina mendapat tawaran sumbu yang sudah terpasang. Data berikut adalah angka ilustrasi terpisah, untuk 10.000 sumbu per bulan.

| Komponen | Per unit (Rp) | Keterangan |
|---|---|---|
| Bahan sumbu dan tatakan | 90 | terhindarkan |
| Tenaga kerja variabel | 60 | upah borongan per unit, terhindarkan |
| Listrik dan bahan pembantu | 10 | terhindarkan |
| Sewa dan perawatan alat pemasang | 40 | total Rp 400.000 per bulan, terhindarkan |
| Alokasi overhead pabrik | 50 | tidak terhindarkan |
| **HPP penuh per unit** | **250** | |

Harga beli sumbu siap pakai adalah Rp 210 per unit. Sekilas membeli lebih hemat Rp 40 per unit. Kesimpulan itu keliru.

```
Biaya relevan membuat  = 10.000 x (90 + 60 + 10) + 400.000 = Rp 2.000.000
Biaya relevan membeli  = 10.000 x 210                      = Rp 2.100.000
```

Membuat sendiri lebih murah Rp 100.000 per bulan. Alokasi overhead Rp 500.000 tetap dibayar apa pun pilihannya, jadi tidak boleh ikut memutuskan.

### Titik impas volume

Karena membuat sendiri punya biaya tetap khusus, keunggulannya bergantung pada volume.

```
Selisih biaya variabel   = 210 - 160 = Rp 50 per unit
Titik impas              = 400.000 / 50 = 8.000 unit per bulan
```

Di atas 8.000 unit, membuat sendiri lebih murah. Di bawahnya, membeli lebih murah. Kalau penjualanmu musiman, bisa jadi jawabannya berbeda antara bulan ramai dan bulan sepi. Jangan memutuskan berdasarkan satu bulan terbaik.

### Biaya peluang membalik jawaban

Sekarang tambahkan satu fakta. Waktu orang yang dipakai memasang sumbu sebenarnya bisa dipakai menyelesaikan tambahan lilin yang sudah ada pembelinya, dengan **margin kontribusi** (harga dikurangi biaya variabel) total Rp 900.000 per bulan. Margin itu hilang kalau kamu tetap memasang sumbu sendiri.

```
Membuat: 2.000.000 + 900.000 (biaya peluang) = Rp 2.900.000
Membeli:                                       Rp 2.100.000
```

Sekarang membeli lebih baik Rp 800.000 per bulan. Perhatikan syaratnya: biaya peluang hanya nyata kalau waktu yang bebas benar-benar dipakai menghasilkan. Kalau karyawan akhirnya duduk menunggu, biaya peluangnya nol dan jawaban kembali ke membuat sendiri. Saat menulis analisis, tuliskan rencana konkretnya: siapa mengerjakan apa pada jam yang bebas.

### Biaya tetap yang bertahap

Ada biaya yang disebut tetap tetapi berubah secara bertangga. Satu orang pengemas cukup sampai jumlah tertentu, lalu perlu orang kedua. Saat menghitung, periksa apakah pilihanmu melewati anak tangga itu. Menyerahkan pengemasan ke luar yang membuatmu tidak perlu merekrut orang kedua adalah penghematan yang nyata. Menyerahkannya sementara orang pertama tetap digaji penuh dan tidak punya pekerjaan lain bukan penghematan.

### Mengumpulkan angka yang benar

Analisis di atas hanya sebaik datanya. Di pabrik kecil, angka biaya per pekerjaan jarang tersedia, jadi kamu perlu mengumpulkannya sendiri. Cara sederhananya:

1. Catat bahan yang keluar untuk pekerjaan itu selama satu atau dua minggu, termasuk yang terbuang.
2. Ukur waktu dengan stopwatch untuk beberapa batch, pada jam yang berbeda dan oleh orang yang berbeda.
3. Pisahkan biaya yang benar-benar berhenti kalau pekerjaan dipindahkan. Tanyakan satu per satu: kalau besok kita berhenti mengerjakannya, tagihan mana yang hilang?
4. Tanyakan kepada orang yang mengerjakan apa yang akan mereka lakukan dengan waktu yang bebas, lalu periksa apakah pekerjaan itu memang ada pembelinya.
5. Minta penawaran tertulis, lengkap dengan minimum order, lead time, termin bayar, dan aturan penggantian cacat.

Pastikan juga minimum order dari pemasok masuk akal. Harga Rp 210 per unit tidak berarti apa-apa kalau minimum pembeliannya 100.000 unit sementara kamu memakai 10.000 sebulan. Itu sepuluh bulan stok, uang tertanam, dan risiko sumbu lembap atau rusak.

### Cara menyajikan kepada ayahmu

Angka yang benar tetap bisa ditolak kalau disajikan sebagai vonis. Sampaikan sebagai pertanyaan bersama: "Menurut Bapak, kalau waktu memasang sumbu dipakai untuk menuang, apa yang bisa salah?" Orang yang puluhan tahun di pabrik sering tahu risiko yang tidak ada di tabel, misalnya sumbu jadi dari luar yang mudah miring saat lilin dituang. Masukkan risiko itu ke rencana uji coba, bukan ke dalam perdebatan.

## 7.4 Total Cost of Ownership Pasokan Luar

Harga penawaran adalah angka paling terlihat, tetapi sering bukan seluruh biaya. **Total cost of ownership** (TCO) menjumlahkan semua yang harus kamu keluarkan sampai barang itu benar-benar bisa dipakai atau dijual. Unsurnya antara lain:

- harga beli;
- ongkos kirim, bongkar, dan kemasan pengaman;
- inspeksi penerimaan;
- barang cacat dan pengerjaan ulang;
- stok tambahan karena lead time lebih panjang;
- waktu kamu untuk memesan, mengecek, dan menagih;
- biaya menghentikan kerja sama, misalnya cetakan yang tidak bisa dibawa pulang.

### Contoh: lilin cetak dari maklon

Pelita Jaya mempertimbangkan maklon untuk satu jenis lilin hias pada musim ramai. Angka ilustrasi terpisah: harga maklon Rp 9.500 per batang, ongkos kirim Rp 400, inspeksi Rp 200, dan 3% barang cacat yang tidak diganti.

```
Biaya per batang diterima = 9.500 + 400 + 200     = Rp 10.100
Biaya per batang baik     = 10.100 / (1 - 0,03)   = Rp 10.412
```

Selisih sekitar Rp 900 dari harga penawaran. Kalau biaya variabel membuat sendiri Rp 8.000 tetapi butuh lembur dan cetakan sewaan, perbandingan yang adil harus memakai Rp 10.412, bukan Rp 9.500. Angka ini juga menunjukkan bahan negosiasi: minta penggantian barang cacat, atau minta ongkir ditanggung pengirim.

### Jangan lupakan mutu dan waktu

TCO dalam rupiah tidak menangkap semuanya. Keterlambatan menjelang Lebaran bisa berarti kehilangan pelanggan, dan kerugian itu sulit ditulis sebagai angka. Catat risiko semacam ini terpisah, beri penilaian rendah, sedang, atau tinggi, dan bicarakan secara jujur sebelum memutuskan.

## 7.5 Menjadi Penerima Order Maklon

Sekarang posisi dibalik. Sebuah merek lilin aromatik fiktif, Aroma Senja, meminta Pelita Jaya memproduksi 3.000 lilin per bulan dengan spesifikasi dan kemasan mereka. Ini godaan yang wajar: ada pesanan rutin, cetakan bekerja, dan karyawan sibuk.

### Model maklon penuh atau jasa saja

Ada dua bentuk umum, dan keduanya punya profil uang yang sangat berbeda.

| Aspek | Maklon penuh | Jasa produksi saja |
|---|---|---|
| Bahan baku | Kamu yang membeli | Disediakan pemesan |
| Harga yang ditagih | Bahan, proses, dan margin | Ongkos proses saja |
| Modal kerja | Besar | Kecil |
| Risiko harga bahan | Di kamu, kecuali diatur dalam kontrak | Di pemesan |
| Margin persentase | Sering terlihat kecil | Bisa terlihat besar |
| Tanggung jawab bahan rusak | Jelas di kamu | Harus diatur siapa menanggung |

### Contoh hitungan maklon penuh

Angka ilustrasi terpisah, per bulan, untuk 3.000 lilin.

| Komponen | Jumlah |
|---|---|
| Harga jual per lilin | Rp 14.000 |
| Bahan per lilin | Rp 8.000 |
| Tenaga lembur per lilin | Rp 1.500 |
| Listrik dan kemasan per lilin | Rp 700 |
| Biaya tetap tambahan: cetakan (sewa atau penyusutan) | Rp 1.500.000 |
| Biaya tetap tambahan: pemeriksaan mutu | Rp 900.000 |

```
Margin kontribusi per lilin = 14.000 - (8.000 + 1.500 + 700) = Rp 3.800
Kontribusi total            = 3.000 x 3.800                  = Rp 11.400.000
Laba tambahan sebelum geseran = 11.400.000 - 2.400.000       = Rp 9.000.000
```

Tampak menarik. Tetapi Dina mendapati bahwa kapasitas tidak cukup untuk order ini tanpa mengorbankan 800 batang lilin sendiri, yang margin kontribusinya Rp 5.000 per batang.

```
Margin yang tergusur = 800 x 5.000 = Rp 4.000.000
Laba tambahan bersih = 9.000.000 - 4.000.000 = Rp 5.000.000
```

Hampir separuh manfaat hilang karena kapasitas. Ada biaya lain yang belum masuk: kalau 800 batang itu milik pelanggan setia yang kemudian pindah ke pesaing, kerugiannya berlanjut melampaui satu bulan.

### Modal kerja yang terkunci

Maklon penuh berarti kamu membiayai produksi lebih dulu. Misalkan Aroma Senja membayar 45 hari setelah barang dikirim, dan bahan serta biaya produksi rata-rata sudah keluar 15 hari sebelum pengiriman. Anggap biaya variabel dibayar tunai.

```
Biaya variabel per bulan  = 3.000 x 10.200           = Rp 30.600.000
Lama uang terkunci        = 15 + 45                  = 60 hari
Modal kerja tambahan      = 30.600.000 x 60 / 30     = Rp 61.200.000
```

Perusahaan bisa untung Rp 5.000.000 sebulan di kertas dan sekaligus kehabisan kas, karena perlu menyediakan sekitar Rp 61 juta lebih dulu. Bandingkan dengan saldo kas yang kamu miliki sebelum mengiyakan. Di data baku Pelita Jaya pada awal Januari 2027, kas Rp 40.000.000. Angka itu saja sudah menunjukkan bahwa order ini butuh uang muka, termin lebih pendek, atau pinjaman.

### Bandingkan dengan jasa saja

Alternatif: Aroma Senja menyediakan bahan dan kemasan, Pelita Jaya menagih Rp 4.500 per lilin. Biaya variabel tinggal tenaga dan listrik, Rp 2.200. Biaya tetap tambahan tetap Rp 2.400.000.

```
Margin kontribusi        = 4.500 - 2.200         = Rp 2.300 per lilin
Kontribusi total         = 3.000 x 2.300         = Rp 6.900.000
Laba sebelum geseran     = 6.900.000 - 2.400.000 = Rp 4.500.000
Modal kerja tambahan     = 6.600.000 x 60 / 30   = Rp 13.200.000
```

| Ukuran per bulan | Maklon penuh | Jasa saja |
|---|---|---|
| Laba sebelum geseran kapasitas | Rp 9.000.000 | Rp 4.500.000 |
| Modal kerja terkunci | Rp 61.200.000 | Rp 13.200.000 |
| Laba sebulan dibagi modal terkunci | sekitar 15% | sekitar 34% |

Setelah dikurangi margin tergusur Rp 4.000.000, jasa saja tinggal Rp 500.000. Kesimpulannya: kalau kapasitas sedang penuh, jasa saja hampir tidak bernilai, sedangkan maklon penuh masih menambah laba tetapi butuh uang. Kalau kapasitas sedang kosong, jasa saja jauh lebih hemat modal. Jawaban yang benar bergantung pada kondisi pabrik, bukan pada model mana yang terdengar lebih keren.

### Sebelum menghitung: apakah kapasitasnya benar-benar ada?

Angka "800 batang tergusur" di atas tidak jatuh dari langit. Dina memperolehnya dengan menghitung jam kerja cetakan dalam sebulan, mengurangkan pesanan rutin, lalu melihat sisanya. Ternyata sisa kapasitas hanya sekitar 2.200 batang, sementara order meminta 3.000. Lakukan pemeriksaan ini sendiri, per tahap, karena sisa di tahap pencetakan tidak berarti ada sisa di tahap pengemasan.

Perhatikan juga bentuk order. Aroma Senja bisa saja meminta 3.000 batang sekaligus di minggu terakhir, bukan merata sepanjang bulan. Kapasitas bulanan yang cukup tidak menjamin kapasitas mingguan cukup. Tanyakan jadwal pengiriman dan ukuran kirim sejak awal.

### Tiga sumber kapasitas yang sering dilupakan

- **Waktu ganti.** Order dengan warna dan aroma baru menambah waktu bersih-bersih panci. Hitung sebagai jam yang hilang.
- **Ruang.** Barang jadi milik pemesan, kemasan mereka, dan bahan tambahan butuh tempat yang aman dan terpisah.
- **Perhatianmu.** Sampel, revisi label, keluhan, dan penagihan memakan jam pemilik yang tidak muncul di tabel biaya.

### Menegosiasikan bentuk order

Sebelum menolak atau menerima, coba ubah bentuknya. Misalkan Aroma Senja bersedia menurunkan order menjadi 2.000 batang, sehingga tidak ada lilin sendiri yang tergusur, dan membayar uang muka 50%.

```
Kontribusi        = 2.000 x 3.800 = Rp 7.600.000
Laba tambahan     = 7.600.000 - 2.400.000 = Rp 5.200.000
Biaya variabel    = 2.000 x 10.200 = Rp 20.400.000
Uang muka 50%     = 2.000 x 14.000 x 50% = Rp 14.000.000
```

Tanpa uang muka, modal kerja order ini adalah 20.400.000 x 60 / 30, yaitu Rp 40.800.000. Dengan uang muka yang diterima saat biaya mulai keluar, yang perlu ditalangi tinggal Rp 6.400.000 per order selama 60 hari. Karena order datang tiap bulan dan dua order berjalan bersamaan, uang tertanam sekitar Rp 12.800.000.

| Ukuran | Order 3.000 tanpa uang muka | Order 2.000 dengan uang muka 50% |
|---|---|---|
| Laba tambahan per bulan | Rp 5.000.000 | Rp 5.200.000 |
| Uang tertanam | Rp 61.200.000 | sekitar Rp 12.800.000 |
| Lilin sendiri tergusur | 800 batang | tidak ada |

Order yang lebih kecil unggul di ketiga ukuran. Inilah nilai dari menghitung sebelum menjawab: kamu tidak hanya punya pilihan "ya" atau "tidak", kamu punya usulan balik dengan alasan yang jelas.

## 7.6 Risiko Margin dalam Maklon

Penerima order maklon biasanya punya margin tipis dan daya tawar lemah. **Risiko margin** adalah kemungkinan selisih harga dan biaya menyempit, atau bahkan negatif, karena hal yang tidak sepenuhnya kamu kendalikan.

### Sumber risiko

- **Harga bahan naik** sementara harga jual terkunci. Parafin terkait pasar minyak dan bisa bergerak; cek harga terbaru dari supplier, jangan pakai ingatan.
- **Tingkat cacat lebih tinggi** dari asumsi, terutama di bulan-bulan awal.
- **Order turun atau berhenti** setelah kamu menambah cetakan dan karyawan.
- **Pemesan menekan harga** saat perpanjangan kontrak, karena tahu kapasitasmu sudah disesuaikan untuk mereka.
- **Pembayaran telat**, yang memperpanjang lama uang terkunci.
- **Permintaan perubahan spesifikasi** tanpa penyesuaian harga.

### Uji sensitivitas

**Analisis sensitivitas** mengubah satu asumsi pada satu waktu untuk melihat dampaknya. Ambil dasar laba tambahan maklon penuh setelah geseran, Rp 5.000.000.

| Perubahan | Hitungan singkat | Laba tambahan |
|---|---|---|
| Dasar | | Rp 5.000.000 |
| Bahan naik Rp 500 per lilin | 3.000 x 500 = 1.500.000 | Rp 3.500.000 |
| Cacat 5% (produksi 3.158 untuk 3.000 baik) | biaya variabel menjadi sekitar Rp 32.210.000 | sekitar Rp 3.390.000 |
| Order turun ke 2.000, geseran hilang | 2.000 x 3.800 - 2.400.000 | Rp 5.200.000 |

Baris terakhir menarik. Saat order turun, pabrik tidak lagi menggusur lilin sendiri, sehingga laba tambahannya malah sedikit lebih tinggi, asalkan lilin sendiri memang terjual. Artinya order sebesar 3.000 melampaui kapasitas nyaman. Sering kali order yang lebih kecil lebih menguntungkan daripada order besar yang memaksa.

### Harga minimum

Kamu juga bisa membalik pertanyaan: berapa harga terendah yang masih membuat order ini tidak merugikan?

```
Harga impas = biaya variabel + (biaya tetap tambahan + margin tergusur) / volume
            = 10.200 + (2.400.000 + 4.000.000) / 3.000
            = Rp 12.333 per lilin
```

Di bawah harga itu, kamu bekerja keras untuk menjadi lebih miskin. Angka ini belum memasukkan imbalan atas modal kerja dan risiko, jadi harga penawaranmu harus jelas di atasnya.

### Konsentrasi pelanggan

Kalau satu pemesan menyumbang sebagian besar laba, kamu sebenarnya bekerja untuk mereka. Tidak ada batas yang berlaku universal, tetapi tetapkan batas untuk dirimu sendiri, misalnya satu pelanggan maklon tidak boleh menguasai lebih dari sekian persen kapasitas, dan tinjau tiap kuartal. Tanyakan: kalau mereka berhenti bulan depan, apa yang terjadi pada karyawan, cetakan, dan kas?

## 7.7 Kesepakatan Maklon yang Melindungi Kedua Pihak

Perjanjian lisan sering berujung sengketa, bahkan antara orang yang saling percaya. Tulislah poin-poin berikut, lalu minta penasihat hukum meninjaunya. Aturan hukum kontrak, perlindungan merek, pajak atas jasa maklon, dan perizinan produk bisa berubah dan berbeda menurut jenis produk, jadi cek aturan terbaru.

| Pokok | Pertanyaan yang harus terjawab |
|---|---|
| Spesifikasi | Ukuran, berat, warna, aroma, waktu nyala, toleransi, dan sampel acuan yang disetujui |
| Volume | Pesanan minimum, perkiraan bulanan, batas perubahan, dan pemberitahuan |
| Harga | Dasar harga, kapan ditinjau, dan penyesuaian saat harga bahan bergerak |
| Pembayaran | Uang muka, termin, dan denda atau penghentian kalau telat |
| Cacat | Definisi cacat, cara inspeksi, siapa mengganti, batas waktu keluhan |
| Resep dan merek | Siapa pemilik resep, cetakan, desain; larangan menyalin atau membocorkan |
| Tanggung jawab produk | Siapa menanggung klaim kalau produk menimbulkan kerugian |
| Pengakhiran | Masa pemberitahuan, nasib stok bahan, cetakan, dan kemasan |

### Klausul indeksasi harga bahan

Cara mengurangi risiko margin adalah menyepakati bahwa harga jual berubah kalau harga bahan utama berubah melewati batas tertentu. Contoh rumusan ide, bukan teks kontrak: harga ditinjau tiap tiga bulan; kalau harga beli parafin naik atau turun lebih dari 5% dari harga acuan, harga per lilin disesuaikan sebesar perubahan biaya bahan, bukan dengan margin tambahan. Kesepakatan dua arah seperti ini lebih mudah diterima daripada yang hanya boleh naik.

### Resep dan pengetahuan

Kalau kamu penerima order, pemesan bisa khawatir kamu meniru produk mereka. Kalau kamu pemberi order, kamu khawatir sebaliknya. Perlindungan hukum punya batas. Perlindungan praktis juga penting: berikan konsentrat yang sudah dicampur, bukan rumusannya; batasi siapa yang memegang dokumen resep; simpan versi resep seperti yang dibahas di OPS1.

### Menyusun penawaran harga sebagai penerima order

Saat pemesan bertanya "berapa per batang?", jangan menjawab di tempat. Susun penawaran dari bawah:

1. Biaya variabel nyata per batang, termasuk cacat yang wajar.
2. Biaya tetap tambahan dibagi volume yang dijamin, bukan volume yang diharapkan.
3. Margin yang tergusur kalau kapasitas penuh.
4. Imbalan untuk modal kerja yang tertanam.
5. Bantalan risiko dan laba yang kamu inginkan.

Contoh angka ilustrasi terpisah, melanjutkan order Aroma Senja: harga impas Rp 12.333, imbalan modal 2% per bulan atas Rp 61.200.000 yaitu Rp 1.224.000 atau Rp 408 per batang, lalu laba yang diinginkan Rp 1.000 per batang. Harga penawaran sekitar Rp 13.741, dibulatkan menjadi Rp 13.750. Angka itu di bawah Rp 14.000 pada contoh di 7.5, jadi masih ada ruang negosiasi, tetapi kamu tahu persis di mana harus berhenti: di sekitar Rp 12.741, yaitu harga impas ditambah imbalan modal.

Cantumkan juga masa berlaku penawaran, asumsi harga bahan, volume minimum, dan hal yang tidak termasuk, misalnya ongkos kirim, sampel tambahan, atau perubahan desain. Penawaran yang menyebut asumsinya membuat pembicaraan kenaikan harga di kemudian hari jauh lebih mudah.

## 7.8 Memilih Mitra dan Menguji Sebelum Percaya

Kalau kamu memberi order maklon, perlakukan calon mitra seperti supplier penting. Buat **scorecard** dengan bobot yang ditetapkan sebelum membaca penawaran, seperti yang dipelajari di OPS3.

| Kriteria | Bobot (contoh) |
|---|---|
| Mutu sampel dan konsistensi | 35% |
| TCO per unit baik | 25% |
| Ketepatan waktu | 20% |
| Kapasitas cadangan | 10% |
| Komunikasi dan keterbukaan | 10% |

### Uji coba bertahap

Jangan mulai dengan order musim ramai. Lakukan urutan ini:

1. Minta sampel kecil dan uji sesuai spesifikasi, termasuk uji nyala.
2. Kirim order percobaan yang boleh gagal tanpa melukai pelanggan.
3. Hitung cacat, keterlambatan, dan TCO nyata, lalu bandingkan dengan janji.
4. Naikkan volume hanya kalau ukuran yang disepakati tercapai.
5. Jaga kemampuan membuat sendiri sampai mitra terbukti, atau siapkan mitra cadangan.

Poin terakhir sering dilupakan. Begitu cetakan dijual dan karyawan tidak lagi terbiasa membuat suatu produk, kembali ke produksi sendiri jauh lebih mahal daripada yang dibayangkan.

### Kalau uji coba gagal

Gagal di uji coba adalah hasil yang berguna, karena biayanya kecil. Catat apa yang meleset: spesifikasi yang kurang jelas, sampel acuan yang tidak disimpan, waktu kirim yang terlalu optimis, atau mitra yang memang belum mampu. Kalau penyebabnya ada di dokumenmu, perbaiki lalu ulangi sekali. Kalau penyebabnya ada di kemampuan mitra, jangan menurunkan standar hanya karena sudah telanjur menghabiskan waktu untuk mereka.

### Mengajak orang di dalam

Menyerahkan pekerjaan ke luar bisa dibaca karyawan sebagai awal pengurangan. Jelaskan lebih awal apa yang akan mereka kerjakan sebagai gantinya. Cara mengelola perubahan seperti ini di lantai produksi dibahas di bab 9.

### Contoh gabungan: kelebihan pesanan menjelang Lebaran

Sebagai pemberi order, keputusan jarang berupa "semua sendiri" atau "semua keluar". Angka ilustrasi terpisah: pesanan lilin hias melebihi kapasitas reguler sebanyak 1.500 batang, harga jual Rp 14.000.

- Lembur: biaya variabel Rp 9.200 per batang, biaya tetap tambahan Rp 500.000, paling banyak 900 batang.
- Maklon: TCO per batang baik Rp 10.412 seperti di 7.4.
- Menolak: tidak ada laba tambahan, dan pelanggan mungkin kecewa.

```
Lembur 900 batang       = 900 x (14.000 - 9.200) - 500.000 = Rp 3.820.000
Maklon 1.500 batang     = 1.500 x (14.000 - 10.412)        = Rp 5.382.000
Lembur 900 + maklon 600 = 3.820.000 + 600 x 3.588          = Rp 5.972.800
```

Gabungan memberi hasil tertinggi, karena lembur lebih murah per batang tetapi terbatas. Sebelum memutuskan, periksa apakah maklon menerima order sekecil 600 batang, apakah mutunya sama dengan lilinmu di mata pelanggan, dan apakah karyawan sanggup lembur beberapa minggu tanpa menaikkan cacat atau risiko kecelakaan. Aturan jam kerja dan upah lembur bisa berubah, jadi cek aturan terbaru.

### Memantau mitra setelah kesepakatan

Keputusan tidak selesai saat tanda tangan. Sepakati beberapa ukuran dan tinjau tiap bulan.

| Ukuran | Cara hitung | Contoh target (ilustrasi) |
|---|---|---|
| OTIF (tepat waktu dan lengkap) | order tepat waktu dan lengkap dibagi total order | minimal 90% |
| Tingkat cacat | batang cacat dibagi batang diterima | maksimal 3% |
| Waktu tanggap keluhan | hari dari laporan sampai jawaban | maksimal 2 hari |
| TCO nyata | semua biaya dibagi batang baik | tidak lebih dari 5% di atas rencana |

Contoh: dari 8 pengiriman, 6 tepat waktu dan lengkap, sehingga OTIF 75%. Bahas sebabnya bersama sebelum mengambil sanksi. Sering kali penyebabnya ada di dua pihak, misalnya spesifikasi yang kamu kirim terlambat.

Kalau ukuran terus gagal, siapkan jalan keluar: ambil kembali cetakan yang menjadi milikmu, habiskan atau bagi sisa bahan sesuai kesepakatan, dan pindahkan volume secara bertahap.

### Urusan legal, pajak, dan perizinan

Maklon sering menyentuh hal yang tidak muncul saat kamu memproduksi merek sendiri. Periksa dengan penasihat yang paham, dan selalu cek aturan terbaru:

- Perjanjian kerja sama dan perlindungan resep atau desain.
- Kepemilikan dan izin pemakaian merek pada kemasan.
- Perlakuan pajak atas jasa maklon, termasuk kemungkinan pemotongan oleh pemesan.
- Izin usaha dan ketentuan produk yang berlaku untuk lilin, lilin aromatik, atau klaim yang dicetak di kemasan.
- Ketentuan ketenagakerjaan kalau menambah tenaga musiman.

Jangan mengandalkan ingatan, cerita teman, atau asumsi bahwa usaha kecil pasti dikecualikan.

## 7.9 Studi Kasus

### Kasus 1: Nike dan produksi oleh pihak lain

Nike dikenal merancang dan memasarkan produknya sendiri, sementara sebagian besar pembuatan sepatu dan pakaiannya dilakukan pabrik milik kontraktor independen di berbagai negara. Model ini membuat Nike memusatkan perhatian pada desain, merek, dan distribusi. Perusahaan ini juga pernah mendapat sorotan publik besar pada 1990-an soal kondisi kerja di pabrik kontraktornya.

Pelajaran: menyerahkan produksi tidak berarti menyerahkan tanggung jawab. Pelanggan melihat merekmu, bukan nama pabrik yang mengerjakannya.

Pertanyaan: seandainya Pelita Jaya menitipkan produksi ke maklon yang memperlakukan pekerjanya dengan buruk atau menyimpan bahan mudah terbakar sembarangan, apa risikonya bagi nama Pelita Jaya, dan bagaimana kamu akan memeriksanya?

### Kasus 2: Boeing 787 dan alih daya yang terlalu jauh

Pada program Boeing 787 Dreamliner, Boeing menyerahkan porsi besar desain dan pembuatan bagian pesawat kepada mitra di berbagai negara, jauh melampaui program sebelumnya. Program ini mengalami penundaan bertahun-tahun, dengan masalah koordinasi, pasokan, dan kualitas komponen dari sejumlah mitra. Boeing kemudian mengambil alih sebagian kegiatan.

Pelajaran: penghematan di atas kertas bisa habis oleh biaya koordinasi. Semakin rumit dan saling bergantung suatu pekerjaan, semakin mahal mengawasinya dari jauh.

Pertanyaan: pekerjaan mana di pabrikmu yang butuh banyak tanya-jawab saat dikerjakan? Itu calon yang buruk untuk dialihdayakan.

### Kasus 3: Toko Cahaya dan order yang terasa hebat (fiktif, angka ilustrasi)

Sebuah usaha lilin fiktif, Toko Cahaya, menerima order maklon besar dengan margin kontribusi Rp 2.000 per unit untuk 8.000 unit sebulan. Mereka membeli cetakan Rp 30.000.000 dan merekrut dua orang. Enam bulan kemudian pemesan meminta harga turun Rp 1.000 per unit atau pindah ke pemasok lain.

Dengan harga baru, kontribusi turun dari Rp 16.000.000 menjadi Rp 8.000.000 per bulan. Kalau biaya tetap tambahan (upah dua orang dan penyusutan) Rp 7.500.000, laba tinggal Rp 500.000. Toko Cahaya terjebak: menolak berarti cetakan dan karyawan menganggur, menerima berarti bekerja nyaris tanpa hasil.

Pertanyaan: klausul apa yang seharusnya disepakati di awal, dan keputusan apa yang bisa mereka ambil sekarang? Perhatikan bahwa biaya cetakan yang sudah dibayar adalah **sunk cost** (biaya yang sudah terjadi dan tidak bisa ditarik kembali), jadi tidak boleh menjadi alasan untuk melanjutkan.

### Kasus 4: Studio Kanvas, buat sendiri atau berlangganan (fiktif)

Studio Kanvas butuh sistem penagihan. Membangun sendiri memerlukan 80 jam kerja dengan nilai Rp 150.000 per jam, ditambah perawatan 6 jam per bulan. Berlangganan layanan jadi Rp 750.000 per bulan. Angka ilustrasi terpisah, horizon 36 bulan.

```
Bangun sendiri = 80 x 150.000 + 36 x 6 x 150.000 = 12.000.000 + 32.400.000 = Rp 44.400.000
Berlangganan   = 36 x 750.000                                             = Rp 27.000.000
```

Berlangganan lebih murah Rp 17.400.000, sebelum memperhitungkan bahwa jam pengembang bisa dipakai untuk proyek klien. Bangun sendiri masuk akal kalau sistem itu menjadi produk yang akan dijual, atau kebutuhan sangat khas. Ingat juga bahwa harga langganan bisa berubah; cek harga terbaru sebelum menghitung sungguhan.

## 7.10 Menyusun Keputusan di Satu Halaman

Gabungkan semua langkah menjadi satu dokumen yang bisa dibaca ayahmu dalam sepuluh menit.

1. Pertanyaan yang diputuskan, satu kalimat.
2. Apakah pekerjaan ini pembeda? Apakah pemasok cukup?
3. Biaya relevan kedua pilihan, termasuk TCO dan biaya peluang.
4. Titik impas volume atau harga.
5. Modal kerja yang terkunci dan dari mana uangnya.
6. Tiga risiko terbesar dan tanggapan untuk masing-masing.
7. Keputusan sementara, rencana uji coba, ukuran lulus, dan tanggal tinjau ulang.

Keputusan yang baik selalu punya tanggal tinjau ulang. Harga bahan, permintaan, dan kemampuan mitra berubah, sehingga jawaban hari ini bisa salah tahun depan.

### Contoh memo (ilustrasi)

> Pertanyaan: apakah menerima order Aroma Senja 3.000 lilin per bulan? Penilaian: bukan pembeda utama, tetapi memakai cetakan dan jam yang sama dengan lilin sendiri. Angka: laba tambahan Rp 5.000.000 setelah geseran, modal kerja Rp 61.200.000, harga impas Rp 12.333 sebelum imbalan risiko. Usulan balik: 2.000 lilin per bulan dengan uang muka 50%, sehingga laba tambahan Rp 5.200.000 dan uang tertanam jauh lebih kecil. Risiko utama: harga bahan, ketergantungan pada satu pemesan, dan perubahan spesifikasi. Uji coba: satu order 300 lilin, lulus kalau cacat maksimal 3% dan selesai tepat waktu. Tinjau ulang: setelah tiga order.

Memo ini pendek, tetapi setiap angka bisa ditelusuri ke tabel di bab ini. Itu syarat yang perlu kamu tuntut juga kalau analisis dikerjakan orang lain atau dibantu alat AI: minta asumsi ditulis terpisah, lalu periksa satu dua hitungan sendiri.

### Kapan meninjau ulang lebih awal

Jangan menunggu tanggal tinjau kalau salah satu hal ini terjadi: harga bahan utama bergerak tajam, pemesan terlambat membayar lebih dari sekali, cacat melewati batas dua kali berturut-turut, atau permintaan lilin sendiri naik sehingga kapasitas yang tadinya longgar menjadi rebutan. Keputusan yang benar saat cetakan kosong bisa menjadi salah saat cetakan penuh.

### Latihan terbimbing: mengemas kado

Sebelum masuk ke soal, coba satu kasus utuh. Angka ilustrasi terpisah. Pelita Jaya mengemas lilin kado sendiri: bahan kemas Rp 1.200 per kotak, upah borongan Rp 500 per kotak, dan meja kerja khusus yang disewa Rp 300.000 per bulan. Sebuah usaha kemas menawarkan Rp 2.000 per kotak, ongkos antar jemput Rp 150 per kotak. Volume biasa 1.000 kotak, menjelang hari raya 4.000 kotak.

Coba jawab dulu sebelum membaca. Harga luar yang lengkap adalah Rp 2.150 per kotak. Biaya variabel membuat sendiri Rp 1.700. Selisihnya Rp 450, sehingga titik impas volume adalah 300.000 dibagi 450, sekitar 667 kotak.

```
1.000 kotak: sendiri = 1.700.000 + 300.000 = Rp 2.000.000;  luar = Rp 2.150.000
4.000 kotak: sendiri = 6.800.000 + 300.000 = Rp 7.100.000;  luar = Rp 8.600.000
```

Di atas kertas, membuat sendiri selalu menang pada kedua volume. Tetapi pada 4.000 kotak, apakah ada cukup tangan? Kalau satu orang mengemas 40 kotak per jam, 4.000 kotak butuh 100 jam tambahan. Bila jam itu harus diambil dari pekerjaan menuang, biaya peluangnya bisa jauh di atas selisih Rp 1.500.000. Jawaban yang masuk akal bisa berupa: kerjakan sendiri pada bulan biasa, lalu alihkan kelebihannya pada bulan puncak, dengan sampel kemasan yang disepakati lebih dulu.

## 7.11 Kesalahan Umum

- **Membandingkan harga beli dengan HPP penuh.** Overhead yang tidak hilang membuat membeli terlihat lebih murah daripada kenyataannya.
- **Mengabaikan biaya peluang.** Atau sebaliknya, mengisi biaya peluang dengan rencana yang tidak pernah dijalankan.
- **Hanya melihat harga penawaran.** Ongkir, cacat, inspeksi, dan stok tambahan ikut dibayar.
- **Menerima maklon karena volume besar.** Volume bukan laba. Periksa margin, kapasitas, dan kas.
- **Melupakan modal kerja.** Order yang menguntungkan bisa membuat kas habis.
- **Sunk cost.** Cetakan yang sudah dibeli bukan alasan mempertahankan order yang merugi.
- **Tidak menulis kesepakatan.** Spesifikasi lisan menghasilkan perselisihan.
- **Menyerahkan resep tanpa perlindungan.** Sekali bocor, sulit ditarik.
- **Membongkar kemampuan sendiri terlalu cepat.** Jalan pulang menjadi mahal.

## Rangkuman

Make or buy dan maklon adalah keputusan tentang batas usahamu. Mulai dengan pertanyaan strategis: apakah pekerjaan itu pembeda, apakah pemasoknya cukup, dan seberapa mudah dibatalkan. Lalu hitung hanya biaya yang berubah, termasuk biaya peluang yang nyata dan TCO per unit baik. Sebagai penerima order, nilai kontribusi tambahan, kapasitas yang tergusur, modal kerja, dan sensitivitasnya terhadap harga bahan, cacat, serta volume. Maklon penuh dan jasa saja punya kebutuhan kas yang sangat berbeda. Tulis kesepakatannya, uji secara bertahap, batasi ketergantungan pada satu pemesan, dan tetapkan tanggal untuk meninjau ulang.

## Glosarium

| Istilah | Arti |
|---|---|
| Make or buy | Keputusan membuat sendiri atau mendapatkan dari luar |
| Outsourcing | Menyerahkan pekerjaan ke pihak luar |
| Maklon | Produksi oleh satu pihak atas pesanan dan spesifikasi pihak lain |
| Biaya relevan | Biaya masa depan yang berbeda antar pilihan |
| Biaya terhindarkan | Biaya yang hilang kalau pekerjaan dihentikan |
| Biaya peluang | Manfaat terbaik yang dikorbankan |
| Margin kontribusi | Harga jual dikurangi biaya variabel |
| TCO | Seluruh biaya memperoleh dan memakai suatu pasokan |
| Modal kerja | Uang yang tertanam dalam operasi sehari-hari, seperti stok dan piutang |
| Risiko margin | Kemungkinan selisih harga dan biaya menyempit |
| Sunk cost | Biaya yang sudah terjadi dan tidak relevan bagi keputusan ke depan |
| Scorecard | Penilaian berbobot atas kriteria yang ditetapkan lebih dulu |

## Soal Latihan

### Bagian A: Konsep

1. Jelaskan bedanya posisi pemberi order dan penerima order maklon, serta pertanyaan utama masing-masing.
2. Mengapa alokasi overhead tidak boleh dipakai untuk memutuskan make or buy? Kapan sebagian overhead menjadi relevan?
3. Apa syarat agar biaya peluang boleh dimasukkan ke analisis?
4. Sebutkan empat unsur TCO selain harga beli.
5. Mengapa order maklon yang menguntungkan bisa menghabiskan kas?
6. Apa bahaya membongkar kemampuan produksi sendiri setelah menyerahkan pekerjaan ke mitra?

### Bagian B: Hitungan

**B1.** (angka ilustrasi terpisah) Label kemasan dibuat sendiri: bahan Rp 120, tenaga variabel Rp 80 per unit, sewa printer Rp 600.000 per bulan (bisa dihentikan), alokasi overhead Rp 70 per unit. Percetakan menawarkan Rp 260 per unit. Volume 8.000 unit per bulan. Hitung biaya relevan kedua pilihan, tentukan yang lebih murah, dan hitung titik impas volumenya.

**B2.** (angka ilustrasi terpisah) Lanjutan B1: waktu yang bebas bisa menghasilkan margin kontribusi Rp 700.000 per bulan. Apa keputusannya?

**B3.** (angka ilustrasi terpisah) Maklon menawarkan Rp 7.000 per unit, ongkir Rp 300, inspeksi Rp 100, cacat 4% tidak diganti. Hitung biaya per unit baik.

**B4.** (angka ilustrasi terpisah) Order maklon 2.000 unit per bulan, harga Rp 12.000, biaya variabel Rp 8.500, biaya tetap tambahan Rp 2.000.000, margin lilin sendiri yang tergusur Rp 1.500.000. Pembayaran 30 hari setelah kirim, biaya variabel keluar 20 hari sebelum kirim. Hitung laba tambahan, harga impas, dan modal kerja tambahan.

**B5.** (angka ilustrasi terpisah) Untuk B4, hitung laba tambahan kalau biaya variabel naik 10%. Berapa persen penurunan laba?

### Bagian C: Kasus

**C1.** Ayahmu menolak membeli sumbu jadi dengan alasan "buatan kita lebih bagus". Susun rencana untuk menguji klaim itu dengan data dan tetap menghormati pengalamannya.

**C2.** Sebuah merek menawarkan order maklon 60% dari kapasitas pabrik selama setahun dengan termin 60 hari. Susun daftar pertanyaan dan syarat minimum sebelum kamu menerima.

## Tugas Lapangan: Peta Make or Buy Pabrik

1. Daftar minimal sepuluh pekerjaan atau komponen di pabrik, tandai mana yang dikerjakan sendiri dan mana yang dibeli.
2. Tempatkan masing-masing di matriks pada 7.2.
3. Pilih satu kandidat yang paling menarik. Kumpulkan biaya terhindarkan, catat waktu nyata dengan stopwatch selama beberapa batch, dan minta minimal satu penawaran resmi.
4. Hitung biaya relevan, TCO, dan titik impas. Beri label jelas angka yang masih perkiraan.
5. Tulis keputusan satu halaman sesuai 7.10 dan diskusikan dengan ayahmu.

Kirim peta dan memo satu halaman itu kepada Claude sebagai dosen untuk dinilai. Samarkan nama supplier atau harga kalau perlu.

## Bacaan Lanjutan

- Ronald H. Coase, "The Nature of the Firm", *Economica*, 1937. Akar pemikiran tentang batas perusahaan.
- Gary P. Pisano dan Willy C. Shih, *Producing Prosperity*. Tentang mengapa kemampuan produksi berharga.
- Charles T. Horngren dan rekan, *Cost Accounting: A Managerial Emphasis*. Bagian keputusan dan informasi relevan.

Bab berikutnya membahas apa yang terjadi ketika pabrikmu ingin lebih besar: skala ekonomi, kapasitas, dan uang yang dibutuhkan untuk tumbuh.
