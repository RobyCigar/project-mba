# Bab 2. Estimasi dan Komitmen: Mengelola Ketidakpastian

> TEC3 Kepemimpinan Engineering dan Delivery, bab 2. Bab 1 membahas cara kerja: sprint, papan, dan batas pekerjaan berjalan. Bab ini menjawab pertanyaan yang selalu datang sesudahnya: "kapan selesai?" Kamu akan belajar memperkirakan dengan rentang, memakai catatan sendiri, dan membuat janji yang bisa ditepati. Urutan prioritas dibahas di TEC1 bab 4, roadmap di TEC1 bab 5, dan ukuran delivery di bab 8. Studio Kanvas, produk Kanvas Pesanan, Pabrik Lilin Pelita Jaya, dan semua tokoh fiktif. Semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan perkiraan, target, dan komitmen, dan menjelaskan mengapa pencampurannya merusak.
2. Mengenali sumber ketidakpastian dalam sebuah pekerjaan dan cara menguranginya.
3. Memecah pekerjaan sampai cukup kecil untuk diperkirakan.
4. Menghitung perkiraan tiga titik dan rentang untuk beberapa item.
5. Meramalkan tanggal dari catatan throughput dengan tingkat keyakinan.
6. Menyusun cakupan dengan bagian wajib dan bagian yang boleh dilepas.
7. Menyampaikan komitmen, dan kabar perubahannya, dengan jujur.

## Cara Belajar Bab Ini

Siapkan sembilan sampai sepuluh jam: empat jam membaca dan menghitung ulang, dua jam soal, sisanya tugas lapangan. Sebelum mulai, ingat tiga janji waktu terakhir yang kamu buat atau terima, misalnya "Jumat jadi". Tulis apa yang terjadi. Kamu akan memakainya sebagai bahan sendiri.

Kalkulator biasa cukup. Satu contoh memakai simulasi acak; kamu tidak perlu memprogramnya, hanya memahami cara membaca hasilnya.

## 2.1 Mengapa Estimasi Software Sulit

Kalau Pak Hasan ditanya berapa lama membuat 200 lilin ukuran biasa, ia bisa menjawab dengan cukup tepat. Ia sudah melakukannya ratusan kali. Pertanyaan "berapa lama membuat fitur laporan untuk Kanvas Pesanan" berbeda: fitur itu belum pernah dibuat, dan arti "laporan" belum disepakati.

Estimasi software sulit karena beberapa jenis ketidakpastian bertumpuk:

| Sumber | Contoh | Cara mengurangi |
|---|---|---|
| Kebutuhan | Apa yang Dina maksud dengan "laporan"? | Bicarakan, gambar sketsa, tulis kriteria |
| Teknis | Apakah pustaka cetak bekerja di ponsel lama? | Percobaan kecil berbatas waktu |
| Ketergantungan | Menunggu akses akun atau jawaban pihak lain | Selesaikan lebih awal, punya jalan cadangan |
| Kapasitas | Bayu sakit, klien lama error | Cadangan, pengetahuan dibagi |
| Ukuran tersembunyi | Data lama berantakan, kasus khusus | Lihat data nyata sejak awal |

Perhatikan bahwa hanya sebagian ketidakpastian yang bisa dikurangi dengan berpikir lebih keras. Sebagian hanya berkurang dengan mengerjakan.

### Kerucut ketidakpastian

Banyak buku rekayasa software menggambarkan **kerucut ketidakpastian**: di awal proyek, rentang kemungkinan sangat lebar, dan menyempit saat kebutuhan dan rancangan menjadi jelas. Yang penting bukan angka lebar tertentu, melainkan arahnya, dan satu peringatan: kerucut tidak menyempit dengan sendirinya. Ia menyempit hanya bila tim melakukan hal yang menghapus ketidakpastian, seperti memperlihatkan prototipe, mencoba pustaka, atau melihat data asli. Menunggu dua bulan tanpa melakukan apa pun tidak membuat perkiraan lebih tajam.

Karena itu, satu angka di awal proyek menyesatkan. "Selesai 6 minggu" terdengar pasti. "Kemungkinan 5 sampai 9 minggu; akan kami persempit setelah mencoba data lama di minggu kedua" terdengar kurang meyakinkan tetapi jauh lebih berguna.

### Menanyai satu fitur sebelum memberi angka

Ambil permintaan Dina: "Saya mau aplikasinya mengingatkan kalau ada pesanan yang harus dikirim." Sebelum menyebut angka, lewati lima baris tabel di atas.

- Kebutuhan: diingatkan bagaimana, di layar saat dibuka, atau lewat pemberitahuan di ponsel? Berapa hari sebelumnya? Kepada siapa, Dina saja atau juga Pak Hasan?
- Teknis: apakah pemberitahuan bisa dikirim ke ponsel yang dipakai? Kalau lewat layanan luar, siapa yang membayar dan apa batasnya (cek yang terbaru)?
- Ketergantungan: apakah perlu akun pada pihak lain, dan siapa yang membuatnya?
- Kapasitas: siapa yang mengerjakan, dan apa lagi yang sedang ia pegang?
- Ukuran tersembunyi: apa yang terjadi pada pesanan tanpa tanggal, atau yang tanggalnya diubah?

Lima menit pertanyaan ini bisa mengubah "dua hari" menjadi dua pekerjaan yang berbeda: penanda di layar, yang mungkin selesai cepat, dan pemberitahuan ke ponsel, yang belum bisa diperkirakan tanpa percobaan. Tawarkan yang pertama lebih dulu. Sering kali itu sudah menjawab masalahnya, dan yang kedua baru dikerjakan bila Dina ternyata tidak membuka aplikasi tiap hari.

## 2.2 Tiga Hal yang Sering Dicampur

- **Perkiraan** (estimate): dugaan jujur tentang berapa lama atau berapa banyak, dengan ketidakpastian. Ia berasal dari pengetahuan tentang pekerjaan.
- **Target**: tanggal atau batas yang diinginkan karena alasan bisnis, misalnya pameran, musim ramai, atau kas.
- **Komitmen**: janji yang diambil tim atau pemimpin, dengan konsekuensi bila tidak dipenuhi.

Ketiganya sah. Masalah timbul ketika salah satu menyamar sebagai yang lain. Contoh: Raka bertanya, "Bisa selesai sebelum musim Imlek?" Bayu menjawab, "Mungkin." Raka menyampaikan ke klien, "Selesai sebelum Imlek." Target Raka berubah menjadi komitmen klien tanpa pernah melewati perkiraan.

Urutan yang sehat:

```
Target (mengapa tanggal itu?) -> Perkiraan (apa yang mungkin?) -> Negosiasi cakupan -> Komitmen
```

Kalau perkiraan tidak cocok dengan target, jangan memaksa perkiraan mengecil. Ubah salah satu: cakupan, tanggal, orang, atau risiko yang diterima. Menekan perkiraan tidak mengubah jumlah pekerjaan, hanya menunda kabar.

### Segitiga yang perlu diingat

Cakupan, waktu, dan sumber daya saling terikat, dan mutu adalah hal yang diam-diam dikorbankan bila ketiganya dikunci. Untuk tim tiga orang, menambah orang di tengah jalan jarang menolong: orang baru perlu dijelaskan, dan penjelasan memakan waktu orang yang sedang sibuk. Frederick Brooks mengangkat hal ini dalam *The Mythical Man-Month*: menambah tenaga pada proyek software yang terlambat cenderung membuatnya lebih terlambat. Maka pada tim kecil, **cakupan** hampir selalu tuas yang paling berguna.

## 2.3 Memecah Pekerjaan

Orang jauh lebih buruk memperkirakan hal besar daripada hal kecil. Sebelum memperkirakan, pecah.

Permintaan: "laporan penjualan". Setelah ditanyakan, Dina ternyata ingin tahu dua hal: total pesanan per bulan, dan daftar pelanggan yang belum bayar. Pecahan:

1. Menghitung total pesanan per bulan dari data yang ada.
2. Menampilkan totalnya di satu layar.
3. Daftar pelanggan dengan sisa tagihan.
4. Menyaring menurut rentang tanggal.
5. Mengunduh sebagai berkas lembar kerja.

Sekarang setiap bagian bisa dibayangkan, dan muncul pertanyaan yang tadinya tersembunyi: apakah pesanan yang dibatalkan dihitung? Apakah "bulan" menurut tanggal pesan atau tanggal kirim? Jawaban pertanyaan itu bisa mengubah ukuran pekerjaan, dan lebih baik diketahui sekarang.

Aturan praktis: item yang diperkirakan lebih dari tiga atau empat hari kerja sebaiknya dipecah lagi. Kalau tidak bisa dipecah, itu tanda ia belum dipahami. Pecah menurut irisan yang bisa dipakai (bab 1.7), bukan menurut lapisan teknis.

### Cara membagi yang sering berhasil

Kalau sebuah item terasa tidak bisa dipecah, coba salah satu potongan berikut:

| Cara potong | Contoh |
|---|---|
| Menurut langkah alur | Catat pesanan dulu, ubah status kemudian, tagihan terakhir |
| Menurut variasi data | Satu jenis lilin per pesanan dulu, banyak jenis kemudian |
| Menurut kasus normal dan khusus | Pesanan biasa dulu, pembatalan dan retur kemudian |
| Menurut tingkat otomatis | Diskon diisi tangan dulu, aturan otomatis kemudian |
| Menurut pengguna | Dina dulu, karyawan lain dengan hak terbatas kemudian |

Potongan yang baik bisa dicoba sendiri dan memberi manfaat atau pelajaran. Potongan yang buruk, seperti "setengah layar", tidak bisa dinilai siapa pun.

Saat memecah, pakai dua daftar. Daftar pertama berisi pekerjaan. Daftar kedua berisi **pertanyaan terbuka**, masing-masing dengan nama orang yang bisa menjawab. Perkiraan atas item yang pertanyaannya belum terjawab harus diberi rentang lebih lebar, atau ditunda sampai jawabannya datang.

### Spike: membeli pengetahuan

Bila ketidakpastiannya teknis, jangan memperkirakan sambil menebak. Buat **spike**: percobaan singkat dengan batas waktu yang tegas, tujuannya menjawab satu pertanyaan, bukan menghasilkan produk. Contoh: "Maksimal 6 jam: apakah nota bisa dicetak dari ponsel ke printer kecil Pelita Jaya?" Hasilnya salah satu dari: bisa dengan cara ini, tidak bisa, atau masih belum tahu setelah 6 jam, yang juga informasi penting.

Kode spike sebaiknya dibuang atau ditulis ulang. Kalau dibiarkan menjadi bagian produk, kamu menabung technical debt (bab 4).

### Daftar asumsi

Setiap perkiraan berdiri di atas asumsi. Tulis, pendek saja:

```
Perkiraan laporan bulanan, asumsi:
- Data pesanan lama sudah punya tanggal kirim
- Tidak perlu hak akses berbeda per pengguna
- Unduhan cukup format lembar kerja biasa
- Bayu tidak ditarik ke proyek klien lain
```

Kalau asumsi gugur, perkiraan berubah, dan kamu punya alasan yang bisa ditunjukkan.

## 2.4 Estimasi Relatif

Manusia lebih baik membandingkan daripada mengukur mutlak. "Ini kira-kira dua kali yang kemarin" sering lebih akurat daripada "ini 17 jam".

### Story point dan ukuran kaus

**Story point** adalah angka relatif untuk ukuran pekerjaan, yang menggabungkan usaha, kerumitan, dan ketidakpastian. Skala yang umum: 1, 2, 3, 5, 8, 13. Jaraknya melebar karena ketidakpastian membesar; membedakan 12 dari 13 tidak bermakna.

Untuk tim yang tidak mau angka, ukuran kaus (S, M, L) cukup: S selesai dalam sehari, M dua sampai tiga hari, L harus dipecah.

Cara memilih patokan: ambil satu pekerjaan yang sudah selesai dan dipahami semua orang, misalnya "tambah kolom tanggal kirim", beri nilai 3. Item lain dibandingkan dengannya.

### Planning poker

Setiap orang memilih angka secara tertutup, lalu dibuka bersamaan. Kalau angkanya jauh berbeda, pemilik angka tertinggi dan terendah menjelaskan alasannya. Di Studio Kanvas, Sinta memberi 3 untuk "unduhan lembar kerja", Bayu memberi 8. Percakapannya mengungkap bahwa Bayu tahu data lama berisi nama pelanggan dengan ejaan tidak seragam. Itu informasi yang tidak akan muncul bila Raka hanya meminta satu angka dari satu orang.

Pembukaan serentak penting. Bila Raka menyebut "ini gampang, kan?" lebih dulu, angka berikutnya akan menempel pada ucapannya. Ini **penjangkaran**.

### Menjalankan sesi yang singkat

Susunan yang hemat waktu:

1. Pemilik item menjelaskan masalah dan kriteria selesai, maksimal dua menit.
2. Pertanyaan klarifikasi, tanpa menyebut angka.
3. Setiap orang memilih diam-diam, lalu dibuka serentak.
4. Bila selisih satu tingkat skala, ambil yang lebih tinggi dan lanjut.
5. Bila selisihnya jauh, dengarkan ujung tertinggi dan terendah, lalu pilih ulang sekali.
6. Bila masih jauh, item itu belum siap: pecah, tulis pertanyaannya, atau jadwalkan spike.

Batasi sekitar lima sampai sepuluh menit per item. Yang memperkirakan adalah orang yang akan mengerjakan. Pemimpin atau penjual boleh menjawab pertanyaan, tetapi tidak ikut memilih angka, apalagi mengoreksinya. Di tim dua pengembang, cara ini tetap berguna: cukup dua jari yang diangkat bersamaan.

Simpan catatan singkat alasan di balik angka, terutama bila ada perdebatan. Sebulan kemudian, "kami memberi 8 karena ejaan nama pelanggan tidak seragam" jauh lebih berguna daripada angka 8 saja.

### Kecepatan dan batas pemakaiannya

**Velocity** adalah jumlah poin yang selesai per sprint. Contoh enam sprint terakhir (ilustrasi): 18, 23, 15, 21, 19, 24.

```
Jumlah = 120, rata-rata = 20 poin per sprint
```

Bila sisa backlog 130 poin:

```
Dengan rata-rata : 130 / 20 = 6,5 sprint
Dengan terendah  : 130 / 15 = 8,7 sprint
Dengan tertinggi : 130 / 24 = 5,4 sprint
```

Sampaikan sebagai "kira-kira 6 sampai 9 sprint", bukan "6,5 sprint". Velocity berguna untuk perencanaan tim sendiri. Jangan memakainya untuk membandingkan tim atau menilai individu: angka poin tidak sebanding, dan orang akan menaikkannya. Angka yang dijadikan target berhenti mengukur.

### Kapan tidak perlu mengestimasi

Kalau item sudah dipecah kecil dan ukurannya relatif seragam, menghitung **jumlah item** selesai per minggu sering cukup untuk meramal. Menghabiskan dua jam rapat untuk memberi poin pada item yang semuanya berukuran serupa adalah pemborosan.

## 2.5 Estimasi Tiga Titik

Untuk item yang penting atau tidak pasti, minta tiga angka:

- **O** (optimistis): semua lancar, tetapi masih masuk akal.
- **M** (paling mungkin).
- **P** (pesimistis): hal yang biasa mengganggu terjadi, tanpa bencana.

Rumus yang lazim (dari tradisi teknik PERT):

```
Perkiraan  E  = (O + 4M + P) / 6
Simpangan  SD = (P - O) / 6
```

### Contoh: empat item

| Item | O | M | P | E | SD | Varians |
|---|---|---|---|---|---|---|
| Daftar tagihan | 4 | 6 | 14 | 7 | 1,67 | 2,78 |
| Laporan bulanan | 6 | 10 | 20 | 11 | 2,33 | 5,44 |
| Penyaring tanggal | 2 | 3 | 10 | 4 | 1,33 | 1,78 |
| Unduhan data | 8 | 12 | 28 | 14 | 3,33 | 11,11 |
| Total | | | | 36 | | 21,11 |

Satuan jam. Perhatikan bahwa E lebih besar daripada M di setiap baris, karena ekor pesimistisnya panjang: pekerjaan bisa terlambat jauh, jarang selesai jauh lebih cepat. Menjumlahkan angka "paling mungkin" (31 jam) akan terlalu rendah.

Untuk total, jumlahkan E, lalu jumlahkan **varians** (bukan SD), dan ambil akarnya:

```
E total  = 36 jam
SD total = akar(21,11) = 4,59 jam
E + 1 SD = 36 + 4,59 = 40,6 jam
E + 2 SD = 36 + 9,19 = 45,2 jam
```

Secara kasar, bila sebaran totalnya mendekati normal, "E + 1 SD" tercapai sekitar 84 dari 100 kali. Tetapi hati-hati: rumus ini mengandaikan item saling **tidak bergantung**. Di tim kecil, anggapan itu sering salah. Kalau penyebab keterlambatan sama, misalnya data lama yang berantakan atau Bayu yang tersita klien lama, beberapa item molor bersamaan dan rentang nyata lebih lebar. Pakai hasil hitungan sebagai titik awal percakapan, bukan jaminan.

Manfaat terbesar tiga titik sering ada pada pertanyaan "apa yang membuatnya jadi P?" Jawabannya adalah daftar risiko yang bisa ditangani lebih dulu.

### Cara bertanya agar tiga angkanya jujur

Urutan pertanyaan memengaruhi jawaban. Tanyakan P lebih dulu: "Bayangkan dua minggu lagi ini belum selesai. Apa yang terjadi, dan jadi berapa lama?" Lalu O, baru M. Bila M ditanyakan pertama, O dan P cenderung hanya digeser sedikit dari sana.

Teknik membayangkan kegagalan yang sudah terjadi ini dikenal sebagai **pre-mortem**. Di tingkat proyek, lakukan 20 menit: setiap orang menulis sendiri alasan proyek molor, lalu digabung. Contoh hasil di Studio Kanvas (ilustrasi):

| Penyebab yang dibayangkan | Tindakan sekarang | Pemilik |
|---|---|---|
| Data pesanan lama tidak rapi | Minta salinan contoh tanpa data sensitif di minggu pertama | Bayu |
| Dina sibuk di musim ramai | Jadwalkan waktu coba sebelum musim | Raka |
| Klien lama error beruntun | Giliran jaga dan cadangan | Raka |
| Tampilan diubah berkali-kali | Sketsa disetujui sebelum dikodekan | Sinta |

Kesalahan yang sering terjadi: P diisi M ditambah sedikit; O diisi angka mustahil; dan ketiganya diberikan oleh orang yang tidak akan mengerjakan. Bila kamu mendelegasikan pekerjaan, minta pelaksananya yang menyebut angka, lalu tanyakan asumsinya, bukan menawar angkanya.

## 2.6 Meramal dari Catatan

Perkiraan dari ingatan cenderung optimistis. Catatan sendiri lebih jujur.

### Throughput mingguan

Misalkan Sinta dan Bayu mencatat jumlah item kecil yang selesai tiap minggu selama 12 minggu (ilustrasi):

```
3, 5, 4, 2, 6, 4, 0, 5, 3, 4, 5, 3
```

Totalnya 44 item, rata-rata 3,67 per minggu. Minggu dengan angka 0 (libur dan insiden) dibiarkan, karena hal semacam itu akan terjadi lagi.

Pertanyaan: kapan 30 item yang tersisa selesai? Jawaban rata-rata: 30 / 3,67 = sekitar 8,2 minggu. Tetapi rata-rata hanya memberi peluang kira-kira separuh.

### Simulasi sederhana

Gagasan **simulasi Monte Carlo**: untuk tiap minggu di masa depan, ambil acak salah satu dari 12 angka masa lalu, jumlahkan sampai mencapai 30, catat berapa minggu. Ulangi ribuan kali. Hasil dari simulasi dengan data di atas:

| Selesai dalam | Peluang kira-kira |
|---|---|
| 7 minggu atau kurang | 18% |
| 8 minggu atau kurang | 51% |
| 9 minggu atau kurang | 78% |
| 10 minggu atau kurang | 92% |
| 11 minggu atau kurang | 98% |

Membacanya: menjanjikan 8 minggu sama dengan melempar koin. Menjanjikan 10 minggu cukup aman. Angka "85% yakin" berada di sekitar 10 minggu (hasil 9 minggu masih di bawah 85%).

Arah sebaliknya juga berguna: bila tenggat 8 minggu, berapa item bisa dijanjikan? Dalam simulasi yang sama, sekitar 90% kemungkinan menyelesaikan minimal 24 item, sekitar 81% untuk minimal 26, dan hanya sekitar 59% untuk minimal 29.

Kamu bisa melakukannya di lembar kerja: satu kolom acak dari data lama (fungsi indeks dan angka acak), jumlahkan, hitung ulang berkali-kali. Untuk latihan manual, tulis 12 angka di kertas kecil, undi, kembalikan, dan ulangi 20 kali.

Syarat agar ramalan bermakna:

- Item di daftar kurang lebih setara ukurannya dengan item masa lalu.
- Tim dan cara kerjanya tidak berubah besar.
- Daftar 30 item itu lengkap. Kenyataannya, pekerjaan baru muncul di tengah jalan. Tambahkan perkiraan pertumbuhan daftar dari pengalamanmu, misalnya 30 item menjadi 36, dan ramalkan dengan 36.

### Membuatnya di lembar kerja

Langkahnya:

1. Kolom A: 12 angka throughput mingguan.
2. Satu baris untuk satu percobaan. Tiap sel di baris itu mengambil satu angka acak dari kolom A, misalnya dengan menggabungkan fungsi INDEX dan RANDBETWEEN (nama fungsi bisa berbeda antar aplikasi).
3. Di sampingnya, jumlah berjalan. Catat minggu pertama ketika jumlah mencapai target.
4. Salin baris itu 500 sampai 1.000 kali.
5. Hitung berapa persen baris yang mencapai target pada minggu ke-8, ke-9, dan seterusnya.

Gunakan cukup banyak kolom minggu, misalnya 30, karena minggu bernilai 0 bisa memperpanjang percobaan.

Contoh pengaruh daftar yang tumbuh. Bila 30 item diperkirakan menjadi 36, hasil simulasi dengan data yang sama kira-kira: 9 minggu atau kurang 31%, 10 minggu 61%, 11 minggu 83%, 12 minggu 94%. Janji dengan keyakinan sekitar 85% bergeser dari 10 minggu menjadi sekitar 12 minggu. Enam item tambahan yang "kecil-kecil" berharga dua minggu. Karena itu setiap item baru perlu disebut kepada peminta, lengkap dengan akibatnya.

### Sedikit data lebih baik daripada nihil

Dengan hanya empat atau lima minggu data, rentangnya lebar dan kurang andal, tetapi tetap lebih berguna daripada tebakan tanpa dasar. Sebutkan bahwa datanya sedikit, dan perbarui tiap minggu.

## 2.7 Bias yang Membuat Perkiraan Meleset

Daniel Kahneman dan Amos Tversky menggambarkan **kesalahan perencanaan** (planning fallacy): kita cenderung memperkirakan berdasarkan skenario ideal tugas di depan mata dan mengabaikan seberapa sering tugas serupa dulu molor.

Obatnya disebut **pandangan dari luar** atau **kelas acuan**: cari pekerjaan sejenis yang sudah selesai, lihat lamanya sebenarnya, mulai dari angka itu, baru sesuaikan.

Contoh. Bayu memperkirakan integrasi layanan pesan 3 hari. Raka membuka catatan tiga integrasi sebelumnya: 6, 8, dan 5 hari. Rata-rata 6,3. Perkiraan 3 hari butuh alasan kuat: apa yang membuat yang ini berbeda? Kalau tidak ada, pakai rentang 5 sampai 8 hari.

Bias lain yang perlu dikenali:

- **Penjangkaran**: angka pertama yang disebut menarik angka berikutnya.
- **Ingin menyenangkan**: menjawab sesuai harapan penanya, terutama kepada atasan atau klien.
- **Lupa pekerjaan sekitar**: uji, perbaikan setelah dicoba, rilis, dokumentasi, dan penjelasan ke pengguna.
- **Optimisme pada teknologi baru**: waktu belajar tidak dihitung.

Untuk pekerjaan sekitar, buat daftar periksa dan tambahkan sebelum menyebut angka. Kalau catatanmu menunjukkan pekerjaan "inti" 20 jam biasanya menjadi 30 jam seluruhnya, pengalinya 1,5. Pakai pengali dari catatanmu sendiri, bukan angka dari buku.

## 2.8 Cadangan dan Cakupan

### Cadangan yang terlihat

Cadangan adalah waktu atau kapasitas untuk hal yang pasti terjadi tetapi belum diketahui bentuknya. Ada dua cara:

- Cadangan tersembunyi: setiap orang menambah angka pada perkiraannya. Hasilnya tidak terlihat, sering terpakai habis, dan tidak bisa dibicarakan.
- Cadangan terbuka: perkiraan dibuat jujur, lalu satu cadangan diletakkan di tingkat proyek dan dipantau.

Cadangan terbuka lebih baik. Contoh: jumlah E empat item = 36 jam, cadangan dari selisih E + 1 SD = sekitar 5 jam, total rencana 41 jam. Pantau pemakaiannya: bila 4 jam dari 5 sudah habis saat baru dua item selesai, itu peringatan dini.

### Wajib, sebaiknya, boleh

Susun cakupan dalam tiga lapis (dikenal juga sebagai bagian dari metode MoSCoW):

| Lapis | Isi (contoh laporan) | Aturan |
|---|---|---|
| Wajib | Total per bulan, daftar tagihan | Tanpa ini tidak berguna; dijanjikan |
| Sebaiknya | Penyaring tanggal | Diusahakan; bisa menyusul |
| Boleh | Unduhan lembar kerja | Hanya bila ada sisa |

Komitmenlah pada lapis wajib dengan cadangan. Bila semua item dinyatakan wajib, kamu tidak punya ruang untuk satu kejutan pun. Kesepakatan tentang urutan pelepasan harus dibuat **sebelum** tekanan, ketika orang masih bisa berpikir jernih. Urutan prioritasnya sendiri dibahas di TEC1 bab 4.

### Dari jam usaha ke tanggal kalender

Perkiraan 41 jam bukan berarti "41 jam lagi". Untuk mengubahnya menjadi tanggal, kamu perlu tahu berapa jam yang benar-benar tersedia untuk pekerjaan itu setiap minggu, sesudah rapat, dukungan, dan proyek lain (bab 1.3).

```
Durasi (minggu) = jam usaha / jam tersedia per minggu
```

Bila Sinta dan Bayu bersama-sama punya 20 jam per minggu untuk fitur ini, 41 jam berarti sekitar 2,1 minggu. Bila di tengah jalan klien lama menyita separuhnya sehingga tinggal 10 jam, durasinya menjadi 4,1 minggu, walaupun perkiraan usahanya tidak salah sedikit pun. Banyak janji gagal di bagian ini, bukan di perkiraan jamnya.

Tiga hal yang perlu diperiksa sebelum menyebut tanggal:

- Apakah ada libur, acara keluarga, atau musim ramai di pabrik yang juga menyita waktu kamu?
- Apakah pekerjaan bisa dibagi dua orang? Dua puluh jam kerja satu orang belum tentu selesai dalam sepuluh jam oleh dua orang, apalagi bila langkahnya berurutan.
- Di mana pekerjaan menunggu pihak lain? Waktu tunggu itu ditambahkan terpisah, bukan dilebur ke jam usaha.

Kalau kamu sendiri punya 8 sampai 10 jam per minggu untuk belajar, kamu sudah mengenal masalah ini: rencana yang dibuat dalam satuan jam harus diletakkan di kalender yang penuh hal lain.

### Banyak proyek sekaligus

Tim kecil jarang punya satu proyek. Bila tiga proyek dijalankan bersamaan dengan kapasitas dibagi rata, ketiganya selesai di akhir. Bila dikerjakan berurutan, dua di antaranya selesai jauh lebih awal dan yang terakhir tidak lebih lambat. Misalkan tiga pekerjaan yang masing-masing butuh 2 minggu kapasitas penuh tim: dibagi rata, semuanya selesai di minggu ke-6; berurutan, selesai di minggu ke-2, ke-4, dan ke-6. Perpindahan konteks membuat versi pertama biasanya lebih buruk lagi. Kalau semua klien "harus jalan", jujurlah tentang tanggal masing-masing dan tentukan urutannya.

## 2.9 Membuat dan Menyampaikan Komitmen

### Bentuk komitmen yang baik

Komitmen yang baik menyebut apa, kapan, dengan asumsi apa, seberapa yakin, dan kapan diperbarui.

Buruk: "Siap, minggu depan beres."

Baik: "Daftar tagihan dan total bulanan kami serahkan untuk dicoba paling lambat Jumat tanggal 16. Penyaring tanggal kemungkinan menyusul di minggu berikutnya. Ini mengandaikan data tanggal kirim sudah lengkap; akan kami pastikan paling lambat Senin, dan kalau belum, saya kabari hari itu dengan pilihannya."

### Komitmen bertahap

Untuk proyek panjang, jangan menjanjikan semuanya di awal. Janjikan tahap pertama dengan tegas, dan untuk sisanya beri rentang serta tanggal kapan rentang itu dipersempit. "Tahap 1 selesai 3 minggu. Setelah itu, saya bisa memberi tanggal tahap 2 dengan lebih pasti."

### Kabar terlambat

Aturan sederhana: beri tahu saat kamu **tahu**, bukan saat tenggat tiba. Isi kabar:

1. Apa yang berubah dan mengapa, singkat dan faktual.
2. Apa yang sudah selesai.
3. Dua atau tiga pilihan, dengan akibat masing-masing.
4. Rekomendasimu.
5. Kapan kabar berikutnya.

Contoh: "Data lama ternyata tidak punya tanggal kirim pada sekitar sepertiga pesanan. Daftar tagihan sudah selesai. Pilihan: (a) laporan bulanan memakai tanggal pesan, selesai sesuai jadwal; (b) Dina melengkapi tanggal dulu, mundur sekitar satu minggu. Saya sarankan (a) dengan label jelas, lalu (b) menyusul. Kabar berikutnya Rabu."

Jangan menutupi keterlambatan dengan mengurangi mutu diam-diam. Klien yang menerima produk "tepat waktu" tetapi tagihannya salah hitung tidak merasa ditolong.

### Perkiraan diperbarui

Setiap minggu, lihat: item selesai, item baru, asumsi gugur, dan cadangan terpakai. Ramalkan ulang. Perubahan perkiraan bukan kegagalan; menyimpan perkiraan lama yang sudah jelas salah adalah kegagalan.

### Menjawab "kapan?" di tempat

Kamu sering ditanya mendadak. Siapkan tiga jawaban:

- Sudah ada data: "Berdasarkan laju kami, kemungkinan besar paling lambat minggu ketiga bulan depan. Saya pastikan lagi Jumat."
- Perlu memahami dulu: "Saya belum bisa jujur memberi tanggal. Besok sore saya kabari rentangnya, sesudah cek dua hal."
- Penanya memaksa: "Tebakan kasar, bukan janji: antara dua sampai lima minggu. Lebarnya karena kami belum melihat datanya."

Jawaban ketiga sengaja menyebut rentang lebar. Bila penanya hanya mengingat angka terkecil, kirim pesan tertulis sesudahnya yang memuat rentang dan alasannya.

### Sisi pemimpin: menerima perkiraan

Cara kamu menerima perkiraan menentukan kejujuran perkiraan berikutnya. Bandingkan dua tanggapan atas "mungkin seminggu". Yang pertama: "Lama sekali, tiga hari bisa, ya?" Bayu akan menjawab "bisa", dan kamu baru saja membuat angka yang tidak didukung apa pun. Yang kedua: "Apa yang paling memakan waktu? Kalau saya hanya perlu daftarnya dulu, jadi berapa?" Pertanyaan kedua mencari pilihan cakupan yang nyata.

Ketika perkiraan meleset, tanyakan "apa yang tidak kita ketahui waktu itu?" bukan "kenapa kamu salah?". Kalau penyebabnya pekerjaan yang kamu sisipkan, akui. Ketika orang melapor lebih awal bahwa sesuatu akan terlambat, ucapkan terima kasih sebelum membahas perbaikan; hal itu menentukan apakah lain kali ia melapor lagi.

### Contoh lengkap: rencana laporan untuk Pelita Jaya

Berikut gabungan semua langkah dalam satu halaman, memakai angka dari tabel tiga titik (ilustrasi).

```
Tujuan     : Dina tahu total pesanan bulanan dan siapa yang belum bayar
Wajib      : daftar tagihan (E 7 jam), laporan bulanan (E 11 jam)
Sebaiknya  : penyaring tanggal (E 4 jam)
Boleh      : unduhan data (E 14 jam)
Total E    : 36 jam; dengan cadangan sekitar 5 jam: 41 jam
Kapasitas  : sekitar 20 jam per minggu untuk pekerjaan ini
Rentang    : 2 sampai 3 minggu untuk semuanya
Janji      : lapis wajib bisa dicoba di akhir minggu kedua
Asumsi     : tanggal kirim lengkap; Bayu tidak ditarik lebih dari 1 hari
Pembaruan  : setiap Jumat
Pelepasan  : unduhan lebih dulu, lalu penyaring
```

Hitungannya: 41 jam dibagi 20 jam per minggu sekitar 2,1 minggu, sedangkan lapis wajib hanya 18 jam ditambah cadangan. Janji dibuat pada akhir minggu kedua, bukan akhir minggu pertama, walaupun 18 jam secara hitungan muat dalam satu minggu. Sebabnya, waktu kalender juga memuat menunggu: Dina mencoba, memberi masukan, lalu diperbaiki. Perkiraan jam usaha tidak sama dengan lead time (bab 1.2).

### Komitmen di dalam tim dan ke luar

Tidak semua janji sama beratnya. Membedakannya membuat tim berani jujur.

| Tingkat | Contoh | Bila meleset |
|---|---|---|
| Rencana harian | "Hari ini saya coba selesaikan saringan" | Sebut di daily, sesuaikan |
| Sprint Goal | "Akhir sprint, Dina bisa melihat pesanan mendesak" | Bahas cakupan secepatnya, belajar di retro |
| Janji ke luar | "Versi untuk dicoba diserahkan tanggal 16" | Kabari peminta dengan pilihan; bisa berdampak pada uang dan kepercayaan |

Rencana harian yang diperlakukan seperti sumpah membuat orang menyembunyikan hambatan. Sebaliknya, janji ke luar yang diperlakukan seperti rencana harian membuat klien berhenti percaya. Tetapkan siapa yang boleh membuat janji ke luar; di Studio Kanvas, hanya Raka, dan hanya sesudah bertanya kepada orang yang akan mengerjakan.

Sebelum mengirim janji ke luar, periksa lima hal: cakupan tertulis dan dipahami peminta; rentang dari pelaksana, bukan dari ingatan penjual; kapasitas di kalender pada minggu-minggu tersebut; apa yang dibutuhkan dari peminta dan paling lambat kapan, misalnya data contoh atau waktu mencoba; dan tanggal kabar berikutnya. Kebutuhan dari peminta sering terlupa. Bila Dina baru punya waktu mencoba sesudah musim ramai, tanggal selesai yang tidak memperhitungkannya hanya akan menghasilkan produk yang "selesai" tetapi belum pernah disentuh penggunanya.

## 2.10 Proyek Klien: Harga Tetap atau Berdasarkan Waktu

Studio Kanvas juga mengerjakan proyek klien, dan cara menagih menentukan siapa menanggung salah perkiraan.

| Cara | Risiko ketidakpastian ada pada | Cocok bila |
|---|---|---|
| Harga tetap | Pengembang | Cakupan jelas dan kecil |
| Waktu dan bahan | Klien | Cakupan akan berubah, ada kepercayaan dan laporan rutin |
| Bertahap | Dibagi | Proyek baru atau tidak pasti: tahap penemuan dulu, lalu harga tahap berikutnya |

Untuk harga tetap, hitung dengan rentang, bukan angka terbaik. Contoh: E = 120 jam, SD = 15 jam, biaya waktu Rp150.000 per jam (ilustrasi, bukan harga pasar).

```
Biaya perkiraan  = 120 x 150.000 = 18.000.000
Biaya di E + 1 SD = 135 x 150.000 = 20.250.000
```

Harga yang hanya menutup 18.000.000 rugi pada hampir separuh kemungkinan. Harga perlu menutup rentang dan memberi margin, atau cakupannya dibatasi. Tuliskan batas cakupan, jumlah putaran revisi, apa yang dianggap perubahan, dan cara menyetujuinya. Isi kontrak sebaiknya ditinjau orang yang paham hukum; bab ini bukan nasihat hukum, dan bab 7 membahas kontrak dari sisi pembeli jasa.

## 2.11 Mencatat dan Mengalibrasi

Kamu tidak bisa memperbaiki perkiraan tanpa membandingkannya dengan hasil. Buat lembar sederhana:

| Item | Rentang perkiraan | Aktual | Di dalam rentang? | Penyebab bila tidak |
|---|---|---|---|---|
| Kolom tanggal | 4-8 jam | 6 | Ya | |
| Daftar tagihan | 6-12 jam | 17 | Tidak | Data lama ganda |
| Unduhan | 8-20 jam | 14 | Ya | |

**Kalibrasi** berarti: kalau kamu menyatakan "80% yakin", kira-kira 80 dari 100 pernyataan semacam itu terbukti benar. Bila rentangmu hanya kena 40%, rentangmu terlalu sempit. Lebarkan. Bila selalu 100%, mungkin terlalu lebar hingga tidak berguna.

Pakai catatan untuk belajar, bukan menghukum. Begitu selisih dipakai untuk memarahi, orang akan menggelembungkan angka, dan datamu rusak.

### Membaca lembar setelah beberapa minggu

Contoh delapan item (ilustrasi). Rentang adalah O sampai P, E dihitung dari tiga titik, semuanya dalam jam.

| Item | Rentang O-P | E | Aktual | Di dalam rentang |
|---|---|---|---|---|
| 1 | 4-8 | 6 | 6 | Ya |
| 2 | 6-12 | 9 | 17 | Tidak |
| 3 | 8-20 | 14 | 14 | Ya |
| 4 | 3-6 | 4 | 5 | Ya |
| 5 | 5-10 | 7 | 9 | Ya |
| 6 | 8-16 | 11 | 10 | Ya |
| 7 | 2-5 | 3 | 3 | Ya |
| 8 | 6-10 | 8 | 12 | Tidak |

```
Di dalam rentang  = 6 / 8 = 75%
Total E           = 62 jam
Total aktual      = 76 jam
Rasio aktual / E  = 76 / 62 = 1,23
```

Dua item meleset ke atas, tidak ada ke bawah. Rata-rata pekerjaan memakan sekitar 23% lebih lama daripada E. Langkah yang masuk akal: cari penyebab item 2 dan 8, lihat apakah jenisnya sama (misalnya keduanya menyentuh data lama), lalu lebarkan P untuk jenis itu. Delapan item terlalu sedikit untuk menetapkan pengali tetap; kumpulkan lagi sebelum menyimpulkan. Rasio total juga sangat dipengaruhi satu item besar, di sini item 2.

### Bila asisten AI ikut mengerjakan

Alat bantu kode berbasis AI bisa mempercepat penulisan, tetapi pengaruhnya berbeda-beda antar pekerjaan. Waktu memahami masalah, memeriksa hasil, menguji, dan memperbaiki tetap ada, dan bisa membesar bila hasilnya tampak benar tetapi keliru. Jangan memotong perkiraan hanya karena alatnya ada. Catat item yang memakai bantuan itu secara terpisah, bandingkan setelah beberapa minggu, dan sesuaikan dari data sendiri.

## 2.12 Studi Kasus

### Kasus 1: "Gampang, kan?"

Klien bertanya apakah tombol "kirim nota lewat pesan" bisa ditambahkan. Raka menjawab "gampang, besok". Ternyata perlu memilih layanan pengirim, memformat nota, menangani nomor yang salah, dan memastikan pelanggan setuju menerima pesan. Selesai sembilan hari kemudian.

Yang salah bukan lamanya, tetapi janji sebelum memahami. Jawaban yang baik: "Saya cek dulu, kabari besok sore dengan rentang." Lalu pecah, lakukan spike bila perlu, dan tulis asumsi. Juga periksa sisi privasi dan persetujuan penerima pesan (cek aturan terbaru).

### Kasus 2: Tenggat Pameran

Pelita Jaya akan ikut pameran enam minggu lagi dan Dina ingin aplikasi pesanan siap dipakai di stan. Ramalan: seluruh daftar butuh 9 minggu pada keyakinan 85%. Pilihan yang tidak jujur: berkata "siap" lalu lembur. Pilihan baik: target dipegang (pameran tidak bisa digeser), cakupan diubah. Wajib: catat pesanan dan lihat daftar di satu ponsel. Ditunda: laporan, multi-pengguna, unduhan. Ramalkan ulang untuk cakupan kecil itu, sisakan cadangan, dan siapkan cara manual (formulir kertas) bila aplikasi bermasalah di stan.

### Kasus 3: Angka yang Berubah Menjadi Janji

Di rapat, Bayu berkata "mungkin dua minggu kalau lancar". Raka menulis "2 minggu" di lembar rencana, lalu di proposal klien. Tiga minggu kemudian Bayu disalahkan.

Perbaikan ada pada aturan, bukan pada Bayu: perkiraan ditulis sebagai rentang beserta asumsi; hanya Raka yang boleh membuat komitmen ke luar, sesudah memeriksa perkiraan tim dan cadangan; istilah "perkiraan" dan "janji" tidak dipertukarkan. Raka juga sebaiknya meminta maaf karena mengubah dugaan menjadi janji tanpa bertanya.

## 2.13 Kesalahan Umum

1. **Memberi satu angka tanpa rentang.** Penanya menganggapnya pasti.
2. **Memperkirakan sebelum paham.** Jawaban spontan di lorong menjadi janji.
3. **Hanya menghitung waktu menulis kode.** Uji, revisi, rilis, dan penjelasan terlupa.
4. **Menjumlahkan angka "paling mungkin".** Total menjadi terlalu rendah.
5. **Menjumlahkan SD langsung**, atau menganggap item yang saling bergantung tidak bergantung.
6. **Memakai velocity untuk menilai orang.** Angkanya segera menggembung.
7. **Menekan perkiraan supaya cocok dengan target.** Pekerjaan tidak mengecil.
8. **Semua item dinyatakan wajib.** Tidak ada ruang untuk kejutan.
9. **Menunda kabar buruk** dengan harapan bisa dikejar.
10. **Tidak pernah membandingkan perkiraan dengan hasil.**

## Rangkuman

Perkiraan adalah dugaan dengan ketidakpastian, target adalah keinginan bisnis, komitmen adalah janji. Jaga ketiganya terpisah, dan bila perkiraan tidak cocok dengan target, ubah cakupan, tanggal, atau risiko, bukan angkanya. Ketidakpastian berkurang lewat tindakan: memecah pekerjaan, mencoba dengan batas waktu, melihat data asli, dan menulis asumsi.

Estimasi relatif dan planning poker memunculkan perbedaan pengetahuan. Tiga titik memberi rentang, dengan catatan item sering tidak independen. Catatan throughput dan simulasi sederhana mengubah "kapan selesai?" menjadi peluang. Lawan kesalahan perencanaan dengan kelas acuan. Letakkan cadangan secara terbuka, sepakati lapis cakupan sebelum tekanan, sampaikan komitmen dengan asumsi dan jadwal pembaruan, kabari keterlambatan lebih awal, dan kalibrasi dari catatanmu.

## Glosarium

- **Perkiraan**: dugaan jujur tentang ukuran atau durasi beserta ketidakpastiannya.
- **Target**: tanggal atau batas yang diinginkan karena alasan bisnis.
- **Komitmen**: janji yang punya konsekuensi.
- **Kerucut ketidakpastian**: gambaran rentang yang menyempit saat pengetahuan bertambah.
- **Spike**: percobaan singkat berbatas waktu untuk menjawab satu pertanyaan.
- **Story point**: angka relatif ukuran pekerjaan.
- **Planning poker**: estimasi kelompok dengan angka tertutup lalu dibuka bersama.
- **Velocity**: poin selesai per sprint.
- **Estimasi tiga titik**: perkiraan dari nilai optimistis, paling mungkin, dan pesimistis.
- **Throughput**: item selesai per satuan waktu.
- **Simulasi Monte Carlo**: ramalan dengan pengambilan acak berulang dari data lalu.
- **Kesalahan perencanaan**: kecenderungan memperkirakan terlalu optimistis.
- **Kelas acuan**: kumpulan pekerjaan sejenis yang hasilnya dipakai sebagai titik awal.
- **Penjangkaran**: pengaruh angka pertama pada angka berikutnya.
- **Cadangan**: ruang terbuka untuk hal yang tidak diketahui.
- **Kalibrasi**: kesesuaian antara tingkat keyakinan dan kenyataan.

## Soal Latihan

### A. Konsep

1. Bedakan perkiraan, target, dan komitmen dengan contoh dari usahamu.
2. Mengapa kerucut ketidakpastian tidak menyempit sendiri? Sebutkan dua tindakan yang menyempitkannya.
3. Mengapa angka dibuka serentak dalam planning poker, dan apa gunanya perbedaan angka?
4. Jelaskan pandangan dari luar (kelas acuan) sebagai obat kesalahan perencanaan.
5. Mengapa cadangan terbuka lebih baik daripada cadangan tersembunyi?

### B. Hitungan dan Penerapan

6. Item dengan O = 3, M = 5, P = 13 jam. Hitung E, SD, dan jelaskan mengapa E lebih besar daripada M.
7. Tiga item: (O, M, P) = (3, 5, 13), (5, 8, 17), (6, 9, 18). Hitung E total, SD total, dan E + 1 SD. Sebutkan asumsinya.
8. Velocity lima sprint: 14, 20, 17, 12, 22. Sisa backlog 102 poin. Berapa rata-rata, dan berapa sprint dengan rata-rata, terendah, dan tertinggi? Bagaimana kamu menyampaikannya?
9. Dengan tabel peluang di bab 2.6 (30 item), berapa minggu yang kamu janjikan bila klien ingin keyakinan minimal 85%? Bila klien ingin 8 minggu, apa yang bisa kamu tawarkan?
10. Proyek harga tetap: E = 80 jam, SD = 12 jam, biaya waktu Rp150.000 per jam (ilustrasi). Hitung biaya pada E dan pada E + 1 SD. Harga yang ditawarkan Rp13.000.000: apa penilaianmu?

### C. Kasus

11. Klien minta fitur "sinkron dengan lembar kerja" dalam dua minggu. Kamu belum pernah mengerjakannya dan klien menekan minta jawaban hari ini. Susun jawabanmu dan rencana tiga hari ke depan.
12. Di minggu ketiga dari enam minggu, baru 9 dari 30 item selesai dan 4 item baru muncul. Buat ramalan kasar, pilihan untuk klien, dan isi pesan yang akan kamu kirim.

## Tugas Lapangan: Buku Perkiraan Empat Minggu

1. Pilih minimal delapan pekerjaan nyata, boleh non-software (pesanan lilin, perbaikan cetakan, pembuatan konten).
2. Untuk tiap pekerjaan, tulis O, M, P sebelum mulai, beserta asumsinya. Kalau dikerjakan orang lain, minta ia sendiri yang memperkirakan, secara tertutup dari tebakanmu.
3. Catat lama aktual dan penyebab selisih.
4. Setelah empat minggu, hitung berapa persen jatuh di antara O dan P, rata-rata rasio aktual terhadap E, dan tiga penyebab selisih tersering.
5. Catat jumlah item selesai per minggu, lalu ramalkan kapan sisa daftarmu selesai, sebagai rentang dan tingkat keyakinan.
6. Tulis satu halaman: aturan timmu tentang cara memperkirakan, siapa yang boleh berjanji ke luar, dan kapan perkiraan diperbarui.

Jangan memakai catatan untuk menilai orang. Sampaikan tujuan itu sebelum mulai.

## Bacaan Lanjutan

- Steve McConnell, *Software Estimation: Demystifying the Black Art*.
- Mike Cohn, *Agile Estimating and Planning*.
- Daniel S. Vacanti, *When Will It Be Done?*.
- Daniel Kahneman, *Thinking, Fast and Slow* (bagian tentang pandangan dari luar).
- Frederick P. Brooks, *The Mythical Man-Month*.
