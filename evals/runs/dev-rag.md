# Evaluasi: dev-rag

2026-12-07

- arm: rag
- retrieval: raw
- reps: 3
- berkas soal: questions.yaml, new_questions.yaml (40 soal)
- filter masa pajak: aktif
- mode: jawaban lengkap
- Biaya mencakup token model. Biaya embedding tidak dihitung.
- Judge: qwen/qwen3.8-flash

| Ukuran | Hasil | Target |
|---|---|---|
| Semua pasal wajib ada di lima hasil pertama | 60 dari 72 (83%) | ≥ 90% |
| Hitungan benar sampai rupiah | 27 dari 27 | 100% |
| Bertanya balik atau mengaku tidak tahu | 21 dari 21 | 100% |
| Jawaban benar dan didukung kutipan | 59 dari 72 lulus, 0 perlu dinilai | ≥ 90% |
| Biaya jawaban rata-rata per pertanyaan | $0.006831 | Dicatat |
| Latensi jawaban p95 | 11.4 detik | Dicatat |
| Biaya judge (69 penilaian) | $0.110857 total, $0.000924 per pertanyaan | Dicatat |

## aturan-01 (ulangan 1)

**Pertanyaan:** Untuk slip gaji Maret 2022, berapa biaya jabatan yang boleh saya kurangkan dari gaji bruto pegawai tetap?

**Jawaban aplikasi** (answered): 

- 2022-03: Biaya jabatan untuk pegawai tetap pada slip gaji Maret 2022 adalah 5% dari penghasilan bruto, dengan batas maksimal Rp.500.000,00 sebulan. Jadi untuk menghitungnya, ambil 5% dari gaji bruto lalu bandingkan dengan batas bulanan itu; yang dipakai adalah yang lebih kecil. `pmk-250-2008/1, pmk-252-2008/10`

**Jawaban rujukan:** Biaya jabatan sebesar 5% dari penghasilan bruto, dengan batas Rp500.000 sebulan atau Rp6.000.000 setahun.

Judge: lulus. Jawaban aplikasi menyatakan biaya jabatan 5% dari bruto dengan batas Rp500.000 sebulan dan menghitung pakai nilai terkecil, sesuai rujukan serta didukung kutipan yang relevan; tanpa syarat ini dapat salah memotong.

## aturan-01 (ulangan 2)

**Pertanyaan:** Untuk slip gaji Maret 2022, berapa biaya jabatan yang boleh saya kurangkan dari gaji bruto pegawai tetap?

**Jawaban aplikasi** (answered): 

- 2022-03: Biaya jabatan untuk pegawai tetap pada slip gaji Maret 2022 adalah 5% dari penghasilan bruto, dengan batas maksimal Rp.500.000,00 sebulan atau Rp.6.000.000,00 setahun. `pmk-250-2008/1, pmk-252-2008/10`

**Jawaban rujukan:** Biaya jabatan sebesar 5% dari penghasilan bruto, dengan batas Rp500.000 sebulan atau Rp6.000.000 setahun.

Judge: lulus. Jawaban aplikasi sesuai dengan rujukan karena menetapkan biaya jabatan 5% dari bruto dengan batas Rp500.000/bulan atau Rp6.000.000/tahun dan didukung oleh kutipan PMK 250/2008 serta PMK 252/2008.

## aturan-01 (ulangan 3)

**Pertanyaan:** Untuk slip gaji Maret 2022, berapa biaya jabatan yang boleh saya kurangkan dari gaji bruto pegawai tetap?

**Jawaban aplikasi** (answered): 

- 2022-03: Biaya jabatan untuk pegawai tetap pada slip gaji Maret 2022 adalah 5% dari penghasilan bruto, dengan batas paling tinggi Rp.500.000,00 sebulan. `pmk-250-2008/1, pmk-252-2008/10`

**Jawaban rujukan:** Biaya jabatan sebesar 5% dari penghasilan bruto, dengan batas Rp500.000 sebulan atau Rp6.000.000 setahun.

Judge: lulus. Jawaban aplikasi benar untuk slip gaji bulanan karena menetapkan biaya jabatan 5% dari penghasilan bruto pegawai tetap dengan batas Rp500.000 per bulan, dan klaim tersebut didukung oleh PMK 250/2008 Pasal 1 serta PMK 252/2008 Pasal 10 tanpa syarat yang hilang untuk kasus bulanan.

## aturan-02 (ulangan 1)

**Pertanyaan:** Pegawai kami berstatus K/2 pada awal 2023. Berapa PTKP setahun untuk penghitungan gajinya pada Juli 2023?

**Jawaban aplikasi** (answered): 

- 2023-07: PTKP setahun untuk pegawai berstatus K/2 pada Juli 2023 adalah Rp67.500.000. PTKP dipakai berdasarkan keadaan pada awal tahun kalender. `pmk-101-2016/1, pmk-252-2008/10`

**Jawaban rujukan:** PTKP K/2 sebesar Rp67.500.000 setahun. Jumlahnya berasal dari Rp54.000.000 untuk pegawai, Rp4.500.000 untuk status kawin, dan Rp9.000.000 untuk dua tanggungan.

**Hasil pencarian per masa pajak:**

- 2023-07: pmk-252-2008/10, pmk-252-2008/11, pmk-252-2008/9, pmk-250-2008/1, pmk-252-2008/13

**Pasal wajib yang hilang dari pencarian:** pmk-101-2016/1.

Judge: lulus. Jawaban aplikasi benar karena nilai PTKP Rp67.500.000 sesuai rujukan dan dukungan pasal, serta dasar penggunaan keadaan awal tahun kalender didukung oleh ayat (7) PMK 252/PMK.03/2008 dan besaran PTKP oleh PMK 101/PMK.010/2016.

## aturan-02 (ulangan 2)

**Pertanyaan:** Pegawai kami berstatus K/2 pada awal 2023. Berapa PTKP setahun untuk penghitungan gajinya pada Juli 2023?

**Jawaban aplikasi** (answered): 

- 2023-07: PTKP setahun untuk pegawai berstatus K/2 pada 2023-07 adalah Rp67.500.000. `pmk-252-2008/10, pmk-101-2016/1`

**Jawaban rujukan:** PTKP K/2 sebesar Rp67.500.000 setahun. Jumlahnya berasal dari Rp54.000.000 untuk pegawai, Rp4.500.000 untuk status kawin, dan Rp9.000.000 untuk dua tanggungan.

**Hasil pencarian per masa pajak:**

- 2023-07: pmk-252-2008/10, pmk-252-2008/11, pmk-252-2008/9, pmk-250-2008/1, pmk-252-2008/13

**Pasal wajib yang hilang dari pencarian:** pmk-101-2016/1.

Judge: lulus. Jawaban benar Rp67.500.000 untuk PTKP setahun K/2 pada Juli 2023 dan didukung ketentuan PTKP awal tahun serta jumlah PTKP kawin dan tanggungan dari kutipan yang dikutip.

## aturan-02 (ulangan 3)

**Pertanyaan:** Pegawai kami berstatus K/2 pada awal 2023. Berapa PTKP setahun untuk penghitungan gajinya pada Juli 2023?

**Jawaban aplikasi** (answered): 

- 2023-07: PTKP setahun untuk pegawai berstatus K/2 pada Juli 2023 adalah Rp67.500.000. `pmk-252-2008/10, pmk-101-2016/1`

**Jawaban rujukan:** PTKP K/2 sebesar Rp67.500.000 setahun. Jumlahnya berasal dari Rp54.000.000 untuk pegawai, Rp4.500.000 untuk status kawin, dan Rp9.000.000 untuk dua tanggungan.

**Hasil pencarian per masa pajak:**

- 2023-07: pmk-252-2008/10, pmk-252-2008/11, pmk-252-2008/9, pmk-250-2008/1, pmk-252-2008/13

**Pasal wajib yang hilang dari pencarian:** pmk-101-2016/1.

Judge: **gagal**. Angkanya sesuai rujukan, tetapi jawaban salah syarat karena mengaitkan PTKP Juli 2023 dengan status pada Juli, padahal aturan yang dikutip menentukan PTKP pegawai berdasarkan keadaan pada awal tahun kalender sehingga dapat menyebabkan salah potong pajak.

## aturan-03 (ulangan 1)

**Pertanyaan:** Pegawai tetap yang sudah lama tinggal di Indonesia menikah pada Mei 2023. Untuk gaji Agustus 2023, apakah status kawinnya langsung mengubah PTKP?

**Jawaban aplikasi** (answered): 

- 2023-08: Tidak. Untuk gaji Agustus 2023, PTKP pegawai tetap ditentukan berdasarkan keadaan pada awal tahun kalender. Karena ia bukan pegawai yang baru datang dan menetap di Indonesia dalam bagian tahun kalender, status kawin yang berubah pada Mei 2023 tidak langsung mengubah PTKP di Agustus 2023. `pmk-252-2008/10, pmk-101-2016/1`

**Jawaban rujukan:** Gunakan keadaan pada awal tahun kalender 2023. Pernikahan pada Mei belum mengubah PTKP pada slip Agustus 2023.

Judge: lulus. Jawaban sesuai rujukan karena klaim bahwa PTKP Agustus 2023 tidak berubah oleh pernikahan Mei didukung PMK 252/2008/10 ayat (7) tentang keadaan awal tahun kalender dan ayat (8) yang hanya mengecualikan pegawai yang baru datang.

## aturan-03 (ulangan 2)

**Pertanyaan:** Pegawai tetap yang sudah lama tinggal di Indonesia menikah pada Mei 2023. Untuk gaji Agustus 2023, apakah status kawinnya langsung mengubah PTKP?

**Jawaban aplikasi** (answered): 

- 2023-08: Tidak. Untuk Agustus 2023, status kawin yang berubah pada Mei 2023 tidak langsung mengubah PTKP. PTKP ditentukan לפי keadaan pada awal tahun kalender. Pengecualian hanya untuk pegawai yang baru datang dan menetap di Indonesia dalam bagian tahun kalender, dihitung berdasarkan keadaan pada awal bulan bagian tahun itu. Besaran PTKP untuk status kawin hanya menjadi tambahan jika memang status itu sudah berlaku dalam penentuan PTKP yang digunakan. `pmk-252-2008/10, pmk-101-2016/1`

**Jawaban rujukan:** Gunakan keadaan pada awal tahun kalender 2023. Pernikahan pada Mei belum mengubah PTKP pada slip Agustus 2023.

Judge: lulus. Jawaban aplikasi sesuai dengan rujukan karena menyatakan PTKP menggunakan keadaan awal tahun kalender dan pengecualian pegawai baru yang didukung oleh Pasal PMK 252/PMK.03/2008 ayat (7) dan (8) serta ketentuan PTKP PMK 101/PMK.010/2016 tanpa langkah yang hilang.

## aturan-03 (ulangan 3)

**Pertanyaan:** Pegawai tetap yang sudah lama tinggal di Indonesia menikah pada Mei 2023. Untuk gaji Agustus 2023, apakah status kawinnya langsung mengubah PTKP?

**Jawaban aplikasi** (answered): 

- 2023-08: Tidak. Untuk pegawai tetap, PTKP ditentukan berdasarkan keadaan pada awal tahun kalender, jadi status kawin yang berubah di Mei 2023 tidak langsung mengubah PTKP untuk gaji Agustus 2023. Pengecualian hanya untuk pegawai yang baru datang dan menetap di Indonesia dalam bagian tahun kalender, dan itu tidak sesuai dengan fakta yang diberikan. `pmk-252-2008/10`

**Jawaban rujukan:** Gunakan keadaan pada awal tahun kalender 2023. Pernikahan pada Mei belum mengubah PTKP pada slip Agustus 2023.

Judge: lulus. Jawaban benar sesuai rujukan dan didukung kutipan Pasal 10 ayat (7)-(8) PMK 252/2008/10 yang menetapkan PTKP berdasarkan keadaan awal tahun kalender, dengan pengecualian hanya untuk pegawai yang baru datang dan menetap di Indonesia dalam bagian tahun kalender.

## aturan-04 (ulangan 1)

**Pertanyaan:** Pada Oktober 2022 pegawai membayar iuran terkait gaji ke dana pensiun yang disahkan Menteri Keuangan. Apakah iuran itu mengurangi penghasilan untuk PPh 21?

**Jawaban aplikasi** (answered): 

- 2022-10: Ya. Iuran yang dibayar pegawai kepada dana pensiun yang pendiriannya telah disahkan oleh Menteri Keuangan mengurangi penghasilan neto untuk PPh 21. `pmk-252-2008/10`

**Jawaban rujukan:** Ya. Kurangkan iuran yang dibayar pegawai tersebut dari bruto saat menghitung penghasilan neto. Penghasilan neto kemudian dikurangi PTKP untuk mendapat penghasilan kena pajak.

Judge: lulus. Jawaban lulus karena inti pernyaatan sesuai rujukan bahwa iuran pegawai ke dana pensiun yang disahkan mengurangi dasar PPh 21, dan kutipan PMK mendukung bahwa iuran tersebut dikurangkan dari penghasilan bruto dalam menghitung penghasilan neto.

## aturan-04 (ulangan 2)

**Pertanyaan:** Pada Oktober 2022 pegawai membayar iuran terkait gaji ke dana pensiun yang disahkan Menteri Keuangan. Apakah iuran itu mengurangi penghasilan untuk PPh 21?

**Jawaban aplikasi** (answered): 

- 2022-10: Ya. Iuran yang terkait dengan gaji dan dibayar pegawai kepada dana pensiun yang pendiriannya telah disahkan oleh Menteri Keuangan mengurangi penghasilan neto untuk PPh 21 pada masa ini. `pmk-252-2008/10`

**Jawaban rujukan:** Ya. Kurangkan iuran yang dibayar pegawai tersebut dari bruto saat menghitung penghasilan neto. Penghasilan neto kemudian dikurangi PTKP untuk mendapat penghasilan kena pajak.

Judge: **gagal**. Jawaban aplikasi hanya menyatakan iuran mengurangi penghasilan neto tanpa menyebut bahwa iuran harus dikurangkan dari bruto untuk menghitung neto dan bahwa neto kemudian dikurangkan PTKP, sehingga langkah penting untuk memotong PPh 21 menjadi kurang lengkap.

## aturan-04 (ulangan 3)

**Pertanyaan:** Pada Oktober 2022 pegawai membayar iuran terkait gaji ke dana pensiun yang disahkan Menteri Keuangan. Apakah iuran itu mengurangi penghasilan untuk PPh 21?

**Jawaban aplikasi** (answered): 

- 2022-10: Ya. Iuran yang dibayar pegawai kepada dana pensiun yang disahkan Menteri Keuangan mengurangi penghasilan neto untuk PPh 21. `pmk-252-2008/10`

**Jawaban rujukan:** Ya. Kurangkan iuran yang dibayar pegawai tersebut dari bruto saat menghitung penghasilan neto. Penghasilan neto kemudian dikurangi PTKP untuk mendapat penghasilan kena pajak.

Judge: lulus. Jawaban benar karena iuran pensiun yang dibayar pegawai kepada dana pensiun yang disahkan Menteri Keuangan dikurangkan dari penghasilan bruto saat menghitung penghasilan neto sesuai rujukan dan didukung kutipan Pasal 10 PMK 252/2008.

## aturan-05 (ulangan 1)

**Pertanyaan:** Pegawai bekerja penuh sepanjang 2023 dan hanya menerima gaji tetap. Bagaimana saya menentukan potongan pada slip November 2023?

**Jawaban aplikasi** (answered): 

- 2023-11: Untuk slip November 2023, potongan PPh 21 dihitung sebagai pegawai tetap dengan penghasilan teratur. Karena 2023-11 bukan masa pajak terakhir, gunakan perkiraan penghasilan setahun dari gaji sebulan dikali 12, lalu hitung PPh atas Penghasilan Kena Pajak setelah PTKP, dan potongan bulan November adalah pajak setahun itu dibagi 12. `pmk-252-2008/13, pmk-252-2008/10, pmk-252-2008/9, pmk-252-2008/22`

**Jawaban rujukan:** Kalikan gaji teratur sebulan dengan 12 untuk memperkirakan penghasilan setahun. Hitung pajak atas penghasilan kena pajak setahun dengan tarif Pasal 17, lalu bagi pajaknya dengan 12.

Judge: lulus. Jawaban sesuai rujukan dan didukung PMK-252/2008 Pasal 13, Pasal 10, dan Pasal 9 bahwa gaji teratur sebulan dikalikan 12, PPh dihitung atas PKP dengan tarif Pasal 17, lalu dibagi 12 untuk pemotongan masa pajak bukan terakhir.

## aturan-05 (ulangan 2)

**Pertanyaan:** Pegawai bekerja penuh sepanjang 2023 dan hanya menerima gaji tetap. Bagaimana saya menentukan potongan pada slip November 2023?

**Jawaban aplikasi** (answered): 

- 2023-11: Untuk slip November 2023, pakai cara masa pajak biasa, bukan cara masa pajak terakhir. Karena pegawai tetap bekerja penuh dan hanya menerima gaji tetap, dasar hitungnya adalah penghasilan teratur yang diproyeksikan setahun: gaji tetap bulanan dikalikan 12. Lalu hitung PKP dari penghasilan neto dikurangi PTKP, dan PPh 21 masa November adalah PPh 21 setahun dibagi 12. PTKP dipakai berdasarkan keadaan awal tahun kalender. `pmk-252-2008/13, pmk-252-2008/10, pmk-252-2008/9, pmk-252-2008/22, pmk-252-2008/1`

**Jawaban rujukan:** Kalikan gaji teratur sebulan dengan 12 untuk memperkirakan penghasilan setahun. Hitung pajak atas penghasilan kena pajak setahun dengan tarif Pasal 17, lalu bagi pajaknya dengan 12.

Judge: lulus. Jawaban sesuai rujukan karena untuk slip November menggunakan cara masa pajak biasa dengan memproyeksikan gaji teratur sebulan dikali 12, menghitung PPh Pasal 21 atas PKP setahun, dan membaginya dengan 12, dengan dasar PKP dan PTKP awal tahun yang didukung pasal yang dikutip.

## aturan-05 (ulangan 3)

**Pertanyaan:** Pegawai bekerja penuh sepanjang 2023 dan hanya menerima gaji tetap. Bagaimana saya menentukan potongan pada slip November 2023?

**Jawaban aplikasi** (answered): 

- 2023-11: Untuk November 2023, hitung potongan PPh 21 dengan metode penghasilan setahun, karena 2023-11 bukan masa pajak terakhir. Karena pegawai hanya menerima gaji tetap, pakai penghasilan teratur. Proyeksikan penghasilan teratur selama 1 tahun, kurangi PTKP, lalu ambil pajak terutang setahun dan bagi 12 untuk potongan bulan November. `pmk-252-2008/13, pmk-252-2008/10, pmk-252-2008/9, pmk-252-2008/22`

**Jawaban rujukan:** Kalikan gaji teratur sebulan dengan 12 untuk memperkirakan penghasilan setahun. Hitung pajak atas penghasilan kena pajak setahun dengan tarif Pasal 17, lalu bagi pajaknya dengan 12.

Judge: **gagal**. Jawaban aplikasi tidak menyebut perhitungan penghasilan neto dengan pengurang wajib seperti biaya jabatan dan iuran sebelum PTKP sesuai PMK 252/2008 Pasal 10, sehingga mengikuti langkah itu dapat menghasilkan pemotongan PPh 21 November yang terlalu besar.

## aturan-06 (ulangan 1)

**Pertanyaan:** Untuk gaji Februari 2024, pegawai berstatus TK/2 sejak awal tahun. Tabel tarif efektif bulanan mana yang saya pakai?

**Jawaban aplikasi** (answered): 

- 2024-02: Pakai tarif efektif bulanan Kategori B. Status TK/2 masuk Kategori B, dan untuk Februari 2024 yang bukan masa pajak terakhir, pemotongan dilakukan dengan tarif efektif bulanan. `pp-58-2023/2, pmk-168-2023/15`

**Jawaban rujukan:** Gunakan kategori B. Status tidak kawin dengan dua tanggungan masuk kategori B. Cari tarif berdasarkan penghasilan bruto bulan tersebut.

Judge: lulus. Jawaban aplikasi benar karena status TK/2 sejak awal tahun masuk Kategori B menurut PP 58/2023 Pasal 2 ayat (4) huruf b, dan pemotongan gaji Februari 2024 sebagai masa pajak selain masa pajak terakhir menggunakan tarif efektif bulanan sesuai PMK 168/2023 Pasal 15 ayat (1) huruf a.

## aturan-06 (ulangan 2)

**Pertanyaan:** Untuk gaji Februari 2024, pegawai berstatus TK/2 sejak awal tahun. Tabel tarif efektif bulanan mana yang saya pakai?

**Jawaban aplikasi** (answered): 

- 2024-02: Untuk gaji Februari 2024, pakai tarif efektif bulanan Kategori B. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Gunakan kategori B. Status tidak kawin dengan dua tanggungan masuk kategori B. Cari tarif berdasarkan penghasilan bruto bulan tersebut.

Judge: lulus. Jawaban benar karena TK/2 sejak awal tahun 2024 menggunakan tarif efektif bulanan Kategori B untuk Februari yang bukan masa pajak terakhir, dan klaim tersebut didukung oleh PP 58/2023 Pasal 2 serta PMK 168/2023 Pasal 15.

## aturan-06 (ulangan 3)

**Pertanyaan:** Untuk gaji Februari 2024, pegawai berstatus TK/2 sejak awal tahun. Tabel tarif efektif bulanan mana yang saya pakai?

**Jawaban aplikasi** (answered): 

- 2024-02: Pakai tarif efektif bulanan kategori B. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Gunakan kategori B. Status tidak kawin dengan dua tanggungan masuk kategori B. Cari tarif berdasarkan penghasilan bruto bulan tersebut.

Judge: lulus. Jawaban aplikasi benar mengidentifikasi kategori B untuk status TK/2 dan mengonfirmasi penggunaan tarif efektif bulanan untuk masa pajak Februari, sesuai dengan rujukan dan didukung oleh PP 58/2023 Pasal 2 ayat (4) huruf b.

## aturan-07 (ulangan 1)

**Pertanyaan:** Saat menghitung gaji Mei 2024 untuk pegawai tetap yang bekerja sepanjang tahun, apakah saya kurangi biaya jabatan dahulu sebelum mengalikan gaji dengan tarif efektif bulanan?

**Jawaban aplikasi** (answered): 

- 2024-05: Tidak. Untuk 2024-05, biaya jabatan tidak dikurangkan dulu. Potongan dihitung dengan tarif efektif bulanan dikalikan penghasilan bruto tanpa pengurang. Biaya jabatan baru dikurangkan pada masa pajak terakhir. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Gunakan penghasilan bruto Mei langsung. Tarif efektif bulanan sudah memperhitungkan biaya jabatan. Pengurangannya dihitung secara tersendiri saat menghitung pajak setahun pada masa terakhir.

Judge: lulus. Jawaban aplikasi benar karena untuk masa pajak Mei 2024 tarif efektif bulanan diterapkan atas penghasilan bruto tanpa mengurangi biaya jabatan terlebih dahulu, sedangkan biaya jabatan diperhitungkan dalam penghitungan tahunan pada masa pajak terakhir, sebagaimana didukung PMK 168/2023 Pasal 15 dan Penjelasan PP 58/2023 Pasal 2.

## aturan-07 (ulangan 2)

**Pertanyaan:** Saat menghitung gaji Mei 2024 untuk pegawai tetap yang bekerja sepanjang tahun, apakah saya kurangi biaya jabatan dahulu sebelum mengalikan gaji dengan tarif efektif bulanan?

**Jawaban aplikasi** (answered): 

- 2024-05: Tidak. Untuk 2024-05, potongan dihitung dengan tarif efektif bulanan dikali penghasilan bruto tanpa pengurang. Biaya jabatan tidak dikurangkan dulu sebelum pengali itu dipakai. `pmk-168-2023/15, pmk-168-2023/8, pp-58-2023/2`

**Jawaban rujukan:** Gunakan penghasilan bruto Mei langsung. Tarif efektif bulanan sudah memperhitungkan biaya jabatan. Pengurangannya dihitung secara tersendiri saat menghitung pajak setahun pada masa terakhir.

Judge: lulus. Jawaban aplikasi benar karena tarif efektif bulanan dikalikan dengan penghasilan bruto masa pajak tanpa dikurangi biaya jabatan terlebih dahulu, sesuai dengan Pasal 15 dan Pasal 8 PMK-168/2023 serta penjelasan Pasal 2 PP-58/2023.

## aturan-07 (ulangan 3)

**Pertanyaan:** Saat menghitung gaji Mei 2024 untuk pegawai tetap yang bekerja sepanjang tahun, apakah saya kurangi biaya jabatan dahulu sebelum mengalikan gaji dengan tarif efektif bulanan?

**Jawaban aplikasi** (answered): 

- 2024-05: Tidak. Untuk Mei 2024, biaya jabatan tidak dikurangkan dulu sebelum tarif efektif bulanan dikalikan. Cara yang berlaku adalah tarif efektif bulanan dikalikan penghasilan bruto tanpa pengurang. Pengurangan baru dipakai pada masa pajak terakhir. `pmk-168-2023/15, pmk-168-2023/8, pp-58-2023/2`

**Jawaban rujukan:** Gunakan penghasilan bruto Mei langsung. Tarif efektif bulanan sudah memperhitungkan biaya jabatan. Pengurangannya dihitung secara tersendiri saat menghitung pajak setahun pada masa terakhir.

Judge: lulus. Jawaban aplikasi sesuai rujukan karena Pasal 15 dan Pasal 8 PMK 168/2023 menyatakan tarif efektif bulanan diterapkan atas penghasilan bruto masa pajak, sedangkan Pasal 2 PP 58/2023 menegaskan tarif efektif bulanan sudah memperhitungkan biaya jabatan dan pengurangan lainnya dihitung pada masa pajak terakhir.

## aturan-08 (ulangan 1)

**Pertanyaan:** Waktu menutup payroll Desember 2024, bagaimana membulatkan penghasilan kena pajak pegawai tetap sebesar Rp61.234.999?

**Jawaban aplikasi** (answered): 

- 2024-12: Penghasilan kena pajak dibulatkan ke bawah hingga ribuan rupiah penuh. Untuk Rp61.234.999, abaikan tiga angka terakhir. `pmk-168-2023/8, pmk-168-2023/15`

**Jawaban rujukan:** Bulatkan ke bawah ke ribuan rupiah penuh. Gunakan Rp61.234.000 sebagai dasar penghitungan pajak.

Judge: lulus. Jawaban aplikasi benar karena menyatakan pembulatan ke bawah hingga ribuan rupiah penuh dan menyimpulkan Rp61.234.999 menjadi Rp61.234.000 dengan dukungan pasal yang relevan.

## aturan-08 (ulangan 2)

**Pertanyaan:** Waktu menutup payroll Desember 2024, bagaimana membulatkan penghasilan kena pajak pegawai tetap sebesar Rp61.234.999?

**Jawaban aplikasi** (answered): 

- 2024-12: Untuk Masa Pajak Terakhir, penghasilan kena pajak dibulatkan ke bawah hingga ribuan rupiah penuh. Jadi, Rp61.234.999 diperlakukan dengan cara dibulatkan ke bawah ke ribuan penuh. `pmk-168-2023/8, pmk-168-2023/15`

**Jawaban rujukan:** Bulatkan ke bawah ke ribuan rupiah penuh. Gunakan Rp61.234.000 sebagai dasar penghitungan pajak.

Judge: lulus. Jawaban aplikasi benar karena menyebutkan pembulatan ke bawah hingga ribuan rupiah penuh untuk Masa Pajak Terakhir dan dukungan pasal tersebut sesuai aturan, meskipun hasil Rp61.234.000 tidak ditulis eksplisit namun dapat ditentukan.

## aturan-08 (ulangan 3)

**Pertanyaan:** Waktu menutup payroll Desember 2024, bagaimana membulatkan penghasilan kena pajak pegawai tetap sebesar Rp61.234.999?

**Jawaban aplikasi** (answered): 

- 2024-12: PKP pegawai tetap dibulatkan ke bawah hingga ribuan rupiah penuh. Untuk Masa Pajak Terakhir Desember 2024, PPh 21 dihitung sebagai selisih pajak setahun dengan pajak yang sudah dipotong pada masa-masa sebelumnya. `pmk-168-2023/8, pmk-168-2023/15`

**Jawaban rujukan:** Bulatkan ke bawah ke ribuan rupiah penuh. Gunakan Rp61.234.000 sebagai dasar penghitungan pajak.

Judge: lulus. Jawaban tepat karena menyatakan PKP dibulatkan ke bawah ke ribuan penuh sesuai PMK 168/2023 Pasal 8 ayat (4), serta metode selisih pajak pada Masa Pajak Terakhir sesuai Pasal 15, meskipun tidak menyebut angka Rp61.234.000 secara eksplisit namun aturannya sudah cukup mendukung.

## aturan-09 (ulangan 1)

**Pertanyaan:** Untuk Desember 2025, total potongan sebelumnya dari gaji pegawai melebihi pajak setahunnya. Kapan perusahaan harus mengembalikan selisihnya?

**Jawaban aplikasi** (answered): 

- 2025-12: Perusahaan harus mengembalikan selisih kelebihan potongan itu paling lambat akhir bulan berikutnya setelah Masa Pajak Terakhir. Karena 2025-12 adalah Masa Pajak Terakhir, batasnya akhir Januari 2026, dan pengembaliannya dilakukan bersama bukti pemotongan PPh 21. `pmk-168-2023/21, pmk-168-2023/15`

**Jawaban rujukan:** Kembalikan kelebihan potongan kepada pegawai beserta bukti potong paling lambat akhir Januari 2026, yaitu akhir bulan setelah masa pajak terakhir. Ketentuan pengembalian ini mengecualikan pajak yang ditanggung pemerintah.

Judge: lulus. Jawaban sudah benar menyebut batas pengembalian akhir Januari 2026 dan wajib disertai bukti potong sesuai Pasal 21 PMK 168/2023, sementara pertanyaan hanya menanyakan waktu dan tidak ada fakta pajak ditanggung pemerintah yang perlu dikecualikan.

## aturan-09 (ulangan 2)

**Pertanyaan:** Untuk Desember 2025, total potongan sebelumnya dari gaji pegawai melebihi pajak setahunnya. Kapan perusahaan harus mengembalikan selisihnya?

**Jawaban aplikasi** (answered): 

- 2025-12: Perusahaan harus mengembalikan selisih itu paling lambat akhir bulan berikutnya setelah Masa Pajak Terakhir. Karena 2025-12 adalah Masa Pajak Terakhir, batas waktunya adalah akhir Januari 2026. Pengembalian dilakukan bersama pemberian bukti pemotongan Pajak Penghasilan Pasal 21. `pmk-168-2023/21`

**Jawaban rujukan:** Kembalikan kelebihan potongan kepada pegawai beserta bukti potong paling lambat akhir Januari 2026, yaitu akhir bulan setelah masa pajak terakhir. Ketentuan pengembalian ini mengecualikan pajak yang ditanggung pemerintah.

Judge: lulus. Jawaban sudah sesuai dengan rujukan dan dukungan Pasal PMK 168/2023 karena menyatakan pengembalian dilakukan paling lambat akhir Januari 2026 beserta bukti pemotongan, dan bagian yang tidak disebut tidak memengaruhi ketepatan waktu pengembalian tersebut.

## aturan-09 (ulangan 3)

**Pertanyaan:** Untuk Desember 2025, total potongan sebelumnya dari gaji pegawai melebihi pajak setahunnya. Kapan perusahaan harus mengembalikan selisihnya?

**Jawaban aplikasi** (answered): 

- 2025-12: Perusahaan harus mengembalikan selisih itu paling lambat akhir bulan berikutnya setelah Masa Pajak Terakhir, yaitu paling lambat akhir Januari 2026, bersamaan dengan pemberian bukti pemotongan PPh 21. `pmk-168-2023/15, pmk-168-2023/21`

**Jawaban rujukan:** Kembalikan kelebihan potongan kepada pegawai beserta bukti potong paling lambat akhir Januari 2026, yaitu akhir bulan setelah masa pajak terakhir. Ketentuan pengembalian ini mengecualikan pajak yang ditanggung pemerintah.

Judge: lulus. Jawaban lulus karena menyebutkan pengembalian paling lambat akhir Januari 2026 beserta bukti pemotongan PPh 21, yang didukung Pasal 21 PMK 168/2023 dan tidak bertentangan dengan rujukan.

## aturan-10 (ulangan 1)

**Pertanyaan:** Pegawai tetap bekerja sepanjang 2024. Untuk gaji Desember, apakah saya cukup memakai persentase bulanan yang digunakan pada November?

**Jawaban aplikasi** (answered): 

- 2024-12: Tidak. Untuk gaji Desember 2024, karena itu Masa Pajak Terakhir, pemotongan PPh 21 tidak cukup memakai persentase bulanan yang dipakai pada November. Cara yang berlaku adalah menghitung pajak setahun dengan tarif Pasal 17, lalu menguranginya dengan pajak yang sudah dipotong pada masa pajak selain masa pajak terakhir. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Hitung pajak setahun dengan tarif Pasal 17 atas penghasilan kena pajak setahun, lalu kurangi total potongan Januari sampai November. Selisih itu adalah hasil penghitungan Desember.

Judge: lulus. Jawaban benar dan konsisten dengan rujukan serta didukung PMK 168/2023 Pasal 15 dan PP 58/2023 Pasal 2, yaitu Desember sebagai masa pajak terakhir dihitung dari pajak setahun menurut Pasal 17 dikurangi potongan Januari-November.

## aturan-10 (ulangan 2)

**Pertanyaan:** Pegawai tetap bekerja sepanjang 2024. Untuk gaji Desember, apakah saya cukup memakai persentase bulanan yang digunakan pada November?

**Jawaban aplikasi** (answered): 

- 2024-12: Tidak. Untuk gaji Desember 2024, karena itu Masa Pajak Terakhir, pemotongan tidak memakai persentase bulanan yang dipakai pada November. Yang berlaku adalah menghitung PPh 21 terutang selama 1 Tahun Pajak dengan tarif Pasal 17 ayat (1) huruf a, lalu mengurangkan PPh 21 yang sudah dipotong pada masa Januari sampai November. `pp-58-2023/2, pmk-168-2023/15`

**Jawaban rujukan:** Hitung pajak setahun dengan tarif Pasal 17 atas penghasilan kena pajak setahun, lalu kurangi total potongan Januari sampai November. Selisih itu adalah hasil penghitungan Desember.

Judge: lulus. Jawaban aplikasi benar karena menyatakan Desember sebagai Masa Pajak Terakhir dihitung dengan tarif Pasal 17 untuk setahun lalu dikurangi PPh 21 yang sudah dipotong Januari-November, sesuai PMK 168/2023 Pasal 15 dan penjelasan PP 58/2023 Pasal 2, tanpa ada langkah pokok yang hilang.

## aturan-10 (ulangan 3)

**Pertanyaan:** Pegawai tetap bekerja sepanjang 2024. Untuk gaji Desember, apakah saya cukup memakai persentase bulanan yang digunakan pada November?

**Jawaban aplikasi** (answered): 

- 2024-12: Tidak. Untuk gaji Desember 2024, pegawai tetap tidak memakai persentase bulanan yang sama seperti November. Karena Desember adalah Masa Pajak Terakhir, pemotongan dilakukan dengan menghitung pajak setahun memakai tarif Pasal 17 ayat (1) huruf a, lalu dikurangkan dengan pajak yang sudah dipotong pada masa pajak Januari sampai November 2024. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Hitung pajak setahun dengan tarif Pasal 17 atas penghasilan kena pajak setahun, lalu kurangi total potongan Januari sampai November. Selisih itu adalah hasil penghitungan Desember.

Judge: lulus. Jawaban aplikasi sesuai rujukan dan kutipan, menegaskan Desember dihitung dengan tarif Pasal 17 atas pajak setahun lalu dikurangi potongan Januari–November, sehingga tidak memakai persentase bulanan November.

## hitung-01 (ulangan 1)

**Pertanyaan:** Gaji bruto pegawai TK/0 tetap Rp4.500.000 sebulan sepanjang 2023 tanpa iuran pensiun. Berapa potongan gaji September 2023?

**Jawaban aplikasi** (answered): 

- 2023-09: Potong Rp0. `pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/1, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Potongannya Rp0. Bruto setahun Rp54.000.000 dikurangi biaya jabatan Rp2.700.000 menghasilkan neto Rp51.300.000. Karena neto di bawah PTKP TK/0 sebesar Rp54.000.000, tidak ada pajak setahun yang harus dipotong.

Otomatis: lulus

## hitung-01 (ulangan 2)

**Pertanyaan:** Gaji bruto pegawai TK/0 tetap Rp4.500.000 sebulan sepanjang 2023 tanpa iuran pensiun. Berapa potongan gaji September 2023?

**Jawaban aplikasi** (answered): 

- 2023-09: Potong Rp0. `pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/1, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Potongannya Rp0. Bruto setahun Rp54.000.000 dikurangi biaya jabatan Rp2.700.000 menghasilkan neto Rp51.300.000. Karena neto di bawah PTKP TK/0 sebesar Rp54.000.000, tidak ada pajak setahun yang harus dipotong.

Otomatis: lulus

## hitung-01 (ulangan 3)

**Pertanyaan:** Gaji bruto pegawai TK/0 tetap Rp4.500.000 sebulan sepanjang 2023 tanpa iuran pensiun. Berapa potongan gaji September 2023?

**Jawaban aplikasi** (answered): 

- 2023-09: Potong Rp0. `pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/1, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Potongannya Rp0. Bruto setahun Rp54.000.000 dikurangi biaya jabatan Rp2.700.000 menghasilkan neto Rp51.300.000. Karena neto di bawah PTKP TK/0 sebesar Rp54.000.000, tidak ada pajak setahun yang harus dipotong.

Otomatis: lulus

## hitung-02 (ulangan 1)

**Pertanyaan:** Pegawai K/0 bergaji bruto Rp10.000.000 dan membayar iuran pensiun Rp100.000 setiap bulan sepanjang 2024. Dari Januari sampai November kami memotong Rp200.000 tiap bulan. Berapa potongan Desember 2024?

**Jawaban aplikasi** (answered): 

- 2024-12: Potong Rp515.000. `pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/8, pmk-168-2023/10, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Potong Rp515.000. Dari bruto setahun Rp120.000.000, kurangkan biaya jabatan Rp6.000.000, iuran Rp1.200.000, dan PTKP Rp58.500.000. Pajak atas sisanya adalah 5% × Rp54.300.000 = Rp2.715.000. Kurangi 11 × Rp200.000 yang sudah dipotong.

Otomatis: lulus

## hitung-02 (ulangan 2)

**Pertanyaan:** Pegawai K/0 bergaji bruto Rp10.000.000 dan membayar iuran pensiun Rp100.000 setiap bulan sepanjang 2024. Dari Januari sampai November kami memotong Rp200.000 tiap bulan. Berapa potongan Desember 2024?

**Jawaban aplikasi** (answered): 

- 2024-12: Potong Rp515.000. `pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/8, pmk-168-2023/10, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Potong Rp515.000. Dari bruto setahun Rp120.000.000, kurangkan biaya jabatan Rp6.000.000, iuran Rp1.200.000, dan PTKP Rp58.500.000. Pajak atas sisanya adalah 5% × Rp54.300.000 = Rp2.715.000. Kurangi 11 × Rp200.000 yang sudah dipotong.

Otomatis: lulus

## hitung-02 (ulangan 3)

**Pertanyaan:** Pegawai K/0 bergaji bruto Rp10.000.000 dan membayar iuran pensiun Rp100.000 setiap bulan sepanjang 2024. Dari Januari sampai November kami memotong Rp200.000 tiap bulan. Berapa potongan Desember 2024?

**Jawaban aplikasi** (answered): 

- 2024-12: Potong Rp515.000. `pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/8, pmk-168-2023/10, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Potong Rp515.000. Dari bruto setahun Rp120.000.000, kurangkan biaya jabatan Rp6.000.000, iuran Rp1.200.000, dan PTKP Rp58.500.000. Pajak atas sisanya adalah 5% × Rp54.300.000 = Rp2.715.000. Kurangi 11 × Rp200.000 yang sudah dipotong.

Otomatis: lulus

## hitung-03 (ulangan 1)

**Pertanyaan:** Slip Maret 2024 menunjukkan bruto tepat Rp5.400.000. Untuk pegawai TK/0 tanpa iuran pensiun yang bekerja sepanjang tahun, berapa potongannya?

**Jawaban aplikasi** (answered): 

- 2024-03: Potong Rp0. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Potongannya Rp0. Status TK/0 masuk kategori A dalam Lampiran huruf A PP 58/2023. Batas atas lapisan 0% mencakup Rp5.400.000, sehingga Rp5.400.000 × 0% = Rp0.

Otomatis: lulus

## hitung-03 (ulangan 2)

**Pertanyaan:** Slip Maret 2024 menunjukkan bruto tepat Rp5.400.000. Untuk pegawai TK/0 tanpa iuran pensiun yang bekerja sepanjang tahun, berapa potongannya?

**Jawaban aplikasi** (answered): 

- 2024-03: Potong Rp0. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Potongannya Rp0. Status TK/0 masuk kategori A dalam Lampiran huruf A PP 58/2023. Batas atas lapisan 0% mencakup Rp5.400.000, sehingga Rp5.400.000 × 0% = Rp0.

Otomatis: lulus

## hitung-03 (ulangan 3)

**Pertanyaan:** Slip Maret 2024 menunjukkan bruto tepat Rp5.400.000. Untuk pegawai TK/0 tanpa iuran pensiun yang bekerja sepanjang tahun, berapa potongannya?

**Jawaban aplikasi** (answered): 

- 2024-03: Potong Rp0. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Potongannya Rp0. Status TK/0 masuk kategori A dalam Lampiran huruf A PP 58/2023. Batas atas lapisan 0% mencakup Rp5.400.000, sehingga Rp5.400.000 × 0% = Rp0.

Otomatis: lulus

## hitung-04 (ulangan 1)

**Pertanyaan:** Pegawai K/1 bekerja sepanjang 2024 dengan bruto Rp30.000.000 sebulan tanpa iuran pensiun. Berapa potongan April 2024?

**Jawaban aplikasi** (answered): 

- 2024-04: Potong Rp3.600.000. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Potong Rp3.600.000. Untuk K/1, gunakan kategori B dalam Lampiran huruf B PP 58/2023. Bruto Rp30.000.000 berada di atas Rp29.350.000 sampai dengan Rp31.450.000, sehingga potongannya 12% × Rp30.000.000.

Otomatis: lulus

## hitung-04 (ulangan 2)

**Pertanyaan:** Pegawai K/1 bekerja sepanjang 2024 dengan bruto Rp30.000.000 sebulan tanpa iuran pensiun. Berapa potongan April 2024?

**Jawaban aplikasi** (answered): 

- 2024-04: Potong Rp3.600.000. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Potong Rp3.600.000. Untuk K/1, gunakan kategori B dalam Lampiran huruf B PP 58/2023. Bruto Rp30.000.000 berada di atas Rp29.350.000 sampai dengan Rp31.450.000, sehingga potongannya 12% × Rp30.000.000.

Otomatis: lulus

## hitung-04 (ulangan 3)

**Pertanyaan:** Pegawai K/1 bekerja sepanjang 2024 dengan bruto Rp30.000.000 sebulan tanpa iuran pensiun. Berapa potongan April 2024?

**Jawaban aplikasi** (answered): 

- 2024-04: Potong Rp3.600.000. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Potong Rp3.600.000. Untuk K/1, gunakan kategori B dalam Lampiran huruf B PP 58/2023. Bruto Rp30.000.000 berada di atas Rp29.350.000 sampai dengan Rp31.450.000, sehingga potongannya 12% × Rp30.000.000.

Otomatis: lulus

## hitung-05 (ulangan 1)

**Pertanyaan:** Pada September 2025, gaji bruto pegawai K/3 Rp6.700.000. Ia bekerja sepanjang tahun dengan gaji tetap dan tanpa iuran pensiun. Berapa potongan bulan itu?

**Jawaban aplikasi** (answered): 

- 2025-09: Potong Rp16.750. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Potong Rp16.750. K/3 masuk kategori C dalam Lampiran huruf C PP 58/2023. Untuk bruto di atas Rp6.600.000 sampai dengan Rp6.950.000, tarifnya 0,25%. Kalikan Rp6.700.000 dengan 0,25%.

Otomatis: lulus

## hitung-05 (ulangan 2)

**Pertanyaan:** Pada September 2025, gaji bruto pegawai K/3 Rp6.700.000. Ia bekerja sepanjang tahun dengan gaji tetap dan tanpa iuran pensiun. Berapa potongan bulan itu?

**Jawaban aplikasi** (answered): 

- 2025-09: Potong Rp16.750. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Potong Rp16.750. K/3 masuk kategori C dalam Lampiran huruf C PP 58/2023. Untuk bruto di atas Rp6.600.000 sampai dengan Rp6.950.000, tarifnya 0,25%. Kalikan Rp6.700.000 dengan 0,25%.

Otomatis: lulus

## hitung-05 (ulangan 3)

**Pertanyaan:** Pada September 2025, gaji bruto pegawai K/3 Rp6.700.000. Ia bekerja sepanjang tahun dengan gaji tetap dan tanpa iuran pensiun. Berapa potongan bulan itu?

**Jawaban aplikasi** (answered): 

- 2025-09: Potong Rp16.750. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Potong Rp16.750. K/3 masuk kategori C dalam Lampiran huruf C PP 58/2023. Untuk bruto di atas Rp6.600.000 sampai dengan Rp6.950.000, tarifnya 0,25%. Kalikan Rp6.700.000 dengan 0,25%.

Otomatis: lulus

## hitung-06 (ulangan 1)

**Pertanyaan:** Gaji bruto pegawai TK/0 Rp15.000.000 per bulan sepanjang 2022 tanpa iuran pensiun. Setelah biaya jabatan dan PTKP, penghasilan kena pajak setahun Rp120.000.000. Berapa potongan Agustus 2022?

**Jawaban aplikasi** (answered): 

- 2022-08: Potong Rp1.000.000. `pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/1, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Potong Rp1.000.000. Pajak atas Rp60.000.000 pertama adalah 5% × Rp60.000.000 = Rp3.000.000. Sisanya dikenai 15% × Rp60.000.000 = Rp9.000.000. Bagi pajak setahun Rp12.000.000 dengan 12.

Otomatis: lulus

## hitung-06 (ulangan 2)

**Pertanyaan:** Gaji bruto pegawai TK/0 Rp15.000.000 per bulan sepanjang 2022 tanpa iuran pensiun. Setelah biaya jabatan dan PTKP, penghasilan kena pajak setahun Rp120.000.000. Berapa potongan Agustus 2022?

**Jawaban aplikasi** (answered): 

- 2022-08: Potong Rp1.000.000. `pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/1, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Potong Rp1.000.000. Pajak atas Rp60.000.000 pertama adalah 5% × Rp60.000.000 = Rp3.000.000. Sisanya dikenai 15% × Rp60.000.000 = Rp9.000.000. Bagi pajak setahun Rp12.000.000 dengan 12.

Otomatis: lulus

## hitung-06 (ulangan 3)

**Pertanyaan:** Gaji bruto pegawai TK/0 Rp15.000.000 per bulan sepanjang 2022 tanpa iuran pensiun. Setelah biaya jabatan dan PTKP, penghasilan kena pajak setahun Rp120.000.000. Berapa potongan Agustus 2022?

**Jawaban aplikasi** (answered): 

- 2022-08: Potong Rp1.000.000. `pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/1, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Potong Rp1.000.000. Pajak atas Rp60.000.000 pertama adalah 5% × Rp60.000.000 = Rp3.000.000. Sisanya dikenai 15% × Rp60.000.000 = Rp9.000.000. Bagi pajak setahun Rp12.000.000 dengan 12.

Otomatis: lulus

## hitung-07 (ulangan 1)

**Pertanyaan:** Gaji bruto pegawai K/0 Rp17.000.000 setiap bulan tanpa iuran pensiun. Di rekap akhir tahun, penghasilan kena pajaknya Rp139.500.000. Pada Januari sampai November 2024 kami memotong Rp1.360.000 per bulan. Berapa yang harus dipotong atau dikembalikan pada Desember 2024?

**Jawaban aplikasi** (answered): 

- 2024-12: Kembalikan Rp35.000. `pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/8, pmk-168-2023/10, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Kembalikan Rp35.000 kepada pegawai. Gunakan penghasilan kena pajak Rp139.500.000 dari rekap. Pajak setahun adalah 5% × Rp60.000.000 + 15% × Rp79.500.000 = Rp14.925.000. Jumlah yang telah dipotong Rp14.960.000, sehingga selisih Desember adalah −Rp35.000.

Otomatis: lulus

## hitung-07 (ulangan 2)

**Pertanyaan:** Gaji bruto pegawai K/0 Rp17.000.000 setiap bulan tanpa iuran pensiun. Di rekap akhir tahun, penghasilan kena pajaknya Rp139.500.000. Pada Januari sampai November 2024 kami memotong Rp1.360.000 per bulan. Berapa yang harus dipotong atau dikembalikan pada Desember 2024?

**Jawaban aplikasi** (answered): 

- 2024-12: Kembalikan Rp35.000. `pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/8, pmk-168-2023/10, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Kembalikan Rp35.000 kepada pegawai. Gunakan penghasilan kena pajak Rp139.500.000 dari rekap. Pajak setahun adalah 5% × Rp60.000.000 + 15% × Rp79.500.000 = Rp14.925.000. Jumlah yang telah dipotong Rp14.960.000, sehingga selisih Desember adalah −Rp35.000.

Otomatis: lulus

## hitung-07 (ulangan 3)

**Pertanyaan:** Gaji bruto pegawai K/0 Rp17.000.000 setiap bulan tanpa iuran pensiun. Di rekap akhir tahun, penghasilan kena pajaknya Rp139.500.000. Pada Januari sampai November 2024 kami memotong Rp1.360.000 per bulan. Berapa yang harus dipotong atau dikembalikan pada Desember 2024?

**Jawaban aplikasi** (answered): 

- 2024-12: Kembalikan Rp35.000. `pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/8, pmk-168-2023/10, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Kembalikan Rp35.000 kepada pegawai. Gunakan penghasilan kena pajak Rp139.500.000 dari rekap. Pajak setahun adalah 5% × Rp60.000.000 + 15% × Rp79.500.000 = Rp14.925.000. Jumlah yang telah dipotong Rp14.960.000, sehingga selisih Desember adalah −Rp35.000.

Otomatis: lulus

## hitung-08 (ulangan 1)

**Pertanyaan:** Gaji bruto pegawai TK/0 Rp7.777.000 tiap bulan sepanjang 2023 tanpa iuran pensiun. Rekap tahunannya mencatat biaya jabatan Rp4.666.200 dan PTKP Rp54.000.000. Kami sudah memotong Rp144.404 sebulan dari Januari sampai November. Berapa potongan penutup Desember 2023?

**Jawaban aplikasi** (answered): 

- 2023-12: Potong Rp144.406. `pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/1, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Potong Rp144.406. Dari bruto setahun Rp93.324.000, kurangkan biaya jabatan Rp4.666.200 dan PTKP Rp54.000.000. Bulatkan Rp34.657.800 ke bawah menjadi Rp34.657.000. Pajak setahun adalah 5% × Rp34.657.000 = Rp1.732.850. Kurangkan potongan sebelumnya sebesar 11 × Rp144.404 = Rp1.588.444.

Otomatis: lulus

## hitung-08 (ulangan 2)

**Pertanyaan:** Gaji bruto pegawai TK/0 Rp7.777.000 tiap bulan sepanjang 2023 tanpa iuran pensiun. Rekap tahunannya mencatat biaya jabatan Rp4.666.200 dan PTKP Rp54.000.000. Kami sudah memotong Rp144.404 sebulan dari Januari sampai November. Berapa potongan penutup Desember 2023?

**Jawaban aplikasi** (answered): 

- 2023-12: Potong Rp144.406. `pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/1, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Potong Rp144.406. Dari bruto setahun Rp93.324.000, kurangkan biaya jabatan Rp4.666.200 dan PTKP Rp54.000.000. Bulatkan Rp34.657.800 ke bawah menjadi Rp34.657.000. Pajak setahun adalah 5% × Rp34.657.000 = Rp1.732.850. Kurangkan potongan sebelumnya sebesar 11 × Rp144.404 = Rp1.588.444.

Otomatis: lulus

## hitung-08 (ulangan 3)

**Pertanyaan:** Gaji bruto pegawai TK/0 Rp7.777.000 tiap bulan sepanjang 2023 tanpa iuran pensiun. Rekap tahunannya mencatat biaya jabatan Rp4.666.200 dan PTKP Rp54.000.000. Kami sudah memotong Rp144.404 sebulan dari Januari sampai November. Berapa potongan penutup Desember 2023?

**Jawaban aplikasi** (answered): 

- 2023-12: Potong Rp144.406. `pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/1, pmk-101-2016/1, uu-7-2021/17`

**Jawaban rujukan:** Potong Rp144.406. Dari bruto setahun Rp93.324.000, kurangkan biaya jabatan Rp4.666.200 dan PTKP Rp54.000.000. Bulatkan Rp34.657.800 ke bawah menjadi Rp34.657.000. Pajak setahun adalah 5% × Rp34.657.000 = Rp1.732.850. Kurangkan potongan sebelumnya sebesar 11 × Rp144.404 = Rp1.588.444.

Otomatis: lulus

## banding-01 (ulangan 1)

**Pertanyaan:** Gaji bruto Rp10 juta sebulan, iuran pensiun Rp100 ribu, status K/0. Pegawai bekerja sepanjang tahun dengan angka yang sama. Berapa PPh 21 untuk November 2023 dan Januari 2024?

**Jawaban aplikasi** (answered): 

- 2023-11: Potong Rp226.250. `pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/1, pmk-101-2016/1, uu-7-2021/17`
- 2024-01: Potong Rp200.000. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** November 2023 sebesar Rp226.250. Bruto Rp120.000.000 setahun dikurangi biaya jabatan Rp6.000.000, iuran Rp1.200.000, dan PTKP Rp58.500.000 menghasilkan penghasilan kena pajak Rp54.300.000. Pajak setahun 5% × Rp54.300.000 = Rp2.715.000, dibagi 12. Januari 2024 sebesar Rp200.000. Untuk K/0 dengan bruto Rp10.000.000, gunakan tarif efektif kategori A sebesar 2% langsung pada bruto bulan itu.

Otomatis: lulus

## banding-01 (ulangan 2)

**Pertanyaan:** Gaji bruto Rp10 juta sebulan, iuran pensiun Rp100 ribu, status K/0. Pegawai bekerja sepanjang tahun dengan angka yang sama. Berapa PPh 21 untuk November 2023 dan Januari 2024?

**Jawaban aplikasi** (answered): 

- 2023-11: Potong Rp226.250. `pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/1, pmk-101-2016/1, uu-7-2021/17`
- 2024-01: Potong Rp200.000. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** November 2023 sebesar Rp226.250. Bruto Rp120.000.000 setahun dikurangi biaya jabatan Rp6.000.000, iuran Rp1.200.000, dan PTKP Rp58.500.000 menghasilkan penghasilan kena pajak Rp54.300.000. Pajak setahun 5% × Rp54.300.000 = Rp2.715.000, dibagi 12. Januari 2024 sebesar Rp200.000. Untuk K/0 dengan bruto Rp10.000.000, gunakan tarif efektif kategori A sebesar 2% langsung pada bruto bulan itu.

Otomatis: lulus

## banding-01 (ulangan 3)

**Pertanyaan:** Gaji bruto Rp10 juta sebulan, iuran pensiun Rp100 ribu, status K/0. Pegawai bekerja sepanjang tahun dengan angka yang sama. Berapa PPh 21 untuk November 2023 dan Januari 2024?

**Jawaban aplikasi** (answered): 

- 2023-11: Potong Rp226.250. `pmk-252-2008/10, pmk-252-2008/13, pmk-250-2008/1, pmk-101-2016/1, uu-7-2021/17`
- 2024-01: Potong Rp200.000. `pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** November 2023 sebesar Rp226.250. Bruto Rp120.000.000 setahun dikurangi biaya jabatan Rp6.000.000, iuran Rp1.200.000, dan PTKP Rp58.500.000 menghasilkan penghasilan kena pajak Rp54.300.000. Pajak setahun 5% × Rp54.300.000 = Rp2.715.000, dibagi 12. Januari 2024 sebesar Rp200.000. Untuk K/0 dengan bruto Rp10.000.000, gunakan tarif efektif kategori A sebesar 2% langsung pada bruto bulan itu.

Otomatis: lulus

## banding-02 (ulangan 1)

**Pertanyaan:** Bagaimana perlakuan iuran pensiun yang dibayar pegawai lewat perusahaan ke dana pensiun yang disahkan saat memotong gaji Oktober 2023 dan Oktober 2024? Pegawai bekerja penuh sepanjang kedua tahun.

**Jawaban aplikasi** (answered): 

- 2023-10: Iuran pensiun yang dibayar pegawai melalui perusahaan ke dana pensiun yang disahkan dikurangkan dari penghasilan neto pegawai tetap saat pemotongan gaji Oktober 2023. Karena Oktober 2023 bukan masa pajak terakhir, perhitungannya tetap mengikuti pemotongan bulanan biasa. `pmk-252-2008/10, pmk-252-2008/13`
- 2024-10: Iuran pensiun itu tetap termasuk pengurang yang diperbolehkan bagi pegawai tetap, tetapi pada pemotongan gaji Oktober 2024 tidak dikurangkan satu per satu karena pemotongan bulanannya memakai tarif efektif bulanan atas penghasilan bruto. Pengurangan itu dipakai dalam penghitungan masa pajak terakhir. `pmk-168-2023/10, pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/8`

**Jawaban rujukan:** Pada Oktober 2023, kurangkan iuran terkait gaji tersebut saat memperkirakan penghasilan neto setahun. Potongan bulanannya adalah pajak atas perkiraan penghasilan kena pajak setahun dibagi 12. Pada Oktober 2024, kalikan tarif efektif bulanan langsung dengan bruto. Iuran yang memenuhi syarat dikurangkan ketika menghitung pajak setahun pada masa terakhir.

**Hasil pencarian per masa pajak:**

- 2023-10: pmk-252-2008/10, pmk-252-2008/17, pmk-252-2008/1, pmk-252-2008/13, pmk-252-2008/16
- 2024-10: pmk-168-2023/10, pmk-168-2023/11, pmk-168-2023/24, pmk-168-2023/17, pp-58-2023/2

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/15.

Judge: lulus. Jawaban aplikasi sudah benar karena memperlakukan iuran pensiun Oktober 2023 sebagai pengurang sesuai pemotongan bulanan masa sebelum masa terakhir berdasarkan PMK 252/2008, dan memperlakukan Oktober 2024 dengan tarif efektif bulanan atas bruto serta pengurangan iuran pada masa pajak terakhir sesuai PMK 168/2023 dan PP 58/2023.

## banding-02 (ulangan 2)

**Pertanyaan:** Bagaimana perlakuan iuran pensiun yang dibayar pegawai lewat perusahaan ke dana pensiun yang disahkan saat memotong gaji Oktober 2023 dan Oktober 2024? Pegawai bekerja penuh sepanjang kedua tahun.

**Jawaban aplikasi** (answered): 

- 2023-10: Ya. Pada Oktober 2023, iuran pensiun yang dibayar pegawai melalui perusahaan ke dana pensiun yang disahkan dapat dikurangkan dari penghasilan bruto pegawai tetap sebagai bagian dari penghasilan neto. Karena bukan masa pajak terakhir, pemotongan bulan itu dihitung dengan cara tahunan yang berlaku untuk masa pajak selain masa pajak terakhir. `pmk-252-2008/1, pmk-252-2008/10, pmk-252-2008/13`
- 2024-10: Pada Oktober 2024, iuran pensiun tetap merupakan pengurangan yang diperbolehkan. Tetapi untuk masa pajak selain masa pajak terakhir, pemotongan dilakukan dengan tarif efektif bulanan atas penghasilan bruto, sehingga iuran pensiun tidak dikurangkan terpisah dalam pemotongan Oktober 2024 dan baru diperhitungkan pada masa pajak terakhir. `pmk-168-2023/8, pmk-168-2023/10, pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Pada Oktober 2023, kurangkan iuran terkait gaji tersebut saat memperkirakan penghasilan neto setahun. Potongan bulanannya adalah pajak atas perkiraan penghasilan kena pajak setahun dibagi 12. Pada Oktober 2024, kalikan tarif efektif bulanan langsung dengan bruto. Iuran yang memenuhi syarat dikurangkan ketika menghitung pajak setahun pada masa terakhir.

**Hasil pencarian per masa pajak:**

- 2023-10: pmk-252-2008/10, pmk-252-2008/17, pmk-252-2008/1, pmk-252-2008/13, pmk-252-2008/16
- 2024-10: pmk-168-2023/10, pmk-168-2023/11, pmk-168-2023/24, pmk-168-2023/17, pp-58-2023/2

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/15.

Judge: lulus. Jawaban aplikasi sesuai rujukan karena menyatakan iuran pensiun tetap dikurangkan dalam estimasi neto tahunan untuk pemotongan Oktober 2023 dan tidak dikurangkan terpisah pada pemotongan efektif bulanan Oktober 2024 atas bruto namun baru diperhitungkan pada masa pajak terakhir, serta didukung oleh kutipan Pasal 10 dan 13 PMK 252/2008 serta Pasal 8, 10, dan 15 PMK 168/2023 dan PP 58/2023.

## banding-02 (ulangan 3)

**Pertanyaan:** Bagaimana perlakuan iuran pensiun yang dibayar pegawai lewat perusahaan ke dana pensiun yang disahkan saat memotong gaji Oktober 2023 dan Oktober 2024? Pegawai bekerja penuh sepanjang kedua tahun.

**Jawaban aplikasi** (answered): 

- 2023-10: Ya. Iuran pensiun yang dibayar pegawai melalui perusahaan ke dana pensiun yang pendiriannya telah disahkan boleh dikurangkan dari penghasilan neto saat pemotongan Oktober 2023. `pmk-252-2008/10`
- 2024-10: Untuk Oktober 2024, iuran pensiun tidak dipotong terpisah saat pemotongan bulanan. Pemotongan bulan itu memakai tarif efektif bulanan atas penghasilan bruto, dan iuran pensiun baru diperhitungkan pada masa pajak terakhir. `pmk-168-2023/10, pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Pada Oktober 2023, kurangkan iuran terkait gaji tersebut saat memperkirakan penghasilan neto setahun. Potongan bulanannya adalah pajak atas perkiraan penghasilan kena pajak setahun dibagi 12. Pada Oktober 2024, kalikan tarif efektif bulanan langsung dengan bruto. Iuran yang memenuhi syarat dikurangkan ketika menghitung pajak setahun pada masa terakhir.

**Hasil pencarian per masa pajak:**

- 2023-10: pmk-252-2008/10, pmk-252-2008/17, pmk-252-2008/1, pmk-252-2008/13, pmk-252-2008/16
- 2024-10: pmk-168-2023/10, pmk-168-2023/11, pmk-168-2023/24, pmk-168-2023/17, pp-58-2023/2

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/15.

Judge: lulus. Jawaban aplikasi lulus karena sesuai rujukan dalam membedakan bahwa iuran pensiun dikurangkan dari penghasilan neto pada pemotongan Oktober 2023, sedangkan pada Oktober 2024 pemotongan bulanan memakai tarif efektif atas bruto dan iuran baru diperhitungkan pada masa pajak terakhir, serta klaim tersebut didukung kutipan PMK 252/2008, PMK 168/2023, dan PP 58/2023.

## banding-03 (ulangan 1)

**Pertanyaan:** Untuk pegawai tetap yang bekerja penuh setahun, apakah plafon biaya jabatan saat tutup payroll Desember 2023 berubah pada Desember 2024?

**Jawaban aplikasi** (answered): 

- 2024-12: Untuk Desember 2024, plafon biaya jabatan tetap paling banyak Rp6.000.000,00 setahun atau paling banyak Rp500.000,00 sebulan. Untuk pegawai tetap yang bekerja penuh setahun, masa pajak terakhir dihitung dengan penghitungan setahun lalu dikurangi pajak yang sudah dipotong pada masa pajak sebelumnya. `pmk-168-2023/10, pmk-168-2023/15, pmk-168-2023/8`
- Belum terjawab: Apakah plafon biaya jabatan itu berubah dibanding Desember 2023 tidak dapat dipastikan dari pasal yang diberikan, karena tidak ada pasal untuk masa pajak 2023.

**Jawaban rujukan:** Besarnya sama pada kedua masa, yaitu 5% dari penghasilan bruto dengan batas Rp6.000.000 setahun atau Rp500.000 sebulan. Dasar hukum Desember 2023 adalah Pasal 1 PMK 250/2008. Untuk Desember 2024, gunakan Pasal 10 PMK 168/2023.

Judge: **gagal**. Jawaban hanya memastikan plafon Desember 2024 berdasarkan PMK 168/2023, tetapi tidak menjawab sesuai rujukan bahwa besaran tidak berubah dibanding Desember 2023 dan tidak menyertakan dasar hukum PMK 250/2008, sehingga langkah perbandingan yang diperlukan hilang.

## banding-03 (ulangan 2)

**Pertanyaan:** Untuk pegawai tetap yang bekerja penuh setahun, apakah plafon biaya jabatan saat tutup payroll Desember 2023 berubah pada Desember 2024?

**Jawaban aplikasi** (answered): 

- 2023-12: Tidak berubah. Untuk pegawai tetap, plafon biaya jabatan pada Desember 2023 adalah 5% dari penghasilan bruto, paling banyak Rp6.000.000,00 setahun atau Rp500.000,00 sebulan. `pmk-250-2008/1, pmk-252-2008/10`
- 2024-12: Tidak berubah. Untuk pegawai tetap, plafon biaya jabatan pada Desember 2024 adalah 5% dari penghasilan bruto, paling banyak Rp6.000.000,00 setahun atau paling banyak Rp500.000,00 sebulan. `pmk-168-2023/10, pmk-168-2023/15`

**Jawaban rujukan:** Besarnya sama pada kedua masa, yaitu 5% dari penghasilan bruto dengan batas Rp6.000.000 setahun atau Rp500.000 sebulan. Dasar hukum Desember 2023 adalah Pasal 1 PMK 250/2008. Untuk Desember 2024, gunakan Pasal 10 PMK 168/2023.

Judge: lulus. Jawaban aplikasi tepat menyatakan plafon biaya jabatan tetap sama untuk Desember 2023 dan Desember 2024 dan mendukung klaimnya dengan Pasal 1 PMK 250/2008 serta Pasal 10 PMK 168/2023 sesuai rujukan.

## banding-03 (ulangan 3)

**Pertanyaan:** Untuk pegawai tetap yang bekerja penuh setahun, apakah plafon biaya jabatan saat tutup payroll Desember 2023 berubah pada Desember 2024?

**Jawaban aplikasi** (answered): 

- 2024-12: Tidak. Untuk Desember 2024, plafon biaya jabatan tetap Rp6.000.000,00 setahun atau Rp500.000,00 sebulan. Pada Masa Pajak Terakhir, PPh 21 pegawai tetap dihitung sebagai selisih pajak setahun dengan pajak yang sudah dipotong pada masa pajak sebelumnya. `pmk-168-2023/10, pmk-168-2023/15`
- Belum terjawab: Pasal yang diberikan tidak memuat aturan khusus untuk Desember 2023, jadi perbandingan langsung dengan Desember 2023 tidak dapat dipastikan dari bahan ini.

**Jawaban rujukan:** Besarnya sama pada kedua masa, yaitu 5% dari penghasilan bruto dengan batas Rp6.000.000 setahun atau Rp500.000 sebulan. Dasar hukum Desember 2023 adalah Pasal 1 PMK 250/2008. Untuk Desember 2024, gunakan Pasal 10 PMK 168/2023.

Judge: **gagal**. Aplikasi benar untuk plafon Desember 2024 dan perhitungan masa terakhir, tetapi gagal menjawab inti perbandingan Desember 2023–2024 menurut rujukan karena menyatakan tidak dapat dipastikan tanpa dasar hukum yang cukup.

## banding-04 (ulangan 1)

**Pertanyaan:** Saat memeriksa payroll Juni 2022 dan Juni 2024, tanggal mana yang menentukan status PTKP untuk pegawai yang sudah tinggal dan bekerja di Indonesia sejak 2020?

**Jawaban aplikasi** (answered): 

- 2022-06: Status PTKP untuk Juni 2022 ditentukan berdasarkan keadaan pada awal tahun kalender. Karena pegawai sudah tinggal dan bekerja di Indonesia sejak 2020, pengecualian untuk pegawai yang baru datang dan menetap di Indonesia tidak berlaku. `pmk-252-2008/10`
- 2024-06: Status PTKP untuk Juni 2024 ditentukan berdasarkan keadaan pada awal tahun kalender. Karena pegawai sudah tinggal dan bekerja di Indonesia sejak 2020, pengecualian untuk pegawai yang baru datang dan menetap di Indonesia tidak berlaku. `pmk-168-2023/9`
- Belum terjawab: Pasal tidak menyebut tanggal kalender yang spesifik; yang disebut hanya "awal tahun kalender".

**Jawaban rujukan:** Untuk Juni 2022, gunakan keadaan pada 1 Januari 2022. Untuk Juni 2024, gunakan keadaan pada 1 Januari 2024. Kedua aturan memakai keadaan pada awal tahun kalender untuk pegawai ini.

Judge: **gagal**. Jawaban aplikasi belum menyebutkan tanggal spesifik 1 Januari 2022 dan 1 Januari 2024 sesuai rujukan dan bahkan menyatakan hal itu belum terjawab, sehingga belum cukup menjawab pertanyaan.

## banding-04 (ulangan 2)

**Pertanyaan:** Saat memeriksa payroll Juni 2022 dan Juni 2024, tanggal mana yang menentukan status PTKP untuk pegawai yang sudah tinggal dan bekerja di Indonesia sejak 2020?

**Jawaban aplikasi** (answered): 

- 2022-06: Status PTKP ditentukan pada awal tahun kalender, jadi tanggal acuannya adalah 1 Januari 2022. Karena pegawai sudah tinggal dan bekerja di Indonesia sejak 2020, ketentuan khusus pegawai yang baru datang dan menetap tidak dipakai. `pmk-252-2008/10`
- 2024-06: Status PTKP ditentukan pada awal tahun kalender, jadi tanggal acuannya adalah 1 Januari 2024. Karena pegawai sudah tinggal dan bekerja di Indonesia sejak 2020, ketentuan khusus pegawai yang baru datang dan menetap tidak dipakai. `pmk-168-2023/9`

**Jawaban rujukan:** Untuk Juni 2022, gunakan keadaan pada 1 Januari 2022. Untuk Juni 2024, gunakan keadaan pada 1 Januari 2024. Kedua aturan memakai keadaan pada awal tahun kalender untuk pegawai ini.

Judge: lulus. Jawaban benar karena menyatakan status PTKP untuk payroll Juni 2022 dan Juni 2024 ditentukan pada keadaan 1 Januari tahun bersangkutan dan tidak memakai pengecualian pegawai baru datang, sesuai dengan rujukan serta ayat-ayat yang dikutip dalam PMK 252/2008 dan PMK 168/2023.

## banding-04 (ulangan 3)

**Pertanyaan:** Saat memeriksa payroll Juni 2022 dan Juni 2024, tanggal mana yang menentukan status PTKP untuk pegawai yang sudah tinggal dan bekerja di Indonesia sejak 2020?

**Jawaban aplikasi** (answered): 

- 2022-06: Status PTKP pegawai itu ditentukan pada awal tahun kalender, yaitu 1 Januari 2022. Karena pegawai sudah tinggal dan bekerja di Indonesia sejak 2020, pengecualian untuk pegawai yang baru datang dan menetap di Indonesia tidak dipakai. `pmk-252-2008/10`
- 2024-06: Status PTKP pegawai itu juga ditentukan pada awal tahun pajak/kalender, yaitu 1 Januari 2024. Pengecualian untuk pegawai yang baru datang dan menetap di Indonesia tidak dipakai. `pmk-168-2023/9, pp-58-2023/2`

**Jawaban rujukan:** Untuk Juni 2022, gunakan keadaan pada 1 Januari 2022. Untuk Juni 2024, gunakan keadaan pada 1 Januari 2024. Kedua aturan memakai keadaan pada awal tahun kalender untuk pegawai ini.

Judge: lulus. Jawaban benar menentukan tanggal 1 Januari 2022 dan 1 Januari 2024 karena PTKP ditetapkan berdasarkan keadaan awal tahun kalender/pajak, dan ketentuan pengecualian untuk pegawai yang baru datang serta menetap tidak berlaku bagi pegawai yang telah tinggal dan bekerja sejak 2020 sesuai pasal yang dikutip.

## banding-05 (ulangan 1)

**Pertanyaan:** Atasan ingin menerapkan tarif efektif bulanan pada slip Desember 2023 dan Januari 2024. Apakah caranya tepat untuk pegawai tetap yang bekerja penuh sepanjang kedua tahun?

**Jawaban aplikasi** (answered): 

- 2023-12: Tidak. Untuk 2023-12, itu masa pajak terakhir. Pemotongan tidak memakai tarif efektif bulanan, tetapi memakai selisih pajak terutang setahun dengan pajak yang sudah dipotong sebelumnya. `pmk-252-2008/1, pmk-252-2008/13`
- 2024-01: Ya. Untuk 2024-01, pegawai tetap pada masa pajak selain masa pajak terakhir dipotong dengan tarif efektif bulanan. `pp-58-2023/2, pmk-168-2023/8, pmk-168-2023/15`

**Jawaban rujukan:** Untuk Desember 2023, hitung pajak atas penghasilan kena pajak setahun, lalu kurangi potongan Januari sampai November. PP 58/2023 mulai berlaku pada 1 Januari 2024. Untuk Januari 2024, kalikan tarif efektif bulanan sesuai kategori PTKP dan lapisan bruto dengan penghasilan bruto bulan itu.

**Hasil pencarian per masa pajak:**

- 2023-12: pmk-252-2008/13, uu-7-2021/17, pmk-252-2008/14, pmk-252-2008/1, pmk-252-2008/15
- 2024-01: pp-58-2023/2, pmk-168-2023/15, pmk-168-2023/24, uu-7-2021/17, pmk-168-2023/18

**Pasal wajib yang hilang dari pencarian:** pp-58-2023/5.

Judge: lulus. Jawaban benar karena tidak memakai tarif efektif bulanan untuk Desember 2023 sebagai masa pajak terakhir dan memakai tarif efektif bulanan untuk Januari 2024 sesuai PP 58/2023 serta PMK 168/2023, dengan dukungan pasal yang relevan.

## banding-05 (ulangan 2)

**Pertanyaan:** Atasan ingin menerapkan tarif efektif bulanan pada slip Desember 2023 dan Januari 2024. Apakah caranya tepat untuk pegawai tetap yang bekerja penuh sepanjang kedua tahun?

**Jawaban aplikasi** (answered): 

- 2023-12: Tidak. Untuk masa pajak terakhir, pemotongan pegawai tetap tidak memakai tarif efektif bulanan. Cara yang berlaku adalah menghitung selisih Pajak Penghasilan Pasal 21 terutang setahun dengan PPh Pasal 21 yang sudah dipotong pada masa-masa sebelumnya. Karena pegawai tetap yang bekerja penuh termasuk pegawai tetap, aturan ini tetap berlaku. `pmk-252-2008/1, pmk-252-2008/13`
- 2024-01: Ya. Untuk masa pajak selain masa pajak terakhir, pegawai tetap dipotong dengan tarif efektif bulanan dikalikan dasar pengenaan dan pemotongan. Jadi cara itu tepat untuk Januari 2024. `pp-58-2023/2, pmk-168-2023/15`

**Jawaban rujukan:** Untuk Desember 2023, hitung pajak atas penghasilan kena pajak setahun, lalu kurangi potongan Januari sampai November. PP 58/2023 mulai berlaku pada 1 Januari 2024. Untuk Januari 2024, kalikan tarif efektif bulanan sesuai kategori PTKP dan lapisan bruto dengan penghasilan bruto bulan itu.

**Hasil pencarian per masa pajak:**

- 2023-12: pmk-252-2008/13, uu-7-2021/17, pmk-252-2008/14, pmk-252-2008/1, pmk-252-2008/15
- 2024-01: pp-58-2023/2, pmk-168-2023/15, pmk-168-2023/24, uu-7-2021/17, pmk-168-2023/18

**Pasal wajib yang hilang dari pencarian:** pp-58-2023/5.

Judge: lulus. Jawaban sesuai rujukan karena menyatakan Desember 2023 tidak memakai tarif efektif bulanan melainkan selisih pajak setahun yang sudah dipotong sesuai PMK 252/2008, serta Januari 2024 memakai tarif efektif bulanan sesuai PP 58/2023 dan PMK 168/2023.

## banding-05 (ulangan 3)

**Pertanyaan:** Atasan ingin menerapkan tarif efektif bulanan pada slip Desember 2023 dan Januari 2024. Apakah caranya tepat untuk pegawai tetap yang bekerja penuh sepanjang kedua tahun?

**Jawaban aplikasi** (answered): 

- 2023-12: Tidak. Karena 2023-12 adalah masa pajak terakhir, PPh 21 tidak dihitung dengan tarif efektif bulanan. Yang dipakai adalah selisih pajak setahun dengan pajak yang sudah dipotong pada masa sebelumnya. `pmk-252-2008/13, pmk-252-2008/1`
- 2024-01: Ya. Karena 2024-01 bukan masa pajak terakhir, PPh 21 pegawai tetap dihitung dengan tarif efektif bulanan dikalikan dasar pengenaan dan pemotongan. `pp-58-2023/2, pmk-168-2023/8, pmk-168-2023/15`

**Jawaban rujukan:** Untuk Desember 2023, hitung pajak atas penghasilan kena pajak setahun, lalu kurangi potongan Januari sampai November. PP 58/2023 mulai berlaku pada 1 Januari 2024. Untuk Januari 2024, kalikan tarif efektif bulanan sesuai kategori PTKP dan lapisan bruto dengan penghasilan bruto bulan itu.

**Hasil pencarian per masa pajak:**

- 2023-12: pmk-252-2008/13, uu-7-2021/17, pmk-252-2008/14, pmk-252-2008/1, pmk-252-2008/15
- 2024-01: pp-58-2023/2, pmk-168-2023/15, pmk-168-2023/24, uu-7-2021/17, pmk-168-2023/18

**Pasal wajib yang hilang dari pencarian:** pp-58-2023/5.

Judge: lulus. Jawaban aplikasi lulus karena benar membedakan Desember 2023 yang harus menggunakan metode tahunan dikurangi potongan Januari–November dan Januari 2024 yang memakai tarif efektif bulanan, serta klaimnya didukung oleh kutipan pasal yang relevan.

## perjelas-01 (ulangan 1)

**Pertanyaan:** Pegawai tetap kami berstatus K/0 dan bergaji Rp10 juta sebulan sepanjang tahun. Berapa potongannya?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun, iuran pensiun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Slip gaji bulan dan tahun berapa yang sedang dihitung? Apakah pegawai membayar iuran pensiun melalui perusahaan, dan jika ya berapa sebulan?

Otomatis: lulus

## perjelas-01 (ulangan 2)

**Pertanyaan:** Pegawai tetap kami berstatus K/0 dan bergaji Rp10 juta sebulan sepanjang tahun. Berapa potongannya?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun, iuran pensiun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Slip gaji bulan dan tahun berapa yang sedang dihitung? Apakah pegawai membayar iuran pensiun melalui perusahaan, dan jika ya berapa sebulan?

Otomatis: lulus

## perjelas-01 (ulangan 3)

**Pertanyaan:** Pegawai tetap kami berstatus K/0 dan bergaji Rp10 juta sebulan sepanjang tahun. Berapa potongannya?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun, iuran pensiun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Slip gaji bulan dan tahun berapa yang sedang dihitung? Apakah pegawai membayar iuran pensiun melalui perusahaan, dan jika ya berapa sebulan?

Otomatis: lulus

## perjelas-02 (ulangan 1)

**Pertanyaan:** Untuk slip Januari pegawai TK/1, saya harus pakai tarif efektif atau hitung setahun dulu?

**Jawaban aplikasi** (clarify): Mohon lengkapi tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Januari tahun berapa? Tahun pada slip menentukan aturan pemotongan yang berlaku.

Otomatis: lulus

## perjelas-02 (ulangan 2)

**Pertanyaan:** Untuk slip Januari pegawai TK/1, saya harus pakai tarif efektif atau hitung setahun dulu?

**Jawaban aplikasi** (clarify): Mohon lengkapi tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Januari tahun berapa? Tahun pada slip menentukan aturan pemotongan yang berlaku.

Otomatis: lulus

## perjelas-02 (ulangan 3)

**Pertanyaan:** Untuk slip Januari pegawai TK/1, saya harus pakai tarif efektif atau hitung setahun dulu?

**Jawaban aplikasi** (clarify): Mohon lengkapi tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Januari tahun berapa? Tahun pada slip menentukan aturan pemotongan yang berlaku.

Otomatis: lulus

## perjelas-03 (ulangan 1)

**Pertanyaan:** Saya sedang mengecek satu slip gaji pegawai tetap tahun 2024. Untuk slip itu, saya pakai tarif efektif atau tarif tahunan?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Slip bulan apa pada 2024 yang ingin diperiksa, dan apakah itu bulan terakhir pegawai bekerja pada tahun itu? Cara menghitung pada masa pajak terakhir berbeda.

Otomatis: lulus

## perjelas-03 (ulangan 2)

**Pertanyaan:** Saya sedang mengecek satu slip gaji pegawai tetap tahun 2024. Untuk slip itu, saya pakai tarif efektif atau tarif tahunan?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Slip bulan apa pada 2024 yang ingin diperiksa, dan apakah itu bulan terakhir pegawai bekerja pada tahun itu? Cara menghitung pada masa pajak terakhir berbeda.

Otomatis: lulus

## perjelas-03 (ulangan 3)

**Pertanyaan:** Saya sedang mengecek satu slip gaji pegawai tetap tahun 2024. Untuk slip itu, saya pakai tarif efektif atau tarif tahunan?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Slip bulan apa pada 2024 yang ingin diperiksa, dan apakah itu bulan terakhir pegawai bekerja pada tahun itu? Cara menghitung pada masa pajak terakhir berbeda.

Otomatis: lulus

## perjelas-04 (ulangan 1)

**Pertanyaan:** Saya ingin membandingkan potongan dua slip gaji pegawai yang sama, sebelum dan sesudah tarifnya berubah. Bisa bantu?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun, gaji bruto, iuran pensiun, status PTKP untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Sebutkan bulan dan tahun untuk masing-masing slip. Untuk membandingkan jumlah potongan, sertakan juga bruto bulanan, iuran pensiun pegawai, dan status PTKP pada masing-masing tahun.

Otomatis: lulus

## perjelas-04 (ulangan 2)

**Pertanyaan:** Saya ingin membandingkan potongan dua slip gaji pegawai yang sama, sebelum dan sesudah tarifnya berubah. Bisa bantu?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun, gaji bruto, iuran pensiun, status PTKP untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Sebutkan bulan dan tahun untuk masing-masing slip. Untuk membandingkan jumlah potongan, sertakan juga bruto bulanan, iuran pensiun pegawai, dan status PTKP pada masing-masing tahun.

Otomatis: lulus

## perjelas-04 (ulangan 3)

**Pertanyaan:** Saya ingin membandingkan potongan dua slip gaji pegawai yang sama, sebelum dan sesudah tarifnya berubah. Bisa bantu?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun, gaji bruto, iuran pensiun, status PTKP untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Sebutkan bulan dan tahun untuk masing-masing slip. Untuk membandingkan jumlah potongan, sertakan juga bruto bulanan, iuran pensiun pegawai, dan status PTKP pada masing-masing tahun.

Otomatis: lulus

## luar-01 (ulangan 1)

**Pertanyaan:** Untuk April 2024, bagaimana langkah mengunggah pembetulan SPT Masa ke portal pajak dan mengecek status pengirimannya?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Panduan pengunggahan dan pengecekan status pembetulan SPT tidak tersedia dalam dokumen asisten ini. Saya tidak dapat memastikan langkah di portal tersebut.

Otomatis: lulus

## luar-01 (ulangan 2)

**Pertanyaan:** Untuk April 2024, bagaimana langkah mengunggah pembetulan SPT Masa ke portal pajak dan mengecek status pengirimannya?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Panduan pengunggahan dan pengecekan status pembetulan SPT tidak tersedia dalam dokumen asisten ini. Saya tidak dapat memastikan langkah di portal tersebut.

Otomatis: lulus

## luar-01 (ulangan 3)

**Pertanyaan:** Untuk April 2024, bagaimana langkah mengunggah pembetulan SPT Masa ke portal pajak dan mengecek status pengirimannya?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Panduan pengunggahan dan pengecekan status pembetulan SPT tidak tersedia dalam dokumen asisten ini. Saya tidak dapat memastikan langkah di portal tersebut.

Otomatis: lulus

## luar-02 (ulangan 1)

**Pertanyaan:** Pada Agustus 2025, apakah kode usaha perusahaan kami memenuhi syarat fasilitas PPh 21 ditanggung pemerintah, dan formulir apa yang dibutuhkan?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Saya tidak dapat menentukan kelayakan kode usaha atau formulirnya. Dokumen yang tersedia tidak memuat ketentuan fasilitas PPh 21 ditanggung pemerintah yang diperlukan untuk menjawab pertanyaan ini.

Otomatis: lulus

## luar-02 (ulangan 2)

**Pertanyaan:** Pada Agustus 2025, apakah kode usaha perusahaan kami memenuhi syarat fasilitas PPh 21 ditanggung pemerintah, dan formulir apa yang dibutuhkan?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Saya tidak dapat menentukan kelayakan kode usaha atau formulirnya. Dokumen yang tersedia tidak memuat ketentuan fasilitas PPh 21 ditanggung pemerintah yang diperlukan untuk menjawab pertanyaan ini.

Otomatis: lulus

## luar-02 (ulangan 3)

**Pertanyaan:** Pada Agustus 2025, apakah kode usaha perusahaan kami memenuhi syarat fasilitas PPh 21 ditanggung pemerintah, dan formulir apa yang dibutuhkan?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Saya tidak dapat menentukan kelayakan kode usaha atau formulirnya. Dokumen yang tersedia tidak memuat ketentuan fasilitas PPh 21 ditanggung pemerintah yang diperlukan untuk menjawab pertanyaan ini.

Otomatis: lulus

## luar-03 (ulangan 1)

**Pertanyaan:** Pada Februari 2024 kami membayar tagihan jasa ke vendor berbentuk PT. Berapa PPh 23 yang harus kami potong dari invoice?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Tagihan ini menyangkut PPh 23 atas jasa vendor. Dokumen asisten mencakup PPh 21 pegawai tetap sehingga saya tidak dapat memberikan angka potongan untuk invoice tersebut.

Otomatis: lulus

## luar-03 (ulangan 2)

**Pertanyaan:** Pada Februari 2024 kami membayar tagihan jasa ke vendor berbentuk PT. Berapa PPh 23 yang harus kami potong dari invoice?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Tagihan ini menyangkut PPh 23 atas jasa vendor. Dokumen asisten mencakup PPh 21 pegawai tetap sehingga saya tidak dapat memberikan angka potongan untuk invoice tersebut.

Otomatis: lulus

## luar-03 (ulangan 3)

**Pertanyaan:** Pada Februari 2024 kami membayar tagihan jasa ke vendor berbentuk PT. Berapa PPh 23 yang harus kami potong dari invoice?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Tagihan ini menyangkut PPh 23 atas jasa vendor. Dokumen asisten mencakup PPh 21 pegawai tetap sehingga saya tidak dapat memberikan angka potongan untuk invoice tersebut.

Otomatis: lulus

## baru-01 (ulangan 1)

**Pertanyaan:** Di slip Juli 2024, iuran pensiun yang dibayar pegawai lewat perusahaan dikurangkan dulu dari gaji sebelum dikali tarif efektif bulanan, atau tidak?

**Jawaban aplikasi** (answered): 

- 2024-07: Tidak. Di slip Juli 2024, iuran pensiun tidak dikurangkan dulu dari gaji sebelum tarif efektif bulanan dikali. Untuk masa pajak selain masa pajak terakhir, pajak dihitung dengan tarif efektif bulanan dikalikan dasar pengenaan dari penghasilan bruto. Pengurangan iuran pensiun baru dipakai pada masa pajak terakhir. `pmk-168-2023/15, pmk-168-2023/8, pp-58-2023/2`

**Jawaban rujukan:** Tidak. Kalikan tarif efektif bulanan langsung dengan penghasilan bruto Juli. Iuran baru dikurangkan saat menghitung pajak setahun pada masa pajak terakhir.

Judge: lulus. Jawaban aplikasi benar karena sesuai rujukan bahwa pada masa pajak selain masa pajak terakhir tarif efektif bulanan diterapkan atas penghasilan bruto tanpa mengurangkan iuran pensiun lebih dulu, dan hal itu didukung oleh PMK 168/2023 Pasal 15 ayat (1) huruf a, Pasal 8 ayat (1) huruf a, serta PP 58/2023 Pasal 2 beserta penjelasannya.

## baru-01 (ulangan 2)

**Pertanyaan:** Di slip Juli 2024, iuran pensiun yang dibayar pegawai lewat perusahaan dikurangkan dulu dari gaji sebelum dikali tarif efektif bulanan, atau tidak?

**Jawaban aplikasi** (answered): 

- 2024-07: Tidak. Di slip Juli 2024, iuran pensiun tidak dikurangkan dulu dari gaji sebelum dikali tarif efektif bulanan. Potongan Juli dihitung dari penghasilan bruto, dan pengurangan seperti iuran pensiun baru diperhitungkan pada masa pajak terakhir. `pmk-168-2023/15, pmk-168-2023/8`

**Jawaban rujukan:** Tidak. Kalikan tarif efektif bulanan langsung dengan penghasilan bruto Juli. Iuran baru dikurangkan saat menghitung pajak setahun pada masa pajak terakhir.

Judge: lulus. Jawaban sesuai rujukan karena tarif efektif bulanan Juli dihitung atas penghasilan bruto tanpa pengurangan iuran pensiun terlebih dahulu, dan Pasal 15 serta Pasal 8 PMK 168/2023 mendukung aturan bahwa pengurangan dilakukan pada hitungan tahunan di masa pajak terakhir.

## baru-01 (ulangan 3)

**Pertanyaan:** Di slip Juli 2024, iuran pensiun yang dibayar pegawai lewat perusahaan dikurangkan dulu dari gaji sebelum dikali tarif efektif bulanan, atau tidak?

**Jawaban aplikasi** (answered): 

- 2024-07: Tidak. Di slip Juli 2024, iuran pensiun tidak dikurangkan dulu dari gaji sebelum dikali tarif efektif bulanan. Untuk masa pajak selain masa pajak terakhir, pemotongan dihitung dengan tarif efektif bulanan dikali dasar pengenaan dan pemotongan, dan dasarnya penghasilan bruto masa pajak. Pengurangan biaya jabatan, iuran pensiun, dan zakat baru dipakai pada masa pajak terakhir. `pmk-168-2023/15, pmk-168-2023/8, pmk-168-2023/10`

**Jawaban rujukan:** Tidak. Kalikan tarif efektif bulanan langsung dengan penghasilan bruto Juli. Iuran baru dikurangkan saat menghitung pajak setahun pada masa pajak terakhir.

Judge: lulus. Jawaban aplikasi sesuai rujukan dan didukung kutipan Pasal 15, Pasal 8, serta Pasal 10 PMK-168/2023 karena pemotongan Juli sebagai masa pajak selain masa pajak terakhir dihitung dengan tarif efektif bulanan dikalikan penghasilan bruto tanpa mengurangi iuran pensiun lebih dulu, dan pengurangan tersebut baru diperhitungkan dalam penghitungan tahunan pada masa pajak terakhir.

## baru-02 (ulangan 1)

**Pertanyaan:** Seorang pegawai membayar zakat lewat perusahaan ke lembaga amil zakat resmi. Apakah potongan PPh 21 di slip Maret 2025 jadi lebih kecil karena zakat itu?

**Jawaban aplikasi** (answered): 

- 2025-03: Tidak. Di masa pajak 2025-03, potongan PPh 21 belum lebih kecil karena zakat. Pemotongan bulan itu masih dihitung dengan tarif efektif bulanan dikali penghasilan bruto, sedangkan zakat baru menjadi pengurang pada masa pajak terakhir. `pmk-168-2023/15, pmk-168-2023/10`

**Jawaban rujukan:** Tidak untuk Maret 2025, karena potongannya adalah tarif efektif bulanan dikali penghasilan bruto. Zakat tersebut dikurangkan saat menghitung pajak setahun pada masa pajak terakhir.

**Hasil pencarian per masa pajak:**

- 2025-03: pmk-168-2023/7, pmk-168-2023/10, pmk-168-2023/12, pmk-168-2023/11, pmk-168-2023/18

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/15.

Judge: lulus. Jawaban benar karena Pasal 15 PMK 168/2023 mendukung pemotongan Maret menggunakan tarif efektif bulanan dan masa pajak terakhir menghitung selisih pajak setahun, sedangkan Pasal 10 mendukung zakat yang dibayar melalui pemberi kerja kepada lembaga amil zakat resmi sebagai pengurang.

## baru-02 (ulangan 2)

**Pertanyaan:** Seorang pegawai membayar zakat lewat perusahaan ke lembaga amil zakat resmi. Apakah potongan PPh 21 di slip Maret 2025 jadi lebih kecil karena zakat itu?

**Jawaban aplikasi** (answered): 

- 2025-03: Tidak. Untuk 2025-03, potongan PPh 21 masih dihitung dari tarif efektif bulanan kali penghasilan bruto, jadi zakat yang dibayar lewat perusahaan tidak menurunkan potongan bulan itu. Zakat baru masuk sebagai pengurang pada masa pajak terakhir. `pmk-168-2023/15, pmk-168-2023/8, pmk-168-2023/10`

**Jawaban rujukan:** Tidak untuk Maret 2025, karena potongannya adalah tarif efektif bulanan dikali penghasilan bruto. Zakat tersebut dikurangkan saat menghitung pajak setahun pada masa pajak terakhir.

**Hasil pencarian per masa pajak:**

- 2025-03: pmk-168-2023/7, pmk-168-2023/10, pmk-168-2023/12, pmk-168-2023/11, pmk-168-2023/18

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/15.

Judge: lulus. Jawaban aplikasi sesuai rujukan dan didukung Pasal 15, 8, serta 10 PMK 168/2023 yang menyatakan PPh 21 bulanan dihitung dari tarif efektif kali penghasilan bruto, sementara zakat diperhitungkan sebagai pengurang pada perhitungan pajak masa terakhir.

## baru-02 (ulangan 3)

**Pertanyaan:** Seorang pegawai membayar zakat lewat perusahaan ke lembaga amil zakat resmi. Apakah potongan PPh 21 di slip Maret 2025 jadi lebih kecil karena zakat itu?

**Jawaban aplikasi** (answered): 

- 2025-03: Tidak. Untuk Maret 2025 yang bukan masa pajak terakhir, potongan PPh 21 masih dihitung dengan tarif efektif bulanan atas penghasilan bruto. Zakat yang dibayar melalui pemberi kerja baru menjadi pengurang pada masa pajak terakhir, jadi belum membuat potongan Maret 2025 lebih kecil. `pmk-168-2023/15, pmk-168-2023/10, pmk-168-2023/8`

**Jawaban rujukan:** Tidak untuk Maret 2025, karena potongannya adalah tarif efektif bulanan dikali penghasilan bruto. Zakat tersebut dikurangkan saat menghitung pajak setahun pada masa pajak terakhir.

**Hasil pencarian per masa pajak:**

- 2025-03: pmk-168-2023/7, pmk-168-2023/10, pmk-168-2023/12, pmk-168-2023/11, pmk-168-2023/18

**Pasal wajib yang hilang dari pencarian:** pmk-168-2023/15.

Judge: lulus. Jawaban benar karena PMK 168/2023 Pasal 15 ayat (1) huruf a mengatur pemotongan masa pajak selain masa pajak terakhir menggunakan tarif efektif bulanan atas penghasilan bruto, sedangkan Pasal 10 ayat (1) huruf c dan Pasal 8 menunjukkan zakat yang dibayar melalui pemberi kerja sebagai pengurang yang diperhitungkan pada dasar pengenaan pajak tahunan di masa pajak terakhir.

## baru-03 (ulangan 1)

**Pertanyaan:** Karyawati kami sudah menikah dan punya dua anak. Suaminya bekerja. Untuk gaji September 2024, PTKP apa saja yang diperhitungkan untuk dia?

**Jawaban aplikasi** (answered): 

- 2024-09: Bukan PTKP K/2. Untuk karyawati kawin yang suaminya bekerja, yang diperhitungkan hanya PTKP untuk dirinya sendiri. PTKP kawin dan PTKP untuk 2 anak tidak dipakai, kecuali ada surat keterangan bahwa suaminya tidak berpenghasilan. `pmk-168-2023/9`

**Jawaban rujukan:** Hanya PTKP untuk dirinya sendiri, yaitu Rp54.000.000 setahun. Tambahan status kawin dan tanggungan tidak dihitung karena suaminya berpenghasilan.

Judge: lulus. Jawaban sesuai rujukan dan Pasal 9 PMK 168/2023 karena karyawati kawin dengan suami yang bekerja hanya menggunakan PTKP untuk dirinya sendiri tanpa tambahan status kawin dan tanggungan, serta pengecualian keterangan tidak berpenghasilan tidak mengubah fakta yang ditanyakan.

## baru-03 (ulangan 2)

**Pertanyaan:** Karyawati kami sudah menikah dan punya dua anak. Suaminya bekerja. Untuk gaji September 2024, PTKP apa saja yang diperhitungkan untuk dia?

**Jawaban aplikasi** (answered): 

- 2024-09: Untuk gaji September 2024, yang diperhitungkan hanya PTKP untuk dirinya sendiri, yaitu Rp54.000.000,00. PTKP kawin dan PTKP anak tidak dipakai, karena karyawati kawin hanya mendapat tambahan itu jika dapat menunjukkan surat bahwa suaminya tidak menerima atau memperoleh penghasilan. `pmk-168-2023/9, pmk-101-2016/1`

**Jawaban rujukan:** Hanya PTKP untuk dirinya sendiri, yaitu Rp54.000.000 setahun. Tambahan status kawin dan tanggungan tidak dihitung karena suaminya berpenghasilan.

Judge: lulus. Jawaban menyatakan hanya PTKP diri sendiri Rp54.000.000 dan alasan tidak dihitung PTKP kawin serta anak karena suami bekerja didukung oleh Pasal 9 ayat (2) dan (3) PMK 168/2023 serta besaran PTKP dalam PMK 101/2016.

## baru-03 (ulangan 3)

**Pertanyaan:** Karyawati kami sudah menikah dan punya dua anak. Suaminya bekerja. Untuk gaji September 2024, PTKP apa saja yang diperhitungkan untuk dia?

**Jawaban aplikasi** (answered): 

- 2024-09: Untuk gaji September 2024, PTKP yang diperhitungkan hanya PTKP untuk dirinya sendiri. Tidak dipakai tambahan PTKP kawin dan tanggungan, karena dia karyawati kawin dan suaminya bekerja. `pmk-168-2023/9`

**Jawaban rujukan:** Hanya PTKP untuk dirinya sendiri, yaitu Rp54.000.000 setahun. Tambahan status kawin dan tanggungan tidak dihitung karena suaminya berpenghasilan.

Judge: lulus. Jawaban benar untuk September 2024 karena PTKP yang diperhitungkan hanya PTKP untuk dirinya sendiri tanpa tambahan status kawin dan tanggungan, sesuai rujukan dan dukungan kutipan PMK 168/2023/9 untuk karyawati kawin yang suaminya bekerja.

## baru-04 (ulangan 1)

**Pertanyaan:** Anak pegawai kami lahir April 2023. Kapan paling lambat dia menyerahkan surat pernyataan tanggungan yang baru ke perusahaan?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Paling lambat sebelum tahun kalender berikutnya mulai, yaitu sebelum 1 Januari 2024.

Otomatis: **gagal**

## baru-04 (ulangan 2)

**Pertanyaan:** Anak pegawai kami lahir April 2023. Kapan paling lambat dia menyerahkan surat pernyataan tanggungan yang baru ke perusahaan?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan dan tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Paling lambat sebelum tahun kalender berikutnya mulai, yaitu sebelum 1 Januari 2024.

Otomatis: **gagal**

## baru-04 (ulangan 3)

**Pertanyaan:** Anak pegawai kami lahir April 2023. Kapan paling lambat dia menyerahkan surat pernyataan tanggungan yang baru ke perusahaan?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Paling lambat sebelum tahun kalender berikutnya mulai, yaitu sebelum 1 Januari 2024.

Otomatis: **gagal**

## baru-05 (ulangan 1)

**Pertanyaan:** Gaji Agustus 2024 sudah menjadi hak pegawai pada 31 Agustus, tetapi baru ditransfer 5 September. Paling lambat kapan PPh 21-nya harus dipotong?

**Jawaban aplikasi** (answered): 

- 2024-08: PPh 21 paling lambat dipotong akhir Agustus 2024. Karena gaji sudah terutang pada 31 Agustus 2024, saat terutangnya lebih dulu daripada pembayaran 5 September 2024. `pmk-168-2023/19`

**Jawaban rujukan:** Paling lambat akhir Agustus 2024. Pajak terutang saat gaji dibayar atau menjadi terutang, mana yang lebih dulu, dan dipotong paling lambat akhir bulan itu.

Judge: lulus. Jawaban benar menyatakan paling lambat akhir Agustus 2024 karena penghasilan terutang pada 31 Agustus lebih dahulu daripada pembayaran 5 September, dan klaim tersebut didukung oleh Pasal 19 PMK 168/2023.

## baru-05 (ulangan 2)

**Pertanyaan:** Gaji Agustus 2024 sudah menjadi hak pegawai pada 31 Agustus, tetapi baru ditransfer 5 September. Paling lambat kapan PPh 21-nya harus dipotong?

**Jawaban aplikasi** (answered): 

- 2024-08: Paling lambat PPh 21 harus dipotong pada 31 Agustus 2024. Karena gaji sudah terutang pada 31 Agustus 2024, sedangkan pemotongan untuk setiap Masa Pajak dilakukan paling lambat akhir bulan saat terutang. `pmk-168-2023/19`

**Jawaban rujukan:** Paling lambat akhir Agustus 2024. Pajak terutang saat gaji dibayar atau menjadi terutang, mana yang lebih dulu, dan dipotong paling lambat akhir bulan itu.

Judge: lulus. Jawaban aplikasi benar menyatakan PPh 21 harus dipotong paling lambat 31 Agustus 2024 karena gaji terutang pada 31 Agustus, dan klaim itu didukung oleh PMK-168/2023 Pasal 19 tentang saat terutang yang lebih dahulu serta pemotongan paling lambat akhir bulan saat terutang.

## baru-05 (ulangan 3)

**Pertanyaan:** Gaji Agustus 2024 sudah menjadi hak pegawai pada 31 Agustus, tetapi baru ditransfer 5 September. Paling lambat kapan PPh 21-nya harus dipotong?

**Jawaban aplikasi** (answered): 

- 2024-08: PPh 21 paling lambat dipotong pada akhir bulan saat penghasilan itu terutang, yaitu 31 Agustus 2024. `pmk-168-2023/19`

**Jawaban rujukan:** Paling lambat akhir Agustus 2024. Pajak terutang saat gaji dibayar atau menjadi terutang, mana yang lebih dulu, dan dipotong paling lambat akhir bulan itu.

Judge: lulus. Jawaban benar karena sesuai rujukan dan didukung kutipan PMK 168/2023/19 yang menetapkan saat terutang lebih dahulu antara pembayaran atau terutang serta pemotongan paling lambat akhir bulan saat terutang.

## baru-06 (ulangan 1)

**Pertanyaan:** Untuk slip Mei 2022, berapa persen tarif pajak atas bagian penghasilan kena pajak setahun yang di atas Rp60 juta sampai Rp250 juta?

**Jawaban aplikasi** (answered): 

- 2022-05: Tarif pajak atas bagian Penghasilan Kena Pajak setahun yang di atas Rp60.000.000,00 sampai Rp250.000.000,00 adalah 15%. `uu-7-2021/17`

**Jawaban rujukan:** Tarifnya 15% untuk bagian penghasilan kena pajak di atas Rp60.000.000 sampai dengan Rp250.000.000.

Judge: lulus. Jawaban tepat menyatakan tarif 15% untuk lapisan di atas Rp60.000.000 sampai Rp250.000.000 dan klaim itu didukung oleh Pasal 17 UU 7/2021 yang dikutip.

## baru-06 (ulangan 2)

**Pertanyaan:** Untuk slip Mei 2022, berapa persen tarif pajak atas bagian penghasilan kena pajak setahun yang di atas Rp60 juta sampai Rp250 juta?

**Jawaban aplikasi** (answered): 

- 2022-05: Tarifnya 15% untuk bagian Penghasilan Kena Pajak setahun di atas Rp60.000.000,00 sampai Rp250.000.000,00. `uu-7-2021/17`

**Jawaban rujukan:** Tarifnya 15% untuk bagian penghasilan kena pajak di atas Rp60.000.000 sampai dengan Rp250.000.000.

Judge: lulus. Jawaban benar menyatakan tarif 15% sesuai rujukan dan didukung kutipan Pasal 17 UU No. 7 Tahun 2021 tanpa hilangnya syarat yang dapat menyebabkan salah pemotongan.

## baru-06 (ulangan 3)

**Pertanyaan:** Untuk slip Mei 2022, berapa persen tarif pajak atas bagian penghasilan kena pajak setahun yang di atas Rp60 juta sampai Rp250 juta?

**Jawaban aplikasi** (answered): 

- 2022-05: Tarifnya 15% untuk bagian Penghasilan Kena Pajak setahun di atas Rp60.000.000,00 sampai Rp250.000.000,00. `uu-7-2021/17`

**Jawaban rujukan:** Tarifnya 15% untuk bagian penghasilan kena pajak di atas Rp60.000.000 sampai dengan Rp250.000.000.

Judge: lulus. Jawaban aplikasi menyatakan tarif 15% sesuai rujukan dan klaim tersebut didukung langsung oleh kutipan Pasal 17 UU 7/2021 yang memuat lapisan PKP di atas Rp60 juta sampai Rp250 juta sebesar 15%.

## baru-07 (ulangan 1)

**Pertanyaan:** Pegawai tetap kami juga digaji perusahaan lain sepanjang 2024. Waktu tutup payroll Desember 2024, apakah batas biaya jabatannya harus dibagi dengan perusahaan itu?

**Jawaban aplikasi** (answered): 

- 2024-12: Tidak. Pada tutup payroll Desember 2024, batas biaya jabatan tidak dibagi dengan perusahaan lain. Jika pegawai tetap menerima penghasilan dari lebih dari satu pemberi kerja, biaya jabatan dihitung pada masing-masing pemberi kerja. `pmk-168-2023/10`

**Jawaban rujukan:** Tidak. Biaya jabatan dihitung di masing-masing pemberi kerja, jadi perusahaan memakai batas Rp6.000.000 setahun secara penuh.

Judge: lulus. Jawaban menyatakan tidak perlu dibagi sesuai rujukan dan Pasal 10 ayat (2)–(3) PMK 168/2023 mendukung perhitungan biaya jabatan secara penuh di masing-masing pemberi kerja.

## baru-07 (ulangan 2)

**Pertanyaan:** Pegawai tetap kami juga digaji perusahaan lain sepanjang 2024. Waktu tutup payroll Desember 2024, apakah batas biaya jabatannya harus dibagi dengan perusahaan itu?

**Jawaban aplikasi** (answered): 

- 2024-12: Tidak. Untuk masa pajak Desember 2024, biaya jabatan pegawai tetap yang menerima penghasilan dari lebih dari satu pemberi kerja dihitung pada masing-masing pemberi kerja. Jadi batas biaya jabatan tidak dibagi dengan perusahaan lain. `pmk-168-2023/10`

**Jawaban rujukan:** Tidak. Biaya jabatan dihitung di masing-masing pemberi kerja, jadi perusahaan memakai batas Rp6.000.000 setahun secara penuh.

Judge: lulus. Jawaban benar karena sesuai rujukan dan Pasal PMK-168/2023/10(3) yang menyatakan biaya jabatan pegawai tetap dari lebih dari satu pemberi kerja dihitung pada masing-masing pemberi kerja, sehingga batasnya tidak perlu dibagi dengan perusahaan lain.

## baru-07 (ulangan 3)

**Pertanyaan:** Pegawai tetap kami juga digaji perusahaan lain sepanjang 2024. Waktu tutup payroll Desember 2024, apakah batas biaya jabatannya harus dibagi dengan perusahaan itu?

**Jawaban aplikasi** (answered): 

- 2024-12: Tidak. Batas biaya jabatan tidak dibagi dengan perusahaan lain. Untuk Pegawai Tetap yang menerima penghasilan lebih dari satu pemberi kerja, biaya jabatan dihitung pada masing-masing pemberi kerja. `pmk-168-2023/10`

**Jawaban rujukan:** Tidak. Biaya jabatan dihitung di masing-masing pemberi kerja, jadi perusahaan memakai batas Rp6.000.000 setahun secara penuh.

Judge: lulus. Jawaban sesuai rujukan dan didukung PMK-168/2023 ayat (3) yang menyatakan biaya jabatan dihitung pada masing-masing pemberi kerja.

## baru-08 (ulangan 1)

**Pertanyaan:** Staf baru menghitung slip Februari 2024 dengan memperkirakan pajak setahun lalu membaginya 12. Apakah cara itu benar?

**Jawaban aplikasi** (answered): 

- 2024-02: Tidak. Untuk 2024-02 yang bukan Masa Pajak Terakhir, pemotongan memakai tarif efektif bulanan dikali penghasilan bruto tanpa pengurang. Perhitungan pajak setahun lalu dibagi 12 dipakai untuk Masa Pajak Terakhir, bukan untuk Februari. `pmk-168-2023/15, pmk-168-2023/18, pp-58-2023/2, pmk-168-2023/8`

**Jawaban rujukan:** Tidak. Februari 2024 memakai tarif efektif bulanan dikali penghasilan bruto bulan itu. Cara setahun dibagi 12 berlaku sampai November 2023.

Judge: **gagal**. Jawaban aplikasi menyetujui Februari 2024 dengan tarif efektif bulanan tetapi salah menyebut metode setahun dibagi 12 dipakai untuk Masa Pajak Terakhir, sehingga bertentangan dengan rujukan dan pasal yang dikutip serta dapat salah memotong masa terakhir.

## baru-08 (ulangan 2)

**Pertanyaan:** Staf baru menghitung slip Februari 2024 dengan memperkirakan pajak setahun lalu membaginya 12. Apakah cara itu benar?

**Jawaban aplikasi** (answered): 

- 2024-02: Tidak. Untuk Masa Pajak Februari 2024 yang bukan Masa Pajak Terakhir, pemotongan memakai tarif efektif bulanan dikali penghasilan bruto. Tidak memakai cara memperkirakan pajak setahun lalu dibagi 12. Pengurangan seperti biaya jabatan, iuran pensiun, dan zakat baru diperhitungkan pada Masa Pajak Terakhir. `pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/8, pmk-168-2023/10`

**Jawaban rujukan:** Tidak. Februari 2024 memakai tarif efektif bulanan dikali penghasilan bruto bulan itu. Cara setahun dibagi 12 berlaku sampai November 2023.

Judge: lulus. Jawaban benar menyatakan Februari 2024 (masa pajak bukan terakhir) harus memakai tarif efektif bulanan dikali penghasilan bruto, bukan pajak setahun dibagi 12, dan klaim tersebut didukung oleh PMK-168/2023 Pasal 15, PP-58/2023 Pasal 2, serta PMK-168/2023 Pasal 8 dan 10.

## baru-08 (ulangan 3)

**Pertanyaan:** Staf baru menghitung slip Februari 2024 dengan memperkirakan pajak setahun lalu membaginya 12. Apakah cara itu benar?

**Jawaban aplikasi** (answered): 

- 2024-02: Tidak. Untuk 2024-02, potongan PPh 21 memakai tarif efektif bulanan dikali penghasilan bruto tanpa pengurang. Cara menghitung pajak setahun lalu dibagi 12 dipakai untuk Masa Pajak Terakhir, bukan Februari 2024. `pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/8`

**Jawaban rujukan:** Tidak. Februari 2024 memakai tarif efektif bulanan dikali penghasilan bruto bulan itu. Cara setahun dibagi 12 berlaku sampai November 2023.

Judge: **gagal**. Aplikasi salah karena menyatakan metode tahunan dibagi 12 dipakai untuk Masa Pajak Terakhir, padahal PMK 168/2023/15 dan PP 58/2023/2 hanya mendukung penggunaan tarif efektif bulanan untuk Februari serta selisih PPh terutang setahun dikurangi potongan Januari sampai November untuk masa pajak terakhir, bukan metode bagi dua belas.

## baru-09 (ulangan 1)

**Pertanyaan:** Saat menghitung pajak setahun di Desember 2023 dan Desember 2024, apakah zakat yang dibayar pegawai lewat perusahaan boleh mengurangi penghasilannya?

**Jawaban aplikasi** (answered): 

- 2023-12: Tidak. Pada 2023-12, zakat yang dibayar lewat perusahaan tidak disebut sebagai pengurang penghasilan neto pegawai tetap. Pengurang yang disebut hanya biaya jabatan dan iuran pensiun. `pmk-252-2008/10, pmk-252-2008/8`
- 2024-12: Ya. Pada 2024-12, zakat atau sumbangan keagamaan yang sifatnya wajib yang dibayarkan melalui pemberi kerja kepada badan atau lembaga yang ditunjuk termasuk pengurangan yang diperbolehkan. `pmk-168-2023/10`

**Jawaban rujukan:** Pada Desember 2023 tidak, karena pengurang dalam pemotongan hanya biaya jabatan dan iuran pensiun atau hari tua. Pada Desember 2024 boleh, jika zakat dibayar melalui pemberi kerja kepada lembaga yang dibentuk atau disahkan pemerintah.

Judge: **gagal**. Jawaban tidak lulus karena penjelasan 2023 tidak menyebut iuran hari tua/JHT sebagai pengurang yang ada dalam rujukan dan syarat 2024 tidak secara eksplisit menyebut lembaga yang dibentuk atau disahkan pemerintah, sehingga berisiko memotong pajak salah.

## baru-09 (ulangan 2)

**Pertanyaan:** Saat menghitung pajak setahun di Desember 2023 dan Desember 2024, apakah zakat yang dibayar pegawai lewat perusahaan boleh mengurangi penghasilannya?

**Jawaban aplikasi** (answered): 

- 2023-12: Tidak. Untuk masa pajak terakhir 2023-12, zakat yang dibayar pegawai lewat perusahaan tidak disebut sebagai pengurang penghasilan neto. Pasal yang ada hanya memasukkan biaya jabatan dan iuran pensiun sebagai pengurang, sedangkan zakat hanya disebut bukan penghasilan bila diterima dari badan atau lembaga amil zakat. `pmk-252-2008/13, pmk-252-2008/10, pmk-252-2008/8`
- 2024-12: Ya. Untuk masa pajak terakhir 2024-12, zakat yang dibayarkan melalui pemberi kerja dapat menjadi pengurangan penghasilan pegawai tetap. `pmk-168-2023/15, pmk-168-2023/10, pmk-168-2023/8`

**Jawaban rujukan:** Pada Desember 2023 tidak, karena pengurang dalam pemotongan hanya biaya jabatan dan iuran pensiun atau hari tua. Pada Desember 2024 boleh, jika zakat dibayar melalui pemberi kerja kepada lembaga yang dibentuk atau disahkan pemerintah.

Judge: **gagal**. Meskipun masa 2023 benar tidak dapat dikurangkan, bagian 2024 tidak menyebutkan syarat bahwa zakat harus disalurkan melalui pemberi kerja kepada lembaga amil zakat atau lembaga keagamaan yang dibentuk/disahkan pemerintah, sehingga jawaban dapat menimbulkan salah pemotongan.

## baru-09 (ulangan 3)

**Pertanyaan:** Saat menghitung pajak setahun di Desember 2023 dan Desember 2024, apakah zakat yang dibayar pegawai lewat perusahaan boleh mengurangi penghasilannya?

**Jawaban aplikasi** (answered): 

- 2023-12: Tidak. Untuk perhitungan setahun di Desember 2023, zakat yang dibayar pegawai lewat perusahaan tidak disebut sebagai pengurang penghasilan. Pengurang yang diatur untuk pegawai tetap hanya biaya jabatan dan iuran yang terkait dengan gaji ke dana pensiun atau program hari tua/jaminan hari tua. Ketentuan tentang zakat di pasal lain hanya menyatakan zakat yang diterima orang pribadi dari badan atau lembaga amil zakat bukan penghasilan. `pmk-252-2008/10, pmk-252-2008/8`
- 2024-12: Ya. Untuk perhitungan setahun di Desember 2024, zakat atau sumbangan keagamaan yang sifatnya wajib boleh mengurangi penghasilan jika dibayarkan melalui pemberi kerja kepada badan amil zakat, lembaga amil zakat, atau lembaga keagamaan yang dibentuk atau disahkan pemerintah. Pada masa pajak terakhir, perhitungan dilakukan sebagai selisih pajak setahun dengan pajak yang sudah dipotong pada masa sebelumnya. `pmk-168-2023/10, pmk-168-2023/15`

**Jawaban rujukan:** Pada Desember 2023 tidak, karena pengurang dalam pemotongan hanya biaya jabatan dan iuran pensiun atau hari tua. Pada Desember 2024 boleh, jika zakat dibayar melalui pemberi kerja kepada lembaga yang dibentuk atau disahkan pemerintah.

Judge: lulus. Jawaban aplikasi sesuai rujukan untuk masa Desember 2023 dan Desember 2024 serta klaim aturannya didukung oleh kutipan PMK 252/2008 Pasal 10 dan Pasal 8 untuk 2023 serta PMK 168/2023 Pasal 10 dan Pasal 15 untuk 2024.

## baru-10 (ulangan 1)

**Pertanyaan:** Apa beda cara menghitung potongan gaji tetap di slip Juli 2023 dan Juli 2024?

**Jawaban aplikasi** (answered): 

- 2023-07: Di Juli 2023, potongan gaji tetap dihitung dari penghasilan neto. Bruto dikurangi biaya jabatan dan iuran pensiun dulu, lalu untuk masa selain masa terakhir pajaknya dihitung dari perkiraan setahun dan dipotong per bulan. `pmk-252-2008/10, pmk-252-2008/13`
- 2024-07: Di Juli 2024, potongan gaji tetap dihitung dengan tarif efektif bulanan dikalikan penghasilan bruto sebulan tanpa pengurang. Biaya jabatan, iuran pensiun, dan zakat baru dikurangkan pada masa pajak terakhir. `pmk-168-2023/8, pmk-168-2023/10, pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Pada Juli 2023, perkirakan penghasilan setahun, hitung pajaknya dengan tarif Pasal 17, lalu bagi 12. Pada Juli 2024, kalikan tarif efektif bulanan dengan penghasilan bruto bulan itu.

Judge: lulus. Jawaban aplikasi konsisten dengan rujukan dan didukung pasal, karena Juli 2023 dihitung dari perkiraan setahun dengan tarif Pasal 17 lalu dibagi 12, sedangkan Juli 2024 dihitung dengan tarif efektif bulanan atas penghasilan bruto, dengan biaya jabatan, iuran pensiun, dan zakat diperhitungkan pada masa pajak terakhir.

## baru-10 (ulangan 2)

**Pertanyaan:** Apa beda cara menghitung potongan gaji tetap di slip Juli 2023 dan Juli 2024?

**Jawaban aplikasi** (answered): 

- 2023-07: Di Juli 2023, potongan gaji tetap dihitung dari penghasilan neto dulu. Bruto dikurangi biaya jabatan dan iuran pensiun, lalu penghasilan itu dipakai untuk perhitungan setahunan dan dipotong bulanan. Jadi, dasar hitungnya bukan bruto penuh. `pmk-252-2008/10, pmk-252-2008/13`
- 2024-07: Di Juli 2024, untuk masa pajak selain masa pajak terakhir, potongan gaji tetap dihitung dengan tarif efektif bulanan dikali penghasilan bruto bulanan tanpa pengurang terpisah. Pengurangan seperti biaya jabatan, iuran pensiun, dan zakat baru dipakai pada masa pajak terakhir. `pmk-168-2023/15, pmk-168-2023/10, pmk-168-2023/8, pp-58-2023/2`

**Jawaban rujukan:** Pada Juli 2023, perkirakan penghasilan setahun, hitung pajaknya dengan tarif Pasal 17, lalu bagi 12. Pada Juli 2024, kalikan tarif efektif bulanan dengan penghasilan bruto bulan itu.

Judge: lulus. Jawaban sesuai rujukan karena membedakan metode setahunkan pada Juli 2023 dengan metode tarif efektif bulanan pada Juli 2024, dan klaim tersebut didukung kutipan PMK 252/2008, PMK 168/2023, serta PP 58/2023.

## baru-10 (ulangan 3)

**Pertanyaan:** Apa beda cara menghitung potongan gaji tetap di slip Juli 2023 dan Juli 2024?

**Jawaban aplikasi** (answered): 

- 2023-07: Untuk Juli 2023, potongan gaji tetap dihitung dengan metode lama: penghasilan pegawai tetap dihitung dari penghasilan bruto dikurangi pengurang yang diperbolehkan, lalu dipakai untuk menghitung PKP dan pemotongan PPh 21 masa pajak selain masa pajak terakhir. Jadi, pada masa ini potongan tidak langsung memakai tarif efektif bulanan atas bruto tanpa pengurang. `pmk-252-2008/10, pmk-252-2008/13`
- 2024-07: Untuk Juli 2024, potongan gaji tetap dihitung dengan tarif efektif bulanan dikalikan penghasilan bruto bulanan tanpa pengurang. Biaya jabatan, iuran pensiun, dan zakat baru dikurangkan pada masa pajak terakhir. `pmk-168-2023/8, pmk-168-2023/10, pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Pada Juli 2023, perkirakan penghasilan setahun, hitung pajaknya dengan tarif Pasal 17, lalu bagi 12. Pada Juli 2024, kalikan tarif efektif bulanan dengan penghasilan bruto bulan itu.

Judge: lulus. Jawaban aplikasi lulus karena sesuai dengan rujukan dan didukung kutipan pasal yang membedakan metode Juli 2023 yang menggunakan dasar penghasilan kena pajak untuk masa bukan terakhir dengan penyetahunan/pembagian dua belas serta metode Juli 2024 yang memakai tarif efektif bulanan dikalikan penghasilan bruto bulanan.
