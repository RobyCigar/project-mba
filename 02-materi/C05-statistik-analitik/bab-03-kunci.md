# Kunci Bab 3

Semua angka mengikuti angka ilustrasi di soal. Selisih kecil karena pembulatan tidak masalah.

## Bagian A: Konsep

1. Diskrit berasal dari mencacah, misalnya jumlah lilin retak dalam satu dus (0, 1, 2, dan seterusnya). Kontinu berasal dari mengukur, misalnya berat batang, yang bisa bernilai berapa saja dalam rentang. Untuk yang kontinu, peluang dihitung untuk rentang, bukan satu titik.

2. 521 hanya cukup secara rata-rata (521 x 0,96 sekitar 500). Jumlah batang bagus berayun di sekitar rata-ratanya, sehingga peluang mencapai minimal 500 hanya sekitar 57%. Untuk 95% dibutuhkan 529.

3. n tetap, dua hasil, p sama, percobaan independen. Contoh pelanggaran: suhu turun selama satu jam sehingga batang dari jam itu retak bergerombol. p tidak sama dan hasilnya tidak independen.

4. Untuk Poisson, variansi seharusnya sekitar sama dengan rata-rata. Variansi 20 jauh di atas 5, jadi ada sumber variasi lain. Periksa hari atau musim tertentu, promosi, pelanggan yang memesan sekaligus banyak, dan perubahan laju dari waktu ke waktu. Pisahkan data menurut kelompok itu.

5. Penyimpangan batang yang berat dan ringan saling meniadakan sebagian. Yang dijumlahkan adalah variansi, sehingga SD total = akar 100 x SD = 10 kali, bukan 100 kali. Syaratnya independen.

6. Jawaban bebas. Contoh yang baik: nilai pesanan (miring ke kanan, ada sedikit pesanan sangat besar), lama pembayaran piutang, atau permintaan yang mencampur minggu biasa dan hari raya (dua puncak). Nilai jawaban dari alasannya.

## Bagian B: Hitungan

**B1.** Binomial n = 10, p = 0,08.

```
P(0)          = 0,92^10                 = 43,4%
P(paling banyak 1) = BINOM.DIST(1;10;0,08;TRUE) = 81,2%
P(2 atau lebih)    = 1 - 81,2%          = 18,8%
E(X) = 10 x 0,08 = 0,8
SD   = akar(10 x 0,08 x 0,92) = 0,86
```

**B2.** Poisson λ = 2,5.

```
P(0)               = e^(-2,5)                    = 8,2%
P(paling banyak 2) = POISSON.DIST(2;2,5;TRUE)    = 54,4%
P(5 atau lebih)    = 1 - POISSON.DIST(4;2,5;TRUE) = 10,9%
```

**B3.** Normal µ = 12, σ = 0,5.

```
P(di bawah 11)   : z = -2, sekitar 2,3%
P(antara 11 dan 13) : z = -2 sampai 2, sekitar 95,4%
Waktu untuk 98%  = NORM.INV(0,98;12;0,5) = 13,03 jam
```

Hitungan: z untuk 98% adalah 2,054, sehingga 12 + 2,054 x 0,5 = 13,03 jam.

**B4.** µ = 1.200, σ = 200, z = 1,645.

```
Lead time 1 minggu: 1.200 + 1,645 x 200 = 1.529 batang
Lead time 3 minggu: rata-rata 3.600, SD = 200 x akar 3 = 346
Titik pesan ulang = 3.600 + 1,645 x 346 = 4.170 batang
```

Asumsi: permintaan antarminggu independen dan lead time tetap.

## Bagian C: Kasus

**C1. Dua mesin, satu keputusan.**

| Cara | Rata-rata | SD | Di bawah 48 g | Bahan 20.000 batang |
|---|---|---|---|---|
| A | 50,5 | 1,5 | 4,8% | 1.010 kg |
| B | 49,8 | 0,7 | 0,5% | 996 kg |

B lebih baik di kedua ukuran: batang kurang berat turun dari sekitar 956 menjadi sekitar 101 per bulan, dan bahan hemat sekitar 14 kg per bulan. Keputusan bergantung pada apakah penghematan bahan ditambah berkurangnya keluhan dan lebur ulang menutup biaya peralatan. Informasi yang dibutuhkan: harga alat dan perawatannya, harga bahan dari nota nyata, biaya per batang yang ditolak, pengaruh pada kecepatan produksi, apakah SD 0,7 sudah teruji pada produksi normal dalam waktu cukup lama, apakah data memang kira-kira normal, dan apakah ada batas berat atas. Jawaban yang baik mengusulkan uji coba sebelum membeli.

**C2. Janji respons.** Dengan λ = 4 dan kapasitas 6, peluang tiket melebihi kapasitas 11,1%, sekitar 2,4 dari 22 hari kerja. Ini belum memperhitungkan tunggakan yang terbawa ke hari berikutnya, jadi kenyataannya bisa lebih buruk. Dengan λ = 6, peluang melebihi 6 menjadi 39,4%, sekitar 8,7 hari, dan karena rata-rata sama dengan kapasitas, tunggakan cenderung menumpuk. Janji yang lebih jujur, misalnya: "dibalas dalam satu hari kerja, kasus mendesak di hari yang sama", ditambah rencana khusus masa peluncuran (bantuan sementara, halaman tanya jawab, jalur prioritas). Juga perlu diingat tiket yang masuk menjelang tutup tidak realistis dijawab hari itu.

## Rubrik Singkat Bagian C

| Aspek | Memadai | Kuat |
|---|---|---|
| Hitungan | Peluang dihitung benar | Diterjemahkan ke jumlah batang, kg, atau hari per bulan |
| Asumsi | Menyebut normal atau Poisson | Menjelaskan kapan asumsinya bisa gagal dan cara memeriksanya |
| Keputusan | Memilih satu opsi | Menyebut biaya yang belum diketahui, uji coba, dan syarat untuk mengubah keputusan |

Jawaban C1 yang hanya berkata "pilih B karena cacatnya sedikit" belum lengkap, karena harga peralatan belum ditimbang. Jawaban C2 yang menyarankan menambah orang boleh saja, asal membandingkannya dengan mengubah janji atau mengurangi penyebab tiket.

## Catatan untuk Tugas Lapangan

Yang dinilai: definisi cacat jelas, data diambil tidak memilih-milih, histogram dibuat sebelum memakai normal, kesimpulan membedakan variasi wajar dan yang layak diselidiki, dan perubahan yang diusulkan kecil serta bisa diukur.
