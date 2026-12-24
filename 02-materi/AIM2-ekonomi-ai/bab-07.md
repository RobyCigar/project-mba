# Bab 7. Menemukan Use Case Bernilai

> AIM2 Ekonomi dan Model Bisnis AI. Bab ini memindahkan fokus dari "bagaimana bisnis AI bekerja" ke "pekerjaan mana yang layak dikerjakan dengan AI". Semua angka di bab ini adalah angka ilustrasi terpisah, kecuali disebut lain. Harga alat, kemampuan model, dan contoh pasar berubah cepat, jadi cek yang terbaru sebelum memutuskan.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan "teknologi yang menarik" dari "use case yang bernilai".
2. Memetakan pekerjaan sampai tingkat tugas, bukan hanya tingkat jabatan atau departemen.
3. Memilih kandidat use case dengan kriteria yang jelas dan bisa dijelaskan ke orang lain.
4. Menghitung baseline, biaya total, ROI, payback, dan titik impas sebuah use case.
5. Menguji seberapa sensitif hasil hitunganmu terhadap asumsi.
6. Merancang pilot kecil dengan kriteria lanjut dan berhenti yang ditetapkan sebelum pilot dimulai.
7. Mengenali kapan solusi terbaik bukan AI.

## Cara Belajar Bab Ini

Siapkan spreadsheet. Ikuti setiap hitungan dengan angkamu sendiri di kolom sebelahnya. Di bab ini kemampuan yang dilatih bukan menghafal rumus, melainkan bertanya "dari mana angka ini datang?". Sediakan sekitar satu minggu untuk membaca dan soal, lalu dua sampai tiga minggu untuk tugas lapangan, karena mengukur pekerjaan nyata tidak bisa dipercepat.

Bab ini memakai beberapa gagasan dari bab sebelumnya: apa yang bisa dan tidak bisa dilakukan model (Bab 1), biaya per unit termasuk biaya inferensi, token, dan pengawasan manusia (Bab 3), serta risiko ketergantungan pada penyedia model (Bab 6). Cara mengukur mutu output secara rinci dibahas di Bab 8, jadi di sini mutu cukup diperlakukan sebagai satu variabel yang harus diukur dalam pilot.

## 7.1 Mulai dari Pekerjaan, Bukan dari Alat

Ada dua cara memulai proyek AI. Cara pertama: "Kita punya akses ke model yang pintar, enaknya dipakai untuk apa?" Cara kedua: "Pekerjaan apa yang memakan waktu, sering salah, atau tertunda, dan apakah ada cara yang lebih baik?"

Cara pertama terasa lebih seru. Demo jadi cepat, tim bersemangat, dan hasilnya bisa dipamerkan. Masalahnya, demo hanya membuktikan bahwa sesuatu *mungkin* dilakukan. Bisnis perlu tahu apakah sesuatu *layak* dilakukan, dan itu pertanyaan yang berbeda.

**Use case** adalah satu penerapan yang spesifik: siapa memakai, untuk tugas apa, dengan input apa, menghasilkan output apa, dan mengubah angka bisnis yang mana. Bandingkan dua kalimat ini.

- "Kita pakai AI untuk customer service."
- "Staf support Studio Kanvas menerima draf jawaban untuk tiket pertanyaan teknis yang berulang, memeriksanya, lalu mengirim. Targetnya waktu penanganan per tiket turun tanpa menaikkan jumlah jawaban salah."

Kalimat pertama adalah arah. Kalimat kedua adalah use case, karena bisa diukur, diuji, dan dibatalkan kalau gagal.

### Empat sumber nilai

Nilai sebuah use case hampir selalu datang dari salah satu dari empat hal ini.

| Sumber nilai | Contoh | Cara mengukur |
|---|---|---|
| Hemat waktu atau biaya | Draf notulen rapat | Menit per tugas, biaya per tugas |
| Menambah kapasitas | Melayani lebih banyak klien tanpa menambah orang | Tugas selesai per minggu, antrean |
| Menaikkan mutu atau konsistensi | Pengecekan kelengkapan dokumen | Tingkat kesalahan, revisi |
| Menambah pendapatan | Penawaran terkirim lebih cepat sehingga lebih banyak yang menang | Waktu respons, rasio menang |

Hati-hati dengan sumber pertama. "Hemat 40 jam per bulan" belum tentu berarti hemat uang. Kalau gaji tetap sama dan jam yang bebas hanya terisi hal yang tidak bernilai, penghematan itu hanya ada di spreadsheet. Kita akan kembali ke masalah ini di 7.5, karena di sinilah banyak proposal AI keliru.

### Posisi AI di antara pilihan lain

Sebelum menyebut AI, ada daftar pilihan yang lebih murah dan sering lebih andal.

1. Hapus pekerjaannya. Mungkin laporan itu tidak dibaca siapa pun.
2. Sederhanakan. Kurangi kolom, langkah persetujuan, atau variasi format.
3. Standarkan. Template, checklist, formulir isian.
4. Otomasi berbasis aturan. Rumus spreadsheet, skrip, integrasi antaraplikasi.
5. Baru AI, ketika input tidak terstruktur (teks bebas, gambar, suara) atau aturannya terlalu banyak untuk ditulis satu per satu.

Urutan ini bukan hukum, tetapi kebiasaan yang menyelamatkan banyak uang. Aturan berbasis logika memberi hasil yang sama setiap kali, mudah diperiksa, dan biayanya hampir tidak naik saat volume naik. Model bahasa bisa memberi jawaban berbeda untuk input yang sama dan sesekali terdengar yakin padahal salah.

## 7.2 Memetakan Pekerjaan

Jabatan bukan unit analisis yang baik. "Admin" bukan satu pekerjaan, melainkan kumpulan tugas: menerima pesanan, mengecek stok, membuat nota, membalas pertanyaan, menagih, mengarsip. AI mungkin cocok untuk satu dari tugas itu dan sama sekali tidak cocok untuk yang lain.

### Tiga tingkat pemetaan

- **Alur** (workflow): urutan dari pemicu sampai hasil. Contoh: tiket masuk sampai tiket ditutup.
- **Tugas** (task): satu langkah yang punya input dan output jelas. Contoh: mengklasifikasi tiket, menulis draf jawaban.
- **Keputusan** (decision): titik di mana seseorang memilih. Contoh: apakah tiket ini perlu dinaikkan ke developer.

Kalau kamu sudah mempelajari peta proses di C07 atau OPS1, pakai teknik yang sama. Bedanya, di setiap langkah kamu mencatat informasi tambahan yang relevan untuk AI.

### Lembar inventaris tugas

Isi satu baris untuk setiap tugas.

| Kolom | Pertanyaan |
|---|---|
| Tugas | Apa yang dikerjakan, dalam kata kerja |
| Pemicu | Apa yang membuat tugas ini dimulai |
| Input | Data apa yang dibaca, dalam bentuk apa |
| Output | Apa yang dihasilkan, siapa pemakainya |
| Volume | Berapa kali per minggu atau bulan |
| Waktu | Menit rata-rata, dan menit pada kasus sulit |
| Variasi | Seberapa beragam kasusnya |
| Akibat salah | Apa yang terjadi kalau hasilnya keliru |
| Pemeriksaan | Bagaimana orang tahu hasilnya benar |
| Data contoh | Apakah ada contoh input dan output yang sudah jadi |

Kolom **pemeriksaan** sering dilupakan padahal menentukan nasib use case. Kalau memeriksa hasil AI sama lamanya dengan mengerjakan sendiri, penghematannya hilang. Kalau hasil bisa dicek dalam beberapa detik, misalnya total nota yang bisa dibandingkan dengan jumlah barisnya, use case itu jauh lebih menarik.

### Cara mengumpulkan datanya

Jangan hanya bertanya "biasanya berapa menit?". Orang cenderung mengingat kasus yang merepotkan atau sebaliknya lupa jeda kecil. Gunakan kombinasi berikut.

1. **Pencatatan waktu singkat.** Minta pelaku mencatat jam mulai dan selesai untuk 20 sampai 50 kasus berturut-turut.
2. **Observasi.** Duduk di samping selama satu sesi. Kamu akan melihat langkah yang tidak disebut di wawancara, seperti mencari file di chat lama.
3. **Data sistem.** Jumlah tiket, jumlah pesan, jumlah dokumen biasanya sudah tercatat.
4. **Sampel output.** Kumpulkan contoh hasil yang bagus dan yang buruk. Ini akan jadi bahan evaluasi di Bab 8.

Sampaikan tujuannya dengan jujur. Orang yang mengira waktunya diukur untuk mencari alasan pemecatan akan memberi data yang tidak berguna, atau menolak. Katakan bahwa yang diukur adalah tugas, bukan orang, dan pegang janji itu.

### Contoh peta: support Studio Kanvas

Studio Kanvas (fiktif) adalah software company kecil yang melayani beberapa klien dan sedang melebar ke media dan AI. Berikut potongan inventaris tugas support.

| Tugas | Volume per bulan | Menit rata-rata | Akibat salah |
|---|---|---|---|
| Mengklasifikasi tiket masuk | 600 | 2 | Sedang, tiket terlambat |
| Menulis jawaban pertanyaan berulang | 600 | 12 | Sedang, klien bingung |
| Menyelidiki bug | 40 | 90 | Tinggi |
| Menulis laporan bulanan ke klien | 6 | 180 | Sedang |
| Menyetujui refund atau kompensasi | 5 | 20 | Tinggi |

Volume kali menit memberi gambaran awal beban: menulis jawaban sekitar 120 jam, menyelidiki bug 60 jam, klasifikasi 20 jam, laporan 18 jam, persetujuan refund kurang dari 2 jam. Menulis jawaban jelas kandidat pertama untuk diperiksa lebih dalam. Refund tidak menarik, karena volumenya kecil dan akibat salahnya besar.

## 7.3 Menyaring Kandidat

Setelah inventaris terisi, kamu akan punya belasan kandidat. Kamu tidak bisa menguji semuanya, jadi perlu saringan.

### Lima kriteria

| Kriteria | Pertanyaan | Skor tinggi kalau |
|---|---|---|
| Nilai | Seberapa besar beban atau peluangnya | Volume dan menit besar, atau terkait pendapatan |
| Kecocokan | Apakah tugasnya cocok untuk model | Berbasis teks atau pola, toleran terhadap variasi |
| Data | Apakah ada contoh dan sumber pengetahuan | Ada arsip jawaban, dokumentasi, contoh yang rapi |
| Keterperiksaan | Apakah hasil mudah dicek | Bisa dicek cepat oleh orang yang kompeten |
| Risiko | Seberapa parah kalau salah | Akibatnya kecil dan bisa dibatalkan |

Beri skor 1 sampai 5 untuk tiap kriteria. Untuk risiko, skor 5 berarti **risiko rendah**, supaya semua skor searah. Bobot bisa disesuaikan, misalnya nilai 30 persen, kecocokan 20 persen, data 15 persen, keterperiksaan 15 persen, risiko 20 persen.

```
Skor total = 0,30 x Nilai + 0,20 x Kecocokan + 0,15 x Data
           + 0,15 x Periksa + 0,20 x Risiko
```

| Kandidat | Nilai | Cocok | Data | Periksa | Risiko | Total |
|---|---|---|---|---|---|---|
| Draf jawaban tiket | 5 | 5 | 4 | 4 | 3 | 4,30 |
| Draf laporan bulanan klien | 2 | 4 | 4 | 3 | 3 | 3,05 |
| Penyelidikan bug | 4 | 3 | 3 | 2 | 2 | 2,95 |
| Persetujuan refund | 1 | 2 | 2 | 3 | 1 | 1,65 |

Skor bukan kebenaran. Gunanya memaksa kamu menuliskan alasan, dan membuat orang lain bisa membantah dengan cara yang produktif. Kalau rekanmu berkata "data kita sebenarnya berantakan, harusnya 2, bukan 4", itu percakapan yang berharga.

### Aturan penolakan

Sebelum memberi skor, terapkan beberapa aturan yang langsung mencoret kandidat.

- Keputusan yang berdampak besar pada orang (pemecatan, penolakan kredit, diagnosis) tidak diserahkan otomatis ke model.
- Tidak ada orang yang mampu memeriksa hasilnya.
- Data yang dibutuhkan tidak boleh dikirim ke penyedia yang kamu pakai. Kewajiban soal data dan privasi dibahas di Bab 9, dan aturannya perlu dicek yang terbaru.
- Tidak ada pemilik proses yang mau bertanggung jawab atas hasilnya.

Aturan terakhir terdengar administratif, tetapi inilah penyebab banyak pilot yang berhasil secara teknis lalu mati pelan-pelan: tidak ada orang yang merasa itu pekerjaannya.

## 7.4 Menghitung Baseline

**Baseline** adalah kondisi sekarang yang terukur, sebelum ada perubahan apa pun. Tanpa baseline, semua klaim perbaikan adalah perasaan.

Baseline minimal berisi volume, waktu per tugas, biaya per jam, tingkat kesalahan atau revisi, dan waktu tunggu dari permintaan sampai selesai.

### Biaya per jam yang wajar

Biaya per jam bukan hanya gaji pokok dibagi jam kerja. Masukkan tunjangan, peralatan, dan ruang secara wajar. Untuk pemilik usaha yang tidak menggaji diri sendiri, pakai biaya mengganti: berapa biaya menggaji orang lain untuk tugas itu. Jangan menulis nol hanya karena tidak ada slip gaji.

```
Biaya baseline per bulan = volume x menit per tugas / 60 x biaya per jam
```

Untuk tugas menulis jawaban tiket di Studio Kanvas, dengan angka ilustrasi terpisah: 600 tiket, 12 menit, Rp 60.000 per jam.

```
600 x 12 = 7.200 menit = 120 jam
120 jam x Rp 60.000 = Rp 7.200.000 per bulan
```

### Baseline mutu

Catat juga kesalahan yang terjadi **sekarang**. Manusia juga salah. Kalau 3 dari 1.000 jawaban manual keliru, standar yang adil untuk sistem baru bukan "nol kesalahan", melainkan "tidak lebih buruk, dan kesalahannya bukan jenis yang lebih berbahaya". Tanpa baseline mutu, kamu cenderung menuntut kesempurnaan dari AI sambil memaafkan kesalahan proses lama, atau sebaliknya.

## 7.5 Menghitung ROI

**ROI** (return on investment) membandingkan manfaat bersih dengan biaya yang dikeluarkan. Untuk use case kecil, kamu tidak perlu model rumit, tetapi kamu perlu lengkap.

### Tiga jenis biaya

| Jenis | Isi |
|---|---|
| Sekali di awal | Pengembangan atau konfigurasi, penyiapan data, pengujian, pelatihan |
| Rutin | Langganan, biaya token, pemeliharaan, pembaruan basis pengetahuan |
| Manusia | Waktu memeriksa, memperbaiki, menangani kasus yang gagal |

Jenis ketiga paling sering hilang dari proposal. Di Bab 3 kamu sudah melihat bahwa biaya pengawasan manusia sering lebih besar daripada biaya inferensi.

### Waktu setelah ada AI

Jangan memakai satu angka "setelah pakai AI cuma 2 menit". Hasil AI terbagi setidaknya menjadi tiga kelompok:

- diterima dengan pemeriksaan ringan,
- perlu disunting cukup banyak,
- dibuang, lalu dikerjakan manual (ditambah waktu membaca draf yang dibuang).

Studio Kanvas memperkirakan, sebagai asumsi yang akan diuji di pilot: 70 persen diterima setelah diperiksa 4 menit, 20 persen disunting 9 menit, 10 persen dibuang sehingga totalnya 14 menit.

```
Rata-rata menit = 0,70 x 4 + 0,20 x 9 + 0,10 x 14
                = 2,8 + 1,8 + 1,4
                = 6,0 menit
600 x 6 = 3.600 menit = 60 jam = Rp 3.600.000
```

Perhatikan bahwa 10 persen yang gagal menyumbang hampir seperempat dari total waktu.

### Total biaya baru dan penghematan

| Komponen per bulan | Rupiah |
|---|---|
| Waktu memeriksa dan menyunting | 3.600.000 |
| Biaya token, sekitar Rp 500 per tiket | 300.000 |
| Langganan alat | 500.000 |
| Pemeliharaan, 6 jam x Rp 100.000 | 600.000 |
| Total biaya baru | 5.000.000 |
| Baseline | 7.200.000 |
| Penghematan bersih | 2.200.000 |

Biaya sekali di awal: 80 jam developer x Rp 100.000 = Rp 8.000.000, ditambah pelatihan dan penyiapan basis pengetahuan Rp 2.000.000. Total Rp 10.000.000.

```
Payback = biaya awal / penghematan bersih per bulan
        = 10.000.000 / 2.200.000 = sekitar 4,5 bulan

ROI 12 bulan = (12 x 2.200.000 - 10.000.000) / 10.000.000
             = 16.400.000 / 10.000.000 = 164 persen
```

Payback adalah lama waktu sampai penghematan menutup biaya awal. Untuk proyek yang lebih besar atau berjangka panjang, kamu bisa mendiskontokan arus kas dan menghitung NPV seperti di C03. Untuk eksperimen beberapa juta rupiah, payback dan ROI 12 bulan sudah cukup.

### Ujian kejujuran: apakah waktunya benar-benar jadi nilai?

Penghematan di atas menganggap 60 jam yang bebas bernilai penuh Rp 3.600.000. Itu benar kalau jam tersebut dipakai untuk pekerjaan yang menghasilkan, misalnya proyek klien yang bisa ditagih, atau kalau kamu tidak perlu merekrut orang tambahan yang tadinya akan direkrut.

Misalkan hanya 50 persen jam bebas yang benar-benar termanfaatkan.

```
Nilai waktu termanfaatkan = 3.600.000 x 50% = 1.800.000
Biaya rutin baru (token, langganan, pemeliharaan) = 1.400.000
Penghematan nyata = 400.000 per bulan
Payback = 10.000.000 / 400.000 = 25 bulan
```

Proyek yang sama berubah dari sangat menarik menjadi meragukan hanya karena satu asumsi. Ini bukan alasan untuk membatalkan, tetapi alasan untuk menulis rencana yang jelas: jam yang bebas akan dipakai untuk apa, siapa yang memastikan, dan bagaimana mengukurnya. Sebutkan itu di proposal.

### Risiko sebagai biaya

Kesalahan punya harga. Kamu bisa memperkirakan **biaya kesalahan yang diharapkan** (expected error cost).

```
Biaya kesalahan = jumlah kasus x peluang salah lolos x biaya per kesalahan
```

Misalkan jawaban manual salah 0,3 persen dan jawaban dengan AI salah 0,5 persen (asumsi), dengan biaya per kesalahan Rp 400.000 (waktu perbaikan, kompensasi, dan hubungan klien).

```
Sebelum: 600 x 0,3% x 400.000 = 720.000
Sesudah: 600 x 0,5% x 400.000 = 1.200.000
Tambahan biaya = 480.000 per bulan
Penghematan setelah risiko = 2.200.000 - 480.000 = 1.720.000
Payback = 10.000.000 / 1.720.000 = sekitar 5,8 bulan
```

Angka biaya per kesalahan sulit dipastikan. Tidak apa-apa. Tulis perkiraan dan rentangnya. Perkiraan yang terbuka lebih baik daripada diam-diam menganggapnya nol.

## 7.6 Sensitivitas dan Titik Impas

Asumsi 70-20-10 belum terbukti. **Analisis sensitivitas** menanyakan: bagaimana hasilnya kalau asumsi itu salah?

| Skenario | Diterima / disunting / dibuang | Menit rata-rata | Penghematan bersih per bulan | Payback |
|---|---|---|---|---|
| Optimis | 80 / 15 / 5 | 5,25 | 2.650.000 | 3,8 bulan |
| Dasar | 70 / 20 / 10 | 6,0 | 2.200.000 | 4,5 bulan |
| Pesimis | 40 / 35 / 25 | 8,25 | 850.000 | 11,8 bulan |

Penghematan di tabel ini belum dikurangi risiko dan menganggap waktu termanfaatkan penuh.

**Titik impas** (break-even) menjawab: seburuk apa hasil boleh terjadi sebelum proyek tidak menghemat apa pun? Biaya rutin di luar waktu manusia Rp 1.400.000, jadi anggaran waktu manusia maksimal adalah 7.200.000 dikurangi 1.400.000, yaitu Rp 5.800.000. Itu setara sekitar 96,7 jam atau 5.800 menit, atau sekitar 9,7 menit per tiket.

Kalimat ini sangat berguna untuk tim: "Selama rata-rata penanganan di bawah 9,7 menit, kita tidak rugi di biaya rutin. Target kita 6 menit." Semua orang tahu angka yang sedang dikejar.

### Pengaruh volume

Biaya awal dan biaya tetap tidak bergantung volume. Kalau tiketnya hanya 150 per bulan, penghematan waktu tinggal seperempat (Rp 900.000, dari baseline 1.800.000 dikurangi 900.000), sementara langganan Rp 500.000, token Rp 75.000, dan pemeliharaan Rp 600.000 tetap membebani. Hasilnya negatif Rp 275.000 per bulan. Use case yang bagus untuk satu usaha bisa buruk untuk usaha lain dengan volume kecil.

## 7.7 Contoh Kedua: Pesanan Pabrik Lilin

Pabrik Lilin Pelita Jaya (fiktif) menerima pesanan lewat pesan singkat dari toko dan perorangan. Dina ingin memakai AI untuk membaca pesan, merangkum pesanan, dan menyiapkan balasan. Angka berikut adalah angka ilustrasi terpisah, bukan data baku C01: 300 pesan pesanan per bulan, 6 menit per pesan, biaya waktu Rp 20.000 per jam.

```
Baseline: 300 x 6 / 60 = 30 jam x 20.000 = 600.000 per bulan
```

Opsi A, memakai asisten AI: langganan dan token Rp 300.000 per bulan, pemeriksaan 2 menit per pesan (10 jam, Rp 200.000), penyiapan Rp 2.000.000.

```
Penghematan = 600.000 - 200.000 - 300.000 = 100.000 per bulan
Payback = 2.000.000 / 100.000 = 20 bulan
```

Opsi B, tanpa AI: formulir pesanan sederhana (pilihan jenis lilin, warna, jumlah, tanggal kirim) dan template balasan. Penanganan turun menjadi 3 menit (15 jam, Rp 300.000), tanpa biaya rutin, penyiapan Rp 300.000.

```
Penghematan = 600.000 - 300.000 = 300.000 per bulan
Payback = 300.000 / 300.000 = 1 bulan
```

Opsi B jelas lebih baik saat ini. Bukan berarti AI tidak pernah cocok: kalau volume pesan naik sepuluh kali lipat dan pelanggan tetap menulis bebas, hitungannya bisa berbalik. Keputusan yang baik menyebut pemicu untuk meninjau ulang, misalnya "tinjau lagi kalau pesanan melewati 1.500 per bulan".

Ada juga hal yang tidak muncul di angka. Formulir membuat data pesanan terstruktur, yang berguna untuk perencanaan produksi dan pencatatan piutang. Sering kali langkah standardisasi justru menjadi fondasi untuk otomasi berikutnya.

## 7.8 Merancang Pilot

**Pilot** adalah uji coba terbatas dengan pemakai dan data nyata, untuk menjawab pertanyaan tertentu sebelum keputusan besar. Pilot bukan demo yang diperpanjang.

Bedakan tiga tahap.

| Tahap | Tujuan | Contoh |
|---|---|---|
| Prototype | Apakah secara teknis mungkin | Mencoba 30 tiket lama secara manual di alat chat |
| Pilot | Apakah bernilai dan aman di kerja nyata | Dua staf memakai draf untuk tiket berkategori tertentu selama 4 minggu |
| Rollout | Menerapkan luas | Semua staf dan semua kategori yang lolos |

### Isi rencana pilot satu halaman

1. **Pertanyaan yang dijawab.** Misalnya, apakah rata-rata penanganan bisa di bawah 7 menit tanpa menambah jawaban salah.
2. **Lingkup.** Kategori tiket, klien, staf, dan durasi. Sebutkan juga yang dikecualikan.
3. **Baseline.** Angka sekarang dan cara mengukurnya.
4. **Kriteria lanjut.** Angka yang harus tercapai.
5. **Kriteria berhenti.** Kejadian yang menghentikan pilot segera.
6. **Pengamanan.** Semua draf diperiksa manusia sebelum terkirim.
7. **Data yang dikumpulkan.** Waktu, kategori hasil (diterima, disunting, dibuang), jenis kesalahan, komentar staf.
8. **Pemilik.** Satu nama yang bertanggung jawab.
9. **Tanggal keputusan.** Tanggal pasti, bukan "nanti dievaluasi".

Contoh untuk Studio Kanvas:

| Bagian | Isi |
|---|---|
| Lingkup | 100 tiket kategori "cara pakai fitur", 2 staf, 4 minggu |
| Dikecualikan | Tagihan, keamanan akun, keluhan berat |
| Kriteria lanjut | Rata-rata 7 menit atau kurang; 65 persen atau lebih diterima; nol kesalahan kritis terkirim |
| Kriteria berhenti | Satu jawaban yang membocorkan data klien lain, atau dua jawaban salah serius terkirim dalam seminggu |
| Pemilik | Kepala support |
| Keputusan | Akhir minggu kelima: lanjut, perbaiki lalu uji lagi, atau berhenti |

Tentukan kriteria **sebelum** melihat hasil. Setelah hasil keluar, godaan untuk menggeser garis sangat kuat, apalagi kalau sudah ada biaya yang keluar. Biaya yang sudah keluar itu adalah **sunk cost**: tidak bisa diambil kembali dan tidak seharusnya memengaruhi keputusan ke depan.

### Cara membandingkan dengan adil

Cara sederhana: bagi tiket secara acak, sebagian dikerjakan dengan draf AI, sebagian cara lama, dalam periode yang sama. Ini mengurangi bias musim dan jenis kasus. Kalau tidak bisa, bandingkan dengan minggu-minggu sebelumnya, tetapi catat apa yang berubah. Ingat juga efek pemakai baru: minggu pertama biasanya lambat karena belajar, sedangkan antusiasme awal bisa membuat hasil terlihat lebih baik daripada keadaan normal. Pisahkan data minggu pertama. Konsep sampel dan variasi dibahas lebih jauh di C05.

### Setelah pilot

Hasilnya bisa tiga: lanjut, perbaiki, atau berhenti. Berhenti bukan kegagalan kalau pertanyaannya terjawab dengan biaya kecil. Tulis catatan singkat: apa yang dipelajari, asumsi mana yang salah, dan kapan layak dicoba lagi. Catatan itu menjadi aset, terutama karena kemampuan dan harga model berubah cepat. Ide yang gagal tahun ini mungkin layak tahun depan, cek yang terbaru.

## 7.9 Portofolio dan Urutan Pengerjaan

Kalau ada beberapa kandidat lolos, urutkan dengan matriks sederhana.

| | Usaha rendah | Usaha tinggi |
|---|---|---|
| **Nilai tinggi** | Kerjakan dulu | Rencanakan, pecah jadi tahap |
| **Nilai rendah** | Kerjakan kalau sambil lalu | Tolak |

Untuk tim kecil, batasi satu atau dua pilot berjalan. Lebih banyak dari itu dan tidak satu pun diukur dengan benar. Pilih pilot pertama yang hasilnya terlihat cepat, risikonya rendah, dan pemakainya mau. Kemenangan kecil yang terukur membangun kepercayaan untuk langkah berikutnya.

Sebagai pemimpin, peranmu bukan menulis prompt. Peranmu memastikan pertanyaannya benar, angkanya jujur, pemiliknya ada, dan keputusan lanjut atau berhenti benar-benar diambil.

## 7.10 Bangun Sendiri atau Beli

Setelah use case dipilih, muncul pertanyaan berikutnya: memakai produk jadi, merakit dari layanan yang ada, atau membangun sendiri? Untuk software company, godaan membangun sangat besar karena terasa sebagai keahlian sendiri.

| Pilihan | Kelebihan | Kekurangan | Cocok kalau |
|---|---|---|---|
| Beli produk jadi | Cepat, ada dukungan | Kurang fleksibel, biaya per pengguna, data di pihak lain | Tugas umum, bukan pembeda bisnis |
| Rakit (model lewat API plus integrasi) | Sesuai alur kerja | Perlu pemeliharaan | Alur khas, tim punya kemampuan teknis |
| Bangun penuh, termasuk melatih model | Kendali paling besar | Mahal, butuh data dan keahlian | Jarang cocok untuk usaha kecil |

### Hitungan sederhana

Misalkan produk jadi: biaya awal Rp 2.000.000 dan Rp 1.500.000 per bulan. Rakit sendiri: biaya awal Rp 40.000.000 dan Rp 600.000 per bulan. Ini angka ilustrasi terpisah.

| Horizon | Beli | Rakit |
|---|---|---|
| 12 bulan | 20.000.000 | 47.200.000 |
| 36 bulan | 56.000.000 | 61.600.000 |

```
Titik temu: 2.000.000 + 1.500.000 n = 40.000.000 + 600.000 n
n = 38.000.000 / 900.000 = sekitar 42 bulan
```

Rakit sendiri baru lebih murah setelah sekitar tiga setengah tahun. Di bidang yang berubah secepat ini, asumsi bertahan selama itu patut diragukan. Ada alasan sah untuk tetap merakit: integrasi yang menjadi keunggulan (Bab 5), kebutuhan kendali data, atau rencana menjual solusinya kepada klien lain. Kalau alasannya yang terakhir, itu keputusan produk dan harus dihitung sebagai bisnis tersendiri, bukan dititipkan di proyek penghematan internal.

Mulailah dengan cara termurah yang bisa menjawab pertanyaan pilot. Untuk 100 tiket pertama, menyalin teks secara manual ke alat yang sudah ada (dengan data disamarkan) sering cukup. Integrasi dibuat setelah nilainya terbukti.

## 7.11 Ketika Nilainya Bukan Penghematan

Tidak semua use case dinilai dari jam yang hemat. Ambil newsletter Studio Kanvas: 8 edisi per bulan, 180 menit per edisi, Rp 60.000 per jam. Baselinenya 24 jam atau Rp 1.440.000. Dengan AI membantu riset awal dan kerangka, asumsi waktunya 100 menit per edisi, sudah termasuk cek fakta. Waktu baru sekitar 13,3 jam atau Rp 800.000, ditambah alat Rp 300.000. Penghematan hanya sekitar Rp 340.000 per bulan, dan dengan biaya awal Rp 1.500.000 payback sekitar 4,4 bulan.

Angkanya kecil. Pertanyaan yang lebih penting: apa yang dilakukan dengan 10 jam itu? Kalau dipakai untuk mewawancarai narasumber atau menambah edisi yang disukai sponsor, nilai sebenarnya ada pada pendapatan dan mutu. Nilai seperti ini sah, asal ditulis sebagai **hipotesis yang diuji**, bukan sebagai kepastian.

| Jenis nilai | Hipotesis contoh | Ukuran uji |
|---|---|---|
| Kapasitas | Bisa menerbitkan 10 edisi, bukan 8 | Edisi terbit selama 2 bulan |
| Mutu | Lebih banyak sumber primer per edisi | Jumlah sumber yang dicek |
| Pendapatan | Penawaran terkirim dalam 1 hari, bukan 4 | Waktu respons dan rasio menang |

Untuk pendapatan, hati-hati mengklaim sebab-akibat. Rasio menang bisa naik karena musim, harga, atau penjual baru. Dengan volume kecil, satu atau dua proyek sudah mengubah persentase secara mencolok. Catat angkanya, tetapi jangan menyimpulkan terlalu cepat.

Perhatikan juga risiko mutu di media. Draf yang cepat tetapi generik bisa mengikis alasan orang membaca. Ukur juga sinyal pembaca, seperti berhenti berlangganan dan balasan, bukan hanya waktu produksi.

## 7.12 Menulis Proposal Satu Halaman

Hasil analisismu harus bisa dibaca orang yang tidak ikut menghitung, misalnya pemilik usaha, mitra, atau klien. Satu halaman cukup, dengan urutan berikut.

| Bagian | Isi | Contoh ringkas |
|---|---|---|
| Masalah | Pekerjaan dan angkanya sekarang | 600 tiket berulang, 120 jam per bulan |
| Usulan | Use case dalam satu kalimat | Draf jawaban yang diperiksa staf |
| Alternatif | Termasuk tidak melakukan apa-apa | Template jawaban, rekrut satu orang paruh waktu |
| Biaya | Awal dan rutin | Rp 10 juta awal, Rp 1,4 juta rutin di luar waktu |
| Manfaat | Tiga skenario | Rp 0,85 sampai 2,65 juta per bulan sebelum risiko |
| Asumsi terlemah | Yang paling menentukan | Porsi draf yang diterima |
| Risiko | Dan pengamanannya | Jawaban salah, semua draf diperiksa |
| Keputusan diminta | Apa, berapa, sampai kapan | Izin pilot 4 minggu dengan batas biaya |

Bagian "asumsi terlemah" membuat proposalmu dipercaya. Orang yang berpengalaman tahu setiap hitungan punya titik rapuh. Kalau kamu menunjukkannya sendiri, diskusinya beralih dari "apakah kamu terlalu optimis" ke "bagaimana kita menguji asumsi itu".

Perhatikan juga bahwa yang diminta adalah izin pilot, bukan izin proyek penuh. Keputusan bertahap membuat biaya kesalahan kecil.

### Menyiapkan orang yang akan memakai

Use case yang bagus tetap gagal kalau pemakainya menolak. Libatkan mereka sejak inventaris, bukan saat peluncuran. Tanyakan bagian pekerjaan mana yang paling ingin mereka lepaskan. Jelaskan apa yang akan terjadi dengan waktu yang bebas, dan jangan menjanjikan hal yang tidak bisa kamu jamin. Beri cara mudah untuk melaporkan draf yang buruk, lalu tunjukkan bahwa laporan itu ditindaklanjuti. Adopsi di sisi klien, dengan paket layanan dan kontraknya, dibahas di Bab 10.

## 7.13 Memeriksa Kesiapan Data

Banyak use case tersandung bukan pada model, melainkan pada bahan yang harus dibacanya. Sebelum pilot, luangkan beberapa jam untuk memeriksa lima hal.

1. **Ada.** Apakah informasi yang dibutuhkan sudah tertulis? Kalau jawaban yang benar hanya ada di kepala satu orang, model tidak bisa mengambilnya. Tulis dulu.
2. **Terbaru.** Siapa yang memperbarui dokumen, dan kapan terakhir diperbarui?
3. **Konsisten.** Apakah dua dokumen memberi jawaban berbeda untuk pertanyaan yang sama?
4. **Bisa diakses.** Apakah tersimpan di tempat yang bisa dibaca sistem, bukan foto kertas atau pesan yang tercecer?
5. **Boleh dipakai.** Apakah ada data pribadi, rahasia klien, atau materi berhak cipta di dalamnya? Lihat Bab 9 dan cek aturan terbaru.

Cara cepat mengujinya: ambil 20 pertanyaan nyata, lalu minta seorang staf baru menjawab hanya dengan dokumen yang tersedia. Kalau ia tidak bisa menjawab 8 di antaranya, sistem berbasis dokumen itu juga kemungkinan besar tidak bisa. Hasil tes ini langsung memberi daftar dokumen yang perlu dibuat, dan daftar itu bermanfaat walaupun proyek AI-nya batal.

Biaya merapikan data harus masuk biaya awal. Kalau perlu 40 jam menulis dan membersihkan dokumen dengan biaya Rp 60.000 per jam, itu Rp 2.400.000 yang mengubah payback. Lebih baik angka itu muncul di proposal daripada muncul sebagai keterlambatan.

## 7.14 Menelusuri Tugas lewat Wawancara

Wawancara yang baik mencari kejadian nyata, bukan pendapat umum. Bandingkan dua pertanyaan: "Menurutmu pekerjaan apa yang bisa dibantu AI?" dan "Ceritakan pekerjaan terakhir yang membuatmu lembur." Pertanyaan pertama menghasilkan tebakan tentang teknologi. Pertanyaan kedua menghasilkan fakta tentang kerja.

Beberapa pertanyaan yang berguna:

- "Tunjukkan contoh terakhir dari awal sampai selesai."
- "Di langkah mana kamu harus mencari informasi ke tempat lain?"
- "Kapan hasilnya biasanya dikembalikan untuk diperbaiki?"
- "Kalau kamu cuti seminggu, apa yang macet?"
- "Kasus mana yang paling kamu khawatirkan salah?"
- "Cara pintas apa yang sudah kamu buat sendiri?"

Pertanyaan terakhir sering membuka hal menarik. Template di catatan pribadi, spreadsheet bantuan, atau pesan tersimpan menunjukkan di mana rasa sakitnya, sekaligus sering sudah menjadi setengah solusi.

Contoh percakapan singkat di Studio Kanvas (fiktif):

> "Berapa lama menjawab tiket?" "Ya sepuluh menit."
>
> "Boleh lihat yang barusan?" Ternyata 4 menit mencari tiket lama yang mirip, 3 menit mengecek apakah fiturnya berubah, dan 5 menit menulis.

Temuan ini mengubah rancangan. Sebagian besar waktu bukan menulis, melainkan mencari. Solusi yang menampilkan tiket mirip dan dokumentasi terkait bisa memberi nilai lebih besar dan lebih aman daripada solusi yang hanya menulis draf. Karena itu pecah menit per tugas menjadi bagian-bagiannya sebelum memutuskan apa yang dibantu.

```
Menit total = mencari + memeriksa fakta + menulis + mengirim
```

Perbaiki bagian terbesar lebih dulu, dan cek apakah perbaikannya butuh model bahasa atau cukup pencarian yang lebih baik.

## Studi Kasus: Tiga Usulan di Distributor Sumber Makmur

*Kasus fiktif. Semua angka adalah angka ilustrasi terpisah.*

Sumber Makmur adalah distributor bahan rumah tangga dan klien Studio Kanvas. Direkturnya berkata, "Kami mau pakai AI. Tolong usulkan." Studio Kanvas melakukan inventaris dua minggu dan menemukan tiga kandidat.

**P. Input pesanan.** Pesanan datang lewat email dan PDF dengan format beragam, lalu diketik ulang ke sistem. 1.500 pesanan per bulan, 6 menit per pesanan, biaya Rp 40.000 per jam. Dengan AI yang mengekstrak isi dan staf memeriksa, rata-rata 2 menit. Biaya rutin Rp 1.200.000 per bulan, biaya awal Rp 18.000.000.

**Q. Laporan penjualan mingguan.** 4 laporan per bulan, 5 jam per laporan, biaya Rp 40.000 per jam. Dengan AI, 1 jam per laporan. Biaya rutin Rp 300.000, biaya awal Rp 6.000.000.

**R. Penentuan limit kredit pelanggan.** 40 keputusan per bulan, 45 menit per keputusan. Direktur ingin model "memutuskan otomatis".

### Hitungan

| Ukuran | P | Q |
|---|---|---|
| Baseline per bulan | 6.000.000 | 800.000 |
| Waktu manusia baru | 2.000.000 | 160.000 |
| Biaya rutin | 1.200.000 | 300.000 |
| Penghematan bersih | 2.800.000 | 340.000 |
| Payback | sekitar 6,4 bulan | sekitar 17,6 bulan |

### Pembahasan

P layak diuji. Volumenya tinggi, hasil bisa dicek dengan cepat (jumlah dan total bisa dibandingkan dengan dokumen asli), dan kesalahan bisa dibatalkan sebelum barang dikirim. Pilot: satu jenis pelanggan dengan format pesanan paling sering, dengan pemeriksaan penuh.

Q tidak perlu AI dulu. Laporan yang datanya sudah terstruktur di sistem lebih baik dibuat dengan pivot table atau dashboard. AI mungkin membantu menulis komentar singkat, tetapi itu tambahan kecil, bukan proyek.

R tidak diserahkan ke model. Keputusan kredit menyentuh arus kas dan hubungan pelanggan, datanya biasanya sedikit, dan kesalahan mahal. Alternatif yang masuk akal: aturan limit yang disepakati manajemen, ditambah lembar ringkasan riwayat bayar pelanggan sebagai bahan pertimbangan manusia.

Direktur sempat kecewa karena yang paling "canggih" justru ditolak. Cara Studio Kanvas menjawab: "Kami tidak menjual AI. Kami menjual perbaikan yang bisa Bapak ukur." Itu posisi yang menguntungkan dalam jangka panjang, karena klien yang melihat angkanya terbukti akan kembali.

### Sebuah contoh dunia nyata, dibaca hati-hati

Klarna, perusahaan pembayaran asal Swedia, pada 2024 mengumumkan bahwa asisten AI-nya menangani sebagian besar percakapan layanan pelanggan. Pada 2025 perusahaan itu juga menyatakan secara terbuka bahwa akses ke agen manusia tetap penting dan menyesuaikan pendekatannya. Pelajarannya bukan "AI gagal" atau "AI berhasil", melainkan bahwa ukuran awal seperti volume yang ditangani tidak sama dengan nilai jangka panjang yang juga mencakup mutu dan kepuasan pelanggan. Detail dan perkembangan terakhirnya perlu kamu cek yang terbaru.

## Kesalahan Umum

- Memulai dari alat yang sedang populer, lalu mencari masalah untuknya.
- Menghitung penghematan waktu sebagai penghematan uang tanpa rencana pemanfaatan.
- Melupakan waktu pemeriksaan dan penanganan kasus gagal.
- Membandingkan hasil AI dengan standar sempurna, bukan dengan baseline manusia yang terukur.
- Menganggap 10 persen kasus sulit tidak penting, padahal menyerap waktu besar.
- Pilot tanpa kriteria berhenti dan tanpa tanggal keputusan.
- Memakai data contoh yang dipilih-pilih supaya terlihat bagus.
- Tidak menetapkan pemilik proses.
- Melanjutkan proyek hanya karena sudah terlanjur mengeluarkan biaya.
- Mengabaikan opsi yang lebih sederhana seperti template atau formulir.

## Rangkuman

- Use case adalah penerapan spesifik dengan pemakai, tugas, input, output, dan angka yang berubah.
- Petakan pekerjaan sampai tingkat tugas dan keputusan, lalu catat volume, waktu, akibat salah, dan cara memeriksa.
- Saring kandidat dengan nilai, kecocokan, data, keterperiksaan, dan risiko. Terapkan aturan penolakan lebih dulu.
- Baseline wajib ada sebelum klaim perbaikan.
- ROI harus memuat biaya awal, biaya rutin, waktu manusia, dan risiko kesalahan.
- Uji asumsi dengan skenario dan titik impas, serta tanyakan apakah waktu yang bebas benar-benar jadi nilai.
- Pilot menjawab pertanyaan spesifik, dengan kriteria lanjut dan berhenti yang ditulis lebih dulu.
- Kadang jawaban terbaik adalah menyederhanakan atau menstandarkan, bukan memakai AI.

## Glosarium

- **Use case**: penerapan spesifik sebuah teknologi untuk tugas tertentu dengan hasil terukur.
- **Workflow**: urutan langkah dari pemicu sampai hasil.
- **Baseline**: kondisi terukur sebelum perubahan.
- **ROI** (return on investment): manfaat bersih dibanding biaya yang dikeluarkan.
- **Payback**: lama waktu sampai manfaat menutup biaya awal.
- **Break-even** (titik impas): tingkat kinerja di mana manfaat sama dengan biaya.
- **Analisis sensitivitas**: menguji pengaruh perubahan asumsi terhadap hasil.
- **Expected error cost**: perkiraan biaya kesalahan, yaitu peluang dikalikan dampak.
- **Prototype**: uji awal kelayakan teknis.
- **Pilot**: uji terbatas dengan kerja nyata untuk mengambil keputusan.
- **Rollout**: penerapan secara luas.
- **Sunk cost**: biaya yang sudah keluar dan tidak bisa diambil kembali.

## Soal Latihan

### Bagian A: Konsep

1. Apa beda "kita pakai AI untuk admin" dengan sebuah use case? Tulis ulang menjadi use case yang bisa diukur.
2. Mengapa jabatan bukan unit analisis yang baik?
3. Sebutkan dua alasan kolom "cara memeriksa hasil" penting.
4. Mengapa penghematan jam belum tentu penghematan uang?
5. Berikan contoh tugas yang sebaiknya diselesaikan dengan aturan berbasis logika, bukan model bahasa. Jelaskan alasannya.
6. Apa beda prototype, pilot, dan rollout?
7. Mengapa kriteria lanjut dan berhenti harus ditulis sebelum pilot?

### Bagian B: Hitungan

**B1.** Sebuah tim memproses 800 dokumen per bulan, 9 menit per dokumen, biaya Rp 45.000 per jam. Dengan AI, rata-rata menjadi 3 menit. Biaya rutin Rp 900.000 per bulan dan biaya awal Rp 9.000.000. Hitung baseline, penghematan bersih, payback, dan ROI 12 bulan.

**B2.** Untuk B1, hanya 60 persen waktu yang bebas benar-benar dimanfaatkan. Hitung penghematan nyata dan payback baru.

**B3.** Untuk B1 (dengan pemanfaatan penuh), berapa menit rata-rata per dokumen pada titik impas biaya rutin?

**B4.** Untuk B1, hasil AI ternyata terbagi: 60 persen butuh 2 menit, 30 persen butuh 6 menit, 10 persen butuh 12 menit. Hitung rata-rata menit, penghematan bersih, dan payback.

**B5.** Beri skor total untuk dua kandidat dengan bobot di 7.3. Kandidat X: nilai 4, cocok 5, data 3, periksa 5, risiko 4. Kandidat Y: nilai 5, cocok 3, data 2, periksa 2, risiko 2. Mana yang kamu dahulukan dan mengapa?

### Bagian C: Kasus

**C1.** Seorang rekan di Studio Kanvas mengusulkan chatbot publik yang menjawab semua pertanyaan calon klien, termasuk harga dan tenggat proyek. Volume sekitar 40 percakapan per bulan. Nilailah usulan itu: apa risikonya, apakah volumenya cukup, apa alternatifnya, dan bagaimana pilot yang masuk akal kalau tetap ingin dicoba.

**C2.** Pilot draf jawaban tiket selesai: rata-rata 7,8 menit (target 7 atau kurang), 62 persen diterima (target 65), tidak ada kesalahan kritis. Staf menyukainya. Pemilik ingin langsung rollout karena sudah mengeluarkan Rp 8 juta. Apa rekomendasimu?

## Tugas Lapangan: Inventaris dan Satu Hitungan Jujur

Pilih salah satu: pabrik lilin keluarga atau software company.

1. **Inventaris.** Isi lembar inventaris untuk minimal 10 tugas. Sumber angka harus disebut (catatan, observasi, atau perkiraan).
2. **Pengukuran.** Untuk dua tugas teratas, catat waktu minimal 20 kasus.
3. **Saringan.** Beri skor lima kriteria dan tulis alasan satu kalimat per skor.
4. **Hitungan.** Untuk kandidat terbaik, susun baseline, biaya, tiga skenario, dan titik impas. Sertakan opsi tanpa AI sebagai pembanding.
5. **Rencana pilot.** Satu halaman, lengkap dengan kriteria lanjut, berhenti, pemilik, dan tanggal keputusan.

Untuk bisnis keluarga, bicarakan dulu dengan ayahmu sebelum mencatat apa pun, dan jelaskan bahwa yang diukur adalah pekerjaan, bukan orang. Jangan memasukkan data pelanggan ke alat AI sebelum kamu memahami ketentuannya (lihat Bab 9 dan cek aturan terbaru). Kirim hasilmu kepada Claude sebagai dosen untuk ditantang asumsinya.

## Bacaan Lanjutan

- Ajay Agrawal, Joshua Gans, dan Avi Goldfarb, *Prediction Machines*. Cara ekonom melihat di mana prediksi murah mengubah pekerjaan.
- Eric Ries, *The Lean Startup*. Cara menguji asumsi dengan eksperimen kecil.
- Douglas W. Hubbard, *How to Measure Anything*. Cara memperkirakan hal yang tampak sulit diukur.

Di Bab 8 kamu akan mempelajari cara mengukur mutu output, merancang human in the loop, dan menghadapi kegagalan, yaitu bagian yang menentukan apakah angka di pilot bisa dipercaya.
