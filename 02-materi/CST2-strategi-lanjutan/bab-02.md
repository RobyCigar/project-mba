# Bab 2. Platform dan Network Effect: Syarat dan Batas

> CST2 Analisis Strategi Lanjutan, bab 2. C10 bab 8 sudah memperkenalkan pipa dan platform, jenis efek jaringan, ayam dan telur, take rate, GMV, serta menjual lewat platform orang lain. C04 bab 9 membahas biaya berpindah, massa kritis sederhana, dan subsidi. Bab ini tidak mengulangnya. Di sini kamu menguji syarat: seberapa kuat efeknya, sampai di mana ia berhenti, apa yang membuat platform bocor, dan kapan usaha kecil sebaiknya tidak membangun platform sama sekali. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menguji klaim efek jaringan dengan bukti perilaku, bukan jumlah pendaftar.
2. Menjelaskan mengapa nilai jaringan bisa jenuh, tersekat, atau malah turun.
3. Menghitung massa kritis ketika manfaat jaringan jenuh.
4. Mengukur likuiditas, retensi, dan kepadatan jaringan lokal.
5. Menilai risiko kebocoran dan menentukan batas biaya platform yang wajar.
6. Menghitung ekonomi per sisi dan titik impas platform kecil.
7. Menyusun aturan tata kelola yang adil dan menolak cara pertumbuhan yang menipu.
8. Memutuskan apakah membangun, bergabung, atau tidak melakukan keduanya.

## Cara Belajar Bab Ini

Siapkan delapan sampai sembilan jam: tiga jam membaca, dua jam hitungan dan soal, tiga sampai empat jam tugas lapangan. Siapkan satu ide yang pernah kamu atau orang di sekitarmu sebut "platform". Sepanjang bab, ujilah ide itu. Tujuan bab ini bukan membuatmu bersemangat membangun platform, melainkan membuatmu bisa berkata "belum" atau "tidak" dengan alasan yang kuat.

## 2.1 Dari Label ke Mekanisme

Kata platform menjanjikan pertumbuhan yang menguat sendiri. Janji itu bersandar pada satu mekanisme: tiap peserta baru membuat layanan lebih berguna bagi peserta lain, yang menarik lebih banyak peserta lagi. Kalau mekanismenya tidak ada atau lemah, yang tersisa adalah usaha biasa dengan biaya perangkat lunak dan biaya mencari pelanggan.

Ujilah dengan menulis mekanismenya dalam satu kalimat utuh:

```
Ketika [siapa] bertambah, [siapa] mendapat [manfaat spesifik]
karena [alasan], sehingga mereka [perilaku yang bisa diukur].
```

Contoh yang lemah: "Kalau pengguna bertambah, aplikasi makin bernilai." Kalimat itu tidak menyebut siapa, manfaat apa, atau perilaku apa.

Contoh yang lebih baik: "Ketika perajin lilin hias di Kota A bertambah, pengurus acara di Kota A mendapat lebih banyak warna dan jadwal yang tersedia, karena tiap perajin punya kapasitas terbatas, sehingga pengurus acara lebih sering memesan lewat sini dan jarang gagal mendapat pemasok."

Kalimat itu bisa diuji. Apakah pesanan yang gagal terisi berkurang saat perajin bertambah? Kalau tidak, mekanismenya salah.

### Tiga hal yang sering disangka efek jaringan

- Banyak pengguna yang tidak saling memengaruhi.
- Biaya pindah yang tinggi, yang menahan pengguna tetapi tidak menambah nilai karena orang lain hadir.
- Kebiasaan dan merek.

Ketiganya bisa menguntungkan, tetapi perilakunya berbeda. Efek jaringan memberi alasan bagi pengguna baru untuk datang. Biaya pindah hanya memberi alasan bagi pengguna lama untuk tidak pergi.

## 2.2 Seberapa Kuat, Bukan Hanya Ada atau Tidak

Banyak layanan punya sedikit efek jaringan. Pertanyaan yang berguna adalah seberapa kuat dan seberapa cepat jenuh.

### Nilai yang jenuh

Rumus jumlah pasangan n x (n - 1) / 2 tumbuh kuadratis. Nilai yang dirasakan pengguna jarang tumbuh seperti itu. Pengurus acara yang sudah bisa memilih dari 30 perajin tidak jauh lebih terbantu dengan perajin ke-31. Ketika orang sudah cukup menemukan yang dibutuhkan, tambahan pilihan nilainya kecil.

Cara sederhana menggambarkannya adalah fungsi jenuh:

```
Nilai per pengguna = V0 + M x n / (n + K)
```

V0 adalah nilai yang ada tanpa orang lain (misalnya alat catat pesanan). M adalah tambahan nilai maksimum dari jaringan. K adalah jumlah peserta sisi lain ketika setengah dari M tercapai. Ini alat berpikir, bukan hukum. Angkanya harus diperkirakan dari wawancara dan percobaan.

Contoh: V0 = 40.000, M = 160.000, K = 50 (rupiah per bulan, ilustrasi).

| Jumlah peserta sisi lain (n) | Nilai dari jaringan | Total nilai |
|---|---|---|
| 0 | 0 | 40.000 |
| 25 | 53.333 | 93.333 |
| 50 | 80.000 | 120.000 |
| 100 | 106.667 | 146.667 |
| 400 | 142.222 | 182.222 |

Menambah dari 0 ke 50 peserta menambah 80.000. Menambah dari 100 ke 400 hanya menambah sekitar 35.555. Setelah titik tertentu, pertumbuhan jumlah peserta bukan lagi keunggulan yang besar. Pesaing yang mencapai 100 sudah cukup menyaingi yang 400.

### Kemiringan menentukan strategi

Kalau kurva cepat jenuh (K kecil), pemain baru cepat bisa memberi pengalaman yang mirip. Keunggulan jaringan rapuh. Kalau kurva lambat jenuh, seperti pada layanan yang nilai utamanya terletak pada kelangkaan pasangan yang cocok, keunggulan pemimpin lebih tahan.

Ada juga kebutuhan yang tingkat variasinya tinggi. Mencari perajin dengan warna, ukuran, jadwal, dan jumlah tertentu membuat jumlah peserta yang berguna lebih banyak daripada mencari layanan yang seragam. Semakin beragam kebutuhan, semakin lambat kurva jenuh, tetapi semakin sulit juga membuat pencarian berjalan baik.

### Massa kritis dengan kurva jenuh

Seorang peserta rasional bergabung bila nilai minimal sama dengan harga (termasuk waktu yang dikeluarkan). Dengan harga 100.000 per bulan:

```
40.000 + 160.000 x n / (n + 50) >= 100.000
160.000 x n / (n + 50) >= 60.000
160 n >= 60 (n + 50)
100 n >= 3.000
n >= 30
```

Dibutuhkan sedikitnya 30 peserta di sisi lain. Kalau V0 naik menjadi 70.000 karena alat catat pesanannya lebih bagus:

```
160 n >= 30 (n + 50)
130 n >= 1.500
n >= 11,5, jadi 12 peserta
```

Meningkatkan nilai tanpa jaringan memangkas massa kritis lebih dari separuh. Ini petunjuk praktis: sebelum berburu pengguna, buat satu sisi terbantu sekalipun sendirian.

Kalau harganya lebih besar daripada V0 + M, tidak ada jumlah peserta yang cukup. Di contoh ini batasnya 200.000. Perbaiki nilai atau harga, bukan menambah pemasaran.

### Efek data: lebih sempit daripada yang diiklankan

Produk berbasis AI sering mengklaim bahwa makin banyak dipakai, makin pintar. Klaim itu hanya berlaku bila empat syarat terpenuhi bersamaan. Pertama, pemakaian menghasilkan data yang relevan untuk memperbaiki hasil, misalnya koreksi pengguna yang tercatat. Kedua, data itu benar-benar dipakai untuk memperbaiki produk, lewat contoh, aturan, atau penyetelan, bukan sekadar disimpan. Ketiga, perbaikannya terasa bagi pengguna lain. Keempat, pengguna memberi izin untuk pemakaian tersebut.

Uji sederhana untuk Studio Kanvas (ilustrasi). Ambil 40 permintaan contoh yang sama. Jalankan dengan versi alat tanpa kumpulan contoh dari klien, lalu dengan kumpulan 50 contoh, lalu 200 contoh. Minta penilai yang tidak tahu versinya menandai hasil yang layak pakai.

| Contoh yang dipakai | Hasil layak dari 40 |
|---|---|
| 0 | 22 (55%) |
| 50 | 30 (75%) |
| 200 | 32 (80%) |

Lompatan dari 0 ke 50 besar, dari 50 ke 200 kecil. Manfaat data sudah hampir jenuh. Pesaing yang mengumpulkan 50 contoh bisa mendekati kualitas yang sama. Empat puluh contoh juga sampel kecil, sehingga selisih 75% dan 80% belum tentu nyata. Catat batas itu, jangan hanya angkanya.

Contoh milik satu klien juga tidak boleh dipakai untuk klien lain tanpa izin. Kalau tiap klien hanya boleh memakai datanya sendiri, yang tumbuh adalah biaya pindah, bukan efek jaringan.

## 2.3 Lokal dan Tersekat: Peta Jaringan yang Sebenarnya

Jumlah total peserta bisa menipu. Yang menentukan adalah peserta yang bisa saling bertransaksi.

Studio Kanvas membayangkan 200 perajin terdaftar (ilustrasi). Kalau tersebar di lima kota dengan masing-masing 40 dan pesanan lilin hias sulit dikirim jarak jauh, seorang pengurus acara hanya melihat 40. Kalau dibagi lagi menjadi empat kategori produk, ia hanya melihat 10. Angka 200 di slide presentasi berubah menjadi 10 di layar pengguna.

```
Peserta relevan = total / (jumlah kota x jumlah kategori)
                = 200 / (5 x 4) = 10
```

Dengan kurva di atas (V0 = 40.000, M = 160.000, K = 50), nilai pada n = 10 hanya sekitar 66.667, di bawah harga 100.000. Sedangkan bila 200 perajin itu semua di satu kota dan satu kategori, nilainya sekitar 168.000.

### Jaringan atomik

Andrew Chen menyebut unit terkecil yang sudah bisa berjalan sendiri sebagai **jaringan atomik** (atomic network): satu kota, satu kategori, atau satu komunitas yang cukup padat. Tugas pertama platform bukan menjadi besar, melainkan membuat satu jaringan atomik hidup, lalu meniru polanya.

Rumuskan jaringan atomikmu dengan empat batas: tempat, kategori, waktu, dan jenis pembeli. Contoh: "lilin suvenir pernikahan, dipesan 3 sampai 8 minggu sebelumnya, di satu kota, untuk pengurus acara." Semakin sempit, semakin mudah dipadatkan. Terlalu sempit berarti transaksinya terlalu sedikit untuk membiayai apa pun. Keduanya harus diperiksa.

### Perluasan tidak otomatis

Jaringan yang hidup di Kota A tidak memberi manfaat ke Kota B kecuali ada sesuatu yang berpindah: merek, ulasan, alat, atau pasokan yang bisa mengirim jauh. Hitung tiap kota baru sebagai peluncuran baru, lengkap dengan biaya ayam dan telurnya.

## 2.4 Likuiditas: Ukuran yang Lebih Jujur daripada Pendaftar

**Likuiditas** (liquidity) adalah peluang bahwa peserta yang datang dengan niat bertransaksi benar-benar berhasil dalam waktu yang wajar. Ini ukuran terbaik apakah jaringan bekerja.

| Ukuran | Cara hitung | Mengapa penting |
|---|---|---|
| Tingkat terpenuhi (fill rate) | Permintaan terpenuhi / total permintaan | Apakah pembeli mendapat yang dicari |
| Waktu mendapat pasangan | Rata-rata jam atau hari sampai cocok | Pembeli tidak mau menunggu lama |
| Pemakaian penyedia | Penyedia yang mendapat pesanan / penyedia aktif | Penyedia tanpa pesanan akan pergi |
| Transaksi ulang | Pembeli yang memesan lagi / total pembeli | Membuktikan nilai setelah percobaan |

Contoh percobaan manual (ilustrasi): dalam delapan minggu masuk 80 permintaan, 52 terpenuhi. Dari 25 perajin aktif, 9 mendapat pesanan.

```
Fill rate        = 52 / 80 = 65%
Pemakaian        = 9 / 25  = 36%
```

Dua angka ini bercerita berbeda. Pembeli lumayan terlayani, tetapi 16 dari 25 perajin tidak mendapat apa pun. Menambah perajin sekarang akan memperburuk keadaan mereka. Yang perlu ditambah adalah permintaan, atau pemerataan pencocokan. Jangan menambah sisi yang sudah berlebih hanya karena lebih mudah direkrut.

Ukur juga dari sisi yang gagal. Mengapa 28 permintaan tidak terpenuhi: warna tidak ada, jadwal penuh, harga terlalu tinggi, atau perajin tidak membalas? Tiap sebab punya obat berbeda.

## 2.5 Retensi: Jaringan yang Bocor dari Bawah

Pendaftar baru tidak berarti apa-apa bila yang lama pergi. Hubungan sederhana antara aliran masuk, kehilangan (churn), dan ukuran jaringan:

```
Peserta bulan depan = peserta sekarang x (1 - churn) + peserta baru
```

Kalau peserta baru dan churn tetap, ukuran menuju titik seimbang:

```
Ukuran seimbang = peserta baru per bulan / churn per bulan
```

Dengan 20 peserta baru dan churn 8% per bulan:

```
Ukuran seimbang = 20 / 0,08 = 250
```

Dengan churn 4% menjadi 500. Menurunkan churn separuh memberi efek sama dengan menggandakan pemasaran, dan biasanya lebih murah, karena tidak perlu dibayar ulang tiap bulan.

Retensi juga alat diagnosis efek jaringan. Bandingkan kelompok yang bergabung di bulan berbeda (analisis kohort). Kalau efek jaringan nyata, kelompok yang bergabung ketika jaringan sudah lebih padat seharusnya lebih betah daripada kelompok awal. Kalau retensi sama atau memburuk saat jaringan membesar, klaim efek jaringan perlu dicurigai. Hati-hati menafsirkan: kelompok baru mungkin berbeda karena saluran pemasaran atau musim, bukan karena jaringan.

Bayu bisa membuat tabel kohort sederhana dari data pesanan tanpa alat mahal: baris bulan bergabung, kolom bulan ke-1, ke-2, dan seterusnya, isi persentase yang masih bertransaksi.

## 2.6 Batas yang Membuat Jaringan Melemah

### Kemacetan dan banjir pilihan

Terlalu banyak penjual membuat pembeli lelah, pencarian penuh hasil yang tidak relevan, dan penjual baik tenggelam. Gejalanya: waktu memilih makin lama, keluhan mutu naik, penjual bagus pergi. Obatnya kurasi, filter yang tepat, pembatasan pendaftaran di kategori padat, dan peringkat berdasarkan kinerja nyata.

### Persaingan sisi yang sama

Perajin yang masuk memperebutkan pesanan yang sama. Kalau jumlah pesanan tidak ikut naik, pendapatan per perajin turun. Ini efek jaringan negatif di satu sisi walaupun efek lintas sisinya positif.

```
Pesanan 90 per bulan, 30 perajin  = 3,0 pesanan per perajin
Pesanan 90 per bulan, 60 perajin  = 1,5 pesanan per perajin
```

Kalau seorang perajin butuh minimal 2 pesanan agar layak membalas cepat dan menjaga foto katalognya, pada 60 perajin banyak yang akan mengabaikan platform, dan kecepatan respons turun bagi pembeli.

### Kepercayaan sebagai batas

Satu penipuan besar, pesanan gagal menjelang acara, atau data bocor bisa mengurangi nilai jaringan bagi semua orang. Semakin besar jaringan, semakin banyak peserta yang tidak saling kenal, sehingga kepercayaan harus dibangun lewat aturan dan jaminan.

### Multi-homing

C10 sudah menjelaskan artinya. Di sini yang perlu diukur adalah biayanya. Kalau mendaftar di platform kedua hanya butuh mengunggah ulang foto, biaya multi-homing rendah. Kalau platformmu memberi alat pesanan yang menyimpan riwayat warna dan sampel tiap pelanggan, memindahkan itu butuh upaya. Bedakan alat yang membuat pengguna betah karena berguna dari penguncian yang menyulitkan ekspor data. Yang kedua merusak kepercayaan dan bisa melanggar aturan tentang data pribadi (cek yang terbaru).

### Batas kemampuan tim

Ada batas yang jarang masuk model: jam kerja orang yang mengoperasikan platform. Selama sengketa, pendaftaran, dan pencocokan dikerjakan manual, pertumbuhan menambah pekerjaan hampir sebanding.

Misalkan tiap transaksi memakan 40 menit dan tiap sengketa 3 jam, dengan sengketa pada 5% transaksi (ilustrasi). Pada 150 transaksi per bulan:

```
Jam operasi  = 150 x 40 menit = 100 jam
Jam sengketa = 5% x 150 x 3   = 22,5 jam
Total        = 122,5 jam per bulan
```

Raka yang menyediakan 40 jam sebulan untuk percobaan ini hanya sanggup sekitar 49 transaksi (40 jam dibagi 122,5/150 jam per transaksi). Sebelum titik itu, putuskan apakah menambah orang, menyederhanakan proses, atau membatasi pendaftaran. Menerima pesanan yang tidak bisa diurus merusak kepercayaan lebih parah daripada menolaknya dengan jujur. Jam ini juga diambil dari proyek klien yang membayar, jadi hitung nilai yang dikorbankan.

### Kekuatan dan kelemahan, diringkas

| Kondisi | Efek jaringan cenderung kuat | Efek jaringan cenderung lemah |
|---|---|---|
| Kebutuhan | Beragam dan sulit dicocokkan | Seragam dan mudah diganti |
| Frekuensi | Sering dan berulang | Jarang, sekali seumur hidup |
| Lingkup | Satu kelompok padat | Tersekat banyak kota dan kategori |
| Multi-homing | Mahal | Murah |
| Hubungan setelah perkenalan | Platform tetap dibutuhkan | Dua pihak bisa jalan sendiri |

Frekuensi penting untuk ide suvenir pernikahan: kebanyakan pasangan memesan sekali. Transaksi ulang datang dari pengurus acara, bukan dari pasangan. Jadi sisi pembeli yang dibangun seharusnya pengurus acara.

### Menguji apakah efeknya nyata

Kalau platform sudah berjalan di lebih dari satu kelompok, bandingkan kelompok yang padat dengan yang tipis. Contoh ilustrasi:

| Ukuran | Kategori suvenir (30 perajin) | Kategori lilin upacara (8 perajin) |
|---|---|---|
| Fill rate | 72% | 50% |
| Waktu respons rata-rata | 9 jam | 26 jam |
| Pembeli memesan ulang | 24% | 11% |

Arahnya sesuai dengan dugaan efek jaringan: kategori yang lebih padat lebih baik. Tetapi ini baru petunjuk. Mungkin suvenir memang lebih mudah dipenuhi, atau pembelinya berbeda sejak awal. Uji yang lebih kuat: tambah perajin di kategori tipis selama periode tertentu, lalu lihat apakah fill rate dan pesanan ulang membaik, sementara hal lain dibiarkan sama. Kalau jumlah perajin naik dan tidak ada yang membaik, kendalanya bukan jumlah.

Jumlah data percobaan usaha kecil biasanya sedikit. Jangan menarik kesimpulan tegas dari selisih beberapa pesanan. Tulis rentang keyakinanmu dengan jujur, dan ulangi pengamatan pada periode berikutnya. Cara membaca ketidakpastian sampel sudah dibahas di mata kuliah statistik.

## 2.7 Kebocoran: Ketika Peserta Tidak Lagi Membutuhkanmu

Disintermediasi terjadi ketika pihak yang sudah bertemu bertransaksi di luar. Keputusan mereka bisa dimodelkan sebagai perbandingan:

```
Tetap di platform bila biaya platform < nilai yang hilang bila keluar
```

Nilai yang hilang bisa berupa jaminan pembayaran, perlindungan sengketa, pencatatan, pengiriman, atau reputasi.

Contoh (ilustrasi): pesanan 1.000.000, take rate 12%.

```
Biaya platform                     = 120.000
Risiko gagal bayar tanpa jaminan   = 8% x 1.000.000 = 80.000
Waktu mengurus catatan sendiri     = 30.000
Nilai yang hilang bila keluar      = 110.000
```

Biaya 120.000 lebih besar daripada manfaat 110.000, jadi pasangan yang saling percaya akan keluar. Pada take rate 8% biayanya 80.000, lebih kecil daripada 110.000, jadi mereka cenderung bertahan.

Perhatikan bahwa setelah beberapa pesanan lancar, risiko yang dirasakan turun, misalnya menjadi 3%. Nilai yang hilang tinggal 60.000 dan batas take rate turun menjadi 6%. Pelanggan lama adalah yang paling mungkin bocor, sehingga sebagian platform menurunkan komisi untuk pesanan ulang. Rumuskan sebagai take rate maksimum:

```
Take rate maksimum = nilai yang hilang bila keluar / nilai pesanan
```

### Cara sah mengurangi kebocoran

- Perbesar manfaat: penahanan dana sampai barang diterima (lewat penyedia pembayaran yang berizin), jadwal, pengingat, catatan warna, dan bantuan saat sengketa.
- Turunkan biaya untuk transaksi ulang.
- Ganti cara menagih: biaya langganan untuk alat, bukan komisi per pesanan, bila nilai utamanya alat.

### Cara yang sebaiknya dihindari

Menyembunyikan nomor kontak secara paksa, mengancam, atau menghukum pengguna tanpa proses yang jelas membuat pengguna merasa diawasi. Batasan komunikasi mungkin sah sebagai aturan layanan, tetapi nyatakan terang-terangan, adil, dan tinjau dengan ahli. Menahan uang pengguna menyangkut aturan sistem pembayaran, jadi cek yang terbaru dan jangan menampung dana sendiri tanpa dasar yang sah.

## 2.8 Ekonomi per Sisi dan Titik Impas

C10 sudah menghitung titik impas sederhana. Di sini kita memecahnya per sisi dan memasukkan biaya mendapatkan peserta.

### Nilai seorang pembeli

Misalkan pengurus acara (ilustrasi): biaya akuisisi 150.000, kontribusi platform per pesanan 60.000, rata-rata 0,5 pesanan per bulan, churn 10% per bulan.

```
Perkiraan umur      = 1 / churn = 1 / 0,10 = 10 bulan
Pesanan sepanjang umur = 0,5 x 10 = 5
Nilai seumur hidup   = 5 x 60.000 = 300.000
Rasio nilai terhadap akuisisi = 300.000 / 150.000 = 2,0
Waktu balik modal akuisisi    = 150.000 / (0,5 x 60.000) = 5 bulan
```

Rumus umur 1 / churn mengandaikan churn tetap. Angka ini belum mendiskontokan waktu, sehingga menaikkan hasil.

Sisi perajin juga harus dihitung: biaya merekrut, membantu memotret, melatih, dan menangani keluhan. Kalau sisi perajin disubsidi, biaya itu harus ditutup dari kontribusi sisi pembeli. Jangan menghitung nilai satu pesanan dua kali, sekali sebagai nilai pembeli dan sekali sebagai nilai perajin. Satu pesanan hanya memberi satu kontribusi.

### Titik impas dengan kebocoran

Misalkan pesanan 400.000, take rate 10%, biaya variabel per pesanan 15.000, biaya tetap 6.000.000 per bulan.

```
Pendapatan per pesanan = 40.000
Kontribusi per pesanan = 40.000 - 15.000 = 25.000
Titik impas            = 6.000.000 / 25.000 = 240 pesanan per bulan
```

Kalau tim memperkirakan 400 pesanan lahir dari pertemuan di platform tetapi hanya 70% yang dicatat di platform:

```
Pesanan tercatat = 70% x 400 = 280
Hasil            = 280 x 25.000 - 6.000.000 = 1.000.000
```

Pada kebocoran 50%, pesanan tercatat 200 dan hasilnya rugi 1.000.000. Perbedaan kebocoran 20 poin membalik untung menjadi rugi. Itulah sebabnya kebocoran harus diperkirakan sejak awal, bukan setelah peluncuran.

### Subsidi yang punya syarat berhenti

Subsidi hanya masuk akal bila jaringan yang lahir darinya bertahan setelah subsidi berhenti. Tetapkan anggaran, ukuran (likuiditas dan transaksi ulang tanpa subsidi), dan tanggal keputusan, seperti di C04. Tambahkan satu uji: hentikan subsidi pada sebagian kecil peserta secara transparan, lalu lihat apakah mereka tetap bertransaksi.

### Komisi, langganan, atau biaya per pertemuan

Cara menagih menentukan siapa yang menanggung risiko dan seberapa besar alasan untuk bocor.

| Cara menagih | Cocok bila | Risiko |
|---|---|---|
| Komisi per transaksi | Platform memegang pembayaran dan jaminan | Mendorong transaksi di luar |
| Langganan penyedia | Nilai utama dari alat yang dipakai rutin | Penyedia tanpa pesanan berhenti membayar |
| Biaya per permintaan masuk | Permintaan yang dikirim benar-benar serius | Penyedia kecewa bila permintaan kosong |
| Iklan atau posisi berbayar | Lalu lintas sudah besar | Merusak kepercayaan bila tidak ditandai |

Bandingkan dua pilihan untuk 20 perajin (ilustrasi): komisi 10% atas rata-rata 4 pesanan bernilai 400.000 per perajin per bulan, atau langganan 100.000 per perajin.

```
Komisi    = 20 x 4 x 400.000 x 10% = 3.200.000
Langganan = 20 x 100.000           = 2.000.000
```

Komisi menghasilkan lebih banyak di atas kertas. Tetapi bila separuh pesanan bocor, komisi tinggal 1.600.000, di bawah langganan. Titik baliknya saat pesanan tercatat sekitar 62,5% (2.000.000 / 3.200.000). Langganan tidak terkena kebocoran, tetapi terkena churn: perajin yang merasa tidak mendapat apa-apa akan berhenti. Pilih sesuai nilai yang benar-benar diterima, lalu uji kesediaan membayar dengan uang sungguhan, bukan jawaban wawancara.

## 2.9 Siapa Lagi yang Bisa Mengambil Jaringanmu

### Platform yang sudah ada

Ide platform kecil sering bersaing bukan dengan platform baru lain, melainkan dengan marketplace besar, media sosial, dan grup pesan yang sudah dipakai pelanggan. Grup pesan gratis berisi 200 pengurus acara adalah platform informal yang sangat sulit dikalahkan bila kebutuhannya sederhana.

### Penyelubungan

**Penyelubungan** (envelopment) terjadi ketika platform besar menambahkan fungsimu sebagai fitur dalam paketnya, memakai basis pengguna yang sudah ada. Pemain kecil yang hanya punya pencarian mudah diselubungi. Pertahanan yang lebih mungkin: kedalaman di satu pekerjaan yang tidak menarik bagi pemain besar, hubungan langsung, dan data yang lahir dari alur kerja spesifik.

### Contoh nyata yang perlu dicek sumbernya

Google+ sering disebut sebagai contoh perusahaan dengan basis pengguna besar di produk lain yang tetap tidak berhasil memindahkan orang dari jaringan sosial yang sudah mereka pakai, lalu versi konsumennya ditutup (cek sumbernya untuk detail). Pelajarannya bukan bahwa ukuran tidak penting, melainkan bahwa ukuran di satu jaringan tidak otomatis berpindah ke jaringan lain.

Layanan transportasi daring sering dipakai untuk menggambarkan efek lokal: ketersediaan pengemudi di kota tempat penumpang berdiri yang menentukan waktu tunggu, dan banyak penumpang serta pengemudi memakai lebih dari satu aplikasi. Untuk keadaan pasar dan aturan di Indonesia sekarang, cek yang terbaru.

## 2.10 Tata Kelola: Aturan yang Membuat Jaringan Layak Dipakai

Platform adalah pembuat aturan. Aturan yang buruk merusak jaringan lebih cepat daripada pesaing.

| Area | Keputusan | Contoh sederhana |
|---|---|---|
| Masuk | Siapa boleh mendaftar | Perajin mengirim contoh produk dan alamat produksi |
| Mutu | Apa standarnya | Foto asli, jadwal realistis, warna dibuktikan dengan sampel |
| Peringkat | Atas dasar apa | Ketepatan waktu, keluhan selesai, bukan bayaran tersembunyi |
| Sengketa | Siapa memutuskan, berapa lama | Tanggapan dalam 2 hari kerja, keputusan tertulis |
| Data | Apa dikumpulkan dan dipakai untuk apa | Hanya yang diperlukan, dengan persetujuan |
| Sanksi | Apa akibat pelanggaran | Peringatan, penangguhan, hak membela diri |

### Iklan dan posisi berbayar

Kalau peserta bisa membayar agar tampil di atas, tandai jelas sebagai iklan. Peringkat yang diam-diam dibeli menipu pembeli dan merusak penjual yang baik.

### Konflik kepentingan

Kalau platform juga menjual produk sendiri (misalnya Pelita Jaya membuat platform yang juga menjual lilinnya), perajin lain akan khawatir datanya dipakai menyaingi mereka. Nyatakan pemisahan yang dipakai dan patuhi.

### Pertumbuhan yang tidak boleh dilakukan

Membuat akun atau penjual palsu agar tampak ramai, menulis ulasan palsu, mengambil data kontak dari pihak lain tanpa izin, atau mengirim pesan massal tanpa persetujuan adalah penipuan atau pelanggaran privasi. Mengerjakan sisi pasokan sendiri sah, asalkan pembeli tahu bahwa penyedianya adalah kamu. Jangan menghitung akun tidak aktif sebagai pengguna di depan investor atau mitra.

### Keadilan bagi peserta kecil

Perubahan komisi atau peringkat mendadak bisa menghancurkan penghasilan peserta yang bergantung. Beri pemberitahuan, jelaskan alasannya, dan sediakan cara mengekspor data mereka. Itu juga menurunkan ketakutan calon peserta untuk bergabung.

## 2.11 Membangun, Bergabung, atau Tidak Keduanya

Untuk tim 2-3 orang dan pabrik kecil, keputusan yang sering benar adalah tidak membangun platform. Gunakan urutan pertanyaan berikut.

1. Adakah mekanisme efek jaringan yang bisa ditulis dalam satu kalimat dan diuji?
2. Apakah transaksi cukup sering untuk membiayai platform?
3. Bisakah satu jaringan atomik dipadatkan dengan jangkauan yang kamu miliki?
4. Apakah platform tetap dibutuhkan setelah perkenalan?
5. Apakah ada pelaku besar yang bisa menambahkannya sebagai fitur dalam sebulan?
6. Siapa yang menjalankan operasi, sengketa, dan keluhan tiap hari?
7. Berapa biaya yang sanggup hilang tanpa mengganggu usaha yang berjalan?

Satu jawaban "tidak" yang serius pada pertanyaan 1 sampai 4 cukup untuk menunda.

### Jalur yang lebih kecil

- **Alat dulu.** Buat alat pencatatan pesanan dan sampel untuk perajin. Ia bernilai tanpa jaringan.
- **Layanan perantara manual.** Cocokkan permintaan lewat pesan dan spreadsheet, pungut biaya sejak awal.
- **Bergabung dengan platform yang ada** dengan ambang keluar yang jelas.
- **Komunitas** tanpa komisi untuk memahami kebutuhan, dengan aturan privasi yang jelas.

### Kapan produk biasa lebih baik

Aplikasi klinik Studio Kanvas tidak mempertemukan klinik satu dengan klinik lain. Klinik ke-20 tidak membuat aplikasi lebih berguna bagi klinik pertama. Itu produk berlangganan. Keunggulannya dari mutu, dukungan, dan pemahaman alur. Memaksakan "platform klinik" demi cerita yang menarik akan memecah perhatian dan menambah risiko data kesehatan.

Efek lintas pelanggan baru muncul kalau ada manfaat nyata dari kehadiran pihak lain, misalnya pustaka templat alur yang disumbangkan klinik lain secara sukarela, tanpa data pasien, dan benar-benar dipakai. Uji dulu apakah ada yang mau menyumbang dan memakai sebelum membangunnya.

## 2.12 Mengurutkan Peluncuran

Kalau kamu memutuskan mencoba, urutan lebih penting daripada fitur. Susunan yang masuk akal untuk tim kecil:

**Tahap 0: bukti masalah.** Wawancara kedua sisi tentang kejadian terakhir. Kapan pengurus acara terakhir gagal mendapat pemasok? Apa yang mereka lakukan? Kapan perajin terakhir menganggur? Masalah yang tidak pernah membuat orang bertindak biasanya tidak akan membuat mereka membayar.

**Tahap 1: pencocokan manual.** Satu jaringan atomik, tanpa aplikasi. Spreadsheet, formulir, dan pesan. Ukur fill rate dan jam per transaksi.

**Tahap 2: alat untuk sisi yang sulit.** Bila perajin sulit dipertahankan, beri mereka sesuatu yang berguna sendirian: katalog warna, pengingat jadwal, catatan uang muka. Bayu cukup membuat yang paling sederhana dan mengukur pemakaian mingguan.

**Tahap 3: otomatisasi bagian yang berulang.** Hanya setelah prosesnya stabil. Mengotomatiskan proses yang belum dipahami membuat kesalahan terjadi lebih cepat.

**Tahap 4: jaringan atomik kedua.** Setelah yang pertama bertahan tanpa subsidi. Pakai pola yang sama dan catat apa yang tidak berpindah.

Tiap tahap punya gerbang keluar. Tulis ambangnya sebelum mulai, supaya hasil yang mengecewakan tidak ditafsirkan ulang sesudahnya.

| Gerbang | Ambang contoh (ilustrasi) |
|---|---|
| Keluar tahap 0 | Minimal 7 dari 10 wawancara tiap sisi menceritakan kejadian nyata dalam 6 bulan |
| Keluar tahap 1 | Fill rate 60% dan jam per transaksi di bawah 1 jam |
| Keluar tahap 2 | Separuh perajin aktif memakai alat tiap minggu selama 4 minggu |
| Keluar tahap 4 | Jaringan pertama untung kontribusi tanpa subsidi selama 3 bulan |

### Sisi mana yang didahulukan

Dahulukan sisi yang lebih sulit didapat atau yang kehadirannya paling menentukan bagi sisi lain. Kalau pembeli punya banyak pilihan di tempat lain, perbanyak pembeli mungkin kuncinya. Kalau perajin yang bermutu langka, rekrut mereka dulu, tetapi jangan terlalu banyak sebelum ada permintaan. Perajin yang menunggu berminggu-minggu tanpa pesanan akan pergi dengan cerita buruk.

Perbandingan kasar yang berguna: berapa pesanan yang bisa dikerjakan satu perajin, dibandingkan berapa pesanan yang datang. Bila satu perajin sanggup 8 pesanan per bulan dan pembeli menghasilkan 24, tiga sampai empat perajin yang responsif sudah cukup, bukan dua puluh.

```
Perajin yang dibutuhkan = 24 / 8 = 3, ditambah satu cadangan
```

## 2.13 Latihan Terbimbing: Membaca Dasbor Bulanan

Berikut data percobaan bursa suvenir selama tiga bulan. Semua angka ilustrasi.

| Ukuran | Bulan 1 | Bulan 2 | Bulan 3 |
|---|---|---|---|
| Permintaan masuk | 30 | 42 | 50 |
| Permintaan terpenuhi | 21 | 27 | 28 |
| Perajin aktif | 8 | 14 | 22 |
| Perajin mendapat pesanan | 6 | 8 | 9 |
| Pembeli memesan ulang | 2 | 5 | 6 |

Sekilas semuanya naik. Permintaan naik dua pertiga, perajin hampir tiga kali. Sekarang hitung rasio.

```
Fill rate           : 70%, 64%, 56%
Pemakaian perajin   : 75%, 57%, 41%
Pesanan per perajin : 2,6, 1,9, 1,3
```

Jaringan sedang memburuk di dua sisi sekaligus. Pembeli makin sering gagal, sementara perajin makin banyak yang menganggur. Itu terdengar bertentangan, tetapi bisa terjadi bila perajin baru tidak cocok dengan permintaan: warna lain, kategori lain, atau kota lain.

Pertanyaan berikutnya bukan "bagaimana menambah pengguna", melainkan "mengapa 22 permintaan gagal". Misalkan tim memeriksa satu per satu: 12 gagal karena jadwal terlalu dekat, 6 karena bentuk yang diminta tidak dikuasai siapa pun, 4 karena perajin tidak membalas.

| Sebab | Jumlah | Tindakan |
|---|---|---|
| Jadwal terlalu dekat | 12 | Tampilkan waktu pengerjaan minimum sejak awal |
| Bentuk tidak tersedia | 6 | Tolak cepat dan catat; rekrut satu perajin bentuk itu bila berulang |
| Perajin tidak membalas | 4 | Batas waktu balas; yang berkali-kali lalai dinonaktifkan sementara |

Keputusan bulan keempat: berhenti merekrut perajin umum, perbaiki informasi jadwal, dan tinjau lagi fill rate empat minggu kemudian. Ambangnya 65%. Kalau tidak tercapai, persempit kategori.

Perhatikan bahwa dasbor ini hanya lima baris. Ia cukup karena tiap baris terhubung dengan keputusan. Grafik jumlah pendaftar yang menanjak tidak akan memberi tahu apa pun tentang masalah di atas.

## 2.14 Data, Kepercayaan, dan Kewajiban

Platform mengumpulkan data tentang dua pihak: kontak, alamat, riwayat pesanan, kadang pembayaran. Data ini memberi nilai, sekaligus menimbulkan tanggung jawab. Indonesia memiliki undang-undang perlindungan data pribadi, dan ada aturan tentang perdagangan melalui sistem elektronik serta pembayaran. Rincian kewajibannya berubah dan bergantung pada bentuk usaha, jadi cek yang terbaru dan tanyakan ahli sebelum meluncurkan.

Kebiasaan minimum yang layak diterapkan sejak percobaan manual:

- Kumpulkan hanya yang dipakai untuk menjalankan pesanan.
- Beri tahu peserta apa yang dicatat, untuk apa, dan bagaimana meminta penghapusan.
- Batasi siapa yang bisa melihat. Spreadsheet yang tautannya terbuka untuk siapa saja adalah kebocoran yang menunggu terjadi.
- Jangan memakai data pesanan satu peserta untuk menyainginya atau menawarkannya kepada pesaingnya.
- Siapkan langkah bila data bocor: siapa diberi tahu, siapa menutup akses, dan catatan kejadian.

Kepercayaan juga menyangkut janji. Jangan menjanjikan "dijamin" bila tidak ada dana atau proses untuk menjaminnya. Tulis batasnya: apa yang diganti, berapa maksimalnya, dan syaratnya. Janji yang jelas dan sempit lebih dipercaya daripada janji besar yang gagal saat pertama diuji.

Untuk tim 2-3 orang, tanggung jawab ini adalah biaya nyata dalam jam dan perhatian. Masukkan dalam hitungan titik impas dan dalam keputusan membangun atau tidak.

## 2.15 Studi Kasus

### Kasus 1: Bursa lilin hias

Raka mengusulkan bursa yang mempertemukan pengurus acara dengan perajin lilin hias, dengan target 200 perajin di lima kota dalam setahun. Sinta mendukung karena bisa mengisi konten. Bayu menghitung bahwa dengan empat kategori, tiap pembeli hanya melihat sekitar 10 perajin yang relevan.

Analisis: target jumlah total menyembunyikan kepadatan. Rencana yang lebih waras adalah satu kota, satu kategori (suvenir pernikahan), pengurus acara sebagai sisi pembeli, dan percobaan manual delapan minggu. Ukuran: fill rate, waktu respons, pesanan ulang oleh pengurus acara, dan pesanan yang terjadi di luar catatan. Pelita Jaya boleh menjadi salah satu perajin, tetapi konflik kepentingannya harus diumumkan kepada perajin lain.

### Kasus 2: Komisi naik

Setelah enam bulan percobaan (ilustrasi), tim menaikkan take rate dari 8% ke 15% karena rugi. Dalam dua bulan pesanan tercatat turun 40%, sementara perajin masih mengirim foto ke pengurus acara yang sama lewat pesan.

Analisis: nilai yang ditawarkan setelah perkenalan lebih kecil daripada biaya. Menekan perajin tidak memperbaiki hal itu. Pilihan: hitung nilai yang hilang bila mereka keluar, turunkan komisi untuk pesanan ulang, tambahkan jaminan atau alat yang benar-benar dipakai, atau pindah ke biaya langganan alat. Kalau tidak ada yang masuk akal, hentikan dengan memberi tahu peserta, selesaikan pesanan berjalan, dan serahkan data mereka.

### Kasus 3: Pelita Jaya ditawari menjadi "pemasok utama"

Sebuah marketplace menawarkan lencana dan posisi atas bila Pelita Jaya menjual eksklusif. Pak Hasan tertarik karena pesanan hias bisa naik. Dina mengingatkan bahwa pesanan acara datang dari hubungan langsung.

Analisis: eksklusivitas menghapus kemampuan multi-homing, yang adalah perlindungan Pelita Jaya. Sebelum menjawab, baca syarat terbaru: jangka waktu, biaya, hak mengubah aturan, cara keluar, dan data pembeli. Hitung penjualan tambahan yang dibutuhkan untuk menutup saluran yang ditutup. Jangan menandatangani tanpa memahami syaratnya, dan mintalah ahli meninjau bila nilainya besar.

## 2.16 Kesalahan Umum

- Menyebut produk berlangganan sebagai platform padahal peserta tidak saling memengaruhi.
- Mengukur keberhasilan dari pendaftar, bukan fill rate, respons, dan transaksi ulang.
- Memakai rumus kuadratis untuk meramal nilai uang.
- Menghitung total peserta nasional sementara transaksinya lokal dan per kategori.
- Menambah sisi yang sudah berlebih karena mudah direkrut.
- Menetapkan komisi dari kebutuhan biaya, bukan dari nilai setelah perkenalan.
- Tidak memperkirakan kebocoran saat menghitung titik impas.
- Meluaskan ke kota baru seolah jaringan lama ikut pindah.
- Membuat akun, ulasan, atau pesanan palsu agar tampak ramai.
- Membangun platform sambil usaha inti kekurangan jam dan kas.
- Tidak menghitung jam operasi, sengketa, dan bantuan pengguna yang tumbuh bersama transaksi.
- Mengklaim efek data tanpa membandingkan hasil sebelum dan sesudah data dipakai, atau memakai data klien tanpa izin.
- Menulis ambang keputusan setelah hasil keluar, sehingga hasil apa pun bisa dianggap cukup untuk melanjutkan.
- Menjanjikan jaminan kepada pembeli tanpa dana dan proses untuk memenuhinya.

## Rangkuman

Efek jaringan adalah mekanisme yang harus ditulis dan diuji, bukan label. Nilainya sering jenuh, sehingga massa kritis bisa dihitung dengan kurva yang melandai dan turun bila layanan berguna tanpa jaringan. Yang menentukan adalah peserta yang relevan, bukan total. Likuiditas dan retensi lebih jujur daripada jumlah pendaftar. Kemacetan, persaingan sisi yang sama, kepercayaan, dan multi-homing membatasi keunggulan. Kebocoran muncul ketika biaya platform melebihi nilai yang hilang bila keluar, dan pengaruhnya pada titik impas besar. Tata kelola yang adil dan jujur adalah bagian dari produk. Untuk usaha kecil, alat, layanan manual, atau produk biasa sering lebih tepat daripada platform.

## Glosarium

- **Churn**: porsi peserta yang berhenti dalam satu periode.
- **Envelopment (penyelubungan)**: platform besar memasukkan fungsi pihak lain ke dalam paketnya.
- **Fill rate**: porsi permintaan yang berhasil terpenuhi.
- **Jaringan atomik**: jaringan terkecil yang cukup padat untuk berjalan sendiri.
- **Kohort**: kelompok peserta yang bergabung pada periode yang sama.
- **Likuiditas**: peluang peserta yang berniat bertransaksi berhasil dalam waktu wajar.
- **Massa kritis**: jumlah minimum peserta agar nilai melebihi biaya bergabung.
- **Multi-homing**: memakai beberapa platform sekaligus.
- **Disintermediasi**: transaksi berpindah ke luar platform setelah perkenalan.
- **Take rate**: porsi nilai transaksi yang diambil platform.
- **Fungsi jenuh**: nilai yang naik makin lambat seiring bertambahnya peserta.

## Soal Latihan

### A. Konsep

1. Mengapa biaya pindah tinggi bukan bukti efek jaringan?
2. Jelaskan mengapa 200 perajin terdaftar belum tentu berarti jaringan yang padat.
3. Apa arti likuiditas, dan mengapa ia lebih jujur daripada jumlah pendaftar?
4. Sebutkan dua alasan kebocoran cenderung naik setelah hubungan berulang.
5. Jelaskan satu cara sah memulai platform dengan mengerjakan satu sisi sendiri, dan satu cara yang tidak sah.

### B. Hitungan dan Penerapan

6. Hitung jumlah pasangan pada 20 dan 40 pengguna. Lalu hitung jumlah hubungan bila tiap pengguna hanya berinteraksi dengan sekitar 5 orang lain (tiap hubungan dihitung sekali). Apa yang kamu simpulkan?
7. Nilai per peserta = 30.000 + 200.000 x n / (n + 80), harga 130.000. Berapa n minimum?
8. Peserta baru 30 per bulan, churn 12%. Berapa ukuran seimbang? Berapa churn yang dibutuhkan untuk mencapai 500 dengan peserta baru sama?
9. Pesanan 600.000, take rate 15%. Nilai yang hilang bila keluar: risiko gagal bayar 5% dari pesanan, biaya waktu 20.000, dan kemudahan 10.000. Apakah peserta cenderung keluar? Berapa take rate maksimum?
10. Pesanan 400.000, take rate 10%, biaya variabel 15.000 per pesanan, biaya tetap 6.000.000 per bulan. Hitung titik impas. Lalu hitung hasil bila 500 pesanan lahir di platform tetapi 40% bocor.

### C. Kasus

11. Studio Kanvas diminta membuat "platform" bagi 15 klinik agar mereka bisa melihat jadwal masing-masing. Uji apakah ada efek jaringan, sebutkan risikonya, dan rekomendasikan.
12. Sebuah percobaan bursa suvenir: 40 permintaan, 14 terpenuhi, 30 perajin, 6 mendapat pesanan, pembeli jarang memesan lagi. Diagnosis masalahnya dan susun rencana delapan minggu dengan ambang keputusan.

## Tugas Lapangan: Uji Platform Tanpa Aplikasi

Pilih satu ide pertemuan dua pihak di sekitarmu. Kerjakan:

1. Tulis mekanisme efek jaringan dalam satu kalimat dengan format di bagian 2.1.
2. Rumuskan jaringan atomik: tempat, kategori, waktu, jenis pembeli.
3. Wawancarai tiga calon dari tiap sisi tentang perilaku terakhir mereka, bukan niat. Minta izin sebelum mencatat data kontak.
4. Lakukan pencocokan manual minimal lima permintaan bila memungkinkan, dengan persetujuan semua pihak dan tanpa mengaku sebagai pihak lain.
5. Catat fill rate, waktu respons, sebab gagal, dan biaya waktumu.
6. Perkirakan nilai yang hilang bila peserta keluar dan take rate maksimum.
7. Tulis keputusan: lanjut, ubah, atau hentikan, beserta ambang yang dipakai.

Bila tidak bisa menjalankan pencocokan, cukup langkah 1 sampai 3 dan hitung asumsimu dengan jelas.

## Bacaan Lanjutan

- Geoffrey G. Parker, Marshall W. Van Alstyne, dan Sangeet Paul Choudary, *Platform Revolution*.
- Michael A. Cusumano, Annabelle Gawer, dan David B. Yoffie, *The Business of Platforms*.
- Andrew Chen, *The Cold Start Problem*. Tentang jaringan atomik dan peluncuran.
- Carl Shapiro dan Hal R. Varian, *Information Rules*. Efek jaringan dan biaya berpindah.
