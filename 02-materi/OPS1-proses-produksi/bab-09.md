# Bab 9. Master Data Supplier dan Bahan

> OPS1 Proses Produksi dan Dokumentasi Pengetahuan. Bab ini memindahkan pengetahuan tentang "beli apa, dari siapa, seperti apa, berapa lama, berapa harganya" dari kepala dan riwayat chat ke data yang bisa dipakai orang lain. Semua angka, nama supplier, dan data pabrik di bab ini adalah **angka ilustrasi** atau fiktif.

## Tujuan Belajar

Setelah menyelesaikan bab ini, kamu diharapkan bisa:

1. Membedakan master data dari data transaksi, dan menjelaskan mengapa pemisahan itu penting.
2. Merancang struktur sederhana untuk data bahan, supplier, hubungan bahan dengan supplier, dan riwayat harga.
3. Menulis spesifikasi pembelian yang bisa dipakai orang lain untuk memesan dan menerima barang dengan benar.
4. Mencatat dan merangkum lead time secara jujur, termasuk kejadian terburuk.
5. Membandingkan harga antar supplier dalam satuan yang sama, termasuk ongkos sampai di tempat.
6. Menilai bahan mana yang paling berisiko dan menyiapkan supplier cadangan yang benar-benar siap dipakai.
7. Menjaga data tetap benar setelah proyek pengumpulan selesai.

Ukuran keberhasilan bab ini sederhana. Seandainya besok ayahmu tidak bisa dihubungi selama dua minggu, apakah kamu atau karyawan yang ditunjuk bisa memesan bahan yang tepat, dari orang yang tepat, pada waktu yang masih sempat?

## Cara Belajar Bab Ini

Sediakan 8 sampai 10 jam. Baca 9.1 sampai 9.5 lebih dulu, lalu buat tabel kosong di spreadsheet. Isi dengan tiga bahan saja, sambil membaca sisanya. Jangan mencoba memasukkan semua bahan di hari pertama. Tiga baris yang lengkap dan benar jauh lebih berguna daripada lima puluh baris yang separuhnya kosong.

Latar belakangmu di Sistem Informasi adalah keuntungan di bab ini. Kamu sudah mengenal gagasan tabel, kunci, dan relasi. Godaannya juga datang dari situ: ingin membangun aplikasi. Tahan dulu. Aplikasi yang bagus di atas data yang belum dipahami hanya akan menyimpan kesalahan dengan lebih rapi. Mulai dari spreadsheet, dan urusan sistem informasi pabrik dibahas di OPS4 bab 6.

## 9.1 Pengetahuan yang Sering Disangka Sudah Tercatat

Banyak pemilik usaha merasa data supplier sudah aman karena "nomornya ada di HP" dan "notanya disimpan". Coba uji dengan pertanyaan berikut.

- Dari empat nomor bernama "Parafin" di kontak telepon, mana yang masih aktif dan mana yang sudah tidak dipakai?
- Kalau memesan lewat chat, apa yang harus disebut supaya yang dikirim bukan jenis yang salah?
- Biasanya berapa hari dari pesan sampai barang tiba? Pernah paling lama berapa?
- Harga terakhir itu sudah termasuk ongkos kirim atau belum?
- Kalau supplier utama tidak punya stok, siapa yang dihubungi, dan apakah bahannya sudah pernah dicoba?

Informasi untuk menjawabnya mungkin memang ada, tetapi tersebar di tiga tempat: di perangkat pribadi, di tumpukan nota, dan di ingatan. Bagian terakhir biasanya yang paling berharga. Ayahmu mungkin tahu bahwa bahan dari satu toko bagus kecuali kiriman pada bulan tertentu, bahwa satu pemasok hanya bisa dihubungi lewat anaknya, atau bahwa satu jenis pewarna dengan nama dagang sama ternyata berbeda hasilnya. Hal semacam itu tidak pernah muncul di nota.

Ini pengetahuan tacit dan risiko orang kunci seperti yang dibahas di bab 2, dalam bentuk yang akibatnya langsung terasa. Resep yang sempurna (bab 5) tidak ada gunanya kalau tidak ada yang tahu cara mendapatkan bahannya. SOP yang rapi (bab 6) akan berhenti di langkah pertama kalau wadahnya kosong.

Ada juga sisi yang lebih halus. Hubungan dengan supplier sering bersifat pribadi. Kelonggaran bayar, prioritas saat barang langka, atau pemberitahuan lebih awal soal kenaikan harga diberikan kepada orang, bukan kepada nama usaha. Data bisa dipindahkan ke tabel. Kepercayaan harus dipindahkan lewat perkenalan, kehadiran, dan waktu. Bab ini mengurus yang pertama sambil memberi tempat untuk yang kedua.

## 9.2 Master Data dan Data Transaksi

**Master data** adalah data tentang hal-hal pokok yang relatif jarang berubah dan dipakai berulang kali: bahan, supplier, produk, pelanggan. **Data transaksi** adalah catatan kejadian yang terus bertambah: pesanan ke supplier, barang diterima, pembayaran.

| Aspek | Master data | Data transaksi |
| --- | --- | --- |
| Contoh | Nama bahan, satuan, spesifikasi, nomor kontak supplier | Pesanan tanggal 8, 200 kg, diterima tanggal 11 |
| Frekuensi berubah | Sesekali | Setiap kejadian menambah baris |
| Cara memperbarui | Diubah, dengan catatan perubahan | Ditambah, baris lama tidak diubah |
| Kalau salah | Salah berulang di semua transaksi | Salah pada satu kejadian |

Baris terakhir adalah alasan mengapa master data perlu dijaga lebih ketat. Kalau satuan pewarna tercatat "kg" padahal seharusnya "gram", setiap hitungan yang memakainya ikut salah.

Pemisahan ini juga mencegah kebiasaan yang sangat umum di spreadsheet usaha kecil, yaitu mengetik ulang nama supplier dan nama bahan di setiap baris pembelian. Hasilnya "Toko Maju", "TK Maju", "Maju Jaya", dan "pak Maju" yang sebenarnya satu. Total pembelian per supplier tidak bisa dihitung, dan tidak ada yang tahu nomor mana yang benar.

Jalan keluarnya adalah memberi setiap bahan dan setiap supplier satu **kode** tetap, lalu memakai kode itu di catatan transaksi.

## 9.3 Empat Tabel yang Cukup

Untuk usaha dengan 3 sampai 4 karyawan, empat tabel sudah memadai. Di spreadsheet, masing-masing menjadi satu lembar.

```
BAHAN            (kode_bahan, nama, satuan_dasar, spesifikasi, kritikalitas, status)
SUPPLIER         (kode_supplier, nama, kontak, cara_pesan, termin_bayar, catatan)
BAHAN_SUPPLIER   (kode_bahan, kode_supplier, nama_di_supplier, kemasan_beli,
                  minimum_order, lead_time_biasa, peran, tanggal_uji)
RIWAYAT_HARGA    (tanggal, kode_bahan, kode_supplier, jumlah, harga, ongkos, sumber)
```

Mengapa hubungan bahan dengan supplier dibuat terpisah? Karena hubungannya banyak ke banyak. Satu supplier bisa menjual parafin, sumbu, dan pewarna. Satu bahan bisa dibeli dari dua atau tiga supplier, dengan nama dagang, ukuran kemasan, dan lead time yang berbeda. Kalau semuanya dijejalkan ke tabel BAHAN, kamu akan membuat kolom "supplier 1", "supplier 2", "supplier 3", lalu kebingungan saat harus mencatat harga masing-masing.

Peran di tabel BAHAN_SUPPLIER cukup tiga nilai: utama, cadangan teruji, dan calon. Perbedaannya dijelaskan di 9.9.

### Contoh isi (fiktif)

| Kode bahan | Nama | Satuan dasar | Kritikalitas |
| --- | --- | --- | --- |
| BHN-001 | Parafin padat untuk lilin cetak | kg | Tinggi |
| BHN-002 | Sumbu katun ukuran sedang | meter | Tinggi |
| BHN-003 | Pewarna lilin merah | gram | Tinggi |
| BHN-004 | Kardus isi 24 batang | lembar | Sedang |
| BHN-005 | Plastik pembungkus | lembar | Rendah |

| Kode bahan | Kode supplier | Kemasan beli | Minimum pesan | Lead time biasa | Peran |
| --- | --- | --- | --- | --- | --- |
| BHN-001 | SUP-01 | Karton 25 kg | 200 kg | 3 hari | Utama |
| BHN-001 | SUP-02 | Karton 25 kg | 500 kg | 5 hari | Cadangan teruji |
| BHN-001 | SUP-03 | Karton 20 kg | 100 kg | Belum tahu | Calon |

Tulisan "Belum tahu" di baris terakhir sengaja dibiarkan. Sel yang jujur kosong lebih baik daripada angka tebakan yang kelihatan resmi. Beri tanda yang membedakan "belum dicari" dari "tidak berlaku".

## 9.4 Kode, Nama, dan Satuan

### Kode

Kode yang baik pendek, tetap, dan tidak bermakna terlalu banyak. Godaan membuat kode seperti PAR-MAJU-25KG-2027 akan menyulitkan begitu supplier atau kemasannya berganti. Nomor urut dengan awalan jenis sudah cukup. Sekali dipakai, kode tidak dipakai ulang untuk barang lain, walaupun barang lama sudah berhenti dibeli. Ubah statusnya menjadi nonaktif.

Tempelkan kode pada tempat fisiknya. Rak, ember, dan karung diberi label berisi kode, nama sehari-hari, dan satuan. Ini menghubungkan data dengan barang, dan membantu orang baru yang belum bisa membedakan dua serbuk berwarna mirip.

### Nama sehari-hari

Di pabrik, orang mungkin menyebut bahan dengan julukan: "yang merah tua", "sumbu nomor dua", "lilin putih Surabaya". Jangan hapus julukan itu. Buat kolom "nama sehari-hari" di tabel BAHAN, dan nama resmi di supplier di tabel BAHAN_SUPPLIER. Data yang tidak memakai bahasa orang lapangan akan diabaikan.

Hati-hati dengan julukan yang menyesatkan. "Lilin putih Surabaya" bisa jadi sudah lama dibeli dari kota lain. Tanyakan sebelum menyimpulkan.

### Satuan

Setiap bahan punya satu **satuan dasar** untuk pencatatan dan resep, dan mungkin beberapa **satuan beli**. Faktor konversinya ditulis, bukan diingat.

| Bahan | Satuan beli | Satuan dasar | Konversi |
| --- | --- | --- | --- |
| Parafin | Karton | kg | 1 karton = 25 kg |
| Sumbu | Gulung | meter | 1 gulung = 100 m |
| Pewarna | Botol | gram | 1 botol = 100 g |
| Kardus | Ikat | lembar | 1 ikat = 50 lembar |

Konversi harus diverifikasi, bukan disalin dari label saja. Timbang satu karton. Ukur satu gulung sekali. Kalau isi nyatanya berbeda dari yang tertulis, itu informasi penting.

Perhatikan juga satuan "kira-kira": satu sendok, satu tutup botol, satu genggam. Di bab 5 takaran seperti itu diubah menjadi berat. Di data bahan, satuan dasar harus sama dengan yang dipakai di resep, supaya kebutuhan bahan bisa dihitung tanpa terjemahan.

## 9.5 Daftar Kontak yang Bisa Dipakai Orang Lain

Daftar kontak bukan sekadar nama dan nomor. Orang yang belum pernah memesan perlu tahu cara melakukannya.

| Isian | Contoh (fiktif) |
| --- | --- |
| Kode dan nama usaha | SUP-01, Toko Bahan Sinar Terang |
| Orang yang dihubungi | Bu Lina (pemilik), Andi (gudang) |
| Saluran pesan | Chat ke nomor usaha; telepon untuk yang mendesak |
| Jam yang efektif | Pagi sebelum truk berangkat |
| Format pesanan | Nama barang, jumlah karton, tanggal dibutuhkan, alamat |
| Konfirmasi | Pesanan dianggap masuk kalau sudah dibalas dengan total harga |
| Termin bayar | Tunai untuk pesanan kecil; tempo 14 hari untuk pesanan rutin |
| Cara klaim | Foto label dan isi, lapor pada hari barang diterima |
| Catatan hubungan | Sudah lama kenal Pak Hasan; kunjungan setahun sekali dihargai |

Baris "Konfirmasi" sering terlewat, padahal banyak pesanan gagal karena pesan sudah dikirim tetapi tidak pernah dibaca.

### Contoh pesan baku

```
Halo Bu Lina, ini [nama] dari Pelita Jaya.
Pesan: parafin [nama dagang], [jumlah] karton @25 kg.
Dibutuhkan paling lambat: [hari, tanggal].
Mohon konfirmasi harga total, ongkos kirim, dan perkiraan tiba.
```

Pesan baku mengurangi ketergantungan pada siapa yang mengetik. Ia juga membuat jawaban supplier lebih mudah dicatat ke tabel riwayat.

### Catatan hubungan dan batasnya

Catatan hubungan membantu penerus bersikap tepat. Namun tulislah hal yang pantas dibaca oleh orangnya sendiri. "Lebih nyaman ditelepon daripada dikirimi chat panjang" itu berguna. Gosip tentang keluarganya tidak. Data kontak adalah data pribadi. Simpan seperlunya, batasi aksesnya, dan cek aturan terbaru soal pelindungan data pribadi.

## 9.6 Spesifikasi Bahan

**Spesifikasi pembelian** adalah uraian tertulis tentang ciri yang harus dipenuhi bahan supaya bisa dipakai. Tanpa spesifikasi, "bahan yang benar" berarti "bahan yang biasa", dan hanya orang lama yang tahu seperti apa yang biasa.

### Apa yang ditulis

1. Nama dan fungsi: untuk dipakai di produk atau resep yang mana.
2. Ciri yang bisa diperiksa saat diterima: bentuk, warna, kebersihan, kondisi kemasan, berat bersih.
3. Data teknis dari supplier kalau ada, disalin apa adanya beserta sumbernya. Untuk parafin, supplier mungkin mencantumkan titik leleh atau kadar minyak. Kalau kamu tidak tahu nilai yang tepat, minta dokumennya dan catat. Jangan mengisinya dari tebakan atau dari forum internet.
4. Dokumen keselamatan: minta lembar data keselamatan (safety data sheet, sering disingkat SDS) untuk bahan yang punya risiko, lalu simpan di tempat yang mudah dijangkau. Pemakaiannya dibahas di bab 8. Kewajiban dokumen untuk penjual bisa berbeda dan berubah, jadi cek aturan terbaru.
5. Syarat penyimpanan: jauh dari sumber panas, tertutup, tidak lembap, sesuai petunjuk supplier.
6. Tanda penolakan: kondisi yang membuat barang tidak diterima.

### Kartu spesifikasi satu halaman

| Isian | Contoh BHN-001 (fiktif, angka ilustrasi) |
| --- | --- |
| Nama | Parafin padat untuk lilin cetak, nama dagang "A-Putih" |
| Dipakai untuk | Semua lilin batang standar |
| Bentuk | Lempeng putih, tidak berbintik |
| Kemasan | Karton utuh, plastik dalam tidak sobek |
| Berat | 25 kg per karton, selisih lebih dari 0,5 kg dilaporkan |
| Dokumen | Salinan lembar data keselamatan tersimpan di map K3 |
| Tolak bila | Basah, tercemar, nama dagang beda tanpa pemberitahuan |
| Bila ragu | Pisahkan, beri label "tahan", tanya Pak Hasan sebelum dipakai |

### Ciri yang hanya diketahui lewat pemakaian

Sebagian mutu bahan baru kelihatan setelah dipakai: hasil retak, warna tidak rata, asap lebih banyak. Ayahmu mungkin mengenali tandanya lebih awal, misalnya dari bunyi lempeng saat dipecah atau dari baunya. Tanyakan seperti di bab 3: "Waktu Bapak curiga bahan ini beda, apa yang pertama kali terlihat?" Catat jawabannya sebagai "tanda menurut pengalaman", terpisah dari data teknis. Kalau kelak bisa diubah menjadi ukuran, itu pekerjaan OPS2.

### Penerimaan barang

Spesifikasi hanya berguna kalau dipakai saat barang datang. Buat checklist pendek yang diisi oleh penerima.

- Cocokkan nama dagang dan jumlah dengan pesanan.
- Periksa kemasan.
- Timbang minimal satu kemasan.
- Tulis tanggal terima di label.
- Catat lot atau nomor produksi supplier kalau ada.
- Pisahkan yang meragukan.

Nomor lot dan tanggal terima menyambung ke kartu batch di bab 1. Saat ada lilin bermasalah, kamu bisa menelusuri bahan dari kiriman mana yang dipakai.

## 9.7 Lead Time

**Lead time pembelian** adalah waktu dari keputusan memesan sampai bahan siap dipakai. Perhatikan dua ujungnya. Ia mulai saat ada yang memutuskan perlu memesan, bukan saat pesan terkirim. Ia berakhir saat bahan sudah diterima dan diperiksa, bukan saat truk berangkat.

```
Lead time total = waktu sampai pesan dikirim
                + waktu konfirmasi supplier
                + waktu penyiapan dan pengiriman
                + waktu terima dan periksa
```

Sering ada kejutan di komponen pertama. Barang tinggal sedikit sejak Senin, tetapi baru dipesan Kamis karena menunggu pemilik sempat mengecek. Tiga hari itu bagian dari lead time dan sepenuhnya ada di kendalimu.

### Catat kejadian nyata

Jawaban "biasanya tiga hari" adalah titik awal yang baik, tetapi ingatan cenderung melupakan kejadian yang tidak menyakitkan dan membesar-besarkan yang menyakitkan. Mulai catat dua tanggal untuk setiap pesanan: tanggal pesan dan tanggal siap dipakai.

Contoh angka ilustrasi terpisah untuk sepuluh pesanan parafin ke SUP-01, dalam hari: 3, 4, 3, 7, 3, 4, 3, 9, 3, 4.

```
Rata-rata      = 43 / 10 = 4,3 hari
Median         = (3 + 4) / 2 = 3,5 hari
Terlama        = 9 hari
Tepat <= 4 hari = 8 dari 10 = 80%
```

Kalau kamu merencanakan dengan "tiga hari", separuh pesananmu akan datang lebih lambat dari rencana, karena hanya lima dari sepuluh pesanan yang tiba dalam tiga hari. Kalau merencanakan dengan sembilan hari, kamu menyimpan banyak bahan untuk berjaga. Pilihan di antaranya bergantung pada seberapa mahal akibat kehabisan dibanding biaya menyimpan. Perhitungan kapan memesan dan berapa stok cadangan adalah materi OPS3 bab 4. Tugas bab ini hanya memastikan datanya ada.

Jangan membuang angka 7 dan 9 sebagai "kejadian luar biasa". Tulis sebabnya. Mungkin libur panjang, supplier menunggu kiriman sendiri, atau jalan tergenang. Sebab yang berulang bisa diantisipasi di kalender.

### Kalender supplier

Buat satu daftar periode ketika lead time biasanya memanjang: libur hari raya, akhir tahun, musim hujan di jalur pengiriman, atau jadwal tutup supplier. Tanyakan langsung kepada supplier sebulan atau dua bulan sebelumnya. Musim ramai lilin, kalau ada di usahamu, bisa bertepatan dengan periode ketika pengiriman paling lambat. Periksa dari catatan pesananmu sendiri.

## 9.8 Harga Historis

Harga historis menjawab tiga pertanyaan: berapa biasanya, apakah penawaran hari ini wajar dibanding sebelumnya, dan seberapa cepat biaya bahan bergerak.

### Catat per kejadian, jangan ditimpa

Kesalahan yang paling sering adalah satu kolom "harga" yang diperbarui setiap kali membeli. Riwayatnya hilang. Gunakan tabel RIWAYAT_HARGA, satu baris untuk satu pembelian atau satu penawaran, dan tandai mana yang benar-benar dibeli.

| Tanggal | Bahan | Supplier | Jumlah | Harga per kg | Jenis |
| --- | --- | --- | --- | --- | --- |
| 5 Jan | BHN-001 | SUP-01 | 200 kg | Rp 23.000 | Pembelian |
| 9 Mar | BHN-001 | SUP-01 | 300 kg | Rp 24.000 | Pembelian |
| 2 Jun | BHN-001 | SUP-02 | 500 kg | Rp 23.000 | Penawaran |
| 7 Sep | BHN-001 | SUP-01 | 100 kg | Rp 26.000 | Pembelian |

Semua angka di tabel ini ilustrasi dan bukan harga pasar. Untuk harga yang berlaku sekarang, cek yang terbaru ke supplier.

Dari tiga pembelian, rata-rata tertimbangnya adalah:

```
(200 x 23.000 + 300 x 24.000 + 100 x 26.000) / 600
= 14.400.000 / 600
= Rp 24.000 per kg
```

Rata-rata tertimbang lebih jujur daripada rata-rata tiga harga, karena pembelian 300 kg memang lebih berpengaruh daripada 100 kg. Untuk menilai penawaran hari ini, bandingkan dengan harga pembelian terakhir juga, bukan hanya rata-rata. Penilaian persediaan untuk pembukuan punya aturannya sendiri dan dibahas di akuntansi, bukan di sini.

### Harga sampai di tempat

**Landed cost** adalah seluruh biaya untuk membuat bahan tiba dan siap dipakai: harga barang, ongkos kirim, bongkar, dan bila relevan biaya lain yang melekat pada pembelian itu.

Contoh angka ilustrasi terpisah, pesanan 200 kg.

| Komponen | SUP-A | SUP-B |
| --- | --- | --- |
| Harga per kg | Rp 24.000 | Rp 23.000 |
| Ongkos kirim per pengiriman | Rp 150.000 | Rp 400.000 |
| Ongkos kirim per kg | Rp 750 | Rp 2.000 |
| Landed cost per kg | Rp 24.750 | Rp 25.000 |

SUP-B terlihat lebih murah Rp 1.000 per kg, tetapi ternyata lebih mahal Rp 250 setelah sampai. Perbandingan berubah kalau jumlah pesanannya berubah, karena ongkos tetap dibagi ke kilogram yang lebih banyak. Pada 500 kg dengan ongkos per pengiriman yang sama (kalau memang sama, tanyakan), SUP-A menjadi Rp 24.300 dan SUP-B Rp 23.800.

Sekarang tambahkan mutu. Kalau dari pengalaman 3% bahan SUP-B tidak terpakai karena kotor atau rusak, biaya per kg yang terpakai pada pesanan 200 kg adalah:

```
25.000 / (1 - 0,03) = Rp 25.773 per kg terpakai
```

### Harga per satuan yang sama

Pewarna botol 100 g seharga Rp 18.000 setara Rp 180.000 per kg. Kemasan 1 kg seharga Rp 150.000 lebih murah per gram. Namun kalau pemakaianmu hanya 200 g setahun, membeli 1 kg berarti mengunci uang di bahan untuk lima tahun, dengan risiko mutunya turun sebelum habis. Harga per satuan adalah satu masukan, bukan keputusan.

### Dari harga bahan ke biaya produk

Data harga menjadi berguna saat disambungkan ke resep. Misalkan satu batang memakai 200 g parafin (angka ilustrasi). Pada Rp 24.000 per kg, biaya parafin per batang adalah Rp 4.800. Kalau harga naik 10% menjadi Rp 26.400, biayanya Rp 5.280, atau bertambah Rp 480 per batang. Pada pesanan 5.000 batang, selisihnya Rp 2.400.000. Angka seperti ini membantu memutuskan berapa lama sebuah penawaran harga kepada pelanggan boleh berlaku. Perhitungan biaya per batch secara lengkap ada di OPS4 bab 1.

## 9.9 Supplier Cadangan

### Tentukan bahan yang kritis

Tidak semua bahan perlu cadangan yang dipersiapkan sungguh-sungguh. Nilai dengan dua pertanyaan: kalau bahan ini tidak ada, apa yang berhenti? Seberapa sulit mencari penggantinya dengan cepat?

| | Pengganti mudah | Pengganti sulit |
| --- | --- | --- |
| Produksi berhenti | Sedang: daftar alternatif | Tinggi: cadangan harus teruji |
| Produksi tetap jalan | Rendah: cukup satu catatan | Sedang: pantau dan siapkan stok |

Plastik pembungkus polos mungkin bisa dibeli di banyak tempat. Pewarna dengan hasil warna tertentu yang diminta pelanggan tetap bisa jadi jauh lebih sulit diganti, walaupun nilai belinya kecil. Kritikalitas tidak sama dengan besarnya uang.

### Tiga tingkat kesiapan

1. **Calon**: namanya diketahui, belum pernah dicoba.
2. **Cadangan teruji**: sampelnya sudah dipakai dalam batch percobaan, hasilnya diterima, harga dan lead time diketahui.
3. **Cadangan aktif**: sesekali diberi pesanan supaya hubungan dan datanya tetap hidup.

Daftar berisi nomor yang belum pernah dihubungi sering memberi rasa aman yang palsu. Di hari supplier utama kosong, kamu baru tahu minimum pesanannya terlalu besar atau bahannya berbeda.

### Menguji bahan dari calon

1. Minta sampel dan dokumen yang tersedia.
2. Buat batch percobaan kecil dengan resep yang sama, satu hal saja yang berubah, yaitu sumber bahan.
3. Beri nomor batch khusus dan tandai hasilnya supaya tidak tercampur dengan barang jual.
4. Bandingkan dengan batch dari bahan biasa: rupa, warna, retak, dan perilaku lain yang menurut ayahmu penting. Uji nyala dilakukan sesuai prosedur aman, tidak ditinggal tanpa pengawasan.
5. Catat tanggal uji, hasil, penilai, dan keputusannya.
6. Kalau perlu penyesuaian takaran atau suhu, buat versi resep tersendiri (bab 5), jangan mengandalkan ingatan.

Jangan menguji bahan baru pertama kali pada pesanan pelanggan. Merancang percobaan yang lebih ketat adalah materi OPS2 bab 8.

### Satu atau dua supplier

Membagi pembelian menurunkan ketergantungan, tetapi bisa mengurangi daya tawar, menambah urusan, dan menambah variasi mutu. Pembahasan strateginya, termasuk scorecard, ada di OPS3 bab 7 dan negosiasinya di OPS3 bab 8. Di tahap ini targetmu lebih sederhana: untuk setiap bahan kritis, ada minimal satu jalan lain yang sudah dicoba.

Alternatif tidak selalu berupa supplier lain. Bisa juga stok penyangga, bahan pengganti yang sudah diuji, atau kesepakatan dengan supplier utama untuk memberi tahu lebih awal. Tulis rencananya di kolom catatan.

## 9.10 Mengumpulkan Data dari Ayahmu dan dari Bukti

Sumber datamu ada empat: nota dan bukti transfer, riwayat chat, label di kemasan yang ada di gudang, dan ingatan orang. Mulailah dari tiga yang pertama. Selain lebih cepat, kamu datang ke percakapan membawa sesuatu yang konkret.

Daripada bertanya, "Pak, supplier kita siapa saja?", tunjukkan draf: "Dari nota setahun ini saya menemukan lima nama. Yang masih dipakai mana? Ada yang belum tercatat?" Orang lebih mudah mengoreksi daripada menyusun dari nol.

Pertanyaan yang biasanya membuka pengetahuan tersembunyi:

- "Pernah tidak kehabisan bahan? Waktu itu Bapak cari ke mana?"
- "Ada supplier yang dulu dipakai lalu berhenti? Kenapa?"
- "Kalau barang datang dan Bapak tidak suka, apa yang membuat Bapak tahu?"
- "Ada yang hanya mau melayani kalau Bapak sendiri yang telepon?"

Pertanyaan terakhir menunjukkan hubungan yang perlu dipindahkan. Rencanakan perkenalan: ikut saat kunjungan, ikut dalam telepon, lalu kamu yang memesan dengan ayahmu mendampingi, sebelum akhirnya sendiri.

Ada kemungkinan ayahmu enggan membuka harga atau nama tertentu. Alasannya bisa macam-macam, termasuk janji kepada supplier atau kekhawatiran data menyebar. Hormati, jelaskan siapa yang akan bisa membaca, dan tawarkan pembagian akses. Membangun kepercayaan di sini juga bagian dari transisi kepemimpinan, yang dibahas lebih luas di FAM1.

## 9.11 Menjaga Data Tetap Benar

Data master membusuk. Nomor berganti, supplier tutup, kemasan berubah. Tanpa aturan pemeliharaan, tabelmu akan kembali tidak dipercaya, lalu orang kembali bertanya ke satu kepala.

### Siapa pemilik data

Tunjuk satu orang sebagai pemilik data yang berwenang mengubah tabel BAHAN dan SUPPLIER. Orang lain boleh mengusulkan. Penerima barang boleh menambah baris transaksi. Ini bukan soal birokrasi, melainkan supaya tidak ada dua versi kebenaran.

### Aturan perubahan

- Setiap perubahan spesifikasi ditulis tanggal, isi, alasan, dan penyetuju.
- Data lama tidak dihapus. Supplier yang berhenti dipakai diberi status nonaktif dengan alasannya.
- Satu berkas induk. Salinan cetak di gudang diberi tanggal, dan diganti saat induknya berubah.

### Jadwal tinjau

| Kegiatan | Frekuensi usulan | Lama |
| --- | --- | --- |
| Catat harga dan tanggal terima | Setiap pembelian | Beberapa menit |
| Periksa data bahan kritis dan lead time | Bulanan | 30 menit |
| Hubungi supplier cadangan, perbarui harga | Tiap tiga bulan | 1 jam |
| Tinjau seluruh tabel dan akses | Tahunan | Setengah hari |

Frekuensinya usulan. Sesuaikan dengan seberapa sering usahamu membeli.

### Ukuran kesehatan data

Dua ukuran sederhana sudah cukup.

```
Kelengkapan = sel wajib yang terisi / seluruh sel wajib
Cakupan cadangan = bahan kritis dengan cadangan teruji / seluruh bahan kritis
```

Misalnya 12 bahan dengan 8 isian wajib berarti 96 sel. Kalau 60 terisi, kelengkapannya 62,5%. Kalau dari 5 bahan kritis hanya 1 punya cadangan teruji, cakupannya 20%. Angka kedua biasanya lebih mendesak daripada yang pertama.

Kelengkapan tidak sama dengan kebenaran. Sesekali minta orang lain memakai data itu untuk menyusun pesanan, lalu lihat di mana ia tersendat.

### Akses, kerahasiaan, dan cadangan data

Daftar supplier beserta harga adalah aset usaha. Atur siapa yang bisa melihat harga, siapa yang cukup melihat kontak dan cara pesan. Simpan di akun milik usaha, bukan akun pribadi satu orang. Aktifkan verifikasi dua langkah. Buat salinan berkala, dan pastikan salinan cetak berisi kontak penting tersedia kalau listrik atau internet mati.

## 9.12 Penerapan di Usaha Software dan Media

Studio Kanvas, usaha software fiktif, tidak membeli parafin, tetapi punya ketergantungan yang bentuknya sama: penyedia server, domain, layanan pembayaran, API model AI, pustaka berbayar, dan freelancer desain.

| Unsur di pabrik | Padanan di Studio Kanvas |
| --- | --- |
| Bahan | Layanan atau komponen yang dipakai produk |
| Spesifikasi | Versi, batas pemakaian, format data |
| Lead time | Waktu pendaftaran, verifikasi, atau migrasi |
| Harga historis | Tagihan per bulan dan perubahan paket |
| Supplier cadangan | Penyedia kedua atau rencana pindah yang sudah diuji |

Yang paling sering luput adalah kepemilikan akun. Domain terdaftar atas email pribadi pendiri, kartu pembayaran milik satu orang, dan kunci akses tersimpan di laptop satu developer. Catat pemilik akun, penagihan, dan tanggal perpanjangan. Kunci rahasia disimpan di pengelola kata sandi, bukan di tabel.

Harga dan ketentuan layanan AI khususnya berubah cepat. Model bisa diganti atau dihentikan. Cek yang terbaru sebelum menghitung margin, dan simpan tanggal pengecekan di sebelah setiap angka.

## 9.13 Contoh Terpandu: Dari Tumpukan Nota Menjadi Data

Contoh ini fiktif, angkanya ilustrasi. Dina meminjam satu kotak nota Pelita Jaya dan punya waktu dua sore.

### Sore pertama: menyalin apa adanya

Ia membuat satu lembar bernama "mentah" dan menyalin setiap nota persis seperti tertulis. Ia belum merapikan nama. Kalau nota tidak menyebut satuan, kolom satuan diberi tanda tanya.

| Tanggal | Tulisan di nota | Jumlah | Total | Catatan |
| --- | --- | --- | --- | --- |
| 5 Jan | "Parafin, TK Terang" | 8 dus | Rp 4.600.000 | Ongkir tidak disebut |
| 9 Mar | "lilin bahan, Sinar T." | 12 dus | Rp 7.200.000 | Ongkir tidak disebut |
| 14 Mar | "merah 2" | 2 | Rp 36.000 | Toko tidak tertulis |

Lembar mentah disimpan sebagai jejak. Kalau nanti ada keraguan, ia bisa kembali ke bunyi aslinya.

### Sore kedua: menyamakan dan memberi kode

"TK Terang" dan "Sinar T." diduga satu toko. Dugaan itu ditandai, lalu dikonfirmasi ke Pak Hasan sebelum digabung. Dus ternyata berisi 25 kg, dibuktikan dengan menimbang satu dus di gudang. Nota 5 Januari menjadi 200 kg dengan harga Rp 23.000 per kg, dan nota 9 Maret menjadi 300 kg dengan Rp 24.000 per kg.

"merah 2" tidak bisa ditafsirkan sendiri. Pak Hasan menjelaskan itu dua botol pewarna merah ukuran 100 g dari kios di pasar. Kios itu masuk tabel SUPPLIER dengan kontak yang masih kosong.

### Hasil dan sisa pekerjaan

Dari puluhan nota, Dina mendapat beberapa bahan, beberapa supplier, dan daftar pertanyaan. Daftar pertanyaan itu sama pentingnya dengan tabelnya. Ia mengurutkannya menurut kritikalitas bahan, lalu membawa lima teratas ke ayahnya pada waktu yang santai.

Urutan kerja ini layak ditiru: salin mentah, samakan nama, beri kode, ubah satuan, konfirmasi, baru pakai. Kalau kamu merapikan sambil menyalin, tebakanmu akan menyatu dengan bukti dan sulit dipisahkan lagi.

### Menandai keyakinan

Tambahkan satu kolom "sumber" pada isian penting.

| Tanda | Arti |
| --- | --- |
| N | Dari nota atau bukti tertulis |
| U | Diukur atau ditimbang sendiri |
| L | Keterangan lisan, belum diperiksa |
| S | Dari dokumen supplier |

Isian bertanda L bukan isian buruk. Ia hanya menunggu pembuktian pada pesanan atau penerimaan berikutnya.

## 9.14 Dari Data ke Pemakaian Sehari-hari

Data yang hanya dibuka saat proyek akan basi. Sambungkan ke tiga kejadian rutin.

1. **Saat memesan.** Orang yang memesan membuka tabel, memakai pesan baku, dan menulis tanggal pesan.
2. **Saat menerima.** Penerima membuka kartu spesifikasi, mengisi checklist, dan menulis tanggal siap pakai serta harga.
3. **Saat menerima pesanan besar dari pelanggan.** Sebelum menjanjikan tanggal, hitung kebutuhan bahan dari resep, lihat stok, lalu lihat lead time.

Butir ketiga menunjukkan gunanya seluruh bab. Misalkan pesanan pelanggan butuh 255 kg parafin, stok 90 kg, dan lead time terburuk yang pernah tercatat 9 hari. Kalau tanggal kirim tinggal 6 hari, kamu tahu sejak awal bahwa janji itu bergantung pada kiriman yang tidak selalu secepat harapan. Kamu bisa menelepon supplier sebelum mengiyakan, memakai cadangan teruji, atau menawarkan kirim bertahap.

Keluarannya bukan kepastian, melainkan keputusan yang diambil dengan mata terbuka.

## 9.15 Pertanyaan yang Sering Muncul

**Bagaimana kalau supplier tidak punya dokumen teknis sama sekali?** Catat bahwa dokumennya tidak tersedia dan tanggal kamu memintanya. Andalkan ciri yang bisa diperiksa dan uji batch. Untuk bahan yang berisiko, pertimbangkan supplier yang bisa memberi informasi keselamatan.

**Apakah semua pembelian eceran perlu dicatat?** Untuk bahan yang masuk ke produk, ya, karena tanpa itu harga dan ketertelusuran putus. Cukup tanggal, bahan, jumlah, total, dan tempat beli. Pakai satu kode supplier untuk pembelian eceran kalau tokonya berganti-ganti, dengan nama toko di catatan.

**Bagaimana kalau harga hanya disepakati lisan?** Balas dengan pesan singkat yang merangkum kesepakatan dan minta dikonfirmasi. Selain menjadi data, ini mengurangi salah paham saat menagih.

**Kapan spreadsheet tidak cukup lagi?** Tandanya antara lain beberapa orang perlu mengisi bersamaan, baris sering tidak sengaja tertimpa, atau menggabungkan data pembelian dan stok memakan waktu lama. Sebelum pindah, pastikan kode dan satuan sudah bersih, karena data itulah yang akan dibawa ke sistem baru.

## Studi Kasus: Karton yang Tidak Datang

Semua isi kasus ini fiktif dan angkanya ilustrasi.

Pelita Jaya punya pesanan 1.200 batang lilin 200 g untuk dikirim dalam sepuluh hari. Stok parafin 90 kg. Pak Hasan sedang di luar kota karena urusan keluarga, sulit dihubungi. Dina membuka kontak "Parafin" di ponsel usaha dan menemukan tiga nomor.

Kebutuhan bahan kasarnya, tanpa menghitung susut dan cacat, adalah 1.200 dikali 0,2 kg, yaitu 240 kg. Dengan cadangan 6% untuk cacat, jumlah yang harus dituang adalah 1.200 dibagi 0,94, sekitar 1.277 batang, atau kurang lebih 255 kg. Dengan stok 90 kg, kekurangannya sekitar 165 kg. Karena dijual per karton 25 kg, ia perlu minimal 7 karton, yaitu 175 kg.

Nomor pertama tidak aktif. Nomor kedua menjawab, tetapi minimum pesanannya 500 kg. Nomor ketiga adalah toko yang benar, namun Dina tidak tahu nama dagang parafinnya. Penjaga toko bertanya, "Yang biasa atau yang keras?" Dina menebak "yang biasa".

Ia juga menemukan nota lama yang menunjukkan harga, tetapi tidak tahu apakah sudah termasuk ongkos kirim. Barang tiba pada hari keempat. Karyawan senior memeriksa satu lempeng dan berkata rasanya lain dari biasa, tetapi tidak yakin.

Setelah Pak Hasan pulang, Dina tidak memulai dengan menyalahkan siapa pun. Ia menyusun daftar apa saja yang tidak ia ketahui selama tiga hari itu, lalu menunjukkannya kepada ayahnya. Daftar itu menjadi agenda pengisian data: nomor yang aktif, nama dagang, minimum pesan, lead time, cara mengenali bahan yang benar, dan cadangan. Pak Hasan menambahkan bahwa ada satu toko kecil yang bisa memberi 3 sampai 4 karton dalam sehari kalau mendesak, dengan harga lebih tinggi. Toko itu tidak ada di ponsel mana pun.

**Pertanyaan diskusi.** Data mana yang paling mengurangi risiko kalau hanya punya waktu dua jam untuk mengisinya? Apa yang harus Dina lakukan dengan bahan yang "rasanya lain" sebelum dipakai untuk pesanan? Bagaimana memperkenalkan Dina kepada toko kecil itu?

## Kesalahan Umum

- **Menganggap kontak telepon sebagai data supplier.** Nomor tanpa cara pesan, nama dagang, dan syarat tidak cukup bagi orang baru.
- **Menimpa harga lama.** Riwayat hilang dan kenaikan tidak terlihat.
- **Membandingkan harga barang saja.** Ongkos kirim, minimum pesan, dan bahan tak terpakai bisa membalik urutan.
- **Mengisi spesifikasi dari tebakan.** Angka teknis yang dikarang lebih berbahaya daripada kolom kosong.
- **Mencatat lead time ideal.** Yang dibutuhkan adalah apa yang benar-benar terjadi, termasuk yang buruk.
- **Punya cadangan di atas kertas.** Belum pernah diuji berarti masih calon.
- **Satu orang satu-satunya yang bisa membuka berkas.** Ketergantungan hanya berpindah tempat.
- **Terlalu cepat membuat aplikasi.** Rapikan kode, satuan, dan kebiasaan mengisi lebih dulu.

## Rangkuman

Master data berisi hal pokok yang dipakai berulang, sedangkan data transaksi mencatat kejadian. Untuk pabrik kecil, empat tabel cukup: bahan, supplier, hubungan bahan dengan supplier, dan riwayat harga. Kode tetap dan satuan dasar yang jelas mencegah data kembar dan salah hitung.

Daftar kontak harus memuat cara memesan, bukan hanya nomor. Spesifikasi menjelaskan ciri bahan yang bisa diperiksa, dilengkapi dokumen supplier dan tanda menurut pengalaman. Lead time diukur dari keputusan memesan sampai bahan siap dipakai, dicatat dari kejadian nyata. Harga disimpan per kejadian dan dibandingkan sebagai landed cost per satuan terpakai. Bahan kritis memerlukan cadangan yang sudah diuji. Semua itu dijaga oleh pemilik data, aturan perubahan, jadwal tinjau, dan akses yang tertib.

## Glosarium

- **Master data**: data pokok yang relatif stabil dan dipakai berulang.
- **Data transaksi**: catatan kejadian yang terus bertambah.
- **Satuan dasar**: satuan tunggal untuk pencatatan dan resep.
- **Spesifikasi pembelian**: ciri yang harus dipenuhi bahan agar diterima.
- **SDS**: lembar data keselamatan bahan dari pemasok.
- **Lead time pembelian**: waktu dari keputusan memesan sampai bahan siap dipakai.
- **Minimum order**: jumlah pesanan terkecil yang dilayani supplier.
- **Landed cost**: seluruh biaya sampai bahan tiba dan siap dipakai.
- **Bahan kritis**: bahan yang ketiadaannya menghentikan produksi atau sulit diganti.
- **Cadangan teruji**: supplier alternatif yang bahannya sudah dicoba dan diterima.
- **Lot**: kelompok produksi bahan dari supplier yang bisa ditelusuri.

## Soal Latihan

### A. Konsep

1. Apa beda master data dan data transaksi? Beri dua contoh masing-masing dari pembelian bahan lilin.
2. Mengapa hubungan bahan dan supplier sebaiknya dibuat sebagai tabel sendiri?
3. Sebutkan minimal empat hal yang harus ada di data supplier supaya orang baru bisa memesan.
4. Dari mana lead time mulai dan di mana berakhir? Mengapa hal itu penting?
5. Mengapa harga lama tidak boleh ditimpa?
6. Bedakan calon supplier, cadangan teruji, dan cadangan aktif.
7. Mengapa bahan dengan nilai beli kecil bisa tergolong kritis?
8. Data teknis apa yang sebaiknya dilakukan kalau kamu tidak tahu nilainya?

### B. Hitungan dan Penerapan

Semua angka ilustrasi terpisah.

**B1.** Pesanan sumbu 1.000 meter. Supplier P: Rp 900 per meter, ongkos kirim Rp 50.000. Supplier Q: Rp 850 per meter, ongkos kirim Rp 180.000. (a) Hitung landed cost per meter masing-masing. (b) Pada jumlah berapa meter keduanya sama mahal, dengan ongkos kirim tetap? (c) Kalau 4% sumbu Q tidak terpakai, berapa biaya Q per meter terpakai pada pesanan 5.000 meter?

**B2.** Delapan lead time pewarna dalam hari: 6, 5, 7, 6, 14, 5, 6, 7. Hitung rata-rata, median, terlama, dan persentase pesanan yang tiba dalam 7 hari. Angka mana yang akan kamu sampaikan kepada orang yang memesan, dan dengan penjelasan apa?

**B3.** Pembelian kardus: 500 lembar @Rp 2.000, 1.500 lembar @Rp 1.800, 1.000 lembar @Rp 2.200. Hitung harga rata-rata tertimbang dan persentase perubahan harga terakhir terhadap rata-rata itu.

**B4.** Satu batang lilin memakai 150 g parafin. Harga naik dari Rp 24.000 menjadi Rp 27.000 per kg. Berapa tambahan biaya bahan per batang dan untuk pesanan 4.000 batang?

**B5.** Ada 15 bahan, masing-masing 6 isian wajib, dan 63 isian sudah terisi. Enam bahan tergolong kritis, dua di antaranya punya cadangan teruji. Hitung kelengkapan dan cakupan cadangan, lalu tentukan prioritas kerjamu minggu depan.

### C. Kasus

**C1. "Lebih murah 8%."** Usaha lilin fiktif Cahaya Timur ditawari parafin 8% lebih murah oleh penjual baru, dengan minimum pesanan tiga kali jumlah biasa dan bayar di muka. Susun daftar yang harus diperiksa sebelum memutuskan, dan rancang urutan langkahnya.

**C2. "Itu rahasia Bapak."** Seorang pemilik usaha fiktif menolak anaknya mencatat harga dan nama supplier: "Nanti dibawa karyawan." Rancang cara menanggapi yang menghormati kekhawatiran itu sekaligus mengurangi risiko usaha.

## Tugas Lapangan: Master Data Versi Pertama

Sediakan 4 sampai 6 jam dalam dua minggu. Minta izin ayahmu lebih dulu dan sepakati siapa yang boleh melihat harga.

**Langkah 1.** Kumpulkan nota, riwayat pesanan, dan foto label dari gudang.

**Langkah 2.** Buat empat lembar sesuai 9.3. Isi semua bahan dengan kode, nama, dan satuan dasar.

**Langkah 3.** Pilih tiga bahan paling kritis. Lengkapi spesifikasi, kontak, cara pesan, lead time, dan harga.

**Langkah 4.** Tinjau bersama ayahmu dengan pertanyaan di 9.10. Tandai mana yang berasal dari bukti dan mana dari ingatan.

**Langkah 5.** Minta satu orang lain menyusun pesan pesanan hanya dari tabelmu, tanpa mengirimnya. Catat di mana ia bertanya.

**Langkah 6.** Tulis rencana cadangan untuk satu bahan kritis, lengkap dengan tanggal uji sampel.

Kirim struktur tabel dan temuanmu kepada Claude sebagai dosen. Samarkan nama, nomor telepon, dan harga asli sebelum mengirim.

## Bacaan Lanjutan

- Robert M. Monczka dkk., *Purchasing and Supply Chain Management*. Dasar pembelian dan pengelolaan supplier.
- F. Robert Jacobs dan Richard B. Chase, *Operations and Supply Chain Management*. Konteks lead time dan pengadaan.
- DAMA International, *DAMA-DMBOK: Data Management Body of Knowledge*. Bagian tentang master data dan kualitas data, untuk yang ingin mendalami.

Di bab terakhir, peta proses, resep, SOP, dan data supplier disatukan menjadi buku resep pabrik, lalu diuji apakah pengetahuannya benar-benar sudah pindah ke orang.
