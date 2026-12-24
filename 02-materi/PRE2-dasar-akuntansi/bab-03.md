# Bab 3. Buku Besar dan Neraca Saldo

> PRE2 Dasar Akuntansi. Bab ini melanjutkan jurnal dari Bab 2. Siapkan kertas bergaris atau spreadsheet kosong, karena kamu akan memindahkan angka satu per satu dengan tanganmu sendiri.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan fungsi buku besar dan bedanya dengan jurnal.
2. Menyusun daftar akun sederhana yang rapi dan bisa berkembang.
3. Memindahkan (posting) jurnal ke buku besar tanpa ada yang tertinggal atau terhitung dua kali.
4. Menghitung saldo setiap akun dan mengenali saldo yang tidak wajar.
5. Menyusun neraca saldo dan memeriksa keseimbangannya.
6. Mencari penyebab neraca saldo yang tidak seimbang secara sistematis, bukan dengan menebak.
7. Membedakan kesalahan yang tertangkap neraca saldo dari yang lolos, lalu memperbaikinya dengan jurnal koreksi.

## Cara Belajar Bab Ini

Alokasikan sekitar satu minggu, 8 sampai 10 jam. Saran urutannya: baca 3.1 sampai 3.3, lalu sebelum membaca 3.4 gambar sendiri akun-akun T kosong dan posting transaksi Studio Kanvas dari daftar jurnal. Setelah selesai, baru cocokkan. Kalau saldomu berbeda, jangan hapus semuanya. Cari selisihnya dengan teknik di 3.7, karena latihan mencari kesalahan itu bagian dari materi, bukan gangguan.

Kalau kamu lulusan Sistem Informasi, kamu akan cepat melihat bahwa buku besar pada dasarnya adalah data jurnal yang dikelompokkan menurut akun. Itu benar, dan software akuntansi melakukannya otomatis. Tetap kerjakan manual sekali. Orang yang pernah melakukannya dengan tangan tahu di mana angka bisa salah, dan tidak akan percaya begitu saja pada laporan hanya karena keluar dari komputer.

## 3.1 Dari Jurnal ke Buku Besar

Di Bab 2 kamu mencatat transaksi dalam **jurnal** (journal). Jurnal disusun menurut urutan waktu: tanggal 1, lalu tanggal 3, lalu tanggal 5, dan seterusnya. Bentuk ini bagus untuk menjawab pertanyaan "apa yang terjadi pada tanggal sekian". Tiap kejadian tercatat utuh, lengkap dengan sisi debit dan kreditnya.

Sekarang coba jawab pertanyaan ini dari jurnal saja: "Berapa uang kas usaha per 31 Maret?" Kamu harus menyisir seluruh halaman, menandai setiap baris yang menyebut Kas, lalu menjumlahkannya. Kalau transaksinya tiga belas, masih bisa. Kalau seribu tiga ratus, hampir mustahil dilakukan tanpa salah.

**Buku besar** (general ledger) menjawab masalah itu. Buku besar mengumpulkan semua perubahan menurut **akun**. Ada satu halaman untuk Kas, satu untuk Piutang usaha, satu untuk Utang usaha, dan seterusnya. Setiap kali jurnal menyebut sebuah akun, angkanya disalin ke halaman akun tersebut. Proses menyalin itu disebut **posting**.

| Aspek | Jurnal | Buku besar |
|---|---|---|
| Disusun menurut | Waktu kejadian | Akun |
| Pertanyaan yang dijawab | Apa yang terjadi? | Berapa saldo pos ini dan dari mana asalnya? |
| Satu transaksi muncul | Sekali, utuh | Terpecah ke dua akun atau lebih |
| Dipakai untuk | Bukti urutan dan penelusuran | Dasar neraca saldo dan laporan |

Kalau dibayangkan sebagai sistem informasi, jurnal mirip log kejadian yang hanya ditambah, sedangkan buku besar mirip tampilan yang dikelompokkan dari log itu. Keduanya harus selalu konsisten. Kalau buku besar menunjukkan angka yang tidak bisa dilacak ke jurnal, ada yang salah.

### Mengapa dua catatan, bukan satu

Pertanyaan wajar: kalau buku besar bisa dibuat dari jurnal, mengapa tidak langsung menulis ke buku besar? Alasannya ada tiga.

Pertama, **keutuhan cerita**. Di buku besar, sisi debit dan sisi kredit sebuah transaksi terpisah di halaman yang berbeda. Tanpa jurnal, sulit tahu bahwa pengurangan kas pada tanggal 10 adalah pembayaran utang, bukan pengambilan pemilik.

Kedua, **pengecekan**. Jurnal diperiksa seimbang per transaksi, sedangkan buku besar diperiksa seimbang secara keseluruhan. Dua lapis pengecekan menangkap lebih banyak kesalahan.

Ketiga, **jejak audit** (audit trail). Siapa pun yang memeriksa harus bisa berjalan dari angka di laporan, ke saldo akun, ke jurnal, sampai ke nota asli. Jejak itu yang membuat angka bisa dipercaya, bukan sekadar diyakini.

## 3.2 Daftar Akun: Rak Penyimpanannya

Sebelum posting, kamu perlu tahu rak apa saja yang tersedia. **Daftar akun** (chart of accounts) adalah daftar semua akun usaha, lengkap dengan kode. Pola kode yang umum:

- 1 untuk aset
- 2 untuk liabilitas
- 3 untuk ekuitas
- 4 untuk pendapatan
- 5 untuk beban

### Studio Kanvas: usaha yang akan kita ikuti

> Studio Kanvas adalah **usaha fiktif** jasa desain dan pembuatan website. Semua angka di bab ini **angka ilustrasi**, terpisah dari data bisnis mana pun, termasuk bisnismu sendiri.

Kita memakai usaha jasa karena tidak punya persediaan barang. Itu membuat kamu bisa berkonsentrasi pada mekanisme posting. Setelah mahir, menambahkan akun persediaan untuk usaha produksi seperti pabrik lilin tidak mengubah caranya, hanya menambah raknya.

| Kode | Nama akun | Kelompok | Saldo normal |
|---|---|---|---|
| 101 | Kas | Aset | Debit |
| 102 | Piutang usaha | Aset | Debit |
| 103 | Perlengkapan | Aset | Debit |
| 104 | Sewa dibayar di muka | Aset | Debit |
| 121 | Peralatan | Aset | Debit |
| 122 | Akumulasi penyusutan peralatan | Pengurang aset | Kredit |
| 201 | Utang usaha | Liabilitas | Kredit |
| 202 | Pendapatan diterima di muka | Liabilitas | Kredit |
| 210 | Utang bank | Liabilitas | Kredit |
| 301 | Modal pemilik | Ekuitas | Kredit |
| 302 | Prive | Pengurang ekuitas | Debit |
| 401 | Pendapatan jasa | Pendapatan | Kredit |
| 501 | Beban gaji | Beban | Debit |
| 502 | Beban internet dan server | Beban | Debit |

Beberapa nama mungkin baru. **Perlengkapan** (supplies) adalah barang habis pakai seperti kertas, tinta, atau kabel. **Peralatan** (equipment) adalah barang yang dipakai lama, seperti laptop dan meja. **Akumulasi penyusutan** adalah jumlah harga peralatan yang sudah dibebankan pada periode sebelumnya. Cara menghitungnya dibahas di Bab 4. **Pendapatan diterima di muka** (unearned revenue) adalah uang pelanggan untuk pekerjaan yang belum dikerjakan, sehingga statusnya masih kewajiban.

### Prinsip menyusun daftar akun

1. **Cukup rinci untuk mengambil keputusan, tidak lebih.** Kalau kamu ingin tahu biaya server terpisah dari biaya kantor, buat akunnya. Kalau tidak akan pernah kamu lihat, gabungkan.
2. **Sisakan jarak antar kode.** Lompatan seperti 201, 202, 210 memberi ruang untuk akun baru tanpa menomori ulang.
3. **Satu akun satu arti.** Akun "lain-lain" yang menampung segala hal akan segera menjadi tempat persembunyian angka yang tidak jelas.
4. **Jangan mengganti arti akun di tengah jalan.** Perbandingan antarbulan menjadi tidak bermakna.
5. **Tulis definisi singkat** untuk akun yang sering membingungkan. Misalnya: "Perlengkapan: barang habis pakai. Laptop dan monitor masuk Peralatan."

Definisi tertulis penting saat pencatatan kamu delegasikan. Tanpa definisi, dua orang akan mencatat hal yang sama ke akun berbeda, lalu kamu membaca laporan yang naik turun tanpa sebab nyata.

## 3.3 Bentuk Buku Besar

### Akun T

Bentuk belajar yang paling sederhana adalah **akun T** (T-account), dinamai dari bentuk garisnya. Sisi kiri selalu debit, sisi kanan selalu kredit, apa pun jenis akunnya.

```
              Kas (101)
   Debit                 Kredit
   --------------------------------
   saldo awal            pengeluaran
   penerimaan
```

Ingat dari Bab 2: debit tidak berarti "tambah" dan kredit tidak berarti "kurang". Artinya bergantung pada jenis akun. Aset, beban, dan prive bertambah di debit. Liabilitas, modal, dan pendapatan bertambah di kredit.

### Bentuk kolom saldo

Di buku besar sungguhan atau di software, yang lazim adalah bentuk dengan kolom saldo berjalan:

| Tanggal | Keterangan | Ref | Debit | Kredit | Saldo |
|---|---|---|---|---|---|
| 1 Mar | Saldo awal | | | | 50.000.000 |
| 1 Mar | Bayar sewa 6 bulan | J1 | | 18.000.000 | 32.000.000 |

Kolom **Ref** (reference) menunjukkan asal angka. "J1" berarti halaman 1 jurnal. Di jurnal, pada baris yang sama, ditulis kode akun tujuan (101). Penandaan silang dua arah ini disebut **posting reference**. Manfaatnya sederhana tetapi besar: kamu bisa melacak bolak-balik, dan kamu tahu baris jurnal mana yang belum diposting, yaitu baris yang belum punya kode akun di kolom Ref.

### Empat langkah posting

1. Cari akun yang disebut di baris jurnal.
2. Salin tanggal dan keterangan singkat ke akun tersebut.
3. Salin angkanya ke sisi yang sama: debit ke debit, kredit ke kredit.
4. Tulis referensi di kedua tempat, lalu hitung saldo baru.

Langkah 4 sering dilewati, padahal justru itu yang menjaga kamu dari posting ganda. Biasakan menulis referensi **setelah** angkanya tersalin, bukan sebelum. Kalau ditulis dulu lalu kamu terganggu, baris itu akan terlihat sudah diposting padahal belum.

## 3.4 Contoh Lengkap: Studio Kanvas, Maret 2027

### Saldo awal 1 Maret (angka ilustrasi)

| Akun | Debit (Rp) | Kredit (Rp) |
|---|---|---|
| Kas | 50.000.000 | |
| Piutang usaha | 12.000.000 | |
| Perlengkapan | 3.000.000 | |
| Peralatan | 36.000.000 | |
| Akumulasi penyusutan peralatan | | 6.000.000 |
| Utang usaha | | 6.000.000 |
| Modal pemilik | | 89.000.000 |
| **Total** | **101.000.000** | **101.000.000** |

Akun pendapatan, beban, dan prive belum punya saldo, karena periode baru dimulai. Alasan mereka selalu mulai dari nol akan jelas di Bab 4, saat kita membahas penutupan.

### Jurnal bulan Maret (angka ilustrasi)

| No | Tanggal | Akun didebit | Akun dikredit | Jumlah (Rp) | Keterangan |
|---|---|---|---|---|---|
| 1 | 1 Mar | Sewa dibayar di muka | Kas | 18.000.000 | Sewa ruang Maret sampai Agustus |
| 2 | 3 Mar | Perlengkapan | Utang usaha | 1.500.000 | Beli perlengkapan tempo |
| 3 | 5 Mar | Kas | Piutang usaha | 12.000.000 | Pelunasan piutang lama |
| 4 | 8 Mar | Kas | Pendapatan diterima di muka | 20.000.000 | Uang muka proyek website |
| 5 | 10 Mar | Utang usaha | Kas | 6.000.000 | Bayar utang lama |
| 6 | 12 Mar | Piutang usaha | Pendapatan jasa | 27.000.000 | Faktur jasa desain |
| 7 | 15 Mar | Beban gaji | Kas | 7.000.000 | Gaji paruh pertama |
| 8 | 18 Mar | Kas | Utang bank | 24.000.000 | Pencairan pinjaman |
| 9 | 20 Mar | Peralatan | Kas | 18.000.000 | Beli laptop |
| 10 | 22 Mar | Kas | Pendapatan jasa | 8.500.000 | Jasa pemeliharaan tunai |
| 11 | 25 Mar | Beban internet dan server | Kas | 2.250.000 | Tagihan Maret |
| 12 | 28 Mar | Kas | Piutang usaha | 15.000.000 | Pelunasan sebagian faktur 12 Mar |
| 13 | 29 Mar | Prive | Kas | 5.000.000 | Pengambilan pemilik |

Sebelum lanjut, berhenti di sini. Gambar empat belas akun T, isi saldo awal, lalu posting ketiga belas jurnal itu. Perkiraan waktunya 20 sampai 30 menit.

### Buku besar Kas

Kas paling sering bergerak, jadi kita tampilkan dalam bentuk kolom saldo.

| Tanggal | Keterangan | Ref | Debit | Kredit | Saldo |
|---|---|---|---|---|---|
| 1 Mar | Saldo awal | | | | 50.000.000 |
| 1 Mar | Sewa 6 bulan | J1 | | 18.000.000 | 32.000.000 |
| 5 Mar | Pelunasan piutang | J3 | 12.000.000 | | 44.000.000 |
| 8 Mar | Uang muka proyek | J4 | 20.000.000 | | 64.000.000 |
| 10 Mar | Bayar utang | J5 | | 6.000.000 | 58.000.000 |
| 15 Mar | Gaji | J7 | | 7.000.000 | 51.000.000 |
| 18 Mar | Pinjaman bank | J8 | 24.000.000 | | 75.000.000 |
| 20 Mar | Beli laptop | J9 | | 18.000.000 | 57.000.000 |
| 22 Mar | Jasa tunai | J10 | 8.500.000 | | 65.500.000 |
| 25 Mar | Internet dan server | J11 | | 2.250.000 | 63.250.000 |
| 28 Mar | Pelunasan faktur | J12 | 15.000.000 | | 78.250.000 |
| 29 Mar | Prive | J13 | | 5.000.000 | 73.250.000 |

Saldo Kas per 31 Maret Rp 73.250.000. Cek dengan cara lain: saldo awal ditambah seluruh penerimaan dikurangi seluruh pengeluaran.

```
Penerimaan  = 12.000.000 + 20.000.000 + 24.000.000 + 8.500.000 + 15.000.000 = 79.500.000
Pengeluaran = 18.000.000 + 6.000.000 + 7.000.000 + 18.000.000 + 2.250.000 + 5.000.000 = 56.250.000
Saldo akhir = 50.000.000 + 79.500.000 - 56.250.000 = 73.250.000
```

Dua cara memberi hasil sama. Kebiasaan menghitung ulang lewat jalur berbeda ini sederhana dan sangat berguna.

### Akun lainnya

Piutang usaha:

```
                 Piutang usaha (102)
   Debit                          Kredit
   Saldo awal   12.000.000        J3    12.000.000
   J6           27.000.000        J12   15.000.000
   -------------------------------------------------
   Saldo        12.000.000
```

Total debit 39.000.000, total kredit 27.000.000, saldo debit 12.000.000. Angka ini kebetulan sama dengan saldo awal, tetapi isinya sudah berbeda. Piutang lama sudah lunas, dan yang tersisa adalah bagian faktur 12 Maret yang belum dibayar. Saldo yang sama tidak berarti tidak ada apa-apa.

Perlengkapan dan Peralatan:

```
          Perlengkapan (103)                       Peralatan (121)
   Debit              Kredit              Debit              Kredit
   Saldo  3.000.000                       Saldo 36.000.000
   J2     1.500.000                       J9    18.000.000
   ---------------------------            ----------------------------
   Saldo  4.500.000                       Saldo 54.000.000
```

Sewa dibayar di muka dan Akumulasi penyusutan:

```
     Sewa dibayar di muka (104)          Akumulasi penyusutan (122)
   Debit              Kredit              Debit              Kredit
   J1    18.000.000                                          Saldo  6.000.000
   ---------------------------            ----------------------------
   Saldo 18.000.000                                          Saldo  6.000.000
```

Utang usaha, Pendapatan diterima di muka, dan Utang bank:

```
           Utang usaha (201)                  Pendapatan diterima di muka (202)
   Debit              Kredit              Debit              Kredit
   J5     6.000.000   Saldo 6.000.000                        J4    20.000.000
                      J2    1.500.000     ----------------------------
   ---------------------------                               Saldo 20.000.000
                      Saldo 1.500.000

           Utang bank (210)
   Debit              Kredit
                      J8    24.000.000
   ---------------------------
                      Saldo 24.000.000
```

Modal, Prive, Pendapatan, dan Beban:

```
          Modal pemilik (301)                       Prive (302)
   Debit              Kredit              Debit              Kredit
                      Saldo 89.000.000    J13    5.000.000

          Pendapatan jasa (401)                  Beban gaji (501)
   Debit              Kredit              Debit              Kredit
                      J6    27.000.000    J7     7.000.000
                      J10    8.500.000
   ---------------------------
                      Saldo 35.500.000

       Beban internet dan server (502)
   Debit              Kredit
   J11    2.250.000
```

Perhatikan sesuatu yang penting: Modal pemilik **tidak berubah** selama Maret, padahal usaha memperoleh pendapatan dan pemilik mengambil uang. Ini disengaja. Selama periode berjalan, perubahan ekuitas ditampung di akun pendapatan, beban, dan prive supaya kamu bisa melihat rinciannya. Baru di akhir periode semuanya dipindahkan ke Modal.

## 3.5 Saldo dan Saldo Normal

**Saldo** (balance) akun adalah selisih antara total debit dan total kredit. **Saldo normal** (normal balance) adalah sisi tempat akun itu biasanya bersaldo, yaitu sisi yang menambahnya.

```
Akun bersaldo normal debit : Aset, Prive, Beban
Akun bersaldo normal kredit: Liabilitas, Modal, Pendapatan, Akumulasi penyusutan
```

Akumulasi penyusutan adalah aset terbalik, disebut **akun kontra** (contra account): ia menempel pada aset tetapi bersaldo kredit, karena tugasnya mengurangi nilai Peralatan. Prive adalah kontra untuk ekuitas.

### Saldo tidak wajar sebagai alarm

Kalau sebuah akun bersaldo di sisi yang berlawanan dengan saldo normalnya, berhenti dan periksa. Belum tentu salah, tetapi selalu perlu penjelasan.

| Gejala | Kemungkinan penyebab |
|---|---|
| Kas bersaldo kredit | Ada penerimaan belum dicatat, atau pengeluaran dicatat dua kali. Uang fisik tidak bisa negatif. Rekening bank bisa negatif hanya kalau ada fasilitas cerukan |
| Piutang bersaldo kredit | Pelanggan membayar lebih, atau uang muka salah dicatat sebagai pelunasan |
| Utang usaha bersaldo debit | Pembayaran dicatat ganda, atau pembelian belum dijurnal |
| Pendapatan bersaldo debit | Jurnal terbalik, atau retur yang lebih besar dari penjualan periode itu |
| Beban bersaldo kredit | Jurnal terbalik, atau pengembalian dana dicatat ke periode yang salah |

Kebiasaan menyisir saldo tidak wajar memakan waktu lima menit dan menangkap banyak kesalahan sebelum sampai ke laporan.

### Buku pembantu: rincian di balik satu angka

Saldo Piutang usaha Rp 12.000.000 tidak memberi tahu siapa yang berutang. Untuk itu dipakai **buku pembantu** (subsidiary ledger), yaitu rincian per pelanggan atau per supplier. Akun di buku besar yang dirinci disebut **akun kontrol** (control account).

| Pelanggan (fiktif) | Faktur | Jumlah | Dibayar | Sisa |
|---|---|---|---|---|
| Kedai Sinar | 12 Mar, desain menu dan situs | 18.000.000 | 6.000.000 | 12.000.000 |
| CV Tirta | 12 Mar, desain katalog | 9.000.000 | 9.000.000 | 0 |
| **Total** | | **27.000.000** | **15.000.000** | **12.000.000** |

Aturannya tegas: jumlah seluruh sisa di buku pembantu **harus sama** dengan saldo akun kontrol. Kalau berbeda, salah satunya salah. Di usaha kecil, buku pembantu piutang sering lebih berguna sehari-hari daripada buku besar, karena dari situ kamu tahu siapa yang perlu ditagih minggu ini.

## 3.6 Neraca Saldo

**Neraca saldo** (trial balance) adalah daftar semua akun beserta saldonya pada satu tanggal, dalam dua kolom. Cara menyusunnya:

1. Tulis judul tiga baris: nama usaha, "Neraca Saldo", dan tanggal.
2. Daftar akun menurut kode.
3. Tulis saldo di kolom debit atau kredit sesuai sisinya.
4. Jumlahkan kedua kolom.

**Studio Kanvas, Neraca Saldo, 31 Maret 2027** (angka ilustrasi, sebelum penyesuaian)

| Kode | Akun | Debit (Rp) | Kredit (Rp) |
|---|---|---|---|
| 101 | Kas | 73.250.000 | |
| 102 | Piutang usaha | 12.000.000 | |
| 103 | Perlengkapan | 4.500.000 | |
| 104 | Sewa dibayar di muka | 18.000.000 | |
| 121 | Peralatan | 54.000.000 | |
| 122 | Akumulasi penyusutan peralatan | | 6.000.000 |
| 201 | Utang usaha | | 1.500.000 |
| 202 | Pendapatan diterima di muka | | 20.000.000 |
| 210 | Utang bank | | 24.000.000 |
| 301 | Modal pemilik | | 89.000.000 |
| 302 | Prive | 5.000.000 | |
| 401 | Pendapatan jasa | | 35.500.000 |
| 501 | Beban gaji | 7.000.000 | |
| 502 | Beban internet dan server | 2.250.000 | |
| | **Total** | **176.000.000** | **176.000.000** |

Seimbang. Perhatikan bahwa totalnya Rp 176.000.000 tidak punya arti bisnis. Ia bukan aset, bukan omzet, bukan laba. Ia hanya bukti bahwa sisi debit sama dengan sisi kredit.

### Angka ini belum final

Kalau kamu menghitung laba dari neraca saldo ini, hasilnya Rp 35.500.000 dikurangi Rp 9.250.000, yaitu Rp 26.250.000. **Jangan percaya angka itu.** Sewa bulan Maret belum menjadi beban. Gaji paruh kedua belum dicatat. Sebagian uang muka proyek mungkin sudah menjadi pendapatan karena pekerjaannya berjalan. Peralatan belum disusutkan bulan ini. Semua itu diurus lewat penyesuaian di Bab 4.

Neraca saldo di tahap ini adalah titik periksa, seperti uji coba sebelum rilis. Lulus uji ini tidak berarti produknya sudah jadi.

## 3.7 Ketika Tidak Seimbang: Cara Mencari Kesalahan

Cepat atau lambat neraca saldomu tidak seimbang. Jangan memaksakan dengan menambah akun "selisih". Angka tambalan itu menyembunyikan satu kesalahan, atau lebih buruk lagi, beberapa kesalahan yang saling menutupi sebagian.

### Urutan pencarian

Kerjakan dari yang paling murah ke yang paling mahal.

1. **Jumlahkan ulang** kedua kolom, dari bawah ke atas. Urutan berbeda membantu mata tidak mengulang kekeliruan yang sama.
2. **Hitung selisihnya.** Angka selisih adalah petunjuk.
3. **Cocokkan daftar akun.** Ada akun yang tidak masuk neraca saldo?
4. **Bandingkan saldo** di neraca saldo dengan saldo di buku besar, satu per satu.
5. **Hitung ulang saldo** setiap akun di buku besar.
6. **Telusuri posting**, jurnal demi jurnal, beri tanda centang pada setiap angka yang cocok.
7. **Periksa jurnal** itu sendiri: apakah setiap entri seimbang?

### Membaca angka selisih

**Selisih sama dengan salah satu angka transaksi.** Kemungkinan satu sisi jurnal lupa diposting, atau diposting dua kali. Cari angka itu di jurnal. Contoh: debit lebih kecil Rp 2.250.000, dan ada transaksi Rp 2.250.000. Periksa apakah Beban internet sudah menerima debitnya.

**Selisih bisa dibagi dua, dan hasilnya adalah salah satu saldo.** Kemungkinan ada saldo ditaruh di kolom yang salah. Contoh: Utang usaha Rp 1.500.000 ditulis di kolom debit. Debit kelebihan 1.500.000 dan kredit kekurangan 1.500.000, sehingga selisih totalnya Rp 3.000.000. Bagi dua: Rp 1.500.000, langsung menunjuk ke Utang usaha.

```
Selisih / 2 = angka yang salah sisi
```

**Selisih habis dibagi 9.** Kemungkinan ada angka yang digitnya tertukar (**transposition error**), misalnya 54.000.000 ditulis 45.000.000, atau angka yang nolnya kurang atau lebih (**slide error**), misalnya 1.500.000 ditulis 150.000.

```
Transposisi : 54.000.000 - 45.000.000 = 9.000.000  -> 9.000.000 / 9 = 1.000.000
Slide       :  1.500.000 -    150.000 = 1.350.000  -> 1.350.000 / 9 =   150.000
```

Untuk slide satu nol, hasil bagi 9 adalah angka yang keliru itu sendiri. Di contoh di atas, 150.000 adalah angka salah yang tertulis, jadi cari angka itu di daftarmu. Aturan bagi 9 hanya petunjuk. Selisih yang habis dibagi 9 bisa juga berasal dari sebab lain.

**Selisih bulat besar** seperti Rp 1.000.000 atau Rp 100.000 sering berasal dari salah penjumlahan.

### Contoh penelusuran

Misalkan pembukuan Studio Kanvas menghasilkan total debit Rp 176.000.000 dan total kredit Rp 184.100.000. Selisihnya Rp 8.100.000.

Uji pertama: apakah ada transaksi Rp 8.100.000? Tidak ada. Uji kedua: setengahnya Rp 4.050.000, tidak ada saldo sebesar itu. Uji ketiga: apakah habis dibagi 9? 8.100.000 dibagi 9 sama dengan 900.000, habis. Curiga digit tertukar atau nol. Periksa akun kredit: ketemu Modal ditulis 98.000.000 padahal di buku besar 89.000.000. Selisih 9.000.000, bukan 8.100.000. Jadi ada lagi yang lain: selisih sisa adalah 9.000.000 - 8.100.000 = 900.000 ke arah berlawanan. Periksa lagi, ternyata Utang usaha ditulis 600.000 padahal seharusnya 1.500.000, kurang 900.000.

```
Kredit kelebihan dari Modal         = +9.000.000
Kredit kekurangan dari Utang usaha  =   -900.000
Selisih bersih                      = +8.100.000
```

Pelajarannya: kalau lebih dari satu kesalahan, petunjuk dari selisih bisa menyesatkan. Setelah menemukan satu, **hitung ulang selisihnya** dan mulai lagi dari atas.

## 3.8 Kesalahan yang Lolos dari Neraca Saldo

Neraca saldo yang seimbang hanya membuktikan bahwa debit sama dengan kredit. Ia tidak membuktikan bahwa pencatatannya benar. Ini daftar kesalahan yang tidak akan ketahuan.

| Jenis kesalahan | Contoh di Studio Kanvas |
|---|---|
| Transaksi tidak dicatat sama sekali | Faktur jasa 12 Maret tidak pernah dijurnal |
| Transaksi dicatat dua kali | Pelunasan piutang diinput oleh dua orang |
| Akun salah, sisi benar | Pembelian laptop dicatat ke Perlengkapan |
| Debit dan kredit terbalik | Bayar utang dicatat Dr Kas, Cr Utang usaha |
| Jumlah salah di kedua sisi | Rp 2.250.000 dicatat Rp 2.520.000 di debit dan kredit |
| Dua kesalahan saling menutupi | Kas kelebihan 500.000 dan Modal kelebihan 500.000 |
| Periode salah | Pendapatan April dicatat di Maret |

Karena itu ada pengecekan lain yang harus menemani neraca saldo:

- **Hitung kas fisik** dan cocokkan dengan saldo Kas.
- **Rekonsiliasi bank** (bank reconciliation): cocokkan mutasi rekening dengan catatan kas, lalu jelaskan setiap selisih, misalnya biaya administrasi yang belum dicatat atau transfer yang belum masuk.
- **Konfirmasi piutang dan utang**: cocokkan buku pembantu dengan faktur, dan sesekali tanyakan ke pelanggan atau supplier.
- **Urutan nomor nota**: nomor yang hilang harus bisa dijelaskan.
- **Bandingkan dengan bulan lalu**: lonjakan atau akun yang tiba-tiba kosong perlu alasan.
- **Hitung fisik aset**: laptop di daftar memang ada.

### Jurnal koreksi

Kalau kesalahan ditemukan setelah diposting, jangan menghapus atau menimpa. Buat **jurnal koreksi** (correcting entry) yang menjelaskan perubahannya. Catatan lama tetap terlihat, sehingga siapa pun bisa tahu apa yang terjadi.

Cara menyusunnya dalam tiga langkah:

1. Tulis jurnal yang **sudah** dibuat (yang salah).
2. Tulis jurnal yang **seharusnya**.
3. Buat jurnal yang mengubah keadaan pertama menjadi keadaan kedua.

Contoh 1: laptop Rp 18.000.000 dicatat ke Perlengkapan.

```
Sudah dibuat : Dr Perlengkapan 18.000.000 / Cr Kas 18.000.000
Seharusnya   : Dr Peralatan    18.000.000 / Cr Kas 18.000.000
Koreksi      : Dr Peralatan    18.000.000 / Cr Perlengkapan 18.000.000
```

Kas tidak disentuh, karena sisi kasnya sudah benar.

Contoh 2: pembayaran utang Rp 6.000.000 dijurnal terbalik.

```
Sudah dibuat : Dr Kas          6.000.000 / Cr Utang usaha 6.000.000
Seharusnya   : Dr Utang usaha  6.000.000 / Cr Kas         6.000.000
Koreksi      : Dr Utang usaha 12.000.000 / Cr Kas        12.000.000
```

Angkanya dua kali lipat: separuh untuk membatalkan yang salah, separuh untuk mencatat yang benar. Banyak orang lebih suka membuat dua jurnal terpisah, satu pembatalan dan satu pencatatan benar. Hasilnya sama dan lebih mudah dibaca.

Contoh 3: tagihan internet Rp 2.250.000 dicatat Rp 2.520.000 di kedua sisi. Kelebihannya Rp 270.000, jadi koreksinya Dr Kas 270.000 dan Cr Beban internet dan server 270.000.

## 3.9 Buku Besar di Spreadsheet dan Software

Di software akuntansi, posting terjadi otomatis saat kamu menyimpan transaksi. Neraca saldo selalu seimbang karena sistem menolak jurnal yang tidak seimbang. Akibatnya, jenis kesalahan yang tersisa justru yang tidak tertangkap keseimbangan: akun salah, tanggal salah, transaksi ganda, dan transaksi yang tidak diinput. Pengecekan di 3.8 menjadi lebih penting, bukan kurang penting.

Kalau kamu memakai spreadsheet, pisahkan tiga bagian:

- Satu tabel jurnal, satu baris per akun per transaksi, dengan kolom nomor jurnal, tanggal, kode akun, debit, kredit, keterangan, dan nomor bukti.
- Satu tabel daftar akun.
- Buku besar dan neraca saldo yang **dihitung** dari tabel jurnal, bukan diketik ulang.

```
Saldo akun = SUMIFS(kolom debit, kolom kode, kode akun) - SUMIFS(kolom kredit, kolom kode, kode akun)
```

Tambahkan dua sel pengecekan: total debit dikurangi total kredit harus nol, dan setiap nomor jurnal juga harus seimbang sendiri. Desain model spreadsheet yang lebih rapi dibahas di PRE3.

### Kontrol sederhana untuk usaha kecil

Di tim 2 sampai 4 orang, pemisahan tugas yang sempurna tidak mungkin. Beberapa kontrol tetap bisa dijalankan:

- Orang yang memegang uang sebisa mungkin bukan satu-satunya yang mencatat.
- Pemilik melihat mutasi rekening sendiri, bukan hanya ringkasan dari orang lain.
- Jurnal yang sudah diposting tidak diedit diam-diam, hanya dikoreksi dengan jurnal baru.
- Setiap akhir bulan ada tanggal tutup buku yang tetap.

Ini bukan soal tidak percaya pada orang. Kontrol melindungi juga orang yang jujur, karena angka mereka bisa dibuktikan.

## 3.10 Menerapkan ke Usaha Produksi: Pabrik Lilin

> Contoh berikut memakai nama Pabrik Lilin Pelita Jaya (fiktif) dengan angka ilustrasi terpisah, bukan data baku usaha tersebut dan bukan data usahamu.

Usaha produksi memakai cara posting yang sama. Bedanya ada pada akun persediaan. Bahan yang dibeli belum menjadi beban. Ia disimpan sebagai aset, pindah ke lilin jadi saat diproduksi, dan baru menjadi **harga pokok penjualan** (cost of goods sold, HPP) saat lilin terjual. Tambahan raknya seperti ini.

| Kode | Akun | Saldo normal | Isi |
|---|---|---|---|
| 105 | Persediaan bahan baku | Debit | Parafin, sumbu, pewarna, pewangi, kemasan |
| 106 | Persediaan barang jadi | Debit | Lilin siap jual |
| 510 | Harga pokok penjualan | Debit | Biaya lilin yang sudah terjual |

Misalkan empat kejadian dalam seminggu:

1. Beli bahan tempo Rp 6.000.000.
2. Bahan dipakai untuk produksi Rp 4.500.000.
3. Upah produksi dibayar tunai Rp 1.500.000.
4. Lilin terjual tunai Rp 8.000.000, dengan biaya produksi Rp 4.800.000.

```
1. Dr Persediaan bahan baku    6.000.000 / Cr Utang usaha              6.000.000
2. Dr Persediaan barang jadi   4.500.000 / Cr Persediaan bahan baku    4.500.000
3. Dr Persediaan barang jadi   1.500.000 / Cr Kas                      1.500.000
4a. Dr Kas                     8.000.000 / Cr Penjualan                8.000.000
4b. Dr Harga pokok penjualan   4.800.000 / Cr Persediaan barang jadi   4.800.000
```

Setelah diposting, akun Persediaan bahan baku bertambah bersih Rp 1.500.000 (6.000.000 dikurangi 4.500.000). Persediaan barang jadi bertambah bersih Rp 1.200.000 (4.500.000 ditambah 1.500.000 dikurangi 4.800.000). Kedua angka itu bisa dan harus diuji dengan menghitung stok di gudang.

Di sinilah buku besar menjadi alat produksi, bukan hanya alat keuangan. Kalau saldo bahan baku di buku jauh lebih besar daripada yang ada di rak, mungkin pemakaian tidak dicatat, takarannya lebih boros dari yang dikira, atau ada bahan yang hilang. Catatan produksi per batch, misalnya berapa kilogram parafin dan berapa gram pewarna untuk berapa lusin lilin, adalah bukti untuk jurnal nomor 2. Kalau takaran itu sekarang hanya ada di kepala ayahmu, menuliskannya sambil membenahi pembukuan memberi dua hasil sekaligus: angka yang lebih benar dan ilmu produksi yang berpindah.

Jangan mengejar ketelitian sempurna di bulan pertama. Cukup catat pembelian dengan rapi dan hitung fisik stok di awal dan akhir bulan. Pemakaian bisa dihitung dari selisihnya:

```
Bahan terpakai = stok awal + pembelian - stok akhir
```

Metode hitung yang lebih rinci dibahas di C01 dan C02.

## 3.11 Mendelegasikan Buku Besar

Kamu tidak perlu memposting sendiri selamanya. Kamu perlu tahu apa yang harus diminta dari orang yang mengerjakannya. Untuk tim kecil, paket bulanan berikut cukup:

| Dokumen | Pertanyaan yang kamu ajukan |
|---|---|
| Neraca saldo | Apakah ada saldo tidak wajar? Apa yang berubah besar dibanding bulan lalu? |
| Rekonsiliasi bank | Selisih apa yang belum dijelaskan, dan sejak kapan? |
| Buku pembantu piutang | Siapa yang menunggak paling lama dan siapa yang menindaklanjuti? |
| Buku pembantu utang | Apa yang jatuh tempo dua minggu ke depan? |
| Daftar jurnal koreksi | Kesalahan apa yang berulang? |

Baris terakhir sering dilupakan. Koreksi yang berulang menunjukkan proses yang rusak, misalnya nota yang datang terlambat atau nama akun yang membingungkan. Perbaiki prosesnya, bukan hanya angkanya. Minta juga setiap bulan satu penelusuran acak: pilih tiga angka di neraca saldo, lalu minta staf menunjukkan jalannya sampai ke nota asli. Latihan lima belas menit ini memberi tahu kamu apakah jejak auditnya benar-benar ada.

## 3.12 Studi Kasus: Neraca Saldo yang Membohongi

> Kasus fiktif tentang Pabrik Lilin Pelita Jaya. Angka ilustrasi terpisah, bukan data baku usaha tersebut.

Dina, yang sedang belajar membenahi pembukuan ayahnya, Pak Hasan, meminta seorang karyawan memasukkan transaksi sebulan ke spreadsheet. Di akhir bulan neraca saldo seimbang, dan karyawan itu dengan bangga melaporkan bahwa pembukuan sudah beres.

Dina tidak langsung percaya. Ia menghitung uang di laci dan melihat mutasi rekening. Hasilnya: kas tercatat Rp 21.400.000, sedangkan uang yang benar-benar ada Rp 18.900.000. Ada selisih Rp 2.500.000 walaupun neraca saldo seimbang.

Dina menelusuri dengan tiga cara. Ia mencocokkan mutasi rekening baris demi baris, lalu memeriksa nomor nota, lalu menanyai ayahnya tentang pengeluaran tunai. Temuannya:

1. Pembelian sumbu tunai Rp 1.700.000 tidak pernah dicatat. Notanya ada di saku celana Pak Hasan.
2. Pelunasan dari sebuah toko Rp 800.000 dicatat dua kali, sekali dari pesan singkat dan sekali dari mutasi rekening.

```
Kas tercatat                         21.400.000
Kurangi: pembelian belum dicatat     (1.700.000)
Kurangi: pelunasan tercatat ganda      (800.000)
Kas seharusnya                       18.900.000
```

Kedua kesalahan itu tidak mengganggu keseimbangan sama sekali. Yang pertama hilang di debit dan kredit sekaligus. Yang kedua berlebih di debit dan kredit sekaligus.

Pertanyaan untuk dipikirkan sebelum membaca lanjutannya: kebiasaan apa yang akan mencegah keduanya terulang?

Dina memilih tiga kebiasaan: semua nota masuk satu kotak pada hari yang sama, setiap pelunasan dicatat hanya dari satu sumber (mutasi rekening atau buku kuitansi bernomor), dan kas fisik dihitung setiap Sabtu. Ia juga sengaja tidak menegur karyawan atau ayahnya. Masalahnya ada pada prosesnya, dan orang yang merasa disalahkan cenderung menyembunyikan nota berikutnya.

Pelajaran kepemimpinannya: kamu boleh mendelegasikan pencatatan, tetapi tetapkan juga **bagaimana hasilnya dibuktikan**. "Neraca saldonya seimbang" bukan bukti yang cukup.

## 3.13 Kesalahan Umum

- **Menyalin ke sisi yang salah saat posting.** Aturannya mekanis: debit di jurnal tetap debit di buku besar.
- **Mengira debit selalu berarti uang masuk.** Debit pada Beban gaji berarti beban bertambah, dan uangnya justru keluar.
- **Lupa menulis referensi**, sehingga tidak tahu mana yang sudah diposting.
- **Menambah akun baru setiap kali bingung.** Daftar akun membengkak dan isinya tumpang tindih.
- **Menambal selisih** dengan akun "selisih" atau menyesuaikan angka Modal.
- **Menganggap seimbang sama dengan benar.**
- **Menghapus jurnal yang salah** alih-alih membuat koreksi.
- **Berhenti mencari setelah menemukan satu kesalahan**, padahal selisihnya belum nol.
- **Menganggap laba dari neraca saldo belum disesuaikan sebagai laba sebenarnya.**

## Rangkuman

- Jurnal menyimpan transaksi menurut waktu. Buku besar mengelompokkannya menurut akun.
- Posting menyalin setiap baris jurnal ke akun yang sesuai, di sisi yang sama, dengan referensi dua arah.
- Saldo normal aset, beban, dan prive adalah debit. Liabilitas, modal, pendapatan, dan akumulasi penyusutan bersaldo normal kredit.
- Buku pembantu merinci akun kontrol dan totalnya harus sama.
- Neraca saldo memeriksa keseimbangan debit dan kredit, tidak lebih.
- Selisih adalah petunjuk: cari angka yang sama, coba bagi dua, coba bagi sembilan.
- Kesalahan tidak dicatat, ganda, salah akun, terbalik, dan salah periode lolos dari neraca saldo. Tangkap dengan hitung fisik dan rekonsiliasi.
- Kesalahan diperbaiki dengan jurnal koreksi, bukan penghapusan.
- Studio Kanvas per 31 Maret: neraca saldo Rp 176.000.000 di kedua sisi, dengan Kas Rp 73.250.000, dan belum disesuaikan.

## Glosarium

| Istilah | Arti |
|---|---|
| Buku besar (general ledger) | Kumpulan seluruh akun beserta perubahannya |
| Akun T (T-account) | Bentuk sederhana akun dengan debit di kiri dan kredit di kanan |
| Posting | Memindahkan angka dari jurnal ke buku besar |
| Posting reference | Penanda silang antara jurnal dan buku besar |
| Daftar akun (chart of accounts) | Daftar akun beserta kodenya |
| Saldo (balance) | Selisih total debit dan total kredit suatu akun |
| Saldo normal (normal balance) | Sisi tempat sebuah akun biasanya bersaldo |
| Akun kontra (contra account) | Akun yang mengurangi akun pasangannya |
| Buku pembantu (subsidiary ledger) | Rincian per pelanggan, supplier, atau barang |
| Akun kontrol (control account) | Akun buku besar yang dirinci di buku pembantu |
| Neraca saldo (trial balance) | Daftar saldo semua akun untuk memeriksa keseimbangan |
| Transposisi (transposition error) | Digit tertukar posisinya |
| Slide error | Angka bergeser tempat karena nol kurang atau lebih |
| Rekonsiliasi bank (bank reconciliation) | Pencocokan catatan kas dengan mutasi bank |
| Jurnal koreksi (correcting entry) | Jurnal untuk memperbaiki kesalahan yang sudah diposting |

## Soal Latihan

Semua angka di soal adalah angka ilustrasi. Kerjakan tanpa melihat kunci.

### Bagian A: Konsep

**A1.** Apa bedanya jurnal dan buku besar? Berikan satu pertanyaan bisnis yang lebih mudah dijawab oleh masing-masing.

**A2.** Mengapa neraca saldo yang seimbang tidak membuktikan pembukuan benar? Sebutkan tiga jenis kesalahan yang lolos.

**A3.** Apa fungsi posting reference, dan apa yang bisa terjadi kalau kamu tidak memakainya?

**A4.** Akun Utang usaha sebuah toko bersaldo debit Rp 700.000. Sebutkan dua kemungkinan penyebab dan cara memeriksanya.

**A5.** Mengapa akumulasi penyusutan bersaldo kredit padahal berhubungan dengan aset?

### Bagian B: Hitungan dan penerapan

**B1.** Akun Kas sebuah usaha bersaldo awal Rp 8.000.000. Berturut-turut terjadi: penerimaan Rp 5.000.000, pembayaran Rp 2.000.000, penerimaan Rp 3.500.000, pembayaran Rp 6.000.000, penerimaan Rp 1.200.000. Buat buku besar bentuk kolom saldo dan tentukan saldo akhirnya.

**B2.** Susun neraca saldo dari saldo berikut: Kas 14.000.000, Piutang usaha 6.000.000, Perlengkapan 2.000.000, Peralatan 30.000.000, Akumulasi penyusutan 5.000.000, Utang usaha 4.000.000, Utang bank 10.000.000, Modal 30.000.000, Prive 3.000.000, Pendapatan jasa 18.000.000, Beban gaji 7.000.000, Beban sewa 4.000.000, Beban listrik 1.000.000.

**B3.** Untuk masing-masing kejadian berikut, tentukan berapa selisih antara total debit dan total kredit, sisi mana yang lebih besar, dan teknik mana yang akan membantumu menemukannya. Mulai dari neraca saldo yang benar di B2.

1. Utang usaha Rp 4.000.000 ditulis di kolom debit.
2. Beban listrik Rp 1.000.000 ditulis Rp 100.000.
3. Kas Rp 14.000.000 ditulis Rp 41.000.000.

**B4.** Buat jurnal koreksi untuk tiap kesalahan yang sudah diposting:

1. Pembayaran sewa tunai Rp 2.000.000 untuk bulan berjalan dicatat debit Perlengkapan, kredit Kas.
2. Pelunasan piutang Rp 3.500.000 dicatat dua kali.
3. Pembayaran utang usaha Rp 1.250.000 dicatat Rp 1.520.000 di debit dan kredit.

**B5.** Posting lima transaksi berikut ke akun T lalu susun neraca saldo. Usaha baru, semua saldo awal nol.

1. Pemilik menyetor Rp 25.000.000 tunai.
2. Membeli peralatan tunai Rp 9.000.000.
3. Membeli perlengkapan tempo Rp 1.200.000.
4. Menerima pendapatan jasa tunai Rp 6.400.000.
5. Membayar gaji Rp 2.100.000.

### Bagian C: Kasus

**C1. "Sudah seimbang, kok."** Di sebuah usaha jasa fiktif, staf melapor neraca saldo seimbang di Rp 92.000.000. Namun pemilik menemukan: saldo rekening bank lebih kecil Rp 4.000.000 daripada saldo Kas di buku, dan seorang pelanggan menunjukkan bukti sudah melunasi Rp 2.500.000 yang di buku pembantu masih tercatat terutang.

1. Sebutkan minimal tiga kemungkinan penjelasan yang tidak merusak keseimbangan.
2. Susun urutan pemeriksaan yang akan kamu minta.
3. Bagaimana kamu menyampaikannya kepada staf tanpa membuatnya defensif?

## Tugas Lapangan: Buku Besar Pertama

Lanjutkan jurnal satu bulan dari Bab 2 (data pabrik lilin yang sudah kamu kumpulkan, atau simulasi berlabel angka ilustrasi).

1. Susun daftar akun. Tulis definisi satu kalimat untuk setiap akun. Untuk usaha lilin, pikirkan akun persediaan bahan baku dan barang jadi, dan tanyakan kepada ayahmu bahan apa saja yang dibeli.
2. Posting seluruh jurnal ke buku besar.
3. Buat buku pembantu piutang dan utang.
4. Susun neraca saldo. Kalau tidak seimbang, catat urutan pencarianmu dan penyebab yang akhirnya ditemukan.
5. Hitung uang fisik dan cocokkan dengan mutasi rekening. Tulis selisihnya apa adanya, berapa pun.
6. Catat tiga hal yang hanya bisa dijelaskan oleh ayahmu. Ini daftar pengetahuan yang perlu dipindahkan dari kepala ke tulisan.

Simpan data dengan aman. Angka usaha keluarga bersifat sensitif, jadi samarkan nama pelanggan atau supplier sebelum membagikannya untuk dinilai.

## Bacaan Lanjutan

- Jerry J. Weygandt, Paul D. Kimmel, dan Donald E. Kieso, *Accounting Principles*. Bagian tentang proses pencatatan.
- Mike Piper, *Accounting Made Simple*. Ringkas dan ramah pemula.

Di Bab 4 kamu akan memperbaiki neraca saldo Studio Kanvas dengan jurnal penyesuaian, menutup bulan Maret, dan menemukan bahwa labanya berbeda dari Rp 26.250.000 yang tadi terlihat.
