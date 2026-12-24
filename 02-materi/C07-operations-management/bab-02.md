# Bab 2. Pemetaan dan Analisis Proses

> C07 Operations Management. Lanjutan bab 1. Siapkan kertas besar, sticky note, stopwatch (ponsel cukup), dan izin untuk mengamati produksi. Semua angka contoh adalah angka ilustrasi.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menentukan batas sebuah proses dan menggambarkannya dengan SIPOC, flowchart, dan swimlane.
2. Membedakan processing time, waiting time, lead time, cycle time, dan takt time.
3. Menghitung takt time dan membandingkannya dengan waktu kerja di tiap stasiun.
4. Menganalisis mana langkah yang menambah nilai, mana yang perlu tetapi tidak menambah nilai, dan mana yang bisa dibuang.
5. Menemukan pekerjaan tersembunyi yang tidak muncul dalam penjelasan resmi.
6. Mengusulkan perbaikan proses yang bisa diuji dan diukur sebelum dan sesudah.

Kalau di akhir bab kamu punya peta proses pembuatan lilin yang diakui benar oleh orang yang mengerjakannya, lengkap dengan waktu hasil pengamatan, tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Bab ini paling baik dipelajari sambil berdiri di dekat meja kerja. Baca 2.1 sampai 2.4, lalu buat peta kasar satu proses kecil di rumah, misalnya menyeduh kopi untuk tamu. Setelah terbiasa, baru pindah ke pabrik. Alokasikan satu sampai dua minggu, ditambah beberapa kali pengamatan.

Satu pesan sejak awal: memetakan proses berarti mengamati orang bekerja. Kalau dilakukan dengan cara yang salah, orang merasa diawasi dan akan "bekerja untuk ditonton". Jelaskan tujuannya, libatkan mereka menggambar, dan tunjukkan hasilnya kepada mereka lebih dulu.

## 2.1 Apa Itu Proses

**Proses** adalah rangkaian kegiatan yang mengubah input menjadi output untuk seseorang. Tiga unsur dalam definisi itu penting: ada urutan kegiatan, ada perubahan, dan ada penerima hasil.

Proses punya tingkatan. "Memenuhi pesanan pelanggan" adalah proses besar. Di dalamnya ada "membuat lilin", yang di dalamnya lagi ada "menuang ke cetakan". Sebelum menggambar, tentukan **batas proses**:

- Titik mulai: peristiwa apa yang memulai? Misalnya "bahan diambil dari gudang".
- Titik selesai: kapan dianggap selesai? Misalnya "kardus berisi lilin diletakkan di rak kirim".
- Unit yang diikuti: apa yang kita ikuti dari awal sampai akhir? Misalnya satu batch 100 batang.
- Variasi yang diikuti: lilin putih standar saja, atau semua jenis?

Tanpa batas, peta akan melebar ke mana-mana dan tidak pernah selesai. Untuk percobaan pertama, pilih produk yang paling sering dibuat.

### SIPOC: gambaran satu halaman

**SIPOC** adalah singkatan dari Supplier, Input, Process, Output, Customer. Alat ini berguna sebagai langkah pertama sebelum masuk ke detail.

| Supplier | Input | Process (garis besar) | Output | Customer |
|---|---|---|---|---|
| Pemasok parafin | Parafin | 1. Siapkan bahan | Lilin terkemas | Toko |
| Pemasok sumbu | Sumbu | 2. Lelehkan dan campur | Sisa potongan | Penjual perlengkapan ibadah |
| Pemasok pewarna | Pewarna, aditif | 3. Cetak dan dinginkan | Lilin cacat | Penyelenggara acara |
| Toko kemasan | Plastik, kardus | 4. Rapikan, periksa, kemas | Catatan produksi (seharusnya) | |

Perhatikan kata "seharusnya" pada catatan produksi. SIPOC sering sudah memperlihatkan hal yang belum ada.

## 2.2 Flowchart

**Flowchart** (diagram alir) menggambarkan urutan langkah dan titik keputusan. Simbol dasarnya sedikit.

| Simbol | Bentuk | Arti |
|---|---|---|
| Terminator | Oval | Mulai atau selesai |
| Proses | Persegi panjang | Sebuah kegiatan |
| Keputusan | Belah ketupat | Pertanyaan dengan cabang jawaban, misalnya ya atau tidak |
| Dokumen | Persegi bergaris bawah gelombang | Catatan atau formulir |
| Panah | Garis berarah | Urutan |

Aturan praktis:

- Tulis langkah dengan kata kerja dan objek: "timbang pewarna", bukan "pewarna".
- Setiap belah ketupat harus punya semua cabang dan setiap cabang harus berakhir di suatu tempat.
- Gambar yang **terjadi**, bukan yang seharusnya terjadi.

Berikut flowchart sederhana dalam bentuk teks untuk satu bagian proses.

```
(Mulai: cetakan sudah bersumbu)
          |
[Tuang lilin cair ke cetakan]
          |
[Dinginkan]
          |
<Permukaan turun atau berlubang?> -- ya --> [Tuang tambahan] --> [Dinginkan lagi]
          | tidak                                                     |
          |<----------------------------------------------------------+
[Lepas dari cetakan]
          |
<Lilin utuh dan warna rata?> -- tidak --> [Masukkan ke wadah leleh ulang]
          | ya
[Rapikan sumbu dan dasar]
          |
(Selesai: siap dikemas)
```

Cabang "tidak" dan cabang "tuang tambahan" sangat penting. Orang yang menjelaskan proses secara lisan hampir selalu menceritakan jalur mulus saja. Jalur cabang itulah tempat biaya dan keterlambatan bersembunyi.

### Peta dengan jenis kegiatan

Cara lain yang berasal dari teknik industri klasik mengelompokkan setiap langkah menjadi lima jenis. Simbol aslinya berupa lingkaran, panah, kotak, huruf D, dan segitiga. Untuk kerja manual, cukup tulis kodenya.

| Kode | Jenis | Arti | Contoh di pabrik lilin |
|---|---|---|---|
| O | Operasi | Mengubah atau mengerjakan sesuatu | Mencampur pewarna |
| T | Transportasi | Memindahkan | Membawa cetakan ke rak dingin |
| I | Inspeksi | Memeriksa | Melihat warna dan retak |
| D | Delay | Menunggu | Lilin menunggu dikemas |
| S | Simpan | Disimpan dengan sengaja | Stok jadi di gudang |

Keunggulan pendekatan ini: menunggu dan memindahkan yang biasanya "tidak dianggap pekerjaan" dipaksa muncul sebagai baris tersendiri.

## 2.3 Swimlane

**Swimlane diagram** membagi flowchart menjadi jalur per orang atau peran. Ia menjawab "siapa mengerjakan apa, dan di mana pekerjaan berpindah tangan".

| Langkah | Penerima pesanan | Pak Hasan | Karyawan produksi | Karyawan kemas |
|---|---|---|---|---|
| 1 | Terima pesanan lewat telepon | | | |
| 2 | Sampaikan secara lisan | Catat di ingatan | | |
| 3 | | Cek stok parafin dan pewarna | | |
| 4 | | Tentukan takaran | Timbang dan lelehkan | |
| 5 | | Periksa warna | Tuang dan dinginkan | |
| 6 | | | Lepas dan rapikan | |
| 7 | | | | Kemas |
| 8 | Tanyakan "sudah jadi belum?" | Cek sendiri ke rak | | |
| 9 | Kirim dan tagih | | | |

Dari contoh ilustrasi ini terlihat beberapa hal yang tidak muncul di flowchart biasa. Pesanan disampaikan lisan lalu disimpan di ingatan. Pak Hasan hadir di hampir semua titik keputusan. Langkah 8 sama sekali tidak menghasilkan apa-apa, tetapi terjadi karena tidak ada papan status pesanan.

Setiap perpindahan tangan (handoff) adalah tempat informasi bisa hilang. Tandai semuanya.

## 2.4 Cara Memetakan yang Benar

1. **Tentukan batas dan unit yang diikuti.** Lihat 2.1.
2. **Jalani prosesnya.** Datang ke tempat kerja dan ikuti satu batch dari awal sampai akhir. Dalam praktik lean, kebiasaan melihat langsung ini disebut **gemba walk**. Gemba berarti tempat kejadian sebenarnya.
3. **Gunakan sticky note.** Satu kertas satu langkah. Mudah digeser, ditambah, dan dibantah.
4. **Tanyakan cabang dan gangguan.** "Kalau parafinnya habis bagaimana?" "Kalau warnanya meleset?" "Kalau listrik padam?"
5. **Validasi.** Tunjukkan peta kepada pelaku dan minta mereka mencari kesalahannya.
6. **Beri waktu dan data.** Baru setelah urutannya benar.
7. **Simpan versi.** Tulis tanggal dan siapa yang memberi informasi.

Ada tiga versi peta yang perlu dibedakan.

| Versi | Isi | Kegunaan |
|---|---|---|
| As-is | Cara kerja sekarang, apa adanya | Menemukan masalah |
| Should-be | Cara yang menurut aturan atau ingatan "seharusnya" | Melihat jarak antara aturan dan kenyataan |
| To-be | Rancangan setelah perbaikan | Rencana uji coba |

Kesalahan paling umum adalah menggambar should-be sambil mengira sedang menggambar as-is. Gejalanya: petanya bersih, tanpa cabang, tanpa antrean.

Soal tingkat detail: kalau sebuah langkah mudah dipahami pelaku dan tidak bermasalah, cukup satu kotak. Kalau bermasalah atau rawan, pecah lebih rinci. Instruksi sangat rinci untuk melatih orang baru adalah wilayah SOP, yang dibahas di bab 4.

## 2.5 Peta Proses Pelita Jaya

Berikut hasil pengamatan ilustrasi Dina untuk satu batch 100 batang lilin putih. Angka waktu adalah ilustrasi terpisah, bukan standar pembuatan lilin, dan bukan panduan suhu atau cara aman. **Memanaskan parafin berisiko kebakaran dan luka bakar**. Aturan keselamatan dibahas di bab 9. Jangan bereksperimen dengan suhu hanya berdasarkan contoh di buku.

| No | Langkah | Jenis | Waktu (menit) | Butuh orang terus-menerus? |
|---|---|---|---|---|
| 1 | Ambil dan timbang parafin | O | 10 | Ya |
| 2 | Lelehkan | O | 40 | Tidak, dipantau |
| 3 | Timbang dan campur pewarna | O | 8 | Ya |
| 4 | Menunggu cetakan kosong | D | 30 | Tidak |
| 5 | Pasang sumbu ke cetakan | O | 25 | Ya |
| 6 | Tuang | O | 15 | Ya |
| 7 | Dinginkan | O | 180 | Tidak |
| 8 | Lepas dari cetakan | O | 20 | Ya |
| 9 | Pindahkan ke meja rapikan | T | 5 | Ya |
| 10 | Rapikan sumbu dan dasar | O | 30 | Ya |
| 11 | Periksa | I | 10 | Ya |
| 12 | Menunggu dikemas | D | 240 | Tidak |
| 13 | Kemas | O | 35 | Ya |
| 14 | Bawa ke rak kirim | T | 5 | Ya |

Total waktu dari langkah 1 sampai 14, kalau dijalani berurutan:

```
10 + 40 + 8 + 30 + 25 + 15 + 180 + 20 + 5 + 30 + 10 + 240 + 35 + 5 = 653 menit
```

Sekitar 10 jam 53 menit. Padahal kalau hanya dihitung waktu orang benar-benar bekerja, jumlahnya jauh lebih kecil. Kesenjangan itulah yang akan kita bedah.

## 2.6 Waktu dalam Proses

Istilah waktu sering dipakai bergantian dengan sembarangan. Bedakan sejak sekarang.

| Istilah | Arti | Contoh |
|---|---|---|
| Processing time | Waktu sebuah unit atau batch sedang dikerjakan atau diubah | Menuang 15 menit |
| Waiting time | Waktu unit diam menunggu | Menunggu dikemas 240 menit |
| Flow time (throughput time) | Total waktu satu unit atau batch melewati proses | 653 menit |
| Lead time pesanan | Waktu dari pelanggan memesan sampai menerima, termasuk antre sebelum produksi dan pengiriman | Bisa berhari-hari |
| Cycle time | Selang waktu rata-rata antara dua unit selesai berurutan dari suatu proses atau stasiun | Setiap 35 detik keluar satu batang |
| Takt time | Selang waktu yang **dibutuhkan** agar sesuai permintaan | Harus keluar satu batang tiap 42 detik |

Beberapa buku memakai "cycle time" untuk berarti flow time. Kalau membaca sumber lain, periksa definisinya. Di kurikulum ini cycle time adalah jarak antar keluaran.

Perhatikan bedanya. Flow time satu batch 653 menit, tetapi bukan berarti pabrik hanya menghasilkan satu batch tiap 653 menit. Ketika batch pertama sedang dingin, batch kedua bisa dilelehkan. Banyak pekerjaan bisa berjalan tumpang tindih. Seberapa banyak yang bisa berjalan bersamaan bergantung pada jumlah panci, cetakan, dan orang. Itu soal **kapasitas** dan **bottleneck** yang dibahas di bab 3, termasuk Little's Law yang menghubungkan flow time dengan jumlah pekerjaan dalam proses.

### Value-added dan yang bukan

Untuk setiap langkah, tanyakan tiga hal: apakah langkah ini mengubah produk menuju bentuk yang diinginkan, apakah pelanggan peduli, dan apakah dikerjakan benar sejak pertama?

| Kategori | Arti | Sikap |
|---|---|---|
| Value-added (VA) | Mengubah produk dan dihargai pelanggan | Lakukan dengan baik |
| Perlu tetapi tidak menambah nilai (NNVA) | Tidak dihargai langsung, tetapi belum bisa dihindari, misalnya karena aturan, keselamatan, atau keterbatasan alat | Sederhanakan |
| Tidak menambah nilai (NVA) | Bisa dihilangkan tanpa merugikan pelanggan | Buang |

Klasifikasi Dina untuk contoh kita:

- VA: lelehkan (40), campur pewarna (8), pasang sumbu (25), tuang (15), dinginkan (180), rapikan (30), kemas (35). Total **333 menit**.
- NNVA: ambil dan timbang (10), lepas cetakan (20), periksa (10). Total **40 menit**.
- NVA: menunggu cetakan (30), pindah ke meja rapikan (5), menunggu dikemas (240), bawa ke rak kirim (5). Total **280 menit**.

Klasifikasi ini bisa diperdebatkan. Pendinginan, misalnya, mengubah produk, jadi kita golongkan VA, walaupun pelanggan tidak peduli berapa lama. Yang penting bukan menang debat label, melainkan melihat di mana waktu habis.

```
Process cycle efficiency (PCE) = waktu value-added / total flow time
                               = 333 / 653
                               = 51,0%
```

**PCE** adalah porsi flow time yang benar-benar menambah nilai. Angka ini sangat dipengaruhi cara kamu mendefinisikan batas. Kalau pendinginan yang panjang dianggap bukan VA, hasilnya berubah drastis menjadi 153 / 653 = 23,4%. Jadi bandingkan PCE hanya antara peta yang definisinya sama.

Temuan utamanya jelas: 240 menit menunggu dikemas adalah satu blok besar. Pertanyaan yang muncul: mengapa menunggu? Apakah orang kemas mengerjakan hal lain, apakah kemasan belum ada, atau apakah mereka menunggu jumlahnya "cukup banyak"?

### Tumpang tindih antar batch

Flow time satu batch tidak sama dengan jarak antar batch. Berikut jadwal ilustrasi terpisah yang disederhanakan untuk dua batch dengan satu panci, dua set cetakan, dan pekerja yang cukup. Waktu dalam menit sejak pukul mulai.

| Kegiatan | Batch 1 | Batch 2 |
|---|---|---|
| Siapkan dan timbang | 0 sampai 10 | 40 sampai 50 |
| Lelehkan dan campur (memakai panci) | 10 sampai 58 | 58 sampai 106 |
| Pasang sumbu di set cetakan | 30 sampai 55 | 75 sampai 100 |
| Tuang | 58 sampai 73 | 106 sampai 121 |
| Dinginkan | 73 sampai 253 | 121 sampai 301 |

Batch 2 selesai dingin pada menit 301, hanya 48 menit setelah batch 1, walaupun satu batch butuh ratusan menit. Jarak itu ditentukan oleh sumber daya yang paling lama dipakai bergantian, di jadwal ini panci. Kalau batch 3 datang, cetakan set pertama harus sudah dilepas dan dibersihkan. Di sinilah keterbatasan mulai terasa, dan bab 3 menghitungnya dengan cermat.

Perhatikan juga pergeseran urutan: sumbu untuk batch 1 dipasang saat panci sedang melelehkan. Itu contoh *rearrange*, memakai waktu tunggu yang tidak bisa dihindari untuk pekerjaan lain yang perlu.

### Jarak berjalan

Peta urutan tidak memperlihatkan tempat. Untuk itu buat **spaghetti diagram**: gambar denah ruang, lalu tarik garis mengikuti langkah kaki satu orang selama satu batch. Kalau garisnya kusut seperti mi, ada jarak yang bisa dipangkas. Hitung perkiraan meter dan berapa kali bolak-balik ke gudang. Perancangan tata letak, termasuk jarak aman dari sumber panas, dibahas di bab 9.

## 2.7 Mengukur Waktu

Angka dari ingatan hampir selalu lebih rapi daripada kenyataan. Lakukan **pengamatan waktu** (time study) sederhana.

1. Pilih satu langkah dengan awal dan akhir yang jelas, misalnya dari mengambil sumbu pertama sampai sumbu kesepuluh terpasang.
2. Beri tahu pelaku, dan minta bekerja seperti biasa.
3. Catat minimal 5 sampai 10 pengamatan pada jam dan hari berbeda.
4. Catat gangguan secara terpisah.
5. Lihat rata-rata, median, serta nilai terendah dan tertinggi.

Contoh angka ilustrasi terpisah, waktu memasang sumbu untuk 10 cetakan (detik):

| Pengamatan | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Waktu | 150 | 160 | 145 | 240 | 155 |
| Catatan | | | | Gulungan sumbu habis | |

```
Rata-rata semua          = (150+160+145+240+155) / 5 = 170 detik
Median                   = 155 detik
Rata-rata tanpa no. 4    = (150+160+145+155) / 4 = 152,5 detik
```

Pengamatan keempat jangan langsung dibuang. Ia bukan "data jelek", melainkan informasi: gulungan habis di tengah kerja. Pisahkan menjadi dua angka, yaitu waktu kerja normal sekitar 152,5 detik dan gangguan yang sesekali terjadi. Yang pertama dipakai untuk merencanakan, yang kedua untuk memperbaiki.

Jangan memakai waktu dari orang paling cepat sebagai standar semua orang, dan jangan memakai pengamatan waktu sebagai alat memburu orang. Sediakan juga kelonggaran untuk istirahat, minum, dan keselamatan.

## 2.8 Takt Time

**Takt time** adalah irama yang diminta pasar. Kata "Takt" berasal dari bahasa Jerman, dipakai untuk ketukan atau birama, dan gagasan ini menjadi terkenal lewat sistem produksi Toyota.

```
Takt time = waktu kerja yang tersedia / jumlah unit yang diminta
```

Waktu tersedia adalah waktu kerja bersih, sudah dikurangi istirahat, rapat, dan bersih-bersih terjadwal. Contoh ilustrasi terpisah: satu hari tersedia 420 menit dan permintaan rata-rata 600 batang.

```
420 menit x 60 detik = 25.200 detik
Takt time = 25.200 / 600 = 42 detik per batang
```

Artinya, rata-rata satu batang baik harus keluar setiap 42 detik. Takt time bukan kecepatan mesin dan bukan target untuk membuat orang terburu-buru. Ia hanya pembanding.

Kalau ada cacat, permintaan produksi lebih besar daripada permintaan pelanggan. Dengan cacat 5%, perlu 600 / 0,95 = 631,6, dibulatkan 632 batang, sehingga takt produksi menjadi 25.200 / 632 = 39,9 detik. Cacat membuat irama harus lebih cepat.

### Membandingkan cycle time dengan takt time

Hitung waktu kerja manual per batang dari contoh batch 100 batang. Hanya langkah yang butuh orang terus-menerus dan bersifat mengerjakan produk. Perpindahan yang 10 menit kita pisahkan karena kita ingin menghilangkannya.

```
Timbang 10 + campur 8 + sumbu 25 + tuang 15 + lepas 20 + rapikan 30
+ periksa 10 + kemas 35 = 153 menit per 100 batang
153 x 60 / 100 = 91,8 detik kerja orang per batang
```

Jumlah orang minimum secara teoretis:

```
Orang minimum = total waktu kerja per unit / takt time
              = 91,8 / 42 = 2,19, dibulatkan ke atas menjadi 3 orang
```

Sekarang bagi pekerjaan ke tiga orang.

| Orang | Tugas | Menit per 100 batang | Detik per batang | Masih di bawah takt 42 detik? |
|---|---|---|---|---|
| A | Timbang, campur, sumbu, tuang | 58 | 34,8 | Ya |
| B | Lepas, rapikan | 50 | 30,0 | Ya |
| C | Periksa, kemas | 45 | 27,0 | Ya |

Cycle time lini ini ditentukan oleh orang dengan waktu terpanjang, yaitu A dengan 34,8 detik. Itu lebih cepat daripada takt 42 detik, jadi **dari sisi tenaga kerja** permintaan bisa dipenuhi.

```
Efisiensi keseimbangan = total waktu kerja / (jumlah orang x waktu terpanjang)
                       = 153 / (3 x 58) = 87,9%
```

Peringatan penting: perhitungan ini belum memeriksa panci pemanas dan cetakan. Pendinginan 180 menit per batch berarti cetakan "terkunci" lama. Kalau cetakan hanya 100 buah, dalam 420 menit hanya sedikit batch yang bisa lewat, berapa pun jumlah orangnya. Analisis kapasitas itu ada di bab 3. Jangan menjanjikan 600 batang sehari hanya berdasarkan tabel orang di atas.

Pembagian tugas juga perlu mempertimbangkan keterampilan, keselamatan (siapa yang boleh menangani lilin panas), dan jarak antar meja. Menimbang pewarna di pabrik fiktif ini mungkin hanya boleh dilakukan Pak Hasan. Kalau begitu, itu risiko yang harus dicatat, bukan disembunyikan di dalam tabel.

## 2.9 Pekerjaan Tersembunyi

**Pekerjaan tersembunyi** (hidden work) adalah kegiatan yang memakan waktu dan perhatian tetapi tidak muncul ketika orang menjelaskan prosesnya. Armand Feigenbaum, tokoh manajemen mutu, memakai istilah **hidden factory** (pabrik tersembunyi) untuk kapasitas yang habis buat mengulang dan memperbaiki hal yang salah.

Jenis yang sering ditemukan:

| Jenis | Contoh di pabrik lilin | Contoh di Studio Kanvas |
|---|---|---|
| Pengerjaan ulang (rework) | Melelehkan lagi lilin retak atau belang | Memperbaiki bug yang sama |
| Mencari | Mencari gunting, sumbu, contoh warna | Mencari berkas versi terbaru |
| Bertanya dan menunggu keputusan | "Pak, warnanya sudah pas?" | Menunggu persetujuan klien |
| Penilaian di kepala | Menilai suhu dari tampilan permukaan | Menilai "desain ini cocok untuk klien itu" |
| Menyiapkan dan membersihkan | Membersihkan panci sebelum ganti warna | Menyiapkan lingkungan pengujian |
| Koordinasi | Menelepon pemasok, mengejar pembayaran | Rapat status berulang |
| Perbaikan diam-diam | Karyawan menambal permukaan tanpa bilang | Mengubah data langsung di server |

Mengapa tersembunyi? Karena orang yang ahli melakukannya otomatis. Pak Hasan mungkin melirik permukaan lilin, lalu tahu harus menunggu lima menit lagi. Kalau ditanya "apa langkahnya?", ia akan menjawab "ya dituang". Pengetahuan yang sulit diucapkan seperti ini disebut **tacit knowledge**. Menangkapnya menjadi dokumen dibahas di bab 4. Di bab ini tugasmu cukup menandai **di mana** pengetahuan itu dipakai.

### Cara menemukannya

- **Amati, jangan hanya wawancara.** Catat setiap kali seseorang berhenti, berjalan, bertanya, atau mengulang.
- **Ikuti produknya, lalu ikuti orangnya.** Dua sudut ini memperlihatkan hal berbeda.
- **Tanyakan hari buruk.** "Ceritakan hari paling kacau bulan lalu."
- **Cari wadah sisa.** Ember lilin yang akan dilelehkan lagi adalah data.
- **Tanyakan apa yang terjadi kalau seseorang tidak masuk.** Pekerjaan yang berhenti menunjukkan pekerjaan yang hanya ada pada orang itu.

Contoh angka ilustrasi terpisah: dalam seminggu Dina mencatat tiap kali lilin dilelehkan ulang. Dari 3.000 batang dicetak, 150 dilelehkan lagi. Setiap batang sudah memakan 91,8 detik kerja orang.

```
Kerja terbuang = 150 x 91,8 detik = 13.770 detik = 3,8 jam per minggu
```

Itu belum termasuk energi untuk melelehkan lagi, waktu panci, dan warna yang berubah karena pemanasan ulang. Angka ini menganggap cacat terdeteksi di akhir sehingga seluruh kerja manual sudah terpakai. Kalau sebagian terdeteksi lebih awal, kerja terbuang lebih kecil, dan itu argumen untuk memeriksa lebih dini.

### Membedah satu stasiun

Pekerjaan tersembunyi paling mudah terlihat kalau satu langkah dipecah menjadi elemen kecil. Contoh angka ilustrasi terpisah: langkah "rapikan" untuk 10 batang yang oleh pelakunya digambarkan sebagai "potong sumbu dan ratakan bawah".

| Elemen | Detik | Disebut oleh pelaku? | Catatan |
|---|---|---|---|
| Ambil lilin dari rak | 25 | Tidak | Rak di belakang pekerja |
| Potong sumbu | 40 | Ya | |
| Ratakan dasar | 70 | Ya | |
| Cari alat pengukur panjang sumbu | 20 | Tidak | Alat tidak punya tempat tetap |
| Periksa retak dan warna | 30 | Tidak | Memakai penilaian mata |
| Kikis tetesan di sisi | 35 | Tidak | Tidak selalu diperlukan |
| Susun di nampan | 30 | Tidak | |

```
Total elemen                     = 250 detik
Disebut pelaku (potong, ratakan) = 110 detik = 44%
Tidak disebut                    = 140 detik = 56%
```

Lebih dari separuh waktu tidak muncul dalam penjelasan lisan. Ini bukan karena pelaku menyembunyikan sesuatu. Bagi mereka, mengambil, mencari, dan menyusun adalah "bagian dari bekerja". Dari tabel ini muncul tiga pertanyaan yang bisa langsung diuji: bisakah rak dipindah ke samping, bisakah alat ukur digantung di tempat tetap, dan dari mana tetesan di sisi berasal? Pertanyaan ketiga penting, karena mungkin sebabnya ada di cara menuang, dua langkah sebelumnya. Cacat yang diperbaiki di hilir sering berasal dari hulu.

Perhatikan juga elemen "periksa retak dan warna". Pelaku memutuskan lolos atau tidak hanya dengan mata. Tanyakan: apa batasnya? Seberapa belang yang masih boleh? Kalau dua karyawan menjawab berbeda, kamu menemukan standar yang belum ada. Catat untuk bab 4 dan bab 5.

### Bertanya sambil bekerja

Wawancara di meja menghasilkan cerita yang rapi. Pertanyaan yang diajukan saat pekerjaan berlangsung menghasilkan detail. Beberapa yang sering membuka jalan:

- "Barusan Bapak melihat apa sebelum memutuskan sudah cukup?"
- "Kalau hasilnya tidak seperti ini, apa yang Bapak lakukan?"
- "Bagian mana yang paling susah diajarkan kepada orang baru?"
- "Pekerjaan apa yang Bapak lakukan sebelum saya datang pagi ini?"

Jangan memotong saat pekerja menangani bahan panas. Catat pertanyaanmu dan ajukan setelah titik aman. Ulangi jawaban dengan kalimatmu sendiri untuk memastikan kamu tidak salah tangkap.

## Contoh Terpandu: Peta To-Be Pelita Jaya

Setelah temuan terkumpul, Dina menyusun rancangan to-be. Ini tetap contoh ilustrasi, dan setiap butirnya masih berupa hipotesis yang harus diuji.

| Temuan as-is | Perubahan to-be | Jenis ECRS | Ukuran yang dicek |
|---|---|---|---|
| Pesanan disampaikan lisan | Satu buku atau papan pesanan berisi jumlah, warna, tanggal janji | Simplify | Pesanan terlewat atau salah warna |
| Lilin menunggu dikemas 240 menit | Kemasan disiapkan per batch sejak pagi | Rearrange | Menit menunggu |
| Menunggu cetakan 30 menit | Jadwal lepas cetakan batch sebelumnya ditetapkan | Rearrange | Menit menunggu |
| Takaran hanya diingat Pak Hasan | Takaran ditimbang bersama dan dicatat tiap batch | Simplify | Batch dengan warna menyimpang |
| Bertanya status pesanan | Kolom status di papan pesanan | Eliminate | Jumlah pertanyaan susulan |

Dina tidak menjalankan lima perubahan sekaligus. Kalau semuanya diubah dalam satu minggu, ia tidak akan tahu mana yang berdampak, dan karyawan akan kewalahan. Ia memilih dua yang murah dan aman, yaitu papan pesanan dan penyiapan kemasan. Pencatatan takaran dijalankan bersamaan sebagai pengamatan saja, tanpa mengubah cara Pak Hasan menakar, karena mengubah resep tanpa memahaminya berisiko merusak produk.

Perhatikan urutan pikirnya: amankan informasi, hilangkan antrean yang mudah, baru menyentuh inti proses. Peta to-be yang sudah terbukti kemudian menjadi as-is yang baru, dan siklusnya berulang.

## 2.10 Menganalisis dan Memperbaiki

Setelah peta jujur dan waktu tercatat, ajukan pertanyaan secara berurutan. Urutan yang mudah diingat adalah **ECRS**: Eliminate, Combine, Rearrange, Simplify.

| Langkah | Pertanyaan | Contoh |
|---|---|---|
| Eliminate (hilangkan) | Apakah langkah ini perlu sama sekali? | Papan status pesanan menghapus "sudah jadi belum?" |
| Combine (gabung) | Bisa dikerjakan bersamaan atau oleh orang yang sama? | Periksa sambil merapikan |
| Rearrange (ubah urutan) | Urutan atau tempatnya lebih baik kalau diubah? | Pasang sumbu di batch berikutnya saat batch ini dingin |
| Simplify (sederhanakan) | Bisa dibuat lebih mudah dan sulit salah? | Takaran pewarna dibungkus per batch sebelum mulai |

Mulailah dari menghilangkan. Mengotomatiskan langkah yang seharusnya tidak ada adalah pemborosan berbiaya tinggi. Cara mengenali pemborosan secara lebih sistematis, termasuk tujuh pemborosan lean dan 5S, ada di bab 9.

Gunakan juga pertanyaan **lima kali mengapa** untuk menggali sebab antrean. Mengapa lilin menunggu dikemas 4 jam? Karena dikemas sore. Mengapa sore? Karena menunggu terkumpul banyak. Mengapa harus banyak? Karena plastik diambil dari gudang sekali sehari. Mengapa sekali? Karena gudang dikunci dan kuncinya dibawa satu orang. Solusinya mungkin bukan menambah orang kemas. Alat analisis sebab seperti fishbone dibahas di bab 5.

### Menguji perbaikan

Perbaikan adalah hipotesis sampai terbukti. Format sederhananya:

1. Masalah: lilin menunggu rata-rata 240 menit sebelum dikemas.
2. Dugaan sebab: kemasan diambil sekali sehari.
3. Perubahan: siapkan kemasan untuk tiap batch di meja kemas sejak pagi.
4. Ukuran: menit menunggu, jumlah lilin kotor atau tergores.
5. Lama uji: satu minggu.
6. Keputusan: lanjut, ubah, atau batalkan.

Misalkan setelah uji coba waktu menunggu turun menjadi 60 menit.

```
Flow time baru = 653 - 180 = 473 menit
PCE baru       = 333 / 473 = 70,4%
```

Flow time turun sekitar 27,6% tanpa membeli alat apa pun. Tetapi perhatikan: flow time yang lebih pendek tidak otomatis menaikkan jumlah produksi per hari. Output ditentukan bottleneck (bab 3). Manfaatnya tetap nyata: tumpukan setengah jadi berkurang, masalah mutu ketahuan lebih cepat, dan pesanan mendesak bisa lewat lebih cepat.

## 2.11 Melihat Cacat di Sepanjang Proses

Peta yang baik juga menunjukkan di mana barang gagal dan kembali. Ada ukuran yang disebut **first pass yield** (FPY), yaitu persentase unit yang lolos sebuah langkah pada percobaan pertama tanpa diperbaiki atau diulang. Kalau beberapa langkah berurutan, peluang sebuah unit lolos semuanya adalah hasil kali FPY tiap langkah. Ini disebut **rolled throughput yield** (RTY).

Contoh angka ilustrasi terpisah:

| Langkah | FPY | Jenis kegagalan |
|---|---|---|
| Pasang sumbu | 98% | Sumbu miring |
| Tuang dan dinginkan | 95% | Berlubang atau retak |
| Lepas cetakan | 97% | Patah atau tergores |
| Kemas | 99% | Bungkus sobek |

```
RTY = 0,98 x 0,95 x 0,97 x 0,99 = 0,894 atau 89,4%
```

Setiap angka terlihat tinggi, tetapi sekitar satu dari sepuluh batang mengalami setidaknya satu gangguan. Sebagian mungkin diperbaiki diam-diam dan akhirnya terjual, sehingga angka cacat akhir terlihat kecil. Di situlah pabrik tersembunyi bekerja.

Dua pelajaran dari hitungan ini. Pertama, memperbaiki langkah dengan FPY terendah biasanya paling berharga, tetapi periksa juga biayanya: unit yang gagal di akhir proses sudah menyerap lebih banyak kerja. Kedua, semakin panjang proses, semakin penting setiap langkah benar sejak pertama. Penyebab cacat dan cara mengendalikannya dibahas di bab 5.

## 2.12 Dari Pesanan Sampai Terkirim

Peta produksi hanya memperlihatkan sebagian lead time yang dirasakan pelanggan. Petakan juga aliran informasinya. Contoh angka ilustrasi terpisah untuk satu pesanan lilin warna khusus:

| No | Kejadian | Lama sebelum langkah berikutnya |
|---|---|---|
| 1 | Pesanan diterima lewat pesan singkat | 1 hari sampai diteruskan ke Pak Hasan |
| 2 | Pak Hasan memeriksa stok pewarna | 2 hari menunggu pewarna dibeli |
| 3 | Contoh warna dibuat dan dikirim foto | 1 hari menunggu persetujuan |
| 4 | Produksi dijadwalkan | 2 hari menunggu panci selesai untuk pesanan lain |
| 5 | Produksi dan kemas | 2 hari |
| 6 | Pengiriman | 1 hari |

```
Lead time pesanan = 1 + 2 + 1 + 2 + 2 + 1 = 9 hari
Produksi dan kemas = 2 / 9 = 22,2% dari lead time
```

Pelanggan merasakan sembilan hari, sementara bagian produksi merasa "kami kan cuma dua hari". Keduanya benar. Kalau tujuan strategimu adalah kecepatan, bidang garapan terbesar ada di luar panci: meneruskan pesanan pada hari yang sama, menyimpan pewarna yang sering dipakai, dan punya katalog warna sehingga persetujuan contoh tidak selalu diperlukan. Jumlah pewarna yang perlu disimpan dibahas di bab 6.

### Lembar pengamatan sederhana

Gunakan format ini saat mengamati. Cetak beberapa lembar dan isi dengan tangan.

| Jam mulai | Jam selesai | Langkah | Siapa | Jenis (O, T, I, D, S) | Gangguan atau pertanyaan yang muncul |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |

Beberapa tips. Catat jam, bukan perkiraan durasi. Tulis hal yang terjadi, bukan penilaianmu: "berjalan ke gudang mengambil sumbu", bukan "tidak siap". Kalau dua orang bekerja bersamaan, amati satu orang dulu. Jangan memotret wajah atau merekam video tanpa izin mereka.

### Membawa temuan kembali ke pelaku

Cara menyampaikan temuan menentukan apakah perbaikan akan hidup. Urutan yang biasanya diterima baik:

1. Tunjukkan peta dan minta dikoreksi, tanpa komentar.
2. Sebut hal yang berjalan baik yang kamu lihat.
3. Tunjukkan angka menunggu, bukan nama orang.
4. Tanyakan, "Menurut Bapak dan teman-teman, apa yang paling merepotkan di sini?"
5. Pilih bersama satu perubahan kecil untuk diuji.

Sering kali orang yang mengerjakan sudah lama tahu masalahnya dan sudah punya usul. Mereka hanya belum pernah ditanya dengan cara yang membuat mereka merasa aman menjawab.

## 2.13 Contoh Perusahaan

### Ford dan lini perakitan bergerak

Pada 1913 Ford Motor Company menerapkan lini perakitan bergerak di pabrik Highland Park untuk Model T. Pekerjaan dipecah menjadi langkah-langkah kecil, komponen dibawa ke pekerja, dan produk bergerak melewati stasiun. Waktu perakitan sasis yang semula sekitar dua belas jam turun menjadi sekitar satu setengah jam. Pelajarannya: urutan, jarak, dan pembagian kerja bisa lebih menentukan daripada seberapa keras orang bekerja. Ada juga sisi gelapnya. Pekerjaan yang sangat terpotong terasa membosankan dan tingkat keluar masuk pekerja tinggi, sehingga Ford menaikkan upah harian pada 1914. Desain proses selalu berhubungan dengan manusia, yang dibahas lebih jauh di C08.

### Restoran McDonald bersaudara

Pada 1948, Richard dan Maurice McDonald merombak restoran mereka di San Bernardino, California. Menu dipangkas menjadi sedikit pilihan, pekerjaan dapur dibagi ke pos-pos khusus, dan alat serta urutan dirancang untuk kecepatan. Sistem yang mereka sebut Speedee Service System itu menjadi salah satu dasar model restoran cepat saji. Perhatikan hubungannya dengan bab 1: variasi dikurangi dengan sengaja supaya proses bisa cepat dan konsisten.

## Studi Kasus: Revisi Tak Berujung di Studio Kanvas

> Kasus fiktif, angka ilustrasi terpisah.

Studio Kanvas membuat konten video pendek untuk klien. Janjinya selesai 5 hari kerja. Kenyataannya rata-rata 11 hari. Tim merasa sudah sangat sibuk. Pemimpin tim memetakan satu permintaan:

| No | Langkah | Waktu kerja (jam) | Menunggu sebelumnya (jam kerja) |
|---|---|---|---|
| 1 | Terima permintaan lewat chat | 0,5 | 0 |
| 2 | Tulis naskah | 3 | 8 |
| 3 | Klien menyetujui naskah | 0,5 | 16 |
| 4 | Produksi dan edit | 8 | 8 |
| 5 | Klien meminta revisi | 0,5 | 24 |
| 6 | Revisi | 4 | 8 |
| 7 | Kirim final | 0,5 | 8 |

```
Total waktu kerja   = 0,5 + 3 + 0,5 + 8 + 0,5 + 4 + 0,5 = 17 jam
Total menunggu      = 0 + 8 + 16 + 8 + 24 + 8 + 8 = 72 jam
Flow time           = 89 jam kerja = 89 / 8 = 11,1 hari kerja
Porsi kerja         = 17 / 89 = 19,1%
```

Menambah jam lembur untuk editor hampir tidak akan menolong, karena sebagian besar waktu dihabiskan menunggu. Revisi 4 jam setara setengah dari waktu produksi awal, tanda bahwa kebutuhan klien belum jelas di awal.

Usulan yang bisa diuji:

1. Formulir ringkas di awal berisi tujuan, contoh gaya, durasi, dan siapa yang berhak menyetujui.
2. Batas waktu tanggapan klien ditulis dalam kesepakatan, dan jadwal bergeser kalau terlambat.
3. Persetujuan contoh 15 detik pertama sebelum mengedit seluruh video.
4. Papan status yang memperlihatkan permintaan mana sedang menunggu siapa.

Pertanyaan diskusi: usulan mana yang paling murah diuji minggu depan, dan ukuran apa yang akan kamu pakai?

## Pertanyaan yang Sering Muncul

**Perlu perangkat lunak untuk menggambar peta?** Tidak. Sticky note di dinding lebih baik untuk tahap awal, karena semua orang bisa memindahkannya. Setelah disepakati, foto dindingnya, lalu kalau perlu salin ke alat gambar apa pun. Peta yang indah tetapi tidak pernah dikoreksi pelakunya kurang berguna daripada kertas yang penuh coretan.

**Bagaimana kalau tiap batch dikerjakan dengan cara berbeda?** Itu sendiri temuan penting. Petakan dua atau tiga batch terpisah, lalu tandai perbedaannya. Tanyakan apakah perbedaan itu disengaja, misalnya karena cuaca atau warna, atau sekadar kebiasaan orang yang berbeda. Perbedaan yang disengaja perlu ditulis sebagai aturan. Yang tidak disengaja perlu disepakati satu cara terbaiknya. Jangan menyeragamkan sesuatu sebelum tahu mengapa ia bervariasi.

**Bagaimana kalau data waktu saya sedikit sekali?** Tulis jumlah pengamatannya di samping angka. "Rata-rata 35 menit dari tiga batch" jauh lebih jujur daripada "35 menit". Untuk keputusan yang murah dan bisa dibatalkan, data sedikit sudah cukup. Untuk keputusan yang mahal, misalnya membeli alat, kumpulkan lebih banyak.

**Apakah semua pekerjaan tersembunyi harus dihilangkan?** Tidak. Sebagian justru menjaga mutu, misalnya melirik permukaan lilin sebelum menuang tambahan. Yang perlu dilakukan adalah memunculkannya, menilai fungsinya, lalu memutuskan: dipertahankan dan diajarkan, disederhanakan, atau dihapus. Menghapus pemeriksaan yang tidak kamu pahami bisa menaikkan cacat tanpa kamu tahu penyebabnya.

**Bagaimana dengan usaha software yang pekerjaannya tidak terlihat?** Ikuti satu permintaan, bukan satu orang. Catat kapan permintaan masuk, kapan mulai dikerjakan, kapan menunggu, dan kapan selesai. Riwayat pesan, papan tugas, dan riwayat perubahan kode bisa menjadi sumber waktu yang lebih jujur daripada ingatan. Tetap tanyakan kepada tim, karena pekerjaan seperti berpikir, berdiskusi, dan membantu rekan tidak selalu meninggalkan jejak.

## Daftar Periksa Sebelum Menyatakan Peta Selesai

- Titik mulai, titik selesai, dan unit yang diikuti tertulis di bagian atas.
- Setiap keputusan punya semua cabang, termasuk jalur gagal dan ulang.
- Menunggu dan memindahkan muncul sebagai langkah tersendiri.
- Setiap langkah punya pelaku, dan perpindahan tangan ditandai.
- Waktu berasal dari pengamatan, dengan jumlah pengamatan yang disebut.
- Titik yang hanya bisa diputuskan satu orang diberi tanda khusus.
- Titik yang berisiko keselamatan diberi tanda khusus.
- Peta sudah dikoreksi oleh orang yang mengerjakan.
- Tanggal dan nama penyusun tercantum.

Kalau ada butir yang belum terpenuhi, peta masih boleh dipakai untuk berdiskusi, tetapi jangan dijadikan dasar keputusan mahal. Simpan versi lama. Membandingkan peta hari ini dengan peta enam bulan lagi adalah salah satu bukti paling jelas bahwa usaha keluargamu memang berubah, dan menjadi catatan bagi siapa pun yang kelak menggantikanmu.

## Kesalahan Umum

- **Menggambar cara yang ideal.** Peta as-is harus memuat cabang, antrean, dan pengulangan.
- **Memetakan dari ruang kantor.** Tanpa melihat langsung, peta hanya berisi asumsi.
- **Terlalu rinci sejak awal.** Ratusan kotak membuat orang menyerah sebelum menganalisis.
- **Mencampur flow time, cycle time, dan takt time.** Ketiganya menjawab pertanyaan berbeda.
- **Menganggap semua waktu orang sebanding dengan waktu mesin.** Pendinginan tidak butuh tenaga tetapi memakai cetakan.
- **Mempercepat langkah yang bukan masalah.** Menghemat 2 menit menuang tidak berarti banyak kalau lilin menunggu 4 jam.
- **Menilai orang, bukan proses.** Kalau pengamatan terasa seperti inspeksi, datanya akan palsu.
- **Melupakan keselamatan demi kecepatan.** Jalan pintas di dekat bahan panas bisa berakibat fatal.
- **Tidak mengukur setelah perubahan.** Tanpa angka sebelum dan sesudah, perbaikan hanya klaim.

## Rangkuman

Proses adalah rangkaian kegiatan dengan batas, input, dan output. SIPOC memberi gambaran besar, flowchart menunjukkan urutan dan cabang, swimlane menunjukkan pelaku dan perpindahan tangan. Peta yang baik dibuat dari pengamatan dan divalidasi pelakunya. Flow time adalah total waktu melewati proses, cycle time adalah jarak antar keluaran, dan takt time adalah jarak yang dibutuhkan permintaan. Analisis value-added memperlihatkan bahwa menunggu sering jauh lebih besar daripada bekerja. Pekerjaan tersembunyi seperti mengulang, mencari, dan menilai dari pengalaman harus dimunculkan. Perbaiki dengan menghilangkan, menggabung, mengurutkan ulang, dan menyederhanakan, lalu ukur hasilnya.

## Glosarium

| Istilah | Arti |
|---|---|
| Proses | Rangkaian kegiatan yang mengubah input menjadi output |
| SIPOC | Supplier, Input, Process, Output, Customer |
| Flowchart | Diagram urutan langkah dan keputusan |
| Swimlane | Flowchart yang dibagi per pelaku |
| Gemba walk | Mengamati langsung di tempat kerja |
| Handoff | Perpindahan pekerjaan antar orang |
| Flow time | Total waktu satu unit melewati proses |
| Cycle time | Selang antar keluaran |
| Takt time | Waktu tersedia dibagi permintaan |
| Value-added | Kegiatan yang mengubah produk dan dihargai pelanggan |
| PCE | Waktu value-added dibagi flow time |
| FPY | Persentase lolos pada percobaan pertama di satu langkah |
| RTY | Hasil kali FPY semua langkah |
| Rework | Pengerjaan ulang |
| Tacit knowledge | Pengetahuan dari pengalaman yang sulit diucapkan |
| ECRS | Eliminate, Combine, Rearrange, Simplify |

## Soal Latihan

### A. Konsep

1. Mengapa batas proses harus ditentukan sebelum memetakan?
2. Apa yang ditunjukkan swimlane yang tidak terlihat di flowchart biasa?
3. Jelaskan beda as-is, should-be, dan to-be.
4. Jelaskan beda cycle time, flow time, dan takt time.
5. Mengapa takt time bukan target untuk menyuruh orang bekerja terburu-buru?
6. Beri dua contoh pekerjaan tersembunyi di usaha keluarga dan cara menemukannya.
7. Mengapa "hilangkan" didahulukan daripada "sederhanakan"?
8. Mengapa flow time yang turun belum tentu menaikkan output harian?

### B. Hitungan

**B1.** (angka ilustrasi terpisah) Waktu bersih 450 menit per hari, permintaan 900 batang. Hitung takt time dalam detik. Kalau tingkat cacat 10% dan cacat tidak bisa dijual, berapa batang harus dicetak dan berapa takt produksinya?

**B2.** (angka ilustrasi terpisah) Satu batch melewati: persiapan 20 menit (NNVA), lelehkan 30 menit (VA), menunggu 45 menit (NVA), tuang 15 menit (VA), dingin 120 menit (VA), menunggu 90 menit (NVA), rapikan dan kemas 40 menit (VA). Hitung flow time dan PCE. Berapa PCE kalau kedua waktu menunggu dipangkas separuh?

**B3.** (angka ilustrasi terpisah) Waktu kerja manual per unit: P 20 detik, Q 35 detik, R 25 detik, S 15 detik, T 30 detik. Takt time 50 detik. Hitung jumlah orang minimum teoretis. Susun penugasan dengan urutan P, Q, R, S, T harus tetap (tiap orang mengerjakan langkah yang berdampingan), lalu hitung cycle time dan efisiensi keseimbangan.

**B4.** (angka ilustrasi terpisah) Pengamatan waktu kemas satu kardus (detik): 80, 85, 78, 130, 82, 84. Pengamatan keempat terjadi karena lakban habis. Hitung rata-rata semua, median, dan rata-rata tanpa pengamatan keempat. Jelaskan cara memakai tiap angka.

### C. Penerapan dan Kasus

**B5.** (angka ilustrasi terpisah) Tiga langkah berurutan punya FPY 96%, 90%, dan 98%. Hitung RTY. Dari 2.000 unit yang masuk, kira-kira berapa yang lolos semua langkah tanpa gangguan? Langkah mana yang kamu periksa lebih dulu?

**C1.** Gambarkan flowchart (boleh dalam teks) untuk proses menerima dan memenuhi pesanan lilin, dengan minimal dua titik keputusan.

**C2. "Kata Pak Joko cuma lima langkah."** Pemilik usaha fiktif bernama Pak Joko mengatakan prosesnya hanya "leleh, warnai, tuang, lepas, kemas". Namun produksi sering terlambat dua hari. Susun rencana pengamatanmu: apa yang dicari, data apa yang dikumpulkan, dan bagaimana menjaga agar Pak Joko dan karyawannya tidak merasa dihakimi.

## Tugas Lapangan: Peta Proses Pertama

Alokasikan dua minggu. Ini bahan awal proyek matkul.

> Minta izin ayahmu dan jelaskan kepada karyawan bahwa yang dinilai adalah prosesnya, bukan orangnya. Jangan mengganggu pekerja yang sedang menangani bahan panas.

1. **Pilih satu produk** yang paling sering dibuat dan tetapkan batas prosesnya.
2. **Buat SIPOC** satu halaman.
3. **Jalani satu batch penuh** dan tulis setiap langkah, termasuk menunggu dan memindahkan.
4. **Gambar flowchart atau swimlane** as-is, lalu minta ayahmu dan karyawan mengoreksinya.
5. **Ukur waktu** setiap langkah minimal untuk tiga batch, dan tiga langkah manual utama minimal lima kali.
6. **Tandai pekerjaan tersembunyi** dan semua titik yang hanya bisa diputuskan satu orang. Daftar ini akan menjadi bahan utama bab 4.
7. **Hitung** flow time, PCE, dan takt time berdasarkan data pesananmu.
8. **Pilih satu perbaikan kecil**, tulis format uji enam butir, lalu jalankan satu minggu kalau ayahmu setuju.

Kirim peta, tabel waktu, dan catatanmu kepada Claude sebagai dosen. Sertakan hal yang belum bisa kamu ukur.

## Bacaan Lanjutan

- Mike Rother dan John Shook, *Learning to See*. Panduan memetakan aliran nilai (value stream mapping).
- Jay Heizer, Barry Render, dan Chuck Munson, *Operations Management*. Bab strategi proses dan desain kerja.
- Taiichi Ohno, *Toyota Production System*. Latar belakang takt time dan pemborosan.
- Eliyahu M. Goldratt, *The Goal*. Teruskan membaca, karena bab berikutnya membahas bottleneck.

Di bab 3 kamu akan menjawab pertanyaan yang sengaja ditunda di sini: berapa sebenarnya kemampuan pabrik, dan bagian mana yang membatasinya.
