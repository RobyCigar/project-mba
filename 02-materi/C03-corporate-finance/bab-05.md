# Bab 5. Capital Budgeting

> C03 Corporate Finance. Bab ini memakai present value dan anuitas dari bab 2, serta tingkat diskonto dari bab 4. Siapkan spreadsheet. Semua angka usaha di bab ini adalah **angka ilustrasi** (ilustrasi terpisah), bukan data Pelita Jaya yang sebenarnya.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan apa itu capital budgeting dan mengapa keputusannya berbeda dari belanja rutin.
2. Menghitung dan menafsirkan net present value (NPV).
3. Menghitung internal rate of return (IRR) dan mengenali kapan angkanya menyesatkan.
4. Menghitung payback dan discounted payback, serta tahu apa yang tidak dilihat keduanya.
5. Memilih di antara proyek yang saling meniadakan, berumur berbeda, atau bersaing memperebutkan dana terbatas.
6. Menyusun satu halaman usulan investasi yang bisa diperdebatkan secara sehat di meja keluarga atau tim.

## Cara Belajar Bab Ini

Sediakan satu sampai dua minggu. Jangan hanya membaca tabelnya. Ketik ulang arus kas di spreadsheet, hitung dengan rumus sendiri, lalu cocokkan. Fungsi yang akan sering dipakai adalah NPV, IRR, dan MIRR. Kalau hasilmu berbeda sedikit, biasanya karena pembulatan. Kalau berbeda jauh, periksa apakah modal awal ikut terdiskonto.

Di bab ini arus kas **sudah diberikan**. Cara menyusunnya dari rencana usaha, beserta ketidakpastiannya, dibahas di bab 6. Pemisahan ini sengaja, supaya kamu menguasai alat ukurnya dulu sebelum mengisi alat itu dengan taksiranmu sendiri.

## 5.1 Apa Itu Capital Budgeting

**Capital budgeting** (penganggaran modal) adalah proses memutuskan investasi yang uangnya keluar sekarang, tetapi manfaatnya datang selama beberapa tahun. Membeli alat tuang lilin, mesin cetak, kendaraan antar, atau membangun produk software termasuk di dalamnya. Membeli parafin untuk pesanan minggu depan tidak, karena itu urusan modal kerja (bab 7).

Keputusan jenis ini perlu perlakuan khusus karena empat alasan:

- **Nilainya besar** dibanding kas usaha.
- **Sulit dibatalkan.** Mesin bekas biasanya dijual jauh di bawah harga beli.
- **Dampaknya panjang.** Keputusan tahun ini menentukan biaya dan kemampuan usaha beberapa tahun ke depan.
- **Berdasarkan taksiran.** Tidak ada satu pun arus kas masa depan yang sudah pasti.

### Jenis keputusan

| Jenis | Contoh di pabrik lilin | Contoh di software company | Kesulitan khas |
|---|---|---|---|
| Penggantian | Alat leleh lama diganti yang serupa | Laptop tim diganti | Menghitung biaya kalau tidak diganti |
| Penghematan | Alat tuang yang mengurangi tumpahan dan cacat | Otomatisasi pengujian | Penghematan sering hanya di atas kertas |
| Perluasan | Menambah cetakan untuk produk laris | Merekrut tim kedua untuk proyek klien | Apakah pesanannya ada |
| Produk atau pasar baru | Lilin aromaterapi untuk hotel | Produk AI berlangganan | Sebaran hasil sangat lebar |
| Kewajiban | Perbaikan instalasi listrik demi keselamatan | Perbaikan keamanan data | Tidak menghasilkan arus kas, tetap harus dilakukan |

Untuk jenis terakhir, pertanyaannya bukan "layak atau tidak", melainkan "cara mana yang paling murah untuk memenuhi kewajiban itu".

### Alur keputusan yang sehat

1. Tulis masalah atau peluangnya, bukan langsung barangnya. "Penuangan lambat dan banyak cacat" lebih baik daripada "butuh mesin".
2. Daftar minimal tiga pilihan, termasuk **tidak melakukan apa-apa** dan versi kecil atau sewa.
3. Taksir arus kas tiap pilihan.
4. Tetapkan tingkat diskonto sesuai risikonya, sebelum melihat hasil.
5. Hitung ukuran kelayakan.
6. Uji asumsi (bab 6).
7. Putuskan, tulis alasannya, lalu periksa hasilnya setelah berjalan.

Langkah 2 paling sering dilompati. Kalau hanya ada satu usulan di meja, diskusinya berubah menjadi "setuju atau tidak setuju dengan orang yang mengusulkan".

### "Tidak melakukan apa-apa" tidak selalu nol

Kalau alat leleh sudah sering macet, memilih tidak mengganti bukan berarti arus kas tetap seperti sekarang. Produksi bisa tertunda, pesanan hilang, dan biaya perbaikan naik. Pembanding yang benar adalah apa yang **akan terjadi** bila investasi tidak dilakukan, bukan apa yang terjadi hari ini.

## 5.2 Net Present Value

**Net present value** (NPV, nilai sekarang bersih) adalah nilai sekarang seluruh arus kas masuk dikurangi nilai sekarang seluruh arus kas keluar.

```
NPV = CF0 + CF1/(1+r) + CF2/(1+r)^2 + ... + CFn/(1+r)^n

CF0 = arus kas hari ini (biasanya negatif)
r   = tingkat diskonto sesuai risiko proyek
```

Aturannya sederhana:

- NPV lebih dari nol: proyek menambah nilai. Terima.
- NPV sama dengan nol: proyek hanya menutup biaya modal. Netral.
- NPV kurang dari nol: proyek mengurangi nilai. Tolak, kecuali ada alasan lain yang ditulis terang-terangan.

NPV nol bukan berarti "tidak untung". Penyedia dana tetap mendapat imbal hasil sebesar r, persis sebanding dengan risikonya. Hanya tidak ada kelebihan di atas itu.

### Contoh: alat tuang penghemat

Dina (fiktif) menimbang alat tuang seharga Rp 40 juta. Taksirannya, alat itu menghemat lilin tumpah dan jam lembur senilai Rp 14 juta per tahun selama 5 tahun, tanpa nilai sisa. Karena ini proyek penghematan yang risikonya lebih rendah daripada rata-rata, ia memakai 15%, yaitu kelas "penggantian dan penghematan" dari bab 4.

| Tahun | Arus kas (Rp juta) | Nilai sekarang pada 15% |
|---|---|---|
| 0 | -40 | -40,00 |
| 1 | 14 | 12,17 |
| 2 | 14 | 10,59 |
| 3 | 14 | 9,21 |
| 4 | 14 | 8,00 |
| 5 | 14 | 6,96 |
| NPV | | **+6,93** |

Artinya: membeli alat ini setara dengan menambah kekayaan usaha sekitar Rp 6,9 juta **hari ini**, setelah modal kembali dan setelah pemilik mendapat imbal hasil 15%.

Di spreadsheet:

```
=NPV(15%; B2:B6) + B1
B1 = -40 (tahun 0), B2:B6 = arus kas tahun 1 sampai 5
```

Fungsi NPV di spreadsheet menganggap angka pertama terjadi **satu periode dari sekarang**. Karena itu modal awal ditambahkan di luar fungsi. Ini salah satu kesalahan paling sering.

### Mengapa NPV menjadi patokan utama

- Memperhitungkan waktu dan risiko.
- Memakai seluruh arus kas, sampai tahun terakhir.
- Hasilnya dalam rupiah, jadi langsung menjawab "usaha bertambah kaya berapa".
- Bisa dijumlahkan. NPV dua proyek yang tidak saling memengaruhi adalah jumlah NPV masing-masing.

### NPV peka terhadap tingkat diskonto

| Tingkat diskonto | NPV alat tuang (Rp juta) |
|---|---|
| 10% | +13,07 |
| 15% | +6,93 |
| 20% | +1,87 |
| 25% | -2,35 |

Kurva yang menghubungkan tingkat diskonto dengan NPV disebut **NPV profile**. Untuk proyek biasa (keluar dulu, masuk kemudian), NPV turun saat tingkat diskonto naik. Titik potongnya dengan nol ada di antara 20% dan 25%. Titik itu adalah IRR.

### Kapan NPV menyesatkan

NPV paling kokoh secara logika, tetapi tetap bisa menipu dalam praktik.

- **Arus kas asal-asalan.** Rumus yang rapi tidak memperbaiki taksiran yang dikarang.
- **Angka tunggal memberi kesan pasti.** "NPV Rp 6,93 juta" sebenarnya berarti "sekitar segitu kalau semua asumsi benar".
- **Ukuran modal tidak terlihat.** NPV Rp 7 juta dari modal Rp 40 juta berbeda sekali dengan NPV Rp 7 juta dari modal Rp 700 juta. Yang kedua nyaris tanpa bantalan.
- **Kas di tengah jalan tidak terlihat.** Proyek ber-NPV besar bisa membuat usaha kehabisan kas pada tahun pertama.
- **Keluwesan tidak terhitung.** Peluang untuk berhenti, menunda, atau memperluas tidak muncul di hitungan dasar.

## 5.3 Internal Rate of Return

**Internal rate of return** (IRR) adalah tingkat diskonto yang membuat NPV sama dengan nol. Bisa dibaca sebagai imbal hasil tahunan yang tertanam di dalam arus kas proyek.

```
0 = CF0 + CF1/(1+IRR) + ... + CFn/(1+IRR)^n

Spreadsheet: =IRR(B1:B6)
```

Aturannya: terima bila IRR lebih besar daripada biaya modal proyek. Untuk alat tuang, IRR sekitar 22,1%, di atas 15%, jadi diterima. Keputusannya sama dengan NPV.

### Mengapa orang menyukai IRR

Persentase mudah diucapkan dan dibandingkan. "Alat ini memberi 22%, pinjaman bank 14%" langsung dipahami siapa saja. IRR juga memberi gambaran bantalan: kalau biaya modal ternyata 18% dan bukan 15%, proyek masih lolos.

Tetapi pembandingnya harus biaya modal sesuai risiko proyek, bukan bunga bank. Kamu sudah melihat alasannya di bab 4.

### Menghitung IRR tanpa fungsi

Coba dua tingkat, satu memberi NPV positif dan satu negatif, lalu cari di tengahnya. Dari tabel di atas, NPV pada 20% adalah +1,87 dan pada 25% adalah -2,35.

```
IRR kira-kira = 20% + (1,87 / (1,87 + 2,35)) x 5% = sekitar 22,2%
```

Ini interpolasi, sedikit berbeda dari hasil tepat 22,1% karena NPV profile melengkung. Untuk usaha, selisih sekecil itu tidak penting.

## 5.4 Kapan IRR Menyesatkan

### Jebakan 1: ukuran proyek berbeda

Dua mesin cetak untuk pekerjaan yang sama. Hanya boleh pilih satu, sehingga keduanya disebut **mutually exclusive** (saling meniadakan). Biaya modal 17,5%, umur 5 tahun.

| Mesin | Modal (Rp juta) | Arus kas per tahun | IRR | NPV (Rp juta) |
|---|---|---|---|---|
| Kecil | 30 | 12 | 28,6% | +7,96 |
| Besar | 90 | 33 | 24,3% | +14,38 |

IRR memilih mesin kecil. NPV memilih mesin besar. Yang benar: mesin besar, karena menambah nilai lebih banyak, selama dananya tersedia dan pesanannya memang ada.

Cara memeriksanya adalah **arus kas tambahan** (incremental): anggap kamu membeli yang kecil, lalu bertanya apakah tambahan Rp 60 juta untuk naik ke yang besar layak. Tambahannya Rp 21 juta per tahun. IRR tambahan sekitar 22%, di atas 17,5%, dengan NPV tambahan sekitar +Rp 6,4 juta. Jadi naik ke mesin besar layak.

IRR 28,6% dari Rp 30 juta tidak lebih baik daripada 24,3% dari Rp 90 juta. Kamu tidak bisa membayar upah dengan persentase.

### Jebakan 2: pola waktu berbeda

Dua proyek dengan modal sama, Rp 60 juta, biaya modal 15%.

| Tahun | Proyek X: cepat | Proyek Y: lambat |
|---|---|---|
| 0 | -60 | -60 |
| 1 | 40 | 5 |
| 2 | 30 | 15 |
| 3 | 10 | 35 |
| 4 | 5 | 60 |
| IRR | 22,9% | 22,3% |
| NPV pada 15% | +6,90 | +13,01 |

IRR sedikit memihak X. NPV jelas memihak Y. Lihat NPV profile-nya:

| Tingkat diskonto | NPV X | NPV Y |
|---|---|---|
| 0% | 25,00 | 55,00 |
| 10% | 12,09 | 24,22 |
| 15% | 6,90 | 13,01 |
| 20% | 2,36 | 3,77 |
| 25% | -1,63 | -3,90 |

Sekitar 21,8%, kedua garis bersilangan. Di bawah titik itu Y lebih baik, di atasnya X. Proyek yang uangnya datang belakangan lebih terpukul oleh tingkat diskonto tinggi. Karena biaya modal 15% ada di bawah titik silang, pilih Y.

Ada asumsi tersembunyi di balik selisih ini. IRR sering ditafsirkan seolah arus kas yang masuk lebih awal bisa diputar lagi dengan imbal hasil sebesar IRR. Kenyataannya, uang itu lebih wajar dianggap menghasilkan sebesar biaya modal. NPV memakai asumsi yang lebih realistis.

### Jebakan 3: lebih dari satu IRR

Kalau tanda arus kas berubah lebih dari sekali, IRR bisa lebih dari satu. Contoh: sebuah proyek butuh modal Rp 100 juta, menghasilkan Rp 260 juta di tahun 1, lalu harus mengeluarkan Rp 165 juta di tahun 2 untuk membongkar dan memulihkan lokasi.

| Tingkat diskonto | NPV (Rp juta) |
|---|---|
| 0% | -5,00 |
| 10% | 0,00 |
| 30% | +2,37 |
| 50% | 0,00 |
| 60% | -1,95 |

IRR-nya 10% **dan** 50%. Mana yang dipakai? Tidak satu pun. Lihat NPV pada biaya modalmu: positif di antara 10% dan 50%, negatif di luar itu. Spreadsheet biasanya hanya menampilkan satu angka tanpa peringatan apa pun.

Pola ini muncul pada proyek dengan biaya besar di akhir, misalnya pembongkaran, renovasi wajib di tengah umur, atau pengembalian uang jaminan.

### Jebakan 4: arahnya terbalik

Misalkan Studio Kanvas (fiktif) menerima uang muka Rp 50 juta hari ini, lalu harus mengeluarkan Rp 20 juta per tahun selama 3 tahun untuk melayaninya. Arus kasnya masuk dulu, keluar kemudian. IRR-nya sekitar 9,7%.

Di sini kamu seperti **meminjam**, sehingga IRR adalah biaya. Aturannya terbalik: bagus bila IRR **lebih rendah** daripada biaya modal. Pada 15%, NPV-nya +4,34, jadi tawaran itu menguntungkan.

### Jebakan 5: tidak ada IRR

Ada pola arus kas yang tidak pernah menghasilkan NPV nol, sehingga spreadsheet menampilkan galat. NPV tetap bisa dihitung.

### MIRR sebagai penengah

**Modified IRR** (MIRR) membuat asumsi reinvestasi secara terang: arus kas masuk digandakan ke akhir proyek pada biaya modal, lalu dicari tingkat yang menyamakan modal awal dengan nilai akhir itu.

```
Alat tuang: modal 40, arus kas 14 per tahun, 5 tahun, biaya modal 15%
Nilai akhir arus masuk = 14 x ((1,15^5 - 1) / 0,15) = sekitar 94,4
MIRR = (94,4 / 40)^(1/5) - 1 = sekitar 18,7%
```

MIRR 18,7% lebih rendah daripada IRR 22,1% dan lebih realistis. MIRR tidak menyelesaikan masalah ukuran proyek. Untuk memilih, tetap lihat NPV.

## 5.5 Payback Period

**Payback period** adalah lama waktu sampai arus kas masuk menutup modal awal. Untuk alat tuang:

```
Payback = 40 / 14 = sekitar 2,86 tahun
```

Kalau arus kasnya tidak rata, jumlahkan tahun demi tahun sampai kumulatifnya nol.

**Discounted payback** memakai nilai sekarang arus kas. Untuk alat tuang, kumulatif nilai sekarang sampai tahun 4 adalah sekitar Rp 39,97 juta, sehingga modal kembali sekitar tahun ke-4. Jauh lebih lama daripada 2,86 tahun.

### Mengapa payback tetap berguna

Payback menjawab pertanyaan yang sungguh penting bagi usaha kecil: **berapa lama uang ini terkunci?** Kas yang terbatas, ketidakpastian jangka panjang, dan teknologi yang cepat usang membuat pengembalian cepat berharga. Ia juga mudah dijelaskan kepada siapa pun.

### Kapan payback menyesatkan

Bandingkan dua proyek bermodal Rp 50 juta, biaya modal 15%.

| Tahun | Proyek P | Proyek Q |
|---|---|---|
| 1 | 25 | 10 |
| 2 | 25 | 15 |
| 3 | 0 | 25 |
| 4 | 0 | 40 |
| 5 | 0 | 40 |
| Payback | 2,0 tahun | 3,0 tahun |
| NPV | -9,36 | +29,23 |

Aturan payback memilih P, proyek yang mengurangi nilai. Ada tiga kelemahan:

- Arus kas setelah titik balik modal diabaikan sama sekali.
- Payback biasa mengabaikan nilai waktu dan risiko.
- Batas "maksimal sekian tahun" biasanya ditetapkan menurut perasaan.

Discounted payback memperbaiki kelemahan kedua saja. Pakai payback sebagai **pagar kas**, bukan sebagai penentu nilai.

## 5.6 Profitability Index dan Dana Terbatas

**Profitability index** (PI) adalah nilai sekarang arus kas masuk dibagi modal awal.

```
PI = PV arus masuk / modal awal = (NPV + modal) / modal
Alat tuang: (6,93 + 40) / 40 = 1,17
```

PI di atas 1 berarti NPV positif. PI berguna saat **capital rationing**, yaitu dana tidak cukup untuk semua proyek yang layak. Ini kondisi normal di usaha keluarga.

### Contoh: anggaran Rp 100 juta

Empat usulan, biaya modal 17,5%, umur 5 tahun.

| Usulan | Modal | Arus kas per tahun | NPV | PI |
|---|---|---|---|---|
| Mesin cetak baru | 60 | 24 | 15,91 | 1,27 |
| Tangki leleh | 40 | 17 | 13,77 | 1,34 |
| Cetakan tambahan | 30 | 13 | 11,12 | 1,37 |
| Alat kemas | 30 | 12 | 7,96 | 1,27 |

Urutan NPV akan mengambil mesin cetak lebih dulu, lalu tangki leleh: total modal 100, NPV 29,68. Tetapi kombinasi tangki leleh, cetakan tambahan, dan alat kemas juga memakai 100 dan memberi NPV **32,85**.

Jadi saat dana terbatas, cari **kombinasi** dengan total NPV terbesar. PI membantu sebagai urutan awal, tetapi karena proyek tidak bisa dibeli separuh, periksa kombinasinya. Dengan empat atau lima usulan, cukup didaftar satu per satu.

Peringatan: kalau usulannya saling bergantung (alat kemas hanya berguna bila mesin cetak dibeli), jangan dinilai terpisah. Nilai sebagai satu paket.

Tanyakan juga apakah batas dana itu nyata. Kalau ada proyek bagus tertinggal, mungkin ada sumber dana yang patut dipertimbangkan (bab 8). Sering kali yang terbatas bukan uang, melainkan waktu orang yang harus menjalankannya.

## 5.7 Proyek dengan Umur Berbeda

Dua alat leleh, biaya modal 15%, hasil produksinya sama.

| Alat | Harga (Rp juta) | Umur | Biaya operasi per tahun |
|---|---|---|---|
| A | 30 | 3 tahun | 8 |
| B | 48 | 6 tahun | 7 |

Nilai sekarang biayanya: A sekitar 48,3 dan B sekitar 74,5. Terlihat A jauh lebih murah. Itu keliru, karena A hanya melayani 3 tahun.

Alat yang tepat adalah **equivalent annual cost** (EAC, biaya tahunan setara): ubah seluruh biaya menjadi cicilan tahunan yang sama besar selama umur alat.

```
EAC = harga / faktor anuitas + biaya operasi tahunan

Faktor anuitas 15%: 3 tahun = 2,2832; 6 tahun = 3,7845
EAC A = 30 / 2,2832 + 8 = sekitar 21,1 juta per tahun
EAC B = 48 / 3,7845 + 7 = sekitar 19,7 juta per tahun
```

B lebih murah sekitar Rp 1,4 juta per tahun. Anggapannya, pekerjaan ini akan terus dibutuhkan dan alat bisa diganti dengan kondisi serupa. Kalau harga alat diperkirakan turun cepat, seperti pada banyak perangkat teknologi, umur pendek bisa lebih menarik karena memberi kesempatan berganti.

### Mengganti alat yang masih menyala

Keputusan penggantian paling sering ditunda karena alat lama "masih bisa dipakai". Pertanyaan yang tepat bukan apakah alat lama masih menyala, melainkan apakah biaya mempertahankannya lebih besar daripada biaya menggantinya.

Contoh ilustrasi terpisah: tangki leleh lama menghabiskan Rp 14 juta per tahun untuk bahan bakar, perbaikan, dan lilin terbuang. Tangki baru seharga Rp 30 juta diperkirakan hanya menghabiskan Rp 5 juta per tahun. Keduanya dianggap masih bisa dipakai 5 tahun, biaya modal 15%.

```
Penghematan per tahun = 14 - 5 = 9 juta
NPV = -30 + 9 x 3,3522 = sekitar +0,2 juta
```

Nyaris impas. Sekarang misalkan tangki lama masih bisa dijual Rp 4 juta hari ini, dan pada akhir tahun ke-5 tidak lagi bernilai. Uang penjualan itu mengurangi modal bersih menjadi Rp 26 juta.

```
NPV = -26 + 9 x 3,3522 = sekitar +4,2 juta
```

Perhatikan apa yang **tidak** masuk: harga beli tangki lama bertahun-tahun lalu. Uang itu sudah keluar dan tidak berubah oleh keputusan hari ini. Bab 6 membahasnya sebagai sunk cost. Yang relevan hanyalah harga jualnya sekarang, karena itu bisa kamu peroleh kalau mengganti.

Perhatikan juga bahwa keputusan ini bertumpu pada angka Rp 14 juta. Banyak usaha tidak pernah mencatat biaya perbaikan dan lilin terbuang per alat, sehingga alat tua terasa gratis. Mencatatnya selama beberapa bulan adalah langkah pertama yang murah.

## 5.8 Keputusan yang Tidak Selesai di Satu Angka

### Waktu pelaksanaan

"Sekarang atau tahun depan" adalah dua proyek yang saling meniadakan. Hitung NPV keduanya pada titik waktu yang sama. Menunda memberi informasi tambahan, tetapi kehilangan arus kas setahun. Kalau pesanan besar masih berupa obrolan, menunggu enam bulan sampai ada kontrak bisa jauh lebih berharga daripada bunga yang dihemat atau hilang.

### Sewa, beli, atau kerjakan di luar

Sebelum membeli mesin, hitung pilihan memesan proses itu ke pihak lain atau menyewa alat. Untuk software company, bandingkan membangun sendiri dengan berlangganan layanan. Harga layanan cloud dan model AI berubah cepat, jadi cek yang terbaru. Arus kasnya dibandingkan dengan EAC atau NPV. Pertimbangkan juga hal yang tidak berupa angka: ketergantungan pada pemasok dan apakah proses itu bagian dari keunggulanmu.

### Versi kecil lebih dulu

Mengeluarkan Rp 10 juta untuk uji coba sebelum Rp 95 juta sering memberi NPV dasar yang lebih rendah, karena tidak efisien. Tetapi kamu membeli informasi dan hak untuk berhenti. Nilai keluwesan ini disebut **real option**, dan bab 6 akan menunjukkan cara sederhana menghitungnya.

### Faktor di luar angka

Keselamatan kerja, ketergantungan pada satu orang, mutu, dan pembelajaran tim sering tidak masuk arus kas. Jangan diselipkan diam-diam dengan membesarkan taksiran penjualan. Tulis terpisah, lalu tanyakan: "Kalau NPV-nya minus Rp 5 juta, apakah manfaat ini layak dibeli seharga itu?"

### Ilmu produksi sebagai syarat proyek

Di Pelita Jaya, takaran pewarna dan proses masih dipegang Pak Hasan. Mesin baru mungkin butuh takaran, suhu, dan waktu dingin yang berbeda. Investasi yang tampak bagus bisa gagal karena hanya satu orang yang bisa menyetelnya. Masukkan waktu belajar, percobaan, dan pencatatan resep ke dalam rencana dan arus kas.

## 5.9 Contoh Terpadu: Kemacetan di Meja Tuang

Contoh ini merangkai seluruh bab. Ceritanya fiktif dan semua angka ilustrasi terpisah.

### Masalahnya

Di bulan ramai, penuangan di Pelita Jaya menjadi titik macet. Karyawan menunggu alat, lembur naik, dan beberapa pesanan terkirim terlambat. Usul pertama yang muncul: "Beli mesin tuang." Dina menahan diri dan menulis masalahnya dulu: berapa jam lembur, berapa lilin cacat, dan berapa pesanan yang tertunda selama tiga bulan terakhir.

### Tiga pilihan

| Pilihan | Isi | Modal (Rp juta) | Arus kas tambahan per tahun |
|---|---|---|---|
| M | Alat tuang manual tambahan dan penataan ulang meja | 12 | 6 |
| N | Mesin tuang semi otomatis | 45 | 17 |
| O | Mesin tuang otomatis | 95 | 29 |

Arus kas tambahan diukur terhadap keadaan **tanpa investasi**, yaitu lembur berlanjut dan sebagian pesanan hilang. Umur ketiganya 5 tahun, nilai sisa dianggap nol, dan hanya satu yang akan dipilih. Ketiganya diperlakukan sebagai perluasan yang dikenal, jadi didiskontokan 17,5%.

### Hitungan

Faktor anuitas 17,5% selama 5 tahun adalah sekitar 3,163.

| Pilihan | NPV (Rp juta) | IRR | Payback | NPV bila arus kas 25% lebih rendah |
|---|---|---|---|---|
| M | +6,98 | 41,0% | 2,0 tahun | +2,23 |
| N | +8,77 | 25,8% | 2,6 tahun | -4,67 |
| O | -3,28 | 16,0% | 3,3 tahun | -26,21 |

### Membaca hasilnya

Pilihan O ditolak. Arus kasnya paling besar, tetapi tidak cukup untuk modalnya.

Antara M dan N, NPV dasar memihak N sebesar sekitar Rp 1,8 juta. IRR dan payback memihak M. Kolom terakhir memberi gambaran yang lebih penting: kalau manfaat hanya 75% dari taksiran, M masih positif, sedangkan N menjadi negatif. Keunggulan N yang tipis dibayar dengan risiko yang jauh lebih besar, ditambah modal Rp 33 juta lebih banyak.

Cara lain melihat bantalan adalah mencari **arus kas minimum** agar NPV nol, yaitu modal dibagi faktor anuitas.

```
M: 12 / 3,163 = sekitar 3,8 juta per tahun  (taksiran 6)
N: 45 / 3,163 = sekitar 14,2 juta per tahun (taksiran 17)
O: 95 / 3,163 = sekitar 30,0 juta per tahun (taksiran 29)
```

M boleh meleset lebih dari sepertiga. N hanya boleh meleset sekitar seperenam. Pertanyaan "seberapa yakin kita pada angka 17 juta" jauh lebih berguna daripada berdebat soal selisih NPV Rp 1,8 juta.

### Keputusan

Dina mengusulkan M sekarang, lalu meninjau N setelah satu musim ramai, berbekal data lembur dan cacat yang dicatat. Usul ini tidak melanggar aturan NPV. Ia mengakui bahwa selisih kecil tidak bermakna bila taksirannya kasar, dan bahwa data baru akan memperbaikinya. Kalau kemudian N dipilih, alat M sebagian bisa menjadi tidak terpakai, dan biaya itu perlu diakui sejak awal.

Ada satu hal di luar tabel. Alat manual memakai cara kerja yang sudah dikuasai karyawan. Mesin otomatis mungkin menuntut takaran dan suhu baru, yang saat ini hanya bisa disetel oleh Pak Hasan. Sebelum naik kelas, resep dan proses perlu tertulis. Pekerjaan mencatat itu sendiri adalah investasi, dan mungkin yang paling tinggi nilainya.

### Kalau inflasi masuk hitungan

Tingkat diskonto 17,5% adalah tingkat nominal, yaitu sudah memuat perkiraan inflasi (bab 2). Maka arus kasnya juga harus nominal. Kalau penghematan lembur diperkirakan naik mengikuti upah, tuliskan kenaikannya tahun demi tahun. Mendiskontokan arus kas dengan harga hari ini memakai tingkat nominal akan membuat proyek tampak lebih buruk daripada seharusnya. Sebaliknya, menaikkan harga jual dalam taksiran tanpa menaikkan harga parafin akan membuatnya tampak lebih baik daripada seharusnya.

### Kalau tingkat diskonto diperdebatkan

Seseorang di keluarga mungkin berkata 17,5% terlalu tinggi karena bunga bank "cuma" 14%, dan yang lain berkata terlalu rendah karena usaha kecil berisiko. Jangan habiskan sore untuk itu. Hitung IRR tiap pilihan, lalu tanyakan apakah ada tingkat yang masuk akal di antara kedua pendapat yang membalik keputusan. Untuk O, IRR 16,0% berarti ia lolos bila tingkatnya 15% dan gagal bila 17,5%. Karena pembeliannya bersandar pada asumsi tingkat yang paling optimistis, itu alasan tambahan untuk berhati-hati. Untuk M, IRR 41% membuat perdebatan tingkat diskonto tidak relevan.

## 5.10 Studi Kasus

### Kasus 1: Eurotunnel

Terowongan bawah laut yang menghubungkan Inggris dan Prancis, dibuka tahun 1994, adalah pencapaian teknik yang besar. Secara keuangan ceritanya berbeda: biaya pembangunan jauh melampaui rencana, lalu lintas dan pendapatan di tahun-tahun awal di bawah perkiraan, dan perusahaan pengelolanya berkali-kali harus merundingkan ulang utangnya.

Pelajaran untuk capital budgeting:

- Proyek bisa berhasil secara teknik dan tetap mengecewakan penyedia dana.
- Modal awal yang membengkak dan arus kas yang terlambat memukul NPV dari dua sisi sekaligus.
- Manfaat bagi masyarakat tidak sama dengan imbal hasil bagi pemodal.

Untuk usaha kecil, versinya adalah renovasi ruang produksi yang biayanya naik di tengah jalan sementara pesanan tambahan datang setahun lebih lambat.

### Kasus 2: Dua tawaran untuk Pak Hasan (fiktif, ilustrasi terpisah)

Seorang penjual menawarkan "lini otomatis" Rp 90 juta. Pak Hasan sendiri lebih condong ke mesin kecil Rp 30 juta. Angkanya persis seperti tabel mesin kecil dan besar di 5.4. Penjual menekankan arus kas yang besar. Pak Hasan menekankan "modalnya cepat balik": 2,5 tahun dibanding sekitar 2,7 tahun.

Dina tidak langsung memihak. Ia menulis tiga pertanyaan:

1. Apakah pesanan cukup untuk mengisi kapasitas mesin besar, bukan hanya di bulan ramai?
2. Kalau tambahan Rp 60 juta dipinjam, apakah kas bulan sepi sanggup membayar cicilan?
3. Kalau pesanan hanya 80% dari taksiran, mana yang masih aman?

Secara NPV dasar, mesin besar unggul Rp 6,4 juta. Tetapi keunggulan itu hanya sah bila arus kas Rp 33 juta memang tercapai. Arus kas tambahan minimum agar kenaikan ke mesin besar impas adalah sekitar Rp 19 juta per tahun, sedangkan taksirannya Rp 21 juta. Bantalannya sekitar 10% saja dari selisih arus kas. Keputusan yang wajar: minta bukti pesanan sebelum memilih yang besar, atau tanyakan apakah mesin kecil kedua bisa ditambah nanti.

### Kasus 3: Studio Kanvas membangun produk (fiktif, ilustrasi terpisah)

Studio Kanvas menimbang membangun alat laporan otomatis untuk kliennya. Biaya Rp 20 juta di luar gaji biasa, diperkirakan menghasilkan Rp 9 juta per tahun selama 3 tahun. Karena produk baru, tingkat diskontonya 20%.

```
IRR     = sekitar 16,6%
Payback = sekitar 2,2 tahun
NPV     = sekitar -1,0 juta
```

Salah satu pendiri berkata, "Balik modal cuma dua tahun lebih sedikit." Yang lain berkata, "NPV negatif." Keduanya benar, tetapi menjawab pertanyaan berbeda. Payback bicara soal lama uang terkunci, NPV bicara soal apakah imbal hasilnya sepadan dengan risiko.

Lalu ada yang belum dihitung: jam pendiri yang tersita dari proyek berbayar. Kalau dimasukkan, NPV akan lebih negatif. Di sisi lain, alat itu mungkin mempermudah memenangkan klien. Itu boleh dimasukkan hanya bila bisa ditulis sebagai arus kas dengan asumsi yang bisa diperiksa. Keputusan yang wajar: cari dua klien yang bersedia membayar di muka sebelum membangun penuh.

### Kasus 4: Instalasi listrik yang wajib dibenahi (fiktif, ilustrasi terpisah)

Instalasi listrik di ruang produksi Pelita Jaya dinilai tidak aman oleh teknisi. Di ruangan yang penuh parafin, ini bukan soal pilihan. Pertanyaannya hanya cara mana yang dipakai.

| Cara | Biaya awal (Rp juta) | Perawatan per tahun | Umur |
|---|---|---|---|
| Tambal bagian yang rusak | 6 | 3 | 2 tahun |
| Ganti seluruh instalasi | 18 | 1 | 8 tahun |

NPV kedua cara ini negatif, karena tidak ada arus masuk. Itu tidak berarti keduanya ditolak. Karena umurnya berbeda, bandingkan biaya tahunan setara pada 15%.

```
EAC tambal = 6 / 1,6257 + 3  = sekitar 6,7 juta per tahun
EAC ganti  = 18 / 4,4873 + 1 = sekitar 5,0 juta per tahun
```

Mengganti seluruhnya lebih murah sekitar Rp 1,7 juta per tahun, sebelum menghitung risiko kebakaran yang jauh lebih sulit diberi angka. Kalau kas hari ini tidak cukup untuk Rp 18 juta, itu masalah pendanaan yang harus diselesaikan, bukan alasan untuk mengabaikan bahaya. Standar dan ketentuan keselamatan kerja yang berlaku perlu ditanyakan kepada pihak yang berwenang, cek aturan terbaru.

Kasus ini juga mengingatkan bahwa daftar proyek usaha kecil sebaiknya dibagi dua sejak awal: yang **harus** dilakukan dan yang **boleh** dilakukan. Dana untuk kelompok pertama disisihkan dulu, baru sisanya diperebutkan oleh kelompok kedua dengan aturan NPV.

## 5.11 Menulis Usulan Investasi Satu Halaman

| Bagian | Isi |
|---|---|
| Masalah atau peluang | Satu atau dua kalimat, dengan bukti |
| Pilihan | Minimal tiga, termasuk tidak melakukan apa-apa |
| Modal awal | Harga, pasang, pelatihan, stok tambahan |
| Arus kas per tahun | Dengan asumsi utama dan sumbernya |
| Tingkat diskonto | Kelas risiko dan alasannya |
| Hasil | NPV, IRR, payback, kebutuhan kas terbesar |
| Titik rawan | Dua atau tiga asumsi yang bisa membalik keputusan |
| Aturan berhenti | Tanda apa, dicek kapan, oleh siapa |
| Penanggung jawab | Satu nama |

Kamu terbiasa mendelegasikan. Format ini memungkinkan orang lain menyusun usulan, sementara kamu fokus pada bagian "titik rawan". Di situlah nilai tambah seorang pemimpin.

### Ringkasan perbandingan alat ukur

| Ukuran | Menjawab | Kelebihan | Menyesatkan bila |
|---|---|---|---|
| NPV | Nilai bertambah berapa rupiah | Paling konsisten | Taksiran arus kas buruk; ukuran modal dan kas diabaikan |
| IRR | Imbal hasil berapa persen | Mudah dikomunikasikan | Ukuran atau pola waktu berbeda; tanda berubah berkali-kali; arah terbalik |
| MIRR | IRR dengan reinvestasi realistis | Lebih jujur | Ukuran proyek berbeda |
| Payback | Uang terkunci berapa lama | Sederhana, pagar kas | Manfaat datang belakangan |
| PI | Nilai per rupiah modal | Membantu saat dana terbatas | Proyek tidak bisa dipecah atau saling bergantung |
| EAC | Biaya per tahun | Adil untuk umur berbeda | Penggantian tidak akan serupa |

### Memeriksa hasil setelah berjalan

Setahun setelah investasi, bandingkan arus kas nyata dengan taksiran. Ini disebut **post-audit**. Tujuannya bukan mencari siapa yang salah, melainkan mengetahui ke arah mana taksiranmu biasanya meleset. Kalau penjualan selalu kamu taksir 30% terlalu tinggi, itu informasi yang sangat berharga untuk usulan berikutnya.

### Pertanyaan yang biasa muncul di meja

**"Proyeknya untung tiap tahun, kenapa ditolak?"** Untung tiap tahun belum tentu mengembalikan modal beserta imbal hasil yang pantas. Modal Rp 100 juta yang menghasilkan Rp 15 juta setahun selama 5 tahun tanpa nilai sisa hanya mengumpulkan Rp 75 juta. Setiap tahunnya positif, tetapi modalnya pun tidak kembali.

**"Kalau tanpa pinjaman, apakah masih perlu didiskontokan?"** Perlu. Uang sendiri punya pemakaian lain, seperti yang dibahas di bab 4.

**"NPV positif, berarti bunga pinjamannya sudah diperhitungkan?"** Ya, lewat tingkat diskonto. Jangan mengurangi bunga dari arus kas lalu mendiskontokannya lagi dengan biaya modal, karena itu menghitung biaya dana dua kali. Cicilan tetap harus masuk proyeksi kas, supaya kamu tahu apakah usaha sanggup membayarnya.

**"Mana yang benar, angka saya atau angka Ayah?"** Sering keduanya tebakan. Tulis keduanya, hitung keduanya, lalu sepakati data apa yang bisa memutuskan. Perdebatan tentang orang berubah menjadi pekerjaan mengumpulkan bukti.

**"Bagaimana kalau proyeknya harus jalan demi nama baik?"** Boleh. Hitung NPV-nya dengan jujur, lalu tulis bahwa angka negatif itu adalah harga yang dipilih dibayar. Keputusan yang sadar berbeda dari keputusan yang dibungkus hitungan.

**"Berapa kali harus dihitung ulang?"** Setiap ada perubahan besar pada harga alat, pesanan, atau biaya dana. Usulan yang dibuat enam bulan lalu belum tentu masih berlaku.

### Periksa dirimu sebelum lanjut

Coba jawab tanpa melihat ke atas. Kalau ada yang macet, kembali ke subbab yang disebut.

1. Mengapa modal awal tidak ikut masuk ke dalam fungsi NPV di spreadsheet? (5.2)
2. Dua proyek saling meniadakan memberi IRR dan NPV yang bertentangan. Mana yang kamu ikuti, dan bagaimana menjelaskannya kepada orang yang lebih suka persentase? (5.4)
3. Sebuah usulan balik modal dalam dua tahun. Informasi apa yang belum kamu ketahui dari kalimat itu? (5.5)
4. Kas hanya cukup untuk sebagian usulan yang layak. Apa langkahmu? (5.6)
5. Mengapa membandingkan harga beli dua alat berumur berbeda bisa menipu? (5.7)

Kemudian coba satu latihan lisan. Jelaskan NPV kepada orang di rumah yang tidak pernah belajar keuangan, tanpa memakai kata "diskonto". Misalnya: "Uang tahun depan nilainya lebih kecil daripada uang hari ini, karena hari ini bisa dipakai untuk hal lain dan karena tahun depan belum pasti. Setelah semua uang masuk disetarakan ke hari ini, apakah masih lebih besar daripada yang kita keluarkan?" Kalau penjelasanmu dipahami, kamu sudah menguasai bagian terpentingnya. Kalau mereka bertanya "kenapa lebih kecilnya segitu", itu pertanyaan tentang tingkat diskonto, dan jawabannya ada di bab 4.

## 5.12 Kesalahan Umum

- **Mendiskonto modal awal.** Di spreadsheet, tahun 0 harus di luar fungsi NPV.
- **Memilih proyek saling meniadakan hanya dari IRR.**
- **Memakai payback sebagai satu-satunya ukuran.**
- **Membandingkan IRR dengan bunga pinjaman**, bukan biaya modal sesuai risiko.
- **Membandingkan biaya alat berumur berbeda tanpa EAC.**
- **Lupa pilihan "tidak melakukan apa-apa"**, atau menganggapnya tanpa biaya.
- **Mengubah tingkat diskonto setelah melihat hasil.**
- **Mengurutkan proyek dengan PI lalu tidak memeriksa kombinasi.**
- **Menganggap NPV positif berarti kas aman.**
- **Tidak pernah memeriksa hasil setelah proyek berjalan.**

## Rangkuman

- Capital budgeting memutuskan pengeluaran sekarang untuk manfaat bertahun-tahun.
- NPV adalah patokan utama: terima bila positif, dan untuk proyek saling meniadakan pilih NPV terbesar.
- IRR membantu komunikasi, tetapi bisa salah saat ukuran atau waktu berbeda, ada beberapa pergantian tanda, atau arahnya seperti pinjaman.
- Payback mengukur lama uang terkunci, bukan nilai.
- Saat dana terbatas, cari kombinasi ber-NPV total tertinggi. Saat umur berbeda, pakai EAC.
- Keluwesan, keselamatan, dan ketergantungan pada orang ditulis terang di samping angka.

## Glosarium

| Istilah | Arti |
|---|---|
| Capital budgeting | Proses memutuskan investasi jangka panjang |
| NPV | Nilai sekarang arus kas dikurangi modal |
| IRR | Tingkat diskonto yang membuat NPV nol |
| MIRR | IRR dengan asumsi reinvestasi pada biaya modal |
| Payback period | Lama sampai modal kembali |
| Discounted payback | Payback memakai nilai sekarang |
| Profitability index | PV arus masuk dibagi modal awal |
| Mutually exclusive | Proyek yang hanya bisa dipilih salah satu |
| Capital rationing | Dana tidak cukup untuk semua proyek layak |
| EAC | Biaya tahunan setara |
| NPV profile | Grafik NPV pada berbagai tingkat diskonto |
| Real option | Nilai keluwesan untuk menunda, memperluas, atau berhenti |
| Post-audit | Pemeriksaan hasil nyata terhadap taksiran |

## Soal Latihan

### Bagian A: Konsep

1. Mengapa keputusan membeli mesin diperlakukan berbeda dari membeli bahan untuk pesanan minggu depan?
2. Apa arti NPV sama dengan nol? Apakah usaha rugi?
3. Sebutkan tiga keadaan ketika IRR bisa memberi jawaban keliru.
4. Mengapa payback masih dipakai walaupun punya kelemahan besar?
5. Seseorang berkata "Tidak beli mesin berarti tidak ada risiko." Tanggapi.
6. Mengapa tingkat diskonto sebaiknya ditetapkan sebelum melihat hasil?

### Bagian B: Hitungan

**B1.** Modal Rp 25 juta, arus kas Rp 9 juta per tahun selama 4 tahun, biaya modal 14%. Hitung NPV, IRR, payback, discounted payback, dan PI.

**B2.** Dua proyek saling meniadakan, biaya modal 16%, umur 4 tahun. Proyek M: modal 50, arus kas 20 per tahun. Proyek N: modal 20, arus kas 9 per tahun (Rp juta). Hitung NPV dan IRR keduanya, analisis arus kas tambahan M terhadap N, lalu pilih.

**B3.** Arus kas: tahun 0 = -10, tahun 1 = +23, tahun 2 = -13,2 (Rp juta). Tunjukkan bahwa NPV nol pada 10% dan 20%. Apakah proyek diterima pada biaya modal 15%? Bagaimana pada 25%?

**B4.** Alat A: harga Rp 18 juta, umur 2 tahun, biaya operasi Rp 6 juta per tahun. Alat B: harga Rp 40 juta, umur 5 tahun, biaya operasi Rp 5 juta per tahun. Biaya modal 14%. Pilih dengan EAC.

**B5.** Anggaran Rp 80 juta. Usulan (modal; NPV dalam Rp juta): P (50; 10), Q (30; 8), R (40; 9), S (10; 1,5). Kombinasi mana yang dipilih?

### Bagian C: Kasus

**C1. Kompor dan tangki baru.** Dina (fiktif) menimbang tangki leleh Rp 72 juta yang ditaksir menghasilkan Rp 25 juta per tahun selama 5 tahun, biaya modal 17,5% (ilustrasi terpisah). Pak Hasan berkata, "Payback hampir tiga tahun, terlalu lama. Ayah maunya dua." Hitung NPV, IRR, dan payback, lalu tulis tanggapanmu. Sertakan satu informasi yang akan kamu cari sebelum memutuskan.

**C2. Dua usulan tim.** Studio Kanvas (fiktif) punya usulan X (uang kembali cepat) dan Y (uang datang belakangan) dengan arus kas seperti di 5.4. Kas studio hanya cukup bertahan beberapa bulan bila klien terlambat membayar. Mana yang kamu pilih, dan apa alasanmu terhadap tim yang berkata "NPV Y lebih besar, titik"?

## Tugas Lapangan: Usulan Investasi Pertamamu

> Angka usaha keluarga itu sensitif. Bicarakan dulu dengan ayahmu, simpan dengan aman, dan samarkan sebelum dibagikan.

1. Tanyakan kepada ayahmu dan karyawan: tahap produksi mana yang paling lambat, paling banyak cacat, atau paling bergantung pada satu orang?
2. Pilih satu masalah. Tulis minimal tiga pilihan, termasuk tidak melakukan apa-apa.
3. Kumpulkan data nyata selama dua minggu: jam kerja di tahap itu, jumlah cacat, dan pesanan yang tertunda. Catat sumber dan tingkat keyakinan.
4. Minta penawaran harga dari penjual alat bila relevan. Cek yang terbaru, jangan memakai ingatan.
5. Susun usulan satu halaman memakai format di 5.11. Hitung NPV, IRR, dan payback dengan rentang arus kas rendah dan tinggi.
6. Kirim ke Claude sebagai dosen. Simpan berkasnya, karena akan dipakai lagi di bab 6 dan proyek mata kuliah.

## Bacaan Lanjutan

- Richard A. Brealey, Stewart C. Myers, dan Franklin Allen, *Principles of Corporate Finance*. Bab tentang NPV dan kriteria investasi.
- Jonathan Berk dan Peter DeMarzo, *Corporate Finance*. Pembahasan aturan keputusan investasi.
- Tim Koller, Marc Goedhart, dan David Wessels, *Valuation*. Cara nilai diciptakan oleh investasi.

Di bab 6 kamu akan menyusun sendiri arus kas yang selama ini diberikan, lalu menguji seberapa rapuh keputusannya.
