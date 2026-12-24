# Bab 5. DevOps dan Keandalan: Rilis, Pemantauan, dan Insiden

> TEC3 Kepemimpinan Engineering dan Delivery, bab 5. Bab 1 sampai 4 membahas cara bekerja, memperkirakan, merancang arsitektur, dan mengelola technical debt. Bab ini membahas apa yang terjadi setelah kode selesai ditulis: bagaimana ia sampai ke pengguna, bagaimana kamu tahu ia masih berjalan, dan apa yang dilakukan saat ia rusak. Keamanan dibahas di bab 6, vendor di bab 7, dan metrik delivery seperti lead time dan tingkat kegagalan rilis di bab 8. Studio Kanvas dan produk Kanvas Pesanan adalah contoh fiktif, dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan DevOps sebagai tanggung jawab bersama atas layanan yang berjalan, bukan nama jabatan atau daftar alat.
2. Merancang jalur rilis sederhana dengan tinjauan kode, lingkungan terpisah, pengujian otomatis, dan cara mundur.
3. Menetapkan target keandalan dengan angka yang masuk akal bagi pengguna dan sanggup dipenuhi tim kecil.
4. Menghitung anggaran galat dan ketersediaan rantai layanan yang saling bergantung.
5. Menyusun pemantauan dan peringatan yang memberi tahu saat pengguna terdampak, tanpa membanjiri tim.
6. Menyiapkan cadangan data dan memastikan ia benar-benar bisa dipulihkan.
7. Memimpin penanganan insiden dan menulis tinjauan sesudahnya tanpa mencari kambing hitam.

## Cara Belajar Bab Ini

Siapkan delapan sampai sepuluh jam: empat jam membaca, dua jam mengerjakan latihan, sisanya untuk tugas lapangan. Ambil satu software yang benar-benar dipakai orang, sekecil apa pun. Bisa aplikasi usaha software-mu, bisa juga spreadsheet pesanan di pabrik yang diisi beberapa orang. Selama membaca, tanyakan terus: kalau ini mati jam sembilan pagi besok, siapa yang tahu lebih dulu, kamu atau pengguna?

Kalau kamu terbiasa mendelegasikan, bab ini penting karena alasan lain. Kamu boleh tidak mengetik perintah rilis sendiri, tetapi kamu harus bisa menanyakan hal yang tepat: apa cara mundurnya, kapan cadangan terakhir diuji, dan apa yang terjadi bila orang yang biasa merilis sedang sakit.

## 5.1 Dari "Sudah Jadi" ke "Sedang Melayani"

Banyak tim menganggap pekerjaan selesai saat fitur tampil benar di laptop pembuatnya. Bagi pengguna, fitur itu baru ada saat ia bisa dipakai, pada jam ia membutuhkannya, dengan data yang tidak hilang. Jarak antara kedua keadaan itu adalah wilayah bab ini.

**DevOps** adalah cara kerja yang menyatukan pembuatan (development) dan pengoperasian (operations). Dulu di perusahaan besar, satu kelompok menulis kode lalu "melemparnya" ke kelompok lain untuk dijalankan. Kelompok pembuat dinilai dari banyaknya perubahan, kelompok pengoperasi dinilai dari stabilnya sistem. Kedua tujuan itu bertabrakan. DevOps menjawabnya dengan tiga kebiasaan:

- Orang yang membuat perubahan ikut merasakan akibatnya di produksi.
- Langkah yang berulang diotomatisasi agar hasilnya sama setiap kali.
- Perubahan dibuat kecil dan sering, sehingga masalah mudah dilacak.

Di tim dua atau tiga orang, pemisahan pembuat dan pengoperasi tidak ada. Bayu menulis fitur, merilisnya, dan menerima pesan dari toko yang pesanannya tidak muncul. Itu keuntungan, asalkan kebiasaannya dibangun. Tanpa kebiasaan, tim kecil punya kelemahan yang berbeda: semua pengetahuan tentang server ada di kepala satu orang.

### Contoh berjalan: Kanvas Pesanan

Kanvas Pesanan adalah aplikasi web fiktif buatan Studio Kanvas untuk mencatat pesanan usaha kecil. Ilustrasinya: 40 toko berlangganan, rata-rata 300 pesanan per hari secara keseluruhan, pemakaian paling ramai pukul 08.00 sampai 17.00. Raka menjadi product manager, Sinta mengurus desain dan konten, dan Bayu mengembangkan aplikasinya. Salah satu penggunanya adalah Pabrik Lilin Pelita Jaya, tempat Dina mencatat pesanan dari toko-toko langganan ayahnya.

### Biaya ketidakandalan

Keandalan bukan hiasan teknis. Bila Kanvas Pesanan mati dua jam di jam ramai, akibatnya bisa berupa:

- Toko mencatat di kertas, lalu sebagian pesanan terlewat.
- Raka dan Bayu berhenti mengerjakan hal lain untuk membalas pesan.
- Sebagian pelanggan mulai mempertimbangkan pindah.
- Data yang dimasukkan sebelum mati bisa rusak atau hilang.

Tetapi keandalan juga punya harga. Server cadangan, pemantauan, dan giliran jaga malam memakan uang serta waktu yang bisa dipakai membuat fitur. Pertanyaannya bukan "bagaimana tidak pernah mati", melainkan "seberapa andal yang cukup, dan berapa yang mau kita bayar untuk itu".

## 5.2 Jalur Rilis: Dari Laptop ke Pengguna

### Satu sumber kode

Semua kode disimpan di sistem pengendali versi (umumnya Git). Aturan dasarnya sedikit:

- Yang dijalankan di produksi selalu berasal dari repositori, tidak pernah dari folder di laptop seseorang.
- Cabang utama selalu dalam keadaan siap dirilis.
- Perubahan dibuat di cabang pendek, sebaiknya berumur satu atau dua hari, lalu digabungkan.
- Perubahan langsung di server ("betulkan sebentar di produksi") dilarang. Kalau terpaksa dalam insiden, ia segera dipindahkan ke repositori, atau rilis berikutnya akan menghapusnya.

Cabang yang dibiarkan berminggu-minggu menumpuk perbedaan. Saat akhirnya digabung, konfliknya besar dan tidak ada yang yakin apa yang berubah.

### Tinjauan kode

Setiap perubahan dibaca orang kedua sebelum digabung. Di tim dua atau tiga orang, ini murah dan berdampak besar. Di Studio Kanvas hanya Bayu yang mengembangkan, jadi peninjau keduanya adalah Sinta: Bayu menjelaskan perubahannya, lalu Sinta mencobanya di laptop Bayu dan mengajukan pertanyaan di bawah. Cara ini tidak setara dengan tinjauan oleh pengembang lain, sehingga untuk perubahan berisiko pada uang atau hak akses, pertimbangkan meminta bantuan pengembang dari luar. Peninjau tidak perlu mencari salah ketik; alat otomatis bisa melakukannya. Yang ia tanyakan:

- Apakah perubahan ini memenuhi acceptance criteria-nya (lihat TEC1 bab 6)?
- Apa yang terjadi bila inputnya kosong, sangat panjang, atau dikirim dua kali?
- Apakah pengguna hanya bisa melihat data miliknya sendiri?
- Bagaimana kita membatalkannya bila ternyata salah?

Perubahan kecil ditinjau dengan teliti; perubahan 2.000 baris biasanya hanya disetujui dengan pasrah. Itu alasan praktis untuk menjaga ukuran perubahan.

### Lingkungan

**Lingkungan** (environment) adalah salinan sistem untuk tujuan tertentu.

| Lingkungan | Dipakai untuk | Data |
|---|---|---|
| Lokal (laptop) | Menulis dan mencoba kode | Data buatan |
| Staging | Memeriksa perubahan sebelum rilis, mendekati produksi | Data buatan yang menyerupai asli |
| Produksi | Dipakai pelanggan | Data asli |

Staging berguna sejauh ia mirip produksi: versi basis data yang sama, konfigurasi serupa, jumlah data yang tidak terlalu jauh berbeda. Jangan menyalin data pelanggan mentah ke staging atau laptop. Buat data tiruan, atau samarkan nama, nomor telepon, dan alamat. Alasannya dibahas di bab 6 dan C11 bab 9.

### Konfigurasi dan rahasia

Alamat basis data, kunci layanan pesan, dan kata sandi tidak ditulis di dalam kode. Mereka disimpan sebagai konfigurasi di tiap lingkungan. Dengan begitu kode yang sama bisa berjalan di staging dan produksi, dan rahasia tidak ikut tersebar lewat repositori. Contoh yang baik: file contoh konfigurasi berisi nama-nama variabel tanpa nilainya, sehingga orang baru tahu apa yang harus diisi.

### Alat yang secukupnya

Untuk tim kecil, layanan hosting terkelola (yang mengurus server, sertifikat, dan pembaruan sistem) sering lebih masuk akal daripada mengelola server sendiri. Kamu membayar lebih per bulan, tetapi membeli waktu yang tidak terpakai untuk merawat mesin. Harga dan batas paket gratis sering berubah, jadi cek yang terbaru sebelum memutuskan. Trade-off semacam ini sudah kamu pelajari di bab 3.

## 5.3 Pengujian dan Pipeline Otomatis

### Tingkat pengujian

| Jenis uji | Memeriksa apa | Ciri |
|---|---|---|
| Uji unit | Satu fungsi atau aturan kecil | Cepat, banyak |
| Uji integrasi | Bagian yang bekerja bersama, misalnya kode dan basis data | Lebih lambat, lebih sedikit |
| Uji ujung ke ujung | Alur pengguna lengkap lewat antarmuka | Lambat, rapuh, hanya alur terpenting |
| Uji manual | Hal yang sulit diotomatisasi, seperti tampilan dan kejanggalan | Mahal, dipakai untuk eksplorasi |

Kamu tidak perlu menguji semuanya sama rata. Mulai dari yang paling mahal bila salah. Untuk Kanvas Pesanan: perhitungan total pesanan, penyimpanan pesanan, dan pembatasan akses antar toko. Warna tombol boleh salah sehari; total harga yang salah tidak.

Saat menemukan bug, biasakan menulis uji yang gagal karena bug itu sebelum memperbaikinya. Uji tersebut menjadi penjaga agar bug yang sama tidak kembali.

### CI dan CD

**Continuous integration (CI)** berarti setiap perubahan yang diunggah langsung dibangun dan diuji secara otomatis. Bila gagal, perubahan itu tidak boleh digabung. **Continuous delivery (CD)** berarti cabang utama yang lulus selalu bisa dirilis dengan satu langkah. Bila rilisnya sendiri juga otomatis tanpa persetujuan manusia, orang menyebutnya continuous deployment.

Pipeline sederhana untuk Studio Kanvas:

```
Unggah perubahan
  -> periksa gaya dan kesalahan dasar
  -> jalankan uji otomatis
  -> periksa dependensi yang bermasalah
  -> gabung setelah ditinjau
  -> pasang ke staging
  -> periksa alur utama
  -> pasang ke produksi (satu tombol)
  -> cek asap: bisa masuk, bisa buat pesanan
```

**Cek asap** (smoke test) adalah pemeriksaan singkat sesudah rilis untuk memastikan hal paling dasar tidak rusak.

Nilai pipeline ada pada konsistensinya. Manusia yang lelah pada pukul sembilan malam melewatkan langkah; skrip tidak. Selain itu, siapa pun di tim bisa merilis, sehingga rilis tidak bergantung pada satu orang.

### Uji yang tidak bisa dipercaya

Uji yang kadang lulus kadang gagal tanpa perubahan kode (sering disebut flaky) lebih berbahaya daripada tampaknya. Tim belajar mengabaikan warna merah, lalu suatu hari merah yang sungguhan ikut diabaikan. Perbaiki atau keluarkan sementara dengan catatan dan tanggal tenggat.

## 5.4 Merilis dengan Aman

### Kecil dan sering

Bandingkan dua pola. Tim pertama merilis sebulan sekali dengan 30 perubahan. Tim kedua merilis hampir setiap hari dengan satu atau dua perubahan. Saat sesuatu rusak, tim kedua punya satu atau dua tersangka. Tim pertama punya tiga puluh, ditambah interaksi antar mereka. Rilis kecil juga lebih mudah dibatalkan.

"Sering merilis" bukan berarti terburu-buru. Ia berarti memotong pekerjaan menjadi potongan yang masing-masing aman.

### Daftar periksa rilis

Otomatisasi menggantikan sebagian besar daftar periksa, tetapi beberapa pertanyaan tetap perlu dijawab manusia:

- Apa yang berubah, dalam satu kalimat?
- Apakah ada perubahan struktur basis data?
- Bagaimana mundurnya, dan berapa lama?
- Siapa yang memantau dalam satu jam pertama?
- Apakah pengguna perlu diberi tahu?
- Apakah waktunya tepat? Merilis perubahan besar Jumat sore atau menjelang musim ramai pesanan berarti mengundang insiden saat orang sedang tidak ada.

### Strategi rilis

| Strategi | Cara kerja | Cocok bila | Kelemahan |
|---|---|---|---|
| Sekaligus | Versi lama diganti versi baru untuk semua | Perubahan kecil, tim kecil | Semua pengguna terdampak bila rusak |
| Bertahap (canary) | Sebagian kecil pengguna dulu, lalu diperluas | Ada cukup lalu lintas untuk melihat perbedaan | Butuh pengaturan lebih |
| Blue-green | Dua lingkungan produksi, lalu lintas dipindah | Mundur harus sangat cepat | Biaya lingkungan kedua |
| Feature flag | Kode sudah dipasang tetapi fiturnya dimatikan lewat saklar | Memisahkan pemasangan dari pengaktifan | Saklar lama menumpuk jadi utang |

**Feature flag** sangat berguna untuk tim kecil. Bayu memasang fitur "ekspor laporan bulanan" dalam keadaan mati. Ia menyalakannya untuk Pelita Jaya lebih dulu dan meminta Dina mencoba. Bila ada masalah, saklar dimatikan tanpa memasang ulang apa pun. Setelah fitur stabil, hapus saklar dan kode lamanya. Tiap saklar yang tertinggal menambah cabang perilaku yang harus diuji.

### Cara mundur

**Rollback** adalah kembali ke versi sebelumnya. Jangan menganggapnya ada sebelum pernah dicoba. Pertanyaan yang harus terjawab: versi mana yang terakhir baik, perintah atau tombol apa yang dipakai, dan apakah data yang ditulis versi baru masih terbaca versi lama.

Kadang lebih cepat **maju** (fix forward): memperbaiki lalu merilis lagi. Itu wajar bila perbaikannya sangat kecil dan sudah dipahami. Sebagai aturan, bila pengguna sedang terdampak dan penyebab belum jelas dalam beberapa menit, mundur dulu, selidiki kemudian.

### Contoh satu hari rilis

Beginilah rilis biasa di Studio Kanvas, ilustrasi, pada hari Selasa. Pagi hari Bayu menggabungkan perubahan "cetak ulang nota" setelah Sinta mencobanya di laptop Bayu dan menemukan bahwa tombolnya bisa ditekan dua kali sehingga nota tercatat ganda. Bayu memperbaikinya dan menambah uji. Pipeline lulus, perubahan otomatis terpasang di staging, dan Raka mencobanya dengan tiga contoh pesanan, termasuk pesanan tanpa nama pembeli.

Pukul 13.30, saat lalu lintas tidak puncak, Bayu menulis satu baris di saluran tim: "Rilis cetak ulang nota, tanpa perubahan basis data, mundur lewat tombol versi sebelumnya, aku pantau sampai 14.30." Ia menekan tombol rilis, menjalankan cek asap, lalu memeriksa grafik galat simpan dan jumlah pesanan pada pukul 13.45 dan 14.30. Tidak ada yang aneh, jadi ia menutup catatan itu dengan satu kata: "aman".

Seluruhnya kurang dari satu jam perhatian ringan. Yang membuatnya membosankan adalah hal yang sudah disiapkan sebelumnya. Rilis yang membosankan adalah tanda baik.

### Perbaikan darurat

**Hotfix** adalah perbaikan mendesak yang tidak menunggu pekerjaan lain. Jalurnya tetap sama: cabang dari versi yang sedang berjalan, perubahan sekecil mungkin, ditinjau orang kedua, lewat pipeline, lalu dirilis. Godaan terbesar saat panik adalah melewati tinjauan. Tinjauan darurat boleh singkat, misalnya Sinta mencoba alurnya sambil Bayu menjelaskan lewat panggilan lima menit, tetapi tidak dihapus. Perbaikan yang dibuat tergesa dan tanpa mata kedua sering menambah insiden kedua di atas yang pertama.

### Perubahan basis data

Kode bisa dikembalikan dalam hitungan menit, data tidak. Kolom yang sudah dihapus tidak muncul lagi hanya karena kode lama dipasang ulang. Pola yang aman disebut **perluas lalu persempit** (expand and contract). Misalnya kolom "alamat" ingin dipecah menjadi "jalan" dan "kota":

1. Tambahkan kolom baru tanpa menyentuh yang lama.
2. Rilis kode yang menulis ke kolom lama dan baru, tetapi masih membaca yang lama.
3. Salin data lama ke kolom baru, lalu periksa jumlah dan contoh barisnya.
4. Rilis kode yang membaca kolom baru.
5. Setelah beberapa waktu tanpa masalah, baru hapus kolom lama.

Lima langkah terasa berlebihan untuk satu kolom. Tetapi setiap langkah bisa dimundurkan, dan tidak ada saat di mana satu kesalahan menghapus alamat pelanggan untuk selamanya. Ambil cadangan sebelum langkah yang mengubah atau menghapus data.

## 5.5 Keandalan yang Bisa Diukur

### Tiga istilah

- **SLI** (service level indicator): angka yang mengukur pengalaman pengguna. Contoh: persentase permintaan "simpan pesanan" yang berhasil.
- **SLO** (service level objective): target internal untuk SLI. Contoh: minimal 99,5% berhasil dalam 30 hari.
- **SLA** (service level agreement): janji kepada pelanggan, biasanya dengan konsekuensi bila dilanggar. Menyangkut kontrak, jadi jangan menuliskannya tanpa memahami akibatnya (lihat C11 bab 4 dan bab 7 mata kuliah ini).

Tetapkan SLO lebih ketat daripada SLA agar ada jarak sebelum janji dilanggar. Banyak usaha kecil tidak perlu SLA sama sekali pada awalnya, tetapi tetap perlu SLO.

### Memilih SLI

SLI yang baik dekat dengan apa yang dirasakan pengguna. "Prosesor server di bawah 70%" bukan SLI yang baik; pengguna tidak peduli pada prosesor. "Pesanan tersimpan dalam waktu kurang dari 2 detik" lebih baik.

Untuk Kanvas Pesanan, dua atau tiga SLI cukup:

- Keberhasilan menyimpan pesanan.
- Kecepatan membuka daftar pesanan (misalnya persentase yang selesai di bawah 2 detik).
- Keberhasilan masuk ke aplikasi.

### Arti angka sembilan

Ketersediaan 99% terdengar hampir sempurna. Dalam 30 hari (43.200 menit):

| Target | Waktu gagal yang masih boleh per 30 hari |
|---|---|
| 99% | 432 menit (7,2 jam) |
| 99,5% | 216 menit (3,6 jam) |
| 99,9% | 43,2 menit |

Perhatikan lompatannya. Dari 99,5% ke 99,9%, ruang gagal menyusut lima kali. Dengan 43 menit per bulan, satu insiden malam hari yang baru diketahui pagi sudah menghabiskannya. Target 99,9% menuntut peringatan otomatis, orang yang siap dibangunkan, dan pemulihan cepat. Jangan menjanjikannya bila tim tiga orang tidak sanggup menjaga itu.

Waktu juga tidak sama nilainya. Mati pukul 02.00 nyaris tak terasa bagi toko; mati pukul 10.00 terasa sekali. SLO boleh dihitung hanya pada jam layanan bila itu lebih jujur bagi pengguna.

### Anggaran galat

**Anggaran galat** (error budget) adalah selisih antara 100% dan SLO. Ia mengubah perdebatan "cepat atau stabil" menjadi soal angka.

Misalkan dalam 30 hari ada 120.000 permintaan simpan dan SLO 99,5%:

```
Kegagalan yang boleh = 120.000 x 0,5% = 600
Kegagalan terjadi    = 420
SLI                  = 1 - 420/120.000 = 99,65%
Anggaran terpakai    = 420 / 600 = 70%
```

Masih ada sisa 30%. Aturan sederhana yang disepakati sebelumnya:

- Sisa anggaran banyak: lanjutkan fitur dengan ritme biasa.
- Sisa menipis: rilis lebih hati-hati, tunda perubahan berisiko.
- Anggaran habis: hentikan fitur baru sampai penyebab utama diperbaiki.

Aturan ini menolong Raka. Sebagai product manager, ia tidak perlu berdebat dengan firasat soal "kapan boleh mengerjakan stabilitas". Angkanya yang bicara, dan aturannya disepakati saat kepala masih dingin.

### Menghitung ongkos satu gangguan

Angka membantu Raka memutuskan berapa yang layak dibelanjakan untuk keandalan. Ilustrasi: gangguan dua jam di jam ramai. Jam tim dinilai Rp75.000 sebagai biaya waktu, bukan Rp150.000 sebagai biaya kesempatan seperti di beberapa bab lain (dasarnya dijelaskan di TEC1 bab 3).

| Komponen | Perhitungan | Perkiraan |
|---|---|---|
| Waktu tim menangani | 3 orang x 3 jam x Rp75.000 | Rp675.000 |
| Waktu membalas dan membantu toko | 4 jam x Rp75.000 | Rp300.000 |
| Potongan biaya langganan yang diberikan | 40 toko x Rp20.000 | Rp800.000 |
| Total yang terlihat | | Rp1.775.000 |

Yang tidak terlihat bisa lebih besar: toko yang berhenti berlangganan dan reputasi. Bila satu toko pergi dan langganannya Rp150.000 per bulan (ilustrasi), setahun hilang Rp1,8 juta, hampir sama dengan seluruh biaya terlihat. Kalau gangguan seperti ini diperkirakan terjadi empat kali setahun, biaya terlihatnya sekitar Rp7,1 juta. Itu pembanding yang jujur saat menimbang paket hosting yang lebih mahal atau waktu dua minggu untuk memperbaiki rilis. Ongkos waktu tim tidak selalu keluar sebagai uang tunai, tetapi ia menggusur pekerjaan lain.

### Rantai ketergantungan

Kanvas Pesanan bergantung pada hosting aplikasi, basis data, dan layanan pengirim pesan notifikasi. Bila ketiganya harus berjalan agar satu alur berhasil, dan kegagalannya tidak saling berkaitan, ketersediaan gabungan kira-kira hasil kalinya:

```
0,999 x 0,995 x 0,99 = 0,9841 (sekitar 98,4%)
Waktu gagal per 30 hari = (1 - 0,9841) x 43.200 = sekitar 688 menit
```

Rantai selalu lebih lemah daripada mata rantai terlemahnya. Cara memperbaikinya:

- Putus ketergantungan yang tidak perlu. Bila notifikasi gagal, pesanan tetap harus tersimpan; notifikasi dikirim ulang nanti lewat antrean.
- Beri batas waktu pada panggilan ke layanan luar, agar layanan yang lambat tidak membekukan seluruh aplikasi.
- Coba ulang dengan jeda, dan pastikan permintaan yang terulang tidak membuat pesanan ganda.

Poin terakhir penting. Operasi yang aman diulang disebut **idempoten**. Contohnya: tiap pesanan diberi nomor unik dari sisi pengirim, sehingga permintaan kedua dengan nomor yang sama diabaikan.

## 5.6 Pemantauan dan Peringatan

### Tiga sumber informasi

- **Log**: catatan kejadian satu per satu. "Simpan pesanan gagal: basis data tidak merespons, pukul 10.14." Berguna untuk menyelidiki.
- **Metrik**: angka yang diringkas sepanjang waktu, seperti jumlah permintaan per menit atau persentase galat. Berguna untuk melihat kecenderungan.
- **Cek sintetis**: program di luar sistemmu yang secara berkala berpura-pura menjadi pengguna. Ia mendeteksi mati total, termasuk saat server tidak sanggup mengirim peringatan sendiri.

Log tidak boleh berisi kata sandi, token, atau data pribadi yang tidak diperlukan.

### Empat hal yang layak dilihat

Buku Site Reliability Engineering dari Google menyebut empat **sinyal emas**: latensi (lama tanggapan), lalu lintas (jumlah permintaan), galat (persentase gagal), dan kejenuhan (seberapa penuh sumber daya, misalnya penyimpanan).

Tambahkan sinyal usaha: jumlah pesanan masuk per jam. Server bisa tampak sehat sementara tombol simpan rusak di sisi tampilan. Bila pukul 10.00 pada hari kerja tidak ada satu pun pesanan masuk, ada yang salah walaupun grafik server hijau.

### Satu layar kesehatan

Dashboard yang berguna muat dalam satu layar dan bisa dibaca dalam sepuluh detik. Untuk Kanvas Pesanan (ambang ilustrasi):

| Panel | Sehat bila | Kalau tidak, periksa |
|---|---|---|
| Pesanan tersimpan per jam | Mirip hari yang sama minggu lalu | Rilis terakhir, tombol di tampilan, koneksi |
| Persentase simpan gagal | Di bawah 1% | Log galat, basis data |
| Waktu buka daftar pesanan | Sebagian besar di bawah 2 detik | Jumlah data, kueri lambat |
| Ruang penyimpanan | Di bawah 70% | Pertumbuhan data, file sementara |
| Cadangan terakhir | Berhasil dalam 24 jam terakhir | Log cadangan |

Tandai waktu rilis pada grafik. Lonjakan galat yang mulai tepat setelah garis rilis langsung menunjuk tersangka utama. Pembandingan dengan minggu lalu juga penting: 20 pesanan per jam bisa normal pada Minggu dan mengkhawatirkan pada Senin.

### Peringatan yang layak

Peringatan adalah interupsi terhadap manusia. Setiap peringatan harus lolos tiga pertanyaan:

1. Apakah pengguna terdampak, atau akan terdampak segera?
2. Apakah penerimanya bisa melakukan sesuatu sekarang?
3. Apakah ia harus sekarang, atau bisa menunggu jam kerja?

Bedakan dua tingkat:

- **Bangunkan**: aplikasi tidak bisa dibuka, pesanan gagal tersimpan dalam jumlah besar, cadangan gagal berhari-hari dan ada risiko langsung.
- **Catat untuk besok**: penyimpanan terisi 70%, satu cadangan gagal, latensi naik sedikit.

**Kelelahan peringatan** terjadi saat terlalu banyak bunyi tidak penting sehingga yang penting ikut diabaikan. Bila sebuah peringatan berbunyi lima kali dan tidak pernah butuh tindakan, ubah ambangnya atau hapus. Contoh ambang yang lebih baik daripada "ada satu galat": "lebih dari 2% simpan pesanan gagal selama 5 menit berturut-turut" (angka ilustrasi; sesuaikan dengan pola lalu lintasmu, sebab pada lalu lintas rendah satu galat saja bisa melampaui persentase).

Sertakan petunjuk di dalam peringatan: apa artinya, di mana melihat, dan langkah pertama.

## 5.7 Cadangan dan Pemulihan

Cadangan adalah asuransi yang hanya terasa nilainya saat rumah sudah terbakar. Dua angka menentukan rancangannya:

- **RPO** (recovery point objective): seberapa banyak data yang rela hilang, diukur dalam waktu. Cadangan harian berarti bisa kehilangan hingga 24 jam data.
- **RTO** (recovery time objective): seberapa lama boleh sampai layanan pulih.

Ambil contoh 300 pesanan per hari, sekitar 9 jam ramai. Dengan cadangan sekali sehari, kerusakan sore hari bisa menghilangkan hampir seluruh pesanan hari itu. Dengan cadangan per jam atau pemulihan hingga titik waktu tertentu (tersedia di banyak basis data terkelola; cek paket yang terbaru), kehilangan turun menjadi puluhan pesanan atau kurang.

Aturan praktis yang sering dipakai, **3-2-1**: tiga salinan data, di dua jenis media atau layanan berbeda, satu di lokasi atau akun terpisah. Pemisahan akun penting, karena akun yang dibajak atau terhapus tidak boleh ikut menghapus cadangannya.

### Uji pulih

Cadangan yang belum pernah dipulihkan hanyalah harapan. Jadwalkan, misalnya tiap tiga bulan: pulihkan cadangan terbaru ke lingkungan terpisah, periksa jumlah baris dan beberapa pesanan, catat lamanya. Lamanya itulah RTO yang sebenarnya, bukan yang kamu bayangkan. Jika pemulihan butuh empat jam sedangkan targetmu satu jam, ubah prosesnya atau ubah janjinya.

Cadangan berisi data asli, sehingga perlu dilindungi sama ketatnya dengan produksi.

## 5.8 Menangani Insiden

**Insiden** adalah gangguan yang merugikan pengguna atau mengancam akan merugikan, dan butuh tindakan segera di luar rencana kerja.

### Tingkat keparahan

| Tingkat | Ciri (ilustrasi) | Tanggapan |
|---|---|---|
| S1 | Layanan mati, data hilang, atau data bocor | Segera, kapan pun, semua berhenti |
| S2 | Fungsi utama rusak bagi sebagian pengguna | Dalam 30 menit pada jam layanan |
| S3 | Gangguan kecil dengan jalan memutar | Hari kerja berikutnya |

Tentukan tingkat di awal dengan cepat, dan boleh dinaikkan. Lebih baik menurunkan tingkat daripada terlambat menaikkannya. Kebocoran atau dugaan penyusupan punya langkah tambahan yang dibahas di bab 6.

### Peran

Bahkan dengan dua orang, pisahkan dua peran:

- **Pemimpin insiden**: memutuskan, mencatat waktu, mengabari pengguna, menahan orang lain mengubah hal yang sama.
- **Pelaksana**: menyelidiki dan memperbaiki.

Bila Bayu sedang memeriksa log, ia tidak seharusnya sekaligus membalas dua belas pesan toko. Raka bisa menjadi pemimpin insiden walau bukan orang teknis, karena tugasnya menjaga keteraturan.

### Urutan langkah

1. **Akui**: satu orang menyatakan "aku pegang ini" agar tidak semua mengira orang lain sudah mengurus.
2. **Nilai dampak**: siapa terkena, sejak kapan, seberapa parah.
3. **Kabari** pengguna bahwa kamu tahu.
4. **Redakan**: hentikan kerugian dulu. Mundurkan rilis terakhir, matikan saklar fitur, alihkan sementara.
5. **Perbaiki** setelah perdarahan berhenti.
6. **Verifikasi** dengan cek asap dan data: apakah pesanan selama gangguan hilang atau ganda?
7. **Tutup** dan beri tahu pengguna, lalu jadwalkan tinjauan.

Pertanyaan pertama yang paling sering membuahkan hasil: "Apa yang berubah belakangan?" Rilis, konfigurasi, sertifikat yang kedaluwarsa, tagihan layanan yang tak terbayar, atau kuota yang penuh.

### Komunikasi

Pengguna lebih tahan menghadapi gangguan daripada ketidaktahuan. Templat pesan:

```
[Kanvas Pesanan] Pukul 10.20: menyimpan pesanan gagal sejak sekitar
10.05 untuk sebagian toko. Kami sedang menanganinya. Sementara itu,
catat pesanan di kertas dan masukkan nanti. Kabar berikutnya paling
lambat pukul 10.50.
```

Isinya: apa yang terjadi, sejak kapan, apa yang bisa dilakukan pengguna, dan kapan kabar berikutnya. Jangan menebak penyebab, jangan menjanjikan jam pulih yang tidak kamu tahu, dan jangan menyebut "tidak ada data hilang" sebelum diperiksa. Tepati jadwal kabar walau isinya "masih dikerjakan".

### Catatan waktu

Tulis waktu dan tindakan selama insiden di satu tempat, misalnya satu utas pesan khusus. Ingatan sesudah insiden tidak akurat, dan catatan ini menjadi bahan tinjauan.

## 5.9 Belajar dari Insiden

Tinjauan sesudah insiden (**postmortem**) ditulis untuk S1 dan S2, dan untuk hampir-celaka yang menarik. Sifatnya **tanpa menyalahkan** (blameless): yang dicari adalah kondisi yang membuat kesalahan mungkin terjadi, bukan orang yang harus malu. Kalau orang takut disalahkan, mereka menyembunyikan informasi, dan penyebab yang sama kembali.

"Bayu salah menjalankan perintah" adalah titik mulai, bukan kesimpulan. Tanyakan: mengapa perintah berbahaya bisa dijalankan ke produksi? Mengapa tidak ada konfirmasi? Mengapa tampilan produksi dan staging tampak sama?

### Isi satu halaman

- Ringkasan dan dampak: apa, berapa lama, berapa pengguna.
- Garis waktu: kejadian, deteksi, tindakan, pulih.
- Penyebab dan faktor pendukung.
- Apa yang berjalan baik, apa yang berjalan buruk, dan di mana kita beruntung.
- Tindak lanjut: tiap butir punya pemilik dan tanggal.

Tindak lanjut tanpa pemilik tidak akan dikerjakan. Pilih sedikit yang berdampak, dan masukkan ke antrean kerja yang sama dengan fitur, bukan daftar terpisah yang dilupakan. Teknik mencari akar masalah, seperti bertanya "mengapa" berulang dan siklus perbaikan, sudah dibahas di OPS2 dan tidak diulang di sini. Ingat bahwa insiden sering punya lebih dari satu penyebab.

### Contoh ringkas

Ilustrasi: pukul 10.05 rilis menambahkan kolom wajib pada pesanan. Halaman versi lama yang masih terbuka di ponsel sebagian toko tidak mengirim kolom itu sehingga simpan gagal. Deteksi baru pukul 10.15 dari pesan Dina. Rollback pukul 10.25. Dampak: 20 menit, sekitar 9 toko.

Penyebab: perubahan server tidak kompatibel dengan klien lama. Faktor pendukung: staging hanya diuji dengan versi terbaru; tidak ada peringatan untuk lonjakan galat simpan. Tindak lanjut: (1) uji kompatibilitas dengan satu versi lama, Bayu, dua minggu; (2) peringatan persentase galat simpan, Bayu, satu minggu; (3) aturan: kolom baru tidak wajib sampai semua klien diperbarui, Raka mencatat di daftar periksa.

## 5.10 Operasi untuk Tim Tiga Orang

### Jaga dan istirahat

Kalau target keandalan menuntut tanggapan malam, harus ada giliran yang jelas. Dua orang yang bergantian setiap minggu berarti masing-masing terikat separuh waktu, dan itu melelahkan. Pilihan yang jujur untuk tim kecil: tanggapan penuh pada jam layanan, malam hanya untuk S1 yang benar-benar terdeteksi otomatis, dan tulis itu kepada pelanggan. Sepakati juga kompensasi atau waktu pengganti. Orang yang terus dibangunkan akan pergi.

### Runbook

**Runbook** adalah petunjuk langkah demi langkah untuk tugas atau gangguan yang berulang: cara rollback, cara memulihkan cadangan, apa yang dilakukan bila penyimpanan penuh. Tulis agar bisa diikuti orang yang panik pukul dua pagi: perintah yang tepat, hasil yang diharapkan, dan kapan harus berhenti dan bertanya. Uji dengan meminta orang lain mengikutinya.

Daftar minimal untuk Studio Kanvas:

- Merilis dan mundur.
- Memulihkan basis data.
- Aplikasi tidak bisa dibuka.
- Daftar akun layanan, siapa punya akses, dan cara akses darurat (tanpa menuliskan kata sandinya di runbook).
- Kontak penyedia layanan.

### Risiko satu orang

**Bus factor** adalah jumlah orang yang harus hilang agar tim lumpuh. Bila hanya Bayu yang bisa merilis, angkanya satu. Obatnya murah: Sinta berlatih merilis dan mundur secara berkala, runbook ditulis, akses disimpan di pengelola kata sandi tim. Ini mirip dengan pabrik lilin, ketika takaran warna hanya ada di kepala Pak Hasan. Cara menuliskan pengetahuan seperti itu juga berguna di sana.

### Laporan pengguna sebagai sinyal

Sebagian gangguan tidak akan tertangkap pemantauan, terutama yang hanya menimpa satu toko atau satu jenis ponsel. Sediakan satu jalur laporan yang jelas, bukan pesan pribadi ke siapa saja yang kebetulan dikenal. Minta empat hal: apa yang dilakukan, apa yang diharapkan, apa yang terjadi, dan kapan. Tangkapan layar membantu, tetapi ingatkan agar data pembeli ditutup bila tidak perlu.

Lakukan triase singkat tiap hari: apakah ini insiden (tangani sekarang), bug (masuk antrean dengan prioritas), pertanyaan cara pakai (jawab, lalu pertimbangkan memperbaiki tampilan atau panduannya), atau permintaan fitur (serahkan ke Raka, lihat TEC1). Balas pelapor walau jawabannya "kami catat, belum dikerjakan". Dua laporan yang mirip dalam satu jam layak dicek sebagai insiden, bahkan bila grafik terlihat hijau.

### Kapasitas dan biaya

Periksa berkala: penyimpanan, batas paket, jumlah koneksi basis data, masa berlaku domain dan sertifikat, serta kartu pembayaran yang akan kedaluwarsa. Banyak gangguan tim kecil datang dari hal administratif seperti ini, bukan dari kode. Masukkan tanggalnya ke kalender dengan pengingat sebulan sebelumnya.

Tentukan juga batas tagihan bulanan dan peringatannya. Lonjakan biaya adalah gangguan bagi kas, walaupun aplikasinya sehat.

### Prinsip yang sama di lantai pabrik

Kalau Pabrik Lilin Pelita Jaya mulai mencatat pesanan dan stok di sistem, cara berpikir bab ini tetap berlaku dalam bentuk sederhana. Perubahan rumus di spreadsheet stok adalah sebuah rilis: coba dulu pada salinan, minta Dina atau orang kedua memeriksa hasil dengan angka yang sudah diketahui, lalu simpan versi lama agar bisa kembali. Pemantauannya bisa berupa pemeriksaan mingguan bahwa stok di layar cocok dengan hitungan fisik. Cadangannya adalah salinan di akun atau tempat lain, yang sesekali dibuka untuk memastikan isinya utuh.

Insidennya pun nyata. Bila sistem tidak bisa dibuka saat Pak Hasan perlu memastikan pesanan, harus ada cara manual yang disepakati, misalnya buku pesanan sementara, serta siapa yang memasukkannya kembali nanti. Cara manual itu diputuskan sebelum gangguan, bukan saat karyawan sedang menunggu. Sistem informasi pabrik secara lebih luas dibahas di OPS4 bab 6.

## 5.11 Studi Kasus

### Kasus 1: Rilis Jumat sore

Bayu menyelesaikan fitur diskon pada Jumat pukul 16.30. Raka sudah menjanjikannya kepada satu toko untuk akhir pekan. Sinta mengusulkan rilis Senin. Perubahan menyentuh perhitungan total dan menambah kolom di basis data.

Pertimbangan: perhitungan total adalah wilayah paling mahal bila salah, akhir pekan tim tidak penuh, dan perubahan basis data membuat mundur lebih sulit. Jalan tengah yang masuk akal: pasang dengan feature flag dalam keadaan mati pada Jumat (kolom baru ditambahkan dengan pola perluas, tidak wajib), lalu nyalakan hanya untuk toko yang dijanjikan bila cek dengan contoh pesanannya benar dan Bayu bersedia memantau. Bila tidak ada yang bisa memantau, tunda dan beri tahu toko dengan jujur, dengan tanggal pasti.

Pelajaran: memisahkan pemasangan dari pengaktifan memberi pilihan yang lebih banyak daripada "rilis atau tidak".

### Kasus 2: Peringatan yang diabaikan

Kanvas Pesanan punya 14 peringatan yang dikirim ke satu grup pesan. Rata-rata 40 bunyi sehari (ilustrasi), hampir semuanya soal pemakaian prosesor yang naik sebentar. Suatu pagi penyimpanan penuh, peringatannya tenggelam, dan pesanan gagal disimpan selama 50 menit.

Perbaikan: hapus peringatan prosesor sesaat; ubah menjadi peringatan hanya bila latensi pengguna ikut naik; tambahkan peringatan penyimpanan pada 70% (kerjakan besok) dan 90% (sekarang); tambahkan cek sintetis simpan pesanan dengan akun uji. Kirim peringatan mendesak ke saluran terpisah. Tinjau jumlah bunyi tiap bulan.

Pelajaran: banyaknya peringatan bukan ukuran kewaspadaan.

### Kasus 3: Cadangan yang tidak pernah diuji

Seorang pengguna salah menghapus 200 pesanan lewat fitur hapus massal. Bayu membuka cadangan harian dan menemukan file cadangan terpotong sejak tiga minggu sebelumnya karena ruang tujuan penuh. Tidak ada yang tahu, karena skrip cadangan tidak pernah melapor saat gagal.

Penyelesaian jangka pendek: kumpulkan data dari log, ekspor yang dimiliki toko, dan catatan notifikasi; beri tahu pengguna dengan jujur apa yang bisa dan tidak bisa dipulihkan. Jangka panjang: peringatan bila cadangan gagal atau ukurannya turun tajam, uji pulih berkala, hapus yang bisa dibatalkan (data ditandai terhapus dan baru dibuang setelah jangka tertentu), serta konfirmasi untuk hapus massal.

Pelajaran: cadangan diukur dari hasil pemulihan, bukan dari adanya file.

## 5.12 Kesalahan Umum

- **Mengubah produksi langsung.** Perubahan hilang di rilis berikutnya dan tidak pernah ditinjau.
- **Menganggap DevOps sama dengan membeli alat.** Alat mahal tanpa kebiasaan meninjau, memantau, dan belajar hanya menambah biaya.
- **Rilis besar yang jarang.** Penyebab sulit dilacak dan mundur menakutkan.
- **Rollback yang tidak pernah dicoba.** Saat dibutuhkan, ternyata data tidak cocok atau tombolnya tidak bekerja.
- **Menjanjikan 99,9% tanpa orang berjaga.** Janji yang tidak bisa dipenuhi merusak kepercayaan lebih dari target yang jujur.
- **Memantau server, bukan pengalaman pengguna.** Grafik hijau sementara pesanan tidak masuk.
- **Peringatan terlalu banyak.** Yang penting ikut diabaikan.
- **Cadangan tanpa uji pulih.**
- **Menyalahkan orang.** Informasi disembunyikan dan penyebab tetap ada.
- **Tindak lanjut tanpa pemilik dan tanggal.** Insiden yang sama berulang.

## Rangkuman

DevOps berarti tim bertanggung jawab atas perubahan sampai ia melayani pengguna, dengan otomatisasi dan perubahan kecil. Jalur rilis yang sehat punya satu sumber kode, tinjauan orang kedua, lingkungan terpisah, rahasia di luar kode, dan pipeline yang menguji sebelum memasang. Rilis aman mengutamakan ukuran kecil, cara mundur yang sudah dicoba, feature flag, dan perubahan basis data dengan pola perluas lalu persempit.

Keandalan diukur dari pengalaman pengguna lewat SLI, ditargetkan dengan SLO, dan sisa kelonggarannya disebut anggaran galat. Angka sembilan tambahan mahal; rantai ketergantungan menurunkan ketersediaan gabungan. Pemantauan mencakup log, metrik, dan cek sintetis, dan peringatan hanya untuk hal yang perlu tindakan. Cadangan ditentukan RPO dan RTO dan baru berarti setelah diuji pulih. Insiden ditangani dengan peran jelas, redakan dulu, komunikasi terjadwal, lalu tinjauan tanpa menyalahkan dengan tindak lanjut berpemilik.

## Glosarium

- **Anggaran galat**: jumlah kegagalan yang masih diizinkan oleh SLO.
- **Blue-green**: dua lingkungan produksi; lalu lintas dipindah saat rilis.
- **Bus factor**: jumlah orang yang bila hilang membuat tim lumpuh.
- **Canary**: rilis bertahap ke sebagian kecil pengguna lebih dulu.
- **Cek asap**: pemeriksaan dasar singkat sesudah rilis.
- **Cek sintetis**: pemeriksaan otomatis dari luar yang meniru pengguna.
- **CI/CD**: pengujian otomatis tiap perubahan dan jalur rilis yang selalu siap.
- **DevOps**: cara kerja yang menyatukan pembuatan dan pengoperasian.
- **Feature flag**: saklar untuk menghidupkan atau mematikan fitur tanpa memasang ulang.
- **Idempoten**: aman diulang tanpa menambah akibat.
- **Lingkungan**: salinan sistem untuk tujuan tertentu.
- **Postmortem**: tinjauan tertulis sesudah insiden.
- **Rollback**: kembali ke versi sebelumnya.
- **RPO / RTO**: batas data yang rela hilang / batas lama pemulihan.
- **Runbook**: petunjuk langkah untuk tugas atau gangguan berulang.
- **SLA / SLI / SLO**: janji kepada pelanggan / ukuran pengalaman / target internal.

## Soal Latihan

### A. Konsep

1. Mengapa perubahan kecil yang sering dirilis biasanya lebih aman daripada perubahan besar yang jarang?
2. Apa beda SLI, SLO, dan SLA? Beri contoh masing-masing untuk aplikasi pesanan.
3. Mengapa memantau prosesor server saja tidak cukup untuk mengetahui apakah pengguna terdampak?
4. Apa yang dimaksud tinjauan tanpa menyalahkan, dan mengapa ia tidak berarti tidak ada tanggung jawab?
5. Mengapa mengembalikan kode lebih mudah daripada mengembalikan data, dan apa akibatnya bagi cara mengubah basis data?

### B. Hitungan dan Penerapan

6. SLO ketersediaan 99,5% dalam 30 hari. Sudah terjadi dua gangguan, 50 menit dan 95 menit. Berapa menit anggaran galat, berapa yang tersisa, dan apa saranmu untuk rilis fitur besar minggu ini?
7. Dalam 30 hari ada 80.000 permintaan simpan pesanan, SLO 99,5%, dan 260 gagal. Hitung SLI, kegagalan yang diizinkan, dan persentase anggaran terpakai.
8. Sebuah alur membutuhkan tiga layanan sekaligus dengan ketersediaan 99,8%, 99,7%, dan 99,6% (anggap independen). Hitung ketersediaan gabungan dan perkiraan menit gagal per 30 hari. Usulkan satu perbaikan rancangan.
9. Cadangan dilakukan setiap 6 jam, pesanan masuk merata 36 per jam selama jam ramai. Berapa paling banyak pesanan hilang bila kerusakan terjadi tepat sebelum cadangan berikutnya? Berapa bila cadangan tiap 1 jam? Apa lagi yang harus diperiksa selain jadwal?
10. Kanvas Pesanan merilis 4 kali sebulan secara manual, tiap rilis 45 menit kerja. Otomatisasi butuh 12 jam kerja sekali dan menurunkan kerja tiap rilis menjadi 5 menit. Hitung jam yang dihemat per bulan dan bulan ke berapa usaha itu balik modal. Sebutkan manfaat yang tidak masuk hitungan.

### C. Kasus

11. Pukul 09.40 hari Senin, lima toko melaporkan tidak bisa menyimpan pesanan. Rilis terakhir pukul 09.00 oleh Bayu, menyertakan penambahan kolom di basis data. Sinta baru selesai rapat. Tuliskan urutan tindakanmu dalam 30 menit pertama, pembagian peran, dan pesan pertama kepada pengguna.
12. Setelah insiden, Raka menulis di grup: "Bayu ceroboh, lain kali jangan asal rilis." Bayu jadi diam dan beberapa minggu kemudian menyembunyikan satu kesalahan kecil. Tulis ulang tanggapan yang seharusnya, lalu usulkan tiga perubahan sistem agar kesalahan serupa lebih sulit terjadi.

## Tugas Lapangan: Kartu Operasi Satu Halaman

Pilih satu sistem yang dipakai sungguhan. Tulis satu halaman berisi:

1. Pengguna, jam ramai, dan alur yang paling penting.
2. Dua SLI dan SLO yang jujur, serta aturan saat anggaran menipis.
3. Cara merilis dan cara mundur, dalam langkah berurutan.
4. Tiga peringatan yang benar-benar perlu, dengan penerima dan tindakan pertama.
5. Jadwal cadangan, RPO dan RTO, dan tanggal uji pulih berikutnya.
6. Templat pesan insiden.
7. Nama orang kedua yang bisa melakukan semua itu.

Lalu lakukan satu uji nyata di lingkungan yang aman, misalnya memulihkan cadangan ke tempat terpisah. Catat lamanya dan apa yang mengejutkanmu. Kalau belum punya sistem, kerjakan untuk spreadsheet pesanan: siapa bisa mengubah, bagaimana mengembalikan versi lama, dan di mana salinan kedua.

## Bacaan Lanjutan

- Betsy Beyer dkk., Site Reliability Engineering (O'Reilly). Sumber utama gagasan SLO, anggaran galat, dan postmortem tanpa menyalahkan; ditulis untuk skala Google, jadi ambil prinsipnya.
- Jez Humble dan David Farley, Continuous Delivery (Addison-Wesley). Rinci tentang pipeline rilis.
- Nicole Forsgren, Jez Humble, dan Gene Kim, Accelerate (IT Revolution). Bukti tentang praktik delivery; berkaitan dengan bab 8.
- Michael T. Nygard, Release It! (Pragmatic Bookshelf). Pola ketahanan untuk sistem produksi.
- Gene Kim dkk., The Phoenix Project (IT Revolution). Novel tentang operasi yang kacau, mudah dibaca pemula.
