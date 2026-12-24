# Bab 5. Solver dan Dashboard

> PRE3 Excel untuk Keputusan. Bab penutup. Bab ini memakai hal-hal dari bab 1 sampai 4: pemisahan input, proses, dan output; fungsi seperti SUMIFS dan XLOOKUP; PivotTable dan grafik; serta analisis skenario. Siapkan Excel (atau aplikasi spreadsheet lain yang punya solver) karena bab ini harus dipraktikkan, bukan hanya dibaca.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Mengenali masalah keputusan yang bisa dirumuskan sebagai optimasi, lalu menuliskannya sebagai variabel keputusan, fungsi tujuan, dan kendala.
2. Menyusun model optimasi yang rapi di spreadsheet dan menjalankannya dengan Solver.
3. Membaca hasil Solver: kendala mana yang mengikat, berapa nilai tambahan satu unit sumber daya, dan sampai batas mana kesimpulan itu berlaku.
4. Mengenali hasil yang menipu, seperti masalah tanpa solusi, model yang lupa kendala, atau angka input yang keliru.
5. Merancang dashboard satu halaman yang menjawab pertanyaan pemilik usaha, lengkap dengan status, pembanding, dan tindakan.
6. Menyusun rutinitas pembaruan dan pemeriksaan supaya dashboard tetap bisa dipercaya.

Kalau di akhir bab kamu bisa berkata, "Minggu depan sebaiknya kita membuat produk ini sekian, karena yang membatasi kita adalah ini, dan satu lembar ini menunjukkan apakah rencananya berjalan", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Perkirakan satu sampai dua minggu. Saran urutannya:

1. Baca bagian 5.1 sampai 5.3, lalu selesaikan contoh dua produk di kertas. Hitungan tangan ini membuatmu paham apa yang sebenarnya dikerjakan Solver.
2. Bangun model tiga produk di spreadsheet kosong (bagian 5.4 dan 5.5) tanpa menyalin angka hasilnya. Jalankan Solver, lalu cocokkan.
3. Baca 5.6 dan 5.7 sambil mengubah angka input satu per satu dan menjalankan ulang Solver.
4. Untuk bagian dashboard (5.9 sampai 5.11), buat sketsa di kertas dulu, baru membangunnya.

Sebagai lulusan Sistem Informasi, kamu mungkin cepat menguasai tombol-tombolnya. Bagian yang lebih sulit adalah memutuskan apa yang dimodelkan, kendala mana yang sungguh nyata, dan angka mana yang layak tampil. Di situlah waktumu sebaiknya dipakai.

## 5.1 Dari "Bagaimana Jika" ke "Apa yang Terbaik"

Di bab 4 kamu belajar Goal Seek, data table, dan skenario. Ketiganya menjawab pertanyaan jenis **bagaimana jika** (what-if): kalau harga naik 5%, laba jadi berapa; berapa penjualan supaya impas; bagaimana hasilnya dalam skenario pesimis.

Ada jenis pertanyaan lain yang berbeda: **apa pilihan terbaik**, padahal pilihannya sangat banyak dan sumber daya terbatas. Contohnya:

- Parafin dan jam kerja terbatas. Berapa lusin tiap jenis lilin yang sebaiknya dibuat minggu ini?
- Ada dua supplier dengan harga dan batas pasokan berbeda. Berapa yang dibeli dari masing-masing?
- Tim software punya 400 jam bulan ini. Proyek mana yang diambil, dan berapa jam untuk produk sendiri?

Secara teori kamu bisa mencoba-coba di spreadsheet. Dengan dua variabel mungkin masih terkejar. Dengan lima variabel dan enam kendala, coba-coba hampir pasti melewatkan jawaban terbaik. Pendekatan sistematisnya disebut **optimasi** (optimization), dan alat di Excel untuk mengerjakannya adalah **Solver**.

| Alat | Pertanyaan yang dijawab | Jumlah yang diubah |
|---|---|---|
| Goal Seek | Input berapa supaya hasil sama dengan target? | Satu input |
| Data table | Bagaimana hasil berubah untuk banyak nilai input? | Satu atau dua input |
| Skenario | Bagaimana hasil pada beberapa paket asumsi? | Beberapa input sekaligus, dipilih manusia |
| Solver | Nilai berapa yang membuat tujuan terbaik tanpa melanggar kendala? | Banyak variabel, dicari komputer |

Perhatikan kolom terakhir. Di skenario, kamu yang memilih angkanya. Di Solver, komputer yang mencari, dan tugasmu adalah merumuskan aturan mainnya dengan benar. Kalau aturan mainnya salah, komputer akan mencari jawaban terbaik untuk permainan yang salah, dengan sangat yakin.

## 5.2 Anatomi Masalah Optimasi

Setiap model optimasi punya tiga bagian.

1. **Variabel keputusan** (decision variables): hal yang boleh kamu atur. Contoh: jumlah lusin lilin putih, warna, dan aromaterapi yang dibuat minggu ini.
2. **Fungsi tujuan** (objective function): satu angka yang mau dibuat sebesar atau sekecil mungkin. Contoh: total margin kontribusi (dimaksimalkan) atau total biaya pembelian (diminimalkan).
3. **Kendala** (constraints): batas yang tidak boleh dilanggar. Contoh: parafin tersedia 500 kg, jam kerja 144 jam, pesanan kontrak minimal 100 lusin lilin putih.

Cara praktis menemukannya adalah menuliskan tiga kalimat dalam bahasa biasa sebelum menyentuh spreadsheet:

- "Saya boleh memutuskan ..."
- "Saya ingin ... setinggi (atau serendah) mungkin."
- "Saya tidak boleh ..."

Kalau kalimat kedua berisi dua keinginan, misalnya "laba setinggi mungkin dan stok serendah mungkin", pilih satu sebagai tujuan dan jadikan yang lain kendala ("stok akhir tidak lebih dari sekian"). Solver dasar hanya menerima satu sel tujuan.

### Margin kontribusi, bukan laba

Untuk keputusan jangka pendek tentang campuran produk, yang biasanya dimaksimalkan adalah **margin kontribusi** (contribution margin): harga jual dikurangi biaya variabel, yaitu biaya yang ikut naik bila produksi naik. Biaya tetap seperti sewa tidak berubah oleh pilihan campuran minggu ini, jadi tidak memengaruhi jawaban terbaik. Kamu tetap boleh menguranginya di bagian output untuk menampilkan laba. Konsep ini dibahas mendalam di C02 Managerial Accounting.

Satu peringatan: apakah upah termasuk biaya variabel bergantung pada cara membayarnya. Kalau karyawan digaji tetap per minggu, upah normalnya adalah biaya tetap untuk keputusan minggu ini, dan jam kerja menjadi kendala. Kalau dibayar per lusin, upah masuk biaya variabel.

### Linear atau tidak

Sebuah model disebut **linear** kalau tiap variabel berkontribusi secara proporsional: dua kali lipat produksi berarti dua kali lipat margin dan dua kali lipat parafin. Rumusnya hanya berisi penjumlahan dan perkalian variabel dengan angka tetap, tanpa variabel dikali variabel, tanpa IF, MAX, atau pembulatan yang bergantung pada variabel. Model linear penting karena metode penyelesaiannya cepat dan menjamin jawaban terbaik yang sesungguhnya.

Kenyataan jarang sepenuhnya linear. Ada diskon volume, biaya setup, dan kelelahan karyawan. Model linear tetap berguna selama kamu tahu di rentang mana asumsi proporsional itu masuk akal.

## 5.3 Contoh Pelita Jaya: Dua Produk di Atas Kertas

Pabrik Lilin Pelita Jaya (usaha fiktif, Pak Hasan pemilik, Dina anaknya) ingin merencanakan produksi satu minggu. Semua angka di bagian optimasi ini adalah **angka ilustrasi terpisah** dari data pembukuan Januari 2027. Jangan dianggap takaran, harga, atau kapasitas nyata.

| Produk | Margin kontribusi per lusin | Parafin per lusin | Jam kerja per lusin |
|---|---|---|---|
| Lilin putih | Rp 12.000 | 1,0 kg | 0,2 jam |
| Lilin warna | Rp 18.000 | 1,2 kg | 0,3 jam |
| Lilin aromaterapi | Rp 45.000 | 2,0 kg | 0,8 jam |

Sumber daya minggu itu: parafin 500 kg dan jam kerja 144 jam. Pasar: permintaan lilin warna paling banyak 250 lusin, aromaterapi paling banyak 100 lusin, putih paling banyak 300 lusin. Ada kontrak dengan pelanggan tetap: minimal 100 lusin lilin putih.

Untuk hitungan tangan, sisihkan dulu 100 lusin lilin putih sesuai kontrak. Ia memakai 100 kg parafin dan 20 jam. Sisanya 400 kg dan 124 jam untuk lilin warna (W) dan aromaterapi (A). Sementara, anggap tidak ada tambahan lilin putih di atas 100 lusin. Nanti Solver akan memeriksa anggapan itu.

```
Maksimalkan   18.000 W + 45.000 A

Kendala
  parafin     1,2 W + 2,0 A <= 400
  jam kerja   0,3 W + 0,8 A <= 124
  pasar       W <= 250,  A <= 100
  wajar       W >= 0,    A >= 0
```

### Daerah layak dan titik sudut

Bayangkan grafik dengan W di sumbu mendatar dan A di sumbu tegak. Setiap kendala adalah sebuah garis, dan kombinasi yang memenuhi semua kendala membentuk sebuah bidang bersisi banyak, disebut **daerah layak** (feasible region). Satu fakta penting dari program linear: kalau ada jawaban terbaik, salah satunya pasti berada di **titik sudut** daerah itu. Jadi cukup periksa sudut-sudutnya.

| Titik sudut (W, A) | Asal titik | Margin kontribusi |
|---|---|---|
| (0, 0) | Tidak produksi | Rp 0 |
| (250, 0) | Batas pasar W | Rp 4.500.000 |
| (250, 50) | Batas pasar W bertemu parafin | Rp 6.750.000 |
| (200, 80) | Parafin bertemu jam kerja | Rp 7.200.000 |
| (146,7; 100) | Jam kerja bertemu batas pasar A | Rp 7.140.000 |
| (0, 100) | Batas pasar A | Rp 4.500.000 |

Titik (200, 80) diperoleh dengan menyelesaikan dua persamaan:

```
1,2 W + 2,0 A = 400
0,3 W + 0,8 A = 124

Persamaan kedua dikali 4:   1,2 W + 3,2 A = 496
Kurangi persamaan pertama:          1,2 A = 96    ->  A = 80
Masukkan:                   1,2 W = 400 - 160 = 240  ->  W = 200
```

Ditambah margin lilin putih 100 x Rp 12.000 = Rp 1.200.000, total rencana terbaik adalah **Rp 8.400.000** per minggu: 100 lusin putih, 200 warna, 80 aromaterapi.

### Yang menarik dari jawabannya

Aromaterapi punya margin per lusin paling besar, tetapi Pelita Jaya tidak membuatnya sebanyak permintaan pasar (80 dari 100). Alasannya, aromaterapi juga paling rakus sumber daya. Yang perlu dilihat bukan margin per lusin saja, melainkan margin relatif terhadap sumber daya yang langka:

| Produk | Margin per kg parafin | Margin per jam kerja |
|---|---|---|
| Putih | Rp 12.000 | Rp 60.000 |
| Warna | Rp 15.000 | Rp 60.000 |
| Aromaterapi | Rp 22.500 | Rp 56.250 |

Aromaterapi menang kalau parafin yang langka, tetapi kalah tipis kalau jam kerja yang langka. Ketika **dua** sumber daya sama-sama membatasi, tidak ada satu rasio pun yang cukup untuk menentukan urutan prioritas. Di situlah Solver berguna.

## 5.4 Model Spreadsheet dan Cara Menjalankan Solver

### Menyusun lembar

Ikuti prinsip bab 1: input, proses, dan output terpisah dan terlihat berbeda. Untuk model kecil, satu lembar dengan blok yang jelas sudah cukup.

| Sel | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| 4 | | Putih | Warna | Aroma | Tersedia | Terpakai |
| 5 | Margin per lusin | 12000 | 18000 | 45000 | | |
| 6 | Parafin (kg) | 1,0 | 1,2 | 2,0 | 500 | rumus |
| 7 | Jam kerja | 0,2 | 0,3 | 0,8 | 144 | rumus |
| 8 | Produksi minimum | 100 | 0 | 0 | | |
| 9 | Produksi maksimum | 300 | 250 | 100 | | |
| 11 | Jumlah diproduksi | 0 | 0 | 0 | | |
| 13 | Total margin | rumus | | | | |

Rumusnya:

```
F6   =SUMPRODUCT(B6:D6, $B$11:$D$11)
F7   =SUMPRODUCT(B7:D7, $B$11:$D$11)
B13  =SUMPRODUCT(B5:D5, B11:D11)
```

**SUMPRODUCT** mengalikan dua deret berpasangan lalu menjumlahkannya. Ia membuat model mudah diperiksa dan mudah diperluas. Pemisah argumen bisa koma atau titik koma, tergantung pengaturan regional komputermu.

Beri warna yang konsisten: misalnya sel input berlatar kuning muda, sel variabel keputusan berlatar biru muda, sel rumus tanpa warna. Tulis legenda kecil di pojok lembar. Orang lain, termasuk kamu enam bulan lagi, harus tahu sel mana yang boleh diubah.

Sebelum menjalankan Solver, **uji dulu model secara manual**. Isi B11:D11 dengan 100, 100, 50. Parafin terpakai seharusnya 100 + 120 + 100 = 320 kg, jam 20 + 30 + 40 = 90, margin Rp 5.250.000. Kalau angkamu berbeda, perbaiki rumus dulu. Solver tidak akan memberi tahu bahwa rumusmu salah.

### Mengaktifkan dan mengisi Solver

Solver adalah add-in bawaan Excel yang biasanya belum aktif. Di Windows umumnya lewat File, Options, Add-ins, lalu kelola Excel Add-ins dan centang Solver Add-in. Di Mac umumnya lewat menu Tools, lalu Excel Add-ins. Setelah aktif, tombolnya muncul di tab Data. Letak menu bisa berbeda antar versi, jadi cek bantuan resmi bila tidak ketemu. LibreOffice Calc juga punya solver sendiri. Untuk aplikasi spreadsheet daring, periksa dulu fitur atau add-on yang tersedia saat ini.

Isi kotak dialog Solver Parameters:

1. **Set Objective**: B13, pilih Max.
2. **By Changing Variable Cells**: B11:D11.
3. **Subject to the Constraints**: tambahkan satu per satu.
4. Centang **Make Unconstrained Variables Non-Negative**.
5. **Solving Method**: Simplex LP.
6. Klik **Solve**, lalu pilih Keep Solver Solution.

Kendalanya:

```
F6:F7    <=  E6:E7
B11:D11  >=  B8:D8
B11:D11  <=  B9:D9
```

Hasil yang muncul: B11:D11 = 100, 200, 80 dan B13 = 8.400.000. Sama dengan hitungan tangan, sekaligus mengonfirmasi bahwa menambah lilin putih di atas kontrak memang tidak menguntungkan.

Simpan salinan angka sebelum menjalankan Solver kalau kamu ingin membandingkan rencana lama dengan rencana optimal. Selisih keduanya adalah nilai dari latihan ini, dan jauh lebih mudah dijelaskan kepada pemilik daripada istilah "optimal".

### Tiga metode penyelesaian

| Metode | Kapan dipakai | Catatan |
|---|---|---|
| Simplex LP | Model linear | Cepat, jawaban terbaik terjamin, menghasilkan laporan sensitivitas yang lengkap |
| GRG Nonlinear | Rumus melengkung tetapi mulus, misalnya pendapatan = harga x permintaan yang turun linear | Bisa berhenti di puncak lokal, coba beberapa titik awal |
| Evolutionary | Model berisi IF, VLOOKUP, atau lompatan | Lambat, hasil baik tetapi tidak terjamin terbaik |

Pilih Simplex LP kalau bisa. Jika Excel mengatakan syarat linearitas tidak terpenuhi, periksa apakah ada IF, MIN, MAX, ROUND, atau perkalian antarvariabel dalam rantai rumusmu. Sering kali model bisa ditulis ulang supaya linear, misalnya dengan mengganti "IF(produksi > 250, 250, produksi)" menjadi kendala "produksi <= 250".

## 5.5 Bilangan Bulat dan Pembulatan

Kebetulan contoh tadi menghasilkan angka bulat. Sekarang ubah jam kerja menjadi 145. Solver linear memberi: putih 100, warna 194,44, aromaterapi 83,33, dengan margin Rp 8.450.000. Kamu tidak bisa membuat 0,44 lusin kalau produksi dan penjualan hanya per lusin.

Pilihan pertama, membulatkan ke bawah: 100, 194, 83. Marginnya Rp 8.427.000.

Pilihan kedua, menambah kendala **int** (integer, bilangan bulat) pada B11:D11. Hasilnya: 104 putih, 190 warna, 84 aromaterapi, margin Rp 8.448.000. Perhatikan bahwa jawabannya bukan sekadar hasil pembulatan: lilin putih naik di atas kontrak untuk menghabiskan sisa sumber daya.

Beberapa catatan praktis:

- Pakai kendala int kalau satuannya memang tidak bisa dipecah dan angkanya kecil, misalnya jumlah mesin, orang, atau proyek. Untuk ribuan lusin, pembulatan biasa sering sudah cukup.
- Periksa pengaturan **Integer Optimality** di menu Options Solver. Nilai toleransi selain 0% membuat Solver boleh berhenti sebelum menemukan jawaban terbaik.
- Jangan membulatkan ke atas tanpa memeriksa kendala. Membulatkan warna menjadi 195 dan aroma menjadi 84 akan melanggar parafin dan jam.
- Dengan kendala int, laporan sensitivitas tidak tersedia. Buat dulu versi tanpa int untuk memahami sensitivitas, baru versi int untuk rencana produksi.

Ada juga kendala **bin** (biner): variabel hanya 0 atau 1. Ini berguna untuk keputusan ya atau tidak, misalnya mengambil sebuah proyek atau tidak.

## 5.6 Membaca Hasil: Yang Lebih Berharga daripada Jawabannya

Angka rencana produksi hanya berlaku untuk minggu itu. Pengetahuan tentang **apa yang membatasi** usaha berlaku jauh lebih lama. Setelah Solver selesai, pilih laporan Answer dan Sensitivity sebelum menekan OK.

### Kendala yang mengikat

Kendala disebut **mengikat** (binding) kalau terpakai habis pada solusi terbaik. Selisih antara batas dan pemakaian disebut **slack**.

| Kendala | Terpakai | Batas | Slack | Status |
|---|---|---|---|---|
| Parafin (kg) | 500 | 500 | 0 | Mengikat |
| Jam kerja | 144 | 144 | 0 | Mengikat |
| Putih minimum | 100 | 100 | 0 | Mengikat |
| Warna maksimum | 200 | 250 | 50 | Tidak mengikat |
| Aromaterapi maksimum | 80 | 100 | 20 | Tidak mengikat |

Bacaan bisnisnya: minggu ini Pelita Jaya dibatasi oleh bahan dan tenaga, bukan oleh pasar. Menambah promosi lilin warna tidak akan menambah margin selama parafin dan jam tetap segitu.

### Shadow price

**Shadow price** (harga bayangan) adalah perubahan nilai tujuan bila batas sebuah kendala dinaikkan satu satuan, sementara yang lain tetap.

| Kendala | Shadow price | Berlaku untuk batas antara |
|---|---|---|
| Parafin | Rp 2.500 per kg | 476 sampai 522,5 kg |
| Jam kerja | Rp 50.000 per jam | 135 sampai 150 jam |
| Putih minimum | minus Rp 500 per lusin | rentang dibaca di laporan |
| Warna maksimum | 0 | tidak mengikat |
| Aromaterapi maksimum | 0 | tidak mengikat |

Buktikan sendiri: ubah parafin menjadi 501, jalankan ulang, dan margin menjadi Rp 8.402.500. Naik Rp 2.500.

Cara memakainya:

- **Membeli parafin tambahan.** Shadow price Rp 2.500 adalah batas atas *premi* yang layak dibayar di atas harga normal, karena harga normal parafin sudah diperhitungkan dalam margin. Kalau supplier cadangan meminta tambahan Rp 3.000 per kg di atas harga biasa, tidak layak.
- **Lembur.** Satu jam tambahan bernilai Rp 50.000 margin. Kalau biaya lembur Rp 35.000 per jam (ilustrasi), lembur layak, dengan keuntungan bersih Rp 15.000 per jam. Tetapi hanya sampai 150 jam, yaitu 6 jam tambahan, atau Rp 90.000 bersih. Di atas itu, hitung ulang. Aturan upah lembur diatur ketentuan ketenagakerjaan yang bisa berubah, cek aturan terbaru.
- **Kontrak lilin putih.** Setiap lusin kewajiban tambahan mengurangi margin Rp 500, karena ia mengambil sumber daya dari produk yang lebih menguntungkan. Ini bukan berarti kontraknya harus diputus. Pelanggan tetap punya nilai yang tidak ada di model. Tetapi sekarang kamu tahu harga dari komitmen itu.

Rentang berlaku sama pentingnya dengan angkanya. Di luar rentang, kendala lain mulai mengambil alih dan shadow price berubah. Misalnya menaikkan jam kerja dari 144 ke 170 tidak menghasilkan tambahan 26 x Rp 50.000. Manfaat berhenti di 150 jam, ketika aromaterapi mencapai batas pasar 100 lusin dan parafin habis. Margin maksimum menjadi Rp 8.700.000, naik Rp 300.000 saja.

### Rentang margin dan reduced cost

Laporan sensitivitas juga menunjukkan sampai berapa margin satu produk boleh berubah tanpa mengubah **komposisi rencana**, dengan margin produk lain tetap.

| Produk | Margin sekarang | Rencana tetap sama bila margin antara |
|---|---|---|
| Putih | Rp 12.000 | paling tinggi Rp 12.500 |
| Warna | Rp 18.000 | Rp 17.550 sampai Rp 27.000 |
| Aromaterapi | Rp 45.000 | Rp 30.000 sampai Rp 48.000 |

Margin lilin warna hanya perlu turun sedikit lebih dari Rp 450 untuk mengubah rencana. Ini sinyal bahwa keputusan warna versus putih rapuh, sehingga angka margin keduanya perlu diukur lebih teliti. Sebaliknya, margin aromaterapi boleh meleset cukup jauh ke bawah tanpa mengubah rencana.

**Reduced cost** menunjukkan seberapa jauh margin suatu variabel yang tertahan di batasnya perlu berubah agar ia mau bergerak. Untuk putih nilainya minus Rp 500: margin putih perlu naik lebih dari Rp 500 sebelum layak diproduksi di atas kontrak. Tanda plus atau minus pada laporan bergantung pada arah kendala dan tujuan, jadi selalu terjemahkan ke kalimat bisnis dan uji dengan mengubah input.

### Degenerasi, satu catatan

Kadang lebih banyak kendala mengikat daripada yang diperlukan untuk menentukan titik solusi, disebut **degenerasi**. Gejalanya, shadow price tampak aneh: menambah satu satuan tidak memberi apa-apa, tetapi mengurangi satu satuan sangat merugikan. Kalau ragu, cara paling jujur adalah mengubah batas naik dan turun, menjalankan ulang, dan membaca selisihnya langsung.

## 5.7 Contoh Lain: Minimisasi Biaya dan Alokasi Jam

### Membeli parafin dari dua supplier

Ilustrasi terpisah, supplier fiktif. Kebutuhan minggu ini 500 kg. Supplier A menjual Rp 30.000 per kg dengan pasokan maksimum 300 kg. Supplier B menjual Rp 32.000 per kg, maksimum 400 kg. Dina ingin minimal 150 kg tetap dibeli dari B supaya hubungan tidak putus.

```
Minimalkan    30.000 a + 32.000 b
Kendala       a + b >= 500
              a <= 300
              b <= 400
              b >= 150
              a, b >= 0
```

Jawabannya bisa ditebak tanpa Solver: ambil sebanyak mungkin dari yang murah, a = 300, b = 200, biaya Rp 15.400.000. Kendala minimal 150 dari B tidak mengikat. Contoh ini sengaja sederhana untuk menunjukkan pola **minimisasi**: kebutuhan ditulis sebagai ">=", kapasitas sebagai "<=". Kalau lupa menulis a + b >= 500, Solver akan menjawab "beli nol, biaya nol", dan secara matematika ia benar.

Di dunia nyata, harga bukan satu-satunya kriteria. Mutu, ketepatan waktu, dan tempo pembayaran sama penting. Sebagian bisa dimasukkan sebagai kendala, sebagian lagi tetap perlu pertimbangan manusia.

### Alokasi jam di Studio Kanvas

Studio Kanvas adalah studio software fiktif. Ilustrasi terpisah: bulan depan tim punya 360 jam produktif. Pilihan pemakaiannya:

| Pekerjaan | Margin per jam | Batas |
|---|---|---|
| Proyek klien | Rp 150.000 | paling banyak 280 jam tersedia dari pipeline |
| Retainer pemeliharaan | Rp 100.000 | minimal 60 jam sesuai kontrak |
| Produk sendiri | Rp 0 bulan ini | pemilik menetapkan minimal 40 jam |

Model linearnya memberi proyek klien 260 jam, retainer 60 jam, produk 40 jam, dengan margin Rp 45.000.000. Model ini juga memperlihatkan "harga" investasi pada produk sendiri: setiap jam untuk produk melepas Rp 150.000 margin bulan ini. Angka itu bukan alasan untuk menghentikan produk, karena manfaatnya datang belakangan. Ia alasan untuk memastikan 40 jam tersebut sungguh dipakai dan ada hasil yang ditargetkan.

Perhatikan juga bahwa angka 280 jam dari pipeline adalah perkiraan. Proyek bisa batal. Untuk keputusan seperti ini, jalankan model pada dua atau tiga skenario pipeline seperti di bab 4.

## 5.8 Ketika Solver Gagal atau Menipu

### Tidak ada solusi layak

Misalkan ada pesanan: minimal 200 lusin warna dan 100 lusin aromaterapi, di samping 100 lusin putih. Parafin yang dibutuhkan 100 + 240 + 200 = 540 kg, melebihi 500 kg. Solver akan melaporkan tidak menemukan solusi layak (infeasible). Ini informasi berharga: janji ke pelanggan melampaui kemampuan. Cara mendiagnosisnya, hitung kebutuhan sumber daya pada semua batas minimum, atau lepas kendala satu per satu sampai solusi muncul.

### Nilai tujuan tidak terbatas

Kalau Solver mengatakan sel tujuan tidak konvergen atau tidak terbatas (unbounded), hampir pasti ada kendala yang terlupa. Tidak ada usaha yang bisa untung tak terhingga. Periksa batas bahan, tenaga, pasar, modal kerja, dan ruang simpan.

### Puncak lokal

Pada model nonlinear, GRG bisa berhenti di puncak kecil dan mengira itu puncak tertinggi. Jalankan dari beberapa nilai awal yang berbeda, atau aktifkan opsi Multistart.

### Input yang salah

Ini kegagalan paling umum dan paling tidak terlihat. Kalau jam kerja per lusin aromaterapi sebenarnya 1,2 jam, bukan 0,8, rencana "optimal" akan menyuruhmu membuat sesuatu yang tidak sanggup dikerjakan. Untuk pabrik keluarga, angka seperti takaran dan waktu proses sering hanya ada di kepala satu orang. Ukur langsung beberapa kali, tulis tanggal pengukuran dan siapa yang mengukur, dan beri tingkat keyakinan.

### Kendala yang tidak tertulis

Model tidak tahu bahwa mengganti warna butuh membersihkan wadah, bahwa lilin perlu waktu dingin, bahwa gudang hanya muat sekian, atau bahwa uang untuk membeli bahan aromaterapi belum ada. Tunjukkan rencana kepada orang yang mengerjakannya dan tanya, "Apa yang membuat rencana ini tidak bisa dijalankan?" Jawaban mereka adalah daftar kendala berikutnya.

### Daftar periksa sesudah Solver

- Apakah semua kendala terpenuhi? Cek sendiri di lembar, jangan hanya percaya pesan.
- Apakah jawabannya masuk akal bagi orang yang menjalankan produksi?
- Kendala mana yang mengikat, dan apakah angka batasnya akurat?
- Seberapa jauh input bisa meleset sebelum rencana berubah?
- Apakah ada hal penting yang tidak dimodelkan, dan sudah disebutkan dalam kesimpulan?

## 5.9 Dashboard: Satu Halaman untuk Memutuskan

**Dashboard** adalah tampilan ringkas yang memuat informasi terpenting untuk memantau dan memutuskan, idealnya terbaca dalam satu layar atau satu halaman cetak. Ia bukan tempat menaruh semua data yang kamu punya.

### Mulai dari pemakai dan pertanyaan

Tanyakan tiga hal: siapa yang membaca, seberapa sering, dan keputusan apa yang ia ambil setelah membacanya. Untuk Pak Hasan yang membaca seminggu sekali, pertanyaannya mungkin:

1. Penjualan bulan ini bagaimana dibanding rencana?
2. Apakah kas aman?
3. Bahan apa yang harus dipesan?
4. Siapa yang belum membayar?
5. Apa yang perlu saya lakukan minggu ini?

Setiap elemen dashboard harus menjawab salah satunya. Kalau tidak ada pertanyaan yang dijawab, buang.

### KPI dan definisinya

**KPI** (key performance indicator) adalah ukuran utama yang dipantau. KPI yang baik punya definisi tertulis, sumber data, pembanding, dan tindakan. Buat lembar "Definisi" seperti ini:

| KPI | Definisi | Sumber | Pembanding | Tindakan bila buruk |
|---|---|---|---|---|
| Penjualan bulan berjalan | Nilai barang yang diserahkan, termasuk tempo | Catatan penjualan | Target bulan itu | Hubungi pelanggan rutin yang belum pesan |
| Margin kotor | (Penjualan - HPP) dibagi penjualan | Laporan laba rugi | Bulan lalu | Periksa harga bahan dan pemakaian |
| Kas | Kas fisik ditambah saldo rekening usaha | Hitung kas dan mutasi bank | Batas minimum | Tunda belanja tidak mendesak, tagih piutang |
| Piutang lewat tempo | Tagihan melewati tanggal jatuh tempo | Daftar piutang | Nol | Tagih, tahan pengiriman tempo baru |
| Cukup stok parafin | Stok dibagi pemakaian per minggu | Hitung stok | Titik pesan ulang | Pesan |

Definisi mencegah perdebatan seperti "penjualan itu yang sudah dibayar atau yang sudah dikirim?". Untuk pemakaian kas dan akrual, lihat C01 bab 1.

Angka tanpa pembanding tidak bermakna. "Kas Rp 52.700.000" bisa bagus atau mengkhawatirkan. "Kas Rp 52.700.000, batas minimum Rp 30.000.000, naik Rp 12.700.000 dari bulan lalu" sudah bisa ditindaklanjuti.

### Tata letak

Mata pembaca biasanya mulai dari kiri atas. Susun dari yang paling penting:

| Bagian halaman | Isi |
|---|---|
| Baris atas | Judul, periode, tanggal data terakhir, status pengecekan |
| Baris kedua | Empat atau lima angka KPI besar dengan pembanding |
| Tengah | Satu atau dua grafik tren |
| Bawah | Tabel pengecualian: stok yang harus dipesan, piutang lewat tempo |
| Paling bawah | Catatan dan tindakan minggu ini |

Prinsip tampilan:

- Sedikit warna. Pakai warna menyala hanya untuk hal yang butuh tindakan.
- Jangan mengandalkan warna saja. Tulis juga kata statusnya (PESAN, WASPADA, AMAN), supaya tetap terbaca bila dicetak hitam putih atau oleh orang buta warna.
- Angka dibulatkan secukupnya. Untuk pemilik, "Rp 52,7 juta" lebih cepat dibaca daripada deretan digit.
- Pilih grafik sesuai bab 3: garis untuk tren waktu, batang untuk perbandingan. Sumbu grafik batang mulai dari nol.
- Hindari meteran, grafik 3D, dan hiasan.

## 5.10 Membangun Dashboard Pelita Jaya

### Arsitektur file

| Lembar | Isi | Siapa yang mengubah |
|---|---|---|
| Penjualan | Tabel transaksi: tanggal, pelanggan, produk, lusin, nilai, tunai atau tempo | Pencatat harian |
| Stok | Hasil hitung fisik bahan per tanggal | Kepala produksi |
| Kas | Kas masuk dan keluar dengan kategori | Pencatat harian |
| Input | Periode, target, batas minimum kas, parameter stok | Dina |
| Hitung | Semua rumus perantara | Tidak diisi manual |
| Dashboard | Tampilan satu halaman | Tidak diisi manual |

Data mentah disimpan sebagai **Excel Table** (perintah Format as Table), satu baris per kejadian, tanpa sel gabung dan tanpa baris kosong. Tabel yang diberi nama, misalnya tblJual, akan melebar otomatis sehingga rumus ikut mencakup baris baru.

### Angka utama

Untuk bulan Januari 2027, dashboard memakai data baku Pelita Jaya dari C01 bab 1 (angka ilustrasi):

| KPI | Nilai Januari 2027 |
|---|---|
| Penjualan | Rp 75.000.000 |
| Laba kotor dan marginnya | Rp 32.000.000 (42,7%) |
| Laba bersih | Rp 23.200.000 |
| Kas akhir | Rp 52.700.000 (awal Rp 40.000.000) |
| Piutang usaha | Rp 20.000.000 |
| Utang usaha | Rp 26.000.000 |

Ringkasan penjualan per periode memakai SUMIFS (bab 2):

```
Penjualan = SUMIFS(tblJual[Nilai],
                   tblJual[Tanggal], ">=" & AwalPeriode,
                   tblJual[Tanggal], "<=" & AkhirPeriode)
```

AwalPeriode dan AkhirPeriode adalah nama sel di lembar Input. Mengganti bulan cukup mengubah dua sel itu.

Rincian berikut adalah **ilustrasi terpisah** untuk memperkaya tampilan, dengan total yang dicocokkan ke angka baku:

| Minggu | Penjualan (Rp juta) | Produk | Penjualan (Rp juta) |
|---|---|---|---|
| 1 | 16 | Putih | 30 |
| 2 | 18 | Warna | 27 |
| 3 | 19 | Aromaterapi | 18 |
| 4 | 22 | | |
| Total | 75 | Total | 75 |

### Status stok dan kas

Parameter stok (ilustrasi terpisah): stok parafin 620 kg, pemakaian rata-rata 500 kg per minggu, lama menunggu kiriman (lead time) 1 minggu, stok pengaman setara 0,5 minggu.

```
TitikPesanUlang = PemakaianPerMinggu * (LeadTime + Pengaman)
                = 500 * (1 + 0,5) = 750 kg

CukupUntuk      = Stok / PemakaianPerMinggu
                = 620 / 500 = 1,24 minggu

Status          = IF(Stok < TitikPesanUlang, "PESAN",
                  IF(Stok < TitikPesanUlang * 1,25, "WASPADA", "AMAN"))
```

Stok 620 kg di bawah 750 kg, jadi statusnya PESAN. Jumlah yang dipesan bergantung pada minimum order, harga, dan ruang simpan. Pembahasan persediaan lebih dalam ada di C07 Operations Management.

Untuk kas, misalkan pemilik menetapkan batas minimum Rp 30.000.000 (ilustrasi terpisah). Kas Rp 52.700.000 berstatus AMAN, dengan ruang Rp 22.700.000 di atas batas. Ingat bahwa sebagian uang itu adalah uang muka pelanggan Rp 5.000.000 untuk barang yang belum dikirim, dan masih ada tagihan listrik Rp 2.500.000 serta utang usaha Rp 26.000.000 yang menunggu. Kotak kas di dashboard sebaiknya menampilkan juga "kewajiban dekat" supaya angka besar tidak memberi rasa aman palsu.

Warna status dipasang dengan **Conditional Formatting**: aturan yang mengubah tampilan sel berdasarkan nilainya. Pasang pada sel status, bukan mewarnai manual.

### Sketsa hasil

| PELITA JAYA, Januari 2027 (angka ilustrasi) | | | |
|---|---|---|---|
| **Penjualan** 75,0 jt | **Margin kotor** 42,7% | **Laba bersih** 23,2 jt | **Kas** 52,7 jt, AMAN |
| Grafik garis penjualan mingguan | | Grafik batang penjualan per produk | |
| Stok parafin: 620 kg, cukup 1,24 minggu, **PESAN** | | Piutang: 20,0 jt, daftar lewat tempo | |
| Tindakan: pesan parafin; tagih piutang tertua; siapkan kiriman uang muka Februari | | | |

Sel KPI besar cukup berupa sel biasa dengan huruf besar yang merujuk ke lembar Hitung, misalnya `=Hitung!B4`. Untuk menampilkan teks gabungan:

```
="Kas " & TEXT(Hitung!B9/1000000, "0.0") & " jt, " & Hitung!C9
```

Format di dalam TEXT mengikuti pengaturan regional, jadi sesuaikan titik atau koma desimalnya.

### Menghubungkan Solver ke dashboard

Dashboard yang baik bisa menampilkan rencana produksi minggu depan dari model Solver: 100 putih, 200 warna, 80 aromaterapi (ilustrasi terpisah), beserta kendala yang mengikat. Ingat bahwa Solver **tidak berjalan otomatis** saat input berubah. Tampilkan tanggal terakhir Solver dijalankan, dan beri peringatan bila input sudah berubah. Cara sederhananya: simpan salinan nilai input saat menjalankan Solver, lalu bandingkan.

```
=IF(SUMPRODUCT(--(InputSekarang<>InputSaatSolve)) > 0,
    "RENCANA KEDALUWARSA, jalankan ulang Solver", "Rencana sesuai input")
```

### Versi software company

Untuk Studio Kanvas, halaman yang sama berisi pertanyaan berbeda. **Runway** adalah berapa bulan kas bertahan bila keadaan berlanjut: kas dibagi pengeluaran bersih per bulan. **Pipeline** adalah daftar calon proyek dengan nilai dan peluang jadi. Nilai tertimbang pipeline adalah jumlah nilai kali peluang. Tampilkan dua angka runway: tanpa pendapatan baru sama sekali, dan dengan pendapatan yang sudah dikontrak. Jangan menganggap nilai tertimbang pipeline sebagai uang yang pasti datang.

## 5.11 Menjaga Dashboard Tetap Dipercaya

Dashboard mati bukan karena rumusnya rusak, melainkan karena sekali angkanya salah, orang berhenti percaya. Empat kebiasaan mencegahnya.

**Pengecekan otomatis.** Sediakan sel kontrol, lalu tampilkan ringkasannya di baris atas dashboard. Contoh: total penjualan di Hitung sama dengan total di tabel transaksi; penjualan per produk berjumlah sama dengan total; neraca seimbang; tidak ada kode produk yang tidak dikenal; tidak ada stok negatif.

```
=IF(ABS(SUM(PerProduk) - TotalPenjualan) < 1, "OK", "CEK SELISIH")
```

**Jadwal dan penanggung jawab.** Tulis di lembar Input: siapa mengisi apa, kapan, dan kapan dashboard dibaca bersama. Misalnya penjualan dicatat harian, stok dihitung tiap Sabtu, dashboard dibahas Senin pagi 20 menit.

**Perlindungan dan versi.** Kunci lembar Hitung dan Dashboard dari pengisian tidak sengaja. Simpan salinan bulanan dengan nama yang jelas. Proteksi lembar Excel bukan pengamanan data, jadi batasi akses file yang berisi angka keluarga.

**Pangkas berkala.** Tiap tiga bulan tanyakan: angka mana yang tidak pernah memicu tindakan? Keluarkan dari halaman utama.

## Studi Kasus: Rencana Produksi yang Tidak Jalan

Kasus ini fiktif. Dina membuat model Solver untuk pertama kali dan dengan bangga menunjukkan hasilnya kepada ayahnya: minggu depan buat 100 lusin putih, 200 warna, 80 aromaterapi. Margin naik dibanding pola biasa, yaitu 200 putih, 150 warna, dan 40 aromaterapi.

Pola biasa itu memberi margin 200 x 12.000 + 150 x 18.000 + 40 x 45.000 = Rp 6.900.000, dengan parafin 460 kg dan jam kerja 117. Rencana baru memberi Rp 8.400.000.

Pak Hasan membaca sebentar, lalu berkata tiga hal. Pertama, aromaterapi butuh cetakan gelas, dan cetakannya hanya cukup untuk 50 lusin per minggu. Kedua, pewangi dipesan dari supplier yang butuh dua minggu. Ketiga, "jam kerja 144" itu menghitung dirinya, padahal ia tidak ikut menuang lilin setiap hari.

Dina tidak membantah. Ia menurunkan batas aromaterapi menjadi 50 dan jam kerja menjadi 135, lalu menjalankan ulang. Hasilnya: 100 putih, 250 warna, dan 50 aromaterapi, dengan margin Rp 7.950.000. Parafin terpakai 500 kg dan jam kerja 135. Angkanya lebih kecil daripada rencana pertama, tetapi lebih mungkin dikerjakan, dan masih Rp 1.050.000 di atas pola biasa. Soal pewangi belum masuk model: Dina masih harus mengecek stoknya sebelum rencana dijalankan.

Pelajarannya:

1. Model versi pertama adalah alat untuk memancing pengetahuan, bukan jawaban akhir. Kendala tersembunyi muncul ketika orang lapangan melihat rencana yang konkret.
2. Angka kapasitas harus berasal dari pengamatan, bukan perkiraan di meja.
3. Cara menyampaikan penting. "Ini usul, tolong tunjukkan yang salah" membuka percakapan. "Komputer bilang begini" menutupnya.

Pertanyaan diskusi: kendala mana yang layak diinvestasikan untuk dilonggarkan, apakah cetakan, pewangi, atau tenaga? Data apa yang kamu butuhkan untuk memutuskannya?

## Kesalahan Umum

- **Lupa kendala non-negatif atau kebutuhan minimum.** Akibatnya produksi negatif atau biaya nol.
- **Memaksimalkan penjualan, bukan margin.** Produk dengan omzet besar belum tentu menyumbang paling banyak.
- **Memasukkan biaya tetap yang dibagi rata ke margin per unit.** Ini bisa membuat produk yang sebenarnya menguntungkan tampak rugi.
- **Menanam angka di rumus kendala.** Batas harus ada di sel input.
- **Membaca shadow price di luar rentang berlakunya.**
- **Menganggap hasil Solver otomatis terbaru.** Ia hanya berubah bila dijalankan ulang.
- **Dashboard sebagai pameran.** Dua belas grafik tanpa satu pun tindakan.
- **Angka tanpa periode, satuan, atau pembanding.**
- **Mengetik angka langsung di dashboard** untuk "menambal" data yang belum masuk.
- **Tidak menulis asumsi dalam kesimpulan.** Pembaca mengira rencana itu pasti.

## Rangkuman

- Optimasi mencari nilai variabel keputusan yang membuat satu tujuan sebaik mungkin tanpa melanggar kendala.
- Tulis tiga kalimat (boleh memutuskan apa, ingin apa, tidak boleh apa) sebelum membangun model.
- Pada model linear, solusi terbaik ada di titik sudut daerah layak. Solver dengan Simplex LP menemukannya.
- Kendala yang mengikat menunjukkan apa yang membatasi usaha. Shadow price menunjukkan nilai satu satuan tambahan, hanya dalam rentang tertentu.
- Jawaban pecahan tidak selalu boleh dibulatkan begitu saja. Gunakan kendala int bila perlu.
- Infeasible berarti janji melampaui kemampuan; unbounded berarti ada kendala yang lupa.
- Dashboard dimulai dari pertanyaan pemakai. Tiap angka butuh definisi, pembanding, dan tindakan.
- Kepercayaan pada dashboard dijaga dengan pengecekan otomatis, jadwal, dan penanggung jawab.

## Glosarium

- **Solver**: add-in untuk mencari solusi optimasi.
- **Variabel keputusan**: nilai yang boleh diatur.
- **Fungsi tujuan**: angka yang dimaksimalkan atau diminimalkan.
- **Kendala (constraint)**: batas yang harus dipenuhi.
- **Margin kontribusi**: harga jual dikurangi biaya variabel.
- **Daerah layak**: semua kombinasi yang memenuhi seluruh kendala.
- **Binding**: kendala yang terpakai habis.
- **Slack**: sisa kapasitas pada kendala.
- **Shadow price**: perubahan nilai tujuan per satu satuan tambahan batas.
- **Reduced cost**: seberapa jauh koefisien harus berubah agar variabel yang tertahan mau bergerak.
- **Infeasible**: tidak ada solusi yang memenuhi semua kendala.
- **Unbounded**: nilai tujuan bisa membesar tanpa batas dalam model.
- **Dashboard**: ringkasan satu halaman untuk memantau dan memutuskan.
- **KPI**: ukuran kinerja utama.
- **Runway**: lama kas bertahan pada laju pengeluaran bersih tertentu.
- **Pipeline**: daftar calon penjualan beserta nilai dan peluangnya.

## Soal Latihan

Semua angka pada soal adalah angka ilustrasi terpisah.

### Bagian A: Konsep

**A1.** Jelaskan perbedaan pertanyaan yang dijawab Goal Seek, data table, dan Solver. Beri satu contoh pabrik lilin untuk masing-masing.

**A2.** Mengapa biaya sewa bulanan biasanya tidak memengaruhi campuran produk terbaik minggu ini?

**A3.** Shadow price jam kerja Rp 50.000 dengan rentang berlaku 135 sampai 150 jam. Seorang rekan berkata, "Kalau kita tambah 40 jam, margin naik Rp 2.000.000." Apa yang salah?

**A4.** Sebutkan empat hal yang harus dimiliki sebuah KPI di dashboard agar berguna.

### Bagian B: Hitungan dan Penerapan

**B1.** Sebuah usaha membuat dua produk. Produk X memberi margin Rp 20.000 dan butuh 2 kg bahan serta 1 jam. Produk Y memberi margin Rp 30.000 dan butuh 2 kg bahan serta 3 jam. Tersedia 200 kg bahan dan 180 jam. Tuliskan modelnya, cari semua titik sudut, dan tentukan rencana terbaik.

**B2.** Dengan data B1, hitung shadow price bahan dan jam kerja dengan menambah masing-masing satu satuan.

**B3.** Untuk model tiga produk Pelita Jaya (bagian 5.3 dan 5.4), ubah jam kerja menjadi 130, batas lain tetap. Tentukan rencana terbaik tanpa kendala int, lalu dengan kendala int. Jelaskan mengapa jumlah lilin putih naik di atas kontrak.

**B4.** Stok sumbu 4.000 buah, pemakaian 1.500 per minggu, lead time 2 minggu, stok pengaman 0,5 minggu. Hitung titik pesan ulang, cukup untuk berapa minggu, dan statusnya memakai aturan bagian 5.10.

**B5.** Studio Kanvas punya kas Rp 90.000.000 dan pengeluaran Rp 30.000.000 per bulan. Pendapatan terkontrak Rp 12.000.000 per bulan selama enam bulan ke depan. Pipeline: proyek P Rp 40.000.000 peluang 50%, proyek Q Rp 25.000.000 peluang 20%. Hitung runway tanpa pendapatan, runway dengan pendapatan terkontrak, dan nilai tertimbang pipeline. Mengapa nilai tertimbang tidak boleh langsung ditambahkan ke kas?

### Bagian C: Kasus

**C1.** Seorang pemilik usaha lilin fiktif meminta dashboard berisi "semua angka": 25 metrik, 9 grafik, dan seluruh daftar transaksi. Rancang tanggapanmu: pertanyaan apa yang akan kamu ajukan, lima angka apa yang kamu usulkan di halaman utama, dan bagaimana memperlakukan sisanya.

**C2.** Model Solver menyarankan menghentikan produksi lilin putih karena marginnya paling kecil. Padahal lilin putih dibeli oleh toko-toko yang juga membeli produk lain. Bagaimana kamu memasukkan pertimbangan ini ke model, dan apa yang tetap harus diputuskan di luar model?

## Tugas Lapangan: Satu Model dan Satu Halaman

Pilih salah satu jalur sesuai proyek PRE3: pabrik lilin (penjualan, stok bahan, kas) atau software company (runway dan pipeline). Waktunya dua sampai tiga minggu.

> Untuk pabrik lilin, bicarakan dulu dengan ayahmu. Jelaskan bahwa tujuannya membantu, dan bahwa pengetahuannya tentang proses adalah bahan terpenting model ini. Simpan angka usaha keluarga dengan aman.

1. Wawancarai pemakai dashboard 20 sampai 30 menit. Tulis lima pertanyaan yang ingin ia jawab tiap minggu.
2. Buat lembar data mentah dan mulai mencatat. Dua minggu data nyata lebih berharga daripada setahun data karangan.
3. Buat lembar Definisi untuk tiap KPI.
4. Bangun dashboard satu halaman dengan minimal satu sel pengecekan.
5. Rumuskan satu masalah optimasi nyata, misalnya campuran produksi atau alokasi jam. Ukur sendiri minimal satu koefisien (misalnya jam per lusin). Angka yang belum diukur beri label "perkiraan".
6. Jalankan Solver, tunjukkan hasilnya kepada orang yang mengerjakan, dan catat kendala yang terlupa.
7. Tulis satu halaman kesimpulan: rekomendasi, kendala yang mengikat, asumsi paling rapuh, dan data berikutnya yang akan dikumpulkan.

Kirim file model (angka boleh disamarkan) dan kesimpulanmu kepada Claude sebagai dosen untuk dinilai.

## Bacaan Lanjutan

- Wayne L. Winston, *Microsoft Excel Data Analysis and Business Modeling*. Banyak latihan Solver dari yang sederhana sampai rumit.
- Stephen G. Powell dan Kenneth R. Baker, *Management Science: The Art of Modeling with Spreadsheets*. Kuat pada cara merumuskan model.
- Stephen Few, *Information Dashboard Design*. Prinsip merancang dashboard yang mudah dibaca.

Dengan bab ini PRE3 selesai. Lanjutkan ke ujian akhir PRE3.
