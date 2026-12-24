# Ujian Akhir C05

Statistik & Analitik Bisnis. Total nilai 100. Waktu 3 jam.

Boleh memakai kalkulator atau spreadsheet. Tulis rumus, langkah, dan asumsi. Semua angka dan perusahaan di ujian ini fiktif (angka ilustrasi).

| Bagian | Isi | Nilai | Saran waktu |
|---|---|---|---|
| A | Konsep | 20 | 30 menit |
| B | Hitungan | 30 | 60 menit |
| C | Interpretasi output statistik | 25 | 40 menit |
| D | Mini-analisis dataset dan laporan | 25 | 50 menit |

## Bagian A: Konsep (20 nilai, masing-masing 5)

**A1.** Sebuah usaha hanya melaporkan rata-rata lama pengiriman. Apa yang bisa tersembunyi, dan ringkasan apa yang kamu minta sebagai tambahan?

**A2.** Jelaskan arti p-value dengan bahasamu sendiri, satu hal yang **bukan** artinya, serta beda kesalahan tipe I dan tipe II dengan contoh pemeriksaan mutu.

**A3.** Survei kepuasan yang dikirim hanya kepada pelanggan aktif mendapat 5.000 jawaban. Mengapa jumlah sebesar itu belum menjamin kesimpulan yang benar?

**A4.** Penjualan lilin dan penjualan sirup naik pada bulan yang sama. Jelaskan mengapa ini belum bukti sebab-akibat, dan bagaimana kamu memeriksanya.

## Bagian B: Hitungan (30 nilai, masing-masing 5)

**B1.** Lama pengiriman (hari) delapan pesanan: 4, 5, 5, 6, 7, 7, 8, 14. Hitung mean, median, dan standard deviation sampel. Ukuran pusat mana yang kamu laporkan, dan mengapa?

**B2.** Dari seluruh lilin, 4% cacat. Alat pemeriksa menandai lilin cacat dengan peluang 90% dan menandai lilin baik dengan peluang 5%. Berapa peluang lilin yang ditandai benar-benar cacat? Apa saranmu untuk lilin yang ditandai?

**B3.** (a) Keluhan datang rata-rata 3 per minggu dan dianggap berdistribusi Poisson. Berapa peluang ada 6 keluhan atau lebih dalam seminggu? (b) Berat batang berdistribusi normal dengan rata-rata 50 gram dan SD 1,2 gram. Berapa persen batang di bawah 48 gram?

**B4.** Dari sampel acak 400 lilin, 18 cacat. Hitung confidence interval 95% untuk proporsi cacat (pendekatan normal). Klaim "tingkat cacat kita di bawah 3%": apakah didukung?

**B5.** Penjualan (lusin) Januari sampai Juni: 820, 860, 840, 900, 930, 910. (a) Buat perkiraan April sampai Juni dengan moving average 3 bulan, lalu dengan exponential smoothing (alpha 0,3, perkiraan Januari = 820). (b) Hitung MAE tiap metode untuk April sampai Juni. (c) Perkirakan Juli dengan metode yang galatnya lebih kecil, dan sebutkan satu keterbatasan perbandingan ini.

**B6.** Permintaan musim depan naik (peluang 0,6) atau tidak (0,4). Pesanan bahan besar menghasilkan untung Rp 50 juta bila naik dan rugi Rp 30 juta bila tidak. Pesanan kecil menghasilkan untung Rp 25 juta bila naik dan rugi Rp 5 juta bila tidak. Tidak memesan menghasilkan nol. (a) Hitung EV tiap pilihan. (b) Hitung EVPI. (c) Pada peluang berapa pesanan besar dan kecil bernilai sama?

## Bagian C: Interpretasi Output Statistik (25 nilai)

### C1. Regresi (10 nilai)

Data 52 minggu. Variabel terikat: lusin terjual per minggu. Harga dalam ribu rupiah per lusin, promo bernilai 1 bila ada promosi, iklan dalam juta rupiah per minggu.

| Ukuran | Nilai |
|---|---|
| R-squared | 0,68 |
| Adjusted R-squared | 0,66 |
| Standard error of the estimate | 48 |
| Observasi | 52 |

| Variabel | Koefisien | Standard error | t | p-value |
|---|---|---|---|---|
| Intercept | 1.450 | 210 | 6,90 | < 0,001 |
| Harga | -28,0 | 6,5 | -4,31 | < 0,001 |
| Promo | 65 | 24 | 2,71 | 0,009 |
| Iklan | 4,0 | 3,1 | 1,29 | 0,20 |

a. Tafsirkan koefisien harga dan promo, lengkap dengan satuan.

b. Tafsirkan R-squared dan standard error of the estimate.

c. Perkirakan penjualan untuk harga 30, ada promo, iklan 5.

d. Rekanmu berkata, "Iklan terbukti tidak berpengaruh, hapus anggarannya." Tanggapi.

e. Sebutkan dua hal yang harus diperiksa sebelum memakai model ini untuk menetapkan harga Rp 45 ribu, padahal harga di data berkisar Rp 27 ribu sampai Rp 33 ribu.

### C2. A/B test (8 nilai)

Halaman pendaftaran dibagi acak. Versi A: 2.500 pengunjung, 100 mendaftar. Versi B: 2.500 pengunjung, 135 mendaftar. Output: selisih B dikurangi A = 1,4 poin persentase, z = 2,34, p-value dua arah = 0,019, interval 95% selisih 0,23 sampai 2,57 poin. Sebelum uji, tim menetapkan bahwa perubahan baru layak bila selisihnya minimal 1 poin, karena biaya pemeliharaan versi B.

a. Apa kesimpulan statistiknya?

b. Apa kesimpulan praktisnya, dan keputusan apa yang kamu sarankan?

c. Sebutkan dua hal tentang jalannya eksperimen yang akan kamu periksa.

### C3. Model klasifikasi (7 nilai)

Model penanda pelanggan berisiko berhenti, data uji 500 pelanggan:

| | Benar berhenti | Benar bertahan |
|---|---|---|
| Ditandai | 24 | 56 |
| Tidak ditandai | 16 | 404 |

a. Hitung accuracy, precision, dan recall.

b. Bandingkan dengan baseline "semua bertahan". Apakah model ini tidak berguna?

c. Informasi apa yang dibutuhkan untuk memutuskan apakah model ini layak dipakai?

## Bagian D: Mini-analisis Dataset (25 nilai)

Pemilik usaha lilin fiktif ingin menjadikan promo potongan harga berjalan setiap minggu karena "minggu yang ada promo penjualannya jauh lebih tinggi". Data 16 minggu:

| Minggu | Musim | Promo | Lusin |
|---|---|---|---|
| 1 | biasa | tidak | 400 |
| 2 | biasa | tidak | 420 |
| 3 | biasa | tidak | 390 |
| 4 | biasa | tidak | 410 |
| 5 | biasa | ya | 430 |
| 6 | biasa | tidak | 405 |
| 7 | biasa | ya | 425 |
| 8 | biasa | tidak | 395 |
| 9 | ramai | ya | 610 |
| 10 | ramai | ya | 640 |
| 11 | ramai | tidak | 600 |
| 12 | ramai | ya | 625 |
| 13 | ramai | ya | 655 |
| 14 | ramai | tidak | 590 |
| 15 | ramai | ya | 620 |
| 16 | ramai | ya | 630 |

Margin kontribusi per lusin Rp 8.000 tanpa promo dan Rp 6.000 dengan promo.

Tulis laporan paling panjang 2 halaman untuk pemilik, berisi:

1. Ringkasan data dan satu grafik atau tabel yang jujur.
2. Perbandingan penjualan dengan dan tanpa promo, secara keseluruhan dan per musim.
3. Perhitungan apakah promo menaikkan margin.
4. Apa yang tidak bisa disimpulkan dari data ini.
5. Rancangan uji yang kamu usulkan.
6. Rekomendasi satu paragraf dalam bahasa yang dipahami orang tanpa latar statistik.
