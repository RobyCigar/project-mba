# Kunci Bab 6

## Bagian A: Konsep

**1.** Kerahasiaan: toko lain melihat daftar pembeli. Integritas: harga atau total pesanan diubah tanpa hak. Ketersediaan: pesanan tidak bisa dibuka karena data terhapus atau layanan mati. Contoh lain yang tepat diterima.

**2.** Autentikasi memastikan identitas, otorisasi memastikan hak atas data atau tindakan tertentu. Tombol yang disembunyikan hanya mengubah tampilan; permintaan ke server masih bisa dibuat tanpa tombol itu, sehingga server harus memeriksa setiap permintaan.

**3.** Riwayat versi dan salinan repositori masih menyimpan nilai lama, dan siapa yang sempat melihatnya tidak diketahui. Hanya kunci baru yang membuat yang lama tidak berguna. Periksa juga log pemakaiannya.

**4.** Data yang tidak disimpan tidak bisa bocor, disalahgunakan, atau harus dilindungi dan diberitahukan. Ia juga mengurangi beban menjaga dan menghapus.

**5.** Kewaspadaan turun saat lelah, sibuk, atau didesak, dan pesan palsu bisa sangat meyakinkan. Prosedur (verifikasi lewat saluran lain, persetujuan dua orang) bekerja walaupun pesannya tampak asli.

## Bagian B: Hitungan

**6.**

```
Sebelum = 20% x 30 juta = 6,0 juta
Sesudah = 4% x 30 juta  = 1,2 juta
Pengurangan = 4,8 juta
Manfaat bersih = 4,8 - 0,5 = 4,3 juta per tahun

Peluang awal 5%, sesudah 1%:
1,5 - 0,3 = 1,2 juta; bersih 1,2 - 0,5 = 0,7 juta
```

Kontrol masih layak walau tebakan peluang lebih rendah, sehingga keputusannya tidak rapuh.

**7.**

```
A = 2x5 = 10
B = 4x3 = 12
C = 3x5 = 15
D = 5x2 = 10
Urutan skor: C (15), B (12), lalu A dan D (10)
```

Alasan mengubah urutan: A berdampak 5 sehingga boleh didahulukan atas D, bahkan atas B bila kerugiannya tak bisa dipulihkan. Juga pertimbangkan biaya kontrol yang murah.

**8.**

```
A + B + C = 3 + 12 + 2 = 17 jam; manfaat = 4,8 + 6 + 1,2 = 12,0 juta
A + C + D + E = 16 jam; manfaat = 4,8 + 1,2 + 2 + 1,5 = 9,5 juta
B + E = 17 jam; manfaat = 7,5 juta
```

Pilih A, B, C. Tunda D dan E, tetapi catat: aturan verifikasi pembayaran (murah) sebaiknya tetap ditulis, dan dependensi dengan celah serius tidak boleh menunggu.

**9.**

```
5/14 = 35,7% (sekitar 36%)
```

Langkah lanjutan: ganti sandi atau kunci bersama yang diketahui orang itu, periksa log pemakaian, catat di daftar offboarding, perbaiki proses agar pencabutan terjadi pada hari orang keluar.

**10.**

```
Tidak aktif = 35% x 6.000 = 2.100
Tersisa     = 6.000 - 2.100 = 3.900
```

Periksa: kewajiban menyimpan untuk pajak dan pembukuan serta ketentuan data pribadi (cek yang terbaru), kesepakatan dengan toko pemilik data, pesanan terkait atau sengketa yang masih berjalan, dan nasib salinan di cadangan.

## Bagian C: Kasus

**11.** Jam pertama: catat laporan dan bukti, verifikasi dengan akun uji milik sendiri, lalu batasi (matikan halaman atau fitur terdampak, atau pasang perbaikan sementara), dan tetapkan pemimpin insiden. Hari pertama: periksa di server apakah setiap permintaan disaring menurut toko; periksa log untuk mengetahui berapa pesanan toko lain yang diakses, oleh siapa, sejak kapan; simpan log. Beri tahu toko terdampak secara faktual; cek kewajiban pemberitahuan dan minta nasihat bila perlu. Minggu pertama: perbaikan permanen dan uji otomatis antar toko, periksa halaman lain dengan pola sama, tinjauan tanpa menyalahkan, tindak lanjut berpemilik. Contoh pesan: "Kami menemukan bahwa karena kesalahan pada aplikasi kami, sebagian data pesanan tokomu mungkin terlihat oleh toko lain. Aksesnya sudah kami tutup pada (waktu). Yang sudah kami ketahui: (fakta). Yang masih kami periksa: (hal). Kabar berikutnya (tanggal)." Jangan menyalahkan pelapor atau menyebut nama toko lain.

**12.** Risiko: kebocoran data antar toko, perubahan pesanan yang salah atau dipicu teks dari keluhan yang menyesatkan, data pribadi terkirim ke layanan luar, sulit ditelusuri. Kontrol: akses hanya ke data toko pelapor, hak baca saja pada awalnya; perubahan pesanan diusulkan AI dan disetujui manusia; syarat layanan AI diperiksa dan data diminimalkan; teks pelapor diperlakukan sebagai data; semua tindakan dicatat; cara mematikan cepat; uji dengan data buatan termasuk percobaan lintas toko; pemberitahuan kepada toko; rilis terbatas dengan feature flag. Jawaban yang hanya berkata "boleh asal hati-hati" kurang.

## Penjelasan Tambahan

- Skor kali hanya alat urut. Dua risiko bernilai sama bisa sangat berbeda bila satu menyangkut dampak yang tidak bisa dipulihkan.
- Kerugian diharapkan tidak menggambarkan kejadian terburuk. Usaha kecil bisa tidak sanggup menanggung satu kerugian besar walau peluangnya kecil.
- Manfaat kontrol pada soal 8 tidak benar-benar aditif karena sebagian saling tumpang tindih.
- Rincian kewajiban hukum berubah; jawaban yang menyatakan perlunya memeriksa dan meminta nasihat lebih baik daripada menyebut tenggat dari ingatan.

## Rambu Pemeriksaan Esai

Nilai baik bila jawaban soal 11 dan 12:

1. Membatasi kerugian lebih dulu dan menyimpan bukti.
2. Menilai lingkup dengan fakta, bukan asumsi.
3. Berkomunikasi jujur kepada pihak terdampak.
4. Memperbaiki akar (pemeriksaan di server, uji) dan bukan hanya tampilan.
5. Memberi hak sekecil mungkin dengan persetujuan manusia pada tindakan berdampak.

Kurangi nilai bila jawaban menghapus log, menyembunyikan insiden, atau mengusulkan mencoba-coba sistem orang lain.

## Catatan Penilaian

Total 100: Bagian A 25 (lima soal, masing-masing 5), Bagian B 45 (lima soal, masing-masing 9), Bagian C 30 (dua soal, masing-masing 15). Cara benar tetapi salah hitung mendapat separuh nilai soal itu. Pembulatan wajar diterima.
