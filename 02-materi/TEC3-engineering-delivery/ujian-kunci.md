# Kunci Ujian Akhir TEC3

Angka ilustrasi. Selisih pembulatan diterima. Cara benar dengan salah hitung mendapat separuh. Kesalahan yang terbawa tidak dihukum dua kali.

## Bagian A: Konsep (20)

Tiap soal 4: 2 inti, 2 penjelasan atau contoh.

1. Ritual ada, tetapi jarak antara keputusan dan bukti masih tiga bulan. Usul: potong pekerjaan agar ada irisan kecil yang dipakai pengguna tiap satu atau dua minggu (atau perubahan setara yang memperpendek umpan balik).
2. Perkiraan adalah dugaan dengan ketidakpastian, target keinginan bisnis, komitmen janji. Boleh diubah: cakupan, tanggal, risiko, atau kapasitas. Angka perkiraan tidak diubah agar cocok.
3. Mahal atau sulit dibalik, misalnya struktur data utama atau platform yang mengunci data. Satu arah: tulis pilihan dan alasan, coba dulu, catat pemicu tinjau, minta pandangan kedua. Dua arah: putuskan cepat dan koreksi.
4. Cadangan baru berarti setelah diuji pulih; bisa rusak, tidak lengkap, atau tersimpan bersama data asli. RPO: seberapa banyak data boleh hilang (cadangan harian berarti sampai sehari). RTO: seberapa lama boleh mati sebelum pulih.
5. Orang mengejar angka, bukan hasil, dan jujur mencatat menjadi berisiko. Contoh: memecah rilis kosong agar frekuensi naik, tidak mencatat rilis gagal, atau menunda pencatatan tanggal mulai.

## Bagian B: Hitungan dan Penerapan (40)

**B1 (8).** (a) 17/5 = **3,4 minggu** (1). (b) 8/5 = **1,6 minggu**, berlaku rata-rata pada keadaan cukup stabil (1). (c) Efisiensi 2,7/18 = **15%**; tunggu 15,3 hari, dipotong sepertiga menjadi 10,2; lead time **12,9 hari** (2). (d) Urutan 2, 3, 3, 4, 4, 5, 6, 7, 8, 11, 14, 29. Rata-rata 96/12 = **8**; median **5,5**; persentil 85 posisi ke-11 = **14 hari** (3). Contoh kalimat: "Biasanya sekitar lima sampai enam hari, sebagian besar selesai dalam dua minggu; kalau lebih rumit kami kabari" (1).

**B2 (8).** (a) E = (O + 4M + P)/6: **6, 4, 10**; total **20 hari-orang** (3). (b) SD = (P - O)/6: 1,67; 0,67; 2,67; gabungan akar(1,67² + 0,67² + 2,67²) = **sekitar 3,2**. Terlalu optimistis bila bagian saling bergantung, misalnya data impor kotor memperlambat perhitungan dan tampilan (3). (c) 20/6 = 3,3 minggu; kapasitas 3 minggu 18, kurang dari perkiraan tengah. Tawarkan cakupan lebih kecil, tanggal sekitar 4 minggu (23,2 hari-orang atau E + 1 SD), atau keduanya, dengan asumsi tertulis; jangan menekan angka (2).

**B3 (8).** (a) Bangun: 80 x 0,15 = 12; bulanan 0,6 + 0,25 = 0,85; total 12 + 20,4 = **Rp 32,4 juta**. Layanan: 3 + 24 x (1,1 + 0,15) = **Rp 33 juta** (3). (b) (32,4 - 3 - 3,6)/24 = **Rp 1,075 juta** (2). (c) Bangun menjadi 12 + 24 x 1,15 = **Rp 39,6 juta**; kesimpulan berbalik ke layanan. Selisih awal hanya 0,6, jadi asumsi jam menentukan; harga langganan dan ketergantungan perlu dicek (1). (d) 0,995 x 0,999 x 0,99 = **98,41%**; mati sekitar 43.200 x 1,59% = **689 menit** (kisaran 685-690), dengan anggapan kegagalan independen (2).

**B4 (8).** (a) A **4 bulan**, B **9 bulan**, C **10 bulan**, D **32 bulan**. Bersih 12 bulan: A 72 - 24 = **48 jam**; B 60 - 45 = **15 jam** (4). (b) Kapasitas 45 jam. C dulu (10) karena keamanan, apa pun balik modalnya; lalu A (24); sisa 11 jam untuk memulai B dengan uji pengaman atau bayar saat menyentuh. D: cek pemakai, hapus bila aman, atau biarkan dengan sadar (4).

**B5 (8).** (a) 3/16 = **18,75%**; median **40 menit**; rata-rata **65 menit** (2). (b) Anggaran 0,5% x 43.200 = **216 menit**; terpakai **195** (sekitar 90%); sisa **21**. Tunda atau perkecil rilis besar, pakai feature flag dan cara mundur yang sudah dicoba, dahulukan perbaikan keandalan (3). (c) Hemat 34 x 16 = 544 menit = **9,1 jam per bulan**; 20/9,1 = 2,2, balik modal **pada bulan ke-3** (3).

## Bagian C: Kasus (40)

**C1 (10).** Kapasitas 3 x 3 x 5 = **45 hari-orang**. Kebutuhan inti 34, semua 55 (3). Janjikan inti: 34 dari 45, cadangan terbuka 11; sebagian cadangan atau kapasitas harus disisihkan untuk perbaikan keamanan dan rilis pada C2 dan C3. Misalnya 6 untuk perbaikan, 5 tersisa sebagai cadangan (sekitar 15% dari inti). Tambahan 21 menjadi tahap dua, tidak dijanjikan dalam 5 minggu (4). Jawaban tertulis: apa yang masuk dan tidak, asumsi (akses data contoh, keputusan pelanggan dalam 2 hari, layanan pesan mengizinkan integrasi; cek syarat terbaru), demo mingguan, pembaruan tiap Jumat, pemicu kabar bila meleset (3).

**C2 (10).** Kronologi: rilis Jumat malam, total salah 3 jam, diketahui dari pengguna, diperbaiki di server. Yang belum diketahui: jumlah pesanan terdampak; periksa, koreksi, dan beri tahu pengguna (2). Faktor sistem: tanpa tinjauan orang kedua, uji total pesanan, pemantauan, cara mundur, dan jadwal rilis (3). Tindak lanjut berpemilik dan bertanggal, misalnya Bayu: uji total pesanan di pipeline; Sinta: cek sintetis dan peringatan; Bayu dan Sinta: uji pulih cadangan. Samakan perbaikan di server dengan sumber kode (3). Aturan: rilis kecil, ditinjau, tidak menjelang waktu tanpa penjaga, mundur ke versi sebelumnya yang sudah dicoba (2). Menyalahkan Bayu mengurangi nilai.

**C3 (10).** Contoh urutan (skala 1-5, alasan yang konsisten diterima): akses bekas pekerja lepas; sandi admin bersama; kunci di kode; penipuan tagihan; cadangan tak teruji. Register berisi kemungkinan, dampak, dan keputusan (4). Tujuh hari: cabut akses, akun sendiri-sendiri dengan sandi unik dan verifikasi dua langkah, ganti kunci dan pindahkan ke penyimpanan rahasia (menghapus dari kode saja tidak cukup), periksa log, uji pulih (4). Tagihan: jangan bayar, verifikasi lewat kontak resmi yang sudah tersimpan, bukan kontak dalam pesan; simpan pesan; aturan orang kedua untuk perubahan rekening (2).

**C4 (10).** (a) 45 + 60 x 0,15 + 12 x 2 = **Rp 78 juta** (bila perawatan berjalan penuh 12 bulan) (2). Ubah: lingkup dengan kriteria terima, pembayaran bertahap terikat hasil, kode di repositori Studio Kanvas, hak milik dan data, akses terbatas, syarat keamanan, pemutusan dan serah terima; bantuan profesional untuk kontrak. Keputusan yang sah: tidak memakai, atau uji coba berbayar kecil; bila memakai, bagian tambahan yang tidak inti. "4 minggu" tanpa lingkup tidak bisa dijadikan dasar janji (3). (b) Contoh: lead time perubahan (kode digabung sampai terpasang), tingkat kegagalan (rilis yang perlu perbaikan darurat atau mundur dibagi semua rilis), waktu pemulihan (gangguan mulai sampai layanan normal) (2). (c) Contoh: hari 7 akses dibereskan (Sinta); hari 30 uji pulih dan cara mundur (Bayu); minggu 5 inti diterima (Raka); hari 60 pipeline dan peringatan; hari 90 tinjauan metrik terhadap garis awal (3).

## Penafsiran Nilai

| Nilai | Arti |
|---|---|
| 85-100 | Siap menerapkan |
| 70-84 | Paham; ulangi bagian lemah |
| 55-69 | Ulangi bab terkait |
| di bawah 55 | Ulangi mata kuliah dengan tugas lapangan |
