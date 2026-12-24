# Kunci Bab 3

> Semua angka adalah angka ilustrasi. Untuk soal konsep dan kasus, jawaban lain sah kalau alasannya tepat.

## Bagian A: Konsep

1. Produk AI menanggung biaya inferensi, pihak ketiga, dan sering pengawasan manusia pada setiap pemakaian. Penambahan pengguna bisa menambah rugi kalau harga tidak menutup biaya itu.
2. Biaya per tugas selesai dan margin per pelanggan per bulan. Jembatannya volume tugas per pelanggan.
3. Yang dikirim bukan hanya pertanyaan, tetapi juga instruksi sistem, dokumen rujukan, dan riwayat percakapan, yang dikirim ulang pada setiap panggilan.
4. Biaya per percobaan menghitung satu kali panggil atau proses. Biaya per hasil yang dipakai membagi biaya seluruh percobaan, termasuk yang dibuang, dengan jumlah hasil yang diterima.
5. Waktu staf pelanggan tetap terpakai. Biaya pindah ke pembeli dan memengaruhi penilaian mereka apakah produk layak dibayar.
6. Biaya pokok: inferensi, kanal pesan, log, dukungan per toko. Pengembangan: waktu membangun fitur baru.
7. Sebaran pemakaian bisa miring. Sedikit pengguna berat bisa menghabiskan sebagian besar biaya, dan campuran pelanggan bisa bergeser.
8. Contoh: memendekkan konteks (informasi hilang), model kecil (mutu turun, koreksi naik), mengurangi pemeriksaan (kesalahan lolos), routing (pemilahan salah).

## Bagian B: Hitungan

### B1

Per panggilan: input 6.000 x 10.000 / 1.000.000 = Rp 60, output 500 x 40.000 / 1.000.000 = Rp 20, jumlah Rp 80. Tiga panggilan Rp 240. Dengan percobaan ulang 5 persen: **Rp 252 per tugas**. Untuk 2.000 tugas: **Rp 504.000 per bulan**.

### B2

Biaya per menit = 40.000 / 60 = Rp 666,67.

- Periksa: 30% x 3 x 666,67 = Rp 600.
- Koreksi: 4% x 10 x 666,67 = Rp 266,67.
- Total **Rp 866,67 per tugas**, sekitar 3,4 kali biaya inferensi (Rp 252). Fokus penghematan ada pada pengawasan.

### B3

Biaya pokok = 1.000 x 900 + 200.000 = Rp 1.100.000. Margin = 900.000 / 2.000.000 = **45%**. Pada 1.800 tugas: biaya = 1.620.000 + 200.000 = Rp 1.820.000, margin = **9%**.

### B4

Impas: 9.000.000 / 900.000 = **10 klien**. Untuk laba Rp 6.000.000: 15.000.000 / 900.000 = 16,67, jadi **17 klien**.

### B5

Biaya rata-rata = 70% x 100 + 30% x 1.500 = **Rp 520**. Penghematan dibanding semua model kuat = (1.500 - 520) x 10.000 = **Rp 9.800.000**. Koreksi tambahan = 4% x 10.000 x 5.000 = Rp 2.000.000. Penghematan bersih **Rp 7.800.000**.

### B6

Margin nol: 200.000 / 2.000 = **100 unit**. Margin minimal 60 persen berarti biaya maksimal 40% x 200.000 = Rp 80.000, jadi **40 unit**.

## Studi Kasus "Sepuasnya"

1. Asumsi paling penting: sebaran jam pemakaian. Uji dengan uji coba terbatas yang mencatat jam per pengguna.
2. 150.000 / 7.000 = 21,4 jam. Di atas itu pengguna merugikan, belum menghitung biaya lain.
3. Kuota 15 jam dengan tarif kelebihan adalah pilihan yang masuk akal. Kepada pengguna berat, jelaskan kuota dan perkiraan tagihannya di depan, dan tawarkan paket lebih besar.

## Bagian C: Kasus

### C1. Asisten klinik

- Biaya pemeriksaan per percakapan: 2 menit x 1.000 = Rp 2.000. Ditambah Rp 300, biaya variabel Rp 2.300.
- Biaya bulanan: 2.000 x 2.300 + 200.000 = Rp 4.800.000.
- Margin pada harga Rp 3.000.000 = (3.000.000 - 4.800.000) / 3.000.000 = **-60%**.

Usulan: naikkan harga (impas Rp 4.800.000, margin 50 persen butuh Rp 9.600.000), atau pemeriksaan dilakukan staf klinik, atau batasi asisten pada jadwal dan informasi administratif dengan pertanyaan medis langsung diteruskan ke manusia, lalu hitung ulang. Beban 4.000 menit atau sekitar 67 jam per bulan juga harus ada orangnya. Risiko di luar angka: data pasien, jawaban medis yang salah, dan pembagian tanggung jawab dalam kontrak. Cek aturan terbaru.

### C2. Chatbot untuk pabrik

Yang perlu diketahui: jenis pertanyaan yang masuk, berapa yang berulang, menit yang dipakai sekarang, siapa yang menjawab, kesalahan yang paling merugikan (harga, stok, tanggal kirim), sumber data stok dan harga yang benar, dan kenyamanan pelanggan. Alternatif tanpa AI: balasan cepat atau templat, katalog dan daftar harga, formulir pesanan, pembagian jadwal membalas. Pada 300 pesan per bulan, sekitar 10 per hari, biaya tetap alat dan penyiapan kemungkinan lebih menentukan daripada biaya token. Ini dugaan yang harus diuji.

## Catatan untuk Tugas Lapangan

Penilaian melihat: unit dan "tugas selesai" jelas, angka berasal dari contoh nyata, pengawasan manusia dihitung, asumsi bertanggal, sensitivitas diuji, data sensitif dijaga, dan keputusan mengikuti angka.
