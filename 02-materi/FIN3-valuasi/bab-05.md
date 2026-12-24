# Bab 5. Metode Pembanding: Multiple dan Kelemahannya

> FIN3 Valuasi Bisnis, bab 5. C03 bab 10 sudah mengenalkan multiple dan daftar masalahnya secara singkat. Bab ini tidak mengulang pengenalan itu panjang-panjang. Di sini kamu belajar menyusun sendiri satu analisis pembanding dari awal: memilih pembanding, menyamakan definisi, memilih ukuran, membaca sebaran, menjembatani ke nilai ekuitas, dan memeriksa apakah hasilnya masuk akal dibandingkan DCF di bab 3. Diskon untuk usaha kecil dibahas di bab 7, sedangkan skenario dan uji tuntas di bab 8. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi, bukan harga pasar dan bukan saran investasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan multiple sebagai cara meminjam penilaian orang lain, beserta asumsi yang ikut terpinjam.
2. Memasangkan setiap multiple dengan ukuran yang tepat, yaitu nilai usaha atau nilai pemilik.
3. Menyusun daftar pembanding dengan alasan masuk dan keluar yang tertulis.
4. Menyamakan definisi laba sebelum membandingkan.
5. Membaca median, sebaran, dan pencilan tanpa memilih angka yang paling menyenangkan.
6. Menjembatani nilai usaha ke nilai pemilik dan menjelaskan selisih antar multiple.
7. Menguji hasil multiple terhadap DCF dan menyatakan kapan multiple tidak layak dipakai.

## Cara Belajar Bab Ini

Sediakan sembilan jam: empat jam membaca sambil menghitung ulang di spreadsheet, dua jam soal, tiga jam tugas lapangan. Buat satu lembar kerja dengan kolom penjualan, laba usaha, penyusutan, laba bersih, utang, kas, dan nilai. Kalau kamu biasa mendelegasikan hitungan kepada orang lain atau alat AI, bab ini justru meminta kamu memeriksa sendiri definisinya. Alat bisa mengalikan dengan benar angka yang definisinya salah.

Pegang satu kalimat selama membaca: multiple bukan jawaban, multiple adalah pertanyaan yang diringkas menjadi satu angka.

## 5.1 Apa yang Sebenarnya Dilakukan Multiple

Saat menaksir harga rumah, orang bertanya berapa harga per meter rumah di sekitarnya, lalu mengalikan dengan luas rumahnya. Valuasi dengan pembanding melakukan hal yang sama. Cari usaha serupa yang nilainya diketahui, hitung nilainya per satu rupiah ukuran tertentu (laba, penjualan, nilai buku), lalu kalikan dengan ukuran usahamu.

```
Multiple pembanding = Nilai pembanding / Ukuran pembanding
Taksiran nilaimu    = Multiple terpilih x Ukuran usahamu
```

Kelihatannya sederhana, dan itulah daya tariknya sekaligus bahayanya. Harga per meter rumah cukup stabil karena rumah di satu jalan memang mirip. Dua usaha yang sama-sama membuat lilin bisa sangat berbeda: satu menjual ke hotel dengan kontrak tahunan, satu lagi menjual musiman ke toko dekat rumah. Satu dipegang tiga karyawan terlatih, satu lagi hanya pemiliknya yang tahu takaran.

### Multiple adalah DCF yang dipadatkan

Ingat dari bab 3 bahwa nilai arus kas yang tumbuh tetap selamanya adalah:

```
Nilai = Arus kas tahun depan / (tingkat diskonto - pertumbuhan)
```

Kalau kedua sisi dibagi arus kas tahun depan, muncul sebuah multiple:

```
Nilai / Arus kas tahun depan = 1 / (r - g)
```

Dengan tingkat diskonto 22% dan pertumbuhan jangka panjang 4%, asumsi bersama mata kuliah ini untuk Pelita Jaya, multiple arus kas bebas jangka panjang adalah 1 / (0,22 - 0,04) = 5,56 kali. Ubah r menjadi 18% dan multiple menjadi 7,14 kali. Ubah g menjadi 8% selamanya (asumsi yang hampir pasti terlalu berani) dan multiple menjadi 7,14 kali juga, karena r - g sama-sama 14%.

Artinya, setiap multiple menyimpan jawaban atas tiga pertanyaan yang tidak diucapkan:

- Seberapa berisiko arus kasnya (r)?
- Seberapa cepat ia akan tumbuh (g)?
- Berapa bagian laba yang benar-benar menjadi kas?

Pertanyaan ketiga muncul karena multiple biasanya dipakai pada laba, bukan arus kas. Dua usaha dengan laba sama tetapi kebutuhan modal kerja berbeda layak diberi multiple berbeda. Usaha yang harus menambah piutang dan persediaan besar setiap kali tumbuh menyisakan kas lebih sedikit dari tiap rupiah laba.

### Meminjam harga berarti meminjam asumsi

Bila kamu mengambil multiple 4 kali dari usaha lain, kamu sedang mengatakan bahwa risiko, pertumbuhan, dan konversi kas usahamu sama dengan usaha itu. Kalau kalimat itu terdengar ganjil saat diucapkan, multiple 4 kali juga ganjil.

## 5.2 Jenis Multiple dan Pasangannya

### Dua kelompok yang tidak boleh tertukar

Ada multiple untuk **nilai usaha** (enterprise value, EV), yaitu nilai seluruh operasi sebelum dibagi antara pemberi pinjaman dan pemilik. Ada multiple untuk **nilai ekuitas**, yaitu bagian pemilik saja.

Aturan pasangannya:

- Kalau pembilangnya EV, penyebutnya harus ukuran **sebelum bunga**: penjualan, EBITDA, laba usaha (EBIT).
- Kalau pembilangnya nilai ekuitas, penyebutnya harus ukuran **setelah bunga**: laba bersih, nilai buku ekuitas.

Mencampur keduanya menghasilkan angka yang tidak berarti. Nilai ekuitas dibagi EBITDA membuat usaha yang berutang banyak tampak murah, padahal ia hanya sudah menyerahkan sebagian nilainya kepada bank.

| Multiple | Nilai | Ukuran | Cocok bila | Rawan bila |
|---|---|---|---|---|
| EV/Penjualan | EV | Penjualan | Laba belum stabil | Margin antar usaha berbeda jauh |
| EV/EBITDA | EV | Laba sebelum bunga, pajak, penyusutan | Struktur utang berbeda | Kebutuhan alat baru besar |
| EV/EBIT | EV | Laba usaha | Alat aus dan harus diganti | Kebijakan penyusutan berbeda |
| P/E | Ekuitas | Laba bersih | Utang dan pajak serupa | Utang atau pajak berbeda |
| P/B | Ekuitas | Nilai buku | Usaha padat aset | Aset tercatat jauh dari nilai kini |

### Ukuran Pelita Jaya

Contoh berjalan kita, tahun X2 (Rp juta): penjualan 840, laba usaha 96, penyusutan 20, laba bersih 75, ekuitas buku 300, utang berbunga 130, kas 35.

```
EBITDA = laba usaha + penyusutan = 96 + 20 = 116
Utang neto = utang berbunga - kas = 130 - 35 = 95
```

Perhatikan bahwa utang usaha kepada pemasok (70) tidak masuk utang berbunga. Ia bagian dari modal kerja. Kalau kamu memasukkannya sebagai utang di jembatan ke ekuitas sekaligus membiarkannya di modal kerja, ia terhitung dua kali.

### Laba pemilik usaha kecil: SDE

Dalam jual beli usaha yang sangat kecil, sering dipakai **seller's discretionary earnings** (SDE): laba sebelum bunga, pajak, penyusutan, dan sebelum seluruh imbalan satu pemilik yang bekerja. Logikanya, pembeli akan bekerja sendiri di usaha itu, sehingga gajinya dan labanya menjadi satu kantong.

SDE selalu lebih besar daripada EBITDA yang sudah membebankan gaji wajar. Karena itu multiple atas SDE harus lebih kecil. Mengambil multiple EBITDA lalu mengalikannya dengan SDE adalah salah satu cara paling mudah menggelembungkan nilai, baik sengaja maupun tidak. Setiap kali mendengar "usaha seperti ini laku tiga kali laba", tanyakan: laba yang mana?

## 5.3 Memilih Pembanding

### Pembanding perdagangan dan pembanding transaksi

Ada dua sumber:

- **Pembanding perdagangan**: perusahaan yang sahamnya diperdagangkan di bursa. Datanya terbuka dan diperbarui, tetapi usahanya jauh lebih besar, lebih tersebar, dan sahamnya mudah dijual.
- **Pembanding transaksi**: usaha yang pernah dibeli atau dijual. Lebih dekat dengan keadaanmu, tetapi datanya jarang lengkap, sering hanya cerita, dan harganya bisa memuat hal khusus seperti utang budi, sinergi pembeli, atau pembayaran bertahap.

Harga dari transaksi pengambilalihan biasanya memuat premi kendali. Harga saham harian mencerminkan porsi kecil tanpa kendali. Jangan campur keduanya dalam satu median tanpa menandainya. Penyesuaian kendali dan likuiditas dibahas di bab 7.

### Kriteria kemiripan

"Sama-sama manufaktur" bukan kemiripan yang cukup. Periksa hal yang memengaruhi r, g, dan konversi kas:

1. Produk dan pelanggan: untuk siapa, seberapa sering membeli ulang, seberapa terkonsentrasi.
2. Ukuran: penjualan dan jumlah orang dalam skala yang sebanding.
3. Margin dan kestabilannya.
4. Pola musiman.
5. Kebutuhan modal kerja: tempo yang diberikan, lama persediaan.
6. Ketergantungan pada pemilik.
7. Pertumbuhan beberapa tahun terakhir.
8. Waktu transaksi atau tanggal harga.

Tulis tabel kriteria **sebelum** melihat multiple-nya. Kalau kamu melihat angkanya dulu, pembanding yang tinggi akan terasa sangat mirip saat kamu ingin menjual, dan sangat tidak mirip saat kamu ingin membeli.

### Daftar pendek dan daftar keluar

Buat dua daftar. Daftar pertama berisi pembanding yang dipakai beserta alasan. Daftar kedua berisi yang dibuang beserta alasan. Daftar kedua sama pentingnya, karena orang lain bisa memeriksa apakah kamu membuang angka hanya karena tidak cocok dengan harapanmu.

Untuk Pelita Jaya, misalkan Dina mengumpulkan lima usaha pembuat barang rumah tangga kecil yang pernah berpindah tangan. Seluruhnya karangan untuk latihan.

| Usaha | Penjualan | EBITDA | EBIT | Laba bersih | EV | Utang neto | Nilai ekuitas |
|---|---|---|---|---|---|---|---|
| P1 | 650 | 90 | 75 | 52 | 189 | 40 | 149 |
| P2 | 900 | 120 | 98 | 66 | 300 | 70 | 230 |
| P3 | 780 | 105 | 88 | 61 | 294 | 50 | 244 |
| P4 | 1.100 | 150 | 126 | 88 | 480 | 90 | 390 |
| P5 | 500 | 60 | 52 | 38 | 300 | 0 | 300 |

Sebelum menghitung, Dina menulis catatan: P5 menjual lilin aromaterapi lewat toko daring dan tumbuh jauh lebih cepat daripada yang lain. P4 paling besar dan punya beberapa pelanggan korporat tetap. P1 sampai P3 paling mirip.

## 5.4 Menyamakan Definisi

Multiple hanya berarti bila pembilang dan penyebut dihitung dengan cara yang sama pada semua usaha, termasuk usahamu. Penyesuaian akun sudah dibahas di FIN1 bab 6 dan perhitungan arus kas yang dinormalkan di bab 2 mata kuliah ini. Di sini cukup daftar periksa untuk pembanding.

- **Gaji pemilik.** Apakah sudah dibebankan pada tingkat pasar?
- **Sewa.** Ada usaha yang menyewa, ada yang memakai rumah pemilik tanpa sewa.
- **Pos tidak berulang.** Penjualan aset, pesanan sekali seumur hidup, kerugian kebakaran.
- **Periode.** Tahun buku terakhir, dua belas bulan terakhir, atau proyeksi tahun depan. Multiple atas laba proyeksi hampir selalu lebih rendah daripada atas laba lalu bila usaha diharapkan tumbuh.
- **Kas dan utang.** Apakah pinjaman keluarga dihitung sebagai utang? Apakah kas termasuk uang muka pelanggan yang belum dikerjakan?
- **Apa yang ikut dijual.** Bangunan, kendaraan, merek, piutang lama.

Kalau sebuah angka tidak diketahui definisinya, tandai. Pembanding dengan definisi tidak jelas boleh dipakai sebagai petunjuk, jangan sebagai dasar.

### Pengaruh satu penyesuaian

Sebagai latihan, andaikan beban usaha Pelita Jaya belum memuat gaji wajar Pak Hasan sebesar 36 setahun (ilustrasi terpisah; normalisasi yang sebenarnya mengikuti bab 2). Lima pembanding di atas, menurut catatan Dina, sudah membebankan gaji pengelola. Maka:

```
EBITDA disesuaikan = 116 - 36 = 80
EBIT disesuaikan   =  96 - 36 = 60
Tarif pajak efektif X2 = 9 / 84 = 10,7%
Laba bersih disesuaikan = 75 - 36 x (1 - 0,107) = 42,9
```

Satu baris penyesuaian memangkas EBITDA hampir sepertiga. Tidak ada teknik pemilihan multiple yang bisa menutupi kesalahan sebesar itu. Tarif pajak di sini hanya perbandingan dari angka contoh, bukan tarif yang berlaku. Untuk usahamu, cek aturan pajak yang terbaru.

### Contoh: merapikan satu pembanding

Pembanding jarang datang dalam bentuk siap pakai. Misalkan ada usaha keenam, P6, dengan cerita: "dijual 360, labanya 140 setahun". Dina bertanya dan memperoleh rincian berikut (karangan):

- Angka 140 adalah laba usaha sebelum penyusutan 10, dan sebelum gaji pengelola.
- Pengelolanya adalah pemilik sendiri. Gaji wajar untuk pekerjaan itu ditaksir 48.
- Ada pesanan sekali saja dari sebuah hajatan besar yang menyumbang laba 20.
- Harga 360 termasuk kendaraan yang tidak dipakai produksi, ditaksir 40.

Penyesuaiannya:

```
EBITDA versi cerita            = 140 + 10 = 150
Kurangi gaji wajar pengelola   = 150 - 48 = 102
Kurangi laba sekali saja       = 102 - 20 = 82
Harga untuk operasi saja       = 360 - 40 = 320

Multiple versi cerita          = 360 / 140 = 2,57
Multiple setelah dirapikan     = 320 / 82  = 3,90
```

Penyebut yang mengecil membuat multiple naik. Orang yang memakai 2,57 pada laba yang sudah dirapikan akan menilai terlalu rendah, sedangkan orang yang memakai 3,90 pada laba yang belum dirapikan akan menilai terlalu tinggi. Arah kesalahannya bisa dua-duanya. Karena itu aturannya satu: perlakukan pembanding dan usahamu dengan cara yang sama.

Perhatikan juga bahwa harga 360 belum tentu EV. Kalau pembeli ikut mengambil alih utang 50, nilai usahanya 410 sebelum dikurangi kendaraan. Tanyakan siapa yang menanggung utang dan siapa yang membawa kas.

### Laba lalu dan laba depan

Multiple **trailing** memakai laba yang sudah terjadi. Multiple **forward** memakai perkiraan laba tahun depan. Misalkan sebuah pembanding bernilai 300, laba usaha sebelum penyusutan tahun lalu 100, dan perkiraan tahun depan 120:

```
Trailing = 300 / 100 = 3,00
Forward  = 300 / 120 = 2,50
```

Keduanya benar, tetapi tidak boleh ditukar. Multiple forward 2,50 dikalikan laba tahun lalumu menurunkan nilai; multiple trailing 3,00 dikalikan proyeksi optimistismu menaikkannya. Untuk usaha kecil, trailing lebih bisa diperiksa. Bila memakai forward, proyeksi itu harus sama dengan yang dipakai di DCF, bukan versi lain yang lebih cerah.

Usaha musiman perlu dua belas bulan penuh. Penjualan lilin menjelang hari raya, misalnya, tidak boleh disetahunkan dari tiga bulan yang ramai.

## 5.5 Menghitung dan Membaca Sebaran

### Menghitung multiple tiap pembanding

| Usaha | EV/Penjualan | EV/EBITDA | EV/EBIT | P/E |
|---|---|---|---|---|
| P1 | 0,29 | 2,10 | 2,52 | 2,87 |
| P2 | 0,33 | 2,50 | 3,06 | 3,48 |
| P3 | 0,38 | 2,80 | 3,34 | 4,00 |
| P4 | 0,44 | 3,20 | 3,81 | 4,43 |
| P5 | 0,60 | 5,00 | 5,77 | 7,89 |
| **Median** | **0,38** | **2,80** | **3,34** | **4,00** |
| Rata-rata | 0,41 | 3,12 | 3,70 | 4,54 |

### Median, bukan rata-rata

Rata-rata EV/EBITDA 3,12, median 2,80. Selisihnya datang dari P5. Median tidak terlalu terguncang oleh satu angka ekstrem, sehingga lebih aman untuk kelompok kecil. Tetapi median bukan obat untuk kelompok yang salah: kalau tiga dari lima pembanding tidak mirip, median ikut salah.

### Pencilan diperiksa, bukan dihapus diam-diam

P5 lima kali EBITDA. Ada tiga kemungkinan:

- Ia memang berbeda (tumbuh cepat, penjualan daring). Keluarkan dan tulis alasannya.
- Datanya salah atau definisinya lain (misalnya angka 300 termasuk bangunan). Cek.
- Ia mencerminkan sesuatu yang juga bisa kamu capai. Simpan sebagai skenario, bukan sebagai dasar.

Tanpa P5, median EV/EBITDA empat pembanding adalah (2,50 + 2,80) / 2 = 2,65.

### Rentang lebih jujur daripada satu titik

Sajikan minimal tiga angka: kuartil bawah atau nilai rendah, median, dan nilai tinggi. Untuk lima data, rentang P2 sampai P4, yaitu 2,50 sampai 3,20, cukup berguna sebagai "bagian tengah".

### Menghubungkan sebaran dengan sebab

Angka yang tersebar bukan hanya gangguan. Ia bisa memberi tahu apa yang dihargai pembeli. Susun pembanding dengan dua kolom tambahan (karangan):

| Usaha | EV/EBITDA | Pertumbuhan penjualan per tahun | Lama tagih (hari) |
|---|---|---|---|
| P1 | 2,10 | 3% | 58 |
| P2 | 2,50 | 6% | 49 |
| P3 | 2,80 | 8% | 42 |
| P4 | 3,20 | 9% | 35 |
| P5 | 5,00 | 30% | 10 |

Polanya searah: yang tumbuh lebih cepat dan menagih lebih cepat dihargai lebih tinggi. Lama tagih Pelita Jaya di X2 adalah 52,1 hari, di antara P1 dan P2. Itu alasan yang bisa diperiksa untuk memilih sekitar 2,3 sampai 2,5 kali, bukan median 2,8. Lima titik tidak cukup untuk membuktikan hubungan sebab akibat, apalagi membuat regresi (lihat C05 soal ukuran sampel). Pakai pola ini sebagai bahan pertimbangan yang ditulis, bukan sebagai rumus.

Pola yang sama memberi daftar kerja. Kalau lama tagih memang ikut menentukan multiple, memperbaiki penagihan (FIN2 bab 3) menaikkan nilai lewat dua jalan: kas yang lepas dan cara pembeli memandang mutu laba.

### Membalik multiple

Kamu juga bisa membaca multiple dari belakang: asumsi apa yang harus benar agar angka itu masuk akal? Untuk arus kas jangka panjang, pertumbuhan yang tersirat adalah:

```
g tersirat = r - (arus kas tahun depan / EV)
```

Bila seseorang menawar Pelita Jaya pada EV 325 (hasil median atas laba apa adanya), dan arus kas tahun depan 30 dengan diskonto 22%:

```
g tersirat = 0,22 - 30 / 325 = 0,128
```

Artinya arus kas harus tumbuh hampir 13% per tahun **selamanya**. Bandingkan dengan asumsi bersama kita: 8% selama beberapa tahun, lalu 4%. Rumus ini penyederhanaan karena menganggap satu laju tunggal, tetapi cukup untuk menunjukkan bahwa harga 325 menuntut sesuatu yang belum ada buktinya. Kalau kamu penjual, siapkan buktinya. Kalau kamu pembeli, mintalah.

## 5.6 Menerapkan ke Pelita Jaya

### Dengan laba apa adanya

| Multiple | Median | Ukuran | EV | Utang neto | Ekuitas |
|---|---|---|---|---|---|
| EV/Penjualan | 0,377 | 840 | 316,6 | 95 | 221,6 |
| EV/EBITDA | 2,80 | 116 | 324,8 | 95 | 229,8 |
| EV/EBIT | 3,34 | 96 | 320,8 | 95 | 225,8 |
| P/E | 4,00 | 75 | tidak dipakai | tidak dipakai | 300,0 |

Catatan: EV/Penjualan dihitung dengan median sebelum dibulatkan (294 / 780 = 0,377). Pada P/E, hasilnya langsung nilai ekuitas, jadi utang tidak dikurangkan lagi.

Tiga multiple EV berdekatan di sekitar 221 sampai 230. P/E jauh di atasnya. Sebabnya bisa ditelusuri: rasio utang neto terhadap EBITDA pada P1 sampai P4 sekitar 0,4 sampai 0,6 kali (P5 tanpa utang), sedangkan Pelita Jaya 0,8 kali. P/E tidak melihat bahwa utang Pelita Jaya relatif lebih berat, karena beban bunga 12 hanya mengurangi laba sedikit sementara utang pokoknya 130. Selain itu pajak contoh ini rendah, sehingga laba bersih Pelita Jaya sekitar 65% dari EBITDA, sedangkan pembanding sekitar 55 sampai 63%. Ketika multiple ekuitas dan multiple EV berbeda jauh, periksa utang dan pajak lebih dulu.

### Dengan laba yang disesuaikan

| Multiple | Median | Ukuran | EV | Ekuitas |
|---|---|---|---|---|
| EV/EBITDA | 2,80 | 80 | 224,0 | 129,0 |
| EV/EBIT | 3,34 | 60 | 200,5 | 105,5 |
| P/E | 4,00 | 42,9 | tidak dipakai | 171,5 |

EV/Penjualan tidak berubah oleh penyesuaian gaji, karena penjualan tidak berubah. Itulah kelemahannya: ia buta terhadap biaya. Usaha yang menjual banyak dengan rugi tetap mendapat "nilai".

### Menjembatani ke nilai pemilik

Jembatannya sama dengan DCF:

```
Nilai ekuitas = EV - utang berbunga + kas
              = EV - 130 + 35
```

Tambahkan juga aset yang tidak dipakai operasi (misalnya tanah menganggur) dan kurangkan kewajiban yang belum tercatat. Aset dan kewajiban semacam itu dibahas lebih dalam di bab 6.

Utang neto adalah potongan tetap. Akibatnya perubahan kecil pada multiple menjadi perubahan besar pada ekuitas. Pada EBITDA 80, multiple 2,5 memberi EV 200 dan ekuitas 105. Multiple 3,2 memberi EV 256 dan ekuitas 161. Multiple naik 28%, ekuitas naik 53%.

### Pos lain yang sering terlupa di jembatan

Jembatan "EV dikurangi utang ditambah kas" terlalu ringkas untuk usaha keluarga. Periksa daftar ini satu per satu:

- **Pinjaman dari anggota keluarga.** Kalau harus dikembalikan, ia utang, walau tanpa bunga dan tanpa surat.
- **Uang muka pelanggan.** Kas ada, tetapi barangnya masih harus dibuat. Kurangkan, atau pastikan masuk modal kerja.
- **Tunggakan.** Pajak, iuran, atau upah yang belum dibayar adalah klaim atas nilai.
- **Kas yang dibutuhkan untuk jalan.** Tidak semua kas berlebih. Usaha perlu saldo minimum untuk membayar upah dan bahan.
- **Aset di luar operasi.** Tanah kosong atau kendaraan pribadi yang tercatat atas nama usaha.

Contoh ilustrasi terpisah: dari EV 224, utang bank 130, kas 35 yang 20 di antaranya dibutuhkan untuk operasi, dan pinjaman keluarga 25:

```
Kas berlebih = 35 - 20 = 15
Ekuitas      = 224 - 130 - 25 + 15 = 84
```

Dibandingkan 129 pada jembatan sederhana, selisih 45 muncul tanpa mengubah multiple sama sekali. Perlakuan atas kas minimum harus sama pada pembanding; kalau utang neto mereka dihitung dengan seluruh kas, sebutkan ketidakselarasan itu.

## 5.7 Menguji Terhadap DCF

Dengan asumsi bersama mata kuliah ini (arus kas bebas dinormalkan X3 sebesar 30, tumbuh 8% pada X4 sampai X7, terminal 4%, diskonto 22%, dinilai pada akhir X2), DCF bab 3 menghasilkan EV sekitar 185 dan ekuitas sekitar 90.

```
EV DCF                      = sekitar 185
Ekuitas = 185 - 130 + 35    = sekitar 90
EV/EBITDA tersirat (116)    = 1,60 kali
EV/EBITDA tersirat (80)     = 2,31 kali
```

Bandingkan dengan multiple: ekuitas 230 dengan laba apa adanya, 105 sampai 129 dengan laba disesuaikan. Selisih terbesar berasal dari dua sumber.

**Pertama, definisi laba.** Penyesuaian gaji pemilik menurunkan taksiran EV/EBITDA dari 230 menjadi 129. Hampir tiga perempat selisih dengan DCF hilang oleh satu koreksi.

**Kedua, konversi kas.** Arus kas bebas 30 hanya sekitar seperempat dari EBITDA 116. Sisanya terserap pajak, penggantian alat, dan tambahan piutang serta persediaan. Antara X1 dan X2, piutang naik 50 dan persediaan naik 50, sementara utang usaha hanya naik 20. Multiple atas EBITDA tidak melihat hal itu. Pembanding mungkin mengubah laba menjadi kas lebih baik, sehingga 2,8 kali wajar bagi mereka tetapi terlalu murah hati bagi Pelita Jaya.

Kalau ada alasan kuat bahwa konversi kas Pelita Jaya lebih lemah daripada pembanding, pilih multiple di bagian bawah rentang, misalnya 2,5 kali. Hasilnya EV 200 dan ekuitas 105, tidak jauh dari DCF. Tetapi hati-hati: menggeser multiple sampai cocok dengan DCF membuat multiple kehilangan fungsinya sebagai pemeriksa mandiri. Alasan penggeseran harus bisa diuji dari data (lama tagih, lama persediaan, pertumbuhan), bukan dari keinginan agar dua metode sepakat.

### Bila normalisasi bab 2 dipakai penuh

Penyesuaian 36 di bagian 5.4 baru satu dari empat penyesuaian di bab 2.7. Bab 2 juga menambahkan kembali pengeluaran pribadi keluarga 12, mengurangkan staf administrasi paruh waktu 8, dan mengurangkan sewa bangunan 18 karena bangunan milik keluarga tidak ikut dijual. Kalau keempatnya diterapkan pada angka X2, dengan anggapan pembanding sudah membayar semua biaya itu:

```
Laba usaha X2 dinormalkan = 96 + 12 - 36 - 8 - 18 = 46
EBITDA                    = 46 + 20               = 66
EV pada 2,8 kali          = 2,8 x 66              = 184,8
Ekuitas                   = 184,8 - 95            = sekitar 90
EV pada 2,3 kali          = 2,3 x 66              = 151,8 (ekuitas sekitar 57)
```

Pada median 2,8, multiple dan DCF hampir sama. Jadi sebagian besar selisih ternyata berasal dari definisi laba. Jangan membacanya sebagai bukti bahwa keduanya benar. Kalau konversi kas Pelita Jaya memang lebih lemah daripada pembanding, multiple di bawah median masih beralasan dan hasilnya turun di bawah DCF. Angka 80 dan 105 sampai 129 di bab ini hanya memperlihatkan pengaruh satu koreksi; untuk kesimpulan tentang Pelita Jaya, pakai normalisasi yang lengkap.

### Membaca ketidaksepakatan

| Keadaan | Kemungkinan penjelasan | Yang diperiksa |
|---|---|---|
| Multiple jauh di atas DCF | Pembanding tumbuh lebih cepat atau lebih aman; arus kas DCF tertekan | Pertumbuhan, modal kerja, definisi laba |
| DCF jauh di atas multiple | Proyeksi terlalu optimistis; tingkat diskonto terlalu rendah | Riwayat penjualan, asumsi margin |
| Antar multiple berbeda jauh | Utang, pajak, margin, atau penyusutan berbeda | Jembatan utang, struktur biaya |
| Semua sepakat | Bisa benar, bisa berbagi kesalahan yang sama | Laba dasar yang dipakai semua metode |

Baris terakhir penting. Kalau laba dasarnya salah, tiga metode bisa sepakat dengan penuh percaya diri pada angka yang keliru.

### Tabel dua arah: multiple dan laba

Dua masukan yang paling sering diperdebatkan adalah multiple dan laba dasar. Letakkan keduanya dalam satu tabel nilai ekuitas (utang neto 95):

| EBITDA / Multiple | 2,3 | 2,8 | 3,2 |
|---|---|---|---|
| 70 | 66 | 101 | 129 |
| 80 | 89 | 129 | 161 |
| 116 | 172 | 230 | 276 |

Turun satu baris atau geser satu kolom memberi perubahan yang besar. Perbedaan antara sudut kiri atas (66) dan kanan bawah (276) lebih dari empat kali, padahal semua angka di dalamnya bisa dibela oleh seseorang. Tabel ini memperlihatkan di mana tenaga sebaiknya dipakai: memastikan laba dasar. Di Excel, tabel semacam ini dibuat dengan fitur Data Table (lihat PRE3). Skenario yang mengubah beberapa asumsi sekaligus dibahas di bab 8.

## 5.8 Kelemahan Multiple

### Kesederhanaan yang menyembunyikan

Satu angka mencampur risiko, pertumbuhan, kualitas laba, dan suasana pasar. Kamu tidak bisa membedakan pembanding yang dihargai tinggi karena bagus dari yang dihargai tinggi karena pembelinya terburu-buru.

### Pasar bisa salah bersama-sama

Multiple bersifat relatif. Kalau semua usaha sejenis sedang dihargai terlalu mahal, perhitunganmu akan "wajar" dan tetap terlalu mahal. DCF bertanya berapa kas yang dihasilkan; multiple bertanya berapa orang lain membayar.

### Data usaha kecil tipis dan bias

Yang sampai ke telingamu biasanya transaksi yang berhasil dan angka yang membanggakan. Usaha yang gagal terjual tidak menjadi cerita. Harga yang disebut sering mencakup pembayaran bersyarat yang mungkin tidak pernah dibayar. Lima data karangan di bab ini jauh lebih rapi daripada data yang akan kamu temui.

### Penyebut kecil membuat angka liar

Kalau laba hampir nol, multiple laba menjadi sangat besar dan tidak berarti. Kalau laba negatif, multiple laba tidak bisa dipakai sama sekali. Orang lalu pindah ke EV/Penjualan, yang paling longgar.

### Waktu

Multiple tahun lalu mencerminkan bunga, harga bahan, dan selera pasar tahun lalu. Selalu catat tanggalnya. Untuk data nyata, cek yang terbaru.

### Aturan jempol industri

Ungkapan seperti "usaha jasa dijual sekali omzet setahun" berguna sebagai pembuka obrolan. Ia tidak membedakan margin 5% dari margin 30%. Jangan jadikan dasar keputusan.

### Memakai multiple dalam pembicaraan harga

Multiple mudah diucapkan, sehingga sering menjadi bahasa tawar-menawar. Beberapa kebiasaan yang menjaga pembicaraan tetap sehat:

- Sebut pasangan lengkapnya: "2,5 kali EBITDA dua belas bulan terakhir, setelah gaji pengelola, di luar bangunan".
- Sampaikan rentang dan alasan batasnya, bukan hanya titik yang menguntungkanmu.
- Bila lawan bicara membawa multiple lain, minta definisinya sebelum menanggapi angkanya.
- Jangan menaikkan laba dengan menunda pengeluaran yang memang perlu, seperti perawatan alat, menjelang penjualan. Pembeli yang teliti akan menemukannya, dan memberi gambaran yang menyesatkan bisa berakibat hukum. Cek aturan yang berlaku.
- Tentukan lebih dulu angka terendah yang masih kamu terima dan alternatifmu bila tidak sepakat (C12).

Kejujuran di sini juga soal kepentingan sendiri. Usaha keluarga sering berurusan dengan orang yang akan ditemui lagi: pemasok, tetangga, kerabat.

## 5.9 Multiple untuk Software, Media, dan AI

Usaha software sering dinilai dengan kelipatan **pendapatan berulang** tahunan, karena labanya belum ada sementara langganan memberi gambaran pendapatan ke depan. Syaratnya ketat: pendapatan itu benar-benar berulang, pelanggan bertahan, dan margin kotornya tinggi.

### Studio Kanvas

Angka ilustrasi terpisah (Rp juta per tahun): Studio Kanvas milik Raka, Sinta, dan Bayu berpendapatan 600, terdiri atas 180 langganan alat kecil buatan sendiri dan 420 proyek pesanan. Gaji ketiga pendiri sudah dibebankan pada tingkat wajar dan EBITDA 90.

Seorang kenalan berkata usaha software "dihargai empat kali pendapatan". Kalau dikalikan 600, muncul 2.400. Itu salah dua kali. Pertama, 420 dari proyek bukan pendapatan berulang. Kedua, angka empat tidak diketahui sumbernya.

Cara yang lebih tertib adalah memisahkan kedua usaha:

| Bagian | Ukuran | Multiple karangan | EV |
|---|---|---|---|
| Langganan | Pendapatan berulang 180 | 1,5 sampai 2,5 kali | 270 sampai 450 |
| Proyek | EBITDA 60 | 2 sampai 3 kali | 120 sampai 180 |
| Jumlah | | | 390 sampai 630 |

Pembagian EBITDA 90 menjadi 60 untuk proyek dan sisanya untuk langganan adalah perkiraan, karena orang, alat, dan sewa dipakai bersama. Cara menjumlah nilai bagian seperti ini disebut **sum of the parts**. Nilainya hanya sebaik pemisahan biayanya.

Sebelum memakai multiple pendapatan berulang, periksa: berapa persen pelanggan berhenti tiap bulan, berapa biaya melayani tiap pelanggan (termasuk biaya layanan model AI pihak ketiga, cek tarif terbaru), dan apakah satu pelanggan besar menyumbang sebagian besar langganan. Bila 120 dari 180 datang dari satu klien, itu lebih mirip proyek yang dibayar bulanan.

Media lebih sulit lagi. Jumlah pengikut bukan pendapatan. Multiple per pengikut atau per tayangan tidak punya hubungan tetap dengan kas, apalagi bila jangkauan bergantung pada aturan platform yang bisa berubah.

## 5.10 Prosedur Tujuh Langkah

1. Tulis tujuan dan tanggal valuasi (lihat bab 1).
2. Tentukan ukuran yang akan dipakai dan alasannya.
3. Susun kriteria pembanding sebelum melihat multiple.
4. Kumpulkan data, catat sumber, tanggal, dan definisinya.
5. Samakan definisi pada pembanding dan usahamu.
6. Hitung median dan rentang, periksa pencilan.
7. Jembatani ke ekuitas, bandingkan dengan DCF, dan jelaskan selisihnya.

Satu halaman hasil yang baik berisi tabel pembanding, daftar yang dibuang, penyesuaian, rentang ekuitas, dan tiga kalimat tentang apa yang bisa membuat angka itu salah.

### Bila hitungannya didelegasikan

Menyerahkan pengumpulan data atau perkalian kepada orang lain atau alat AI itu wajar. Yang tidak bisa diserahkan adalah keputusan tentang definisi dan kemiripan. Saat menerima hasil, periksa lima hal:

1. Setiap angka punya sumber yang bisa kamu buka sendiri. Alat AI bisa menyebut transaksi atau multiple yang tidak pernah ada, jadi angka tanpa sumber dianggap belum ada.
2. Tanggal data tertulis.
3. EV dan nilai ekuitas tidak tertukar.
4. Usahamu dan pembanding disesuaikan dengan aturan yang sama.
5. Yang dibuang dicatat beserta alasannya.

Cara cepat mengujinya: hitung ulang satu baris pembanding dengan tangan, dari nilai sampai multiple. Kalau satu baris itu tidak bisa direkonstruksi, seluruh tabel belum layak dipakai. Jangan unggah laporan keuangan keluarga atau data milik pihak lain ke layanan yang syarat penyimpanannya tidak kamu pahami.

### Merawat daftar pembanding

Daftar pembanding bukan pekerjaan sekali jadi. Simpan satu berkas berisi setiap cerita transaksi yang kamu dengar secara sah, beserta tanggal, siapa sumbernya, apa yang ikut dijual, dan seberapa yakin kamu. Sebagian besar baris akan tidak lengkap, dan itu tidak apa-apa selama ditandai. Setelah beberapa tahun, kamu punya bahan yang lebih relevan bagi bidangmu daripada angka umum dari mana pun. Tinjau setahun sekali: buang yang sudah terlalu lama atau berasal dari keadaan pasar yang jauh berbeda, dan hitung ulang median. Kalau median bergeser besar padahal usahamu tidak berubah, ingat bahwa yang bergerak adalah selera pembeli, bukan kemampuan usahamu menghasilkan kas.

### Contoh isi lembar untuk Pelita Jaya

Berikut bentuk ringkas yang bisa Dina bawa ke Pak Hasan. Semua angka ilustrasi.

```
Tujuan     : memahami kisaran nilai untuk obrolan keluarga, bukan untuk menjual
Tanggal    : akhir X2
Ukuran     : EBITDA setelah gaji wajar = 80
Pembanding : lima usaha barang rumah tangga; P5 diberi tanda (tumbuh 30%)
Multiple   : 2,3 (bawah) - 2,5 (tengah) - 2,8 (atas)
EV         : 184 - 200 - 224
Jembatan   : kurangi utang 130, tambah kas 35
Ekuitas    : 89 - 105 - 129
Pembanding silang : DCF sekitar 90; nilai buku ekuitas 300
Normalisasi penuh : EBITDA 66, ekuitas 57 - 70 - 90
```

Di bawahnya tiga kalimat:

1. Angka ini turun bila gaji wajar Pak Hasan lebih tinggi daripada 36, dan naik bila lebih rendah.
2. Pembanding hanya lima, karangan atau cerita, dan belum bisa diperiksa dokumennya.
3. Nilai buku 300 jauh di atas hasil ini; sebabnya perlu diperiksa lewat pendekatan aset (bab 6).

Kalimat ketiga biasanya memancing pertanyaan paling penting di meja makan: kalau harta usaha tercatat 300, mengapa usahanya ditaksir sekitar 100? Jawaban pendeknya, harta yang banyak belum tentu menghasilkan cukup. Bab 6 membongkarnya pos demi pos.

### Kapan lebih baik tidak memakai multiple

Tinggalkan multiple, atau turunkan menjadi catatan kaki, bila salah satu keadaan ini berlaku:

- Tidak ada pembanding yang lolos kriteria.
- Laba dasar negatif atau berubah liar dari tahun ke tahun.
- Usaha sedang berganti model, misalnya dari proyek ke langganan.
- Sebagian besar nilai berasal dari aset yang tidak dipakai operasi.
- Definisi data pembanding tidak diketahui.

Mengatakan "data pembandingnya tidak cukup" adalah hasil analisis yang sah. Itu jauh lebih berguna daripada angka yang tampak meyakinkan tetapi tidak punya dasar.

## 5.11 Studi Kasus

### Kasus 1: "Tetangga menjual lima kali laba"

Pak Hasan mendengar bahwa usaha kerajinan milik kenalannya terjual "lima kali laba" dan menyimpulkan Pelita Jaya bernilai 5 x 75 = 375. Dina tidak membantah angkanya, melainkan bertanya: laba sebelum atau sesudah gaji pemilik? Apakah bangunan ikut dijual? Dibayar tunai atau dicicil? Kapan?

Jawabannya: laba yang dimaksud sebelum gaji pemilik, ruko ikut dijual, dan sepertiga harga dibayar bila target tercapai. Dengan tiga fakta itu, angka lima tidak bisa dipindahkan ke laba bersih Pelita Jaya yang tidak menyertakan ruko.

Pelajaran: multiple tanpa definisi adalah cerita, bukan data. Cara membahasnya dengan orang tua juga penting. Bertanya "apa saja yang ikut dijual" lebih diterima daripada "itu pasti salah".

### Kasus 2: Pembanding yang dipilih belakangan

Seorang calon pembeli fiktif menawarkan harga untuk Studio Kanvas dan menyodorkan tiga pembanding, semuanya perusahaan jasa proyek dengan multiple rendah. Sinta menyodorkan tiga perusahaan langganan bermultiple tinggi. Keduanya "punya data".

Jalan keluarnya adalah kembali ke komposisi pendapatan: 30% langganan, 70% proyek. Kedua pihak menyepakati kriteria lebih dulu, lalu menilai dua bagian secara terpisah. Perbedaan yang tersisa menyempit ke satu pertanyaan yang bisa diuji: berapa persen pelanggan langganan bertahan setelah dua belas bulan.

Pelajaran: sepakati kriteria sebelum angka, terutama bila kedua pihak punya kepentingan.

### Kasus 3: Multiple bagus, kas tidak ada

Sebuah bengkel furnitur fiktif mencatat EBITDA 150 dan ditawar tiga kali EBITDA, yaitu 450. Pembeli kemudian menemukan piutang dari satu toko besar sudah lewat tempo berbulan-bulan dan mesin utama perlu diganti segera. Arus kas bebasnya hampir nol. Pembeli menurunkan tawaran, penjual merasa dikelabui, padahal informasinya sejak awal ada di neraca.

Pelajaran: EBITDA bukan kas. Sebelum menerima atau mengajukan multiple, lihat piutang, persediaan, dan kebutuhan alat. Penjual yang jujur mengungkap hal ini sejak awal, karena yang disembunyikan akan muncul saat uji tuntas (bab 8) dan merusak kepercayaan.

## 5.12 Kesalahan Umum

- Mengalikan multiple EV dengan laba bersih, atau multiple ekuitas dengan EBITDA.
- Lupa mengurangkan utang dan menambahkan kas saat memakai multiple EV.
- Mengurangkan utang dari hasil P/E, sehingga utang terhitung dua kali.
- Mengalikan multiple EBITDA dengan SDE.
- Memilih pembanding setelah melihat angkanya.
- Memakai rata-rata yang ditarik oleh satu pencilan.
- Menganggap multiple perusahaan besar berlaku untuk usaha berempat karyawan.
- Memakai kelipatan pendapatan berulang pada pendapatan proyek.
- Merata-ratakan DCF dan multiple tanpa menjelaskan mengapa keduanya berbeda.
- Menyajikan satu angka sampai satuan juta, seolah-olah pasti.

## Rangkuman

Multiple menaksir nilai dari harga usaha lain per satu rupiah ukuran tertentu. Ia sebenarnya DCF yang dipadatkan: di dalamnya ada asumsi risiko, pertumbuhan, dan konversi kas. Multiple EV dipasangkan dengan ukuran sebelum bunga, multiple ekuitas dengan ukuran setelah bunga. Mutu hasil ditentukan oleh pemilihan pembanding dan kesamaan definisi, jauh sebelum perkalian. Pakai median dan rentang, periksa pencilan, dan tulis yang dibuang.

Untuk Pelita Jaya, multiple atas laba apa adanya memberi ekuitas sekitar 230, atas laba yang disesuaikan gaji pemilik saja sekitar 105 sampai 130 (P/E lebih tinggi), dan dengan normalisasi penuh bab 2 sekitar 90 pada median, setara DCF. Selisihnya terutama dijelaskan oleh definisi laba; konversi laba menjadi kas dan beban utang tetap perlu diperiksa. Multiple berguna sebagai pemeriksa kewajaran dan bahasa negosiasi, tetapi tidak menggantikan pemahaman atas arus kas.

## Glosarium

- **Multiple**: rasio nilai terhadap suatu ukuran usaha.
- **Enterprise value (EV)**: nilai operasi usaha bagi seluruh penyedia dana.
- **Nilai ekuitas**: bagian nilai milik pemilik.
- **EBITDA**: laba sebelum bunga, pajak, penyusutan, dan amortisasi.
- **SDE**: laba sebelum imbalan satu pemilik yang bekerja, bunga, pajak, dan penyusutan.
- **Pembanding perdagangan**: perusahaan tercatat yang harga sahamnya dipakai sebagai acuan.
- **Pembanding transaksi**: usaha yang pernah diperjualbelikan.
- **Median**: nilai tengah dari data yang diurutkan.
- **Pencilan**: data yang jauh berbeda dari kelompoknya.
- **Utang neto**: utang berbunga dikurangi kas.
- **Pendapatan berulang**: pendapatan langganan yang diharapkan berlanjut.
- **Sum of the parts**: menilai tiap bagian usaha lalu menjumlahkannya.

## Soal Latihan

### A. Konsep

1. Mengapa multiple disebut DCF yang dipadatkan? Sebutkan asumsi yang tersembunyi di dalamnya.
2. Mengapa nilai ekuitas tidak boleh dibagi EBITDA?
3. Jelaskan perbedaan pembanding perdagangan dan pembanding transaksi, masing-masing dengan satu kelemahan.
4. Mengapa kriteria pembanding sebaiknya ditulis sebelum melihat multiple?
5. Kapan EV/Penjualan menyesatkan?

### B. Hitungan dan Penerapan

6. Tiga pembanding karangan: A (EV 240, EBITDA 80), B (EV 420, EBITDA 120), C (EV 330, EBITDA 100). Hitung multiple tiap usaha, median, dan rata-ratanya.
7. Sebuah usaha punya EBITDA 90, utang berbunga 70, dan kas 25. Median EV/EBITDA pembanding 3,0 dengan rentang 2,5 sampai 3,5. Hitung nilai ekuitas pada ketiga titik. Berapa persen ekuitas berubah dari titik bawah ke titik atas, dan berapa persen multiple berubah?
8. Hitung multiple arus kas 1 / (r - g) untuk (a) r = 22%, g = 4%; (b) r = 25%, g = 4%; (c) r = 22%, g = 8%. Jelaskan arah perubahannya, dan mengapa (c) harus dicurigai bila dipakai selamanya.
9. Sebuah toko punya SDE 150. Gaji wajar pengelola 60. Seseorang mengalikan SDE dengan multiple EBITDA 3 kali. Hitung hasilnya, hasil yang benar, dan selisihnya. Anggap tidak ada penyusutan dan penyesuaian lain.
10. Usaha software fiktif: pendapatan berulang 240 (multiple karangan 2 kali) dan EBITDA dari jasa proyek 50 (multiple karangan 2,5 kali). Utang 60, kas 40. Hitung EV dengan jumlah bagian, lalu nilai ekuitas. Sebutkan dua pertanyaan yang harus dijawab sebelum mempercayainya.

### C. Kasus

11. Seorang perantara berkata, "Pabrik seperti punya kalian laku lima kali laba, saya jamin." Pak Hasan tertarik. Tulis daftar pertanyaan yang akan kamu ajukan, data yang kamu minta, dan cara menyampaikannya kepada Pak Hasan tanpa mengecilkan hatinya.
12. Kamu menilai Studio Kanvas. Daftar pembanding berisi: perusahaan software besar yang tercatat di bursa, dua agensi pembuat situs yang pernah dijual, satu pembuat aplikasi yang tumbuh sangat cepat dan rugi, dan satu rumah produksi video. Mana yang kamu pakai, mana yang kamu buang, dan mengapa? Apa yang kamu lakukan bila hanya tersisa satu atau dua?

## Tugas Lapangan: Lembar Pembanding Satu Halaman

Kerjakan untuk usaha keluargamu atau usaha software-mu.

1. Tulis tujuan valuasi dan tanggalnya.
2. Tentukan dua ukuran (misalnya EBITDA dan penjualan) dan hitung dari catatan dua belas bulan terakhir. Tandai angka yang masih perkiraan.
3. Daftar penyesuaian: gaji pemilik, sewa, pos sekali saja. Untuk gaji wajar, tanyakan kisaran di sekitarmu dan catat sumbernya.
4. Tulis delapan kriteria kemiripan untuk usahamu.
5. Cari tiga sampai lima pembanding dari sumber yang sah, misalnya laporan perusahaan tercatat atau cerita transaksi yang diizinkan untuk dibagikan. Jangan meminta atau memakai data rahasia milik orang lain tanpa izin. Kalau tidak ada data, tulis bahwa tidak ada dan pakai angka latihan yang diberi label.
6. Hitung rentang ekuitas dan bandingkan dengan DCF dari bab 3.
7. Tulis tiga hal yang bisa membuat angkamu salah dan cara memeriksanya.

Hasil yang diharapkan satu halaman. Angka usaha adalah data keluarga; simpan di tempat yang aman dan jangan tempelkan ke layanan luar tanpa persetujuan pemilik.

## Bacaan Lanjutan

- Aswath Damodaran, *Investment Valuation*. Bagian tentang penilaian relatif membahas penentu di balik tiap multiple.
- McKinsey & Company (Tim Koller, Marc Goedhart, David Wessels), *Valuation: Measuring and Managing the Value of Companies*. Bab tentang penggunaan multiple.
- Shannon P. Pratt, *Valuing a Business*. Rujukan untuk usaha tertutup, termasuk pendekatan pasar.
