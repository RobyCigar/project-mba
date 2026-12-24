# Bab 4. Sistem dan Proses

> ENT3 Menumbuhkan dan Menskalakan Usaha, bab 4. Perancangan proses, kapasitas, dan bottleneck dibahas di C07; dokumentasi produksi dan keselamatan di OPS1; pengendalian mutu di OPS2. Bab ini menjawab satu pertanyaan: kapan sesuatu perlu dibakukan, seberapa rinci, dan bagaimana caranya supaya benar-benar dipakai. Semua usaha contoh fiktif kecuali disebut lain, dan semua angka adalah **angka ilustrasi (ilustrasi terpisah)**.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan proses, sistem, standar, dan kebiasaan.
2. Memutuskan kapan sebuah pekerjaan perlu dibakukan dengan kriteria yang bisa dihitung.
3. Memetakan proses dari ujung ke ujung dan menemukan titik rawan.
4. Menulis SOP dan daftar periksa yang pendek dan dipakai.
5. Menentukan pemilik proses, ukuran, dan cara memperbarui.
6. Memutuskan kapan mengotomatisasi dan menghitung pengembaliannya.
7. Memperkenalkan pembakuan tanpa mematikan penilaian dan tanpa menimbulkan perlawanan.

## Cara Belajar Bab Ini

Siapkan satu sampai dua minggu. Pilih satu proses nyata yang sering bermasalah sebelum membaca, lalu kerjakan setiap bagian terhadap proses itu. Membaca tentang SOP tanpa menulis satu pun tidak banyak gunanya.

## 4.1 Proses, Sistem, Standar

**Proses** adalah urutan langkah yang mengubah masukan menjadi hasil: pesanan masuk menjadi barang terkirim dan uang diterima.

**Sistem** adalah proses-proses yang saling terhubung beserta orang, alat, data, dan aturan yang menjalankannya.

**Standar** adalah cara terbaik yang diketahui saat ini, dituliskan agar bisa diulang dan diperbaiki.

**Kebiasaan** adalah apa yang sebenarnya dilakukan. Setiap usaha sudah punya proses, ditulis atau tidak. Pertanyaannya bukan "apakah kami punya proses" melainkan "apakah proses itu hasilnya sama bila orangnya berbeda".

### Mengapa pertumbuhan menuntutnya

Pada tim tiga orang, pengetahuan berpindah lewat obrolan. Jumlah jalur komunikasi naik jauh lebih cepat daripada jumlah orang.

```
Jalur = n x (n - 1) / 2
```

| Orang | Jalur |
|---|---|
| 3 | 3 |
| 5 | 10 |
| 9 | 36 |
| 15 | 105 |

Dengan 9 orang, mengandalkan "semua saling tahu" berarti 36 jalur yang harus tetap sinkron. Standar tertulis mengurangi percakapan yang hanya bertujuan mengingatkan cara.

### Manfaat dan biayanya

Manfaat: hasil lebih seragam, orang baru lebih cepat mampu, kesalahan berulang berkurang, usaha tidak bergantung pada satu orang, dan ada titik awal untuk perbaikan.

Biaya: waktu menulis dan memperbarui, kekakuan, dan risiko orang berhenti berpikir. Proses yang dibakukan terlalu dini mengunci cara yang masih salah.

## 4.2 Kapan Perlu Dibakukan

Tidak semua pekerjaan layak ditulis. Lima pertanyaan penyaring:

1. **Seberapa sering?** Harian berbeda dengan sekali setahun.
2. **Seberapa mahal bila salah?** Keselamatan, uang, pelanggan, hukum.
3. **Berapa orang yang melakukannya?** Atau akan melakukannya.
4. **Apakah cara yang baik sudah diketahui?** Kalau masih dicari, catat percobaan, jangan bakukan.
5. **Apa yang terjadi bila orangnya tidak ada?**

### Skor

Beri nilai 1 sampai 5 untuk frekuensi, dampak kesalahan, dan ketergantungan pada orang.

```
Skor = frekuensi x dampak x ketergantungan
```

| Pekerjaan di Pelita Jaya | Frekuensi | Dampak | Ketergantungan | Skor |
|---|---|---|---|---|
| Menakar pewarna | 4 | 5 | 5 | 100 |
| Mematikan dan memeriksa pemanas | 5 | 5 | 2 | 50 |
| Mencatat pesanan | 5 | 3 | 3 | 45 |
| Menagih piutang | 3 | 4 | 3 | 36 |
| Menata ruang pamer | 1 | 1 | 2 | 2 |

Menakar pewarna didahulukan. Menata ruang pamer tidak perlu ditulis. Untuk keselamatan, tulis walaupun skornya tidak tertinggi: satu kejadian bisa tidak bisa diperbaiki.

### Aturan tiga kali

Aturan praktis: saat kamu menjelaskan hal yang sama untuk ketiga kalinya, tulis. Saat kesalahan yang sama terjadi dua kali, periksa prosesnya sebelum orangnya.

### Perhitungan sederhana

```
Nilai per bulan = (jam yang dihemat x upah per jam) + (kesalahan yang dicegah x biaya per kesalahan)
Balik modal     = biaya membuat / nilai per bulan
```

Contoh: membuat lembar takaran butuh 20 jam (Rp 40.000 per jam) dan alat timbang Rp 400.000, total Rp 1.200.000. Perkiraan manfaat: 4 batch gagal per bulan turun menjadi 1, masing-masing Rp 250.000, dan jam bertanya berkurang 6 jam.

```
Nilai per bulan = 6 x 40.000 + 3 x 250.000 = Rp 990.000
Balik modal     = 1.200.000 / 990.000 = sekitar 1,2 bulan
```

Angka kesalahan yang dicegah adalah perkiraan. Catat kejadian sebelum dan sesudah agar bisa diuji.

## 4.3 Memetakan Proses

Sebelum menulis cara, lihat jalannya dari ujung ke ujung.

### Langkah

1. Tentukan awal dan akhir: "pesanan diterima" sampai "uang diterima".
2. Tulis langkah sebagaimana **dilakukan**, bukan sebagaimana seharusnya.
3. Catat siapa, alat, waktu kerja, dan waktu tunggu.
4. Tandai titik keputusan, serah terima, dan tempat kesalahan sering muncul.

### Contoh: pesanan ke uang

| No | Langkah | Siapa | Waktu kerja | Menunggu | Masalah |
|---|---|---|---|---|---|
| 1 | Pesanan lewat chat atau telepon | Siapa saja | 10 menit | - | Tidak tercatat |
| 2 | Cek stok | Dina | 15 menit | 4 jam | Stok dihitung dari ingatan |
| 3 | Produksi bila kurang | Pak Hasan dan karyawan | 6 jam | 2 hari | Warna tidak seragam |
| 4 | Kemas | Karyawan | 1 jam | 1 hari | Jumlah salah |
| 5 | Kirim | Dina | 2 jam | 1 hari | Alamat tidak lengkap |
| 6 | Tagih | Dina | 15 menit | 30 hari | Lupa menagih |

Waktu kerja sekitar 10 jam, tetapi dari pesanan sampai uang lebih dari 34 hari. Sebagian besar waktu adalah **menunggu**. Perbaikan paling berharga mungkin bukan bekerja lebih cepat, melainkan mengurangi tunggu dan serah terima yang hilang.

### Titik rawan

- Serah terima: informasi hilang saat berpindah orang.
- Keputusan tanpa aturan: "lihat nanti".
- Pengetahuan satu orang.
- Data dicatat dua kali.
- Tidak ada tanda bahwa langkah sudah selesai.

## 4.4 Seberapa Rinci

Tiga tingkat dokumen:

| Tingkat | Isi | Untuk |
|---|---|---|
| Prinsip | Tujuan dan batas | Keputusan yang butuh penilaian |
| Daftar periksa | Hal yang tidak boleh terlewat | Orang yang sudah mampu |
| SOP rinci | Langkah, ukuran, foto | Orang baru dan pekerjaan berisiko |

Makin mahal kesalahan dan makin baru orangnya, makin rinci. Menulis SOP 12 halaman untuk menjawab chat akan diabaikan; menulis "hati-hati" untuk menangani lilin panas tidak melindungi siapa pun.

## 4.5 Menulis SOP yang Dipakai

### Susunan satu halaman

1. Nama proses dan tujuan.
2. Kapan dipakai.
3. Bahan, alat, dan perlindungan diri.
4. Langkah bernomor, satu tindakan per langkah.
5. Standar hasil yang bisa diperiksa.
6. Apa yang dilakukan bila tidak normal, dan siapa yang dihubungi.
7. Pemilik, tanggal, versi.

### Contoh ringkas (bukan resep sungguhan)

**SOP-03 Mencatat dan memeriksa satu batch warna** (ilustrasi; angka takaran dan suhu diisi dari hasil pengamatan di pabrik, jangan dikarang)

1. Siapkan lembar batch dan tulis tanggal, produk, dan nama operator.
2. Timbang parafin dan catat berat.
3. Timbang pewarna dengan timbangan yang sama dan catat.
4. Catat suhu saat pewarna dimasukkan.
5. Aduk dan catat lamanya.
6. Tuang satu sampel, biarkan dingin, bandingkan dengan sampel acuan di tempat dan lampu yang sama.
7. Bila beda, jangan lanjutkan batch; panggil penanggung jawab.
8. Tempel label sampel dengan nomor batch.

Butir 4, 5, dan 6 menangkap pengetahuan yang biasanya "terasa saja" bagi yang berpengalaman. Cara menggalinya: amati beberapa batch, catat apa yang dilakukan, lalu tanyakan "bagaimana Bapak tahu sudah pas?".

### Daftar periksa

Atul Gawande dalam *The Checklist Manifesto* menunjukkan bahwa daftar periksa singkat membantu orang ahli menghindari melewatkan langkah penting, termasuk di ruang operasi dan penerbangan. Kuncinya: pendek, dipakai pada saat yang tepat, dan hanya berisi hal yang benar-benar sering terlewat atau mematikan.

Contoh penutupan bengkel:

- Semua pemanas mati dan sudah diperiksa.
- Wadah lilin panas tertutup atau aman.
- Listrik alat tidak terpakai dicabut.
- Jalan keluar tidak terhalang.
- Nama pemeriksa dan jam.

Kewajiban keselamatan kerja dan proteksi kebakaran perlu dikonfirmasi ke aturan terbaru dan pihak berwenang atau ahli.

### Uji dengan orang lain

SOP belum selesai sampai orang yang belum pernah melakukannya bisa mengikutinya dengan pendampingan minimal. Amati tanpa membantu, catat tempat ia berhenti atau bertanya, lalu perbaiki. Itu jauh lebih jujur daripada meminta penulisnya membaca ulang.

### Bentuk

Foto, contoh fisik, warna label, dan video pendek sering lebih berguna daripada paragraf. Tempel di tempat pekerjaan dilakukan, bukan di folder yang tidak pernah dibuka. Simpan versi induk di satu tempat.

## 4.6 Pemilik, Ukuran, dan Pembaruan

Setiap proses penting punya **satu pemilik**: orang yang memastikan proses dijalankan, diperbarui, dan diperbaiki. Pemilik proses tidak harus mengerjakan semua langkah.

### Peran

Matriks **RACI** membantu memperjelas: Responsible (mengerjakan), Accountable (bertanggung jawab akhir, satu orang), Consulted (dimintai pendapat), Informed (diberi tahu).

| Kegiatan | Dina | Pak Hasan | Karyawan |
|---|---|---|---|
| Mencatat pesanan | A | I | R |
| Takaran warna | C | A | R |
| Kirim | A | - | R |
| Menagih | R, A | I | - |

Kalau dua orang sama-sama "A", tidak ada yang benar-benar bertanggung jawab.

### Ukuran

Satu atau dua ukuran per proses: persentase pesanan tercatat di hari yang sama, batch yang diulang, pengiriman tepat waktu, piutang lewat tempo.

### Pembaruan

Standar yang tidak diperbarui menjadi fiksi. Tetapkan: siapa boleh mengusulkan, siapa menyetujui, dan kapan ditinjau (misalnya tiap triwulan atau setelah kejadian). Gunakan siklus **PDCA** (plan, do, check, act), dikaitkan dengan W. Edwards Deming: rencanakan perubahan kecil, coba, periksa hasil, lalu bakukan atau batalkan.

```
Versi: 1.2
Berlaku: 1 Maret
Perubahan: menambah pemeriksaan sampel sebelum lanjut
Disetujui: pemilik proses
```

## 4.7 Sistem Informasi Sederhana

Latar Sistem Informasi membantumu di sini, dan bisa juga menjebak: godaan membangun aplikasi sebelum prosesnya jelas.

Urutan yang aman:

1. Proses berjalan di kertas atau spreadsheet.
2. Ditemukan data apa yang benar-benar dipakai.
3. Aturan stabil selama beberapa bulan.
4. Baru pertimbangkan perangkat lunak, beli sebelum membangun bila ada yang cocok.

### Satu sumber kebenaran

Pesanan, stok, dan piutang harus punya satu tempat resmi. Dua daftar yang "seharusnya sama" akan berbeda. Tentukan siapa boleh mengubah dan cara cadangannya.

| Data | Tempat resmi | Pemilik | Cadangan |
|---|---|---|---|
| Pesanan | Lembar pesanan | Dina | Mingguan |
| Resep | Berkas terbatas dan cetakan tersimpan | Pak Hasan | Setiap perubahan |
| Piutang | Buku piutang | Dina | Mingguan |
| Akses akun | Pengelola kata sandi | Pemilik | Sesuai alat |

Resep dan data pelanggan perlu batas akses. Data pribadi tunduk pada aturan perlindungan data; cek yang terbaru.

## 4.8 Kapan Mengotomatisasi

Otomatisasi mempercepat proses, termasuk proses yang salah. Urutannya: hapus, sederhanakan, bakukan, baru otomatisasi.

### Hitung pengembalian

```
Penghematan per bulan = jam hemat x biaya per jam + kesalahan dicegah x biaya - biaya langganan dan perawatan
Balik modal           = biaya awal / penghematan per bulan
```

Contoh: pengingat tagihan otomatis. Biaya awal Rp 1.500.000 (waktu memasang), langganan Rp 100.000 per bulan, hemat 8 jam (Rp 40.000 per jam), dan dua tagihan lupa dicegah dengan biaya modal tertahan diperkirakan Rp 50.000 masing-masing.

```
Penghematan = 8 x 40.000 + 2 x 50.000 - 100.000 = Rp 320.000
Balik modal = 1.500.000 / 320.000 = sekitar 4,7 bulan
```

Pertimbangkan juga siapa yang merawat saat rusak, apa yang terjadi bila layanan berhenti, dan apakah orang lain bisa mengoperasikannya. Harga dan kemampuan alat, termasuk berbasis AI, cepat berubah; cek yang terbaru dan uji pada data sendiri. Untuk hasil AI yang menyentuh pelanggan atau uang, tentukan pemeriksaan manusia.

## 4.9 Penilaian Tetap Dibutuhkan

Proses bukan pengganti berpikir. Tulis **batas** dan **wewenang**: "Operator boleh mengganti urutan kemas bila pesanan mendesak, tetapi tidak boleh melewati pemeriksaan jumlah". "Penjual boleh memberi potongan sampai 5% tanpa persetujuan".

Beri cara melaporkan bahwa standar salah atau tidak cocok, tanpa hukuman. Orang di garis depan sering tahu lebih dulu.

Hati-hati dengan ukuran yang mendorong perilaku salah. Target "jumlah lusin per jam" saja akan mengorbankan mutu; pasangkan dengan ukuran mutu.

## 4.10 Memperkenalkan Perubahan

Perlawanan sering bukan soal malas. Orang khawatir pengalamannya tidak dihargai, takut diawasi, atau takut digantikan.

Langkah yang membantu:

1. Mulai dari masalah yang mereka sendiri rasakan.
2. Minta orang berpengalaman menjadi sumber, bukan objek.
3. Uji pada satu produk atau satu shift.
4. Tunjukkan hasilnya.
5. Perbaiki berdasarkan masukan mereka.
6. Baru perluas.

Untuk Pak Hasan: "Kalau takaran ini tertulis, Bapak tidak perlu ditanya terus, dan karya Bapak tetap dipakai" berbeda jauh dengan "cara Bapak harus distandarkan". Lihat FAM1 tentang dinamika keluarga.

### Urutan 90 hari

| Periode | Fokus |
|---|---|
| Hari 1-30 | Catat pesanan dan kas di satu tempat; daftar periksa keselamatan |
| Hari 31-60 | Lembar batch untuk tiga produk terlaris |
| Hari 61-90 | SOP pengiriman dan penagihan; tinjau dan perbaiki |

Jangan menulis 30 SOP dalam sebulan. Tiga yang dipakai mengalahkan tiga puluh yang tersimpan.

## 4.11 Software dan Media

Studio Kanvas membakukan hal yang berbeda: daftar periksa rilis (cadangan data, uji utama, cara mengembalikan versi), alur permintaan perubahan klien, tanggapan insiden (siapa dihubungi, apa dikatakan kepada pelanggan), dan akses akun saat orang keluar. Untuk media: alur draf, pemeriksaan fakta, persetujuan, dan koreksi setelah terbit.

Yang tidak dibakukan: cara mendesain solusi baru, percakapan dengan pelanggan yang baru dikenal, dan eksperimen.

Ujilah cadangan data dengan benar-benar memulihkannya. Cadangan yang belum pernah dipulihkan hanya harapan.

## 4.12 Membakukan Cara Memutuskan

Selain langkah kerja, keputusan yang berulang juga bisa dibakukan. Tanpa itu, semua hal kecil naik ke pendiri.

### Aturan keputusan

Tulis dalam bentuk "jika, maka, kecuali".

| Keputusan | Aturan (ilustrasi) | Naik ke pemilik bila |
|---|---|---|
| Potongan harga | Sampai 5% untuk pesanan di atas 100 buah | Lebih dari 5% |
| Retur | Ganti barang bila cacat produksi dan dilaporkan 3 hari | Nilai di atas Rp 500.000 |
| Tempo bayar | Hanya pelanggan dengan tiga transaksi lancar | Ada tagihan lewat tempo |
| Pesanan mendadak | Terima bila kapasitas longgar minimal 20% | Menggeser pesanan lain |
| Pembelian bahan | Sampai Rp 2 juta dari supplier terdaftar | Supplier baru |

Aturan seperti ini memindahkan penilaian ke orang di garis depan dengan pagar yang jelas. Tinjau setiap triwulan: keputusan yang sering naik ke pemilik menandakan aturannya kurang, atau batasnya terlalu sempit.

Catat juga keputusan penting beserta alasannya dalam satu baris. Enam bulan kemudian, saat orang bertanya "mengapa kita tidak menjual ke toko itu", jawabannya ada.

## 4.13 Manajemen Persediaan sebagai Proses

Usaha produksi yang tumbuh sering kehabisan bahan atau menumpuk barang. Keduanya gejala tidak adanya aturan.

**Titik pemesanan ulang** menentukan kapan memesan.

```
Titik pesan ulang = pemakaian harian x lama kirim supplier + stok pengaman
```

Contoh (ilustrasi terpisah): parafin terpakai 20 kg per hari, supplier mengirim 7 hari setelah pesan, dan stok pengaman 60 kg.

```
Titik pesan ulang = 20 x 7 + 60 = 200 kg
```

Saat stok tinggal 200 kg, pesan. Tandai rak atau wadah pada batas itu sehingga siapa pun bisa melihat. Cara visual sederhana ini sering lebih andal daripada catatan yang lupa diperbarui.

Stok pengaman melindungi dari kirim yang terlambat dan lonjakan. Terlalu besar berarti uang tertidur; terlalu kecil berarti produksi berhenti. Mulai dari perkiraan, lalu sesuaikan berdasarkan kejadian kehabisan. Metode yang lebih lengkap dibahas di OPS dan C07.

Hitung fisik berkala, misalnya tiap minggu untuk bahan utama, dan bandingkan dengan catatan. Selisih yang berulang menunjukkan langkah yang tidak tercatat: pemakaian percobaan, sisa terbuang, atau pengambilan tanpa catatan.

## 4.14 Tinjauan Sesudah Kejadian

Kesalahan akan terjadi. Yang membedakan usaha yang membaik adalah apa yang dilakukan sesudahnya.

**Tinjauan tanpa menyalahkan** memeriksa sistem yang membiarkan kesalahan terjadi. Format singkat:

1. Apa yang terjadi, dengan urutan waktu.
2. Dampaknya.
3. Apa yang membuatnya mungkin terjadi.
4. Apa yang membuatnya ketahuan, dan mengapa tidak lebih awal.
5. Satu atau dua perubahan, dengan pemilik dan tanggal.

Contoh: kiriman 500 buah salah warna ke pelanggan hotel. Pertanyaan "siapa yang salah" berhenti pada nama karyawan. Pertanyaan "mengapa" menemukan: sampel acuan disimpan di dekat jendela dan warnanya memudar, sehingga pembanding sudah salah. Perubahannya: sampel disimpan di tempat tertutup dan diganti berkala.

Tanpa menyalahkan tidak berarti tanpa tanggung jawab. Pelanggaran yang disengaja, terutama soal keselamatan atau uang, tetap ditangani. Bedanya, kesalahan jujur diperlakukan sebagai informasi, supaya orang mau melaporkannya lebih awal.

## 4.15 Proses Keuangan yang Minimum

Sebagian proses melindungi usaha dari kehilangan yang tidak disadari. Untuk usaha kecil, minimalnya:

| Proses | Frekuensi | Dikerjakan | Diperiksa |
|---|---|---|---|
| Catat semua uang masuk dan keluar | Harian | Admin | Pemilik mingguan |
| Cocokkan kas dan mutasi rekening | Mingguan | Admin | Pemilik |
| Daftar umur piutang | Mingguan | Admin | Pemilik |
| Setujui pembayaran di atas batas | Saat perlu | Admin menyiapkan | Pemilik menyetujui |
| Tutup buku sederhana | Bulanan | Admin atau pencatat | Pemilik |

Prinsipnya **pemisahan tugas**: orang yang mencatat bukan satu-satunya yang menyetujui dan memegang uang. Pada tim sangat kecil pemisahan penuh tidak mungkin, jadi pemeriksaan rutin pemilik menjadi pengganti. Ini bukan soal tidak percaya. Ini melindungi orang jujur dari tuduhan.

Pisahkan rekening usaha dan keluarga (C01). Tanpa itu, proses apa pun di atas tidak memberi angka yang berarti.

## 4.16 Contoh Terpadu: Satu Proses dari Awal sampai Akhir

Dina memilih proses "pesanan sampai uang" dari tabel 4.3 (ilustrasi terpisah).

**Minggu 1: ukur.** Selama seminggu dicatat 30 pesanan: 4 lupa dicatat, 3 salah jumlah, 2 salah alamat. Jadi 9 pesanan bermasalah, atau 30%.

**Minggu 2: rancang bersama.** Satu lembar pesanan dengan kolom wajib: pelanggan, produk, jumlah, alamat, tanggal janji kirim, cara bayar. Karyawan packing mencentang jumlah. Dina menjadi pemilik proses.

**Minggu 3-4: uji.** Semua pesanan lewat lembar. Muncul masalah: pesanan lewat telepon saat Dina di produksi tidak masuk. Perbaikan: buku kecil di dekat telepon, dipindahkan ke lembar sebelum jam 5.

**Minggu 5: nilai.** Dari 34 pesanan, 3 bermasalah, atau sekitar 9%.

```
Penurunan masalah = 30% - 9% = 21 poin persen
```

**Minggu 6: bakukan.** SOP satu halaman, versi 1.0, ditempel dekat meja kemas. Ukuran: persentase pesanan bermasalah per minggu. Tinjau satu bulan lagi.

Yang tidak dilakukan: membeli aplikasi, menulis SOP untuk semua hal, atau menegur orang yang lupa. Setelah tiga bulan stabil, barulah pantas menilai apakah formulir digital menghemat cukup waktu untuk membayar biayanya.

Sertakan juga ukuran biaya proses: berapa menit tambahan per pesanan untuk mengisi lembar. Bila 3 menit untuk 34 pesanan, itu sekitar 1,7 jam per minggu, jauh lebih murah daripada kiriman ulang.

## 4.17 Proses Pelayanan Pelanggan

Keluhan adalah proses, bukan kejadian acak. Tanpa proses, keluhan ditangani oleh siapa saja yang kebetulan menerimanya, dengan janji yang berbeda-beda.

Alur minimum:

1. Terima dan ucapkan terima kasih; jangan berdebat di awal.
2. Catat: tanggal, pelanggan, produk atau layanan, masalah, bukti.
3. Beri tahu kapan akan dijawab, dan tepati.
4. Putuskan menurut aturan (4.3 dan aturan keputusan).
5. Perbaiki untuk pelanggan itu.
6. Cari penyebab bila berulang.

| Tingkat | Contoh | Waktu jawab (ilustrasi) | Diputuskan oleh |
|---|---|---|---|
| Ringan | Salah jumlah satu pesanan | Hari yang sama | Admin |
| Sedang | Warna beda satu batch | 1 hari | Penanggung jawab produksi |
| Berat | Keselamatan atau cedera | Segera | Pemilik |

Untuk keluhan yang menyangkut keselamatan, hentikan penjualan batch terkait, kumpulkan informasi, dan dapatkan nasihat ahli. Kewajiban terhadap konsumen diatur hukum; cek aturan terbaru.

Tinjau keluhan setiap bulan. Tiga keluhan sejenis adalah sinyal proses, bukan tiga pelanggan rewel.

## 4.18 Melatih dengan Proses

SOP juga bahan ajar. Metode empat langkah yang banyak dipakai di industri: **tunjukkan**, **lakukan bersama**, **biarkan ia melakukan sambil diamati**, lalu **periksa berkala**.

Catat kemampuan tim dalam **matriks keterampilan**.

| Orang | Timbang dan campur | Cetak | Kemas | Kirim | Catat pesanan |
|---|---|---|---|---|---|
| Pak Hasan | Bisa melatih | Bisa melatih | Bisa | Bisa | Belum |
| Karyawan 1 | Belajar | Bisa | Bisa melatih | - | Bisa |
| Karyawan 2 | - | Bisa | Bisa | Bisa | - |
| Dina | Belajar | Belajar | Bisa | Bisa melatih | Bisa melatih |

Contoh ilustrasi. Kolom yang hanya punya satu orang "bisa melatih" adalah risiko orang kunci. Di sini takaran warna hanya bertumpu pada Pak Hasan. Rencana latihan bisa disusun langsung dari matriks: siapa belajar apa, dari siapa, dan kapan.

Tandai kemampuan berdasarkan pengamatan, bukan pengakuan. "Bisa" berarti sudah menghasilkan beberapa batch yang lolos pemeriksaan tanpa bantuan.

## 4.19 Menjaga Proses Tetap Hidup

Proses mati dengan cara yang tenang: satu langkah dilewati saat sibuk, lalu menjadi kebiasaan. Penangkalnya sederhana.

- **Pemeriksaan singkat acak.** Pemilik proses mengamati satu pelaksanaan tiap minggu.
- **Tanya alasan setiap pelanggaran.** Sering karena langkahnya tidak masuk akal atau alatnya tidak ada.
- **Hapus langkah yang tidak berguna.** Orang lebih patuh pada proses yang ringkas.
- **Rayakan temuan.** Orang yang menunjukkan cacat proses dihargai.

Tanda proses sudah usang: orang membuat catatan sendiri di samping formulir resmi. Catatan tambahan itu memberi tahu informasi apa yang sebenarnya mereka butuhkan.

Jadwalkan tinjauan triwulanan: daftar semua SOP, kapan terakhir dipakai, apakah masih sesuai, dan mana yang dihapus. Sepuluh dokumen yang akurat lebih berharga daripada empat puluh yang separuhnya usang, karena setelah orang menemukan satu yang salah, mereka berhenti mempercayai semuanya.

## 4.20 Risiko Orang Kunci dan Kelangsungan Usaha

Pembakuan juga soal bertahan saat hal buruk terjadi: orang sakit, alat rusak, listrik padam, supplier berhenti, akun diretas.

| Kejadian | Apa yang harus tersedia |
|---|---|
| Pak Hasan sakit dua minggu | Lembar batch, sampel acuan, orang terlatih |
| Supplier utama berhenti | Daftar pemasok cadangan yang sudah diuji |
| Alat pemanas rusak | Kontak perbaikan dan rencana jadwal ulang |
| Ponsel pesanan hilang | Salinan daftar pelanggan |
| Akun usaha diambil alih | Pemulihan akun dan verifikasi dua langkah |

Uji satu kejadian tiap triwulan, misalnya sehari Dina memproduksi tanpa bertanya. Kegagalan saat latihan jauh lebih murah daripada saat sungguhan. Catat apa yang ternyata tidak tertulis, lalu lengkapi.

## 4.21 Dari Dokumen ke Kebiasaan: Tanda Visual

Cara termurah membuat standar dipakai adalah membuatnya terlihat di tempat kerja. Gagasan ini berkembang dalam praktik produksi ramping, termasuk di Toyota, dan sering disebut pengelolaan visual. Kerangka **5S** menata tempat kerja: pilah, tata, bersihkan, bakukan, biasakan.

Contoh di bengkel kecil:

- Garis di lantai untuk jalur yang harus kosong.
- Wadah bahan berlabel dengan batas pesan ulang yang ditandai.
- Tempat tetap untuk tiap alat, sehingga yang hilang langsung tampak.
- Papan pesanan hari ini: menunggu, dikerjakan, siap kirim.
- Sampel acuan warna di kotak tertutup dengan tanggal.

Ujinya: orang yang baru masuk bisa tahu dalam satu menit apa yang normal dan apa yang tidak. Bila harus bertanya, tandanya belum cukup.

Mulai dari satu sudut, bukan seluruh pabrik. Pertahankan dengan pemeriksaan lima menit di akhir hari. 5S yang dilakukan sekali menjelang tamu datang lalu ditinggalkan tidak mengubah apa pun. Keselamatan selalu didahulukan: bahan mudah terbakar, sumber panas, dan jalur keluar mengikuti aturan yang berlaku.

## 4.22 Mengukur Apakah Pembakuan Berhasil

Standar adalah dugaan bahwa cara ini lebih baik. Uji dugaan itu.

| Ukuran | Sebelum | Sesudah | Catatan |
|---|---|---|---|
| Batch diulang per 100 | 9 | 4 | Delapan minggu masing-masing |
| Menit per batch | 55 | 58 | Sedikit lebih lama karena mencatat |
| Pertanyaan ke ahli per hari | 12 | 5 | Dihitung satu minggu |
| Hari orang baru bisa mandiri | 30 | 18 | Satu orang saja |

Angka ilustrasi terpisah. Hitung nilainya. Dengan 200 batch per bulan, bahan dan tenaga terbuang Rp 150.000 per batch gagal:

```
Batch gagal dicegah = 200 x (9% - 4%) = 10
Nilai dicegah       = 10 x 150.000 = Rp 1.500.000
Tambahan waktu      = 200 x 3 menit = 10 jam x Rp 40.000 = Rp 400.000
Manfaat bersih      = Rp 1.100.000 per bulan
```

Waspadai dua hal. Pertama, perbaikan bisa datang dari perhatian baru, bukan dari standarnya; periksa lagi setelah tiga bulan. Kedua, faktor lain bisa berubah bersamaan, misalnya bahan dari supplier baru. Catat perubahan lain di periode yang sama.

Bila ukuran tidak membaik, jangan menambah aturan. Amati kembali, tanyakan orang yang mengerjakan, lalu ubah atau cabut standarnya.

## 4.23 Perlindungan Pengetahuan Usaha

Menulis resep dan cara kerja mengurangi ketergantungan pada satu orang, sekaligus membuat pengetahuan itu lebih mudah disalin. Keduanya harus ditimbang.

- Pisahkan SOP umum yang boleh dibaca semua dari takaran inti yang aksesnya terbatas.
- Beri akses menurut kebutuhan kerja.
- Catat siapa memegang salinan.
- Gunakan perjanjian kerahasiaan yang sesuai, disusun dengan bantuan ahli hukum.
- Perlakukan karyawan dengan adil. Orang yang merasa dihargai jauh lebih kecil kemungkinannya membawa pergi pengetahuan daripada yang dicurigai.

Perlindungan hukum untuk rahasia dagang umumnya mensyaratkan bahwa informasi itu memang dijaga kerahasiaannya. Cek aturan terbaru.

Di usaha keluarga, percakapan tentang menuliskan resep bisa menyentuh soal siapa yang memegang kendali. Jangan diperlakukan sebagai urusan dokumen saja. Bicarakan tujuan, siapa boleh melihat, dan apa yang terjadi di masa depan (FAM1). Keputusan tetap pada pemilik.

## 4.24 Urutan Prioritas Saat Semuanya Berantakan

Kadang usaha sudah terlanjur tumbuh dan masalah datang bersamaan. Jangan memperbaiki semua sekaligus. Urutan yang masuk akal:

1. **Keselamatan orang.** Tidak bisa ditunda.
2. **Kas.** Tahu berapa uang, siapa berutang, apa yang jatuh tempo.
3. **Janji ke pelanggan.** Daftar pesanan terbuka dan tanggalnya; beri tahu yang akan terlambat.
4. **Sumber kesalahan terbesar.** Satu proses, bukan lima.
5. **Sisanya**, satu per satu.

Selama masa ini, kurangi janji baru bila perlu. Pertemuan singkat 15 menit tiap pagi: apa yang macet, siapa membantu, apa yang harus selesai hari ini. Setelah stabil, barulah tulis standar yang mencegahnya terulang.

## 4.25 Delapan Pemborosan sebagai Kacamata

Saat memetakan proses, daftar jenis pemborosan dari tradisi produksi ramping membantu melihat hal yang sudah dianggap biasa.

| Jenis | Contoh di usaha kecil |
|---|---|
| Produksi berlebih | Membuat warna yang belum dipesan, lalu menumpuk |
| Menunggu | Kemasan habis, pekerja berhenti |
| Pengangkutan | Bahan dipindah bolak-balik antar ruangan |
| Proses berlebih | Mengemas rapi dua kali untuk pesanan grosir |
| Persediaan berlebih | Pewarna untuk setahun |
| Gerakan | Mencari gunting dan label |
| Cacat | Batch diulang, kiriman dikembalikan |
| Kemampuan orang tak terpakai | Usul karyawan tidak pernah ditanyakan |

Amati satu jam dan catat setiap kejadian dengan satu huruf. Hasilnya sering berbeda dari dugaan pemilik. Pilih jenis yang paling sering atau paling mahal, lalu ubah satu hal.

Jangan memakai daftar ini untuk menyalahkan orang. Orang yang berjalan mencari alat bukan malas; tempat alatnya yang tidak ada. Libatkan mereka dalam mengusulkan perbaikan, karena mereka yang paling tahu letak gangguannya.

Perlu juga menerima bahwa sebagian "pemborosan" adalah pelindung. Stok pengaman, waktu longgar, dan pemeriksaan kedua pada langkah berisiko mencegah kerugian yang lebih besar. Ramping berarti membuang yang tidak melindungi dan tidak menambah nilai, bukan memeras semua kelonggaran sampai satu gangguan kecil menghentikan seluruh usaha.

## 4.26 Daftar Periksa Sebelum Menyatakan Proses Siap Tumbuh

Sebelum pesanan digandakan, jawab untuk setiap proses utama:

1. Apakah ada satu pemilik?
2. Apakah langkahnya tertulis dan sudah diuji orang lain?
3. Apakah minimal dua orang bisa menjalankannya?
4. Apakah ada ukuran yang dilihat tiap minggu?
5. Apa yang terjadi pada volume dua kali lipat: langkah mana yang penuh lebih dulu?
6. Apa rencana bila alat, bahan, atau orang kunci tidak tersedia?

Jawaban "tidak" bukan alasan menolak semua pesanan. Itu daftar pekerjaan yang harus selesai sebelum janji besar dibuat, dan bahan untuk menentukan batas pesanan yang jujur sementara ini.

## 4.27 Contoh Daftar Periksa untuk Tiga Situasi

Berikut contoh ilustrasi. Sesuaikan dengan kondisi nyata dan minta penanggung jawab memeriksanya.

**Sebelum mengirim pesanan grosir**

- Jumlah per varian dihitung dan dicocokkan dengan lembar pesanan.
- Satu contoh per batch dibandingkan dengan sampel acuan.
- Kemasan tidak rusak dan diberi tanda bila perlu dijauhkan dari panas.
- Alamat, nama penerima, dan nomor telepon terisi.
- Faktur disertakan dan tanggal jatuh tempo dicatat di daftar piutang.

**Hari pertama karyawan baru**

- Jalur keluar, alat pemadam, dan cara meminta bantuan ditunjukkan.
- Perlindungan diri diberikan dan cara memakainya diperagakan.
- Pekerjaan yang belum boleh dikerjakan sendiri disebut dengan jelas.
- Satu pendamping ditunjuk.

**Sebelum merilis pembaruan aplikasi**

- Cadangan data dibuat dan cara memulihkannya diketahui.
- Alur utama diuji: daftar, masuk, buat, bayar.
- Cara kembali ke versi sebelumnya siap.
- Ada orang yang memantau beberapa jam sesudah rilis.
- Pelanggan diberi tahu bila ada perubahan yang mereka rasakan.

Ketiganya pendek dengan sengaja. Daftar periksa yang memuat segala hal akan dicentang tanpa dibaca. Sisakan hanya butir yang pernah terlewat atau yang akibatnya berat.

## 4.28 Menghitung Biaya Tidak Membakukan

Pemilik sering hanya melihat biaya menulis. Hitung juga biaya membiarkan.

Contoh (ilustrasi terpisah), satu bulan:

| Kejadian | Jumlah | Biaya per kejadian (Rp) | Total (Rp) |
|---|---|---|---|
| Kiriman ulang karena salah jumlah | 4 | 75.000 | 300.000 |
| Batch warna diulang | 3 | 200.000 | 600.000 |
| Jam pemilik menjawab pertanyaan berulang | 20 jam | 60.000 | 1.200.000 |
| Tagihan lupa lewat 30 hari | 2 | 40.000 | 80.000 |
| Total | | | 2.180.000 |

Setahun sekitar Rp 26 juta, belum termasuk pelanggan yang diam-diam pindah. Angka ini tidak perlu tepat untuk berguna. Ia menunjukkan bahwa dua atau tiga hari menulis dan menguji standar kemungkinan besar sepadan, dan membantu memilih mana yang dikerjakan dulu: di sini, pertanyaan berulang kepada pemilik adalah pos terbesar.

## 4.29 Latihan Terbimbing: Menulis Ulang Instruksi yang Kabur

Instruksi kabur terdengar masuk akal bagi yang sudah tahu, dan tidak berguna bagi yang belum.

| Kabur | Bisa dilakukan dan diperiksa |
|---|---|
| Kemas dengan baik | Susun berdiri, beri sekat karton, kocok pelan; tidak boleh terdengar benturan |
| Cek warnanya | Bandingkan dengan sampel acuan di meja dekat jendela utara pada siang hari |
| Balas pelanggan secepatnya | Balas pada jam kerja dalam dua jam; di luar itu sebelum pukul sembilan esok hari |
| Jaga kebersihan | Sebelum pulang, lantai jalur cetak bebas tetesan dan wadah tertutup |
| Stok jangan sampai habis | Pesan saat bahan mencapai garis merah di wadah |

Contoh di tabel ini hanya ilustrasi bentuk, bukan prosedur yang benar untuk usahamu. Ujinya sama untuk semua baris: dua orang yang membaca kalimat itu akan melakukan hal yang sama, dan orang ketiga bisa memeriksa apakah sudah dilakukan. Kata seperti "baik", "rapi", "secukupnya", dan "segera" adalah tanda kalimat perlu ditulis ulang. Tambahkan angka, contoh fisik, foto, atau batas waktu.

## 4.30 Pertanyaan yang Sering Muncul tentang Proses

**"Timku kecil. Bukankah ini birokrasi?"** Birokrasi adalah aturan yang tidak membantu pekerjaan. Satu lembar yang mencegah kiriman salah bukan birokrasi. Kalau sebuah formulir tidak pernah dipakai untuk memutuskan apa pun, hapus.

**"Siapa yang harus menulis?"** Orang yang mengerjakan, dibantu orang yang pandai menulis. Penulis tunggal dari luar pekerjaan hampir selalu melewatkan hal penting.

**"Bagaimana bila orang tidak bisa atau tidak suka membaca?"** Pakai foto berurutan, contoh fisik, warna, dan peragaan. Tujuannya cara yang sama, bukan dokumen yang panjang.

**"Bolehkah meminta AI menulis SOP?"** Boleh untuk menyusun rapi catatan pengamatanmu. Jangan meminta AI mengarang langkah, takaran, atau aturan keselamatan; ia tidak tahu keadaan di tempatmu dan bisa terdengar yakin walaupun salah. Setiap butir harus diperiksa oleh orang yang mengerti pekerjaannya.

**"Kapan proses boleh dilanggar?"** Saat mengikutinya akan membahayakan orang atau jelas merugikan pelanggan. Catat, beri tahu pemilik proses, lalu perbaiki standarnya bila kejadian itu bisa terulang. Aturan keselamatan tidak dilonggarkan demi mengejar pesanan.

## 4.31 Satu Halaman Peta Proses Usaha

Sesudah beberapa proses tertulis, buat satu halaman yang memuat semuanya: nama proses, pemilik, ukuran, lokasi dokumen, dan tanggal tinjau terakhir. Halaman ini menunjukkan celah dengan cepat: proses tanpa pemilik, ukuran yang tidak pernah dilihat, dokumen yang sudah setahun tidak disentuh. Bagi orang baru, halaman itu juga menjadi peta untuk memahami bagaimana usaha berjalan tanpa harus menebak dari obrolan.

## 4.32 Studi Kasus

### Kasus 1: McDonald bersaudara

Pada akhir 1940-an, Richard dan Maurice McDonald merombak restoran mereka menjadi layanan cepat dengan menu yang dipersempit dan dapur yang diatur seperti lini perakitan. Cara itu membuat hasil seragam dan cepat, dan kelak menjadi dasar perluasan lewat waralaba yang digerakkan Ray Kroc.

Pelajaran: penyederhanaan menu mendahului pembakuan. Mereka tidak membakukan kerumitan, mereka membuangnya dulu. Sistem yang bisa diajarkan adalah syarat perluasan.

### Kasus 2: Insiden tanpa cadangan (fiktif)

Studio Kanvas kehilangan data jadwal beberapa pelanggan setelah pembaruan server. Cadangan "otomatis" ternyata berhenti berjalan dua bulan sebelumnya, dan tidak ada yang bertugas memeriksanya.

Pertanyaan diskusi:

- Proses, pemilik, dan ukuran apa yang seharusnya ada?
- Bagaimana tinjauan sesudah kejadian dilakukan tanpa mencari kambing hitam?

### Kasus 3: SOP yang tidak dipakai (fiktif)

Dina menulis SOP 18 halaman tentang produksi dari wawancara satu sore. Tiga bulan kemudian tidak ada yang membukanya. Karyawan mengatakan isinya tidak sesuai dengan cara sebenarnya, dan Pak Hasan merasa tidak diajak.

Pertanyaan diskusi:

- Di langkah mana prosesnya keliru?
- Rancang ulang dalam satu halaman dan satu percobaan.

## 4.33 Kesalahan Umum

- **Membakukan sebelum tahu cara yang benar.**
- **Menulis yang seharusnya, bukan yang terjadi.**
- **SOP panjang yang tidak pernah diuji.**
- **Dua "penanggung jawab akhir" atau tidak ada.**
- **Tidak pernah memperbarui.**
- **Mengotomatisasi proses yang kacau.**
- **Membeli aplikasi sebelum proses jelas.**
- **Mengukur kecepatan tanpa mutu.**
- **Menghukum orang yang melaporkan kesalahan.**
- **Mencadangkan tanpa pernah memulihkan.**

## Rangkuman

1. Semua usaha punya proses; pertumbuhan menuntut hasil yang tidak bergantung pada orang.
2. Bakukan yang sering, mahal bila salah, dan bergantung pada satu orang; keselamatan selalu.
3. Petakan proses sebagaimana terjadi dan cari tunggu serta serah terima.
4. Sesuaikan rincian: prinsip, daftar periksa, atau SOP.
5. SOP pendek, diuji pada orang lain, ditempel di tempat kerja, dan berversi.
6. Setiap proses punya satu pemilik dan ukuran.
7. Hapus, sederhanakan, bakukan, baru otomatisasi.
8. Sisakan ruang penilaian dan libatkan orang berpengalaman.

## Glosarium

- **Daftar periksa**: daftar pendek hal yang tidak boleh terlewat.
- **Otomatisasi**: langkah dijalankan alat tanpa tindakan manusia rutin.
- **PDCA**: siklus rencanakan, coba, periksa, tindaklanjuti.
- **Pemilik proses**: orang yang bertanggung jawab atas kinerja satu proses.
- **Proses**: urutan langkah dari masukan ke hasil.
- **RACI**: pembagian mengerjakan, bertanggung jawab, dimintai pendapat, diberi tahu.
- **Serah terima**: perpindahan pekerjaan atau informasi antar orang.
- **SOP**: prosedur operasi baku.
- **Standar**: cara terbaik yang diketahui saat ini.
- **Versi**: nomor dan tanggal yang menandai perubahan standar.

## Soal Latihan

### A. Konsep

1. Mengapa usaha tanpa SOP tetap punya proses?
2. Sebutkan dua pekerjaan yang tidak perlu dibakukan beserta alasannya.
3. Mengapa SOP harus diuji oleh orang yang belum pernah melakukannya?
4. Mengapa otomatisasi dilakukan paling akhir?
5. Bagaimana ukuran tunggal bisa merusak mutu?

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah.

6. Hitung jalur komunikasi untuk 4 dan 12 orang.
7. Tiga pekerjaan dengan (frekuensi, dampak, ketergantungan): P (5, 2, 1), Q (2, 5, 5), R (4, 3, 3). Urutkan menurut skor.
8. SOP butuh 16 jam (Rp 50.000 per jam) dan alat Rp 600.000. Hemat 5 jam per bulan dan mencegah 2 kesalahan Rp 200.000. Hitung balik modal.
9. Otomatisasi: biaya awal Rp 3.000.000, langganan Rp 250.000, hemat 12 jam (Rp 45.000), mencegah 1 kesalahan Rp 150.000. Hitung balik modal.
10. Proses punya waktu kerja 5 jam dan total dari awal ke akhir 10 hari (8 jam kerja per hari). Berapa persen waktu yang benar-benar dipakai bekerja?

### C. Kasus

11. Pesanan sering terlupa dan stok sering salah di toko bahan kue fiktif berisi lima orang. Susun rencana 30 hari.
12. Karyawan senior menolak lembar takaran karena "sudah 15 tahun tanpa kertas". Tulis cara mendekatinya, maksimum 300 kata.

## Tugas Lapangan: Satu Proses, Satu Halaman

1. Pilih proses berskor tertinggi.
2. Petakan sebagaimana terjadi, catat waktu kerja dan tunggu.
3. Tulis SOP satu halaman bersama orang yang mengerjakannya.
4. Minta orang lain mengikutinya dan catat di mana ia terhenti.
5. Perbaiki, tentukan pemilik, ukuran, dan tanggal tinjau.

Untuk proses produksi, utamakan keselamatan dan jangan mengubah cara kerja tanpa persetujuan penanggung jawab. Kirim SOP dan catatan ujinya kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Atul Gawande, *The Checklist Manifesto*.
- Michael E. Gerber, *The E-Myth Revisited*.
- Eliyahu M. Goldratt dan Jeff Cox, *The Goal*.
- Mike Rother, *Toyota Kata*.

Bab berikutnya membahas siapa yang menjalankan proses itu: urutan rekrutmen awal.
