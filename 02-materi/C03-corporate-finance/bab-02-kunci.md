# Kunci Bab 2

Semua angka adalah ilustrasi. Selisih kecil karena pembulatan bisa diterima.

## Bagian A: Konsep

**1.** Tiap pembayaran datang satu periode lebih awal sehingga didiskontokan satu periode lebih sedikit. PV-nya (1 + r) kali anuitas biasa (berlaku jika r positif).

**2.** Saat r sama dengan atau lebih kecil dari g. Juga tidak pantas dipakai jika pertumbuhan tinggi hanya bersifat sementara.

**3.** Bunga dihitung dari pokok awal, padahal pokok terus berkurang. Peminjam membayar bunga atas uang yang sudah dikembalikan.

**4.** Nominal: angka tahunan tanpa penggandaan. Efektif: pertumbuhan sebenarnya setahun setelah penggandaan. Riil: setelah dikoreksi inflasi.

## Bagian B: Hitungan

**5.**

```
PV = 2.000.000 x [1 - 1,01^(-36)] / 0,01 = sekitar 60.215.000
FV = 2.000.000 x [1,01^36 - 1] / 0,01    = sekitar 86.154.000
```

**6.**

```
C = 100.000.000 / [(1,005^36 - 1) / 0,005] = sekitar 2.542.200 per bulan
```

**7.**

```
Nilai di akhir bulan ke-3 = 3.000.000 x 11,2551 = 33.765.000
PV hari ini = 33.765.000 / 1,01^3               = sekitar 32.772.000
```

**8.**

```
g = 3%: 50.000.000 / (0,15 - 0,03) = sekitar 416.667.000
g = 6%: 50.000.000 / (0,15 - 0,06) = sekitar 555.556.000
```

**9.**

```
Cicilan = 24.000.000 / 10,9075               = sekitar 2.200.320
Bunga bulan 1 = 1,5% x 24.000.000            = 360.000
Sisa setelah 6 bulan = PV 6 cicilan tersisa  = sekitar 12.536.000
```

**10.**

```
Cicilan flat = 24.000.000 x (1 + 0,9% x 12) / 12 = 2.216.000
=RATE(12; -2216000; 24000000)  ->  sekitar 1,61% per bulan
EAR flat  = sekitar 21,2%
EAR 1,5%  = 1,015^12 - 1 = sekitar 19,6%
```

Pinjaman 1,5% atas sisa pokok lebih murah, dengan asumsi tidak ada biaya lain.

**11.**

```
Biaya per 38 hari = 3/97 = 3,09%
EAR = (1 + 3/97)^(365/38) - 1 = sekitar 34,0%
```

Periodenya 45 - 7 = 38 hari.

## Bagian C: Kasus

**12.**

```
PV bulanan = 1.150.000 x 20,0304 x 1,015 = sekitar 23.380.000
PV di muka = 24.000.000
```

Bulanan lebih murah sekitar Rp 620 ribu dalam nilai sekarang. Titik imbang biaya uang sekitar 1,26% per bulan. Faktor lain: kemungkinan pindah atau berhenti sebelum dua tahun, risiko sewa naik kalau bulanan, pengembalian uang muka jika pemilik gudang bermasalah, kondisi kas, dan isi perjanjian.

**13.** Rumus C1 / (r - g) tidak berlaku karena g (20%) lebih besar dari r (18%). Pertumbuhan 20% selamanya juga tidak realistis. Cara dua tahap, dengan Rp 200 juta sebagai arus kas tahun pertama:

| Tahun | Arus kas (juta) |
|---|---|
| 1 | 200,00 |
| 2 | 240,00 |
| 3 | 288,00 |
| 4 | 345,60 |
| 5 | 414,72 |

```
PV tahun 1-5 pada 18%                        = sekitar 876,7 juta
Nilai di tahun 5 = 414,72 x 1,03 / (0,18 - 0,03) = 2.847,7 juta
PV nilai itu     = 2.847,7 / 1,18^5          = sekitar 1.244,8 juta
Total                                        = sekitar 2,12 miliar
```

Lebih dari separuh nilai berasal dari masa setelah tahun ke-5, jadi asumsinya perlu diuji. Juga periksa apakah "menghasilkan Rp 200 juta" itu arus kas bersih atau pendapatan. Kalau pendapatan, nilainya jauh lebih rendah. Jawaban baik menambahkan skenario pertumbuhan lebih rendah dan kemungkinan produk gagal.

## Catatan Penilaian

- Periksa garis waktu lebih dulu. Sebagian besar salah jawab berasal dari periode yang tidak cocok atau titik waktu yang keliru.
- Soal 5 sampai 11: jawaban spreadsheet diterima asalkan rumus dan argumennya dituliskan. Nilai penuh memerlukan satu kalimat arti angka tersebut.
- Soal 7: kesalahan umum adalah mendiskontokan 4 periode, bukan 3. Nilai anuitas sudah berada satu periode sebelum pembayaran pertama.
- Soal 10: membandingkan 0,9% dengan 1,5% secara langsung adalah kesalahan, walaupun kesimpulan akhirnya kebetulan bisa saja benar.
- Soal 11: kesalahan umum adalah memakai 45 hari sebagai lama pinjaman, atau memakai 3% sebagai ganti 3/97.
- Soal 12: jika memakai anuitas biasa (lupa dikali 1,015), PV menjadi sekitar 23.035.000. Kesimpulannya sama, tetapi caranya kurang tepat.
- Soal 13: nilai tertinggi untuk jawaban yang mempertanyakan asumsi, bukan hanya menghitung dua tahap.

## Tugas Lapangan (rubrik)

- Daftar kewajiban lengkap dengan uang bersih dan jadwal: 30%.
- EAR dihitung benar dan diurutkan: 30%.
- Tabel amortisasi cocok, atau selisihnya dijelaskan: 20%.
- Rekomendasi yang mempertimbangkan kas, bukan hanya bunga: 20%.
