# Bab 6. Valuasi dan Dilusi

> ENT2 Pendanaan dan Keuangan Usaha Rintisan, bab 6. Konsep nilai waktu uang dan diskonto ada di C03. Bab 5 membahas siapa investornya. Bab ini membahas berapa harga usahamu dalam sebuah transaksi, bagaimana kepemilikan berpindah, dan cara mencatatnya dalam cap table.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan perbedaan antara nilai, harga, dan valuasi dalam transaksi usaha rintisan.
2. Menghitung pre-money, post-money, harga per saham, dan jumlah saham baru.
3. Menyusun cap table sederhana dan memperbaruinya setelah satu atau beberapa putaran.
4. Menghitung dampak option pool, termasuk siapa yang menanggungnya.
5. Menghitung konversi instrumen yang berubah menjadi saham, dengan batas valuasi dan diskon.
6. Memakai beberapa metode perkiraan valuasi dan memahami kelemahannya.
7. Menilai pembagian saham antar pendiri secara lebih adil dan tahan perubahan.

## Cara Belajar Bab Ini

Bab ini paling baik dipelajari dengan spreadsheet terbuka. Sediakan delapan sampai sepuluh jam. Setiap tabel di bab ini sebaiknya kamu bangun ulang dengan rumus, bukan diketik ulang angkanya. Di akhir bab kamu akan punya satu file cap table yang bisa dipakai untuk usaha sungguhan.

Semua angka **ilustrasi terpisah**. Studio Kanvas dan Pelita Jaya fiktif. Kebiasaan pasar soal valuasi dan instrumen berubah cepat, dan penerapannya pada perseroan di Indonesia perlu dikonfirmasi dengan notaris dan konsultan hukum. Cek aturan terbaru.

## 6.1 Nilai, Harga, dan Valuasi

Tiga kata ini sering dipakai bergantian.

- **Nilai** adalah seberapa berharga usaha bagi seseorang, biasanya berdasarkan kas yang akan dihasilkannya di masa depan, disesuaikan risiko dan waktu (C03).
- **Harga** adalah angka yang benar-benar disepakati dalam transaksi.
- **Valuasi** dalam percakapan pendanaan biasanya berarti harga tersirat: investasi dibagi porsi.

Di usaha rintisan tahap awal, hampir tidak ada kas yang bisa diproyeksikan dengan meyakinkan. Karena itu valuasi lebih banyak ditentukan oleh posisi tawar, jumlah uang yang dibutuhkan, porsi yang lazim diambil, dan suasana pasar daripada oleh rumus. Rumus tetap berguna untuk menguji apakah angkanya masuk akal, bukan untuk menemukan angka yang "benar".

Akibat penting: valuasi tinggi bukan penghargaan yang gratis. Ia menjadi patokan yang harus dilampaui di putaran berikutnya. Kalau putaran berikutnya dilakukan pada harga lebih rendah, itu disebut **down round**, dan sering memicu klausul perlindungan investor serta menurunkan semangat tim. Valuasi terlalu rendah membuat pendiri kehilangan porsi terlalu cepat. Keduanya berbahaya.

### Ukuran yang sering dipakai untuk membandingkan

```
Kelipatan pendapatan = Valuasi / Pendapatan tahunan
```

Studio Kanvas dengan pendapatan bulanan Rp 51 juta berpendapatan sekitar Rp 612 juta per tahun. Valuasi pre-money Rp 3,4 miliar dari tawaran angel di bab 5 setara sekitar 5,6 kali pendapatan setahun. Kalau hanya pendapatan berulang yang dihitung (Rp 6 juta x 12 = Rp 72 juta), kelipatannya sekitar 47 kali. Kedua angka itu benar. Yang berbeda adalah cerita: investor yang membayar 47 kali pendapatan berulang sedang membayar harapan bahwa produk itu tumbuh sangat cepat.

## 6.2 Saham, Harga per Saham, dan Cap Table

**Cap table** (capitalization table) adalah daftar siapa memiliki apa: pemegang, jenis saham atau hak, jumlah, dan porsi. Ini dokumen paling penting setelah rekening bank, dan paling sering berantakan.

Perhitungan paling aman memakai **jumlah lembar**, bukan persentase. Persentase adalah hasil, jumlah lembar adalah fakta.

Posisi awal Studio Kanvas (ilustrasi):

| Pemegang | Lembar | Porsi |
|---|---|---|
| Raka | 400.000 | 40% |
| Sinta | 350.000 | 35% |
| Bayu | 250.000 | 25% |
| Total | 1.000.000 | 100% |

Dalam perseroan di Indonesia saham memiliki nilai nominal, dan harga penerbitan saham baru bisa di atas nominal. Selisihnya biasanya dicatat sebagai agio. Perlakuan hukum dan pajaknya perlu dikonfirmasi ke notaris dan akuntan.

### Rumus putaran pendanaan

```
Harga per saham = Pre-money / jumlah saham sebelum putaran (terdilusi penuh)
Saham baru      = Investasi / harga per saham
Post-money      = Pre-money + Investasi
                = Harga per saham x total saham sesudah putaran
```

**Terdilusi penuh** (fully diluted) berarti menghitung semua saham yang sudah ada ditambah semua hak yang bisa menjadi saham: opsi karyawan, pool cadangan, instrumen konversi. Investor hampir selalu menghitung dengan cara ini.

## 6.3 Putaran Pertama

Tawaran angel yang dinegosiasikan: investasi Rp 600 juta pada pre-money Rp 3,4 miliar.

```
Harga per saham = 3.400.000.000 / 1.000.000 = Rp 3.400
Saham baru      = 600.000.000 / 3.400      = 176.470,6
```

Saham tidak bisa pecahan, jadi dibulatkan menjadi 176.471 lembar, dan uangnya disesuaikan sedikit atau dibulatkan dalam perjanjian.

| Pemegang | Lembar | Porsi |
|---|---|---|
| Raka | 400.000 | 34,00% |
| Sinta | 350.000 | 29,75% |
| Bayu | 250.000 | 21,25% |
| Angel | 176.471 | 15,00% |
| Total | 1.176.471 | 100% |

Cek kewajaran: porsi angel 176.471 / 1.176.471 = 15%, sama dengan 600 / 4.000. Kalau dua cara ini tidak cocok, ada yang salah.

### Nilai di atas kertas

Sebelum putaran, saham Raka tidak punya harga pasar. Sesudah putaran, "di atas kertas" nilainya 400.000 x Rp 3.400 = Rp 1,36 miliar. Angka itu tidak bisa dibelanjakan. Tidak ada yang berjanji membelinya. Jangan mengambil keputusan hidup berdasarkan kekayaan di atas kertas.

### Saham baru dan saham lama

Ada dua jalan investor mendapat saham.

- **Primer**: perusahaan menerbitkan saham baru, uang masuk ke perusahaan. Semua pemegang lama terdilusi.
- **Sekunder**: pemegang lama menjual sahamnya, uang masuk ke penjual. Perusahaan tidak mendapat apa-apa, dan hanya penjual yang porsinya turun.

Putaran pertama hampir selalu primer. Kalau ada yang berkata "saya investasi di usahamu" lalu uangnya masuk ke rekening pribadimu untuk saham lamamu, itu sekunder, dan usahamu tetap tidak punya uang.

### Membaca tawaran yang ditulis dengan cara berbeda

Tawaran tidak selalu datang dalam bentuk "sekian untuk sekian persen". Latih diri mengubah semuanya ke bentuk yang sama sebelum membandingkan.

| Cara tawaran ditulis | Yang harus dihitung |
|---|---|
| "Rp 500 juta untuk 20%" | Post = 500 / 20% = Rp 2,5 miliar |
| "Valuasi pre Rp 3 miliar, kami masuk Rp 750 juta" | Porsi = 750 / 3.750 = 20% |
| "Harga Rp 4.000 per saham, kami ambil 150.000 saham" | Investasi Rp 600 juta; post = 4.000 x total saham sesudah |
| "Kami mau 25% dan akan bantu dana secukupnya" | Belum tawaran; minta angka dan jadwalnya |
| "Rp 1 miliar, cair empat tahap" | Porsi per tahap, syarat tiap tahap, dan apa yang terjadi bila tahap batal |

Dua baris terakhir perlu perhatian khusus. Porsi yang diberikan penuh di awal untuk uang yang cair bertahap berarti investor bisa memegang 25% padahal baru membayar seperempatnya. Ikat penerbitan saham pada uang yang benar-benar masuk.

Tambahan nonuang juga sering ditawarkan sebagai pengganti: "saya bawa pelanggan, saya minta 15%". Nilai itu belum terjadi. Lebih aman membayarnya sebagai komisi dari penjualan yang terwujud, atau memberi saham bertahap setelah target tertulis tercapai.

## 6.4 Option Pool

Usaha rintisan sering mencadangkan saham untuk karyawan kunci di masa depan. Cadangan ini disebut **option pool** atau, dalam bentuk program, ESOP (employee stock ownership plan). Penerapan opsi saham di perseroan Indonesia punya batasan hukum dan pajak, jadi cek aturan terbaru.

Pertanyaan krusialnya: pool itu dibuat **sebelum** atau **sesudah** investor masuk?

### Pool di dalam pre-money

Investor meminta pool 10% dari komposisi **sesudah** putaran, tetapi dibentuk sebelum investor masuk. Artinya hanya pemegang lama yang menanggung.

Target sesudah putaran: investor 15%, pool 10%, pemegang lama 75%.

```
Total sesudah    = 1.000.000 / 75%       = 1.333.333 lembar
Pool             = 10% x 1.333.333       = 133.333 lembar
Saham investor   = 15% x 1.333.333       = 200.000 lembar
Harga per saham  = 600.000.000 / 200.000 = Rp 3.000
```

Harga per saham turun dari Rp 3.400 menjadi Rp 3.000, walaupun "pre-money Rp 3,4 miliar" tidak berubah. Sebabnya, pre-money itu sekarang mencakup pool: 1.133.333 lembar x Rp 3.000 = Rp 3,4 miliar. Nilai yang benar-benar menjadi milik pemegang lama hanya 1.000.000 x Rp 3.000 = Rp 3 miliar. Ini sering disebut **option pool shuffle**.

### Pool sesudah putaran

Kalau pool dibentuk setelah investor masuk, semua pihak termasuk investor menanggung.

Mulai dari tabel 6.3 (1.176.471 lembar), pool 10% dari total baru:

```
Total baru = 1.176.471 / 90% = 1.307.190
Pool       = 130.719
```

| Pemegang | Pool sebelum (di pre) | Pool sesudah (ditanggung bersama) |
|---|---|---|
| Raka | 30,00% | 30,60% |
| Sinta | 26,25% | 26,78% |
| Bayu | 18,75% | 19,13% |
| Angel | 15,00% | 13,50% |
| Pool | 10,00% | 10,00% |

Bagi pendiri, "pool 10% di pre-money" berarti kehilangan tambahan yang nyata. Saat menerima tawaran, hitung harga per saham efektif, bukan hanya angka pre-money. Negosiasi yang sah: besar pool disesuaikan dengan rencana rekrutmen nyata sampai putaran berikutnya, bukan angka bulat tanpa alasan.

## 6.5 Putaran Kedua dan Dilusi Bertumpuk

Delapan belas bulan kemudian (ilustrasi), Studio Kanvas tumbuh. Posisi sebelum putaran kedua, dengan skenario tanpa pool di putaran pertama (tabel 6.3): 1.176.471 lembar.

Sebuah dana menawarkan Rp 2 miliar pada pre-money Rp 8 miliar, dengan syarat pool 10% sesudah putaran dibentuk di dalam pre-money.

```
Post-money       = Rp 10 miliar
Porsi dana       = 2 / 10 = 20%
Porsi pool       = 10%
Porsi pemegang lama = 70%
Total sesudah    = 1.176.471 / 70%  = 1.680.672
Saham dana       = 20% x 1.680.672 = 336.134
Pool             = 10% x 1.680.672 = 168.067
Harga per saham  = 2.000.000.000 / 336.134 = sekitar Rp 5.950
```

| Pemegang | Lembar | Porsi |
|---|---|---|
| Raka | 400.000 | 23,80% |
| Sinta | 350.000 | 20,83% |
| Bayu | 250.000 | 14,88% |
| Angel | 176.471 | 10,50% |
| Pool | 168.067 | 10,00% |
| Dana | 336.134 | 20,00% |
| Total | 1.680.672 | 100% |

Porsi Raka turun dari 40% menjadi 23,8%. Nilai di atas kertasnya naik dari Rp 1,36 miliar menjadi 400.000 x Rp 5.950 = Rp 2,38 miliar. Kue membesar, irisan mengecil, nilai irisan naik, **asalkan** harga per saham naik.

### Faktor dilusi

Cara cepat memperkirakan porsi setelah beberapa putaran:

```
Porsi akhir = porsi awal x (1 - dilusi putaran 1) x (1 - dilusi putaran 2) x ...
```

Untuk Raka: 40% x (1 - 15%) x (1 - 30%) = 40% x 0,85 x 0,70 = 23,8%. Putaran kedua mendilusi 30% karena dana 20% dan pool 10%.

Perhatikan bahwa dilusi **dikalikan**, tidak dijumlahkan. Tiga putaran masing-masing 20% menyisakan 0,8 x 0,8 x 0,8 = 51,2% dari porsi awal, bukan 40%.

### Kapan dilusi merugikan

Nilai bagianmu = porsi x nilai usaha. Menjual 20% masuk akal hanya bila uang itu membuat nilai usaha naik lebih dari 25% dibanding tanpanya, karena 0,8 x 1,25 = 1. Rumus umumnya:

```
Kenaikan nilai minimum = dilusi / (1 - dilusi)
```

Dilusi 15% butuh kenaikan sekitar 17,6%. Dilusi 30% butuh sekitar 42,9%. Ini ambang impas di atas kertas. Ia belum memasukkan hak investor, risiko, atau apa yang terjadi saat dijual (bab 7).

## 6.6 Down Round

Misalkan rencana meleset. Studio Kanvas membutuhkan Rp 1 miliar, dan hanya ditawari pre-money Rp 3 miliar, lebih rendah daripada post-money putaran pertama sebesar Rp 4 miliar.

```
Harga per saham = 3.000.000.000 / 1.176.471 = sekitar Rp 2.550
Saham baru      = 1.000.000.000 / 2.550     = 392.157
Total           = 1.568.628
```

| Pemegang | Porsi sebelum | Porsi sesudah |
|---|---|---|
| Raka | 34,00% | 25,50% |
| Sinta | 29,75% | 22,31% |
| Bayu | 21,25% | 15,94% |
| Angel | 15,00% | 11,25% |
| Investor baru | 0% | 25,00% |

Harga per saham turun dari Rp 3.400 menjadi Rp 2.550, turun 25%. Kalau perjanjian putaran pertama memiliki klausul anti-dilusi, angel mendapat saham tambahan yang diambil dari porsi pemegang lain, terutama pendiri (bab 7). Down round bukan aib, dan bisa jauh lebih baik daripada kehabisan kas. Tetapi hitung semua dampaknya sebelum setuju.

## 6.7 Instrumen yang Menunda Valuasi

Pada tahap sangat awal, menyepakati valuasi itu sulit. Sebagian transaksi memakai instrumen yang menunda penentuan harga sampai putaran berikutnya.

- **Pinjaman konversi** (convertible loan atau convertible note): utang yang bisa berubah menjadi saham, biasanya punya bunga dan jatuh tempo.
- **SAFE** (simple agreement for future equity): dipopulerkan akselerator Y Combinator di Amerika Serikat, hak atas saham di masa depan tanpa bunga dan tanpa jatuh tempo.

Dokumen SAFE dibuat untuk hukum negara tertentu. Jangan menyalin dokumen asing lalu memakainya untuk perseroan Indonesia tanpa konsultan hukum. Cek aturan terbaru.

Dua istilah pengatur harga konversi:

- **Valuation cap**: batas atas valuasi yang dipakai untuk menghitung harga konversi.
- **Diskon**: potongan dari harga per saham putaran berikutnya.

Umumnya investor mendapat harga yang **lebih menguntungkan** baginya di antara keduanya.

### Contoh

Seorang angel menaruh Rp 300 juta lewat instrumen konversi, cap Rp 3 miliar, diskon 20% (ilustrasi, tanpa bunga). Setahun kemudian putaran berharga: Rp 1 miliar pada pre-money Rp 6 miliar, dengan 1.000.000 saham pendiri.

Cara cap dihitung tergantung bunyi perjanjian. Untuk contoh ini, harga cap = cap dibagi saham pendiri sebelum konversi.

```
Harga putaran (acuan) = 6.000.000.000 / 1.000.000 = Rp 6.000
Harga lewat diskon    = 6.000 x (1 - 20%)         = Rp 4.800
Harga lewat cap       = 3.000.000.000 / 1.000.000 = Rp 3.000
Harga konversi        = yang terendah             = Rp 3.000
Saham pemegang konversi = 300.000.000 / 3.000     = 100.000
```

Lalu investor baru. Kalau pre-money Rp 6 miliar didefinisikan **termasuk** saham konversi, maka:

```
Harga investor baru = 6.000.000.000 / (1.000.000 + 100.000) = sekitar Rp 5.455
Saham investor baru = 1.000.000.000 / 5.455 = sekitar 183.333
```

| Pemegang | Lembar | Porsi |
|---|---|---|
| Pendiri | 1.000.000 | 77,9% |
| Pemegang konversi | 100.000 | 7,8% |
| Investor baru | 183.333 | 14,3% |
| Total | 1.283.333 | 100% |

Cek: investor baru 1 miliar dari post-money 7 miliar = 14,3%. Pemegang konversi mendapat 7,8% untuk Rp 300 juta, sementara investor baru mendapat 14,3% untuk Rp 1 miliar. Itu imbalan karena datang lebih dulu dan menanggung risiko lebih besar.

Kalau definisinya berbeda, angkanya berbeda. Selalu minta contoh hitungan tertulis di lampiran perjanjian.

### Perangkap instrumen konversi

- Beberapa instrumen dengan cap berbeda ditumpuk, dan pendiri tidak pernah menghitung totalnya sampai putaran berikutnya.
- Pinjaman konversi jatuh tempo sebelum ada putaran baru, lalu menjadi utang yang harus dibayar tunai.
- Cap terlalu rendah membuat porsi konversi besar dan investor berikutnya keberatan.

Buat cap table **simulasi** setiap kali menambah instrumen.

## 6.8 Metode Memperkirakan Valuasi

Tidak ada metode yang tepat untuk tahap awal. Pakai beberapa, lihat rentangnya.

### Kebutuhan dana dan porsi

Cara paling praktis di lapangan: tentukan dana yang dibutuhkan (bab 5), lalu porsi yang masih sehat untuk dilepas, misalnya 10-25%. Valuasi mengikuti. Rp 600 juta dengan porsi 15% berarti post Rp 4 miliar. Kelemahannya: angka ini lahir dari kebutuhan, bukan dari nilai.

### Pembanding

Bandingkan dengan transaksi usaha serupa, memakai kelipatan pendapatan atau pendapatan berulang. Kelemahannya: data usaha privat jarang terbuka, angka yang tersiar sering yang mencolok, dan kondisi pasar berubah cepat.

### Metode modal ventura

Hitung mundur dari nilai saat exit.

```
Post-money hari ini = Nilai exit / Kelipatan yang diharapkan
                      x faktor porsi yang tersisa setelah dilusi nanti
```

Contoh: nilai exit diperkirakan Rp 60 miliar, investor ingin 10 kali, dan porsinya diperkirakan tinggal 60% dari porsi awal karena putaran berikutnya.

```
Post-money = 60 / 10 x 0,60 = Rp 3,6 miliar
Dengan investasi Rp 600 juta: porsi awal = 600 / 3.600 = 16,7%
```

Kelemahannya: nilai exit adalah tebakan, dan perubahan kecil pada asumsi mengubah hasil besar.

### Arus kas terdiskonto

DCF dari C03 memproyeksikan arus kas dan mendiskontokannya. Untuk usaha muda, hasilnya sangat bergantung pada asumsi tahun-tahun jauh. Ia berguna untuk usaha yang sudah stabil, misalnya pabrik dengan riwayat kas beberapa tahun.

Contoh ringkas untuk usaha stabil (ilustrasi terpisah): arus kas bebas Rp 150 juta per tahun, diperkirakan tetap, dengan tingkat diskonto 20% karena risikonya tinggi.

```
Nilai = 150.000.000 / 20% = Rp 750 juta
```

Kalau tingkat diskonto 15%, nilainya Rp 1 miliar. Kalau 25%, Rp 600 juta. Rentang itu jujur. Angka tunggal tidak.

### Nilai aset

Untuk usaha produksi, nilai peralatan, persediaan, dan piutang dikurangi utang memberi semacam lantai. Tetapi usaha yang menghasilkan laba biasanya bernilai lebih daripada asetnya, dan usaha yang tidak menghasilkan bisa bernilai kurang. Resep, pelanggan, dan kemampuan tim tidak muncul di neraca.

### Orang kunci

Untuk Pelita Jaya, ada satu penyesuaian besar. Kalau takaran pewarna, supplier, dan proses hanya ada di kepala satu orang, sebagian besar kemampuan menghasilkan laba bisa hilang bersama orang itu. Pembeli atau investor yang cermat akan memotong nilai, sering besar sekali. Menulis resep dan SOP (Buku Pabrik) adalah salah satu cara paling nyata menaikkan nilai usaha, tanpa menjual satu saham pun.

### Membandingkan hasil

| Metode | Hasil Studio Kanvas (ilustrasi) | Catatan |
|---|---|---|
| Kebutuhan dan porsi | Post Rp 4 miliar | Berdasarkan kebutuhan dan kebiasaan porsi |
| Kelipatan pendapatan 4-6x | Pre Rp 2,4-3,7 miliar | Pendapatan Rp 612 juta |
| Metode modal ventura | Post Rp 3,6 miliar | Peka terhadap asumsi exit |

Rentang pre-money sekitar Rp 2,4-3,7 miliar masuk akal untuk dirundingkan dalam contoh ini. Keputusan akhir ditentukan posisi tawar dan syarat lain.

### Sensitivitas: apa yang menggerakkan angka

Sebelum berunding, ubah satu asumsi pada satu waktu dan lihat hasilnya. Untuk metode modal ventura, dengan investasi Rp 600 juta:

| Nilai exit | Kelipatan | Porsi tersisa | Post-money | Porsi awal |
|---|---|---|---|---|
| Rp 60 miliar | 10x | 60% | Rp 3,6 miliar | 16,7% |
| Rp 40 miliar | 10x | 60% | Rp 2,4 miliar | 25,0% |
| Rp 90 miliar | 10x | 60% | Rp 5,4 miliar | 11,1% |
| Rp 60 miliar | 15x | 60% | Rp 2,4 miliar | 25,0% |
| Rp 60 miliar | 10x | 75% | Rp 4,5 miliar | 13,3% |

Nilai exit yang bergeser dari 40 ke 90 miliar membuat porsi yang "pantas" bergerak dari 25% ke 11%, padahal tidak seorang pun tahu exit mana yang akan terjadi. Ini alasan untuk tidak menghabiskan tenaga berdebat soal angka tebakan. Yang lebih bisa diperbaiki adalah bukti: retensi yang terukur, pelanggan tambahan, dan biaya yang turun. Bukti itu mengubah keyakinan kedua pihak terhadap asumsi.

Tulis juga **angka mundur** milikmu sebelum berunding: pre-money terendah yang masih diterima, beserta alasannya. Misalnya, di bawah Rp 2,8 miliar porsi yang dilepas untuk Rp 600 juta melewati 17,6%, sehingga tim lebih memilih rencana penghematan. Batas yang ditulis lebih mudah dipegang daripada perasaan.

## 6.9 Pembagian Saham Pendiri

Kesalahan cap table paling mahal sering terjadi pada hari pertama, saat tiga teman membagi sama rata "biar adil" dan tidak membahas apa pun lagi.

Faktor yang layak dipertimbangkan:

- Siapa bekerja penuh waktu, siapa paruh waktu.
- Siapa menyetor uang, berapa, dan sebagai apa.
- Siapa membawa pelanggan, produk, atau keahlian yang sulit diganti.
- Siapa menanggung risiko lebih besar, misalnya meninggalkan pekerjaan.
- Siapa memimpin dan mengambil keputusan akhir.

Kontribusi masa depan biasanya jauh lebih besar daripada kontribusi masa lalu. Karena itu, pasang **vesting**. Contoh yang umum dibicarakan: empat tahun, dengan **cliff** satu tahun. Artinya tidak ada saham yang menjadi hak penuh sebelum setahun, lalu seperempat pada akhir tahun pertama, dan sisanya bertahap.

```
Saham ter-vest (bulan n, n >= 12) = total x n / 48
Saham ter-vest (n < 12)           = 0
```

Bayu dengan 250.000 saham yang keluar pada bulan ke-18 memegang 250.000 x 18 / 48 = 93.750. Sisanya 156.250 dikembalikan atau dibeli perusahaan dengan harga yang disepakati. Cara pelaksanaannya di perseroan Indonesia (misalnya lewat perjanjian jual kembali) harus dirancang konsultan hukum.

### Percakapan pendiri

Tulis jawaban bersama:

- Apa yang terjadi bila salah satu berhenti, sakit, atau meninggal?
- Bolehkah saham dijual ke orang luar? Siapa berhak membeli lebih dulu?
- Siapa yang memutuskan bila suara terbagi?
- Berapa jam yang dijanjikan, terutama bila ada usaha lain?

Butir terakhir relevan bagimu: kalau kamu memimpin software company sambil disiapkan menjadi penerus pabrik lilin, rekan pendiri dan calon investor berhak tahu pembagian waktumu.

## 6.10 Merawat Cap Table

Aturan praktis:

1. Satu file resmi, satu orang penanggung jawab.
2. Catat lembar, bukan hanya persentase.
3. Simpan akta dan persetujuan yang mendukung setiap baris.
4. Sertakan opsi, instrumen konversi, dan janji saham lisan yang harus segera ditertibkan.
5. Simulasikan sebelum setiap transaksi.
6. Cocokkan dengan daftar pemegang saham resmi setidaknya setahun sekali.

Janji lisan seperti "nanti kamu saya kasih 5%" kepada karyawan atau konsultan adalah bom waktu. Tulis atau jangan janjikan.

### Membuatnya di spreadsheet

Buat kolom: pemegang, lembar sebelum, lembar baru, lembar sesudah, porsi. Di sel terpisah taruh pre-money, investasi, dan target pool. Harga per saham dan saham baru dihitung dengan rumus. Tambahkan cek otomatis: total porsi harus 100%, dan porsi investor baru harus sama dengan investasi dibagi post-money.

```
Harga   = Pre / total_terdilusi_sebelum
Baru    = ROUND(Investasi / Harga, 0)
Porsi   = lembar_sesudah / SUM(lembar_sesudah)
```

### Pelajaran dari tabel

Cap table bukan hanya catatan; ia alat keputusan. Sebelum menandatangani apa pun, tanyakan tiga hal dari tabel: siapa bisa memutuskan sendiri, siapa bisa memblokir, dan berapa sisa ruang untuk orang yang belum datang. Pendiri yang gabungan porsinya turun di bawah ambang suara yang diwajibkan anggaran dasar kehilangan kemampuan memutuskan hal penting tanpa persetujuan pihak lain. Ambang itu bergantung pada anggaran dasar dan aturan perseroan yang berlaku, jadi periksa bersama notaris.

### Menyampaikan angka kepada tim

Karyawan yang dijanjikan saham atau opsi perlu penjelasan yang jujur. Sampaikan jumlah lembar atau haknya, porsi terdilusi penuh saat ini, harga yang harus dibayar bila ada, jadwal vesting, apa yang terjadi bila ia berhenti, dan bahwa porsinya akan terdilusi di putaran berikutnya. Jelaskan juga kemungkinan nilainya menjadi nol.

Hindari kalimat seperti "nanti nilainya ratusan juta". Orang bisa menerima gaji lebih rendah karena janji itu, lalu merasa ditipu ketika usaha biasa-biasa saja atau preferensi investor menghabiskan hasil penjualan. Contoh penyampaian yang lebih baik: "Ini hak atas 1% saat ini, menjadi milikmu bertahap selama empat tahun. Kalau ada putaran baru porsinya mengecil. Nilainya baru nyata bila usaha dijual atau ada pembeli saham, dan itu belum tentu terjadi." Kejujuran seperti ini melindungi karyawan dan juga melindungi hubunganmu dengan mereka.

Simpan penjelasan tertulisnya dan minta karyawan mengulang dengan kata-katanya sendiri apa yang ia pahami. Selisih pemahaman lebih mudah diperbaiki pada hari pemberian daripada empat tahun kemudian, ketika ingatan sudah berbeda dan angkanya sudah dipertaruhkan.

## 6.11 Contoh Terpadu: Dari Hari Pertama sampai Usaha Dijual

Bagian ini merangkai seluruh mekanisme dalam satu jalur cerita. Skenarionya **ilustrasi terpisah**, berbeda dari contoh di atas: Studio Kanvas diandaikan mengambil jalur yang tumbuh cepat.

### Tahap 0: pendirian

Raka 40%, Sinta 35%, Bayu 25%, total 1.000.000 saham, dengan vesting 48 bulan dan cliff 12 bulan. Belum ada harga. Modal awal yang disetor dicatat sesuai akta.

### Tahap 1: instrumen konversi

Bulan ke-6, seorang kenalan menaruh Rp 200 juta lewat instrumen konversi dengan cap Rp 2 miliar dan diskon 20%. Cap table resmi belum berubah, tetapi versi terdilusi penuh harus sudah mencatat janji ini.

Perkiraan saham bila dikonversi pada harga cap: harga cap = 2.000.000.000 / 1.000.000 = Rp 2.000, sehingga sekitar 100.000 saham.

### Tahap 2: putaran angel

Bulan ke-14, putaran berharga: Rp 600 juta pada pre-money Rp 3,4 miliar, dan pre-money didefinisikan **termasuk** saham konversi.

```
Saham sebelum putaran, terdilusi = 1.000.000 + 100.000 = 1.100.000
Harga per saham   = 3.400.000.000 / 1.100.000 = sekitar Rp 3.091
Harga lewat diskon = 3.091 x 80% = sekitar Rp 2.473
Harga lewat cap    = Rp 2.000  (lebih rendah, dipakai)
Saham konversi     = 100.000
Saham angel        = 600.000.000 / 3.091 = sekitar 194.118
Total              = 1.294.118
```

| Pemegang | Lembar | Porsi |
|---|---|---|
| Raka | 400.000 | 30,9% |
| Sinta | 350.000 | 27,0% |
| Bayu | 250.000 | 19,3% |
| Pemegang konversi | 100.000 | 7,7% |
| Angel | 194.118 | 15,0% |

Perhatikan urutannya. Karena saham konversi dihitung di dalam pre-money, angel tetap mendapat 15% persis, dan beban konversi jatuh pada pendiri.

### Tahap 3: pendiri keluar

Bulan ke-18, Bayu berhenti. Dengan vesting, yang menjadi haknya 250.000 x 18 / 48 = 93.750 saham. Sisanya 156.250 dikembalikan menurut perjanjian.

```
Total sesudah pengembalian = 1.294.118 - 156.250 = 1.137.868
```

| Pemegang | Lembar | Porsi |
|---|---|---|
| Raka | 400.000 | 35,2% |
| Sinta | 350.000 | 30,8% |
| Bayu | 93.750 | 8,2% |
| Pemegang konversi | 100.000 | 8,8% |
| Angel | 194.118 | 17,1% |

Semua yang tinggal naik porsinya, termasuk investor. Perusahaan kemudian bisa mencadangkan sebagian saham itu untuk pengganti Bayu. Tanpa vesting, Bayu akan tetap memegang hampir seperlima usaha tanpa bekerja.

### Tahap 4: pool dan putaran kedua

Bulan ke-24, sebuah dana menaruh Rp 2 miliar pada pre-money Rp 8 miliar, meminta pool 10% sesudah putaran dari dalam pre-money.

```
Total sesudah = 1.137.868 / 70% = sekitar 1.625.526
Saham dana    = 20% = sekitar 325.105
Pool          = 10% = sekitar 162.553
Harga         = 2.000.000.000 / 325.105 = sekitar Rp 6.152
```

| Pemegang | Porsi |
|---|---|
| Raka | 24,6% |
| Sinta | 21,5% |
| Bayu | 5,8% |
| Pemegang konversi | 6,2% |
| Angel | 11,9% |
| Pool | 10,0% |
| Dana | 20,0% |

### Tahap 5: usaha dijual

Misalkan tiga tahun kemudian usaha dijual dan tersisa Rp 15 miliar untuk pemegang saham. Untuk menyederhanakan, semua saham diperlakukan sama (tanpa preferensi, yang dibahas di bab 7) dan pool yang belum dibagikan hangus sehingga porsi lain naik secara proporsional (dibagi 90%).

| Pemegang | Porsi efektif | Menerima (Rp miliar) |
|---|---|---|
| Raka | 27,3% | 4,10 |
| Sinta | 23,9% | 3,59 |
| Bayu | 6,4% | 0,96 |
| Pemegang konversi | 6,8% | 1,03 |
| Angel | 13,3% | 1,99 |
| Dana | 22,2% | 3,33 |

Raka memulai dengan 40% dan berakhir dengan sekitar 27% dari nilai yang jauh lebih besar. Pemegang konversi menaruh Rp 200 juta dan menerima sekitar Rp 1 miliar, angel menaruh Rp 600 juta dan menerima sekitar Rp 2 miliar. Hasil baik seperti ini tidak bisa diandaikan. Kalau usaha gagal, seluruh tabel menjadi nol, dan itu alasan investor awal meminta porsi yang tampak besar.

## 6.12 Valuasi untuk Usaha Keluarga

Pertanyaan "usaha ini nilainya berapa?" juga muncul tanpa investor: saat pewarisan, saat saudara ingin keluar, saat ada yang ingin ikut memiliki. Angkanya menyangkut perasaan, jadi sepakati **cara menghitung** sebelum ada yang berkepentingan dengan hasilnya.

Langkah yang masuk akal:

1. Susun laporan laba rugi dan arus kas minimal dua belas bulan.
2. Normalkan: masukkan gaji wajar untuk anggota keluarga yang bekerja, keluarkan biaya pribadi yang dibayar usaha.
3. Pisahkan aset usaha dari aset keluarga, misalnya rumah yang sebagian dipakai produksi.
4. Hitung dua atau tiga metode: aset bersih, kelipatan laba yang dinormalkan, dan arus kas dibagi tingkat hasil yang diharapkan.
5. Nyatakan risiko orang kunci dan ketergantungan pada beberapa pelanggan.

Contoh cara (angka ilustrasi terpisah): laba yang dinormalkan Rp 180 juta per tahun, aset bersih Rp 200 juta.

| Metode | Perhitungan | Nilai |
|---|---|---|
| Aset bersih | Aset dikurangi utang | Rp 200 juta |
| Arus kas dibagi 25% | 180 / 0,25 | Rp 720 juta |
| Arus kas dibagi 35% | 180 / 0,35 | sekitar Rp 514 juta |

Rentang lebar ini wajar. Kalau resep tertulis dan sudah diuji orang lain, alasan memakai tingkat hasil yang lebih rendah menjadi lebih kuat. Kalau semuanya masih di kepala satu orang, pembeli bisa saja hanya mau membayar aset. Jadi proyek dokumentasi punya nilai rupiah yang nyata.

Jangan memakai satu bulan data baku Januari 2027 dikali dua belas sebagai dasar. Satu bulan tidak memperlihatkan musim, pesanan besar yang tidak berulang, atau biaya yang datang setahun sekali.

Terakhir, valuasi untuk keperluan hukum, pajak, atau waris bisa punya aturan dan penilai tersendiri. Cek aturan terbaru dan libatkan ahli.

### Bila anggota keluarga ingin keluar

Misalkan tiga bersaudara memiliki usaha, dan satu ingin keluar (angka ilustrasi terpisah). Nilai yang disepakati Rp 600 juta, bagiannya sepertiga, jadi Rp 200 juta. Usaha tidak punya kas sebesar itu. Tiga hal harus disepakati sekaligus: nilainya, jadwal bayarnya, dan hak apa yang berakhir pada tanggal berapa.

Cicilan Rp 200 juta selama 40 bulan tanpa bunga adalah Rp 5 juta per bulan. Sebelum setuju, uji apakah kas usaha sanggup membayarnya pada bulan sepi, seperti menguji DSCR di bab 4. Kalau tidak sanggup, pilihannya memperpanjang jadwal, membayar sebagian dari laba dengan rumus tertulis, atau menyerahkan aset tertentu yang tidak dibutuhkan untuk produksi.

Yang sering dilupakan: apakah saudara yang keluar boleh membuka usaha serupa dengan resep yang sama, dan memakai daftar supplier atau pelanggan yang sama. Tulis jawabannya bersama angka harga. Harga yang adil untuk saham tanpa larangan bersaing berbeda dari harga dengan larangan bersaing.

Cara lain yang berguna adalah menyepakati rumus saat hubungan masih baik, misalnya rata-rata laba yang dinormalkan dua tahun terakhir dibagi tingkat hasil tertentu, ditinjau setiap tahun. Tidak ada rumus yang sempurna, tetapi rumus yang disepakati lebih dulu jauh lebih sedikit menimbulkan sengketa daripada angka yang dicari saat salah satu pihak sedang butuh uang.

### Daftar periksa sebelum setuju pada satu harga

- Sudah tahu apakah angka itu pre-money atau post-money.
- Sudah menghitung harga per saham terdilusi penuh, termasuk pool dan instrumen konversi.
- Sudah membuat cap table sesudah transaksi dalam lembar.
- Sudah menghitung porsi masing-masing pendiri, bukan hanya gabungan.
- Sudah mensimulasikan satu putaran berikutnya, baik pada harga lebih tinggi maupun lebih rendah.
- Sudah membaca preferensi dan anti-dilusi (bab 7), karena keduanya mengubah arti harga.
- Sudah tahu tonggak apa yang harus tercapai agar putaran berikutnya tidak turun harga.

### Instrumen bertumpuk: contoh simulasi

Bahaya yang disebut di 6.7 paling jelas dilihat dengan angka (ilustrasi terpisah, tanpa bunga dan diskon). Pendiri memegang 1.000.000 saham. Dalam setahun usaha menerima tiga instrumen konversi.

| Instrumen | Dana (Rp juta) | Cap (Rp miliar) | Harga cap per saham | Saham konversi |
|---|---|---|---|---|
| Pertama | 200 | 2 | Rp 2.000 | 100.000 |
| Kedua | 300 | 3 | Rp 3.000 | 100.000 |
| Ketiga | 500 | 4 | Rp 4.000 | 125.000 |

Total saham konversi 325.000. Sebelum investor baru datang pun, pendiri sudah turun menjadi 1.000.000 / 1.325.000, sekitar 75,5%. Bila kemudian putaran berharga memberi investor baru 20%, porsi pendiri menjadi 75,5% x 80%, sekitar 60,4%. Dengan pool 10% yang juga dibebankan ke pemegang lama, porsinya sekitar 52,8%.

Tiap instrumen terasa kecil saat ditandatangani. Gabungannya, ditambah satu putaran, hampir menghabiskan separuh usaha. Disiplin yang mencegahnya sederhana: satu baris di cap table terdilusi penuh untuk setiap instrumen pada hari ditandatangani, dan batas total yang disepakati pendiri, misalnya tidak lebih dari sekian persen sebelum putaran berharga.

Periksa juga apakah cap tiap instrumen dihitung sebelum atau sesudah instrumen lain. Definisi yang berbeda menghasilkan jumlah saham yang berbeda, dan selisihnya baru muncul ketika semuanya dikonversi bersamaan.

### Kapan meminta bantuan

Spreadsheet cukup untuk memahami dan mensimulasikan. Untuk transaksi nyata, minta notaris dan konsultan hukum memeriksa penerbitan saham, serta akuntan atau konsultan pajak memeriksa akibat pajaknya. Bawa cap table dan contoh hitunganmu. Kalau hasil mereka berbeda dari hasilmu, cari sumber selisihnya sebelum tanda tangan, jangan sesudahnya.

## 6.13 Studi Kasus

### Kasus 1: Facebook dan Eduardo Saverin

Eduardo Saverin adalah salah satu pendiri Facebook yang ikut membiayai tahap awalnya. Setelah perbedaan arah dengan pendiri lain, penerbitan saham baru membuat porsinya turun tajam, sementara porsi pendiri lain tidak turun sebanding. Saverin menggugat, dan perkara diselesaikan di luar pengadilan.

Pelajaran: dilusi tidak selalu jatuh merata. Bergantung pada struktur saham dan persetujuan yang ada, penerbitan saham bisa menggeser kepemilikan secara tidak seimbang. Peran, vesting, dan hak untuk ikut membeli saham baru perlu tertulis sejak awal, dan setiap penerbitan saham perlu dipahami sebelum ditandatangani.

### Kasus 2: Tiga teman sama rata (fiktif)

Tiga teman membagi usaha jasa digital masing-masing sepertiga, tanpa vesting. Enam bulan kemudian satu orang menerima pekerjaan tetap dan berhenti berkontribusi, tetapi tetap memegang 33%. Dua tahun kemudian calon investor menolak karena sepertiga saham dipegang orang yang tidak bekerja. Membeli kembali membutuhkan negosiasi panjang dan uang yang tidak dimiliki usaha.

Pertanyaan diskusi:

- Vesting seperti apa yang akan mencegahnya?
- Apa yang bisa ditawarkan sekarang kepada mitra yang keluar agar adil bagi semua?

### Kasus 3: Valuasi terlalu tinggi (fiktif)

Sebuah usaha rintisan menerima investasi pada post-money Rp 20 miliar saat pendapatannya baru Rp 30 juta per bulan. Delapan belas bulan kemudian pendapatan naik tiga kali, hasil yang bagus, tetapi tidak cukup untuk membenarkan valuasi lebih tinggi. Putaran berikutnya terjadi pada pre-money Rp 12 miliar, memicu anti-dilusi, dan porsi pendiri turun drastis. Kalau putaran pertama dilakukan pada Rp 10 miliar, putaran kedua akan menjadi kenaikan yang merayakan kemajuan.

## 6.14 Kesalahan Umum

- **Menghitung dengan persentase, bukan lembar.** Kesalahan menumpuk diam-diam.
- **Mengabaikan option pool di pre-money.** Harga efektif lebih rendah daripada yang tampak.
- **Menjumlahkan dilusi.** Dilusi dikalikan.
- **Mengejar valuasi tertinggi.** Menyiapkan down round.
- **Menumpuk instrumen konversi tanpa simulasi.**
- **Membagi saham tanpa vesting.**
- **Menganggap nilai di atas kertas sebagai uang.**
- **Mencampur sekunder dan primer.**
- **Janji saham lisan.**
- **Memakai dokumen hukum asing tanpa penyesuaian.**

## Rangkuman

1. Valuasi dalam pendanaan adalah harga yang dirundingkan; rumus menguji kewajaran, bukan menemukan kebenaran.
2. Harga per saham = pre-money dibagi saham terdilusi penuh; saham baru = investasi dibagi harga.
3. Pool yang dibentuk di dalam pre-money ditanggung pemegang lama.
4. Dilusi antar putaran dikalikan, dan nilai bagian naik hanya bila kenaikan nilai melampaui dilusi / (1 - dilusi).
5. Down round bisa memicu klausul anti-dilusi.
6. Instrumen konversi menunda valuasi; cap dan diskon menentukan harga, dan definisinya harus tertulis dengan contoh.
7. Pakai beberapa metode valuasi dan laporkan rentang.
8. Vesting dan percakapan jujur antar pendiri melindungi cap table.

## Glosarium

- **Agio**: selisih harga penerbitan saham di atas nominal.
- **Cap table**: daftar pemegang saham dan hak atas saham beserta porsinya.
- **Cliff**: masa awal vesting sebelum ada saham yang menjadi hak penuh.
- **Down round**: putaran dengan harga per saham lebih rendah daripada sebelumnya.
- **Option pool**: saham yang dicadangkan untuk karyawan.
- **Penjualan sekunder**: pemegang lama menjual sahamnya.
- **Penerbitan primer**: perusahaan menerbitkan saham baru.
- **SAFE**: perjanjian hak atas saham di masa depan.
- **Terdilusi penuh**: menghitung semua saham dan hak yang bisa menjadi saham.
- **Valuation cap**: batas valuasi untuk menghitung harga konversi.

## Soal Latihan

### A. Konsep

1. Mengapa valuasi tahap awal lebih banyak ditentukan perundingan daripada rumus?
2. Jelaskan option pool shuffle dan siapa yang dirugikan.
3. Mengapa tiga putaran dengan dilusi 20% tidak menyisakan 40% porsi?
4. Apa bedanya penjualan primer dan sekunder bagi kas perusahaan?
5. Mengapa vesting melindungi pendiri yang tetap tinggal?

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah.

6. Perusahaan punya 2.000.000 saham. Investasi Rp 1 miliar pada pre-money Rp 4 miliar. Hitung harga per saham, saham baru, dan porsi investor.
7. Data soal 6, tetapi investor meminta pool 12% dari komposisi sesudah putaran, dibentuk di dalam pre-money. Hitung harga per saham dan porsi pemegang lama.
8. Pendiri memegang 50%. Ada dua putaran, masing-masing mendilusi 20% dan 25%. Berapa porsinya? Berapa kenaikan nilai minimum untuk impas pada putaran kedua?
9. Instrumen konversi Rp 500 juta, cap Rp 5 miliar, diskon 20%. Harga per saham putaran berikutnya Rp 8.000. Saham pendiri 1.000.000. Dengan definisi harga cap = cap / saham pendiri, berapa harga konversi dan saham yang diterima? Berapa bila harga putaran hanya Rp 5.500?
10. Pendiri memiliki 480.000 saham dengan vesting 48 bulan dan cliff 12 bulan. Berapa yang ter-vest bila keluar di bulan ke-10 dan ke-30?
11. Nilai exit diperkirakan Rp 80 miliar, investor mengharap 8 kali, porsinya tersisa 70% dari awal. Berapa post-money hari ini, dan porsi awal untuk investasi Rp 1,4 miliar?

### C. Kasus

12. Dua tawaran untuk Studio Kanvas: X memberi Rp 600 juta pada pre-money Rp 4 miliar dengan pool 15% di pre-money. Y memberi Rp 600 juta pada pre-money Rp 3,4 miliar tanpa pool. Hitung porsi pendiri gabungan pada masing-masing dan beri rekomendasi.
13. Pak Hasan ingin memberi 10% usaha kepada seorang kepala produksi agar tidak pindah, secara lisan. Tulis saran maksimum 300 kata.

## Tugas Lapangan: Cap Table Hidup

1. Susun cap table satu usaha yang kamu kenal, dalam lembar atau porsi. Untuk usaha keluarga tanpa saham, tulis siapa merasa memiliki apa, lalu tandai yang tidak punya dokumen.
2. Simulasikan satu putaran dengan dan tanpa pool.
3. Hitung tiga metode valuasi dan laporkan rentang dengan asumsi.
4. Untuk pendiri atau anggota keluarga yang bekerja, tulis usulan aturan kontribusi dan keluar.
5. Jangan mengubah dokumen resmi apa pun tanpa notaris dan persetujuan semua pihak.

Kirim file dan ringkasanmu kepada Claude sebagai dosen untuk dibahas.

## Bacaan Lanjutan

- Brad Feld dan Jason Mendelson, *Venture Deals*. Bab tentang cap table dan konversi.
- Aswath Damodaran, *The Little Book of Valuation*.
- Noam Wasserman, *The Founder's Dilemmas*. Soal pembagian saham pendiri.
- Mike Moyer, *Slicing Pie*. Pendekatan pembagian dinamis.

Bab berikutnya membuka dokumen tempat angka dan hak ini ditulis: term sheet.
