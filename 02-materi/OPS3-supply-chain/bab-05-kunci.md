# Kunci Bab 5

Jawaban berikut adalah acuan. Untuk soal terbuka, alasan yang logis lebih penting daripada kesamaan kata.

## Konsep

**K1.** ABC bertujuan membagi perhatian menurut besarnya uang yang mengalir lewat sebuah barang. Stok hari ini hanya potret sesaat: barang yang baru dikirim pemasok tampak besar, dan barang penting yang hampir habis tampak kecil.

**K2.** Contoh: sumbu khusus gelas. Nilainya kurang dari 1%, tetapi kalau habis lini lilin gelas berhenti, lead time bisa panjang, dan belum ada pengganti. Ia perlu safety stock dan hitung sering. Contoh lain diterima bila alasannya menyangkut dampak kehabisan, waktu pengganti, atau ketersediaan pemasok.

**K3.** Stock opname menghitung semua barang pada satu waktu; dipakai untuk saldo awal, penutupan periode, atau saat catatan sangat diragukan. Cycle counting menghitung sebagian bergiliran sepanjang tahun; dipakai untuk menjaga akurasi dan menemukan penyebab selisih lebih cepat tanpa menghentikan kerja.

**K4.** Penghitung yang tahu angka catatan cenderung menyesuaikan hitungannya, sering tanpa sadar, misalnya berhenti menghitung saat angka sudah "cocok". Hitung buta menghasilkan bukti yang independen.

**K5.** Keduanya kesalahan yang berbeda dengan akibat berbeda: kelebihan catatan menyebabkan kehabisan bahan, kekurangan catatan menyebabkan pembelian berlebih. Menjumlahkan keduanya bisa menghasilkan nol padahal dua barang sama-sama salah.

## Hitungan dan penerapan

**H1.** Total Rp 100.000.000.

| Barang | Nilai (Rp) | Persen | Kumulatif | Kelas |
|---|---|---|---|---|
| P | 60.000.000 | 60% | 60% | A |
| R | 20.000.000 | 20% | 80% | A |
| Q | 8.000.000 | 8% | 88% | B |
| T | 6.000.000 | 6% | 94% | B |
| U | 4.000.000 | 4% | 98% | C |
| S | 2.000.000 | 2% | 100% | C |

**H2.**

```
Rata-rata = (100 + 140 + 60 + 100) / 4 = 100
Simpangan = 0, 40, -40, 0
Varians   = (0 + 1.600 + 1.600 + 0) / 4 = 800
Std dev   = akar 800 = 28,3
CV        = 28,3 / 100 = 0,28
```

CV 0,28 berada di antara 0,25 dan 0,75, jadi kelas Y. Catatan: empat data terlalu sedikit untuk kesimpulan yang kuat.

**H3.**

```
Saldo buku awal      = 8.000 + 10.000 - 12.000 = 6.000
Saldo terkoreksi     = 6.000 - 500 = 5.500
Selisih              = 5.400 - 5.500 = -100 buah
Persen selisih       = 100 / 5.500 = 1,8%
Nilai selisih        = 100 x 110 = Rp 11.000
```

Dengan toleransi 3% untuk kelas B, barang ini lolos; dengan toleransi 1% untuk barang kritis, tidak lolos. Penilaian bergantung pada kelas yang ditetapkan.

**H4.**

```
A = 5 x 12  = 60
B = 12 x 4  = 48
C = 30 x 1  = 30
Total       = 138 hitungan per tahun
Per minggu  = 138 / 50 = 2,76, sekitar 3 barang
```

**H5.** 90 / 600 x 365 = 54,75 hari, sekitar 55 hari. Apakah itu terlalu banyak bergantung pada lead time, jumlah pesan minimum, dan safety stock.

## Kasus

**KS1.** Dua penjelasan yang mungkin:

- **Salah kode atau salah catat barang.** Karung stearin dicatat sebagai parafin saat diterima, atau sebaliknya saat dipakai. Periksa surat jalan, lembar batch, dan isi karung di rak. Petunjuk kuat: jumlah selisih sama dengan kelipatan isi karung.
- **Takaran nyata berbeda dari resep.** Stearin dipakai lebih banyak dan parafin lebih sedikit daripada tercatat, karena catatan pemakaian diturunkan dari resep, bukan ditimbang. Timbang bahan pada beberapa batch dan bandingkan.

Jawaban lain yang masuk akal: label rak tertukar, atau penghitung salah mengenali karung. Cara memeriksanya harus disebut. Penyesuaian baru dilakukan setelah penelusuran.

**KS2.** Unsur jawaban yang baik:

- Akui keahliannya dan tanyakan dulu bagaimana ia tahu kapan bahan harus dibeli.
- Jelaskan tujuan: pengetahuan itu perlu bisa dipakai saat ia tidak ada, dan penerus perlu belajar darinya. Hindari kesan memeriksa.
- Ringankan: lembar di dekat tempat kerja (tidak dekat api), cukup mencatat jumlah karung dan paraf, sistem dua wadah untuk barang kecil, hanya barang A yang wajib tiap gerak.
- Coba dua minggu untuk sedikit barang, lalu bahas hasilnya bersama.
- Beri peran: ia yang menentukan kekritisan barang.
- Minta Pak Hasan sebagai pemilik ikut menyepakati aturan, dan jangan memaksakannya sendirian.

## Catatan studi kasus aplikasi stok

1. Software bisa membedakan kode per ukuran, menyediakan jenis transaksi rusak dan sampel, serta mencatat riwayat. Kebiasaan kerja menentukan apakah setiap gerak benar-benar dicatat dan apakah saldo awal dihitung.
2. Pertanyaan yang seharusnya diajukan: bagaimana barang keluar saat ini, siapa mencatat, kapan opname terakhir, barang apa yang bervariasi ukuran, dan siapa yang bertanggung jawab atas data.
3. Jelaskan bahwa sistem apa pun butuh saldo awal yang benar. Opname ulang adalah bagian dari pemasangan yang seharusnya, dan Studio Kanvas sebaiknya jujur mengakui bahwa langkah itu terlewat.

## Rubrik tugas lapangan

| Aspek | Bobot | Kriteria baik |
|---|---|---|
| Daftar barang dan satuan | 20% | Tidak ada kode ganda, konversi diuji |
| Pelaksanaan opname | 20% | Cut-off jelas, hitung buta, ada label |
| Rekonsiliasi | 25% | Sebab diperiksa sebelum disesuaikan |
| ABC dan aturan kerja | 20% | Ada kekritisan dan aturan per kelas |
| Refleksi dan perbaikan | 15% | Satu perubahan proses nyata, tanpa menyalahkan orang |
