# Kunci Bab 6

Jawaban berikut adalah acuan. Untuk soal terbuka, alasan yang logis lebih penting daripada kesamaan kata.

## Konsep

**K1.** Keputusan punya waktu tunggu berbeda. Menambah alat atau tenaga perlu berbulan-bulan, sedangkan urutan batch bisa diputuskan hari ini. Ketepatan ramalan juga turun semakin jauh, sehingga rencana jauh dibuat kasar dan rencana dekat dibuat rinci.

**K2.** Waktu cetakan dan orang tidak bisa disimpan; jam yang lewat tanpa produksi hilang. Yang bisa disimpan adalah hasilnya: pre-build stok selama ada ruang, kas, dan permintaan cukup pasti. Alternatif: pelatihan dan perawatan di minggu sepi, atau tawaran pesanan lebih awal.

**K3.** Setelah kapasitas sumber daya tersempit dinaikkan, sumber daya lain menjadi yang tersempit. Di contoh bab, set cetakan ketiga menaikkan cetakan dari 4 ke 6 batch, tetapi rapikan-kemas tetap 4,2 batch, sehingga kapasitas pabrik hanya 4,2.

**K4.** Zona beku menjaga stabilitas, mengurangi ganti warna dan barang setengah jadi. Kalau terlalu panjang, pabrik tidak bisa menanggapi pesanan baru atau perubahan, dan pelanggan lari.

**K5.** Saat tenang, ambang dan tindakan bisa dipikirkan dan disepakati bersama. Di tengah puncak, keputusan cenderung reaktif, dipengaruhi pelanggan yang paling keras, dan diperdebatkan ulang.

## Hitungan dan penerapan

**H1.**

```
Kebutuhan baik  = 5.000 + 400 - 800 = 4.600
Harus dicetak   = 4.600 / 0,92 = 5.000
Batch           = 5.000 / 100 = 50 batch
```

**H2.**

```
Panci   = 480 / 45 = 10,7 batch
Cetakan = 480 / 150 = 3,2, dibulatkan turun 3 siklus; 3 set x 3 = 9 batch
Kemas   = 480 / 110 = 4,36 batch
```

Bottleneck adalah kemas. Output baik = 4,36 x 100 x 95% = sekitar 415 batang per hari. Kalau hanya batch utuh yang dihitung selesai, 4 batch atau 380 batang. Kedua jawaban diterima bila asumsinya disebut.

**H3.** Kemas menjadi 8,73 batch. Panci 10,7 dan cetakan 9, sehingga bottleneck tetap kemas (8,73), hanya sedikit di bawah cetakan (9). Output baik = 8,73 x 95 = sekitar 829 batang (atau 760 bila 8 batch utuh). Kapasitas dua kali lipat, tetapi cetakan hampir menjadi bottleneck berikutnya. Ini hitungan kasar; periksa juga jadwal jam per jam, apakah panci dan cetakan bisa mengikuti urutannya.

**H4.**

| Minggu | Produksi | Permintaan | Stok akhir |
|---|---|---|---|
| 1 | 1.000 | 700 | 500 |
| 2 | 1.000 | 900 | 600 |
| 3 | 1.000 | 1.300 | 300 |
| 4 | 1.000 | 1.500 | -200 |

Rencana tidak layak: minggu 4 kekurangan 200 dan safety stock 100 tidak terpenuhi. Tambahan minimal 300 batang harus selesai paling lambat di minggu 4. Bisa dibuat di minggu 4 atau lebih awal (pre-build), tergantung kapasitas dan ruang simpan.

**H5.**

```
Putih ke merah      = 5
Merah ke biru tua   = 15
Biru tua ke krem    = 35
Total               = 55 menit
Usulan: putih, krem, merah, biru tua = 5 + 5 + 15 = 25 menit
Hemat               = 30 menit
```

Kalau besok harus mulai lagi dari putih, masukkan juga pembersihan akhir hari (biru tua ke putih 45 menit menurut matriks) ke perbandingan. Kedua urutan itu berakhir di warna berbeda: krem ke putih 15 menit, biru tua ke putih 45 menit. Total dengan kembali ke putih menjadi 70 menit untuk urutan awal dan 70 menit untuk urutan usulan, sama besar. Siswa yang melihat hal ini mendapat nilai tambah: manfaat urutan bergantung pada apa yang terjadi setelahnya.

## Kasus

**KS1.** Unsur jawaban yang baik:

- Jangan langsung mengiyakan. Jawab pelanggan dengan cepat dan jujur, misalnya: "Kami cek dulu dan beri kabar sore ini."
- Periksa stok bebas di atas safety stock, ATP, dan apakah bisa dikirim bertahap.
- Kalau harus mengubah zona beku, tentukan pesanan mana yang digeser, siapa yang menyetujui, dan beri tahu pelanggan yang terdampak.
- Hitung biaya lembur dan risikonya.
- Tawarkan pilihan: sebagian dalam dua hari, sisanya di hari keempat.
- Catat kejadian untuk menilai apakah perlu stok penyangga bagi pelanggan ini.

**KS2.** Unsur jawaban yang baik:

- Pre-build hanya untuk produk X (stabil, misalnya lilin putih standar) yang tidak rusak disimpan.
- Produk Y dan Z dibuat setelah ada pesanan, atau menunda diferensiasi (lilin polos, label menyusul).
- Tentukan batas stok (misalnya sebanyak kapasitas rak dan paling banyak sebagian dari penjualan pasti tahun lalu).
- Tulis pemicu untuk mengurangi produksi bila pesanan di bawah ramalan.
- Minta uang muka dan batas tanggal pesan.
- Hitung kas terikat dan bandingkan dengan biaya lembur serta risiko pesanan hilang.
- Libatkan Pak Hasan dalam menetapkan batas, karena pengalamannya tentang permintaan adalah data.

## Catatan studi kasus pesanan besar

1. Contoh informasi yang mengubah keputusan: apakah pesanan akan berulang di musim sepi, syarat pembayaran dan riwayat bayarnya, apakah tanggal bisa digeser, penalti keterlambatan, dan apakah toko mau membayar harga lebih tinggi.
2. Tunjukkan baris stok minggu 7 yang menjadi -220 dan sebutkan pelanggan tetap mana yang terdampak. Keputusan dibicarakan sebagai pilihan bersama, bukan sebagai koreksi.
3. Sewa, angkut, penanganan tambahan, kerusakan, keamanan dan risiko kebakaran, pencatatan lokasi kedua (bab 5), serta kas yang terikat.

## Rubrik tugas lapangan

| Aspek | Bobot | Kriteria baik |
|---|---|---|
| Data permintaan dan kapasitas | 20% | Perkiraan ditandai, siklus diukur |
| Profil beban dan bottleneck | 20% | Per periode, hitungan benar |
| Kelayakan rencana | 25% | Rak, bahan, kas, orang, keselamatan diperiksa |
| Pemicu dan cadangan | 15% | Spesifik, ada penanggung jawab |
| Pelaksanaan dan refleksi | 20% | Rencana lawan kenyataan dengan sebab |
