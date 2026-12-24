# Ujian Akhir TEC3

> TEC3 Kepemimpinan Engineering dan Delivery. Waktu 3 jam. Total nilai 100. Boleh memakai kalkulator atau spreadsheet; jangan membuka materi dan kunci. Semua usaha dalam ujian ini fiktif. Semua angka, termasuk harga dan biaya, adalah angka ilustrasi; dalam praktik, cek penawaran dan aturan terbaru.

Petunjuk: tulis cara hitung dan asumsimu. Sebutkan hal yang perlu dicek lebih lanjut. Untuk persentil, pakai posisi pembulatan ke atas dari 0,85 x n pada data yang sudah diurutkan.

## Bagian A: Konsep (20 nilai)

Masing-masing 4 nilai.

1. Sebuah tim menjalankan sprint, rapat harian, dan papan tugas, tetapi pengguna baru melihat hasil tiga bulan sekali. Mengapa ini belum agile secara wajar, dan apa satu perubahan yang kamu usulkan?
2. Bedakan perkiraan, target, dan komitmen. Bila perkiraan tidak cocok dengan target, apa yang boleh diubah dan apa yang tidak?
3. Apa yang membuat sebuah keputusan arsitektur disebut pintu satu arah? Beri satu contoh, dan jelaskan cara memperlakukannya berbeda dari pintu dua arah.
4. Mengapa cadangan data yang berjalan setiap malam belum tentu bisa diandalkan? Jelaskan dengan istilah RPO dan RTO.
5. Mengapa metrik delivery tidak sebaiknya dijadikan target perorangan atau dasar bonus? Beri satu contoh cara metrik itu dimainkan.

## Bagian B: Hitungan dan Penerapan (40 nilai)

**B1 (8), aliran.** Tim menyelesaikan rata-rata 5 item per minggu dan sedang memegang 17 item. (a) Hitung rata-rata waktu siklus. (b) Bila WIP dibatasi 8 dan throughput tetap, berapa waktu siklusnya? (c) Satu permintaan selesai dalam 18 hari kerja dengan waktu sentuh 2,7 hari. Hitung efisiensi alur, lalu lead time baru bila waktu tunggu dipotong sepertiga. (d) Lead time 12 permintaan terakhir (hari): 4, 2, 11, 3, 29, 5, 3, 8, 4, 14, 6, 7. Hitung rata-rata, median, dan persentil 85, lalu tulis satu kalimat jujur untuk menjawab pelanggan yang bertanya "berapa lama?".

**B2 (8), estimasi.** Fitur laporan stok dipecah menjadi tiga bagian (hari-orang):

| Bagian | Optimis | Paling mungkin | Pesimis |
|---|---|---|---|
| Impor data | 3 | 5 | 13 |
| Perhitungan | 2 | 4 | 6 |
| Tampilan dan ekspor | 6 | 8 | 22 |

(a) Hitung perkiraan tiap bagian dan totalnya. (b) Dengan anggapan ketiga bagian independen, hitung simpangan total, dan jelaskan mengapa anggapan itu bisa terlalu optimistis. (c) Kapasitas jujur untuk fitur ini 6 hari-orang per minggu, dan pelanggan ingin selesai dalam 3 minggu. Apa yang kamu sampaikan?

**B3 (8), bangun atau beli.** Untuk fitur notifikasi, pilihan bangun sendiri: 80 jam, lalu perawatan 4 jam per bulan dan server Rp 0,25 juta per bulan. Pilihan layanan: integrasi 20 jam, langganan Rp 1,1 juta per bulan, pengelolaan 1 jam per bulan. Nilai jam tim Rp 0,15 juta. (a) Hitung biaya total 24 bulan keduanya. (b) Berapa langganan bulanan yang membuat keduanya impas? (c) Apa yang terjadi bila perawatan ternyata 6 jam per bulan? (d) Aplikasi (99,5%), basis data (99,9%), dan layanan pembayaran (99,0%) semuanya harus hidup agar pesanan bisa dibayar. Hitung ketersediaan gabungan dan perkiraan menit mati dalam 30 hari.

**B4 (8), technical debt.** Waktu dalam jam.

| Utang | Pokok | Bunga per bulan | Catatan |
|---|---|---|---|
| A, hitung ongkos kirim disalin di tiga tempat | 24 | 6 | sering diubah |
| B, modul laporan kusut | 45 | 5 | diubah tiap bulan |
| C, pustaka unggah berkas usang | 10 | 1 | ada celah keamanan yang sudah diumumkan |
| D, fitur cetak lama | 16 | 0,5 | dipakai sedikit sekali |

Tim punya 300 jam kerja sebulan dan menyediakan 15% untuk utang. (a) Hitung waktu balik modal tiap utang dan penghematan bersih A dan B dalam 12 bulan sejak lunas. (b) Susun apa yang dikerjakan bulan ini dan beri keputusan untuk tiap utang (bayar sekarang, bayar saat menyentuh, biarkan, atau hapus).

**B5 (8), rilis dan keandalan.** Dalam 30 hari ada 16 rilis, 3 di antaranya menyebabkan gangguan selama 25, 40, dan 130 menit. SLO ketersediaan 99,5%. (a) Hitung tingkat kegagalan rilis serta median dan rata-rata waktu pemulihan. (b) Hitung anggaran galat, yang terpakai, dan sisanya. Apa saranmu untuk rilis besar esok hari? (c) Rilis manual makan 40 menit kerja. Otomatisasi butuh 20 jam sekali dan menurunkannya menjadi 6 menit. Berapa jam dihemat per bulan dan pada bulan ke berapa balik modal?

## Bagian C: Kasus (40 nilai)

### Kasus: Kanvas Pesanan dan Grosir Anyelir

Studio Kanvas (Raka sebagai product manager, Sinta, dan Bayu) mengoperasikan Kanvas Pesanan. Grosir Anyelir (fiktif), calon pelanggan terbesar, meminta integrasi pesanan lewat aplikasi pesan, selesai dalam 5 minggu. Raka sudah hampir menjawab "bisa".

Fakta:

- Perkiraan tim: bagian inti (terima pesanan, cocokkan produk, konfirmasi) 34 hari-orang; tambahan (stok otomatis, laporan, kirim promosi) 21 hari-orang. Setelah dukungan dan rapat, tiap orang punya sekitar 3 hari efektif per minggu.
- Jumat malam lalu Bayu merilis perubahan sendirian. Total pesanan salah hitung selama 3 jam, diketahui dari keluhan pengguna, dan diperbaiki dengan mengedit langsung di server. Cadangan ada tiap malam tetapi belum pernah dicoba dipulihkan.
- Satu sandi admin dipakai bertiga. Pekerja lepas yang berhenti dua bulan lalu masih punya akses. Kunci layanan tersimpan di dalam kode.
- Kemarin Sinta menerima pesan yang mengaku dari pemilik layanan server, mendesak agar tagihan dibayar hari ini ke rekening baru. Belum dibayar.
- Sebuah vendor menawarkan mengerjakan integrasi dengan harga tetap Rp 45 juta, 70% di muka, "selesai 4 minggu". Kode disimpan di akun vendor, lingkupnya satu paragraf. Tinjauan dan pendampingan butuh sekitar 60 jam tim (Rp 0,15 juta per jam), dan perawatan oleh vendor Rp 2 juta per bulan.

**C1 (10), komitmen.** Hitung kapasitas 5 minggu dan bandingkan dengan kebutuhan. Susun lapis cakupan, cadangan, dan jawaban tertulis kepada Grosir Anyelir beserta asumsi dan jadwal pembaruan.

**C2 (10), insiden dan rilis.** Tulis tinjauan insiden Jumat tanpa menyalahkan: kronologi yang diketahui, faktor penyebab, dan tiga tindak lanjut berpemilik dan bertanggal. Sertakan aturan rilis baru dan cara mundur.

**C3 (10), keamanan.** Buat register risiko singkat (minimal empat risiko, dengan kemungkinan, dampak, dan keputusan), urutkan, tulis tindakan 7 hari pertama, dan jelaskan penanganan pesan tagihan itu.

**C4 (10), vendor, metrik, dan 90 hari.** (a) Hitung biaya tahun pertama tawaran vendor, sebutkan syarat yang harus diubah, dan putuskan apakah kamu memakainya serta untuk bagian mana. (b) Pilih tiga metrik delivery dengan titik mulai dan selesainya. (c) Tulis rencana 90 hari dengan target, pemilik, dan tanggal periksa.

## Setelah Selesai

Kirim jawabanmu kepada Claude sebagai dosen. Jangan membuka kunci sebelum mengirim.
