# Bab 7. Vendor dan Outsourcing: Kontrak dan Kontrol

> TEC3 Kepemimpinan Engineering dan Delivery, bab 7. Bab-bab sebelumnya membahas cara timmu sendiri bekerja: menyusun prioritas kerja, memperkirakan, memutuskan arsitektur, membayar utang teknis, merilis, dan menjaga keamanan. Bab ini membahas saat sebagian pekerjaan atau sistem berada di tangan pihak luar. Keputusan buat atau serahkan untuk produksi fisik sudah dibahas di OPS4 bab 7 (make or buy dan maklon), jadi di sini fokusnya pekerjaan dan layanan software. Bagian kontrak bukan nasihat hukum: untuk perjanjian yang nilainya berarti, minta bantuan profesional hukum dan cek aturan yang berlaku saat itu. Studio Kanvas, Kanvas Pesanan, dan semua tokoh di dalamnya fiktif, dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Memutuskan pekerjaan mana yang sebaiknya dipegang sendiri, dibeli sebagai layanan, atau diserahkan ke pihak luar.
2. Membandingkan pilihan berdasarkan biaya total, bukan hanya harga di penawaran.
3. Memilih vendor atau pekerja lepas dengan kriteria tertulis dan uji coba kecil.
4. Menulis lingkup kerja yang bisa diperiksa hasilnya.
5. Mengenali klausul kontrak yang melindungi kode, data, uang, dan jalan keluarmu.
6. Mengendalikan pekerjaan yang sedang berjalan tanpa mengambil alih pekerjaan vendor.
7. Menyiapkan rencana keluar sebelum kamu membutuhkannya.

## Cara Belajar Bab Ini

Siapkan sembilan sampai sepuluh jam: empat jam membaca dan menghitung ulang contoh, dua jam soal latihan, dan sisanya untuk tugas lapangan. Sebelum mulai, buat daftar semua pihak luar yang saat ini kamu andalkan: hosting, domain, layanan email, alat desain, pekerja lepas, penyedia layanan AI, dan seterusnya. Daftar itu biasanya lebih panjang daripada yang kamu duga, dan sebagian di antaranya tidak pernah kamu putuskan secara sadar.

Kamu sudah terbiasa mendelegasikan. Itu modal yang berguna, tetapi ada bedanya. Saat mendelegasikan kepada orang di tim, kamu bisa melihat mereka bekerja, bertanya kapan saja, dan memperbaiki arah di hari yang sama. Saat menyerahkan pekerjaan kepada pihak luar, yang kamu miliki hanya apa yang tertulis, apa yang bisa kamu periksa, dan apa yang bisa kamu ambil kembali.

## 7.1 Yang Diserahkan dan yang Tidak

Ada tiga cara mendapatkan sesuatu dari luar. Pertama, **membeli layanan jadi**: kamu berlangganan software yang sudah ada, seperti layanan pengiriman email atau penyimpanan berkas. Kedua, **menyewa tenaga**: pekerja lepas atau agensi mengerjakan sesuatu untukmu, hasilnya menjadi bagian dari produkmu. Ketiga, **menyerahkan fungsi**: pihak luar menjalankan satu urusan secara berkelanjutan, misalnya merawat server atau melayani pertanyaan pelanggan di luar jam kerja.

Ketiganya sering dicampur, padahal risikonya berbeda. Layanan jadi berisiko pada perubahan harga, perubahan fitur, dan penutupan layanan. Tenaga sewaan berisiko pada kualitas, keterlambatan, dan pengetahuan yang pergi bersama orangnya. Fungsi yang diserahkan berisiko pada ketergantungan jangka panjang: setelah setahun, mungkin tidak ada lagi orang di timmu yang tahu cara melakukannya.

### Empat pertanyaan penyaring

Sebelum mencari vendor, jawab empat pertanyaan ini secara tertulis.

1. **Apakah ini yang membuat produkmu dipilih?** Kalau Kanvas Pesanan dipilih pengguna karena pencatatan pesanannya cocok dengan cara usaha kecil bekerja, bagian itu inti. Menyerahkannya berarti menyerahkan alasan orang memilihmu.
2. **Apakah kebutuhannya umum atau khas?** Mengirim email pengingat adalah kebutuhan umum; ribuan usaha sudah memerlukannya, dan layanan jadi biasanya cukup. Aturan diskon khusus pesanan musiman adalah kebutuhan khas.
3. **Apakah timmu punya waktu dan kemampuan?** Waktu yang dipakai untuk membuat sistem pengiriman email sendiri adalah waktu yang tidak dipakai untuk memperbaiki pencatatan pesanan.
4. **Kalau pihak luar berhenti besok, apa yang terjadi?** Jika jawabannya "usaha berhenti", ketergantungan itu harus dipikirkan lebih serius, berapa pun murahnya.

### Contoh di Studio Kanvas

Studio Kanvas terdiri dari Raka (memegang peran product manager), Sinta (desain dan konten), dan Bayu (pengembang). Mereka menimbang empat kebutuhan.

| Kebutuhan | Inti? | Umum? | Kapasitas tim | Keputusan awal |
| --- | --- | --- | --- | --- |
| Alur pencatatan pesanan | Ya | Tidak | Ada | Kerjakan sendiri |
| Pengiriman email notifikasi | Tidak | Ya | Ada, tapi mahal | Layanan jadi |
| Ilustrasi untuk halaman promosi | Tidak | Sebagian | Tidak cukup | Pekerja lepas |
| Uji di banyak jenis ponsel | Tidak | Ya | Tidak cukup | Pekerja lepas atau layanan uji |

Perhatikan kolom "keputusan awal". Jawaban empat pertanyaan menghasilkan arah, bukan keputusan akhir. Keputusan akhir baru keluar setelah kamu menghitung biaya dan memeriksa pilihan yang ada.

Satu jebakan khas tim kecil: menyerahkan bagian yang tidak disukai, bukan bagian yang tidak inti. Bayu tidak suka mengurus pencadangan data. Ketidaksukaan itu bukan alasan menyerahkannya tanpa pengawasan, karena data pesanan pelanggan adalah hal yang paling tidak boleh hilang.

## 7.2 Model Kerja dan Cara Membayar

Cara membayar menentukan perilaku kedua pihak. Kenali lima model berikut.

| Model | Cara bayar | Cocok bila | Risiko utama bagimu |
| --- | --- | --- | --- |
| Harga tetap | Jumlah pasti untuk lingkup pasti | Lingkup jelas dan stabil | Perubahan menjadi sumber sengketa; vendor bisa memangkas mutu |
| Waktu dan bahan | Per jam atau per hari | Lingkup belum jelas | Biaya membengkak tanpa batas |
| Waktu dan bahan berbatas | Per jam, dengan plafon | Lingkup agak jelas, ingin fleksibel | Plafon habis sebelum hasil selesai |
| Bertahap (milestone) | Bayar setelah tiap tahap diterima | Proyek lebih dari dua atau tiga minggu | Tahap didefinisikan kabur |
| Retainer | Biaya bulanan untuk kuota tenaga | Perawatan rutin | Kuota tidak terpakai atau tidak cukup |

Tidak ada model yang selalu terbaik. Harga tetap memindahkan sebagian risiko ketidakpastian ke vendor, dan vendor yang waras akan menagih harga untuk risiko itu. Waktu dan bahan menyimpan risiko itu padamu, dengan harga satuan yang lebih jujur.

### Membandingkan harga tetap dengan waktu dan bahan

Raka menerima dua tawaran untuk fitur ekspor laporan. Penawaran A: harga tetap Rp19 juta. Penawaran B: waktu dan bahan, Rp150 ribu per jam, dengan perkiraan vendor 100 jam.

Perkiraan 100 jam adalah satu angka tunggal. Dari pengalaman tim, Raka menuliskan tiga kemungkinan:

| Skenario | Jam | Peluang | Biaya waktu dan bahan (Rp juta) |
| --- | --- | --- | --- |
| Lancar | 100 | 50% | 15 |
| Ada kesulitan | 130 | 30% | 19,5 |
| Banyak perubahan | 180 | 20% | 27 |

```
Jam rata-rata tertimbang = 0,5 x 100 + 0,3 x 130 + 0,2 x 180 = 125 jam
Biaya rata-rata tertimbang = 125 x 150.000 = Rp18,75 juta
```

Secara rata-rata, waktu dan bahan sedikit lebih murah daripada Rp19 juta. Tetapi selisihnya hanya Rp250 ribu, sedangkan skenario terburuknya Rp27 juta, Rp8 juta di atas harga tetap. Kalau kas Studio Kanvas tipis, membayar sedikit lebih mahal untuk kepastian masuk akal. Kalau kas longgar dan lingkupnya akan banyak berubah, waktu dan bahan dengan plafon bisa lebih baik, karena harga tetap yang diubah-ubah sering berakhir dengan biaya tambahan juga.

Peluang di tabel itu adalah perkiraan subjektif, bukan fakta. Manfaatnya ada pada memaksamu melihat rentang, bukan pada ketelitian angkanya. Cara menyusun rentang perkiraan sudah dibahas di bab 2.

### Retainer: hitung jam yang benar-benar terpakai

Retainer terlihat murah per jam karena dijual dalam paket. Misalnya, sebuah tawaran perawatan: Rp2,4 juta per bulan untuk kuota 20 jam, atau Rp120 ribu per jam, dan jam yang tidak terpakai hangus. Kalau tiga bulan terakhir kebutuhanmu 8, 14, dan 11 jam, rata-ratanya 11 jam.

```
Biaya per jam terpakai = 2.400.000 / 11 = sekitar Rp218.000
```

Itu lebih mahal daripada tarif per jam Rp150 ribu yang tampak "lebih tinggi" tadi. Retainer tetap bisa masuk akal bila yang kamu beli adalah jaminan ada orang yang menanggapi dalam waktu tertentu. Kalau begitu, pastikan janji tanggapannya tertulis, dan tanyakan apakah sisa jam bisa dibawa ke bulan berikutnya.

### Kapan bertahap

Untuk pekerjaan yang lebih dari dua atau tiga minggu, bagi pembayaran menurut hasil yang bisa diperiksa. Misalnya, fitur senilai Rp30 juta:

| Tahap | Yang harus diterima | Bagian | Nilai (Rp juta) |
| --- | --- | --- | --- |
| 1 | Rancangan alur dan daftar kriteria disetujui | 20% | 6 |
| 2 | Fungsi utama berjalan di lingkungan uji | 30% | 9 |
| 3 | Semua kriteria lulus, dokumentasi diserahkan | 30% | 9 |
| 4 | Dua minggu setelah rilis tanpa cacat berat | 20% | 6 |

Tahap keempat penting. Banyak cacat baru muncul setelah dipakai sungguhan. Menahan sebagian pembayaran membuat vendor punya alasan untuk kembali. Namun jangan menahan porsi yang terlalu besar atau terlalu lama, karena vendor yang baik akan menolak, dan vendor yang menerima mungkin yang sedang sangat butuh uang. Aturan penahanan harus ditulis jelas di kontrak, bukan diputuskan sepihak setelah pekerjaan selesai.

## 7.3 Biaya Total, Bukan Harga Penawaran

Harga di penawaran hanyalah bagian yang terlihat. **Biaya total kepemilikan** (total cost of ownership, TCO) mencakup semua yang kamu keluarkan sejak keputusan dibuat sampai sistem itu berhenti dipakai: biaya awal, waktu tim untuk mengarahkan dan memeriksa, biaya perawatan, biaya langganan, biaya pindah, dan biaya kegagalan yang bisa diperkirakan.

Waktu timmu bukan gratis. Di contoh TEC1 bab 1, satu jam tim Studio Kanvas dinilai Rp150 ribu sebagai biaya kesempatan (ilustrasi). Angka itu dipakai juga di sini.

### Contoh: pengingat tagihan otomatis

Kanvas Pesanan ingin mengirim pengingat tagihan otomatis kepada pelanggan pengguna. Tiga pilihan:

**Pilihan A, dibuat Bayu sendiri.** Pembuatan 80 jam. Perawatan 4 jam per bulan.

**Pilihan B, pekerja lepas.** Bayaran Rp8 juta. Raka dan Bayu menghabiskan 16 jam untuk menjelaskan dan memeriksa. Perawatan 3 jam per bulan oleh Bayu.

**Pilihan C, layanan jadi.** Langganan Rp400 ribu per bulan. Integrasi 20 jam. Pengelolaan 1 jam per bulan.

```
Tahun pertama
A = 80 x 0,15 + 4 x 12 x 0,15           = 12 + 7,2          = 19,2
B = 8 + 16 x 0,15 + 3 x 12 x 0,15       = 8 + 2,4 + 5,4     = 15,8
C = 20 x 0,15 + 0,4 x 12 + 1 x 12 x 0,15 = 3 + 4,8 + 1,8    = 9,6
(Rp juta)
```

Sekarang tiga tahun, dengan asumsi harga tidak berubah:

```
A = 12 + 3 x 7,2          = 33,6
B = 8 + 2,4 + 3 x 5,4     = 26,6
C = 3 + 3 x (4,8 + 1,8)   = 22,8
```

Pilihan C paling murah, tetapi jangan berhenti di sini. Tanyakan apa yang membuat hitungan itu berbalik.

### Uji kepekaan sederhana

Berapa kenaikan langganan yang membuat C sama mahal dengan B selama tiga tahun?

```
Selisih B - C = 26,6 - 22,8 = 3,8
Tambahan langganan per bulan agar impas = 3,8 / 36 = 0,106
Langganan impas = 0,4 + 0,106 = 0,506 (sekitar Rp506 ribu)
```

Jadi kenaikan sekitar seperempat dari harga sekarang sudah cukup untuk menghapus keunggulan C atas B. Kalau layanan itu dikenai biaya per pesan, pertumbuhan pengguna juga bisa mengubah hasilnya. Catat asumsi itu, dan cek harga terbaru penyedia sebelum memutuskan.

Ada biaya yang sulit diangkakan tetapi harus ditulis: ketergantungan, lokasi data, dan kendali atas tampilan pesan. Tulis di bawah tabel sebagai catatan, jangan dibuang hanya karena tidak bisa dijumlahkan.

## 7.4 Memilih Vendor

Cara memilih yang buruk: bertanya kepada satu kenalan, menerima penawaran pertama, lalu berharap. Cara yang lebih baik punya empat langkah: tulis kebutuhan, kumpulkan dua atau tiga kandidat, nilai dengan kriteria yang ditetapkan lebih dulu, lalu uji dengan pekerjaan kecil berbayar.

### Kriteria berbobot

Tetapkan kriteria dan bobot **sebelum** melihat penawaran. Kalau bobot disusun setelah melihat, kamu akan cenderung membenarkan pilihan yang sudah disukai.

Raka menilai dua kandidat untuk pekerjaan integrasi, dengan skor 1 sampai 5.

| Kriteria | Bobot | Kandidat X | Kandidat Y |
| --- | --- | --- | --- |
| Pengalaman pada pekerjaan serupa | 25 | 4 | 3 |
| Komunikasi dan kejelasan pertanyaan | 20 | 3 | 5 |
| Mutu hasil uji coba | 30 | 3 | 4 |
| Harga | 15 | 5 | 3 |
| Kemampuan serah terima dan dokumentasi | 10 | 2 | 4 |

```
X = (25x4 + 20x3 + 30x3 + 15x5 + 10x2) / 100 = 345 / 100 = 3,45
Y = (25x3 + 20x5 + 30x4 + 15x3 + 10x4) / 100 = 380 / 100 = 3,80
```

Y lebih unggul walau lebih mahal. Skor ini bukan pengganti pertimbangan. Selisih 0,35 pada skala kecil bisa berubah bila satu nilai digeser satu angka. Gunakan tabel untuk memastikan hal-hal penting tidak terlupa, lalu baca catatannya.

### Pertanyaan yang membuka banyak hal

- "Ceritakan pekerjaan yang pernah terlambat. Apa yang terjadi dan apa yang kamu lakukan?" Vendor yang tidak punya cerita sama sekali mungkin belum berpengalaman, atau tidak jujur.
- "Bagian mana dari permintaan kami yang belum jelas menurutmu?" Kandidat yang baik akan menemukan lubang.
- "Siapa persisnya yang akan mengerjakan?" Pada agensi, orang yang menjual sering bukan orang yang membuat.
- "Bagaimana kami mengambil alih kalau kerja sama berakhir?" Jawaban yang gelisah adalah tanda peringatan.
- "Apakah sebagian pekerjaan diserahkan lagi ke pihak lain?"

Hubungi rujukan bila ada. Tanyakan hal konkret: apakah hasil selesai sesuai lingkup, bagaimana saat ada masalah, apakah mereka akan memakai lagi.

### Membaca penawaran

Dua penawaran dengan harga berbeda jarang menawarkan hal yang sama. Sebelum membandingkan angka, samakan isinya. Buat daftar baris demi baris: apakah termasuk uji, dokumentasi, pemasangan ke produksi, perbaikan cacat, dan satu kali sesi serah terima? Siapa membayar layanan pihak ketiga yang diperlukan? Berapa putaran revisi?

Perhatikan asumsi yang ditulis kecil, misalnya "data sudah bersih" atau "rancangan disediakan klien". Kalau asumsinya salah, harga akan berubah. Penawaran yang jauh lebih murah daripada yang lain bisa berarti efisiensi, bisa juga berarti lingkupnya disalahpahami. Tanyakan apa yang mereka kira akan dikerjakan, lalu dengarkan. Jangan membocorkan harga atau isi penawaran satu kandidat kepada kandidat lain.

### Uji coba berbayar

Portofolio menunjukkan hasil terbaik seseorang, bukan hasil khasnya, dan kadang menunjukkan kerja tim yang lebih besar. Berikan tugas kecil yang nyata, terbatas, dan dibayar: misalnya memperbaiki satu bug yang sudah dipahami Bayu atau membuat satu layar. Perhatikan lima hal: apakah mereka bertanya sebelum mengerjakan, apakah hasilnya sesuai kriteria, apakah ada catatan cara menjalankannya, apakah waktunya sesuai perkiraan, dan bagaimana mereka menerima koreksi. Jangan meminta uji coba gratis berupa pekerjaan yang akan kamu pakai; itu tidak adil.

## 7.5 Lingkup Kerja yang Bisa Diperiksa

**Pernyataan lingkup kerja** (statement of work, SOW) menjelaskan apa yang dikerjakan, apa yang tidak, bagaimana hasilnya diperiksa, dan kapan. Ini dokumen yang paling sering menentukan apakah hubungan berakhir baik.

Isi minimal SOW:

1. **Tujuan** dalam satu atau dua kalimat: masalah apa yang diselesaikan.
2. **Hasil serahan** (deliverable): kode, desain, dokumentasi, akun, data.
3. **Kriteria penerimaan**: kondisi yang bisa dicek ya atau tidak. TEC1 bab 6 sudah mengajarkan cara menulisnya.
4. **Di luar lingkup**: hal yang tidak termasuk, ditulis terang-terangan.
5. **Yang kamu sediakan**: akses, contoh data tiruan, keputusan, dan batas waktu kamu menjawab pertanyaan.
6. **Jadwal dan tahap**.
7. **Cara perubahan diajukan dan disetujui**.
8. **Masa perbaikan cacat** setelah penerimaan.

### Contoh ringkas

```
Tujuan        : pengguna bisa mengunduh daftar pesanan sebagai berkas lembar kerja.
Hasil         : fitur di aplikasi, uji otomatis, catatan cara menjalankan.
Diterima bila : (1) unduhan memuat semua pesanan dalam rentang tanggal terpilih;
                (2) kolom tanggal kirim kosong tetap tampil sebagai kosong;
                (3) 1.000 pesanan contoh selesai diunduh dalam 10 detik di lingkungan uji;
                (4) hanya pemilik akun yang bisa mengunduh datanya sendiri.
Di luar       : format cetak, pengiriman otomatis lewat email.
Kami sediakan : akses repositori terbatas, data tiruan, jawaban dalam 1 hari kerja.
Cacat         : perbaikan tanpa biaya selama 30 hari setelah diterima.
```

Bandingkan dengan "buatkan fitur ekspor yang bagus dan cepat". Kalimat itu tidak bisa diperiksa. Vendor bisa menyebut sudah selesai, dan kamu tidak punya dasar untuk menolak selain rasa kurang puas.

Kriteria keempat perlu perhatian. Persyaratan keamanan dan privasi harus muncul di kriteria penerimaan, bukan diasumsikan. Vendor tidak akan menambahkan perlindungan yang tidak diminta, tidak dibayar, dan tidak diperiksa.

## 7.6 Kontrak: Hal yang Melindungimu

Sekali lagi, bagian ini bukan nasihat hukum. Tujuannya agar kamu tahu pertanyaan apa yang harus diajukan, kepada siapa pun yang membantu menyusun atau memeriksa kontrak. Keabsahan klausul tertentu, pajak, dan aturan ketenagakerjaan untuk pekerja lepas bisa berubah dan berbeda menurut keadaan; cek yang terbaru.

### Daftar klausul yang perlu dipikirkan

| Klausul | Pertanyaan yang dijawab | Akibat bila diabaikan |
| --- | --- | --- |
| Kepemilikan hasil | Siapa pemilik kode, desain, dan dokumen, sejak kapan? | Kamu membayar tetapi tidak berhak penuh |
| Komponen pihak ketiga | Pustaka apa yang dipakai, dengan lisensi apa? | Kewajiban lisensi yang tidak diketahui |
| Kerahasiaan | Informasi apa yang tidak boleh disebarkan? | Rencana dan data tersebar |
| Data pribadi | Data apa yang diakses, di mana disimpan, kapan dihapus? | Pelanggaran privasi |
| Pembayaran | Kapan, atas dasar apa, apa yang boleh ditahan? | Sengketa uang |
| Perubahan lingkup | Bagaimana disetujui dan dihargai? | Tagihan tak terduga |
| Penerimaan | Berapa lama memeriksa, apa arti diam? | Dianggap diterima padahal belum diperiksa |
| Garansi cacat | Berapa lama, cacat apa? | Memperbaiki sendiri |
| Subkontrak | Bolehkah diserahkan ke orang lain? | Orang asing memegang aksesmu |
| Pemutusan | Kapan boleh berhenti, apa yang dibayar dan diserahkan? | Terjebak |
| Serah terima | Apa yang diberikan saat berakhir? | Pengetahuan hilang |
| Penyelesaian sengketa | Lewat jalur apa? | Mahal dan lama |

### Kepemilikan hasil

Jangan berasumsi bahwa "saya bayar, jadi milik saya". Aturan tentang hak cipta atas karya pesanan bisa tidak sesederhana itu. Minta klausul tertulis bahwa hak atas hasil yang dibuat khusus untukmu dialihkan kepadamu, biasanya setelah pembayaran, dan minta daftar komponen yang bukan milik vendor. Komponen yang sudah dimiliki vendor sebelumnya bisa diberi izin pakai, bukan dialihkan; pastikan izin itu cukup untuk kebutuhanmu, termasuk bila kamu kelak pindah vendor.

Kalau timmu memakai asisten AI, atau vendor memakainya, tanyakan bagaimana mereka menangani kode dan datamu, apa syarat layanan alat itu, dan apa yang boleh dimasukkan ke dalamnya. Aturan seputar hal ini masih berubah; cek yang terbaru.

### Pemutusan yang adil

Kontrak yang baik memikirkan akhir sejak awal. Contoh pengaturan yang adil bagi kedua pihak: masing-masing boleh mengakhiri dengan pemberitahuan dua minggu; kamu membayar pekerjaan yang sudah dikerjakan sesuai lingkup dan bisa diperiksa; vendor menyerahkan semua hasil, termasuk yang belum selesai, dan catatan keadaan terakhir; akses dicabut pada hari terakhir.

Keadilan penting. Kontrak yang berat sebelah membuat vendor yang bagus menolak dan vendor yang tersisa bersikap defensif.

### Pekerja lepas yang kamu kenal

Banyak pekerjaan tim kecil diberikan kepada teman atau kenalan, tanpa apa pun tertulis. Perjanjian tertulis bukan tanda tidak percaya. Satu halaman berisi lingkup, bayaran, kepemilikan, kerahasiaan, dan cara berhenti sering sudah cukup untuk pekerjaan kecil, dan melindungi pertemanan ketika ingatan kalian tentang "yang disepakati" ternyata berbeda.

## 7.7 Kendali Selama Berjalan

Setelah kontrak ditandatangani, kendali datang dari kebiasaan, bukan dari dokumen.

### Kendalikan aset sendiri

Akun yang penting harus atas nama usahamu: domain, hosting, repositori kode, akun toko aplikasi, layanan email, dan basis data. Vendor diberi akses, bukan menjadi pemilik. Ini hal yang paling murah dicegah dan paling mahal diperbaiki. Banyak usaha kecil baru tahu bahwa domainnya terdaftar atas nama pembuat situs ketika orang itu sudah tidak bisa dihubungi.

Kode harus didorong ke repositorimu secara berkala, minimal tiap akhir hari kerja atau tiap bagian selesai, bukan diserahkan sekaligus di akhir. Kode yang hanya ada di laptop vendor belum menjadi milikmu secara praktis.

### Irama pemeriksaan

Untuk pekerjaan beberapa minggu, cukup:

- **Catatan singkat dua kali seminggu**: apa yang selesai, apa berikutnya, apa yang menghambat.
- **Demo mingguan** di lingkungan uji. Lihat yang berjalan, bukan presentasi tentang yang akan berjalan.
- **Daftar keputusan**: keputusan apa yang diambil, oleh siapa, kapan.
- **Daftar risiko** dengan paling banyak lima hal, masing-masing punya pemilik.

Laporan "sudah 90%" tidak berarti apa-apa sampai ada yang bisa dicoba. Lebih berguna mengetahui kriteria mana yang sudah lulus dari daftar di SOW: misalnya dua dari empat.

### Permintaan perubahan

Perubahan bukan kegagalan; ia informasi baru. Yang berbahaya adalah perubahan yang tidak dicatat. Gunakan format pendek:

```
Perubahan : tambah filter status pada unduhan
Alasan    : tiga pengguna memintanya saat demo
Dampak    : +12 jam, +Rp1,8 juta, mundur 3 hari
Keputusan : disetujui / ditolak / ditunda
Oleh      : Raka, tanggal ...
```

Angka jam dikalikan tarif harus terlihat sebelum disetujui, bukan sesudah. Raka menunjuk satu orang saja yang boleh menyetujui perubahan. Kalau Sinta, Bayu, dan Raka masing-masing meminta sesuatu langsung kepada vendor, lingkup akan melebar tanpa disadari siapa pun.

### Memeriksa mutu tanpa mengambil alih

Kamu tidak perlu membaca semua kode untuk mengendalikan mutu. Jalankan sendiri kriteria penerimaan. Minta Bayu meninjau bagian yang menyentuh data pelanggan, pembayaran, atau hak akses. Minta uji otomatis untuk fungsi penting. Coba jalankan sistem dari nol dengan mengikuti catatan vendor; bila gagal, catatannya belum cukup.

Tanggung jawabmu tidak ikut diserahkan. Jika data pelanggan bocor lewat pekerjaan vendor, pelanggan datang kepadamu.

## 7.8 Akses, Data, dan Keamanan Vendor

Kontrol dasar sudah dibahas di bab 6. Untuk vendor, terapkan secara khusus:

1. **Akses seperlunya.** Vendor yang membuat layar tidak perlu akses basis data produksi.
2. **Akun pribadi, bukan berbagi kata sandi.** Setiap orang punya akun sendiri sehingga tindakannya bisa ditelusuri dan aksesnya bisa dicabut.
3. **Verifikasi dua langkah** untuk akun penting.
4. **Data tiruan** untuk pengembangan. Bila terpaksa memakai data nyata, batasi jumlah, hilangkan identitas, dan catat persetujuannya.
5. **Daftar akses** berisi siapa, ke apa, sejak kapan, dan sampai kapan.
6. **Pencabutan pada hari berakhir**, bukan "nanti".

### Contoh daftar akses

| Orang | Sistem | Tingkat | Mulai | Berakhir |
| --- | --- | --- | --- | --- |
| Pengembang lepas | Repositori | Baca dan ajukan perubahan | 1 Maret | 31 Maret |
| Pengembang lepas | Lingkungan uji | Penuh | 1 Maret | 31 Maret |
| Ilustrator | Folder desain | Unggah | 5 Maret | 20 Maret |

Tinjau daftar ini sebulan sekali. Akses yang tidak pernah dicabut adalah pintu yang terbuka, dan tim kecil sering lupa karena tidak ada bagian yang khusus mengurusnya.

## 7.9 Layanan Langganan dan Janji Ketersediaan

Untuk layanan jadi, kamu jarang bisa menegosiasikan kontrak. Yang bisa kamu lakukan adalah membaca syaratnya, memahami janjinya, dan menyiapkan keadaan bila janji itu tidak terpenuhi.

**Perjanjian tingkat layanan** (service level agreement, SLA) menyatakan ukuran dan target, misalnya ketersediaan bulanan, waktu tanggapan dukungan, dan akibat bila tidak tercapai.

### Apa arti persentase ketersediaan

Arti angka 99% sampai 99,9% sudah dibahas di bab 5. Untuk membaca janji vendor, cukup ubah persentasenya menjadi menit. Untuk bulan 30 hari ada 43.200 menit:

```
Waktu mati diperbolehkan = 43.200 x (1 - persentase)
Janji 99,5%  : 43.200 x 0,005  = 216 menit
Janji 99,95% : 43.200 x 0,0005 = 21,6 menit
```

Tiga hal sering terlewat. Pertama, apa yang dihitung sebagai mati: apakah lambat sekali termasuk? Kedua, apa yang dikecualikan, misalnya pemeliharaan terjadwal. Ketiga, apa imbalan bila gagal. Imbalan yang umum berupa potongan biaya langganan, yang nilainya jauh lebih kecil daripada kerugian usahamu. SLA bukan asuransi.

Bandingkan imbalan itu dengan kerugianmu sendiri. Misalnya (ilustrasi), langganan sebuah layanan Rp600 ribu per bulan dan syaratnya memberi potongan 10% bila janji meleset, yaitu Rp60 ribu. Kalau satu gangguan memaksa dua orang bekerja tiga jam untuk membalas pengguna dan merapikan data, waktunya saja sudah 6 jam x Rp150 ribu = Rp900 ribu, lima belas kali potongan itu. Periksa juga apakah potongan diberikan otomatis atau harus diajukan dengan bukti dalam tenggat tertentu. Bila harus diajukan, catat sendiri jam mulai dan selesai tiap gangguan.

Janji beberapa layanan yang semuanya wajib berjalan juga perlu dikalikan, seperti rantai ketergantungan di bab 5: dua layanan 99,9% yang gagal secara independen menghasilkan paling tinggi sekitar 99,8%. Saat menambah vendor, hitung ulang angka gabungan itu sebelum menjanjikan sesuatu kepada penggunamu, karena janjimu tidak bisa lebih kuat daripada yang menopangnya.

### Daftar ketergantungan

Untuk tiap layanan penting, catat: fungsinya, biaya, pemilik akun, apa yang terjadi bila mati, cara bekerja sementara, dan cara mengekspor data. Contoh untuk layanan email: bila mati, pengingat tertunda; sementara itu, aplikasi menampilkan daftar tagihan yang jatuh tempo supaya pengguna bisa menghubungi sendiri. Rencana seperti ini murah dibuat saat tenang.

## 7.10 Ketergantungan dan Jalan Keluar

**Keterkuncian** (lock-in) adalah keadaan ketika pindah dari satu pemasok terlalu mahal sehingga kamu tetap bertahan walau tidak puas. Keterkuncian bisa datang dari format data yang khas, fitur khusus yang dipakai di mana-mana, pengetahuan yang hanya ada pada vendor, atau sekadar kebiasaan.

Tidak semua keterkuncian buruk. Memakai layanan khusus bisa menghemat bulan kerja. Yang penting adalah memilihnya dengan sadar dan tahu harga keluarnya.

### Rencana keluar satu halaman

Tulis sebelum masuk:

1. Data apa yang ada di sana dan bagaimana mengekspornya.
2. Berapa jam untuk pindah, perkiraan kasar.
3. Pemicu pindah: kenaikan harga tertentu, gangguan berulang, perubahan syarat.
4. Alternatif yang sudah diketahui.
5. Siapa yang memimpin perpindahan.

Uji butir pertama sekali setahun. Ekspor data dan buka hasilnya. Banyak orang yakin datanya bisa diambil sampai suatu hari mencobanya dan mendapatkan berkas yang kehilangan separuh hubungan antar data.

### Mengurangi keterkuncian dengan murah

Bayu bisa membungkus panggilan ke layanan luar di satu tempat dalam kode, sehingga kalau layanan diganti, yang berubah hanya bagian itu. Ini keputusan arsitektur yang murah (bab 3). Jangan berlebihan: membangun lapisan rumit demi kemungkinan yang kecil adalah biaya juga.

### Orang kunci

Keterkuncian juga terjadi pada orang. Kalau satu pekerja lepas adalah satu-satunya yang tahu cara merilis aplikasi, kamu bergantung padanya, walaupun semua akun atas namamu. Obatnya: minta catatan langkah rilis, lalu minta orang lain di timmu menjalankannya sekali, dengan vendor menonton.

## 7.11 Ketika Hubungan Bermasalah

Masalah yang biasa: keterlambatan, hasil di bawah harapan, komunikasi putus, atau tagihan tidak terduga. Tangani bertahap.

1. **Periksa bagianmu.** Apakah akses dan keputusan yang kamu janjikan datang tepat waktu? Apakah permintaanmu berubah?
2. **Sebut fakta, bukan penilaian.** "Kriteria 2 dan 3 belum lulus, tahap dua jatuh tempo Jumat lalu" lebih berguna daripada "kerjamu tidak serius".
3. **Minta rencana tertulis** dengan tanggal pendek yang bisa diperiksa.
4. **Kecilkan lingkup** bila perlu: ambil bagian yang bernilai dan bisa selesai.
5. **Akhiri dengan tertib** bila rencana tidak dipenuhi: bayar yang sah, ambil hasil, cabut akses, tulis catatan pelajaran.

Membayar adil pada saat memutus kerja sama penting, secara etika maupun praktis. Menahan bayaran atas pekerjaan yang sudah diterima tidak bisa dibenarkan dengan kekesalan. Di sisi lain, jangan terus membayar karena takut kehilangan yang sudah dikeluarkan; uang yang sudah keluar tidak kembali dengan menambah uang lagi. Cara bernegosiasi saat ada selisih sudah dibahas di C12.

## 7.12 Penerimaan dan Serah Terima

Pekerjaan belum selesai ketika vendor berkata selesai. Selesai berarti kamu sudah memeriksanya dan bisa melanjutkan tanpa mereka.

### Memeriksa penerimaan

Jalankan kriteria di SOW satu per satu, di lingkungan uji, dengan data tiruan yang mencakup keadaan tidak rapi: kolom kosong, jumlah besar, pengguna tanpa hak akses. Catat hasil tiap kriteria sebagai lulus atau belum, dengan bukti singkat. Sampaikan yang belum lulus sekaligus dalam satu daftar, bukan dicicil selama dua minggu. Patuhi batas waktu pemeriksaan yang disepakati; vendor juga punya jadwal.

Pisahkan cacat (hasil tidak memenuhi kriteria) dari keinginan baru (kriterianya terpenuhi, tetapi kamu ingin sesuatu yang lain). Yang pertama diperbaiki tanpa tambahan biaya sesuai kesepakatan, yang kedua menjadi permintaan perubahan. Mencampurnya adalah cara tercepat merusak hubungan.

### Daftar serah terima

| Butir | Cara memeriksa |
| --- | --- |
| Kode terbaru ada di repositorimu | Bayu mengambil salinan baru dan menjalankannya |
| Catatan pemasangan dan rilis | Orang lain mengikutinya tanpa bantuan |
| Daftar layanan dan akun yang dipakai | Dicocokkan dengan daftar ketergantungan |
| Rahasia dan kunci akses | Diganti dengan yang baru setelah vendor selesai |
| Cacat yang diketahui dan pekerjaan sisa | Ditulis, bukan diingat |
| Data tiruan dan uji otomatis | Uji dijalankan dan lulus |
| Akses vendor | Dicabut, kecuali yang masih diperlukan untuk masa perbaikan |

Rahasia dan kunci jangan dikirim lewat pesan biasa. Pakai pengelola kata sandi atau mekanisme penyimpanan rahasia yang dipakai timmu.

### Catatan pelajaran

Sebulan setelah selesai, luangkan tiga puluh menit: apa yang sesuai perkiraan, apa yang meleset (biaya, waktu, jam timmu sendiri), dan apa yang akan ditulis berbeda di SOW berikutnya. Bandingkan jam yang benar-benar kamu habiskan dengan yang dihitung di TCO. Angka itu membuat perbandingan berikutnya jauh lebih jujur.

## 7.13 Studi Kasus

### Kasus 1: Akun atas nama orang lain

Pelita Jaya pernah meminta kenalan Dina membuat halaman katalog. Kenalan itu mendaftarkan domain atas namanya sendiri dan memasang halaman di akun hosting miliknya. Dua tahun kemudian, kenalan itu pindah kota dan jarang membalas pesan. Pak Hasan ingin memperbarui daftar harga menjelang musim ramai dan tidak bisa.

Tidak ada niat buruk di sini. Hanya tidak ada yang memikirkan siapa pemilik akun. Langkah yang wajar: hubungi dengan sopan, minta pemindahan kepemilikan dengan imbalan yang pantas untuk waktunya, dan simpan bukti bahwa usaha yang membayar. Kalau tidak berhasil, tanyakan kepada penyedia domain dan penasihat hukum apa jalan yang tersedia; cek yang terbaru. Pelajaran utamanya: buat akun atas nama usaha sejak hari pertama, dan catat di daftar aset siapa yang memegang aksesnya.

### Kasus 2: Harga tetap, permintaan yang bergerak

Studio Kanvas menyewa pengembang lepas membuat impor data dari lembar kerja, harga tetap Rp12 juta. SOW hanya berkata "impor pesanan dari Excel". Setelah dua minggu, Raka menyadari pengguna punya berkas dengan susunan kolom yang berbeda-beda. Pengembang berkata pemetaan kolom adalah pekerjaan tambahan. Raka merasa itu sudah termasuk.

Kedua pihak punya alasan yang masuk akal, dan itu tanda lingkupnya memang kurang jelas. Penyelesaian yang wajar: duduk bersama, pisahkan yang jelas tercakup (impor berkas dengan susunan standar) dan yang baru (pemetaan bebas), selesaikan bagian pertama sesuai harga, lalu hargai bagian kedua secara terpisah atau tunda. Untuk berikutnya, SOW harus menyebut jumlah jenis susunan yang didukung dan menyertakan contoh berkas.

### Kasus 3: Layanan AI yang berubah

Kanvas Pesanan menambah fitur ringkasan pesanan memakai layanan AI dari penyedia luar. Beberapa bulan kemudian, penyedia mengumumkan model lama akan dihentikan dan harga berubah. Bayu harus menyesuaikan, dan ringkasan yang dihasilkan model baru gayanya berbeda.

Tim yang siap sudah punya: catatan versi yang dipakai, kumpulan contoh pesanan beserta ringkasan yang dianggap benar untuk menguji ulang, satu tempat di kode yang memanggil layanan, batas biaya bulanan, dan perilaku cadangan bila layanan mati (tampilkan daftar mentah). Tanpa contoh uji, "apakah hasil baru masih baik?" hanya bisa dijawab dengan perasaan.

Perhatikan juga data. Ringkasan pesanan bisa memuat nama dan nomor telepon pelanggan. Periksa syarat penyedia tentang penyimpanan dan pemakaian data, kirim hanya yang diperlukan, dan beri tahu pengguna bahwa datanya diproses pihak luar.

## 7.14 Kesalahan Umum

- **Memilih dari harga terendah saja.** Harga murah dengan banyak pengerjaan ulang sering lebih mahal.
- **Menyerahkan masalah yang belum dipahami.** Vendor tidak bisa memperbaiki kebutuhan yang kamu sendiri belum jelaskan.
- **Lingkup berisi kata sifat.** "Cepat", "mudah", dan "bagus" tidak bisa diperiksa.
- **Akun atas nama vendor.** Murah dicegah, mahal diperbaiki.
- **Memberi akses penuh karena malas mengatur.** Lima menit mengatur hak akses lebih murah daripada satu insiden.
- **Membayar penuh di muka** untuk pekerjaan panjang dengan vendor yang belum dikenal.
- **Banyak orang memberi perintah** kepada vendor.
- **Menunggu demo sampai akhir.** Kejutan di akhir adalah kejutan yang paling mahal.
- **Tidak menghitung waktumu sendiri.** Vendor tetap membutuhkan arahan dan pemeriksaan.
- **Tidak punya rencana keluar** dan baru memikirkannya saat harga naik.
- **Menganggap kontrak menghapus tanggung jawab** terhadap pelanggan dan datanya.

## Rangkuman

Menyerahkan pekerjaan ke pihak luar adalah keputusan bisnis, bukan sekadar pembelian. Mulai dengan bertanya apakah itu inti produk, umum atau khas, dalam kapasitas tim atau tidak, dan apa akibatnya bila pihak luar berhenti. Pilih model bayar yang sesuai dengan kejelasan lingkup: harga tetap membeli kepastian dengan premi, waktu dan bahan menyimpan risiko padamu, pembayaran bertahap mengikat uang pada hasil.

Bandingkan biaya total, termasuk waktu tim dan perawatan, lalu uji asumsi yang bisa membalik hasil. Pilih vendor dengan kriteria yang ditetapkan lebih dulu dan uji coba berbayar. Tulis lingkup yang bisa diperiksa, termasuk yang di luar lingkup dan syarat keamanan. Pastikan kontrak menjawab soal kepemilikan, data, perubahan, pemutusan, dan serah terima, dengan bantuan profesional untuk hal yang berarti.

Selama berjalan, pegang aset sendiri, minta kode masuk berkala, lihat demo, catat perubahan, dan batasi akses. Untuk layanan langganan, pahami arti angka ketersediaan dan siapkan cara bekerja saat layanan mati. Rencanakan jalan keluar sebelum membutuhkannya.

## Glosarium

- **Biaya total kepemilikan (TCO)**: semua biaya selama sesuatu dipakai, termasuk waktu tim dan biaya pindah.
- **Harga tetap**: jumlah pasti untuk lingkup pasti.
- **Waktu dan bahan**: pembayaran menurut waktu yang dipakai.
- **Retainer**: biaya berkala untuk ketersediaan sejumlah tenaga.
- **Milestone**: tahap dengan hasil yang bisa diperiksa dan memicu pembayaran.
- **SOW**: pernyataan lingkup kerja.
- **Kriteria penerimaan**: kondisi yang harus dipenuhi agar hasil diterima.
- **SLA**: janji tingkat layanan beserta akibat bila tidak tercapai.
- **Ketersediaan**: bagian waktu layanan bisa dipakai.
- **Keterkuncian (lock-in)**: biaya pindah yang membuat sulit meninggalkan pemasok.
- **Permintaan perubahan**: catatan perubahan lingkup, dampak, dan keputusannya.
- **Subkontrak**: penyerahan sebagian pekerjaan kepada pihak ketiga oleh vendor.
- **Serah terima**: penyerahan hasil, akses, dan pengetahuan saat kerja sama selesai.

## Soal Latihan

### A. Konsep

1. Sebutkan empat pertanyaan penyaring sebelum menyerahkan pekerjaan, dan jelaskan mengapa "kami tidak suka mengerjakannya" bukan alasan yang cukup.
2. Apa yang dibeli dengan premi pada kontrak harga tetap, dan kapan premi itu layak dibayar?
3. Mengapa akun domain, repositori, dan hosting harus atas nama usahamu, bukan vendor?
4. Mengapa SLA dengan potongan biaya bukan perlindungan yang memadai atas kerugian usaha?
5. Jelaskan perbedaan keterkuncian yang dipilih sadar dan keterkuncian yang terjadi tanpa disadari, dengan satu contoh masing-masing.

### B. Hitungan dan Penerapan

6. Sebuah fitur bisa dibuat sendiri (60 jam, perawatan 3 jam per bulan) atau dibeli sebagai layanan (langganan Rp350 ribu per bulan, integrasi 16 jam, pengelolaan 1 jam per bulan). Tarif waktu tim Rp150 ribu per jam. Hitung biaya total dua tahun untuk keduanya, dan berapa langganan bulanan yang membuat keduanya impas.
7. Dua kandidat dinilai dengan bobot: mutu uji coba 40, komunikasi 25, pengalaman 20, harga 15. Kandidat P mendapat 4, 3, 4, 2; kandidat Q mendapat 3, 4, 3, 5. Hitung skor keduanya. Lalu tentukan apakah pemenang berubah bila skor mutu uji coba Q turun satu.
8. Layanan menjanjikan ketersediaan bulanan 99,5%. Dalam bulan 30 hari terjadi tiga gangguan: 45, 90, dan 100 menit. Apakah janji terpenuhi? Berapa persen ketersediaannya? Kanvas Pesanan juga bergantung pada layanan kedua dengan janji 99,9%; bila keduanya wajib dan gagal independen, berapa perkiraan ketersediaan gabungan berdasarkan angka janji?
9. Vendor menawarkan harga tetap Rp14 juta atau waktu dan bahan Rp120 ribu per jam. Kemungkinan: 90 jam (40%), 120 jam (40%), 160 jam (20%). Hitung biaya rata-rata tertimbang dan biaya terburuk. Pilihanmu bila kas hanya Rp17 juta, dan mengapa?
10. Pekerjaan Rp24 juta dibayar 25% di awal, 35% setelah fungsi utama, 25% setelah semua kriteria lulus, dan 15% dua minggu setelah rilis. Hitung nilai tiap tahap. Kerja sama berakhir setelah tahap dua diterima, dan vendor sudah mengerjakan separuh isi tahap tiga sesuai kriteria. Berapa yang sudah dibayar, berapa usulan bayaran proporsional untuk tahap tiga, dan syarat apa yang harus kamu minta sebelum membayarnya?

### C. Kasus

11. Kamu mengambil alih pengelolaan sebuah aplikasi. Semua kode ada di laptop seorang pengembang lepas, hosting atas nama dia, dan tidak ada kontrak. Dia masih ramah tetapi mulai sibuk. Susun rencana empat minggu untuk mengamankan keadaan tanpa merusak hubungan.
12. Vendor agensi mengusulkan memindahkan seluruh pencatatan pesanan Kanvas Pesanan ke platform milik mereka, dengan harga bulanan menarik dan tim pengembang mereka. Ekspor data hanya berupa laporan PDF, dan kontrak minimal tiga tahun. Evaluasi usul ini dan tulis syarat yang akan kamu ajukan atau alasan menolaknya.

## Tugas Lapangan: Peta Ketergantungan dan Jalan Keluar

Kerjakan untuk usaha software atau pabrik lilin, pilih salah satu.

1. Daftar semua pihak luar yang diandalkan, minimal delapan bila ada. Catat fungsi, biaya (cek tagihan terbaru, jangan mengira-ira), pemilik akun, dan kontak.
2. Tandai tiga yang paling berbahaya bila hilang. Jelaskan alasannya.
3. Untuk satu dari tiga itu, tulis rencana keluar satu halaman dan lakukan uji ekspor data sungguhan. Buka hasilnya, catat apa yang hilang.
4. Periksa apakah akun-akun penting atas nama usaha dan sudah memakai verifikasi dua langkah. Perbaiki yang bisa diperbaiki hari itu. Jika perlu persetujuan pemilik usaha, minta dulu.
5. Bila sedang atau akan memakai pekerja lepas, tulis SOW satu halaman dengan minimal empat kriteria penerimaan yang bisa dicek ya atau tidak.
6. Bicarakan hasilnya dengan satu orang yang juga terdampak, lalu tulis tiga tindakan dengan penanggung jawab dan tanggal.

Waktu yang wajar: empat sampai lima jam. Jangan memasukkan kata sandi atau data pribadi pelanggan ke dalam dokumen tugas.

## Bacaan Lanjutan

- Frederick P. Brooks, *The Mythical Man-Month*. Tentang mengapa menambah orang dan memecah pekerjaan tidak sesederhana yang terlihat.
- Gerald M. Weinberg, *The Secrets of Consulting*. Berguna untuk memahami cara berpikir pihak luar yang kamu sewa.
- Roger Fisher, William Ury, dan Bruce Patton, *Getting to Yes*. Dasar untuk membicarakan lingkup dan selisih tanpa merusak hubungan.
- Steve McConnell, *Software Estimation: Demystifying the Black Art*. Bekal menilai perkiraan vendor.
