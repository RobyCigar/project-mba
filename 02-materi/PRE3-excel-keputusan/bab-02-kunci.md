# Kunci Bab 2

> Semua angka adalah angka ilustrasi. Rumus lain yang menghasilkan angka benar dan tetap mudah diperiksa juga diterima.

## Bagian A: Konsep

**1.** Kode tidak ambigu dan konsisten. Nama bisa ditulis berbeda-beda, sehingga pencarian dan penjumlahan terpecah. Atribut produk cukup dipelihara di daftar induk.

**2.** Kalau nilai transaksi dihitung lewat pencarian hidup, penjualan lama ikut berubah dan laporan periode lalu tidak lagi sesuai nota. Simpan harga pada baris transaksi atau pakai daftar harga bertanggal.

**3.** Cocok persis, kalau tidak ada ambil nilai lebih kecil terdekat. Contoh: tingkat diskon volume, kelompok umur piutang, harga yang berlaku menurut tanggal.

**4.** IFS berhenti pada syarat benar pertama. Syarat yang lebih longgar di depan akan menutupi syarat yang lebih ketat.

**5.** NPV Excel mendiskontokan nilai pertama satu periode. Investasi hari ini jadi ikut didiskontokan dan semua arus bergeser.

**6.** Bunga flat dihitung dari pokok awal selama seluruh tenor. Bunga atas sisa pokok mengecil seiring pokok dilunasi. Pada persentase yang sama, bunga flat lebih mahal.

## Bagian B: Hitungan dan penerapan

### B1

```
(a) =SUMIFS(tblJual[Nilai],tblJual[Kode],"LW",tblJual[Bayar],"Tunai")
(b) =COUNTIFS(tblJual[Pelanggan],"Eceran")
(c) =SUMIFS(tblJual[Nilai],tblJual[Tanggal],">="&DATE(2027,1,16),tblJual[Tanggal],"<="&DATE(2027,1,31))
```

(a) Transaksi 2, 8, 10: 6.000.000 + 4.800.000 + 3.600.000 = **14.400.000**.

(b) Transaksi 2, 6, 10, 13: **4**.

(c) Transaksi 8 sampai 13: 4.800.000 + 2.800.000 + 3.600.000 + 4.200.000 + 4.800.000 + 3.000.000 = **23.200.000**. Di model nyata, tanggal diletakkan di sel input.

### B2

Laba kotor LP per lusin = 33.000 - 18.000 = 15.000. Untuk 1.000 lusin **15.000.000**, margin 15.000 / 33.000 = **45,5%**. Total laba kotor = 32.280.000 + 3.000.000 = **35.280.000**. Hitungan menganggap volume tidak turun, yang belum tentu benar.

### B3

| Transaksi | Lusin | Diskon | Nilai awal | Nilai setelah diskon |
|---|---|---|---|---|
| 1 | 300 | 5% | 9.000.000 | 8.550.000 |
| 5 | 100 | 2% | 6.000.000 | 5.880.000 |
| 7 | 400 | 5% | 12.000.000 | 11.400.000 |

```
=H2*(1-XLOOKUP(E2,Diskon!$A$2:$A$4,Diskon!$B$2:$B$4,,-1))
```

### B4

| Nota | Jatuh tempo | Hari lewat per 15/02 | Nilai |
|---|---|---|---|
| 1 | 03/02/2027 | 12 | 9.000.000 |
| 4 | 08/02/2027 | 7 | 8.000.000 |
| 5 | 10/02/2027 | 5 | 6.000.000 |

Total **Rp 23.000.000**. Nota 9 (20/02) dan 11 (25/02) belum jatuh tempo.

### B5

```
=PMT(1%,12,-12000000)
```

Sekitar 1.066.185 per bulan. Bunga bulan pertama = 1% x 12.000.000 = **120.000**. Total bunga sekitar 1.066.185 x 12 - 12.000.000 = **794.226**. Lebih kecil dari 1.440.000 (bunga flat 12% setahun) karena pokok terus berkurang.

### B6

```
=B2+NPV(10%,B3:B5)
```

NPV = -10.000.000 + 4.000.000/1,1 + 4.000.000/1,21 + 4.000.000/1,331 = sekitar **-52.592**. Sedikit negatif: pada 10%, investasi ini belum lolos, dan hasilnya sangat peka terhadap asumsi.

### B7

```
=IF(B2<=0,"HABIS",IF(B2<C2,"PESAN","AMAN"))
```

Urutan penting: syarat HABIS diperiksa dulu. Nilai tambah jika menangani sel kosong dengan "BELUM DIISI".

## Bagian C: Kasus

### C1

Tagihan Hotel Melati: 6.000.000 + 4.200.000 = 10.200.000. Per 28 Februari keduanya lewat (18 dan 3 hari). Jika pesanan baru disetujui, eksposur menjadi 17.200.000.

Contoh aturan: "Pesanan tempo baru dari pelanggan yang punya tagihan lewat jatuh tempo ditahan sampai tagihan lewat dibayar atau pemilik menyetujui tertulis."

```
=IF(SUMIFS(tblJual[Sisa],tblJual[Pelanggan],A2,tblJual[JatuhTempo],"<"&inp_tgl_lap)>0,"PERLU PERSETUJUAN","BOLEH")
```

Tindakan yang baik: pastikan dulu pembayarannya memang belum masuk dan barang tidak bermasalah; hubungi dengan sopan dan sebut nota serta tanggalnya; tawarkan jalan keluar, misalnya lunasi nota lama sebelum kirim, uang muka untuk pesanan baru, atau jadwal cicilan tertulis; libatkan ayah karena hubungan dan kesepakatan lisan mungkin ada padanya.

### C2

| Termin | Nilai | Ditagih | Perkiraan kas masuk |
|---|---|---|---|
| 1 (30%) | 27.000.000 | 01/03/2027 | 15/03/2027 |
| 2 (40%) | 36.000.000 | 30/04/2027 | 14/05/2027 |
| 3 (30%) | 27.000.000 | 29/06/2027 | 13/07/2027 |

Kolom: kode proyek, klien, nilai kontrak, termin, persen, nilai termin, tanggal tagih, tempo hari, perkiraan bayar, tanggal bayar aktual, status. Cek: total persen per proyek 100% dan total termin sama dengan nilai kontrak.

```
=SUMIFS(tblTermin[Nilai],tblTermin[PerkiraanBayar],">="&A2,tblTermin[PerkiraanBayar],"<="&EOMONTH(A2,0))
```

A2 berisi tanggal awal bulan. Catatan: waktu pengakuan pendapatan berbeda dari waktu kas masuk (C01 bab 5).

## Panduan Tugas Lapangan

Penilaian: daftar induk dan butiran data benar (25), rumus berfungsi (25), rekonsiliasi dan penjelasan selisih (25), refleksi tentang data yang belum ada (25).

## Catatan untuk Penilaian Diri

Kalau hasilmu berbeda, cari penyebabnya sebelum menyalin kunci: periksa rentang, syarat teks, tipe data tanggal, dan satuan waktu pada fungsi keuangan. Tulis penyebab yang kamu temukan. Daftar kesalahanmu sendiri lebih berguna daripada daftar umum.
