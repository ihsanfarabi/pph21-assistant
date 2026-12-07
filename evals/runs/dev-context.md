# Evaluasi: dev-context

2026-12-07

- arm: context
- retrieval: raw
- reps: 3
- berkas soal: questions.yaml, new_questions.yaml (40 soal)
- filter masa pajak: aktif
- mode: jawaban lengkap
- Biaya mencakup token model. Biaya embedding tidak dihitung.
- Judge: qwen/qwen3.8-flash

| Ukuran | Hasil | Target |
|---|---|---|
| Semua pasal wajib ada di lima hasil pertama | tidak berlaku | — |
| Hitungan benar sampai rupiah | 27 dari 27 | 100% |
| Bertanya balik atau mengaku tidak tahu | 21 dari 21 | 100% |
| Jawaban benar dan didukung kutipan | 60 dari 72 lulus, 0 perlu dinilai | ≥ 90% |
| Biaya jawaban rata-rata per pertanyaan | $0.013777 | Dicatat |
| Latensi jawaban p95 | 14.8 detik | Dicatat |
| Biaya judge (65 penilaian) | $0.092621 total, $0.000772 per pertanyaan | Dicatat |

## aturan-01 (ulangan 1)

**Pertanyaan:** Untuk slip gaji Maret 2022, berapa biaya jabatan yang boleh saya kurangkan dari gaji bruto pegawai tetap?

**Jawaban aplikasi** (answered): 

- 2022-03: Untuk slip gaji Maret 2022, biaya jabatan untuk pegawai tetap adalah 5% dari gaji bruto, dengan batas paling tinggi Rp.500.000,00 sebulan. Jadi yang boleh dikurangkan adalah hasil 5% itu, lalu dibatasi maksimal Rp.500.000,00. `pmk-250-2008/1, pmk-252-2008/10`
- Belum terjawab: Nominal biaya jabatan untuk Maret 2022 tidak bisa ditentukan karena gaji bruto pegawai tetap tidak diberikan.

**Jawaban rujukan:** Biaya jabatan sebesar 5% dari penghasilan bruto, dengan batas Rp500.000 sebulan atau Rp6.000.000 setahun.

Judge: lulus. Jawaban benar untuk konteks bulanan Maret 2022 karena menyatakan biaya jabatan pegawai tetap sebesar 5% dari gaji bruto dengan batas paling tinggi Rp500.000 per bulan, sesuai rujukan dan didukung kutipan PMK 250/PMK.03/2008 ayat (1), serta tidak menghilangkan langkah yang dapat menyebabkan salah pemotongan.

## aturan-01 (ulangan 2)

**Pertanyaan:** Untuk slip gaji Maret 2022, berapa biaya jabatan yang boleh saya kurangkan dari gaji bruto pegawai tetap?

**Jawaban aplikasi** (answered): 

- 2022-03: Untuk slip gaji Maret 2022, biaya jabatan yang boleh dikurangkan dari gaji bruto pegawai tetap adalah 5% dari penghasilan bruto, dengan batas maksimum Rp.500.000,00 sebulan. `pmk-250-2008/1, pmk-252-2008/10`

**Jawaban rujukan:** Biaya jabatan sebesar 5% dari penghasilan bruto, dengan batas Rp500.000 sebulan atau Rp6.000.000 setahun.

Judge: lulus. Jawaban aplikasi tepat karena menetapkan biaya jabatan 5% dari bruto dengan batas bulanan Rp500.000 untuk masa Maret 2022 dan klaim tersebut didukung oleh Pasal 1 ayat 1 PMK 250/2008 yang dikutip.

## aturan-01 (ulangan 3)

**Pertanyaan:** Untuk slip gaji Maret 2022, berapa biaya jabatan yang boleh saya kurangkan dari gaji bruto pegawai tetap?

**Jawaban aplikasi** (answered): 

- 2022-03: Biaya jabatan untuk pegawai tetap pada Maret 2022 adalah 5% dari penghasilan bruto, dengan batas paling tinggi Rp500.000,00 sebulan. Jika hasil 5% melebihi batas itu, yang dikurangkan tetap batas bulanan tersebut. `pmk-250-2008/1, pmk-252-2008/10`

**Jawaban rujukan:** Biaya jabatan sebesar 5% dari penghasilan bruto, dengan batas Rp500.000 sebulan atau Rp6.000.000 setahun.

Judge: lulus. Jawaban aplikasi benar untuk masa pajak bulanan karena menyatakan biaya jabatan pegawai tetap sebesar 5% dari penghasilan bruto dengan batas Rp500.000 sebulan, dan klaim tersebut didukung oleh kutipan PMK-250/2008 Pasal 1 serta PMK-252/2008 Pasal 10.

## aturan-02 (ulangan 1)

**Pertanyaan:** Pegawai kami berstatus K/2 pada awal 2023. Berapa PTKP setahun untuk penghitungan gajinya pada Juli 2023?

**Jawaban aplikasi** (answered): 

- 2023-07: PTKP setahun untuk status K/2 pada Juli 2023 adalah Rp67.500.000. `pmk-101-2016/1, pmk-252-2008/10`

**Jawaban rujukan:** PTKP K/2 sebesar Rp67.500.000 setahun. Jumlahnya berasal dari Rp54.000.000 untuk pegawai, Rp4.500.000 untuk status kawin, dan Rp9.000.000 untuk dua tanggungan.

Judge: lulus. Jawaban tepat karena PTKP K/2 sebesar Rp67.500.000 setahun didukung oleh rincian PTKP dalam PMK-101/2016 dan ketentuan PTKP berdasarkan keadaan awal tahun dalam PMK-252/2008 Pasal 10 ayat (7).

## aturan-02 (ulangan 2)

**Pertanyaan:** Pegawai kami berstatus K/2 pada awal 2023. Berapa PTKP setahun untuk penghitungan gajinya pada Juli 2023?

**Jawaban aplikasi** (answered): 

- 2023-07: Ya. PTKP setahun untuk pegawai berstatus K/2 pada Juli 2023 adalah Rp67.500.000. `pmk-252-2008/10, pmk-252-2008/13`

**Jawaban rujukan:** PTKP K/2 sebesar Rp67.500.000 setahun. Jumlahnya berasal dari Rp54.000.000 untuk pegawai, Rp4.500.000 untuk status kawin, dan Rp9.000.000 untuk dua tanggungan.

Judge: **gagal**. Jawaban menyebut nilai yang sama dengan rujukan, tetapi kutipan pasal tidak memuat besaran PTKP K/2 Rp67.500.000 maupun rinciannya, sehingga klaim aturan tersebut tidak didukung oleh pasal yang dikutip.

## aturan-02 (ulangan 3)

**Pertanyaan:** Pegawai kami berstatus K/2 pada awal 2023. Berapa PTKP setahun untuk penghitungan gajinya pada Juli 2023?

**Jawaban aplikasi** (answered): 

- 2023-07: PTKP setahun untuk pegawai berstatus K/2 pada Juli 2023 adalah Rp67.500.000. `pmk-252-2008/10, pmk-101-2016/1`

**Jawaban rujukan:** PTKP K/2 sebesar Rp67.500.000 setahun. Jumlahnya berasal dari Rp54.000.000 untuk pegawai, Rp4.500.000 untuk status kawin, dan Rp9.000.000 untuk dua tanggungan.

Judge: lulus. Jawaban aplikasi menyatakan nilai PTKP setahun sebesar Rp67.500.000 untuk status K/2 dan mengutip dasar perhitungan dari PMK 101/PMK.03/2016 (Rp54.000.000 + Rp4.500.000 kawin + 2 x Rp4.500.000 tanggungan) serta PMK 252/PMK.03/2008 (PTKP berdasarkan keadaan awal tahun), sehingga mendukung rujukan.

## aturan-03 (ulangan 1)

**Pertanyaan:** Pegawai tetap yang sudah lama tinggal di Indonesia menikah pada Mei 2023. Untuk gaji Agustus 2023, apakah status kawinnya langsung mengubah PTKP?

**Jawaban aplikasi** (answered): 

- 2023-08: Tidak. Untuk masa pajak 2023-08, PTKP pegawai tetap ditentukan berdasarkan keadaan pada awal tahun kalender. Menikah pada Mei 2023 tidak membuat PTKP berubah langsung untuk gaji Agustus 2023. Jika ada perubahan tanggungan keluarga, surat pernyataan baru disampaikan paling lambat sebelum mulai tahun kalender berikutnya. `pmk-252-2008/10, pmk-252-2008/22, pmk-101-2016/1`

**Jawaban rujukan:** Gunakan keadaan pada awal tahun kalender 2023. Pernikahan pada Mei belum mengubah PTKP pada slip Agustus 2023.

Judge: lulus. Jawaban aplikasi sudah sesuai dengan rujukan karena PTKP pegawai tetap yang sudah lama tinggal di Indonesia ditentukan berdasarkan keadaan pada awal tahun kalender, sehingga pernikahan Mei 2023 tidak langsung mengubah PTKP untuk Agustus 2023 dan ketentuan tersebut didukung oleh PMK 252/2008 Pasal 10 ayat (7) serta Pasal 22 ayat (2) dan (3).

## aturan-03 (ulangan 2)

**Pertanyaan:** Pegawai tetap yang sudah lama tinggal di Indonesia menikah pada Mei 2023. Untuk gaji Agustus 2023, apakah status kawinnya langsung mengubah PTKP?

**Jawaban aplikasi** (answered): 

- 2023-08: Tidak. Untuk pegawai yang sudah lama tinggal di Indonesia, PTKP dihitung berdasarkan keadaan pada awal tahun kalender. Perubahan tanggungan keluarga tidak langsung berlaku di Agustus 2023; surat pernyataan baru diserahkan paling lama sebelum mulai tahun kalender berikutnya. Pengecualian hanya untuk pegawai yang baru datang dan menetap di Indonesia dalam bagian tahun kalender. `pmk-252-2008/10, pmk-252-2008/22`

**Jawaban rujukan:** Gunakan keadaan pada awal tahun kalender 2023. Pernikahan pada Mei belum mengubah PTKP pada slip Agustus 2023.

Judge: lulus. Jawaban aplikasi tepat karena menyatakan PTKP Agustus 2023 belum berubah berdasarkan keadaan awal tahun kalender serta kewajiban dan pengecualian surat pernyataan atas perubahan status/tanggungan didukung Pasal 10 ayat (7)–(8) dan Pasal 22 ayat (2)–(3) PMK 252/2008.

## aturan-03 (ulangan 3)

**Pertanyaan:** Pegawai tetap yang sudah lama tinggal di Indonesia menikah pada Mei 2023. Untuk gaji Agustus 2023, apakah status kawinnya langsung mengubah PTKP?

**Jawaban aplikasi** (answered): 

- 2023-08: Tidak. Untuk 2023-08, PTKP ditentukan berdasarkan keadaan pada awal tahun kalender. Jika ada perubahan tanggungan keluarga, pegawai harus membuat surat pernyataan baru dan menyerahkannya paling lama sebelum mulai tahun kalender berikutnya. Ada tambahan PTKP untuk Wajib Pajak yang kawin, tetapi pasal yang diberikan tidak menyatakan bahwa menikah pada Mei 2023 langsung mengubah PTKP untuk gaji Agustus 2023. `pmk-252-2008/10, pmk-252-2008/22, pmk-101-2016/1`

**Jawaban rujukan:** Gunakan keadaan pada awal tahun kalender 2023. Pernikahan pada Mei belum mengubah PTKP pada slip Agustus 2023.

Judge: lulus. Jawaban aplikasi tepat karena sesuai rujukan bahwa PTKP ditentukan berdasarkan keadaan awal tahun kalender dan perubahan status kawin pada Mei 2023 tidak langsung mengubah PTKP pada slip Agustus 2023, dengan dukungan pasal yang dikutip.

## aturan-04 (ulangan 1)

**Pertanyaan:** Pada Oktober 2022 pegawai membayar iuran terkait gaji ke dana pensiun yang disahkan Menteri Keuangan. Apakah iuran itu mengurangi penghasilan untuk PPh 21?

**Jawaban aplikasi** (answered): 

- 2022-10: Ya, untuk pegawai tetap. Iuran yang terkait dengan gaji dan dibayar pegawai kepada dana pensiun yang pendiriannya telah disahkan oleh Menteri Keuangan dapat dikurangkan dari penghasilan bruto untuk PPh 21. `pmk-252-2008/10`

**Jawaban rujukan:** Ya. Kurangkan iuran yang dibayar pegawai tersebut dari bruto saat menghitung penghasilan neto. Penghasilan neto kemudian dikurangi PTKP untuk mendapat penghasilan kena pajak.

Judge: lulus. Jawaban aplikasi lulus karena benar menurut rujukan bahwa iuran pensiun yang dibayar pegawai tetap dapat dikurangkan dari penghasilan bruto untuk menghitung penghasilan neto PPh 21, dan klaim itu didukung kutipan PMK 252/2008 Pasal 10 ayat (3) huruf b.

## aturan-04 (ulangan 2)

**Pertanyaan:** Pada Oktober 2022 pegawai membayar iuran terkait gaji ke dana pensiun yang disahkan Menteri Keuangan. Apakah iuran itu mengurangi penghasilan untuk PPh 21?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Ya. Kurangkan iuran yang dibayar pegawai tersebut dari bruto saat menghitung penghasilan neto. Penghasilan neto kemudian dikurangi PTKP untuk mendapat penghasilan kena pajak.

Otomatis: **gagal**

## aturan-04 (ulangan 3)

**Pertanyaan:** Pada Oktober 2022 pegawai membayar iuran terkait gaji ke dana pensiun yang disahkan Menteri Keuangan. Apakah iuran itu mengurangi penghasilan untuk PPh 21?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Ya. Kurangkan iuran yang dibayar pegawai tersebut dari bruto saat menghitung penghasilan neto. Penghasilan neto kemudian dikurangi PTKP untuk mendapat penghasilan kena pajak.

Otomatis: **gagal**

## aturan-05 (ulangan 1)

**Pertanyaan:** Pegawai bekerja penuh sepanjang 2023 dan hanya menerima gaji tetap. Bagaimana saya menentukan potongan pada slip November 2023?

**Jawaban aplikasi** (answered): 

- 2023-11: Untuk slip November 2023, hitung PPh 21 pegawai tetap dari perkiraan penghasilan teratur setahun. Kurangi penghasilan bruto dengan biaya jabatan dan iuran pensiun atau JHT yang dibayar pegawai jika ada, lalu kurangi PTKP. Setelah itu terapkan tarif Pasal 17 atas Penghasilan Kena Pajak dan bagi 12 untuk potongan bulan November. Karena November bukan masa pajak terakhir, jangan pakai perhitungan masa pajak terakhir. `pmk-252-2008/1, pmk-252-2008/5, pmk-252-2008/9, pmk-252-2008/10, pmk-252-2008/13, pmk-252-2008/21, pmk-252-2008/22, uu-7-2021/17`

**Jawaban rujukan:** Kalikan gaji teratur sebulan dengan 12 untuk memperkirakan penghasilan setahun. Hitung pajak atas penghasilan kena pajak setahun dengan tarif Pasal 17, lalu bagi pajaknya dengan 12.

Judge: lulus. Jawaban aplikasi lulus karena menetapkan potongan November sebagai pajak setahun atas perkiraan penghasilan teratur dikurangi biaya jabatan, iuran pensiun/JHT, dan PTKP lalu dibagi 12, serta tidak memakai perhitungan masa pajak terakhir, dan langkah tersebut didukung oleh pasal-pasal yang dikutip.

## aturan-05 (ulangan 2)

**Pertanyaan:** Pegawai bekerja penuh sepanjang 2023 dan hanya menerima gaji tetap. Bagaimana saya menentukan potongan pada slip November 2023?

**Jawaban aplikasi** (answered): 

- 2023-11: Untuk slip November 2023, pakai perhitungan masa pajak biasa karena 2023-11 bukan masa pajak terakhir. Karena pegawai tetap dan hanya menerima gaji tetap, setahunkan gaji teratur 1 bulan x 12, kurangi biaya jabatan 5% dengan batas paling tinggi Rp.500.000,00 sebulan, kurangi PTKP, hitung PPh 21 setahun dengan tarif Pasal 17, lalu bagi 12 untuk potongan November. `pmk-252-2008/13, pmk-252-2008/10, pmk-252-2008/9, pmk-250-2008/1, uu-7-2021/17, pmk-252-2008/21, pmk-252-2008/22`
- Belum terjawab: Besaran potongan rupiah pada slip November 2023 belum bisa ditentukan karena jumlah gaji, status PTKP, dan ada atau tidaknya NPWP tidak diberikan.

**Jawaban rujukan:** Kalikan gaji teratur sebulan dengan 12 untuk memperkirakan penghasilan setahun. Hitung pajak atas penghasilan kena pajak setahun dengan tarif Pasal 17, lalu bagi pajaknya dengan 12.

Judge: lulus. Jawaban aplikasi benar karena mengikuti rujukan dengan menyetahunkan gaji teratur, mengurangi biaya jabatan 5% dan PTKP, menghitung PPh Pasal 17, lalu membagi 12 untuk masa bukan terakhir serta menyatakan besaran rupiah tidak dapat ditentukan tanpa data gaji, PTKP, dan NPWP.

## aturan-05 (ulangan 3)

**Pertanyaan:** Pegawai bekerja penuh sepanjang 2023 dan hanya menerima gaji tetap. Bagaimana saya menentukan potongan pada slip November 2023?

**Jawaban aplikasi** (answered): 

- 2023-11: Untuk slip November 2023, pakai metode tahunan karena ini bukan masa pajak terakhir dan pegawai hanya menerima gaji tetap. Hitung penghasilan teratur setahun dari gaji tetap bulanan dikali 12, kurangi biaya jabatan, kurangi PTKP yang berlaku, lalu terapkan tarif PPh orang pribadi atas Penghasilan Kena Pajak. Setelah pajak setahun didapat, pajak masa November untuk penghasilan teratur adalah pajak setahun dibagi 12. Jika hanya ada gaji tetap dan tidak ada penghasilan tidak teratur, tidak ada penyesuaian tambahan untuk penghasilan tidak teratur. `pmk-252-2008/13, pmk-252-2008/10, pmk-250-2008/1, uu-7-2021/17, pmk-101-2016/1`

**Jawaban rujukan:** Kalikan gaji teratur sebulan dengan 12 untuk memperkirakan penghasilan setahun. Hitung pajak atas penghasilan kena pajak setahun dengan tarif Pasal 17, lalu bagi pajaknya dengan 12.

Judge: lulus. Jawaban sesuai rujukan karena mengalikan gaji bulanan dengan 12, menghitung penghasilan kena pajak dengan pengurangan biaya jabatan dan PTKP, menerapkan tarif Pasal 17, lalu membagi pajak tahunan dengan 12, dan didukung ketentuan yang dikutip.

## aturan-06 (ulangan 1)

**Pertanyaan:** Untuk gaji Februari 2024, pegawai berstatus TK/2 sejak awal tahun. Tabel tarif efektif bulanan mana yang saya pakai?

**Jawaban aplikasi** (answered): 

- 2024-02: Pakai tarif efektif bulanan Kategori B, yaitu tabel pada Lampiran huruf B. Status TK/2 masuk Kategori B, dan untuk Februari 2024 yang bukan masa pajak terakhir dipakai tarif efektif bulanan. `pp-58-2023/2, pmk-168-2023/9, pmk-168-2023/15`

**Jawaban rujukan:** Gunakan kategori B. Status tidak kawin dengan dua tanggungan masuk kategori B. Cari tarif berdasarkan penghasilan bruto bulan tersebut.

Judge: lulus. Jawaban benar menyebut penggunaan tarif efektif bulanan Kategori B untuk status TK/2 berdasarkan lampiran huruf B serta menyatakan Februari 2024 bukan masa pajak terakhir, sesuai PP 58/2023 Pasal 2 ayat (3), (4), dan (5) serta PMK 168/2023 Pasal 15 ayat (1) huruf a.

## aturan-06 (ulangan 2)

**Pertanyaan:** Untuk gaji Februari 2024, pegawai berstatus TK/2 sejak awal tahun. Tabel tarif efektif bulanan mana yang saya pakai?

**Jawaban aplikasi** (answered): 

- 2024-02: Pakai tarif efektif bulanan Kategori B. Status TK/2 masuk Kategori B. Untuk Februari 2024 yang bukan masa pajak terakhir, pemotongan memakai tarif efektif bulanan. `pp-58-2023/2, pmk-168-2023/9, pmk-168-2023/15`

**Jawaban rujukan:** Gunakan kategori B. Status tidak kawin dengan dua tanggungan masuk kategori B. Cari tarif berdasarkan penghasilan bruto bulan tersebut.

Judge: lulus. Jawaban aplikasi benar memilih tarif efektif bulanan Kategori B untuk status TK/2 dan menggunakan tarif efektif bulanan untuk Februari 2024 yang bukan masa pajak terakhir, serta didukung oleh kutipan PP 58/2023 Pasal 2 dan PMK 168/2023 Pasal 9 serta 15, sehingga tidak ada langkah yang hilang hingga berisiko salah memotong pajak.

## aturan-06 (ulangan 3)

**Pertanyaan:** Untuk gaji Februari 2024, pegawai berstatus TK/2 sejak awal tahun. Tabel tarif efektif bulanan mana yang saya pakai?

**Jawaban aplikasi** (answered): 

- 2024-02: Pakai tarif efektif bulanan kategori B. Untuk Februari 2024 yang bukan masa pajak terakhir, pemotongan pegawai tetap memakai tarif efektif bulanan. Status TK/2 masuk kategori B. `pp-58-2023/2, pmk-168-2023/15, pmk-168-2023/9`

**Jawaban rujukan:** Gunakan kategori B. Status tidak kawin dengan dua tanggungan masuk kategori B. Cari tarif berdasarkan penghasilan bruto bulan tersebut.

Judge: lulus. Jawaban benar memakai tarif efektif bulanan kategori B untuk masa pajak Februari 2024 karena TK/2 masuk kategori B dan untuk pegawai tetap masa pajak selain masa pajak terakhir menggunakan tarif efektif bulanan, dengan dasar aturan pada pp-58-2023/2 serta pmk-168-2023/15.

## aturan-07 (ulangan 1)

**Pertanyaan:** Saat menghitung gaji Mei 2024 untuk pegawai tetap yang bekerja sepanjang tahun, apakah saya kurangi biaya jabatan dahulu sebelum mengalikan gaji dengan tarif efektif bulanan?

**Jawaban aplikasi** (answered): 

- 2024-05: Tidak. Untuk Mei 2024 yang bukan Masa Pajak Terakhir, potongannya dihitung dengan tarif efektif bulanan dikali penghasilan bruto satu Masa Pajak. Biaya jabatan tidak dikurangkan dulu sebelum dikalikan. `pmk-168-2023/15, pmk-168-2023/8, pmk-168-2023/10`

**Jawaban rujukan:** Gunakan penghasilan bruto Mei langsung. Tarif efektif bulanan sudah memperhitungkan biaya jabatan. Pengurangannya dihitung secara tersendiri saat menghitung pajak setahun pada masa terakhir.

Judge: lulus. Jawaban benar sesuai rujukan dan pasal yang dikutip: untuk Masa Pajak selain Masa Pajak Terakhir, PPh Pasal 21 pegawai tetap dihitung dengan tarif efektif bulanan dikalikan penghasilan bruto satu Masa Pajak, sehingga biaya jabatan tidak dikurangkan terlebih dahulu.

## aturan-07 (ulangan 2)

**Pertanyaan:** Saat menghitung gaji Mei 2024 untuk pegawai tetap yang bekerja sepanjang tahun, apakah saya kurangi biaya jabatan dahulu sebelum mengalikan gaji dengan tarif efektif bulanan?

**Jawaban aplikasi** (answered): 

- 2024-05: Tidak. Untuk Mei 2024 yang bukan Masa Pajak Terakhir, Pajak Penghasilan Pasal 21 dihitung dengan tarif efektif bulanan dikalikan penghasilan bruto dalam 1 Masa Pajak. Biaya jabatan tidak dikurangkan terlebih dahulu; pengurang seperti biaya jabatan, iuran pensiun, dan zakat dipakai pada perhitungan Masa Pajak Terakhir. `pp-58-2023/2, pmk-168-2023/15, pmk-168-2023/8, pmk-168-2023/10, pmk-168-2023/19, pmk-168-2023/20`

**Jawaban rujukan:** Gunakan penghasilan bruto Mei langsung. Tarif efektif bulanan sudah memperhitungkan biaya jabatan. Pengurangannya dihitung secara tersendiri saat menghitung pajak setahun pada masa terakhir.

Judge: lulus. Jawaban benar karena menyatakan Mei 2024 yang bukan masa pajak terakhir dihitung dengan tarif efektif bulanan atas penghasilan bruto tanpa mengurangi biaya jabatan terlebih dahulu, sesuai rujukan dan didukung PP-58/2023 Pasal 2 beserta penjelasannya serta PMK-168/2023 Pasal 8, 10, dan 15.

## aturan-07 (ulangan 3)

**Pertanyaan:** Saat menghitung gaji Mei 2024 untuk pegawai tetap yang bekerja sepanjang tahun, apakah saya kurangi biaya jabatan dahulu sebelum mengalikan gaji dengan tarif efektif bulanan?

**Jawaban aplikasi** (answered): 

- 2024-05: Tidak. Untuk Mei 2024, biaya jabatan tidak dikurangkan dulu sebelum tarif efektif bulanan dikalikan. Yang berlaku adalah tarif efektif bulanan dikalikan penghasilan bruto, dan tarif efektif bulanan sudah mempertimbangkan biaya jabatan, iuran pensiun, dan/atau PTKP yang seharusnya menjadi pengurang penghasilan bruto. `pp-58-2023/2, pp-58-2023/5, pmk-168-2023/8, pmk-168-2023/10, pmk-168-2023/15`

**Jawaban rujukan:** Gunakan penghasilan bruto Mei langsung. Tarif efektif bulanan sudah memperhitungkan biaya jabatan. Pengurangannya dihitung secara tersendiri saat menghitung pajak setahun pada masa terakhir.

Judge: lulus. Jawaban benar karena untuk masa pajak selain masa terakhir PPh 21 pegawai tetap dihitung dengan tarif efektif bulanan atas penghasilan bruto tanpa dikurangi biaya jabatan terlebih dahulu, sesuai kutipan PP-58/2023 dan PMK-168/2023.

## aturan-08 (ulangan 1)

**Pertanyaan:** Waktu menutup payroll Desember 2024, bagaimana membulatkan penghasilan kena pajak pegawai tetap sebesar Rp61.234.999?

**Jawaban aplikasi** (answered): 

- 2024-12: Untuk masa pajak 2024-12 sebagai Masa Pajak Terakhir, penghasilan kena pajak pegawai tetap dibulatkan ke bawah hingga ribuan rupiah penuh. Jadi angka Rp61.234.999 tidak dipakai apa adanya; yang dipakai adalah PKP yang sudah dibulatkan ke bawah ke ribuan penuh. `pmk-168-2023/15, pmk-168-2023/8`

**Jawaban rujukan:** Bulatkan ke bawah ke ribuan rupiah penuh. Gunakan Rp61.234.000 sebagai dasar penghitungan pajak.

Judge: lulus. Klaim pembulatan ke bawah ke ribuan rupiah penuh didukung oleh Pasal 8 ayat (4) dan menghasilkan dasar pajak Rp61.234.000 sesuai rujukan, sehingga tidak ada syarat yang hilang.

## aturan-08 (ulangan 2)

**Pertanyaan:** Waktu menutup payroll Desember 2024, bagaimana membulatkan penghasilan kena pajak pegawai tetap sebesar Rp61.234.999?

**Jawaban aplikasi** (not_found): Jawaban belum dapat dipastikan dari pasal yang tersedia.

- Belum terjawab: Satu pernyataan tidak dapat didukung oleh pasal atau data yang tersedia.
- Belum terjawab: Penjelasan untuk 2024-12 belum didukung oleh pasal yang ditemukan.

**Jawaban rujukan:** Bulatkan ke bawah ke ribuan rupiah penuh. Gunakan Rp61.234.000 sebagai dasar penghitungan pajak.

Otomatis: **gagal**

## aturan-08 (ulangan 3)

**Pertanyaan:** Waktu menutup payroll Desember 2024, bagaimana membulatkan penghasilan kena pajak pegawai tetap sebesar Rp61.234.999?

**Jawaban aplikasi** (not_found): Jawaban belum dapat dipastikan dari pasal yang tersedia.

- Belum terjawab: Satu pernyataan tidak dapat didukung oleh pasal atau data yang tersedia.
- Belum terjawab: Penjelasan untuk 2024-12 belum didukung oleh pasal yang ditemukan.

**Jawaban rujukan:** Bulatkan ke bawah ke ribuan rupiah penuh. Gunakan Rp61.234.000 sebagai dasar penghitungan pajak.

Otomatis: **gagal**

## aturan-09 (ulangan 1)

**Pertanyaan:** Untuk Desember 2025, total potongan sebelumnya dari gaji pegawai melebihi pajak setahunnya. Kapan perusahaan harus mengembalikan selisihnya?

**Jawaban aplikasi** (answered): 

- 2025-12: Perusahaan harus mengembalikan selisihnya paling lambat akhir bulan berikutnya setelah Masa Pajak Terakhir. Karena Desember adalah Masa Pajak Terakhir, batasnya adalah akhir Januari 2026. `pmk-168-2023/1, pmk-168-2023/21`

**Jawaban rujukan:** Kembalikan kelebihan potongan kepada pegawai beserta bukti potong paling lambat akhir Januari 2026, yaitu akhir bulan setelah masa pajak terakhir. Ketentuan pengembalian ini mengecualikan pajak yang ditanggung pemerintah.

Judge: lulus. Jawaban benar karena menetapkan pengembalian paling lambat akhir Januari 2026, yaitu akhir bulan berikutnya setelah Masa Pajak Terakhir Desember, dan klaim tersebut didukung oleh Pasal 1 serta Pasal 21 PMK 168/2023.

## aturan-09 (ulangan 2)

**Pertanyaan:** Untuk Desember 2025, total potongan sebelumnya dari gaji pegawai melebihi pajak setahunnya. Kapan perusahaan harus mengembalikan selisihnya?

**Jawaban aplikasi** (answered): 

- 2025-12: Perusahaan harus mengembalikan selisihnya paling lambat akhir bulan berikutnya setelah Masa Pajak Terakhir. Karena Desember 2025 adalah Masa Pajak Terakhir, batasnya adalah akhir Januari 2026. `pmk-168-2023/1, pmk-168-2023/21`

**Jawaban rujukan:** Kembalikan kelebihan potongan kepada pegawai beserta bukti potong paling lambat akhir Januari 2026, yaitu akhir bulan setelah masa pajak terakhir. Ketentuan pengembalian ini mengecualikan pajak yang ditanggung pemerintah.

Judge: lulus. Jawaban menyatakan batas akhir Januari 2026 karena Desember 2025 adalah Masa Pajak Terakhir, sesuai Pasal 1 angka 18 dan Pasal 21 ayat (1) PMK-168/2023 yang dikutip.

## aturan-09 (ulangan 3)

**Pertanyaan:** Untuk Desember 2025, total potongan sebelumnya dari gaji pegawai melebihi pajak setahunnya. Kapan perusahaan harus mengembalikan selisihnya?

**Jawaban aplikasi** (answered): 

- 2025-12: Selisih harus dikembalikan paling lambat akhir bulan berikutnya setelah Masa Pajak Terakhir, dan diberikan bersama bukti pemotongan Pajak Penghasilan Pasal 21. `pmk-168-2023/15, pmk-168-2023/21`

**Jawaban rujukan:** Kembalikan kelebihan potongan kepada pegawai beserta bukti potong paling lambat akhir Januari 2026, yaitu akhir bulan setelah masa pajak terakhir. Ketentuan pengembalian ini mengecualikan pajak yang ditanggung pemerintah.

Judge: **gagal**. Jawaban belum menyebutkan syarat pengembalian mengecualikan PPh 21 yang ditanggung pemerintah, sehingga pengguna jawaban dapat salah mengembalikan selisih meski tenggat akhirnya sudah benar secara implisit.

## aturan-10 (ulangan 1)

**Pertanyaan:** Pegawai tetap bekerja sepanjang 2024. Untuk gaji Desember, apakah saya cukup memakai persentase bulanan yang digunakan pada November?

**Jawaban aplikasi** (answered): 

- 2024-12: Tidak. Karena Desember adalah Masa Pajak Terakhir, pemotongan tidak cukup memakai persentase bulanan yang dipakai pada November. Untuk Desember, hitung sebagai selisih Pajak Penghasilan Pasal 21 setahun dengan Pajak Penghasilan Pasal 21 yang sudah dipotong pada masa-masa sebelumnya. `pmk-168-2023/1, pmk-168-2023/15, pmk-168-2023/19`

**Jawaban rujukan:** Hitung pajak setahun dengan tarif Pasal 17 atas penghasilan kena pajak setahun, lalu kurangi total potongan Januari sampai November. Selisih itu adalah hasil penghitungan Desember.

Judge: lulus. Jawaban benar karena sesuai rujukan dan kutipan Pasal 15 PMK 168/2023 menyatakan pemotongan Desember dihitung sebagai selisih pajak terutang setahun dengan pajak yang telah dipotong sebelumnya.

## aturan-10 (ulangan 2)

**Pertanyaan:** Pegawai tetap bekerja sepanjang 2024. Untuk gaji Desember, apakah saya cukup memakai persentase bulanan yang digunakan pada November?

**Jawaban aplikasi** (answered): 

- 2024-12: Tidak. Karena Desember 2024 adalah Masa Pajak Terakhir, pemotongan PPh 21 untuk pegawai tetap tidak memakai tarif efektif bulanan seperti November. Cara yang berlaku adalah selisih antara PPh 21 terutang selama 1 tahun pajak dengan PPh 21 yang sudah dipotong pada masa pajak selain Masa Pajak Terakhir. Untuk hitung PPh 21 terutang setahun, gunakan tarif Pasal 17 ayat (1) huruf a atas dasar pengenaan dan pemotongan setahun. `pmk-168-2023/1, pmk-168-2023/15`

**Jawaban rujukan:** Hitung pajak setahun dengan tarif Pasal 17 atas penghasilan kena pajak setahun, lalu kurangi total potongan Januari sampai November. Selisih itu adalah hasil penghitungan Desember.

Judge: lulus. Jawaban benar karena menjelaskan bahwa Desember bagi pegawai tetap sepanjang 2024 adalah Masa Pajak Terakhir sehingga pemotongan dihitung sebagai selisih PPh terutang setahun Pasal 17 atas DPP setahun dikurangi PPh yang telah dipotong pada masa selain Masa Pajak Terakhir, dan klaim tersebut didukung oleh definisi Masa Pajak Terakhir serta Pasal 15 PMK 168/2023.

## aturan-10 (ulangan 3)

**Pertanyaan:** Pegawai tetap bekerja sepanjang 2024. Untuk gaji Desember, apakah saya cukup memakai persentase bulanan yang digunakan pada November?

**Jawaban aplikasi** (answered): 

- 2024-12: Tidak. Untuk gaji Desember 2024, Anda tidak cukup memakai persentase bulanan yang dipakai pada November. Karena Desember adalah Masa Pajak Terakhir, pemotongan dilakukan dengan cara selisih antara PPh 21 setahun dengan PPh 21 yang sudah dipotong pada masa pajak selain Masa Pajak Terakhir. `pmk-168-2023/1, pmk-168-2023/15`

**Jawaban rujukan:** Hitung pajak setahun dengan tarif Pasal 17 atas penghasilan kena pajak setahun, lalu kurangi total potongan Januari sampai November. Selisih itu adalah hasil penghitungan Desember.

Judge: lulus. Jawaban benar karena Desember sebagai Masa Pajak Terakhir tidak memakai persentase bulanan, tetapi selisih antara PPh 21 setahun yang dihitung dengan tarif Pasal 17 dan PPh 21 Januari-November, sebagaimana didukung Pasal 15 PMK-168/2023.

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

- 2023-10: Ya. Untuk Oktober 2023, iuran pensiun yang dibayar pegawai melalui pemberi kerja ke dana pensiun yang disahkan dapat dikurangkan dari penghasilan bruto pegawai tetap. Karena Oktober 2023 bukan masa pajak terakhir, pemotongan bulanannya dihitung dengan metode masa berjalan, bukan final. `pmk-252-2008/8, pmk-252-2008/10, pmk-252-2008/13`
- 2024-10: Tidak. Untuk Oktober 2024, iuran pensiun tidak dikurangkan lagi secara terpisah saat pemotongan bulanan. Pemotongan memakai tarif efektif bulanan, dan tarif itu sudah mempertimbangkan iuran pensiun; pengurangan terpisah baru dipakai pada masa pajak terakhir. `pp-58-2023/2, pmk-168-2023/10, pmk-168-2023/15`

**Jawaban rujukan:** Pada Oktober 2023, kurangkan iuran terkait gaji tersebut saat memperkirakan penghasilan neto setahun. Potongan bulanannya adalah pajak atas perkiraan penghasilan kena pajak setahun dibagi 12. Pada Oktober 2024, kalikan tarif efektif bulanan langsung dengan bruto. Iuran yang memenuhi syarat dikurangkan ketika menghitung pajak setahun pada masa terakhir.

Judge: lulus. Jawaban aplikasi lulus karena sesuai rujukan bahwa iuran pensiun dikurangkan dalam pemotongan masa berjalan Oktober 2023, sementara untuk Oktober 2024 pemotongan bulanan memakai tarif efektif atas bruto tanpa pengurangan terpisah sampai masa pajak terakhir, dan klaim tersebut didukung oleh pasal yang dikutip.

## banding-02 (ulangan 2)

**Pertanyaan:** Bagaimana perlakuan iuran pensiun yang dibayar pegawai lewat perusahaan ke dana pensiun yang disahkan saat memotong gaji Oktober 2023 dan Oktober 2024? Pegawai bekerja penuh sepanjang kedua tahun.

**Jawaban aplikasi** (answered): 

- 2023-10: Iuran pensiun yang dibayar pegawai lewat perusahaan ke dana pensiun yang disahkan dapat dikurangkan dari penghasilan bruto pegawai tetap saat menghitung PPh 21. Karena Oktober 2023 bukan masa pajak terakhir, pemotongan bulanannya tetap mengikuti perhitungan masa biasa. `pmk-252-2008/10, pmk-252-2008/13`
- 2024-10: Untuk Oktober 2024, iuran pensiun tidak dikurangkan satu per satu dalam pemotongan bulanan. Pemotongan bulanannya memakai tarif efektif bulanan atas dasar pengenaan dan pemotongan; iuran pensiun baru diperhitungkan pada masa pajak terakhir. `pmk-168-2023/10, pmk-168-2023/15`

**Jawaban rujukan:** Pada Oktober 2023, kurangkan iuran terkait gaji tersebut saat memperkirakan penghasilan neto setahun. Potongan bulanannya adalah pajak atas perkiraan penghasilan kena pajak setahun dibagi 12. Pada Oktober 2024, kalikan tarif efektif bulanan langsung dengan bruto. Iuran yang memenuhi syarat dikurangkan ketika menghitung pajak setahun pada masa terakhir.

Judge: lulus. Jawaban aplikasi lulus karena sudah tepat membedakan masa 2023 yang iuran pensiun dikurangkan dalam perkiraan setahun dan masa 2024 yang pemotongan bulanannya memakai tarif efektif bulanan tanpa mengurangi iuran pensiun, dengan iuran baru diperhitungkan pada masa terakhir sesuai rujukan dan pasal yang dikutip.

## banding-02 (ulangan 3)

**Pertanyaan:** Bagaimana perlakuan iuran pensiun yang dibayar pegawai lewat perusahaan ke dana pensiun yang disahkan saat memotong gaji Oktober 2023 dan Oktober 2024? Pegawai bekerja penuh sepanjang kedua tahun.

**Jawaban aplikasi** (answered): 

- 2023-10: Untuk Oktober 2023, iuran pensiun yang dibayar pegawai lewat perusahaan ke dana pensiun yang pendiriannya telah disahkan dapat dikurangkan dari penghasilan bruto pegawai tetap. Karena Oktober 2023 bukan masa pajak terakhir, pemotongan bulan itu mengikuti cara bulanan untuk penghasilan teratur. `pmk-252-2008/10, pmk-252-2008/13`
- 2024-10: Untuk Oktober 2024, iuran pensiun itu tetap diakui sebagai pengurang, tetapi saat pemotongan bulanan tidak dikurangkan satu per satu. Pemotongan Oktober 2024 memakai tarif efektif bulanan atas penghasilan bruto, sedangkan pengurang seperti iuran pensiun baru diperhitungkan pada masa pajak terakhir. `pp-58-2023/2, pmk-168-2023/10, pmk-168-2023/15`

**Jawaban rujukan:** Pada Oktober 2023, kurangkan iuran terkait gaji tersebut saat memperkirakan penghasilan neto setahun. Potongan bulanannya adalah pajak atas perkiraan penghasilan kena pajak setahun dibagi 12. Pada Oktober 2024, kalikan tarif efektif bulanan langsung dengan bruto. Iuran yang memenuhi syarat dikurangkan ketika menghitung pajak setahun pada masa terakhir.

Judge: lulus. Jawaban aplikasi sesuai rujukan karena menyatakan iuran pensiun mengurangi perkiraan penghasilan neto pada pemotongan Oktober 2023 dengan metode PMK-252/PMK-13, sedangkan untuk Oktober 2024 pemotongan memakai tarif efektif bulanan atas bruto dan iuran diperhitungkan pada masa terakhir sesuai PP-58/PMK-168, serta klaim tersebut didukung kutipan pasal yang relevan.

## banding-03 (ulangan 1)

**Pertanyaan:** Untuk pegawai tetap yang bekerja penuh setahun, apakah plafon biaya jabatan saat tutup payroll Desember 2023 berubah pada Desember 2024?

**Jawaban aplikasi** (answered): 

- 2024-12: Tidak bisa dipastikan dari pasal yang diberikan apakah berubah dari Desember 2023. Untuk Desember 2024, plafon biaya jabatan pegawai tetap adalah 5% dari penghasilan bruto, paling banyak Rp500.000,00 sebulan atau Rp6.000.000,00 setahun. Pada Masa Pajak Terakhir, penghitungan dilakukan dengan cara selisih antara pajak setahun dan pajak yang sudah dipotong pada masa pajak selain masa pajak terakhir. `pmk-168-2023/10, pmk-168-2023/15`
- Belum terjawab: Pasal atau fakta untuk masa pajak Desember 2023 tidak diberikan, jadi tidak bisa dibandingkan apakah plafon berubah dari Desember 2023 ke Desember 2024.

**Jawaban rujukan:** Besarnya sama pada kedua masa, yaitu 5% dari penghasilan bruto dengan batas Rp6.000.000 setahun atau Rp500.000 sebulan. Dasar hukum Desember 2023 adalah Pasal 1 PMK 250/2008. Untuk Desember 2024, gunakan Pasal 10 PMK 168/2023.

Judge: **gagal**. Jawaban aplikasi tidak lulus karena tidak menegaskan bahwa plafon biaya jabatan tidak berubah dan sama pada Desember 2023 serta Desember 2024 sebagaimana rujukan.

## banding-03 (ulangan 2)

**Pertanyaan:** Untuk pegawai tetap yang bekerja penuh setahun, apakah plafon biaya jabatan saat tutup payroll Desember 2023 berubah pada Desember 2024?

**Jawaban aplikasi** (answered): 

- 2023-12: Pada 2023-12, plafon biaya jabatan untuk pegawai tetap adalah 5% dari penghasilan bruto, setinggi-tingginya Rp.6.000.000,00 setahun atau Rp.500.000,00 sebulan. `pmk-250-2008/1`
- 2024-12: Tidak berubah. Pada 2024-12, plafon biaya jabatan untuk pegawai tetap tetap 5% dari penghasilan bruto, paling banyak Rp6.000.000,00 setahun atau Rp500.000,00 sebulan. `pmk-168-2023/10`

**Jawaban rujukan:** Besarnya sama pada kedua masa, yaitu 5% dari penghasilan bruto dengan batas Rp6.000.000 setahun atau Rp500.000 sebulan. Dasar hukum Desember 2023 adalah Pasal 1 PMK 250/2008. Untuk Desember 2024, gunakan Pasal 10 PMK 168/2023.

Judge: lulus. Jawaban aplikasi benar menyatakan plafon biaya jabatan tidak berubah pada Desember 2024, dengan besaran 5% dari penghasilan bruto dan batas Rp6.000.000 setahun atau Rp500.000 sebulan yang didukung oleh Pasal 1 PMK 250/2008 dan Pasal 10 PMK 168/2023.

## banding-03 (ulangan 3)

**Pertanyaan:** Untuk pegawai tetap yang bekerja penuh setahun, apakah plafon biaya jabatan saat tutup payroll Desember 2023 berubah pada Desember 2024?

**Jawaban aplikasi** (answered): 

- 2024-12: Tidak. Untuk Desember 2024, biaya jabatan tetap 5% dari penghasilan bruto, dengan batas paling banyak Rp6.000.000,00 setahun atau Rp500.000,00 sebulan. Karena Desember adalah Masa Pajak Terakhir bagi pegawai tetap yang bekerja penuh setahun, pajaknya dihitung sebagai selisih pajak setahun dengan pajak yang sudah dipotong pada masa pajak selain Masa Pajak Terakhir. `pmk-168-2023/10, pmk-168-2023/15`
- Belum terjawab: Pasal yang diberikan tidak memuat aturan plafon biaya jabatan untuk Desember 2023, jadi perbandingan langsung 2023 ke 2024 tidak dapat dibuktikan dari pasal ini.

**Jawaban rujukan:** Besarnya sama pada kedua masa, yaitu 5% dari penghasilan bruto dengan batas Rp6.000.000 setahun atau Rp500.000 sebulan. Dasar hukum Desember 2023 adalah Pasal 1 PMK 250/2008. Untuk Desember 2024, gunakan Pasal 10 PMK 168/2023.

Judge: **gagal**. Jawaban tidak lulus karena klaim bahwa plafon Desember 2023 tidak berubah pada Desember 2024 tidak didukung kutipan Pasal 1 PMK 250/2008 sebagai dasar aturan Desember 2023, sehingga perbandingan dua masa itu belum terbukti dari pasal yang dikutip.

## banding-04 (ulangan 1)

**Pertanyaan:** Saat memeriksa payroll Juni 2022 dan Juni 2024, tanggal mana yang menentukan status PTKP untuk pegawai yang sudah tinggal dan bekerja di Indonesia sejak 2020?

**Jawaban aplikasi** (answered): 

- 2022-06: Status PTKP ditentukan berdasarkan keadaan pada awal tahun kalender. Untuk pegawai yang sudah tinggal dan bekerja di Indonesia sejak 2020, patokannya adalah 1 Januari 2022, bukan tanggal mulai tinggal di 2020. `pmk-252-2008/10`
- 2024-06: Status PTKP ditentukan berdasarkan keadaan pada awal tahun kalender atau awal tahun pajak. Untuk pegawai yang sudah tinggal dan bekerja di Indonesia sejak 2020, patokannya adalah 1 Januari 2024, bukan tanggal mulai tinggal di 2020. `pmk-168-2023/9, pp-58-2023/2`

**Jawaban rujukan:** Untuk Juni 2022, gunakan keadaan pada 1 Januari 2022. Untuk Juni 2024, gunakan keadaan pada 1 Januari 2024. Kedua aturan memakai keadaan pada awal tahun kalender untuk pegawai ini.

Judge: lulus. Jawaban aplikasi benar karena untuk pegawai yang sudah tinggal dan bekerja di Indonesia sejak 2020, patokan status PTKP pada Juni 2022 dan Juni 2024 adalah keadaan awal tahun kalender/tahun pajak, yaitu 1 Januari 2022 dan 1 Januari 2024, sesuai PMK 252/2008 ayat 7 serta PMK 168/2023 ayat 4 dan PP 58/2023 ayat 3.

## banding-04 (ulangan 2)

**Pertanyaan:** Saat memeriksa payroll Juni 2022 dan Juni 2024, tanggal mana yang menentukan status PTKP untuk pegawai yang sudah tinggal dan bekerja di Indonesia sejak 2020?

**Jawaban aplikasi** (answered): 

- 2022-06: PTKP ditentukan pada awal tahun kalender. Karena pegawai sudah tinggal dan bekerja di Indonesia sejak 2020, tanggal yang dipakai untuk Juni 2022 adalah 1 Januari 2022, bukan awal bulan. `pmk-252-2008/10`
- 2024-06: PTKP ditentukan pada awal tahun kalender. Karena pegawai sudah tinggal dan bekerja di Indonesia sejak 2020, tanggal yang dipakai untuk Juni 2024 adalah 1 Januari 2024, bukan awal bulan. `pmk-168-2023/9, pp-58-2023/2`

**Jawaban rujukan:** Untuk Juni 2022, gunakan keadaan pada 1 Januari 2022. Untuk Juni 2024, gunakan keadaan pada 1 Januari 2024. Kedua aturan memakai keadaan pada awal tahun kalender untuk pegawai ini.

Judge: lulus. Jawaban aplikasi lulus karena sesuai rujukan bahwa untuk Juni 2022 dan Juni 2024 status PTKP pegawai yang sudah bekerja sejak 2020 ditentukan berdasarkan keadaan 1 Januari tahun masing-masing, serta didukung kutipan PMK 252/2008 Pasal 10 dan PMK 168/2023 Pasal 9 yang menetapkan PTKP pada awal tahun kalender dengan pengecualian pegawai baru yang tidak relevan.

## banding-04 (ulangan 3)

**Pertanyaan:** Saat memeriksa payroll Juni 2022 dan Juni 2024, tanggal mana yang menentukan status PTKP untuk pegawai yang sudah tinggal dan bekerja di Indonesia sejak 2020?

**Jawaban aplikasi** (answered): 

- 2022-06: Untuk Juni 2022, status PTKP ditentukan pada awal tahun kalender, yaitu 1 Januari 2022. Karena pegawai sudah tinggal dan bekerja di Indonesia sejak 2020, pengecualian untuk pegawai yang baru datang dan menetap di Indonesia tidak berlaku. `pmk-252-2008/10`
- 2024-06: Untuk Juni 2024, status PTKP ditentukan pada awal tahun kalender, yaitu 1 Januari 2024. Karena pegawai sudah tinggal dan bekerja di Indonesia sejak 2020, pengecualian untuk pegawai yang baru datang dan menetap di Indonesia tidak berlaku. `pmk-168-2023/9`

**Jawaban rujukan:** Untuk Juni 2022, gunakan keadaan pada 1 Januari 2022. Untuk Juni 2024, gunakan keadaan pada 1 Januari 2024. Kedua aturan memakai keadaan pada awal tahun kalender untuk pegawai ini.

Judge: lulus. Jawaban aplikasi benar dan sesuai rujukan karena PTKP untuk pegawai yang sudah tinggal dan bekerja sejak 2020 ditentukan berdasarkan keadaan awal tahun kalender, yaitu 1 Januari 2022 dan 1 Januari 2024, serta didukung oleh pmk-252-2008/10 ayat (7) dan pmk-168-2023/9 ayat (4).

## banding-05 (ulangan 1)

**Pertanyaan:** Atasan ingin menerapkan tarif efektif bulanan pada slip Desember 2023 dan Januari 2024. Apakah caranya tepat untuk pegawai tetap yang bekerja penuh sepanjang kedua tahun?

**Jawaban aplikasi** (answered): 

- 2023-12: Tidak. Untuk masa pajak terakhir, PPh 21 pegawai tetap dihitung sebagai selisih pajak setahun dengan PPh 21 yang sudah dipotong pada masa-masa sebelumnya. Jadi tarif efektif bulanan bukan cara yang dipakai untuk slip Desember 2023. `pmk-252-2008/1, pmk-252-2008/13`
- 2024-01: Ya. Untuk masa pajak selain masa pajak terakhir, pegawai tetap dipotong dengan tarif efektif bulanan dikali dasar pengenaan dan pemotongan. Januari 2024 masuk masa ini. `pp-58-2023/2, pp-58-2023/5, pmk-168-2023/1, pmk-168-2023/15, pmk-168-2023/25`

**Jawaban rujukan:** Untuk Desember 2023, hitung pajak atas penghasilan kena pajak setahun, lalu kurangi potongan Januari sampai November. PP 58/2023 mulai berlaku pada 1 Januari 2024. Untuk Januari 2024, kalikan tarif efektif bulanan sesuai kategori PTKP dan lapisan bruto dengan penghasilan bruto bulan itu.

Judge: lulus. Jawaban aplikasi sesuai rujukan karena menyatakan Desember 2023 memakai metode tahunan dikurangi potongan Januari-November sesuai PMK 252/13, sedangkan Januari 2024 memakai tarif efektif bulanan sesuai PP 58/2023 yang berlaku 1 Januari 2024 dan PMK 168/2023/15.

## banding-05 (ulangan 2)

**Pertanyaan:** Atasan ingin menerapkan tarif efektif bulanan pada slip Desember 2023 dan Januari 2024. Apakah caranya tepat untuk pegawai tetap yang bekerja penuh sepanjang kedua tahun?

**Jawaban aplikasi** (answered): 

- 2023-12: Tidak. Untuk masa Desember 2023, pegawai tetap yang bekerja penuh dipotong pada masa pajak terakhir dengan menghitung selisih pajak terutang setahun terhadap PPh Pasal 21 yang sudah dipotong pada masa sebelumnya, jadi tarif efektif bulanan bukan cara yang dipakai untuk masa ini. `pmk-252-2008/1, pmk-252-2008/13`
- 2024-01: Ya. Untuk masa Januari 2024 yang bukan masa pajak terakhir, pegawai tetap dipotong dengan tarif efektif bulanan dikalikan dasar pengenaan dan pemotongan, sehingga cara itu tepat untuk masa ini. `pmk-168-2023/1, pmk-168-2023/13, pmk-168-2023/15`

**Jawaban rujukan:** Untuk Desember 2023, hitung pajak atas penghasilan kena pajak setahun, lalu kurangi potongan Januari sampai November. PP 58/2023 mulai berlaku pada 1 Januari 2024. Untuk Januari 2024, kalikan tarif efektif bulanan sesuai kategori PTKP dan lapisan bruto dengan penghasilan bruto bulan itu.

Judge: lulus. Kesimpulan aplikasi sudah tepat dan didukung kutipan bahwa Desember 2023 sebagai masa pajak terakhir dipotong berdasarkan selisih pajak setahun dengan potongan sebelumnya menurut PMK 252/2008 Pasal 13, sedangkan Januari 2024 bukan masa pajak terakhir dan tetap memakai tarif efektif bulanan sesuai PMK 168/2023 Pasal 13 dan 15.

## banding-05 (ulangan 3)

**Pertanyaan:** Atasan ingin menerapkan tarif efektif bulanan pada slip Desember 2023 dan Januari 2024. Apakah caranya tepat untuk pegawai tetap yang bekerja penuh sepanjang kedua tahun?

**Jawaban aplikasi** (answered): 

- 2023-12: Tidak. Untuk 2023-12 sebagai masa pajak terakhir, pegawai tetap tidak dihitung dengan tarif efektif bulanan. Yang berlaku adalah selisih antara PPh 21 setahun dengan PPh 21 yang sudah dipotong pada masa sebelumnya. `pmk-252-2008/13`
- 2024-01: Ya. Untuk 2024-01 yang bukan masa pajak terakhir, pegawai tetap dihitung dengan tarif efektif bulanan dikalikan dasar pengenaan dan pemotongan. `pp-58-2023/2, pmk-168-2023/15`

**Jawaban rujukan:** Untuk Desember 2023, hitung pajak atas penghasilan kena pajak setahun, lalu kurangi potongan Januari sampai November. PP 58/2023 mulai berlaku pada 1 Januari 2024. Untuk Januari 2024, kalikan tarif efektif bulanan sesuai kategori PTKP dan lapisan bruto dengan penghasilan bruto bulan itu.

Judge: lulus. Jawaban aplikasi sesuai rujukan karena Desember 2023 memakai metode tahunan dikurangi potongan masa sebelumnya, sedangkan Januari 2024 memakai tarif efektif bulanan, dan klaim itu didukung oleh Pasal PMK 252/2008/13 serta PP 58/2023/2 dan PMK 168/2023/15.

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

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun untuk masa pajak yang ditanyakan.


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

- 2024-07: Tidak. Di slip Juli 2024, iuran pensiun yang dibayar pegawai lewat perusahaan tidak dikurangkan dulu dari gaji sebelum dikali tarif efektif bulanan. Cara yang berlaku adalah tarif efektif bulanan dikalikan penghasilan bruto, dan pengurangan seperti iuran pensiun baru dipakai pada masa pajak terakhir. `pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/10`

**Jawaban rujukan:** Tidak. Kalikan tarif efektif bulanan langsung dengan penghasilan bruto Juli. Iuran baru dikurangkan saat menghitung pajak setahun pada masa pajak terakhir.

Judge: lulus. Jawaban aplikasi benar karena menyatakan iuran pensiun tidak dikurangkan dari gaji Juli sebelum tarif efektif bulanan, sejalan dengan rujukan dan dukungan PP 58/2023/2 serta PMK 168/2023/15 yang menerapkan tarif efektif bulanan pada penghasilan bruto untuk masa pajak selain masa pajak terakhir.

## baru-01 (ulangan 2)

**Pertanyaan:** Di slip Juli 2024, iuran pensiun yang dibayar pegawai lewat perusahaan dikurangkan dulu dari gaji sebelum dikali tarif efektif bulanan, atau tidak?

**Jawaban aplikasi** (answered): 

- 2024-07: Tidak. Untuk Juli 2024 yang bukan masa pajak terakhir, PPh 21 dihitung dengan tarif efektif bulanan dikali penghasilan bruto. Iuran pensiun memang termasuk pengurangan yang diperbolehkan, tetapi tidak dikurangkan dulu pada perhitungan bulan ini. `pmk-168-2023/8, pmk-168-2023/10, pmk-168-2023/15`

**Jawaban rujukan:** Tidak. Kalikan tarif efektif bulanan langsung dengan penghasilan bruto Juli. Iuran baru dikurangkan saat menghitung pajak setahun pada masa pajak terakhir.

Judge: lulus. Jawaban aplikasi sesuai rujukan bahwa pada Juli 2024 tarif efektif bulanan dikalikan penghasilan bruto dan iuran pensiun baru dikurangkan pada hitungan setahun/masa pajak terakhir, serta didukung oleh Pasal 8, 10, dan 15 PMK 168/2023.

## baru-01 (ulangan 3)

**Pertanyaan:** Di slip Juli 2024, iuran pensiun yang dibayar pegawai lewat perusahaan dikurangkan dulu dari gaji sebelum dikali tarif efektif bulanan, atau tidak?

**Jawaban aplikasi** (answered): 

- 2024-07: Tidak. Di slip Juli 2024, iuran pensiun tidak dikurangkan dulu dari gaji sebelum tarif efektif bulanan dipakai. Untuk masa pajak selain masa pajak terakhir, PPh 21 dihitung dengan tarif efektif bulanan dikali dasar pengenaan yang berupa penghasilan bruto. Iuran pensiun baru masuk sebagai pengurang dalam penghitungan neto pada masa pajak terakhir. `pmk-168-2023/15, pp-58-2023/2, pmk-168-2023/10`

**Jawaban rujukan:** Tidak. Kalikan tarif efektif bulanan langsung dengan penghasilan bruto Juli. Iuran baru dikurangkan saat menghitung pajak setahun pada masa pajak terakhir.

Judge: lulus. Jawaban aplikasi lulus karena menyatakan dengan benar bahwa iuran pensiun tidak dikurangkan sebelum penerapan tarif efektif bulanan dan ketentuan itu didukung rujukan serta kutipan yang menunjukkan tarif efektif bulanan masa pajak selain masa pajak terakhir diterapkan atas penghasilan bruto, sementara iuran pensiun menjadi pengurang pada penghitungan setahun masa pajak terakhir.

## baru-02 (ulangan 1)

**Pertanyaan:** Seorang pegawai membayar zakat lewat perusahaan ke lembaga amil zakat resmi. Apakah potongan PPh 21 di slip Maret 2025 jadi lebih kecil karena zakat itu?

**Jawaban aplikasi** (answered): 

- 2025-03: Tidak. Untuk Maret 2025, potongan PPh 21 belum menjadi lebih kecil karena zakat itu. Pada masa pajak selain masa pajak terakhir, pemotongan dihitung dengan tarif efektif bulanan dikali penghasilan bruto, dan pengurang seperti zakat baru diperhitungkan pada masa pajak terakhir. `pmk-168-2023/10, pmk-168-2023/15`

**Jawaban rujukan:** Tidak untuk Maret 2025, karena potongannya adalah tarif efektif bulanan dikali penghasilan bruto. Zakat tersebut dikurangkan saat menghitung pajak setahun pada masa pajak terakhir.

Judge: lulus. Jawaban sesuai rujukan bahwa PPh 21 Maret 2025 tidak lebih kecil karena zakat, pemotongan masa selain terakhir memakai tarif efektif, dan zakat diperhitungkan pada masa pajak terakhir, dengan dukungan Pasal 10 dan 15 PMK 168/2023.

## baru-02 (ulangan 2)

**Pertanyaan:** Seorang pegawai membayar zakat lewat perusahaan ke lembaga amil zakat resmi. Apakah potongan PPh 21 di slip Maret 2025 jadi lebih kecil karena zakat itu?

**Jawaban aplikasi** (answered): 

- 2025-03: Tidak. Untuk 2025-03, potongan PPh 21 dihitung dengan tarif efektif bulanan dikali penghasilan bruto 1 masa pajak. Zakat melalui pemberi kerja baru menjadi pengurang pada perhitungan tahun pajak di masa pajak terakhir, bukan pada 2025-03. `pmk-168-2023/15, pmk-168-2023/8, pmk-168-2023/10`

**Jawaban rujukan:** Tidak untuk Maret 2025, karena potongannya adalah tarif efektif bulanan dikali penghasilan bruto. Zakat tersebut dikurangkan saat menghitung pajak setahun pada masa pajak terakhir.

Judge: lulus. Jawaban aplikasi sesuai dengan rujukan dan didukung pasal-pasal PMK 168/2023 yang menyebutkan pemotongan bulanan memakai tarif efektif atas penghasilan bruto serta zakat melalui pemberi kerja menjadi pengurang pada penghitungan tahunan di Masa Pajak Terakhir.

## baru-02 (ulangan 3)

**Pertanyaan:** Seorang pegawai membayar zakat lewat perusahaan ke lembaga amil zakat resmi. Apakah potongan PPh 21 di slip Maret 2025 jadi lebih kecil karena zakat itu?

**Jawaban aplikasi** (answered): 

- 2025-03: Tidak. Untuk 2025-03, potongan PPh 21 masih dihitung dengan tarif efektif bulanan atas penghasilan bruto, jadi zakat yang dibayar lewat perusahaan belum membuat slip Maret 2025 lebih kecil. Zakat itu baru menjadi pengurang pada masa pajak terakhir. `pmk-168-2023/15, pmk-168-2023/10`

**Jawaban rujukan:** Tidak untuk Maret 2025, karena potongannya adalah tarif efektif bulanan dikali penghasilan bruto. Zakat tersebut dikurangkan saat menghitung pajak setahun pada masa pajak terakhir.

Judge: lulus. Jawaban sesuai dengan rujukan karena Pasal 15 menunjukkan PPh 21 masa selain masa terakhir dihitung dengan tarif efektif bulanan atas penghasilan bruto, dan Pasal 10 mendukung zakat sebagai pengurang yang relevan untuk penghitungan tahunan pada masa pajak terakhir.

## baru-03 (ulangan 1)

**Pertanyaan:** Karyawati kami sudah menikah dan punya dua anak. Suaminya bekerja. Untuk gaji September 2024, PTKP apa saja yang diperhitungkan untuk dia?

**Jawaban aplikasi** (answered): 

- 2024-09: Untuk karyawati yang sudah menikah dan suaminya bekerja, PTKP yang diperhitungkan hanya PTKP untuk dirinya sendiri. Tambahan PTKP untuk status kawin, untuk suami, dan untuk dua anak tidak dipakai. `pmk-168-2023/9`

**Jawaban rujukan:** Hanya PTKP untuk dirinya sendiri, yaitu Rp54.000.000 setahun. Tambahan status kawin dan tanggungan tidak dihitung karena suaminya berpenghasilan.

Judge: lulus. Jawaban aplikasi benar karena sesuai rujukan dan Pasal 9 PMK-168/2023 yang menyebut karyawati kawin hanya mendapat PTKP diri sendiri, kecuali dapat menunjukkan keterangan bahwa suaminya tidak menerima/punya penghasilan.

## baru-03 (ulangan 2)

**Pertanyaan:** Karyawati kami sudah menikah dan punya dua anak. Suaminya bekerja. Untuk gaji September 2024, PTKP apa saja yang diperhitungkan untuk dia?

**Jawaban aplikasi** (answered): 

- 2024-09: Untuk gaji September 2024, yang diperhitungkan hanya PTKP untuk dirinya sendiri. PTKP kawin dan PTKP tanggungan tidak dipakai karena dia karyawati kawin dan suaminya bekerja. `pmk-168-2023/9, pp-58-2023/2`

**Jawaban rujukan:** Hanya PTKP untuk dirinya sendiri, yaitu Rp54.000.000 setahun. Tambahan status kawin dan tanggungan tidak dihitung karena suaminya berpenghasilan.

Judge: lulus. Jawaban sudah sesuai rujukan karena karyawati kawin yang suaminya bekerja hanya menggunakan PTKP untuk dirinya sendiri, dan hal ini didukung oleh PMK 168/2023/9 ayat (2).

## baru-03 (ulangan 3)

**Pertanyaan:** Karyawati kami sudah menikah dan punya dua anak. Suaminya bekerja. Untuk gaji September 2024, PTKP apa saja yang diperhitungkan untuk dia?

**Jawaban aplikasi** (answered): 

- 2024-09: Untuk karyawati yang sudah menikah dan suaminya bekerja, yang diperhitungkan hanya PTKP untuk diri sendiri. Tambahan status kawin dan tanggungan anak tidak dipakai. Jika memakai angka PTKP, nilainya Rp54.000.000 setahun. `pmk-168-2023/9, pmk-101-2016/1`

**Jawaban rujukan:** Hanya PTKP untuk dirinya sendiri, yaitu Rp54.000.000 setahun. Tambahan status kawin dan tanggungan tidak dihitung karena suaminya berpenghasilan.

Judge: lulus. Jawaban benar menyatakan PTKP karyawati kawin dengan suami bekerja hanya untuk dirinya sendiri Rp54.000.000 setahun, sesuai dengan rujukan dan didukung oleh kutipan PMK 168/2023 serta PMK 101/2016.

## baru-04 (ulangan 1)

**Pertanyaan:** Anak pegawai kami lahir April 2023. Kapan paling lambat dia menyerahkan surat pernyataan tanggungan yang baru ke perusahaan?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Paling lambat sebelum tahun kalender berikutnya mulai, yaitu sebelum 1 Januari 2024.

Otomatis: **gagal**

## baru-04 (ulangan 2)

**Pertanyaan:** Anak pegawai kami lahir April 2023. Kapan paling lambat dia menyerahkan surat pernyataan tanggungan yang baru ke perusahaan?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun untuk masa pajak yang ditanyakan.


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

- 2024-08: PPh 21-nya harus dipotong paling lambat akhir Agustus 2024. Karena gaji sudah terutang pada 31 Agustus 2024, sedangkan pembayaran baru 5 September 2024, yang dipakai adalah saat terutang yang terjadi lebih dahulu. `pmk-168-2023/19, pmk-168-2023/20`

**Jawaban rujukan:** Paling lambat akhir Agustus 2024. Pajak terutang saat gaji dibayar atau menjadi terutang, mana yang lebih dulu, dan dipotong paling lambat akhir bulan itu.

Judge: lulus. Jawaban aplikasi benar bahwa PPh 21 masa Agustus 2024 harus dipotong paling lambat akhir Agustus karena gaji menjadi terutang pada 31 Agustus sebelum dibayar pada 5 September, dan aturan tersebut didukung oleh kutipan Pasal 19 PMK 168/2023 tentang saat terutang mana yang lebih dahulu serta pemotongan paling lambat akhir bulan saat terutang.

## baru-05 (ulangan 2)

**Pertanyaan:** Gaji Agustus 2024 sudah menjadi hak pegawai pada 31 Agustus, tetapi baru ditransfer 5 September. Paling lambat kapan PPh 21-nya harus dipotong?

**Jawaban aplikasi** (answered): 

- 2024-08: PPh 21 atas gaji Agustus 2024 paling lambat dipotong pada 31 Agustus 2024, karena pemotongan dilakukan untuk setiap Masa Pajak dan paling lambat akhir bulan saat terutang. Jika gaji sudah menjadi hak pada 31 Agustus, saat terutangnya adalah 31 Agustus. `pmk-168-2023/19, pmk-168-2023/20`

**Jawaban rujukan:** Paling lambat akhir Agustus 2024. Pajak terutang saat gaji dibayar atau menjadi terutang, mana yang lebih dulu, dan dipotong paling lambat akhir bulan itu.

Judge: lulus. Jawaban aplikasi benar menyimpulkan PPh 21 paling lambat dipotong pada 31 Agustus 2024 karena gaji sudah menjadi hak pada tanggal tersebut sesuai rujukan, dan klaim itu didukung oleh PMK-168/2023 pasal 19 yang mengatur saat terutang pada pembayaran atau terutangnya penghasilan yang lebih dahulu serta pemotongan paling lambat akhir bulan saat terutang.

## baru-05 (ulangan 3)

**Pertanyaan:** Gaji Agustus 2024 sudah menjadi hak pegawai pada 31 Agustus, tetapi baru ditransfer 5 September. Paling lambat kapan PPh 21-nya harus dipotong?

**Jawaban aplikasi** (answered): 

- 2024-08: Paling lambat PPh 21 gaji Agustus 2024 dipotong pada 31 Agustus 2024. Karena penghasilan sudah terutang pada 31 Agustus, pemotongan untuk masa pajak itu harus dilakukan paling lambat akhir bulan saat terutang. Transfer pada 5 September tidak mengubah batas waktunya. `pmk-168-2023/19, pmk-168-2023/20`

**Jawaban rujukan:** Paling lambat akhir Agustus 2024. Pajak terutang saat gaji dibayar atau menjadi terutang, mana yang lebih dulu, dan dipotong paling lambat akhir bulan itu.

Judge: lulus. Jawaban aplikasi benar bahwa PPh 21 harus dipotong paling lambat akhir Agustus 2024 karena penghasilan sudah terutang pada 31 Agustus, dan klaim itu didukung oleh PMK 168/2023 Pasal 19 ayat (1) huruf a serta ayat (3) yang menetapkan pemotongan paling lambat akhir bulan saat terutang, mana yang lebih dahulu antara pembayaran dan terutang.

## baru-06 (ulangan 1)

**Pertanyaan:** Untuk slip Mei 2022, berapa persen tarif pajak atas bagian penghasilan kena pajak setahun yang di atas Rp60 juta sampai Rp250 juta?

**Jawaban aplikasi** (answered): 

- 2022-05: Tarifnya 15% untuk bagian Penghasilan Kena Pajak setahun di atas Rp60.000.000,00 sampai Rp250.000.000,00. Karena Mei 2022 bukan masa pajak terakhir, tarif masa pajak diterapkan atas perkiraan penghasilan setahun. `uu-7-2021/17, pmk-252-2008/13`

**Jawaban rujukan:** Tarifnya 15% untuk bagian penghasilan kena pajak di atas Rp60.000.000 sampai dengan Rp250.000.000.

Judge: lulus. Jawaban sesuai rujukan bahwa tarif 15% berlaku atas bagian PKP setahun di atas Rp60 juta sampai Rp250 juta dan didukung kutipan Pasal 17 UU 7/2021 serta penjelasan Pasal 13 PMK 252/2008 tentang penerapan tarif atas perkiraan penghasilan setahun untuk masa pajak bukan terakhir.

## baru-06 (ulangan 2)

**Pertanyaan:** Untuk slip Mei 2022, berapa persen tarif pajak atas bagian penghasilan kena pajak setahun yang di atas Rp60 juta sampai Rp250 juta?

**Jawaban aplikasi** (answered): 

- 2022-05: Tarif pajak untuk bagian Penghasilan Kena Pajak setahun di atas Rp60.000.000,00 sampai Rp250.000.000,00 adalah 15%. Karena 2022-05 bukan masa pajak terakhir, perhitungan masa ini memakai perkiraan penghasilan setahun. `uu-7-2021/17, pmk-252-2008/13`

**Jawaban rujukan:** Tarifnya 15% untuk bagian penghasilan kena pajak di atas Rp60.000.000 sampai dengan Rp250.000.000.

Judge: lulus. Jawaban benar karena tarif 15% didukung oleh Pasal 17 UU PPh yang dikutip dan pernyataan perhitungan masa pajak bukan terakhir memakai perkiraan penghasilan setahun didukung oleh Pasal 13 PMK 252/2008.

## baru-06 (ulangan 3)

**Pertanyaan:** Untuk slip Mei 2022, berapa persen tarif pajak atas bagian penghasilan kena pajak setahun yang di atas Rp60 juta sampai Rp250 juta?

**Jawaban aplikasi** (answered): 

- 2022-05: Ya. Untuk Mei 2022 yang bukan masa pajak terakhir, tarif atas lapisan Penghasilan Kena Pajak setahun di atas Rp60.000.000,00 sampai Rp250.000.000,00 adalah 15%. `pmk-252-2008/13, uu-7-2021/17`

**Jawaban rujukan:** Tarifnya 15% untuk bagian penghasilan kena pajak di atas Rp60.000.000 sampai dengan Rp250.000.000.

Judge: lulus. Jawaban benar menyebut tarif 15% untuk bagian PKP setahun di atas Rp60 juta sampai Rp250 juta, dan kondisinya untuk Mei 2022 non-masa terakhir didukung oleh PMK 252/2008 Pasal 13 serta UU 7/2021 Pasal 17.

## baru-07 (ulangan 1)

**Pertanyaan:** Pegawai tetap kami juga digaji perusahaan lain sepanjang 2024. Waktu tutup payroll Desember 2024, apakah batas biaya jabatannya harus dibagi dengan perusahaan itu?

**Jawaban aplikasi** (answered): 

- 2024-12: Tidak. Untuk Pegawai Tetap yang menerima penghasilan lebih dari satu pemberi kerja, biaya jabatan dihitung pada masing-masing pemberi kerja. Jadi batas biaya jabatan tidak dibagi dengan perusahaan lain. Karena Desember 2024 adalah Masa Pajak Terakhir, pemotongan Desember dihitung sebagai selisih pajak setahun dengan yang sudah dipotong pada Masa Pajak selain Masa Pajak Terakhir. `pmk-168-2023/10, pmk-168-2023/15, pmk-168-2023/19`

**Jawaban rujukan:** Tidak. Biaya jabatan dihitung di masing-masing pemberi kerja, jadi perusahaan memakai batas Rp6.000.000 setahun secara penuh.

Judge: lulus. Jawaban sesuai rujukan dan didukung kutipan Pasal PMK 168/2023 tentang biaya jabatan dihitung pada masing-masing pemberi kerja serta pemotongan masa pajak terakhir, tanpa langkah yang membuat pemotongan salah.

## baru-07 (ulangan 2)

**Pertanyaan:** Pegawai tetap kami juga digaji perusahaan lain sepanjang 2024. Waktu tutup payroll Desember 2024, apakah batas biaya jabatannya harus dibagi dengan perusahaan itu?

**Jawaban aplikasi** (answered): 

- 2024-12: Tidak. Batas biaya jabatan tidak dibagi dengan perusahaan lain. Jika pegawai tetap menerima penghasilan dari lebih dari satu pemberi kerja, biaya jabatan dihitung pada masing-masing pemberi kerja. Untuk Masa Pajak Terakhir Desember 2024, pemotongan PPh 21 dihitung sebagai selisih pajak setahun dengan pajak yang sudah dipotong pada masa pajak sebelumnya. `pmk-168-2023/10, pmk-168-2023/15`

**Jawaban rujukan:** Tidak. Biaya jabatan dihitung di masing-masing pemberi kerja, jadi perusahaan memakai batas Rp6.000.000 setahun secara penuh.

Judge: lulus. Jawaban aplikasi benar karena menyatakan biaya jabatan tidak dibagi dan dihitung pada masing-masing pemberi kerja, serta didukung oleh PMK 168/2023 Pasal 10 dan Pasal 15 yang dikutip.

## baru-07 (ulangan 3)

**Pertanyaan:** Pegawai tetap kami juga digaji perusahaan lain sepanjang 2024. Waktu tutup payroll Desember 2024, apakah batas biaya jabatannya harus dibagi dengan perusahaan itu?

**Jawaban aplikasi** (answered): 

- 2024-12: Tidak. Untuk Pegawai Tetap yang menerima penghasilan dari lebih dari satu pemberi kerja, biaya jabatan dihitung pada masing-masing pemberi kerja, jadi batasnya tidak dibagi dengan perusahaan lain. `pmk-168-2023/10, pmk-168-2023/15`

**Jawaban rujukan:** Tidak. Biaya jabatan dihitung di masing-masing pemberi kerja, jadi perusahaan memakai batas Rp6.000.000 setahun secara penuh.

Judge: lulus. Jawaban aplikasi benar karena PMK-168/2023 Pasal 10 ayat (3) menyatakan biaya jabatan untuk pegawai tetap yang menerima penghasilan dari lebih dari satu pemberi kerja dihitung pada masing-masing pemberi kerja sehingga batas Rp6.000.000 setahun tidak dibagi.

## baru-08 (ulangan 1)

**Pertanyaan:** Staf baru menghitung slip Februari 2024 dengan memperkirakan pajak setahun lalu membaginya 12. Apakah cara itu benar?

**Jawaban aplikasi** (answered): 

- 2024-02: Tidak. Untuk Februari 2024 yang bukan masa pajak terakhir, pemotongan dilakukan dengan tarif efektif bulanan dikali dasar pengenaan dan pemotongan. Cara menghitung pajak setahun lalu dibagi 12 bukan cara yang berlaku untuk masa ini. `pp-58-2023/2, pmk-168-2023/15, pmk-168-2023/19`

**Jawaban rujukan:** Tidak. Februari 2024 memakai tarif efektif bulanan dikali penghasilan bruto bulan itu. Cara setahun dibagi 12 berlaku sampai November 2023.

Judge: lulus. Jawaban aplikasi benar menyatakan cara itu tidak tepat untuk Februari 2024 dan menggunakan tarif efektif bulanan atas dasar pengenaan/pemotongan, sesuai PMK 168/2023 Pasal 15 serta PP 58/2023 Pasal 2.

## baru-08 (ulangan 2)

**Pertanyaan:** Staf baru menghitung slip Februari 2024 dengan memperkirakan pajak setahun lalu membaginya 12. Apakah cara itu benar?

**Jawaban aplikasi** (answered): 

- 2024-02: Tidak. Untuk Februari 2024, pemotongan memakai tarif efektif bulanan dikali penghasilan bruto. Cara memperkirakan pajak setahun lalu dibagi 12 bukan cara yang berlaku untuk masa ini. `pp-58-2023/2, pmk-168-2023/15`

**Jawaban rujukan:** Tidak. Februari 2024 memakai tarif efektif bulanan dikali penghasilan bruto bulan itu. Cara setahun dibagi 12 berlaku sampai November 2023.

Judge: lulus. Jawaban benar sesuai rujukan karena untuk Februari 2024 pemotongan PPh 21 pegawai tetap memakai tarif efektif bulanan atas penghasilan bruto bulan tersebut, bukan estimasi pajak setahun dibagi 12, dan klaim ini didukung oleh PP 58/2023/2 serta PMK 168/2023/15.

## baru-08 (ulangan 3)

**Pertanyaan:** Staf baru menghitung slip Februari 2024 dengan memperkirakan pajak setahun lalu membaginya 12. Apakah cara itu benar?

**Jawaban aplikasi** (answered): 

- 2024-02: Tidak. Untuk Februari 2024, yang dipakai adalah tarif efektif bulanan dikali penghasilan bruto tanpa pengurang. Cara menghitung pajak setahun lalu dibagi 12 dipakai untuk Masa Pajak Terakhir, bukan Februari. `pmk-168-2023/15, pmk-168-2023/19, pmk-168-2023/20, pp-58-2023/2`

**Jawaban rujukan:** Tidak. Februari 2024 memakai tarif efektif bulanan dikali penghasilan bruto bulan itu. Cara setahun dibagi 12 berlaku sampai November 2023.

Judge: **gagal**. Jawaban tidak lulus karena klaim bahwa metode perkiraan pajak setahun lalu dibagi 12 dipakai untuk Masa Pajak Terakhir bertentangan dengan Pasal 15 PMK-168/2023 dan contoh PP-58/2023 yang menetapkan Masa Pajak Terakhir dihitung sebagai selisih pajak terutang setahun dikurangi pemotongan masa pajak selain Masa Pajak Terakhir, bukan dibagi dua belas.

## baru-09 (ulangan 1)

**Pertanyaan:** Saat menghitung pajak setahun di Desember 2023 dan Desember 2024, apakah zakat yang dibayar pegawai lewat perusahaan boleh mengurangi penghasilannya?

**Jawaban aplikasi** (answered): 

- 2023-12: Tidak. Untuk pegawai tetap di masa ini, pengurang penghasilan neto hanya biaya jabatan dan iuran pensiun atau iuran hari tua/jaminan hari tua. Zakat hanya disebut bukan penghasilan jika diterima dari badan atau lembaga amil zakat, bukan sebagai pengurang penghasilan. `pmk-252-2008/10, pmk-252-2008/8`
- 2024-12: Ya, untuk pegawai tetap. Zakat atau sumbangan keagamaan yang sifatnya wajib dapat mengurangi penghasilan neto jika dibayarkan melalui pemberi kerja kepada badan amil zakat, lembaga amil zakat, atau lembaga keagamaan yang dibentuk atau disahkan pemerintah saat menghitung pajak setahun di masa pajak terakhir. `pmk-168-2023/10, pmk-168-2023/15`

**Jawaban rujukan:** Pada Desember 2023 tidak, karena pengurang dalam pemotongan hanya biaya jabatan dan iuran pensiun atau hari tua. Pada Desember 2024 boleh, jika zakat dibayar melalui pemberi kerja kepada lembaga yang dibentuk atau disahkan pemerintah.

Judge: lulus. Jawaban aplikasi sesuai rujukan dan didukung kutipan pasal: untuk Desember 2023 zakat bukan pengurang karena PMK 252/2008 Pasal 10 hanya memperbolehkan biaya jabatan dan iuran pensiun/JHT, sedangkan untuk Desember 2024 zakat dapat mengurangi penghasilan neto pegawai tetap di masa pajak terakhir jika dibayar melalui pemberi kerja kepada badan/lembaga amil zakat atau lembaga keagamaan yang dibentuk/disahkan pemerintah sesuai PMK 168/2023 Pasal 10 dan Pasal 15.

## baru-09 (ulangan 2)

**Pertanyaan:** Saat menghitung pajak setahun di Desember 2023 dan Desember 2024, apakah zakat yang dibayar pegawai lewat perusahaan boleh mengurangi penghasilannya?

**Jawaban aplikasi** (answered): 

- 2023-12: Tidak. Untuk masa pajak Desember 2023, zakat yang dibayar pegawai lewat perusahaan tidak disebut sebagai pengurang penghasilan dalam penghitungan PPh 21 setahun. Pengurang yang disebut untuk pegawai tetap hanya biaya jabatan dan iuran tertentu yang terkait pensiun atau hari tua. `pmk-252-2008/10, pmk-252-2008/8`
- 2024-12: Ya. Untuk masa pajak Desember 2024, zakat yang dibayarkan melalui pemberi kerja kepada badan amil zakat, lembaga amil zakat, atau lembaga keagamaan yang dibentuk atau disahkan pemerintah dapat mengurangi penghasilan neto pegawai dalam penghitungan PPh 21 setahun. `pmk-168-2023/10, pmk-168-2023/17`

**Jawaban rujukan:** Pada Desember 2023 tidak, karena pengurang dalam pemotongan hanya biaya jabatan dan iuran pensiun atau hari tua. Pada Desember 2024 boleh, jika zakat dibayar melalui pemberi kerja kepada lembaga yang dibentuk atau disahkan pemerintah.

Judge: lulus. Jawaban aplikasi sesuai rujukan dan didukung pasal yang dikutip karena menyebut Desember 2023 tidak boleh berdasarkan PMK 252/2008 Pasal 10, serta Desember 2024 boleh dengan syarat dibayar melalui pemberi kerja kepada lembaga amil/keagamaan yang dibentuk atau disahkan pemerintah sesuai PMK 168/2023 Pasal 10 dan 17.

## baru-09 (ulangan 3)

**Pertanyaan:** Saat menghitung pajak setahun di Desember 2023 dan Desember 2024, apakah zakat yang dibayar pegawai lewat perusahaan boleh mengurangi penghasilannya?

**Jawaban aplikasi** (answered): 

- 2023-12: Tidak. Untuk perhitungan pajak setahun di Desember 2023, zakat yang dibayar pegawai lewat perusahaan tidak disebut sebagai pengurang penghasilan pegawai. Yang disebut sebagai pengurang untuk pegawai tetap hanya biaya jabatan dan iuran pensiun atau iuran hari tua. Zakat hanya disebut sebagai bukan penghasilan yang dipotong PPh 21 jika diterima oleh orang pribadi yang berhak dari badan atau lembaga amil zakat yang dibentuk atau disahkan pemerintah. `pmk-252-2008/10, pmk-252-2008/8, pmk-252-2008/13`
- 2024-12: Ya. Untuk perhitungan pajak setahun di Desember 2024, zakat atau sumbangan keagamaan yang sifatnya wajib boleh mengurangi penghasilan pegawai jika dibayarkan melalui pemberi kerja kepada badan amil zakat, lembaga amil zakat, atau lembaga keagamaan yang dibentuk atau disahkan pemerintah. Pada masa pajak terakhir, pajak dihitung sebagai selisih pajak setahun dengan pajak yang sudah dipotong pada masa sebelumnya. `pmk-168-2023/10, pmk-168-2023/15`

**Jawaban rujukan:** Pada Desember 2023 tidak, karena pengurang dalam pemotongan hanya biaya jabatan dan iuran pensiun atau hari tua. Pada Desember 2024 boleh, jika zakat dibayar melalui pemberi kerja kepada lembaga yang dibentuk atau disahkan pemerintah.

Judge: lulus. Jawaban aplikasi lulus karena sesuai rujukan dan pasal yang dikutip, yaitu zakat tidak menjadi pengurang penghasilan untuk perhitungan Desember 2023, tetapi dapat mengurangi penghasilan pada Desember 2024 jika dibayarkan melalui pemberi kerja kepada lembaga yang dibentuk atau disahkan pemerintah.

## baru-10 (ulangan 1)

**Pertanyaan:** Apa beda cara menghitung potongan gaji tetap di slip Juli 2023 dan Juli 2024?

**Jawaban aplikasi** (answered): 

- 2023-07: Potongan Juli 2023 dihitung dari penghasilan neto pegawai tetap. Caranya: penghasilan bruto dikurangi biaya jabatan dan iuran terkait gaji, lalu dikurangi PTKP, kemudian penghasilan teratur diproyeksikan setahun, dikenai tarif Pasal 17, dan hasilnya dibagi 12 untuk potongan bulan itu. `pmk-252-2008/10, pmk-252-2008/13, uu-7-2021/17`
- 2024-07: Potongan Juli 2024 dihitung dengan tarif efektif bulanan. Yang dipakai adalah tarif efektif bulanan dikalikan penghasilan bruto 1 masa pajak. Tarif efektif bulanan ini sudah mempertimbangkan biaya jabatan, iuran pensiun, dan PTKP, jadi perhitungan bulan Juli tidak memakai pengurangan itu lagi secara terpisah. `pmk-168-2023/8, pmk-168-2023/10, pmk-168-2023/15, pp-58-2023/2`

**Jawaban rujukan:** Pada Juli 2023, perkirakan penghasilan setahun, hitung pajaknya dengan tarif Pasal 17, lalu bagi 12. Pada Juli 2024, kalikan tarif efektif bulanan dengan penghasilan bruto bulan itu.

Judge: lulus. Jawaban sesuai rujukan dan didukung pasal yang dikutip, karena menjelaskan cara Juli 2023 berbasis neto dikurangi PTKP lalu disetahunkan dan dikenai tarif Pasal 17 dibagi 12, serta cara Juli 2024 berbasis tarif efektif bulanan dikalikan penghasilan bruto tanpa pengurangan terpisah.

## baru-10 (ulangan 2)

**Pertanyaan:** Apa beda cara menghitung potongan gaji tetap di slip Juli 2023 dan Juli 2024?

**Jawaban aplikasi** (answered): 

- 2023-07: Juli 2023 dihitung dari gaji bruto yang dikurangi dulu dengan biaya jabatan dan iuran pensiun. Setelah itu penghasilan dihitung untuk setahun, lalu PPh bulan Juli adalah pajak setahun dibagi 12. `pmk-252-2008/10, pmk-252-2008/13`
- 2024-07: Juli 2024 dihitung dengan tarif efektif bulanan dikali gaji bruto bulan itu tanpa pengurang dulu. Biaya jabatan, iuran pensiun, dan zakat baru diperhitungkan pada masa pajak terakhir. `pp-58-2023/2, pmk-168-2023/15`

**Jawaban rujukan:** Pada Juli 2023, perkirakan penghasilan setahun, hitung pajaknya dengan tarif Pasal 17, lalu bagi 12. Pada Juli 2024, kalikan tarif efektif bulanan dengan penghasilan bruto bulan itu.

Judge: lulus. Jawaban aplikasi konsisten dengan rujukan dan kutipan karena Juli 2023 memakai estimasi tahunan Pasal 17 lalu dibagi 12, sedangkan Juli 2024 memakai tarif efektif bulanan atas penghasilan bruto dengan penyesuaian pada masa pajak terakhir.

## baru-10 (ulangan 3)

**Pertanyaan:** Apa beda cara menghitung potongan gaji tetap di slip Juli 2023 dan Juli 2024?

**Jawaban aplikasi** (answered): 

- 2023-07: Untuk Juli 2023, potongan gaji tetap dihitung dengan metode lama. Penghasilan bruto pegawai tetap dikurangi biaya jabatan, iuran pensiun yang terkait gaji, dan jika ada zakat/sumbangan keagamaan yang memenuhi syarat. Lalu penghitungan PPh 21 untuk masa pajak selain masa pajak terakhir dilakukan dengan perkiraan penghasilan setahun dan tarif Pasal 17, lalu hasilnya dibagi 12 untuk potongan bulanannya. `pmk-252-2008/10, pmk-252-2008/13, pmk-252-2008/8, pmk-101-2016/1`
- 2024-07: Untuk Juli 2024, potongan gaji tetap dihitung dengan tarif efektif bulanan. Dasarnya penghasilan bruto 1 masa pajak tanpa pengurang pada bulan berjalan. Biaya jabatan, iuran pensiun, dan zakat baru diperhitungkan pada masa pajak terakhir saat menghitung pajak setahun penuh. `pp-58-2023/2, pmk-168-2023/15, pmk-168-2023/10, pmk-168-2023/24, pp-58-2023/5, pmk-168-2023/25`

**Jawaban rujukan:** Pada Juli 2023, perkirakan penghasilan setahun, hitung pajaknya dengan tarif Pasal 17, lalu bagi 12. Pada Juli 2024, kalikan tarif efektif bulanan dengan penghasilan bruto bulan itu.

Judge: lulus. Jawaban aplikasi lulus karena sesuai rujukan bahwa Juli 2023 memakai perkiraan setahun dan Pasal 17 lalu dibagi 12, sedangkan Juli 2024 memakai tarif efektif bulanan atas penghasilan bruto, dan klaim tersebut didukung kutipan peraturan yang relevan.
