# Kunci Bab 9

> Semua angka ilustrasi. Untuk soal konsep dan kasus, yang dinilai ketepatan alasan, bukan kesamaan kata.

## Bagian A: Konsep

**1.** Metrik pajangan tidak mengubah tindakan, misalnya total pengikut. Metrik keputusan punya batas dan tindakan, misalnya "kalau chat ke pesanan di bawah 25%, periksa 10 chat yang gagal".

**2.** Pembaginya berbeda. Pesanan dibagi chat menjawab pertanyaan lain daripada pesanan dibagi kunjungan.

**3.** ROAS memakai pendapatan. Biaya variabel, jasa agensi, retur, dan waktu belum dikurangkan. Sebagian penjualan juga mungkin terjadi tanpa iklan.

**4.** Paid CAC: biaya iklan dibagi pelanggan baru dari iklan. Blended: semua biaya akuisisi dibagi semua pelanggan baru, termasuk yang datang sendiri. Fully loaded: memasukkan waktu, alat, contoh, dan komisi.

**5.** Orang yang paling mudah diyakinkan terjangkau lebih dulu. Anggaran tambahan menjangkau orang yang kurang cocok atau menampilkan iklan berulang kepada orang yang sama.

**6.** Angka total mencampur pelanggan lama dan baru. Arus pelanggan baru bisa menutupi kelompok baru yang lebih cepat pergi.

**7.** Dua dari: memakai pendapatan bukan margin, churn dikira lebih rendah, horizon terlalu panjang, lupa biaya melayani, mengabaikan nilai waktu uang.

**8.** Atribusi membagi jasa penjualan yang sudah terjadi menurut aturan. Incrementality memperkirakan penjualan yang tidak akan terjadi tanpa kegiatan itu.

## Bagian B: Hitungan

### B1

```
CTR                  = 1.600 / 80.000              = 2%
CVR dari klik        = 48 / 1.600                  = 3%
CPM                  = 2.400.000 / 80.000 x 1.000  = Rp 30.000
CPC                  = 2.400.000 / 1.600           = Rp 1.500
CPA                  = 2.400.000 / 48              = Rp 50.000
ROAS                 = (48 x 120.000) / 2.400.000  = 2,4
ROAS impas           = 120.000 / 45.000            = sekitar 2,67
Sisa setelah iklan   = 48 x 45.000 - 2.400.000     = rugi Rp 240.000
```

ROAS 2,4 di bawah impas. Kampanye hanya layak kalau pembelian ulang cukup untuk menutup kekurangan.

### B2

```
Paid CAC     = 2.400.000 / 32                = Rp 75.000
CAC lengkap  = (2.400.000 + 800.000) / 32    = Rp 100.000
```

Paid CAC memakai anggapan bahwa seluruh 32 pelanggan baru berasal dari iklan.

### B3

```
LTV 4 bulan = (1,00 + 0,50 + 0,40 + 0,35) x 80.000 = 2,25 x 80.000 = Rp 180.000
Kumulatif: bulan 1 = 80.000; bulan 2 = 120.000; bulan 3 = 152.000
```

CAC Rp 150.000 tertutup pada bulan ke-3.

### B4

Margin kontribusi = 500.000 - 150.000 = Rp 350.000.

| Churn | LTV | LTV : CAC | Payback |
|---|---|---|---|
| 7% | Rp 5.000.000 | 2,5 | sekitar 5,7 bulan |
| 4% | Rp 8.750.000 | sekitar 4,4 | sekitar 5,7 bulan |

Payback sederhana tidak berubah karena tidak memperhitungkan churn. LTV sangat peka terhadap churn.

### B5

```
Pesanan di kelompok dikirimi = 1.500 x 8%   = 120
Tanpa promosi (perkiraan)    = 1.500 x 6%   = 90
Tambahan                     = 30 pesanan
Margin tambahan              = 30 x 60.000  = Rp 1.800.000
Biaya kirim                  = 1.500 x 700  = Rp 1.050.000
Hasil bersih                 = Rp 750.000
```

Nilai tambah: menyebut bahwa hasil perlu diuji ulang karena bisa dipengaruhi kebetulan.

## Bagian C: Kasus

**C1.** Contoh data: asal pengikut baru (kampanye, undian, organik), kecocokan lokasi dan segmen, klik ke toko, jumlah chat baru, sumber pembeli baru, waktu balas. Percobaan yang baik punya satu perubahan, ukuran funnel (misalnya chat per seribu tayangan), lama uji, dan keputusan. Nilai rendah bila hanya menyarankan menambah konten.

**C2.** Risiko: biaya model terkonsentrasi, sehingga margin pelanggan berat bisa negatif dan biaya melonjak kalau pemakaian mereka naik. Hitung margin per pelanggan dulu. Pilihan contoh: (1) kuota wajar dengan biaya tambahan di atasnya: adil bagi pelanggan ringan, pelanggan berat bisa keberatan, jadi beri pemberitahuan dan masa transisi; (2) paket bertingkat; (3) menurunkan biaya teknis (model lebih murah untuk tugas sederhana, penyimpanan hasil): pelanggan tidak terganggu, tetapi mutu perlu diuji. Harga model cek yang terbaru.

## Catatan Tambahan

Kesalahan yang paling sering pada B1 sampai B4 adalah memakai pendapatan sebagai pengganti margin kontribusi, dan lupa membandingkan hasil dengan titik impas. Pada jawaban kasus, sebutkan juga data apa yang belum tersedia dan bagaimana mendapatkannya. Jawaban yang menyatakan keterbatasan sampel lebih baik daripada yang menyimpulkan terlalu tegas.

## Tugas Lapangan

Dinilai dari definisi tahap yang jelas, sumber data yang bisa ditelusuri, CAC berdefinisi tertulis, penggunaan margin kontribusi, dan percobaan yang punya batas keputusan. Data yang sedikit tidak mengurangi nilai kalau keterbatasannya diakui.
