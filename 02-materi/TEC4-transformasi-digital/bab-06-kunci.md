# Kunci Bab 6

## Bagian A: Konsep

**1.** Pemilik tunggal membuat keputusan akses dan definisi punya alamat; "milik bersama" berarti tidak ada yang bertindak. Pemilik memutuskan, penjaga merawat sehari-hari (duplikat, kelengkapan, cadangan). Satu orang boleh memegang keduanya.

**2.** Akun hanya diberi hak yang diperlukan tugasnya, sehingga salah klik, ponsel hilang, atau akun dibajak berdampak kecil. Contoh: petugas gudang menambah catatan stok tetapi tidak bisa menghapus riwayat, agar satu sentuhan keliru tidak menghilangkan data.

**3.** Sinkronisasi meniru perubahan, termasuk penghapusan dan enkripsi oleh penyandera. Cadangan adalah salinan terpisah yang tidak berubah hanya karena aslinya berubah. Riwayat versi membantu tetapi terbatas.

**4.** RPO: berapa waktu kerja yang boleh hilang (misalnya pesanan satu hari bisa direkonstruksi dari chat). RTO: berapa lama boleh tidak bisa dipakai (misalnya daftar pesanan harus tersedia lagi dalam setengah hari).

**5.** Bocor ke pihak tak berhak, dan hilang karena hanya ada di satu buku atau kepala. Seimbangkan: penyimpanan terpisah, sedikit orang, tidak masuk chat atau otomasi, satu salinan darurat tertutup dengan aturan membuka, semua atas keputusan pemilik.

## Bagian B: Hitungan

**6.**

```
Kelengkapan alamat = (500 - 45) / 500 = 91%
Keunikan           = (500 - 20) / 500 = 96%
Akurasi (sampel)   = 51 / 60 = 85%
```

Keterbatasan: angka dari sampel punya ketidakpastian; bisa bias bila sampel tidak acak; hanya berlaku untuk kolom yang diperiksa.

**7.**

```
Per minggu        = 6 + 6 x 0,3 = 7,8 GB
Retensi 4 minggu  = 4 x 7,8 = 31,2 GB
```

Untuk hari Jumat: 1 penuh (Minggu) dan 5 inkremental (Senin sampai Jumat), 6 file, dengan anggapan cadangan Jumat sudah selesai dibuat. Bila kerusakan terjadi sebelum itu, hanya sampai Kamis, 5 file.

**8.** Cadangan terakhir Rabu 20.00, kerusakan Kamis 11.00.

```
Data hilang    = 15 jam
Pesanan Kamis  = 2 jam dari 8 jam kerja x 8 = 2 pesanan
Waktu unduh    = 6 x 8.000 / 20 = 2.400 detik = 40 menit
```

Pesanan Rabu dibuat antara 09.00 dan 17.00 sehingga sudah tercadang. Waktu unduh belum termasuk menyiapkan perangkat dan memeriksa data.

**9.** Contoh matriks:

| Data | Pemilik | Admin | Sales | Konsultan |
|---|---|---|---|---|
| Pesanan | Lihat | Ubah | Tambah, lihat miliknya | Tidak |
| Pelanggan | Lihat | Ubah | Lihat miliknya | Tidak |
| Harga beli | Ubah | Lihat bila perlu | Tidak | Tidak |
| Gaji | Ubah | Tidak | Tidak | Tidak |

Alasan sel ketat: gaji bagi admin dan sales tidak diperlukan untuk bekerja; harga beli bagi sales membocorkan margin; konsultan hanya diberi akses sementara atas permintaan, tercatat, lalu dicabut. Matriks lain diterima bila konsisten dengan tugas dan beralasan.

**10.**

```
Biaya sekarang     = 250 x 4% x 50.000 = 500.000
Biaya sesudah      = 250 x 1,5% x 50.000 = 187.500
Biaya pemeriksaan  = 4 x 30.000 = 120.000
Total sesudah      = 307.500
Penghematan bersih = 500.000 - 307.500 = 192.500 per bulan
```

Impas: penghematan salah antar harus sama dengan 120.000.

```
250 x (4% - r) x 50.000 = 120.000
4% - r = 0,96%  ->  r = 3,04%
```

Pemeriksaan hanya layak bila menurunkan kesalahan di bawah sekitar 3,04%.

## Bagian C: Kasus

**11.** Percakapan: mulai dari pengalaman produksi terhenti dan tanyakan apa yang Pak Hasan inginkan bila berhalangan; akui bahwa beliau pemiliknya; jangan menyalin diam-diam. Bertahap: (1) sepakati tujuan darurat saja; (2) Pak Hasan menulis sendiri, atau mendikte, salinan untuk warna terlaris lebih dulu; (3) disegel atau dienkripsi di tempat yang beliau pilih, aman dari api bila bisa; (4) tentukan syarat membuka, siapa, dan pencatatannya; (5) uji dengan orang yang ditunjuk membuat satu batch kecil didampingi beliau, lalu perbarui saat takaran berubah. Kalau tetap menolak, catat risikonya, tawarkan alternatif seperti melatih orang tepercaya berdampingan, dan bicarakan lagi kemudian.

**12.** Hari itu: ganti kata sandi dari perangkat aman, mulai surel dan akun iklan; aktifkan verifikasi dua langkah; keluarkan sesi aktif; keluarkan orang itu dari grup dan folder; hapus kata sandi dari grup chat (menghapus pesan tidak membatalkan bahwa sudah dilihat); periksa aktivitas akun dan tagihan iklan; beri tahu klien secara jujur. Minggu itu: tinjau semua akses pihak luar, catat data yang mungkin diunduh, periksa kewajiban menurut aturan terbaru dan perjanjian klien. Tetap: akses per orang lewat fitur anggota atau mitra, pengelola kata sandi, daftar periksa keluar, tinjauan triwulanan, klausul kerahasiaan dan penghapusan data dalam perjanjian pekerja lepas. Jawaban tidak boleh menuduh desainer tanpa bukti.

## Penjelasan Tambahan

RPO ditentukan oleh frekuensi cadangan, RTO oleh kesiapan memulihkan; menambah cadangan tidak otomatis mempercepat pemulihan. Pada soal 10, angka 1,5% adalah perkiraan, sehingga perlu diukur setelah beberapa bulan. Pada kualitas data, persentase tinggi tidak berarti cukup: satu duplikat pada pelanggan terbesar bisa lebih merugikan daripada banyak kolom catatan kosong.

## Rambu Pemeriksaan Esai

- Keputusan diberikan kepada pemilik data, bukan diambil alih.
- Ada tindakan segera dan perbaikan penyebab, keduanya dibedakan.
- Akses pihak luar dan orang keluar dibahas.
- Takaran atau data rahasia tidak disebar demi kemudahan.
- Kewajiban hukum disebut sebagai hal yang perlu dicek, bukan dikarang.
- Usulan sesuai ukuran usaha.

## Catatan Penilaian

- A (25): 5 butir x 5. Konsep tepat 3, contoh atau alasan 2.
- B (45): 5 butir x 9. Cara hitung atau alasan 5, hasil 2, tafsiran 2.
- C (30): 2 butir x 15. Urutan tindakan 6, perlindungan dan penyebab 5, kepekaan terhadap orang 4.
