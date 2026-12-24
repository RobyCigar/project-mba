# Bab 2. Spesifikasi dan Standar

> OPS2 Manajemen Kualitas dan Perbaikan Proses. Lanjutan bab 1. Siapkan timbangan digital, jangka sorong atau penggaris, stopwatch, dan beberapa batang lilin dari beberapa batch.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Mengubah keluhan pelanggan menjadi karakteristik yang bisa diukur.
2. Menulis spesifikasi yang lengkap: apa yang diukur, target, batas, cara ukur, frekuensi, dan tindakan.
3. Menentukan batas toleransi dari kebutuhan pemakai, bukan dari kebiasaan atau kemampuan alat semata.
4. Menyusun cara uji untuk berat, warna, bentuk, dan waktu nyala yang memberi hasil sama oleh orang berbeda.
5. Memeriksa apakah alat ukur cukup teliti dan pengukurnya cukup konsisten.
6. Membedakan spesifikasi internal, standar pelanggan, standar nasional, dan regulasi.
7. Membuat lembar spesifikasi satu halaman untuk satu produk.

Ukuran keberhasilan bab ini: orang yang belum pernah bekerja di pabrik bisa mengambil satu batang lilin, mengikuti lembarmu, dan sampai pada putusan "lolos" atau "tidak lolos" yang sama dengan orang lain.

## Cara Belajar Bab Ini

Siapkan sekitar dua minggu, dan kerjakan sambil memegang barang nyata. Baca 2.1 sampai 2.3, lalu timbang 20 batang dari satu batch sebelum membaca 2.4. Hasil timbanganmu sendiri akan membuat pembahasan toleransi jauh lebih terasa.

Bab ini tidak membahas cara mencatat cacat, check sheet, atau Pareto (bab 3), variasi dan control chart (bab 4), atau mencari akar masalah (bab 5). Di sini fokusnya satu: menetapkan **apa yang benar**, sehingga bab-bab berikutnya punya patokan untuk menghitung yang salah.

Semua angka spesifikasi di bab ini adalah **angka ilustrasi**. Batas yang benar untuk lilinmu harus datang dari pengujian dan kebutuhan pelangganmu.

## 2.1 Mengapa Keluhan Harus Menjadi Ukuran

Kalimat "lilinnya kurang bagus" tidak bisa diperiksa. Karyawan tidak tahu harus melakukan apa, dan dua orang bisa menilai batang yang sama secara berbeda. Kalimat "berat lilin 200 gram, boleh 195 sampai 205 gram, ditimbang dengan timbangan beresolusi 1 gram" bisa diperiksa oleh siapa saja.

Mengubah keluhan menjadi ukuran punya beberapa manfaat:

- Keputusan lolos atau tidak lolos tidak lagi bergantung pada suasana hati.
- Perubahan bisa dibandingkan: apakah cara baru lebih baik daripada cara lama?
- Ilmu yang ada di kepala ayahmu bisa diturunkan ke orang lain.
- Sengketa dengan pelanggan lebih mudah diselesaikan, karena ada patokan yang disepakati.

Ada juga bahayanya. Kalau yang diukur salah, tim akan patuh pada angka sambil pelanggan tetap kecewa. Lilin bisa tepat 200 gram dan tetap padam sendiri. Karena itu setiap ukuran harus bisa ditelusuri kembali ke kebutuhan pelanggan yang dibahas di bab 1.

## 2.2 Dari Kebutuhan ke Karakteristik

**Critical to quality** (CTQ) adalah karakteristik terukur yang paling menentukan apakah kebutuhan pelanggan terpenuhi. Cara menurunkannya bertingkat: kebutuhan, lalu penggerak, lalu ukuran.

| Kebutuhan pelanggan | Penggerak (apa yang memengaruhi) | Karakteristik terukur |
|---|---|---|
| Lilin tahan satu malam pemadaman | Berat bahan, ukuran sumbu, campuran | Berat (g), waktu nyala (jam) |
| Warna sama antarkiriman | Takaran pewarna, suhu, urutan campur | Kecocokan dengan contoh warna |
| Utuh sampai rak toko | Kekerasan, kemasan, penumpukan | Jumlah patah per kemasan setelah uji kirim |
| Berdiri tegak di tempatnya | Diameter, kelurusan, dasar rata | Diameter (mm), simpangan dari tegak (mm) |
| Api stabil dan tidak berasap | Sumbu, posisi sumbu | Posisi sumbu dari pusat (mm), pengamatan nyala |

Perhatikan bahwa satu kebutuhan bisa butuh beberapa ukuran, dan satu penggerak bisa memengaruhi beberapa kebutuhan. Takaran dan campuran bisa memengaruhi warna sekaligus nyala.

### Karakteristik produk dan karakteristik proses

**Karakteristik produk** diukur pada hasil: berat, tinggi, waktu nyala. **Karakteristik proses** diukur pada cara membuatnya: suhu tuang, takaran pewarna per kg, lama pendinginan.

Keduanya perlu. Karakteristik produk mengatakan apakah hasil benar. Karakteristik proses memberi tahu lebih awal dan bisa dikendalikan. Kalau suhu tuang sudah menyimpang, kamu bisa bertindak sebelum seratus batang jadi cacat. Hubungan antara keduanya sering masih berupa keyakinan ahli ("kalau terlalu panas, permukaannya cekung"). Catat sebagai dugaan sampai diuji (bab 8). Takaran, toleransi resep, dan versinya sudah dibahas di OPS1 bab 5.

### Dapat diukur, dapat dihitung, dapat dinilai

Tidak semua karakteristik sama bentuknya.

| Jenis data | Arti | Contoh |
|---|---|---|
| Variabel (kontinu) | Angka pada skala | Berat 201 g, diameter 38,4 mm |
| Atribut (hitungan) | Lolos atau tidak, jumlah cacat | Retak atau tidak retak |
| Penilaian bertingkat | Peringkat berdasarkan contoh | Warna: cocok, batas, tidak cocok |

Data variabel memberi informasi lebih banyak daripada atribut. Mengetahui berat tiap batang (195,2; 198,7; ...) menunjukkan arah pergeseran sebelum ada yang keluar batas. Mengetahui "semua lolos" tidak menunjukkan apa-apa sampai ada yang gagal. Kalau biaya mengukurnya wajar, pilih data variabel.

## 2.3 Anatomi Sebuah Spesifikasi

**Spesifikasi** adalah pernyataan tertulis tentang karakteristik yang harus dipenuhi beserta cara memeriksanya. Spesifikasi yang lengkap punya unsur berikut.

| Unsur | Pertanyaan | Contoh |
|---|---|---|
| Karakteristik | Apa yang diukur? | Berat lilin jadi |
| Target | Nilai ideal? | 200 g |
| Batas | Sampai mana masih boleh? | 195 sampai 205 g |
| Cara ukur | Alat, kondisi, langkah? | Timbangan 1 g, lilin sudah dingin minimal 12 jam |
| Sampel | Berapa banyak, kapan? | 5 batang per batch |
| Keputusan | Kalau gagal, apa? | Tahan batch, timbang 20 batang tambahan |
| Pemilik | Siapa yang memeriksa dan memutuskan? | Karyawan cetak memeriksa, Dina meninjau mingguan |
| Versi | Sejak kapan berlaku? | Versi 1, tanggal berlaku |

Tanpa cara ukur, angka hanya harapan. Tanpa keputusan, hasil pengukuran hanya dicatat lalu dilupakan.

### Batas atas, batas bawah, dan satu sisi

**Lower specification limit** (LSL) adalah batas bawah, **upper specification limit** (USL) batas atas. **Toleransi** adalah lebar antara keduanya.

```
Toleransi = USL - LSL
Contoh    = 205 - 195 = 10 g
```

Sebagian karakteristik hanya punya satu batas. Waktu nyala punya batas bawah: lebih lama tidak dianggap cacat. Kemiringan punya batas atas: lebih lurus selalu lebih baik. Berat punya dua sisi: terlalu ringan mengecewakan pelanggan, terlalu berat membuang bahan (bab 1 membahas biayanya).

### Target lebih penting daripada sekadar lolos

Dalam cara pandang tradisional, 195 g dan 200 g sama-sama lolos, sedangkan 194 g gagal. Genichi Taguchi, insinyur dari Jepang, mengajukan cara pandang lain: setiap penyimpangan dari target menimbulkan kerugian bagi pengguna atau masyarakat, dan kerugiannya membesar makin jauh dari target. Dalam bentuk sederhana, kerugian dianggap sebanding dengan kuadrat jaraknya.

Kamu tidak perlu menghitung rumusnya sekarang. Yang perlu dipegang: **target adalah tujuan, batas adalah pagar.** Proses yang hasilnya terus menempel di pagar tidak sehat walaupun semuanya lolos.

## 2.4 Menentukan Batas yang Masuk Akal

Batas yang baik lahir dari tiga sumber yang dipertemukan.

1. **Kebutuhan pemakai**: pada nilai berapa pelanggan mulai merasa terganggu?
2. **Kemampuan proses**: seberapa konsisten proses sekarang bisa menghasilkan?
3. **Biaya**: berapa biaya memperketat, dan berapa kerugian kalau longgar?

Jangan menetapkan batas hanya dari kemampuan proses. Itu seperti menurunkan garis gawang sampai semua tendangan dihitung gol. Sebaliknya, batas yang jauh di atas kemampuan proses membuat separuh produksi "gagal" dan orang akhirnya mengabaikan spesifikasi. Kalau kebutuhan pelanggan menuntut lebih ketat daripada kemampuan proses, jawabannya adalah memperbaiki proses (bab 4 sampai 9), sementara sisanya disaring.

### Langkah praktis

1. Kumpulkan hasil beberapa batch yang dianggap baik oleh pelanggan dan yang ditolak.
2. Ukur keduanya.
3. Cari rentang nilai tempat barang baik berada dan titik tempat keluhan muncul.
4. Tetapkan batas sementara, tandai "uji coba".
5. Jalankan beberapa minggu, lihat apakah ada barang lolos yang dikeluhkan atau barang ditolak yang sebenarnya baik.
6. Revisi, beri nomor versi baru.

### Contoh berat

Dina menimbang 20 batang dari satu batch (angka ilustrasi), dalam gram:

```
198 201 203 196 199 204 202 200 207 197
201 205 194 200 203 199 206 202 198 201
```

Ringkasannya:

```
Jumlah     = 4.016 g
Rata-rata  = 4.016 / 20 = 200,8 g
Terkecil   = 194 g
Terbesar   = 207 g
Rentang    = 207 - 194 = 13 g
```

Terhadap batas 195 sampai 205 g, ada tiga batang di luar batas: 194, 206, dan 207. Yang di bawah: 1 dari 20. Yang di atas: 2 dari 20. Lolos 17 dari 20, atau 85%.

Rata-rata 200,8 g terlihat bagus, sangat dekat target. Padahal 15% keluar batas. Ini pelajaran penting: **rata-rata menyembunyikan sebaran.** Spesifikasi berlaku untuk setiap batang, bukan untuk rata-rata, kecuali kamu memang menulis spesifikasi untuk rata-rata kemasan.

Apakah solusinya melonggarkan batas menjadi 193 sampai 207? Hanya kalau pelanggan memang tidak terganggu oleh perbedaan itu dan bahan berlebih masih bisa diterima. Kalau tidak, cari sumber sebaran: cetakan berbeda, cara mengisi, suhu tuang, atau potongan sisa. Bab 4 dan 5 akan membahasnya.

### Berat per kemasan

Kalau produk dijual dalam kemasan isi 6 batang dengan berat bersih tertera di label, aturan tentang barang dalam keadaan terbungkus bisa berlaku, termasuk batas kekurangan yang diizinkan. Di Indonesia urusan ini berada di ranah metrologi legal. Cek aturan terbaru sebelum mencantumkan berat di label, dan jangan menganggap batas internalmu otomatis memenuhi aturan.

## 2.5 Spesifikasi Warna

Warna adalah karakteristik yang paling sering diperdebatkan, karena penilaiannya dipengaruhi cahaya, latar, penglihatan orang, dan ingatan.

### Contoh fisik sebagai patokan

Untuk usaha kecil, cara yang paling masuk akal adalah **contoh batas** (limit sample), yaitu benda nyata yang menandai batas terima. Untuk warna, siapkan tiga:

1. **Target**: warna yang paling diinginkan.
2. **Batas muda**: paling muda yang masih diterima.
3. **Batas tua**: paling tua yang masih diterima.

Buat dari batch yang disepakati, beri label nama warna, nomor versi resep, dan tanggal. Simpan di tempat gelap, sejuk, dan tertutup. Lilin berwarna bisa memudar atau berubah, jadi jadwalkan penggantian, misalnya tiap beberapa bulan, dan bandingkan contoh baru dengan contoh lama sebelum yang lama dibuang.

### Kondisi menilai

Tuliskan kondisinya, jangan hanya patokannya:

- Cahaya yang sama setiap kali, misalnya satu lampu putih yang dipasang di meja periksa, bukan cahaya sore dari jendela.
- Latar netral, misalnya kertas putih yang sama.
- Posisi: batang yang diperiksa diletakkan berdampingan dengan contoh.
- Waktu: setelah lilin dingin sempurna, karena warna saat masih hangat bisa berbeda.
- Penilai sebaiknya tidak punya gangguan penglihatan warna. Kalau ragu, uji dengan beberapa orang.

Ada alat ukur warna (colorimeter atau spektrofotometer) yang memberi angka. Untuk skala kecil, alat itu mungkin belum sebanding biayanya. Cek harga terbaru kalau kamu mempertimbangkannya.

### Kamera dan layar

Foto berguna untuk dokumentasi, tetapi tidak bisa dipakai sebagai patokan warna karena kamera dan layar mengubah warna. Kesepakatan dengan pelanggan yang peka warna sebaiknya memakai contoh fisik yang dipegang kedua pihak.

### Putusan warna

Tulis putusannya dengan tegas: **cocok** (di antara batas muda dan tua), **ragu** (tepat di batas, diputuskan oleh penilai kedua), **tidak cocok** (di luar batas). Tanpa kategori "ragu" dan cara menyelesaikannya, penilai akan memutuskan sesuai suasana.

## 2.6 Spesifikasi Bentuk

Bentuk terdiri dari beberapa karakteristik yang sebaiknya dipisah, supaya jelas apa yang gagal.

| Karakteristik | Target dan batas (ilustrasi) | Cara ukur |
|---|---|---|
| Tinggi | 200 mm, 197 sampai 203 mm | Penggaris baja pada meja rata, lilin berdiri |
| Diameter | 38 mm, 37 sampai 39 mm | Jangka sorong di tiga titik, ambil yang paling jauh dari target |
| Kelurusan | Simpangan maksimal 3 mm | Lilin ditempel pada bidang tegak, ukur jarak celah terbesar |
| Dasar rata | Tidak goyang pada meja rata | Diletakkan, disentuh ringan |
| Posisi sumbu | Maksimal 2 mm dari pusat ujung | Ukur jarak pusat sumbu ke pusat lingkaran |
| Permukaan | Tidak ada lubang lebih dari 3 mm | Dilihat dari jarak sepanjang lengan, lalu ukur yang terlihat |

Perhatikan "tidak goyang pada meja rata". Tidak semua ukuran harus berupa angka, asalkan cara ujinya jelas dan hasilnya sama oleh orang berbeda.

Jangka sorong bisa menekan permukaan lilin yang lunak. Tulis cara memegangnya, misalnya menyentuh tanpa menekan, dan ukur saat lilin sudah dingin. Suhu ruang memengaruhi kekerasan, jadi catat kalau hari sangat panas.

### Alat bantu sederhana

**Gauge** adalah alat periksa lolos atau tidak lolos tanpa membaca angka. Contoh: papan dengan dua lubang, lilin harus bisa masuk lubang 39 mm dan tidak boleh melewati lubang 37 mm. Atau balok dengan dua garis tinggi. Alat seperti ini cepat, tahan banting, dan bisa dipakai karyawan tanpa latihan panjang. Kekurangannya, kamu kehilangan data variabel. Kombinasikan: gauge untuk semua batang, pengukuran angka untuk beberapa sampel.

## 2.7 Spesifikasi Waktu Nyala

Waktu nyala adalah karakteristik yang paling dirasakan pemakai cadangan listrik, sekaligus paling mahal diuji karena lilinnya habis. Pengujian seperti ini disebut **uji destruktif** (destructive test).

### Keselamatan uji

> Uji nyala dilakukan di atas permukaan tidak mudah terbakar, jauh dari tirai, kertas, dan bahan baku, di tempat tanpa angin kencang, dan selalu diawasi. Sediakan alat pemadam yang sesuai untuk api lilin cair; jangan menyiram lilin cair yang terbakar dengan air. Prosedur darurat ada di OPS1 bab 8.

### Cara uji yang bisa diulang

Kalau setiap orang menguji dengan cara berbeda, hasilnya tidak bisa dibandingkan. Tulis:

1. Panjang sumbu yang dipangkas sebelum dinyalakan.
2. Suhu ruang perkiraan dan ada tidaknya angin.
3. Tempat lilin dan alas.
4. Cara mencatat waktu mulai dan waktu padam.
5. Apa yang diamati: tinggi api, asap, tetesan, padam sendiri.

Standar keselamatan lilin juga ada di tingkat internasional, misalnya standar ASTM tentang keselamatan kebakaran lilin. Cek versi terbaru kalau kamu menjual ke pasar yang mensyaratkannya.

### Uji penuh dan uji singkat

**Uji penuh** dibakar sampai habis. Paling jujur tetapi memakan waktu lama. **Uji singkat** menimbang lilin, membakarnya selama waktu tertentu, lalu menimbang lagi.

```
Laju bakar (g/jam) = berat hilang / lama nyala
Perkiraan waktu nyala = berat bahan yang bisa terbakar / laju bakar
```

Contoh ilustrasi terpisah untuk lilin 60 g: setelah 1,5 jam berat turun 12 g.

```
Laju bakar = 12 g / 1,5 jam = 8 g per jam
```

Kalau dari uji penuh sebelumnya diketahui sekitar 90% berat terbakar (sisanya menempel di dasar), maka bahan yang bisa terbakar 54 g dan perkiraan waktunya 6,75 jam.

Uji singkat hanya perkiraan. Laju bakar bisa berubah dari awal sampai akhir, misalnya karena sumbu memanjang atau kolam lilin cair membesar. Kalibrasi dengan uji penuh secara berkala.

### Menulis batas waktu nyala

Misalkan pelanggan cadangan listrik mengharapkan satu batang cukup untuk satu malam, dan spesifikasi ilustrasinya "minimal 8 jam". Lima batang diuji penuh, hasilnya (jam): 8,4; 8,1; 7,6; 8,8; 8,3.

```
Rata-rata = 41,2 / 5 = 8,24 jam
Terendah  = 7,6 jam
```

Rata-rata di atas 8 jam, tetapi satu batang gagal. Kalau janji di kemasan adalah "nyala 8 jam", pembeli batang itu kecewa. Kamu punya dua pilihan jujur: perbaiki proses sampai batang terendah pun memenuhi, atau ubah janji menjadi angka yang benar-benar bisa dipenuhi. Menaruh angka rata-rata di label sebagai janji adalah jebakan.

Dengan lima batang, kesimpulanmu masih lemah. Uji lagi dari batch yang lain sebelum menetapkan klaim.

## 2.8 Definisi Operasional

**Definisi operasional** adalah penjelasan yang cukup rinci sehingga dua orang yang mengikutinya mendapat hasil yang sama. Istilah ini ditekankan Deming: tanpa definisi operasional, kata seperti "rata", "bersih", atau "tidak retak" tidak punya arti yang bisa dipakai bersama.

Perbaiki spesifikasi yang kabur:

| Kabur | Lebih operasional |
|---|---|
| Lilin harus lurus | Ditempelkan pada papan tegak, celah terbesar antara lilin dan papan maksimal 3 mm |
| Berat harus pas | 195 sampai 205 g pada timbangan resolusi 1 g, ditimbang tanpa kemasan setelah dingin 12 jam |
| Bungkus rapi | Tidak ada sobekan, lipatan menutup seluruh ujung, label menghadap depan dan miring tidak lebih dari 5 mm |
| Warna harus sama | Di antara contoh batas muda dan tua, di bawah lampu meja periksa |

Uji definisimu dengan orang yang belum pernah melihatnya. Kalau ia bertanya, berarti definisinya belum selesai. Untuk definisi cacat dan contoh foto cacat, lihat bab 3.

## 2.9 Apakah Alat Ukurmu Bisa Dipercaya

Sebelum menuduh produk, pastikan pengukuran. Selisih antar pengukuran bisa datang dari lilinnya, alatnya, atau orangnya.

### Resolusi

**Resolusi** adalah langkah terkecil yang bisa dibaca alat. Aturan praktis yang umum: resolusi sebaiknya sekitar sepersepuluh dari lebar toleransi atau lebih halus.

```
Toleransi berat = 10 g  -> resolusi 1 g
Toleransi diameter = 2 mm (37 sampai 39) -> resolusi 0,2 mm atau lebih halus
```

Timbangan dapur yang hanya membaca kelipatan 5 g tidak cukup untuk batas 195 sampai 205 g.

### Akurasi, presisi, dan kalibrasi

**Akurasi** adalah seberapa dekat bacaan dengan nilai sebenarnya. **Presisi** adalah seberapa dekat bacaan satu sama lain. Timbangan bisa presisi tetapi tidak akurat: selalu membaca 3 g lebih berat secara konsisten. **Kalibrasi** adalah memeriksa alat terhadap acuan yang diketahui.

Cek harian sederhana: taruh anak timbangan atau benda acuan, catat bacaan. Kalau menyimpang lebih dari batas yang kamu tentukan (misalnya 1 g), jangan dipakai untuk memutuskan sampai dibetulkan. Untuk timbangan yang dipakai dalam perdagangan, cek aturan terbaru tentang tera.

### Pengulangan dan antarpengukur

**Repeatability** adalah variasi ketika satu orang mengukur benda yang sama berulang kali. **Reproducibility** adalah variasi antar orang.

Contoh ilustrasi: satu batang ditimbang 10 kali oleh satu orang:

```
200 200 201 200 199 200 200 201 200 199
Rata-rata = 200,0 g
Rentang   = 201 - 199 = 2 g
```

Rentang 2 g terhadap toleransi 10 g berarti seperlima lebar toleransi habis oleh alat dan cara mengukur. Cari sebabnya: meja bergoyang, kipas angin, atau baterai lemah.

Untuk antarpengukur, dua orang mengukur diameter lima batang yang sama (mm, ilustrasi):

| Batang | Penilai A | Penilai B | Selisih |
|---|---|---|---|
| 1 | 38,0 | 38,4 | 0,4 |
| 2 | 37,6 | 38,1 | 0,5 |
| 3 | 38,3 | 38,6 | 0,3 |
| 4 | 37,2 | 37,8 | 0,6 |
| 5 | 38,8 | 39,3 | 0,5 |

```
Rata-rata selisih = (0,4 + 0,5 + 0,3 + 0,6 + 0,5) / 5 = 0,46 mm
```

B selalu membaca lebih besar. Ini bukan acak; kemungkinan cara menjepit berbeda. Batang 5 lolos menurut A (38,8) dan gagal menurut B (39,3). Sepakati cara ukur sebelum menyalahkan produk.

### Daerah ragu

Karena alat punya ketidakpastian, barang yang dekat batas bisa salah diputus. Salah satu cara adalah **pita pengaman** (guard band): batas internal sedikit lebih ketat daripada batas pelanggan. Misalnya batas pelanggan 195 sampai 205 g, batas internal 196 sampai 204 g. Barang di antara keduanya diperiksa ulang. Konsekuensinya, lebih banyak barang diperiksa ulang. Itu biaya yang harus sebanding dengan risikonya.

## 2.10 Sampel: Berapa yang Diperiksa

Memeriksa semua batang pada semua karakteristik terlalu mahal, dan uji nyala penuh tidak mungkin untuk semua. Pilih berdasarkan risiko:

| Karakteristik | Pilihan wajar (ilustrasi) | Alasan |
|---|---|---|
| Retak, sumbu keluar dari badan | Semua batang, saat merapikan | Cepat dilihat, risiko tinggi |
| Berat | 5 batang per batch | Cepat, memberi data variabel |
| Diameter dan tinggi | 3 batang per batch | Cetakan relatif stabil |
| Warna | 2 batang per batch dan setiap ganti bahan | Dipengaruhi takaran dan bahan |
| Waktu nyala | 1 sampai 2 batang per minggu per produk | Merusak, lama |

Ambil sampel secara acak dari berbagai cetakan dan urutan tuang, bukan hanya yang paling dekat tangan atau yang paling bagus. Sampel 5 batang tidak menjamin semua batang lolos. Sampel hanya memberi sinyal. Perlakukan hasil gagal sebagai alasan memperluas pemeriksaan.

## 2.11 Standar: Internal, Pelanggan, Nasional, Regulasi

Kata "standar" dipakai untuk beberapa hal berbeda.

| Jenis | Siapa yang membuat | Sifat |
|---|---|---|
| Spesifikasi internal | Usahamu sendiri | Bisa diubah dengan versi baru |
| Persyaratan pelanggan | Pembeli atau kontrak | Wajib untuk pesanan itu |
| Standar nasional atau internasional | Badan standar, misalnya BSN untuk SNI, ISO, ASTM | Sukarela atau wajib tergantung aturan |
| Regulasi | Pemerintah | Wajib, melanggar ada sanksinya |

Apakah lilin di Indonesia punya SNI yang berlaku dan apakah wajib, jangan ditebak. Cek aturan terbaru lewat Badan Standardisasi Nasional (BSN) dan instansi terkait. Hal yang sama untuk label, klaim keamanan, dan berat bersih.

**ISO 9001** adalah standar sistem manajemen mutu. Ia mengatur cara organisasi mengelola mutu, bukan seberapa bagus lilinnya. Sertifikasi butuh biaya dan disiplin dokumentasi. Untuk pabrik kecil, mengambil kebiasaan dasarnya (dokumen terkendali, catatan, tindakan perbaikan) bisa dilakukan lebih dulu tanpa sertifikasi.

### Kendali versi

Spesifikasi yang berubah tanpa catatan menimbulkan kekacauan. Tulis nomor versi, tanggal berlaku, apa yang berubah, alasan, dan siapa yang menyetujui. Tarik lembar lama dari area kerja. Kalau Pak Hasan mengubah takaran, lembarnya berubah juga; kalau tidak, pabrik punya dua kebenaran.

## 2.12 Lembar Spesifikasi Satu Halaman

Gabungkan semuanya. Contoh ilustrasi:

**Pelita Jaya, Lilin Batang Merah 200 g, Versi 1, berlaku sejak tanggal disetujui**

| Karakteristik | Target | Batas | Cara ukur | Sampel | Kalau gagal |
|---|---|---|---|---|---|
| Berat | 200 g | 195 sampai 205 g | Timbangan 1 g, dingin 12 jam, tanpa kemasan | 5 per batch | Timbang 20 tambahan, tahan batch |
| Tinggi | 200 mm | 197 sampai 203 mm | Penggaris baja, meja rata | 3 per batch | Periksa cetakan dan pemotongan |
| Diameter | 38 mm | 37 sampai 39 mm | Jangka sorong tanpa menekan, 3 titik | 3 per batch | Periksa cetakan |
| Kelurusan | 0 mm | Maks. 3 mm | Papan tegak | 3 per batch | Pisahkan |
| Posisi sumbu | Di pusat | Maks. 2 mm | Ukur di ujung atas | Semua, sekilas | Kerjakan ulang |
| Warna | Contoh target | Antara contoh muda dan tua | Lampu meja periksa, latar putih | 2 per batch | Tahan, periksa takaran |
| Waktu nyala | Di atas 20 jam | Minimal 20 jam | Uji penuh diawasi | 1 per minggu | Hentikan klaim, uji ulang |

Pemeriksa: karyawan cetak. Peninjau mingguan: Dina. Perubahan resep disetujui: Pak Hasan. Catatan hasil disimpan per nomor batch (OPS1 bab 1 membahas kartu batch).

Angka 20 jam di baris terakhir hanya contoh untuk lilin 200 g pada lembar ini, dan tidak sama dengan contoh 8 jam di bagian 2.7 yang merupakan ilustrasi terpisah.

## 2.13 Spesifikasi di Studio Kanvas

Di usaha software dan media, keluhan kabur sama seringnya. Studio Kanvas (fiktif) mengubahnya seperti ini.

| Keluhan | Spesifikasi terukur (ilustrasi) |
|---|---|
| "Aplikasinya lambat" | 95% pembukaan halaman utama selesai dalam 3 detik pada jaringan seluler yang ditentukan |
| "Sering error" | Kurang dari 1 kegagalan per 1.000 transaksi simpan dalam seminggu |
| "Revisinya lama" | Perbaikan kecil selesai maksimal 2 hari kerja sejak diterima |
| "Artikelnya asal" | Setiap angka dan nama punya sumber yang dicatat, dicek orang kedua sebelum tayang |

Perhatikan unsur yang sama: ukuran, batas, kondisi, dan cara periksa. "Cepat" tanpa menyebut jaringan dan persentase kunjungan bisa diperdebatkan selamanya.

## 2.14 Contoh Terpandu: Dari "Padam Sendiri" sampai Lembar Spesifikasi

Sekarang satu contoh utuh, dari keluhan sampai spesifikasi. Semua angka ilustrasi terpisah.

**Langkah 1: tulis keluhan apa adanya.** "Lilinnya suka padam sendiri di tengah jalan, padahal masih panjang."

**Langkah 2: perjelas kejadiannya.** Dina bertanya berapa lama setelah dinyalakan padam, di mana dipakai, dan apa yang terlihat sebelum padam. Jawabannya: sekitar setelah satu jam, di ruangan tanpa kipas, dan sumbunya tampak tenggelam dalam cairan lilin.

**Langkah 3: turunkan karakteristik.** Penggerak yang mungkin: ukuran sumbu terlalu kecil, posisi sumbu miring, campuran yang menghasilkan banyak cairan, atau sumbu yang lembap. Karakteristik terukur yang bisa diperiksa: posisi sumbu dari pusat (mm), diameter atau nomor sumbu yang dipakai, panjang sumbu yang menonjol sebelum dinyalakan, dan hasil uji nyala.

**Langkah 4: tulis spesifikasi sementara.**

| Karakteristik | Batas sementara | Cara ukur |
|---|---|---|
| Jenis sumbu | Sesuai lembar resep versi berlaku | Cocokkan label gulungan dengan lembar |
| Panjang sumbu menonjol | 8 sampai 10 mm | Penggaris di meja rapikan |
| Posisi sumbu | Maksimal 2 mm dari pusat | Ukur di ujung atas |
| Uji nyala | Tidak padam sendiri selama 2 jam di ruang tenang | 3 batang per batch uji coba, diawasi |

**Langkah 5: uji spesifikasinya.** Apakah batang yang dikeluhkan memang gagal di salah satu baris? Kalau batang yang padam ternyata lolos semua baris, spesifikasi belum menangkap penyebabnya. Itu informasi penting, bukan kegagalan. Lanjutkan ke pencarian akar masalah (bab 5).

**Langkah 6: tulis statusnya.** "Versi 1, uji coba, berlaku untuk lilin merah 200 g, ditinjau setelah empat minggu." Tanda uji coba membuat orang merasa boleh memberi masukan, dan membuatmu tidak malu mengubahnya.

Perhatikan bahwa Dina tidak langsung mengganti sumbu. Mengganti sumbu mengubah cara lilin terbakar dan bisa menambah risiko, sehingga perlu uji yang hati-hati (bab 8).

## 2.15 Spesifikasi Bahan Masuk

Produk jadi tidak bisa lebih konsisten daripada bahannya. Spesifikasi juga perlu untuk bahan yang dibeli, yang disebut **incoming specification**. Ini melengkapi master data supplier di OPS1 bab 9.

| Bahan | Yang diperiksa saat datang (contoh) | Kalau tidak sesuai |
|---|---|---|
| Parafin atau lilin dasar | Berat diterima sesuai nota, warna dan bau normal, kemasan utuh, nomor lot dicatat | Pisahkan, hubungi supplier sebelum dipakai |
| Sumbu | Jenis dan nomor sesuai pesanan, gulungan kering | Jangan dipakai sampai jelas |
| Pewarna | Nama dan kode sama dengan yang di resep, kemasan tersegel | Uji kecil sebelum dipakai |
| Kemasan | Ukuran cocok dengan produk, tidak cacat cetak | Sortir atau kembalikan |

Tiga hal yang perlu diingat:

1. **Catat nomor lot.** Kalau warna tiba-tiba berubah, kamu bisa melihat apakah bahan baru masuk pada hari itu.
2. **Jangan hanya percaya nama dagang.** Supplier bisa mengganti asal bahan dengan nama yang sama. Sepakati untuk diberi tahu kalau ada perubahan.
3. **Sesuaikan dengan risiko.** Pewarna dan sumbu yang berpengaruh besar pada hasil layak diperiksa lebih teliti daripada karton luar.

Kalau supplier memberi lembar data bahan, simpan bersama spesifikasimu. Titik leleh atau sifat lain yang tertulis di sana bisa membantu menjelaskan perbedaan antar kiriman, tetapi verifikasi dengan percobaan sendiri.

## 2.16 Dua Jenis Salah Putus

Setiap pemeriksaan bisa salah dengan dua cara.

| Keputusan | Barang sebenarnya baik | Barang sebenarnya cacat |
|---|---|---|
| Diloloskan | Benar | Salah terima (pelanggan menanggung) |
| Ditolak | Salah tolak (pabrik menanggung) | Benar |

Salah terima menambah kegagalan eksternal. Salah tolak menambah kegagalan internal: barang baik dilelehkan ulang. Memperketat batas internal mengurangi salah terima tetapi menambah salah tolak. Mana yang lebih diutamakan tergantung akibatnya: untuk cacat yang menyangkut keselamatan, salah terima jauh lebih berbahaya.

Contoh ilustrasi: dari 100 batang yang diperiksa visual, 6 ditolak. Saat ditinjau bersama Pak Hasan, 2 di antaranya ternyata masih baik. Tingkat salah tolak di antara yang ditolak adalah 2 dari 6, sekitar 33%. Itu tanda batas visualnya perlu diperjelas dengan contoh batas, bukan tanda pemeriksanya ceroboh.

### Melatih pemeriksa

Spesifikasi di kertas tidak bekerja kalau pemakainya tidak dilatih. Latihan sederhana:

1. Tunjukkan lembar dan contoh batas, jelaskan alasan di balik tiap batas.
2. Praktik bersama 10 sampai 20 batang, bandingkan putusan.
3. Biarkan karyawan menilai sendiri, lalu periksa hasilnya tanpa menegur di depan orang lain.
4. Ulangi setelah satu minggu dan setelah setiap perubahan versi.
5. Catat pertanyaan yang muncul. Sering kali pertanyaan itu menunjukkan bagian lembar yang kabur.

Jelaskan alasannya. Karyawan yang tahu bahwa diameter dibatasi karena lilin harus masuk tempat lilin pelanggan akan lebih teliti daripada yang hanya disuruh patuh pada angka.

## 2.17 Kapan Spesifikasi Harus Diubah

Spesifikasi adalah dokumen hidup, tetapi tidak boleh berubah diam-diam. Alasan yang sah untuk mengubahnya:

- Pelanggan baru atau pemakaian baru dengan kebutuhan berbeda.
- Keluhan muncul pada barang yang lolos, artinya batas tidak menangkap masalah.
- Barang yang ditolak ternyata diterima pelanggan tanpa masalah, artinya batas terlalu ketat.
- Bahan, supplier, cetakan, atau proses berganti.
- Aturan atau standar yang berlaku berubah (cek aturan terbaru secara berkala).

Alasan yang tidak sah: "bulan ini banyak yang tidak lolos, longgarkan saja". Kalau banyak yang tidak lolos, itu sinyal proses, dan mengubah garisnya hanya menyembunyikan masalah.

Setiap perubahan dicatat: versi lama, versi baru, tanggal, alasan, siapa yang menyetujui, dan bagaimana stok yang sudah jadi diperlakukan. Poin terakhir sering terlupa. Barang yang dibuat dengan versi lama tidak otomatis cacat, tetapi perlu keputusan yang jelas.

## 2.18 Menjaga Lembar Tetap Dipakai

Banyak lembar spesifikasi bagus berakhir di laci. Penyebabnya biasanya praktis: terlalu panjang, hurufnya kecil, disimpan jauh dari meja kerja, atau meminta pencatatan yang tidak sempat dilakukan. Beberapa kebiasaan membantu:

- Tempel satu lembar per produk di titik pemeriksaan, lindungi dari tetesan lilin.
- Letakkan alat ukur dan contoh batas di tempat yang sama dengan lembarnya.
- Pisahkan yang wajib diperiksa setiap batch dari yang diperiksa mingguan.
- Sediakan kolom hasil yang bisa diisi dalam beberapa detik, dengan nomor batch.
- Tinjau bersama setiap minggu selama sepuluh menit: apa yang gagal, apa yang membingungkan, apa yang tidak sempat diisi.

Kalau sebuah baris tidak pernah menemukan masalah dan tidak pernah dipakai untuk memutuskan apa pun, pertimbangkan mengurangi frekuensinya. Baris yang menyangkut keselamatan tidak dihapus hanya karena jarang gagal. Lembar yang pendek dan sungguh dipakai lebih berharga daripada lembar lengkap yang diisi mundur pada sore hari dari ingatan.

Cara sederhana menguji apakah lembar itu hidup: datang tanpa pemberitahuan, ambil satu catatan batch minggu lalu, dan telusuri hasilnya. Kalau ada angka di luar batas, apa yang dilakukan saat itu? Kalau jawabannya "tidak ada", perbaiki bagian keputusannya sebelum menambah ukuran baru.

## 2.19 Pelajaran dari Mars Climate Orbiter

Pada 1999, NASA kehilangan wahana Mars Climate Orbiter saat memasuki orbit Mars. Penyelidikan menemukan bahwa satu bagian perangkat lunak di darat menghasilkan data dorongan dalam satuan imperial, sedangkan bagian lain mengharapkan satuan metrik. Kedua tim bekerja dengan angka yang tampak masuk akal, tetapi artinya berbeda, dan ketidakcocokan itu tidak tertangkap.

Pelajarannya kecil tetapi berlaku di bengkel mana pun: spesifikasi harus menyebut satuan dan kondisi, dan serah terima antar orang atau antar sistem harus diperiksa. Di pabrik lilin, "satu sendok pewarna" dan "1,2 gram pewarna per kg parafin" tidak sama. Sendok siapa, penuh atau rata, dan untuk berapa kg?

## Studi Kasus: Pesanan Lilin Acara

Semua angka adalah **angka ilustrasi terpisah**.

Sebuah penyelenggara acara (fiktif) memesan 500 batang lilin putih untuk satu acara malam. Permintaannya lewat pesan singkat: "Yang tahan lama ya, sama semua, jangan miring." Pak Hasan menjawab, "Siap." Tiga hari sebelum acara, sampel dikirim dan penyelenggara berkata, "Kok tingginya beda-beda, dan apinya ada yang cepat habis."

Dina menulis ulang permintaan menjadi usulan spesifikasi dan mengirimkannya untuk disetujui:

| Permintaan | Usulan |
|---|---|
| Tahan lama | Menyala minimal 5 jam dalam ruangan tanpa angin |
| Sama semua | Tinggi 150 mm, 148 sampai 152 mm; warna sesuai contoh putih yang dipegang kedua pihak |
| Jangan miring | Celah maksimal 3 mm pada papan tegak |

Penyelenggara menjawab bahwa acara berlangsung empat jam di ruang ber-AC, dan yang paling penting adalah tinggi yang tampak sejajar saat dipajang berderet. Ternyata batas waktu nyala boleh longgar, sedangkan tinggi harus lebih ketat: 149 sampai 151 mm.

Dina memeriksa 30 batang: 19 berada dalam 149 sampai 151 mm, 26 dalam 148 sampai 152 mm, dan seluruhnya menyala lebih dari 5 jam pada uji tiga batang.

```
Lolos batas ketat  = 19 / 30 = 63,3%
Lolos batas longgar = 26 / 30 = 86,7%
```

Untuk memenuhi 500 batang dengan batas ketat, penyaringan saja berarti membuat sekitar 500 / 0,633 = 790 batang, atau perlu cara lain, misalnya meratakan dasar dengan alat pemotong yang bisa disetel.

**Pertanyaan diskusi:** Apa yang seharusnya dilakukan sebelum Pak Hasan menjawab "siap"? Bagaimana membagi biaya pengetatan batas dengan pelanggan? Apakah cukup menguji tiga batang untuk klaim waktu nyala? Tindakan proses apa yang akan kamu coba lebih dulu?

## Kesalahan Umum

- **Menulis batas tanpa cara ukur.** Dua orang akan mendapat dua hasil.
- **Menyalin batas dari orang lain.** Kebutuhan pelanggan dan kemampuan prosesmu berbeda.
- **Menyamakan rata-rata lolos dengan semua lolos.** Periksa sebaran.
- **Menetapkan batas dari apa yang sekarang dihasilkan.** Spesifikasi menjadi pembenaran, bukan tujuan.
- **Memakai alat yang resolusinya terlalu kasar.** Keputusan jadi kebetulan.
- **Menilai warna di cahaya berubah-ubah.**
- **Mengklaim waktu nyala dari rata-rata atau dari satu batang.**
- **Menganggap standar internal memenuhi aturan pemerintah.** Cek aturan terbaru.
- **Mengubah spesifikasi lewat ucapan lisan.** Tulis versi baru.

## Rangkuman

Keluhan menjadi berguna ketika diturunkan menjadi karakteristik terukur yang menentukan kebutuhan pelanggan (CTQ). Ada karakteristik produk dan proses, serta data variabel, atribut, dan penilaian bertingkat. Spesifikasi lengkap memuat target, batas, cara ukur, sampel, keputusan, pemilik, dan versi. Target adalah tujuan, batas adalah pagar.

Batas ditetapkan dari kebutuhan pemakai, kemampuan proses, dan biaya. Rata-rata yang baik bisa menyembunyikan barang di luar batas. Warna memakai contoh fisik dengan kondisi penilaian yang tetap, bentuk dipecah menjadi beberapa karakteristik, dan waktu nyala diuji dengan cara yang tertulis dan aman.

Alat ukur harus cukup halus, akurat, dan diperiksa. Pengulangan dan perbedaan antarpengukur perlu diketahui sebelum menilai produk. Standar internal, persyaratan pelanggan, standar nasional, dan regulasi adalah hal berbeda, dan yang menyangkut hukum harus dicek versi terbarunya.

## Glosarium

- **CTQ** (critical to quality): karakteristik terukur penentu terpenuhinya kebutuhan.
- **Spesifikasi**: persyaratan tertulis beserta cara memeriksanya.
- **LSL dan USL**: batas spesifikasi bawah dan atas.
- **Toleransi**: lebar antara kedua batas.
- **Definisi operasional**: penjelasan yang membuat orang berbeda mendapat hasil sama.
- **Resolusi**: langkah terkecil yang terbaca alat.
- **Akurasi**: kedekatan bacaan dengan nilai sebenarnya.
- **Presisi**: kedekatan bacaan berulang satu sama lain.
- **Repeatability**: variasi ukur oleh satu orang pada benda yang sama.
- **Reproducibility**: variasi ukur antar orang.
- **Guard band**: batas internal yang lebih ketat daripada batas pelanggan.
- **Uji destruktif**: pengujian yang menghabiskan atau merusak barang.
- **Gauge**: alat periksa lolos atau tidak lolos.

## Soal Latihan

### Bagian A: Konsep

1. Ubah keluhan "lilinnya gampang rusak di toko" menjadi dua karakteristik terukur beserta cara ukurnya.
2. Apa bedanya karakteristik produk dan karakteristik proses? Beri masing-masing satu contoh.
3. Mengapa rata-rata berat yang tepat target belum berarti produk sesuai spesifikasi?
4. Jelaskan perbedaan akurasi dan presisi dengan contoh timbangan.
5. Mengapa foto tidak cukup sebagai patokan warna?
6. Apa bedanya spesifikasi internal dan regulasi?

### Bagian B: Hitungan

**B1.** Spesifikasi berat 150 g, batas 146 sampai 154 g. Hasil 12 batang (g): 149, 152, 155, 150, 147, 151, 145, 153, 156, 150, 148, 152. Hitung rata-rata, rentang, jumlah di luar batas, dan persen lolos.

**B2.** Lilin 60 g dibakar 1,5 jam dan turun 12 g. Sekitar 90% berat bisa terbakar. Klaim kemasan "minimal 7 jam". Hitung perkiraan waktu nyala dan nilai klaimnya.

**B3.** Diameter 38 mm dengan batas 37,5 sampai 38,5 mm. Berapa resolusi alat yang disarankan dengan aturan sepersepuluh? Apakah penggaris berskala 1 mm cukup?

**B4.** Dari 400 batang diperiksa, 18 di bawah LSL dan 7 di atas USL. Hitung persen sesuai spesifikasi dan persen tiap sisi.

**B5.** Target berat 200 g. Rata-rata hasil saat ini 204 g, produksi 5.000 batang, harga bahan Rp 30.000 per kg. Setelah sebaran diperkecil, rata-rata bisa diturunkan menjadi 201 g. Hitung penghematan bahan.

### Bagian C: Kasus

**C1.** Pabrik Lilin Harapan (fiktif) menetapkan batas berat 190 sampai 210 g karena "hasil kami memang segitu". Pelanggan hotel mengeluh lilinnya terlihat tidak sama. Kritik cara penetapan batas itu dan usulkan langkah memperbaikinya.

**C2.** Dua karyawan sering berbeda pendapat soal warna. Susun prosedur penilaian warna satu halaman, termasuk cara menangani kasus ragu dan cara memeriksa apakah prosedurmu membuat penilaian lebih seragam.

## Tugas Lapangan: Lembar Spesifikasi Pertama

Waktu dua sampai tiga minggu.

1. Pilih satu produk yang paling banyak dijual.
2. Ambil daftar kebutuhan dari tugas bab 1, turunkan menjadi minimal empat karakteristik.
3. Tanyakan pada ayahmu nilai yang ia anggap baik dan alasannya. Catat kalimatnya, lalu terjemahkan menjadi angka atau contoh fisik bersama.
4. Ukur 20 batang untuk berat dan dua karakteristik lain. Hitung rata-rata, rentang, dan jumlah di luar batas sementara.
5. Lakukan uji ulang timbangan (10 kali pada satu batang) dan uji antarpengukur dengan satu orang lain.
6. Buat tiga contoh warna fisik.
7. Susun lembar spesifikasi satu halaman versi 1, tandai "uji coba", lalu minta satu orang yang belum terbiasa memakainya. Perbaiki setiap titik yang ia tanyakan.

Kirim lembar, data mentah, dan catatan perubahan kepada Claude sebagai dosen. Sertakan satu hal yang belum berhasil kamu ubah menjadi ukuran.

## Bacaan Lanjutan

- W. Edwards Deming, *Out of the Crisis*. Termasuk pembahasan definisi operasional.
- Douglas C. Montgomery, *Introduction to Statistical Quality Control*. Spesifikasi, pengukuran, dan bahan untuk bab 4.
- Genichi Taguchi, Subir Chowdhury, dan Yuin Wu, *Taguchi's Quality Engineering Handbook*. Referensi lanjutan tentang fungsi kerugian.

Di bab 3 kamu akan memakai spesifikasi ini sebagai patokan untuk mengumpulkan data cacat: check sheet, definisi cacat, sampel foto, dan Pareto chart.
