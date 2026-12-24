# Bab 9. Analisis Keputusan

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu bisa:

1. Memecah sebuah keputusan menjadi pilihan, kemungkinan keadaan, peluang, dan hasil.
2. Menyusun payoff table dan membandingkan beberapa kriteria keputusan.
3. Menghitung expected value dan memahami apa yang tidak diceritakannya.
4. Menghitung nilai informasi sebelum membayar survei, uji coba, atau konsultan.
5. Menggambar pohon keputusan bertahap dan menyelesaikannya dari kanan ke kiri.
6. Menguji seberapa peka sebuah keputusan terhadap asumsi.
7. Membuat simulasi Monte Carlo sederhana di Excel dan membaca hasilnya dengan benar.
8. Menulis catatan keputusan yang bisa dievaluasi di kemudian hari.

## Cara Belajar Bab Ini

Alokasikan sekitar 9 jam. Kerjakan setiap tabel sendiri di spreadsheet, jangan hanya membacanya. Bagian 9.2 sampai 9.6 memakai hitungan yang sederhana, hanya perkalian dan penjumlahan. Kesulitannya ada pada menyusun masalah dengan jujur. Bagian 9.8 tentang simulasi paling enak dipelajari sambil membuka Excel.

Modal yang dipakai: peluang bersyarat dan teorema Bayes (bab 2), distribusi (bab 3), dan cara menyatakan ketidakpastian perkiraan (bab 4). Bila perkiraan permintaanmu datang dari forecasting, lihat bab 8.

## 9.1 Anatomi Sebuah Keputusan

Di bisnis kecil, keputusan sering diambil dengan satu kalimat: "Kayaknya musim ini ramai, kita produksi banyak saja." Kalimat itu mencampur tiga hal yang berbeda: pilihan yang kamu kendalikan (produksi banyak), dugaan tentang dunia yang tidak kamu kendalikan (ramai), dan penilaian bahwa akibatnya kalau salah masih bisa diterima. **Analisis keputusan** (decision analysis) memisahkan ketiganya supaya masing-masing bisa diperiksa.

Empat bahan dasarnya:

| Bahan | Istilah Inggris | Pertanyaan | Contoh di pabrik lilin |
|---|---|---|---|
| Alternatif | Alternative, decision | Apa saja yang bisa kita pilih? | Produksi 600, 1.000, atau 1.400 lusin |
| Keadaan | State of nature | Apa yang bisa terjadi di luar kendali kita? | Permintaan rendah, sedang, tinggi |
| Peluang | Probability | Seberapa mungkin tiap keadaan? | 30%, 50%, 20% |
| Hasil | Payoff | Apa akibat tiap kombinasi? | Laba kotor dalam rupiah |

### Susun alternatif dengan sungguh-sungguh

Kesalahan paling mahal sering terjadi sebelum hitungan dimulai: alternatifnya hanya dua, "lakukan" atau "tidak". Padahal hampir selalu ada pilihan ketiga dan keempat: lakukan sebagian dulu, tunda sambil mengumpulkan informasi, atau lakukan dengan syarat yang membatasi kerugian (uang muka dari pembeli, kontrak bertahap, hak membatalkan). Biasakan menulis minimal tiga alternatif sebelum menilai satu pun.

Sertakan juga "tidak melakukan apa-apa" sebagai alternatif yang dinilai dengan jujur. Diam punya hasil juga, misalnya pelanggan pindah atau kesempatan hilang.

### Keadaan harus saling lepas dan lengkap

Daftar keadaan harus **mutually exclusive** (tidak tumpang tindih) dan **collectively exhaustive** (mencakup semua kemungkinan yang berarti). "Permintaan naik" dan "kompetitor turun harga" bukan dua keadaan dalam satu daftar, karena keduanya bisa terjadi bersamaan. Kalau dua ketidakpastian sama pentingnya, buat dua cabang berurutan di pohon keputusan, bukan satu daftar campuran.

### Keputusan yang baik dan hasil yang baik

Keputusan dinilai dari mutu prosesnya dengan informasi yang tersedia saat itu. Hasil dipengaruhi keberuntungan. Orang yang memproduksi besar-besaran tanpa hitungan lalu kebetulan laris mendapat hasil bagus dari keputusan yang buruk. Kalau keluarga menyimpulkan "cara itu terbukti berhasil", kebiasaan buruknya akan diulang sampai suatu musim yang mahal. Menilai keputusan hanya dari hasilnya disebut **outcome bias**. Obatnya sederhana: tulis alasan dan perkiraanmu sebelum hasil diketahui (bagian 9.10).

## 9.2 Payoff Table

Kita pakai satu contoh di beberapa subbab. Semua angka di contoh ini adalah ilustrasi terpisah, bukan data baku Januari Pelita Jaya.

Dina harus memutuskan berapa lusin lilin hias musiman yang diproduksi. Produksi harus dilakukan sebelum pesanan datang. Data ilustrasinya:

- Harga jual Rp 30.000 per lusin.
- Biaya variabel produksi Rp 18.000 per lusin.
- Lilin yang tidak terjual di musimnya dijual obral Rp 12.000 per lusin.
- Permintaan yang mungkin: 600 lusin (peluang 0,3), 1.000 lusin (0,5), atau 1.400 lusin (0,2).
- Pilihan produksi: 600, 1.000, atau 1.400 lusin.

Permintaan yang tidak terpenuhi dianggap hilang tanpa biaya tambahan. Itu asumsi, dan nanti kita persoalkan.

Untuk produksi Q dan permintaan D:

```
Laba kotor = 30.000 x min(Q, D) + 12.000 x max(Q - D, 0) - 18.000 x Q
```

Contoh: produksi 1.400, permintaan 600. Terjual normal 600 lusin (Rp 18 juta), sisa 800 lusin diobral (Rp 9,6 juta), biaya produksi Rp 25,2 juta. Hasilnya Rp 2,4 juta.

**Payoff table** (tabel hasil), dalam juta rupiah:

| Produksi | Permintaan 600 | Permintaan 1.000 | Permintaan 1.400 |
|---|---|---|---|
| 600 lusin | 7,2 | 7,2 | 7,2 |
| 1.000 lusin | 4,8 | 12,0 | 12,0 |
| 1.400 lusin | 2,4 | 9,6 | 16,8 |

Sebelum memasukkan peluang, tabel ini sudah berguna. Produksi 600 memberi hasil pasti. Produksi 1.400 punya hasil terbaik yang paling tinggi dan hasil terburuk yang paling rendah. Tidak ada pilihan yang unggul di semua kolom, jadi ada pertukaran yang harus diputuskan.

Kalau ada alternatif yang di semua kolom tidak lebih baik daripada alternatif lain, dan di sedikitnya satu kolom lebih buruk, ia disebut **dominated** (didominasi) dan boleh langsung dicoret.

### Menyusunnya di Excel

Buat tabel yang bisa dihidupkan ulang dengan angka lain. Taruh asumsi di satu tempat, jangan diketik di dalam rumus:

```
B1 harga jual     30000
B2 biaya produksi 18000
B3 harga obral    12000
A6:A8  pilihan produksi (600, 1000, 1400)
B5:D5  permintaan (600, 1000, 1400)
B4:D4  peluang (0,3  0,5  0,2)

B6 =$B$1*MIN($A6;B$5) + $B$3*MAX($A6-B$5;0) - $B$2*$A6
E6 =SUMPRODUCT($B$4:$D$4; B6:D6)
```

Salin B6 ke seluruh tabel dan E6 ke bawah. Tanda dolar mengunci baris peluang dan sel asumsi, kebiasaan yang kamu kenal dari PRE3. Keuntungannya terasa saat ayahmu bertanya, "Kalau harga obralnya cuma sembilan ribu?" Kamu cukup mengubah satu sel.

Periksa juga satu atau dua sel dengan tangan. Rumus yang salah tetapi rapi adalah salah satu sumber keputusan buruk yang paling sulit ketahuan.

## 9.3 Kriteria Tanpa Peluang

Kadang kamu sungguh tidak punya dasar untuk menaksir peluang, misalnya produk yang sama sekali baru. Ada tiga kriteria klasik.

**Maximin** memilih alternatif yang hasil terburuknya paling tinggi. Ini sikap hati-hati. Hasil terburuk: 600 lusin memberi 7,2, 1.000 lusin memberi 4,8, dan 1.400 lusin memberi 2,4. Pilih 600.

**Maximax** memilih alternatif yang hasil terbaiknya paling tinggi. Ini sikap optimistis. Hasil terbaik: 7,2, 12,0, dan 16,8. Pilih 1.400.

**Minimax regret** memilih alternatif yang penyesalan maksimumnya paling kecil. **Regret** (penyesalan, atau opportunity loss) di satu sel adalah selisih antara hasil terbaik di kolom itu dan hasil sel tersebut.

| Produksi | Regret bila 600 | Regret bila 1.000 | Regret bila 1.400 | Regret terbesar |
|---|---|---|---|---|
| 600 lusin | 0 | 4,8 | 9,6 | 9,6 |
| 1.000 lusin | 2,4 | 0 | 4,8 | 4,8 |
| 1.400 lusin | 4,8 | 2,4 | 0 | 4,8 |

Minimax regret menghasilkan seri antara 1.000 dan 1.400.

Tiga kriteria memberi jawaban berbeda. Itu bukan cacat hitungan. Masing-masing mencerminkan sikap terhadap risiko. Manfaat latihan ini dalam diskusi keluarga: ketika ayahmu ingin produksi sedikit dan kamu ingin banyak, mungkin perbedaannya bukan pada data, melainkan pada kriteria yang dipakai tanpa disadari. Begitu kriterianya disebut, perdebatan jadi lebih jelas.

## 9.4 Expected Value

Kalau peluang bisa ditaksir, kita bisa menimbang tiap hasil dengan peluangnya. **Expected value** (EV, nilai harapan) adalah rata-rata tertimbang hasil:

```
EV = jumlah dari (peluang keadaan x hasil pada keadaan itu)
```

| Produksi | Hitungan | EV (juta) |
|---|---|---|
| 600 | 0,3 x 7,2 + 0,5 x 7,2 + 0,2 x 7,2 | 7,20 |
| 1.000 | 0,3 x 4,8 + 0,5 x 12,0 + 0,2 x 12,0 | 9,84 |
| 1.400 | 0,3 x 2,4 + 0,5 x 9,6 + 0,2 x 16,8 | 8,88 |

Dengan kriteria EV, pilihan terbaik adalah 1.000 lusin.

### Apa arti EV dan apa yang bukan

EV Rp 9,84 juta bukan hasil yang akan terjadi. Dengan produksi 1.000, hasilnya Rp 4,8 juta atau Rp 12 juta, tidak pernah Rp 9,84 juta. EV adalah rata-rata jangka panjang kalau keputusan sejenis diulang berkali-kali. Karena itu EV cocok sebagai pedoman untuk keputusan yang sering berulang dan nilainya kecil dibanding kemampuan usaha. Untuk keputusan sekali seumur usaha yang bisa membuatmu bangkrut, EV saja tidak cukup.

### Cara pikir marginal

Ada jalan pintas yang membantu memahami mengapa 1.000 menang. Setiap lusin tambahan yang terjual menghasilkan margin Rp 12.000 (30.000 dikurangi 18.000). Setiap lusin tambahan yang tidak terjual di musimnya merugikan Rp 6.000 (18.000 dikurangi 12.000). Menambah produksi masih menguntungkan selama:

```
P(terjual) x 12.000 > (1 - P(terjual)) x 6.000
P(terjual) > 6.000 / (12.000 + 6.000) = 1/3
```

Peluang permintaan lebih dari 600 adalah 0,7, jauh di atas 1/3, maka naik dari 600 ke 1.000 layak. Peluang permintaan lebih dari 1.000 hanya 0,2, di bawah 1/3, maka naik ke 1.400 tidak layak.

Pola ini dikenal sebagai **newsvendor problem** (masalah penjual koran): barang yang nilainya cepat turun, dipesan sebelum permintaan diketahui. Berlaku untuk lilin musiman, kue, tiket acara, dan kapasitas server yang disewa di muka. Pengelolaan persediaan yang berulang sepanjang tahun adalah topik operasi di C07.

### Kalau kehilangan pelanggan juga punya biaya

Tadi kita menganggap permintaan yang tidak terpenuhi tidak berbiaya. Kalau pelanggan grosir yang kehabisan barang cenderung pindah ke pemasok lain, ada **shortage cost** (biaya kekurangan) selain margin yang hilang. Misalkan taksirannya Rp 6.000 per lusin. Manfaat tiap lusin tambahan yang terjual menjadi 12.000 + 6.000 = 18.000, sehingga batasnya turun menjadi 6.000 / 24.000 = 0,25. Peluang 0,2 untuk permintaan 1.400 masih di bawah batas itu, jadi 1.000 tetap dipilih, tetapi jaraknya menipis. Angka biaya kekurangan sulit diukur. Lebih baik mencobanya dengan beberapa nilai daripada berpura-pura nilainya nol.

## 9.5 Nilai Informasi

Sebelum memutuskan, kamu mungkin bisa membayar untuk tahu lebih banyak: menghubungi toko langganan, membuka pre-order, atau membuat uji coba. Berapa paling mahal informasi itu layak dibeli?

### EVPI

Bayangkan ada peramal yang selalu benar. Kalau ia bilang permintaan 600, kamu produksi 600 (hasil 7,2). Kalau 1.000, produksi 1.000 (12,0). Kalau 1.400, produksi 1.400 (16,8). Sebelum ia bicara, hasil harapan dengan informasi sempurna:

```
EV dengan informasi sempurna = 0,3 x 7,2 + 0,5 x 12,0 + 0,2 x 16,8 = 11,52 juta
EVPI = 11,52 - 9,84 = 1,68 juta
```

**EVPI** (expected value of perfect information) adalah batas atas harga informasi apa pun tentang permintaan itu. Kalau sebuah lembaga menawarkan riset pasar Rp 5 juta untuk keputusan ini, kamu bisa menolaknya tanpa membaca proposalnya: informasi yang sempurna sekalipun hanya bernilai Rp 1,68 juta.

Informasi hanya bernilai kalau ia bisa mengubah keputusan. Kalau apa pun hasil surveinya kamu tetap memproduksi 1.000, survei itu bernilai nol untuk keputusan ini, semenarik apa pun grafiknya.

### EVSI: informasi yang tidak sempurna

Informasi nyata bisa keliru. **EVSI** (expected value of sample information) menghitung nilai informasi yang tidak sempurna memakai teorema Bayes dari bab 2. Kita hitung lengkap pada contoh Studio Kanvas di bagian berikut, karena ia paling mudah dilihat lewat pohon.

## 9.6 Pohon Keputusan

Payoff table cukup untuk satu keputusan dan satu ketidakpastian. Kalau keputusan berurutan, pakai **decision tree** (pohon keputusan).

Notasinya:

- Kotak adalah **decision node**: kamu memilih.
- Lingkaran adalah **chance node**: keadaan menentukan, dengan peluang yang jumlahnya 1.
- Ujung cabang berisi hasil akhir, sudah termasuk semua biaya di sepanjang jalan.

Pohon diselesaikan dengan **rollback**, dari kanan ke kiri: di lingkaran hitung expected value, di kotak pilih yang terbaik dan coret yang lain.

### Kasus: produk media berbayar Studio Kanvas

Studio Kanvas (fiktif) menimbang peluncuran buletin berbayar. Angka berikut ilustrasi terpisah:

- Kalau diluncurkan dan laku (peluang 0,4), keuntungan bersih Rp 120 juta.
- Kalau diluncurkan dan gagal (peluang 0,6), kerugian Rp 60 juta.
- Kalau tidak diluncurkan, hasilnya nol.

Tanpa informasi tambahan:

```
EV luncurkan = 0,4 x 120 + 0,6 x (-60) = 48 - 36 = 12 juta
```

EV positif, jadi menurut EV luncurkan, meski peluang gagalnya 60%. Sekarang EVPI-nya: dengan informasi sempurna kamu hanya meluncurkan saat akan laku, hasil harapannya 0,4 x 120 = 48 juta. EVPI = 48 - 12 = 36 juta. Informasi di sini berpotensi sangat bernilai, karena ketidakpastiannya besar dan kerugiannya besar.

### Menambahkan uji pasar

Tim bisa menjalankan uji pasar dulu seharga Rp 8 juta, misalnya halaman pre-order selama empat minggu. Uji ini tidak sempurna. Berdasarkan penilaian tim (ilustrasi):

- Kalau produknya memang akan laku, peluang hasil uji positif 0,80.
- Kalau produknya akan gagal, peluang hasil uji tetap positif 0,25.

Pohonnya, dalam bentuk teks:

```
[Keputusan 1] Uji pasar atau tidak?
|
|-- Tidak uji
|     [Keputusan] luncurkan (EV 12) atau batal (0)  -> luncurkan: 12
|
|-- Uji (biaya 8)
      (Peluang) hasil uji
      |-- Positif (0,47) -> [Keputusan] luncurkan (EV 62,6) atau batal (0)
      |-- Negatif (0,53) -> [Keputusan] luncurkan (EV -32,8) atau batal (0)
```

Angka di dalamnya berasal dari Bayes. Peluang uji positif:

```
P(positif) = 0,4 x 0,80 + 0,6 x 0,25 = 0,32 + 0,15 = 0,47
```

Peluang laku setelah hasil positif dan negatif:

```
P(laku | positif) = 0,32 / 0,47 = 0,681
P(laku | negatif) = (0,4 x 0,20) / 0,53 = 0,08 / 0,53 = 0,151
```

EV meluncurkan di tiap keadaan informasi:

```
Positif: 0,681 x 120 - 0,319 x 60 = 62,6 juta   -> luncurkan
Negatif: 0,151 x 120 - 0,849 x 60 = -32,8 juta  -> batal, hasil 0
```

Rollback ke lingkaran hasil uji:

```
EV dengan uji, sebelum biaya = 0,47 x 62,6 + 0,53 x 0 = 29,4 juta
EVSI = 29,4 - 12 = 17,4 juta
EV dengan uji, setelah biaya = 29,4 - 8 = 21,4 juta
```

Karena 21,4 lebih besar daripada 12, jalankan uji pasar, lalu luncurkan hanya kalau hasilnya positif.

### Tiga hal yang perlu diperhatikan

Pertama, uji pasar bernilai karena hasil negatif akan **mengubah** tindakan. Kalau tim sudah bertekad meluncurkan apa pun hasilnya, Rp 8 juta itu terbuang. Sepakati aturan keputusannya sebelum uji dijalankan.

Kedua, uji yang tidak sempurna tetap berguna. Hasil positif menaikkan peluang laku dari 40% ke sekitar 68%, belum pasti. Sekitar sepertiga peluncuran setelah uji positif masih akan gagal. Itu bukan bukti ujinya jelek.

Ketiga, angka 0,80 dan 0,25 adalah penilaian. Ujilah: seandainya uji lebih lemah, misalnya 0,65 dan 0,40, maka P(positif) = 0,26 + 0,24 = 0,50 dan EV luncurkan setelah positif = 0,52 x 120 - 0,48 x 60 = 33,6 juta. EV dengan uji setelah biaya = 0,50 x 33,6 - 8 = 8,8 juta, lebih rendah daripada 12. Uji yang lemah tidak layak dibeli. Jadi mutu rancangan uji menentukan nilainya, dan rancangan eksperimen yang baik ada di bab 6.

### Keputusan bertahap dan opsi

Pohon di atas menunjukkan nilai sesuatu yang penting: hak untuk berhenti. Keputusan yang dipecah bertahap, dengan titik evaluasi yang jelas, sering lebih bernilai daripada satu komitmen besar. Pemikiran ini disebut **real options**. Untuk penilaian investasi jangka panjang dengan nilai waktu uang, lihat C03.

Hati-hati juga dengan **sunk cost** (biaya hangus). Di titik keputusan "luncurkan atau batal", uang Rp 8 juta untuk uji sudah keluar di kedua cabang. Ia tidak boleh memengaruhi pilihan saat itu.

## 9.7 Risiko, Utility, dan Sensitivitas

### Ketika EV bukan seluruh cerita

Bayangkan dua tawaran (ilustrasi):

- Tawaran A: menerima Rp 40 juta pasti.
- Tawaran B: peluang 50% memperoleh Rp 150 juta, peluang 50% rugi Rp 50 juta.

EV tawaran B adalah Rp 50 juta, lebih tinggi daripada A. Banyak pemilik usaha kecil tetap memilih A, dan itu bisa sangat masuk akal. Kalau kerugian Rp 50 juta berarti gaji karyawan tidak terbayar, akibatnya jauh melebihi angka rupiahnya.

Teori **utility** (kegunaan) menangkap hal ini: nilai satu rupiah bergantung pada kondisimu. Orang yang lebih memilih hasil pasti yang lebih kecil daripada gamble dengan EV lebih tinggi disebut **risk averse** (menghindari risiko). Yang netral disebut risk neutral, yang mencari risiko disebut risk seeking.

Jumlah pasti yang membuatmu tidak peduli antara "menerima pasti" dan "berjudi" disebut **certainty equivalent**. Kalau tawaran B kamu rasakan setara dengan menerima Rp 25 juta pasti, maka selisih EV Rp 50 juta dengan Rp 25 juta adalah **risk premium** pribadimu.

Untuk usaha kecil, kamu jarang perlu fungsi utility formal. Aturan praktis yang lebih berguna:

1. Tentukan dulu **kerugian maksimum yang sanggup ditanggung** tanpa mengancam kelangsungan usaha dan kebutuhan keluarga.
2. Coret alternatif yang bisa melewati batas itu, walaupun EV-nya paling tinggi.
3. Di antara sisanya, bandingkan EV dan sebaran hasilnya.

Di contoh buletin, peluang rugi Rp 60 juta adalah 0,6 tanpa uji. Dengan uji dan aturan "luncurkan hanya kalau positif", peluang berakhir rugi besar turun menjadi 0,47 x 0,319 = 0,15 (rugi Rp 68 juta termasuk biaya uji), dan cabang batal hanya rugi Rp 8 juta. Uji pasar menaikkan EV sekaligus memangkas peluang rugi besar.

### Sensitivity analysis

Peluang dalam contoh lilin adalah taksiran. Pertanyaan yang lebih berguna daripada "apakah 0,2 itu tepat" adalah "seberapa jauh angka itu harus meleset sebelum keputusanku berubah". Itulah **sensitivity analysis**.

Bandingkan produksi 1.000 dan 1.400. Kalau permintaan 1.400, produksi 1.400 unggul Rp 4,8 juta. Kalau permintaan 1.000 atau kurang, ia kalah Rp 2,4 juta. Dengan p sebagai peluang permintaan tinggi:

```
p x 4,8 - (1 - p) x 2,4 = 0
p = 2,4 / 7,2 = 1/3
```

Selama kamu yakin peluang permintaan tinggi di bawah 33%, produksi 1.000 lebih baik. Taksiran 20% punya jarak aman 13 poin persentase. Nilai batas seperti ini disebut **break-even probability**.

Diskusi menjadi jauh lebih produktif. Kamu tidak perlu memaksa ayahmu menyebut angka tepat. Cukup tanyakan: "Menurut Ayah, apakah lebih dari satu dari tiga musim permintaannya setinggi itu?"

Lakukan hal yang sama untuk harga, biaya, dan harga obral. Ubah satu angka, biarkan yang lain tetap, catat di mana keputusan berbalik. Grafik batang yang mengurutkan asumsi dari yang pengaruhnya terbesar disebut **tornado diagram**.

### Titik balik untuk harga

Peluang bukan satu-satunya asumsi. Memakai cara marginal dari 9.4, kita bisa mencari batas harga yang membuat pilihan 1.000 lusin berubah.

| Asumsi yang diubah | Nilai dasar | Keputusan berubah bila | Arah perubahan |
|---|---|---|---|
| Peluang permintaan 1.400 (dibanding 1.000) | 0,2 | di atas 0,33 | naik ke 1.400 |
| Harga obral per lusin | Rp 12.000 | di atas Rp 15.000 | naik ke 1.400 |
| Harga jual per lusin | Rp 30.000 | di atas Rp 42.000 | naik ke 1.400 |
| Harga jual per lusin | Rp 30.000 | di bawah sekitar Rp 20.600 | turun ke 600 |

Cara membaca baris kedua: kalau sisa lilin bisa dijual Rp 15.000, kerugian per lusin sisa tinggal Rp 3.000, sehingga batas peluangnya menjadi 3.000 / 15.000 = 0,2, persis sama dengan peluang permintaan 1.400. Di atas harga itu, produksi lebih banyak mulai menang.

Temuan seperti ini mengarahkan tenaga. Keputusan cukup dekat dengan batas harga obral, jadi layak memastikan berapa sebenarnya lilin sisa musim bisa dijual. Harga jual harus berubah sangat jauh untuk membalik keputusan, jadi tidak perlu diperdebatkan panjang.

Ingat keterbatasannya: mengubah satu angka sambil menahan yang lain mengabaikan hubungan di antara asumsi. Kalau harga jual naik, permintaan biasanya turun. Hubungan harga dan permintaan dibahas di C04.

## 9.8 Simulasi Monte Carlo Sederhana

Payoff table memakai tiga nilai permintaan. Kenyataannya permintaan bisa bernilai apa saja, dan biaya bahan juga tidak pasti. **Monte Carlo simulation** menangani ini dengan cara sederhana: komputer mengambil nilai acak untuk tiap ketidakpastian, menghitung hasilnya, lalu mengulanginya ribuan kali. Keluarannya bukan satu angka, melainkan sebaran hasil.

### Model kasus

Pelita Jaya menimbang kapasitas cetak bulanan untuk lilin polos (semua angka ilustrasi terpisah):

- Harga jual Rp 3.000 per batang.
- Permintaan bulanan kira-kira normal, rata-rata 2.000 batang, SD 300.
- Biaya variabel per batang tidak pasti karena harga bahan, dianggap seragam antara Rp 1.700 dan Rp 2.100 (rata-rata 1.900).
- Tiga pilihan kapasitas dengan biaya tetap per bulan: 2.000 batang (Rp 1.500.000), 2.300 batang (Rp 1.800.000), 2.600 batang (Rp 2.300.000).

```
Laba = (3.000 - biaya variabel) x min(permintaan, kapasitas) - biaya tetap
```

### Membangunnya di Excel

Satu baris adalah satu kemungkinan bulan:

```
B2  permintaan      =MAX(0; NORM.INV(RAND(); 2000; 300))
C2  biaya variabel  =1700 + RAND()*(2100-1700)
D2  terjual         =MIN(B2; 2000)
E2  laba            =(3000 - C2)*D2 - 1500000
```

Salin sampai 5.000 atau 10.000 baris. Ringkas dengan:

```
Rata-rata laba   =AVERAGE(E:E)
Persentil 5      =PERCENTILE.INC(E:E; 0,05)
Median           =MEDIAN(E:E)
Persentil 95     =PERCENTILE.INC(E:E; 0,95)
Peluang rugi     =COUNTIF(E:E; "<0") / COUNT(E:E)
```

Pemisah argumen (titik koma atau koma) mengikuti pengaturan regional komputermu. RAND berubah setiap kali lembar dihitung ulang, jadi angkamu akan sedikit berbeda dari tabel di bawah dan berubah saat kamu menekan F9. Untuk membekukan hasil, salin kolom lalu tempel sebagai nilai.

### Membaca hasil

Hasil 10.000 percobaan (dibulatkan):

| Kapasitas | Rata-rata laba | Persentil 5 | Median | Persentil 95 | Peluang rugi |
|---|---|---|---|---|---|
| 2.000 | Rp 564.000 | Rp 72.000 | Rp 561.000 | Rp 1.016.000 | 3% |
| 2.300 | Rp 367.000 | minus Rp 228.000 | Rp 362.000 | Rp 980.000 | 16% |
| 2.600 | minus Rp 110.000 | minus Rp 728.000 | minus Rp 127.000 | Rp 568.000 | 62% |

Kapasitas 2.000 unggul di rata-rata dan di risiko. Menambah kapasitas menambah biaya tetap yang pasti, sedangkan manfaatnya hanya muncul di bulan yang permintaannya melampaui 2.000.

### Flaw of averages

Coba hitung dengan angka rata-rata saja, tanpa simulasi: permintaan 2.000, biaya 1.900, kapasitas 2.000. Laba = 1.100 x 2.000 - 1.500.000 = Rp 700.000. Simulasi memberi rata-rata sekitar Rp 564.000, lebih rendah sekitar seperlima.

Penyebabnya fungsi MIN. Bulan yang permintaannya di bawah 2.000 mengurangi penjualan, tetapi bulan di atas 2.000 tidak bisa menambah karena terbentur kapasitas. Kerugiannya tidak diimbangi. Menghitung dengan rata-rata input tidak selalu memberi rata-rata output. Kekeliruan ini sering disebut **flaw of averages**, dan mudah muncul kalau ada batas kapasitas, stok, atau denda.

### Batas-batas simulasi

Simulasi hanya sebaik asumsinya. Sepuluh ribu baris dari asumsi yang salah menghasilkan jawaban salah yang terlihat meyakinkan. Periksa tiga hal:

1. **Bentuk distribusi.** Apakah permintaan memang kira-kira normal? Kalau ada pesanan borongan yang sesekali sangat besar, tidak.
2. **Ketergantungan antar-input.** Kita menganggap permintaan dan biaya bebas. Kalau harga bahan naik tepat di musim ramai, keduanya berkorelasi dan risikonya lain.
3. **Kejadian di luar model.** Cetakan rusak atau Pak Hasan sakit tidak ada di kolom mana pun. Catat sebagai risiko terpisah.

Dengan 10.000 percobaan, galat simulasi pada rata-rata kecil. Ketidakpastian yang besar ada pada angka 2.000, 300, dan rentang biaya itu sendiri. Cobalah mengubahnya dan lihat apakah urutan pilihan tetap sama.

### Membandingkan pilihan dengan adil

Saat membandingkan tiga kapasitas, pakai **bilangan acak yang sama** untuk ketiganya: satu kolom permintaan dan satu kolom biaya, lalu tiga kolom laba. Dengan begitu perbedaan antar-pilihan berasal dari pilihannya, bukan dari keberuntungan undian. Cara ini disebut **common random numbers**.

Tambahkan kolom selisih laba antara dua pilihan, lalu hitung seberapa sering pilihan pertama lebih baik. Pertanyaan "dalam berapa persen bulan kapasitas 2.300 mengalahkan 2.000?" jauh lebih mudah dipahami keluarga daripada dua rata-rata. Jawabannya kira-kira setara dengan peluang permintaan cukup jauh di atas 2.000 untuk menutup tambahan biaya tetap Rp 300.000, yaitu sekitar 270 batang pada margin rata-rata Rp 1.100. Peluang permintaan melebihi sekitar 2.270 hanya kira-kira 18%.

Untuk gambaran hasilnya, buat histogram laba. Garis di titik nol dan di persentil 5 membantu orang yang tidak terbiasa dengan angka melihat bagian ekor yang merugikan.

## 9.9 Bila Kriterianya Lebih dari Satu

Tidak semua keputusan bisa diringkas dalam rupiah. Memilih supplier melibatkan harga, konsistensi mutu, ketepatan kirim, dan tempo pembayaran. Alat sederhananya **weighted scoring** (penilaian berbobot): tetapkan kriteria, beri bobot yang jumlahnya 100%, nilai tiap alternatif 1 sampai 5, kalikan, jumlahkan.

| Kriteria | Bobot | Supplier X | Supplier Y |
|---|---|---|---|
| Konsistensi mutu | 40% | 5 | 3 |
| Harga | 30% | 3 | 5 |
| Ketepatan kirim | 20% | 4 | 3 |
| Tempo pembayaran | 10% | 2 | 4 |
| Skor berbobot | 100% | 3,9 | 3,7 |

Supplier di tabel ini fiktif dan nilainya ilustrasi. Selisih 0,2 sangat tipis: ubah bobot harga dan mutu sedikit, urutannya berbalik. Perlakukan skor sebagai alat untuk membuat pertimbangan terlihat, bukan hakim. Tetapkan bobot sebelum menilai alternatif, supaya bobot tidak diam-diam disesuaikan dengan pilihan yang sudah disukai.

Syarat mutlak (misalnya bahan harus aman) jangan dijadikan kriteria berbobot. Ia saringan: yang tidak lolos dicoret.

## 9.10 Menilai Peluang dan Mencatat Keputusan

### Dari mana angka peluang

Urutan dari yang paling kuat: data historis usahamu, data dari situasi serupa (**reference class**), lalu penilaian orang yang berpengalaman. Untuk yang terakhir, beberapa kebiasaan membantu:

- Tanyakan dengan frekuensi: "Dari sepuluh musim seperti ini, berapa yang ramai?"
- Minta rentang, bukan titik: angka rendah yang hampir pasti terlampaui, dan angka tinggi yang hampir pasti tidak terlampaui.
- Kumpulkan penilaian terpisah sebelum berdiskusi, supaya orang tidak ikut suara yang paling senior.
- Lakukan **pre-mortem**: bayangkan setahun lagi keputusan ini gagal total, lalu tulis sebabnya. Cara ini memunculkan keadaan yang terlewat.

Orang cenderung membuat rentang terlalu sempit karena **overconfidence**. Obatnya umpan balik: catat taksiran dan bandingkan dengan kenyataan.

Untuk bisnismu, pengalaman ayahmu adalah sumber data yang berharga dan belum tertulis. Meminta taksiran peluang darinya, lalu mencatat hasil musim demi musim, sekaligus memindahkan sebagian ilmunya ke usaha.

### Bias yang sering merusak keputusan

Hitungan yang benar tidak menolong kalau bahannya sudah condong. Beberapa pola yang perlu dikenali, termasuk pada dirimu sendiri:

| Bias | Gejalanya | Penangkal praktis |
|---|---|---|
| Anchoring | Taksiran menempel pada angka pertama yang disebut | Tulis taksiran sendiri sebelum mendengar angka orang lain |
| Availability | Kejadian yang baru atau dramatis terasa lebih mungkin | Buka catatan, hitung frekuensinya |
| Confirmation bias | Hanya mencari data yang mendukung pilihan favorit | Tanyakan data apa yang akan membuatmu berubah pikiran |
| Escalation of commitment | Terus menambah dana pada proyek yang gagal | Tetapkan syarat berhenti sebelum mulai |
| Status quo | Cara lama dianggap bebas risiko | Nilai "tidak berubah" dengan tabel hasil yang sama |

Di usaha keluarga ada lapisan tambahan: mempertanyakan cara lama bisa terasa seperti mempertanyakan orangnya. Analisis keputusan bisa membantu karena yang dibahas adalah asumsi di atas kertas. "Peluang musim ramai berapa?" lebih ringan diterima daripada "Ayah salah". Tetapi alat ini tidak menggantikan rasa hormat dan kesabaran, dan keputusan akhir tetap ada pada pemiliknya. Topik itu didalami di konsentrasi bisnis keluarga.

### Catatan keputusan

**Decision journal** satu halaman, diisi sebelum hasil diketahui:

| Butir | Isi contoh (ilustrasi) |
|---|---|
| Keputusan dan tanggal | Produksi lilin hias musim ini: 1.000 lusin |
| Alternatif yang dipertimbangkan | 600, 1.000, 1.400, pre-order dulu |
| Asumsi dan peluang | Rendah 0,3, sedang 0,5, tinggi 0,2 |
| Perkiraan hasil | EV Rp 9,84 juta, rentang 4,8 sampai 12 juta |
| Yang akan membuat kami mengubah keputusan | Pre-order lewat 700 lusin sebelum tanggal batas |
| Penanggung jawab dan tanggal tinjau | Dina, dua minggu setelah musim selesai |

Saat meninjau, tanyakan: asumsi mana yang meleset, apakah melesetnya masih dalam kewajaran, dan apa yang akan dilakukan berbeda lain kali.

## 9.11 Studi Kasus

### Kasus 1: Pesanan besar dari pembeli baru (fiktif, angka ilustrasi terpisah)

Seorang pembeli baru menawarkan pesanan 3.000 lusin dengan pembayaran 45 hari setelah kirim. Margin kontribusi Rp 8.000 per lusin, total Rp 24 juta. Biaya variabel yang harus dikeluarkan di muka Rp 54 juta. Dina menaksir peluang pembeli membayar penuh 0,9, dan bila gagal bayar, biaya Rp 54 juta itu hilang.

```
EV terima = 0,9 x 24 - 0,1 x 54 = 21,6 - 5,4 = 16,2 juta
```

EV positif. Tetapi kerugian Rp 54 juta lebih besar daripada kas awal usaha sekecil Pelita Jaya (bandingkan dengan neraca awal di C01 bab 1, kas Rp 40 juta). Alternatif ketiga: minta uang muka 40% dari nilai pesanan.

Nilai pesanan = biaya 54 + margin 24 = Rp 78 juta. Uang muka 40% = Rp 31,2 juta. Kerugian saat gagal bayar turun menjadi 54 - 31,2 = Rp 22,8 juta.

```
EV dengan uang muka = 0,9 x 24 - 0,1 x 22,8 = 21,6 - 2,28 = 19,32 juta
```

Risikonya turun dan EV naik, asalkan pembeli bersedia. Penolakan pembeli atas uang muka juga merupakan informasi: ia mungkin menurunkan taksiran 0,9. Break-even untuk tawaran tanpa uang muka: p x 24 = (1 - p) x 54, sehingga p = 54/78 = 0,69. Perlakukan 0,9 sebagai taksiran yang perlu diperiksa lewat referensi pembeli.

### Kasus 2: Sistem cadangan Studio Kanvas (fiktif, angka ilustrasi terpisah)

Sebuah gangguan server besar ditaksir berpeluang 0,05 per tahun dan akan merugikan Rp 200 juta. Sistem cadangan berharga Rp 15 juta per tahun dan memangkas kerugian menjadi Rp 20 juta.

```
Tanpa cadangan: kerugian harapan = 0,05 x 200 = 10 juta
Dengan cadangan: 15 + 0,05 x 20 = 16 juta
```

Menurut EV, cadangan tidak layak. Namun bila kerugian Rp 200 juta bisa mematikan usaha berisi tiga orang, membayar tambahan Rp 6 juta per tahun untuk menghindarinya sama seperti membeli asuransi. Itu pilihan yang waras. Yang perlu dihindari adalah memutuskannya tanpa tahu bahwa kamu sedang membayar premi. Sebelum memutuskan, cari juga alternatif lebih murah, misalnya pencadangan data otomatis tanpa server siaga.

### Kasus 3: Simulasi yang terlalu meyakinkan (fiktif)

Sebuah tim media memaparkan simulasi 100.000 percobaan yang menyimpulkan peluang rugi hanya 2%. Seorang anggota bertanya dari mana angka pertumbuhan pelanggan. Ternyata dari satu minggu peluncuran yang dibantu promosi gratis. Jumlah percobaan yang besar tidak memperbaiki input yang lemah. Tim mengganti satu angka pertumbuhan dengan rentang yang lebar, dan peluang rugi melonjak. Pelajarannya: tampilkan asumsi di halaman pertama, sebelum grafik.

### Kasus 4: Memecah satu keputusan menjadi dua (fiktif, angka ilustrasi terpisah)

Kembali ke lilin hias. Dina bertanya kepada dua toko langganan apakah mereka bersedia memesan lebih awal. Ternyata produksi bisa dibagi: 600 lusin dibuat sekarang, lalu setelah pre-order masuk, diputuskan berapa tambahannya (termasuk tidak sama sekali). Produksi tahap kedua lebih mahal Rp 1.500 per lusin karena harus menyalakan lagi peralatan dan mengejar waktu.

Nilai rencana ini bergantung pada seberapa informatif pre-order. Sebagai batas atas, anggap pre-order mengungkap permintaan dengan tepat dan tambahan boleh sampai 800 lusin. Hasilnya:

| Permintaan | Produksi total | Laba tanpa biaya tahap kedua | Biaya tahap kedua | Hasil |
|---|---|---|---|---|
| 600 | 600 | 7,2 juta | 0 | 7,2 juta |
| 1.000 | 1.000 | 12,0 juta | 400 x 1.500 = 0,6 juta | 11,4 juta |
| 1.400 | 1.400 | 16,8 juta | 800 x 1.500 = 1,2 juta | 15,6 juta |

```
EV = 0,3 x 7,2 + 0,5 x 11,4 + 0,2 x 15,6 = 2,16 + 5,7 + 3,12 = 10,98 juta
```

Dibanding produksi sekali sebanyak 1.000 (Rp 9,84 juta), tambahannya paling banyak Rp 1,14 juta. Angka ini batas atas karena pre-order nyata tidak sempurna. Dina juga harus memeriksa apakah tahap kedua sempat selesai sebelum musim lewat, hal yang tidak ada di tabel. Kalau waktunya tidak cukup, seluruh nilai fleksibilitas hilang. Operasi yang lebih cepat punya nilai uang karena memberi waktu untuk menunggu informasi.

## 9.12 Kesalahan Umum

1. **Hanya dua alternatif.** Tambahkan opsi bertahap, bersyarat, dan menunggu dengan batas waktu.
2. **Menganggap EV sebagai ramalan.** EV adalah rata-rata tertimbang, bukan hasil yang akan terjadi.
3. **Memakai EV untuk risiko yang bisa mematikan usaha.** Tetapkan batas kerugian lebih dulu.
4. **Membeli informasi yang tidak akan mengubah keputusan.** Tulis aturan keputusan sebelum mengumpulkan data.
5. **Membiarkan sunk cost ikut menghitung.** Di tiap titik keputusan, lihat hanya hasil ke depan.
6. **Menghitung dengan rata-rata input padahal ada batas kapasitas.** Simulasikan sebarannya.
7. **Peluang yang jumlahnya bukan 1.** Periksa di setiap chance node.
8. **Terbalik antara P(uji positif | laku) dan P(laku | uji positif).** Ini kekeliruan Bayes yang sama dengan di bab 2.
9. **Menyesuaikan peluang atau bobot sampai jawabannya cocok dengan keinginan.** Tetapkan dulu, lalu lakukan sensitivity analysis secara terbuka.
10. **Menilai keputusan hanya dari hasil.** Baca kembali catatan keputusannya.

## Rangkuman

- Keputusan terdiri dari alternatif, keadaan, peluang, dan hasil. Memisahkannya membuat letak perbedaan pendapat terlihat.
- Maximin, maximax, dan minimax regret mencerminkan sikap berbeda terhadap ketidakpastian.
- Expected value menimbang hasil dengan peluang. Cocok untuk keputusan berulang yang risikonya sanggup ditanggung.
- EVPI adalah batas atas harga informasi. EVSI menghitung nilai informasi tidak sempurna dengan teorema Bayes.
- Pohon keputusan diselesaikan dari kanan ke kiri dan memperlihatkan nilai hak untuk berhenti.
- Sensitivity analysis mencari titik balik keputusan, sering lebih berguna daripada angka peluang yang tepat.
- Monte Carlo memberi sebaran hasil. Ia mengungkap flaw of averages, tetapi tidak memperbaiki asumsi yang salah.
- Catatan keputusan memungkinkan belajar dari keputusan tanpa tertipu hasil.

## Glosarium

| Istilah | Arti singkat |
|---|---|
| Alternative | Pilihan yang dikendalikan pengambil keputusan |
| State of nature | Keadaan di luar kendali yang memengaruhi hasil |
| Payoff | Hasil dari satu kombinasi pilihan dan keadaan |
| Regret | Selisih dengan hasil terbaik pada keadaan yang sama |
| Expected value | Rata-rata hasil tertimbang peluang |
| EVPI | Nilai informasi sempurna |
| EVSI | Nilai informasi sampel atau informasi tidak sempurna |
| Decision tree | Diagram keputusan dan ketidakpastian berurutan |
| Rollback | Menyelesaikan pohon dari ujung ke awal |
| Risk averse | Lebih suka hasil pasti daripada gamble bernilai harapan lebih tinggi |
| Certainty equivalent | Jumlah pasti yang dinilai setara dengan sebuah gamble |
| Sensitivity analysis | Menguji pengaruh perubahan asumsi pada keputusan |
| Monte Carlo | Simulasi dengan pengambilan nilai acak berulang |
| Sunk cost | Biaya yang sudah terjadi dan tidak bisa ditarik kembali |
| Outcome bias | Menilai mutu keputusan hanya dari hasilnya |

## Soal Latihan

### Bagian A: Konsep

1. Jelaskan beda keputusan yang baik dan hasil yang baik, dengan contoh dari usahamu atau contoh fiktif.
2. Mengapa EVPI berguna walaupun informasi sempurna tidak pernah ada?
3. Dalam kondisi apa maximin lebih masuk akal daripada expected value?
4. Apa yang dimaksud flaw of averages, dan kapan ia muncul?
5. Mengapa sunk cost tidak boleh masuk ke keputusan berikutnya?

### Bagian B: Hitungan

Semua angka ilustrasi terpisah.

1. Penjual kue memilih menyiapkan 50, 80, atau 110 kotak. Harga jual Rp 40.000, biaya Rp 25.000, sisa tidak bernilai. Permintaan 50 (0,2), 80 (0,5), atau 110 (0,3). Susun payoff table, hitung EV tiap pilihan, dan tentukan pilihan terbaik.
2. Dari soal 1, hitung EVPI.
3. Dari soal 1, tentukan pilihan menurut maximin, maximax, dan minimax regret.
4. Sebuah proyek berpeluang 0,3 berhasil (untung Rp 100 juta) dan 0,7 gagal (rugi Rp 30 juta). Uji coba seharga Rp 5 juta memberi sinyal positif dengan peluang 0,9 bila akan berhasil dan 0,2 bila akan gagal. Apakah uji layak dibeli?
5. Untuk soal 4 tanpa uji, hitung peluang berhasil yang membuat EV sama dengan nol.

### Bagian C: Kasus

**C1. "Cetakan otomatis."** Sebuah usaha lilin fiktif menimbang cetakan otomatis. Kalau pesanan naik (peluang ditaksir 0,5), tambahan laba bersih tiga tahun Rp 90 juta. Kalau tidak, rugi Rp 50 juta. Pemilik punya cadangan kas yang bebas dipakai Rp 35 juta. Hitung EV, lalu jelaskan mengapa EV tidak cukup, dan usulkan minimal dua alternatif lain.

**C2. "Riset dulu."** Rekanmu ingin menghabiskan dua bulan dan Rp 20 juta untuk riset sebelum menambah fitur yang biaya pembuatannya Rp 25 juta dan bisa dibatalkan kapan saja. Susun argumen memakai gagasan nilai informasi. Informasi apa yang kamu perlukan untuk menghitungnya?

## Tugas Lapangan: Satu Keputusan Nyata di Atas Kertas

Alokasikan satu sampai dua minggu.

### Langkah 1: Pilih keputusan yang sedang terbuka

Contoh: jumlah produksi musim berikutnya, menerima pesanan bersyarat, atau melanjutkan sebuah fitur. Pilih yang hasilnya bisa diketahui dalam beberapa bulan.

### Langkah 2: Susun bersama orang yang tahu prosesnya

Tulis minimal tiga alternatif. Daftar ketidakpastian terpenting. Wawancarai ayahmu atau rekanmu secara terpisah untuk taksiran rentang dan peluang, lalu bandingkan dengan taksiranmu.

### Langkah 3: Hitung

Buat payoff table atau pohon. Hitung EV, EVPI, dan satu titik balik (break-even). Kalau ada batas kapasitas, buat simulasi 5.000 baris.

### Langkah 4: Putuskan dan catat

Isi catatan keputusan seperti di bagian 9.10, termasuk tanggal tinjau.

### Langkah 5: Diskusikan

Kirim ringkasan satu halaman kepada Claude sebagai dosen. Samarkan nama pelanggan dan angka yang sensitif.

## Bacaan Lanjutan

- David R. Anderson dkk., *Statistics for Business and Economics*. Bab tentang analisis keputusan.
- John S. Hammond, Ralph L. Keeney, dan Howard Raiffa, *Smart Choices*. Kerangka keputusan tanpa banyak matematika.
- Sam L. Savage, *The Flaw of Averages*. Tentang bahaya menghitung dengan angka tunggal.
- Annie Duke, *Thinking in Bets*. Tentang memisahkan mutu keputusan dari keberuntungan.

Di bab 10 kamu akan memeriksa satu hal yang diam-diam dipakai di sini: ketika data menunjukkan dua hal bergerak bersama, apakah tindakanmu pada yang satu benar-benar akan mengubah yang lain.
