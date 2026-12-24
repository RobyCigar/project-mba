# Kunci Bab 4

## Bagian A: Konsep

**1.** Tabel disusun demi penyimpanan data, sedangkan pengguna datang dengan tugas dan kata sendiri. Pengguna terpaksa menerjemahkan "Master Data" atau "Transaksi" ke pekerjaannya. Database boleh tetap begitu; menunya disusun dari persona, journey, dan kosakata pengguna.

**2.** Skema pasti memakai kunci yang tidak perlu ditafsirkan: pelanggan menurut abjad, pesanan menurut tanggal kirim. Skema tafsir bergantung penilaian perancang: "Perlu dikerjakan", "Menunggu bayar", atau menurut tugas. Skema pasti mudah bila kuncinya diketahui; skema tafsir membantu menjelajah tetapi perlu diuji.

**3.** Keduanya berubah oleh peristiwa berbeda dan oleh orang berbeda, serta bisa berpadu bebas (terkirim tetapi belum lunas). Menggabungkannya melipatgandakan label dan membuat informasi salah satunya hilang.

**4.** Card sorting menggali cara orang mengelompokkan dan menamai isi, dipakai saat menyusun struktur. Tree testing menguji apakah struktur yang sudah ada bisa dipakai menemukan sesuatu, dipakai sebelum membangun atau membandingkan versi.

**5.** Menyembunyikan menu hanya mengubah tampilan. Data masih bisa diakses lewat alamat langsung atau permintaan ke server. Izin harus diperiksa di server dan diuji.

## Bagian B: Hitungan

**6.**

```
Nilai    = 120 x 8.000 = 960.000
Terbayar = 300.000 + 400.000 = 700.000
Sisa     = 960.000 - 700.000 = 260.000
```

Status: sebagian dibayar, sisa Rp260.000.

**7.**

```
Tambah barang + Ubah harga : 9/12 = 75%
Ubah harga + Rekap         : 5/12 = 41,7%
Atur pengguna + Catat      : 1/12 = 8,3%
```

Yang pertama layak berdekatan, misalnya di area Barang. Yang kedua menandakan dua cara berpikir; pertimbangkan tautan silang dan tanyakan alasannya. Yang ketiga sebaiknya terpisah. Ini petunjuk, bukan keputusan otomatis.

**8.**

```
Keberhasilan               = 11/15 = 73,3%
Kelangsungan (semua)       =  8/15 = 53,3%
Kelangsungan (yang berhasil) = 8/11 = 72,7%
```

Periksa langkah pertama 4 peserta yang gagal dan 3 yang mundur: menu mana yang mereka pilih, dan mengapa nama menu itu menarik.

**9.**

```
5 x 5 x 5 = 125, jadi 3 tingkat
125 + 12 = 137 artikel > 125
```

Kapasitas 5 pilihan di 3 tingkat terlampaui. Pilihan: tambah satu pilihan pada tingkat tertentu (misalnya kelompok terakhir berisi lebih banyak artikel), gabungkan atau hapus artikel usang, atau tambah pencarian. Menambah tingkat keempat demi 12 artikel biasanya berlebihan.

**10.**

```
Selisih interaksi per pesanan = 16 - 10 = 6
Per hari  = 6 x 20 = 120 interaksi
Per bulan = 120 x 26 = 3.120 interaksi
Waktu     = 3.120 x 3 = 9.360 detik = 156 menit
```

Tidak boleh dijanjikan karena 3 detik adalah asumsi, pengguna berbeda kecepatan, jumlah pesanan berubah, ada waktu belajar, dan waktu berpikir serta memperbaiki salah tidak terhitung. Ukur dengan pemakaian nyata.

## Bagian C: Kasus

**11.** Jawaban yang baik memuat: (a) pencatat mengubah jumlah, sistem menyimpan nilai lama (200) dan baru (300), siapa dan kapan; (b) pengerja melihat tanda ubahan mencolok "200 menjadi 300", jumlah selesai 120, sisa 180, dan menekan "Sudah dibaca"; (c) produksi tidak diulang; status tetap "Dikerjakan"; (d) sebelum menyimpan, sistem atau pencatat memeriksa apakah 180 sisa bisa selesai sebelum tanggal kirim; bila tidak, pilih bersama pelanggan: kirim bertahap, geser tanggal, atau tolak tambahan, dengan kesepakatan dicatat; (e) harga tambahan dan tagihan diperbarui, pembayaran yang sudah ada tetap tercatat; (f) pemberitahuan tidak bergantung pada pengerja membuka aplikasi, misalnya ada cadangan lisan atau papan.

**12.** Tolak. Menyembunyikan ekspor untuk mengunci pelanggan adalah pola menyesatkan, merusak kepercayaan, dan bisa berbenturan dengan aturan perlindungan data (cek yang terbaru). Struktur adil: ekspor di "Lainnya > Data Saya" atau pengaturan akun, dengan nama jelas, hanya untuk pemilik, disertai konfirmasi identitas dan penjelasan isi berkas. Pembatasan demi keamanan boleh; hambatan demi mengunci tidak. Pertahankan pelanggan dengan mutu produk dan dukungan.

## Penjelasan Tambahan

- Batas jumlah pilihan menu tidak bisa dirumuskan satu angka; uji dengan tree testing.
- Soal 9 mengandaikan pembagian rata. Dalam praktik kelompok jarang sama besar, dan itu tidak selalu masalah.
- Selisih 40% dan 80% pada contoh bab dengan 10 orang per kelompok masih punya ketidakpastian besar.

## Rambu Pemeriksaan Esai

Jawaban soal 11 dan 12 baik bila:

1. Menyebut peran, apa yang dilihat, dan apa yang dicatat.
2. Menangani jalan gagal, bukan hanya jalan mulus.
3. Melindungi data dan hanya menampilkan yang perlu.
4. Jujur kepada pelanggan dan pengguna.
5. Membedakan keputusan aturan kerja dari fitur software.

Kurangi nilai bila hanya berkata "kirim notifikasi" tanpa status dan tindak lanjut.

## Catatan Penilaian

Total 100: Bagian A 25 (lima soal, masing-masing 5), Bagian B 45 (lima soal, masing-masing 9), Bagian C 30 (dua soal, masing-masing 15). Cara benar tetapi salah hitung mendapat separuh nilai soal itu. Pembulatan wajar diterima.
