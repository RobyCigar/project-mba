# Bab 2. Rantai Nilai AI

> AIM2 Ekonomi dan Model Bisnis AI. Prasyarat: Bab 1. Semua angka di bab ini **ilustrasi terpisah**. Studio Kanvas dan Pabrik Lilin Pelita Jaya adalah usaha fiktif. Posisi pemain, harga, dan margin di pasar AI berubah sangat cepat. Nama perusahaan hanya disebut untuk menjelaskan peran, bukan untuk menyatakan siapa yang sedang unggul. Cek yang terbaru sebelum memakai informasi pasar untuk keputusan.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menggambar rantai nilai AI dari chip sampai jasa, beserta siapa membayar siapa.
2. Menjelaskan struktur biaya dan sumber kekuatan tiap lapisan secara kualitatif.
3. Membedakan persentase margin, laba dalam rupiah, imbal hasil atas modal, dan daya tahan.
4. Menghitung bagaimana satu rupiah dari pelanggan terbagi ke berbagai lapisan.
5. Memakai lima pertanyaan untuk memperkirakan di lapisan mana margin cenderung berkumpul dan bagaimana bisa bergeser.
6. Menentukan posisi yang realistis untuk usaha kecil, termasuk apa yang dibeli dan apa yang dibangun sendiri.

Kalau di akhir bab kamu bisa menjawab "di lapisan mana kami bermain, kepada siapa kami bergantung, dan mengapa pelanggan membayar kami", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Alokasikan sekitar satu minggu. Saat membaca 2.2 sampai 2.7, buat satu lembar peta dan isi sendiri. Di 2.8 dan 2.9, hitung dengan spreadsheet sebelum melihat hasil. Bab ini sengaja tidak menghitung biaya per token secara rinci (itu Bab 3), tidak membahas jenis model pendapatan (Bab 4), tidak mendalami keunggulan yang bertahan (Bab 5) atau risiko ketergantungan pada platform (Bab 6). Di sini kamu belajar membaca peta.

## 2.1 Apa Itu Rantai Nilai

**Rantai nilai** (value chain) adalah urutan kegiatan yang mengubah bahan dan kemampuan menjadi sesuatu yang dibayar pelanggan. Michael Porter memakai istilah ini untuk kegiatan di dalam satu perusahaan. Di bab ini kita memakainya untuk seluruh industri: rangkaian lapisan perusahaan yang masing-masing menambah sesuatu lalu menjualnya ke lapisan di atasnya.

Contoh yang kamu kenal: lilin. Produsen parafin menjual ke pemasok bahan, pemasok menjual ke pabrik lilin, pabrik menjual ke toko atau penyelenggara acara, lalu ke pemakai akhir. Setiap lapisan punya biaya, harga jual, dan margin. **Nilai tambah** (value added) sebuah lapisan adalah harga jualnya dikurangi apa yang dibayarnya kepada pemasok di rantai itu. Dari nilai tambah itulah ia membayar gaji, sewa, dan lainnya, lalu sisanya menjadi laba.

Pertanyaan yang membuat rantai nilai berguna bagi pengambil keputusan:

- Siapa yang bisa menaikkan harga tanpa kehilangan pelanggan?
- Siapa yang bisa ditinggalkan dengan mudah?
- Siapa yang harus berinvestasi besar sebelum mendapat satu rupiah pun?
- Lapisan mana yang akan diserbu pesaing baru?

### Peta enam lapisan

| Lapisan | Yang dijual | Contoh peran |
|---|---|---|
| Chip | Prosesor untuk melatih dan menjalankan model | Perancang chip, pabrik chip, pembuat mesin produksi |
| Cloud | Komputasi, penyimpanan, jaringan sebagai layanan | Penyedia pusat data dan layanan cloud |
| Model | Foundation model lewat API atau bobot yang bisa diunduh | Laboratorium AI, proyek model terbuka |
| Tooling | Alat membangun, menghubungkan, menguji, memantau | Database vektor, orkestrasi, evaluasi, keamanan |
| Aplikasi | Produk yang dipakai pengguna akhir | Asisten dokumen, layanan pelanggan, alat desain |
| Jasa | Pekerjaan orang: konsultasi, implementasi, integrasi, pelatihan | Konsultan, studio software, agensi |

Jasa bukan lapisan "paling atas" dalam arti kaku. Ia menyentuh semua lapisan, tetapi terutama membantu pelanggan memakai aplikasi dan model. Batas antar lapisan juga kabur: penyedia cloud membuat chip sendiri, pembuat model membuat aplikasi, pembuat aplikasi melatih model kecil. Ketika sebuah perusahaan masuk ke lapisan di bawahnya atau di atasnya, itu disebut **integrasi vertikal**.

### Arus uang

```
Pelanggan akhir
   -> membayar Jasa dan Aplikasi
Aplikasi
   -> membayar Model, Tooling, Cloud
Model
   -> membayar Cloud (komputasi latih dan inferensi)
Cloud
   -> membeli Chip, listrik, gedung, jaringan
Chip
   -> membayar pabrikasi dan peralatan produksi
```

Arahnya penting. Uang akhirnya berasal dari pelanggan akhir yang merasa mendapat manfaat. Kalau pelanggan akhir tidak mendapat nilai, seluruh rantai di bawahnya hanya hidup dari modal investor dan harapan. Itu sebabnya lapisan aplikasi dan jasa adalah tempat klaim nilai paling langsung diuji.

## 2.2 Lapisan Chip

Melatih dan menjalankan model besar membutuhkan banyak perhitungan yang bisa dikerjakan paralel. **GPU** (graphics processing unit), yang awalnya dirancang untuk grafis, ternyata cocok untuk itu. Ada juga chip yang dirancang khusus untuk AI, sering disebut akselerator.

Lapisan ini sendiri punya rantai di dalamnya:

- **Perancang chip** merancang arsitekturnya. NVIDIA dikenal sebagai perancang GPU yang banyak dipakai untuk AI.
- **Foundry** memproduksinya. TSMC di Taiwan adalah produsen chip kontrak besar.
- **Pembuat peralatan** memasok mesin produksi. ASML di Belanda dikenal dengan mesin litografi ultraviolet ekstrem yang dibutuhkan untuk chip paling canggih.

Siapa yang sedang menguasai berapa persen pasar adalah fakta yang berubah, cek yang terbaru.

### Struktur biaya

Biaya tetapnya sangat besar: riset, desain, pabrik, dan peralatan menghabiskan dana raksasa sebelum ada satu chip terjual. Biaya variabel per chip relatif kecil dibanding biaya tetapnya, walaupun tidak nol. Konsekuensinya: **skala** sangat penting. Pemain yang menjual banyak bisa menyebar biaya tetap ke banyak unit.

### Sumber kekuatan

- Hambatan masuk tinggi karena modal, keahlian, dan waktu.
- **Ekosistem software**: pengembang sudah terbiasa dengan alat tertentu, sehingga pindah chip berarti menulis ulang dan menguji ulang.
- Kapasitas produksi terbatas. Ketika permintaan melonjak, yang memegang kapasitas punya daya tawar.

### Risiko

Siklus industri semikonduktor dikenal naik turun. Permintaan melonjak, orang membangun kapasitas, lalu permintaan melambat dan kapasitas menganggur. Ada juga risiko geopolitik dan pembatasan ekspor (cek aturan terbaru). Untuk usaha tiga orang, lapisan ini bukan tempat bermain, tetapi harganya memengaruhi biaya semua orang di atasnya.

## 2.3 Lapisan Cloud

Penyedia **cloud** menyewakan komputasi: kamu membayar pemakaian, tidak membeli server. Contoh penyedia besar global adalah Amazon Web Services, Microsoft Azure, dan Google Cloud. Ada juga penyedia yang khusus menyewakan GPU, dan penyedia pusat data lokal. Untuk ketersediaan wilayah, harga, dan ketentuan residensi data di Indonesia, cek yang terbaru.

### Struktur biaya

Biaya besar di awal berupa gedung, listrik, pendingin, jaringan, dan chip. Setelah dibangun, pusat data harus **terisi**. Mesin yang menganggur tetap menimbulkan penyusutan. Ukuran yang menentukan adalah **tingkat pemakaian** (utilization): berapa persen kapasitas yang benar-benar disewa.

Contoh sederhana (ilustrasi terpisah). Satu mesin berbiaya tetap Rp 90.000.000 per bulan dan bisa disewakan 720 jam. Pada pemakaian 50 persen (360 jam), biaya per jam terpakai Rp 250.000. Pada 75 persen (540 jam), sekitar Rp 166.667. Kalau harga sewa Rp 300.000 per jam, margin per jam naik dari Rp 50.000 menjadi sekitar Rp 133.333. Itulah mengapa penyedia berusaha keras mengisi kapasitas dan menawarkan diskon untuk komitmen jangka panjang.

### Sumber kekuatan

- Skala dan modal.
- **Switching cost** (biaya pindah): data, pengaturan keamanan, dan integrasi yang sudah menempel pada satu penyedia membuat pindah mahal.
- Paket layanan yang lengkap sehingga pelanggan malas merakit sendiri.

### Implikasi untuk usaha kecil

Kamu hampir pasti menyewa, bukan memiliki. Perhatikan biaya yang tumbuh diam-diam: penyimpanan yang menumpuk, transfer data keluar, dan sumber daya uji yang lupa dimatikan. Buat batas pengeluaran dan peringatan sejak hari pertama.

## 2.4 Lapisan Model

Di sini ada perusahaan yang melatih foundation model lalu menyediakannya. Dua cara utama:

| Cara | Ciri | Yang kamu bayar | Yang kamu tanggung |
|---|---|---|---|
| Model tertutup lewat API | Bobot tidak dibagikan, dipanggil lewat internet | Biaya per pemakaian | Ketergantungan pada ketentuan dan harga penyedia |
| Model bobot terbuka (open weight) | Bisa diunduh dan dijalankan sendiri | Komputasi dan tenaga operasional | Pemasangan, keamanan, pembaruan, mutu |

"Bobot terbuka" tidak otomatis berarti bebas dipakai untuk apa pun. Lisensinya berbeda-beda, baca dan cek yang terbaru.

### Struktur biaya

Melatih model mutakhir membutuhkan investasi sangat besar, dan model bisa cepat tersusul. Ini berbeda dengan software biasa, di mana produk yang sudah jadi bisa dijual bertahun-tahun dengan tambahan biaya kecil. Di lapisan model, biaya pelatihan generasi berikutnya terus datang, sementara setiap pemakaian juga memakan biaya inferensi.

### Sumber kekuatan dan tekanan

Kekuatan: mutu model, merek, kemudahan bagi pengembang, distribusi lewat mitra, dan akses ke komputasi. Tekanan: pesaing yang mutunya mendekati, model terbuka yang membaik, dan pelanggan yang merancang sistemnya agar bisa berganti model. Kalau beberapa model sama-sama cukup baik untuk sebuah tugas, pembeli memilih berdasarkan harga, dan tugas itu mengalami **komoditisasi**: barangnya dianggap setara sehingga margin tertekan.

Hati-hati menarik kesimpulan "model sudah komoditas". Untuk tugas sederhana seperti merapikan teks, itu mungkin mendekati benar. Untuk tugas sulit yang hanya bisa dikerjakan model terbaik saat itu, belum tentu. Jawabannya berbeda per tugas dan berubah dari bulan ke bulan.

## 2.5 Lapisan Tooling

**Tooling** adalah alat di antara model dan aplikasi. Contoh fungsinya:

- Menyimpan dan mencari dokumen untuk retrieval (sering memakai database vektor).
- Mengatur urutan langkah dan pemanggilan alat (orkestrasi).
- Menguji mutu jawaban dan membandingkan versi (evaluasi).
- Memantau pemakaian, biaya, dan kesalahan (observability).
- Menyaring data sensitif dan keluaran berbahaya (guardrail).

### Posisi yang serba tengah

Alat ini sering lahir karena ada celah yang belum diisi lapisan di bawahnya. Celah itu bisa ditutup. Penyedia cloud atau model dapat menambahkan fitur serupa secara gratis atau dibundel. Penyedia tooling bertahan kalau ia netral (bekerja lintas model dan cloud), tertanam dalam alur kerja tim, atau jauh lebih baik daripada versi bawaan.

Bagi usaha kecil yang membeli tooling, pertanyaannya praktis:

1. Apakah penyedia modelku sudah menyediakan ini?
2. Kalau alat ini hilang tahun depan, berapa hari untuk menggantinya?
3. Apakah datanya bisa diekspor?

## 2.6 Lapisan Aplikasi

**Aplikasi** adalah yang disentuh pengguna: asisten penulis, layanan pelanggan otomatis, alat ringkas rapat, sistem baca dokumen untuk bidang tertentu. Dua bentuk:

- **Horizontal**: untuk tugas umum lintas industri, misalnya ringkasan rapat. Pasarnya luas, pesaingnya banyak, dan paling rawan dibundel oleh pemain besar.
- **Vertikal**: untuk satu industri atau satu jenis pekerjaan, misalnya pencatatan pesanan untuk produsen kecil. Pasarnya sempit, tetapi butuh pengetahuan khusus yang tidak mudah ditiru.

Sebutan **wrapper** dipakai untuk aplikasi tipis yang hanya membungkus model pihak lain dengan tampilan. Sebutan itu sering dipakai untuk mengejek, tetapi yang perlu dinilai bukan tipis atau tebalnya kode. Nilailah: apakah aplikasi itu tertanam dalam pekerjaan pelanggan, memegang data yang relevan, menjamin mutu yang tidak diperoleh pelanggan dari model mentah, atau punya jalur distribusi yang sulit dimiliki orang lain? Pertanyaan-pertanyaan ini diperdalam di Bab 5.

### Struktur biaya

Berbeda dengan software tradisional, aplikasi AI menanggung biaya yang naik setiap kali dipakai: panggilan model, komputasi, kadang pemeriksaan manusia. Pelanggan yang paling rajin bisa menjadi yang paling mahal. Karena itu **margin kotor** (gross margin) harus dihitung per pelanggan atau per tugas, bukan diasumsikan tinggi seperti software biasa.

```
Margin kotor = (Pendapatan - Biaya langsung melayani) / Pendapatan
```

Rincian biaya per unit, token, dan pengawasan manusia adalah isi Bab 3.

## 2.7 Lapisan Jasa

**Jasa** adalah orang yang membantu pelanggan memahami, memilih, memasang, menyambungkan, dan memakai AI. Pekerjaan nyata di perusahaan kecil sering terhambat bukan oleh mutu model, melainkan oleh data yang berantakan, proses yang tidak tertulis, dan orang yang belum terbiasa.

### Ciri ekonominya

- Modal awal rendah, bisa mulai dengan tim dan laptop.
- Pendapatan terikat jam. Menambah pendapatan berarti menambah orang atau menaikkan harga.
- Kas lebih cepat masuk dibanding membangun produk.
- Pengetahuan yang menumpuk, seperti pola masalah di satu industri, bisa menjadi bahan produk kemudian.

Jasa sering dianggap "margin rendah" dibanding software. Itu tidak selalu benar. Jasa dengan keahlian langka bisa dihargai mahal. Produk yang tidak laku bermargin negatif tidak peduli betapa indah struktur biayanya di atas kertas.

### AI mengubah jasa

Alat AI menurunkan jam yang dibutuhkan untuk beberapa pekerjaan. Kalau kamu menagih per jam, pendapatanmu turun walaupun klien senang. Kalau menagih per hasil atau per paket, penghematan bisa menjadi margin, sampai pesaing menurunkan harga. Pilihan cara menagih dibahas di Bab 4.

## 2.8 Di Mana Margin Berada

### Empat ukuran yang sering tercampur

| Ukuran | Pertanyaan | Jebakan |
|---|---|---|
| Persentase margin | Berapa dari tiap rupiah yang tersisa? | Persentase tinggi pada penjualan kecil tetap kecil |
| Laba dalam rupiah | Berapa uang yang tersisa? | Bisa besar karena volume, bukan kekuatan |
| Imbal hasil atas modal | Berapa laba per rupiah yang ditanam? | Margin tinggi bisa butuh modal raksasa |
| Daya tahan | Berapa lama margin bisa dipertahankan? | Margin tahun ini bisa hilang tahun depan |

Contoh (ilustrasi terpisah). Usaha A menghasilkan laba Rp 100 juta per tahun dengan modal Rp 1 miliar, imbal hasil 10 persen. Usaha B menghasilkan Rp 30 juta dengan modal Rp 60 juta, imbal hasil 50 persen. A lebih besar, B lebih efisien. Untuk keluarga dengan kas terbatas, B sering lebih masuk akal, asalkan labanya bertahan.

### Membedah satu rupiah dari pelanggan

Studio Kanvas menjual aplikasi asisten dokumen ke satu klien seharga Rp 10.000.000 per bulan. Untuk melayaninya, studio membayar API model Rp 1.200.000, cloud Rp 500.000, langganan alat Rp 300.000, serta 30 jam tenaga untuk pemeriksaan dan dukungan senilai Rp 3.000.000. Total biaya langsung Rp 5.000.000, jadi margin kotor Rp 5.000.000 atau 50 persen.

Sekarang ikuti uangnya ke bawah. Misalkan penyedia model membayar cloud Rp 700.000 untuk melayani panggilan itu, penyedia cloud menghabiskan Rp 500.000 untuk chip (bagian yang dibebankan per bulan), dan pembuat chip menghabiskan Rp 150.000 untuk memproduksinya. Semua angka karangan untuk latihan.

| Lapisan | Menerima | Membayar ke bawah | Nilai tambah | Persen dari yang diterima |
|---|---|---|---|---|
| Aplikasi (Studio Kanvas) | 10.000.000 | 2.000.000 | 8.000.000 | 80% |
| Tooling | 300.000 | 0 | 300.000 | 100% |
| Model | 1.200.000 | 700.000 | 500.000 | 41,7% |
| Cloud | 1.200.000 | 500.000 | 700.000 | 58,3% |
| Chip | 500.000 | 150.000 | 350.000 | 70% |
| Produksi chip | 150.000 | tidak dirinci | 150.000 | tidak dirinci |
| **Jumlah nilai tambah** | | | **10.000.000** | |

Cloud menerima Rp 500.000 dari aplikasi dan Rp 700.000 dari penyedia model, total Rp 1.200.000. Jumlah nilai tambah semua lapisan sama persis dengan Rp 10.000.000 yang dibayar pelanggan. Ini cara memeriksa bahwa hitunganmu tidak menghitung dua kali.

Pelajarannya:

- Nilai tambah belum sama dengan laba. Studio Kanvas masih harus membayar tenaga Rp 3.000.000, lalu biaya pemasaran, sewa, dan waktu membangun produk dari Rp 5.000.000 margin kotor.
- Persentase nilai tambah tinggi pada lapisan tertentu tidak memberi tahu berapa modal yang ditanam untuk mendapatkannya.
- Lapisan aplikasi memegang porsi rupiah terbesar *di contoh ini* karena harga dipatok dari nilai bagi pelanggan. Kalau pelanggan hanya mau membayar Rp 3.000.000, ceritanya terbalik.

### Lima pertanyaan penentu margin

1. **Seberapa langka?** Semakin sedikit yang bisa menyediakan, semakin kuat harganya.
2. **Seberapa mudah ditiru?** Fitur yang bisa dibuat dalam seminggu tidak menahan harga.
3. **Seberapa mahal pindah?** Switching cost menahan pelanggan.
4. **Seberapa terkonsentrasi lawan transaksimu?** Kalau kamu punya satu pemasok penting, atau satu pelanggan besar, daya tawarmu lemah. Kerangka lima kekuatan Porter membahas ini secara lebih lengkap (lihat C10 Strategy).
5. **Seberapa dekat dengan pekerjaan pelanggan?** Yang memegang alur kerja dan hubungan sering bisa menentukan pemasok di belakangnya.

### Margin bisa berpindah

Dalam industri komputer pribadi, sebagian besar laba mengalir ke pemasok komponen kunci seperti prosesor dan sistem operasi (Intel dan Microsoft), sedangkan banyak perakit PC bersaing dengan margin tipis. Perakit melakukan banyak pekerjaan, tetapi barang mereka mudah saling digantikan.

Clayton Christensen mengusulkan gagasan bahwa ketika satu lapisan menjadi komoditas, keuntungan menarik cenderung muncul di lapisan yang berdekatan, yang masih belum cukup baik dan butuh integrasi. Perlakukan ini sebagai lensa, bukan hukum alam.

Ada juga gambaran **kurva senyum** (smile curve) yang dikaitkan dengan Stan Shih, pendiri Acer: di industri komputer, nilai tambah tinggi ada di ujung-ujung (komponen dan riset di satu sisi, merek dan layanan di sisi lain), rendah di perakitan di tengah. Sebagian orang menerapkan bentuk serupa pada AI, dengan chip di satu ujung dan aplikasi serta jasa di ujung lain. Itu hipotesis, bukan fakta yang sudah terbukti. Di mana margin AI sebenarnya berkumpul saat ini harus dicek pada data terbaru, dan bisa berbeda antara periode investasi besar dan periode matang.

### Skenario (bukan ramalan)

| Skenario | Apa yang terjadi | Siapa mendapat tekanan | Siapa terbantu |
|---|---|---|---|
| Model jadi murah dan setara | Harga API turun, banyak pilihan | Penyedia model tanpa pembeda | Aplikasi dan jasa, sampai pesaing ikut turun harga |
| Satu atau dua model jauh di depan | Pembeli terpaksa memakainya | Aplikasi yang bergantung | Penyedia model teratas |
| Penyedia besar membundel fitur | Fitur aplikasi jadi gratis di paket besar | Aplikasi horizontal tipis | Aplikasi vertikal yang dalam |
| Kapasitas komputasi berlebih | Harga sewa turun | Pemilik pusat data dan chip | Semua pembeli komputasi |

Untuk setiap skenario, tanyakan: kalau ini terjadi dalam 12 bulan, apa yang berubah pada margin kami? Risiko ketergantungan dan cara menyiapkan rencana cadangan dibahas di Bab 6.

## 2.9 Posisi Usaha Kecil di Rantai Nilai

### Beli atau bangun

Untuk tiap lapisan, putuskan: beli, sewa, atau bangun sendiri. Aturan praktis:

- Bangun hanya hal yang membuat pelanggan memilihmu.
- Beli atau sewa hal yang dibutuhkan semua orang dan tidak membedakanmu.
- Kalau ragu, sewa dulu, karena keputusan itu lebih mudah dibatalkan.

| Komponen | Studio Kanvas | Alasan |
|---|---|---|
| Chip | Tidak disentuh | Di luar kemampuan dan modal |
| Cloud | Sewa | Fleksibel, bayar sesuai pakai |
| Model | Pakai API, rancang agar bisa diganti | Melatih sendiri tidak sepadan |
| Tooling | Bawaan penyedia dulu, beli bila perlu | Hindari alat yang belum jelas manfaatnya |
| Aplikasi | Bangun bagian khusus industri | Di sinilah pembeda |
| Jasa | Kerjakan sendiri | Sumber kas dan pengetahuan lapangan |

### Membandingkan tiga posisi

Studio Kanvas mempertimbangkan tiga cara menghasilkan uang dari AI (ilustrasi terpisah, per bulan, nilai jam tim Rp 100.000 dipakai hanya untuk menilai biaya waktu).

**Posisi A: penjual ulang.** Menjual langganan alat orang lain ke 20 klien, masing-masing Rp 500.000. Komisi 20 persen. Pendapatan kotor yang diterima studio Rp 2.000.000 dari Rp 10.000.000 penjualan, dengan 10 jam kerja. Hasilnya Rp 200.000 per jam, tetapi studio tidak menguasai produk, harga, atau hubungan jangka panjang.

**Posisi B: aplikasi vertikal.** Membangun aplikasi sendiri, 20 klien membayar Rp 500.000, biaya langsung Rp 100.000 per klien, dan dukungan 40 jam. Margin kotor uang: Rp 10.000.000 - Rp 2.000.000 = Rp 8.000.000. Dikurangi nilai waktu dukungan Rp 4.000.000, tersisa Rp 4.000.000. Sebelum itu, membangun butuh 400 jam atau setara Rp 40.000.000. Balik modal waktu: 40.000.000 / 4.000.000 = 10 bulan, *kalau* 20 klien sudah ada sejak bulan pertama. Kenyataannya klien datang bertahap, jadi lebih lama.

**Posisi C: jasa implementasi.** Dua proyek, masing-masing Rp 15.000.000, biaya alat Rp 2.000.000, 200 jam kerja. Sisa Rp 28.000.000 sebelum menghitung upah, atau Rp 140.000 per jam. Dikurangi nilai jam Rp 20.000.000, tersisa Rp 8.000.000.

| Ukuran | A: penjual ulang | B: aplikasi | C: jasa |
|---|---|---|---|
| Uang tersisa setelah biaya langsung | 2.000.000 | 8.000.000 | 28.000.000 |
| Jam per bulan | 10 | 40 | 200 |
| Sisa setelah nilai jam | 1.000.000 | 4.000.000 | 8.000.000 |
| Modal waktu awal | kecil | 400 jam | kecil |
| Kendali atas pelanggan dan produk | rendah | tinggi | sedang |
| Bisa tumbuh tanpa menambah jam | terbatas | lebih besar | tidak |

Tidak ada pemenang mutlak. C menghasilkan kas paling banyak bulan ini. B berpotensi tumbuh tetapi butuh napas. A nyaris gratis tetapi tipis. Jalur yang masuk akal untuk tim tiga orang sering berupa C sebagai sumber kas, sambil mengamati masalah yang berulang di klien, lalu membangun B untuk masalah itu. Berapa jam yang boleh dialihkan adalah keputusan portofolio, seperti yang kamu pelajari di AIM1.

### Menguji ketahanan margin

Kembali ke asisten dokumen Rp 10.000.000 dengan margin kotor 50 persen.

| Perubahan | Pendapatan | Biaya langsung | Margin kotor |
|---|---|---|---|
| Dasar | 10.000.000 | 5.000.000 | 50% |
| Harga API turun separuh | 10.000.000 | 4.400.000 | 56% |
| Klien minta diskon 20% | 8.000.000 | 5.000.000 | 37,5% |
| Keduanya sekaligus | 8.000.000 | 4.400.000 | 45% |

Penurunan harga model terlihat menggembirakan, tetapi klien dan pesaing juga membaca berita. Biasanya sebagian penghematan diteruskan ke pelanggan. Perhatikan juga bahwa komponen terbesar biaya adalah tenaga, bukan model. Usaha yang hanya menunggu harga API turun sedang mengurus bagian yang salah. Mengurangi 10 jam pemeriksaan (Rp 1.000.000) lebih berdampak daripada menghemat separuh biaya API (Rp 600.000).

## 2.10 Ketika Pemain Berpindah Lapisan

Peta enam lapisan bukan pagar. Perusahaan terus bergerak naik dan turun, dan gerakan itu yang paling sering mengubah letak margin.

| Arah gerak | Contoh bentuk | Alasan yang umum | Dampak pada usaha kecil |
|---|---|---|---|
| Cloud turun ke chip | Merancang akselerator sendiri | Menekan biaya dan mengurangi ketergantungan pada pemasok | Tidak langsung, lewat harga sewa |
| Model naik ke aplikasi | Menjual asisten langsung ke pengguna | Menguasai hubungan pelanggan | Aplikasi umum mendapat pesaing kuat |
| Cloud naik ke tooling | Menyediakan alat bawaan | Membuat pelanggan betah | Alat pihak ketiga tertekan |
| Aplikasi turun ke model | Melatih atau menyesuaikan model kecil | Menekan biaya per tugas, mengurangi ketergantungan | Hanya masuk akal pada volume besar |
| Jasa naik ke aplikasi | Studio menjadikan solusi berulang sebagai produk | Lepas dari ikatan jam | Jalur paling mungkin untuk Studio Kanvas |

Saat membaca berita bahwa sebuah pemain besar masuk ke lapisan lain, tanyakan tiga hal: apakah yang ditawarkan sama dengan yang dibayar pelanggan kami, seberapa cepat pelanggan kami bisa memakainya, dan apa yang tetap hanya bisa kami berikan. Banyak pengumuman besar tidak menyentuh pekerjaan spesifik pelanggan kecil. Sebagian lagi menghapus seluruh alasan sebuah produk ada. Bedanya baru kelihatan kalau kamu tahu persis pekerjaan apa yang dibayar.

### Contoh: kapan turun lapisan masuk akal

Studio Kanvas membayangkan menjalankan model open weight sendiri menggantikan API (ilustrasi terpisah). API berbiaya Rp 300 per tugas. Menjalankan sendiri berbiaya tetap Rp 6.000.000 per bulan (server termasuk jam perawatan) ditambah Rp 60 per tugas.

```
Impas: 300 x Q = 6.000.000 + 60 x Q
       240 x Q = 6.000.000
             Q = 25.000 tugas per bulan
```

Di bawah 25.000 tugas, API lebih murah. Di atasnya, menjalankan sendiri lebih murah, dengan syarat mutunya cukup, kapasitas server memadai, dan ada orang yang sanggup menangani gangguan pada malam hari. Kalau volume studio sekarang 4.000 tugas, API berbiaya Rp 1.200.000, sedangkan menjalankan sendiri Rp 6.240.000. Selisihnya terlalu jauh untuk dibenarkan oleh rasa "punya sendiri".

Alasan lain di luar biaya bisa tetap sah, misalnya klien yang mensyaratkan data tidak keluar dari lingkungannya. Kalau begitu, biaya tambahannya harus masuk ke harga klien tersebut, bukan ditanggung diam-diam.

## 2.11 Membaca Berita Pasar AI dengan Kepala Dingin

Berita tentang AI sering membawa angka raksasa: valuasi, investasi pusat data, pertumbuhan pendapatan. Angka itu berubah cepat, jadi cek yang terbaru dan perhatikan sumbernya. Lebih penting daripada angkanya adalah jenisnya.

| Yang diberitakan | Sebenarnya berarti | Tidak berarti |
|---|---|---|
| Valuasi | Harga yang disepakati investor atas sebagian saham | Uang di kas atau laba |
| Belanja modal | Uang yang ditanam untuk kapasitas | Permintaan pasti akan datang |
| Pendapatan tahunan berjalan | Pendapatan periode pendek dikalikan menjadi setahun | Pendapatan yang sudah diterima setahun |
| Jumlah pengguna | Orang yang pernah atau sedang memakai | Orang yang membayar |
| Komitmen kerja sama | Niat atau kontrak dengan syarat tertentu | Uang sudah berpindah |

Perhatikan juga arus yang berputar: pemasok berinvestasi pada pelanggannya, lalu pelanggan membeli dari pemasok itu. Transaksi seperti ini bisa sah, tetapi membuat permintaan terlihat lebih besar daripada permintaan dari pemakai akhir. Kembali ke prinsip di 2.1: ujung rantai adalah orang yang membayar karena mendapat manfaat.

Untuk usahamu sendiri, aturan praktisnya sederhana. Jangan mengambil keputusan yang sulit dibatalkan, seperti kontrak komputasi jangka panjang atau merekrut tim khusus, hanya karena berita besar. Ambil keputusan itu karena angka dari pelangganmu.

## 2.12 Ketergantungan Dua Arah dan Daya Tawar

Peta lapisan menunjukkan siapa menjual kepada siapa. Daya tawar menunjukkan siapa yang lebih butuh. Untuk tiap hubungan, nilai kedua sisi.

| Hubungan | Seberapa butuh kami pada mereka | Seberapa butuh mereka pada kami | Kesimpulan |
|---|---|---|---|
| Studio Kanvas dan penyedia model | Tinggi | Sangat rendah | Kami penerima harga |
| Studio Kanvas dan klien klinik utama | Tinggi kalau porsi pendapatan besar | Sedang sampai tinggi kalau sudah tertanam | Sumber kekuatan sekaligus risiko |
| Pelita Jaya dan supplier parafin | Tergantung jumlah pemasok lain | Tergantung porsi pembelian | Harus dicek, jangan diasumsikan |

Terhadap pemasok yang jauh lebih besar, negosiasi harga hampir tidak realistis. Yang bisa dilakukan adalah mengurangi ketergantungan: merancang sistem agar model bisa diganti, menyimpan data dan contoh uji di tempat sendiri, dan menghindari fitur khusus yang tidak ada padanannya kecuali manfaatnya jelas.

Terhadap pelanggan, hitung konsentrasi. Misalkan (ilustrasi terpisah) Studio Kanvas berpendapatan Rp 40.000.000 per bulan, dan Rp 24.000.000 berasal dari satu klien. Porsinya 60 persen. Kalau klien itu pergi, sisa Rp 16.000.000. Kalau biaya tetap bulanan studio Rp 28.000.000, studio langsung rugi Rp 12.000.000 per bulan. Margin kotor yang bagus pada klien tersebut tidak melindungi studio dari keadaan ini.

Tindakannya bukan menolak klien besar, melainkan menyiapkan diri: batasi porsi dalam rencana, buat cadangan kas, dan gunakan pendapatan dari klien itu untuk mencari klien kedua dan ketiga sebelum dibutuhkan.

Daya tawar juga berubah seiring waktu. Ketika sebuah aplikasi baru dipasang, klien masih mudah membatalkan. Setelah setahun, data menumpuk, karyawan terbiasa, dan alur kerja mengikuti bentuk aplikasi itu, sehingga posisi penjual menguat. Kekuatan ini perlu dipakai dengan bertanggung jawab. Mengunci klien dengan menahan datanya merusak reputasi, dan reputasi adalah aset utama studio kecil yang hidup dari rekomendasi. Tawarkan ekspor data yang jelas sejak awal, lalu menangkan perpanjangan lewat manfaat. Tuliskan juga siapa pemilik data dan hasil kerja di dalam kontrak, dan cek aturan terbaru sebelum memakainya. Sebaliknya, sebagai pembeli, tanyakan jalan keluar sebelum masuk: dalam bentuk apa datamu bisa diambil, berapa biayanya, dan berapa lama prosesnya.

## Contoh: Pelita Jaya sebagai Pembeli

Rantai nilai tidak hanya berguna bagi penjual. Pelita Jaya berada di ujung rantai sebagai **pelanggan**. Dina ingin alat baca pesanan dari chat. Pilihannya (ilustrasi terpisah, biaya per bulan):

| Pilihan | Biaya uang | Jam Dina | Catatan |
|---|---|---|---|
| Aplikasi jadi | Rp 300.000 | 2 | Cepat, kurang pas, data di pihak lain |
| Jasa Studio Kanvas | Rp 3.000.000 sekali, lalu Rp 200.000 | 3 | Disesuaikan, bergantung pada studio |
| Rakit sendiri dari API | Rp 100.000 | 12 | Murah uang, mahal waktu, bergantung pada Dina |

Kalau nilai waktu Dina Rp 75.000 per jam, biaya bulanan total: aplikasi jadi Rp 450.000, jasa (rutin) Rp 425.000, rakit sendiri Rp 1.000.000. Jasa terlihat paling murah per bulan, tetapi butuh Rp 3.000.000 di awal. Dengan selisih hanya Rp 25.000 per bulan dibanding aplikasi jadi, butuh 120 bulan untuk menutup biaya awal. Keputusan yang wajar adalah mencoba aplikasi jadi dulu, kecuali kebutuhannya benar-benar tidak terlayani.

Perhatikan bahwa jawaban "pakai yang paling murah per bulan" akan keliru di sini. Biaya awal, ketergantungan, dan siapa yang merawat harus ikut dihitung.

### Peta pemasok untuk satu produk

Sebelum meluncurkan produk, tulis tabel ketergantungan:

| Pemasok | Untuk apa | Porsi biaya | Sulit diganti? | Kalau berhenti |
|---|---|---|---|---|
| Penyedia model | Jawaban dan ekstraksi | 24% | Sedang | Ganti model, uji ulang mutu |
| Cloud | Server dan data | 10% | Sedang sampai tinggi | Pindah butuh beberapa minggu |
| Tooling | Pencarian dokumen | 6% | Rendah sampai sedang | Ganti alat |
| Tim sendiri | Pemeriksaan, dukungan | 60% | Tinggi kalau ilmu di satu orang | Dokumentasi dan pelatihan |

Baris terakhir sering terlupa. Ketergantungan pada satu orang sama nyatanya dengan ketergantungan pada penyedia model, dan situasi Pelita Jaya dengan ilmu di kepala Pak Hasan seharusnya membuatmu peka terhadapnya.

## Studi Kasus: Studio Kanvas Memilih Lapisan

Semua angka ilustrasi terpisah. Studio Kanvas (fiktif) punya tiga tawaran dalam satu bulan.

1. Sebuah koperasi ingin studio **melatih model sendiri** berbahasa daerah untuk menjawab anggota. Anggaran Rp 40.000.000.
2. Sebuah jaringan klinik ingin **aplikasi** pencatatan dan ringkasan kunjungan, dengan langganan per cabang.
3. Sebuah produsen makanan kecil ingin **pendampingan**: menata data pesanan, memilih alat AI yang sudah ada, dan melatih karyawan. Anggaran Rp 18.000.000 untuk 120 jam.

Raka tertarik pada tawaran pertama karena terdengar canggih. Bayu menjelaskan bahwa melatih model dari awal membutuhkan data, komputasi, dan keahlian jauh di atas anggaran, dan bahkan penyesuaian model yang sudah ada butuh contoh berkualitas yang belum dimiliki koperasi. Ia mengusulkan versi yang jauh lebih sederhana: model yang sudah ada ditambah retrieval dari dokumen koperasi, lalu diuji oleh pengurus untuk melihat mutu bahasa daerahnya.

Sinta menghitung tawaran ketiga: Rp 18.000.000 untuk 120 jam berarti Rp 150.000 per jam, di atas nilai jam tim. Kas masuk cepat dan studio belajar tentang pekerjaan di produsen kecil.

Untuk tawaran klinik, mereka membuat peta: biaya model dan cloud per cabang, jam pemeriksaan, siapa yang memegang data pasien, dan apa yang terjadi kalau penyedia sistem klinik yang lebih besar menambahkan fitur serupa. Data kesehatan sensitif, sehingga kewajiban perlindungan data perlu dicek pada aturan terbaru sebelum apa pun dibangun.

Keputusan mereka: menerima tawaran ketiga, mengajukan uji berbayar empat minggu untuk koperasi dengan target mutu tertulis, dan untuk klinik melakukan wawancara dulu sebelum menulis satu baris kode.

**Pertanyaan diskusi:**

1. Di lapisan mana tiap tawaran berada?
2. Mengapa "melatih model sendiri" menarik secara emosional tetapi lemah secara ekonomi di kasus ini?
3. Apa risiko yang belum dibahas tim pada tawaran ketiga?
4. Apa yang harus benar agar tawaran klinik menjadi produk yang layak?

## Kesalahan Umum

- **Menganggap lapisan bermargin tertinggi sebagai tempat terbaik untuk masuk.** Margin tinggi sering dijaga modal dan keahlian yang tidak kamu punya.
- **Mencampur nilai tambah, margin kotor, dan laba bersih.** Biaya tenaga, pemasaran, dan pengembangan belum masuk di nilai tambah.
- **Melihat persentase tanpa rupiah dan tanpa modal.** Lihat ketiganya bersama.
- **Menganggap margin hari ini permanen.** Harga, pesaing, dan bundel bisa mengubahnya cepat.
- **Melupakan jam manusia.** Di banyak produk AI, pemeriksaan dan dukungan lebih mahal daripada model.
- **Membangun apa yang sudah bisa disewa.** Waktu tim adalah modal termahal.
- **Bergantung pada satu pemasok tanpa rencana cadangan.** Atau pada satu orang di dalam tim.
- **Menyalin peta pasar dari artikel lama.** Cek yang terbaru.

## Rangkuman

- Rantai nilai AI: chip, cloud, model, tooling, aplikasi, dan jasa. Uang berasal dari pelanggan akhir yang mendapat manfaat.
- Chip dan cloud padat modal dan bergantung pada skala serta tingkat pemakaian. Model mahal dilatih dan menghadapi risiko komoditisasi per tugas. Tooling rawan dibundel. Aplikasi menanggung biaya per pemakaian. Jasa rendah modal tetapi terikat jam.
- Margin ditentukan kelangkaan, kemudahan ditiru, biaya pindah, konsentrasi lawan transaksi, dan kedekatan dengan pekerjaan pelanggan.
- Ukur persentase, rupiah, imbal hasil atas modal, dan daya tahan.
- Turun lapisan baru masuk akal kalau volume melewati titik impas atau ada syarat klien.
- Margin bisa berpindah antar lapisan. Gunakan skenario, jangan ramalan tunggal.
- Usaha kecil: bangun yang membedakan, sewa yang umum, dan jadikan jasa sumber kas sekaligus sumber pengetahuan.

## Glosarium

| Istilah | Arti |
|---|---|
| Value chain | Rantai kegiatan yang menambah nilai sampai ke pelanggan |
| Nilai tambah | Harga jual dikurangi pembelian dari pemasok di rantai |
| GPU | Prosesor yang cocok untuk banyak perhitungan paralel |
| Foundry | Pabrik yang memproduksi chip rancangan pihak lain |
| Cloud | Komputasi yang disewa lewat internet |
| Utilization | Porsi kapasitas yang benar-benar dipakai |
| API | Antarmuka untuk memanggil layanan dari program lain |
| Open weight | Model yang bobotnya bisa diunduh |
| Tooling | Alat pendukung untuk membangun dan mengoperasikan aplikasi |
| Horizontal | Produk untuk tugas umum lintas industri |
| Vertikal | Produk untuk satu industri atau pekerjaan khusus |
| Wrapper | Aplikasi tipis di atas model pihak lain |
| Margin kotor | Porsi pendapatan setelah biaya langsung melayani |
| Switching cost | Biaya pindah ke pemasok atau produk lain |
| Komoditisasi | Barang dianggap setara sehingga bersaing harga |
| Integrasi vertikal | Masuk ke lapisan pemasok atau pelanggan sendiri |

## Soal Latihan

### Bagian A: Konsep

1. Sebutkan enam lapisan rantai nilai AI dan satu hal yang dijual masing-masing.
2. Mengapa tingkat pemakaian sangat penting bagi penyedia cloud?
3. Apa beda model tertutup lewat API dengan model open weight dari sisi tanggung jawab pembeli?
4. Apa arti komoditisasi, dan mengapa jawabannya berbeda per tugas?
5. Mengapa aplikasi AI tidak boleh diasumsikan bermargin setinggi software biasa?
6. Jelaskan perbedaan persentase margin dan imbal hasil atas modal.
7. Kapan sebuah aplikasi tipis di atas model orang lain masih punya nilai?
8. Sebutkan lima pertanyaan penentu margin.

### Bagian B: Hitungan dan Penerapan

Semua angka ilustrasi terpisah.

**B1.** Sebuah mesin cloud berbiaya tetap Rp 60.000.000 per bulan, kapasitas 720 jam, harga sewa Rp 200.000 per jam. Berapa laba pada pemakaian 40 persen dan 70 persen? Berapa persen pemakaian titik impas?

**B2.** Sebuah aplikasi menjual seharga Rp 6.000.000. Ia membayar model Rp 900.000 dan cloud Rp 300.000. Penyedia model membayar cloud Rp 500.000. Cloud membayar chip Rp 400.000 (biaya yang dibebankan), pembuat chip membayar produksi Rp 100.000. Buat tabel nilai tambah dan periksa bahwa jumlahnya Rp 6.000.000.

**B3.** Lanjutan B2. Aplikasi juga memakai 18 jam tenaga senilai Rp 100.000 per jam. Berapa margin kotornya (rupiah dan persen)? Berapa margin kalau biaya model turun 50 persen? Berapa margin kalau jam tenaga turun 30 persen? Mana yang lebih berdampak?

**B4.** Usaha X: laba Rp 80 juta, modal Rp 640 juta. Usaha Y: laba Rp 36 juta, modal Rp 120 juta. Hitung imbal hasil, dan jelaskan informasi apa lagi yang dibutuhkan sebelum memilih.

**B5.** Studio Kanvas menimbang membangun aplikasi: 300 jam (Rp 100.000 per jam), 15 klien membayar Rp 600.000 per bulan, biaya langsung Rp 150.000 per klien, dukungan 30 jam per bulan. Hitung sisa bulanan setelah nilai jam dan masa balik modal. Bagaimana kalau hanya 8 klien?

**B6.** Gambar peta rantai nilai untuk satu produk AI yang kamu kenal atau bayangkan. Tandai lapisan tempat kamu berada, pemasok paling kritis, dan satu skenario yang akan merugikanmu.

### Bagian C: Kasus

**C1. "Kita latih model sendiri."** Seorang investor berkata Studio Kanvas akan jauh lebih bernilai kalau punya model sendiri. Susun jawaban: apa saja yang dibutuhkan, apa alternatif bertahapnya, dan bukti apa yang akan membuatmu berubah pikiran.

**C2. "Gratis di paket besar."** Aplikasi ringkasan rapat Studio Kanvas (fiktif) punya 30 klien. Penyedia paket kantor yang dipakai banyak klien mengumumkan fitur serupa termasuk dalam paketnya. Apa yang kamu lakukan dalam 90 hari? Sertakan siapa yang akan kamu wawancarai dan ukuran keputusannya.

## Tugas Lapangan: Peta Rantai Nilai Usahamu

Alokasikan dua minggu.

### Langkah 1: Inventaris

Tulis semua layanan dan alat digital yang dipakai software company atau usaha keluargamu: nama, fungsi, biaya per bulan, siapa pemiliknya, dan data apa yang disimpan di sana. Simpan catatan ini dengan aman dan jangan memuat kata sandi atau kunci API.

### Langkah 2: Peta

Susun enam lapisan untuk satu produk atau satu ide. Untuk tiap lapisan tulis: dibeli, disewa, atau dibangun, dan alasannya.

| Lapisan | Pemasok | Keputusan | Porsi biaya | Sulit diganti? |
|---|---|---|---|---|
| Chip | | | | |
| Cloud | | | | |
| Model | | | | |
| Tooling | | | | |
| Aplikasi | | | | |
| Jasa | | | | |

### Langkah 3: Angka per satu pelanggan

Hitung pendapatan, biaya langsung (termasuk jam), dan margin kotor untuk satu pelanggan nyata atau rencana. Tandai setiap angka: dari catatan, dari halaman harga (cek yang terbaru dan tulis tanggalnya), atau tebakan.

### Langkah 4: Wawancara

Bicara dengan dua pelanggan atau calon pelanggan. Tanyakan pekerjaan apa yang mereka bayar, apa yang mereka pakai sekarang, dan apa yang membuat mereka berpindah.

### Langkah 5: Satu halaman kesimpulan

Jawab: di lapisan mana kami bermain, mengapa pelanggan membayar kami, apa ketergantungan terbesar, dan apa satu tindakan bulan depan. Kirim ke Claude sebagai dosen untuk dinilai.

## Bacaan Lanjutan

- Chris Miller, *Chip War*. Sejarah industri semikonduktor dan rantai pasoknya.
- Carl Shapiro dan Hal Varian, *Information Rules*. Ekonomi informasi, biaya pindah, dan efek jaringan.
- Clayton Christensen dan Michael Raynor, *The Innovator's Solution*. Berisi gagasan pergeseran laba antar lapisan.
- Michael Porter, *Competitive Advantage*. Asal konsep rantai nilai.

Di Bab 3 kita turun ke satuan terkecil: biaya inferensi, token, margin kotor per tugas, dan biaya pengawasan manusia.
