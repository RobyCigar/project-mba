# Kunci Bab 6

## Bagian A: Konsep

**1.** Bagian "agar" menyatakan tujuan, sehingga pembangun bisa memilih cara yang lebih tepat atau lebih murah. Contoh: "saya ingin laporan pesanan" bisa berarti dasbor besar; "agar tahu siapa yang belum lunas sebelum mengirim" cukup dijawab daftar belum lunas atau tanda pada pesanan baru dari pelanggan itu.

**2.** Card (catatan singkat), conversation (pembicaraan yang mengisi rincian), confirmation (cara memastikan benar). Kartu hanya pengingat; aturan, pengecualian, dan alasan muncul dari percakapan. Tanpa itu, celah diisi tebakan.

**3.** Acceptance criteria khusus untuk satu story, misalnya "pembayaran melebihi sisa ditolak". Definition of done berlaku untuk semua pekerjaan, misalnya "diperiksa orang kedua dan diuji di ponsel". Keduanya harus terpenuhi.

**4.** Tidak ada yang bisa dicoba pengguna sampai semua lapisan selesai, umpan balik terlambat, dan bila waktu habis di tengah jalan hasilnya tidak bernilai. Irisan tipis yang menembus semua lapisan menghindarinya.

**5.** Verifikasi: apakah sesuai spesifikasi. Validasi: apakah masalah pengguna terselesaikan. Gagal validasi terjadi bila spesifikasi lahir dari pemahaman salah, seperti daftar "hari ini" padahal karyawan menyiapkan barang beberapa hari sebelumnya.

## Bagian B: Hitungan

**6.**

```
Kombinasi = 3 x 2 x 2 x 2 = 24
```

Cara mengurangi: cari kondisi yang tidak memengaruhi hasil pada keadaan tertentu dan gabungkan barisnya dengan tanda "apa saja" (misalnya, pesanan khusus yang sudah diproduksi tidak bisa batal apa pun status bayar dan jenis pelanggannya). Pastikan gabungan baris masih mencakup 24 kombinasi dan tidak saling bertentangan. Buang kondisi yang ternyata tidak pernah mengubah hasil, setelah dikonfirmasi pemilik aturan.

**7.**

```
Nilai barang = 150 x 8.000     = 1.200.000
Potongan     = 5% x 1.200.000  =    60.000
Total        = 1.200.000 - 60.000 + 30.000 = 1.170.000
Uang muka    = 50% x 1.170.000 =   585.000
```

Contoh: diberikan pesanan 150 lilin seharga Rp8.000 dengan ongkos antar Rp30.000; ketika pesanan disimpan; maka total tampil Rp1.170.000 dan uang muka yang diminta Rp585.000.

**8.**

```
Cadangan minimum = 20% x 48 = 9,6 jam
Batas pekerjaan  = 48 - 9,6 = 38,4 jam
K + L + M        = 10 + 14 + 6 = 30 jam
Sisa ruang       = 38,4 - 30 = 8,4 jam
```

N (18 jam) tidak bisa: 48 jam total akan terpakai habis, tanpa sisa perbaikan. O (22 jam) juga tidak: 52 jam, melebihi taruhan. Pilihan: pecah N menjadi irisan paling banyak 8,4 jam, atau tunda.

**9.**

```
Tingkat lulus = 34 / 40 = 85%
```

Tidak dirilis sebelum cacat penghalang diperbaiki dan diuji ulang. Dua cacat penting diputuskan: diperbaiki sebelum rilis, atau dirilis terbatas dengan jalan lain yang diberitahukan kepada pengguna. Cacat kecil dicatat dengan jadwal. Setelah perbaikan, periksa ulang pula kriteria lain yang mungkin terdampak.

**10.**

```
Lambat maksimum = 5% x 60 = 3 percobaan
Cepat           = 60 - 5 = 55
Persentase      = 55 / 60 = 91,7%
```

Tidak lulus. Periksa juga kondisi pengukuran (perangkat, sinyal) dan seberapa lambat kelima percobaan itu.

## Bagian C: Kasus

**11.** Pertanyaan yang baik: kapan terakhir ia perlu tahu dan untuk memutuskan apa; "utang" berarti belum lunas atau sudah lewat tempo; per pelanggan atau per pesanan; apakah ada utang lama di buku yang harus dimasukkan; siapa yang boleh melihat dan mengoreksi; bagaimana dengan titipan dan retur.

Contoh story: "Sebagai pemilik, saya ingin melihat sisa tagihan tiap pelanggan, agar bisa memutuskan apakah pesanan baru boleh dikirim."

Contoh kriteria:

- Daftar menampilkan nama, jumlah sisa, dan tanggal jatuh tempo tertua, diurutkan dari yang paling lama lewat.
- Diberikan pesanan Rp500.000 dengan pembayaran Rp200.000, maka sisa Rp300.000.
- Pesanan batal tidak dihitung sebagai tagihan.
- Gagal: pembayaran melebihi sisa ditolak dengan penjelasan.
- Gagal: akun pengantar tidak bisa membuka daftar ini; bila data gagal dimuat, tampil pesan, bukan angka nol.

Tidak termasuk, misalnya: pengingat otomatis, penagihan ke pelanggan, bunga atau denda, sambungan ke bank. Kebijakan kredit sendiri adalah keputusan usaha (FIN2), bukan isi fitur.

**12.** Yang salah pada proses: permintaan tanpa konteks, tanpa siapa yang boleh mengekspor apa, tanpa kriteria pemisahan data; pekerja dan alat mengisi celah dengan tebakan; tidak ada pemeriksaan orang kedua; kemungkinan data asli dipakai saat membangun. "Sesuai permintaan" tidak membenarkan kebocoran; pemisahan data antarusaha seharusnya standar tetap.

Segera: matikan fitur; periksa apakah sudah pernah dipakai, oleh siapa, dan berkas apa yang keluar; minta berkas dihapus; periksa akses pekerja itu; bila ada data yang terbuka, beri tahu usaha terdampak dengan jujur dan cek kewajiban pelaporan menurut aturan terbaru.

Ke depan: aturan pemisahan data masuk definition of done dengan skenario uji; spesifikasi satu halaman untuk fitur yang menyentuh data pribadi; data rekaan untuk pengembangan; pembacaan kode oleh orang kedua; batas akses dan perjanjian kerahasiaan untuk pihak luar. Bahas tanpa sekadar menyalahkan pekerja, sebab celahnya juga milik tim.

## Penjelasan Tambahan

- Aturan potongan dan pembatalan di bab hanyalah contoh, bukan saran kebijakan bagi usahamu.
- Persentase lulus tidak menggantikan penilaian akibat. Satu cacat keamanan lebih berat daripada sepuluh cacat tampilan.
- Banyaknya kombinasi tidak berarti semuanya harus diuji di layar. Kombinasi aturan bisa diuji otomatis, sedangkan uji manual difokuskan pada yang berisiko.
- Untuk soal 8, jawaban yang memecah N menjadi irisan lebih kecil diterima bila irisannya tetap bernilai.

## Rambu Pemeriksaan Esai

Nilai baik bila jawaban soal 11 dan 12:

1. Menggali keputusan yang ingin diambil pengguna sebelum menentukan fitur.
2. Menulis kriteria yang bisa dinyatakan lulus atau gagal, dengan contoh.
3. Menyebut hak akses dan pemisahan data.
4. Mendahulukan penghentian kebocoran sebelum pembahasan siapa yang salah.
5. Memperbaiki proses, bukan hanya fitur.

Kurangi nilai bila kriterianya kabur ("mudah dipakai") atau menerima hasil ekspor karena sesuai permintaan.

## Catatan Penilaian

Total 100: Bagian A 25 (lima soal, masing-masing 5), Bagian B 45 (lima soal, masing-masing 9), Bagian C 30 (dua soal, masing-masing 15). Cara benar tetapi salah hitung mendapat separuh nilai soal itu. Pembulatan wajar diterima.
