# Kunci Bab 1

> Semua angka ilustrasi terpisah. Untuk soal konsep dan kasus, yang dinilai adalah ketepatan alasan, bukan kesamaan kata.

## Bagian A: Konsep

**1.** Aturan ditulis orang secara eksplisit, misalnya "peringatkan kalau parafin di bawah 50 kg". ML mempelajari pola dari contoh, misalnya mengenali lilin retak dari ribuan foto berlabel, karena aturan visualnya sulit ditulis.

**2.** Training adalah proses menyesuaikan parameter model dengan data. Inference adalah memakai model jadi. Yang terjadi setiap kali pengguna bertanya adalah inference.

**3.** Model memperkirakan kelanjutan teks yang masuk akal menurut pola, bukan memeriksa kebenaran. Ketika informasi kurang, ia tetap bisa menghasilkan teks fasih.

**4.** Ketika kejadian jarang, model yang tidak pernah menandai apa pun sudah berakurasi tinggi. Perlu presisi, recall, dan biaya kesalahan.

**5.** Peluang: biaya memulai turun, tim kecil bisa membangun fitur yang dulu mahal. Akibat: pesaing memakai model yang sama sehingga fitur mudah ditiru, dan usaha bergantung pada penyedia.

**6.** Berapa lama mengerjakan dari nol, berapa lama memeriksa hasil AI, dan apa akibat kesalahan yang lolos.

**7.** Pencarian bisa mengambil dokumen yang salah atau usang, dokumennya sendiri bisa keliru, dan model masih bisa menambahkan hal yang tidak ada di dokumen.

**8.** Kesalahan atau prompt injection bisa menjadi tindakan nyata (mengirim, menghapus, membayar). Akses harus sesempit kebutuhan, dengan persetujuan manusia untuk tindakan yang sulit dibatalkan.

## Bagian B: Hitungan

### B1

| | Retak | Tidak retak | Total |
|---|---|---|---|
| Ditandai | 60 | 90 | 150 |
| Tidak ditandai | 20 | 1.830 | 1.850 |
| Total | 80 | 1.920 | 2.000 |

```
Akurasi = (60 + 1.830) / 2.000 = 94,5%
Presisi = 60 / 150             = 40%
Recall  = 60 / 80              = 75%
```

Tanpa menandai apa pun: 1.920 / 2.000 = 96%. Akurasinya lebih tinggi daripada model, tetapi tidak menangkap satu pun lilin retak.

### B2

Dengan model: 20 x Rp 150.000 + 90 x Rp 10.000 = Rp 3.000.000 + Rp 900.000 = **Rp 3.900.000**. Tanpa model: 80 x Rp 150.000 = **Rp 12.000.000**. Model lebih murah Rp 8.100.000 walaupun akurasinya lebih rendah. Biaya membangun dan menjalankan model belum dihitung.

### B3

0,97 pangkat 8 = sekitar 78,4%. Bermasalah sekitar 21,6% dari 200, yaitu sekitar 43 pesanan. Dengan 99,5%: sekitar 96,1%, atau sekitar 8 pesanan bermasalah. Perbaikan kecil per langkah berdampak besar pada rangkaian panjang.

### B4

Model: (5 + 10 + 10 + 5) / 4 = **7,5 lusin**. Baseline: (5 + 20 + 10 + 20) / 4 = **13,75 lusin**. Model lebih baik pada sampel ini, tetapi empat titik terlalu sedikit dan belum mencakup musim ramai.

### B5

Dari nol: 40 x 15 = 600 menit. Dengan AI: 90 + 40 x 4 + 10 x 15 = 90 + 160 + 150 = 400 menit. Hemat **200 menit** (sekitar 3,3 jam).

### B6

- (a) Aturan. Harus persis dan bisa diaudit.
- (b) LLM dengan pemeriksaan sampel. Bahasa bebas dan kesalahan ringkasan bisa dicek.
- (c) Orang. Keputusan tentang orang, risiko bias. AI paling jauh membantu merapikan informasi.
- (d) Aturan. Tanggal jatuh tempo jelas. LLM boleh menyusun kalimatnya.
- (e) Gabungan: rata-rata atau pola tahun lalu ditambah penilaian orang yang berpengalaman. ML kalau riwayat data sudah cukup.

## Bagian C: Kasus

**C1.** Dengan prevalensi 1 dari 1.000, sistem yang tidak pernah menandai apa pun akurat 99,9%, lebih tinggi daripada klaim 99%. Pertanyaan: (1) berapa presisi dan recall, (2) diuji pada data apa dan seberapa mirip dengan data klien, (3) berapa alarm per hari dan siapa memeriksanya, (4) bagaimana ambang diatur dan apa dampaknya, (5) bagaimana data disimpan dan siapa bertanggung jawab atas kesalahan (cek aturan terbaru). Pertanyaan tentang pembaruan model, biaya, dan penghentian kontrak juga sah. Uji kecil: ambil data historis klien yang sudah berlabel dengan izin, jalankan sistem tanpa memengaruhi keputusan nyata, hitung presisi, recall, dan biaya, bandingkan dengan aturan sederhana, dan tetapkan target sebelum melihat hasil.

**C2.** Kekeliruan: model tidak bisa belajar dari pengetahuan yang belum pernah direkam, keterampilan Pak Hasan mencakup penilaian visual dan penyesuaian terhadap bahan yang berubah, dan menyebut ia "tidak perlu" merusak kerja sama. Yang bisa dilakukan: catat tiap batch (takaran, suhu, bahan, supplier, hasil, masalah), foto contoh warna dengan pencahayaan seragam, minta Pak Hasan menjelaskan keputusan saat menyimpang dari takaran, lalu uji apakah orang lain bisa mengulang hasil dengan catatan itu. Lindungi catatan resep. Kepada ayah: sampaikan sebagai upaya menjaga ilmunya dan mempermudah penerus belajar, bukan menggantikan.

## Studi Kasus: Catatan Singkat

1. Jadwal dan lokasi bisa dijawab menu atau balasan otomatis, pemesanan janji bisa memakai formulir dan kalender biasa.
2. Keluhan yang lolos bisa membahayakan pasien. Alarm palsu hanya menambah sedikit kerja petugas.
3. Di mata pasien, klinik yang bicara. Kontrak perlu memuat lingkup jawaban, pemeriksaan, penanganan darurat, batas tanggung jawab, dan penanganan data (cek aturan terbaru).
4. Tidak otomatis. Biaya turun hanya kalau jam itu mengurangi upah atau lembur. Kalau tidak, manfaatnya berupa kapasitas yang harus diisi pekerjaan bernilai.
