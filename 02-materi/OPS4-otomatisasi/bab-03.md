# Bab 3. Kapan Mengotomatisasi

> OPS4 Otomatisasi, Biaya Pabrik, dan Skala Produksi. Bab ini menjawab pertanyaan yang biasanya dijawab terlalu cepat: "perlu mesin atau tidak?" Siapkan kalkulator atau spreadsheet, stopwatch, dan buku catatan.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan mengapa urutan sederhanakan, standarkan, lalu otomatiskan lebih aman daripada langsung membeli mesin.
2. Menyederhanakan satu proses dengan pertanyaan eliminasi, gabung, urut ulang, dan permudah.
3. Menilai apakah sebuah proses cukup stabil untuk diotomatisasi.
4. Membedakan tingkat otomatisasi, dari manual penuh sampai lini terintegrasi, dan memilih tingkat yang cukup.
5. Menyaring kandidat otomatisasi dengan penilaian berbobot yang bisa dipertanggungjawabkan.
6. Menghitung titik impas volume antara beberapa tingkat otomatisasi.
7. Mengenali kapan jawaban yang benar adalah "belum" atau "tidak".

Kalau di akhir bab kamu bisa berkata kepada ayahmu, "Langkah ini yang paling layak dibantu alat, ini alasannya, ini yang harus beres dulu, dan ini yang sengaja kita biarkan manual," tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Siapkan satu sampai dua minggu. Baca 3.1 sampai 3.4 lebih dulu, lalu pilih satu proses nyata (di pabrik atau di Studio Kanvas) dan coba sederhanakan di atas kertas sebelum melanjutkan. Bagian 3.5 sampai 3.8 berisi hitungan. Kerjakan contohnya dengan tangan dulu, baru cocokkan.

Bab ini tidak membahas jenis alatnya secara rinci. Itu ada di bab 4. Bab ini juga tidak membahas payback, NPV, dan sensitivitas, karena itu ada di bab 5. Di sini kamu belajar **menyaring**: memutuskan apa yang layak dihitung lebih serius.

## 3.1 Godaan Membeli Mesin

Bayangkan seorang penjual mesin datang ke pabrik lilin. Ia menunjukkan video: mesin menuang ratusan lilin, rapi, cepat, tanpa tumpah. Orang yang menonton akan membandingkan video itu dengan karyawannya yang menuang dengan gayung, lalu merasa tertinggal. Perasaan itu wajar. Masalahnya, video tersebut tidak menjawab empat pertanyaan penting:

- Apakah menuang memang langkah yang membatasi hasil produksimu?
- Apakah takaran dan suhu yang diminta mesin sudah kamu ketahui dengan pasti?
- Siapa yang membersihkan, mengganti warna, dan memperbaikinya?
- Apa yang terjadi pada pesanan kalau mesin itu rusak pada hari Senin?

**Otomatisasi** (automation) adalah pemindahan sebagian pekerjaan, baik pekerjaan fisik maupun pengambilan keputusan sederhana, dari orang ke alat atau sistem. Perhatikan kata "sebagian". Hampir tidak ada otomatisasi yang menghapus seluruh peran orang. Yang terjadi adalah peran orang **bergeser**: dari mengerjakan menjadi menyiapkan, mengawasi, memeriksa, dan memperbaiki. Kalau pergeseran itu tidak direncanakan, mesin baru hanya memindahkan masalah.

Ada satu kalimat yang perlu kamu pegang: otomatisasi **memperbesar** apa yang sudah ada. Proses yang rapi menjadi cepat dan konsisten. Proses yang kacau menjadi kacau dengan lebih cepat dan dalam jumlah lebih banyak. Takaran pewarna yang masih "kira-kira satu sendok" tidak menjadi tepat karena dimasukkan ke mesin. Ia menjadi salah secara seragam.

Michael Hammer menulis artikel terkenal di *Harvard Business Review* tahun 1990 berjudul "Reengineering Work: Don't Automate, Obliterate". Inti pesannya: jangan memakai teknologi untuk mempercepat pekerjaan yang seharusnya tidak perlu ada. Pabrik lilin keluarga tidak perlu rekayasa ulang besar-besaran, tetapi prinsip dasarnya sama. Sebelum bertanya "bagaimana mempercepat langkah ini?", tanyakan "mengapa langkah ini ada?".

### Masalah apa yang sebenarnya dipecahkan

Otomatisasi adalah jawaban. Pastikan kamu tahu pertanyaannya. Tulis masalahnya dalam satu kalimat yang bisa diukur, misalnya:

| Kalimat kabur | Kalimat yang bisa diukur (ilustrasi) |
|---|---|
| Produksi lambat | Pesanan 2.000 batang butuh 9 hari, pelanggan minta 6 hari |
| Warna tidak konsisten | 4 dari 20 batch terakhir warnanya di luar contoh induk |
| Karyawan capek | Satu orang berdiri menjaga panci sekitar 4 jam per hari |
| Berbahaya | Lilin panas dipindahkan dengan gayung sekitar 200 kali per batch |

Masing-masing kalimat menunjuk ke solusi yang berbeda. Lambat karena cetakan kurang dipecahkan dengan cetakan. Warna tidak konsisten dipecahkan dengan resep dan timbangan. Menjaga panci dipecahkan dengan kendali suhu yang aman. Kalau masalahnya belum jelas, semua mesin terlihat seperti solusi.

## 3.2 Urutan yang Aman: Sederhanakan, Standarkan, Otomatiskan

Urutannya begini:

```
1. Pahami    : petakan proses dan ukur (OPS1 bab 4, OPS4 bab 2)
2. Sederhana : buang dan permudah langkah
3. Standar   : sepakati satu cara terbaik saat ini, tulis, latih
4. Stabil    : buktikan cara itu menghasilkan hasil yang konsisten
5. Otomatis  : pindahkan bagian yang tepat ke alat
6. Awasi     : ukur lagi, rawat, perbaiki
```

Mengapa urutannya penting? Ada tiga alasan.

**Pertama, penyederhanaan sering lebih murah daripada otomatisasi.** Memindahkan rak sumbu ke dekat meja cetakan bisa menghemat jalan kaki tanpa membeli apa pun. Kalau kamu membeli alat dulu, kamu mungkin mengotomatiskan gerakan yang sebenarnya bisa dihapus.

**Kedua, standar adalah spesifikasi mesin.** Alat butuh angka: berapa derajat, berapa gram, berapa detik, ukuran cetakan berapa. Angka itu hanya bisa datang dari cara kerja yang sudah disepakati. Tanpa standar, penjual mesin yang akan menentukan angkanya, dan ia tidak mengenal lilinmu.

**Ketiga, standar adalah cadangan.** Saat alat rusak, tim harus bisa kembali ke cara manual. Itu hanya mungkin kalau cara manualnya tertulis.

Toyota mengenal konsep **jidoka**, sering diterjemahkan sebagai "otomatisasi dengan sentuhan manusia". Akarnya adalah alat tenun buatan Sakichi Toyoda yang berhenti sendiri ketika benang putus, sehingga tidak terus menghasilkan kain cacat. Pelajarannya untuk pabrik kecil: otomatisasi yang baik bukan hanya membuat sesuatu berjalan sendiri, tetapi juga **berhenti sendiri atau memberi tanda** ketika ada yang salah.

## 3.3 Menyederhanakan dengan Empat Pertanyaan

Cara praktis menyederhanakan disebut **ECRS**: Eliminate (hapus), Combine (gabung), Rearrange (urut ulang), Simplify (permudah). Tanyakan berurutan, dari yang paling kuat dampaknya.

| Pertanyaan | Contoh di pabrik lilin |
|---|---|
| Hapus: apa akibatnya kalau langkah ini tidak dilakukan? | Memindahkan lilin jadi ke meja sementara, lalu memindahkannya lagi ke meja kemas |
| Gabung: bisakah dikerjakan bersama langkah lain? | Memeriksa cacat sambil merapikan sumbu |
| Urut ulang: apakah urutannya paling masuk akal? | Melipat kotak saat menunggu lilin dingin, bukan setelahnya |
| Permudah: bisakah dibuat lebih gampang dan sulit salah? | Pewarna sudah ditimbang per batch dalam wadah berlabel sebelum produksi |

Perhatikan urutannya. Menghapus lebih baik daripada mempermudah, karena langkah yang tidak ada tidak butuh waktu, tidak butuh alat, dan tidak bisa salah.

### Contoh: satu batch di Pelita Jaya

Pelita Jaya adalah usaha fiktif, dan semua angka berikut adalah **angka ilustrasi terpisah** untuk satu batch 200 batang. Dina mengukur waktu **kerja orang**, bukan waktu jam dinding. Lilin yang sedang mendingin memakan waktu, tetapi tidak memakan tangan siapa pun.

| No | Langkah | Menit kerja awal | Menit setelah disederhanakan dan distandarkan | Perubahan yang dilakukan |
|---|---|---|---|---|
| 1 | Timbang bahan | 12 | 12 | Tidak diubah |
| 2 | Lelehkan dan jaga panci | 30 | 18 | Termometer tetap terpasang, pengatur waktu, cek terjadwal |
| 3 | Takar pewarna dan aduk | 8 | 8 | Tidak diubah |
| 4 | Pasang sumbu di cetakan | 50 | 30 | Bilah penahan sumbu, sumbu dipotong sekaligus sebelumnya |
| 5 | Tuang | 30 | 30 | Tidak diubah |
| 6 | Tunggu dingin | 0 | 0 | Tidak ada kerja orang |
| 7 | Lepas dari cetakan | 24 | 24 | Tidak diubah |
| 8 | Rapikan dan potong sumbu | 30 | 20 | Pembatas ukuran potong di meja |
| 9 | Kemas | 40 | 34 | Kotak dilipat lebih dulu, label disusun dekat tangan |
| | **Total** | **224** | **176** | |

Penghematannya:

```
Menit dihemat per batch = 224 - 176 = 48 menit
Persentase              = 48 / 224 = 21,4%
```

Dengan 8 batch per minggu dan 48 minggu kerja per tahun:

```
Jam dibebaskan per tahun = 48 menit x 8 x 48 / 60 = 307,2 jam
```

Semua itu tanpa membeli mesin. Yang dibeli hanya termometer, pengatur waktu, bilah penahan sumbu, dan pembatas potong.

Hati-hati dengan satu hal. Jam yang dibebaskan **belum menjadi uang**. Kalau karyawan tetap digaji sama dan tidak ada tambahan pesanan, biaya tidak turun. Jam itu baru bernilai kalau dipakai untuk mengurangi lembur, menambah produksi yang benar-benar terjual, memeriksa mutu, atau merawat alat. Dengan nilai ilustrasi Rp 20.000 per jam, 307,2 jam setara Rp 6.144.000, tetapi angka itu adalah **nilai kapasitas**, bukan uang yang otomatis masuk rekening.

### Cara mendapatkan ide penyederhanaan

Kamu tidak perlu memikirkan semuanya sendiri. Karyawan yang mengerjakan langkah itu setiap hari biasanya sudah tahu bagian mana yang menyebalkan. Tanyakan dengan kalimat terbuka: "Bagian mana yang paling sering membuatmu mengulang?" atau "Kalau boleh mengubah satu hal di meja ini, apa?" Jangan bertanya "Kenapa kamu kerjanya begini?", karena terdengar seperti tuduhan. Cara mengajak karyawan lama dalam perubahan dibahas lebih dalam di bab 9.

## 3.4 Apakah Prosesnya Sudah Siap?

Alat tidak bisa menebak. Sebelum mengotomatisasi satu langkah, periksa lima syarat kesiapan. Ini daftar periksa praktis, bukan standar industri.

| Syarat | Pertanyaan uji | Tanda belum siap |
|---|---|---|
| Terdefinisi | Apakah langkah dan angkanya tertulis? | "Tergantung perasaan", "Bapak yang tahu" |
| Berulang | Apakah cukup sering dilakukan dengan cara yang sama? | Sebulan sekali, tiap kali beda |
| Stabil | Apakah hasilnya konsisten tanpa alat baru? | Sering diulang, sebab cacat belum diketahui |
| Masukan konsisten | Apakah bahan dan wadah seragam? | Ukuran cetakan campur, pemasok sering berganti tanpa uji |
| Ada penanggung jawab | Siapa yang merawat dan memperbaiki? | "Nanti juga bisa sendiri" |

**Stabil** artinya hasilnya bervariasi dalam batas yang wajar dan bisa diperkirakan. Cara menilainya dengan control chart ada di OPS2 bab 4. Untuk penyaringan awal, cukup lihat catatan batch terakhir.

Contoh angka ilustrasi: dari 20 batch lilin merah terakhir, 4 batch warnanya di luar contoh induk.

```
Proporsi batch bermasalah = 4 / 20 = 20%
```

Satu dari lima batch bermasalah. Kalau sekarang dibeli alat takar pewarna otomatis, pertanyaannya: apakah penyebab 20% itu memang takaran? Bisa jadi penyebabnya suhu saat pewarna dimasukkan, pewarna dari pemasok yang berbeda, pengadukan yang kurang, atau panci yang masih menyisakan warna sebelumnya. Alat takar hanya menyelesaikan satu dari empat kemungkinan itu. Cari akar masalahnya dulu (OPS2 bab 5).

### Uji "bisakah diajarkan dalam selembar kertas"

Ada tes sederhana. Berikan lembar SOP kepada orang yang belum pernah mengerjakan langkah tersebut, dengan pendampingan untuk bagian berbahaya. Kalau ia bisa menghasilkan lilin yang lolos, proses itu cukup terdefinisi. Kalau ia terus bertanya "lalu kalau begini bagaimana?", masih ada pengetahuan yang belum keluar dari kepala orang. Mesin tidak bisa bertanya.

## 3.5 Tingkat Otomatisasi

Banyak orang membayangkan hanya dua pilihan: manual atau otomatis. Kenyataannya ada tangga. Skala berikut adalah alat bantu berpikir yang dipakai di bab ini, bukan standar resmi.

| Tingkat | Nama | Siapa yang mengerjakan | Contoh di pabrik lilin |
|---|---|---|---|
| 0 | Manual penuh | Orang, dengan alat umum | Menuang dengan gayung, takaran dikira |
| 1 | Manual dibantu alat bantu | Orang, alat memandu atau menahan | Bilah penahan sumbu, pembatas potong, timbangan digital |
| 2 | Bertenaga, dijalankan orang | Alat menyediakan tenaga, orang mengendalikan | Pengaduk bermotor, panci dengan keran tuang |
| 3 | Satu fungsi otomatis | Alat mengatur satu hal, orang mengawasi | Pemanas yang menjaga suhu pada rentang tertentu |
| 4 | Siklus otomatis | Alat menjalankan urutan, orang mengisi dan membongkar | Mesin takar-tuang yang mengisi satu deret cetakan |
| 5 | Lini terintegrasi | Beberapa siklus tersambung | Lini cetak, dingin, lepas, dan kemas berurutan |

Dua pengamatan.

**Tingkat tidak harus seragam.** Pabrik yang sehat bisa punya pemanas di tingkat 3, pemasangan sumbu di tingkat 1, dan pengemasan di tingkat 0. Pilih per langkah, bukan per pabrik.

**Naik satu tingkat biasanya cukup.** Lompatan dari tingkat 0 ke tingkat 4 mengubah segalanya sekaligus: keterampilan, perawatan, tata letak, dan risiko. Naik bertahap memberi waktu untuk belajar.

### Apa yang diotomatisasi: tangan atau keputusan

Raja Parasuraman, Thomas Sheridan, dan Christopher Wickens (2000) membagi fungsi yang bisa diotomatisasi menjadi empat kelompok. Dengan bahasa sederhana:

| Fungsi | Arti | Contoh |
|---|---|---|
| Mengumpulkan informasi | Mengukur dan menampilkan | Sensor suhu dengan layar |
| Menganalisis | Membandingkan dan menghitung | Sistem menandai suhu di luar rentang |
| Memutuskan | Memilih tindakan | Sistem memutuskan pemanas mati |
| Bertindak | Melakukan tindakan | Pemanas benar-benar mati |

Kamu bisa mengotomatisasi satu fungsi tanpa yang lain. Sensor dan alarm (dua fungsi pertama) jauh lebih sederhana daripada sistem yang memutuskan dan bertindak sendiri, dan sering sudah memberi sebagian besar manfaatnya. Untuk tim kecil, urutan yang masuk akal: ukur dulu, lalu beri peringatan, baru biarkan alat bertindak.

Satu pengecualian penting: untuk **pengaman**, misalnya pemutus panas berlebih, justru kamu ingin alat bertindak sendiri tanpa menunggu orang. Ini dibahas di bab 4.

### Otomatisasi tetap, terprogram, dan luwes

Mikell Groover, penulis buku teks tentang sistem produksi, membedakan tiga jenis otomatisasi:

- **Tetap** (fixed automation): urutan sudah dikunci dalam rancangan alat. Murah per unit pada volume besar, sulit diubah.
- **Terprogram** (programmable automation): urutan bisa diganti lewat program, tetapi ganti produk butuh waktu. Cocok untuk batch.
- **Luwes** (flexible automation): ganti produk hampir tanpa waktu henti. Umumnya paling mahal dan rumit.

Pabrik lilin dengan banyak warna dan ukuran perlu hati-hati dengan otomatisasi tetap. Mesin yang hebat untuk satu ukuran cetakan bisa menjadi beban kalau pelanggan minta ukuran lain.

## 3.6 Memilih Kandidat: Bottleneck Dulu

Tidak semua langkah sama pentingnya. **Bottleneck** adalah langkah atau sumber daya dengan kapasitas paling kecil, sehingga menentukan hasil seluruh proses (C07 bab 3 dan OPS4 bab 2). Mempercepat langkah yang bukan bottleneck tidak menambah hasil. Ia hanya menambah tumpukan setengah jadi di depan bottleneck.

Angka ilustrasi terpisah untuk Pelita Jaya, dengan batch 200 batang dan satu set 200 cetakan:

| Sumber daya | Waktu per 200 batang | Kapasitas per jam |
|---|---|---|
| Pasang sumbu (awal) | 50 menit | 200 / 50 x 60 = 240 batang |
| Pasang sumbu (dengan bilah) | 30 menit | 400 batang |
| Cetakan: tuang 30 + dingin 120 + lepas 24 | 174 menit per siklus | 200 / 174 x 60 = sekitar 69 batang |

Cetakan adalah bottleneck. Mesin pemasang sumbu yang sepuluh kali lebih cepat tidak akan menambah satu batang pun per hari, karena cetakan baru kosong setelah 174 menit. Kalau tujuannya menambah hasil, jawabannya ada di cetakan: menambah set cetakan, atau memperpendek pendinginan dengan cara yang tidak merusak mutu (diuji dalam batch kecil, karena pendinginan terlalu cepat bisa memengaruhi permukaan lilin).

Lalu mengapa bilah sumbu di 3.3 tetap berguna? Karena tujuannya berbeda: mengurangi jam kerja dan kelelahan. Itu manfaat yang sah, asalkan kamu tidak menyebutnya "menambah kapasitas". Selalu tanyakan: manfaat ini untuk **hasil**, **biaya**, **mutu**, atau **keselamatan**?

### Empat alasan mengotomatisasi

1. **Keselamatan.** Pekerjaan berbahaya: memindahkan cairan panas, mengangkat beban berat, menghirup uap. Ini bisa layak walaupun hitungan uangnya tipis.
2. **Mutu.** Pekerjaan yang menuntut ketelitian dan mudah salah karena lelah.
3. **Kapasitas.** Langkah bottleneck yang membatasi pesanan yang nyata.
4. **Biaya.** Pekerjaan berulang bervolume besar sehingga biaya per unit turun.

Urutan itu disengaja. Argumen biaya paling sering dipakai penjual, padahal pada volume kecil argumen itulah yang paling lemah.

## 3.7 Menyaring Kandidat dengan Skor Berbobot

Kalau ada beberapa kandidat, gunakan tabel skor. Manfaatnya bukan angka akhirnya, melainkan memaksa semua orang menyebutkan alasan.

Kandidat di Pelita Jaya (ilustrasi):

- A: alat pemasang sumbu
- B: pemanas dengan kendali suhu
- C: alat takar pewarna otomatis
- D: mesin kemas

Kriteria dan bobot, ditetapkan **sebelum** memberi skor, supaya bobot tidak diutak-atik demi kandidat favorit:

| Kriteria | Bobot | Skor 5 berarti |
|---|---|---|
| Keselamatan | 30% | Mengurangi bahaya serius |
| Mutu | 25% | Mengurangi cacat yang sudah terbukti |
| Waktu dan tenaga | 20% | Banyak jam dibebaskan |
| Kesiapan proses | 15% | Lima syarat 3.4 terpenuhi |
| Kemudahan dikuasai | 10% | Bisa dirawat tim sendiri |

Skor 1 sampai 5:

| Kriteria | A | B | C | D |
|---|---|---|---|---|
| Keselamatan | 1 | 5 | 1 | 1 |
| Mutu | 3 | 4 | 4 | 2 |
| Waktu dan tenaga | 5 | 3 | 1 | 4 |
| Kesiapan proses | 4 | 4 | 2 | 2 |
| Kemudahan dikuasai | 5 | 3 | 2 | 2 |
| **Skor berbobot** | **3,15** | **4,00** | **2,00** | **2,10** |

Cara menghitung skor B:

```
0,30 x 5 + 0,25 x 4 + 0,20 x 3 + 0,15 x 4 + 0,10 x 3
= 1,50 + 1,00 + 0,60 + 0,60 + 0,30
= 4,00
```

Pemanas terkendali unggul karena menyentuh keselamatan dan mutu. Alat pemasang sumbu di urutan kedua: murah dan cepat terasa, cocok jadi langkah awal yang membangun kepercayaan. Takaran otomatis dan mesin kemas ditunda.

### Uji kepekaan sederhana

Ubah bobot, lihat apakah pemenangnya berubah. Misalnya keselamatan turun menjadi 15% dan waktu naik menjadi 35%. B menjadi 3,70 dan A menjadi 3,75. Urutan teratas berubah tipis. Artinya A dan B sama-sama kandidat kuat, dan keputusannya bergantung pada seberapa berat kalian menimbang keselamatan. Itu percakapan yang perlu dilakukan terbuka, bukan disembunyikan di dalam angka. Menurut pandangan bab ini, untuk pekerjaan dengan cairan panas, keselamatan pantas diberi bobot besar.

### Syarat gugur

Beberapa hal tidak boleh ditebus dengan skor tinggi di tempat lain. Tetapkan **syarat gugur**, misalnya: menambah risiko kebakaran yang tidak bisa dikendalikan, tidak ada yang bisa memperbaiki dalam waktu wajar, atau pabrik berhenti total kalau alat mati tanpa cara manual cadangan. Kandidat yang kena syarat gugur dicoret, berapa pun skornya.

## 3.8 Titik Impas Volume

Setiap tingkat otomatisasi punya campuran biaya yang berbeda. Umumnya, makin otomatis, **biaya tetap** (tidak bergantung jumlah produksi) makin besar, dan **biaya variabel** per unit makin kecil. C02 sudah membahas perilaku biaya ini.

Misalkan untuk satu langkah saja (ilustrasi terpisah, biaya tetap tahunan sudah termasuk perawatan dan perkiraan pemakaian alat):

| Pilihan | Biaya tetap per tahun | Biaya variabel per batang |
|---|---|---|
| Manual | Rp 0 | Rp 600 |
| Alat bantu mekanis | Rp 900.000 | Rp 350 |
| Mesin | Rp 24.000.000 | Rp 100 |

Titik impas antara dua pilihan:

```
Volume impas = selisih biaya tetap / selisih biaya variabel
```

Manual dan alat bantu:

```
900.000 / (600 - 350) = 3.600 batang per tahun
```

Alat bantu dan mesin:

```
(24.000.000 - 900.000) / (350 - 100) = 92.400 batang per tahun
```

Volume Pelita Jaya dalam ilustrasi ini 200 batang x 8 batch x 48 minggu = 76.800 batang per tahun.

| Pilihan | Total biaya pada 76.800 batang | Total biaya pada 120.000 batang |
|---|---|---|
| Manual | Rp 46.080.000 | Rp 72.000.000 |
| Alat bantu | Rp 27.780.000 | Rp 42.900.000 |
| Mesin | Rp 31.680.000 | Rp 36.000.000 |

Pada volume sekarang, alat bantu paling murah. Mesin baru menang kalau volume melewati 92.400 batang dan volume itu benar-benar terjual serta bertahan. Pertanyaan yang tepat bukan "mesin lebih murah atau tidak?", melainkan "pada volume berapa, dan seberapa yakin kita volume itu datang?"

Hitungan ini belum memperhitungkan nilai waktu uang, nilai sisa alat, pajak, dan ketidakpastian. Semua itu dibahas di bab 5. Titik impas cukup untuk menyaring mana yang layak dianalisis lebih jauh.

## 3.9 Kapan Jawabannya "Belum" atau "Tidak"

Menunda bukan berarti ketinggalan zaman. Jawab "belum" kalau:

- Resep, takaran, atau suhu masih berubah-ubah.
- Penyebab cacat belum diketahui.
- Volume belum pasti, misalnya bergantung pada satu pelanggan besar.
- Produk sering berganti bentuk atau ukuran.
- Tidak ada yang bisa merawat, dan teknisi jauh.
- Kas sedang ketat, sementara modal kerja untuk bahan lebih mendesak.

Lisanne Bainbridge menulis makalah berjudul "Ironies of Automation" (1983). Salah satu gagasan pokoknya: ketika pekerjaan rutin diambil alih alat, orang tetap diharapkan turun tangan saat alat gagal, padahal keterampilannya sudah jarang dipakai. Di pabrik lilin, kalau karyawan bertahun-tahun tidak pernah menuang manual, hari ketika mesin rusak akan menjadi hari yang kacau. Karena itu latihan cara manual perlu dijadwalkan.

### Contoh perusahaan: Tesla

Pada 2018, saat Tesla berusaha menaikkan produksi Model 3, Elon Musk secara terbuka mengakui bahwa otomatisasi berlebihan di pabriknya adalah kesalahan dan bahwa peran manusia sebelumnya diremehkan. Sebagian langkah kemudian dikerjakan kembali oleh orang. Ini pelajaran yang berguna: perusahaan dengan modal dan insinyur yang jauh lebih banyak daripada pabrik keluarga pun bisa mengotomatisasi terlalu banyak, terlalu cepat.

### Otomatisasi di Studio Kanvas

Prinsip yang sama berlaku untuk pekerjaan digital. Studio Kanvas (fiktif) ingin mengotomatisasi laporan mingguan ke klien. Urutannya:

1. Hapus: ternyata separuh grafik tidak pernah dibaca klien.
2. Gabung: data dari dua lembar disatukan menjadi satu sumber.
3. Standarkan: definisi "pengunjung aktif" disepakati dan ditulis.
4. Stabilkan: tiga minggu dibuat manual dengan format baru tanpa komplain.
5. Otomatiskan: skrip mengambil data dan membuat draf, tetapi orang tetap memeriksa sebelum dikirim.

Kalau dibalik, tim akan menghabiskan waktu menulis skrip untuk grafik yang tidak diperlukan, dan angka yang salah definisi akan terkirim otomatis setiap Senin.

## 3.10 Menulis Keputusan Satu Halaman

Sebelum membeli atau merakit apa pun, isi lembar berikut. Lembar ini menjadi bahan bab 5 dan bab 10.

| Bagian | Isi (contoh ilustrasi) |
|---|---|
| Masalah terukur | Menjaga panci memakan 30 menit per batch dan suhu tidak tercatat |
| Akar masalah | Tidak ada kendali suhu dan tidak ada batas tertulis |
| Sudah disederhanakan? | Termometer tetap, pengatur waktu, cek terjadwal |
| Standar saat ini | Rentang suhu leleh dan tuang tertulis, disetujui Pak Hasan |
| Tingkat yang diusulkan | Dari tingkat 1 ke tingkat 3, khusus pemanasan |
| Manfaat utama | Keselamatan dan mutu |
| Syarat gugur | Harus ada pemutus panas berlebih yang terpisah |
| Cadangan manual | SOP lama tetap berlaku dan dilatih tiap tiga bulan |
| Ukuran berhasil | Suhu tuang dalam rentang di semua batch selama 4 minggu |
| Penanggung jawab | Satu nama, bukan "tim" |
| Keputusan | Lanjut ke analisis, tunda, atau tolak |

Kolom "ukuran berhasil" sering dilewati. Tanpa itu, setelah alat datang, semua orang akan bilang "kayaknya bagus", dan kamu tidak pernah tahu.

### Berbicara dengan pendiri

Ayahmu mungkin melihat usulan alat sebagai penilaian bahwa caranya selama ini salah. Mulai dari pengetahuannya: "Bapak bisa tahu suhu pas dari tampilan permukaan. Kalau kita pasang termometer dan mencatat angkanya saat Bapak bilang pas, orang lain bisa belajar dari Bapak." Alat diposisikan sebagai cara menyimpan keahliannya. Kalau ia menolak, tanyakan apa yang ia khawatirkan. Sering kali jawabannya adalah informasi yang kamu butuhkan: pernah ada alat yang rusak, takut karyawan lengah, atau kas sedang tidak longgar.

## 3.11 Beban Baru yang Ikut Datang

Setiap alat membawa pekerjaan baru. Kalau pekerjaan ini tidak ditulis di awal, ia akan muncul sebagai kejutan, biasanya pada minggu yang paling sibuk. Sebelum memutuskan, isi daftar berikut untuk tiap kandidat.

| Beban baru | Pertanyaan | Contoh di pabrik lilin |
|---|---|---|
| Persiapan | Berapa lama sampai alat siap dipakai tiap pagi? | Pemanasan awal, pemeriksaan sensor |
| Ganti produk | Apa yang harus dibongkar atau dibersihkan saat ganti warna? | Sisa lilin merah di keran dan pipa |
| Pembersihan | Siapa membersihkan, kapan, dengan apa? | Sisa yang membeku menyumbat saluran |
| Perawatan | Komponen apa yang aus? | Segel, pemanas, sensor |
| Suku cadang | Bisa dibeli di mana dan berapa lama datangnya? | Cek pemasok dan harga terbaru |
| Keterampilan | Apa yang harus dipelajari operator? | Mengatur suhu, membaca tanda gangguan |
| Utilitas | Apakah daya listrik dan ruangnya cukup? | Daya terpasang perlu diperiksa teknisi |
| Gangguan | Apa yang dilakukan saat mati listrik di tengah siklus? | Lilin membeku di dalam alat |

Baris ganti warna sering paling menentukan. Misalkan sebuah alat tuang menghemat 0,1 menit per batang dibanding gayung, tetapi tiap ganti warna butuh 45 menit pembersihan (ilustrasi terpisah). Berapa batang minimum per warna agar alat itu menghemat waktu?

```
Batang minimum = waktu ganti / penghematan per batang = 45 / 0,1 = 450 batang
```

Kalau pesanan per warna biasanya 200 batang, alat itu justru memperlambat. Pilihannya: menggabungkan jadwal produksi per warna (dengan risiko stok bertambah), meminta rancangan yang lebih mudah dibersihkan, atau tidak membelinya.

Perhatikan juga biaya **belajar**. Pada minggu-minggu pertama, hasil biasanya turun sebelum naik, karena orang masih menyesuaikan diri. Jangan menjadwalkan pemasangan alat tepat sebelum musim ramai.

## 3.12 Setelah Alat Terpasang

Keputusan mengotomatisasi belum selesai saat alat menyala. Sediakan masa percobaan, misalnya empat minggu (ilustrasi), dengan cara lama tetap bisa dipakai. Selama masa itu catat empat hal tiap hari: hasil bagus, cacat, menit berhenti beserta sebabnya, dan setiap kali operator harus "mengakali" alat.

Butir terakhir paling berharga. Kalau operator menahan tombol dengan isolasi, memindahkan sensor, atau mematikan alarm karena terlalu sering berbunyi, itu bukan sekadar pelanggaran. Itu tanda bahwa rancangan, batas, atau pelatihannya belum cocok. Selidiki tanpa mencari kambing hitam, dan perlakukan pengaman yang dimatikan sebagai keadaan yang harus segera dihentikan.

Di akhir masa percobaan, bandingkan hasil dengan baris "ukuran berhasil" di lembar keputusan. Ada tiga hasil yang sah: diteruskan dan SOP diperbarui, diperbaiki lalu diuji lagi, atau dihentikan. Menghentikan alat yang tidak bekerja bukan kegagalan pribadi. Uang yang sudah keluar tidak kembali dengan terus memaksakan pemakaiannya. Di C04 gagasan ini dikenal sebagai biaya hangus (sunk cost).

Terakhir, perbarui dokumen: SOP, kartu alat (OPS1 bab 7), daftar bahaya (OPS1 bab 8), dan matriks keterampilan (OPS1 bab 10). Alat yang tidak masuk ke dokumen akan menjadi pengetahuan tacit baru, hanya kali ini pemiliknya adalah operator yang paling sering memegangnya.

## Contoh Terpandu: Dari Keluhan ke Keputusan

Semua angka ilustrasi terpisah. Keluhan awal datang dari karyawan: "Capek jaga panci."

**Langkah 1. Ubah keluhan menjadi ukuran.** Dina mengamati lima batch. Operator memeriksa panci kira-kira setiap tiga menit dan berdiri di dekatnya hampir sepanjang pelelehan. Waktu kerja yang tersita 30 menit per batch, dan suhu tidak pernah dicatat.

**Langkah 2. Cari sebabnya.** Ditanya mengapa harus sering dilihat, operator menjawab bahwa panci pernah kepanasan dan berasap. Jadi masalahnya bukan kemalasan atau kebiasaan. Tidak ada cara mengetahui suhu kecuali dengan melihat, dan tidak ada yang akan menghentikan pemanasan kalau lupa.

**Langkah 3. Sederhanakan.** Termometer dipasang tetap dengan angka yang terbaca dari tempat menyiapkan sumbu. Meja sumbu digeser mendekat, dengan jarak aman dari sumber panas. Pengatur waktu berbunyi pada jadwal cek.

**Langkah 4. Standarkan.** Bersama Pak Hasan, rentang suhu dicatat selama sepuluh batch. Rentang itu ditulis di lembar SOP, lengkap dengan tindakan kalau suhu melewati batas.

**Langkah 5. Ukur lagi.** Waktu kerja turun dari 30 menjadi 18 menit. Semua batch punya catatan suhu.

```
Penghematan per tahun = (30 - 18) menit x 8 batch x 48 minggu / 60 = 76,8 jam
```

**Langkah 6. Tanyakan apakah masih perlu otomatisasi.** Masalah tenaga sudah berkurang. Yang tersisa adalah risiko: kalau operator terpanggil pergi, tidak ada yang menghentikan panas. Jadi alasan memasang kendali suhu sekarang adalah **keselamatan dan mutu**, bukan penghematan jam. Ini penting saat menulis proposal. Kalau kamu menjualnya sebagai penghemat biaya, angkanya akan terlihat lemah dan proposal yang sebenarnya perlu bisa ditolak.

**Langkah 7. Tetapkan batasnya.** Alat kendali suhu tidak menghapus aturan bahwa pemanasan tidak boleh ditinggal. Jadwal cek boleh lebih jarang hanya setelah pengaman diuji dan disepakati, dan orang tetap berada di area kerja.

Contoh ini menunjukkan sesuatu yang sering terjadi: setelah disederhanakan, alasan untuk mengotomatisasi tidak hilang, tetapi berubah. Alasan yang tepat menghasilkan spesifikasi yang tepat. Proposal untuk "menghemat tenaga" mungkin memilih alat termurah. Proposal untuk "mencegah panas berlebih" akan meminta pengaman terpisah, sensor yang diletakkan benar, dan cara menguji keduanya.

## Pertanyaan yang Sering Muncul

**"Bukankah pabrik yang tidak otomatis akan kalah bersaing?"** Belum tentu. Pelanggan membayar mutu, ketepatan kirim, variasi, dan harga. Pabrik kecil yang luwes, bisa melayani warna khusus dengan jumlah sedikit, punya keunggulan yang mungkin hilang kalau terkunci pada mesin volume besar. Yang berbahaya adalah tidak tahu biaya dan kapasitas sendiri.

**"Alatnya murah, mengapa perlu analisis?"** Analisisnya cukup sebanding dengan taruhannya. Untuk pembatas potong dari kayu, coba saja dan ukur. Untuk apa pun yang menyentuh panas, listrik, atau uang besar, isi lembar keputusan. Harga murah tidak berarti risikonya murah.

**"Bagaimana kalau operator takut kehilangan pekerjaan?"** Jawab dengan jujur. Tentukan sebelumnya jam yang dibebaskan akan dipakai untuk apa, lalu sampaikan. Jangan menjanjikan hal yang tidak bisa kamu jamin. Bab 9 membahasnya lebih lengkap.

**"Penjual menjamin balik modal dalam enam bulan."** Minta hitungannya beserta asumsinya: berapa volume, berapa hari kerja, berapa waktu ganti produk, berapa tingkat cacat. Ganti dengan angkamu sendiri. Bab 5 memberi alatnya.

**"Kalau ragu, boleh coba dulu?"** Itu pilihan yang bagus bila bisa: sewa, pinjam, atau minta demonstrasi dengan bahan dan cetakanmu sendiri. Demonstrasi dengan bahan penjual hanya membuktikan alat itu cocok untuk bahan penjual.

## Studi Kasus: Tawaran Mesin Cetak

Semua nama dan angka fiktif dan ilustrasi.

Seorang penjual menawarkan mesin cetak lilin otomatis kepada Pak Hasan dengan klaim "hasil empat kali lipat". Dina diminta memberi pendapat dalam satu minggu. Catatan yang ia punya:

- Pesanan rata-rata 1.600 batang per minggu. Kapasitas praktis saat ini sekitar 1.700.
- Menjelang akhir tahun pesanan naik menjadi sekitar 2.400 batang per minggu selama enam minggu.
- Lilin dibuat dalam enam warna dan tiga ukuran.
- Mesin yang ditawarkan hanya untuk satu ukuran. Ganti warna butuh pembersihan sekitar satu jam menurut penjual.
- Bottleneck saat ini adalah cetakan dan pendinginan.
- Tidak ada teknisi mesin itu di kota mereka.
- 4 dari 20 batch terakhir bermasalah warna, penyebab belum jelas.

Dina tidak menjawab "ya" atau "tidak" lebih dulu. Ia memeriksa urutannya.

**Masalah.** Di luar musim ramai, kapasitas cukup. Masalah kapasitas hanya ada sekitar enam minggu: 2.400 dikurangi 1.700, yaitu 700 batang per minggu, total sekitar 4.200 batang.

**Sederhanakan.** Tambahan satu set cetakan menyasar bottleneck langsung. Memproduksi stok warna yang laris beberapa minggu sebelum musim ramai juga menambah kemampuan memenuhi pesanan, dengan syarat modal kerja dan tempat simpan cukup.

**Kesiapan.** Warna belum stabil. Mesin tidak akan memperbaiki penyebab yang belum diketahui.

**Keluwesan.** Mesin untuk satu ukuran hanya melayani sebagian produk. Enam warna berarti banyak waktu pembersihan.

**Risiko.** Tanpa teknisi, kerusakan di musim ramai bisa menghentikan produksi.

Rekomendasi Dina: tunda mesin. Tambah cetakan untuk ukuran terlaris, mulai buat stok musim ramai lebih awal, selidiki masalah warna, pasang pemanas terkendali untuk keselamatan, lalu tinjau lagi setahun kemudian dengan data volume yang nyata. Ia juga meminta penjual menunjukkan mesin berjalan di pelanggan lain dengan bahan mirip.

Pak Hasan bertanya, "Kalau pesaing beli duluan?" Dina menjawab bahwa ia akan memantau volume dan permintaan pelanggan setiap bulan, dan menetapkan pemicu: kalau pesanan rutin di luar musim bertahan di atas angka yang disepakati selama enam bulan, keputusan dibuka kembali. Menunda dengan pemicu yang jelas berbeda dengan menunda tanpa rencana.

Pertanyaan untuk kamu: informasi apa yang masih perlu Dina cari, dan apa yang bisa mengubah rekomendasinya?

## Kesalahan Umum

- **Mulai dari mesin, bukan dari masalah.** Mesin menarik perhatian, masalahnya jadi dicari belakangan.
- **Mengotomatisasi proses yang belum stabil.** Cacat diproduksi lebih cepat.
- **Mempercepat langkah yang bukan bottleneck.** Tumpukan setengah jadi bertambah, hasil tidak.
- **Menghitung jam yang dihemat sebagai uang kas.** Jam baru bernilai kalau dipakai.
- **Mengabaikan ganti warna, pembersihan, dan perawatan.** Waktu henti bisa memakan seluruh keuntungan kecepatan.
- **Membuang cara manual.** Saat alat rusak, tidak ada yang ingat caranya.
- **Melompat beberapa tingkat sekaligus.** Tim belum siap, alat akhirnya tidak dipakai.
- **Tidak melibatkan operator.** Orang yang paling tahu kesulitannya tidak ditanya, lalu dianggap "menolak perubahan".
- **Mengubah bobot setelah melihat skor.** Tabel berubah menjadi pembenaran.

## Rangkuman

- Otomatisasi memperbesar kondisi yang sudah ada, baik rapi maupun kacau.
- Urutannya: pahami, sederhanakan, standarkan, stabilkan, otomatiskan, awasi.
- ECRS membantu menghapus, menggabung, mengurutkan ulang, dan mempermudah sebelum membeli apa pun.
- Proses siap kalau terdefinisi, berulang, stabil, masukannya konsisten, dan ada penanggung jawab.
- Tingkat otomatisasi adalah tangga. Pilih per langkah, dan biasanya naik satu tingkat sudah cukup.
- Mengumpulkan informasi dan memberi peringatan sering lebih layak daripada keputusan otomatis penuh, kecuali untuk pengaman.
- Untuk menambah hasil, sasar bottleneck. Untuk keselamatan, mutu, atau biaya, sebutkan manfaatnya dengan jujur.
- Skor berbobot dan titik impas dipakai untuk menyaring. Analisis investasi ada di bab 5.
- "Belum" adalah keputusan yang sah kalau disertai pemicu untuk meninjau ulang.

## Glosarium

- **Otomatisasi** (automation): pemindahan sebagian kerja fisik atau keputusan dari orang ke alat atau sistem.
- **ECRS**: eliminate, combine, rearrange, simplify; empat cara menyederhanakan pekerjaan.
- **Standar kerja**: cara terbaik yang disepakati saat ini, tertulis, dan bisa diperbaiki.
- **Stabil**: hasil bervariasi dalam batas wajar yang bisa diperkirakan.
- **Bottleneck**: sumber daya berkapasitas paling kecil yang membatasi hasil.
- **Jidoka**: gagasan alat yang berhenti atau memberi tanda saat ada kelainan.
- **Otomatisasi tetap, terprogram, luwes**: tiga jenis otomatisasi menurut kemudahan berganti produk.
- **Biaya tetap dan variabel**: biaya yang tidak berubah dan yang berubah mengikuti volume.
- **Titik impas volume**: jumlah produksi ketika dua pilihan berbiaya sama.
- **Syarat gugur**: kondisi yang langsung mencoret pilihan, berapa pun skornya.

## Soal Latihan

### Bagian A: Konsep

**A1.** Jelaskan mengapa standar kerja disebut "spesifikasi mesin".

**A2.** Beri contoh untuk masing-masing huruf ECRS di luar contoh bab ini.

**A3.** Apa bedanya otomatisasi yang mengumpulkan informasi dengan yang bertindak? Beri contoh di pabrik lilin.

**A4.** Mengapa mempercepat langkah non-bottleneck tidak menambah hasil? Kapan mempercepatnya tetap masuk akal?

**A5.** Sebutkan lima syarat kesiapan proses dan satu tanda belum siap untuk masing-masing.

**A6.** Jelaskan "ironi otomatisasi" dengan bahasamu sendiri dan usulkan satu tindakan pencegahan.

### Bagian B: Hitungan

**B1.** Satu batch membutuhkan 190 menit kerja orang. Setelah disederhanakan menjadi 152 menit. Ada 6 batch per minggu, 50 minggu per tahun. Hitung (a) menit dan persentase yang dihemat, (b) jam dibebaskan per tahun, (c) nilai kapasitasnya pada Rp 22.000 per jam, dan (d) sebutkan kapan angka (c) menjadi penghematan kas.

**B2.** Untuk satu langkah: manual berbiaya Rp 500 per unit tanpa biaya tetap; alat bantu Rp 1.800.000 per tahun ditambah Rp 320 per unit; mesin Rp 18.000.000 per tahun ditambah Rp 140 per unit. (a) Hitung titik impas manual dan alat bantu. (b) Hitung titik impas alat bantu dan mesin. (c) Pilihan termurah pada 60.000 unit dan 120.000 unit.

**B3.** Stasiun cetak punya 150 cetakan. Satu siklus: tuang 20 menit, dingin 90 menit, lepas 15 menit. Pemasangan sumbu 150 cetakan butuh 25 menit dan bisa dikerjakan di luar siklus. (a) Hitung kapasitas cetakan per jam. (b) Hitung kapasitas pemasangan sumbu per jam. (c) Mana bottleneck? (d) Berapa kapasitas cetakan kalau waktu dingin turun menjadi 70 menit?

**B4.** Kandidat X mendapat skor keselamatan 4, mutu 3, waktu 2, kesiapan 5, kemudahan 4. Kandidat Y mendapat 2, 4, 5, 3, 3. Dengan bobot di 3.7, hitung skor keduanya. Lalu hitung ulang dengan bobot keselamatan 15% dan waktu 35%.

### Bagian C: Kasus

**C1. "Beli saja, kan lagi ada uang."** Sebuah usaha sabun rumahan (fiktif) baru menerima uang muka besar dari satu pelanggan untuk pesanan tiga bulan. Pemiliknya ingin memakai uang itu membeli mesin cetak otomatis. Resep masih sering disesuaikan. Apa risikonya, informasi apa yang kamu minta, dan apa usulanmu?

**C2. "Karyawan bilang tidak perlu."** Kamu mengusulkan bilah penahan sumbu. Karyawan senior (fiktif) berkata cara lamanya lebih cepat. Rancang cara menguji perbedaan pendapat ini dengan adil, termasuk apa yang diukur dan bagaimana menyampaikan hasilnya.

## Tugas Lapangan: Satu Proses, Satu Halaman Keputusan

Alokasikan satu sampai dua minggu.

> Untuk pekerjaan dengan bahan panas, amati dari jarak aman dan jangan mengubah cara kerja atau pemanas tanpa persetujuan dan pendampingan ayahmu. Jangan memasang atau mengubah instalasi listrik sendiri.

1. Pilih satu proses di pabrik (atau satu alur kerja di Studio Kanvas atau versi nyatanya milikmu).
2. Catat setiap langkah dan menit kerja orang minimal untuk tiga kali pengerjaan.
3. Terapkan ECRS. Tulis usulan untuk tiap langkah, termasuk "tidak diubah".
4. Uji satu perubahan paling murah selama seminggu dan ukur lagi.
5. Periksa lima syarat kesiapan.
6. Isi lembar keputusan satu halaman di 3.10.
7. Tunjukkan kepada ayahmu dan operator. Catat keberatan mereka apa adanya.

Kirim tabel waktu sebelum dan sesudah, lembar keputusan, dan catatan keberatan kepada Claude sebagai dosen untuk dinilai.

## Bacaan Lanjutan

- Michael Hammer, "Reengineering Work: Don't Automate, Obliterate", *Harvard Business Review*, 1990.
- Lisanne Bainbridge, "Ironies of Automation", *Automatica*, 1983.
- Raja Parasuraman, Thomas B. Sheridan, dan Christopher D. Wickens, "A Model for Types and Levels of Human Interaction with Automation", *IEEE Transactions on Systems, Man, and Cybernetics*, 2000.
- Mikell P. Groover, *Automation, Production Systems, and Computer-Integrated Manufacturing*.
- Taiichi Ohno, *Toyota Production System: Beyond Large-Scale Production*.

Di bab berikutnya kamu akan melihat pilihan teknologinya satu per satu: alat bantu mekanis, pemanas terkontrol, takar otomatis, dan sensor sederhana.
