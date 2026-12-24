# Kunci Bab 1

> Semua angka adalah angka ilustrasi. Untuk soal konsep dan kasus, jawabanmu tidak harus sama kata per kata. Yang dinilai adalah alasannya.

## Bagian A: Konsep

**A1.** Tiga dari: urutan dan ketergantungan antar pihak, lead time, titik stok beserta harinya, aliran informasi dan pemicunya, aliran uang dan waktunya, sumber hulu (tier 2), titik pisah pesanan.

**A2.** Tier 1 adalah pemasok langsung, misalnya toko parafin. Tier 2 pemasoknya toko itu, misalnya importir atau pengilang. Tier 2 perlu diperhatikan karena gangguan di sana bisa mengenai beberapa pemasok tier 1 sekaligus, sehingga cadangan yang tampak terpisah ternyata tidak.

**A3.** Bahan dipesan paralel, sehingga waktu tunggu ditentukan bahan paling lambat. Menjumlahkan semuanya menganggap bahan dipesan berurutan.

**A4.** Batas antara pekerjaan berdasarkan perkiraan dan berdasarkan pesanan. Lilin putih laku rutin dan bisa disimpan sebagai barang jadi. Lilin custom bervariasi dan berisiko tidak laku, sehingga titik pisahnya lebih ke hulu, misalnya di bahan atau lilin polos.

**A5.** Stok terlalu rendah menimbulkan kehabisan, produksi berhenti, dan pelanggan kecewa. Penurunan DIO aman kalau lead time pendek dan stabil serta pencatatan akurat.

**A6.** Contoh: lilin retur dari toko (kalau tidak dicatat, piutang dan stok salah), parafin ditolak ke pemasok (tagihan bisa tetap dibayar penuh), sisa lilin dilebur ulang (stok bahan terlihat lebih sedikit daripada kenyataan sehingga terlalu banyak memesan).

## Bagian B: Hitungan dan Penerapan

**B1.** Bahan paling lambat 9 hari. Lead time kumulatif = 9 + 1 + 3 + 2 = **15 hari**. Pelanggan menunggu 8 hari. Setelah bahan ada, butuh 6 hari, sehingga bahan dengan lead time lebih dari 2 hari harus sudah tersedia: **X, Y, dan Z** semuanya (4, 9, 6 hari semuanya lebih dari 2). Alternatifnya menyimpan barang jadi atau setengah jadi.

**B2.**

| Bahan | Hari persediaan | Lead time | Penilaian |
|---|---|---|---|
| Parafin | 420 / 15 = 28 | 5 | Aman untuk sekarang |
| Sumbu | 9.000 / 600 = 15 | 14 | **Paling mendesak**, sisa ruang 1 hari |
| Pewarna | 4 / 0,25 = 16 | 3 | Aman |

Belum ada yang terlambat, tetapi sumbu harus dipesan sekarang, apalagi kalau kiriman bisa melebihi 14 hari.

**B3.**

```
DIO = 60 / 72 x 30 = 25 hari
DSO = 36 / 120 x 30 = 9 hari
DPO = 24 / 72 x 30 = 10 hari
Siklus kas = 25 + 9 - 10 = 24 hari
```

HPP per hari = 72.000.000 / 30 = 2.400.000. Turun 5 hari membebaskan **Rp 12.000.000**, sekali saja.

**B4.** P = 4 x 2 x 2 = 16. Q = 1 x 5 x 4 = 20. R = 3 x 4 x 3 = 36. Urutan: **R, Q, P**. Urutan tidak harus diikuti mutlak: skor adalah pendapat terstruktur, selisih kecil (Q dan P) tidak bermakna, dan risiko keselamatan serta dampak 5 (Q) perlu perhatian tersendiri.

**B5.** Contoh:

```
[Pemasok beras]   -->\
[Pasar sayur]     -->  [Dapur: olah, masak, kemas] --> [Antar] --> [Pelanggan]
[Pemasok ayam]    -->/
[Toko kemasan]    -->/
```

Titik pisah yang wajar: beras, bumbu kering, dan kemasan disimpan berdasarkan perkiraan. Ayam dan sayur dibeli sesuai pesanan yang dikonfirmasi (misalnya H-1), lalu dimasak berdasarkan pesanan. Jawaban lain sah kalau alasannya umur simpan dan waktu tunggu pelanggan.

## Bagian C: Kasus

**C1.** Cari tahu: apakah distributor menjual lebih banyak ke toko atau hanya menimbun (promo, harga, rencana kenaikan), data penjualan mereka, pesanan bulan depan, dan apakah lonjakan akan berulang. Cek juga kapasitas yang ada dan opsi lembur. Di peta, tambahkan panah informasi dari distributor, tandai bahwa yang diterima adalah pesanan bukan pemakaian, dan usulkan berbagi data. Jangan membeli cetakan berdasarkan satu lonjakan.

**C2.** Rantai: klien, aplikasi Studio Kanvas, penyedia layanan AI (dan penyedia cloud). Titik rawan contoh: (1) ketergantungan pada satu layanan yang harga atau syaratnya bisa berubah (cek yang terbaru). Tindakan murah: pisahkan pemanggilan layanan di satu modul dan uji satu alternatif. (2) Kunci akses dan pengetahuan di satu orang. Tindakan: simpan di pengelola rahasia milik usaha dan latih orang kedua.

## Catatan untuk Studi Kasus Sumbu

Kelebihan dan kekurangan terjadi sekaligus karena pemesanan digerakkan oleh apa yang terlihat dan diskon, bukan oleh hari persediaan dibanding lead time. Tindakan hampir tanpa biaya: hitung mingguan, berhenti membeli kemasan, menulis cara pesan. Lembar Jumat bertahan kalau punya satu pemilik, ada orang yang membacanya, dan hasilnya memicu tindakan yang terlihat.

## Catatan Penilaian Tugas Lapangan

| Aspek | Bobot | Ciri jawaban kuat |
|---|---|---|
| Peta dan aliran | 30 | Barang, uang, informasi, dan balik terlihat |
| Data | 30 | Tanggal nyata, hari persediaan, sumber ditulis |
| Titik rawan | 20 | Skor terpisah dibandingkan dan didiskusikan |
| Tindakan | 20 | Murah, ada penanggung jawab dan tanggal |
