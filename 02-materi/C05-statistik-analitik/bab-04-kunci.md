# Kunci Bab 4

Semua angka adalah angka ilustrasi dari soal. Selisih kecil karena pembulatan tidak masalah.

## Bagian A: Konsep

1. Parameter adalah angka sebenarnya di populasi, misalnya proporsi semua pengguna Studio Kanvas yang aktif memakai fitur ekspor. Statistik adalah angka dari sampel, misalnya proporsi dari 100 pengguna yang diperiksa, dipakai untuk memperkirakan parameter.

2. Timbangan yang tidak dinolkan menimbulkan bias: setiap pengukuran meleset ke arah sama. Menambah data hanya mengecilkan sampling error, sehingga kita makin yakin pada angka yang salah. Perbaikannya kalibrasi.

3. Saat populasi terdiri dari kelompok yang sangat berbeda dan ada kelompok kecil yang penting, misalnya eceran, toko, dan grosir. Stratifikasi menjamin grosir terwakili dan biasanya memberi SE lebih kecil.

4. SD menggambarkan sebaran individu. SE menggambarkan sebaran perkiraan (misalnya rata-rata) dari sampel ke sampel. SE rata-rata = s / akar n, mengecil saat n bertambah.

5. Tepat: kalau prosedur diulang berkali-kali, sekitar 95% interval yang terbentuk memuat nilai sebenarnya. Salah: "95% data ada di interval ini". Perbaikan: interval ini tentang rata-rata atau proporsi populasi, bukan sebaran individu.

6. Di antara jawaban yang sah: survivorship (pelanggan yang gagal atau berhenti tidak dihitung), seleksi (yang dilaporkan hanya pelanggan yang cocok), nonrespons, bias waktu (periode musim ramai), pengukuran (definisi "naik penjualan" dan titik awal yang dipilih), dan kepentingan penjual. Kenaikan itu juga belum tentu disebabkan produknya.

## Bagian B: Hitungan

**B1.**

```
SE = 10 / akar 25 = 2 menit
Interval = 42 ± 2,064 x 2 = 37,9 sampai 46,1 menit
```

**B2.** Dalam ribuan rupiah.

```
SE = 160 / akar 64 = 20
Interval = 1.250 ± 1,998 x 20 = 1.210 sampai 1.290
```

Artinya sekitar Rp 1,21 juta sampai Rp 1,29 juta. Interval ini tidak menyatakan rentang nilai pesanan individual, dan tidak mencakup bias pengambilan sampel.

**B3.**

```
p̂ = 45 / 150 = 30%
SE = akar(0,3 x 0,7 / 150) = 3,74%
Interval = 30% ± 7,3% = 22,7% sampai 37,3%
```

**B4.**

```
Rata-rata: (1,96 x 1,2 / 0,2)^2 = 138,3, dibulatkan ke atas 139
Proporsi : 1,96^2 x 0,1 x 0,9 / 0,05^2 = 138,3, dibulatkan ke atas 139
```

**B5.**

```
x̄  = 10 jam
s  = 1,87
SE = 0,84
Interval = 10 ± 2,776 x 0,84 = 7,7 sampai 12,3 jam
```

Interval lebar karena n hanya 5, dan mengandaikan data tidak jauh dari normal.

## Bagian C: Kasus

**C1. Supplier baru.** Masalah: hanya dua dus teratas (sampel kemudahan, bisa disusun supplier atau lebih terlindung dari kerusakan), hanya 10% kiriman, nol temuan tidak berarti nol masalah, hanya satu kiriman pertama (biasanya paling dijaga), dan "baik" tidak didefinisikan. Rancangan yang lebih baik: tulis kriteria terukur (misalnya warna, bau, kebersihan, perilaku leleh, hasil uji cetak dan uji nyala), pilih dus secara acak dari posisi berbeda, tentukan jumlahnya dan aturan terima atau tolak lebih dulu, lalu ulangi pada beberapa kiriman berikutnya. Mulai dengan porsi pesanan kecil supaya risikonya terbatas.

**C2. Rating aplikasi.** Bias seleksi: pop-up hanya muncul pada yang berhasil, sehingga yang gagal tidak pernah ditanya (survivorship). Nonrespons: 90 dari sejumlah yang melihat pop-up, sementara penjawab cenderung yang antusias. Waktu: ditanya saat baru merasa berhasil. Angka 4,7 tidak mewakili 600 pengguna dan tidak membuktikan produk matang. Rancangan yang lebih jujur: ambil sampel acak dari semua pengguna terdaftar, termasuk yang tidak aktif atau berhenti (atau berstrata aktif dan tidak aktif), tanya pada waktu yang tidak bergantung pada keberhasilan, tindak lanjuti yang tidak menjawab, dan ukur juga perilaku seperti persentase yang menyelesaikan proyek pertama. Laporkan jumlah penjawab, tingkat respons, dan cara pengambilan bersama angkanya.

## Rubrik Singkat Bagian C

| Aspek | Memadai | Kuat |
|---|---|---|
| Mengenali bias | Menyebut satu bias | Menjelaskan arah bias, yaitu angkanya cenderung terlalu tinggi atau rendah |
| Rancangan | Mengusulkan sampel lebih besar | Memperbaiki cara memilih, definisi, dan aturan keputusan sebelum data diambil |
| Komunikasi | Melaporkan angka | Melaporkan angka, interval, jumlah penjawab, dan yang belum diketahui |

Jawaban yang hanya menyarankan "perbanyak sampel" belum cukup untuk kedua kasus. Pada C1, memeriksa lebih banyak dus teratas tetap melihat bagian yang sama. Pada C2, mengumpulkan 900 rating dari pop-up yang sama tetap hanya mendengar pengguna yang berhasil. Perbaikannya ada pada siapa yang bisa terpilih, baru kemudian pada jumlahnya.

## Catatan untuk Tugas Lapangan

Yang dinilai: populasi dan definisi tertulis sebelum data diambil, cara memilih tidak bisa dipengaruhi selera pencatat, ukuran sampel punya alasan, interval dihitung benar, keterbatasan diakui jujur, dan keputusan diperiksa pada kedua ujung interval.
