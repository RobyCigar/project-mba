# Kunci Bab 2

> Semua angka adalah angka ilustrasi. Untuk soal konsep dan kasus, yang dinilai adalah alasan dan kepekaan terhadap orang yang terlibat.

## Bagian A: Konsep

**1.** Eksplisit bisa dinyatakan dan dipindahkan tanpa pemiliknya; tacit melekat pada orang dan pengalaman. Disebut rentang karena banyak pengetahuan bisa sebagian ditulis, atau bisa ditulis setelah diamati dan diukur.

**2.** Contoh "mengapa": alasan urutan warna tertentu. Contoh "kapan": menyesuaikan cara kerja saat bahan dari kiriman berbeda. Keduanya jarang dipakai dan jarang diucapkan, sehingga orang lain hanya meniru langkah normal.

**3.** Socialization: programmer baru berpasangan coding dengan senior. Externalization: senior menulis alasan sebuah keputusan arsitektur. Combination: catatan insiden dan panduan deploy digabung menjadi runbook. Internalization: anggota berlatih memakai runbook sampai lancar.

**4.** Kunci ditentukan oleh apa yang hanya ada padanya, bukan jabatan. Contohnya satu-satunya orang yang bisa memperbaiki alat pemanas.

**5.** Tiga dari: mengerjakan sendiri lebih cepat; tidak sadar itu pengetahuan; rasa dihargai dan aman; takut dibawa pesaing; belum pernah ada kejadian.

**6.** Usaha kecil tidak mengalami rata-rata. Kejadian yang jarang bisa menghabiskan kas atau pelanggan. Peluangnya juga tebakan. Lihat juga dampak kasus buruk dan kerugian non-uang.

**7.** Pengetahuan menjadi mudah disalin. Kelola dengan tingkat akses, salinan cadangan, aturan memotret atau menyalin, dan bila perlu nasihat hukum (cek aturan terbaru), tanpa mencurigai karyawan.

## Bagian B: Hitungan

### B1

(a) Sebelum: kasus buruk = 900.000 × 30 = **Rp 27.000.000**; per tahun = 15% × 27.000.000 = **Rp 4.050.000**. Sesudah: kasus buruk = 900.000 × 8 = **Rp 7.200.000**; per tahun = **Rp 1.080.000**.

(b) Penurunan = **Rp 2.970.000** per tahun, lebih besar dari biaya Rp 2.000.000. Secara perkiraan sudah balik dalam tahun pertama, dan manfaatnya berlanjut selama kemampuan itu dipelihara.

(c) Penurunan dampak = 27.000.000 - 7.200.000 = 19.800.000. Peluang impas = 2.000.000 / 19.800.000 = **sekitar 10,1%** untuk satu tahun. Kalau manfaatnya bertahan beberapa tahun, peluang impasnya lebih rendah.

### B2

P = 3 × 5 × 4 = **60**. Q = 4 × 5 × 1 = **20**. R = 5 × 3 × 3 = **45**. S = 2 × 2 × 1 = **4**. Urutan skor: P, R, Q, S.

Urutan pengerjaan tidak harus sama. R menyangkut keselamatan sehingga didahulukan. Q mudah dan berdampak besar, jadi bisa diselesaikan segera. Urutan yang masuk akal: R dan Q lebih dulu, P dimulai bersamaan karena butuh waktu lama, S belakangan.

### B3

Tidak ada orang lain berkode U atau B pada: **meracik warna**, **pesan bahan ke supplier**, **menyetel dan merawat alat panas**, dan **menagih pelanggan tempo**. Menilai siap tuang punya cadangan (Karyawan A berkode B), tetapi belum tertulis.

Dua minggu pertama: tulis kontak dan syarat supplier serta daftar piutang (cepat); tetapkan wewenang cadangan; pasang aturan bahwa alat panas hanya dijalankan orang yang sudah terlatih, lalu mulai pendampingan; timbang dan catat takaran warna setiap kali diracik dan simpan contoh fisik.

### B4

Eksplisit: berat pewarna per berat bahan, urutan campur, contoh padat acuan, foto di pencahayaan tetap, kiriman bahan. Latihan: menilai warna saat cair terhadap hasil padat, dan mengoreksi bila menyimpang. Uji: orang lain membuat batch kecil tanpa dibantu, hasil dibandingkan dengan contoh acuan oleh penilai yang tidak tahu siapa pembuatnya, beberapa kali berturut-turut.

### B5

Contoh: "semua menunggu Pak Hasan sebelum menuang" dengan pertanyaan "tadi Bapak melihat apa sebelum bilang sudah siap?"; "hasil berbeda saat karyawan B bertugas" dengan pertanyaan "kemarin urutan campurnya bagaimana?"; "harga pelanggan lama tidak tertulis" dengan pertanyaan "waktu Toko X pesan bulan lalu, harganya dihitung dari mana?". Pertanyaan yang baik menunjuk kejadian, tidak menyalahkan, dan tidak bisa dijawab hanya dengan ya atau tidak.

## Bagian C: Kasus

### C1

Jawaban yang baik: mengakui kekhawatiran Bu Ani sebagai wajar; membingkai tujuan sebagai menjaga usahanya; mulai dari hal tidak sensitif (supplier, jadwal, pengemasan); resep utama dicatat hanya oleh anak dan disimpan terbatas dengan cadangan; pekerjaan bisa dibagi sehingga karyawan tidak memegang seluruh resep, misalnya bumbu dasar ditimbang terpisah, dengan sadar bahwa ini juga bisa membuat orang kunci baru; anak belajar langsung; uji buat tanpa Bu Ani; perjanjian kerahasiaan bila perlu (cek aturan terbaru). Jangan memaksa atau diam-diam merekam.

### C2

Contoh rencana:

| Minggu | Kegiatan |
| --- | --- |
| 1 | Inventaris layanan, akun, tanggal perpanjangan, prosedur deploy dan pemulihan; skor risiko |
| 2 | Pemegang server mengajari satu orang cadangan; runbook ditulis oleh cadangan dan dikoreksi |
| 3 | Uji: cadangan melakukan deploy dan pemulihan cadangan data di lingkungan uji tanpa bantuan |
| 4 | Perbaiki temuan; akses lewat pengelola kata sandi bersama; sepakati kapan pemegang boleh dihubungi dan siapa yang memutuskan |

Tambahan yang baik: menunda perubahan besar selama cuti, dan mempertahankan kebiasaan ini setelah cuti.

## Tugas Lapangan: Rubrik Singkat

| Aspek | Bobot | Yang dicari |
| --- | --- | --- |
| Inventaris | 25 | Lengkap, termasuk luar produksi dan keadaan langka |
| Matriks | 25 | Kode berdasarkan bukti, dugaan ditandai |
| Prioritas | 25 | Skor wajar, keselamatan didahulukan |
| Tindakan | 15 | Penanggung jawab dan tanggal |
| Kepekaan dan refleksi | 10 | Menghormati pemegang ilmu, rahasia dijaga |
