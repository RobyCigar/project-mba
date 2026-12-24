# Bab 4. Koordinasi: Rapat dan Dokumen

> HRO3 Desain Organisasi, bab 4. Bab 3 menentukan siapa memutuskan. Bab ini menentukan bagaimana informasi sampai kepada pemutus dan pelaksana tepat waktu, dengan biaya sekecil mungkin. C08 bab 10 sudah mengenalkan mekanisme koordinasi, C08 bab 6 membahas saluran dan biaya rapat, dan C09 bab 6 membahas ritme rapat. Di sini kamu merancang keseluruhan sistem koordinasi: apa yang dibicarakan, apa yang ditulis, di mana disimpan, dan siapa yang merawatnya. Serah terima antartim dibahas mendalam di bab 6, rentang kendali di bab 5. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Mengenali jenis saling ketergantungan antarpekerjaan dan memilih cara koordinasi yang sesuai.
2. Memutuskan kapan sebuah urusan dibicarakan langsung dan kapan ditulis.
3. Menyusun aturan saluran komunikasi yang sederhana dan dipatuhi.
4. Merancang rapat dengan tujuan, agenda berbentuk pertanyaan, peran, dan hasil tertulis.
5. Menyusun peta dokumen dengan satu sumber kebenaran, pemilik, dan tanggal tinjau.
6. Menulis dokumen kerja pendek yang benar-benar dibaca.
7. Menghitung harga koordinasi dan menilai apakah sebuah rapat atau dokumen layak dipertahankan.

## Cara Belajar Bab Ini

Siapkan sembilan sampai sepuluh jam: empat jam membaca, dua jam soal latihan, sisanya untuk tugas lapangan. Tugas lapangan meminta kamu mencatat gangguan dan pertemuan selama satu minggu, jadi mulai mencatat lebih awal.

Bawa satu pertanyaan sepanjang bab: informasi apa yang hari ini hanya ada di kepala seseorang, dan apa yang terjadi kalau orang itu sakit besok?

## 4.1 Koordinasi adalah Harga dari Pembagian Kerja

Satu orang yang mengerjakan semuanya tidak perlu koordinasi. Begitu pekerjaan dibagi, muncul kebutuhan menyambungnya. Orang yang menerima pesanan harus memberi tahu orang yang mencetak. Orang yang mencetak harus tahu warna mana yang disetujui. Penjual harus tahu apa yang tersedia di gudang.

Koordinasi adalah biaya yang tidak bisa dihilangkan, hanya bisa dirancang. Ada dua cara gagal. Terlalu sedikit: pesanan salah, dua orang mengerjakan hal yang sama, pelanggan mendapat jawaban berbeda. Terlalu banyak: hari habis untuk rapat, pesan, dan laporan, sementara pekerjaan utama dilakukan di sisa waktu.

Koordinasi yang baik bukan yang paling banyak, melainkan yang paling pas dengan ketergantungan pekerjaan.

### Gejala koordinasi yang bermasalah

| Gejala | Kemungkinan sebab |
|---|---|
| Pertanyaan yang sama diulang | Jawaban tidak disimpan |
| "Saya kira sudah diurus" | Tidak ada pemilik tindak lanjut |
| Rapat panjang membahas status | Status tidak terlihat sebelum rapat |
| Keputusan dibahas ulang | Tidak ada catatan alasan |
| Orang baru lama belajar | Cara kerja hanya lisan |
| Banyak pesan di malam hari | Tidak ada aturan mendesak atau tidak |
| Satu orang menjadi pusat semua kabar | Informasi tidak terbagi |

## 4.2 Jenis Saling Ketergantungan

Bab 1 sudah memakai tiga jenis saling ketergantungan dari James D. Thompson untuk memutuskan siapa sebaiknya satu tim. Di sini ketiganya dipakai untuk keperluan lain: memilih cara koordinasi antara orang yang sudah dibagi pekerjaannya.

**Ketergantungan terkumpul** (pooled): beberapa bagian bekerja sendiri-sendiri tetapi memakai sumber bersama. Contoh: Pelita Jaya membuat dua jenis lilin yang tidak saling menunggu, tetapi memakai satu tungku dan satu kas. Koordinasinya cukup aturan penggunaan dan jadwal.

**Ketergantungan berurutan** (sequential): hasil satu orang menjadi bahan orang berikutnya. Contoh: warna disiapkan, dicetak, didinginkan, dikemas. Koordinasinya rencana, jadwal, dan tanda serah. Keterlambatan di awal menjalar ke belakang.

**Ketergantungan timbal balik** (reciprocal): dua pihak saling memberi hasil bolak-balik. Contoh: Sinta mendesain layar, Bayu menemukan kendala teknis, Sinta mengubah desain, Bayu menyesuaikan lagi. Koordinasinya perlu percakapan langsung dan cepat.

| Jenis | Cara koordinasi yang pas | Bila salah pilih |
|---|---|---|
| Terkumpul | Aturan dan jadwal | Rapat tidak perlu |
| Berurutan | Rencana, kartu, papan | Menunggu dan antrean |
| Timbal balik | Obrolan langsung, kerja bersama | Pesan bolak-balik berhari-hari |

Semakin ke bawah tabel, semakin mahal koordinasinya. Jadi salah satu tugas desain adalah mengurangi ketergantungan yang tidak perlu. Contoh: menyimpan persediaan sumbu yang sudah dipotong mengubah ketergantungan berurutan yang ketat menjadi lebih longgar. Persediaan itu punya biaya tersendiri, yang dibahas di OPS dan C07. Di perangkat lunak, membuat antarmuka yang jelas antara bagian membuat dua orang bisa bekerja tanpa terus saling menunggu (lihat TEC3).

## 4.3 Jalur Komunikasi

Dalam kelompok berisi n orang, jumlah pasangan yang mungkin saling berbicara adalah:

```
Jalur = n x (n - 1) / 2
```

| Orang | Jalur |
|---|---|
| 3 | 3 |
| 5 | 10 |
| 8 | 28 |
| 10 | 45 |

Dari 5 menjadi 10 orang, jumlah orang dua kali lipat, jalurnya empat setengah kali. Angka ini hanya batas atas: tidak semua pasangan perlu bicara. Tetapi ia menjelaskan mengapa cara "semua saling tahu lewat obrolan" berhenti bekerja saat tim tumbuh. Frederick Brooks, dalam The Mythical Man-Month, memakai penalaran serupa untuk menjelaskan mengapa menambah orang pada proyek perangkat lunak yang terlambat bisa memperburuk keterlambatan.

Akibat desainnya: saat tim tumbuh, pindahkan sebagian kabar dari jalur antarorang ke tempat bersama yang bisa dibaca siapa pun, misalnya papan pesanan atau catatan keputusan. Satu orang menulis sekali, banyak orang membaca. Ini menghapus banyak jalur sekaligus.

## 4.4 Bicara atau Tulis

Koordinasi **sinkron** terjadi saat semua hadir bersamaan: obrolan, telepon, rapat. Koordinasi **asinkron** terjadi tanpa harus hadir bersamaan: pesan tertulis, dokumen, papan.

| Pertimbangan | Pilih sinkron bila | Pilih asinkron bila |
|---|---|---|
| Ketergantungan | Timbal balik, cepat berubah | Berurutan, jelas |
| Kejelasan masalah | Masih kabur | Sudah bisa dirumuskan |
| Perasaan | Sensitif, konflik, kabar buruk | Informasi netral |
| Kecepatan | Menit | Jam atau hari |
| Jejak | Tidak penting | Perlu dibaca ulang |
| Peserta | Sedikit | Banyak atau berbeda jadwal |

Kabar buruk tentang kinerja seseorang jangan dikirim lewat pesan singkat. Cara memberi umpan balik dibahas di HRO2 bab 2. Sebaliknya, pengumuman jadwal libur tidak pantas menjadi rapat.

### Pola gabungan

Sering kali yang terbaik adalah gabungan: tulis dulu, bicarakan yang tersisa, tulis lagi hasilnya. Contoh: Raka menulis usulan setengah halaman. Bayu dan Sinta membaca dan menandai keberatan. Pertemuan 20 menit hanya membahas tiga keberatan. Keputusan dicatat di bawah usulan yang sama. Dibandingkan rapat satu jam tanpa bahan, pola ini memaksa pengusul berpikir lebih jernih dan memberi waktu orang yang tidak cepat bicara.

Pola ini tidak gratis. Menulis butuh waktu dan keterampilan, dan tidak semua orang nyaman. Pak Hasan mungkin lebih lancar bicara daripada menulis. Untuk dia, "asinkron" bisa berupa pesan suara yang diringkas oleh Dina menjadi catatan, dengan persetujuannya.

## 4.5 Aturan Saluran

Banyak kekacauan koordinasi berasal dari satu grup pesan yang menampung semuanya: foto pesanan, lelucon, keluhan pelanggan, pertanyaan kas, dan kabar libur. Pesan penting tenggelam. Buat aturan saluran yang cukup pendek untuk dihafal.

| Jenis urusan | Saluran | Waktu tanggap yang disepakati |
|---|---|---|
| Darurat, bahaya, data bocor | Telepon | Segera |
| Pesanan baru atau perubahan | Kartu atau tiket, lalu pesan singkat menunjuk ke sana | Sebelum jam kerja berakhir |
| Pertanyaan yang tidak mendesak | Grup kerja atau daftar pertanyaan | Dalam satu hari kerja |
| Keputusan yang perlu dicatat | Catatan keputusan | Sesuai tenggat yang tertulis |
| Obrolan santai | Grup terpisah | Tidak ada |

Waktu tanggap sama pentingnya dengan saluran. Tanpa kesepakatan, setiap pesan terasa mendesak, orang memeriksa ponsel terus-menerus, dan pekerjaan yang butuh konsentrasi terpotong. Dengan kesepakatan "tidak mendesak dijawab dalam sehari", orang boleh menutup notifikasi dua jam tanpa dianggap tidak peduli.

Aturan lain yang berguna:

- Pesan yang meminta sesuatu menyebut apa, siapa, dan kapan.
- Jawaban yang mengubah pesanan atau janji dipindahkan ke kartu atau tiket.
- Di luar jam kerja hanya yang darurat. Sebutkan apa yang dihitung darurat.
- Informasi pribadi pelanggan atau karyawan tidak dibagikan di grup umum.

Untuk kewajiban hukum mengenai data pribadi, cek aturan yang terbaru.

### Harga gangguan

Gangguan bukan hanya lamanya menjawab, tetapi juga waktu kembali fokus. Contoh ilustrasi: Bayu diganggu 6 kali sehari, tiap gangguan 3 menit ditambah 10 menit kembali fokus.

```
Per hari  = 6 x (3 + 10) = 78 menit
Per bulan (22 hari) = 1.716 menit = 28,6 jam
```

Angka 10 menit adalah asumsi. Ukur sendiri selama seminggu. Jika Bayu menampung pertanyaan tidak mendesak lalu memeriksanya dua kali sehari, hanya 2 gangguan per hari yang tersisa. Total turun menjadi sekitar 9,5 jam sebulan. Sisa pertanyaan tetap harus dijawab, tetapi dalam kumpulan, sehingga biaya pindah fokus dibayar sekali.

## 4.6 Merancang Rapat

C09 bab 6 sudah memberi empat lapis ritme: harian, mingguan, bulanan, tiga bulanan. Di sini kita merancang isi tiap pertemuan.

### Tentukan jenisnya

Setiap rapat punya satu tujuan utama. Mencampur tujuan adalah sumber rapat yang panjang dan tidak selesai.

| Jenis | Tujuan | Hasil yang diharapkan |
|---|---|---|
| Penyelarasan | Menyamakan rencana dan hambatan | Daftar hambatan dan penanganannya |
| Pemecahan masalah | Memahami sebab dan memilih tindakan | Tindakan dengan pemilik |
| Keputusan | Memilih di antara pilihan | Keputusan tercatat |
| Belajar | Meninjau kejadian | Perbaikan cara kerja |
| Hubungan | Saling mengenal, merayakan | Tidak harus ada tindakan |

Baris terakhir sah. Rapat tanpa keputusan tidak selalu buruk, asal tujuannya memang itu dan semua tahu.

### Agenda berbentuk pertanyaan

"Stok" bukan agenda, melainkan topik. "Apakah kita perlu memesan parafin sebelum Kamis?" adalah agenda. Pertanyaan membuat orang tahu kapan bahasan selesai. Untuk tiap butir, tulis: pertanyaan, pemilik butir, waktu yang disediakan, dan bahan bacaan.

```
Rapat produksi, Senin, 30 menit (ilustrasi)
1. Pesanan mana yang berisiko tidak selesai minggu ini? (Bu Tini, 10 menit)
2. Perlukah pesan parafin sebelum Kamis?          (Wati, 5 menit)
3. Mengapa baki hari Jumat retak?                 (Pak Joko, 10 menit)
4. Siapa melakukan apa?                           (Dina, 5 menit)
```

### Peran dalam rapat

- **Pemimpin**: menjaga tujuan dan waktu. Tidak harus orang paling senior.
- **Pencatat**: menulis keputusan dan tindakan, bukan seluruh percakapan.
- **Pemutus**: untuk butir keputusan, sesuai tabel di bab 3.

Dalam tim kecil, satu orang bisa memimpin dan mencatat. Bergiliran membuat orang lebih menghargai waktu rapat.

### Siapa yang hadir

Undang yang dibutuhkan untuk menjawab pertanyaan. Yang hanya perlu tahu membaca catatan. Orang yang hadir karena sungkan adalah biaya. Jelaskan bahwa tidak diundang bukan tanda tidak dihargai.

### Menutup rapat

Lima menit terakhir: bacakan keputusan dan tindakan. Tiap tindakan punya satu pemilik dan tanggal. "Kita cek pemasok" bukan tindakan. "Wati menelepon dua pemasok sumbu dan melaporkan harga sebelum Rabu" adalah tindakan.

### Suasana yang membuat orang bicara

Di usaha keluarga dan budaya yang menghormati orang tua, bawahan sering diam di depan atasan. Cara membantu: minta orang yang junior bicara lebih dulu, kumpulkan catatan tertulis sebelum rapat, atau beri giliran satu per satu. Jangan memaksa orang mengkritik atasan di depan umum. Sediakan jalur pribadi dan jaga kerahasiaannya.

### Ketika rapat melenceng

Bahasan melenceng itu wajar. Sediakan "tempat parkir": satu sudut papan atau satu baris di catatan untuk hal penting yang bukan urusan hari ini. Pemimpin rapat cukup berkata, "Ini perlu dibahas, saya catat, kita pilih waktunya di akhir." Di lima menit penutup, tiap hal yang diparkir diberi pemilik atau sengaja dilepas. Kalau tempat parkir tidak pernah dibuka lagi, orang akan berhenti percaya dan kembali memaksakan topiknya di tengah rapat.

Hal yang sama berlaku saat dua orang berdebat panjang tentang urusan yang hanya menyangkut mereka. Minta keduanya melanjutkan sesudah rapat, sebutkan kapan hasilnya dilaporkan, lalu kembali ke agenda. Peserta lain tidak perlu membayar waktu untuk perdebatan itu.

## 4.7 Catatan dan Tindak Lanjut

Rapat tanpa catatan hilang dalam dua hari. Catatan yang berguna pendek:

```
Rapat produksi, 14 April
Keputusan:
- Pesanan toko B dikirim Sabtu, bukan Jumat. Pemutus: Dina.
Tindakan:
- Wati pesan parafin, paling lambat Rabu.
- Pak Joko uji suhu tuang pada satu baki, Kamis.
Belum diputuskan:
- Perlu tambah rak pendingin? Bahas 28 April dengan data.
```

Butir "belum diputuskan" mencegah pertanyaan hilang atau dibahas ulang dari nol.

### Memeriksa tindak lanjut

Buka rapat berikutnya dengan tindakan sebelumnya. Jawabannya hanya selesai atau belum, dengan satu kalimat alasan. Ukur porsinya.

```
Penyelesaian = tindakan selesai tepat waktu / tindakan yang jatuh tempo
Contoh: 11 / 20 = 55%
```

Angka rendah bukan selalu karena orang malas. Bisa karena tindakan terlalu banyak, terlalu besar, atau pemiliknya tidak punya waktu. Periksa dulu penyebabnya. Cara lazim: kurangi tindakan per rapat, pecah yang besar, dan tanyakan kemampuan orang sebelum menetapkan tanggal. Jangan menjadikan angka ini alat menghukum; orang akan mulai memilih tindakan yang mudah saja.

## 4.8 Peta Dokumen

Dokumen membuat informasi bertahan tanpa bergantung pada ingatan. Tetapi dokumen yang banyak dan tidak dirawat lebih buruk daripada tidak ada, karena orang tidak tahu mana yang benar.

### Jenis dokumen yang biasanya cukup

| Jenis | Menjawab | Contoh Pelita Jaya | Contoh Studio Kanvas |
|---|---|---|---|
| Daftar atau papan status | Apa yang sedang berjalan | Papan pesanan | Papan tugas |
| Catatan keputusan | Mengapa begini | Keputusan pemasok | Keputusan arsitektur |
| Panduan kerja | Bagaimana melakukan | Urutan cek sebelum kemas | Cara merilis |
| Daftar periksa | Apa yang tidak boleh terlupa | Cek pemanas sebelum pulang | Cek sebelum terbit |
| Referensi | Fakta yang dicari | Daftar pelanggan dan alamat | Daftar akses alat |
| Usulan | Apa yang disarankan dan mengapa | Usul mesin baru | Usul fitur |

Mulai dari tiga: papan status, daftar periksa untuk kesalahan yang paling sering, dan catatan keputusan. Tambahkan yang lain saat terasa kurang.

### Satu sumber kebenaran

**Satu sumber kebenaran** (single source of truth) berarti untuk tiap jenis informasi ada satu tempat yang dianggap benar. Kalau harga ada di buku Dina, di pesan grup, dan di kepala Pak Hasan, pelanggan akan menerima tiga jawaban.

Aturannya: salinan boleh ada, tetapi harus menunjuk ke sumber. Pesan grup boleh berkata "lihat papan pesanan", tidak menulis ulang isinya. Kalau dua sumber berbeda, orang harus tahu mana yang menang.

### Akses dan privasi

Tidak semua orang perlu melihat semuanya. Pisahkan data gaji, data pelanggan, dan rahasia produk. Takaran warna adalah contoh: perlu disimpan agar tidak hilang, tetapi aksesnya dibatasi dengan persetujuan pemiliknya. Jangan menaruh kata sandi dalam dokumen biasa. Cabut akses orang yang keluar.

## 4.9 Menulis agar Dibaca

Dokumen kerja dibaca sambil lalu, sering di ponsel. Tulis untuk pembaca seperti itu.

- Judul memberi tahu kegunaannya: "Cara memberi penggantian barang cacat", bukan "Catatan".
- Jawaban di atas, alasan di bawah.
- Satu dokumen satu urusan.
- Kalimat pendek, langkah bernomor, kata yang dipakai tim.
- Gambar atau foto bila lebih jelas daripada kata.
- Tanggal, pemilik, dan tanggal tinjau di bagian atas.

### Panduan kerja satu halaman

```
Judul   : Penggantian lilin cacat
Pemilik : Wati. Ditinjau tiap 3 bulan.
Kapan   : pelanggan melapor cacat dalam 14 hari.
Langkah :
1. Minta foto dan nomor pesanan.
2. Catat di buku penggantian.
3. Sampai Rp300.000 per kejadian dan total Rp1.500.000 sebulan: putuskan sendiri, beri kabar pelanggan hari itu.
4. Di atas itu: hubungi Dina.
Berhenti dan tanya bila: cacat terkait keamanan api.
```

Baris "berhenti dan tanya" sangat berguna. Panduan tidak mungkin mencakup semua kejadian, jadi beri orang tanda kapan panduan tidak berlaku. Penulisan prosedur produksi yang lebih rinci dibahas di OPS1.

### Daftar periksa

Atul Gawande, dalam The Checklist Manifesto, menunjukkan bagaimana daftar periksa pendek membantu orang berpengalaman tidak melewatkan langkah penting. Daftar periksa bukan buku panduan. Isinya hanya butir yang sering terlupa dan berakibat buruk. Sepuluh butir sudah banyak.

### Usulan tertulis

Untuk keputusan yang berat, usulan satu sampai dua halaman sering lebih baik daripada presentasi. Bryar dan Carr dalam Working Backwards menceritakan praktik Amazon memakai narasi tertulis dalam rapat. Versi kecilnya:

1. Masalah, dengan data yang kamu punya.
2. Pilihan, termasuk tidak melakukan apa-apa.
3. Saran dan alasannya.
4. Biaya, risiko, dan apa yang belum diketahui.
5. Keputusan yang diminta, dari siapa, kapan.

Butir terakhir mencegah usulan dibaca lalu dibiarkan.

### Uji dokumen

Cara termurah menguji: minta orang yang bukan penulis melakukan pekerjaan hanya dengan dokumen itu, sambil kamu mengamati tanpa membantu. Tempat ia berhenti atau bertanya adalah tempat dokumen perlu diperbaiki. HRO1 bab 8 memberi contoh dokumen kerja yang bisa diuji.

## 4.10 Merawat Dokumen

Dokumen membusuk. Harga berubah, orang berganti, alat diganti. Dokumen usang yang masih dipercaya lebih berbahaya daripada tidak ada.

- Setiap dokumen punya satu pemilik.
- Setiap dokumen punya tanggal tinjau.
- Siapa pun boleh menandai "ini sudah tidak benar", dan pemilik menanggapi.
- Yang tidak dipakai diarsipkan, bukan dibiarkan bercampur.
- Perubahan cara kerja belum selesai sebelum dokumennya diubah.

Aturan terakhir memindahkan perawatan dari pekerjaan tambahan yang selalu ditunda menjadi bagian dari perubahan itu sendiri.

### Apakah dokumen ini layak ditulis

Contoh ilustrasi: menulis panduan memakan 3 jam. Merawatnya 0,5 jam sebulan. Tiap bulan ia mencegah 6 pertanyaan, masing-masing 15 menit untuk dua orang.

```
Hemat per bulan = 6 x 15 menit x 2 = 180 menit = 3 jam
Bersih          = 3 - 0,5 = 2,5 jam per bulan
Balik modal     = 3 / 2,5 = 1,2 bulan
```

Dokumen untuk pekerjaan yang terjadi setahun sekali jarang layak menurut hitungan ini. Kecuali taruhannya besar atau pengetahuannya hanya ada di satu kepala. Nilai asuransi itu tidak tampak dalam hitungan jam.

### Menemukan kembali

Dokumen yang tidak bisa ditemukan sama dengan tidak ada. Sebelum memilih alat, sepakati tiga hal sederhana. Pertama, satu halaman depan atau folder utama yang menunjuk ke semua dokumen penting. Kedua, pola nama yang konsisten, misalnya jenis lalu pokoknya: "Panduan - penggantian cacat", "Keputusan - pemasok pigmen", "Cek - tutup bengkel". Ketiga, jumlah folder yang sedikit. Folder bertingkat empat membuat orang menyerah dan bertanya saja.

Ujinya cepat. Minta seseorang mencari satu dokumen tertentu sambil kamu diam dan menghitung. Kalau lebih dari satu atau dua menit, atau ia membuka versi yang lama, perbaiki penamaan dan halaman depannya, bukan orangnya.

Untuk bengkel yang lebih nyaman dengan kertas, satu map di tempat yang tetap, dengan daftar isi di halaman pertama, sudah cukup. Versi cetak diberi tanggal agar lembar lama mudah dikenali dan ditarik.

## 4.11 Papan Visual

Papan di dinding atau lembar bersama membuat status terlihat tanpa ditanya. Untuk pesanan Pelita Jaya, cukup kolom: diterima, bahan siap, dicetak, dikemas, dikirim, dibayar. Satu kartu per pesanan.

Agar papan bekerja:

- Kartu diisi saat pesanan diterima, bukan sore hari.
- Yang memindahkan kartu adalah yang menyelesaikan langkah.
- Kartu yang macet diberi tanda dan dibahas pada penyelarasan.
- Batasi jumlah kartu di satu kolom bila kolom itu cepat menumpuk.
- Jangan menaruh informasi pribadi yang bisa dilihat tamu.

Papan sederhana lebih baik daripada perangkat lunak canggih yang tidak diisi. Bila Studio Kanvas memakai aplikasi tugas, aturan yang sama berlaku: status diperbarui oleh pelaksana, bukan dikejar oleh pemimpin. C07 bab 10 membahas umur kartu dan rapat papan.

## 4.12 Menghitung Harga Koordinasi

Sebelum menambah rapat atau laporan, hitung harganya. Sebelum menghapusnya, periksa apa yang ia cegah.

### Orang-jam rapat

Studio Kanvas rapat mingguan 90 menit, tiga orang, empat minggu sebulan.

```
3 x 1,5 jam x 4 = 18 orang-jam per bulan
```

Usul: rapat dipendekkan menjadi 45 menit, ditambah kabar tertulis 15 menit per orang per minggu.

```
Rapat   : 3 x 0,75 x 4 = 9 orang-jam
Menulis : 3 x 0,25 x 4 = 3 orang-jam
Total   : 12 orang-jam
Hemat   : 18 - 12 = 6 orang-jam per bulan
```

Dengan biaya waktu ilustrasi Rp60.000 per jam, hemat Rp360.000 sebulan. Nilai ini baru nyata bila waktu yang bebas dipakai untuk hal yang lebih berharga, dan bila mutu koordinasi tidak turun. Periksa setelah sebulan: apakah ada kesalahan baru yang sebelumnya tercegah di rapat panjang?

### Apa yang tidak boleh dihitung saja

Rapat juga memberi hal yang sulit diukur: kepercayaan, kesempatan bertanya, dan tanda bahwa seseorang kewalahan. Tim yang seluruhnya asinkron bisa membuat anggota baru merasa sendirian. Sisakan waktu bertemu langsung untuk orang, bukan hanya untuk tugas.

### Uji hapus

Untuk rapat atau laporan yang meragukan, hentikan sementara selama dua minggu dan sepakati cara mengembalikannya. Kalau tidak ada yang merasa kehilangan, hapus. Kalau muncul masalah, kamu tahu fungsinya dan bisa merancang bentuk yang lebih murah.

## 4.13 Pelita Jaya: Ketika Pengetahuan Tinggal di Kepala

Di pabrik lilin fiktif kita, takaran warna, pilihan pemasok, dan urutan proses dipegang Pak Hasan. Koordinasi berjalan lewat beliau: orang bertanya, beliau menjawab. Sistem ini cepat selama beliau ada.

Rancangan koordinasi yang menghormati posisi itu bergerak bertahap:

1. Mulai dari hal tanpa rahasia: daftar pelanggan, jadwal kirim, urutan cek sebelum kemas.
2. Minta Pak Hasan bercerita sambil bekerja. Dina mencatat dan membacakan ulang untuk dikoreksi.
3. Untuk takaran, sepakati bersama siapa boleh membaca, di mana disimpan, dan kapan dibuka. Ini keputusan pemilik, bukan keputusan administrasi.
4. Uji panduan dengan satu orang, dengan pengawasan Pak Hasan.

Jangan memperlakukan pencatatan sebagai upaya mengambil alih. Jelaskan tujuannya: agar pabrik tetap jalan saat beliau sakit atau ingin libur. Kalau beliau menolak, hormati, catat risikonya, dan kembali membahasnya pada waktu lain. Teknik menangkap pengetahuan tak tertulis ada di HRO1 bab 8.

Pertemuan harian di pabrik cukup sepuluh menit di dekat papan: pesanan hari ini, bahan yang kurang, bahaya yang terlihat. Wati mengingatkan pesanan yang jatuh tempo. Tidak ada laporan tertulis panjang, karena semua orang berada di satu ruangan.

## 4.14 Studio Kanvas: Kerja Terfokus dan Jarak

Studio Kanvas punya masalah berbeda. Tiga orang sering bekerja dari tempat dan jam berbeda, pekerjaannya timbal balik di desain dan pengembangan, dan gangguan kecil merusak konsentrasi.

Rancangan contoh:

- Kabar tertulis harian tiga baris: selesai, sedang, terhambat.
- Satu sesi kerja bersama dua jam, dua kali seminggu, untuk urusan timbal balik.
- Blok tanpa gangguan tiap pagi. Hanya darurat yang boleh menembus.
- Rapat mingguan 45 menit untuk keputusan dan prioritas.
- Catatan keputusan di satu tempat.

Kabar tiga baris berhenti berguna bila tidak ada yang membaca. Tandai apa yang butuh tindakan, dan Raka menjawab hambatan dalam hari itu. Kalau dalam dua minggu tidak ada yang bertindak atas kabar itu, ubah atau hapus. Cara mengelola aliran pekerjaan rilis dibahas di TEC3.

### Satu orang, dua usaha

Kalau kamu membantu pabrik keluarga sekaligus menjalankan usaha software, kamu sendiri adalah titik koordinasi yang rawan. Pesan dari pabrik datang saat kamu sedang memperbaiki kode, dan pertanyaan dari klien datang saat kamu di bengkel. Tanpa rancangan, keduanya mendapat perhatian setengah.

Tetapkan beberapa hal terang-terangan kepada kedua tim:

- Jam atau hari untuk tiap usaha, dan kapan pertanyaan tidak mendesak akan dijawab.
- Apa yang dihitung darurat untuk tiap usaha, dan lewat apa menghubungimu.
- Siapa yang memutuskan saat kamu tidak ada, sesuai tabel di bab 3.
- Satu daftar tindakan pribadi yang menggabungkan keduanya, agar janji tidak tercecer di dua tempat.

Sumber kebenaran tiap usaha tetap terpisah. Data pelanggan pabrik tidak perlu ada di alat kerja studio, dan sebaliknya, kecuali ada alasan dan izin yang jelas. Lalu tinjau sebulan sekali: pertanyaan apa yang masih harus menunggu kamu? Setiap jenis yang berulang adalah calon untuk panduan tertulis atau penyerahan wewenang.

## 4.15 Alat AI untuk Notulen dan Dokumen

Alat AI dapat membantu meringkas rapat, menyusun draf panduan, atau mencari isi dokumen. Kemampuan, harga, dan syarat datanya berubah, jadi cek yang terbaru dan uji pada bahan yang tidak sensitif lebih dulu.

Aturan yang sebaiknya ada sebelum dipakai:

- Beri tahu semua peserta bila rapat direkam atau ditranskripsi, minta persetujuan, dan hormati penolakan.
- Jangan memasukkan data pelanggan, gaji, takaran, atau kata sandi ke layanan yang syaratnya belum kamu pahami.
- Ringkasan otomatis harus diperiksa orang yang hadir sebelum dianggap catatan resmi. Ringkasan bisa keliru soal siapa memutuskan apa atau menghilangkan keberatan.
- Keputusan dan tindakan ditulis oleh manusia yang bertanggung jawab.

Sebelum memperluas pemakaian, bandingkan beberapa ringkasan otomatis dengan catatan orang yang hadir. Hitung berapa yang salah nama, salah angka, atau melewatkan keberatan, dan putuskan dari hasil itu apakah alatnya cukup membantu untuk timmu.

Alat membuat dokumen murah diproduksi. Itu justru risikonya: tumpukan teks yang panjang, tidak dirawat, dan tidak dibaca. Ukuran keberhasilan bukan jumlah halaman, melainkan apakah orang menemukan jawaban yang benar lebih cepat. Pembagian kerja baru dengan AI dibahas di bab 7.

## 4.16 Koordinasi dengan Pelanggan dan Pemasok

Sambungan paling rapuh sering berada di luar pintu usaha. Pelanggan dan pemasok tidak membaca aturan saluranmu, tidak hadir di penyelarasan pagi, dan punya kebiasaan sendiri. Kamu tidak bisa memerintah mereka, tetapi bisa merancang bagaimana kabar dari mereka masuk dan bagaimana kabar dari kamu keluar.

### Satu pintu masuk, boleh banyak jalan

Pelanggan boleh menghubungi lewat telepon, pesan, atau datang langsung. Yang perlu satu adalah tempat akhirnya. Semua pesanan dan perubahan berakhir di kartu yang sama, apa pun jalan masuknya. Siapa pun yang menerima bertanggung jawab memindahkannya sebelum ia mengerjakan hal lain.

Tidak realistis melarang pelanggan menelepon Pak Hasan, apalagi pelanggan lama yang sudah mengenalnya puluhan tahun. Rancang agar telepon itu tetap berujung di kartu, misalnya Pak Hasan menyebutkan pesanan kepada Dina atau Wati pada jam yang sama, atau mengirim pesan suara pendek.

### Konfirmasi balik

Kesalahan terbanyak muncul dari beda pemahaman, bukan beda niat. Kirim ringkasan setiap kali ada pesanan atau perubahan:

```
Halo, kami catat pesanan Bapak:
warna merah, ukuran sedang, 35 lusin,
dikirim Jumat, pembayaran tempo 14 hari.
Mohon balas bila ada yang tidak sesuai, paling lambat Rabu 12.00.
```

Ringkasan seperti ini murah dan menjadi catatan bila kelak ada perselisihan. Ia juga memberi tahu pelanggan kapan perubahan sudah terlalu terlambat. Untuk Studio Kanvas, padanannya adalah ringkasan tertulis setelah pertemuan dengan klien: apa yang disepakati, apa yang tidak termasuk, siapa memberi apa, dan kapan.

### Kabar buruk lebih awal

Buat aturan: begitu terlihat janji tidak bisa dipenuhi, pelanggan diberi kabar hari itu, dengan pilihan yang tersedia. Tetapkan siapa yang berhak menyampaikan dan menawarkan pilihan, merujuk tabel hak keputusan di bab 3. Jangan menutupi keterlambatan atau menjanjikan tanggal yang kamu sendiri ragukan. Kepercayaan yang hilang karena kabar terlambat jauh lebih mahal daripada rasa tidak enak sesaat.

### Pemasok

Untuk pemasok, catat per pesanan: apa, berapa, dijanjikan kapan, dikonfirmasi oleh siapa. Tetapkan siapa di usahamu yang boleh memesan, agar pemasok tidak menerima dua pesanan untuk barang yang sama atau tidak menerima sama sekali karena masing-masing mengira yang lain sudah memesan. Di pabrik kita, Pak Hasan memegang hubungan pemasok. Dina bisa membantu mencatat konfirmasi, atau memesan ulang dalam batas yang disepakati seperti contoh di bab 3, tanpa mengambil hubungan itu. Seleksi pemasok dan risiko pasokan dibahas di OPS3.

### Perhatikan data orang lain

Daftar kontak pelanggan dan pemasok adalah informasi orang lain. Simpan secukupnya, batasi yang bisa melihat, jangan memindahkannya ke grup umum atau alat yang syaratnya belum kamu pahami, dan cek aturan perlindungan data yang terbaru.

## 4.17 Contoh Terpadu: Merancang Koordinasi Pesanan Mendadak

Contoh fiktif ini menyatukan bahan bab. Kejadiannya: sebuah toko menelepon hari Rabu, minta tambahan 40 lusin untuk Sabtu.

### Peta keadaan sekarang

| Langkah | Kabar mengalir lewat | Masalah |
|---|---|---|
| Telepon diterima Pak Hasan | Ingatan | Belum tercatat |
| Cek kapasitas | Teriakan ke ruang cetak | Jawaban berdasarkan perkiraan |
| Cek parafin | Wati melihat rak | Sering terlupa |
| Jawab pelanggan | Pak Hasan, sore atau besok | Pelanggan menunggu, kadang tidak dijawab |
| Ubah urutan cetak | Lisan ke Bu Tini | Pesanan lain mundur tanpa diberi tahu |

### Menentukan jenis ketergantungan

Kapasitas, bahan, dan jadwal saling memengaruhi, jadi bagian memutuskan "terima atau tidak" adalah timbal balik dan cocok dibicarakan langsung. Setelah diputuskan, pelaksanaan berurutan dan cukup lewat kartu dan papan. Rancangan yang baik memakai keduanya, masing-masing di tempatnya.

### Rancangan baru

1. Penerima telepon mengisi kartu dan menjawab: "Kami cek dulu, kabar sebelum pukul 14.00."
2. Kartu ditaruh di kolom "perlu jawaban" di papan.
3. Wati memeriksa bahan, Bu Tini memeriksa jadwal. Bicara lima menit di dekat papan.
4. Pemutus sesuai tabel hak keputusan memilih: terima penuh, terima sebagian, geser tanggal, atau tolak.
5. Kalau pesanan lain terdampak, pelanggan terdampak diberi kabar hari itu.
6. Jawaban dikirim sebagai ringkasan tertulis, kartu dipindahkan ke "bahan siap".

### Menghitung apakah layak

Dengan angka ilustrasi: ada 6 pesanan mendadak sebulan. Cara lama memakan 40 menit orang tersebar per kejadian karena bolak-balik bertanya, dan dua dari enam berakhir keliru. Cara baru memakan 15 menit orang per kejadian.

```
Waktu lama : 6 x 40 menit = 240 menit
Waktu baru : 6 x 15 menit =  90 menit
Selisih    : 150 menit = 2,5 jam per bulan
```

Penghematan waktunya kecil. Nilai utamanya ada pada pesanan yang tidak keliru. Andaikan satu kekeliruan berharga Rp250.000 dalam ongkos cetak ulang dan kirim, dan kekeliruan turun dari dua menjadi satu per bulan, maka nilai tambahannya Rp250.000 sebulan. Itu dugaan yang harus dibuktikan dengan catatanmu sendiri selama beberapa bulan sebelum diklaim sebagai hasil. Contoh ini sengaja menunjukkan bahwa tidak setiap rancangan koordinasi dibenarkan oleh jam yang dihemat.

### Yang bisa gagal

Penerima telepon lupa mengisi kartu saat sibuk. Cadangannya: kartu kosong dan pena diletakkan di dekat telepon, dan penyelarasan pagi menanyakan "ada pesanan yang belum punya kartu?". Pemutus tidak ada: pengganti sudah ditulis di tabel bab 3. Papan tidak dilihat: tempatkan di jalur yang dilewati semua orang.

## 4.18 Memasang dalam Empat Minggu

| Minggu | Kegiatan | Ukuran awal |
|---|---|---|
| 1 | Catat gangguan, pertanyaan berulang, dan pertemuan | Jam dan jumlah |
| 2 | Pilih tiga sambungan paling bocor, tulis aturan saluran | Pertanyaan berulang |
| 3 | Rapikan rapat, pasang papan atau catatan keputusan | Tindakan selesai tepat waktu |
| 4 | Tinjau, hapus yang tidak dipakai | Perbandingan dengan minggu 1 |

Pasang satu perubahan pada satu waktu. Tim yang menerima lima alat sekaligus biasanya tidak memakai satu pun. Libatkan orang yang menjalankan, tanyakan apa yang merepotkan, dan perbaiki sebelum menambah.

### Ketika orang tidak mau mengisi

Papan yang kosong jarang berarti orang keras kepala. Lebih sering kartu terlalu rumit, papan jauh dari tempat kerja, tangan sedang kotor saat harus mencatat, atau isinya tidak pernah dipakai siapa pun. Tanyakan, lalu ubah rancangannya. Tunjukkan juga bahwa pengisian menghasilkan sesuatu: satu pesanan tertangkap sebelum terlambat, satu pertanyaan tidak perlu diulang. Pemimpin harus membaca dan memakai papan itu sendiri. Kalau pemilik tetap meminta laporan lisan, papan dianggap pekerjaan sia-sia dan mati dalam seminggu.

## 4.19 Studi Kasus

### Kasus 1: Satu grup untuk semua (fiktif)

Pelita Jaya memakai satu grup pesan. Seorang pelanggan mengubah jumlah dari 20 menjadi 35 lusin lewat Pak Hasan, yang meneruskannya ke grup. Pesan itu tertimbun 40 pesan lain, termasuk foto acara keluarga. Bu Tini mencetak 20 lusin.

Perbaikan: perubahan pesanan hanya sah bila tercatat di kartu pesanan. Pak Hasan boleh tetap mengirim pesan suara, Wati atau Dina memindahkannya ke kartu dan membalas "sudah dicatat: 35 lusin, kirim Jumat". Obrolan keluarga pindah ke grup lain. Tidak ada aplikasi baru.

### Kasus 2: Rapat yang memakan hari (fiktif)

Studio Kanvas rapat tiga kali seminggu, rata-rata satu jam, untuk "menyamakan". Sebagian besar waktu dipakai tiap orang menceritakan pekerjaannya. Bayu mengeluh tidak punya blok waktu untuk bekerja.

Tim mencoba kabar tertulis tiga baris dan satu rapat keputusan 45 menit, ditambah sesi kerja bersama bila desain dan kode saling tergantung. Sebulan kemudian Sinta merasa kurang tahu apa yang dikerjakan Bayu. Mereka menambah satu baris "apa yang akan kamu butuhkan dari yang lain" pada kabar. Rancangan diperbaiki, bukan dibuang.

### Kasus 3: Panduan yang salah (fiktif)

Sebuah usaha katering menulis panduan memasak pesanan besar. Pemasok berganti dan ukuran kemasan bahan berubah, tetapi panduan tidak diperbarui. Pegawai baru mengikuti panduan dengan setia dan bahan tidak cukup.

Penyelidikan tidak menyalahkan pegawai baru. Yang hilang: pemilik panduan, tanggal tinjau, dan aturan bahwa perubahan pemasok belum selesai sebelum panduan diubah. Setelah kejadian, setiap panduan diberi tiga hal itu.

## 4.20 Kesalahan Umum

**Menganggap lebih banyak rapat berarti lebih kompak.** Rapat tanpa tujuan menyita waktu dan menumpulkan perhatian.

**Menghapus semua rapat.** Ketergantungan timbal balik tetap butuh percakapan.

**Agenda berupa daftar topik.** Bahasan tidak punya garis akhir.

**Tindakan tanpa pemilik dan tanggal.** Semua setuju, tidak ada yang mengerjakan.

**Mencatat seluruh percakapan.** Catatan panjang tidak dibaca. Catat keputusan, tindakan, dan yang tertunda.

**Banyak sumber yang saling berbeda.** Pelanggan dan pegawai menerima jawaban berbeda.

**Menulis dokumen lalu meninggalkannya.** Tanpa pemilik, ia membusuk.

**Mengharapkan semua orang senang menulis.** Sediakan cara lain seperti bicara yang lalu dicatat.

**Memakai catatan untuk mengawasi.** Kalau kabar harian menjadi alat menilai diam-diam, orang menulis untuk terlihat sibuk. Katakan terus terang untuk apa catatan dipakai.

**Membeli alat sebelum memperbaiki aturan.** Alat baru dengan kebiasaan lama hanya memindahkan kekacauan.

## Rangkuman

Koordinasi adalah harga dari pembagian kerja, dan harga itu bisa dirancang. Pilih cara menurut ketergantungan: aturan untuk yang terkumpul, rencana dan papan untuk yang berurutan, percakapan untuk yang timbal balik. Jalur komunikasi tumbuh lebih cepat daripada jumlah orang, sehingga kabar bersama makin penting. Bicara untuk yang kabur dan sensitif, tulis untuk yang jelas dan perlu jejak. Aturan saluran dan waktu tanggap melindungi konsentrasi. Rapat yang baik punya satu jenis tujuan, agenda berbentuk pertanyaan, dan tindakan bertanggal. Dokumen memerlukan satu sumber kebenaran, pemilik, dan tanggal tinjau. Hitung harga koordinasi, tetapi ingat nilai yang tidak terhitung, dan uji perubahan sebelum menetapkannya.

## Glosarium

| Istilah | Arti |
|---|---|
| Koordinasi | Penyambungan pekerjaan yang sudah dibagi |
| Ketergantungan terkumpul | Bekerja sendiri dengan sumber bersama |
| Ketergantungan berurutan | Hasil satu menjadi bahan berikutnya |
| Ketergantungan timbal balik | Saling memberi hasil bolak-balik |
| Sinkron | Peserta hadir bersamaan |
| Asinkron | Tidak harus hadir bersamaan |
| Waktu tanggap | Batas waktu yang disepakati untuk menjawab |
| Satu sumber kebenaran | Satu tempat yang dianggap benar untuk suatu informasi |
| Catatan keputusan | Rekaman keputusan dan alasannya |
| Daftar periksa | Butir pendek yang tidak boleh terlupa |
| Orang-jam | Jumlah peserta dikali lama |
| Papan visual | Tampilan status pekerjaan yang terlihat bersama |

## Soal Latihan

### A. Konsep

1. Sebutkan tiga jenis saling ketergantungan beserta cara koordinasi yang pas untuk masing-masing.
2. Mengapa menambah orang membuat koordinasi lewat obrolan makin sulit?
3. Kapan sebuah urusan sebaiknya dibicarakan langsung, bukan ditulis? Beri dua contoh.
4. Apa arti satu sumber kebenaran, dan mengapa salinan harus menunjuk ke sumber?
5. Mengapa dokumen usang bisa lebih berbahaya daripada tidak ada dokumen?

### B. Hitungan dan Penerapan

6. Hitung jumlah jalur komunikasi untuk tim 4, 6, dan 9 orang. Apa akibatnya bagi rancangan saat tim tumbuh dari 6 ke 9?
7. Rapat mingguan 60 menit diikuti lima orang, empat minggu sebulan. Diusulkan rapat 30 menit ditambah kabar tertulis 15 menit per orang per minggu. Hitung orang-jam sebelum dan sesudah serta hemat dalam rupiah pada Rp50.000 per jam.
8. Menulis panduan makan 4 jam, merawatnya 1 jam sebulan, dan ia mencegah 9 pertanyaan per bulan, masing-masing 20 menit untuk dua orang. Hitung hemat bersih per bulan dan waktu balik modal.
9. Seorang pengembang diganggu 8 kali sehari, tiap gangguan 4 menit ditambah 11 menit kembali fokus, 20 hari kerja. Bila setelah aturan baru tinggal 3 gangguan per hari, berapa jam per bulan yang dihemat? Sebutkan satu asumsi yang harus diuji.
10. Dalam empat minggu, 25 tindakan jatuh tempo dan 14 selesai tepat waktu. Setelah perubahan, 21 dari 24 selesai. Hitung kedua persentase dan sebutkan dua penjelasan selain "orang jadi lebih rajin".

### C. Kasus

11. Di sebuah toko keluarga, harga diberitahukan lewat lisan, grup pesan, dan kertas di meja kasir. Pelanggan sering mendapat harga berbeda. Rancang perbaikan koordinasinya, lengkap dengan pemilik, sumber, dan cara memastikan perubahan dipatuhi.
12. Tim tiga orang jarak jauh mengeluh "terlalu banyak rapat" sekaligus "tidak tahu apa yang dikerjakan orang lain". Jelaskan mengapa dua keluhan itu bisa terjadi bersamaan, dan susun rancangan koordinasi beserta cara mengujinya.

## Tugas Lapangan: Audit Koordinasi Satu Minggu

1. Selama lima hari kerja, catat tiap rapat, gangguan, dan pertanyaan yang berulang: waktu, lama, siapa, dan untuk apa.
2. Hitung orang-jam rapat dan jam yang hilang karena gangguan. Tandai asumsinya.
3. Pilih satu sambungan yang paling sering bocor dan tentukan jenis ketergantungannya.
4. Susun rancangan satu halaman: saluran, waktu tanggap, satu rapat dengan agenda pertanyaan, dan satu dokumen dengan pemilik serta tanggal tinjau.
5. Bicarakan dengan semua yang terlibat, dengan persetujuan sebelum mengamati atau mencatat percakapan mereka.
6. Jalankan dua minggu, bandingkan, dan tulis apa yang kamu ubah serta apa yang dibuang.

Jangan mencatat isi percakapan pribadi. Catat pola kerja, bukan menilai orang. Serahkan catatan data, rancangan satu halaman, dan setengah halaman refleksi.

## Bacaan Lanjutan

- James D. Thompson, Organizations in Action. Jenis saling ketergantungan dan cara mengoordinasikannya.
- Frederick P. Brooks, The Mythical Man-Month. Biaya komunikasi dalam proyek.
- Andrew S. Grove, High Output Management. Rapat sebagai alat kerja manajer.
- Steven G. Rogelberg, The Surprising Science of Meetings. Temuan penelitian tentang rapat.
- Atul Gawande, The Checklist Manifesto. Daftar periksa untuk pekerjaan penting.
- Colin Bryar dan Bill Carr, Working Backwards. Praktik menulis narasi di Amazon.
