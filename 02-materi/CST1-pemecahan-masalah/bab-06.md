# Bab 6. Estimasi: Perhitungan Kasar yang Jujur

> CST1 Pemecahan Masalah Terstruktur, bab 6. Di bab 5 kamu belajar mencari data. Sering kali data yang kamu inginkan tidak ada, terlambat, atau terlalu mahal, padahal keputusan tidak bisa menunggu. Bab ini mengajarkan cara memperkirakan besaran dengan terbuka: apa asumsinya, seberapa lebar rentangnya, dan kapan perkiraan kasar sudah cukup. Selang kepercayaan dari sampel dibahas di C05 bab 4, peramalan deret waktu di C05 bab 8, dan nilai informasi di C05 bab 9; semuanya hanya dirujuk. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi, bukan harga atau data pasar.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Memecah besaran yang tidak diketahui menjadi bagian yang bisa diperkirakan satu per satu.
2. Menulis asumsi secara terbuka, beserta sumber dan tingkat keyakinannya.
3. Menyatakan hasil sebagai rentang, bukan satu angka yang tampak pasti.
4. Menemukan asumsi yang paling menggerakkan hasil, lalu memeriksa yang itu lebih dulu.
5. Memeriksa perkiraan lewat jalur kedua yang berbeda.
6. Menentukan apakah perkiraan sudah cukup untuk memutuskan atau masih perlu data.
7. Memperbaiki perkiraanmu dari waktu ke waktu dengan membandingkannya dengan kenyataan.

## Cara Belajar Bab Ini

Siapkan sembilan jam: tiga jam membaca dan menghitung ulang, dua jam soal, empat jam tugas lapangan. Hitung dengan pena dan kertas dulu, baru pindahkan ke Excel. Tujuannya bukan cepat berhitung, melainkan terbiasa melihat dari mana sebuah angka berasal.

Ada satu latihan yang bisa dimulai sekarang. Sebelum membaca lebih jauh, tulis perkiraanmu: berapa jam kerja yang kamu habiskan untuk membalas pesan pelanggan minggu lalu? Tulis satu angka dan rentangnya. Simpan. Di akhir bab kamu akan tahu cara memeriksanya.

## 6.1 Mengapa Perlu Memperkirakan

Banyak keputusan tidak membutuhkan angka yang tepat. Yang dibutuhkan adalah tahu apakah jawabannya di sekitar 10, 100, atau 1.000. Pak Hasan ditanya sebuah hotel apakah Pelita Jaya sanggup memasok seribu lilin dalam dua belas hari. Ia tidak perlu tahu apakah kapasitasnya 812 atau 830. Ia perlu tahu apakah angka itu di atas atau di bawah 1.000, dan seberapa jauh.

Ada tiga keadaan yang membuat estimasi berguna:

- **Data belum ada.** Produk baru belum punya riwayat penjualan.
- **Data ada tetapi mahal.** Mengukur waktu tiap langkah produksi selama sebulan memakan waktu yang tidak sebanding dengan keputusannya.
- **Data akan ada, tetapi terlambat.** Jawaban harus diberikan sore ini.

Ada juga keadaan keempat yang sering terlewat: estimasi dipakai untuk memeriksa angka orang lain. Kalau seseorang berkata pasar lilin hias di kotamu bernilai triliunan, perhitungan kasar lima menit bisa memberitahu apakah angka itu masuk akal.

### Apa arti "jujur"

Perkiraan yang jujur tidak harus benar. Ia harus bisa diperiksa. Ada tiga syaratnya:

1. Asumsinya tertulis, sehingga orang lain bisa membantah satu baris tertentu.
2. Ketidakpastiannya disebut, sehingga pendengar tidak menganggapnya sebagai hasil ukur.
3. Arah hasilnya tidak dipilih dulu. Kamu tidak mengatur asumsi sampai keluar angka yang kamu inginkan.

Syarat ketiga paling sulit. Bila kamu sudah ingin membeli cetakan baru, sangat mudah memilih "perkiraan" penjualan yang membuatnya tampak menguntungkan. Ini bukan selalu kebohongan yang disengaja; sering kali kita benar-benar percaya. Cara mengujinya dibahas di bab 8.

## 6.2 Tujuh Langkah

Urutan berikut bisa dipakai untuk hampir semua perkiraan.

| Langkah | Yang dikerjakan | Contoh singkat |
|---|---|---|
| 1. Rumuskan besaran | Sebutkan apa, satuan, dan periodenya | Lilin tealight yang bisa kami selesaikan dalam 12 hari kerja |
| 2. Tetapkan keputusan | Untuk apa angka ini, dan batas mana yang penting | Terima pesanan bila di atas 1.000 |
| 3. Pecah | Susun rumus dari bagian yang lebih kecil | Cetakan x lubang x siklus x hari x lolos mutu |
| 4. Isi asumsi | Beri angka, sumber, dan keyakinan | Siklus 2 per hari, pengalaman, sedang |
| 5. Hitung tengah dan rentang | Rendah, tengah, tinggi | 650 / 820 / 1.470 |
| 6. Periksa | Jalur kedua dan uji kewajaran | Bandingkan dengan produksi bulan lalu |
| 7. Laporkan dan tindak | Jawaban, rentang, apa yang perlu dicek | "Belum aman; cek jumlah siklus" |

Langkah 2 sering dilewati. Tanpa keputusan dan batas, kamu tidak tahu kapan berhenti memperhalus perkiraan.

## 6.3 Memecah Besaran

Gagasan dasarnya: kamu lebih mudah menebak bagian kecil daripada keseluruhan. "Berapa lilin yang bisa kami buat?" terasa kabur. "Satu cetakan punya berapa lubang?" bisa dijawab dengan menghitungnya.

Cara memecah ini sejenis dengan issue tree di bab 2, hanya saja cabangnya dihubungkan oleh operasi hitung. Ada tiga bentuk yang paling sering.

**Perkalian (rantai).** Besaran = faktor 1 x faktor 2 x faktor 3. Cocok untuk kapasitas, pendapatan, dan biaya.

```
Pendapatan sebulan = jumlah pembeli x nilai rata-rata belanja
Kapasitas          = lubang x siklus per hari x hari x bagian lolos mutu
```

**Penjumlahan (kelompok).** Besaran = bagian A + bagian B + bagian C. Cocok bila ada segmen yang perilakunya berbeda. Kelompoknya sebaiknya tidak tumpang tindih dan tidak ada yang tertinggal, sesuai prinsip MECE.

```
Penjualan = hotel + toko + pesanan perorangan
```

**Corong.** Mulai dari jumlah besar, lalu dikalikan bagian yang lolos di tiap tahap. Cocok untuk memperkirakan pelanggan.

```
Pelanggan berbayar = yang melihat x bagian yang tertarik x bagian yang membeli
```

### Periksa satuannya

Satuan adalah alat pemeriksa gratis. Tulis satuan di setiap faktor, lalu coret yang saling menghilangkan.

```
60 lubang x 2 siklus/hari x 12 hari = 1.440 lilin (lubang menghasilkan 1 lilin per siklus)
80 gram/lilin x 1.000 lilin = 80.000 gram = 80 kg
```

Kalau hasilnya berbunyi "rupiah per hari per hari", ada faktor yang salah. Kesalahan yang paling lazim adalah mencampur periode: biaya per bulan dikalikan penjualan per minggu.

### Sampai sedalam apa memecahnya

Berhenti memecah ketika setiap bagian bisa kamu jawab dari pengalaman, catatan, atau satu pertanyaan kepada orang yang tahu. Memecah terlalu dalam menambah jumlah tebakan tanpa menambah pengetahuan. Kalau Pak Hasan sudah tahu satu cetakan menghasilkan sekitar 115 lilin baik per hari, pakai angka itu; tidak perlu dipecah lagi ke waktu tuang dan waktu dingin, kecuali waktu dinginlah yang ingin kamu ubah.

## 6.4 Mengisi Asumsi

Setiap angka masukan adalah asumsi sampai diukur. Beri tiap asumsi tiga keterangan: nilainya, asalnya, dan seberapa yakin kamu.

Berikut tabel asumsi Pelita Jaya untuk pesanan hotel 1.000 lilin dalam 12 hari kerja.

| Asumsi | Nilai tengah | Asal | Keyakinan |
|---|---|---|---|
| Lubang cetakan | 60 | Dihitung langsung | Tinggi |
| Siklus per hari | 2 | Perkiraan Pak Hasan | Sedang |
| Bagian lolos mutu | 95% | Ingatan, tanpa catatan | Rendah |
| Hari kerja tersedia | 12 | Kalender | Tinggi |
| Bagian kapasitas untuk pesanan ini | 60% | Perkiraan Dina dari pesanan berjalan | Rendah |

Angka-angka ini hanya ilustrasi; waktu siklus yang sebenarnya bergantung pada bahan, ukuran, dan cetakan yang dipakai.

### Urutan sumber asumsi

Ambil asumsi dari sumber setinggi mungkin pada daftar ini:

1. Hasil ukur atau catatanmu sendiri.
2. Catatan orang lain yang bisa diperiksa, misalnya nota pemasok.
3. Pengalaman orang yang mengerjakan, ditanya dengan pertanyaan tentang kejadian (bab 5).
4. Sumber luar yang jelas asal dan periodenya (cek yang terbaru).
5. Tebakanmu sendiri dengan alasan.

Tebakan boleh dipakai, asal diberi label tebakan. Yang berbahaya adalah tebakan yang setelah dua kali disalin berubah menjadi "data".

### Cara menebak yang lebih baik

Bila terpaksa menebak, pakai jangkar yang kamu kenal. "Berapa orang lewat depan toko dalam sejam?" bisa dijawab dengan membayangkan satu menit: kira-kira berapa yang lewat? Kalikan 60, lalu ingat bahwa jam sepi dan jam ramai berbeda. Atau pakai pembanding: kalau toko sebelah yang serupa menjual sekitar dua kali lipat tokomu menurut pemiliknya, itu lebih baik daripada angka dari udara.

Hati-hati dengan **penjangkaran**: angka pertama yang kamu dengar cenderung menarik tebakanmu ke arahnya, sekalipun tidak relevan. Kalau bisa, tulis tebakanmu sendiri sebelum bertanya kepada orang lain, lalu bandingkan.

## 6.5 Menyatakan Rentang

Satu angka menyembunyikan ketidakpastian. Untuk setiap asumsi yang tidak pasti, tulis nilai rendah, tengah, dan tinggi. Arti "rendah" di sini: kamu akan agak terkejut bila kenyataannya di bawah itu, tetapi tidak mustahil. Bukan skenario bencana.

| Asumsi | Rendah | Tengah | Tinggi |
|---|---|---|---|
| Siklus per hari | 2 | 2 | 3 |
| Bagian lolos mutu | 90% | 95% | 97% |
| Bagian kapasitas untuk hotel | 50% | 60% | 70% |

Lubang (60) dan hari (12) dianggap pasti. Perhitungannya:

```
Rendah = 60 x 2 x 12 x 90% x 50% = 648
Tengah = 60 x 2 x 12 x 95% x 60% = 820,8
Tinggi = 60 x 3 x 12 x 97% x 70% = 1.466,6
```

Dibulatkan: sekitar 650, 820, dan 1.470 lilin. Pesanan 1.000 berada di dalam rentang, tetapi di atas nilai tengah. Jawaban yang jujur bukan "sanggup" dan bukan "tidak sanggup", melainkan "tidak aman pada kondisi biasa; sanggup hanya bila bisa tiga siklus atau pesanan lain digeser".

### Rentang gabungan biasanya terlalu lebar, dan itu informasi

Bila semua asumsi diambil rendah sekaligus, hasilnya adalah kombinasi yang jarang terjadi. Sebaliknya untuk semua tinggi. Jadi rentang di atas lebih lebar daripada kemungkinan yang wajar. Untuk keputusan sederhana, itu tidak apa-apa, asal kamu menyebutnya sebagai batas luar. Bila perlu rentang yang lebih realistis, pakai simulasi seperti di C05 bab 9.

### Titik tengah geometrik

Bila rentangnya sangat lebar, misalnya antara 100 dan 10.000, rata-rata biasa (5.050) condong ke atas. Titik tengah yang sering lebih masuk akal adalah **rata-rata geometrik**: akar dari hasil kali batas bawah dan batas atas.

```
Rata-rata biasa     = (100 + 10.000) / 2 = 5.050
Rata-rata geometrik = akar(100 x 10.000) = 1.000
```

Angka 1.000 berjarak sepuluh kali dari kedua ujung. Ini berguna ketika ketidakpastianmu bersifat "beberapa kali lipat", bukan "tambah atau kurang sedikit". Di Excel: `=SQRT(rendah*tinggi)`.

### Jangan menulis presisi palsu

"820,8 lilin" memberi kesan diukur sampai sepersepuluh lilin. Padahal salah satu masukannya adalah ingatan tentang tingkat cacat. Aturan praktis: bulatkan hasil ke dua angka penting, dan jangan pernah menampilkan angka yang lebih teliti daripada masukan terlemahmu. Simpan angka penuh di lembar kerja, tampilkan yang bulat.

## 6.6 Mencari Asumsi yang Paling Berpengaruh

Tidak semua asumsi layak diperiksa. Yang layak adalah yang, bila berubah dalam rentang wajarnya, menggeser hasil paling banyak, apalagi bila menggeser keputusan. Ini kelanjutan prinsip 80/20 dari bab 4.

Caranya: tahan semua asumsi di nilai tengah, ubah satu ke rendah lalu ke tinggi, catat ayunan hasilnya.

| Asumsi yang diubah | Hasil rendah | Hasil tinggi | Ayunan |
|---|---|---|---|
| Siklus per hari (2 sampai 3) | 821 | 1.231 | 410 |
| Bagian lolos mutu (90% sampai 97%) | 778 | 838 | 60 |
| Bagian kapasitas (50% sampai 70%) | 684 | 958 | 274 |

Tingkat cacat, yang mungkin paling sering diperdebatkan di meja makan, hampir tidak memengaruhi jawaban. Jumlah siklus dan bagian kapasitas menentukan. Jadi Dina tidak perlu menghabiskan minggu ini menghitung lilin cacat. Ia perlu dua hal: mencoba apakah siklus ketiga mungkin tanpa menurunkan mutu, dan melihat jadwal pesanan berjalan baris demi baris.

Daftar ayunan yang diurutkan dari terbesar sering digambar sebagai batang mendatar yang mirip corong, disebut **diagram tornado**. Kamu bisa membuatnya dengan grafik batang biasa.

### Faktor yang saling terkait

Cara ubah satu per satu menganggap asumsi berdiri sendiri. Kadang tidak. Kalau siklus dipaksa menjadi tiga, lilin mungkin dilepas sebelum cukup dingin, sehingga cacat naik. Setelah menemukan asumsi utama, tanyakan: kalau yang ini naik, apa yang ikut berubah? Lalu hitung satu skenario gabungan yang masuk akal.

```
Tiga siklus, lolos mutu turun ke 88%, bagian kapasitas 60%:
60 x 3 x 12 x 88% x 60% = 1.140
```

Masih di atas 1.000, tetapi dengan cadangan hanya 140 lilin, sekitar 14 persen.

## 6.7 Memeriksa lewat Jalur Kedua

Satu rumus bisa salah tanpa terlihat salah. Cari jalan lain menuju besaran yang sama.

**Dari atas dan dari bawah.** Dari bawah: kapasitas dihitung dari lubang dan siklus. Dari atas: bulan lalu Pelita Jaya menyelesaikan sekitar 2.400 lilin dalam 24 hari kerja untuk semua pesanan, atau 100 per hari. Dalam 12 hari itu 1.200; bagian 60 persen adalah 720. Angka ini dekat dengan 650 sampai 820, dan jauh di bawah 1.470. Skenario tinggi patut dicurigai, karena belum pernah terlihat di kenyataan.

**Pembanding sejarah.** Adakah pesanan serupa? Berapa harinya?

**Uji kewajaran fisik.** Apakah orang, waktu, tempat, dan bahan cukup? Seribu lilin yang masing-masing dikemas dua menit berarti:

```
1.000 x 2 menit = 2.000 menit = 33,3 jam kerja hanya untuk mengemas
```

Kapasitas cetak bukan satu-satunya batas. Pengemasan butuh sekitar empat hari kerja satu orang. Alat untuk memetakan batas terlemah seperti ini dibahas di mata kuliah operasi (C07 dan OPS1).

Bila dua jalur berbeda jauh, jangan dirata-rata begitu saja. Cari sebabnya. Mungkin bulan lalu pesanannya sedikit sehingga 100 per hari bukan batas kemampuan, melainkan batas permintaan. Perbedaan antar jalur sering mengungkap asumsi yang tersembunyi.

### Data nyata lebih kuat daripada model

Perhatikan bedanya: "bulan lalu kami membuat 2.400" adalah hasil yang terjadi, sedangkan "60 x 3 x 24" adalah hasil yang bisa terjadi bila semuanya lancar. Perkiraan dari bawah cenderung optimistis karena hanya memuat langkah yang kamu ingat. Cetakan rusak, bahan terlambat, karyawan sakit, dan pelanggan mendadak tidak masuk rumus.

## 6.8 Kapan Perkiraan Kasar Sudah Cukup

Bandingkan rentang dengan batas keputusan:

- Seluruh rentang di atas batas: lanjutkan.
- Seluruh rentang di bawah batas: jangan.
- Batas berada di dalam rentang: cari data untuk asumsi paling berpengaruh, atau pilih tindakan yang aman di kedua keadaan.

### Balikkan pertanyaannya

Kadang lebih mudah bertanya, "Berapa seharusnya angka ini agar keputusannya layak?" daripada menebak angkanya. Ini cara titik impas dari bab 3 bagian 3.5.

Studio Kanvas menimbang membeli alat perekam Rp6.000.000 sebagai ganti menyewa Rp400.000 per proyek (angka ilustrasi).

```
Proyek untuk impas = 6.000.000 / 400.000 = 15 proyek
```

Raka tidak perlu memperkirakan persis jumlah proyek dua tahun ke depan. Ia cukup bertanya: apakah yakin lebih dari 15? Riwayat 7 permintaan dalam enam bulan, yang tidak semuanya menjadi proyek, membuat jawaban "belum yakin". Menyewa dulu adalah pilihan yang masuk akal, dan biaya perawatan serta usang belum dihitung.

### Tindakan yang tahan salah

Bila ketidakpastian tidak bisa dipersempit sebelum tenggat, rancang tindakan yang tetap baik bila perkiraanmu meleset. Untuk pesanan hotel: terima 1.000 lilin dengan dua kali kirim, 600 pada hari ke-8 dan 400 pada hari ke-14, bila hotel setuju. Atau terima 700 yang aman dan tawarkan sisanya minggu berikut. Sampaikan keadaan apa adanya kepada pembeli. Menyanggupi sesuatu yang kamu tahu kemungkinan besar gagal, lalu berharap mereka tidak sempat mencari pemasok lain, adalah cara yang tidak jujur dan merusak kepercayaan.

### Nilai data tambahan

Sebelum mengumpulkan data, tanyakan: apakah hasilnya mungkin mengubah keputusan? Berapa biaya mendapatkannya, dibanding kerugian bila salah memutuskan? Perhitungan formalnya ada di C05 bab 9. Versi praktisnya: bila mengukur butuh dua hari sedangkan salah memutuskan hanya merugikan setara satu jam kerja, putuskan saja.

### Tulis aturan sebelum melihat hasil

Seperti pada uji hipotesis di bab 3, tetapkan batas sebelum data tambahan datang. Contoh: "Bila uji satu hari menunjukkan tiga siklus bisa dengan lolos mutu minimal 92 persen, kita terima 1.000. Bila tidak, kita tawarkan pengiriman bertahap." Tanpa aturan ini, hasil 87 persen mudah dibaca sebagai "hampir" oleh orang yang ingin menerima pesanan, dan sebagai "gagal" oleh orang yang sejak awal ragu.

Sertakan juga siapa yang memutuskan dan kapan. Pembeli menunggu jawaban, dan perkiraan yang terus diperhalus sampai tenggat lewat sama tidak bergunanya dengan tebakan sembarangan. Untuk pesanan ini, satu hari uji dan satu jam memeriksa jadwal cukup; jawaban disampaikan lusa.

## 6.9 Memperkirakan Waktu Pekerjaan

Estimasi yang paling sering meleset di usaha kecil adalah waktu. Orang membayangkan jalannya pekerjaan bila semua lancar, lalu menyebutnya perkiraan. Kecenderungan ini dikenal sebagai **kekeliruan perencanaan**.

Penawar yang praktis adalah **kelas pembanding**: lihat pekerjaan serupa yang sudah selesai, bandingkan waktu nyata dengan perkiraannya, lalu pakai rasio itu.

Studio Kanvas mencatat enam proyek terakhir.

| Proyek | Perkiraan (jam) | Nyata (jam) | Rasio |
|---|---|---|---|
| P1 | 40 | 48 | 1,2 |
| P2 | 20 | 30 | 1,5 |
| P3 | 60 | 66 | 1,1 |
| P4 | 30 | 54 | 1,8 |
| P5 | 50 | 65 | 1,3 |
| P6 | 25 | 35 | 1,4 |

Rasio diurutkan: 1,1; 1,2; 1,3; 1,4; 1,5; 1,8. **Median** adalah rata-rata dua nilai tengah, yaitu 1,35. Proyek baru yang menurut perasaan tim butuh 80 jam:

```
Perkiraan terkoreksi = 80 x 1,35 = 108 jam
Rentang              = 80 x 1,1 = 88 jam sampai 80 x 1,8 = 144 jam
```

Janji kepada klien sebaiknya memakai angka yang memberi cadangan, bukan angka 80. Bila klien bertanya mengapa lebih lama, jawabannya konkret: "Enam proyek terakhir kami umumnya butuh sekitar sepertiga lebih lama daripada dugaan awal, jadi kami menjadwalkan dengan angka itu."

Ada dua peringatan. Pertama, rasio ini hanya berguna bila "perkiraan" di catatan memang ditulis sebelum pekerjaan dimulai, bukan diisi setelahnya. Kedua, catatan jam dipakai untuk memperbaiki perkiraan, bukan menghukum orang. Kalau dipakai menghukum, orang akan menggelembungkan perkiraan atau mengisi jam sesuai harapan atasan.

## 6.10 Melatih Ketajaman Perkiraan

Orang bisa menjadi lebih baik bila mendapat umpan balik. Syaratnya, perkiraan ditulis, lalu dicocokkan.

**Buku perkiraan.** Buat lima kolom: tanggal, pertanyaan, perkiraan dan rentang, hasil nyata, catatan penyebab selisih. Pilih hal yang jawabannya muncul dalam satu atau dua minggu: jumlah pesanan minggu depan, jam menyelesaikan satu fitur, jumlah balasan dari sepuluh penawaran.

**Kalibrasi.** Kalau kamu memberi rentang yang menurutmu "90 persen yakin", sekitar 9 dari 10 kenyataan seharusnya jatuh di dalamnya. Banyak orang yang baru mulai menemukan hanya 4 atau 6 yang masuk. Artinya rentangnya terlalu sempit. Lebarkan, lalu periksa lagi setelah sepuluh perkiraan berikutnya. Jumlah sepuluh masih kecil, jadi jangan menyimpulkan terlalu keras.

**Arah kesalahan.** Catat apakah kamu lebih sering terlalu rendah atau terlalu tinggi. Selisih yang selalu searah adalah **bias sistematis** dan bisa dikoreksi. Selisih yang acak ke dua arah adalah ketidakpastian biasa.

Kembali ke latihan di awal: bila kamu menebak waktu membalas pesan minggu lalu, sekarang periksa stempel waktu percakapanmu, hitung jumlah sesi balas, kalikan perkiraan menit per sesi. Bandingkan dengan tebakan pertama.

### Memperkirakan bersama orang lain

Dua atau tiga orang yang memperkirakan secara terpisah sering lebih berguna daripada satu orang, asalkan urutannya benar. Bila semua berbicara bergantian, angka orang pertama, apalagi bila ia paling senior, menarik yang lain.

Cara sederhana:

1. Tiap orang menulis angka rendah, tengah, tinggi secara diam-diam.
2. Buka bersamaan.
3. Orang dengan angka tertinggi dan terendah menjelaskan alasannya lebih dulu.
4. Perbaiki asumsi, lalu tiap orang menulis sekali lagi.

Di Studio Kanvas, untuk satu fitur pembayaran, Bayu menulis 20 jam, Sinta 24 jam, Raka 12 jam. Alih-alih merata-rata menjadi sekitar 19, mereka bertanya pada Raka apa yang ia bayangkan. Raka menghitung tampilan saja. Bayu memasukkan pengujian dan penanganan pembayaran gagal. Selisih 8 jam itu bukan perbedaan selera, melainkan pekerjaan yang belum disepakati. Setelah daftar pekerjaan diselaraskan, ketiganya menulis 22, 24, dan 20 jam.

Nilai utama latihan ini adalah menemukan perbedaan pengertian. Kalau angka berbeda jauh, jangan buru-buru mencari titik tengah. Di usaha keluarga, berikan kesempatan orang yang lebih muda atau karyawan menulis lebih dulu; mereka sering tahu hambatan yang tidak terlihat oleh pemilik, tetapi enggan membantah setelah pemilik menyebut angka.

## 6.11 Latihan Terbimbing: Uang untuk Pesanan Hotel

Kapasitas baru separuh cerita. Pertanyaan berikutnya: berapa uang yang harus keluar sebelum hotel membayar? Kita kerjakan lengkap dengan tujuh langkah. Seluruh angka ilustrasi.

### Langkah 1 dan 2: besaran dan keputusan

Besarannya adalah kas yang harus disediakan untuk 1.000 lilin, dari belanja bahan sampai uang diterima. Keputusannya: apakah perlu meminta uang muka, dan berapa.

### Langkah 3: memecah

```
Kas keluar = bahan + sumbu dan wadah + kemasan + upah tambahan + kirim
Bahan      = jumlah lilin x berat per lilin / (1 - bagian hilang) x harga per kg
```

Biaya yang tidak berubah karena pesanan ini, misalnya sewa tempat dan gaji tetap yang dibayar ada atau tidak ada pesanan, tidak dimasukkan. Yang dihitung adalah uang tambahan yang keluar karena kamu menerima pesanan.

### Langkah 4: asumsi

| Asumsi | Rendah | Tengah | Tinggi | Asal |
|---|---|---|---|---|
| Berat per lilin (gram) | 80 | 80 | 80 | Contoh produk, bisa ditimbang |
| Bagian bahan hilang | 3% | 5% | 8% | Ingatan |
| Harga bahan per kg (Rp) | 30.000 | 35.000 | 45.000 | Nota lama; cek yang terbaru |
| Sumbu dan wadah per lilin (Rp) | 1.500 | 2.000 | 2.500 | Nota lama; cek yang terbaru |
| Kemasan per lilin (Rp) | 500 | 700 | 1.000 | Perkiraan Dina |
| Upah tambahan (Rp) | 0 | 600.000 | 1.200.000 | Tergantung perlu lembur atau tidak |
| Kirim (Rp) | 100.000 | 150.000 | 300.000 | Perkiraan |

### Langkah 5: hitung

```
Bahan tengah   = 1.000 x 0,08 / 0,95 x 35.000      = Rp2.947.368
Sumbu, wadah   = 1.000 x 2.000                     = Rp2.000.000
Kemasan        = 1.000 x 700                       = Rp700.000
Upah tambahan                                      = Rp600.000
Kirim                                              = Rp150.000
Total tengah                                       = sekitar Rp6,4 juta

Total rendah   = 2.474.227 + 1.500.000 + 500.000 + 0 + 100.000         = sekitar Rp4,6 juta
Total tinggi   = 3.913.043 + 2.500.000 + 1.000.000 + 1.200.000 + 300.000 = sekitar Rp8,9 juta
```

### Langkah 6: periksa

Uji cepat per lilin: 6,4 juta dibagi 1.000 adalah sekitar Rp6.400. Kalau harga jual ke hotel yang dibicarakan Rp9.000, sisanya Rp2.600 per lilin sebelum biaya tetap. Pada skenario tinggi (Rp8.900 per lilin), sisanya hampir habis. Ini temuan yang tidak diminta tetapi penting: harga bahan harus dicek ke pemasok sebelum harga disepakati.

### Langkah 7: laporkan dan tindak

"Kita perlu sekitar Rp6,4 juta di muka, bisa sampai Rp9 juta. Saran: minta uang muka 50 persen, minta harga bahan hari ini dari pemasok, dan jangan kunci harga jual lebih lama dari masa berlaku harga itu."

Waktu juga ikut dihitung. Bila bahan dibeli hari ke-1, lilin dikirim hari ke-12, dan hotel membayar 30 hari setelah kirim, uang tertahan sekitar 41 hari. Perputaran kas dan tempo dibahas di FIN2; di sini cukup diingat bahwa pesanan yang menguntungkan tetap bisa membuat kas kosong.

## 6.12 Estimasi dengan Kelompok: Permintaan Musim Ramai

Perkalian tunggal menyesatkan bila pelanggan berperilaku berbeda. Misalkan Dina ingin memperkirakan pesanan bulan depan. Rata-rata seluruh pelanggan tidak berarti banyak, karena hotel memesan besar dan jarang, toko memesan kecil dan rutin, dan pesanan perorangan datang musiman.

| Kelompok | Perhitungan | Rendah | Tengah | Tinggi |
|---|---|---|---|---|
| Hotel langganan | jumlah hotel x lilin per pesanan | 2 x 300 = 600 | 3 x 400 = 1.200 | 3 x 600 = 1.800 |
| Toko | jumlah toko x lilin per bulan | 8 x 60 = 480 | 10 x 80 = 800 | 12 x 100 = 1.200 |
| Perorangan dan acara | pesanan x lilin per pesanan | 3 x 50 = 150 | 5 x 80 = 400 | 8 x 120 = 960 |
| Jumlah | | 1.230 | 2.400 | 3.960 |

Keuntungan cara ini ada tiga. Pertama, kamu bisa melihat bahwa hotel adalah sumber ayunan terbesar: 1.200 lilin antara rendah dan tinggi. Menelepon tiga hotel untuk menanyakan rencana mereka lebih berguna daripada menghitung ulang rata-rata toko. Kedua, asumsi tiap kelompok bisa dicek oleh orang yang berbeda. Ketiga, saat hasil nyata datang, kamu tahu kelompok mana yang meleset.

Perhatikan syaratnya: kelompok tidak boleh tumpang tindih. Kalau sebuah toko juga menerima pesanan acara dan kamu menghitungnya di dua baris, totalnya menggelembung tanpa terlihat. Peramalan yang memakai riwayat beberapa bulan atau tahun, termasuk pola musim, dibahas di C05 bab 8. Bila riwayatmu cukup, pakai itu sebagai jalur kedua.

## 6.13 Memeriksa Angka yang Diberikan Orang Lain

Keterampilan memperkirakan juga melindungimu dari klaim. Saat mendengar angka besar, tanyakan empat hal.

1. **Satuan dan periodenya apa?** "Omzet 100 juta" sebulan dan setahun berbeda dua belas kali.
2. **Kalau dipecah, masuk akalkah?** Klaim bahwa satu kios menjual 500 lilin sehari berarti, bila buka 10 jam, satu lilin terjual setiap 72 detik tanpa henti.
3. **Dari mana asalnya?** Bab 5 sudah mengajarkan menelusuri sumber.
4. **Siapa yang diuntungkan bila kamu percaya?** Ini tidak membuktikan angkanya salah, hanya menentukan seberapa keras ia perlu diperiksa.

Contoh. Seorang penjual mesin berkata, "Mesin ini balik modal dalam tiga bulan." Harga mesin Rp15 juta (ilustrasi). Balik modal tiga bulan berarti penghematan atau tambahan laba Rp5 juta per bulan. Kalau mesin menghemat waktu dan upah per jam Rp15.000, itu berarti sekitar 333 jam dihemat per bulan:

```
15.000.000 / 3 = 5.000.000 per bulan
5.000.000 / 15.000 = 333 jam per bulan
```

Bila bengkelmu hanya punya tiga atau empat orang dengan sekitar 200 jam kerja masing-masing, menghemat 333 jam berarti hampir dua orang penuh. Kamu tidak perlu menuduh siapa pun berbohong. Cukup bertanya, "Penghematan 333 jam itu dari langkah yang mana?" Kalau jawabannya mengandaikan volume sepuluh kali volumemu, kamu sudah tahu keputusanmu.

## 6.14 Memakai AI untuk Memperkirakan

Asisten AI bisa membantu memecah besaran, menyarankan faktor yang terlupa, membuat rumus Excel, dan menantang asumsi. Ada batasnya:

- AI dapat memberi angka yang terdengar meyakinkan tanpa sumber yang bisa diperiksa. Perlakukan setiap angka darinya sebagai tebakan sampai kamu menemukan asalnya.
- AI tidak tahu cetakanmu, karyawanmu, atau pelangganmu kecuali kamu memberi tahu.
- Hitungan panjang perlu diperiksa ulang di lembar kerja.
- Jangan menempelkan nama pelanggan, nomor telepon, atau data keuangan rinci ke layanan yang syarat penyimpanan datanya tidak kamu pahami (cek yang terbaru).

Permintaan yang baik misalnya: "Saya ingin memperkirakan kapasitas cetak 12 hari. Ini rumus dan asumsi saya. Faktor apa yang belum masuk? Asumsi mana yang paling lemah? Jangan mengisi angka baru." Kalimat terakhir menjaga agar kamu tetap tahu mana angkamu.

Delegasi kepada orang pun sama: minta hasil disertai tabel asumsi. Perkiraan tanpa tabel asumsi tidak bisa kamu periksa, dan karenanya tidak bisa kamu pertanggungjawabkan.

## 6.15 Menyampaikan Perkiraan

Format singkat yang bisa dipakai:

1. Jawaban: "Kemungkinan sekitar 820 lilin, di bawah 1.000."
2. Rentang: "Antara sekitar 680 dan 1.230 bila hanya satu hal berubah."
3. Penentu: "Tergantung apakah bisa tiga siklus sehari."
4. Saran: "Tawarkan kirim dua kali; besok kami uji siklus ketiga."
5. Batas berlaku: "Perkiraan ini gugur bila ada pesanan mendesak lain."

Sesuaikan dengan pendengar. Pak Hasan mungkin tidak mau melihat tabel; ia mau tahu "cukup atau tidak, dan apa yang harus dicek". Tabel tetap disimpan untuk siapa pun yang ingin membantah. Menyusun jawaban dari banyak temuan menjadi pesan yang utuh adalah pokok bab 7.

### Lembar estimasi satu halaman

Simpan setiap perkiraan penting dalam bentuk yang sama, di buku atau di lembar kerja:

```
Pertanyaan : Sanggup 1.000 lilin dalam 12 hari kerja?
Keputusan  : Terima penuh, bertahap, atau tolak
Rumus      : lubang x siklus x hari x lolos x bagian kapasitas
Asumsi     : 60 (pasti), 2 (sedang), 12 (pasti), 95% (rendah), 60% (rendah)
Hasil      : 650 / 820 / 1.470
Penentu    : siklus per hari, jadwal pesanan lain
Dicek      : uji tiga siklus satu hari
Tanggal    : (isi); dicocokkan setelah pengiriman
Hasil nyata: (isi)
```

Di Excel, taruh setiap asumsi pada sel tersendiri dengan kolom rendah, tengah, tinggi, lalu tulis rumus yang merujuk ke sel itu. Jangan mengetik angka langsung di dalam rumus, karena angka yang tersembunyi tidak akan pernah diperiksa. Beri warna atau tanda pada sel yang masih tebakan. Saat data nyata datang, cukup satu sel yang diganti, dan seluruh hasil ikut berubah. Dasar menyusun model seperti ini ada di PRE3.

## 6.16 Studi Kasus

### Kasus 1: Pelita Jaya dan pesanan hotel

Hotel meminta 1.000 lilin dalam 12 hari kerja. Dina membuat tabel asumsi di atas, mendapat rentang 650 sampai 1.470 dengan tengah sekitar 820. Pak Hasan yakin sanggup: "Dulu pernah kirim seribu lebih." Dina menanyakan kapan. Ternyata waktu itu dua minggu penuh tanpa pesanan lain dan dibantu seorang kerabat.

Itu bukan bukti bahwa Pak Hasan salah, melainkan petunjuk tentang kondisi yang dibutuhkan. Mereka menguji satu hari dengan tiga siklus. Siklus ketiga selesai, tetapi 8 dari 60 lilin permukaannya cekung, sehingga lolos mutu siklus itu sekitar 87 persen. Satu percobaan belum membuktikan angka itu, tetapi cukup untuk memakai skenario yang lebih hati-hati. Dina mengusulkan kepada hotel dua kali pengiriman, dengan jumlah pertama yang aman, dan menyebut terus terang alasannya. Hotel bisa setuju atau mencari pemasok tambahan; keduanya lebih baik daripada janji yang gagal pada hari ke-12.

Pertanyaan untuk dipikirkan: apa yang akan kamu ubah bila hotel menolak pengiriman bertahap?

### Kasus 2: Studio Kanvas dan buletin berbayar

Sinta mengusulkan buletin berbayar. Raka berkata, "Audiens kita ribuan, pasti laku." Bayu memecahnya sebagai corong (semua angka ilustrasi):

| Tahap | Rendah | Tengah | Tinggi |
|---|---|---|---|
| Pengikut dan daftar email | 4.000 | 4.000 | 4.000 |
| Bagian yang rutin membuka | 20% | 30% | 40% |
| Bagian pembuka yang mau membayar | 0,5% | 2% | 4% |
| Harga per bulan (Rp) | 50.000 | 50.000 | 50.000 |

```
Pelanggan tengah = 4.000 x 30% x 2%   = 24
Pendapatan       = 24 x 50.000        = Rp1.200.000 per bulan
Rendah           = 4.000 x 20% x 0,5% = 4 pelanggan, Rp200.000
Tinggi           = 4.000 x 40% x 4%   = 64 pelanggan, Rp3.200.000
```

Biaya waktunya diperkirakan 25 jam sebulan, dengan nilai Rp125.000 per jam.

```
Biaya per bulan = 25 x 125.000 = Rp3.125.000
Pelanggan impas = 3.125.000 / 50.000 = 62,5, jadi 63 orang
Konversi impas pada pembuka 30% = 62,5 / 1.200 = 5,2%
```

Hanya skenario tinggi yang melewati impas, itu pun tipis. Ini belum berarti ide buruk: buletin bisa mendatangkan klien jasa, yang nilainya tidak masuk hitungan ini. Tetapi manfaat itu harus disebut sebagai tujuan tersendiri dengan ukuran sendiri, bukan ditambahkan diam-diam agar angkanya tampak baik. Keputusan: uji pra-daftar dengan janji yang jelas tentang apa yang dijual dan kapan terbit, tanpa menarik uang sebelum produknya siap. Kalau sedikit yang mendaftar, biaya yang hilang kecil.

### Kasus 3: Berapa kerugian dari lilin cacat

Di sebuah bengkel fiktif lain, pemilik ingin membeli cetakan baru Rp5.000.000 untuk mengurangi cacat. Perkiraan kasar setahun:

| Asumsi | Rendah | Tengah | Tinggi |
|---|---|---|---|
| Lilin per minggu | 400 | 600 | 900 |
| Minggu kerja | 48 | 50 | 52 |
| Bagian cacat | 3% | 6% | 10% |
| Biaya lebur ulang per lilin (Rp) | 400 | 600 | 900 |

```
Tengah = 600 x 50 x 6% x 600  = Rp1.080.000
Rendah = 400 x 48 x 3% x 400  = Rp230.400
Tinggi = 900 x 52 x 10% x 900 = Rp4.212.000
```

Ditambah waktu pengerjaan ulang satu menit per lilin cacat pada nilai tengah: 1.800 menit atau 30 jam, pada Rp15.000 per jam berarti Rp450.000. Total tengah sekitar Rp1,5 juta setahun.

Cetakan baru tidak akan menghapus seluruh cacat. Bila hanya memangkas separuhnya, hematnya sekitar Rp750.000 setahun dan modal kembali setelah kurang lebih enam setengah tahun. Kecuali ada alasan lain, misalnya pembeli menolak kiriman karena cacat, pembelian itu lemah. Langkah murah yang lebih dulu adalah mencatat jenis cacat selama dua minggu, karena bila penyebabnya suhu atau waktu tuang, cetakan baru tidak menolong. Pengendalian cacat dibahas di OPS2.

## 6.17 Kesalahan Umum

- **Memberi satu angka tanpa rentang.** Pendengar akan memperlakukannya sebagai fakta.
- **Menyembunyikan asumsi.** Tidak ada yang bisa memperbaiki yang tidak terlihat.
- **Mengatur asumsi sampai hasilnya menyenangkan.** Tulis asumsi sebelum menghitung totalnya.
- **Mencampur periode dan satuan.** Selalu tulis satuan di tiap faktor.
- **Mengira semua asumsi sama penting.** Uji ayunan dulu, baru cari data.
- **Menganggap "1 persen saja dari pasar" sebagai argumen.** Persentase dari angka raksasa tidak menjelaskan bagaimana kamu menjangkau satu pembeli pun.
- **Memakai kapasitas penuh sebagai perkiraan produksi.** Sisakan ruang untuk gangguan.
- **Tidak pernah mencocokkan dengan kenyataan.** Tanpa itu, kamu tidak belajar.
- **Menganggap perkiraan sebagai janji.** Saat meneruskannya kepada orang lain, sertakan batas berlakunya.

## Rangkuman

Estimasi adalah cara mendapat jawaban yang cukup baik ketika data belum tersedia. Rumuskan besaran dan keputusan yang bergantung padanya, pecah menjadi bagian yang bisa dijawab, isi asumsi beserta asal dan keyakinannya, lalu hitung rentang. Cari asumsi yang paling mengayunkan hasil dan periksa yang itu. Uji dengan jalur kedua, terutama hasil yang pernah terjadi di kenyataan. Perkiraan cukup bila seluruh rentangnya berada di satu sisi batas keputusan; bila tidak, cari data atau pilih tindakan yang tahan salah. Untuk waktu pekerjaan, pakai rasio dari proyek yang sudah selesai. Catat perkiraan dan cocokkan agar ketajamanmu naik.

Satu pertanyaan penutup yang layak dibawa ke setiap perkiraan: bila angkamu meleset dua kali lipat, apa yang rusak, siapa yang menanggung, dan apa yang bisa kamu siapkan sekarang agar kerugiannya kecil? Jawabannya sering lebih berguna daripada memperhalus angka itu sendiri, dan membantumu tidur lebih tenang setelah menyanggupi sesuatu.

## Glosarium

- **Estimasi:** perkiraan besaran dari bagian yang lebih mudah diketahui.
- **Asumsi:** nilai yang dianggap berlaku untuk menghitung, belum tentu terukur.
- **Rentang:** nilai rendah sampai tinggi yang masih wajar.
- **Rata-rata geometrik:** akar hasil kali dua nilai, titik tengah untuk selisih kelipatan.
- **Analisis sensitivitas:** memeriksa perubahan hasil ketika satu asumsi diubah.
- **Diagram tornado:** grafik ayunan hasil per asumsi, diurutkan dari terbesar.
- **Kelas pembanding:** kumpulan kasus serupa yang sudah selesai sebagai dasar perkiraan.
- **Kekeliruan perencanaan:** kecenderungan meremehkan waktu dan biaya pekerjaan.
- **Kalibrasi:** kesesuaian antara tingkat keyakinan dan seberapa sering kamu benar.
- **Presisi palsu:** angka yang tampak lebih teliti daripada pengetahuan di baliknya.
- **Titik impas:** nilai di mana manfaat sama dengan biaya.

## Soal Latihan

### A. Konsep

1. Apa tiga syarat agar sebuah perkiraan disebut jujur?
2. Mengapa memecah besaran membantu, dan kapan memecah lebih jauh tidak lagi berguna?
3. Jelaskan perbedaan antara rentang dan satu angka tunggal dalam pengaruhnya terhadap keputusan.
4. Mengapa analisis sensitivitas sebaiknya dilakukan sebelum mengumpulkan data tambahan?
5. Apa itu kekeliruan perencanaan, dan bagaimana kelas pembanding membantu?

### B. Hitungan dan Penerapan

6. Pesanan 1.500 lilin, masing-masing 60 gram. Bahan yang hilang saat proses diperkirakan 4 persen dari bahan yang disiapkan. Berapa kilogram bahan yang harus disiapkan?
7. Sebuah lapak diperkirakan didatangi 40 sampai 80 orang per hari (tengah 60), 10 sampai 20 persen membeli (tengah 15 persen), nilai belanja Rp30.000 sampai Rp50.000 (tengah Rp40.000), buka 26 hari sebulan. Hitung pendapatan bulanan rendah, tengah, tinggi, dan rata-rata geometrik batas rendah dan tinggi.
8. Laba = jumlah x (harga - biaya variabel) - biaya tetap, dengan jumlah 400, harga Rp25.000, biaya variabel Rp15.000, biaya tetap Rp2.500.000. Ubah masing-masing masukan sebesar 20 persen ke bawah dan ke atas, satu per satu. Urutkan berdasarkan ayunan laba.
9. Cetakan 40 lubang, 3 siklus sehari, 92 persen lolos mutu, 20 hari. Berapa lilin baik yang dihasilkan? Bila pesanan 2.500, berapa kekurangannya dan berapa siklus per hari yang diperlukan?
10. Rasio nyata terhadap perkiraan lima proyek: 1,0; 1,25; 1,5; 1,6; 2,0. Proyek baru diperkirakan tim 60 jam. Beri perkiraan terkoreksi dan rentangnya.

### C. Kasus

11. Raka menulis: "Penduduk negara ini ratusan juta. Kalau 1 persen saja memakai aplikasi kita dengan Rp20.000 sebulan, kita kaya." Studio beranggota tiga orang dan belum punya pengguna. Tunjukkan masalahnya, lalu susun cara memperkirakan yang lebih jujur.
12. Sebuah toko meminta 3.000 lilin dalam tiga minggu, dengan denda bila terlambat. Kapasitas yang pernah terbukti 100 lilin per hari, enam hari seminggu, dan separuhnya sudah terpakai pesanan lain. Pak Hasan ingin langsung menyanggupi karena nilainya besar. Buat perkiraan, lalu tulis saran yang kamu sampaikan, termasuk hal yang harus dicek.

## Tugas Lapangan: Satu Perkiraan dari Awal sampai Dicocokkan

Pilih satu pertanyaan nyata dari usahamu yang jawabannya bisa diketahui dalam dua minggu. Misalnya jam yang dibutuhkan satu pesanan, jumlah bahan untuk sebulan, atau jumlah balasan dari penawaran.

1. Tulis besaran, satuan, periode, dan keputusan yang bergantung padanya.
2. Susun rumus dan tabel asumsi dengan asal serta keyakinan.
3. Hitung rendah, tengah, tinggi.
4. Buat tabel ayunan dan tentukan satu asumsi yang akan dicek.
5. Cari jalur kedua.
6. Tulis pesan lima baris seperti di bagian 6.15, lalu bagikan kepada orang yang akan terkena keputusan itu dan minta ia membantah satu asumsi.
7. Setelah hasil nyata muncul, isi buku perkiraan: selisih, penyebab, dan apa yang akan kamu ubah.

Jangan mencantumkan data pribadi pelanggan dalam lembar yang dibagikan.

## Bacaan Lanjutan

- Lawrence Weinstein dan John A. Adam, *Guesstimation*. Latihan memperkirakan besaran dari nol.
- Sanjoy Mahajan, *Street-Fighting Mathematics*. Teknik hitung kasar; sebagian bab cukup matematis.
- Douglas W. Hubbard, *How to Measure Anything*. Kalibrasi dan cara memberi angka pada hal yang tampak tidak terukur.
- Philip E. Tetlock dan Dan Gardner, *Superforecasting*. Kebiasaan orang yang perkiraannya lebih akurat, termasuk mencatat dan memperbarui.
- Daniel Kahneman, *Thinking, Fast and Slow*. Penjangkaran dan kekeliruan perencanaan.
