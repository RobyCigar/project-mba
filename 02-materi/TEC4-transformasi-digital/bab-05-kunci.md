# Kunci Bab 5

## Bagian A: Konsep

**1.** Otomasi menjalankan instruksi persis dan berulang. Kalau cara kerja belum disepakati, yang diprogram hanya salah satu versi, dan orang lain mengerjakan versinya sendiri di luar sistem. Contoh: sebagian pesanan dicatat saat masuk dan sebagian malam hari; konfirmasi otomatis lalu menjanjikan stok yang sudah dipakai pesanan yang belum tercatat.

**2.** Pemicu, data, aturan, aksi, pengecualian. Data nyata tidak selalu lengkap dan wajar. Tanpa jalur pengecualian, kasus yang tidak cocok berhenti diam-diam atau diproses salah, lalu dikerjakan lewat chat dan ingatan.

**3.** Perubahan di dua tempat bisa saling menimpa, atau menghasilkan duplikat, tanpa ada yang tahu versi mana yang benar. Aturan: satu sistem sumber per jenis data, alirkan satu arah, dan tujuan tidak mengubah data itu.

**4.** Langkah yang idempoten menghasilkan satu akibat walau dijalankan berkali-kali. Saat sambungan mencoba ulang setelah putus, tanpa sifat ini toko bisa menerima faktur atau pesan ganda. Caranya memeriksa kunci unik sebelum membuat.

**5.** Kegagalan berisik segera diperbaiki, sedangkan yang diam menumpuk kerusakan sambil orang mengira semuanya jalan. Deteksi: rekonsiliasi jumlah berkala, detak harian, peringatan bila data kosong atau usang (dua saja cukup).

## Bagian B: Hitungan

**6.**

```
Sebelum   = 80 x 12 / 60 = 16 jam
Periksa   = 80 x 3 = 240 menit
Kecuali   = 5% x 80 = 4 x 16 = 64 menit
Sesudah   = (240 + 64) / 60 + 1 = 6,07 jam
Dihemat   = 16 - 6,07 = 9,93 jam per bulan
```

**7.**

```
Nilai waktu    = 9,93 x 30.000 = 298.000
Manfaat bersih = 298.000 - 150.000 = 148.000 per bulan
Payback        = 1.200.000 / 148.000 = 8,1 bulan
```

Asumsi yang berpengaruh, misalnya: nilai jam hanya nyata bila waktunya dipakai; tingkat pengecualian (kalau 20%, ada 16 kasus atau 256 menit, hemat turun menjadi sekitar 6,7 jam dan manfaat bersih sekitar 52.000); volume transaksi; perawatan. Jawaban yang menyebut dua asumsi beserta arah pengaruhnya sudah baik.

**8.**

```
Keandalan  = 0,98^5 = 0,904
Tersangkut = 200 x 9,6% = sekitar 19 pesanan
```

Rancang antrean pengecualian dengan penanggung jawab, log per langkah, pemberitahuan, coba ulang terbatas, rekonsiliasi, dan jalur manual. Pertimbangkan juga memperpendek rantai. Hitungan mengandaikan kegagalan saling bebas.

**9.**

```
A = 5x0,30 + 2x0,25 + 2x0,20 + 3x0,25 = 3,15
B = 3x0,30 + 5x0,25 + 4x0,20 + 4x0,25 = 3,95
```

B lebih dulu. Kejelasan 2 pada A berarti aturannya belum bisa ditulis sehingga orang baru bisa mengerjakannya. Langkah berikutnya bagi A adalah menyepakati dan menjalankan aturan manual, lalu menilai ulang. Jam hemat yang tinggi tidak menutupi aturan kabur.

**10.** (a) Konfirmasi otomatis, Dina melihat ringkasan. (b) Menunggu persetujuan Dina. (c) Menunggu keputusan Pak Hasan. (d) Masuk daftar tinjauan produksi. Contoh hal yang belum jelas: pesanan yang memenuhi dua baris (warna khusus sekaligus di atas Rp2 juta, atau menunggak), stok tidak cukup tidak punya baris, batas waktu persetujuan dan pengganti tidak disebut. Usul: aturan yang paling ketat menang, dan "habis waktu" berarti ditahan.

## Bagian C: Kasus

**11.** Alur yang disarankan: sales mengisi formulir (kode pelanggan, kode produk, jumlah, tanggal) lalu baris pesanan berstatus "masuk"; Dina memeriksa stok jadi dan konfirmasi; bila perlu produksi, lembar batch memuat kode produk dan versi resep saja. Takaran tidak ada di formulir, spreadsheet pesanan, log, atau layanan penghubung; Pak Hasan atau orang yang ditunjuk membukanya dari tempat terpisah. Pengecualian: warna khusus masuk tinjauan Pak Hasan. Jalur manual: formulir cetak dan buku pesanan, dimasukkan kemudian oleh satu orang dengan pemeriksaan ganda. Jawaban yang baik menerima keberatan Pak Hasan sebagai syarat rancangan dan menyebut salinan darurat takaran sebagai pembicaraan terpisah yang keputusannya ada pada beliau.

**12.** Versi pertama: AI membaca chat dan mengisi draf pesanan; orang memeriksa pelanggan, produk, jumlah, harga, dan tanggal sebelum disimpan; faktur dibuat dari pesanan yang disetujui dan dikirim setelah dilihat orang. Pengecualian: pesan ambigu, produk tidak dikenal, permintaan diskon atau ganti rekening, pesan yang berisi "instruksi" kepada sistem. Teks pelanggan diperlakukan sebagai data. Harga diambil dari daftar resmi, bukan dari chat. Periksa persetujuan klien dan ketentuan data layanan AI. Uji: kasus normal, satuan membingungkan, pesan ganda, perubahan jumlah, pembatalan, layanan mati; pakai data contoh, lalu jalan sejajar bertanggal akhir. Kriteria memperluas, ditetapkan di awal: misalnya sekian ratus pesanan dengan koreksi di bawah ambang yang disepakati, tanpa kesalahan harga, dan hanya untuk jenis pesanan sederhana.

## Penjelasan Tambahan

Skor berbobot mudah dipelintir agar kandidat favorit menang. Minta orang kedua memberi nilai secara terpisah, lalu bicarakan selisih yang besar. Pada hitungan hemat, sering terlupa perawatan dan pemeriksaan; jawaban yang menganggap waktu sesudah otomasi nol perlu diperbaiki. Titik impas volume lebih informatif daripada payback bila usaha bersifat musiman.

## Rambu Pemeriksaan Esai

- Alur disebut lengkap: pemicu, data, aturan, aksi, pengecualian.
- Ada titik pemeriksaan manusia pada aksi yang sulit dibatalkan.
- Ada jalur manual, cara mematikan, dan pemilik.
- Rahasia dan data pribadi tidak dialirkan lebih dari perlu.
- Angka diberi label dugaan atau hasil ukur.
- Tidak mengusulkan alat sebelum proses jelas.

## Catatan Penilaian

- A (25): 5 butir x 5. Konsep tepat 3, contoh atau alasan 2.
- B (45): 5 butir x 9. Cara hitung atau alasan 5, hasil 2, tafsiran 2.
- C (30): 2 butir x 15. Rancangan alur 6, keamanan dan pengecualian 5, kepekaan terhadap orang dan kelayakan 4.
