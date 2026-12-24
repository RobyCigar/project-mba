# Bab 2. Produktivitas dan OEE

> OPS4 Otomatisasi, Biaya Pabrik, dan Skala Produksi. Prasyarat: bab 1. Kapasitas dan bottleneck sudah diperkenalkan di C07; bab ini memakainya untuk mengukur kinerja harian. Semua angka adalah **angka ilustrasi**.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan produksi, produktivitas, efisiensi, dan utilisasi.
2. Menghitung output per jam, yield, dan produktivitas tenaga kerja.
3. Mencatat waktu henti dengan kategori yang bisa ditindaklanjuti.
4. Menghitung OEE beserta tiga komponennya dan menafsirkannya dengan hati-hati.
5. Menemukan bottleneck dari data dan menilai nilai satu menit di sana.
6. Memilih perbaikan yang menaikkan output yang benar-benar bisa dijual.
7. Memperkenalkan pengukuran tanpa membuat tim merasa diawasi.

Alasan bab ini ada sebelum bab otomatisasi: mesin baru yang dipasang di proses yang belum diukur sering hanya mempercepat bagian yang tidak perlu dipercepat.

## Cara Belajar Bab Ini

Sediakan satu sampai dua minggu. Kerjakan contoh di 2.5 dengan kalkulator sebelum membaca hasilnya. Lalu, kalau memungkinkan, amati satu hari produksi dengan lembar di 2.4. Satu hari pengamatan akan mengajarkan lebih banyak daripada membaca bab ini dua kali. Catat apa adanya, termasuk hal yang membuatmu heran.

## 2.1 Produksi Bukan Produktivitas

Kalimat "minggu ini produksinya naik" terdengar bagus, tetapi belum mengatakan apa-apa tentang cara kerja. Produksi bisa naik karena lembur, tambah orang, atau sekadar pesanan lebih banyak.

**Produksi** (output) adalah jumlah yang dihasilkan. **Produktivitas** (productivity) adalah keluaran dibagi masukan yang dipakai.

```
Produktivitas = keluaran baik / masukan
```

Masukan bisa berupa jam kerja, kilogram parafin, jam cetakan, atau rupiah. Tiap pilihan menjawab pertanyaan berbeda.

| Ukuran | Rumus | Pertanyaan yang dijawab |
| --- | --- | --- |
| Produktivitas tenaga kerja | Batang baik / jam orang | Seberapa banyak hasil dari waktu tim? |
| Output per jam | Batang baik / jam produksi | Seberapa cepat pabrik menghasilkan? |
| Yield bahan | Berat produk baik / berat bahan masuk | Seberapa banyak bahan menjadi produk? |
| Biaya per batang baik | Biaya / batang baik | Berapa harga dari semua itu? (bab 1) |

Ada dua istilah lain yang sering tertukar. **Efisiensi** membandingkan hasil nyata dengan standar, misalnya 90 batang per jam dibanding standar 100 berarti efisiensi 90%. **Utilisasi** (utilization) membandingkan waktu terpakai dengan waktu tersedia. Cetakan yang terisi 6 dari 8 jam punya utilisasi 75%. C07 bab 3 membahas keduanya dalam konteks kapasitas.

Utilisasi tinggi belum tentu baik. Karyawan yang terus menuang lilin untuk stok yang tidak laku punya utilisasi tinggi dan menghasilkan masalah. Ukuran produktivitas hanya berarti bila keluarannya dibutuhkan pelanggan.

### Contoh sederhana

Hari Senin (angka ilustrasi) dua orang bekerja masing-masing 8 jam dan menghasilkan 484 batang baik. Produktivitas tenaga kerjanya:

```
484 batang / 16 jam orang = 30,25 batang per jam orang
```

Selasa hasilnya 520 batang, tetapi ada orang ketiga yang ikut 8 jam: 520 / 24 = 21,7 batang per jam orang. Produksi naik, produktivitas turun. Mungkin itu wajar karena orang ketiga sedang dilatih. Angka tidak memberi tahu alasannya, hanya memberi tahu bahwa ada yang perlu ditanyakan.

## 2.2 Yield dan Aliran Mutu

**Yield** adalah bagian masukan yang keluar sebagai hasil baik. Di bab 1 yield dihitung dari batang. Untuk bahan, hitung dari berat.

```
Yield bahan = berat batang baik / berat parafin masuk
```

Pada hari Senin, 53 kg parafin dipakai dan 484 batang baik seberat 100 gram dihasilkan, yaitu 48,4 kg. Yield bahannya 48,4 / 53 = 91,3%. Sisanya berupa batang cacat, sisa panci, tetesan, dan potongan saat merapikan. Sebagian bisa dilelehkan ulang. Catat beratnya terpisah supaya kamu tahu mana yang benar-benar hilang.

### Yield bertingkat

Produk melewati beberapa tahap, dan setiap tahap bisa membuang sebagian. Misalkan 96% lolos tahap tuang, 98% lolos tahap perapian, dan 99% lolos tahap kemas. Peluang satu batang lolos semuanya tanpa masalah:

```
Yield gabungan = 0,96 x 0,98 x 0,99 = 0,931
```

Angka ini disebut **rolled throughput yield**. Tiap tahap tampak baik, tetapi gabungannya kehilangan sekitar 7%. Karena itu mencatat cacat hanya di akhir tidak cukup. Catat di tahap mana cacat terlihat, dan sedapat mungkin di tahap mana ia terjadi. Pengumpulan data cacat dengan check sheet dibahas di OPS2 bab 3.

Ada pula **first pass yield**, yaitu bagian yang lolos tanpa dikerjakan ulang. Batang yang permukaannya berlubang lalu ditambal memang akhirnya terjual, tetapi ia memakai waktu dua kali. Kalau yang dihitung hanya hasil akhir, pekerjaan ulang itu tidak terlihat.

## 2.3 Waktu Henti

**Waktu henti** (downtime) adalah waktu ketika proses seharusnya berjalan tetapi tidak berjalan. Kuncinya ada pada kata "seharusnya". Istirahat makan yang dijadwalkan bukan waktu henti. Menunggu parafin leleh di tengah jam produksi adalah waktu henti bagi stasiun tuang.

Bedakan dua kelompok:

- **Direncanakan**: ganti warna, pembersihan terjadwal, perawatan alat, rapat singkat di dalam jam produksi.
- **Tidak direncanakan**: cetakan macet, gas habis, listrik padam, bahan belum datang, orang dipanggil mengurus pengiriman.

Ganti warna memang direncanakan, tetapi tetap mengurangi waktu menghasilkan. Jadi ia dihitung sebagai kehilangan agar kamu terdorong mempersingkatnya.

Kategori yang dicatat harus sedikit dan jelas. Lima sampai tujuh kategori cukup. Contoh untuk pabrik lilin:

| Kode | Kategori | Contoh |
| --- | --- | --- |
| G | Ganti warna atau ukuran | Membersihkan panci, mengganti cetakan |
| L | Menunggu leleh | Panci belum siap saat cetakan kosong |
| C | Cetakan atau alat rusak | Lilin lengket, cetakan bocor |
| B | Menunggu bahan | Sumbu atau kemasan habis |
| O | Orang tidak di tempat | Menerima kiriman, melayani pembeli |
| X | Lain-lain | Wajib diberi keterangan |

Kalau kategori "lain-lain" menjadi yang terbesar, kategorimu belum pas.

Tentukan juga batas pencatatan, misalnya berhenti 3 menit atau lebih. Henti yang lebih pendek tidak dicatat satu per satu, tetapi akan muncul sebagai kehilangan kecepatan di perhitungan OEE.

## 2.4 Lembar Pengamatan Harian

Alatnya cukup selembar kertas di dekat stasiun utama.

| Jam mulai henti | Jam selesai | Menit | Kode | Keterangan singkat |
| --- | --- | --- | --- | --- |
| 08.00 | 08.25 | 25 | L | Panci baru dinyalakan jam 08.00 |
| 10.10 | 10.30 | 20 | G | Putih ke merah |
| 13.40 | 13.55 | 15 | C | Cetakan lengket |
| 15.00 | 15.20 | 20 | G | Merah ke kuning |

Di bawahnya, catat per batch: batang dituang dan batang baik. Orang yang mengisi adalah orang yang bekerja di stasiun itu, atau satu orang yang ditunjuk. Jelaskan bahwa yang diukur adalah proses, bukan orang. Jangan memakai lembar ini untuk menegur siapa pun di minggu pertama.

Ada godaan memakai stopwatch untuk menghitung gerakan tiap orang. Tunda dulu. Studi waktu rinci punya tempatnya, tetapi untuk menemukan kehilangan besar, catatan henti sederhana sudah cukup.

## 2.5 OEE: Satu Angka, Tiga Penyebab

**OEE** (Overall Equipment Effectiveness) adalah ukuran seberapa besar waktu produksi yang direncanakan benar-benar menghasilkan produk baik pada kecepatan ideal. Konsep ini berkembang dalam tradisi **TPM** (Total Productive Maintenance) di Jepang, yang banyak dikaitkan dengan Seiichi Nakajima.

OEE terdiri dari tiga faktor.

```
Availability = waktu jalan / waktu produksi terencana
Performance  = (waktu siklus ideal x total unit) / waktu jalan
Quality      = unit baik / total unit
OEE          = Availability x Performance x Quality
```

- **Waktu produksi terencana** (planned production time): waktu kerja dikurangi istirahat dan waktu yang memang tidak dijadwalkan untuk produksi.
- **Waktu jalan** (run time): waktu terencana dikurangi semua waktu henti.
- **Waktu siklus ideal** (ideal cycle time): waktu tercepat yang wajar per unit dalam kondisi baik.

### Menentukan waktu siklus ideal

Di Pelita Jaya, stasiun yang diukur adalah cetakan. Satu set cetakan berisi 50 lubang, dan satu putaran tuang sampai kosong kembali paling cepat 30 menit dalam kondisi baik. Artinya kecepatan ideal 100 batang per jam, atau 0,6 menit per batang.

Angka ideal ini menentukan seluruh hasil, jadi tetapkan dengan jujur. Kalau diambil dari hari yang santai, performance akan melampaui 100%. Kalau diambil dari angka katalog yang tidak pernah tercapai dengan lilin dan suhu ruanganmu, OEE tampak buruk tanpa arti. Gunakan hasil pengamatan putaran terbaik yang masih menghasilkan mutu baik, dan tulis dasarnya.

### Contoh terpandu: hari Senin

Data ilustrasi untuk satu hari:

- Jam kerja 480 menit, istirahat 60 menit, sehingga waktu produksi terencana 420 menit.
- Waktu henti: ganti warna 40 menit, cetakan lengket 15 menit, menunggu leleh 25 menit. Total 80 menit.
- Total batang keluar dari cetakan 510. Batang baik 484.

```
Waktu jalan  = 420 - 80 = 340 menit
Availability = 340 / 420 = 80,95%
Performance  = (0,6 x 510) / 340 = 306 / 340 = 90,00%
Quality      = 484 / 510 = 94,90%
OEE          = 0,8095 x 0,9000 x 0,9490 = 69,14%
```

Cara memeriksa cepat: OEE juga sama dengan waktu ideal untuk unit baik dibagi waktu terencana.

```
OEE = (0,6 x 484) / 420 = 290,4 / 420 = 69,14%
```

### Ke mana 420 menit pergi

| Penggunaan waktu | Menit | Porsi |
| --- | --- | --- |
| Menghasilkan batang baik pada kecepatan ideal | 290,4 | 69,1% |
| Membuat batang cacat | 15,6 | 3,7% |
| Berjalan lebih lambat dari ideal | 34,0 | 8,1% |
| Berhenti | 80,0 | 19,0% |
| **Total** | **420,0** | **100%** |

Tabel ini sering lebih berguna daripada angka OEE-nya. Ia menunjukkan bahwa henti adalah kehilangan terbesar, dan dari henti itu ganti warna adalah separuhnya.

### Enam kehilangan besar

Tradisi TPM membagi kehilangan menjadi enam kelompok.

| Faktor OEE | Kehilangan | Contoh di pabrik lilin |
| --- | --- | --- |
| Availability | Kerusakan | Cetakan bocor, kompor mati |
| Availability | Persiapan dan penyetelan | Ganti warna, menunggu suhu pas |
| Performance | Henti pendek dan menganggur | Lilin susah dilepas, mencari alat |
| Performance | Kecepatan berkurang | Pendinginan lebih lama di siang panas |
| Quality | Cacat dan pengerjaan ulang | Retak, lubang, warna belang |
| Quality | Kehilangan saat awal | Batang pertama sesudah ganti warna masih tercampur |

## 2.6 Menghitung OEE untuk Satu Minggu

Data lima hari (angka ilustrasi):

| Hari | Terencana (menit) | Henti (menit) | Total unit | Unit baik | OEE |
| --- | --- | --- | --- | --- | --- |
| Senin | 420 | 80 | 510 | 484 | 69,1% |
| Selasa | 420 | 60 | 540 | 518 | 74,0% |
| Rabu | 420 | 150 | 390 | 370 | 52,9% |
| Kamis | 420 | 50 | 555 | 505 | 72,1% |
| Jumat | 300 | 40 | 390 | 378 | 75,6% |
| **Minggu** | **1.980** | **380** | **2.385** | **2.255** | **68,3%** |

Untuk angka mingguan, jumlahkan dulu menit dan unit, baru hitung rasio.

```
Availability = (1.980 - 380) / 1.980 = 80,8%
Performance  = (0,6 x 2.385) / 1.600 = 89,4%
Quality      = 2.255 / 2.385 = 94,5%
OEE          = (0,6 x 2.255) / 1.980 = 68,3%
```

Rata-rata sederhana lima angka harian adalah sekitar 68,7%, sedikit berbeda karena Jumat yang pendek diberi bobot sama dengan hari penuh. Selisihnya kecil di sini, tetapi bisa besar bila panjang hari sangat bervariasi.

Sekarang baca polanya. Rabu jauh lebih buruk karena henti 150 menit. Kamis punya henti paling rendah dan unit terbanyak, tetapi quality-nya turun menjadi 91,0%. Mungkinkah mengejar kecepatan membuat cetakan dilepas sebelum cukup dingin? Itu hipotesis, bukan kesimpulan. Periksa jenis cacat hari Kamis sebelum bertindak.

## 2.7 Menafsirkan OEE dengan Hati-hati

Kamu akan menemukan angka patokan "OEE kelas dunia" di banyak tulisan. Jangan dipakai sebagai target. Angka itu datang dari konteks pabrik dan cara hitung yang berbeda. OEE paling berguna untuk membandingkan pabrikmu dengan dirinya sendiri, dengan definisi yang tidak berubah.

Beberapa batas yang perlu kamu ingat:

- **OEE tidak mengukur permintaan.** Membuat 700 batang dengan OEE tinggi tidak berguna kalau pesanan hanya 300.
- **OEE tidak mengukur biaya.** Menambah orang bisa menaikkan OEE sambil menaikkan biaya per batang.
- **OEE bisa dipermainkan.** Menghapus ganti warna dari waktu terencana membuat angka naik tanpa ada yang berubah di lantai.
- **OEE bisa mendorong batch besar.** Mengurangi ganti warna dengan membuat satu warna seminggu menaikkan availability, tetapi menumpuk stok dan membuat warna lain terlambat.
- **OEE dirancang untuk peralatan.** Untuk pekerjaan yang sepenuhnya manual, output per jam orang dan yield sering lebih jelas.

Tetapkan aturan definisi secara tertulis: apa yang dihitung waktu terencana, berapa waktu siklus ideal tiap produk, dan kapan batang dianggap baik. Kalau definisi berubah, tandai di grafik, jangan bandingkan diam-diam.

Kalau ada beberapa produk dengan waktu siklus berbeda, hitung waktu ideal tiap produk secara terpisah, jumlahkan, lalu bagi dengan waktu. Jangan memakai satu waktu siklus untuk lilin kecil dan lilin besar.

## 2.8 Bottleneck

**Bottleneck** adalah sumber daya yang kapasitasnya paling kecil dibanding kebutuhan, sehingga membatasi keluaran seluruh sistem. C07 bab 3 membahas cara menghitungnya dan gagasan Theory of Constraints yang dipopulerkan Eliyahu Goldratt. Di sini kita memakainya untuk memilih apa yang diukur dan diperbaiki.

Kapasitas tiap stasiun Pelita Jaya per jam (angka ilustrasi):

| Stasiun | Kapasitas (batang per jam) | Catatan |
| --- | --- | --- |
| Pelelehan | 150 | Satu panci |
| Tuang dan dingin | 100 | 50 lubang cetakan, 30 menit per putaran |
| Lepas dan rapikan | 130 | Dua orang |
| Kemas | 120 | Satu orang |

Stasiun tuang dan dingin adalah bottleneck. Keluaran pabrik tidak akan lebih dari 100 batang per jam, secepat apa pun pengemasan. Karena itu OEE diukur di sini.

Tanda lapangan bottleneck: barang menumpuk sebelum stasiun itu, stasiun sesudahnya sering menunggu, dan orang di sana tidak pernah santai. Tanda ini bisa menipu kalau jadwalnya berantakan, jadi periksa dengan hitungan.

### Nilai satu menit di bottleneck

Satu menit hilang di bottleneck adalah satu menit hilang bagi seluruh pabrik, **selama permintaan melebihi kapasitas**. Dengan harga Rp 6.000 dan biaya variabel Rp 3.600 per batang (ilustrasi C02 bab 1), margin kontribusi Rp 2.400. Pada kecepatan ideal 100 batang per jam, satu menit setara 1,67 batang, atau sekitar Rp 4.000. Setelah memperhitungkan performance dan quality yang tidak sempurna, nilainya sedikit lebih rendah.

Kalau pesanan lebih sedikit daripada kapasitas, satu menit yang diselamatkan tidak menambah penjualan. Nilainya hanya sebatas biaya yang benar-benar bisa dikurangi, misalnya lembur. Ini jebakan yang umum: perbaikan dihitung seolah semua tambahan output pasti laku.

### Contoh: mempersingkat ganti warna

Ganti warna Senin makan 40 menit. Kalau bisa dipangkas menjadi 20 menit, tambahan waktu jalan 20 menit. Dengan performance 90% dan quality 94,9%:

```
Tambahan batang baik per hari = 20 x (100/60) x 0,90 x 0,949 = 28,5 batang
Per bulan (25 hari) = sekitar 712 batang
Tambahan kontribusi = 712 x 2.400 = sekitar Rp 1.708.000 per bulan
```

Syaratnya: ada pembeli untuk tambahan itu dan stasiun lain sanggup menampung.

Cara memangkasnya berasal dari gagasan **SMED** (Single-Minute Exchange of Die) yang dikembangkan Shigeo Shingo. Intinya, pisahkan pekerjaan yang hanya bisa dilakukan saat proses berhenti (internal) dari pekerjaan yang bisa dilakukan saat proses masih jalan (external), lalu pindahkan sebanyak mungkin ke external. Di pabrik lilin:

- Takar pewarna warna berikutnya sebelum batch sekarang selesai.
- Siapkan panci kedua atau wadah campur terpisah, kalau aman dan terjangkau.
- Urutkan warna dari terang ke gelap agar pembersihan lebih ringan.
- Simpan alat pembersih di dekat panci.
- Tulis urutan ganti warna sebagai checklist satu halaman (OPS1 bab 6).

Jangan memangkas langkah keselamatan. Lilin cair panas dan mudah terbakar. Perubahan cara menangani panci harus diperiksa dari sisi bahaya, seperti di OPS1 bab 8.

### Bottleneck berpindah

Kalau kapasitas tuang dinaikkan, misalnya dengan menambah set cetakan hingga 140 batang per jam, bottleneck pindah ke pengemasan (120 batang per jam). Keluaran naik hanya sampai 120, bukan 140. Setelah setiap perbaikan, hitung ulang tabel kapasitas.

## 2.9 Dari Angka ke Tindakan

Pengukuran tanpa tindakan akan ditinggalkan. Pakai siklus mingguan yang pendek.

1. **Lihat** tabel kehilangan waktu minggu ini.
2. **Pilih satu** kehilangan terbesar yang bisa kamu pengaruhi.
3. **Tanyakan sebabnya** kepada orang yang mengerjakannya. Alat analisis akar masalah ada di OPS2 bab 5.
4. **Coba satu perubahan** selama satu minggu.
5. **Ukur lagi** dengan definisi yang sama.
6. **Bakukan** kalau berhasil, atau catat mengapa tidak.

Susun prioritas menurut nilai dan kemudahan.

| Kehilangan | Menit per minggu | Kemudahan | Tindakan awal |
| --- | --- | --- | --- |
| Ganti warna | 160 | Tinggi | Urutan warna, takar di muka |
| Menunggu leleh | 110 | Tinggi | Nyalakan panci lebih awal dengan penjaga |
| Cetakan lengket | 70 | Sedang | Catat cetakan mana, periksa suhu |
| Lain-lain | 40 | Belum jelas | Pecah kategorinya |

Angka menit di tabel ini ilustrasi terpisah. Perhatikan bahwa "nyalakan panci lebih awal" tidak boleh berarti panci panas tanpa orang yang mengawasi.

Hubungkan juga dengan bab 1. Setiap kehilangan punya harga: henti memakan jam kerja yang dibayar, cacat memakan bahan, dan kecepatan rendah menunda pesanan. Kalau tim hanya mendengar persentase, mereka sulit peduli. "Ganti warna minggu ini setara sekitar 230 batang yang tidak jadi" lebih mudah dipahami.

## 2.10 Contoh Terpandu: Lilin Dua Ukuran dalam Satu Hari

Perhitungan di 2.5 memakai satu produk. Kenyataannya, dalam sehari pabrik bisa menuang lebih dari satu ukuran. Misalkan (angka ilustrasi terpisah):

- Waktu terencana 420 menit, henti 70 menit, sehingga waktu jalan 350 menit.
- Lilin kecil: waktu siklus ideal 0,4 menit per batang, total 500, baik 470.
- Lilin besar: waktu siklus ideal 1,0 menit per batang, total 110, baik 104.

Jangan menjumlahkan batang kecil dan besar lalu memakai satu waktu siklus. Ubah dulu semuanya ke **menit ideal**.

```
Menit ideal total unit = 500 x 0,4 + 110 x 1,0 = 200 + 110 = 310
Menit ideal unit baik  = 470 x 0,4 + 104 x 1,0 = 188 + 104 = 292

Availability = 350 / 420 = 83,3%
Performance  = 310 / 350 = 88,6%
Quality      = 292 / 310 = 94,2%
OEE          = 292 / 420 = 69,5%
```

Quality di sini diukur dalam menit, sehingga cacat pada lilin besar berbobot lebih berat daripada cacat pada lilin kecil. Itu masuk akal karena lilin besar memakan lebih banyak waktu cetakan.

Perhatikan bahwa besok, kalau porsi lilin besar bertambah, jumlah batang akan turun walaupun OEE sama atau lebih baik. Itu sebabnya target harian dalam "jumlah batang" bisa tidak adil. Kalau ingin satu target sederhana untuk tim, menit ideal unit baik lebih tepat, dan bisa dijelaskan sebagai "berapa menit kerja cetakan yang benar-benar jadi barang".

## 2.11 Contoh Terpandu: Menimbang Dua Usul Perbaikan

Tim mengusulkan dua hal. Usul pertama datang dari karyawan yang mengemas: mempercepat pengemasan dengan menata ulang meja. Usul kedua dari karyawan tuang: menandai dan memperbaiki cetakan yang sering lengket. Keduanya murah. Mana yang dikerjakan dulu?

Data minggu itu (angka ilustrasi terpisah):

| Ukuran | Nilai |
| --- | --- |
| Henti karena cetakan lengket | 70 menit per minggu |
| Batang cacat karena lengket | 40 batang per minggu |
| Waktu pengemasan yang bisa dihemat | 150 menit per minggu |
| Permintaan | Melebihi kapasitas cetakan |

Usul pengemasan menghemat menit paling banyak. Tetapi pengemasan bukan bottleneck, sehingga 150 menit itu tidak menambah satu batang pun yang bisa dijual. Nilainya baru ada kalau waktu tersebut dipakai untuk pekerjaan lain, misalnya membantu melepas lilin atau menyiapkan warna berikutnya, atau mengurangi lembur.

Usul cetakan menambah waktu jalan di bottleneck. Perkiraan tambahan batang baik:

```
Dari waktu henti: 70 menit x (100/60) x 0,90 x 0,95 = sekitar 100 batang
Dari cacat yang hilang: 40 batang
Total = sekitar 140 batang per minggu
Kontribusi = 140 x 2.400 = Rp 336.000 per minggu
```

Kesimpulannya: kerjakan cetakan dulu. Usul pengemasan jangan ditolak begitu saja. Jelaskan alasannya kepada pengusul, dan pakai gagasannya untuk membebaskan waktu yang bisa diarahkan ke stasiun tuang. Cara menyampaikan penolakan atau penundaan menentukan apakah orang akan mengusulkan lagi.

Ada asumsi yang perlu diperiksa: semua 70 menit henti benar-benar bisa hilang. Lebih aman menghitung juga skenario separuh, yaitu sekitar 70 batang per minggu. Kalau biaya perbaikan cetakan masih tertutup dalam skenario itu, keputusanmu kokoh.

## 2.12 Kapasitas Efektif dan Janji kepada Pelanggan

OEE juga mengubah cara kamu menjanjikan tanggal kirim. Kapasitas ideal cetakan 100 batang per jam. Dengan waktu terencana 7 jam, kapasitas di atas kertas 700 batang per hari. Dengan OEE sekitar 69%, yang realistis hanya sekitar 480 batang baik.

```
Kapasitas realistis per hari = kapasitas ideal x OEE = 700 x 0,69 = 483 batang
Pesanan 5.000 batang = 5.000 / 483 = sekitar 10,4 hari produksi
Dengan kapasitas di atas kertas: 5.000 / 700 = sekitar 7,1 hari
```

Selisih tiga hari itulah sumber keterlambatan yang sering disalahkan pada "karyawan lambat". Saat menerima pesanan, pakai angka realistis, tambahkan cadangan untuk hari seperti Rabu di 2.6, dan jangan lupa pesanan lain yang sudah dijadwalkan. Penyusunan jadwal dan rencana menghadapi musim ramai dibahas di OPS3.

Variasi harian sama pentingnya dengan rata-rata. Dari tabel minggu itu, hasil harian penuh berkisar antara 370 dan 518 batang baik. Kalau jadwal disusun seolah setiap hari menghasilkan 518, hampir setiap minggu akan ada kejar-kejaran di hari Jumat. Gambar hasil harian sebagai grafik garis sederhana dan tempel di dinding. Orang cepat melihat pola yang tidak tampak di tabel.

## 2.13 Pertanyaan yang Sering Muncul

### Apakah perlu sensor atau aplikasi untuk menghitung OEE?

Belum. Kertas dan spreadsheet cukup untuk satu stasiun. Sistem pencatatan digital dibahas di bab 6 dan baru layak setelah definisi serta kategorimu stabil.

### Bagaimana kalau performance di atas 100%?

Berarti waktu siklus ideal terlalu longgar, hitungan unit salah, atau ada waktu henti yang tercatat padahal cetakan sebenarnya berjalan. Periksa ketiganya sebelum merayakan.

### Apakah waktu pendinginan dihitung henti?

Tidak, selama pendinginan adalah bagian dari siklus ideal. Kalau lilin dibiarkan jauh melewati waktu yang diperlukan karena tidak ada yang melepas, kelebihannya adalah kehilangan.

### Bagaimana dengan batang cacat yang dilelehkan ulang?

Di OEE tetap dihitung cacat, karena waktu cetakannya sudah hilang. Bahan yang kembali dicatat di perhitungan yield dan biaya.

### Berapa lama harus mengukur sebelum mengambil keputusan?

Untuk melihat kehilangan terbesar, satu sampai dua minggu sering sudah cukup. Untuk keputusan investasi, kumpulkan lebih lama dan sertakan bulan ramai, karena perilaku pabrik saat ramai bisa berbeda.

## 2.14 Di Luar Pabrik Lilin

Studio Kanvas (fiktif) tidak punya cetakan, tetapi logikanya berguna. Bottleneck bisa berupa satu orang yang harus meninjau semua hasil. "Waktu henti" berupa menunggu persetujuan klien, "cacat" berupa revisi karena brief tidak jelas. Jangan memaksakan rumus OEE ke pekerjaan kreatif atau pengembangan software. Jumlah baris kode atau jumlah konten per jam mudah dihitung dan mudah menyesatkan. Ukur waktu tunggu, pekerjaan ulang, dan hasil yang diterima. Kalau memakai alat AI untuk mempercepat produksi konten, harga dan kemampuannya cepat berubah, jadi cek yang terbaru dan ukur dampaknya dengan data sendiri.

## 2.15 Memperkenalkan Pengukuran di Usaha Keluarga

Ayahmu mungkin berkata, "Saya sudah tahu kapan macetnya." Sering kali itu benar. Jangan membantahnya. Minta beliau membantu menyusun kategori henti, lalu bandingkan dugaan beliau dengan catatan seminggu. Kalau cocok, pengetahuannya menjadi tertulis. Kalau berbeda, kalian punya bahan diskusi yang tidak menyerang siapa pun.

Untuk karyawan, tiga janji membantu:

- Angka tidak dipakai untuk memotong upah atau mempermalukan.
- Hasil dibagikan setiap minggu, termasuk yang jelek.
- Usul dari yang mengerjakan dicoba, dan dijelaskan kalau tidak bisa.

Jangan memberi bonus berdasarkan OEE. Orang akan berhenti mencatat henti, atau melepas lilin terlalu cepat demi angka.

## 2.16 Contoh Terpandu: Satu Rapat Mingguan 20 Menit

Berikut contoh bagaimana angka dipakai, bukan hanya dikumpulkan. Semua cerita fiktif.

Senin pagi, Dina, Pak Hasan, dan dua karyawan yang kita sebut Rina dan Joko berdiri di dekat meja cetakan. Di papan kecil tertulis empat angka minggu lalu: batang baik 2.255, OEE 68,3%, menit henti 380, dan hari terburuk Rabu dengan henti 150 menit.

Dina tidak mulai dari persentase. Ia bertanya, "Rabu itu apa yang terjadi?" Joko menjawab gas habis di tengah hari dan cadangannya kosong. Pak Hasan menambahkan bahwa biasanya ia sendiri yang mengingatkan, tetapi hari itu sedang keluar.

Di situ muncul temuan yang lebih penting daripada angkanya: pemeriksaan gas hanya ada di kepala satu orang. Kesepakatannya tiga baris. Joko memeriksa tabung cadangan setiap sore. Kalau cadangan terpakai, ia memberi tahu Dina hari itu juga. Dina menambahkan baris itu di checklist tutup hari.

Lalu Rina melaporkan bahwa dua cetakan di baris ujung sering lengket. Mereka sepakat menandainya dan mencatat selama seminggu sebelum memutuskan apakah diperbaiki atau diganti. Rapat selesai dalam 20 menit.

Pola agendanya bisa dipakai ulang:

1. Apa yang terjadi minggu lalu, dalam empat angka.
2. Satu kehilangan terbesar, diceritakan oleh yang mengalaminya.
3. Satu tindakan, satu penanggung jawab, satu tanggal.
4. Tindak lanjut dari tindakan minggu sebelumnya.

Butir keempat paling sering terlewat. Tanpa itu, tim belajar bahwa usul dicatat lalu dilupakan.

## 2.17 Contoh Terpandu: Ketika Angka Membaik tetapi Hasil Tidak

Sebulan kemudian OEE naik dari 68% ke 74%, tetapi penjualan dan uang kas tidak berubah. Apakah perbaikannya sia-sia?

Belum tentu. Ada beberapa kemungkinan yang perlu dipisahkan:

- Pesanan memang tidak bertambah, sehingga kapasitas tambahan hanya menjadi waktu kosong.
- Tambahan batang masuk gudang sebagai stok, belum terjual.
- Jam lembur berkurang, tetapi belum terlihat karena upah dibayar di akhir bulan.
- Definisi atau cara mencatat berubah, sehingga perbaikan hanya di kertas.

Periksa satu per satu. Bandingkan stok barang jadi awal dan akhir bulan, jam hadir dan lembur, serta batang terjual. Kalau stok menumpuk, jadwal produksi perlu disesuaikan dengan pesanan, bukan dengan kemampuan cetakan. Kalau kapasitas benar-benar kosong, kamu sekarang punya pilihan yang sebelumnya tidak ada: mencari pesanan baru, memperbanyak waktu dokumentasi resep, melatih karyawan agar menguasai dua stasiun, atau merawat alat.

Ini juga alasan untuk selalu membawa tiga angka bersama: batang baik yang dibutuhkan pesanan, batang baik yang dibuat, dan OEE. Yang pertama menjaga agar dua lainnya tidak dikejar demi angka itu sendiri.

## 2.18 Memeriksa Kualitas Data

Sebelum mengambil keputusan dari catatan henti, lakukan pemeriksaan singkat:

- Apakah jumlah menit ideal, menit cacat, menit lambat, dan menit henti sama dengan waktu terencana? Kalau ada faktor di atas 100%, ada yang salah.
- Apakah unit total cocok dengan jumlah putaran cetakan dikali jumlah lubang? Kalau 50 lubang dan 11 putaran, angkanya tidak bisa melebihi 550.
- Apakah jam henti ditulis saat terjadi atau diingat di sore hari? Catatan dari ingatan cenderung membulatkan ke 15 atau 30 menit dan melewatkan henti pendek.
- Apakah batang baik diperiksa dengan kriteria yang sama oleh orang yang berbeda? Foto contoh cacat yang ditempel di meja membantu.

Sekali dua minggu, amati sendiri selama satu jam dan bandingkan catatanmu dengan catatan tim. Tujuannya mengecek apakah formulirnya mudah diisi. Kalau selisihnya besar, sederhanakan lembarnya sebelum menyalahkan pengisinya.

## 2.19 Menggabungkan OEE dengan Biaya Batch

Bab 1 memberi biaya per batch, bab ini memberi penjelasan mengapa sebagian waktu tidak menghasilkan apa-apa. Keduanya bisa disatukan dalam satu lembar mingguan. Contoh dari data lima hari di 2.6 (angka ilustrasi):

| Kehilangan | Besaran | Perkiraan arti bagi usaha |
| --- | --- | --- |
| Henti 380 menit | Sekitar 633 batang pada kecepatan ideal | Penjualan yang tidak sempat dibuat, bila ada permintaan |
| Kecepatan di bawah ideal 169 menit | Sekitar 282 batang | Jam kerja dibayar tanpa hasil penuh |
| Cacat 130 batang | 78 menit cetakan | Bahan sebagian terbuang dan waktu hilang |

Cara mendapatkan angkanya:

```
Henti: 380 menit / 0,6 = 633 batang
Lambat: 1.600 menit jalan - (2.385 x 0,6) = 169 menit, atau 282 batang
Cacat: 2.385 - 2.255 = 130 batang, atau 130 x 0,6 = 78 menit
```

Jangan menjumlahkan ketiganya sebagai "kerugian uang" dengan margin penuh. Sebagian henti tidak bisa dihilangkan, misalnya pembersihan antarwarna, dan tidak semua batang tambahan akan terjual. Tulis dua angka: potensi penuh, dan target wajar, misalnya seperempat dari henti dalam satu kuartal. Seperempat dari 633 batang adalah sekitar 158 batang per minggu. Pada kontribusi Rp 2.400, nilainya sekitar Rp 380.000 per minggu, bila laku.

Angka target wajar ini nanti berguna sebagai pembanding saat menilai alat atau mesin. Kalau sebuah alat seharga jutaan rupiah menjanjikan hasil yang sebenarnya bisa dicapai dengan urutan warna dan checklist, alat itu belum waktunya dibeli.

## 2.20 Mengukur Usaha yang Musiman

Permintaan lilin di sebagian usaha naik tajam pada periode tertentu. Perhatikan apakah pabrikmu demikian, dari catatan pesanan dan bukan dari ingatan saja. Kalau ya, ukur OEE di bulan biasa dan di bulan ramai secara terpisah.

Di bulan ramai, henti karena menunggu bahan dan cacat karena tergesa-gesa bisa naik, sedangkan ganti warna mungkin turun karena pesanan besar. Di bulan sepi, angka rendah sering berasal dari jadwal yang sengaja longgar. Waktu yang tidak dijadwalkan karena tidak ada pesanan sebaiknya tidak dimasukkan ke waktu terencana, tetapi dilaporkan terpisah sebagai kapasitas tidak terjadwal. Kalau tidak dipisahkan, kamu akan menyimpulkan bahwa tim memburuk padahal pasar yang sedang tenang.

Aturan praktisnya: bandingkan minggu dengan jenis pekerjaan yang mirip, dan tulis di samping angka apa yang berbeda minggu itu, seperti pesanan besar satu warna, karyawan cuti, atau pemadaman listrik. Catatan pendek ini sering lebih menjelaskan daripada angkanya sendiri, dan setahun kemudian menjadi bahan rencana menghadapi musim ramai berikutnya.

## 2.21 Satu Halaman Definisi

Sebelum minggu pengukuran pertama, tulis satu halaman yang disepakati bersama. Isinya cukup enam butir:

1. Stasiun yang diukur dan alasan memilihnya.
2. Jam mulai dan selesai, serta istirahat yang tidak dihitung.
3. Waktu siklus ideal tiap ukuran lilin, beserta tanggal dan cara mengamatinya.
4. Daftar kode henti dan batas menit yang wajib dicatat.
5. Kriteria batang baik, dilengkapi contoh foto cacat.
6. Siapa mengisi, siapa memeriksa, dan kapan hasilnya dibahas.

Beri nomor versi, seperti pada resep. Kalau waktu siklus ideal diperbarui, misalnya setelah membeli set cetakan baru, catat tanggalnya dan mulai garis baru di grafik. Jangan menghitung ulang data lama dengan definisi baru tanpa memberi tanda.

Halaman ini juga melindungi karyawan dan membuat perbandingan antarminggu bisa dipercaya. Ketika ada yang bertanya mengapa suatu menit dihitung sebagai henti, jawabannya tertulis dan sama untuk semua orang, bukan bergantung pada suasana hati pemeriksa. Tempel di dekat lembar catatan, bukan disimpan di laptopmu. Orang yang mengisi lembar harus bisa melihatnya tanpa bertanya, termasuk karyawan baru pada hari pertamanya.

## 2.22 Studi Kasus: "Anak-anak Kerjanya Lambat"

> Fiktif, angka ilustrasi terpisah.

Menjelang pesanan besar, Pak Hasan mengeluh karyawan lambat dan ingin menambah satu orang. Dina meminta seminggu untuk mengukur dulu. Ringkasan per hari rata-rata:

| Item | Nilai |
| --- | --- |
| Waktu terencana | 420 menit |
| Henti ganti warna | 100 menit (empat kali) |
| Henti lain | 26 menit |
| Total unit | 450 |
| Unit baik | 428 |

```
Waktu jalan  = 420 - 126 = 294 menit
Availability = 294 / 420 = 70,0%
Performance  = (0,6 x 450) / 294 = 91,8%
Quality      = 428 / 450 = 95,1%
OEE          = (0,6 x 428) / 420 = 61,1%
```

Performance di atas 90% menunjukkan bahwa ketika cetakan berjalan, orang bekerja dekat kecepatan ideal. Kehilangan terbesar adalah ganti warna. Penyebabnya, urutan produksi mengikuti urutan pesanan masuk: putih, merah, putih, kuning.

Dina mengusulkan menggabungkan pesanan warna sama dalam satu hari dan mengurutkannya dari terang ke gelap. Target ganti warna turun menjadi dua kali atau sekitar 45 menit. Kalau tercapai dan faktor lain tetap, henti menjadi 71 menit dan availability 83,1%.

```
OEE baru = 0,831 x 0,918 x 0,951 = sekitar 72,6%
Unit baik = 428 x (349 / 294) = sekitar 508 per hari
```

Tambahan sekitar 80 batang per hari diperoleh tanpa menambah orang. Menambah satu orang di stasiun yang bukan bottleneck tidak akan menambah cetakan.

Risiko rencana ini: pelanggan yang butuh warna tertentu hari ini harus menunggu, dan stok warna bisa menumpuk. Dina menyepakati aturan: pesanan mendesak boleh memotong urutan dengan persetujuan Pak Hasan, dan dicatat.

### Pertanyaan diskusi

1. Data apa lagi yang kamu perlukan sebelum menolak usulan menambah orang sepenuhnya?
2. Bagaimana menyampaikan temuan ini tanpa membuat Pak Hasan merasa penilaiannya dibantah?

## Kesalahan Umum

- **Merata-ratakan persentase harian** tanpa memperhatikan bobot waktu.
- **Mengeluarkan ganti warna dari waktu terencana** agar angka tampak bagus.
- **Waktu siklus ideal terlalu longgar**, sehingga performance di atas 100%.
- **Mengukur OEE di semua stasiun** padahal yang menentukan keluaran hanya bottleneck.
- **Menganggap semua tambahan output akan terjual.**
- **Memakai satu waktu siklus** untuk produk berbeda ukuran.
- **Memakai angka untuk menghukum orang**, sehingga catatan berhenti jujur.
- **Mengejar kecepatan tanpa melihat mutu dan keselamatan.**

## Rangkuman

Bab ini berangkat dari satu pertanyaan praktis: sebelum menambah orang atau mesin, ke mana waktu dan bahan pabrik sebenarnya pergi, dan bagian mana yang benar-benar membatasi jumlah barang yang bisa dijual kepada pelanggan?

Produktivitas adalah keluaran baik dibagi masukan, berbeda dari jumlah produksi. Yield mengukur seberapa banyak bahan menjadi produk, dan yield bertingkat menunjukkan bahwa kehilangan kecil di tiap tahap menumpuk. Waktu henti dicatat dengan beberapa kategori sederhana. OEE mengalikan availability, performance, dan quality, dan tabel kehilangan waktunya sering lebih berguna daripada persentasenya. Perbaikan paling bernilai ada di bottleneck, tetapi hanya menambah laba bila ada permintaan. Ganti warna bisa dipersingkat dengan memindahkan pekerjaan ke luar waktu henti. Definisi harus konsisten, dan pengukuran harus diperkenalkan sebagai alat belajar bersama.

## Glosarium

- **Produktivitas**: keluaran dibagi masukan.
- **Efisiensi**: hasil nyata dibanding standar.
- **Utilisasi**: waktu terpakai dibanding waktu tersedia.
- **Yield**: bagian masukan yang menjadi hasil baik.
- **First pass yield**: bagian yang lolos tanpa dikerjakan ulang.
- **Rolled throughput yield**: hasil kali yield semua tahap.
- **Waktu henti** (downtime): waktu proses berhenti padahal dijadwalkan jalan.
- **Waktu siklus ideal**: waktu tercepat yang wajar per unit.
- **OEE**: availability x performance x quality.
- **Bottleneck**: sumber daya yang membatasi keluaran sistem.
- **SMED**: metode mempersingkat pergantian produk.
- **TPM**: pendekatan perawatan peralatan yang melibatkan seluruh tim.

## Soal Latihan

Semua angka ilustrasi terpisah.

### Bagian A: Konsep

**A1.** Mengapa produksi yang naik belum tentu berarti produktivitas naik?

**A2.** Mengapa ganti warna yang direncanakan tetap dihitung sebagai kehilangan?

**A3.** Sebutkan dua cara OEE bisa menyesatkan.

**A4.** Kapan satu menit yang diselamatkan di bottleneck tidak bernilai tambahan penjualan?

### Bagian B: Hitungan

**B1.** Waktu terencana 450 menit, henti 90 menit, waktu siklus ideal 0,5 menit per unit, total unit 612, unit baik 581. Hitung availability, performance, quality, dan OEE.

**B2.** Pada kondisi B1 bekerja tiga orang masing-masing 8 jam. Hitung produktivitas tenaga kerja.

**B3.** Yield tiga tahap 95%, 97%, dan 98%. Hitung yield gabungan dan perkiraan unit baik dari 1.000 unit masuk.

**B4.** Kapasitas per jam: leleh 90, tuang 80, rapikan 70, kemas 110. Mana bottleneck? Kalau rapikan dinaikkan menjadi 100, berapa keluaran maksimum per jam dan di mana bottleneck baru?

**B5.** Pada data B1, henti dikurangi 30 menit per hari, performance dan quality tetap, permintaan cukup, margin kontribusi Rp 2.000 per unit, 25 hari per bulan. Hitung tambahan unit baik per hari dan tambahan kontribusi per bulan.

### Bagian C: Kasus

**C1.** Setelah diberi target unit per hari, total unit naik dari 500 menjadi 560, tetapi unit baik tetap 470. Waktu terencana 420 menit, henti 60 menit, waktu siklus ideal 0,6. Hitung performance, quality, dan OEE sebelum dan sesudah. Apa yang terjadi dan apa saranmu?

**C2.** Seorang penjual menawarkan mesin kemas yang dua kali lebih cepat. Data menunjukkan kapasitas kemas 120 per jam dan cetakan 100 per jam. Apa jawabanmu, dan data apa yang akan mengubah jawaban itu?

## Tugas Lapangan: Seminggu Mengukur Bottleneck

1. Hitung kapasitas kasar tiap stasiun dan tentukan dugaan bottleneck.
2. Sepakati kategori henti bersama tim dan ayahmu.
3. Catat lima hari produksi: henti, total unit, unit baik.
4. Hitung OEE harian dan mingguan serta tabel kehilangan waktu.
5. Pilih satu kehilangan, coba satu perubahan selama seminggu, lalu ukur ulang.
6. Tulis satu halaman: apa yang berubah, apa yang tidak, dan apa yang ternyata salah dari dugaan awalmu.

Kirim hasilnya kepada Claude sebagai dosen untuk dinilai dan didiskusikan, termasuk lembar asli yang diisi tim. Angka boleh disamarkan kalau dianggap sensitif.

## Bacaan Lanjutan

- Seiichi Nakajima, *Introduction to TPM*. Sumber klasik tentang OEE dan enam kehilangan.
- Shigeo Shingo, *A Revolution in Manufacturing: The SMED System*.
- Eliyahu M. Goldratt dan Jeff Cox, *The Goal*. Novel bisnis tentang bottleneck.

Di bab berikutnya kamu akan memakai data ini untuk memutuskan apa yang layak diotomatisasi: sederhanakan dulu, standarkan, baru otomatiskan.
