# Bab 6. Proses Lintas Tim: Serah Terima

> HRO3 Desain Organisasi, bab 6. OPS1 bab 4 mengajarkan cara memetakan proses dengan lajur per peran, menghitung serah terima, dan menyusun tabelnya. C08 bab 6 dan bab 10 memberi catatan serah terima singkat, dan TEC3 membahas alur kerja software serta serah terima vendor. Bab ini tidak mengulangnya. Di sini kamu melihat serah terima sebagai persoalan desain organisasi: siapa memegang hasil dari ujung ke ujung, apa yang dijanjikan satu peran kepada peran berikutnya, dan bagaimana batas antarbagian dibuat supaya pekerjaan tidak jatuh di celahnya. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan masalah di dalam satu pekerjaan dengan masalah di batas antara dua peran.
2. Menyusun kesepakatan serah terima yang menyebut isi, mutu, waktu, dan cara menolak.
3. Menghitung peluang sebuah pekerjaan lolos tanpa ulang di seluruh rantai dan memperkirakan biaya pengerjaan ulang.
4. Mengurai waktu tunggu dari ujung ke ujung dan menemukan di mana pekerjaan diam.
5. Menunjuk pemilik ujung ke ujung tanpa mengambil alih pekerjaan orang lain.
6. Mengatur serah terima karena cuti, pergantian orang, dan giliran.
7. Memperbaiki batas yang rawan dengan uji coba kecil yang bisa diukur.

## Cara Belajar Bab Ini

Sediakan sembilan jam: empat jam membaca dan menghitung ulang, dua jam soal, tiga jam tugas lapangan. Untuk tugas lapangan, pilih satu jenis pekerjaan yang berulang dan melewati minimal tiga orang atau tiga tahap, misalnya pesanan suvenir, perbaikan bug dari klien, atau satu konten dari ide sampai tayang. Ikuti tiga sampai lima pekerjaan nyata dari awal sampai akhir. Satu contoh yang diikuti sungguh-sungguh mengajarkan lebih banyak daripada diagram yang digambar dari ingatan.

Saat membaca, perhatikan kebiasaanmu sendiri sebagai orang yang suka mendelegasikan. Setiap delegasi menciptakan serah terima dua kali: saat tugas diberikan dan saat hasilnya kembali. Banyak delegasi yang gagal sebenarnya gagal di dua titik itu, bukan pada kemampuan orangnya.

## 6.1 Masalah yang Tinggal di Celah

Perhatikan kalimat yang sering terdengar setelah sesuatu salah: "Saya sudah kirim." "Saya tidak pernah terima." "Saya kira kamu yang urus." Tidak ada yang berbohong, dan sering tidak ada yang lalai dengan sengaja. Pekerjaan hilang di antara dua orang karena masing-masing menganggap titik peralihannya berada di sisi yang lain.

**Serah terima** (handoff) adalah perpindahan tanggung jawab atas sebuah pekerjaan, beserta informasi atau barangnya, dari satu peran ke peran berikutnya. Kata yang penting adalah **tanggung jawab**. Mengirim pesan bukan serah terima sampai ada orang yang tahu bahwa pekerjaan itu sekarang miliknya.

Desain organisasi menentukan berapa banyak celah. Struktur fungsional (bab 2) mengelompokkan orang menurut keahlian, sehingga satu pesanan melewati beberapa fungsi: penerimaan, produksi, pengemasan, pengiriman. Struktur berdasarkan produk atau pelanggan mengumpulkan lebih banyak langkah dalam satu kelompok, sehingga celahnya lebih sedikit, tetapi keahlian tersebar. Tidak ada bentuk tanpa celah. Tugas perancang adalah memilih di mana celahnya berada, lalu merawatnya.

### Tiga hal yang hilang di celah

Pertama, **informasi**: rincian yang diketahui penyerah tidak sampai ke penerima. Warna yang diinginkan pelanggan, alasan sebuah fitur diminta, janji khusus yang dibuat lewat telepon.

Kedua, **tanggung jawab**: tidak jelas siapa yang sekarang harus bertindak, terutama ketika ada yang tidak beres.

Ketiga, **waktu**: pekerjaan menunggu di antrean, sering tanpa ada yang tahu bahwa ia menunggu.

Ketiganya punya obat berbeda. Informasi diperbaiki dengan isi serah terima yang jelas. Tanggung jawab diperbaiki dengan pemilik dan konfirmasi terima. Waktu diperbaiki dengan antrean yang terlihat dan batas waktu respons. Kalau kamu mencampurnya, misalnya menambah formulir untuk masalah waktu tunggu, hasilnya hanya pekerjaan administrasi tambahan.

### Mengapa celah muncul di batas

Ada beberapa sebab yang berulang. Orang dinilai berdasarkan hasil bagiannya, bukan hasil akhir: pengemas yang dinilai dari jumlah kemasan tidak punya alasan untuk berhenti saat melihat lilin yang belang. Istilah sama berarti berbeda: "selesai" bagi pengembang bisa berarti kode tertulis, bagi pemegang rilis berarti teruji dan siap dipasang. Penerima tidak pernah dimintai pendapat soal apa yang ia butuhkan. Dan terakhir, serah terima terjadi lewat saluran yang cepat hilang, seperti obrolan pribadi.

### Serah terima saat mendelegasikan: pergi dan pulang

Delegasi adalah serah terima yang paling sering kamu lakukan. Saat tugas **pergi**, penerima perlu tahu lima hal: hasil yang diharapkan, untuk apa hasil itu dipakai, batas yang tidak boleh dilewati (uang, waktu, data, tindakan yang tidak bisa ditarik), kapan diperiksa pertama kali, dan kepada siapa bertanya. "Tolong cari pemasok sumbu baru" terlalu longgar. "Kumpulkan tiga penawaran sumbu ukuran yang sama dengan yang dipakai sekarang, catat harga, jumlah minimum, dan lama kirim; jangan memesan apa pun; kita lihat Jumat" jauh lebih bisa dikerjakan. Kalimat pertama mengundang penerima menebak apakah ia boleh membeli.

Saat tugas **pulang**, sering tidak ada aturan sama sekali. Penerima mengirim berkas tanpa penjelasan, dan pemberi tugas harus membongkar sendiri apa yang sudah dan belum diperiksa. Minta hasil disertai empat hal pendek: apa yang dikerjakan, apa yang belum atau tidak bisa, asumsi yang dipakai, dan keputusan yang masih perlu diambil. Dengan begitu kamu memeriksa bagian yang berisiko, bukan mengulang seluruh pekerjaan.

Titik periksa pertama perlu dibuat awal, misalnya setelah seperlima pekerjaan. Salah paham yang ketahuan di awal murah. Salah paham yang ketahuan saat hasil akhir membuang seluruh usaha, dan sering merusak kepercayaan kedua pihak. Seberapa sering memeriksa bergantung pada pengalaman orangnya dan akibat bila keliru, bukan pada seberapa cemas kamu. Cara menyesuaikannya dengan kesiapan orang dibahas di C09.

## 6.2 Titik Terlemah dan Cara Menemukannya

Sebelum memperbaiki, cari batas mana yang paling sering bermasalah. Gunakan peta lajur yang sudah dipelajari di OPS1 bab 4. Lalu kumpulkan kejadian nyata, bukan kesan.

Buat **catatan gangguan** sederhana selama dua minggu. Setiap kali sebuah pekerjaan dikembalikan, ditanyakan ulang, terlambat, atau diperbaiki, tulis: nomor pekerjaan, di batas mana terdeteksi, di batas mana kemungkinan penyebabnya, jenis masalah (informasi, tanggung jawab, waktu), dan perkiraan waktu yang terbuang.

Bedakan tempat **terdeteksi** dengan tempat **penyebab**. Warna salah mungkin baru terlihat saat pengemasan, padahal sebabnya ada saat pesanan diterima tanpa contoh warna. Kalau kamu memperbaiki tempat terdeteksi, pengemas menjadi pemeriksa yang disalahkan, sementara sumbernya tetap mengalirkan kesalahan.

Contoh catatan Pelita Jaya (ilustrasi):

| Batas | Kejadian 2 minggu | Jenis terbanyak |
|---|---|---|
| Pesanan ke produksi (Dina ke Pak Hasan dan tim cetak) | 9 | Informasi: warna, ukuran, tanggal |
| Cetak ke pendinginan dan pemeriksaan | 3 | Tanggung jawab: siapa memeriksa |
| Produksi ke pengemasan (Pak Joko ke Wati) | 5 | Waktu: tidak tahu sudah dingin |
| Pengemasan ke pengiriman (Wati ke Dina) | 2 | Informasi: alamat, jumlah paket |

Dalam contoh ini Wati, di luar urusan warna katalog dan pesanan hias, juga membantu mengemas.

Batas pertama jelas paling rawan. Jumlahnya kecil, jadi jangan menarik kesimpulan halus dari selisih satu atau dua kejadian. Yang penting adalah urutan besarnya.

### Bertanya kepada kedua sisi

Catatan angka belum menjelaskan sebab. Sesudah dua minggu, temui penyerah dan penerima secara terpisah, sekitar lima belas menit, dengan pertanyaan yang sama. Apa yang paling sering kurang atau kamu tanyakan ulang? Apa yang kamu lakukan ketika itu kurang? Apa yang kamu siapkan tetapi rasanya tidak pernah dipakai? Kapan terakhir kali serah terima ini berjalan mulus, dan apa bedanya?

Pertanyaan kedua sering membuka jalan pintas yang tidak diketahui siapa pun, misalnya pengemas yang diam-diam menelepon pelanggan untuk memastikan alamat. Jalan pintas seperti itu menunjukkan kebutuhan nyata yang belum dipenuhi kesepakatan. Jangan memarahinya; tanyakan apakah langkah itu perlu dijadikan resmi atau diganti dengan informasi yang datang lebih awal. Pertanyaan ketiga menemukan pekerjaan yang bisa dihapus. Pertanyaan keempat menunjukkan bahwa orang-orang ini sebenarnya sudah tahu cara yang baik, hanya belum menjadikannya kebiasaan.

Pisahkan wawancara karena orang jarang mengeluhkan rekannya di depan orangnya, apalagi di usaha keluarga. Rangkum temuannya tanpa menyebut siapa mengatakan apa, lalu bahas bersama. Sampaikan sejak awal bahwa tujuannya memperbaiki cara kerja, bukan menilai orang, dan tepati janji itu.

## 6.3 Kesepakatan Serah Terima

Alat utama bab ini adalah **kesepakatan serah terima** antara penyerah dan penerima. Ini bukan kontrak hukum, hanya selembar kesepakatan kerja. Isinya enam hal:

1. **Pemicu**: kapan serah terima terjadi.
2. **Isi**: informasi atau barang apa yang harus disertakan.
3. **Syarat terima**: kondisi minimal agar penerima mau menerima.
4. **Konfirmasi**: bagaimana penerima menyatakan "sudah saya pegang".
5. **Waktu**: kapan penerima akan mulai atau menjawab.
6. **Penolakan**: apa yang terjadi bila syarat tidak terpenuhi, dan kepada siapa dikembalikan.

Syarat terima adalah bagian yang paling sering hilang. Tanpa itu, penerima merasa tidak enak menolak dan memilih menebak. Tebakan yang salah ditemukan jauh di hilir, ketika perbaikannya paling mahal.

### Contoh: pesanan suvenir

| Bagian | Isi kesepakatan |
|---|---|
| Pemicu | Pelanggan setuju harga dan uang muka diterima |
| Isi | Nama pelanggan, jumlah, ukuran, contoh warna atau kode, kemasan, tanggal kirim, catatan khusus |
| Syarat terima | Semua kolom terisi; warna memakai contoh atau kode, bukan kata seperti "agak hijau" |
| Konfirmasi | Bu Tini memberi paraf pada kartu pesanan |
| Waktu | Kartu dibaca paling lambat hari kerja berikutnya |
| Penolakan | Kartu kembali ke Dina dengan kolom yang kurang dilingkari; produksi belum mulai |

Perhatikan dua hal. Pertama, "contoh warna atau kode" mengganti kata sifat dengan sesuatu yang bisa diperiksa. Kedua, takaran warna tidak ditulis di kartu pesanan. Kartu hanya menyebut kode, dan takarannya tetap disimpan dengan akses terbatas. Serah terima yang baik memberi penerima apa yang ia perlukan, bukan semua yang penyerah tahu.

### Contoh: fitur Studio Kanvas

| Bagian | Desain ke pengembangan (Sinta ke Bayu) |
|---|---|
| Pemicu | Raka menandai tiket siap dikerjakan |
| Isi | Tujuan pengguna, rancangan layar, keadaan kosong dan galat, contoh data, hal yang belum diputuskan |
| Syarat terima | Ada kriteria terima yang bisa diuji dan tidak ada keputusan penting yang tertunda tanpa pemegang |
| Konfirmasi | Bayu memindahkan tiket ke "dikerjakan" setelah membaca |
| Waktu | Pertanyaan Bayu dijawab paling lambat hari kerja berikutnya |
| Penolakan | Tiket kembali ke "perlu klarifikasi" dengan pertanyaan tertulis |

Perbandingan dengan definisi siap dan definisi selesai pada alur kerja software ada di TEC1 dan TEC3; di sini intinya sama untuk usaha apa pun: batas punya pintu, dan pintu punya syarat.

### Menulis bersama, bukan ditetapkan sepihak

Minta penerima menulis lebih dulu apa yang ia butuhkan, lalu penyerah memberi tahu apa yang realistis ia sediakan. Perbedaan keduanya adalah bahan diskusi yang sangat berharga. Bila penerima meminta dua belas kolom sementara penyerah hanya sanggup mengisi tujuh tanpa memperlambat penjualan, cari mana yang benar-benar dipakai. Kolom yang tidak pernah mengubah tindakan siapa pun hapus saja.

### Konfirmasi dengan mengulang

Untuk informasi lisan yang penting, biasakan penerima mengulang inti pesan dengan kata-katanya: "Jadi seratus buah, ukuran sedang, kode H-3, kirim tanggal 12." Penyerah membetulkan bila salah. Cara ini dipakai luas di bidang yang berisiko tinggi, seperti penerbangan dan kesehatan. Ia hampir tidak makan waktu dan menangkap salah dengar seketika. Tetap tulis hasilnya; pengulangan lisan tidak meninggalkan jejak.

### Pengecualian ditulis bersama aturannya

Kesepakatan yang hanya mengatur kasus biasa akan dilanggar pada hari pertama ada pesanan mendesak. Tulis satu baris pengecualian: siapa boleh meloloskan pekerjaan yang belum lengkap, dengan alasan apa, dan bagaimana kekurangannya dikejar. Contoh: Pak Hasan boleh meminta cetak dimulai sebelum alamat kirim lengkap, karena alamat baru diperlukan saat pengiriman. Ia menulis paraf dan tanggal, Dina melengkapi alamat paling lambat saat pendinginan. Tetapi tidak ada pengecualian untuk warna dan jumlah, karena keduanya tidak bisa diperbaiki setelah dicetak tanpa membuang bahan.

Aturan sederhana untuk memilah: kekurangan yang **bisa dilengkapi kemudian tanpa mengulang** boleh dikecualikan; kekurangan yang membuat pekerjaan **harus dibuang** tidak boleh. Hitung juga seberapa sering pengecualian dipakai. Bila separuh pesanan masuk lewat pengecualian, yang salah adalah aturannya atau cara menerima pesanan, bukan orang-orang yang memakainya.

### Di mana kesepakatan disimpan

Kesepakatan yang tersimpan di folder yang tidak pernah dibuka sama saja dengan tidak ada. Tempel di titik serah terimanya: di dekat meja pengemasan, di papan antrean, atau sebagai templat tiket yang muncul saat tiket dibuat. Beri tanggal dan nama pemegangnya, sehingga orang tahu versi mana yang berlaku dan kepada siapa mengusulkan perubahan. Orang baru sebaiknya melihatnya pada hari pertama ia bekerja di batas itu, lalu diminta menjalankan satu serah terima sambil didampingi.

## 6.4 Peluang Lolos Seluruh Rantai

Setiap serah terima yang berjalan "cukup baik" bisa menghasilkan rantai yang buruk. Misalkan peluang sebuah pesanan melewati tiap batas tanpa masalah (ilustrasi):

| Batas | Peluang bersih |
|---|---|
| Pesanan ke produksi | 90% |
| Cetak ke pemeriksaan | 95% |
| Produksi ke pengemasan | 92% |
| Pengemasan ke pengiriman | 96% |

Peluang sebuah pesanan melewati keempatnya tanpa masalah adalah hasil kali:

```
0,90 x 0,95 x 0,92 x 0,96 = 0,755
```

Jadi sekitar 75,5%, walau tiap batas tampak baik. Perhitungan ini menganggap kejadian di tiap batas saling bebas, anggapan yang tidak selalu benar: pesanan rumit cenderung bermasalah di banyak batas sekaligus. Pakai untuk melihat arah, bukan ramalan tepat. Ukuran serupa sering disebut **hasil lolos pertama gabungan** (rolled throughput yield); konsep mutu pengerjaan ulang dibahas di OPS2.

Untuk 40 pesanan per bulan:

```
Pesanan bermasalah = 40 x (1 - 0,755) = 9,8, sekitar 10
```

### Memilih batas yang diperbaiki

Misal ada anggaran untuk memperbaiki satu batas saja, dan perbaikan menaikkan peluang batas pertama dari 90% menjadi 98%:

```
0,98 x 0,95 x 0,92 x 0,96 = 0,822
Pesanan bermasalah = 40 x (1 - 0,822) = 7,1
```

Perbaikan menghemat sekitar 2,7 pesanan bermasalah per bulan. Bandingkan dengan menaikkan batas keempat dari 96% ke 99%:

```
0,90 x 0,95 x 0,92 x 0,99 = 0,779
Pesanan bermasalah = 40 x (1 - 0,779) = 8,9
```

Hanya menghemat sekitar 1. Pilih batas berdasarkan hasil perbaikan yang realistis, biayanya, dan beratnya akibat kesalahan. Masalah keselamatan atau privasi didahulukan walau jarang.

### Menilai biaya pengerjaan ulang

Misal tiap pesanan bermasalah memakan 1,5 jam kerja senilai Rp40 ribu per jam dan bahan atau ongkos tambahan Rp35 ribu (ilustrasi):

```
Biaya per kejadian = 1,5 x 40.000 + 35.000 = Rp95.000
Biaya sebulan awal = 9,8 x 95.000          = Rp931.000
Setelah perbaikan  = 7,1 x 95.000          = Rp674.500
Penghematan        = 931.000 - 674.500     = Rp256.500 per bulan
```

Bila perbaikan memerlukan kartu pesanan dan lima menit ekstra per pesanan bagi Dina:

```
Waktu tambahan = 40 x 5 menit = 200 menit = 3,3 jam
Biaya          = 3,3 x 40.000 = sekitar Rp133.000
Manfaat bersih = 256.500 - 133.000 = sekitar Rp123.000 per bulan
```

Angkanya tidak besar, dan itu informasi yang berguna. Perbaikannya layak, asalkan sederhana. Sistem rumit dengan biaya langganan akan memakan habis manfaatnya. Ada juga manfaat yang tidak masuk hitungan, seperti pelanggan yang tidak kecewa, tetapi sebutkan terpisah dan jangan diberi angka karangan.

### Menghitung per pekerjaan, bukan hanya per batas

Angka per batas memberi tahu di mana masalah lewat. Angka per pekerjaan memberi tahu berapa pelanggan yang merasakannya. Untuk itu, satu kartu per pesanan cukup: di belakangnya ada empat kotak, satu untuk tiap batas, dicentang bila lolos pertama kali dan disilang bila kembali. Di akhir bulan, hitung kartu yang empat kotaknya tercentang.

Misal dari 40 kartu, 31 bersih (ilustrasi):

```
Lolos pertama gabungan = 31 / 40 = 77,5%
```

Sedikit lebih tinggi daripada 75,5% dari hasil kali. Selisihnya bisa berasal dari masalah yang menumpuk pada pesanan yang sama, atau sekadar kebetulan pada jumlah sekecil ini. Kalau dari sembilan kartu bermasalah empat adalah pesanan dengan kemasan khusus, itu petunjuk yang lebih berguna daripada angka persen: mungkin pesanan khusus butuh kartu tambahan, sementara pesanan standar dibiarkan sederhana. Memisahkan jalur standar dari jalur khusus sering menurunkan beban kedua-duanya.

## 6.5 Waktu Tunggu di Antara Tangan

Serah terima yang benar isinya masih bisa lambat. Uraikan **waktu dari ujung ke ujung** (lead time) menjadi **waktu dikerjakan** (touch time) dan **waktu diam** (menunggu di antrean atau menunggu keputusan).

Contoh pesanan suvenir berukuran sedang (ilustrasi, jam kerja):

| Tahap | Dikerjakan | Diam sebelum tahap ini |
|---|---|---|
| Catat pesanan | 0,5 | 0 |
| Tentukan warna | 0,5 | 7 |
| Cetak | 2 | 10 |
| Dingin dan periksa | 1 | 6 |
| Kemas | 1,5 | 8 |
| Kirim | 0,5 | 3 |
| Total | 6 | 34 |

```
Lead time        = 6 + 34 = 40 jam kerja
Bagian dikerjakan = 6 / 40 = 15%
```

Delapan puluh lima persen waktu dihabiskan menunggu. Perlu dicatat, sebagian diam memang tidak bisa dihilangkan: lilin harus dingin. Kalau waktu pendinginan termasuk dalam "diam", pisahkan sebagai waktu proses yang wajib, sehingga kamu tidak mengejar penghematan yang mustahil atau berbahaya.

Target yang masuk akal adalah diam yang berasal dari antrean dan ketidaktahuan. Tujuh jam menunggu warna terjadi karena hanya Pak Hasan yang tahu. Delapan jam sebelum kemas terjadi karena Wati tidak tahu lilin sudah siap. Keduanya persoalan serah terima, bukan persoalan kecepatan tangan.

### Membuat antrean terlihat

Pekerjaan yang diam biasanya tidak terlihat. Papan sederhana dengan kolom per tahap dan satu kartu per pesanan sudah cukup: menunggu warna, siap cetak, mendingin, siap kemas, siap kirim. Kartu berpindah saat serah terima terjadi, sehingga kolom yang menumpuk langsung tampak. TEC3 membahas papan kerja untuk software; prinsipnya sama.

Ada hubungan yang dikenal sebagai **hukum Little**: pada keadaan yang stabil, rata-rata lead time sama dengan jumlah pekerjaan yang sedang berjalan dibagi laju penyelesaian.

```
Lead time = pekerjaan dalam proses / laju selesai
```

Misal Studio Kanvas punya 12 tiket berjalan dan menyelesaikan 4 tiket per minggu:

```
Lead time = 12 / 4 = 3 minggu
```

Dengan laju yang sama, membatasi pekerjaan berjalan menjadi 6 menurunkan rata-rata lead time menjadi 1,5 minggu. Membatasi pekerjaan berjalan berarti berkata "belum" pada tiket baru sampai ada yang selesai, dan itu keputusan organisasi, bukan keputusan alat.

### Batas waktu respons

Sepakati waktu menjawab untuk tiap batas, dibedakan menurut urgensi. Contoh: pertanyaan penghambat dijawab dalam dua jam kerja; pertanyaan biasa paling lambat hari kerja berikutnya. Lalu sepakati juga apa yang boleh dilakukan penerima bila tidak ada jawaban: melanjutkan bagian lain, memakai pilihan bawaan yang aman, atau menghubungi cadangan. Tidak boleh: memilih sendiri sesuatu yang tidak bisa ditarik kembali, seperti memotong bahan khusus atau memasang perubahan ke produksi.

### Contoh: sebelum dan sesudah

Pelita Jaya mencoba tiga perubahan selama satu bulan: kartu pesanan dengan kode warna, daftar warna rutin yang boleh dibaca Bu Tini dengan akses terbatas, dan papan antrean di dinding. Hasil pada pesanan berukuran sebanding (ilustrasi, jam kerja):

| Diam sebelum tahap | Sebelum | Sesudah |
|---|---|---|
| Tentukan warna | 7 | 2 |
| Cetak | 10 | 9 |
| Dingin dan periksa | 6 | 6 |
| Kemas | 8 | 3 |
| Kirim | 3 | 3 |
| Total diam | 34 | 23 |

```
Lead time baru        = 6 + 23 = 29 jam kerja
Penurunan             = 40 - 29 = 11 jam, atau 27,5%
Bagian dikerjakan baru = 6 / 29 = 20,7%
```

Perhatikan apa yang tidak berubah. Diam sebelum cetak hampir tetap, karena penyebabnya bukan serah terima melainkan cetakan yang dipakai bergantian; itu persoalan kapasitas (OPS1). Diam sebelum dingin juga tetap karena sebagian besar adalah waktu proses yang wajib. Membaca hasil seperti ini mencegah kamu memaksakan alat serah terima pada masalah yang bukan miliknya.

Perhatikan pula risiko baru. Daftar warna yang bisa dibaca Bu Tini memperluas orang yang memegang rahasia usaha. Keputusan itu sah, tetapi harus diambil sadar oleh Pak Hasan, dengan batas yang jelas tentang apa yang boleh disalin atau difoto.

## 6.6 Pemilik Ujung ke Ujung

Rantai dengan banyak penyerah dan penerima tetap membutuhkan satu orang yang peduli pada hasil akhirnya. **Pemilik ujung ke ujung** adalah peran yang memantau satu jenis pekerjaan dari pemicu sampai selesai dan bertindak saat macet. Ia tidak harus mengerjakan tiap langkah dan bukan atasan semua orang dalam rantai.

Contoh: Raka adalah pemegang rilis, sehingga ia pemilik ujung ke ujung untuk satu rilis. Ia tidak menulis kode Bayu atau desain Sinta, tetapi ia tahu status tiap tiket, menengahi bila kriteria berbeda tafsir, dan memutuskan mundur bila perlu. Di Pelita Jaya, Dina bisa menjadi pemilik untuk pesanan suvenir: ia menerima pesanan dan ia yang menjawab pelanggan, sehingga wajar ia memantau dari awal sampai kirim.

Perhatikan batasnya. Dina boleh bertanya "kenapa belum dicetak?" tetapi tidak mengubah urutan kerja tim cetak sendiri; keputusan itu di Bu Tini. Tulis peran ini dalam tabel hak keputusan (bab 3):

| Keputusan atau tindakan | Pemilik ujung ke ujung | Pemilik tahap |
|---|---|---|
| Melihat status | Ya | Ya, untuk tahapnya |
| Memberi tahu pelanggan soal keterlambatan | Ya | Memberi informasi |
| Mengubah urutan kerja di suatu tahap | Mengusulkan | Memutuskan |
| Mengubah tanggal yang dijanjikan | Memutuskan bersama Pak Hasan | Memberi informasi |

Pemilik ujung ke ujung tanpa akses informasi hanya jadi penagih. Pastikan ia bisa melihat papan antrean dan kartu pesanan.

### Kalau semua orang pemilik

Kalimat "kita semua bertanggung jawab" terdengar hangat, tetapi di saat macet ia berarti tidak ada yang bertindak. Sebutkan satu nama untuk tiap jenis pekerjaan, dan satu cadangan.

### Eskalasi saat batas macet

Pemilik ujung ke ujung perlu tahu kapan mengangkat masalah ke tingkat lebih tinggi. Tulis pemicunya dalam ukuran, bukan perasaan: kartu diam lebih dari satu hari kerja di kolom yang sama, tanggal janji tinggal dua hari sementara pekerjaan belum masuk tahap terakhir, atau satu kartu ditolak dua kali. Lalu tulis kepada siapa. Eskalasi yang sudah disepakati bukan mengadu; ia bagian dari pekerjaan. Orang yang diadukan lewat aturan yang ia ikut susun jauh lebih jarang merasa diserang.

Bila sering muncul pertentangan antara dua pemilik tahap, misalnya urutan cetak melawan urutan kemas, jangan minta pemilik ujung ke ujung memutuskan diam-diam. Naikkan ke orang yang berhak atas keduanya, sampaikan akibat tiap pilihan bagi pelanggan, lalu catat keputusannya supaya tidak diperdebatkan ulang minggu depan. Konflik antarperan dan cara menanganinya ada di C08 bab 7.

## 6.7 Serah Terima karena Orang Berganti

Serah terima tidak hanya antarperan, tetapi juga antarwaktu: giliran, cuti, sakit, orang keluar, atau proyek berpindah. C08 bab 6 memberi lima pertanyaan catatan singkat. Tambahkan dua hal yang penting untuk desain organisasi.

### Akses dan rahasia

Pekerjaan sering terikat pada akses: akun pelanggan, akun media sosial, kunci server, resep warna. Saat orang berganti, pindahkan akses sesuai kebutuhan, bukan berbagi kata sandi lewat pesan. Pakai pengelola kata sandi atau fitur akun bersama yang sah, cabut akses orang yang tidak lagi memerlukan, dan catat siapa memegang apa. Ketentuan yang berlaku tentang data pelanggan dan karyawan perlu dicek yang terbaru. Untuk rahasia takaran, Pak Hasan menentukan cadangan yang dipercaya sejak jauh hari, bukan saat ia sudah tidak bisa ditanya.

### Uji coba sebelum pergi

Catatan serah terima yang tidak pernah diuji hampir pasti berlubang. Cara termurah: seminggu sebelum cuti, pengganti mengerjakan tugas sementara pemilik lama hanya menonton dan menahan diri untuk tidak mengambil alih. Setiap pertanyaan yang muncul ditambahkan ke catatan. OPS1 bab 2 menyebut uji coba serupa untuk mengurangi risiko orang kunci.

Orang yang keluar mungkin enggan atau merasa tidak dihargai. Perlakukan dengan hormat, beri waktu dibayar untuk serah terima, dan jangan menunda sampai hari terakhir. Dokumentasi juga sebaiknya dibuat sebagai kebiasaan selama orang masih bekerja dengan tenang, bukan baru ketika ada yang akan pergi.

### Serah terima ke pihak luar

Pemasok, jasa kirim, pekerja lepas, atau alat otomatis juga berada di batas. Kesepakatannya sama: apa yang dikirim, kapan dikonfirmasi, apa syarat terima, dan bagaimana menolak. Ada satu tambahan: pertimbangkan data apa yang boleh keluar. Alamat dan nomor telepon pelanggan hanya diberikan sejauh diperlukan untuk pengiriman. Kalau sebuah langkah diserahkan kepada alat AI, hasilnya tetap memerlukan pemegang manusia yang memeriksa; bab 7 membahas pembagian kerja ini, dan kemampuan alat perlu dicek yang terbaru.

### Isi catatan saat pekerjaan berpindah di tengah jalan

Pekerjaan yang berpindah saat setengah selesai lebih berbahaya daripada yang berpindah di batas tahap, karena keadaannya tidak baku. Catatannya perlu menjawab apa yang sudah dilakukan, apa yang sedang berlangsung dan tidak boleh ditinggal, langkah berikut, hal yang sudah dijanjikan kepada orang luar, dan risiko yang kamu curigai tetapi belum pasti. Butir terakhir paling sering dibuang karena terasa seperti dugaan, padahal justru itu yang tidak bisa ditemukan sendiri oleh pengganti.

Contoh serah terima giliran di Pelita Jaya (ilustrasi): "Loyang 3 dan 4 dituang pukul 14.00, belum diperiksa; jangan dipindah dulu. Pesanan kode H-3 dijanjikan Jumat, kurang 40 buah. Kompor kedua apinya tidak stabil sejak siang, jangan dipakai sebelum diperiksa Pak Hasan." Hal yang menyangkut keselamatan diletakkan sebagai tanda di alatnya juga, bukan hanya di buku, dan disampaikan langsung. Prosedur keselamatan kerja yang berlaku perlu dicek yang terbaru.

Untuk software, padanannya: cabang kode yang belum digabung, perubahan data yang sudah dijalankan sebagian, pekerjaan terjadwal yang akan berjalan malam ini, dan janji kepada klien. Pengganti yang tidak tahu bahwa sebuah migrasi data baru separuh jalan bisa memperburuk keadaan hanya dengan mengulangnya.

## 6.8 Memperbaiki Batas: Kecil, Terukur, Bisa Dibatalkan

Urutan kerja yang disarankan:

1. Pilih satu batas yang paling rawan dari catatan gangguan.
2. Rapatkan singkat penyerah dan penerima: apa yang paling sering salah, apa yang dibutuhkan.
3. Tulis kesepakatan satu halaman.
4. Coba dua minggu pada semua pekerjaan jenis itu, bukan hanya yang mudah.
5. Ukur dengan ukuran yang sama seperti garis awal.
6. Pertahankan, ubah, atau batalkan.

Sering perbaikan yang berhasil justru menghapus serah terima, bukan menambah dokumen. Contoh: bila satu orang bisa menerima pesanan sekaligus menuliskan kode warna dari daftar yang disetujui, satu batas lenyap untuk pesanan standar. Tanyakan tiga hal sebelum menambah aturan: bisakah langkah digabung? Bisakah penerima melihat langsung tanpa diberi tahu? Bisakah kesalahan dicegah di sumber?

### Cara membicarakan masalah batas tanpa saling menyalahkan

Rapat tentang serah terima gampang berubah menjadi pengadilan. Mulai dari satu pekerjaan nyata, ceritakan urutan kejadiannya, dan tanyakan pada tiap langkah: informasi apa yang dimiliki orang itu saat itu? Apa yang membuat pilihannya masuk akal? Hasilnya hampir selalu menunjuk ke kondisi, seperti formulir yang tidak punya kolom tanggal atau pesan yang tenggelam, bukan ke watak orang. Kalau ternyata memang ada kelalaian atau kecurangan, tangani terpisah dengan cara yang adil, dan jangan dijadikan alasan untuk tidak memperbaiki sistem.

### Ukuran yang dipakai

| Ukuran | Cara menghitung | Kegunaan |
|---|---|---|
| Lolos pertama di batas | Diterima tanpa kembali / total | Mutu isi |
| Waktu diam | Jam sejak siap sampai dikerjakan | Antrean |
| Pertanyaan ulang | Jumlah per 10 pekerjaan | Kelengkapan |
| Ketepatan janji | Selesai tepat tanggal / total | Hasil akhir |

Cukup dua atau tiga ukuran. Ukuran yang dicatat dengan tangan dan memakan banyak waktu akan berhenti diisi pada minggu kedua. Hindari menjadikan ukuran sebagai alat menghukum penyerah: bila penolakan kartu dipakai untuk mempermalukan Dina, penerima akan berhenti menolak dan kembali menebak.

### Mengurangi serah terima lewat susunan tim

Kalau sebuah batas tetap bermasalah walau kesepakatannya sudah baik, pertanyakan susunannya. Ada tiga cara mengurangi jumlah batas.

Pertama, **satu orang memegang langkah berurutan**. Wati bisa memeriksa lalu langsung mengemas, sehingga batas "periksa ke kemas" hilang. Risikonya, pemeriksaan jadi kurang kritis karena orang yang sama ingin segera mengemas, dan beban menumpuk pada satu orang. Periksa dengan contoh acuan dan, untuk hal yang berat akibatnya, tetap minta mata kedua.

Kedua, **satu tim kecil memegang satu jenis pekerjaan utuh**. Untuk Studio Kanvas, satu klien media bisa dipegang Sinta bersama satu penulis lepas dari ide sampai tayang, dengan Raka hanya di titik persetujuan. Batas antarkeahlian mengecil, tetapi Sinta menjadi satu-satunya yang tahu klien itu, sehingga perlu cadangan.

Ketiga, **beri penerima akses langsung** ke sumber. Pengemas yang bisa melihat papan antrean tidak perlu diberi tahu bahwa lilin sudah dingin. Pengembang yang mendengar sendiri sepuluh menit penjelasan klien sering memahami lebih baik daripada membaca ringkasan tiga halaman. Akses langsung perlu batas, supaya pelaksana tidak dibanjiri permintaan yang seharusnya lewat pemegang prioritas.

Susunan juga memengaruhi hasil. Ada pengamatan yang dikenal sebagai hukum Conway: rancangan sistem cenderung mencerminkan jalur komunikasi organisasi yang membuatnya. Di software, batas antara dua orang sering menjadi batas antara dua bagian kode, dan celah di komunikasi muncul sebagai cacat di sambungannya. Karena itu saat membagi pekerjaan, pikirkan juga sambungan hasilnya.

### Kapan tidak perlu diapa-apakan

Tidak semua batas perlu kesepakatan tertulis. Bila dua orang duduk semeja, pekerjaannya mudah diulang, kesalahan langsung terlihat, dan catatan gangguan selama dua minggu hampir kosong, menambah kartu hanya menambah beban. Simpan tenaga untuk batas yang jarang dilalui tetapi mahal bila gagal, seperti pesanan khusus bernilai besar atau pemasangan perubahan yang menyangkut data pelanggan, dan batas yang sering dilalui dan sering bermasalah. Tinjau lagi bila orangnya berganti, jumlah pekerjaan naik tajam, atau lokasi kerja berpisah. Kesepakatan yang tidak lagi dibutuhkan boleh dicabut dengan terang, supaya orang tidak belajar bahwa aturan tertulis bisa diabaikan diam-diam.

## 6.9 Studi Kasus

### Kasus 1: Suvenir Pernikahan yang Salah Tanggal

Dina menerima pesanan lewat pesan suara dari sepasang calon pengantin: 200 lilin, "untuk acara bulan depan". Ia meneruskan pesan suara itu ke obrolan keluarga. Pak Hasan mendengar "200 lilin" dan menyiapkan bahan. Dua minggu kemudian keluarga pengantin bertanya kapan barang datang, karena acara ternyata lebih awal.

Pertanyaan pertama bukan siapa yang salah. Apa yang hilang? Informasi (tanggal pasti) dan tanggung jawab (tidak ada yang mengonfirmasi tanggal ke pelanggan). Saluran pesan suara di obrolan keluarga tidak punya syarat terima.

Perbaikan: kartu pesanan dengan kolom tanggal kirim sebagai tanggal kalender; pesanan belum masuk produksi sebelum kartu lengkap dan pelanggan membalas ringkasan tertulis; Dina sebagai pemilik ujung ke ujung. Untuk pesanan saat ini, beri tahu pelanggan secara jujur tentang apa yang bisa dan tidak bisa dipenuhi, tawarkan pilihan, dan jangan menjanjikan kecepatan yang membahayakan mutu atau keselamatan.

### Kasus 2: Rilis Studio Kanvas yang Menggantung

Bayu menandai tiket "selesai" pada hari Selasa. Raka mengira akan diuji oleh Bayu sendiri, Bayu mengira Raka yang menguji. Jumat sore klien bertanya, dan baru ketahuan tidak ada yang menguji. Perubahan itu dipasang terburu-buru dan harus ditarik kembali.

Akar masalahnya arti "selesai" berbeda. Kesepakatan baru: status dipecah menjadi "kode siap diperiksa", "diuji", dan "siap rilis", tiap status punya pemegang. Raka, sebagai pemegang rilis, tidak memasang apa pun yang belum berstatus "siap rilis". Kriteria uji ditulis sebelum pengerjaan. Untuk menarik kembali perubahan, lihat cara di TEC3.

Jangan sampai perbaikan menambah beban berlebihan pada tim tiga orang. Status tambahan cukup satu klik; laporan harian tidak perlu.

### Kasus 3: Konten untuk Klien Media

Studio Kanvas mengerjakan konten untuk satu klien. Sinta menulis draf, klien menyetujui lewat obrolan pribadi ke Raka, lalu Sinta menerbitkan. Suatu kali klien menyatakan tidak pernah menyetujui versi yang terbit.

Di sini masalahnya batas dengan pihak luar. Persetujuan lisan atau di obrolan pribadi mudah hilang dan diperdebatkan. Kesepakatan: persetujuan tertulis pada satu tempat, merujuk versi tertentu; tidak ada penerbitan tanpa itu; klien tahu aturannya sejak awal. Untuk konten yang dibantu AI, ada pemegang manusia yang memeriksa fakta dan hak sebelum tayang. Ketentuan tentang hak cipta dan kewajiban pengungkapan perlu dicek yang terbaru.

## 6.10 Kesalahan Umum

**Menganggap mengirim sama dengan menyerahkan.** Tanpa konfirmasi, pekerjaan bisa belum dipegang siapa pun.

**Memperbaiki tempat terdeteksi, bukan sumber.** Pemeriksa di hilir disalahkan, kesalahan tetap mengalir.

**Menambah formulir untuk masalah waktu tunggu.** Antrean tidak hilang karena kolom bertambah.

**Menyalin seluruh pengetahuan ke penerima.** Termasuk rahasia yang tidak diperlukan.

**Tidak memberi penerima hak menolak.** Ia menebak, dan tebakan mahal.

**Membiarkan "selesai" tanpa arti bersama.** Tiap orang punya definisi sendiri.

**Membuat pemilik ujung ke ujung tanpa informasi atau batas wewenang.** Ia menjadi penagih atau malah mengambil alih pekerjaan orang.

**Merancang untuk kasus biasa saja.** Pesanan mendesak, perubahan mendadak, dan orang sakit adalah tempat serah terima paling sering pecah. Tulis juga jalur pengecualiannya.

**Tidak pernah meninjau.** Kesepakatan lama yang tidak cocok lagi akan dilewati diam-diam.

### Kesalahan yang khas pada orang yang suka mendelegasikan

Ada satu pola yang layak kamu periksa pada diri sendiri. Tugas dilempar lewat satu kalimat, lalu baru dibuka lagi ketika tenggat tiba. Di antara keduanya tidak ada serah terima sama sekali: penerima tidak tahu apakah ia boleh bertanya, dan pemberi tugas tidak tahu bahwa pekerjaan berhenti sejak hari kedua karena satu akses belum diberikan. Delegasi seperti ini terasa hemat waktu, padahal biayanya hanya ditunda ke saat yang paling mahal.

Periksa tiga delegasi terakhirmu. Untuk masing-masing, apakah hasil yang diharapkan tertulis, apakah ada titik periksa pertama, dan apakah penerima mengatakan sendiri bahwa ia sudah paham? Kalau jawabannya tidak pada dua dari tiga, mulai dari sana sebelum merancang proses orang lain. Cara kamu menyerahkan pekerjaan akan ditiru oleh orang yang kamu pimpin ketika giliran mereka menyerahkannya kepada orang berikutnya.

## Rangkuman

Serah terima adalah perpindahan tanggung jawab beserta informasi atau barang. Celahnya menghilangkan informasi, tanggung jawab, atau waktu, dan masing-masing butuh obat berbeda. Cari batas paling rawan dari kejadian nyata, bedakan tempat terdeteksi dari sumbernya, lalu tulis kesepakatan yang menyebut pemicu, isi, syarat terima, konfirmasi, waktu, dan cara menolak. Peluang lolos seluruh rantai adalah hasil kali peluang tiap batas, sehingga rantai panjang bisa buruk walau tiap batas tampak baik. Urai lead time menjadi dikerjakan dan diam, buat antrean terlihat, dan batasi pekerjaan berjalan. Satu pemilik ujung ke ujung menjaga hasil akhir tanpa mengambil alih keputusan tahap. Perbaikan dicoba kecil, diukur, dan bisa dibatalkan. Sering perbaikan terbaik adalah menghapus satu serah terima.

## Glosarium

| Istilah | Arti singkat |
|---|---|
| Serah terima | Perpindahan tanggung jawab beserta informasi atau barang |
| Kesepakatan serah terima | Janji kerja antara penyerah dan penerima |
| Syarat terima | Kondisi minimal agar pekerjaan diterima |
| Lolos pertama | Melewati tahap tanpa dikembalikan |
| Hasil lolos pertama gabungan | Hasil kali peluang lolos di semua tahap |
| Lead time | Waktu dari pemicu sampai selesai |
| Touch time | Waktu pekerjaan benar-benar dikerjakan |
| Waktu diam | Waktu menunggu tanpa dikerjakan |
| Pekerjaan dalam proses | Pekerjaan yang sudah dimulai dan belum selesai |
| Hukum Little | Lead time = pekerjaan dalam proses / laju selesai |
| Pemilik ujung ke ujung | Peran yang menjaga hasil akhir satu jenis pekerjaan |
| Catatan gangguan | Daftar kejadian saat pekerjaan kembali atau macet |

## Soal Latihan

### A. Konsep

1. Mengapa mengirim pesan belum tentu merupakan serah terima?
2. Jelaskan tiga hal yang hilang di celah dan obat yang cocok untuk masing-masing.
3. Mengapa syarat terima dan hak menolak penting bagi penerima?
4. Apa bedanya pemilik ujung ke ujung dengan atasan semua orang dalam rantai?
5. Mengapa memperbaiki tempat masalah terdeteksi bisa gagal?

### B. Hitungan dan Penerapan

6. Sebuah pekerjaan melewati tiga batas dengan peluang lolos 95%, 90%, dan 85%. Hitung peluang lolos gabungan dan jumlah pekerjaan bermasalah dari 60 pekerjaan.
7. Untuk rantai pada soal 6, bandingkan menaikkan batas ketiga menjadi 95% dengan menaikkan batas pertama menjadi 99%. Mana yang lebih menguntungkan menurut jumlah pekerjaan bermasalah?
8. Sebuah pesanan dikerjakan 5 jam dan diam 45 jam. Hitung lead time, bagian dikerjakan, lalu lead time baru bila diam dikurangi 40%.
9. Tim menyelesaikan 5 tiket per minggu dengan 20 tiket berjalan. Hitung lead time rata-rata, dan jumlah tiket berjalan yang diperlukan agar lead time menjadi 2 minggu bila laju tetap.
10. Tulis kesepakatan serah terima enam bagian untuk satu batas di usahamu atau contoh fiktif.

### C. Kasus

11. Toko fiktif Rumah Rajut menerima pesanan lewat obrolan, pemilik menentukan benang, perajut mengerjakan, anggota keluarga mengemas. Dari 30 pesanan sebulan, 6 salah warna, 3 terlambat karena pengemas tidak tahu barang siap, dan 2 alamat salah. Tentukan prioritas, rancang perbaikan dua batas, dan cara mengukurnya.
12. Pengembang di sebuah tim kecil berkata, "Sudah saya bereskan," sementara klien berkata fiturnya belum bisa dipakai. Rancang status, syarat, dan pemegang tiap status, serta cara membicarakan kejadian itu tanpa menyalahkan.

## Tugas Lapangan: Ikuti Tiga Pekerjaan dari Ujung ke Ujung

1. **Pilih satu jenis pekerjaan** yang berulang dan melewati minimal tiga orang atau tahap. Minta izin orang yang terlibat.
2. **Ikuti tiga pekerjaan.** Catat waktu tiap serah terima, waktu dikerjakan, dan waktu diam. Pakai nomor atau inisial, bukan data pribadi pelanggan.
3. **Catat gangguan** selama dua minggu dengan format pada 6.2.
4. **Hitung** lead time, bagian dikerjakan, dan peluang lolos tiap batas bila datanya cukup. Bila jumlahnya kecil, sebutkan bahwa angkanya hanya gambaran.
5. **Tulis satu kesepakatan serah terima** untuk batas paling rawan bersama penyerah dan penerimanya.
6. **Uji dua minggu**, bandingkan dengan garis awal, lalu putuskan: pertahankan, ubah, atau batalkan.

Serahkan satu halaman peta, satu halaman kesepakatan, dan setengah halaman hasil uji.

## Bacaan Lanjutan

- Geary A. Rummler dan Alan P. Brache, *Improving Performance: How to Manage the White Space on the Organization Chart*. Tentang proses lintas bagian dan celah di antara kotak bagan.
- Atul Gawande, *The Checklist Manifesto*. Daftar periksa pada pekerjaan yang rumit dan berpindah tangan.
- Donald G. Reinertsen, *The Principles of Product Development Flow*. Antrean, pekerjaan dalam proses, dan alur.
- Matthew Skelton dan Manuel Pais, *Team Topologies*. Batas antartim dan cara berinteraksi, terutama di organisasi software.
