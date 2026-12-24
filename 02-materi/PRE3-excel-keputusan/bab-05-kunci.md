# Kunci Bab 5

> PRE3, Solver dan Dashboard. Kerjakan dulu sebelum membaca. Untuk soal penerapan, rancangan yang berbeda bisa sama baiknya selama alasannya jelas. Semua angka adalah angka ilustrasi.

## Bagian A: Konsep

**A1.** Goal Seek mencari satu nilai input agar hasil mencapai target, misalnya berapa lusin lilin warna agar laba Rp 5.000.000. Data table menampilkan hasil untuk banyak nilai satu atau dua input, misalnya margin pada berbagai kombinasi harga jual dan harga parafin. Solver mencari nilai banyak variabel yang membuat satu tujuan terbaik di bawah kendala, misalnya campuran tiga jenis lilin dengan parafin dan jam terbatas.

**A2.** Sewa sama besarnya apa pun campuran yang dipilih. Mengurangkan angka tetap dari tujuan menggeser nilai semua pilihan sama besar, sehingga urutannya tidak berubah. Pengecualiannya bila keputusannya menyangkut biaya itu sendiri, misalnya menyewa ruang tambahan.

**A3.** Shadow price hanya berlaku sampai 150 jam. Dari 144 jam, hanya 6 jam pertama yang bernilai Rp 50.000, yaitu Rp 300.000. Di atas itu aromaterapi sudah mencapai 100 lusin dan parafin habis, sehingga 34 jam sisanya tidak menambah margin. Margin naik Rp 300.000, bukan Rp 2.000.000. Kesimpulan ini berlaku bila batas lain tidak diubah.

**A4.** Definisi tertulis, sumber data, pembanding (target, batas, atau periode lalu), dan tindakan bila hasilnya buruk. Nilai tambah bila juga menyebut penanggung jawab dan frekuensi pembaruan.

## Bagian B: Hitungan dan Penerapan

**B1.**

```
Maksimalkan 20.000 X + 30.000 Y
2X + 2Y <= 200   (bahan)
 X + 3Y <= 180   (jam)
 X, Y >= 0
```

| Titik (X, Y) | Margin |
|---|---|
| (0, 0) | 0 |
| (100, 0) | Rp 2.000.000 |
| (60, 40) | Rp 2.400.000 |
| (0, 60) | Rp 1.800.000 |

Rencana terbaik: X = 60, Y = 40, margin Rp 2.400.000. Kedua sumber daya habis.

**B2.** Bahan 201 kg: X = 60,75 dan Y = 39,75, margin Rp 2.407.500, jadi shadow price Rp 7.500 per kg. Jam 181: X = 59,5 dan Y = 40,5, margin Rp 2.405.000, jadi shadow price Rp 5.000 per jam.

**B3.** Tanpa int: 125 putih, 250 warna, 37,5 aromaterapi, margin Rp 7.687.500. Parafin 500 kg dan jam 130 habis. Dengan int: 126 putih, 248 warna, 38 aromaterapi, margin Rp 7.686.000, parafin 499,6 kg, jam 130. Ketika jam menjadi langka, aromaterapi (margin per jam terendah, Rp 56.250) dikurangi. Parafin yang dilepasnya terlalu banyak untuk diserap warna yang sudah mentok di batas pasar 250, sehingga sisanya dipakai lilin putih di atas kontrak.

**B4.** Titik pesan ulang = 1.500 x (2 + 0,5) = 3.750 buah. Cukup untuk 4.000 / 1.500 = 2,67 minggu. Batas waspada 3.750 x 1,25 = 4.687,5. Karena 4.000 di atas titik pesan ulang tetapi di bawah batas waspada, statusnya WASPADA.

**B5.** Tanpa pendapatan: 90 / 30 = 3 bulan. Dengan pendapatan terkontrak: pengeluaran bersih 30 - 12 = 18 juta, runway 90 / 18 = 5 bulan (masih dalam masa kontrak enam bulan). Nilai tertimbang pipeline = 40 x 50% + 25 x 20% = Rp 25.000.000. Angka itu rata-rata berbobot peluang, bukan hasil yang akan terjadi. Proyek P menghasilkan 40 juta atau nol, dan waktu pembayarannya belum diketahui.

## Bagian C: Kasus

**C1.** Pertanyaan yang diajukan: keputusan apa yang diambil setelah melihat halaman ini, seberapa sering, dan angka mana yang pernah membuat pemilik bertindak. Usulan lima angka: penjualan bulan berjalan terhadap target, margin kotor, kas terhadap batas minimum, piutang lewat tempo, dan cukup stok bahan utama. Metrik lain dipindahkan ke lembar rincian, grafik dipangkas menjadi satu atau dua, dan daftar transaksi tetap di lembar data. Tawarkan percobaan satu bulan, lalu evaluasi bersama. Penilaian lebih tinggi bila jawaban menghormati permintaan pemilik (rincian tetap bisa dibuka) dan menyebut definisi KPI.

**C2.** Di model: tambahkan kendala produksi putih minimum sebesar permintaan pelanggan yang membeli beberapa produk, atau kaitkan batas produk lain dengan ketersediaan putih. Jalankan dua versi (dengan dan tanpa kendala) untuk mengukur selisih margin sebagai harga mempertahankan lini itu. Periksa juga apakah margin putih dihitung benar dan apakah ia memakai sumber daya yang memang langka. Di luar model: hubungan pelanggan, risiko pesaing masuk lewat produk dasar, pekerjaan karyawan, dan keputusan menaikkan harga atau menurunkan biaya putih. Keputusan menghentikan produk tidak boleh diambil hanya dari satu kali jalan Solver.

## Jawaban Studi Kasus (pertanyaan diskusi)

Hitung nilai melonggarkan tiap batas. Ubah satu batas, jalankan ulang, dan bandingkan tambahan margin dengan biayanya (cetakan tambahan, lembur). Pada batas 135 jam dan 50 aromaterapi, menambah cetakan saja tidak menambah margin: dengan batas aromaterapi dikembalikan ke 100, Solver tetap memilih 50 lusin, karena parafin dan jam yang membatasi. Cetakan baru bernilai setelah jam kerja ditambah. Lembur satu sampai beberapa jam layak diuji lebih dulu. Data yang dibutuhkan: kapasitas cetakan per minggu, jam nyata per lusin, lead time pewangi, biaya cetakan dan lembur, serta apakah permintaan aromaterapi bertahan. Perhatikan bahwa keputusan cetakan bersifat investasi, sehingga manfaatnya harus dihitung untuk banyak minggu.

## Catatan Penilaian Tugas Lapangan

| Aspek | Yang dinilai |
|---|---|
| Rumusan masalah | Variabel, tujuan, dan kendala jelas dan masuk akal |
| Kerapian | Input, proses, output terpisah; tidak ada angka tertanam di rumus |
| Kejujuran data | Angka terukur dan perkiraan dibedakan |
| Dashboard | Satu halaman, ada pembanding, status, dan tindakan |
| Validasi | Ada sel pengecekan dan masukan dari orang lapangan |
| Kesimpulan | Menyebut rekomendasi, kendala mengikat, dan asumsi rapuh |
