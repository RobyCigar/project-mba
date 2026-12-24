# Bab 6. Usability Testing: Menguji dengan Sedikit Orang

> TEC2 Desain Produk dan Pengalaman Pengguna, bab 6. Bab 2 membahas berbagai metode riset dan kapan dipakai, bab 5 cara membuat prototipe. Bab ini mendalami satu metode: mengamati orang mencoba menyelesaikan tugas dengan rancanganmu, lalu memperbaikinya. Aksesibilitas dibahas di bab 7. Wawancara pelanggan untuk menguji masalah sudah diajarkan di ENT1 bab 3. Studio Kanvas, Pabrik Lilin Pelita Jaya, produk "Kanvas Pesanan", para peserta, dan semua angka adalah contoh fiktif dan ilustrasi. Contoh sesi dan laporan di bab ini berdiri sendiri, bukan lanjutan tiga putaran prototipe di bab 5, sehingga rincian rancangannya (misalnya tombol draf) bisa berbeda.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan usability testing dari wawancara, survei, dan demo.
2. Menyusun rencana uji berisi pertanyaan, peserta, tugas, dan ukuran berhasil.
3. Menulis tugas uji yang tidak membocorkan jawaban.
4. Merekrut peserta dengan persetujuan yang jelas dan perlindungan data.
5. Memandu sesi tanpa mengarahkan peserta.
6. Menghitung dan menafsirkan tingkat keberhasilan, waktu, dan skor kepuasan dari sampel kecil.
7. Mengurutkan temuan menurut keparahan, lalu memutuskan perbaikan dan uji ulang.

## Cara Belajar Bab Ini

Sediakan sembilan sampai sepuluh jam: tiga jam membaca, satu setengah jam soal latihan, empat sampai lima jam tugas lapangan termasuk sesi dengan tiga orang. Kalau kamu sudah punya prototipe dari bab 5, pakai itu. Kalau belum, pakai aplikasi atau formulir yang sudah ada di usahamu.

Bagian tersulit bab ini bukan hitungannya, melainkan diam. Orang yang terbiasa mengarahkan akan gatal menjelaskan ketika peserta salah ketuk. Latih dulu pada satu teman sebelum menguji dengan calon pengguna.

## 6.1 Apa Itu Usability Testing

Usability testing adalah mengamati orang yang mewakili pengguna mencoba menyelesaikan tugas nyata dengan suatu rancangan, untuk menemukan di mana mereka kesulitan dan mengapa. Fokusnya perilaku: apa yang dilakukan, di mana berhenti, apa yang disangka.

Bedakan dari kegiatan yang mirip:

| Kegiatan | Yang ditanyakan | Yang tidak dijawab |
| --- | --- | --- |
| Demo | Apakah orang tertarik melihatnya | Apakah mereka bisa memakainya |
| Wawancara | Bagaimana mereka bekerja sekarang | Apakah rancanganmu dipahami |
| Survei | Seberapa banyak orang berpendapat tertentu | Di layar mana mereka tersesat |
| Uji fungsi (QA) | Apakah program berjalan sesuai spesifikasi | Apakah spesifikasinya bisa dipakai |
| Usability testing | Bisakah orang menyelesaikan tugas | Apakah pasar cukup besar atau mau membayar |

Aplikasi bisa lolos seluruh uji fungsi dan tetap membingungkan. Sebaliknya, aplikasi yang mudah dipakai belum tentu layak dijual. Pertanyaan yang berbeda memerlukan bukti yang berbeda.

### Tiga hal yang diukur

Kerangka yang umum dipakai (juga dalam standar ISO tentang usability) memakai tiga sisi:

- **Efektivitas:** apakah tugas diselesaikan dengan benar.
- **Efisiensi:** berapa usaha dan waktu yang diperlukan.
- **Kepuasan:** bagaimana pengalaman itu dirasakan.

Ketiganya bisa bertolak belakang. Peserta bisa puas tetapi salah mencatat jumlah. Itu keadaan berbahaya, karena mereka tidak sadar ada masalah.

## 6.2 Formatif dan Sumatif

Uji **formatif** dilakukan selama rancangan masih berubah, untuk menemukan masalah dan memperbaikinya. Sampelnya kecil, hasilnya daftar masalah dengan bukti. Uji **sumatif** dilakukan untuk menilai seberapa baik sebuah rancangan, misalnya membandingkan versi baru dengan versi lama atau dengan target. Hasilnya angka, dan butuh sampel yang jauh lebih besar agar bisa dipercaya.

Bab ini terutama tentang formatif, karena itulah yang paling berguna bagi usaha dengan dua atau tiga orang. Angka tetap dicatat, tetapi dibaca sebagai petunjuk, bukan bukti statistik.

### Moderasi dan lokasi

| Pilihan | Kelebihan | Kekurangan |
| --- | --- | --- |
| Dimoderasi, tatap muka | Bisa bertanya, melihat tangan dan lingkungan | Perlu waktu dan jadwal |
| Dimoderasi, jarak jauh | Menjangkau pengguna jauh | Koneksi dan berbagi layar bisa mengganggu |
| Tanpa moderasi | Banyak peserta, murah per orang | Tidak bisa bertanya, tugas harus sangat jelas |

Untuk Kanvas Pesanan, tatap muka di pabrik paling informatif, karena gangguan telepon, tangan berlilin, dan cahaya redup adalah bagian dari masalah yang diuji.

## 6.3 Mengapa Sedikit Orang Bisa Cukup

Pertanyaan pertama biasanya: "Masa lima orang cukup?" Jawabannya tergantung apa yang kamu cari.

### Model peluang menemukan masalah

Misalkan sebuah masalah muncul pada proporsi p pengguna. Peluang masalah itu muncul setidaknya sekali dalam n sesi adalah:

```
Peluang ditemukan = 1 - (1 - p)^n
```

Jakob Nielsen dan Thomas Landauer mempopulerkan model ini dan melaporkan rata-rata p sekitar 31% pada proyek yang mereka amati. Itu rata-rata pada kumpulan tertentu, bukan hukum alam. Dengan p = 31% dan n = 5:

```
1 - 0,69^5 = 1 - 0,156 = 84,4%
```

Sekarang lihat masalah yang lebih jarang:

| p | n = 3 | n = 5 | n = 8 | n = 15 |
| --- | --- | --- | --- | --- |
| 50% | 87,5% | 96,9% | 99,6% | 100,0% |
| 31% | 67,1% | 84,4% | 94,9% | 99,6% |
| 10% | 27,1% | 41,0% | 57,0% | 79,4% |
| 5% | 14,3% | 22,6% | 33,7% | 53,7% |

Lima orang sangat baik untuk menemukan masalah yang sering, tetapi cenderung melewatkan yang jarang. Kalau masalah jarang itu akibatnya berat, misalnya pesanan terhapus, jangan mengandalkan lima sesi saja. Tambahkan pemeriksaan ahli, pencatatan galat setelah dipakai, dan pengaman di rancangan.

### Berapa peserta untuk target tertentu

Rumus dibalik:

```
n = ln(1 - target) / ln(1 - p)
```

Untuk p = 31% dan target 85%: ln(0,15) / ln(0,69) = 5,11, jadi 6 orang. Untuk p = 10% dan target 80%: ln(0,20) / ln(0,90) = 15,3, jadi 16 orang.

### Batasan model

Model ini menganggap tiap peserta punya peluang sama menemui masalah, tugasnya sama, dan pengamat selalu mengenali masalah saat muncul. Ketiganya sering tidak benar. Bila penggunamu beragam, misalnya pemilik usaha berusia lanjut dan karyawan muda, hitung lima orang per kelompok yang benar-benar berbeda, atau setidaknya tiga sampai lima. Kalau tugas diganti, peluang juga dihitung ulang.

### Beberapa putaran kecil lebih baik daripada satu besar

Lima belas peserta sekaligus pada versi pertama akan menunjukkan masalah besar yang sama berkali-kali. Tiga putaran berisi lima orang, dengan perbaikan di antaranya, memberi kesempatan menemukan masalah yang sebelumnya tertutup oleh masalah besar dan memeriksa apakah perbaikanmu menimbulkan masalah baru.

## 6.4 Menyusun Rencana Uji

Rencana uji cukup satu sampai dua halaman.

| Bagian | Isi contoh Kanvas Pesanan |
| --- | --- |
| Tujuan | Memastikan pencatat bisa membuat dan memeriksa pesanan dari telepon |
| Pertanyaan | Apakah "ulangi pesanan" dipahami? Apakah kesalahan jumlah disadari? |
| Versi yang diuji | Prototipe interaktif versi 3 |
| Peserta | Lima pencatat pesanan usaha kecil; dua usia di atas 45 |
| Tugas | Tiga tugas, sekitar 20 menit |
| Ukuran | Selesai atau tidak, waktu, kesalahan, pertanyaan kemudahan |
| Kriteria berhasil | Minimal 4 dari 5 selesai tanpa bantuan; tidak ada kesalahan jumlah yang tersimpan |
| Peran | Sinta memandu, Bayu mencatat, Raka mengamati tidak bersuara |
| Data | Nama disamarkan; rekaman dihapus setelah 30 hari |
| Jadwal | Sesi Senin sampai Rabu, rapat analisis Kamis |

Tulis kriteria berhasil **sebelum** sesi pertama. Kalau ditulis sesudahnya, kriteria cenderung mengikuti hasil.

### Uji percobaan

Lakukan satu sesi percobaan dengan orang di luar tim. Kamu akan menemukan tugas yang membingungkan, tautan yang mati, dan sesi yang ternyata dua kali lebih lama. Data dari sesi percobaan tidak dihitung bila rancangan atau tugasnya berubah sesudahnya.

### Menyiapkan hari sesi

Banyak sesi rusak oleh hal sepele. Siapkan daftar periksa berikut:

- Prototipe dibuka di perangkat uji, baterai terisi, notifikasi pribadi dimatikan.
- Data awal dikembalikan ke keadaan semula sebelum tiap peserta. Pesanan yang dibuat P1 tidak boleh masih terlihat oleh P2.
- Lembar tugas tercetak, satu tugas per lembar.
- Teks persetujuan, lembar catatan berkode, dan alat ukur waktu.
- Rencana cadangan bila sinyal putus, misalnya prototipe yang tersimpan di perangkat atau versi kertas.
- Kode peserta sudah ditentukan.

Untuk jadwal, beri jeda paling sedikit lima belas menit antarsesi untuk menulis catatan dan mengatur ulang data. Datangi peserta pada waktu yang tidak mengganggu pekerjaannya. Menguji pencatat pesanan tepat saat toko paling ramai terdengar realistis, tetapi merugikan peserta. Tirukan gangguan dengan cara terkendali, misalnya pemandu berperan sebagai penelepon.

Jangan memperbaiki prototipe di tengah putaran, kecuali ada jalan buntu yang membuat tugas tidak mungkin diselesaikan. Bila terpaksa diperbaiki, catat sesi mana yang memakai versi mana, dan jangan gabungkan angkanya tanpa keterangan.

## 6.5 Menulis Tugas

Tugas yang baik menggambarkan situasi dan tujuan, bukan langkah. Ia tidak memakai kata yang sama dengan label di layar.

```
Buruk : Klik "Ulangi Pesanan" untuk Toko Sumber Terang.
Baik  : Toko Sumber Terang menelepon. Mereka minta dikirim sama
        seperti bulan lalu, ditambah 24 batang putih, hari Jumat.
        Catat permintaan itu.

Buruk : Cari menu laporan.
Baik  : Ayahmu bertanya pesanan mana yang harus jadi minggu ini.
        Jawab dengan bantuan aplikasi ini.
```

### Ciri tugas yang baik

- **Masuk akal** bagi peserta. Jangan meminta karyawan bagian produksi melakukan pekerjaan yang tidak pernah ia sentuh.
- **Punya titik selesai** yang bisa dinilai: tersimpan dengan barang, jumlah, dan tanggal yang benar.
- **Mandiri**, sehingga kegagalan di tugas pertama tidak menghalangi tugas kedua. Siapkan data awal untuk tiap tugas.
- **Berurutan dari mudah ke sulit**, agar peserta tidak patah semangat sejak awal.
- **Menyentuh risiko**, misalnya pelanggan bernama mirip atau jumlah yang mudah keliru.

Cetak setiap tugas di kertas terpisah. Peserta boleh membacanya berulang tanpa bergantung pada ingatan.

### Kriteria keberhasilan per tugas

Tentukan tiga tingkat: **berhasil** (benar tanpa bantuan), **berhasil dengan bantuan** (benar setelah petunjuk), dan **gagal** (menyerah, salah tanpa sadar, atau melewati batas waktu). Keberhasilan dengan bantuan jangan dilaporkan sebagai berhasil. Di dunia nyata tidak ada pemandu di samping pengguna.

## 6.6 Peserta, Persetujuan, dan Privasi

### Siapa yang direkrut

Cari orang yang pekerjaan dan kebiasaannya mirip pengguna sasaran. Untuk Kanvas Pesanan: orang yang mencatat pesanan di usaha kecil, bukan sesama pengembang. Tulis penyaring singkat:

1. Apakah dalam sebulan terakhir kamu mencatat pesanan pelanggan?
2. Lewat apa pesanan biasanya masuk?
3. Ponsel apa yang kamu pakai untuk kerja?

Hindari pertanyaan yang menebak jawaban yang kamu inginkan, seperti "Apakah kamu suka aplikasi baru?"

Keluarga dan teman mudah diajak, tetapi mereka ingin membantu kamu berhasil, sudah tahu maksudmu, dan sungkan mengkritik. Boleh untuk uji percobaan, jangan menjadi satu-satunya sumber bukti. Pengecualian: bila anggota keluarga memang pengguna sasaran, seperti Dina, ujilah dia, tetapi minta orang lain yang memandu bila bisa.

### Persetujuan

Sebelum sesi, jelaskan dengan bahasa biasa:

- Apa yang diuji (rancangannya, bukan orangnya).
- Apa yang direkam: layar, suara, atau wajah.
- Siapa yang bisa melihat, disimpan berapa lama, dan bagaimana dihapus.
- Bahwa peserta boleh berhenti kapan saja tanpa akibat.
- Imbalan bila ada, yang tetap diberikan meski peserta berhenti di tengah.

Contoh teks singkat:

```
Kami sedang mencoba rancangan aplikasi pencatatan pesanan. Yang diuji
aplikasinya, bukan kamu. Kami akan merekam layar dan suara, hanya untuk
tim (tiga orang), dan menghapusnya setelah 30 hari. Kamu boleh berhenti
atau menolak direkam. Apakah kamu setuju?
```

Bila peserta adalah karyawanmu sendiri, sadari ketimpangan kuasa. Katakan jelas bahwa hasilnya tidak dipakai menilai kinerja, dan pegang janji itu. Bila peserta adalah anak di bawah umur, diperlukan persetujuan orang tua atau wali. Aturan perlindungan data pribadi perlu diperiksa versi terbarunya.

### Menyimpan data

Beri kode peserta (P1, P2) di catatan dan simpan daftar nama terpisah. Jangan mengunggah rekaman ke layanan yang belum kamu baca ketentuan penggunaannya. Jangan memakai data pelanggan asli dalam tugas. Jangan memotong klip peserta untuk bahan promosi tanpa izin tersendiri yang jelas.

## 6.7 Memandu Sesi

Satu sesi 30 sampai 45 menit sudah cukup.

| Bagian | Waktu | Isi |
| --- | --- | --- |
| Pembukaan | 5 menit | Persetujuan, menenangkan, menjelaskan berpikir keras |
| Latar | 5 menit | Cara peserta bekerja sekarang |
| Tugas | 20 menit | Tiga tugas, satu per satu |
| Penutup | 10 menit | Skor kemudahan, pertanyaan terbuka, terima kasih |

### Berpikir keras

Teknik **think-aloud** meminta peserta mengucapkan apa yang dipikirkan sambil bekerja: "Saya cari tombol tambah... ini apa ya, draf?" Kalimat seperti itu menunjukkan model mental yang tidak terlihat dari ketukan. Contohkan sebentar dengan hal lain, misalnya sambil mencari kontak di ponselmu sendiri. Ingatkan dengan netral bila ia diam: "Apa yang sedang kamu pikirkan?"

Berpikir keras bisa memperlambat. Bila waktu penyelesaian penting, jangan campur: ukur waktu pada sesi tanpa berpikir keras, lalu tanya sesudahnya.

### Netralitas

| Situasi | Jangan | Katakan |
| --- | --- | --- |
| Peserta bertanya "Ini tombolnya?" | "Iya, yang itu" | "Menurutmu bagaimana?" |
| Peserta salah ketuk | "Bukan, di atas" | Diam, amati |
| Peserta berkata "Saya gaptek" | "Gampang kok" | "Kalau sulit, itu masalah rancangannya, dan itu yang kami cari" |
| Peserta memuji | "Terima kasih, kami bangga" | "Bagian mana yang membantu?" |
| Peserta terhenti lama | Langsung memberi tahu | "Apa yang kamu harapkan terjadi?" |

Tetapkan batas bantuan, misalnya setelah dua menit tanpa kemajuan atau setelah peserta tampak tertekan. Beri petunjuk sekecil mungkin, catat tugas sebagai "dengan bantuan", dan lanjutkan. Kalau peserta tidak nyaman, hentikan. Tidak ada temuan yang layak dibayar dengan membuat orang merasa bodoh.

### Naskah pembuka

```
Terima kasih sudah datang. Kami ingin tahu bagian mana dari rancangan ini
yang membingungkan. Tidak ada jawaban salah. Saya tidak membuat semua
bagiannya, jadi kamu tidak akan menyinggung saya. Sambil mencoba, ucapkan
apa yang kamu pikirkan. Saya mungkin tidak menjawab pertanyaan saat kamu
mencoba, supaya saya bisa melihat bagaimana kamu akan melakukannya sendiri.
```

Kalimat "saya tidak membuat semua bagiannya" hanya boleh dipakai bila benar. Kalau kamu pembuatnya, katakan saja: "Kritik jujur paling membantu saya."

## 6.8 Mencatat

Pencatat menulis pengamatan, bukan kesimpulan. Pisahkan apa yang terlihat dari apa yang kamu tafsirkan.

```
Pengamatan : P3 mengetik "24" pada kolom merah, bukan putih,
             lalu menekan Simpan tanpa membaca ringkasan.
Kutipan    : "Sudah masuk kan?"
Tafsiran   : Ringkasan tidak cukup menonjol; urutan warna mungkin
             membingungkan.
```

Format tabel memudahkan analisis:

| Peserta | Tugas | Waktu (detik) | Hasil | Kesalahan | Catatan |
| --- | --- | --- | --- | --- | --- |
| P1 | 1 | 74 | Berhasil | 0 | Mencari "ulangi" di daftar pelanggan |
| P2 | 1 | 121 | Bantuan | 1 | Mengira "draf" berarti tersimpan |
| P3 | 1 | 95 | Gagal | 1 | Jumlah masuk ke warna salah, tidak sadar |

Segera setelah sesi, sediakan sepuluh menit bagi pemandu dan pencatat untuk menulis tiga hal yang paling mencolok, selagi ingatan segar.

## 6.9 Mengukur

### Tingkat keberhasilan dan ketidakpastiannya

```
Tingkat berhasil = berhasil tanpa bantuan / jumlah peserta
```

Empat dari lima berarti 80%. Tetapi dengan lima orang, angka sebenarnya di populasi bisa jauh berbeda. Jeff Sauro dan James Lewis menyarankan selang kepercayaan "adjusted Wald" untuk sampel kecil. Untuk 95%, tambahkan sekitar 1,92 pada keberhasilan dan 3,84 pada jumlah:

```
p sesuaian = (4 + 1,92) / (5 + 3,84) = 0,670
selang     = 0,670 ± 1,96 x akar(0,670 x 0,330 / 8,84)
           = 0,670 ± 0,310
           = kira-kira 36% sampai 98%
```

Laporkan "4 dari 5 peserta berhasil", bukan "80% pengguna berhasil". Untuk mempersempit selang itu secara berarti, kamu butuh puluhan peserta.

### Waktu

Waktu tugas biasanya condong: kebanyakan cepat, satu dua sangat lama. Rata-rata biasa mudah tertarik oleh nilai ekstrem. Median atau rata-rata geometrik lebih tahan. Contoh waktu lima peserta yang berhasil: 60, 70, 80, 90, 200 detik.

```
Rata-rata biasa    = 500 / 5 = 100 detik
Median             = 80 detik
Rata-rata geometrik = akar pangkat 5 dari (60 x 70 x 80 x 90 x 200)
                    = sekitar 90,4 detik
```

Catat waktu hanya untuk yang berhasil, dan sebutkan berapa yang tidak. Waktu cepat pada tugas yang salah tidak berarti apa-apa.

### Kesalahan

Definisikan kesalahan sebelum sesi: salah barang, salah jumlah, salah tanggal, salah pelanggan. Bedakan kesalahan yang **disadari dan diperbaiki** dari yang **lolos**. Yang lolos jauh lebih berbahaya.

### Kemudahan menurut peserta

Setelah tiap tugas, tanyakan satu pertanyaan skala 1 sampai 7: "Seberapa mudah tugas tadi?" (dikenal sebagai Single Ease Question). Ringkas dan cepat.

Di akhir sesi, **System Usability Scale** (SUS) yang disusun John Brooke memberi sepuluh pernyataan dengan skala 1 (sangat tidak setuju) sampai 5 (sangat setuju), berselang antara pernyataan positif (nomor ganjil) dan negatif (nomor genap). Cara menghitung:

```
Butir ganjil : skor = jawaban - 1
Butir genap  : skor = 5 - jawaban
Skor SUS     = jumlah sepuluh skor x 2,5   (rentang 0 sampai 100)
```

Contoh jawaban satu peserta: 4, 2, 4, 1, 5, 2, 4, 2, 4, 3.

```
Ganjil : (4-1)+(4-1)+(5-1)+(4-1)+(4-1) = 3+3+4+3+3 = 16
Genap  : (5-2)+(5-1)+(5-2)+(5-2)+(5-3) = 3+4+3+3+2 = 15
SUS    = (16 + 15) x 2,5 = 77,5
```

SUS bukan persentase. Skor sekitar 68 sering dikutip sebagai rata-rata dari kumpulan studi, tetapi cek sumbernya sebelum memakainya sebagai patokan. Dengan lima peserta, SUS berguna untuk melihat arah antarversi, bukan untuk membuat klaim. Bila kamu menerjemahkan butirnya ke bahasa Indonesia, pakai terjemahan yang sama setiap putaran agar bisa dibandingkan.

### Angka dan cerita

Angka menunjukkan seberapa sering. Pengamatan menunjukkan mengapa. Laporan yang hanya angka tidak memberi tahu apa yang harus diubah. Laporan yang hanya cerita tidak menunjukkan seberapa luas masalahnya.

## 6.10 Menganalisis Temuan

### Mengumpulkan dan mengelompokkan

Tulis tiap pengamatan di satu kertas tempel, dengan kode peserta dan tugas. Kelompokkan yang serupa. Beri tiap kelompok nama berbentuk masalah, bukan solusi: "Peserta tidak membedakan draf dan tersimpan", bukan "Tambah warna pada tombol draf". Solusi dibahas setelah masalah disepakati.

### Menilai keparahan

Pertimbangkan tiga hal:

- **Dampak:** seberapa merugikan bila terjadi.
- **Frekuensi:** berapa peserta mengalaminya.
- **Ketahanan:** apakah orang belajar mengatasinya, atau terulang terus.

Skala sederhana:

| Tingkat | Arti | Tindakan |
| --- | --- | --- |
| 4 Kritis | Tugas gagal atau data salah tanpa disadari | Perbaiki sebelum rilis |
| 3 Berat | Sangat terhambat atau butuh bantuan | Perbaiki pada putaran ini |
| 2 Sedang | Melambat, bingung, tetapi selesai | Jadwalkan |
| 1 Ringan | Kosmetik | Bila sempat |

Sebuah masalah yang dialami satu orang tetapi menghasilkan pesanan salah tetap bisa tingkat 4. Frekuensi tidak menghapus dampak.

### Prioritas dengan nilai

Untuk membantu urutan, sebagian tim memakai skor:

```
Prioritas = dampak (1-4) x frekuensi (jumlah peserta) / upaya (jam)
```

| Temuan | Dampak | Peserta | Upaya (jam) | Skor |
| --- | --- | --- | --- | --- |
| A: Jumlah masuk ke warna salah | 4 | 2 | 4 | 2,0 |
| B: "Draf" disangka tersimpan | 3 | 3 | 2 | 4,5 |
| C: Ikon kalender tidak dikenali | 2 | 4 | 1 | 8,0 |
| D: Warna tombol kurang menarik | 1 | 2 | 1 | 2,0 |

Skor itu menaruh C di atas A. Padahal A menghasilkan pesanan salah yang berujung kiriman keliru. Aturan yang lebih aman: semua temuan tingkat 4 dikerjakan lebih dulu, tanpa melihat skor, baru sisanya diurutkan dengan skor. Skor adalah alat bantu diskusi, bukan hakim.

### Laporan satu halaman

```
Versi diuji : prototipe v3, 5 peserta, 3 tugas
Hasil       : Tugas 1: 3 dari 5 berhasil. Tugas 2: 5 dari 5.
              Tugas 3: 2 dari 5.
Kritis      : Jumlah masuk ke warna salah (P3, P5), tidak disadari.
Berat       : "Draf" disangka tersimpan (P2, P3, P4).
Berjalan baik: "Ulangi pesanan" dipahami 4 dari 5.
Keputusan   : ubah susunan warna, ubah draf; uji ulang 5 orang baru.
Belum tahu  : pemakaian saat sinyal putus, peserta usia di atas 60.
```

Sertakan hal yang berjalan baik, agar tidak ikut terubah tanpa sengaja.

## 6.11 Memperbaiki dan Menguji Ulang

Setiap perbaikan adalah hipotesis baru. Tulis: "Bila warna ditampilkan sebagai kartu besar dengan nama, jumlah salah warna tidak terjadi pada lima peserta." Lalu uji dengan peserta baru. Peserta lama sudah belajar, sehingga keberhasilannya tidak membuktikan apa-apa bagi pengguna baru.

Bandingkan antarputaran dengan hati-hati. Kalau keberhasilan naik dari 3/5 menjadi 5/5, itu tanda baik, tetapi selang ketidakpastiannya masih lebar. Kuatkan dengan alasan: apakah penyebab yang diamati memang hilang?

### Sesudah rilis

Uji tidak menggantikan pengamatan saat produk benar-benar dipakai. Pantau tanda sederhana: berapa pesanan diubah setelah disimpan, berapa dibatalkan, pertanyaan yang sering dikirim pengguna, dan apakah buku lama masih dipakai. Ini menyangkut data orang, jadi kumpulkan seperlunya dan beri tahu pengguna.

### Kapan sebuah temuan tidak diperbaiki

Tidak semua temuan harus dikerjakan. Menunda boleh bila dampaknya ringan, orang cepat belajar sesudah sekali mengalaminya, perbaikannya berisiko merusak hal yang sudah bekerja, atau fitur itu memang akan diganti. Tulis keputusan itu beserta alasannya dan tanda yang akan membuatmu meninjaunya lagi. Misalnya: "Ikon kalender dibiarkan; ditinjau bila ada peserta yang salah tanggal."

Yang tidak boleh ditunda diam-diam adalah masalah yang menghasilkan data salah, kehilangan data, membuka data orang lain, atau membuat pengguna menyetujui sesuatu tanpa sadar. Bila jadwal tidak memungkinkan perbaikan penuh, pasang pengaman sementara (konfirmasi tambahan, fitur dimatikan) atau tunda rilis bagian itu.

### Menyampaikan temuan

Orang yang membangun rancangan mudah merasa diserang oleh daftar masalah. Ajak mereka mengamati paling sedikit satu sesi. Melihat sendiri seorang pengguna tersesat jauh lebih meyakinkan daripada laporan. Saat menyampaikan, mulai dari tujuan uji, lalu hal yang berjalan baik, lalu masalah berurut keparahan, masing-masing dengan satu bukti singkat. Jangan menyebut nama peserta, dan jangan menyebut kesalahan mereka sebagai kebodohan.

Bila pemilik usaha menolak temuan karena "cuma satu orang", tanyakan apa akibatnya bila satu orang itu adalah pelanggan yang kirimannya salah. Sebaliknya, bila ia ingin mengubah semuanya karena satu komentar, tunjukkan seberapa sering dan seberapa berat masalahnya. Bukti dipakai ke dua arah.

### Membandingkan dua versi

Kadang pertanyaannya: versi A atau B? Bila setiap peserta mencoba keduanya, orang yang sama menjadi pembanding, tetapi ada **efek urutan**: versi kedua terasa lebih mudah karena peserta sudah memahami tugasnya. Atasi dengan menukar urutan. Dengan enam peserta, tiga mulai dari A dan tiga mulai dari B, dan tugasnya dibuat setara tetapi tidak persis sama (nama toko dan jumlah berbeda).

Bila tiap peserta hanya mencoba satu versi, tidak ada efek urutan, tetapi perbedaan antarorang bisa lebih besar daripada perbedaan antarversi. Dengan peserta sedikit, jangan menyatakan satu versi "menang" karena selisih satu keberhasilan atau beberapa detik. Cari perbedaan perilaku yang bisa dijelaskan, misalnya di A tiga orang tidak menemukan cara menambah warna sedangkan di B tidak ada. Bila selisihnya kecil dan taruhannya besar, kumpulkan data lebih banyak, atau pilih versi yang lebih murah dipelihara dan akui bahwa buktinya belum memisahkan keduanya.

Perbandingan angka yang sungguhan, seperti uji A/B pada ribuan pengunjung, memerlukan lalu lintas yang biasanya belum dimiliki usaha kecil. Dasar statistiknya ada di C05.

### Contoh catatan keputusan

Catatan pendek berikut menghubungkan temuan dengan tindakan, sehingga beberapa minggu kemudian kamu masih tahu mengapa sesuatu diubah:

| Temuan | Keputusan | Penanggung jawab | Cara memeriksa |
| --- | --- | --- | --- |
| Jumlah masuk ke warna salah | Nama warna diperbesar, ringkasan dibacakan | Bayu | Tidak ada jumlah salah yang lolos pada uji ulang |
| Draf disangka tersimpan | Draf dihapus, isian tersimpan otomatis | Sinta | Peserta bisa menyebut status pesanan dengan benar |
| Ikon kalender tidak dikenali | Ditambah teks "Tanggal antar" | Sinta | Tanggal dipilih tanpa bertanya |

Kolom terakhir yang sering hilang. Tanpa cara memeriksa, perbaikan dianggap selesai begitu dikerjakan, bukan begitu masalahnya hilang.

## 6.12 Uji Murah untuk Tim Kecil

Studio Kanvas tidak punya laboratorium. Yang dibutuhkan: ponsel berisi prototipe, satu kertas tugas, lembar catatan, dan ponsel kedua untuk merekam bila disetujui. Steve Krug menganjurkan jadwal rutin, misalnya satu pagi setiap bulan dengan beberapa peserta, dan memperbaiki masalah terberat saja.

Perkiraan biaya waktu satu putaran (ilustrasi):

```
Rencana dan tugas             3 jam
Merekrut dan menjadwalkan     2 jam
Sesi percobaan                1 jam
5 sesi x 45 menit x 2 orang   7,5 jam
Catatan sesudah sesi          5 x 10 menit x 2 orang = 1,7 jam
Analisis bersama 3 orang x 2 jam = 6 jam
Total                         21,2 jam-orang
```

Bandingkan dengan jam yang terbuang bila masalah kritis baru ditemukan setelah aplikasi dipakai dan pesanan salah dikirim.

### Uji kilat

Bila waktunya sangat sempit: tiga orang, satu tugas, lima belas menit per orang. Hasilnya tidak lengkap, tetapi masalah besar sering muncul dari sesi pertama. Sebutkan keterbatasannya di laporan.

### Membantu dari luar layar

AI bisa membantu merapikan catatan atau menyusun draf tugas. Jangan memakai "pengguna simulasi" sebagai pengganti peserta manusia: model tidak punya tangan berlilin, tidak diganggu telepon, dan cenderung menebak apa yang masuk akal. Jangan memasukkan rekaman atau catatan beridentitas ke layanan AI tanpa persetujuan peserta dan pemeriksaan ketentuan layanan.

## 6.13 Contoh Sesi: Membaca Kejadian Demi Kejadian

Berikut cuplikan fiktif sesi dengan P2, pencatat pesanan di toko lain, pada tugas "catat pesanan ulang ditambah 24 putih, antar Jumat".

| Waktu | Yang terjadi | Yang dilakukan pemandu |
| --- | --- | --- |
| 0:00 | P2 membaca tugas dua kali | Menunggu |
| 0:15 | Mengetuk "Pesanan baru" | Diam |
| 0:30 | "Ini harus ketik semua lagi?" | "Apa yang kamu harapkan?" |
| 0:40 | "Harusnya ada yang kemarin." Menggulir mencari | Diam |
| 1:05 | Kembali ke beranda, membuka daftar pelanggan | Diam |
| 1:20 | Menemukan "ulangi pesanan", mengetuknya | Diam |
| 1:50 | Menambah 24 pada baris merah, bukan menambah baris putih | Diam |
| 2:10 | Mengetuk Simpan, "Sudah." | "Coba bacakan pesanan yang tersimpan." |
| 2:30 | "Lho, merahnya jadi banyak." | "Apa yang akan kamu lakukan?" |

Tiga temuan muncul dari dua setengah menit. Pertama, "ulangi" dicari dari tombol "Pesanan baru", bukan dari halaman pelanggan. Kedua, cara menambah warna baru tidak terlihat sehingga jumlah diubah di baris yang ada. Ketiga, ringkasan tidak membuat kesalahan itu tampak sebelum disimpan.

Perhatikan permintaan "bacakan pesanan". Pertanyaan itu diajukan setelah peserta menyatakan selesai, sehingga tidak mengarahkan tindakannya, tetapi memeriksa apakah ia tahu apa yang tersimpan. Hasil tugas dicatat **gagal**, karena pesanan tersimpan salah dan kesalahan itu baru disadari setelah diminta.

Perhatikan juga apa yang tidak dilakukan pemandu: tidak menjelaskan, tidak minta maaf atas nama aplikasi, tidak berkata "nanti kami perbaiki". Setiap komentar seperti itu mengubah perilaku peserta pada tugas berikutnya.

## 6.14 Contoh Analisis Satu Putaran

Lima peserta mengerjakan tugas yang sama. Data ilustrasi:

| Peserta | Waktu (detik) | Hasil | SEQ | Titik masalah |
| --- | --- | --- | --- | --- |
| P1 | 60 | Berhasil | 6 | Mencari "ulangi" di beranda |
| P2 | 150 | Gagal | 4 | Ulangi, tambah warna |
| P3 | 70 | Berhasil | 6 | Tidak ada |
| P4 | 90 | Berhasil | 5 | Mencari "ulangi" di beranda |
| P5 | 200 | Bantuan | 3 | Tambah warna |

Ringkasannya:

```
Berhasil tanpa bantuan : 3 dari 5
Waktu yang berhasil    : 60, 70, 90 detik; median 70 detik
SEQ rata-rata          : (6 + 4 + 6 + 5 + 3) / 5 = 4,8
"Ulangi" dicari di beranda : P1, P2, P4 (3 dari 5)
Warna baru tidak ditemukan : P2, P5 (2 dari 5)
```

Penafsiran. P1 dan P4 berhasil, tetapi keduanya sempat mencari di tempat yang salah; tanpa mengamati, masalah itu tidak terlihat dari angka keberhasilan. SEQ P2 bernilai 4 padahal tugasnya gagal, tanda bahwa penilaian diri tidak selalu sejalan dengan hasil. Masalah warna hanya dialami dua orang, tetapi berujung pesanan salah, sehingga diberi tingkat 4. Masalah "ulangi" dialami tiga orang tetapi mereka akhirnya menemukannya, sehingga tingkat 2 atau 3.

Keputusan putaran: (1) tombol "Tambah barang lain" yang jelas di ringkasan dan jumlah per baris diberi nama warna besar; (2) pilihan "ulangi pesanan lalu" muncul di awal "Pesanan baru". Dua perubahan saja, agar pada uji berikutnya sebab dan akibat masih bisa ditelusuri.

## 6.15 Uji Jarak Jauh, Konten, dan Fitur AI

### Jarak jauh

Minta peserta membagikan layar ponselnya atau membuka prototipe di perangkat sendiri sambil bersuara lewat panggilan. Kirim tautan dan teks persetujuan sebelumnya. Sediakan lima menit untuk urusan teknis. Ingatkan peserta mematikan notifikasi agar pesan pribadinya tidak ikut terlihat atau terekam, dan hentikan rekaman bila itu terjadi.

### Tanpa moderasi

Tugas dikirim tertulis, peserta mengerjakan sendiri. Kamu kehilangan kesempatan bertanya, jadi tambahkan satu pertanyaan terbuka per tugas, seperti "Apa yang membuatmu ragu?" Periksa apakah jawaban menunjukkan peserta benar-benar mengerjakan tugasnya.

### Konten dan media

Untuk halaman berita, buletin, atau kursus, tugasnya menyangkut pemahaman: "Menurutmu halaman ini menawarkan apa? Di mana kamu akan mengetuk bila ingin berlangganan? Bagaimana cara berhenti?" Cara berhenti berlangganan juga harus diuji. Menyulitkannya dengan sengaja adalah pola menipu dan merusak kepercayaan.

### Fitur AI

Siapkan tugas yang di dalamnya keluaran AI sengaja mengandung satu kekeliruan yang realistis, lalu amati apakah peserta memeriksa dan memperbaikinya. Ukur bagian yang menyadari kekeliruan, bukan hanya waktu. Sesudah sesi, beri tahu peserta bahwa kekeliruan itu disengaja. Keluaran AI bisa berbeda dari satu percobaan ke percobaan lain, jadi untuk uji perbandingan, bekukan contoh keluarannya agar semua peserta melihat hal yang sama.

## 6.16 Evaluasi Heuristik sebagai Pelengkap

Evaluasi heuristik adalah pemeriksaan rancangan oleh beberapa orang berdasarkan prinsip kemudahan pakai, tanpa pengguna. Daftar yang paling dikenal adalah sepuluh heuristik Jakob Nielsen. Ringkasan dengan contohnya:

| Heuristik | Pertanyaan untuk Kanvas Pesanan |
| --- | --- |
| Status sistem terlihat | Apakah jelas pesanan sudah tersimpan? |
| Sesuai dunia nyata | Apakah istilahnya sama dengan di pabrik? |
| Kendali dan kebebasan | Bisakah membatalkan atau kembali? |
| Konsisten | Apakah "simpan" selalu berarti hal yang sama? |
| Cegah kesalahan | Apakah salah warna dibuat sulit terjadi? |
| Mengenali, bukan mengingat | Apakah pesanan lalu ditampilkan? |
| Fleksibel dan efisien | Adakah jalan cepat untuk pelanggan tetap? |
| Sederhana | Adakah isi layar yang tidak dibutuhkan? |
| Bantu pulih dari galat | Apakah pesan galat memberi jalan keluar? |
| Bantuan dan dokumentasi | Bila perlu, apakah petunjuknya mudah ditemukan? |

Caranya: dua atau tiga orang memeriksa sendiri-sendiri, mencatat pelanggaran dan tingkat keparahan, lalu menggabungkan. Gunakan sebelum uji dengan pengguna, agar masalah yang jelas sudah dibereskan. Hasilnya dugaan ahli. Ia bisa menandai hal yang sebenarnya tidak mengganggu pengguna, dan melewatkan masalah yang hanya muncul dari cara kerja nyata. Jangan laporkan sebagai "sudah diuji".

## 6.17 Studi Kasus

### Kasus 1: Semua berhasil, tetapi ada yang salah

Sinta menguji prototipe pada lima orang. Kelimanya menekan Simpan dan berkata "gampang". SUS rata-rata tinggi. Saat Bayu memeriksa isi pesanan, dua di antaranya menyimpan tanggal antar hari ini, padahal tugasnya Jumat, karena tanggal terisi otomatis.

Tingkat keberhasilan sebenarnya 3 dari 5, bukan 5 dari 5. Kriteria "berhasil" harus memeriksa isi, bukan hanya apakah tombol ditekan. Perbaikan rancangannya: tanggal antar dibiarkan kosong sampai dipilih, atau ditampilkan menonjol di ringkasan. Pilihan itu diuji pada putaran berikutnya. Pelajaran lain: kepuasan tinggi tidak membuktikan hasil benar.

### Kasus 2: Pemandu yang membantu

Raka memandu sesi dengan Pak Hasan. Saat Pak Hasan ragu, Raka berkata, "Yang biru itu, Pak." Dalam tiga tugas, Raka membantu enam kali. Laporannya: "Pak Hasan berhasil semua tugas."

Laporan itu keliru. Tugas yang dibantu harus dicatat sebagai "dengan bantuan", dan tiap titik bantuan adalah temuan. Untuk sesi berikutnya, Raka menjadi pengamat dan Sinta memandu dengan naskah. Perlu juga dipikirkan bahwa Pak Hasan mungkin bukan pengguna sasaran pencatatan. Bila ia hanya melihat daftar pesanan, tugasnya seharusnya "cari pesanan yang jatuh minggu ini".

### Kasus 3: Karyawan sebagai peserta

Pak Hasan ingin semua karyawan dites, direkam wajahnya, dan yang lambat "dilatih ulang atau dipotong bonusnya". Dina diminta mengatur.

Uji ini tentang rancangan, bukan orang. Menghubungkannya dengan bonus membuat peserta menyembunyikan kebingungan, sehingga data rusak, dan merugikan hubungan kerja. Saran Dina: jelaskan kepada ayahnya bahwa tujuan uji mencari kekurangan aplikasi, rekam layar dan suara saja bila cukup, minta persetujuan sukarela, dan pisahkan catatan uji dari penilaian kinerja. Karyawan yang menolak direkam tetap boleh ikut dengan catatan tertulis, atau tidak ikut tanpa akibat.

## 6.18 Kesalahan Umum

1. **Demo disangka uji.** Kamu yang memegang ponsel, pengguna hanya menonton.
2. **Tugas membocorkan jawaban.** Memakai label tombol dalam kalimat tugas.
3. **Membantu terlalu cepat.** Masalah hilang dari catatan.
4. **Bertanya "kamu suka?"** Jawaban sopan, bukan bukti.
5. **Hanya menguji teman dan sesama pengembang.**
6. **Melaporkan persentase dari lima orang** seolah mewakili semua pengguna.
7. **Mencampur temuan dengan solusi** sejak sesi masih berlangsung.
8. **Mengabaikan masalah jarang yang berdampak berat.**
9. **Menguji sekali, di akhir, saat sudah mahal diubah.**
10. **Merekam tanpa persetujuan jelas** atau menyimpan rekaman tanpa batas waktu.

## Rangkuman

Usability testing mengamati orang yang mewakili pengguna menyelesaikan tugas, untuk menemukan di mana dan mengapa rancangan gagal. Uji formatif dengan sedikit orang berguna menemukan masalah yang sering; model 1 - (1 - p)^n menunjukkan bahwa lima orang cukup kuat untuk masalah umum, lemah untuk yang jarang. Rencana uji menetapkan pertanyaan, peserta, tugas, dan kriteria berhasil sebelum sesi. Tugas menggambarkan situasi tanpa membocorkan jawaban. Peserta harus setuju dengan sadar, datanya dilindungi, dan yang diuji rancangannya, bukan orangnya. Pemandu netral, pencatat memisahkan pengamatan dari tafsiran. Angka seperti tingkat berhasil, waktu, dan SUS dibaca dengan hati-hati karena sampelnya kecil. Temuan diurutkan menurut dampak, frekuensi, dan ketahanan; yang kritis didahulukan. Perbaikan diuji ulang dengan peserta baru.

## Glosarium

- **Usability testing:** pengamatan orang mengerjakan tugas dengan rancangan.
- **Formatif:** uji untuk menemukan dan memperbaiki masalah.
- **Sumatif:** uji untuk menilai tingkat mutu rancangan.
- **Moderator (pemandu):** orang yang memimpin sesi tanpa mengarahkan.
- **Think-aloud:** peserta mengucapkan pikirannya sambil bekerja.
- **Penyaring:** pertanyaan untuk memilih peserta yang sesuai.
- **Tingkat keberhasilan:** bagian peserta yang menyelesaikan tugas dengan benar tanpa bantuan.
- **Rata-rata geometrik:** akar pangkat n dari hasil kali n nilai.
- **SEQ:** satu pertanyaan kemudahan setelah tugas.
- **SUS:** kuesioner sepuluh butir dengan skor 0 sampai 100.
- **Keparahan:** ukuran seberapa merugikan sebuah masalah.
- **Selang kepercayaan:** rentang perkiraan yang menunjukkan ketidakpastian.

## Soal Latihan

### A. Konsep

1. Apa beda usability testing dengan demo dan dengan uji fungsi (QA)?
2. Mengapa lima peserta bisa cukup untuk uji formatif tetapi tidak cukup untuk klaim "90% pengguna berhasil"?
3. Tulis ulang tugas "Klik menu Stok lalu tambah bahan" agar tidak membocorkan jawaban, dan jelaskan perubahanmu.
4. Mengapa keberhasilan dengan bantuan tidak boleh dihitung sebagai berhasil?
5. Sebutkan empat hal yang harus dijelaskan kepada peserta sebelum meminta persetujuan.

### B. Hitungan dan Penerapan

6. Dengan p = 20%, berapa peluang sebuah masalah muncul setidaknya sekali pada 5 peserta dan pada 10 peserta? Berapa peserta minimum untuk peluang 90%?
7. Dari 6 peserta, 5 berhasil tanpa bantuan. Hitung tingkat berhasil dan selang adjusted Wald 95% (tambah 1,92 dan 3,84). Tulis kalimat laporan yang jujur.
8. Waktu lima peserta yang berhasil: 40, 50, 55, 60, 180 detik. Hitung rata-rata biasa, median, dan rata-rata geometrik. Mana yang kamu laporkan dan mengapa?
9. Jawaban SUS seorang peserta, butir 1 sampai 10: 5, 1, 4, 2, 4, 2, 5, 1, 3, 2. Hitung skornya.
10. Empat temuan: E (dampak 4, 1 peserta, upaya 8 jam), F (dampak 3, 4 peserta, 6 jam), G (dampak 2, 5 peserta, 1 jam), H (dampak 1, 3 peserta, 2 jam). Hitung skor prioritas dan tentukan urutan pengerjaan.

### C. Kasus

11. Raka punya dua hari sebelum menunjukkan aplikasi kepada pelanggan pertama. Belum pernah ada uji pengguna. Susun uji kilat: siapa, tugas apa, apa yang dicatat, kriteria perbaikan, dan apa yang tidak boleh diklaim.
12. Uji dengan lima peserta menunjukkan 5 dari 5 menyukai fitur catat pesanan lewat suara, tetapi 2 dari 5 tidak menyadari jumlah yang salah dikenali. Sinta ingin merilis karena "semua suka". Apa keputusanmu dan alasannya?

## Tugas Lapangan: Uji dengan Tiga Orang

Gunakan prototipe bab 5 atau alat yang sudah dipakai di usahamu.

1. Tulis rencana uji satu halaman: dua pertanyaan, peserta, tiga tugas, dan kriteria berhasil.
2. Tulis teks persetujuan dan tentukan kapan data dihapus.
3. Lakukan satu sesi percobaan, lalu perbaiki tugas.
4. Uji tiga orang yang mirip pengguna sasaran. Minta izin sebelum merekam. Kalau sulit mendapat orang, uji dua dan jelaskan keterbatasannya.
5. Catat dengan format pengamatan, kutipan, tafsiran.
6. Kelompokkan temuan, beri tingkat keparahan, dan pilih maksimal tiga untuk diperbaiki.
7. Tulis laporan satu halaman, termasuk hal yang berjalan baik dan yang belum kamu ketahui.

Simpan laporan tanpa nama asli peserta.

## Bacaan Lanjutan

- Steve Krug, *Rocket Surgery Made Easy*. Panduan uji usability rutin yang sederhana untuk tim kecil.
- Steve Krug, *Don't Make Me Think*. Prinsip dasar kemudahan pakai.
- Jeffrey Rubin dan Dana Chisnell, *Handbook of Usability Testing*. Rujukan lengkap merencanakan dan menjalankan uji.
- Jeff Sauro dan James R. Lewis, *Quantifying the User Experience*. Statistik untuk sampel kecil.
- Tom Tullis dan Bill Albert, *Measuring the User Experience*. Memilih dan menafsirkan ukuran.
