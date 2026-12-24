# Bab 1. Agile Secara Wajar

> TEC3 Kepemimpinan Engineering dan Delivery, bab 1. TEC1 membahas apa yang layak dibangun, TEC2 membahas bagaimana rancangannya dibuat agar bisa dipakai. Mata kuliah ini membahas bagaimana tim kecil mengirimnya, tepat mutu, tanpa kelelahan. Bab ini tentang cara kerja: Scrum, Kanban, dan penyesuaiannya. Estimasi dibahas di bab 2, technical debt di bab 4, rilis dan insiden di bab 5, dan ukuran delivery secara lengkap di bab 8. Studio Kanvas, produk Kanvas Pesanan, Pabrik Lilin Pelita Jaya, dan semua tokoh fiktif. Semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan masalah apa yang ingin dipecahkan oleh cara kerja agile, dan kapan ia tidak banyak membantu.
2. Menggambar alur kerja timmu dari permintaan sampai dipakai, termasuk tempat pekerjaan menunggu.
3. Menjelaskan unsur pokok Scrum dan tujuan masing-masing.
4. Menerapkan papan Kanban dengan batas pekerjaan berjalan (WIP) dan aturan yang tertulis.
5. Memilih atau menggabungkan keduanya sesuai jenis pekerjaan tim kecil.
6. Menyusun Definition of Done yang menjaga mutu.
7. Menata pekerjaan mendadak agar tidak memakan seluruh rencana.

## Cara Belajar Bab Ini

Siapkan sekitar sembilan jam: empat jam membaca dan mengulang contoh hitungan, dua jam soal, tiga jam tugas lapangan. Sebelum membaca, tuliskan semua pekerjaan yang sedang "dikerjakan" hari ini, oleh siapa pun di timmu, termasuk yang setengah jalan dan yang menunggu balasan orang. Simpan daftar itu. Di akhir bab kamu akan melihatnya dengan mata berbeda.

Kalau kamu terbiasa mendelegasikan, baca bab ini dari sisi orang yang menyerahkan pekerjaan. Banyak kemacetan tim kecil bukan karena orang lambat mengerjakan, melainkan karena permintaan tidak jelas, keputusan ditunggu, dan hasil tidak pernah diperiksa.

## 1.1 Apa yang Sebenarnya Dikejar

Membangun software berbeda dari mencetak lilin. Lilin yang sama dicetak ribuan kali; resepnya diketahui, dan penyimpangannya terlihat di meja kerja. Fitur software biasanya dibuat sekali, dan banyak hal baru diketahui setelah orang mencobanya: ternyata kasirnya memakai ponsel lama, ternyata "lunas" punya dua arti, ternyata sinyal di bengkel putus setiap sore.

Karena itu, cara kerja software perlu dibuat untuk **belajar sambil berjalan**. Itulah inti agile. Pada 2001 sekelompok praktisi menulis Manifesto for Agile Software Development. Isinya pendek: mereka menilai tinggi orang dan interaksi, software yang berjalan, kerja sama dengan pelanggan, dan kesiapan menanggapi perubahan, tanpa menganggap proses, dokumen, kontrak, dan rencana tidak berguna. Kalimat terakhir itu sering dilupakan. Agile tidak berarti tanpa rencana dan tanpa dokumen.

### Umpan balik yang pendek

Bayangkan dua cara membangun fitur "status pesanan".

- Cara panjang: Raka menulis spesifikasi lengkap, Bayu mengerjakan sebelas minggu, lalu Dina melihatnya pertama kali di minggu kedua belas.
- Cara pendek: Bayu dan Sinta menunjukkan tiga status kepada Dina di minggu pertama memakai data contoh, mendengar bahwa "sudah dikirim tapi belum dibayar" harus terlihat, lalu memperbaikinya di minggu kedua.

Kedua cara mungkin memakan jam kerja yang mirip. Bedanya ada pada biaya salah. Kalau asumsi keliru ditemukan di minggu pertama, yang dibuang dua atau tiga hari. Kalau ditemukan di minggu kedua belas, yang dibongkar bisa berminggu-minggu, termasuk bagian lain yang sudah menumpang di atasnya.

Jadi ukuran pertama sebuah cara kerja bukan banyaknya ritual, melainkan pertanyaan ini: **berapa lama dari sebuah keputusan sampai kita tahu apakah keputusan itu benar?**

### Kapan agile tidak banyak membantu

Ada pekerjaan yang hasilnya sudah pasti, atau yang salahnya sulit ditarik kembali:

- Memindahkan data pelanggan dari buku besar ke aplikasi. Ini perlu langkah tertulis, pemeriksaan jumlah, dan salinan cadangan, bukan eksperimen.
- Pekerjaan dengan aturan luar yang tetap, misalnya format dokumen yang diwajibkan suatu pihak (cek ketentuan terbaru). Persyaratannya harus dikumpulkan dan diperiksa di awal.
- Perubahan yang menghapus atau mengubah data dalam jumlah besar. Langkah kecil tetap berguna, tetapi pengamanannya harus disiapkan dulu.

Agile juga tidak memperbaiki masalah yang letaknya di tempat lain. Kalau Pak Hasan tidak punya waktu mencoba apa pun, umpan balik tidak akan muncul hanya karena tim memanggil periodenya "sprint". Kalau tiga orang dijanjikan mengerjakan lima proyek sekaligus, tidak ada metode yang membuatnya muat.

### Tanda agile tinggal nama

- Ada rapat harian, tetapi tidak ada satu pun yang berubah karenanya.
- Sprint selalu berakhir dengan pekerjaan "hampir selesai".
- Pengguna tidak pernah melihat hasil sebelum semuanya dianggap jadi.
- Rencana berubah setiap hari, lalu disebut "lincah".

## 1.2 Alur Kerja Tim Kecil

Sebelum memilih metode, lihat dulu perjalanan sebuah permintaan. Untuk Studio Kanvas, urutannya kira-kira:

```
Permintaan -> Dipahami -> Siap dikerjakan -> Dikerjakan -> Diperiksa -> Dicoba pengguna -> Dirilis -> Dipakai
```

Setiap panah bisa menjadi tempat menunggu. Pesan Dina belum dibaca. Raka belum memutuskan apakah diskon ikut masuk. Kode sudah jadi tetapi Sinta belum sempat mencobanya. Rilis ditunda karena Jumat sore.

### Waktu kerja dan waktu tunggu

Dua angka perlu dibedakan:

- **Lead time**: dari permintaan diterima sampai bisa dipakai.
- **Waktu sentuh** (touch time): jam yang benar-benar dipakai untuk mengerjakannya.

Perbandingannya disebut **efisiensi alur**:

```
Efisiensi alur = waktu sentuh / lead time
```

Contoh. Fitur "ekspor daftar pesanan" diminta Dina dan bisa ia pakai 15 hari kerja kemudian. Kalau dijumlahkan, Bayu dan Sinta hanya menyentuhnya 2,5 hari.

```
Efisiensi alur = 2,5 / 15 = 16,7%
Waktu menunggu = 15 - 2,5 = 12,5 hari
```

Andai Bayu dipaksa mengetik dua kali lebih cepat, lead time paling banyak turun sekitar 1 hari. Andai menunggu keputusan dipotong dari 5 hari menjadi 1 hari, lead time turun 4 hari tanpa tambahan tenaga. Ini sebabnya pemimpin tim yang baik lebih sering bertanya "apa yang sedang menunggu?" daripada "siapa yang sedang santai?".

Angka 16,7% bukan nilai buruk yang harus dikejar ke 100%. Sebagian menunggu itu wajar, misalnya menunggu pengguna mencoba. Gunanya menunjukkan di mana lead time sebenarnya habis.

### Memetakan satu permintaan yang sudah lewat

Cara paling cepat memahami alurmu bukan menggambar proses ideal, melainkan menelusuri satu permintaan yang baru selesai. Buka pesan, catatan, dan riwayat kode, lalu isi tanggalnya. Untuk fitur ekspor tadi (ilustrasi):

| Tahap | Lama (hari kerja) | Disentuh (hari) | Yang terjadi |
|---|---|---|---|
| Menunggu dibaca dan dipahami | 3 | 0,25 | Raka sedang di klien lain |
| Menunggu keputusan isi kolom | 5 | 0,25 | Dina ditanya lewat pesan, dijawab bertahap |
| Dikerjakan | 2 | 1,5 | Bayu sempat diselingi dukungan |
| Menunggu diperiksa | 3 | 0,25 | Sinta sedang menyelesaikan rancangan |
| Perbaikan dan rilis | 2 | 0,25 | Menunggu hari yang dianggap aman untuk rilis |
| Total | 15 | 2,5 | |

Tabel ini langsung menunjukkan tiga tindakan yang murah: satu waktu tetap untuk membaca permintaan baru, satu pertemuan singkat dengan Dina untuk memutuskan semua pertanyaan sekaligus, dan aturan bahwa pekerjaan yang menunggu diperiksa didahulukan sebelum memulai yang baru. Tidak satu pun membutuhkan alat baru.

Lakukan penelusuran pada tiga sampai lima permintaan sebelum menyimpulkan. Satu kasus bisa kebetulan. Kalau tanggalnya tidak bisa direkonstruksi, itu sendiri temuan: mulai catat hari ini.

### Kesibukan penuh memperlambat

Godaan pemimpin adalah memastikan semua orang terisi 100%. Di sistem yang pekerjaannya datang tidak teratur, hal itu membuat antrean memanjang. Jalan raya yang terisi penuh tidak bergerak. Kalau Bayu terisi penuh sepanjang minggu, pertanyaan kecil dari Sinta akan menunggu sampai minggu depan, dan bug mendadak akan merobohkan rencana. Sediakan ruang kosong dengan sengaja, lalu isi dengan pekerjaan yang boleh tertunda, seperti merapikan kode atau menulis catatan.

### Pekerjaan setengah jadi adalah persediaan

Kalau kamu sudah belajar OPS1 atau OPS3, kamu mengenal biaya persediaan barang setengah jadi. Software punya hal yang sama, hanya tidak terlihat di gudang. Kode yang ditulis tetapi belum dirilis, rancangan yang menunggu persetujuan, dan cabang kode yang sudah dua minggu terpisah adalah modal yang tertanam tanpa hasil. Ia juga membusuk: makin lama terpisah, makin sulit digabung.

## 1.3 Scrum: Kerangkanya

Scrum adalah kerangka kerja yang dijelaskan secara resmi dalam Scrum Guide oleh Ken Schwaber dan Jeff Sutherland (cek versi terbaru). Intinya: kerja dibagi ke periode tetap yang disebut **sprint**, paling lama satu bulan, sering satu atau dua minggu. Di setiap sprint tim menghasilkan tambahan produk yang bisa diperiksa.

### Tiga akuntabilitas

Scrum Guide menyebut tiga akuntabilitas, bukan jabatan:

- **Product Owner**: bertanggung jawab atas nilai produk dan urutan daftar pekerjaan.
- **Scrum Master**: bertanggung jawab agar Scrum dipahami dan hambatan diangkat.
- **Developers**: semua orang yang mengerjakan tambahan produk, termasuk yang merancang dan menguji.

Di Studio Kanvas, Raka menjadi Product Owner. Sinta dan Bayu menjadi Developers. Peran Scrum Master dipegang bergiliran atau oleh salah satu dari mereka. Merangkap diperbolehkan oleh kenyataan, tetapi waspadai satu benturan: kalau Raka juga memimpin perusahaan dan menjadi penjual, ia bisa menambahkan pekerjaan di tengah sprint "karena sudah telanjur janji". Aturan yang melindungi tim harus juga berlaku untuk dia.

### Tiga artefak dan komitmennya

| Artefak | Isi | Komitmen yang menyertai |
|---|---|---|
| Product Backlog | Daftar berurutan semua hal yang mungkin dikerjakan | Product Goal |
| Sprint Backlog | Pekerjaan yang dipilih untuk sprint ini dan rencananya | Sprint Goal |
| Increment | Hasil yang sudah jadi | Definition of Done |

**Sprint Goal** adalah bagian yang paling sering hilang. Ia satu kalimat tentang hasil yang ingin dicapai, misalnya: "Dina bisa melihat pesanan mana yang harus dikirim minggu ini tanpa membuka buku besar." Tanpa kalimat itu, sprint hanyalah tumpukan tiket. Dengan kalimat itu, ketika waktu menipis, tim tahu mana yang boleh dipotong: tombol cetak bisa menyusul, penanda tanggal kirim tidak.

### Lima peristiwa

1. **Sprint**: wadah bagi semua peristiwa lain.
2. **Sprint Planning**: memutuskan mengapa sprint ini berharga, apa yang diambil, dan bagaimana mengerjakannya.
3. **Daily Scrum**: maksimal 15 menit, Developers menyesuaikan rencana menuju Sprint Goal.
4. **Sprint Review**: memperlihatkan hasil kepada pemangku kepentingan dan membahas langkah berikutnya. Ini bukan sekadar demo.
5. **Sprint Retrospective**: membahas cara kerja dan memilih perbaikan.

Scrum Guide memberi batas waktu maksimal untuk sprint satu bulan; untuk sprint lebih pendek, waktunya biasanya lebih singkat. Untuk tim tiga orang dengan sprint dua minggu, angka yang wajar misalnya: planning 60-90 menit, review 30-45 menit, retrospective 30-45 menit, daily 10 menit (ilustrasi, sesuaikan).

### Menghitung kapasitas sprint

Kapasitas bukan jam kerja dikali jumlah orang. Kurangi yang pasti terpakai untuk hal lain. Misalkan untuk sprint dua minggu di Studio Kanvas:

| Orang | Jam tersedia untuk Kanvas Pesanan | Rapat | Dukungan pelanggan | Sisa untuk rencana |
|---|---|---|---|---|
| Raka | 16 | 4 | 2 | 10 |
| Sinta | 40 | 4 | 4 | 32 |
| Bayu | 48 | 4 | 10 | 34 |

```
Total jam tersedia = 16 + 40 + 48 = 104
Total jam rapat dan dukungan = 12 + 16 = 28
Sisa untuk rencana = 104 - 28 = 76
Cadangan gangguan 20% = 15,2
Kapasitas yang direncanakan = 76 - 15,2 = 60,8 jam
```

Dari 104 jam yang "tersedia", yang pantas dijanjikan sekitar 61. Persentase cadangan harus datang dari catatanmu sendiri. Angka 20% di sini hanya titik awal ilustrasi.

### Satu sprint dari awal sampai akhir

Berikut gambaran sprint dua minggu di Studio Kanvas, dengan kapasitas sekitar 61 jam.

**Hari 1, planning.** Raka datang dengan backlog yang sudah diurutkan. Ia menjelaskan masalah teratas: Dina sering tidak tahu pesanan mana yang harus dikirim lebih dulu, dan dua pesanan sempat terlambat (cerita ilustrasi). Sprint Goal disepakati: "Dina bisa melihat pesanan yang harus dikirim minggu ini, diurutkan menurut tanggal." Sinta dan Bayu memilih item dan memecahnya:

| Item | Perkiraan jam | Wajib untuk Sprint Goal |
|---|---|---|
| Kolom tanggal kirim saat mencatat pesanan | 8 | Ya |
| Daftar pesanan diurutkan menurut tanggal kirim | 14 | Ya |
| Penanda pesanan yang lewat tanggal | 8 | Ya |
| Saringan status | 12 | Tidak |
| Pesan kesalahan yang mudah dibaca | 8 | Ya |
| Cetak daftar mingguan | 10 | Tidak |
| Total | 60 | |

Total 60 jam berada di dalam kapasitas 60,8 jam, dan 38 jam di antaranya wajib. Item tidak wajib adalah ruang gerak yang sudah disepakati sejak awal.

**Hari 2 sampai 4.** Item tanggal kirim selesai dan dicoba Sinta. Di daily hari ketiga, Bayu menyebut bahwa pesanan lama tidak punya tanggal kirim. Ini keputusan produk, bukan teknis: Raka memutuskan pesanan lama ditampilkan di kelompok "tanpa tanggal" di bagian atas, agar Dina melengkapinya.

**Hari 6.** Error di aplikasi klien lama memakan 22 jam Bayu, melampaui cadangan gangguan 15,2 jam. Tim tidak berpura-pura rencana masih utuh. Mereka menghapus "cetak daftar mingguan" (10 jam) dari sprint dan memberi tahu Raka hari itu juga.

**Hari 9, review.** Dina diminta mencari pesanan yang harus dikirim besok. Ia menemukannya, tetapi mengira penanda merah berarti belum dibayar. Temuan ini masuk backlog sebagai item baru dengan urutan tinggi.

**Hari 10, retrospective.** Tim memilih satu tindakan: setiap item yang menyentuh data lama harus menyebut perlakuannya di catatan sebelum masuk sprint. Pemiliknya Bayu, diperiksa di planning berikutnya.

Yang membuat sprint ini berhasil bukan selesainya semua item. Saringan status mungkin juga tidak sempat. Yang penting Sprint Goal tercapai, pemotongan diputuskan terbuka, dan satu salah paham ditemukan sebelum menyebar.

### Bila sprint tidak mencapai tujuan

Jangan memperpanjang sprint agar tampak berhasil. Akhiri sesuai jadwal, kembalikan item yang belum selesai ke backlog, dan urutkan ulang; bisa jadi tidak semuanya masih layak dikerjakan. Item setengah jadi tidak dihitung selesai. Di retrospective, tanyakan apakah tujuannya terlalu besar, itemnya terlalu besar, keputusannya terlambat, atau kapasitasnya keliru. Empat jawaban itu butuh obat yang berbeda.

### Kekuatan dan kelemahan Scrum

Kekuatannya: irama yang jelas, tujuan bersama, dan titik periksa yang memaksa hasil diperlihatkan. Kelemahannya pada tim sangat kecil: ritualnya bisa terasa berat, dan pekerjaan yang datang mendadak (bug, permintaan klien) sering merusak isi sprint. Kalau separuh pekerjaan timmu tidak bisa direncanakan seminggu sebelumnya, sprint kaku akan membuatmu merasa gagal setiap dua minggu.

## 1.4 Kanban

Kanban dalam software, seperti yang dipopulerkan David J. Anderson, mengambil gagasan sistem tarik dari manufaktur. Ia tidak mensyaratkan sprint. Praktik pokoknya: **perlihatkan pekerjaan, batasi pekerjaan yang berjalan, kelola aliran, tulis aturannya, dan perbaiki bertahap**.

### Papan yang jujur

Papan paling sederhana:

| Permintaan | Siap (maks 4) | Dikerjakan (maks 2) | Periksa (maks 2) | Selesai |
|---|---|---|---|---|
| ide, permintaan baru | cukup jelas untuk dimulai | sedang dikerjakan | menunggu dicoba orang lain | dipakai pengguna |

Kejujuran papan lebih penting daripada tampilannya. Pekerjaan yang dikerjakan diam-diam, "sebentar saja kok", harus tetap muncul. Kalau tidak, papan menunjukkan tim longgar padahal semua orang penuh.

### Batas WIP

**WIP** (work in progress) adalah jumlah pekerjaan yang sudah dimulai tetapi belum selesai. Batas WIP berarti: kolom yang penuh tidak boleh diisi. Kalau kolom "Periksa" sudah berisi dua, Bayu tidak mengambil tiket baru. Ia membantu memeriksa. Sistem ini disebut **tarik**: pekerjaan diambil ketika ada kapasitas, bukan didorong ketika ada permintaan.

Mengapa membatasi membuat lebih cepat? Ada hubungan yang dikenal sebagai **hukum Little** untuk sistem antrean yang relatif stabil:

```
Rata-rata waktu siklus = rata-rata WIP / rata-rata throughput
```

**Waktu siklus** (cycle time) di sini adalah dari mulai dikerjakan sampai selesai; **throughput** adalah jumlah item selesai per satuan waktu.

Contoh. Studio Kanvas menyelesaikan rata-rata 5 item per minggu. Kalau 15 item sedang berjalan:

```
Waktu siklus = 15 / 5 = 3 minggu
```

Kalau WIP dibatasi 6 dan throughput tetap 5:

```
Waktu siklus = 6 / 5 = 1,2 minggu
```

Jumlah hasil per minggu sama, tetapi setiap item sampai ke pengguna jauh lebih cepat. Pada praktiknya throughput sering naik sedikit karena perpindahan konteks berkurang, tetapi jangan menjanjikannya; hitungan di atas sudah berguna tanpa asumsi itu. Perlu diingat juga, rumus ini berlaku untuk rata-rata dalam keadaan yang cukup stabil, bukan ramalan untuk satu item tertentu.

### Berapa batas yang tepat

Mulai dari angka yang terasa sedikit ketat, misalnya jumlah orang yang mengerjakan atau satu di atasnya. Lalu amati:

- Kalau orang sering menganggur karena batas, periksa dulu apakah ia bisa membantu menyelesaikan item yang ada. Bila benar-benar tidak bisa, longgarkan.
- Kalau batas sering dilanggar "karena mendesak", mendesak itu sudah terlalu biasa. Buat jalur khusus dengan aturan (lihat 1.8).
- Kalau satu kolom selalu penuh, di situ botol lehernya. Menambah pekerjaan di hulu tidak membantu; ini logika yang sama dengan botol leher di OPS1.

### Aturan tertulis

Setiap pindah kolom perlu syarat. Contoh:

- Masuk "Siap": masalah dan kriteria selesai tertulis (lihat TEC1 bab 6).
- Masuk "Periksa": sudah dicoba sendiri di lingkungan uji.
- Masuk "Selesai": sudah dirilis dan peminta diberi tahu.

Aturan tertulis membuat perdebatan berpindah dari orang ke proses. "Ini belum boleh masuk Siap karena kriterianya kosong" jauh lebih mudah diterima daripada "kamu kurang jelas".

### Menangani pekerjaan yang terblokir

Pekerjaan terblokir adalah pekerjaan yang tidak bisa maju karena sesuatu di luar pengerjanya: jawaban pengguna, akses akun, keputusan, atau pihak ketiga. Aturan yang berguna:

- Tandai dengan jelas, tulis apa yang ditunggu, dari siapa, dan sejak kapan.
- Tetap hitung dalam batas WIP. Kalau dikeluarkan, orang akan memulai pekerjaan baru dan tumpukan terblokir tumbuh tanpa terasa.
- Tetapkan pemilik tindak lanjut. "Menunggu klien" tanpa nama biasanya berarti tidak ada yang menagih jawabannya.
- Tetapkan batas waktu. Bila lewat, pilih: putuskan dengan asumsi tertulis yang mudah diubah, kecilkan item, atau kembalikan ke "Permintaan".

Contoh: aturan diskon menunggu Pak Hasan. Bayu tidak perlu berhenti total. Ia bisa membuat diskon sebagai angka yang diisi manual dengan catatan alasan, lalu aturan otomatis dipertimbangkan nanti bila polanya sudah jelas.

### Melihat umur pekerjaan

Untuk item yang masih berjalan, catat sudah berapa hari sejak dimulai. Item berumur delapan hari di tim yang biasanya selesai dalam tiga hari perlu ditanyakan hari ini, bukan di akhir bulan. Ukuran yang lebih lengkap, termasuk sebaran lead time, dibahas di bab 8.

## 1.5 Memilih dan Menyesuaikan

Kamu tidak harus memilih satu untuk selamanya.

| Keadaan | Cenderung cocok |
|---|---|
| Ada tujuan produk yang bisa dipecah per dua minggu, gangguan sedikit | Scrum |
| Banyak permintaan mendadak, dukungan, pekerjaan klien beragam | Kanban |
| Keduanya sekaligus | Irama mingguan atau dua mingguan untuk tujuan, papan Kanban dengan batas WIP untuk aliran |
| Proyek satu kali dengan tahap pasti, misalnya pemindahan data | Rencana bertahap dengan daftar periksa, tetap dengan titik periksa |

Gabungan Scrum dan Kanban sering disebut Scrumban. Untuk Studio Kanvas, pilihan yang masuk akal: siklus dua minggu dengan satu Sprint Goal, papan dengan batas WIP, dan jalur khusus untuk dukungan.

### Apa yang boleh diubah, apa yang jangan

Boleh disesuaikan: lama siklus, jumlah dan bentuk rapat, alat papan, cara estimasi, siapa memfasilitasi.

Pertahankan:

- Tujuan yang bisa diucapkan dalam satu kalimat.
- Daftar pekerjaan yang punya satu pemilik urutan.
- Hasil yang diperlihatkan kepada orang di luar pembuatnya secara berkala.
- Definisi selesai yang tidak dilonggarkan diam-diam saat terburu-buru.
- Waktu untuk memperbaiki cara kerja.

Kalau kamu mengubah Scrum sampai hal-hal itu hilang, jangan menyebutnya Scrum, dan yang lebih penting, jangan berharap manfaatnya.

### Mengubah cara kerja sebagai percobaan

Jangan merombak semuanya sekaligus. Tulis satu perubahan, dugaan hasilnya, ukuran yang dilihat, dan kapan dinilai. Misalnya: "Batas WIP kolom Dikerjakan menjadi 2 selama empat minggu. Dugaan: waktu siklus rata-rata turun dari sekitar 9 hari. Dinilai 4 minggu lagi." Kalau tidak membantu, batalkan tanpa malu.

### Bila timmu bukan tim software

Cara yang sama berlaku di bengkel. Pelita Jaya bisa memakai papan tulis dengan kolom pesanan masuk, bahan siap, dicetak, dikemas, terkirim. Batas pada kolom "dicetak, menunggu dikemas" mencegah tumpukan yang memenuhi meja sementara pesanan yang mendesak belum disentuh. Tetapi ada bedanya: waktu proses lilin ditentukan fisika, misalnya pendinginan, sehingga batasnya mengikuti kapasitas cetakan dan tempat (lihat OPS1), bukan jumlah orang.

Jangan membawa istilah sprint ke lantai produksi hanya karena kamu mengenalnya. Yang berguna untuk ayahmu mungkin cukup dua hal: papan yang memperlihatkan pesanan mana yang mendesak, dan percakapan sepuluh menit di pagi hari. C09 dan OPS4 bab 9 mengingatkan bahwa perubahan cara kerja perlu diajak bicara, bukan diumumkan.

### Kesepakatan kerja satu halaman

Tim kecil jarang membutuhkan buku panduan, tetapi sangat terbantu oleh satu halaman yang disepakati. Contoh untuk Studio Kanvas (ilustrasi):

```
Siklus       : dua minggu, mulai Senin, satu Sprint Goal
Urutan       : Raka pemilik backlog; permintaan lewat satu formulir
Batas WIP    : Dikerjakan 2, Periksa 2
Daily        : 10 menit, mulai dari kolom paling kanan
Darurat      : pengguna tidak bisa mencatat pesanan, atau data berisiko
Jaga         : bergiliran Bayu dan Sinta, ganti tiap Senin
Review       : hari Jumat minggu kedua, bersama Dina
Retro        : satu tindakan, ada pemilik dan tanggal
Ditinjau     : halaman ini dibaca ulang tiap dua bulan
```

Nilainya ada pada percakapan saat menulisnya. Di situ muncul perbedaan yang selama ini diam: Raka menganggap pesan malam hari wajar, Bayu menganggapnya harus dijawab saat itu juga, Sinta tidak tahu bahwa ia boleh menolak menerima tiket yang kriterianya kosong. Lebih baik perbedaan itu dibahas sekali daripada muncul sebagai kekesalan setiap minggu.

Anggota baru, termasuk pekerja lepas, diberi halaman ini di hari pertama. Kalau aturan sering dilanggar oleh semua orang, ubah aturannya atau bahas mengapa ia sulit dipatuhi. Halaman yang tidak sesuai kenyataan lebih buruk daripada tidak ada, karena orang belajar bahwa kesepakatan boleh diabaikan.

## 1.6 Ritual yang Murah

Rapat punya biaya. Hitung saja.

```
Biaya rapat = jumlah orang x jam x nilai per jam
```

Dengan nilai Rp150.000 per jam (angka biaya kesempatan ilustrasi yang juga dipakai di TEC1), rapat harian 15 menit untuk tiga orang selama 10 hari kerja:

```
Jam = 3 x 0,25 x 10 = 7,5 jam
Biaya = 7,5 x 150.000 = Rp1.125.000 per sprint
```

Kalau dipangkas menjadi 10 menit:

```
Jam = 3 x (10/60) x 10 = 5 jam
Biaya = Rp750.000 per sprint
```

Angka itu bukan alasan menghapus rapat. Rapat 10 menit yang mencegah dua hari salah arah sangat murah. Angka itu alasan untuk bertanya apa yang dihasilkan rapat.

### Planning

Siapkan sebelum rapat: urutan backlog dan beberapa item teratas sudah cukup jelas. Keluaran: Sprint Goal, daftar item, dan risiko yang diketahui. Kalau planning habis untuk menulis requirement dari nol, persiapannya yang kurang.

### Daily

Mulai dari papan, dari kanan ke kiri: apa yang paling dekat selesai dan apa yang menahannya? Ini lebih berguna daripada giliran "kemarin saya... hari ini saya...", yang mudah menjadi laporan kepada atasan. Hambatan yang butuh pembahasan panjang dibawa ke luar rapat oleh orang yang berkepentingan saja.

Untuk tim yang jam kerjanya berbeda, daily bisa tertulis: tiga baris di satu kanal pesan, dengan aturan siapa yang menanggapi hambatan dan paling lambat kapan.

### Review

Undang pengguna atau pemangku kepentingan. Di Studio Kanvas, itu Dina. Jangan hanya menayangkan layar; minta ia mengerjakan satu tugas, seperti di TEC2 bab 6. Catat apa yang ia lakukan, bukan hanya apa yang ia katakan. Review juga tempat membicarakan urutan berikutnya.

### Retrospective

Pertanyaan sederhana: apa yang membantu, apa yang menghambat, apa satu hal yang akan diubah. Pilih **satu** tindakan, beri nama pemilik dan tanggal. Sepuluh ide tanpa pemilik sama dengan tidak ada. Buka retro berikutnya dengan memeriksa tindakan sebelumnya.

Aturan suasana: yang dibahas adalah sistem dan keputusan, bukan mencari orang bersalah. Kalau Bayu takut mengakui bahwa ia salah memahami requirement, tim kehilangan satu-satunya cara memperbaiki proses penulisan requirement.

## 1.7 Definition of Ready dan Definition of Done

**Definition of Done** (DoD) adalah daftar syarat yang harus dipenuhi sebelum pekerjaan boleh disebut selesai. Berlaku untuk semua item. Berbeda dengan acceptance criteria, yang khusus untuk satu item. Keduanya sudah diperkenalkan di TEC1 bab 6; di sini dilihat dari sisi cara tim menjalankannya.

Contoh DoD awal untuk Studio Kanvas:

- Acceptance criteria terpenuhi dan dicoba oleh orang selain penulisnya.
- Kode ditinjau orang kedua; bila tidak mungkin, penulis meninjau ulang sehari kemudian dengan daftar periksa.
- Uji otomatis untuk perhitungan uang dan stok lulus.
- Dicoba di ponsel kelas bawah dengan koneksi lambat.
- Pesan kesalahan bisa dibaca pengguna awam.
- Tidak ada data pelanggan asli di lingkungan uji.
- Catatan perubahan ditulis, dan peminta diberi tahu.

DoD yang terlalu panjang akan diabaikan. Mulai dari yang paling sering menimbulkan masalah, lalu tambah satu saat ada kejadian yang menunjukkan celah.

**Definition of Ready** adalah kebalikannya di hulu: syarat item boleh mulai dikerjakan. Ini bukan bagian resmi Scrum, hanya kebiasaan yang berguna bila tidak dipakai untuk menolak semua hal yang belum sempurna. Cukup: masalahnya jelas, siapa penggunanya, kriteria selesai, dan keputusan yang masih terbuka sudah disebut.

### Mutu bukan tahap terakhir

Kalau pengujian hanya terjadi di hari terakhir sprint, pekerjaan menumpuk di "Periksa" dan yang dikorbankan adalah pengujian. Uji kecil sejak awal, gabungkan kode sering, dan biasakan item kecil. Item kecil lebih mudah diperiksa, lebih mudah diperkirakan, dan bila salah lebih mudah ditarik.

Cara memecah item: potong secara **vertikal**, yaitu satu alur yang bisa dipakai dari ujung ke ujung walau sempit. "Catat pesanan satu jenis lilin, lihat di daftar" lebih baik daripada "buat semua tabel basis data minggu ini, semua layar minggu depan".

### Tinjauan dan pengujian di tim dua orang

Dengan hanya dua pengembang, tinjauan kode sering dianggap kemewahan. Buat ia murah:

- Perubahan kecil, sehingga peninjau bisa membacanya dalam sekitar lima belas menit.
- Penulis menulis dua atau tiga kalimat: apa yang berubah, bagaimana mencobanya, dan bagian mana yang ia ragukan.
- Peninjau mendahulukan hal yang mahal bila salah: uang, stok, hak akses, penghapusan data. Gaya penulisan diserahkan pada alat pemformat otomatis.
- Permintaan tinjauan ditanggapi paling lambat hari kerja berikutnya.

Untuk pengujian, mulai dari yang paling berisiko. Perhitungan total, diskon, dan sisa tagihan layak diuji otomatis karena salahnya berdampak langsung dan sering tidak terlihat. Tampilan yang jarang dipakai cukup dicoba tangan. Daftar periksa pendek sebelum rilis, misalnya masuk, catat pesanan, ubah status, lihat daftar, sudah menangkap banyak kerusakan yang memalukan. Rilis dan pemantauan dibahas di bab 5.

Kalau kamu memakai asisten kode berbasis AI, DoD tidak berubah. Orang yang menyerahkan hasilnya tetap bertanggung jawab memahami, menguji, dan memastikan tidak ada data rahasia yang dibagikan ke layanan yang tidak semestinya.

## 1.8 Interupsi, Dukungan, dan Pekerjaan Klien

Tim kecil hidup dengan gangguan: klien menelepon, aplikasi klien lama error, Pak Hasan bertanya kenapa daftar tidak muncul. Menolak semuanya tidak realistis. Menerima semuanya sama dengan tidak punya rencana.

### Kelas pekerjaan

Tulis beberapa kelas dengan aturan masing-masing:

| Kelas | Contoh | Aturan |
|---|---|---|
| Darurat | Pengguna tidak bisa mencatat pesanan; data berisiko hilang atau bocor | Langsung ditangani, boleh melampaui batas WIP, dibahas setelahnya |
| Bertanggal | Janji demo, tenggat pihak lain | Dijadwalkan mundur dari tanggalnya |
| Biasa | Fitur dan perbaikan kecil | Masuk backlog, ikut urutan |
| Perbaikan dalam | Merapikan kode, memperbarui pustaka | Diberi porsi tetap tiap siklus (bab 4) |

Tentukan siapa yang berhak menyatakan darurat dan apa kriterianya. Kalau semua orang boleh, semuanya darurat.

### Giliran jaga

Bergiliran per hari atau per minggu, satu orang menerima pertanyaan dan gangguan. Yang lain dilindungi. Di Studio Kanvas, Bayu jaga minggu ini dan hanya mengambil item kecil; Sinta fokus pada Sprint Goal. Minggu depan bertukar. Ini juga menyebarkan pengetahuan: orang yang jaga terpaksa mengenal bagian yang biasanya dipegang temannya.

### Mengukur porsi mendadak

Catat jam yang terpakai untuk pekerjaan mendadak selama empat minggu. Contoh ilustrasi:

```
Minggu 1: 14 jam, minggu 2: 22 jam, minggu 3: 9 jam, minggu 4: 19 jam
Total = 64 jam, rata-rata = 16 jam per minggu
Jam tersedia tim = 52 jam per minggu
Porsi mendadak = 16 / 52 = 30,8%
```

Kalau tim biasa merencanakan cadangan 10%, rencananya akan selalu jebol. Angka ini juga menjadi bahan bicara yang jujur dengan klien: dukungan memakan hampir sepertiga kapasitas, jadi harus dibayar, dikurangi penyebabnya, atau dibatasi.

## 1.9 Memimpin Tim yang Kecil

C08 dan C09 sudah membahas motivasi dan kepemimpinan. Di sini hanya yang khas untuk delivery.

### Perjelas siapa memutuskan apa

Banyak waktu tunggu lahir dari keputusan yang tidak punya pemilik. Buat pembagian sederhana:

| Keputusan | Pemutus | Diajak bicara |
|---|---|---|
| Urutan pekerjaan | Raka | Sinta, Bayu |
| Cara teknis membangun | Bayu | Sinta |
| Tampilan dan teks | Sinta | Dina sebagai pengguna |
| Menunda rilis karena mutu | Siapa pun di tim boleh mengangkat, Raka memutuskan dengan alasan tertulis | Semua |

### Delegasi yang bisa diperiksa

Serahkan hasil yang diinginkan, batasnya, dan kapan diperiksa. "Buat halaman laporan" bukan delegasi yang baik. "Dina harus bisa tahu total pesanan yang belum dibayar minggu ini dalam kurang dari satu menit; jangan menambah layanan berbayar baru; tunjukkan sketsa Rabu" jauh lebih baik. Kamu tetap memegang tanggung jawab atas hasilnya.

Kalau kamu terbiasa mendelegasikan tanpa memeriksa, tambahkan satu kebiasaan: buka hasilnya dan jalankan sendiri. Lima menit mencoba sering menemukan lebih banyak daripada setengah jam mendengar laporan.

### Mengatakan tidak dengan pilihan

Pemimpin delivery sering harus menolak, dan penolakan yang baik berisi pilihan. Bila Raka diminta klien menambah laporan stok sebelum demo, ia bisa menjawab: "Bisa. Kalau masuk sekarang, penanda pesanan terlambat mundur ke sesudah demo. Mana yang lebih penting untuk Anda?" Jawaban ini jujur soal kapasitas, memberi peminta kuasa atas urutan, dan tidak membebankan selisihnya pada lembur Bayu. Catat keputusannya agar tidak diperdebatkan ulang.

### Laju yang bisa dipertahankan

Salah satu prinsip di balik manifesto agile adalah laju yang bisa dijaga terus-menerus. Lembur sesekali wajar; lembur yang menjadi rencana adalah tanda komitmen melebihi kapasitas. Kualitas turun, kesalahan naik, dan pada tim tiga orang, satu orang tumbang berarti sepertiga kapasitas hilang, sering kali bagian yang hanya ia kuasai.

### Mengurangi ketergantungan pada satu kepala

Seperti ayahmu yang memegang takaran warna, tim software sering punya "orang yang tahu". Pasangkan orang pada bagian penting, tulis catatan singkat cara menjalankan dan memperbaiki, dan sesekali tukar tugas. Ini terasa lambat minggu ini dan sangat murah saat orang itu sakit.

## 1.10 Studi Kasus

### Kasus 1: Sprint yang Selalu Molor

Tiga sprint berturut-turut, Studio Kanvas merencanakan 100 jam dari 104 jam yang tersedia, dan setiap kali hanya sekitar 60% item selesai. Raka menyimpulkan Bayu terlalu lambat. Catatan menunjukkan Bayu rata-rata menghabiskan 10 jam per sprint untuk dukungan klien lama, dan Raka menambahkan dua permintaan di tengah sprint.

Masalah pertama ada pada rencana: kapasitas nyata sekitar 61 jam, bukan 100. Menyelesaikan 60 dari 100 jam berarti tim mengerjakan hampir persis sebanyak kapasitasnya. Perbaikan: rencanakan dari kapasitas, buat aturan untuk permintaan di tengah sprint (masuk backlog, atau menukar item setara), dan beri jalur giliran jaga. Menekan Bayu hanya akan memindahkan kekurangan ke mutu.

### Kasus 2: Papan yang Penuh

Papan Sinta dan Bayu memperlihatkan 14 item di "Dikerjakan" dan 1 di "Selesai" dalam dua minggu. Banyak item berhenti di tengah karena menunggu jawaban Dina soal aturan diskon.

Penyelesaian: pindahkan item yang menunggu ke penanda "terblokir" dengan nama orang yang ditunggu dan tanggal tindak lanjut, batasi WIP menjadi 2, dan jadwalkan sesi 30 menit mingguan dengan Dina untuk menjawab semua pertanyaan sekaligus. Keluhan "kalau dibatasi, kami menganggur menunggu Dina" dijawab dengan menyiapkan antrean pekerjaan yang tidak bergantung padanya, bukan dengan membuka 14 item lagi.

### Kasus 3: Demo Bulan Depan

Raka menjanjikan demo kepada calon klien empat minggu lagi, dengan lima fitur. Di minggu kedua hanya satu selesai. Pilihan yang sering diambil: lembur dan lewati pengujian. Pilihan yang lebih baik: tanyakan hasil yang perlu dilihat calon klien, pilih alur tipis yang utuh, sampaikan hari ini apa yang akan dan tidak akan ada, dan jaga DoD. Demo dengan dua alur yang berjalan mulus lebih meyakinkan daripada lima yang macet di depan klien.

Perhatikan bahwa keterlambatan diketahui di minggu kedua karena hasil diperiksa. Kalau baru diketahui di minggu keempat, tidak ada pilihan selain kabar buruk mendadak.

## 1.11 Kesalahan Umum

1. **Meniru ritual tanpa tujuan.** Rapat dan istilah diambil, umpan balik pengguna tidak. Periksa: keputusan apa yang berubah karena rapat itu.
2. **Sprint tanpa Sprint Goal.** Tim mengerjakan tiket, bukan hasil.
3. **Merencanakan 100% kapasitas.** Gangguan pertama menjatuhkan rencana.
4. **Batas WIP yang hanya hiasan.** Bila selalu dilanggar tanpa dibahas, ia tidak membatasi apa pun.
5. **"Selesai" yang berarti "selesai menurut pembuatnya".** Tanpa DoD, pekerjaan kembali lagi sebagai bug.
6. **Daily sebagai laporan kepada atasan.** Orang bicara untuk terlihat sibuk, hambatan tidak muncul.
7. **Retrospective tanpa tindakan.** Keluhan diulang tiap dua minggu.
8. **Menganggap agile berarti tidak perlu menulis.** Keputusan dan aturan yang tidak tertulis akan diperdebatkan lagi.
9. **Mengubah isi sprint sesuka hati pemimpin.** Aturan yang tidak berlaku untuk pembuatnya cepat ditinggalkan.

## Rangkuman

Cara kerja agile bertujuan memendekkan jarak antara keputusan dan bukti bahwa keputusan itu benar. Ia tidak menghapus rencana atau dokumen, dan tidak menyembuhkan komitmen yang melebihi kapasitas. Sebelum memilih metode, gambar alur kerjamu dan lihat di mana pekerjaan menunggu; efisiensi alur yang rendah biasanya berarti perbaikan terbesar ada pada keputusan dan antrean, bukan kecepatan mengetik.

Scrum memberi irama lewat sprint, tiga akuntabilitas, artefak dengan komitmen, dan titik periksa. Kanban memberi aliran lewat papan yang jujur, batas WIP, sistem tarik, dan aturan tertulis; hukum Little menunjukkan bahwa pada throughput yang sama, WIP yang lebih kecil berarti waktu siklus yang lebih pendek. Tim kecil boleh menggabungkan keduanya, asal tujuan, pemilik urutan, hasil yang diperlihatkan, definisi selesai, dan waktu memperbaiki tetap ada. Rencanakan dari kapasitas yang jujur, tata gangguan dengan kelas dan giliran jaga, dan jaga laju yang bisa dipertahankan.

## Glosarium

- **Agile**: pendekatan kerja yang mengutamakan umpan balik cepat dan kesiapan menyesuaikan.
- **Sprint**: periode tetap dalam Scrum, paling lama satu bulan.
- **Product Backlog**: daftar berurutan hal yang mungkin dikerjakan.
- **Sprint Backlog**: pekerjaan terpilih beserta rencananya untuk satu sprint.
- **Increment**: tambahan hasil yang memenuhi definisi selesai.
- **Sprint Goal**: satu tujuan yang menyatukan isi sprint.
- **Definition of Done**: syarat umum agar pekerjaan disebut selesai.
- **Definition of Ready**: syarat kebiasaan agar item boleh mulai dikerjakan.
- **Kanban**: cara mengelola aliran dengan papan, batas WIP, dan aturan tertulis.
- **WIP**: pekerjaan yang sudah dimulai tetapi belum selesai.
- **Sistem tarik**: pekerjaan diambil saat ada kapasitas.
- **Lead time**: waktu dari permintaan sampai bisa dipakai.
- **Waktu siklus**: waktu dari mulai dikerjakan sampai selesai.
- **Throughput**: jumlah item selesai per satuan waktu.
- **Efisiensi alur**: waktu sentuh dibagi lead time.
- **Irisan vertikal**: potongan kecil yang utuh dari ujung ke ujung.

## Soal Latihan

### A. Konsep

1. Mengapa umpan balik yang pendek menurunkan biaya salah? Beri contoh dari usahamu atau Studio Kanvas.
2. Jelaskan perbedaan Sprint Goal dan daftar isi sprint. Apa yang terjadi bila Sprint Goal tidak ada saat waktu menipis?
3. Apa arti sistem tarik, dan mengapa batas WIP bisa membuat pekerjaan lebih cepat sampai ke pengguna?
4. Bedakan Definition of Done dan acceptance criteria.
5. Sebutkan dua keadaan ketika pendekatan bertahap dengan daftar periksa lebih cocok daripada eksperimen, dan jelaskan alasannya.

### B. Hitungan dan Penerapan

6. Untuk satu sprint, jam yang tersedia: Raka 12, Sinta 36, Bayu 44. Rapat 4 jam per orang. Dukungan: Raka 2, Sinta 3, Bayu 9. Cadangan gangguan 15% dari sisa. Berapa kapasitas yang direncanakan?
7. Tim menyelesaikan rata-rata 4 item per minggu dan sedang memegang 14 item. Berapa rata-rata waktu siklusnya? Berapa WIP yang sesuai bila ingin rata-rata 1,5 minggu dengan throughput sama? Sebutkan asumsinya.
8. Sebuah perbaikan diminta dan bisa dipakai 20 hari kerja kemudian. Waktu sentuhnya 3 hari. Hitung efisiensi alur dan waktu tunggunya. Bila waktu tunggu dipotong setengah, berapa lead time barunya?
9. Daily 20 menit untuk 3 orang, 20 hari kerja sebulan, nilai Rp150.000 per jam. Berapa biayanya per bulan, dan berapa penghematan bila menjadi 10 menit? Apa yang perlu kamu periksa sebelum memangkasnya?
10. Jam mendadak selama empat minggu: 11, 17, 20, 12. Kapasitas tim 50 jam per minggu. Hitung porsi mendadak rata-rata. Apa usulmu bila rencana saat ini hanya menyediakan cadangan 10%?

### C. Kasus

11. Klien Studio Kanvas meminta perubahan setiap dua hari, langsung kepada Bayu lewat pesan pribadi. Sprint tidak pernah selesai dan Bayu mulai lembur. Susun perbaikan: jalur permintaan, kelas pekerjaan, wewenang, dan cara menyampaikannya kepada klien.
12. Raka ingin "memakai Scrum lengkap" untuk tim dua orang yang separuh pekerjaannya adalah dukungan mendadak. Nilai usul itu dan rancang cara kerja yang kamu sarankan, lengkap dengan apa yang dipertahankan dan cara menguji apakah ia bekerja.

## Tugas Lapangan: Papan Jujur Dua Minggu

Pakai timmu sendiri. Bila kamu sendirian atau timmu pabrik lilin, pakai pekerjaan non-software: pesanan, perbaikan alat, pembelian bahan.

1. Buat papan (dinding, buku, atau alat digital) dengan kolom Permintaan, Siap, Dikerjakan, Periksa, Selesai. Masukkan semua pekerjaan yang sedang berjalan, termasuk yang tersembunyi.
2. Tetapkan batas WIP untuk "Dikerjakan" dan "Periksa". Tulis alasan angkanya.
3. Untuk setiap item, catat tanggal diminta, tanggal mulai, tanggal selesai, dan bila terhambat, siapa yang ditunggu.
4. Setiap hari, 10 menit saja: lihat papan dari kanan ke kiri.
5. Setelah dua minggu, hitung: throughput, rata-rata waktu siklus, efisiensi alur untuk tiga item, dan porsi pekerjaan mendadak.
6. Tulis DoD awal (maksimal tujuh butir) dan satu perubahan cara kerja yang akan kamu coba empat minggu, lengkap dengan dugaan hasil dan cara menilainya.

Hasil: foto atau salinan papan, tabel data, dan tulisan satu halaman. Jangan memakai data ini untuk menilai orang; tujuannya melihat sistem. Sampaikan hal itu kepada orang yang ikut sebelum mulai.

## Bacaan Lanjutan

- Ken Schwaber dan Jeff Sutherland, *The Scrum Guide* (panduan resmi, bukan buku tebal; cek versi terbaru).
- David J. Anderson, *Kanban: Successful Evolutionary Change for Your Technology Business*.
- Dominica DeGrandis, *Making Work Visible*.
- Donald G. Reinertsen, *The Principles of Product Development Flow*. Lebih berat, sangat baik untuk memahami antrean.
- Mike Cohn, *Succeeding with Agile*.
