# Kunci Bab 6

> Semua angka adalah angka ilustrasi. Untuk soal terbuka, yang dinilai adalah alasan, prioritas, dan kejelasan tindakan.

## A. Konsep

**A1.** Platform memberi kemampuan, skala, dan kecepatan yang tidak bisa dibangun sendiri oleh tim kecil. Yang berbahaya adalah bergantung tanpa mengetahui titiknya, tanpa menghitung dampaknya, dan tanpa rencana.

**A2.** Persaingan dari pemasok: penyedia masuk ke lapisan yang sama, misalnya platform pesan menambahkan balasan otomatis. Substitusi: kebutuhan dipenuhi lewat cara lain, misalnya pelajar bertanya langsung kepada asisten umum alih-alih berlangganan layanan bantuan belajar (kasus Chegg).

**A3.** Pesaing mendapat penghematan yang sama, sehingga persaingan mendorong harga turun atau fitur bertambah. Keuntungannya bertahan hanya kalau kamu punya keunggulan lain.

**A4.** Peluang adalah taksiran, dan kejadian langka yang mematikan tampak kecil. Atasi dengan kolom "apakah usaha masih hidup", uji beberapa nilai peluang, dan siapkan cadangan untuk risiko yang mematikan.

**A5.** Evaluation set membuat perpindahan model atau penyedia bisa diuji cepat dan objektif. Biaya pindah turun dan keputusan tidak bergantung pada kesan.

## B. Hitungan

**B1.**

```
Input  : 4 x USD 2   = USD 8
Output : 0,5 x USD 8 = USD 4
Biaya AI = USD 12 x 16.000 = Rp 192.000
Margin   = 500.000 - 192.000 - 58.000 = Rp 250.000 (50%)
Laba     = 120 x 250.000 - 20.000.000 = Rp 10.000.000
```

**B2.**

```
Biaya AI = 192.000 x 1,4 = Rp 268.800
Margin   = 500.000 - 268.800 - 58.000 = Rp 173.200
Laba     = 120 x 173.200 - 20.000.000 = Rp 784.000
```

Kenaikan tarif 40% memangkas laba sekitar 92%.

**B3.**

```
Margin minimal = 20.000.000 / 120 = sekitar 166.667
Biaya AI maksimal = 500.000 - 58.000 - 166.667 = sekitar 275.333
Kelipatan = 275.333 / 192.000 = sekitar 1,434
```

Tarif boleh naik sekitar 43%.

**B4.**

```
Sebelum: 0,15 x 80.000.000 = Rp 12.000.000
Sesudah: 0,05 x 80.000.000 = Rp 4.000.000
Penurunan: Rp 8.000.000, di bawah biaya Rp 10.000.000
```

Secara expected loss belum layak. Jawaban bisa berubah kalau kejadian itu mematikan usaha, ada syarat klien atau aturan, peluangnya ternyata di atas sekitar 17,5% (dengan peluang sesudah mitigasi tetap 5%, titik impasnya 0,05 + 10/80 = 0,175), atau mitigasi punya manfaat lain.

**B5.**

```
Biaya AI pelanggan berat = 6 x 192.000 = Rp 1.152.000
Rata-rata = 0,95 x 192.000 + 0,05 x 1.152.000 = Rp 240.000
Margin    = 500.000 - 240.000 - 58.000 = Rp 202.000
Laba      = 120 x 202.000 - 20.000.000 = Rp 4.240.000
```

Hanya 5% pelanggan yang boros menurunkan laba dari Rp 10 juta menjadi Rp 4,24 juta. Pertimbangkan batas pemakaian atau paket bertingkat.

## C. Kasus

**C1.** Contoh jawaban:

| Ketergantungan | Risiko | Mitigasi |
|---|---|---|
| Mesin pencari, 80% pembaca | Perubahan algoritma atau ringkasan AI di halaman hasil mengurangi klik | Bangun newsletter dan kanal milik sendiri |
| Satu penyedia model | Kenaikan tarif atau penghentian versi | Modul perantara dan evaluation set, uji penyedia kedua |
| Ringkasan otomatis | Kesalahan fakta dan masalah hak cipta | Verifikasi manusia, sebut dan tautkan sumber, cek aturan terbaru |

Nilai tambah: menyadari bahwa substitusi juga mengancam, karena pembaca bisa meminta ringkasan sendiri, sehingga media perlu nilai lain seperti liputan asli atau sudut pandang.

**C2.** Rubrik:

- Minggu pertama: mengumpulkan contoh uji dan memeriksa biaya riil, memeriksa tenggat dan syarat di pemberitahuan resmi, menetapkan penanggung jawab, dan mencatat rencana cadangan.
- Tidak tergesa menaikkan harga atau pindah penyedia tanpa data.
- Pesan kepada klien jujur dan spesifik: apa yang berbeda dari fitur bawaan, apa yang sedang diuji, dan kapan akan diberi kabar. Contoh: "Kami sedang membandingkan fitur bawaan aplikasi Bapak/Ibu dengan layanan kami memakai percakapan toko sendiri. Minggu depan kami tunjukkan hasilnya, termasuk kalau untuk sebagian kebutuhan fitur bawaan sudah cukup."
- Nilai tambah: melihat bahwa pertanyaan klien adalah tanda substitusi yang lebih penting daripada kenaikan tarif.

## Ringkasan Arti Hasil

- B1 sampai B3: margin 50% terdengar aman, tetapi bantalan tarifnya hanya sekitar 43% karena biaya tetap cukup besar.
- B4: hitungan menjadi pembuka diskusi, bukan penutup. Periksa dulu apakah risiko itu bisa mematikan usaha.
- B5: harga tetap dengan biaya mengikuti pemakaian perlu dipantau per pelanggan, bukan hanya rata-rata.

## Catatan Penilaian

- Hitungan harus menunjukkan konversi mata uang dan memisahkan biaya variabel dari biaya tetap.
- Setiap mitigasi sebaiknya disertai perkiraan biayanya dan pemicu kapan dipakai.
