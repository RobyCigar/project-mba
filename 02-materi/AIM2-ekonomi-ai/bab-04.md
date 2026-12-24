# Bab 4. Model Pendapatan

> AIM2 Ekonomi dan Model Bisnis AI. Bab ini memakai biaya per unit dari bab 3. Semua harga, biaya, peluang, dan volume adalah **angka ilustrasi (ilustrasi terpisah)**. Pelita Jaya, Studio Kanvas, dan klien yang disebut adalah fiktif.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan empat model pendapatan: jasa proyek, SaaS, berbasis pemakaian, dan berbasis hasil.
2. Menjelaskan siapa memikul risiko apa pada setiap model, termasuk risiko biaya, pemakaian, dan hasil.
3. Menghitung margin proyek, pendapatan berulang, churn, umur pelanggan, dan nilai seumur hidup pelanggan secara sederhana.
4. Merancang harga berbasis pemakaian dan hibrida yang melindungi margin.
5. Menyusun definisi hasil yang bisa diukur sebelum menawarkan harga berbasis hasil.
6. Memilih model yang cocok untuk kemampuan kas, kemampuan tim, dan jenis klien tertentu.

Kalau di akhir bab kamu bisa menjawab "kita menagih apa, kapan uangnya masuk, dan siapa yang rugi kalau asumsinya meleset", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Perkirakan satu sampai dua minggu. Baca 4.1 dulu sampai tabel risikonya terasa jelas, karena itu kerangka untuk semua bagian lain. Lalu kerjakan contoh Studio Kanvas di spreadsheet. Setelah selesai, pilih satu layanan yang pernah kamu jual atau beli, dan tulis ulang penagihannya dengan tiga model lain. Latihan itu membuat perbedaannya terasa nyata. Cara mengemas layanan, menulis kontrak, dan mendorong adopsi klien dibahas di bab 10. Keunggulan yang membuat pelanggan bertahan dibahas di bab 5.

## 4.1 Harga, Model Pendapatan, dan Risiko

**Harga** adalah angka. **Model pendapatan** (revenue model) adalah aturannya: apa yang ditagih, kapan ditagih, dan kondisi apa yang membuat tagihan naik atau turun. Dua perusahaan bisa menerima uang yang sama dalam setahun dengan model yang sangat berbeda, dan akibatnya pada kas, risiko, dan perilaku tim juga berbeda.

Empat model utama di bab ini:

- **Jasa proyek**: klien membayar untuk pekerjaan yang dibuat khusus, dengan harga tetap atau berdasarkan waktu.
- **SaaS** (software as a service): klien membayar langganan berkala untuk memakai software yang sama dengan klien lain.
- **Berbasis pemakaian** (usage-based): klien membayar sesuai jumlah yang dipakai.
- **Berbasis hasil** (outcome-based): klien membayar kalau hasil tertentu tercapai.

Cara paling berguna membandingkannya adalah bertanya siapa yang menanggung risiko.

| Risiko | Proyek harga tetap | Proyek waktu dan bahan | SaaS tetap | Pemakaian | Hasil |
|---|---|---|---|---|---|
| Pekerjaan lebih lama dari perkiraan | Penjual | Pembeli | Penjual | Penjual | Penjual |
| Pemakaian melonjak | Tergantung kontrak | Pembeli | Penjual | Pembeli | Tergantung kontrak |
| Klien tidak memakai | Pembeli | Pembeli | Pembeli dulu, lalu penjual saat berhenti | Penjual | Penjual |
| Hasil tidak tercapai | Pembeli | Pembeli | Pembeli dulu, lalu penjual saat berhenti | Pembeli sebagian | Penjual |

Kaidah kasarnya: semakin banyak risiko yang kamu ambil alih dari pembeli, semakin besar harga yang pantas kamu minta, dan semakin kuat kemampuan mengendalikan risiko itu yang harus kamu punya. Mengambil risiko yang tidak bisa kamu kendalikan bukan keberanian, hanya taruhan.

### Dari sisi pembeli

Pembeli menilai model dari sudut lain: apakah tagihannya bisa diperkirakan, apakah mudah berhenti, dan apakah ia membayar sebelum melihat manfaat. Kalau Pelita Jaya (fiktif) membeli software, Pak Hasan mungkin lebih nyaman dengan biaya bulanan tetap daripada tagihan yang berubah-ubah. Model terbaik di spreadsheet penjual bisa kalah karena pembeli tidak percaya atau tidak mengerti.

## 4.2 Jasa Proyek

Jasa proyek adalah titik mulai banyak software company, termasuk Studio Kanvas. Alasannya kuat: uang muka bisa diminta di awal, kebutuhan klien jelas, dan tidak perlu menebak pasar. Kelemahannya juga jelas: pendapatan terikat pada jam orang. Kalau tim berhenti bekerja, pendapatan berhenti. Menambah pendapatan berarti menambah jam atau menaikkan tarif.

### Harga tetap

Klien membayar satu angka untuk lingkup yang disepakati. **Lingkup** (scope) adalah daftar apa yang termasuk dan tidak termasuk.

```
Margin proyek % = (Harga - Biaya langsung proyek) / Harga x 100%
```

Studio Kanvas menawarkan sistem pencatatan pesanan untuk sebuah klien. Perkiraan 160 jam, biaya internal Rp 100.000 per jam, sehingga biaya Rp 16.000.000. Harga Rp 24.000.000.

| Skenario | Jam | Biaya (Rp) | Margin (Rp) | Margin (%) |
|---|---|---|---|---|
| Sesuai rencana | 160 | 16.000.000 | 8.000.000 | 33,3% |
| Molor 25% | 200 | 20.000.000 | 4.000.000 | 16,7% |
| Molor 50% | 240 | 24.000.000 | 0 | 0% |

Molor 25 persen memotong margin separuh. Karena itu, proyek harga tetap membutuhkan lingkup tertulis, batas revisi, dan cara menangani permintaan tambahan (sering disebut **change request**, yaitu perubahan lingkup yang dinilai dan ditagih terpisah).

Proyek yang memuat AI punya sumber kemoloran tambahan: mutu keluaran sulit dijanjikan sebelum dicoba dengan data klien. Cara yang lebih aman adalah membagi dua: tahap uji kecil berbayar dengan hasil yang jelas, lalu tahap pembangunan yang harganya ditetapkan setelah uji.

### Waktu dan bahan

Pada model **time and material**, klien membayar jam yang dipakai ditambah biaya bahan atau layanan. Dengan tarif Rp 150.000 per jam, 160 jam menghasilkan Rp 24.000.000, dan 200 jam menghasilkan Rp 30.000.000. Risiko kemoloran pindah ke klien, sehingga klien biasanya meminta batas atas, laporan jam, dan hak menghentikan. Model ini cocok untuk pekerjaan yang lingkupnya belum jelas.

### Pemeliharaan dan retainer

Banyak penyedia jasa menambahkan **retainer**: biaya bulanan untuk jatah jam atau jaminan dukungan. Ini memberi pendapatan berulang tanpa harus membuat produk. Pastikan jatahnya tertulis. Retainer "apa saja boleh" akan menjadi proyek tanpa batas dengan harga tetap.

### Komponen AI dalam proyek

Kalau sistem yang kamu bangun memanggil model AI, tentukan siapa yang membayar tagihan model setelah serah terima. Pilihannya: akun penyedia atas nama klien, atau tagihan lewat studio dengan margin dan batas. Kalau tidak ditentukan, studio bisa menanggung biaya pemakaian klien selamanya.

### Termin pembayaran menentukan kas

Harga sama bisa terasa sangat berbeda tergantung kapan dibayar. Ambil proyek Rp 24.000.000 dengan termin 40 persen di awal, 30 persen di tengah, dan 30 persen saat selesai. Biaya Rp 16.000.000 keluar selama tiga bulan.

| Bulan | Kas masuk (Rp) | Kas keluar (Rp) | Saldo kumulatif (Rp) |
|---|---|---|---|
| 1 | 9.600.000 | 6.400.000 | 3.200.000 |
| 2 | 7.200.000 | 6.400.000 | 4.000.000 |
| 3 | 7.200.000 | 3.200.000 | 8.000.000 |

Kalau pelunasan terlambat dua bulan, saldo di akhir bulan ketiga tinggal Rp 800.000, padahal labanya tetap Rp 8.000.000 di atas kertas. Ini pelajaran C01 yang sama: laba bukan kas. Karena itu, kaitkan termin dengan hasil yang bisa diperiksa (misalnya desain disetujui, uji coba jalan), tulis tanggal jatuh tempo, dan tentukan apa yang terjadi kalau klien lambat memberi persetujuan.

### Kapasitas jam membatasi pendapatan proyek

Pendapatan jasa dibatasi jam yang bisa ditagih. Studio Kanvas berisi tiga orang dengan sekitar 480 jam kerja sebulan. Tidak semua jam bisa ditagih, karena ada penjualan, administrasi, rapat, dan belajar. **Utilisasi** (utilization) adalah porsi jam yang dipakai untuk pekerjaan berbayar.

| Utilisasi | Jam ditagih | Pendapatan pada Rp 150.000 per jam (Rp) |
|---|---|---|
| 50% | 240 | 36.000.000 |
| 65% | 312 | 46.800.000 |
| 80% | 384 | 57.600.000 |

Angka tertinggi terlihat menarik, tetapi utilisasi 80 persen menyisakan 96 jam untuk semua hal lain, termasuk mencari proyek berikutnya. Akibat yang sering terjadi adalah pola naik turun: tim sibuk mengerjakan, berhenti menjual, lalu kosong. Kalau studio juga ingin membangun produk, jam untuk itu harus dijadwalkan dan dianggap biaya. Cara lain menaikkan pendapatan tanpa menambah jam adalah menaikkan tarif, yang lebih mudah kalau studio dikenal kuat di satu jenis klien.

## 4.3 SaaS: Langganan Software

Pada **SaaS**, satu produk dipakai banyak pelanggan yang membayar berkala. Biaya membangun dibayar di depan oleh penjual, lalu dikembalikan sedikit demi sedikit lewat langganan. Daya tariknya: pendapatan berulang yang lebih bisa diperkirakan, dan pelanggan tambahan tidak butuh pembangunan ulang. Harganya: butuh modal dan kesabaran, pelanggan bisa berhenti kapan saja, dan pada produk AI, biaya per pemakaian tetap ada seperti di bab 3.

### Istilah dasar

- **MRR** (monthly recurring revenue): pendapatan berulang per bulan.
- **ARR** (annual recurring revenue): MRR dikali 12. Ini angka laju, bukan pendapatan yang sudah diterima.
- **Churn**: porsi pelanggan yang berhenti dalam satu periode.
- **CAC** (customer acquisition cost): biaya rata-rata memperoleh satu pelanggan baru, termasuk waktu penjualan dan onboarding.
- **LTV** (lifetime value): perkiraan total margin kontribusi dari satu pelanggan selama ia berlangganan.

Perkiraan paling sederhana:

```
Umur pelanggan rata-rata (bulan) = 1 / churn bulanan
LTV                              = margin kontribusi per bulan x umur rata-rata
Masa balik CAC (bulan)           = CAC / margin kontribusi per bulan
```

Rumus ini mengandaikan churn dan margin stabil serta mengabaikan nilai waktu uang (lihat C03). Untuk produk baru dengan data beberapa bulan, perlakukan hasilnya sebagai dugaan kasar.

### Balas Cepat sebagai SaaS

Dari bab 3: harga Rp 750.000 per toko per bulan, margin kontribusi Rp 369.840 pada 400 percakapan. Raka memperkirakan CAC Rp 2.000.000.

| Churn bulanan | Umur rata-rata | LTV (Rp) | LTV dibagi CAC | Masa balik CAC |
|---|---|---|---|---|
| 5% | 20 bulan | 7.396.800 | 3,7 | 5,4 bulan |
| 10% | 10 bulan | 3.698.400 | 1,8 | 5,4 bulan |

Churn naik dua kali lipat, LTV turun separuh. Masa balik tidak berubah, tetapi pada churn 10 persen pelanggan rata-rata hanya bertahan 10 bulan, jadi sisa waktu untuk menghasilkan setelah CAC kembali jauh lebih pendek.

Orang sering menyebut rasio LTV terhadap CAC sekitar 3 sebagai patokan sehat. Anggap itu kebiasaan industri, bukan hukum alam. Yang lebih penting untuk tim kecil adalah masa balik, karena kas yang dikeluarkan untuk CAC harus kembali sebelum kas habis.

### Pertumbuhan yang dibatasi churn

Misalkan mulai dengan 10 toko, bertambah 4 toko baru per bulan, dan churn 5 persen.

```
Pelanggan akhir bulan = pelanggan awal x (1 - churn) + pelanggan baru
```

| Bulan | Pelanggan (dibulatkan 1 desimal) | MRR (Rp, perkiraan) |
|---|---|---|
| 1 | 13,5 | 10.125.000 |
| 2 | 16,8 | 12.618.750 |
| 3 | 20,0 | 14.987.813 |
| 4 | 23,0 | 17.238.422 |
| 5 | 25,8 | 19.376.501 |
| 6 | 28,5 | 21.407.676 |

Tambahan bersih per bulan mengecil karena semakin banyak pelanggan, semakin banyak yang berhenti. Kalau pelanggan baru tetap 4 dan churn tetap 5 persen, jumlahnya akan mendekati 4 / 0,05 = 80 toko dan berhenti tumbuh. Menurunkan churn sering lebih murah daripada menambah penjualan.

### Langganan tahunan

Kalau pelanggan membayar setahun di muka, misalnya Rp 7.500.000 (diskon setara dua bulan), kas masuk sekarang. Namun dalam basis akrual, uang itu belum pendapatan. Ia dicatat sebagai liabilitas pendapatan diterima di muka, lalu diakui Rp 625.000 per bulan saat layanan diberikan, seperti uang muka pesanan di C01. Jangan membelanjakan uang tahunan seolah-olah semuanya laba: biaya melayani masih akan datang selama 11 bulan. Perlakuan akuntansi dan pajak yang berlaku untuk usahamu perlu dicek menurut aturan terbaru.

### Membaca churn sebagai kelompok

Persentase churn bulanan terdengar kecil. Lihat sekelompok 100 pelanggan yang bergabung pada bulan yang sama, yang sering disebut **kohort** (cohort). Dengan churn 5 persen per bulan, setelah 12 bulan tersisa sekitar 54. Dengan churn 10 persen, tersisa sekitar 28. Lima persen per bulan bukan berarti enam puluh persen per tahun, karena basisnya terus mengecil, tetapi kehilangan hampir separuh pelanggan dalam setahun tetap masalah besar.

Lihat juga kapan orang berhenti. Kalau banyak yang pergi di bulan pertama atau kedua, masalahnya biasanya di onboarding atau janji penjualan yang tidak cocok dengan kenyataan. Kalau mereka pergi setelah setahun, mungkin kebutuhannya sudah berubah atau ada alternatif. Tanyakan langsung alasan setiap pelanggan yang berhenti. Dengan jumlah pelanggan puluhan, satu percakapan lebih berguna daripada grafik.

### Paket bertingkat

SaaS sering menawarkan beberapa paket. Studio Kanvas membuat rancangan berikut.

| Paket | Harga per bulan (Rp) | Kuota percakapan | Margin jika kuota habis | Margin jika terpakai 60% |
|---|---|---|---|---|
| Dasar | 400.000 | 200 | 37,5% | 50,5% |
| Tumbuh | 750.000 | 600 | 32,0% | 52,8% |
| Ramai | 1.500.000 | 1.500 | 27,0% | 53,0% |

Dua kolom margin itu penting. Kolom pertama adalah kasus terburuk yang masih sah menurut kontrak, dan studio harus sanggup menanggungnya. Kolom kedua hanya berlaku kalau dugaan pemakaian 60 persen benar. Perhatikan bahwa paket terbesar punya margin terburuk saat habis, karena diskon per percakapan paling dalam. Kalau pelanggan besar ternyata memakai seluruh kuotanya, itulah paket yang perlu ditinjau lebih dulu.

Batasi jumlah paket. Dua atau tiga cukup. Terlalu banyak pilihan membuat pembeli menunda, dan membuat tim kecil kerepotan menagih serta melayani.

### Uji coba gratis

Uji coba gratis pada software biasa murah. Pada produk AI tidak, karena setiap pemakaian berbiaya. Seratus percakapan gratis dengan biaya variabel Rp 650,4 berarti Rp 65.040 per calon pelanggan, ditambah waktu menyiapkan katalog yang biasanya jauh lebih mahal. Beri batas jumlah dan waktu, atau tawarkan uji coba berbayar kecil. Uji berbayar juga memberi tanda bahwa calon pelanggan serius.

### Mencatat dan memantau pendapatan berulang

MRR berubah karena empat hal: pelanggan baru, kenaikan paket pelanggan lama (**ekspansi**), penurunan paket, dan pelanggan berhenti. Catat keempatnya terpisah setiap bulan. MRR yang naik bisa menutupi kebocoran besar kalau kamu hanya melihat totalnya.

Contoh (ilustrasi terpisah): MRR awal Rp 15.000.000. Pelanggan baru menambah Rp 3.000.000, ekspansi Rp 500.000, penurunan paket mengurangi Rp 250.000, dan pelanggan berhenti mengurangi Rp 1.500.000. MRR akhir Rp 16.750.000. Kalau penjualan baru berhenti sebulan saja, MRR turun menjadi Rp 13.750.000. Angka terakhir itu memberi gambaran seberapa bergantung bisnis pada penjualan yang terus-menerus.

## 4.4 Berbasis Pemakaian

Pada model ini tagihan mengikuti konsumsi: per percakapan, per dokumen, per jam audio, per panggilan API, atau lewat **kredit** (saldo prabayar yang berkurang saat dipakai). Model ini terasa alami untuk AI karena biaya penjual juga mengikuti pemakaian. Margin per unit terlindungi, pelanggan kecil bisa mulai dengan murah, dan pelanggan yang tumbuh otomatis membayar lebih.

Kelemahannya:

- Pendapatan naik turun, sulit diproyeksikan.
- Pembeli takut **bill shock**, yaitu tagihan yang mengejutkan.
- Pelanggan bisa menahan pemakaian untuk menghemat, sehingga manfaat tidak terasa dan akhirnya berhenti.
- Perlu sistem pencatatan pemakaian yang akurat dan bisa diperiksa pelanggan.

### Memilih satuan tagih

Satuan yang baik mudah dipahami pelanggan, sejalan dengan nilai yang ia rasakan, dan cukup sejalan dengan biayamu. Token sejalan dengan biaya, tetapi pemilik toko tidak tahu apa artinya "satu juta token". Percakapan atau dokumen lebih bisa dimengerti, dengan catatan kamu menanggung selisih kalau ada percakapan yang sangat panjang. Tulis batasnya.

### Balas Cepat berbasis pemakaian

Harga Rp 2.000 per percakapan. Biaya variabel Rp 650,4 dan biaya per pelanggan Rp 120.000 (dari bab 3).

| Percakapan per bulan | Pendapatan (Rp) | Biaya (Rp) | Margin kotor |
|---|---|---|---|
| 100 | 200.000 | 185.040 | 7,5% |
| 400 | 800.000 | 380.160 | 52,5% |
| 1.000 | 2.000.000 | 770.400 | 61,5% |

Pelanggan besar menguntungkan, pelanggan kecil hampir tidak menutup biaya melayaninya. Biaya per pelanggan yang tetap itulah penyebabnya.

### Hibrida: langganan dasar plus kelebihan

Harga Rp 400.000 per bulan termasuk 200 percakapan, lalu Rp 1.500 per percakapan tambahan.

| Percakapan per bulan | Pendapatan (Rp) | Biaya (Rp) | Margin kotor |
|---|---|---|---|
| 100 | 400.000 | 185.040 | 53,7% |
| 400 | 700.000 | 380.160 | 45,7% |
| 1.000 | 1.600.000 | 770.400 | 51,9% |

Margin lebih rata di seluruh ukuran pelanggan. Pendapatan dasar menutup biaya per pelanggan, dan tarif kelebihan di atas biaya variabel melindungi dari pengguna berat. Harganya: lebih rumit dijelaskan. Untuk mengurangi kejutan, berikan notifikasi saat pemakaian mendekati kuota dan pilihan batas atas tagihan.

### Kredit prabayar

Variasi yang umum: pelanggan membeli saldo di muka, lalu saldo berkurang saat dipakai. Toko membayar Rp 1.000.000 untuk 500 percakapan dan bulan itu memakai 300. Pendapatan yang diakui Rp 600.000, sedangkan Rp 400.000 masih liabilitas karena layanannya belum diberikan. Penjual mendapat kas lebih awal, pembeli mendapat batas pengeluaran yang jelas. Aturan yang harus ditulis sejak awal: apakah saldo hangus, kapan, dan apakah bisa dikembalikan. Ketentuan perlindungan konsumen dan pajak atas saldo seperti ini perlu dicek menurut aturan terbaru.

## 4.5 Berbasis Hasil

Pada model ini klien membayar ketika sesuatu yang ia pedulikan terjadi: pesanan tertutup, keluhan selesai tanpa eskalasi, tagihan tertagih, atau pasien hadir. Tawarannya menarik bagi pembeli karena risikonya pindah ke penjual. Bagi penjual, potensi pendapatannya bisa lebih tinggi kalau produknya benar-benar bekerja.

Syaratnya berat. Sebelum menawarkan, jawab lima pertanyaan ini:

1. **Apa hasilnya, persis?** "Pesanan tertutup" berarti dibayar, atau baru dikonfirmasi? Bagaimana dengan pesanan yang dibatalkan?
2. **Berapa baseline-nya?** **Baseline** adalah hasil yang terjadi tanpa produkmu. Tanpa baseline, kamu tidak tahu apa yang kamu tambahkan.
3. **Bagaimana atribusinya?** **Atribusi** adalah menentukan hasil mana yang disebabkan oleh produkmu, bukan oleh promo, musim, atau kerja staf klien.
4. **Siapa mencatat dan bisakah kedua pihak memeriksa?** Kalau hanya klien yang memegang data, kamu bergantung pada kejujuran dan kerapian catatannya.
5. **Faktor apa di luar kendalimu?** Stok habis, harga tidak bersaing, atau staf terlambat membalas akan menurunkan hasil walau produkmu baik.

### Contoh: biaya per pesanan tambahan

Balas Cepat ditawarkan dengan tarif Rp 15.000 per pesanan tambahan. Sebuah toko punya 400 percakapan per bulan. Tanpa asisten, 10 persen berakhir dengan pesanan (baseline 40 pesanan). Studio memperkirakan tiga skenario:

| Skenario | Peluang | Pesanan tambahan | Pendapatan (Rp) |
|---|---|---|---|
| Rendah | 0,3 | 20 | 300.000 |
| Sedang | 0,5 | 48 | 720.000 |
| Tinggi | 0,2 | 72 | 1.080.000 |

```
Pesanan tambahan harapan = 0,3 x 20 + 0,5 x 48 + 0,2 x 72 = 44,4
Pendapatan harapan       = 44,4 x Rp 15.000 = Rp 666.000
```

Biaya pokok pada 400 percakapan Rp 380.160. Secara rata-rata untung Rp 285.840, lebih kecil daripada langganan tetap (Rp 369.840), dan pada skenario rendah studio rugi Rp 80.160. Jadi dengan angka ini, studio mengambil risiko lebih besar untuk imbalan harapan lebih kecil. Agar layak, tarif per pesanan harus naik, atau ada biaya dasar yang menutup biaya pokok, atau studio punya bukti bahwa skenario tinggi lebih mungkin.

Bentuk yang lebih aman adalah **hibrida**: biaya dasar yang menutup biaya pokok, ditambah bonus per hasil. Kedua pihak punya kepentingan pada hasil, tanpa membuat studio menanggung semuanya.

### Perilaku yang ikut terbentuk

Ukuran yang dibayar akan dikejar. Kalau yang dibayar adalah "keluhan ditutup", sistem bisa terdorong menutup keluhan yang belum selesai. Kalau yang dibayar "pesanan tertutup", balasan bisa terlalu agresif atau menjanjikan hal yang tidak benar. Tambahkan ukuran pengaman, misalnya tingkat pembatalan dan keluhan berulang. Cara mengukur mutu dibahas di bab 8.

### Menyusun klausul pengukuran

Sebelum harga berbasis hasil dijalankan, sepakati hal pengukurannya secara tertulis. Untuk toko tadi, isinya kira-kira begini: hasil adalah pesanan yang sudah dibayar dan tidak dibatalkan dalam 7 hari; baseline adalah rata-rata konversi beberapa bulan sebelum asisten dipakai, dihitung dengan cara yang sama; bulan dengan promo besar dicatat terpisah; studio boleh melihat data pesanan yang relevan; selisih pendapat diselesaikan dengan memeriksa sampel bersama; dan ada batas bawah serta batas atas tagihan bulanan. Batas atas melindungi pembeli dari tagihan yang meledak, batas bawah melindungi penjual dari bulan sepi.

Ada satu cara mengukur yang lebih kuat daripada membandingkan sebelum dan sesudah: untuk sementara, sebagian percakapan dibalas dengan cara lama dan sebagian dengan asisten, dipilih secara acak, lalu hasilnya dibandingkan pada periode yang sama. Cara ini memisahkan pengaruh produk dari musim dan promo. Dasar statistiknya ada di C05. Pada toko kecil, jumlah datanya bisa terlalu sedikit untuk memberi kesimpulan, sehingga kamu perlu jujur soal ketidakpastiannya.

Atribusi yang rumit juga punya biaya. Mengumpulkan data, mencocokkan, dan berdebat soal angka memakan jam. Kalau biaya mengukur mendekati nilai bonusnya, pakai model yang lebih sederhana.

## 4.6 Kas dan Waktu: Membandingkan Model

Dua model bisa punya total pendapatan mirip tetapi pola kas berbeda. Untuk tim kecil, pola kas sering lebih menentukan daripada total.

| Model | Kapan kas masuk | Keterprediksian | Modal yang dibutuhkan |
|---|---|---|---|
| Proyek | Uang muka, termin, pelunasan | Rendah antar proyek | Kecil |
| SaaS bulanan | Sedikit demi sedikit | Tinggi kalau churn rendah | Besar di awal |
| SaaS tahunan | Di muka per tahun | Tinggi | Lebih ringan daripada bulanan |
| Pemakaian | Setelah dipakai, atau kredit di muka | Sedang sampai rendah | Besar di awal |
| Hasil | Setelah hasil terbukti | Rendah di awal | Besar, plus waktu pembuktian |

Perhatikan juga kapan biayamu keluar. Tagihan model dan gaji dibayar sekarang, sedangkan pembayaran berbasis hasil bisa datang berbulan-bulan kemudian setelah data dicocokkan.

### Proyeksi langganan dari nol

Contoh sebelumnya memulai dengan 10 toko. Kenyataannya produk baru mulai dari nol. Pakai asumsi Balas Cepat: tiap bulan 3 toko baru, churn 5 persen, margin kontribusi Rp 369.840 per toko, CAC Rp 2.000.000 per toko baru, biaya tetap Rp 5.000.000 per bulan, dan biaya membangun Rp 30.000.000 di awal. Jumlah toko ditulis sebagai rata-rata sehingga boleh desimal.

| Bulan | Toko | Margin kontribusi (Rp) | Arus bulan itu (Rp) | Kumulatif (Rp) |
|---|---|---|---|---|
| 1 | 3,0 | 1.109.520 | -9.890.480 | -39.890.480 |
| 6 | 15,9 | 5.878.417 | -5.121.583 | -74.547.521 |
| 12 | 27,6 | 10.199.594 | -800.406 | -89.507.477 |
| 18 | 36,2 | 13.376.055 | 2.376.055 | -82.717.852 |
| 24 | 42,5 | 15.711.047 | 4.711.047 | -59.940.288 |

Arus bulanan baru positif sekitar awal tahun kedua. Sebelum itu, kas terpakai mendekati Rp 90 juta, tiga kali biaya membangun. Dengan asumsi yang sama terus berlaku, saldo kumulatif baru kembali positif pada bulan ke-34. Padahal unit ekonominya tampak sehat: LTV 3,7 kali CAC. Rasio yang bagus per pelanggan tidak menjamin kas cukup untuk sampai ke sana.

Pertanyaan yang muncul untuk Raka: berapa kas yang tersedia, dan proyek mana yang membiayai masa ini? Pilihan untuk memperpendek lembah: biaya pemasangan yang menutup CAC, pembayaran tahunan di muka, uji pasar dengan produk yang lebih kecil sebelum membangun penuh, atau menaikkan margin per toko. Perhatikan juga bahwa 3 toko baru per bulan adalah asumsi yang belum dibuktikan. Kalau hanya dapat 1, ceritanya jauh lebih buruk, dan kamu perlu menentukan sejak awal pada angka berapa usaha ini dihentikan.

## 4.7 Menetapkan Angka Harganya

Model sudah dipilih, berapa harganya? Pakai tiga batas.

- **Lantai**: biaya per unit ditambah porsi biaya tetap dan margin yang kamu butuhkan. Di bawah ini kamu merugi.
- **Plafon**: nilai yang didapat pembeli, misalnya jam yang dihemat atau tambahan margin penjualan. Di atas ini pembeli tidak punya alasan membeli.
- **Pembanding**: biaya alternatif pembeli, termasuk mengerjakan manual, memakai alat umum, atau tidak melakukan apa-apa.

Untuk Balas Cepat, lantai pada 400 percakapan sekitar Rp 380.160 ditambah porsi biaya tetap. Dengan 30 pelanggan, porsi biaya tetap Rp 5.000.000 / 30 = sekitar Rp 166.667, sehingga lantai sekitar Rp 546.827 sebelum laba dan biaya memperoleh pelanggan. Untuk plafon, misalkan asisten menghemat 25 jam staf toko per bulan dengan biaya Rp 25.000 per jam, atau Rp 625.000. Harga Rp 750.000 berada di atas penghematan waktu itu. Artinya studio harus menunjukkan manfaat lain, seperti balasan lebih cepat yang menambah pesanan, atau menurunkan harga. Menemukan ini sekarang jauh lebih murah daripada menemukannya setelah produk selesai.

Nilai bagi pembeli harus diukur dari sisinya. Jam yang dihemat hanya bernilai kalau ia bisa memakainya atau mengurangi pengeluaran.

## 4.8 Memilih Model

Gunakan pertanyaan berikut.

| Pertanyaan | Kalau jawabannya ya | Cenderung ke |
|---|---|---|
| Apakah tiap klien butuh hal yang sangat berbeda? | Ya | Proyek |
| Apakah banyak klien punya masalah yang sama? | Ya | SaaS |
| Apakah pemakaian antar klien sangat beragam? | Ya | Pemakaian atau hibrida |
| Apakah hasil bisa diukur dan sebagian besar kamu kendalikan? | Ya | Hasil atau bonus hasil |
| Apakah kas tipis dan tidak tahan rugi berbulan-bulan? | Ya | Proyek atau uang muka |
| Apakah pembeli butuh anggaran tetap? | Ya | Langganan dengan batas |

### Dari jasa ke produk

Banyak studio bergeser bertahap: proyek pertama dibayar penuh oleh satu klien, bagian yang berulang dirapikan, lalu dijual ke klien kedua dan ketiga dengan biaya pemasangan plus langganan. Dua hal perlu dijaga. Pertama, hak atas kode dan data: periksa kontrak sebelum memakai ulang hasil proyek, dan cek aturan terbaru tentang hak cipta (bab 9). Kedua, jangan biarkan setiap klien meminta versi khusus, karena itu mengembalikan kamu ke jasa proyek dengan harga langganan. Cara mengatur transisinya dibahas di AIM4.

### Kombinasi yang wajar

Model tidak harus tunggal. Susunan yang lazim untuk tim kecil: biaya pemasangan sekali (menutup onboarding), langganan bulanan (menutup biaya pokok dan biaya tetap), dan tarif kelebihan (melindungi dari pengguna berat). Mulai sesederhana mungkin. Setiap komponen tambahan harus punya alasan yang bisa kamu jelaskan dalam satu kalimat kepada pembeli.

## Dari Kursi Pembeli: Pelita Jaya

Sebagai calon penerus pabrik lilin, kamu lebih sering menjadi pembeli software daripada penjual. Model pendapatan penjual menentukan apa yang kamu tanggung.

Misalkan Pelita Jaya (fiktif) ditawari sistem pencatatan pesanan dengan fitur AI. Jangan hanya membandingkan harga bulanan. Hitung **total biaya kepemilikan** (total cost of ownership), yaitu semua yang keluar selama masa pakai: biaya pemasangan, langganan atau pemeliharaan, biaya pemakaian, waktu tim untuk memasukkan data dan belajar, serta biaya pindah kalau berhenti.

| Pertanyaan ke penjual | Mengapa penting |
|---|---|
| Apa saja yang ditagih, dan kapan bisa naik? | Menghindari tagihan yang mengejutkan |
| Apakah ada batas pemakaian dan batas tagihan? | Menjaga anggaran |
| Data kami bisa diunduh dalam bentuk apa? | Supaya bisa pindah |
| Apa yang terjadi kalau penjual berhenti beroperasi? | Catatan pesanan adalah aset usaha |
| Siapa yang membantu kalau sistem salah, dan berapa lama? | Produksi tidak bisa menunggu |
| Boleh berhenti kapan, dengan biaya apa? | Menguji kecocokan tanpa terjebak |

Untuk usaha dengan 3 sampai 4 karyawan, model terbaik sering yang paling mudah dipahami dan paling mudah dihentikan. Kalau yang menawarkan adalah usahamu sendiri (software company-mu), perlakukan seperti transaksi dengan pihak lain: harga tertulis, lingkup jelas, dan tercatat di pembukuan masing-masing. Kalau tidak, biaya satu usaha diam-diam ditanggung usaha lain, dan keduanya tampak lebih sehat atau lebih sakit daripada kenyataannya.

### Model pendapatan membentuk tim

Cara kamu menagih akan mengubah apa yang dikerjakan orang sehari-hari, jadi sebagai pemimpin kamu perlu menyiapkannya.

| Model | Yang menjadi fokus tim | Ukuran yang dipantau |
|---|---|---|
| Proyek | Selesai tepat lingkup, mencari proyek berikutnya | Margin per proyek, utilisasi, piutang |
| SaaS | Menjaga pelanggan tetap memakai | MRR, churn, waktu sampai pelanggan merasakan manfaat |
| Pemakaian | Membantu pelanggan memakai lebih banyak secara berguna | Pemakaian per pelanggan, margin per unit |
| Hasil | Memperbaiki hasil klien | Hasil di atas baseline, ukuran pengaman |

Tim yang terbiasa dengan proyek menganggap serah terima sebagai garis akhir. Pada langganan, serah terima justru garis awal. Kalau tidak ada orang yang ditugasi memperhatikan pemakaian dan keluhan pelanggan, churn akan datang tanpa peringatan. Untuk tim dua sampai tiga orang, tuliskan siapa pemilik tiap ukuran di tabel itu dan kapan ditinjau. Menjalankan proyek dan produk bersamaan juga berarti dua ritme yang berebut orang yang sama. Sepakati porsi jam di depan, supaya permintaan klien yang mendesak tidak selalu menang.

## 4.9 Mengubah Harga

Harga pertama hampir pasti salah. Rencanakan cara mengubahnya. Tulis di kontrak berapa lama harga berlaku dan bagaimana pemberitahuannya, terutama karena biaya model dan kurs bisa bergeser. Beri pelanggan lama masa peralihan. Kalau mengganti model tagih, hitung dulu siapa yang akan membayar lebih banyak, karena merekalah yang paling mungkin protes atau pergi. Risiko dari sisi penyedia model dibahas di bab 6.

## Contoh Lengkap: Satu Layanan, Empat Cara Menagih

Untuk melihat perbedaannya, ambil satu kebutuhan yang sama: sebuah toko ingin pesan pelanggan dibalas cepat. Semua angka ilustrasi terpisah.

| Model | Tawaran Studio Kanvas | Yang dibayar toko | Yang harus dijaga studio |
|---|---|---|---|
| Proyek | Sistem khusus, Rp 24.000.000 | Di muka dan termin, plus tagihan model sendiri | Lingkup dan jam |
| SaaS | Rp 750.000 per bulan, sampai 600 percakapan | Tetap dan bisa diperkirakan | Churn, CAC, batas pemakaian |
| Pemakaian | Rp 2.000 per percakapan | Sesuai ramai tidaknya | Pelanggan kecil, bill shock |
| Hasil | Rp 15.000 per pesanan tambahan | Hanya kalau ada hasil | Baseline dan atribusi |

Tidak ada baris yang selalu terbaik. Toko dengan kebutuhan unik dan anggaran investasi mungkin memilih proyek. Toko kecil yang ingin mencoba mungkin memilih pemakaian. Studio dengan kas tipis mungkin memulai dengan proyek berbayar di satu toko, lalu memakai hasil belajarnya untuk menawarkan langganan.

## Membicarakan Harga dengan Pembeli

Sebagus apa pun hitungannya, harga tetap harus diucapkan kepada orang. Beberapa kebiasaan yang membantu:

- Mulai dari masalah pembeli dan berapa biayanya sekarang, baru sebut harga.
- Tawarkan paling banyak dua atau tiga pilihan, masing-masing dengan batas yang jelas.
- Sebutkan apa yang tidak termasuk, sebelum ditanya.
- Jelaskan bagian yang berubah mengikuti pemakaian dengan contoh tagihan, misalnya bulan sepi dan bulan ramai.
- Kalau diminta diskon, kurangi lingkup atau kuota, jangan hanya memotong harga.
- Jangan menjanjikan hasil yang belum pernah kamu ukur.

Sebagai pemimpin yang mendelegasikan penjualan, tetapkan pagarnya untuk timmu: harga lantai, diskon maksimal, lingkup yang tidak boleh dijanjikan, dan kapan harus meminta persetujuanmu. Pagar tertulis membuat tim bisa memutuskan sendiri tanpa diam-diam menjual di bawah biaya. Teknik negosiasinya sudah kamu pelajari atau akan kamu pelajari di C12.

Perhatikan juga keberatan yang khas pada produk AI: "Bagaimana kalau jawabannya salah?", "Data kami dipakai untuk apa?", dan "Kalau harga modelnya naik, tagihan kami ikut naik?". Siapkan jawaban jujur untuk ketiganya sebelum bertemu calon pembeli. Menjawab "belum tahu, akan saya cek" lebih baik daripada jaminan yang tidak bisa kamu penuhi.

## Memeriksa Tawaran Harga Sebelum Dikirim

Gunakan daftar ini setiap kali timmu menyusun penawaran. Kalau ada satu jawaban "tidak tahu", tandai dan selesaikan dulu atau tulis sebagai asumsi.

1. Apa yang ditagih, dan bisakah pembeli menghitung sendiri perkiraan tagihannya?
2. Berapa biaya kita pada pemakaian rendah, tipikal, dan tertinggi yang diizinkan?
3. Apa yang terjadi pada margin kalau klien berhenti di bulan ketiga?
4. Berapa kas paling dalam yang harus kita tanggung sebelum uang kembali?
5. Siapa membayar tagihan model dan pihak ketiga, dan atas akun siapa?
6. Apakah ada ukuran hasil yang dijanjikan, dan apakah kita bisa mengukurnya?
7. Sampai kapan harga berlaku, dan bagaimana cara mengubahnya?
8. Siapa di tim yang memantau pemakaian dan menagih?

Delapan pertanyaan ini tidak menggantikan kontrak yang baik, yang dibahas di bab 10, tetapi mencegah kesalahan yang paling mahal: menyetujui harga sebelum tahu apa yang harus dibayar untuk memenuhinya.

## Studi Kasus: Pengingat Jadwal untuk Klinik

Klinik Sehat Bersama (fiktif) sering kehilangan pendapatan karena pasien tidak datang. Mereka meminta Studio Kanvas (fiktif) membuat sistem pengingat dan tanya jawab jadwal. Raka, Sinta, dan Bayu menyiapkan tiga tawaran. Semua angka ilustrasi.

Perkiraan biaya: membangun 300 jam x Rp 100.000 = Rp 30.000.000. Menjalankan per bulan: 8 jam dukungan (Rp 800.000) ditambah biaya model dan pesan (Rp 300.000) = Rp 1.100.000.

- **Tawaran A, proyek**: Rp 45.000.000 untuk membangun (50 persen di muka) plus Rp 1.500.000 per bulan untuk pemeliharaan.
- **Tawaran B, langganan**: tanpa biaya awal, Rp 4.000.000 per bulan.
- **Tawaran C, hasil**: tanpa biaya awal, Rp 40.000 per kehadiran tambahan di atas baseline. Perkiraan 100 per bulan, dengan rentang 40 sampai 150.

Angka berikut mengandaikan layanan berjalan penuh sejak bulan pertama dan biaya membangun terjadi di awal.

| Tawaran (Rp juta) | Pendapatan 12 bulan | Biaya 12 bulan | Laba 12 bulan | Laba 24 bulan |
|---|---|---|---|---|
| A | 63 | 43,2 | 19,8 | 24,6 |
| B | 48 | 43,2 | 4,8 | 39,6 |
| C, perkiraan 100 | 48 | 43,2 | 4,8 | 39,6 |
| C, rendah 40 | 19,2 | 43,2 | -24,0 | -18,0 |
| C, tinggi 150 | 72 | 43,2 | 28,8 | 87,6 |

Dalam 12 bulan, A paling menguntungkan dan paling aman. Dalam 24 bulan, B melewati A, dengan syarat klinik tidak berhenti. Pada B, studio baru mengembalikan biaya membangun setelah sekitar 11 bulan (30 juta dibagi 2,9 juta per bulan sekitar 10,3). Kalau klinik berhenti di bulan ke-8, studio masih rugi Rp 6,8 juta.

C paling menarik bagi klinik dan paling tinggi potensinya, tetapi rentang hasilnya sangat lebar. Selain itu, klinik yang memegang data kehadiran, dan baseline belum pernah dicatat rapi.

Pertanyaan diskusi:

1. Tawaran mana yang kamu pilih kalau kas studio hanya cukup tiga bulan? Bagaimana kalau cukup dua tahun?
2. Perubahan apa pada B yang melindungi studio kalau klinik berhenti dini?
3. Data apa yang harus dikumpulkan sebelum C layak ditawarkan?
4. Apa yang perlu diperiksa soal data pasien sebelum proyek dimulai? (Cek aturan terbaru, dibahas di bab 9.)

Satu usulan yang masuk akal: mulai dengan B yang dimodifikasi, yaitu biaya pemasangan Rp 15.000.000, langganan Rp 3.000.000, dan kontrak minimal 12 bulan, sambil mencatat baseline selama beberapa bulan untuk menimbang bonus hasil di tahun kedua. Pendapatan 12 bulan Rp 51 juta dan laba Rp 7,8 juta. Laba tahun pertama lebih kecil daripada A, tetapi klinik tidak perlu membayar Rp 45 juta dan studio punya pendapatan berulang. Ini pilihan, bukan jawaban tunggal.

## Kapan Menolak sebuah Model Harga

Kadang jawaban terbaik adalah tidak. Tolak atau tunda harga tetap kalau lingkupnya tidak bisa ditulis. Tolak harga berbasis hasil kalau hasilnya tidak bisa diukur, datanya tidak bisa kamu lihat, atau sebagian besar penyebabnya di luar kendalimu. Tolak paket tanpa batas kalau kamu tidak tahu sebaran pemakaian. Tunda SaaS kalau baru ada satu calon pelanggan dan belum ada bukti orang lain punya masalah yang sama. Menolak bentuk penagihan bukan berarti menolak klien. Kamu bisa menawarkan bentuk lain: tahap uji berbayar, waktu dan bahan dengan batas atas, atau biaya dasar dengan bonus kecil. Sampaikan alasannya dengan terbuka, karena pembeli yang masuk akal biasanya menghargai penjual yang tahu apa yang bisa ia janjikan.

## Kesalahan Umum

- **Memilih SaaS karena terdengar modern**, padahal hanya ada satu calon klien dengan kebutuhan khusus.
- **Menjanjikan "sepuasnya"** pada produk yang biayanya mengikuti pemakaian.
- **Menghitung ARR sebagai uang yang sudah ada.** Itu laju, bukan kas.
- **Mengabaikan churn** saat memproyeksikan pertumbuhan.
- **Memakai LTV sebagai kepastian** padahal data baru beberapa bulan.
- **Menawarkan harga berbasis hasil tanpa baseline** dan tanpa akses ke data.
- **Membelanjakan uang langganan tahunan** seolah seluruhnya laba.
- **Membiarkan lingkup proyek melar** tanpa change request.
- **Membuat struktur harga yang tidak bisa dijelaskan** dalam satu menit.

## Rangkuman

Model pendapatan menentukan apa yang ditagih, kapan, dan siapa memikul risiko. Jasa proyek membawa kas cepat tetapi terikat jam. Harga tetap memindahkan risiko kemoloran ke penjual, sedangkan waktu dan bahan memindahkannya ke pembeli. SaaS menawarkan pendapatan berulang, tetapi nilainya bergantung pada churn, margin, dan biaya memperoleh pelanggan. Harga berbasis pemakaian sejalan dengan biaya AI tetapi membuat pendapatan dan tagihan sulit diperkirakan, sehingga hibrida sering dipakai. Harga berbasis hasil menarik tetapi butuh definisi, baseline, atribusi, dan data yang bisa diperiksa. Harga ditetapkan di antara lantai biaya dan plafon nilai, dengan melihat alternatif pembeli. Untuk tim kecil, pola kas sama pentingnya dengan total laba.

## Glosarium

| Istilah | Arti |
|---|---|
| Model pendapatan | Aturan apa yang ditagih dan kapan |
| Lingkup (scope) | Batas pekerjaan yang termasuk dalam kontrak |
| Change request | Perubahan lingkup yang dinilai dan ditagih terpisah |
| Time and material | Tagihan menurut jam dan biaya yang dipakai |
| Retainer | Biaya berkala untuk jatah jam atau dukungan |
| SaaS | Software yang dijual sebagai langganan |
| MRR dan ARR | Pendapatan berulang bulanan dan laju tahunannya |
| Churn | Porsi pelanggan yang berhenti per periode |
| CAC | Biaya memperoleh satu pelanggan |
| LTV | Perkiraan margin dari satu pelanggan selama berlangganan |
| Kredit | Saldo prabayar yang berkurang saat dipakai |
| Bill shock | Tagihan yang jauh di atas dugaan pembeli |
| Baseline | Hasil yang terjadi tanpa produkmu |
| Atribusi | Menentukan hasil yang disebabkan produkmu |
| Hibrida | Gabungan dua model atau lebih |

## Soal Latihan

Semua angka di soal adalah ilustrasi.

### Bagian A: Konsep

1. Apa bedanya harga dengan model pendapatan?
2. Siapa menanggung risiko kemoloran pada proyek harga tetap dan pada time and material?
3. Mengapa ARR tidak sama dengan uang yang sudah diterima?
4. Mengapa churn membatasi jumlah pelanggan yang bisa dicapai?
5. Sebutkan dua keuntungan dan dua kelemahan harga berbasis pemakaian.
6. Apa fungsi baseline dalam harga berbasis hasil?
7. Mengapa pembayaran tahunan di muka dicatat sebagai liabilitas?
8. Berikan contoh ukuran berbayar yang bisa mendorong perilaku buruk, dan ukuran pengamannya.

### Bagian B: Hitungan

**B1.** Proyek 200 jam dengan biaya Rp 90.000 per jam. Berapa harga agar margin 40 persen? Kalau jam molor 30 persen dengan harga tetap, berapa marginnya?

**B2.** Langganan Rp 500.000 per bulan, margin kontribusi Rp 300.000, churn 4 persen, CAC Rp 3.000.000. Hitung umur rata-rata, LTV, rasio LTV terhadap CAC, dan masa balik CAC.

**B3.** Awal 50 pelanggan, churn 6 persen, tambah 8 pelanggan baru per bulan. Hitung jumlah pelanggan setelah 3 bulan dan jumlah yang akan didekati dalam jangka panjang.

**B4.** Paket Rp 1.000.000 per bulan termasuk 500 unit, kelebihan Rp 1.500 per unit. Biaya Rp 700 per unit dan Rp 150.000 per pelanggan. Hitung pendapatan, biaya, dan margin kotor pada pemakaian 900 unit.

**B5.** Harga Rp 50.000 per hasil. Skenario: peluang 0,25 untuk 30 hasil, 0,5 untuk 80 hasil, dan 0,25 untuk 110 hasil per bulan. Biaya bulanan tetap Rp 2.000.000. Hitung laba harapan dan laba pada skenario terburuk.

**B6.** Pelanggan membayar Rp 12.000.000 pada 1 April untuk 12 bulan layanan. Buku ditutup 31 Desember. Berapa pendapatan yang diakui tahun itu dan berapa yang masih liabilitas?

### Bagian C: Kasus

**C1. "Bayar kalau berhasil."** Sebuah toko daring fiktif meminta Studio Kanvas dibayar hanya dari kenaikan penjualan, tanpa biaya dasar. Toko itu juga akan menjalankan diskon besar pada bulan pertama. Apa risikonya, dan bagaimana kamu menyusun tawaran balik?

**C2. "Software untuk pabrik."** Dina (fiktif) ditawari dua pilihan untuk sistem stok: proyek Rp 18.000.000 sekali ditambah Rp 200.000 per bulan, atau langganan Rp 900.000 per bulan. Bandingkan biaya 12 dan 36 bulan, lalu sebutkan hal di luar angka yang harus ditanyakan.

## Tugas Lapangan

Pilih satu layanan yang sedang atau akan dijual software company-mu. Alokasikan sekitar dua minggu.

1. Tulis satu halaman biaya per unit (hasil tugas bab 3).
2. Susun tiga tawaran harga dengan model berbeda. Untuk tiap tawaran tulis siapa menanggung tiap risiko.
3. Hitung pendapatan, biaya, dan kas per bulan selama 12 bulan untuk skenario rendah, sedang, dan tinggi.
4. Wawancarai minimal tiga calon pembeli atau klien lama. Tanyakan bagaimana mereka menganggarkan, apa yang membuat mereka ragu, dan model mana yang mereka mengerti. Jangan menjanjikan harga yang belum kamu hitung.
5. Pilih satu tawaran, tulis alasannya, dan tulis tanda yang akan membuatmu mengubahnya.

Gunakan tabel ringkas ini.

| Tawaran | Kas bulan ke-1 | Laba 12 bulan (rendah) | Laba 12 bulan (tinggi) | Risiko terbesar |
|---|---|---|---|---|
| | | | | |

Kirim spreadsheet dan alasan pilihanmu kepada Claude sebagai dosen. Samarkan nama klien.

## Bacaan Lanjutan

- Thomas T. Nagle dan Georg Müller, *The Strategy and Tactics of Pricing*. Penetapan harga berbasis nilai.
- Madhavan Ramanujam dan Georg Tacke, *Monetizing Innovation*. Merancang harga sebelum membangun produk.
- Alan Weiss, *Value-Based Fees*. Harga jasa berbasis nilai, berguna untuk proyek.
- Tien Tzuo, *Subscribed*. Cara berpikir bisnis langganan dari sudut pandang seorang pelaku.

Di bab berikutnya kamu akan membahas pertanyaan yang lebih sulit: mengapa pelanggan tetap membayarmu ketika pesaing menawarkan hal serupa.
