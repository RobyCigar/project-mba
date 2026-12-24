# Kunci Bab 7

> Semua angka adalah angka ilustrasi. Untuk soal konsep dan kasus, jawabanmu tidak harus sama kata per kata. Yang dinilai adalah alasannya.

## Bagian A: Konsep

**1. Stok dan cacat.** Semakin sedikit barang menunggu, semakin cepat hasil satu langkah dipakai langkah berikutnya. Cacat ditemukan saat penyebabnya masih ada dan masih diingat, dan jumlah barang yang terlanjur cacat lebih sedikit.

**2. Tiga waktu.** Process time: lama barang berubah atau dikerjakan di satu langkah, misalnya pendinginan 240 menit. Cycle time: selang antar hasil, misalnya satu set cetakan keluar tiap 2 jam bila ada dua set bergantian. Lead time: seluruh waktu dari awal sampai akhir termasuk menunggu, misalnya dari parafin datang sampai lilin diterima toko.

**3. Isi VSM.** Tiga dari: stok antar langkah, garis waktu, aliran informasi (pesanan dan jadwal), aliran dari pemasok sampai pelanggan, data proses per kotak.

**4. Orang menunggu.** Membuat stok tambahan memindahkan pemborosan menjadi inventory dan overproduction, yang biasanya lebih mahal: uang tertahan, ruang terpakai, dan cacat tersembunyi. Lebih baik bantu langkah lain, latih silang, atau kerjakan perawatan.

**5. Buat saat dipesan.** Permintaan jarang, sangat bervariasi, atau kustom, pelanggan mau menunggu selama lead time, dan menyimpan berisiko tidak laku.

**6. Membandingkan PCE.** Definisi waktu bernilai tambah, batas peta, dan jenis proses berbeda di tiap tempat. Perbandingan hanya adil kalau definisinya sama, dan yang paling pasti sama adalah pabrikmu sendiri sebelum dan sesudah.

**7. Ukuran penjaga.** Ia mendeteksi perbaikan yang dicapai dengan merusak hal lain. Contoh: utama hari stok barang jadi, penjaga persentase pesanan terlambat.

**8. Pisau di luar tempat.** Perilaku berulang menunjukkan tempat yang ditentukan mungkin jauh, sulit dijangkau, atau tidak sesuai tangan yang dipakai. Tanya pelakunya sebelum menegur.

## Bagian B: Hitungan dan Penerapan

### B1

```
permintaan per hari = 1.800 / 25 = 72 batang
takt time           = 450 x 60 / 72 = 375 detik
```

### B2

```
setengah jadi = 150 / 75 = 2 hari
barang jadi   = 600 / 75 = 8 hari
total         = 10 + 2 + 8 = 20 hari
lead time     = 20 x 450 + 300 = 9.300 menit
PCE           = 300 / 9.300 = 3,2%
```

### B3

(a) 360 / 90 = **4 hari**.

(b) 90 x 1,5 = **135 batang**. WIP harus turun 225 batang.

### B4

```
hemat = 9 detik x 120 x 24 = 25.920 detik = 7,2 jam per bulan
```

Penghematan bernilai uang kalau, misalnya, waktu itu mengurangi lembur yang dibayar, atau dipakai menambah hasil yang memang laku, atau menggantikan pekerjaan yang tadinya dibayar ke luar. Dua syarat yang masuk akal: waktunya terkumpul menjadi blok yang bisa dipakai, dan ada kegunaan nyata untuknya.

### B5

```
kartu = 80 x 3 x 1,2 / 60 = 4,8  ->  5 kartu
```

Dibulatkan ke atas, karena 4 kartu (240 unit) lebih kecil dari kebutuhan 288 unit. Setelah stabil, coba kurangi satu kartu sambil memantau kehabisan.

### B6

```
skor = (3 + 2 + 4 + 1 + 2) / 20 = 12 / 20 = 60%
```

Kandidat pertama butir bernilai 1. Sebelum memutuskan, periksa apakah ada butir keselamatan (butir itu didahulukan apa pun skornya), seberapa sering masing-masing gagal dalam beberapa audit, dan dampaknya pada mutu atau pekerjaan.

## Bagian C: Kasus

### C1. Cetak sekalian

```
batch 500: bertahan 500 / 40 = 12,5 minggu
           stok rata-rata 250 batang = Rp 1.000.000
batch 120: bertahan 120 / 40 = 3 minggu
           stok rata-rata 60 batang = Rp 240.000
```

Selisih uang tertahan rata-rata Rp 760.000 untuk satu warna. Kalikan dengan jumlah warna kalau kebiasaannya sama.

Data yang dibutuhkan: biaya gas dan waktu per sekali leleh (frekuensi naik dari sekitar sekali per 12,5 minggu menjadi sekali per 3 minggu), waktu bersih panci, pola pesanan (apakah bergerombol), kapasitas minimum panci yang aman dan mutunya pada isian kecil, serta seberapa sering stok lama rusak atau tidak laku.

Penyampaian: akui alasan hemat gas, hitung bersama, lalu usulkan percobaan pada satu warna dengan jalan mundur. Kalau biaya sekali leleh ternyata besar, batch menengah bisa lebih masuk akal.

### C2. Ruangan rapi, pesanan telat

| Kemungkinan | Data untuk menguji | Kalau benar |
|---|---|---|
| 5S tidak menyentuh penghambat utama | Peta aliran dan stok antar langkah | Perbaiki bottleneck atau antrean |
| Permintaan naik atau campuran produk berubah | Jumlah dan jenis pesanan per minggu | Tinjau takt dan kapasitas |
| Waktu 5S atau audit mengambil jam produksi, atau stok dipangkas terlalu jauh | Jam yang dipakai, catatan kehabisan bahan | Atur ulang jadwal dan batas stok |

Kemungkinan lain yang sah: alat rusak, pemasok terlambat, karyawan baru, atau cara menghitung "terlambat" berubah. Perbaikan pengukuran: jadikan pesanan tepat waktu dan lead time sebagai ukuran utama, skor 5S hanya ukuran pendukung.

## Tugas Lapangan: Rubrik

| Aspek | Bobot |
|---|---|
| Stok dihitung sendiri dan asumsi ditulis | 25% |
| Peta memuat proses, stok, informasi, dan garis waktu | 25% |
| Hitungan konsisten dengan definisi yang tertulis | 20% |
| Peta yang dituju realistis dengan ukuran penjaga | 20% |
| Refleksi jujur, termasuk pendapat ayah dan karyawan | 10% |
