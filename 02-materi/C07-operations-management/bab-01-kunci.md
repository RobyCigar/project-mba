# Kunci Bab 1. Strategi Operasi

> Semua angka adalah angka ilustrasi. Untuk soal konsep dan kasus, jawaban tidak harus sama kata per kata. Yang dinilai adalah ketepatan alasan.

## Bagian A: Konsep

**1. Proses transformasi.** Input: parafin, sumbu, pewarna, tenaga, alat, pengetahuan takaran. Proses: melelehkan, mencampur, menuang, mendinginkan, mengemas. Output tak diinginkan: lilin retak atau belang, sisa potongan, waktu menunggu, cedera.

**2. Biaya rendah dan harga murah.** Biaya adalah kemampuan operasi, harga adalah keputusan pasar. Usaha berbiaya Rp 4.000 per batang boleh menjual Rp 7.000. Usaha berbiaya Rp 6.000 yang menjual Rp 6.500 berharga murah tetapi bukan berbiaya rendah.

**3. Mutu desain dan kesesuaian.** Mutu desain adalah tingkat spesifikasi yang dijanjikan (misalnya lilin aroma dalam gelas). Mutu kesesuaian adalah konsistensi memenuhi spesifikasi itu.

**4. Keandalan.** Pelanggan merencanakan stok atau acara berdasarkan janji. Kiriman cepat tetapi tidak bisa diprediksi memaksa mereka menyimpan cadangan atau mencari pemasok lain.

**5. Qualifier dan winner.** Contoh ojek daring: kendaraan layak dan aplikasi berfungsi adalah qualifier; waktu jemput singkat atau harga bisa menjadi winner, tergantung segmen.

**6. Mutu tanpa biaya naik.** Ketika cacat berasal dari pemborosan, misalnya takaran dikira-kira. Menimbang dan menulis takaran mengurangi pengerjaan ulang. Usaha masih jauh dari performance frontier.

**7. Studio Kanvas.** Struktural: memakai layanan cloud atau server sendiri, membeli perangkat, menambah kapasitas tim. Infrastruktural: aturan review kode, cara menerima permintaan, pembagian peran.

**8. Lini kaku.** Lini dirancang untuk urutan dan produk tetap. Variasi tinggi membuatnya sering disetel ulang, sedangkan volume rendah tidak cukup menutup investasinya.

## Bagian B: Hitungan dan Penerapan

### B1

```
Tingkat cacat  = 96 / 2.400 = 4,0%
Produktivitas  = (2.400 - 96) / 120 = 19,2 batang baik per jam kerja
OTD            = 21 / 25 = 84%
```

Kesalahan umum: memakai 2.400 sebagai output (hasil 20) sehingga cacat ikut dihitung.

### B2

```
Sebelum : 2 x 25 = 50 menit  -> 50 / 400  = 12,5%
Sesudah : 5 x 25 = 125 menit -> 125 / 400 = 31,25%
Waktu ganti 10 menit: 5 x 10 = 50 menit -> 12,5%
```

Dengan waktu ganti dipangkas, variasi lima kali bisa dilayani dengan porsi waktu yang sama seperti sekarang. Ini contoh menggeser batas, bukan memilih salah satu.

### B3

- (a) MTS: standar, permintaan relatif bisa diperkirakan, pelanggan ingin cepat.
- (b) MTO, atau ATO bila lilin dasar sudah dibuat dan nama ditambahkan lewat label. Jika nama dicetak di badan lilin, MTO.
- (c) ATO: ukuran standar disiapkan, label menyusul.
- (d) MTO: desain unik, tidak bisa dijual ke pihak lain.

### B4

Selisih (kepentingan minus kinerja): harga 0, tepat waktu 2, variasi -3, kemasan 1. Urutan perbaikan: tepat waktu, kemasan, lalu harga dipertahankan. Variasi bernilai negatif berarti dikerjakan melebihi kebutuhan: tinjau apakah jenis yang jarang laku bisa dikurangi dan sumber dayanya dialihkan ke ketepatan waktu. Periksa dulu apakah ada pelanggan penting yang bergantung pada jenis itu.

## Bagian C: Kasus

### C1. Sinar Abadi

Jawaban yang baik mencakup:

- **Data**: penjualan, margin kontribusi, dan menit sumber daya terbatas per segmen; OTD per segmen; penyebab keterlambatan; kalender pesanan musiman.
- **Qualifier dan winner** tiap segmen: grosir (harga dan pasokan), butik (desain dan mutu), gereja (tepat waktu menjelang hari besar).
- **Aturan prioritas** dan batas penerimaan pesanan; kemungkinan memisahkan lewat waktu, alat, atau penanggung jawab.
- **Pendekatan pemenuhan**: stok untuk grosir, ATO atau MTO untuk butik, produksi terjadwal jauh hari untuk gereja.
- **Uji terbatas** dengan ukuran sebelum dan sesudah.

Jawaban lemah: langsung menambah karyawan atau membuang satu segmen tanpa data.

### C2. Studio Kanvas

Fleksibilitas (menerima perubahan harian) bertabrakan dengan kecepatan dan keandalan bagi semua klien. Contoh aturan:

1. Permintaan perubahan dikumpulkan dan dibahas pada dua jadwal tetap per minggu.
2. Setiap perubahan diberi perkiraan hari tambahan dan biaya, disetujui sebelum dikerjakan.
3. Gangguan darurat (situs mati) punya jalur terpisah dengan definisi yang jelas.
4. Ada batas jumlah proyek yang berjalan bersamaan, dan satu orang menjadi kontak klien besar.

Ukuran: persentase proyek tepat janji dan jumlah perubahan per proyek.

## Catatan untuk Studi Kasus Hotel

Tidak ada satu jawaban benar. Jawaban yang kuat melihat bahwa order winner hotel (konsistensi dan tepat waktu) adalah titik lemah saat ini, menghitung dampak denda dan cacat, menilai bentrok dengan musim ramai segmen utama, dan menyebut ketergantungan takaran aroma pada Pak Hasan. Uji coba terbatas tanpa denda adalah pilihan yang wajar, asalkan disertai kriteria lanjut atau berhenti, misalnya cacat di bawah 2% dan kiriman tepat tanggal. Jawaban yang hanya menunjukkan margin Rp 24.000.000 belum cukup, karena angka itu belum dikurangi biaya tetap tambahan, sortir, waktu ganti, dan risiko denda.

## Catatan Penilaian Tugas Lapangan

| Aspek | Bobot | Ciri jawaban baik |
|---|---|---|
| Data dari ayah dan pelanggan | 30% | Kutipan atau ringkasan nyata, dibedakan dari asumsi |
| Qualifier, winner, dan matriks | 25% | Per segmen, ada selisih pandangan yang dibahas |
| Ukuran satu minggu | 20% | Definisi jelas, keterbatasan diakui |
| Strategi satu halaman | 25% | Konsisten, menyebut yang tidak dikejar |
