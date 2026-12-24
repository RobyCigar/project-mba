# Bab 7. Metrik dan Ekonomi Media

> AIM3 Bisnis Media. Bab ini mengubah audiens, konten, dan model pendapatan menjadi angka yang bisa dipakai memutuskan. Siapkan spreadsheet. Semua angka contoh adalah **ilustrasi terpisah** dan bukan patokan pasar. Tarif iklan, biaya platform, dan angka industri berubah cepat, jadi cek yang terbaru sebelum memakainya.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan metrik yang membantu keputusan dari metrik yang hanya enak dilihat.
2. Menghitung CPM, RPM, fill rate, dan pendapatan iklan dari sebuah kanal.
3. Menghitung kontribusi per pelanggan, churn, umur pelanggan, dan LTV (lifetime value) per pembaca.
4. Menghitung biaya per konten secara penuh, termasuk jam kerja sendiri.
5. Membandingkan LTV dengan biaya akuisisi (CAC) dan menghitung masa balik modal.
6. Menghitung titik impas sebuah produk media dan menguji kepekaannya terhadap asumsi.
7. Menyusun dashboard kecil yang dibaca rutin dan menghasilkan tindakan.

Kalau di akhir bab kamu bisa menjawab "satu pembaca baru itu bernilai berapa bagi kami, satu konten memakan biaya berapa, dan kapan produk media ini menutup biayanya", tujuan bab ini tercapai.

## Cara Belajar Bab Ini

Alokasikan satu sampai dua minggu. Baca 7.1 sampai 7.4 untuk bahasa dasarnya, lalu hitung sendiri contoh Studio Kanvas di 7.5 sampai 7.8 sebelum melihat hasil. Bagian 7.9 dan seterusnya membahas cara memakai angka, dan di situ kesalahan paling mahal biasanya terjadi. Kalau kamu belum akrab dengan margin kontribusi, lihat lagi C02 Managerial Accounting. Funnel dan retensi sudah dibahas di bab 5, sedangkan jenis pendapatan di bab 6. Di sini keduanya dipertemukan dalam satu perhitungan.

## 7.1 Angka untuk Keputusan, Bukan untuk Pajangan

Bayangkan dua laporan bulanan sebuah media kecil. Laporan pertama berbunyi: "Tayangan naik 60 persen, pengikut tambah 1.200, satu video viral." Laporan kedua berbunyi: "Pelanggan berbayar naik dari 70 menjadi 80, sepuluh persen pelanggan lama berhenti, dan setiap edisi menghabiskan 10 jam kerja." Laporan pertama membuat semua orang senang. Laporan kedua membuat orang bisa memutuskan.

Ukuran yang naik tanpa mengubah keputusan apa pun sering disebut **vanity metric** (metrik kesombongan). Contohnya total pengikut, total tayangan sepanjang masa, atau jumlah unduhan yang tidak pernah dipakai lagi. Metrik seperti ini tidak selalu tidak berguna, tetapi tidak boleh menjadi penentu arah.

Metrik yang berguna punya tiga ciri:

- **Bisa ditindaklanjuti.** Kalau angkanya turun, kamu tahu pertanyaan apa yang harus diajukan.
- **Terhubung ke uang atau ke tujuan.** Ada jalur yang jelas dari angka itu ke pendapatan, biaya, atau kepercayaan.
- **Bisa dibandingkan.** Dihitung dengan cara yang sama tiap periode, sehingga naik turunnya berarti.

Uji sederhana: sebelum memasukkan sebuah angka ke laporan, lengkapi kalimat "Kalau angka ini turun 30 persen, kami akan ...". Kalau kalimatnya tidak bisa dilengkapi, angka itu cukup disimpan di arsip.

### Rantai nilai dalam angka

Media bisa dibaca sebagai rantai empat mata:

```
Konten dibuat  ->  Orang menjangkau dan memperhatikan  ->  Orang kembali  ->  Uang masuk
   (biaya)              (jangkauan)                        (retensi)        (pendapatan)
```

Setiap mata punya metriknya sendiri. Biaya per konten ada di awal, jangkauan dan keterlibatan di tengah, retensi dan pendapatan per pembaca di ujung. Kalau kamu hanya mengukur mata kedua, yaitu jangkauan, kamu tidak tahu apakah usaha ini sehat.

### Metrik yang menipu karena definisinya

Sebelum membandingkan angka, pastikan definisinya. "Pembaca" bisa berarti pengunjung unik, sesi, atau akun. "Tayangan video" di satu platform bisa dihitung setelah beberapa detik, dengan ambang yang berbeda dengan platform lain dan bisa diubah sewaktu-waktu. "Open rate" email dipengaruhi fitur privasi pada sebagian aplikasi email yang membuka gambar secara otomatis, sehingga angkanya bisa lebih tinggi daripada pembacaan nyata. Cek definisi terbaru di tiap alat yang kamu pakai, dan tulis definisi itu di dashboard. Perubahan definisi bisa membuat grafik melompat tanpa ada perubahan perilaku.

## 7.2 Metrik Audiens: Jangkauan, Keterlibatan, Kembali

Metrik audiens dapat dikelompokkan menjadi tiga.

| Kelompok | Contoh | Pertanyaan yang dijawab |
|---|---|---|
| Jangkauan | pengunjung unik, tayangan, penerima email | Berapa orang yang tersentuh? |
| Keterlibatan | open rate, click-through rate, waktu baca, komentar, balasan | Apakah mereka memperhatikan? |
| Kebiasaan | pembaca kembali, frekuensi per pekan, retensi, churn | Apakah mereka datang lagi? |

**Click-through rate (CTR)** adalah jumlah klik dibagi jumlah tayangan atau penerima yang melihat ajakan itu. Kalau 2.000 email terkirim dan 90 orang mengeklik tautan, CTR terhadap email terkirim adalah 4,5 persen. Kalau dihitung terhadap email yang terbuka (misalnya 800), angkanya 11,25 persen. Keduanya benar, tetapi jangan dicampur.

**Waktu baca** dan **completion rate** (persentase orang yang menyelesaikan sebuah konten) memberi isyarat apakah konten memenuhi janjinya. Konten yang diklik banyak tetapi ditinggalkan dalam sepuluh detik menunjukkan judul yang lebih menarik daripada isinya. Itu bukan hanya masalah metrik, melainkan masalah kepercayaan yang akan dibahas di bab 8.

### Sinyal yang lebih dekat dengan nilai

Beberapa sinyal kecil sering lebih berguna daripada angka besar:

- Balasan email berisi pertanyaan atau cerita.
- Pembaca meneruskan konten ke orang lain.
- Orang mencari kamu dengan nama, bukan hanya lewat topik.
- Pelanggan menyebut kontenmu saat membeli jasa.

Sinyal ini sulit dibuat otomatis, sehingga sering diabaikan. Catat secara manual dalam satu tabel sederhana: tanggal, siapa, apa yang dikatakan, dan konten yang memicunya. Setelah dua bulan, pola yang muncul bisa lebih jujur daripada grafik tayangan.

### Ukur per kohort

**Kohort** (cohort) adalah sekelompok orang yang mulai pada periode yang sama, misalnya semua pelanggan yang mendaftar di Maret. Rata-rata seluruh pembaca bisa menutupi masalah: pendaftar baru banyak sehingga total naik, padahal kohort lama terus menghilang. Contoh ilustrasi terpisah:

| Kohort | Bulan 0 | Bulan 1 | Bulan 2 | Bulan 3 |
|---|---|---|---|---|
| Januari (200 orang) | 200 | 150 | 128 | 115 |
| Februari (400 orang) | 400 | 260 | 200 | - |
| Maret (600 orang) | 600 | 330 | - | - |

Kohort Januari masih punya 75 persen anggota di bulan 1, Februari 65 persen, Maret 55 persen. Total pembaca aktif naik terus, tetapi mutu pendaftar baru turun. Penyebabnya bisa iklan yang menjangkau orang yang salah, janji yang dilebihkan, atau alur sambutan yang rusak. Tanpa tabel kohort, hal ini baru terlihat ketika sudah mahal.

## 7.3 Bahasa Iklan: CPM, RPM, Fill Rate

Iklan dan sponsor sering dijual dengan satuan per seribu.

**CPM** (cost per mille) adalah biaya yang dibayar pengiklan untuk seribu tayangan iklan.

```
CPM = biaya iklan / jumlah tayangan x 1.000
Pendapatan = tayangan / 1.000 x CPM
```

Contoh: sebuah situs menampilkan 150.000 tayangan iklan dalam sebulan dengan CPM Rp 20.000. Pendapatan kotornya 150 x 20.000 = Rp 3.000.000.

**RPM** (revenue per mille) adalah pendapatan yang benar-benar diterima penerbit per seribu tayangan halaman atau sesi. RPM sudah memperhitungkan potongan perantara, slot yang tidak terjual, dan beberapa slot per halaman. CPM adalah harga dari sisi pembeli, RPM adalah hasil di sisi penjual. Keduanya sering tertukar, dan pertukaran itu membuat proyeksi jadi terlalu optimistis.

**eCPM** (effective CPM) adalah total pendapatan dari suatu inventaris dibagi total tayangan, dikali seribu. Ia berguna untuk menyamakan model yang berbeda, misalnya membandingkan sponsor flat dengan iklan programatik.

**Fill rate** adalah persentase slot iklan yang benar-benar terisi. Kalau kamu punya 4 slot sponsor sebulan dan hanya 3 terjual, fill rate 75 persen. Proyeksi yang mengandaikan fill rate 100 persen hampir selalu meleset.

### CPM bisa dihitung dengan penyebut yang berbeda

Misalkan newsletter dengan 2.000 penerima, open rate 40 persen (800 pembukaan), dan sponsor membayar Rp 600.000 per edisi.

```
CPM berdasar penerima   = 600.000 / 2.000 x 1.000 = Rp 300.000
CPM berdasar pembukaan  = 600.000 / 800   x 1.000 = Rp 750.000
```

Harga yang sama terlihat sangat berbeda tergantung penyebutnya. Saat menjual atau membeli, sebutkan penyebutnya dengan terang. CPM newsletter niche sering jauh di atas CPM iklan banner umum karena audiensnya lebih terarah, tetapi besarannya tidak bisa diandaikan. Cek yang terbaru dan tanyakan pengiklan di niche-mu.

### Model bayar lainnya

| Model | Pengiklan membayar saat | Risiko ada di |
|---|---|---|
| CPM | iklan ditampilkan | pengiklan |
| CPC (per klik) | iklan diklik | dibagi |
| CPA (per aksi) | ada pendaftaran atau pembelian | penerbit |
| Sponsor flat | paket disepakati | tergantung perjanjian |

Semakin jauh titik bayar ke ujung funnel, semakin besar risiko penerbit, karena hasil bergantung pada penawaran dan halaman pengiklan yang tidak kamu kendalikan. Untuk CPA, pastikan cara pelacakan dan atribusinya disepakati tertulis.

## 7.4 Pendapatan per Pembaca dan Biaya per Konten

### ARPU

**ARPU** (average revenue per user) adalah pendapatan suatu periode dibagi rata-rata jumlah pengguna pada periode itu. Untuk media, sebut jelas "pengguna" yang dimaksud: penerima email, pengunjung unik bulanan, atau pelanggan berbayar. ARPU berdasar pengunjung unik biasanya sangat kecil karena banyak yang hanya lewat sekali.

### Biaya per konten

Biaya per konten adalah dasar semua keputusan produksi, tetapi paling sering dihitung salah karena jam kerja sendiri dianggap gratis. Komponennya:

- **Biaya langsung**: bayaran penulis lepas, ilustrasi, peralatan sewa, musik berlisensi.
- **Jam kerja**: riset, produksi, edit, distribusi, membalas pembaca, dikali tarif jam yang wajar.
- **Biaya bersama yang dialokasikan**: perangkat lunak, hosting, domain, komunitas, administrasi.

```
Biaya per konten = biaya langsung + (jam x tarif jam) + bagian biaya bersama
```

Tarif jam bukan gaji yang kamu bayarkan kepada dirimu, melainkan **biaya kesempatan**: apa yang hilang karena jam itu dipakai di sini dan bukan di pekerjaan lain. Untuk tim 2-3 orang seperti Studio Kanvas, jam adalah sumber daya paling langka.

### Biaya per seribu konsumsi

Untuk membandingkan jenis konten yang berbeda, hitung biaya per seribu pembaca atau pemirsa dalam jangka yang sama:

```
Biaya per 1.000 konsumsi = biaya konten / jumlah konsumsi x 1.000
```

Contoh ilustrasi terpisah. Artikel panduan berbiaya Rp 1.500.000 dan dibaca 3.000 kali selama 12 bulan, sehingga biayanya Rp 500.000 per seribu. Artikel berita berbiaya Rp 900.000 dan dibaca 1.500 kali, hampir semuanya pada minggu pertama, sehingga biayanya Rp 600.000 per seribu. Artikel panduan lebih mahal dibuat, tetapi lebih murah per pembaca dan masih bisa bekerja di tahun kedua.

Konten yang terus dicari orang lama setelah terbit disebut **evergreen**. Konten yang umurnya pendek disebut konten cepat (news atau tren). Kamu butuh keduanya, tetapi ekonominya beda: konten cepat harus membayar dirinya segera, konten evergreen boleh pelan asalkan terus dicari dan diperbarui. Pembaruan juga biaya, jadi masukkan ke hitungan.

## 7.5 Studio Kanvas: Menyusun Ekonomi Newsletter

Studio Kanvas (fiktif) mengelola sebuah newsletter mingguan untuk pemilik usaha kecil yang ingin memakai software. Datanya sebulan, seluruhnya ilustrasi terpisah:

| Data | Nilai |
|---|---|
| Penerima gratis dan berbayar | 2.000 orang |
| Pelanggan berbayar (bagian dari 2.000) | 80 orang, Rp 50.000 per bulan |
| Edisi per bulan | 4 |
| Sponsor | 4 slot, terjual semua, Rp 600.000 per slot |
| Jam per edisi | 10 jam, tarif Rp 100.000 |
| Biaya langsung per edisi | Rp 150.000 (ilustrasi) |
| Alat dan langganan | Rp 300.000 per bulan |
| Komunitas dan admin | 8 jam per bulan |
| Biaya pembayaran | 5 persen dari langganan |

### Pendapatan

```
Sponsor    = 4 x 600.000        = 2.400.000
Langganan  = 80 x 50.000        = 4.000.000
Total                           = 6.400.000
```

### Biaya

```
Edisi (jam)       = 4 x 10 x 100.000   = 4.000.000
Edisi (langsung)  = 4 x 150.000        =   600.000
Alat                                   =   300.000
Komunitas, admin  = 8 x 100.000        =   800.000
Biaya pembayaran  = 5% x 4.000.000     =   200.000
Total                                  = 5.900.000
Laba per bulan    = 6.400.000 - 5.900.000 = 500.000
```

Kalau jam kerja dianggap gratis, newsletter ini tampak untung Rp 5.300.000. Dengan jam dihitung, untungnya Rp 500.000. Dua angka itu menjawab pertanyaan berbeda: berapa uang kas yang tersisa, dan apakah jam tim dibayar layak. Untuk memutuskan apakah diteruskan, pakai yang kedua, lalu tambahkan manfaat tak langsung seperti calon klien jasa (lihat 7.10).

Perhatikan konsentrasi: langganan Rp 4.000.000 dan sponsor Rp 2.400.000. Kalau sponsor satu-satunya mundur, newsletter langsung rugi Rp 1.900.000. Satu angka ringkas, **pangsa pendapatan dari pembayar terbesar**, layak masuk dashboard.

## 7.6 Churn, Umur Pelanggan, dan LTV

**Churn** adalah persentase pelanggan yang berhenti dalam satu periode.

```
Churn bulanan = pelanggan yang berhenti selama bulan itu / pelanggan di awal bulan
```

Kalau awal bulan ada 80 pelanggan berbayar dan 4 berhenti, churn 5 persen. Pelanggan baru yang masuk di bulan itu tidak mengurangi churn. Jangan dihitung dari selisih awal dan akhir saja.

Kalau churn stabil, perkiraan umur rata-rata pelanggan adalah:

```
Umur rata-rata (bulan) = 1 / churn bulanan
```

Dengan churn 5 persen, umurnya sekitar 20 bulan. Dengan churn 10 persen, sekitar 10 bulan.

### Kontribusi, bukan harga

LTV dihitung dari **margin kontribusi** per pelanggan, yaitu harga dikurangi biaya yang benar-benar naik karena pelanggan itu ada. Di newsletter, biaya variabel utamanya biaya pembayaran 5 persen.

```
Kontribusi per bulan = 50.000 - (5% x 50.000) = 47.500
LTV = kontribusi per bulan / churn
    = 47.500 / 0,05 = Rp 950.000
```

Biaya membuat edisi tidak masuk kontribusi karena tidak bertambah saat pelanggan bertambah satu. Biaya itu muncul lagi di titik impas (7.8).

Perhatikan kepekaannya. Kalau churn 10 persen, LTV turun menjadi Rp 475.000, tepat separuh. Penurunan churn dari 10 ke 5 persen menggandakan nilai setiap pelanggan. Karena itu retensi sering lebih bernilai daripada tambahan pendaftar.

### Nilai uang menurut waktu

Uang yang diterima 20 bulan lagi lebih kecil nilainya daripada uang hari ini, dan juga lebih tidak pasti. Cara sederhana memperhitungkannya:

```
LTV terdiskonto = kontribusi / (churn + tingkat diskonto per bulan)
                = 47.500 / (0,05 + 0,01) = sekitar Rp 791.667
```

Untuk usaha kecil, kamu boleh memakai versi sederhana asalkan membatasi horizon, misalnya hanya menghitung 24 bulan. Jangan mengandalkan pelanggan yang umurnya diperkirakan 50 bulan dari data tiga bulan.

### LTV pembaca gratis

Sebagian besar pembaca tidak membayar, tetapi tetap bernilai lewat sponsor dan peluang berbayar. Asumsi ilustrasi: churn pembaca 4 persen per bulan (umur 25 bulan), pendapatan sponsor per penerima per bulan Rp 2.400.000 / 2.000 = Rp 1.200, dan peluang seorang pembaca baru suatu saat menjadi pelanggan berbayar 4 persen.

```
Nilai sponsor seumur pembaca  = 1.200 / 0,04       = 30.000
Nilai harapan langganan       = 4% x 950.000       = 38.000
LTV pembaca baru                                   = 68.000
```

Angka Rp 68.000 ini bukan uang yang diterima dari satu orang. Ia rata-rata harapan dari banyak orang: sebagian besar menyumbang sedikit, beberapa menyumbang besar. Dua asumsi paling rapuh ada di sini. Sponsor mungkin tidak bisa dijual sejumlah itu saat daftar tumbuh, dan angka konversi 4 persen harus dibuktikan dengan kohort, bukan dikira-kira.

## 7.7 CAC dan Masa Balik Modal

**CAC** (customer acquisition cost) adalah biaya total mendapatkan satu pelanggan baru, atau di sini satu pembaca baru. Masukkan iklan berbayar **dan** jam kerja promosi.

Ilustrasi: Studio Kanvas memasang iklan Rp 1.500.000 dan memakai 5 jam kerja (Rp 500.000), menghasilkan 100 pendaftar gratis.

```
CAC = (1.500.000 + 500.000) / 100 = Rp 20.000
LTV / CAC = 68.000 / 20.000 = 3,4
```

Rasio 3 sering disebut sebagai patokan kasar di industri langganan, tetapi itu bukan hukum. Rasio yang baik bergantung pada seberapa cepat uang kembali dan seberapa yakin kamu pada LTV-nya.

### Masa balik modal

```
Kontribusi bulanan harapan per pembaca baru
  = sponsor 1.200 + 4% x 47.500 = 1.200 + 1.900 = 3.100
Masa balik modal = 20.000 / 3.100 = sekitar 6,5 bulan
```

Ini versi optimistis, karena mengandaikan konversi ke berbayar terjadi segera. Kenyataannya, pembaca butuh waktu untuk percaya, sehingga balik modal lebih lama. Untuk tim dengan kas tipis, masa balik modal kadang lebih penting daripada LTV yang tinggi: LTV besar tetapi baru kembali dalam dua tahun tidak menolong gaji bulan depan.

### Sumber akuisisi tidak sama

Hitung CAC, retensi, dan konversi per sumber. Ilustrasi terpisah:

| Sumber | CAC | Churn bulanan | Konversi berbayar |
|---|---|---|---|
| Iklan berbayar | 20.000 | 6% | 3% |
| Rujukan pembaca | 6.000 | 3% | 7% |
| Konten pencarian | 9.000 | 4% | 5% |

Rujukan pembaca jelas paling sehat, tetapi volumenya terbatas. Iklan berbayar bisa diperbesar tetapi mutunya lebih rendah. Keputusan yang baik mengisi sumber yang sehat sampai habis, baru menambah sumber yang lebih mahal, dan selalu memeriksa apakah CAC naik saat belanja diperbesar.

## 7.8 Titik Impas dan Uji Kepekaan

Titik impas menjawab: berapa pelanggan berbayar agar newsletter menutup biaya tetap?

Biaya tetap bulanan: jam edisi Rp 4.000.000, biaya langsung Rp 600.000, alat Rp 300.000, admin Rp 800.000, total Rp 5.700.000. Sponsor menutup Rp 2.400.000. Sisanya ditutup langganan.

```
Pelanggan impas = (5.700.000 - 2.400.000) / 47.500 = 69,5 -> 70 orang
```

Dengan 80 pelanggan, ada bantalan 10 orang. Dengan churn 5 persen, sekitar 4 orang pergi tiap bulan, jadi kalau tidak ada pendaftar berbayar baru, bantalan habis dalam dua sampai tiga bulan.

### Uji kepekaan

Ubah satu asumsi setiap kali dan lihat apa yang terjadi.

| Skenario | Dampak |
|---|---|
| Sponsor hanya terjual 2 slot | Pendapatan turun 1.200.000, impas naik menjadi 95 pelanggan |
| Harga naik ke 60.000 (churn tetap) | Kontribusi 57.000, impas menjadi 58 pelanggan |
| Jam per edisi turun dari 10 ke 8 | Biaya turun 800.000, impas menjadi 53 pelanggan |
| Churn naik ke 8% | Impas sama, tetapi LTV turun menjadi 593.750 |

Baris terakhir penting. Titik impas bulanan tidak berubah oleh churn, tetapi usaha menjadi jauh lebih sulit dipertahankan karena harus mengganti lebih banyak orang setiap bulan. Satu metrik tidak pernah cukup.

Kenaikan harga di baris kedua juga mengandaikan churn tetap. Dalam kenyataan, sebagian pelanggan bisa pergi. Hitung berapa kehilangan yang masih bisa ditoleransi: dengan harga baru, pendapatan kontribusi 80 orang lama sama dengan 3.800.000 (80 x 47.500) jika tersisa sekitar 67 orang (3.800.000 / 57.000). Jadi kamu boleh kehilangan sekitar 13 orang sebelum kenaikan itu merugikan.

## 7.9 Menghitung Ekonomi Format Lain

Kerangka yang sama berlaku untuk format lain, hanya sumber angkanya berbeda.

**Video.** Biayanya cenderung tinggi di pra-produksi, syuting, dan edit. Pendapatan iklan platform biasanya dihitung dengan RPM yang berubah menurut topik, negara, musim, dan kebijakan platform, jadi cek yang terbaru di dasbor akunmu sendiri, bukan dari cerita orang. Banyak kreator lebih mengandalkan sponsor dan penjualan produk.

**Podcast.** Metrik utamanya unduhan atau pemutaran per episode pada jendela tertentu, misalnya 30 hari. Tingkat penyelesaian bisa tinggi, tetapi atribusi sulit, sehingga sponsor sering dibayar flat dan diukur dengan kode khusus.

**Acara (event).** Ekonominya seperti proyek: tiket, sponsor, biaya tempat, konsumsi, dan jam panitia. Hitung margin kontribusi per peserta dan titik impas peserta, dan ingat biaya sewa yang harus dibayar walau tiket tidak laku.

**Produk sendiri** (kursus, template, e-book). Biaya besar di awal, biaya tambahan per penjualan kecil. LTV pembaca naik kalau sebagian pembaca membeli, tetapi catat pengembalian dana dan biaya dukungan.

Untuk setiap format, tanyakan tiga hal: berapa biaya membuatnya satu kali, berapa biaya tambahan per orang yang dilayani, dan berapa lama ia terus menghasilkan.

## 7.10 Media yang Menguntungkan Tidak Langsung

Bagi Studio Kanvas, newsletter bisa juga menjadi sumber klien jasa. Nilai itu nyata, tetapi mudah dibesar-besarkan. Hitung dengan jujur:

```
Nilai tak langsung = jumlah proyek yang benar-benar berasal dari media
                     x margin kontribusi per proyek
```

Ilustrasi: dalam 6 bulan ada 2 proyek klien yang menyebut newsletter sebagai asal, masing-masing margin kontribusi Rp 6.000.000. Nilai tak langsung Rp 12.000.000, atau Rp 2.000.000 per bulan. Ditambah laba langsung Rp 500.000, total Rp 2.500.000 per bulan.

Beri tanda keyakinan. "Klien bilang menemukan kami lewat newsletter" lebih kuat daripada "klien itu kebetulan pembaca". Jika klien sebenarnya datang lewat kenalan dan hanya pernah membaca satu edisi, atribusinya lemah. Bab 10 membahas lebih jauh media sebagai mesin bisnis.

## 7.11 Dashboard yang Dibaca

Untuk tim kecil, cukup satu halaman dengan sekitar delapan angka.

| Metrik | Definisi singkat | Frekuensi | Kalau memburuk, tanyakan |
|---|---|---|---|
| Pembaca aktif | membuka minimal 1 dari 4 edisi terakhir | mingguan | apakah topik melenceng? |
| Retensi kohort bulan 1 | persen pendaftar yang masih aktif setelah sebulan | bulanan | apakah sumber pendaftar berubah? |
| Churn berbayar | berhenti dibagi awal bulan | bulanan | alasan apa yang disebut saat berhenti? |
| Kontribusi bulanan | pendapatan dikurangi biaya variabel | bulanan | harga, fill rate, atau volume? |
| Jam per edisi | jam nyata dicatat | mingguan | langkah mana yang membengkak? |
| CAC per sumber | biaya plus jam dibagi pendaftar | bulanan | sumber mana yang jenuh? |
| Pangsa pembayar terbesar | persen pendapatan dari satu pembayar | triwulanan | apa rencana cadangan? |
| Koreksi terbit | jumlah koreksi dan penyebabnya | bulanan | di langkah mana verifikasi bocor? |

Baris terakhir menjembatani bab 8: mutu dan kepercayaan juga perlu diukur.

### North star metric

Banyak tim memilih satu **north star metric**, yaitu angka utama yang paling mewakili nilai bagi pembaca, misalnya jumlah pembaca yang membuka setidaknya dua edisi per bulan. Gunakan sebagai kompas, bukan sebagai satu-satunya angka. Hukum Goodhart mengingatkan: ketika sebuah ukuran dijadikan target, ia cenderung berhenti menjadi ukuran yang baik. Jika tim diberi target tayangan, judul akan makin bombastis, dan kepercayaan turun tanpa terlihat di dashboard. Pasangkan setiap target kuantitas dengan penjaga mutu, misalnya target pembaca aktif disertai batas koreksi dan keluhan.

### Ritme review

Mingguan 20 menit untuk jam dan keterlibatan, bulanan 60 menit untuk uang dan kohort, triwulanan untuk keputusan besar: format apa yang diteruskan, sumber apa yang dihentikan. Setiap review berakhir dengan daftar tindakan, penanggung jawab, dan tanggal cek ulang.

## 7.12 Contoh Pelita Jaya: Konten untuk Penjualan

Pelita Jaya (fiktif) tidak perlu menjadi perusahaan media. Tetapi Dina bisa membuat konten video singkat tentang cara memilih lilin untuk dekorasi acara. Di sini konten adalah alat penjualan, sehingga ukurannya bukan CPM.

Ilustrasi terpisah: 8 video sebulan, masing-masing 2 jam kerja pada Rp 50.000 dan bahan contoh Rp 25.000.

```
Biaya = 8 x (2 x 50.000 + 25.000) = Rp 1.000.000
```

Selama bulan itu ada 12 pertanyaan pemesanan yang menyebut video, 4 di antaranya membeli, dengan margin kontribusi rata-rata Rp 350.000 per pesanan.

```
Kontribusi = 4 x 350.000 = 1.400.000
Selisih    = 1.400.000 - 1.000.000 = 400.000
```

Belum termasuk pembelian ulang. Kalau pembeli dekorasi biasanya memesan lagi, nilainya lebih besar, tetapi itu harus dibuktikan dengan catatan pembeli, bukan diasumsikan. Yang paling penting, catat sumber setiap pesanan dengan satu pertanyaan: "Tahu kami dari mana?"

## 7.13 Proyeksi Dua Belas Bulan: Arus Pelanggan

Angka satu bulan hanya foto. Untuk melihat ke depan, susun tabel arus pelanggan: jumlah di awal, ditambah yang baru, dikurangi yang berhenti.

```
Pelanggan akhir = pelanggan awal + baru - berhenti
Berhenti        = pelanggan awal x churn
```

Ilustrasi untuk Studio Kanvas: awal 80 pelanggan berbayar, 6 pelanggan baru per bulan, churn 5 persen. Angka dibulatkan.

| Bulan | Awal | Baru | Berhenti | Akhir |
|---|---|---|---|---|
| 1 | 80 | 6 | 4 | 82 |
| 2 | 82 | 6 | 4 | 84 |
| 3 | 84 | 6 | 4 | 86 |
| 4 | 86 | 6 | 4 | 88 |
| 5 | 88 | 6 | 4 | 90 |
| 6 | 90 | 6 | 5 | 91 |

Pertumbuhan melambat walau pendaftar baru tetap, karena jumlah yang berhenti ikut naik bersama basis pelanggan. Ada batas atas yang akan didekati:

```
Jumlah stabil = pelanggan baru per bulan / churn = 6 / 0,05 = 120
```

Selama pendaftar baru 6 orang dan churn 5 persen, newsletter ini tidak akan melewati sekitar 120 pelanggan berbayar, berapa pun lamanya kamu menunggu. Rumus sederhana ini sering mengejutkan tim yang berharap "nanti juga tumbuh". Kalau targetnya 200 pelanggan dengan churn 5 persen, pendaftar baru harus 10 per bulan. Kalau pendaftar baru tetap 6, churn harus turun menjadi 3 persen.

Tambahkan kolom uang di samping tabel: pendapatan, biaya, laba, dan kas kumulatif. Pisahkan kolom "asumsi" di satu tempat agar bisa diubah sekali dan seluruh tabel ikut berubah. Teknik ini dibahas di PRE3 Excel untuk Keputusan.

### Tiga skenario

Buat versi dasar, buruk, dan baik dengan mengubah beberapa asumsi sekaligus, karena di dunia nyata hal buruk sering datang bersamaan.

| Asumsi | Buruk | Dasar | Baik |
|---|---|---|---|
| Pendaftar berbayar baru per bulan | 3 | 6 | 9 |
| Churn | 8% | 5% | 4% |
| Slot sponsor terjual | 2 | 4 | 4 |
| Jumlah stabil pelanggan | sekitar 38 | 120 | 225 |

Skenario buruk menunjukkan jumlah stabil jauh di bawah titik impas 70, bahkan sebelum sponsor berkurang. Karena itu tetapkan sejak sekarang **batas berhenti** (stop-loss): misalnya, kalau enam bulan berturut-turut pendaftar berbayar di bawah 4 dan churn di atas 7 persen, format atau harga diubah atau produk dihentikan. Batas yang ditulis sebelum kamu lelah dan terikat jauh lebih mudah dipatuhi. AIM4 membahas gate dan batas rugi lebih dalam.

## 7.14 Mengumpulkan Data Tanpa Menjadi Penambang Data

Tim kecil tidak perlu sistem rumit. Cukup tiga sumber: alat pengirim email atau analitik platform, catatan pembayaran, dan lembar waktu kerja. Gabungkan sebulan sekali dalam satu spreadsheet.

- Tulis definisi setiap kolom di lembar terpisah, termasuk tanggal definisinya berubah.
- Simpan data mentah, jangan hanya grafik.
- Rekonsiliasi pendapatan di dashboard dengan uang yang benar-benar masuk rekening. Invoice sponsor yang belum dibayar adalah piutang, bukan kas (ingat C01).
- Kumpulkan hanya data pembaca yang kamu perlukan. Kewajiban perlindungan data dibahas di bab 8.
- Catat jam langsung saat bekerja. Mengingat jam di akhir bulan hampir selalu meleset.

### Angka kecil, jangan terlalu percaya diri

Dengan 80 pelanggan, satu orang yang berhenti sudah mengubah churn lebih dari 1 poin persen. Churn 3 persen bulan ini dan 7 persen bulan depan bisa sekadar kebetulan. Lihat rata-rata tiga bulan, baca alasan berhenti satu per satu, dan jangan mengubah strategi karena satu titik data. Hal serupa berlaku untuk uji judul: kalau versi A diklik 21 kali dan versi B 25 kali, perbedaannya belum berarti apa-apa. Cara menilai ini dibahas di C05 Statistik dan Analitik Bisnis.

### Bertanya kepada pembaca yang pergi

Angka memberi tahu berapa yang pergi, bukan mengapa. Kirim satu pertanyaan pendek saat orang berhenti berlangganan, misalnya "Apa yang membuatmu berhenti?" dengan pilihan "terlalu sering", "topik kurang cocok", "harga", "tidak sempat baca", dan "lainnya". Jawaban "tidak sempat baca" mengarah ke perbaikan yang berbeda dari "harga". Yang pertama mungkin butuh edisi lebih pendek, yang kedua butuh paket atau nilai yang lebih jelas.

## 7.15 Dari Angka ke Keputusan: Satu Rapat Bulanan

Berikut gambaran rapat bulanan Studio Kanvas (fiktif) yang memakai dashboard. Semua angka ilustrasi terpisah. Raka membuka dengan satu aturan: angka dibacakan dulu, penjelasan sesudahnya, keputusan di akhir.

Data bulan ini: pelanggan berbayar 84, tetapi retensi kohort bulan 1 turun dari 72 menjadi 58 persen. Jam per edisi naik dari 10 menjadi 13. Sponsor terjual 3 dari 4 slot.

Reaksi pertama Sinta adalah menambah promosi karena pelanggan berbayar masih naik. Bayu mengingatkan bahwa retensi pendaftar baru turun. Mereka memeriksa sumbernya: sebagian besar pendaftar bulan lalu datang dari satu promosi hadiah template gratis. Orang datang untuk template, bukan untuk newsletter.

Lalu jam edisi. Catatan menunjukkan tambahan 3 jam datang dari riset ulang karena dua klaim dari sumber sekunder ternyata keliru. Ini berkaitan dengan bab 8: verifikasi yang terlambat lebih mahal daripada verifikasi di awal.

Kemudian hitung dampak uang bulan ini:

```
Tambahan jam   = 4 edisi x 3 jam x 100.000 = 1.200.000
Slot kosong    = 1 x 600.000              =   600.000
Total dampak                              = 1.800.000
```

Laba dasar di 7.5 hanya Rp 500.000. Tambahan jam dan slot kosong cukup untuk membalikkannya menjadi rugi, walau empat pelanggan berbayar baru menambah kontribusi sekitar Rp 190.000.

Keputusan rapat:

| Tindakan | Penanggung jawab | Cek ulang |
|---|---|---|
| Hentikan promosi hadiah template, uji ajakan yang menyebut isi newsletter | Sinta | 4 minggu |
| Catat sumber setiap klaim sejak tahap riset | Sinta | 2 minggu |
| Tawarkan slot kosong ke tiga calon sponsor dengan data audiens yang jujur | Raka | 2 minggu |
| Ukur retensi per sumber pendaftar di dashboard | Bayu | 4 minggu |

Perhatikan bahwa rapat tidak berakhir dengan "kita harus lebih semangat". Setiap angka yang memburuk ditelusuri ke penyebab, penyebab menjadi tindakan, dan tindakan punya pemilik serta tanggal. Sebagai pemimpin yang biasa mendelegasikan, ini bagian yang paling bisa kamu bentuk: pertanyaan yang kamu ajukan menentukan angka apa yang akan diperhatikan tim.

### Pertanyaan yang layak diajukan setiap bulan

1. Angka mana yang berubah paling besar, dan apakah definisinya sama dengan bulan lalu?
2. Apakah perubahan itu lebih besar daripada naik turun biasa?
3. Apa penjelasan paling sederhana, dan data apa yang bisa membantahnya?
4. Apa satu tindakan, siapa pemiliknya, dan kapan dilihat lagi?
5. Apa yang akan kami hentikan supaya ada jam untuk tindakan itu?

## 7.16 Memilih di Antara Dua Konten: Contoh Alokasi Jam

Jam adalah kendala, jadi keputusan sehari-hari sering berbentuk "dari dua pekerjaan ini, mana yang didahulukan". Ilustrasi terpisah: Sinta punya 10 jam bebas minggu ini.

| Pilihan | Jam | Perkiraan hasil | Keyakinan |
|---|---|---|---|
| A: artikel panduan evergreen | 10 | 30 pendaftar gratis selama 12 bulan | sedang |
| B: tiga unggahan sosial tren | 10 | 25 pendaftar gratis dalam 2 minggu | rendah |

Dengan LTV pembaca Rp 68.000, nilai harapan A adalah 30 x 68.000 = Rp 2.040.000 dan B adalah 25 x 68.000 = Rp 1.700.000. Keduanya melebihi biaya jam Rp 1.000.000. Tetapi hitungan ini mengandaikan pendaftar dari kedua sumber sama mutunya. Kalau pendaftar dari tren berchurn lebih tinggi, misalnya 8 persen dan konversi 2 persen, LTV-nya hanya:

```
Sponsor    = 1.200 / 0,08 = 15.000
Langganan  = 2% x 950.000 = 19.000
LTV        = 34.000
Nilai B    = 25 x 34.000  = 850.000
```

B kini di bawah biaya jamnya. Keputusan berubah bukan karena jumlah pendaftar, melainkan karena mutu mereka. Di sisi lain, B memberi hasil cepat yang bisa diuji dalam dua minggu, sedangkan hasil A baru terbukti setelah berbulan-bulan. Cara yang masuk akal: kerjakan A sebagai pekerjaan utama, sisakan sebagian kecil jam untuk percobaan B, ukur retensi per sumber, lalu sesuaikan.

## Studi Kasus: Dapur Usaha dan Ilusi Lalu Lintas

Dapur Usaha adalah media daring fiktif tentang bisnis kuliner rumahan. Pendirinya, Bu Lestari, bangga karena tayangan halaman mencapai 400.000 per bulan setelah beberapa artikel tentang resep tren. Pendapatan hanya dari iklan programatik dengan RPM Rp 25.000 (ilustrasi).

```
Pendapatan  = 400 x 25.000               = 10.000.000
Biaya       = 60 artikel x 250.000       = 15.000.000
              + biaya tetap                5.000.000
              = 20.000.000
Rugi        = 10.000.000 per bulan
```

Tim sempat menyimpulkan bahwa solusinya menambah artikel. Hitungan per artikel menunjukkan sebaliknya. Setiap artikel rata-rata menghasilkan sekitar 6.700 tayangan, atau sekitar Rp 167.000, sementara biayanya Rp 250.000. Menambah artikel dengan mutu yang sama memperbesar rugi.

Ada data lain yang belum diperhatikan. Sebuah newsletter kecil berisi 1.500 pemilik warung yang membaca rutin, dengan balasan yang ramai. Pemasok kemasan bersedia menjadi sponsor Rp 2.500.000 per bulan, dan 100 pembaca bersedia membayar Rp 40.000 untuk lembar hitung harga menu dan konsultasi kelompok bulanan.

```
Pendapatan newsletter = 2.500.000 + 100 x 40.000 = 6.500.000
```

Pertanyaan untuk kamu pikirkan sebelum membaca kunci:

1. Metrik apa yang membuat tim salah arah, dan metrik apa yang seharusnya dipakai?
2. Berapa rugi kalau jumlah artikel dipangkas menjadi 20 (biaya artikel 5.000.000), lalu lintas turun menjadi 220.000 tayangan, biaya tetap tetap sama, dan newsletter dijalankan dengan tambahan biaya 3.000.000?
3. Apa risiko dari rencana itu, dan apa yang perlu diuji dulu?

## Kesalahan Umum

- Menganggap jam pendiri gratis, sehingga produk yang rugi terlihat untung.
- Mencampur CPM dengan RPM, atau memakai penyebut berbeda saat membandingkan.
- Menghitung LTV dari harga, bukan dari margin kontribusi.
- Memakai rata-rata seluruh pembaca, sehingga kohort yang memburuk tertutup pendaftar baru.
- Mengekstrapolasi churn dari satu atau dua bulan data menjadi umur pelanggan bertahun-tahun.
- Mengabaikan jam promosi dalam CAC.
- Menetapkan target tayangan tanpa penjaga mutu.
- Mengklaim nilai tak langsung tanpa bukti atribusi.
- Menyalin patokan industri dari artikel lama tanpa mengecek yang terbaru.

## Rangkuman

- Metrik berguna bila bisa ditindaklanjuti, terhubung ke tujuan, dan dihitung konsisten.
- Ukur jangkauan, keterlibatan, dan kebiasaan kembali; gunakan kohort.
- CPM adalah harga sisi pembeli, RPM hasil di sisi penerbit; fill rate jarang 100 persen.
- Biaya per konten memasukkan biaya langsung, jam kerja, dan biaya bersama.
- LTV dihitung dari kontribusi dibagi churn, dengan horizon dan diskonto yang jujur.
- CAC memasukkan jam; masa balik modal penting bagi usaha berkas tipis.
- Titik impas dan uji kepekaan memperlihatkan asumsi mana yang paling menentukan.
- Dashboard kecil harus memicu tindakan, dengan penjaga mutu di samping target.

## Glosarium

- **ARPU**: pendapatan rata-rata per pengguna pada suatu periode.
- **CAC**: biaya mendapatkan satu pelanggan atau pembaca baru.
- **Churn**: persentase yang berhenti dalam satu periode.
- **Completion rate**: persentase orang yang menyelesaikan konten.
- **CPA, CPC, CPM**: bayar per aksi, per klik, per seribu tayangan.
- **CTR**: rasio klik terhadap tayangan atau penerima.
- **Evergreen**: konten yang tetap dicari lama setelah terbit.
- **Fill rate**: persentase slot iklan yang terjual.
- **Kohort**: kelompok yang mulai pada periode sama.
- **LTV**: nilai kontribusi yang diharapkan dari satu pelanggan sepanjang hubungannya.
- **RPM**: pendapatan penerbit per seribu tayangan halaman atau sesi.
- **Vanity metric**: angka yang enak dilihat tetapi tidak mengubah keputusan.

## Soal Latihan

### Bagian A: Konsep

**A1.** Jelaskan perbedaan CPM dan RPM, dan mengapa mencampurnya membuat proyeksi terlalu optimistis.

**A2.** Mengapa tabel kohort bisa menunjukkan masalah yang tidak terlihat di total pembaca aktif?

**A3.** Mengapa LTV dihitung dari margin kontribusi, bukan dari harga?

**A4.** Sebuah tim punya rasio LTV/CAC 6 tetapi masa balik modal 20 bulan. Apa masalahnya bagi usaha berkas tipis?

**A5.** Pilih satu metrik yang pernah kamu lihat dibanggakan orang. Uji dengan kalimat "kalau angka ini turun 30 persen, kami akan ...".

**A6.** Jelaskan hukum Goodhart dengan contoh dari media.

### Bagian B: Hitungan

**B1.** Sponsor membayar Rp 1.500.000 untuk satu edisi newsletter dengan 6.000 penerima dan open rate 50 persen. Alat lain memperkirakan hanya 2.400 orang yang benar-benar membaca. Hitung CPM berdasar penerima, berdasar pembukaan, dan berdasar pembacaan.

**B2.** Harga langganan Rp 75.000 per bulan, biaya pembayaran 6 persen, biaya layanan per pelanggan Rp 4.500. Hitung kontribusi per bulan, LTV pada churn 6 persen, dan LTV pada churn 9 persen.

**B3.** Sponsor bernilai Rp 900 per pembaca per bulan, churn pembaca 5 persen, peluang menjadi pelanggan berbayar 3 persen, dan LTV pelanggan berbayar dari B2 (churn 6 persen). Hitung LTV pembaca baru. Jika iklan dan jam promosi Rp 3.600.000 menghasilkan 150 pembaca baru, hitung CAC dan rasio LTV/CAC.

**B4.** Biaya tetap bulanan Rp 7.500.000, sponsor Rp 3.000.000, harga langganan Rp 60.000, biaya pembayaran 6 persen, biaya layanan Rp 2.000 per pelanggan. Berapa pelanggan berbayar untuk impas?

**B5.** Konten A berbiaya Rp 800.000 dan dibaca 2.000 kali. Konten B berbiaya Rp 2.400.000, dibaca 8.000 kali dalam tahun pertama. Hitung biaya per seribu pembacaan keduanya. Jika B perlu pembaruan Rp 800.000 di tahun kedua dan dibaca 6.000 kali lagi, berapa biaya per seribu B selama dua tahun?

### Bagian C: Kasus

**C1.** Jawab tiga pertanyaan pada studi kasus Dapur Usaha.

**C2.** Seorang pengiklan menawarkan Studio Kanvas (fiktif) dua pilihan: sponsor flat Rp 2.000.000 untuk satu edisi, atau CPA Rp 150.000 per pendaftaran. Riwayat serupa menunjukkan 5 sampai 25 pendaftaran per edisi. Mana yang kamu pilih, dan data apa yang kamu minta sebelum setuju?

## Tugas Lapangan: Ekonomi Satu Produk Media

Pilih satu kanal nyata atau yang kamu rencanakan: newsletter, video, atau konten penjualan Pelita Jaya. Alokasikan dua minggu.

1. Catat jam kerja nyata untuk tiga konten berturut-turut, per langkah.
2. Daftar semua biaya langsung dan bersama. Tetapkan tarif jam dan jelaskan alasannya.
3. Hitung biaya per konten dan per seribu konsumsi.
4. Tulis asumsi pendapatan, churn, konversi, dan CAC, dengan tingkat keyakinan tinggi, sedang, atau rendah untuk tiap asumsi.
5. Hitung titik impas dan uji tiga skenario.
6. Buat dashboard satu halaman dan tentukan jadwal review.

Kirim tabel asumsi, hitungan, dan satu paragraf keputusan (teruskan, ubah, atau hentikan) kepada Claude sebagai dosen. Jangan memasukkan data pribadi pembaca atau pelanggan.

## Bacaan Lanjutan

- Eric Ries, *The Lean Startup*. Membedakan metrik pajangan dari metrik yang bisa ditindaklanjuti.
- Alistair Croll dan Benjamin Yoskovitz, *Lean Analytics*. Cara memilih metrik menurut tahap usaha.
- Robert Kaplan dan David Norton, *The Balanced Scorecard*. Kerangka menyeimbangkan ukuran uang dan non-uang.
- Dokumentasi resmi platform dan alat yang kamu pakai untuk definisi metrik. Cek yang terbaru.

Bab berikutnya membahas hal yang tidak bisa dihitung seluruhnya di spreadsheet tetapi menentukan nilai semua angka tadi: kredibilitas dan hukum media.
