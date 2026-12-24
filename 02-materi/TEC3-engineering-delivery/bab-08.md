# Bab 8. Metrik Delivery: Lead Time dan Kegagalan Rilis

> TEC3 Kepemimpinan Engineering dan Delivery, bab 8. Bab-bab sebelumnya membahas cara bekerja, memperkirakan, memilih arsitektur, mengelola utang teknis, merilis, menjaga keamanan, dan mengendalikan vendor. Bab penutup ini menjawab pertanyaan: bagaimana tahu apakah cara kirim software-mu membaik? Metrik produk seperti aktivasi dan retensi sudah dibahas di TEC1 bab 8 dan tidak diulang; di sini yang diukur adalah aliran pekerjaan dan mutu pengirimannya. Studio Kanvas, Kanvas Pesanan, dan semua tokoh di dalamnya fiktif, dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan lead time, cycle time, dan waktu tunggu, serta menetapkan titik mulai dan selesai yang konsisten.
2. Menghitung median, persentil, dan rata-rata, lalu memilih yang sesuai.
3. Mengukur empat metrik pengiriman: lead time perubahan, frekuensi rilis, tingkat kegagalan rilis, dan waktu pemulihan.
4. Memakai hukum Little untuk memahami hubungan antara pekerjaan yang sedang berjalan dan lama selesai.
5. Membedakan perubahan nyata dari naik turun biasa pada data yang sedikit.
6. Mencegah metrik disalahgunakan untuk menilai orang.
7. Menjalankan tinjauan bulanan yang menghasilkan satu atau dua perbaikan.

## Cara Belajar Bab Ini

Siapkan delapan sampai sembilan jam: tiga setengah jam membaca dan menghitung ulang, dua jam soal, sisanya untuk tugas lapangan. Kamu perlu lembar kerja atau buku catatan. Kalau timmu belum mencatat apa pun, jangan berkecil hati: bagian akhir bab menjelaskan cara mulai dengan empat kolom.

Selama membaca, ingat bahwa angka adalah alat bertanya, bukan hakim. Angka yang buruk berkata "lihat di sini", bukan "orang ini salah".

## 8.1 Mengapa Mengukur Pengiriman

Tim kecil merasa tahu keadaannya karena semua orang duduk berdekatan. Perasaan itu menipu dengan cara yang khas. Orang mengingat minggu yang sibuk sebagai minggu yang produktif. Fitur yang baru dirilis terasa cepat karena perjuangannya sudah berlalu. Pekerjaan yang mengendap tiga minggu tidak terasa karena tidak ada yang sedang memikirkannya.

Raka menghadapi pertanyaan yang biasa dari seorang pengguna: "Kalau saya minta perbaikan, kapan jadinya?" Ia menjawab "sekitar seminggu". Setelah mencatat selama dua bulan, ia menemukan separuh perbaikan selesai dalam tiga hari, tetapi sebagian lain memakan lebih dari dua minggu. "Sekitar seminggu" tidak benar untuk keduanya.

Metrik delivery membantu menjawab tiga pertanyaan:

1. **Seberapa cepat** permintaan sampai ke tangan pengguna?
2. **Seberapa aman** perubahan kita sampai ke sana?
3. **Seberapa cepat pulih** ketika sesuatu rusak?

Perhatikan bahwa tidak ada pertanyaan "seberapa banyak orang bekerja". Jam kerja, jumlah baris kode, dan jumlah tiket tertutup mudah dihitung dan hampir selalu menyesatkan. Menambah baris kode bukan hasil; kadang perbaikan terbaik adalah menghapusnya.

### Mulai dari pertanyaan, bukan dari angka

Sebelum memilih metrik, tulis satu atau dua pertanyaan yang ingin kamu jawab. "Mengapa permintaan kecil terasa lama?" mengarah ke lead time dan waktu tunggu. "Mengapa kami takut merilis?" mengarah ke tingkat kegagalan dan waktu pemulihan. "Bisakah kami menerima satu pelanggan besar lagi?" mengarah ke throughput, WIP, dan bagian pekerjaan tak terencana.

Setiap angka yang dikumpulkan harus punya pembaca dan kemungkinan tindakan. Kalau kamu tidak bisa menyebut apa yang akan dilakukan berbeda ketika angka itu naik atau turun, belum ada alasan mengumpulkannya. Aturan ini menjaga pencatatan tetap ringan, dan ringan adalah syarat agar pencatatan bertahan lebih dari sebulan di tim tiga orang.

## 8.2 Menetapkan Titik Mulai dan Selesai

Dua tim bisa sama-sama berkata "lead time kami lima hari" dan memaksudkan hal yang sangat berbeda. Sebelum mengukur, tetapkan garisnya.

### Istilah yang sering tertukar

- **Lead time permintaan** (lead time dari sudut pelanggan): dari permintaan diterima sampai hasilnya bisa dipakai.
- **Cycle time**: dari tim mulai mengerjakan sampai selesai.
- **Lead time perubahan**: dari kode selesai ditulis dan disimpan ke repositori (commit) sampai berjalan di produksi. Ini definisi yang biasa dipakai dalam riset DevOps.
- **Waktu tunggu**: bagian dari lead time ketika tidak ada yang menyentuh pekerjaan.

Definisi di berbagai buku dan alat tidak selalu sama. Yang penting bukan memilih definisi "resmi", melainkan menuliskannya dan tidak mengubahnya diam-diam.

### Contoh garis di Studio Kanvas

```
Permintaan masuk --> diterima ke antrean --> mulai dikerjakan
   --> kode selesai (commit) --> ditinjau --> diuji --> di produksi

Lead time permintaan : permintaan masuk  sampai  di produksi
Cycle time           : mulai dikerjakan  sampai  di produksi
Lead time perubahan  : commit            sampai  di produksi
```

Raka memutuskan "selesai" berarti sudah berjalan di produksi dan bisa dipakai pengguna. "Selesai di laptop Bayu" tidak dihitung. Keputusan ini sendiri sudah mengubah perilaku: tugas tidak lagi ditandai beres sebelum pengguna bisa merasakannya.

Untuk hari, pilih satu cara: hari kalender atau hari kerja. Pengguna merasakan hari kalender. Tim yang libur akhir pekan bisa memakai hari kerja untuk analisis internal. Jangan mencampur keduanya.

## 8.3 Membaca Sebaran, Bukan Hanya Rata-rata

Waktu penyelesaian pekerjaan umumnya miring: banyak yang cepat, beberapa sangat lama. Rata-rata ditarik oleh yang lama dan tidak menggambarkan pekerjaan khas.

### Contoh

Sepuluh perubahan terakhir Kanvas Pesanan, lead time permintaan dalam hari, diurutkan:

```
1, 1, 2, 2, 3, 3, 4, 5, 9, 20
```

```
Jumlah      = 50
Rata-rata   = 50 / 10 = 5 hari
Median      = (3 + 3) / 2 = 3 hari
```

**Median** adalah nilai tengah setelah diurutkan; separuh data di bawahnya, separuh di atasnya. **Persentil ke-85** adalah nilai yang tidak dilampaui oleh sekitar 85% data. Cara sederhana menghitungnya: urutkan, ambil posisi ke-pembulatan ke atas dari 0,85 x n.

```
Posisi = bulatkan ke atas (0,85 x 10) = bulatkan ke atas (8,5) = 9
Persentil 85 = data ke-9 = 9 hari
```

Berbagai alat memakai cara perhitungan persentil yang sedikit berbeda, sehingga hasilnya bisa tidak persis sama. Untuk tim kecil, konsistensi lebih penting daripada metode mana yang dipilih.

### Apa yang dikatakan kepada pengguna

Rata-rata berkata 5 hari, median 3 hari, persentil 85 berkata 9 hari. Jawaban yang jujur kepada pengguna: "Biasanya sekitar tiga hari, dan sebagian besar selesai dalam sembilan hari; kalau lebih rumit, kami kabari." Kalimat itu lebih berguna daripada satu angka tunggal.

Lalu lihat ekornya. Satu pekerjaan 20 hari layak dibaca satu per satu. Apakah menunggu jawaban pengguna? Menunggu vendor? Menyentuh bagian kode yang rapuh? Sering kali ekor memberi tahu lebih banyak daripada tengahnya.

## 8.4 Empat Metrik Pengiriman

Riset DevOps yang dikenal sebagai DORA, yang dipopulerkan lewat buku *Accelerate*, memakai sekelompok kecil metrik. Definisinya pernah diperbarui, dan nama serta jumlahnya bisa berubah; cek publikasi yang terbaru bila kamu ingin membandingkan dengan laporan mereka. Di sini dipakai empat yang umum dikenal.

| Metrik | Pertanyaan | Cara ukur sederhana |
| --- | --- | --- |
| Lead time perubahan | Berapa lama dari commit ke produksi? | Median selisih waktu per perubahan |
| Frekuensi rilis | Seberapa sering rilis ke produksi? | Jumlah rilis per minggu |
| Tingkat kegagalan rilis | Berapa bagian rilis yang menimbulkan masalah? | Rilis bermasalah dibagi total rilis |
| Waktu pemulihan | Berapa lama sampai layanan pulih setelah rilis gagal? | Median lama pemulihan |

Dua metrik pertama bicara tentang kecepatan, dua berikutnya tentang kestabilan. Keduanya dibaca bersama. Tim yang rilis sangat sering tetapi sering merusak layanan tidak sedang membaik. Tim yang jarang rilis demi "aman" sering menumpuk perubahan besar, yang lebih sulit diperiksa dan lebih sulit diperbaiki saat rusak.

### Menghitung: satu bulan di Kanvas Pesanan

Dalam empat minggu ada 12 rilis. Dua di antaranya memerlukan perbaikan segera atau pembatalan. Satu gangguan lain tidak berasal dari rilis. Lama pemulihan untuk tiga kejadian: 0,5 jam, 2 jam, dan 5 jam, tetapi yang 5 jam berasal dari gangguan penyedia hosting, bukan rilis.

```
Frekuensi rilis     = 12 / 4 = 3 rilis per minggu
Tingkat kegagalan   = 2 / 12 = 16,7%
Waktu pemulihan     (hanya kegagalan rilis: 0,5 dan 2 jam)
                    = median 1,25 jam
```

Keputusan soal apa yang dihitung harus dibuat sejak awal. Gangguan hosting tetap penting dan tetap dicatat (bab 5), tetapi bila dimasukkan ke metrik kegagalan rilis, ia mengotori jawaban atas pertanyaan "apakah cara rilis kita membaik?". Catat terpisah.

### Apa yang dihitung sebagai "gagal"

Tulis definisinya. Contoh yang dipakai Studio Kanvas:

```
Rilis gagal bila dalam 48 jam setelah rilis:
- harus dibatalkan (rollback), atau
- perlu perbaikan darurat, atau
- menyebabkan pengguna tidak bisa melakukan alur utama.

Tidak dihitung: cacat tampilan kecil yang diperbaiki di rilis biasa.
```

Batas 48 jam adalah pilihan tim, bukan standar. Definisi yang longgar menghasilkan angka bagus tanpa arti; definisi yang ketat membuat angka naik walau mutu sama. Yang penting tetap.

### Lead time perubahan: dari mana datanya

Untuk tiap rilis, catat waktu commit tertua yang ikut di dalamnya dan waktu rilis. Commit tertua menunjukkan berapa lama perubahan paling lama menunggu. Sebagian alat menghitung per commit lalu mengambil median; hasilnya bisa berbeda, jadi pilih satu cara.

Contoh satu minggu (hari dan jam kalender):

| Perubahan | Commit | Di produksi | Lama |
| --- | --- | --- | --- |
| A | Senin 10.00 | Senin 15.00 | 5 jam |
| B | Senin 16.00 | Rabu 10.00 | 42 jam |
| C | Selasa 09.00 | Rabu 10.00 | 25 jam |
| D | Rabu 14.00 | Jumat 16.00 | 50 jam |
| E | Kamis 11.00 | Jumat 16.00 | 29 jam |

Diurutkan: 5, 25, 29, 42, 50. Mediannya 29 jam. Rata-ratanya 151 / 5 = 30,2 jam. Kali ini keduanya dekat karena tidak ada ekor panjang.

Yang menarik adalah perubahan B dan D. Keduanya menunggu jendela rilis, bukan menunggu pekerjaan. Bila rilis dilakukan begitu perubahan lulus uji, lead time perubahan turun tanpa ada yang mengetik lebih cepat.

### Menurunkan tingkat kegagalan dan waktu pemulihan

Angka hanya menunjukkan letak masalah. Cara memperbaikinya sudah dibahas di bab 5; di sini cukup cara menghubungkannya dengan angka. Untuk setiap rilis gagal, catat satu baris: apa yang rusak, bagaimana diketahui, berapa lama sampai diketahui, berapa lama sampai pulih, dan satu hal yang akan dicegah.

Pisahkan **waktu sampai diketahui** dari **waktu sampai pulih setelah diketahui**. Kalau gangguan baru diketahui dua jam setelah rilis karena pengguna menelepon, pemantauan yang perlu diperbaiki. Kalau diketahui dalam lima menit tetapi pemulihan memakan dua jam, langkah pembatalan yang perlu diperbaiki.

Jumlah rilis gagal yang berulang di bagian yang sama juga petunjuk adanya utang teknis yang layak dibayar (bab 4). Angkanya membantu meminta waktu untuk membayarnya dengan alasan yang bisa diperiksa.

### Pekerjaan tak terencana

Selain empat metrik tadi, tim kecil sering terbantu oleh satu angka tambahan: bagian waktu atau jumlah pekerjaan yang tidak direncanakan, seperti gangguan, perbaikan darurat, dan permintaan mendadak.

```
Bagian tak terencana = pekerjaan tak terencana selesai / semua pekerjaan selesai
```

Kalau dalam sebulan 6 dari 15 pekerjaan selesai tidak direncanakan, bagiannya 40%. Itu menjelaskan mengapa janji sering meleset: rencana disusun seolah seluruh kapasitas tersedia. Sisakan cadangan sesuai riwayatmu, dan cari sumber gangguan yang berulang.

## 8.5 Pekerjaan yang Sedang Berjalan dan Hukum Little

**WIP** (work in progress) adalah jumlah pekerjaan yang sudah dimulai tetapi belum selesai. Tim kecil sering memulai banyak hal karena setiap permintaan terasa mendesak, lalu tidak ada yang selesai.

**Hukum Little** menghubungkan tiga hal pada sistem yang cukup stabil:

```
Rata-rata lead time = rata-rata WIP / rata-rata throughput
```

**Throughput** adalah jumlah pekerjaan selesai per satuan waktu.

### Contoh

Studio Kanvas rata-rata punya 9 pekerjaan yang sedang berjalan dan menyelesaikan 3 per minggu.

```
Lead time rata-rata = 9 / 3 = 3 minggu
```

Kalau WIP dibatasi menjadi 6 dan throughput tetap:

```
Lead time rata-rata = 6 / 3 = 2 minggu
```

Ini tidak membuat siapa pun bekerja lebih keras. Pekerjaan hanya berhenti menunggu dalam antrean yang panjang. Pada kenyataannya throughput juga bisa naik sedikit karena orang lebih jarang berpindah perhatian, tetapi jangan menjanjikan itu.

Syaratnya perlu diingat. Hukum Little berlaku untuk rata-rata, pada periode di mana pekerjaan yang masuk dan keluar kira-kira seimbang, dan dengan satuan yang konsisten. Kalau antrean sedang tumbuh cepat, atau pekerjaan dibatalkan di tengah jalan tanpa dicatat, angkanya meleset. Pakai untuk memahami arah, bukan meramal tanggal satu tugas. Teori antrean dan kapasitas sudah disinggung di C07; di sini hanya pemakaiannya.

### Batas WIP yang praktis

Untuk tiga orang, contoh aturan: paling banyak dua pekerjaan aktif per orang, atau enam untuk tim. Kalau ada yang macet, bantu menyelesaikannya sebelum memulai yang baru. Aturan yang tidak pernah dilanggar mungkin terlalu longgar; aturan yang dilanggar setiap hari mungkin terlalu ketat atau tidak disepakati.

Pekerjaan mendesak boleh punya jalur cepat, tetapi batasi: misalnya satu pada satu waktu, hanya untuk gangguan yang memblokir pengguna. Kalau semua pekerjaan masuk jalur cepat, tidak ada jalur cepat.

## 8.6 Efisiensi Aliran dan Waktu Tunggu

**Efisiensi aliran** (flow efficiency) adalah bagian lead time ketika pekerjaan benar-benar dikerjakan.

```
Efisiensi aliran = waktu aktif / lead time
```

Contoh: sebuah perbaikan memakan 10 hari dari permintaan sampai produksi, tetapi yang benar-benar dikerjakan 2 hari.

```
Efisiensi aliran = 2 / 10 = 20%
```

Angka rendah sangat umum dalam pekerjaan pengetahuan dan bukan tanda bahwa orang malas. Ia berkata bahwa mempercepat pengetikan kode hampir tidak berpengaruh, sedangkan mengurangi waktu tunggu bisa berpengaruh besar.

### Memetakan satu perjalanan

Ambil satu pekerjaan yang lambat dan tulis perjalanannya.

| Tahap | Aktif (hari) | Menunggu (hari) | Penyebab menunggu |
| --- | --- | --- | --- |
| Diterima sampai dipahami | 0,5 | 2 | Menunggu jawaban pengguna |
| Dikerjakan | 1 | 1,5 | Bayu pindah ke gangguan lain |
| Ditinjau | 0,25 | 3 | Tidak ada jadwal tinjauan |
| Diuji dan dirilis | 0,25 | 1,5 | Rilis hanya hari Jumat |

```
Waktu aktif = 2,0 hari
Waktu tunggu = 8,0 hari
Total = 10,0 hari
```

Peluang perbaikan terbesar adalah antrean tinjauan (3 hari) dan menunggu pengguna (2 hari). Solusinya bisa sangat sederhana: jadwal tinjauan setiap pagi, dan daftar pertanyaan wajib saat menerima permintaan. Tidak perlu alat baru.

Pengukuran waktu aktif sering kasar. Jangan memaksa orang mengisi jam demi jam; itu mahal dan menimbulkan rasa diawasi. Perkiraan setengah hari sudah cukup untuk menemukan antrean besar.

## 8.7 Umur Pekerjaan yang Belum Selesai

Lead time baru diketahui setelah pekerjaan selesai. Ia melihat ke belakang. Untuk bertindak hari ini, lihat **umur pekerjaan**: sudah berapa hari tiap pekerjaan aktif sejak dimulai.

Contoh papan pada hari Senin, dengan persentil 85 cycle time tim 8 hari (ilustrasi):

| Pekerjaan | Tahap | Umur (hari) | Tindakan |
| --- | --- | --- | --- |
| Filter status | Ditinjau | 11 | Selesaikan tinjauan hari ini |
| Perbaiki nota | Dikerjakan | 7 | Tanya apa yang menghambat |
| Ringkasan harian | Dikerjakan | 3 | Biarkan |
| Perbarui pustaka | Menunggu rilis | 2 | Rilis bersama perubahan berikutnya |

Filter status sudah melewati persentil 85. Ia sekarang termasuk pekerjaan luar biasa lama, dan makin lama dibiarkan makin besar kemungkinan isinya basi. Perbaiki nota mendekati batas, sehingga ditanyakan sekarang, bukan minggu depan.

Pertanyaan yang baik saat rapat singkat bukan "kamu mengerjakan apa?", melainkan "pekerjaan tertua ini butuh apa untuk selesai?". Pertanyaan pertama terdengar seperti pemeriksaan orang; yang kedua mengajak membantu pekerjaan.

### Throughput dan perkiraan jumlah

Throughput mingguan juga bisa dipakai menjawab "berapa banyak yang selesai bulan depan". Misalkan enam minggu terakhir: 2, 4, 3, 1, 4, 4 pekerjaan.

```
Total     = 18
Rata-rata = 18 / 6 = 3 per minggu
Terendah  = 1, tertinggi = 4
```

Untuk empat minggu, jangan menjanjikan 12 sebagai kepastian. Katakan "sekitar 12, dan bisa lebih sedikit bila ada minggu yang penuh gangguan". Kalau ada 20 pekerjaan di antrean, orang yang meminta urutan ke-18 perlu tahu bahwa permintaannya kemungkinan tidak selesai bulan ini. Cara menyampaikan ketidakpastian seperti ini sudah dibahas di bab 2.

## 8.8 Membedakan Perubahan Nyata dari Naik Turun Biasa

Tim kecil menghasilkan data sedikit. Satu kejadian bisa mengubah persentase secara dramatis.

### Contoh

Bulan Maret: 1 kegagalan dari 5 rilis (20%). Bulan April: 2 kegagalan dari 20 rilis (10%).

Apakah mutu membaik? Jumlah kegagalan naik dari 1 ke 2, tingkatnya turun setengah, dan datanya sangat sedikit. Satu kegagalan lagi di April membuatnya 15%. Jawaban jujur: mungkin membaik, belum bisa dipastikan. Lihat beberapa bulan lagi.

```
Satu kegagalan mengubah tingkat sebesar:
- pada 5 rilis   : 20 poin persentase
- pada 20 rilis  : 5 poin persentase
- pada 100 rilis : 1 poin persentase
```

Aturan praktis untuk tim kecil:

1. Tampilkan angka bersama pembaginya: "2 dari 20", bukan hanya "10%".
2. Lihat tren beberapa periode, bukan satu lawan satu.
3. Pakai jendela yang lebih panjang untuk metrik yang jarang terjadi, misalnya tiga bulan bergulir.
4. Perhatikan kejadian satu per satu selama jumlahnya sedikit.
5. Jangan bereaksi besar terhadap satu titik.

### Grafik yang cukup

Grafik titik sederhana untuk lead time tiap pekerjaan, dengan garis median, sering lebih jujur daripada satu angka bulanan. Kamu bisa melihat apakah sebaran menyempit, apakah ekornya memendek, atau apakah semuanya hanya bergoyang di tempat.

Perhatikan juga perubahan komposisi. Bila bulan ini banyak pekerjaan kecil, median turun tanpa tim menjadi lebih cepat. Kelompokkan pekerjaan menurut ukuran kasar (kecil, sedang, besar) bila perlu.

## 8.9 Metrik yang Bisa Dimainkan

Ketika sebuah angka menjadi target dan dikaitkan dengan hadiah atau hukuman, orang akan menaikkan angka itu dengan cara yang paling mudah, yang sering bukan cara yang berguna. Gagasan ini dikenal sebagai hukum Goodhart.

| Metrik | Cara dimainkan | Pengaman |
| --- | --- | --- |
| Lead time | Memecah pekerjaan menjadi serpihan tanpa nilai | Pekerjaan selesai berarti pengguna bisa merasakan |
| Frekuensi rilis | Merilis perubahan kosong | Catat isi tiap rilis |
| Tingkat kegagalan | Tidak mencatat kegagalan | Pencatatan tanpa menyalahkan |
| Waktu pemulihan | Menutup insiden sebelum pulih | Definisi pulih ditulis |
| Jumlah selesai | Memilih tugas mudah | Baca bersama hasil bagi pengguna |

### Jangan menilai individu dengan metrik ini

Metrik delivery menggambarkan sistem: antrean, tinjauan, pengujian, ketergantungan. Hampir semua hasil di tim kecil adalah hasil bersama. Menilai Bayu berdasarkan jumlah rilis berarti mengabaikan bahwa rilisnya menunggu uji coba Sinta atau keputusan Raka. Lebih buruk, ia mengajarkan orang menyembunyikan masalah.

Raka menulis satu aturan sejak awal: angka dipakai untuk memperbaiki cara kerja tim, tidak untuk penilaian perorangan, dan tidak untuk bonus. Kalau ada masalah kinerja seseorang, dibicarakan lewat pengamatan dan umpan balik langsung (C09), bukan lewat papan angka.

Berhati-hati juga dengan data tentang orang. Jangan mengumpulkan aktivitas ketikan, rekaman layar, atau jejak yang tidak diperlukan untuk memperbaiki aliran kerja. Selain merusak kepercayaan, itu bisa bermasalah secara aturan; cek yang terbaru.

## 8.10 Menghubungkan Metrik dengan Bisnis

Metrik delivery yang membaik belum tentu berarti usaha membaik. Tim bisa mengirim dengan cepat dan andal hal yang tidak dibutuhkan siapa pun. Gunakan tiga lapis bersama:

1. **Aliran**: lead time, WIP, frekuensi rilis.
2. **Mutu**: tingkat kegagalan, waktu pemulihan, cacat yang dilaporkan pengguna.
3. **Hasil**: aktivasi, retensi, atau keluhan yang berkurang (TEC1 bab 8).

### Menerjemahkan ke rupiah dengan hati-hati

Raka ingin menjelaskan kepada dirinya sendiri mengapa memperbaiki antrean tinjauan layak. Ia menghitung: tim menghabiskan rata-rata 2 jam per rilis gagal untuk pemulihan, ditambah perbaikan ulang 3 jam, dengan tarif Rp150 ribu per jam. Bulan lalu ada 2 rilis gagal.

```
Biaya per rilis gagal = (2 + 3) x 150.000 = 750.000
Biaya sebulan         = 2 x 750.000       = 1,5 juta
```

Jika pengujian otomatis untuk alur pesanan memakan 16 jam (Rp2,4 juta) dan diperkirakan mengurangi separuh kegagalan, penghematan sekitar Rp750 ribu per bulan.

```
Waktu balik modal = 2,4 / 0,75 = 3,2 bulan
```

Angka ini memakai asumsi bahwa kegagalan turun separuh, yang belum terbukti. Biaya kepercayaan pengguna juga tidak dihitung dan bisa lebih besar. Tulis asumsi itu, lalu periksa tiga bulan kemudian apakah benar.

## 8.11 Menyiapkan Pencatatan Sederhana

Kamu tidak butuh alat mahal. Mulai dengan satu tabel.

| Kolom | Isi |
| --- | --- |
| Pekerjaan | Judul singkat |
| Jenis | Fitur, perbaikan, atau perawatan |
| Masuk | Tanggal permintaan diterima |
| Mulai | Tanggal mulai dikerjakan |
| Produksi | Tanggal bisa dipakai pengguna |

Dan satu tabel untuk rilis: tanggal, isi singkat, gagal atau tidak, lama pemulihan.

### Dari data ke metrik

Sebagian data bisa diambil otomatis dari repositori dan alat rilis. Otomatisasi itu berguna setelah definisinya stabil. Mengotomatiskan definisi yang masih berubah hanya menghasilkan angka salah lebih cepat.

Contoh isi tiga baris:

```
Pekerjaan            Jenis      Masuk    Mulai    Produksi
Perbaiki total salah Perbaikan  3 Mar    3 Mar    4 Mar
Filter status        Fitur      1 Mar    6 Mar    12 Mar
Perbarui pustaka     Perawatan  8 Mar    14 Mar   15 Mar

Lead time permintaan : 1 hari, 11 hari, 7 hari
Cycle time           : 1 hari, 6 hari, 1 hari
```

Perhatikan bahwa filter status menunggu lima hari sebelum disentuh. Itu informasi tentang antrean, bukan tentang kecepatan Bayu.

Jangan mencatat lebih dari yang kamu akan baca. Lima kolom yang diisi konsisten mengalahkan dua puluh kolom yang diisi setengah.

## 8.12 Tinjauan Bulanan

Angka yang tidak dibicarakan tidak mengubah apa pun. Adakan tinjauan singkat sekali sebulan, 45 menit cukup untuk tim kecil.

Agenda:

1. **Lihat angka** bersama pembaginya (10 menit): lead time median dan persentil 85, rilis, kegagalan, pemulihan.
2. **Baca dua pekerjaan** paling lambat dan semua rilis gagal (15 menit).
3. **Cari satu penghambat** yang paling sering (10 menit).
4. **Pilih satu atau dua percobaan** dengan pemilik, tanggal, dan cara mengecek hasilnya (10 menit).

### Format percobaan

```
Masalah   : tinjauan kode menunggu rata-rata 3 hari.
Percobaan : tinjauan setiap pagi 30 menit.
Pemilik   : Bayu.
Berlaku   : 4 minggu.
Berhasil bila median waktu tunggu tinjauan turun di bawah 1 hari,
tanpa kenaikan kegagalan rilis.
```

Bagian terakhir adalah **metrik pengaman**: sesuatu yang tidak boleh memburuk saat mengejar perbaikan. Tanpanya, tinjauan lebih cepat bisa berarti tinjauan asal lewat.

Di akhir periode, putuskan: diteruskan, diubah, atau dihentikan. Percobaan yang gagal tetap memberi pelajaran; yang tidak boleh terjadi adalah percobaan yang terlupakan.

### Cara membicarakan angka

Suasana rapat menentukan apakah orang berani mencatat dengan jujur. Bandingkan dua percakapan tentang hal yang sama.

Percakapan pertama: Raka berkata, "Kegagalan rilis naik. Bayu, ini rilismu, kenapa?" Bayu membela diri, lalu di bulan berikutnya kejadian kecil tidak lagi dicatat.

Percakapan kedua: Raka berkata, "Dua dari empat belas rilis gagal, keduanya di bagian status pesanan. Apa yang membuat bagian itu mudah rusak, dan apa yang membuat kita baru tahu setelah pengguna melapor?" Bayu menjelaskan bahwa status diubah di tiga tempat dan tidak ada uji untuk alurnya. Sinta menambahkan bahwa keluhan masuk ke pesan pribadi sehingga lambat diteruskan. Hasilnya dua percobaan kecil.

Di percakapan kedua, pemilik keputusan juga memeriksa bagiannya: Raka sendiri mengubah permintaan di tengah minggu pada salah satu rilis itu. Mengakuinya membuat orang lain lebih mudah jujur.

### Mulai dari garis dasar

Jangan memasang target sebelum punya **garis dasar**, yaitu angka keadaan sekarang dari beberapa minggu pencatatan. Setelah itu, rumuskan arah, misalnya "persentil 85 lead time mendekati satu minggu", bukan angka yang dipungut dari laporan industri. Timmu, produkmu, dan penggunamu berbeda dari mereka.

### Contoh satu lembar ringkasan

```
Juni (angka ilustrasi)
Lead time permintaan : median 3 hari, p85 9 hari (16 pekerjaan)
Rilis                : 14
Gagal                : 2 dari 14
Pemulihan            : median 1,5 jam
WIP rata-rata        : 7
Catatan              : dua pekerjaan lama menunggu jawaban pengguna.
Percobaan Juli       : daftar pertanyaan wajib saat menerima permintaan.
```

## 8.13 Contoh Lengkap: dari Catatan ke Keputusan

Bagian ini menyatukan semua langkah dengan satu bulan catatan Kanvas Pesanan (angka ilustrasi, hari kalender, tanggal dalam April). Lama dihitung sebagai selisih tanggal.

| Pekerjaan | Jenis | Masuk | Mulai | Produksi | Lead time | Cycle time |
| --- | --- | --- | --- | --- | --- | --- |
| Total pesanan salah | Perbaikan | 1 | 1 | 2 | 1 | 1 |
| Cari nama pembeli | Fitur | 1 | 3 | 8 | 7 | 5 |
| Perbarui pustaka | Perawatan | 2 | 9 | 10 | 8 | 1 |
| Cetak nota terpotong | Perbaikan | 4 | 4 | 6 | 2 | 2 |
| Status dibayar sebagian | Fitur | 3 | 8 | 19 | 16 | 11 |
| Unduh daftar pesanan | Fitur | 7 | 11 | 23 | 16 | 12 |
| Tanggal kirim kosong | Perbaikan | 10 | 10 | 11 | 1 | 1 |
| Pesan galat saat simpan | Perbaikan | 14 | 15 | 17 | 3 | 2 |
| Ringkasan harian | Fitur | 8 | 16 | 28 | 20 | 12 |
| Cadangan data | Perawatan | 15 | 22 | 24 | 9 | 2 |

### Langkah 1: urutkan dan hitung

```
Lead time terurut  : 1, 1, 2, 3, 7, 8, 9, 16, 16, 20
Rata-rata          = 83 / 10 = 8,3 hari
Median             = 7,5 hari
Persentil 85       = data ke-9 = 16 hari

Cycle time terurut : 1, 1, 1, 2, 2, 2, 5, 11, 12, 12
Rata-rata          = 49 / 10 = 4,9 hari
Median             = 2 hari
Persentil 85       = data ke-9 = 12 hari
```

Selisih rata-rata keduanya adalah 3,4 hari. Itulah waktu rata-rata pekerjaan menunggu di antrean sebelum ada yang menyentuhnya.

### Langkah 2: kelompokkan

```
Perbaikan : [1, 1, 2, 3]  median 1,5 hari
Fitur     : [7, 16, 16, 20]  median 16 hari
Perawatan : [8, 9]  median 8,5 hari
```

Satu median untuk semuanya menyembunyikan dua pola. Perbaikan cepat sampai. Fitur memakan jauh lebih lama. Kalau pengguna meminta fitur dan dijawab dengan median gabungan, janjinya hampir pasti meleset. Kelompok Perawatan hanya berisi dua data, terlalu sedikit untuk disimpulkan apa pun.

### Langkah 3: baca yang paling lambat

Raka membaca tiga pekerjaan dengan lead time terpanjang: Ringkasan harian, Unduh daftar pesanan, dan Status dibayar sebagian. Ketiganya fitur. Pada masing-masing ia menanyakan tiga hal: kapan pertama kali menunggu, menunggu apa, dan apakah ukurannya bisa dipecah menjadi bagian yang sudah berguna sendiri. Misalnya, unduhan bisa dirilis lebih dulu tanpa filter status. Memecah pekerjaan sah selama tiap bagian bisa dirasakan pengguna; memecah menjadi serpihan tanpa guna hanya memoles angka.

### Langkah 4: perkirakan WIP

Jumlah seluruh cycle time adalah 49 hari-pekerjaan. Dibagi 30 hari April, rata-rata pekerjaan aktif sekitar 1,6. Angka ini hanya perkiraan: ia mengabaikan pekerjaan yang dimulai pada bulan sebelumnya atau belum selesai di akhir bulan. Karena itu, hitungan dari papan harian, bila ada, lebih baik. Bila perkiraan dan papan berbeda jauh, cari pekerjaan yang tidak tercatat, biasanya permintaan yang masuk lewat pesan pribadi.

### Langkah 5: putuskan satu hal

Antrean sebelum mulai paling panjang pada fitur dan perawatan. Raka memilih percobaan: setiap Senin antrean diurutkan, dan paling banyak satu fitur aktif pada satu waktu sampai selesai. Ukuran berhasil: median cycle time fitur turun dalam dua bulan. Metrik pengaman: waktu perbaikan cacat yang memblokir pengguna tidak boleh memanjang, dan rilis gagal tidak boleh naik.

Ia juga menulis apa yang akan membuatnya berubah pikiran: kalau fitur selesai lebih cepat tetapi permintaan menunggu jauh lebih lama di antrean, lead time dari sudut pengguna tidak membaik. Itu sebabnya lead time dan cycle time dilihat bersama.

## 8.14 Memulai dari Nol dalam Empat Minggu

| Minggu | Yang dilakukan | Hasil |
| --- | --- | --- |
| 1 | Sepakati arti masuk, mulai, selesai, gagal; buat tabel | Satu halaman definisi |
| 2 | Catat semua pekerjaan dan rilis, tanpa mengubah cara kerja | Catatan pertama |
| 3 | Lanjutkan mencatat; lihat umur pekerjaan dua kali seminggu | Daftar yang macet |
| 4 | Hitung median, persentil 85, throughput; tinjauan pertama | Garis dasar dan satu percobaan |

Empat minggu memberi data yang sedikit. Perlakukan hasilnya sebagai garis dasar sementara, bukan kebenaran. Kesalahan yang sering terjadi di minggu pertama adalah ingin mengukur semuanya sekaligus. Kalau pencatatan memakan lebih dari beberapa menit sehari, sederhanakan.

Tunjuk satu orang yang memastikan tabel terisi, tetapi setiap orang mengisi pekerjaannya sendiri saat statusnya berubah. Mengisi belakangan dari ingatan menghasilkan tanggal yang rapi dan salah. Bila terpaksa merekonstruksi, tandai barisnya.

Setelah tiga bulan, tanyakan: keputusan apa yang berubah karena angka ini? Kalau tidak ada satu pun, hentikan sebagian pencatatan atau ganti pertanyaannya. Pengukuran punya biaya, dan tidak semua yang bisa dihitung perlu dihitung.

## 8.15 Metrik untuk Usaha Kecil di Luar Software

Cara pikir aliran berlaku juga untuk pabrik lilin, walau ukurannya berbeda. Pesanan khusus Pelita Jaya bisa diukur dari diterima sampai dikirim; "rilis gagal" mirip dengan batch yang ditolak atau dikembalikan; waktu pemulihan mirip waktu sampai pelanggan mendapat pengganti. Mutu produksi sudah dibahas di OPS2 dan produktivitas di OPS4 bab 2, jadi tidak perlu membuat sistem baru. Yang bisa ditiru dari bab ini adalah kebiasaan menghitung dengan median, menampilkan pembagi, dan menghubungkan angka dengan satu percobaan perbaikan.

Hati-hati: takaran dan proses yang dipegang ayah dalam keluarga bukan sekadar variabel untuk dipercepat. Mengukur lamanya sebuah langkah tanpa memahami alasannya bisa membuang langkah yang menjaga mutu. Tanyakan dulu, ukur kemudian.

## 8.16 Studi Kasus

### Kasus 1: Rilis Jumat yang selalu panjang

Studio Kanvas merilis sekali seminggu, setiap Jumat sore, sekaligus semua perubahan. Dalam dua bulan ada 8 rilis dan 3 kegagalan. Ketika gagal, sulit mengetahui perubahan mana yang bermasalah, dan pemulihan memakan 3 jam, kadang sampai malam.

Bayu mengusulkan rilis lebih sering dengan perubahan lebih kecil, disertai langkah pembatalan yang sudah dicoba. Setelah dua bulan: 24 rilis, 4 kegagalan, pemulihan median 40 menit.

```
Sebelum : 3 / 8  = 37,5%
Sesudah : 4 / 24 = 16,7%
```

Jumlah kegagalan bertambah dari 3 ke 4, tetapi tingkatnya turun dan pemulihan jauh lebih cepat. Raka tidak menyimpulkan terlalu jauh: datanya masih sedikit, dan jenis pekerjaan bulan-bulan itu mungkin berbeda. Ia meneruskan cara baru sambil memantau tiga bulan.

### Kasus 2: Angka yang terlalu bagus

Seorang pemilik usaha meminta "lead time harus di bawah dua hari" dan mengaitkannya dengan bonus. Dalam sebulan, lead time turun drastis. Pekerjaan ternyata dipecah menjadi serpihan: tombol tanpa fungsi ditandai selesai, dan fungsinya menjadi tugas lain. Keluhan pengguna tidak berkurang.

Masalahnya bukan pada orang yang merespons target dengan cara yang masuk akal bagi mereka, melainkan pada target yang dipasang sendirian dan dikaitkan dengan uang. Perbaikannya: hapus kaitan bonus, definisikan selesai sebagai pengguna bisa merasakan, tambahkan ukuran hasil sebagai pengimbang, dan bicarakan tujuan bersama. Perlu juga mengakui kepada tim bahwa targetnya keliru; itu memulihkan kepercayaan.

### Kasus 3: Jawaban untuk pelanggan penting

Sebuah toko besar, pengguna Kanvas Pesanan, meminta penyesuaian laporan dan bertanya kapan jadi. Raka punya data: untuk pekerjaan ukuran sedang, median 6 hari, persentil 85 sebesar 12 hari (dari 14 pekerjaan).

Ia menjawab: "Kemungkinan besar dalam dua minggu, sering lebih cepat. Kalau ada hal yang mengubah perkiraan, saya kabari paling lambat di akhir minggu pertama." Ia tidak menjanjikan enam hari, karena separuh pekerjaan memakan lebih lama daripada median. Data membantu berkata jujur dan tetap meyakinkan, sejalan dengan cara berkomitmen di bab 2.

## 8.17 Kesalahan Umum

- **Hanya melaporkan rata-rata.** Satu pekerjaan sangat lama mengaburkan gambar.
- **Definisi berubah-ubah** sehingga tren tidak berarti.
- **Menghitung jam dan baris kode** sebagai produktivitas.
- **Mengejar kecepatan tanpa metrik mutu.**
- **Menilai orang** dengan metrik sistem.
- **Persentase tanpa pembagi** pada data sedikit.
- **Bereaksi terhadap satu titik** seolah tren.
- **Mengukur banyak hal, tidak mengubah apa pun.**
- **Menghapus kejadian buruk** dari catatan agar angka rapi. Ini memalsukan data dan merugikan tim sendiri.
- **Membandingkan tim atau usaha lain** tanpa definisi yang sama.
- **Melupakan hasil bagi pengguna.** Cepat mengirim hal yang salah tetap salah.

## Rangkuman

Metrik delivery menjawab tiga pertanyaan: seberapa cepat, seberapa aman, dan seberapa cepat pulih. Tetapkan titik mulai dan selesai secara tertulis. Baca sebaran dengan median dan persentil, bukan hanya rata-rata, lalu periksa ekornya. Empat metrik umum (lead time perubahan, frekuensi rilis, tingkat kegagalan, waktu pemulihan) dibaca berpasangan antara kecepatan dan kestabilan.

Hukum Little menunjukkan bahwa dengan throughput tetap, mengurangi WIP memendekkan lead time rata-rata. Efisiensi aliran menunjukkan bahwa waktu tunggu sering jauh lebih besar daripada waktu kerja. Pada data sedikit, tampilkan pembagi dan lihat tren. Jangan menjadikan metrik target perorangan atau dasar bonus. Hubungkan dengan hasil bagi pengguna, dan akhiri setiap tinjauan dengan satu atau dua percobaan yang punya pemilik, tanggal, dan metrik pengaman.

## Glosarium

- **Lead time permintaan**: waktu dari permintaan diterima sampai bisa dipakai.
- **Cycle time**: waktu dari mulai dikerjakan sampai selesai.
- **Lead time perubahan**: waktu dari commit sampai produksi.
- **Frekuensi rilis**: jumlah rilis ke produksi per satuan waktu.
- **Tingkat kegagalan rilis**: bagian rilis yang menimbulkan masalah menurut definisi yang ditetapkan.
- **Waktu pemulihan**: lama dari kegagalan sampai layanan pulih.
- **Median**: nilai tengah data terurut.
- **Persentil**: nilai yang tidak dilampaui sekian persen data.
- **WIP**: pekerjaan yang sedang berjalan.
- **Throughput**: jumlah pekerjaan selesai per satuan waktu.
- **Efisiensi aliran**: bagian lead time yang dipakai bekerja aktif.
- **Metrik pengaman**: ukuran yang tidak boleh memburuk saat mengejar perbaikan.
- **Hukum Goodhart**: ukuran yang dijadikan target cenderung kehilangan nilainya sebagai ukuran.

## Soal Latihan

### A. Konsep

1. Jelaskan perbedaan lead time permintaan, cycle time, dan lead time perubahan. Mengapa penting menuliskan titik mulai dan selesai?
2. Mengapa median dan persentil lebih berguna daripada rata-rata untuk menjawab pertanyaan "kapan jadi"?
3. Mengapa metrik kecepatan harus dibaca bersama metrik kestabilan?
4. Apa bahaya mengaitkan metrik delivery dengan bonus individu?
5. Apa yang dikatakan efisiensi aliran yang rendah, dan apa yang tidak dikatakannya?

### B. Hitungan dan Penerapan

6. Lead time (hari) untuk 12 pekerjaan: 2, 3, 3, 4, 4, 5, 6, 6, 7, 10, 14, 32. Hitung rata-rata, median, dan persentil 85 dengan cara pada bab ini. Kalimat apa yang akan kamu katakan kepada pengguna?
7. Dalam enam minggu ada 18 rilis, 3 gagal, dengan lama pemulihan 20, 50, dan 140 menit. Hitung frekuensi rilis per minggu, tingkat kegagalan, dan median pemulihan. Berapa tingkat kegagalan bila satu rilis lagi gagal tanpa menambah jumlah rilis?
8. Tim punya WIP rata-rata 12 dan throughput 4 per minggu. Berapa lead time rata-rata? Bila ingin lead time rata-rata 2 minggu dengan throughput sama, berapa batas WIP? Sebutkan satu asumsi yang harus benar.
9. Satu pekerjaan: aktif 1,5 hari, menunggu klarifikasi 4 hari, menunggu tinjauan 3 hari, menunggu rilis 1,5 hari. Hitung lead time dan efisiensi aliran. Bila menunggu tinjauan dipangkas menjadi 0,5 hari, berapa keduanya?
10. Rilis gagal memakan 3 jam pemulihan dan 4 jam perbaikan ulang, tarif Rp150 ribu per jam, rata-rata 4 rilis gagal per bulan. Pengujian otomatis memakan 40 jam dan diperkirakan mengurangi kegagalan seperempat. Hitung biaya kegagalan sebulan, penghematan, dan waktu balik modal. Sebutkan dua hal yang tidak tercakup.

### C. Kasus

11. Pemilik sebuah usaha software meminta papan peringkat mingguan berisi jumlah tiket tertutup per orang, ditampilkan di ruang kerja. Tanggapi usul ini dan tawarkan alternatif yang menjawab kekhawatiran pemilik tentang "apakah tim bekerja".
12. Lead time perubahan sebuah tim turun dari 4 hari ke 1 hari dalam dua bulan, tetapi tingkat kegagalan naik dari 1 dari 10 menjadi 6 dari 25, dan keluhan pengguna bertambah. Diagnosis apa yang akan kamu lakukan, data apa yang kamu minta, dan langkah sementara apa yang kamu ambil?

## Tugas Lapangan: Papan Aliran Empat Minggu

1. Pilih aliran nyata: permintaan perbaikan software, atau pesanan khusus di pabrik.
2. Tulis definisi: apa yang dianggap masuk, mulai, selesai, dan gagal.
3. Catat semua pekerjaan selama minimal dua minggu; lebih baik empat. Bila ada catatan lama yang bisa dipercaya, pakai, tetapi tandai mana yang direkonstruksi dari ingatan.
4. Hitung median, persentil 85, WIP rata-rata, dan throughput. Tulis pembaginya.
5. Pilih satu pekerjaan lambat dan petakan waktu aktif serta menunggu.
6. Tentukan satu percobaan dengan pemilik, durasi, ukuran berhasil, dan metrik pengaman.
7. Sampaikan kepada orang yang terlibat bahwa catatan ini untuk memperbaiki alur, bukan menilai orang. Minta pendapat mereka sebelum mengubah cara kerja, terlebih bila menyangkut proses yang dipegang anggota keluarga.

Waktu yang wajar: empat jam kerja efektif, tersebar selama periode pencatatan.

## Bacaan Lanjutan

- Nicole Forsgren, Jez Humble, dan Gene Kim, *Accelerate*. Dasar metrik DORA dan bukti di baliknya.
- Jez Humble dan David Farley, *Continuous Delivery*. Cara membuat rilis kecil dan bisa dibatalkan.
- Donald G. Reinertsen, *The Principles of Product Development Flow*. Antrean dan ukuran batch dalam pengembangan produk.
- Daniel S. Vacanti, *Actionable Agile Metrics for Predictability*. Membaca sebaran waktu dan perkiraan berbasis data.
- Dominica DeGrandis, *Making Work Visible*. Pencuri waktu dan cara memperlihatkan antrean.
- Douglas W. Hubbard, *How to Measure Anything*. Cara mengukur hal yang tampak sulit diukur.
