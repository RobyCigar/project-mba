# Kunci Bab 2

## Bagian A: Konsep

**A1.** Saling lepas: tidak bisa terjadi bersamaan, misalnya satu pesanan berstatus "tepat waktu" atau "terlambat". Saling bebas: mengetahui yang satu tidak mengubah peluang yang lain, misalnya (dengan anggapan) lilin retak dan pelanggan membayar lewat tempo. Dua kejadian saling lepas dengan peluang di atas nol tidak mungkin bebas.

**A2.** Syaratnya terbalik. Yang diketahui P(lilin hias | komplain), sedangkan yang disimpulkan menyangkut P(komplain | lilin hias). Dibutuhkan jumlah lilin hias yang terjual dan jumlah komplainnya, dibandingkan dengan tiap produk lain. Kalau lilin hias memang paling banyak terjual, wajar ia paling banyak dikomplain.

**A3.** Ketika kondisi berubah (cetakan, pemasok, orang, musim), ketika data sangat sedikit, ketika definisi atau cara mencatat berubah, atau ketika data lama tidak mencakup kejadian jarang.

**A4.** Karena alarm palsu dihitung dari kelompok negatif yang jumlahnya jauh lebih besar. Kalau base rate rendah, false positive rate yang kecil pun menghasilkan alarm palsu lebih banyak daripada alarm benar.

**A5.** Regresi ke rata-rata (bulan terburuk cenderung diikuti bulan lebih baik), musim atau hari raya, satu pesanan besar, perubahan harga, atau variasi acak pada volume kecil. Bandingkan dengan bulan yang sama tahun lalu dan lihat beberapa bulan.

## Bagian B: Hitungan

**B1.**

```
P(A atau B) = 0,3 + 0,2 - 0,08 = 0,42
P(A | B) = 0,08 / 0,2 = 0,40
P(B | A) = 0,08 / 0,3 = 0,267
P(A) x P(B) = 0,06, berbeda dari 0,08 -> tidak bebas
```

**B2.**

| | Terlambat | Tepat | Total |
|---|---|---|---|
| Grosir | 30 | 170 | 200 |
| Eceran | 24 | 276 | 300 |
| Total | 54 | 446 | 500 |

P(terlambat) = 54/500 = 10,8%. P(terlambat | grosir) = 30/200 = 15%. P(grosir | terlambat) = 30/54 = 55,6%.

**B3.**

```
P(bermasalah) = 0,5 x 0,01 + 0,3 x 0,03 + 0,2 x 0,05
              = 0,005 + 0,009 + 0,010 = 0,024
P(X | bermasalah) = 0,005 / 0,024 = 20,8%
P(Y | bermasalah) = 0,009 / 0,024 = 37,5%
P(Z | bermasalah) = 0,010 / 0,024 = 41,7%
```

Z memasok paling sedikit tetapi paling banyak menyumbang batch bermasalah.

**B4.** Dari 10.000 konten: 200 melanggar, 190 ditandai. 9.800 tidak melanggar, 490 salah ditandai. P(melanggar | ditandai) = 190 / 680 = 27,9%.

**B5.** P(tidak ada cacat) = 0,95 pangkat 10 = 0,599. P(setidaknya satu cacat) = 1 - 0,599 = 0,401.

## Bagian C: Kasus

**C1.** Kalau tiap batch bebas dengan peluang gagal 10%, batch berikutnya tetap 10%. Keyakinan "pasti gagal" adalah gambler's fallacy. Mengecilkan batch bisa saja keputusan yang sah dengan alasan lain (membatasi kerugian per kegagalan), tetapi bukan dengan alasan ini. Lima batch bagus memberi informasi kalau tingkat kegagalannya sendiri belum pasti atau sudah berubah: rangkaian bagus sedikit menggeser keyakinan bahwa tingkat kegagalan lebih rendah, bukan lebih tinggi. Kalau kegagalan datang dari keausan alat yang menumpuk, batch tidak bebas dan risiko bisa naik, tetapi itu harus ditunjukkan oleh mekanisme dan data, misalnya catatan perawatan. Lima batch adalah bukti yang lemah: dengan peluang gagal 10%, lima keberhasilan beruntun terjadi sekitar 59% dari waktu.

**C2.** Dari 10.000 transaksi: 50 curang, 49 ditandai. 9.950 wajar, 199 salah ditandai.

```
P(curang | ditandai) = 49 / (49 + 199) = 49 / 248 = 19,8%
```

Sekitar empat dari lima tanda adalah alarm palsu. Usulan proses: tanda memicu pemeriksaan, bukan penolakan otomatis; verifikasi tambahan yang ringan bagi pelanggan; pemeriksaan manusia untuk nilai besar; jalur banding; catat hasil tiap tanda untuk mengukur kinerja nyata; minta vendor menunjukkan sensitivity dan false positive rate terpisah, diuji pada data sendiri. Klaim "akurasi" saja tidak cukup: sistem yang tidak pernah menandai apa pun akurat 99,5%. Untuk produk, harga, dan ketentuan pemrosesan data vendor, cek yang terbaru.

## Panduan Menilai Tugas Lapangan

| Aspek | Yang dinilai baik |
|---|---|
| Pilihan hasil dan faktor | Definisi jelas, bisa ditindaklanjuti |
| Tebakan awal | Ditulis sebelum menghitung |
| Tabel | Total baris dan kolom cocok, minimal 50 kejadian |
| Peluang | Marjinal dan kedua arah bersyarat dibedakan dengan benar |
| Refleksi | Menyebut penjelasan lain dan data pembeda, tidak langsung menyimpulkan sebab |

Selisih yang kecil pada data sedikit jangan diperlakukan sebagai temuan. Simpan untuk diuji di bab 5.
