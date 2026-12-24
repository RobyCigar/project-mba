# Kunci Bab 5

Gunakan setelah mencoba sendiri. Jawaban kasus bukan satu-satunya yang benar. Yang dinilai adalah alasannya.

## Bagian A: Konsep

**A1.** Kalimat yang benar: "Kalau kedua versi sebenarnya sama, peluang melihat selisih sebesar ini atau lebih besar sekitar 3%." p-value dihitung dengan menganggap H0 benar, sehingga tidak bisa menyatakan peluang H0. Tambahkan besar selisih dan intervalnya.

**A2.** H0: tingkat bocor masih dalam batas. Tipe I: menahan batch yang sebenarnya baik (biaya periksa ulang, pengiriman tertunda). Tipe II: meloloskan batch bermasalah (produk bocor di rumah pembeli, ganti rugi, risiko keselamatan, reputasi). Tipe II biasanya jauh lebih mahal, jadi utamakan power: sampel lebih besar dan α yang lebih longgar, misalnya 0,10.

**A3.** Interval selisih -0,2 sampai +0,3 poin memuat nol dan sempit: efek yang berarti bisa disingkirkan. Interval -4 sampai +9 poin juga memuat nol, tetapi lebar: efek besar masih mungkin. Keduanya "tidak signifikan", maknanya sangat berbeda.

**A4.** Kalau arah ditetapkan sebelum melihat data, dan hasil ke arah sebaliknya akan memicu tindakan yang persis sama dengan "tidak ada beda". Contoh: tindakan perbaikan hanya dipicu bila cacat melebihi target.

**A5.** Dengan 12 uji pada α 0,05, peluang minimal satu alarm palsu sekitar 46% bila tidak ada judul yang lebih baik (1 - 0,95^12, dengan anggapan independen). Batas Bonferroni 0,05/12 = 0,0042, dan 0,04 tidak lolos. Perlakukan judul itu sebagai kandidat, lalu uji ulang satu lawan satu dengan data baru.

## Bagian B: Hitungan dan Penerapan

### B1

```
SE = 1,8 / akar 36 = 0,30
t  = (7,4 - 8) / 0,30 = -2,00        df = 35
p dua arah ≈ 0,053
Interval 95% = 7,4 ± 2,030 x 0,30 = 6,79 sampai 8,01 jam
```

Pada α 0,05 H0 gagal ditolak, tetapi tipis. Perkiraan terbaik 0,6 jam lebih cepat dari target. Jangan menyimpulkan "sama dengan 8 jam". Ambil data tambahan dengan rencana yang ditetapkan lebih dulu, dan periksa apakah mutu lilin terpengaruh oleh pendinginan yang lebih singkat.

### B2

```
H0: p = 0,10     H1: p ≠ 0,10
SE = akar (0,10 x 0,90 / 400) = 0,015
z  = (0,135 - 0,10) / 0,015 = 2,33
p dua arah ≈ 0,020
```

H0 ditolak. Keterlambatan lebih tinggi dari janji 10%. Interval 95% (memakai p̂): 13,5% ± 1,96 x 1,71% = 10,2% sampai 16,8%. Tindak lanjut: pecah keterlambatan menurut penyebab, wilayah, dan kurir.

### B3

```
pA = 8,0%     pB = 11,5%     gabungan = 117 / 1.200 = 9,75%
SE uji = akar (0,0975 x 0,9025 x (2/600)) = 0,0171
z = 0,035 / 0,0171 = 2,04       p ≈ 0,041
Interval 95% selisih ≈ 0,1 sampai 6,9 poin
```

Signifikan pada 0,05, tetapi ujung bawahnya hampir nol. Versi B wajar dipakai karena biaya menggantinya kecil. Jangan menjanjikan kenaikan 3,5 poin di rencana penjualan. Periksa juga mutu balasan: apakah balasan B berlanjut menjadi pembelian?

### B4

```
SE = akar (30^2/50 + 36^2/50) = akar (18 + 25,92) = 6,63 ribu
t  = (134 - 120) / 6,63 = 2,11       p ≈ 0,037
Interval 95% ≈ 14 ± 1,99 x 6,63 = 0,8 sampai 27,2 ribu
```

Bisa disimpulkan: rata-rata nilai pesanan daring tampak lebih tinggi pada periode sampel. Tidak bisa disimpulkan: memindahkan pelanggan toko ke daring akan menaikkan belanjanya. Ini bukan eksperimen, dan pembeli daring bisa saja orang yang berbeda. Ongkos kirim dan komisi juga belum dihitung.

### B5

```
p1 = 0,10    p2 = 0,13    p̄ = 0,115
n ≈ (1,96 x akar(2 x 0,115 x 0,885) + 0,84 x akar(0,09 + 0,1131))^2 / 0,03^2
n ≈ 1.774 per kelompok
```

Dengan 300 per kelompok, power-nya sangat rendah. Pilihan: menguji penawaran yang jauh lebih kuat (efek lebih besar), memperpanjang periode pengumpulan pelanggan, memakai ukuran antara yang lebih sering terjadi (dengan catatan ia hanya proksi), atau memutuskan berdasarkan biaya dan percobaan kecil tanpa mengklaim pembuktian.

## Bagian C: Kasus

### C1

Pertanyaan yang layak diajukan (minimal lima):

1. Berapa pabrik yang memasang mesin itu, dan mengapa hanya satu yang ditunjukkan?
2. Berapa jumlah produk yang diperiksa sebelum dan sesudah?
3. Apa lagi yang berubah bulan itu: bahan, karyawan, musim, pesanan, pelatihan?
4. Apakah definisi cacat dan pemeriksanya sama?
5. Bagaimana tren cacat beberapa bulan sebelumnya? Kalau bulan "sebelum" kebetulan buruk, penurunan bisa hanya kembali ke normal.
6. Apakah produk dan prosesnya mirip dengan milikmu?
7. Berapa selisih dan intervalnya, dan apakah penghematannya menutup harga mesin?
8. Bisakah dicoba dulu berdampingan dengan cara lama?

Inti jawabannya: p-value tidak mengubah perbandingan sebelum dan sesudah menjadi bukti sebab-akibat, apalagi bila contohnya dipilih oleh penjual.

### C2

Arah yang baik:

- Hargai temuannya sebagai ide: "Menarik. Ini hipotesis baru."
- Jelaskan bahwa memecah data ke banyak perangkat dan hari menciptakan puluhan uji, sehingga satu p = 0,01 tidak mengejutkan.
- Tanyakan alasan yang masuk akal mengapa tablet dan Jumat berbeda.
- Kalau ada alasan, uji ulang hanya segmen itu dengan data baru, dengan ukuran sampel dan ukuran keberhasilan ditetapkan lebih dulu.
- Sepakati aturan tim: segmen yang akan dianalisis ditulis sebelum eksperimen. Temuan di luar daftar diberi label "eksplorasi".
- Pertimbangkan biaya memelihara perilaku produk yang berbeda untuk segmen sekecil itu.

## Catatan Tugas Lapangan

Tugas dinilai baik bila rencananya ditulis sebelum data, definisi ukurannya bisa dipakai dua orang dengan hasil sama, cara pembagian unit dijelaskan, hasilnya memuat selisih dan interval, dan kesimpulannya tidak melampaui data. Sampel kecil tidak mengurangi nilai asalkan keterbatasannya ditulis jujur.
