# Kunci Ujian Akhir OPS3

> Gunakan sebagai acuan. Jawaban lain boleh diberi nilai penuh bila logis, konsisten, dan asumsinya dinyatakan. Salah hitung yang berasal dari satu kesalahan awal hanya dipotong sekali.

## Rubrik Umum

| Unsur | Porsi penilaian |
| --- | --- |
| Konsep atau rumus benar | Sekitar setengah poin soal |
| Hitungan dan satuan benar | Sekitar seperempat |
| Penafsiran dan keputusan | Sekitar seperempat |

## Bagian A (20 poin)

**A1 (4).** Barang, uang, informasi (2 poin). Contoh titik rawan yang masuk akal untuk masing-masing (2 poin), misalnya pemasok sumbu tunggal (barang), piutang distributor lama tertagih (uang), pesanan hanya dicatat di chat (informasi).

**A2 (4).** Biaya simpan, biaya pesan atau setup, biaya kehabisan (2). Pertukaran (2): pesan lebih banyak menurunkan biaya pesan tetapi menaikkan biaya simpan; cadangan lebih tebal mengurangi kehabisan tetapi menambah biaya simpan.

**A3 (4).** ABC berdasarkan nilai, sehingga sumbu atau pewarna bisa masuk C padahal tanpanya produksi berhenti (2). Cara: gabungkan kekritisan, cadangan lebih tebal, two-bin, pemasok pengganti teruji, pantau lead time (2).

**A4 (4).** Keuntungan: hubungan, harga atau prioritas, urusan lebih ringan (1). Risiko: pasokan berhenti, posisi tawar lemah (1). Syarat: tahu TTS dan TTR, ada rencana atau pemasok pengganti yang diuji, kesepakatan tertulis (2).

**A5 (4).** Gejolak pesanan membesar ke hulu (2). Dua penyebab beserta peredamnya (2), dari: pemrosesan sinyal permintaan, pesanan bergerombol, fluktuasi harga, permainan jatah.

## Bagian B (56 poin)

### B1 (10 poin)

| Bulan | Aktual | MA3 | Kesalahan MA3 | Naive | Kesalahan naive |
| --- | --- | --- | --- | --- | --- |
| 4 | 950 | 850 | 100 | 850 | 100 |
| 5 | 1.000 | 900 | 100 | 950 | 50 |
| 6 | 1.100 | 933,3 | 166,7 | 1.000 | 100 |

Ramalan MA3 bulan 7 = (950 + 1.000 + 1.100) / 3 = 1.016,7 (4 poin untuk ramalan).

MA3: MAD = 122,2 dan bias = +122,2. Naive: MAD = 83,3 dan bias = +83,3 (4 poin). Naive lebih baik; datanya cenderung naik, dan moving average tertinggal pada tren. Keduanya masih meramal terlalu rendah, sehingga metode bertren (Holt) layak diuji (2 poin).

### B2 (8 poin)

```
EOQ = akar(2 x 4.800 x 100.000 / 4.000) = akar(240.000) = 489,9 kg
Saran: 500 kg (20 sak)
```

(4 poin). Biaya saran: pesan 9,6 x 100.000 = 960.000 ditambah simpan 250 x 4.000 = 1.000.000, total Rp 1.960.000. Biaya lama: pesan 4 x 100.000 = 400.000 ditambah simpan 600 x 4.000 = 2.400.000, total Rp 2.800.000. Hemat Rp 840.000 per tahun (4 poin). Catatan bonus: kas tertahan juga turun.

### B3 (8 poin)

```
sigma_total = akar(8 x 25 + 400 x 1) = akar(600) = 24,49 kg
Safety stock = 1,65 x 24,49 = 40,4, dibulatkan 41 kg
ROP          = 20 x 8 + 41 = 201 kg
```

Rumus 3 poin, hasil 3 poin. Lead time (400) lebih besar daripada pemakaian (200) (2 poin).

### B4 (6 poin)

Total Rp 200 juta. P 60% (A), Q kumulatif 82,5% (A), R 91,5% (B), S 97,5% (B), T 100% (C) (3 poin). Akurasi 16 / 20 = 80% (1 poin). Langkah: telusuri sebab selisih (transaksi tak tercatat, satuan salah, lokasi campur), perbaiki proses, koreksi catatan dengan persetujuan, hitung ulang lebih sering untuk barang penting (2 poin).

### B5 (10 poin)

Bagian 1 (5): bottleneck pengemasan 500 batang per hari. Kebutuhan 600 per hari, kekurangan 100 per hari atau 500 per minggu. Cara: tambah jam atau orang pengemasan, kemas lebih awal pada waktu lowong, sederhanakan kemasan, bantu dari proses lain, atau atur janji pengiriman. Menambah cetakan tidak menyelesaikan masalah.

Bagian 2 (5):

```
Minggu 1 = 300 + 600 - 500 = 400
Minggu 2 = 600 - 700       = -100  (diambil dari minggu 1)
Minggu 3 = 600 - 400       = 200
```

Setelah penyesuaian: 300, 0, 200. Kumulatif 300, 300, 500.

### B6 (6 poin)

Pemasok A: 0,4 x 4 + 0,3 x 5 + 0,2 x 3 + 0,1 x 3 = 4,0. Pemasok B: 0,4 x 3 + 0,3 x 3 + 0,2 x 5 + 0,1 x 4 = 3,5 (3 poin).

```
Biaya tidak ambil potongan = 2/98 x 365/20 = sekitar 37,2% per tahun
```

(3 poin). Kalau biaya dana usaha jauh di bawah 37% dan kas cukup, ambil potongannya. Potongan tidak mengubah skor mutu atau ketepatan.

### B7 (8 poin)

1. OTIF = 20 / 25 = 80% (2 poin).
2. TTS = 240 / 20 = 12 hari; celah = 21 - 12 = 9 hari; tambahan = 180 kg (3 poin).
3. Kerugian harapan = 15% x 24.000.000 = Rp 3.600.000. Modal stok = 180 x 25.000 = Rp 4.500.000; biaya simpan 24% = Rp 1.080.000 per tahun (ditambah modal yang tertahan). Secara harapan sepadan, asalkan stok menutup seluruh celah dan ruang aman cukup (3 poin). Menyebut bahwa pemasok kedua bisa lebih baik mendapat penilaian tambahan dalam porsi penafsiran.

## Bagian C (24 poin)

### C1 (8 poin)

| Masalah | Urgensi | Alasan |
| --- | --- | --- |
| Sumbu sering habis menjelang musim | Sangat tinggi | Menghentikan produksi, obatnya cepat dan murah |
| Parafin tidak teratur, satu pemasok | Tinggi | Lead time 6 sampai 20 hari; stok empat bulan memberi waktu |
| Pesanan ganda dan tempo 45 hari, pelanggan 45% penjualan | Tinggi | Kapasitas, kas, dan ketergantungan |
| Catatan stok hanya di kepala | Tinggi | Semua keputusan lain bergantung padanya |
| Membeli besar tanpa aturan | Sedang | Kas tertahan |

Nilai: identifikasi (4), urutan dengan alasan (4). Pengamatan penting: parafin yang berlimpah berarti TTS panjang, sehingga risiko parafin kurang mendesak daripada sumbu, dan kas tertahan di parafin. Jangan beli parafin tambahan dulu.

### C2 (8 poin)

Jawaban yang baik mencakup:

- Minggu 1: hitung fisik semua stok, mulai kartu stok, beli sumbu dengan cadangan, pakai two-bin (pemilik: gudang dan penerus).
- Minggu 1 sampai 2: hitung kapasitas dan bottleneck, rencana produksi delapan minggu, daftar pesanan, cek ATP sebelum menjanjikan.
- Minggu 1 sampai 4: bicara dengan pemasok soal lead time, kesepakatan tertulis, mulai uji pemasok kedua.
- ROP sumbu dan parafin ditetapkan memakai lead time nyata; pembelian parafin dihentikan sampai mendekati ROP.
- Tiap tindakan punya pemilik dan tanggal.

Persediaan (3), produksi dan janji (3), pemasok dan pemilik (2).

### C3 (8 poin)

Distributor (4): minta data sell-out atau alasan kenaikan (kemungkinan penimbunan atau bullwhip); sanggupi sebagian sesuai ATP dengan tanggal jujur; tempo 45 hari tidak diterima tanpa syarat, tawarkan misalnya uang muka, batas kredit, tempo bertahap; lindungi pelanggan lain karena ketergantungan 45% sudah tinggi. Kas hanya dua bulan biaya tetap.

Rencana cadangan (4): pemicu, misalnya kiriman terlambat 3 hari atau stok di bawah pemakaian 25 hari tanpa konfirmasi (angka di atas TTR pemasok pengganti); penanggung jawab; langkah hari ke-1 sampai ke-4; pemasok kedua; prioritas pelanggan; komunikasi. Perhatikan: pemicu harus lebih awal daripada lead time terburuk (20 hari) dan lead time pengganti.

## Penilaian Akhir

Jumlahkan A, B, dan C (maksimum 100). Beri umpan balik tentang dua kekuatan dan dua hal yang perlu diulang, beserta nomor babnya.
