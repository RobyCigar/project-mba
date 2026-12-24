# Bab 6. Sistem Informasi Pabrik

> OPS4 Otomatisasi, Biaya Pabrik, dan Skala Produksi. Latar Sistem Informasimu akan berguna di sini, tetapi hati-hati: di pabrik kecil, sistem yang gagal biasanya bukan karena kurang canggih, melainkan karena tidak diisi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menentukan informasi apa yang harus dijawab sistem sebelum memilih alatnya.
2. Merancang pencatatan produksi, stok, dan pesanan yang saling terhubung.
3. Membedakan data induk (master data) dan data transaksi, serta memahami mengapa saldo stok dihitung dari mutasi.
4. Membangun versi spreadsheet yang layak, lengkap dengan rumus dan pengaman dasar.
5. Menilai kapan spreadsheet sudah tidak cukup dan kapan ERP ringan layak dipertimbangkan.
6. Memilih, menguji, dan memindahkan ke sistem baru tanpa menghentikan produksi.
7. Menjaga keamanan, cadangan, dan akses data.

## Cara Belajar Bab Ini

Baca 6.1 sampai 6.4, lalu gambar alur informasi pabrikmu di kertas sebelum lanjut. Setelah itu bangun spreadsheet contoh dengan data karangan selama satu minggu belajar. Jangan memasang perangkat lunak apa pun sebelum kamu selesai membaca 6.8. Semua angka di bab ini **ilustrasi terpisah**.

## 6.1 Mengapa Pencatatan Perlu Sistem

Ayahmu mungkin bisa menjawab dari kepala: "Parafin masih cukup sampai minggu depan." "Pesanan Bu Sri dikirim Jumat." "Batch kemarin agak banyak yang retak." Itu keahlian nyata. Masalahnya, jawaban itu hanya ada selama orangnya ada, ingat, dan punya waktu.

**Sistem informasi** (information system) di sini bukan berarti komputer. Ia adalah kesepakatan tentang data apa yang dicatat, siapa yang mencatat, kapan, di mana disimpan, dan siapa memakainya untuk keputusan apa. Selembar kertas yang diisi disiplin adalah sistem. Aplikasi mahal yang tidak diisi bukan sistem.

Mulai dari pertanyaan, bukan dari aplikasi. Contoh pertanyaan yang harus bisa dijawab dalam lima menit:

| Pertanyaan | Dipakai untuk |
|---|---|
| Berapa parafin, sumbu, dan pewarna yang ada sekarang? | Memesan tepat waktu |
| Pesanan mana yang harus dikirim minggu ini? | Jadwal produksi |
| Apakah stok jadi cukup untuk pesanan baru? | Memberi janji tanggal |
| Batch mana yang menghasilkan barang cacat ini? | Perbaikan dan penarikan |
| Berapa batang jadi dan gagal minggu ini? | Produktivitas, bab 2 |
| Siapa belum membayar? | Kas, C01 |

Kalau sebuah data tidak menjawab pertanyaan apa pun, jangan dicatat. Setiap kolom tambahan adalah beban bagi orang yang tangannya sedang berlumur lilin.

### Alur informasi mengikuti alur barang

Gambarkan alur seperti ini, lanjutan dari peta proses OPS1 bab 4:

```
Pesanan masuk -> cek stok jadi -> rencana produksi -> cek bahan
-> ambil bahan -> produksi batch -> hasil (bagus, gagal) -> stok jadi
-> pengiriman -> tagihan -> pembayaran
```

Di setiap panah ada peristiwa yang bisa dicatat. Sistem yang baik mencatat peristiwa **di tempat dan saat terjadi**, oleh orang yang melakukannya, sekali saja.

## 6.2 Tiga Catatan Inti

Pabrik kecil bisa berjalan baik dengan tiga catatan yang saling terhubung: produksi, stok, dan pesanan.

### Catatan produksi

Satu baris atau satu lembar per batch, berisi:

| Data | Contoh (ilustrasi) |
|---|---|
| Kode batch | B-270412-01 |
| Tanggal dan operator | 12 April, Rudi |
| Produk dan versi resep | LP-80, v1.3 |
| Bahan yang ditimbang | parafin 16,18 kg, pewarna 17,6 g |
| Batang dibuat, bagus, gagal | 211, 201, 10 |
| Jenis gagal | retak 6, warna belang 4 |
| Mulai, selesai, waktu henti | 08.00, 11.30, 20 menit |

Kode batch menghubungkan produk jadi ke bahan dan resepnya. Ini yang memungkinkan kamu menelusuri keluhan, seperti kasus warna di OPS1 bab 5.

### Catatan stok

Setiap bahan dan produk jadi punya daftar **mutasi**: masuk, keluar, koreksi. Contoh kartu stok parafin (ilustrasi):

| Tanggal | Jenis | Referensi | Masuk (kg) | Keluar (kg) | Saldo (kg) |
|---|---|---|---|---|---|
| 1 April | Saldo awal | Opname | | | 50,00 |
| 3 April | Terima | Nota supplier 112 | 100,00 | | 150,00 |
| 5 April | Pakai | B-270405-01 | | 16,18 | 133,82 |
| 8 April | Pakai | B-270408-01 | | 16,18 | 117,64 |
| 10 April | Koreksi | Opname, tumpah | | 1,14 | 116,50 |

### Catatan pesanan

Satu pesanan punya **status** yang jelas, dan hanya berpindah maju dengan aturan:

```
Masuk -> Dikonfirmasi -> Diproduksi -> Siap kirim -> Dikirim -> Lunas
                    \-> Dibatalkan
```

Isi minimal: nomor pesanan, pelanggan, produk, jumlah, tanggal janji, tanggal kirim nyata, nilai, dan status pembayaran. Dengan dua tanggal itu kamu bisa mengukur **ketepatan kirim** (on-time delivery):

```
Ketepatan kirim = pesanan dikirim sesuai janji / total pesanan jatuh tempo
```

Kalau dari 20 pesanan 18 tepat, angkanya 90%. Angka ini lebih berguna daripada perasaan "biasanya tepat".

## 6.3 Model Data: Induk dan Transaksi

Kamu sudah kenal basis data, jadi ringkas saja, dengan bahasa pabrik.

**Data induk** (master data) adalah hal yang jarang berubah dan dirujuk berulang: daftar produk, bahan, supplier, pelanggan, resep. **Data transaksi** adalah peristiwa yang terus bertambah: penerimaan bahan, batch produksi, pengiriman, pembayaran.

| Tabel | Jenis | Kunci | Kolom utama |
|---|---|---|---|
| Bahan | Induk | kode_bahan (RM-01) | nama, satuan, batas minimum |
| Produk | Induk | kode_produk (LP-80) | nama, versi resep aktif |
| BOM | Induk | produk + bahan + versi | jumlah per batang |
| Supplier | Induk | kode_supplier | kontak, lead time, lihat OPS1 bab 9 |
| Pelanggan | Induk | kode_pelanggan | nama, kontak, alamat |
| Mutasi stok | Transaksi | nomor mutasi | tanggal, kode barang, masuk, keluar, referensi |
| Batch | Transaksi | kode_batch | produk, versi resep, dibuat, bagus, gagal |
| Pesanan | Transaksi | no_pesanan | pelanggan, janji, status |
| Detail pesanan | Transaksi | no_pesanan + baris | produk, jumlah, harga |

Ada lima aturan yang menyelamatkan banyak waktu.

1. **Kode dibuat sekali dan tidak dipakai ulang.** Nama bisa berubah, kode tidak. "Parafin A", "parafin", dan "paraffin" di kolom bebas adalah tiga barang bagi komputer.
2. **Saldo dihitung dari mutasi, tidak diketik.** Kalau saldo diubah langsung, kamu kehilangan jejak mengapa angkanya berubah.
3. **Koreksi adalah mutasi baru, bukan penghapusan.** Salah catat diperbaiki dengan baris koreksi beralasan.
4. **Satu fakta disimpan di satu tempat.** Harga bahan tidak diketik ulang di setiap lembar.
5. **Satuan seragam.** Tentukan kg atau gram per bahan di data induk, lalu patuhi.

Saldo stok pada suatu saat:

```
Saldo = saldo awal + total masuk - total keluar +/- koreksi
```

### Gambar hubungan antar tabel

Sebelum membuat tab, gambarkan hubungan satu-ke-banyak. Satu produk punya banyak baris BOM. Satu pelanggan punya banyak pesanan. Satu pesanan punya banyak baris detail. Satu batch menghasilkan banyak mutasi: bahan keluar dan barang jadi masuk.

```
Pelanggan 1---n Pesanan 1---n Detail pesanan n---1 Produk
Produk    1---n BOM n---1 Bahan
Produk    1---n Batch 1---n Mutasi stok n---1 Bahan atau Produk
```

Kolom referensi di mutasi (kode batch, nomor nota, nomor pesanan) adalah benang yang menjahit semuanya. Kalau kolom itu dibiarkan kosong, kamu punya tiga daftar yang tidak bisa saling dicocokkan.

### Contoh satu minggu dari awal sampai akhir

Ilustrasi terpisah. Awal minggu, stok jadi LP-80 sebanyak 40 batang dan parafin 150,00 kg.

| Hari | Peristiwa | Dicatat di | Dampak |
|---|---|---|---|
| Senin | Toko A memesan 150 batang | Pesanan | Status dikonfirmasi |
| Senin | Batch B1: dibuat 211, bagus 201, gagal 10 | Batch, Mutasi | Parafin -16,18 kg, stok jadi +201 |
| Rabu | Batch B2: dibuat 211, bagus 197, gagal 14 | Batch, Mutasi | Parafin -16,18 kg, stok jadi +197 |
| Kamis | Kirim 150 batang ke Toko A | Pesanan, Mutasi | Stok jadi -150 |
| Jumat | Toko B memesan 200 batang | Pesanan | Status dikonfirmasi |

Di akhir minggu:

```
Stok jadi LP-80  = 40 + 201 + 197 - 150 = 288 batang
Tersedia dijanjikan = 288 - 200 = 88 batang
Parafin          = 150,00 - 16,18 - 16,18 = 117,64 kg
Tingkat gagal    = (10 + 14) / (211 + 211) = sekitar 5,7%
```

Tingkat gagal B2 (14 dari 211, sekitar 6,6%) lebih tinggi daripada B1 (sekitar 4,7%). Satu minggu belum cukup untuk menyimpulkan apa pun, tetapi sistem sudah memberimu pertanyaan yang tepat: apa yang berbeda pada hari Rabu? OPS2 membahas cara membaca variasi seperti ini tanpa bereaksi berlebihan.

## 6.4 Mulai dari Kertas

Sebelum spreadsheet, rancang lembar kertas. Kertas tidak perlu baterai, tidak rusak kena tetesan lilin, dan memaksa kamu memilih data yang penting.

### Lembar batch satu halaman

```
LEMBAR BATCH   Kode: ______   Tgl: ____   Operator: ______
Produk: ______  Versi resep: ____
Bahan       Target     Aktual     Paraf
Parafin     ______     ______     ____
Aditif      ______     ______     ____
Pewarna     ______     ______     ____
Sumbu       ______     ______     ____
Dibuat: ____  Bagus: ____  Gagal: ____  Jenis gagal: ________
Mulai: ____   Selesai: ____   Henti (menit, sebab): ________
Catatan: __________________________________
```

Kolom target dicetak dari resep, kolom aktual diisi operator. Selisih keduanya adalah informasi: kalau selalu lebih, mungkin timbangan bermasalah atau kebiasaan berbeda dari resep.

### Uji dengan orang yang akan mengisi

Minta karyawan mengisi tiga batch. Perhatikan kolom yang kosong atau salah paham. Kolom yang terus kosong berarti tidak perlu, sulit, atau tidak jelas. Perbaiki lembarnya, jangan menyalahkan orangnya. Cara menguji ini sama dengan uji SOP di OPS1 bab 6.

### Foto dan pindahkan

Kebiasaan sederhana: foto lembar setiap sore, lalu satu orang memindahkan ke spreadsheet paling lambat besok pagi. Simpan kertas asli per bulan sebagai bukti.

### Formulir digital di lantai produksi

Kalau menyalin kertas mulai melelahkan, formulir digital di ponsel bisa menulis langsung ke spreadsheet. Sebelum memakainya, periksa empat hal: apakah ponsel aman dari panas dan lilin cair, apakah sinyal cukup di ruang produksi, berapa ketukan yang dibutuhkan untuk satu batch, dan apa yang terjadi saat ponsel habis baterai.

Aturan praktis untuk desain formulir: pilihan dari daftar lebih baik daripada ketikan bebas, angka diberi satuan yang tertulis di label, isian wajib hanya yang benar-benar wajib, dan operator bisa melihat apa yang baru saja ia kirim. Sediakan lembar kertas cadangan untuk hari bermasalah.

Jangan mengisi ponsel sambil menuang lilin panas. Pencatatan dilakukan pada jeda yang aman, dan urutan itu ditulis di SOP.

## 6.5 Membangun Versi Spreadsheet

Satu berkas dengan beberapa tab cukup untuk pabrik 3-4 karyawan.

| Tab | Isi | Siapa mengisi |
|---|---|---|
| Induk_Bahan | kode, nama, satuan, minimum | Penerus |
| Induk_Produk | kode, nama, versi resep | Penerus |
| BOM | produk, bahan, jumlah | Penerus |
| Mutasi | semua keluar dan masuk | Admin produksi |
| Batch | hasil produksi | Admin produksi |
| Pesanan | pesanan dan status | Penjualan |
| Stok | ringkasan, hanya rumus | Tidak ada |
| Dashboard | beberapa angka kunci | Tidak ada |

### Rumus saldo

Di tab Stok, kolom A berisi kode barang. Tab Mutasi punya kolom tanggal (A), kode (B), masuk (C), keluar (D), referensi (E).

```
Saldo (kg) = SUMIFS(Mutasi!C:C; Mutasi!B:B; A2) - SUMIFS(Mutasi!D:D; Mutasi!B:B; A2)
Status     = IF(B2 <= C2; "PESAN"; "Aman")
```

C2 adalah batas minimum dari data induk. Penentuan batas minimum (reorder point dan safety stock) dibahas di OPS3 bab 4. Di sini sistem hanya menampilkannya. Pemisah argumen rumus bisa titik koma atau koma tergantung pengaturan bahasa spreadsheet.

### Stok yang tersedia untuk dijanjikan

Stok jadi 500 batang belum tentu boleh dijanjikan semua. Sebagian sudah dipesan.

```
Tersedia untuk dijanjikan = stok jadi - jumlah pesanan dikonfirmasi yang belum dikirim
```

Angka ini (sering disebut available-to-promise dalam istilah perencanaan) mencegah satu batang dijual kepada dua pelanggan.

### Pengaman agar data tidak rusak

1. Gunakan **data validation** berupa daftar pilihan untuk kode bahan, produk, dan status.
2. Kunci tab rumus dan data induk, hanya pemilik yang bisa mengubah.
3. Beri warna berbeda untuk sel isian dan sel rumus.
4. Jangan menggabungkan sel dan jangan menaruh subtotal di tengah data.
5. Satu baris satu peristiwa.
6. Aktifkan riwayat versi, dan unduh salinan mingguan.

Kamu bisa meninjau teknik spreadsheet di PRE3 Excel untuk Keputusan.

### Menarik kebutuhan bahan otomatis

Saat batch dicatat, pemakaian bahan bisa dihitung dari BOM dikali batang yang dibuat. Ini praktis, tetapi ada jebakan: kalau sistem mengurangi stok berdasarkan **teori**, selisih antara teori dan kenyataan tersembunyi. Lebih baik catat pemakaian **aktual** dari lembar batch, lalu bandingkan dengan teori sebagai laporan selisih.

```
Selisih pemakaian = pemakaian aktual - (jumlah per batang x batang dibuat)
```

Ilustrasi: parafin teori untuk 211 batang dengan rendemen 96% sekitar 16,18 kg. Kalau aktual 17,00 kg, selisih 0,82 kg (sekitar 5%) perlu ditanya: tumpah, timbangan, atau takaran?

### Menelusuri mundur dan maju

Uji penting untuk sistemmu adalah **ketertelusuran** (traceability). Coba jawab dua pertanyaan dalam sepuluh menit.

- Mundur: pelanggan mengeluh batang dari kiriman tanggal 14. Batch mana, resep versi apa, bahan dari penerimaan nota mana, siapa operatornya?
- Maju: satu drum pewarna ternyata bermasalah. Batch mana yang memakainya, pesanan mana yang menerima batch itu, pelanggan mana yang harus dihubungi?

Untuk itu, mutasi pemakaian bahan perlu mencatat nomor penerimaan atau lot bahan, dan baris pengiriman mencatat kode batch. Tambahan dua kolom ini murah saat dirancang dari awal, dan sangat mahal kalau baru diinginkan setelah keluhan datang. Lakukan latihan telusur sebulan sekali dengan memilih satu batch secara acak.

### Mutu data

Data yang ada belum tentu bisa dipakai. Periksa empat sifat ini setiap minggu.

| Sifat | Pertanyaan | Contoh pemeriksaan |
|---|---|---|
| Lengkap | Ada batch tanpa jumlah gagal? | Saring sel kosong |
| Akurat | Angka cocok dengan fisik? | Sampel tiga bahan |
| Konsisten | Kode dan satuan seragam? | Daftar nilai unik tiap kolom |
| Tepat waktu | Dicatat paling lambat besok pagi? | Bandingkan tanggal peristiwa dan tanggal input |

Pemeriksaan ini hanya butuh beberapa menit dan jauh lebih murah daripada membereskan data enam bulan sekaligus.

## 6.6 Rekonsiliasi: Saat Sistem dan Gudang Tidak Sepakat

Selisih antara catatan dan kenyataan pasti terjadi. Yang membedakan sistem baik adalah selisih ditemukan cepat dan dijelaskan. **Rekonsiliasi** (reconciliation) adalah mencocokkan dua sumber, lalu menyelidiki bedanya.

Prosedur sederhana:

1. Hitung fisik barang penting sesuai jadwal (lihat analisis ABC dan hitung siklus di OPS3 bab 5).
2. Bandingkan dengan saldo sistem pada saat yang sama. Hentikan mutasi sebentar saat menghitung.
3. Hitung selisih dan persentasenya.
4. Cari penyebab: mutasi belum dicatat, salah satuan, salah kode, tumpah, atau hilang.
5. Catat koreksi dengan alasan, lalu perbaiki penyebabnya.

```
Akurasi stok = 1 - |fisik - catatan| / catatan
```

Contoh: catatan 116,50 kg dan fisik 114,00 kg memberi selisih 2,50 kg, akurasi sekitar 97,9%. Tentukan batas yang wajar untuk tiap jenis barang. Pewarna yang dipakai gram membutuhkan ketelitian lebih tinggi daripada kardus.

Jangan jadikan selisih sebagai alat menuduh. Kalau karyawan takut, catatan akan "disesuaikan" agar cocok, dan itu jauh lebih buruk daripada selisih yang jujur.

### Prosedur opname akhir bulan

Tulis prosedurnya supaya hasilnya tidak bergantung pada siapa yang menghitung.

1. Tentukan waktu hitung, misalnya sore setelah produksi berhenti.
2. Pastikan semua lembar batch, penerimaan, dan pengiriman sudah dimasukkan.
3. Cetak daftar barang **tanpa** saldo sistem, supaya penghitung tidak tergoda mencocokkan.
4. Dua orang menghitung: satu menimbang atau menghitung, satu mencatat.
5. Catat satuan dan berat wadah. Berat drum atau ember harus dikurangkan.
6. Bandingkan dengan saldo sistem, tandai selisih di atas batas, lalu hitung ulang barang itu.
7. Catat koreksi dengan alasan dan paraf pemilik.

Contoh ilustrasi terpisah: timbangan menunjukkan ember parafin 27,40 kg dan ember kosong 1,20 kg, jadi isinya 26,20 kg. Melupakan berat wadah pada sepuluh ember seperti ini akan menambah stok palsu 12 kg.

Perhatikan juga barang setengah jadi: lilin yang masih di cetakan saat hitung bukan lagi parafin di drum, tetapi belum masuk stok jadi. Pilih satu aturan (misalnya selesaikan dulu semua batch sebelum menghitung) dan pakai terus, supaya perbandingan antar bulan adil.

## 6.7 Dashboard yang Dipakai

**Dashboard** adalah tampilan ringkas beberapa angka yang mendorong tindakan. Batasi lima sampai tujuh.

| Angka | Frekuensi | Kalau di luar batas |
|---|---|---|
| Pesanan jatuh tempo minggu ini dan statusnya | Harian | Ubah jadwal, hubungi pelanggan |
| Bahan di bawah minimum | Harian | Pesan atau tanya supplier |
| Batang bagus dan persentase gagal | Harian dan mingguan | Periksa batch, resep, alat |
| Ketepatan kirim | Mingguan | Cari sebab keterlambatan |
| Akurasi stok | Saat opname | Perbaiki pencatatan |
| Piutang lewat jatuh tempo | Mingguan | Tagih |

Setiap angka perlu pemilik, batas, dan tindakan. Angka tanpa tindakan hanya hiasan. Rapat singkat di lantai produksi dengan tiga sampai empat angka biasanya lebih berdampak daripada laporan bulanan tebal.

### Hubungan dengan biaya per batch

Data batch (bahan aktual, batang bagus, jam) adalah masukan untuk perhitungan HPP di bab 1. Tanpa data ini, HPP hanya teori dari BOM. Dengan data ini, kamu bisa melihat biaya nyata berubah, misalnya karena tingkat gagal naik.

### Irama pemakaian

Dashboard berguna kalau punya jadwal. Contoh irama sederhana:

- **Pagi, lima sampai sepuluh menit**: pesanan minggu ini, bahan yang menipis, rencana batch hari itu.
- **Sore, lima menit**: lembar batch dikumpulkan dan difoto.
- **Jumat, tiga puluh menit**: batang bagus, tingkat gagal, ketepatan kirim, piutang, dan satu tindakan perbaikan.
- **Akhir bulan**: opname, akurasi stok, pembaruan harga bahan di data induk, dan tinjauan HPP.

Tulis nama penanggung jawab di tiap kegiatan. Kalau semuanya "tanggung jawab bersama", biasanya tidak dikerjakan siapa pun. Kalau satu rapat tidak pernah menghasilkan tindakan selama sebulan, hentikan atau ubah isinya.

### Contoh membaca dashboard

Ilustrasi terpisah, ringkasan hari Jumat:

| Angka | Minggu lalu | Minggu ini | Batas | Tindakan |
|---|---|---|---|---|
| Ketepatan kirim | 18 dari 20 (90%) | 12 dari 16 (75%) | 90% | Telusuri empat pesanan terlambat |
| Tingkat gagal | 4,7% | 5,7% | 5% | Periksa batch hari Rabu |
| Bahan di bawah minimum | 0 | 2 | 0 | Pesan hari ini |
| Piutang lewat tempo | Rp 1,2 juta | Rp 0,8 juta | turun | Lanjutkan penagihan |

Cara membacanya: jangan bahas semua angka dengan bobot sama. Ketepatan kirim turun tajam dan dua bahan menipis. Mungkin keduanya berhubungan: pesanan terlambat karena bahan terlambat. Periksa dulu tanggal penerimaan bahan dan tanggal batch sebelum menyimpulkan. Satu rapat cukup menghasilkan dua atau tiga tindakan, masing-masing dengan nama orang dan tanggal.

Hindari juga mengejar satu angka sampai merusak yang lain. Kalau karyawan hanya dinilai dari tingkat gagal, batang yang meragukan bisa lolos begitu saja dan muncul sebagai keluhan pelanggan. Pasangkan angka tersebut dengan retur atau keluhan.

### Dari lembar batch ke biaya nyata

Ilustrasi terpisah, mengikuti harga bahan contoh di OPS1 bab 5 (parafin Rp 22.000 per kg). Rencana batch memakai 16,18 kg parafin. Lembar batch hari Rabu menunjukkan pemakaian aktual 17,00 kg dan hasil 197 batang bagus.

```
Parafin rencana = 16,18 kg x 22.000 = Rp 355.960
Parafin aktual  = 17,00 kg x 22.000 = Rp 374.000
Rencana per batang bagus (200) = 355.960 / 200 = sekitar Rp 1.780
Aktual per batang bagus (197)  = 374.000 / 197 = sekitar Rp 1.898
```

Selisihnya sekitar Rp 119 per batang hanya dari parafin, gabungan antara bahan yang lebih banyak dan batang bagus yang lebih sedikit. Tanpa lembar batch, kedua penyebab ini tidak terlihat dan harga jual dihitung dari angka rencana. Dengan lembar batch, kamu bisa memisahkannya: apakah pemakaian bahan naik (takaran, tumpahan, timbangan) atau hasil bagus turun (suhu, cetakan, pendinginan). Masing-masing menuntut tindakan yang berbeda.

Jangan mengubah harga jual hanya karena satu batch. Kumpulkan beberapa minggu, lihat rata-rata dan rentangnya, lalu perbarui asumsi HPP di bab 1 bila polanya menetap. Harga bahan di data induk juga perlu diperbarui saat ada nota baru, disertai tanggal berlakunya, supaya biaya batch lama tidak ikut berubah diam-diam.

## 6.8 Kapan Spreadsheet Tidak Lagi Cukup

**ERP** (enterprise resource planning) adalah perangkat lunak yang mengintegrasikan pembelian, stok, produksi, penjualan, dan keuangan dalam satu basis data. **ERP ringan** adalah versi sederhana untuk usaha kecil.

Tanda bahwa spreadsheet mulai kewalahan:

- Lebih dari satu orang mengisi bersamaan dan sering terjadi bentrok atau tertimpa.
- Data dimasukkan dua kali di tempat berbeda.
- Kesalahan rumus atau kode sering muncul dan sulit dilacak.
- Menelusuri satu batch butuh membuka beberapa berkas.
- Kamu butuh hak akses berbeda untuk tiap orang.
- Jumlah transaksi membuat berkas lambat.
- Pelanggan atau mitra meminta jejak batch yang rapi.

Kalau tanda ini belum muncul, spreadsheet yang disiplin lebih baik. Pindah terlalu dini hanya memindahkan kekacauan ke layar yang lebih mahal.

### Tingkatan pilihan

| Tingkat | Cocok bila | Risiko utama |
|---|---|---|
| Kertas | Proses baru dirapikan | Rekap lambat |
| Spreadsheet | Volume kecil, 1-2 pengisi | Rumus rusak, versi ganda |
| Formulir digital plus spreadsheet | Pencatatan di lantai lewat ponsel | Ponsel di area panas, koneksi |
| Aplikasi khusus (kasir, stok, pesanan) | Satu fungsi paling sakit | Data terpisah dari yang lain |
| ERP ringan | Banyak fungsi, banyak pengguna | Implementasi berat, ketergantungan vendor |
| Buatan sendiri | Proses unik dan ada yang merawat | Pemeliharaan tanpa akhir |

Perangkat elektronik di dekat lilin panas perlu ditaruh jauh dari sumber panas dan tetesan. Data boleh digital, tetapi pencatatan di titik kerja tidak harus.

## 6.9 Memilih Perangkat Lunak

### Tulis kebutuhan sebelum melihat demo

Bagi menjadi **wajib**, **sebaiknya**, dan **bonus**. Contoh wajib: kode batch yang bisa ditelusuri, BOM berversi, ekspor data lengkap, pengguna terbatas, bisa dipakai saat internet lemah (kalau perlu).

### Uji dengan skenario sendiri

Minta demo atau masa coba memakai data karangan yang mirip pabrik: satu pesanan 150 paket, dua batch dengan gagal, satu penerimaan bahan, satu koreksi. Lihat apakah orang yang bukan ahli bisa menyelesaikannya.

### Scorecard

| Kriteria | Bobot | Aplikasi A | Aplikasi B |
|---|---|---|---|
| Sesuai alur pabrik | 30% | | |
| Kemudahan dipakai karyawan | 25% | | |
| Biaya total 3 tahun | 20% | | |
| Ekspor dan kepemilikan data | 15% | | |
| Dukungan dan reputasi penyedia | 10% | | |

### Biaya total dan jalan keluar

Hitung tiga tahun: langganan, biaya pasang, pelatihan, perangkat, internet, dan waktu kalian sendiri. Harga dan paket perangkat lunak sering berubah, jadi cek yang terbaru langsung pada penyedia.

Tanyakan tegas: **kalau kami berhenti, bisakah kami mengekspor semua data dalam format yang bisa dibuka, dan berapa biayanya?** Ketergantungan pada satu vendor (vendor lock-in) adalah risiko bisnis, bukan sekadar urusan teknis.

### Bangun sendiri dengan Studio Kanvas?

Kamu punya tim software, jadi godaan membangun sendiri besar. Pertimbangkan dengan jujur. Keunggulannya: sesuai proses, bisa menjadi produk yang dijual kalau pabrik lain punya masalah serupa. Risikonya: tim kecil teralihkan dari pekerjaan berbayar, pabrik menjadi "pelanggan" yang tidak membayar, dan kalau pembuatnya pergi tidak ada yang bisa merawat.

Kalau membangun, perlakukan sebagai proyek antar dua entitas: ada lingkup tertulis, biaya, penanggung jawab, dan tenggat. Mulai dari satu fungsi yang paling sakit, bukan ERP penuh. Cek pula pelajaran capital budgeting di bab 5: biaya pemeliharaan tiap bulan sering lebih besar daripada perkiraan.

### Membaca kontrak dan syarat layanan

Sebelum berlangganan, baca bagian yang mengatur hal-hal berikut: siapa pemilik data, di mana data disimpan, bagaimana penyedia memberi tahu perubahan harga, berapa lama data tersedia setelah berhenti, apa yang dilakukan penyedia bila terjadi kebocoran, dan bagaimana dukungan dihubungi. Simpan salinan syarat yang kamu setujui beserta tanggalnya, karena syarat bisa diubah. Untuk kewajiban hukum atas data pelanggan, cek aturan terbaru.

## 6.10 Implementasi Tanpa Menghentikan Pabrik

Urutan yang disarankan:

1. **Rapikan proses dan kode dulu.** Sistem digital memperbesar data berantakan.
2. **Bersihkan data induk.** Hapus duplikat, samakan satuan.
3. **Ambil saldo awal dari hitung fisik.** Jangan menyalin angka lama yang tidak dipercaya.
4. **Uji kecil**: satu produk, satu orang, dua minggu.
5. **Jalankan paralel**: cara lama dan baru bersamaan untuk waktu terbatas, lalu cocokkan.
6. **Tentukan tanggal pindah** dan syarat: misalnya akurasi stok minimal 98% selama dua minggu.
7. **Matikan cara lama** setelah syarat tercapai. Paralel tanpa akhir membuat orang memilih yang lama.
8. **Tinjau sebulan kemudian.** Apa yang tidak dipakai, apa yang kurang?

Tunjuk satu **pemilik sistem** (system owner) yang menjawab pertanyaan, memperbarui data induk, dan memeriksa kualitas data. Bagikan keterampilannya ke orang kedua, supaya kamu tidak menciptakan orang kunci baru, risiko yang dibahas di OPS1 bab 2.

### Keterlibatan ayahmu dan karyawan

Ajak sejak rancangan lembar. Tunjukkan manfaat bagi mereka: tidak perlu ditanya berkali-kali, tidak disalahkan atas selisih yang bukan salahnya. Jangan memulai dengan sistem yang terasa seperti alat pengawasan. Bab 9 membahas pengelolaan perubahan lebih dalam.

### Memindahkan data lama

Saat pindah dari spreadsheet ke sistem baru, pisahkan tiga jenis data. Data induk dibersihkan lalu diimpor. Saldo awal diambil dari opname pada hari pindah. Riwayat transaksi lama tidak selalu perlu diimpor; sering lebih aman disimpan sebagai arsip yang bisa dibaca.

Sebelum impor, uji dengan sepuluh baris. Cocokkan jumlah baris dan total angka antara sumber dan tujuan. Siapkan rencana mundur: kalau dalam sekian hari sistem baru tidak bisa menghasilkan daftar pesanan dan stok yang benar, kembali ke cara lama dengan data yang tersimpan, perbaiki, lalu coba lagi. Jangan memilih tanggal pindah di musim ramai.

### Biaya waktu yang sering dilupakan

Hitung juga menit yang dipakai untuk mencatat. Ilustrasi terpisah: kalau pencatatan memakan 20 menit sehari, dalam 25 hari kerja itu sekitar 8,3 jam per bulan. Waktu itu layak dikeluarkan bila mencegah, misalnya, satu kali bahan habis mendadak atau satu pesanan salah janji. Kalau pencatatan memakan dua jam sehari, rancangannya perlu disederhanakan.

### Contoh rencana enam minggu

Rencana berikut ilustrasi terpisah, untuk pabrik dengan tiga sampai empat orang. Sesuaikan dengan ritme produksimu.

| Minggu | Pekerjaan | Syarat lanjut |
|---|---|---|
| 1 | Daftar pertanyaan, peta alur, sepakati kode dan satuan | Daftar disetujui pemilik |
| 2 | Uji lembar batch kertas pada tiga sampai lima batch | Kolom kosong rata-rata kurang dari satu per lembar |
| 3 | Bangun tab induk dan mutasi, hitung fisik saldo awal | Saldo awal tercatat dan diparaf |
| 4 | Jalankan pencatatan harian, pesanan lewat tab Pesanan | Input paling lambat besok pagi |
| 5 | Tambahkan tab Stok dan Dashboard, rapat Jumat pertama | Angka cocok dengan hitung sampel |
| 6 | Opname, hitung akurasi, putuskan revisi | Akurasi sesuai batas yang disepakati |

Jangan menambah fitur selama enam minggu ini. Semua usul perbaikan dicatat di satu daftar, lalu dipilih pada akhir minggu keenam.

### Siapa boleh melakukan apa

Tulis matriks akses sederhana sebelum membuat akun.

| Peran | Mutasi dan batch | Pesanan | Resep dan BOM | Harga beli |
|---|---|---|---|---|
| Pemilik | Lihat | Lihat | Ubah | Lihat |
| Penerus | Ubah | Ubah | Ubah | Ubah |
| Admin produksi | Tambah | Lihat | Lihat bagian yang dipakai | Tidak |
| Penjualan | Tidak | Tambah dan ubah | Tidak | Tidak |

Peran "tambah" berarti boleh memasukkan baris baru tetapi tidak menghapus yang lama. Di spreadsheet, pembatasan sehalus ini tidak selalu bisa diterapkan; kalau resep sangat sensitif, simpan di berkas terpisah dengan akses terbatas.

### Menghubungkan ke pembukuan

Catatan pabrik dan catatan keuangan harus bicara bahasa yang sama. Penerimaan bahan menambah persediaan dan, bila tempo, utang usaha. Pengiriman ke pelanggan menjadi pendapatan dan harga pokok penjualan. Gunakan nomor nota dan nomor pesanan yang sama di kedua tempat, supaya akhir bulan bisa dicocokkan. Aturan pencatatan mengikuti C01, dan untuk pajak cek aturan terbaru; sistem pabrik tidak menggantikan pembukuan.

Pencocokan bulanan cukup sederhana: total nilai penerimaan bahan di mutasi dibandingkan dengan total nota pembelian di pembukuan, dan total pengiriman dibandingkan dengan total tagihan. Selisih berarti ada peristiwa yang dicatat di satu tempat saja, misalnya barang sudah diterima tetapi notanya belum sampai ke pembukuan.

## 6.11 Akses, Cadangan, dan Data Pribadi

Data pabrik berisi resep, harga beli, dan kontak pelanggan. Perlakukan sebagai aset.

- **Hak akses minimum**: tiap orang hanya melihat dan mengubah yang perlu. Resep tidak perlu dibuka semua orang.
- **Akun pribadi**, bukan satu kata sandi bersama. Aktifkan verifikasi dua langkah.
- **Cadangan (backup)**: ikuti pola sederhana 3-2-1, yaitu tiga salinan, dua jenis media, satu di lokasi lain. Uji pemulihan, karena cadangan yang tidak pernah dipulihkan belum terbukti.
- **Rencana saat listrik atau internet mati**: lembar kertas siap, lalu data dimasukkan kemudian.
- **Data pribadi pelanggan**: kumpulkan seperlunya. Indonesia memiliki undang-undang pelindungan data pribadi, dan ketentuan pelaksanaannya bisa berubah, jadi cek aturan terbaru atau tanyakan ahli hukum.
- **Saat orang keluar**: cabut akses hari itu juga.

## 6.12 Studi Kasus

### Kasus 1: Aplikasi yang ditinggalkan (fiktif)

Sebuah usaha kerajinan membeli aplikasi stok lengkap. Minggu pertama semua semangat. Bulan kedua, karyawan hanya mengisi penerimaan bahan, sedangkan pemakaian dicatat "nanti". Dalam tiga bulan saldo di aplikasi jauh dari kenyataan, pemilik berhenti percaya, lalu kembali bertanya lisan.

Akar masalahnya bukan aplikasi. Mengisi pemakaian butuh sepuluh langkah di ponsel saat tangan sibuk, dan tidak ada yang memeriksa. Perbaikannya: lembar batch di kertas, satu orang memasukkan tiap sore, dan rapat singkat membahas selisih.

Pertanyaan: apa yang akan kamu ukur untuk tahu apakah sistem benar-benar dipakai?

### Kasus 2: Pesanan yang dijanjikan dua kali (fiktif, ilustrasi terpisah)

Menjelang hari raya, Pelita Jaya punya stok 500 batang LP-80. Toko A sudah memesan 320. Lalu Toko B memesan 250, dan bagian penjualan mengiyakan karena "stok masih 500". Kekurangannya baru ketahuan saat pengemasan.

Dengan tersedia untuk dijanjikan (500 - 320 = 180), pesanan B seharusnya dijawab: 180 sekarang, 70 sisanya setelah batch berikutnya, dengan tanggal realistis. Sistemnya cukup satu kolom rumus, asal pesanan dicatat sebelum dijawab.

### Kasus 3: Studio Kanvas membuat aplikasi untuk pabrik (fiktif, ilustrasi terpisah)

Studio Kanvas menawarkan membangun sistem lengkap dalam tiga bulan. Setelah diskusi, lingkup dipersempit menjadi satu formulir batch dan satu tampilan stok. Sisanya tetap di spreadsheet. Setelah dua bulan pemakaian, baru diputuskan fungsi berikutnya. Pelajarannya: membangun sedikit yang dipakai lebih bernilai daripada membangun banyak yang dikira akan dipakai.

### Kasus 4: Saat berkas hilang (fiktif)

Sebuah usaha keluarga menyimpan seluruh stok dan pesanan di satu laptop. Laptop itu rusak seminggu sebelum musim ramai. Salinan terakhir ternyata berumur empat bulan. Mereka menyusun ulang pesanan dari percakapan pesan singkat dan ingatan, dan dua pelanggan terlewat.

Pertanyaan diskusi: cadangan apa yang seharusnya ada, siapa yang memeriksanya, dan berapa lama data boleh hilang menurut kebutuhan usaha ini? Tulis jawabanmu sebagai tiga baris kebijakan yang bisa ditempel di dinding.

### Periksa dirimu sebelum lanjut

1. Bisakah kamu menjelaskan alur dari pesanan sampai pembayaran tanpa melihat catatan?
2. Apa beda data induk dan transaksi, dengan contoh dari pabrik?
3. Jika stok di layar dan di gudang berbeda, apa tiga hal pertama yang kamu periksa?
4. Siapa pemilik sistem, dan siapa cadangannya?

### Pertanyaan yang sering muncul

**"Apakah harus pakai barcode?"** Tidak di awal. Kode batch yang ditulis jelas di kardus sudah cukup. Barcode berguna kalau jumlah unit dan salah ketik sudah menjadi masalah nyata.

**"Apakah AI bisa mengisi datanya?"** Alat berbasis AI bisa membantu membaca foto lembar atau merangkum pesanan, tetapi hasilnya harus diperiksa orang, terutama angka. Kemampuan, harga, dan syarat penggunaan data alat semacam ini cepat berubah, jadi cek yang terbaru, dan jangan mengunggah resep atau data pelanggan ke layanan yang belum kamu pahami ketentuannya.

**"Bagaimana kalau Ayah tidak mau melihat layar?"** Cetak ringkasan satu halaman tiap Jumat. Yang penting keputusan memakai data, bukan bentuk tampilannya.

**"Berapa lama sampai data bisa dipercaya?"** Tidak ada angka pasti. Ukur akurasi stok dan ketepatan input dari waktu ke waktu; kepercayaan mengikuti bukti itu.

### Tanda bahwa sistemmu berjalan

Setelah dua atau tiga bulan, periksa perilaku, bukan hanya isi berkas. Apakah ayahmu atau karyawan mulai bertanya "coba lihat catatannya" sebelum menebak? Apakah pesanan baru dijawab setelah melihat angka tersedia? Apakah bahan dipesan karena sistem menandainya, bukan karena tiba-tiba habis? Apakah pekerjaan tetap jalan saat pemilik sistem libur? Apakah ada minimal satu keputusan bulan ini yang berubah karena data?

Kalau jawabannya kebanyakan "belum", jangan langsung menambah fitur. Tanyakan data mana yang tidak dipakai, lalu buang, dan data mana yang dibutuhkan tetapi terlambat, lalu percepat. Sistem yang baik biasanya menjadi lebih sederhana pada revisi pertama, bukan lebih rumit.

## Kesalahan Umum

**1. Memilih aplikasi sebelum tahu pertanyaan yang harus dijawab.**

**2. Mencatat terlalu banyak data.** Orang lelah lalu mengisi asal.

**3. Mengetik saldo langsung.** Jejak perubahan hilang.

**4. Mengurangi stok dari teori BOM saja.** Pemborosan nyata tidak terlihat.

**5. Tidak ada pemilik sistem.** Data induk membusuk.

**6. Menjalankan dua cara selamanya.**

**7. Menganggap cadangan sudah ada tanpa pernah diuji.**

**8. Memakai data untuk menghukum.** Orang akan mengubah data, bukan proses.

**9. Melupakan jalan keluar dari vendor.**

## Rangkuman

- Sistem informasi adalah kesepakatan tentang data, orang, waktu, dan keputusan; teknologi hanya alatnya.
- Tiga catatan inti: produksi (per batch), stok (mutasi), dan pesanan (status).
- Pisahkan data induk dan transaksi; hitung saldo dari mutasi; koreksi dengan baris baru.
- Mulai dari kertas dan uji pada pengisinya, lalu spreadsheet dengan validasi dan penguncian.
- Rekonsiliasi rutin membuat data bisa dipercaya.
- Pindah ke ERP ringan hanya bila tandanya muncul; nilai biaya total dan kemampuan ekspor data.
- Implementasi bertahap, paralel terbatas, ada pemilik sistem, cadangan teruji, dan akses terbatas.

## Glosarium

| Istilah | Arti |
|---|---|
| Information system | Kesepakatan dan alat untuk mencatat, menyimpan, dan memakai data |
| Master data | Data induk yang jarang berubah dan dirujuk transaksi |
| Transaction data | Catatan peristiwa yang terus bertambah |
| Mutasi | Perubahan stok: masuk, keluar, koreksi |
| Reconciliation | Mencocokkan dua sumber dan menyelidiki selisih |
| Available-to-promise | Stok yang belum terikat pesanan |
| On-time delivery | Persentase pesanan dikirim sesuai janji |
| Dashboard | Ringkasan beberapa angka untuk tindakan |
| ERP | Perangkat lunak terintegrasi untuk sumber daya usaha |
| Data validation | Pembatasan isian agar sesuai daftar atau format |
| Vendor lock-in | Sulit pindah dari satu penyedia |
| System owner | Penanggung jawab kualitas dan aturan sistem |

## Soal Latihan

### A. Konsep

1. Mengapa selembar kertas yang diisi disiplin bisa disebut sistem informasi, sedangkan aplikasi yang tidak diisi tidak?
2. Mengapa saldo stok sebaiknya dihitung dari mutasi dan bukan diketik?
3. Apa bahaya mengurangi stok hanya berdasarkan BOM?
4. Sebutkan tiga tanda spreadsheet tidak lagi cukup.
5. Mengapa ekspor data harus ditanyakan sebelum membeli perangkat lunak?

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah.

**B1.** Saldo awal parafin 40,00 kg, diterima 100,00 kg, lalu dipakai tiga batch masing-masing 16,18 kg. Hitung saldo catatan. Hitung fisik 88,90 kg. Berapa selisih, persentasenya, akurasi stok, dan nilai rupiahnya pada Rp 22.000 per kg?

**B2.** Stok jadi 500 batang, pesanan dikonfirmasi belum dikirim 320 batang, pesanan baru 250 batang. Tingkat gagal 5%. Berapa yang bisa dijanjikan sekarang, berapa kekurangannya, dan minimal berapa batang harus dibuat untuk menutupnya?

**B3.** Aplikasi A: biaya pasang Rp 2.000.000 dan langganan Rp 250.000 per bulan. Sistem B buatan sendiri: biaya pembuatan Rp 18.000.000 dan pemeliharaan Rp 150.000 per bulan. Bandingkan biaya 3 tahun tanpa diskonto. Apa yang belum masuk perbandingan ini?

**B4.** Rancang kolom tab Mutasi dan tulis rumus saldo untuk kode di sel A2 pada tab Stok, serta rumus status "PESAN" bila saldo tidak lebih dari batas minimum di C2.

### C. Kasus

**C1.** Karyawan senior menolak mengisi lembar batch karena "sudah hafal". Susun pendekatanmu.

**C2.** Kamu menemukan selisih pewarna yang berulang pada satu operator. Apa yang kamu lakukan sebelum menyimpulkan apa pun?

## Tugas Lapangan: Sistem Minimum Dua Minggu

1. Tulis lima pertanyaan yang paling sering diajukan di pabrik dan tidak bisa dijawab cepat.
2. Rancang lembar batch satu halaman, lalu minta seorang karyawan mengisinya pada tiga batch.
3. Buat spreadsheet dengan tab Induk, Mutasi, Batch, dan Pesanan.
4. Lakukan hitung fisik untuk saldo awal tiga bahan utama.
5. Jalankan dua minggu, lalu opname dan hitung akurasi stok.
6. Tulis satu halaman: apa yang diisi, apa yang tidak, mengapa, dan perubahan versi berikutnya.

Jaga kerahasiaan resep dan data pelanggan. Kirim contoh lembar (angka disamarkan) dan refleksimu kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Kenneth C. Laudon dan Jane P. Laudon, *Management Information Systems*. Pengantar sistem informasi manajemen.
- Thomas H. Davenport, *Mission Critical: Realizing the Promise of Enterprise Systems*. Tentang harapan dan kenyataan sistem terintegrasi.
- Atul Gawande, *The Checklist Manifesto*. Mengapa catatan sederhana yang disiplin bisa sangat berdampak.

Di bab berikutnya kamu akan memutuskan bagian mana yang sebaiknya dikerjakan sendiri dan mana yang dialihkan ke pihak lain.
