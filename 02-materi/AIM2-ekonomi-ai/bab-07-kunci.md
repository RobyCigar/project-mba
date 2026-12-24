# Kunci Bab 7

> Semua angka adalah angka ilustrasi terpisah. Untuk soal konsep dan kasus, jawabanmu tidak harus sama kata per kata. Yang dinilai adalah alasan dan asumsi yang terbuka.

## Bagian A: Konsep

**1.** "Pakai AI untuk admin" hanya arah. Contoh use case: "Admin menerima ringkasan pesanan terstruktur dari pesan pelanggan, memeriksanya, lalu memasukkannya ke daftar pesanan. Target: menit per pesanan turun dari angka baseline tanpa menambah salah kirim." Harus ada pemakai, tugas, input, output, dan ukuran.

**2.** Satu jabatan berisi banyak tugas dengan volume, variasi, dan risiko berbeda. AI bisa cocok untuk satu tugas dan tidak untuk yang lain. Menganalisis jabatan juga cenderung membuat percakapan menjadi soal mengganti orang.

**3.** Kalau pemeriksaan selama pengerjaan manual, penghematan hilang. Kalau hasil tidak bisa diperiksa, kesalahan lolos tanpa diketahui dan mutu tidak bisa diukur di pilot.

**4.** Gaji tetap dibayar. Jam bebas baru bernilai kalau dipakai untuk pekerjaan bernilai, menghindari rekrutmen, mengurangi lembur, atau mempercepat hal yang berdampak ke pendapatan.

**5.** Contoh: menghitung total nota dan diskon berdasarkan tarif tetap. Aturannya jelas, hasil harus sama setiap kali, mudah diuji, dan biayanya hampir tidak naik saat volume naik.

**6.** Prototype menguji kemungkinan teknis. Pilot menguji nilai dan keamanan di kerja nyata dengan lingkup terbatas. Rollout menerapkan luas setelah pilot lolos.

**7.** Supaya garis lulus tidak digeser setelah melihat hasil, terutama karena bias sunk cost dan antusiasme. Kriteria berhenti juga melindungi pelanggan.

## Bagian B: Hitungan

### B1

```
Baseline = 800 x 9 / 60 = 120 jam x 45.000 = 5.400.000
Waktu baru = 800 x 3 / 60 = 40 jam x 45.000 = 1.800.000
Penghematan = 5.400.000 - 1.800.000 - 900.000 = 2.700.000
Payback = 9.000.000 / 2.700.000 = 3,3 bulan
ROI 12 bulan = (32.400.000 - 9.000.000) / 9.000.000 = 260%
```

### B2

```
Waktu bebas bernilai = 3.600.000 x 60% = 2.160.000
Penghematan nyata = 2.160.000 - 900.000 = 1.260.000
Payback = 9.000.000 / 1.260.000 = 7,1 bulan
```

### B3

```
Anggaran waktu manusia = 5.400.000 - 900.000 = 4.500.000 = 100 jam = 6.000 menit
Titik impas = 6.000 / 800 = 7,5 menit
```

### B4

```
Rata-rata = 0,6 x 2 + 0,3 x 6 + 0,1 x 12 = 4,2 menit
Waktu = 800 x 4,2 / 60 = 56 jam = 2.520.000
Penghematan = 5.400.000 - 2.520.000 - 900.000 = 1.980.000
Payback = 9.000.000 / 1.980.000 = 4,5 bulan
```

### B5

```
X = 0,30x4 + 0,20x5 + 0,15x3 + 0,15x5 + 0,20x4 = 1,20+1,00+0,45+0,75+0,80 = 4,20
Y = 0,30x5 + 0,20x3 + 0,15x2 + 0,15x2 + 0,20x2 = 1,50+0,60+0,30+0,30+0,40 = 3,10
```

Dahulukan X. Y bernilai lebih tinggi, tetapi datanya lemah, hasilnya sulit diperiksa, dan risikonya besar. Y bisa ditinjau lagi setelah data dan cara memeriksanya diperbaiki.

## Bagian C: Kasus

### C1

Poin penting:

- **Risiko.** Chatbot publik bisa menyebut harga atau tenggat yang salah dan mengikat harapan calon klien, bahkan berpotensi menimbulkan tanggung jawab (cek aturan terbaru). Informasi internal juga bisa bocor.
- **Volume.** 40 percakapan per bulan terlalu kecil. Kalau tiap percakapan menghemat 15 menit, hanya 10 jam, sementara penyiapan dan pemeliharaan bisa lebih mahal. Nilai potensial justru pada prospek yang dijawab cepat, jadi ukur apakah prospek hilang karena respons lambat.
- **Alternatif.** Halaman FAQ, formulir kebutuhan proyek, balasan otomatis dengan jadwal konsultasi, atau draf internal yang diperiksa manusia.
- **Pilot kalau tetap dicoba.** Hanya pertanyaan umum dari basis pengetahuan yang disetujui, tanpa menyebut harga atau tenggat, ada jalur ke manusia, semua percakapan ditinjau, kriteria berhenti jika ada informasi komitmen yang salah.

### C2

Kriteria lanjut tidak tercapai, tetapi selisihnya kecil dan tidak ada kesalahan kritis. Rekomendasi yang wajar: jangan rollout penuh, lakukan satu putaran perbaikan (misalnya perbaiki basis pengetahuan untuk kategori yang paling sering dibuang) dengan tenggat dan kriteria yang sama, selama 2 sampai 4 minggu. Cek data minggu pertama terpisah. Rp 8 juta adalah sunk cost dan tidak boleh jadi alasan. Hitung juga: dengan asumsi 600 tiket dan 7,8 menit, waktu manusia 78 jam = Rp 4.680.000, total biaya Rp 6.080.000, penghematan Rp 1.120.000, payback dari Rp 10.000.000 sekitar 8,9 bulan. Masih positif, sehingga keputusan "lanjut terbatas" bisa dipertahankan asal ditulis alasannya dan tidak diam-diam mengubah target.

## Rubrik Tugas Lapangan

| Aspek | Bobot |
|---|---|
| Inventaris tugas lengkap dan sumber angka jelas | 25 |
| Pengukuran nyata minimal 20 kasus | 15 |
| Saringan dengan alasan | 15 |
| Hitungan lengkap, skenario, titik impas, opsi tanpa AI | 30 |
| Rencana pilot dengan kriteria dan pemilik | 15 |
