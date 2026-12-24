# Bab 8. Proyeksi Laporan: Model Tiga Laporan

> FIN1 Analisis Laporan Keuangan, bab 8. Dasar tiga laporan ada di PRE2 dan C01; anggaran di C02; nilai waktu uang dan keputusan investasi di C03; rumus spreadsheet di PRE3. Bab ini menyambungkan bab 2 sampai 7 menjadi satu alat ke depan. Contoh berjalan: Pabrik Lilin Pelita Jaya (Rp juta). Semua angka proyeksi adalah **angka ilustrasi**, bukan ramalan tentang usaha mana pun.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Menjelaskan hubungan antara laporan laba rugi, neraca, dan arus kas dalam satu model.
2. Menetapkan pendorong (driver) dari data historis dan alasan bisnis.
3. Menyusun proyeksi satu tahun untuk Pelita Jaya sampai neraca seimbang.
4. Menggunakan pinjaman jangka pendek sebagai penyeimbang kas, dan membaca artinya.
5. Menguji model dengan pemeriksaan otomatis, skenario, sensitivitas, dan uji mundur.
6. Membuat anggaran kas bulanan untuk menangkap musim.
7. Memakai proyeksi untuk mengambil keputusan tanpa menganggapnya sebagai kepastian.

## Cara Belajar Bab Ini

Siapkan sepuluh jam, lebih bila kamu membangun model sendiri di spreadsheet (sangat dianjurkan). Jangan hanya membaca. Buka lembar kosong, ikuti 8.5 sampai 8.9, dan cocokkan angkamu dengan angka di bab. Kalau berbeda, cari baris pertama tempat perbedaan muncul. Selisih 0,1 juta umumnya karena pembulatan; bab ini menampilkan satu desimal, sedangkan perhitungan memakai angka penuh.

## 8.1 Proyeksi Bukan Ramalan

**Proyeksi** adalah jawaban atas pertanyaan "kalau asumsi ini benar, apa yang terjadi pada laba, neraca, dan kas?" Ia tidak berkata bahwa asumsi itu akan benar.

Perbedaan ini penting. Ramalan yang meleset mengecewakan. Proyeksi yang jelas asumsinya tetap berguna walaupun meleset, karena kamu tahu asumsi mana yang salah dan bisa memperbaikinya.

Gunanya bagi usaha kecil:

- Melihat kebutuhan kas sebelum uangnya habis.
- Menguji apakah rencana tumbuh bisa dibiayai.
- Menyiapkan percakapan dengan bank atau pemilik lain.
- Menentukan batas yang dipantau tiap bulan.

Bahayanya juga nyata. Angka berdesimal tampak meyakinkan. Model bisa berisi asumsi yang dipilih supaya hasilnya enak. Disiplinnya: tulis alasan setiap asumsi, dan uji apa yang terjadi bila asumsi itu salah.

## 8.2 Tiga Laporan yang Saling Terkunci

Model tiga laporan adalah satu sistem. Ubah satu angka, angka lain ikut.

```
Penjualan ----> Laba rugi ----> Laba bersih ----> Ekuitas (neraca)
    |               |                  |
    |               +-- penyusutan ----+----> Arus kas operasi
    |
    +--> Piutang, persediaan, utang usaha (neraca) ----> Arus kas operasi
Belanja aset ----> Aset tetap (neraca) ----> Arus kas investasi
Pinjaman dan ambil pemilik ----> Utang, ekuitas ----> Arus kas pendanaan
Arus kas total ----> Kas akhir (neraca)
Kas akhir + aset lain = utang + ekuitas
```

Tiga kaitan yang paling sering terlupa:

1. **Laba bersih** menambah ekuitas, dikurangi pengambilan pemilik.
2. **Penyusutan** adalah beban di laba rugi, tetapi bukan kas keluar, dan mengurangi aset tetap.
3. **Perubahan modal kerja** tidak ada di laba rugi, tetapi menentukan kas.

Bila ketiganya terhubung dengan benar, neraca seimbang dengan sendirinya. Neraca yang tidak seimbang berarti ada kaitan yang putus. Jangan pernah menambal selisih dengan baris "lain-lain".

## 8.3 Pendorong: Jembatan antara Sejarah dan Rencana

**Pendorong** (driver) adalah angka yang menentukan angka lain. Penjualan adalah pendorong utama. Sisanya sering diikat kepadanya dengan persentase atau hari.

| Pos | Pendorong yang umum | Cara mengikat |
|---|---|---|
| Penjualan | Pertumbuhan, atau jumlah x harga | Penjualan tahun lalu x (1 + pertumbuhan) |
| HPP | Margin kotor | Penjualan x (1 - margin) |
| Beban usaha tunai | Persen dari penjualan, atau jumlah tetap | Penjualan x persen |
| Penyusutan | Aset dan umur | Ditetapkan dari daftar aset |
| Bunga | Tingkat dan saldo utang | Tingkat x utang |
| Pajak | Tarif efektif | Laba sebelum pajak x tarif |
| Piutang | Hari piutang | Penjualan x hari / 365 |
| Persediaan | Hari persediaan | HPP x hari / 365 |
| Utang usaha | Hari utang | HPP x hari / 365 |
| Aset tetap | Belanja dan penyusutan | Awal + belanja - penyusutan |

Pilih pendorong sesuai cara usaha bekerja. Sewa bangunan tidak naik setiap kali penjualan naik; anggap sebagai jumlah tetap. Listrik mesin naik seiring produksi. Gaji naik bertahap bila menambah orang, bukan mulus.

### Sejarah Pelita Jaya

| Pendorong | X1 | X2 |
|---|---|---|
| Pertumbuhan penjualan | - | 16,7% |
| Margin kotor | 35,0% | 33,0% |
| Beban usaha tanpa penyusutan / penjualan | 20,0% | 19,2% |
| Hari piutang | 35,5 | 52,1 |
| Hari persediaan | 85,8 | 103,7 |
| Hari utang usaha | 39,0 | 45,4 |
| Siklus kas (hari) | 82,3 | 110,5 |

Dua tahun terlalu sedikit untuk disebut tren. Perubahan di X2 bisa permanen, bisa pengecualian. Karena itu asumsi harus dijelaskan, bukan hanya dihitung dari rata-rata. Catatan: bila ada pos pribadi atau tidak berulang (bab 6), normalkan dulu sebelum memakai sejarah. Bila ada tanda peringatan (bab 7), misalnya piutang yang mungkin tidak tertagih, jangan memproyeksikan seolah semuanya sehat.

### Penjualan dari unit, bukan hanya persen

"Tumbuh 14,3%" sulit diuji. Pecah penjualan menjadi jumlah x harga bila datanya ada. Ilustrasi terpisah untuk Pelita Jaya:

| Ukuran | X2 | X3 |
|---|---|---|
| Dus terjual | 60.000 | 64.000 |
| Harga rata-rata per dus | Rp 14.000 | Rp 15.000 |
| Penjualan | Rp 840 juta | Rp 960 juta |

```
Pertumbuhan volume = 64.000 / 60.000 - 1 = 6,7%
Kenaikan harga     = 15.000 / 14.000 - 1 = 7,1%
Gabungan           = 1,067 x 1,071 - 1   = 14,3%
HPP per dus X2     = 563 juta / 60.000   = Rp 9.383
HPP per dus X3     = 643,2 juta / 64.000 = Rp 10.050
```

Sekarang asumsinya bisa ditantang satu per satu. Apakah pelanggan mau menerima harga naik 7,1%? Perhatikan juga bahwa HPP per dus naik sekitar 7,1%, sehingga margin kotor tetap 33%: kenaikan harga hanya mengimbangi kenaikan biaya. Kalau harga tidak bisa dinaikkan, margin turun.

Unit juga membuka pemeriksaan kapasitas. Misal pabrik sanggup 5.500 dus per bulan, atau 66.000 setahun. Rencana 64.000 memakai 97%. Bila satu bulan menjelang perayaan membutuhkan 8.000 dus, produksi harus dimulai jauh sebelumnya dan persediaan akan menumpuk, atau sebagian pesanan ditolak. Model yang hanya memakai persen tidak akan memperlihatkan hal ini. Perencanaan kapasitas dibahas di C07.

### Beban tetap dan beban variabel

Model dasar menganggap beban usaha tunai 19% dari penjualan. Alternatifnya, pisahkan: Rp 96 juta tetap dan 9% dari penjualan variabel (ilustrasi terpisah). Pada penjualan 960 hasilnya sama, 96 + 86,4 = 182,4. Pada tingkat lain hasilnya berbeda:

| Penjualan | Laba bersih, semua persen | Laba bersih, tetap + variabel |
|---|---|---|
| 840 | 73,5 | 62,8 |
| 960 | 88,5 | 88,5 |
| 1.092 | 104,9 | 116,7 |

Dengan beban tetap, penurunan penjualan lebih menyakitkan dan kenaikan lebih menguntungkan (selama kapasitas cukup). Memisahkan keduanya perlu pengamatan beberapa bulan, tetapi hasilnya jauh lebih jujur.

## 8.4 Urutan Membangun

Urutan yang benar menghindari putaran yang membingungkan.

1. Kumpulkan dua sampai tiga tahun laporan yang sudah dinormalkan.
2. Hitung pendorong historis.
3. Tulis asumsi, dengan alasan, di satu tempat.
4. Buat laba rugi sampai laba sebelum bunga.
5. Buat jadwal modal kerja dan aset tetap.
6. Hitung bunga dan pajak, lalu laba bersih.
7. Perbarui ekuitas.
8. Susun arus kas dan tentukan kebutuhan pinjaman.
9. Susun neraca.
10. Jalankan pemeriksaan, baru baca hasilnya.

Dalam spreadsheet, pisahkan tiga hal: **masukan** (asumsi, diberi warna berbeda), **hitungan**, dan **keluaran**. Angka asumsi tidak boleh diketik di dalam rumus.

## 8.5 Asumsi Tahun X3

Dina menyusun asumsi bersama Pak Hasan. Ini angka ilustrasi.

| Asumsi | Nilai | Alasan yang ditulis |
|---|---|---|
| Penjualan X3 | Rp 960 juta (tumbuh 14,3%) | Sedikit di bawah laju X2; dua toko baru dan pesanan hotel |
| Margin kotor | 33,0% | Sama seperti X2; harga bahan belum turun |
| Beban usaha tanpa penyusutan | 19,0% penjualan | Sedikit lebih hemat |
| Penyusutan | Rp 22 juta | Aset bertambah |
| Bunga | 10% atas utang awal tahun | Perkiraan; cek syarat pinjaman sebenarnya |
| Tarif pajak efektif | 11% | Mendekati pola historis contoh; bukan tarif resmi |
| Hari piutang | 50 | Sedikit lebih ketat dari X2 |
| Hari persediaan | 100 | Sedikit diperbaiki |
| Hari utang usaha | 45 | Sama kira-kira |
| Belanja aset | Rp 30 juta | Cetakan dan alat pendukung |
| Cicilan utang jangka panjang | Rp 10 juta | Sesuai jadwal |
| Ambil pemilik | Rp 35 juta | Sama seperti X2 |
| Saldo kas minimum | Rp 30 juta | Batas internal Pak Hasan |

Tentang pajak: cara pajak dihitung untuk usaha bergantung pada bentuk usaha dan aturan yang berlaku, dan bisa berubah. Cek yang terbaru dan tanyakan konsultan; jangan memakai 11% untuk usahamu.

## 8.6 Langkah Pertama: Laba Rugi

```
Penjualan                        960,0
HPP = 960 x (1 - 33%)            643,2
Laba kotor = 960 x 33%           316,8
Beban usaha tunai = 960 x 19%    182,4
Penyusutan                        22,0
Laba usaha                       112,4
Bunga = 10% x (60 + 70)           13,0
Laba sebelum pajak                99,4
Pajak = 11% x 99,4                10,9
Laba bersih                       88,5
```

Bandingkan dengan X2: laba bersih 75 menjadi 88,5, naik 18%. Kenaikan itu terutama berasal dari penjualan yang lebih besar, dibantu beban tunai yang relatif turun dari 19,2% ke 19,0% penjualan. Penyusutan dan bunga yang sedikit naik justru menguranginya. Jangan menyimpulkan usaha membaik sebelum melihat kas.

## 8.7 Langkah Kedua: Modal Kerja dan Aset Tetap

```
Piutang      = 960 x 50 / 365   = 131,5
Persediaan   = 643,2 x 100 / 365 = 176,2
Utang usaha  = 643,2 x 45 / 365  = 79,3

Aset tetap neto = 185 + 30 - 22 = 193
Utang jangka panjang = 70 - 10  = 60
Ekuitas = 300 + 88,5 - 35       = 353,5
```

Perhatikan bahwa hari piutang turun dari 52,1 menjadi 50, tetapi piutang tetap naik dari 120 menjadi 131,5 karena penjualan lebih besar. Pertumbuhan menyerap modal kerja sekalipun kebiasaan membaik.

Perubahan terhadap X2:

| Pos | X2 | X3 | Efek pada kas |
|---|---|---|---|
| Piutang | 120 | 131,5 | -11,5 |
| Persediaan | 160 | 176,2 | -16,2 |
| Utang usaha | 70 | 79,3 | +9,3 |

Kenaikan aset menyerap kas. Kenaikan utang menyediakan kas.

## 8.8 Langkah Ketiga: Arus Kas dan Pinjaman Penyeimbang

Arus kas operasi:

```
Laba bersih                   88,5
Penyusutan (tambahkan kembali) 22,0
Kenaikan piutang             -11,5
Kenaikan persediaan          -16,2
Kenaikan utang usaha          +9,3
Arus kas operasi              92,0
```

Jumlah baris bila dibulatkan menjadi 92,1; angka penuh memberi 92,0. Pastikan kamu tidak menganggap selisih pembulatan sebagai kesalahan model.

Arus kas investasi = -30 (belanja aset).

Sebelum menentukan pinjaman jangka pendek, hitung dulu kas "seandainya saldo pinjaman tidak diubah":

```
Kas awal                                35
+ arus kas operasi                     +92,0
- belanja aset                         -30
- cicilan utang jangka panjang         -10
- ambil pemilik                        -35
Kas sebelum penyesuaian pinjaman        52,0
```

Kas minimum yang diinginkan Rp 30 juta. Ada kelebihan 22 juta, sehingga pinjaman jangka pendek bisa dikurangi:

```
Pinjaman jangka pendek baru = 60 + (30 - 52,0) = 38,0
Kas akhir = 30,0
```

Ini yang disebut **pinjaman penyeimbang** atau fasilitas bergulir (revolver): pinjaman yang naik saat kas kurang dan turun saat kas berlebih. Rumus umumnya:

```
Pinjaman pendek = maksimum(0 ; pinjaman awal + kas minimum - kas sebelum penyesuaian)
Kas akhir       = kas sebelum penyesuaian + pinjaman baru - pinjaman awal
```

Bila kelebihan kas lebih besar daripada seluruh pinjaman, pinjaman menjadi nol dan sisanya menumpuk sebagai kas di atas batas minimum.

Angka pinjaman penyeimbang adalah **pertanyaan**, bukan janji bank. Model bisa saja mengatakan pinjaman naik menjadi 100 juta, tetapi bank belum tentu mau memberikannya. Kalau angka penyeimbang membesar, berarti rencanamu butuh dana yang harus dipastikan sebelum dijalankan.

Arus kas pendanaan:

```
Perubahan pinjaman pendek = 38,0 - 60 = -22,0
Cicilan jangka panjang              = -10,0
Ambil pemilik                       = -35,0
Arus kas pendanaan                  = -67,0

Perubahan kas = 92,0 - 30 - 67 = -5,0
Kas akhir = 35 - 5 = 30,0
```

## 8.9 Langkah Keempat: Neraca dan Pemeriksaan

| Aset | X2 | X3 | Kewajiban dan ekuitas | X2 | X3 |
|---|---|---|---|---|---|
| Kas | 35 | 30,0 | Utang usaha | 70 | 79,3 |
| Piutang | 120 | 131,5 | Pinjaman pendek | 60 | 38,0 |
| Persediaan | 160 | 176,2 | Pinjaman panjang | 70 | 60,0 |
| Aset tetap neto | 185 | 193,0 | Ekuitas | 300 | 353,5 |
| Total | 500 | 530,7 | Total | 500 | 530,7 |

Jumlah angka yang dibulatkan di sisi kanan tampak 530,8; dengan angka penuh kedua sisi sama persis, 530,7.

Pemeriksaan yang wajib ada di setiap model, idealnya dengan satu sel "OK" atau "SALAH":

1. Total aset sama dengan total kewajiban dan ekuitas.
2. Kas di neraca sama dengan kas akhir di arus kas.
3. Ekuitas akhir = ekuitas awal + laba - pengambilan.
4. Aset tetap akhir = awal + belanja - penyusutan.
5. Kas tidak di bawah batas minimum, dan tidak negatif.
6. Semua hari dan persentase berada pada rentang yang kamu anggap masuk akal.

Pemeriksaan 1 sampai 4 menangkap kesalahan rumus. Pemeriksaan 5 dan 6 menangkap kesalahan pikir.

### Membaca hasil

| Ukuran | X2 | X3 |
|---|---|---|
| Rasio lancar | 2,42 | 2,88 |
| Utang berbunga / ekuitas | 0,43 | 0,28 |
| Laba usaha / beban bunga | 8,0 | 8,6 |
| Laba bersih / ekuitas akhir | 25,0% | 25,0% |
| Laba bersih / total aset akhir | 15,0% | 16,7% |

Neraca tampak lebih sehat: utang berbunga turun, rasio lancar naik. Tetapi ingat, sebagian perbaikan datang dari asumsi bahwa hari piutang turun dan persediaan lebih cepat berputar. Keduanya belum terjadi. Proyeksi memberi tahu apa yang harus dikerjakan supaya hasil ini nyata.

Rasio lancar tinggi juga tidak otomatis baik bila isinya piutang tua dan barang usang (bab 3 dan bab 7).

### Uji silang perubahan kas dari neraca

Ada cara kedua untuk mendapatkan perubahan kas tanpa melihat laporan arus kas: jumlahkan perubahan semua pos neraca selain kas. Kenaikan kewajiban dan ekuitas menambah kas; kenaikan aset selain kas mengurangi kas.

| Perubahan dari X2 ke X3 | Efek kas |
|---|---|
| Utang usaha naik | +9,3 |
| Pinjaman pendek turun | -22,0 |
| Pinjaman panjang turun | -10,0 |
| Ekuitas naik (laba dikurangi ambil pemilik) | +53,5 |
| Piutang naik | -11,5 |
| Persediaan naik | -16,2 |
| Aset tetap neto naik | -8,0 |
| Jumlah | -5,0 |

Penjumlahan angka yang dibulatkan menghasilkan -4,9; angka penuh tepat -5,0, sama dengan arus kas. Bila dua cara ini tidak cocok, ada pos yang hilang atau bertanda terbalik. Perhatikan bahwa ekuitas naik 53,5 sudah memuat laba 88,5 dikurangi 35, dan aset tetap naik 8 sudah memuat belanja 30 dikurangi penyusutan 22.

## 8.10 Bunga yang Berputar

Bila bunga dihitung dari rata-rata saldo utang, muncul **lingkaran**: bunga menentukan laba, laba menentukan kas, kas menentukan pinjaman, pinjaman menentukan bunga.

Dalam contoh, rumus sederhana memakai utang awal tahun (60 + 70 = 130) sehingga tidak ada lingkaran. Bila memakai rata-rata utang berbunga awal dan akhir, hitungannya diulang:

| Putaran | Bunga yang dipakai | Pinjaman pendek akhir | Bunga baru |
|---|---|---|---|
| 1 | 13,0 | 38,0 | 11,4 |
| 2 | 11,4 | 36,5 | 11,3 |
| 3 | 11,3 | 36,5 | 11,3 |

Angkanya cepat stabil di bunga sekitar 11,3 dan pinjaman sekitar 36,5. Selisih terhadap cara sederhana kecil. Untuk usaha kecil, pakailah utang awal tahun agar model mudah diperiksa. Bila memakai rata-rata di spreadsheet, kamu perlu mengaktifkan perhitungan berulang (iterative calculation), yang bisa menyembunyikan kesalahan lain; banyak analis menghindarinya.

## 8.11 Menyusun di Spreadsheet

Susunan yang dianjurkan: satu lembar **Asumsi**, satu lembar **Model** dengan tiga laporan berurutan, satu lembar **Cek**. Satu kolom per tahun, satu baris per pos.

Contoh rumus (huruf kolom ilustrasi; kolom C tahun X2, kolom D tahun X3; pemisah argumen bisa koma atau titik koma tergantung pengaturan komputer):

```
Penjualan      D5  = C5*(1+Asumsi!D3)
HPP            D6  = D5*(1-Asumsi!D4)
Piutang        D20 = D5*Asumsi!D9/365
Persediaan     D21 = D6*Asumsi!D10/365
Utang usaha    D25 = D6*Asumsi!D11/365
Aset tetap     D22 = C22+Asumsi!D12-D9
Ekuitas        D28 = C28+D15-Asumsi!D14
Pinjaman pendek D26 = MAX(0; C26+Asumsi!D15-KasSebelum)
Cek            D35 = IF(ABS(D23-D29)<0,01; "OK"; "SALAH")
```

Sel "KasSebelum" sebaiknya dibuat sebagai baris sendiri, bukan diketik di dalam rumus. Baris yang panjang dan penuh kurung sulit diperiksa orang lain (dan dirimu tiga bulan lagi).

Kebiasaan yang menyelamatkan:

- Satu baris, satu rumus yang sama di semua kolom.
- Tidak ada angka diketik di tengah rumus.
- Sel masukan diberi warna yang konsisten.
- Simpan versi dengan tanggal sebelum mengubah asumsi besar.
- Tulis sumber tiap angka historis.

## 8.12 Ketika Neraca Tidak Seimbang

Jangan mengubah angka agar cocok. Cari sumbernya. Besar selisih sering memberi petunjuk.

| Gejala selisih | Kemungkinan sebab |
|---|---|
| Sama dengan penyusutan | Aset tetap tidak dikurangi penyusutan |
| Dua kali penyusutan | Penyusutan ditambahkan ke aset, seharusnya dikurangkan |
| Sama dengan ambil pemilik | Ekuitas lupa dikurangi, atau kas lupa dikurangi |
| Dua kali perubahan piutang | Tanda kenaikan piutang di arus kas terbalik |
| Sama dengan perubahan utang | Utang lupa masuk arus kas |
| Berubah setiap putaran | Ada lingkaran rumus |

Misal kamu mendapat total aset lebih besar 44 daripada kewajiban dan ekuitas. Itu dua kali 22, penyusutan. Aset tetap ditulis 185 + 30 + 22 = 237, padahal seharusnya 185 + 30 - 22 = 193.

Cara lain: periksa satu tahun baris demi baris pada perubahan neraca. Setiap perubahan pos neraca selain kas harus muncul tepat sekali di arus kas, dengan tanda yang benar.

## 8.13 Uji Mundur

Sebelum percaya pada model, uji apakah cara yang sama sanggup "meramal" tahun yang sudah diketahui. Ambil asumsi dari X1, masukkan penjualan X2 yang sebenarnya (840), lalu bandingkan.

| Pos X2 | Diproyeksikan dari pola X1 | Kenyataan | Selisih |
|---|---|---|---|
| HPP | 546,0 | 563 | +17 |
| Laba kotor | 294,0 | 277 | -17 |
| Piutang | 81,7 | 120 | +38,3 |
| Persediaan | 128,3 | 160 | +31,7 |
| Utang usaha | 58,3 | 70 | +11,7 |

Persediaan yang diproyeksikan memakai HPP proyeksi (546), sehingga selisihnya sedikit berbeda dari perhitungan di bab 7 yang memakai HPP sebenarnya.

Uji mundur menunjukkan bahwa penjualan yang tepat pun tidak cukup. Model yang hanya meneruskan pola X1 akan meramal kas jauh lebih baik daripada kenyataan. Pelajarannya: pendorong modal kerja bisa bergeser cepat, dan justru itu yang menentukan kas. Catat alasan setiap selisih; alasan itu menjadi bahan asumsi tahun depan.

## 8.14 Skenario

**Skenario** mengubah beberapa asumsi sekaligus menurut sebuah cerita yang masuk akal. Jangan sekadar menaikkan dan menurunkan semua angka 10%.

| Asumsi | Optimis | Dasar | Pesimis |
|---|---|---|---|
| Cerita | Toko baru cepat laku, tempo ditegakkan | Rencana wajar | Pesanan hotel batal, pelanggan telat bayar |
| Penjualan | 1.008 | 960 | 882 |
| Margin kotor | 34% | 33% | 31% |
| Hari piutang | 45 | 50 | 60 |
| Hari persediaan | 90 | 100 | 115 |
| Hari utang | 45 | 45 | 40 |

Asumsi lain sama. Hasilnya (ilustrasi):

| Hasil X3 | Optimis | Dasar | Pesimis |
|---|---|---|---|
| Laba bersih | 103,4 | 88,5 | 63,0 |
| Arus kas operasi | 129,1 | 92,0 | 25,0 |
| Pinjaman pendek akhir | 0,9 | 38,0 | 105,0 |
| Kas akhir | 30,0 | 30,0 | 30,0 |

Lihat pinjaman pendek: di skenario pesimis, naik dari 60 menjadi 105. Kas akhir tetap 30 karena model menganggap pinjaman tersedia. Pertanyaan nyata bagi Pak Hasan: apakah bank mau menambah 45 juta saat penjualan turun dan piutang membengkak? Biasanya pemberi pinjaman justru lebih hati-hati pada saat itu.

Rencana cadangan yang perlu ditulis **sebelum** terjadi: kurangi ambil pemilik, tunda belanja aset, batasi tempo pelanggan, turunkan produksi, dan bicarakan fasilitas kredit saat keadaan masih baik.

## 8.15 Sensitivitas: Satu Asumsi Sekali

**Sensitivitas** mengubah satu asumsi dan menahan yang lain. Ia menunjukkan asumsi mana yang paling perlu dipantau.

| Asumsi yang diubah | Nilai | Pinjaman pendek akhir | Laba bersih |
|---|---|---|---|
| Hari piutang | 40 | 11,7 | 88,5 |
| Hari piutang | 50 (dasar) | 38,0 | 88,5 |
| Hari piutang | 60 | 64,3 | 88,5 |
| Hari persediaan | 80 | 2,7 | 88,5 |
| Hari persediaan | 120 | 73,2 | 88,5 |
| Margin kotor | 31% | 57,9 | 71,4 |
| Margin kotor | 35% | 18,0 | 105,6 |
| Penjualan | 840 | 24,4 | 73,5 |
| Penjualan | 1.092 | 52,9 | 104,9 |

Beberapa hal yang patut kamu perhatikan.

**Hari piutang tidak mengubah laba** (dalam model ini), tetapi setiap 10 hari bernilai sekitar Rp 26 juta kas: 960 x 10 / 365 = 26,3. Penagihan yang lebih tertib adalah sumber dana yang murah.

**Hari persediaan**, setiap 10 hari, sekitar Rp 17,6 juta: 643,2 x 10 / 365.

**Penjualan lebih tinggi** justru menambah pinjaman: dari 24,4 (penjualan 840) ke 52,9 (penjualan 1.092). Laba naik, tetapi modal kerja menyerap kas lebih cepat. Ini alasan mengapa usaha yang tumbuh bisa kehabisan uang. Perhatikan bahwa pinjaman tetap di bawah 60 karena laba dan penyusutan cukup besar; dengan margin lebih tipis, kesimpulannya bisa berbalik.

Model di sini menahan beban usaha sebagai persen penjualan. Pada kenyataannya sebagian tetap, sehingga kenaikan penjualan bisa memberi laba lebih besar, atau kapasitas penuh memaksa biaya melonjak. Uji hal itu dengan baris beban tetap dan beban variabel (lihat C02).

## 8.16 Titik Batas: Sampai Seberapa Buruk Masih Aman

Sensitivitas bisa dibalik. Bukan "apa yang terjadi bila hari piutang 60", melainkan "pada angka berapa rencana ini tidak bisa dibiayai lagi". Misal Pak Hasan memperkirakan bank paling banyak memberi pinjaman pendek Rp 75 juta (ilustrasi; cek sendiri dengan pemberi pinjaman). Dari dasar 38,0, ruang yang tersisa 37,0.

```
Hari piutang      : 1 hari = 2,63  -> batas = 50 + 37,0/2,63   = 64,1 hari
Hari persediaan   : 1 hari = 1,76  -> batas = 100 + 37,0/1,76  = 121 hari
Margin kotor      : 1 poin = 9,99  -> batas = 33% - 37,0/9,99  = sekitar 29,3%
```

Angka 9,99 diambil dari tabel sensitivitas (selisih pinjaman pada margin 31% dan 35%, dibagi 4 poin, dihitung dengan angka penuh), sehingga sudah memuat efek margin pada persediaan, utang usaha, dan pajak.

Batas ini berlaku bila hanya satu hal yang memburuk. Dalam kenyataan, hal buruk datang berpasangan: hari piutang 60 dan persediaan 115 bersamaan memberi kira-kira 38,0 + 26,3 + 26,4 = 90,7, sudah di atas batas meskipun masing-masing sendiri masih aman. Itu sebabnya skenario dan titik batas saling melengkapi.

Gunakan titik batas untuk membuat tanda pantau: bila hari piutang melewati, misalnya, 57 hari pada tengah tahun, rapat dan bertindak, jangan menunggu 64.

## 8.17 Membandingkan Proyeksi dengan Kenyataan

Model yang tidak pernah dibandingkan dengan kenyataan tidak pernah belajar. Tiap triwulan, isi tabel selisih. Contoh triwulan pertama (ilustrasi terpisah; rencana dibagi merata untuk penjualan):

| Ukuran | Rencana | Kenyataan | Selisih | Sebab |
|---|---|---|---|---|
| Penjualan triwulan | 240 | 222 | -18 (-7,5%) | Pesanan hotel mundur |
| Margin kotor | 33% | 32% | -1 poin | Harga bahan naik |
| Hari piutang | 50 | 58 | +8 | Dua toko telat |
| Hari persediaan | 100 | 112 | +12 | Produksi tidak diturunkan |

Untuk tiap selisih, tanyakan tiga hal. Apakah karena waktu (akan terkejar) atau permanen? Apakah asumsi yang salah atau pelaksanaan yang kurang? Apa yang diubah: tindakan atau model? Jangan mengubah asumsi hanya supaya hasil tampak sama dengan rencana; simpan versi lama dan beri alasan pada versi baru.

Perhatikan bahwa penjualan yang meleset bukan satu-satunya masalah: hari piutang dan persediaan yang memanjang ikut menekan kas. Bila produksi tidak disesuaikan dengan pesanan yang mundur, bahan dan barang jadi menumpuk tepat saat pembayaran melambat.

## 8.18 Sebelum Menyerahkan Model

Beri waktu lima belas menit untuk memeriksa, atau minta orang lain melakukannya.

1. Semua sel "Cek" bertuliskan OK untuk semua tahun.
2. Asumsi yang paling berpengaruh punya alasan tertulis dan sumber.
3. Hari dan margin dibandingkan dengan sejarah; setiap perbaikan disertai tindakan yang menyebabkannya.
4. Uji ekstrem: penjualan nol kenaikan, penjualan turun tajam. Apakah model masih masuk akal (tidak ada persediaan atau kas negatif)?
5. Skenario pesimis dan rencana cadangan ada.
6. Angka ambil pemilik dan cicilan cocok dengan kesepakatan yang nyata.
7. Tanggal, versi, dan penyusun tertulis.

Uji ekstrem sering memunculkan rumus yang salah dan tidak terlihat pada angka biasa, misalnya pinjaman penyeimbang yang menjadi negatif karena fungsi maksimum lupa dipasang.

## 8.19 Anggaran Kas Bulanan

Proyeksi tahunan menyembunyikan musim. Kas akhir tahun 30 bisa saja melewati bulan dengan kas hampir nol. Anggaran kas bulanan menangkapnya.

Contoh tiga bulan (ilustrasi terpisah). Penjualan diterima 40% di bulan jual dan 60% di bulan berikutnya. Penjualan Desember sebelumnya 90. Kas awal 30, batas minimum 30.

| Rp juta | Januari | Februari | Maret |
|---|---|---|---|
| Penjualan | 70 | 60 | 130 |
| Terima dari bulan ini (40%) | 28 | 24 | 52 |
| Terima dari bulan lalu (60%) | 54 | 42 | 36 |
| Total diterima | 82 | 66 | 88 |
| Bayar pemasok | 50 | 85 | 60 |
| Beban tunai | 15 | 15 | 15 |
| Ambil pemilik dan lain-lain | 0 | 0 | 20 |
| Kas akhir | 47 | 13 | 6 |

Penjualan Maret yang besar tampak bagus, tetapi kas justru terendah pada akhir Maret karena uangnya belum masuk dan bahan sudah dibayar. Februari dan Maret berada di bawah batas 30. Keputusan yang mungkin: tunda ambil pemilik, minta tempo pemasok, minta uang muka pesanan besar, atau siapkan fasilitas jangka pendek **sebelum** Februari.

Urutan yang baik: proyeksi tahunan memeriksa arah, anggaran bulanan (atau mingguan saat genting) memeriksa bertahan hidup.

## 8.20 Contoh Software: Studio Kanvas

Studio Kanvas tidak punya persediaan, tetapi punya pelanggan langganan dan proyek. Pendorongnya berbeda (ilustrasi terpisah).

- Pelanggan awal 20, tambah 4 per bulan, 5% berhenti (dibulatkan ke orang).
- Langganan Rp 1 juta per bulan per pelanggan, dibayar di bulan yang sama.
- Proyek Rp 15 juta ditagih tiap bulan, mulai bulan 1, dibayar dua bulan kemudian.
- Beban tunai Rp 25 juta per bulan.
- Kas awal Rp 25 juta.

| Bulan | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Pelanggan | 23 | 26 | 29 | 32 | 34 | 36 |
| Terima langganan | 23 | 26 | 29 | 32 | 34 | 36 |
| Terima proyek | 0 | 0 | 15 | 15 | 15 | 15 |
| Beban | 25 | 25 | 25 | 25 | 25 | 25 |
| Kas akhir | 23 | 24 | 43 | 65 | 89 | 115 |

Selama enam bulan pendapatan tercatat 180 (langganan) + 90 (proyek) = 270, beban 150, laba 120. Kas hanya naik 90 karena 30 masih berupa piutang proyek.

Perhatikan pelanggan berhenti. Pertumbuhan bersih melambat dari 3 menjadi 2 per bulan karena jumlah yang berhenti membesar mengikuti basis. Model langganan yang lupa menghitung pelanggan berhenti akan sangat optimis. Ketergantungan pada proyek juga perlu diuji: apa yang terjadi bila proyek bulan 3 tidak ada?

Untuk usaha seperti ini, asumsi paling berbahaya biasanya jumlah pelanggan baru dan tingkat berhenti, bukan margin. Pantau keduanya tiap bulan.

## 8.21 Proyeksi Lebih dari Satu Tahun

Tahun kedua memakai neraca akhir tahun pertama sebagai titik awal. Misal X4: penjualan tumbuh 12% menjadi 1.075,2; margin, hari, dan persentase beban sama; penyusutan 23; belanja aset 28; cicilan 10; ambil pemilik 40.

| Pos | X3 | X4 |
|---|---|---|
| Laba bersih | 88,5 | 104,8 |
| Arus kas operasi | 92,0 | 100,4 |
| Piutang | 131,5 | 147,3 |
| Persediaan | 176,2 | 197,4 |
| Utang usaha | 79,3 | 88,8 |
| Pinjaman pendek | 38,0 | 15,6 |
| Ekuitas | 353,5 | 418,2 |
| Total aset | 530,7 | 572,7 |

Bunga X4 = 10% x (38,0 + 60) = 9,8. Kas tetap 30.

Ketidakpastian menumpuk: X4 bergantung pada X3 yang sendiri bergantung pada asumsi. Untuk usaha kecil, satu tahun terperinci ditambah dua tahun kasar sering lebih jujur daripada lima tahun berdesimal. Semakin jauh, semakin lebar rentang skenario yang harus kamu pegang.

## 8.22 Memakai Proyeksi untuk Keputusan

Model baru berguna kalau mengubah sesuatu.

**Berapa yang boleh diambil pemilik?** Dengan hari piutang 50, ambil 35 masih menyisakan pinjaman 38. Tanpa pengambilan, pinjaman hanya sekitar 3. Dengan ambil 15, sekitar 18. Ini bahan pembicaraan: keluarga butuh uang, usaha butuh modal kerja.

**Perlukah menambah pinjaman?** Lihat puncak kebutuhan bulanan, bukan saldo akhir tahun.

**Bolehkah menerima pesanan besar?** Masukkan pesanan itu ke model lengkap dengan bahan, waktu produksi, tempo, dan belanja alat (Kasus 1).

**Target yang dipantau.** Gabungkan kebiasaan menjadi satu rencana: hari piutang 40, hari persediaan 90, ambil pemilik 25. Dalam model, pinjaman pendek menjadi nol dan kas naik ke sekitar 46. Target itu baru bermakna bila ada orang yang bertanggung jawab dan tanggal tinjauan.

Saat bicara dengan bank, tunjukkan asumsi terbuka, skenario pesimis, dan rencana cadangan. Pemberi pinjaman biasanya lebih percaya pada orang yang tahu risiko rencananya daripada pada satu garis naik. Syarat pinjaman, bunga, dan jaminan berbeda antar lembaga; cek yang terbaru.

## 8.23 Pertanyaan yang Sering Muncul

**"Usahaku tidak punya neraca. Bisakah aku tetap membuat model?"** Mulailah dari perkiraan neraca pembuka yang jujur: hitung kas, daftar siapa berutang kepadamu, opname persediaan, daftar alat beserta perkiraan nilai bukunya, dan daftar utang. Ekuitas adalah selisihnya. Catat bagian mana yang perkiraan. Dalam tiga bulan pencatatan tertib, angka itu akan jauh lebih baik. Dasar pencatatannya ada di PRE2.

**"Kenapa kas minimum harus 30?"** Tidak harus. Itu batas internal dalam contoh. Tentukan batasmu dari pengeluaran wajib, keteraturan penerimaan, dan seberapa cepat kamu bisa mendapat dana tambahan. Usaha yang penerimaannya tidak menentu biasanya perlu bantalan lebih tebal daripada yang penjualannya tunai dan rutin.

**"Bolehkah model menunjukkan kas negatif?"** Boleh sebagai alarm. Bila tidak ada pinjaman penyeimbang yang realistis, biarkan kas negatif terlihat, lalu ubah rencananya: tunda belanja, kecilkan pesanan, minta uang muka, atau tambah modal. Menyembunyikannya dengan pinjaman yang tidak akan diberikan hanya menunda masalah.

**"Seberapa rinci model harus dibuat?"** Serinci keputusan yang akan diambil. Bila keputusannya apakah bisa membayar cicilan, anggaran kas bulanan lebih berguna daripada puluhan pos beban. Pecah sebuah pos hanya bila nilainya besar, perilakunya berbeda, atau ada tindakan yang bergantung padanya.

**"Modelku selalu meleset. Apakah masih berguna?"** Ya, selama kamu tahu mengapa meleset dan memperbaikinya. Yang tidak berguna adalah model yang dibuat sekali, ditunjukkan, lalu dilupakan.

## 8.24 Studi Kasus

### Kasus 1: Pesanan besar Pelita Jaya (fiktif)

Sebuah jaringan hotel menawarkan pesanan yang akan menaikkan penjualan X3 menjadi Rp 1.080 juta. Mereka minta tempo sehingga hari piutang menjadi 60. Perlu cetakan baru: belanja aset naik menjadi 60 dan penyusutan menjadi 25. Beban usaha tunai 18,5% penjualan; asumsi lain sama dengan skenario dasar (ilustrasi).

Hasil model: laba bersih 105,6, arus kas operasi 54,0, pinjaman pendek akhir 106,0, kas 30.

Laba naik 17 juta dari skenario dasar, tetapi pinjaman naik 68 juta. Pertanyaan diskusi:

- Apakah bank bisa diharapkan menambah 46 juta di atas saldo sekarang (60 menjadi 106)?
- Apa yang bisa dinegosiasikan dengan hotel untuk mengurangi kebutuhan kas?
- Apa yang terjadi bila hotel telat bayar satu bulan?
- Seberapa besar ketergantungan pada satu pelanggan yang akan tercipta?

### Kasus 2: Studio Kanvas mempekerjakan dua orang (fiktif)

Raka ingin menambah dua pengembang, total gaji Rp 18 juta per bulan tambahan mulai bulan 2, dengan harapan pelanggan baru bertambah menjadi 6 per bulan mulai bulan 4. Sinta khawatir kas akan habis bila pertumbuhan terlambat tiga bulan. Bayu bertanya apakah gaji itu sebaiknya dicatat sebagai aset pengembangan.

Pertanyaan diskusi:

- Susun dua skenario: pertumbuhan tepat waktu dan terlambat tiga bulan. Kapan kas paling rendah?
- Jawab Bayu dengan bab 7: apa dampaknya pada laba, arus kas bebas, dan kejujuran model?
- Ukuran apa yang harus terpenuhi sebelum orang kedua direkrut?

### Kasus 3: Model yang terlalu cantik (fiktif)

Seorang calon mitra menunjukkan proyeksi lima tahun: penjualan naik 60% per tahun, margin naik dari 25% menjadi 45%, dan hari piutang turun dari 75 menjadi 15. Neraca seimbang sempurna.

Pertanyaan diskusi:

- Mengapa neraca seimbang tidak membuktikan asumsinya masuk akal?
- Data apa yang kamu minta untuk menguji tiap asumsi?
- Skenario pesimis seperti apa yang kamu minta mereka tampilkan?

## 8.25 Kesalahan Umum

- **Mengetik angka langsung di neraca** supaya seimbang.
- **Memproyeksikan laba tanpa arus kas.**
- **Lupa bahwa pertumbuhan menyerap kas.**
- **Menganggap pinjaman penyeimbang pasti tersedia.**
- **Menyalin persentase historis** tanpa normalisasi atau alasan.
- **Semua asumsi membaik sekaligus** tanpa rencana yang menyebabkannya.
- **Hanya satu skenario.**
- **Memakai saldo tahunan** untuk usaha musiman.
- **Tidak membandingkan proyeksi dengan kenyataan** sesudahnya.
- **Desimal berlebihan** yang memberi kesan pasti.

## Rangkuman

1. Proyeksi menjawab "bila asumsi ini, maka apa", bukan meramal.
2. Tiga laporan terkunci lewat laba, penyusutan, modal kerja, dan kas.
3. Pendorong menghubungkan sejarah dengan rencana, dan setiap asumsi punya alasan.
4. Urutannya: laba rugi, modal kerja dan aset, ekuitas, arus kas, pinjaman penyeimbang, neraca, pemeriksaan.
5. Neraca seimbang membuktikan rumus tersambung, bukan asumsi benar.
6. Uji mundur, skenario, sensitivitas, dan anggaran bulanan membuat model jujur.
7. Keputusan yang baik memantau asumsi paling peka dan menyiapkan rencana cadangan.

## Glosarium

- **Anggaran kas**: rencana penerimaan dan pengeluaran per periode.
- **Asumsi**: nilai yang dipilih sebagai masukan model.
- **Fasilitas bergulir (revolver)**: pinjaman yang bisa dinaikkan dan diturunkan sesuai kebutuhan.
- **Model tiga laporan**: proyeksi laba rugi, neraca, dan arus kas yang terhubung.
- **Pendorong (driver)**: angka yang menentukan angka lain.
- **Pinjaman penyeimbang (plug)**: pos yang menutup selisih kebutuhan kas.
- **Referensi melingkar**: rumus yang bergantung pada hasilnya sendiri.
- **Sensitivitas**: mengubah satu asumsi untuk melihat dampaknya.
- **Skenario**: kumpulan asumsi yang menceritakan satu keadaan.
- **Uji mundur**: menguji cara proyeksi pada periode yang sudah diketahui.

## Soal Latihan

### A. Konsep

1. Sebutkan tiga kaitan yang menghubungkan laba rugi, neraca, dan arus kas.
2. Mengapa pertumbuhan penjualan bisa menurunkan kas walaupun laba naik?
3. Mengapa neraca yang seimbang tidak membuktikan proyeksi masuk akal?
4. Apa beda skenario dan sensitivitas?
5. Apa arti angka pinjaman penyeimbang yang membesar, dan apa yang harus dilakukan?

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah dalam Rp juta, 365 hari.

Data tahun berjalan: kas 25, piutang 40, persediaan 60, aset tetap neto 100, total aset 225; utang usaha 30, pinjaman pendek 20, pinjaman panjang 40, ekuitas 135.

Asumsi tahun depan: penjualan 400; margin kotor 30%; beban usaha tunai 18%; penyusutan 12; bunga 10% atas utang berbunga awal; pajak 10%; hari piutang 45; hari persediaan 90; hari utang 40; belanja aset 20; cicilan pinjaman panjang 8; ambil pemilik 15; kas minimum 20.

6. Susun laba rugi sampai laba bersih.
7. Hitung piutang, persediaan, utang usaha, aset tetap, dan ekuitas akhir.
8. Hitung arus kas operasi.
9. Tentukan pinjaman pendek dan kas akhir, lalu susun neraca dan buktikan seimbang.
10. Bila hari piutang menjadi 60 dan asumsi lain sama, berapa pinjaman pendek akhir? Jelaskan artinya.

### C. Kasus

11. Gunakan Kasus 1. Tulis rekomendasi kepada Pak Hasan, maksimum 400 kata: terima, tolak, atau terima dengan syarat.
12. Gunakan Kasus 3. Tulis daftar pertanyaan dan tiga asumsi yang kamu tantang pertama, dengan alasannya.

## Tugas Lapangan: Proyeksi Usahamu Dua Belas Bulan

Buat anggaran kas bulanan dua belas bulan untuk satu usaha yang kamu pahami, atau Pelita Jaya versi ilustrasimu. Mulai dari saldo kas nyata (atau contoh yang proporsional), perkirakan penerimaan menurut pola bayar pelanggan, dan pengeluaran menurut jadwal. Tandai bulan dengan kas terendah. Tulis tiga asumsi yang paling kamu ragukan dan cara mengujinya. Simpan, lalu bandingkan dengan kenyataan setiap bulan. Kirim ringkasannya kepada Claude sebagai dosen; angka rahasia boleh diganti contoh yang proporsional.

## Bacaan Lanjutan

- Simon Benninga, *Financial Modeling*.
- Paul Pignataro, *Financial Modeling and Valuation*.
- Stephen Penman, *Financial Statement Analysis and Security Valuation*.
- Krishna Palepu dan Paul Healy, *Business Analysis and Valuation*.
- Karen Berman dan Joe Knight, *Financial Intelligence*.

Bab ini menutup FIN1: kamu sudah berjalan dari memahami bisnis, membaca kesehatannya, mendeteksi masalah, sampai memperkirakan ke depan. Kerjakan ujian FIN1 sesudah mengulang bab yang paling lemah.
