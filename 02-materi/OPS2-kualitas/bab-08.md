# Bab 8. Eksperimen Formulasi

> OPS2 Manajemen Kualitas dan Perbaikan Proses. Bab ini mengajarkan cara menguji suhu, takaran, dan waktu pendinginan secara terkontrol, sehingga pengetahuan yang selama ini berupa "biasanya begini" menjadi bukti yang bisa diwariskan. Siapkan spreadsheet dan buku batch.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan coba-coba dari eksperimen terkontrol.
2. Memilih faktor, level, dan respons yang bisa diukur.
3. Menyusun desain faktorial dua level dengan replikasi, pengacakan, dan blok.
4. Menghitung efek utama dan interaksi, serta menilai apakah efek itu lebih besar dari variasi antar batch.
5. Menjalankan uji konfirmasi sebelum mengubah resep induk.
6. Menimbang manfaat mutu terhadap biaya, kapasitas, dan keselamatan.
7. Menjalankan eksperimen bersama orang yang paling tahu prosesnya, tanpa merendahkan pengalamannya.

## Cara Belajar Bab Ini

Perkiraan dua sampai tiga minggu. Baca 8.1 sampai 8.5, lalu hitung ulang efek pada contoh 8.6 dengan tangan sekali sebelum memakai spreadsheet. Kamu sudah mengenal eksperimen dan interaksi di C05 bab 6, serta uji hipotesis di C05 bab 5. Bab ini memakai dasar tersebut untuk lantai produksi.

Peringatan penting. **Semua angka, level, dan hasil di bab ini adalah angka ilustrasi terpisah dari Pabrik Lilin Pelita Jaya yang fiktif.** Ini bukan resep dan bukan anjuran suhu. Parafin yang dipanaskan bisa terbakar dan menyebabkan luka bakar berat. Batas suhu harus berasal dari lembar data keselamatan (safety data sheet, SDS) pemasok bahanmu dan pengalaman orang yang paham proses. Jangan pernah menguji di luar batas itu.

## 8.1 Dari Coba-coba ke Eksperimen

Hampir setiap pabrik keluarga sudah "bereksperimen". Cuaca panas, takaran diubah sedikit. Pemasok ganti, waktu dingin ditambah. Lalu hasilnya diingat. Masalahnya, ingatan cenderung menyimpan yang dramatis dan melupakan yang biasa.

Bayangkan Pak Hasan berkata, "Kalau dituang lebih panas, retaknya berkurang." Mungkin benar. Tetapi saat ia mencobanya, apakah cetakannya sama? Ruangannya sama dinginnya? Parafinnya dari karung yang sama? Kalau tiga hal berubah bersamaan, kita tidak tahu mana yang bekerja.

**Eksperimen terkontrol** adalah percobaan yang sengaja mengubah satu atau beberapa hal, menjaga hal lain tetap, mengukur hasil dengan cara yang disepakati lebih dulu, dan mengulang cukup kali untuk membedakan pengaruh dari kebetulan.

| Aspek | Coba-coba | Eksperimen terkontrol |
|---|---|---|
| Yang diubah | Apa saja yang terpikir | Dipilih sebelumnya |
| Ukuran hasil | "Kelihatannya bagus" | Definisi dan alat ukur tertulis |
| Urutan | Sesuai kesempatan | Diacak |
| Ulangan | Sekali | Direncanakan |
| Keputusan | Setelah melihat hasil | Aturannya ditulis sebelum mulai |
| Catatan | Di kepala | Di lembar yang bisa dibaca penerus |

Posisi eksperimen dalam siklus perbaikan: di PDCA dan DMAIC (bab 6), eksperimen adalah cara menguji dugaan akar masalah yang kamu susun dengan fishbone dan 5 Why (bab 5), memakai data cacat yang dikumpulkan seperti di bab 3.

### Kapan belum perlu eksperimen

Eksperimen memakan bahan, waktu, dan perhatian. Jangan memakainya untuk hal berikut.

- Penyebabnya sudah jelas, misalnya termometer rusak. Perbaiki saja.
- Prosesnya belum stabil. Kalau control chart (bab 4) menunjukkan sinyal khusus, cari dan hilangkan dulu, karena gangguan itu akan mengacaukan hasil.
- Alat ukurnya tidak bisa dipercaya. Timbangan yang meleset atau definisi cacat yang berbeda antar orang membuat data tidak berarti.
- Kamu tidak akan mengubah apa pun, apa pun hasilnya.

### Catatan lama bukan pengganti eksperimen

Mungkin kamu berpikir, "Buku batch sudah berisi puluhan baris. Kenapa tidak dianalisis saja?" Catatan lama memang berharga. Ia bisa menunjukkan pola, misalnya retak lebih sering di bulan hujan, dan pola itu bahan dugaan yang bagus. Tetapi ia disebut **data observasi**: tidak ada yang mengatur siapa mendapat setelan apa.

Contohnya begini. Buku batch menunjukkan batch dengan pendinginan lama lebih sering cacat. Apakah pendinginan lama merusak lilin? Belum tentu. Bisa jadi Pak Hasan sengaja mendinginkan lebih lama justru ketika melihat hasil tuangannya kurang bagus. Sebabnya terbalik: firasat akan cacat membuat pendinginan diperlama.

Data observasi juga sering tidak berisi variasi yang kamu butuhkan. Kalau suhu tuang selalu sama selama setahun, catatan itu tidak bisa memberi tahu apa yang terjadi pada suhu lain. Jadi urutannya: pakai catatan lama untuk memilih dugaan, lalu pakai eksperimen untuk mengujinya. Setelah eksperimen selesai, lanjutkan mencatat, karena catatan itulah yang akan memberi tahu kalau hasilnya tidak lagi bertahan.

Satu hal lagi yang membuat catatan lama menipu adalah **regresi ke rata-rata**. Orang biasanya mengubah sesuatu setelah minggu yang sangat buruk. Minggu berikutnya cenderung lebih baik dengan sendirinya, karena minggu yang ekstrem jarang terulang, dan perubahan itu mendapat pujian yang belum tentu pantas. Pembanding yang dijalankan bersamaan dan urutan yang diundi melindungimu dari jebakan ini.

## 8.2 Faktor, Level, dan Respons

### Faktor

**Faktor** adalah hal yang sengaja kamu ubah. **Level** adalah nilai faktor yang diuji. Untuk lilin, calon faktor yang sering muncul:

| Kelompok | Contoh faktor |
|---|---|
| Suhu | Suhu tuang, suhu cetakan sebelum tuang, suhu saat pewarna dan pewangi masuk |
| Takaran | Persentase aditif, gram pewarna per kg, ukuran sumbu |
| Waktu | Lama aduk, waktu pendinginan sebelum dilepas, jeda antar tuang kedua |
| Cara | Kecepatan tuang, posisi cetakan, penutup saat dingin |

Jangan menguji semuanya. Pilih dua atau tiga yang paling dicurigai dari analisis akar masalah. Diskusikan dengan orang yang menjalankan proses. Dugaan Pak Hasan adalah sumber terbaik untuk daftar awal.

### Level

Untuk uji awal, dua level per faktor biasanya cukup: **rendah** (ditulis −) dan **tinggi** (ditulis +). Pilih level dengan tiga syarat:

1. Keduanya aman dan berada dalam batas SDS serta praktik yang sudah terbukti.
2. Cukup berjauhan supaya pengaruhnya bisa terlihat di atas variasi sehari-hari.
3. Cukup dekat dengan cara sekarang supaya hasilnya bisa dipakai.

Level yang terlalu rapat sering menghasilkan kesimpulan "tidak ada pengaruh" padahal pengaruhnya ada tetapi tertutup gangguan. Level yang terlalu lebar bisa berbahaya atau menghasilkan produk yang mustahil dijual.

### Respons

**Respons** adalah hasil yang diukur. Kembali ke spesifikasi dari bab 2: berat, warna, bentuk, waktu nyala. Contoh respons:

| Respons | Cara mengukur | Catatan |
|---|---|---|
| Batang cacat permukaan per batch | Hitung dengan foto contoh batas (bab 3) | Mudah, tetapi butuh banyak batang |
| Kedalaman cekungan atas (mm) | Penggaris atau jangka sorong di titik yang sama | Angka kontinu, lebih peka |
| Berat jadi (gram) | Timbangan yang sama | Cek timbangan sebelum mulai |
| Waktu nyala (menit) | Uji bakar dengan prosedur tetap | Lama dan harus diawasi |
| Skor warna 1 sampai 5 | Dibandingkan contoh induk di cahaya yang sama | Dinilai dua orang |

Data kontinu, seperti milimeter atau gram, biasanya memberi informasi lebih banyak per batch daripada data ya atau tidak. Kalau bisa, catat keduanya.

Tentukan satu **respons utama** sebelum mulai, plus satu atau dua **respons penjaga**. Contoh: utama cacat permukaan, penjaga waktu nyala dan bentuk nyala. Formula yang menghasilkan permukaan mulus tetapi menyala buruk bukan perbaikan.

Catatan uji bakar: lakukan di permukaan tahan panas, jauh dari bahan mudah terbakar, **tidak pernah ditinggal**, dengan penutup atau alat pemadam yang sesuai di dekatnya.

## 8.3 Mengapa Bukan Satu Faktor Sekali

Cara intuitif adalah **one factor at a time** (OFAT): ubah suhu saja, pilih yang terbaik, lalu ubah takaran saja. Untuk percobaan kecil yang hati-hati ini tidak salah, dan di OPS1 bab 5 kamu disarankan memulai begitu. Tetapi ada dua kelemahan.

Pertama, OFAT tidak bisa melihat **interaksi**, yaitu ketika pengaruh satu faktor bergantung pada level faktor lain. Misalnya suhu tuang tinggi membantu hanya kalau pendinginan lama.

Kedua, OFAT boros. Setiap batch hanya dipakai menjawab satu pertanyaan.

**Desain faktorial** (factorial design) menguji semua kombinasi level. Dengan k faktor dua level, jumlah kombinasinya 2 pangkat k.

```
2 faktor: 2 x 2     = 4 kombinasi
3 faktor: 2 x 2 x 2 = 8 kombinasi
4 faktor:             16 kombinasi
```

Keuntungannya: **setiap batch dipakai untuk menghitung setiap efek**. Pada desain 3 faktor dengan 16 batch, efek suhu dihitung dari 8 batch suhu tinggi dibandingkan 8 batch suhu rendah, dan batch yang sama dipakai lagi untuk efek takaran.

Kalau faktor lebih dari empat, ada **fractional factorial**, yang hanya menjalankan sebagian kombinasi dengan risiko sebagian efek tercampur. Untuk usaha kecil, lebih sehat menyaring kandidat lewat diskusi dan data cacat, lalu menguji dua atau tiga faktor secara penuh.

## 8.4 Menjaga Keadilan: Replikasi, Acak, Blok, Kontrol

### Replikasi

**Replikasi** berarti mengulang seluruh kombinasi dengan batch baru, mulai dari menimbang. Sepuluh pengukuran dari satu panci bukan sepuluh replikasi, karena semuanya membawa kesalahan yang sama. Tanpa replikasi, kamu tidak tahu seberapa besar hasil berayun dengan sendirinya.

Aturan praktis yang dikenal sebagai rumus Lehr memberi perkiraan kasar jumlah pengamatan per kelompok yang dibandingkan, untuk daya uji sekitar 80% pada taraf 5% dua sisi:

```
n per kelompok = 16 x (s / d) pangkat 2
s = simpangan baku antar batch
d = perbedaan terkecil yang penting bagimu
```

Contoh ilustrasi: s = 1,41 cacat per batch dan d = 2 cacat.

```
n = 16 x (1,41 x 1,41) / (2 x 2) = 8 batch per kelompok
```

Jadi desain 16 batch (8 per level) cukup untuk mendeteksi efek sebesar 2 cacat. Nilai s didapat dari catatan batch beberapa minggu terakhir. Kalau belum ada, jalankan lima batch dengan cara biasa lebih dulu.

### Pengacakan

**Randomisasi** berarti urutan batch diundi. Tanpa undian, kombinasi "suhu tinggi" bisa saja selalu dikerjakan sore hari ketika ruangan hangat. Gunakan fungsi acak di spreadsheet:

```
kolom A: daftar 16 batch
kolom B: =RAND()
urutkan baris berdasarkan kolom B, lalu bekukan urutannya (salin sebagai nilai)
```

### Blok

Ada gangguan yang tidak bisa dihilangkan tetapi bisa dikenali: hari berbeda, karung parafin berbeda, orang berbeda. **Blocking** membagi eksperimen menjadi kelompok sehingga setiap blok berisi campuran seimbang dari semua kombinasi. Untuk dua replikasi, cara paling sederhana: replikasi pertama di minggu pertama sebagai blok 1, replikasi kedua di minggu kedua sebagai blok 2, masing-masing diacak sendiri.

Ringkasnya: **blok yang bisa kamu kenali, acak sisanya**.

### Hal yang dijaga tetap

Tulis daftar hal yang tidak boleh berubah selama eksperimen: pemasok dan lot bahan, cetakan, panci, termometer, ukuran batch, orang yang menuang, lokasi pendinginan, dan cara memeriksa. Kalau salah satu terpaksa berubah, catat.

Ada juga **noise factor**, gangguan yang tidak bisa kamu kendalikan di produksi sehari-hari, seperti suhu dan kelembapan ruangan. Catat tiap batch. Formula yang baik bukan hanya bagus di hari yang ideal, tetapi tahan terhadap gangguan itu. Gagasan proses yang tahan gangguan ini dikenal sebagai **robust design**, yang banyak dikaitkan dengan Genichi Taguchi.

### Pemeriksa buta

Kalau memungkinkan, pemeriksa cacat tidak tahu kombinasi batch yang diperiksa (**blinding**). Beri batch kode acak, simpan daftar artinya terpisah. Orang yang berharap suhu tinggi menang cenderung lebih longgar terhadap batch suhu tinggi, tanpa sengaja.

### Periksa alat ukur dan definisi lebih dulu

Eksperimen tidak bisa lebih teliti daripada alat ukurnya. Sebelum batch pertama, lakukan tiga pemeriksaan singkat.

1. **Timbangan.** Timbang benda dengan berat yang diketahui, misalnya anak timbang, di awal dan akhir hari. Catat selisihnya. Pakai timbangan yang sama untuk semua batch.
2. **Termometer.** Pastikan jenisnya sesuai rentang kerja dan cara membacanya sama: kedalaman celup, posisi, dan saat membaca. Kalau dua termometer menunjukkan angka berbeda, pilih satu dan minta saran cara mengeceknya sebelum dipakai untuk urusan keselamatan.
3. **Penilaian cacat.** Minta dua orang menilai batang yang sama secara terpisah, lalu bandingkan.

Contoh pemeriksaan ketiga pada 30 batang (ilustrasi terpisah):

| | Penilai 2: cacat | Penilai 2: baik |
|---|---|---|
| Penilai 1: cacat | 8 | 3 |
| Penilai 1: baik | 1 | 18 |

```
sepakat = (8 + 18) / 30 = 87%
```

Empat batang diperdebatkan. Lihat keempatnya bersama, temukan bagian definisi yang kabur (misalnya seberapa dalam cekungan baru dianggap cacat), lalu tambahkan foto batas ke lembar definisi dari bab 3. Persentase sepakat bisa menipu kalau hampir semua batang baik, karena dua orang yang selalu menjawab "baik" juga tampak sangat sepakat. Karena itu lihat terutama batang yang dinilai cacat oleh salah satunya: di sini 8 dari 12 disepakati.

Lakukan pemeriksaan ini sebelum eksperimen. Mengubah definisi di tengah jalan membuat batch awal dan akhir tidak bisa dibandingkan.

### Lembar data batch

Siapkan satu baris per batch sebelum mulai, dengan kolom kosong yang tinggal diisi. Kolom yang berguna:

| Kolom | Isi |
|---|---|
| Kode batch | Kode acak, tanpa petunjuk kombinasi |
| Urutan dan blok | Nomor urut hasil undian dan minggu ke berapa |
| Setelan rencana | Level A, B, C |
| Setelan nyata | Angka yang benar-benar terbaca saat proses |
| Kondisi | Cuaca, jam, penuang, lot bahan |
| Hasil | Jumlah cacat per jenis, berat, catatan |
| Kejadian tak biasa | Misalnya listrik padam atau cetakan bocor |

Kolom "setelan nyata" penting. Kalau rencana suhu tinggi ternyata meleset, kamu perlu tahu. Jangan menulis ulang angka rencana seolah-olah itu yang terjadi. Data mentah juga jangan dihapus. Kalau sebuah batch harus dikeluarkan, coret dengan alasan tertulis, misalnya cetakan bocor, lalu ulangi kombinasi itu.

## 8.5 Menulis Rencana Sebelum Mulai

Satu halaman cukup. Isinya disepakati sebelum batch pertama.

```
EKSPERIMEN E-01  LP-80 merah: cacat permukaan
Masalah        : sekitar seperempat batang punya cacat permukaan
Pertanyaan     : apakah suhu tuang, kadar aditif, dan lama dingin berpengaruh?
Faktor         : A suhu tuang (-/+), B kadar aditif (-/+), C lama dingin (-/+)
Level          : ditetapkan Pak Hasan dalam batas SDS, tertulis di lampiran
Respons utama  : batang cacat per 40 batang
Penjaga        : waktu nyala 3 batang per batch, berat rata-rata
Desain         : 2x2x2, 2 replikasi (2 blok), 16 batch, urutan acak
Dijaga tetap   : lot bahan, cetakan, penuang, lokasi dingin
Aturan putus   : ubah resep hanya bila efek >= 2 cacat dan lolos uji konfirmasi
Berhenti bila  : ada bahaya, suhu di luar rentang, atau alat rusak
Penanggung jawab: Dina (catatan), Pak Hasan (proses dan keselamatan)
```

Baris "aturan putus" melindungimu dari godaan mengubah kriteria setelah melihat hasil. Baris "berhenti bila" menegaskan bahwa keselamatan lebih tinggi daripada kelengkapan data.

Hitung juga biayanya. Ilustrasi: 16 batch x 40 batang = 640 batang. Kalau sebagian besar yang lolos masih bisa dijual, biaya nyatanya lebih kecil daripada total bahan. Batang yang belum lulus uji bakar jangan dijual.

## 8.6 Contoh Lengkap: Tiga Faktor di Pelita Jaya

Semua angka berikut ilustrasi terpisah. Faktor: A suhu tuang, B kadar aditif, C lama pendinginan sebelum dilepas. Tiap batch 40 batang. Respons: jumlah batang cacat permukaan (retak, cekungan, bercak sesuai definisi bab 3). Makin kecil makin baik. Cara Pak Hasan sekarang adalah semua level rendah.

Notasi standar untuk kombinasi: huruf kecil berarti faktor itu di level tinggi. (1) berarti semua rendah.

| Kombinasi | A | B | C | Replikasi 1 | Replikasi 2 | Rata-rata |
|---|---|---|---|---|---|---|
| (1) | − | − | − | 10 | 12 | 11 |
| a | + | − | − | 8 | 10 | 9 |
| b | − | + | − | 11 | 9 | 10 |
| ab | + | + | − | 7 | 9 | 8 |
| c | − | − | + | 10 | 8 | 9 |
| ac | + | − | + | 2 | 4 | 3 |
| bc | − | + | + | 7 | 9 | 8 |
| abc | + | + | + | 1 | 3 | 2 |

### Efek utama

**Efek utama** (main effect) sebuah faktor adalah rata-rata respons saat faktor itu tinggi dikurangi rata-rata saat rendah.

```
efek A = rata-rata (a, ab, ac, abc) - rata-rata ((1), b, c, bc)
       = (9 + 8 + 3 + 2)/4 - (11 + 10 + 9 + 8)/4
       = 5,5 - 9,5 = -4,0

efek B = (10 + 8 + 8 + 2)/4 - (11 + 9 + 9 + 3)/4
       = 7,0 - 8,0 = -1,0

efek C = (9 + 3 + 8 + 2)/4 - (11 + 9 + 10 + 8)/4
       = 5,5 - 9,5 = -4,0
```

Tanda negatif berarti cacat berkurang. Suhu tinggi mengurangi rata-rata 4 cacat per 40 batang, pendinginan lebih lama juga 4, dan aditif lebih banyak hanya 1.

### Interaksi

Untuk interaksi dua faktor, buat kolom tanda hasil perkalian tanda keduanya. Interaksi AC positif bila A dan C sama tandanya.

```
AC = rata-rata ((1), b, ac, abc) - rata-rata (a, ab, c, bc)
   = (11 + 10 + 3 + 2)/4 - (9 + 8 + 9 + 8)/4
   = 6,5 - 8,5 = -2,0

AB = (11 + 8 + 9 + 2)/4 - (9 + 10 + 3 + 8)/4 = 7,5 - 7,5 = 0
BC = (11 + 9 + 8 + 2)/4 - (10 + 8 + 9 + 3)/4 = 7,5 - 7,5 = 0
```

Interaksi ketiganya (ABC) pada data ini juga 0.

Interaksi lebih mudah dipahami lewat tabel dua arah, dirata-rata atas faktor B.

| | C rendah (dingin singkat) | C tinggi (dingin lama) | Pengaruh C |
|---|---|---|---|
| A rendah (suhu rendah) | 10,5 | 8,5 | −2 |
| A tinggi (suhu tinggi) | 8,5 | 2,5 | −6 |
| Pengaruh A | −2 | −6 | |

Artinya: menaikkan suhu saja mengurangi 2 cacat, memperlama pendinginan saja mengurangi 2 cacat, tetapi melakukan keduanya mengurangi 8. Kalau dijumlahkan sendiri-sendiri, orang akan mengira hasilnya hanya 4. Peneliti OFAT yang mencoba satu per satu dari cara sekarang akan melihat perbaikan kecil dua kali dan mungkin menyimpulkan keduanya "tidak seberapa".

## 8.7 Apakah Efek Itu Nyata?

Angka efek tidak cukup. Batch dengan resep identik pun berbeda hasilnya. Bandingkan efek dengan variasi antar replikasi.

### Simpangan baku gabungan

Untuk dua pengamatan per kombinasi, varians tiap kombinasi adalah selisih kuadrat dibagi 2. Semua pasangan di tabel berselisih 2.

```
varians tiap kombinasi = 2 x 2 / 2 = 2
varians gabungan (rata-rata 8 kombinasi) = 2
simpangan baku gabungan = akar 2 = 1,41
```

### Galat baku efek

```
galat baku efek = akar (4 x varians gabungan / N)
N = jumlah seluruh batch
                = akar (4 x 2 / 16) = 0,71
```

Derajat bebas untuk galat adalah jumlah batch dikurangi jumlah kombinasi: 16 − 8 = 8. Nilai t kritis dua sisi 95% untuk derajat bebas 8 adalah 2,306 (di Excel, =T.INV.2T(0,05;8), sesuaikan pemisah argumen dengan pengaturan komputermu).

```
batas kebisingan = 2,306 x 0,71 = 1,63
```

Efek yang nilai mutlaknya lebih besar dari 1,63 sulit dijelaskan sebagai kebetulan semata. Kisaran perkiraannya adalah efek plus minus 1,63.

| Efek | Nilai | Kisaran 95% | Kesimpulan |
|---|---|---|---|
| A (suhu) | −4,0 | −5,6 sampai −2,4 | Berpengaruh |
| C (dingin) | −4,0 | −5,6 sampai −2,4 | Berpengaruh |
| AC | −2,0 | −3,6 sampai −0,4 | Ada interaksi |
| B (aditif) | −1,0 | −2,6 sampai 0,6 | Belum bisa dibedakan dari nol |
| AB, BC, ABC | 0 | −1,6 sampai 1,6 | Tidak terlihat |

"Belum bisa dibedakan dari nol" tidak sama dengan "tidak berpengaruh". Mungkin B punya pengaruh kecil yang butuh lebih banyak batch untuk terlihat. Pertanyaannya apakah pengaruh sekecil itu penting. Kalau aditif mahal dan manfaatnya paling banter kecil, tetap di level rendah adalah keputusan masuk akal.

### Catatan tentang data hitungan

Jumlah cacat per batch adalah data hitungan. Variasinya cenderung membesar saat rata-ratanya membesar, sehingga anggapan "variasi sama di semua kombinasi" tidak selalu tepat. Untuk keputusan di pabrik kecil, metode di atas cukup sebagai penyaring, asalkan diikuti uji konfirmasi. Untuk klaim yang lebih kuat, minta bantuan orang yang menguasai statistik atau pakai respons kontinu.

### Membaca di spreadsheet

Susun satu baris per batch dengan kolom: kode batch, blok, urutan, A, B, C (isi −1 atau 1), cacat. Lalu:

```
kolom AC      = A x C
efek A        = rata-rata cacat bila A = 1  -  rata-rata cacat bila A = -1
(pakai AVERAGEIF)
```

Cek juga rata-rata blok 1 dan blok 2. Di contoh ini, replikasi 1 rata-rata 7,0 dan replikasi 2 rata-rata 8,0. Selisih 1 itu bisa berasal dari minggu yang berbeda. Karena setiap blok memuat semua kombinasi, selisih ini tidak mengotori efek faktor.

Sebenarnya, kalau blok dikeluarkan dari galat dalam analisis, variasi sisanya menjadi lebih kecil. Perhitungan sederhana di atas tidak melakukannya, sehingga batasnya agak lebih longgar daripada analisis lengkap. Untuk keputusan awal, sikap berhati-hati ini tidak merugikan.

### Selalu lihat datanya

Sebelum percaya pada rata-rata, gambar semua titik per urutan pengerjaan. Kalau cacat turun terus dari batch 1 sampai 16 apa pun kombinasinya, ada sesuatu yang berubah seiring waktu, misalnya penuang makin terampil. Randomisasi melindungimu sebagian, tetapi kamu tetap perlu tahu.

## 8.8 Memilih Setelan dan Uji Konfirmasi

Dari tabel dua arah, kombinasi terbaik adalah A tinggi dan C tinggi. B dipilih rendah karena manfaatnya belum terbukti dan aditif menambah biaya. Perkiraan cacat untuk setelan itu:

```
perkiraan (A+, C+) = rata-rata ac dan abc = (3 + 2)/2 = 2,5 cacat per 40 = 6,25%
cara sekarang (A-, C-) = (11 + 10)/2 = 10,5 cacat per 40 = 26%
```

Perkiraan untuk B rendah secara khusus, yaitu kombinasi ac, adalah 3 cacat per 40.

**Uji konfirmasi** (confirmation run) adalah menjalankan setelan terpilih beberapa kali lagi untuk memeriksa apakah hasilnya sesuai perkiraan. Hasil terbaik dalam eksperimen cenderung terlihat terlalu bagus, karena sebagian keunggulannya kebetulan. Jalankan minimal tiga batch di hari berbeda, oleh orang yang biasa mengerjakannya.

Hasil konfirmasi ilustrasi, setelan ac: 3, 2, dan 4 cacat. Rata-rata 3, sesuai perkiraan. Kalau hasilnya 8 atau 9, berarti ada sesuatu yang belum dipahami, dan resep belum boleh diubah.

Lanjutkan dengan **pilot** di produksi normal selama beberapa minggu sambil memantau control chart (bab 4). Setelah stabil, hitung ulang batas kendalinya, karena proses sudah berubah.

### Dari hasil ke resep induk

Perubahan resep mengikuti kontrol versi di OPS1 bab 5:

```
MR-01 versi 1.0 -> 1.1
Perubahan : suhu tuang dan lama dingin ke level tinggi (lihat lampiran E-01)
Alasan    : cacat permukaan turun dari sekitar 26% ke sekitar 8% pada uji
Disetujui : Pak Hasan
Berlaku   : setelah pilot dua minggu
Kembali ke 1.0 bila : waktu nyala di luar spesifikasi atau cacat naik lagi
```

Ingat batas berlakunya: hasil ini berlaku untuk produk, cetakan, bahan, dan rentang yang diuji. Lilin ukuran lain atau parafin dari pemasok lain bisa berperilaku berbeda. Jangan memperluas kesimpulan di luar rentang level (**ekstrapolasi**). Kalau suhu tinggi lebih baik daripada suhu rendah, itu tidak berarti suhu lebih tinggi lagi akan lebih baik, dan bisa berbahaya.

### Kalau hasilnya tidak jelas

Tidak semua eksperimen memberi jawaban tegas. Itu bukan kegagalan, selama kamu tahu mengapa. Telusuri kemungkinan ini.

| Gejala | Kemungkinan sebab | Langkah berikutnya |
|---|---|---|
| Semua efek lebih kecil dari batas | Faktor yang dipilih bukan penyebab utama | Kembali ke fishbone dan data cacat |
| Variasi antar replikasi sangat besar | Ada faktor tak terkendali atau penilaian tidak konsisten | Cari pola di lembar data, periksa definisi cacat |
| Level terlalu rapat | Perubahan tertutup gangguan | Lebarkan level bila masih aman |
| Cacat hampir nol di semua kombinasi | Masalah sedang tidak muncul saat eksperimen | Uji pada kondisi saat cacat biasa muncul |
| Hasil konfirmasi tidak cocok | Ada interaksi yang terlewat atau kondisi berubah | Bandingkan catatan kondisi eksperimen dan konfirmasi |

Baris keempat sering terjadi pada cacat musiman. Kalau retak biasanya muncul saat udara dingin, eksperimen di minggu yang panas tidak akan banyak bercerita.

Tulis juga eksperimen yang tidak menghasilkan apa-apa di buku eksperimen. Penerus berikutnya tidak perlu mengulang pertanyaan yang sama dari nol, dan kamu terhindar dari godaan hanya mengingat percobaan yang berhasil.

## 8.9 Timbang Manfaat, Biaya, dan Kapasitas

Mutu bukan satu-satunya pertimbangan. Pendinginan lebih lama menahan cetakan.

Ilustrasi terpisah: satu set cetakan berisi 40 batang. Hari kerja memberi 8 jam pemakaian cetakan. Dingin singkat 3 jam ditambah 1 jam tuang dan lepas berarti 4 jam per putaran. Dingin lama 5 jam ditambah 1 jam berarti 6 jam.

| Setelan | Putaran per set per hari | Batang dicetak | Perkiraan cacat | Batang lolos |
|---|---|---|---|---|
| Sekarang | 8 / 4 = 2 | 80 | 26,25% | 59 |
| Usulan | Dituang pagi 1 putaran, ditambah 1 putaran sore yang menginap = 2 | 80 | 7,5% | 74 |
| Usulan tanpa jadwal menginap | 8 / 6 = 1 (bulat ke bawah) | 40 | 7,5% | 37 |

Pelajarannya: dingin lebih lama bisa memotong kapasitas hampir separuh kalau jadwal tidak disesuaikan. Dengan putaran kedua yang menginap di cetakan (kalau aman dan tidak merusak lilin, dan ini juga perlu diperiksa), kapasitas bertahan. Alternatif lain adalah membeli set cetakan tambahan dan menghitungnya sebagai investasi, seperti di C07 bab 3 dan C03.

### Nilai uang

Ilustrasi terpisah: volume 2.400 batang per bulan. Cacat turun dari 26,25% menjadi 7,5%. Biaya kerja ulang per batang cacat Rp 1.000 (lelehkan lagi, tenaga, sebagian bahan hilang).

```
cacat sekarang = 2.400 x 26,25% = 630 batang
cacat usulan   = 2.400 x 7,5%   = 180 batang
berkurang      = 450 batang per bulan
penghematan    = 450 x 1.000 = Rp 450.000 per bulan
```

Kalau biaya eksperimen Rp 700.000, ia kembali dalam kurang dari dua bulan, dengan catatan angka cacat bertahan. Biaya mutu yang lebih lengkap, termasuk keluhan dan pelanggan hilang, sudah dibahas di bab 1.

## 8.10 Eksperimen Takaran dan Uji Bakar

Beberapa pertanyaan formulasi butuh perlakuan khusus.

### Takaran pewarna dan pewangi

Takaran dinyatakan sebagai gram per kilogram bahan utama (lihat OPS1 bab 5). Untuk mencari rentang, buat **seri takaran** kecil, misalnya tiga titik: sedikit di bawah, sama dengan, dan sedikit di atas cara sekarang. Level tengah berguna karena pengaruh takaran tidak selalu garis lurus: terlalu sedikit warnanya pucat, terlalu banyak bisa mengendap, berbintik, atau mengganggu nyala.

Di desain dua level, kamu bisa menambah beberapa **center point** (batch dengan semua faktor di level tengah). Kalau rata-rata center point jauh dari rata-rata delapan sudut, pengaruhnya melengkung, dan garis lurus antara rendah dan tinggi menyesatkan.

Warna harus dibandingkan setelah lilin dingin penuh, di bawah cahaya yang sama, berdampingan dengan contoh induk. Warna cairan di panci bukan warna lilin jadi.

### Waktu pendinginan

Waktu pendinginan menentukan dua hal sekaligus: mutu dan kapasitas. Karena itu pertanyaannya sering bukan "mana yang paling bagus", melainkan "seberapa singkat masih aman untuk mutu". Untuk itu, uji beberapa titik waktu, misalnya tiga atau empat, bukan hanya dua.

Cara merancangnya:

1. Tentukan cara menetapkan titik nol, misalnya saat tuang terakhir selesai. Tulis, supaya semua orang menghitung dari saat yang sama.
2. Pilih titik waktu di sekitar kebiasaan sekarang, dengan titik terpendek yang masih menurut Pak Hasan aman untuk dilepas.
3. Dalam satu batch, lepas sebagian cetakan pada tiap titik. Posisi cetakan diundi, karena cetakan di pinggir meja bisa dingin lebih cepat daripada yang di tengah.
4. Ulangi di minimal tiga batch pada hari berbeda. Batch menjadi blok.
5. Catat juga cacat saat dilepas dan cacat yang baru muncul keesokan harinya.

Di rancangan ini yang menjadi unit percobaan adalah kelompok cetakan yang dilepas pada satu waktu di satu batch, bukan batang satu per satu.

Contoh hasil (ilustrasi terpisah), jumlah cacat dari 30 batang per titik, dijumlah dari tiga batch:

| Lama dingin | Cacat saat dilepas | Cacat keesokan hari | Total | Persentase |
|---|---|---|---|---|
| 3 jam | 6 | 2 | 8 | 27% |
| 4 jam | 3 | 1 | 4 | 13% |
| 5 jam | 1 | 1 | 2 | 7% |
| 6 jam | 1 | 1 | 2 | 7% |

Polanya menunjukkan perbaikan sampai sekitar 5 jam, lalu mendatar. Menambah jam keenam hanya menahan cetakan. Dengan jumlah sekecil ini, beda 13% dan 7% (4 lawan 2 batang) belum meyakinkan, jadi titik 4 dan 5 jam perlu diuji lagi sebelum diputuskan. Kesimpulan yang lebih aman untuk saat ini: 3 jam tampak terlalu singkat.

Ingat bahwa lama dingin bergantung pada ukuran lilin, bahan cetakan, dan suhu ruangan. Kartu resep sebaiknya mencantumkan tanda fisik yang dipakai ahli untuk memastikan lilin siap dilepas, di samping angka jamnya.

### Ukuran sumbu

Sumbu yang tidak sesuai dengan diameter dan campuran bisa membuat nyala terlalu besar, berasap, atau membentuk terowongan. Uji bakar membandingkan dua atau tiga ukuran pada campuran yang sama. Catat tinggi nyala, asap, diameter kolam lelehan pada selang waktu tetap, dan waktu nyala. Pemasok sumbu biasanya punya panduan ukuran, yang dipakai sebagai titik awal, bukan jawaban akhir.

Kalau kamu menjual ke pasar yang meminta standar keselamatan atau label tertentu, cek aturan dan standar terbaru sebelum mengklaim apa pun.

### Lama simpan

Sebagian cacat baru muncul belakangan: warna memudar, permukaan berbintik putih, atau bentuk melunak di gudang panas. Simpan beberapa batang dari tiap kombinasi terpilih, beri label, dan periksa lagi setelah beberapa minggu sebelum menyatakan formula lolos.

### Contoh center point dengan respons kontinu

Pak Hasan dan Dina menguji kedalaman cekungan atas (mm, makin kecil makin baik) pada dua faktor: suhu cetakan dan jeda sebelum tuang kedua. Keempat sudut dijalankan sekali, ditambah tiga batch di titik tengah. Angka ilustrasi terpisah.

| Titik | Cekungan (mm) |
|---|---|
| (1) | 3,0 |
| a | 2,0 |
| b | 2,6 |
| ab | 1,6 |
| Tengah, tiga batch | 1,4 ; 1,5 ; 1,6 |

```
rata-rata sudut  = (3,0 + 2,0 + 2,6 + 1,6) / 4 = 2,3 mm
rata-rata tengah = 1,5 mm
kelengkungan     = 2,3 - 1,5 = 0,8 mm
s dari titik tengah = 0,1 mm
galat baku selisih  = 0,1 x akar(1/4 + 1/3) = 0,076
batas (t = 4,303, derajat bebas 2) = 0,33 mm
```

Selisih 0,8 mm jauh di atas batas 0,33 mm. Titik tengah lebih baik daripada yang diperkirakan garis lurus antara rendah dan tinggi. Kesimpulan "tinggi selalu lebih baik" akan keliru di sini. Langkah berikutnya adalah menguji lebih banyak level di sekitar tengah. Metode yang dipakai untuk memetakan lengkungan seperti ini disebut **response surface**. Kamu tidak perlu menguasainya sekarang, cukup tahu kapan harus curiga.

Perlu diingat, ukuran variasi dari hanya tiga batch sangat kasar. Anggap hasil ini petunjuk arah, bukan angka pasti.

## 8.11 Menjalankan Eksperimen Bersama Ahlinya

Pak Hasan mungkin merasa eksperimen berarti pengalamannya diragukan. Cara Dina membingkainya:

- "Bapak tahu kapan hasilnya bagus. Aku mau catat supaya aku juga bisa."
- Pak Hasan menentukan level dan punya hak menghentikan kapan saja.
- Dugaannya ditulis sebelum batch pertama. Kalau terbukti, ia mendapat pengakuan tertulis. Kalau tidak, hasilnya jadi temuan bersama.
- Hasil dibaca berdua, dan pertanyaan lanjutannya diusulkan Pak Hasan.

Eksperimen juga sering memunculkan pengetahuan tacit. Saat ditanya "kenapa level tingginya segitu?", Pak Hasan mungkin bercerita, "Lewat dari itu baunya berubah." Itu informasi keselamatan dan mutu yang belum pernah tertulis. Catat.

Beri tahu karyawan bahwa cacat pada batch percobaan bukan kesalahan mereka. Sebagian kombinasi memang diperkirakan buruk. Kalau karyawan diam-diam "menyelamatkan" batch yang tampak jelek dengan mengubah cara kerja, datanya rusak.

## 8.12 Eksperimen di Studio Kanvas

Logika yang sama berlaku di luar lilin. Studio Kanvas (fiktif) ingin mengurangi revisi video pendek. Faktor: pemakaian templat brief (tidak atau ya) dan jadwal persetujuan naskah (setelah atau sebelum produksi). Respons: jumlah putaran revisi per proyek. Angka ilustrasi terpisah, rata-rata dari beberapa proyek per sel:

| | Persetujuan setelah produksi | Persetujuan sebelum produksi |
|---|---|---|
| Tanpa templat | 4,0 | 2,5 |
| Dengan templat | 3,5 | 1,0 |

```
efek templat          = (3,5 + 1,0)/2 - (4,0 + 2,5)/2 = 2,25 - 3,25 = -1,0
efek setuju di depan  = (2,5 + 1,0)/2 - (4,0 + 3,5)/2 = 1,75 - 3,75 = -2,0
interaksi             = (4,0 + 1,0)/2 - (3,5 + 2,5)/2 = 2,5 - 3,0 = -0,5
```

Bedanya dengan pabrik: proyek tidak seragam, jumlahnya sedikit, dan klien berbeda-beda. Acak penugasan sebisa mungkin, dan jujurlah bahwa buktinya lebih lemah.

## Studi Kasus: Eksperimen yang Hampir Menipu

Pabrik Lilin Pelita Jaya dan semua detail berikut fiktif, dengan angka ilustrasi terpisah.

Dina ingin tahu apakah aditif dari pemasok baru, yang lebih murah, setara dengan yang lama. Ia membuat empat batch dengan aditif lama pada hari Senin dan empat batch aditif baru pada hari Kamis. Cacat per 40 batang:

| Aditif | Batch 1 | Batch 2 | Batch 3 | Batch 4 | Rata-rata |
|---|---|---|---|---|---|
| Lama (Senin) | 4 | 5 | 3 | 4 | 4,0 |
| Baru (Kamis) | 7 | 8 | 6 | 7 | 7,0 |

Dina hampir menyimpulkan aditif baru lebih buruk. Saat membaca buku batch, ia melihat Kamis itu hujan seharian dan ruangan jauh lebih dingin. Selain itu, Pak Hasan tidak masuk, dan penuangnya karyawan lain.

Aditif, cuaca, dan penuang berubah bersamaan. Dalam istilah statistik, pengaruhnya **tercampur** (confounded). Angka 3 cacat itu nyata, tetapi penyebabnya tidak bisa ditentukan.

Dina mengulang dengan rancangan berbeda: empat hari, tiap hari dua batch lama dan dua batch baru dengan urutan diundi, penuang sama. Hari dijadikan blok. Rata-rata selisih baru dikurangi lama per hari: 1, 0, 2, dan 1.

```
rata-rata selisih = (1 + 0 + 2 + 1)/4 = 1,0
simpangan baku selisih = akar((0 + 1 + 1 + 0)/3) = 0,82
galat baku = 0,82 / akar 4 = 0,41
t kritis (derajat bebas 3) = 3,182
kisaran 95% = 1,0 plus minus 1,3  ->  -0,3 sampai 2,3
```

Selisihnya jauh lebih kecil daripada 3, dan kisarannya masih mencakup nol. Tetapi batas atas 2,3 cacat dari 40 batang cukup besar. Keputusan Dina: belum ganti pemasok, tambah empat hari uji lagi, sekaligus minta SDS aditif baru dan menjalankan uji bakar.

Pertanyaan untuk dipikirkan:

1. Mengapa selisih per hari lebih informatif daripada membandingkan dua rata-rata keseluruhan?
2. Berapa selisih cacat yang masih bisa diterima demi harga lebih murah? Data apa yang kamu butuhkan untuk menentukannya?
3. Apa yang berubah kalau Dina sangat ingin pemasok baru menang?

## Pertanyaan yang Sering Muncul

**Pabrik kami tidak sanggup 16 batch khusus.** Jalankan sebagai batch produksi biasa yang variasinya direncanakan, selama semua level masih menghasilkan produk yang layak dan aman. Atau mulai dengan dua faktor dan dua replikasi: 8 batch.

**Kalau tidak ada replikasi?** Efek masih bisa dihitung, tetapi kamu tidak punya ukuran variasi. Anggap hasilnya dugaan untuk diuji lagi.

**Haruskah memakai uji statistik?** Minimal bandingkan efek dengan selisih antar replikasi. Kalau efeknya lebih kecil daripada ayunan batch identik, jangan diubah.

**Bolehkah meminta AI merancang formulanya?** AI bisa membantu menyusun rencana, membuat urutan acak, dan memeriksa hitungan. Batas suhu dan keamanan bahan tetap harus dari SDS, pemasok, dan orang yang paham proses. Kemampuan alat AI berubah cepat, jadi cek yang terbaru, dan jangan memasukkan resep rahasia keluarga ke layanan yang kebijakan datanya belum kamu periksa.

## Kesalahan Umum

- **Mengubah banyak hal tanpa rancangan.** Pengaruhnya tercampur.
- **Menganggap banyak batang dari satu panci sebagai replikasi.** Unitnya batch.
- **Mengerjakan semua level rendah dulu.** Perubahan sepanjang hari menempel pada faktor.
- **Memilih level terlalu rapat.** Hasilnya "tidak ada bedanya" padahal ada.
- **Mengganti definisi cacat di tengah jalan.**
- **Membuang hasil yang tidak disukai** tanpa alasan yang tertulis dan berlaku untuk semua.
- **Berhenti di rata-rata terbaik** tanpa uji konfirmasi.
- **Lupa respons penjaga.** Permukaan mulus, tetapi nyalanya buruk.
- **Memperluas kesimpulan** ke produk, bahan, atau suhu di luar yang diuji.
- **Mengorbankan keselamatan** demi melengkapi desain.

## Rangkuman

Eksperimen terkontrol mengubah dugaan menjadi bukti. Pilih faktor dari analisis akar masalah, tetapkan level yang aman dan cukup berjauhan, serta respons yang terukur. Desain faktorial dua level menguji semua kombinasi sehingga efek utama dan interaksi bisa dihitung dari batch yang sama. Replikasi memberi ukuran variasi, pengacakan dan blok menjaga keadilan, dan pemeriksa buta mengurangi bias. Efek dibandingkan dengan galat bakunya, lalu setelan terpilih diuji ulang sebelum resep diubah dengan kontrol versi. Keputusan akhir menimbang mutu, biaya, kapasitas, dan keselamatan, dengan orang yang paling paham proses sebagai rekan perancang.

## Glosarium

| Istilah | Arti |
|---|---|
| Faktor | Hal yang sengaja diubah |
| Level | Nilai faktor yang diuji |
| Respons | Hasil yang diukur |
| Desain faktorial | Pengujian semua kombinasi level |
| Efek utama | Selisih rata-rata respons antara level tinggi dan rendah |
| Interaksi | Pengaruh satu faktor bergantung pada faktor lain |
| Replikasi | Mengulang kombinasi dengan batch baru |
| Randomisasi | Mengundi urutan pengerjaan |
| Blocking | Mengelompokkan agar gangguan yang dikenali terbagi seimbang |
| Confounding | Dua pengaruh tercampur sehingga tidak bisa dipisahkan |
| Noise factor | Gangguan yang tidak dikendalikan dalam produksi |
| Center point | Batch pada level tengah semua faktor |
| Uji konfirmasi | Pengulangan setelan terpilih untuk memeriksa perkiraan |
| SDS | Lembar data keselamatan bahan |

## Soal Latihan

Semua angka ilustrasi terpisah.

### A. Konsep

1. Sebutkan empat hal yang membedakan eksperimen terkontrol dari coba-coba.
2. Mengapa sepuluh batang dari satu panci bukan sepuluh replikasi?
3. Apa itu interaksi? Beri contoh dari pabrik lilin tanpa memakai angka.
4. Apa beda randomisasi dan blocking? Kapan masing-masing dipakai?
5. Mengapa uji konfirmasi perlu dilakukan walaupun hasil eksperimen sudah jelas?
6. Mengapa kesimpulan tidak boleh diperluas di luar rentang level yang diuji?
7. Apa fungsi respons penjaga dalam eksperimen formulasi?
8. Mengapa proses yang belum stabil sebaiknya dibereskan sebelum bereksperimen?

### B. Hitungan dan Penerapan

**B1.** Desain dua faktor, rata-rata cacat: (1) = 12, a = 8, b = 10, ab = 2. Hitung efek A, efek B, dan interaksi AB. Jelaskan interaksinya dengan kalimat.

**B2.** Desain dua faktor dengan dua replikasi: (1) = 5 dan 7, a = 8 dan 8, b = 3 dan 5, ab = 2 dan 4. Hitung varians gabungan, galat baku efek, dan batas kebisingan dengan t = 2,776. Hitung efek A dan B, lalu tentukan mana yang melewati batas.

**B3.** Kamu merancang 3 faktor dua level dengan 3 replikasi. Pabrik sanggup 2 batch percobaan per hari. Berapa batch dan berapa hari? Bagaimana kamu membentuk bloknya?

**B4.** Simpangan baku antar batch 3 gram dan perbedaan terkecil yang penting 3 gram. Perkirakan jumlah batch per kelompok dengan rumus Lehr. Berapa kalau perbedaan yang ingin dideteksi 1,5 gram?

**B5.** Cacat turun dari 12% menjadi 5% pada volume 2.400 batang per bulan. Biaya per batang cacat Rp 1.500. Biaya eksperimen Rp 640.000. Hitung penghematan per bulan dan masa kembalinya.

**B6.** Susun rencana satu halaman untuk menguji dua ukuran sumbu pada LP-80. Sertakan faktor, level, respons, penjaga, yang dijaga tetap, aturan putus, dan aturan berhenti.

### C. Kasus

**C1. "Resep baru sudah terbukti."** Keponakan seorang pemilik usaha lilin fiktif membuat satu batch dengan suhu lebih tinggi, pewarna lebih banyak, dan cetakan baru. Hasilnya sangat mulus. Ia ingin resep langsung diganti. Apa yang bisa dan tidak bisa disimpulkan? Rancang langkah berikutnya, termasuk cara menyampaikannya tanpa mematikan semangatnya.

**C2. "Pemilik tidak mau acak."** Ayahmu setuju menguji, tetapi ingin mengerjakan semua batch suhu rendah di hari pertama dan suhu tinggi di hari kedua supaya tidak repot mengganti suhu. Jelaskan risikonya, lalu usulkan jalan tengah yang menghemat kerja tetapi masih adil.

## Tugas Lapangan: Satu Eksperimen Kecil yang Selesai

> Lakukan hanya dengan izin dan pendampingan orang yang berpengalaman menangani parafin panas. Level ditetapkan dalam batas SDS dan praktik yang sudah terbukti. Sediakan penutup panci dan alat pemadam yang sesuai, jangan pernah memadamkan api lilin dengan air, dan jangan tinggalkan panci atau lilin menyala.

1. Pilih satu cacat teratas dari Pareto pabrikmu.
2. Diskusikan dugaan penyebab dengan ayahmu, lalu tulis dugaannya.
3. Pilih maksimal dua faktor dan dua level.
4. Catat lima batch dengan cara biasa untuk memperkirakan variasi.
5. Tulis rencana satu halaman dan minta persetujuan.
6. Jalankan minimal 8 batch (2 x 2 x 2 replikasi) dengan urutan acak.
7. Hitung efek, gambar tabel dua arah, dan bandingkan dengan variasi.
8. Jalankan uji konfirmasi tiga batch.
9. Putuskan: ubah resep (versi baru), uji lagi, atau tetap.

Kirim rencana, tabel data mentah, hitungan, dan keputusanmu kepada Claude sebagai dosen. Kamu boleh menyamarkan takaran asli dengan kode. Hasil "tidak ada pengaruh yang jelas" tetap tugas yang berhasil kalau dirancang dan dilaporkan dengan jujur.

## Bacaan Lanjutan

- Douglas C. Montgomery, *Design and Analysis of Experiments*.
- George E. P. Box, J. Stuart Hunter, dan William G. Hunter, *Statistics for Experimenters*.

Di bab berikutnya, pengetahuan dari eksperimen dipakai untuk mencegah kesalahan: membuat setelan yang benar mudah diikuti dan setelan yang salah sulit terjadi.
