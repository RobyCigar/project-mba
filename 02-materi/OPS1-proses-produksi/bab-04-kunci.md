# Kunci Bab 4

Peta yang berbeda bisa sama benarnya. Nilai batas, kelengkapan jalur, dan kesesuaian dengan kenyataan.

## Bagian A: Konsep

**1.** SIPOC: apa yang masuk dan keluar serta siapa terlibat. Flowchart: urutan dan apa yang dilakukan pada tiap kondisi. Swimlane: siapa mengerjakan apa dan di mana serah terima.

**2.** Kegiatan besar adalah yang paling mudah disepakati dan menjadi jangkar. Dari kegiatan itu baru ditentukan keluaran, penerima, masukan, dan pemasoknya.

**3.** Orang bisa berganti dan satu orang memegang beberapa peran. Lajur peran membuat peta tetap berlaku dan memperlihatkan peran yang hanya punya satu pemegang.

**4.** Pelaku merasa caranya sedang dinilai atau dihapus, peta as-is berubah menjadi versi ideal, dan masalah nyata tidak terlihat. Perbaikan jadi tidak punya titik awal yang jujur.

**5.** Apa yang diserahkan? Lewat apa? Bagaimana penerima tahu sudah tiba? Apa yang terjadi kalau penerima tidak ada?

**6.** Penanganan kondisi tidak normal jarang dibicarakan, dipelajari dari pengalaman, dan sering diputuskan ahli dengan tanda yang tidak pernah ditulis.

## Bagian B: Hitungan dan Penerapan

**7.**

```
Total cetakan = 2.000 / (1 - 0,05) = 2.000 / 0,95 = 2.105,3, sekitar 2.106 batang
```

Sekitar 106 cetakan tambahan (5,3%). Ini nilai rata-rata; hasil nyata bisa berbeda.

**8.**

```
Total            = 0,5 + 4 + 1,5 + 2 + 2 = 10 hari
Porsi menunggu   = 4 / 10 = 40%
Stok tersedia    = 10 - 4 = 6 hari
```

**9.** Skor: A = 8, B = 15, C = 5, D = 6. Urutan: B, A, D, C. Skor tidak cukup: D menyangkut api terbuka dekat bahan mudah terbakar, sehingga harus ditangani segera walau skornya rendah. C berdampak 5 (sangat parah), jadi juga perlu ditinjau walau jarang. Bahaya keselamatan dinilai tersendiri.

**10.** Contoh:

```
(Mulai: lilin selesai dirapikan)
        |
        v
<Retak atau warna beda?> --Ya--> <Bisa diperbaiki?> --Ya--> [Rapikan ulang] --+
        |                              |                                      |
       Tidak                          Tidak --> [Pisahkan untuk leleh ulang]  |
        |                                                                     |
        |        (kembali ke pemeriksaan "Retak atau warna beda?") <----------+
        v
[Hitung isi per kemasan sesuai kartu pesanan]
        |
        v
<Jumlah cocok?> --Tidak--> [Lengkapi, hitung ulang]
        |
       Ya
        v
[Kemas, beri label, taruh di rak kirim]
        |
        v
(Selesai)
```

Jalur pengulangan adalah "rapikan ulang" yang kembali ke pemeriksaan. Jalur "lengkapi, hitung ulang" juga kembali ke pemeriksaan jumlah.

## Bagian C: Kasus

**11.** Contoh:

| Supplier | Input | Process | Output | Customer |
|---|---|---|---|---|
| Pelanggan | Pesanan dan alamat (informasi) | 1. Terima pesanan | Daftar belanja dan jadwal | Pemasak |
| Pasar | Bahan segar | 2. Belanja | Bahan siap olah | Pemasak |
| Toko kemasan | Kotak dan alat makan | 3. Masak | Makanan | Pengemas |
| Penyedia gas | Gas | 4. Kemas | Nasi kotak | Pelanggan |
| Kurir | Jasa antar | 5. Antar | Sisa bahan, sampah kemasan (tidak diinginkan) | Tempat sampah atau pengolah |

**12.** Contoh:

| No | Klien | Koordinator | Pengembang | Penguji |
|---|---|---|---|---|
| 1 | Minta perubahan | | | |
| 2 | | Catat, klarifikasi, perkirakan | | |
| 3 | Setujui | | | |
| 4 | | Tugaskan | Kerjakan | |
| 5 | | | | Uji; bila gagal kembali ke pengembang |
| 6 | Cek di lingkungan uji | Minta persetujuan rilis | | |
| 7 | | | Rilis | Cek sesudah rilis |

Serah terima paling berisiko biasanya Klien ke Koordinator dan persetujuan klien: kalau lisan atau lewat obrolan pribadi, cakupan bisa diperdebatkan. Perbaikan yang diuji: persetujuan tertulis pada satu tiket. Jawaban lain boleh bila alasannya jelas.

**13.** Tulis kedua versi: "menurut Pemilik: warna selalu dicek" dan "diamati: 1 dari 3 batch dicek", beri tanda titik mutu dan pertanyaan terbuka. Amati lebih banyak batch sebelum menyimpulkan. Bicarakan sebagai rasa ingin tahu: "Aku lihat dua batch langsung dituang. Apa yang membuat Bapak yakin warnanya sudah pas?" Bisa jadi ada tanda lain atau pewarna sudah ditimbang tetap. Jangan menulis "tidak disiplin".

## Catatan untuk Pertanyaan Studi Kasus 4.17

Perbaikan dengan tambahan kerja paling kecil dan penutupan risiko paling banyak adalah buku pesanan yang diisi sebelum konfirmasi, dengan kolom cek bahan. Ia menutup pesanan yang hanya diingat, stok yang tidak dicek, dan tanggal yang tidak jelas. Buku itu bisa berhenti dipakai kalau tempatnya jauh, kolomnya terlalu banyak, atau pemilik tetap menyimpan pesanan di kepala. Pencegahannya: letakkan di dekat telepon, batasi lima kolom, lihat bersama setiap pagi, dan tunjuk satu orang penanggung jawab beserta penggantinya.

## Panduan Menilai Tugas Lapangan

| Aspek | Ciri jawaban kuat |
|---|---|
| Batas dan tujuan | Pemicu, akhir, dan tujuan peta jelas |
| SIPOC | Masukan informasi ada, persyaratan terukur atau bisa diamati |
| Swimlane | Lajur per peran, serah terima ditandai |
| Flowchart | Semua keputusan punya jalur yang berujung |
| Verifikasi | Walkthrough dilakukan, koreksi pelaku tercatat |
| Keamanan informasi | Takaran dan pemasok tidak terbuka |
