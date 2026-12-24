# Kunci Bab 8

## Bagian A: Konsep

**1.** Pertanyaan "apakah aku bias?" hampir selalu dijawab "tidak", karena bias tidak terasa dari dalam, dan tidak menghasilkan tindakan. Pertanyaan tentang uji meminta temuan yang bisa berbeda. Dalam teka-teki tiga angka, mencoba deret yang diharapkan cocok terus mendapat "cocok" walau aturan tebakan salah; hanya deret yang menurut dugaan seharusnya tidak cocok (misalnya 1, 2, 3) yang membongkarnya.

**2.** Bias penyintas menyangkut siapa yang masuk data: yang hilang tidak terhitung (hanya menanyai klien aktif). Regresi ke rata-rata menyangkut waktu: hasil ekstrem cenderung diikuti hasil lebih biasa tanpa sebab baru (minggu paling banyak cacat diikuti minggu yang lebih baik).

**3.** Uji pembalikan: apakah bukti yang sama kuat akan diterima bila menunjuk arah sebaliknya. Menjaga dari standar ganda, konfirmasi, juga status quo dan biaya hangus dalam bentuk pertanyaan posisi orang baru. Uji ganti pelaku: apakah penilaian sama bila orangnya diganti. Menjaga dari rasa suka atau tidak suka dan cap awal terhadap seseorang.

**4.** Bias miring ke satu arah, noise menyebar tanpa arah tetap. Noise berbahaya karena perbedaan antarperiode atau antarorang bisa berasal dari penilai, bukan dari prosesnya, sehingga kesimpulan sebab menjadi goyah dan keputusan atas barang atau orang tidak adil.

**5.** Niat (paling lemah), pertanyaan yang dijawab tertulis, rancangan urutan kerja (paling kuat). Contoh rancangan: tiga orang menulis perkiraan hari sebelum mendengar angka klien. Contoh lain diterima bila benar-benar mengubah urutan atau akses informasi, bukan sekadar imbauan.

## Bagian B: Hitungan

**6.**

```
Aktif puas              = 21 / 25 = 84,0%
Semua yang ditanya      = (21 + 3) / (25 + 10) = 24 / 35 = 68,6%
Tak terjangkau          = 5 klien
Batas bawah (semua tidak puas) = 24 / 40 = 60,0%
Batas atas (semua puas)        = 29 / 40 = 72,5%
```

Angka 84 persen melebih-lebihkan. Bahkan batas atas untuk seluruh klien jauh di bawahnya.

**7.**

```
Jumlah = 50; rata-rata = 5,0
Minggu 8 atau lebih: 9, 8, 10; rata-rata = 9,0
Minggu sesudahnya: 4, 5, 4; rata-rata = 4,33
```

Tanpa tindakan apa pun, minggu buruk diikuti minggu yang jauh lebih baik. Rapat keras akan tampak menurunkan keterlambatan dari 9 menjadi sekitar 4, padahal itu pola yang sudah terjadi. Untuk menilai rapat, lihat apakah rata-rata jangka lebih panjang turun di bawah 5, atau bandingkan dengan pembanding.

**8.**

```
Hasil: 1, 0, 1, 0, 1
A: kuadrat selisih = 0,01; 0,81; 0,01; 0,81; 0,01 -> jumlah 1,65 -> Brier 0,33
B: kuadrat selisih = 0,09; 0,36; 0,09; 0,36; 0,09 -> jumlah 0,99 -> Brier 0,198
```

B lebih baik (lebih kecil). A terlalu yakin: menyatakan 90 persen, benar 60 persen. Lima klaim terlalu sedikit untuk menilai kalibrasi seseorang; kumpulkan puluhan.

**9.** Keluhan serius 5 persen dari 400 = 20; pesan biasa 380.

| | Ditandai | Tidak ditandai | Total |
|---|---|---|---|
| Serius | 18 | 2 | 20 |
| Biasa | 38 | 342 | 380 |
| Total | 56 | 344 | 400 |

```
Ketepatan saat menyala = 18 / 56 = 32,1%
```

Sekitar dua dari tiga tanda adalah alarm palsu. Pakai sebagai pengurut prioritas yang lalu diperiksa manusia, bukan untuk membalas otomatis. Karena masih ada 2 keluhan serius terlewat, pesan tidak ditandai tetap dibaca dalam batas waktu wajar.

**10.**

```
Teramati  = (14 + 8) / 30 = 73,3%
A layak   = 17/30 = 56,7%; B layak = 19/30 = 63,3%
Kebetulan = 0,567 x 0,633 + 0,433 x 0,367 = 51,8%
Kappa     = (0,733 - 0,518) / (1 - 0,518) = 0,45 (sekitar)
```

Kesepakatan sedang-rendah untuk keperluan mutu. Bahas 8 barang yang berbeda, buat contoh acuan layak, batas, dan tolak, lalu ulangi pada barang lain. Jangan langsung menyimpulkan siapa yang benar.

## Bagian C: Kasus

**11.** Jawaban yang baik memuat:

- Titik rawan: responden kenalan (terpilih dan sungkan), "tertarik" bukan "membayar", konfirmasi, biaya hangus tiga minggu, rumusan yang sudah berisi solusi.
- Uji: tulis ulang masalah dari sudut calon pelanggan; pertimbangkan kebalikannya; uji pembalikan (bila tujuh menolak, apakah delapan orang cukup untuk berhenti?); tanyakan peluang dasar atau kelas acuan untuk layanan baru mereka sebelumnya; tiga minggu tidak dihitung dalam keputusan ke depan.
- Ambang ditulis sebelum uji, misalnya sejumlah tertentu dari calon bukan kenalan bersedia membayar uang muka atau menandatangani uji berbayar. Angkanya dipilih pembaca beserta alasan.
- Langkah murah: tawaran berbayar percobaan kepada 10 sampai 20 calon di luar lingkaran, dengan janji yang jujur dan uang muka yang bisa dikembalikan. Rujuk ENT1 untuk validasi.

**12.** Jawaban yang baik memuat:

- Sumber kemiringan: dua batch sebagai sampel kecil, cap awal yang menyaring perhatian, pengawasan lebih ketat sehingga cacat lebih banyak tercatat hanya pada orang itu, tidak ada pembanding, minggu pertama adalah masa belajar (dan perbaikan berikutnya bisa sebagian regresi), kemungkinan sebab proses (cetakan, instruksi, takaran).
- Rancangan: definisi cacat dan contoh acuan; semua karyawan diperiksa dengan cara sama; bila bisa, penilai tidak tahu siapa pembuatnya; catat jumlah berhasil, bukan cacat saja, sehingga ada tingkat per orang; periksa jenis pesanan dan cetakan; pelatihan yang jelas; masa nilai, misalnya empat sampai enam minggu, dan ambang ditulis di depan. Karyawan diberi tahu tujuan dan hasilnya.
- Penyampaian: hormati pengalaman Pak Hasan, fokus pada keputusan yang adil dan pada biaya salah memilih, ajak ia ikut menentukan ambang. Keputusan tetap di tangannya. Ketentuan hubungan kerja dan masa percobaan perlu dicek pada aturan yang terbaru.

## Penjelasan Tambahan

Banyak pembaca akan menjawab kasus dengan daftar nama bias. Daftar itu belum jawaban. Minta setiap nama disertai uji yang bisa dijalankan, data yang dibutuhkan, dan hasil yang akan mengubah keputusan.

Pada soal 7, rata-rata minggu sesudah minggu buruk bahkan berada di bawah rata-rata umum. Dengan sampel sekecil ini hal itu bisa kebetulan; pokoknya adalah ia tidak mendekati 9 walau tidak ada tindakan. Pada soal 10, kappa tidak punya ambang universal. Jawaban yang mengaitkan ambang dengan akibat salah menilai lebih baik daripada yang hanya mengutip label "rendah" atau "baik".

Uji lawan tidak menjamin kebenaran. Ia menurunkan peluang kesalahan yang jelas. Kesimpulan yang lolos semua uji tetap diberi angka keyakinan dan tanggal periksa.

## Rambu Pemeriksaan Esai

- Uji bersifat konkret: siapa melakukan apa, dengan data apa, sebelum keputusan apa.
- Ambang atau tanda berubah pikiran ditulis sebelum data dilihat.
- Data yang hilang dan kemungkinan sebab selain orang ikut dipertimbangkan.
- Tidak ada pelabelan orang, pengawasan diam-diam, atau pembingkaian untuk mengarahkan orang.
- Takaran pemeriksaan sebanding dengan taruhan.
- Angka diberi label ilustrasi atau asal yang jelas; tidak mengarang fakta pasar atau aturan.

## Catatan Penilaian

- **Bagian A (25)**: tiap soal 5. Nilai penuh bila perbedaan konsepnya jelas dan ada contoh yang tepat.
- **Bagian B (45)**: tiap soal 9. Cara 4, hasil 3, tafsiran 2. Salah hitung tetapi cara benar tetap mendapat nilai sebagian.
- **Bagian C (30)**: tiap kasus 15. Diagnosis titik rawan 5, rancangan uji dan ambang 6, penyampaian dan etika 4.
