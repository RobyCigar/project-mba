# Kunci Bab 10

## Bagian A: Konsep

**1.** Contoh usaha lilin. Deskriptif: berapa lusin terjual bulan lalu. Prediktif: berapa yang kemungkinan terjual bulan depan. Kausal: apakah potongan harga akan menaikkan penjualan dan margin.

**2.** B menyebabkan A (reverse causality), variabel ketiga menyebabkan keduanya (confounding), cara data terpilih (selection bias), dan kebetulan.

**3.** Undian tidak bergantung pada ciri apa pun dari unit, tercatat atau tidak, sehingga secara rata-rata ciri-ciri itu tersebar seimbang. Pada sampel kecil ketidakseimbangan kebetulan masih mungkin, dan ini tercermin dalam ketidakpastian hasil.

**4.** Model menghafal kebisingan data latih. Dideteksi dari galat data latih yang jauh lebih kecil daripada galat data uji yang tidak pernah dipakai untuk melatih.

**5.** Menebak "tidak terjadi" untuk semua sudah memberi accuracy tinggi padahal tidak menangkap satu pun kejadian. Lihat precision, recall, dan biaya kesalahan.

## Bagian B: Penerapan dan Hitungan

**1.**

| | Curang | Tidak curang | Total |
|---|---|---|---|
| Ditandai | 30 | 70 | 100 |
| Tidak ditandai | 10 | 1.890 | 1.900 |
| Total | 40 | 1.960 | 2.000 |

Accuracy = 1.920/2.000 = 96%. Precision = 30/100 = 30%. Recall = 30/40 = 75%. Sebagai pembanding, menebak semua tidak curang memberi accuracy 98%.

**2.** Manfaat = 30 x 500.000 = Rp 15 juta. Biaya = 100 x 20.000 = Rp 2 juta. Bersih Rp 13 juta. Precision impas = 20.000/500.000 = 4%.

**3.** Perubahan X = +20, perubahan Y = +12, perkiraan efek = 8 lusin. Asumsi: tanpa pajangan, X akan berubah sama seperti Y (parallel trends), tidak ada kejadian lain yang hanya mengenai salah satu toko, dan pajangan di X tidak memengaruhi Y. Jawaban yang sangat baik mencatat bahwa level kedua toko berbeda, sehingga perubahan persentase (25% lawan sekitar 17%) juga layak dilihat, dan satu toko per kelompok adalah bukti yang lemah.

**4.** Metode A: baru 30%, lama 60%, gabungan 270/500 = 54%. Metode B: baru 35%, lama 65%, gabungan 205/500 = 41%. B lebih tinggi di tiap kelompok tetapi lebih rendah gabungan (Simpson's paradox), karena A didominasi pelanggan lama yang memang lebih sering membeli ulang, sedangkan B didominasi pelanggan baru. Bila metode tidak mengubah status baru atau lama, perbandingan per kelompok yang relevan, dan B lebih baik. Karena penugasan metode tampaknya tidak acak, tetap periksa confounder lain.

## Bagian C: Kasus

**C1.** Pelatihan sukarela mengundang seleksi diri: yang rajin, berpengalaman, atau termotivasi lebih mungkin ikut dan lebih produktif sejak awal. Arah terbalik juga mungkin, yaitu yang sudah produktif punya waktu luang untuk ikut. Cara menguji: bila kursi terbatas, undi urutan pelatihan (gelombang pertama dan kedua), ukur produktivitas dan cacat sebelum dan sesudah dengan definisi yang sama, lalu bandingkan sebelum gelombang kedua dilatih. Dengan 3-4 karyawan, sampelnya sangat kecil, jadi akui keterbatasannya: pakai banyak pengamatan per orang, amati prosesnya, dan putuskan berdasarkan biaya dan risiko. Pertimbangkan juga perasaan karyawan.

**C2.** Poin yang diharapkan:

- Data: hanya pelanggan yang dulu diberi tempo yang punya catatan bayar (selection bias). Definisi "macet" harus jelas. Jumlah kasus macet mungkin sangat sedikit. Hindari leakage, misalnya kolom tanggal penagihan.
- Evaluasi: bagi data menurut waktu, bandingkan dengan aturan sederhana (misalnya batas tempo bertahap), lihat biaya salah menolak dan salah menerima, bukan accuracy.
- Keadilan: pelanggan baru atau wilayah tertentu bisa dirugikan. Sediakan peninjauan manusia dan jalan untuk naik kelas lewat batas kecil.
- Privasi: kumpulkan seperlunya, batasi akses, beri tahu tujuan pemakaian, cek aturan terbaru tentang data pribadi.
- Penerapan: jalankan berdampingan tanpa memengaruhi keputusan lebih dulu, batas kredit kecil, pantau drift. Jawaban "datanya terlalu sedikit, pakai aturan tertulis saja" sah bila disertai alasan.

**Rambu penilaian kasus.** Jawaban C1 dan C2 yang kuat tidak berhenti pada menyebut nama jebakan. Ia menjelaskan mekanismenya pada kasus itu (siapa yang terpilih, variabel apa yang ikut bergerak, ke arah mana kesimpulan bisa melenceng), lalu mengusulkan langkah yang bisa dijalankan dengan jumlah orang dan data yang ada. Rancangan yang menyebut ukuran keberhasilan, pembanding, lama pengamatan, dan aturan keputusan di muka lebih bernilai daripada daftar metode yang canggih. Mengakui bahwa sampelnya terlalu kecil untuk memberi kepastian adalah nilai tambah, asalkan disertai saran tentang apa yang tetap bisa diputuskan.

## Catatan Penilaian Tugas Lapangan

Yang dinilai: peta data lengkap, definisi yang bisa dipakai dua orang dengan hasil sama, minimal dua penjelasan tandingan, rancangan uji yang realistis, satu perbaikan nyata, dan tidak ada data sensitif di laporan.
