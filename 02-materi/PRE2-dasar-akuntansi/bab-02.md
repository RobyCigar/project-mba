# Bab 2. Debit, Kredit, dan Jurnal

> PRE2 Dasar Akuntansi. Bab kedua. Pastikan kamu sudah nyaman dengan persamaan akuntansi di bab 1, karena seluruh aturan di bab ini diturunkan dari sana.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan arti debit dan kredit tanpa menyamakannya dengan "tambah" dan "kurang" atau "buruk" dan "baik".
2. Menentukan saldo normal setiap jenis akun dan menurunkannya dari persamaan akuntansi.
3. Membuat daftar akun sederhana untuk usaha kecil.
4. Menganalisis transaksi harian menjadi jurnal yang seimbang, termasuk jurnal majemuk.
5. Menghubungkan setiap jurnal dengan bukti, dan memperbaiki jurnal yang salah dengan cara yang bisa dilacak.
6. Menetapkan rutinitas pencatatan harian yang bisa didelegasikan.

## Cara Belajar Bab Ini

Perkiraan waktunya satu sampai dua minggu. Bab ini tidak sulit secara logika, tetapi butuh pengulangan sampai refleks.

1. Baca 2.1 sampai 2.6 sambil menulis ulang tabel saldo normal dari ingatan.
2. Di 2.7, tutup jurnalnya. Tulis sendiri di kertas, baru cocokkan.
3. Kerjakan 2.9 (hari di pabrik lilin) dengan cara yang sama.
4. Kerjakan soal latihan, lalu mulai buku jurnal di tugas lapangan.

Saran praktis: setiap kali salah, tulis alasannya dalam satu kalimat. Kesalahan yang sama biasanya muncul berulang, misalnya selalu terbalik pada utang. Daftar kesalahan pribadimu lebih berguna daripada membaca ulang bab.

## 2.1 Mengapa Perlu Debit dan Kredit

Di bab 1 kamu mencatat transaksi dalam tabel: satu kolom per pos, diisi plus atau minus. Untuk 15 transaksi cara itu enak. Coba bayangkan 40 pos dan 500 transaksi sebulan. Tabelnya akan selebar dinding, kosong di hampir semua sel, dan salah tanda minus mudah sekali lolos.

Pembukuan berpasangan (double-entry bookkeeping) memecahkan masalah itu dengan cara yang rapi:

- Setiap pos diberi tempat sendiri yang disebut **akun** (account).
- Setiap akun punya dua sisi: kiri disebut **debit**, kanan disebut **kredit**.
- Setiap transaksi dicatat dengan total debit sama dengan total kredit.

Cara mencatat ini sudah dipakai pedagang di Italia sejak berabad-abad lalu, dan Luca Pacioli menerbitkan uraian sistematisnya pada 1494. Alasan ia bertahan lama adalah karena punya pemeriksaan bawaan. Kalau total debit tidak sama dengan total kredit, pasti ada yang salah.

Buat orang sistem informasi: anggap setiap transaksi sebagai sebuah *record* yang punya beberapa baris, dan ada *constraint* bahwa jumlah kolom debit harus sama dengan jumlah kolom kredit. Kalau constraint dilanggar, record ditolak. Kita tidak memakai angka negatif, hanya memilih kolom.

## 2.2 Akun dan Daftar Akun

**Akun** adalah wadah untuk mengumpulkan semua perubahan pada satu pos, misalnya Kas, Piutang Usaha, atau Beban Sewa. Kumpulan seluruh akun yang dipakai usaha disebut **daftar akun** (chart of accounts).

### Lima kelompok akun

| Kelompok | Contoh | Nomor yang lazim dipakai |
|---|---|---|
| Aset | Kas, Piutang Usaha, Peralatan | 1xx |
| Liabilitas | Utang Usaha, Utang Pinjaman | 2xx |
| Ekuitas | Modal, Prive | 3xx |
| Pendapatan | Pendapatan Jasa, Penjualan | 4xx |
| Beban | Beban Gaji, Beban Sewa | 5xx |

Nomor hanyalah kebiasaan yang memudahkan, bukan aturan wajib. Yang penting nomornya konsisten dan memberi ruang untuk akun baru.

### Daftar akun Studio Kanvas

Ini daftar akun untuk contoh berkelanjutan di bab ini (studio software fiktif dengan pemilik Raka, sama dengan simulasi bab 1, angka ilustrasi terpisah).

| No | Akun | Kelompok |
|---|---|---|
| 101 | Kas | Aset |
| 102 | Piutang Usaha | Aset |
| 121 | Peralatan | Aset |
| 201 | Utang Usaha | Liabilitas |
| 202 | Utang Tagihan | Liabilitas |
| 203 | Pendapatan Diterima di Muka | Liabilitas |
| 211 | Utang Pinjaman | Liabilitas |
| 301 | Modal Raka | Ekuitas |
| 302 | Prive Raka | Ekuitas (pengurang) |
| 401 | Pendapatan Jasa | Pendapatan |
| 501 | Beban Sewa | Beban |
| 502 | Beban Gaji | Beban |
| 503 | Beban Internet dan Listrik | Beban |
| 504 | Beban Domain dan Hosting | Beban |
| 505 | Beban Bunga | Beban |

Perhatikan nama **Pendapatan Diterima di Muka**. Namanya mengandung kata "pendapatan", tetapi ia liabilitas. Ini jebakan klasik.

### Prinsip menyusun daftar akun

1. Cukup rinci untuk menjawab pertanyaanmu, tidak lebih. Kalau kamu ingin tahu biaya pewarna terpisah dari parafin, pisahkan. Kalau tidak pernah dipakai untuk keputusan, gabungkan.
2. Satu nama untuk satu hal. Jangan ada "Listrik", "Beban PLN", dan "Biaya Listrik" sekaligus.
3. Tulis penjelasan singkat tiap akun supaya orang lain mengisinya sama dengan kamu.
4. Hindari akun "Lain-lain" yang menampung segalanya.

## 2.3 Arti Debit dan Kredit

Ini bagian yang paling sering membuat pemula bingung, jadi kita luruskan dulu.

**Debit hanya berarti sisi kiri sebuah akun. Kredit hanya berarti sisi kanan.** Singkatannya **Dr** dan **Cr**. Keduanya tidak berarti "tambah" atau "kurang", dan tidak berarti "baik" atau "buruk". Apakah debit menambah atau mengurangi bergantung pada jenis akunnya.

### Akun T

Cara paling mudah membayangkan akun adalah **akun T**, bentuknya seperti huruf T: nama akun di atas, sisi kiri untuk debit, sisi kanan untuk kredit. Misalnya kas Studio Kanvas setelah tiga transaksi awal (dalam ribuan):

```
                     Kas (101)
        Debit                 Kredit
  S1    50.000            S5    3.000
  S4    20.000
  S6    15.000
  ---------------
  Jumlah 85.000           Jumlah 3.000
  Saldo debit 82.000
```

**Saldo** akun adalah selisih jumlah sisi debit dan kredit, ditempatkan di sisi yang lebih besar. Akun T adalah alat berpikir. Pemindahan lengkap dari jurnal ke buku besar, serta pemeriksaan neraca saldo, dibahas di bab 3.

### Mengapa mutasi bank terlihat terbalik

Kalau kamu membaca mutasi rekening, uang masuk sering ditandai "CR". Lalu kamu belajar di sini bahwa kas bertambah berarti **debit**. Tidak ada yang salah. Bank mencatat dari sudut pandang bank. Uang di rekeningmu bagi bank adalah kewajiban kepada kamu. Uang masuk menaikkan utang bank kepadamu, dan kewajiban naik dicatat di kredit. Di pembukuanmu, uang itu aset, jadi naiknya di debit. Selalu catat dari sudut pandang usahamu.

## 2.4 Saldo Normal

Aturan debit dan kredit tidak perlu dihafal sebagai daftar lepas. Semuanya turun dari persamaan:

```
Aset = Liabilitas + Ekuitas
```

Aset ada di **kiri** persamaan, maka aset bertambah di sisi **kiri** (debit). Liabilitas dan ekuitas ada di **kanan**, maka bertambah di sisi **kanan** (kredit). Berkurangnya tentu di sisi sebaliknya.

Sisi tempat sebuah akun bertambah disebut **saldo normal** (normal balance).

Ekuitas punya empat penggerak. Pendapatan menambah ekuitas, jadi arahnya sama dengan ekuitas: bertambah di kredit. Beban dan prive mengurangi ekuitas, jadi bertambah di debit. Perhatikan: "beban bertambah" dicatat di debit, karena beban yang membesar berarti ekuitas mengecil.

### Tabel saldo normal

| Jenis akun | Bertambah di | Berkurang di | Saldo normal |
|---|---|---|---|
| Aset | Debit | Kredit | Debit |
| Liabilitas | Kredit | Debit | Kredit |
| Modal | Kredit | Debit | Kredit |
| Prive | Debit | Kredit | Debit |
| Pendapatan | Kredit | Debit | Kredit |
| Beban | Debit | Kredit | Debit |

### Cara mengingat

Kelompokkan jadi dua:

- **Bertambah di debit**: Prive, Beban, Aset. Singkat "PBA".
- **Bertambah di kredit**: Liabilitas, Modal, Pendapatan. Singkat "LMP".

Kamu boleh membuat singkatanmu sendiri. Yang lebih penting adalah bisa menurunkannya kembali dari persamaan kalau lupa.

### Persamaan versi lebar

Kalau semua lima kelompok dijejer, persamaannya bisa ditulis begini:

```
Aset + Beban + Prive = Liabilitas + Modal + Pendapatan
```

Semua di kiri bersaldo normal debit, semua di kanan bersaldo normal kredit. Persis seperti persamaan awal, hanya ekuitasnya diurai.

### Saldo yang tidak normal

Kalau akun Kas bersaldo kredit, ada yang aneh: kas tidak bisa kurang dari nol, kecuali ada fasilitas cerukan (overdraft) di bank. Kalau Utang Usaha bersaldo debit, mungkin kamu membayar lebih, atau ada pembelian yang belum dicatat. Saldo tidak normal tidak selalu salah, tetapi selalu layak diperiksa.

## 2.5 Lima Pertanyaan untuk Setiap Transaksi

Saat menjurnal, ikuti urutan yang sama. Lambat di awal, lama-lama menjadi otomatis.

1. **Akun apa saja yang terlibat?** Minimal dua.
2. **Masing-masing kelompok apa?** Aset, liabilitas, modal, prive, pendapatan, atau beban.
3. **Naik atau turun?**
4. **Jadi debit atau kredit?** Pakai tabel saldo normal.
5. **Apakah total debit sama dengan total kredit?**

Contoh: membayar gaji Rp 9.000.000 tunai.

1. Akun: Beban Gaji dan Kas.
2. Beban Gaji adalah beban, Kas adalah aset.
3. Beban naik, kas turun.
4. Beban naik: debit. Aset turun: kredit.
5. Debit 9.000.000, kredit 9.000.000. Seimbang.

Kesalahan yang paling umum ada di langkah 2. Kalau kelompoknya salah, semuanya salah.

## 2.6 Jurnal Umum

**Jurnal** (journal) adalah catatan kronologis semua transaksi, sebelum dikelompokkan per akun. Karena urut waktu, jurnal menjawab pertanyaan "apa yang terjadi pada tanggal ini". Bentuk paling umum disebut **jurnal umum** (general journal).

Format standarnya:

| Tanggal | Akun dan keterangan | Debit (Rp) | Kredit (Rp) |
|---|---|---|---|
| 3 Mar | Peralatan | 8.000.000 | |
| | Utang Usaha | | 8.000.000 |
| | Beli monitor dan router, tempo 30 hari, nota 114 | | |

Konvensinya:

- Akun debit ditulis lebih dulu.
- Akun kredit ditulis setelahnya, biasanya menjorok ke kanan.
- Ada keterangan singkat yang bisa dipahami orang lain enam bulan lagi.
- Ada nomor atau rujukan bukti.

Di buku ini kita juga memakai bentuk blok agar ringkas:

```
Dr Peralatan            8.000.000
    Cr Utang Usaha                  8.000.000
```

### Bukti transaksi

Jurnal tanpa bukti hanyalah cerita. Bukti bisa berupa nota, invoice, kwitansi, bukti transfer, surat jalan, atau kontrak. Untuk transaksi internal tanpa dokumen, misalnya prive, buat **bukti kas keluar** sederhana yang ditandatangani pengambil.

Praktik yang murah: beri nomor urut pada tiap bukti, tulis nomor itu di jurnal, dan simpan foto atau fisiknya per bulan. Nomor urut membantu menemukan bukti yang hilang, karena celah dalam urutan langsung terlihat.

### Keterangan yang baik

"Bayar" tidak berguna. "Bayar utang perangkat ke toko komputer, nota 114, transfer" berguna. Aturan sederhana: tulis **siapa**, **apa**, dan **bukti**.

## 2.7 Menjurnal Bulan Pertama Studio Kanvas

Kita jurnal 15 transaksi dari bab 1. Tanggalnya ilustrasi, angka ilustrasi terpisah. Tulis jurnalmu sendiri sebelum membaca.

**S1, 1 Maret. Raka menyetor Rp 50.000.000.** Kas (aset) naik, Modal naik.

```
Dr Kas                  50.000.000
    Cr Modal Raka                   50.000.000
```

**S2, 1 Maret. Raka memasukkan laptop senilai Rp 12.000.000.** Peralatan naik, Modal naik. Bukti: berita acara sederhana yang menyebut barang dan nilai yang disepakati.

```
Dr Peralatan            12.000.000
    Cr Modal Raka                   12.000.000
```

**S3, 3 Maret. Beli monitor dan perangkat jaringan tempo Rp 8.000.000.**

```
Dr Peralatan            8.000.000
    Cr Utang Usaha                  8.000.000
```

**S4, 4 Maret. Pinjam Rp 20.000.000 dari koperasi.** Kas naik, liabilitas naik. Tidak ada pendapatan.

```
Dr Kas                  20.000.000
    Cr Utang Pinjaman               20.000.000
```

**S5, 5 Maret. Bayar sewa ruang bulan Maret Rp 3.000.000.** Sewa untuk bulan berjalan langsung menjadi beban. Kalau dibayar untuk beberapa bulan sekaligus, sebagian menjadi aset dulu (bab 4).

```
Dr Beban Sewa           3.000.000
    Cr Kas                          3.000.000
```

**S6, 10 Maret. Terima Rp 15.000.000 untuk website yang selesai.**

```
Dr Kas                  15.000.000
    Cr Pendapatan Jasa              15.000.000
```

**S7, 15 Maret. Serahkan aplikasi dan tagih Rp 18.000.000.** Pendapatan sudah diakui karena pekerjaan selesai dan diserahkan, walaupun uang belum masuk.

```
Dr Piutang Usaha        18.000.000
    Cr Pendapatan Jasa              18.000.000
```

**S8, 18 Maret. Bayar sebagian utang perangkat Rp 5.000.000.** Utang turun: debit. Kas turun: kredit.

```
Dr Utang Usaha          5.000.000
    Cr Kas                          5.000.000
```

**S9, 25 Maret. Bayar gaji Rp 9.000.000.**

```
Dr Beban Gaji           9.000.000
    Cr Kas                          9.000.000
```

**S10, 26 Maret. Terima sebagian pelunasan S7 Rp 10.000.000.** Dua akun aset: satu naik, satu turun. Pendapatan tidak disentuh.

```
Dr Kas                  10.000.000
    Cr Piutang Usaha                10.000.000
```

**S11, 27 Maret. Terima uang muka proyek April Rp 6.000.000.**

```
Dr Kas                  6.000.000
    Cr Pendapatan Diterima di Muka  6.000.000
```

**S12, 28 Maret. Raka mengambil Rp 4.000.000.**

```
Dr Prive Raka           4.000.000
    Cr Kas                          4.000.000
```

**S13, 31 Maret. Tagihan internet dan listrik Rp 1.200.000 belum dibayar.**

```
Dr Beban Internet dan Listrik  1.200.000
    Cr Utang Tagihan                       1.200.000
```

**S14, 31 Maret. Raka membayar domain dan hosting Rp 600.000 dari uang pribadi, dianggap tambahan modal.** Aset usaha tidak berubah, tetapi beban terjadi dan modal bertambah. Di sini diasumsikan biaya ini untuk periode berjalan.

```
Dr Beban Domain dan Hosting    600.000
    Cr Modal Raka                          600.000
```

**S15, 31 Maret. Bayar cicilan: pokok Rp 2.000.000 dan bunga Rp 200.000.** Ini **jurnal majemuk** (compound entry), yaitu jurnal dengan lebih dari dua baris.

```
Dr Utang Pinjaman       2.000.000
Dr Beban Bunga            200.000
    Cr Kas                          2.200.000
```

Total debit 2.200.000, total kredit 2.200.000.

### Pemeriksaan sederhana

Total seluruh kolom debit dari S1 sampai S15 adalah Rp 164.000.000, sama dengan total kolom kreditnya. Hitung sendiri dengan menjumlahkan tiap jurnal (dalam ribuan): 50.000 + 12.000 + 8.000 + 20.000 + 3.000 + 15.000 + 18.000 + 5.000 + 9.000 + 10.000 + 6.000 + 4.000 + 1.200 + 600 + 2.200 = 164.000.

Biasakan menghitung ulang setiap total, termasuk yang tertulis di laporan orang lain. Jurnalnya yang menjadi dasar, bukan angka total yang disebut.

Langkah berikutnya, memindahkan jurnal ke akun masing-masing dan menyusun neraca saldo, ada di bab 3. Sebagai bocoran, saldo Kas setelah 15 jurnal ini Rp 77.800.000, cocok dengan lembar kerja bab 1.

## 2.8 Jurnal Majemuk, Setoran Barang, dan Pembayaran Sebagian

Satu transaksi boleh melibatkan lebih dari dua akun. Aturannya tetap: total debit sama dengan total kredit. Berikut tiga bentuk yang sering muncul (ilustrasi terpisah).

**Beli sebagian tunai, sebagian tempo.** Beli kamera Rp 10.000.000, bayar Rp 4.000.000, sisanya tempo.

```
Dr Peralatan            10.000.000
    Cr Kas                          4.000.000
    Cr Utang Usaha                  6.000.000
```

**Jual sebagian tunai, sebagian tempo.** Jasa Rp 7.000.000 selesai, dibayar Rp 2.000.000 sekarang.

```
Dr Kas                  2.000.000
Dr Piutang Usaha        5.000.000
    Cr Pendapatan Jasa              7.000.000
```

**Uang muka lalu penyerahan.** Saat pekerjaan yang uang mukanya Rp 6.000.000 selesai, dan sisa tagihan Rp 9.000.000:

```
Dr Pendapatan Diterima di Muka  6.000.000
Dr Piutang Usaha                9.000.000
    Cr Pendapatan Jasa                      15.000.000
```

Perhatikan pendapatannya Rp 15.000.000, bukan hanya Rp 9.000.000 yang baru ditagih. Uang muka berubah dari kewajiban menjadi pendapatan.

Hindari menggabungkan beberapa kejadian yang berbeda menjadi satu jurnal hanya karena terjadi pada hari yang sama. Satu jurnal sebaiknya sama dengan satu kejadian dan satu bukti utama.

## 2.9 Transaksi Harian di Pabrik Lilin

Sekarang pakai suasana pabrik. Ini **satu hari ilustrasi terpisah** di Pelita Jaya, usaha fiktif. Ia tidak mengubah data Januari 2027 yang dipakai di matkul lain.

Daftar akun tambahan: Persediaan Bahan Baku, Persediaan Barang Jadi, Penjualan, Retur Penjualan, Harga Pokok Penjualan, Beban Pengiriman, Kas Kecil, Bank, Prive Pak Hasan.

Di contoh ini kas dipisah menjadi **Kas Kecil** (tunai di laci) dan **Bank**. Pemisahan ini membuat rekonsiliasi lebih mudah.

### Transaksinya

1. Parafin Rp 3.000.000 diterima dengan tempo 14 hari.
2. Lilin dijual tunai Rp 1.200.000, biaya produksinya Rp 700.000.
3. Lilin dikirim ke toko dengan tempo, harga Rp 2.500.000, biaya Rp 1.500.000.
4. Toko tersebut mengembalikan lilin yang retak, harga jual Rp 200.000, biaya Rp 120.000, dan barang masih bisa dilebur ulang.
5. Pewarna Rp 150.000 dibeli tunai.
6. Ongkos kirim Rp 100.000 dibayar tunai.
7. Uang muka Rp 500.000 untuk pesanan souvenir diterima tunai.
8. Uang tunai Rp 1.000.000 disetor ke bank.
9. Pak Hasan membawa pulang lilin dengan biaya Rp 60.000.

### Jurnalnya

```
(1) Dr Persediaan Bahan Baku      3.000.000
        Cr Utang Usaha                       3.000.000

(2a) Dr Kas Kecil                 1.200.000
        Cr Penjualan                         1.200.000
(2b) Dr Harga Pokok Penjualan       700.000
        Cr Persediaan Barang Jadi              700.000

(3a) Dr Piutang Usaha             2.500.000
        Cr Penjualan                         2.500.000
(3b) Dr Harga Pokok Penjualan     1.500.000
        Cr Persediaan Barang Jadi            1.500.000

(4a) Dr Retur Penjualan             200.000
        Cr Piutang Usaha                       200.000
(4b) Dr Persediaan Barang Jadi      120.000
        Cr Harga Pokok Penjualan               120.000

(5) Dr Persediaan Bahan Baku        150.000
        Cr Kas Kecil                           150.000

(6) Dr Beban Pengiriman             100.000
        Cr Kas Kecil                           100.000

(7) Dr Kas Kecil                    500.000
        Cr Pendapatan Diterima di Muka         500.000

(8) Dr Bank                       1.000.000
        Cr Kas Kecil                         1.000.000

(9) Dr Prive Pak Hasan               60.000
        Cr Persediaan Barang Jadi               60.000
```

### Beberapa catatan

Pada nomor 2 dan 3, penjualan selalu dicatat dengan dua jurnal: pendapatan dan harga pokoknya. Cara mencatat persediaan seperti ini, yang memperbarui stok setiap kali ada penjualan, disebut **sistem perpetual**. Ada juga **sistem periodik**, yang menghitung harga pokok di akhir periode dari stok fisik. Usaha kecil dengan pencatatan manual kadang memilih periodik, asalkan stoknya dihitung teratur. Pilih satu dan konsisten.

Pada nomor 4, **Retur Penjualan** adalah akun **kontra** (contra account), yaitu akun yang mengurangi akun pasangannya, dalam hal ini Penjualan. Saldo normalnya debit, berlawanan dengan Penjualan. Kita bisa saja langsung mendebit Penjualan, tetapi dengan akun terpisah pemilik bisa melihat berapa banyak barang yang dikembalikan, yang berguna untuk memantau mutu. Akun kontra lain yang akan kamu temui di bab 4 adalah Akumulasi Penyusutan.

Barang retur dianggap bernilai sebesar biayanya karena bisa dilebur ulang. Kalau rusak total, nilainya tidak boleh tetap dianggap persediaan.

Pada nomor 8, setor ke bank hanya memindahkan aset. Tidak ada pendapatan atau beban.

Pada nomor 9, prive bisa berupa barang. Nilainya pada biaya, bukan harga jual, karena usaha tidak menjualnya. Perlakuan pajak atas pemakaian sendiri bisa berbeda, jadi cek aturan terbaru.

### Periksa

Total debit semua jurnal di atas adalah Rp 11.030.000, sama dengan total kreditnya. Hitung sendiri sebagai latihan.

### Membaca jurnal terbalik: dari jurnal ke cerita

Kemampuan sebaliknya sama pentingnya. Sebagai pemilik atau penerus, kamu lebih sering **membaca** jurnal buatan orang lain daripada menulisnya. Latih dengan pertanyaan: akun apa yang didebit, dari mana sumbernya (akun yang dikredit), dan kejadian apa yang masuk akal.

| Jurnal (debit / kredit) | Cerita yang paling masuk akal | Yang perlu dicek |
|---|---|---|
| Kas / Piutang Usaha | Pelanggan melunasi | Apakah namanya cocok dengan tagihan terbuka |
| Utang Usaha / Bank | Supplier dibayar lewat transfer | Bukti transfer dan nota yang dilunasi |
| Persediaan Bahan Baku / Modal | Pemilik menyetor bahan | Dasar nilai bahan dan persetujuan |
| Beban Gaji / Utang Gaji | Upah sudah jadi hak, belum dibayar | Daftar hadir atau hasil kerja |
| Prive / Kas | Pemilik mengambil uang | Tanda tangan pengambil |
| Persediaan Barang Jadi / Persediaan Bahan Baku | Bahan diubah menjadi produk | Catatan produksi dan takaran |
| Utang Pinjaman / Modal | Utang usaha dilunasi pemilik secara pribadi | Apakah pemilik minta diganti |

Baris keenam patut diperhatikan di usaha manufaktur. Saat bahan dilebur dan dicetak, tidak ada uang bergerak, tetapi bentuk aset berubah. Cara menghitung biaya produksi yang lengkap, termasuk upah dan biaya pabrik yang melekat pada produk, dipelajari di matkul akuntansi manajerial. Di PRE2 cukup pahami bahwa perpindahannya dijurnal.

Jurnal yang aneh, misalnya debit Penjualan dan kredit Kas tanpa keterangan, bisa berarti pengembalian uang ke pelanggan yang sah, tetapi juga bisa menutupi uang yang diambil. Jangan menuduh. Minta buktinya.

### Bulan kedua Studio Kanvas: latihan dengan produk berlangganan

Studio Kanvas mulai mencoba produk berlangganan dan konten media. Jurnal berikut ilustrasi terpisah, dan cocok kalau kamu juga mengelola usaha software. Kerjakan sendiri dulu.

1. Pelanggan membayar langganan setahun di muka Rp 2.400.000 pada tanggal 1 April.
2. Pada 30 April, satu bulan layanan sudah diberikan.
3. Studio memakai layanan model AI. Tagihan pemakaian April Rp 350.000 dibayar dengan kartu usaha yang akan ditagih bulan depan. Harga layanan semacam ini cepat berubah, cek yang terbaru.
4. Iklan di kanal media studio tayang di April senilai Rp 1.000.000, dan akan dibayar pengiklan bulan Mei.
5. Studio membayar kontributor konten Rp 400.000 tunai untuk artikel yang sudah terbit.

```
(1) Dr Kas                              2.400.000
        Cr Pendapatan Diterima di Muka             2.400.000

(2) Dr Pendapatan Diterima di Muka        200.000
        Cr Pendapatan Langganan                      200.000

(3) Dr Beban Layanan AI                   350.000
        Cr Utang Tagihan                             350.000

(4) Dr Piutang Usaha                    1.000.000
        Cr Pendapatan Iklan                        1.000.000

(5) Dr Beban Konten                       400.000
        Cr Kas                                       400.000
```

Jurnal nomor 2 adalah contoh penyesuaian, yang dibahas penuh di bab 4. Perhatikan logikanya: dari Rp 2.400.000, hanya seperduabelas, yaitu Rp 200.000, yang menjadi pendapatan April. Sisanya Rp 2.200.000 masih janji layanan.

Akun pendapatan sengaja dipisah antara jasa, langganan, dan iklan. Dengan begitu kamu bisa melihat dari mana uang usaha berasal, yang penting saat memutuskan sumber mana yang layak diperbesar. Kalau semuanya masuk satu akun "Pendapatan", pertanyaan itu tidak bisa dijawab tanpa membongkar ulang jurnal satu per satu.

### Sepuluh transaksi yang sering salah

| Kejadian | Debit | Kredit |
|---|---|---|
| Terima uang muka pelanggan | Kas | Pendapatan Diterima di Muka |
| Bayar uang muka ke supplier | Uang Muka Pembelian | Kas |
| Bayar uang jaminan sewa | Uang Jaminan | Kas |
| Terima pinjaman dari keluarga | Kas | Utang kepada Keluarga |
| Pemilik menalangi ongkos, akan diganti | Beban Pengiriman | Utang kepada Pemilik |
| Usaha mengganti talangan itu | Utang kepada Pemilik | Kas |
| Keluarga memakai lilin di rumah | Prive | Persediaan Barang Jadi |
| Barang rusak dibuang | Beban Kerugian Persediaan | Persediaan Barang Jadi |
| Bayar upah yang sudah dicatat sebagai utang | Utang Gaji | Kas |
| Tarik uang bank untuk kas kecil | Kas Kecil | Bank |

Jangan menghafal tabel ini. Tutup dua kolom kanan, turunkan sendiri dengan lima pertanyaan di 2.5, lalu cocokkan.

## 2.10 Memperbaiki Jurnal yang Salah

Kesalahan pasti terjadi. Cara memperbaikinya penting: **jangan menghapus atau menimpa** catatan yang sudah dibukukan. Di buku tulis, coret satu garis agar masih terbaca, beri paraf. Di sistem, buat jurnal koreksi. Jejak yang utuh membuat orang lain bisa mempercayai catatanmu. Kalau kamu biasa memakai version control, prinsipnya sama: tambahkan commit baru, jangan menulis ulang sejarah.

### Contoh

Pembayaran gaji Rp 900.000 (ilustrasi terpisah) keliru dijurnal sebagai:

```
Dr Beban Sewa             900.000
    Cr Kas                            900.000
```

Cara A, balik lalu catat ulang:

```
Dr Kas                    900.000
    Cr Beban Sewa                     900.000

Dr Beban Gaji             900.000
    Cr Kas                            900.000
```

Cara B, koreksi selisihnya saja:

```
Dr Beban Gaji             900.000
    Cr Beban Sewa                     900.000
```

Keduanya menghasilkan saldo yang benar. Cara B lebih ringkas, cara A lebih mudah diikuti pemula. Apa pun caranya, keterangan harus menyebut jurnal mana yang dikoreksi.

Jenis kesalahan lain yang berbahaya adalah yang tetap seimbang: angka salah di kedua sisi, akun salah tetapi kelompoknya mirip, jurnal tercatat dua kali, atau tidak tercatat sama sekali. Teknik menemukan kesalahan lewat neraca saldo dibahas di bab 3.

## 2.11 Membuat Pencatatan Berjalan Setiap Hari

Aturan debit kredit hanya berguna kalau transaksi benar-benar dicatat. Usaha kecil biasanya gagal di sini, bukan di teorinya.

### Rutinitas yang ringan

1. Setiap transaksi langsung dibuatkan bukti, sekecil apa pun.
2. Akhir hari, satu orang memasukkan semua bukti ke jurnal. Perkiraan waktunya beberapa menit sampai setengah jam, tergantung ramainya.
3. Akhir hari, kas tunai dihitung dan dicocokkan dengan saldo Kas Kecil di catatan.
4. Akhir minggu, orang kedua mengambil beberapa bukti secara acak dan memeriksa jurnalnya.

### Pembagian peran

Orang yang tidak paham debit kredit tetap bisa membantu. Minta mereka mengisi **lembar transaksi harian** dengan bahasa biasa: tanggal, apa yang terjadi, jumlah, tunai atau tempo, nomor bukti. Kemudian orang yang terlatih menerjemahkannya ke jurnal. Ini pembagian kerja yang realistis untuk tim tiga sampai empat orang.

| Tanggal | Kejadian | Jumlah (Rp) | Tunai, transfer, atau tempo | Nomor bukti | Pencatat |
|---|---|---|---|---|---|
| | | | | | |

### Soal software akuntansi

Banyak aplikasi akuntansi membuat jurnal otomatis dari formulir penjualan atau pembelian. Itu membantu, tetapi kamu tetap perlu paham jurnal di baliknya untuk memeriksa apakah pengaturannya benar. Salah memetakan satu jenis transaksi ke akun yang keliru akan mengulang kesalahan itu ratusan kali. Harga dan fitur aplikasi cepat berubah, cek yang terbaru sebelum memilih.

Saran urutan: jalankan spreadsheet sederhana selama satu atau dua bulan, pahami jenis transaksimu, baru pilih alat.

### Contoh lengkap: dari lembar harian ke jurnal

Berikut contoh bagaimana pembagian kerja tadi berjalan. Karyawan mengisi lembar dengan bahasa sehari-hari (ilustrasi terpisah).

| Tanggal | Kejadian | Jumlah (Rp) | Cara bayar | Nomor bukti |
|---|---|---|---|---|
| 5 | Terima sumbu dari supplier | 450.000 | Tempo | 021 |
| 5 | Jual lilin ke ibu pengajian, biaya barang 240.000 | 400.000 | Tunai | 022 |
| 6 | Bayar tukang angkut bahan masuk | 75.000 | Tunai | 023 |
| 6 | Toko langganan bayar tagihan lama | 1.300.000 | Transfer | 024 |
| 6 | Bapak ambil uang | 200.000 | Tunai | 025 |
| 7 | Bayar supplier sumbu nota lama | 600.000 | Transfer | 026 |

Pencatat yang terlatih menerjemahkannya seperti ini.

```
5 Mar  Dr Persediaan Bahan Baku     450.000
           Cr Utang Usaha                      450.000     bukti 021

5 Mar  Dr Kas Kecil                 400.000
           Cr Penjualan                        400.000     bukti 022
       Dr Harga Pokok Penjualan     240.000
           Cr Persediaan Barang Jadi           240.000     bukti 022

6 Mar  Dr Persediaan Bahan Baku      75.000
           Cr Kas Kecil                         75.000     bukti 023

6 Mar  Dr Bank                    1.300.000
           Cr Piutang Usaha                  1.300.000     bukti 024

6 Mar  Dr Prive Pak Hasan           200.000
           Cr Kas Kecil                        200.000     bukti 025

7 Mar  Dr Utang Usaha               600.000
           Cr Bank                             600.000     bukti 026
```

Perhatikan bukti 023. Ongkos angkut untuk **membawa masuk** bahan lazim ditambahkan ke biaya persediaan, karena tanpa ongkos itu bahan tidak sampai di tempat produksi. Ongkos **mengantar keluar** ke pelanggan adalah beban pengiriman. Keduanya sama-sama "ongkos angkut" di mulut karyawan, jadi lembar isian sebaiknya menanyakan arahnya.

Perhatikan juga hal yang tidak ada di lembar. Tidak ada biaya untuk sumbu di bukti 021, padahal nanti sumbu itu terpakai. Ia menjadi bagian biaya produk saat diproduksi, bukan saat diterima.

Pemeriksaan akhir hari untuk Kas Kecil, dengan saldo awal Rp 500.000:

```
500.000 + 400.000 - 75.000 - 200.000 = 625.000
```

Uang di laci harus Rp 625.000. Kalau yang ada Rp 605.000, selisih Rp 20.000 dicari hari itu juga, selagi ingatan masih segar.

### Urutan belajar yang menghemat waktu

Kalau jurnalmu sering salah, periksa di tahap mana salahnya.

| Gejala | Kemungkinan akar masalah | Latihan |
|---|---|---|
| Akun yang dipilih keliru | Belum paham isi tiap akun | Tulis definisi satu kalimat per akun |
| Kelompok akun keliru | Tertukar aset, beban, dan liabilitas | Ulangi pola bab 1 |
| Debit dan kredit terbalik | Saldo normal belum otomatis | Turunkan tabel dari persamaan tiap pagi |
| Jumlah tidak sama | Salah hitung atau baris terlewat | Jumlahkan setiap jurnal sebelum pindah |
| Kejadian terlewat | Alur bukti bocor | Cocokkan nomor bukti berurutan |

Sebagian besar kesalahan pemula ada di dua baris pertama. Aturan debit dan kredit hanya langkah terakhir dari analisis. Kalau analisisnya benar, jurnalnya hampir selalu benar.

### Latihan cepat lima menit

Sebelum lanjut, uji refleksmu. Untuk tiap kejadian berikut, sebutkan akun debit dan akun kredit dalam waktu sekitar satu menit per butir (ilustrasi terpisah). Jawabannya ada tepat di bawah daftar, jadi tutup dulu.

1. Membayar tagihan listrik bulan lalu yang sudah dicatat sebagai utang.
2. Menerima lilin retur dari pembeli tunai dan mengembalikan uangnya.
3. Membeli kardus secara tunai untuk disimpan sebagai stok kemasan.
4. Pemilik menambah modal lewat transfer ke rekening usaha.
5. Mengirim pesanan yang seluruhnya sudah dibayar di muka.

Jawaban. Nomor 1: debit Utang Tagihan, kredit Kas atau Bank. Bebannya sudah diakui bulan lalu, jadi tidak dicatat lagi. Nomor 2: debit Retur Penjualan, kredit Kas, lalu jika barangnya masih layak, debit Persediaan Barang Jadi dan kredit Harga Pokok Penjualan. Nomor 3: debit Persediaan Kemasan, kredit Kas. Nomor 4: debit Bank, kredit Modal. Nomor 5: debit Pendapatan Diterima di Muka, kredit Penjualan, disertai jurnal harga pokoknya.

Kalau ada yang meleset, lihat jenisnya. Salah di nomor 1 biasanya berarti beban tercatat dua kali. Salah di nomor 5 biasanya berarti uang muka belum dipahami sebagai janji. Keduanya kesalahan yang sangat umum, dan keduanya hilang setelah kamu selalu bertanya: apakah peristiwa ini sudah pernah dicatat sebagian?

Pertanyaan terakhir itu penting untuk semua transaksi yang terjadi bertahap. Sebelum menjurnal pembayaran, cek apakah tagihannya sudah dicatat. Sebelum menjurnal penyerahan barang, cek apakah ada uang muka. Sebelum menjurnal nota supplier, cek apakah barangnya sudah dijurnal saat diterima. Menulis nomor bukti lama di keterangan jurnal baru membuat hubungan itu mudah ditelusuri, baik oleh kamu maupun oleh orang yang menggantikanmu mencatat.

## 2.12 Studi Kasus

### Kasus 1: Buku yang selalu cocok (fiktif, angka ilustrasi)

Sebuah toko lilin fiktif dipegang satu orang kepercayaan yang mengurus kas sekaligus pencatatan. Setiap akhir bulan jurnalnya seimbang, sehingga pemilik merasa aman. Belakangan, beberapa pelanggan tempo mengaku sudah membayar, padahal di catatan piutang mereka masih terbuka. Sebagian pembayaran tunai ternyata tidak pernah dijurnal.

Jurnal yang tidak pernah dibuat tidak akan membuat debit dan kredit berbeda. Keseimbangan sama sekali tidak mendeteksi hal ini. Pemilik seharusnya punya pemeriksaan lain: nota penjualan bernomor urut, konfirmasi piutang langsung ke pelanggan, dan pemisahan tugas antara penerima uang dan pencatat.

Pertanyaan diskusi:

- Kontrol apa yang bisa dibuat kalau timnya hanya tiga orang?
- Bagaimana memperkenalkan kontrol tanpa membuat orang merasa dituduh?
- Jurnal apa yang muncul bila pembayaran pelanggan Rp 750.000 yang terlewat ternyata sudah masuk kas?

Jawaban pertanyaan ketiga kalau uangnya benar-benar ada di kas: debit Kas Rp 750.000, kredit Piutang Usaha Rp 750.000. Kalau uangnya hilang, jangan dicatat sebagai kas. Selesaikan dulu penelusurannya.

### Kasus 2: Semua masuk "pendapatan" (fiktif, angka ilustrasi)

Seorang pendiri studio kreatif fiktif menjurnal setiap uang masuk dengan kredit Pendapatan. Dalam satu bulan: proyek selesai Rp 20.000.000, uang muka proyek bulan depan Rp 15.000.000, pinjaman dari orang tua Rp 25.000.000, dan setoran pribadinya Rp 10.000.000. Catatannya menunjukkan pendapatan Rp 70.000.000.

Pendapatan yang benar hanya Rp 20.000.000. Uang muka harusnya di Pendapatan Diterima di Muka, pinjaman di Utang, dan setoran di Modal. Kas tetap benar, debit dan kredit tetap seimbang, tetapi laba lebih saji Rp 50.000.000. Keputusan merekrut orang berdasarkan angka itu bisa berakibat fatal.

Jurnal koreksinya:

```
Dr Pendapatan Jasa            50.000.000
    Cr Pendapatan Diterima di Muka      15.000.000
    Cr Utang Pinjaman                   25.000.000
    Cr Modal Pemilik                    10.000.000
```

Pertanyaan diskusi:

- Siapa pihak luar yang bisa tertipu oleh angka Rp 70.000.000, dan apa akibatnya?
- Aturan pencatatan apa yang akan kamu tulis di lembar petunjuk supaya tidak terulang?

## 2.13 Kesalahan Umum

**1. Menganggap debit berarti tambah.** Debit hanya sisi kiri. Di akun utang, debit mengurangi.

**2. Mengikuti istilah mutasi bank.** Catat dari sudut pandang usaha, bukan bank.

**3. Mengkredit pendapatan saat menerima uang muka.** Gunakan Pendapatan Diterima di Muka.

**4. Mendebit pendapatan atau mengkredit kas terbalik.** Cek saldo normalnya sebelum menulis.

**5. Menjurnal pelunasan piutang sebagai pendapatan.** Pendapatan tercatat dua kali.

**6. Memasukkan prive ke beban.** Laba jadi kurang saji.

**7. Lupa jurnal harga pokok.** Stok di catatan melebihi stok fisik.

**8. Menghapus catatan lama.** Pakai jurnal koreksi.

**9. Menulis keterangan seadanya.** Enam bulan lagi tidak ada yang ingat.

**10. Merasa aman karena debit sama dengan kredit.** Itu hanya pemeriksaan mekanis.

Satu pesan penutup sebelum rangkuman. Jangan mengejar kecepatan pada minggu pertama. Jurnal yang dibuat pelan dengan analisis yang benar lebih berharga daripada seratus jurnal cepat yang harus dikoreksi. Ketika kamu nanti mengajarkan cara ini kepada karyawan, berikan contoh dari kejadian usahamu sendiri, karena orang jauh lebih mudah memahami "parafin datang belum dibayar" daripada definisi liabilitas. Biarkan mereka bertanya, dan catat pertanyaan yang berulang. Pertanyaan itu menunjukkan bagian mana dari daftar akun atau lembar isian yang perlu diperjelas. Perbaikan kecil pada petunjuk tertulis biasanya menghemat banyak jurnal koreksi di bulan berikutnya.

## Rangkuman

- Setiap akun punya sisi debit (kiri) dan kredit (kanan). Debit dan kredit tidak bermakna tambah atau kurang.
- Aset, beban, dan prive bertambah di debit. Liabilitas, modal, dan pendapatan bertambah di kredit.
- Semua aturan itu turun dari persamaan Aset = Liabilitas + Ekuitas.
- Jurnal umum mencatat transaksi secara kronologis: akun debit, akun kredit, keterangan, dan bukti. Total debit harus sama dengan total kredit.
- Jurnal majemuk punya lebih dari dua baris. Penjualan barang biasanya butuh jurnal pendapatan dan jurnal harga pokok.
- Kesalahan diperbaiki dengan jurnal koreksi, bukan dengan menghapus.
- Keseimbangan tidak mendeteksi transaksi yang hilang atau salah akun. Bukti dan pemisahan tugas tetap diperlukan.

## Glosarium

| Istilah | Arti |
|---|---|
| Account | Akun, wadah perubahan satu pos |
| Chart of accounts | Daftar akun |
| Compound entry | Jurnal majemuk, lebih dari dua baris |
| Contra account | Akun pengurang akun lain |
| Credit (Cr) | Sisi kanan akun |
| Debit (Dr) | Sisi kiri akun |
| Double-entry bookkeeping | Pembukuan berpasangan |
| General journal | Jurnal umum |
| Journal | Catatan kronologis transaksi |
| Normal balance | Sisi tempat akun bertambah |
| Perpetual system | Stok diperbarui setiap transaksi |
| Periodic system | Stok dan harga pokok dihitung di akhir periode |
| T-account | Akun berbentuk T untuk berpikir |

## Soal Latihan

Kerjakan tanpa membuka kunci di bab-02-kunci.md. Semua angka adalah angka ilustrasi terpisah.

### Bagian A: Konsep

1. Apa arti debit? Mengapa debit tidak sama dengan "tambah"?
2. Mengapa beban bersaldo normal debit padahal beban mengurangi ekuitas?
3. Apa saldo normal Prive, Pendapatan Diterima di Muka, dan Retur Penjualan?
4. Mengapa uang masuk ditandai kredit di mutasi bank tetapi debit di bukumu?
5. Sebutkan dua kesalahan yang tidak terdeteksi walaupun debit sama dengan kredit.
6. Mengapa jurnal yang salah tidak boleh dihapus?

### Bagian B: Jurnal

**B1.** Jurnal transaksi usaha jasa fiktif berikut:

1. Pemilik menyetor Rp 30.000.000.
2. Membeli laptop Rp 12.000.000, dibayar Rp 5.000.000 tunai dan sisanya tempo.
3. Menyelesaikan jasa dan menerima tunai Rp 6.500.000.
4. Menyelesaikan jasa dengan tagihan Rp 9.000.000.
5. Membayar gaji Rp 4.000.000.
6. Menerima pelunasan tagihan Rp 6.000.000.
7. Menerima uang muka Rp 3.000.000.
8. Membayar utang laptop Rp 7.000.000.
9. Pemilik mengambil Rp 2.000.000.
10. Menerima tagihan listrik Rp 450.000, belum dibayar.

**B2.** Jurnal transaksi pabrik lilin fiktif berikut dengan sistem perpetual:

1. Membeli sumbu tempo Rp 800.000.
2. Menjual tunai lilin Rp 1.750.000, biaya Rp 1.000.000.
3. Menjual tempo Rp 4.000.000, biaya Rp 2.400.000.
4. Menerima retur dari penjualan tempo: harga jual Rp 400.000, biaya Rp 240.000, barang masih bagus.
5. Menyetor kas Rp 1.500.000 ke bank.
6. Membayar cicilan dari bank: pokok Rp 1.000.000, bunga Rp 150.000.

**B3.** Kas sebuah usaha berisi saldo awal Rp 5.000.000. Hitung saldo akhir kas setelah jurnal B1 nomor 1 sampai 9 diterapkan pada kas tersebut, dengan akun T.

**B4.** Temukan kesalahan dan buat jurnal koreksinya:

1. Pelunasan piutang Rp 2.000.000 dijurnal debit Kas, kredit Pendapatan Jasa.
2. Pembelian timbangan tunai Rp 650.000 dijurnal debit Beban Perlengkapan, kredit Kas. Usaha menganggap timbangan sebagai peralatan.
3. Pembayaran sewa Rp 1.000.000 dijurnal Rp 100.000 di kedua sisi.

**B5.** Jurnal majemuk: sebuah usaha menyelesaikan pesanan senilai Rp 8.000.000. Uang muka Rp 3.000.000 sudah diterima, pelanggan membayar Rp 2.000.000 saat serah terima, sisanya tempo. Biaya barang Rp 4.600.000.

**B6.** Untuk tiap jurnal, tulis satu cerita yang masuk akal dan satu bukti yang akan kamu minta: (a) debit Utang Usaha, kredit Modal; (b) debit Pendapatan Diterima di Muka, kredit Pendapatan Jasa; (c) debit Prive, kredit Persediaan Barang Jadi; (d) debit Uang Jaminan, kredit Bank.

### Bagian C: Kasus

**C1. "Catatan Bu Wati."** Bu Wati (fiktif) menulis di buku: "Terima 5 juta dari Toko Maju, 3 juta untuk barang yang sudah dikirim minggu lalu dan 2 juta untuk pesanan bulan depan. Ambil 700 ribu untuk sekolah anak. Beli parafin 1,2 juta, belum bayar." Penjualan untuk barang minggu lalu sudah dijurnal saat pengiriman. Buat jurnalnya, lalu jelaskan dua hal yang perlu kamu tanyakan sebelum yakin catatannya lengkap.

**C2. "Delegasi pertama."** Kamu akan menyerahkan pencatatan harian kepada karyawan yang belum pernah belajar akuntansi. Rancang: (a) lembar isian yang mereka pakai, (b) tiga aturan tertulis, (c) pemeriksaan yang akan kamu lakukan tiap minggu, dan (d) transaksi mana yang harus selalu meminta persetujuanmu.

## Tugas Lapangan: Buku Jurnal Pertama

Ini awal dari proyek PRE2: mencatat transaksi satu bulan pabrik lilin dari jurnal sampai neraca saldo. Bagian bab ini hanya jurnalnya. Kalau belum bisa memakai data asli, buat simulasi berlabel angka ilustrasi.

> Minta izin dan jelaskan tujuannya kepada ayahmu sebelum mengumpulkan data. Simpan dengan aman.

1. Susun daftar akun maksimal 25 akun, dengan penjelasan satu kalimat per akun.
2. Catat transaksi selama 7 hari berturut-turut dengan lembar transaksi harian.
3. Terjemahkan menjadi jurnal umum dengan nomor bukti.
4. Jumlahkan total debit dan kredit, dan cocokkan kas dengan uang fisik setiap hari.
5. Tulis daftar transaksi yang kamu ragu cara mencatatnya, lalu diskusikan dengan Claude sebagai dosen.
6. Setelah seminggu berjalan, perbaiki daftar akun, lalu lanjutkan sampai satu bulan penuh untuk dipakai di bab 3.

## Bacaan Lanjutan

- Jerry J. Weygandt, Paul D. Kimmel, dan Donald E. Kieso, *Accounting Principles*. Bagian tentang proses pencatatan.
- Mike Piper, *Accounting Made Simple*. Penjelasan debit dan kredit yang ringkas.
- Ikatan Akuntan Indonesia, *SAK EMKM*. Cek versi dan aturan terbaru.

Di bab 3 kamu akan memindahkan jurnal ke buku besar, menyusun neraca saldo, dan memburu selisih.
