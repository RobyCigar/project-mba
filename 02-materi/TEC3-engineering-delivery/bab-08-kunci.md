# Kunci Bab 8

## Bagian A: Konsep

**1.** Lead time permintaan: dari permintaan diterima sampai bisa dipakai. Cycle time: dari mulai dikerjakan sampai selesai. Lead time perubahan: dari commit sampai produksi. Tanpa garis tertulis, angka tidak bisa dibandingkan antarwaktu dan bisa bergeser diam-diam.

**2.** Waktu penyelesaian biasanya miring; rata-rata ditarik oleh pekerjaan yang sangat lama. Median menunjukkan pekerjaan khas, persentil 85 memberi batas yang biasanya tidak terlampaui sehingga cocok untuk janji.

**3.** Kecepatan bisa naik dengan mengorbankan pemeriksaan. Kestabilan bisa tampak baik karena hampir tidak pernah merilis. Membaca keduanya mencegah perbaikan semu.

**4.** Orang akan memoles angka: memecah tugas tanpa nilai, menyembunyikan kegagalan, memilih tugas mudah. Kerja sama rusak karena hasil bergantung pada seluruh sistem, bukan satu orang.

**5.** Ia mengatakan sebagian besar lead time adalah menunggu, sehingga peluang perbaikan ada di antrean dan serah antar tahap. Ia tidak mengatakan orang malas, dan tidak menunjukkan mutu atau nilai hasil.

## Bagian B: Hitungan

**6.**

```
Jumlah     = 96
Rata-rata  = 96 / 12 = 8 hari
Median     = (5 + 6) / 2 = 5,5 hari
Posisi p85 = bulatkan ke atas (0,85 x 12 = 10,2) = 11
Persentil 85 = 14 hari
```

Contoh kalimat: "Biasanya sekitar lima sampai enam hari, dan sebagian besar selesai dalam dua minggu. Kalau melewati itu, kami kabari." Pekerjaan 32 hari perlu dibaca tersendiri.

**7.**

```
Frekuensi         = 18 / 6 = 3 rilis per minggu
Tingkat kegagalan = 3 / 18 = 16,7%
Median pemulihan  = 50 menit
Satu gagal lagi   = 4 / 18 = 22,2%
```

**8.**

```
Lead time rata-rata = 12 / 4 = 3 minggu
WIP untuk 2 minggu  = 2 x 4 = 8
```

Asumsi (cukup satu): throughput tetap, arus masuk dan keluar kira-kira seimbang, satuan konsisten, tidak banyak pekerjaan dibatalkan tanpa dicatat.

**9.**

```
Lead time  = 1,5 + 4 + 3 + 1,5 = 10 hari
Efisiensi  = 1,5 / 10 = 15%
Sesudah    = 10 - 2,5 = 7,5 hari
Efisiensi  = 1,5 / 7,5 = 20%
```

**10.**

```
Biaya per kegagalan = (3 + 4) x 0,15 = Rp1,05 juta
Sebulan             = 4 x 1,05       = Rp4,2 juta
Penghematan         = 25% x 4,2      = Rp1,05 juta per bulan
Investasi           = 40 x 0,15      = Rp6 juta
Balik modal         = 6 / 1,05       = sekitar 5,7 bulan
```

Tidak tercakup (cukup dua): perawatan pengujian, kepercayaan pengguna yang hilang, kerugian pengguna selama gangguan, manfaat rasa aman untuk merilis, ketidakpastian perkiraan seperempat.

## Bagian C: Kasus

**11.** Jawaban baik menolak papan peringkat: jumlah tiket mudah dimainkan, menghukum yang membantu orang lain atau mengambil tugas sulit, dan mempermalukan di ruang kerja. Akui kekhawatirannya sah. Tawarkan: ringkasan bulanan tingkat tim (lead time median dan p85, rilis, kegagalan, pemulihan), demo mingguan atas hasil yang bisa dipakai, daftar pekerjaan macet beserta penghambatnya, dan ukuran hasil bagi pengguna. Masalah kinerja perorangan dibicarakan langsung dan pribadi.

**12.** Diagnosis: periksa apakah definisi berubah; kelompokkan pekerjaan menurut jenis dan ukuran; baca keenam rilis gagal satu per satu; cek apakah tinjauan atau pengujian dilewati; cek lama pemulihan dan waktu sampai diketahui; cocokkan keluhan dengan rilis.

```
Sebelum : 1 / 10 = 10%
Sesudah : 6 / 25 = 24%
```

Datanya masih kecil, tetapi kenaikan yang disertai keluhan tidak boleh ditunggu. Langkah sementara: wajibkan tinjauan dan uji untuk alur utama, perkecil perubahan berisiko, pastikan pembatalan bisa dilakukan, jadikan tingkat kegagalan metrik pengaman, tanpa menyalahkan orang. Tinjau lagi dalam empat minggu.

## Penjelasan Tambahan

- Cara menghitung persentil berbeda antar alat. Jawaban dengan metode lain diterima bila metodenya disebut.
- Persentil dari 12 data praktis ditentukan oleh satu atau dua pekerjaan; perlakukan sebagai petunjuk kasar.
- Pada soal 10, penghematan bergantung pada perkiraan yang belum terbukti. Periksa ulang setelah beberapa bulan.

## Rambu Pemeriksaan Esai

1. Membedakan pengukuran sistem dari penilaian orang.
2. Meminta data dan definisi sebelum menyimpulkan.
3. Menyebut metrik pengaman dan hasil bagi pengguna.
4. Memberi langkah konkret dengan pemilik dan tenggat.
5. Tidak mengusulkan pengawasan yang berlebihan atau menghapus kejadian buruk dari catatan.

## Catatan Penilaian

Total 100: Bagian A 25 (lima soal, masing-masing 5), Bagian B 45 (lima soal, masing-masing 9), Bagian C 30 (dua soal, masing-masing 15). Cara benar tetapi salah hitung mendapat separuh nilai soal itu. Pembulatan wajar diterima.
