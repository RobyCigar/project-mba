# Kunci Bab 8

> Semua angka adalah angka ilustrasi. Untuk soal konsep dan kasus, yang dinilai adalah alasannya. Level suhu dan bahan di lapangan tetap mengikuti SDS dan orang yang paham proses.

## Bagian A: Konsep

**1. Pembeda.** Empat dari: faktor dipilih sebelumnya, respons dan cara ukurnya tertulis, hal lain dijaga tetap, urutan diacak, ada replikasi, aturan keputusan ditetapkan di awal, semua dicatat.

**2. Bukan replikasi.** Kesepuluhnya berbagi timbangan, suhu, dan adukan yang sama. Variasi antar batch, yang menentukan apakah efek nyata, tidak terukur.

**3. Interaksi.** Pengaruh satu faktor bergantung pada level faktor lain. Contoh: suhu tuang tinggi membantu banyak hanya kalau cetakan sudah dihangatkan.

**4. Randomisasi dan blocking.** Randomisasi mengundi urutan untuk menyebar gangguan yang tidak diketahui. Blocking dipakai untuk gangguan yang dikenali (hari, lot, orang) dengan menyeimbangkan kombinasi di tiap kelompok. Urutan di dalam blok tetap diacak.

**5. Konfirmasi.** Setelan yang menang cenderung tampak terlalu baik karena sebagian keunggulannya kebetulan, dan kondisi eksperimen mungkin berbeda dari produksi biasa.

**6. Ekstrapolasi.** Tidak ada data di luar rentang. Hubungan bisa melengkung atau berbalik, dan pada suhu bisa berbahaya.

**7. Respons penjaga.** Memastikan perbaikan pada respons utama tidak merusak hal lain seperti nyala, berat, atau warna.

**8. Proses tidak stabil.** Penyebab khusus yang muncul sewaktu-waktu menambah variasi atau menempel pada satu kombinasi, sehingga efek tertutup atau palsu.

## Bagian B: Hitungan dan Penerapan

### B1

```
efek A = (8 + 2)/2 - (12 + 10)/2 = 5 - 11 = -6
efek B = (10 + 2)/2 - (12 + 8)/2 = 6 - 10 = -4
AB     = (12 + 2)/2 - (8 + 10)/2 = 7 - 9 = -2
```

Saat B rendah, A mengurangi cacat 4 (12 ke 8). Saat B tinggi, A mengurangi 8 (10 ke 2). Faktor A bekerja lebih kuat kalau B tinggi.

### B2

Varians tiap kombinasi (selisih kuadrat dibagi 2): (1) = 2, a = 0, b = 2, ab = 2.

```
varians gabungan = (2 + 0 + 2 + 2)/4 = 1,5
galat baku efek  = akar(4 x 1,5 / 8) = akar 0,75 = 0,87
batas            = 2,776 x 0,87 = 2,40
rata-rata: (1) = 6, a = 8, b = 4, ab = 3
efek A = (8 + 3)/2 - (6 + 4)/2 = 0,5
efek B = (4 + 3)/2 - (6 + 8)/2 = -3,5
```

Hanya efek B yang melewati batas 2,40. Tambahan: interaksi AB = (6 + 3)/2 - (8 + 4)/2 = -1,5, juga belum melewati batas. Derajat bebas galat 8 - 4 = 4, sesuai t = 2,776.

### B3

2 x 2 x 2 x 3 = **24 batch**, dengan 2 batch per hari = **12 hari**. Cara yang rapi: tiap replikasi (8 batch, 4 hari) menjadi satu blok, sehingga ada 3 blok, dan urutan di dalam tiap blok diacak. Catat hari sebagai informasi tambahan.

### B4

```
d = 3   : n = 16 x (3/3) pangkat 2   = 16 batch per kelompok
d = 1,5 : n = 16 x (3/1,5) pangkat 2 = 64 batch per kelompok
```

Setengah perbedaan butuh empat kali data. Kalau 64 terlalu mahal, kurangi variasi proses atau pakai ukuran yang lebih peka.

### B5

```
berkurang   = 2.400 x (12% - 5%) = 168 batang per bulan
penghematan = 168 x 1.500 = Rp 252.000 per bulan
masa kembali = 640.000 / 252.000 = 2,5 bulan
```

Berlaku kalau penurunan cacat bertahan.

### B6 (contoh jawaban)

| Butir | Isi |
|---|---|
| Faktor dan level | Ukuran sumbu: yang sekarang dan satu nomor lain sesuai panduan pemasok |
| Respons utama | Diameter kolam lelehan dan tinggi nyala pada waktu yang ditetapkan |
| Penjaga | Asap, terowongan, waktu nyala |
| Dijaga tetap | Satu panci campuran dibagi dua untuk tiap ulangan, cetakan, lama simpan sebelum uji, tempat uji tanpa angin |
| Desain | Minimal 4 ulangan (hari atau panci) sebagai blok, 3 batang per ukuran per ulangan, posisi uji diacak |
| Aturan putus | Ganti hanya bila selisih konsisten di semua blok dan penjaga lolos |
| Aturan berhenti | Nyala terlalu besar, wadah atau permukaan terlalu panas, tidak ada pengawas |

Catatan: tiga batang dari satu panci dirata-rata menjadi satu pengamatan.

## Bagian C: Kasus

### C1. Resep baru sudah terbukti

Yang bisa disimpulkan: kombinasi itu bisa menghasilkan lilin mulus, setidaknya sekali. Yang tidak bisa: faktor mana penyebabnya (suhu, pewarna, dan cetakan tercampur), apakah berulang, serta dampaknya pada warna, nyala, dan biaya.

Langkah: periksa batas keselamatan untuk suhu itu, ulangi setelan barunya beberapa batch, lalu jalankan desain faktorial (3 faktor, 2 replikasi, 16 batch) atau mulai dari cetakan dan suhu saja (8 batch) dengan pewarna tetap. Sampaikan: "Hasilmu menarik, ayo cari tahu bagian mana yang membuatnya bagus." Ajak dia memegang lembar data.

### C2. Pemilik tidak mau acak

Risiko: suhu tercampur dengan hari (cuaca, lot, penuang, kelelahan). Jalan tengah: tiap hari mengerjakan kedua suhu, dengan urutan hari itu diundi (misalnya rendah lalu tinggi, atau sebaliknya), sehingga suhu hanya diganti sekali sehari. Hari menjadi blok. Faktor yang sulit diubah seperti ini dikenal dalam desain split-plot. Analisisnya lebih rumit, jadi ulangi di beberapa hari dan bandingkan selisih per hari.

## Tugas Lapangan: Rubrik

| Aspek | Bobot |
|---|---|
| Rencana tertulis sebelum batch pertama, termasuk aturan putus dan berhenti | 25% |
| Keselamatan diperhatikan dan level disetujui ahli | 20% |
| Acak, replikasi, dan catatan data mentah lengkap | 20% |
| Hitungan efek benar dan dibandingkan dengan variasi | 20% |
| Keputusan jujur dan sebanding dengan kekuatan bukti | 15% |
