# Bab 10. Valuasi Bisnis

> C03 Corporate Finance. Bab penutup ini merangkai nilai waktu uang (bab 2), risiko (bab 3), biaya modal (bab 4), arus kas bebas (bab 6), modal kerja (bab 7), dan struktur modal (bab 8). Semua angka usaha adalah angka ilustrasi. Multiple dan tingkat di bab ini karangan untuk latihan. Untuk keputusan nyata, cek data yang terbaru.

## Tujuan Belajar

Setelah bab ini kamu diharapkan bisa:

1. Menjelaskan bedanya nilai, harga, dan nilai buku, serta mengapa tujuan valuasi mengubah jawabannya.
2. Menormalkan laba dan arus kas usaha kecil sebelum menilainya.
3. Menghitung discounted cash flow lengkap dengan terminal value.
4. Berpindah dari enterprise value ke nilai porsi pemilik.
5. Memakai multiple dengan sadar akan keterbatasannya.
6. Menimbang pendekatan berbasis aset.
7. Menyajikan valuasi sebagai rentang dengan asumsi terbuka, dan tahu kapan harus meminta bantuan profesional.

## Cara Belajar Bab Ini

Kerjakan contoh Pelita Jaya di 10.3 dan 10.4 sendiri di spreadsheet. Ubah satu asumsi setiap kali dan lihat apa yang terjadi. Sesudah itu baru baca 10.5 sampai 10.9. Kalau hasilmu berbeda sedikit dari angka di teks, cek pembulatan.

## 10.1 Apa yang Sebenarnya Dinilai

### Nilai bukan harga

**Harga** adalah angka yang disepakati dua pihak pada suatu transaksi. **Nilai** (value) adalah taksiran seberapa berharga sesuatu bagi pihak tertentu, berdasarkan manfaat yang diharapkan darinya. Harga bisa jauh di atas atau di bawah nilai, tergantung siapa yang lebih terburu-buru, siapa yang lebih tahu, dan siapa yang punya pilihan lain.

**Nilai buku** adalah angka di neraca. Per 31 Januari 2027 ekuitas Pelita Jaya di buku Rp 116.200.000 (angka ilustrasi, data baku). Itu mencatat apa yang telah ditanam dan ditahan, dikurangi penyusutan, bukan apa yang akan dihasilkan usaha.

### Tujuan menentukan jawaban

Sebelum menghitung, tanyakan: valuasi ini untuk apa?

| Tujuan | Yang menjadi fokus |
|---|---|
| Menjual seluruh usaha ke pihak luar | Arus kas tanpa pemilik lama, risiko peralihan |
| Membeli porsi saudara | Keadilan, hak dan kontrol yang dibeli |
| Mengajak investor | Pertumbuhan, porsi yang dilepas, syarat investor |
| Pinjaman dengan jaminan | Nilai aset yang bisa dijual |
| Perencanaan penerus | Nilai sekarang dan cara menaikkannya |
| Pajak atau sengketa | Metode yang diakui; cek aturan terbaru, libatkan penilai berizin |

Usaha yang sama bisa punya nilai berbeda di setiap baris. Itu bukan kecurangan. Pembeli yang sudah punya jaringan toko bisa menghasilkan lebih banyak dari Pelita Jaya daripada keluarga sekarang. Nilai **strategis** bagi pembeli itu lebih tinggi daripada nilai **berdiri sendiri** (standalone value).

### Tiga keluarga metode

1. **Pendapatan**: nilai = nilai sekarang arus kas masa depan (DCF).
2. **Pasar**: nilai = ukuran usaha dikali multiple dari transaksi atau perusahaan sebanding.
3. **Aset**: nilai = aset yang dimiliki dikurangi kewajiban, disesuaikan ke nilai sekarang.

Jangan memilih satu dan mengabaikan yang lain. Pakai ketiganya untuk saling menguji.

## 10.2 Menormalkan Sebelum Menghitung

### Laporan usaha keluarga perlu dibersihkan

Angka yang kamu nilai harus mencerminkan usaha sebagaimana akan berjalan di tangan pemilik baru. Penyesuaian ini disebut **normalisasi** (normalization).

1. **Gaji pemilik dan keluarga** diganti upah wajar (bab 9). Kalau pemilik tidak digaji, masukkan. Kalau digaji berlebihan, kurangi.
2. **Pengeluaran pribadi** yang dicatat sebagai biaya usaha dikeluarkan.
3. **Aset keluarga yang dipakai gratis**, misalnya ruang produksi, diberi sewa wajar.
4. **Pendapatan atau biaya sekali jalan** disingkirkan, seperti pesanan acara besar yang tidak berulang.
5. **Penjualan atau biaya yang tidak tercatat** diperiksa. Pembeli tidak akan membayar untuk penjualan yang tidak bisa dibuktikan.
6. **Aset non-operasi**, misalnya kendaraan pribadi atau kelebihan kas, dipisahkan dan ditambahkan sendiri.

### Contoh normalisasi

Ilustrasi terpisah, angka setahun.

| Pos | Jumlah (Rp) |
|---|---|
| Laba usaha menurut catatan | 190.000.000 |
| Upah wajar pemilik yang belum dibebankan | (96.000.000) |
| Sewa wajar ruang keluarga | (12.000.000) |
| Laba dari pesanan acara sekali jalan | (25.000.000) |
| Biaya rumah tangga yang tercatat sebagai biaya usaha | 6.000.000 |
| **Laba usaha ternormalisasi** | **63.000.000** |

Angka 190 juta menjadi 63 juta, sepertiganya. Kalau kamu menilai dari 190 juta, nilainya bisa membengkak sekitar tiga kali. Kebanyakan kekeliruan valuasi usaha kecil terjadi di tahap ini, bukan di rumus.

### Orang kunci

Kalau takaran pewarna, hubungan supplier, dan kendali mutu hanya ada di kepala Pak Hasan, apa yang dibeli orang kalau Pak Hasan pergi? Ini **key person risk**. Ia bisa masuk lewat tiga jalan: arus kas yang lebih rendah pada masa peralihan, biaya tambahan untuk melatih pengganti, atau tingkat diskonto yang lebih tinggi. Pilih satu cara yang paling jujur dan jangan menghitungnya tiga kali.

Ini juga alasan paling praktis untuk mendokumentasikan proses. Dokumentasi yang terbukti bisa dipakai orang lain menaikkan nilai, meskipun tidak menaikkan laba bulan depan.

### Data yang perlu dikumpulkan

Sebelum membuka model valuasi, siapkan bahan mentahnya:

- Laporan laba rugi dan neraca, idealnya tiga tahun. Kalau tidak ada, rekap bank, nota, dan catatan pesanan.
- Daftar penjualan per pelanggan, untuk melihat konsentrasi.
- Daftar alat, umur, kondisi, dan kapan perlu diganti.
- Umur piutang dan persediaan yang lama tidak bergerak.
- Seluruh utang, termasuk pinjaman keluarga dan jaminan yang diberikan.
- Daftar siapa mengerjakan apa, dan pengetahuan apa yang hanya dikuasai satu orang.
- Perjanjian penting: sewa, supplier, pelanggan, pinjaman.

Daftar ini sekaligus menjadi pemeriksaan kesiapan. Pembeli atau investor yang serius akan memintanya dalam proses **due diligence**, yaitu pemeriksaan menyeluruh sebelum transaksi. Bagian yang tidak bisa kamu sediakan biasanya diterjemahkan pihak lain menjadi potongan harga atau syarat tambahan.

## 10.3 Discounted Cash Flow

### Langkahnya

**Discounted cash flow** (DCF) menghitung nilai sebagai jumlah arus kas masa depan yang didiskontokan. Untuk menilai seluruh usaha, arus kas yang dipakai adalah **free cash flow to firm** (FCFF) dari bab 6, lalu didiskontokan dengan WACC dari bab 4.

```
FCFF = EBIT x (1 - t) + penyusutan - belanja modal - kenaikan modal kerja
```

Langkahnya:

1. Proyeksikan FCFF untuk periode eksplisit, biasanya 3 sampai 7 tahun.
2. Hitung **terminal value**, yaitu nilai semua arus kas setelah periode itu.
3. Diskontokan keduanya.
4. Jumlahkan menjadi **enterprise value** (EV), nilai kegiatan usaha bagi semua penyedia dana.
5. Kurangi utang dan tambahkan kas berlebih untuk mendapat nilai ekuitas.

### Asumsi Pelita Jaya

Ilustrasi terpisah. EBIT sudah dinormalisasi (setelah upah wajar keluarga dan sewa wajar). Pajak diabaikan agar sejalan dengan contoh WACC di bab 4. Dalam kenyataan pajak harus dikurangkan, dengan cara yang tergantung bentuk usaha (cek aturan terbaru). Arus kas dianggap diterima di akhir tahun.

| Juta rupiah | Th 1 | Th 2 | Th 3 | Th 4 | Th 5 |
|---|---|---|---|---|---|
| EBIT | 60 | 64 | 68 | 72 | 75 |
| Penyusutan | 12 | 12 | 13 | 13 | 14 |
| Belanja modal | (15) | (25) | (16) | (16) | (17) |
| Kenaikan modal kerja | (8) | (8) | (7) | (6) | (5) |
| **FCFF** | **49** | **43** | **58** | **63** | **67** |

Tahun 2 turun karena ada penggantian alat. Bagus kalau proyeksi memuat hal semacam ini. Arus kas yang naik mulus setiap tahun biasanya tanda proyeksi dibuat tanpa melihat keadaan.

### Proyeksi dimulai dari pendorong

Angka EBIT di tabel tidak boleh turun dari langit. Bangun dari **pendorong** (driver), yaitu hal nyata yang bisa dicek: jumlah batang atau pesanan, harga rata-rata, biaya bahan per unit, upah, dan kapasitas. Contoh bentuknya, dengan angka ilustrasi terpisah yang tidak dimaksudkan cocok dengan tabel di atas:

```
Penjualan    = 20.000 batang per bulan x Rp 3.750 x 12 bulan = Rp 900 juta
Biaya barang = 57% x penjualan
Beban tetap  = upah, sewa, listrik, dan lain-lain
EBIT         = penjualan - biaya barang - beban tetap - penyusutan
```

Dengan cara ini setiap angka bisa ditanya. Apakah 20.000 batang bisa diproduksi dengan cetakan dan orang yang ada? Kalau penjualan naik 8%, apakah perlu alat baru, sehingga belanja modal ikut naik? Apakah harga bisa naik mengikuti biaya parafin? Proyeksi yang menaikkan penjualan tanpa menambah kapasitas dan modal kerja adalah kesalahan yang paling umum. C02 bab anggaran dan C07 tentang kapasitas membantu di bagian ini.

Periode eksplisit sebaiknya berlanjut sampai usaha mencapai keadaan yang cukup stabil. Kalau tahun kelima masih tumbuh 30%, terminal value dengan g 4% akan melompat dari keadaan yang tidak wajar, jadi perpanjang proyeksinya.

### Mendiskontokan

WACC 17,5% dari bab 4.

| Tahun | FCFF | Faktor diskonto | Nilai sekarang |
|---|---|---|---|
| 1 | 49 | 0,8511 | 41,70 |
| 2 | 43 | 0,7243 | 31,15 |
| 3 | 58 | 0,6164 | 35,75 |
| 4 | 63 | 0,5246 | 33,05 |
| 5 | 67 | 0,4465 | 29,91 |
| **Jumlah** | | | **171,57** |

Semua dalam juta rupiah.

### Terminal value

Cara yang umum adalah perpetuitas bertumbuh (bab 2), sering disebut **Gordon growth**:

```
TV pada akhir tahun N = FCFF(N+1) / (WACC - g)
FCFF(N+1) = FCFF(N) x (1 + g)
```

Dengan g = 4%:

```
FCFF tahun 6 = 67 x 1,04 = 69,68
TV           = 69,68 / (0,175 - 0,04) = sekitar 516,15
PV dari TV   = 516,15 x 0,4465 = sekitar 230,45
```

Maka:

```
EV = 171,57 + 230,45 = sekitar Rp 402 juta
```

### Lihat porsinya

Terminal value menyumbang 230 dari 402, sekitar 57% dari nilai. Ini lazim. Artinya lebih dari separuh jawabanmu bergantung pada apa yang terjadi setelah tahun kelima, yang paling tidak kamu ketahui. Periksa terminal value dengan tiga pertanyaan:

1. Apakah g masuk akal selamanya? Ia tidak boleh melampaui pertumbuhan ekonomi nominal jangka panjang. Cek asumsi inflasi dan pertumbuhan yang terbaru.
2. Apakah FCFF tahun dasar normal? Kalau tahun 5 belanja modalnya kebetulan rendah, TV membengkak.
3. Apakah pertumbuhan didukung investasi? Tumbuh selamanya butuh modal tambahan. Belanja modal yang hanya sedikit di atas penyusutan dan modal kerja kecil harus sejalan dengan g.

Ada hubungan yang membantu: g kira-kira sama dengan tingkat reinvestasi dikali imbal hasil atas modal baru. Untuk tumbuh 4% dengan imbal hasil modal baru 20%, sekitar 20% dari EBIT setelah pajak perlu diinvestasikan kembali. Di tahun 5: (17 - 14 + 5) / 75 = sekitar 11%, yang menyiratkan imbal hasil atas modal baru sekitar 38%. Itu tinggi. Kalau kamu tidak bisa membenarkannya, naikkan investasi di tahun dasar atau turunkan g.

Sebagai uji, pakai reinvestasi 20%: FCFF dasar tahun 6 = 75 x 1,04 x 0,8 = 62,4, TV = 462, PV TV sekitar 206, sehingga EV turun menjadi sekitar Rp 378 juta. Kita tetap memakai Rp 402 juta sebagai kasus dasar di bawah, tetapi ingat bahwa angka ini cenderung di sisi atas.

## 10.4 Dari Enterprise Value ke Nilai Pemilik

### Jembatan

```
Nilai ekuitas = EV - utang berbunga + kas berlebih + aset non-operasi - kewajiban lain yang belum masuk arus kas
```

Untuk Pelita Jaya: utang bank Rp 28 juta. Kas buku Rp 52,7 juta, tetapi usaha butuh kas untuk berjalan. Misalkan kas operasi minimum Rp 40 juta (ilustrasi), sehingga kas berlebih Rp 12,7 juta.

```
Ekuitas = 402,0 - 28 + 12,7 = sekitar Rp 387 juta
```

Perhatikan kewajiban lain. Uang muka pelanggan Rp 5 juta sudah diterima tetapi barangnya belum dikirim. Pastikan biaya mengirimnya masuk di proyeksi. Kalau tidak, kurangkan. Utang usaha sudah masuk modal kerja, jadi jangan dikurangkan lagi.

Satu catatan tanggal: kas dan utang di sini diambil per 31 Januari 2027, sedangkan proyeksinya ilustrasi. Dalam valuasi sungguhan, keduanya harus pada tanggal yang sama.

### Lingkaran yang perlu disadari

Di bab 4, WACC dihitung dengan taksiran ekuitas Rp 200 juta. DCF sekarang menghasilkan sekitar Rp 387 juta. Bobotnya berubah: utang tinggal sekitar 7% dari total, dan WACC menjadi sekitar 17,7%. Selisihnya kecil di sini karena utang kecil. Di usaha yang utangnya besar, ulangi hitungan sampai nilai ekuitas yang dipakai di bobot mendekati hasil DCF. Cara lain: pakai struktur modal target.

Bedanya Rp 200 juta dengan Rp 387 juta bukan kesalahan otomatis. Rp 200 juta hanyalah taksiran kasar untuk mencari bobot. Tetapi perbedaan sebesar itu harus membuatmu memeriksa proyeksi: apakah EBIT realistis dan tanpa Pak Hasan bisa dicapai?

### Nilai untuk seluruh pemilik bukan nilai untuk satu porsi

Ekuitas Rp 387 juta tidak berarti porsi 20% bisa dijual Rp 77 juta. Pemegang porsi kecil tidak bisa menentukan gaji, pembagian, atau penjualan aset. Pembeli akan meminta potongan (10.7).

## 10.5 Sensitivitas dan Skenario

### Tabel dua arah

EV dalam juta rupiah, memakai model FCFF di atas:

| WACC \ g | 2% | 4% | 6% |
|---|---|---|---|
| 16% | 411 | 455 | 516 |
| 17,5% | 368 | 402 | 447 |
| 19% | 334 | 360 | 394 |
| 21% | 297 | 316 | 340 |

Rentangnya kira-kira dari Rp 297 juta sampai Rp 516 juta, dan hanya dua asumsi yang digerakkan. Valuasi yang disajikan sebagai "Rp 402.021.115" adalah kepalsuan presisi.

### Skenario yang menggerakkan beberapa hal sekaligus

Ilustrasi terpisah. Skenario buruk: EBIT 25% lebih rendah, misalnya karena harga bahan naik dan pelanggan besar pergi, dengan g 2%. Skenario baik: EBIT 15% lebih tinggi dengan g 5%. Belanja modal dan modal kerja dibiarkan sama, dan WACC 17,5%.

| Skenario | EV | Nilai ekuitas |
|---|---|---|
| Buruk | sekitar 261 | sekitar 245 |
| Dasar | sekitar 402 | sekitar 387 |
| Baik | sekitar 497 | sekitar 481 |

Angka dalam juta rupiah. Kalau kamu harus memberi satu kalimat kepada keluarga: "Dengan asumsi ini, nilai porsi seluruh pemilik kira-kira Rp 250 sampai 480 juta, dengan titik tengah sekitar Rp 390 juta, sebelum potongan karena ketergantungan pada Pak Hasan yang belum dihitung penuh."

### Apa yang menggerakkan nilai

Periksa mana yang paling berpengaruh, lalu tanyakan mana yang bisa kamu ubah: harga jual, margin, cacat produksi, perputaran stok, umur piutang, ketergantungan pada pelanggan dan orang kunci. Valuasi paling berguna bukan sebagai angka jual, tetapi sebagai peta perbaikan. Kalau modal kerja yang dibutuhkan turun Rp 3 juta per tahun selama lima tahun, atau EBIT naik Rp 5 juta, lihat berapa nilainya berubah.

### Membalik pertanyaan: harga menyiratkan apa

Kadang kamu lebih mudah menguji harga daripada menebak nilai. Cara ini sering disebut **reverse valuation** atau reverse DCF: mulai dari harga, lalu cari asumsi yang membuatnya masuk akal.

Misalkan ada yang menawar Rp 700 juta untuk seluruh ekuitas. EV yang tersirat adalah 700 + 28 - 12,7 = sekitar Rp 715 juta. Dengan WACC 17,5%, g 4%, serta penyusutan, belanja modal, dan modal kerja yang sama, EBIT setiap tahun harus sekitar 1,67 kali proyeksi dasar, yaitu kira-kira Rp 100 juta di tahun pertama sampai Rp 125 juta di tahun kelima.

Sekarang perdebatannya menjadi konkret. Bisakah EBIT ternormalisasi naik dua pertiga? Dari mana: harga, volume, atau efisiensi? Apa buktinya? Kalau pembeli punya jaringan yang membuat itu mungkin, sebagian kenaikan itu adalah nilai yang ia ciptakan sendiri, dan penjual tidak bisa menuntut seluruhnya.

Cara yang sama berguna saat kamu sendiri hendak membeli usaha atau porsi orang lain. Sebelum terpikat cerita penjual, hitung arus kas yang dituntut harganya.

### Berapa nilai sebuah perbaikan

Dengan model yang sudah jadi, kamu bisa menaksir nilai perbaikan. Ilustrasi terpisah, dibandingkan dengan kasus dasar Rp 402 juta:

| Perbaikan | Tambahan EV (juta) |
|---|---|
| EBIT naik Rp 5 juta setiap tahun, seterusnya | sekitar 33 |
| Kebutuhan tambahan modal kerja turun Rp 3 juta setiap tahun, seterusnya | sekitar 20 |
| Penghematan modal kerja yang sama, hanya lima tahun | sekitar 9 |

Perbaikan yang bertahan jauh lebih bernilai daripada yang sementara. Itu sebabnya menulis takaran dan prosedur, sehingga mutu tetap terjaga siapa pun yang bekerja, bisa lebih bernilai daripada satu kali pesanan besar. Bandingkan juga tambahan nilai dengan biaya memperolehnya, seperti proyek biasa di bab 5.

## 10.6 Multiple: Membandingkan dengan yang Lain

### Gagasannya

**Multiple** adalah rasio nilai terhadap suatu ukuran usaha. Kalau usaha serupa diperdagangkan pada empat kali laba, usahamu ditaksir empat kali labanya.

| Multiple | Rumus | Catatan |
|---|---|---|
| EV/EBITDA | EV dibagi EBITDA | Umum; tidak terpengaruh struktur utang; mengabaikan belanja modal |
| EV/EBIT | EV dibagi EBIT | Memperhitungkan penyusutan |
| P/E | Nilai ekuitas dibagi laba bersih | Dipengaruhi utang dan pajak |
| EV/Penjualan | EV dibagi penjualan | Dipakai saat laba belum ada; paling kasar |
| P/B | Nilai ekuitas dibagi nilai buku | Relevan untuk usaha padat aset |

**EBITDA** adalah laba sebelum bunga, pajak, penyusutan, dan amortisasi. Ia bukan arus kas: belanja alat dan modal kerja belum dikurangi.

### Contoh

EBITDA tahun 1 Pelita Jaya = 60 + 12 = Rp 72 juta. Multiple berikut **karangan** untuk latihan.

| EV/EBITDA | EV | Ekuitas (setelah utang 28, kas berlebih 12,7) |
|---|---|---|
| 3 kali | 216 | sekitar 201 |
| 4 kali | 288 | sekitar 273 |
| 5 kali | 360 | sekitar 345 |

Angka dalam juta rupiah. DCF menghasilkan EV 402, setara 5,6 kali EBITDA tahun pertama. Itu di atas rentang multiple ilustrasi. Perbedaan seperti ini adalah pertanyaan, bukan kegagalan: mungkin proyeksi DCF terlalu optimistis, mungkin WACC terlalu rendah untuk usaha sekecil ini, atau pembandingnya tidak cocok.

### Masalah dengan pembanding

- Perusahaan publik jauh lebih besar, lebih terdiversifikasi, dan sahamnya likuid. Multiple-nya hampir selalu perlu dipotong untuk usaha kecil.
- Data transaksi usaha kecil sulit didapat dan sering tidak lengkap. Cerita "usaha tetangga dijual lima kali laba" tidak menjelaskan laba yang mana dan apa saja yang ikut dijual.
- Multiple memuat asumsi pasar tentang pertumbuhan dan risiko. Meminjam multiple berarti meminjam asumsinya.
- Definisi harus sama: laba sebelum atau sesudah gaji pemilik? Tahun lalu atau tahun depan?

### Aturan praktis

Gunakan multiple sebagai pemeriksa kewajaran untuk DCF, bukan sebagai pengganti. Ambil median dari beberapa pembanding, bukan angka yang paling menyenangkan. Sebutkan tanggal datanya dan cek yang terbaru.

## 10.7 Pendekatan Aset, Diskon, dan Premi

### Nilai aset bersih yang disesuaikan

**Adjusted net asset value** menilai tiap aset dan kewajiban pada nilai sekarang. Dari neraca baku per 31 Januari 2027, dengan penyesuaian ilustrasi:

| Pos | Buku (juta) | Disesuaikan (juta) | Alasan |
|---|---|---|---|
| Kas | 52,7 | 52,7 | Apa adanya |
| Piutang | 20,0 | 18,0 | Sebagian mungkin macet |
| Persediaan bahan baku | 23,0 | 21,0 | Ada yang rusak atau tidak terpakai |
| Persediaan barang jadi | 18,0 | 15,0 | Warna atau model lama |
| Sewa dibayar di muka | 11,0 | 11,0 | Asumsi masih bisa dinikmati |
| Peralatan neto | 53,0 | 45,0 | Harga jual bekas lebih rendah |
| **Total aset** | **177,7** | **162,7** | |
| Total liabilitas | 61,5 | 61,5 | |
| **Aset bersih** | **116,2** | **101,2** | |

Aset bersih Rp 101 juta jauh di bawah DCF Rp 387 juta. Selisihnya adalah nilai dari kemampuan menghasilkan arus kas: pelanggan, resep, reputasi, tim. Itu yang sering disebut **goodwill**. Selisih ini hanya nyata bila arus kasnya bertahan tanpa pemilik lama.

**Nilai likuidasi** adalah uang yang didapat kalau semua dijual cepat lalu kewajiban dibayar. Biasanya lebih rendah lagi. Ia menjadi lantai kasar. Usaha yang nilai DCF-nya di bawah nilai likuidasi lebih berharga kalau ditutup secara tertib.

### Potongan untuk ketidaklikuidan, minoritas, dan orang kunci

- **Discount for lack of marketability**: porsi usaha tertutup sulit dijual.
- **Minority discount**: porsi kecil tanpa kendali bernilai lebih rendah per persen.
- **Control premium**: pembeli kendali mau membayar lebih karena bisa mengubah cara usaha dijalankan.
- **Key person discount**: nilai dipotong karena ketergantungan pada satu orang.

Besarnya tidak ada rumus pasti dan bergantung pada keadaan. Contoh ilustrasi terpisah: porsi 20% Sari dari ekuitas Rp 387 juta secara proporsional Rp 77,4 juta. Dengan potongan minoritas dan ketidaklikuidan gabungan 30%, menjadi sekitar Rp 54,2 juta. Potongan seperti ini sah secara logika, tetapi di keluarga bisa terasa seperti hukuman. Sepakati **rumus penilaian** dan potongannya sebelum ada yang ingin keluar, idealnya tertulis di perjanjian pemegang saham (cek aturan terbaru).

Hati-hati menghitung ganda. Kalau risiko ukuran sudah masuk ke WACC lewat premi 5 poin di bab 4, potongan besar lagi untuk risiko yang sama menghukum dua kali.

### Nilai dan harga saat bernegosiasi

Penjual membawa nilai ia sendiri, pembeli membawa nilainya. Kesepakatan terjadi kalau ada rentang yang tumpang tindih. Cara menjembatani antara lain **earn-out**: sebagian harga dibayar belakangan bila target tercapai. Ia mengurangi perdebatan soal proyeksi, tetapi memunculkan perdebatan soal pengukuran. Negosiasinya dibahas di C12.

### Merangkum beberapa metode

Setelah menghitung dengan beberapa cara, letakkan hasilnya berdampingan. Angka ekuitas Pelita Jaya dari bab ini, dalam juta rupiah dan semuanya ilustrasi:

| Metode | Bawah | Atas | Membaca hasilnya |
|---|---|---|---|
| Aset bersih disesuaikan | sekitar 101 | 116 (buku) | Lantai; tidak menghargai kemampuan menghasilkan |
| Multiple EV/EBITDA 3 sampai 5 kali | sekitar 201 | sekitar 345 | Bergantung pada pembanding karangan |
| DCF tiga skenario | sekitar 245 | sekitar 481 | Bergantung pada proyeksi dan WACC |

Orang sering menyebut bagan seperti ini **football field**, karena tiap metode digambar sebagai batang rentang yang berjajar. Jangan asal merata-ratakan ketiganya. Rata-rata metode yang salah tetap salah. Jelaskan mengapa berbeda, lalu pilih bobot berdasarkan keadaan. Untuk usaha yang masih berjalan dan akan diteruskan, DCF memberi gambaran paling lengkap, dengan syarat proyeksinya diuji. Multiple di bawah DCF menandakan proyeksi mungkin terlalu percaya diri. Aset bersih jauh di bawah keduanya menandakan sebagian besar nilai bergantung pada orang, pelanggan, dan pengetahuan yang bisa hilang.

Dengan melihat ketiganya, rentang yang layak dibicarakan untuk nilai berdiri sendiri mungkin sekitar Rp 250 sampai 390 juta: batas atas DCF skenario baik dianggap belum terbukti, dan aset bersih dipakai hanya sebagai lantai. Ini pertimbangan, bukan hasil rumus. Orang lain boleh menimbang berbeda, asal alasannya ditulis.

### Memeriksa proyeksi dengan sejarah

Sebelum mempercayai DCF, bandingkan proyeksi dengan apa yang pernah terjadi:

- Apakah EBIT tahun pertama mendekati laba ternormalisasi 12 bulan terakhir? Lonjakan butuh penjelasan.
- Apakah belanja modal sebanding dengan riwayat penggantian alat?
- Apakah umur piutang dan persediaan yang diasumsikan pernah benar-benar dicapai?
- Apakah kapasitas produksi dan jam orang cukup untuk volume yang diproyeksikan?

Kalau riwayat belum ada, itu temuan tersendiri. Mulai pencatatan sekarang. Setahun catatan yang rapi bisa mempersempit rentang valuasi lebih banyak daripada rumus yang lebih canggih, dan calon pembeli atau pemberi pinjaman akan menghargainya.

### Kesalahan khas saat membeli dan menjual

Penjual cenderung menghargai masa lalu: jerih payah, uang yang sudah ditanam, dan nama baik. Pembeli membayar masa depan. Uang yang sudah keluar tidak menambah nilai kalau tidak menghasilkan arus kas, sejalan dengan gagasan sunk cost di bab 6. Sebaliknya, pembeli cenderung menghargai hanya apa yang bisa dibuktikan dan menganggap nol apa yang tidak tertulis. Dokumentasi resep, daftar supplier, dan catatan pelanggan menjembatani kedua sudut pandang itu.

Ada pula bias jangkar. Angka pertama yang disebut, entah oleh tetangga atau penawar, cenderung menempel. Lindungi diri dengan menghitung rentangmu sebelum mendengar angka orang lain.

## 10.8 Valuasi Software, Media, dan AI

### Kesulitan khas

Studio Kanvas (fiktif) punya tiga sumber nilai yang berbeda: proyek pesanan (arus kas lebih bisa diperkirakan tetapi bergantung pada orang), produk berlangganan (pendapatan berulang tetapi ada churn, yaitu pelanggan yang berhenti), dan unit media atau AI yang belum menghasilkan.

Nilai masing-masing terpisah, lalu jumlahkan. Cara ini disebut **sum of the parts**. Ilustrasi terpisah:

| Bagian | Metode | Nilai (juta) |
|---|---|---|
| Proyek pesanan | DCF atau multiple laba rendah | 600 |
| Produk berlangganan | Multiple pendapatan berulang | 400 |
| Unit AI | Skenario berbobot peluang | 190 |
| Kas berlebih dikurangi utang | Apa adanya | 100 |
| **Total ekuitas** | | **1.290** |

Unit AI dihitung dengan skenario. Misalkan peluang berhasil 20% dengan nilai sekarang Rp 1.200 juta, peluang hasil kecil 30% dengan nilai Rp 100 juta, dan gagal 50% dengan kehilangan sisa biaya Rp 160 juta (semua sudah dalam nilai sekarang). Nilai harapannya 0,2 x 1.200 + 0,3 x 100 - 0,5 x 160 = 240 + 30 - 80 = Rp 190 juta. Angka ini sangat peka terhadap peluang yang kamu pilih. Kalau peluang berhasil 10% dan sisanya pindah ke gagal, hasilnya 120 + 30 - 96 = Rp 54 juta.

Harga model AI, biaya komputasi, aturan platform, dan multiple di pasar berubah cepat. Cek yang terbaru dan tuliskan tanggalnya.

### Valuasi saat mencari modal

```
nilai sesudah pendanaan (post-money) = nilai sebelum pendanaan (pre-money) + modal baru
porsi investor = modal baru / post-money
```

Contoh: pre-money Rp 2.000 juta, investor menaruh Rp 500 juta. Post-money Rp 2.500 juta dan porsi investor 20%. Angka pre-money yang tinggi bukan satu-satunya yang penting. Hak investor, urutan pembayaran saat penjualan, dan syarat lain bisa mengubah siapa menerima berapa. Minta pendapat hukum sebelum menandatangani.

### Pelajaran dari kasus nyata

WeWork pada 2019 sempat dinilai sekitar US$47 miliar dalam pendanaan swasta. Ketika bersiap mencatatkan saham, calon investor publik mempersoalkan kerugiannya, kewajiban sewanya, dan tata kelolanya. Penawaran saham itu ditarik dan valuasinya turun sangat jauh. Pelajarannya: angka dari satu putaran pendanaan adalah harga yang disepakati pada syarat tertentu, bukan bukti nilai. Cerita pertumbuhan tetap harus berujung pada arus kas.

## 10.9 Keterbatasan Valuasi Usaha Kecil

1. **Data tipis dan kurang andal.** Pencatatan campur dengan rumah tangga, riwayat pendek, dan sering tidak diaudit.
2. **Tidak ada harga pasar** untuk mengecek hasil.
3. **Beta dan WACC pinjaman**, dengan premi yang merupakan pertimbangan (bab 4).
4. **Terminal value dominan.**
5. **Ketergantungan pada orang.** Nilai bisa hilang bersama satu orang.
6. **Bias penyusun.** Penjual optimistis, pembeli pesimistis. Kamu yang akan mewarisi punya kepentingan juga.
7. **Potongan subjektif.**
8. **Pajak dan hukum** memengaruhi nilai bersih yang diterima. Cek aturan terbaru.

Cara bertahan: sajikan rentang, tunjukkan asumsi, pakai lebih dari satu metode, catat siapa menyusun dan kapan, dan tinjau ulang setiap tahun. Untuk transaksi yang nyata, perkara waris, sengketa, atau pinjaman besar, gunakan penilai berizin dan konsultan pajak atau hukum.

Valuasi memberi tahu apa yang harus benar agar suatu angka masuk akal. Kalau seseorang menawarkan Rp 700 juta untuk Pelita Jaya, jangan langsung bertanya "apakah ini bagus". Tanyakan: arus kas berapa yang harus tercapai agar harga itu wajar, dan bisakah itu terjadi tanpa Pak Hasan?

### Menyajikan hasil kepada keluarga

Valuasi mudah disalahpahami. Orang tua bisa mendengar angka rendah sebagai penilaian atas kerja seumur hidupnya, dan angka tinggi sebagai uang yang sudah tersedia. Susun penyajiannya dalam satu halaman:

1. **Tujuan dan tanggal.** "Untuk perencanaan penerus, bukan untuk menjual."
2. **Rentang dan titik tengah**, bukan satu angka.
3. **Tiga asumsi terpenting** dalam bahasa sehari-hari, misalnya "usaha tetap menghasilkan kira-kira sebesar ini setelah semua yang bekerja digaji".
4. **Apa yang menaikkan dan menurunkan nilai.**
5. **Apa yang belum diketahui.**

Hindari kalimat "usaha kita bernilai sekian". Lebih tepat: "kalau hal-hal ini benar, pihak yang rasional mungkin menghargainya di kisaran sekian". Nilai itu bukan uang di tangan. Untuk mendapatkannya harus ada pembeli, syarat yang disepakati, pajak yang dibayar, dan sering kali masa peralihan.

### Valuasi sebagai rencana penerus

Untuk calon penerus, manfaat terbesar valuasi bukan angka hari ini, tetapi arah. Tulis tiga sampai lima hal yang akan menaikkan nilai dalam tiga tahun, lengkap dengan ukuran dan penanggung jawabnya. Contoh ilustrasi:

| Perbaikan | Ukuran | Mengapa menaikkan nilai |
|---|---|---|
| Dokumentasi takaran dan proses | Orang kedua bisa membuat batch lolos mutu | Risiko orang kunci turun |
| Menyebar pelanggan | Porsi pembeli terbesar turun | Arus kas lebih stabil |
| Merapikan pembukuan | Laporan bulanan selesai tepat waktu | Proyeksi lebih dipercaya |
| Memperpendek piutang dan stok | Hari piutang dan hari persediaan turun | Kas bebas naik |
| Mengurangi cacat | Persentase cacat turun | Margin naik |

Ulangi valuasi setiap tahun dengan cara yang sama. Kalau nilainya naik karena perbaikan nyata, bukan karena asumsi g yang kamu naikkan sendiri, kamu punya bukti kemajuan yang bisa ditunjukkan kepada ayahmu. Pisahkan juga kontribusi perubahan asumsi pasar, misalnya suku bunga, dari perubahan yang kamu buat, supaya keluarga tidak mengira semua kenaikan atau penurunan berasal dari kerjamu.

### Pertanyaan yang biasa muncul

**"Kenapa hasilnya tidak bisa satu angka saja?"** Karena masa depan tidak satu. Untuk transaksi, angka akhirnya memang satu, tetapi ia lahir dari kesepakatan di dalam rentang.

**"Tanah dan rumah tempat produksi ikut dihitung?"** Tergantung apakah aset itu dijual bersama usaha. Kalau tidak ikut dan tetap milik keluarga, arus kas usaha harus menanggung sewa wajarnya, dan nilai tanahnya tidak ditambahkan. Kalau ikut, nilainya bisa ditambahkan terpisah dan sewa wajar tidak lagi dikurangkan. Jangan menghitung keduanya.

**"Usaha rugi berarti nilainya nol?"** Tidak selalu. Asetnya masih bisa dijual, dan kerugian mungkin sementara. Tetapi nilai di atas aset bersih butuh alasan yang jelas mengapa arus kas akan berbalik.

**"Bagaimana kalau WACC diperdebatkan?"** Tunjukkan tabel dua arah di 10.5 dan cari tingkat yang membuat keputusan berubah. Kalau keputusan sama di seluruh rentang yang masuk akal, perdebatannya boleh dihentikan.

**"Perlukah membayar penilai?"** Untuk memahami usaha dan merencanakan perbaikan, hitunganmu sendiri sudah berguna. Untuk transaksi, waris, sengketa, atau urusan pajak, penilai dan konsultan memberi kepastian metode dan posisi yang lebih bisa diterima pihak lain.

## 10.10 Studi Kasus

### Kasus 1: Saudara ingin menjual porsinya (fiktif, ilustrasi terpisah)

Sari, 20%, ingin dibeli porsinya. Ia mendengar usaha sejenis dijual lima kali laba dan menghitung 5 x 190 juta x 20% = Rp 190 juta.

Yang perlu diperiksa:

- Laba 190 juta belum dinormalisasi. Setelah normalisasi (10.2), Rp 63 juta.
- "Lima kali laba" tidak jelas: laba apa, kapan, dan apakah utang ikut.
- DCF dasar memberi ekuitas sekitar Rp 387 juta, porsi proporsional Rp 77 juta, sebelum potongan.
- Kemampuan bayar: membayar Rp 70 juta sekaligus akan menguras cadangan. Cicilan dua atau tiga tahun dengan bunga yang disepakati lebih realistis, dan itu keputusan pendanaan (bab 8).

Usulan: sepakati metode dan normalisasi bersama, minta penilai independen bila masih berbeda, dan tulis jadwal pembayaran.

### Kasus 2: Tawaran dari distributor (fiktif, ilustrasi terpisah)

Sebuah distributor menawarkan Rp 300 juta untuk seluruh usaha, dengan syarat Pak Hasan bekerja dua tahun. Nilai berdiri sendiri (DCF) sekitar Rp 387 juta.

Tawaran ini tampak di bawah nilai. Tetapi DCF mengasumsikan keluarga mampu menjalankan rencana. Kalau penerus belum siap dan pengetahuan belum berpindah, skenario buruk (sekitar Rp 245 juta) lebih mungkin daripada yang kamu kira. Faktor lain: apakah Rp 300 juta itu tunai, atau sebagian earn-out; apakah utang dan kas ikut; apa yang terjadi pada pekerja. Jawaban yang baik membandingkan tawaran dengan nilai berbobot skenario, bukan dengan angka dasar saja.

### Kasus 3: Investor untuk Studio Kanvas (fiktif, ilustrasi terpisah)

Investor menawarkan Rp 300 juta untuk 30%. Itu menyiratkan post-money Rp 1.000 juta dan pre-money Rp 700 juta. Pendiri menilai sum of the parts Rp 1.290 juta. Selisihnya harus dibahas: investor mungkin memberi unit AI nilai mendekati nol, memotong untuk ketergantungan pada pendiri, atau sekadar menawar. Sebelum menolak, hitung: apakah Rp 300 juta itu membuat nilai tumbuh cukup sehingga 70% sesudahnya lebih berharga daripada 100% tanpa modal baru?

### Kasus 4: Valuasi yang basi (fiktif, ilustrasi terpisah)

Sebuah usaha katering menilai dirinya Rp 600 juta tiga tahun lalu, saat melayani dua pelanggan kantor besar. Pemiliknya masih memakai angka itu ketika seorang keponakan ingin membeli 25% porsi seharga Rp 150 juta. Sejak itu satu pelanggan besar berhenti, dapur butuh renovasi, dan biaya pinjaman berubah.

Angka lama tidak salah pada tanggalnya. Ia salah karena dipakai tanpa asumsinya. Langkah yang benar: susun ulang laba ternormalisasi 12 bulan terakhir, masukkan biaya renovasi ke arus kas, perbarui tingkat diskonto, lalu terapkan potongan untuk porsi minoritas. Si keponakan berhak melihat asumsi itu. Kalau hasil baru jauh di bawah Rp 600 juta, lebih baik mengetahuinya sebelum uang berpindah daripada menjadi sumber sengketa keluarga sesudahnya.

## 10.11 Proyek Penutup Matkul

Silabus C03 meminta analisis kelayakan satu investasi pabrik (misalnya alat tuang atau mesin cetak lilin, angka ilustrasi) atau produk baru software company, lengkap dengan skenario dan rekomendasi. Gunakan kerangka ini:

1. Keputusan yang diminta dalam satu kalimat.
2. Arus kas tambahan, termasuk modal kerja dan nilai sisa (bab 6).
3. Biaya modal yang dipakai dan alasannya (bab 4).
4. NPV, IRR, payback, dan kapan masing-masing menyesatkan (bab 5).
5. Sensitivitas dan tiga skenario.
6. Sumber dana dan proyeksi kas (bab 7 dan 8).
7. Dampak pada pembagian kepada pemilik (bab 9).
8. Dampak pada nilai usaha (bab ini).
9. Rekomendasi, risiko utama, dan kondisi yang membuatmu berubah pikiran.

Batasi empat sampai enam halaman. Dosen akan mempertanyakannya.

## 10.12 Kesalahan Umum

1. **Menilai dari laba yang belum dinormalisasi.**
2. **Mencampur EV dan nilai ekuitas**, lalu lupa utang.
3. **Mencampur FCFF dengan biaya ekuitas**, atau sebaliknya.
4. **g terlalu tinggi** atau tidak didukung investasi.
5. **Memilih multiple yang paling menyenangkan.**
6. **Menyajikan satu angka presisi.**
7. **Menganggap porsi kecil bernilai proporsional penuh.**
8. **Menghitung risiko yang sama dua kali.**
9. **Menganggap harga pendanaan sebagai nilai pasti.**
10. **Lupa tanggal.** Valuasi lama yang dipakai lagi tanpa diperbarui menyesatkan.

## Rangkuman

- Nilai, harga, dan nilai buku berbeda. Tujuan valuasi menentukan cara menghitung.
- Normalkan laba dulu: upah wajar, sewa wajar, pos sekali jalan, pengeluaran pribadi.
- DCF: FCFF eksplisit ditambah terminal value, didiskontokan dengan WACC, menghasilkan EV. Ekuitas = EV - utang + kas berlebih.
- Terminal value sering lebih dari separuh nilai, jadi periksa g, tahun dasar, dan reinvestasi.
- Multiple berguna untuk memeriksa kewajaran, bukan pengganti berpikir.
- Aset bersih dan likuidasi memberi lantai.
- Porsi minoritas dan tidak likuid bernilai lebih rendah secara logika. Sepakati aturannya sebelum dibutuhkan.
- Sajikan rentang, asumsi, dan tanggal. Libatkan penilai untuk transaksi nyata.
- Gunakan hasilnya sebagai peta perbaikan: ukur apa yang menaikkan nilai, kerjakan, lalu hitung ulang dengan cara yang sama setiap tahun.

## Glosarium

- **Adjusted net asset value**: aset bersih setelah tiap pos disesuaikan ke nilai sekarang.
- **Control premium**: tambahan harga untuk memperoleh kendali.
- **DCF**: nilai sekarang arus kas masa depan.
- **Earn-out**: bagian harga yang dibayar bila target tercapai.
- **EBITDA**: laba sebelum bunga, pajak, penyusutan, dan amortisasi.
- **Enterprise value (EV)**: nilai kegiatan usaha bagi semua penyedia dana.
- **FCFF**: arus kas bebas bagi semua penyedia dana.
- **Goodwill**: nilai di atas aset bersih yang dapat diidentifikasi.
- **Key person risk**: risiko ketergantungan pada orang tertentu.
- **Multiple**: rasio nilai terhadap ukuran usaha.
- **Normalisasi**: penyesuaian laporan agar mencerminkan operasi wajar.
- **Post-money, pre-money**: nilai sesudah dan sebelum modal baru.
- **Sum of the parts**: menilai tiap bagian lalu menjumlahkan.
- **Terminal value**: nilai arus kas setelah periode proyeksi.

## Soal Latihan

### Bagian A: Konsep

1. Bedakan nilai, harga, dan nilai buku.
2. Mengapa usaha yang sama bisa bernilai berbeda bagi dua pembeli?
3. Mengapa terminal value perlu diperiksa paling keras?
4. Sebutkan tiga pos normalisasi dan arah pengaruhnya pada nilai.
5. Kapan nilai likuidasi lebih relevan daripada DCF?

### Bagian B: Hitungan

Semua angka ilustrasi terpisah.

6. FCFF tahun 1 sampai 3: Rp 40, 50, 60 juta. g sesudahnya 3%, WACC 18%. Hitung EV.
7. Dari soal 6, utang Rp 50 juta dan kas berlebih Rp 10 juta. Hitung nilai ekuitas.
8. EBITDA Rp 80 juta, multiple EV/EBITDA 4, utang Rp 30 juta, kas berlebih Rp 5 juta. Hitung nilai ekuitas.
9. Laba usaha tercatat Rp 150 juta. Upah wajar pemilik Rp 72 juta belum dibebankan, sewa wajar Rp 10 juta belum dibebankan, pendapatan sekali jalan bersih Rp 15 juta, biaya pribadi tercatat Rp 8 juta. Hitung laba ternormalisasi.
10. Pre-money Rp 1.500 juta, investor menaruh Rp 250 juta. Hitung porsi investor.
11. Ekuitas Rp 500 juta. Porsi 25%, potongan gabungan 30%. Hitung nilai porsinya.

### Bagian C: Kasus

12. Seseorang menawarkan Rp 700 juta untuk ekuitas Pelita Jaya dengan data di bab ini. Tulis apa yang harus benar agar harga itu wajar, dan apa yang akan kamu periksa.
13. Studio Kanvas diminta menilai unit AI yang belum berpendapatan. Susun skenario dengan peluang dan nilainya, lalu jelaskan seberapa yakin kamu.

## Tugas Lapangan: Lembar Nilai Satu Halaman

1. Susun normalisasi laba 12 bulan terakhir. Kalau catatan kurang, tandai tebakan.
2. Buat proyeksi FCFF lima tahun dalam tiga skenario.
3. Hitung EV dan ekuitas dengan DCF, lalu cek dengan aset bersih.
4. Tulis lima hal yang paling memengaruhi nilai dan yang bisa kamu perbaiki.
5. Tulis satu kalimat kesimpulan berupa rentang.
6. Simpan dengan tanggal, dan jadwalkan peninjauan setahun lagi.

Angka ini sensitif. Diskusikan dengan pemilik sebelum membagikannya kepada siapa pun.

## Bacaan Lanjutan

- Tim Koller, Marc Goedhart, dan David Wessels, *Valuation*.
- Aswath Damodaran, *Investment Valuation*.
- Aswath Damodaran, *The Little Book of Valuation*.
- Jonathan Berk dan Peter DeMarzo, *Corporate Finance*.
