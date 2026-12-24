# Kunci Bab 2

> Semua angka ilustrasi terpisah. Untuk soal konsep dan kasus, yang dinilai adalah ketepatan alasan.

## Bagian A: Konsep

**1.** Chip (prosesor), cloud (komputasi sewaan), model (foundation model lewat API atau bobot), tooling (alat bangun, uji, pantau), aplikasi (produk untuk pengguna), jasa (konsultasi, implementasi, pelatihan).

**2.** Biayanya sebagian besar tetap. Kapasitas menganggur tidak menghasilkan pendapatan tetapi tetap disusutkan, sehingga biaya per jam terpakai naik.

**3.** API: penyedia mengurus operasi, pembeli bergantung pada harga dan ketentuannya. Open weight: pembeli menanggung komputasi, pemasangan, keamanan, pembaruan, dan mutu, serta harus membaca lisensinya.

**4.** Produk dianggap setara sehingga pembeli memilih berdasarkan harga. Tiap tugas punya ambang "cukup baik" berbeda, sehingga tugas sederhana bisa setara di banyak model sedangkan tugas sulit belum.

**5.** Ada biaya variabel yang naik tiap pemakaian (model, komputasi, pemeriksaan manusia). Pengguna berat bisa mahal.

**6.** Margin persen adalah laba dibagi penjualan. Imbal hasil atas modal adalah laba dibagi modal yang ditanam. Margin tinggi dengan modal raksasa bisa berimbal hasil rendah.

**7.** Kalau tertanam dalam alur kerja, memegang data yang relevan, menjamin mutu untuk konteks tertentu, atau punya distribusi yang sulit ditiru.

**8.** Kelangkaan, kemudahan ditiru, biaya pindah, konsentrasi lawan transaksi, kedekatan dengan pekerjaan pelanggan.

## Bagian B: Hitungan

### B1

Pemakaian 40%: 288 jam x Rp 200.000 = Rp 57.600.000. Laba = **rugi Rp 2.400.000**. Pemakaian 70%: 504 jam x Rp 200.000 = Rp 100.800.000. Laba = **Rp 40.800.000**. Impas: 60.000.000 / 200.000 = 300 jam, yaitu 300 / 720 = **41,7%**. Biaya variabel diabaikan.

### B2

| Lapisan | Menerima | Membayar | Nilai tambah |
|---|---|---|---|
| Aplikasi | 6.000.000 | 1.200.000 | 4.800.000 |
| Model | 900.000 | 500.000 | 400.000 |
| Cloud | 800.000 | 400.000 | 400.000 |
| Chip | 400.000 | 100.000 | 300.000 |
| Produksi chip | 100.000 | - | 100.000 |
| Jumlah | | | **6.000.000** |

Cloud menerima Rp 300.000 dari aplikasi dan Rp 500.000 dari penyedia model.

### B3

Biaya langsung = 900.000 + 300.000 + 1.800.000 = Rp 3.000.000. Margin kotor **Rp 3.000.000 (50%)**. Model turun 50%: biaya Rp 2.550.000, margin Rp 3.450.000 (**57,5%**). Jam turun 30%: tenaga Rp 1.260.000, biaya Rp 2.460.000, margin Rp 3.540.000 (**59%**). Pengurangan jam lebih berdampak (hemat Rp 540.000 dibanding Rp 450.000).

### B4

X: 80 / 640 = **12,5%**. Y: 36 / 120 = **30%**. Perlu juga: daya tahan laba, risiko, arus kas dan waktunya, apakah bisa diperbesar dengan imbal hasil yang sama, dan jam pemilik yang dipakai.

### B5

15 klien: pendapatan Rp 9.000.000, biaya langsung Rp 2.250.000, sisa Rp 6.750.000, dikurangi dukungan Rp 3.000.000 = **Rp 3.750.000**. Modal waktu Rp 30.000.000, balik modal **8 bulan**. Delapan klien: pendapatan Rp 4.800.000, biaya Rp 1.200.000, sisa Rp 3.600.000, dikurangi Rp 3.000.000 = Rp 600.000. Balik modal **50 bulan**, dengan asumsi jam dukungan tetap 30. Jumlah klien jauh lebih menentukan daripada tampilan produk. Keduanya menganggap semua klien ada sejak bulan pertama.

### B6

Jawaban bebas. Nilai baik bila: semua lapisan yang relevan tercantum, pemasok kritis disertai alasan sulit diganti, skenario spesifik (misalnya harga, fitur bundel, penutupan layanan) dengan dampak angka dan tindakan.

## Bagian C: Kasus

**C1.** Yang dibutuhkan: data berkualitas dengan hak pakai yang jelas, komputasi, keahlian, evaluasi, dan perawatan berkelanjutan, serta alasan mengapa model sendiri lebih baik daripada model yang tersedia. Bertahap: prompt dan retrieval pada model yang ada, kumpulkan data dan set uji, fine-tuning model kecil hanya untuk tugas yang gagal, baru pertimbangkan lebih jauh. Bukti yang mengubah pikiran: model yang tersedia tidak mencapai target mutu pada set uji, volume cukup besar sehingga biaya per tugas lebih murah, ada data eksklusif, dan ada pelanggan yang bersedia membayar. Nilai tambah: menilai klaim "lebih bernilai" dengan menanyakan arus kas dan imbal hasil.

**C2.** Contoh rencana: 30 hari pertama wawancarai 8 sampai 10 klien, termasuk yang paling aktif dan yang jarang memakai, tanyakan apa yang dilakukan setelah rapat, apakah fitur bawaan cukup, dan apa yang membuat mereka tetap membayar. Ukur retensi, pemakaian, dan pendapatan berisiko. Hari 31 sampai 60: uji pendalaman pada satu segmen (misalnya tindak lanjut yang tersambung ke sistem klien atau istilah industri). Hari 61 sampai 90: putuskan fokus ke segmen itu, ubah menjadi jasa integrasi, atau tutup bertahap dengan pemberitahuan dan bantuan migrasi data. Tetapkan ambang sebelumnya, misalnya sekurangnya separuh klien segmen sasaran memperpanjang dengan harga sama. Hindari perang harga dengan fitur gratis.

## Studi Kasus: Catatan Singkat

1. Koperasi: aplikasi dan jasa di atas model yang ada (usulan awalnya di lapisan model). Klinik: aplikasi. Produsen makanan: jasa.
2. Terdengar canggih dan memberi rasa memiliki, tetapi anggaran, data, dan perawatan tidak sepadan.
3. Contoh: lingkup melebar melewati 120 jam, data pelanggan sensitif, adopsi karyawan rendah, ketergantungan klien pada studio.
4. Masalah yang nyata dan berulang, cabang mau membayar lebih dari biaya melayani termasuk jam pemeriksaan, data kesehatan ditangani sesuai aturan terbaru, dan ada alasan klien tidak cukup memakai fitur sistem yang sudah ada.
