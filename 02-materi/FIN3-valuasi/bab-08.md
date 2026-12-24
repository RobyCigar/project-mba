# Bab 8. Skenario dan M&A: Sensitivitas dan Due Diligence

> FIN3 Valuasi Bisnis, bab 8, penutup. Bab 1 sampai 7 menghasilkan taksiran nilai. Bab ini menguji seberapa kuat taksiran itu, lalu memakainya dalam transaksi: merger dan akuisisi (M&A). Proses akuisisi, pemeriksaan menyeluruh, dan struktur transaksi usaha kecil sudah dibahas di ENT4 bab 5, jalan keluar di ENT4 bab 6, negosiasi di C12, dan perjanjian di C11. Bab ini tidak mengulangnya; fokusnya adalah menerjemahkan temuan dan syarat menjadi angka. Semua usaha contoh fiktif dan semua angka adalah **angka ilustrasi**. Ini materi belajar, bukan saran investasi, hukum, atau pajak.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menguji sensitivitas valuasi terhadap satu dan dua asumsi sekaligus.
2. Menyusun skenario yang ceritanya konsisten dan menafsirkan rata-rata berbobotnya.
3. Menggunakan hitungan terbalik untuk menguji apakah suatu harga masuk akal.
4. Memisahkan nilai berdiri sendiri, sinergi, harga tertinggi, dan harga yang dibayar.
5. Menerjemahkan temuan due diligence ke penyesuaian arus kas, utang, harga, atau syarat.
6. Menjembatani nilai perusahaan ke harga ekuitas, termasuk modal kerja.
7. Menghitung nilai sekarang struktur pembayaran bertahap.
8. Menulis ringkasan valuasi satu halaman lengkap dengan batas untuk mundur.

## Cara Belajar Bab Ini

Sediakan sembilan sampai sepuluh jam. Bab ini paling baik dipelajari dengan spreadsheet terbuka: buat ulang DCF Pelita Jaya, lalu ubah asumsinya sendiri sebelum melihat tabel. Fitur tabel data pada spreadsheet (lihat PRE3) mempercepat pekerjaan, tetapi pastikan kamu bisa menjelaskan satu baris hitungan dengan tangan.

Peganglah satu kalimat: **hasil valuasi adalah rentang yang bersyarat, bukan satu angka**. Siapa pun yang menyodorkan satu angka tanpa syarat sedang menyembunyikan asumsi, sengaja atau tidak.

## 8.1 Dari Satu Angka ke Rentang

Titik awal kita, dari asumsi bersama mata kuliah ini (Rp juta, angka ilustrasi): FCF dinormalkan X3 = 30, pertumbuhan 8% dalam X4 sampai X7, terminal 4%, tingkat diskonto 22%, utang berbunga 130, kas 35, tanggal penilaian akhir X2.

```
Nilai perusahaan          = 185,0
  dari arus kas X3-X7     =  97,8
  dari nilai terminal     =  87,2  (47% dari total)
Utang bersih (130 - 35)   =  95,0
Nilai ekuitas             =  90,0
```

Dua hal perlu dicatat sebelum menguji. Pertama, hampir separuh nilai datang dari masa sesudah X7, yang paling tidak bisa kita lihat. Kedua, utang bersih lebih besar daripada nilai ekuitas, sehingga setiap perubahan kecil pada nilai perusahaan terasa dua kali lipat di sisi pemilik.

### Rasio pemeriksaan cepat

Laba usaha X2 adalah 96 dan penyusutan 20, sehingga EBITDA (laba sebelum bunga, pajak, penyusutan, dan amortisasi) sekitar 116.

```
Nilai perusahaan / EBITDA = 185 / 116 = 1,6 kali
```

Angka serendah ini patut membuat kita berhenti. Ia bisa benar: tingkat diskonto tinggi, dan sebagian besar laba tidak sampai menjadi kas karena tertahan di piutang dan persediaan. Dari X1 ke X2, piutang naik 50 dan persediaan naik 50. Ia juga bisa salah: mungkin FCF 30 terlalu rendah karena memuat kenaikan modal kerja yang tidak akan terulang. Pembanding (bab 5) dan pendekatan aset (bab 6) akan memberi angka lain. Selisih semacam itu adalah pertanyaan yang harus dijawab, bukan angka yang dirata-rata.

Ekuitas menurut buku 300, sedangkan menurut DCF 90. Ekuitas buku mencatat apa yang pernah ditanam dan ditahan. DCF menanyakan apa yang dihasilkan tanaman itu ke depan dibanding imbal hasil yang diminta. Bila hasil DCF jauh di bawah buku, artinya (bila asumsinya benar) modal yang tertanam belum menghasilkan cukup kas. Cara memperbaikinya ada di FIN2: piutang, persediaan, dan utang usaha.

## 8.2 Sensitivitas Satu Asumsi

**Analisis sensitivitas** mengubah satu asumsi sambil menahan yang lain, lalu melihat dampaknya. Tujuannya menemukan asumsi mana yang paling menentukan, sehingga waktu pemeriksaan dicurahkan ke sana.

| Asumsi | Rentang rendah - tinggi | Ekuitas rendah | Ekuitas tinggi | Lebar |
|---|---|---|---|---|
| FCF X3 | 24 - 36 | 53,0 | 127,1 | 74 |
| Tingkat diskonto | 25% - 19% | 62,7 | 128,4 | 66 |
| Pertumbuhan X4-X7 | 4% - 12% | 71,7 | 110,3 | 39 |
| Pertumbuhan terminal | 2% - 6% | 79,8 | 102,8 | 23 |

Tabel yang diurutkan dari lebar terbesar ke terkecil ini sering disebut **diagram tornado** karena bentuknya bila digambar sebagai batang mendatar.

### Cara membaca

- FCF awal paling menentukan. Jadi pertanyaan pertama adalah: benarkah 30? Itu urusan normalisasi (bab 2 dan FIN1 bab 6).
- Tingkat diskonto nomor dua. Ia paling sulit dibuktikan, sehingga selalu tampilkan rentangnya (bab 4).
- Pertumbuhan terminal, yang sering diperdebatkan panjang, ternyata paling kecil pengaruhnya **pada tingkat diskonto setinggi ini**. Pada tingkat diskonto rendah, pengaruhnya jauh lebih besar.

### Lebar rentang harus adil

Perbandingan lebar hanya berarti bila rentang tiap asumsi sama masuk akalnya. Menguji FCF naik turun 50% sementara tingkat diskonto hanya 0,5 poin akan membuat FCF tampak dominan, padahal itu pilihan penguji. Tulis alasan setiap batas. Contoh: batas FCF 24 sampai 36 karena selama tiga tahun terakhir arus kas yang dinormalkan berayun sekitar seperlima (dalam contoh fiktif ini).

### Sensitivitas tidak menunjukkan peluang

Tabel tidak mengatakan seberapa mungkin FCF menjadi 24. Ia hanya mengatakan apa yang terjadi bila itu terjadi. Juga, asumsi jarang bergerak sendirian: tahun penjualan lesu biasanya juga tahun piutang menumpuk dan bank lebih berhati-hati. Itu sebabnya perlu skenario.

## 8.3 Dua Asumsi Sekaligus

Tabel dua arah memperlihatkan interaksi. Ekuitas Pelita Jaya menurut tingkat diskonto dan pertumbuhan terminal:

| Tingkat diskonto | Terminal 2% | Terminal 4% | Terminal 6% |
|---|---|---|---|
| 19% | 112,4 | 128,4 | 149,3 |
| 22% | 79,8 | 90,0 | 102,8 |
| 25% | 55,8 | 62,7 | 71,1 |

Tabel ini menunjukkan bahwa ekuitas berada di antara 56 dan 149, dengan 90 di tengah. Selisih ujung ke ujung hampir tiga kali lipat, hanya dari dua asumsi yang keduanya taksiran.

Dua kebiasaan yang membantu:

- Sorot sel yang kamu anggap paling masuk akal, lalu tulis mengapa bukan sel lain.
- Tandai sel yang melewati batas keputusan. Misalnya bila keluarga hanya mau menjual di atas 100, hanya sel di 19% (ketiganya) dan 22% dengan terminal 6% yang memenuhi. Pertanyaannya menjadi: apakah kita percaya pada kondisi itu?

Jaga konsistensi asumsi. Pertumbuhan terminal tidak boleh melebihi tingkat diskonto, dan sebaiknya tidak jauh di atas pertumbuhan ekonomi jangka panjang. Angka acuan inflasi dan pertumbuhan ekonomi berubah, jadi **cek yang terbaru**.

## 8.4 Menghitung Terbalik

Daripada bertanya "berapa nilainya", tanyakan "apa yang harus benar agar harga ini masuk akal". Ini disebut **analisis titik impas asumsi**, atau DCF terbalik.

### Berapa FCF yang membuat ekuitas setara buku

Target ekuitas 300 berarti nilai perusahaan 395. Karena pola pertumbuhan sama, nilai perusahaan sebanding dengan FCF awal:

```
FCF dibutuhkan = 30 x 395 / 185,0 = sekitar 64
```

Pelita Jaya perlu menghasilkan arus kas bebas lebih dari dua kali lipat proyeksi sekarang agar nilainya setara ekuitas buku. Sekarang pertanyaannya konkret: bisakah penagihan dan persediaan diperbaiki sebanyak itu, dan apakah perbaikan itu berulang atau sekali saja? Pelepasan modal kerja terjadi sekali (FIN2); untuk menaikkan FCF secara tetap, yang harus membaik adalah margin, efisiensi yang bertahan, atau kebutuhan investasi.

### Berapa tingkat diskonto yang membuat ekuitas 150

Dengan mencoba-coba (atau fitur pencarian target di spreadsheet), ekuitas 150 membutuhkan tingkat diskonto sekitar 17,7%. Seorang penjual yang meminta 150 secara tersirat mengatakan bahwa pembeli seharusnya puas dengan 17,7%. Pembeli bisa bertanya: apa yang membuat usaha ini seaman itu?

### Kegunaan dalam perundingan

Hitungan terbalik memindahkan percakapan dari "punyaku mahal" melawan "punyamu murah" menjadi "asumsi mana yang kita percaya". Ia juga melindungimu dari diri sendiri: bila kamu sangat ingin membeli, hitung dulu apa yang harus benar, lalu lihat apakah kamu berani menuliskannya.

## 8.5 Skenario

**Skenario** adalah cerita yang utuh, dengan semua asumsi bergerak bersama sesuai cerita itu.

### Tiga cerita Pelita Jaya

| Unsur | Pesimis | Dasar | Optimis |
|---|---|---|---|
| Cerita | Pelanggan besar menunda bayar, bahan naik, harga sulit dinaikkan | Keadaan berjalan seperti sekarang | Penagihan membaik, ada jalur penjualan baru |
| FCF X3 | 22 | 30 | 38 |
| Pertumbuhan X4-X7 | 3% | 8% | 10% |
| Terminal | 3% | 4% | 4% |
| Tingkat diskonto | 24% | 22% | 21% |
| Ekuitas | 9,8 | 90,0 | 167,2 |

Dengan bobot 25%, 50%, 25%:

```
Nilai harapan = 0,25 x 9,8 + 0,50 x 90,0 + 0,25 x 167,2 = 89,3
```

Rata-ratanya dekat dengan kasus dasar, tetapi informasi terpenting ada pada sebarannya: ada cerita masuk akal di mana pemilik hampir tidak mendapat apa-apa. Keputusan yang hanya melihat 89 akan luput dari itu.

### Aturan menyusun skenario

1. Mulai dari cerita, baru angka. "Pesaing masuk dengan harga lebih rendah" lebih bisa diuji daripada "turun 20%".
2. Jaga konsistensi: penjualan turun biasanya berarti margin tertekan dan modal kerja ikut berubah.
3. Sertakan satu skenario yang tidak enak dan benar-benar mungkin, bukan bencana yang terlalu jauh.
4. Bobot adalah pendapat. Tulis siapa yang menetapkan dan mengapa. Coba bobot 40/40/20 dan lihat apakah keputusanmu berubah.
5. Jangan menambahkan diskon orang kunci di luar skenario bila kejadian itu sudah ada di cerita pesimis (bab 7).

```
Bobot 40/40/20: 0,4 x 9,8 + 0,4 x 90,0 + 0,2 x 167,2 = 73,4
```

### Skenario dan rencana tindakan

Setiap skenario sebaiknya disertai tanda awal dan tindakan. Contoh: bila piutang lewat tempo melewati batas yang disepakati selama dua bulan, keluarga menganggap diri sedang menuju skenario pesimis, menahan pengambilan pribadi, dan meninjau ulang rencana. Skenario yang hanya ada di lembar valuasi tidak berguna.

## 8.6 Dari Nilai ke Harga

Nilai adalah taksiran; harga adalah hasil kesepakatan (bab 1). Dalam akuisisi ada setidaknya empat angka yang berbeda.

| Angka | Arti |
|---|---|
| Nilai berdiri sendiri | Nilai usaha bila tetap dijalankan seperti sekarang |
| Nilai bagi pembeli tertentu | Berdiri sendiri ditambah manfaat gabungan, dikurangi biaya menggabungkan |
| Batas bawah penjual | Harga terendah yang masih lebih baik daripada tidak menjual |
| Harga transaksi | Titik yang disepakati di antara keduanya |

### Sinergi

**Sinergi** adalah tambahan arus kas yang hanya muncul bila dua usaha digabung. Contoh: pembeli Pelita Jaya adalah produsen dekorasi yang sudah punya gudang dan armada kirim. Ia memperkirakan penghematan 8 per tahun setelah pajak, mulai tahun kedua, tumbuh 4%, dan biaya penggabungan 10 pada tahun pertama. Karena sinergi lebih tidak pasti daripada arus kas yang sudah ada, ia memakai tingkat 24%.

```
Nilai penghematan pada akhir tahun 1 = 8 / (0,24 - 0,04) = 40,0
Nilai sekarang                       = 40,0 / 1,24        = 32,3
Biaya penggabungan                   = 10 / 1,24          =  8,1
Sinergi bersih                       = 24,2

Harga tertinggi ekuitas bagi pembeli = 90,0 + 24,2 = 114,2
```

Harga 114,2 adalah titik di mana pembeli **tidak mendapat apa-apa** dari membeli. Bila ia membayar 114, seluruh sinergi sudah diserahkan kepada penjual, sedangkan risiko mewujudkannya tetap ditanggung pembeli. Harga 100 berarti penjual menerima 10 dari sinergi 24,2 dan pembeli menyimpan 14,2 sebagai imbalan risiko.

### Sinergi yang sering dibesar-besarkan

- Penjualan silang: "pelanggan kami pasti membeli produk mereka". Buktikan dengan uji kecil.
- Penghematan tenaga kerja: ada orang di baliknya, ada kewajiban ketenagakerjaan (**cek aturan terbaru**), dan ada keahlian yang bisa hilang.
- Efek langsung: sinergi hampir selalu datang lebih lambat daripada rencana.

Uji: hitung ulang dengan sinergi separuh dan terlambat setahun. Kalau keputusan menjadi buruk, harga yang diusulkan terlalu tinggi.

### Batas untuk mundur

Tetapkan harga tertinggi **sebelum** berunding, tulis, dan beri tahu orang yang kamu percaya. Setelah berbulan-bulan dan mengeluarkan biaya pemeriksaan, godaan untuk "sekalian saja" sangat kuat. Biaya yang sudah keluar tidak akan kembali, dibeli atau tidak.

## 8.7 Jalur Transaksi Secara Singkat

Detailnya ada di ENT4 bab 5 dan 6. Dari sudut valuasi, yang penting adalah kapan angka berubah.

| Tahap | Apa yang terjadi | Peran valuasi |
|---|---|---|
| Penjajakan | Perjanjian kerahasiaan, ringkasan usaha | Rentang kasar |
| Penawaran awal | Surat minat (LOI) berisi harga indikatif dan syarat | Harga dengan asumsi tertulis |
| Due diligence | Pemeriksaan rinci | Asumsi diuji dan diperbarui |
| Perjanjian akhir | Jual-beli, pernyataan, jaminan | Harga, penyesuaian, pembayaran bertahap |
| Penutupan dan sesudahnya | Serah terima | Penyesuaian modal kerja, pengukuran target |

Dalam surat minat, tulis bahwa harga bergantung pada angka yang akan diperiksa, misalnya "berdasarkan arus kas dinormalkan sekitar X dan modal kerja sekitar Y". Tanpa itu, penurunan harga setelah pemeriksaan terasa seperti ingkar janji. Sebaliknya, jangan menawar tinggi dengan niat menurunkannya nanti setelah penjual terlanjur menolak peminat lain. Itu taktik yang merusak kepercayaan. Mengikat atau tidaknya suatu klausul adalah urusan hukum; gunakan ahli dan **cek aturan terbaru**.

## 8.8 Due Diligence sebagai Uji Asumsi

**Due diligence** (uji tuntas) adalah pemeriksaan sebelum mengikat diri. Bagi penilai, setiap pemeriksaan menjawab: asumsi mana dalam model yang dipertaruhkan?

### Rencanakan dari tornado

Karena FCF paling menentukan, pemeriksaan pertama diarahkan ke mutu laba: apakah penjualan benar terjadi, berulang, dan tertagih. Jangan menghabiskan minggu pertama menghitung kursi di kantor.

| Bidang | Pertanyaan inti | Bukti yang diminta | Asumsi yang diuji |
|---|---|---|---|
| Penjualan | Nyata dan berulang? | Mutasi bank, faktur, daftar pelanggan | Pertumbuhan, FCF |
| Margin | Biaya lengkap tercatat? | Nota pemasok, upah, sewa | FCF |
| Modal kerja | Piutang bisa ditagih, persediaan laku? | Daftar umur, hitung fisik | Modal kerja, harga |
| Utang dan kewajiban | Apa yang belum tercatat? | Perjanjian, konfirmasi, riwayat pajak | Jembatan harga |
| Hukum | Izin, sengketa, kepemilikan aset | Dokumen resmi | Kelangsungan |
| Orang | Siapa kunci, apakah akan tinggal? | Wawancara dengan izin | Skenario |
| Teknologi | Siapa pemilik kode, lisensi, keamanan | Perjanjian kerja, daftar lisensi | Biaya perbaikan |
| Data pribadi | Dikumpulkan dan disimpan dengan sah? | Kebijakan, akses, riwayat insiden | Risiko denda dan reputasi |

### Mutu laba: rekonsiliasi sederhana

Cocokkan penjualan yang dilaporkan dengan uang yang masuk.

```
Penjualan X2                          840
Dikurangi kenaikan piutang (120 - 70)  50
Uang dari pelanggan seharusnya        790
Setoran menurut mutasi bank           776  (ilustrasi temuan)
Selisih belum dijelaskan               14
```

Selisih bukan bukti kecurangan. Bisa jadi penjualan tunai yang dipakai langsung, pajak, atau retur. Tetapi ia harus dijelaskan sebelum angka penjualan dipercaya. Untuk tanda-tanda manipulasi dari sisi pendeteksian, lihat FIN1 bab 7.

### Menerjemahkan temuan

Setiap temuan masuk ke **satu** dari empat tempat.

| Temuan (ilustrasi) | Tempat yang tepat | Alasan |
|---|---|---|
| Gaji pemilik tercatat terlalu rendah | Arus kas | Berulang setiap tahun |
| Pesangon atau pajak tertunggak 12 | Dikurangkan seperti utang | Sekali, sudah timbul |
| Persediaan warna usang 15 | Modal kerja atau harga | Sekali, menurunkan yang diserahkan |
| Kemungkinan gugatan merek | Jaminan penjual atau penahanan dana | Belum pasti |
| Sewa pabrik habis dua tahun lagi, atas nama keluarga | Syarat sebelum penutupan | Tanpa itu arus kas tidak ada |

Ada temuan yang tidak bisa diselesaikan dengan harga. Dua buku yang berbeda, izin pokok yang tidak ada, atau penjual yang menolak memberi mutasi bank adalah alasan sah untuk mundur.

### Etika dan batas pemeriksaan

- Gunakan data hanya untuk menilai transaksi, simpan dengan akses terbatas, dan hapus sesuai perjanjian bila batal.
- Data pribadi karyawan dan pelanggan diberikan seperlunya, disamarkan bila bisa. Ketentuan perlindungan data **cek aturan terbaru**.
- Kalau pembeli adalah pesaing, jangan serahkan takaran, daftar harga pelanggan, atau kode sumber pada tahap awal.
- Jangan menghubungi pelanggan atau karyawan penjual tanpa izin.

### Bila kamu penjual

Siapkan ruang data sebelum diminta: laporan tiga tahun, mutasi bank, daftar aset, perjanjian, izin. Ungkapkan masalah yang kamu tahu. Masalah yang kamu sebutkan sendiri menjadi bahan penyesuaian; masalah yang ditemukan pembeli menjadi alasan tidak percaya pada semua angka lain.

## 8.9 Menjembatani ke Harga Ekuitas

Harga sering dirundingkan sebagai nilai perusahaan dengan syarat "bebas kas, bebas utang": pembeli membayar usahanya, penjual mengambil kas dan melunasi utang. Jembatannya:

```
Harga ekuitas = Nilai perusahaan
              - utang berbunga
              + kas
              - kewajiban setara utang
              +/- selisih modal kerja terhadap patokan
```

### Kewajiban setara utang

Ini kewajiban yang tidak diberi label utang tetapi akan menguras kas pembeli: pajak tertunggak, imbalan kerja yang sudah timbul, uang muka pelanggan yang barangnya belum dikirim, cicilan peralatan, dan perbaikan yang lama ditunda. Daftarnya harus disepakati, karena tidak ada definisi tunggal.

### Patokan modal kerja

Pembeli membayar usaha yang bisa berjalan esok harinya. Kalau penjual menagih habis piutang dan membiarkan persediaan menipis menjelang serah terima, ia membawa pergi kas yang seharusnya ikut. Karena itu disepakati **patokan modal kerja** (working capital peg).

Modal kerja operasi Pelita Jaya:

```
X1: piutang 70 + persediaan 110 - utang usaha 50 = 130
X2: piutang 120 + persediaan 160 - utang usaha 70 = 210
Rata-rata sederhana                              = 170
```

Patokan mana yang adil? 170 mengikuti rata-rata, 210 mengikuti keadaan terakhir. Penjual menyukai patokan rendah, pembeli patokan tinggi. Bila model DCF mengandaikan modal kerja awal 210, patokan harus 210, agar harga dan model sepakat. Bila saat penutupan modal kerja yang diserahkan 190, harga turun 20.

Waspadai pula musim: ambil rata-rata bulanan dua belas bulan bila penjualan musiman.

### Contoh jembatan

Ilustrasi: nilai perusahaan disepakati 185, utang 130, kas 35, temuan kewajiban setara utang 12, patokan modal kerja 210, diserahkan 200.

```
185 - 130 + 35 - 12 - 10 = 68
```

Ekuitas turun dari 90 ke 68 tanpa mengubah nilai perusahaan sama sekali. Penjual yang hanya mendengar "harga usahanya 185" bisa sangat kecewa. Jelaskan jembatan ini sejak awal. Perhatikan juga jaminan pribadi pada utang bank: penjual perlu memastikan jaminannya dilepas, bukan hanya utangnya dianggap pindah.

## 8.10 Struktur Pembayaran

Harga yang sama bisa bernilai berbeda tergantung kapan dan dengan syarat apa dibayar. Alasan memilih tiap bentuk ada di ENT4 bab 5 dan 6; di sini kita menghitung nilainya.

### Cicilan dari penjual

Penawaran: 100, dibayar 60 saat penutupan, 20 di akhir tahun 1, 20 di akhir tahun 2, tanpa bunga. Penjual menuntut 22% untuk uang yang berisiko.

```
Nilai sekarang = 60 + 20/1,22 + 20/1,22^2 = 89,8
```

"Seratus" itu bernilai sekitar 90 bagi penjual, sama dengan taksiran DCF. Ditambah risiko pembeli gagal bayar, penjual perlu jaminan yang bisa dieksekusi.

### Pembayaran tambahan bersyarat (earn-out)

**Earn-out** adalah bagian harga yang dibayar hanya bila target tercapai. Penawaran: 80 di muka dan 30 di akhir tahun 2 bila laba usaha mencapai target. Peluang tercapai ditaksir 60%.

```
Nilai sekarang tambahan = 30 x 60% / 1,22^2 = 12,1
Total nilai sekarang    = 80 + 12,1          = 92,1
```

Tawaran ini "110" di judulnya, tetapi bernilai sekitar 92. Earn-out berguna menjembatani perbedaan asumsi: penjual yang yakin pada skenario optimis diberi kesempatan membuktikannya. Risikonya sengketa. Tentukan sejak awal: ukuran persisnya, cara menghitung, siapa yang mengendalikan usaha selama periode, biaya apa yang boleh dibebankan, hak penjual memeriksa buku, dan penyelesaian bila berbeda pendapat.

### Dana ditahan

Sebagian harga disimpan pihak ketiga untuk menutup klaim atas pernyataan yang ternyata tidak benar. Misalnya 10 dari 90 ditahan 18 bulan. Bila peluang klaim kecil, nilai bagi penjual turun sedikit karena waktu; bila penjual tahu ada masalah dan tidak mengungkapkannya, penahanan itu tidak akan cukup untuk melindungi nama baiknya.

### Mampukah dibayar dari arus kas

Bila pembeli meminjam untuk membeli, periksa apakah arus kas menutup cicilan dengan bantalan, pada skenario pesimis, bukan hanya dasar. Pada contoh kita FCF dasar 30 dan utang lama 130 sudah ada. Menambah utang pembelian di atasnya sangat berisiko. Hitungan cakupan cicilan ada di ENT4 bab 5 dan FIN2.

## 8.11 Ringkasan Valuasi Satu Halaman

```
RINGKASAN VALUASI - PELITA JAYA (ilustrasi; tanggal akhir X2)
Tujuan            : pertimbangan menjual seluruh ekuitas
Metode utama      : DCF; pembanding dan aset sebagai pemeriksa
Kasus dasar       : ekuitas 90 (nilai perusahaan 185)
Rentang skenario  : 10 - 167
Pendorong utama   : FCF X3, tingkat diskonto
Penyesuaian       : orang kunci sudah di 22% (premi 4%); likuiditas belum
Belum diperiksa   : mutu penjualan, kewajiban setara utang, status sewa
Syarat mutlak     : mutasi bank cocok; izin dan sewa jelas
Batas mundur      : (diisi pemilik sebelum berunding)
Keputusan berikut : perbaiki penagihan 12 bulan, nilai ulang
```

### Menyandingkan metode

Sebelum menulis satu angka di ringkasan, letakkan hasil metode lain di sebelahnya. Dari bab 6, untuk Pelita Jaya (ilustrasi):

| Cara pandang | Ekuitas | Pertanyaan yang dijawab |
|---|---|---|
| Nilai buku | 300 | Apa yang tercatat? |
| Aset bersih disesuaikan | 228 | Berapa nilai harta dikurangi kewajiban sekarang? |
| DCF kasus dasar | 90 | Berapa nilai arus kas bila usaha diteruskan? |
| Likuidasi tertib | 45 | Berapa yang tersisa bila ditutup dengan rapi? |

Jangan merata-ratakan keempatnya. Masing-masing mengandaikan tindakan yang berbeda. Di sini DCF di atas likuidasi tertib, sehingga meneruskan masih lebih baik daripada menutup, tetapi aset bersih jauh di atas DCF, sehingga layak ditanyakan apakah sebagian harta bisa dibuat bekerja lebih keras atau dilepas tanpa mengganggu produksi. Penjual yang membawa angka 228 dan pembeli yang membawa angka 90 sedang berbicara tentang dua hal. Pembeli yang berniat meneruskan usaha tidak memperoleh uang dari harta yang tidak bisa dijualnya tanpa menghentikan produksi.

Kalau pembanding (bab 5) memberi angka yang lain lagi, periksa dulu definisi laba yang dipakai, terutama gaji pengelola dan sewa, sebelum menyimpulkan salah satu metode keliru. Ringkasan yang baik menyebut metode utama, alasan memilihnya, dan sebab selisih dengan metode pemeriksa.

### Dua catatan tentang rentang

Ingat bahwa rentang skenario di atas belum memuat diskon likuiditas. Bila diskon dari bab 7 diterapkan, angkanya turun lagi, dan perlu ditulis terpisah agar terlihat.

### Menjual sekarang, memperbaiki dulu, atau tidak menjual

Valuasi membandingkan pilihan. Misalkan keluarga menunda setahun untuk memperbaiki penagihan dan alih keahlian, dengan harapan ekuitas naik dari 90 menjadi 130 pada akhir tahun. Nilai sekarangnya, dengan 22%:

```
130 / 1,22 = 106,6
```

Ini lebih tinggi daripada 90, tetapi belum memperhitungkan peluang gagal. Bila peluang perbaikan berhasil 60% dan bila gagal ekuitas tetap 90:

```
(0,6 x 130 + 0,4 x 90) / 1,22 = 93,4
```

Keunggulannya menyempit menjadi 3,4. Catatan: hitungan ini mengabaikan arus kas yang diterima keluarga selama setahun itu dan pengeluaran perbaikan. Lengkapi keduanya sebelum memutuskan. Dan ada hal di luar angka: keinginan Pak Hasan, pekerjaan karyawan, dan arti usaha bagi keluarga (FAM1).

## 8.12 Akuisisi oleh Usaha Kecil: Studio Kanvas

Studio Kanvas (fiktif) ditawari membeli sebuah akun media kecil beserta daftar pelanggan buletinnya seharga 150. Penjual menunjukkan pendapatan iklan setahun terakhir.

Raka membuat pertanyaan dari sisi valuasi:

- Berapa pendapatan yang tetap ada bila penjual berhenti menulis? Ini orang kunci.
- Berapa bergantung pada satu platform? Perubahan algoritme bisa menghapus jangkauan; ini skenario, bukan hal kecil.
- Apakah pelanggan buletin memberi persetujuan yang mencakup pemindahan data ke pemilik baru? Bila tidak, daftar itu tidak boleh dianggap aset. **Cek aturan terbaru** tentang data pribadi.
- Siapa pemilik hak atas tulisan, foto, dan musik lama?
- Apakah angka pembaca bisa diverifikasi langsung dari dasbor, bukan tangkapan layar?

Skenario (ilustrasi terpisah): bertahan 220, merosot 60, peluang merosot 50%.

```
Nilai harapan = 0,5 x 220 + 0,5 x 60 = 140
```

Di bawah harga minta 150, sebelum biaya penggabungan. Sinta mengusulkan 90 di muka dan 70 setelah setahun bila pendapatan bertahan:

```
Nilai sekarang, peluang bertahan 50%, tingkat 25%:
90 + 0,5 x 70 / 1,25 = 118
```

Pembeli membayar lebih sedikit dalam nilai harapan, penjual mendapat peluang menerima total 160 bila keyakinannya benar. Perbedaan pendapat soal masa depan diubah menjadi taruhan yang dibagi.

## 8.13 Merger: Membagi Porsi

Dalam **merger**, dua usaha digabung dan pemilik keduanya memegang porsi di usaha gabungan. Tidak ada uang tunai yang berpindah, sehingga yang dirundingkan adalah persentase. Akibat bagi hubungan dan orang dibahas di ENT4 bab 6; di sini hitungannya.

Ilustrasi terpisah: usaha A bernilai ekuitas 360 berdiri sendiri, usaha B 240, dan sinergi bersih ditaksir 100.

```
Nilai gabungan = 360 + 240 + 100 = 700

Porsi menurut nilai berdiri sendiri: A 60%, B 40%
A memperoleh 60% x 700 = 420   (naik 60)
B memperoleh 40% x 700 = 280   (naik 40)
```

### Rentang porsi yang masih masuk akal

Tiap pihak tidak mau menerima kurang daripada yang sudah ia punya.

```
Porsi minimum B = 240 / 700       = 34,3%
Porsi maksimum B = 1 - 360 / 700  = 48,6%
```

Di luar rentang itu salah satu pihak lebih baik tidak bergabung. Di dalamnya, porsi adalah pembagian sinergi. Bila sinergi ternyata nol, nilai gabungan 600, dan porsi 35% untuk B memberinya 210, lebih kecil daripada 240 yang ia lepaskan.

### Yang membuat perbandingan adil

- Kedua usaha dinilai dengan metode, tanggal, dan asumsi yang sejalan. Menilai usaha sendiri dengan skenario optimis dan usaha pihak lain dengan skenario dasar adalah cara cepat merusak kepercayaan.
- Utang, kas, dan modal kerja masing-masing dibereskan dengan jembatan seperti 8.9.
- Bila nilai B sangat bergantung pada satu orang, sebagian porsinya bisa diberikan bertahap selama ia bertahan.
- Hak suara, keputusan buntu, dan jalan keluar disepakati bersama porsinya. Porsi 40% tanpa hak apa pun bernilai lain daripada 40% dengan hak veto (bab 7).

## 8.14 Pemeriksaan yang Bisa Kamu Kerjakan Sendiri

Ahli diperlukan untuk hukum, pajak, dan transaksi besar. Tetapi beberapa uji sederhana bisa kamu lakukan lebih dulu, dan hasilnya menentukan apakah membayar ahli masih sepadan. Semua dilakukan dengan izin penjual.

### Uji kas masuk tiga bulan

Ambil tiga bulan, termasuk satu bulan sepi. Jumlahkan penjualan tercatat, lalu cocokkan dengan setoran bank dan catatan tunai. Ambil sepuluh faktur acak dan telusuri dari pesanan, pengiriman, sampai uang diterima. Sebaliknya, ambil sepuluh setoran dan cari fakturnya. Arah kedua menangkap uang yang masuk bukan dari penjualan, misalnya pinjaman pemilik yang menyamar sebagai pendapatan.

### Uji persediaan

Hitung fisik barang bernilai terbesar. Tanyakan kapan terakhir terjual. Barang yang belum bergerak setahun dicatat terpisah dan dinilai lebih rendah. Untuk pabrik lilin, warna pesanan khusus yang dibatalkan bisa tercatat sebesar biaya tetapi nyaris tidak laku.

### Uji biaya yang hilang

Daftar biaya yang wajar ada pada usaha sejenis, lalu cari di catatan: sewa (termasuk tempat milik keluarga yang dipakai gratis), gaji pemilik, perawatan mesin, izin, dan asuransi. Biaya yang tidak muncul tidak berarti tidak ada. Pembeli akan menanggungnya sejak hari pertama.

### Uji pertanyaan yang sama kepada orang berbeda

Tanyakan kepada pemilik dan, bila diizinkan, kepada penanggung jawab produksi: bulan paling ramai, masalah mutu terakhir, pemasok yang sulit. Jawaban yang berbeda jauh bukan tanda bohong, tetapi tanda ada yang perlu digali.

### Menuliskan hasil

Untuk tiap uji tulis: apa yang diperiksa, sampelnya, hasilnya, apa yang tidak bisa diperiksa, dan asumsi model yang terpengaruh. Uji sampel kecil tidak membuktikan seluruhnya benar. Katakan demikian dalam ringkasan.

## 8.15 Sesudah Transaksi: Menguji Asumsimu Sendiri

Valuasi yang baik meninggalkan daftar asumsi yang bisa diperiksa kemudian. Ukurnya bukan untuk mencari siapa yang salah, melainkan supaya taksiran berikutnya lebih baik. Kebiasaan ini berguna juga bila tidak ada transaksi sama sekali.

| Asumsi saat menilai | Ukuran yang dipantau | Frekuensi | Tindakan bila meleset |
|---|---|---|---|
| Penjualan tumbuh sesuai rencana | Penjualan terhadap bulan yang sama tahun lalu | Bulanan | Tinjau harga dan pelanggan |
| Modal kerja terkendali | Lama tagih dan umur persediaan | Bulanan | Terapkan kebijakan FIN2 |
| Orang kunci dialihkan | Batch yang dikerjakan tanpa pendampingan | Triwulanan | Tambah latihan, tunda pelepasan |
| Sinergi terwujud | Penghematan nyata terhadap rencana 8 per tahun | Triwulanan | Hitung ulang, jangan tambah biaya |
| Pelanggan bertahan | Pelanggan lama yang memesan lagi | Triwulanan | Hubungi yang berhenti |

Simpan lembar valuasi asli tanpa diubah, lalu tambahkan catatan bertanggal. Godaan untuk "mengingat" bahwa dulu kita memperkirakan lebih hati-hati sangat besar. Setahun kemudian bandingkan FCF nyata dengan 30. Bila jauh berbeda, cari apakah sebabnya kejadian, atau cara normalisasinya yang keliru.

## 8.16 Latihan Terbimbing: Menguji Valuasi Toko Kecil

**Keadaan (kasus fiktif, angka ilustrasi terpisah, Rp juta).** Toko perlengkapan kerajinan punya FCF tahun depan 20, tumbuh 4% selamanya, tingkat diskonto 24%, utang 30, kas 5. Pemiliknya mendapat tawaran 110 untuk seluruh ekuitas. Kerjakan sebelum membaca.

### Kasus dasar

```
Nilai perusahaan = 20 / 0,20 = 100
Ekuitas          = 100 - 30 + 5 = 75
```

### Sensitivitas

| Asumsi | Rendah - tinggi | Ekuitas rendah | Ekuitas tinggi |
|---|---|---|---|
| FCF | 16 - 24 | 55,0 | 95,0 |
| Tingkat diskonto | 27% - 21% | 62,0 | 92,6 |

Tidak satu pun ujung mencapai 110. Ini temuan penting: tawaran itu tidak bisa dijelaskan oleh satu asumsi yang sedikit lebih baik.

### Hitungan terbalik

```
Nilai perusahaan agar ekuitas 110 = 110 + 25 = 135
FCF dibutuhkan = 135 x 0,20 = 27
```

Pembeli tersirat percaya FCF 27, sepertiga di atas perkiraan pemilik.

### Menafsirkan

Ada beberapa penjelasan, dan masing-masing menuntut tindakan berbeda. Pembeli mungkin punya sinergi, misalnya toko lain di dekatnya. Ia mungkin memakai tingkat diskonto lebih rendah. Ia mungkin belum memeriksa, dan harga akan turun setelah pemeriksaan. Atau pemilik terlalu pesimis terhadap usahanya sendiri.

Pemilik sebaiknya bertanya: berapa yang dibayar di muka, apa syaratnya, bagaimana jembatan harga dari 110 ke uang yang diterima, dan apa yang akan diperiksa. Jangan berhenti melayani pelanggan atau mengumumkan penjualan sebelum ada perjanjian. Menerima harga bagus itu wajar. Menyembunyikan masalah agar harga itu bertahan tidak.

## 8.17 Studi Kasus

### Kasus 1: Angka bagus dari model yang dipaksa

Kasus fiktif. Seorang pemilik kafe ingin usahanya bernilai 500. Penasihat yang ingin menyenangkannya menaikkan pertumbuhan, menurunkan tingkat diskonto, dan menaikkan pertumbuhan terminal sampai angka tercapai. Setiap perubahan kecil, masing-masing tampak bisa dibela.

Calon pembeli menghitung terbalik dan menunjukkan bahwa angka 500 membutuhkan penjualan tumbuh cepat bertahun-tahun tanpa tambahan gerai, sementara kapasitas tempat sudah hampir penuh. Perundingan berhenti dan pemilik kehilangan waktu setahun.

Pelajaran: model yang dibangun mundur dari angka keinginan tidak bertahan terhadap pertanyaan pertama. Tetapkan asumsi sebelum melihat hasil.

### Kasus 2: Temuan yang mengubah harga, bukan nilai

Kasus fiktif. Pembeli sebuah usaha katering menyepakati nilai perusahaan 600. Pemeriksaan menemukan uang muka pesanan 45 yang sudah diterima penjual untuk acara yang belum dilaksanakan, dan persediaan bahan yang jauh di bawah biasanya. Penjual merasa pembeli menurunkan harga secara curang.

Kuncinya ada di surat minat yang tidak menyebut patokan modal kerja maupun perlakuan uang muka. Secara ekonomi pembeli benar: ia harus melayani acara tanpa menerima uangnya. Tetapi ketiadaan kesepakatan awal membuat koreksi yang wajar terasa seperti jebakan. Keduanya akhirnya membagi selisih persediaan dan mengurangkan uang muka penuh.

Pelajaran: jembatan harga disepakati sebelum pemeriksaan, bukan sesudahnya.

### Kasus 3: Mundur di minggu terakhir

Kasus fiktif. Dina membantu keluarga menjajaki pembelian bengkel cetakan lilin milik orang lain. Dua bulan pemeriksaan berjalan baik sampai penjual tidak bisa menunjukkan bukti kepemilikan atas mesin utama dan meminta dibayar ke rekening pihak lain. Keluarga sudah membayar jasa pemeriksa dan sudah bercerita kepada pelanggan.

Mereka mundur. Biaya pemeriksaan hilang, tetapi itu harga informasi. Seandainya diteruskan, yang hilang adalah seluruh harga pembelian. Daftar syarat mutlak yang ditulis sebelumnya membuat keputusan itu lebih mudah diambil.

## 8.18 Kesalahan Umum

- Menyajikan satu angka tanpa rentang.
- Menguji asumsi dengan rentang sembarang lalu menyimpulkan mana yang paling penting.
- Mengubah banyak asumsi tanpa cerita yang konsisten.
- Menganggap rata-rata berbobot sebagai ramalan, dan melupakan sebarannya.
- Membayar seluruh sinergi kepada penjual.
- Menyamakan nilai perusahaan dengan uang yang diterima penjual.
- Melupakan patokan modal kerja dan kewajiban setara utang.
- Menilai tawaran dari angka judulnya tanpa menghitung waktu dan syarat.
- Melanjutkan transaksi buruk karena sudah banyak biaya keluar.
- Memperlakukan due diligence sebagai daftar centang, bukan uji asumsi.
- Menyalahgunakan data yang diperoleh saat pemeriksaan.

## Rangkuman

- Sensitivitas menunjukkan asumsi yang paling menentukan; skenario menunjukkan cerita yang mungkin terjadi bersama.
- Hitungan terbalik menanyakan apa yang harus benar agar suatu harga masuk akal.
- Nilai berdiri sendiri, nilai bagi pembeli, dan harga transaksi adalah tiga hal. Sinergi tidak pasti dan jangan dibayarkan seluruhnya.
- Due diligence menguji asumsi; setiap temuan masuk ke arus kas, kewajiban, harga, atau syarat.
- Harga ekuitas diperoleh dari nilai perusahaan dikurangi utang, ditambah kas, lalu disesuaikan.
- Pembayaran tertunda atau bersyarat bernilai lebih kecil daripada angka judulnya.
- Tentukan batas mundur sebelum berunding.

### Peta seluruh mata kuliah

Bab 1 membedakan nilai dan harga. Bab 2 menyiapkan arus kas bebas. Bab 3 memproyeksikannya. Bab 4 menentukan tingkat diskonto. Bab 5 dan 6 memberi pemeriksa dari pembanding dan aset. Bab 7 menyesuaikan untuk ciri usaha kecil. Bab 8 menguji semuanya dan membawanya ke meja transaksi. Kalau kamu hanya mengingat satu hal: tunjukkan asumsimu, agar orang bisa membantah dengan bukti.

## Glosarium

| Istilah | Arti |
|---|---|
| Analisis sensitivitas | Melihat perubahan hasil ketika asumsi diubah |
| Diagram tornado | Sensitivitas yang diurutkan menurut lebar dampak |
| Skenario | Cerita utuh dengan asumsi yang bergerak bersama |
| DCF terbalik | Mencari asumsi yang dibutuhkan agar suatu harga masuk akal |
| Sinergi | Tambahan arus kas yang hanya muncul karena penggabungan |
| Due diligence | Pemeriksaan sebelum mengikat diri |
| EBITDA | Laba sebelum bunga, pajak, penyusutan, dan amortisasi |
| Kewajiban setara utang | Kewajiban yang mengurangi harga seperti utang |
| Patokan modal kerja | Tingkat modal kerja yang harus diserahkan saat penutupan |
| Earn-out | Bagian harga yang dibayar bila target tercapai |
| LOI | Surat minat berisi harga indikatif dan syarat pokok |

## Soal Latihan

### A. Konsep

1. Apa perbedaan analisis sensitivitas dan skenario, dan kapan masing-masing dipakai?
2. Mengapa rata-rata berbobot skenario saja tidak cukup untuk mengambil keputusan?
3. Mengapa membayar seluruh sinergi kepada penjual merugikan pembeli secara risiko?
4. Apa fungsi patokan modal kerja?
5. Mengapa temuan due diligence harus dimasukkan ke satu tempat saja?

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah, dalam Rp juta.

6. FCF tahun depan 40 tumbuh 4% selamanya, utang 80, kas 20. Hitung nilai ekuitas pada tingkat diskonto 20% dan 23%. Berapa persen turunnya?
7. Tiga skenario ekuitas: 60 (30%), 110 (50%), 180 (20%). Hitung nilai harapan. Berapa nilai harapan bila bobot menjadi 50%, 35%, 15%?
8. Dari soal 6 pada tingkat 23%, berapa FCF tahun depan yang dibutuhkan agar ekuitas 190?
9. Nilai berdiri sendiri 180. Sinergi 10 per tahun setelah pajak mulai akhir tahun 1, tetap selamanya, tingkat 25%. Biaya penggabungan 12 dibayar saat penutupan. Hitung harga tertinggi dan bagian sinergi yang dinikmati pembeli bila harga 200.
10. Nilai perusahaan 300, utang 80, kas 20, kewajiban setara utang 10, patokan modal kerja 100, diserahkan 90. Hitung harga ekuitas. Lalu penjual ditawari alternatif: 200 di muka ditambah 40 di akhir tahun 2 dengan peluang 50%, tingkat 20%. Bandingkan dengan harga ekuitas tunai itu.

### C. Kasus

11. Sebuah toko bahan kue (kasus fiktif) ditawarkan 400 untuk seluruh ekuitas. DCF-mu memberi 280 pada kasus dasar, dengan skenario 150, 280, dan 420. Penjual menunjukkan laba naik tajam dalam enam bulan terakhir. Jelaskan pemeriksaan yang kamu prioritaskan, struktur tawaran yang kamu usulkan, batas mundur, dan alasanmu.
12. Pabrik Lilin Pelita Jaya didekati pembeli yang menawar 110 untuk seluruh ekuitas: 70 di muka, 20 setelah setahun, dan 20 setelah dua tahun bila laba usaha mencapai target. Peluang target 50%, tingkat 22%. Pak Hasan diminta tetap bekerja dua tahun. Hitung nilai sekarangnya, bandingkan dengan 90, dan susun daftar hal yang harus dirundingkan sebelum menjawab. Anggap cicilan tahun pertama pasti dibayar.

## Tugas Lapangan: Valuasi Utuh Satu Usaha

Gabungkan bab 1 sampai 8 untuk usaha keluargamu atau usahamu sendiri.

1. Tulis tujuan valuasi dan tanggalnya.
2. Susun arus kas bebas dinormalkan dari data yang ada. Tandai mana yang terverifikasi dan mana perkiraan.
3. Buat DCF sederhana, tabel tornado empat asumsi, dan tabel dua arah.
4. Susun tiga skenario dengan cerita, tanda awal, dan tindakan.
5. Lakukan satu uji mutu laba: cocokkan penjualan tercatat dengan uang masuk satu bulan.
6. Buat daftar kewajiban setara utang dan patokan modal kerja.
7. Tulis ringkasan satu halaman seperti 8.11, lalu diskusikan dengan pemilik. Catat asumsi yang dibantah dan buktinya.

Jaga kerahasiaan. Jangan unggah laporan, mutasi bank, atau data pelanggan ke layanan yang tidak disetujui pemiliknya. Bila hasilnya akan dipakai untuk transaksi, pajak, atau sengketa, gunakan penilai dan ahli yang berwenang.

## Bacaan Lanjutan

- Tim Koller, Marc Goedhart, dan David Wessels, *Valuation: Measuring and Managing the Value of Companies*, McKinsey and Company, Wiley.
- Aswath Damodaran, *Investment Valuation*, Wiley.
- Joshua Rosenbaum dan Joshua Pearl, *Investment Banking*, Wiley. Tentang pembanding, transaksi, dan proses M&A.
- Richard S. Ruback dan Royce Yudkoff, *HBR Guide to Buying a Small Business*, Harvard Business Review Press.
