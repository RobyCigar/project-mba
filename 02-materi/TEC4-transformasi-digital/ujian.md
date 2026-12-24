# Ujian Akhir TEC4

> TEC4 Transformasi Digital dan Data. Waktu 3 jam. Total nilai 100. Boleh memakai kalkulator atau spreadsheet; jangan membuka materi dan kunci. Semua usaha dalam ujian ini fiktif. Semua angka, termasuk harga perangkat lunak, biaya, dan tingkat diskonto, adalah angka ilustrasi; dalam praktik, cek penawaran dan aturan yang terbaru.

Petunjuk: tulis cara hitung dan asumsimu. Sebutkan hal yang perlu dicek lebih lanjut.

## Bagian A: Konsep (20 nilai)

Masing-masing 4 nilai.

1. Sebuah usaha memindahkan formulir kertas yang berbelit ke aplikasi, persis seperti aslinya. Apa masalahnya? Sebutkan urutan perbaikan yang semestinya dilakukan sebelum mendigitalkan.
2. Skor kesiapan rata-rata sebuah usaha tergolong baik. Mengapa keputusan "lanjut" masih bisa salah? Jelaskan peran bukti dan syarat gugur.
3. Laporan penjualan kasir dan laporan bagian keuangan menunjukkan angka berbeda untuk bulan yang sama. Mengapa itu belum tentu salah hitung, dan bagaimana menuju sumber kebenaran tunggal?
4. Folder usaha sudah disinkronkan otomatis ke awan. Mengapa itu belum bisa disebut cadangan yang memadai? Sebutkan dua hal yang harus ada.
5. Semua karyawan sudah masuk (login) ke sistem baru setiap hari. Mengapa ini belum membuktikan adopsi? Sebutkan dua ukuran yang lebih baik.

## Bagian B: Hitungan dan Penerapan (40 nilai)

**B1 (8), proses dan kesiapan.** (a) Satu pesanan di bengkel sablon menghabiskan waktu kerja: catat 4 menit, cek stok 6, tulis nota 5, rekap 8. Dari pesanan masuk sampai barang siap berlalu 2 hari kerja @ 8 jam. Hitung waktu kerja, perbandingannya dengan lead time, dan tafsirkan. Bila 15% dari 90 pesanan sebulan harus dikerjakan ulang 25 menit, berapa jam hilang? (b) Penilaian kesiapan:

| Dimensi | Bobot | Target | Skor |
|---|---|---|---|
| Proses | 0,30 | 4 | 2 |
| Data | 0,25 | 4 | 2 |
| Orang | 0,25 | 3 | 3 |
| Infrastruktur | 0,20 | 3 | 2 |

Syarat gugur: skor data minimal 3. Hitung celah tertimbang dan putuskan. (c) Penyiapan butuh 40 jam dalam 4 minggu. Tiga orang masing-masing punya 4 jam per minggu, dan kamu menyisakan bantalan 25%. Cukupkah? Apa tindakanmu?

**B2 (8), sistem dan angka.** (a) Tiga peluang pelanggan: Rp 20 juta (peluang 80%), Rp 35 juta (40%), Rp 50 juta (20%). Hitung nilai pipeline tertimbang dan jelaskan mengapa ia bukan kas yang boleh dibelanjakan. (b) Stok awal 120 unit, produksi 500, kirim 470, rusak tercatat 10. Hitung fisik menunjukkan 128. Susun jembatan stok, hitung selisih, dan sebutkan tiga kemungkinan sebab. (c) Ketepatan kirim: toko daring 80 pesanan, 90% tepat; grosir 20 pesanan, 50% tepat. Hitung angka gabungan yang benar, bandingkan dengan rata-rata sederhana, dan tulis definisi "tepat waktu" yang harus dikunci dalam kamus metrik.

**B3 (8), otomasi.** Membuat tagihan: 200 per bulan, 9 menit per tagihan secara manual. Dengan otomasi: 2 menit per tagihan, 10% menjadi pengecualian yang butuh tambahan 10 menit, dan perawatan 3 jam per bulan. Nilai satu jam Rp 30.000, langganan Rp 150.000 per bulan, pemasangan Rp 2,88 juta. (a) Hitung jam per bulan sebelum dan sesudah. (b) Hitung manfaat bersih per bulan dan payback. (c) Berapa jumlah tagihan per bulan agar manfaat operasi menutup biaya operasi (tanpa pemasangan)? (d) Kapan jam yang dihemat benar-benar menjadi uang?

**B4 (8), tata kelola.** (a) Daftar pelanggan berisi 400 baris, 340 memiliki nomor telepon, dan 30 baris adalah duplikat. Hitung kelengkapan telepon dan jumlah pelanggan unik. Bila ambang kelengkapan 95% diukur pada 400 baris yang sekarang, berapa baris lagi harus dilengkapi? Apa yang dilakukan lebih dulu, dan mengapa? (b) Data 6 GB dicadangkan penuh tiap minggu dan bertambah (inkremental) 0,2 GB pada 6 hari lainnya; disimpan 4 minggu. Hitung ruang yang dibutuhkan. (c) Cadangan harian berjalan pukul 21.00. Laptop rusak pukul 16.00 keesokan harinya, dan pemulihan memakan 11 jam. Target RPO 4 jam dan RTO 8 jam. Mana yang gagal dan apa perbaikannya?

**B5 (8), adopsi dan ROI.** (a) Dalam seminggu terjadi 120 transaksi; 84 tercatat di sistem, 63 di antaranya pada hari yang sama. Hitung cakupan dan ketepatan waktu, lalu sebutkan dua hal yang kamu periksa. (b) Investasi Rp 24 juta di awal. Manfaat kas bila dipakai penuh Rp 18 juta per tahun, adopsi tahun 1, 2, 3 sebesar 50%, 80%, 80%; biaya operasi Rp 4 juta per tahun. Hitung arus kas, ROI tiga tahun (total bersih dibagi investasi), payback, dan NPV pada 14%. (c) Berapa adopsi yang sama di ketiga tahun agar NPV nol? Apa keputusanmu?

## Bagian C: Kasus (40 nilai)

### Kasus: Sambal Rempah Lestari

Rempah Lestari (fiktif) milik Bu Ratih membuat sambal kemasan dengan 4 karyawan. Resep dan takaran hanya dipegang Bu Ratih. Arif, anaknya, ingin "serba digital". Fakta:

- Pesanan 260 per bulan masuk lewat WhatsApp, telepon, dan toko daring. Dicatat di buku, lalu disalin ke spreadsheet Arif, lalu ditulis lagi di nota produksi. Menyalin memakan 6 menit per pesanan.
- 12% pesanan salah varian atau jumlah. Tiap kesalahan menelan sekitar Rp 40.000 (kirim ulang dan barang rusak).
- Stok di buku tidak cocok dengan rak. Harga grosir berbeda antara daftar Arif dan daftar di HP admin.
- Spreadsheet ada di satu laptop tanpa cadangan. Mantan admin yang keluar bulan lalu masih punya akses ke WhatsApp usaha dan spreadsheet. Satu kata sandi dipakai bersama.
- Dua karyawan senior keberatan: "Nanti saya disalahkan kalau salah ketik." Bu Ratih khawatir resep bocor.
- Penjual menawarkan paket lengkap Rp 45 juta di muka dan Rp 1,2 juta per bulan, dengan janji "semua kesalahan hilang". Arif juga ingin dashboard lebih dulu.
- Alternatif bertahap tahap 1 (formulir pesanan tunggal, daftar harga tunggal, cadangan, akses): Rp 4 juta di muka dan Rp 200.000 per bulan; diperkirakan menurunkan kesalahan dari 12% menjadi 5%.

**C1 (10), masalah dan proses.** Tulis pernyataan masalah dengan baseline (hitung kesalahan, biaya per bulan, dan jam menyalin). Gambarkan alur sekarang dan alur usulan, termasuk tiga pengecualian. Tentukan titik awal yang dipilih dan hal yang sengaja belum dikerjakan.

**C2 (10), sistem, data, dan dashboard.** Tentukan kebutuhan inti (POS, CRM, atau ERP) dan sebutkan sistem acuan untuk pesanan, harga, stok, dan resep. Rancang dua metrik dengan definisi, serta tanggapi keinginan dashboard lebih dulu dan cara menyiapkan data awal.

**C3 (10), akses, cadangan, dan adopsi.** Tulis tindakan hari ini dan minggu ini untuk akses dan cadangan. Atur penjagaan resep. Rancang cara menanggapi dua karyawan senior, pelatihan per tugas, dan ukuran adopsi.

**C4 (10), roadmap, ROI, dan 90 hari.** (a) Bandingkan manfaat bersih per bulan dan payback paket lengkap (anggap janji penjual benar) dengan tahap 1. (b) Susun roadmap tiga tahap dengan gerbang dan pemilik untuk 90 hari, termasuk kondisi berhenti. (c) Tulis pesan singkat kepada Bu Ratih yang jujur tentang apa yang belum pasti.

## Setelah Selesai

Kirim jawabanmu kepada Claude sebagai dosen. Jangan membuka kunci sebelum mengirim.
