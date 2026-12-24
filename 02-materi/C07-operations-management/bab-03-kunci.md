# Kunci Bab 3

> Semua angka adalah angka ilustrasi. Untuk soal terbuka, alasan yang konsisten dengan data lebih penting daripada bentuk jawaban.

## Bagian A: Konsep

**1.** Itu ukuran wadah. Kapasitas operasi butuh satuan waktu (berapa batch per hari), lama siklus, dan campuran produk.

**2.** Utilisasi membandingkan output dengan design capacity (atau waktu terpakai dengan waktu tersedia). Efisiensi membandingkan output dengan effective capacity, yang sudah memperhitungkan jeda terencana.

**3.** Output ditentukan bottleneck. Waktu yang dihemat di tempat lain hanya menjadi waktu menganggur atau tumpukan. Ia tetap bisa berguna kalau waktu itu dipindahkan untuk membantu bottleneck atau mengurangi biaya.

**4.** Identify, exploit, subordinate, elevate, ulangi. Exploit didahulukan karena memakai sumber daya yang sudah ada, murah, dan cepat. Membeli alat sebelum menutup waktu terbuang bisa berarti membeli sesuatu yang tidak diperlukan.

**5.** Kebijakan: kemas hanya dilakukan sore. Keterampilan: hanya satu orang boleh menentukan warna.

**6.** Buffer mencegah bottleneck kehabisan kerja ketika hulu terganggu. Di pabrik lilin buffer sebaiknya bahan yang sudah ditimbang dan alat yang siap, bukan cairan panas yang menunggu lama, karena boros energi dan berisiko.

**7.** Rata-rata jangka cukup panjang, sistem stabil, satuan konsisten, dan batas sistem sama.

**8.** Ketika permintaan lebih kecil daripada kapasitas sumber daya paling ketat.

## Bagian B: Hitungan

### B1

```
Utilisasi = 357 / 500 = 71,4%
Efisiensi = 357 / 420 = 85,0%
```

### B2

```
Panci         = 450 / 30      = 15 batch = 900 batang
Cetakan       = 2 x 450 / 150 = 6 batch  = 360 batang
Orang pertama = 450 / 45      = 10 batch = 600 batang
Orang kedua   = 450 / 36      = 12,5 batch = 750 batang
```

Bottleneck: cetakan, 360 batang per hari.

```
Utilisasi panci = 6 x 30 / 450 = 40%
```

### B3

```
3 set: 3 x 450 / 150 = 9 batch  = 540 batang -> pembatas cetakan
4 set: 4 x 450 / 150 = 12 batch = 720 batang, tetapi orang pertama hanya 600
```

Dengan satu set tambahan, kapasitas 540 batang. Dengan dua set tambahan, 600 batang, pembatas pindah ke orang pertama. Set keempat hanya menambah 60 batang kecuali tugas orang pertama dipindahkan sebagian.

### B4

```
Flow time = 1.200 / 400 = 3 hari
WIP target = 400 x 1,5 = 600 batang
```

### B5

```
Laju bottleneck = 300 / 400 = 0,75 batang per menit
Hilang per hari = 40 x 0,75 = 30 batang
Nilai per bulan = 30 x 2.000 x 24 = Rp 1.440.000
```

## Bagian C: Penerapan dan Kasus

### B6

```
Tambahan terjual   = 380 - 300 = 80 unit per hari
Margin per bulan   = 80 x 1.200 x 25 = Rp 2.400.000
Balik modal        = 12.000.000 / 2.400.000 = 5 bulan
```

Kesalahan umum: memakai 150 unit (balik modal 2,7 bulan), padahal 70 unit tidak punya pembeli. Yang belum dihitung, pilih dua: upah atau energi tambahan yang tidak masuk margin, biaya pasang dan perawatan, modal kerja untuk bahan dan piutang, ketidakpastian permintaan, tempat, dan nilai waktu uang.

### C1

Jawaban yang baik memuat hal berikut.

- Data: lama cetakan terpakai per batch, jumlah set, jam menunggu karyawan, jumlah pesanan telat dan sebabnya, permintaan per minggu.
- Diagnosis awal: cetakan kemungkinan bottleneck. Karyawan yang menunggu menunjukkan orang tambahan tidak akan menaikkan output. Tumpukan di meja kemas sampai sore lebih mirip kebijakan mengemas sekali jalan, yang memperpanjang lead time dan perlu diperbaiki terpisah.
- Tindakan: hitung kapasitas, tutup waktu cetakan terbuang, kemas beberapa kali sehari, baru hitung set cetakan tambahan.
- Penyampaian: tunjukkan hitungan sebagai perlindungan uang Pak Joko, bukan menyalahkan usulnya, dan ajak uji dua minggu dengan ukuran ketepatan kirim.

### C2

Contoh rancangan.

1. Tulis daftar periksa mutu bersama pendiri dan bedakan video rutin dari video berisiko (klien baru, klaim produk, isu sensitif, hak cipta).
2. Minggu pertama: editor senior memeriksa dulu dengan daftar periksa, pendiri tetap memeriksa semua, lalu catat perbedaan penilaian.
3. Minggu kedua: editor menyetujui video rutin, pendiri memeriksa sampel dan semua yang berisiko.
4. Ukuran: video selesai per minggu, jumlah video menunggu, jam review pendiri, persentase revisi dari klien, kesalahan yang lolos.
5. Aturan berhenti: kalau ada kesalahan serius yang lolos, kembali ke cara lama dan perbaiki daftar periksa.

Ingat bahwa output maksimum dibatasi edit akhir (12 video per minggu), jadi jangan menjanjikan 20.
