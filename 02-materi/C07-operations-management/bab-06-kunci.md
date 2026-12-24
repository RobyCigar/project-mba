# Kunci Bab 6

Semua angka adalah angka ilustrasi. Untuk soal terbuka, jawaban lain yang beralasan tetap bisa benar.

## Bagian A: Konsep

1. Misalnya: cycle stock (parafin yang dibeli sekaligus), safety stock (sumbu cadangan), anticipation stock (lilin menjelang hari besar).
2. Stok tebal menutupi pemasok yang telat, cacat tinggi, dan jadwal yang berantakan, karena akibatnya tidak langsung terasa.
3. Kalau kritis, kehabisannya menghentikan seluruh produksi walaupun harganya kecil.
4. Service level per siklus adalah peluang tidak kehabisan dalam satu siklus pesan. Fill rate adalah porsi permintaan yang terpenuhi dari stok.
5. EOQ mengandaikan permintaan rata sepanjang tahun dan barang sisa bisa dipakai terus. Lilin musiman melanggar keduanya.

## Bagian B: Hitungan

### B1

```
H     = 20% x 60.000 = Rp 12.000
EOQ   = akar(2 x 1.200 x 80.000 / 12.000) = akar(16.000) = 126,5, sekitar 127 pak
Pesanan per tahun = 1.200 / 126,5 = 9,5 kali
Total biaya pesan dan simpan pada EOQ = sekitar Rp 1.518.000
Pada 300 pak = (1.200/300) x 80.000 + 150 x 12.000 = 320.000 + 1.800.000 = Rp 2.120.000
```

Kebiasaan 300 pak lebih mahal sekitar Rp 602.000 per tahun.

### B2

```
Harga 60.000, Q = 126,5:
  72.000.000 + 1.518.000 = Rp 73.518.000
Harga 57.000, H = 11.400, EOQ = 129,8 < 300, jadi Q = 300:
  Beli   = 1.200 x 57.000 = 68.400.000
  Pesan  = 4 x 80.000 = 320.000
  Simpan = 150 x 11.400 = 1.710.000
  Total  = Rp 70.430.000
```

Diskon menghemat sekitar Rp 3.088.000 per tahun. Terima kalau kas untuk Rp 17.100.000 per pesanan tersedia, ada ruang kering yang aman, dan desain kemasan tidak akan segera berubah.

### B3

```
Safety stock = 1,65 x 3 x akar(9) = 14,85, dibulatkan 15 gulung
ROP          = 8 x 9 + 15 = 87 gulung
```

### B4

```
sigma_total  = akar(9 x 3^2 + 8^2 x 1,5^2) = akar(81 + 144) = 15
Safety stock = 1,65 x 15 = 24,75, dibulatkan 25 gulung
ROP          = 72 + 25 = 97 gulung
```

Cadangan naik dari 15 menjadi 25 gulung hanya karena lead time tidak pasti. Memperbaiki keandalan pemasok bernilai.

### B5

```
Persediaan rata-rata = 60.000.000
Perputaran           = 360 / 60 = 6 kali
Hari persediaan      = 360 / 6 = 60 hari
```

## Bagian C: Kasus

### C1. Pewarna merah (studi kasus)

1. Data rata-rata, d = 0,4, sigma_d = 0,15, L = 8, sigma_L = 3:

```
Permintaan selama lead time = 0,4 x 8 = 3,2 kg
sigma_total  = akar(8 x 0,15^2 + 0,4^2 x 3^2) = akar(1,62) = 1,27 kg
Safety stock = 1,65 x 1,27 = 2,1 kg
ROP          = 3,2 + 2,1 = 5,3 kg
```

2. Di musim ramai pemakaian 0,7 kg per hari. Dengan sigma_d dan lead time sama, permintaan selama lead time 5,6 kg, sigma_total sekitar 2,14 kg, safety stock sekitar 3,5 kg, ROP sekitar 9,1 kg. Pakai ROP musim ramai sejak paling tidak satu lead time sebelum musim dimulai. Variasi pemakaian musim ramai juga perlu diukur sendiri.
3. Biaya yang terlewat: biaya simpan selama berbulan-bulan, kas yang tertahan (yang bisa dipakai membeli pewarna), ruang, risiko kebakaran, risiko mutu, dan biaya kehabisan bahan lain. Potongan 3% harus dibandingkan dengan semua itu.
4. Dua wadah atau kartu pesan dengan ROP tertulis, penanggung jawab, dan jadwal cek. Sampaikan sebagai cara meringankan beban ayah dan minta ia mengoreksi angkanya. Catatan: ROP 5 sampai 9 kg jauh di atas kebiasaan menunggu sekitar 2 kg.

### C2. Parafin borongan

Untuk: harga lebih murah, lebih sedikit urusan pesan, aman kalau pasokan terganggu. Menentang: kas tertahan, biaya simpan, risiko kebakaran dan mutu, menebak arah harga tidak bisa diandalkan. Data yang dikumpulkan: pemakaian bulanan, riwayat harga dan tanggal beli, lead time nyata, ruang aman, posisi kas menurut bulan, syarat bayar pemasok. Contoh aturan: beli normal mengikuti ROP dan jumlah pesan; pembelian lebih besar boleh kalau potongan melebihi perkiraan biaya simpan tambahan, stok tidak melewati batas ruang aman, dan kas setelah membeli masih cukup untuk pengeluaran yang sudah dijadwalkan. Jangan mendasarkan aturan pada tebakan harga.

## Catatan Penilaian Tugas Lapangan

Yang dinilai: satuan konsisten, kartu stok terisi dan dicocokkan dengan fisik, perkiraan diberi label, ROP memakai lead time nyata, kartu pesan bisa dipakai orang lain, dan refleksi menyebut selisih serta keputusan yang berubah.
