# Bab 6. Requirement: User Story dan Acceptance Criteria

> TEC1 Product Management, bab 6. Menemukan masalah dibahas di bab 2, memilih prioritas di bab 4, dan menyusun roadmap di bab 5. Bab ini menerjemahkan satu butir "Sekarang" di roadmap menjadi uraian yang bisa dibangun dan diperiksa. Peluncuran dibahas di bab 7 dan metrik di bab 8. Praktik tim engineering, estimasi, dan keamanan dibahas lebih dalam di TEC3. Semua usaha contoh fiktif dan semua angka adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan untuk apa requirement ditulis dan seberapa rinci seharusnya.
2. Menulis user story yang menyebut pengguna, kebutuhan, dan alasannya.
3. Menilai dan memecah story yang terlalu besar menjadi irisan yang bernilai.
4. Menyusun peta story untuk menentukan versi pertama.
5. Menulis acceptance criteria yang bisa diuji, termasuk kasus gagal dan kasus tepi.
6. Menuliskan aturan bisnis, kebutuhan non-fungsional, dan perlindungan data.
7. Membedakan acceptance criteria dari definition of done.
8. Menerima hasil kerja orang lain, atau alat AI, dengan pemeriksaan yang jelas.

## Cara Belajar Bab Ini

Siapkan sembilan jam: empat jam membaca sambil menulis ulang contoh dengan kata-katamu, dua jam soal, tiga jam tugas lapangan. Siapkan satu pekerjaan nyata yang pernah kamu minta kepada orang lain dan hasilnya tidak sesuai harapan. Simpan contoh itu; hampir semua bagian bab ini menjelaskan sesuatu yang hilang dari permintaan tersebut.

Kalau kamu terbiasa mendelegasikan, bab ini akan terasa dekat. Perbedaan antara delegasi yang berhasil dan yang berputar-putar sering hanya pada satu hal: apakah penerima tahu kapan pekerjaannya dianggap selesai.

## 6.1 Untuk Apa Requirement

**Requirement** adalah pernyataan tentang apa yang harus bisa dilakukan atau dipenuhi oleh produk, beserta alasannya, sehingga orang lain dapat membangun dan memeriksanya. Ia bukan kontrak yang mengunci setiap detail, dan bukan pula catatan longgar yang bisa ditafsirkan apa saja.

Requirement yang baik melakukan tiga pekerjaan:

- Menyamakan pemahaman sebelum uang dan waktu dikeluarkan.
- Memberi ruang kepada pembangun untuk memilih cara terbaik.
- Menjadi dasar pemeriksaan ketika hasil diserahkan.

### Biaya salah paham

Kesalahpahaman makin mahal makin lama ditemukan. Menemukan bahwa "pesanan selesai" berarti dua hal berbeda saat masih di atas kertas hanya butuh percakapan. Menemukannya setelah data ratusan pesanan tersimpan butuh perbaikan program, pemindahan data, dan penjelasan kepada pengguna. Tidak ada angka pengali yang berlaku umum, tetapi arahnya jelas.

Contoh di Studio Kanvas. Raka menulis pesan kepada Bayu: "Tambahkan status pesanan ya." Bayu membuat tiga status: baru, proses, selesai. Ketika Pak Hasan mencobanya, ia bingung. Di pabriknya, lilin yang sudah dicetak belum tentu sudah dikemas, pesanan yang sudah dikirim belum tentu sudah dibayar, dan "selesai" tidak pernah ia ucapkan. Bayu tidak salah membaca permintaan. Permintaannya memang tidak memuat informasi itu.

### Seberapa rinci

Tidak ada panjang yang benar. Kerincian bergantung pada tiga hal:

| Faktor | Butuh lebih rinci bila |
| --- | --- |
| Risiko salah | Menyangkut uang, data pribadi, atau sulit dibatalkan |
| Jarak | Pembangun jauh dari pengguna, di luar tim, atau mesin |
| Keakraban | Hal baru bagi tim |

Mengubah warna tombol cukup satu kalimat. Menghitung sisa tagihan butuh aturan, contoh angka, dan kasus gagal. Tulis rinci di tempat yang mahal bila salah, singkat di tempat lain.

Rinci juga sebaiknya **tepat waktu**. Butir yang baru akan dikerjakan tiga bulan lagi tidak perlu dirinci sekarang, sebab pemahaman akan berubah. Rinci butir ketika ia mendekati giliran.

## 6.2 Dari Outcome ke Requirement

Requirement tidak muncul dari udara. Ia turun bertingkat dari roadmap.

```
Outcome    : usaha baru mencatat 5 pesanan dalam 7 hari (30% -> 50%)
Masalah    : mengetik pesanan lebih lambat daripada menulis di buku
Kemampuan  : mencatat pesanan pelanggan lama dengan sedikit ketikan
Story      : sebagai penerima pesanan, saya ingin memilih pelanggan lama
             agar tidak mengetik ulang nama dan alamatnya
Kriteria   : diberikan pelanggan tersimpan, ketika nama dipilih,
             maka nomor dan alamat terisi
```

Setiap tingkat harus bisa ditelusuri ke atasnya. Kalau sebuah story tidak bisa dikaitkan dengan masalah, tanyakan mengapa ia ada. Kalau sebuah masalah tidak punya story, belum ada rencana untuk menanganinya.

### Memahami pekerjaan sekarang lebih dulu

Sebelum menulis satu story, lihat bagaimana pekerjaan dilakukan hari ini. Di pabrik, pesanan datang lewat telepon dan chat, ditulis Dina atau siapa pun yang mengangkat, di buku yang sama, lalu dibacakan kepada karyawan. Catat urutan, pelaku, informasi yang dipakai, pengecualian, dan titik yang sering salah.

Pertanyaan yang berguna: "Ceritakan pesanan terakhir dari awal sampai uang diterima." Pertanyaan itu menghasilkan fakta. "Fitur apa yang Anda mau?" menghasilkan tebakan. Teknik wawancara yang lebih lengkap ada di bab 2.

Perhatikan bahwa sebagian informasi di usaha keluarga bersifat rahasia, seperti takaran warna dan daftar pemasok. Aplikasi pencatatan pesanan tidak perlu menyimpannya. Ambil hanya informasi yang dibutuhkan untuk tujuan produk.

## 6.3 User Story

User story adalah uraian singkat tentang kebutuhan dari sudut pandang orang yang memakainya. Bentuk yang umum:

```
Sebagai [jenis pengguna],
saya ingin [melakukan sesuatu],
agar [manfaat yang saya peroleh].
```

Tiga bagian itu menjawab siapa, apa, dan mengapa. Bagian "mengapa" paling sering dibuang padahal paling berharga, karena ia memungkinkan pembangun mengusulkan cara yang lebih baik.

### Contoh baik dan buruk

| Kurang baik | Masalahnya | Lebih baik |
| --- | --- | --- |
| Sebagai pengguna, saya ingin dropdown pelanggan | Menyebut tampilan, bukan kebutuhan; "pengguna" terlalu umum | Sebagai penerima pesanan, saya ingin memilih pelanggan lama agar tidak mengetik ulang datanya |
| Sebagai pemilik, saya ingin aplikasi yang cepat | Tidak bisa diperiksa | Masukkan sebagai kebutuhan kinerja dengan angka (6.9) |
| Sebagai developer, saya ingin memindahkan basis data | Bukan kebutuhan pengguna | Tulis sebagai tugas teknis beserta alasannya |
| Sebagai pemilik, saya ingin laporan agar bisa melihat laporan | Alasannya berputar | Agar tahu pelanggan mana yang belum lunas sebelum mengirim lagi |

Tidak semua pekerjaan harus dipaksakan menjadi story. Bug, pekerjaan teknis, dan kewajiban hukum boleh ditulis sebagai dirinya sendiri.

### Kartu, percakapan, konfirmasi

Ron Jeffries merangkum user story sebagai tiga C: **card** (catatan singkat), **conversation** (pembicaraan yang mengisi rinciannya), dan **confirmation** (cara memastikan sudah benar). Intinya, story bukan pengganti bicara. Kalimat di kartu hanya pengingat bahwa ada percakapan yang harus terjadi. Hasil percakapan itu yang dicatat sebagai acceptance criteria.

### Persona dan peran

"Pengguna" hampir selalu terlalu kabur. Di Kanvas Pesanan ada paling sedikit tiga peran dengan kebutuhan berbeda:

- **Pemilik**: melihat uang dan memutuskan pengecualian.
- **Penerima pesanan**: mencatat cepat, sering sambil mengerjakan hal lain.
- **Pengantar**: melihat alamat dan apa yang harus ditagih, lewat ponsel.

Satu orang bisa memegang lebih dari satu peran. Peran menentukan juga hak akses: pengantar tidak perlu melihat total penjualan bulanan.

### Alternatif: job story

Sebagian tim memakai bentuk yang menekankan situasi, sering disebut job story:

```
Ketika [situasi], saya ingin [motivasi], sehingga [hasil].

Ketika pelanggan menelepon saat saya sedang mengemas,
saya ingin mencatat pesanannya dalam beberapa ketukan,
sehingga saya tidak perlu mengingatnya sampai malam.
```

Situasi "sedang mengemas" memberi tahu pembangun bahwa tombol harus besar dan isian boleh ditunda. Pakai bentuk mana pun yang membuat tim paham; format bukan tujuan.

## 6.4 Menilai Story: INVEST

Bill Wake mengajukan singkatan INVEST untuk menilai story.

| Huruf | Arti | Pertanyaan periksa |
| --- | --- | --- |
| I, independent | Cukup mandiri | Bisakah dikerjakan tanpa menunggu banyak story lain? |
| N, negotiable | Bisa dirundingkan | Apakah cara penyelesaiannya masih terbuka? |
| V, valuable | Bernilai | Siapa merasakan manfaatnya? |
| E, estimable | Bisa ditaksir | Apakah tim cukup paham untuk memperkirakan? |
| S, small | Kecil | Bisakah selesai dalam beberapa hari? |
| T, testable | Bisa diuji | Bagaimana kita tahu sudah benar? |

INVEST adalah daftar periksa, bukan syarat mutlak. Sebagian story memang bergantung pada yang lain. Yang penting ketergantungannya diketahui.

Contoh penilaian: "Sebagai pemilik, saya ingin mengelola keuangan pesanan." Tidak kecil, tidak bisa ditaksir, tidak jelas cara mengujinya. Butir sebesar ini lazim disebut **epic**: kumpulan story yang harus dipecah sebelum dikerjakan.

Kalau story tidak bisa ditaksir karena ada hal teknis yang belum diketahui, buat penyelidikan berbatas waktu (sering disebut **spike**): misalnya 6 jam untuk memeriksa apakah aplikasi bisa tetap menyimpan pesanan tanpa sinyal. Hasilnya pengetahuan, bukan fitur.

## 6.5 Memecah Story

Kemampuan memecah adalah keterampilan yang paling terasa manfaatnya bagi tim kecil. Story kecil lebih cepat memberi umpan balik dan lebih sedikit kejutan.

### Iris menurut nilai, bukan lapisan teknis

Cara yang salah: "buat basis data", lalu "buat logika", lalu "buat tampilan". Tidak ada satu pun yang bisa dipakai pengguna sampai ketiganya selesai. Cara yang lebih baik: irisan tipis yang menembus semua lapisan, sehingga setelah selesai ada satu hal yang benar-benar bisa dilakukan.

Untuk epic "keuangan pesanan":

1. Mencatat total pesanan secara manual.
2. Mencatat uang muka dan melihat sisa tagihan.
3. Mencatat pelunasan.
4. Melihat daftar pesanan yang belum lunas.
5. Menghitung total otomatis dari daftar produk dan harga.
6. Mengingatkan tagihan yang lewat tempo.

Story 1 sampai 4 sudah berguna tanpa 5 dan 6. Kalau waktu habis di story 4, pengguna tetap mendapat sesuatu.

### Pola pemecahan

- **Menurut langkah alur kerja**: catat, ubah, batalkan.
- **Menurut aturan**: harga biasa dulu, potongan grosir kemudian.
- **Menurut jenis data**: satu produk per pesanan dulu, banyak produk kemudian.
- **Menurut jalur**: jalur lancar dulu, pengecualian kemudian.
- **Menurut peran**: penerima pesanan dulu, pengantar kemudian.
- **Menurut cara masuk**: ketik manual dulu, tempel dari chat kemudian.
- **Menurut mutu**: benar dulu, lebih cepat kemudian.

Hati-hati dengan pola "jalur lancar dulu". Ia boleh untuk urutan pengerjaan, tetapi jangan diberikan kepada pengguna nyata sebelum kesalahan yang merusak uang atau data ditangani.

### Contoh pemecahan dengan kapasitas

Misalkan enam story di atas ditaksir 8, 12, 8, 10, 20, dan 24 jam.

```
Total            = 8 + 12 + 8 + 10 + 20 + 24 = 82 jam
Story 1 sampai 4 = 8 + 12 + 8 + 10 = 38 jam
Story 5 dan 6    = 20 + 24 = 44 jam
```

Kalau taruhan yang disepakati 50 jam, irisan 1 sampai 4 muat dengan sisa 12 jam untuk percobaan bersama pengguna dan perbaikan. Story 5 dan 6, yang lebih mahal daripada empat sebelumnya digabung, menunggu bukti bahwa empat yang pertama dipakai.

## 6.6 Peta Story

Daftar story yang panjang dan datar membuat orang kehilangan gambaran besar. Jeff Patton memperkenalkan **story mapping**: susun aktivitas pengguna secara mendatar sesuai urutan kejadian, lalu taruh story di bawah tiap aktivitas, dari yang paling pokok di atas.

| Irisan | Terima pesanan | Siapkan | Antar | Tagih |
| --- | --- | --- | --- | --- |
| Versi pertama | Catat pelanggan, barang, jumlah, tanggal | Lihat daftar menurut tanggal | Lihat alamat | Catat bayar, lihat sisa |
| Berikutnya | Pilih pelanggan lama | Tandai sudah dicetak dan dikemas | Tandai terkirim | Daftar belum lunas |
| Nanti | Tempel dari chat | Perkiraan bahan | Rute antar | Pengingat otomatis |

Baris pertama adalah **irisan paling tipis yang lengkap dari ujung ke ujung**. Pengguna bisa menjalankan seluruh alur, walaupun sederhana. Versi pertama yang sangat canggih pada penerimaan pesanan tetapi tidak bisa menandai pembayaran akan memaksa pengguna kembali ke buku, dan bila harus mencatat dua kali, mereka berhenti.

Peta juga memperlihatkan celah. Saat menyusunnya, Sinta sadar belum ada story untuk "pelanggan membatalkan pesanan". Di daftar datar celah itu tidak kelihatan; di peta, kolom alur menimbulkan pertanyaan "lalu kalau batal?".

## 6.7 Acceptance Criteria

**Acceptance criteria** adalah syarat yang harus dipenuhi agar sebuah story dianggap benar. Ia menjadikan "sudah selesai" sesuatu yang bisa diperiksa, bukan diperdebatkan.

### Dua bentuk

**Daftar periksa**, untuk aturan sederhana:

```
Story: mencatat pesanan baru
- Nama pelanggan, barang, jumlah, dan tanggal dibutuhkan wajib diisi.
- Jumlah harus bilangan bulat lebih dari 0.
- Pesanan tersimpan muncul di daftar paling atas.
- Bila isian wajib kosong, pesanan tidak tersimpan dan isian
  yang kurang ditandai dengan penjelasan.
- Isian yang sudah diketik tidak hilang saat ada kesalahan.
```

**Skenario diberikan, ketika, maka** (given, when, then), berasal dari praktik behavior-driven development yang dipopulerkan Dan North:

```
Diberikan pesanan dengan total Rp500.000 dan belum ada pembayaran
Ketika penerima pesanan mencatat uang muka Rp250.000
Maka sisa tagihan tampil Rp250.000
Dan status pembayaran menjadi "sebagian"
```

"Diberikan" menetapkan keadaan awal, "ketika" satu tindakan, "maka" hasil yang bisa diamati. Satu skenario sebaiknya menguji satu perilaku.

### Ciri kriteria yang baik

- **Bisa diamati**: hasilnya bisa dilihat atau diukur.
- **Tegas**: lulus atau tidak, tanpa "kira-kira".
- **Bebas cara**: menyebut hasil, bukan susunan program.
- **Memuat contoh**: angka dan data nyata mengungkap kesalahpahaman.

Bandingkan:

| Kabur | Tegas |
| --- | --- |
| Pencarian harus mudah | Mengetik 3 huruf nama menampilkan pelanggan yang cocok |
| Menangani kesalahan dengan baik | Bila simpan gagal, muncul pesan dan isian tetap ada |
| Mendukung pembayaran | Bisa mencatat beberapa pembayaran untuk satu pesanan; sisa dihitung dari jumlahnya |

### Jalur gagal dan tepi

Sebagian besar masalah produk berada di luar jalur lancar. Untuk tiap story, lewati daftar pertanyaan ini:

- Bagaimana bila isian kosong, nol, negatif, atau sangat besar?
- Bagaimana bila data sudah ada (pelanggan bernama sama)?
- Bagaimana bila tombol ditekan dua kali?
- Bagaimana bila sinyal putus di tengah penyimpanan?
- Bagaimana bila dua orang mengubah pesanan yang sama?
- Bagaimana bila tindakan keliru dan perlu dibatalkan?
- Bagaimana bila orang tanpa hak mencoba?

Contoh untuk pembayaran:

```
Diberikan sisa tagihan Rp250.000
Ketika dicatat pembayaran Rp300.000
Maka aplikasi menolak menyimpan
Dan menampilkan "Pembayaran melebihi sisa Rp250.000"
```

Apakah menolak adalah aturan yang benar? Bisa jadi Pelita Jaya menerima titipan untuk pesanan berikutnya. Itu keputusan bisnis, bukan keputusan programmer. Kasus tepi sering memunculkan pertanyaan yang harus dibawa kembali kepada pengguna.

### Keadaan kosong dan pesan kesalahan

Dua hal hampir selalu terlupa ketika menulis kriteria: apa yang dilihat pengguna saat belum ada data, dan apa yang dikatakan aplikasi saat ada yang salah. Keduanya sering menentukan apakah pengguna baru bertahan.

**Keadaan kosong** adalah tampilan pertama sebelum ada pesanan, atau hasil pencarian yang tidak menemukan apa-apa. Layar putih membuat orang mengira aplikasinya rusak. Tulis kriterianya:

```
Diberikan usaha yang belum punya pesanan
Ketika daftar pesanan dibuka
Maka tampil penjelasan singkat dan satu tombol "Catat pesanan pertama"
```

Bedakan juga "tidak ada data" dari "data gagal dimuat". Kalau daftar tagihan gagal dimuat tetapi tampil kosong, pemilik bisa menyimpulkan semua pelanggan sudah lunas.

**Pesan kesalahan** yang baik menyebut apa yang terjadi, apakah data aman, dan apa yang bisa dilakukan. Bandingkan "Terjadi kesalahan (kode 17)" dengan "Pesanan belum tersimpan karena sinyal terputus. Isianmu masih ada; tekan Simpan lagi." Pesan tidak boleh menyalahkan pengguna, dan tidak boleh membocorkan rincian yang membantu orang berniat buruk, misalnya memberi tahu bahwa sebuah nomor telepon terdaftar pada usaha lain.

Tulis teks pesan yang penting langsung di dalam kriteria, atau sebutkan siapa yang menyusunnya. Kalau tidak, pembangun akan mengisinya dengan bahasa teknis yang hanya ia mengerti.

### Berapa banyak

Kalau sebuah story punya lebih dari sekitar sepuluh kriteria, kemungkinan ia harus dipecah. Angka itu patokan kasar, bukan aturan.

### Siapa menulis

Paling baik bersama: pemegang produk membawa tujuan, pembangun membawa kemungkinan dan risiko, orang yang menguji membawa pertanyaan "bagaimana bila". Di tim tiga orang, satu orang bisa memegang dua sudut pandang, tetapi usahakan ada orang kedua yang membaca sebelum dibangun. Penulis sulit melihat asumsinya sendiri.

## 6.8 Aturan Bisnis, Contoh, dan Tabel Keputusan

Sebagian kebutuhan berupa aturan yang berlaku di banyak story: cara menghitung total, kapan pesanan boleh dibatalkan, siapa boleh memberi potongan. Tulis aturan ini sekali, di satu tempat, lalu rujuk. Menyalinnya ke banyak story membuat versinya berbeda-beda.

### Hitung dengan contoh

Aturan "total pesanan" tampak jelas sampai dicoba dengan angka. Misalkan aturan contoh: total = jumlah x harga, dikurangi potongan 5% untuk 100 buah atau lebih, ditambah ongkos antar; uang muka pesanan khusus 50% dari total.

```
Pesanan 120 lilin, harga Rp12.000, ongkos antar Rp20.000

Nilai barang = 120 x 12.000       = 1.440.000
Potongan     = 5% x 1.440.000     =    72.000
Total        = 1.440.000 - 72.000 + 20.000 = 1.388.000
Uang muka    = 50% x 1.388.000    =   694.000
```

Begitu ditulis, pertanyaan muncul. Apakah potongan dihitung sebelum atau sesudah ongkos antar? Apakah 100 buah gabungan dari beberapa jenis lilin dihitung? Apakah uang muka termasuk ongkos antar? Tiap jawaban mengubah angka. Kalau potongan diterapkan juga pada ongkos antar:

```
Total = (1.440.000 + 20.000) x 95% = 1.387.000
```

Selisihnya hanya Rp1.000, justru karena itu mudah lolos dari pemeriksaan sekilas dan baru ketahuan ketika pelanggan membandingkan dengan hitungannya sendiri.

Uji juga di batas: 99, 100, dan 101 buah.

```
99 lilin  : 99 x 12.000  = 1.188.000, tanpa potongan
100 lilin : 100 x 12.000 = 1.200.000, potongan 60.000 -> 1.140.000
```

Pesanan 100 lilin lebih murah daripada 99. Itu bisa memang dikehendaki, bisa juga kejutan. Pemilik yang harus memutuskan, sebelum pelanggan menemukannya.

Pertanyaan pembulatan juga harus dijawab: rupiah penuh, ratusan, atau ribuan; dibulatkan ke mana. Ketentuan pajak bila berlaku harus dicek yang terbaru, jangan ditebak.

### Tabel keputusan

Kalau hasil bergantung pada kombinasi beberapa kondisi, buat tabel. Contoh: bolehkah pesanan dibatalkan?

| Sudah diproduksi | Pesanan khusus | Boleh batal | Uang muka |
| --- | --- | --- | --- |
| Tidak | Tidak | Ya | Dikembalikan penuh |
| Tidak | Ya | Ya | Dikembalikan dikurangi biaya bahan khusus |
| Ya | Tidak | Ya, dengan persetujuan pemilik | Sesuai keputusan pemilik |
| Ya | Ya | Tidak | Ditahan |

Aturan di tabel ini hanya ilustrasi. Ketentuan pengembalian uang harus diberitahukan kepada pelanggan sebelum mereka membayar, dan kesesuaiannya dengan aturan perlindungan konsumen perlu dicek.

Tabel memaksa setiap kombinasi punya jawaban. Banyaknya baris bisa dihitung: dua kondisi ya/tidak menghasilkan 2 x 2 = 4. Kalau ditambah status pembayaran dengan tiga nilai (belum, sebagian, lunas), menjadi 2 x 2 x 3 = 12. Kombinasi tumbuh cepat, sehingga setiap kondisi tambahan harus benar-benar perlu.

### Status dan perpindahannya

Kembali ke masalah status di awal bab. Satu kolom "status" tidak cukup karena ada dua hal yang berjalan sendiri: pekerjaan barang dan pembayaran. Pisahkan.

```
Status barang    : dicatat -> dicetak -> dikemas -> dikirim -> diterima
                   dicatat atau dicetak -> batal
Status pembayaran: belum -> sebagian -> lunas
```

Kemudian tulis perpindahan yang dilarang dan siapa boleh mengoreksi. Misalnya, pesanan "diterima" hanya bisa dikembalikan ke "dikirim" oleh pemilik, dengan catatan alasan.

### Kosakata bersama

Buat daftar istilah pendek yang dipakai di aplikasi, percakapan, dan program. "Pesanan khusus" berarti warna atau bentuk di luar katalog. "Jatuh tempo" berarti tanggal terakhir pelunasan. Ambil kata yang dipakai pengguna, bukan istilah karangan tim.

## 6.9 Kebutuhan Non-Fungsional, Privasi, dan Aksesibilitas

Kebutuhan **fungsional** menjawab apa yang bisa dilakukan. Kebutuhan **non-fungsional** menjawab seberapa baik dan dalam batas apa: kinerja, keandalan, keamanan, privasi, kemudahan akses. Mereka sering tidak diminta pengguna, tetapi dirasakan saat tidak ada.

### Tulis dengan angka dan kondisi

```
Kinerja  : 95% penyimpanan pesanan selesai dalam 3 detik pada ponsel
           kelas menengah dengan sinyal seluler biasa.
Keandalan: data dicadangkan setiap hari; pemulihan dari cadangan diuji
           paling sedikit sekali sebelum pengguna pertama.
Ketahanan: bila sinyal putus saat menyimpan, isian tidak hilang dan
           pengguna diberi tahu bahwa pesanan belum tersimpan.
```

Angka di atas ilustrasi. Pilih angka dari kebutuhan nyata, bukan dari keinginan terlihat hebat. Sebutkan cara mengukurnya. "95% dalam 3 detik" diperiksa dengan menghitung: dari 40 percobaan, paling sedikit 38 harus selesai dalam 3 detik.

```
95% x 40 = 38 percobaan
```

### Privasi

Kanvas Pesanan menyimpan nama, nomor telepon, dan alamat pelanggan usaha lain. Mereka tidak pernah berurusan denganmu, sehingga tanggung jawabmu nyata. Prinsip yang bisa langsung ditulis sebagai requirement:

- Kumpulkan hanya yang dibutuhkan. Tanggal lahir tidak perlu untuk mengantar lilin.
- Batasi akses menurut peran.
- Pisahkan data antarusaha sehingga satu usaha tidak pernah melihat data usaha lain.
- Sediakan cara menghapus dan mengekspor data.
- Jangan memakai data pelanggan pengguna untuk tujuan lain, termasuk melatih model AI, tanpa persetujuan yang jelas.
- Jangan memakai data asli untuk uji coba; buat data rekaan.

Kewajiban hukum tentang perlindungan data pribadi ada dan dapat berubah. Cek aturan terbaru dan mintalah nasihat bila ragu. Dasar etikanya sudah dibahas di C11.

Kriteria privasi juga bisa diuji:

```
Diberikan dua usaha, A dan B
Ketika pengguna usaha A membuka alamat halaman pesanan milik usaha B
Maka akses ditolak dan data usaha B tidak tampil
```

### Aksesibilitas

Orang dengan penglihatan kurang, tangan basah atau kotor, atau layar retak juga memakai produkmu. Contoh requirement: teks bisa diperbesar tanpa terpotong; status tidak hanya dibedakan dengan warna tetapi juga dengan kata; tombol cukup besar untuk disentuh ibu jari. Pedoman yang umum dipakai untuk web adalah WCAG dari W3C; cek versi terbaru. Pembahasan desainnya ada di TEC2.

## 6.10 Definition of Done dan Definition of Ready

Acceptance criteria berlaku untuk **satu story**. **Definition of done** berlaku untuk **semua story**: standar minimum sebelum apa pun disebut selesai.

| | Acceptance criteria | Definition of done |
| --- | --- | --- |
| Cakupan | Satu story | Semua pekerjaan |
| Isi | Perilaku yang diharapkan | Standar mutu |
| Contoh | Sisa tagihan terhitung benar | Sudah diperiksa orang kedua |
| Berubah | Tiap story | Jarang |

Contoh definition of done untuk tim tiga orang:

```
- Semua acceptance criteria lulus.
- Kode dibaca orang kedua, termasuk yang dihasilkan alat AI.
- Diuji di ponsel, bukan hanya di laptop.
- Tidak ada rahasia atau data pelanggan asli di dalam kode atau catatan.
- Cara membatalkan rilis diketahui.
- Catatan singkat untuk pengguna diperbarui bila perilaku berubah.
```

Sebagian tim juga memakai **definition of ready**: syarat sebelum story boleh mulai dikerjakan, misalnya alasannya jelas, kriteria sudah dibicarakan, ketergantungan tersedia, dan ukurannya muat. Pakai sebagai pengingat, jangan sebagai gerbang birokrasi yang membuat tim menunggu dokumen sempurna.

## 6.11 Lembar Spesifikasi Satu Halaman

Untuk pekerjaan yang lebih besar dari satu story, satu halaman sering cukup.

```
Judul        : Mencatat uang muka dan pelunasan
Outcome      : (dari roadmap) dan masalah yang ditangani
Pengguna     : penerima pesanan, pemilik
Cara sekarang: dicatat di pinggir buku; sisa dihitung di kepala
Termasuk     : beberapa pembayaran per pesanan, sisa tagihan, koreksi
Tidak termasuk: pembayaran otomatis lewat bank, pengingat, pajak
Aturan       : pembayaran tidak boleh melebihi sisa;
               koreksi hanya oleh pemilik, dengan alasan
Story        : 1) catat pembayaran 2) lihat riwayat 3) koreksi
Kriteria     : (per story)
Non-fungsional: riwayat perubahan tersimpan; akses menurut peran
Pertanyaan terbuka: bagaimana dengan titipan untuk pesanan berikutnya?
Pemegang keputusan: Raka; aturan uang: pemilik usaha pengguna
```

Dua bagian yang paling sering menyelamatkan proyek adalah **tidak termasuk** dan **pertanyaan terbuka**. Yang pertama mencegah lingkup melebar. Yang kedua membuat ketidaktahuan terlihat, bukan diam-diam diisi tebakan.

Gambar sederhana, bahkan coretan di kertas yang difoto, sering menjelaskan lebih banyak daripada dua paragraf. Sebutkan apakah gambar itu mengikat atau hanya contoh.

### Bekerja dengan alat AI pembuat kode

Banyak tim kecil sekarang meminta alat AI menulis sebagian program. Prinsip bab ini justru makin penting, karena alat itu cenderung mengisi celah dengan tebakan yang terdengar wajar tanpa selalu memberi tahu.

- Beri konteks: siapa pengguna, untuk apa, dan batasannya.
- Berikan acceptance criteria dan contoh angka, termasuk kasus gagal.
- Sebut apa yang tidak boleh diubah.
- Minta ia menyebut asumsi dan pertanyaan sebelum menulis.
- Minta pekerjaan kecil, satu story, lalu periksa.
- Jangan menempelkan data pelanggan asli atau kata sandi.
- Jangan menganggap "semua tes lulus" sebagai bukti bila tes itu juga dibuat alat yang sama tanpa kamu periksa. Periksa sendiri contoh angka yang kamu tahu jawabannya.

Tanggung jawab tetap pada timmu. Kalau tagihan pelanggan salah, pengguna tidak peduli siapa atau apa yang menulis kodenya.

## 6.12 Membicarakan Story Bersama: Peta Contoh

Cara yang ringan untuk mengisi "percakapan" dalam tiga C adalah **example mapping**, yang diperkenalkan Matt Wynne. Sediakan empat warna kartu atau empat kolom di kertas: story, aturan, contoh, dan pertanyaan. Bicarakan satu story selama kira-kira 25 menit.

```
STORY     : mencatat uang muka pesanan

ATURAN 1  : uang muka pesanan khusus paling sedikit 50% dari total
  Contoh  : total 1.388.000, dibayar 694.000 -> boleh diproduksi
  Contoh  : total 1.388.000, dibayar 500.000 -> ditandai kurang

ATURAN 2  : pembayaran tidak boleh melebihi sisa
  Contoh  : sisa 694.000, dicatat 700.000 -> ditolak

PERTANYAAN: bolehkah pelanggan lama diproduksi dengan uang muka kurang?
PERTANYAAN: bagaimana mencatat pembayaran yang salah ketik?
```

Hasilnya langsung memberi tiga tanda. Banyak pertanyaan berarti story belum siap; bawa kembali ke pengguna. Banyak aturan berarti story terlalu besar; pecah menurut aturan. Banyak contoh pada satu aturan sering berarti di dalamnya tersembunyi dua aturan.

Pada contoh di atas, pertanyaan pertama ditanyakan kepada pemilik usaha. Jawabannya, misalnya, "boleh, kalau saya sendiri yang menyetujui". Satu kalimat itu melahirkan aturan baru, peran yang berwenang, kebutuhan mencatat siapa yang menyetujui dan kapan, serta satu skenario:

```
Diberikan pesanan khusus dengan uang muka di bawah 50%
Ketika penerima pesanan mencoba menandainya siap diproduksi
Maka aplikasi meminta persetujuan pemilik
Dan pesanan tetap berstatus dicatat sampai disetujui
```

Seandainya pertanyaan itu tidak diajukan, pembangun akan memilih sendiri: memblokir keras, sehingga pegawai mencatat di buku untuk mengakalinya, atau membiarkan, sehingga aturan uang muka tidak berarti apa-apa.

### Ketika jawabannya belum ada

Tidak semua pertanyaan terbuka bisa dijawab sebelum pekerjaan dimulai. Untuk tiap pertanyaan, tentukan tiga hal: siapa yang menjawab, paling lambat kapan, dan apa yang dilakukan sementara. Pilihan sementara sebaiknya yang paling mudah dibatalkan dan paling kecil akibatnya bila salah. Untuk persetujuan pengecualian tadi, sementara menunggu jawaban, tim bisa hanya menandai pesanan sebagai "uang muka kurang" tanpa memblokir apa pun, lalu mencatat bahwa ini keputusan sementara. Yang tidak boleh terjadi adalah pilihan sementara menjadi permanen karena tidak ada yang ingat ia pernah dipertanyakan.

### Contoh utuh satu story

Setelah percakapan, hasilnya dirapikan.

```
Story
  Sebagai penerima pesanan, saya ingin mencatat uang muka,
  agar tahu pesanan mana yang sudah boleh diproduksi.

Kriteria
  1. Bisa memasukkan jumlah dan tanggal bayar; tanggal awal hari ini.
  2. Sisa tagihan = total - jumlah seluruh pembayaran.
  3. Jumlah nol, negatif, atau melebihi sisa ditolak dengan alasan.
  4. Pesanan khusus di bawah 50% ditandai "uang muka kurang".
  5. Hanya pemilik yang bisa menyetujui pengecualian; nama dan
     waktunya tercatat.
  6. Pembayaran salah ketik tidak dihapus; pemilik membatalkannya
     dengan alasan, dan jejaknya tetap terlihat.
  7. Tekan simpan dua kali menghasilkan satu pembayaran.

Tidak termasuk
  Bukti transfer, sambungan ke bank, kuitansi cetak.
```

Kriteria 6 layak diperhatikan. Catatan uang yang bisa dihapus tanpa jejak membuka peluang salah dan curang, dan membuat selisih tidak bisa ditelusuri. Pembatalan yang tercatat sedikit lebih repot dibangun, tetapi melindungi pemilik sekaligus pegawai dari tuduhan tanpa dasar.

Tujuh kriteria ini masih wajar untuk satu story. Kalau tim ingin memecahnya, garis yang alami adalah: mencatat pembayaran (1, 2, 3, 7) lebih dulu, lalu persetujuan dan pembatalan (4, 5, 6) sebelum dipakai pengguna nyata.

Simpan hasil percakapan di tempat yang sama dengan story-nya, lengkap dengan tanggal dan nama orang yang memutuskan. Enam bulan kemudian, ketika seseorang bertanya mengapa pegawai tidak bisa menyetujui sendiri pesanan dengan uang muka kurang, jawabannya bisa dibaca, bukan ditebak dari ingatan. Kalau keputusannya berubah, tambahkan catatan baru tanpa menghapus yang lama, sehingga alasan lama tetap bisa diperiksa.

## 6.13 Perubahan dan Uji Penerimaan

### Requirement akan berubah

Pengguna memahami kebutuhannya lebih baik setelah melihat sesuatu yang bisa disentuh. Perubahan itu wajar. Yang perlu dijaga: ia terlihat dan diputuskan, bukan menyusup.

Saat muncul permintaan di tengah pengerjaan, golongkan:

| Jenis | Contoh | Tindakan |
| --- | --- | --- |
| Cacat | Sisa tagihan salah hitung | Perbaiki; kriteria tidak terpenuhi |
| Kejelasan | Arti "tanggal" ternyata tanggal antar | Sepakati, catat, sesuaikan |
| Tambahan | "Sekalian bisa kirim nota lewat chat" | Story baru, masuk prioritas |

Membedakan cacat dari tambahan menghindarkan pertengkaran, terutama bila pekerjaan diserahkan kepada pihak luar dengan harga tetap. Perjanjian kerja sebaiknya menyebut cara menangani perubahan; kontrak vendor dibahas di TEC3.

### Uji penerimaan

Sebelum menyatakan selesai, jalankan kriteria satu per satu dan catat hasilnya.

```
Kriteria diperiksa : 24
Lulus              : 21
Gagal              : 3
Tingkat lulus      = 21 / 24 = 87,5%
```

Angka 87,5% terdengar tinggi, tetapi tidak berarti apa-apa sampai kamu tahu tiga yang gagal itu apa. Kalau salah satunya "pengguna usaha A bisa melihat data usaha B", produk tidak boleh dirilis walaupun 23 lainnya lulus. Golongkan menurut akibat: **menghalangi rilis** (uang, data, keamanan, alur inti), **penting** (ada jalan lain tetapi merepotkan), **kecil** (tampilan).

Setelah tim memeriksa, minta pengguna mencoba dengan pekerjaan mereka sendiri, sering disebut user acceptance testing. Berikan tugas, bukan petunjuk klik: "Ada pesanan 120 lilin, uang muka setengah, dikirim Jumat. Catatlah." Amati di mana ia ragu. Jangan membantu terlalu cepat.

Perhatikan perbedaan dua pertanyaan: apakah dibangun sesuai kriteria (**verifikasi**), dan apakah yang dibangun menyelesaikan masalah (**validasi**). Produk bisa lulus semua kriteria dan tetap tidak dipakai, karena kriterianya lahir dari pemahaman yang salah. Pemeriksaan outcome di bab 5 dan metrik di bab 8 yang menjawab pertanyaan kedua.

## 6.14 Studi Kasus

### Kasus 1: "Sesuai permintaan" tetapi tidak terpakai

Studio Kanvas membuat fitur "daftar pesanan hari ini" untuk Pelita Jaya. Kriterianya: menampilkan pesanan bertanggal hari ini. Semua lulus. Seminggu kemudian karyawan tidak membukanya.

Pengamatan di lokasi menunjukkan bahwa mereka menyiapkan barang untuk tiga hari ke depan, karena lilin perlu waktu mengeras dan dikemas. Daftar "hari ini" datang terlambat. Story yang lebih tepat: "Sebagai karyawan produksi, saya ingin melihat pesanan yang harus siap dalam beberapa hari ke depan, agar bisa mulai mencetak tepat waktu." Rentang harinya bisa diatur.

Pelajaran: kriteria yang rapi tidak menolong bila situasi pemakai tidak pernah dilihat. Bagian "agar" dalam story seharusnya memicu pertanyaan kapan pekerjaan itu dilakukan.

### Kasus 2: Tombol ditekan dua kali

Pengguna percobaan melaporkan pesanan tercatat ganda. Sinyalnya lambat, ia menekan "Simpan", tidak terjadi apa-apa, lalu menekan lagi. Story pencatatan pesanan tidak punya kriteria untuk keadaan itu.

Kriteria yang ditambahkan:

```
Diberikan formulir pesanan terisi lengkap
Ketika tombol Simpan ditekan lebih dari sekali sebelum ada jawaban
Maka hanya satu pesanan tersimpan
Dan pengguna melihat tanda sedang menyimpan
```

Ditambah satu butir di definition of done: setiap tindakan yang menyimpan data diuji dengan sinyal lambat dan tekanan berulang. Pelajaran: cacat yang ditemukan sekali bisa menjadi standar untuk semua story berikutnya.

### Kasus 3: Permintaan melihat segalanya

Seorang pemilik usaha percobaan meminta: "Saya mau lihat semua yang dikerjakan karyawan, termasuk kapan buka aplikasi dan di mana lokasinya." Bayu ingin langsung membuatnya.

Sinta menanyakan masalah di baliknya. Ternyata pemilik ingin tahu apakah pesanan sudah diantar. Requirement yang menjawabnya: pengantar menandai "terkirim", waktunya tercatat, pemilik melihat daftar. Pelacakan lokasi terus-menerus tidak diperlukan, mengumpulkan data sensitif tentang karyawan, dan menimbulkan risiko hukum serta rusaknya kepercayaan. Bila suatu saat lokasi memang dibutuhkan, karyawan harus diberi tahu dengan jelas, datanya dibatasi, dan aturannya dicek.

Pelajaran: permintaan bukan requirement sampai masalahnya dipahami, dan orang yang terdampak bukan hanya orang yang meminta.

## 6.15 Kesalahan Umum

**Menulis solusi sebagai kebutuhan.** "Saya ingin tombol merah di kanan atas" menutup kemungkinan cara yang lebih baik.

**Membuang bagian "agar".** Tanpa alasan, pembangun tidak bisa menilai pilihan.

**Menganggap story sebagai dokumen lengkap.** Kartu tanpa percakapan menghasilkan tebakan.

**Kriteria yang kabur.** "Mudah", "cepat", "aman" tidak bisa lulus atau gagal.

**Hanya jalur lancar.** Kosong, ganda, putus sinyal, dan hak akses justru tempat cacat bersarang.

**Memecah menurut lapisan teknis.** Tidak ada yang bisa dicoba sampai semuanya selesai.

**Merinci terlalu jauh ke depan.** Waktu terbuang pada butir yang akan berubah atau dibatalkan.

**Menyalin aturan di banyak tempat.** Versi berbeda melahirkan perilaku berbeda.

**Menerima hasil tanpa memeriksa.** Berlaku untuk pekerjaan karyawan, vendor, maupun alat AI.

**Mengumpulkan data karena bisa.** Setiap data yang disimpan adalah tanggung jawab.

## Rangkuman

Requirement menyamakan pemahaman, memberi ruang memilih cara, dan menjadi dasar pemeriksaan. Kerinciannya mengikuti risiko dan ditulis mendekati waktu pengerjaan. Ia turun dari outcome, masalah, kemampuan, story, sampai kriteria. User story menyebut siapa, apa, dan mengapa, dan baru lengkap setelah percakapan. INVEST membantu menilai, dan story besar dipecah menjadi irisan yang bernilai, bukan lapisan teknis. Peta story menunjukkan irisan pertama yang lengkap dari ujung ke ujung. Acceptance criteria harus bisa diamati dan mencakup jalur gagal. Aturan bisnis ditulis sekali, diuji dengan contoh angka dan batas, dan diputuskan oleh pemilik bisnis. Kebutuhan non-fungsional, privasi, dan aksesibilitas ditulis terukur. Definition of done berlaku untuk semua pekerjaan. Perubahan digolongkan sebagai cacat, kejelasan, atau tambahan, dan hasil diperiksa dua kali: apakah sesuai kriteria dan apakah menyelesaikan masalah.

## Glosarium

| Istilah | Arti |
| --- | --- |
| Requirement | Pernyataan tentang apa yang harus dipenuhi produk beserta alasannya |
| User story | Uraian singkat kebutuhan dari sudut pengguna |
| Job story | Bentuk story yang menekankan situasi |
| Epic | Butir besar yang harus dipecah menjadi beberapa story |
| Spike | Penyelidikan berbatas waktu untuk mengurangi ketidaktahuan |
| INVEST | Daftar periksa mutu story |
| Story map | Peta story menurut urutan aktivitas pengguna |
| Irisan | Bagian tipis yang bisa dipakai dari ujung ke ujung |
| Acceptance criteria | Syarat agar satu story dianggap benar |
| Given, when, then | Bentuk skenario diberikan, ketika, maka |
| Aturan bisnis | Ketentuan usaha yang berlaku di banyak story |
| Tabel keputusan | Tabel kombinasi kondisi dan hasilnya |
| Non-fungsional | Kebutuhan mutu: kinerja, keandalan, privasi, akses |
| Definition of done | Standar minimum untuk semua pekerjaan |
| Uji penerimaan | Pemeriksaan hasil terhadap kriteria, termasuk oleh pengguna |
| Verifikasi | Memeriksa apakah dibangun sesuai spesifikasi |
| Validasi | Memeriksa apakah masalah pengguna terselesaikan |

## Soal Latihan

### A. Konsep

1. Mengapa bagian "agar" dalam user story penting? Beri contoh pilihan solusi yang berubah karenanya.
2. Apa arti tiga C dan mengapa story tidak boleh dianggap dokumen lengkap?
3. Bedakan acceptance criteria dan definition of done dengan contoh masing-masing.
4. Mengapa memecah story menurut lapisan teknis kurang baik?
5. Bedakan verifikasi dan validasi. Bagaimana produk bisa lulus verifikasi tetapi gagal validasi?

### B. Hitungan dan Penerapan

6. Hasil sebuah aturan bergantung pada: status pembayaran (3 nilai), sudah diproduksi (ya/tidak), pesanan khusus (ya/tidak), dan jenis pelanggan (baru/lama). Berapa kombinasi? Apa yang kamu lakukan agar jumlah yang harus ditulis berkurang tanpa melewatkan kasus?
7. Memakai aturan contoh di 6.8 (potongan 5% untuk 100 buah atau lebih dihitung dari nilai barang, ongkos antar ditambahkan sesudahnya, uang muka 50% dari total), hitung total dan uang muka untuk 150 lilin seharga Rp8.000 dengan ongkos antar Rp30.000. Lalu tulis satu skenario diberikan, ketika, maka.
8. Lima story ditaksir: K 10 jam, L 14 jam, M 6 jam, N 18 jam, O 22 jam. Versi pertama butuh K, L, dan M. Taruhan 48 jam, dan paling sedikit 20% dari taruhan harus disisakan untuk perbaikan. Apakah N bisa masuk? Bagaimana dengan O?
9. Uji penerimaan memeriksa 40 kriteria, 34 lulus. Dari 6 yang gagal, 1 menghalangi rilis, 2 penting, 3 kecil. Hitung tingkat lulus dan tentukan keputusanmu.
10. Kriteria kinerja: 95% penyimpanan selesai dalam 3 detik. Dari 60 percobaan, 5 memakan lebih dari 3 detik. Lulus atau tidak? Berapa batas maksimum percobaan lambat?

### C. Kasus

11. Pak Hasan berkata kepada Studio Kanvas: "Buatkan supaya saya tahu utang pelanggan." Tulis pertanyaan yang akan kamu ajukan, satu user story, lima acceptance criteria termasuk minimal dua jalur gagal, dan satu daftar "tidak termasuk".
12. Seorang pekerja lepas diminta membuat fitur ekspor daftar pelanggan dengan permintaan satu kalimat, dibantu alat AI. Hasilnya mengekspor seluruh data pelanggan semua usaha dalam satu berkas, dan pekerja itu berkata ini sesuai permintaan. Apa yang salah pada proses, apa yang dilakukan segera, dan apa yang diubah ke depan?

## Tugas Lapangan: Spesifikasi dan Uji Satu Pekerjaan

Waktu sekitar tiga jam.

1. Pilih satu pekerjaan nyata, misalnya mencatat pesanan di pabrik. Minta orang yang melakukannya menceritakan kejadian terakhir dari awal sampai akhir. Catat tanpa mengambil data rahasia.
2. Buat peta story dengan tiga sampai lima aktivitas, lalu tandai irisan pertama.
3. Pilih satu story dan tulis lembar spesifikasi satu halaman, lengkap dengan "tidak termasuk" dan "pertanyaan terbuka".
4. Tulis paling sedikit lima acceptance criteria, dua di antaranya jalur gagal, dan satu contoh angka bila menyangkut uang.
5. Minta orang lain membaca spesifikasi itu tanpa penjelasan darimu, lalu menyebutkan apa yang akan ia bangun dan apa yang masih ia bingungkan. Perbaiki.
6. Bawa satu pertanyaan terbuka kembali kepada pengguna dan catat keputusannya.
7. Bila memungkinkan, buat tiruan di kertas atau lembar kerja dan jalankan kriterianya bersama pengguna.

Hasil yang dikumpulkan: peta story, lembar spesifikasi, catatan pertanyaan pembaca, dan lima kalimat tentang asumsi yang ternyata salah.

## Bacaan Lanjutan

- Mike Cohn, *User Stories Applied*.
- Jeff Patton, *User Story Mapping*.
- Gojko Adzic, *Specification by Example*.
- Karl Wiegers dan Joy Beatty, *Software Requirements*.
- Alistair Cockburn, *Writing Effective Use Cases*.
