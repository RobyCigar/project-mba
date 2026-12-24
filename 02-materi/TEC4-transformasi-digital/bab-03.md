# Bab 3. Sistem Inti: ERP, CRM, dan POS

> TEC4 Transformasi Digital dan Data, bab 3. Bab ini membahas tiga keluarga sistem yang paling sering ditawarkan kepada usaha kecil: apa yang masing-masing catat, bagaimana data mengalir di antaranya, dan bagaimana memilih titik mulai. Kapan spreadsheet tidak lagi cukup, cara membuat scorecard pemilihan, syarat kontrak, dan penerapan tanpa menghentikan pabrik sudah dibahas di OPS4 bab 6. Bab ini tidak mengulangnya. Semua usaha contoh fiktif dan semua angka, termasuk harga perangkat lunak, adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan ERP, CRM, dan POS berdasarkan kejadian bisnis yang dicatatnya, bukan berdasarkan nama di brosur.
2. Menelusuri satu transaksi dari awal sampai akhir dan menyebut catatan apa saja yang berubah.
3. Menentukan sistem mana yang menjadi sumber resmi untuk setiap jenis data.
4. Menilai kesesuaian sebuah perangkat lunak dengan alur kerjamu lewat analisis fit-gap.
5. Memilih satu titik mulai yang paling berdampak, dengan alasan yang bisa dijelaskan kepada pemilik usaha.
6. Menyiapkan data awal, tanggal potong, dan uji terima sebelum sistem dipakai sungguhan.

## Cara Belajar Bab Ini

Siapkan sembilan jam: empat jam membaca sambil menggambar alur di kertas, dua jam soal latihan, tiga jam tugas lapangan. Gambar alurnya dengan tangan. Di usaha kecil, alur yang tidak bisa digambar di satu lembar biasanya belum dipahami oleh siapa pun.

Kalau kamu terbiasa mendelegasikan, bab ini layak kamu kerjakan sendiri dulu. Pertanyaan "data ini milik siapa" dan "kalau dua catatan berbeda, mana yang dipercaya" tidak bisa diserahkan kepada penjual perangkat lunak. Keputusannya milik usaha.

## 3.1 Apa yang Disebut Sistem Inti

**Sistem inti** adalah sistem yang mencatat kejadian bisnis yang membawa akibat: ada uang, barang, janji, atau kewajiban yang berubah. Pesanan dikonfirmasi, bahan diterima, batch selesai, barang dikirim, uang masuk. Kalau catatan itu hilang atau salah, usaha rugi atau bertengkar.

Bandingkan dengan alat bantu seperti grup pesan, kalender pribadi, atau catatan di ponsel. Alat itu berguna untuk berkoordinasi, tetapi tidak dijadikan bukti. Pesan "Bu, besok saya ambil 40 paket ya" baru menjadi kejadian bisnis ketika seseorang mencatatnya sebagai pesanan dengan jumlah, harga, dan tanggal.

Dua ciri membedakan sistem inti:

- **Ada status.** Satu catatan bergerak dari satu keadaan ke keadaan lain, dengan aturan siapa yang boleh memindahkannya.
- **Ada jejak.** Perubahan tidak menghapus sejarah. Koreksi dibuat sebagai catatan baru yang menyebut alasan.

Sistem inti berbeda dari **sistem analitik**. Sistem inti dipakai saat bekerja, baris demi baris. Sistem analitik dipakai untuk melihat pola dari banyak baris, misalnya dashboard. Bab 4 membahas yang kedua. Kesalahan umum adalah membeli tampilan grafik lebih dulu, padahal data dasarnya belum dicatat dengan rapi.

### Tiga nama, tiga pertanyaan

| Sistem | Pertanyaan utama yang dijawab | Kejadian yang dicatat |
|---|---|---|
| POS (point of sale) | Apa yang baru saja dibayar di konter? | Penjualan tunai, pembayaran, retur konter, tutup kas |
| CRM (customer relationship management) | Siapa pelanggan kita dan apa yang sedang berlangsung dengan mereka? | Kontak, percakapan, peluang penjualan, keluhan, janji tindak lanjut |
| ERP (enterprise resource planning) | Apa dampak setiap kejadian pada stok, produksi, dan uang? | Pesanan, pembelian, mutasi stok, produksi, tagihan, jurnal |

Batasnya tidak selalu tegas. Aplikasi kasir modern sering punya daftar pelanggan dan stok sederhana. ERP ringan sering punya modul penjualan yang menyerupai CRM. Jadi jangan bertanya "apakah ini ERP?". Tanyakan "kejadian apa yang dicatat, dan apa yang berubah otomatis setelah dicatat?".

## 3.2 Mulai dari Alur, Bukan Menu

Bab 1 menegaskan bahwa proses mendahului alat. Untuk sistem inti, proses itu bisa diringkas menjadi empat alur. Hampir semua usaha punya keempatnya, sekalipun kecil.

| Alur | Dari | Sampai | Pertanyaan yang sering macet |
|---|---|---|---|
| Pesanan ke kas | Pelanggan memesan | Uang diterima | Siapa tahu pesanan sudah dikirim tetapi belum ditagih? |
| Beli ke bayar | Kebutuhan bahan | Pemasok dibayar | Apakah barang yang dibayar sama dengan yang diterima? |
| Rencana ke produksi | Permintaan | Barang jadi masuk stok | Cukupkah bahan untuk rencana minggu ini? |
| Catat ke lapor | Transaksi harian | Laporan bulanan | Mengapa angka laporan berbeda dengan kas? |

### Contoh: alur pesanan ke kas di Pelita Jaya

Anggap, sebagai contoh fiktif, Pelita Jaya menerima pesanan lewat pesan singkat. Dina menyalinnya ke buku. Pak Hasan melihat buku itu untuk menyusun produksi. Saat barang diantar, pengantar membawa nota tulisan tangan. Pembayaran dicatat di buku kas kalau diingat.

Gambar alur itu sebagai baris kotak, lalu di setiap panah tulis tiga hal: **apa yang diserahkan, siapa penerimanya, dan di mana dicatat**.

```
Pesan masuk -> Buku pesanan -> Jadwal produksi -> Nota antar -> Buku kas
 (ponsel)      (Dina)          (Pak Hasan)        (pengantar)   (Dina)
```

Dari gambar ini terlihat empat titik ketik ulang. Setiap ketik ulang adalah peluang salah dan tidak ada yang otomatis memberi tahu kalau satu kotak terlewat. Misalnya: nota antar tidak pernah sampai ke Dina, maka piutang tidak tercatat, maka tidak ditagih.

Sebelum melihat aplikasi apa pun, tentukan dulu alur sasaran. Contoh: pesanan dicatat sekali; status "Dikirim" otomatis membuat tagihan; pembayaran menutup tagihan; setiap Jumat muncul daftar yang sudah dikirim tetapi belum dibayar. Kalimat seperti ini adalah **kebutuhan**, dan bisa diuji di aplikasi mana pun.

### Mengamati sebelum menggambar

Alur yang diceritakan sering berbeda dari alur yang dijalankan. Orang menceritakan versi rapi: "semua pesanan saya tulis di buku". Saat diamati, sebagian pesanan hanya tersimpan di pesan suara, dan pesanan pelanggan dekat tidak ditulis sama sekali. Jadi ikuti kejadian nyata selama beberapa hari, dan catat juga jalan pintas serta pengecualian: pesanan mendadak, pelanggan yang membayar dengan barang, pengiriman yang dititipkan.

Jelaskan tujuannya kepada orang yang diamati: mencari tempat kerja yang berulang dan rawan salah, bukan menilai siapa yang lalai. Orang yang merasa diawasi akan menampilkan versi rapi, dan sistem yang dibangun di atas versi itu akan gagal pada minggu pertama. Pengecualian yang sering muncul harus punya tempat di alur sasaran, atau diputuskan untuk dihentikan.

Ukur juga sedikit angka dasar sebelum mengubah apa pun, misalnya jumlah pesanan per minggu, berapa kali data diketik ulang, dan berapa pesanan yang tagihannya terlambat dibuat. Tanpa angka awal, enam bulan kemudian kamu hanya bisa mengandalkan kesan bahwa sistem "membantu". Cukup dua minggu pengukuran dengan lembar sederhana.

### Aturan bisnis yang harus diputuskan manusia

Perangkat lunak memaksa kamu menjawab pertanyaan yang selama ini dibiarkan kabur:

- Kapan sebuah percakapan menjadi pesanan?
- Apakah stok boleh minus?
- Siapa boleh memberi diskon, dan sampai berapa?
- Apa yang terjadi kalau pesanan berubah setelah produksi mulai?
- Apakah retur mengurangi penjualan bulan ini atau bulan pengirimannya?

Kalau tim tidak bisa menjawab, sistem akan menjawab dengan setelan bawaan, dan setelan bawaan itu dibuat untuk usaha orang lain. Tulis keputusan-keputusan ini di satu halaman, beri tanggal, dan sertakan siapa yang menyetujui.

## 3.3 ERP: Satu Kejadian, Banyak Akibat

Nilai utama ERP ada pada satu basis data bersama. Kamu mencatat sebuah kejadian sekali, lalu akibatnya muncul di beberapa tempat tanpa disalin.

Modul yang biasa ada:

| Modul | Isi | Hubungan ke mata kuliah lain |
|---|---|---|
| Penjualan | Penawaran, pesanan, pengiriman, faktur | FIN2 untuk kredit dan penagihan |
| Pembelian | Permintaan beli, pesanan beli, penerimaan, utang | OPS3 untuk pemasok |
| Persediaan | Mutasi, lokasi, opname | OPS3 untuk persediaan |
| Produksi | Daftar bahan (BOM), perintah produksi, hasil | OPS4 bab 1 untuk biaya batch |
| Keuangan | Jurnal, buku besar, kas dan bank | C01 untuk dasar akuntansi |

Kamu tidak wajib mengaktifkan semuanya. Modul yang tidak diisi dengan disiplin lebih berbahaya daripada tidak dipakai, karena angkanya terlihat resmi padahal kosong.

### Satu pengiriman, empat perubahan

Contoh ilustrasi: 40 paket lilin dikirim ke sebuah toko. Harga jual Rp30.000 per paket, biaya produksi per paket Rp18.000, belum dibayar.

```
Nilai penjualan = 40 x 30.000 = 1.200.000
Harga pokok     = 40 x 18.000 =   720.000
Laba kotor      = 1.200.000 - 720.000 = 480.000
```

Ketika Dina menekan "Dikirim" di ERP yang disiapkan benar, yang berubah:

| Catatan | Perubahan |
|---|---|
| Stok barang jadi | Berkurang 40 paket |
| Pesanan | Status menjadi Dikirim |
| Piutang toko | Bertambah Rp1.200.000 |
| Jurnal | Penjualan 1.200.000 dan harga pokok 720.000 tercatat |

Satu ketukan menggantikan tiga atau empat salinan manual. Tetapi ada sisi lain: satu kesalahan juga menyebar ke empat tempat. Kalau jumlah dikirim diisi 400, stok, piutang, penjualan, dan laba semuanya salah sekaligus. Karena itu ERP membutuhkan aturan pencegahan, misalnya peringatan kalau jumlah kirim melebihi jumlah pesanan, dan koreksi lewat dokumen pembalik, bukan menghapus.

Kapan penjualan diakui secara akuntansi dan bagaimana pajaknya diperlakukan bergantung pada kebijakan dan aturan yang berlaku. Cek yang terbaru dengan orang yang paham akuntansi atau pajak sebelum mengunci setelan jurnal.

### Beli ke bayar dan pencocokan tiga arah

Di alur pembelian, ERP biasanya menyediakan **pencocokan tiga arah**: pesanan beli, bukti terima barang, dan tagihan pemasok harus sesuai sebelum dibayar.

Ilustrasi: kamu memesan 100 kg bahan dengan harga Rp20.000 per kg. Yang diterima 96 kg. Tagihan pemasok menyebut 100 kg.

```
Tagihan          = 100 x 20.000 = 2.000.000
Sesuai diterima  =  96 x 20.000 = 1.920.000
Selisih          =  4 x 20.000  =    80.000
```

Sistem tidak tahu mana yang benar. Ia hanya menahan pembayaran dan memunculkan selisih, lalu manusia memeriksa: apakah timbangan salah, ada yang tertinggal, atau tagihan keliru. Manfaatnya ada pada pemaksaan jeda sebelum uang keluar. Kontrol ini hanya bekerja kalau penerimaan barang benar-benar ditimbang atau dihitung oleh orang yang menerima, bukan disalin dari tagihan.

### Produksi dan rahasia takaran

Modul produksi meminta **BOM** (bill of materials), daftar bahan per produk. Di Pelita Jaya, takaran dan pengetahuan proses dipegang Pak Hasan dan diperlakukan sebagai rahasia. Jangan memasukkan takaran ke sistem sebelum ada jawaban tertulis atas tiga pertanyaan: siapa boleh melihat, siapa boleh mengubah, dan di mana salinannya disimpan.

Ada jalan bertahap. Sistem bisa hanya mencatat pemakaian bahan per batch setelah produksi selesai, tanpa menyimpan takaran. Atau takaran disimpan terpisah di dokumen terkunci dan sistem hanya menyimpan kode versinya. Pengambilan keputusannya milik Pak Hasan. Tata kelola akses dibahas lebih dalam di bab 6, dan penulisan resep sebagai dokumen ada di OPS1 bab 5.

## 3.4 CRM: Ingatan Bersama tentang Pelanggan

CRM menyimpan hubungan. Tanpa CRM, ingatan tentang pelanggan tersebar di kepala dan ponsel masing-masing orang. Kalau satu orang sakit, janji tindak lanjutnya ikut hilang.

Unsur dasarnya:

- **Akun**: organisasi atau toko.
- **Kontak**: orang di dalam akun itu.
- **Aktivitas**: percakapan, kunjungan, janji.
- **Peluang**: kemungkinan penjualan dengan nilai, tahap, dan perkiraan tanggal.
- **Kasus**: keluhan atau permintaan bantuan yang punya status.

CRM paling berguna bila penjualan punya jarak waktu antara minat dan pesanan, seperti pada Studio Kanvas yang menawarkan proyek software, atau pada Pelita Jaya yang mengejar pesanan hotel dan acara. Untuk pembeli eceran yang datang, bayar, dan pergi, CRM penuh sering berlebihan.

### Pipeline dan nilai tertimbang

**Pipeline** adalah daftar peluang menurut tahap. Contoh Studio Kanvas, nilai dalam Rp juta:

| Peluang | Tahap | Nilai | Peluang jadi | Nilai tertimbang |
|---|---|---|---|---|
| A | Percakapan awal | 40 | 10% | 4 |
| B | Kebutuhan jelas | 25 | 30% | 7,5 |
| C | Penawaran terkirim | 30 | 50% | 15 |
| D | Menunggu persetujuan | 15 | 80% | 12 |
| Total | | 110 | | 38,5 |

```
Nilai tertimbang = jumlah (nilai x peluang jadi)
                 = 4 + 7,5 + 15 + 12 = 38,5
```

Angka 38,5 bukan janji pendapatan. Persentase per tahap adalah perkiraan sampai dibandingkan dengan riwayat. Setelah enam bulan, hitung berapa peluang yang pernah sampai di "Penawaran terkirim" benar-benar menjadi pesanan. Kalau dari 12 hanya 3, angka yang jujur 25%, bukan 50%.

Perhatikan juga bahwa satu peluang besar bisa menguasai total. Lihat daftarnya, jangan hanya jumlahnya. Untuk tiap peluang, wajibkan satu tindakan berikut dengan tanggal. Peluang tanpa tindakan berikut biasanya sudah mati dan sebaiknya ditutup.

### Data pelanggan adalah titipan

Simpan hanya yang dipakai: nama, cara menghubungi, riwayat pesanan, dan persetujuan untuk dihubungi. Catatan seperti "pemiliknya cerewet" tidak pantas masuk sistem. Bayangkan pelanggan membaca catatan tentang dirinya. Kalau kamu malu, jangan tulis. Kewajiban hukum tentang data pribadi berubah dari waktu ke waktu, jadi cek aturan terbaru sebelum mengumpulkan atau mengirim pesan pemasaran.

### Pesanan ulang dan keluhan di Pelita Jaya

Untuk pabrik, fungsi CRM yang paling terasa sering bukan pipeline, melainkan **pengingat pesanan ulang**. Misalkan sebuah toko biasanya memesan setiap 30 hari (ilustrasi: tiga jarak terakhir 28, 31, dan 31 hari).

```
Rata-rata jarak = (28 + 31 + 31) / 3 = 30 hari
```

Kalau pesanan terakhir tanggal 3, sapaan wajar dikirim beberapa hari sebelum tanggal 2 bulan berikutnya, bukan setelah toko kehabisan barang atau membeli ke tempat lain. Rata-rata dari tiga data masih kasar dan bisa rusak oleh musim, jadi perlakukan sebagai pengingat untuk bertanya, bukan ramalan. Peramalan permintaan dibahas di OPS3 bab 2.

Sapaan harus menghormati pelanggan: kalau mereka meminta tidak dihubungi, catat dan patuhi. Jangan membuat tekanan palsu seperti "stok tinggal sedikit" bila tidak benar.

Keluhan juga masuk CRM sebagai **kasus** dengan status: diterima, diperiksa, ditanggapi, selesai. Simpan kode batch bila ada, supaya keluhan bisa ditelusuri ke produksi (OPS2 membahas penanganan mutu). Satu keluhan yang tercatat dengan batch jauh lebih berguna daripada sepuluh yang hanya diingat sebagai "kemarin ada yang komplain".

## 3.5 POS: Kas di Konter

POS mencatat penjualan pada saat uang berpindah. Fungsinya mencakup harga dan diskon, metode bayar, struk, retur, dan **tutup kas** harian. Kalau Pelita Jaya punya konter di depan pabrik atau membuka lapak di bazar, POS sederhana relevan. Kalau penjualannya seluruhnya pesanan grosir bertempo, POS bukan prioritas.

### Tutup kas sebagai kontrol

Setiap akhir hari, hitung uang fisik dan bandingkan dengan catatan sistem. Ilustrasi:

```
Modal awal laci            =   200.000
Penjualan tunai (sistem)   = 1.350.000
Pengeluaran dari laci      =    75.000
Uang seharusnya            = 200.000 + 1.350.000 - 75.000 = 1.475.000
Uang dihitung              = 1.462.000
Selisih                    =   -13.000
```

Aturan yang masuk akal: selisih dicatat apa adanya dengan keterangan, tidak ditutup dari uang pribadi, dan tidak disamarkan dengan transaksi palsu. Satu selisih kecil bisa salah kembalian. Pola selisih berulang pada jam atau orang tertentu perlu diperiksa dengan adil, tanpa menuduh sebelum ada bukti.

Penjualan nontunai tidak ikut masuk hitungan laci, tetapi dicocokkan dengan laporan penyedia pembayaran dan rekening. Biaya layanan penyedia membuat uang yang masuk rekening lebih kecil daripada penjualan. Catat biayanya sebagai biaya, jangan mengurangi angka penjualan.

### Diskon, retur, dan pembatalan

Tiga tombol ini adalah tempat uang paling mudah bocor, baik karena salah maupun sengaja. Tetapkan aturannya sebelum hari pertama:

- **Diskon** punya pilihan tetap (misalnya diskon paket) dan batas. Diskon di luar itu perlu persetujuan.
- **Retur** merujuk struk asal, menyebut alasan, dan menyatakan apakah barang kembali ke stok jual atau dipisahkan sebagai barang cacat.
- **Pembatalan** tercatat dengan waktu dan pengguna, tidak menghapus struk. Tinjau daftarnya tiap minggu.

Setiap kasir memakai akunnya sendiri. Kalau dua orang berbagi satu akun, selisih tidak bisa ditelusuri dan orang yang jujur ikut dicurigai.

## 3.6 Siapa Pemilik Data: Sistem Acuan

Kalau dua sistem menyimpan nama toko yang sama, mana yang benar saat keduanya berbeda? Jawaban itu harus diputuskan sebelum sistem kedua dipasang. **Sistem acuan** (system of record) adalah tempat resmi sebuah data dibuat dan diubah. Tempat lain hanya membaca salinan.

Contoh matriks untuk Pelita Jaya kalau kelak memakai CRM sederhana, ERP ringan, dan POS:

| Data | Sistem acuan | Boleh membuat | Dibaca oleh |
|---|---|---|---|
| Nama dan alamat toko | CRM | Dina | ERP, POS |
| Daftar produk dan harga | ERP | Dina, disetujui Pak Hasan | POS, CRM |
| Stok | ERP | Pencatat produksi dan gudang | POS |
| Penjualan konter | POS | Kasir | ERP (ringkasan harian) |
| Peluang penjualan | CRM | Dina | Tidak ada |
| Tagihan dan pembayaran | ERP | Dina | CRM (status saja) |

Aturannya sederhana: **satu data, satu tempat diubah**. Kalau alamat toko bisa diubah di tiga tempat, dalam tiga bulan akan ada tiga alamat.

### Kode yang tidak berubah

Setiap pelanggan, produk, dan bahan diberi **kode unik** yang tidak pernah dipakai ulang dan tidak berganti walaupun namanya berubah. Nama "Toko Makmur", "Tk. Makmur", dan "Makmur Jaya" bisa satu toko atau tiga. Kode P-017 tidak ambigu. Tanpa kode, penggabungan data antar sistem berubah menjadi tebak-tebakan, dan bab 4 akan menunjukkan akibatnya.

Pakai pola yang mudah, misalnya P untuk pelanggan, B untuk bahan, J untuk barang jadi, diikuti nomor urut. Jangan menyisipkan arti yang bisa berubah, seperti nama kota, ke dalam kode.

## 3.7 Menghubungkan Sistem Seperlunya

Ada tiga cara data berpindah, dari yang paling sederhana:

1. **Ketik ulang.** Murah dipasang, mahal dipakai, rawan salah.
2. **Ekspor dan impor berkas.** Misalnya ringkasan penjualan POS diunduh lalu dimasukkan ke pembukuan tiap malam. Cukup untuk volume kecil kalau ada orang yang bertanggung jawab.
3. **Integrasi otomatis**, biasanya lewat antarmuka pemrograman (API) atau penghubung bawaan. Cepat, tetapi butuh pemantauan saat gagal.

Untuk memilih, hitung waktunya. Ilustrasi: ketik ulang 25 transaksi per hari, 2 menit per transaksi, 25 hari kerja.

```
Waktu per bulan = 25 x 2 x 25 = 1.250 menit = 20,8 jam
```

Kalau nilai satu jam kerja Rp20.000, biayanya sekitar Rp417.000 per bulan, belum termasuk salah ketik. Integrasi dengan biaya pasang Rp3.000.000 dan biaya Rp100.000 per bulan menghemat:

```
Hemat bersih per bulan = 417.000 - 100.000 = 317.000
Balik modal            = 3.000.000 / 317.000 = sekitar 9,5 bulan
```

Hitungan ini mengandaikan waktu yang dihemat benar-benar terpakai untuk hal lain dan integrasinya tidak sering rusak. Kalau pemeriksaan kegagalan memakan beberapa jam sebulan, kurangi manfaatnya. Perancangan alur kerja otomatis dan integrasi kantor dibahas di bab 5.

Untuk setiap sambungan, tulis empat hal: arah data, seberapa sering, apa yang terjadi kalau gagal, dan siapa yang diberi tahu. Sambungan yang gagal diam-diam lebih berbahaya daripada ketik ulang, karena semua orang mengira datanya lengkap.

## 3.8 Paket Terpadu atau Terbaik per Fungsi

Ada dua pendekatan. **Paket terpadu** berisi banyak modul dari satu penyedia dengan data menyatu. **Terbaik per fungsi** (best of breed) memakai aplikasi berbeda untuk tiap kebutuhan lalu disambungkan.

| Pertimbangan | Paket terpadu | Terbaik per fungsi |
|---|---|---|
| Konsistensi data | Tinggi | Bergantung pada sambungan |
| Kedalaman tiap fungsi | Sering sedang | Sering lebih dalam |
| Beban perawatan | Satu penyedia | Banyak penyedia dan sambungan |
| Ketergantungan | Besar pada satu pihak | Tersebar |
| Memulai bertahap | Bisa, per modul | Mudah, per aplikasi |

Untuk tim 3-4 orang tanpa orang TI, biasanya lebih aman memakai sesedikit mungkin aplikasi. Setiap aplikasi tambahan berarti satu kata sandi, satu tagihan, dan satu tempat data lagi.

### Memilih alur pertama

Jangan memasang tiga sistem sekaligus. Nilai tiap alur dengan skor 1 sampai 5 untuk tiga hal: kerugian kalau salah, frekuensi, dan kesiapan proses (bab 2 memberi cara menilai kesiapan). Kalikan ketiganya sebagai penyaring kasar. Ilustrasi Pelita Jaya:

| Alur | Kerugian | Frekuensi | Kesiapan | Skor |
|---|---|---|---|---|
| Pesanan ke kas | 4 | 5 | 4 | 80 |
| Beli ke bayar | 3 | 2 | 3 | 18 |
| Rencana ke produksi | 4 | 3 | 2 | 24 |
| Catat ke lapor | 3 | 2 | 3 | 18 |

Alur pesanan ke kas menang jauh. Rencana ke produksi juga merugikan kalau salah, tetapi kesiapannya rendah karena takaran dan urutan kerja masih di kepala satu orang. Perbaiki dulu dokumentasinya (OPS1 bab 2 dan 6) sebelum menaruhnya di sistem. Perkalian skor hanya alat bantu diskusi. Kalau dua alur berdekatan, bicarakan alasannya, jangan mengandalkan selisih angka.

## 3.9 Analisis Fit-Gap

Setelah alur dan aturan tertulis, bandingkan dengan kemampuan bawaan aplikasi. Untuk tiap kebutuhan, beri satu status:

- **Fit**: tersedia bawaan.
- **Konfigurasi**: tersedia lewat setelan, tanpa menulis kode.
- **Kustomisasi**: perlu pengembangan tambahan.
- **Akal-akalan**: bisa diakali manual di luar sistem.
- **Tidak ada**.

Ilustrasi penilaian dua aplikasi fiktif, bobot kebutuhan 3 (wajib), 2 (penting), 1 (bonus). Nilai status: fit 1,0; konfigurasi 0,8; akal-akalan 0,4; kustomisasi 0,3; tidak ada 0.

| Kebutuhan | Bobot | Aplikasi X | Aplikasi Y |
|---|---|---|---|
| Tagihan otomatis dari pengiriman | 3 | Fit (1,0) | Konfigurasi (0,8) |
| Kode batch bisa ditelusuri | 3 | Kustomisasi (0,3) | Fit (1,0) |
| Daftar kirim belum dibayar | 2 | Fit (1,0) | Konfigurasi (0,8) |
| Ekspor seluruh data | 3 | Fit (1,0) | Akal-akalan (0,4) |
| Pesan otomatis ke pelanggan | 1 | Konfigurasi (0,8) | Tidak ada (0) |

```
Total bobot = 3 + 3 + 2 + 3 + 1 = 12
X = 3x1,0 + 3x0,3 + 2x1,0 + 3x1,0 + 1x0,8 = 9,7  -> 9,7/12 = 80,8%
Y = 3x0,8 + 3x1,0 + 2x0,8 + 3x0,4 + 1x0   = 8,2  -> 8,2/12 = 68,3%
```

Skor X lebih tinggi, tetapi X lemah pada kebutuhan wajib (kode batch) dan Y lemah pada kebutuhan wajib lain (ekspor). Rata-rata bisa menyembunyikan penghalang. Karena itu tetapkan **syarat gugur** lebih dulu: kebutuhan wajib di bawah 0,8 harus punya penyelesaian nyata dengan biaya dan penanggung jawab, atau aplikasi ditolak. Pada contoh ini keduanya belum lolos, dan jawaban yang jujur adalah bertanya lagi ke penyedia atau mencari pilihan ketiga.

### Konfigurasi, kustomisasi, dan mengubah proses

Saat ada celah, pilihannya tiga: ubah setelan, bangun tambahan, atau ubah cara kerja. Tanyakan: apakah cara kerja kita ini memang keunggulan, atau sekadar kebiasaan? Untuk hal umum seperti faktur dan kas, biasanya lebih murah mengikuti cara bawaan aplikasi. Untuk hal yang membedakan usaha, misalnya pelayanan warna khusus, kustomisasi bisa layak.

Setiap kustomisasi punya biaya berulang: harus diuji ulang tiap aplikasi diperbarui dan dipahami orang yang mungkin pergi. Catat setiap kustomisasi di satu daftar: tujuan, pembuat, cara mematikan.

## 3.10 Data Awal, Tanggal Potong, dan Uji Terima

Sistem baru kosong. Ia perlu **data induk** (pelanggan, produk, bahan) dan **saldo awal** (stok, piutang, utang, kas) pada satu **tanggal potong**. Semua kejadian sebelum tanggal itu tetap di catatan lama; semua sesudahnya di sistem baru.

Langkah:

1. Bersihkan data induk. Gabungkan duplikat, beri kode, buang yang sudah tidak aktif ke arsip.
2. Hitung stok fisik pada tanggal potong. Jangan menyalin angka buku.
3. Cocokkan piutang dan utang dengan bukti, misalnya konfirmasi ke toko terbesar.
4. Masukkan saldo awal, lalu cetak ringkasannya.
5. Bandingkan ringkasan dengan sumber. Selisih harus dijelaskan, bukan dipaksa sama.

Ilustrasi pemeriksaan: daftar lama mencatat piutang Rp18,4 juta dari 23 nota. Setelah dicek, ada satu nota yang sudah dibayar (Rp1,2 juta) tetapi belum dicoret, dan satu nota belum tercatat (Rp0,6 juta).

```
Saldo awal benar = 18,4 - 1,2 + 0,6 = 17,8 juta
Jumlah nota      = 23 - 1 + 1 = 23
```

Jumlah nota tetap 23, tetapi totalnya berbeda. Karena itu periksa total dan rincian, bukan salah satu saja.

### Uji terima dengan skenario

Sebelum dipakai sungguhan, jalankan skenario dengan data karangan sampai selesai: pesanan normal, pesanan yang dibatalkan, kirim sebagian, retur, pembayaran sebagian, bahan datang kurang, koreksi stok. Catat hasil yang diharapkan sebelum menjalankan. Kalau hasil sistem berbeda, cari sebabnya, jangan menyesuaikan harapan.

Tentukan juga **jalan mundur**: kalau minggu pertama kacau, apa yang dipakai? Menjalankan catatan lama berdampingan selama masa pendek membantu, tetapi dua kali mengisi melelahkan, jadi tetapkan tanggal akhirnya. Rincian penerapan bertahap ada di OPS4 bab 6, sedangkan pelatihan dan penolakan pengguna dibahas di bab 7.

## 3.11 Biaya Tiga Tahun Secara Ringkas

Harga berlangganan yang tampil di iklan hanya sebagian. Ilustrasi dua pilihan, Rp:

| Pos (3 tahun) | Aplikasi kasir dan stok | ERP ringan |
|---|---|---|
| Langganan | 36 x 150.000 = 5.400.000 | 36 x 600.000 = 21.600.000 |
| Pasang dan data awal | 1.000.000 | 8.000.000 |
| Pelatihan | 500.000 | 4.000.000 |
| Perangkat | 3.000.000 | 5.000.000 |
| Total | 9.900.000 | 38.600.000 |

Selisihnya Rp28.700.000 selama tiga tahun, atau sekitar Rp797.000 per bulan. Pertanyaannya bukan "mana yang lebih lengkap", melainkan "apakah fungsi tambahan itu menghasilkan atau menghemat lebih dari Rp797.000 per bulan, dengan orang yang tersedia untuk menjalankannya?". Waktu kalian sendiri juga biaya, walaupun tidak keluar sebagai uang. Perhitungan investasi dan ROI yang lebih lengkap ada di bab 8. Cek harga terbaru langsung ke penyedia.

## 3.12 Peran Studio Kanvas

Studio Kanvas bisa membantu memetakan alur, menyiapkan data, menyambungkan aplikasi, dan melatih. Tetapi kedekatan keluarga bukan alasan melewati kesepakatan. Tulis:

- Lingkup: alur mana, sampai mana, apa yang tidak termasuk.
- Kepemilikan: akun utama, data, dan berkas atas nama Pelita Jaya, bukan atas akun pribadi Raka, Sinta, atau Bayu.
- Akses: hak terbatas, diberikan saat perlu, dicabut sesudahnya.
- Rahasia: takaran tidak ikut disalin ke laptop, grup pesan, atau layanan daring tanpa izin Pak Hasan. Data contoh untuk uji dikarang.
- Serah terima: dokumen satu halaman tentang cara ekspor, cadangan, dan siapa dihubungi.

Ujinya: kalau Studio Kanvas berhenti membantu besok, apakah Dina masih bisa masuk, mengekspor data, dan meminta bantuan pihak lain? Kalau tidak, pabrik tidak memiliki sistemnya.

## 3.13 Contoh Terpandu: Satu Pesanan dari Awal sampai Akhir

Contoh ini menyatukan bagian sebelumnya. Semuanya ilustrasi. Sebuah toko fiktif, Toko Sinar, meminta 150 paket lilin seharga Rp30.000 per paket, diantar hari Jumat depan, dengan tempo 14 hari.

### Langkah 1: pesan masuk

Permintaan lewat pesan singkat belum menjadi pesanan. Dina mencatat peluang atau pertanyaan di CRM atau, untuk usaha sekecil ini, di daftar permintaan. Ia memeriksa kode toko (P-004), syarat tempo yang berlaku, dan apakah ada tagihan lewat jatuh tempo.

```
Nilai pesanan = 150 x 30.000 = 4.500.000
```

Misalkan batas kredit toko ini Rp6.000.000 dan saldo belum dibayar Rp2.000.000. Ruang yang tersisa Rp4.000.000, sedangkan pesanan Rp4.500.000. Sistem yang disetel benar akan menahan konfirmasi dan memunculkan peringatan. Keputusannya tetap pada manusia: minta uang muka Rp500.000, minta pelunasan sebagian dulu, atau Pak Hasan menyetujui pengecualian dengan alasan tertulis. Cara menetapkan batasnya sendiri dibahas di FIN2 bab 3.

### Langkah 2: cek barang

Misalkan stok barang jadi 90 paket dan 30 di antaranya sudah dijanjikan ke pesanan lain.

```
Stok fisik            = 90
Sudah dipesan         = 30
Tersedia untuk dijual = 90 - 30 = 60
Harus diproduksi      = 150 - 60 = 90
```

Angka "90 paket di rak" menyesatkan kalau sebagian sudah milik pesanan lain. Karena itu cari fitur **reservasi stok**: barang dipesan ditandai tanpa dikeluarkan dari rak. Kalau aplikasi tidak punya, minimal ada daftar pesanan terbuka yang dibandingkan dengan stok setiap pagi.

### Langkah 3: produksi

Kebutuhan 90 paket menjadi perintah produksi. Sistem hanya perlu tahu jumlah, tanggal, dan batch yang dipakai. Jadwal dan urutan tetap diputuskan orang yang memahami proses; cara menyusunnya ada di OPS3 bab 6. Setelah selesai, hasil bagus masuk stok dan pemakaian bahan dicatat per batch. Kalau dari 96 paket yang dikerjakan hanya 90 lolos, angka gagal 6 paket harus tercatat, bukan hilang.

```
Lolos = 90 / 96 = 93,75%
```

### Langkah 4: kirim dan tagih

Jumat, pengantar membawa surat jalan bernomor yang merujuk pesanan. Toko menandatangani. Status berubah menjadi Dikirim, stok berkurang 150 paket, tagihan Rp4.500.000 terbit dengan jatuh tempo 14 hari kemudian. Kalau toko hanya menerima 140 karena 10 penyok, catat penerimaan 140 dan retur 10 sebagai dokumen tersendiri.

```
Tagihan bersih = 140 x 30.000 = 4.200.000
```

Jangan mengubah angka surat jalan yang sudah ditandatangani. Buat catatan kredit atau retur yang menyebut nomor surat jalan.

### Langkah 5: uang masuk dan penutupan

Toko membayar Rp2.000.000 pada hari ke-10. Sisa Rp2.200.000 tetap terbuka. Pembayaran harus menunjuk tagihan tertentu; uang yang "masuk dari Toko Sinar" tanpa tujuan akan membuat saldo tagihan dan saldo kas sulit dicocokkan.

Lihat hasil akhirnya: satu pesanan menghasilkan pesanan, reservasi, perintah produksi, mutasi bahan, mutasi barang jadi, surat jalan, tagihan, catatan retur, dan penerimaan uang. Semua saling merujuk dengan nomor. Itulah yang dibeli ketika orang berkata "ERP": kemampuan menjawab "apa yang terjadi dengan pesanan ini?" tanpa membuka lima buku.

Kalau kamu belum siap dengan perangkat lunak, rantai yang sama bisa dibuat di spreadsheet dengan nomor pesanan sebagai penghubung. Yang tidak boleh dilewati adalah nomornya dan statusnya.

## 3.14 Status, Hak Akses, dan Saat Sistem Mati

### Status harus punya pintu

Setiap status perlu aturan siapa boleh memindahkannya. Contoh:

| Dari | Ke | Siapa | Syarat |
|---|---|---|---|
| Draf | Dikonfirmasi | Dina | Batas kredit dan stok dicek |
| Dikonfirmasi | Dibatalkan | Pak Hasan | Alasan tertulis |
| Dikonfirmasi | Dikirim | Pencatat gudang | Surat jalan bertanda tangan |
| Dikirim | Lunas | Dina | Uang tercatat di kas atau bank |

Orang yang mengirim barang sebaiknya tidak juga menghapus tagihan. Di tim 3-4 orang pemisahan tidak bisa sempurna, jadi pakai pengganti: pemilik meninjau daftar pembatalan, koreksi stok, dan diskon tiap minggu.

### Rencana saat listrik, internet, atau aplikasi bermasalah

Tanyakan ke penyedia: apakah bisa dipakai tanpa internet, kapan data tersinkron, dan apa yang terjadi bila dua perangkat mengubah catatan yang sama saat terputus. Lalu siapkan cara cadangan:

- Nota kertas bernomor untuk penjualan konter.
- Daftar pesanan terbuka yang dicetak tiap Senin.
- Siapa memasukkan data setelah sistem hidup, paling lambat kapan.
- Cara memastikan tidak ada nota terlewat: periksa urutan nomor.

Uji rencana ini sekali sebelum benar-benar dibutuhkan. Matikan internet selama satu jam dalam masa coba dan amati apa yang terjadi. Cadangan data dan pemulihannya dibahas lebih lanjut di bab 6.

### Pertanyaan demo yang mengungkap

Minta penjual melakukan, bukan menjelaskan:

- "Batalkan pesanan yang sebagian sudah dikirim. Apa yang terjadi pada stok dan tagihan?"
- "Tunjukkan siapa yang mengubah harga produk ini kemarin."
- "Ekspor semua pesanan, barisnya, dan pelanggan menjadi berkas yang bisa dibuka."
- "Catat retur setelah tagihan lunas."
- "Tambahkan pengguna yang hanya boleh melihat stok, tanpa harga dan tanpa BOM."

Jawaban "bisa dikustomisasi" untuk kebutuhan dasar adalah tanda celah. Catat jawaban beserta tanggal dan nama orang yang menjawab, lalu minta dituangkan dalam penawaran tertulis.

## 3.15 Studi Kasus

### Kasus 1: Pesanan yang dicatat tiga kali

Studio Kanvas memakai lembar peluang di spreadsheet, aplikasi faktur, dan daftar tugas. Saat klien setuju, Sinta menyalin nama dan nilai ke ketiganya. Suatu kali nilai di faktur (Rp15 juta) berbeda dengan lembar peluang (Rp18 juta) karena lingkup berubah setelah penawaran.

Pemeriksaan menunjukkan tidak ada keputusan tentang data mana yang resmi. Perbaikannya bukan membeli CRM mahal. Tim menetapkan: nilai proyek resmi adalah yang ada di dokumen persetujuan; lembar peluang diperbarui saat persetujuan ditandatangani; faktur dibuat dari dokumen itu; perubahan lingkup dibuat sebagai addendum, bukan mengedit angka lama. Biayanya hampir nol. Kalau volume naik, barulah integrasi dipertimbangkan.

### Kasus 2: Selisih kas yang berulang

Pelita Jaya mencoba POS sederhana di konter. Selama dua minggu selisih kas muncul lima kali, semuanya pada hari Sabtu, antara Rp8.000 dan Rp30.000. Godaannya mencurigai karyawan yang berjaga.

Dina memeriksa struk: hari Sabtu ramai dan diskon paket sering dipotong langsung dari uang yang diterima tanpa dimasukkan ke sistem, karena tombol diskon tidak disiapkan. Jadi sistem mencatat harga penuh, laci menerima lebih sedikit. Perbaikan: buat tombol diskon paket, latih, dan periksa lagi setelah dua minggu. Pelajarannya, selisih sering berasal dari alur yang tidak disiapkan. Tetap periksa dengan bukti, dan simpan kemungkinan lain tanpa mencurigai orang di muka.

### Kasus 3: Tawaran ERP "lengkap"

Seorang penjual menawarkan ERP dengan 14 modul, gratis pemasangan bila langganan tiga tahun dibayar di muka. Ia meminta "resep lengkap" supaya BOM bisa disiapkan.

Ada tiga tanda perlu hati-hati. Pertama, pembayaran tiga tahun di muka mengunci pilihan sebelum ada uji. Kedua, modul yang tidak dibutuhkan menambah beban pelatihan. Ketiga, takaran diminta oleh pihak luar sebelum ada perjanjian kerahasiaan dan aturan akses. Jawaban yang masuk akal: minta masa coba dengan data karangan, tolak pembayaran di muka atau minta syarat pengembalian tertulis, gunakan bahan fiktif untuk uji BOM, dan baru bicarakan takaran setelah aturan akses disetujui Pak Hasan. Kalau penjual menolak menguji tanpa resep asli, itu sendiri informasi yang berguna.

## 3.16 Kesalahan Umum

1. **Membeli sebelum menggambar alur.** Akibatnya proses disesuaikan dengan menu secara kebetulan.
2. **Mengaktifkan semua modul.** Modul kosong tampak resmi dan menyesatkan.
3. **Dua tempat bisa mengubah data yang sama.** Selisih muncul, lalu tidak ada yang tahu yang benar.
4. **Menyalin saldo lama tanpa menghitung.** Sistem baru mewarisi kesalahan dengan tampilan lebih meyakinkan.
5. **Menganggap integrasi otomatis selalu lengkap.** Periksa jumlah baris dan total.
6. **Satu akun dipakai bersama.** Jejak siapa mengubah apa hilang.
7. **Membayar di muka tanpa uji dan tanpa jalan keluar.**
8. **Menyerahkan takaran demi setelan yang cepat.** Rahasia yang sudah tersebar tidak bisa ditarik kembali.

## Rangkuman

Sistem inti mencatat kejadian bisnis yang membawa akibat. POS mencatat uang di konter, CRM mencatat hubungan dan peluang, ERP menghubungkan pesanan, pembelian, stok, produksi, dan keuangan. Pilih berdasarkan alur: pesanan ke kas, beli ke bayar, rencana ke produksi, catat ke lapor. Putuskan aturan bisnis dan sistem acuan sebelum memasang. Beri kode unik yang tidak berubah. Sambungkan sistem seperlunya dan pantau kegagalannya. Nilai aplikasi dengan fit-gap dan syarat gugur, bukan rata-rata saja. Siapkan data awal dengan tanggal potong, hitung fisik, dan uji skenario. Jaga takaran dengan aturan akses sebelum dimasukkan ke mana pun.

## Glosarium

- **Sistem inti**: sistem yang mencatat kejadian bisnis yang berakibat pada uang, barang, atau kewajiban.
- **ERP**: perangkat lunak yang menyatukan penjualan, pembelian, stok, produksi, dan keuangan.
- **CRM**: sistem untuk mengelola pelanggan, aktivitas, dan peluang.
- **POS**: sistem pencatat penjualan dan pembayaran di titik jual.
- **Sistem acuan**: tempat resmi sebuah data dibuat dan diubah.
- **Data induk**: daftar yang jarang berubah, seperti pelanggan, produk, bahan.
- **BOM**: daftar bahan untuk membuat satu produk.
- **Pencocokan tiga arah**: mencocokkan pesanan beli, penerimaan, dan tagihan.
- **Fit-gap**: perbandingan kebutuhan dengan kemampuan aplikasi.
- **Konfigurasi**: mengatur lewat setelan bawaan.
- **Kustomisasi**: pengembangan tambahan di luar setelan.
- **Tanggal potong**: batas antara catatan lama dan baru.
- **Vendor lock-in**: ketergantungan yang membuat pindah penyedia mahal.

## Soal Latihan

### A. Konsep

1. Bedakan pertanyaan utama yang dijawab POS, CRM, dan ERP, masing-masing dengan satu contoh kejadian.
2. Mengapa aturan bisnis harus diputuskan sebelum menyetel perangkat lunak?
3. Apa itu sistem acuan, dan apa akibatnya bila alamat pelanggan bisa diubah di dua tempat?
4. Mengapa skor fit-gap rata-rata tidak cukup untuk memilih aplikasi?
5. Sebutkan tiga hal yang harus disepakati sebelum takaran pabrik dimasukkan ke sistem apa pun.

### B. Hitungan dan Penerapan

6. Sebuah pengiriman berisi 60 paket, harga jual Rp25.000, biaya produksi Rp16.000 per paket, belum dibayar. Hitung penjualan, harga pokok, laba kotor, dan sebutkan catatan yang berubah.
7. Pipeline: peluang A Rp20 juta (20%), B Rp50 juta (40%), C Rp10 juta (75%). Hitung nilai tertimbang. Riwayat menunjukkan peluang pada tahap B hanya jadi 5 dari 20. Hitung ulang dengan angka riwayat.
8. Modal laci Rp300.000, penjualan tunai tercatat Rp2.140.000, pengeluaran dari laci Rp125.000, uang dihitung Rp2.290.000. Berapa selisihnya, dan apa dua hal yang kamu periksa?
9. Ketik ulang 18 transaksi per hari, 3 menit per transaksi, 26 hari per bulan, nilai waktu Rp18.000 per jam. Integrasi berbiaya pasang Rp2.400.000 dan Rp90.000 per bulan. Hitung waktu per bulan, biaya per bulan, hemat bersih, dan balik modal.
10. Aplikasi Z dinilai pada empat kebutuhan: bobot 3 status konfigurasi (0,8), bobot 3 status fit (1,0), bobot 2 status akal-akalan (0,4), bobot 1 status kustomisasi (0,3). Hitung skor persentase, lalu jelaskan apakah ada kebutuhan yang membuatmu ragu.

### C. Kasus

11. Pelita Jaya ingin memasang ERP penuh bulan depan. Kondisinya: tidak ada kode pelanggan, piutang di buku tulis, takaran hanya diingat Pak Hasan, dan hanya Dina yang akan mengoperasikan komputer. Susun usul tahapan enam bulan dengan alasan, termasuk apa yang ditunda.
12. Toko besar pelanggan Pelita Jaya meminta akses langsung ke sistem stok dan jadwal produksi agar bisa memesan sendiri. Nilai untung-rugi, data apa yang boleh dan tidak boleh dibuka, dan syarat yang kamu minta.

## Tugas Lapangan: Peta Alur dan Fit-Gap

Kerjakan tiga sampai empat jam, di pabrik atau di Studio Kanvas.

1. Pilih satu alur dari empat alur di 3.2. Ikuti satu kejadian nyata dari awal sampai akhir. Catat siapa, di mana dicatat, dan berapa kali diketik ulang. Jangan mencatat takaran atau data rahasia; gunakan nama samaran.
2. Tulis lima aturan bisnis yang belum diputuskan, lalu tanyakan kepada pemilik usaha.
3. Buat matriks sistem acuan untuk lima jenis data.
4. Tulis delapan kebutuhan dengan bobot, lalu nilai dua pilihan (boleh spreadsheet sebagai salah satunya).
5. Tulis satu halaman rekomendasi: alur yang diperbaiki pertama, biaya perkiraan, risiko, dan kriteria berhenti.

Selesai bila orang lain bisa membaca halaman itu dan tahu apa yang akan berubah besok Senin.

## Bacaan Lanjutan

- Kenneth C. Laudon dan Jane P. Laudon, *Management Information Systems: Managing the Digital Firm*. Gambaran sistem perusahaan.
- Ellen Monk dan Bret Wagner, *Concepts in Enterprise Resource Planning*. Alur bisnis lintas fungsi.
- Francis Buttle dan Stan Maklan, *Customer Relationship Management: Concepts and Technologies*.
- Jeanne W. Ross, Peter Weill, dan David C. Robertson, *Enterprise Architecture as Strategy*. Mengapa standar proses dan integrasi adalah keputusan bisnis.
