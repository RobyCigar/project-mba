# Bab 1. AI untuk Pengambil Keputusan

> AIM2 Ekonomi dan Model Bisnis AI. Bab pembuka. Tidak perlu latar belakang statistik atau pemrograman tingkat lanjut. Sebagai lulusan Sistem Informasi kamu sudah punya modal, tetapi bab ini ditulis dari kursi orang yang memutuskan, bukan orang yang membuat model. Semua angka di bab ini **ilustrasi terpisah**. Pabrik Lilin Pelita Jaya dan Studio Kanvas adalah usaha fiktif. Kemampuan, harga, dan model AI berubah cepat, jadi setiap hal yang bergantung pada keadaan pasar perlu kamu cek yang terbaru.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan software berbasis aturan, machine learning, deep learning, foundation model, dan LLM dengan bahasa sehari-hari.
2. Menjelaskan secara garis besar bagaimana sebuah model belajar dari data dan mengapa hasilnya bersifat peluang, bukan kepastian.
3. Mengenali jenis pekerjaan yang cocok, cukup cocok, dan tidak cocok untuk AI.
4. Membaca tabel salah-benar sederhana, menghitung akurasi, presisi, dan recall, serta menerjemahkan kesalahan menjadi rupiah.
5. Menjelaskan mengapa pekerjaan berlangkah banyak memperbesar risiko gagal.
6. Menyusun catatan keputusan satu halaman sebelum menyetujui sebuah ide AI.

Kalau di akhir bab kamu bisa menjawab pertanyaan "tugas ini sebaiknya dikerjakan aturan biasa, model, orang, atau gabungan, dan apa yang terjadi kalau ia salah", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Alokasikan sekitar satu minggu, 8 sampai 10 jam. Baca 1.1 sampai 1.4 sekaligus untuk mendapat peta. Untuk 1.6, ambil kertas dan hitung sendiri tabelnya sebelum membaca hasilnya. Lalu buka alat AI yang kamu punya dan coba tiga pertanyaan dari bagian 1.5 sambil mencatat di mana ia tersandung. Pengalaman melihat model menjawab dengan percaya diri tetapi salah akan lebih lama menempel daripada penjelasan mana pun.

## 1.1 Mengapa Pengambil Keputusan Perlu Paham AI

Bayangkan sebuah rapat kecil di Studio Kanvas. Raka, yang memimpin studio, baru saja melihat demo sebuah asisten obrolan yang bisa menjawab pertanyaan pelanggan klinik. Demonya mulus. Raka berkata, "Kita jual ini. Klien pasti mau." Bayu, pengembangnya, ragu tetapi tidak bisa menjelaskan keraguannya dalam bahasa bisnis. Sinta bertanya, "Kalau dia salah menyebut jadwal dokter, siapa yang menanggung?" Tidak ada yang punya jawaban.

Situasi ini berulang di banyak perusahaan. Demo AI mudah dibuat menarik, karena orang yang mendemokan memilih pertanyaan yang lancar. Produk yang dipakai setiap hari harus menghadapi pertanyaan yang tidak dipilih siapa pun. Jarak antara demo dan produk yang bisa diandalkan adalah tempat sebagian besar uang dan waktu habis.

Sebagai pemilik atau penerus usaha, kamu tidak harus bisa melatih model. Kamu harus bisa melakukan empat hal:

- **Memilih masalah**: apakah ini layak diselesaikan, dan apakah AI alat yang tepat.
- **Menetapkan ambang mutu**: seberapa sering boleh salah, dan jenis salah mana yang tidak boleh terjadi.
- **Menetapkan pengaman**: siapa memeriksa, kapan harus diserahkan ke manusia, bagaimana dihentikan.
- **Menilai klaim**: ketika vendor atau anggota tim berkata "akurasinya 95 persen", kamu tahu pertanyaan lanjutannya.

Keempatnya adalah keterampilan manajemen. Kamu sudah terbiasa mendelegasikan. Perlakukan AI seperti anggota tim baru yang sangat cepat, punya pengetahuan luas, tidak pernah lelah, tetapi tidak selalu tahu kapan ia tidak tahu. Perumpamaan ini berguna sampai batas tertentu. Ia mengingatkan bahwa kamu perlu instruksi yang jelas, contoh, dan pemeriksaan. Tetapi ia juga menyesatkan kalau kamu lupa bahwa model tidak memikul tanggung jawab. Tanggung jawab tetap pada orang dan perusahaan yang memakainya.

### Contoh nyata yang layak diingat

Pada 2024, sebuah tribunal di British Columbia, Kanada, memutus perkara antara seorang penumpang dan Air Canada. Chatbot di situs maskapai memberi informasi yang keliru tentang tarif untuk perjalanan karena duka. Maskapai diminta bertanggung jawab atas informasi yang disampaikan alat di situsnya sendiri. Pelajaran manajemennya: bagi pelanggan, ucapan asistenmu adalah ucapan perusahaanmu. Bagaimana hukum Indonesia memperlakukan hal serupa perlu dicek pada aturan terbaru dan ditanyakan ke ahli.

Contoh kedua datang dari ruang sidang di Amerika Serikat. Pada 2023, dalam perkara Mata melawan Avianca, pengacara menyerahkan dokumen yang mengutip putusan-putusan yang ternyata tidak pernah ada. Kutipan itu dihasilkan alat AI dan tidak diverifikasi. Mereka dikenai sanksi. Yang gagal di sini bukan hanya alatnya, melainkan proses kerja yang tidak mewajibkan pemeriksaan.

## 1.2 Dari Aturan ke Belajar dari Data

### Software berbasis aturan

Sebagian besar software yang kamu kenal bekerja dengan **aturan** (rule-based): programmer menulis "kalau stok parafin di bawah 50 kg, tampilkan peringatan". Aturan itu jelas, bisa diaudit, murah dijalankan, dan hasilnya sama setiap kali. Kelemahannya, kamu harus bisa menuliskan aturannya. Untuk menghitung total faktur, itu mudah. Untuk menentukan apakah sebuah pesan pelanggan bernada marah, aturannya sulit ditulis, karena orang bisa marah dengan seribu cara, termasuk dengan kalimat yang sopan.

### Machine learning

**Machine learning** (ML, pembelajaran mesin) membalik caranya. Alih-alih menulis aturan, kamu memberikan contoh, dan sebuah prosedur komputer mencari pola yang menghubungkan masukan dengan keluaran. Kamu memberi 2.000 pesan yang sudah diberi label "keluhan" atau "bukan keluhan", lalu model belajar menebak label untuk pesan baru.

Beberapa istilah yang akan sering muncul:

- **Data latih** (training data): contoh yang dipakai model untuk belajar.
- **Model**: hasil belajarnya, berupa sekumpulan angka (parameter) yang mengubah masukan menjadi keluaran.
- **Pelatihan** (training): proses mencari angka-angka itu. Biasanya sekali atau berkala, dan bisa mahal.
- **Inferensi** (inference): memakai model yang sudah jadi untuk menghasilkan jawaban. Terjadi setiap kali dipakai. Biaya inferensi akan kamu bedah di Bab 3.
- **Data uji** (test data): contoh yang tidak pernah dilihat model saat latihan, untuk mengukur apakah ia benar-benar belajar atau cuma menghafal.

Menghafal tanpa memahami pola disebut **overfitting**. Murid yang menghafal kunci soal latihan akan bagus di latihan dan jatuh di ujian. Karena itu, angka kinerja yang diukur pada data latih tidak ada artinya.

### Tiga jenis tugas ML yang paling umum

| Jenis | Keluaran | Contoh Pelita Jaya (fiktif) | Contoh Studio Kanvas (fiktif) |
|---|---|---|---|
| Klasifikasi | Kategori | Lilin cacat atau lolos dari foto | Email klien mendesak atau biasa |
| Regresi atau peramalan | Angka | Perkiraan pesanan bulan depan | Perkiraan jam proyek |
| Pengelompokan | Kelompok yang belum diberi nama | Pelanggan dengan pola beli mirip | Tiket bantuan dengan tema mirip |

Dua yang pertama disebut **supervised learning** karena butuh label. Yang ketiga **unsupervised learning** karena model mencari kelompok sendiri, dan manusia yang memberi arti.

### Apa syarat agar ML layak dicoba

1. Ada pola. Kalau hasilnya acak, tidak ada yang bisa dipelajari.
2. Ada data yang cukup dan mewakili keadaan sebenarnya.
3. Aturan manual sulit ditulis atau terlalu banyak pengecualiannya.
4. Kesalahan bisa diterima atau bisa ditangkap.
5. Hasilnya dipakai untuk keputusan yang berulang, sehingga biaya membangun tertutup.

Untuk Pelita Jaya, syarat kedua sering jadi penghalang. Kalau takaran pewarna ada di kepala Pak Hasan dan hasil tiap batch tidak pernah dicatat, tidak ada model yang bisa belajar apa pun. Langkah pertama bukan AI, melainkan pencatatan. Catatan itu berguna bahkan kalau AI tidak pernah dipakai.

## 1.3 Deep Learning, Foundation Model, dan LLM

### Deep learning

**Deep learning** adalah cabang ML yang memakai jaringan saraf tiruan berlapis banyak. Namanya terinspirasi otak, tetapi jangan menganggapnya otak. Ia adalah rangkaian perhitungan yang angkanya disesuaikan sedikit demi sedikit sampai tebakannya membaik. Keunggulannya, ia bisa mengolah data mentah seperti gambar, suara, dan teks tanpa manusia harus merancang fitur satu per satu. Terobosan yang sering disebut terjadi pada 2012, ketika model jaringan saraf bernama AlexNet unggul jauh dalam kompetisi pengenalan gambar ImageNet.

### Transformer

Pada 2017, peneliti di Google menerbitkan makalah berjudul *Attention Is All You Need* yang memperkenalkan arsitektur **transformer**. Intinya, model bisa menimbang hubungan antara setiap bagian teks dengan bagian lain sekaligus. Dalam kalimat "lilin itu retak karena ia didinginkan terlalu cepat", model perlu mengaitkan "ia" dengan lilin. Arsitektur ini dan turunannya menjadi dasar kebanyakan model bahasa besar yang dikenal sekarang. Perkembangan sesudahnya cepat, cek yang terbaru.

### Foundation model

**Foundation model** (model fondasi) adalah model besar yang dilatih pada data sangat luas sehingga bisa dipakai untuk banyak tugas, lalu disesuaikan atau diberi instruksi untuk tugas tertentu. Ini mengubah ekonomi AI. Dulu, untuk setiap tugas kamu mengumpulkan data dan melatih model sendiri. Sekarang, sering kali kamu memakai model yang sudah dilatih pihak lain dan hanya menambahkan instruksi, contoh, dan datamu sendiri.

Akibatnya ada dua. Pertama, biaya memulai turun tajam, sehingga usaha dengan tiga orang bisa membangun sesuatu yang dulu butuh tim besar. Kedua, karena pesaingmu bisa memakai model yang sama, model itu sendiri jarang menjadi pembeda. Soal pembeda yang bertahan dibahas di Bab 5.

### LLM

**Large language model** (LLM, model bahasa besar) adalah foundation model yang terutama mengolah teks. Banyak yang kini juga menerima gambar atau suara (disebut **multimodal**), cek kemampuan terbaru. ChatGPT, yang dirilis OpenAI pada akhir 2022, membuat LLM dikenal luas oleh publik.

Cara kerja dasarnya: model memecah teks menjadi potongan bernama **token**, lalu berulang kali memperkirakan token berikutnya yang paling masuk akal. Bayangkan potongan kalimat "Lilin ini terbuat dari ..." dengan perkiraan peluang (angka ilustrasi terpisah):

| Kelanjutan | Peluang |
|---|---|
| parafin | 0,55 |
| lilin lebah | 0,20 |
| kedelai | 0,15 |
| bahan lain | 0,10 |

Model memilih salah satu, menambahkannya, lalu memperkirakan lagi. Karena pemilihannya bisa mengandung keacakan, pertanyaan yang sama dapat menghasilkan jawaban berbeda. Pengaturan bernama **temperature** biasanya mengatur seberapa berani model memilih selain yang paling mungkin.

Perhatikan apa yang *tidak* terjadi di sini. Model tidak membuka catatan pabrikmu untuk memeriksa bahan lilinmu. Ia menghasilkan teks yang masuk akal menurut pola. Teks yang masuk akal dan teks yang benar sering sama, tetapi tidak selalu.

### Cara memberi model informasi tentang usahamu

| Cara | Penjelasan singkat | Cocok untuk | Catatan |
|---|---|---|---|
| Prompt | Instruksi dan contoh ditulis langsung | Uji cepat, tugas sederhana | Panjang teks dibatasi context window |
| Retrieval (RAG) | Sistem mencari dokumen relevan lalu menyertakannya | Jawaban berbasis dokumen usaha | Mutu bergantung pada dokumen dan pencarian |
| Tool atau function calling | Model meminta sistem lain menjalankan sesuatu | Cek stok, hitung, buat tagihan | Perlu izin dan batas yang tegas |
| Fine-tuning | Model dilatih tambahan dengan contohmu | Gaya atau format yang sangat khusus | Butuh data bersih, perlu perawatan |

**Context window** adalah jumlah token yang bisa dipertimbangkan model dalam satu kali permintaan. **RAG** (retrieval-augmented generation) dapat mengurangi jawaban karangan karena model diberi bahan, tetapi tidak menjaminnya. Kalau dokumennya usang, jawabannya usang dengan percaya diri.

**Agent** adalah susunan di mana model diberi tujuan dan alat, lalu menjalankan beberapa langkah sendiri. Kemampuan dan keandalannya berubah cepat, cek yang terbaru. Risikonya dibahas di 1.7.

## 1.4 Apa yang AI Bisa Lakukan dengan Baik

Daftar berikut menggambarkan kekuatan umum LLM dan model sejenis. Tingkat kemampuannya berubah, jadi uji pada tugasmu sendiri.

- **Mengubah bentuk teks**: merangkum rapat, menerjemahkan, mengubah catatan kasar menjadi email rapi.
- **Menyusun draf pertama**: deskripsi produk, penawaran, kerangka artikel, kode awal.
- **Mengklasifikasi dan mengekstrak**: menarik nomor pesanan, jumlah, dan tanggal kirim dari pesan bebas.
- **Menjawab berdasarkan dokumen yang diberikan**: panduan internal, daftar harga.
- **Menjadi teman berpikir**: membuat daftar pertanyaan, mengkritik rencana, mensimulasikan keberatan pelanggan.
- **Mengenali pola pada gambar dan angka**: dengan model yang sesuai dan data yang cukup.

Pola umumnya: AI kuat ketika keluaran yang "cukup baik" bernilai, pemeriksaan hasil jauh lebih murah daripada mengerjakan dari nol, dan kesalahan sesekali tidak fatal. Gunakan tiga pertanyaan ini sebagai saringan awal:

1. Berapa lama orang mengerjakannya dari nol?
2. Berapa lama orang memeriksa hasil AI?
3. Apa yang terjadi kalau kesalahan lolos?

Kalau jawaban pertama 20 menit, kedua 2 menit, dan ketiga "malu sedikit, tinggal dikoreksi", tugas itu kandidat kuat. Kalau memeriksa sama lamanya dengan mengerjakan, keuntungannya tipis.

### Contoh penghematan (ilustrasi terpisah)

Sinta menulis 30 deskripsi produk untuk sebuah klien. Dari nol, 20 menit per deskripsi, total 600 menit atau 10 jam. Dengan AI, menyiapkan instruksi 60 menit, lalu memeriksa dan memperbaiki 5 menit per deskripsi, total 150 menit. Total 210 menit atau 3,5 jam. Hemat 6,5 jam. Hitungan ini runtuh kalau ternyata sepertiga hasil harus ditulis ulang. Sepuluh deskripsi dikali 20 menit menambah 200 menit, sehingga total 410 menit dan hemat tinggal sekitar 3 jam. Jadi angka yang harus diukur dalam uji coba adalah **tingkat pengerjaan ulang**, bukan kecepatan menghasilkan teks.

## 1.5 Apa yang AI Tidak Bisa Diandalkan

### Halusinasi

**Halusinasi** adalah keluaran yang terdengar meyakinkan tetapi salah atau dikarang: kutipan yang tidak ada, angka yang dibuat-buat, fitur produk yang tidak pernah ada. Ini konsekuensi wajar dari cara model menghasilkan teks, bukan sekadar bug yang tinggal diperbaiki. Frekuensinya berbeda antar model dan tugas, dan berubah dari waktu ke waktu.

### Pengetahuan yang usang dan tidak lengkap

Model punya batas waktu data latih. Ia tidak tahu harga parafin minggu ini, stok gudangmu, atau aturan yang baru keluar, kecuali informasi itu diberikan lewat alat atau dokumen.

### Hitungan dan logika panjang

Model bisa terlihat menghitung tetapi tersandung pada angka. Untuk hitungan penting, biarkan kode atau spreadsheet yang menghitung dan biarkan model menjelaskan atau menyiapkan rumus yang kemudian kamu periksa.

### Konsistensi

Jawaban bisa berubah antar percobaan atau antar versi model. Kalau tugasmu butuh hasil yang persis sama setiap kali, seperti menghitung upah, pakai aturan biasa.

### Konteks tersirat

Pak Hasan tahu bahwa pelanggan tertentu kalau berkata "secepatnya" sebenarnya berarti minggu depan. Model tidak tahu kecuali kamu memberitahunya. Banyak pengetahuan usaha keluarga berbentuk seperti ini.

### Sebab-akibat

Model menemukan hubungan dalam data, tetapi hubungan tidak sama dengan sebab. Kalau penjualan lilin naik bersamaan dengan musim hujan, belum tentu hujan penyebabnya. Mungkin ada pemadaman listrik, mungkin juga acara keagamaan di periode yang sama.

### Bias

Model mewarisi pola dalam data, termasuk pola yang tidak adil. Reuters melaporkan pada 2018 bahwa Amazon menghentikan alat penyaring lamaran kerja yang dikembangkan secara internal karena ternyata merugikan pelamar perempuan. Alat itu belajar dari riwayat lamaran yang didominasi laki-laki. Kalau AI kamu pakai untuk keputusan tentang orang, misalnya rekrutmen atau penilaian kredit pelanggan, pemeriksaan bias bukan pilihan tambahan.

### Keamanan instruksi

Model yang membaca teks dari luar, seperti email atau halaman web, bisa terpengaruh oleh instruksi yang diselipkan di teks itu. Ini dikenal sebagai **prompt injection**. Kalau asistenmu bisa mengirim uang, menghapus data, atau membagikan informasi, anggap semua masukan dari luar tidak dapat dipercaya dan batasi tindakannya.

### Tiga pertanyaan untuk dicoba sendiri

Buka alat AI yang kamu punya dan ajukan:

1. Pertanyaan tentang fakta usahamu yang tidak pernah kamu berikan. Lihat apakah ia mengaku tidak tahu atau mengarang.
2. Hitungan dengan beberapa langkah dan angka besar. Cocokkan dengan spreadsheet.
3. Pertanyaan yang premisnya salah, misalnya meminta penjelasan tentang produk yang kamu karang sendiri. Lihat apakah ia membantah premis.

Catat hasilnya. Jangan menyimpulkan dari satu percobaan bahwa model "bagus" atau "jelek". Simpulkan untuk jenis tugas mana ia bisa dipakai dengan pemeriksaan apa.

## 1.6 Membaca Angka Kinerja

Inilah bagian yang paling sering dilewati pengambil keputusan, padahal paling menentukan.

### Akurasi bisa menipu

Studio Kanvas membuat model yang menandai email klien sebagai "mendesak". Dari 1.000 email uji, 50 benar-benar mendesak. Model menandai 80 email, dan 40 di antaranya memang mendesak. Susun **confusion matrix** (tabel salah-benar):

| | Kenyataan mendesak | Kenyataan tidak mendesak | Total |
|---|---|---|---|
| Model: mendesak | 40 (true positive) | 40 (false positive) | 80 |
| Model: tidak mendesak | 10 (false negative) | 910 (true negative) | 920 |
| Total | 50 | 950 | 1.000 |

Tiga ukuran:

```
Akurasi  = (TP + TN) / semua          = (40 + 910) / 1.000 = 95%
Presisi  = TP / (TP + FP)             = 40 / 80            = 50%
Recall   = TP / (TP + FN)             = 40 / 50            = 80%
```

Akurasi 95 persen terdengar hebat. Sekarang bayangkan "model" malas yang tidak pernah menandai apa pun. Ia benar pada 950 email yang memang tidak mendesak, jadi akurasinya juga 95 persen, padahal ia tidak menangkap satu pun email mendesak. Ketika kejadian yang kamu cari jarang, akurasi hampir tidak memberi tahu apa-apa.

- **Presisi** menjawab: dari yang ditandai, berapa yang benar? Rendah berarti banyak alarm palsu.
- **Recall** menjawab: dari yang seharusnya ditangkap, berapa yang tertangkap? Rendah berarti banyak yang lolos.

### Terjemahkan ke rupiah

Misalkan satu email mendesak yang lolos menimbulkan kerugian rata-rata Rp 200.000 (klien kesal, kerja lembur), sedangkan satu alarm palsu hanya membuang Rp 5.000 waktu baca. Hampir semua model menyediakan **ambang** (threshold): seberapa yakin model sebelum menandai. Menurunkan ambang membuat lebih banyak ditangkap dan lebih banyak alarm palsu.

| Pengaturan | Ditandai | TP | FP | FN | Akurasi | Presisi | Recall | Biaya kesalahan |
|---|---|---|---|---|---|---|---|---|
| Tanpa model | 0 | 0 | 0 | 50 | 95,0% | tidak ada | 0% | Rp 10.000.000 |
| Ambang ketat | 30 | 27 | 3 | 23 | 97,4% | 90% | 54% | Rp 4.615.000 |
| Ambang sedang | 80 | 40 | 40 | 10 | 95,0% | 50% | 80% | Rp 2.200.000 |
| Ambang longgar | 200 | 48 | 152 | 2 | 84,6% | 24% | 96% | Rp 1.160.000 |

Cara hitung biaya: FN dikali Rp 200.000 ditambah FP dikali Rp 5.000. Untuk ambang longgar: 2 x 200.000 + 152 x 5.000 = Rp 1.160.000.

Perhatikan hasil yang mengejutkan. Pengaturan dengan akurasi **terendah** (84,6 persen) justru yang biayanya paling kecil. Pengaturan dengan akurasi tertinggi (97,4 persen) biayanya hampir empat kali lipat. Kalau vendor hanya melaporkan akurasi, kamu bisa memilih yang salah.

Ada yang belum dihitung: kalau alarm palsu terlalu banyak, orang mulai mengabaikan semua alarm. Ini **kelelahan alarm** (alert fatigue). Angka di tabel menganggap setiap tanda dibaca dengan serius. Uji asumsi itu di lapangan.

### Pertanyaan yang selalu diajukan

1. Diukur pada data apa? Apakah mirip dengan data kita?
2. Seberapa sering kejadian yang dicari muncul?
3. Berapa presisi dan recall, bukan hanya akurasi?
4. Berapa biaya tiap jenis kesalahan?
5. Bagaimana kinerja untuk kelompok yang berbeda, misalnya pesan berbahasa daerah atau penuh singkatan?

### Bandingkan dengan pembanding sederhana

Selalu minta **baseline**, yaitu cara paling sederhana yang masuk akal. Misalkan Pelita Jaya ingin meramal pesanan mingguan dalam lusin (ilustrasi terpisah):

| Minggu | Kenyataan | Model | Tebakan minggu lalu |
|---|---|---|---|
| 1 | 100 | 110 | 105 |
| 2 | 120 | 115 | 100 |
| 3 | 90 | 100 | 120 |
| 4 | 130 | 120 | 90 |

Rata-rata selisih mutlak model: (10 + 5 + 10 + 10) / 4 = 8,75 lusin. Baseline "sama seperti minggu lalu": (5 + 20 + 30 + 40) / 4 = 23,75 lusin. Di sini model jauh lebih baik. Tetapi empat minggu terlalu sedikit untuk disimpulkan, apalagi kalau ada musim ramai. Teknik peramalan dan uji statistiknya adalah urusan C05 Statistik & Analitik Bisnis.

## 1.7 Pekerjaan Berlangkah Banyak

Kalau satu langkah benar 95 persen dari waktu, itu terasa bagus. Tetapi sebuah tugas sering terdiri dari banyak langkah, misalnya: baca pesanan, cocokkan produk, cek stok, hitung harga, buat tagihan. Kalau tiap langkah harus benar dan kesalahan antar langkah dianggap tidak saling berkaitan, peluang seluruh rangkaian benar adalah hasil kali:

```
Peluang benar seluruhnya = p x p x ... x p = p^n
```

| Jumlah langkah | p = 0,95 | p = 0,99 |
|---|---|---|
| 1 | 95,0% | 99,0% |
| 3 | 85,7% | 97,0% |
| 5 | 77,4% | 95,1% |
| 10 | 59,9% | 90,4% |

Dengan 10 langkah dan 95 persen per langkah, sekitar empat dari sepuluh tugas akan punya setidaknya satu kesalahan. Kenyataan bisa lebih baik (ada kesalahan yang tidak berdampak atau bisa dikoreksi sendiri) atau lebih buruk (satu kesalahan memicu kesalahan lain). Angka ini bukan ramalan, melainkan peringatan.

Cara mengatasinya:

- Pendekkan rantai. Serahkan langkah hitung dan pencocokan pada kode biasa.
- Tambahkan titik pemeriksaan sebelum tindakan yang sulit dibatalkan.
- Mulai dari mode "usul" sebelum mode "kerjakan sendiri". Model menyusun tagihan, orang menekan kirim.
- Catat setiap langkah supaya kesalahan bisa ditelusuri.

### Tingkat otonomi

| Tingkat | Peran AI | Peran manusia | Contoh |
|---|---|---|---|
| 0 | Tidak ada | Semua | Buku pesanan manual |
| 1 | Memberi saran | Memutuskan dan mengerjakan | Daftar pertanyaan untuk pelanggan |
| 2 | Menyusun draf | Memeriksa setiap hasil | Draf balasan pesan |
| 3 | Mengerjakan kasus mudah | Memeriksa kasus ragu dan sampel | Klasifikasi email |
| 4 | Mengerjakan sendiri | Memantau dan menangani keluhan | Hanya untuk risiko sangat rendah |

Naikkan tingkat hanya setelah ada bukti dari tingkat di bawahnya. Cara mengukur dan merancang pemeriksaan dibahas lebih dalam di Bab 8.

## 1.8 Memilih Alat: Aturan, ML, LLM, atau Orang

Gunakan urutan pertanyaan berikut dari atas ke bawah.

1. Apakah masalahnya sebenarnya proses yang berantakan? Kalau ya, rapikan proses dulu.
2. Bisakah aturan sederhana atau spreadsheet menyelesaikannya? Kalau ya, pakai itu.
3. Apakah keluarannya angka atau kategori dari data terstruktur yang banyak? Pertimbangkan ML klasik.
4. Apakah masukannya bahasa bebas atau dokumen, dan keluaran "cukup baik" berguna? Pertimbangkan LLM.
5. Apakah kesalahan sekecil apa pun tidak bisa diterima dan tidak bisa diperiksa? Kerjakan oleh orang, atau pakai AI hanya sebagai pembantu.

| Tugas (ilustrasi terpisah) | Pilihan awal | Alasan |
|---|---|---|
| Peringatan stok parafin menipis | Aturan | Ambang jelas, murah, konsisten |
| Membaca pesanan dari chat menjadi baris tabel | LLM dengan pemeriksaan | Bahasa bebas, mudah diperiksa |
| Meramal permintaan musiman | Rata-rata sederhana dulu, ML kalau data cukup | Data masih sedikit |
| Menentukan takaran pewarna | Orang, dibantu catatan | Pengetahuan ada pada Pak Hasan, belum ada data |
| Balasan pertanyaan harga di chat | Daftar harga tetap, LLM menyusun kalimat | Harga tidak boleh dikarang |
| Upah karyawan | Aturan | Harus persis |

Perhatikan baris terakhir kedua. Gabungan sering menang: aturan memegang fakta yang harus persis, model memegang bahasa, orang memegang keputusan yang berisiko.

## 1.9 Memberi Instruksi seperti Seorang Manajer

Mutu keluaran LLM sangat dipengaruhi mutu permintaan. Kabar baiknya, menulis permintaan yang baik mirip dengan memberi tugas kepada karyawan baru yang pintar tetapi belum mengenal usahamu. Kamu tidak perlu mantra khusus. Kamu perlu kejelasan.

Instruksi yang baik biasanya memuat enam hal:

1. **Tujuan**: untuk apa hasilnya dipakai dan siapa pembacanya.
2. **Bahan**: dokumen, daftar harga, atau contoh yang boleh dirujuk.
3. **Batas**: apa yang tidak boleh dilakukan, misalnya menjanjikan tanggal kirim.
4. **Format keluaran**: kolom tabel, panjang, bahasa, nada.
5. **Perilaku saat ragu**: tandai sebagai "perlu dicek" dan jangan menebak.
6. **Contoh**: dua atau tiga contoh masukan beserta keluaran yang benar, termasuk satu kasus sulit.

Bandingkan dua permintaan untuk Pelita Jaya (ilustrasi terpisah).

Versi lemah:

```
Buatkan balasan untuk pelanggan ini.
```

Versi yang lebih baik:

```
Kamu membantu bagian pesanan produsen lilin.
Balas pesan pelanggan di bawah dengan sopan, maksimal 4 kalimat.
Pakai harga hanya dari daftar terlampir. Jangan menjanjikan tanggal kirim.
Kalau produk tidak ada di daftar, tulis "PERLU DICEK" lalu sebutkan alasannya.
```

Versi kedua mempersempit ruang untuk mengarang dan membuat hasilnya mudah diperiksa. Perhatikan bahwa instruksi bukan pagar yang pasti. Model bisa melanggarnya. Untuk hal yang tidak boleh salah sama sekali, seperti harga, lebih aman kalau angka diisi oleh sistem dari daftar resmi dan model hanya menulis kalimat di sekelilingnya.

### Instruksi adalah aset usaha

Instruksi yang sudah terbukti berhasil sebaiknya disimpan, diberi tanggal, dan diberi pemilik, sama seperti prosedur kerja. Simpan juga 10 sampai 20 contoh kasus beserta jawaban yang benar. Setiap kali instruksi atau model diganti, jalankan ulang contoh itu dan bandingkan. Tanpa kebiasaan ini, perbaikan di satu kasus sering merusak kasus lain tanpa ketahuan.

## 1.10 Menilai Klaim tentang AI

Kamu akan mendengar banyak klaim, dari vendor, berita, teman, bahkan tim sendiri. Gunakan tabel penerjemah berikut.

| Klaim | Pertanyaan lanjutan |
|---|---|
| "AI kami memahami bisnis Anda" | Data apa yang diberikan, dan bagaimana dibuktikan jawabannya benar? |
| "Akurasi 98 persen" | Pada data apa, untuk kejadian seberapa jarang, presisi dan recall berapa? |
| "Menghemat 80 persen waktu" | Waktu siapa, sudah termasuk memeriksa dan memperbaiki? |
| "Tidak pernah salah" | Tidak masuk akal untuk model jenis ini. Minta contoh kegagalannya |
| "Data Anda aman" | Disimpan di mana, berapa lama, dipakai melatih atau tidak, bisa dihapus? |
| "Tinggal pasang" | Siapa merapikan data, melatih pemakai, dan merawat bulan keenam? |

Vendor yang baik tidak keberatan ditanya seperti ini dan bisa menunjukkan contoh kegagalan beserta cara menanganinya. Vendor yang menghindar memberimu informasi penting tanpa sengaja.

Hal yang sama berlaku ketika kamu yang menjual. Studio Kanvas akan lebih dipercaya kalau berkata, "Pada 100 pesan uji dari klinik Anda, 8 perlu koreksi, dan keluhan selalu diteruskan ke petugas," daripada "asisten kami pintar". Klaim yang bisa diperiksa adalah klaim yang bisa dipegang.

### Rutinitas memperbarui pengetahuan

Karena bidang ini cepat berubah, jangan menghafal nama model atau harga. Hafalkan cara mengujinya. Jadwalkan satu jam setiap tiga bulan: jalankan ulang set contohmu pada model yang dipakai dan satu alternatif, catat mutu, biaya, dan waktu respons, lalu tulis tanggalnya. Catatan itu lebih berguna bagi keputusanmu daripada peringkat di internet, karena diukur pada pekerjaanmu sendiri.

## 1.11 Data: Bahan Baku yang Sering Terlupa

Banyak rencana AI gagal bukan karena modelnya, melainkan karena bahan bakunya. Sebelum membahas model, periksa data dengan lima pertanyaan.

| Pertanyaan | Tanda bahaya | Perbaikan sederhana |
|---|---|---|
| Apakah ada? | Pengetahuan hanya di kepala satu orang | Mulai mencatat hari ini dengan formulir pendek |
| Apakah lengkap? | Hanya kejadian berhasil yang dicatat | Catat juga kegagalan, retur, dan keluhan |
| Apakah konsisten? | Satu produk ditulis dengan tiga nama | Daftar kode produk baku |
| Apakah mewakili? | Hanya data bulan sepi | Kumpulkan sampai mencakup musim ramai |
| Apakah boleh dipakai? | Data milik klien atau berisi data pribadi | Minta izin tertulis, samarkan, cek aturan terbaru |

Baris kedua paling sering luput. Kalau Pelita Jaya hanya mencatat batch yang warnanya pas, tidak ada yang bisa mempelajari mengapa warna meleset, baik orang maupun model. Contoh gagal sama berharganya dengan contoh berhasil.

Formulir catatan batch bisa sesederhana ini (ilustrasi terpisah):

| Tanggal | Produk | Bahan dan supplier | Takaran pewarna | Suhu tuang | Hasil | Catatan |
|---|---|---|---|---|---|---|
| 3 Maret | Lilin merah 20 cm | Parafin, supplier A | 12 gram per 10 kg | 75 derajat | Lolos | Warna sesuai contoh |
| 4 Maret | Lilin merah 20 cm | Parafin, supplier B | 12 gram per 10 kg | 75 derajat | Ditolak | Warna pucat |

Dari dua baris saja sudah muncul pertanyaan berguna: apakah supplier berpengaruh pada warna? Itu belum membuktikan apa pun, karena sebab-akibat butuh lebih banyak pengamatan. Tetapi pertanyaannya sekarang bisa diuji. Angka takaran dan suhu di atas murni karangan untuk contoh format, bukan panduan produksi.

Perhatikan juga urutannya: pencatatan memberi manfaat pada hari pertama (penerus bisa belajar), bulan ketiga (pola mulai terlihat), dan baru setelah itu mungkin menjadi bahan untuk model. Investasi yang berguna di setiap tahap jauh lebih aman daripada investasi yang baru berguna kalau AI-nya jadi.

## Contoh: Catatan Keputusan Satu Halaman

Sebelum menyetujui sebuah ide AI, isi catatan seperti berikut. Contohnya untuk usulan "asisten pembaca pesanan" di Pelita Jaya (ilustrasi terpisah).

| Pertanyaan | Jawaban |
|---|---|
| Masalah | Pesanan lewat chat sering terlewat atau salah jumlah saat disalin |
| Pemakai | Dina dan satu karyawan bagian pesanan |
| Keluaran | Baris tabel: nama, produk, jumlah, tanggal kirim |
| Cara sekarang | Disalin manual ke buku |
| Baseline sederhana | Formulir pesanan singkat yang diisi pelanggan |
| Kesalahan terburuk | Jumlah atau tanggal salah sehingga pesanan gagal |
| Pengaman | Semua baris dikonfirmasi ke pelanggan sebelum produksi |
| Ukuran sukses | Pesanan terlewat per bulan, menit menyalin per hari |
| Data pribadi | Nama dan nomor telepon, batasi akses (cek aturan perlindungan data terbaru) |
| Batas uji | 30 hari, biaya maksimum Rp 500.000 (ilustrasi) |
| Kriteria berhenti | Koreksi lebih dari 1 dari 5 baris setelah dua minggu |

Baris "baseline sederhana" sering menghasilkan kejutan. Kalau formulir pesanan menyelesaikan 80 persen masalah, AI mungkin tidak perlu, atau cukup untuk sisanya.

Catatan ini sengaja belum menghitung pengembalian investasi. Menghitung ROI dan merancang pilot adalah isi Bab 7.

## Studi Kasus: Asisten Klinik di Studio Kanvas

Semua angka ilustrasi terpisah. Studio Kanvas (fiktif) ditawari sebuah klinik gigi untuk membuat asisten chat. Klinik ingin asisten menjawab jadwal dokter, perkiraan biaya, keluhan setelah tindakan, dan memesan janji. Klinik menerima sekitar 600 pesan per bulan. Petugas menghabiskan rata-rata 4 menit per pesan, atau 40 jam per bulan.

Raka menyukai ide ini karena bisa menjadi produk. Sinta khawatir soal nada dan reputasi klinik. Bayu mengusulkan pemisahan berdasarkan jenis pesan. Dari sampel 100 pesan, mereka mendapat sebaran berikut:

| Jenis pesan | Porsi | Kebutuhan |
|---|---|---|
| Jadwal dan lokasi | 40% | Fakta tetap |
| Pesan janji | 30% | Sambungan ke kalender |
| Perkiraan biaya | 20% | Daftar harga, banyak "tergantung" |
| Keluhan setelah tindakan | 10% | Penilaian medis |

Usulan Bayu:

- Jadwal dan lokasi: dijawab otomatis dari data klinik, model hanya menyusun kalimat.
- Pesan janji: asisten menawarkan slot dari kalender, petugas mengonfirmasi.
- Biaya: hanya memberi rentang dari daftar resmi, dengan kalimat bahwa angka final ditentukan setelah pemeriksaan.
- Keluhan: tidak dijawab asisten sama sekali. Langsung diteruskan ke petugas dengan tanda mendesak, dan pasien diberi nomor telepon klinik.

Perkiraan waktu petugas setelah perubahan: 240 pesan jadwal dengan pemeriksaan sampel 0,5 menit (120 menit), 180 pesan janji dengan konfirmasi 1,5 menit (270 menit), 120 pesan biaya dengan tinjauan 2 menit (240 menit), 60 pesan keluhan dengan 6 menit karena perlu lebih teliti (360 menit). Total 990 menit atau 16,5 jam. Turun dari 40 jam, hemat 23,5 jam.

Lalu Sinta bertanya: bagaimana kalau keluhan salah dikenali sebagai pertanyaan jadwal? Inilah kesalahan termahal. Bayu menetapkan bahwa pesan dengan kata atau nada sakit, bengkak, darah, demam, atau obat diperlakukan sebagai keluhan, ditambah model klasifikasi dengan ambang longgar. Semua pesan yang modelnya ragu masuk ke petugas. Mereka sepakat mengukur recall keluhan pada sampel berlabel oleh petugas klinik sebelum peluncuran, dan menuliskan target di kontrak uji.

**Pertanyaan diskusi:**

1. Mana bagian usulan yang sebenarnya tidak membutuhkan AI?
2. Mengapa recall lebih penting daripada presisi untuk keluhan?
3. Siapa yang menanggung kalau asisten memberi informasi salah, dan apa yang harus jelas di kontrak? (Cek aturan terbaru.)
4. Hemat 23,5 jam per bulan: apakah otomatis berarti biaya klinik turun? Jelaskan.

Petunjuk untuk nomor 4: jam yang dihemat baru bernilai uang kalau dipakai untuk hal lain yang bernilai, misalnya menelepon pasien yang belum kembali, atau kalau mengurangi lembur.

## Kesalahan Umum

- **Mulai dari alat, bukan masalah.** "Kita harus pakai AI" bukan rumusan masalah.
- **Percaya pada demo.** Demo memilih contoh. Uji pada data nyata yang berantakan, termasuk singkatan, salah ketik, dan bahasa campuran.
- **Melaporkan akurasi saja.** Minta presisi, recall, dan biaya kesalahan.
- **Menganggap model "tahu" usahamu.** Ia hanya tahu yang diberikan kepadanya.
- **Mengira tulisan lancar berarti benar.** Kefasihan bukan bukti.
- **Lupa pemeriksaan.** Proses tanpa titik verifikasi akan meloloskan kesalahan cepat atau lambat.
- **Memberi izin terlalu luas pada agent.** Batasi alat, data, dan tindakan yang boleh dilakukan.
- **Memasukkan data sensitif sembarangan.** Periksa ketentuan penyedia tentang penyimpanan dan pemakaian data (cek yang terbaru).
- **Menganggap keputusan sekali jadi.** Model, harga, dan kemampuan berubah. Jadwalkan peninjauan.

## Rangkuman

- Software aturan mengikuti instruksi yang ditulis orang. ML belajar pola dari contoh. Deep learning memakai jaringan berlapis. Foundation model serbaguna. LLM mengolah bahasa dengan memperkirakan token berikutnya.
- Keluaran model bersifat peluang. Masuk akal tidak sama dengan benar.
- AI kuat ketika keluaran cukup baik bernilai, pemeriksaan murah, dan kesalahan bisa ditoleransi atau ditangkap.
- AI lemah pada fakta yang tidak diberikan, hitungan penting, konsistensi mutlak, konteks tersirat, sebab-akibat, dan rawan bias serta manipulasi instruksi.
- Instruksi yang jelas dan set contoh tersimpan membuat hasil bisa diperiksa dan dibandingkan.
- Akurasi menipu ketika kejadian jarang. Gunakan presisi, recall, biaya kesalahan, dan baseline.
- Rantai langkah memperbanyak peluang gagal. Pendekkan, periksa, dan naikkan otonomi bertahap.
- Sering kali jawabannya gabungan: aturan untuk fakta, model untuk bahasa, orang untuk keputusan.

## Glosarium

| Istilah | Arti |
|---|---|
| Rule-based | Sistem yang mengikuti aturan yang ditulis manusia |
| Machine learning | Metode komputer belajar pola dari data |
| Deep learning | ML dengan jaringan saraf berlapis banyak |
| Foundation model | Model besar serbaguna yang bisa disesuaikan |
| LLM | Model bahasa besar |
| Token | Potongan teks yang diolah model |
| Training | Proses belajar model dari data |
| Inference | Pemakaian model untuk menghasilkan keluaran |
| Overfitting | Model menghafal data latih, lemah pada data baru |
| Halusinasi | Keluaran meyakinkan tetapi salah atau dikarang |
| Context window | Batas jumlah token yang dipertimbangkan sekali jalan |
| RAG | Mengambil dokumen relevan untuk disertakan ke model |
| Fine-tuning | Pelatihan tambahan pada model yang sudah ada |
| Agent | Model yang menjalankan beberapa langkah dengan alat |
| Presisi | Porsi tanda positif yang benar |
| Recall | Porsi kasus positif yang tertangkap |
| Baseline | Pembanding sederhana |
| Prompt injection | Instruksi terselip pada masukan yang membelokkan model |
| Human in the loop | Manusia dilibatkan untuk memeriksa atau memutuskan |

## Soal Latihan

### Bagian A: Konsep

1. Jelaskan perbedaan software berbasis aturan dan machine learning dengan satu contoh dari pabrik lilin.
2. Apa beda training dan inference? Mana yang terjadi setiap kali pengguna bertanya?
3. Mengapa LLM bisa menghasilkan jawaban yang meyakinkan tetapi salah?
4. Mengapa akurasi yang tinggi tidak cukup untuk menilai model pendeteksi kejadian langka?
5. Apa yang berubah dalam ekonomi AI karena adanya foundation model? Sebutkan satu peluang dan satu akibat buruk bagi usaha kecil.
6. Sebutkan tiga pertanyaan penyaring awal untuk menentukan apakah sebuah tugas cocok dibantu AI.
7. Mengapa RAG tidak menghilangkan halusinasi sepenuhnya?
8. Kenapa "beri AI akses penuh supaya lebih berguna" adalah nasihat yang berbahaya?

### Bagian B: Hitungan dan Penerapan

Semua angka ilustrasi terpisah.

**B1.** Sebuah model pendeteksi retak pada lilin diuji pada 2.000 lilin. Sebanyak 80 lilin memang retak. Model menandai 150 lilin, 60 di antaranya benar retak. Buat confusion matrix, lalu hitung akurasi, presisi, dan recall. Berapa akurasi kalau tidak ada lilin yang pernah ditandai?

**B2.** Lanjutan B1. Lilin retak yang lolos ke pelanggan menimbulkan kerugian Rp 150.000 per buah. Lilin baik yang salah ditandai membuang Rp 10.000 (diperiksa ulang). Hitung biaya kesalahan dengan model dan tanpa model.

**B3.** Sebuah alur pemrosesan pesanan punya 8 langkah, tiap langkah benar 97 persen dan saling bebas. Berapa peluang seluruhnya benar? Dari 200 pesanan, kira-kira berapa yang bermasalah? Berapa peluangnya kalau tiap langkah dinaikkan ke 99,5 persen?

**B4.** Ramalan empat minggu (lusin): kenyataan 50, 70, 60, 80. Model 55, 60, 70, 75. Tebakan "sama seperti minggu lalu" 45, 50, 70, 60. Hitung rata-rata selisih mutlak keduanya dan simpulkan dengan hati-hati.

**B5.** Sinta membuat 40 konten singkat. Dari nol 15 menit per konten. Dengan AI: persiapan 90 menit, periksa 4 menit per konten, dan 25 persen konten harus ditulis ulang (15 menit). Berapa waktu yang dihemat?

**B6.** Untuk lima tugas berikut, pilih aturan, ML, LLM, orang, atau gabungan, dan beri alasan satu kalimat: (a) menghitung upah borongan, (b) merangkum keluhan pelanggan, (c) menentukan apakah seorang pelamar layak diterima, (d) mengingatkan jatuh tempo tagihan, (e) memperkirakan permintaan menjelang hari raya.

### Bagian C: Kasus

**C1. "Akurasinya 99 persen."** Seorang vendor menawarkan sistem deteksi transaksi mencurigakan kepada Studio Kanvas untuk dijual ke klien. Ia hanya menyebut "akurasi 99 persen". Dari keterangan lain, transaksi mencurigakan hanya sekitar 1 dari 1.000. Jelaskan mengapa klaim itu tidak berarti, tuliskan lima pertanyaan untuk vendor, dan rancang uji kecil sebelum membeli.

**C2. "Ayah tidak perlu lagi."** Seorang kerabat menyarankan Pelita Jaya memakai AI untuk "menyimpan ilmu takaran pewarna", sehingga pengetahuan Pak Hasan tidak lagi dibutuhkan. Jelaskan apa yang keliru, apa yang bisa dilakukan sekarang, dan bagaimana kamu akan membicarakannya dengan ayahmu.

## Tugas Lapangan: Daftar Pekerjaan dan Uji Pertama

Alokasikan sekitar dua minggu. Pilih satu usaha: Pelita Jaya versi usaha keluargamu sendiri, atau software company-mu.

### Langkah 1: Daftar 15 pekerjaan berulang

| Pekerjaan | Siapa | Frekuensi per minggu | Menit per kali | Jenis keluaran | Kalau salah |
|---|---|---|---|---|---|
| | | | | | |

### Langkah 2: Saring

Untuk tiap pekerjaan, tentukan alat awal memakai urutan pertanyaan di 1.8. Tandai tiga kandidat terbaik dan satu yang **tidak** boleh diserahkan ke AI, beserta alasannya.

### Langkah 3: Uji kecil tanpa data sensitif

Ambil satu kandidat. Siapkan 20 contoh nyata yang sudah disamarkan (hapus nama, nomor telepon, alamat). Jalankan dengan alat AI yang kamu punya. Beri label tiap hasil: benar, perlu koreksi ringan, atau salah. Catat juga waktu memeriksa.

> Jangan memasukkan data pelanggan, resep, atau catatan keuangan asli ke layanan apa pun sebelum kamu membaca ketentuan penyimpanan datanya dan mendapat izin yang perlu. Cek ketentuan dan aturan terbaru.

### Langkah 4: Catatan keputusan

Isi tabel catatan keputusan satu halaman untuk kandidat itu. Akhiri dengan satu dari tiga keputusan: lanjut uji lebih besar, rapikan proses dulu, atau tidak dikerjakan. Kirim daftar, hasil uji, dan catatan keputusanmu kepada Claude sebagai dosen untuk dinilai.

## Bacaan Lanjutan

- Ajay Agrawal, Joshua Gans, dan Avi Goldfarb, *Prediction Machines*. AI dilihat sebagai turunnya biaya prediksi.
- Melanie Mitchell, *Artificial Intelligence: A Guide for Thinking Humans*. Penjelasan jernih tentang kemampuan dan batasnya.
- Ethan Mollick, *Co-Intelligence*. Cara bekerja berdampingan dengan model bahasa.

Sebagian isi buku tentang AI cepat usang, jadi baca konsepnya dan cek kemampuan terbaru dari sumber terkini. Di bab berikutnya kita melihat rantai nilai AI: siapa membuat apa, siapa membayar siapa, dan di mana margin berada.
