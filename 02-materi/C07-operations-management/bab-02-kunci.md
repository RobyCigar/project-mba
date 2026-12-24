# Kunci Bab 2. Pemetaan dan Analisis Proses

> Semua angka adalah angka ilustrasi. Untuk soal terbuka, alasan yang konsisten dengan pengamatan lebih penting daripada bentuk jawabannya.

## Bagian A: Konsep

**1. Batas proses.** Tanpa titik mulai, titik selesai, dan unit yang diikuti, peta melebar, waktu tidak bisa dibandingkan, dan orang membicarakan hal berbeda.

**2. Swimlane** memperlihatkan siapa mengerjakan, perpindahan tangan, dan ketergantungan pada satu orang.

**3.** As-is adalah cara kerja nyata sekarang. Should-be adalah cara menurut aturan atau ingatan. To-be adalah rancangan sesudah perbaikan.

**4.** Cycle time adalah selang antar keluaran nyata. Flow time adalah total waktu satu unit atau batch melewati proses. Takt time adalah selang yang dibutuhkan permintaan.

**5. Takt** hanya pembanding antara permintaan dan kemampuan. Kalau kemampuan kurang, yang diubah adalah proses, pembagian kerja, atau janji kepada pelanggan, bukan memaksa orang yang bekerja dekat bahan panas untuk terburu-buru.

**6.** Misalnya melelehkan ulang lilin cacat (dilihat dari wadah sisa) dan menunggu keputusan warna dari pemilik (dilihat dengan mencatat tiap kali pekerja berhenti bertanya).

**7.** Menyederhanakan atau mengotomatiskan langkah yang tidak perlu tetap membuang sumber daya.

**8.** Output harian ditentukan sumber daya pembatas. Mengurangi antrean di luar pembatas memendekkan flow time tanpa menambah kemampuan pembatas.

## Bagian B: Hitungan

### B1

```
Takt permintaan = 450 x 60 / 900 = 30 detik per batang
Cetak           = 900 / 0,90 = 1.000 batang
Takt produksi   = 27.000 / 1.000 = 27 detik per batang
```

Kesalahan umum: menghitung 900 x 1,10 = 990 batang. Dari 990 batang dengan cacat 10% hanya 891 yang baik.

### B2

```
Flow time = 20 + 30 + 45 + 15 + 120 + 90 + 40 = 360 menit
VA        = 30 + 15 + 120 + 40 = 205 menit
PCE       = 205 / 360 = 56,9%

Menunggu dipangkas separuh (45 + 90 = 135 menjadi 67,5):
Flow time = 292,5 menit
PCE       = 205 / 292,5 = 70,1%
```

### B3

```
Total kerja   = 20 + 35 + 25 + 15 + 30 = 125 detik
Orang minimum = 125 / 50 = 2,5 -> 3 orang (teoretis)
```

Dengan urutan tetap, tiga orang **tidak cukup**: P + Q = 55 detik melebihi takt, jadi orang pertama hanya P; Q + R = 60 detik, jadi orang kedua hanya Q; sisanya R + S + T = 70 detik, masih melebihi takt. Jadi perlu 4 orang: P (20), Q (35), R + S (40), T (30).

```
Cycle time = 40 detik (di bawah takt 50 detik)
Efisiensi  = 125 / (4 x 40) = 78,1%
```

Pelajaran: jumlah minimum teoretis belum tentu tercapai karena langkah tidak bisa dipecah sembarangan. Pilihan untuk kembali ke 3 orang: memecah atau menyederhanakan sebuah langkah, atau mengubah urutan bila secara teknis aman. Jawaban "3 orang" tanpa memeriksa penugasan belum lengkap.

### B4

```
Rata-rata semua   = 539 / 6 = 89,8 detik
Urutan data       = 78, 80, 82, 84, 85, 130
Median            = (82 + 84) / 2 = 83 detik
Tanpa no. 4       = 409 / 5 = 81,8 detik
```

Angka 81,8 detik (atau median 83) menggambarkan kerja normal untuk perencanaan. Angka 89,8 memperlihatkan dampak gangguan bila sering terjadi. Lakban habis adalah bahan perbaikan, misalnya cadangan di meja kemas.

### B5

```
RTY   = 0,96 x 0,90 x 0,98 = 0,8467 atau 84,7%
Lolos = 2.000 x 0,8467 = sekitar 1.693 unit
```

Periksa dulu langkah kedua (FPY 90%), sambil menimbang biaya kegagalan di tiap tahap.

## Bagian C: Penerapan dan Kasus

### C1. Flowchart pesanan

Contoh yang memadai:

```
(Mulai: pesanan diterima)
[Catat pesanan]
<Spesifikasi jelas?> -- tidak --> [Konfirmasi ke pelanggan] --> kembali ke pemeriksaan
<Stok jadi cukup?> -- ya --> [Siapkan kiriman]
<Bahan cukup?> -- tidak --> [Beli bahan] --> [Jadwalkan produksi]
[Produksi] -> [Periksa] -> [Kemas] -> [Siapkan kiriman]
[Kirim dan tagih]
(Selesai)
```

Yang dinilai: minimal dua keputusan, semua cabang berujung, dan kata kerja pada tiap langkah.

### C2. Pak Joko

Rencana yang baik mencakup:

- Sepakati tujuan dengan Pak Joko lebih dulu: membantu agar pesanan tidak terlambat, bukan mencari yang salah.
- Ikuti beberapa batch dan beberapa pesanan dari awal sampai akhir, termasuk aliran informasi sebelum produksi.
- Cari antrean, pembelian bahan mendadak, menunggu cetakan, pengerjaan ulang, dan keputusan yang hanya bisa diambil Pak Joko.
- Kumpulkan waktu kerja, waktu menunggu, jumlah cacat, tanggal pesan, janji, dan kirim.
- Libatkan karyawan menggambar peta, tunjukkan hasil lebih dulu kepada mereka, dan bahas proses, bukan nama.

## Catatan untuk Studi Kasus Studio Kanvas

Usulan yang paling murah diuji minggu depan biasanya formulir ringkas di awal atau papan status, karena tidak perlu negosiasi ulang dengan klien. Ukurannya: hari dari permintaan sampai kirim, jam menunggu per langkah, dan jumlah putaran revisi. Jawaban yang baik menyadari bahwa lembur editor hanya menyentuh 17 jam kerja, sedangkan sumber keterlambatan terbesar adalah 72 jam menunggu. Jawaban yang lebih baik lagi memisahkan menunggu yang dikendalikan tim dari menunggu yang dikendalikan klien.

## Catatan Penilaian Tugas Lapangan

| Aspek | Bobot | Ciri jawaban baik |
|---|---|---|
| Batas, SIPOC, dan peta as-is | 30% | Ada cabang, menunggu, dan sudah divalidasi pelaku |
| Data waktu | 25% | Berulang, gangguan dicatat terpisah |
| Pekerjaan tersembunyi | 20% | Konkret, menandai ketergantungan pada satu orang |
| Perbaikan | 25% | Format uji lengkap, ukuran sebelum dan sesudah, aman |
