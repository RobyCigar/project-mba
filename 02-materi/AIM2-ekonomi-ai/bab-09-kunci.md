# Kunci Bab 9

Jawaban berikut adalah contoh yang baik, bukan satu-satunya. Untuk soal penerapan dan kasus, yang dinilai adalah alasan.

## Bagian A: Konsep

**A1.** Data rahasia merugikan pemiliknya (sering usaha) kalau bocor. Data pribadi adalah informasi tentang orang yang dikenali atau bisa dikenali, dan membawa kewajiban kepada orang itu. Contoh hanya rahasia: takaran pewarna. Contoh pribadi: nomor telepon pembeli. Satu data bisa masuk keduanya, misalnya daftar pelanggan beserta nomornya.

**A2.** Karena kunci penghubungnya ada, identitas bisa dipulihkan oleh pemegang kunci atau oleh pencuri yang mendapat keduanya. Pseudonimisasi menurunkan risiko, tetapi tidak menghapus kewajiban.

**A3.** Vendor mulai menentukan tujuan sendiri, sehingga untuk pemakaian itu ia cenderung berperan sebagai pengendali. Ia perlu dasar pemrosesan sendiri, orang yang datanya dipakai perlu diberi tahu, dan kontrak dengan klien mungkin dilanggar. Penilaian akhirnya perlu dicek ahli dan aturan terbaru.

**A4.** Bahan latih atau basis pengetahuan: catat asal dan izin tiap dokumen, baca jaminan penyedia. Input: periksa kontrak dan perjanjian kerahasiaan sebelum bahan pihak lain diproses. Output: tinjau kemiripan dan lisensi kode, jangan menjanjikan kepemilikan yang tidak bisa dibuktikan.

**A5.** Model bisa dibelokkan oleh teks dari luar (prompt injection) dan tidak menjamin patuh. Pengendali lebih kuat (pilih dua): kode hanya memberi model data yang berhak dilihat pengguna, pemisahan data antarklien yang diuji, persetujuan manusia untuk tindakan berakibat, hak akses minimum, kunci akses di server.

## Bagian B: Hitungan dan Penerapan

**B1.**

| Keterangan | Rp |
|---|---|
| Sebelum: 20% x 80.000.000 | 16.000.000 |
| Sesudah: 5% x 80.000.000 | 4.000.000 |
| Penurunan | 12.000.000 |
| Biaya pengendali | 9.000.000 |
| Manfaat bersih | 3.000.000 |

Layak, tetapi tipis. Karena peluang adalah tebakan, lihat titik impasnya: pengendali memangkas tiga perempat peluang, jadi 75% x p x 80.000.000 = 9.000.000, p = 15 persen.

**B2.** P = 10, Q = 10, R = 16, S = 5. Urutan skor: R, lalu P dan Q, lalu S. Di antara P dan Q, dahulukan Q karena dampaknya berat. S bisa dinaikkan kalau dampak 5 berarti usaha tutup atau orang dirugikan secara tidak bisa dipulihkan.

**B3.** Yang dipangkas 15 - 6 = 9 isian, atau 9/15 = 60 persen.

**B4.** Retensi 3 bulan: 1.500 percakapan. Retensi 12 bulan: 6.000. Kebocoran database pada retensi 12 bulan bisa mengenai empat kali lebih banyak percakapan. Simpan selama ada alasan yang jelas, dan ingat salinan cadangan.

**B5.** 900 x 2 = 1.800 menit = 30 jam. 30 x 90.000 = Rp 2.700.000 per bulan. Kalau tidak masuk harga, tinjauan cenderung dipersingkat atau dilewati saat sibuk, atau margin habis tanpa disadari.

## Bagian C: Kasus

**C1.** Masalah: data dikumpulkan untuk melayani klien A, lalu dipakai untuk pihak lain (pembatasan tujuan), kemungkinan melanggar kerahasiaan, memuat data pribadi pembeli klien A, dan bisa membuat informasi A muncul di jawaban B. Jalan keluar: jangan pakai data mentahnya. Buat contoh buatan sendiri yang meniru jenis pertanyaan, atau minta izin tertulis klien A dengan tujuan yang jelas, saring identitas, dan periksa apakah pembeli perlu diberi tahu (cek aturan terbaru). Untuk ke depan, atur di kontrak. Jawaban yang hanya berkata "anonimkan saja" belum cukup.

**C2.** Golongan: rahasia (ilmu produksi, aset keluarga). Rekaman suara ayah juga data pribadi. Risiko: syarat alat gratis belum dibaca, data mungkin disimpan atau dipakai penyedia, ponsel bisa hilang, salinan tersebar di galeri dan cadangan otomatis. Cara kerja: sepakati dengan ayah dulu, transkrip secara manual atau dengan alat yang syaratnya sudah dibaca, ganti nama bahan dan supplier dengan kode (kunci disimpan terpisah), simpan di satu tempat dengan akses terbatas, hapus rekaman mentah sesuai jadwal yang disepakati.

## Catatan untuk Penilaian Kasus

Pada C1 dan C2, jawaban yang kuat memisahkan tiga hal: apa yang diketahui dari soal, apa yang masih harus ditanyakan, dan apa yang harus dicek ke aturan atau syarat layanan terbaru. Jawaban yang langsung memvonis "melanggar hukum" tanpa menyebut ketidakpastian dinilai lebih rendah daripada jawaban yang menunjukkan risikonya, menahan tindakan yang tidak bisa dibatalkan, dan tahu kepada siapa harus bertanya.

## Rubrik Tugas Lapangan

| Aspek | Bobot |
|---|---|
| Alur data lengkap, termasuk log, cadangan, dan salinan informal | 30 |
| Daftar risiko dengan skor, pengendali, pemilik | 25 |
| Syarat penyedia dibaca, dicatat dengan tanggal | 20 |
| Aturan pakai ringkas dan bisa dijalankan | 15 |
| Pertanyaan untuk ahli yang spesifik | 10 |
