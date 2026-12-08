# Evaluasi: uji-context

2026-12-08

- arm: context
- retrieval: raw
- reps: 3
- berkas soal: holdout_questions.yaml (20 soal)
- filter masa pajak: aktif
- mode: jawaban lengkap
- Biaya mencakup token model. Biaya embedding tidak dihitung.
- Judge: qwen/qwen3.8-flash

| Ukuran | Hasil | Target |
|---|---|---|
| Semua pasal wajib ada di lima hasil pertama | tidak berlaku | — |
| Hitungan benar sampai rupiah | 0 dari 0 | 100% |
| Bertanya balik atau mengaku tidak tahu | 0 dari 0 | 100% |
| Jawaban benar dan didukung kutipan | 45 dari 60 lulus, 0 perlu dinilai | ≥ 90% |
| Biaya jawaban rata-rata per pertanyaan | $0.015587 | Dicatat |
| Latensi jawaban p95 | 15.0 detik | Dicatat |
| Biaya judge (47 penilaian) | $0.048442 total, $0.000807 per pertanyaan | Dicatat |

## uji-01 (ulangan 1)

**Pertanyaan:** Pada April 2022, perusahaan membayar gaji pokok dan tunjangan transport tunai dengan jumlah tetap setiap bulan. Apakah tunjangan itu termasuk penghasilan teratur pegawai yang dipotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2022-04: Ya. Tunjangan transport tunai yang jumlahnya tetap setiap bulan termasuk penghasilan pegawai tetap yang bersifat teratur, sehingga menjadi penghasilan yang dipotong PPh 21. Karena April 2022 bukan masa pajak terakhir, pemotongan untuk penghasilan teratur dilakukan untuk masa pajak ini dengan cara mengacu pada penghasilan teratur sebulan. `pmk-252-2008/1, pmk-252-2008/5, pmk-252-2008/6, pmk-252-2008/13, pmk-252-2008/21`

**Jawaban rujukan:** Ya. Tunjangan yang dibayar berkala sesuai ketentuan perusahaan termasuk penghasilan teratur pegawai tetap. Penghasilan teratur itu termasuk objek pemotongan PPh 21.

Judge: lulus. Jawaban benar sesuai rujukan dan klaimnya didukung oleh PMK 252/2008 Pasal 1 angka 15, Pasal 5 ayat (1) huruf a, Pasal 6, Pasal 13, dan Pasal 21.

## uji-01 (ulangan 2)

**Pertanyaan:** Pada April 2022, perusahaan membayar gaji pokok dan tunjangan transport tunai dengan jumlah tetap setiap bulan. Apakah tunjangan itu termasuk penghasilan teratur pegawai yang dipotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2022-04: Ya. Tunjangan transport tunai yang dibayar tetap setiap bulan termasuk penghasilan pegawai tetap yang bersifat teratur, dan penghasilan pegawai tetap yang bersifat teratur dipotong PPh 21. `pmk-252-2008/1, pmk-252-2008/5, pmk-252-2008/13`

**Jawaban rujukan:** Ya. Tunjangan yang dibayar berkala sesuai ketentuan perusahaan termasuk penghasilan teratur pegawai tetap. Penghasilan teratur itu termasuk objek pemotongan PPh 21.

Judge: lulus. Jawaban aplikasi benar, sejalan dengan rujukan, dan klaimnya didukung oleh definisi penghasilan teratur serta objek pemotongan dalam kutipan PMK-252/PMK.03/2008.

## uji-01 (ulangan 3)

**Pertanyaan:** Pada April 2022, perusahaan membayar gaji pokok dan tunjangan transport tunai dengan jumlah tetap setiap bulan. Apakah tunjangan itu termasuk penghasilan teratur pegawai yang dipotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2022-04: Ya. Tunjangan transport tunai yang dibayar tetap setiap bulan termasuk penghasilan pegawai tetap yang bersifat teratur, sehingga menjadi penghasilan yang dipotong PPh 21. `pmk-252-2008/1, pmk-252-2008/5, pmk-252-2008/6, pmk-252-2008/13`

**Jawaban rujukan:** Ya. Tunjangan yang dibayar berkala sesuai ketentuan perusahaan termasuk penghasilan teratur pegawai tetap. Penghasilan teratur itu termasuk objek pemotongan PPh 21.

Judge: lulus. Jawaban sesuai rujukan dan klaimnya didukung oleh Pasal 1 angka 15, Pasal 5 ayat (1) huruf a, Pasal 6 ayat (1), serta Pasal 13 PMK 252/PMK.03/2008 karena tunjangan tunai yang dibayar tetap setiap bulan merupakan penghasilan teratur pegawai tetap yang menjadi objek pemotongan PPh 21.

## uji-02 (ulangan 1)

**Pertanyaan:** Untuk gaji Juni 2022, apakah kantor cabang yang membayar sendiri gaji pegawai tetapnya termasuk pemberi kerja yang wajib memotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2022-06: Ya. Kantor cabang yang membayar sendiri gaji pegawai tetapnya termasuk pemberi kerja pemotong PPh 21. Untuk masa Juni 2022, pemotongan dilakukan setiap masa pajak atau setiap bulan kalender. `pmk-252-2008/2, pmk-252-2008/21, pmk-252-2008/22`

**Jawaban rujukan:** Ya. Kantor cabang yang membayar gaji sebagai imbalan atas pekerjaan pegawai termasuk pemberi kerja yang wajib memotong PPh 21.

Judge: lulus. Jawaban aplikasi benar sesuai rujukan bahwa kantor cabang yang membayar sendiri gaji pegawai tetap adalah pemberi kerja pemotong PPh 21, dan ketentuan pemotongan untuk masa Juni 2022 didukung oleh PMK-252/2008 Pasal 2, 21, dan 22 yang dikutip.

## uji-02 (ulangan 2)

**Pertanyaan:** Untuk gaji Juni 2022, apakah kantor cabang yang membayar sendiri gaji pegawai tetapnya termasuk pemberi kerja yang wajib memotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2022-06: Ya. Kantor cabang yang membayar sendiri gaji pegawai tetap termasuk pemberi kerja yang wajib memotong PPh 21. `pmk-252-2008/2, pmk-252-2008/22`

**Jawaban rujukan:** Ya. Kantor cabang yang membayar gaji sebagai imbalan atas pekerjaan pegawai termasuk pemberi kerja yang wajib memotong PPh 21.

Judge: lulus. Jawaban sesuai rujukan karena PMK-252/2008 Pasal 2 ayat (1) huruf a menegaskan kantor cabang yang membayar gaji sebagai imbalan pekerjaan pegawai adalah pemberi kerja wajib memotong PPh 21, dan tidak ada syarat penting yang hilang.

## uji-02 (ulangan 3)

**Pertanyaan:** Untuk gaji Juni 2022, apakah kantor cabang yang membayar sendiri gaji pegawai tetapnya termasuk pemberi kerja yang wajib memotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2022-06: Ya. Kantor cabang termasuk pemberi kerja yang wajib memotong PPh 21 jika membayar gaji pegawai tetapnya. `pmk-252-2008/2, pmk-252-2008/22`

**Jawaban rujukan:** Ya. Kantor cabang yang membayar gaji sebagai imbalan atas pekerjaan pegawai termasuk pemberi kerja yang wajib memotong PPh 21.

Judge: lulus. Jawaban benar sesuai rujukan karena PMK 252/PMK.03/2008 Pasal 2 memasukkan cabang pemberi kerja yang membayar gaji sebagai pemotong PPh 21, dan Pasal 22 mendukung kewajiban pemotongan tersebut tanpa ada syarat penting yang hilang.

## uji-03 (ulangan 1)

**Pertanyaan:** Pada Januari 2023, pegawai tetap menanggung sepenuhnya ayah mertua dan adik kandungnya sejak awal tahun. Siapa di antara keduanya yang memenuhi syarat tambahan PTKP keluarga?

**Jawaban aplikasi** (answered): 

- 2023-01: Yang memenuhi syarat tambahan PTKP keluarga hanya ayah mertua. Adik kandung tidak memenuhi syarat karena pasalnya hanya mencakup keluarga sedarah dan keluarga semenda dalam garis keturunan lurus yang menjadi tanggungan sepenuhnya. `pmk-101-2016/1, pmk-252-2008/10, pmk-252-2008/22`

**Jawaban rujukan:** Ayah mertua memenuhi syarat sebagai keluarga semenda dalam garis lurus yang ditanggung sepenuhnya. Adik kandung termasuk keluarga sedarah dalam garis ke samping sehingga tidak memenuhi syarat.

Judge: lulus. Jawaban aplikasi benar sesuai rujukan karena hanya ayah mertua yang termasuk keluarga semenda garis keturunan lurus yang ditanggung sepenuhnya, dan kesimpulan tersebut didukung oleh kutipan PMK-101/2016 yang membatasi tambahan PTKP pada keluarga sedarah/semenda garis keturunan lurus serta anak angkat, sedangkan adik kandung sebagai keluarga sedarah garis samping tidak memenuhi syarat.

## uji-03 (ulangan 2)

**Pertanyaan:** Pada Januari 2023, pegawai tetap menanggung sepenuhnya ayah mertua dan adik kandungnya sejak awal tahun. Siapa di antara keduanya yang memenuhi syarat tambahan PTKP keluarga?

**Jawaban aplikasi** (answered): 

- 2023-01: Yang memenuhi syarat tambahan PTKP keluarga hanya ayah mertua. Adik kandung tidak memenuhi syarat. `pmk-101-2016/1, pmk-252-2008/10, pmk-252-2008/22`

**Jawaban rujukan:** Ayah mertua memenuhi syarat sebagai keluarga semenda dalam garis lurus yang ditanggung sepenuhnya. Adik kandung termasuk keluarga sedarah dalam garis ke samping sehingga tidak memenuhi syarat.

Judge: lulus. Jawaban aplikasi benar dan didukung PMK-101/PMK.010/2016 Pasal 1 yang hanya memberi PTKP tambahan untuk keluarga sedarah/semenda dalam garis lurus, sehingga ayah mertua memenuhi syarat sementara adik kandung sebagai garis samping tidak memenuhi.

## uji-03 (ulangan 3)

**Pertanyaan:** Pada Januari 2023, pegawai tetap menanggung sepenuhnya ayah mertua dan adik kandungnya sejak awal tahun. Siapa di antara keduanya yang memenuhi syarat tambahan PTKP keluarga?

**Jawaban aplikasi** (answered): 

- 2023-01: Untuk Januari 2023, yang memenuhi syarat tambahan PTKP keluarga hanya ayah mertua. Adik kandung tidak memenuhi syarat. `pmk-101-2016/1, pmk-252-2008/10, pmk-252-2008/22`

**Jawaban rujukan:** Ayah mertua memenuhi syarat sebagai keluarga semenda dalam garis lurus yang ditanggung sepenuhnya. Adik kandung termasuk keluarga sedarah dalam garis ke samping sehingga tidak memenuhi syarat.

Judge: lulus. Jawaban sesuai rujukan karena hanya ayah mertua sebagai keluarga semenda garis lurus yang ditanggung sepenuhnya memenuhi PTKP, sedangkan adik kandung sedarah garis samping tidak, dan ketentuan tersebut didukung oleh PMK 101/2016 serta PMK 252/2008 yang dikutip.

## uji-04 (ulangan 1)

**Pertanyaan:** Saat menghitung gaji Januari 2022, pegawai tetap kami belum memiliki NPWP. Untuk potongan PPh 21 nonfinal, apakah kenaikan 20% berarti menambah 20 poin persentase ke tarif pajaknya?

**Jawaban aplikasi** (answered): 

- 2022-01: Tidak. Untuk PPh 21 yang bersifat tidak final, kenaikan 20% berarti jumlah PPh 21 yang dipotong menjadi 120% dari PPh 21 yang seharusnya dipotong jika pegawai itu punya NPWP. Itu bukan menambah 20 poin persentase tarif pajak. `pmk-252-2008/20`

**Jawaban rujukan:** Tidak. Untuk pemotongan nonfinal, jumlah yang dipotong adalah 120% dari PPh 21 yang seharusnya dipotong jika pegawai memiliki NPWP.

Judge: lulus. Jawaban aplikasi benar sesuai rujukan karena menyatakan bahwa bagi pegawai tanpa NPWP pada pemotongan PPh 21 tidak final, jumlah yang dipotong adalah 120% dari PPh 21 yang seharusnya dipotong jika punya NPWP, bukan menambah 20 poin persentase tarif, dan ketentuan ini didukung oleh Pasal 20 ayat (2) dan (3) PMK 252/PMK.03/2008.

## uji-04 (ulangan 2)

**Pertanyaan:** Saat menghitung gaji Januari 2022, pegawai tetap kami belum memiliki NPWP. Untuk potongan PPh 21 nonfinal, apakah kenaikan 20% berarti menambah 20 poin persentase ke tarif pajaknya?

**Jawaban aplikasi** (answered): 

- 2022-01: Tidak. Untuk 2022-01, jika pegawai tetap tidak punya NPWP, jumlah PPh 21 yang harus dipotong menjadi 120% dari jumlah PPh 21 yang seharusnya dipotong bila punya NPWP. Jadi bukan menambah 20 poin persentase ke tarif, melainkan menaikkan jumlah pajak yang dipotong menjadi 120%. `pmk-252-2008/13, pmk-252-2008/20`

**Jawaban rujukan:** Tidak. Untuk pemotongan nonfinal, jumlah yang dipotong adalah 120% dari PPh 21 yang seharusnya dipotong jika pegawai memiliki NPWP.

Judge: lulus. Jawaban aplikasi benar sesuai rujukan dan didukung oleh PMK-252/2008/20 karena menyatakan pemotongan PPh 21 nonfinal bagi pegawai tanpa NPWP adalah 120% dari jumlah pajak yang seharusnya dipotong, bukan menambah 20 poin persentase ke tarif.

## uji-04 (ulangan 3)

**Pertanyaan:** Saat menghitung gaji Januari 2022, pegawai tetap kami belum memiliki NPWP. Untuk potongan PPh 21 nonfinal, apakah kenaikan 20% berarti menambah 20 poin persentase ke tarif pajaknya?

**Jawaban aplikasi** (answered): 

- 2022-01: Tidak. Untuk pegawai tanpa NPWP, PPh 21 nonfinal dipotong 20% lebih tinggi dari pajak yang seharusnya dipotong jika punya NPWP. Cara yang dipakai adalah menghitung PPh 21 normal dulu, lalu jumlahnya menjadi 120% dari jumlah tersebut. Itu bukan menambah 20 poin persentase ke tarif pajak. `pmk-252-2008/20`

**Jawaban rujukan:** Tidak. Untuk pemotongan nonfinal, jumlah yang dipotong adalah 120% dari PPh 21 yang seharusnya dipotong jika pegawai memiliki NPWP.

Judge: lulus. Jawaban benar dan sesuai rujukan karena menyatakan PPh 21 nonfinal untuk pegawai tanpa NPWP dihitung 120% dari PPh 21 yang seharusnya dipotong jika memiliki NPWP, bukan menambah 20 poin persentase pada tarif, dan didukung kutipan Pasal 20 PMK 252/2008.

## uji-05 (ulangan 1)

**Pertanyaan:** Perusahaan memotong PPh 21 nonfinal dari gaji November 2022. Dokumen apa yang harus diberikan kepada pegawai, dan untuk tahun mana potongan itu menjadi kredit pajaknya?

**Jawaban aplikasi** (answered): 

- 2022-11: Perusahaan harus memberikan bukti pemotongan PPh Pasal 21 kepada pegawai. Karena potongannya nonfinal, potongan itu menjadi kredit pajak untuk Tahun Pajak 2022. `pmk-252-2008/22, pmk-252-2008/23`

**Jawaban rujukan:** Perusahaan wajib membuat dan memberikan bukti pemotongan kepada pegawai. Potongan nonfinal tersebut merupakan kredit pajak pegawai untuk tahun pajak 2022.

Judge: lulus. Jawaban benar dan didukung oleh kutipan Pasal 22 ayat (8) serta Pasal 23 ayat (1) PMK 252/2008.

## uji-05 (ulangan 2)

**Pertanyaan:** Perusahaan memotong PPh 21 nonfinal dari gaji November 2022. Dokumen apa yang harus diberikan kepada pegawai, dan untuk tahun mana potongan itu menjadi kredit pajaknya?

**Jawaban aplikasi** (answered): 

- 2022-11: Perusahaan harus memberikan bukti pemotongan PPh Pasal 21 kepada pegawai. Potongan itu menjadi kredit pajak untuk Tahun Pajak 2022. `pmk-252-2008/22, pmk-252-2008/23`

**Jawaban rujukan:** Perusahaan wajib membuat dan memberikan bukti pemotongan kepada pegawai. Potongan nonfinal tersebut merupakan kredit pajak pegawai untuk tahun pajak 2022.

Judge: lulus. Jawaban benar sesuai rujukan dan didukung oleh Pasal 22 ayat (8) tentang kewajiban memberikan bukti pemotongan serta Pasal 23 ayat (1) tentang PPh 21 nonfinal sebagai kredit pajak tahun pajak yang bersangkutan.

## uji-05 (ulangan 3)

**Pertanyaan:** Perusahaan memotong PPh 21 nonfinal dari gaji November 2022. Dokumen apa yang harus diberikan kepada pegawai, dan untuk tahun mana potongan itu menjadi kredit pajaknya?

**Jawaban aplikasi** (answered): 

- 2022-11: Perusahaan harus memberikan bukti pemotongan PPh Pasal 21 dan/atau PPh Pasal 26 kepada pegawai. Potongan itu menjadi kredit pajak untuk tahun pajak 2022. `pmk-252-2008/22, pmk-252-2008/23`

**Jawaban rujukan:** Perusahaan wajib membuat dan memberikan bukti pemotongan kepada pegawai. Potongan nonfinal tersebut merupakan kredit pajak pegawai untuk tahun pajak 2022.

Judge: lulus. Jawaban aplikasi benar karena menyatakan pemberian bukti pemotongan kepada pegawai dan mengaitkan potongan nonfinal November 2022 sebagai kredit pajak tahun pajak 2022, serta klaim tersebut didukung oleh kutipan PMK 252/PMK.03/2008 Pasal 22 ayat (8) dan Pasal 23 ayat (1).

## uji-06 (ulangan 1)

**Pertanyaan:** Untuk payroll Maret 2025, perusahaan membayar iuran jaminan kecelakaan kerja dan jaminan hari tua bagi pegawai tetap ke BPJS Ketenagakerjaan. Iuran mana yang masuk penghasilan pegawai untuk PPh 21?

**Jawaban aplikasi** (answered): 

- 2025-03: Untuk payroll Maret 2025, iuran jaminan kecelakaan kerja yang dibayar pemberi kerja masuk penghasilan pegawai. Iuran jaminan hari tua yang dibayar pemberi kerja tidak masuk penghasilan. `pmk-168-2023/5, pmk-168-2023/7`

**Jawaban rujukan:** Masukkan iuran jaminan kecelakaan kerja yang dibayar perusahaan. Iuran jaminan hari tua yang dibayar perusahaan kepada badan penyelenggara jaminan sosial tenaga kerja dikecualikan.

Judge: lulus. Jawaban aplikasi menyatakan iuran JKK masuk penghasilan dan iuran JHT dibayar pemberi kerja dikecualikan, sesuai rujukan serta didukung tepat oleh PMK 168/2023 Pasal 5 ayat (3) huruf d dan Pasal 7 huruf c tanpa kehilangan syarat yang memengaruhi pemotongan PPh 21.

## uji-06 (ulangan 2)

**Pertanyaan:** Untuk payroll Maret 2025, perusahaan membayar iuran jaminan kecelakaan kerja dan jaminan hari tua bagi pegawai tetap ke BPJS Ketenagakerjaan. Iuran mana yang masuk penghasilan pegawai untuk PPh 21?

**Jawaban aplikasi** (answered): 

- 2025-03: Untuk payroll Maret 2025, iuran jaminan kecelakaan kerja yang dibayar pemberi kerja masuk penghasilan pegawai untuk PPh 21. Iuran jaminan hari tua yang dibayar pemberi kerja ke BPJS Ketenagakerjaan tidak masuk penghasilan pegawai. `pmk-168-2023/5, pmk-168-2023/7`

**Jawaban rujukan:** Masukkan iuran jaminan kecelakaan kerja yang dibayar perusahaan. Iuran jaminan hari tua yang dibayar perusahaan kepada badan penyelenggara jaminan sosial tenaga kerja dikecualikan.

Judge: lulus. Jawaban sesuai rujukan karena iuran JKK yang dibayar pemberi kerja merupakan penghasilan berdasarkan PMK 168/2023 Pasal 5 ayat (3) huruf d, sedangkan iuran JHT yang dibayar pemberi kerja dikecualikan berdasarkan Pasal 7 huruf c.

## uji-06 (ulangan 3)

**Pertanyaan:** Untuk payroll Maret 2025, perusahaan membayar iuran jaminan kecelakaan kerja dan jaminan hari tua bagi pegawai tetap ke BPJS Ketenagakerjaan. Iuran mana yang masuk penghasilan pegawai untuk PPh 21?

**Jawaban aplikasi** (answered): 

- 2025-03: Untuk payroll Maret 2025, iuran jaminan kecelakaan kerja yang dibayar pemberi kerja masuk penghasilan pegawai untuk PPh 21. Iuran jaminan hari tua tidak masuk penghasilan pegawai karena dikecualikan. `pmk-168-2023/5, pmk-168-2023/7`

**Jawaban rujukan:** Masukkan iuran jaminan kecelakaan kerja yang dibayar perusahaan. Iuran jaminan hari tua yang dibayar perusahaan kepada badan penyelenggara jaminan sosial tenaga kerja dikecualikan.

Judge: lulus. Jawaban aplikasi benar karena memasukkan iuran JKK sebagai penghasilan pegawai sesuai Pasal 5 ayat (3) huruf d PMK 168/PMK.03/2023 dan mengecualikan iuran JHT sesuai Pasal 7 huruf c.

## uji-07 (ulangan 1)

**Pertanyaan:** Di slip Agustus 2024 ada premi asuransi kesehatan yang dibayar pemberi kerja. Pegawai juga menerima santunan kesehatan langsung dari perusahaan asuransi. Manakah yang masuk penghasilan untuk PPh 21?

**Jawaban aplikasi** (answered): 

- 2024-08: Premi asuransi kesehatan yang dibayar pemberi kerja masuk penghasilan untuk PPh 21. Santunan kesehatan yang diterima langsung dari perusahaan asuransi tidak masuk penghasilan untuk PPh 21. `pmk-168-2023/5, pmk-168-2023/6, pmk-168-2023/7, pmk-168-2023/15`

**Jawaban rujukan:** Premi yang dibayar pemberi kerja termasuk penghasilan pegawai tetap. Santunan kesehatan yang dibayar perusahaan asuransi kepada pegawai dikecualikan dari penghasilan yang dipotong.

Judge: lulus. Jawaban benar sesuai rujukan karena premi asuransi kesehatan yang dibayar pemberi kerja termasuk objek pemotongan PPh 21 berdasarkan Pasal 5 ayat (3) huruf f, sementara santunan dari perusahaan asuransi dikecualikan berdasarkan Pasal 7 huruf a.

## uji-07 (ulangan 2)

**Pertanyaan:** Di slip Agustus 2024 ada premi asuransi kesehatan yang dibayar pemberi kerja. Pegawai juga menerima santunan kesehatan langsung dari perusahaan asuransi. Manakah yang masuk penghasilan untuk PPh 21?

**Jawaban aplikasi** (answered): 

- 2024-08: Premi asuransi kesehatan yang dibayar pemberi kerja masuk penghasilan PPh 21. Santunan kesehatan yang diterima langsung dari perusahaan asuransi tidak masuk penghasilan PPh 21. `pmk-168-2023/5, pmk-168-2023/7`

**Jawaban rujukan:** Premi yang dibayar pemberi kerja termasuk penghasilan pegawai tetap. Santunan kesehatan yang dibayar perusahaan asuransi kepada pegawai dikecualikan dari penghasilan yang dipotong.

Judge: lulus. Jawaban aplikasi benar karena sesuai rujukan dan didukung Pasal 5 serta Pasal 7 PMK 168/2023, yang menyatakan premi asuransi kesehatan yang dibayar pemberi kerja termasuk penghasilan PPh 21, sedangkan santunan kesehatan dari perusahaan asuransi dikecualikan.

## uji-07 (ulangan 3)

**Pertanyaan:** Di slip Agustus 2024 ada premi asuransi kesehatan yang dibayar pemberi kerja. Pegawai juga menerima santunan kesehatan langsung dari perusahaan asuransi. Manakah yang masuk penghasilan untuk PPh 21?

**Jawaban aplikasi** (answered): 

- 2024-08: Premi asuransi kesehatan yang dibayar pemberi kerja masuk penghasilan untuk PPh 21. Santunan kesehatan yang dibayar langsung oleh perusahaan asuransi tidak masuk penghasilan untuk PPh 21. `pmk-168-2023/5, pmk-168-2023/7`

**Jawaban rujukan:** Premi yang dibayar pemberi kerja termasuk penghasilan pegawai tetap. Santunan kesehatan yang dibayar perusahaan asuransi kepada pegawai dikecualikan dari penghasilan yang dipotong.

Judge: lulus. Jawaban sudah benar karena premi asuransi kesehatan yang dibayar pemberi kerja termasuk objek PPh 21 berdasarkan PMK 168/2023 Pasal 5 ayat (3) huruf f, sedangkan santunan asuransi dari perusahaan asuransi dikecualikan berdasarkan Pasal 7 huruf a.

## uji-08 (ulangan 1)

**Pertanyaan:** Pegawai tetap kami mendapat imbalan dengan jumlah yang sama setiap bulan sebagai panitia lokakarya yang diadakan perusahaan kami sendiri. Pada Februari 2025, apakah imbalan itu masuk penghasilan pegawai tetap atau dipotong tersendiri sebagai imbalan peserta kegiatan?

**Jawaban aplikasi** (answered): 

- 2025-02: Pada 2025-02, imbalan itu masuk penghasilan Pegawai Tetap, bukan dipotong tersendiri sebagai imbalan Peserta Kegiatan. `pmk-168-2023/1, pmk-168-2023/3, pmk-168-2023/5, pmk-168-2023/8, pmk-168-2023/15`

**Jawaban rujukan:** Masukkan imbalan itu ke penghasilan pegawai tetap. Imbalan kegiatan yang diselenggarakan pemberi kerja termasuk penghasilan pegawainya. Definisi peserta kegiatan mengecualikan imbalan yang diterima pegawai tetap dari pemberi kerjanya sendiri.

Judge: lulus. Jawaban aplikasi benar karena memasukkan imbalan panitia lokakarya sebagai penghasilan pegawai tetap dan tidak memotongnya sebagai peserta kegiatan, sesuai definisi Peserta Kegiatan dalam PMK 168/2023 Pasal 1 angka 14 serta Pasal 5 ayat (3) huruf c.

## uji-08 (ulangan 2)

**Pertanyaan:** Pegawai tetap kami mendapat imbalan dengan jumlah yang sama setiap bulan sebagai panitia lokakarya yang diadakan perusahaan kami sendiri. Pada Februari 2025, apakah imbalan itu masuk penghasilan pegawai tetap atau dipotong tersendiri sebagai imbalan peserta kegiatan?

**Jawaban aplikasi** (answered): 

- 2025-02: Pada 2025-02, imbalan itu masuk penghasilan Pegawai Tetap, bukan dipotong tersendiri sebagai imbalan Peserta Kegiatan. Karena imbalan yang terkait dengan kegiatan yang diselenggarakan pemberi kerja termasuk penghasilan Pegawai Tetap, sedangkan Peserta Kegiatan dikecualikan dari imbalan yang diterima Pegawai Tetap dari pemberi kerja. Untuk Februari 2025 yang bukan Masa Pajak Terakhir, pemotongannya mengikuti tarif efektif bulanan atas penghasilan bruto masa pajak itu. `pmk-168-2023/3, pmk-168-2023/5, pmk-168-2023/6, pmk-168-2023/12, pmk-168-2023/15, pmk-168-2023/19`

**Jawaban rujukan:** Masukkan imbalan itu ke penghasilan pegawai tetap. Imbalan kegiatan yang diselenggarakan pemberi kerja termasuk penghasilan pegawainya. Definisi peserta kegiatan mengecualikan imbalan yang diterima pegawai tetap dari pemberi kerjanya sendiri.

Judge: lulus. Jawaban aplikasi lulus karena menyimpulkan dengan benar bahwa imbalan panitia lokakarya pegawai tetap dari pemberi kerja sendiri merupakan penghasilan pegawai tetap dan bukan imbalan peserta kegiatan, serta kesimpulan tersebut didukung Pasal 3 dan Pasal 5 PMK 168/2023 yang dikutip.

## uji-08 (ulangan 3)

**Pertanyaan:** Pegawai tetap kami mendapat imbalan dengan jumlah yang sama setiap bulan sebagai panitia lokakarya yang diadakan perusahaan kami sendiri. Pada Februari 2025, apakah imbalan itu masuk penghasilan pegawai tetap atau dipotong tersendiri sebagai imbalan peserta kegiatan?

**Jawaban aplikasi** (answered): 

- 2025-02: Masuk penghasilan pegawai tetap. Bukan dipotong tersendiri sebagai imbalan peserta kegiatan. Untuk Februari 2025, pemotongannya tetap mengikuti ketentuan pegawai tetap pada masa pajak selain masa pajak terakhir. `pmk-168-2023/1, pmk-168-2023/3, pmk-168-2023/5, pmk-168-2023/15, pmk-168-2023/19`

**Jawaban rujukan:** Masukkan imbalan itu ke penghasilan pegawai tetap. Imbalan kegiatan yang diselenggarakan pemberi kerja termasuk penghasilan pegawainya. Definisi peserta kegiatan mengecualikan imbalan yang diterima pegawai tetap dari pemberi kerjanya sendiri.

Judge: lulus. Jawaban aplikasi benar bahwa imbalan panitia lokakarya yang diterima pegawai tetap dari pemberi kerja sendiri digabungkan ke penghasilan pegawai tetap pada Februari 2025 dan dipotong sesuai ketentuan masa pajak selain masa pajak terakhir, serta didukung oleh definisi Peserta Kegiatan dan ketentuan Pasal 5, 15, serta 19 PMK 168/2023.

## uji-09 (ulangan 1)

**Pertanyaan:** Pada Juli 2024 pemilik sebuah toko mempekerjakan dua pegawai tetap. Satu mengelola kas toko dan satu hanya mengurus rumah pribadi pemilik. Atas gaji siapa pemilik toko wajib memotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2024-07: Pemilik toko wajib memotong PPh 21 atas gaji pegawai yang mengelola kas toko. Atas gaji pegawai yang hanya mengurus rumah pribadi pemilik, tidak wajib dipotong PPh 21. `pmk-168-2023/2, pmk-168-2023/3, pmk-168-2023/5, pmk-168-2023/6, pmk-168-2023/15, pmk-168-2023/19`

**Jawaban rujukan:** Pemilik wajib memotong atas gaji pegawai yang mengelola kas tokonya. Untuk pegawai yang semata-mata melakukan pekerjaan rumah tangga, pemilik orang pribadi dikecualikan dari kewajiban memotong.

Judge: lulus. Jawaban benar dan didukung Pasal 2 ayat (2) huruf a serta ayat (3) huruf c PMK 168/2023 karena pemilik toko wajib memotong PPh 21 atas gaji pegawai kas toko dan dikecualikan atas gaji pegawai rumah tangga.

## uji-09 (ulangan 2)

**Pertanyaan:** Pada Juli 2024 pemilik sebuah toko mempekerjakan dua pegawai tetap. Satu mengelola kas toko dan satu hanya mengurus rumah pribadi pemilik. Atas gaji siapa pemilik toko wajib memotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2024-07: Ya. Pemilik toko wajib memotong PPh 21 atas gaji pegawai yang mengelola kas toko. Pemilik toko tidak wajib memotong atas gaji pegawai yang hanya mengurus rumah pribadi pemilik. `pmk-168-2023/2, pmk-168-2023/3, pmk-168-2023/6, pmk-168-2023/20`

**Jawaban rujukan:** Pemilik wajib memotong atas gaji pegawai yang mengelola kas tokonya. Untuk pegawai yang semata-mata melakukan pekerjaan rumah tangga, pemilik orang pribadi dikecualikan dari kewajiban memotong.

Judge: lulus. Jawaban aplikasi sesuai rujukan karena pemotongan wajib atas pegawai kas toko didukung Pasal 2 ayat (1) dan (2) huruf a, Pasal 3 ayat (1) huruf a, Pasal 6, dan Pasal 20 PMK 168/PMK.03/2023, sedangkan pengecualian atas pegawai rumah tangga pribadi didukung Pasal 2 ayat (3) huruf c angka 2 huruf a untuk pemberi kerja orang pribadi yang menjalankan usaha.

## uji-09 (ulangan 3)

**Pertanyaan:** Pada Juli 2024 pemilik sebuah toko mempekerjakan dua pegawai tetap. Satu mengelola kas toko dan satu hanya mengurus rumah pribadi pemilik. Atas gaji siapa pemilik toko wajib memotong PPh 21?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan dan tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Pemilik wajib memotong atas gaji pegawai yang mengelola kas tokonya. Untuk pegawai yang semata-mata melakukan pekerjaan rumah tangga, pemilik orang pribadi dikecualikan dari kewajiban memotong.

Otomatis: **gagal**

## uji-10 (ulangan 1)

**Pertanyaan:** Untuk gaji Oktober 2025, perusahaan membayar pegawai tetap seperti biasa tetapi hasil hitung PPh 21 nihil. Apakah bagian payroll tetap perlu membuat dan menyimpan kertas kerja untuk tiap pegawai?

**Jawaban aplikasi** (answered): 

- 2025-10: Ya. Untuk Oktober 2025, payroll tetap perlu membuat dan menyimpan kertas kerja penghitungan untuk tiap pegawai, meskipun PPh 21 yang dipotong nihil. Kewajiban ini tetap berlaku selama ada pemberian penghasilan pada bulan itu. `pmk-168-2023/20, pmk-168-2023/15, pmk-168-2023/19`

**Jawaban rujukan:** Ya. Karena perusahaan memberikan penghasilan bulan itu, kewajiban membuat dan menyimpan catatan atau kertas kerja penghitungan untuk masing-masing penerima tetap berlaku walaupun potongannya nihil.

Judge: lulus. Jawaban tepat dan sesuai rujukan karena kewajiban membuat serta menyimpan kertas kerja PPh 21 untuk tiap penerima penghasilan tetap berlaku meskipun pajak terutang nihil, sebagaimana didukung oleh Pasal 20 ayat (1) huruf c dan d serta ayat (3) PMK-168/2023.

## uji-10 (ulangan 2)

**Pertanyaan:** Untuk gaji Oktober 2025, perusahaan membayar pegawai tetap seperti biasa tetapi hasil hitung PPh 21 nihil. Apakah bagian payroll tetap perlu membuat dan menyimpan kertas kerja untuk tiap pegawai?

**Jawaban aplikasi** (answered): 

- 2025-10: Ya. Untuk Oktober 2025, payroll tetap perlu membuat dan menyimpan catatan atau kertas kerja penghitungan untuk tiap pegawai, meskipun PPh 21 yang dipotong nihil, selama pada bulan itu ada pemberian penghasilan. `pmk-168-2023/19, pmk-168-2023/20`

**Jawaban rujukan:** Ya. Karena perusahaan memberikan penghasilan bulan itu, kewajiban membuat dan menyimpan catatan atau kertas kerja penghitungan untuk masing-masing penerima tetap berlaku walaupun potongannya nihil.

Judge: lulus. Jawaban aplikasi sesuai rujukan karena menyatakan payroll tetap wajib membuat dan menyimpan catatan/kertas kerja penghitungan untuk tiap pegawai meskipun PPh 21 nihil, dan dukungan aturan dari Pasal 20 PMK 168/2023 tepat karena mengatur kewajiban tetap berlaku selama ada penghasilan yang diberikan, termasuk saat potongannya nihil.

## uji-10 (ulangan 3)

**Pertanyaan:** Untuk gaji Oktober 2025, perusahaan membayar pegawai tetap seperti biasa tetapi hasil hitung PPh 21 nihil. Apakah bagian payroll tetap perlu membuat dan menyimpan kertas kerja untuk tiap pegawai?

**Jawaban aplikasi** (answered): 

- 2025-10: Ya. Untuk Oktober 2025, payroll tetap harus membuat dan menyimpan catatan atau kertas kerja penghitungan untuk masing-masing pegawai, meskipun PPh 21 yang dipotong nihil. Kewajiban ini tetap berlaku selama ada penghasilan yang diberikan pada bulan tersebut. `pmk-168-2023/20`

**Jawaban rujukan:** Ya. Karena perusahaan memberikan penghasilan bulan itu, kewajiban membuat dan menyimpan catatan atau kertas kerja penghitungan untuk masing-masing penerima tetap berlaku walaupun potongannya nihil.

Judge: lulus. Jawaban aplikasi sesuai rujukan dan didukung PMK-168/2023 Pasal 20 ayat (1) huruf c, (2), serta (3) yang tetap mewajibkan membuat dan menyimpan kertas kerja PPh 21 untuk tiap penerima penghasilan meskipun pajak terutang nihil.

## uji-11 (ulangan 1)

**Pertanyaan:** Pegawai tetap menerima fasilitas kena pajak dari perusahaan setiap bulan. Hak memakai fasilitas untuk April 2024 diserahkan pada 2 April, tetapi ia baru memakainya pada bulan Mei. Kapan PPh 21 atas kenikmatan itu terutang?

**Jawaban aplikasi** (answered): 

- 2024-04: PPh 21 atas kenikmatan itu terutang pada 2 April 2024, saat hak memakai fasilitas diserahkan. Bukan saat fasilitas itu baru dipakai pada Mei. `pmk-168-2023/19`

**Jawaban rujukan:** PPh 21 terutang pada 2 April 2024 saat hak memakai fasilitas diserahkan kepada pegawai. Tanggal ia pertama kali memakai fasilitas tersebut tidak menentukan saat terutang.

Judge: lulus. Jawaban menyatakan PPh 21 terutang pada 2 April 2024 saat hak memakai fasilitas diserahkan, sesuai rujukan dan didukung PMK 168/2023 Pasal 19 ayat (1) huruf c.

## uji-11 (ulangan 2)

**Pertanyaan:** Pegawai tetap menerima fasilitas kena pajak dari perusahaan setiap bulan. Hak memakai fasilitas untuk April 2024 diserahkan pada 2 April, tetapi ia baru memakainya pada bulan Mei. Kapan PPh 21 atas kenikmatan itu terutang?

**Jawaban aplikasi** (answered): 

- 2024-04: PPh 21 atas kenikmatan itu terutang pada saat hak memakai fasilitas untuk April 2024 diserahkan, यानी 2 April 2024, bukan saat fasilitas itu baru dipakai pada Mei. `pmk-168-2023/19`

**Jawaban rujukan:** PPh 21 terutang pada 2 April 2024 saat hak memakai fasilitas diserahkan kepada pegawai. Tanggal ia pertama kali memakai fasilitas tersebut tidak menentukan saat terutang.

Judge: lulus. Jawaban aplikasi sesuai rujukan dan pasal PMK-168/2023/19 karena PPh 21 atas kenikmatan terutang pada saat penyerahan hak memakai fasilitas, yaitu 2 April 2024, bukan saat fasilitas baru dipakai pada Mei.

## uji-11 (ulangan 3)

**Pertanyaan:** Pegawai tetap menerima fasilitas kena pajak dari perusahaan setiap bulan. Hak memakai fasilitas untuk April 2024 diserahkan pada 2 April, tetapi ia baru memakainya pada bulan Mei. Kapan PPh 21 atas kenikmatan itu terutang?

**Jawaban aplikasi** (answered): 

- 2024-04: PPh 21 atas kenikmatan itu terutang saat hak memakai fasilitas diserahkan, yaitu 2 April 2024. Bukan saat fasilitas itu baru dipakai pada bulan Mei. `pmk-168-2023/19`

**Jawaban rujukan:** PPh 21 terutang pada 2 April 2024 saat hak memakai fasilitas diserahkan kepada pegawai. Tanggal ia pertama kali memakai fasilitas tersebut tidak menentukan saat terutang.

Judge: lulus. Jawaban aplikasi sesuai rujukan karena PPh 21 atas kenikmatan terutang pada April 2024 saat hak memakai fasilitas diserahkan, dan klaim tersebut didukung oleh Pasal 19 ayat (1) huruf c PMK 168/2023.

## uji-12 (ulangan 1)

**Pertanyaan:** Pada Januari 2024, pedoman payroll kami masih menyebut PMK 250/2008 dan PMK 252/2008 untuk gaji pegawai tetap. Peraturan mana yang mencabut keduanya, dan sejak tanggal berapa?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan dan tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Pasal 24 PMK 168/2023 mencabut PMK 250/2008 dan PMK 252/2008. Menurut Pasal 25, pencabutan berlaku saat PMK 168/2023 mulai berlaku, yaitu 1 Januari 2024.

Otomatis: **gagal**

## uji-12 (ulangan 2)

**Pertanyaan:** Pada Januari 2024, pedoman payroll kami masih menyebut PMK 250/2008 dan PMK 252/2008 untuk gaji pegawai tetap. Peraturan mana yang mencabut keduanya, dan sejak tanggal berapa?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan dan tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Pasal 24 PMK 168/2023 mencabut PMK 250/2008 dan PMK 252/2008. Menurut Pasal 25, pencabutan berlaku saat PMK 168/2023 mulai berlaku, yaitu 1 Januari 2024.

Otomatis: **gagal**

## uji-12 (ulangan 3)

**Pertanyaan:** Pada Januari 2024, pedoman payroll kami masih menyebut PMK 250/2008 dan PMK 252/2008 untuk gaji pegawai tetap. Peraturan mana yang mencabut keduanya, dan sejak tanggal berapa?

**Jawaban aplikasi** (clarify): Mohon lengkapi bulan, tahun untuk masa pajak yang ditanyakan.


**Jawaban rujukan:** Pasal 24 PMK 168/2023 mencabut PMK 250/2008 dan PMK 252/2008. Menurut Pasal 25, pencabutan berlaku saat PMK 168/2023 mulai berlaku, yaitu 1 Januari 2024.

Otomatis: **gagal**

## uji-13 (ulangan 1)

**Pertanyaan:** Untuk gaji Mei 2023 seorang pegawai WNA yang berstatus subjek pajak dalam negeri, apakah kewarganegaraan asing saja membuat perusahaan memotong PPh 26 atas gajinya?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Tidak. Atas gaji pegawai yang merupakan subjek pajak dalam negeri berlaku pemotongan PPh 21. Pembedanya adalah status subjek pajak dalam negeri atau luar negeri.

Otomatis: **gagal**

## uji-13 (ulangan 2)

**Pertanyaan:** Untuk gaji Mei 2023 seorang pegawai WNA yang berstatus subjek pajak dalam negeri, apakah kewarganegaraan asing saja membuat perusahaan memotong PPh 26 atas gajinya?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Tidak. Atas gaji pegawai yang merupakan subjek pajak dalam negeri berlaku pemotongan PPh 21. Pembedanya adalah status subjek pajak dalam negeri atau luar negeri.

Otomatis: **gagal**

## uji-13 (ulangan 3)

**Pertanyaan:** Untuk gaji Mei 2023 seorang pegawai WNA yang berstatus subjek pajak dalam negeri, apakah kewarganegaraan asing saja membuat perusahaan memotong PPh 26 atas gajinya?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Tidak. Atas gaji pegawai yang merupakan subjek pajak dalam negeri berlaku pemotongan PPh 21. Pembedanya adalah status subjek pajak dalam negeri atau luar negeri.

Otomatis: **gagal**

## uji-14 (ulangan 1)

**Pertanyaan:** Sejak awal 2024 pegawai pria kami berstatus kawin dan menanggung penuh empat anak angkat. Untuk slip September 2024, berapa tanggungan yang boleh dipakai dan apa kategori tarif efektif bulanannya?

**Jawaban aplikasi** (not_found): Status PTKP tidak dikenal: 'K/4'


**Jawaban rujukan:** Anak angkat yang ditanggung sepenuhnya memenuhi syarat, dengan batas tiga tanggungan untuk setiap keluarga. Gunakan status K/3 dan kategori C.

Otomatis: **gagal**

## uji-14 (ulangan 2)

**Pertanyaan:** Sejak awal 2024 pegawai pria kami berstatus kawin dan menanggung penuh empat anak angkat. Untuk slip September 2024, berapa tanggungan yang boleh dipakai dan apa kategori tarif efektif bulanannya?

**Jawaban aplikasi** (not_found): Status PTKP tidak dikenal: 'K/4'


**Jawaban rujukan:** Anak angkat yang ditanggung sepenuhnya memenuhi syarat, dengan batas tiga tanggungan untuk setiap keluarga. Gunakan status K/3 dan kategori C.

Otomatis: **gagal**

## uji-14 (ulangan 3)

**Pertanyaan:** Sejak awal 2024 pegawai pria kami berstatus kawin dan menanggung penuh empat anak angkat. Untuk slip September 2024, berapa tanggungan yang boleh dipakai dan apa kategori tarif efektif bulanannya?

**Jawaban aplikasi** (not_found): Status PTKP tidak dikenal: 'K/4'


**Jawaban rujukan:** Anak angkat yang ditanggung sepenuhnya memenuhi syarat, dengan batas tiga tanggungan untuk setiap keluarga. Gunakan status K/3 dan kategori C.

Otomatis: **gagal**

## uji-15 (ulangan 1)

**Pertanyaan:** Perusahaan membayar gaji tetap dua kali sebulan, separuh pada tanggal 10 dan sisanya tanggal 25. Untuk Mei 2025, apakah rentang penghasilan di tabel tarif bulanan ditentukan dari tiap transfer atau dari jumlah gaji bruto selama Mei?

**Jawaban aplikasi** (answered): 

- 2025-05: Dari jumlah gaji bruto selama Mei, bukan dari tiap transfer. Untuk Masa Pajak Mei 2025 yang bukan Masa Pajak Terakhir, tarif efektif bulanan diterapkan atas penghasilan bruto bulanan yang diterima atau diperoleh dalam satu Masa Pajak. `pp-58-2023/2, pmk-168-2023/15, pmk-168-2023/19`

**Jawaban rujukan:** Jumlahkan gaji bruto dari kedua pembayaran selama Mei, lalu gunakan jumlah itu untuk memilih rentang pada tabel kategori pegawai. Dasar tarif efektif bulanan mencakup penghasilan yang diterima dalam satu masa pajak meskipun perusahaan membayarnya dalam dua transfer.

Judge: lulus. Jawaban tepat karena menyimpulkan bahwa tarif efektif bulanan untuk Mei 2025 dihitung dari jumlah gaji bruto kedua transfer dalam satu Masa Pajak, dan kesimpulan itu didukung PP 58/2023 Pasal 2 serta PMK 168/2023 Pasal 15 dan 19.

## uji-15 (ulangan 2)

**Pertanyaan:** Perusahaan membayar gaji tetap dua kali sebulan, separuh pada tanggal 10 dan sisanya tanggal 25. Untuk Mei 2025, apakah rentang penghasilan di tabel tarif bulanan ditentukan dari tiap transfer atau dari jumlah gaji bruto selama Mei?

**Jawaban aplikasi** (answered): 

- 2025-05: Ditentukan dari jumlah gaji bruto selama Mei, bukan dari tiap transfer. Karena Mei 2025 bukan masa pajak terakhir, pemotongan memakai tarif efektif bulanan dikalikan dasar pengenaan berupa penghasilan bruto dalam 1 masa pajak. Penghasilan bruto bulanan adalah penghasilan yang diterima dalam satu masa pajak. `pmk-168-2023/15, pmk-168-2023/8, pp-58-2023/2, pp-58-2023/2`

**Jawaban rujukan:** Jumlahkan gaji bruto dari kedua pembayaran selama Mei, lalu gunakan jumlah itu untuk memilih rentang pada tabel kategori pegawai. Dasar tarif efektif bulanan mencakup penghasilan yang diterima dalam satu masa pajak meskipun perusahaan membayarnya dalam dua transfer.

Judge: lulus. Jawaban benar menyatakan rentang tarif ditentukan dari jumlah gaji bruto Mei karena dasar tarif efektif bulanan adalah penghasilan bruto dalam satu masa pajak sesuai PMK-168/2023 Pasal 8 dan 15 serta PP-58/2023 Pasal 2, sehingga langkah yang diperlukan sudah terpenuhi.

## uji-15 (ulangan 3)

**Pertanyaan:** Perusahaan membayar gaji tetap dua kali sebulan, separuh pada tanggal 10 dan sisanya tanggal 25. Untuk Mei 2025, apakah rentang penghasilan di tabel tarif bulanan ditentukan dari tiap transfer atau dari jumlah gaji bruto selama Mei?

**Jawaban aplikasi** (answered): 

- 2025-05: Dari jumlah gaji bruto selama Mei, bukan dari tiap transfer. Untuk masa pajak selain masa terakhir, pemotongan memakai tarif efektif bulanan dikalikan dasar pengenaan berupa penghasilan bruto dalam 1 Masa Pajak. `pmk-168-2023/15, pmk-168-2023/8, pp-58-2023/2, pmk-168-2023/19`

**Jawaban rujukan:** Jumlahkan gaji bruto dari kedua pembayaran selama Mei, lalu gunakan jumlah itu untuk memilih rentang pada tabel kategori pegawai. Dasar tarif efektif bulanan mencakup penghasilan yang diterima dalam satu masa pajak meskipun perusahaan membayarnya dalam dua transfer.

Judge: lulus. Jawaban sesuai rujukan karena menetapkan tarif efektif bulanan ditentukan dari gaji bruto dalam satu Masa Pajak, dan hal itu didukung oleh PMK-168/2023 Pasal 15 jo. Pasal 8 serta PP-58/2023 Pasal 2 yang mengatur penghasilan bruto bulanan dalam satu masa pajak sebagai dasar rentang tarif.

## uji-16 (ulangan 1)

**Pertanyaan:** Gaji tetap dibayar dalam dolar AS. Untuk payroll Maret 2023 dan Maret 2025, kurs siapa yang dipakai dan peristiwa apa yang menentukan kursnya menurut aturan masing-masing masa?

**Jawaban aplikasi** (answered): 

- 2023-03: Untuk Maret 2023, pakai kurs yang ditetapkan Menteri Keuangan. Kursnya ditentukan pada saat pembayaran penghasilan atau pada saat dibebankan sebagai biaya, mana yang terjadi lebih dulu. `pmk-252-2008/7`
- 2025-03: Untuk Maret 2025, pakai kurs yang ditetapkan Menteri. Kursnya ditentukan pada saat pembayaran penghasilan atau pada saat terutangnya penghasilan, sesuai peristiwa yang terjadi lebih dahulu. `pmk-168-2023/5`

**Jawaban rujukan:** Kedua masa menggunakan kurs yang ditetapkan Menteri Keuangan. Ketentuan Maret 2023 menyebut kurs pada saat penghasilan dibayar atau dibebankan sebagai biaya. Untuk Maret 2025 gunakan kurs pada saat penghasilan dibayar atau terutang, menurut peristiwa yang terjadi lebih dahulu.

Judge: **gagal**. Gagal karena untuk Maret 2023 aplikasi menambahkan syarat “mana yang terjadi lebih dulu” yang tidak terdapat dalam rujukan maupun kutipan PMK 252/2008/7, serta untuk Maret 2025 menyebut “Menteri” tanpa menegaskan “Menteri Keuangan” sesuai rujukan.

## uji-16 (ulangan 2)

**Pertanyaan:** Gaji tetap dibayar dalam dolar AS. Untuk payroll Maret 2023 dan Maret 2025, kurs siapa yang dipakai dan peristiwa apa yang menentukan kursnya menurut aturan masing-masing masa?

**Jawaban aplikasi** (answered): 

- 2023-03: Untuk Maret 2023, pakai kurs yang ditetapkan Menteri Keuangan. Kursnya ditentukan pada saat pembayaran penghasilan atau pada saat dibebankan sebagai biaya. `pmk-252-2008/7`
- 2025-03: Untuk Maret 2025, pakai kurs yang ditetapkan Menteri. Kursnya ditentukan pada saat pembayaran penghasilan atau pada saat terutangnya penghasilan, sesuai peristiwa yang terjadi lebih dahulu. `pmk-168-2023/1, pmk-168-2023/5`

**Jawaban rujukan:** Kedua masa menggunakan kurs yang ditetapkan Menteri Keuangan. Ketentuan Maret 2023 menyebut kurs pada saat penghasilan dibayar atau dibebankan sebagai biaya. Untuk Maret 2025 gunakan kurs pada saat penghasilan dibayar atau terutang, menurut peristiwa yang terjadi lebih dahulu.

Judge: lulus. Jawaban lulus karena menguraikan dengan benar bahwa Maret 2023 memakai kurs Menteri Keuangan pada saat pembayaran atau pembebanan sebagai biaya, sedangkan Maret 2025 memakai kurs Menteri Keuangan pada saat pembayaran atau terutang sesuai peristiwa yang terjadi lebih dahulu, serta klaim itu didukung oleh kutipan PMK-252/PMK.011/2008 Pasal 7 dan PMK-168/PMK.03/2023 Pasal 1 serta Pasal 5.

## uji-16 (ulangan 3)

**Pertanyaan:** Gaji tetap dibayar dalam dolar AS. Untuk payroll Maret 2023 dan Maret 2025, kurs siapa yang dipakai dan peristiwa apa yang menentukan kursnya menurut aturan masing-masing masa?

**Jawaban aplikasi** (answered): 

- 2023-03: Pakai kurs yang ditetapkan Menteri Keuangan. Kurs itu mengikuti peristiwa yang lebih dulu terjadi: saat pembayaran penghasilan atau saat penghasilan dibebankan sebagai biaya. `pmk-252-2008/7`
- 2025-03: Pakai kurs yang ditetapkan Menteri. Kurs itu mengikuti peristiwa yang lebih dulu terjadi: saat pembayaran penghasilan atau saat terutangnya penghasilan. `pmk-168-2023/5`

**Jawaban rujukan:** Kedua masa menggunakan kurs yang ditetapkan Menteri Keuangan. Ketentuan Maret 2023 menyebut kurs pada saat penghasilan dibayar atau dibebankan sebagai biaya. Untuk Maret 2025 gunakan kurs pada saat penghasilan dibayar atau terutang, menurut peristiwa yang terjadi lebih dahulu.

Judge: **gagal**. Gagal karena jawaban menambahkan ketentuan 'peristiwa yang lebih dulu terjadi' untuk Maret 2023 yang tidak dinyatakan dalam rujukan maupun kutipan PMK-252/2008/7, sehingga klaim aturan itu tidak cukup didukung pasal yang dikutip.

## uji-17 (ulangan 1)

**Pertanyaan:** Karyawan kami bekerja penuh waktu sepanjang tahun berdasarkan kontrak dua tahun dengan gaji tetap. Apakah pada Februari 2023 dan Februari 2024 ia termasuk pegawai tetap untuk PPh 21 walaupun kontraknya punya tanggal akhir?

**Jawaban aplikasi** (answered): 

- 2023-02: Ya. Untuk Februari 2023, karyawan yang bekerja penuh waktu berdasarkan kontrak untuk jangka waktu tertentu termasuk pegawai tetap. Tanggal akhir kontrak tidak mengubah status itu selama ia bekerja penuh dalam pekerjaan tersebut. `pmk-252-2008/1`
- 2024-02: Ya. Untuk Februari 2024, karyawan yang bekerja penuh waktu berdasarkan kontrak untuk jangka waktu tertentu juga termasuk pegawai tetap. Tanggal akhir kontrak tidak mengubah status itu selama ia bekerja penuh dalam pekerjaan tersebut. `pmk-168-2023/1`

**Jawaban rujukan:** Ya, pada kedua masa. Definisi pegawai tetap mencakup pekerja dengan kontrak untuk jangka waktu tertentu sepanjang ia bekerja penuh dalam pekerjaan itu.

Judge: lulus. Jawaban aplikasi lulus karena menyatakan Ya untuk Februari 2023 dan Februari 2024 sesuai rujukan, serta klaimnya didukung oleh definisi pegawai tetap dalam PMK 252/2008 dan PMK 168/2023 yang memasukkan pegawai kontrak sepanjang bekerja penuh.

## uji-17 (ulangan 2)

**Pertanyaan:** Karyawan kami bekerja penuh waktu sepanjang tahun berdasarkan kontrak dua tahun dengan gaji tetap. Apakah pada Februari 2023 dan Februari 2024 ia termasuk pegawai tetap untuk PPh 21 walaupun kontraknya punya tanggal akhir?

**Jawaban aplikasi** (answered): 

- 2023-02: Ya. Pada Februari 2023, ia termasuk pegawai tetap untuk PPh 21 karena pegawai yang bekerja berdasarkan kontrak untuk suatu jangka waktu tertentu tetap termasuk pegawai tetap sepanjang bekerja penuh (full time). Tanggal akhir kontrak tidak meniadakan status itu. `pmk-252-2008/1`
- 2024-02: Ya. Pada Februari 2024, ia termasuk pegawai tetap untuk PPh 21 karena pegawai yang bekerja berdasarkan kontrak untuk suatu jangka waktu tertentu tetap termasuk pegawai tetap sepanjang bekerja penuh (full time). Tanggal akhir kontrak tidak meniadakan status itu. `pmk-168-2023/1`

**Jawaban rujukan:** Ya, pada kedua masa. Definisi pegawai tetap mencakup pekerja dengan kontrak untuk jangka waktu tertentu sepanjang ia bekerja penuh dalam pekerjaan itu.

Judge: lulus. Jawaban benar menyatakan pegawai kontrak dua tahun dengan gaji tetap termasuk pegawai tetap pada Februari 2023 dan 2024 selama bekerja penuh, dan klaim itu didukung definisi dalam PMK 252/2008 serta PMK 168/2023 yang dikutip.

## uji-17 (ulangan 3)

**Pertanyaan:** Karyawan kami bekerja penuh waktu sepanjang tahun berdasarkan kontrak dua tahun dengan gaji tetap. Apakah pada Februari 2023 dan Februari 2024 ia termasuk pegawai tetap untuk PPh 21 walaupun kontraknya punya tanggal akhir?

**Jawaban aplikasi** (answered): 

- 2023-02: Ya. Pada Februari 2023, karyawan yang bekerja penuh waktu berdasarkan kontrak untuk jangka waktu tertentu tetap termasuk pegawai tetap. Tanggal akhir kontrak tidak mengubah status itu. `pmk-252-2008/1`
- 2024-02: Ya. Pada Februari 2024, karyawan yang bekerja penuh waktu berdasarkan kontrak untuk jangka waktu tertentu tetap termasuk pegawai tetap. Tanggal akhir kontrak tidak mengubah status itu. `pmk-168-2023/1`

**Jawaban rujukan:** Ya, pada kedua masa. Definisi pegawai tetap mencakup pekerja dengan kontrak untuk jangka waktu tertentu sepanjang ia bekerja penuh dalam pekerjaan itu.

Judge: lulus. Jawaban sesuai rujukan dan status pegawai tetap pada kedua masa didukung definisi Pasal 1 PMK yang dikutip karena kontrak jangka waktu tertentu tidak menghilangkan status pegawai tetap selama pekerjaan dilakukan penuh waktu.

## uji-18 (ulangan 1)

**Pertanyaan:** Pada Mei 2022 dan Mei 2025, perusahaan kami membayar gaji tetap kepada penerima beasiswa. Dana beasiswanya memenuhi persyaratan Pasal 4 ayat (3) huruf l UU PPh. Apakah beasiswa itu sendiri ikut dipotong PPh 21?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Tidak pada kedua masa. Beasiswa yang memenuhi persyaratan Pasal 4 ayat (3) huruf l UU PPh dikecualikan dari penghasilan yang dipotong PPh 21.

Otomatis: **gagal**

## uji-18 (ulangan 2)

**Pertanyaan:** Pada Mei 2022 dan Mei 2025, perusahaan kami membayar gaji tetap kepada penerima beasiswa. Dana beasiswanya memenuhi persyaratan Pasal 4 ayat (3) huruf l UU PPh. Apakah beasiswa itu sendiri ikut dipotong PPh 21?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Tidak pada kedua masa. Beasiswa yang memenuhi persyaratan Pasal 4 ayat (3) huruf l UU PPh dikecualikan dari penghasilan yang dipotong PPh 21.

Otomatis: **gagal**

## uji-18 (ulangan 3)

**Pertanyaan:** Pada Mei 2022 dan Mei 2025, perusahaan kami membayar gaji tetap kepada penerima beasiswa. Dana beasiswanya memenuhi persyaratan Pasal 4 ayat (3) huruf l UU PPh. Apakah beasiswa itu sendiri ikut dipotong PPh 21?

**Jawaban aplikasi** (not_found): Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.


**Jawaban rujukan:** Tidak pada kedua masa. Beasiswa yang memenuhi persyaratan Pasal 4 ayat (3) huruf l UU PPh dikecualikan dari penghasilan yang dipotong PPh 21.

Otomatis: **gagal**

## uji-19 (ulangan 1)

**Pertanyaan:** Untuk payroll Juni 2025, kantor perwakilan negara asing membayar gaji tetap staf administrasi lokal yang warga Indonesia. Apakah kantor itu sendiri berkewajiban memotong PPh 21 sebagai pemberi kerja?

**Jawaban aplikasi** (answered): 

- 2025-06: Tidak. Untuk payroll Juni 2025, kantor perwakilan negara asing tidak termasuk pemberi kerja yang wajib memotong PPh 21 atas gaji staf administrasi lokal. Pemotongan PPh 21 wajib dilakukan oleh pemotong pajak, tetapi kantor perwakilan negara asing dikecualikan dari kategori pemberi kerja itu. `pmk-168-2023/2, pmk-168-2023/3, pmk-168-2023/6`

**Jawaban rujukan:** Tidak. Kantor perwakilan negara asing dikecualikan dari kelompok pemberi kerja yang wajib memotong. Pengecualian yang ditanyakan menyangkut kewajiban kantor sebagai pemberi kerja.

Judge: lulus. Jawaban aplikasi sesuai rujukan dan didukung Pasal 2 ayat (3) huruf a PMK 168/2023 yang mengecualikan kantor perwakilan negara asing dari pemberi kerja wajib memotong PPh 21.

## uji-19 (ulangan 2)

**Pertanyaan:** Untuk payroll Juni 2025, kantor perwakilan negara asing membayar gaji tetap staf administrasi lokal yang warga Indonesia. Apakah kantor itu sendiri berkewajiban memotong PPh 21 sebagai pemberi kerja?

**Jawaban aplikasi** (answered): 

- 2025-06: Tidak. Untuk Juni 2025, kantor perwakilan negara asing tidak termasuk pemberi kerja yang wajib memotong PPh 21. Jadi, kantor itu sendiri tidak berkewajiban memotong PPh 21 atas gaji staf administrasi lokal yang warga Indonesia. `pmk-168-2023/2, pmk-168-2023/20`

**Jawaban rujukan:** Tidak. Kantor perwakilan negara asing dikecualikan dari kelompok pemberi kerja yang wajib memotong. Pengecualian yang ditanyakan menyangkut kewajiban kantor sebagai pemberi kerja.

Judge: lulus. Jawaban benar dan sesuai rujukan karena PMK-168/2023 Pasal 2 ayat (3) huruf a secara jelas mengecualikan kantor perwakilan negara asing dari pemberi kerja yang wajib memotong PPh 21, tanpa menghilangkan langkah atau syarat penting.

## uji-19 (ulangan 3)

**Pertanyaan:** Untuk payroll Juni 2025, kantor perwakilan negara asing membayar gaji tetap staf administrasi lokal yang warga Indonesia. Apakah kantor itu sendiri berkewajiban memotong PPh 21 sebagai pemberi kerja?

**Jawaban aplikasi** (answered): 

- 2025-06: Tidak. Untuk payroll Juni 2025, kantor perwakilan negara asing tidak termasuk pemberi kerja yang wajib memotong PPh 21. Namun penghasilan staf administrasi lokal warga Indonesia tetap merupakan penghasilan yang dikenai PPh 21. `pmk-168-2023/2, pmk-168-2023/3, pmk-168-2023/6, pmk-168-2023/20`

**Jawaban rujukan:** Tidak. Kantor perwakilan negara asing dikecualikan dari kelompok pemberi kerja yang wajib memotong. Pengecualian yang ditanyakan menyangkut kewajiban kantor sebagai pemberi kerja.

Judge: lulus. Jawaban sesuai rujukan karena PMK 168/2023 Pasal 2 ayat (3) huruf a mengecualikan kantor perwakilan negara asing sebagai pemberi kerja yang wajib memotong PPh 21, dan penjelasan tambahan soal pajak atas penghasilan staf didukung Pasal 6.

## uji-20 (ulangan 1)

**Pertanyaan:** Pada November 2024 perusahaan memberi pegawai tetap sebagian imbalan rutin berupa barang. Apakah bentuk barang saja cukup untuk mengeluarkan imbalan itu dari penghasilan yang dipotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2024-11: Tidak. Bentuk barang saja tidak cukup. Untuk pegawai tetap, penghasilan dalam bentuk natura dan/atau kenikmatan tetap termasuk penghasilan yang dipotong PPh 21. Yang dikecualikan hanya natura dan/atau kenikmatan yang memang dikecualikan sebagai objek pajak penghasilan. `pmk-168-2023/2, pmk-168-2023/5, pmk-168-2023/6, pmk-168-2023/7, pmk-168-2023/15, pmk-168-2023/19, pmk-168-2023/20`
- Belum terjawab: Daftar natura dan/atau kenikmatan apa saja yang dikecualikan sebagai objek pajak penghasilan tidak diberikan dalam pasal/fakta yang tersedia.

**Jawaban rujukan:** Tidak. Penghasilan dari pekerjaan dapat berupa natura, termasuk barang. Untuk mengecualikan barang itu dari penghasilan yang dipotong, pemberi kerja perlu memastikan bahwa natura tersebut termasuk yang dikecualikan sebagai objek PPh menurut ketentuan perpajakan.

Judge: lulus. Jawaban sudah sesuai rujukan karena menyatakan bentuk barang saja tidak cukup dan hanya natura/kenikmatan yang dikecualikan sebagai objek PPh yang tidak dipotong PPh 21, serta klaim itu didukung oleh PMK 168/2023 Pasal 2, 5, 7, dan 19 yang dikutip.

## uji-20 (ulangan 2)

**Pertanyaan:** Pada November 2024 perusahaan memberi pegawai tetap sebagian imbalan rutin berupa barang. Apakah bentuk barang saja cukup untuk mengeluarkan imbalan itu dari penghasilan yang dipotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2024-11: Tidak. Bentuk barang saja tidak cukup. Untuk pegawai tetap pada November 2024, imbalan rutin dalam bentuk natura atau kenikmatan tetap termasuk penghasilan yang dipotong PPh 21, kecuali natura atau kenikmatan itu memang dikecualikan sebagai objek pajak penghasilan. `pmk-168-2023/2, pmk-168-2023/5, pmk-168-2023/7, pmk-168-2023/8, pmk-168-2023/15, pp-58-2023/2, pp-58-2023/3`

**Jawaban rujukan:** Tidak. Penghasilan dari pekerjaan dapat berupa natura, termasuk barang. Untuk mengecualikan barang itu dari penghasilan yang dipotong, pemberi kerja perlu memastikan bahwa natura tersebut termasuk yang dikecualikan sebagai objek PPh menurut ketentuan perpajakan.

Judge: lulus. Jawaban aplikasi benar karena menyatakan bentuk barang saja tidak cukup dan sesuai rujukan serta didukung Pasal 2, Pasal 5, dan Pasal 7 PMK-168/2023 bahwa natura/kenikmatan tetap dipotong PPh 21 kecuali dikecualikan sebagai objek PPh.

## uji-20 (ulangan 3)

**Pertanyaan:** Pada November 2024 perusahaan memberi pegawai tetap sebagian imbalan rutin berupa barang. Apakah bentuk barang saja cukup untuk mengeluarkan imbalan itu dari penghasilan yang dipotong PPh 21?

**Jawaban aplikasi** (answered): 

- 2024-11: Tidak. Bentuk barang saja tidak cukup. Imbalan untuk pegawai tetap tetap termasuk penghasilan, walaupun diberikan dalam natura/kenikmatan. Pengecualian baru ada kalau natura/kenikmatan itu memang dikecualikan sebagai objek PPh. Karena November bukan masa pajak terakhir, pemotongan tetap dilakukan pada masa pajak itu. `pmk-168-2023/2, pmk-168-2023/5, pmk-168-2023/7, pmk-168-2023/19`

**Jawaban rujukan:** Tidak. Penghasilan dari pekerjaan dapat berupa natura, termasuk barang. Untuk mengecualikan barang itu dari penghasilan yang dipotong, pemberi kerja perlu memastikan bahwa natura tersebut termasuk yang dikecualikan sebagai objek PPh menurut ketentuan perpajakan.

Judge: lulus. Jawaban aplikasi benar menurut rujukan dengan menyatakan bahwa pemberian dalam bentuk barang saja tidak cukup untuk mengecualikan imbalan dari PPh 21 dan perlu memenuhi syarat natura/kenikmatan yang dikecualikan, serta didukung oleh kutipan pasal yang benar.
