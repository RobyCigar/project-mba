# Bab 2. Opsi Strategi, Model Keuangan, dan Rencana Eksekusi

> CAP Proyek Akhir: Rencana dan Eksekusi Bisnis Nyata, bab 2 (tahap 4 sampai 6). Di sini diagnosis berubah menjadi keputusan, angka, dan jadwal. Semua angka adalah **angka ilustrasi** tentang usaha fiktif, bukan data bisnismu dan bukan harga pasar. Untuk harga, tarif, pajak, dan aturan, cek yang terbaru.

## Tujuan Belajar

Setelah menyelesaikan bab ini kamu bisa:

- Menyusun minimal tiga opsi, termasuk tidak berubah, dan memilih dengan kriteria yang ditulis di muka.
- Membangun model keuangan sederhana dengan proyeksi laba rugi, kas, investasi, dan skenario, dengan asumsi yang terlihat.
- Menyusun rencana 12 bulan dengan pemilik tugas, anggaran, gate, dan register risiko.
- Menyusun rencana suksesi (pabrik) atau transisi (usaha software) yang menyatakan siapa memutuskan apa dan kapan.

## Cara Belajar Bab Ini

Siapkan diagnosis dan daftar peluang dari bab 1. Model di tahap 5 memakai spreadsheet. Desain model yang sehat ada di PRE3 bab 1, skenario dan sensitivitas di PRE3 bab 4. Simpan spreadsheet asli di luar repo, dan salin versi contoh ke repo hanya kalau seluruh angkanya fiktif.

| Tahap | Perkiraan waktu | Hasil serahan |
|---|---|---|
| 4. Strategi dan opsi | 2 minggu | Memo keputusan |
| 5. Model keuangan | 2 sampai 3 minggu | Spreadsheet model dan daftar asumsi |
| 6. Rencana eksekusi | 2 minggu | Rencana 12 bulan, register risiko, rencana suksesi atau transisi |

## 2.1 Tahap 4: Strategi dan Opsi

### Tujuan

Membandingkan minimal tiga opsi, termasuk tidak berubah, lalu menulis memo keputusan yang menyebut kriteria, alasan, dan syarat kapan keputusan itu akan ditinjau.

Opsi "tidak berubah" bukan formalitas. Ia adalah pembanding. Kalau opsi pilihanmu tidak lebih baik darinya, lebih jujur untuk tidak berubah.

Rujukan: C10 (strategi), terutama bab 9 tentang skenario dan bab 10 tentang eksekusi; AIM1 bab 6 untuk bangun, beli, atau bermitra; AIM4 bab 4 untuk jalur transisi; OPS4 bab 3 untuk kapan mengotomatisasi; CST3 bab 2 untuk menulis memo.

### Langkah

1. **Tulis ulang keputusan yang diminta** dalam satu kalimat, beserta siapa pengambil keputusannya.
2. **Susun opsi yang benar-benar berbeda.** Tiga variasi dari satu ide tidak dihitung tiga. Sertakan opsi tidak berubah.
3. **Tetapkan syarat wajib** (kriteria gugur): misalnya tidak boleh menambah risiko kebakaran, atau kas tidak boleh di bawah cadangan. Opsi yang melanggar langsung gugur.
4. **Pilih 4 sampai 6 kriteria** dan bobotnya **sebelum** menilai opsi. Minta pemilik ikut menyepakati bobot.
5. **Nilai tiap opsi** 1 sampai 5 dengan satu kalimat bukti per sel yang penting.
6. **Uji sensitivitas bobot**: samakan semua bobot, atau naikkan kriteria yang paling diperdebatkan. Apakah pemenang berubah?
7. **Tulis keberatan terkuat** terhadap opsi pemenang, seolah kamu pendukung opsi lain.
8. **Tulis memo** dan syarat peninjauan.

### Template kartu opsi (satu per opsi)

```
Nama opsi:
Apa yang berubah:
Apa yang TIDAK berubah:
Perkiraan uang dan jam:
Siapa yang mengerjakan:
Kemampuan yang belum ada:
Yang harus benar agar berhasil (asumsi kunci):
Cara termurah menguji asumsi itu:
Bisa dibatalkan? Bagaimana?
```

### Template matriks keputusan

| Kriteria | Bobot | Opsi A (tidak berubah) | Opsi B | Opsi C | Opsi D |
|---|---|---|---|---|---|
| | % | | | | |
| | % | | | | |
| | % | | | | |
| | % | | | | |
| **Skor tertimbang** | 100% | | | | |

### Template memo keputusan (maksimal 3 halaman)

```
MEMO KEPUTUSAN
Kepada   :
Dari     :
Tanggal  :

1. Rekomendasi (dua kalimat, di depan)
2. Keputusan yang diminta dan batas waktunya
3. Latar singkat dan angka kunci
4. Opsi yang dipertimbangkan (termasuk tidak berubah)
5. Kriteria, bobot, dan skor
6. Alasan memilih
7. Keberatan terkuat dan jawabanku
8. Risiko utama
9. Kapan keputusan ditinjau, dan tanda apa yang membuat kita berhenti
```

### Contoh terisi: Pelita Jaya (ilustrasi)

Syarat wajib: tidak menambah bahaya api, dan kas bebas tidak terpakai habis.

| Opsi | Isi singkat |
|---|---|
| A. Tidak berubah | Pak Hasan tetap meracik dan memutuskan; tidak ada pengeluaran |
| B. Bakukan proses | Timbangan, termometer, kartu takaran, penahan sumbu, melatih Pak Joko dan Dina; anggaran sekitar Rp 7 juta |
| C. Semi-mekanisasi | Tangki leleh bertermostat dan cetakan banyak lubang |
| D. Tambah satu karyawan berpengalaman | Meringankan beban Pak Hasan |

| Kriteria | Bobot | A | B | C | D |
|---|---|---|---|---|---|
| Dampak pada mutu | 30% | 1 | 4 | 3 | 3 |
| Mengurangi risiko orang kunci | 25% | 1 | 4 | 2 | 2 |
| Kebutuhan kas rendah | 20% | 5 | 4 | 1 | 3 |
| Kemudahan menjalankan | 15% | 5 | 3 | 2 | 3 |
| Keselamatan | 10% | 3 | 4 | 3 | 3 |
| **Skor tertimbang** | 100% | **2,60** | **3,85** | **2,20** | **2,75** |

Cek opsi B: 0,30x4 + 0,25x4 + 0,20x4 + 0,15x3 + 0,10x4 = 1,20 + 1,00 + 0,80 + 0,45 + 0,40 = 3,85. Dengan bobot sama (20% semua), skornya: A 3,0, B 3,8, C 2,2, D 2,8. Urutan tetap, sehingga pilihan tidak bergantung pada bobot tertentu.

Potongan memo:

> Rekomendasi: jalankan opsi B selama 12 bulan, dimulai dari pilot takaran warna 10 minggu. Jangan membeli tangki atau cetakan baru sebelum takaran dan suhu tercatat konsisten selama tiga bulan.
>
> Keberatan terkuat: "Opsi B bergantung pada Pak Hasan mau mengajar dan Pak Joko mau mencatat. Kalau keduanya enggan, hasilnya kertas yang tidak dipakai." Jawaban: itu benar dan menjadi risiko nomor satu. Pilot dirancang kecil, catatannya satu baris per batch, dan ada keputusan berhenti di minggu ke-4 kalau kurang dari 80% batch tercatat.

### Contoh terisi: Studio Kanvas (ilustrasi)

| Opsi | Isi singkat |
|---|---|
| A. Tidak berubah | Terima proyek seperti sekarang |
| B. Benahi jasa | Lingkup tertulis, perbaikan harga, tawarkan pemeliharaan bulanan |
| C. Eksperimen produk AI bertahap | Asisten admin klinik, diuji kecil sambil jasa berjalan |
| D. Pindah penuh ke media | Hentikan sebagian besar jasa |

| Kriteria | Bobot | A | B | C | D |
|---|---|---|---|---|---|
| Keamanan kas | 30% | 3 | 5 | 3 | 1 |
| Potensi pendapatan berulang | 25% | 1 | 3 | 4 | 3 |
| Cocok dengan kemampuan sekarang | 20% | 5 | 4 | 2 | 1 |
| Mudah dibatalkan | 15% | 5 | 5 | 4 | 1 |
| Muat dalam jam tersedia | 10% | 3 | 4 | 2 | 1 |
| **Skor tertimbang** | 100% | **3,20** | **4,20** | **3,10** | **1,50** |

Keputusan: jalankan B sekarang, lalu C sebagai percobaan kecil berbatas waktu yang baru boleh diperluas setelah gate. Ini bukan "memilih dua-duanya untuk menyenangkan semua orang": B adalah syarat agar C bisa didanai, dan C punya anggaran serta tanggal berhenti sendiri.

### Kesalahan umum

- **Opsi boneka.** Dua opsi jelas buruk supaya opsi favorit menang. Penguji akan melihatnya.
- **Bobot ditulis setelah skor.**
- **Skor tanpa bukti.** Tulis satu kalimat untuk setiap angka yang menentukan.
- **Mengabaikan opsi bermitra atau menunda** yang sering lebih murah.
- **Memo tanpa keputusan yang diminta.** Pembaca harus tahu apa yang harus ia setujui.
- **Tidak menulis kondisi berhenti.**

### Checklist selesai

- [ ] Minimal tiga opsi berbeda, termasuk tidak berubah.
- [ ] Syarat wajib dan bobot ditulis sebelum penilaian.
- [ ] Sensitivitas bobot sudah diuji.
- [ ] Keberatan terkuat dijawab, atau diakui belum bisa dijawab.
- [ ] Memo maksimal 3 halaman dengan rekomendasi di depan.
- [ ] Ada tanggal tinjauan dan kondisi berhenti.

## 2.2 Tahap 5: Model Keuangan

### Tujuan

Membuat proyeksi laba rugi, kas, investasi, dan skenario untuk opsi terpilih dan opsi tidak berubah, dengan semua asumsi terlihat. Model bukan ramalan. Model adalah cara memeriksa apakah rencana masih hidup kalau kamu keliru.

Rujukan: C01 untuk laba rugi dan kas, C02 bab 6 dan 7 untuk anggaran, C03 bab 5 dan 6 untuk kelayakan investasi, FIN2 bab 2 untuk proyeksi kas 13 minggu, PRE3 bab 1 dan 4, OPS4 bab 5 untuk investasi mesin.

### Langkah

1. **Pisahkan tiga lembar**: asumsi, perhitungan, ringkasan. Angka asumsi hanya ada di lembar asumsi.
2. **Tulis asumsi satu per satu**: nilai, satuan, sumber, mutu (terukur, penawaran, perkiraan), dan siapa yang bisa mengoreksi.
3. **Mulai dari tidak berubah** (baseline 12 bulan).
4. **Tambahkan perubahan** sebagai baris terpisah: investasi, biaya berulang, manfaat. Jangan mencampur manfaat ke dalam angka dasar.
5. **Modelkan waktu.** Manfaat jarang penuh sejak bulan pertama. Beri masa belajar.
6. **Hitung kas bulanan**, bukan hanya laba. Ingat piutang, stok, cicilan, dan pengambilan pemilik.
7. **Buat minimal tiga skenario**: pesimis, dasar, optimis, ditambah satu guncangan (penjualan turun, klien hilang, orang kunci absen).
8. **Hitung sensitivitas** dua atau tiga asumsi yang paling menentukan.
9. **Tetapkan lantai kas** dan periksa setiap skenario terhadapnya.
10. **Periksa sendiri**: apakah kas akhir sama dengan kas awal ditambah semua arus? Apakah angka masuk akal dibanding baseline?

### Template lembar asumsi

| Kode | Asumsi | Nilai | Satuan | Sumber | Mutu | Kalau salah, dampaknya |
|---|---|---|---|---|---|---|
| A1 | | | | | | |
| A2 | | | | | | |
| A3 | | | | | | |

### Template proyeksi bulanan

| Baris | Bln 1 | Bln 2 | Bln 3 | ... | Bln 12 | Total |
|---|---|---|---|---|---|---|
| Penjualan / pendapatan | | | | | | |
| Harga pokok / biaya langsung | | | | | | |
| Beban operasional | | | | | | |
| Laba sebelum upah wajar keluarga | | | | | | |
| Upah wajar keluarga | | | | | | |
| Laba sesudah upah keluarga | | | | | | |
| Tambahan manfaat perubahan | | | | | | |
| Tambahan biaya berulang perubahan | | | | | | |
| Kas awal | | | | | | |
| Kas masuk | | | | | | |
| Kas keluar (termasuk investasi, cicilan) | | | | | | |
| Kas akhir | | | | | | |
| Di bawah lantai kas? | | | | | | |

### Template investasi dan skenario

| Pos investasi | Jumlah (Rp) | Dibayar bulan ke | Dari mana dananya |
|---|---|---|---|
| | | | |
| Cadangan tak terduga | | | |
| **Total** | | | |

| Skenario | Asumsi yang berubah | Kas terendah | Kas akhir tahun | Lolos lantai kas? | Tindakan kalau terjadi |
|---|---|---|---|---|---|
| Pesimis | | | | | |
| Dasar | | | | | |
| Optimis | | | | | |
| Guncangan | | | | | |

Jika memakai HPP, gunakan template di Buku Pabrik. Jika menilai alat, pakai tabel kelayakan investasi di bab peta otomatisasi Buku Pabrik: masalah, bukti, cara lebih murah, harga dari penawaran, penghematan bersih, payback, risiko, operator, rencana rusak.

### Contoh terisi: Pelita Jaya (ilustrasi)

Asumsi kunci:

| Kode | Asumsi | Nilai | Mutu |
|---|---|---|---|
| A1 | Penjualan, HPP, dan beban seperti Januari 2027, tanpa musim | 75 juta, 43 juta, 8,8 juta | Satu bulan data, lemah |
| A2 | Penyusutan (bukan kas) | Rp 1 juta per bulan | Dari C01 |
| A3 | Pokok cicilan bank (dari cicilan Rp 2,3 juta, bunga Rp 0,3 juta) | Rp 2 juta per bulan | Dari FAM1, dianggap tetap |
| A4 | Upah keluarga sebagai uang keluar | Rp 12 juta per bulan | Asumsi ilustrasi FAM1 |
| A5 | Investasi opsi B | Rp 7 juta di bulan 1 | Perkiraan, minta penawaran |
| A6 | Biaya berulang (waktu mencatat, batch uji) | Rp 0,5 juta per bulan | Perkiraan |
| A7 | Cacat turun dari 12 ke 6 per 100 mulai bulan 4 | 120 pcs x Rp 8.000 = Rp 0,96 juta per bulan | Dugaan, diuji pilot |
| A8 | Piutang, stok, dan utang tidak berubah | | Penyederhanaan |

Arus kas operasi bulanan tanpa perubahan:

```
Laba bersih 23,2 + penyusutan 1,0 - pokok cicilan 2,0 - upah keluarga 12,0 = 10,2 juta
Kas akhir 12 bulan tanpa perubahan = 52,7 + 12 x 10,2 = 175,1 juta
```

Angka 175,1 juta terlihat nyaman, tetapi asumsi A1 dan A8 sangat kuat. Tulis itu di bagian ringkasan.

Investasi:

| Pos | Rp |
|---|---|
| Timbangan digital | 600.000 |
| Termometer dan timer | 400.000 |
| Penahan sumbu | 500.000 |
| Rak dan label bahan | 1.500.000 |
| Bahan untuk batch uji dan latihan | 3.000.000 |
| Cadangan tak terduga | 1.000.000 |
| **Total** | **7.000.000** |

Manfaat bersih skenario dasar:

```
Manfaat bulan 4-12   = 9 x 0,96   = 8,64 juta
Biaya berulang       = 12 x 0,50  = 6,00 juta
Manfaat bersih tahun 1 = 2,64 juta
Kas akhir tahun 1 = 175,1 - 7,0 + 2,64 = 170,74 juta
```

Skenario manfaat:

| Skenario | Cacat akhir per 100 | Hemat per bulan | Bersih per bulan setelah 0,5 juta |
|---|---|---|---|
| Pesimis | 9 | 60 pcs x 8.000 = 0,48 juta | -0,02 juta |
| Dasar | 6 | 0,96 juta | 0,46 juta |
| Optimis | 4 | 160 pcs x 8.000 = 1,28 juta | 0,78 juta |

Payback sederhana skenario dasar 7 / 0,46 = sekitar 15 bulan setelah hasil tercapai. Dengan tiga bulan tanpa manfaat di awal, impas sekitar bulan ke-22. Skenario pesimis tidak pernah impas secara uang.

**Kejujuran asumsi.** Kalau hanya dilihat dari penghematan bahan, opsi B lemah. Alasan yang sebenarnya adalah mengurangi ketergantungan pada satu orang dan menjaga pesanan. Modelkan alasan itu sebagai guncangan:

```
Guncangan: Pak Hasan tidak bisa bekerja dan penjualan turun 20% selama 12 bulan
Hilang kontribusi (ilustrasi, rasio kontribusi 45%) = 75 x 20% x 45% = 6,75 juta/bulan
Kas akhir tahun = 170,74 - 12 x 6,75 = 89,74 juta
```

Lalu tanyakan: apakah pelatihan peracik kedua benar mengurangi penurunan 20% itu? Itu asumsi yang tidak bisa kamu buktikan dengan angka sekarang. Tulis sebagai penilaian, bukan hasil model.

Sensitivitas sederhana untuk biaya berulang:

| Biaya berulang per bulan | Manfaat bersih dasar tahun 1 |
|---|---|
| Rp 0,3 juta | 5,04 juta |
| Rp 0,5 juta | 2,64 juta |
| Rp 0,8 juta | -0,96 juta |

Temuan: biaya mencatat menentukan hasil. Jadi rancang catatan sesingkat mungkin.

### Contoh terisi: Studio Kanvas (ilustrasi)

Asumsi: margin kontribusi rata-rata Rp 36,5 juta per bulan, biaya tetap Rp 42 juta, kas bebas awal Rp 138 juta. Eksperimen AI berbiaya Rp 4 juta per bulan pada bulan 4 sampai 9 (total Rp 24 juta). Pembenahan jasa menambah kontribusi Rp 2 juta per bulan dari bulan 4 (total Rp 18 juta, **dugaan**). Lantai kas Rp 63 juta, yaitu 1,5 bulan biaya tetap.

```
Tanpa perubahan         : 138 - 12 x 5,5              = 72 juta
Dasar (B lalu C)        : 138 - 66 - 24 + 18          = 66 juta
```

Lihat baik-baik: opsi terpilih menghasilkan kas akhir **lebih rendah** daripada tidak berubah pada tahun pertama, dan nyaris menyentuh lantai 63 juta. Itu bisa diterima hanya kalau percobaan itu membuka sumber pendapatan berikutnya, dan itu belum terbukti.

Guncangan klien A berhenti mulai bulan 6 (kehilangan kontribusi 13,5 juta per bulan, yaitu pendapatan 16,5 dikurangi biaya langsung 3, selama 7 bulan = 94,5 juta):

| Skenario | Kas akhir tahun (Rp juta) | Di atas lantai 63? |
|---|---|---|
| Tanpa perubahan, A tetap | 72 | Ya |
| Dasar, A tetap | 66 | Ya, tipis |
| Dasar, pendapatan A turun separuh mulai bulan 6 | 66 - 47,25 = 18,75 | Tidak |
| Dasar, A berhenti mulai bulan 6 | 66 - 94,5 = -28,5 | Tidak, kas habis |

Tindakan yang lahir dari tabel ini: bicarakan kontrak klien A **sebelum** memulai percobaan AI, mulai bangun dua calon klien baru pada bulan 1, dan hentikan percobaan segera kalau ada tanda A berkurang. Tanpa tabel ini, tim akan merasa aman dengan "runway 25 bulan".

### Kesalahan umum

- **Angka ditulis langsung di rumus.** Perubahan asumsi tidak merambat dan kesalahan tersembunyi.
- **Laba dianggap kas.** Lihat lagi C01 dan FIN2.
- **Manfaat penuh sejak bulan pertama.**
- **Menghitung jam yang dihemat sebagai uang** padahal gaji tetap sama. Jam baru menjadi uang kalau biaya turun atau waktu itu menghasilkan produk terjual.
- **Tidak memberi upah wajar keluarga.** Laba tampak lebih besar daripada kenyataan bila peran diganti orang lain.
- **Skenario pesimis yang tetap menyenangkan.** Pesimis harus bisa membuat rencana gagal.
- **Mengarang angka supaya lengkap.** Tulis "belum tahu" dan jadikan tugas pengumpulan data.

### Checklist selesai

- [ ] Asumsi terpisah, diberi sumber dan mutu.
- [ ] Baseline tidak berubah dihitung.
- [ ] Kas bulanan 12 bulan, lantai kas ditetapkan.
- [ ] Minimal tiga skenario dan satu guncangan.
- [ ] Sensitivitas asumsi paling menentukan.
- [ ] Satu paragraf tentang apa yang tidak bisa ditunjukkan model.
- [ ] Spreadsheet asli di luar repo.

## 2.3 Tahap 6: Rencana Eksekusi, Suksesi, dan Transisi

### Tujuan

Mengubah keputusan menjadi roadmap 12 bulan, pemilik tugas, anggaran, risiko, serta rencana suksesi (pabrik) atau transisi (software). Rencana yang baik membuat setiap orang tahu apa yang dikerjakan minggu depan dan siapa yang memutuskan kalau hal tidak berjalan.

Rujukan: CST4 bab 4 dan 6 (manajemen proyek, pemilik dan tenggat), C10 bab 10, HRO4 bab 5 sampai 7 (perubahan dan resistensi), OPS4 bab 9 dan 10, FAM1 bab 8 (suksesi), FAM1 bab 10 (rencana darurat), AIM4 bab 9 dan 10 (ritme dan rencana transisi).

### Langkah

1. **Bagi 12 bulan menjadi fase** dengan pertanyaan yang dijawab tiap fase dan **gate**, yaitu titik keputusan dengan syarat tertulis.
2. **Tulis hasil, bukan kegiatan.** "Kartu takaran 5 warna dipakai pada 90% batch", bukan "membuat kartu takaran".
3. **Beri satu pemilik per hasil.** Dua pemilik sama dengan tidak ada.
4. **Periksa kapasitas jam.** Jumlahkan jam per orang per bulan, bandingkan dengan yang benar-benar tersedia.
5. **Susun anggaran** dan waktu bayarnya.
6. **Buat register risiko**: kejadian, peluang, dampak, tanda awal, pencegahan, rencana kalau terjadi, pemilik.
7. **Tulis rencana suksesi atau transisi** dengan kewenangan bertahap dan syarat naik tingkat.
8. **Tetapkan ritme tinjauan**: mingguan 30 menit, bulanan 90 menit, dan tinjauan gate.
9. **Uji rencana** dengan pre-mortem: bayangkan 12 bulan lagi gagal, lalu tulis sebabnya.

### Template roadmap 12 bulan

| Alur kerja | Bulan 1-3 | Bulan 4-6 | Bulan 7-9 | Bulan 10-12 | Pemilik |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |

| Gate | Tanggal | Syarat lanjut | Kalau tidak tercapai | Pemutus |
|---|---|---|---|---|
| G1 | | | | |
| G2 | | | | |
| G3 | | | | |

### Template tugas, jam, dan anggaran

| Hasil | Pemilik | Tenggat | Jam per bulan | Biaya (Rp) | Ukuran selesai |
|---|---|---|---|---|---|
| | | | | | |

| Orang | Jam tersedia per bulan | Jam terpakai rencana | Sisa |
|---|---|---|---|
| | | | |

### Template register risiko

Peluang dan dampak diberi skor 1 sampai 5; prioritas = peluang x dampak.

| No | Risiko | Peluang | Dampak | Skor | Tanda awal | Pencegahan | Kalau terjadi | Pemilik |
|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | |
| 2 | | | | | | | | |

### Template tangga kewenangan (suksesi)

Tingkat: 1 mengamati, 2 mengerjakan dengan pengawasan, 3 mengerjakan dan melapor sesudahnya, 4 memutuskan sendiri.

| Area keputusan | Pemegang sekarang | Tingkat penerus sekarang | Target bulan 6 | Target bulan 12 | Syarat naik | Batas nilai |
|---|---|---|---|---|---|---|
| | | | | | | |

```
Rencana darurat (diisi, disimpan terpisah dengan akses terbatas):
- Siapa memimpin produksi kalau pemegang utama tidak bisa hadir:
- Di mana buku takaran dan daftar pemasok (lokasi, bukan isinya):
- Siapa boleh membayar dan memesan, dengan batas:
- Siapa memberi tahu pelanggan:
```

Jangan menulis takaran, kontak pemasok, atau kata sandi di dokumen rencana yang dibagikan. Cukup sebut lokasi dan siapa yang punya akses.

### Template transisi (usaha software)

| Unsur | Sekarang | Bulan 6 | Bulan 12 | Gate |
|---|---|---|---|---|
| Lini pendapatan inti | | | | |
| Eksperimen | | | | |
| Konsentrasi klien terbesar | | | | |
| Jam eksplorasi per bulan | | | | |
| Kas bebas minimum | | | | |
| Peran tiap orang | | | | |

### Contoh terisi: Pelita Jaya (ilustrasi)

| Alur | Bulan 1-3 | Bulan 4-6 | Bulan 7-9 | Bulan 10-12 | Pemilik |
|---|---|---|---|---|---|
| Warna | Pilot takaran, kartu 3 warna | Kartu semua warna utama | Peracik kedua mandiri | Peracik ketiga latihan | Dina |
| Sumbu dan suhu | Catat suhu | Penahan sumbu, batas suhu | Audit bulanan | Perbarui SOP | Pak Joko |
| Bahan | Daftar pemasok (disimpan di luar repo) | Titik pesan ulang | Cadangan pemasok kedua | Tinjau kontrak | Dina |
| Kewenangan | Daftar keputusan | Dina pesan bahan sampai batas | Dina pegang jadwal | Tinjau tangga | Pak Hasan |

| Gate | Waktu | Syarat lanjut | Kalau gagal |
|---|---|---|---|
| G1 | Akhir bulan 3 | 80% batch mencatat takaran; cacat warna turun | Cari hambatan bersama Pak Joko, jangan beli apa pun |
| G2 | Akhir bulan 6 | Peracik kedua membuat 3 warna utama dengan cacat warna paling tinggi 1 poin di atas Pak Hasan | Perpanjang pendampingan |
| G3 | Akhir bulan 12 | Total cacat paling tinggi 6 per 100; 3 orang bisa meracik; pesanan tepat waktu 90% | Tinjau ulang opsi, termasuk tidak berubah |

| No | Risiko | P | D | Skor | Tanda awal | Pencegahan |
|---|---|---|---|---|---|---|
| 1 | Pak Hasan enggan mengajar | 3 | 5 | 15 | Sesi batal berulang | Sesi 30 menit, minta diajari sambil kerja |
| 2 | Catatan tidak diisi | 4 | 4 | 16 | Baris kosong di lembar | Satu baris per batch, dilihat tiap sore |
| 3 | Buku takaran hilang atau bocor | 2 | 5 | 10 | Salinan beredar | Akses terbatas, cadangan tertutup |
| 4 | Kebakaran atau cedera | 2 | 5 | 10 | Nyaris celaka | Aturan keselamatan Buku Pabrik dan OPS1 bab 8 |
| 5 | Pesanan melonjak saat latihan | 3 | 3 | 9 | Antrean pesanan panjang | Latihan di minggu sepi |
| 6 | Pemasok utama gagal kirim | 2 | 4 | 8 | Jadwal kirim bergeser | Cadangan pemasok (OPS3 bab 10) |

Tangga kewenangan:

| Area | Sekarang | Tingkat Dina | Bulan 6 | Bulan 12 | Batas |
|---|---|---|---|---|---|
| Pesan bahan rutin | Pak Hasan | 1 | 3 | 4 | Sampai Rp 5 juta per pesanan, ilustrasi |
| Jadwal produksi | Pak Hasan | 2 | 3 | 4 | |
| Harga untuk pelanggan baru | Pak Hasan | 1 | 2 | 3 | Di bawah margin minimum tidak boleh |
| Meracik warna | Pak Hasan | 1 | 2 | 3 | |
| Keputusan keuangan besar dan utang | Pak Hasan | 1 | 1 | 2 | Tetap bersama |

Batas Rp 5 juta mengikuti contoh FAM1, dan perlu diperiksa apakah pesanan bahan rutin biasanya lebih besar. Untuk kepemilikan dan warisan, itu ada di luar lingkup capstone ini. Rujuk FAM1 bab 9 dan libatkan ahli.

Kapasitas jam: Dina 8 jam per minggu, sekitar 34 jam sebulan. Rencana bulan 1-3: pendampingan produksi 14, catatan dan analisis 8, rapat dan wawancara 6, cadangan 6, total 34. Tidak ada ruang untuk alur tambahan. Kalau ide baru muncul, satu hal harus keluar.

### Contoh terisi: Studio Kanvas (ilustrasi)

| Unsur | Sekarang | Bulan 6 | Bulan 12 | Gate |
|---|---|---|---|---|
| Lini jasa | Kontribusi rata-rata 36,5 juta per bulan | 38,5 juta | 38,5 juta | Lingkup tertulis 100% proyek baru |
| Eksperimen AI | Belum ada | 3 klinik mencoba berbayar | Lanjut atau berhenti | 3 pelanggan membayar |
| Porsi klien terbesar | 36,3% | 33% | Di bawah 30% | Kontrak A diperbarui |
| Jam eksplorasi per bulan | 0 | 60 | 60 | Hanya kalau garansi turun |
| Kas bebas minimum | 138 juta | Di atas 63 juta | Di atas 63 juta | Langsung hentikan eksperimen bila terancam |

| No | Risiko | P | D | Skor | Tanda awal | Kalau terjadi |
|---|---|---|---|---|---|---|
| 1 | Klien A berkurang | 3 | 5 | 15 | Proyek berikut ditunda | Hentikan eksperimen, pangkas biaya |
| 2 | Bayu kelebihan beban | 4 | 4 | 16 | Lembur, tenggat lewat | Tunda fitur, batasi proyek baru |
| 3 | Tidak ada klinik mau membayar | 3 | 3 | 9 | Wawancara ramah tanpa komitmen | Berhenti di gate bulan 6 |
| 4 | Data pasien tertangani sembarangan | 2 | 5 | 10 | Data asli dipakai untuk uji | Hanya data contoh; cek aturan terbaru dan minta nasihat ahli (C11 bab 9) |

Data klinik bersifat sensitif. Jangan memasukkan data pasien asli ke layanan AI mana pun sebelum kamu memastikan aturan, kontrak, dan persetujuan yang berlaku.

### Pre-mortem

Ajak orang yang terlibat menulis sendiri-sendiri: "Sekarang 12 bulan kemudian dan rencana gagal. Apa yang terjadi?" Kumpulkan, gabungkan yang sama, masukkan ke register risiko. Teknik ini membuka kekhawatiran yang tidak akan diucapkan dalam rapat biasa.

### Komunikasi

Rencana yang hanya ada di laptopmu bukan rencana. Tulis pesan singkat untuk karyawan atau rekan: apa yang berubah, mengapa, apa yang tidak berubah, apa yang diminta dari mereka, dan kapan ada kesempatan bertanya. Untuk pabrik, umumkan hanya setelah Pak Hasan setuju pada isinya.

| Pendengar | Pesan utama | Kekhawatiran mereka | Kapan dan oleh siapa |
|---|---|---|---|
| | | | |

### Kesalahan umum

- **Roadmap berisi kegiatan**, sehingga sibuk tanpa hasil.
- **Tidak ada gate**, sehingga proyek lemah berjalan terus karena sudah terlanjur.
- **Kapasitas jam tidak dihitung.**
- **Register risiko diisi sekali** lalu dilupakan. Tinjau tiap bulan.
- **Suksesi disamakan dengan jabatan.** Kewenangan, pengetahuan, dan kepercayaan berpindah bertahap.
- **Suksesi tanpa pemilik yang berperan.** Pendiri perlu tahu apa perannya setelah menyerahkan (FAM1 bab 8).
- **Transisi yang membiarkan mesin inti rusak** demi hal baru.

### Checklist selesai

- [ ] Fase dan gate dengan syarat tertulis.
- [ ] Setiap hasil punya satu pemilik dan tenggat.
- [ ] Jam tidak melebihi yang tersedia.
- [ ] Anggaran cocok dengan model tahap 5.
- [ ] Register risiko dengan tanda awal dan pemilik.
- [ ] Tangga kewenangan atau tabel transisi.
- [ ] Rencana darurat tanpa rahasia di dalamnya.
- [ ] Pre-mortem dan pesan komunikasi.

## 2.4 Uji Silang Sebelum Pilot

Sebelum menjalankan pilot, periksa:

| Pertanyaan | Jawaban |
|---|---|
| Apakah opsi terpilih menjawab akar masalah di tahap 3? | |
| Apakah manfaat di model ada di roadmap sebagai hasil? | |
| Apakah asumsi paling lemah akan diuji oleh pilot? | |
| Apakah biaya pilot ada di anggaran? | |
| Siapa bisa menghentikan pilot, dan karena apa? | |

Kalau asumsi paling lemah tidak diuji pilot, pilih pilot lain.

## Kesalahan Umum

- **Menulis ulang diagnosis di memo.** Cukup angka yang menentukan keputusan.
- **Model rumit yang tidak dimengerti pemilik.** Satu halaman ringkasan harus bisa dibaca tanpa membuka rumus.
- **Rencana tanpa ruang untuk kejutan.**
- **Menyimpan rahasia di dokumen yang mudah dibagikan.**
- **Meminta persetujuan setelah uang dibelanjakan.**

## Rangkuman

Tahap 4 memilih arah dengan kriteria yang ditetapkan di muka dan opsi tidak berubah sebagai pembanding. Tahap 5 memperlihatkan apa yang terjadi pada kas di berbagai keadaan, termasuk ketika hasilnya tidak menyenangkan. Tahap 6 mengubah keputusan menjadi hasil, pemilik, jam, risiko, dan kewenangan. Kejujuran asumsi lebih penting daripada angka yang cantik.

## Glosarium

- **Opsi**: pilihan tindakan yang berbeda secara nyata.
- **Gate**: titik keputusan dengan syarat lanjut atau berhenti.
- **Lantai kas**: saldo terendah yang tidak boleh dilewati.
- **Register risiko**: daftar risiko dengan skor, tanda awal, dan pemilik.
- **Pre-mortem**: membayangkan kegagalan sebelum mulai untuk menemukan sebabnya.
- **Tangga kewenangan**: tahapan penyerahan hak memutuskan.

## Tugas Lapangan: Memo, Model, dan Rencana

Tulis memo keputusan, bangun spreadsheet model, dan susun rencana 12 bulan beserta register risiko. Tunjukkan memo kepada pemilik usaha atau rekanmu, catat keputusannya (setuju, ubah, atau tolak), dan perbarui dokumen. Simpan semuanya di luar repo.

## Bacaan Lanjutan

- Richard Rumelt, *Good Strategy Bad Strategy*.
- Annie Duke, *Thinking in Bets*.
- Gino Wickman, *Traction*.
