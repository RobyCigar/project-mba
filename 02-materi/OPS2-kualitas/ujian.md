# Ujian Akhir OPS2

Manajemen Kualitas dan Perbaikan Proses. Waktu 3 jam. Total nilai 100. Boleh memakai kalkulator atau spreadsheet. Tulis langkah hitungan. Semua angka adalah **angka ilustrasi terpisah**, dan semua usaha dalam soal fiktif.

## Bagian A: Konsep (30 poin)

Jawab singkat, 3 sampai 6 kalimat per soal. Masing-masing 3 poin.

**A1.** Jelaskan perbedaan biaya pencegahan, penilaian, kegagalan internal, dan kegagalan eksternal, dengan satu contoh untuk setiap jenis.

**A2.** Ubah keluhan "lilinnya cepat habis" menjadi spesifikasi yang bisa diuji. Sebutkan ukuran, batas, dan cara ukurnya.

**A3.** Mengapa check sheet harus mencantumkan jumlah unit yang diperiksa, bukan hanya jumlah cacat?

**A4.** Apa beda variasi wajar dan variasi khusus, dan apa bahayanya memperlakukan yang pertama seperti yang kedua?

**A5.** Mengapa "karyawan kurang teliti" hampir selalu bukan akar masalah?

**A6.** Jelaskan hubungan PDCA dan DMAIC.

**A7.** Sebutkan tujuh pemborosan dalam lean dan beri satu contoh untuk dua di antaranya.

**A8.** Mengapa dalam eksperimen formulasi urutan percobaan diacak dan percobaan diulang?

**A9.** Bandingkan poka-yoke dengan penambahan pemeriksa akhir.

**A10.** Mengapa bonus individu untuk cacat rendah bisa memperburuk mutu?

## Bagian B: Hitungan dan Penerapan (45 poin)

### B1. Biaya kualitas (7 poin)

Data satu bulan: pelatihan Rp 120.000; perawatan timbangan Rp 80.000; upah inspeksi Rp 450.000; kerja ulang Rp 780.000; bahan terbuang Rp 270.000; retur dan ongkos kirim pengganti Rp 900.000. Penjualan Rp 26.000.000.

Hitung total tiap kategori, total biaya kualitas, dan persentasenya terhadap penjualan. Kategori mana yang paling layak diserang dan mengapa?

### B2. Pareto (7 poin)

Cacat sebulan: retak 42, lubang atas 66, warna beda 24, sumbu miring 108, gores 12, label 8, lain-lain 10.

Susun urutan, hitung persentase dan persentase kumulatif, lalu tentukan cacat mana yang menjadi fokus. Sebutkan satu alasan mengapa urutan Pareto boleh tidak diikuti.

### B3. Control chart p (8 poin)

Lima hari, masing-masing 200 batang diperiksa. Unit cacat: 8, 12, 10, 27, 13.

Hitung p-bar, UCL, dan LCL. Apakah ada titik di luar batas? Apa yang kamu lakukan?

### B4. Kapabilitas proses (8 poin)

Spesifikasi berat 78 sampai 82 gram. Proses stabil dengan rata-rata 80,6 gram dan standar deviasi 0,5 gram.

```
Cp  = (USL - LSL) / (6 x sigma)
Cpk = minimum dari (USL - rata-rata) / (3 x sigma) dan (rata-rata - LSL) / (3 x sigma)
```

Hitung Cp dan Cpk. Jelaskan artinya dan satu tindakan pertama. Hitung juga kelebihan bahan per bulan bila produksi 3.000 batang dan target 80 gram, serta nilainya dengan harga bahan Rp 30.000 per kg.

### B5. Stratifikasi (7 poin)

| Penuang dan posisi rak | Dicetak | Cacat |
|---|---:|---:|
| Penuang X, rak atas | 400 | 32 |
| Penuang X, rak bawah | 100 | 2 |
| Penuang Y, rak atas | 100 | 8 |
| Penuang Y, rak bawah | 400 | 8 |

Hitung persentase cacat per penuang, lalu per kombinasi. Apa kesimpulanmu dan uji apa yang kamu lakukan selanjutnya?

### B6. Eksperimen dua faktor (8 poin)

Uji suhu tuang dan lama pendinginan, masing-masing dua tingkat, 100 batang per kombinasi. Jumlah cacat retak:

| | Pendinginan cepat | Pendinginan lambat |
|---|---:|---:|
| Suhu rendah | 12 | 6 |
| Suhu tinggi | 20 | 4 |

Hitung persentase cacat rata-rata untuk tiap tingkat faktor, efek masing-masing faktor, dan jelaskan apakah ada interaksi. Kombinasi mana yang kamu pilih, dan apa yang harus dilakukan sebelum menjadikannya standar?

## Bagian C: Kasus (25 poin)

**Usaha Lilin Nusa** (fiktif) memiliki empat karyawan. Pemilik, Pak Wira, menyimpan takaran pewarna di kepalanya. Anaknya, Ratih, diminta membenahi mutu. Kondisinya:

- Dalam empat minggu, 4.000 batang diproduksi dan 320 cacat (8%). Separuhnya warna beda.
- Toko langganan terbesar mengancam pindah karena warna tidak konsisten.
- Dua pewarna yang mirip disimpan bersebelahan.
- Barang cacat ditaruh di ember di dekat rak barang jadi.
- Jalan bolak-balik mengambil cetakan dan bahan memakan banyak waktu.
- Karyawan pernah dimarahi karena melaporkan kesalahan takaran.

Susun rencana 90 hari yang memuat:

1. Definisi dan cara mengukur masalah utama (5 poin).
2. Cara mencari dan membuktikan akar masalah (5 poin).
3. Perbaikan, termasuk minimal satu poka-yoke, satu perbaikan lean, dan penanganan produk gagal (7 poin).
4. Cara menstandarkan dan memantau, dengan ukuran penjaga (4 poin).
5. Cara melibatkan Pak Wira dan karyawan, termasuk rapat harian dan insentif (4 poin).

Sertakan target angka dan perkiraan hemat per bulan dengan biaya Rp 1.500 per batang cacat.
