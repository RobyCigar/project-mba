# Bab 6. Risiko Platform

> AIM2 Ekonomi dan Model Bisnis AI. Bab 5 membahas apa yang melindungi usahamu. Bab ini membahas apa yang bisa mengguncangnya dari bawah: pemasok model, cloud, dan platform tempat kamu berdiri. Siapkan spreadsheet untuk menghitung skenario.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Memetakan ketergantungan sebuah produk AI pada pihak lain.
2. Membedakan jenis risiko platform: harga, kualitas, ketersediaan, kebijakan, persaingan dari pemasok, dan substitusi.
3. Menghitung pengaruh perubahan harga model dan kurs terhadap margin dan laba, serta mencari titik impasnya.
4. Menyusun register risiko dengan taksiran peluang dan dampak.
5. Menilai apakah sebuah langkah mitigasi layak dibiayai.
6. Membuat rencana kontingensi dengan pemicu yang jelas.

## Cara Belajar Bab Ini

Alokasikan sekitar satu minggu. Kerjakan hitungan di 6.4 dan 6.5 dengan spreadsheet, lalu ubah angkanya sendiri dan lihat apa yang paling mengguncang laba. Saat membaca studi kasus, tulis keputusanmu sebelum membaca pertanyaan penutup.

Semua harga, tarif token, dan kurs di bab ini adalah **angka karangan untuk latihan (ilustrasi terpisah)**. Harga model AI, nama model, paket, dan syarat layanan penyedia berubah cepat. Sebelum mengambil keputusan nyata, **cek yang terbaru** di halaman resmi penyedia dan baca syarat layanannya.

Prasyarat: biaya inferensi dan margin kotor dari bab 3, serta switching cost dari bab 5.

## 6.1 Berdiri di Atas Tanah Orang

Bayangkan kamu membuka warung di halaman milik orang lain. Pemilik halaman ramah, sewanya murah, dan lalu lintasnya ramai. Selama ia senang, semuanya baik. Tetapi ia bisa menaikkan sewa, mengubah jam buka pagar, melarang jenis dagangan tertentu, atau membuka warungnya sendiri di sebelahmu.

Produk AI kecil sering berada di posisi itu. Kamu membuat aplikasi, tetapi "otaknya" disewa lewat API, server-nya disewa dari cloud, pelanggannya datang lewat toko aplikasi, mesin pencari, atau platform pesan, dan pembayarannya lewat penyedia lain. Tiap lapisan itu punya pemilik dengan kepentingannya sendiri.

**Platform** adalah fondasi yang di atasnya pihak lain membangun produk atau bertransaksi. **Risiko platform** (platform risk) adalah kemungkinan keputusan atau gangguan pada platform itu merugikan usahamu, padahal kamu tidak mengendalikannya.

Ketergantungan bukan kesalahan. Tanpa platform, tim tiga orang tidak mungkin membangun produk dengan kemampuan bahasa yang canggih. Yang keliru adalah bergantung **tanpa tahu**, tanpa menghitung, dan tanpa rencana.

### Contoh nyata dari dunia digital

Beberapa peristiwa publik menunjukkan polanya:

- **Zynga**, pembuat game sosial, tumbuh besar di atas Facebook. Ketika aturan dan cara Facebook mempromosikan aplikasi berubah, ketergantungan itu terasa sangat mahal.
- Pada 2023, **Twitter** (sekarang X) dan **Reddit** mengubah akses API menjadi jauh lebih mahal atau lebih terbatas. Sejumlah aplikasi pihak ketiga berhenti beroperasi, termasuk Apollo, aplikasi pembaca Reddit yang populer.
- Perubahan privasi Apple pada iOS sekitar 2021, yang mewajibkan izin pelacakan, memengaruhi cara banyak bisnis mengukur dan menargetkan iklan.

Ketiganya punya pelajaran sama: pemilik platform bisa mengubah aturan main dengan alasan yang masuk akal dari sisi mereka, dan pihak yang menumpang menanggung akibatnya.

## 6.2 Peta Ketergantungan

Langkah pertama mengelola risiko adalah melihatnya. Buat peta berisi setiap pihak luar yang kalau berubah akan mengganggu layananmu.

| Lapisan | Contoh ketergantungan | Pertanyaan yang harus dijawab |
|---|---|---|
| Model | API model bahasa atau gambar | Kalau besok tidak tersedia, apa yang terjadi? |
| Cloud | Server, penyimpanan, basis data | Bisakah dipindahkan? Berapa lama? |
| Tooling | Pustaka, layanan pencarian dokumen, pemantauan | Siapa yang memeliharanya? |
| Distribusi | Mesin pencari, media sosial, toko aplikasi, aplikasi pesan | Berapa persen pelanggan datang dari sini? |
| Pembayaran | Payment gateway, rekening | Apa yang terjadi kalau akun dibekukan? |
| Data | Akses ke sistem atau data klien | Siapa yang bisa mencabut akses? |
| Orang | Satu orang yang paham integrasi | Kalau ia sakit sebulan? |

Perhatikan baris terakhir. Ketergantungan tidak selalu pada perusahaan. Pabrik Lilin Pelita Jaya (fiktif) punya ketergantungan pada Pak Hasan untuk takaran warna. Polanya sama: satu titik yang kalau hilang, pekerjaan berhenti.

### Seberapa dalam ketergantungannya

Untuk tiap ketergantungan, nilai tiga hal:

1. **Kekritisan**: apakah layanan berhenti total, turun mutu, atau hanya terganggu?
2. **Alternatif**: ada pengganti yang setara? Berapa banyak?
3. **Biaya pindah**: berapa hari kerja dan rupiah untuk beralih?

Ketergantungan yang paling berbahaya adalah yang kritis, tanpa alternatif, dan mahal dipindah. Model bahasa biasanya kritis, punya beberapa alternatif, dan biaya pindahnya lebih besar daripada kelihatannya, karena prompt, format keluaran, dan perilaku tiap model berbeda.

## 6.3 Jenis-Jenis Risiko Platform

### Risiko harga

Penyedia menaikkan harga, mengubah cara menghitung (misalnya tarif berbeda untuk input dan output, atau untuk konteks panjang), atau menghapus paket murah. Harga juga bisa turun. Penurunan harga tampak menguntungkan, tetapi pesaingmu ikut menikmatinya, sehingga harga jual di pasar bisa ikut turun.

### Risiko perubahan perilaku dan kualitas

Model diperbarui. Jawaban yang tadinya pendek menjadi panjang, format yang tadinya patuh menjadi longgar, atau kemampuan tertentu berubah. Tanpa pengujian, kamu baru tahu dari keluhan pelanggan.

### Risiko penghentian versi

Penyedia menghentikan model lama (deprecation). Kamu harus pindah ke versi baru dalam tenggat tertentu, mengulang pengujian, dan menyesuaikan prompt. Ini bukan kemungkinan kecil. Anggap sebagai biaya rutin yang akan terjadi, bukan kejadian langka.

Contoh: Kanvas Balas diatur supaya selalu meneruskan keluhan pengembalian dana ke manusia. Setelah model diperbarui, sebagian keluhan yang ditulis dengan bahasa santai dijawab sendiri oleh sistem, bahkan dengan janji pengembalian. Kodenya tidak berubah dan tidak ada pesan galat. Satu-satunya cara menangkapnya sebelum pelanggan adalah **uji regresi**, yaitu menjalankan ulang sekumpulan kasus penting setiap kali ada perubahan, lalu memeriksa apakah yang dulu benar masih benar. Karena itu, sematkan versi model tertentu kalau penyedia menyediakannya, dan perbarui dengan sengaja setelah diuji.

### Risiko ketersediaan

Gangguan layanan, kuota terlampaui, atau batas permintaan (rate limit) saat beban puncak. Pelanggan tidak peduli siapa penyebabnya. Di mata mereka, produkmulah yang rusak.

### Risiko kebijakan dan akun

Syarat layanan melarang jenis penggunaan tertentu, akunmu ditangguhkan karena dicurigai melanggar, atau layanan tidak tersedia di wilayah tertentu. Aturan pemerintah juga bisa berubah, misalnya soal pemindahan data ke luar negeri atau pelindungan data pribadi. Cek aturan terbaru.

### Risiko persaingan dari pemasok

Penyedia model atau platform merilis fitur yang sama dengan produkmu, sering sebagai bagian paket yang sudah dibayar pelanggan. Ini disebut **forward integration** (pemasok masuk ke lapisan di atasnya). Produk yang hanya berupa antarmuka tipis di atas model, sering disebut *wrapper*, paling rentan.

### Risiko substitusi

**Substitusi** adalah pelanggan memenuhi kebutuhannya dengan cara yang sama sekali berbeda. Bukan pesaing sejenis yang merebut, melainkan kebutuhan itu sendiri terpenuhi lewat jalan lain.

Contoh yang banyak dibahas adalah **Chegg**, perusahaan bantuan belajar di Amerika. Pada 2023, manajemennya menyatakan bahwa ChatGPT memengaruhi pertumbuhan pelanggan baru, dan harga sahamnya turun tajam. Pelajar tidak harus berlangganan layanan jawaban kalau bisa bertanya kepada asisten umum. Kebutuhannya tetap ada, tetapi jalan memenuhinya berubah.

### Risiko kurs

Kalau kamu membayar penyedia dalam mata uang asing dan menerima pendapatan dalam rupiah, pelemahan rupiah menaikkan biaya tanpa ada keputusan siapa pun di pihak penyedia. Ini sering terlupa karena tidak tertulis di halaman harga.

### Biaya pindah yang sering diremehkan

Orang sering berkata "tinggal ganti API". Coba hitung dengan jujur untuk Kanvas Balas (ilustrasi terpisah):

| Pekerjaan | Jam kerja |
|---|---|
| Menyesuaikan kode pemanggilan | 16 |
| Menulis ulang dan menyetel prompt | 40 |
| Menjalankan dan menilai uji | 32 |
| Memperbaiki format keluaran dan penanganan galat | 24 |
| Memantau dua minggu pertama | 28 |
| **Total** | **140** |

Dengan biaya Rp 85.000 per jam, totalnya Rp 11.900.000, belum termasuk fitur lain yang tertunda. Untuk tim tiga orang, 140 jam berarti hampir satu orang penuh selama sekitar satu bulan. Angka ini turun banyak kalau sudah ada modul perantara dan kumpulan uji. Itulah alasan ekonomi untuk menyiapkannya sebelum dibutuhkan.

Ini juga switching cost, tetapi kali ini kamu yang menanggung. Di bab 5 switching cost melindungimu karena pelanggan sulit pergi. Di sini ia melindungi pemasokmu karena kamu sulit pergi.

## 6.4 Menghitung Risiko Harga

Kita pakai satu produk sebagai contoh sepanjang bab: **Kanvas Balas**, asisten balasan pelanggan dari Studio Kanvas (software company fiktif). Semua angka ilustrasi terpisah.

| Data dasar | Nilai |
|---|---|
| Harga langganan per bulan | Rp 600.000 |
| Pemakaian per pelanggan per bulan | 6 juta token input, 1,2 juta token output |
| Tarif karangan input | USD 1 per 1 juta token |
| Tarif karangan output | USD 5 per 1 juta token |
| Kurs ilustrasi | Rp 16.000 per USD |
| Biaya variabel lain per pelanggan | Rp 48.000 |
| Pelanggan | 150 |
| Biaya tetap per bulan | Rp 36.000.000 |

Biaya AI per pelanggan:

```
Input  : 6 x USD 1   = USD 6
Output : 1,2 x USD 5 = USD 6
Total  : USD 12 x Rp 16.000 = Rp 192.000
```

Margin dan laba:

```
Margin kontribusi per pelanggan = 600.000 - 192.000 - 48.000 = Rp 360.000 (60%)
Laba per bulan = 150 x 360.000 - 36.000.000 = Rp 18.000.000
Pelanggan impas = 36.000.000 / 360.000 = 100
```

Kelihatannya sehat. Sekarang ubah satu hal pada satu waktu.

### Skenario harga model

| Skenario | Biaya AI per pelanggan | Margin per pelanggan | Margin % | Laba per bulan |
|---|---|---|---|---|
| Dasar | Rp 192.000 | Rp 360.000 | 60% | Rp 18.000.000 |
| Tarif model naik 50% | Rp 288.000 | Rp 264.000 | 44% | Rp 3.600.000 |
| Tarif model turun 50% | Rp 96.000 | Rp 456.000 | 76% | Rp 32.400.000 |

Kenaikan 50% pada tarif model memotong laba 80%. Penyebabnya adalah **daya ungkit**: biaya tetap tidak berubah, sehingga penurunan margin langsung menggerus laba.

Penurunan 50% tampak menyenangkan, tetapi jangan masukkan ke rencana. Kalau semua pesaing mendapat penghematan yang sama, sebagian besar akhirnya diberikan kepada pelanggan lewat harga yang lebih rendah atau fitur lebih banyak.

### Titik impas harga model

Pertanyaan yang lebih berguna daripada menebak skenario: **seberapa jauh tarif boleh naik sebelum laba habis?**

```
Margin minimal per pelanggan = biaya tetap / pelanggan = 36.000.000 / 150 = 240.000
Biaya AI maksimal = 600.000 - 48.000 - 240.000 = 312.000
Kelipatan tarif impas = 312.000 / 192.000 = 1,625
```

Tarif model boleh naik sampai sekitar 62,5% sebelum laba nol. Angka ini layak ditempel di dashboard, karena ia memberi tahu seberapa tebal bantalanmu.

### Pelanggan berat

Harga langganan tetap (flat) dengan biaya yang mengikuti pemakaian punya jebakan khusus. Rata-rata menyembunyikan pelanggan yang memakai jauh lebih banyak.

Misalkan 10% pelanggan memakai lima kali rata-rata. Biaya AI mereka Rp 960.000 per bulan:

```
Margin pelanggan berat = 600.000 - 960.000 - 48.000 = -Rp 408.000
Rata-rata biaya AI     = 0,9 x 192.000 + 0,1 x 960.000 = Rp 268.800
Margin rata-rata       = 600.000 - 268.800 - 48.000 = Rp 283.200 (47%)
Laba                   = 150 x 283.200 - 36.000.000 = Rp 6.480.000
```

Satu dari sepuluh pelanggan yang boros memangkas laba dari Rp 18 juta menjadi sekitar Rp 6,5 juta. Pilihan penanganannya: batas pemakaian wajar (fair use), paket bertingkat, biaya tambahan di atas kuota, atau tagihan berbasis pemakaian seperti dibahas di bab 4. Dengan batas tiga kali rata-rata (biaya AI Rp 576.000), pelanggan berat hampir impas (rugi Rp 24.000), jauh lebih terkendali.

## 6.5 Kurs dan Gabungan Guncangan

Sekarang kurs melemah 10%, dari Rp 16.000 menjadi Rp 17.600 (ilustrasi terpisah).

```
Biaya AI = USD 12 x 17.600 = Rp 211.200
Margin   = 600.000 - 211.200 - 48.000 = Rp 340.800
Laba     = 150 x 340.800 - 36.000.000 = Rp 15.120.000
```

Sendirian, pelemahan itu terasa tetapi tidak gawat. Masalah muncul saat guncangan datang bersamaan.

| Skenario | Margin per pelanggan | Laba per bulan |
|---|---|---|
| Dasar | Rp 360.000 | Rp 18.000.000 |
| Kurs melemah 10% | Rp 340.800 | Rp 15.120.000 |
| Tarif naik 50% | Rp 264.000 | Rp 3.600.000 |
| Tarif naik 50% dan kurs melemah 10% | Rp 235.200 | rugi Rp 720.000 |
| Kehilangan 30% pelanggan (substitusi) | Rp 360.000 | Rp 1.800.000 |

Baris terakhir penting. Kehilangan 45 dari 150 pelanggan, tanpa perubahan harga apa pun, memangkas laba 90%. Risiko substitusi sering lebih mematikan daripada risiko harga, dan lebih sulit dilihat datang.

### Analisis sensitivitas dalam satu kalimat

Pakai kalimat ini untuk tiap variabel: "Kalau variabel X berubah sebesar Y, laba berubah dari A menjadi B." Lalu urutkan dari yang dampaknya terbesar. Di contoh ini urutannya kira-kira: kehilangan pelanggan, tarif model, pelanggan berat, lalu kurs. Urutan ini menentukan ke mana waktu mitigasi diberikan. Teknik skenario yang lebih rinci dibahas di C03 Corporate Finance dan dipakai lagi di AIM4.

### Risiko pada kanal distribusi

Harga model mudah dihitung, sehingga sering mendapat seluruh perhatian. Padahal kanal pelanggan bisa sama rapuhnya. Misalkan Studio Kanvas mendapat 15 pelanggan baru per bulan untuk Kanvas Balas, 12 di antaranya dari pencarian di internet, sementara 3 dari mitra (ilustrasi terpisah). Churn bulanan 8%. Dengan 150 pelanggan, mereka kehilangan sekitar 12 pelanggan per bulan, sehingga masih tumbuh 3 per bulan.

Sekarang peringkat di mesin pencari turun dan pelanggan dari kanal itu tinggal 6. Total pelanggan baru menjadi 9, sementara yang pergi 12. Usaha yang tadinya tumbuh sekarang menyusut, tanpa satu pun perubahan pada produk atau harga. Dalam jangka panjang, jumlah pelanggan mengarah ke titik di mana yang masuk sama dengan yang keluar:

```
Pelanggan jangka panjang = pelanggan baru per bulan / churn bulanan
Sebelum: 15 / 0,08 = sekitar 188
Sesudah:  9 / 0,08 = sekitar 113
```

Angka 113 sudah dekat dengan titik impas 100 pelanggan. Ukuran yang perlu dipantau adalah persentase pelanggan baru dari kanal terbesar, di sini 80%. Mitigasinya membangun kanal yang kamu kendalikan: daftar email, komunitas, rujukan pelanggan, dan mitra. Itu butuh waktu berbulan-bulan, jadi dibangun saat kanal utama masih sehat.

## 6.6 Mengenali Ancaman Substitusi

Substitusi jarang datang dengan pengumuman. Beberapa tanda dini:

- Pelanggan berkata "kami coba dulu pakai asisten umum" saat ditawari.
- Fitur inti produkmu muncul di aplikasi yang sudah mereka pakai.
- Pertanyaan dukungan bergeser dari "bagaimana caranya" menjadi "mengapa harus bayar ini".
- Pemakaian per pelanggan menurun pelan sebelum mereka berhenti.

Uji sederhana yang jujur: ambil lima tugas nyata pelanggan, kerjakan dengan asisten umum yang tersedia luas, dan bandingkan hasilnya dengan produkmu. Catat mutu, waktu, dan kemudahan. Kalau asisten umum mencapai 80% hasil dengan usaha serupa, produkmu perlu nilai tambah yang jelas: integrasi, data klien, alur persetujuan, tanggung jawab, atau dukungan manusia. Itu semua sumber keunggulan dari bab 5. Lakukan uji ini berkala karena kemampuan model berubah.

Perhatikan juga substitusi yang membantu. Kalau asisten umum mengambil pekerjaan sederhana, permintaan bisa bergeser ke pekerjaan yang lebih rumit, seperti merapikan proses, menyiapkan data, dan memastikan hasil benar. Ancaman di satu lapisan bisa membuka peluang di lapisan jasa (lihat rantai nilai di bab 2).

### Membaca syarat layanan sebagai manajer

Sebagian besar risiko kebijakan sebenarnya tertulis, hanya jarang dibaca. Kamu tidak perlu menjadi ahli hukum untuk memeriksanya, tetapi perlu tahu apa yang dicari. Sebelum membangun di atas sebuah penyedia, dan setiap kali ada pemberitahuan perubahan, jawab pertanyaan berikut dengan mengutip dokumen resmi yang berlaku:

1. Penggunaan apa yang dilarang atau dibatasi, dan apakah salah satu klienmu berada di bidang itu?
2. Apakah data yang kamu kirim dipakai untuk melatih model? Adakah pengaturan untuk menolaknya?
3. Berapa lama data disimpan, dan di wilayah mana diproses?
4. Berapa lama pemberitahuan sebelum harga berubah atau model dihentikan?
5. Dalam kondisi apa akun bisa ditangguhkan, dan bagaimana cara mengajukan keberatan?
6. Apa jaminan ketersediaan, kalau ada, dan apa ganti ruginya?

Catat jawaban beserta tanggal pengecekannya dalam satu halaman. Jawabannya berbeda antar penyedia, antar paket, dan bisa berubah, jadi **cek yang terbaru**. Perhatikan juga kewajibanmu sendiri ke bawah: apa yang kamu janjikan kepada klien tentang data mereka tidak boleh lebih longgar atau lebih ketat daripada yang benar-benar bisa kamu jamin lewat penyedia. Bab 9 membahas data, privasi, dan kewajiban ini lebih dalam.

Satu pertanyaan penutup untuk tiap jawaban: kalau ketentuan ini berubah ke arah yang paling merugikan, bagian produk mana yang berhenti? Jawabannya masuk ke register risiko di 6.8.

## 6.7 Ketika Pemasok Menjadi Pesaing

Penyedia platform punya keuntungan struktural: mereka melihat pola pemakaian secara luas, biaya modelnya sendiri, dan pelanggan sudah ada di dalam aplikasi mereka. Sejauh mana mereka memakai data pelanggan API diatur dalam syarat masing-masing, jadi baca ketentuan yang berlaku.

Kamu bisa menilai seberapa mungkin produkmu menjadi fitur bawaan dengan pertanyaan berikut:

| Pertanyaan | Jika jawabannya "ya", risiko naik |
|---|---|
| Apakah nilainya hampir seluruhnya berasal dari model? | Ya |
| Apakah kebutuhannya umum di banyak industri? | Ya |
| Apakah bisa dipakai tanpa integrasi ke sistem klien? | Ya |
| Apakah pasarnya cukup besar untuk menarik pemain besar? | Ya |
| Apakah tidak perlu pengetahuan lokal atau tanggung jawab manusia? | Ya |

Semakin banyak "ya", semakin pendek umur keunggulanmu. Jalan keluarnya bukan menghindari AI, melainkan berdiri di tempat yang tidak ingin ditempati pemasok: urusan khusus satu industri, kerja lapangan, integrasi yang merepotkan, dan tanggung jawab yang harus dipikul oleh pihak dekat dengan klien.

## 6.8 Register Risiko

**Register risiko** adalah daftar risiko beserta penilaian dan tindakannya. Cara sederhana menilai adalah **nilai harapan kerugian** (expected loss).

```
Expected loss = peluang terjadi dalam periode x dampak rupiah kalau terjadi
```

Contoh register Kanvas Balas untuk 12 bulan (semua peluang dan dampak adalah taksiran ilustrasi):

| Risiko | Peluang | Dampak setahun | Expected loss |
|---|---|---|---|
| Tarif model naik 50% | 20% | Rp 172.800.000 | Rp 34.560.000 |
| Model yang dipakai dihentikan | 80% | Rp 12.000.000 | Rp 9.600.000 |
| Gangguan layanan yang berarti | 90% | Rp 5.000.000 | Rp 4.500.000 |
| Pemasok merilis fitur serupa | 25% | Rp 194.400.000 | Rp 48.600.000 |
| Akun ditangguhkan | 3% | Rp 100.000.000 | Rp 3.000.000 |
| Aturan data berubah | 30% | Rp 20.000.000 | Rp 6.000.000 |

Dampak tarif berasal dari selisih laba (Rp 18 juta dikurangi Rp 3,6 juta, dikali 12). Dampak fitur serupa diasumsikan setara kehilangan 30% pelanggan selama setahun penuh (Rp 18 juta dikurangi Rp 1,8 juta, dikali 12).

Urutkan: fitur serupa, kenaikan tarif, penghentian model, aturan data, gangguan, penangguhan akun.

### Keterbatasan expected loss

Angka ini membantu menyusun prioritas, tetapi punya dua kelemahan. Pertama, peluangnya taksiran, sering berupa rasa. Kedua, ia meratakan kejadian langka yang mematikan. Penangguhan akun hanya bernilai Rp 3 juta secara harapan, padahal kalau benar terjadi, layanan bisa mati. Karena itu, tambahkan satu kolom: **apakah usaha masih hidup kalau ini terjadi?** Untuk risiko yang jawabannya "tidak", siapkan rencana cadangan walaupun expected loss-nya kecil.

## 6.9 Mitigasi

Ada empat cara umum menghadapi risiko: **hindari**, **kurangi**, **alihkan** (lewat kontrak atau asuransi), dan **terima** dengan sadar. Berikut alat yang khusus berguna untuk produk AI.

### Lapisan perantara dan penyedia cadangan

Susun kode sehingga panggilan ke model lewat satu modul sendiri. Ganti penyedia cukup mengubah modul itu dan prompt terkait, bukan seluruh aplikasi. Siapkan penyedia kedua dan uji secara berkala. Cadangan yang tidak pernah diuji hanyalah harapan.

### Kumpulan uji sendiri

**Evaluation set** adalah kumpulan contoh pertanyaan nyata beserta jawaban yang dianggap baik. Dengan itu, kamu bisa mencoba model baru dalam hitungan jam: jalankan, bandingkan, putuskan. Ini barangkali investasi mitigasi paling berharga, sekaligus bagian dari keunggulan data di bab 5. Cara mengukur kualitas dibahas di bab 8.

### Menurunkan biaya dengan routing

**Routing** berarti mengarahkan tugas mudah ke model kecil yang murah dan tugas sulit ke model besar. Misalkan 60% permintaan bisa dilayani model kecil yang biayanya seperlima (ilustrasi terpisah).

```
Biaya AI baru = 192.000 x (0,4 + 0,6 x 0,2) = 192.000 x 0,52 = Rp 99.840
Margin baru   = 600.000 - 99.840 - 48.000 = Rp 452.160 (75%)
```

Kalau pengerjaan routing menghabiskan Rp 30.000.000 sekali, penghematannya Rp 92.160 x 150 = Rp 13.824.000 per bulan, balik modal sekitar 2,2 bulan. Ketentuannya: mutu harus tetap diterima. Penghematan yang membuat pelanggan pergi bukan penghematan.

Cara lain: **caching** (menyimpan jawaban atau bagian konteks yang sering diulang), memendekkan konteks yang dikirim, membatasi panjang jawaban, dan memproses tugas tidak mendesak secara batch kalau penyedia menawarkan tarif khusus (cek yang terbaru).

### Model terbuka di server sendiri

**Open-weight model** adalah model yang bobotnya bisa diunduh dan dijalankan sendiri, dengan lisensi tertentu yang harus dibaca. Ini mengurangi ketergantungan pada satu penyedia API, tetapi menambah ketergantungan pada server, keahlian, dan pemeliharaan. Untuk tim kecil, biaya tetapnya bisa lebih mahal daripada API, kecuali volumenya besar atau klien mensyaratkan data tidak keluar. Hitung dulu, jangan memilih karena gengsi.

### Menilai apakah mitigasi layak

Tim mempertimbangkan penyedia cadangan: biaya persiapan Rp 15.000.000 ditambah pemeliharaan Rp 1.000.000 per bulan, sehingga Rp 27.000.000 di tahun pertama. Taksiran penurunan expected loss (ilustrasi terpisah):

| Risiko | Sebelum | Sesudah | Penurunan |
|---|---|---|---|
| Kenaikan tarif | Rp 34.560.000 | Rp 20.000.000 | Rp 14.560.000 |
| Gangguan layanan | Rp 4.500.000 | Rp 1.000.000 | Rp 3.500.000 |
| Akun ditangguhkan | Rp 3.000.000 | Rp 500.000 | Rp 2.500.000 |
| **Total** |  |  | **Rp 20.560.000** |

Di tahun pertama, penurunan Rp 20,56 juta lebih kecil daripada biaya Rp 27 juta. Di tahun kedua, biayanya tinggal Rp 12 juta, sehingga menjadi layak. Kalau dihitung dua tahun: manfaat Rp 41,12 juta melawan biaya Rp 39 juta, selisih tipis. Keputusan akhirnya bergantung pada pertimbangan yang tidak tertangkap angka: seberapa parah kalau layanan mati, dan apakah klien besar mensyaratkan cadangan. Hitungan tidak mengambil keputusan untukmu. Ia memperlihatkan di mana letak pertimbanganmu.

## 6.10 Melindungi Lewat Kontrak dan Harga

Sebagian risiko bisa dibagi dengan pelanggan, asalkan jujur sejak awal. Hal yang layak dipertimbangkan dalam perjanjian:

- **Klausul penyesuaian harga** kalau biaya pihak ketiga atau kurs berubah melewati batas tertentu, dengan pemberitahuan sebelumnya.
- **Batas pemakaian** dan tarif kelebihan.
- **Ketersediaan layanan** yang realistis. Jangan menjanjikan lebih tinggi daripada yang dijanjikan penyediamu kepadamu.
- **Hak mengganti model atau penyedia** selama mutu dan syarat data terpenuhi.
- **Ekspor data** dan prosedur pengakhiran.

Contoh klausul penyesuaian (hanya ilustrasi cara berpikir, bukan naskah hukum): "Harga dapat ditinjau bila biaya layanan AI pihak ketiga per unit berubah lebih dari 20% atau kurs berubah lebih dari 10% dibanding saat penandatanganan, dengan pemberitahuan 30 hari." Naskah kontrak sebaiknya diperiksa orang yang paham hukum, dan aturan yang berlaku dicek yang terbaru. Bab 10 membahas paket layanan dan kontrak lebih jauh.

Pelanggan lebih menerima kenaikan yang sudah dijelaskan dari awal daripada kejutan.

### Harga tetap atau mengikuti pemakaian

Cara menetapkan harga menentukan siapa yang menanggung risiko biaya. Bandingkan dua paket untuk Kanvas Balas (ilustrasi terpisah). Paket tetap seharga Rp 600.000. Paket campuran seharga Rp 450.000 sudah termasuk pemakaian sebesar rata-rata (biaya AI Rp 192.000), lalu kelebihannya ditagih 1,5 kali biaya AI tambahan.

| Jenis pelanggan | Biaya AI | Margin paket tetap | Margin paket campuran |
|---|---|---|---|
| Ringan (setengah rata-rata) | Rp 96.000 | Rp 456.000 | Rp 306.000 |
| Rata-rata | Rp 192.000 | Rp 360.000 | Rp 210.000 |
| Berat (lima kali rata-rata) | Rp 960.000 | rugi Rp 408.000 | Rp 594.000 |

Margin sudah dikurangi biaya variabel lain Rp 48.000. Pada pelanggan berat, tambahan biaya AI Rp 768.000 ditagih Rp 1.152.000, sehingga total tagihannya Rp 1.602.000.

Paket campuran melindungi dari pelanggan boros, tetapi mengorbankan margin dari pelanggan biasa karena harga dasarnya lebih rendah. Tagihan yang tidak bisa ditebak juga membuat sebagian klien enggan. Jalan tengahnya bisa berupa harga dasar yang tetap Rp 600.000 dengan kuota yang jelas, peringatan saat pemakaian mendekati batas, dan pilihan naik paket. Apa pun pilihannya, klien harus bisa memahami tagihannya sebelum menerimanya, dan kamu harus bisa melihat pemakaian tiap klien.

## 6.11 Rencana Kontingensi dan Pemicunya

**Rencana kontingensi** adalah tindakan yang sudah diputuskan sebelum masalah terjadi. Kuncinya adalah **pemicu** (trigger) yang terukur, supaya keputusan tidak ditunda karena berharap keadaan membaik sendiri.

| Pemicu | Tindakan | Penanggung jawab | Tenggat |
|---|---|---|---|
| Biaya AI per pelanggan naik di atas Rp 250.000 dua minggu berturut-turut | Uji routing dan caching, tinjau paket harga | Pemimpin teknis | 2 minggu |
| Margin kontribusi di bawah 45% | Bekukan diskon, ubah paket | Pemilik | 1 bulan |
| Pengumuman penghentian model | Jalankan evaluation set pada pengganti | Pemimpin teknis | 30 hari sebelum tenggat |
| Gangguan penyedia lebih dari 1 jam | Alihkan ke cadangan atau mode manual, beri tahu klien | Petugas jaga | Segera |
| 3 klien menyebut fitur serupa di aplikasi lain | Wawancara klien, tinjau posisi produk | Pemilik | 2 minggu |

**Mode manual** (graceful degradation, layanan menurun secara terkendali) sering dilupakan. Kalau AI mati, apakah klien tetap bisa membaca pesan dan membalas sendiri? Produk yang tetap berguna tanpa AI jauh lebih tahan daripada yang lumpuh total.

### Indikator yang dipantau bulanan

Setiap bulan, lihat lima angka: biaya AI per pelanggan, persentase pendapatan dari pelanggan terbesar, persentase calon pelanggan dari kanal terbesar, churn, dan bantalan tarif (kelipatan impas). Lima angka ini cukup ringkas untuk satu halaman dan cukup tajam untuk memperingatkan lebih awal.

### Berkomunikasi saat gangguan

Rencana teknis tanpa rencana komunikasi hanya setengah jadi. Siapkan pesan pendek sebelum dibutuhkan, berisi empat hal: apa yang terganggu, apa yang masih bisa dipakai, apa yang harus dilakukan klien sekarang, dan kapan kabar berikutnya datang. Contoh: "Balasan otomatis sedang terganggu sejak pukul 10.00. Pesan masuk tetap tampil dan bisa dibalas manual. Mohon cek antrean pesan secara berkala. Kami beri kabar lagi pukul 11.00."

Jangan menebak penyebab atau menjanjikan waktu pulih yang tidak kamu ketahui. Jangan pula menyalahkan penyedia seakan-akan itu bukan urusanmu. Klien membeli dari kamu, sehingga pertanggungjawabannya ada padamu. Setelah pulih, tulis catatan singkat: apa yang terjadi, apa dampaknya, dan satu atau dua perbaikan yang akan dilakukan. Catatan itu juga bahan untuk memperbarui register risiko.

## 6.12 Konsentrasi di Luar AI

Risiko platform hanyalah satu bentuk **risiko konsentrasi**: terlalu banyak bergantung pada satu titik. Pabrik Lilin Pelita Jaya (fiktif) bisa memakai register yang sama untuk hal lain.

| Ketergantungan | Guncangan yang mungkin | Mitigasi sederhana |
|---|---|---|
| Satu pemasok parafin | Harga naik atau pasokan terhenti | Kenali dan uji pemasok kedua |
| Satu pembeli besar | Pesanan hilang | Batasi porsi, bangun pelanggan lain |
| Takaran di kepala Pak Hasan | Sakit atau pensiun | Dokumentasi dan magang (OPS1) |
| Satu kanal pemesanan lewat aplikasi pesan | Nomor diblokir atau ponsel hilang | Simpan daftar pelanggan sendiri |

Prinsipnya sama: miliki sendiri hal yang paling berharga, terutama daftar pelanggan, data, dan pengetahuan proses.

### Contoh hitungan untuk pabrik lilin

Cara hitung yang sama berlaku di pabrik. Semua angka berikut adalah **angka ilustrasi (ilustrasi terpisah)**, bukan data usahamu atau harga pasar. Pabrik Lilin Pelita Jaya menjual 1.000 lusin per bulan dengan harga Rp 30.000 per lusin. Parafin Rp 12.000 per lusin, biaya variabel lain Rp 8.000 per lusin, dan biaya tetap Rp 6.000.000 per bulan.

```
Margin per lusin = 30.000 - 12.000 - 8.000 = Rp 10.000
Laba per bulan   = 1.000 x 10.000 - 6.000.000 = Rp 4.000.000
```

Kalau harga parafin naik 25%, biaya parafin menjadi Rp 15.000, margin tinggal Rp 7.000, dan laba menjadi Rp 1.000.000. Parafin boleh naik paling banyak sekitar 33% sebelum laba habis, karena margin minimal yang dibutuhkan Rp 6.000 per lusin. Pertanyaan lanjutannya sama dengan pertanyaan untuk model AI: berapa lama harga jual bisa disesuaikan, apakah ada pemasok kedua yang sudah diuji mutunya, dan pemicu apa yang membuatmu bertindak.

## 6.13 Studi Kasus: Studio Kanvas Menerima Email

Semua nama, angka, dan peristiwa dalam studi kasus ini fiktif atau ilustrasi terpisah.

Pada suatu Senin, Studio Kanvas menerima email dari penyedia model mereka. Model yang dipakai Kanvas Balas akan dihentikan dalam 90 hari. Penggantinya lebih pintar, tetapi tarif output karangannya naik dari USD 5 menjadi USD 8 per juta token. Di hari yang sama, seorang klien bertanya mengapa ia harus membayar Rp 600.000 per bulan kalau aplikasi pesan yang ia pakai sekarang menawarkan balasan otomatis.

Tim menghitung dampak tarif:

```
Biaya AI baru = 6 x USD 1 + 1,2 x USD 8 = USD 15,6
              = Rp 249.600
Margin        = 600.000 - 249.600 - 48.000 = Rp 302.400 (50%)
Laba          = 150 x 302.400 - 36.000.000 = Rp 9.360.000
```

Laba turun hampir separuh. Model pengganti mungkin menghasilkan jawaban yang lebih panjang, sehingga token output naik dan hasilnya lebih buruk lagi. Itu belum diketahui.

Tim belum punya evaluation set. Prompt tersebar di beberapa berkas. Penyedia cadangan pernah dicoba sekali, enam bulan lalu.

Pendapat di tim terbelah:

- Orang pertama: "Naikkan harga menjadi Rp 700.000 sekarang."
- Orang kedua: "Pindah ke penyedia lain yang lebih murah."
- Orang ketiga: "Bangun evaluation set dulu, baru putuskan. Sementara itu pasang batas panjang jawaban."

Orang ketiga tidak menjawab klien. Orang pertama mungkin mempercepat klien pergi. Orang kedua memindahkan ketergantungan tanpa tahu mutunya.

Rencana yang masuk akal dalam 90 hari bisa berbentuk:

1. Minggu 1-2: kumpulkan 200 percakapan nyata (dengan izin dan penyamaran data), tandai jawaban yang baik.
2. Minggu 3-4: uji model pengganti dan dua alternatif, catat mutu, biaya, dan kecepatan.
3. Minggu 5-8: pasang routing, batasi panjang jawaban, pindahkan prompt ke satu modul.
4. Minggu 9-10: jalankan pada sebagian klien, bandingkan keluhan.
5. Paralel: temui klien yang bertanya, lihat apa yang dilakukan fitur bawaan aplikasi pesan, lalu jelaskan perbedaan yang nyata: riwayat produk, aturan eskalasi, dan laporan. Kalau perbedaannya tidak nyata, akui dan ubah produknya.
6. Keputusan harga diambil setelah biaya riil diketahui, dengan pemberitahuan sesuai kontrak.

Pelajaran utamanya: email itu bukan krisis kalau persiapannya ada. Ia menjadi krisis karena tim tidak punya alat ukur.

### Sesudah krisis: apa yang diubah

Guncangan yang sudah lewat adalah bahan belajar yang mahal, sayang kalau hanya menjadi cerita. Setelah tiap kejadian, adakan tinjauan singkat tanpa mencari kambing hitam, dengan empat pertanyaan: apa yang terjadi menurut urutan waktu, tanda apa yang sebenarnya sudah muncul, apa yang memperlambat tanggapan, dan perubahan apa yang dilakukan. Setiap perubahan diberi penanggung jawab dan tanggal. Sebagai pemimpin, nada pertanyaanmu menentukan apakah tim berani melaporkan tanda kecil lebih awal. Tim yang takut disalahkan akan menunggu sampai masalahnya terlalu besar untuk disembunyikan.

## 6.14 Kebiasaan Seorang Pemimpin

Risiko platform tidak selesai lewat satu dokumen. Yang membuat bedanya adalah kebiasaan kecil yang dijalankan terus, dan ini pekerjaan yang cocok untuk seorang pemimpin yang sudah terbiasa mendelegasikan.

- **Bulanan, 30 menit.** Satu orang melaporkan lima indikator di 6.11. Kamu hanya bertanya apa yang berubah dan apakah ada pemicu yang tersentuh.
- **Tiga bulanan, dua jam.** Perbarui register, jalankan uji pada penyedia cadangan, baca ulang ketentuan penyedia, dan coret risiko yang sudah tidak relevan.
- **Setiap ada pemberitahuan.** Email dari penyedia tidak boleh berhenti di kotak masuk satu orang. Tentukan siapa yang membaca, siapa penggantinya, dan dalam berapa hari dampaknya sudah ditaksir.

Delegasikan pelaksanaannya, tetapi jangan delegasikan keputusan tentang risiko yang bisa mematikan usaha. Tim teknis bisa memberi tahu berapa lama perpindahan penyedia. Hanya pemilik yang bisa memutuskan seberapa besar ketergantungan yang rela ditanggung, berapa kas yang disisihkan untuk berjaga, dan klien mana yang harus diberi tahu lebih dulu. Ukuran keberhasilannya sederhana: ketika kabar buruk datang, tim sudah tahu langkah pertama tanpa menunggu rapat darurat.

## Kesalahan Umum

- **Menganggap harga penyedia tetap.** Harga, model, dan syarat berubah. Cek yang terbaru.
- **Hanya menghitung rata-rata pemakaian.** Pelanggan berat bisa menghabiskan margin.
- **Melupakan kurs** saat biaya dalam mata uang asing dan pendapatan dalam rupiah.
- **Menganggap penurunan harga model sebagai tambahan laba permanen.** Pesaing juga menikmatinya.
- **Memiliki cadangan yang tidak pernah diuji.**
- **Membangun semuanya sendiri karena takut bergantung.** Biayanya sering lebih besar daripada risikonya.
- **Menilai hanya dengan expected loss** sehingga risiko mematikan tampak kecil.
- **Tidak menetapkan pemicu**, sehingga rencana baru dipakai setelah terlambat.
- **Mengabaikan substitusi** karena hanya memperhatikan pesaing sejenis.

## Rangkuman

- Produk AI kecil biasanya berdiri di atas platform milik pihak lain. Bergantung itu wajar. Bergantung tanpa tahu itu berbahaya.
- Jenis risiko: harga, perubahan perilaku, penghentian versi, ketersediaan, kebijakan, pemasok menjadi pesaing, substitusi, dan kurs.
- Biaya tetap membuat perubahan margin berdampak besar pada laba. Hitung titik impas tarif.
- Guncangan bisa bersamaan, jadi uji skenario gabungan.
- Register risiko dan expected loss membantu memprioritaskan, dengan tambahan pertanyaan apakah usaha masih hidup.
- Mitigasi: lapisan perantara, penyedia cadangan, evaluation set, routing, caching, kontrak, dan mode manual.
- Mitigasi juga punya biaya dan perlu dinilai.
- Rencana kontingensi memerlukan pemicu, tindakan, penanggung jawab, dan tenggat.

## Glosarium

| Istilah | Arti |
|---|---|
| Platform | Fondasi yang dipakai pihak lain untuk membangun atau bertransaksi |
| Risiko platform | Kerugian akibat keputusan atau gangguan platform yang tidak kamu kendalikan |
| Deprecation | Penghentian versi atau fitur oleh penyedia |
| Rate limit | Batas jumlah permintaan per satuan waktu |
| Forward integration | Pemasok masuk ke lapisan yang ditempati pelanggannya |
| Substitusi | Kebutuhan dipenuhi dengan cara yang berbeda sama sekali |
| Expected loss | Peluang dikali dampak |
| Evaluation set | Kumpulan contoh uji untuk menilai mutu model |
| Routing | Mengarahkan tugas ke model sesuai tingkat kesulitan |
| Caching | Menyimpan hasil atau konteks yang berulang agar tidak dihitung ulang |
| Open-weight model | Model yang bobotnya bisa dijalankan sendiri sesuai lisensi |
| Graceful degradation | Layanan tetap berjalan terbatas saat sebagian komponen gagal |
| Risiko konsentrasi | Ketergantungan berlebihan pada satu titik |

## Soal Latihan

### A. Konsep

A1. Mengapa ketergantungan pada platform tidak otomatis buruk?

A2. Bedakan risiko persaingan dari pemasok dengan risiko substitusi, beri contoh masing-masing.

A3. Mengapa penurunan harga model belum tentu menambah laba jangka panjang?

A4. Apa kelemahan expected loss, dan bagaimana mengatasinya?

A5. Mengapa evaluation set membantu mengurangi risiko platform?

### B. Hitungan

Gunakan data ilustrasi terpisah ini untuk B1 sampai B3: harga Rp 500.000 per bulan; 4 juta token input dan 0,5 juta token output per pelanggan per bulan; tarif karangan USD 2 per juta input dan USD 8 per juta output; kurs Rp 16.000; biaya variabel lain Rp 58.000; 120 pelanggan; biaya tetap Rp 20.000.000 per bulan.

B1. Hitung biaya AI per pelanggan, margin kontribusi, margin persen, dan laba per bulan.

B2. Tarif input dan output naik 40%. Hitung laba baru.

B3. Berapa persen tarif model boleh naik sebelum laba menjadi nol?

B4. Sebuah risiko punya peluang 15% dan dampak Rp 80.000.000. Mitigasinya berbiaya Rp 10.000.000 per tahun dan menurunkan peluang menjadi 5% tanpa mengubah dampak. Layakkah secara expected loss? Apa yang mungkin mengubah jawabanmu?

B5. Pada data B1, 5% pelanggan memakai enam kali rata-rata. Hitung rata-rata biaya AI, margin kontribusi rata-rata, dan laba.

### C. Kasus

C1. Sebuah media online kecil membuat ringkasan berita otomatis memakai satu penyedia model dan mendapat 80% pembaca dari mesin pencari. Susun peta ketergantungan, tiga risiko utama, dan satu mitigasi per risiko.

C2. Dalam studi kasus 6.13, apa yang akan kamu lakukan di minggu pertama? Apa pesanmu kepada klien yang bertanya?

## Tugas Lapangan: Register Risiko Pertamamu

Alokasikan sekitar satu minggu. Pilih satu produk, layanan, atau bagian usaha, bisa software company-mu atau pabrik lilin.

### Langkah 1: Peta ketergantungan

Isi tabel seperti di 6.2. Tanyai anggota tim: "kalau apa yang hilang besok, kita tidak bisa bekerja?" Untuk pabrik, tanyai juga ayahmu dengan cara yang menghormati pengalamannya.

### Langkah 2: Register

Tulis minimal enam risiko dengan peluang, dampak, expected loss, dan kolom "masih hidup atau tidak". Beri label taksiran. Jangan mengarang data pasar. Kalau harga penyedia dipakai, ambil dari halaman resmi dan catat tanggal pengecekannya.

### Langkah 3: Skenario

Buat tiga skenario di spreadsheet: dasar, buruk, dan gabungan. Cari titik impas variabel yang paling menentukan.

### Langkah 4: Uji cadangan

Lakukan satu uji nyata dan kecil: ekspor daftar pelanggan, atau jalankan sepuluh tugas pada penyedia kedua memakai data yang tidak sensitif. Catat apa yang ternyata tidak berjalan.

### Langkah 5: Rencana satu halaman

Tiga pemicu, tiga tindakan, satu penanggung jawab per tindakan, dan tanggal tinjauan tiga bulan lagi.

Kirim hasilnya kepada Claude sebagai dosen. Samarkan nama klien dan angka yang sensitif.

## Bacaan Lanjutan

- Geoffrey G. Parker, Marshall W. Van Alstyne, dan Sangeet Paul Choudary, *Platform Revolution*. Cara kerja platform dan hubungan dengan pihak yang membangun di atasnya.
- Michael A. Cusumano, Annabelle Gawer, dan David B. Yoffie, *The Business of Platforms*. Strategi, kekuatan, dan kelemahan platform.
- Carl Shapiro dan Hal R. Varian, *Information Rules*. Soal lock-in dan ketergantungan.
- Nassim Nicholas Taleb, *The Black Swan*. Tentang kejadian langka yang dampaknya besar.

Bab berikutnya membahas cara menemukan use case yang bernilai: memetakan pekerjaan, menghitung ROI, dan menjalankan pilot sebelum menaruh taruhan besar.
