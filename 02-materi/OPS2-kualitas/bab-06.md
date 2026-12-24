# Bab 6. Siklus PDCA dan DMAIC

> OPS2 Manajemen Kualitas dan Perbaikan Proses. Bab ini mengubah dugaan yang sudah diverifikasi menjadi perbaikan yang diuji, diukur, dan dibakukan. Semua angka contoh adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan empat tahap PDCA dan lima tahap DMAIC, serta kapan masing-masing layak dipakai.
2. Menulis target perbaikan yang terukur beserta ukuran pendamping yang menjaga agar perbaikan tidak merusak hal lain.
3. Merancang eksperimen kecil dengan prediksi tertulis, pembanding, dan aturan keputusan sebelum data dikumpulkan.
4. Mengukur dampak perubahan dengan data sebelum dan sesudah, termasuk membaca control chart proporsi secara sederhana.
5. Menghitung manfaat biaya suatu perbaikan secara jujur.
6. Menstandarkan hasil lewat SOP, control plan, pelatihan, dan audit, sehingga perbaikan tidak pudar.
7. Memimpin proyek perbaikan dalam satu halaman yang dipahami seluruh tim.

Kalau di akhir bab kamu bisa berkata, "Kami mencoba ini, hasilnya begini dibanding sebelumnya, dan sekarang ini cara kerja resminya," tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Alokasikan satu sampai dua minggu untuk membaca, lalu beberapa minggu untuk menjalankan satu siklus kecil di usahamu. Baca 6.1 sampai 6.4, lalu tulis rencana uji untuk masalahmu sendiri sebelum membaca contoh Pelita Jaya. Ketika membaca contoh, kerjakan hitungan batas kendali dan manfaat biaya sendiri. Bab ini melanjutkan Bab 5: kita anggap dugaan penyebab sudah dicek, yaitu lilin pilar sedang lebih sering cekung bila didinginkan dekat pintu karena rak dalam penuh pada gelombang sore.

## 6.1 Mengapa Perlu Siklus

Banyak perbaikan di usaha kecil berjalan begini: ada masalah, pemilik marah, muncul ide, ide langsung dijalankan di seluruh produksi, dan dua minggu kemudian semua kembali seperti semula. Tidak ada yang tahu apakah idenya manjur, karena tidak ada ukuran sebelum, tidak ada pembanding, dan tidak ada yang bertugas menjaga.

Siklus perbaikan menjawab tiga kelemahan itu. Ia memaksa kita **memprediksi** sebelum mencoba, **mencoba kecil** sebelum besar, dan **memutuskan** berdasarkan hasil. Dengan begitu kegagalan menjadi murah dan keberhasilan bisa diulang.

### PDCA

**PDCA** adalah singkatan dari Plan, Do, Check, Act. Siklus ini berakar pada pemikiran Walter Shewhart tentang metode ilmiah dalam produksi dan banyak disebarkan oleh W. Edwards Deming, yang belakangan lebih menyukai istilah **PDSA** (Plan, Do, Study, Act). Kata "Study" menekankan bahwa tahap ketiga bukan sekadar mencentang apakah rencana dijalankan, melainkan mempelajari mengapa hasilnya sesuai atau berbeda dari prediksi.

| Tahap | Pertanyaan | Keluaran |
|---|---|---|
| Plan | Apa masalahnya, apa dugaannya, apa yang kita coba, hasil apa yang kita harapkan? | Rencana uji dan prediksi |
| Do | Jalankan dalam skala kecil, catat apa yang terjadi | Data dan catatan kejadian |
| Check atau Study | Apakah hasil sesuai prediksi? Apa yang mengejutkan? | Kesimpulan dan pelajaran |
| Act | Adopsi, sesuaikan, atau tinggalkan | Standar baru atau siklus berikutnya |

Siklus ini bukan garis sekali jalan. Hasil Act menjadi masukan Plan berikutnya. Beberapa siklus kecil biasanya lebih berguna daripada satu siklus besar.

### DMAIC

**DMAIC** adalah singkatan dari Define, Measure, Analyze, Improve, Control. Ini kerangka proyek dalam **Six Sigma**, pendekatan mutu yang dikembangkan di Motorola pada 1980-an dan kemudian terkenal luas, antara lain lewat General Electric. Six Sigma menargetkan variasi yang sangat kecil; angka yang sering dikutip adalah 3,4 cacat per sejuta peluang, dengan konvensi statistik tertentu. Untuk pabrik lilin kecil, angka itu tidak perlu dikejar. Yang berguna adalah disiplin urutannya.

| Tahap | Inti | Contoh pertanyaan |
|---|---|---|
| Define | Tentukan masalah, pelanggan, batas proyek, target | Cacat apa, produk apa, sampai kapan? |
| Measure | Pastikan cara ukur benar dan catat kondisi awal | Berapa persentase cacat sekarang? |
| Analyze | Cari dan verifikasi sebab | Faktor apa yang benar-benar berpengaruh? |
| Improve | Rancang, uji, dan pilih solusi | Perubahan apa yang menurunkan cacat? |
| Control | Jaga agar hasil bertahan | Siapa memantau apa, dan apa yang dilakukan bila naik? |

### Hubungan keduanya

DMAIC bisa dibaca sebagai PDCA yang dirinci untuk masalah yang sebabnya belum diketahui. Define, Measure, dan Analyze memperpanjang Plan. Improve berisi beberapa siklus Do dan Check. Control adalah Act yang dijaga dalam waktu lama.

| Situasi | Pilihan yang masuk akal |
|---|---|
| Masalah kecil, solusi murah dan mudah dibatalkan | Satu atau beberapa siklus PDCA |
| Cacat menahun, sebab belum jelas, biaya besar | Proyek DMAIC |
| Masalah darurat keselamatan | Tahan dan amankan dulu, baru analisis |
| Perbaikan harian kecil, misalnya letak alat | Langsung coba, catat, tinjau seminggu |

Di Pelita Jaya, masalah lilin cekung cukup sedang. Kita pakai DMAIC sebagai peta besar, dengan beberapa siklus PDCA di dalam tahap Improve. Jangan sampai nama kerangka menjadi tujuan. Tim tiga orang tidak membutuhkan sabuk hijau atau hitam; mereka membutuhkan satu lembar yang jelas.

### Prediksi adalah inti belajarnya

Ada satu hal yang membedakan siklus perbaikan dari sekadar mencoba-coba: sebelum mencoba, kamu menuliskan apa yang menurutmu akan terjadi. Kalau hasilnya sesuai, pemahamanmu tentang proses bertambah kuat. Kalau meleset, kamu menemukan bagian proses yang ternyata belum kamu pahami, dan itu sering lebih berharga. Tanpa prediksi, setiap hasil terasa wajar setelah terjadi. Orang akan berkata "sudah kuduga", padahal tidak ada yang tercatat.

Prediksi tidak perlu canggih. "Cekung akan turun menjadi sekitar 2%, dan jam selesai tidak berubah" sudah cukup. Tulis juga alasannya dalam satu kalimat: "karena di data lalu rak dalam hanya sekitar 2%." Kalau nanti meleset, alasan itu yang akan kamu periksa. Dalam jangka panjang, catatan prediksi dan hasil menjadi semacam buku pengetahuan pabrik, pelengkap buku resep yang dibahas di OPS1. Pengetahuan yang selama ini hanya ada di kepala ayahmu berpindah sedikit demi sedikit ke kertas, bersama bukti mengapa sesuatu dilakukan.

## 6.2 Define: Menyepakati Masalah dan Target

Lembar pembuka proyek sering disebut **project charter**. Untuk usaha kecil, cukup setengah halaman.

| Butir | Isi Pelita Jaya (ilustrasi) |
|---|---|
| Masalah | 4,2% lilin pilar sedang cekung lebih dalam dari 2 mm (84 dari 2.000 dalam empat minggu) |
| Pelanggan terdampak | Toko pemesan yang mensyaratkan permukaan rata |
| Target | Maksimal 2% dalam delapan minggu setelah perubahan diterapkan |
| Batas proyek | Hanya lilin pilar sedang; tidak mengubah resep atau supplier |
| Ukuran utama | Persentase cekung per minggu |
| Ukuran pendamping | Persentase sumbu miring, waktu produksi per batch, insiden keselamatan |
| Penanggung jawab | Dina; pelaksana Budi; penasihat proses Pak Hasan |
| Sumber daya | Anggaran maksimal Rp 1.000.000 |

### Target yang baik

Target perbaikan sebaiknya memuat ukuran, angka awal, angka tujuan, dan batas waktu. "Kurangi cacat" tidak bisa dinilai. "Turunkan cekung dari 4,2% menjadi maksimal 2% dalam delapan minggu" bisa.

Jangan memasang target nol tanpa alasan. Target nol bisa memancing orang menyembunyikan cacat atau melonggarkan definisi. Sebaliknya, target yang terlalu mudah tidak mendorong apa pun. Gunakan data Bab 5 sebagai patokan: rak dalam sudah menghasilkan sekitar 2%, sehingga memindahkan semua cetakan ke sana masuk akal memberi sekitar 2%.

### Ukuran pendamping

Setiap perbaikan punya risiko menggeser masalah. Kalau cetakan dipindahkan lebih sering, sumbu bisa miring. Kalau tuang disebar, waktu kerja bisa memanjang. Kalau pendinginan diperlambat, jumlah batch per hari bisa turun. **Ukuran pendamping** (counter metric atau balancing measure) adalah hal yang tidak boleh memburuk. Tentukan sejak Define, bukan setelah ada keluhan.

## 6.3 Measure: Kondisi Awal dan Cara Mengukur

Sebelum mengubah apa pun, pastikan dua hal: cara mengukurnya bisa dipercaya dan kamu tahu kondisi awal (**baseline**).

### Cara ukur

Definisi cacat harus tertulis, misalnya cekung lebih dalam dari 2 mm diukur dengan penggaris melintang di atas permukaan, disertai foto batas diterima dan ditolak (lihat Bab 3). Dua orang yang memeriksa lilin yang sama harus memberi jawaban yang hampir sama. Tentukan juga **kapan** diperiksa, karena cekung bisa belum terlihat saat lilin masih hangat.

### Baseline

Pelita Jaya mencatat empat minggu sebelum perubahan, 500 lilin per minggu.

| Minggu | Diperiksa | Cekung | Persentase |
|---|---:|---:|---:|
| 1 | 500 | 24 | 4,8% |
| 2 | 500 | 19 | 3,8% |
| 3 | 500 | 22 | 4,4% |
| 4 | 500 | 19 | 3,8% |
| Total | 2.000 | 84 | 4,2% |

Angka mingguan naik turun antara 3,8% dan 4,8%. Itu penting: kalau sesudah perubahan satu minggu menunjukkan 3,8%, itu bukan perbaikan, karena sebelumnya pun sudah pernah 3,8%.

### Batas kendali sebagai pembanding

Dari Bab 4, kamu mengenal control chart. Untuk data berupa proporsi cacat, dipakai **p chart**. Rumus sederhananya:

```
p rata-rata = total cacat / total diperiksa
sigma = akar( p rata-rata x (1 - p rata-rata) / n )
UCL = p rata-rata + 3 x sigma
LCL = p rata-rata - 3 x sigma (kalau negatif, pakai 0)
```

Untuk Pelita Jaya: p rata-rata = 0,042 dan n = 500 per minggu.

```
sigma = akar(0,042 x 0,958 / 500) = 0,0090
UCL = 0,042 + 3 x 0,0090 = 0,069 (6,9%)
LCL = 0,042 - 3 x 0,0090 = 0,015 (1,5%)
```

Artinya, selama proses tidak berubah, angka mingguan diharapkan hampir selalu berada di antara 1,5% dan 6,9%. Satu minggu di 2% masih bisa terjadi secara wajar. Itulah sebabnya kita tidak boleh merayakan satu minggu yang bagus. Empat minggu baseline juga sebenarnya masih sedikit untuk membentuk batas yang kokoh; anggap batas ini sementara.

### Rencana pengumpulan data

Sebelum mencatat apa pun, sepakati rencananya dalam tabel kecil. Ini mencegah kejadian umum: dua minggu data terkumpul, lalu baru sadar ada kolom penting yang tidak diisi.

| Ukuran | Definisi operasional | Sumber | Siapa | Kapan |
|---|---|---|---|---|
| Cekung | Lebih dalam dari 2 mm, penggaris melintang | Inspeksi akhir | Budi | Sebelum dikemas |
| Posisi pendinginan | Area A dekat pintu, area B rak dalam | Nomor posisi di rak | Penuang | Saat tuang |
| Sumbu miring | Lebih dari batas pada foto contoh | Inspeksi akhir | Budi | Sebelum dikemas |
| Jam selesai | Cetakan terakhir diletakkan | Buku produksi | Penuang | Setiap sore |
| Insiden | Tumpahan, percikan, luka, sekecil apa pun | Buku kejadian | Siapa saja | Saat terjadi |

**Definisi operasional** (operational definition) artinya definisi yang cukup rinci sehingga dua orang akan mencatat hal yang sama. "Cekung parah" bukan definisi operasional. "Lebih dalam dari 2 mm diukur dengan penggaris melintang" adalah definisi operasional.

Formulirnya harus bisa diisi dengan tangan yang sibuk. Satu lembar per hari dengan kotak centang biasanya lebih baik daripada aplikasi yang harus dibuka di ponsel dekat tungku. Kalau pengisian memakan lebih dari beberapa detik per batch, ia akan diisi dari ingatan di akhir hari, dan data dari ingatan tidak bisa dipercaya.

Catat juga kejadian luar biasa di kolom keterangan: listrik mati, parafin lot baru, pesanan mendadak, pengganti karyawan. Catatan pendek seperti ini sering menjadi satu-satunya cara menjelaskan titik aneh di grafik beberapa minggu kemudian.

## 6.4 Improve: Merancang Eksperimen Kecil

Eksperimen kecil bukan sekadar "coba saja dulu". Ia punya pertanyaan, prediksi, pembanding, dan aturan keputusan.

### Daftar isian rencana uji

1. **Pertanyaan.** Apa yang ingin kita ketahui?
2. **Perubahan.** Apa tepatnya yang diubah?
3. **Yang dijaga tetap.** Apa yang tidak boleh ikut berubah?
4. **Prediksi.** Angka berapa yang kita harapkan?
5. **Skala dan durasi.** Berapa unit, berapa hari?
6. **Data.** Siapa mencatat, di formulir apa?
7. **Ukuran pendamping.** Apa yang diawasi agar tidak rusak?
8. **Aturan keputusan.** Hasil seperti apa yang membuat kita adopsi, sesuaikan, atau tinggalkan?
9. **Keselamatan.** Risiko apa dan bagaimana dikendalikan?

Butir delapan ditulis **sebelum** data masuk. Kalau ditulis sesudahnya, orang cenderung menafsirkan hasil apa pun sebagai keberhasilan.

### Ubah satu hal

Untuk tim yang baru belajar, ubah satu faktor per siklus. Kalau kamu menambah rak, mengganti parafin, dan menurunkan suhu tuang sekaligus lalu cekung turun, kamu tidak tahu mana yang berjasa, mana yang tidak perlu, dan mana yang diam-diam merugikan. Ada teknik yang menguji beberapa faktor sekaligus secara teratur, dan untuk suhu, takaran, serta waktu pendinginan itulah yang dibahas di Bab 8.

### Pembanding dan pengacakan

Pembanding yang baik berjalan **pada waktu yang sama** dengan perubahan. Kalau hasil baru dibandingkan dengan bulan lalu, perbedaan musim, bahan, dan orang ikut tercampur. Bila memungkinkan, bagi satu batch menjadi dua kelompok dan pilih cetakan untuk tiap kelompok secara acak, misalnya dengan undian. Bila tidak memungkinkan, seperti ketika perubahan berupa rak yang berlaku untuk semua, gunakan data sebelum yang cukup panjang dan pantau sesudahnya.

### Ukuran sampel secara kasar

Dengan cacat sekitar 4%, seratus lilin rata-rata hanya berisi empat cacat. Selisih antara empat dan dua cacat mudah terjadi karena kebetulan. Siklus pertama yang kecil boleh dipakai untuk memeriksa apakah cara kerja baru **bisa dijalankan** dan tidak menimbulkan masalah baru, sedangkan bukti penurunan cacat dikumpulkan dalam siklus yang lebih panjang. Jangan menuntut satu uji kecil menjawab dua pertanyaan itu.

### Keselamatan tidak ikut dikorbankan

Rak baru, perpindahan cetakan berisi parafin panas, atau perubahan alur bisa menambah risiko tumpahan dan luka bakar. Tanyakan sebelum uji: apakah rak stabil, apakah jauh dari sumber api, apakah jalur orang tetap lapang? Kalau ada keraguan, jangan jalankan sampai dibereskan.

### Memilih solusi mana yang diuji lebih dulu

Kalau ada beberapa pilihan, gambarkan kisi dua sumbu: besar **dampak** yang diharapkan dan besar **usaha** (biaya, waktu, gangguan).

| | Usaha rendah | Usaha tinggi |
|---|---|---|
| Dampak tinggi | Kerjakan dulu | Rencanakan sebagai proyek |
| Dampak rendah | Kerjakan bila sempat | Hindari |

Di Pelita Jaya, menyebar jadwal tuang tergolong usaha rendah dengan dampak yang diperkirakan tinggi. Menambah rak sedang di biaya dengan dampak tinggi. Menegur karyawan murah tetapi dampaknya rendah. Kisi ini hanya alat memilah, bukan rumus. Perkiraan dampak dan usaha di dalamnya juga dugaan, dan tugas uji adalah memeriksanya.

Tambahkan satu saringan di atas segalanya: **apakah bisa dibatalkan**. Perubahan yang mudah dikembalikan boleh dicoba dengan cepat. Perubahan yang sulit dibatalkan, misalnya membongkar tata letak, membeli alat besar, atau meneken kontrak supplier, pantas diuji dalam bentuk tiruan murah lebih dulu. Sebelum membeli rak, misalnya, tim bisa meminjam meja untuk seminggu dan melihat apakah ruangnya memang cukup.

## 6.5 Menjalankan Dua Siklus di Pelita Jaya

Bab 5 menunjuk ke rak dalam yang tidak cukup pada gelombang sore. Tim menimbang beberapa pilihan: menyebar jadwal tuang (gratis), menambah rak (berbiaya), dan memberi tanda larangan (gratis tetapi lemah). Mereka mulai dari yang murah.

### Siklus 1: menyebar tuang

**Plan.** Tuang sore dipecah menjadi dua gelombang, sehingga semua cetakan bisa masuk rak dalam. Prediksi: cekung tidak lebih dari 2,5%. Uji dua hari, 200 lilin. Ukuran pendamping: sumbu miring dan jam selesai. Aturan keputusan: adopsi bila cekung sesuai prediksi **dan** jam selesai tidak mundur lebih dari 15 menit.

**Do.** Dijalankan dua hari. Ternyata pada hari kedua, cetakan gelombang pertama harus digeser untuk memberi tempat gelombang kedua.

**Study.** Cekung 4 dari 200 (2%). Prediksi cekung terpenuhi, tetapi jam selesai mundur sekitar 40 menit dan ada 3 lilin sumbu miring yang diduga akibat penggeseran cetakan yang belum keras.

**Act.** Sesuaikan, jangan adopsi. Keputusan ini mengikuti aturan yang sudah ditulis. Tanpa aturan itu, tim mudah tergoda berkata "cekungnya sudah turun, lanjut saja" dan baru merasakan lembur sebulan kemudian.

Siklus ini tidak gagal. Ia memberi dua pelajaran murah: menghindari penggeseran cetakan, dan kapasitas rak memang kurang, bukan hanya jadwalnya.

### Siklus 2: menambah rak di bagian dalam

**Plan.** Tambah satu rak di bagian dalam (biaya ilustrasi Rp 900.000), jauh dari tungku dan tidak menghalangi jalur, sehingga satu gelombang sore muat tanpa cetakan dekat pintu. Prediksi: cekung sekitar 2% dan jam selesai tetap. Uji satu minggu penuh. Aturan keputusan: adopsi bila cekung di bawah 3%, sumbu miring tidak naik, jam selesai tidak mundur, dan tidak ada kejadian keselamatan.

**Do.** Rak dipasang, diperiksa kestabilannya, lalu dipakai seminggu. Nomor posisi cetakan tetap dicatat supaya bisa dipastikan tidak ada yang kembali ke dekat pintu.

**Study.** Cekung 11 dari 500 (2,2%). Sumbu miring tidak naik, jam selesai normal, tidak ada kejadian keselamatan. Satu hal mengejutkan: karyawan masih menaruh dua cetakan di dekat pintu pada hari Jumat karena rak baru dipakai menaruh kardus kosong.

**Act.** Adopsi dengan satu tambahan: rak baru diberi label "khusus cetakan basah" dan kardus diberi tempat sendiri. Ini contoh kecil bahwa standar harus menjaga **kondisi** yang membuat perbaikan bekerja, bukan hanya perubahannya.

### Mengukur dampak setelah diterapkan

Minggu uji pada siklus 2 dihitung sebagai minggu ke-5. Tim terus mencatat sampai minggu ke-12.

| Minggu | Cekung (dari 500) | Persentase |
|---|---:|---:|
| 5 | 11 | 2,2% |
| 6 | 9 | 1,8% |
| 7 | 12 | 2,4% |
| 8 | 8 | 1,6% |
| 9 | 10 | 2,0% |
| 10 | 9 | 1,8% |
| 11 | 11 | 2,2% |
| 12 | 10 | 2,0% |

Minggu 5 sampai 8 berjumlah 40 dari 2.000 (2,0%), minggu 9 sampai 12 juga 40 dari 2.000 (2,0%).

Bagaimana menilainya? Tidak satu pun titik keluar di bawah LCL 1,5%. Kalau hanya melihat aturan "titik di luar batas", kamu bisa keliru menyimpulkan tidak ada perubahan. Tetapi ada pola lain: **delapan minggu berturut-turut berada di bawah garis tengah 4,2%**. Dalam banyak aturan control chart, deretan sepanjang itu (Bab 4 memakai delapan; pedoman lain ada yang memakai tujuh atau sembilan) dianggap tanda bahwa proses sudah berubah. Peluang delapan lemparan koin semuanya jatuh ke satu sisi tertentu hanya sekitar 1 dari 256, sebagai gambaran kasar.

Setelah perubahan terbukti, hitung batas kendali **baru** dari data sesudahnya (p rata-rata 2,0%), supaya kenaikan kembali ke 3% atau 4% bisa terdeteksi. Memakai batas lama akan membuat kemunduran tersembunyi di dalam batas yang terlalu longgar.

### Hasil pendamping

| Ukuran | Sebelum | Sesudah | Penilaian |
|---|---|---|---|
| Cekung | 4,2% | 2,0% | Target tercapai |
| Sumbu miring | Tidak berubah berarti | Tidak berubah berarti | Aman |
| Jam selesai | Normal | Normal | Aman |
| Kejadian keselamatan | Tidak ada | Tidak ada | Aman, terus dipantau |

### Siklus 3: sisa cacat dan hasil yang tidak menentukan

Setelah dua siklus, tersisa sekitar 2% cekung di rak dalam. Pak Hasan menduga ini soal tuang kedua, yaitu mengisi ulang cekungan kecil saat lilin belum mengeras penuh. Ada yang melakukannya, ada yang tidak.

**Plan.** Lima batch berisi 40 cetakan, semuanya di rak dalam. Tiap batch, 20 cetakan diberi tuang kedua dan 20 tidak, dipilih dengan undian. Prediksi: tanpa tuang kedua sekitar 3%, dengan tuang kedua sekitar 1%. Ukuran pendamping: waktu tambahan per batch dan bekas garis di permukaan. Aturan keputusan: adopsi bila selisihnya jelas dan waktu tambahan tidak lebih dari 10 menit per batch.

**Do.** Kelima batch dijalankan. Total 100 cetakan per kelompok.

**Study.** Tanpa tuang kedua: 3 cekung. Dengan tuang kedua: 1 cekung. Waktu tambahan 8 menit per batch.

Angkanya persis sesuai prediksi, dan godaan untuk menyatakan sukses besar. Tetapi lihat jumlahnya: selisih dua lilin. Kalau satu lilin saja berpindah kelompok, hasilnya menjadi 2 lawan 2. Data ini tidak bisa membedakan antara "tuang kedua membantu" dan "kebetulan".

**Act.** Sesuaikan: teruskan pengumpulan data dengan cara yang sama selama beberapa minggu sampai jumlah cacat di tiap kelompok cukup, sambil mencatat bekas garis. Atau, kalau tambahan waktunya dirasa murah dan tidak ada efek buruk, putuskan memakainya sambil memantau p chart, dan tulis dengan jujur bahwa manfaatnya belum terbukti. Dua pilihan itu sah. Yang tidak sah adalah menulis di SOP bahwa "tuang kedua terbukti menurunkan cacat".

Perhatikan pelajaran yang lebih besar. Makin rendah tingkat cacat, makin banyak data yang dibutuhkan untuk membuktikan perbaikan berikutnya. Pada tahap tertentu, biaya membuktikan lebih besar daripada manfaatnya, dan waktu tim lebih baik dipakai untuk jenis cacat lain yang lebih besar.

## 6.6 Menghitung Manfaat dengan Jujur

Penurunan dari 4,2% ke 2,0% berarti 2,2 lilin lebih sedikit per 100. Pada 2.000 lilin per empat minggu, itu 44 lilin. Misalkan setiap lilin cekung menambah biaya Rp 3.000 untuk dilelehkan ulang, tenaga, dan sumbu yang terbuang (angka ilustrasi).

```
Penghematan per 4 minggu = 44 x Rp 3.000 = Rp 132.000
Lama balik modal = Rp 900.000 / Rp 132.000 = sekitar 6,8 periode
                 = sekitar 27 minggu
```

Sekitar setengah tahun untuk balik modal. Itu layak, tetapi bukan keajaiban. Ada manfaat lain yang belum masuk hitungan, seperti keluhan yang berkurang, risiko kehilangan pelanggan, dan waktu rapat yang terbuang. Manfaat itu nyata tetapi sulit diberi angka. Sebutkan di lembar proyek, jangan dipaksakan menjadi rupiah yang mengada-ada.

Ada pula jebakan sebaliknya: biaya yang dilupakan. Waktu Dina dan Budi untuk mengumpulkan data, ruang lantai yang dipakai rak, dan perawatan rak adalah biaya. Untuk perbaikan kecil, mencatatnya secara kualitatif sudah cukup.

Periksa juga apakah penghematan benar menjadi uang. Lilin cekung yang biasanya dilelehkan ulang tidak membuang seluruh parafin. Kalau waktu yang dihemat tidak dipakai untuk pekerjaan lain, penghematan tenaga tidak muncul di kas. Cara menghitung biaya dan keputusan investasi yang lebih rinci dipelajari di C02 dan C03.

### Dari uji kecil ke seluruh produksi

Sesuatu yang berhasil pada 200 lilin belum tentu berhasil pada 2.000. Sebelum memperluas, tanyakan:

- Apakah kondisi uji mewakili hari sibuk, atau hanya hari tenang?
- Apakah yang menjalankan uji orang paling terampil? Bagaimana bila orang lain?
- Apakah bahan, cetakan, dan ukuran lilin lain ikut terdampak?
- Apakah ada kondisi musim yang belum dialami, misalnya bulan yang lebih panas atau lebih lembap?

Perluasan sebaiknya bertahap: satu jenis produk, lalu satu gelombang penuh, lalu semua. Di setiap tahap, jaga kemungkinan kembali ke cara lama. Kalau pesanan musim ramai datang dan jumlah cetakan naik dua kali, rak tambahan bisa penuh lagi. Tulis itu sebagai risiko di control plan, lengkap dengan tanda peringatannya, misalnya jumlah cetakan sore melebihi kapasitas rak.

## 6.7 Control: Menstandarkan Hasil

Perbaikan yang tidak dibakukan biasanya memudar. Orang baru tidak tahu alasannya, rak dipakai untuk kardus, lalu cetakan kembali ke dekat pintu. Taiichi Ohno menekankan pentingnya standar kerja sebagai dasar perbaikan: tanpa standar, tidak ada titik tumpu untuk tahu apakah sesuatu berubah.

Siklus untuk menjaga standar kadang disebut **SDCA** (Standardize, Do, Check, Act). PDCA menaikkan tingkat proses, SDCA menahannya agar tidak merosot.

### Empat alat penjaga

1. **SOP yang diperbarui.** Format satu halaman seperti di OPS1. Cantumkan aturan posisi pendinginan dan alasannya dalam satu kalimat, karena orang lebih patuh pada aturan yang dipahami. Beri nomor versi dan tanggal.
2. **Tanda visual.** Label rak, garis lantai yang menandai area terlarang, foto contoh cekung diterima dan ditolak di dekat meja inspeksi.
3. **Pelatihan.** Setiap orang mencoba sekali di bawah pengamatan, termasuk orang pengganti. Ayahmu pun perlu tahu mengapa caranya berubah, dan idealnya ikut menjelaskannya.
4. **Audit singkat.** Seseorang memeriksa sekali seminggu, lima menit, apakah standar dijalankan.

Kalau bisa, buat cara yang salah menjadi sulit dilakukan, misalnya cetakan hanya bisa diletakkan di area yang benar. Rancangan seperti ini dibahas di Bab 9.

### Control plan

**Control plan** adalah tabel yang menjawab: apa yang dipantau, seberapa sering, siapa, dan apa yang dilakukan bila menyimpang.

| Yang dipantau | Batas | Frekuensi | Penanggung jawab | Reaksi bila menyimpang |
|---|---|---|---|---|
| Posisi cetakan | Tidak ada di area pintu | Setiap gelombang sore | Penuang | Pindahkan sebelum mengeras, catat penyebab |
| Rak pendingin | Kosong dari barang lain | Setiap pagi | Budi | Bereskan, tanyakan mengapa terisi |
| Persentase cekung | Di bawah batas kendali baru | Mingguan | Dina | Cari perubahan minggu itu, lakukan 5 Why |
| SOP versi terbaru | Sesuai dinding | Bulanan | Dina | Ganti salinan lama |

Kolom reaksi adalah yang paling sering kosong. Grafik yang dipasang di dinding tanpa rencana reaksi hanya menjadi hiasan.

### Rapat tinjauan

Jadwalkan tinjauan pada satu, tiga, dan enam bulan. Tanyakan: apakah angkanya bertahan, apakah standarnya masih dijalankan, apakah kondisi berubah (musim, pesanan naik, supplier baru)? Lilin cekung bisa kembali bila pesanan melonjak dan rak penuh lagi. Kebiasaan rapat harian dan peran karyawan dibahas lebih luas di Bab 10.

### Serah terima kepada orang yang menjaga

Proyek perbaikan sering berakhir saat penggagasnya pindah perhatian. Karena itu, serah terima perlu disengaja. Tentukan **pemilik proses** (process owner), yaitu orang yang bertanggung jawab atas hasilnya setelah proyek selesai, bukan orang yang mengerjakan proyeknya. Di Pelita Jaya, Dina memimpin proyek, tetapi penjaga harian sebaiknya Budi atau orang yang memang berada di area produksi, dengan Dina meninjau bulanan.

Pendelegasian yang baik di sini memuat empat hal: hasil yang diharapkan (cekung di bawah batas kendali baru), wewenang (boleh menghentikan penuangan bila rak tidak siap), cara melapor (angka mingguan di papan, ditambah pesan bila ada titik di luar batas), dan kapan meminta bantuan. Tanpa wewenang menghentikan atau mengubah, penanggung jawab hanya pencatat, bukan pemilik.

Kalau bisnismu ingin suatu hari berjalan tanpa bergantung pada satu orang, termasuk kamu, momen serah terima inilah latihan kecilnya.

## 6.8 Membaca Hasil: Adopsi, Sesuaikan, atau Tinggalkan

Tahap Act memiliki tiga pilihan, dan ketiganya sah.

| Keputusan | Kapan | Langkah |
|---|---|---|
| Adopsi (adopt) | Prediksi terpenuhi dan ukuran pendamping aman | Bakukan, latih, pantau |
| Sesuaikan (adapt) | Sebagian terpenuhi atau ada efek samping | Ubah rancangan, jalankan siklus baru |
| Tinggalkan (abandon) | Tidak berpengaruh atau merugikan | Kembalikan cara lama, catat alasannya |

Tinggalkan bukan kekalahan. Sebuah usaha yang tidak pernah meninggalkan percobaan mungkin tidak benar-benar menguji apa pun.

### Jebakan dalam membaca hasil

- **Efek perhatian.** Orang bekerja lebih hati-hati saat tahu sedang diamati. Hasil dua hari pertama bisa terlalu bagus.
- **Kembali ke rata-rata** (regression to the mean). Proyek sering dimulai setelah minggu yang sangat buruk. Minggu berikutnya cenderung lebih baik bahkan tanpa tindakan apa pun.
- **Musim dan bahan.** Perubahan suhu ruang atau lot parafin bisa terjadi bersamaan dengan perubahanmu.
- **Definisi bergeser.** Pemeriksa yang ingin proyek berhasil bisa tanpa sadar melonggarkan batas.

Penawarnya: baseline beberapa minggu, definisi tertulis, pemeriksa yang tidak tahu kelompok bila bisa, dan memantau lebih lama sebelum merayakan.

## 6.9 Lembar A3: Seluruh Cerita dalam Satu Halaman

**A3** adalah ukuran kertas, dan di Toyota dipakai sebagai nama laporan pemecahan masalah satu halaman. Kekuatannya bukan pada format, melainkan pada keterbatasan ruang yang memaksa orang berpikir jernih. Isinya kira-kira:

| Kotak | Isi ringkas Pelita Jaya |
|---|---|
| 1. Latar belakang | Keluhan permukaan cekung dari toko pemesan |
| 2. Kondisi awal | 4,2% (84 dari 2.000), grafik mingguan |
| 3. Target | Maksimal 2% dalam delapan minggu |
| 4. Analisis | Posisi dekat pintu, rak dalam penuh saat sore |
| 5. Tindakan diuji | Sebar tuang (disesuaikan), tambah rak (diadopsi) |
| 6. Hasil | 2,0% selama delapan minggu, pendamping aman |
| 7. Standar | SOP, label rak, control plan |
| 8. Belum selesai | Sisa 2%, diduga soal tuang kedua |

Kotak 8 memberi bahan siklus berikutnya. Berikutnya tim bisa menguji tuang kedua dengan rancangan serupa.

Cara memakai A3 sebagai alat kepemimpinan: minta penanggung jawab menulisnya sendiri, lalu ajukan pertanyaan, bukan jawaban. "Dari mana kamu tahu itu sebabnya?" dan "Apa yang akan kamu lakukan bila hasilnya tidak muncul?" melatih orang berpikir lebih daripada perintah.

## 6.10 PDCA untuk Pekerjaan Tanpa Mesin: Studio Kanvas

Studio Kanvas (fiktif) dari Bab 5 menemukan video tanpa brief tertulis jauh lebih sering direvisi lebih dari dua putaran. Ringkasan proyeknya (angka ilustrasi terpisah):

- **Define.** Turunkan video yang direvisi lebih dari dua putaran dari 30% menjadi maksimal 15% dalam dua bulan. Ukuran pendamping: waktu dari permintaan sampai mulai produksi.
- **Measure.** Baseline 18 dari 60 video.
- **Analyze.** Pekerjaan tanpa brief lebih sering direvisi, setelah dicek tidak terpusat pada satu klien.
- **Improve.** Siklus 1: brief satu halaman wajib pada satu klien selama dua minggu. Ternyata formulir terlalu panjang, klien tidak mengisi. Siklus 2: lima pertanyaan inti, diisi bersama lewat panggilan sepuluh menit.
- **Control.** Proyek tidak masuk antrean produksi sebelum brief disetujui. Ditinjau tiap bulan.

Setelah sebulan, 4 dari 24 video (sekitar 17%) direvisi lebih dari dua putaran. Itu mendekati target, tetapi 24 video adalah jumlah kecil: satu atau dua video saja mengubah persentasenya beberapa poin. Tim memutuskan meneruskan dan menilai ulang bulan depan, bukan menyatakan sukses.

## 6.11 Memimpin Perubahan di Usaha Keluarga

Bagian teknis PDCA relatif mudah. Bagian yang sulit adalah mengubah kebiasaan orang yang sudah bekerja dengan cara tertentu bertahun-tahun, sering kali dengan hasil yang cukup baik. Penolakan bukan selalu keras kepala. Sering ada alasan yang masuk akal di baliknya.

| Bentuk keberatan | Kemungkinan alasan | Tanggapan yang berguna |
|---|---|---|
| "Dari dulu juga begini dan jalan" | Pengalaman sukses lama | Akui, lalu tunjukkan apa yang berubah: pesanan, produk, standar pelanggan |
| "Nanti saja, lagi banyak pesanan" | Takut target produksi terganggu | Pilih uji kecil di hari sepi, batasi durasi |
| "Catat-mencatat itu buang waktu" | Belum merasakan manfaatnya | Sederhanakan formulir, perlihatkan hasil dengan cepat |
| "Kamu baru belajar, belum tahu" | Khawatir wibawa | Ajak beliau menjadi penentu prediksi dan penguji |
| Diam, lalu kembali ke cara lama | Tidak pernah diajak memutuskan | Libatkan sejak Define, jangan hanya saat Control |

Cara yang paling sering berhasil adalah membuat orang ikut memiliki uji itu. Minta ayahmu menebak hasilnya sebelum data masuk. Kalau tebakannya benar, ia mendapat kredit. Kalau meleset, ia sendiri yang menyaksikan datanya, bukan menerima vonis darimu.

Ada juga batas yang perlu dihormati. Sebagian keputusan memang milik pemilik usaha, misalnya uang untuk rak atau perubahan yang menyangkut pelanggan utama. Peranmu adalah menyiapkan pilihan dengan bukti yang jelas, termasuk ketidakpastiannya, lalu menerima keputusannya. Calon penerus yang memaksakan perubahan tanpa restu mungkin memenangkan satu uji tetapi kehilangan kepercayaan untuk sepuluh uji berikutnya.

Untuk perusahaan software-mu, prinsip yang sama berlaku. Tim kecil lebih mau mengikuti perubahan alur kerja yang mereka rancang sendiri dan yang punya tanggal tinjauan, daripada aturan yang diumumkan begitu saja. Tulis "kita coba dua minggu, lalu putuskan bersama" dan benar-benar tinjau pada tanggalnya. Kalau tanggal tinjauan selalu terlewat, orang belajar bahwa uji hanyalah cara halus memberlakukan aturan permanen.

## 6.12 Latihan Terpandu: Warna Belang di Toko Lilin Sari

Sebelum mengerjakan tugasmu sendiri, ikuti satu contoh singkat dari awal sampai akhir. Toko Lilin Sari (fiktif) dari studi kasus Bab 5 menemukan 6% lilin merah belang, dan dugaan terkuat adalah adukan yang terlalu singkat. Semua angka di bawah ini ilustrasi terpisah.

### Define dan Measure

Masalah: 36 dari 600 lilin merah belang dalam tiga minggu. Target: maksimal 2% dalam enam minggu. Ukuran pendamping: jumlah batch per hari. Definisi belang: ada perbedaan warna yang terlihat dari jarak satu lengan di bawah lampu meja inspeksi, dibandingkan dengan foto contoh. Baseline rata-rata 6% dengan sekitar 200 lilin per minggu. Batas kendali sementara:

```
sigma = akar(0,06 x 0,94 / 200) = 0,0168
UCL = 0,06 + 3 x 0,0168 = 0,110 (11,0%)
LCL = 0,06 - 3 x 0,0168 = 0,010 (1,0%)
```

Batasnya lebar karena jumlah per minggu kecil. Satu minggu bagus di 2% sama sekali belum berarti apa-apa.

### Analyze dan Improve

"Adukan singkat" dan "adukan penuh" harus diberi arti dulu. Tim menetapkan adukan penuh sebagai waktu aduk tertentu yang diukur dengan timer murah, ditentukan setelah mencoba beberapa lama aduk pada panci kecil dan melihat kapan serbuk pewarna tidak lagi terlihat. Angkanya tidak perlu sama dengan usaha lain, dan harus ditemukan untuk pewarna dan panci milik sendiri.

Uji: enam batch, tiga diaduk seperti biasa dan tiga diaduk penuh, urutannya diacak dengan undian supaya tidak semua adukan penuh jatuh pagi hari. Prediksi: adukan penuh menurunkan belang menjadi sekitar 2%. Aturan keputusan: adopsi bila belang di bawah 3% dan jumlah batch per hari tidak berkurang. Karena uji ini kecil, hasilnya hanya untuk memastikan cara kerja baru layak, lalu pemantauan mingguan yang mengumpulkan bukti.

### Control

Bila diadopsi, SOP mencantumkan lama aduk dan alasannya, timer ditempel di dekat panci, dan penanggung jawab mencatat belang per minggu di p chart. Kalau belang kembali naik walaupun waktu aduk dijalankan, itu petunjuk untuk memeriksa dugaan lain, terutama pewarna. Keputusan supplier baru diambil setelah data itu ada, bukan sebelumnya.

Perhatikan bahwa contoh ini hampir tidak membutuhkan uang. Banyak perbaikan terbaik di usaha kecil berupa menentukan sesuatu yang selama ini dikira-kira, lalu menjadikannya bagian dari cara kerja.

## Studi Kasus: Tiga Perubahan Sekaligus

Pak Darto (fiktif) punya usaha lilin kecil. Cacat retak naik menjadi 7% pada bulan Juli. Ia langsung melakukan tiga hal pada hari yang sama: mengganti supplier parafin, menurunkan suhu tuang, dan memindahkan area pendinginan. Bulan Agustus retak menjadi 3%. Pak Darto menyimpulkan supplier baru lebih baik, lalu meneken pesanan besar untuk enam bulan.

Pada bulan Oktober retak naik lagi. Tidak ada yang tahu apakah penyebabnya musim, suhu tuang yang pelan-pelan kembali ke kebiasaan lama, area pendinginan yang penuh, atau lot parafin. Pak Darto pun terikat pesanan dari supplier yang belum terbukti lebih baik, padahal harganya lebih tinggi.

Kalau dijalankan dengan siklus, urutannya kira-kira begini:

1. Tahan produk retak agar tidak sampai pelanggan, dan catat lot, suhu, posisi, serta penuang.
2. Verifikasi dugaan dengan data (Bab 5).
3. Uji perubahan yang gratis dan mudah dibatalkan lebih dulu, satu per satu, dengan pembanding.
4. Baru uji parafin baru dalam jumlah kecil, pada batch yang sama dengan lot lama.
5. Putuskan pesanan besar setelah ada bukti dan setelah control plan dibuat.

Pertanyaan diskusi:

1. Mengapa penurunan dari 7% ke 3% tidak membuktikan supplier lebih baik?
2. Apa yang hilang dari usaha Pak Darto selain uang pesanan besar?
3. Kalau kamu anaknya, apa kalimat pertama yang akan kamu ucapkan untuk mengajaknya menguji lagi tanpa membuatnya merasa disalahkan?

## Kesalahan Umum

- **Melewatkan baseline.** Tanpa angka awal, tidak ada yang bisa dibuktikan.
- **Menulis aturan keputusan setelah melihat hasil.** Keputusan menjadi pembenaran.
- **Mengubah banyak hal sekaligus.** Pengaruh tiap perubahan tidak bisa dipisahkan.
- **Langsung menerapkan penuh.** Kesalahan menjadi mahal.
- **Hanya melihat ukuran utama.** Masalah berpindah ke waktu, sumbu, atau keselamatan.
- **Merayakan satu minggu bagus.** Variasi wajar bisa menipu.
- **Berhenti di Do.** Percobaan yang tidak dipelajari hanya menambah kesibukan.
- **Lupa Control.** Cacat kembali dalam beberapa bulan.
- **Standar tanpa alasan.** Orang menganggapnya aturan baru yang boleh diabaikan saat sibuk.
- **Memaksa DMAIC pada masalah sepele.** Kertas lebih banyak daripada manfaat.

## Rangkuman

PDCA adalah siklus merencanakan, mencoba, mempelajari, dan bertindak; DMAIC merinci jalur yang sama untuk masalah yang sebabnya perlu dicari dan hasilnya perlu dijaga. Define menyepakati masalah, target, dan ukuran pendamping. Measure memastikan cara ukur dan baseline. Analyze memverifikasi sebab. Improve menguji perubahan dalam siklus kecil dengan prediksi dan aturan keputusan tertulis. Control membakukan lewat SOP, tanda, pelatihan, control plan, dan tinjauan.

Contoh Pelita Jaya menunjukkan satu siklus yang disesuaikan dan satu yang diadopsi, penurunan cekung dari 4,2% menjadi 2,0% yang terlihat sebagai pola delapan minggu di bawah garis tengah, dan balik modal rak sekitar setengah tahun. Hasil perbaikan selalu dibaca bersama ukuran pendamping dan dengan kewaspadaan pada kebetulan.

## Glosarium

| Istilah | Arti |
|---|---|
| PDCA / PDSA | Plan, Do, Check atau Study, Act |
| DMAIC | Define, Measure, Analyze, Improve, Control |
| Six Sigma | Pendekatan mutu berbasis data untuk mengurangi variasi dan cacat |
| Project charter | Lembar singkat berisi masalah, target, batas, dan penanggung jawab |
| Baseline | Kondisi awal sebelum perubahan |
| Ukuran pendamping | Ukuran yang tidak boleh memburuk karena perubahan |
| p chart | Control chart untuk proporsi cacat |
| SDCA | Standardize, Do, Check, Act |
| Control plan | Rencana pemantauan dan reaksi |
| A3 | Laporan pemecahan masalah satu halaman |
| Regression to the mean | Kecenderungan nilai ekstrem diikuti nilai yang lebih biasa |
| Adopt, adapt, abandon | Adopsi, sesuaikan, tinggalkan |

## Soal Latihan

### Bagian A: Konsep

**A1.** Mengapa Deming lebih menyukai kata "Study" daripada "Check"?

**A2.** Sebutkan lima tahap DMAIC beserta satu keluaran tiap tahap.

**A3.** Apa fungsi aturan keputusan yang ditulis sebelum uji?

**A4.** Beri contoh perbaikan yang menurunkan ukuran utama tetapi merusak ukuran pendamping.

**A5.** Jelaskan bedanya PDCA dengan SDCA.

**A6.** Mengapa satu minggu dengan cacat rendah belum membuktikan perbaikan?

### Bagian B: Hitungan dan Penerapan

**B1.** Baseline sebuah usaha: cacat rata-rata 6% dari 400 unit per minggu. (a) Hitung sigma, UCL, dan LCL. (b) Setelah perubahan, empat minggu berikutnya menghasilkan 14, 12, 11, dan 13 cacat. Hitung persentase tiap minggu dan total. (c) Apa yang bisa dan belum bisa kamu simpulkan?

**B2.** Alat bantu seharga Rp 2.400.000 (ilustrasi) menurunkan cacat dari 8% menjadi 3% pada produksi 1.500 unit per bulan. Biaya tiap unit cacat Rp 4.000. Berapa penghematan per bulan dan lama balik modal? Sebutkan dua hal yang belum masuk hitungan.

**B3.** Tulis rencana uji sembilan butir untuk dugaan "sumbu miring karena sumbu tidak ditahan selama pendinginan".

**B4.** Buat project charter setengah halaman untuk masalah "kiriman terlambat" di usahamu atau usaha fiktif. Sertakan ukuran pendamping.

**B5.** Buat control plan minimal tiga baris untuk perbaikan yang kamu pilih, lengkap dengan reaksi bila menyimpang.

### Bagian C: Kasus

**C1. "Sudah turun, stop mencatat."** Setelah tiga minggu bagus, ayahmu ingin berhenti mengisi check sheet karena "buang waktu". Tulis argumen yang adil terhadap bebannya, dan usulkan pemantauan yang lebih ringan.

**C2. "Cacat turun, lembur naik."** Perubahan cara pendinginan menurunkan cacat dari 5% menjadi 2%, tetapi karyawan lembur rata-rata satu jam per hari. Ayah ingin mempertahankannya, karyawan mengeluh. Apa yang akan kamu lakukan, data apa yang diperlukan, dan siklus berikutnya apa?

## Tugas Lapangan: Satu Siklus PDCA Sungguhan

Gunakan hasil penyelidikan dari tugas Bab 5. Waktu yang disarankan empat sampai enam minggu.

> Jalankan hanya perubahan yang aman. Apa pun yang menyangkut panas, api, atau jalur gerak dibicarakan dulu dengan orang yang mengerjakan proses. Jangan mengubah resep atau bahan tanpa persetujuan pemilik.

1. Tulis project charter setengah halaman.
2. Catat baseline minimal dua minggu (lebih panjang lebih baik).
3. Pilih satu perubahan termurah yang menjawab akar masalah.
4. Isi rencana uji sembilan butir, termasuk aturan keputusan.
5. Jalankan, catat kejadian tak terduga.
6. Putuskan adopsi, sesuaikan, atau tinggalkan sesuai aturan yang ditulis.
7. Bila adopsi, perbarui SOP satu halaman dan buat control plan.
8. Rangkum semuanya dalam satu lembar A3.

Kirim lembar A3, data sebelum dan sesudah, serta satu paragraf tentang apa yang akan kamu lakukan berbeda, kepada Claude sebagai dosen untuk dibahas.

## Bacaan Lanjutan

- W. Edwards Deming, *Out of the Crisis*. Dasar pemikiran tentang mutu dan peran manajemen.
- Gerald J. Langley dan rekan, *The Improvement Guide*. Panduan praktis siklus perbaikan dan uji kecil.
- John Shook, *Managing to Learn*. Cara memakai A3 untuk mengembangkan orang.
- Michael L. George dan rekan, *The Lean Six Sigma Pocket Toolbook*. Rujukan ringkas alat DMAIC.

Di bab berikutnya kamu akan beralih dari cacat ke pemborosan: waktu menunggu, gerak sia-sia, dan aliran kerja yang tersendat, lewat pendekatan lean.
