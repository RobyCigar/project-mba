# Ujian Akhir TEC1

> TEC1 Product Management. Waktu 3 jam. Total nilai 100. Boleh memakai kalkulator atau spreadsheet; jangan membuka materi dan kunci. Semua usaha, produk, dan orang dalam ujian ini fiktif, dan semua angka adalah angka ilustrasi.

Petunjuk: tulis cara hitung dan asumsimu. Pada soal kasus, pisahkan fakta, dugaan, dan hal yang perlu dicek.

## Bagian A: Konsep (20 nilai)

Masing-masing 4 nilai.

1. Sebuah tim merilis lima fitur dalam sebulan dan menyebutnya keberhasilan. Bedakan output, outcome, dan dampak dengan satu contoh untuk masing-masing, lalu jelaskan apa yang belum diketahui tim itu.
2. Seorang pelanggan berkata, "Tambahkan tombol ekspor ke Excel." Mengapa ini belum menjadi pernyataan masalah? Sebutkan dua pertanyaan yang akan kamu ajukan dan unsur yang harus ada dalam pernyataan masalahnya.
3. Visi, strategi, dan roadmap sering dicampur. Jelaskan fungsi masing-masing dan mengapa strategi yang baik harus memuat hal yang tidak dikerjakan.
4. Kamu memimpin keputusan produk tanpa menjadi atasan siapa pun. Jelaskan cara memperoleh pengaruh dan sebutkan dua hal yang tidak boleh sepenuhnya didelegasikan.
5. Mengapa jumlah pendaftar yang terus naik bisa menyesatkan? Jelaskan peran definisi aktif, retensi, dan metrik pengaman.

## Bagian B: Hitungan dan Penerapan (40 nilai)

**B1 (8), RICE dan biaya penundaan.** Reach adalah usaha per kuartal, effort dalam orang-minggu.

| Kandidat | Reach | Impact | Confidence | Effort |
|---|---|---|---|---|
| P: catat uang muka | 80 | 2 | 80% | 4 |
| Q: ganti susunan menu | 140 | 0,5 | 100% | 2 |
| R: impor data lama | 50 | 3 | 50% | 5 |

(a) Hitung skor RICE dan urutkan. (b) Bila confidence P terbukti 100%, apa yang berubah, dan apa pelajarannya? (c) Tiga pekerjaan lain dikerjakan satu per satu: X (biaya penundaan Rp 5 juta per minggu, lama 5 minggu), Y (Rp 2 juta, 1 minggu), Z (Rp 9 juta, 3 minggu). Tentukan urutan CD3 dan bandingkan total biaya penundaannya dengan urutan X, Y, Z.

**B2 (8), Kano.** Dari 40 responden per fitur:

| Fitur | M | O | A | I | R | Q |
|---|---|---|---|---|---|---|
| Cetak nota | 6 | 12 | 8 | 10 | 2 | 2 |
| Catat pesanan dengan suara | 1 | 2 | 15 | 20 | 1 | 1 |

(a) Hitung koefisien puas dan kecewa tiap fitur. (b) Tentukan kategori terbanyak, tafsirkan, dan pilih mana yang didahulukan. (c) Sebutkan dua keterbatasan hasil ini.

**B3 (8), kapasitas.** Siklus 8 minggu. Jam per minggu untuk produk: Raka 15, Sinta 25, Bayu 10. Dukungan dan bug memakan 25%, koordinasi 10% (keduanya dari jam kotor), lalu cadangan 20% dari sisanya. Rencana: taruhan A 90 jam, B 60 jam, C 20 jam, instrumen ukur 16 jam. Di dalamnya ada 60 jam pekerjaan data yang hanya bisa dikerjakan Raka. (a) Hitung jam kotor dan jam yang bisa direncanakan, lalu periksa apakah rencana muat. (b) Periksa kapasitas Raka. (c) Bila dukungan naik menjadi 35%, apa yang terjadi dan apa keputusanmu?

**B4 (8), peluncuran dan titik impas.** Tiap usaha baru butuh pendampingan awal 2 jam, lalu dukungan 0,5 jam per minggu selama empat minggu pertama. Tim menyediakan 20 jam per minggu. Daftar tunggu 60 usaha. Harga Rp 90.000 per bulan, biaya variabel Rp 20.000 per usaha, biaya tetap produk Rp 4.900.000 per bulan. (a) Dalam keadaan stabil, berapa usaha baru per minggu yang sanggup diterima, dan berapa minggu untuk menghabiskan daftar tunggu? (b) Hitung titik impas dan jumlah pelanggan agar laba Rp 2.100.000 per bulan. (c) Bila churn 7% per bulan, berapa pelanggan baru berbayar per bulan hanya untuk bertahan di titik impas? Apa artinya bagi rencana?

**B5 (8), metrik.** Kohort 50 pendaftar: 30 mencapai aktivasi dalam 7 hari. Waktu aktivasi tujuh di antaranya (hari): 1, 2, 2, 3, 4, 6, 10. Aktif pada minggu 1 sebanyak 35, minggu 4 sebanyak 20 (semuanya dari yang teraktivasi), minggu 8 sebanyak 16. (a) Hitung tingkat aktivasi, serta median dan rata-rata waktu tujuh usaha itu. (b) Hitung retensi minggu 1, 4, 8, dan retensi minggu 4 di antara yang teraktivasi. Mengapa angka terakhir belum membuktikan aktivasi menyebabkan retensi? (c) Di seluruh produk, DAU rata-rata 12, WAU 36, MAU 48; dari 50 pelanggan berbayar awal bulan, 3 berhenti. Hitung DAU/MAU, WAU/MAU, dan churn. Untuk usaha yang pesanannya datang dua atau tiga kali seminggu, rasio mana yang lebih berguna?

## Bagian C: Kasus (40 nilai)

### Kasus: Pengingat Pelunasan di Kanvas Pesanan

Studio Kanvas (Raka, Sinta, Bayu) menjalankan Kanvas Pesanan, aplikasi pencatatan pesanan yang dipakai 45 usaha kecil. Sebagian besar pendapatan studio masih dari proyek klien.

- Bu Ratna, pemilik usaha katering dan pelanggan paling vokal, meminta "fitur tagih otomatis yang mengirim pesan ke pembeli setiap hari sampai lunas". Ia bilang akan pindah aplikasi bila tidak tersedia dalam dua minggu.
- Bayu sudah menjanjikan "bulan depan pasti ada" kepada Bu Ratna tanpa berbicara dengan yang lain.
- Dari 8 percakapan dengan pengguna, 5 bercerita pernah lupa menagih sisa pembayaran dalam sebulan terakhir. Tiga di antaranya mencatat uang muka di buku terpisah. Dua dari 8 menagih lewat pesan pribadi dan tidak mau aplikasi mengirim atas nama mereka.
- Raka ingin membuat asisten AI yang menulis pesan tagihan. Sinta mengusulkan lebih dulu mencatat uang muka dan menampilkan daftar pesanan belum lunas. Kapasitas yang bisa direncanakan untuk enam minggu ke depan 120 jam. Perkiraan: catat uang muka 40 jam, daftar belum lunas 30 jam, pengingat ke pemilik usaha 30 jam, pesan otomatis ke pembeli 80 jam, penulis pesan AI 70 jam.
- Data pembeli (nama, nomor telepon, nilai utang) akan tersimpan di aplikasi.

**C1 (10), discovery.** Tulis pernyataan masalah dan outcome yang bisa diperiksa (dengan pagar). Nilai kekuatan bukti yang ada, sebutkan dugaan paling berbahaya, dan rancang satu percobaan murah dan jujur dengan ambang keputusan.

**C2 (10), strategi, prioritas, dan roadmap.** Pilih lingkup enam minggu dalam batas 120 jam dan alasannya. Susun roadmap Sekarang, Berikutnya, Nanti beserta daftar tidak. Tulis apa yang kamu katakan kepada Bu Ratna dan kepada Bayu.

**C3 (10), requirement.** Tulis satu user story untuk pencatatan uang muka, minimal empat acceptance criteria termasuk jalur gagal, satu aturan bisnis dengan contoh angka, dan dua kebutuhan non-fungsional atau privasi. Siapa yang memutuskan aturan bisnisnya?

**C4 (10), peluncuran dan metrik.** Rencanakan rilis bertahap (kelompok pertama, pesan peluncuran, kriteria lanjut, tahan, mundur). Susun peta metrik: aktivasi, retensi, satu north star atau masukannya, pengaman, dan peristiwa yang dicatat. Lalu tafsirkan: setelah enam minggu, 12 dari 15 usaha yang diundang langsung memakai fitur, tetapi hanya 4 dari 30 yang diberi pengumuman di aplikasi. Apa yang boleh dan tidak boleh disimpulkan, dan apa keputusanmu berikutnya?

## Setelah Selesai

Kirim jawabanmu kepada Claude sebagai dosen. Jangan membuka kunci sebelum mengirim.
