# Kunci Bab 1

> Semua angka adalah angka ilustrasi. Untuk soal konsep dan kasus, yang dinilai adalah ketepatan alasan, bukan kesamaan kata.

## Bagian A: Konsep

**1.** Catatan menyimpan apa yang terjadi. Kalkulator menghitung sekali untuk satu pertanyaan. Model memuat hubungan antarangka sehingga asumsi bisa diubah dan akibatnya terlihat.

**2.** Keputusan menentukan keluaran, keluaran menentukan hitungan dan input. Mulai dari data menghasilkan file penuh angka yang belum tentu menjawab apa pun, dan data penting yang belum dicatat tidak ketahuan.

**3.** Boleh untuk konstanta tetap yang jelas artinya, misalnya 12 bulan per tahun. Tidak boleh untuk angka yang bisa berubah, misalnya harga jual atau tarif pajak.

**4.** Nama, nilai, satuan, serta sumber dan tanggal. Tingkat keyakinan adalah tambahan yang baik.

**5.** Semua jenis error diganti nol, sehingga data kosong atau referensi rusak terlihat seperti hasil sah.

**6.** B$2: kolom bergeser saat disalin ke samping, baris tetap 2. $B2: kolom tetap B, baris bergeser saat disalin ke bawah.

**7.** Tiga dari: satu baris satu kejadian, satu kolom satu jenis informasi, judul kolom unik, tanpa baris kosong, merge, atau subtotal, serta tipe data yang benar.

**8.** Rekonsiliasi membandingkan hasil dari dua jalur yang independen, sehingga menangkap kesalahan yang rumusnya tampak benar, termasuk data hilang. Mata mudah melewatkan rentang yang kurang satu baris.

## Bagian B: Hitungan dan penerapan

### B1

Kontribusi = 38.000 - 24.000 = 14.000. Laba = 14.000 x 1.100 - 8.500.000 = **Rp 6.900.000**. Titik impas = 8.500.000 / 14.000 = 607,1, dibulatkan ke atas **608 lusin**.

### B2

Harga = (laba target + biaya tetap) / volume + biaya variabel = (10.000.000 + 8.500.000) / 1.000 + 24.000 = **Rp 42.500 per lusin**.

### B3

```
B3: =$A3*(1-B$2)
```

D5 = 60.000 x (1 - 15%) = **51.000**.

### B4

Tambahan kontribusi = 500 x (30.000 - 24.000) = 3.000.000. Laba = 7.500.000 + 3.000.000 = **Rp 10.500.000**. Yang tidak tertangkap (dua saja cukup): apakah kapasitas cukup tanpa lembur, kapan pembayaran diterima dan kas untuk membeli bahan (500 x 24.000 = 12.000.000 jika semuanya dibayar lebih dulu), apakah pelanggan lama ikut meminta harga 30.000, mutu dan ketepatan kirim pesanan lain.

### B5

Contoh:

```
Kelengkapan : =COUNTIFS(A2:A500,"<>",C2:C500,"")          harus 0
Validitas   : =COUNTIF(D2:D500,"<=0")+COUNTIF(E2:E500,"<=0")   harus 0
Tipe data   : =COUNTA(A2:A500)-COUNT(A2:A500)             harus 0 (tanggal berupa teks)
```

Rekonsiliasi total dengan buku nota atau mutasi bank juga jawaban yang sangat baik.

## Bagian C: Kasus

### C1

Selisih = 45.000.000 - 42.600.000 = **Rp 2.400.000**.

Langkah: (1) simpan salinan file; (2) pastikan definisi "tunai" sama di kedua angka dan periodenya sama; (3) periksa apakah subtotal di tengah data ikut terjumlah, dan apakah rentang tetap memuat semua baris; (4) cari baris dobel dan salah ketik; (5) cocokkan per hari dengan nota untuk mempersempit; (6) periksa arus kas di luar file.

Kemungkinan penyebab: subtotal terhitung dua kali; baris dobel; penjualan tempo diberi label tunai; uang dipakai langsung untuk belanja atau keperluan keluarga tanpa dicatat; diskon atau retur tidak dicatat; transfer belum masuk atau dipotong biaya; salah hitung kas fisik. Jangan menuduh siapa pun sebelum buktinya ada.

Perbaikan: Table tanpa subtotal, data validation untuk cara bayar, buku kas yang mencatat pengeluaran langsung, rekonsiliasi harian atau mingguan dengan status di Output, dan satu orang penanggung jawab.

### C2

Contoh rancangan. Lembar Input: tarif per hari kerja (1.500.000), biaya dasar proyek (5.000.000), tanggal berlaku, sumber. Lembar Data: satu baris per proyek dengan kode, klien, hari kerja, penyesuaian, alasan penyesuaian. Lembar Hitung: harga = hari_kerja x inp_tarif + inp_dasar + penyesuaian. Harga yang sudah disepakati disimpan sebagai nilai agar tidak berubah saat tarif naik. Pengecekan: hari kerja lebih dari nol, penyesuaian wajib beralasan, tidak ada kode proyek dobel, total ringkasan sama dengan total data. Hak ubah: tarif oleh pemilik, data proyek oleh penanggung jawab proyek, rumus oleh satu pemelihara model, perubahan dicatat di Panduan.

## Panduan Tugas Lapangan

Penilaian: kejelasan keputusan (20), pemisahan input, hitung, output (25), pengecekan berfungsi (25), catatan uji oleh orang lain dan perbaikannya (20), kejujuran tentang sumber dan batasan (10).

## Catatan untuk Penilaian Diri

Sebelum mengirim jawaban, periksa tiga hal. Pertama, apakah di soal hitungan kamu menulis rumusnya, bukan hanya hasil akhirnya? Kedua, apakah setiap angka punya satuan? Ketiga, pada soal kasus, apakah kamu memisahkan fakta yang diketahui dari dugaan? Kalau salah satu belum, perbaiki dulu. Tiga kebiasaan itu juga yang membuat modelmu bisa dipercaya orang lain.
