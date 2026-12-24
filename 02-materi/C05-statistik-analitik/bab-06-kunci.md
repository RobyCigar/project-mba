# Kunci Bab 6

Gunakan setelah mencoba sendiri. Untuk kasus, yang dinilai adalah alasan dan rancangannya, bukan kecocokan kalimat.

## Bagian A: Konsep

**A1.** Kalau orang memilih sendiri, yang memilih versi baru mungkin memang orang yang lebih antusias, sehingga hasil baik bisa berasal dari orangnya. Undian tidak tahu siapa yang antusias, jadi kedua kelompok berisi campuran orang yang kira-kira sama. Selisih yang lebih besar dari kebetulan lalu paling masuk akal disebabkan oleh versinya.

**A2.** Tim atau akun. Anggota satu tim melihat layar dan bercerita satu sama lain, dan berbagi data proyek. Kalau anggota satu tim mendapat versi berbeda, terjadi kebingungan dan kontaminasi. Konsekuensinya jumlah unit lebih sedikit, sehingga power turun, dan analisis dilakukan per tim.

**A3.** Metrik utama: laba kontribusi per pelanggan baru yang diundi dalam jangka tertentu, misalnya 60 hari. Pengaman (contoh): proporsi pembelian ulang tanpa diskon, keluhan dari pelanggan lama, pengembalian, atau tekanan pada kapasitas produksi.

**A4.** p-value berayun selama data masuk. Setiap intipan dengan niat berhenti memberi kesempatan tambahan bagi kebetulan untuk melewati ambang, sehingga peluang alarm palsu jauh di atas α yang tertulis. Efek saat berhenti juga cenderung dibesar-besarkan.

**A5.** Contoh: memperbaiki kerusakan yang jelas; kewajiban hukum atau keselamatan; lalu lintas terlalu kecil; keputusan murah dan mudah dibatalkan; hasil apa pun tidak akan mengubah tindakan.

## Bagian B: Hitungan dan Penerapan

### B1

```
16 x 0,10 x 0,90 / 0,03^2 = 1.600 per varian
```

Lebih kecil daripada rumus lengkap (sekitar 1.774) karena hanya memakai variasi pada tingkat dasar. Pakai 1.774 untuk rencana.

```
1.774 x 2 / 200 = 17,7 hari, dibulatkan menjadi 21 hari (3 minggu)
```

### B2

```
harapan tiap kelompok = 4.050
chi-square = 150^2/4.050 + 150^2/4.050 = 11,11
p ≈ 0,0009
```

Ada SRM. Jangan membaca hasil konversi. Cari penyebabnya (pengalihan, waktu muat, robot, pencatatan), perbaiki, lalu ulang dari awal.

### B3

```
pA = 5,0%    pB = 6,0%    gabungan = 5,5%
SE uji = akar (0,055 x 0,945 x (2/5.000)) = 0,00456
z = 0,010 / 0,00456 = 2,19      p ≈ 0,028
Interval 95% selisih ≈ 0,11 sampai 1,89 poin
```

Perkiraan titik (1,0 poin) melewati ambang 0,5, tetapi ujung bawah interval (0,11) di bawahnya. Keputusan tergantung aturan yang ditulis di awal. Kalau aturannya "perkiraan titik melewati ambang dan signifikan", luncurkan, karena risiko ruginya kecil bila B tidak lebih mahal. Kalau B mahal dibangun atau dipelihara, kumpulkan bukti lebih banyak lewat rancangan yang direncanakan, atau luncurkan dengan holdback.

### B4

| Harga | Konversi | Kontribusi per unit | Total |
|---|---|---|---|
| Rp 30.000 | 7,0% | Rp 12.000 | Rp 2.520.000 |
| Rp 36.000 | 5,5% | Rp 18.000 | Rp 2.970.000 |

Harga Rp 36.000 menghasilkan kontribusi lebih besar. Yang belum dijawab (cukup dua): ketidakpastian selisih kontribusi; pembelian ulang; reaksi pelanggan lama dan rasa keadilan; reaksi pesaing; pengaruh pada produk lain; apakah hasil berlaku di musim lain.

### B5

```
efek wadah baru pada suhu rendah = 9 - 12 = -3
efek wadah baru pada suhu tinggi = 9 - 10 = -1
interaksi = (-1) - (-3) = +2
```

Wadah baru lebih banyak membantu pada suhu rendah. Pada suhu tinggi manfaatnya kecil. Menaikkan suhu membantu bila wadah lama dipakai, tetapi tidak bila wadah baru. Sebelum menyimpulkan, perlu replikasi dan ANOVA untuk melihat apakah selisih sebesar ini melebihi ayunan antar batch.

## Bagian C: Kasus

### C1

Masalah: tidak ada pengacakan; waktu dan gaya judul bercampur (minggu berbeda, topik berbeda, tren berbeda); distribusi tontonan sangat miring sehingga satu video viral bisa menentukan; algoritma platform mengendalikan sebaran; jumlah video sedikit.

Rancangan ulang: susun daftar topik, undi gaya judul untuk tiap video, jalankan beberapa minggu dengan jadwal tayang yang diselang-seling acak, tetapkan jumlah video lebih dulu, bandingkan median tontonan dan proporsi tonton sampai selesai, dan periksa komentar atau berhenti mengikuti. Bila platform menyediakan alat uji judul, pakai itu (cek yang terbaru). Perlakukan hasilnya sebagai bukti sedang.

### C2

Jangan lakukan. Unitnya hanya 14 sehingga power sangat rendah; toko berdekatan bisa saling membandingkan daftar harga (interference); harga berbeda untuk mitra yang setara merusak kepercayaan; dan bisa ada aturan terkait yang perlu dicek (cek aturan terbaru).

Saran: hitung dulu kebutuhan harga dari biaya (C02), bicara langsung dengan beberapa toko tentang rencana kenaikan, umumkan satu harga dengan tanggal berlaku, mungkin dengan opsi yang terbuka untuk semua seperti potongan berdasarkan volume, lalu pantau pesanan per toko dibanding pola sebelumnya dan periode yang sama. Akui bahwa perbandingan itu bukan bukti sebab-akibat yang kuat. Libatkan Pak Hasan, yang mengenal tiap toko.

## Catatan Tugas Lapangan

Rencana dinilai baik bila: hipotesisnya punya alasan, unit dan cara mengundi jelas, satu metrik utama terdefinisi, n dihitung dan kelayakannya dibahas, aturan keputusan ditulis sebelum data, serta risiko etika dan keselamatan disebut. Eksperimen yang disimpulkan "tidak layak dijalankan" dengan alasan hitungan yang benar juga mendapat nilai penuh untuk bagian rancangan.
