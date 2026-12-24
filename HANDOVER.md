# Serah terima pekerjaan (per 2026-12-24)

Baca `SKILL.md` dulu (aturan proyek), lalu file ini. Branch kerja: `materi/ent2-lengkap`. `main` belum diubah.

## Sebelum push
Aturan proyek: repo harus private (berisi konteks usaha keluarga). Per 2026-12-24 `github.com/robyCigar/project-mba` terbaca **publik**, sehingga branch kerja sengaja belum di-push. Cek visibilitasnya dulu.

## Status
| Bagian | Status |
|---|---|
| PRE, C01-C12, OPS, FAM1, AIM, ENT, FIN, TEC, MKT, HRO1, HRO2 | Lengkap dan di-commit |
| HRO3 desain organisasi | 8 bab, kunci, ujian ada dan lolos cek struktur. Review dihentikan di tengah jalan |
| CST1 pemecahan masalah | Hanya bab-03, kunci bab-03, dan bab-05 (belum direview, bisa belum final) |
| HRO4, CST2, CST3, CST4, CAP | Belum ditulis |

## Langkah berikutnya
1. HRO3: review bab 1-4 dan 5-8 (`_build/brief-agen/review.md`). Sebagian file mungkin sudah diedit sebagian. Hitungan bab 1-2 belum dicek dengan Python. Ujiannya disusun dari judul subbab dan rangkuman saja.
2. CST1: baca bab-03 dan bab-05 yang sudah ada, lalu tulis kunci bab-05 dan bab 1, 2, 4, 6, 7, 8 beserta kunci, ujian, dan review.
3. HRO4, CST2-CST4: brief ada di `_build/brief-agen/`.
4. CAP: folder `02-materi/CAP-capstone/`, 3 bab panduan, template, rubrik, tanpa kunci dan ujian. Sumber: bagian Capstone di `01-silabus/silabus-konsentrasi.md`.
5. Audit akhir (`_build/audit.py`), perbarui `SKILL.md` dan `README.md`, commit.

## Cara kerja yang dipakai
Per matkul: 4 agent penulis (2 bab per agent), lalu 1 agent ujian dan 2 agent reviewer (4 bab per agent), lalu `python _build/cek_matkul.py 02-materi/FOLDER` dan satu commit. Pemakaian token kira-kira 1,1 juta per matkul; pembaca sensitif soal pemakaian, jadi sebutkan ukurannya sebelum mulai.

## Contoh usaha (jaga konsisten)
Pelita Jaya: Pak Hasan (pemilik), Dina (anak, administrasi), Bu Tini, Pak Joko, Wati. C08 dan beberapa bab HRO2 juga memakai Mbak Rini, dan C08 memakai Mas Dedi. Studio Kanvas: Raka (product manager, pemegang rilis), Bayu (pengembang), Sinta (desain/konten).

## Belum diverifikasi
- Belum ada orang yang membaca materi baru. PDF belum dibangun (butuh `wkhtmltopdf`).
- Judul bacaan, atribusi teori, dan kasus perusahaan sebagian besar dari ingatan model.
- Hukum, pajak, aturan platform hanya ditandai "cek aturan terbaru".
- Sebagian review mengecek angka secara manual; rujukan antar mata kuliah umumnya hanya dicocokkan lewat judul.
