# Bab 9. Digital Marketing dan Metrik

> C06 Marketing Management. Bab ini memakai gagasan dari bab 5 (harga), bab 6 (saluran), bab 7 (komunikasi), dan bab 8 (sales B2B), lalu memberi alat untuk mengukur hasilnya. Semua angka pada contoh adalah angka ilustrasi terpisah, bukan data baku Januari 2027 dan bukan harga pasar. Harga iklan, fitur platform, dan aturan pelacakan berubah cepat, jadi cek yang terbaru sebelum dipakai.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menyusun funnel untuk produk fisik dan jasa teknologi, lengkap dengan definisi tiap tahap.
2. Menghitung CTR, conversion rate, CPM, CPC, CPA, ROAS, dan ROAS impas.
3. Menghitung CAC dengan beberapa definisi dan memilih definisi yang tepat untuk suatu keputusan.
4. Membaca retensi lewat tabel cohort dan membedakan churn pelanggan dari churn pendapatan.
5. Menghitung LTV berbasis margin kontribusi, payback period, dan menguji kepekaannya.
6. Membandingkan beberapa model atribusi serta menjelaskan mengapa atribusi bukan bukti sebab-akibat.
7. Merancang dashboard kecil yang benar-benar dipakai untuk memutuskan sesuatu.

## Cara Belajar Bab Ini

Sediakan spreadsheet. Ketik ulang setiap tabel contoh, lalu ubah satu asumsi dan lihat apa yang berubah. Perkiraan waktu satu sampai dua minggu. Latar Sistem Informasi membuatmu cepat memahami pelacakan dan data. Godaannya adalah membangun sistem pengukuran yang rumit sebelum ada keputusan yang membutuhkannya. Mulai dari keputusan, baru ke data, persis seperti pada riset pelanggan di bab 2.

## 9.1 Apa yang Berbeda dari Pemasaran Digital

**Digital marketing** adalah kegiatan pemasaran yang berlangsung lewat kanal digital: mesin pencari, media sosial, marketplace, email, aplikasi pesan, situs sendiri, dan platform konten. Prinsip dasarnya sama dengan bab-bab sebelumnya. Kamu tetap harus tahu siapa pelanggannya, pekerjaan apa yang ingin mereka selesaikan, posisi apa yang kamu ambil, dan harga apa yang masuk akal.

Yang berbeda ada tiga. Pertama, banyak perilaku meninggalkan jejak, sehingga bisa dihitung. Kedua, percobaan relatif murah dan cepat. Ketiga, sebagian besar tempat kamu hadir adalah milik pihak lain, yang bisa mengubah aturan, biaya, dan jangkauan kapan saja.

### Owned, paid, dan earned

| Jenis | Contoh | Kekuatan | Kelemahan |
|---|---|---|---|
| **Owned media** (milik sendiri) | Situs, daftar kontak pelanggan, buletin | Kamu yang mengendalikan | Audiens harus dibangun pelan-pelan |
| **Paid media** (berbayar) | Iklan pencarian, iklan media sosial, iklan marketplace | Cepat dan bisa diatur anggarannya | Berhenti membayar, berhenti tayang |
| **Earned media** (diperoleh) | Ulasan, rekomendasi, liputan, dibagikan ulang | Paling dipercaya | Tidak bisa diperintah |

Akun media sosial berada di tengah. Isinya kamu yang buat, tetapi jangkauannya diatur platform. Karena itu, daftar kontak pelanggan yang diperoleh dengan izin adalah aset yang jauh lebih tahan lama daripada jumlah pengikut.

### Metrik pajangan dan metrik keputusan

**Metrik** adalah angka yang didefinisikan dengan jelas dan diukur berulang. Tidak semua angka berguna.

- **Vanity metric** (metrik pajangan) adalah angka yang menyenangkan dilihat tetapi tidak mengubah tindakan: jumlah pengikut, total tayangan sejak awal, jumlah unduhan tanpa tahu berapa yang dipakai.
- **Actionable metric** (metrik keputusan) adalah angka yang, kalau naik atau turun, membuatmu melakukan sesuatu yang berbeda: persentase chat yang menjadi pesanan, persentase pelanggan yang membeli lagi dalam 60 hari, biaya mendapatkan satu pelanggan baru.

Uji sederhananya: sebelum melihat angka, tulis "kalau angkanya di bawah X, saya akan melakukan Y". Kalau kamu tidak bisa melengkapi kalimat itu, angka tersebut belum layak masuk laporan rutin.

## 9.2 Funnel: Memetakan Perjalanan Pelanggan

**Funnel** (corong) adalah urutan tahap yang dilalui orang, dari mengenal sampai membeli dan kembali lagi, dengan jumlah yang biasanya menyusut di tiap tahap. Funnel berguna karena memecah pertanyaan besar "mengapa penjualan kecil?" menjadi beberapa pertanyaan yang lebih bisa dijawab.

### Tahap yang umum

1. **Jangkauan** (awareness): orang melihat atau mendengar tentang kamu.
2. **Minat** (consideration): orang mengunjungi, membaca, atau bertanya.
3. **Konversi** (conversion): orang membayar.
4. **Aktivasi**: pembeli benar-benar merasakan manfaat pertama. Ini sangat penting untuk software.
5. **Retensi**: pembeli membeli lagi atau terus memakai.
6. **Rujukan** (referral): pembeli mengajak orang lain.

Nama tahap boleh disesuaikan. Yang tidak boleh kabur adalah definisinya.

### Contoh funnel toko daring lilin

Pelita Jaya menjalankan toko daring kecil. Dina mencatat satu bulan (angka ilustrasi terpisah). Iklan yang dipakai berbiaya Rp 900.000.

| Tahap | Definisi | Jumlah | Konversi dari tahap sebelumnya |
|---|---|---|---|
| Tayangan | Iklan ditampilkan | 20.000 | |
| Kunjungan | Klik ke halaman toko | 600 | 3% |
| Chat | Orang mengirim pertanyaan | 90 | 15% |
| Pesanan | Pesanan yang sudah dibayar | 27 | 30% |
| Pesan ulang | Membeli lagi dalam 60 hari | 9 | 33% |

```
CTR (klik / tayangan)          = 600 / 20.000 = 3%
Chat per kunjungan             = 90 / 600     = 15%
Pesanan per chat               = 27 / 90      = 30%
Pesanan per kunjungan          = 27 / 600     = 4,5%
```

**CTR** (click-through rate) adalah bagian tayangan yang diklik. **Conversion rate** (tingkat konversi) adalah bagian orang di satu tahap yang lanjut ke tahap berikutnya. Selalu sebutkan pembaginya. "Konversi kita 30%" dan "konversi kita 4,5%" di tabel yang sama sama-sama benar, dengan arti yang sangat berbeda.

### Mencari kebocoran

Pertanyaan pertama bukan "tahap mana yang persentasenya paling kecil", karena tiap tahap wajar punya angka berbeda. Tanyakan tiga hal:

- Tahap mana yang turun dibanding bulan-bulan sebelumnya?
- Tahap mana yang paling mungkin diperbaiki dengan usaha kecil?
- Kalau tahap itu membaik, berapa tambahan pesanan yang dihasilkan?

Misalkan Dina menimbang dua perbaikan. Pertama, memperbaiki foto sehingga chat per kunjungan naik dari 15% menjadi 18%. Kedua, menambah anggaran iklan sehingga kunjungan naik 10%.

```
Perbaikan foto : 600 x 18% x 30% = 32,4 pesanan  (naik 5,4)
Tambah iklan   : 660 x 15% x 30% = 29,7 pesanan  (naik 2,7)
```

Perbaikan foto memberi tambahan dua kali lipat, dan biayanya sekali saja. Tentu angka 18% masih dugaan. Funnel memberi tahu di mana harus mencoba, bukan menjamin hasilnya.

### Funnel bukan garis lurus

Orang nyata melompat-lompat. Ada yang melihat iklan, lupa, mencari nama tokomu dua minggu kemudian, lalu bertanya pada teman. Ada pembeli lama yang langsung memesan tanpa melihat konten apa pun. Funnel adalah penyederhanaan yang berguna untuk menghitung, bukan gambaran lengkap isi kepala pembeli.

Untuk pembelian B2B, funnel berubah menjadi pipeline yang sudah dibahas di bab 8: prospek, kualifikasi, pertemuan, proposal, negosiasi, menang atau kalah. Prinsip hitungnya sama.

### Contoh funnel untuk layanan software

Studio Kanvas menawarkan uji coba aplikasi pencatatan pesanan. Dalam sebulan (angka ilustrasi terpisah), 400 orang membuka halaman penawaran, 40 mendaftar uji coba, 18 memasukkan minimal sepuluh pesanan ke dalam aplikasi, dan 6 membayar.

```
Daftar per kunjungan     = 40 / 400 = 10%
Aktivasi per pendaftar   = 18 / 40  = 45%
Bayar per teraktivasi    = 6 / 18   = sekitar 33%
Bayar per kunjungan      = 6 / 400  = 1,5%
```

Lebih dari separuh pendaftar tidak pernah sampai merasakan manfaat. Menambah pengunjung berarti menambah orang yang tersangkut di tempat yang sama. Yang lebih masuk akal adalah menghubungi beberapa pendaftar yang berhenti, menanyakan di langkah mana mereka menyerah, lalu menyederhanakan langkah itu, misalnya dengan membantu memasukkan data pertama. Perhatikan bahwa definisi aktivasi, yaitu sepuluh pesanan, adalah pilihan tim. Uji apakah orang yang mencapainya memang lebih sering membayar. Kalau tidak, cari tanda manfaat yang lain.

## 9.3 Mendefinisikan dan Mencatat Peristiwa

Metrik hanya sebaik pencatatannya. **Event** (peristiwa) adalah kejadian yang kamu catat, misalnya "halaman harga dibuka", "formulir dikirim", atau "laporan pertama berhasil dibuat".

### Tracking plan

**Tracking plan** adalah daftar peristiwa yang dicatat beserta definisinya. Cukup satu lembar.

| Peristiwa | Definisi persis | Dicatat di | Penanggung jawab |
|---|---|---|---|
| chat_masuk | Orang baru mengirim pesan pertama, bukan pelanggan lama | Lembar harian | Admin |
| pesanan_dibayar | Uang atau DP sudah diterima | Buku pesanan | Admin |
| pesanan_batal | Sudah bayar lalu dikembalikan | Buku pesanan | Admin |
| pesan_ulang | Pelanggan yang sama membayar pesanan kedua atau berikutnya | Lembar bulanan | Dina |

Definisi seperti "uang sudah diterima" menghindari perdebatan di akhir bulan. Tanpa definisi, dua orang bisa melaporkan jumlah pesanan yang berbeda untuk bulan yang sama, dan keduanya merasa benar.

### Cara sederhana menandai sumber

- **Parameter UTM**: tambahan teks di ujung tautan yang memberi tahu alat analitik dari kampanye mana kunjungan berasal, misalnya sumber, media, dan nama kampanye.
- **Kode atau sapaan unik**: "sebut kode KARTINI" atau pesan WhatsApp yang sudah terisi kalimat tertentu per kanal.
- **Pertanyaan langsung**: "Tahu kami dari mana?" saat pesanan pertama. Jawaban manusia tidak sempurna, tetapi sering menangkap rekomendasi mulut ke mulut yang tidak terlacak alat apa pun.

### Privasi dan batas pelacakan

Pelacakan digital tidak pernah lengkap. Orang berganti perangkat, memblokir pelacak, atau menolak izin. Sistem operasi dan browser makin membatasi pelacakan lintas aplikasi. Karena itu angka di dashboard platform, di alat analitik, dan di buku pesananmu hampir pasti tidak sama. Jadikan buku pesanan dan uang yang masuk sebagai kebenaran akhir.

Data pelanggan adalah titipan. Catat seperlunya, minta izin, batasi siapa yang bisa membuka, dan jangan menyebarkan daftar kontak. Aturan perlindungan data pribadi di Indonesia perlu dicek versi terbarunya. C11 bab 9 membahas topik ini lebih dalam.

## 9.4 Metrik Biaya Iklan

Empat singkatan ini muncul di hampir semua laporan iklan.

| Singkatan | Kepanjangan | Rumus |
|---|---|---|
| **CPM** | cost per mille (per seribu tayangan) | biaya / tayangan x 1.000 |
| **CPC** | cost per click | biaya / klik |
| **CPA** | cost per action atau acquisition | biaya / jumlah tindakan yang dituju |
| **ROAS** | return on ad spend | pendapatan dari iklan / biaya iklan |

Untuk toko daring tadi, dengan rata-rata nilai pesanan Rp 150.000 dan anggapan sementara bahwa seluruh 27 pesanan berasal dari iklan:

```
CPM  = 900.000 / 20.000 x 1.000      = Rp 45.000
CPC  = 900.000 / 600                 = Rp 1.500
CPA  = 900.000 / 27 pesanan          = sekitar Rp 33.333
ROAS = (27 x 150.000) / 900.000      = 4.050.000 / 900.000 = 4,5
```

### ROAS bukan laba

ROAS 4,5 terdengar hebat: tiap Rp 1 iklan menghasilkan Rp 4,5 penjualan. Tetapi penjualan bukan laba. Kamu masih harus membayar bahan, kemasan, ongkos, dan komisi platform. Misalkan biaya variabel per pesanan Rp 100.000, sehingga **margin kontribusi** (contribution margin, harga dikurangi biaya yang ikut naik-turun dengan jumlah pesanan) adalah Rp 50.000, atau sepertiga dari harga.

```
Margin kontribusi 27 pesanan  = 27 x 50.000          = Rp 1.350.000
Dikurangi iklan                                      = Rp   900.000
Sisa                                                 = Rp   450.000

ROAS impas = 1 / rasio margin kontribusi = 1 / (1/3) = 3
```

**ROAS impas** adalah ROAS saat margin kontribusi tepat menutup biaya iklan. Di bawah 3, tiap tambahan iklan pada usaha ini merugikan untuk pembelian pertama, walaupun ROAS 2,8 mungkin terlihat lumayan di layar. Usaha dengan rasio margin 60% punya ROAS impas sekitar 1,67. Jadi tidak ada angka ROAS "bagus" yang berlaku untuk semua orang.

Dua peringatan lagi. Pendapatan yang diklaim platform sering mencakup pembeli yang tetap akan membeli tanpa iklan. Dan pesanan yang dibatalkan atau diretur harus dikeluarkan dari hitungan.

## 9.5 CAC: Biaya Mendapatkan Pelanggan

**CAC** (customer acquisition cost) adalah biaya untuk mendapatkan satu pelanggan **baru**.

```
CAC = biaya akuisisi pada satu periode / jumlah pelanggan baru pada periode itu
```

Rumusnya mudah. Yang sulit adalah menentukan isi pembilang dan penyebut.

### Pelanggan baru, bukan pesanan

Dari 27 pesanan tadi, misalkan hanya 15 yang berasal dari orang yang belum pernah membeli. Sisanya pelanggan lama.

```
CAC hanya iklan   = 900.000 / 15                        = Rp 60.000
Biaya konten      = 12 jam x Rp 25.000                  = Rp 300.000
Foto produk       =                                       Rp 150.000
CAC lengkap       = (900.000 + 300.000 + 150.000) / 15  = Rp 90.000
```

CPA per pesanan Rp 33.333, tetapi CAC lengkap Rp 90.000. Selisihnya hampir tiga kali lipat, dan keputusan yang diambil bisa berbeda.

### Beberapa definisi CAC

| Definisi | Isi | Cocok untuk |
|---|---|---|
| **Paid CAC** | Hanya biaya iklan, dibagi pelanggan baru dari iklan | Mengatur kampanye |
| **Blended CAC** | Semua biaya akuisisi dibagi semua pelanggan baru, termasuk yang datang sendiri | Gambaran kesehatan usaha |
| **Fully loaded CAC** | Termasuk waktu orang, alat, contoh gratis, komisi | Keputusan investasi dan merekrut |

Blended CAC bisa terlihat murah karena banyak pelanggan datang dari rekomendasi. Kalau kamu lalu menyimpulkan bahwa iklan juga semurah itu, anggaran akan membengkak tanpa hasil sebanding. Tulis definisi yang dipakai di sebelah setiap angka.

### CAC rata-rata dan CAC tambahan

Misalkan Dina menaikkan iklan dari Rp 900.000 menjadi Rp 1.800.000, dan pelanggan baru naik dari 15 menjadi 22.

```
CAC rata-rata sesudahnya = 1.800.000 / 22           = sekitar Rp 81.818
CAC tambahan (marginal)  = 900.000 / (22 - 15)      = sekitar Rp 128.571
```

**Marginal CAC** adalah biaya untuk pelanggan tambahan dari anggaran tambahan. Angka ini biasanya naik ketika anggaran naik, karena orang yang paling mudah diyakinkan sudah terjangkau lebih dulu. Keputusan menambah anggaran harus melihat angka marginal, bukan rata-rata. Hitungan ini juga mengandaikan kondisi lain tidak berubah. Musim ramai bisa membuat angka tampak lebih baik daripada sebenarnya.

### CAC untuk penjualan B2B

Untuk Studio Kanvas, biaya terbesar sering bukan iklan, melainkan jam orang: mencari prospek, pertemuan, demo, dan menulis proposal. Misalkan dalam satu kuartal tim memakai 120 jam untuk penjualan dengan nilai Rp 75.000 per jam, ditambah Rp 3.000.000 untuk acara dan alat, lalu mendapat 4 klien.

```
CAC = (120 x 75.000 + 3.000.000) / 4 = 12.000.000 / 4 = Rp 3.000.000
```

Waktu untuk proposal yang kalah tetap masuk hitungan. Kalau tidak, CAC tampak murah padahal tim sibuk mengejar prospek yang tidak pernah membeli.

### Memecah CAC dan margin per sumber

Satu angka gabungan bisa menyembunyikan kanal yang rugi. Misalkan Dina memecah pelanggan baru bulan itu menurut sumber (angka ilustrasi terpisah, di luar contoh sebelumnya).

| Sumber | Biaya (Rp) | Pelanggan baru | CAC (Rp) | Margin 6 bulan per pelanggan (Rp) |
|---|---|---|---|---|
| Iklan video | 600.000 | 6 | 100.000 | 80.000 |
| Iklan pencarian | 300.000 | 6 | 50.000 | 150.000 |
| Rekomendasi (hadiah kecil) | 100.000 | 5 | 20.000 | 180.000 |
| Gabungan | 1.000.000 | 17 | sekitar 58.824 | |

CAC gabungan terlihat aman, tetapi iklan video mengeluarkan Rp 100.000 untuk pelanggan yang hanya memberi margin Rp 80.000 dalam enam bulan. Rekomendasi sangat murah, namun jumlahnya terbatas dan tidak bisa dinaikkan hanya dengan menambah uang. Pemecahan yang sama berguna untuk segmen, produk, dan bulan akuisisi. Hati-hati, jumlah lima atau enam pelanggan per baris sangat kecil. Kumpulkan beberapa bulan sebelum mematikan sebuah kanal.

## 9.6 Retensi dan Churn

**Retensi** adalah bagian pelanggan yang tetap membeli atau tetap berlangganan setelah jangka waktu tertentu. **Churn** adalah kebalikannya, bagian yang berhenti. Akuisisi mengisi ember, churn adalah lubangnya.

### Tabel cohort

**Cohort** adalah kelompok pelanggan yang punya titik awal sama, misalnya semua yang pertama kali membeli pada bulan Januari. Dengan memisahkan per cohort, kamu tidak mencampur pelanggan lama yang setia dengan pelanggan baru yang belum teruji.

| Cohort pertama beli | Jumlah | Bulan 1 | Bulan 2 | Bulan 3 | Bulan 4 |
|---|---|---|---|---|---|
| Januari | 40 | 100% | 45% | 35% | 30% |
| Februari | 50 | 100% | 40% | 30% | |
| Maret | 60 | 100% | 33% | | |

"Bulan 2: 45%" berarti 18 dari 40 pelanggan cohort Januari membeli lagi pada bulan kedua mereka. Membaca ke samping menunjukkan bagaimana satu kelompok memudar. Membaca ke bawah menunjukkan apakah kelompok baru lebih baik atau lebih buruk. Di tabel ini retensi bulan kedua turun dari 45% ke 40% lalu 33%, sementara jumlah pelanggan baru naik. Kemungkinannya: iklan yang lebih luas menarik orang yang kurang cocok, atau mutu layanan menurun karena pesanan menumpuk. Total penjualan bisa terus naik sementara masalah ini tersembunyi.

### Menentukan "aktif" sesuai ritme beli

Pelanggan lilin grosir mungkin membeli tiap dua minggu. Pembeli lilin hias untuk acara mungkin baru membeli lagi setahun kemudian, atau tidak sama sekali. Kalau kamu memakai ukuran "membeli dalam 30 hari" untuk yang kedua, semuanya tampak hilang. Pilih jendela waktu dari jarak pesanan yang wajar, seperti analisis jarak pesan di bab 2. Waspadai juga musim. Penurunan setelah musim ibadah tertentu belum tentu churn.

### Churn pelanggan dan churn pendapatan

Untuk layanan berlangganan, hitung keduanya. Misalkan Studio Kanvas memulai bulan dengan pendapatan berulang bulanan (**MRR**, monthly recurring revenue) Rp 10.000.000. Selama bulan itu, pelanggan yang berhenti membawa pergi Rp 800.000, pelanggan yang turun paket mengurangi Rp 200.000, dan pelanggan lama yang naik paket menambah Rp 500.000. Pendapatan dari pelanggan baru tidak dihitung.

```
GRR (gross revenue retention) = (10.000.000 - 800.000 - 200.000) / 10.000.000 = 90%
NRR (net revenue retention)   = (10.000.000 - 1.000.000 + 500.000) / 10.000.000 = 95%
```

**GRR** menunjukkan seberapa baik kamu menjaga pendapatan lama. **NRR** ikut memasukkan perluasan. NRR di atas 100% berarti pelanggan lama secara keseluruhan membayar lebih banyak daripada sebelumnya, meskipun ada yang pergi.

### Memperbaiki retensi

Retensi jarang diperbaiki dengan pesan promosi saja. Cari penyebabnya lebih dulu.

- Tanya pelanggan yang berhenti, seperti pada wawancara di bab 2. Fokus pada kejadian, bukan pendapat.
- Periksa pengalaman pertama. Pembeli yang pesanan pertamanya terlambat cenderung tidak kembali.
- Untuk software, ukur aktivasi: apakah pengguna sudah mencapai manfaat pertama? Misalnya laporan pertama berhasil terkirim dalam tujuh hari.
- Buat alasan wajar untuk kembali: jadwal pesan rutin, pengingat sebelum stok habis, atau tinjauan bulanan bersama klien.

## 9.7 LTV: Nilai Pelanggan Sepanjang Hubungan

**LTV** (lifetime value, sering juga CLV) adalah perkiraan total margin yang dihasilkan seorang pelanggan selama hubungannya denganmu. Perhatikan kata **margin**. LTV yang dihitung dari penjualan kotor akan membuatmu membayar terlalu mahal untuk mendapat pelanggan.

### Cara 1: dari tabel cohort

Ambil cohort toko daring. Misalkan margin kontribusi Rp 50.000 per pelanggan per bulan aktif, dan retensi enam bulan adalah 100%, 45%, 35%, 30%, 28%, dan 26%.

```
Jumlah bulan aktif yang diharapkan = 1,00 + 0,45 + 0,35 + 0,30 + 0,28 + 0,26 = 2,64
LTV 6 bulan                        = 2,64 x 50.000 = Rp 132.000
```

Cara ini memakai perilaku yang sudah diamati dan hanya berklaim untuk enam bulan. Untuk usaha muda, ini lebih jujur daripada memproyeksikan lima tahun.

### Cara 2: rumus churn tetap

Untuk langganan dengan churn yang relatif stabil:

```
Lama rata-rata (bulan) = 1 / churn bulanan
LTV                    = margin kontribusi per bulan / churn bulanan
```

Misalkan paket Studio Kanvas Rp 300.000 per bulan, dengan biaya variabel Rp 90.000 (server, pemakaian model AI, biaya pembayaran, dan dukungan; harga layanan AI berubah cepat, cek yang terbaru). Margin kontribusinya Rp 210.000.

```
Churn 5% per bulan : lama 20 bulan,   LTV = 210.000 / 0,05 = Rp 4.200.000
Churn 8% per bulan : lama 12,5 bulan, LTV = 210.000 / 0,08 = Rp 2.625.000
```

Selisih churn tiga poin persentase mengubah LTV sebesar Rp 1.575.000. Kalau data kamu baru tiga bulan, churn belum diketahui dengan baik. Hitung beberapa skenario.

### Nilai uang dan waktu

Rp 210.000 yang diterima dua tahun lagi tidak senilai dengan Rp 210.000 hari ini. Pendekatan sederhana adalah menambahkan tingkat diskonto bulanan pada pembagi. Dengan churn 5% dan diskonto 1,5% per bulan (ilustrasi):

```
LTV terdiskonto = 210.000 / (0,05 + 0,015) = sekitar Rp 3.230.769
```

Ini pendekatan, bukan hitungan presisi. Konsep nilai waktu uang dibahas lebih lengkap di C03.

### LTV untuk pelanggan bisnis lilin

Toko grosir yang membeli rutin bisa bernilai besar. Di bab 1 ada contoh pelanggan dengan kontribusi Rp 24.000.000 per tahun (ilustrasi). Kalau kamu memperkirakan ia bertahan tiga tahun, jangan langsung menulis Rp 72.000.000 sebagai kepastian. Perhitungkan kemungkinan pindah, diskon yang diminta seiring waktu, piutang yang macet, dan biaya melayani: pengiriman, kunjungan, dan penggantian barang rusak.

### Jebakan LTV

- Memakai pendapatan, bukan margin kontribusi.
- Mengandaikan churn sangat rendah padahal belum ada data panjang.
- Memakai rata-rata semua pelanggan, padahal segmennya sangat berbeda.
- Lupa biaya melayani yang besar pada pelanggan tertentu.
- Memperlakukan LTV sebagai uang yang sudah ada di rekening.

## 9.8 Menggabungkan LTV, CAC, dan Payback

### Rasio LTV terhadap CAC

```
Toko daring, CAC iklan      : 132.000 / 60.000 = 2,2
Toko daring, CAC lengkap    : 132.000 / 90.000 = sekitar 1,47
Studio Kanvas, churn 5%     : 4.200.000 / 1.500.000 = 2,8
Studio Kanvas, churn 8%     : 2.625.000 / 1.500.000 = 1,75
```

Untuk dua baris terakhir, CAC diasumsikan Rp 1.500.000. Kamu mungkin pernah mendengar patokan "LTV harus tiga kali CAC". Anggap itu kebiasaan praktis di dunia langganan, bukan hukum. Rasio 2 dengan uang kembali dalam dua bulan bisa lebih sehat daripada rasio 5 dengan uang kembali dalam tiga tahun.

### Payback period

**CAC payback period** adalah lama yang dibutuhkan margin kontribusi seorang pelanggan untuk menutup CAC.

```
Studio Kanvas : 1.500.000 / 210.000 = sekitar 7,1 bulan (belum memperhitungkan churn)

Toko daring, CAC lengkap Rp 90.000:
Bulan 1: kumulatif 50.000 x 1,00                  = Rp 50.000
Bulan 2: kumulatif 50.000 x (1,00 + 0,45)         = Rp 72.500
Bulan 3: kumulatif 50.000 x (1,00 + 0,45 + 0,35)  = Rp 90.000
```

CAC lengkap baru tertutup pada bulan ketiga, pas di garis impas. Untuk usaha kecil, payback sering lebih penting daripada LTV, karena yang menentukan bisa tidaknya kamu bertahan adalah kas. Kalau tiap pelanggan baru baru balik modal setelah tujuh bulan, pertumbuhan cepat justru menyedot uang. Ingat pelajaran C01: usaha bisa untung di atas kertas dan tetap kehabisan kas.

### Periksa juga kapasitas

Funnel yang berhasil bisa menjadi masalah kalau pabrik atau tim tidak sanggup melayani. Sebelum menaikkan anggaran, tanyakan berapa pesanan tambahan yang bisa diproduksi dengan mutu dan jadwal yang sama. Pesanan terlambat akibat iklan yang terlalu sukses akan muncul lagi sebagai churn.

### Menguji kepekaan

Buat tabel kecil yang mengubah dua asumsi sekaligus. Contoh LTV:CAC Studio Kanvas:

| Churn bulanan | CAC Rp 1.000.000 | CAC Rp 1.500.000 | CAC Rp 3.000.000 |
|---|---|---|---|
| 3% | 7,0 | 4,7 | 2,3 |
| 5% | 4,2 | 2,8 | 1,4 |
| 8% | 2,6 | 1,75 | 0,9 |

Pojok kanan bawah berarti tiap pelanggan baru menghancurkan nilai. Tabel ini memberi tahu angka mana yang paling perlu kamu pastikan.

## 9.9 Atribusi: Siapa yang Berjasa

**Atribusi** adalah aturan untuk membagi jasa suatu penjualan kepada titik-titik kontak (**touchpoint**) yang dilalui pembeli.

Seorang pembeli melihat video iklan, beberapa hari kemudian mencari nama usahamu dan mengunjungi situs, lalu memesan setelah menerima pesan WhatsApp. Nilai pesanan Rp 400.000. Siapa yang berjasa?

| Model | Video | Pencarian | WhatsApp |
|---|---|---|---|
| **First touch** (sentuhan pertama) | 400.000 | 0 | 0 |
| **Last touch** (sentuhan terakhir) | 0 | 0 | 400.000 |
| **Linear** (dibagi rata) | 133.333 | 133.333 | 133.333 |
| **Position based** (40-20-40) | 160.000 | 80.000 | 160.000 |
| **Time decay** (bobot 1-2-4) | 57.143 | 114.286 | 228.571 |

Datanya sama, lima cerita berbeda. Orang yang mengelola video akan menyukai first touch, pengelola WhatsApp menyukai last touch. Pilih model sebelum melihat hasil, pakai konsisten, dan ingat bahwa ia adalah konvensi akuntansi internal, bukan pengukuran sebab-akibat.

### Keterbatasan atribusi

- Hanya titik yang terlacak yang mendapat jasa. Obrolan di arisan, rekomendasi ayahmu kepada kenalan, atau spanduk di jalan tidak tercatat.
- Kanal yang berada dekat pembelian, seperti pencarian nama sendiri atau iklan ke orang yang sudah berkunjung, cenderung tampak sangat hebat.
- Tiap platform mengklaim dengan aturannya sendiri. Kalau dijumlahkan, klaim bisa melebihi jumlah pesanan yang benar-benar ada.

### Incrementality: apa yang benar-benar bertambah

Pertanyaan yang lebih penting adalah: berapa penjualan yang **tidak akan terjadi** tanpa kegiatan ini? Ini disebut **incrementality**. Cara paling lugas menjawabnya adalah **holdout**: sebagian orang yang dipilih secara acak sengaja tidak diberi perlakuan, lalu dibandingkan.

Misalkan Dina punya 1.000 kontak. Ia mengirim promosi ke 800 orang acak dan menahan 200 (angka ilustrasi). Yang dikirimi membeli 12%, yang ditahan membeli 10%.

```
Pesanan di kelompok yang dikirimi = 800 x 12%        = 96
Yang diperkirakan tetap terjadi   = 800 x 10%        = 80
Tambahan (incremental)            = 96 - 80          = 16 pesanan
Margin tambahan                   = 16 x 50.000      = Rp 800.000
Biaya kirim dan waktu             = 800 x 500        = Rp 400.000
Hasil bersih                      =                    Rp 400.000
```

Laporan biasa akan mengklaim 96 pesanan. Tambahan yang sebenarnya diperkirakan 16. Ada catatan penting: kelompok tahanan hanya 200 orang, yaitu sekitar 20 pembeli, sehingga selisih dua poin persentase bisa saja muncul karena kebetulan. Ulangi percobaan atau perbesar sampel sebelum yakin. Cara merancang dan menguji eksperimen dibahas di C05 bab 5 dan bab 6.

Holdout juga bisa berupa wilayah atau periode: jalankan iklan di satu kota dan tidak di kota yang mirip. Hasilnya lebih lemah daripada pembagian acak, tetapi tetap lebih informatif daripada hanya membaca klaim platform.

## 9.10 Eksperimen Kecil yang Rapi

Untuk usaha kecil, disiplin lebih penting daripada statistik canggih.

1. Tulis hipotesis: "Foto lilin saat menyala akan menaikkan chat per kunjungan dari 15% menjadi minimal 18%."
2. Ubah satu hal saja.
3. Tentukan lama uji dan jumlah minimal sebelum mulai.
4. Tentukan keputusan untuk tiap hasil.
5. Catat hasilnya, termasuk yang gagal.

Jangan berhenti tepat ketika angka sedang menguntungkan. Dengan 90 chat per bulan, perbedaan kecil hampir pasti tidak bisa dibedakan dari kebetulan. Pada volume sekecil itu, uji perubahan yang besar dan berani, lalu lengkapi dengan wawancara.

## 9.11 Dashboard yang Dipakai

**Dashboard** adalah tampilan ringkas beberapa metrik yang ditinjau berkala. Dashboard yang baik muat dalam satu layar atau satu lembar.

### Contoh dashboard mingguan toko daring

| Metrik | Definisi | Minggu ini | Batas tindakan | Tindakan kalau lewat |
|---|---|---|---|---|
| Pesanan dibayar | Jumlah pesanan lunas atau ber-DP | | di bawah 5 | Periksa chat yang belum dibalas |
| Chat ke pesanan | Pesanan / chat baru | | di bawah 25% | Baca ulang 10 chat yang tidak jadi |
| Paid CAC | Iklan / pelanggan baru dari iklan | | di atas 75.000 | Hentikan iklan terburuk |
| Tepat waktu kirim | Pesanan sesuai janji / total | | di bawah 90% | Bahas dengan produksi |
| Pesan ulang 60 hari | Cohort terkait | bulanan | di bawah 30% | Hubungi pelanggan yang tidak kembali |

### Ritme tinjauan

- **Harian**: hanya yang butuh tindakan cepat, seperti chat belum dibalas atau iklan yang boros mendadak.
- **Mingguan**: funnel, biaya, dan hambatan. Lima belas sampai tiga puluh menit.
- **Bulanan**: cohort, LTV, CAC lengkap, dan keputusan anggaran.

### Mendelegasikan pengukuran

Kamu boleh mendelegasikan pencatatan dan pelaporan kepada admin, agensi, atau alat otomatis. Yang tidak boleh didelegasikan adalah definisi metrik, batas tindakan, dan keputusan. Minta agensi memberi akses langsung ke akun iklan milik usahamu, bukan hanya tangkapan layar. Cocokkan klaim penjualan mereka dengan buku pesanan sebulan sekali.

## 9.12 Metrik untuk Software, AI, dan Media

### Produk AI

Produk berbasis AI sering punya biaya yang naik seiring pemakaian. Misalkan satu pengguna melakukan 200 permintaan sebulan dan tiap permintaan berbiaya Rp 150 (ilustrasi; harga model AI cepat berubah, cek yang terbaru).

```
Biaya model per pengguna = 200 x 150 = Rp 30.000 per bulan
```

Pengguna yang memakai sepuluh kali lebih banyak membebani Rp 300.000. Pada harga langganan tetap Rp 300.000, margin pengguna itu habis sebelum biaya lain. Pantau margin per pengguna atau per kelompok, bukan hanya rata-rata. Ukur juga aktivasi dan mutu keluaran, misalnya persentase hasil yang diterima pengguna tanpa diperbaiki. Ekonomi AI dibahas lebih dalam di konsentrasi AIM.

### Usaha media

Media menghasilkan uang dari perhatian audiens lewat iklan, sponsor, langganan, atau penjualan lain. **RPM** (revenue per mille) adalah pendapatan per seribu tayangan.

```
RPM = 3.000.000 / 200.000 x 1.000 = Rp 15.000
```

Lengkapi dengan pembaca atau penonton yang kembali, lama perhatian, pertumbuhan daftar pelanggan sendiri, dan biaya produksi per konten. Seribu tayangan dari orang yang tidak pernah kembali berbeda nilainya dengan seratus orang yang menunggu terbitan berikutnya.

### Risiko platform

Perubahan algoritma bisa memangkas jangkauan, dan biaya iklan bisa naik pada musim tertentu. Jangan menaruh seluruh akuisisi di satu kanal. Pantau bagian penjualan per kanal, sebagaimana konsentrasi pelanggan di bab 2.

## 9.13 Contoh Utuh: Mendiagnosis Penurunan

Penjualan daring Pelita Jaya turun dari 27 menjadi 19 pesanan dalam sebulan, padahal iklan tetap Rp 900.000. Dina tidak langsung menambah iklan. Ia memecahnya.

| Tahap | Bulan lalu | Bulan ini |
|---|---|---|
| Tayangan | 20.000 | 20.000 |
| Kunjungan | 600 | 590 |
| Chat | 90 | 89 |
| Pesanan | 27 | 19 |

```
CTR              : 3,0%  menjadi 2,95%  (hampir sama)
Chat/kunjungan   : 15,0% menjadi 15,1%  (hampir sama)
Pesanan/chat     : 30,0% menjadi 21,3%  (turun tajam)
```

Masalahnya ada di antara chat dan pesanan, bukan di iklan. Dina membaca chat yang tidak menjadi pesanan. Dua hal muncul: balasan sering lebih dari lima jam karena admin membantu produksi, dan ongkos kirim ke beberapa daerah baru diketahui di akhir percakapan. Ia menetapkan jam balas pada pagi, siang, dan sore, serta menyiapkan daftar perkiraan ongkos kirim. Ukuran keberhasilannya: pesanan per chat kembali ke minimal 27% dalam empat minggu.

Catatan jujurnya: penurunan dari 27 ke 19 pada sampel kecil bisa sebagian karena kebetulan atau musim. Karena perbaikannya murah, tetap layak dilakukan. Keputusan yang mahal akan butuh bukti lebih kuat.

## Studi Kasus: ROAS Tinggi, Rekening Menipis

Kasus ini fiktif, dengan angka ilustrasi terpisah.

Studio Kanvas menjual templat otomasi laporan seharga Rp 500.000 sekali bayar. Biaya variabel tiap penjualan Rp 200.000, termasuk dukungan pemasangan. Agensi melaporkan bahwa iklan bulan lalu berbiaya Rp 6.000.000 dan menghasilkan 40 penjualan menurut dashboard platform, sehingga ROAS 3,33. Agensi menyarankan anggaran digandakan.

Raka, anggota tim yang memegang keuangan, mencocokkan dengan catatan transaksi. Hanya ada 30 penjualan yang pembelinya bisa dikaitkan dengan iklan, dan 6 di antaranya minta pengembalian uang penuh. Biaya jasa agensi Rp 1.500.000 tidak dimasukkan dalam laporan.

### Ulasan

```
Penjualan bersih dari iklan   = 30 - 6          = 24
Pendapatan                    = 24 x 500.000    = Rp 12.000.000
Margin kontribusi             = 24 x 300.000    = Rp  7.200.000
Biaya 6 pemasangan yang batal = 6 x 200.000     = Rp  1.200.000  (dianggap sudah terlanjur)
Iklan + agensi                = 6.000.000 + 1.500.000 = Rp 7.500.000
Hasil                         = 7.200.000 - 1.200.000 - 7.500.000 = rugi Rp 1.500.000
ROAS bersih                   = 12.000.000 / 6.000.000 = 2,0
ROAS impas iklan              = 500.000 / 300.000 = sekitar 1,67
```

ROAS bersih 2,0 tampak di atas impas 1,67, tetapi itu belum menghitung jasa agensi dan pemasangan yang batal. Setelah semua dihitung, kegiatan ini rugi Rp 1.500.000. Menggandakan anggaran kemungkinan memperburuk, karena CAC tambahan biasanya lebih mahal.

Langkah yang masuk akal: tanyakan alasan 6 pengembalian, perbaiki keterangan di halaman penjualan, sepakati definisi penjualan dengan agensi, dan uji anggaran tetap selama sebulan sebelum membahas kenaikan.

Pertanyaan diskusi: (a) Apa yang berubah kalau templat ini diikuti langganan bulanan? (b) Data apa yang kamu minta dari agensi? (c) Bagaimana merancang holdout untuk iklan ini?

## Kesalahan Umum

- **Merayakan tayangan dan pengikut** tanpa menghubungkannya dengan pesanan.
- **Menyamakan ROAS dengan laba.** Margin kontribusi dan biaya lain belum dikurangkan.
- **Menghitung CAC per pesanan**, bukan per pelanggan baru.
- **Memakai rata-rata untuk keputusan marginal.**
- **LTV dari pendapatan** dengan umur pelanggan yang dikarang.
- **Menjumlahkan klaim semua platform** lalu heran angkanya melebihi penjualan.
- **Mengubah definisi metrik** di tengah jalan sehingga tren tidak bisa dibandingkan.
- **Mengejar metrik sampai merusak pelanggan**, misalnya mengirim pesan berulang agar retensi tampak naik.
- **Menambah iklan saat produksi sudah penuh.**

## Rangkuman

- Metrik berguna kalau didefinisikan jelas dan mengubah tindakan.
- Funnel memecah masalah besar menjadi tahap yang bisa diperiksa. Selalu sebut pembagi setiap persentase.
- ROAS impas sama dengan satu dibagi rasio margin kontribusi.
- CAC dihitung per pelanggan baru, dengan definisi biaya yang tertulis. Untuk menambah anggaran, lihat CAC marginal.
- Retensi dibaca per cohort, dengan jendela waktu sesuai ritme beli.
- LTV dihitung dari margin kontribusi, diberi batas waktu atau skenario churn.
- Payback period menunjukkan tekanan terhadap kas.
- Atribusi adalah aturan pembagian jasa. Incrementality menanyakan apa yang benar-benar bertambah.

## Glosarium

| Istilah | Arti |
|---|---|
| Activation | Saat pengguna pertama kali merasakan manfaat utama |
| Atribusi | Aturan membagi jasa penjualan ke titik kontak |
| Blended CAC | Semua biaya akuisisi dibagi semua pelanggan baru |
| CAC | Biaya mendapatkan satu pelanggan baru |
| Churn | Bagian pelanggan atau pendapatan yang berhenti |
| Cohort | Kelompok pelanggan dengan titik awal yang sama |
| Conversion rate | Bagian orang yang lanjut ke tahap berikutnya |
| CPA | Biaya per tindakan yang dituju |
| CPC | Biaya per klik |
| CPM | Biaya per seribu tayangan |
| CTR | Bagian tayangan yang diklik |
| Funnel | Urutan tahap dari mengenal sampai membeli ulang |
| GRR | Pendapatan lama yang bertahan, tanpa memasukkan perluasan |
| Holdout | Kelompok yang sengaja tidak diberi perlakuan sebagai pembanding |
| Incrementality | Hasil yang tidak akan terjadi tanpa suatu kegiatan |
| LTV | Perkiraan total margin dari satu pelanggan |
| MRR | Pendapatan berulang bulanan |
| NRR | Retensi pendapatan termasuk perluasan dari pelanggan lama |
| Payback period | Lama margin pelanggan menutup CAC |
| ROAS | Pendapatan iklan dibagi biaya iklan |
| RPM | Pendapatan per seribu tayangan |
| Vanity metric | Angka yang enak dilihat tetapi tidak mengubah tindakan |

## Soal Latihan

Semua angka adalah angka ilustrasi terpisah.

### Bagian A: Konsep

1. Apa beda metrik pajangan dan metrik keputusan? Beri satu contoh masing-masing dari usahamu.
2. Mengapa dua persentase konversi yang berbeda bisa sama-sama benar?
3. Mengapa ROAS tinggi tidak menjamin laba?
4. Apa beda paid CAC, blended CAC, dan fully loaded CAC?
5. Mengapa CAC marginal biasanya lebih tinggi daripada CAC rata-rata?
6. Mengapa retensi lebih baik dibaca per cohort daripada sebagai satu angka total?
7. Sebutkan dua alasan LTV bisa terlalu optimistis.
8. Apa beda atribusi dan incrementality?

### Bagian B: Hitungan dan Penerapan

**B1.** Sebuah kampanye berbiaya Rp 2.400.000, menghasilkan 80.000 tayangan, 1.600 klik, dan 48 pesanan. Nilai rata-rata pesanan Rp 120.000 dan margin kontribusi per pesanan Rp 45.000. Hitung CTR, conversion rate dari klik, CPM, CPC, CPA, ROAS, ROAS impas, dan sisa setelah iklan.

**B2.** Pada kampanye B1, 32 dari 48 pesanan berasal dari pelanggan baru. Ada juga biaya konten Rp 800.000. Hitung paid CAC (hanya iklan) dan CAC lengkap.

**B3.** Cohort berisi 100 pelanggan, retensi bulan 1 sampai 4: 100%, 50%, 40%, 35%. Margin kontribusi Rp 80.000 per pelanggan per bulan aktif. Hitung LTV empat bulan. Kalau CAC Rp 150.000, pada bulan ke berapa CAC tertutup?

**B4.** Layanan berlangganan Rp 500.000 per bulan, biaya variabel Rp 150.000, churn 7% per bulan, CAC Rp 2.000.000. Hitung LTV, rasio LTV terhadap CAC, dan payback. Ulangi untuk churn 4%.

**B5.** Kamu mengirim promosi ke 1.500 kontak acak dan menahan 500. Tingkat beli masing-masing 8% dan 6%. Margin per pesanan Rp 60.000, biaya kirim Rp 700 per kontak. Hitung pesanan tambahan dan hasil bersih.

### Bagian C: Kasus

**C1.** Admin melaporkan pengikut media sosial naik 40% dalam tiga bulan, tetapi pesanan daring tetap. Susun lima pertanyaan atau data yang kamu minta, lalu usulkan satu percobaan.

**C2.** Sebuah aplikasi AI punya 100 pelanggan dengan harga tetap. Sepuluh pelanggan terberat memakai separuh seluruh permintaan. Jelaskan risikonya dan tawarkan dua pilihan perbaikan beserta dampak pada pelanggan.

## Tugas Lapangan: Funnel 30 Hari

> Gunakan data milik usaha dengan izin pemilik. Jangan menyalin data pribadi pelanggan ke tempat yang tidak perlu.

1. Pilih satu penawaran: satu lini lilin atau satu layanan AI/media.
2. Gambar funnel dengan maksimal lima tahap dan tulis definisi tiap tahap.
3. Buat tracking plan satu lembar dan tentukan siapa mencatat.
4. Catat selama 30 hari. Tanyai setiap pembeli baru dari mana mereka tahu.
5. Hitung konversi antartahap, CAC dengan definisi tertulis, dan margin kontribusi per pelanggan.
6. Tentukan satu kebocoran, satu hipotesis, dan satu percobaan.
7. Kirim lembar hasil (tanpa data pribadi) kepada Claude sebagai dosen untuk ditinjau.

Kalau belum ada penjualan digital sama sekali, lakukan funnel yang sama untuk pesanan lewat telepon atau kunjungan. Hasil tugas ini menjadi bahan rencana pemasaran di bab 10.

## Bacaan Lanjutan

- Byron Sharp, *How Brands Grow*. Pengingat bahwa pertumbuhan tidak hanya soal menahan pelanggan lama.
- Alistair Croll dan Benjamin Yoskovitz, *Lean Analytics*. Memilih metrik sesuai tahap usaha.
- Avinash Kaushik, *Web Analytics 2.0*. Dasar analitik web. Alatnya sudah banyak berubah, cek yang terbaru.
- Sunil Gupta dan Donald R. Lehmann, *Managing Customers as Investments*. Dasar pemikiran nilai pelanggan.

Di bab berikutnya, angka-angka ini digabungkan dengan tujuan, strategi, dan anggaran menjadi satu rencana pemasaran.
