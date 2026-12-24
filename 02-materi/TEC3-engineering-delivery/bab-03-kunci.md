# Kunci Bab 3

## Bagian A: Konsep

**1.** Keputusan arsitektur ditandai oleh banyaknya bagian yang bergantung padanya, mahal atau lambat diubah, dan menutup atau membuka pilihan selama bertahun-tahun. Contoh arsitektur: tempat dan bentuk penyimpanan data pesanan. Contoh yang bukan: warna tombol atau nama fungsi, karena bisa diubah dalam hitungan jam tanpa akibat lanjutan.

**2.** Contoh jawaban: "Menambah satu metode pembayaran baru selesai dalam tiga hari kerja oleh satu pengembang tanpa mengubah layar pencatatan pesanan." Unsur yang dinilai: situasi atau rangsangan, tanggapan yang diharapkan, dan ukuran yang bisa diperiksa. Angka apa pun boleh bila beralasan.

**3.** Satu kesatuan yang dirilis berarti satu hal dipantau, satu tempat mencari kesalahan, dan tanpa kerumitan jaringan antarbagian, sementara batas modul menjaga kemungkinan dipisah kelak. Alasan gugur bila beberapa tim saling menunggu untuk merilis, bila satu bagian punya beban atau kebutuhan keandalan yang jauh berbeda, atau bila batas modul tidak lagi dipatuhi.

**4.** Pintu dua arah bisa dibalik murah, jadi diputuskan cepat. Pintu satu arah sulit dibalik, jadi layak diperiksa. Cara mengubahnya: membungkus layanan luar dalam satu modul, menyediakan ekspor data dalam format umum, menunda sampai informasi cukup, atau membayar sedikit untuk menjaga pilihan.

**5.** Yang sering hilang: pilihan yang ditolak beserta alasannya dan pemicu tinjau. Tanpa itu, orang berikutnya mengulang perdebatan, membongkar keputusan yang masih benar, atau mempertahankan keputusan yang dasarnya sudah gugur.

## Bagian B: Hitungan

**6.**

```
P per bulan = 0,5 + 5 x 0,15 + 0,003u = 1,25 + 0,003u
Q per bulan = 0,6 + 12 x 0,15 + 0,001u = 2,4 + 0,001u
Titik impas: 0,002u = 1,15, u = 575 usaha
Selisih pasang = (120 - 40) x 0,15 = 12
Pada u = 1.500: P = 5,75 dan Q = 3,9, hemat 1,85 per bulan
Pengembalian = 12 / 1,85 = sekitar 6,5 bulan
```

**7.**

```
0,999 x 0,995 x 0,99 = 0,9841 (sekitar 98,4%)
Waktu mati = (1 - 0,9841) x 730 = sekitar 11,6 jam per bulan
```

Perbaiki komponen 99% lebih dulu, karena sendirian menyumbang sekitar 7,3 jam. Pertimbangkan juga biaya perbaikan dan kemungkinan membuat komponen itu tidak wajib (misalnya pesanan tetap tersimpan saat komponen itu mati).

**8.**

```
X = 0,40x5 + 0,35x2 + 0,25x3 = 3,45
Y = 0,40x3 + 0,35x4 + 0,25x4 = 3,60
```

Misalkan bobot kecepatan w, biaya 25%, perawatan 0,75 - w:

```
X = 5w + 2(0,75 - w) + 0,75 = 3w + 2,25
Y = 3w + 4(0,75 - w) + 1,00 = 4 - w
3w + 2,25 = 4 - w  ->  w = 43,75%
```

Selisih awal tipis dan peringkat berbalik hanya dengan menaikkan bobot kecepatan sekitar 4 poin, jadi keputusan belum kokoh.

**9.**

```
Biaya membangun sekarang = 12 + 10 x 0,4 = 16
Peluang impas = 16 / 32 = 50%
```

Bangun sekarang hanya bila peluang dibutuhkan lebih dari separuh, dengan catatan soal kas dan sebaran hasil.

**10.**

```
Biaya total    = 120 x 250 x Rp40 = Rp1.200.000 per bulan
Biaya per usaha = 250 x Rp40 = Rp10.000
Persentase      = 10.000 / 60.000 = 16,7%
Batas 15%       = Rp9.000, yaitu 225 pesan per usaha
```

Rata-rata sudah melewati batas. Pilihannya: paket dengan batas, harga bertingkat, mengurangi panggilan yang tidak perlu, atau mengubah batas 15% dengan sadar. Pemakai berat perlu dilihat terpisah dari rata-rata.

## Bagian C: Kasus

**11.** Pendorong: pencatat tidak terbiasa mengetik, sinyal tidak stabil, tidak ada teknisi tetap, data produksi dipakai pemilik untuk keputusan, biaya terbatas. Skenario contoh: (a) karyawan mencatat satu batch dalam kurang dari 30 detik dengan paling banyak empat ketukan atau pilihan; (b) catatan yang dibuat saat sinyal putus tidak hilang dan terkirim sekali. Bentuk yang wajar: solusi paling sederhana, misalnya formulir di platform terkelola atau tanpa kode yang mendukung luring, atau bahkan lembar kertas yang dimasukkan sore hari sebagai langkah percobaan. Server sendiri tidak disarankan karena tidak ada perawat. Dikorbankan: fleksibilitas laporan, keterikatan pada vendor, fitur canggih. Harus ada ekspor data dan pemicu tinjau. Jawaban yang baik tidak mengarang takaran atau proses pabrik; ia bertanya kepada Pak Hasan.

**12.** Pimpin dengan pertanyaan: masalah apa yang terukur sekarang, pertumbuhan apa yang diharapkan dan atas bukti apa, apa pilihan paling sederhana, berapa jam rawat tambahan, apa yang tidak dikerjakan selama enam minggu. Keputusan wajar: jangan memecah sekarang; rapikan batas modul secara bertahap, ukur kinerja, dan catat ADR. Pemicu tinjau contoh: usaha aktif mendekati angka tertentu, waktu tanggap melewati skenario mutu, atau ada pengembang kedua yang saling menunggu untuk merilis. Akui motivasi belajar Bayu dan sediakan spike berbatas waktu bila perlu.

## Penjelasan Tambahan

- Angka platform, server, dan model AI di bab hanya ilustrasi. Untuk tugas lapangan, ambil tarif terbaru dari halaman resmi dan catat tanggalnya.
- Perkalian ketersediaan menganggap gangguan saling bebas. Bila komponen berbagi penyedia, gangguan bisa bersamaan dan hasilnya berbeda.
- Titik impas biaya bulanan berbeda dengan titik impas total selama periode; yang kedua ikut memasukkan biaya pasang dan lama pemakaian.

## Rambu Pemeriksaan Esai

Jawaban soal 11 dan 12 baik bila:

1. Berangkat dari pengguna, kondisi pemakaian, dan jumlah perawat, bukan dari nama teknologi.
2. Memberi skenario mutu dengan ukuran.
3. Menyebut apa yang dikorbankan.
4. Memilih langkah sederhana yang bisa dibalik dan menulis pemicu tinjau.
5. Memperlakukan pengembang dan anggota keluarga sebagai sumber pengetahuan, bukan hambatan.

Kurangi nilai bila hanya menyebut "pakai yang modern" atau "terserah pengembang".

## Catatan Penilaian

Total 100: Bagian A 25 (lima soal, masing-masing 5), Bagian B 45 (lima soal, masing-masing 9), Bagian C 30 (dua soal, masing-masing 15). Cara benar tetapi salah hitung mendapat separuh nilai soal itu. Pembulatan wajar diterima.
