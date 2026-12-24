# Bab 9. Skenario dan Ketidakpastian

> C10 Strategy. Bab ini membahas cara mengambil keputusan ketika masa depan tidak bisa diramalkan dengan satu angka: scenario planning, real options, dan taruhan kecil. Semua angka contoh Pelita Jaya dan Studio Kanvas adalah **angka ilustrasi terpisah** dari usaha fiktif.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan risiko yang bisa dihitung peluangnya dengan ketidakpastian yang tidak bisa.
2. Menentukan seberapa dalam ketidakpastian yang kamu hadapi, lalu memilih alat yang sesuai.
3. Menyusun empat skenario yang masuk akal dan berbeda nyata dari dua ketidakpastian utama.
4. Menguji beberapa pilihan strategi terhadap semua skenario memakai nilai harapan, maximin, dan minimax regret.
5. Menghitung nilai sebuah opsi nyata (real option) sederhana dengan pohon keputusan, dan batas atas nilai informasi.
6. Merancang taruhan kecil dengan batas kerugian, kriteria berhenti, dan tanda peringatan dini.

## Cara Belajar Bab Ini

Alokasikan satu sampai dua minggu. Baca 9.1 sampai 9.4 lalu tulis daftar lima hal yang kamu tidak tahu tentang tiga tahun ke depan untuk pabrik dan untuk software company-mu. Jangan langsung menjawabnya. Daftar itu jadi bahan latihan di 9.4 sampai 9.6 dan di tugas lapangan.

Untuk hitungan di 9.7 dan 9.8, kerjakan ulang di spreadsheet. Ubah peluang dan lihat kapan pilihanmu berbalik. Kebiasaan itu lebih berharga daripada angka akhirnya.

## 9.1 Mengapa Satu Ramalan Tidak Cukup

Kebanyakan rencana usaha kecil diam-diam berisi satu ramalan. "Tahun depan pesanan naik sedikit, harga bahan kira-kira sama, Ayah masih sehat, dan klien software tetap datang." Rencana lalu disusun rapi di atas ramalan itu. Kalau ramalan meleset, seluruh rencana ikut goyah, dan orang biasanya baru sadar setelah uang keluar.

Masalahnya bukan bahwa orang tidak pandai meramal. Banyak hal memang tidak bisa diramal dengan teliti: harga bahan baku yang bergantung pada pasar dunia, perubahan selera pembeli, aturan baru, kesehatan orang kunci, dan untuk bisnis AI, kemampuan model yang berubah dalam hitungan bulan. Untuk hal-hal seperti itu, pertanyaan yang lebih berguna bukan "apa yang akan terjadi" melainkan "kalau beberapa hal yang berbeda terjadi, apa yang tetap baik untuk kulakukan".

### Risiko dan ketidakpastian

Ekonom Frank Knight pada 1921 membedakan **risiko** (risk), yaitu keadaan yang peluangnya bisa diperkirakan dengan cukup masuk akal, dari **ketidakpastian** (uncertainty), yaitu keadaan yang peluangnya sendiri tidak diketahui.

- Risiko: berapa persen lilin cacat dalam satu batch, kalau kamu punya catatan 200 batch sebelumnya.
- Ketidakpastian: apakah lilin hias untuk acara akan tetap disukai lima tahun lagi.

Perbedaan ini penting karena alatnya berbeda. Untuk risiko, hitungan peluang dan statistik (C05) bekerja baik. Untuk ketidakpastian, memasang angka peluang boleh, tetapi anggap angka itu sebagai tebakan yang perlu diuji sensitivitasnya, bukan fakta. Jangan sampai angka yang tampak teliti membuatmu lupa bahwa ia dikarang di sore hari.

### Empat tingkat ketidakpastian

Sebuah kerangka yang banyak dipakai, ditulis Hugh Courtney, Jane Kirkland, dan Patrick Viguerie di Harvard Business Review pada 1997, membagi situasi menjadi empat tingkat.

| Tingkat | Gambaran | Contoh untuk usahamu | Alat yang cocok |
|---|---|---|---|
| 1. Masa depan cukup jelas | Satu perkiraan cukup untuk memutuskan | Pesanan rutin lembaga yang sudah berjalan bertahun-tahun | Anggaran dan proyeksi biasa |
| 2. Beberapa kemungkinan terpisah | Hasilnya salah satu dari sedikit pilihan yang jelas | Tender satu pelanggan besar diterima atau ditolak | Pohon keputusan |
| 3. Rentang kemungkinan | Hasil bisa di mana saja dalam rentang | Volume pasar lilin hias di daerahmu | Skenario |
| 4. Benar-benar kabur | Bentuk permainan pun belum jelas | Model bisnis media berbasis AI beberapa tahun lagi | Taruhan kecil, belajar cepat |

Kesalahan yang umum ada dua. Pertama, memperlakukan tingkat 3 atau 4 seperti tingkat 1, lalu membuat proyeksi lima tahun sampai digit terakhir. Kedua, memperlakukan semua hal seperti tingkat 4, lalu menunda semua keputusan dengan alasan "tidak pasti". Banyak keputusan harian sebenarnya ada di tingkat 1 atau 2 dan bisa diputuskan sekarang.

## 9.2 Sebelum Membuat Skenario: Tentukan Keputusannya

Skenario tanpa keputusan hanya menjadi cerita menarik. Mulailah dengan menulis **pertanyaan keputusan** (focal question) yang jelas, berbatas waktu, dan milik kamu.

Contoh yang kabur: "Bagaimana masa depan industri lilin?"

Contoh yang jelas: "Apakah dalam dua tahun ke depan Pelita Jaya menambah kapasitas produksi, mendalami pesanan warna khusus, atau mempertahankan keadaan sekarang?"

Pertanyaan kedua menentukan ketidakpastian mana yang relevan. Kurs mata uang hanya penting kalau ia memengaruhi harga bahanmu. Tren dekorasi hanya penting kalau ia menyentuh produk yang akan kamu buat.

Tentukan juga **horizon waktu**. Terlalu pendek, skenario tidak berbeda dari hari ini. Terlalu panjang, semuanya terasa sama-sama mungkin. Untuk usaha kecil, dua sampai lima tahun biasanya cukup. Untuk bisnis yang menyentuh AI, horizon satu sampai dua tahun sering lebih berguna.

## 9.3 Scenario Planning

**Skenario** (scenario) adalah cerita yang koheren dan masuk akal tentang bagaimana masa depan bisa berkembang. Ia bukan ramalan dan bukan versi "optimis, sedang, pesimis" dari satu angka. Skenario yang baik menggambarkan dunia yang berbeda secara struktur, sehingga keputusan terbaik di satu dunia bisa berbeda dari dunia lain.

Contoh yang sering dikutip adalah Royal Dutch Shell. Pada awal 1970-an, tim perencana yang dikaitkan dengan Pierre Wack menyiapkan para manajer terhadap kemungkinan guncangan pasokan minyak. Ketika krisis minyak 1973 terjadi, Shell dinilai lebih siap bereaksi dibanding banyak pesaingnya. Pelajaran yang aman diambil: nilai skenario bukan pada ketepatan tebakan, melainkan pada cara berpikir para pengambil keputusan yang sudah pernah "tinggal" di dunia tersebut sebelum ia datang.

### Langkah-langkah

1. Tulis pertanyaan keputusan dan horizonnya.
2. Daftar semua faktor yang bisa memengaruhi keputusan.
3. Pisahkan antara yang hampir pasti dan yang tidak pasti.
4. Nilai faktor tidak pasti berdasarkan **dampak** dan **tingkat ketidakpastian**.
5. Pilih dua yang berdampak paling besar, paling tidak pasti, dan relatif tidak saling bergantung.
6. Silangkan menjadi empat skenario, beri nama, dan tulis ceritanya.
7. Uji pilihan strategi di tiap skenario.
8. Tentukan tanda peringatan dini yang memberi tahu dunia mana yang sedang terbentuk.

### Langkah 2 dan 3: daftar faktor

Untuk membantu mengumpulkan faktor, lihat beberapa sisi: ekonomi (daya beli), teknologi, aturan, sosial (selera, kebiasaan acara), pemasok, pesaing, dan orang di dalam usaha. Cara ini kadang disebut analisis PESTEL (political, economic, social, technological, environmental, legal). Jangan menghafal singkatannya. Gunakan sebagai daftar periksa agar tidak ada sisi yang terlewat.

Faktor yang hampir pasti disebut **elemen yang sudah ditentukan** (predetermined elements). Misalnya usia Pak Hasan dan Dina bertambah, atau pembeli makin terbiasa memesan lewat ponsel. Ini masuk ke semua skenario, bukan menjadi sumbu.

### Langkah 4 dan 5: memilih dua sumbu

| Faktor (ilustrasi terpisah) | Dampak (1-5) | Ketidakpastian (1-5) | Dampak x ketidakpastian |
|---|---|---|---|
| Harga dan pasokan parafin | 5 | 4 | 20 |
| Permintaan lilin hias dan acara | 4 | 4 | 16 |
| Pendatang baru di daerah | 3 | 3 | 9 |
| Aturan lingkungan atau keselamatan produk | 3 | 2 | 6 |
| Kebiasaan pesan lewat ponsel | 3 | 1 | 3 |

Dua teratas menjadi sumbu. Perhatikan bahwa angka 1-5 itu penilaian, bukan pengukuran. Manfaatnya ada pada diskusi: kalau kamu dan ayahmu memberi angka yang jauh berbeda, justru di situ ada pengetahuan yang perlu dibicarakan.

Pastikan kedua sumbu tidak praktis satu hal yang sama. "Ekonomi lesu" dan "penjualan turun" terlalu berkaitan, sehingga dua kuadran menjadi tidak masuk akal.

Kalau ada ketidakpastian lain yang sangat besar tetapi tidak masuk sumbu, misalnya kesehatan orang kunci, jangan dibuang. Perlakukan sebagai **kejutan** (wild card) yang diuji terpisah: "Di skenario mana pun, apa yang terjadi kalau Pak Hasan tidak bisa bekerja selama tiga bulan?"

## 9.4 Menulis Skenario

Silangkan dua sumbu: bahan baku (stabil atau mahal dan sulit) dan permintaan lilin hias/acara (tumbuh atau lesu). Beri setiap kuadran nama yang mudah diingat.

| | Bahan stabil | Bahan mahal dan sulit |
|---|---|---|
| Permintaan tumbuh | A. Panen Tenang | B. Rebutan Bahan |
| Permintaan lesu | C. Sepi tapi Aman | D. Badai Ganda |

Tiap skenario ditulis sebagai cerita pendek dari sudut pandang masa depan. Contoh (fiktif):

> **B. Rebutan Bahan.** Akhir 2029. Pesanan acara terus bertambah karena banyak penyelenggara mencari dekorasi buatan lokal. Namun pasokan parafin tersendat beberapa kali setahun dan harganya sering berubah. Produsen yang hanya menjual lilin polos kesulitan menaikkan harga. Yang punya produk bernilai lebih tinggi dan pemasok cadangan masih bisa memilih pesanan.

Cerita yang baik memenuhi empat syarat.

- **Masuk akal.** Ada urutan sebab-akibat, bukan sekadar "semuanya buruk".
- **Berbeda.** Keputusan yang tepat di satu dunia bisa keliru di dunia lain.
- **Konsisten.** Tidak berisi hal yang saling meniadakan.
- **Relevan.** Menyentuh pertanyaan keputusan.

Jangan memberi nama "skenario terbaik" dan "skenario terburuk" lalu memperlakukan yang di tengah sebagai rencana sebenarnya. Kalau itu yang terjadi, kamu kembali ke satu ramalan.

### Menghindari skenario favorit

Setiap orang punya dunia yang ingin ia percayai. Pendiri software cenderung menulis dunia di mana semua klien butuh AI dengan budget besar. Pemilik pabrik lama cenderung menulis dunia yang mirip masa lalu. Dua penangkalnya: minta orang lain menulis satu skenario yang paling tidak kamu sukai, dan untuk tiap skenario tanyakan "bukti apa yang sudah ada hari ini bahwa dunia ini mulai terbentuk".

## 9.5 Contoh Cerita untuk Tiga Kuadran Lain

Bagian ini melengkapi contoh B di atas, supaya kamu melihat seberapa berbeda keempat dunia itu seharusnya. Semua fiktif.

> **A. Panen Tenang.** Akhir 2029. Pasokan bahan lancar dan harganya bergerak wajar. Penyelenggara acara makin banyak memesan lilin dengan warna sesuai tema. Masalah terbesar produsen bukan mencari pembeli, melainkan memenuhi pesanan tepat waktu di musim ramai. Beberapa pendatang baru muncul karena pasarnya terlihat menarik. Yang mutunya konsisten menjadi pilihan utama.

> **C. Sepi tapi Aman.** Akhir 2029. Bahan mudah didapat, tetapi acara besar berkurang dan pembeli lebih berhati-hati membelanjakan uang. Lilin polos untuk kebutuhan rutin tetap laku, dengan persaingan harga yang ketat. Produsen dengan biaya tetap rendah dan pelanggan lembaga yang setia bertahan dengan nyaman. Yang baru saja membeli peralatan besar menanggung cicilan untuk mesin yang menganggur.

> **D. Badai Ganda.** Akhir 2029. Bahan mahal dan sering terlambat, sementara pembeli menunda pesanan hias. Produsen terpaksa memilih antara menaikkan harga dan kehilangan volume, atau menahan harga dan kehilangan margin. Yang punya catatan biaya per batch tahu produk mana yang harus dihentikan lebih dulu. Yang tidak punya catatan baru mengetahuinya setelah kas menipis.

Perhatikan kalimat terakhir cerita D. Ia menghubungkan skenario dengan sebuah kemampuan yang bisa dibangun hari ini, yaitu pencatatan biaya. Cerita yang bagus sering menghasilkan temuan seperti ini: hal kecil yang nilainya jauh berbeda tergantung dunia mana yang datang.

### Menjalankan sesi skenario dua jam

Kamu tidak perlu konsultan. Susunan berikut bisa dipakai bersama ayahmu, satu karyawan senior, atau rekan software-mu.

| Waktu | Kegiatan | Hasil |
|---|---|---|
| 0-15 menit | Sepakati pertanyaan keputusan dan horizon | Satu kalimat di papan |
| 15-40 menit | Tiap orang menulis faktor sendiri, satu per kartu | Tumpukan kartu |
| 40-60 menit | Kelompokkan, beri nilai dampak dan ketidakpastian | Dua sumbu |
| 60-95 menit | Dua kelompok kecil menulis dua cerita masing-masing | Empat cerita pendek |
| 95-120 menit | "Kalau dunia ini datang, apa yang kita sesali tidak dikerjakan sekarang?" | Daftar langkah dan tanda peringatan |

Aturan yang membantu: yang paling senior bicara paling akhir. Di usaha keluarga, begitu pemilik menyatakan pendapat, orang lain cenderung mengikuti. Menulis dulu di kartu menjaga agar pengamatan karyawan tidak hilang.

Pertanyaan penutup di tabel itu sengaja berbentuk penyesalan. Orang lebih mudah menjawabnya daripada "apa strategi kita", dan jawabannya langsung berupa tindakan.

## 9.6 Tanda Peringatan Dini

**Tanda peringatan dini** (early warning signals atau signposts) adalah hal yang bisa diamati dan diukur, yang menunjukkan bahwa sebuah skenario sedang menguat. Tanpa ini, skenario hanya dibaca sekali lalu dilupakan.

| Tanda | Cara memantau | Ambang (ilustrasi terpisah) | Menunjuk ke |
|---|---|---|---|
| Harga beli parafin per kg | Catat setiap nota | Naik lebih dari 15% dalam 3 bulan | B atau D |
| Waktu tunggu pasokan | Catat tanggal pesan dan terima | Lebih dari 14 hari dua kali berturut | B atau D |
| Pesanan acara per bulan | Buku pesanan | Turun tiga bulan berturut, dibanding bulan sama tahun lalu | C atau D |
| Permintaan warna khusus | Catat tiap pertanyaan masuk | Naik dua kali lipat dalam setahun | A atau B |

Tetapkan **pemilik** tiap tanda dan kapan diperiksa. Tanda yang menjadi tugas "semua orang" biasanya tidak dipantau siapa pun. Pemeriksaannya bisa menjadi bagian rapat bulanan yang dibahas di bab 10.

Bandingkan dengan bulan yang sama tahun sebelumnya bila usahamu musiman, seperti dibahas di bab 2. Penurunan setelah musim ramai belum tentu tanda apa-apa.

## 9.7 Menguji Pilihan terhadap Skenario

Sekarang kembali ke pertanyaan keputusan. Misalkan ada tiga pilihan untuk dua tahun.

- **X. Perbesar kapasitas grosir.** Tambah peralatan dan stok, kejar volume.
- **Y. Dalami warna khusus dengan resep terdokumentasi.** Volume lebih kecil, margin lebih tinggi, ada pemasok cadangan.
- **Z. Pertahankan.** Tidak mengubah banyak.

Perkiraan tambahan laba per tahun dibanding hari ini, dalam juta rupiah (**ilustrasi terpisah**):

| Pilihan | A. Panen Tenang | B. Rebutan Bahan | C. Sepi tapi Aman | D. Badai Ganda |
|---|---|---|---|---|
| X. Kapasitas grosir | 90 | 30 | -10 | -50 |
| Y. Warna khusus | 60 | 40 | 25 | 10 |
| Z. Pertahankan | 20 | 5 | 5 | -15 |

Tabel ini sering disebut **payoff table**. Membuat angkanya adalah pekerjaan terberat. Tuliskan asumsi di balik tiap sel, karena orang lain harus bisa membantahnya.

### Tiga cara menilai

**1. Nilai harapan** (expected value). Kalikan tiap hasil dengan peluang skenarionya lalu jumlahkan. Dengan peluang sama rata 25%:

```
X = 0,25 x (90 + 30 - 10 - 50) = 15
Y = 0,25 x (60 + 40 + 25 + 10) = 33,75
Z = 0,25 x (20 + 5 + 5 - 15)   = 3,75
```

**2. Maximin.** Pilih yang hasil terburuknya paling tinggi. Hasil terburuk X adalah -50, Y adalah 10, Z adalah -15. Pilih Y. Cara ini sangat hati-hati, cocok kalau kerugian besar bisa mematikan usaha.

**3. Minimax regret.** **Regret** adalah selisih antara hasil terbaik di suatu skenario dan hasil pilihanmu di skenario itu. Cari regret terbesar tiap pilihan, lalu pilih yang terkecil. Hasil terbaik tiap skenario: A = 90, B = 40, C = 25, D = 10.

| Pilihan | Regret A | Regret B | Regret C | Regret D | Regret terbesar |
|---|---|---|---|---|---|
| X | 0 | 10 | 35 | 60 | 60 |
| Y | 30 | 0 | 0 | 0 | 30 |
| Z | 70 | 35 | 20 | 25 | 70 |

Y menang di ketiga ukuran pada peluang sama rata. Strategi yang hasilnya cukup baik di banyak dunia disebut **tangguh** (robust).

### Kapan jawabannya berbalik

Jangan berhenti di situ. Misalkan kamu sangat yakin dunia A akan terjadi: peluang A 70%, tiga lainnya masing-masing 10%.

```
X = 0,7 x 90 + 0,1 x (30 - 10 - 50) = 63 - 3   = 60
Y = 0,7 x 60 + 0,1 x (40 + 25 + 10) = 42 + 7,5 = 49,5
Z = 0,7 x 20 + 0,1 x (5 + 5 - 15)   = 14 - 0,5 = 13,5
```

Sekarang X unggul. Lalu berapa keyakinan yang dibutuhkan agar X layak? Misalkan peluang A = p dan sisanya dibagi rata. Maka X = 100p - 10 dan Y = 35p + 25. Keduanya sama ketika 65p = 35, yaitu p sekitar 54%.

Pertanyaan yang jauh lebih berguna daripada "mana yang terjadi" sekarang adalah "apakah kita sungguh yakin lebih dari 54% bahwa permintaan tumbuh dan bahan stabil, dan sanggupkah kita menanggung rugi 50 juta kalau ternyata salah".

### Tiga jenis langkah

Setelah menguji, kelompokkan tindakan.

- **Langkah tanpa penyesalan** (no-regrets moves): baik di semua skenario. Contoh: menulis resep warna, mencatat biaya per batch, mencari pemasok cadangan.
- **Opsi** (options): biaya kecil sekarang yang memberi hak bertindak lebih besar nanti. Contoh: uji pesanan warna khusus tiga bulan.
- **Taruhan besar** (big bets): hasil sangat baik di sebagian dunia dan buruk di dunia lain. Contoh: membeli peralatan besar dengan utang.

Untuk usaha kecil, urutan yang sehat biasanya: kerjakan semua langkah tanpa penyesalan, beli beberapa opsi, dan tunda taruhan besar sampai tanda peringatan memberi arah.

Perhatikan bahwa "tanpa penyesalan" tetap memakai jam dan uang. Daftar yang terlalu panjang tetap harus diprioritaskan.

## 9.8 Real Options

**Opsi** dalam keuangan adalah hak, tanpa kewajiban, untuk membeli atau menjual sesuatu pada harga tertentu. **Real option** menerapkan gagasan yang sama pada keputusan usaha nyata: hak untuk menunda, memperluas, menghentikan, atau mengubah sebuah investasi setelah informasi baru muncul.

Intinya: fleksibilitas punya nilai. Proyeksi arus kas biasa (C03) sering menganggap kamu memutuskan semuanya di awal lalu tidak pernah berubah pikiran. Kenyataannya kamu bisa berhenti di tengah jalan.

| Jenis opsi | Arti | Contoh |
|---|---|---|
| Menunda (defer) | Menunggu informasi sebelum berinvestasi | Tunda membeli tangki besar sampai pesanan terbukti |
| Bertahap (stage) | Investasi dipecah, tiap tahap punya gerbang | Uji, lalu satu lini kecil, lalu lini penuh |
| Memperluas (expand) | Berhak menambah kalau berhasil | Menyewa tempat yang bisa diperluas |
| Menghentikan (abandon) | Berhak keluar dan menyelamatkan sebagian uang | Peralatan yang bisa dijual lagi |
| Mengubah (switch) | Aset bisa dipakai untuk hal lain | Cetakan yang bisa dipakai beberapa ukuran |

### Contoh: beli sekarang atau uji dulu

Pelita Jaya menimbang peralatan cetak baru untuk lilin hias. Semua angka **ilustrasi terpisah**, dan NPV (net present value, C03) sudah dihitung pada tanggal keputusan.

- Peluang permintaan tinggi: 40%. Peluang rendah: 60%.
- **Beli penuh sekarang:** NPV +50 juta kalau tinggi, -25 juta kalau rendah.
- **Uji dulu:** biaya uji Rp 8 juta. Setelah enam bulan hasilnya menunjukkan permintaan tinggi atau rendah. Kalau tinggi, beli peralatan dengan NPV +40 juta (lebih kecil karena terlambat enam bulan, dan biaya uji belum dihitung). Kalau rendah, berhenti.

Pohon keputusannya:

```
Beli sekarang : 0,4 x 50 + 0,6 x (-25) = 20 - 15 = 5 juta
Uji dulu      : -8 + 0,4 x 40 + 0,6 x 0 = -8 + 16 = 8 juta
Selisih       : 8 - 5 = 3 juta
```

Uji dulu bernilai 3 juta lebih tinggi, walaupun biayanya Rp 8 juta dan keuntungan dunia baik berkurang. Yang dibeli dengan Rp 8 juta itu adalah kemampuan untuk tidak rugi Rp 25 juta di dunia buruk. Selain itu, kerugian terburuk turun dari 25 juta menjadi 8 juta.

### Kapan menunggu tidak lebih baik

Kalau peluang permintaan tinggi = p:

```
Beli sekarang = 50p - 25(1 - p) = 75p - 25
Uji dulu      = 40p - 8
Sama besar    = 35p = 17, sehingga p sekitar 49%
```

Di atas sekitar 49%, membeli langsung lebih baik secara nilai harapan. Di bawahnya, uji dulu lebih baik. Menunggu punya biaya: pesaing bisa mengisi pasar (bab 6), dan sebagian penjualan hilang. Real option bukan alasan untuk selalu menunda.

### Uji yang tidak sempurna

Contoh di atas menganggap uji memberi jawaban yang pasti benar. Kenyataannya tidak. Enam bulan uji bisa jatuh di musim ramai dan memberi kesan permintaan lebih tinggi dari sebenarnya. Kalau sinyalnya sering keliru, nilai uji turun, dan kamu bisa mengambil keputusan salah dengan lebih percaya diri. Karena itu rancang uji agar hasilnya bisa membedakan: tentukan sebelum mulai angka apa yang berarti "tinggi", dan pastikan yang diuji adalah perilaku membayar, bukan pujian.

### Opsi punya tanggal kedaluwarsa

Sebagian opsi hilang kalau tidak dipakai. Kesempatan mencatat cara Pak Hasan mencampur warna sambil bekerja berdampingan adalah contoh yang jelas: ia hanya ada selama beliau bersedia dan mampu mengajar. Untuk opsi seperti ini, "menunggu sampai lebih pasti" justru keputusan paling berisiko.

## 9.9 Taruhan Kecil

**Taruhan kecil** (small bets) adalah percobaan yang murah, cepat, dan dirancang agar kamu belajar sesuatu yang menentukan. Cocok untuk ketidakpastian tingkat 3 dan 4.

### Kerugian yang sanggup ditanggung

Peneliti kewirausahaan Saras Sarasvathy mengamati bahwa banyak pengusaha berpengalaman tidak memulai dari "berapa untung yang diharapkan", melainkan dari **affordable loss**: berapa yang sanggup hilang tanpa membahayakan hal lain. Prinsip ini bagian dari cara berpikir yang ia sebut effectuation.

Tetapkan batas dalam dua mata uang: uang dan jam. Jam pendiri sering lebih langka daripada uang.

### Kartu taruhan

Tulis satu halaman sebelum mulai.

| Bagian | Contoh Studio Kanvas (fiktif, ilustrasi terpisah) |
|---|---|
| Hipotesis | Klien lama mau membayar asisten AI untuk menjawab pertanyaan pelanggan mereka |
| Yang diuji | Kesediaan membayar, bukan kemampuan teknis |
| Batas uang | Rp 6.000.000 |
| Batas jam | 60 jam dalam 8 minggu |
| Ambang lanjut | Minimal 2 klien membayar uji coba dan jam dukungan di bawah 4 jam per klien per bulan |
| Ambang berhenti | Tidak ada yang mau membayar sampai minggu ke-6, atau batas jam habis |
| Tanggal keputusan | Minggu ke-8 |
| Yang dipelajari walau gagal | Alasan klien menolak, biaya pemakaian model per percakapan |

Harga dan kemampuan model AI berubah cepat, jadi cek yang terbaru sebelum menghitung biaya per percakapan.

**Kriteria berhenti** (kill criteria) ditulis **sebelum** mulai. Setelah uang dan jam keluar, orang cenderung melanjutkan karena sayang dengan yang sudah dikeluarkan. Ini **sunk cost**: biaya yang sudah terjadi dan tidak bisa ditarik kembali, sehingga tidak seharusnya memengaruhi keputusan ke depan (C04).

### Pre-mortem

Psikolog Gary Klein mempopulerkan latihan **pre-mortem**: sebelum memulai, tim membayangkan bahwa setahun kemudian proyek sudah gagal total, lalu setiap orang menulis sebabnya. Berbeda dengan bertanya "apa risikonya", pertanyaan ini membuat orang lebih bebas menyebut keraguan.

Contoh hasil pre-mortem uji warna khusus (fiktif): "Pak Hasan sakit dan resepnya belum tertulis", "satu pengurus acara yang jadi sumber pesanan pindah", "pesanan grosir terlambat karena alat dipakai bergantian". Tiap sebab yang masuk akal diberi pencegahan atau tanda peringatan.

### Portofolio taruhan

Jangan hanya satu percobaan, tetapi jangan juga sepuluh. Untuk tim dua atau tiga orang, satu sampai dua percobaan aktif biasanya sudah penuh. Pembagian yang sering dipakai sebagai titik awal diskusi adalah: sebagian besar sumber daya untuk bisnis inti, sebagian kecil untuk perluasan dekat, dan porsi paling kecil untuk taruhan jauh. Angkanya bukan hukum. Tentukan sesuai kondisi kas dan tingkat kerapuhan intimu.

Pendekatan lain yang dikaitkan dengan Nassim Nicholas Taleb adalah **barbell**: jaga bagian besar tetap sangat aman, dan taruh porsi kecil di hal dengan kemungkinan hasil besar. Bagi kamu, itu bisa berarti pabrik dibuat setangguh mungkin, sementara eksperimen AI kecil, murah, dan boleh gagal.

## 9.10 Contoh Penuh: Studio Kanvas dan AI

Pertanyaan keputusan Studio Kanvas (fiktif): "Dalam 18 bulan, seberapa jauh kita mengalihkan kapasitas dari proyek software ke produk dan media berbasis AI?"

Dua ketidakpastian utama:

1. Apakah kemampuan AI yang murah dan umum membuat klien mengerjakan sendiri pekerjaan yang dulu mereka bayar.
2. Apakah klien usaha kecil mau membayar langganan, bukan hanya proyek sekali.

| | Klien mau berlangganan | Klien hanya mau proyek |
|---|---|---|
| Pekerjaan dasar tetap dibayar | 1. Tambah Perlahan | 2. Bengkel Sibuk |
| Pekerjaan dasar dikerjakan sendiri | 3. Pindah Kelas | 4. Margin Terjepit |

Langkah tanpa penyesalan (baik di keempatnya): mendokumentasikan pekerjaan yang berulang, memahami satu jenis industri klien secara mendalam, dan memisahkan catatan jam per lini.

Opsi: uji asisten AI dengan kartu taruhan di 9.9, dan satu kanal konten kecil yang ditujukan ke industri yang sama.

Taruhan besar yang ditunda: merekrut dua orang khusus untuk produk AI, atau menghentikan proyek software.

Tanda peringatan: berapa prospek yang membatalkan karena "kami pakai AI sendiri", dan berapa klien yang menanyakan layanan bulanan tanpa ditawari.

Perhatikan bahwa di skenario 4, yang paling menyakitkan, rencana harus menyebut tindakan konkret: berapa bulan kas bertahan, biaya apa yang dipotong pertama, dan kapan keputusan itu diambil. Menulisnya saat tenang jauh lebih mudah daripada saat kas menipis. Bab 8 membahas sumber pertahanan di era AI, yang menentukan seberapa dalam skenario 4 akan menyakitkan.

## 9.11 Bias yang Sering Mengganggu

- **Anchoring.** Angka pertama yang disebut menjadi patokan semua skenario. Penangkal: minta tiap orang menulis perkiraan sebelum diskusi.
- **Overconfidence.** Rentang perkiraan terlalu sempit. Penangkal: tanyakan "apa yang harus terjadi agar hasilnya dua kali lipat atau setengahnya".
- **Confirmation bias.** Hanya mencari bukti yang mendukung skenario favorit. Penangkal: tugaskan satu orang mencari bukti lawan.
- **Sunk cost.** Melanjutkan karena sudah keluar banyak. Penangkal: kriteria berhenti tertulis.
- **Status quo bias.** "Pertahankan" terasa tanpa risiko. Payoff table di 9.7 menunjukkan bahwa Z juga bisa rugi.

## 9.12 Uji Tekanan: Berapa Lama Usaha Bertahan

Skenario memberi cerita. **Uji tekanan** (stress test) menerjemahkan cerita terburuk menjadi angka kas, lalu bertanya berapa bulan usaha sanggup bertahan. Angka berikut ilustrasi terpisah.

Ambil dunia D untuk lini grosir. Volume turun 25% dari 900 menjadi 675 lusin, biaya variabel naik menjadi Rp 48.000, harga tetap Rp 60.000. Andaikan biaya tetap bulanan yang harus ditutup lini ini Rp 12.000.000 dan kas yang tersedia Rp 30.000.000.

```
CM per lusin      = 60.000 - 48.000 = 12.000
Total CM          = 675 x 12.000    = 8.100.000
Hasil per bulan   = 8.100.000 - 12.000.000 = -3.900.000
Lama bertahan     = 30.000.000 / 3.900.000, sekitar 7,7 bulan
```

Tujuh setengah bulan terdengar longgar, sampai kamu ingat bahwa piutang bisa melambat dan pemasok bisa meminta bayar tunai pada saat yang sama. Kas yang benar-benar bisa dipakai mungkin jauh lebih kecil.

Harga berapa yang membuat lini ini impas di dunia D?

```
CM yang dibutuhkan = 12.000.000 / 675, sekitar 17.800 per lusin
Harga impas        = 48.000 + 17.800, sekitar Rp 65.800 per lusin
```

Sekarang ada percakapan yang konkret: apakah pelanggan grosir mau menerima kenaikan sekitar 10%? Kalau tidak, biaya tetap apa yang bisa diturunkan? Keputusan apa yang diambil di bulan kedua, dan apa di bulan keempat?

Lakukan hal yang sama untuk software company. Misalkan kas Studio Kanvas Rp 45.000.000, biaya tetap Rp 18.000.000 per bulan, dan di dunia terburuk kontribusi proyek hanya Rp 9.000.000 per bulan. Kekurangannya Rp 9.000.000, sehingga kas habis dalam 5 bulan. Angka ini sering disebut **runway**. Kalau mencari klien baru butuh tiga bulan, tindakan harus mulai paling lambat ketika runway tinggal empat atau lima bulan, bukan ketika tinggal satu.

### Rencana bertingkat

Tulis pemicu dan tindakan sebelum dibutuhkan.

| Tingkat | Pemicu (ilustrasi terpisah) | Tindakan |
|---|---|---|
| Waspada | Margin turun dua bulan berturut | Hitung ulang biaya per produk, hubungi pemasok cadangan |
| Siaga | Kas di bawah enam bulan biaya tetap | Tunda pembelian alat, perketat uang muka dan tagihan |
| Darurat | Kas di bawah tiga bulan biaya tetap | Hentikan lini yang rugi, negosiasi cicilan, rapat keluarga |

Sesuaikan ambang dengan usahamu. Yang penting, keputusan sulit sudah disepakati saat kepala masih dingin.

## 9.13 Berapa Nilai Sebuah Informasi

Sebelum mengeluarkan uang untuk riset atau uji, tanyakan batas atas nilainya. Pakai contoh peralatan di 9.7. Kalau ada orang yang bisa memberi tahu dengan pasti dan gratis apakah permintaan tinggi atau rendah, kamu membeli hanya saat tinggi:

```
Dengan informasi sempurna = 0,4 x 50 + 0,6 x 0 = 20 juta
Tanpa informasi           = 5 juta
Nilai informasi sempurna  = 15 juta
```

Artinya, untuk keputusan ini tidak masuk akal membayar lebih dari Rp 15 juta untuk informasi apa pun, termasuk yang sempurna. Informasi nyata tidak sempurna dan perlu waktu, sehingga nilainya lebih kecil lagi. Ukuran ini berguna untuk menolak riset yang mahal dan juga untuk membenarkan riset murah yang selama ini ditunda, seperti mewawancarai sepuluh pengurus acara.

Pertanyaan pendampingnya: **apakah ada hasil riset yang akan mengubah keputusanku?** Kalau apa pun hasilnya kamu tetap akan membeli, riset itu hanya penundaan yang terlihat rajin.

## 9.14 Ketika Ketidakpastiannya Ada pada Orang

Di usaha keluarga, ketidakpastian terbesar sering bukan pasar. Bagaimana kalau pemilik sakit, satu karyawan kunci pindah, atau anggota keluarga berbeda pendapat soal arah? Hal-hal ini tidak enak dibicarakan, sehingga justru jarang direncanakan.

Perlakukan seperti kejutan di skenario. Untuk tiap orang kunci, jawab empat pertanyaan.

1. Pekerjaan apa yang berhenti kalau ia tidak ada dua minggu?
2. Pengetahuan atau akses apa yang hanya ia miliki: resep, kontak pemasok, rekening, kata sandi?
3. Siapa pengganti sementara, dan sudah pernah berlatih atau belum?
4. Langkah termurah apa yang mengurangi ketergantungan bulan ini?

Berlaku juga untuk software company berisi dua atau tiga orang. Akses server, akun klien, dan cara merilis perlu tercatat dan bisa dipakai oleh lebih dari satu orang, dengan penyimpanan yang aman.

Saat membicarakannya dengan orang tua, mulai dari melindungi keluarga dan pelanggan, bukan dari kemungkinan buruk yang menimpa beliau. Urusan kepemilikan dan warisan punya sisi hukum yang perlu dicek aturan terbarunya dan dibicarakan dengan profesional. Bisnis keluarga dibahas lebih jauh di FAM1.

## 9.15 Menyambungkan Skenario dengan Alat Bab Sebelumnya

Skenario paling berguna ketika dipakai untuk menguji ulang kesimpulan yang sudah kamu buat di bab-bab sebelumnya. Kesimpulan itu biasanya dibuat dengan gambaran hari ini.

| Alat | Pertanyaan tambahan di tiap skenario |
|---|---|
| Lima kekuatan (bab 2) | Kekuatan mana yang menguat? Apakah pemasok atau pembeli mendapat daya tawar lebih besar? |
| VRIO (bab 3) | Apakah sumber daya yang sekarang bernilai masih bernilai? |
| Strategi generik (bab 4) | Apakah pembeli masih mau membayar perbedaan yang kamu tawarkan? |
| Model bisnis (bab 5) | Komponen biaya atau pendapatan mana yang paling rentan? |
| Persaingan (bab 6) | Apa yang kemungkinan dilakukan pesaing kalau ia mengalami dunia yang sama? |

Contoh penerapan pada warna khusus (fiktif). Di dunia A, kekuatan utama Pelita Jaya adalah kemampuan mengulang warna dengan tepat, dan pembeli mau membayarnya. Di dunia C, pembeli tetap menghargai mutu tetapi memesan lebih sedikit, sehingga biaya tetap khusus harus dijaga kecil. Di dunia D, sebagian bahan pewarna mungkin juga sulit didapat, sehingga jumlah pilihan warna perlu dipangkas. Jadi "dalami warna khusus" tetap menjadi pilihan, tetapi bentuk pelaksanaannya berbeda: di A menambah kapasitas bertahap, di C dan D menawarkan daftar warna terbatas.

Pertanyaan tentang pesaing sering terlewat. Kalau harga bahan naik, pesaing juga kena. Sebagian mungkin menurunkan mutu agar harga tetap, sebagian menaikkan harga, sebagian berhenti. Masing-masing membuka peluang dan ancaman yang berbeda. Produsen dengan catatan mutu yang rapi bisa menjadi tempat pindah bagi pelanggan yang kecewa, asal masih punya kapasitas.

### Menyimpan hasil dalam satu halaman

Hasil kerja skenario yang dipakai biasanya pendek. Cukup satu halaman berisi: pertanyaan keputusan, dua sumbu, empat nama skenario dengan satu kalimat masing-masing, langkah tanpa penyesalan, opsi yang sedang dibeli, taruhan besar yang ditunda beserta syarat membukanya, tanda peringatan dengan ambang dan pemilik, serta tanggal tinjau berikutnya.

Tinjau halaman itu setiap kuartal. Susun ulang skenario dari awal kalau salah satu sumbu sudah terjawab, muncul ketidakpastian baru yang lebih besar, atau keputusan utamanya sudah diambil. Untuk bisnis yang dekat dengan AI, jangan kaget kalau halaman itu perlu diganti lebih sering daripada milik pabrik.

Ukuran keberhasilan latihan ini bukan apakah salah satu cerita terbukti benar. Ukurannya adalah apakah kamu mengambil keputusan yang berbeda, atau mengambil keputusan yang sama dengan alasan yang lebih jelas, dan apakah kamu lebih cepat sadar saat keadaan berubah.

### Contoh ringkasan satu halaman (fiktif)

| Bagian | Isi |
|---|---|
| Keputusan | Arah Pelita Jaya dua tahun ke depan |
| Sumbu | Pasokan bahan; permintaan lilin hias |
| Tanpa penyesalan | Kartu resep, biaya per batch, daftar pemasok |
| Opsi aktif | Uji warna khusus tiga bulan |
| Ditunda | Peralatan besar, dibuka bila uji mencapai ambang |
| Tanda utama | Harga parafin, waktu tunggu, pesanan acara |
| Tinjau | Akhir tiap kuartal |

## Studi Kasus: Pasokan yang Tiba-tiba Mahal (fiktif)

Pada suatu bulan, pemasok utama Pelita Jaya mengabarkan bahwa harga parafin naik dan pengiriman hanya bisa separuh dari pesanan biasa selama waktu yang belum jelas. Semua cerita ini fiktif dan angkanya ilustrasi terpisah.

Keadaan: stok bahan cukup untuk 3 minggu. Penjualan grosir Rp 54 juta per bulan dengan 900 lusin, biaya variabel Rp 42.000 per lusin dan harga Rp 60.000 (data ilustrasi bab 5). Kalau bahan naik sehingga biaya variabel menjadi Rp 48.000, CM per lusin turun dari Rp 18.000 ke Rp 12.000, dan total CM turun dari Rp 16,2 juta ke Rp 10,8 juta pada volume yang sama.

Dina mengusulkan membeli stok parafin untuk enam bulan sekarang juga, dengan utang bank. Pak Hasan ingin menunggu. Pemasok lain menawarkan bahan dengan mutu yang belum diketahui.

Tiga kemungkinan disusun: (1) lonjakan sementara dan pulih dalam dua bulan, (2) harga tinggi bertahan setahun, (3) pasokan terputus berulang.

Pertanyaan diskusi:

1. Apa yang menjadi langkah tanpa penyesalan, apa yang menjadi opsi, dan apa taruhan besar di sini?
2. Apa risiko membeli stok enam bulan bila ternyata lonjakan hanya sementara? Perhatikan kas dan modal kerja.
3. Bagaimana cara menguji pemasok baru tanpa mempertaruhkan seluruh pesanan?
4. Tanda apa yang akan kamu pantau, dan kapan keputusan ditinjau ulang?
5. Kepada pelanggan grosir, apa yang akan kamu sampaikan?

Petunjuk, bukan jawaban tunggal: membeli sebagian (misalnya kebutuhan dua bulan), menguji pemasok baru dengan batch kecil dan uji bakar, serta menyiapkan komunikasi harga memberi lebih banyak ruang daripada memilih "semua sekarang" atau "tunggu saja".

## Kesalahan Umum

1. **Membuat tiga skenario tinggi, sedang, rendah.** Itu variasi satu angka, bukan dunia yang berbeda.
2. **Memilih sumbu yang sudah pasti.** Hal yang hampir pasti masuk ke semua cerita.
3. **Terlalu banyak skenario.** Lebih dari empat membuat orang berhenti memakainya.
4. **Skenario tanpa keputusan.** Cerita selesai, tidak ada yang berubah besok.
5. **Menganggap peluang karangan sebagai fakta.** Selalu uji pada peluang lain.
6. **Uji tanpa ambang.** Setelah selesai, hasil apa pun bisa ditafsirkan sebagai "lumayan".
7. **Menyebut semua penundaan sebagai opsi.** Opsi punya biaya, syarat pakai, dan sering tanggal kedaluwarsa.
8. **Melupakan orang.** Kesehatan dan ketersediaan orang kunci sering merupakan ketidakpastian terbesar di usaha keluarga.

## Rangkuman

- Masa depan yang tidak pasti tidak diatasi dengan ramalan yang lebih teliti, melainkan dengan keputusan yang tahan banting dan cara belajar yang cepat.
- Risiko bisa diperkirakan peluangnya, ketidakpastian tidak. Tingkat ketidakpastian menentukan alat.
- Skenario disusun dari dua ketidakpastian yang berdampak besar dan relatif tidak saling bergantung.
- Uji pilihan dengan nilai harapan, maximin, dan regret. Cari titik peluang di mana pilihan berbalik.
- Real option memberi nilai pada kemampuan menunda, bertahap, memperluas, atau berhenti. Menunggu juga punya biaya.
- Taruhan kecil punya batas uang dan jam, ambang lanjut, ambang berhenti, dan tanggal keputusan.
- Tanda peringatan dini menghubungkan skenario dengan rapat rutin.

## Glosarium

| Istilah | Arti |
|---|---|
| Risk | Keadaan yang peluangnya bisa diperkirakan |
| Uncertainty | Keadaan yang peluangnya tidak diketahui |
| Scenario | Cerita koheren tentang satu kemungkinan masa depan |
| Predetermined element | Faktor yang hampir pasti terjadi |
| Wild card | Kejadian berdampak besar di luar sumbu skenario |
| Signpost | Tanda yang bisa diamati bahwa suatu skenario menguat |
| Payoff table | Tabel hasil tiap pilihan di tiap skenario |
| Maximin | Memilih hasil terburuk yang paling baik |
| Regret | Selisih dengan pilihan terbaik di skenario yang terjadi |
| Real option | Hak bertindak atas investasi nyata setelah informasi baru |
| Affordable loss | Batas kerugian yang sanggup ditanggung |
| Kill criteria | Syarat berhenti yang ditetapkan sebelum mulai |
| Pre-mortem | Membayangkan kegagalan sebelum memulai |

## Soal Latihan

### Bagian A: Konsep

**A1.** Jelaskan perbedaan risiko dan ketidakpastian dengan satu contoh dari usahamu masing-masing.

**A2.** Mengapa "optimis, sedang, pesimis" bukan scenario planning yang baik?

**A3.** Sebutkan syarat dua sumbu skenario yang baik.

**A4.** Apa bedanya langkah tanpa penyesalan, opsi, dan taruhan besar?

**A5.** Mengapa kriteria berhenti sebaiknya ditulis sebelum percobaan dimulai?

### Bagian B: Hitungan dan Penerapan

Semua angka ilustrasi terpisah, dalam juta rupiah.

**B1.** Payoff dua pilihan di empat skenario: P = (80, 20, 0, -40), Q = (45, 30, 20, 5). (a) Hitung nilai harapan dengan peluang sama rata. (b) Tentukan pilihan maximin. (c) Susun tabel regret dan tentukan pilihan minimax regret.

**B2.** Pada B1, misalkan peluang skenario pertama p dan tiga lainnya dibagi rata. Pada p berapa nilai harapan P dan Q sama?

**B3.** Studio Kanvas bisa membangun produk penuh sekarang (NPV +90 kalau diterima, -30 kalau ditolak) atau membuat prototipe seharga 10 (setelah itu, bila diterima, membangun dengan NPV +75; bila ditolak, berhenti). Peluang diterima 30%. Hitung kedua nilai, nilai opsi, dan peluang di mana keduanya sama.

**B4.** Pada B3, uji prototipe ternyata tidak sempurna. Sebutkan dua hal yang akan kamu lakukan agar sinyalnya lebih bisa dipercaya.

### Bagian C: Kasus

**C1.** Seorang klien besar menyumbang 45% pendapatan Studio Kanvas (fiktif) dan menawarkan kontrak eksklusif setahun dengan syarat tim tidak menerima klien sejenis. Susun dua ketidakpastian utama, empat skenario, satu langkah tanpa penyesalan, satu opsi, dan satu tanda peringatan.

**C2.** Pak Hasan (fiktif) berkata, "Skenario itu cuma ngarang. Saya dua puluh tahun jualan lilin, tahu sendiri." Bagaimana kamu menanggapinya tanpa meremehkan pengalamannya, dan bagaimana pengalaman itu bisa dipakai di proses skenario?

## Tugas Lapangan: Skenario untuk Dua Usaha

1. Tulis pertanyaan keputusan dan horizon untuk pabrik lilin. Ajak ayahmu atau satu karyawan mengisi daftar faktor, masing-masing menilai dampak dan ketidakpastian sebelum berdiskusi.
2. Pilih dua sumbu, tulis empat cerita (masing-masing 80-150 kata).
3. Susun tiga pilihan dan payoff table dengan asumsi tertulis di tiap sel. Kisaran kasar boleh, asal ditandai sebagai perkiraan.
4. Daftar langkah tanpa penyesalan. Pilih maksimal dua untuk bulan ini.
5. Buat satu kartu taruhan untuk software company atau media/AI-mu, dengan batas uang dan jam.
6. Tentukan tiga tanda peringatan, pemiliknya, dan jadwal periksa.

Bawa hasilnya ke bab 10 sebagai bahan tujuan dan alokasi.

## Bacaan Lanjutan

- Peter Schwartz, *The Art of the Long View*
- Kees van der Heijden, *Scenarios: The Art of Strategic Conversation*
- Avinash K. Dixit dan Robert S. Pindyck, *Investment under Uncertainty* (teknis)
- Nassim Nicholas Taleb, *Antifragile*
- Annie Duke, *Thinking in Bets*
- Hugh Courtney, Jane Kirkland, dan Patrick Viguerie, "Strategy Under Uncertainty", Harvard Business Review, 1997
