# Bab 1. Charter, Diagnosis, dan Akar Masalah

> CAP Proyek Akhir: Rencana dan Eksekusi Bisnis Nyata, bab 1 (tahap 1 sampai 3). Capstone adalah proyek penutup yang diambil dari bisnismu sendiri. Tidak ada ujian dan tidak ada kunci, karena yang dinilai adalah hasil kerjamu pada bisnis nyata. Semua angka di bab ini adalah **angka ilustrasi** tentang usaha fiktif, bukan data bisnismu.

## Tujuan Belajar

Setelah menyelesaikan bab ini kamu bisa:

- Menetapkan satu masalah utama dan lingkup proyek yang bisa diselesaikan dalam waktu yang kamu punya.
- Menulis project charter 2 sampai 3 halaman yang menyebut pihak terlibat, batas data, dan ukuran keberhasilan.
- Mengumpulkan data keuangan, operasi, pelanggan, dan organisasi, lalu menyusun baseline metrik yang bisa dibandingkan nanti.
- Memecah masalah menjadi issue tree, menguji hipotesis dengan data, dan menyusun daftar peluang berperingkat.

## Cara Belajar Bab Ini

Bab ini adalah panduan kerja, bukan materi baru. Alatnya sudah kamu pelajari di mata kuliah lain, jadi setiap tahap hanya menunjuk ke sana. Kalau satu alat terasa kabur, buka bab yang dirujuk, lalu kembali ke sini.

Perkiraan waktu dengan 8 sampai 10 jam per minggu (ilustrasi, sesuaikan dengan keadaanmu):

| Tahap | Perkiraan waktu | Hasil serahan |
|---|---|---|
| 1. Pilih masalah dan lingkup | 1 minggu | Project charter |
| 2. Diagnosis | 4 sampai 5 minggu | Laporan kondisi awal dan baseline |
| 3. Akar masalah dan peluang | 2 minggu | Issue tree dan daftar peluang berperingkat |

Seluruh capstone, sembilan tahap, bisa memakan waktu enam sampai sembilan bulan karena pilot sendiri butuh 8 sampai 12 minggu. Mulailah sekarang dan jangan menunggu semua mata kuliah selesai.

## 1.1 Cara Memakai Panduan Ini

### Dua contoh yang berjalan

Dua usaha fiktif mendampingi semua tahap.

**Pabrik Lilin Pelita Jaya.** Pak Hasan pemilik, Dina anaknya yang belajar menjadi penerus. Angka keuangan dasarnya dari C01 untuk Januari 2027: penjualan Rp 75.000.000, harga pokok penjualan Rp 43.000.000, beban lain Rp 8.800.000, laba bersih Rp 23.200.000, kas akhir bulan Rp 52.700.000. FAM1 menambahkan asumsi upah wajar keluarga, sehingga laba sesudah upah keluarga Rp 11.200.000. Data pengamatan produksi di capstone ini adalah **ilustrasi capstone** yang dibuat khusus, terpisah dari data mata kuliah lain.

**Studio Kanvas.** Raka, Sinta, dan Bayu menjalankan usaha software kecil yang merambah media dan AI. Angka dasarnya diambil dari diagnosis di AIM4 bab 2: pendapatan enam bulan Rp 273.000.000, biaya langsung Rp 54.000.000, biaya tetap Rp 42.000.000 per bulan, kas bebas Rp 138.000.000. AIM4 memakai beberapa set angka ilustrasi yang berbeda, dan capstone ini konsisten memakai set dari bab 2.

### Aturan data dan kerahasiaan

Repo belajar ini **publik**. Siapa pun bisa membaca isinya, dan yang pernah terunggah bisa tetap tersimpan walaupun kemudian dihapus.

> Jangan pernah menyimpan resep, takaran, kontak pemasok, harga beli, data pelanggan, gaji, saldo, atau angka asli usahamu di repo ini. Simpan semua di folder pribadi di luar repo, dengan akses terbatas dan cadangan.

Aturan praktisnya:

- Buat folder capstone di luar repo, misalnya di penyimpanan pribadi yang tidak tersinkron ke tempat umum. Di dalamnya, pisahkan data mentah, spreadsheet model, dan dokumen serahan.
- Yang boleh ada di repo hanya template kosong dan contoh fiktif.
- Saat meminta bantuan Claude, ganti nama orang dan pemasok dengan kode (Operator A, Pemasok 1), dan pakai angka yang diskalakan kalau angka asli tidak perlu untuk pertanyaanmu. Resep dan takaran tidak perlu ditempel sama sekali untuk membahas strategi.
- Sepakati dengan pemilik usaha siapa yang boleh melihat laporan capstone. Untuk pabrik, itu keputusan Bapak, bukan keputusanmu sendiri. Aturan penyimpanan rahasia di Buku Pabrik berlaku penuh di sini.

### Memilih pabrik atau software

Silabus menyebut pabrik lilin sebagai pilihan utama dan transisi software ke media dan AI sebagai pilihan kedua. Kamu boleh menggabungkannya dalam satu rencana grup asalkan fokusnya jelas. Saran: pilih satu sebagai proyek utama. Yang kedua hanya muncul sebagai batasan (jam dan uang yang tidak bisa dipakai) atau lampiran. Alasannya sederhana: dengan 8 sampai 10 jam per minggu, dua diagnosis dan dua pilot biasanya berakhir sebagai dua pekerjaan setengah jadi.

## 1.2 Tahap 1: Pilih Masalah dan Lingkup

### Tujuan

Menetapkan bisnis, satu pertanyaan utama, pihak yang terlibat, dan batas data yang boleh dipakai. Hasil serahannya project charter 2 sampai 3 halaman.

Charter adalah kesepakatan singkat tentang apa yang dikerjakan dan apa yang tidak. Fungsinya bukan formalitas. Ia melindungimu dari dua hal: proyek yang melebar tanpa ujung, dan perselisihan di bulan keempat karena orang lain mengira kamu sedang mengerjakan hal lain.

### Langkah

1. **Tulis daftar gejala**, bukan solusi. "Warna sering tidak sama" adalah gejala. "Perlu timbangan baru" adalah solusi yang menyamar. Kumpulkan sebanyak mungkin dari dirimu, pemilik, dan karyawan. Perumusan pertanyaan dibahas di CST1 bab 1.
2. **Saring dengan empat pertanyaan.** Apakah penting bagi usaha dalam 12 bulan? Apakah kamu bisa mendapat data? Apakah ada orang yang punya wewenang untuk bertindak? Bisakah satu pilot 8 sampai 12 minggu menyentuhnya?
3. **Rumuskan pertanyaan utama** dengan bentuk "Bagaimana [usaha] dapat [hasil] dalam [waktu] dengan [batasan]?" Hindari pertanyaan yang jawabannya sudah disisipkan.
4. **Daftar pihak terlibat** dan apa yang kamu minta dari tiap orang: waktu, data, izin, atau keputusan. Peta pemangku kepentingan dibahas di CST3 bab 7.
5. **Tetapkan batas data.** Data apa yang boleh dikumpulkan, siapa yang memberi izin, di mana disimpan, siapa yang boleh melihat, dan kapan dihapus. Untuk data karyawan dan pelanggan, lihat C11 bab 9.
6. **Tulis ukuran keberhasilan** yang bisa diperiksa orang lain, dua sampai empat ukuran saja.
7. **Minta persetujuan.** Bacakan charter ke pemilik usaha. Catat tanggal dan keberatannya. Persetujuan lisan cukup untuk usaha keluarga, asalkan kamu mencatatnya.

### Template project charter

Salin ke folder pribadi, lalu isi. Jaga total 2 sampai 3 halaman.

```
PROJECT CHARTER
Judul proyek        :
Penyusun            :
Tanggal             :
Sponsor (pemilik)   :

1. Latar belakang (maksimal 5 kalimat)
2. Pertanyaan utama (1 kalimat)
3. Mengapa sekarang
4. Lingkup: yang dikerjakan
5. Lingkup: yang TIDAK dikerjakan
6. Batasan (waktu, uang, jam, hal yang tidak boleh berubah)
7. Risiko awal proyek
```

| Pihak | Peran | Yang diminta darinya | Frekuensi bertemu | Sudah setuju? |
|---|---|---|---|---|
| | Pemilik / pengambil keputusan | | | |
| | Pelaksana | | | |
| | Pemberi data | | | |
| | Penguji / pendengar | | | |

| Data | Boleh dipakai? | Izin dari | Disimpan di | Siapa boleh lihat |
|---|---|---|---|---|
| Penjualan dan kas | | | | |
| Produksi dan cacat | | | | |
| Resep dan takaran | | | | |
| Pelanggan | | | | |
| Karyawan | | | | |

| Ukuran keberhasilan | Nilai sekarang | Target | Kapan diukur | Sumber data |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

```
Jadwal per tahap (tanggal target):
Tahap 1 ..  Tahap 2 ..  Tahap 3 ..  Tahap 4 ..  Tahap 5 ..
Tahap 6 ..  Tahap 7 ..  Tahap 8 ..  Tahap 9 ..
Aturan perubahan lingkup: siapa yang boleh menyetujui, dan dicatat di mana
```

### Contoh terisi: Pelita Jaya (ilustrasi)

**Judul:** Pabrik yang tidak bergantung pada satu kepala.

**Latar belakang:** Takaran warna, pilihan pemasok, dan beberapa keputusan proses hanya dipegang Pak Hasan. Dina mulai terlibat. Beberapa batch warnanya berbeda dari contoh yang disetujui pelanggan.

**Pertanyaan utama:** Bagaimana Pelita Jaya menjaga mutu dan laba dalam 12 bulan ke depan sambil membuat produksi tidak lagi hanya bergantung pada Pak Hasan?

**Lingkup:** mutu produk utama (lilin pilar), dokumentasi pengetahuan produksi, kewenangan harian Dina. **Tidak dikerjakan:** membuka produk baru, mengubah kepemilikan atau warisan, membeli mesin besar sebelum proses baku.

| Pihak | Peran | Yang diminta | Frekuensi | Setuju? |
|---|---|---|---|---|
| Pak Hasan | Pemilik | Waktu wawancara 45 menit, izin, keputusan | Seminggu sekali | Ya, lisan |
| Dina | Penyusun | Seluruh pekerjaan | Harian | Ya |
| Pak Joko | Peracik kedua | Ikut mencoba, mengisi catatan | Harian di produksi | Ya, dengan syarat tidak dipakai menilai dirinya |
| Ibu | Administrasi sesekali | Data penjualan lama | Sesuai kebutuhan | Ya |

| Ukuran | Sekarang (ilustrasi) | Target bulan 12 |
|---|---|---|
| Produk cacat per 100 yang dibuat | 12 | 6 |
| Orang yang bisa meracik warna utama sendiri | 1 | 3 |
| Pesanan dikirim tepat waktu | 70% | 90% |
| Laba bersih setelah upah keluarga per bulan | Rp 11,2 juta | Tidak turun |

**Batasan:** anggaran perbaikan Rp 7 juta, jam Dina 8 per minggu, resep tidak ditulis di luar buku yang disepakati.

Perhatikan permintaan Pak Joko. Karyawan yang takut data dipakai menilai dirinya akan mencatat yang "bagus". Tulis janji itu di charter dan tepati.

### Contoh terisi: Studio Kanvas (ilustrasi)

**Judul:** Menambah lini tanpa merobohkan yang menghidupi.

**Pertanyaan utama:** Haruskah Studio Kanvas menambah produk berbasis AI untuk klinik dalam 12 bulan, dan bagaimana caranya tanpa membuat kas bebas turun di bawah cadangan?

**Lingkup:** konsentrasi klien, pekerjaan garansi, eksplorasi satu produk kecil. **Tidak dikerjakan:** bisnis media, merekrut pegawai tetap baru, mengganti seluruh teknologi.

| Pihak | Peran | Yang diminta | Setuju? |
|---|---|---|---|
| Raka | Penjualan, pengambil keputusan | Data kontrak, prioritas | Ya |
| Sinta | Delivery | Catatan jam, keluhan klien | Ya |
| Bayu | Teknis | Estimasi kemampuan, waktu belajar | Ya |

| Ukuran | Sekarang | Target bulan 12 |
|---|---|---|
| Porsi klien terbesar | 36,3% | Di bawah 30% |
| Jam garansi per 6 bulan | 220 | Di bawah 120 |
| Pendapatan berulang | 20% | 30% |
| Kas bebas minimum | Rp 138 juta | Tidak di bawah Rp 63 juta (cadangan 1,5 bulan biaya tetap) |

### Kesalahan umum

- **Menulis solusi sebagai pertanyaan.** "Bagaimana memasang mesin cetak?" menutup pilihan sebelum diagnosis.
- **Lingkup tanpa daftar pengecualian.** Tanpa bagian "tidak dikerjakan", setiap ide baru terasa sah.
- **Target tanpa baseline.** Angka target sebelum pengukuran adalah tebakan. Tulis "diukur di tahap 2" kalau belum tahu.
- **Menganggap diam sebagai setuju.** Tanyakan langsung: "Ada yang Bapak keberatan?"
- **Terlalu banyak ukuran.** Sepuluh ukuran berarti tidak ada prioritas.

### Checklist selesai

- [ ] Pertanyaan utama satu kalimat dan tidak menyisipkan jawaban.
- [ ] Ada daftar yang tidak dikerjakan.
- [ ] Setiap pihak punya permintaan yang jelas.
- [ ] Batas data dan tempat simpan di luar repo sudah ditetapkan.
- [ ] Dua sampai empat ukuran keberhasilan.
- [ ] Pemilik sudah membaca dan memberi tanggapan yang dicatat.

## 1.3 Tahap 2: Diagnosis

### Tujuan

Mengumpulkan data keuangan, operasi, pelanggan, dan organisasi, lalu menyusun laporan kondisi awal beserta baseline metrik. **Baseline** adalah potret keadaan sebelum kamu mengubah apa pun. Tanpa baseline, pilot di tahap 7 tidak bisa dinilai.

Rujukan alat: C01 dan C02 untuk laporan keuangan dan biaya, FIN1 untuk rasio, FIN2 bab 1 dan 2 untuk kas dan proyeksi 13 minggu, C07 bab 2 dan 3 untuk peta proses dan bottleneck, OPS1 bab 2 untuk pengetahuan tacit, OPS2 bab 3 untuk data cacat, AIM4 bab 2 untuk diagnosis usaha software, FAM1 bab 2 dan 6 untuk peran dan fungsi di usaha keluarga.

### Langkah

1. **Buat daftar pertanyaan data** dari charter. Setiap ukuran keberhasilan harus punya sumber.
2. **Pilih metode per sumber**: catatan yang sudah ada, pengamatan langsung, lembar isian baru, dan wawancara. Teknik wawancara ada di CST1 bab 5 dan Buku Pabrik bab wawancara bapak.
3. **Kumpulkan minimal empat minggu** data operasi. Kalau usaha musiman, catat bahwa periode ini mungkin bukan bulan biasa.
4. **Cocokkan dua sumber.** Penjualan di buku dengan uang masuk di rekening, produksi dengan stok, jam yang dicatat dengan jam yang dibayar. Selisih adalah temuan, bukan gangguan.
5. **Tandai mutu tiap angka:** terukur (dari catatan atau hitung), diperkirakan (dari orang yang tahu), atau belum ada.
6. **Susun baseline** berupa 6 sampai 12 ukuran dengan definisi tertulis: apa yang dihitung, apa pembaginya, periode, siapa yang mencatat.
7. **Tulis laporan kondisi awal** maksimal 6 halaman: ringkasan satu halaman, lalu empat bagian data, lalu daftar yang belum kamu ketahui.
8. **Tunjukkan ke orang yang mengerjakan.** Tanyakan: "Ini cocok dengan yang Bapak lihat?" Perbedaan antara angka dan ingatan orang sering menjadi petunjuk terbaik.

### Template rencana pengumpulan data

| Pertanyaan | Sumber | Metode | Periode | Penanggung jawab | Status |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |

### Template baseline metrik

| Metrik | Definisi (pembilang dan pembagi) | Nilai awal | Periode | Mutu data | Sumber |
|---|---|---|---|---|---|
| Penjualan per bulan | | | | | |
| Margin kotor % | | | | | |
| Laba setelah upah wajar keluarga | | | | | |
| Kas bebas | | | | | |
| Cacat per 100 unit | | | | | |
| Pesanan tepat waktu % | | | | | |
| Jam kerja per unit atau per proyek | | | | | |
| Konsentrasi pelanggan terbesar % | | | | | |
| Orang yang bisa mengerjakan tugas kritis | | | | | |

### Template empat bagian data

```
LAPORAN KONDISI AWAL
0. Ringkasan satu halaman: tiga temuan terpenting, tiga hal yang belum diketahui
1. Keuangan   : laba rugi 3-12 bulan, kas, utang piutang, biaya per produk/proyek
2. Operasi    : peta proses, kapasitas, cacat, waktu, bahan, keselamatan
3. Pelanggan  : siapa membeli apa, porsi terbesar, keluhan, pesanan hilang
4. Organisasi : siapa melakukan apa, keputusan lewat siapa, pengetahuan di satu kepala
5. Keterbatasan data dan asumsi
```

Lembar pengamatan produksi per batch (versi lengkap ada di Buku Pabrik):

| Tanggal | Batch | Produk | Operator | Unit dibuat | Unit bagus | Jenis cacat (jumlah) | Takaran dicatat? | Menit per batch |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

Peta pengetahuan orang kunci:

| Tugas kritis | Siapa bisa sekarang | Siapa bisa dalam 6 bulan | Tertulis? | Risiko kalau orang itu absen |
|---|---|---|---|---|
| | | | | |

### Contoh terisi: Pelita Jaya (ilustrasi capstone)

**Keuangan.** Dari data C01 untuk Januari 2027: penjualan Rp 75.000.000, harga pokok Rp 43.000.000, sehingga margin kotor 32 / 75 = 42,7%. Laba bersih Rp 23.200.000, dan setelah upah wajar keluarga Rp 11.200.000. Kas Rp 52.700.000, piutang Rp 20.000.000, utang usaha Rp 26.000.000. FAM1 menunjukkan bahwa dari kas itu hanya sebagian kecil yang bebas dengan asumsi hati-hati, jadi jangan menganggap kas penuh sebagai anggaran perbaikan.

**Operasi.** Empat minggu pengamatan, 20 batch, direncanakan 100 lilin pilar tiap batch.

| Jenis cacat | Jumlah (pcs) | Porsi dari cacat | Per 100 dibuat |
|---|---|---|---|
| Warna tidak sama | 110 | 45,8% | 5,5 |
| Sumbu miring | 70 | 29,2% | 3,5 |
| Permukaan retak atau berlubang | 40 | 16,7% | 2,0 |
| Lain-lain | 20 | 8,3% | 1,0 |
| Total | 240 | 100% | 12,0 |

Tidak satu pun dari 20 batch punya catatan takaran pewarna. Waktu per batch tercatat hanya untuk 9 batch, sehingga belum layak dijadikan baseline.

**Pelanggan.** 14 dari 20 pesanan dikirim sesuai tanggal janji (70%). Enam yang terlambat: empat karena batch harus diulang warnanya, dua karena bahan belum datang.

**Organisasi.** Hanya Pak Hasan yang meracik warna tanpa ditemani. Pak Joko meracik beberapa warna dengan arahan. Keputusan pembelian, jadwal, dan harga semua lewat Pak Hasan.

| Tugas kritis | Bisa sekarang | Target 6 bulan | Tertulis? |
|---|---|---|---|
| Meracik warna | Pak Hasan | Pak Joko, Dina | Tidak |
| Mengatur suhu tuang | Pak Hasan, Pak Joko | Ditambah Mas Dedi | Tidak |
| Memesan bahan | Pak Hasan | Dina | Sebagian di buku catatan |
| Menagih pelanggan | Pak Hasan | Dina | Tidak |

**Yang belum diketahui:** kontribusi tiap produk (HPP hanya dihitung untuk pilar), apakah lilin ditolak bisa dilelehkan ulang dan berapa nilainya, serta penjualan bulan selain Januari.

Laporan yang jujur menyebut ketiga hal itu. Kalau kamu menebak dan menulisnya seakan fakta, penguji di tahap 8 akan menemukannya.

### Contoh terisi: Studio Kanvas (ilustrasi)

**Keuangan** (enam bulan, dari AIM4 bab 2): pendapatan Rp 273 juta, biaya langsung Rp 54 juta, margin kontribusi Rp 219 juta atau 80,2%. Margin rata-rata per bulan Rp 36,5 juta, biaya tetap Rp 42 juta, sehingga **net burn** (uang yang berkurang tiap bulan) sekitar Rp 5,5 juta. Kas bebas Rp 138 juta.

**Pelanggan:**

| Klien | Pendapatan 6 bulan (Rp juta) | Porsi | Pendapatan per jam (Rp) |
|---|---|---|---|
| A (jaringan klinik) | 99 | 36,3% | 130.000 |
| B (distributor) | 54 | 19,8% | 180.000 |
| C | 39 | 14,3% | 186.000 |
| Lainnya (D, E, lima kecil) | 81 | 29,6% | lihat AIM4 bab 2 |

**Operasi:** 1.756 jam tercatat dari 2.880 jam tersedia, utilisasi 61%. Pekerjaan garansi 220 jam dalam enam bulan.

**Organisasi:** Bayu satu-satunya yang paham struktur kode klien A. Belum ada yang di level mandiri untuk AI atau dukungan produk.

| Metrik baseline | Nilai |
|---|---|
| Pendapatan berulang | Rp 54 juta dari 273, sekitar 20% |
| Porsi klien terbesar | 36,3% |
| Jam garansi per 6 bulan | 220 |
| Runway kalau tidak ada perubahan | 138 / 5,5, sekitar 25 bulan |
| Runway kalau klien A berhenti | sekitar 7 bulan |

Runway 25 bulan dan 7 bulan sama-sama benar, tergantung apa yang terjadi. Tampilkan keduanya.

### Kesalahan umum

- **Mengumpulkan semua data.** Kumpulkan yang dibutuhkan untuk menjawab pertanyaan utama.
- **Mengubah proses sambil mengukur.** Kalau kamu memperkenalkan timbangan di minggu kedua pengamatan, baselinemu sudah tercemar.
- **Definisi yang berubah.** "Cacat" harus didefinisikan sekali, dengan contoh foto kalau perlu, dan dipakai sama oleh semua pencatat.
- **Mengira ingatan sebagai data.** "Biasanya jarang cacat" harus diberi label perkiraan.
- **Data karyawan dipakai menyalahkan.** Sekali terjadi, catatan jujur berhenti.
- **Mengabaikan keselamatan.** Kalau pengamatan menemukan bahaya, misalnya lilin ditinggal di atas api, bereskan segera. Itu tidak menunggu rencana. Aturan dasar ada di Buku Pabrik dan OPS1 bab 8.

### Checklist selesai

- [ ] Minimal empat minggu data operasi, atau alasan tertulis kenapa tidak.
- [ ] Baseline 6 sampai 12 ukuran dengan definisi dan mutu data.
- [ ] Empat bagian data terisi, keterbatasan ditulis.
- [ ] Minimal dua sumber dicocokkan.
- [ ] Orang yang mengerjakan sudah melihat temuan.
- [ ] Data asli ada di luar repo.

## 1.4 Tahap 3: Analisis Akar Masalah dan Peluang

### Tujuan

Menguji hipotesis, menemukan penyebab yang bisa ditindak, lalu menyusun issue tree dan daftar peluang berperingkat.

**Issue tree** adalah pohon yang memecah pertanyaan menjadi bagian yang tidak tumpang tindih dan, bersama-sama, cukup lengkap (prinsip MECE, CST1 bab 2). **Hipotesis** adalah dugaan yang bisa dibuktikan salah (CST1 bab 3). **Akar masalah** adalah sebab yang kalau dihilangkan, masalahnya berkurang dan tidak kembali (alat seperti lima mengapa dan diagram sebab-akibat ada di OPS2 bab 5).

### Langkah

1. **Tulis pertanyaan utama** di puncak pohon.
2. **Pecah menjadi 2 sampai 4 cabang** yang tidak tumpang tindih, lalu pecah lagi satu tingkat. Berhenti saat daunnya bisa diuji dengan data.
3. **Tulis hipotesis** di tiap daun penting, dengan cara menguji dan hasil yang akan membuatmu menolaknya. Yang terakhir wajib.
4. **Prioritaskan pengujian** menurut dampak dan biaya uji (CST1 bab 4). Uji dua atau tiga yang paling menentukan.
5. **Jalankan uji** dengan data yang sudah ada dulu. Tambah pengamatan hanya bila perlu.
6. **Tulis temuan** dalam bentuk "bukti, lalu simpulan, lalu tingkat keyakinan". Cara menyintesis ada di CST1 bab 7.
7. **Periksa biasmu** (CST1 bab 8). Tanyakan: bukti apa yang akan membantah simpulan favoritku?
8. **Ubah akar masalah menjadi peluang**, lalu nilai dan peringkatkan.

### Template issue tree

```
Pertanyaan utama:
  Cabang 1:
    1a.
    1b.
  Cabang 2:
    2a.
    2b.
  Cabang 3:
    3a.
```

### Template uji hipotesis

| Kode | Hipotesis | Cara uji | Data | Ditolak kalau | Hasil | Keyakinan |
|---|---|---|---|---|---|---|
| H1 | | | | | | |
| H2 | | | | | | |
| H3 | | | | | | |

### Template lima mengapa

```
Masalah:
Mengapa 1:
Mengapa 2:
Mengapa 3:
Mengapa 4:
Mengapa 5:
Akar yang bisa ditindak:
Cara memeriksa bahwa ini benar:
```

### Template daftar peluang berperingkat

Beri skor 1 sampai 5. Untuk **usaha** dan **risiko**, skor 5 berarti ringan, supaya semua skor searah.

| Peluang | Dampak (x3) | Bukti (x2) | Kemudahan (x2) | Risiko rendah (x1) | Total | Peringkat |
|---|---|---|---|---|---|---|
| | | | | | | |
| | | | | | | |
| | | | | | | |

Skor total = 3 x dampak + 2 x bukti + 2 x kemudahan + 1 x risiko rendah. Maksimum 40. Bobot ini pilihanmu; tulis alasannya dan periksa apakah urutan berubah kalau bobotnya disamakan.

### Contoh terisi: Pelita Jaya (ilustrasi capstone)

```
Bagaimana menjaga mutu dan laba tanpa bergantung pada Pak Hasan?
  1. Mutu produk
     1a. Warna tidak sama
     1b. Sumbu miring
     1c. Retak dan berlubang
  2. Ketepatan kirim
     2a. Batch ulang karena warna
     2b. Bahan terlambat
  3. Ketergantungan orang
     3a. Pengetahuan tidak tertulis
     3b. Keputusan semua lewat satu orang
  4. Laba
     4a. Biaya cacat
     4b. Harga jual dan campuran produk
```

| Kode | Hipotesis | Cara uji | Ditolak kalau | Hasil | Keyakinan |
|---|---|---|---|---|---|
| H1 | Warna tidak sama terutama karena takaran tidak ditimbang dan tidak dicatat, sehingga bergantung siapa yang meracik | Bandingkan cacat warna per peracik; amati cara menakar | Selisih antar peracik kecil dan takaran sebenarnya konsisten | Lihat tabel bawah | Sedang |
| H2 | Retak karena suhu tuang tidak diukur | Catat suhu dengan termometer pada 6 batch | Retak muncul merata di semua suhu | Belum cukup data | Rendah |
| H3 | Sumbu miring karena tidak ada penahan saat lilin mengeras | Amati; coba penahan pada 2 batch | Jumlah miring tidak berubah dengan penahan | 2 batch pertama turun, terlalu sedikit untuk disimpulkan | Sedang-rendah |

Pengujian H1 dengan data yang sudah ada:

| Peracik | Batch | Unit dibuat | Cacat warna | Cacat warna per 100 |
|---|---|---|---|---|
| Pak Hasan | 12 | 1.200 | 48 | 4,0 |
| Pak Joko (diarahkan) | 8 | 800 | 62 | 7,75 |
| Total | 20 | 2.000 | 110 | 5,5 |

Selisih hampir dua kali lipat mendukung H1, tetapi ada dua peringatan. Pertama, mungkin Pak Joko mendapat warna yang lebih sulit. Kedua, 20 batch adalah sampel kecil (C05 bab 5 tentang pengujian). Simpulan yang jujur: "Kemungkinan besar ada peran cara menakar; perlu diuji dengan penimbangan pada warna yang sama." Itu yang akan diuji di pilot.

**Lima mengapa untuk warna tidak sama** (ilustrasi):

```
Masalah   : warna batch tidak sama dengan contoh
Mengapa 1 : takaran pewarna berbeda antar batch
Mengapa 2 : ditakar dengan sendok dan perkiraan
Mengapa 3 : tidak ada kartu takaran yang dipakai
Mengapa 4 : takaran hanya ada di ingatan Pak Hasan
Mengapa 5 : selama ini hanya Pak Hasan yang meracik, tidak pernah ada kebutuhan menulisnya
Akar      : pengetahuan belum dipindahkan dan alat ukur tidak dipakai
```

Perhatikan bahwa akarnya bukan "Pak Joko kurang teliti". Kalau analisismu berhenti pada kesalahan orang, teruskan bertanya.

| Peluang | Dampak | Bukti | Kemudahan | Risiko rendah | Total | Peringkat |
|---|---|---|---|---|---|---|
| Timbang dan catat takaran, kartu resep | 5 | 4 | 4 | 4 | 35 | 1 |
| Latih Pak Joko dan Dina meracik (kewenangan bertahap) | 5 | 3 | 3 | 4 | 31 | 2 |
| Penahan sumbu | 3 | 3 | 5 | 5 | 30 | 3 |
| Termometer dan batas suhu tuang | 3 | 2 | 4 | 5 | 26 | 4 |
| Titik pesan ulang bahan | 3 | 2 | 4 | 5 | 26 | 4 |
| Tangki leleh bertermostat | 3 | 1 | 2 | 3 | 18 | 6 |

Cek hitungan baris pertama: 3x5 + 2x4 + 2x4 + 1x4 = 15 + 8 + 8 + 4 = 35.

**Biaya cacat** (ilustrasi). Kalau tiap lilin ditolak menghabiskan bahan dan tenaga sekitar Rp 8.000 dan tidak bisa diselamatkan, 240 cacat dalam empat minggu kira-kira Rp 1,92 juta. Kalau sebagian bisa dilelehkan ulang, angkanya lebih kecil. Catat angka itu sebagai perkiraan, lalu ukur. Temuan penting: keuntungan uang dari perbaikan mutu saja mungkin **tidak besar**. Alasan terkuat proyek ini adalah risiko orang kunci. Jangan membesar-besarkan angka penghematan supaya terlihat menarik.

### Contoh terisi: Studio Kanvas (ilustrasi)

```
Haruskah menambah produk AI tanpa melewati cadangan kas?
  1. Apakah mesin jasa cukup sehat untuk membiayai percobaan?
     1a. Konsentrasi klien
     1b. Jam garansi
     1c. Pendapatan berulang
  2. Apakah ada masalah klinik yang mau dibayar?
     2a. Masalah admin yang sering dan mahal
     2b. Kesediaan membayar
  3. Apakah tim mampu?
     3a. Kemampuan AI
     3b. Jam tersedia
```

| Kode | Hipotesis | Ditolak kalau | Hasil |
|---|---|---|---|
| H1 | Garansi membengkak karena lingkup tidak ditulis sebelum mulai | Proyek dengan lingkup tertulis punya garansi sama banyaknya | Dari catatan jam, sebagian besar jam garansi berasal dari dua proyek tanpa lingkup tertulis (ilustrasi). Keyakinan sedang |
| H2 | Klinik mau membayar bantuan admin pesan | Setelah 8 wawancara tidak ada yang menyebutnya masalah penting atau mau membayar | 3 dari 8 menyebutnya penting, 1 bersedia mencoba berbayar (ilustrasi). Keyakinan rendah |
| H3 | Jam kosong cukup untuk percobaan | Jam kosong habis untuk penjualan dan administrasi | Belum diperiksa |

Teknik wawancara pelanggan yang tidak menyetir ada di ENT1 dan MKT1. Ingat: "boleh juga" bukan kesediaan membayar.

| Peluang | Dampak | Bukti | Kemudahan | Risiko rendah | Total | Peringkat |
|---|---|---|---|---|---|---|
| Tulis lingkup dan catat permintaan perubahan | 4 | 4 | 5 | 5 | 35 | 1 |
| Negosiasi ulang harga dan kontrak klien A | 5 | 4 | 3 | 2 | 31 | 2 |
| Paket pemeliharaan bulanan | 4 | 3 | 4 | 4 | 30 | 3 |
| Prototipe asisten admin klinik | 4 | 1 | 2 | 2 | 20 | 4 |

Peluang yang paling menarik bagi tim (prototipe AI) ada di bawah karena buktinya paling tipis. Peringkat rendah bukan berarti ditolak. Artinya ia perlu bukti murah lebih dulu.

### Kesalahan umum

- **Pohon yang berisi daftar tugas.** Cabang harus berupa pertanyaan atau penyebab, bukan kegiatan.
- **Hipotesis yang tidak bisa salah.** "Komunikasi perlu diperbaiki" tidak bisa diuji.
- **Mencari bukti pendukung saja.** Tulis dulu kondisi penolakannya.
- **Berhenti di sebab pertama** atau pada kesalahan orang.
- **Skor yang disesuaikan** agar peluang favorit menang. Isi skor per kolom untuk semua peluang sebelum menjumlah.
- **Menyimpulkan kuat dari sampel kecil.** Tulis tingkat keyakinan.

### Checklist selesai

- [ ] Issue tree MECE minimal dua tingkat.
- [ ] Minimal tiga hipotesis dengan kondisi penolakan.
- [ ] Temuan diberi tingkat keyakinan.
- [ ] Akar masalah bukan "orangnya kurang teliti".
- [ ] Peluang diberi skor, bobot dijelaskan, dan uji bobot sama sudah dilihat.
- [ ] Satu paragraf "apa yang membuatku ragu".

## 1.5 Menghubungkan Tiga Tahap

Sebelum lanjut ke bab 2, baca tiga dokumenmu berurutan dan uji rantainya: apakah ukuran di charter muncul di baseline? Apakah akar masalah menjelaskan angka baseline? Apakah peluang teratas menjawab akar itu? Kalau rantai putus, perbaiki dokumen yang keliru, bukan menambah halaman.

Tulis **satu halaman sintesis** dengan pola jawaban di depan (CST3 bab 1):

```
Pertanyaan:
Jawaban sementara:
Tiga alasan (masing-masing dengan angka dan sumber):
Yang belum diketahui:
Keputusan yang dibutuhkan dari pemilik, dan kapan:
```

Contoh Pelita Jaya (ilustrasi): "Jawaban sementara: mulai dari membakukan takaran warna dan memindahkannya ke orang kedua, bukan membeli alat besar. Alasan: warna adalah 45,8% cacat; cacat warna peracik kedua hampir dua kali Pak Hasan; dan saat ini hanya satu orang yang bisa meracik tanpa arahan. Belum diketahui: nilai lilin yang bisa dilelehkan ulang, dan apakah hasil sama di warna lain."

## 1.6 Meminta Claude Membantu di Tiga Tahap Ini

Claude berguna sebagai rekan berpikir, bukan sumber data. Beri konteks, batasan, dan minta kritik.

```
Ini charter proyek capstone saya (nama dan angka sensitif sudah saya samarkan).
Tugasmu: cari pertanyaan yang menyisipkan jawaban, lingkup yang terlalu lebar,
dan ukuran yang tidak bisa diperiksa. Jangan memuji dulu.
Jangan menambahkan fakta tentang bisnis saya. Kalau butuh informasi, tanyakan.
```

```
Ini issue tree dan hasil uji hipotesis saya. Berperan sebagai orang yang
skeptis: beri tiga penjelasan lain yang belum saya uji, dan untuk masing-masing
sebutkan data termurah yang bisa membedakannya.
```

Periksa setiap saran dengan orang di lapangan. Claude tidak melihat pabrikmu atau klienmu.

## Kesalahan Umum

- **Melompat ke solusi** sebelum baseline. Kalau timbangan sudah dibeli sebelum tahap 3, catat jujur dan sesuaikan baseline.
- **Menunda karena data tidak sempurna.** Data kasar yang berlabel lebih berguna daripada menunggu sistem.
- **Memperlakukan pemilik sebagai objek.** Ia rekan proyek. Untuk percakapan sulit, lihat FAM1 bab 3.
- **Dokumen terlalu panjang.** Ringkas agar Bapak atau rekanmu mau membacanya.
- **Menyimpan data asli di repo publik.**

## Rangkuman

Tahap 1 menghasilkan charter: satu pertanyaan, lingkup dan pengecualian, pihak, batas data, ukuran. Tahap 2 menghasilkan potret awal yang jujur dengan baseline berdefinisi dan keterbatasan yang tertulis. Tahap 3 menghasilkan issue tree, hipotesis yang bisa ditolak, dan peluang berperingkat. Ketiganya harus tersambung. Semua dikerjakan dengan data asli di luar repo, dan setiap angka diberi label mutu.

## Glosarium

- **Charter**: dokumen kesepakatan tentang tujuan, lingkup, dan pihak proyek.
- **Baseline**: ukuran keadaan sebelum perubahan.
- **Issue tree**: pemecahan pertanyaan menjadi cabang yang bisa diuji.
- **Hipotesis**: dugaan yang bisa dibuktikan salah.
- **Akar masalah**: penyebab yang bila ditangani membuat masalah berkurang dan tidak kembali.
- **Net burn**: pengurangan kas bersih tiap bulan.
- **Runway**: lama kas bertahan pada net burn tertentu.

## Tugas Lapangan: Tiga Serahan Pertama

Kerjakan charter, laporan kondisi awal, dan issue tree dengan daftar peluang untuk bisnismu. Simpan di luar repo. Minta satu orang di usaha membaca charter dan temuan, lalu catat tanggapannya. Setelah itu minta Claude mengkritik versi yang sudah disamarkan, dan perbaiki sebelum masuk bab 2.

## Bacaan Lanjutan

- Barbara Minto, *The Pyramid Principle*.
- Ethan M. Rasiel, *The McKinsey Way*.
- Peter Block, *Flawless Consulting*.
