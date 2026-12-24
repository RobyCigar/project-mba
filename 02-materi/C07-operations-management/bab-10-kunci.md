# Kunci Bab 10

## A. Konsep

1. Tiga dari: tidak berwujud, tidak bisa disimpan, pelanggan ikut terlibat, bervariasi. Akibatnya kapasitas harus dicocokkan dengan permintaan dan antrian tidak bisa diganti dengan stok.
2. Kedatangan dan lama pelayanan tidak seragam. Permintaan yang datang berkelompok menumpuk, dan kapasitas yang menganggur sebelumnya tidak bisa disimpan.
3. Tarik: pekerjaan baru masuk hanya bila ada kapasitas. Dorong: pekerjaan dimasukkan menurut jadwal atau permintaan tanpa melihat kesanggupan hilir.
4. Ketika kolom penuh, orang tidak bisa menghindar dengan memulai hal baru, sehingga penyebab macet harus dibereskan.
5. Delivery: selalu siap rilis, rilis menunggu persetujuan. Deployment: rilis otomatis ke produksi.
6. Batch kecil dan otomasi pengujian membuat rilis lebih sering sekaligus lebih mudah ditelusuri dan dibatalkan.
7. Hilangkan, sederhanakan, standarkan, lalu otomatiskan.

## B. Hitungan dan Penerapan

**B1.**

```
rho = 9/12 = 0,75
L   = 9/(12-9) = 3
Lq  = 0,75^2/0,25 = 2,25
W   = 1/3 hari = 2,67 jam
Wq  = 0,75/3 = 0,25 hari = 2 jam
```

**B2.** W = 1/(12-11) = 1 hari = 8 jam, tiga kali lipat, padahal permintaan hanya naik 22%. Utilisasi 91,7%.

**B3.** Lead time = 18/6 = 3 minggu. WIP untuk 1,5 minggu = 1,5 x 6 = 9 kartu.

**B4.** Rata-rata cycle time = (5+7+12+8)/4 = 8 hari. Flow efficiency = (1+2+2+1)/32 = 6/32 = 18,75%.

**B5.** Change failure rate = 4/25 = 16%. Gangguan yang boleh = 0,5% x 43.200 = 216 menit.

**B6.**

```
Manual per bulan = 45 x 20 / 60 = 15 jam
Hemat bersih     = 15 - 3 = 12 jam
Balik modal      = 36 / 12 = 3 bulan
```

**Cara membaca hasil hitungan.** Pada B1 dan B2, pesan utamanya adalah nonlinearitas. Tambahan dua permintaan per hari mengubah layanan "selesai dalam sepertiga hari" menjadi "selesai besok". Jawaban yang hanya berisi angka tanpa menyebut hal ini belum lengkap. Pada B3, penurunan WIP hanya memendekkan lead time bila throughput benar-benar tetap; kalau throughput ikut turun karena orang menunggu tanpa membantu kartu yang macet, hasilnya lebih kecil. Pada B4, angka 18,75% menunjukkan sasaran perbaikan adalah waktu tunggu. Pada B5, ketersediaan 99,5% berarti gangguan 216 menit per bulan masih memenuhi janji, tetapi satu insiden sehari penuh sudah melanggarnya. Pada B6, tanyakan dulu apakah tugas itu bisa dihapus, dan apakah aturannya akan stabil selama minimal tiga bulan.

## C. Kasus

**C1.** Jawaban yang baik: akui permintaan, tunjukkan kapasitas dengan data, minta klien mengurutkan lima pekerjaan, janjikan dua yang teratas dengan tanggal, beri perkiraan untuk tiga sisanya, dan tawarkan pilihan (lingkup dikecilkan, bantuan luar dengan biaya, atau tenggat digeser). Aturan: WIP limit dua, satu jalur genting dengan definisi tertulis, setiap tambahan menggeser yang lain dengan persetujuan klien. Menyanggupi semua lalu terlambat dinilai rendah.

**C2.** Contoh kolom: Pesanan masuk, Dikonfirmasi (stok dan tanggal dicek), Dijadwalkan, Produksi (maks 2 batch), Periksa dan kemas (maks 2), Siap kirim, Selesai. Aturan: semua pesanan dari jalur apa pun ditulis pada kartu saat itu juga; kartu berisi nama, jumlah, warna, tanggal janji; pindah ke Dijadwalkan hanya setelah bahan tersedia; pindah ke Siap kirim hanya setelah lolos cek mutu. Satu orang bertanggung jawab memeriksa papan tiap pagi. Angka WIP boleh berbeda asalkan ada alasan kapasitas, misalnya jumlah cetakan.

## Catatan Penilaian

Tugas lapangan dinilai dari: data tanggal nyata, WIP limit yang benar-benar dipatuhi, hitungan Little's Law dengan satuan konsisten, dan kesimpulan yang tidak melebihi data dua minggu. Studi kasus: dampak terbesar masuk akal dikaitkan dengan penurunan WIP, dengan catatan bahwa pembagian tinjauan juga melonggarkan bottleneck. Untuk klien yang menolak antri, jawaban baik menawarkan kelas layanan berbayar dengan kapasitas yang disisihkan, bukan menyela semua pekerjaan tanpa batas.

Kesalahan yang sering muncul: menghitung Little's Law dengan WIP dalam kartu tetapi throughput per hari lalu membaca hasilnya sebagai minggu, memasukkan pekerjaan yang dibatalkan sebagai selesai, dan memakai rata-rata sebagai janji kepada klien padahal banyak pekerjaan bisa lebih lama daripada angka itu.

Untuk C2, nilai tambahan diberikan bila jawaban menyebut siapa pemilik papan saat orang itu tidak masuk, bagaimana pesanan yang dibatalkan atau diubah dicatat, dan bagaimana uang muka ditandai. Jawaban yang langsung mengusulkan membangun aplikasi tanpa uji coba papan sederhana dinilai kurang, kecuali disertai alasan yang kuat.

Untuk A7, jawaban yang hanya menyebut "otomatiskan yang sering" belum cukup karena melewatkan tahap menghilangkan dan menyederhanakan. Tanyakan juga apakah proses itu masih perlu ada.
