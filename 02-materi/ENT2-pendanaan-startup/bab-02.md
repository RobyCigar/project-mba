# Bab 2. Unit Economics

> ENT2 Pendanaan dan Keuangan Usaha Rintisan. Bab ini membedah satu unit usaha sampai terlihat apakah pertumbuhan menghasilkan uang atau menghabiskannya. Dasar margin kontribusi ada di C02, dasar CAC, retensi, dan LTV ada di C06 bab 9. Di sini keduanya dipakai untuk keputusan pendanaan.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Memilih "unit" yang tepat untuk dianalisis pada usaha manufaktur, software, jasa, dan media.
2. Menghitung contribution margin berlapis per unit dan per kanal, serta per jam sumber daya yang langka.
3. Menghitung CAC, LTV berbasis kontribusi, rasio LTV terhadap CAC, dan payback period, beserta batasannya.
4. Membaca unit economics per cohort dan melihat kurva kas yang turun dulu sebelum naik.
5. Memperkirakan uang yang dibutuhkan untuk membiayai pertumbuhan.
6. Menguji kepekaan hasil terhadap churn, CAC, dan biaya variabel, termasuk biaya pemakaian layanan AI.
7. Memutuskan apakah sebuah unit layak diperbesar, diperbaiki dulu, atau dihentikan.

Kalau di akhir bab kamu bisa menjawab "untuk setiap pelanggan atau unit tambahan, berapa uang yang kami dapat, kapan kembali, dan berapa dana yang harus disiapkan kalau kami ingin memperbanyaknya", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Alokasikan dua minggu. Kerjakan 2.2 dan 2.3 dengan satu produk nyata dari usahamu di samping buku. Kerjakan 2.8 dan 2.9 di spreadsheet, satu baris per bulan. Kurva kas baru terasa maknanya ketika kamu melihat angka kumulatifnya turun lalu berbalik.

Semua angka tentang Pabrik Lilin Pelita Jaya dan Studio Kanvas di bab ini adalah **angka ilustrasi (ilustrasi terpisah)**. Keduanya fiktif. Biaya platform, iklan, dan layanan AI cepat berubah, jadi untuk keputusan nyata cek yang terbaru.

## 2.1 Unit Itu Apa

**Unit economics** adalah hitungan pendapatan dan biaya pada tingkat satu unit usaha, untuk melihat apakah unit itu menghasilkan uang. Laporan laba rugi menunjukkan hasil seluruh usaha. Unit economics menunjukkan dari mana hasil itu datang, dan apa yang terjadi kalau unitnya diperbanyak.

Pilihan unit menentukan pertanyaan yang bisa dijawab.

| Usaha | Unit yang mungkin | Pertanyaan yang dijawab |
|---|---|---|
| Pabrik lilin | Satu lusin lilin per kanal | Kanal mana yang layak didorong? |
| Pabrik lilin | Satu toko pelanggan | Apakah toko kecil di luar kota layak dilayani? |
| Software berlangganan | Satu pelanggan | Berapa boleh dibayar untuk mendapatkannya? |
| Jasa proyek | Satu proyek atau satu jam | Proyek seperti apa yang menguntungkan? |
| Media | Satu pembaca, pelanggan, atau sponsor | Dari mana uang per audiens datang? |
| Fitur AI | Satu pengguna aktif atau satu tugas selesai | Apakah pemakaian menambah atau menggerus margin? |

Pilih unit yang **biaya dan pendapatannya bisa ditelusuri** dan yang **jumlahnya bisa kamu pengaruhi**. Satu usaha boleh punya lebih dari satu unit. Jangan menjumlahkan unit yang berbeda menjadi satu rata-rata, karena rata-rata menyembunyikan unit yang rugi.

### Mengapa penting untuk pendanaan

Kalau tiap unit rugi, memperbanyak unit memperbesar rugi, dan dana tambahan hanya mempercepatnya. Kalau tiap unit untung tetapi uangnya baru kembali setelah lama, pertumbuhan butuh dana di depan. Kalau tiap unit untung dan uangnya kembali cepat, pertumbuhan bisa dibiayai sendiri seperti di bab 1. Tiga situasi ini membutuhkan keputusan pendanaan yang sama sekali berbeda.

## 2.2 Contribution Margin Berlapis

**Contribution margin** (margin kontribusi) adalah pendapatan dikurangi biaya variabel. Sisanya "menyumbang" untuk menutup biaya tetap dan menjadi laba. Dalam usaha rintisan, biaya variabel sering dibagi berlapis supaya terlihat di mana uang habis. Penamaan CM1, CM2, dan CM3 dipakai banyak perusahaan, tetapi definisinya tidak baku. Tulis definisimu sendiri dan pakai konsisten.

| Lapis | Dikurangkan dari pendapatan | Menjawab |
|---|---|---|
| CM1 | Biaya langsung produk: bahan, upah borongan, server per pengguna | Apakah produknya sendiri menghasilkan? |
| CM2 | Ditambah biaya mengantar dan menjual per transaksi: kemasan, ongkir, komisi kanal, biaya pembayaran, retur | Apakah kanalnya menghasilkan? |
| CM3 | Ditambah biaya pemasaran yang ikut naik dengan volume | Apakah pertumbuhannya menghasilkan? |

```
Contribution margin per unit = harga bersih - biaya variabel per unit
Rasio contribution margin    = contribution margin / harga bersih
```

**Harga bersih** berarti harga setelah diskon. Diskon yang tidak dicatat per unit adalah penyebab umum unit economics yang tampak lebih indah daripada kenyataan.

### Variabel atau tetap

Biaya variabel berubah mengikuti jumlah unit. Biaya tetap tidak berubah dalam rentang volume tertentu. Di pabrik kecil, upah karyawan harian lebih mirip biaya tetap dalam jangka pendek, sedangkan upah borongan per lusin variabel. Kalau kamu memperlakukan upah tetap sebagai variabel, keputusan menerima pesanan tambahan bisa keliru. Kalau volume naik sangat besar, biaya "tetap" ikut naik bertangga: tambah tungku, tambah orang, tambah ruang.

## 2.3 Contoh Pelita Jaya per Kanal

Pelita Jaya menjual lilin lewat tiga kanal. Semua angka per lusin, ilustrasi terpisah, dan komisi serta biaya platform perlu dicek yang terbaru.

| Pos | Toko grosir | Daring langsung | Pesanan acara |
|---|---|---|---|
| Harga jual bersih | 60.000 | 90.000 | 96.000 |
| Bahan | 27.000 | 27.000 | 30.000 |
| Upah borongan | 6.000 | 6.000 | 14.000 |
| **CM1** | **27.000** | **57.000** | **52.000** |
| Kemasan | 4.000 | 9.000 | 14.000 |
| Kirim atau subsidi ongkir | 3.000 | 5.000 | 5.000 |
| Komisi platform (contoh 8%) | 0 | 7.200 | 0 |
| Retur, rusak, pengerjaan ulang | 1.200 | 3.600 | 3.000 |
| **CM2** | **18.800** | **32.200** | **30.000** |
| Iklan per lusin terjual | 0 | 12.000 | 0 |
| **CM3** | **18.800** | **20.200** | **30.000** |
| **Rasio CM3** | **31,3%** | **22,4%** | **31,3%** |

Perhatikan urutan cerita. Daring punya CM1 paling besar, sehingga tampak paling menggoda. Setelah kemasan, ongkir, komisi, rusak, dan iklan, rasionya paling kecil.

### Per jam sumber daya yang langka

Misalkan kemampuan tim menuang, mengemas, dan menangani pesanan adalah pembatas. Waktu per lusin berbeda antar kanal (ilustrasi).

| Kanal | CM3 per lusin | Jam per lusin | CM3 per jam |
|---|---|---|---|
| Toko grosir | 18.800 | 0,2 | 94.000 |
| Daring langsung | 20.200 | 0,4 | 50.500 |
| Pesanan acara | 30.000 | 0,8 | 37.500 |

Urutannya terbalik. Kalau jam adalah pembatas, grosir menghasilkan paling banyak per jam, walaupun paling kecil per lusin. Konsep ini sudah dibahas di keputusan jangka pendek pada C02. Kesimpulannya bukan "hentikan pesanan acara". Pertimbangkan juga uang muka (pesanan acara sering bisa diminta di depan), tempo (grosir sering minta tempo), permintaan yang tersedia, dan risiko bergantung pada sedikit pembeli.

### Unit economics dan modal kerja

Dua kanal dengan CM yang sama bisa sangat berbeda bagi kas. Grosir dengan tempo 30 hari menahan uang sebulan. Daring yang dibayar beberapa hari setelah barang diterima menahan lebih singkat (jadwal pencairan platform cek yang terbaru). Pesanan acara dengan uang muka 60% hampir tidak butuh modal. Selalu tulis di samping CM: **kapan uangnya datang**.

## 2.4 Ketika Unitnya adalah Pelanggan: Toko Dekat dan Toko Jauh

Hitungan per lusin belum memasukkan biaya yang terjadi **per kunjungan**: bensin, waktu sopir, dan parkir. Biaya itu tidak naik mengikuti lusin, melainkan mengikuti jumlah perjalanan. Untuk melihatnya, ganti unit menjadi satu toko per bulan.

Dari tabel 2.3, CM2 grosir Rp 18.800 per lusin sudah memuat ongkos kirim Rp 3.000. Untuk analisis ini ongkos itu dikeluarkan dulu, sehingga kontribusi sebelum kirim Rp 21.800 per lusin, lalu biaya perjalanan dihitung apa adanya (ilustrasi).

| Pos per bulan | Toko A (dekat) | Toko B (jauh) |
|---|---|---|
| Lusin terjual | 20 | 8 |
| Kontribusi sebelum kirim | 436.000 | 174.400 |
| Jumlah perjalanan | 2 | 2 |
| Biaya per perjalanan | 60.000 | 150.000 |
| **Kontribusi toko** | **316.000** | **-125.600** |

Toko B rugi, padahal per lusin grosir terlihat sehat. Sebelum memutusnya, cari cara memperbaiki:

- Kirim sekali sebulan. Kontribusinya menjadi 174.400 - 150.000 = Rp 24.400, tipis tetapi positif.
- Tetapkan pesanan minimum. Dengan dua perjalanan, impasnya 300.000 / 21.800 = sekitar 14 lusin.
- Gabungkan rute dengan toko lain di daerah yang sama.
- Kenakan ongkos kirim atau ubah harga untuk wilayah jauh.

Kalau toko B juga membayar tempo 45 hari, tambahkan biaya uang tertanam dan risiko tidak tertagih. Kalau ia pintu masuk ke wilayah baru, nilai itu boleh dipertimbangkan, tetapi tulis target dan tanggal tinjauannya, supaya alasan "strategis" tidak berlaku selamanya.

Hati-hati juga dengan biaya perjalanan. Kalau sopirnya karyawan tetap dan punya waktu kosong, biaya tambahan sebenarnya mungkin hanya bensin. Kalau waktunya diambil dari produksi, biayanya lebih besar daripada uang jalan.

## 2.5 Harga, Diskon, dan Volume yang Dibutuhkan

Perubahan harga kecil berpengaruh besar pada contribution margin, karena seluruh perubahan harga jatuh ke margin sementara biaya variabel tetap (komisi berbasis persentase sedikit mengurangi efek ini).

```
Volume baru yang dibutuhkan agar total CM sama
  = volume lama x (CM lama per unit / CM baru per unit)
```

Grosir: harga Rp 60.000, CM Rp 18.800.

| Perubahan harga | Harga baru | CM baru | Volume agar total CM sama |
|---|---|---|---|
| Diskon 10% | 54.000 | 12.800 | 147% dari semula |
| Diskon 5% | 57.000 | 15.800 | 119% |
| Tetap | 60.000 | 18.800 | 100% |
| Naik 5% | 63.000 | 21.800 | 86% |
| Naik 10% | 66.000 | 24.800 | 76% |

Retur yang dihitung persentase dianggap tetap dalam rupiah untuk menyederhanakan.

Diskon 10% menuntut penjualan naik 47% hanya supaya hasilnya sama, dan volume tambahan itu juga butuh kapasitas serta modal kerja. Kenaikan harga 5% masih lebih baik daripada sekarang selama volume tidak turun lebih dari sekitar 14%.

Tabel ini tidak meramalkan reaksi pembeli. Ia memberi tahu **berapa besar reaksi yang membuat keputusanmu salah**. Reaksinya sendiri diuji dengan percobaan terbatas, misalnya di satu wilayah atau satu varian. Penetapan harga dari sisi pelanggan sudah dibahas di C06.

## 2.6 CAC: Harga Seorang Pelanggan

**CAC** (customer acquisition cost) adalah biaya untuk mendapatkan satu pelanggan baru. Rincian definisinya sudah ada di C06 bab 9. Untuk keputusan pendanaan, pakai versi yang lengkap.

```
CAC = seluruh biaya akuisisi periode itu / jumlah pelanggan baru periode itu
```

Masukkan iklan, waktu orang untuk menjual dan membuat konten, alat, contoh gratis, potongan perkenalan, dan komisi. Contoh Studio Kanvas untuk satu bulan:

| Komponen | Rp |
|---|---|
| Iklan | 12.000.000 |
| Waktu Sinta membuat konten dan demo | 8.000.000 |
| Alat pemasaran | 1.000.000 |
| Potongan perkenalan | 3.000.000 |
| **Total** | **24.000.000** |
| Pelanggan baru | 20 |
| **CAC** | **1.200.000** |

Kalau Studio Kanvas hanya menghitung iklan, CAC tampak Rp 600.000, separuh dari sebenarnya.

Tiga catatan untuk pendanaan:

1. **Jeda waktu.** Iklan bulan ini mungkin menghasilkan pelanggan bulan depan. Kalau biaya sedang naik tajam, pasangkan biaya dengan pelanggan yang dihasilkannya.
2. **CAC tambahan.** Menggandakan anggaran jarang menggandakan pelanggan. Untuk keputusan menambah dana, pakai biaya pelanggan **tambahan**.
3. **Pelanggan gratis.** Rekomendasi dan pelanggan lama membuat CAC campuran terlihat murah, padahal tidak bisa dibeli lebih banyak.

## 2.7 LTV: Nilai Pelanggan Sepanjang Hubungan

**LTV** (lifetime value) adalah perkiraan total kontribusi dari seorang pelanggan selama hubungannya denganmu. Pakai kontribusi, bukan penjualan.

Untuk langganan dengan churn relatif stabil:

```
LTV                = kontribusi per bulan / churn bulanan
LTV terdiskonto    = kontribusi per bulan / (churn bulanan + tingkat diskonto bulanan)
```

Studio Kanvas: harga Rp 250.000, biaya variabel Rp 50.000, kontribusi Rp 200.000. Churn 5% dan diskonto 1,5% per bulan:

```
LTV              = 200.000 / 0,05          = Rp 4.000.000
LTV terdiskonto  = 200.000 / 0,065         = sekitar Rp 3.080.000
LTV / CAC        = 4.000.000 / 1.200.000   = 3,3
```

**Diskonto** mencerminkan bahwa uang nanti bernilai lebih rendah daripada uang sekarang, seperti di C03. Untuk usaha kecil yang kasnya tipis, nilainya bisa cukup tinggi.

### LTV untuk pembeli tanpa langganan

Toko pelanggan Pelita Jaya tidak "berlangganan". Perkirakan dari data: berapa lusin per pesanan, berapa pesanan per tahun, kontribusi per lusin, dan berapa tahun rata-rata bertahan.

```
Kontribusi per tahun = 20 lusin x 12 pesanan x 18.800 = Rp 4.512.000
Dengan perkiraan hubungan 3 tahun, sebelum diskonto = Rp 13.536.000
```

Angka 3 tahun itu tebakan sampai ada catatan. Tulis sebagai skenario.

### Tiga hal yang tidak dikatakan LTV

- LTV **tidak** mengatakan kapan uangnya datang.
- LTV **tidak** dapat dipercaya kalau data retensi baru beberapa bulan.
- LTV **rata-rata** menutupi kelompok pelanggan yang rugi.

## 2.8 Melihat Satu Cohort

**Cohort** adalah kelompok pelanggan yang mulai pada waktu yang sama. Mengikuti satu cohort dari bulan ke bulan memperlihatkan hal yang disembunyikan rata-rata.

Studio Kanvas mendapat 100 pelanggan dengan CAC Rp 1.200.000, total Rp 120.000.000. Kontribusi Rp 200.000 per pelanggan aktif per bulan. Berdasarkan asumsi, 8% pelanggan berhenti di tiap bulan kedua sampai keempat, lalu 4% per bulan sesudahnya. Pola churn tinggi di awal lalu melandai sering terlihat di produk langganan, tetapi bentuk nyatanya harus diukur.

| Bulan | Pelanggan aktif | Kontribusi bulan itu (juta) | Kumulatif setelah CAC (juta) | Kumulatif terdiskonto (juta) |
|---|---|---|---|---|
| 1 | 100,0 | 20,0 | -100,0 | -100,3 |
| 2 | 92,0 | 18,4 | -81,6 | -82,4 |
| 3 | 84,6 | 16,9 | -64,7 | -66,3 |
| 4 | 77,9 | 15,6 | -49,1 | -51,6 |
| 5 | 74,8 | 15,0 | -34,2 | -37,7 |
| 6 | 71,8 | 14,4 | -19,8 | -24,6 |
| 7 | 68,9 | 13,8 | -6,0 | -12,2 |
| 8 | 66,1 | 13,2 | 7,2 | -0,4 |
| 9 | 63,5 | 12,7 | 19,9 | 10,7 |
| 12 | 56,2 | 11,2 | 55,0 | 40,5 |
| 18 | 44,0 | 8,8 | 113,6 | 87,1 |
| 24 | 34,4 | 6,9 | 159,5 | 120,5 |

Diskonto 1,5% per bulan. Angka pelanggan dibulatkan satu desimal.

Yang terlihat:

- Uang akuisisi kembali di bulan ke-8 (ke-9 setelah diskonto).
- Dalam 12 bulan, tiap pelanggan yang diakuisisi memberi sisa sekitar Rp 550.000 di atas CAC.
- Dalam 24 bulan sisa sekitar Rp 1.590.000 (Rp 1.200.000 terdiskonto). Nilai selanjutnya bergantung pada pelanggan yang masih bertahan, dan itu belum pernah diamati kalau usaha baru berumur setahun.

### Membandingkan cohort

Buat tabel dengan baris per bulan mulai dan kolom umur dalam bulan. Kalau cohort baru bertahan lebih baik daripada cohort lama, produk atau pemilihan pelanggan membaik. Kalau cohort baru lebih buruk, mungkin kanal akuisisi mulai menjangkau orang yang kurang cocok, walaupun total pelanggan masih naik.

| Cohort | Bulan 1 | Bulan 2 | Bulan 3 | Bulan 4 |
|---|---|---|---|---|
| Januari | 100% | 92% | 85% | 78% |
| Februari | 100% | 90% | 81% | 73% |
| Maret | 100% | 85% | 72% | - |

Contoh ilustrasi di atas memberi peringatan: Maret lebih buruk di bulan kedua dan ketiga. Tanyakan apa yang berubah pada Maret sebelum menambah anggaran iklan.

## 2.9 Payback dan Uang yang Dibutuhkan untuk Tumbuh

**Payback period** adalah waktu sampai kontribusi dari pelanggan menutup CAC.

```
Payback sederhana = CAC / kontribusi per bulan
                  = 1.200.000 / 200.000 = 6 bulan
```

Rumus ini mengandaikan tidak ada yang berhenti. Dengan churn, payback lebih lama. Pada churn 5%, hitungan per bulan memberi 7 bulan. Pada cohort di 2.8, 8 bulan.

### Kurva J

Sekarang Studio Kanvas tidak mengakuisisi sekali, melainkan **setiap bulan**: 20 pelanggan baru, CAC Rp 1.200.000, kontribusi Rp 200.000, churn 5%. Uang akuisisi dikeluarkan di bulan pelanggan datang.

| Bulan | Pelanggan aktif | Arus kas bulan itu (juta) | Kas kumulatif (juta) |
|---|---|---|---|
| 1 | 20 | -20,0 | -20,0 |
| 3 | 57 | -12,6 | -48,8 |
| 6 | 106 | -2,8 | -66,7 |
| 7 | 121 | 0,1 | -66,5 |
| 9 | 148 | 5,6 | -58,0 |
| 12 | 184 | 12,8 | -26,7 |
| 18 | 241 | 24,2 | 91,8 |
| 24 | 283 | 32,6 | 267,8 |

Arus kas bulanan negatif enam bulan. Kas kumulatif mencapai titik terendah sekitar **minus Rp 66,7 juta** dan baru kembali positif di bulan ke-14. Bentuk turun lalu naik ini sering disebut **kurva J**.

Titik terendah itu adalah **kebutuhan dana minimum** untuk rencana ini. Itu belum termasuk biaya tetap, keterlambatan, dan cadangan. Kalau kas bebas Studio Kanvas hanya Rp 40 juta, rencana ini tidak bisa dijalankan walaupun rasio LTV terhadap CAC terlihat baik.

### Tumbuh lebih cepat butuh uang lebih banyak

| Skenario | Titik terendah kas (juta) | Catatan |
|---|---|---|
| 20 pelanggan baru, CAC 1,2 juta, churn 5% | -66,7 | Dasar |
| 40 pelanggan baru, CAC 1,2 juta, churn 5% | -133,3 | Lubang dua kali lipat |
| 20 pelanggan baru, CAC 1,2 juta, churn 8% | -72,2 | Pemulihan jauh lebih lambat |
| 20 pelanggan baru, CAC 1,8 juta, churn 5% | -171,4 | CAC naik 50%, lubang lebih dari dua kali |

Baris kedua adalah paradoks yang membingungkan banyak pendiri: unit yang menguntungkan bisa menghabiskan kas lebih cepat karena diperbanyak. Baris terakhir menunjukkan bahwa CAC yang meleset sangat berbahaya, dan CAC sering naik justru ketika anggaran diperbesar.

### Memperpendek payback

| Cara | Pengaruh | Risiko |
|---|---|---|
| Bayar tahunan di muka | Kas masuk di hari pertama | Potongan harga, kewajiban setahun |
| Biaya pemasangan atau onboarding | Menutup sebagian CAC | Calon pelanggan mundur |
| Harga dinaikkan | Kontribusi naik | Konversi turun, churn naik |
| Fokus pada kanal CAC rendah | Lubang lebih dangkal | Volume terbatas |
| Perbaiki onboarding | Churn awal turun | Butuh waktu dan tenaga |

Contoh paket tahunan: pelanggan membayar Rp 2.500.000 di muka, CAC Rp 1.200.000. Pada hari pertama kas dari pelanggan itu sudah positif Rp 1.300.000, yang cukup untuk biaya variabel Rp 50.000 selama 12 bulan (Rp 600.000) dan masih tersisa. Kalau sebagian besar pelanggan mau membayar tahunan, lubang kurva J bisa hampir hilang. Berapa yang mau, hanya bisa diketahui dengan menawarkan.

### Contoh: menggabungkan bulanan dan tahunan

Ulangi rencana 20 pelanggan baru per bulan, tetapi 6 di antaranya memilih paket tahunan Rp 2.500.000 di muka dan 14 membayar bulanan (ilustrasi). CAC sama, churn pelanggan bulanan 5%, pelanggan tahunan tidak bisa berhenti sebelum 12 bulan.

| Bulan | Pelanggan bulanan | Pelanggan tahunan | Arus kas bulan itu (juta) | Kas kumulatif (juta) |
|---|---|---|---|---|
| 1 | 14 | 6 | -6,5 | -6,5 |
| 3 | 40 | 18 | -1,9 | -12,6 |
| 6 | 74 | 36 | 4,0 | -6,2 |
| 9 | 104 | 54 | 9,0 | 16,1 |
| 12 | 129 | 72 | 13,1 | 51,5 |

Arus kas bulanan = kontribusi 0,2 juta dari tiap pelanggan bulanan, dikurangi biaya variabel 0,05 juta untuk tiap pelanggan tahunan, ditambah 6 x 2,5 juta dari pembayaran tahunan baru, dikurangi CAC 24 juta.

Titik terendah turun dari sekitar Rp 66,7 juta menjadi Rp 12,6 juta, tanpa investor dan tanpa pinjaman. Harganya adalah potongan untuk pelanggan tahunan. Dua peringatan. Pertama, angka 30% yang memilih tahunan adalah asumsi yang harus diuji. Kedua, bulan ke-13 pelanggan tahunan mulai memutuskan memperpanjang atau tidak, sehingga tabel 12 bulan ini belum memperlihatkan seluruh cerita.

Perhitungan runway dan proyeksi kas mingguan dibahas di bab 3. Sumber dana untuk menutup lubang dibahas di bab 4 dan 5.

## 2.10 Uji Kepekaan

Hasil unit economics bergantung pada asumsi yang belum pasti. Ubah dua variabel paling berpengaruh bersamaan. Kontribusi Rp 200.000 per bulan:

| CAC | Churn | LTV (juta) | LTV/CAC | Payback (bulan) |
|---|---|---|---|---|
| 900.000 | 3% | 6,67 | 7,4 | 5 |
| 900.000 | 5% | 4,00 | 4,4 | 5 |
| 900.000 | 8% | 2,50 | 2,8 | 6 |
| 1.200.000 | 3% | 6,67 | 5,6 | 7 |
| 1.200.000 | 5% | 4,00 | 3,3 | 7 |
| 1.200.000 | 8% | 2,50 | 2,1 | 8 |
| 1.800.000 | 3% | 6,67 | 3,7 | 11 |
| 1.800.000 | 5% | 4,00 | 2,2 | 12 |
| 1.800.000 | 8% | 2,50 | 1,4 | 16 |

LTV di tabel ini tanpa diskonto. Payback sudah memperhitungkan pelanggan yang berhenti.

Cara membaca:

1. Cari kombinasi terburuk yang masih masuk akal, bukan hanya yang terbaik.
2. Cari asumsi mana yang paling mengubah keputusan. Ukur asumsi itu lebih dulu.
3. Tulis ambang yang membuatmu berhenti, misalnya "kalau payback cohort melewati 12 bulan, anggaran iklan dibekukan".

Kamu mungkin mendengar patokan LTV/CAC minimal 3 dan payback di bawah 12 bulan. Anggap itu kebiasaan praktis di sebagian industri langganan, bukan hukum. Ambang yang tepat bergantung pada kas, biaya modal, dan seberapa yakin data retensimu.

## 2.11 Ketika Biaya Variabel Bergantung pada Pemakaian

Pada software biasa, biaya melayani satu pengguna tambahan sering kecil. Pada produk yang memakai model AI, tiap pemakaian bisa menimbulkan biaya, sehingga pengguna paling rajin bisa menjadi yang paling merugikan. Harga layanan model AI cepat berubah, jadi cek yang terbaru. Ekonomi AI dibahas lebih dalam di AIM2.

Studio Kanvas menimbang fitur AI berharga Rp 150.000 per bulan tanpa batas pemakaian (ilustrasi):

| Kelompok pengguna | Porsi | Biaya per bulan (Rp) | Porsi x biaya |
|---|---|---|---|
| Ringan | 80% | 20.000 | 16.000 |
| Sedang | 15% | 80.000 | 12.000 |
| Berat | 5% | 500.000 | 25.000 |
| **Rata-rata** | 100% | | **53.000** |

Kontribusi rata-rata Rp 97.000. Sekarang bayangkan pengguna berat tumbuh menjadi 15%, dengan ringan 70% dan sedang 15%:

```
Biaya rata-rata = 0,70 x 20.000 + 0,15 x 80.000 + 0,15 x 500.000
                = 14.000 + 12.000 + 75.000 = 101.000
Kontribusi      = 150.000 - 101.000 = 49.000
```

Kontribusi hampir separuh hilang tanpa harga atau jumlah pelanggan berubah. Yang berubah hanya campuran pengguna.

Pilihan desain yang bisa diuji:

- Kuota pemakaian per paket, dengan tambahan berbayar.
- Paket lebih mahal untuk pemakaian berat.
- Model yang lebih murah untuk tugas sederhana (ukur kualitasnya).
- Peringatan dan batas otomatis agar tagihan tidak melonjak.

Ukur biaya **per pengguna**, bukan hanya total tagihan. Kalau kamu hanya melihat total, kamu tidak tahu siapa yang rugi. Hitung juga biaya pengguna gratis atau uji coba sebagai bagian dari CAC.

## 2.12 Jasa dan Media

### Proyek dan jam

Untuk jasa, unit yang berguna adalah proyek, dan sumber daya langkanya jam.

```
Kontribusi proyek = nilai proyek - biaya langsung (subkontraktor, layanan khusus)
Kontribusi per jam = kontribusi proyek / seluruh jam yang terpakai
```

"Seluruh jam" termasuk penawaran, rapat, revisi, dan dukungan setelah serah terima.

| Proyek (ilustrasi) | Nilai | Biaya langsung | Jam | Kontribusi per jam |
|---|---|---|---|---|
| Aplikasi khusus | 60.000.000 | 6.000.000 | 450 | 120.000 |
| Situs dari templat | 12.000.000 | 500.000 | 60 | sekitar 191.700 |

Proyek besar tampak lebih bergengsi, tetapi proyek templat menghasilkan lebih banyak per jam. CAC juga berlaku: proposal yang kalah adalah biaya akuisisi.

### Media

Pendapatan media bisa datang dari pembaca yang berlangganan, iklan, sponsor, atau penjualan lain. Unitnya berbeda untuk tiap sumber. Audiens besar tidak otomatis bernilai. Tanyakan: berapa kontribusi per 1.000 pembaca aktif dari tiap sumber, berapa biaya mendapat dan mempertahankan pembaca, dan seberapa bergantung pada satu platform. Aturan dan bagi hasil platform cepat berubah, jadi cek yang terbaru. Model bisnis media dibahas di AIM3.

Contoh hitungan untuk buletin Studio Kanvas dengan 4.000 pembaca aktif per bulan (ilustrasi terpisah):

| Sumber per bulan | Perhitungan | Kontribusi (Rp) |
|---|---|---|
| Sponsor | 2 slot x 1.500.000, dikurangi biaya penjualan 600.000 | 2.400.000 |
| Pembaca berbayar | 80 orang x (30.000 - biaya pembayaran 3.000) | 2.160.000 |
| **Total** | | **4.560.000** |
| Per 1.000 pembaca aktif | 4.560.000 / 4 | 1.140.000 |

Produksi konten memakai 60 jam sebulan. Kalau waktu itu dihargai Rp 100.000 per jam, biayanya Rp 6.000.000, lebih besar daripada kontribusinya. Buletin itu belum berdiri sendiri. Ia mungkin tetap layak bila mendatangkan pelanggan software, tetapi klaim itu harus dihitung: berapa pelanggan datang dari buletin, dan berapa CAC yang dihemat. Misalnya, 3 pelanggan per bulan dengan CAC Rp 1.200.000 berarti penghematan sekitar Rp 3.600.000, sehingga totalnya Rp 8.160.000 dan melewati biaya waktu. Kalau yang datang hanya 1 pelanggan, totalnya Rp 5.760.000 dan belum menutup.

## 2.13 Dari Hitungan ke Keputusan

| Keadaan | Tanda | Keputusan | Pendanaan |
|---|---|---|---|
| Rugi per unit | CM negatif | Perbaiki harga atau biaya, atau hentikan | Jangan menambah dana untuk memperbesar |
| CM positif, LTV di bawah CAC | Pelanggan tidak menutup biaya mendapatkannya | Kurangi akuisisi berbayar, cari kanal lain, perbaiki retensi | Tunda |
| LTV di atas CAC, payback panjang | Lubang kurva J dalam | Perpendek payback, ukur retensi lebih lama | Mungkin butuh dana luar |
| LTV di atas CAC, payback pendek | Uang cepat kembali | Perbesar bertahap, pantau CAC tambahan | Bisa dibiayai sendiri |
| Data belum cukup | Cohort berumur muda | Eksperimen kecil | Dana kecil bertahap |

### Lima pertanyaan sebelum memperbesar

1. Apakah CM positif setelah semua biaya variabel, termasuk retur, komisi, dan pemakaian AI?
2. Apakah CAC yang dipakai lengkap, dan sudah memakai biaya tambahan?
3. Seberapa panjang data retensinya?
4. Berapa titik terendah kas untuk rencana pertumbuhan, dan dari mana dananya?
5. Ambang apa yang membuat kita berhenti, dan siapa yang memantaunya?

Investor atau bank yang teliti kemungkinan akan menanyakan hal serupa. Menjawabnya lebih dulu membuat posisi tawarmu lebih kuat.

### Ritme tinjauan

Unit economics bukan dokumen sekali jadi. Sebulan sekali, sediakan satu jam bersama orang yang memegang angka. Bandingkan CM, CAC, dan retensi dengan bulan sebelumnya, tulis satu penyebab untuk tiap perubahan besar, dan periksa apakah ada ambang berhenti yang terlewati. Kalau sebuah asumsi ternyata salah, ubah rencananya, bukan hanya angkanya di spreadsheet. Catat juga keputusan yang diambil dan alasannya, supaya tiga bulan kemudian kamu bisa memeriksa apakah dugaanmu benar.

## 2.14 Mengumpulkan Data yang Belum Ada

Di usaha kecil, hambatan utama unit economics bukan rumus, tetapi angkanya belum pernah dicatat. Mulai dari yang paling berpengaruh.

### Biaya per batch

Ikuti satu batch dari awal sampai dikemas. Contoh catatan (ilustrasi):

| Yang dicatat | Contoh | Cara mengukur |
|---|---|---|
| Parafin dipakai | 12,5 kg | Timbang sebelum dilelehkan |
| Pewarna dan pewangi | dalam gram | Timbangan kecil |
| Lilin jadi layak jual | 38 lusin | Hitung setelah disortir |
| Cacat | 2 lusin | Catat jenis cacatnya |
| Jam kerja | 9 jam orang | Jam mulai dan selesai |

Kalau batch direncanakan 40 lusin tetapi hanya 38 yang layak jual, biaya batch harus dibagi 38, bukan 40. Misalnya biaya variabel batch Rp 1.520.000: per lusin layak jual Rp 40.000, sedangkan pembagian dengan 40 memberi Rp 38.000. Selisih Rp 2.000 itu sekitar 11% dari CM grosir Rp 18.800. Kalau lilin cacat bisa dilelehkan ulang, kurangi nilai bahan yang terselamatkan dan tambahkan jam ulangnya.

Ukur beberapa batch, karena satu batch bisa kebetulan bagus atau buruk. Catat warna, ukuran, dan siapa yang mengerjakan. Sekaligus, kamu sedang mendokumentasikan pengetahuan produksi.

### Akuisisi dan retensi

Untuk software atau media, siapkan satu tabel pelanggan sederhana: tanggal mulai, sumber, paket, harga setelah diskon, tanggal berhenti, dan alasan berhenti. Untuk CAC, catat jam yang dipakai menjual dan membuat konten tiap minggu, walaupun kasar. Data pelanggan adalah data pribadi, jadi batasi aksesnya dan cek aturan perlindungan data terbaru.

### Tingkat keyakinan

Beri label pada tiap angka: diukur, dari nota, perkiraan orang berpengalaman, atau tebakan. Keputusan besar tidak boleh bertumpu pada angka berlabel tebakan tanpa diuji dulu. Perbarui kartu unit economics tiap bulan atau saat harga bahan, ongkir, komisi, atau biaya layanan berubah.

## 2.15 Studi Kasus

### Kasus 1: MoviePass

MoviePass adalah layanan langganan bioskop di Amerika Serikat. Pada 2017 harganya diturunkan menjadi sekitar US$10 per bulan untuk menonton hingga satu film per hari, sementara perusahaan pada dasarnya membayar harga tiket kepada bioskop. Harga satu tiket sering mendekati atau melebihi biaya langganan sebulan. Jumlah pelanggan melonjak, kerugian ikut melonjak, syarat layanan berulang kali diubah, dan layanan berhenti pada 2019.

Pertanyaan diskusi:

- Apa unit dan biaya variabelnya? Mengapa pertumbuhan memperburuk keadaan?
- Pendapatan lain seperti apa yang harus ada agar modelnya masuk akal, dan bagaimana kamu akan mengujinya sebelum memperbesar?
- Apa kemiripannya dengan paket AI tanpa batas di 2.11?

### Kasus 2: Blue Apron

Blue Apron menjual paket bahan masakan berlangganan di Amerika Serikat dan melakukan penawaran saham perdana pada 2017. Perusahaan mengeluarkan banyak biaya pemasaran untuk mendapat pelanggan, sementara banyak pelanggan tidak bertahan lama. Harga sahamnya turun tajam sesudahnya dan perusahaan bertahun-tahun berjuang menuju laba.

Untuk angka rinci, baca dokumen resmi perusahaan. Pertanyaan diskusi:

- Mengapa churn awal yang tinggi membuat CAC sulit kembali?
- Apa yang akan terlihat di tabel cohort lebih awal daripada di laporan laba rugi?
- Pilihan apa yang tersedia selain menambah anggaran pemasaran?

### Kasus 3: Diskon Studio Kanvas (fiktif, angka ilustrasi)

Studio Kanvas memberi diskon 50% untuk tiga bulan pertama. Pendaftar naik dari 20 menjadi 45 per bulan dan tim merayakan. Harga Rp 250.000 menjadi Rp 125.000 selama tiga bulan, kontribusi menjadi Rp 75.000. Biaya akuisisi naik dari Rp 24.000.000 menjadi Rp 36.000.000, sehingga CAC tampak turun dari Rp 1.200.000 menjadi Rp 800.000.

Tetapi Bayu melihat bahwa churn pada bulan keempat, saat harga penuh berlaku, mencapai 35%.

Hitungan untuk satu pelanggan promo, anggap tidak ada churn di tiga bulan pertama:

```
Kontribusi bulan 1-3      = 3 x 75.000 = 225.000
CAC                       = 800.000
Sisa belum kembali        = 575.000
Bertahan setelah promo    = 65%
Kontribusi per pelanggan awal tiap bulan sesudah promo = 0,65 x 200.000 = 130.000
```

Kalau 65% itu tidak berkurang lagi, dibutuhkan sekitar 4,4 bulan tambahan, sehingga payback jatuh di bulan ke-8. Dengan churn lanjutan, lebih lama. Sebelum promo, payback sederhana 6 bulan.

Pertanyaan diskusi: apakah promo ini sukses? Data apa lagi yang kamu perlukan? Bagaimana kamu merancang promo yang tidak menarik orang yang hanya mencari harga murah?

## Kesalahan Umum

- **Memakai penjualan, bukan kontribusi, untuk LTV.** Hasilnya membengkak berkali lipat.
- **CAC hanya iklan.** Waktu orang, potongan, dan contoh gratis terlupa.
- **Rata-rata yang menyembunyikan.** Kanal rugi ditutupi kanal untung.
- **Churn dari data tiga bulan diproyeksikan bertahun-tahun.**
- **Menganggap rasio LTV/CAC yang tinggi berarti aman.** Lubang kas tetap bisa membunuh usaha.
- **Mengabaikan kapasitas.** CM per unit tinggi tetapi menghabiskan sumber daya langka.
- **Melupakan modal kerja.** Tempo pelanggan memperpanjang payback yang sebenarnya.
- **Mengira biaya variabel akan turun sendiri saat besar.** Turunkan asumsinya hanya kalau ada dasar, misalnya penawaran supplier tertulis.

## Rangkuman

- Unit economics memeriksa satu unit: pendapatan, biaya variabel, biaya mendapatkannya, dan lama ia bertahan.
- Contribution margin berlapis menunjukkan di mana uang habis, dari produk, kanal, sampai pemasaran.
- Kalau ada sumber daya langka, bandingkan kontribusi per jam atau per satuan sumber daya itu.
- CAC harus lengkap. LTV harus memakai kontribusi, idealnya terdiskonto, dan disertai skenario churn.
- Cohort memperlihatkan bentuk retensi dan memperingatkan lebih awal daripada total.
- Payback menentukan kebutuhan dana. Akuisisi bulanan membentuk kurva J, dan titik terendahnya adalah dana minimum, belum termasuk cadangan.
- Biaya berbasis pemakaian, seperti AI, harus diukur per pengguna.
- Perbesar hanya setelah unit sehat, data cukup, dan dananya jelas.

## Glosarium

| Istilah | Arti |
|---|---|
| Unit economics | Hitungan untung rugi pada tingkat satu unit usaha |
| Contribution margin | Pendapatan dikurangi biaya variabel |
| CM1, CM2, CM3 | Lapisan margin kontribusi; definisinya ditetapkan tiap usaha |
| CAC | Biaya untuk mendapatkan satu pelanggan baru |
| LTV | Perkiraan total kontribusi pelanggan selama hubungannya |
| Churn | Bagian pelanggan yang berhenti dalam suatu periode |
| Cohort | Kelompok pelanggan yang mulai pada waktu yang sama |
| Payback period | Waktu sampai kontribusi menutup CAC |
| Kurva J | Kas kumulatif yang turun dulu lalu naik |
| Diskonto | Penyesuaian nilai uang masa depan ke nilai sekarang |

## Soal Latihan

### Bagian A: Konsep

1. Mengapa pilihan unit memengaruhi kesimpulan?
2. Apa beda CM1, CM2, dan CM3 dalam contoh bab ini?
3. Mengapa upah karyawan harian tidak selalu biaya variabel?
4. Sebutkan tiga komponen CAC yang sering terlupa.
5. Mengapa LTV dihitung dari kontribusi?
6. Apa yang bisa dilihat dari tabel cohort yang tidak terlihat dari jumlah pelanggan total?
7. Mengapa unit yang menguntungkan bisa menguras kas saat diperbanyak?
8. Mengapa patokan LTV/CAC 3 tidak boleh dipakai sebagai hukum?
9. Mengapa paket tanpa batas berisiko pada produk dengan biaya berbasis pemakaian?
10. Dalam keadaan apa menambah dana justru memperburuk masalah unit economics?

### Bagian B: Hitungan

Semua angka ilustrasi terpisah.

**B1.** Satu lusin lilin aroma dijual Rp 75.000. Bahan Rp 32.000, upah borongan Rp 7.000, kemasan Rp 6.000, kirim Rp 4.000, retur 2% dari harga. Waktu pengerjaan 0,35 jam per lusin. Hitung CM per lusin, rasio CM, dan CM per jam.

**B2.** Biaya bulan ini: iklan Rp 6.000.000, waktu staf untuk konten Rp 3.000.000, alat Rp 1.000.000. Pelanggan baru 25 orang, 18 di antaranya dari iklan. Hitung CAC lengkap dan biaya iklan per pelanggan dari iklan. Angka mana untuk keputusan menambah staf konten?

**B3.** Kontribusi Rp 150.000 per bulan, churn 6%, diskonto 1,5% per bulan, CAC Rp 800.000. Hitung LTV, LTV terdiskonto, kedua rasio terhadap CAC, payback tanpa churn, dan payback dengan churn (hitung kumulatif kontribusi).

**B4.** Usaha mendapat 10 pelanggan baru tiap bulan, CAC Rp 900.000, kontribusi Rp 150.000 per pelanggan aktif, tanpa churn. Pelanggan mulai memberi kontribusi di bulan ia datang. Susun arus kas bulan 1 sampai 6 dan kumulatifnya. Berapa dana minimum sampai bulan ke-6?

**B5.** Paket AI berharga Rp 200.000. Biaya per bulan: 70% pengguna Rp 30.000, 25% pengguna Rp 100.000, 5% pengguna Rp 900.000. (a) Hitung kontribusi rata-rata. (b) Hitung lagi kalau biaya pengguna berat dibatasi menjadi Rp 300.000 lewat kuota dan tidak ada yang berhenti.

**B6.** Cohort 200 pelanggan, CAC Rp 500.000 per orang, kontribusi Rp 100.000 per pelanggan aktif. Pelanggan aktif bulan 1 sampai 6: 200, 170, 153, 145, 141, 139. (a) Hitung kumulatif kontribusi sampai bulan 6. (b) Apakah CAC sudah kembali? (c) Kalau bulan 7 aktif 137, apa jawabannya?

### Bagian C: Kasus

**C1. "Daring lebih untung."** Dina ingin memindahkan sebagian besar tenaga produksi ke penjualan daring karena harga jualnya paling tinggi. Gunakan tabel di 2.3 untuk menanggapinya. Sebutkan data yang masih perlu dikumpulkan dan eksperimen yang kamu usulkan.

**C2. "Ayo gandakan iklan."** Studio Kanvas punya 5 bulan data, churn rata-rata 5%, CAC Rp 1.200.000, kas bebas Rp 80.000.000. Raka ingin menaikkan akuisisi dari 20 menjadi 40 pelanggan per bulan. Berdasarkan 2.9, apa rekomendasimu? Sertakan risiko dan ambang berhenti.

## Tugas Lapangan: Kartu Unit Economics

### Langkah 1: Pilih unit

Pilih satu unit dari usahamu, misalnya satu lusin di satu kanal atau satu pelanggan software. Tulis mengapa unit itu.

### Langkah 2: Isi kartu

| Pos | Nilai | Sumber data | Keyakinan |
|---|---|---|---|
| Harga bersih | | | |
| Biaya langsung | | | |
| Biaya antar dan jual | | | |
| Biaya pemasaran per unit | | | |
| Contribution margin | | | |
| Jam atau sumber daya langka per unit | | | |
| Kapan uang keluar dan masuk | | | |
| CAC | | | |
| Retensi atau pembelian ulang | | | |

Untuk pabrik lilin, takaran dan waktu kerja mungkin hanya diketahui ayahmu. Timbang dan ukur beberapa batch bersama, jelaskan tujuannya, dan simpan hasilnya dengan aman.

### Langkah 3: Tiga skenario

Buat skenario hati-hati, dasar, dan optimistis. Ubah hanya asumsi yang paling tidak pasti.

### Langkah 4: Keputusan

Pakai tabel 2.13. Tulis satu keputusan, satu eksperimen 30 hari, ukuran berhasil, dan ambang berhenti.

Kirim kartu dan keputusanmu kepada Claude sebagai dosen untuk dinilai dan didiskusikan.

## Bacaan Lanjutan

- Alistair Croll dan Benjamin Yoskovitz, *Lean Analytics*. Memilih ukuran sesuai tahap dan model usaha.
- John Doerr, *Measure What Matters*. Menetapkan sasaran dan ukuran (lebih umum, bukan khusus unit economics).
- Rob Walling, *The SaaS Playbook*. Praktik usaha software berlangganan yang dibiayai sendiri.

Di bab berikutnya kamu akan mengubah unit economics menjadi proyeksi kas mingguan, burn rate, dan runway.
