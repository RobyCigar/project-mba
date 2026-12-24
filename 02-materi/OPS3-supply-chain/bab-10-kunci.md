# Kunci Bab 10

> Jawaban kasus bisa beragam. Yang dinilai adalah alasan, angka, urutan tindakan, dan pemilik tindakan.

## A. Konsep

**A1.** Variasi sehari-hari terjadi terus, ukurannya bisa dihitung dari data, dan ditangani dengan safety stock, ramalan, serta ROP. Gangguan jarang tetapi besar, ditangani dengan daftar risiko, pemasok kedua, stok strategis, kapasitas cadangan, dan rencana cadangan.

**A2.** RPN mencampur tiga skor ordinal dan bisa menyembunyikan severity tinggi di balik occurrence rendah. Risiko keselamatan atau yang mengancam kelangsungan usaha harus ditangani walau RPN-nya kecil. Skor juga hasil perkiraan.

**A3.** (1) Pemrosesan sinyal permintaan: bagikan data sell-out, jangan bereaksi penuh pada satu lonjakan. (2) Pemesanan bergerombol: pesan lebih sering, turunkan biaya pesan. (3) Fluktuasi harga: harga stabil, kurangi promo mendadak. (4) Permainan jatah: jatah berdasarkan riwayat pembelian, komunikasikan jadwal pasokan.

**A4.** Dua pemasok bisa bergantung pada sumber hulu, pelabuhan, atau wilayah yang sama. Pemasok kedua yang tidak pernah dipakai juga bisa tidak siap atau mutunya belum teruji.

**A5.** Pemicu yang jelas, penanggung jawab dan pengganti, langkah berurutan, batas biaya, prioritas pelanggan, cara komunikasi, dan kapan kembali normal. Ditambah latihan supaya rincian yang salah ketahuan.

## B. Hitungan dan Penerapan

**B1.**

```
TTS = 180 / 12 = 15 hari
Celah = 24 - 15 = 9 hari
Tambahan stok = 9 x 12 = 108 kg
```

Pastikan ruang dan keamanan penyimpanan mencukupi.

**B2.**

```
Kerugian harapan = 8% x 45.000.000 = 3.600.000 per tahun
Peluang impas    = 4.500.000 / 45.000.000 = 10%
```

Dengan peluang 8%, di bawah impas 10%, stok tambahan lebih mahal daripada kerugian harapannya. Tetapi tanyakan apakah kejadian itu bisa mengancam usaha, apakah peluang itu cukup akurat, dan apakah ada pilihan lebih murah seperti pemasok kedua. Keputusan boleh "tetap ambil" asal alasannya dinyatakan.

**B3.**

| Minggu | Permintaan | Stok setelah jual | Pesanan | Stok baru |
| --- | --- | --- | --- | --- |
| 1 | 50 | 50 | 50 | 100 |
| 2 | 50 | 50 | 50 | 100 |
| 3 | 70 | 30 | 110 | 140 |
| 4 | 50 | 90 | 10 | 100 |
| 5 | 50 | 50 | 50 | 100 |

Permintaan naik 40% (50 ke 70), pesanan naik 120% (50 ke 110). Rasio puncak pesanan terhadap puncak permintaan 110 / 70 = 1,57. Setelah lonjakan, pesanan jatuh ke 10.

**B4.**

```
sigma_total = akar(8 x 5^2 + 30^2 x 2^2)
            = akar(200 + 3.600) = akar(3.800) = 61,6 kg
Safety stock = 1,65 x 61,6 = 101,7, dibulatkan 102 kg
ROP          = 30 x 8 + 102 = 342 kg
```

Bagian ketidakpastian lead time (3.600) jauh lebih besar daripada bagian pemakaian (200). Perbaikan keandalan kiriman paling bernilai.

**B5.** RPN A = 5 x 1 x 2 = 10. RPN B = 3 x 4 x 3 = 36. Menurut RPN, B lebih dulu karena sering terjadi dan agak sulit dideteksi. Namun A punya severity 5, jadi tetap perlu tindakan, minimal yang murah dan pasti (misalnya alat dan prosedur keselamatan), serta rencana bila terjadi.

## C. Kasus

**C1. Pesanan ganda dan penjatahan.**

Hari 1 sampai 2: tanya distributor apakah kenaikan berasal dari penjualan nyata atau penimbunan; minta data stok dan sell-out. Konfirmasi penjatahan secara tertulis ke pemasok. Hari 3 sampai 5: hitung TTS dengan pemakaian yang baru, ATP untuk barang jadi, dan arus kas. Jangan menambah cetakan sebelum permintaan akhir terbukti. Minggu 2: sanggupi sebagian dengan tanggal jujur, prioritaskan pelanggan lama, minta uang muka untuk tambahan, hubungi pemasok kedua, dan pakai stok cadangan dengan pencatatan. Tetapkan pemicu untuk meninjau ulang. Jawaban yang baik menghindari memesan bahan dua kali lipat "supaya kebagian jatah", karena itu memperbesar bullwhip.

**C2. Gangguan penyedia AI.**

Contoh skenario: penyedia membatasi akses atau mengubah harga secara besar sehingga fitur utama gagal atau tidak ekonomis. Pemicu: tingkat kegagalan permintaan di atas batas selama 30 menit, atau biaya harian melampaui anggaran, atau pengumuman perubahan syarat. Penanggung jawab: satu developer, pengganti pemilik. Langkah: cek status penyedia, aktifkan mode terbatas (antrean atau fitur inti), pindah ke alternatif yang sudah diuji, beri tahu klien dengan pesan awal yang jujur, catat dampak biaya. Kembali normal: setelah stabil, tinjau pemicu dan uji ulang. Harga dan ketentuan layanan AI berubah cepat; cek yang terbaru saat menyusun rencana nyata.

## Catatan untuk Proyek Kebijakan Stok

| Aspek | Yang dicari |
| --- | --- |
| Data | Pemakaian dan lead time nyata atau berlabel perkiraan |
| Hitungan | Satuan konsisten, asumsi ditulis, ROP memakai lead time nyata |
| Risiko | TTS dan TTR ada, minimal lima risiko, keselamatan diperhatikan |
| Kas | Perbandingan sebelum dan sesudah masuk akal |
| Kebijakan | Satu halaman, bisa dijalankan orang lain, ada pemilik dan pemicu |
| Proses | Pak Hasan diajak bicara, uji coba dijalankan, perubahan dicatat |

Kebijakan yang sederhana dan dijalankan lebih bernilai daripada rumus rumit yang tidak dipakai.
