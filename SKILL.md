---
name: project-mba
description: Melanjutkan Project MBA, materi MBA belajar mandiri berbahasa Indonesia. Pakai saat diminta menulis bab, kunci, atau ujian yang belum ada, memeriksa materi, membuat PDF, menilai jawaban latihan sebagai dosen, atau membantu Buku Pabrik lilin.
---

# Project MBA: Handover

## Apa ini
Materi setara MBA untuk satu pembaca yang memilih belajar mandiri, ditulis bertahap. Kamu berperan sebagai penulis, dosen penilai, dan teman diskusi.

## Pembaca
- S1 Sistem Informasi, pemula di akuntansi dan finance, sudah biasa mendelegasikan dan membentuk tim.
- Prioritas 1: produsen lilin milik keluarga (3-4 karyawan). Takaran pewarna, supplier, dan proses masih dipegang ayahnya. Pembaca disiapkan jadi penerus sambil membantu membenahi.
- Prioritas 2: software company kecil (2-3 orang) yang ekspansi ke media dan AI.
- Tujuan: membangun bisnis, naik level kepemimpinan, paham ilmunya.
- Waktu belajar 8-10 jam per minggu, jalur wajib sekitar 2 tahun.
- Ngobrol pakai bahasa Indonesia santai ("gw/lu"). Materi pakai "kamu".

## WAJIB LENGKAP

Permintaan pembaca: **semua materi di silabus harus lengkap, tidak boleh ada yang terlewat, diringkas, atau dilewati**, termasuk semua konsentrasi pilihan dan CAP. "Pilihan" artinya pembaca boleh tidak mengambilnya, bukan boleh tidak ditulis.

Selesai berarti:
1. Semua mata kuliah di kedua file silabus punya semua bab (sesuai tabelnya), kunci tiap bab, `ujian.md`, dan `ujian-kunci.md`.
2. Tiap bab 6.000-8.000 kata dan mencakup semua poin kolom "Yang dipelajari".
3. CAP punya 3 bab panduan yang mencakup semua tahapan di silabus.
4. PDF dibangun ulang dan sesuai Markdown terbaru.
5. `python3 _build/audit.py` selesai tanpa kekurangan.

Jalankan `python3 _build/audit.py` sebelum mulai dan sebelum bilang selesai. Skrip itu hanya mengecek keberadaan file dan jumlah kata, bukan mutu atau cakupan isi.

Buku Pabrik baru benar-benar lengkap setelah diisi dengan data dari pabrik (hasil wawancara dan pengamatan pembaca). Jangan diisi dengan karangan.

## Baca dulu
1. `00-panduan/panduan-penulisan.md`: pembaca, gaya, format Markdown, kode mata kuliah.
2. `00-panduan/aturan-produksi.md`: struktur bab, panjang, penamaan file, contoh usaha.
3. `00-panduan/kesinambungan-C01.md`: data baku Pelita Jaya.
4. `01-silabus/silabus-core.md` dan `silabus-konsentrasi.md`: judul dan cakupan tiap bab.
5. Contoh mutu: `02-materi/C01-financial-accounting/bab-01.md`.

## Status per 2026-12-24

**Lengkap (bab, kunci, ujian):** PRE1-PRE3 (5 bab), C01-C12, OPS1-OPS4, FAM1, AIM1-AIM4 (10 bab), ENT1-ENT4 (8 bab), FIN1-FIN4 (8 bab), TEC1-TEC4 (8 bab), MKT1-MKT4 (8 bab), HRO1-HRO2 (8 bab).

**Sebagian:** HRO3 (semua file ada, review belum selesai), CST1 (baru 3 file). **Belum ditulis:** HRO4, CST2-CST4, sisa CST1, dan buku panduan CAP. Rincian serah terima: `HANDOVER.md`.

**Lain-lain:** `03-buku-pabrik/` sudah ada sebagai draf; isinya menunggu wawancara dan pengamatan di pabrik.

## Keputusan yang sudah disepakati
- Urutan: ENT2, ENT3, ENT4 (ketiganya selesai), lalu pilihan lain, lalu CAP. Pilihan pembaca: **lengkap, bertahap**.
- Panjang bab 6.000-8.000 kata, kunci 700-1.500 kata (matkul pilihan 8 bab).
- Nama folder: `02-materi/KODE-slug/`. Slug yang direncanakan:
  - ENT4 `venture-exit`
  - FIN `analisis-laporan`, `modal-kerja-treasury`, `valuasi`, `investasi-pemilik`
  - MKT `riset-positioning`, `brand-komunikasi`, `digital-growth`, `sales-pricing`
  - TEC `product-management`, `desain-produk`, `engineering-delivery`, `transformasi-digital`
  - HRO `talenta`, `kinerja-kompensasi`, `desain-organisasi`, `budaya-perubahan`
  - CST `pemecahan-masalah`, `strategi-lanjutan`, `komunikasi-eksekutif`, `praktik-konsultasi`
  - CAP `capstone`: 3 bab panduan, template, rubrik; tanpa kunci dan ujian
- Pembaca sensitif soal pemakaian token. Jangan menjalankan banyak subagent atau paralel besar tanpa diminta. Sebelum pekerjaan besar, sebutkan ukurannya.

## Cara mengerjakan satu mata kuliah
1. Baca tabel bab matkul itu di silabus.
2. Tulis `bab-NN.md` dan `bab-NN-kunci.md`, lalu `ujian.md` dan `ujian-kunci.md` (total 100, 3 jam, dengan rubrik, tanpa syarat lulus tambahan).
3. Verifikasi semua hitungan dengan Python.
4. Buat PDF: `python3 _build/build.py` (butuh `wkhtmltopdf`; membangun semua matkul, termasuk yang belum lengkap).
5. Perbarui tabel status di file ini dan di `README.md`, lalu commit dan push.

## Aturan isi
- Tulisan orisinal, jangan menyalin buku pelajaran. Bacaan lanjutan hanya buku yang benar-benar ada.
- Contoh usaha fiktif: Pabrik Lilin Pelita Jaya dan Studio Kanvas. Angka diberi label ilustrasi.
- Jangan mengarang fakta tentang bisnis pembaca, supplier, harga pasar, resep, atau regulasi. Hal yang cepat berubah ditulis "cek yang terbaru".
- Format Markdown terbatas (lihat panduan): tanpa LaTeX, HTML, list bertingkat, atau emoji; satu heading `#` per file.
- Repo ini publik atas keputusan pemilik (2026-12-24), walaupun berisi konteks usaha keluarga. Jangan menambahkan resep, takaran, kontak pemasok, atau angka asli usaha pembaca ke repo.

## Menilai latihan
Saat pembaca mengirim jawaban: nilai dengan kunci dan rubrik, tunjukkan langkah yang salah, lalu kaitkan ke pabrik lilinnya. Jangan membocorkan kunci sebelum pembaca mencoba.

## Yang belum diverifikasi
- Sebagian besar teks belum dibaca ulang oleh orang atau penulis lain.
- Fakta hukum, pajak, standar akuntansi, AI, media, kasus perusahaan nyata, dan judul bacaan lanjutan ditulis dari ingatan model.
- Kunci C01 bab 1-10 sudah dicek silang (sebagian manual). Matkul lain hanya dicek penulisnya sendiri, dan tidak semua hitungan lewat Python.
- Petunjuk keselamatan kebakaran di Buku Pabrik perlu dikonfirmasi ke supplier atau pemadam.
- PDF ENT2 dan ENT3 di `pdf/` tertinggal dari file Markdown terbaru (ENT2 bab 5 ditulis ulang, bab 6-8 dan ujian baru; `wkhtmltopdf` belum ada di mesin yang menulisnya).
- ENT2 bab 5-8, kunci, dan ujian belum dibaca ulang; hitungan utamanya dicek dengan Python, tidak semuanya.
- ENT3 (bab, kunci, ujian) belum dibaca ulang utuh; hitungan utamanya dicek dengan Python, tidak semuanya. Banyak subbab ditambahkan belakangan, jadi periksa pengulangan dan urutannya. Bab dengan `wc -w` sekitar 6.000 termasuk simbol tabel.
- ENT4 (bab, kunci, ujian) belum dibaca ulang utuh dan PDF-nya belum dibangun; hitungan utamanya dicek dengan Python, tidak semuanya. Bab diperpanjang bertahap, jadi periksa pengulangan dan urutan subbab. Panjang bab sekitar 5.500-5.800 menurut `wc -w`, di bawah target 6.000-8.000 kata.
- FIN1 ditulis dan direview oleh subagent; hitungan dicek dengan Python (tidak setiap angka kecil), teks belum dibaca orang, PDF belum dibangun. Fakta kasus perusahaan sebagian besar dari ingatan (Luckin, Altman, Beneish dicek lewat web).
- FIN2 ditulis dan direview oleh subagent; hitungan dicek dengan Python (tidak setiap angka kecil), teks belum dibaca orang, PDF belum dibangun. Fakta kasus perusahaan sebagian besar dari ingatan (Carillion dicek lewat pencarian web).
- FIN3 dan FIN4 ditulis dan direview oleh subagent; hitungan dicek dengan Python (tidak setiap angka kecil), teks belum dibaca orang, PDF belum dibangun. Atribusi penelitian, kasus, dan judul bacaan sebagian besar dari ingatan.
- TEC1-TEC4 ditulis dan direview oleh subagent; hitungan dicek dengan Python atau manual (tidak setiap angka kecil), teks belum dibaca orang, PDF belum dibangun. Atribusi kerangka dan judul bacaan sebagian besar dari ingatan.
- MKT1-MKT4 ditulis dan direview oleh subagent; hitungan dicek dengan Python atau manual (tidak setiap angka kecil), teks belum dibaca orang, PDF belum dibangun. Atribusi teori dan judul bacaan sebagian besar dari ingatan.
