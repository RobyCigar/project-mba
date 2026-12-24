# Bab 6. Persediaan

> C07 Operations Management. Lanjutan bab 5. Siapkan spreadsheet, timbangan, dan waktu satu sore untuk menghitung isi gudang. Semua angka contoh adalah angka ilustrasi terpisah, kecuali yang disebut berasal dari data Januari 2027 Pelita Jaya.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan mengapa persediaan ada, apa jenisnya, dan berapa biaya memilikinya.
2. Membuat catatan stok yang bisa dipercaya dengan kartu stok dan cycle counting.
3. Mengelompokkan bahan dengan klasifikasi ABC dan menyesuaikannya dengan risiko.
4. Menghitung EOQ, total biaya persediaan, dan menilai tawaran diskon jumlah.
5. Menghitung reorder point dan safety stock, termasuk saat lead time tidak pasti.
6. Memilih sistem pengisian ulang yang cocok untuk usaha kecil dan membaca perputaran persediaan.

Kalau di akhir bab kamu bisa menjawab "bahan apa yang harus dipesan minggu ini, berapa banyak, dan mengapa", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Baca 6.1 sampai 6.3, lalu hitung stok fisik sekali sebelum membaca lanjutannya. Rumus di bagian tengah bab paling mudah dipahami kalau kamu ketik sendiri di spreadsheet dan mengubah-ubah angkanya. Alokasikan dua minggu.

Rumus di sini memberi titik awal, bukan keputusan akhir. Pertimbangan kas, ruang, api, dan kedaluwarsa bisa mengalahkan hasil hitungan.

## 6.1 Mengapa Persediaan Ada

**Persediaan** (inventory) adalah barang yang disimpan untuk dipakai atau dijual nanti. Kalau semua pasokan datang tepat saat dibutuhkan dan semua pelanggan memesan jauh hari, tidak ada yang perlu disimpan. Dunia tidak begitu, sehingga persediaan menjadi penyangga.

| Fungsi | Penjelasan | Contoh |
|---|---|---|
| Cycle stock | Stok akibat membeli atau membuat dalam jumlah sekali jalan | Beli parafin 600 kg sekaligus |
| Safety stock | Cadangan untuk ketidakpastian | Parafin ekstra kalau kiriman telat |
| Anticipation stock | Disiapkan untuk lonjakan yang sudah diperkirakan | Stok lilin sebelum hari besar |
| Pipeline stock | Sedang dalam perjalanan dari pemasok | Pesanan yang belum tiba |
| Decoupling stock | Memisahkan dua langkah supaya tidak saling menghentikan | Lilin jadi menunggu dikemas |

Jenis menurut tahapnya:

- **Bahan baku**: parafin, sumbu, pewarna, pewangi, kemasan.
- **Barang dalam proses** (work in process, WIP): lilin yang sedang dingin atau menunggu dikemas.
- **Barang jadi**: lilin siap kirim.
- **Barang pendukung** (maintenance, repair, operations atau MRO): sarung tangan, lakban, suku cadang panci.

Di bab 3 kamu sudah mengenal Little's Law, yang menghubungkan jumlah WIP dengan waktu lewat. Di bab ini fokus kita pada bahan baku dan barang jadi.

### Dua sisi persediaan

Persediaan terasa seperti rasa aman, tetapi ia adalah uang yang sedang tidur di rak. Parafin di gudang tidak bisa dipakai membayar listrik. Di sisi lain, kehabisan parafin berarti produksi berhenti, orang menganggur, dan pesanan telat. Mengelola persediaan adalah menyeimbangkan dua risiko itu, dan keduanya punya biaya.

Persediaan yang besar juga menutupi masalah. Kalau pemasok sering telat atau banyak cacat, stok tebal membuat kamu tidak merasakannya. Pemikiran lean menyebut kelebihan persediaan sebagai salah satu pemborosan, yang akan dibahas di bab 9. Jangan diartikan "nol stok". Untuk usaha yang pemasoknya tidak pasti, menurunkan stok sebelum memperbaiki penyebabnya hanya memindahkan masalah ke lantai produksi.

## 6.2 Biaya Persediaan

Ada tiga kelompok biaya.

### Biaya pesan (ordering cost atau setup cost)

Biaya yang timbul **setiap kali** memesan, tidak tergantung jumlahnya: waktu menelepon dan menawar, ongkos kirim per perjalanan, waktu menerima dan memeriksa, administrasi pembayaran. Kalau kamu membuat barang sendiri, padanannya adalah biaya setup, seperti membersihkan panci saat ganti warna (lihat bab 1).

### Biaya simpan (holding cost atau carrying cost)

Biaya yang membesar sesuai jumlah dan lama disimpan:

- Modal yang tertahan (bunga pinjaman, atau hasil yang seharusnya bisa didapat dari uang itu).
- Ruang, rak, listrik.
- Kerusakan, penyusutan bahan, warna pudar, pewangi menguap.
- Asuransi dan pengamanan.
- Risiko usang: model kemasan berubah, permintaan bergeser.

Biaya simpan biasanya dinyatakan sebagai persentase nilai barang per tahun. Untuk latihan kita pakai 20%, angka ilustrasi. Perkirakan angkamu sendiri dari bunga, ruang, dan kerusakan yang nyata.

### Biaya kehabisan (stockout cost)

Penjualan hilang, pelanggan pindah, produksi berhenti, pembelian darurat dengan harga lebih mahal. Biaya ini paling sulit diukur dan paling sering diabaikan.

## 6.3 Catatan Stok yang Bisa Dipercaya

Semua rumus di bab ini sia-sia kalau kamu tidak tahu berapa stokmu. Banyak usaha kecil menjawab "kayaknya masih banyak", lalu kehabisan sumbu di hari tersibuk.

### Kartu stok

Setiap bahan punya satu kartu, di buku atau spreadsheet.

| Tanggal | Keterangan | Masuk (kg) | Keluar (kg) | Sisa (kg) | Paraf |
|---|---|---|---|---|---|
| 2/1 | Saldo awal | | | 350 | |
| 3/1 | Produksi batch 11 | | 25 | 325 | |
| 5/1 | Terima dari pemasok | 600 | | 925 | |

Aturan supaya kartu tetap jujur:

1. Catat saat barang bergerak, bukan di akhir minggu.
2. Tulis satuan secara konsisten. Jangan mencampur "karung" dan "kg" tanpa keterangan isi karung.
3. Satu tempat penyimpanan untuk satu bahan.
4. Sisa potongan dan lilin yang dilelehkan ulang dicatat sebagai bahan masuk kembali.

### Stock opname dan cycle counting

**Stock opname** adalah menghitung seluruh stok fisik sekaligus. Akurat, tetapi menghentikan kerja. **Cycle counting** adalah menghitung sebagian bahan secara bergiliran, misalnya bahan terpenting tiap minggu dan bahan lain tiap bulan. Selisih ditemukan lebih cepat dan penyebabnya lebih mudah diingat.

Ketika ada selisih, tanyakan mengapa: lupa catat, takaran nyata beda dari resep, tumpah, salah satuan, atau hilang. Selisih yang berulang adalah data, bukan sekadar angka yang diperbaiki. Ukur **akurasi catatan**: persentase bahan yang selisihnya di bawah batas yang kamu tetapkan, misalnya 2%.

### FIFO

**First in, first out** (FIFO) berarti bahan yang datang lebih dulu dipakai lebih dulu. Tulis tanggal terima di setiap karung dan botol, dan letakkan yang lama di depan. Pewangi dan pewarna bisa menurun mutunya, jadi cek anjuran pemasok tentang cara dan masa simpan. FIFO sebagai metode penilaian biaya di akuntansi adalah hal berbeda, yang dibahas di C01.

### Cara memulai dari nol

Kalau belum ada catatan sama sekali, jangan mencoba merapikan semuanya dalam satu akhir pekan. Urutan yang realistis:

1. Buat daftar bahan dan satuan hitungnya. Sepakati, misalnya, parafin dalam kg, sumbu dalam gulung, dan kardus dalam lembar.
2. Beri setiap bahan satu tempat dengan label.
3. Hitung saldo awal bersama orang yang biasa mengambil bahan, supaya ia merasa ikut memiliki catatannya.
4. Jalankan kartu stok untuk lima bahan terpenting saja selama dua minggu.
5. Cocokkan tiap minggu. Kalau sudah tertib, tambah bahan lain.

Ada satu hal khas produksi lilin: pemakaian bahan bisa dihitung dua cara. Cara pertama mencatat apa yang diambil dari gudang. Cara kedua menghitung dari hasil produksi dikali resep. Kalau keduanya jauh berbeda, ada takaran yang tidak sesuai resep, tumpahan, atau catatan yang terlewat. Contoh ilustrasi terpisah: minggu ini dibuat 2.000 batang masing-masing 50 gram, sehingga secara resep terpakai 100 kg bahan lilin, sedangkan kartu stok menunjukkan 108 kg keluar. Selisih 8 kg atau 8% perlu dicari penjelasannya. Sebagian mungkin sisa di panci yang bisa dipakai lagi, sebagian lagi mungkin lilin yang lebih berat dari standar.

Pemeriksaan silang ini sekaligus menguji resep yang ada di kepala ayah. Takaran yang diucapkan dan takaran yang dilakukan sering berbeda, dan selisih stok memperlihatkannya tanpa harus menuduh siapa pun.

## 6.4 Klasifikasi ABC

Tidak semua bahan layak dikelola sama ketatnya. **Klasifikasi ABC** mengelompokkan bahan menurut **nilai pemakaian tahunan**, yaitu jumlah pemakaian setahun dikali harga satuan. Logikanya sama dengan Pareto di bab 5.

Contoh ilustrasi terpisah:

| Bahan | Nilai pakai setahun (Rp) | Persen | Kumulatif | Kelas |
|---|---|---|---|---|
| Parafin | 150.000.000 | 60,0% | 60,0% | A |
| Kemasan kardus | 24.000.000 | 9,6% | 69,6% | A |
| Pewangi | 21.000.000 | 8,4% | 78,0% | A |
| Stearin | 18.000.000 | 7,2% | 85,2% | B |
| Sumbu | 15.000.000 | 6,0% | 91,2% | B |
| Plastik bungkus | 9.000.000 | 3,6% | 94,8% | B |
| Pewarna | 7.500.000 | 3,0% | 97,8% | C |
| Label | 3.000.000 | 1,2% | 99,0% | C |
| Lakban | 1.500.000 | 0,6% | 99,6% | C |
| Sarung tangan | 1.000.000 | 0,4% | 100,0% | C |

Total nilai pakai Rp 250.000.000. Tiga bahan pertama (30% dari jumlah item) mewakili 78% nilai. Ambang 80% dan 95% hanya kebiasaan, sesuaikan dengan keadaanmu.

### Nilai bukan satu-satunya ukuran

Lihat pewarna dan sumbu. Nilainya kecil, tetapi tanpa keduanya tidak ada lilin yang bisa dibuat. Karena itu tambahkan penilaian **kekritisan**: apa yang terjadi kalau habis, seberapa lama mendapat gantinya, dan apakah ada pemasok lain.

| Kelas nilai dan kekritisan | Cara kelola |
|---|---|
| A | Catat tiap gerak, hitung tiap minggu, pesan sering dalam jumlah terukur, safety stock dihitung |
| B | Hitung dua mingguan atau bulanan, reorder point sederhana |
| C, tidak kritis | Sistem dua wadah, stok agak longgar |
| C tetapi kritis (pewarna khusus, sumbu ukuran khusus) | Safety stock tebal karena murah disimpan dan mahal kalau habis |

Pemilihan dan penilaian pemasok, termasuk risiko bergantung pada satu pemasok, dibahas di bab 7.

### Menyusun ABC di spreadsheet

Caranya singkat dan bisa selesai dalam satu sore:

1. Buat kolom nama bahan, pemakaian setahun, satuan, dan harga per satuan.
2. Kalikan pemakaian dengan harga untuk mendapat nilai pakai.
3. Urutkan dari terbesar ke terkecil.
4. Hitung persen tiap bahan dan persen kumulatifnya.
5. Beri kelas, lalu tambahkan kolom kekritisan (tinggi, sedang, rendah) yang diisi bersama orang produksi.

Kalau belum punya data setahun, pakai pemakaian tiga bulan terakhir dikali empat dan tulis bahwa itu perkiraan. Hati-hati kalau tiga bulan itu kebetulan musim sepi atau musim ramai. Perbarui kelasnya sekali atau dua kali setahun, dan juga setiap ada produk baru. Pewangi yang sekarang kelas B bisa menjadi kelas A begitu lini lilin aroma dibuka.

## 6.5 EOQ: Berapa Banyak Sekali Pesan

Membeli banyak sekaligus mengurangi jumlah pesanan, tetapi menambah stok rata-rata. **Economic order quantity** (EOQ) adalah jumlah pesanan yang membuat jumlah biaya pesan dan biaya simpan paling kecil. Rumus klasiknya dikaitkan dengan Ford W. Harris yang menerbitkannya pada 1913.

### Membangun rumusnya

Misalkan D adalah permintaan setahun, S biaya per pesanan, H biaya simpan per unit per tahun, dan Q jumlah sekali pesan.

```
Jumlah pesanan per tahun = D / Q
Biaya pesan setahun      = (D / Q) x S
Stok rata-rata           = Q / 2
Biaya simpan setahun     = (Q / 2) x H
Total biaya              = (D / Q) x S + (Q / 2) x H
```

Stok rata-rata Q/2 karena stok turun dari Q ke nol secara merata, lalu diisi lagi. Grafiknya berbentuk gigi gergaji. Biaya pesan turun saat Q membesar, biaya simpan naik. Totalnya paling rendah ketika keduanya sama besar, yang menghasilkan:

```
EOQ = akar(2 x D x S / H)
```

### Contoh parafin

Angka ilustrasi terpisah: D = 6.000 kg per tahun, S = Rp 150.000 per pesanan, harga Rp 25.000 per kg, biaya simpan 20% per tahun sehingga H = Rp 5.000 per kg per tahun.

```
EOQ = akar(2 x 6.000 x 150.000 / 5.000) = akar(360.000) = 600 kg
Pesanan per tahun = 6.000 / 600 = 10 kali
Biaya pesan       = 10 x 150.000 = Rp 1.500.000
Biaya simpan      = 300 x 5.000 = Rp 1.500.000
Total             = Rp 3.000.000 per tahun
Jarak antar pesan = 300 hari kerja / 10 = 30 hari kerja
```

### Seberapa sensitif

| Q (kg) | Biaya pesan (Rp) | Biaya simpan (Rp) | Total (Rp) |
|---|---|---|---|
| 200 | 4.500.000 | 500.000 | 5.000.000 |
| 400 | 2.250.000 | 1.000.000 | 3.250.000 |
| 600 | 1.500.000 | 1.500.000 | 3.000.000 |
| 800 | 1.125.000 | 2.000.000 | 3.125.000 |
| 1.000 | 900.000 | 2.500.000 | 3.400.000 |

Kurvanya landai di sekitar titik optimum. Memesan 800 kg hanya menambah Rp 125.000. Artinya kamu boleh membulatkan ke ukuran karung, muatan kendaraan, atau jadwal pemasok tanpa banyak rugi. Sebaliknya, memesan jauh terlalu kecil (200 kg) mahal.

Ini juga berarti perkiraan yang agak meleset pada D, S, atau H tidak terlalu merusak hasil, karena mereka berada di bawah akar. Kalau permintaan naik empat kali, EOQ hanya naik dua kali.

### Asumsi EOQ

EOQ menganggap permintaan rata dan diketahui, lead time tetap, seluruh pesanan datang sekaligus, harga tidak berubah menurut jumlah, dan tidak ada kehabisan. Pabrik lilin dengan permintaan musiman melanggar asumsi pertama. Gunakan EOQ untuk bahan yang pemakaiannya relatif stabil, atau hitung terpisah untuk musim ramai dan musim sepi. Perencanaan jumlah produksi dari ramalan permintaan dibahas di bab 8.

## 6.6 Diskon Jumlah

Pemasok menawarkan harga lebih murah untuk pembelian besar. Jangan hanya melihat harga. Bandingkan **total biaya tahunan**, yang sekarang mencakup harga beli:

```
Total = D x harga + (D / Q) x S + (Q / 2) x H
H     = 20% x harga
```

Tawaran ilustrasi terpisah:

| Jumlah per pesanan | Harga per kg (Rp) |
|---|---|
| Di bawah 1.000 kg | 25.000 |
| 1.000 sampai 1.999 kg | 24.250 |
| 2.000 kg atau lebih | 23.750 |

Langkahnya: untuk setiap tingkat harga, hitung EOQ-nya. Kalau EOQ lebih kecil daripada batas minimum tingkat itu, pakai batas minimumnya. Lalu bandingkan total.

| Q (kg) | Harga beli setahun (Rp) | Biaya pesan (Rp) | Biaya simpan (Rp) | Total (Rp) |
|---|---|---|---|---|
| 600 | 150.000.000 | 1.500.000 | 1.500.000 | 153.000.000 |
| 1.000 | 145.500.000 | 900.000 | 2.425.000 | 148.825.000 |
| 2.000 | 142.500.000 | 450.000 | 4.750.000 | 147.700.000 |

Secara hitungan 2.000 kg termurah. Tetapi sebelum setuju, periksa:

- **Kas**: 2.000 kg berarti membayar Rp 47.500.000 sekaligus, dibanding Rp 15.000.000 untuk 600 kg. Apakah kas cukup? Usaha yang untung pun bisa kehabisan kas (C01).
- **Ruang dan api**: parafin mudah terbakar. Menyimpan banyak menambah beban kebakaran dan perlu tempat jauh dari sumber panas. Lihat bab 9 dan tanyakan pihak yang berwenang tentang keamanan penyimpanan.
- **Selisih**: penghematan 2.000 kg dibanding 1.000 kg hanya sekitar Rp 1.125.000 per tahun, untuk stok dua kali lebih besar.
- **Risiko**: kalau mutu parafin ternyata buruk, kamu terjebak dengan jumlah besar.

Banyak pemilik akan wajar memilih 1.000 kg. Jawaban "termurah di atas kertas" bukan selalu jawaban terbaik.

### Mengisi angka D, S, dan H

Rumusnya mudah, yang sulit adalah mendapatkan angkanya. Berikut cara yang cukup untuk usaha kecil.

**D, permintaan setahun.** Ambil dari kartu stok atau catatan pembelian, atau hitung dari rencana produksi dikali resep. Sisihkan dulu bahan yang dibeli untuk pesanan sekali saja.

**S, biaya per pesanan.** Jumlahkan hanya biaya yang benar-benar bertambah setiap kali memesan: ongkos kirim atau bensin, waktu orang yang menelepon, menjemput, menerima, dan memeriksa. Contoh ilustrasi terpisah: ongkos kendaraan Rp 100.000 ditambah dua jam kerja x Rp 25.000 menghasilkan S = Rp 150.000. Gaji tetap yang tidak berubah dengan jumlah pesanan perlu dipikirkan jujur: kalau waktunya memang longgar, biaya tambahannya kecil.

**H, biaya simpan per satuan per tahun.** Pecah menjadi komponennya.

| Komponen (angka ilustrasi) | Persen nilai per tahun |
|---|---|
| Modal tertahan | 12% |
| Ruang dan penanganan | 5% |
| Kerusakan dan susut | 2% |
| Asuransi dan pengamanan | 1% |
| Total | 20% |

Angka modal tertahan bisa didekati dengan bunga pinjaman yang kamu bayar atau hasil yang kamu korbankan. Cara menilai biaya modal lebih dalam ada di C03.

Karena semua angka ini perkiraan, hitung EOQ dua kali, sekali dengan asumsi rendah dan sekali dengan asumsi tinggi. Contoh: kalau S bisa Rp 100.000 sampai Rp 200.000 pada D = 6.000 dan H = Rp 5.000, EOQ bergerak dari sekitar 490 sampai 693 kg. Memesan 600 kg masuk akal di seluruh rentang itu, jadi kamu tidak perlu berdebat soal angka persisnya.

## 6.7 Kapan Memesan: Reorder Point

EOQ menjawab "berapa". **Reorder point** (ROP) menjawab "kapan": level stok yang memicu pesanan baru.

**Lead time** adalah waktu dari memesan sampai barang siap dipakai. Sertakan waktu konfirmasi, pengiriman, dan pemeriksaan.

```
ROP = permintaan selama lead time + safety stock
```

Kalau pemakaian dan lead time benar-benar pasti, safety stock tidak perlu. Contoh ilustrasi terpisah: pemakaian 20 kg per hari (6.000 kg per 300 hari kerja), lead time 6 hari.

```
Permintaan selama lead time = 20 x 6 = 120 kg
```

Saat sisa stok 120 kg, pesan. Kiriman tiba tepat saat stok habis. Kenyataannya pemakaian naik turun dan pemasok kadang telat, sehingga perlu cadangan.

### Posisi persediaan

Yang dibandingkan dengan ROP bukan hanya stok di rak, melainkan **posisi persediaan**: stok di tangan, ditambah yang sedang dipesan, dikurangi yang sudah dijanjikan. Kalau lupa, kamu akan memesan dua kali.

## 6.8 Safety Stock

### Metode sederhana

Kalau data belum ada, pakai selisih antara skenario buruk dan rata-rata:

```
Safety stock = (pemakaian harian tertinggi x lead time terpanjang)
               - (pemakaian rata-rata x lead time rata-rata)
```

Contoh: tertinggi 30 kg per hari, lead time terpanjang 10 hari, rata-rata 20 kg dan 6 hari. Hasilnya (30 x 10) - (20 x 6) = 180 kg. Cara ini mudah tetapi cenderung boros, karena mengandaikan dua hal terburuk terjadi bersamaan.

### Metode statistik

Kalau kamu punya catatan pemakaian harian, hitung rata-rata dan **standar deviasi** (ukuran sebaran data di sekitar rata-rata). Untuk permintaan yang berubah dan lead time tetap:

```
Safety stock = z x sigma_d x akar(L)
ROP          = d x L + safety stock
```

d adalah rata-rata pemakaian harian, sigma_d standar deviasinya, L lead time dalam hari, dan z angka yang ditentukan **service level**, yaitu peluang tidak kehabisan dalam satu siklus pemesanan.

| Service level | z | Safety stock contoh (kg) |
|---|---|---|
| 90% | 1,28 | 15,7 |
| 95% | 1,65 | 20,2 |
| 98% | 2,05 | 25,1 |
| 99% | 2,33 | 28,5 |

Contoh di tabel memakai sigma_d = 5 kg dan L = 6 hari.

```
Safety stock = 1,65 x 5 x akar(6) = 20,2 kg, dibulatkan 21 kg
ROP          = 120 + 21 = 141 kg
```

Perhatikan bahwa naik dari 90% ke 99% hampir menggandakan cadangan. Kepastian mutlak tidak ada dan makin mahal. Pilih service level per bahan: tinggi untuk bahan kritis, sedang untuk yang mudah dicari penggantinya.

Ada satu catatan: service level per siklus berbeda dengan **fill rate**, yaitu persentase permintaan yang terpenuhi dari stok. Dengan 95% per siklus, fill rate biasanya lebih tinggi daripada 95%, karena saat kehabisan hanya sebagian kecil yang kurang.

### Kalau lead time juga tidak pasti

Ini sering terjadi pada usaha kecil. Gabungkan dua sumber ketidakpastian:

```
sigma_total  = akar( L x sigma_d^2 + d^2 x sigma_L^2 )
Safety stock = z x sigma_total
```

Dengan d = 20, sigma_d = 5, L = 6, dan sigma_L = 2 hari:

```
sigma_total  = akar(6 x 25 + 400 x 4) = akar(1.750) = 41,8 kg
Safety stock = 1,65 x 41,8 = 69 kg
ROP          = 120 + 69 = 189 kg
```

Perhatikan loncatannya, dari 21 kg menjadi 69 kg. Ketidakpastian pemasok jauh lebih mahal daripada ketidakpastian pemakaian di contoh ini. Jadi sebelum menumpuk stok, pertimbangkan memperbaiki pemasok: sepakati jadwal kirim, pesan lebih awal, atau cari pemasok kedua.

### Membaca hasil safety stock dengan akal sehat

Metode statistik mengandaikan pemakaian harian menyebar kira-kira simetris di sekitar rata-rata dan tidak ada tren. Kalau pemakaian melonjak karena musim atau satu pesanan besar, standar deviasi dari data setahun tidak mewakili minggu itu. Tiga kebiasaan membantu:

1. Hitung angka terpisah untuk musim ramai dan musim biasa, lalu ganti ROP pada tanggal yang ditetapkan di kalender.
2. Pesanan besar yang sudah diketahui tidak dimasukkan ke safety stock. Tambahkan langsung ke kebutuhan dan pesan khusus untuknya.
3. Setiap kali hampir kehabisan atau benar kehabisan, catat apa yang terjadi. Dua atau tiga kejadian dengan sebab sama adalah alasan mengubah aturan.

Data pemakaian juga bisa menipu ketika stok sempat kosong. Hari tanpa parafin mencatat pemakaian nol, padahal kebutuhannya ada. Tandai hari seperti itu dan jangan ikut dihitung dalam rata-rata, supaya cadanganmu tidak mengecil justru karena pernah kehabisan.

## 6.9 Sistem Pengisian Ulang

| Sistem | Cara kerja | Cocok untuk |
|---|---|---|
| Continuous review | Stok dipantau terus. Saat mencapai ROP, pesan sejumlah tetap | Bahan A dengan catatan rapi |
| Periodic review | Cek tiap periode tetap, pesan sampai level target | Banyak bahan dari satu pemasok |
| Two-bin | Dua wadah. Saat wadah pertama kosong, pesan, lalu pakai wadah kedua | Bahan C, misalnya label dan lakban |

### Periodic review

Karena stok hanya dicek tiap R hari, cadangan harus menutup periode review ditambah lead time:

```
Level target = d x (R + L) + z x sigma_d x akar(R + L)
Jumlah pesan = level target - posisi persediaan
```

Dengan R = 7, L = 6, d = 20, sigma_d = 5, z = 1,65:

```
Level target = 20 x 13 + 1,65 x 5 x akar(13) = 260 + 29,7, dibulatkan 290 kg
```

Kalau saat dicek posisi persediaan 110 kg, pesan 180 kg. Sistem ini lebih mudah dijalankan karena ada jadwal tetap, misalnya setiap Senin pagi, tetapi butuh cadangan lebih banyak.

### Two-bin di Pelita Jaya

Dua kaleng pewarna untuk tiap warna utama. Kaleng cadangan diberi label "kalau dibuka, langsung pesan". Isi kaleng cadangan dihitung cukup untuk lead time ditambah sedikit lebih. Cara ini tidak butuh spreadsheet dan bisa dijalankan siapa saja, sehingga ilmu "kapan harus pesan" tidak lagi hanya ada di kepala Pak Hasan.

### Kartu pesan

Untuk setiap bahan tulis satu kartu: nama bahan, spesifikasi, pemasok dan kontaknya, lead time, ROP, jumlah pesan, dan siapa penanggung jawab. Kartu ini bagian dari buku SOP (bab 4).

### Contoh terpandu: aturan pesan untuk tiga bahan

Tujuan akhirnya bukan rumus, melainkan selembar aturan yang bisa dijalankan orang lain. Berikut contoh ilustrasi terpisah untuk tiga bahan dengan perlakuan berbeda.

**Parafin (kelas A).** Memakai hasil 6.5 dan 6.8: jumlah pesan 600 kg, ROP 189 kg karena lead time pemasok tidak stabil. Stok maksimum secara teori adalah cadangan ditambah satu pesanan, yaitu 69 + 600 = 669 kg. Angka ini perlu dicocokkan dengan ruang aman yang tersedia.

**Kardus (kelas A, tidak berbahaya disimpan selama kering).** Pemakaian 10 lembar per hari, standar deviasi 4, lead time 5 hari, D = 3.000 lembar per tahun, S = Rp 50.000, H = Rp 800.

```
EOQ          = akar(2 x 3.000 x 50.000 / 800) = 612 lembar
Dibulatkan   = 600 lembar (12 ikat isi 50)
Safety stock = 1,65 x 4 x akar(5) = 14,8, dibulatkan 15 lembar
ROP          = 10 x 5 + 15 = 65 lembar
```

**Label (kelas C).** Pemakaian sekitar 120 per hari dan lead time 7 hari, sehingga kebutuhan selama menunggu 840 label. Dengan sistem dua wadah, wadah cadangan diisi 1.200 label. Tidak perlu kartu stok harian.

Lalu rangkum dalam satu tabel yang ditempel di gudang.

| Bahan | Pesan kalau | Pesan sebanyak | Penanggung jawab | Dicek |
|---|---|---|---|---|
| Parafin | Posisi stok 189 kg atau kurang | 600 kg | Dina | Setiap hari produksi |
| Kardus | Posisi stok 105 lembar atau kurang | 600 lembar | Karyawan kemas | Senin dan Kamis |
| Label | Wadah cadangan dibuka | 2.400 label | Karyawan kemas | Saat wadah dibuka |

Perhatikan kolom "Dicek". Kalau kardus hanya dicek Senin dan Kamis, stok bisa turun di bawah ROP beberapa hari sebelum ketahuan. Jarak antar cek harus ikut ditutup oleh cadangan, seperti pada periodic review. Untuk kardus, naikkan titik pesan menjadi sekitar 105 lembar, yaitu menambah kira-kira empat hari pemakaian. Rumus yang benar dipakai di sistem yang salah tetap menghasilkan kehabisan.

Uji aturan ini dengan satu pertanyaan: kalau Dina dan Pak Hasan pergi seminggu, apakah karyawan bisa memesan dengan benar? Kalau belum, apa yang kurang, apakah nomor pemasok, batas uang yang boleh dipakai, atau cara memeriksa barang datang?

### Menyiapkan stok sebelum musim ramai

Kalau permintaan puncak melebihi kemampuan produksi per bulan, sebagian harus dibuat lebih dulu. Contoh ilustrasi terpisah dengan kapasitas 4.500 batang per bulan (cara menghitung kapasitas ada di bab 3).

| Bulan | Permintaan | Produksi | Stok akhir |
|---|---|---|---|
| Ke-1 | 3.000 | 4.000 | 1.000 |
| Ke-2 | 3.000 | 4.500 | 2.500 |
| Ke-3 | 4.000 | 4.500 | 3.000 |
| Ke-4 (puncak) | 7.500 | 4.500 | 0 |

Bulan puncak kekurangan 3.000 batang, yang harus sudah ada di gudang pada akhir bulan ketiga. Produksi tambahan dilakukan sedekat mungkin dengan puncak supaya stok tidak lama disimpan, sehingga bulan kedua dan ketiga diisi penuh dulu dan sisanya di bulan pertama.

Kalau biaya lilin Rp 3.500 per batang dan biaya simpan 20% per tahun, biaya simpan per batang per bulan sekitar Rp 58.

```
Batang-bulan disimpan = 1.000 + 2.500 + 3.000 = 6.500
Biaya simpan          = 6.500 x (3.500 x 20% / 12) = sekitar Rp 379.000
Kas tertahan di puncak = 3.000 x 3.500 = Rp 10.500.000
```

Biaya simpannya kecil dibanding kas yang tertahan, dan dibanding risiko kehilangan penjualan 3.000 batang. Yang perlu disiapkan justru uang untuk membeli bahan beberapa bulan lebih awal, ruang yang sejuk dan aman, dan keyakinan bahwa produk yang dibuat memang akan laku. Utamakan menimbun warna dan ukuran standar, bukan pesanan khusus yang belum pasti. Kedalaman soal ramalan dan jadwal produksi ada di bab 8.

Rencana ini juga memakai safety stock secara terpisah. Stok antisipasi disiapkan untuk lonjakan yang sudah kamu duga, sedangkan safety stock untuk kejutan di atas dugaan itu. Kalau keduanya dicampur, kamu tidak tahu apakah cadangan sudah terpakai.

## 6.10 Barang Jadi Musiman

Untuk barang yang hanya laku pada satu musim, EOQ tidak cocok. Kalau dibuat terlalu banyak, sisanya dijual murah atau dilelehkan. Kalau terlalu sedikit, keuntungan hilang. Masalah ini disebut **newsvendor problem** (penjual koran).

```
Cu = keuntungan hilang per unit kekurangan = harga jual - biaya
Co = rugi per unit kelebihan                = biaya - nilai sisa
Critical ratio = Cu / (Cu + Co)
```

Buat sampai peluang permintaan tidak melebihi jumlah itu mencapai critical ratio.

Contoh ilustrasi terpisah, lilin hias musiman: harga Rp 6.000, biaya Rp 3.500, sisa bisa dilelehkan senilai Rp 2.000.

```
Cu = 6.000 - 3.500 = 2.500
Co = 3.500 - 2.000 = 1.500
Critical ratio = 2.500 / 4.000 = 0,625
```

| Permintaan (batang) | Peluang | Peluang kumulatif |
|---|---|---|
| 1.000 | 0,15 | 0,15 |
| 1.500 | 0,25 | 0,40 |
| 2.000 | 0,30 | 0,70 |
| 2.500 | 0,20 | 0,90 |
| 3.000 | 0,10 | 1,00 |

Kumulatif pertama yang mencapai 0,625 adalah pada 2.000 batang. Produksi 2.000 batang. Peluang-peluang itu adalah perkiraan, jadi catat penjualan tiap musim supaya perkiraan tahun depan lebih baik.

## 6.11 Mengukur Kinerja Persediaan

```
Perputaran persediaan = HPP periode / persediaan rata-rata
Hari persediaan       = persediaan rata-rata / HPP periode x jumlah hari periode
```

Gunakan data baku Pelita Jaya Januari 2027 dari C01 (angka ilustrasi): persediaan awal Rp 45.000.000, akhir Rp 41.000.000, HPP Rp 43.000.000.

```
Persediaan rata-rata = (45.000.000 + 41.000.000) / 2 = Rp 43.000.000
Perputaran sebulan   = 43.000.000 / 43.000.000 = 1,0 kali
Hari persediaan      = 1,0 x 31 = 31 hari
```

Artinya persediaan yang ada rata-rata setara sekitar satu bulan penjualan. Apakah itu baik? Tergantung lead time, musim, dan risiko. Satu bulan data juga belum cukup, apalagi usaha musiman. Lacak tiap bulan dan bandingkan dengan diri sendiri. Pisahkan juga bahan baku, WIP, dan barang jadi, karena angka gabungan bisa menyembunyikan satu jenis yang menumpuk.

Ukuran lain yang berguna:

- **Jumlah kejadian kehabisan** per bulan.
- **Stok mati** (dead stock): bahan atau barang yang tidak bergerak selama, misalnya, enam bulan.
- **Akurasi catatan stok**.

Jangan mengejar perputaran setinggi mungkin. Perputaran sangat tinggi dengan produksi yang sering berhenti bukan prestasi.

### Persediaan dan kas

Setiap rupiah di rak adalah rupiah yang tidak ada di rekening. Kalau hari persediaan Pelita Jaya bisa turun dari 31 menjadi 25 hari tanpa menambah kehabisan, dengan HPP sebulan Rp 43.000.000 persediaan rata-rata turun menjadi sekitar:

```
43.000.000 x 25 / 31 = Rp 34.677.000
Kas yang terbebas    = 43.000.000 - 34.677.000 = sekitar Rp 8.300.000
```

Ini hitungan andaian, bukan janji. Kas itu hanya terbebas sekali, lalu penghematan berikutnya berupa biaya simpan. Turunkan stok pada bahan yang memang berlebih, bukan dipangkas rata. Memangkas semua bahan sepuluh persen biasanya membuat bahan kritis habis, sementara stok mati tetap utuh.

### Stok mati

Untuk barang yang tidak bergerak berbulan-bulan, pilih satu tindakan: dipakai di produk lain, dijual dengan potongan, dikembalikan ke pemasok kalau boleh, atau dibuang dengan cara yang aman. Uang yang sudah keluar untuk membelinya tidak kembali hanya karena barangnya disimpan terus. Catat juga mengapa barang itu menumpuk, misalnya salah pesan, pesanan batal, atau membeli karena diskon, supaya tidak terulang.

## 6.12 Persediaan di Luar Gudang

Di Studio Kanvas (fiktif) hampir tidak ada barang fisik, tetapi gagasannya tetap berguna. Pekerjaan yang setengah jadi adalah semacam persediaan: sudah menyerap waktu dan uang, belum menghasilkan apa-apa, dan bisa usang kalau kebutuhan klien berubah. Lisensi software yang dibayar tetapi tidak dipakai dan kredit komputasi yang kedaluwarsa juga bentuk uang tidur. Cek syarat dan harga layanan yang terbaru karena bisa berubah. Waktu tim tidak bisa disimpan: jam yang menganggur hari ini tidak bisa dipakai besok. Karena itu usaha jasa mengelola kapasitas dan antrean, yang dibahas di bab 10.

## 6.13 Contoh Perusahaan

### Toyota dan just-in-time

**Just-in-time** adalah gagasan bahwa bahan datang dan barang dibuat saat dibutuhkan, dikaitkan dengan sistem produksi Toyota dan alat **kanban**. Kekuatannya bergantung pada pemasok yang andal, permintaan yang diratakan, dan mutu yang stabil. Gempa dan tsunami Jepang pada 2011 mengganggu pasokan banyak produsen, termasuk Toyota, dan sesudahnya Toyota dikenal menimbang ulang cadangan untuk komponen tertentu seperti semikonduktor. Pelajarannya: stok tipis hemat, tetapi rapuh terhadap gangguan besar.

### Pandemi 2020

Di awal pandemi COVID-19, banyak rumah tangga membeli tisu, masker, dan cairan pembersih sekaligus sehingga rak kosong. Pasokan tidak secepat itu menyesuaikan. Kenaikan kecil di ujung pelanggan bisa membesar ke arah pemasok, yang disebut **bullwhip effect**. Pembahasan rantai pasok ada di bab 7.

### Toko bahan kue (fiktif)

Toko Manis (fiktif) menghitung ABC dan menemukan bahwa 60% rak diisi barang yang jarang laku. Pemiliknya mengurangi variasi dan memperbanyak stok barang yang cepat habis. Total nilai stok turun, kejadian kehabisan juga turun.

## Menulis Kebijakan Persediaan Satu Halaman

Setelah hitungan selesai, rangkum dalam satu halaman yang bisa dibaca ayahmu dan karyawan. Isinya cukup enam hal:

1. **Tujuan.** Misalnya: bahan utama tidak pernah habis saat produksi, dan uang yang tertahan tidak melebihi batas yang disepakati.
2. **Daftar bahan** dengan kelas ABC dan tanda kritis.
3. **Aturan pesan** tiap bahan: titik pesan, jumlah, pemasok utama, dan cadangan.
4. **Wewenang.** Siapa boleh memesan, sampai nilai berapa tanpa persetujuan, dan siapa yang memutuskan kalau pemasok menawarkan diskon besar.
5. **Pencatatan.** Kartu stok, jadwal hitung, dan batas selisih yang harus dijelaskan.
6. **Tinjauan.** Kapan angka diperbarui, misalnya sebelum musim ramai dan setiap tiga bulan.

Contoh kalimat kebijakan untuk Pelita Jaya (fiktif, angka ilustrasi):

> Parafin dipesan 600 kg saat posisi stok mencapai 189 kg. Karyawan produksi mencatat pemakaian setiap batch. Dina memesan; pembelian di atas satu kali pesanan normal dibicarakan dulu dengan Pak Hasan. Angka ditinjau sebelum musim ramai.

Perhatikan soal wewenang. Di usaha keluarga, keputusan beli sering menjadi wilayah yang paling sensitif, karena di situ ada pengalaman puluhan tahun dan hubungan pribadi dengan pemasok. Jangan mengambil alih sekaligus. Mulai dengan ikut mencatat alasan setiap pembelian ayahmu: mengapa sekarang, mengapa sebanyak itu, apa yang ia perhatikan. Sering ada pertimbangan yang tidak ada di rumus, misalnya pemasok libur menjelang hari raya atau jalan yang sulit dilalui saat hujan. Masukkan pertimbangan itu ke dalam lead time dan jadwal, lalu aturan yang lahir adalah aturan bersama.

Setelah berjalan tiga bulan, bandingkan: berapa kali kehabisan, berapa nilai stok rata-rata, dan berapa selisih catatan. Kalau tidak ada yang membaik, ubah aturannya. Kebijakan persediaan adalah hipotesis yang diuji dengan siklus PDCA dari bab 5.

## Studi Kasus: Parafin Menumpuk, Pewarna Habis

> Kasus fiktif, angka ilustrasi terpisah.

Seminggu sebelum hari besar, produksi lilin merah Pelita Jaya berhenti dua hari karena pewarna merah habis. Di gudang yang sama ada parafin untuk tiga bulan, dibeli sekaligus karena pemasok memberi potongan 3%.

Data yang dikumpulkan Dina: pemakaian pewarna merah rata-rata 0,4 kg per hari kerja, standar deviasi 0,15 kg, lead time pemasok rata-rata 8 hari dengan standar deviasi 3 hari. Pewarna dibeli "kalau kelihatan hampir habis".

Pak Hasan berkata, "Biasanya cukup. Kemarin kebetulan saja." Dina menghitung bahwa dengan pemakaian musim ramai 0,7 kg per hari, stok yang "kelihatan hampir habis" sekitar 2 kg hanya cukup kurang dari tiga hari.

Pertanyaan diskusi:

1. Hitung ROP pewarna merah untuk service level 95% dengan data rata-rata.
2. Mengapa ROP dari pemakaian rata-rata tidak cukup untuk musim ramai?
3. Parafin tiga bulan itu hemat 3%. Biaya apa yang tidak dihitung saat memutuskan?
4. Sistem apa yang kamu usulkan agar pemesanan tidak bergantung pada pandangan mata Pak Hasan, dan bagaimana menyampaikannya?

## Pertanyaan yang Sering Muncul

**Saya tidak punya data pemakaian harian. Harus mulai dari mana?** Mulai dari kartu stok dan hitung mingguan. Sambil menunggu, pakai metode sederhana dengan perkiraan yang ditulis sebagai perkiraan. Perbarui setelah dua sampai tiga bulan.

**Apakah rumus ini cocok untuk musim ramai?** Gunakan angka terpisah per musim. Untuk persiapan musiman jauh hari, pendekatan peramalan di bab 8 lebih tepat.

**Bagaimana kalau pemasok hanya jual per karung?** Bulatkan EOQ ke kelipatan karung. Kurva total biaya landai, jadi pembulatan jarang merugikan.

**Siapa yang harus mencatat?** Satu penanggung jawab per bahan dengan satu cadangan. Kalau semua boleh mengambil tanpa mencatat, tidak ada yang bertanggung jawab atas selisih.

## Kesalahan Umum

- Membeli banyak hanya karena diskon tanpa menghitung kas, ruang, dan risiko api.
- Tidak mencatat stok, lalu mengandalkan penglihatan.
- Memesan tanpa memperhitungkan barang yang sedang dalam perjalanan.
- Memakai satu aturan untuk semua bahan.
- Menganggap bahan bernilai kecil tidak penting.
- Memakai lead time yang dijanjikan pemasok, bukan lead time yang benar-benar terjadi.
- Lupa bahwa satuan pada D, H, dan lead time harus konsisten (per tahun atau per hari).
- Menurunkan stok sebelum memperbaiki ketidakpastian pemasok dan mutu.

## Rangkuman

- Persediaan menyangga ketidakpastian, tetapi mengikat kas dan ruang serta bisa menutupi masalah.
- Biaya persediaan terdiri dari biaya pesan, simpan, dan kehabisan.
- Catatan akurat mendahului semua rumus.
- ABC mengatur perhatian menurut nilai, ditambah pertimbangan kekritisan.
- EOQ menyeimbangkan biaya pesan dan simpan. Diskon dinilai dari total biaya serta kas dan risiko.
- ROP adalah permintaan selama lead time ditambah safety stock, dan ketidakpastian lead time bisa membuat cadangan membengkak.
- Untuk barang musiman satu kali, pakai pendekatan newsvendor.

## Glosarium

| Istilah | Arti |
|---|---|
| ABC | Pengelompokan bahan menurut nilai pakai |
| Cycle counting | Menghitung stok bergiliran |
| EOQ | Jumlah pesan yang meminimumkan biaya pesan dan simpan |
| Lead time | Waktu dari memesan sampai siap dipakai |
| Posisi persediaan | Stok di tangan ditambah dalam pesanan dikurangi janji |
| ROP | Level stok pemicu pesanan |
| Safety stock | Cadangan terhadap ketidakpastian |
| Service level | Peluang tidak kehabisan dalam satu siklus |
| Stockout | Kehabisan stok |
| WIP | Barang dalam proses |

## Soal Latihan

### A. Konsep

1. Sebutkan tiga fungsi persediaan dan contohnya di usahamu.
2. Mengapa stok besar bisa menyembunyikan masalah?
3. Mengapa bahan murah bisa tetap perlu dikelola ketat?
4. Apa beda service level per siklus dengan fill rate?
5. Mengapa EOQ kurang cocok untuk lilin musiman?

### B. Hitungan

**B1.** Kemasan: D = 1.200 pak per tahun, S = Rp 80.000, harga Rp 60.000 per pak, biaya simpan 20% per tahun. Hitung EOQ, jumlah pesanan per tahun, dan total biaya pesan dan simpan. Bandingkan dengan kebiasaan memesan 300 pak.

**B2.** Untuk soal B1, pemasok menawarkan Rp 57.000 kalau membeli minimal 300 pak. Hitung total biaya tahunan kedua pilihan, termasuk harga beli. Apa rekomendasimu?

**B3.** Pemakaian sumbu rata-rata 8 gulung per hari, standar deviasi 3, lead time 9 hari tetap, service level 95% (z = 1,65). Hitung safety stock dan ROP.

**B4.** Seperti B3, tetapi lead time punya standar deviasi 1,5 hari. Hitung safety stock baru dan jelaskan perbedaannya.

**B5.** Sebuah usaha punya HPP setahun Rp 360.000.000, persediaan awal Rp 50.000.000, akhir Rp 70.000.000. Hitung perputaran dan hari persediaan (360 hari).

### C. Kasus

**C1.** Selesaikan pertanyaan 1 sampai 4 pada studi kasus pewarna merah.

**C2.** Ayahmu biasa membeli parafin saat "harga sedang bagus", kadang untuk enam bulan. Susun argumen untuk dan menentang, data apa yang harus dikumpulkan, dan aturan sederhana yang kalian bisa sepakati. Jangan mengandaikan harga parafin akan naik atau turun.

## Tugas Lapangan: Gudang Pertama yang Terukur

1. Daftar semua bahan, satuan, dan lokasi. Hitung stok fisik satu kali.
2. Buat kartu stok untuk sekurangnya lima bahan terpenting dan isi selama dua minggu.
3. Perkirakan nilai pakai tahunan dan susun ABC, lalu tandai yang kritis.
4. Untuk dua bahan, kumpulkan lead time nyata dari tiga pesanan terakhir, lalu hitung ROP.
5. Buat kartu pesan dan sistem dua wadah untuk satu bahan kelas C. Masukkan ke buku SOP.
6. Tulis satu halaman: apa yang mengejutkan, berapa selisih catatan dan fisik, dan satu keputusan yang berubah.

Kirim hasilnya kepada Claude sebagai dosen. Kalau angkanya perkiraan, tulis "perkiraan". Jaga kerahasiaan data pemasok dan harga keluarga.

## Bacaan Lanjutan

- Jay Heizer, Barry Render, dan Chuck Munson, *Operations Management*. Bab manajemen persediaan.
- Eliyahu M. Goldratt, *The Goal*. Cerita tentang stok, bottleneck, dan arus.
- Edward A. Silver, David F. Pyke, dan Douglas J. Thomas, *Inventory and Production Management in Supply Chains*. Rujukan lanjutan yang lebih teknis.

Di bab berikutnya kamu akan membahas supply chain dan supplier: memilih, menilai, dan mengurangi ketergantungan pada satu pemasok.
