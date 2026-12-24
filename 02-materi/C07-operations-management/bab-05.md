# Bab 5. Manajemen Kualitas

> C07 Operations Management. Lanjutan bab 4. Siapkan buku catatan, satu wadah untuk menampung lilin cacat, timbangan digital kecil, dan spreadsheet. Semua angka contoh adalah angka ilustrasi terpisah, bukan data usahamu.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Mendefinisikan mutu dan cacat sehingga dua orang yang berbeda menilai batang yang sama dengan cara yang sama.
2. Menghitung biaya mutu dan menjelaskan mengapa mencegah biasanya lebih murah daripada memperbaiki.
3. Mengumpulkan data cacat dengan check sheet, lalu menentukan prioritas dengan diagram Pareto.
4. Menelusuri sebab masalah dengan fishbone diagram dan teknik 5 why, lalu mengujinya dengan data.
5. Membedakan variasi biasa dari tanda masalah, lalu membuat control chart sederhana.
6. Menjalankan satu siklus PDCA sampai selesai, termasuk memutuskan apakah perubahan dipertahankan.

Kalau di akhir bab kamu bisa menjawab "cacat apa yang paling sering, kira-kira mengapa, dan apa yang sudah dicoba", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Bab ini lebih banyak praktik daripada teori. Baca 5.1 sampai 5.4, lalu langsung mulai mencatat cacat selama satu sampai dua minggu sambil melanjutkan bacaan. Data yang kamu kumpulkan dipakai untuk latihan Pareto, fishbone, dan control chart. Alokasikan dua sampai tiga minggu.

Satu pesan sejak awal: kalau orang takut disalahkan, data cacatmu akan bohong. Sebelum mencatat, jelaskan bahwa yang dicari adalah kelemahan proses, bukan orang yang lalai.

## 5.1 Apa Itu Mutu

Tanyakan kepada tiga orang apa itu lilin yang bagus, dan kamu mungkin mendapat tiga jawaban. Pembeli eceran bilang harum dan cantik. Penjual perlengkapan ibadah bilang warnanya sama dari bulan ke bulan dan tidak mudah patah. Orang produksi bilang permukaannya rata. Semuanya benar, dari sudut masing-masing.

Ada dua cara pandang yang perlu kamu pegang sekaligus.

- **Kesesuaian dengan spesifikasi** (conformance to specification): produk sesuai dengan ukuran, berat, warna, dan kriteria yang sudah ditetapkan.
- **Cocok untuk dipakai** (fitness for use): produk benar-benar memenuhi kebutuhan pemakainya.

Keduanya bisa berbeda. Lilin yang beratnya persis 50 gram dan warnanya sesuai contoh bisa tetap buruk kalau sumbunya terlalu tipis sehingga api mati di tengah jalan. Sebaliknya, lilin dengan sedikit gores di dasar mungkin tidak sesuai contoh, tetapi tidak ada pelanggan yang peduli. Tugas pengelola mutu adalah membuat spesifikasi yang mewakili kebutuhan pemakai, lalu membuat proses yang konsisten memenuhinya.

### Dimensi mutu

David Garvin, peneliti dari Harvard Business School, mengusulkan delapan dimensi mutu. Tidak semuanya sama penting untuk setiap produk, tetapi daftar ini membantu supaya kamu tidak hanya melihat satu sisi.

| Dimensi | Arti | Contoh untuk lilin |
|---|---|---|
| Performance | Fungsi utama | Menyala stabil, terang cukup |
| Features | Tambahan di luar fungsi utama | Aroma, wadah |
| Reliability | Tidak gagal saat dipakai | Sumbu tidak mati sendiri |
| Conformance | Sesuai spesifikasi | Berat, panjang, warna |
| Durability | Lama manfaatnya | Jam nyala |
| Serviceability | Mudah ditangani kalau ada masalah | Penggantian retur cepat |
| Aesthetics | Rasa terhadap tampilan | Permukaan mulus |
| Perceived quality | Kesan dan reputasi | Toko percaya merekmu |

Hubungkan dengan bab 1: dimensi mana yang menjadi **order qualifier** dan mana yang menjadi **order winner**? Untuk segmen penjual perlengkapan ibadah di contoh Pelita Jaya, konsistensi warna dan ukuran mungkin menjadi pembeda, sedangkan menyala dengan baik adalah syarat minimum.

### Mutu desain dan mutu pelaksanaan

**Mutu desain** adalah seberapa baik spesifikasi dirancang. **Mutu pelaksanaan** adalah seberapa setia produksi mengikuti spesifikasi itu. Kalau lilin retak karena resepnya memang menghasilkan retak saat cuaca dingin, mengomeli karyawan tidak akan menolong. Masalahnya di desain. Kalau resepnya sudah benar tetapi takarannya dikira-kira, masalahnya di pelaksanaan.

Keselamatan adalah bagian dari mutu. Cacat seperti sumbu yang terlalu besar, wadah yang tidak tahan panas, atau bahan tambahan yang tidak cocok bisa menyebabkan kebakaran. Perlakukan cacat semacam ini berbeda dari cacat tampilan, dan cek aturan terbaru tentang label serta keselamatan produk yang berlaku untuk usahamu.

## 5.2 Biaya Mutu

Orang sering menganggap mutu itu mahal. Cara berpikir yang lebih berguna datang dari konsep **biaya mutu** (cost of quality), yang mengelompokkan uang yang keluar karena urusan mutu menjadi empat jenis.

| Jenis | Arti | Contoh di pabrik lilin |
|---|---|---|
| Prevention (pencegahan) | Biaya supaya cacat tidak terjadi | Menulis SOP, melatih, membeli timbangan |
| Appraisal (penilaian) | Biaya untuk memeriksa | Waktu inspeksi, uji nyala |
| Internal failure | Cacat ketahuan sebelum sampai pelanggan | Lelehkan ulang, bahan terbuang, waktu kerja dobel |
| External failure | Cacat ketahuan setelah sampai pelanggan | Retur, ongkos kirim ulang, pelanggan hilang |

Dua yang pertama disebut biaya kesesuaian, dua yang terakhir biaya ketidaksesuaian.

Contoh angka ilustrasi terpisah untuk satu bulan:

| Pos | Rincian | Jumlah (Rp) |
|---|---|---|
| Prevention | Latihan singkat dan lembar SOP | 300.000 |
| Appraisal | 30 jam pemeriksaan x Rp 20.000 | 600.000 |
| Internal failure | 600 batang cacat x Rp 2.000 (kerja ulang dan bahan hilang) | 1.200.000 |
| External failure | 3 retur, ganti barang dan ongkos kirim | 900.000 |
| Total | | 3.000.000 |

```
Biaya ketidaksesuaian = 1.200.000 + 900.000 = Rp 2.100.000
Porsi dari total      = 2.100.000 / 3.000.000 = 70%
```

Dua per tiga lebih uang mutu di contoh ini habis untuk menangani kegagalan, bukan mencegahnya. Itu pola yang umum pada usaha yang belum mencatat.

Ada satu hal yang tidak ada di tabel: **kerugian tersembunyi**. Pelanggan yang menerima lilin retak belum tentu retur. Ia mungkin diam, lalu bulan depan membeli dari orang lain. Angka external failure hampir selalu lebih kecil daripada kenyataan.

Kamu mungkin pernah mendengar aturan "1-10-100", yaitu cacat yang dicegah berbiaya 1, ditemukan di dalam 10, dan ditemukan pelanggan 100. Anggap itu ilustrasi arah, bukan hukum. Angkanya berbeda di tiap usaha. Yang bisa dipegang hanya arahnya: makin jauh cacat berjalan sebelum ditemukan, makin mahal.

### Cara memakai biaya mutu

1. Perkirakan keempat pos selama satu bulan. Perkiraan kasar dengan catatan asumsi lebih baik daripada tidak ada.
2. Lihat pos terbesar.
3. Tambah sedikit biaya pencegahan pada penyebab pos terbesar.
4. Ukur lagi bulan berikutnya.

Kalau kamu menambah Rp 400.000 untuk pencegahan dan internal failure turun dari Rp 1.200.000 menjadi Rp 500.000, penghematan bersihnya Rp 300.000 per bulan, belum menghitung pelanggan yang tidak jadi kecewa.

## 5.3 Mendefinisikan Cacat

Sebelum menghitung, sepakati dulu apa yang dihitung. **Definisi operasional** adalah penjelasan yang cukup jelas sehingga orang baru bisa memakainya tanpa bertanya.

Buruk: "Lilin retak dihitung cacat."

Lebih baik: "Cacat retak: ada garis retak yang terlihat dari jarak sepanjang lengan di bawah lampu ruang, atau garis retak yang terasa oleh kuku, pada bagian mana pun selain dasar."

### Tingkat keparahan

| Tingkat | Arti | Contoh | Tindakan |
|---|---|---|---|
| Kritis | Membahayakan pemakai | Sumbu keluar dari sisi badan lilin, wadah retak | Tahan seluruh batch, cari sebab, periksa stok jadi |
| Mayor | Pemakai kemungkinan komplain atau tidak bisa pakai | Patah, warna jelas berbeda | Pisahkan, kerjakan ulang atau buang |
| Minor | Mengurangi tampilan, masih bisa dipakai | Gores halus | Catat, putuskan sesuai pelanggan |

### Contoh batas

Untuk hal yang sulit dijelaskan dengan kata, misalnya warna dan gores, pakai **contoh batas** (limit sample). Ambil dua batang nyata: satu "masih boleh" dan satu "sudah tidak boleh". Simpan di tempat yang terlindung dari panas dan cahaya, beri label dan tanggal, dan ganti berkala karena warna bisa memudar.

Ini juga cara menangkap ilmu yang ada di kepala ayah. Saat Pak Hasan bilang "warnanya kurang", minta ia menunjukkan batang mana yang kurang dan mana yang cukup. Simpan keduanya dan masukkan fotonya ke SOP (bab 4). Foto saja tidak cukup untuk warna, karena kamera dan layar mengubahnya, jadi simpan contoh fisiknya.

### Cacat, unit cacat, dan yield

Bedakan dua hal. **Unit cacat** (defective) adalah batang yang tidak lolos. **Cacat** (defect) adalah satu kekurangan. Satu batang bisa punya dua cacat: retak sekaligus sumbu miring. Kalau kamu mencampur keduanya, jumlah persentase akan kacau.

Di bab 2 kamu sudah mengenal **first pass yield** dan **rolled throughput yield**. Gunakan keduanya untuk menemukan langkah yang paling banyak menghasilkan kegagalan.

## 5.4 Check Sheet

**Check sheet** adalah lembar isian sederhana untuk mengumpulkan data di tempat kejadian dengan tanda hitung. Alat ini sering dianggap remeh, padahal semua alat lain di bab ini bergantung pada kualitas datanya.

Aturan merancangnya:

1. Tentukan pertanyaan yang ingin dijawab. Misalnya: jenis cacat apa yang paling sering, dan pada hari apa?
2. Buat kategori sedikit dan tidak tumpang tindih, sekitar 5 sampai 7, plus "lain-lain".
3. Sediakan kolom konteks: tanggal, batch, warna, orang yang bertugas, cetakan.
4. Buat bisa diisi dengan tangan kotor dalam beberapa detik.
5. Isi saat cacat ditemukan, bukan direkap dari ingatan sore hari.

Contoh satu minggu, angka ilustrasi terpisah, 3.000 batang dicetak (500 per hari):

| Jenis cacat | Sen | Sel | Rab | Kam | Jum | Sab | Total |
|---|---|---|---|---|---|---|---|
| Retak atau berlubang | 9 | 10 | 8 | 14 | 11 | 10 | 62 |
| Warna berbeda | 6 | 5 | 7 | 9 | 6 | 8 | 41 |
| Sumbu miring | 4 | 3 | 5 | 4 | 5 | 4 | 25 |
| Patah atau tergores | 2 | 3 | 1 | 3 | 2 | 3 | 14 |
| Bungkus sobek | 1 | 0 | 1 | 1 | 1 | 1 | 5 |
| Lain-lain | 0 | 1 | 0 | 1 | 0 | 1 | 3 |
| Total | 22 | 22 | 22 | 32 | 25 | 27 | 150 |

Sekarang kamu bisa melihat sesuatu: Kamis lebih tinggi, terutama retak dan warna. Jangan langsung menyimpulkan. Catat di kolom konteks apa yang berbeda pada hari Kamis, lalu lihat minggu berikutnya.

Kalau kategori "lain-lain" lebih besar daripada kategori mana pun, itu tanda kategorimu kurang tepat. Buka isinya dan buat kategori baru.

### Memastikan data bisa dipercaya

Data yang salah lebih berbahaya daripada tidak ada data, karena memberi rasa yakin yang keliru. Sebelum menarik kesimpulan, periksa alat ukur dan orang yang menilai.

Untuk timbangan, taruh benda yang beratnya kamu ketahui di awal hari dan catat hasilnya. Kalau bergeser, semua berat hari itu patut dicurigai. Untuk termometer, tanyakan cara memeriksanya kepada penjual dan jangan memakai alat yang rusak.

Untuk penilaian mata, lakukan uji kesepakatan sederhana. Siapkan 20 batang yang sudah diberi nomor tersembunyi, campuran yang baik, yang jelas cacat, dan yang meragukan. Minta dua orang menilai terpisah, lalu ulangi beberapa hari kemudian dengan urutan diacak.

| Hasil (angka ilustrasi) | Jumlah batang |
|---|---|
| Keduanya bilang baik | 11 |
| Keduanya bilang cacat | 5 |
| Penilai berbeda pendapat | 4 |

Kesepakatan di contoh ini 16 dari 20, atau 80%. Empat batang yang diperdebatkan adalah bahan diskusi paling berharga. Lihat bersama, putuskan, jadikan contoh batas, lalu perbaiki definisinya. Kalau penilaian berbeda-beda, naik turun angka cacat mungkin hanya mencerminkan siapa yang bertugas memeriksa.

Terakhir, buat pencatatan mudah dan aman. Letakkan lembar isian di dekat wadah cacat, bukan di meja kantor. Ucapkan terima kasih ketika ada yang melaporkan cacat. Begitu satu orang dimarahi karena angka buruk, semua orang belajar bahwa angka yang bagus lebih penting daripada angka yang benar.

## 5.5 Diagram Pareto

**Prinsip Pareto** menyatakan bahwa sering kali sebagian kecil sebab menimbulkan sebagian besar akibat. Nama itu diambil dari ekonom Italia Vilfredo Pareto, dan Joseph Juran yang mempopulerkan penerapannya pada mutu dengan ungkapan "vital few". Angka 80/20 hanya kebiasaan menyebut, bukan hukum.

Cara membuatnya:

1. Urutkan kategori dari jumlah terbesar ke terkecil. "Lain-lain" selalu diletakkan paling akhir.
2. Hitung persentase tiap kategori.
3. Hitung persentase kumulatif.
4. Gambar batang untuk jumlah dan garis untuk kumulatif.

| Jenis cacat | Jumlah | Persen | Kumulatif |
|---|---|---|---|
| Retak atau berlubang | 62 | 41,3% | 41,3% |
| Warna berbeda | 41 | 27,3% | 68,7% |
| Sumbu miring | 25 | 16,7% | 85,3% |
| Patah atau tergores | 14 | 9,3% | 94,7% |
| Bungkus sobek | 5 | 3,3% | 98,0% |
| Lain-lain | 3 | 2,0% | 100,0% |

Dua jenis pertama mencakup sekitar 69% seluruh cacat. Itu sasaran pertama. Kalau retak bisa dikurangi separuh, total cacat turun 31 batang, atau sekitar seperlima.

### Pareto dengan uang

Frekuensi bukan satu-satunya ukuran. Cacat yang jarang bisa mahal. Contoh angka ilustrasi terpisah:

| Jenis | Jumlah | Kerugian per batang (Rp) | Total (Rp) |
|---|---|---|---|
| Retak | 62 | 1.500 (bahan dilelehkan lagi) | 93.000 |
| Warna | 41 | 3.000 (sulit dicampur ulang) | 123.000 |
| Sumbu | 25 | 1.800 | 45.000 |
| Patah | 14 | 1.500 | 21.000 |
| Bungkus | 5 | 500 | 2.500 |

Dilihat dari uang, warna melewati retak. Buat Pareto menurut jumlah, biaya, dan keparahan, lalu putuskan dengan ketiganya. Cacat kritis ditangani dulu berapa pun jumlahnya.

### Stratifikasi

**Stratifikasi** artinya memecah data menurut sumber: per warna, per cetakan, per orang, per hari, per pemasok. Kalau 62 retak ternyata 45 dari satu set cetakan tertentu, masalahnya jauh lebih sempit. Itulah sebabnya kolom konteks di check sheet penting.

## 5.6 Fishbone Diagram dan 5 Why

### Fishbone

**Fishbone diagram**, disebut juga diagram Ishikawa (dari Kaoru Ishikawa) atau diagram sebab-akibat, membantu tim mengumpulkan kemungkinan penyebab secara terstruktur. Akibat ditulis di "kepala ikan", lalu cabang tulangnya adalah kelompok sebab. Kelompok yang umum dipakai di manufaktur disebut 6M.

| Kelompok | Pertanyaan | Kemungkinan sebab retak |
|---|---|---|
| Man (orang) | Siapa dan bagaimana bekerja? | Urutan tuang berbeda antar orang |
| Machine (alat) | Alat apa? | Panci panas tidak merata, cetakan penyok |
| Material (bahan) | Bahan apa? | Parafin dari pemasok berbeda |
| Method (metode) | Cara apa? | Suhu tuang dikira-kira, tidak ada tuang tambahan |
| Measurement (pengukuran) | Bagaimana mengukur? | Tidak ada termometer, penilaian "kira-kira" |
| Mother nature (lingkungan) | Kondisi sekitar? | Ruang berangin, malam dingin |

Cara menjalankannya:

1. Tulis akibat secara spesifik: "retak pada lilin putih 50 gram", bukan "mutu jelek".
2. Kumpulkan sebab dari semua yang terlibat. Orang yang mengerjakan tahu hal yang tidak diketahui pemilik.
3. Jangan menghakimi saat mengumpulkan.
4. Tandai 2 sampai 3 sebab yang paling mungkin.
5. **Uji** dengan data. Fishbone hanya daftar dugaan.

Kalimat terakhir itu yang paling sering dilupakan. Diagram yang penuh cabang terasa seperti analisis selesai, padahal belum ada satu pun yang dibuktikan.

### 5 why

**5 why** adalah bertanya "mengapa" berulang sampai menemukan sebab yang bisa ditindak. Teknik ini dikaitkan dengan Toyota. Angka lima bukan aturan.

1. Mengapa lilin retak? Karena mendingin terlalu cepat.
2. Mengapa mendingin terlalu cepat? Karena rak pendingin dekat jendela terbuka.
3. Mengapa diletakkan di sana? Karena rak utama penuh.
4. Mengapa rak utama penuh? Karena lilin jadi menunggu dikemas disimpan di situ.
5. Mengapa menunggu dikemas lama? Karena kemasan sering terlambat disiapkan.

Perbaikan yang muncul bukan "tutup jendela" saja, tetapi "siapkan kemasan sebelum produksi" dan "pisahkan rak pendingin dari rak tunggu". Temuan ini juga menjelaskan antrean 240 menit di peta bab 2.

Hati-hati dengan dua jebakan. Pertama, berhenti di "karena karyawan lalai". Tanyakan lagi: mengapa proses memungkinkan kelalaian itu berakibat? Kedua, rantai yang terlalu rapi. Masalah nyata sering punya beberapa sebab bersamaan.

### Menguji dugaan

Ubah satu hal pada satu waktu dan bandingkan. Misalnya, sepanjang minggu depan setengah batch didinginkan di dekat jendela dan setengah di rak tertutup, dengan resep, orang, dan hari yang sama. Kalau retak di rak tertutup 4 dari 500 dan dekat jendela 21 dari 500, dugaanmu menguat. Kalau keduanya mirip, sebabnya lain.

Alat lain yang berguna adalah **scatter diagram**, yaitu titik-titik yang memetakan dua angka, misalnya suhu ruang dan persentase retak per hari. Kalau titiknya membentuk pola, ada hubungan. Hubungan belum tentu sebab-akibat, karena bisa saja keduanya dipengaruhi hal ketiga. Pendalamannya ada di C05 Statistik & Analitik Bisnis.

## 5.7 Variasi: Biasa atau Ada Masalah

Tidak ada dua batang yang persis sama. Berat berbeda sekian gram, jumlah cacat naik turun dari hari ke hari. Walter Shewhart, yang bekerja di Bell Labs pada 1920-an, membedakan dua sumber variasi.

- **Common cause** (sebab biasa): banyak sebab kecil yang selalu ada dalam proses, seperti sedikit perbedaan tuang, suhu ruang, dan gerak tangan. Prosesnya stabil, hasilnya bisa diprediksi dalam rentang tertentu.
- **Special cause** (sebab khusus): sesuatu yang tidak biasa, misalnya bahan dari pemasok baru, termometer rusak, atau orang pengganti tanpa latihan.

Membedakan keduanya penting karena tindakannya berbeda. Kalau sebab khusus, cari kejadian spesifiknya. Kalau sebab biasa, menegur orang karena satu hari buruk tidak berguna. Kamu harus mengubah prosesnya sendiri.

Kesalahan yang disebut **tampering** terjadi ketika setiap naik turun biasa ditanggapi dengan mengubah setelan. Misalnya hari ini lilin agak berat, takaran dikurangi, besok agak ringan, ditambah lagi. Variasinya malah membesar.

W. Edwards Deming, yang dikenal karena mengajarkan metode mutu statistik kepada industri Jepang setelah Perang Dunia II, sangat menekankan bahwa sebagian besar masalah berasal dari sistem, dan sistem dirancang oleh manajemen. Untuk kamu yang akan menjadi penerus, artinya kalau cacat tinggi, tempat pertama untuk bercermin adalah cara kerja yang kamu biarkan berjalan.

## 5.8 Control Chart

**Control chart** (peta kendali) adalah grafik data berurutan waktu dengan garis tengah dan dua batas kendali. Titik di dalam batas dengan pola acak menandakan proses stabil. Titik di luar batas atau pola tertentu menandakan kemungkinan sebab khusus.

**Batas kendali bukan batas spesifikasi.** Batas kendali dihitung dari data proses: "biasanya proses ini menghasilkan di rentang ini". Batas spesifikasi ditetapkan dari kebutuhan pelanggan: "yang boleh diterima sekian". Jangan pernah menukarnya.

### p-chart untuk proporsi cacat

Dipakai kalau tiap unit hanya dinilai lolos atau cacat. Setiap hari ambil sampel n batang dan hitung proporsi cacat p.

```
p-bar = total cacat / total diperiksa
s     = akar( p-bar x (1 - p-bar) / n )
UCL   = p-bar + 3s
LCL   = p-bar - 3s   (kalau negatif, pakai 0)
```

UCL adalah upper control limit, LCL lower control limit. Contoh ilustrasi terpisah: 200 batang diperiksa tiap hari selama 20 hari, dengan jumlah cacat berikut.

| Hari | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Cacat | 9 | 11 | 8 | 12 | 10 | 7 | 13 | 9 | 10 | 11 |

| Hari | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| Cacat | 8 | 10 | 12 | 24 | 9 | 11 | 10 | 8 | 9 | 9 |

```
Total cacat = 210, total diperiksa = 4.000
p-bar = 210 / 4.000 = 0,0525 (5,25%)
s     = akar(0,0525 x 0,9475 / 200) = 0,0158
UCL   = 0,0525 + 3 x 0,0158 = 0,0998 (9,98%, setara sekitar 19,96 batang)
LCL   = 0,0525 - 3 x 0,0158 = 0,0052 (0,52%)
```

Hari ke-14 dengan 24 cacat (12%) berada di atas UCL. Itu sinyal. Cari apa yang berbeda hari itu. Misalkan ternyata stok sumbu habis dan dipakai sumbu pengganti. Karena sebabnya sudah ditemukan dan bisa dicegah, hitung ulang batas tanpa hari itu:

```
p-bar baru = 186 / 3.800 = 0,0489 (4,89%)
UCL baru   = 0,0947 (sekitar 18,9 batang)
LCL baru   = 0,0032
```

Jangan membuang titik hanya karena mengganggu. Buang hanya kalau sebab khususnya benar-benar ditemukan.

Perhatikan juga apa yang dikatakan chart ini setelah sinyal dibuang: prosesnya stabil di sekitar 4,9%. Stabil bukan berarti baik. Kalau kamu ingin 2%, tidak ada gunanya menunggu hari buruk berikutnya. Proses harus diubah.

### X-bar dan R chart untuk ukuran

Kalau yang diukur angka kontinu seperti berat, pakai dua grafik: **X-bar** untuk rata-rata sampel kecil dan **R** untuk rentangnya (nilai terbesar dikurangi terkecil). Ambil misalnya 5 batang secara berurutan setiap kali.

```
X-double-bar = rata-rata semua rata-rata sampel
R-bar        = rata-rata semua rentang
Batas X-bar  = X-double-bar +/- A2 x R-bar
Batas R      = D4 x R-bar (atas), D3 x R-bar (bawah)
```

Untuk ukuran sampel 5, tabel konstanta baku memberi A2 = 0,577, D3 = 0, D4 = 2,114, dan d2 = 2,326.

Contoh ilustrasi terpisah: berat target 50 gram, sepuluh sampel berisi 5 batang.

| Sampel | Berat (gram) | Rata-rata | Rentang |
|---|---|---|---|
| 1 | 50,1; 49,8; 50,3; 50,0; 49,8 | 50,00 | 0,5 |
| 2 | 49,9; 50,2; 50,4; 49,7; 50,3 | 50,10 | 0,7 |
| 3 | 50,5; 50,0; 49,6; 50,1; 50,3 | 50,10 | 0,9 |
| 4 | 49,8; 49,5; 50,2; 49,9; 50,1 | 49,90 | 0,7 |
| 5 | 50,2; 50,6; 49,9; 50,0; 50,3 | 50,20 | 0,7 |
| 6 | 49,7; 50,0; 49,9; 50,4; 49,5 | 49,90 | 0,9 |
| 7 | 50,3; 50,1; 49,8; 50,2; 50,1 | 50,10 | 0,5 |
| 8 | 50,0; 49,4; 50,1; 49,8; 50,2 | 49,90 | 0,8 |
| 9 | 50,4; 50,2; 49,9; 50,6; 49,9 | 50,20 | 0,7 |
| 10 | 49,9; 50,0; 50,3; 49,6; 49,7 | 49,90 | 0,7 |

```
X-double-bar = 50,03 gram
R-bar        = 0,71 gram
UCL X-bar    = 50,03 + 0,577 x 0,71 = 50,44
LCL X-bar    = 50,03 - 0,577 x 0,71 = 49,62
UCL R        = 2,114 x 0,71 = 1,50
LCL R        = 0
```

Semua rata-rata dan rentang berada di dalam batas. Baca R lebih dulu, karena kalau rentangnya tidak stabil, batas X-bar tidak bisa dipercaya.

### Pola yang juga sinyal

Titik di luar batas bukan satu-satunya tanda. Aturan yang lazim dipakai antara lain:

- Tujuh atau delapan titik berurutan di satu sisi garis tengah (ambang persisnya berbeda antar buku, pilih satu dan pakai konsisten).
- Enam titik berurutan terus naik atau terus turun.
- Pola berulang, misalnya selalu tinggi tiap Kamis.

### Seberapa banyak data

Batas yang dihitung dari lima titik sangat goyah. Biasanya dipakai sekitar 20 sampai 25 sampel awal. Untuk usaha kecil, mulai saja, lalu hitung ulang setelah data cukup. Untuk p-chart, sampelnya harus cukup besar supaya kemungkinan muncul cacat. Kalau tingkat cacat 2% dan n hanya 20, sebagian besar hari akan nol dan grafiknya tidak informatif.

## 5.9 Kapabilitas Proses

Setelah proses stabil, baru tanyakan apakah ia mampu memenuhi spesifikasi. Ukuran yang dipakai adalah **Cp** dan **Cpk**.

```
sigma = R-bar / d2
Cp    = (USL - LSL) / (6 x sigma)
Cpk   = minimum dari (USL - rata-rata) dan (rata-rata - LSL), dibagi (3 x sigma)
```

USL dan LSL adalah batas atas dan bawah spesifikasi. Untuk contoh berat dengan spesifikasi 48 sampai 52 gram:

```
sigma = 0,71 / 2,326 = 0,305 gram
Cp    = 4 / (6 x 0,305) = 2,18
Cpk   = (50,03 - 48) / (3 x 0,305) dan (52 - 50,03) / (3 x 0,305), ambil yang kecil = 2,15
```

Cp melihat lebar variasi dibanding lebar spesifikasi. Cpk juga memperhitungkan apakah proses berada di tengah. Kalau rata-rata bergeser ke 50,8 gram dengan variasi yang sama, Cp tetap 2,18, tetapi Cpk turun menjadi (52 - 50,8) / (3 x 0,305) = 1,31. Lilinnya masih lolos, tetapi kamu memberikan parafin gratis di setiap batang.

Banyak industri memakai Cpk sekitar 1,33 sebagai patokan minimum, tetapi angka yang tepat bergantung pada risiko dan permintaan pelanggan. Cpk di bawah 1 berarti sebagian output akan berada di luar spesifikasi.

Perlu diingat, kapabilitas hanya bermakna kalau prosesnya stabil dan datanya kira-kira berbentuk lonceng (distribusi normal).

## 5.10 PDCA

**PDCA** (Plan, Do, Check, Act) adalah siklus perbaikan. Gagasannya berasal dari Shewhart dan dipopulerkan Deming, yang kemudian lebih menyukai istilah PDSA dengan Study menggantikan Check.

| Tahap | Pertanyaan | Contoh |
|---|---|---|
| Plan | Masalah apa, sebab apa, apa yang dicoba, sukses diukur bagaimana? | Retak 62 per 3.000. Dugaan: pendinginan dekat jendela. Target: di bawah 30 |
| Do | Coba dalam skala kecil | Pakai rak tertutup selama satu minggu |
| Check | Apakah hasil sesuai? Ada efek samping? | Retak 28, tetapi waktu pendinginan bertambah |
| Act | Pertahankan, ubah, atau batalkan | Masukkan ke SOP, atur rak tambahan |

Sebelum memulai, tulis **apa yang akan membuatmu menyimpulkan gagal**. Tanpa itu, hampir semua hasil bisa dibaca sebagai berhasil.

Satu siklus sebaiknya kecil, satu sampai dua minggu. Kalau berhasil, tahap Act bukan sekadar "bagus", tetapi mengubah standar: SOP, lembar periksa, dan latihan. Tanpa standar baru, proses akan kembali ke kebiasaan lama.

### Lembar satu halaman

Di Jepang dan dunia lean dikenal format **A3**, yaitu satu lembar kertas ukuran A3 yang memuat latar belakang, kondisi sekarang, target, analisis sebab, rencana, hasil, dan tindak lanjut. Manfaatnya memaksa berpikir ringkas. Untuk Pelita Jaya, satu lembar per masalah sudah cukup, dan bisa dibaca ayah dalam lima menit.

### Contoh terpandu: satu siklus penuh di Pelita Jaya

Semua di bagian ini angka ilustrasi terpisah. Dina memakai data check sheet 5.4: 150 cacat dari 3.000 batang, 62 di antaranya retak atau berlubang.

**Plan.** Dina menulis masalahnya dengan sempit: "retak atau berlubang pada lilin putih, 62 dari 3.000 batang, atau 2,1%". Fishbone bersama karyawan menghasilkan beberapa dugaan. Dua yang paling sering disebut: rak pendingin dekat pintu dan tidak adanya tuang tambahan yang konsisten. Keduanya tidak diuji sekaligus. Dipilih rak dulu karena paling mudah dibalik.

Targetnya: retak di bawah 1,2% selama satu minggu. Tanda gagal: retak masih di atas 1,7%, atau pendinginan jadi begitu lama sehingga jumlah batch turun.

**Do.** Selama satu minggu semua cetakan didinginkan di rak bagian dalam. Resep, pemasok, dan orang dibiarkan sama. Jam tuang dan cuaca dicatat. Dua hari pertama karyawan masih menaruh cetakan di tempat lama karena kebiasaan, sehingga Dina menandai lantai dengan lakban dan menempel gambar kecil.

**Check.** Retak turun menjadi 30 dari 3.000 batang, atau 1,0%. Target tercapai. Waktu pendinginan bertambah sekitar 15 menit per batch, tetapi jumlah batch harian tidak berubah karena pendinginan bukan penghambat hari itu (cara memeriksa bottleneck ada di bab 3).

Dina tidak langsung puas. Satu minggu bisa dipengaruhi cuaca yang lebih hangat. Ia memperpanjang pengamatan dua minggu dan mendapat 34 dan 29 retak. Tiga minggu berturut-turut jauh di bawah 62, sehingga lebih sulit dijelaskan sebagai kebetulan.

**Act.** Rak dalam dijadikan standar. SOP ditambah satu baris dan satu foto. Karena rak dalam kurang luas, dibeli rak tambahan Rp 600.000.

```
Retak berkurang per minggu = 62 - 30 = 32 batang
Hemat bahan dan kerja      = 32 x Rp 1.500 = Rp 48.000 per minggu
Balik modal rak            = 600.000 / 48.000 = 12,5 minggu
```

Sekitar tiga bulan, belum menghitung retur yang tidak jadi terjadi. Angka itu cukup untuk dijelaskan kepada Pak Hasan dalam satu menit.

Siklus berikutnya mengambil cacat terbesar yang tersisa, yaitu warna berbeda. Arahnya kemungkinan takaran yang ditimbang dan contoh batas warna. Perhatikan bahwa perbaikan ini tidak datang dari alat canggih, melainkan dari menghitung, menduga, mencoba satu hal, lalu menuliskannya.

## 5.11 Mencegah Lebih Baik daripada Menyaring

### Inspeksi punya batas

Memeriksa semua batang terasa aman, tetapi orang yang memeriksa ratusan barang serupa akan lelah dan melewatkan sebagian. Inspeksi juga tidak memperbaiki apa pun. Ia hanya memisahkan. Letakkan pemeriksaan di tiga tempat yang paling berharga:

1. Saat bahan datang, untuk mencegah bahan buruk masuk.
2. Sebelum langkah yang mahal atau tidak bisa dibalik, misalnya sebelum menuang satu batch besar.
3. Sebelum pengiriman.

Menurut pendekatan Toyota, orang di lini berhak menghentikan proses saat menemukan masalah. Konsep ini dikenal sebagai **jidoka**, dan alat pemberi tahunya disebut **andon**. Di pabrik kecil bentuknya sederhana: siapa pun boleh berkata "tahan dulu" tanpa dimarahi.

### Poka-yoke

**Poka-yoke** adalah rancangan yang membuat kesalahan sulit terjadi atau langsung kelihatan. Istilah ini dikaitkan dengan Shigeo Shingo. Contoh yang mungkin diterapkan:

- Takaran pewarna untuk tiap warna sudah ditimbang dan dibungkus per batch.
- Jig atau pemegang sumbu yang membuat sumbu selalu berada di tengah.
- Wadah cacat berwarna mencolok dan terpisah dari rak jadi.
- Kartu warna menempel di panci sehingga bahan tidak tertukar.

Alat yang baik tidak bergantung pada ingatan orang.

### Standar kerja

Perbaikan mutu tidak bisa bertahan tanpa SOP (bab 4). Urutannya: stabilkan cara kerja, ukur, perbaiki, standarkan. Kalau tiap orang punya caranya sendiri, variasi antar orang akan menutupi efek perubahan apa pun.

### Mutu bahan dari pemasok

Banyak cacat sudah datang bersama bahan. Karena itu buat pemeriksaan terima yang singkat dan tertulis, cukup beberapa menit per kiriman.

| Bahan | Yang diperiksa | Kalau tidak lolos |
|---|---|---|
| Parafin | Kemasan utuh, bersih dari kotoran, warna dan bau seperti biasa, merek dan jenis sama | Pisahkan, hubungi pemasok, jangan dicampur |
| Sumbu | Ukuran dan jenis sesuai, tidak lembap | Kembalikan atau uji nyala dulu |
| Pewarna | Label, nomor batch kalau ada, segel | Coba dalam jumlah kecil |
| Kardus | Ukuran, tidak penyok atau basah | Tolak bagian yang rusak |

Tulis tanggal terima dan pemasok, lalu tulis nomor atau tanggal itu di catatan produksi. Ini disebut **ketertelusuran** (traceability): kalau ada batch bermasalah, kamu bisa mencari bahan mana yang dipakai dan batch lain mana yang mungkin terkena. Tanpa catatan itu, pilihanmu hanya menebak atau menarik semuanya.

Kalau pemasok atau jenis bahan berganti, anggap itu perubahan proses. Buat batch percobaan kecil, uji nyala sampai habis di tempat aman dengan diawasi, bandingkan dengan contoh batas, baru pakai untuk pesanan. Evaluasi pemasok secara lebih menyeluruh dibahas di bab 7.

### Menangani keluhan pelanggan

Keluhan adalah data gratis tentang cacat yang lolos. Tetapkan cara menerimanya supaya tidak berhenti di ingatan orang yang mengangkat telepon.

1. Catat tanggal, pelanggan, produk, jumlah, dan apa persisnya yang dikeluhkan. Minta foto atau contoh barang.
2. Selesaikan dulu urusan pelanggan: ganti, potong tagihan, atau jemput barang.
3. Periksa apakah stok atau kiriman lain dari batch yang sama ikut terkena.
4. Cari sebabnya dengan alat di bab ini.
5. Beri kabar kepada pelanggan tentang apa yang diubah.

Langkah 2 memperbaiki akibat, sedangkan langkah 4 memperbaiki sebab. Keduanya perlu. Usaha yang hanya mengganti barang akan mengganti barang yang sama berulang kali.

## 5.12 Mutu di Studio Kanvas

Di Studio Kanvas (fiktif), alat yang sama berlaku dengan nama lain. Check sheet menjadi label jenis bug di alat pelacak tugas. Pareto menunjukkan modul atau jenis bug yang paling sering. Cacat kritis adalah bug yang membocorkan data atau menghentikan pembayaran. Poka-yoke adalah validasi input dan uji otomatis. Contoh batas adalah **definition of done**, yaitu daftar syarat sebuah pekerjaan dianggap selesai.

| Di pabrik | Di software |
|---|---|
| Lilin cacat ditemukan saat periksa | Bug ditemukan saat review atau testing |
| Retur pelanggan | Bug ditemukan pengguna |
| Resep dan SOP | Panduan kode dan checklist rilis |
| Lelehkan ulang | Rework |

Satu peringatan: cacat software tidak "diproduksi ulang" seperti lilin, tetapi setiap rilis membawa perubahan baru, sehingga p-chart pada jumlah bug mentah perlu hati-hati. Aliran kerja, Kanban, dan DevOps dibahas di bab 10.

## 5.13 Contoh Perusahaan

### Toyota: kesalahan harus kelihatan

Sistem produksi Toyota dikenal dengan jidoka dan andon. Prinsip yang bisa dipinjam usaha kecil bukan alatnya, melainkan sikapnya: masalah lebih baik muncul sekarang dalam bentuk kecil daripada nanti di tangan pelanggan.

### Samsung Galaxy Note 7

Pada 2016 Samsung menarik dan akhirnya menghentikan produksi Galaxy Note 7 karena kasus baterai terbakar. Kejadian ini menunjukkan bahwa cacat pada satu komponen bisa menjatuhkan seluruh produk, dan biaya external failure jauh melampaui harga komponennya. Untuk produk yang berhubungan dengan panas atau api, termasuk lilin, pelajarannya: uji dengan sungguh-sungguh sebelum mengganti bahan, sumbu, atau wadah.

### Usaha katering (fiktif)

Katering Bu Ratih (fiktif) sering menerima keluhan "lauk kurang". Alih-alih menegur petugas kemas, Bu Ratih memakai check sheet dua minggu dan menemukan hampir semua keluhan datang dari pesanan yang dikemas setelah jam sibuk. Solusinya bukan teguran, tetapi timbangan porsi dan satu orang tambahan pada jam itu.

## Studi Kasus: Lilin Retak Menjelang Musim Ramai

> Kasus fiktif, angka ilustrasi terpisah.

Tiga bulan sebelum musim ramai, sebuah toko pelanggan Pelita Jaya mengembalikan dua kardus karena lilinnya retak. Dina mencatat cacat selama dua minggu pada 6.000 batang: 270 batang retak, 120 warna berbeda, 70 sumbu miring, 40 lainnya.

Pak Hasan berkata, "Itu karena anak baru kurang teliti." Dina menemukan bahwa anak baru hanya bekerja di bagian kemas. Saat data dipecah menurut set cetakan, set A menyumbang 190 dari 270 retak, sedangkan set A hanya dipakai untuk sekitar 40% produksi.

```
Produksi set A = 40% x 6.000 = 2.400 batang, retak 190, atau 7,9%
Produksi set lain = 3.600 batang, retak 80, atau 2,2%
```

Set A adalah cetakan yang diletakkan di rak dekat pintu samping. Apakah penyebabnya cetakan atau tempatnya? Data ini belum bisa membedakan, karena keduanya selalu bersama. Dina merancang percobaan satu minggu: set A dipindahkan ke rak dalam dan set lain sebagian dipindah ke dekat pintu.

Pertanyaan diskusi:

1. Mengapa komentar "anak baru kurang teliti" berisiko kalau langsung dipercaya?
2. Hasil percobaan seperti apa yang menunjukkan sebabnya tempat, dan hasil seperti apa yang menunjukkan cetakan?
3. Apa yang harus dilakukan pada stok jadi dari set A yang belum dikirim?
4. Bagaimana kamu membicarakan temuan ini dengan Pak Hasan tanpa membuatnya merasa disalahkan?

## Memulai Kebiasaan Mutu di Usaha Keluarga

Alat di bab ini mudah dipelajari. Yang sulit adalah membuat orang mau memakainya, terutama kalau cara lama sudah berjalan bertahun-tahun di bawah orang yang sangat ahli.

Mulailah dari masalah yang juga mengganggu ayahmu, bukan dari alat yang baru kamu pelajari. Kalau ia kesal karena retur, ajak menghitung retur. Jangan membuka percakapan dengan control chart. Posisikan ia sebagai sumber pengetahuan: ia yang tahu seperti apa warna yang benar, kapan lilin siap dilepas, dan bunyi panci yang tidak beres. Catatanmu membantu ilmu itu bisa dipakai orang lain.

Urutan yang masuk akal untuk tiga bulan pertama:

| Minggu | Kegiatan | Tanda berhasil |
|---|---|---|
| 1 sampai 2 | Definisi cacat dan contoh batas | Dua orang menilai sama |
| 3 sampai 4 | Check sheet harian | Terisi setiap hari produksi |
| 5 sampai 6 | Pareto dan fishbone bersama | Satu cacat dipilih |
| 7 sampai 10 | Satu siklus PDCA | Ada angka sebelum dan sesudah |
| 11 sampai 12 | Perbarui SOP, tentukan ukuran rutin | Orang lain bisa menjalankannya |

Jadwalkan rapat lima belas menit tiap minggu seperti di bab 1, dan tunjukkan hasil kecil secepatnya. Karyawan yang melihat usulannya dicoba akan mengusulkan lagi. Kalau usulan diabaikan, mereka berhenti bicara. Delegasikan pencatatan kepada satu orang dengan cadangan, tetapi tetap baca angkanya sendiri.

## Pertanyaan yang Sering Muncul

**Usaha saya hanya 3 sampai 4 orang, apakah control chart tidak berlebihan?** Mungkin, di awal. Mulailah dengan definisi cacat, check sheet, dan Pareto. Control chart berguna setelah datanya cukup dan kamu ingin tahu apakah perubahan benar-benar berpengaruh.

**Perlukah saya ISO 9001?** ISO 9001 adalah standar sistem manajemen mutu. Sertifikasinya berbiaya dan biasanya diminta pelanggan tertentu. Prinsipnya boleh diterapkan tanpa sertifikat. Cek persyaratan pelanggan dan versi standar terbaru.

**Lilin cacat bisa dilelehkan lagi, jadi tidak rugi, kan?** Bahannya sebagian kembali, tetapi waktu kerja, energi, kapasitas panci, dan ruang terpakai dua kali. Warna campuran juga sering membatasi pemakaian ulang.

## Kesalahan Umum

- Mulai membeli alat sebelum mendefinisikan cacat.
- Mencatat dari ingatan di akhir hari.
- Membuat kategori terlalu banyak sehingga tidak ada yang diisi dengan benar.
- Menganggap fishbone sebagai bukti, bukan daftar dugaan.
- Menukar batas kendali dengan batas spesifikasi.
- Mengubah setelan setiap ada naik turun biasa.
- Mencoba banyak perubahan sekaligus sehingga tidak tahu mana yang bekerja.
- Memakai data cacat untuk menghukum, lalu heran datanya hilang.
- Berhenti setelah perbaikan berhasil tanpa memperbarui SOP.

## Rangkuman

- Mutu berarti sesuai spesifikasi dan cocok dipakai, dan spesifikasinya harus mencerminkan kebutuhan pelanggan.
- Biaya mutu terdiri dari pencegahan, penilaian, kegagalan internal, dan kegagalan eksternal.
- Definisi operasional dan contoh batas membuat penilaian konsisten.
- Check sheet mengumpulkan, Pareto memprioritaskan, fishbone dan 5 why menduga sebab, percobaan membuktikannya.
- Control chart membedakan sebab biasa dan sebab khusus. Kapabilitas membandingkan proses stabil dengan spesifikasi.
- PDCA menutup lingkaran dengan mengubah standar.

## Glosarium

| Istilah | Arti |
|---|---|
| Appraisal cost | Biaya memeriksa dan menguji |
| Common cause | Variasi yang melekat dalam proses |
| Control chart | Grafik berurutan waktu dengan batas kendali |
| Cp, Cpk | Ukuran kemampuan proses memenuhi spesifikasi |
| Definisi operasional | Definisi yang bisa dipakai konsisten oleh orang berbeda |
| Jidoka | Menghentikan proses saat ada masalah |
| Pareto | Urutan sebab menurut besar dampak |
| Poka-yoke | Rancangan anti salah |
| Special cause | Variasi akibat kejadian tertentu |
| Tampering | Mengubah proses stabil karena variasi biasa |

## Soal Latihan

### A. Konsep

1. Apa beda mutu sebagai kesesuaian spesifikasi dan mutu sebagai cocok dipakai? Beri contoh produk yang lolos yang satu tetapi gagal yang lain.
2. Mengapa biaya external failure sering terlihat lebih kecil daripada kenyataannya?
3. Apa beda batas kendali dan batas spesifikasi?
4. Mengapa menegur karyawan atas satu hari dengan cacat tinggi bisa tidak tepat?
5. Sebutkan dua contoh poka-yoke di dapur atau pabrik selain yang ada di bab ini.

### B. Hitungan dan Penerapan

**B1.** Cacat satu minggu: berlubang 48, sumbu miring 36, warna 18, patah 12, lain-lain 6. Buat tabel Pareto dengan persen dan kumulatif. Jenis mana yang menjadi sasaran pertama?

**B2.** Sampel 150 batang per hari selama 10 hari menghasilkan cacat: 6, 8, 5, 9, 7, 4, 8, 6, 7, 15. Hitung p-bar, UCL, LCL. Apakah ada sinyal?

**B3.** Sampel berukuran 5 menghasilkan rata-rata keseluruhan 100,4 gram dan R-bar 3,0 gram. Spesifikasi 96 sampai 104 gram. Hitung batas X-bar, batas R, Cp, dan Cpk. Apa saranmu?

**B4.** Biaya mutu bulanan: pencegahan Rp 200.000, penilaian Rp 500.000, kegagalan internal Rp 1.800.000, kegagalan eksternal Rp 1.500.000. Dengan tambahan pencegahan Rp 600.000, kegagalan internal diperkirakan turun 50% dan eksternal turun 40%. Berapa total biaya mutu baru dan berapa penghematannya?

### C. Kasus

**C1.** Pelanggan mengeluh lilin warna merah dari kiriman terakhir lebih pucat daripada biasanya. Susun fishbone dengan minimal enam kemungkinan sebab, tandai dua yang akan kamu uji lebih dulu, dan jelaskan cara mengujinya.

**C2.** Studio Kanvas mengalami rata-rata 12 bug per rilis. Satu rilis menghasilkan 30 bug. Apa yang akan kamu tanyakan sebelum mengambil tindakan, dan mengapa membandingkan jumlah bug mentah antar rilis bisa menyesatkan?

## Tugas Lapangan: Dua Minggu Data Cacat

1. Bersama Pak Hasan dan karyawan, sepakati definisi 5 sampai 7 jenis cacat, lengkap dengan contoh batas fisik untuk warna dan permukaan. Masukkan ke SOP.
2. Buat check sheet satu halaman dengan kolom tanggal, batch, warna, set cetakan, dan petugas. Jalankan selama dua minggu.
3. Buat Pareto menurut jumlah, lalu menurut perkiraan uang. Bandingkan.
4. Pilih satu cacat. Buat fishbone bersama tim, lalu uji satu dugaan dengan satu perubahan selama satu minggu.
5. Tulis laporan PDCA satu halaman: masalah, angka sebelum, perubahan, angka sesudah, keputusan.

Kalau belum bisa mengumpulkan data nyata, buat simulasi berlabel angka ilustrasi dan tulis rencana pengumpulannya. Kirim hasilnya kepada Claude sebagai dosen untuk didiskusikan. Simpan data keluarga dengan aman dan jangan dibagikan tanpa izin.

## Bacaan Lanjutan

- Jay Heizer, Barry Render, dan Chuck Munson, *Operations Management*. Bab mutu dan statistical process control.
- W. Edwards Deming, *Out of the Crisis*.
- Kaoru Ishikawa, *Guide to Quality Control*.
- Gene Kim, Kevin Behr, dan George Spafford, *The Phoenix Project*. Cerita tentang perbaikan alur dan mutu di dunia IT.

Di bab berikutnya kamu akan membahas persediaan: berapa banyak bahan yang disimpan, kapan memesan, dan bagaimana tidak kehabisan tanpa menumpuk.
