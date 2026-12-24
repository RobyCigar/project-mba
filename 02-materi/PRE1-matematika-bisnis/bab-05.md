# Bab 5. Turunan Intuitif dan Optimasi

> PRE1 Matematika Bisnis. Bab penutup. Modal yang dibutuhkan: fungsi linear dan titik impas dari Bab 2, serta keberanian menghadapi satu simbol baru. Kamu tidak perlu pernah belajar kalkulus sebelumnya. Siapkan kalkulator dan spreadsheet.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan arti **marginal** dengan bahasa sehari-hari dan menghitungnya dari tabel.
2. Membedakan biaya rata-rata dengan biaya marginal, dan tahu mana yang dipakai untuk keputusan apa.
3. Memahami turunan sebagai kemiringan sesaat, dan menurunkan fungsi bisnis sederhana.
4. Mencari jumlah produksi dan harga yang memaksimalkan laba.
5. Mencari jumlah yang meminimalkan biaya per unit atau total biaya.
6. Mengenali kapan jawaban terbaik justru ada di batas kapasitas, bukan di titik turunan nol.
7. Menguji seberapa peka keputusanmu terhadap asumsi yang meleset.

Ukuran keberhasilannya sederhana. Kalau ada yang bilang, "Tambah saja produksinya, kan masih untung," kamu bisa bertanya, "Untung dari tambahannya atau dari rata-ratanya?" lalu menghitung keduanya.

## Cara Belajar Bab Ini

Alokasikan sekitar satu sampai dua minggu. Bacalah dengan spreadsheet terbuka, dan buat ulang setiap tabel sendiri. Turunan paling mudah dipahami kalau kamu melihat angkanya berubah, bukan kalau kamu menghafal rumus. Bagian 5.1 dan 5.2 memakai aritmetika biasa. Bagian 5.3 dan 5.4 memperkenalkan turunan. Bagian 5.5 sampai 5.10 memakai turunan untuk mengambil keputusan.

Semua angka tentang Pabrik Lilin Pelita Jaya di bab ini adalah **ilustrasi terpisah**, tidak terhubung dengan laporan keuangan Januari 2027 di C01. Pelita Jaya dan Studio Kanvas adalah usaha fiktif. Angka-angka itu bukan data usahamu dan bukan harga pasar.

## 5.1 Dari Rata-rata ke Marginal

Bayangkan Pak Hasan sedang membuat 600 lusin lilin sebulan. Total biayanya Rp 38.000.000, jadi biaya rata-ratanya sekitar Rp 63.333 per lusin. Seorang pembeli datang menawar 200 lusin tambahan seharga Rp 80.000 per lusin. Pak Hasan langsung senang: harga tawaran jauh di atas biaya rata-rata.

Apakah pesanan itu menguntungkan? Belum tentu. Yang perlu ditanyakan bukan "berapa biaya rata-rata sekarang", tetapi "berapa biaya **tambahan** kalau saya membuat 200 lusin lagi". Mungkin tambahan itu butuh lembur, cetakan dipakai terus, lebih banyak lilin cacat, dan bahan dibeli mendadak dengan harga lebih tinggi. Kalau begitu, biaya tambahannya bisa jauh di atas rata-rata.

Inilah inti cara berpikir **marginal**: melihat apa yang berubah karena satu langkah tambahan.

- **Biaya marginal** (marginal cost, MC): tambahan biaya total karena memproduksi satu unit lagi.
- **Pendapatan marginal** (marginal revenue, MR): tambahan pendapatan total karena menjual satu unit lagi.
- **Laba marginal** (marginal profit): pendapatan marginal dikurangi biaya marginal.

Dalam praktik, "satu unit" sering terlalu kecil untuk diukur. Kamu menghitung tambahan per kelompok, lalu membaginya:

```
Biaya marginal = perubahan total biaya / perubahan jumlah
MC = ΔC / ΔQ
```

Lambang Δ (delta) berarti "perubahan". Q berarti jumlah (quantity) dan C berarti total biaya (cost).

### Tabel marginal Pelita Jaya

Misalkan Dina mengumpulkan data biaya total lilin meja pada beberapa tingkat produksi per bulan (ilustrasi terpisah):

| Jumlah (lusin) | Total biaya (Rp) | Biaya rata-rata per lusin (Rp) | Biaya marginal per lusin (Rp) |
|---|---|---|---|
| 100 | 10.500.000 | 105.000 | - |
| 200 | 14.000.000 | 70.000 | 35.000 |
| 300 | 18.500.000 | 61.667 | 45.000 |
| 400 | 24.000.000 | 60.000 | 55.000 |
| 500 | 30.500.000 | 61.000 | 65.000 |
| 600 | 38.000.000 | 63.333 | 75.000 |

Cara membaca baris 300: biaya total naik dari Rp 14.000.000 ke Rp 18.500.000, yaitu Rp 4.500.000 untuk tambahan 100 lusin. Jadi biaya marginalnya Rp 45.000 per lusin.

Perhatikan tiga hal.

1. Biaya rata-rata **turun dulu, lalu naik**. Awalnya turun karena biaya tetap dibagi ke lebih banyak lusin. Kemudian naik karena tambahan produksi makin mahal.
2. Biaya marginal terus naik. Ini pola yang lazim ketika kapasitas mulai sesak.
3. Selama biaya marginal **di bawah** rata-rata, rata-rata turun. Saat biaya marginal **di atas** rata-rata, rata-rata naik.

Poin ketiga sama seperti nilai ujian. Kalau rata-ratamu 70 dan ujian berikutnya 60, rata-rata turun. Kalau ujian berikutnya 90, rata-rata naik. Angka marginal menarik angka rata-rata.

### Jawaban untuk tawaran 200 lusin

Dari data yang sama, membuat 800 lusin berbiaya Rp 56.000.000 (kamu akan lihat rumusnya di 5.8). Tambahan biaya untuk 200 lusin adalah Rp 56.000.000 dikurangi Rp 38.000.000, yaitu Rp 18.000.000. Pendapatan tambahannya 200 kali Rp 80.000, yaitu Rp 16.000.000. Pesanan itu **mengurangi laba Rp 2.000.000**, walaupun harganya di atas biaya rata-rata.

> Biaya rata-rata menjelaskan apa yang sudah terjadi. Biaya marginal menjawab apakah langkah berikutnya layak diambil.

Keputusan pesanan khusus juga melibatkan hal di luar angka, misalnya hubungan dengan pelanggan lama, peluang pesanan ulang, dan risiko telat kirim. Analisis biaya relevan yang lebih lengkap akan kamu temui di C02.

## 5.2 Ketika Garis Lurus Tidak Cukup

Di Bab 2 kamu memakai fungsi linear: harga jual tetap, biaya variabel per unit tetap, biaya tetap tetap. Hasilnya garis lurus, dan kesimpulannya: setelah melewati titik impas, makin banyak menjual makin untung, tanpa batas.

Di dunia nyata ada dua hal yang membengkokkan garis itu.

- **Harga harus turun supaya jumlah terjual naik.** Kalau kamu ingin menjual jauh lebih banyak, biasanya kamu perlu menurunkan harga, memberi diskon, atau menambah biaya promosi.
- **Biaya per unit tambahan naik setelah titik tertentu.** Lembur, mesin atau cetakan penuh, antrean, dan cacat karena terburu-buru.

### Fungsi permintaan sederhana

**Fungsi permintaan** (demand function) menghubungkan harga dengan jumlah yang bisa dijual. Bentuk paling sederhana adalah linear:

```
P = a - b x Q
```

P adalah harga per unit, a adalah harga saat jumlah terjual mendekati nol, dan b menunjukkan seberapa cepat harga harus turun untuk menjual satu unit tambahan.

Misalkan untuk lilin aromaterapi (ilustrasi terpisah):

```
P = 120.000 - 100 x Q
```

P dalam rupiah per lusin, Q dalam lusin per bulan. Untuk menjual 200 lusin, harga bisa Rp 100.000. Untuk menjual 600 lusin, harganya harus Rp 60.000.

Pendapatan total adalah harga kali jumlah:

```
R = P x Q = (120.000 - 100Q) x Q = 120.000Q - 100Q²
```

Ada Q kuadrat. Grafiknya bukan garis lurus lagi, melainkan lengkungan seperti bukit, yang disebut **parabola**. Biaya lilin aromaterapi ini kita anggap masih linear: biaya tetap Rp 12.000.000 dan biaya variabel Rp 40.000 per lusin.

```
C = 12.000.000 + 40.000Q
Laba (π) = R - C = -100Q² + 80.000Q - 12.000.000
```

Huruf π (pi) lazim dipakai untuk laba dalam ekonomi. Di sini π tidak ada hubungannya dengan 3,14.

| Q (lusin) | Harga (Rp) | Pendapatan (Rp) | Biaya (Rp) | Laba (Rp) |
|---|---|---|---|---|
| 200 | 100.000 | 20.000.000 | 20.000.000 | 0 |
| 300 | 90.000 | 27.000.000 | 24.000.000 | 3.000.000 |
| 400 | 80.000 | 32.000.000 | 28.000.000 | 4.000.000 |
| 500 | 70.000 | 35.000.000 | 32.000.000 | 3.000.000 |
| 600 | 60.000 | 36.000.000 | 36.000.000 | 0 |

Ada **dua** titik impas, 200 dan 600 lusin. Di antara keduanya usaha untung, di luarnya rugi. Puncak laba ada di tengah, 400 lusin.

Perhatikan juga kolom pendapatan. Pendapatan terus naik sampai 600 lusin, tetapi di titik itu labanya nol. Mengejar omzet tertinggi dan mengejar laba tertinggi adalah dua tujuan yang berbeda. Banyak usaha keliru merayakan yang pertama.

Kamu bisa mencari puncak dengan mencoba-coba di tabel. Itu sah, tetapi lambat, dan kalau puncaknya di 437 lusin, tabel berjarak 100 akan melewatkannya. Turunan memberi cara langsung.

## 5.3 Turunan sebagai Kemiringan Sesaat

### Kemiringan garis

Untuk garis lurus, **kemiringan** (slope) adalah perubahan nilai dibagi perubahan masukan. Pada C = 12.000.000 + 40.000Q, setiap tambahan satu lusin menambah biaya Rp 40.000, di mana pun posisimu. Kemiringannya selalu 40.000, dan itulah biaya marginalnya.

Untuk kurva lengkung, kemiringan berubah di tiap titik. Saat mendaki bukit, awalnya curam, makin dekat puncak makin landai, di puncak rata, lalu menurun.

### Memperkecil langkah

Bagaimana mengukur kemiringan tepat di satu titik? Ambil fungsi paling sederhana, f(x) = x², dan cari kemiringan di x = 3. Ambil dua titik yang berdekatan, lalu perkecil jaraknya.

| Jarak h | f(3 + h) | f(3 + h) - f(3) | Dibagi h |
|---|---|---|---|
| 1 | 16 | 7 | 7 |
| 0,1 | 9,61 | 0,61 | 6,1 |
| 0,01 | 9,0601 | 0,0601 | 6,01 |
| 0,001 | 9,006001 | 0,006001 | 6,001 |

Makin kecil langkahnya, makin dekat hasilnya ke 6. Angka 6 itu disebut **turunan** (derivative) f di x = 3. Turunan adalah kemiringan sesaat: seberapa cepat hasil berubah ketika masukan berubah sangat sedikit.

Kamu bisa membayangkannya seperti speedometer. Kecepatan rata-rata perjalananmu adalah jarak dibagi total waktu. Speedometer menunjukkan kecepatan saat ini, yaitu turunan jarak terhadap waktu.

### Penulisan

Turunan fungsi f(x) ditulis f'(x), dibaca "f aksen x", atau dy/dx, dibaca "perubahan y terhadap x". Untuk biaya, C'(Q) atau dC/dQ, artinya biaya marginal. Huruf d di sini adalah versi "sangat kecil" dari Δ.

## 5.4 Aturan Turunan yang Kamu Butuhkan

Kamu tidak perlu mengulang tabel langkah kecil setiap kali. Ada aturan singkat. Untuk kebutuhan bisnis di matkul ini, lima aturan sudah cukup.

| Fungsi | Turunan | Contoh |
|---|---|---|
| Konstanta: k | 0 | 12.000.000 menjadi 0 |
| Linear: m x Q | m | 40.000Q menjadi 40.000 |
| Pangkat: Qⁿ | n x Qⁿ⁻¹ | Q² menjadi 2Q, Q³ menjadi 3Q² |
| Pecahan: k / Q | -k / Q² | 8.000.000/Q menjadi -8.000.000/Q² |
| Akar: k x √Q | k / (2√Q) | 12√Q menjadi 6/√Q |

Dua aturan tambahan:

- Konstanta pengali ikut terbawa. Turunan 100Q² adalah 100 kali 2Q, yaitu 200Q.
- Turunan penjumlahan dikerjakan suku per suku.

Aturan pecahan dan akar sebenarnya kasus khusus aturan pangkat, karena 1/Q sama dengan Q pangkat minus 1 dan akar Q sama dengan Q pangkat setengah.

### Latihan cepat

Fungsi biaya Pelita Jaya pada tabel 5.1 ternyata bisa ditulis:

```
C(Q) = 8.000.000 + 20.000Q + 50Q²
```

Turunannya suku per suku:

```
C'(Q) = 0 + 20.000 + 100Q
MC(Q) = 20.000 + 100Q
```

Periksa di Q = 350: MC = Rp 55.000. Di tabel, biaya marginal dari 300 ke 400 lusin adalah Rp 55.000. Cocok, karena 350 adalah titik tengah selang itu. Untuk fungsi kuadrat, hasil tabel sama persis dengan turunan di titik tengah. Untuk fungsi lain, keduanya berdekatan tetapi tidak selalu sama.

### Mengapa biaya tetap hilang

Turunan konstanta adalah nol. Ini bukan trik matematika. Biaya tetap tidak berubah ketika jumlah berubah, jadi ia tidak mempengaruhi keputusan "tambah satu lagi atau tidak". Sewa tetap dibayar, mau membuat 400 atau 401 lusin. Biaya tetap tetap penting untuk keputusan lain: apakah usaha ini layak dijalankan sama sekali, apakah sewa tempat lebih besar, apakah membeli alat baru.

## 5.5 Pendapatan Marginal dan Aturan MR = MC

Turunkan pendapatan lilin aromaterapi:

```
R(Q) = 120.000Q - 100Q²
MR(Q) = 120.000 - 200Q
```

Pendapatan marginal turun dua kali lebih cepat daripada harga. Di Q = 300, harga Rp 90.000, tetapi pendapatan marginal hanya Rp 60.000. Mengapa? Untuk menjual satu lusin tambahan, harga harus diturunkan sedikit, dan penurunan itu berlaku juga untuk 300 lusin yang tadinya bisa dijual lebih mahal. Kamu mendapat satu penjualan, tetapi "membayar" dengan potongan pada semua penjualan lain.

Inilah alasan diskon sering lebih mahal daripada kelihatannya.

Sekarang logikanya:

- Kalau MR lebih besar dari MC, satu unit tambahan menambah laba. Tambah produksi.
- Kalau MR lebih kecil dari MC, unit tambahan mengurangi laba. Kurangi.
- Laba berada di puncak ketika **MR = MC**.

Ini sama dengan mengatakan turunan laba nol, karena π'(Q) = MR - MC.

```
MR = MC
120.000 - 200Q = 40.000
200Q = 80.000
Q* = 400 lusin
```

Tanda bintang pada Q* berarti "nilai optimal". Harganya:

```
P* = 120.000 - 100 x 400 = Rp 80.000
Laba = 400 x 80.000 - 12.000.000 - 400 x 40.000 = Rp 4.000.000
```

Sama dengan puncak di tabel, didapat dalam tiga baris.

## 5.6 Memastikan Itu Puncak, Bukan Lembah

Turunan nol berarti kurva sedang datar. Datar bisa di puncak bukit, bisa juga di dasar lembah. Ada dua cara memeriksa.

**Cara pertama: turunan kedua** (second derivative), yaitu turunan dari turunan. Ia mengukur apakah kemiringan sedang naik atau turun.

- Turunan kedua negatif: kemiringan makin turun, bentuknya bukit, titik itu **maksimum**.
- Turunan kedua positif: kemiringan makin naik, bentuknya mangkuk, titik itu **minimum**.

Untuk laba aromaterapi:

```
π(Q)  = -100Q² + 80.000Q - 12.000.000
π'(Q) = -200Q + 80.000
π''(Q) = -200
```

Negatif, jadi 400 lusin adalah maksimum.

**Cara kedua: cek tetangga.** Hitung nilai di sedikit kiri dan sedikit kanan. Laba di 390 lusin adalah Rp 3.990.000, di 410 lusin juga Rp 3.990.000, dan di 400 lusin Rp 4.000.000. Jadi puncak.

Cara kedua lebih lambat tetapi memberi informasi tambahan yang berharga: puncaknya **landai**. Meleset 10 lusin hanya mengurangi laba Rp 10.000. Meleset 100 lusin mengurangi Rp 1.000.000. Di sekitar titik optimum, kesalahan kecil murah, kesalahan besar mahal. Jadi kamu tidak perlu memperdebatkan 400 versus 405, tetapi perlu peduli soal 400 versus 600.

### Ringkasan prosedur optimasi

1. Tentukan yang ingin dimaksimalkan atau diminimalkan, dan variabel yang bisa kamu atur.
2. Tulis fungsinya, lengkap dengan satuan.
3. Turunkan.
4. Samakan turunan dengan nol, lalu selesaikan.
5. Periksa apakah maksimum atau minimum.
6. Periksa batas: kapasitas, jumlah minimal, harga yang tidak masuk akal.
7. Terjemahkan kembali ke bahasa keputusan, lalu uji asumsinya.

### Contoh terpandu: dari cerita ke keputusan

Ikuti tujuh langkah di atas pada satu soal baru (ilustrasi terpisah). Pelita Jaya menerima pesanan lilin gelas secara rutin. Pada harga Rp 150.000 per lusin terjual 100 lusin sebulan, dan pada Rp 130.000 terjual 200 lusin. Biaya variabel Rp 70.000 per lusin, biaya tetap Rp 2.000.000, kapasitas 350 lusin.

**Langkah 1 dan 2: tujuan dan fungsi.** Yang dimaksimalkan laba bulanan, yang diatur jumlah. Harga turun Rp 20.000 untuk tambahan 100 lusin, jadi b = 200. Dari titik pertama, a = 150.000 + 200 x 100 = 170.000.

```
P = 170.000 - 200Q
π = (170.000 - 200Q) x Q - 2.000.000 - 70.000Q
  = -200Q² + 100.000Q - 2.000.000
```

**Langkah 3 dan 4: turunkan dan samakan dengan nol.**

```
π' = -400Q + 100.000 = 0
Q* = 250 lusin
```

**Langkah 5: periksa bentuknya.** π'' = -400, negatif, jadi maksimum.

**Langkah 6: periksa batas.** 250 di bawah kapasitas 350. Harganya 170.000 - 200 x 250 = Rp 120.000, masih di atas biaya variabel, jadi masuk akal.

**Langkah 7: terjemahkan.** Laba = 250 x 120.000 - 2.000.000 - 250 x 70.000 = Rp 10.500.000. Sebagai pembanding, pada harga Rp 150.000 labanya Rp 6.000.000 dan pada Rp 130.000 labanya Rp 10.000.000. Perhatikan bahwa 250 lusin berada di luar rentang data (100 sampai 200). Rekomendasi yang jujur: coba harga sekitar Rp 125.000 dulu, lihat apakah pesanan mendekati 225 lusin, baru putuskan langkah berikutnya.

## 5.7 Memilih Harga

Di lapangan, yang biasanya kamu putuskan adalah harga, bukan jumlah. Balik fungsi permintaannya:

```
P = 120.000 - 100Q   sama dengan   Q = 1.200 - P/100
```

Laba sebagai fungsi harga:

```
π(P) = (P - 40.000) x (1.200 - P/100) - 12.000.000
```

Kalikan dulu:

```
π(P) = -P²/100 + 1.600P - 60.000.000
π'(P) = -P/50 + 1.600 = 0
P* = Rp 80.000
```

Hasilnya sama, Rp 80.000. Untuk permintaan linear dan biaya variabel konstan, ada jalan pintas yang enak diingat:

```
P* = (a + MC) / 2
```

a adalah harga tertinggi pada fungsi permintaan. Di sini (120.000 + 40.000) / 2 = 80.000. Rumus ini hanya berlaku untuk bentuk tersebut, jangan dipakai sembarangan.

### Kalau biaya berubah

Misalkan harga parafin naik sehingga biaya variabel naik Rp 10.000 menjadi Rp 50.000 per lusin. Harga optimal menjadi (120.000 + 50.000) / 2 = Rp 85.000. Harga hanya naik **setengah** dari kenaikan biaya. Jumlah terjual turun ke 350 lusin, dan laba turun dari Rp 4.000.000 menjadi Rp 250.000.

Naluri banyak pengusaha adalah meneruskan seluruh kenaikan biaya ke harga, yaitu menjual Rp 90.000. Pada harga itu, terjual 300 lusin dan labanya nol. Dalam model ini, menahan sebagian kenaikan lebih baik. Berapa porsi yang pantas diteruskan di pasar nyata bergantung pada bentuk permintaanmu, yang akan kamu pelajari lewat konsep elastisitas di C04.

### Kalau biaya tetap berubah

Sewa naik sehingga biaya tetap menjadi Rp 15.000.000. Harga optimal **tetap** Rp 80.000, karena biaya tetap hilang saat diturunkan. Labanya turun menjadi Rp 1.000.000. Menaikkan harga untuk "menutup sewa" justru menurunkan laba lebih jauh, selama asumsi permintaan tidak berubah. Kalau biaya tetap naik terus sampai laba di harga terbaik pun negatif, keputusannya bukan lagi soal harga, melainkan apakah produk itu dipertahankan.

### Menjawab janji dari Bab 2

Di bagian 2.9 ada fungsi permintaan Q = 3.100 - 50p, dengan p dalam ribuan rupiah, biaya variabel 20, dan biaya tetap 6.000 (ribu rupiah). Dari tabel, puncak laba tampak "di sekitar Rp 41.000". Sekarang kamu bisa memastikannya.

```
π(p)  = (p - 20) x (3.100 - 50p) - 6.000
      = -50p² + 4.100p - 68.000
π'(p) = -100p + 4.100 = 0
p*    = 41
π''(p) = -100  (negatif, jadi maksimum)
```

Harga Rp 41.000, jumlah 1.050 lusin, laba Rp 16.050.000. Sama persis dengan baris terbaik di tabel. Bedanya, sekarang kamu tidak bergantung pada keberuntungan bahwa harga 41 ikut ditulis di tabel.

### Kalau ada potongan perantara

Misalkan lilin yang sama dijual lewat perantara yang mengambil bagian t dari harga. Kamu hanya menerima (1 - t) x p per lusin.

```
π(p)  = ((1 - t)p - 20) x (3.100 - 50p) - 6.000
π'(p) = (1 - t)(3.100 - 100p) + 1.000 = 0
p*    = 31 + 10 / (1 - t)
```

Dengan potongan ilustrasi 10%, p* sekitar 42,11, yaitu Rp 42.100. Tanpa potongan, t = 0 dan rumusnya kembali memberi 41. Harga optimal di saluran berpotongan hanya naik sekitar Rp 1.100, jauh lebih kecil daripada Rp 3.600 yang dibutuhkan di Bab 2 supaya kontribusi per lusin tetap utuh. Kedua pertanyaan itu memang berbeda. Yang satu mempertahankan margin per lusin, yang lain memaksimalkan laba total ketika pembeli peka terhadap harga. Perhitungan ini juga mengandaikan permintaan di saluran perantara sama dengan permintaan langsung, sesuatu yang harus diperiksa.

## 5.8 Meminimalkan Biaya per Unit

Kembali ke lilin meja dengan C(Q) = 8.000.000 + 20.000Q + 50Q². Pada jumlah berapa biaya rata-rata paling rendah?

```
AC(Q) = C(Q) / Q = 8.000.000/Q + 20.000 + 50Q
AC'(Q) = -8.000.000/Q² + 50 = 0
Q² = 160.000
Q = 400 lusin
AC(400) = 20.000 + 20.000 + 20.000 = Rp 60.000
```

Turunan keduanya 16.000.000/Q³, positif, jadi ini minimum.

Perhatikan biaya marginal di titik itu: MC(400) = 20.000 + 100 x 400 = Rp 60.000. **Biaya marginal sama dengan biaya rata-rata tepat di titik rata-rata terendah.** Ini selalu terjadi pada kurva biaya rata-rata yang mulus berbentuk mangkuk, dan sesuai analogi nilai ujian di 5.1.

### Jumlah paling efisien bukan jumlah paling untung

Misalkan lilin meja dijual Rp 90.000 per lusin, dan pada kisaran ini harga tidak berubah. Maka MR = 90.000.

```
MR = MC
90.000 = 20.000 + 100Q
Q* = 700 lusin
```

| Q (lusin) | Biaya rata-rata (Rp) | Laba (Rp) |
|---|---|---|
| 400 | 60.000 | 12.000.000 |
| 600 | 63.333 | 16.000.000 |
| 700 | 66.429 | 16.500.000 |
| 800 | 70.000 | 16.000.000 |

Pada 400 lusin, biaya per lusin paling rendah dan margin per lusin paling tebal. Tetapi laba total tertinggi ada di 700 lusin, karena lusin ke-401 sampai ke-700 masing-masing masih menghasilkan lebih banyak daripada biayanya, walaupun tipis.

Tiga sasaran yang sering tertukar:

| Sasaran | Titik (lusin) | Cocok dipakai saat |
|---|---|---|
| Biaya rata-rata minimum | 400 | Menilai efisiensi proses |
| Laba maksimum | 700 | Memutuskan jumlah produksi |
| Pendapatan maksimum | tidak ada batas pada harga tetap | Jarang tepat sebagai tujuan tunggal |

## 5.9 Minimum Biaya Lain: Berapa Sekali Pesan Bahan

Contoh klasik optimasi: seberapa banyak parafin dipesan setiap kali. Ada dua biaya yang tarik-menarik.

- Sering pesan dalam jumlah kecil: ongkos pesan (kirim, waktu, administrasi) menumpuk.
- Jarang pesan dalam jumlah besar: stok menumpuk, uang tertahan, butuh tempat, risiko rusak.

Angka ilustrasi terpisah: kebutuhan setahun D = 4.800 kg, ongkos sekali pesan S = Rp 150.000, biaya simpan H = Rp 4.000 per kg per tahun. Jika sekali pesan Q kg dan pemakaian merata, stok rata-rata adalah Q/2.

```
Total biaya (TC) = (D/Q) x S + (Q/2) x H
TC = 720.000.000/Q + 2.000Q
TC' = -720.000.000/Q² + 2.000 = 0
Q² = 360.000
Q* = 600 kg
```

Artinya 8 kali pesan setahun. Ongkos pesan Rp 1.200.000 sama dengan biaya simpan Rp 1.200.000, total Rp 2.400.000.

| Q sekali pesan (kg) | Ongkos pesan (Rp) | Biaya simpan (Rp) | Total (Rp) |
|---|---|---|---|
| 400 | 1.800.000 | 800.000 | 2.600.000 |
| 600 | 1.200.000 | 1.200.000 | 2.400.000 |
| 900 | 800.000 | 1.800.000 | 2.600.000 |

Lagi-lagi dasarnya landai. Memesan 400 atau 900 kg hanya sekitar 8% lebih mahal daripada 600 kg. Ini kabar baik: kalau supplier menjual dalam kemasan tertentu, pilih kelipatan terdekat tanpa cemas.

Model ini dikenal sebagai **EOQ** (economic order quantity). Asumsinya keras: pemakaian merata, harga tetap, tidak ada diskon jumlah, barang datang tepat waktu. Lilin sering punya musim ramai, jadi asumsi itu perlu diuji. Stok pengaman dan titik pesan ulang akan kamu dalami di C07 Operations Management.

## 5.10 Ketika Jawabannya Ada di Batas

Turunan nol bukan satu-satunya tempat jawaban terbaik. Kalau ada batas, sering kali jawabannya justru di batas itu.

### Batas kapasitas

Misalkan cetakan dan tenaga hanya sanggup 600 lusin lilin meja sebulan, padahal Q* menurut hitungan adalah 700. Pada 600 lusin, MR (90.000) masih di atas MC (80.000). Artinya kamu masih ingin menambah, tetapi tidak bisa. Jawabannya 600 lusin, dengan laba Rp 16.000.000. Ini disebut **solusi sudut** (corner solution).

Selisih laba dengan optimum tanpa batas, Rp 500.000 per bulan, adalah informasi berharga: itulah nilai tambahan maksimum dari melonggarkan kapasitas, dengan asumsi fungsi biaya yang sama. Kalau menambah cetakan berbiaya Rp 2.000.000 per bulan, jangan lakukan.

### Jumlah bulat

Kalau Q* = 437,5 dan produksi harus kelipatan 50 (misalnya sesuai ukuran batch), bandingkan 400 dan 450 langsung. Jangan asal membulatkan tanpa menghitung, terutama kalau kelompoknya besar.

### Biaya yang melompat

Lembur membuat biaya marginal melompat, bukan naik mulus. Misalnya biaya variabel Rp 50.000 per lusin sampai 250 lusin, lalu Rp 80.000 untuk lusin berikutnya. Di titik lompatan, turunan tidak terdefinisi. Caranya: bandingkan MR dengan biaya marginal di kedua sisi lompatan. Kalau MR di titik itu berada di antara 50.000 dan 80.000, berhentilah tepat di 250. Kamu akan melihat ini di studi kasus.

### Sumber daya langka dan dua produk

Kalau dua produk berebut satu cetakan atau satu tungku, ukuran yang berguna bukan laba per lusin, melainkan **margin kontribusi per jam sumber daya** yang langka. Margin kontribusi adalah harga dikurangi biaya variabel. Contoh ilustrasi terpisah:

| Produk | Margin kontribusi per lusin (Rp) | Jam cetakan per lusin | Margin per jam cetakan (Rp) |
|---|---|---|---|
| Lilin meja | 30.000 | 0,5 | 60.000 |
| Lilin hias | 50.000 | 1,25 | 40.000 |

Lilin hias tampak lebih menguntungkan per lusin, tetapi lilin meja menghasilkan lebih banyak dari setiap jam cetakan. Dengan jam terbatas, dahulukan lilin meja sampai permintaannya terpenuhi. Optimasi dengan banyak kendala sekaligus diselesaikan dengan alat seperti Solver, yang dibahas di PRE3.

## 5.11 Optimasi di Spreadsheet

Kamu tidak wajib menurunkan rumus untuk setiap keputusan. Spreadsheet bisa mencari puncak secara numerik, asalkan kamu menyusun modelnya dengan benar.

1. Buat sel input terpisah: a, b, biaya variabel, biaya tetap, kapasitas.
2. Buat satu kolom harga, misalnya Rp 60.000 sampai Rp 110.000 berjarak Rp 2.500.
3. Di kolom berikutnya hitung jumlah terjual, dibatasi kapasitas, lalu pendapatan, biaya, dan laba.
4. Cari baris dengan laba terbesar, lalu buat grafik laba terhadap harga.
5. Tambahkan kolom laba marginal, yaitu selisih laba antar baris, dan lihat di mana tandanya berubah dari positif ke negatif.

Keunggulan tabel: kamu melihat bentuk seluruh bukit, termasuk seberapa landai puncaknya. Keunggulan turunan: kamu tahu **mengapa** puncaknya di situ dan bagaimana ia bergeser saat input berubah. Pakai keduanya, dan biarkan yang satu memeriksa yang lain.

## 5.12 Dari Mana Angka Marginal Berasal

Di soal latihan, fungsi biaya diberikan. Di pabrik, tidak ada yang menyodorkannya. Kamu harus membangunnya dari catatan, dan di sinilah kebanyakan kesalahan terjadi.

### Cara pertama: rakit dari bawah

Tanyakan apa saja yang benar-benar bertambah kalau besok dibuat satu batch lagi. Contoh untuk satu batch tambahan berisi 25 lusin (ilustrasi terpisah):

| Komponen tambahan | Biaya per batch (Rp) | Catatan |
|---|---|---|
| Bahan lilin, sumbu, pewarna, pewangi | 700.000 | Ikut jumlah |
| Kemasan | 150.000 | Ikut jumlah |
| Gas atau listrik pelelehan | 100.000 | Perkiraan |
| Upah borongan atau lembur | 300.000 | Berbeda saat lembur |
| Cadangan cacat | 50.000 | Dari catatan produk gagal |
| Total | 1.300.000 | Rp 52.000 per lusin |

Sewa, gaji tetap, dan penyusutan tidak masuk, karena tidak berubah akibat satu batch itu. Kalau batch tambahan memaksa sewa gudang baru atau merekrut orang, biaya itu **menjadi** tambahan dan harus dimasukkan. Tetap atau variabel tergantung pada keputusan yang sedang dibahas dan rentang waktunya.

### Cara kedua: bandingkan bulan dengan bulan

Kalau bulan A memproduksi 300 lusin dengan biaya produksi Rp 18.500.000 dan bulan B 400 lusin dengan Rp 24.000.000, perkiraan biaya marginalnya (5.500.000 / 100) = Rp 55.000 per lusin. Cara ini cepat, tetapi mudah menipu. Selisih dua bulan bisa berasal dari harga bahan yang naik, pembelian borongan, perbaikan alat, atau tagihan yang tercatat di bulan yang salah. Pakai minimal beberapa bulan, gambar titik-titiknya di diagram pencar, dan selidiki titik yang janggal sebelum menarik garis. Kalau harga bahan berubah banyak, koreksi dulu dengan angka indeks seperti di Bab 4.

### Menulis asumsi di samping angka

Setiap angka marginal sebaiknya punya tiga keterangan: berlaku untuk rentang jumlah berapa, pada harga bahan tanggal berapa, dan seberapa yakin kamu. "Rp 52.000 per lusin, untuk 200 sampai 300 lusin sebulan, harga bahan bulan ini, keyakinan sedang" jauh lebih berguna daripada "biayanya 52 ribu".

### Membawanya ke percakapan keluarga

Kalimat "biaya marginal kita melampaui pendapatan marginal" tidak akan membantu di meja makan. Coba: "Pak, kalau kita ambil 100 lusin tambahan bulan ini, uang masuk bertambah sekian, uang keluar bertambah sekian karena lembur. Sisanya sekian." Ayahmu mungkin tahu hal yang tidak ada di tabelmu: pembeli itu selalu memesan lagi menjelang hari raya, atau cetakan tertentu gampang retak kalau dipakai terus. Masukkan informasi itu ke model, atau tulis sebagai pertimbangan di sampingnya. Tujuan hitungan adalah memperbaiki percakapan, bukan memenangkannya.

## 5.13 Contoh Studio Kanvas: Berapa Belanja Iklan

Studio Kanvas, software company fiktif, ingin menentukan anggaran iklan bulanan. Dari percobaan sebelumnya mereka memperkirakan margin kontribusi yang dihasilkan iklan, dalam juta rupiah, mengikuti (ilustrasi terpisah):

```
G(A) = 12√A
```

A adalah belanja iklan dalam juta rupiah. Bentuk akar menggambarkan **hasil yang semakin berkurang** (diminishing returns): empat kali lipat anggaran hanya menghasilkan dua kali lipat.

```
Laba dari iklan: N(A) = 12√A - A
N'(A) = 6/√A - 1 = 0
√A = 6
A* = 36 juta
G = 72 juta, N = 36 juta
```

Jika kas yang tersedia hanya Rp 25 juta, N'(25) = 0,2 masih positif, jadi belanjakan sampai batas: N = 60 - 25 = 35 juta. Hampir sama dengan optimum, padahal anggarannya 30% lebih kecil. Tambahan Rp 11 juta terakhir hanya menambah laba Rp 1 juta, dan mungkin lebih baik dipakai untuk hal lain.

Hati-hati: fungsi seperti ini hanya perkiraan dari rentang data yang pernah dicoba. Kalau Studio Kanvas belum pernah belanja di atas Rp 10 juta, menyimpulkan bahwa Rp 36 juta optimal adalah tebakan, bukan temuan. Naikkan bertahap dan ukur.

## 5.14 Batas Pemakaian Model

Model optimasi memberi jawaban yang terlihat sangat pasti. Kepastian itu datang dari asumsi, bukan dari kenyataan.

- **Fungsi permintaan jarang diketahui.** Kamu memperkirakannya dari sedikit titik data yang penuh gangguan: musim, pesaing, satu pembeli besar.
- **Pesaing bisa bereaksi.** Turun harga bisa dibalas, sehingga permintaanmu tidak naik seperti perkiraan.
- **Ada efek jangka panjang.** Harga terlalu tinggi bisa mengundang pelanggan pindah. Lembur terus-menerus menguras orang.
- **Mutu tidak ada di rumus.** Produksi di batas kapasitas sering menaikkan cacat.

Cara memakainya dengan sehat adalah **analisis sensitivitas** (sensitivity analysis): ubah asumsi satu per satu dan lihat apakah keputusanmu berubah. Keputusan yang tetap baik di berbagai skenario lebih berharga daripada keputusan yang sempurna di satu skenario.

## Studi Kasus: Pesanan Ramai, Untung Tipis

Pelita Jaya (fiktif) menjual lilin hias untuk acara. Selama ini harganya Rp 100.000 per lusin, angka yang dipakai Pak Hasan sejak lama. Pesanan ramai, sekitar 400 lusin sebulan, dan sering dikejar dengan lembur. Dina heran mengapa uang yang tersisa sedikit.

Setelah mencatat beberapa bulan dan mencoba dua harga berbeda pada periode yang sebanding, Dina memperkirakan (semua ilustrasi terpisah):

- Permintaan: P = 200.000 - 250Q.
- Biaya tetap khusus lini ini: Rp 15.000.000 per bulan.
- Biaya variabel: Rp 50.000 per lusin untuk 250 lusin pertama, Rp 80.000 per lusin di atas itu karena lembur dan cacat.

### Posisi sekarang

Pada harga Rp 100.000, Q = 400. Pendapatan Rp 40.000.000. Biaya adalah 15.000.000 + 250 x 50.000 + 150 x 80.000 = Rp 39.500.000. Laba hanya **Rp 500.000**. Seratus lima puluh lusin lembur dijual Rp 100.000 dengan biaya Rp 80.000 sambil memaksa harga 250 lusin lainnya tetap rendah.

### Mencari harga yang lebih baik

```
MR = 200.000 - 500Q
Jika MC = 50.000:  Q = 300  (melewati 250, jadi asumsi MC ini tidak berlaku)
Jika MC = 80.000:  Q = 240  (di bawah 250, jadi asumsi ini juga tidak berlaku)
MR di Q = 250: 75.000, berada di antara 50.000 dan 80.000
```

Jadi optimum ada tepat di titik lompatan: Q = 250 lusin, harga P = 200.000 - 250 x 250 = Rp 137.500.

```
Pendapatan = 250 x 137.500 = 34.375.000
Biaya      = 15.000.000 + 250 x 50.000 = 27.500.000
Laba       = 6.875.000
```

Pendapatan turun dari Rp 40.000.000 menjadi Rp 34.375.000, tetapi laba naik dari Rp 500.000 menjadi Rp 6.875.000, tanpa lembur.

### Bagaimana kalau perkiraannya meleset

| Skenario permintaan | Q optimal | Harga (Rp) | Laba (Rp) |
|---|---|---|---|
| Lebih lemah: P = 180.000 - 250Q | 250 | 117.500 | 1.875.000 |
| Dasar: P = 200.000 - 250Q | 250 | 137.500 | 6.875.000 |
| Lebih kuat: P = 240.000 - 250Q | 320 | 160.000 | 18.100.000 |

Di skenario lemah dan dasar, jumlah optimal tetap 250 lusin. Arah keputusannya sama di ketiga skenario: harga sekarang terlalu rendah.

### Apa yang sebaiknya Dina lakukan

Lompat langsung dari Rp 100.000 ke Rp 137.500 berisiko, karena angka itu di luar atau di tepi data yang pernah dicoba dan pelanggan lama bisa kaget. Pilihan yang lebih aman:

1. Naikkan bertahap, misalnya ke Rp 115.000, ukur pesanan selama satu periode yang sebanding.
2. Uji harga lebih tinggi pada pelanggan baru atau desain baru lebih dulu.
3. Bicarakan dengan Pak Hasan memakai tabel laba, bukan dengan kalimat "harga Bapak salah".

### Pertanyaan diskusi

1. Mengapa pendapatan turun tetapi laba naik?
2. Kalau tambahan alat seharga sewa Rp 500.000 per bulan menghapus biaya lembur, apakah layak? Hitung.
3. Informasi apa yang paling perlu diverifikasi sebelum harga diubah?

## Kesalahan Umum

- **Memakai biaya rata-rata untuk keputusan tambahan.** Yang relevan adalah biaya marginal.
- **Mengejar omzet tertinggi.** Pendapatan maksimum terjadi saat MR = 0, laba maksimum saat MR = MC.
- **Menyamakan biaya per unit terendah dengan laba tertinggi.** Keduanya hanya kebetulan sama dalam kondisi tertentu.
- **Menganggap MR sama dengan harga** padahal harga harus diturunkan agar jumlah naik.
- **Memasukkan biaya tetap ke biaya marginal.**
- **Berhenti di turunan nol** tanpa memeriksa apakah maksimum atau minimum, dan tanpa memeriksa kapasitas.
- **Mencampur satuan**, misalnya Q dalam lusin tetapi biaya per batang.
- **Terlalu percaya angka hasil.** Jawaban 437,5 lusin dari data tiga titik bukan presisi sungguhan.

## Rangkuman

- Marginal berarti tambahan akibat satu langkah berikutnya: MC = ΔC/ΔQ.
- Turunan adalah kemiringan sesaat, versi halus dari ΔC/ΔQ.
- Biaya tetap hilang saat diturunkan, sehingga tidak mengubah jumlah optimal selama usaha tetap dijalankan.
- Laba maksimum dicari di MR = MC, lalu diperiksa dengan turunan kedua atau nilai tetangga.
- Biaya rata-rata minimum terjadi saat MC = AC.
- Untuk permintaan linear dan MC konstan, P* = (a + MC)/2.
- Kalau ada batas atau biaya melompat, jawaban bisa berada di sudut.
- Puncak dan lembah sering landai, jadi arah lebih penting daripada desimal.
- Uji sensitivitas sebelum bertindak, lalu uji di lapangan secara bertahap.

## Glosarium

| Istilah | Arti |
|---|---|
| Marginal | Berkaitan dengan tambahan satu unit |
| Marginal cost (MC) | Tambahan biaya total per unit tambahan |
| Marginal revenue (MR) | Tambahan pendapatan total per unit tambahan |
| Average cost (AC) | Total biaya dibagi jumlah |
| Derivative (turunan) | Laju perubahan sesaat suatu fungsi |
| Second derivative | Turunan dari turunan, penanda bentuk bukit atau mangkuk |
| Demand function | Hubungan harga dengan jumlah terjual |
| Optimasi | Mencari pilihan terbaik terhadap suatu ukuran |
| Constraint (kendala) | Batas yang tidak boleh dilanggar |
| Corner solution | Jawaban terbaik yang berada di batas |
| Diminishing returns | Tambahan input memberi tambahan hasil yang makin kecil |
| EOQ | Jumlah pesanan yang meminimalkan biaya pesan dan simpan |
| Contribution margin | Harga dikurangi biaya variabel |
| Sensitivity analysis | Menguji pengaruh perubahan asumsi |

## Soal Latihan

### Konsep

K1. Jelaskan dengan contohmu sendiri perbedaan biaya rata-rata dan biaya marginal. Kapan keduanya sama?

K2. Mengapa pendapatan marginal lebih kecil daripada harga kalau harga harus diturunkan untuk menjual lebih banyak?

K3. Sewa tempat naik 20%. Apakah harga optimal jangka pendek berubah menurut model di bab ini? Kapan kenaikan sewa mengubah keputusan?

K4. Seorang manajer berkata, "Turunan laba di titik ini nol, jadi sudah pasti terbaik." Sebutkan dua hal yang belum ia periksa.

K5. Mengapa puncak yang landai berguna bagi pengambil keputusan?

### Hitungan dan penerapan

H1. C(Q) = 5.000.000 + 30.000Q + 20Q². Hitung MC dan AC pada Q = 200.

H2. Turunkan f(Q) = 3Q³ - 4Q² + 7Q - 10, lalu hitung nilainya di Q = 2.

H3. P = 90.000 - 60Q dan C = 6.000.000 + 30.000Q. Cari Q, harga, dan laba optimal. Periksa bahwa itu maksimum.

H4. C(Q) = 4.500.000 + 15.000Q + 50Q². Cari jumlah dengan biaya rata-rata terendah, nilai AC-nya, dan tunjukkan MC = AC.

H5. Kebutuhan pewangi 1.200 kg setahun, ongkos pesan Rp 100.000, biaya simpan Rp 24.000 per kg per tahun. Hitung EOQ, frekuensi pesan, dan total biayanya.

H6. Margin kontribusi dari iklan Studio Kanvas G(A) = 8√A (juta rupiah). Cari anggaran iklan optimal dan laba bersih iklannya. Berapa laba bersih kalau anggaran dibatasi Rp 9 juta?

### Kasus

S1. Pelita Jaya sedang membuat 600 lusin lilin meja dengan C(Q) = 8.000.000 + 20.000Q + 50Q² dan harga Rp 90.000. Kapasitas dilonggarkan sementara sampai 800 lusin. Pembeli baru menawar 200 lusin tambahan seharga Rp 80.000. Biaya rata-rata sekarang Rp 63.333. Haruskah diterima seluruhnya, sebagian, atau ditolak? Sebutkan juga satu pertimbangan non-angka.

S2. Studio Kanvas menjual langganan template dengan permintaan Q = 500 - 2P (P dalam ribu rupiah per bulan, Q jumlah pelanggan). Biaya variabel Rp 50 ribu per pelanggan per bulan, biaya tetap Rp 8 juta. Cari harga dan laba optimal. Lalu biaya pemakaian layanan AI naik sehingga biaya variabel menjadi Rp 90 ribu. Bagaimana harga, jumlah pelanggan, dan labanya?

## Tugas Lapangan: Peta Laba Satu Produk

Pilih satu produk lilin. Alokasikan dua sampai tiga minggu, dan bicarakan dulu dengan ayahmu.

1. Catat biaya yang berubah mengikuti jumlah (bahan, sumbu, kemasan, upah borongan) dan biaya yang tidak berubah. Pisahkan keduanya.
2. Tanyakan: mulai jumlah berapa per bulan terjadi lembur, antre cetakan, atau cacat naik? Itu titik lompatan biaya marginalmu.
3. Kumpulkan data harga dan jumlah terjual yang pernah terjadi. Catat konteksnya (musim, pelanggan besar). Kalau hanya ada satu harga, tulis apa adanya, jangan mengarang titik kedua.
4. Susun tabel spreadsheet dengan tiga skenario permintaan: lemah, dasar, kuat.
5. Tulis satu halaman: kisaran harga yang masuk akal, asumsi paling rapuh, dan satu uji kecil yang aman beserta batas kapan dihentikan.

Jangan mengubah harga tanpa persetujuan pemilik usaha. Kirim tabel (angka boleh disamarkan) dan halaman ringkasanmu kepada Claude sebagai dosen.

## Bacaan Lanjutan

- Frank S. Budnick, *Applied Mathematics for Business, Economics, and the Social Sciences*. Banyak contoh bisnis untuk turunan dan optimasi.
- Knut Sydsaeter dan Peter Hammond, *Essential Mathematics for Economic Analysis*. Lebih formal, bagus kalau ingin fondasi kuat.
- Silvanus P. Thompson, *Calculus Made Easy*. Pengantar klasik yang ramah untuk pemula.

Dengan bab ini PRE1 selesai. Cara berpikir marginal akan muncul lagi di C02 saat menilai keputusan biaya, dan di C04 saat membahas permintaan, elastisitas, dan strategi harga.
