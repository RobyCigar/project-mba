# Bab 8. Perencanaan Produksi dan Penjadwalan

> C07 Operations Management. Lanjutan bab 7. Siapkan spreadsheet dan catatan penjualan atau pesanan beberapa bulan terakhir. Kalau belum ada, mulai catat sekarang. Semua angka di bab ini adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membuat forecast permintaan sederhana, mengukur kesalahannya, dan mengenali pola musiman.
2. Menyusun rencana agregat dan membandingkan strategi level, chase, dan campuran.
3. Menurunkan rencana itu menjadi jadwal induk produksi mingguan dan menghitung stok yang masih bisa dijanjikan.
4. Memilih ukuran lot dengan mempertimbangkan biaya setup dan biaya simpan.
5. Menghitung kebutuhan bahan dengan MRP sederhana, termasuk kapan harus memesan.
6. Mengurutkan pekerjaan dengan aturan prioritas dan menjaga jadwal tetap realistis.

Kalau di akhir bab kamu bisa menjawab "minggu depan kita membuat apa, berapa, kapan, dan bahan apa yang harus dipesan hari ini", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Alokasikan dua minggu. Kerjakan setiap tabel dengan tanganmu sendiri sebelum melihat hasilnya, lalu pindahkan ke spreadsheet. Spreadsheet sudah cukup untuk pabrik sekecil ini. Perangkat lunak perencanaan produksi bisa menunggu sampai datanya rapi.

Bab ini memakai banyak bahan dari bab sebelumnya: waktu proses (bab 2), kapasitas dan bottleneck (bab 3), persediaan, safety stock, dan reorder point (bab 6), serta lead time pemasok (bab 7).

## 8.1 Dari Menebak ke Merencanakan

Di banyak pabrik kecil, jadwal produksi terbentuk dari siapa yang paling baru menelepon. Pagi membuat lilin putih, siang beralih ke merah karena ada pesanan mendesak, sore ternyata sumbu habis. Semua orang sibuk dan pesanan tetap terlambat.

**Perencanaan produksi** (production planning) memutuskan apa yang dibuat, berapa, dan kapan, dalam jangka menengah. **Penjadwalan** (scheduling) memutuskan urutan dan pembagian kerja dalam jangka pendek. Urutan berpikirnya begini.

```
Forecast dan pesanan
  --> rencana agregat (bulanan, total)
  --> jadwal induk produksi (mingguan, per produk)
  --> kebutuhan bahan (MRP)
  --> jadwal harian dan urutan kerja
  --> catat hasil, bandingkan, perbaiki
```

Setiap tingkat punya jangka waktu berbeda.

| Tingkat | Jangka | Pertanyaan | Penanggung jawab di usaha kecil |
|---|---|---|---|
| Agregat | 3 sampai 12 bulan | Berapa tenaga, lembur, dan stok yang dibutuhkan? | Pemilik dan penerus |
| Jadwal induk | 2 sampai 8 minggu | Produk apa selesai minggu berapa? | Penerus atau kepala produksi |
| Kebutuhan bahan | Sesuai lead time | Apa yang harus dipesan sekarang? | Bagian pembelian |
| Harian | Hari ini sampai seminggu | Siapa mengerjakan apa, urutannya bagaimana? | Kepala produksi |

Make-to-stock, make-to-order, dan assemble-to-order dari bab 1 menentukan apa yang direncanakan. Lilin putih untuk stok direncanakan dari forecast. Lilin custom direncanakan dari pesanan yang sudah masuk.

## 8.2 Forecasting

**Forecast** (perkiraan permintaan) adalah dugaan terstruktur tentang permintaan mendatang. Ada tiga hal yang hampir selalu berlaku: forecast pasti meleset, forecast gabungan lebih akurat daripada per produk, dan forecast dekat lebih akurat daripada yang jauh.

Bedakan **permintaan** dari **penjualan**. Kalau stok kosong dan pelanggan batal, penjualan mencatat nol padahal permintaannya ada. Catat juga pesanan yang ditolak atau tidak terpenuhi.

### Metode kualitatif

Kalau data belum ada, pakai pendapat yang terstruktur: tanya pelanggan besar rencana mereka, minta ayahmu memperkirakan musim ramai, dan bandingkan dengan kalender acara. Tulis tebakan beserta alasannya supaya bisa diperiksa kemudian.

### Metode deret waktu

Metode **time series** memakai data masa lalu. Data contoh, permintaan lilin putih per minggu (angka ilustrasi terpisah):

| Minggu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Batang | 1.000 | 1.100 | 950 | 1.200 | 1.150 | 1.050 | 1.300 | 1.250 |

**Naive forecast**: perkiraan minggu depan sama dengan permintaan minggu ini. Forecast minggu 9 = 1.250. Sederhana dan berguna sebagai pembanding. Metode lain yang lebih rumit harus mengalahkannya.

**Simple moving average**: rata-rata beberapa periode terakhir. Untuk empat minggu:

```
F9 = (1.150 + 1.050 + 1.300 + 1.250) / 4 = 1.187,5
```

**Weighted moving average**: minggu terbaru diberi bobot lebih besar. Dengan bobot 0,5, 0,3, dan 0,2:

```
F9 = 0,5 x 1.250 + 0,3 x 1.300 + 0,2 x 1.050 = 1.225
```

**Exponential smoothing**: forecast baru adalah forecast lama ditambah sebagian dari kesalahannya.

```
F(t+1) = F(t) + alpha x (A(t) - F(t))
```

A adalah permintaan aktual, F forecast, dan alpha angka antara 0 dan 1. Alpha besar cepat bereaksi tetapi mudah terpengaruh kebetulan. Alpha kecil tenang tetapi lambat. Dengan alpha 0,3 dan F1 = 1.000:

| Minggu | Forecast | Aktual | Kesalahan | Forecast berikutnya |
|---|---|---|---|---|
| 1 | 1.000,0 | 1.000 | 0,0 | 1.000,0 |
| 2 | 1.000,0 | 1.100 | 100,0 | 1.030,0 |
| 3 | 1.030,0 | 950 | -80,0 | 1.006,0 |
| 4 | 1.006,0 | 1.200 | 194,0 | 1.064,2 |
| 5 | 1.064,2 | 1.150 | 85,8 | 1.089,9 |
| 6 | 1.089,9 | 1.050 | -39,9 | 1.078,0 |
| 7 | 1.078,0 | 1.300 | 222,0 | 1.144,6 |
| 8 | 1.144,6 | 1.250 | 105,4 | 1.176,2 |

### Mengukur kesalahan

Kesalahan didefinisikan sebagai aktual dikurangi forecast.

| Ukuran | Cara | Arti |
|---|---|---|
| MAD | Rata-rata nilai mutlak kesalahan | Besarnya meleset dalam satuan barang |
| Bias | Rata-rata kesalahan dengan tandanya | Cenderung terlalu rendah (positif) atau terlalu tinggi (negatif) |
| MAPE | Rata-rata persentase kesalahan mutlak terhadap aktual | Meleset dalam persen |

Perbandingan untuk minggu 5 sampai 8:

| Metode | MAD | Bias | MAPE |
|---|---|---|---|
| Naive | 112,5 | 12,5 | 9,3% |
| Moving average 4 minggu | 106,3 | 81,3 | 8,7% |
| Exponential smoothing 0,3 | 113,3 | 93,3 | 9,2% |

Ketiganya hampir sama besar melesetnya, tetapi dua metode perata punya bias positif yang besar. Permintaan sedang cenderung naik, dan metode yang meratakan masa lalu selalu tertinggal di belakang tren. MAD kecil saja tidak cukup. Lihat juga biasnya. Empat titik data juga terlalu sedikit untuk menyimpulkan metode mana yang terbaik, jadi terus catat.

### Pola musiman

Permintaan lilin bisa mengikuti kalender, misalnya hari raya, musim acara, atau kebiasaan daerah. Polanya harus dibuktikan dari datamu. **Indeks musiman** (seasonal index) menyatakan seberapa tinggi suatu musim dibanding rata-rata.

Contoh angka ilustrasi terpisah:

| Kuartal | Tahun 1 | Tahun 2 | Rata-rata | Indeks |
|---|---|---|---|---|
| K1 | 9.000 | 9.900 | 9.450 | 0,90 |
| K2 | 12.000 | 13.200 | 12.600 | 1,20 |
| K3 | 8.000 | 8.800 | 8.400 | 0,80 |
| K4 | 11.000 | 12.100 | 11.550 | 1,10 |

Rata-rata semua kuartal = (9.450 + 12.600 + 8.400 + 11.550) / 4 = 10.500. Indeks K2 = 12.600 / 10.500 = 1,20. Kalau tahun 3 diperkirakan 48.000 batang, rata-rata per kuartal 12.000, sehingga:

```
K1 = 12.000 x 0,90 = 10.800
K2 = 12.000 x 1,20 = 14.400
K3 = 12.000 x 0,80 =  9.600
K4 = 12.000 x 1,10 = 13.200
```

Hari raya yang tanggalnya bergeser di kalender Masehi, seperti Idulfitri atau Imlek, tidak selalu jatuh di bulan yang sama. Cek kalender tahun yang direncanakan, jangan menyalin bulan tahun lalu.

### Menggabungkan angka dengan pengetahuan

Rumus tidak tahu bahwa toko langganan akan membuka cabang atau bahwa ada pesanan acara besar. Mulai dari angka, lalu sesuaikan dengan informasi nyata, dan catat penyesuaiannya. Setelah beberapa bulan, periksa apakah penyesuaian itu memperbaiki atau memperburuk forecast.

## 8.3 Rencana Agregat

**Aggregate planning** merencanakan total produksi, tenaga, dan stok beberapa bulan ke depan, dalam satu satuan gabungan, misalnya batang setara lilin standar. Tujuannya memastikan kapasitas cukup sebelum musim ramai datang.

Cara menyesuaikan kapasitas dengan permintaan: menimbun stok di bulan sepi, lembur, tenaga tambahan, menyerahkan sebagian ke pihak lain, atau memengaruhi permintaan lewat diskon pesanan awal.

| Strategi | Cara | Keuntungan | Kerugian |
|---|---|---|---|
| Level | Produksi sama tiap bulan | Ritme stabil, mutu terjaga | Stok menumpuk, kas terikat |
| Chase | Produksi mengikuti permintaan | Stok kecil | Lembur, tenaga naik turun, mutu rentan |
| Campuran | Gabungan keduanya | Bisa mencari biaya rendah | Perlu dihitung dan dipantau |

### Contoh enam bulan

Angka ilustrasi terpisah. Permintaan: 9.000, 10.000, 12.000, 15.000, 11.000, 9.000, total 66.000. Kapasitas reguler 11.000 batang per bulan. Lembur paling banyak 2.500 batang per bulan dengan tambahan biaya Rp 300 per batang. Biaya simpan Rp 150 per batang stok akhir bulan. Upah reguler sama di semua strategi, jadi tidak ikut dibandingkan.

**Level**, 11.000 per bulan. Dibutuhkan stok awal 2.000 agar bulan 4 dan 5 tidak kekurangan.

| Bulan | Permintaan | Produksi | Stok akhir |
|---|---|---|---|
| 1 | 9.000 | 11.000 | 4.000 |
| 2 | 10.000 | 11.000 | 5.000 |
| 3 | 12.000 | 11.000 | 4.000 |
| 4 | 15.000 | 11.000 | 0 |
| 5 | 11.000 | 11.000 | 0 |
| 6 | 9.000 | 11.000 | 2.000 |

```
Total stok akhir = 4.000 + 5.000 + 4.000 + 0 + 0 + 2.000 = 15.000
Biaya simpan     = 15.000 x 150 = Rp 2.250.000
```

**Chase**, produksi sama dengan permintaan. Bulan 4 butuh 15.000, sedangkan batas dengan lembur 11.000 + 2.500 = 13.500. Rencana ini **tidak layak**. Selain itu, bulan 1, 2, dan 6 punya kapasitas menganggur 5.000 batang yang upahnya tetap dibayar.

**Campuran**, tanpa stok awal: produksi 11.000, 11.000, 11.000, 13.000, 11.000, 9.000.

| Bulan | Permintaan | Produksi | Lembur | Stok akhir |
|---|---|---|---|---|
| 1 | 9.000 | 11.000 | 0 | 2.000 |
| 2 | 10.000 | 11.000 | 0 | 3.000 |
| 3 | 12.000 | 11.000 | 0 | 2.000 |
| 4 | 15.000 | 13.000 | 2.000 | 0 |
| 5 | 11.000 | 11.000 | 0 | 0 |
| 6 | 9.000 | 9.000 | 0 | 0 |

```
Biaya simpan  = 7.000 x 150 = Rp 1.050.000
Biaya lembur  = 2.000 x 300 = Rp   600.000
Total                         Rp 1.650.000
```

Campuran lebih murah daripada level dan tidak butuh stok awal. Catatan jujur: stok akhirnya nol, sedangkan level masih menyisakan 2.000 batang, jadi perbandingan belum sepenuhnya setara. Dalam praktik, tambahkan safety stock (bab 6) dan periksa apakah lembur dengan bahan panas masih aman saat orang sudah lelah (bab 9). Aturan jam kerja dan upah lembur diatur ketentuan ketenagakerjaan, cek aturan terbaru (lihat C11).

Kapasitas 11.000 harus berasal dari bottleneck yang diukur (bab 3), bukan dari perasaan. Kalau bottlenecknya cetakan, lembur orang tidak menambah apa-apa.

## 8.4 Jadwal Induk Produksi

**Master production schedule** (MPS) menyatakan produk apa yang harus selesai, berapa, di minggu mana. MPS adalah janji produksi, jadi angkanya harus bisa dikerjakan.

Contoh angka ilustrasi terpisah untuk lilin putih. Stok awal 600, safety stock 200, lot produksi 1.200.

Aturan hitungnya:

```
Proyeksi stok = stok sebelumnya + MPS - nilai terbesar antara forecast dan pesanan
```

Nilai terbesar dipakai agar pesanan nyata yang melebihi forecast tidak diabaikan. MPS dijadwalkan bila proyeksi stok akan turun di bawah safety stock.

| Minggu | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Forecast | 1.000 | 1.000 | 1.000 | 1.000 |
| Pesanan masuk | 1.100 | 700 | 400 | 100 |
| MPS | 1.200 | 1.200 | 1.200 | 1.200 |
| Proyeksi stok | 700 | 900 | 1.100 | 1.300 |

Proyeksi stok terus naik karena lot 1.200 lebih besar daripada permintaan 1.000. Setelah beberapa minggu satu MPS bisa dilewati. Periksa selalu, jangan mengisi lot otomatis. Coba hitung minggu 5 dengan forecast 1.000 dan tanpa MPS: 1.300 - 1.000 = 300, masih di atas safety stock, jadi tidak perlu produksi.

### Available-to-promise

**Available-to-promise** (ATP) menjawab "berapa yang masih boleh saya janjikan". Untuk periode pertama: stok awal ditambah MPS dikurangi pesanan sampai MPS berikutnya. Untuk periode selanjutnya yang punya MPS: MPS dikurangi pesanan sampai MPS berikutnya.

| Minggu | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| ATP | 700 | 500 | 800 | 1.100 |

Kalau pelanggan minta 1.000 batang minggu depan (minggu 2), gabungan yang tersedia sampai minggu itu 700 + 500 = 1.200, jadi bisa. Tanpa ATP, penjual cenderung menjanjikan barang yang sudah milik pesanan lain. Ini sambungan penjualan dan produksi yang disebut di bab 1. Hati-hati: angka ATP memakai pesanan, bukan forecast, sehingga menjanjikan banyak bisa memakan jatah pelanggan rutin yang belum memesan.

## 8.5 Ukuran Lot

**Lot size** adalah jumlah yang diproduksi atau dipesan sekali jalan. Lot besar mengurangi jumlah **setup** (persiapan atau ganti warna) tetapi menambah stok. Di bab 1 kamu melihat ongkos ganti warna per batang, dan di bab 6 ada EOQ untuk permintaan yang cukup stabil. Kalau kebutuhan tiap minggu naik turun atau sering nol, aturan berikut lebih praktis.

| Aturan | Cara |
|---|---|
| Lot-for-lot (L4L) | Buat persis sebanyak kebutuhan periode itu |
| Fixed order quantity (FOQ) | Selalu buat jumlah tetap |
| Periodic order quantity (POQ) | Sekali buat menutup kebutuhan beberapa periode |
| Jumlah minimum | L4L, tetapi tidak boleh di bawah batas tertentu |

Contoh angka ilustrasi terpisah: kebutuhan lilin merah enam minggu 300, 0, 500, 200, 0, 600. Biaya setup Rp 100.000, biaya simpan Rp 100 per batang per minggu atas stok akhir, stok awal nol.

| Aturan | Produksi per minggu 1 sampai 6 | Setup | Jumlah stok akhir | Total biaya |
|---|---|---|---|---|
| L4L | 300, 0, 500, 200, 0, 600 | 4 | 0 | Rp 400.000 |
| FOQ 800 | 800, 0, 0, 800, 0, 0 | 2 | 2.200 | Rp 420.000 |
| POQ 2 minggu | 300, 0, 700, 0, 0, 600 | 3 | 200 | Rp 320.000 |

Untuk FOQ 800: stok akhir 500, 500, 0, 600, 600, 0. Untuk POQ: minggu 3 menutup minggu 3 dan 4, sehingga tersisa 200 di akhir minggu 3. POQ paling murah pada contoh ini, tetapi hasilnya bergantung pada pola kebutuhan dan angka biaya.

Selain biaya, periksa batas fisik: ukuran panci, jumlah cetakan, ruang simpan, dan apakah lilin berubah mutu kalau disimpan lama. Lot yang ekonomis di spreadsheet tetapi tidak muat di panci bukan pilihan.

## 8.6 MRP Sederhana

**Material requirements planning** (MRP) menghitung bahan apa yang dibutuhkan, berapa, dan kapan harus dipesan, berdasarkan jadwal induk. Pendekatan ini dikembangkan untuk komputer pada 1960-an, antara lain di IBM, dan sering dikaitkan dengan Joseph Orlicky. Logikanya bisa dikerjakan di spreadsheet.

Perbedaan pentingnya dengan reorder point: **permintaan dependen** (dependent demand) seperti sumbu bergantung pada rencana lilin, jadi bisa dihitung, tidak perlu ditebak. **Permintaan independen** seperti lilin jadi harus diperkirakan.

### Bill of materials

**Bill of materials** (BOM) adalah daftar bahan dan jumlahnya untuk membuat satu satuan produk. Contoh angka ilustrasi terpisah, **bukan resep**, per batch 100 batang lilin putih:

| Komponen | Jumlah per batch | Catatan |
|---|---|---|
| Parafin | 8 kg | Termasuk susut |
| Sumbu | 105 buah | Termasuk 5% rusak |
| Kardus isi 25 | 4 buah | Untuk 100 batang baik |

Takaran asli harus datang dari catatan produksi dan SOP (bab 4). BOM yang salah membuat seluruh MRP salah, serapi apa pun tabelnya.

### Dari kebutuhan kotor ke pesanan

Target 1.200 batang baik per minggu dengan cacat sekitar 5% butuh 1.200 / 0,95 = 1.264 batang dicetak. Batch berisi 100, jadi dimulai 13 batch atau 1.300 batang.

```
Parafin per minggu = 13 x 8    = 104 kg
Sumbu per minggu   = 13 x 105  = 1.365 buah
```

Logika tiap periode:

```
Stok proyeksi    = stok sebelumnya + penerimaan - kebutuhan kotor
Kebutuhan bersih = safety stock - (stok sebelumnya + penerimaan terjadwal - kebutuhan kotor),
                   bila hasilnya positif
Pelepasan pesanan = periode penerimaan - lead time
```

**Parafin**: stok awal 250 kg, safety stock 50, lead time 1 minggu, minimum pesan 200 kg.

| Minggu | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Kebutuhan kotor | 104 | 104 | 104 | 104 |
| Penerimaan pesanan | 0 | 200 | 0 | 200 |
| Stok proyeksi | 146 | 242 | 138 | 234 |
| Pesanan dilepas | 200 | 0 | 200 | 0 |

Tanpa pesanan, stok minggu 2 tinggal 42, di bawah safety stock. Jadi penerimaan di minggu 2 harus dipesan di minggu 1.

**Sumbu**: stok awal 3.000, safety stock 500, lead time 2 minggu, pesanan kelipatan 1.000.

| Minggu | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Kebutuhan kotor | 1.365 | 1.365 | 1.365 | 1.365 |
| Penerimaan pesanan | 0 | 1.000 | 1.000 | 1.000 |
| Stok proyeksi | 1.635 | 1.270 | 905 | 540 |

Penerimaan minggu 3 dipesan minggu 1, dan penerimaan minggu 4 dipesan minggu 2. Penerimaan minggu 2 seharusnya dipesan di "minggu 0", yaitu sudah lewat. MRP yang baik menampilkannya sebagai peringatan. Pilihannya: minta pemasok mempercepat, pakai sebagian safety stock (proyeksi minggu 2 tanpa pesanan adalah 270, masih positif, tetapi minggu 3 minus), atau geser produksi. Karena minggu 3 akan kekurangan kalau tidak ada pesanan sama sekali, pesanan harus dibuat hari ini juga.

Kalau di daftar pesanan terbuka (bab 7) sudah ada kiriman yang akan datang, masukkan sebagai **scheduled receipt** agar tidak dipesan dua kali.

### Yang membuat MRP gagal

- Catatan stok tidak cocok dengan fisik. Hitung berkala.
- BOM tidak diperbarui saat takaran atau kemasan berubah.
- Lead time diisi angka janji, bukan kenyataan dari catatan penerimaan.
- Cacat dan susut tidak dimasukkan.
- MRP menganggap kapasitas tak terbatas. Itu harus diperiksa terpisah.

## 8.7 Memeriksa Kapasitas

Sebelum menetapkan MPS, lakukan **rough-cut capacity check**, yaitu pemeriksaan kasar apakah sumber daya paling sempit cukup. Contoh angka ilustrasi terpisah: waktu kerja 420 menit per hari, 6 hari, jadi 2.520 menit per minggu. Bottleneck adalah cetakan, yang satu siklusnya (tuang, dingin, lepas) 215 menit untuk satu set 100 batang, dan tersedia 2 set.

```
Siklus per set per hari   = 1 (siklus kedua 430 menit, melebihi 420)
Kapasitas per hari        = 2 set x 100 = 200 batang
Kapasitas per minggu      = 1.200 batang
Kebutuhan                 = 1.300 batang
Kekurangan                = 100 batang
```

Rencana tidak layak. Pilihannya: perpanjang hari sehingga siklus kedua muat, tambah satu set cetakan, atau kurangi janji. Lebih baik tahu sekarang daripada di hari Sabtu sore. Angka ini tidak sama dengan data bab 2 dan hanya untuk latihan; ukur pabrikmu sendiri.

## 8.8 Urutan Kerja

Kalau beberapa pekerjaan menunggu satu sumber daya, urutannya memengaruhi ketepatan waktu.

| Aturan | Kerjakan lebih dulu | Cenderung baik untuk |
|---|---|---|
| FCFS | Yang datang lebih dulu | Keadilan dan kesederhanaan |
| SPT | Yang waktunya paling pendek | Flow time rata-rata |
| EDD | Yang tenggatnya paling dekat | Keterlambatan maksimum |
| Critical ratio | Rasio sisa waktu terhadap sisa kerja paling kecil | Prioritas yang berubah |

Contoh angka ilustrasi terpisah. Lima pesanan menunggu satu panci, diurutkan sesuai kedatangan.

| Pesanan | Lama (hari) | Tenggat (hari ke) |
|---|---|---|
| A | 4 | 6 |
| B | 2 | 8 |
| C | 3 | 14 |
| D | 1 | 9 |
| E | 5 | 15 |

Waktu selesai dihitung kumulatif. Terlambat = selesai dikurangi tenggat, bila positif.

| Aturan | Urutan | Selesai | Rata-rata flow time | Pesanan terlambat | Rata-rata terlambat |
|---|---|---|---|---|---|
| FCFS | A B C D E | 4, 6, 9, 10, 15 | 8,8 | 1 (D, 1 hari) | 0,2 |
| SPT | D B C A E | 1, 3, 6, 10, 15 | 7,0 | 1 (A, 4 hari) | 0,8 |
| EDD | A B D C E | 4, 6, 7, 10, 15 | 8,4 | 0 | 0 |

SPT memberi flow time terpendek tetapi mengorbankan A yang panjang. EDD memenuhi semua tenggat. Untuk pabrik yang mengejar tepat waktu, mulai dari EDD, lalu periksa pengecualian.

**Critical ratio** = (tenggat - hari sekarang) / sisa hari kerja. Di bawah 1 berarti akan terlambat kalau tidak ada tindakan.

### Urutan warna dan setup

Waktu ganti sering bergantung pada urutan. Berpindah dari warna terang ke gelap biasanya lebih ringan daripada sebaliknya karena sisa warna gelap merusak warna terang. Ini dugaan yang masuk akal, verifikasi di pabrikmu. Contoh angka ilustrasi terpisah, menit pembersihan:

| Dari ke | Putih | Kuning | Merah |
|---|---|---|---|
| Putih | 0 | 10 | 10 |
| Kuning | 30 | 0 | 10 |
| Merah | 60 | 40 | 0 |

Di jam produksi, urutan putih, kuning, merah butuh 10 + 10 = 20 menit, sedangkan merah, kuning, putih butuh 40 + 30 = 70 menit. Tetapi kalau kamu harus kembali ke warna awal tanpa jeda, satu putaran penuh sama-sama 80 menit (20 + 60 dan 70 + 10). Keunggulan urutan terang ke gelap muncul bila pembersihan kembali ke putih bisa dilakukan sebagai pembersihan penutup yang memang sudah terjadwal. Batas utamanya tetap tenggat: jangan menunda pesanan putih yang mendesak demi urutan warna yang rapi.

## 8.9 Menjaga Jadwal Tetap Hidup

Jadwal yang diubah setiap jam sama buruknya dengan tidak punya jadwal. Pakai **time fence** (pagar waktu).

| Rentang | Aturan perubahan |
|---|---|
| Beku, misalnya 3 hari ke depan | Tidak diubah kecuali disetujui pemilik |
| Agak longgar, hari 4 sampai 10 | Boleh ditukar kalau bahan tersedia |
| Terbuka, setelah itu | Bebas disesuaikan |

Pesanan mendadak dijawab dengan pertanyaan: pesanan mana yang akan mundur, dan apakah pelanggannya sudah diberi tahu? Kalau tidak bisa menjawab, pesanan itu belum boleh dijanjikan.

### Papan jadwal

Cukup papan tulis di tempat yang terlihat semua orang.

| Hari | Produk dan jumlah | Penanggung jawab | Bahan siap | Rencana | Hasil baik | Catatan |
|---|---|---|---|---|---|---|
| Senin | Putih 200 | Karyawan 1 | Ya | 200 | | |

Kolom "bahan siap" diperiksa sore sebelumnya. Kolom "hasil baik" diisi setiap sore.

### Ukuran keberhasilan

**Schedule attainment** = jumlah yang selesai sesuai jadwal dibagi jumlah dijadwalkan. Contoh: dijadwalkan 1.200 batang, selesai baik sesuai hari 1.020, maka 85%. Kelebihan di produk lain tidak menutupi kekurangan di produk yang dijanjikan. Lihat juga OTD dari bab 1. Setiap meleset, catat sebabnya (bahan, alat, orang, pesanan sisipan, cacat) dan kumpulkan untuk Pareto (bab 5).

### Rapat mingguan 30 menit

1. Apa yang meleset minggu lalu dan mengapa?
2. Forecast dan pesanan empat minggu ke depan.
3. Kapasitas dan bahan: cukup atau tidak?
4. Keputusan: MPS minggu depan, pesanan bahan, janji ke pelanggan.

Di perusahaan besar, proses bulanan yang menyatukan penjualan, produksi, dan keuangan disebut **sales and operations planning** (S&OP). Rapat singkat di atas adalah versi kecilnya. Libatkan uang di dalamnya: rencana menimbun sebelum musim ramai berarti kas keluar berbulan-bulan sebelum masuk.

## 8.10 Perencanaan di Tim Software

Studio Kanvas (fiktif) juga merencanakan, tetapi lilinnya adalah permintaan klien yang tidak seragam. Forecast berbentuk daftar pekerjaan dan peluang proyek, kapasitasnya jam orang, dan "bahan" yang sering telat adalah keputusan atau akses dari klien. Aturan urutan seperti EDD dan critical ratio tetap berlaku. Yang berbeda adalah ketidakpastian ukuran pekerjaan, sehingga rencana dibuat pendek dan sering ditinjau. Antrian, Kanban, dan batas pekerjaan berjalan dibahas di bab 10.

## 8.11 Contoh Terpandu: Satu Siklus Perencanaan

Sekarang rangkai semua alat untuk satu minggu. Dina (fiktif) merencanakan tiga produk. Semua angka ilustrasi terpisah dan tidak bersambung dengan contoh sebelumnya.

### Langkah 1: kumpulkan permintaan

| Produk | Forecast minggu depan | Pesanan masuk | Stok jadi | Safety stock | Cara memenuhi |
|---|---|---|---|---|---|
| Putih | 800 | 650 | 300 | 200 | Untuk stok |
| Merah | 200 | 350 | 100 | 50 | Untuk stok |
| Custom | tidak diperkirakan | 150 | 0 | 0 | Sesuai pesanan |

Untuk tiap produk pakai nilai terbesar antara forecast dan pesanan. Putih 800, merah 350, custom 150.

### Langkah 2: hitung yang harus dibuat

```
Kebutuhan produksi = permintaan + safety stock - stok jadi
Putih  = 800 + 200 - 300 = 700
Merah  = 350 +  50 - 100 = 300
Custom = 150 +   0 -   0 = 150
Total batang baik        = 1.150
```

Dengan batch 100 dan cacat sekitar 5%: putih 700 / 0,95 = 737, jadi 8 batch. Merah 300 / 0,95 = 316, jadi 4 batch. Custom 150 / 0,95 = 158, jadi 2 batch. Total 14 batch. Pembulatan ke batch penuh membuat hasil lebih banyak daripada kebutuhan. Untuk putih dan merah kelebihan itu masuk stok. Untuk custom, kelebihan bisa tidak laku, jadi pertimbangkan batch setengah kalau cetakan dan mutu memungkinkan, atau masukkan biaya kelebihan ke harga.

### Langkah 3: periksa kapasitas

Misalkan hasil pengukuran menunjukkan bottleneck mampu 3 batch per hari, enam hari kerja, jadi 18 batch per minggu. Kebutuhan 14 batch, utilisasi 14 / 18 = 78%. Masih ada ruang untuk ganti warna, gangguan, dan satu pesanan sisipan. Jangan merencanakan 100%, karena satu gangguan kecil langsung menggeser semua jadwal. Hubungan antara utilisasi tinggi dan antrean panjang dibahas di bab 3 dan bab 10.

### Langkah 4: periksa bahan

Dari BOM 8 kg parafin per batch: 14 x 8 = 112 kg. Sumbu 14 x 105 = 1.470 buah. Bandingkan dengan stok fisik yang dihitung hari ini, bukan angka di ingatan. Pewarna merah diperiksa terpisah karena hanya dipakai empat batch, dan bahan kecil seperti ini paling sering terlupa.

### Langkah 5: urutkan dan jadwalkan

| Hari | Rencana batch | Catatan |
|---|---|---|
| Senin | Putih, putih, putih | Siapkan sumbu merah untuk Rabu |
| Selasa | Putih, putih, putih | |
| Rabu | Putih, putih, merah | Ganti warna di akhir hari putih |
| Kamis | Merah, merah, merah | |
| Jumat | Custom, custom | Kirim merah yang sudah ditunggu |
| Sabtu | Cadangan | Untuk cacat, gangguan, atau sisipan |

Sebelum disahkan, periksa tenggat. Kalau 350 pesanan merah harus dikirim Rabu, jadwal ini gagal walaupun kapasitasnya cukup, dan merah harus digeser ke depan. Urutan warna yang hemat tidak boleh mengalahkan janji.

### Langkah 6: tutup minggu

Di akhir minggu Dina mencatat 14 batch dijadwalkan, 13 selesai sesuai hari, satu mundur karena cetakan rusak.

```
Schedule attainment = 13 / 14 = 92,9%
Forecast putih 800, permintaan nyata 870, kesalahan = +70
```

Ia menambahkan satu baris ke daftar sebab meleset (alat) dan memperbarui forecast. Siklus berikutnya dimulai dari angka yang sedikit lebih baik. Perencanaan yang baik tidak diukur dari tepatnya tebakan pertama, tetapi dari cepatnya kamu tahu bahwa tebakan itu meleset.

## 8.12 Stok Penyangga dan Ketidakpastian

Rencana disusun di atas tebakan, jadi perlu bantalan. Ada tiga jenis bantalan, dan ketiganya berbiaya.

| Bantalan | Bentuk | Biaya | Cocok untuk |
|---|---|---|---|
| Stok | Lilin jadi atau bahan lebih | Uang terikat, ruang, mutu bisa turun | Produk standar yang laku rutin |
| Kapasitas | Waktu kosong yang disengaja, orang yang bisa membantu | Alat dan orang tidak terpakai penuh | Pesanan tidak menentu |
| Waktu | Tenggat janji lebih longgar | Pelanggan bisa memilih pemasok lain | Produk custom |

Cara menghitung safety stock ada di bab 6. Yang perlu diperhatikan di sini: makin besar kesalahan forecast dan makin tidak tentu lead time, makin besar bantalan yang dibutuhkan. Memperbaiki forecast atau mempercepat proses sama artinya dengan mengurangi stok yang harus disimpan.

Kalau bantalan tidak diputuskan dengan sadar, ia tetap ada dalam bentuk lain, yaitu lembur dadakan, pelanggan yang menunggu, dan pemilik yang tidak pernah libur.

### Kalau kapasitas tetap tidak cukup

Saat permintaan melebihi kapasitas, seseorang akan tidak terlayani. Tentukan lebih dulu siapa yang didahulukan, dengan dasar yang bisa dijelaskan: janji yang sudah dibuat, pelanggan rutin, dan margin per menit bottleneck (bab 1 dan bab 3). Beri tahu yang tertunda secepat mungkin dengan tanggal baru yang realistis. Kabar buruk yang datang dua minggu sebelumnya masih bisa ditangani pelanggan. Kabar yang sama di hari pengiriman merusak kepercayaan.

### Data minimum

Kamu tidak perlu sistem besar. Lima catatan ini cukup untuk menjalankan seluruh bab:

1. Pesanan masuk: tanggal, pelanggan, produk, jumlah, tanggal diminta.
2. Hasil produksi harian: jumlah dicetak dan jumlah baik.
3. Stok jadi dan stok bahan, dihitung pada hari yang sama tiap minggu.
4. Pesanan bahan yang belum datang.
5. Sebab setiap jadwal yang meleset.

Tunjuk satu orang untuk tiap catatan. Catatan tanpa pemilik berhenti diisi pada minggu ketiga.

## 8.13 Contoh Perusahaan dan Pertanyaan yang Sering Muncul

### Toyota dan perataan produksi

Sistem produksi Toyota dikenal memakai **heijunka**, yaitu meratakan volume dan campuran produksi. Alih-alih membuat satu jenis terus-menerus lalu berganti ke jenis lain dalam porsi besar, produksi dibuat dalam porsi kecil yang berulang. Cara ini hanya masuk akal kalau waktu ganti sudah pendek. Pelajaran untuk pabrik kecil: pendekkan dulu waktu ganti warna, baru kecilkan lot. Kalau urutannya dibalik, waktu produksi habis untuk membersihkan panci. Gagasan lean di balik ini dibahas di bab 9.

### Pertanyaan yang sering muncul

**Datanya baru tiga minggu, apakah sudah bisa forecast?** Bisa, dengan cara paling sederhana dan kejujuran bahwa ketidakpastiannya besar. Gunakan naive atau rata-rata, tambahkan informasi dari pelanggan, dan simpan bantalan. Indeks musiman membutuhkan data yang mencakup musim yang sama setidaknya sekali, lebih baik beberapa kali.

**Bagaimana kalau hampir semua pesanan custom?** Forecast per produk tidak banyak berguna. Perkirakan beban total, misalnya jumlah batch per minggu, siapkan bahan umum dari forecast itu, dan jadwalkan produk spesifik setelah pesanan pasti.

**Perlukah membeli perangkat lunak MRP?** Belum, selama produk dan bahan masih sedikit. Perangkat lunak tidak memperbaiki stok yang salah catat atau BOM yang belum ditulis. Pertimbangkan setelah spreadsheet dipakai rutin beberapa bulan dan terasa menjadi hambatan.

**Siapa yang boleh mengubah jadwal?** Satu orang untuk rentang beku. Kalau semua orang boleh menyisipkan pesanan, urutan ditentukan oleh suara yang paling keras. Sepakati ini dengan ayahmu sejak awal, termasuk apa yang terjadi kalau pelanggan lama meneleponnya langsung: pesanan tetap dicatat di daftar yang sama sebelum dijanjikan.

**Kalau jadwal hampir selalu meleset, apakah perencanaan sia-sia?** Tidak. Catatan sebab meleset memberi tahu masalah mana yang paling sering mengganggu. Tanpa rencana, kamu tidak punya pembanding untuk melihatnya. Kalau attainment rendah berbulan-bulan, periksa apakah rencananya melebihi kapasitas nyata. Rencana yang jujur dan lebih kecil lebih berguna daripada rencana ambisius yang tidak dipercaya siapa pun.

## Studi Kasus: Menghadapi Musim Ramai Pelita Jaya

> Kasus fiktif, angka ilustrasi terpisah.

Tahun lalu Pelita Jaya kewalahan menjelang musim ramai: lembur sampai malam, sumbu habis di tengah jalan, dua pesanan dikirim terlambat, dan cacat naik. Pak Hasan berkata, "Musim ramai memang begitu." Dina ingin mencoba merencanakan.

Data yang ia kumpulkan: perkiraan permintaan tiga bulan 11.000, 14.000, 9.000. Kapasitas reguler 11.000 per bulan, lembur maksimum 2.500. Stok lilin jadi saat ini 500. Lead time sumbu 2 minggu, tetapi pemasok pernah 4 minggu menjelang musim ramai.

Perhitungan awal: total permintaan 34.000, sedangkan produksi reguler tiga bulan 33.000 ditambah stok 500 menghasilkan 33.500. Puncak bulan 2 sebesar 14.000 melebihi batas 13.500.

Dina menyusun tiga pilihan:

1. Produksi 11.000 di bulan 1 (stok akhir 500), 13.500 di bulan 2 (stok akhir 0), dan 9.000 di bulan 3.
2. Sebelum musim ramai, produksi lebih pada bulan sebelumnya untuk menambah stok awal.
3. Tawarkan diskon kecil ke pelanggan yang mau menerima pesanan lebih awal di bulan 1.

Pilihan 1 secara angka menutup permintaan, tetapi menyisakan nol cadangan dan memakai lembur penuh. Satu hari gangguan berarti terlambat. Ia memilih gabungan 2 dan 3, memesan sumbu empat minggu lebih awal, dan membekukan jadwal tiga hari.

Pertanyaan diskusi: informasi apa yang harus diperiksa sebelum memilih pilihan 2? Bagaimana dampaknya pada kas? Apa yang kamu katakan kepada Pak Hasan supaya rencana ini tidak terasa meremehkan pengalamannya?

## Kesalahan Umum

- Memakai data penjualan sebagai permintaan padahal banyak pesanan ditolak.
- Menganggap forecast sebagai target atau sebagai kepastian.
- Hanya melihat MAD tanpa bias.
- Membuat rencana yang melebihi kapasitas bottleneck.
- Memakai rata-rata bulanan untuk musim yang puncaknya terkumpul di dua minggu.
- MRP dengan catatan stok dan BOM yang tidak akurat.
- Lupa lead time, sehingga pesanan bahan baru dibuat saat bahan habis.
- Memperbesar lot demi efisiensi sementara produk lain kosong.
- Mengubah jadwal setiap ada telepon tanpa menyebut siapa yang mundur.

## Rangkuman

Perencanaan bergerak dari forecast ke rencana agregat, jadwal induk, kebutuhan bahan, lalu jadwal harian. Forecast harus diukur kesalahan dan biasnya. Rencana agregat membandingkan level, chase, dan campuran terhadap biaya dan kapasitas. MPS dan ATP menjaga janji ke pelanggan tetap masuk akal. Ukuran lot menyeimbangkan setup dan stok. MRP menurunkan jadwal menjadi pesanan bahan dengan memperhitungkan lead time, dan hanya sebaik data yang masuk. Urutan kerja dipilih sesuai prioritas usaha, lalu dijaga dengan pagar waktu dan tinjauan rutin.

## Glosarium

| Istilah | Arti |
|---|---|
| Forecast | Perkiraan permintaan mendatang |
| Moving average | Rata-rata beberapa periode terakhir |
| Exponential smoothing | Forecast lama dikoreksi sebagian kesalahannya |
| MAD, bias, MAPE | Ukuran kesalahan forecast |
| Indeks musiman | Tingkat suatu musim dibanding rata-rata |
| Aggregate planning | Rencana total produksi, tenaga, dan stok jangka menengah |
| MPS | Jadwal induk: produk, jumlah, dan minggu |
| ATP | Jumlah yang masih bisa dijanjikan |
| Lot size | Jumlah sekali produksi atau pesan |
| BOM | Daftar bahan per satuan produk |
| MRP | Perhitungan kebutuhan bahan dan waktu pesan |
| Scheduled receipt | Kiriman yang sudah dipesan dan akan datang |
| Rough-cut capacity check | Pemeriksaan kasar kapasitas |
| Time fence | Batas waktu aturan perubahan jadwal |
| Schedule attainment | Persentase jadwal yang tercapai |
| S&OP | Perencanaan gabungan penjualan dan operasi |

## Soal Latihan

### A. Konsep

**A1.** Mengapa permintaan berbeda dari penjualan, dan apa akibatnya pada forecast?

**A2.** Apa arti bias positif yang terus muncul?

**A3.** Sebutkan kelebihan dan kekurangan strategi level dan chase.

**A4.** Apa beda permintaan dependen dan independen?

**A5.** Mengapa MRP saja tidak menjamin jadwal bisa dikerjakan?

### B. Hitungan

Semua angka ilustrasi terpisah.

**B1.** Permintaan lima minggu: 400, 450, 420, 480, 500. Hitung forecast minggu 6 dengan moving average 3 minggu dan dengan exponential smoothing alpha 0,4 (F1 = 400).

**B2.** Forecast 100, 120, 110, 130 dan aktual 110, 115, 130, 125. Hitung MAD, bias, dan MAPE.

**B3.** Permintaan empat bulan 800, 1.000, 1.400, 800. Kapasitas reguler 1.000, lembur maksimum 400 dengan tambahan Rp 500 per unit, simpan Rp 200 per unit stok akhir, stok awal 0. Hitung biaya rencana produksi 1.000, 1.000, 1.200, 800.

**B4.** Stok sumbu 2.000, safety stock 300, lead time 1 minggu, pesanan kelipatan 500. Kebutuhan kotor empat minggu: 900, 900, 1.200, 900. Susun tabel MRP.

**B5.** Pesanan (lama, tenggat): P (3, 5), Q (1, 2), R (4, 12), S (2, 6), datang berurutan P, Q, R, S. Bandingkan FCFS, SPT, dan EDD untuk rata-rata flow time dan jumlah pesanan terlambat.

### C. Kasus

**C1.** Pelanggan besar meminta 3.000 batang tambahan dalam 10 hari di tengah musim ramai. Kapasitas sudah terisi penuh. Susun pertanyaan yang harus dijawab dan pilihan yang bisa ditawarkan.

**C2.** Ayahmu berkata, "Jadwal tidak perlu, saya sudah hafal." Bagaimana kamu memulai perencanaan tanpa membuatnya merasa digantikan?

## Tugas Lapangan: Empat Minggu Merencanakan

> Mulai kecil, satu produk utama. Libatkan ayahmu dan karyawan. Jangan menambah lembur atau mengubah cara memanaskan bahan demi mengejar angka jadwal.

1. Catat permintaan mingguan, termasuk pesanan yang ditolak atau mundur.
2. Buat forecast empat minggu dengan dua metode, lalu tulis penyesuaian berdasarkan informasi nyata.
3. Susun MPS empat minggu dan periksa kapasitas bottleneck.
4. Buat BOM dari takaran asli di buku SOP, lalu MRP untuk tiga bahan utama.
5. Pasang papan jadwal, jalankan dengan pagar waktu tiga hari.
6. Setiap minggu hitung schedule attainment, MAD, bias, dan catat sebab meleset.

Di akhir minggu keempat, tulis satu halaman: apa yang meleset, apakah penyebabnya forecast, bahan, atau kapasitas, dan satu perubahan untuk bulan depan. Kirim kepada Claude sebagai dosen. Sertakan juga foto papan jadwal dan satu komentar dari karyawan tentang apa yang paling membantu dan apa yang paling merepotkan, karena rencana yang tidak mau dipakai orang lantai produksi tidak akan bertahan.

## Bacaan Lanjutan

- Rob Hyndman dan George Athanasopoulos, *Forecasting: Principles and Practice*.
- Thomas Vollmann dan rekan, *Manufacturing Planning and Control for Supply Chain Management*.
- Jay Heizer, Barry Render, dan Chuck Munson, *Operations Management*.
- Eliyahu M. Goldratt, *The Goal*.
