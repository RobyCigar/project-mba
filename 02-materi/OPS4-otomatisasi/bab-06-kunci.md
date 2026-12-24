# Kunci Bab 6

Semua angka ilustrasi terpisah. Jawaban konsep dan kasus boleh berbeda kalimat selama alasannya tepat.

## A. Konsep

1. Sistem adalah kesepakatan tentang data apa dicatat, siapa, kapan, dan untuk keputusan apa. Kertas yang diisi disiplin memenuhi itu. Aplikasi kosong tidak menghasilkan informasi apa pun.
2. Mutasi menyimpan jejak sebab perubahan sehingga selisih bisa ditelusuri dan kesalahan diperbaiki tanpa menghapus sejarah. Saldo yang diketik tidak bisa diaudit.
3. Pemakaian nyata (tumpah, salah takar, gagal) tersembunyi. Catatan stok tampak rapi sementara gudang berbeda, dan pemborosan tidak pernah terlihat.
4. Misalnya: banyak pengisi dan data tertimpa; input ganda; sulit menelusuri batch; butuh hak akses berbeda; berkas lambat; rumus sering rusak.
5. Supaya usaha tidak tersandera vendor: data resep, stok, dan pelanggan tetap bisa dibawa bila berhenti, harga naik, atau penyedia tutup.

## B. Hitungan dan Penerapan

**B1.**

```
Saldo catatan = 40,00 + 100,00 - 3 x 16,18 = 91,46 kg
Selisih       = 88,90 - 91,46 = -2,56 kg
Persentase    = 2,56 / 91,46 = sekitar 2,8%
Akurasi stok  = 1 - 0,028 = sekitar 97,2%
Nilai         = 2,56 x 22.000 = Rp 56.320
```

Catat koreksi beralasan, lalu cari sebabnya (pemakaian belum dicatat, tumpahan, timbangan, atau salah satuan).

**B2.**

```
Tersedia untuk dijanjikan = 500 - 320 = 180 batang
Kekurangan                = 250 - 180 = 70 batang
Batang dibuat             = 70 / 0,95 = 73,7 -> 74 batang
```

Dalam praktik, produksi mengikuti ukuran batch yang sudah terbukti, sehingga mungkin lebih banyak. Beri tanggal realistis untuk 70 batang.

**B3.**

```
A: 2.000.000 + 36 x 250.000 = Rp 11.000.000
B: 18.000.000 + 36 x 150.000 = Rp 23.400.000
```

A lebih murah Rp 12.400.000 dalam tiga tahun. Belum masuk: waktu tim sendiri (biaya peluang pekerjaan berbayar Studio Kanvas), pelatihan, kenaikan harga langganan, kecocokan proses, risiko pembuat pergi, biaya ekspor atau pindah, nilai waktu uang, dan kemungkinan B dijual ke pihak lain (hanya sah jika ada bukti permintaan).

**B4.** Tab Mutasi: A tanggal, B kode barang, C masuk, D keluar, E referensi, F jenis (terima, pakai, koreksi), G pencatat.

```
Saldo (B2)  = SUMIFS(Mutasi!C:C; Mutasi!B:B; A2) - SUMIFS(Mutasi!D:D; Mutasi!B:B; A2)
Status (D2) = IF(B2 <= C2; "PESAN"; "Aman")
```

Koreksi tambah dicatat di kolom masuk, koreksi kurang di kolom keluar. Pakai validasi daftar untuk kode barang.

## C. Kasus

**C1.** Akui keahliannya. Jelaskan bahwa lembar membantu orang lain saat beliau tidak ada, bukan menguji ingatannya. Ajak beliau merancang lembar, mulai dengan sedikit kolom, biarkan ia mendiktekan sementara orang lain menulis di awal, lalu tunjukkan satu manfaat nyata (misalnya keluhan bisa ditelusuri). Jangan mengancam. Kalau tetap menolak, bicarakan bersama pemilik tentang siapa yang mencatat.

**C2.** Periksa dulu: timbangan (kalibrasi, resolusi), satuan dan kode, apakah operator itu menangani warna atau batch yang lebih sulit, apakah ia justru yang paling jujur mencatat, waktu pencatatan, dan akses orang lain ke pewarna. Timbang bersama satu batch. Bicarakan secara pribadi dan netral. Simpulkan hanya setelah data cukup.

## Catatan Penilaian

- Di B1, tanda selisih penting: negatif berarti fisik lebih sedikit daripada catatan. Persentase dihitung terhadap saldo catatan.
- Di B2, jangan menjanjikan 250 batang hanya karena stok fisik 500; 320 batang sudah terikat pesanan lain. Kekurangan dibagi dengan (1 - tingkat gagal), bukan dikali (1 + tingkat gagal).
- Di B3, jawaban yang baik tidak berhenti di selisih harga, tetapi menyebut risiko dan biaya waktu tim.
- Di C1 dan C2, hargai jawaban yang mengumpulkan fakta lebih dulu, menjaga martabat karyawan, dan menyebut tindak lanjut yang bisa diperiksa. Menuduh tanpa bukti adalah kesalahan utama.

## Panduan Umpan Balik Tugas

Tugas dianggap kuat bila pembaca bisa menunjukkan contoh baris nyata yang menghubungkan pesanan, batch, dan mutasi; menjelaskan minimal satu selisih beserta penyebab yang sudah diperiksa; dan memilih perbaikan yang kecil serta bisa diuji dalam dua minggu berikutnya. Data yang tidak lengkap bukan kegagalan selama kekosongannya diakui dan dijelaskan.

Untuk soal B4, rumus setara dengan pemisah koma atau nama kolom berbeda tetap benar selama logikanya sama: saldo berasal dari seluruh mutasi untuk kode itu, dan status dibandingkan dengan batas minimum.

## Rubrik Singkat Tugas Lapangan

| Aspek | Bobot |
|---|---|
| Pertanyaan bisnis jelas dan data yang dicatat relevan | 25% |
| Lembar diuji pada pengisi dan diperbaiki | 25% |
| Data induk, mutasi, dan rumus konsisten | 25% |
| Opname, akurasi stok, dan analisis selisih | 15% |
| Refleksi dan rencana perbaikan | 10% |
