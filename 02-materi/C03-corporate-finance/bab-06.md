# Bab 6. Arus Kas Proyek dan Analisis Risiko

> C03 Corporate Finance. Bab 5 memberimu alat ukur. Bab ini mengajarkan cara mengisi alat itu dan cara menguji seberapa rapuh hasilnya. Semua angka usaha adalah **angka ilustrasi** (ilustrasi terpisah), bukan data Pelita Jaya atau Studio Kanvas yang sebenarnya.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menentukan arus kas mana yang relevan untuk sebuah proyek dan mana yang tidak.
2. Menyusun free cash flow dari rencana penjualan, biaya, pajak, modal kerja, dan belanja modal.
3. Menangani penyusutan, nilai akhir, kanibalisasi, biaya peluang, dan sunk cost dengan benar.
4. Melakukan analisis sensitivitas, titik impas, dan skenario.
5. Memakai probabilitas dan pohon keputusan sederhana untuk menilai pilihan bertahap.
6. Mengubah hasil analisis menjadi syarat, pemicu, dan aturan berhenti.

## Cara Belajar Bab Ini

Bab ini paling baik dipelajari dengan spreadsheet. Bangun satu lembar berisi **asumsi** di satu tempat dan **hitungan** di tempat lain, sehingga satu angka asumsi bisa diubah tanpa menyentuh rumus. Sediakan dua minggu. Kerjakan kasus mesin cetak di 6.4 sampai 6.8 dari nol, karena seluruh analisis risiko bertumpu pada kasus itu.

## 6.1 Arus Kas, Bukan Laba

Nilai berasal dari kas yang bisa dipakai, bukan dari angka laba. Kamu sudah melihat di C01 bahwa usaha yang untung bisa kehabisan kas. Untuk proyek, tiga hal membuat laba dan kas berbeda jauh:

- **Penyusutan** mengurangi laba tetapi tidak mengeluarkan uang.
- **Belanja modal** mengeluarkan uang sekaligus tetapi dibebankan ke laba sedikit demi sedikit.
- **Modal kerja** seperti stok dan piutang menyerap uang tanpa muncul sebagai beban.

### Arus kas tambahan

Prinsip utamanya adalah **incremental cash flow** (arus kas tambahan):

```
Arus kas proyek = arus kas usaha DENGAN proyek - arus kas usaha TANPA proyek
```

Semua pertanyaan "apakah ini dihitung?" bisa dijawab dengan rumus itu. Kalau sebuah uang akan keluar atau masuk dengan jumlah yang sama, ada atau tidak ada proyek, ia tidak relevan.

### Daftar relevan dan tidak

| Pos | Dihitung? | Alasan |
|---|---|---|
| Harga mesin, ongkos kirim, pemasangan | Ya | Keluar hanya karena proyek |
| Pelatihan dan percobaan produksi | Ya | Sama |
| Tambahan stok dan piutang | Ya | Kas yang tertahan |
| Survei pasar yang sudah dibayar | Tidak | Sudah keluar (sunk) |
| Ruang sendiri yang bisa disewakan | Ya | Ada pendapatan yang dikorbankan |
| Gaji karyawan lama yang tidak berubah | Tidak | Tetap keluar tanpa proyek |
| Jam lembur tambahan | Ya | Muncul karena proyek |
| Alokasi listrik atau overhead menurut rumus akuntansi | Hanya bagian yang benar-benar bertambah | Alokasi bukan pengeluaran |
| Penjualan produk lama yang berkurang | Ya, sebagai pengurang | Akibat proyek |
| Bunga pinjaman | Tidak di arus kas | Sudah ada di tingkat diskonto |

### Sunk cost

**Sunk cost** adalah biaya yang sudah terjadi dan tidak bisa ditarik kembali. Kalau Dina sudah membayar Rp 2 juta untuk survei pesanan, uang itu hilang baik mesin dibeli maupun tidak. Ia tidak boleh memengaruhi keputusan.

Ini mudah dipahami dan sulit dijalankan. Makin banyak uang, waktu, atau gengsi yang sudah keluar, makin berat berkata "cukup". Kalimat penjaganya: "Kalau hari ini kita belum mengeluarkan apa-apa, apakah kita akan mengeluarkan sisanya untuk memperoleh hasil ini?"

### Biaya peluang

**Opportunity cost** (biaya peluang) adalah hasil terbaik yang dikorbankan. Contoh: ruang belakang dipakai untuk mesin, padahal bisa disewakan Rp 500.000 per bulan. Proyek menanggung Rp 6 juta per tahun walaupun tidak ada uang yang dibayarkan. Waktu Pak Hasan untuk menyetel mesin juga biaya peluang, terutama bila produksi rutin terganggu.

### Kanibalisasi dan efek samping

**Cannibalization** terjadi saat produk baru mengambil penjualan produk lama. Kalau lilin hias baru terjual 1.000 lusin dan 300 di antaranya adalah pembeli yang tadinya membeli lilin biasa, yang benar-benar tambahan hanya margin lilin hias dikurangi margin yang hilang dari 300 lusin itu.

Sebaliknya, ada efek pendukung: produk baru membawa pelanggan yang juga membeli produk lama. Masukkan hanya bila ada dasar untuk menaksirnya.

Perhatikan pula: kalau pesaing akan merebut pembeli lilin biasa itu seandainya kamu tidak meluncurkan produk baru, penjualan lama itu memang akan hilang juga, sehingga tidak boleh dibebankan penuh ke proyek.

## 6.2 Free Cash Flow

**Free cash flow** (FCF, arus kas bebas) proyek adalah kas yang tersisa bagi seluruh penyedia dana setelah biaya operasi, pajak, dan investasi yang diperlukan.

```
EBIT  = penjualan - biaya tunai operasi - penyusutan
NOPAT = EBIT x (1 - t)
FCF   = NOPAT + penyusutan - belanja modal - kenaikan modal kerja neto
```

- **EBIT** (earnings before interest and taxes) adalah laba operasi sebelum bunga dan pajak.
- **NOPAT** (net operating profit after tax) adalah laba operasi setelah pajak.
- **Modal kerja neto** (net working capital) di sini berarti persediaan ditambah piutang dikurangi utang dagang yang timbul karena proyek.

Bunga sengaja tidak muncul. Biaya utang sudah masuk lewat WACC (bab 4). Memasukkannya lagi berarti menghitung dua kali.

### Peran penyusutan

Penyusutan dikurangkan untuk menghitung pajak, lalu ditambahkan kembali karena bukan pengeluaran kas. Manfaatnya hanya lewat pajak yang lebih kecil:

```
Penghematan pajak dari penyusutan = t x penyusutan
```

Kalau pajak usaha dihitung dari omzet, bukan dari laba, penyusutan tidak menghemat pajak. Skema pajak usaha kecil, tarif, batasan, dan masa berlakunya berubah dari waktu ke waktu. Cek aturan terbaru atau tanyakan konsultan pajak. Aturan penyusutan untuk pajak juga bisa berbeda dari penyusutan di pembukuan.

### Modal kerja: uang yang dipinjam proyek lalu dikembalikan

Menaikkan produksi berarti lebih banyak parafin di gudang dan lebih banyak tagihan ke pelanggan. Uang itu keluar di awal atau saat penjualan tumbuh, dan kembali saat proyek berakhir, stok habis, dan piutang tertagih. Yang dicatat tiap tahun adalah **perubahannya**, bukan saldonya.

| Tahun | Saldo modal kerja proyek | Arus kas karena modal kerja |
|---|---|---|
| 0 | 8 | -8 |
| 1 sampai 4 | 8 | 0 |
| 5 (proyek selesai) | 0 | +8 |

Lupa modal kerja adalah salah satu kesalahan paling mahal, karena usaha yang tumbuh cepat justru paling banyak menahan kas.

### Nilai akhir

Di tahun terakhir, masukkan harga jual bekas peralatan setelah pajak bila ada, serta pengembalian modal kerja. Ini disebut **terminal value** atau nilai sisa proyek.

```
Kas dari penjualan alat = harga jual - t x (harga jual - nilai buku)
```

Kalau usaha diperkirakan berlanjut terus setelah periode hitungan, nilai akhirnya bisa berupa perpetuitas dari arus kas (bab 2). Hati-hati, karena angka itu sering lebih besar daripada seluruh arus kas yang dihitung satu per satu. Topik ini muncul lagi di bab 10.

### Menata spreadsheet agar bisa diperdebatkan

Buat tiga lembar.

| Lembar | Isi | Aturan |
|---|---|---|
| Asumsi | Semua angka yang ditaksir, sumber, tanggal, keyakinan | Hanya di sini angka diketik |
| Hitungan | Penjualan, biaya, pajak, modal kerja, FCF, NPV | Hanya rumus |
| Ringkasan | NPV, IRR, payback, sensitivitas, skenario, syarat | Satu halaman, untuk dibaca orang lain |

Beberapa kebiasaan yang menyelamatkan:

- Satu baris satu hal, satu kolom satu tahun.
- Tandai sel asumsi dengan warna yang sama.
- Buat pemilih skenario: satu sel berisi 1, 2, atau 3, dan rumus mengambil kolom asumsi yang sesuai.
- Tambahkan baris pemeriksaan. Misalnya, total modal kerja keluar harus sama dengan total yang kembali bila proyek berakhir.
- Ubah satu asumsi ke angka ekstrem, misalnya volume nol, dan lihat apakah hasilnya masuk akal.
- Simpan versi setiap kali asumsi berubah, dengan catatan siapa mengubah dan mengapa.

Kalau kamu mendelegasikan penyusunan model, minta lembar asumsi dan ringkasan lebih dulu. Pertanyaanmu sebagai pemimpin ada di sana. Jangan menerima NPV yang rumusnya tidak bisa dijelaskan penyusunnya.

## 6.3 Contoh Lengkap dengan Pajak

Studio Kanvas (fiktif) menimbang produk berlangganan. Modal pengembangan Rp 60 juta dibayar di tahun 0, disusutkan Rp 20 juta per tahun selama 3 tahun. Tarif pajak 22% hanya angka hitungan. Tingkat diskonto 25% karena produk baru. Saldo modal kerja proyek Rp 20 juta, Rp 33 juta, lalu Rp 40 juta, dan seluruhnya kembali di akhir tahun 3. Tidak ada nilai jual.

| Rp juta | Tahun 1 | Tahun 2 | Tahun 3 |
|---|---|---|---|
| Penjualan | 120 | 200 | 240 |
| Biaya tunai operasi | (90) | (120) | (140) |
| Penyusutan | (20) | (20) | (20) |
| EBIT | 10 | 60 | 80 |
| Pajak 22% | (2,2) | (13,2) | (17,6) |
| NOPAT | 7,8 | 46,8 | 62,4 |
| Tambah penyusutan | 20 | 20 | 20 |
| Kenaikan modal kerja | (20) | (13) | (7) |
| Pengembalian modal kerja | 0 | 0 | 40 |
| FCF | 7,8 | 53,8 | 115,4 |

Dengan modal awal -60 di tahun 0, NPV pada 25% sekitar +Rp 39,8 juta dan IRR sekitar 53%.

Jangan terpesona. Penjualan Rp 120 juta di tahun pertama untuk produk yang belum ada adalah asumsi paling besar di tabel ini. Gaji tim yang mengerjakan harus sudah ada di biaya tunai atau di modal pengembangan. Kalau dikerjakan "di sela proyek klien" tanpa biaya, hasilnya menipu. Perlakuan akuntansi dan pajak atas biaya pengembangan software juga punya aturan sendiri, cek aturan terbaru.

Perhatikan juga betapa berat peran modal kerja: di tahun 1, laba operasi setelah pajak Rp 7,8 juta, tetapi Rp 20 juta tertahan. Tanpa penyusutan yang ditambahkan kembali, proyek ini akan minus kas di tahun pertama.

## 6.4 Kasus Utama: Mesin Cetak Pelita Jaya

Di bab 4, Dina menunda keputusan mesin cetak Rp 95 juta yang "kira-kira menghasilkan Rp 30 juta per tahun". Sekarang angka bulat itu dibongkar.

### Asumsi

| Asumsi | Nilai (ilustrasi) | Sumber yang seharusnya dicari |
|---|---|---|
| Mesin, kirim, pasang, cetakan | Rp 95 juta | Penawaran tertulis penjual |
| Tambahan modal kerja | Rp 8 juta | Hari stok dan hari piutang |
| Tambahan penjualan tahun 1 | 2.000 lusin | Komitmen pelanggan |
| Tambahan penjualan tahun 2 sampai 5 | 3.000 lusin per tahun | Sama |
| Harga jual per lusin | Rp 30.000 | Daftar harga dan diskon nyata |
| Biaya variabel per lusin | Rp 17.000 | Takaran bahan, sumbu, kemasan, upah borongan |
| Tambahan biaya tetap tunai | Rp 6 juta per tahun | Perawatan, listrik, suku cadang |
| Nilai jual mesin tahun 5 | Rp 15 juta | Harga pasar mesin bekas |
| Umur analisis | 5 tahun | Perkiraan umur pakai |
| Tingkat diskonto | 17,5% | Kelas perluasan yang dikenal (bab 4) |

Untuk contoh ini, seperti di bab 4, kita **anggap tidak ada pengaruh pajak** yang berubah karena proyek selain yang sudah tercermin di angka. Pengaruhnya dibahas di 6.5.

### Dari mana angka asumsi datang

Tabel di atas terlihat rapi, padahal tiap barisnya pekerjaan tersendiri. Cara menaksirnya lebih penting daripada rumusnya.

**Volume.** Mulai dari bawah, bukan dari harapan. Daftar pelanggan yang sekarang menolak atau menunda pesanan karena kapasitas, berapa lusin masing-masing, di bulan apa. Lalu pisahkan menjadi tiga tingkat: sudah tertulis, sudah diucapkan, dan baru kamu duga. Periksa juga apakah mesin baru benar-benar menghilangkan hambatan. Kalau yang macet ternyata pendinginan atau pengemasan, mesin cetak yang lebih cepat hanya memindahkan antrean. Cara mencari titik macet (bottleneck) dibahas di C07.

**Harga.** Pakai harga yang benar-benar diterima, setelah potongan grosir, barang rusak yang diganti, dan ongkos kirim yang kamu tanggung. Harga di daftar sering lebih tinggi daripada kas yang masuk.

**Biaya variabel.** Timbang bahan untuk satu kali produksi, hitung lilin jadi yang layak jual, lalu bagi. Cacat dan tumpahan ikut masuk. Di Pelita Jaya, langkah ini sekaligus memaksa takaran pewarna dan bahan lain tertulis, bukan hanya diingat Pak Hasan.

**Harga mesin dan nilai jual.** Minta penawaran tertulis yang menyebut apa saja yang termasuk. Untuk nilai jual bekas, tanyakan ke penjual alat bekas atau sesama pengusaha. Kalau tidak ada jawaban, pakai nol sebagai kasus dasar yang hati-hati dan lihat apakah keputusan berubah. Cek yang terbaru untuk semua harga.

Tiap asumsi diberi tiga keterangan: sumber, tanggal, dan tingkat keyakinan. Asumsi berkeyakinan rendah yang juga sangat berpengaruh adalah daftar kerja pertamamu.

### Arus kas

```
Margin kontribusi per lusin = 30.000 - 17.000 = 13.000
Tahun 1       : 2.000 x 13.000 - 6.000.000 = 20.000.000
Tahun 2 - 5   : 3.000 x 13.000 - 6.000.000 = 33.000.000
```

| Rp juta | Th 0 | Th 1 | Th 2 | Th 3 | Th 4 | Th 5 |
|---|---|---|---|---|---|---|
| Mesin dan pemasangan | -95 | | | | | |
| Modal kerja | -8 | | | | | +8 |
| Arus kas operasi | | 20 | 33 | 33 | 33 | 33 |
| Nilai jual mesin | | | | | | +15 |
| FCF | -103 | 20 | 33 | 33 | 33 | 56 |
| Kumulatif | -103 | -83 | -50 | -17 | +16 | +72 |
| PV 17,5% | -103,00 | 17,02 | 23,90 | 20,34 | 17,31 | 25,00 |

Hasil: NPV sekitar **+Rp 0,6 juta**, IRR sekitar 17,7%, payback sekitar 3,5 tahun.

Secara aturan diterima. Secara praktis, ini impas. Tiga hal yang tadinya tidak ada di kalimat "menghasilkan Rp 30 juta per tahun" sekarang terlihat: tahun pertama lebih rendah, modal kerja Rp 8 juta, dan nilai jual mesin Rp 15 juta.

### Kebutuhan kas puncak

NPV tidak menunjukkan kapan kas paling tertekan. Lihat baris kumulatif. Pada kasus dasar, posisi terendah adalah Rp 103 juta di hari pertama, dan baru kembali ke nol di tahun ke-4. Pada skenario buruk, kumulatifnya adalah -110, -104,4, -92,5, -78,5, -64,5, lalu -32,5. Modal tidak pernah kembali.

Bandingkan dengan data baku C01: kas Pelita Jaya per 31 Januari 2027 Rp 52,7 juta. Mesin ini tidak bisa dibayar dari kas sendiri. Kalau dipinjam, buat jadwal cicilan (bab 2) dan letakkan di samping arus kas proyek. Ini contoh ilustrasi terpisah: pinjaman Rp 70 juta, bunga efektif 14% per tahun, dilunasi 4 tahun dengan cicilan tahunan.

```
Cicilan = 70 x 0,14 / (1 - 1,14^-4) = sekitar 24,0 juta per tahun
```

Di tahun 1, arus kas operasi proyek hanya Rp 20 juta. Ada kekurangan sekitar Rp 4 juta yang harus ditutup usaha lama, dan itu belum memperhitungkan bulan sepi. Di skenario buruk, kekurangannya sekitar Rp 18 juta di tahun pertama. Pertanyaan "apakah proyek ini menambah nilai" dan "apakah kita sanggup melewati tahun pertama" harus dijawab dua-duanya. Alat untuk yang kedua adalah proyeksi kas di bab 7.

## 6.5 Dua Hal yang Sering Menggeser Hasil

### Kanibalisasi

Misalkan 300 lusin per tahun dari tambahan penjualan sebenarnya pembeli lama yang berpindah, dengan margin lama Rp 10.000 per lusin. Arus kas berkurang Rp 3 juta tiap tahun.

```
NPV baru = sekitar -Rp 8,9 juta, IRR sekitar 14,2%
```

Proyek berbalik dari lolos menjadi ditolak hanya karena satu hal yang sering tidak ditanyakan.

### Pajak atas laba

Misalkan usaha dikenai pajak 22% atas laba proyek (angka hitungan, cek aturan terbaru), dan mesin disusutkan garis lurus dari Rp 95 juta ke Rp 15 juta, yaitu Rp 16 juta per tahun.

| Rp juta | Th 1 | Th 2 sampai 4 | Th 5 |
|---|---|---|---|
| Arus kas operasi sebelum pajak | 20 | 33 | 33 |
| Penyusutan | 16 | 16 | 16 |
| Laba kena pajak | 4 | 17 | 17 |
| Pajak 22% | 0,88 | 3,74 | 3,74 |
| Arus kas operasi setelah pajak | 19,12 | 29,26 | 29,26 |

Dengan modal kerja dan nilai jual mesin seperti semula (dijual sebesar nilai buku, jadi tidak ada pajak atas penjualan), NPV menjadi sekitar -Rp 8,8 juta. Cara pajak diperlakukan cukup untuk membalik keputusan, sehingga perlu dipastikan, bukan ditebak.

### Inflasi dan konsistensi

Tingkat 17,5% adalah nominal. Kalau harga jual dan biaya diperkirakan naik, keduanya harus dinaikkan dengan asumsi masing-masing. Harga parafin dan harga jual tidak selalu bergerak bersama. Kalau bahan naik lebih cepat daripada harga jual yang bisa diterima pelanggan, margin Rp 13.000 akan menyusut dari tahun ke tahun.

## 6.6 Analisis Sensitivitas

**Sensitivity analysis** mengubah **satu** asumsi sambil menahan yang lain, lalu melihat perubahan NPV. Tujuannya menemukan asumsi yang paling berkuasa.

| Asumsi | Nilai rendah dan tinggi | NPV rendah | NPV tinggi | Rentang |
|---|---|---|---|---|
| Harga jual | Rp 27.000 dan 33.000 | -25,3 | +26,5 | 51,8 |
| Volume | 80% dan 120% | -21,9 | +23,0 | 44,9 |
| Harga mesin | Rp 114 juta dan 76 juta | -18,4 | +19,6 | 38,0 |
| Biaya variabel | Rp 18.700 dan 15.300 | -14,1 | +15,3 | 29,4 |
| Nilai jual mesin | 0 dan Rp 30 juta | -6,1 | +7,3 | 13,4 |
| Biaya tetap | Rp 7,2 juta dan 4,8 juta | -3,2 | +4,4 | 7,6 |
| Modal kerja | Rp 12 juta dan 4 juta | -1,6 | +2,8 | 4,4 |

Untuk harga mesin, "rendah" berarti hasil yang buruk, yaitu mesin lebih mahal. Semua NPV dalam Rp juta.

Disusun dari rentang terbesar ke terkecil seperti ini, tabelnya sering digambar sebagai **tornado chart**: batang terpanjang di atas. Pesannya jelas. Habiskan tenaga untuk memastikan **harga jual**, **volume**, dan **harga mesin**. Berdebat soal biaya perawatan hampir tidak ada gunanya.

Dua peringatan. Pertama, rentang yang kamu pilih menentukan urutannya, jadi pakai rentang yang masuk akal untuk tiap asumsi, bukan sekadar persentase seragam. Kedua, sensitivitas mengubah satu hal per kali, padahal di dunia nyata beberapa hal bergerak bersama.

### Tabel dua arah

Untuk dua asumsi terpenting, buat tabel dua arah. Di spreadsheet, fitur Data Table bisa melakukannya.

| Harga jual \ Biaya variabel | 15.500 | 17.000 | 18.500 |
|---|---|---|---|
| 27.000 | -12,4 | -25,3 | -38,3 |
| 30.000 | +13,5 | +0,6 | -12,4 |
| 33.000 | +39,5 | +26,5 | +13,5 |

Yang menentukan adalah **selisih** harga dan biaya per lusin. Kenaikan biaya Rp 1.500 yang tidak bisa diteruskan ke harga sudah cukup membuat proyek negatif.

## 6.7 Titik Impas NPV

Pertanyaan kebalikan sering lebih berguna: "Seberapa buruk asumsi ini boleh menjadi sebelum NPV nol?" Di spreadsheet, pakai Goal Seek.

| Asumsi | Taksiran dasar | Titik impas NPV | Ruang meleset |
|---|---|---|---|
| Harga jual per lusin | 30.000 | sekitar 29.930 | sekitar 0,2% |
| Biaya variabel per lusin | 17.000 | sekitar 17.070 | sekitar 0,4% |
| Volume | 100% | sekitar 99,5% | sekitar 0,5% |
| Harga mesin | Rp 95 juta | sekitar Rp 95,6 juta | sekitar 0,6% |

Tidak ada bantalan sama sekali. Diskon Rp 100 per lusin untuk menyenangkan pelanggan grosir sudah membuat NPV negatif.

Ini berbeda dengan **titik impas akuntansi**, yaitu volume saat laba nol. Titik impas NPV selalu lebih tinggi karena menuntut modal kembali beserta imbal hasilnya. Titik impas biaya dan volume yang lebih rinci kamu pelajari di C02.

### Menghitung titik impas dengan tangan

Goal Seek memberi angka, tetapi ada baiknya tahu cara kerjanya. Untuk harga jual, pertanyaannya: berapa perubahan harga yang menghapus NPV +0,58 juta?

Kenaikan harga Rp 1.000 per lusin menambah arus kas Rp 2 juta di tahun 1 dan Rp 3 juta di tahun 2 sampai 5. Nilai sekarang tambahan itu pada 17,5%:

```
PV = 3 x 3,163 - 1 x 0,851 = sekitar 8,6 juta
Perubahan harga impas = -0,58 / 8,6 x 1.000 = sekitar -67 rupiah
Harga impas = 30.000 - 67 = sekitar 29.930
```

Angka 8,6 ini berguna di luar titik impas. Setiap Rp 1.000 yang berhasil kamu pertahankan dalam tawar-menawar harga bernilai sekitar Rp 8,6 juta hari ini. Hal yang sama berlaku untuk setiap Rp 1.000 penghematan biaya bahan per lusin. Itu cara yang bagus untuk menjelaskan kepada tim mengapa cacat produksi dan diskon sembarangan patut diperhatikan.

## 6.8 Analisis Skenario

**Scenario analysis** mengubah beberapa asumsi sekaligus mengikuti satu cerita yang konsisten. Tulis ceritanya dulu, baru angkanya.

| Asumsi | Buruk | Dasar | Baik |
|---|---|---|---|
| Cerita | Grosir batal, bahan naik, pasang molor | Sesuai rencana | Pesanan musiman tambahan |
| Volume tahun 1 / 2 sampai 5 (lusin) | 1.200 / 2.000 | 2.000 / 3.000 | 2.400 / 3.600 |
| Harga per lusin | 28.500 | 30.000 | 30.000 |
| Biaya variabel | 18.000 | 17.000 | 16.500 |
| Biaya tetap (juta) | 7 | 6 | 6 |
| Mesin (juta) | 100 | 95 | 95 |
| Modal kerja (juta) | 10 | 8 | 8 |
| Nilai jual (juta) | 8 | 15 | 20 |
| NPV (juta) | -66,4 | +0,6 | +30,5 |
| IRR | sekitar -9% | 17,7% | sekitar 28% |

Kerugian di skenario buruk jauh lebih besar daripada keuntungan di skenario baik. Bentuk yang tidak seimbang ini lazim: ada batas atas karena kapasitas mesin, sementara ke bawah banyak hal bisa salah bersamaan.

### Memberi bobot probabilitas

Kalau kamu memperkirakan peluang buruk 30%, dasar 50%, dan baik 20%:

```
NPV harapan = 0,3 x (-66,4) + 0,5 x 0,6 + 0,2 x 30,5 = sekitar -13,5 juta
```

Skenario dasar positif, tetapi **nilai harapannya negatif**. Skenario dasar adalah cerita yang paling kamu bayangkan, bukan rata-rata dari semua kemungkinan. Perbedaan ini sering menjadi sumber kekecewaan.

Angka probabilitas itu pendapat, bukan data. Manfaatnya memaksa keluarga mengatakan terus terang seberapa yakin mereka, lalu menguji: pada peluang skenario buruk berapa keputusan berubah?

### Simulasi

**Monte Carlo simulation** mengambil ribuan kombinasi acak dari sebaran tiap asumsi dan menghasilkan sebaran NPV. Alat ini berguna untuk proyek besar dengan data memadai. Untuk usaha kecil yang sebaran asumsinya sendiri dikarang, tiga skenario yang dipikirkan sungguh-sungguh biasanya lebih berguna. Dasar peluang dan sebaran dibahas di C05.

## 6.9 Keputusan Bertahap dan Pohon Keputusan

Analisis di atas menganggap kamu membeli mesin, lalu duduk diam selama 5 tahun apa pun yang terjadi. Orang tidak bertindak seperti itu. Keluwesan untuk bereaksi punya nilai.

### Hak untuk berhenti

Misalkan dalam skenario buruk, di akhir tahun 1 Dina memutuskan menjual mesin Rp 60 juta dan memperoleh kembali modal kerja Rp 10 juta, lalu berhenti.

```
Arus kas buruk dengan berhenti: tahun 0 = -110, tahun 1 = 5,6 + 60 + 10 = 75,6
NPV = -110 + 75,6 / 1,175 = sekitar -45,7 juta
```

Kerugian skenario buruk turun dari -66,4 menjadi -45,7. NPV harapan membaik menjadi sekitar -7,3 juta. Selisih sekitar Rp 6 juta adalah nilai **hak untuk berhenti**, dan hak itu hanya ada bila mesinnya bisa dijual serta ada orang yang berani memutuskan berhenti.

### Menguji dulu

Pohon keputusan (decision tree) menggambarkan pilihan dan kejadian berurutan. Bentuk sederhananya:

```
Keputusan 1: uji pasar 6 bulan (biaya kecil) ATAU langsung beli
  Hasil uji: pesanan kuat   -> beli mesin
  Hasil uji: pesanan lemah  -> tidak beli
Dihitung dari belakang: pilih cabang terbaik di tiap keputusan,
lalu rata-ratakan menurut peluang ke titik awal.
```

Contoh kasar: uji pasar berupa memesan produksi tambahan ke pihak lain berbiaya bersih Rp 4 juta. Peluang hasil kuat 60% dengan NPV mesin (pada titik setelah uji, dibawa ke hari ini) sekitar +Rp 12 juta, dan peluang lemah 40% dengan keputusan tidak membeli.

```
Nilai jalur uji = 0,6 x 12 + 0,4 x 0 - 4 = +3,2 juta
```

Dibandingkan NPV harapan membeli langsung yang negatif, menguji dulu jauh lebih baik. Angka 12 dan 60% adalah ilustrasi. Yang penting logikanya: bayar sedikit untuk informasi sebelum mengunci uang besar, dan informasi hanya berharga bila bisa mengubah keputusan.

Bentuk keluwesan lain: menunda, memperluas bertahap (beli satu dulu), mengalihkan mesin ke produk lain, dan menyewa sebelum membeli. Semuanya termasuk **real options**.

## 6.10 Dari Angka ke Keputusan

### Syarat, pemicu, dan aturan berhenti

Untuk mesin cetak, keputusan yang baik bukan sekadar ya atau tidak:

1. **Syarat sebelum membeli:** pesanan tertulis minimal 2.000 lusin untuk tahun pertama, penawaran harga dan garansi tertulis, serta kepastian perlakuan pajak.
2. **Syarat memperbaiki angka:** tawar harga mesin. Setiap potongan Rp 1 juta menambah NPV kira-kira Rp 1 juta.
3. **Pemicu pemeriksaan:** bulan ke-6, bandingkan volume, harga, dan biaya per lusin dengan asumsi.
4. **Aturan berhenti:** bila volume 12 bulan pertama di bawah 1.200 lusin, hentikan ekspansi dan cari pembeli atau pemakaian lain.
5. **Penanggung jawab:** satu orang yang mencatat angka bulanan.

### Bias yang perlu dilawan

- **Optimisme.** Pengusul cenderung menaksir penjualan terlalu tinggi dan biaya terlalu rendah. Cari data proyek serupa, tanyakan orang yang tidak punya kepentingan.
- **Anchoring.** Angka pertama yang disebut, misalnya oleh penjual mesin, menempel di kepala.
- **Kepercayaan pada presisi.** Spreadsheet rapi terasa lebih benar daripada isinya.
- **Mengutak-atik.** Mengubah asumsi satu per satu sampai NPV positif. Catat versi awal dan alasan tiap perubahan.

### Cara membawanya ke meja keluarga

Jangan mulai dengan NPV. Mulai dengan: "Ayah, kalau penjualannya cuma dapat 2.000 lusin setahun, kita masih sanggup tidak?" Lalu tunjukkan tiga skenario dalam rupiah, terutama kebutuhan kas terbesar. Pak Hasan tahu hal yang tidak ada di spreadsheet: pelanggan mana yang sering membatalkan, kapan parafin biasanya naik, dan mesin seperti apa yang rewel. Masukkan pengetahuan itu sebagai asumsi, tuliskan, dan itu sekaligus cara memindahkan ilmu dari kepalanya.

### Lima pertanyaan penguji sebelum menyetujui

Pakai daftar ini saat orang lain membawa usulan kepadamu, atau saat kamu menguji usulanmu sendiri.

1. Apa yang terjadi kalau proyek ini **tidak** dilakukan, dan apakah pembanding itu sudah ada di hitungan?
2. Asumsi mana yang paling berpengaruh, dan apa buktinya selain keyakinan pengusul?
3. Berapa kas paling banyak yang bisa tertahan atau hilang, dan dari mana menutupnya?
4. Siapa yang harus bisa menjalankan ini, dan apa yang terjadi kalau orang itu tidak ada?
5. Kapan kita memeriksa, angka apa yang dilihat, dan pada angka berapa kita berhenti?

Pertanyaan keempat penting untuk usaha yang ilmunya masih terpusat pada satu orang. Proyek yang hanya bisa jalan kalau Pak Hasan menyetel sendiri membawa risiko yang tidak muncul di tabel mana pun, kecuali kamu menuliskannya sebagai skenario.

## 6.11 Meninjau Proyek yang Sudah Berjalan

Analisis tidak selesai saat mesin dibeli. Tanpa peninjauan, asumsi tidak pernah diuji dan kesalahan yang sama terulang.

### Lembar pantau bulanan

Cukup satu halaman, diisi oleh penanggung jawab.

| Ukuran | Asumsi | Nyata bulan ini | Kumulatif | Catatan |
|---|---|---|---|---|
| Tambahan lusin terjual | 167 per bulan di tahun 1 | | | |
| Harga rata-rata diterima | 30.000 | | | |
| Biaya variabel per lusin | 17.000 | | | |
| Biaya tetap tambahan | 500.000 per bulan | | | |
| Stok dan piutang tambahan | 8 juta | | | |
| Jam mesin berhenti | | | | |

Kalau ada pola musiman, jangan membandingkan satu bulan sepi dengan rata-rata setahun. Tentukan target per bulan sejak awal.

### Saat angkanya meleset

Ada tiga kemungkinan tindakan: memperbaiki (menambah pelanggan, menekan cacat, menaikkan harga), mengubah (memakai mesin untuk produk lain), atau berhenti (menjual). Nilai tiap pilihan dengan arus kas **ke depan** saja.

Contoh ilustrasi terpisah: di akhir tahun 1, volume ternyata hanya cocok dengan skenario buruk. Arus kas tahun 2 sampai 5 diperkirakan 11,9, 14, 14, dan 32 juta (sudah termasuk nilai jual dan modal kerja di akhir). Ada pembeli yang menawar mesin Rp 60 juta, dan modal kerja Rp 10 juta bisa dicairkan.

```
Nilai meneruskan pada akhir tahun 1 (17,5%) = sekitar 45,5 juta
Nilai berhenti sekarang                      = 60 + 10 = 70 juta
```

Berhenti lebih bernilai, walaupun menjual mesin Rp 95 juta seharga Rp 60 juta setahun kemudian terasa menyakitkan. Harga beli Rp 95 juta tidak muncul di perbandingan ini sama sekali.

Sepakati aturan berhenti **sebelum** membeli. Saat proyek sudah berjalan, hampir tidak ada orang yang ingin menjadi pengusul penghentian, apalagi di dalam keluarga.

### Belajar dari selisih

Setahun sekali, bandingkan semua taksiran dengan kenyataan dan tulis tiga hal: asumsi mana yang paling meleset, ke arah mana, dan apa yang akan kamu lakukan berbeda. Jangan menghukum orang karena taksirannya meleset jujur. Kalau dihukum, taksiran berikutnya akan dibuat aman untuk penyusunnya, bukan akurat untuk usaha.

## 6.12 Studi Kasus

### Kasus 1: Concorde dan uang yang sudah keluar

Concorde, pesawat penumpang supersonik yang dikembangkan bersama oleh Inggris dan Prancis, biaya pengembangannya membengkak jauh dari rencana awal, dan prospek komersialnya memburuk selama pengembangan. Proyek tetap diteruskan. Namanya sampai sering dipakai untuk menyebut kecenderungan meneruskan sesuatu karena sudah terlanjur mengeluarkan banyak. Keputusan negara juga menyangkut politik dan gengsi, jadi tidak bisa direduksi menjadi satu kekeliruan.

Pelajaran untukmu: saat meninjau proyek yang sedang berjalan, hitung hanya arus kas **ke depan**. Sebut pertimbangan non-keuangan secara terbuka, jangan disamarkan sebagai "sayang sudah keluar banyak".

### Kasus 2: Iridium

Iridium, jaringan telepon satelit yang didukung Motorola, menghabiskan investasi bernilai miliaran dolar dan mulai melayani pada akhir 1990-an. Jumlah pelanggan jauh di bawah perkiraan. Telepon genggam biasa berkembang sangat cepat selama sistem itu dibangun, sementara perangkat Iridium besar, mahal, dan sulit dipakai di dalam gedung. Perusahaannya mengajukan perlindungan kebangkrutan pada 1999. Layanannya kemudian dilanjutkan oleh pemilik baru yang membeli aset dengan harga jauh lebih rendah.

Pelajarannya:

- Volume adalah asumsi yang paling berbahaya, apalagi untuk produk baru.
- Dunia tidak diam selama proyek dibangun. Skenario harus mencakup gerak pesaing dan pengganti.
- Aset yang gagal di tangan pemodal pertama bisa bernilai bagi pembeli berikutnya, karena bagi pembeli baru biaya lama sudah sunk.

### Kasus 3: Studio Kanvas dan fitur AI (fiktif, ilustrasi terpisah)

Klien Studio Kanvas meminta fitur ringkasan otomatis berbasis model AI. Pendapatan berlangganan ditaksir Rp 6 juta per bulan. Seorang pendiri menghitung biaya hanya dari waktu membangun.

Yang terlewat: biaya pemakaian model per permintaan yang **tumbuh bersama pemakaian**, waktu memeriksa mutu jawaban, perubahan yang harus dikerjakan bila penyedia model mengganti layanan, serta penurunan pendapatan dari jasa laporan manual yang tergantikan. Harga dan ketentuan layanan model AI berubah cepat, jadi cek yang terbaru dan jadikan harga itu salah satu baris sensitivitas. Uji skenario: pemakaian tiga kali lipat dengan harga langganan tetap. Kalau margin menjadi negatif, kontraknya perlu batas pemakaian.

### Kasus 4: Cetakan custom untuk hotel (fiktif, ilustrasi terpisah)

Sebuah hotel menawarkan pesanan lilin berbentuk khusus. Cetakannya Rp 10 juta dan tidak bisa dipakai untuk pelanggan lain. Dina membuat tabel arus kas dengan satu skenario yang tidak enak dibayangkan: hotel berhenti setelah satu musim. Di skenario itu nilai sisa cetakan nol.

Daripada menolak, ia mengajukan syarat: hotel membayar cetakan di muka, atau memberi komitmen jumlah minimum secara tertulis. Analisis risiko yang baik sering berakhir sebagai syarat kontrak, bukan sebagai angka. Aspek hukum kontraknya dibahas di C11.

## 6.13 Kesalahan Umum

- **Memakai laba sebagai arus kas.**
- **Lupa modal kerja**, atau lupa mengembalikannya di akhir.
- **Memasukkan sunk cost.**
- **Mengabaikan biaya peluang** ruang, waktu, dan aset yang sudah dimiliki.
- **Membebankan overhead yang tidak bertambah.**
- **Lupa kanibalisasi.**
- **Mengurangi bunga dari FCF lalu mendiskontokan dengan WACC.**
- **Mencampur arus kas tanpa inflasi dengan tingkat nominal.**
- **Menganggap skenario dasar sama dengan nilai harapan.**
- **Skenario buruk yang terlalu sopan**, misalnya hanya 5% di bawah dasar.
- **Sensitivitas tanpa tindak lanjut.** Tahu asumsi rawan tetapi tidak mengumpulkan data.
- **Tidak menulis aturan berhenti.**

## Rangkuman

- Yang dihitung adalah arus kas tambahan: dengan proyek dikurangi tanpa proyek.
- FCF = NOPAT + penyusutan - belanja modal - kenaikan modal kerja neto, tanpa bunga.
- Sunk cost diabaikan. Biaya peluang dan kanibalisasi dimasukkan.
- Sensitivitas mencari asumsi paling berkuasa, titik impas mengukur ruang meleset, skenario menguji cerita yang konsisten.
- NPV dasar positif belum berarti nilai harapan positif.
- Keluwesan untuk menguji, menunda, atau berhenti punya nilai.
- Hasil analisis diubah menjadi syarat, pemicu, dan penanggung jawab.

## Glosarium

| Istilah | Arti |
|---|---|
| Incremental cash flow | Selisih arus kas dengan dan tanpa proyek |
| Free cash flow | Kas bebas bagi seluruh penyedia dana |
| EBIT | Laba operasi sebelum bunga dan pajak |
| NOPAT | Laba operasi setelah pajak |
| Modal kerja neto | Kas yang tertahan di stok dan piutang dikurangi utang dagang |
| Sunk cost | Biaya lampau yang tidak bisa ditarik |
| Opportunity cost | Hasil terbaik yang dikorbankan |
| Cannibalization | Produk baru mengurangi penjualan produk lama |
| Terminal value | Nilai di akhir periode hitungan |
| Sensitivity analysis | Mengubah satu asumsi per kali |
| Tornado chart | Sensitivitas yang diurutkan dari rentang terbesar |
| Scenario analysis | Mengubah beberapa asumsi sesuai satu cerita |
| Decision tree | Diagram keputusan dan kejadian berurutan |
| Real options | Nilai keluwesan bertindak di kemudian hari |

## Soal Latihan

### Bagian A: Konsep

1. Mengapa bunga pinjaman tidak dikurangkan dari FCF?
2. Ruang gudang milik sendiri dipakai proyek. Kapan itu menjadi biaya, dan kapan tidak?
3. Mengapa penyusutan ditambahkan kembali, padahal tadi dikurangkan?
4. Apa beda sensitivitas dan skenario?
5. Mengapa NPV skenario dasar bisa positif sementara nilai harapannya negatif?
6. Tim sudah menghabiskan Rp 80 juta untuk aplikasi yang belum laku. Pendiri berkata, "Sayang kalau berhenti." Susun jawabanmu.

### Bagian B: Hitungan

**B1.** Mesin Rp 60 juta dan modal kerja Rp 6 juta dibayar di tahun 0. Arus kas operasi Rp 20 juta per tahun selama 4 tahun. Di akhir tahun 4 mesin dijual Rp 10 juta dan modal kerja kembali. Tidak ada pajak. Biaya modal 16%. Hitung FCF tiap tahun, NPV, dan putuskan.

**B2.** Penjualan Rp 200 juta, biaya tunai Rp 130 juta, penyusutan Rp 20 juta, pajak 22% (angka hitungan), belanja modal Rp 15 juta, modal kerja naik Rp 8 juta. Hitung EBIT, NOPAT, dan FCF.

**B3.** Produk baru dijual 1.000 lusin dengan margin Rp 14.000 per lusin. Sebanyak 25% pembelinya pindah dari produk lama yang marginnya Rp 9.000 per lusin. Berapa tambahan margin yang sebenarnya?

**B4.** Modal Rp 30 juta plus modal kerja Rp 4 juta. Penjualan 1.000 lusin per tahun, margin kontribusi Rp 12.000 per lusin, biaya tetap tunai Rp 3 juta per tahun, umur 3 tahun, nilai jual alat Rp 5 juta, biaya modal 18%, tanpa pajak. (a) Hitung NPV. (b) Hitung NPV pada volume 800 dan 1.200 lusin. (c) Cari volume impas NPV.

**B5.** Skenario: buruk (peluang 25%, NPV -30), dasar (50%, +10), baik (25%, +35), dalam Rp juta. Hitung NPV harapan. Berapa peluang skenario buruk yang membuat NPV harapan nol bila peluang baik tetap 25% dan sisanya ke skenario dasar?

### Bagian C: Kasus

**C1. Proyek parfum ruangan.** Dina (fiktif) ingin membuat lilin aromaterapi. Ia sudah membayar Rp 3 juta untuk kursus. Ruang belakang, yang bisa disewakan Rp 400.000 per bulan, akan dipakai. Sebagian pembeli mungkin pindah dari lilin biasa. Daftar pos yang masuk dan tidak masuk arus kas, lalu sebutkan tiga asumsi yang akan kamu uji sensitivitasnya.

**C2. Ayah sudah mantap.** Pak Hasan ingin membeli mesin cetak di 6.4 minggu depan karena penjual memberi diskon Rp 3 juta yang "hanya berlaku sampai Jumat". Belum ada pesanan tertulis. Apa yang kamu sampaikan, dan apa yang kamu usulkan?

## Tugas Lapangan: Menguji Usulanmu

> Angka usaha keluarga itu sensitif. Simpan dengan aman, samarkan sebelum dibagikan, dan bicarakan dulu dengan ayahmu.

1. Ambil usulan satu halaman dari tugas bab 5.
2. Buat daftar pos relevan dan tidak relevan. Tandai biaya peluang dan kemungkinan kanibalisasi.
3. Susun FCF tiap tahun di spreadsheet, asumsi dipisah dari hitungan.
4. Untuk tiap asumsi, tulis sumber dan tingkat keyakinan. Kumpulkan data untuk dua asumsi yang paling lemah, misalnya dengan bertanya kepada pelanggan.
5. Buat tabel sensitivitas, titik impas NPV, dan tiga skenario dengan cerita.
6. Tulis syarat, pemicu, aturan berhenti, dan penanggung jawab.
7. Kirim ke Claude sebagai dosen, lalu bersiap menjawab pertanyaan yang menyerang asumsimu. Hasil ini adalah bahan proyek mata kuliah dan latihan ujian.

## Bacaan Lanjutan

- Richard A. Brealey, Stewart C. Myers, dan Franklin Allen, *Principles of Corporate Finance*. Bab tentang arus kas proyek, sensitivitas, dan real options.
- Jonathan Berk dan Peter DeMarzo, *Corporate Finance*. Penyusunan free cash flow dan analisis skenario.
- Tim Koller, Marc Goedhart, dan David Wessels, *Valuation*. Analisis arus kas bebas.

Di bab 7 kamu akan masuk lebih dalam ke modal kerja: piutang, persediaan, utang dagang, dan proyeksi kas 13 minggu yang menjaga proyek tidak mati kehabisan kas.
